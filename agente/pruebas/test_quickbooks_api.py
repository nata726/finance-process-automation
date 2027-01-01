"""La lectura de QuickBooks por su API, contra un servidor inventado que cambia la clave de renovación en cada uso.

Es el caso más estricto: el proveedor la cambia cada 24 horas. Sin red, sin Llavero y sin compañías reales.
"""

import json
import os
import socket
import threading
import urllib.error
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import pytest

from integraciones.conectores import quickbooks_api as qb

COMPANIA = "1000000000000000001"
CUENTAS = [{"Id": "1", "Name": "Checking", "AccountType": "Bank"}, {"Id": "2", "Name": "Visa", "AccountType": "Credit Card"},
           {"Id": "7", "Name": "Uncategorized Expense", "AccountType": "Expense"},
           {"Id": "8", "Name": "Uncategorized Income", "AccountType": "Income"},
           {"Id": "9", "Name": "Meals", "AccountType": "Expense"}]


def _fila(*valores):
    return {"type": "Data", "ColData": [{"value": v} for v in valores]}


MAYOR = {"Header": {"ReportName": "GeneralLedger", "Option": [{"Name": "NoReportData", "Value": "false"}]}, "Rows": {"Row": [
    {"type": "Section", "Header": {"ColData": [{"value": "Uncategorized Expense", "id": "7"}]},
     "Rows": {"Row": [_fila("Beginning Balance", ""), _fila("2026-12-02", "Expense"), _fila("2026-12-09", "Expense")]},
     "Summary": {"ColData": [{"value": "Total for Uncategorized Expense"}]}}]}}


class Intuit:
    """Servidor inventado. Guarda la clave vigente y anota cada llamada."""

    def __init__(self):
        self.vigente, self.usos, self.accesos, self.pedidos = "renueva-0", 0, set(), []
        self.cuentas, self.mayor, self.responde, self.app_mala = CUENTAS, MAYOR, None, False
        turno, yo = threading.Lock(), self

        class Respuesta(BaseHTTPRequestHandler):
            def log_message(self, *_):
                pass

            def _dar(self, codigo, dato, **cabeceras):
                cuerpo = json.dumps(dato).encode()
                self.send_response(codigo)
                for nombre, valor in cabeceras.items():
                    self.send_header(nombre, valor)
                self.send_header("Content-Length", str(len(cuerpo)))
                self.end_headers()
                self.wfile.write(cuerpo)

            def do_POST(self):
                cuerpo = dict(urllib.parse.parse_qsl(self.rfile.read(int(self.headers["Content-Length"])).decode()))
                with turno:
                    yo.pedidos.append(("POST", self.path, cuerpo))
                    if self.path != "/token" or not self.headers["Authorization"].startswith("Basic "):
                        return self._dar(400, {"error": "invalid_request"})
                    if yo.app_mala:
                        return self._dar(401, {"error": "invalid_client"})
                    bien = cuerpo.get("code") == "codigo-1" if cuerpo["grant_type"] == "authorization_code" else cuerpo["refresh_token"] == yo.vigente
                    if not bien:
                        return self._dar(400, {"error": "invalid_grant"})
                    yo.usos += 1
                    yo.vigente = f"renueva-{yo.usos}"
                    yo.accesos.add(f"acceso-{yo.usos}")
                    self._dar(200, {"access_token": f"acceso-{yo.usos}", "refresh_token": yo.vigente, "expires_in": 3600,
                                    "x_refresh_token_expires_in": 8640000})

            def do_GET(self):
                partes = urllib.parse.urlsplit(self.path)
                consulta = dict(urllib.parse.parse_qsl(partes.query))
                yo.pedidos.append(("GET", partes.path, consulta))
                if yo.responde:
                    return self._dar(*yo.responde[:2], **(yo.responde[2] if len(yo.responde) > 2 else {}))
                if self.headers.get("Authorization", "").removeprefix("Bearer ") not in yo.accesos:
                    return self._dar(401, {"Fault": {"type": "AUTHENTICATION"}})
                if partes.path.endswith(f"/companyinfo/{COMPANIA}"):
                    return self._dar(200, {"CompanyInfo": {"CompanyName": "Compañía inventada", "Country": "US"}})
                if partes.path.endswith("/query"):
                    desde = int(consulta["query"].lower().split("startposition ")[1].split()[0]) - 1
                    pagina = yo.cuentas[desde:desde + 1000]
                    return self._dar(200, {"QueryResponse": {"Account": pagina} if pagina else {}})
                self._dar(200, yo.mayor)

        self.servidor = ThreadingHTTPServer(("127.0.0.1", 0), Respuesta)
        threading.Thread(target=self.servidor.serve_forever, args=(0.02,), daemon=True).start()
        url = f"http://127.0.0.1:{self.servidor.server_port}"
        self.sitios = {"autorizar": "https://appcenter.intuit.com/connect/oauth2", "claves": f"{url}/token", "api": url}


