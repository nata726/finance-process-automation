"""Una factura entra una sola vez: del portal al registro, a Drive y al Excel. Facturas, portal y Drive inventados."""

import hashlib
import json
import sqlite3
import threading
from decimal import Decimal
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import pytest
from openpyxl import load_workbook
from playwright.sync_api import sync_playwright
from sincronizar_facturas import ControlError, sincronizar

from integraciones.cuentas import portal_practica
from integraciones.cuentas.correr import revalidar
from integraciones.cuentas.drive import subir_pendientes
from integraciones.cuentas.navegacion import obtener
from integraciones.cuentas.registro import Registro

CLAVE = "clave-de-prueba-que-no-sirve-fuera"


def datos(numero="1", total="10.70", **mas):
    return {"numero": numero, "fecha": "2026-11-23", "moneda": "USD", "total": Decimal(total), "neto": Decimal("10.00"),
            "impuestos": Decimal("0.70"), "pedido": "AB1", "lineas": [
                {"descripcion": "Plan inventado", "cantidad": Decimal(1), "precio": Decimal(10), "descuento": None,
                 "neto": Decimal(10), "impuestos": Decimal("0.70"), "total": Decimal("10.70")}], **mas}


BIEN, MAL = {"estado": "consistente", "motivos": []}, {"estado": "requiere_revision", "motivos": ["Las líneas no suman el total."]}


@pytest.fixture
def registro(tmp_path):
    return Registro(tmp_path / "facturas.sqlite")


def guardar(r, clave, numero, validacion=BIEN, proveedor="adobe", cuenta="ab…@ejemplo.test", **mas):
    return r.registrar(proveedor, cuenta, clave, datos(numero, **mas), f"{numero}.pdf", "texto", validacion, huella=f"h-{clave}")


# --- 1. El registro -----------------------------------------------------------------------------------------------

def test_guarda_los_datos_completos_de_la_factura(registro):
    assert guardar(registro, "c1", "1") == "nueva"
    f = registro.completas()[0]
    assert (f["neto"], f["impuestos"], f["total"], f["huella"], f["estado"]) == ("10.00", "0.70", "10.70", "h-c1", "leída")
    assert f["leida"] and [x["descripcion"] for x in f["lineas"]] == ["Plan inventado"]


def test_la_misma_factura_con_otra_clave_no_se_repite(registro):
    guardar(registro, "23 nov 2026|Factura|AB1", "1")
    assert guardar(registro, "Nov 23, 2026|Invoice|AB1", "1") == "repetida"
    assert len(registro.listar()) == 1
    assert registro.tiene("adobe", "Nov 23, 2026|Invoice|AB1")  # la próxima vez ya ni se descarga


def test_la_misma_factura_con_otro_total_va_a_revision_y_conserva_la_primera(registro):
    guardar(registro, "c1", "1")
    assert guardar(registro, "c2", "1", total="99.00") == "distinta"
    f, = registro.completas()
    assert f["total"] == "10.70" and f["estado"] == "por revisar" and "99" not in f["motivo"]
    assert registro.versiones("adobe", "c1")[0]["total"] == "99.00"
    assert guardar(registro, "c3", "1", total="99.00") == "repetida" and len(registro.versiones("adobe", "c1")) == 1


def test_un_registro_viejo_se_completa_con_el_pdf_guardado_sin_descargar(tmp_path):
    ruta, carpeta = tmp_path / "facturas.sqlite", tmp_path / "adobe"
    with sqlite3.connect(ruta) as c:
        c.execute("CREATE TABLE facturas (proveedor TEXT NOT NULL, clave TEXT NOT NULL, cuenta TEXT, fecha TEXT, numero TEXT, "
                  "pedido TEXT, desde TEXT, hasta TEXT, moneda TEXT, total TEXT, archivo TEXT, bajada TEXT, PRIMARY KEY (proveedor, clave))")
        c.execute("INSERT INTO facturas (proveedor, clave, cuenta, numero, moneda, total, archivo) VALUES "
                  "('adobe', 'x', 'ab…@ejemplo.test', '9990000003', 'USD', '10.70', 'a.pdf')")
    carpeta.mkdir()
    (carpeta / "a.pdf").write_bytes(portal_practica._pdf(1))
    r = Registro(ruta)
    assert revalidar("adobe", r, carpeta) == {"consistente": 1}
    f, = r.completas()
    assert (f["neto"], f["impuestos"], len(f["lineas"])) == ("10.00", "0.70", 1)
    assert f["huella"] == hashlib.sha256((carpeta / "a.pdf").read_bytes()).hexdigest() and r.sin_completar("adobe") == []


# --- 2. La descarga -----------------------------------------------------------------------------------------------

