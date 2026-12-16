"""Única salida a internet del ensayo: un intermediario que solo deja llegar a un sitio.

El aislamiento solo permite conexiones a este equipo. Para usar un modelo en la nube,
Hermes pasa por aquí; cualquier otro destino se niega y queda anotado.
"""

import argparse
import select
import socket
import threading
from pathlib import Path


def _puente(a, b):
    while True:
        listos, _, _ = select.select([a, b], [], [], 300)
        if not listos:
            return
        for origen in listos:
            datos = origen.recv(65536)
            if not datos:
                return
            (b if origen is a else a).sendall(datos)


def atender(cliente, permitidos, registro):
    with cliente:
        try:
            cabecera = b""
            while b"\r\n\r\n" not in cabecera and len(cabecera) < 8192:
                trozo = cliente.recv(4096)
                if not trozo:
                    return
                cabecera += trozo
            metodo, destino = cabecera.split(b"\r\n", 1)[0].decode("latin-1").split(" ")[:2]
            sitio = next((s for s in permitidos if destino == f"{s}:443"), None)
            si = metodo == "CONNECT" and sitio is not None
            with open(registro, "a", encoding="utf-8") as archivo:
                archivo.write(f"{'permitido' if si else 'negado'} {metodo} {destino[:120]}\n")
            if not si:
                return cliente.sendall(b"HTTP/1.1 403 Forbidden\r\nContent-Length: 0\r\n\r\n")
            with socket.create_connection((sitio, 443), timeout=15) as remoto:
                cliente.sendall(b"HTTP/1.1 200 OK\r\n\r\n")
                _puente(cliente, remoto)
        except (OSError, ValueError):
            return


def abrir(permitido, registro):
    """`permitido` es un sitio o varios; nada más pasa."""
    permitidos = (permitido,) if isinstance(permitido, str) else tuple(permitido)
    escucha = socket.create_server(("127.0.0.1", 0))

    def bucle():
        while True:
            try:
                cliente, _ = escucha.accept()
            except OSError:
                return
            threading.Thread(target=atender, args=(cliente, permitidos, registro), daemon=True).start()
    hilo = threading.Thread(target=bucle, daemon=True)
    hilo.start()
    return escucha, hilo


if __name__ == "__main__":
    lector = argparse.ArgumentParser()
    lector.add_argument("sitio", help="el único sitio permitido, sin https://")
    lector.add_argument("--registro", required=True)
    lector.add_argument("--puerto-en", required=True)
    opciones = lector.parse_args()
    escucha, hilo = abrir(opciones.sitio, opciones.registro)
    Path(opciones.puerto_en).write_text(str(escucha.getsockname()[1]), encoding="utf-8")
    hilo.join()