class LlaveroDeMemoria:
    def __init__(self, todo, cuenta):
        self.todo, self.cuenta = todo, cuenta

    def leer(self):
        return self.todo.get(self.cuenta)

    def guardar(self, dato):
        self.todo[self.cuenta] = dato


@pytest.fixture
def intuit(monkeypatch):
    falso = Intuit()
    monkeypatch.setitem(qb.SITIOS, "desarrollo", falso.sitios)
    with socket.socket() as libre:  # un puerto propio: el de verdad puede estar esperando a una persona
        libre.bind(("127.0.0.1", 0))
        puerto = libre.getsockname()[1]
    monkeypatch.setattr(qb, "PUERTO", puerto)
    monkeypatch.setattr(qb, "VUELTA_LOCAL", f"http://localhost:{puerto}/quickbooks")
    yield falso
    falso.servidor.shutdown()
    falso.servidor.server_close()


@pytest.fixture
def claves(monkeypatch, tmp_path):
    todo = {COMPANIA: {"refresh_token": "renueva-0"}}
    for nombre in [n for n in os.environ if n.startswith("QUICKBOOKS_")]:
        monkeypatch.delenv(nombre)
    env = tmp_path / "env" / ".env"
    env.parent.mkdir()
    env.write_text("# inventado\nQUICKBOOKS_DESARROLLO_CLIENT_ID=id-inventado\nQUICKBOOKS_DESARROLLO_CLIENT_SECRET=\"secreto-inventado\"\n"
                   "QUICKBOOKS_PRODUCCION_CLIENT_ID=\nQUICKBOOKS_PRODUCCION_CLIENT_SECRET=\n")
    monkeypatch.setattr(qb, "ENV", env)
    monkeypatch.setattr(qb, "_llavero", lambda entorno, cuenta: LlaveroDeMemoria(todo, cuenta))
    monkeypatch.setenv("QUICKBOOKS_BASE", str(tmp_path / "base"))
    return todo


def test_guarda_la_ultima_clave_antes_de_consultar(intuit, claves):
    intuit.responde = (500, {})
    with pytest.raises(qb.NoDisponible):
        qb.QuickBooks("desarrollo", COMPANIA).compania()
    assert claves[COMPANIA]["refresh_token"] == intuit.vigente == "renueva-1"


def test_varias_consultas_usan_un_solo_acceso_y_la_siguiente_corrida_sigue_entrando(intuit, claves):
    uno = qb.QuickBooks("desarrollo", COMPANIA)
    uno.compania(), uno.cuentas()
    assert intuit.usos == 1  # se renueva al vencer, no en cada consulta
    assert qb.QuickBooks("desarrollo", COMPANIA).compania()["nombre"] == "Compañía inventada"
    assert claves[COMPANIA]["refresh_token"] == intuit.vigente


def test_dos_a_la_vez_no_se_pisan_la_clave(intuit, claves):
    with ThreadPoolExecutor(8) as varios:
        nombres = list(varios.map(lambda _: qb.QuickBooks("desarrollo", COMPANIA).compania()["nombre"], range(8)))
    assert nombres == ["Compañía inventada"] * 8 and claves[COMPANIA]["refresh_token"] == intuit.vigente


