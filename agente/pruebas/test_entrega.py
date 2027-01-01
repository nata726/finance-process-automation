"""La entrega de suscripciones: factura y recibo de cada cuenta y mes, en secuencia, y sin repetir nada.

Portal, facturas y Drive inventados, en este equipo. Nada sale a internet.
"""

import json
import re
import threading
from datetime import date
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import pytest
from playwright.sync_api import sync_playwright

from integraciones.cuentas import entrega, portal_practica
from integraciones.cuentas.navegacion import obtener
from integraciones.cuentas.registro import Registro

MESES = ["2026-10", "2026-11"]
HOY = date(2026, 12, 10)
CUENTA = "pe…@practica.test"


class Drive:
    """El flujo de n8n, inventado: guarda en memoria lo que llega a cada carpeta."""

    def __init__(self):
        self.guardado, self.orden, self.falla, self.escribe = {}, [], False, True
        drive = self

        class Manejador(BaseHTTPRequestHandler):
            def log_message(self, *_):
                pass

            def do_POST(self):
                cuerpo = self.rfile.read(int(self.headers["Content-Length"]))
                campos = {k.decode(): v.decode() for k, v in re.findall(rb'name="(\w+)"\r\n\r\n(.*?)\r\n--', cuerpo, re.S)}
                if drive.falla or self.headers["Authorization"] != "Bearer clave-inventada":
                    self.send_response(500 if drive.falla else 403)
                    self.end_headers()
                    return
                if campos["accion"] == "comprobar":
                    dato = {"puede_guardar": drive.escribe}
                else:
                    ruta = (campos["proveedor"], campos["mes"], campos["cuenta"], campos["nombre"])
                    drive.orden.append(ruta)
                    ya_estaba = ruta in drive.guardado
                    drive.guardado.setdefault(ruta, campos["huella"])
                    dato = {"enlace": f"https://drive.ejemplo/{len(drive.guardado)}", "huella": campos["huella"], "ya_estaba": ya_estaba}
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
    portal, drive = portal_practica.encender(reconocida=True), Drive()
    portal.recibo = "descarga"
    registro, carpeta = Registro(tmp_path / "facturas.sqlite"), tmp_path / "practica"
    entradas = []
    with sync_playwright() as pw:
        navegador = pw.chromium.launch()

        def entrar(cuenta, bajar):
            entradas.append(cuenta.texto)
            if cuenta.texto == "practica:rota":
                return {"estado": "clave_rechazada"}
            from dataclasses import replace
            pagina = navegador.new_context(accept_downloads=True).new_page()
            return obtener(pagina, replace(portal.proveedor, bajar=bajar), (portal_practica.USUARIO, portal_practica.CLAVE), registro,
                           carpeta, limite=20, pausa=50, decir=lambda *_: None)

        def correr(cuentas=("practica:ana",), hoy=HOY, **mas):
            lista = [entrega.Cuenta(c, c.split(":")[1].capitalize(), CUENTA if c != "practica:rota" else "ro…@practica.test") for c in cuentas]
            return entrega.entregar(lista, MESES, registro, carpeta, entrar, entrega.Destino(drive.url, "clave-inventada"),
                                    **{"decir": lambda *_: None, "hoy": hoy, "espera": 3, **mas})
        yield type("Todo", (), {"portal": portal, "drive": drive, "registro": registro, "carpeta": carpeta, "entradas": entradas,
                                "correr": staticmethod(correr)})
        navegador.close()
    drive.apagar()
    portal.apagar()


def _estados(r):
    return [(f["mes"], f["factura"], f["recibo"]) for f in r["entregas"]]


COMPLETO = [("2026-10", "en Drive", "en Drive"), ("2026-11", "en Drive", "en Drive")]


