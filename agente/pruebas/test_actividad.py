"""Lo que cuenta el agente de su propio trabajo, el Excel y la hoja de seguimiento dicen lo mismo, y sale del registro. Datos inventados."""

import json
import threading
from datetime import date
from http.server import BaseHTTPRequestHandler, HTTPServer

import pytest
from openpyxl import load_workbook
from starlette.testclient import TestClient
from test_multicuenta import bajar

from integraciones.cuentas import actividad, correr, seguimiento
from integraciones.cuentas.navegacion import enmascarar
from integraciones.cuentas.novedades import pidiendo
from integraciones.cuentas.registro import Registro
from procesos.sincronizar_facturas import sincronizar
from servicio.app import crear_app

ANA, CLAVE = "ana@empresa.test", "clave-inventada-de-prueba"


@pytest.fixture
def reg(tmp_path):
    return Registro(tmp_path / "facturas.sqlite")


def entrar(reg, cuenta="adobe:ana", estado="completado", hechos=("visita", "autenticacion_iniciada", "acceso_confirmado"), **datos):
    def hacer(propio):
        for h in hechos:
            propio.anotar_hecho(h, evidencia="credencial" if h == "acceso_confirmado" else None, responsable="agente")
        return {"estado": estado, **datos}
    with pidiendo("chat"):
        return correr.con_traza(Registro(reg._ruta), cuenta, hacer)["corrida"]  # quién lo pidió se lee al abrir el registro


def salida(reg, corrida=None, **mas):
    return reg.preparar_salida(**{**dict(destino="suscripciones", proveedor="adobe", cuenta="adobe:ana", periodo="2026-11", tipo="factura", referencia="1", clave="c1",
                                         carpeta="Ana", nombre="Factura-1.pdf", archivo="factura-1.pdf", huella="a" * 64, corrida=corrida), **mas})


def test_cuenta_accesos_y_no_corridas(reg):
    entrar(reg, nuevas=2, ya_estaban=1)
    entrar(reg, estado="sin_ventana", hechos=())
    entrar(reg, "adobe:beto", "clave_rechazada", ("visita", "autenticacion_iniciada", "acceso_rechazado"))
    r = actividad.ver(reg)
    assert (r["totales"]["corridas"], r["totales"]["visitas"], r["totales"]["autenticaciones"], r["totales"]["accesos"]) == (3, 2, 2, 1)
    assert r["entro_a"] == ["adobe:ana"]
    fila = next(f for f in r["ingresos"] if f["extraccion"] == "completado")
    assert (fila["modalidad"], fila["autenticacion"], fila["nuevos"], fila["repetidos"], fila["solicitante"]) == ("acceso guardado", "confirmado", 2, 1, "chat")
    assert next(f for f in r["ingresos"] if f["extraccion"] == "sin ventana")["modalidad"] == actividad.SIN_ABRIR


def test_de_lo_anterior_dice_sin_dato(reg):
    entrar(reg)
    reg._sql("DELETE FROM hechos")
    reg._sql("UPDATE corridas SET con_hechos = NULL")
    r = actividad.ver(reg)
    assert r["totales"]["accesos"] == "sin dato" and r["ingresos"][0]["autenticacion"] == "sin dato" and r["entro_a"] == []


def test_desde_y_cuenta_filtran(reg):
    entrar(reg)
    entrar(reg, "adobe:beto")
    assert [f["cuenta"] for f in actividad.ver(reg, cuenta="beto")["ingresos"]] == ["adobe:beto"]
    assert actividad.ver(reg, desde="2999-01-01")["totales"]["corridas"] == 0


def test_dice_desde_donde_sigue_y_si_hay_que_entrar(reg):
    c = entrar(reg)
    s = salida(reg, c)
    reg.empezar_salida(s)
    reg.anotar_cuentas([{"cuenta": "adobe:beto", "proveedor": "adobe", "carpeta": "Beto", "estado": "activa"}])
    reg.anotar_situacion([{"cuenta": "Beto", "proveedor": "adobe", "mes": "2026-11", "factura": "falta", "recibo": "aún no toca"}])
    entrar(reg, "adobe:caro", "captcha", ("visita",))
    p = {f["cuenta"]: f for f in actividad.pendientes(reg)}
    assert "comprobar en Drive" in p["adobe:ana"]["continua"] and p["adobe:ana"]["hace_falta_entrar"] == "no"
    assert p["adobe:beto"]["hace_falta_entrar"] == "sí" and "ventana" in p["adobe:caro"]["continua"]