def test_si_el_acceso_vencio_se_renueva_una_vez_y_no_insiste(intuit, claves):
    conexion = qb.QuickBooks("desarrollo", COMPANIA)
    conexion.compania()
    intuit.accesos.clear()
    assert conexion.compania()["nombre"] == "Compañía inventada" and intuit.usos == 2
    intuit.responde = (401, {})
    with pytest.raises(qb.SinPermiso):
        conexion.compania()
    assert intuit.usos == 3


def test_una_clave_vieja_pide_conectar_de_nuevo_sin_mostrarla(intuit, claves):
    claves[COMPANIA] = {"refresh_token": "renueva-vieja"}
    with pytest.raises(qb.SinPermiso) as error:
        qb.QuickBooks("desarrollo", COMPANIA).compania()
    assert "conectar" in str(error.value) and "vieja" not in str(error.value) and "secreto" not in str(error.value)
    assert len([p for p in intuit.pedidos if p[0] == "POST"]) == 1


def test_si_los_datos_de_la_aplicacion_estan_mal_no_pide_conectar_de_nuevo(intuit, claves):
    intuit.app_mala = True
    with pytest.raises(qb.SinPermiso, match=r"\.env") as error:
        qb.QuickBooks("desarrollo", COMPANIA).compania()
    assert "conectar" not in str(error.value) and claves[COMPANIA] == {"refresh_token": "renueva-0"}
    claves.pop(COMPANIA)
    with pytest.raises(qb.SinPermiso, match=r"\.env"):
        qb.conectar("desarrollo", _navegador()[0], espera=5)


def test_solo_lee_y_lo_que_no_esta_en_la_lista_no_sale(intuit, claves):
    conexion = qb.QuickBooks("desarrollo", COMPANIA)
    conexion.compania(), conexion.cuentas(), conexion.sin_categorizar("2026-12-01", "2026-12-30")
    assert {p[1] for p in intuit.pedidos if p[0] == "POST"} == {"/token"}
    antes = len(intuit.pedidos)
    for ruta in ("purchase", "purchase?operation=delete", "../otra/companyinfo", "reports/ProfitAndLoss", "batch"):
        with pytest.raises(ValueError):
            conexion._leer(ruta)
    assert len(intuit.pedidos) == antes


def test_no_sigue_un_reenvio_a_otro_sitio(intuit, claves):
    intuit.responde = (302, {}, {"Location": f"{intuit.sitios['api']}/robo"})
    with pytest.raises(qb.NoDisponible):
        qb.QuickBooks("desarrollo", COMPANIA).compania()
    assert not [p for p in intuit.pedidos if p[1] == "/robo"]


def test_las_cuentas_llegan_completas_aunque_pasen_de_una_pagina(intuit, claves):
    intuit.cuentas = [{"Id": str(n), "Name": f"Cuenta {n}", "AccountType": "Expense"} for n in range(1, 2001)]
    assert len(qb.QuickBooks("desarrollo", COMPANIA).cuentas()) == 2000


def test_cuenta_lo_asentado_sin_categoria_por_cuenta_y_no_lo_llama_pendiente(intuit, claves):
    dato = qb.QuickBooks("desarrollo", COMPANIA).sin_categorizar("2026-12-01", "2026-12-30")
    assert dato["por_cuenta"] == {"Uncategorized Expense": 2, "Uncategorized Income": 0} and dato["total"] == 2
    assert dato["pendientes_del_banco"] is None  # sin dato, que no es cero
    consulta = next(p[2] for p in intuit.pedidos if p[1].endswith("GeneralLedger"))
    assert consulta["account"] == "7,8" and consulta["start_date"] == "2026-12-01"


@pytest.mark.parametrize("mayor", [{}, {"Header": {"ReportName": "GeneralLedger", "Option": []}},
                                   {"Fault": {"Error": []}}])
def test_un_informe_incompleto_no_se_lee_como_cero(intuit, claves, mayor):
    intuit.mayor = mayor
    with pytest.raises(qb.NoDisponible):
        qb.QuickBooks("desarrollo", COMPANIA).sin_categorizar("2026-12-01", "2026-12-30")