@pytest.mark.parametrize("forma", ["descarga", "pestana", "pagina", "misma", "encima", "encima_boton"])
def test_deja_la_factura_y_el_recibo_en_su_carpeta(todo, forma):
    todo.portal.recibo = forma
    r = todo.correr()
    assert _estados(r) == COMPLETO and r["estado"] == "completado"
    assert todo.drive.orden == [("Practica", m, "Ana", n) for m, f in (("2026-10", "9990000002"), ("2026-11", "9990000003"))
                                for n in (f"Factura-{f}.pdf", f"Recibo-{f}.pdf")]


def test_la_segunda_vez_ni_entra_a_la_cuenta(todo):
    todo.correr()
    bajado = (todo.portal.descargas, todo.portal.recibos_bajados)
    r = todo.correr()
    assert _estados(r) == COMPLETO and todo.entradas == ["practica:ana"]
    assert (todo.portal.descargas, todo.portal.recibos_bajados) == bajado and len(todo.drive.orden) == 4


def test_si_ya_tenia_la_factura_solo_trae_el_recibo(todo):
    todo.portal.recibo = None
    r = todo.correr()
    assert _estados(r) == [("2026-10", "en Drive", "falta"), ("2026-11", "en Drive", "falta")] and r["estado"] == "incompleto"
    descargas, todo.portal.recibo = todo.portal.descargas, "pestana"
    assert _estados(todo.correr()) == COMPLETO
    assert todo.portal.descargas == descargas and len(todo.drive.orden) == 4


def test_solo_los_meses_pedidos(todo):
    todo.correr()
    assert todo.portal.descargas == 2 and {r[1] for r in todo.drive.orden} == set(MESES)


def test_un_recibo_de_otra_factura_no_se_sube(todo):
    todo.portal.recibo_ajeno = True
    r = todo.correr()
    assert _estados(r) == [("2026-10", "en Drive", "por revisar"), ("2026-11", "en Drive", "por revisar")]
    assert all(n.startswith("Factura") for *_, n in todo.drive.orden)
    assert "no corresponde" in r["entregas"][0]["motivo"]


def test_el_recibo_de_otro_mes_no_pasa_aunque_el_pedido_y_el_valor_sean_iguales(todo):
    todo.portal.recibo_sin_numero, todo.portal.recibo_de = True, 2  # siempre entrega el de octubre
    r = todo.correr()
    assert _estados(r) == [("2026-10", "en Drive", "en Drive"), ("2026-11", "en Drive", "por revisar")]
    assert [x for x in todo.drive.orden if x[3].startswith("Recibo")] == [("Practica", "2026-10", "Ana", "Recibo-9990000002.pdf")]


@pytest.mark.parametrize("numeros", [True, False])
def test_el_mes_se_comprueba_con_el_numero_o_con_la_fecha(todo, numeros):
    todo.portal.recibo_sin_numero = numeros
    assert _estados(todo.correr()) == COMPLETO


def test_el_mismo_archivo_no_sirve_para_dos_facturas(todo, monkeypatch):
    todo.portal.recibo_de = 2
    monkeypatch.setattr(entrega, "comprobar", lambda *_: None)
    monkeypatch.setattr(entrega, "traer", lambda *_: (b"%PDF-1.4 el mismo", None))
    r = todo.correr()
    assert _estados(r)[1] == ("2026-11", "en Drive", "por revisar") and "ya es de otra" in r["entregas"][1]["motivo"]


def test_un_recibo_en_gris_se_dice_sin_hacer_clic(todo):
    todo.portal.en_gris = {2}
    r = todo.correr()
    assert _estados(r) == [("2026-10", "en Drive", "falta"), ("2026-11", "en Drive", "en Drive")]
    assert "desactivado" in r["entregas"][0]["motivo"] and todo.portal.recibos_bajados == 1


