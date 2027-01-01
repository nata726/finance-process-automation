"""La bandeja de salida: cada documento se entrega una vez, aunque se corte la luz o se pierda la respuesta. Drive inventado."""

import json
import re
import threading
from datetime import date
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import pytest
from test_multicuenta import bajar, cuenta

from integraciones.cuentas import correr as corrida
from integraciones.cuentas import entrega
from integraciones.cuentas.drive import Destino
from integraciones.cuentas.registro import Registro

ANA = "ana@empresa.test"


class Drive2:
    """El flujo nuevo, inventado: calcula su propia huella, sabe buscar y puede perder la respuesta."""

    def __init__(self):
        self.archivos, self.pedidos, self.pierde, self.caido, self.modo = [], [], 0, False, None
        drive = self

        class Manejador(BaseHTTPRequestHandler):
            def log_message(self, *_):
                pass

            def do_POST(self):
                import hashlib
                cuerpo = self.rfile.read(int(self.headers["Content-Length"]))
                c = {k.decode(): v.decode() for k, v in re.findall(rb'name="(\w+)"\r\n\r\n(.*?)\r\n--', cuerpo, re.S)}
                drive.pedidos.append(c)
                if drive.caido:
                    return self.send_error(503)
                if c["accion"] == "comprobar":
                    return self._decir({"puede_guardar": True, "contrato": 2})
                lugar = (c["proveedor"], c["mes"], c["cuenta"])
                igual = next((a for a in drive.archivos if a["lugar"] == lugar and a["huella"] == c["huella"]), None)
                resultado = "ya_estaba" if igual else "no_esta"
                if c["accion"] == "guardar" and not igual:
                    pdf = cuerpo.split(b"application/pdf\r\n\r\n")[1].rsplit(b"\r\n--", 1)[0]
                    if any(a["lugar"] == lugar and a["nombre"] == c["nombre"] for a in drive.archivos):
                        resultado = "conflicto"
                    else:
                        igual, resultado = {"lugar": lugar, "nombre": c["nombre"], "huella": hashlib.sha256(pdf).hexdigest(), "id": f"id-{len(drive.archivos)}"}, "creado"
                        drive.archivos.append(igual)
                if c["accion"] == "guardar" and drive.pierde:
                    drive.pierde -= 1
                    return self.connection.close()  # Drive lo recibió, pero la respuesta se pierde
                dato = {"contrato": 2, "entrega": c["entrega"], "resultado": resultado}
                if igual:
                    dato |= {"id": igual["id"], "enlace": f"https://drive.ejemplo/{igual['id']}", "huella_remota": igual["huella"]}
                return self._decir({**dato, **(drive.modo or {})})

            def _decir(self, dato):
                datos = json.dumps(dato).encode()
                self.send_response(200)
                self.send_header("Content-Length", str(len(datos)))
                self.end_headers()
                self.wfile.write(datos)
        self._servidor = ThreadingHTTPServer(("127.0.0.1", 0), Manejador)
        self.url = f"http://127.0.0.1:{self._servidor.server_address[1]}/webhook/x"
        threading.Thread(target=self._servidor.serve_forever, daemon=True).start()

    def apagar(self):
        self._servidor.shutdown()
        self._servidor.server_close()


@pytest.fixture
def todo(tmp_path):
    drive, reg = Drive2(), Registro(tmp_path / "facturas.sqlite")
    bajar(reg, tmp_path / "f", "adobe:ana", ANA, "1")

    def entregar(entrar=lambda *_: pytest.fail("no hacía falta entrar"), **mas):
        return entrega.entregar([cuenta("adobe:ana", "Ana", ANA)], ["2026-11"], reg, tmp_path / "f", entrar, Destino(drive.url, "clave-inventada"),
                                decir=lambda *_: None, hoy=date(2026, 12, 10), **mas)
    yield type("Todo", (), {"drive": drive, "reg": reg, "carpeta": tmp_path / "f", "entregar": staticmethod(entregar)})
    drive.apagar()


def estados(todo):
    return [(s["tipo"], s["estado"]) for s in todo.reg.salidas()]


def test_cada_documento_deja_su_entrega_con_identidad_y_comprobacion(todo):
    assert todo.entregar()["estado"] == "completado"
    s = todo.reg.salidas()[0]
    assert (s["proveedor"], s["cuenta"], s["periodo"], s["tipo"], s["referencia"], s["version"], s["estado"], s["resultado"], s["origen_huella"]) == (
        "adobe", "adobe:ana", "2026-11", "factura", "1", 1, "confirmada", "creado", "drive")
    enviado = next(p for p in todo.drive.pedidos if p["accion"] == "guardar")
    assert {"trabajo", "corrida", "empresa", "proveedor", "cuenta_interna", "mes", "tipo", "referencia", "version", "nombre", "tipo_contenido", "huella",
            "entrega", "destino"} <= set(enviado)
    assert ANA not in str(todo.drive.pedidos)