@pytest.fixture
def quedo_viejo(reg, tmp_path):
    """Noviembre entregado y diciembre anotado como «aún no toca»; después se bajó la factura de diciembre y nadie volvió a anotar."""
    bajar(reg, tmp_path / "f", "adobe:ana", ANA, "1")
    for tipo in ("factura", "recibo"):
        reg.anotar_entrega("adobe", "c1", tipo, "https://drive.ejemplo/1")
    reg.anotar_situacion([{"cuenta": "Ana", "proveedor": "adobe", "mes": "2026-11", "factura": "en Drive", "recibo": "en Drive", "claves": "c1"},
                          {"cuenta": "Ana", "proveedor": None, "mes": "2026-12", "factura": "aún no toca", "recibo": "aún no toca"}])
    bajar(reg, tmp_path / "f", "adobe:ana", ANA, "2", "2026-12-23")
    reg._sql("DELETE FROM recibos WHERE clave = 'c2'")
    for c in reg.corridas():
        reg.cerrar_corrida(c["corrida"], estado="completado", cuenta=enmascarar(ANA))
    for tabla in ("facturas", "recibos"):  # lo bajado antes no decía su corrida: solo el correo tapado
        reg._sql(f"UPDATE {tabla} SET corrida = NULL WHERE clave = 'c1'")
    return reg


def test_si_dos_cuentas_se_ven_igual_no_se_adivina_de_quien_es_lo_viejo(quedo_viejo):
    assert {d["cuenta"] for d in actividad.documentos(quedo_viejo)} == {"adobe:ana"}
    quedo_viejo.cerrar_corrida(quedo_viejo.empezar_corrida("adobe:andrea")[1], estado="completado", cuenta=enmascarar(ANA))
    assert {(d["referencia"], d["cuenta"]) for d in actividad.documentos(quedo_viejo)} == {("1", "sin dato"), ("2", "adobe:ana")}


def test_una_cuenta_sin_acceso_sigue_en_la_lista_con_su_motivo(reg):
    reg.anotar_situacion([{"cuenta": "Dani", "proveedor": None, "mes": "2026-11", "factura": "pendiente", "recibo": "pendiente", "motivo": "Falta el acceso."}])
    p = actividad.pendientes(reg)
    assert [(f["que"], f["hace_falta_entrar"], f["motivo"]) for f in p] == [("factura pendiente", "no", "Falta el acceso."), ("recibo pendiente", "no", "Falta el acceso.")]
    assert all("persona" in f["continua"] for f in p)


def test_lo_bajado_que_falta_en_drive_es_un_pendiente_aunque_la_tabla_diga_otra_cosa(quedo_viejo):
    factura, recibo = actividad.pendientes(quedo_viejo)
    assert (factura["cuenta"], factura["periodo"], factura["que"], factura["hace_falta_entrar"]) == ("adobe:ana", "2026-12", "factura 2", "no")
    assert (recibo["cuenta"], recibo["periodo"], recibo["que"], recibo["hace_falta_entrar"]) == ("adobe:ana", "2026-12", "recibo falta", "sí")
    assert {c["cuenta"]: c["pendientes"] for c in actividad.cuentas(quedo_viejo)} == {"adobe:ana": 2}


def test_lo_que_dice_falta_y_ya_se_bajo_no_manda_a_entrar(quedo_viejo):
    quedo_viejo._sql("UPDATE entregas SET proveedor = 'adobe', factura = 'falta', recibo = 'falta' WHERE mes = '2026-12'")
    assert [(p["que"], p["hace_falta_entrar"]) for p in actividad.pendientes(quedo_viejo)] == [("factura 2", "no"), ("recibo falta", "sí")]


def test_con_dos_facturas_y_un_recibo_dice_que_falta_el_otro(quedo_viejo, tmp_path):
    bajar(quedo_viejo, tmp_path / "f", "adobe:ana", ANA, "5", "2026-12-28")
    quedo_viejo.cerrar_corrida(quedo_viejo.corridas()[0]["corrida"], estado="completado")
    assert sorted(p["que"] for p in actividad.pendientes(quedo_viejo)) == ["factura 2", "factura 5", "recibo 5", "recibo falta"]