@pytest.mark.parametrize("gris", [set(), {2}])
def test_encuentra_el_recibo_por_lo_que_dice_al_pasar_el_cursor(todo, gris):
    todo.portal.solo_al_pasar, todo.portal.en_gris = True, gris
    r = todo.correr()
    assert r["entregas"][1]["recibo"] == "en Drive" and r["entregas"][0]["recibo"] == ("falta" if gris else "en Drive")


@pytest.mark.parametrize("texto, bien", [
    ("12/11/2026", True), ("11/12/2026", True), ("11/11/2026", False), ("Dec 12, 2026", True), ("11 de diciembre de 2026", True),
    ("11 nov 2026 - 10 dic 2026", False), ("11 dic 2026 - 10 ene 2027", True), ("", False)])
def test_la_fecha_dice_de_que_mes_es(monkeypatch, texto, bien):
    from integraciones.cuentas import recibo
    monkeypatch.setattr(recibo, "leer_documento", lambda *_: {"texto": f"AB1 US$10.70 {texto}"})
    factura = {"numero": "99", "pedido": "AB1", "fecha": "2026-12-11", "total": "10.70"}
    assert (recibo.comprobar(b"", factura) is None) is bien


def test_si_el_clic_de_la_factura_se_traba_lo_intenta_una_vez_mas(todo, monkeypatch):
    from playwright.sync_api import TimeoutError as Tarda
    de_verdad, fallos = entrega.bajar_una, []

    def trabada(*a):
        if len(fallos) < 1:
            fallos.append(1)
            raise Tarda("trabado")
        return de_verdad(*a)
    monkeypatch.setattr(entrega, "bajar_una", trabada)
    assert _estados(todo.correr()) == COMPLETO and todo.portal.descargas == 2


@pytest.mark.parametrize("fila", [True, "Pagado<br>US$10.70<br>23 nov 2026<br>Pedido AB00000000000CUS", "23/11/2026<br>US$10.70", "Nov 23, 2026"])
@pytest.mark.parametrize("ya_bajada", [False, True])
def test_una_cuenta_con_una_sola_factura(todo, ya_bajada, fila):
    todo.portal.solo_una = fila
    if ya_bajada:  # se bajó antes, cuando la clave salía del encabezado de la página
        todo.carpeta.mkdir(parents=True)
        (todo.carpeta / "vieja.pdf").write_bytes(b"%PDF-1.4 vieja")
        todo.registro.guardar("practica", CUENTA, "Factura e historial|x|y", {"fecha": date(2026, 11, 23), "numero": "9990000003",
                              "pedido": portal_practica._pedido(0), "total": 10.7}, "vieja.pdf")
    r = todo.correr()
    assert _estados(r) == [("2026-10", "no hay", "no hay"), ("2026-11", "en Drive", "en Drive")] and r["estado"] == "completado"
    assert todo.portal.descargas == (0 if ya_bajada else 1)


def test_si_no_entiende_la_unica_fila_dice_su_forma_sin_datos(todo):
    todo.portal.solo_una, avisos = "Total 10.70 de Ana", []
    r = todo.correr(decir=avisos.append)
    assert "no se entendió" in r["entregas"][1]["motivo"]
    assert any("aaaaa 99.99 aa aaa" in a for a in avisos) and not any("10.70" in a for a in avisos)


def test_la_fecha_de_pago_como_la_escribe_adobe_en_espanol():
    from integraciones.cuentas.recibo import leer_pago
    texto = "Fecha de factura 18 dic 2026\nPagado 19 dic 2026, 3:00 p. m. GMT-5\nVisa terminada en 4242"
    assert leer_pago(texto) == {"tarjeta": "4242", "pagado": "2026-12-19"}


def test_en_ingles_tambien(todo):
    todo.portal.ingles, todo.portal.boton_en = True, "Download PDF"
    assert _estados(todo.correr()) == COMPLETO


def test_si_la_lista_no_carga_lo_dice(todo):
    todo.portal.ingles, todo.portal.boton_en = True, "Otra cosa"
    r = todo.correr()
    assert r["estado"] == "ninguna" and "lista de facturas" in r["entregas"][0]["motivo"]