@pytest.fixture
def practica(registro, tmp_path):
    portal = portal_practica.encender(reconocida=True)
    with sync_playwright() as pw:
        navegador = pw.chromium.launch()
        pagina = navegador.new_context(accept_downloads=True).new_page()

        def correr():
            return obtener(pagina, portal.proveedor, (portal_practica.USUARIO, portal_practica.CLAVE), registro,
                           tmp_path / "practica", limite=20, pausa=50, decir=lambda *_: None)
        yield portal, correr, tmp_path / "practica"
        navegador.close()
    portal.apagar()


def test_si_la_pagina_cambia_de_idioma_no_descarga_otra_vez(practica, registro):
    portal, correr, _ = practica
    assert correr()["nuevas"] == 3
    portal.ingles, portal.descargas = True, 0
    r = correr()
    assert (r["nuevas"], r["ya_estaban"], portal.descargas, len(registro.listar())) == (0, 3, 0, 3)


def test_con_el_pdf_borrado_solo_se_baja_si_tampoco_esta_en_drive(practica, registro):
    portal, correr, carpeta = practica
    correr()
    en_drive, sin_subir, _ = registro.completas()
    registro.anotar_enlace("practica", en_drive["clave"], "https://drive.google.com/file/d/x/view")
    for f in (en_drive, sin_subir):
        (carpeta / f["archivo"]).unlink()
    portal.descargas = 0
    r = correr()
    assert (r["nuevas"], portal.descargas, len(registro.listar())) == (0, 1, 3)
    assert (carpeta / sin_subir["archivo"]).exists() and not (carpeta / en_drive["archivo"]).exists()


# --- 3. Drive -----------------------------------------------------------------------------------------------------

class DriveInventado:
    """Como el flujo de n8n: busca por huella antes de guardar. `corta`: guarda, pero la respuesta se pierde."""

    def __init__(self):
        self.guardados, self.corta, self.danado, este = {}, False, False, self

        class Manejador(BaseHTTPRequestHandler):
            def log_message(self, *_):
                pass

            def do_POST(self):
                cuerpo = self.rfile.read(int(self.headers["Content-Length"]))
                assert self.headers["Authorization"] == f"Bearer {CLAVE}"
                contenido = cuerpo.split(b"application/pdf\r\n\r\n")[1].split(b"\r\n--")[0]
                huella = self.headers["X-Huella"]
                ya = huella in este.guardados
                este.guardados.setdefault(huella, []) if ya else este.guardados.update({huella: [contenido]})
                if este.corta:
                    self.connection.close()
                    return
                real = "0" * 64 if este.danado else hashlib.sha256(contenido).hexdigest()
                datos = json.dumps({"enlace": f"https://drive.google.com/file/d/{huella[:8]}/view", "huella": real, "ya_estaba": ya}).encode()
                self.send_response(200)
                self.send_header("Content-Length", str(len(datos)))
                self.end_headers()
                self.wfile.write(datos)
        self.servidor = ThreadingHTTPServer(("127.0.0.1", 0), Manejador)
        self.url = f"http://127.0.0.1:{self.servidor.server_address[1]}/webhook/x"
        threading.Thread(target=self.servidor.serve_forever, daemon=True).start()


@pytest.fixture
def drive():
    d = DriveInventado()
    yield d
    d.servidor.shutdown()
    d.servidor.server_close()


@pytest.fixture
def bajadas(registro, tmp_path):
    carpeta = tmp_path / "adobe"
    carpeta.mkdir()
    for n in "12":
        contenido = b"%PDF-1.4 inventado " + n.encode()
        (carpeta / f"{n}.pdf").write_bytes(contenido)
        registro.registrar("adobe", "ab…@ejemplo.test", f"c{n}", datos(n), f"{n}.pdf", "texto", BIEN,
                           huella=hashlib.sha256(contenido).hexdigest())
    return carpeta


def test_si_se_pierde_la_respuesta_no_queda_doble(drive, registro, bajadas):
    drive.corta = True
    assert subir_pendientes(registro, "adobe", bajadas, drive.url, CLAVE)["pendientes"] == 2
    drive.corta = False
    assert subir_pendientes(registro, "adobe", bajadas, drive.url, CLAVE) == {"drive": "subidas", "subidas": 2, "pendientes": 0}
    assert len(drive.guardados) == 2 and {f["estado"] for f in registro.completas()} == {"en Drive"}


def test_si_llego_danada_no_se_da_por_guardada(drive, registro, bajadas):
    drive.danado = True
    r = subir_pendientes(registro, "adobe", bajadas, drive.url, CLAVE)
    assert (r["drive"], r["pendientes"]) == ("falló", 2) and not any(f["enlace"] for f in registro.listar())