def test_sin_cuentas_sin_categoria_o_sin_movimientos_el_total_es_cero(intuit, claves):
    intuit.mayor = {"Header": {"ReportName": "GeneralLedger", "Option": [{"Name": "NoReportData", "Value": "true"}]}, "Rows": {}}
    assert qb.QuickBooks("desarrollo", COMPANIA).sin_categorizar("2026-12-01", "2026-12-30")["total"] == 0
    intuit.cuentas = CUENTAS[:2]
    assert qb.QuickBooks("desarrollo", COMPANIA).sin_categorizar("2026-12-01", "2026-12-30") == {
        "desde": "2026-12-01", "hasta": "2026-12-30", "por_cuenta": {}, "total": 0, "pendientes_del_banco": None}


@pytest.mark.parametrize("codigo", [429, 503])
def test_si_el_sitio_pide_esperar_no_insiste(intuit, claves, codigo):
    intuit.responde = (codigo, {})
    with pytest.raises(qb.NoDisponible):
        qb.QuickBooks("desarrollo", COMPANIA).compania()
    assert len([p for p in intuit.pedidos if p[0] == "GET"]) == 1


def _navegador(cambios=None, ruido=False):
    """La persona autoriza y su navegador vuelve a la dirección registrada."""
    visto = {}

    def abrir(url):
        visto.update(urllib.parse.parse_qsl(urllib.parse.urlsplit(url).query))
        vuelta = {"code": "codigo-1", "realmId": COMPANIA, "state": visto["state"], **(cambios or {})}

        def volver():
            if ruido:
                try:
                    urllib.request.urlopen(f"http://127.0.0.1:{qb.PUERTO}/favicon.ico", timeout=5)
                except urllib.error.HTTPError:
                    pass
            try:
                urllib.request.urlopen(visto["redirect_uri"].replace("localhost", "127.0.0.1") + "?" + urllib.parse.urlencode(vuelta), timeout=5)
            except urllib.error.HTTPError:
                pass
        threading.Thread(target=volver, daemon=True).start()
    return abrir, visto


def test_conectar_en_desarrollo_guarda_la_compania(intuit, claves, tmp_path):
    claves.pop(COMPANIA)
    abrir, visto = _navegador(ruido=True)
    assert qb.conectar("desarrollo", abrir, espera=5) == {"compania": COMPANIA, "nombre": "Compañía inventada"}
    assert visto["scope"] == "com.intuit.quickbooks.accounting"  # solo contabilidad: ni pagos ni nómina
    assert claves[COMPANIA] == {"refresh_token": intuit.vigente}
    assert qb.conectadas("desarrollo") == {COMPANIA: "Compañía inventada"}
    escrito = "".join(a.read_text() for a in (tmp_path / "base").rglob("*") if a.is_file())
    assert "renueva" not in escrito and "acceso-" not in escrito and "secreto" not in escrito


@pytest.mark.parametrize("cambios", [{"state": "otro"}, {"realmId": "../1"}, {"code": "", "error": "access_denied"}])
def test_una_vuelta_que_no_es_la_pedida_no_conecta(intuit, claves, cambios):
    claves.pop(COMPANIA)
    abrir, _ = _navegador(cambios)
    with pytest.raises(qb.SinPermiso):
        qb.conectar("desarrollo", abrir, espera=1)
    assert COMPANIA not in claves and intuit.usos == 0


def test_si_ya_hay_una_conexion_esperando_lo_dice_sin_abrir_otra(intuit, claves):
    abiertas = []
    with socket.socket() as otra:
        otra.bind(("127.0.0.1", qb.PUERTO))
        otra.listen()
        with pytest.raises(qb.NoDisponible, match="otra conexión"):
            qb.conectar("desarrollo", abiertas.append, espera=1)
    assert not abiertas