def test_una_cuenta_que_falla_no_frena_a_la_siguiente(todo):
    r = todo.correr(("practica:rota", "practica:ana"))
    assert todo.entradas == ["practica:rota", "practica:ana"] and r["estado"] == "incompleto"
    assert [(f["cuenta"], f["factura"]) for f in r["entregas"]] == [("Rota", "falta")] * 2 + [("Ana", "en Drive")] * 2
    assert "clave" in r["entregas"][0]["motivo"]


def test_si_drive_falla_la_proxima_solo_sube(todo):
    todo.correr(("practica:ana",), antes_de_subir=lambda: setattr(todo.drive, "falla", True))
    assert not todo.drive.guardado
    todo.drive.falla = False
    descargas = todo.portal.descargas
    assert _estados(todo.correr()) == COMPLETO
    assert todo.entradas == ["practica:ana"] and todo.portal.descargas == descargas


@pytest.mark.parametrize("arreglo", ["falla", "escribe"])
def test_si_no_se_puede_guardar_no_entra_a_ninguna_cuenta(todo, arreglo):
    setattr(todo.drive, arreglo, arreglo == "falla")
    r = todo.correr()
    assert r["estado"] == "sin_drive" and todo.entradas == []


def test_volver_a_bajar_solo_si_se_pide(todo):
    todo.correr()
    antes = todo.portal.recibos_bajados
    r = todo.correr(otra_vez={"recibo"})
    assert todo.portal.recibos_bajados == antes + 2 and _estados(r) == COMPLETO
    assert len(todo.drive.guardado) == 4  # era el mismo pago: no se agrega nada


def test_no_entra_antes_de_su_dia_de_cobro(todo):
    todo.registro.guardar("practica", CUENTA, "vieja", {"fecha": date(2026, 9, 30), "numero": "1"}, "1.pdf")
    r = todo.correr(hoy=date(2026, 10, 30))
    assert todo.entradas == [] and _estados(r) == [("2026-10", "aún no toca", "aún no toca"), ("2026-11", "aún no toca", "aún no toca")]


@pytest.mark.parametrize("ultima, mes, dia", [(date(2026, 10, 31), "2026-11", date(2026, 11, 30)), (date(2026, 11, 15), "2026-12", date(2026, 12, 15)),
                                              (date(2026, 12, 30), "2027-02", date(2027, 2, 28))])
def test_el_dia_de_cobro_que_viene(ultima, mes, dia):
    assert entrega.dia_de_cobro([ultima], mes) == dia


def test_el_estado_queda_en_la_memoria_y_no_trae_importes(todo):
    r = todo.correr()
    assert "10.70" not in json.dumps(r) and CUENTA not in json.dumps(r["entregas"])
    assert [(f["cuenta"], f["mes"], f["recibo"]) for f in todo.registro.entregas()] == [("Ana", "2026-10", "en Drive"), ("Ana", "2026-11", "en Drive")]


def test_la_lista_de_cuentas(tmp_path):
    lista = tmp_path / "entrega.txt"
    lista.write_text("# nota\nadobe:ana = Ana\nadobe:uno\nadobe:dos = Dos ! clave rechazada\n")
    assert entrega.leer_lista(lista) == ([("adobe:ana", "Ana"), ("adobe:uno", "Uno")], [("adobe:dos", "Dos", "clave rechazada")])