def test_ni_los_meses_que_nadie_pidio_ni_las_cuentas_que_no_se_entregan_son_pendientes(quedo_viejo, tmp_path):
    bajar(quedo_viejo, tmp_path / "f", "adobe:ana", ANA, "3", "2026-03-23")  # historia: se baja, pero no se entrega
    bajar(quedo_viejo, tmp_path / "f", "adobe:zoe", "zoe@otra.test", "4", "2026-12-23")
    assert {(p["cuenta"], p["periodo"]) for p in actividad.pendientes(quedo_viejo) if p["periodo"]} == {("adobe:ana", "2026-12")}


def test_cuando_ya_sale_por_la_bandeja_no_se_cuenta_dos_veces(quedo_viejo):
    s = salida(quedo_viejo, periodo="2026-12", referencia="2", clave="c2")
    assert [p["que"] for p in actividad.pendientes(quedo_viejo)].count("factura 2") == 1
    quedo_viejo.confirmar_salida(s["entrega"], "creado", "https://drive.ejemplo/2", "id-2", "drive")
    assert [p["que"] for p in actividad.pendientes(quedo_viejo)] == ["recibo falta"]


def test_con_la_clave_rechazada_igual_se_entrega_lo_que_ya_se_bajo(quedo_viejo, tmp_path, monkeypatch):
    lista, visto = tmp_path / "lista.txt", []
    lista.write_text("adobe:ana = Ana\n")
    entrar(quedo_viejo, estado="clave_rechazada")
    monkeypatch.setattr(correr, "LISTA_ENTREGA", lista)
    monkeypatch.setattr(correr, "registro", lambda: quedo_viejo)
    monkeypatch.setattr(correr, "_entregar_suscripciones", lambda meses, solo, otra_vez, decir, sin_entrar=(): visto.append((meses, solo, sin_entrar)) or {
        "estado": "completado", "entregas": []})
    monkeypatch.setenv("FACTURAS_BASE", str(tmp_path / "facturas"))
    correr.entregar_lo_que_falta(lambda *_: None)
    assert visto == [(["2026-12"], ("adobe:ana",), ("adobe:ana",))]


def test_cada_documento_dice_donde_esta_y_quien_lo_comprobo(reg, tmp_path):
    bajar(reg, tmp_path / "f", "adobe:ana", ANA, "1")
    reg.anotar_entrega("adobe", "c1", "recibo", "https://drive.ejemplo/viejo")  # de antes de la bandeja
    s = salida(reg, reg.corridas()[0]["corrida"])
    reg.confirmar_salida(s["entrega"], "creado", "https://drive.ejemplo/1", "id-1", "drive")
    factura, recibo = actividad.documentos(reg)
    assert (factura["estado"], factura["creado"], factura["drive"], factura["verificacion"]) == ("en Drive", "creado", "id-1", "comprobada por Drive")
    assert (recibo["estado"], recibo["verificacion"], recibo["cuenta"]) == ("en Drive", "sin dato", "adobe:ana")
    assert "@" not in json.dumps([factura, recibo]) and "total" not in factura


def test_el_estado_de_cada_cuenta(reg, tmp_path):
    bajar(reg, tmp_path / "f", "adobe:ana", ANA, "1")
    reg.anotar_cuentas([{"cuenta": "adobe:ana", "proveedor": "adobe", "empresa": "norte", "carpeta": "Ana", "estado": "activa"},
                        {"cuenta": "adobe:dani", "proveedor": "adobe", "carpeta": "Dani", "estado": "pendiente", "motivo": "sin acceso"}])
    ana, dani = actividad.cuentas(reg)
    assert (ana["empresa"], ana["documentos"], ana["en_drive"]) == ("norte", 2, 0)
    assert (dani["situacion"], dani["ultimo_resultado"], dani["empresa"]) == ("pendiente", "nunca se ha pedido", "por confirmar")


def test_el_servicio_lo_da_con_clave_y_sin_importes(tmp_path, monkeypatch):
    monkeypatch.setenv("FACTURAS_BASE", str(tmp_path / "facturas"))
    entrar(correr.registro())
    cliente = TestClient(crear_app(tmp_path, CLAVE, hoy=lambda: date(2026, 12, 31), practica=False))
    assert cliente.get("/actividad").status_code == 401
    r = cliente.get("/actividad", params={"cuenta": "ana"}, headers={"Authorization": f"Bearer {CLAVE}"}).json()
    assert r["entro_a"] == ["adobe:ana"] and not {"total", "neto"} & set(json.dumps(r).split('"'))