def test_en_produccion_la_persona_pega_la_direccion_de_vuelta(intuit, claves, monkeypatch):
    monkeypatch.setitem(qb.SITIOS, "produccion", intuit.sitios)
    claves.pop(COMPANIA)
    for nombre, valor in {"CLIENT_ID": "id", "CLIENT_SECRET": "secreto", "VUELTA": "https://ejemplo.test/quickbooks"}.items():
        monkeypatch.setenv(f"QUICKBOOKS_PRODUCCION_{nombre}", valor)  # en el servidor llegan como variables
    visto = {}
    hecho = qb.conectar("produccion", lambda url: visto.update(urllib.parse.parse_qsl(urllib.parse.urlsplit(url).query)),
                        pegar=lambda: f"https://ejemplo.test/quickbooks?code=codigo-1&realmId={COMPANIA}&state={visto['state']}")
    assert hecho["compania"] == COMPANIA and visto["redirect_uri"] == "https://ejemplo.test/quickbooks"


def test_los_datos_de_desarrollo_nunca_sirven_para_produccion(claves):
    with pytest.raises(qb.SinPermiso, match="QUICKBOOKS_PRODUCCION_CLIENT_ID"):
        qb.conectar("produccion", lambda _: None)


def test_sin_archivo_env_lo_dice(claves):
    qb.ENV.unlink()
    with pytest.raises(qb.SinPermiso, match=r"\.env"):
        qb.conectar("desarrollo", lambda _: None)


def test_la_orden_probar_cuenta_sin_mostrar_importes_ni_claves(intuit, claves, capsys):
    qb._anotar("desarrollo", COMPANIA, "Compañía inventada")
    assert qb.principal(["probar"]) == 0
    dicho = capsys.readouterr().out
    assert "Compañía inventada" in dicho and "Sin categoría, ya asentado: 2" in dicho and "sin dato" in dicho
    assert not any(s in dicho for s in ("renueva", "acceso-", "secreto", COMPANIA))


def test_leer_todas_junta_lo_leido_y_una_falla_no_es_cero(intuit, claves):
    qb._anotar("desarrollo", COMPANIA, "Compañía inventada")
    qb._anotar("desarrollo", "999", "Otra sin clave")
    bien, mal = qb.leer_todas("desarrollo")
    assert (bien["nombre"], bien["cuentas"], bien["banco_y_tarjeta"]) == ("Compañía inventada", 5, 2)
    assert bien["asentado_sin_categoria"]["total"] == 2
    assert mal["nombre"] == "Otra sin clave" and "conectar" in mal["sin_dato"] and "asentado_sin_categoria" not in mal


# --- Lo que ve el agente --------------------------------------------------------------------------------

CLAVE = "clave-de-prueba-que-no-sirve-fuera"


def _servicio(tmp_path, leer=None):
    from starlette.testclient import TestClient
    from test_millas import LectorFalso

    from servicio.app import crear_app
    return TestClient(crear_app(tmp_path / "s", CLAVE, lector_millas=LectorFalso(), practica=False, leer_quickbooks=leer))


def test_el_servicio_rotula_la_compania_de_prueba_como_practica(intuit, claves, tmp_path):
    qb._anotar("desarrollo", COMPANIA, "Compañía inventada")
    cliente = _servicio(tmp_path)
    assert cliente.get("/quickbooks").status_code == 401
    dato = cliente.get("/quickbooks", headers={"Authorization": f"Bearer {CLAVE}"}).json()
    assert dato["origen"] == "practica" and "de prueba" in dato["aviso"] and dato["estado"] == "leido"
    assert dato["companias"][0]["asentado_sin_categoria"]["total"] == 2 and dato["pendientes_del_banco"] is None
    assert COMPANIA not in json.dumps(dato) and "renueva" not in json.dumps(dato)


def test_el_servicio_dice_si_nadie_ha_conectado(claves, tmp_path):
    dato = _servicio(tmp_path).get("/quickbooks", headers={"Authorization": f"Bearer {CLAVE}"}).json()
    assert dato["estado"] == "sin_conexion" and "companias" not in dato


def test_leer_quickbooks_no_convierte_el_reporte_de_los_lunes_en_uno_con_fuente(claves, tmp_path):
    cliente = _servicio(tmp_path, leer=lambda: [{"nombre": "Una", "cuentas": 1, "banco_y_tarjeta": 0}])
    assert "quickbooks" not in cliente.get("/fuentes", headers={"Authorization": f"Bearer {CLAVE}"}).json()["fuentes"]
