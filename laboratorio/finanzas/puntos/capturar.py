"""Demostración con credenciales de ejemplo: entra a programas de práctica, lee la actividad y la compara.

Los sitios son inventados y corren en este equipo. No sirve para entrar a una cuenta real:
`leer_millas` solo admite direcciones locales. Uso: `puntos/demo.sh` o `puntos/demo.sh --grabar`.
"""

import argparse
import json
import re
import subprocess
import sys
import threading
from pathlib import Path

AQUI = Path(__file__).resolve().parent
PAGINA = AQUI / "comprobador.html"
sys.path.insert(0, str(AQUI.parent / "portales"))

from acceso import leer_millas  # noqa: E402
from portal_millas import CLAVE, CODIGO, USUARIO, crear_portal  # noqa: E402

NOMBRES = {"lifemiles": "LifeMiles", "aadvantage": "AAdvantage"}


def ejemplo():
    """Los datos inventados que trae la página: una sola copia para la página, el portal y las pruebas."""
    return json.loads(re.search(r'id="datos-ejemplo">(.*?)</script>', PAGINA.read_text(encoding="utf-8"), re.S)[1])


def leer_actividad(pagina):
    """Las líneas de la tabla de actividad, tal como están. Sin tabla, nada: no se improvisa."""
    tabla = pagina.locator('[data-prueba="actividad"]')
    if tabla.count() != 1:
        return None
    return [";".join(celda.strip() for celda in fila.locator("td").all_text_contents())
            for fila in tabla.locator("tr").all()]


def _persona_simulada(pagina, que):
    """Solo para grabar: escribe despacio las credenciales de ejemplo."""
    pagina.wait_for_timeout(700)
    if que == "clave":
        pagina.locator('[data-prueba="usuario"]').press_sequentially(USUARIO, delay=45)
        pagina.locator('[data-prueba="clave"]').press_sequentially(CLAVE, delay=45)
    else:
        pagina.locator('[data-prueba="codigo"]').press_sequentially(CODIGO, delay=110)
    pagina.wait_for_timeout(400)
    pagina.locator("button").click()


def _leer_y_mostrar(pagina):
    datos = leer_actividad(pagina)
    if datos:
        pagina.locator('[data-prueba="actividad"]').evaluate("e => { e.style.outline = '3px solid #1c5fa8'; e.scrollIntoView({block: 'center'}) }")
        pagina.wait_for_timeout(1800)
    return datos


def comparar(datos, visible, video):
    """Llena la página como lo haría una persona y deja el resultado a la vista."""
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw:
        navegador = pw.chromium.launch(headless=not visible, **({"channel": "chrome"} if visible else {}))
        contexto = navegador.new_context(viewport={"width": 1100, "height": 720}, record_video_dir=video,
                                         record_video_size={"width": 1100, "height": 720} if video else None)
        pagina = contexto.new_page()
        pagina.goto(PAGINA.as_uri())
        pagina.wait_for_timeout(1200)
        pagina.get_by_label("Fecha de la revisión").fill(datos["hoy"])
        pagina.get_by_label("Lista de vuelos").fill("\n".join(datos["vuelos"]))
        pagina.wait_for_timeout(1200)
        for cuenta in datos["cuentas"]:
            pagina.get_by_label("Programa", exact=True).select_option(cuenta["programa"])
            empresa = cuenta["dueno"] == "empresa"
            pagina.get_by_label("La empresa" if empresa else "Una persona").check()
            if not empresa:
                pagina.get_by_label("Nombre del titular").fill(cuenta["dueno"])
            pagina.get_by_label("Desde").fill(cuenta["desde"])
            pagina.get_by_label("Hasta", exact=True).fill(cuenta["hasta"])
            pagina.get_by_label("Actividad copiada").fill("\n".join(cuenta["filas"]))
            pagina.wait_for_timeout(1100)
            pagina.get_by_role("button", name="Agregar actividad").click()
            pagina.wait_for_timeout(700)
        pagina.evaluate("document.querySelector('#resumen').scrollIntoView({behavior: 'smooth', block: 'start'})")
        pagina.wait_for_timeout(4500)
        pagina.mouse.wheel(0, 480)
        pagina.wait_for_timeout(4500)
        if visible and not video:
            input("\nEl resultado queda abierto. Pulsa Enter aquí para cerrarlo. ")
        contexto.close()
        navegador.close()


def main():
    opciones = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    opciones.add_argument("--grabar", action="store_true", help="graba un video, sin abrir ventanas")
    grabar = opciones.parse_args().grabar
    salidas = AQUI / "salidas"
    video = salidas / "partes" if grabar else None
    salidas.mkdir(exist_ok=True)
    if grabar:
        video.mkdir(exist_ok=True)
        for viejo in video.glob("*.webm"):
            viejo.unlink()
    else:
        print(f"Se abre una ventana por cuenta. Escribe tú estos datos inventados:\n"
              f"  Usuario: {USUARIO}\n  Clave:   {CLAVE}\n  Código:  {CODIGO}")
    datos, partes = ejemplo(), []
    for cuenta in datos["cuentas"]:
        nombre = f"{NOMBRES[cuenta['programa']]}, {'la empresa' if cuenta['dueno'] == 'empresa' else cuenta['dueno']}"
        portal = crear_portal(actividad=cuenta["filas"], nombre=f"Práctica de {nombre}.")
        threading.Thread(target=portal.serve_forever, daemon=True).start()
        leido = leer_millas(f"http://127.0.0.1:{portal.server_port}", salidas / "cuenta.png", visible=not grabar,
                            leer=_leer_y_mostrar, video=video, **({"al_pedir": _persona_simulada} if grabar else {}))
        portal.shutdown()
        print(f"Práctica de {nombre}: {leido['estado']}" + (f", {leido['motivo']}" if "motivo" in leido else ""))
        if leido["estado"] != "leido":
            return 1
        cuenta["filas"] = leido["datos"]
        if grabar:
            partes += [p for p in video.glob("*.webm") if p not in partes]
    comparar(datos, visible=not grabar, video=video)
    if grabar:
        partes += [p for p in video.glob("*.webm") if p not in partes]
        destino = salidas / "demostracion.mp4"
        entradas = [x for p in partes for x in ("-i", str(p))]
        medida = "scale=1100:720:force_original_aspect_ratio=decrease,pad=1100:720:(ow-iw)/2:(oh-ih)/2:white,setsar=1,fps=25"
        filtro = ";".join(f"[{i}]{medida}[v{i}]" for i in range(len(partes)))
        filtro += ";" + "".join(f"[v{i}]" for i in range(len(partes))) + f"concat=n={len(partes)}:v=1[v]"
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *entradas, "-filter_complex", filtro, "-map", "[v]",
                        "-c:v", "libx264", "-pix_fmt", "yuv420p", str(destino)], check=True)
        print(f"Video: {destino}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