def test_el_excel_trae_las_vistas_y_su_corte(reg, tmp_path):
    bajar(reg, tmp_path / "f", "adobe:ana", ANA, "1")
    reg.anotar_entrega("adobe", "c1", "factura", "https://drive.ejemplo/1")
    entrar(reg)
    r = sincronizar(reg, tmp_path / "Facturas.xlsx")
    libro = load_workbook(tmp_path / "Facturas.xlsx")
    assert {"Estado", "Ingresos", "Documentos", "Pendientes", "Corte"} <= set(libro.sheetnames)
    assert r["en_drive"] == 1  # también cuenta lo que está en la carpeta compartida
    assert {f[0].value: f[1].value for f in libro["Corte"].iter_rows(min_row=2)}["Documentos"] == 2


# --- La hoja de seguimiento ---------------------------------------------------------------------------------------

@pytest.fixture
def hoja():
    class Manejador(BaseHTTPRequestHandler):
        filas, caida, pide = {}, False, []

        def log_message(self, *_):
            pass

        def do_POST(self):
            d = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
            if Manejador.caida:
                return self.send_error(503)
            Manejador.pide.append(d)
            hechas = []
            for f in d["filas"]:
                quien = next(iter(f.values()))
                Manejador.filas[(d["hoja"], quien)] = f
                hechas.append(quien)
            datos = json.dumps({"contrato": 1, "hoja": d["hoja"], "escritas": hechas}).encode()
            self.send_response(200)
            self.send_header("Content-Length", str(len(datos)))
            self.end_headers()
            self.wfile.write(datos)
    servidor = HTTPServer(("127.0.0.1", 0), Manejador)
    threading.Thread(target=servidor.serve_forever, daemon=True).start()
    Manejador.url = f"http://127.0.0.1:{servidor.server_address[1]}/x"
    yield Manejador
    servidor.shutdown()
    servidor.server_close()


def test_si_falla_la_hoja_se_repite_solo_la_hoja(reg, tmp_path, hoja):
    bajar(reg, tmp_path / "f", "adobe:ana", ANA, "1")
    entrar(reg)
    hoja.caida = True
    antes = (len(reg.corridas()), len(reg.salidas()), len(reg.hechos()))
    assert seguimiento.actualizar(reg, hoja.url, CLAVE)["estado"] == "incompleto"
    hoja.caida = False
    assert seguimiento.actualizar(reg, hoja.url, CLAVE) == {"estado": "completado", "escritas": 3, "pendientes": 0}
    assert (len(reg.corridas()), len(reg.salidas()), len(reg.hechos())) == antes
    assert set(next(iter(hoja.filas.values()))) == set(seguimiento.TITULOS["Ingresos"].values())
    hoja.pide.clear()
    assert seguimiento.actualizar(reg, hoja.url, CLAVE)["escritas"] == 0 and hoja.pide == []


def test_lo_que_cambia_despues_actualiza_su_fila(reg, tmp_path, hoja):
    bajar(reg, tmp_path / "f", "adobe:ana", ANA, "1")
    reg.cerrar_corrida(reg.corridas()[0]["corrida"], estado="completado")
    seguimiento.actualizar(reg, hoja.url, CLAVE)
    cuantas = len(hoja.filas)
    reg.anotar_entrega("adobe", "c1", "factura", "https://drive.ejemplo/1")
    assert seguimiento.actualizar(reg, hoja.url, CLAVE)["escritas"] == 1 and len(hoja.filas) == cuantas
    assert any(f.get("Estado") == "en Drive" for f in hoja.filas.values())


def test_sin_direccion_la_hoja_esta_apagada(reg):
    assert seguimiento.actualizar(reg, "", CLAVE)["estado"] == "apagado"


def test_solo_sale_lo_que_tiene_una_carpeta_autorizada(reg):
    for mal in ({"proveedor": "gusto", "tipo": "resumen"}, {"proveedor": "uber", "tipo": "recibo"}, {"destino": "fidelidad"}, {"proveedor": "nadie"}):
        with pytest.raises(ValueError, match="carpeta autorizada"):
            salida(reg, **mal)
    assert reg.salidas() == []