def test_un_pdf_que_falta_no_frena_a_los_demas(drive, registro, bajadas):
    (bajadas / "1.pdf").unlink()
    r = subir_pendientes(registro, "adobe", bajadas, drive.url, CLAVE)
    assert (r["drive"], r["subidas"], r["pendientes"], r["sin_archivo"]) == ("incompleto", 1, 1, 1)


# --- 4. El Excel --------------------------------------------------------------------------------------------------

def hoja(ruta, nombre):
    titulos, *filas = load_workbook(ruta)[nombre].iter_rows(values_only=True)
    return [dict(zip(titulos, f, strict=True)) for f in filas]


def test_un_solo_libro_con_las_cuentas_y_cada_factura(registro, tmp_path):
    propio, corrida = registro.empezar_corrida("adobe:marketing")
    guardar(propio, "c1", "1")
    guardar(propio, "c2", "2", MAL)
    registro.anotar_enlace("adobe", "c1", "https://drive.google.com/file/d/x/view")
    registro.cerrar_corrida(corrida, cuenta="ab…@ejemplo.test", estado="completado", nuevas=2)
    _, otra = registro.empezar_corrida("amazon")
    registro.cerrar_corrida(otra, estado="sin_acceso")
    ruta = tmp_path / "Facturas.xlsx"
    r = sincronizar(registro, ruta)
    assert (r["estado"], r["facturas"], r["por_revisar"], r["cuentas"]) == ("publicado", 1, 1, 2)
    marketing, amazon = hoja(ruta, "Cuentas")
    assert (marketing["Nombre"], marketing["Registradas"], marketing["Nuevas"], marketing["En drive"], marketing["Por revisar"],
            marketing["Pendientes de drive"]) == ("adobe:marketing", 2, 2, 1, 1, 1)
    assert (amazon["Nombre"], amazon["Registradas"], amazon["Ultimo resultado"]) == ("amazon", 0, "sin_acceso")
    factura, = hoja(ruta, "Facturas")
    assert (factura["Numero"], factura["Total"], factura["Neto"], factura["Enlace"][:24]) == ("1", 10.7, 10, "https://drive.google.com")
    assert [f["Numero"] for f in hoja(ruta, "Por revisar")] == ["2"] and len(hoja(ruta, "Detalle")) == 2
    assert len(hoja(ruta, "Corridas")) == 2
    assert {f["numero"]: bool(f["sincronizada"]) for f in registro.completas()} == {"1": True, "2": False}
    assert "10.7" not in str(r)


def test_si_no_cuadra_conserva_el_excel_anterior(registro, tmp_path, monkeypatch):
    import sincronizar_facturas as modulo

    ruta = tmp_path / "Facturas.xlsx"
    guardar(registro, "c1", "1")
    sincronizar(registro, ruta)
    antes = ruta.read_bytes()
    guardar(registro, "c2", "2")
    real = modulo._releer
    monkeypatch.setattr(modulo, "_releer", lambda r: real(r)[:-1])
    with pytest.raises(ControlError):
        sincronizar(registro, ruta)
    assert ruta.read_bytes() == antes and [a.name for a in tmp_path.glob(".*")] == []


def test_si_el_registro_pierde_facturas_no_reemplaza_el_excel(registro, tmp_path):
    ruta = tmp_path / "Facturas.xlsx"
    guardar(registro, "c1", "1")
    sincronizar(registro, ruta)
    otro = Registro(tmp_path / "otro.sqlite")
    guardar(otro, "c9", "9")
    with pytest.raises(ControlError):
        sincronizar(otro, ruta)
    assert hoja(ruta, "Facturas")[0]["Numero"] == "1"


def test_las_horas_salen_en_la_hora_del_equipo_y_el_recibo_dice_que_corrida_lo_bajo(registro, tmp_path, monkeypatch):
    import time

    monkeypatch.setenv("TZ", "America/Bogota")
    time.tzset()
    try:
        propio, corrida = registro.empezar_corrida("adobe:ana")
        guardar(propio, "c1", "1")
        propio.anotar_recibo("adobe", "c1", "descargado", "recibo.pdf", "huella")
        registro.anotar_situacion([{"cuenta": "Ana", "mes": "2026-11", "factura": "en Drive", "recibo": "en Drive", "proveedor": "adobe",
                                    "claves": "c1"}])
        registro.cerrar_corrida(corrida, estado="completado", nuevas=1)
        registro._sql("UPDATE corridas SET inicio = '2026-12-30T21:18:05+00:00', fin = NULL")
        sincronizar(registro, tmp_path / "Facturas.xlsx")
        fila, = hoja(tmp_path / "Facturas.xlsx", "Corridas")
        assert fila["Inicio"] == "2026-12-30 16:18:05" and fila["Fin"] is None
        assert hoja(tmp_path / "Facturas.xlsx", "Entrega")[0]["Corrida del recibo"] == corrida
    finally:
        monkeypatch.undo()
        time.tzset()