def test_si_se_pierde_la_respuesta_se_busca_y_no_se_sube_otra_vez(todo):
    todo.drive.pierde = 1
    assert todo.entregar()["estado"] != "completado"
    assert estados(todo)[0] == ("factura", "por_verificar") and len(todo.drive.archivos) == 1
    todo.drive.pedidos.clear()
    assert todo.entregar()["estado"] == "completado"
    assert len(todo.drive.archivos) == 2 and {e for _, e in estados(todo)} == {"confirmada"}
    de_la_factura = [p["accion"] for p in todo.drive.pedidos if p.get("tipo") == "factura"]
    assert de_la_factura == ["consultar"]  # la encontró: el PDF no volvió a salir
    assert sum(1 for h in todo.reg.hechos() if h["tipo"] == "entrega_confirmada") == 2


def test_si_se_corto_al_enviar_y_drive_no_lo_tiene_se_sube_una_vez(todo):
    todo.entregar(antes_de_subir=lambda: setattr(todo.drive, "caido", True))
    todo.drive.caido = False
    todo.reg._sql("UPDATE salidas SET estado = 'enviando'")
    assert todo.entregar()["estado"] == "completado" and len(todo.drive.archivos) == 2


def test_con_el_archivo_en_el_equipo_se_entrega_sin_entrar_a_la_cuenta(todo):
    todo.entregar(antes_de_subir=lambda: setattr(todo.drive, "caido", True))
    todo.drive.caido = False
    assert todo.entregar()["estado"] == "completado"  # `entrar` falla la prueba si se usa
    assert todo.reg.corridas()[0]["corrida"] == todo.reg.salidas()[0]["corrida"] and len(todo.reg.corridas()) == 1


def test_que_drive_se_caiga_no_borra_el_acceso(todo):
    todo.reg.anotar_hecho("acceso_confirmado", "adobe:ana", evidencia="credencial")
    todo.entregar(antes_de_subir=lambda: setattr(todo.drive, "caido", True))
    tipos = [h["tipo"] for h in todo.reg.hechos()]
    assert "acceso_confirmado" in tipos and "entrega_confirmada" not in tipos


@pytest.mark.parametrize("respuesta, estado", [
    ({"huella_remota": None}, "por_verificar"), ({"huella_remota": "0" * 64}, "por_verificar"), ({"entrega": "e-otra"}, "por_verificar"),
    ({"resultado": "conflicto"}, "conflicto"), ({"resultado": "destino_ambiguo"}, "conflicto")])
def test_sin_prueba_de_drive_no_se_da_por_entregado(todo, respuesta, estado):
    todo.drive.modo = respuesta
    r = todo.entregar()
    assert estados(todo)[0] == ("factura", estado) and r["entregas"][0]["factura"] == "descargado" and r["entregas"][0]["motivo"]


def test_una_huella_devuelta_sin_decir_de_donde_sale_queda_por_verificar(todo, monkeypatch):
    """El contrato anterior dice `ya_estaba`. Una respuesta que solo repite la huella recibida no prueba nada."""
    eco = lambda self, campos, archivo=None: {"puede_guardar": True} if campos["accion"] == "comprobar" else {  # noqa: E731
        "enlace": "https://drive.ejemplo/1", "huella": campos["huella"]}
    monkeypatch.setattr(Destino, "_pedir", eco)
    todo.entregar()
    assert estados(todo)[0] == ("factura", "por_verificar")


def test_el_flujo_publicado_hoy_sigue_sirviendo(todo, monkeypatch):
    viejo = lambda self, campos, archivo=None: {"puede_guardar": True} if campos["accion"] == "comprobar" else {  # noqa: E731
        "enlace": "https://drive.ejemplo/1", "huella": campos["huella"], "ya_estaba": False}
    monkeypatch.setattr(Destino, "_pedir", viejo)
    assert todo.entregar()["estado"] == "completado" and todo.reg.salidas()[0]["origen_huella"] == "contrato_1"


def test_otro_archivo_con_la_misma_referencia_es_otra_version_y_no_se_sube(todo):
    todo.entregar()
    (todo.carpeta / "factura-1.pdf").write_bytes(b"%PDF otra cosa")
    todo.reg._sql("UPDATE facturas SET entrega = NULL")
    r = todo.entregar()
    ultima = todo.reg.salidas()[-1]
    assert (ultima["version"], ultima["estado"], r["entregas"][0]["factura"]) == (2, "conflicto", "descargado")
    assert len(todo.drive.archivos) == 2


def test_una_confirmacion_repetida_no_suma_dos_veces(todo):
    todo.entregar()
    s = todo.reg.salidas()[0]
    todo.reg.confirmar_salida(s["entrega"], "creado", s["enlace"], s["remoto"], "drive")
    assert sum(1 for h in todo.reg.hechos() if h["tipo"] == "entrega_confirmada" and h["entrega"] == s["entrega"]) == 1