def test_la_hoja_entrega_del_excel(todo, tmp_path):
    from openpyxl import load_workbook
    from sincronizar_facturas import sincronizar

    todo.correr()
    sincronizar(todo.registro, tmp_path / "Facturas.xlsx")
    filas = list(load_workbook(tmp_path / "Facturas.xlsx")["Entrega"].iter_rows(min_row=2, max_col=4, values_only=True))
    assert filas == [("Ana", "2026-10", "en Drive", "en Drive"), ("Ana", "2026-11", "en Drive", "en Drive")]
    hoja = load_workbook(tmp_path / "Facturas.xlsx")["Entrega"]
    titulos, *datos = hoja.iter_rows(values_only=True)
    ultima = dict(zip(titulos, datos[-1], strict=True))
    assert (ultima["Numero"], ultima["Tarjeta"], ultima["Pagado"], float(ultima["Total"])) == ("9990000003", "4242", "2026-11-23", 10.7)


def test_un_recibo_ya_bajado_se_completa_sin_entrar(todo):
    todo.correr()
    todo.registro._sql("UPDATE recibos SET tarjeta = NULL, pagado = NULL")
    entradas = len(todo.entradas)
    todo.correr()
    assert len(todo.entradas) == entradas
    assert {f["tarjeta"] for f in todo.registro.entregas_con_pago()} == {"4242"}


@pytest.mark.parametrize("texto, tarjeta, pagado", [
    ("Paid on Dec 1, 2026\nVisa ending in 4242", "4242", "2026-12-01"),
    ("Fecha de pago: 01-DEC-2026\nMastercard terminada en 0042", "0042", "2026-12-01"),
    ("Payment method: Visa **** **** **** 4242", "4242", None),
    ("Visa 4242", "4242", None),
    ("Paid by credit card\nInvoice 9990004242\n2026", None, None),
    ("Visa **** 4242\nMastercard **** 1111", None, None),  # dos tarjetas: no se adivina
    ("Payment date: 03/04/2026", None, None),  # no se sabe cuál es el mes
    ("Visa\n2026-12-01", None, None)])
def test_lee_la_tarjeta_y_el_dia_solo_si_estan_claros(texto, tarjeta, pagado):
    from integraciones.cuentas.recibo import leer_pago
    assert leer_pago(texto) == {"tarjeta": tarjeta, "pagado": pagado}


def test_sin_la_clave_de_drive_no_se_entra(monkeypatch, tmp_path):
    from agente_millas import SinAcceso

    from integraciones.cuentas import correr

    lista = tmp_path / "entrega.txt"
    lista.write_text("adobe:ana = Ana\n")

    def sin_clave(_):
        raise SinAcceso("no")
    monkeypatch.setattr(correr, "LISTA_ENTREGA", lista)
    monkeypatch.setattr(correr, "acceso_guardado", sin_clave)
    monkeypatch.setenv("FACTURAS_BASE", str(tmp_path / "facturas"))
    assert correr.entregar_suscripciones(["2026-11"])["estado"] == "sin_drive"
    assert "no empezó" in correr.registro().novedades()[-1]["mensaje"]
    assert correr.entregar_suscripciones(["noviembre"])["estado"] == "sin_meses"
    assert correr.entregar_suscripciones(["2026-11"], ["adobe:otra"])["estado"] == "sin_cuentas"


def test_la_bitacora_cuenta_que_fallo_y_despues_salio_bien(todo):
    from integraciones.cuentas.novedades import limpiar
    todo.portal.solo_una, dicho = "Total 10.70 de Ana", []
    todo.correr(decir=dicho.append)
    todo.portal.solo_una = True
    todo.correr(decir=dicho.append)
    historia = todo.registro.novedades()
    de_noviembre = [n["tipo"] for n in historia if n["mes"] == "2026-11"]
    assert de_noviembre == ["falta", "listo"]
    assert [n["mensaje"] for n in historia] == [limpiar(d.split(" · ", 1)[1]) for d in dicho]  # lo mismo que salió en pantalla
    assert not any("10.70" in n["mensaje"] or "http" in n["mensaje"] for n in historia)


def test_si_la_bitacora_no_se_puede_escribir_la_entrega_sigue(todo):
    todo.registro._sql("DROP TABLE novedades")
    assert _estados(todo.correr()) == COMPLETO