def test_el_horario_no_insiste_sin_limite(todo):
    from integraciones.cuentas.registro import MAXIMO_DE_ENVIOS
    todo.reg._sql("DELETE FROM salidas")
    todo.entregar(antes_de_subir=lambda: setattr(todo.drive, "caido", True))
    todo.drive.caido = False
    todo.reg._sql("UPDATE salidas SET intentos = ?", MAXIMO_DE_ENVIOS)
    todo.reg._pidio = "horario"
    r = todo.entregar()
    assert [a["nombre"] for a in todo.drive.archivos] == ["Recibo-1.pdf"] and "veces" in r["entregas"][0]["motivo"]
    todo.reg._pidio = "terminal"  # una persona sí puede insistir
    assert todo.entregar()["estado"] == "completado"


def test_la_entrega_y_la_factura_quedan_anotadas_juntas(todo, monkeypatch):
    """Si se corta entre medio, no queda una entrega confirmada cuya factura diga que falta."""
    original = todo.reg.__class__._en_una

    def cortar(self, *pasos):
        original(self, *pasos, ("SELECT * FROM tabla_que_no_existe", ()))
    monkeypatch.setattr(todo.reg.__class__, "_en_una", cortar)
    todo.entregar()
    monkeypatch.setattr(todo.reg.__class__, "_en_una", original)
    assert estados(todo)[0][1] == "enviando" and not todo.reg.con_recibo("adobe", "an…@empresa.test")[0]["entrega"]
    assert todo.entregar()["estado"] == "completado" and len(todo.drive.archivos) == 2


def test_lo_que_ya_esta_en_el_equipo_se_entrega_aunque_la_clave_este_rechazada(tmp_path, monkeypatch):
    lista, visto = tmp_path / "lista.txt", []
    lista.write_text("adobe:ana = Ana\nadobe:beto = Beto\n")
    monkeypatch.setenv("FACTURAS_BASE", str(tmp_path / "facturas"))
    monkeypatch.setattr(corrida, "LISTA_ENTREGA", lista)
    monkeypatch.setattr(corrida, "_entregar_suscripciones", lambda meses, solo, otra_vez, decir, sin_entrar=(): visto.append((meses, solo, sin_entrar)) or {
        "estado": "completado", "entregas": []})
    r = corrida.registro()
    for c in ("ana", "beto"):
        corrida.con_traza(r, f"adobe:{c}", lambda _: {"estado": "clave_rechazada"})
    r.anotar_situacion([{"cuenta": "Ana", "mes": "2026-11", "factura": "descargado", "recibo": "en Drive", "proveedor": "adobe"},
                        {"cuenta": "Beto", "mes": "2026-11", "factura": "falta", "recibo": "falta", "proveedor": "adobe"}])
    assert corrida.entregar_lo_que_falta(lambda *_: None)["estado"] == "incompleto"
    assert visto == [(["2026-11"], ("adobe:ana",), ("adobe:ana",))]


def test_cuando_una_persona_arregla_la_carpeta_el_documento_sale(todo):
    todo.drive.modo = {"resultado": "destino_ambiguo"}
    todo.entregar()
    todo.drive.modo = None
    todo.drive.archivos.clear()  # el Drive inventado lo guardó igual; el flujo real se detiene antes
    todo.reg._pidio = "horario"
    todo.entregar()
    assert estados(todo)[0] == ("factura", "conflicto")  # el horario no insiste en lo que decide una persona
    todo.reg._pidio = "terminal"
    assert todo.entregar()["estado"] == "completado" and len(todo.drive.archivos) == 2


def test_dos_a_la_vez_preparan_la_misma_salida(todo):
    from concurrent.futures import ThreadPoolExecutor
    datos = dict(destino="suscripciones", proveedor="adobe", cuenta="adobe:ana", periodo="2026-12", tipo="factura", referencia="7", clave="c7",
                 carpeta="Ana", nombre="Factura-7.pdf", archivo="x.pdf", huella="b" * 64, corrida=None)
    with ThreadPoolExecutor(8) as varios:
        ids = {f["entrega"] for f in varios.map(lambda _: todo.reg.preparar_salida(**datos), range(24))}
    assert len(ids) == 1 and sum(s["periodo"] == "2026-12" for s in todo.reg.salidas()) == 1


def test_el_registro_no_guarda_el_correo_ni_la_clave(todo):
    todo.entregar()
    todo.drive.caido = True
    todo.reg._sql("UPDATE facturas SET entrega = NULL")
    todo.reg._sql("UPDATE salidas SET estado = 'fallida'")
    todo.entregar()
    crudo = todo.reg._ruta.read_bytes() if hasattr(todo.reg._ruta, "read_bytes") else open(todo.reg._ruta, "rb").read()
    assert ANA.encode() not in crudo and b"clave-inventada" not in crudo and b"%PDF" not in crudo
