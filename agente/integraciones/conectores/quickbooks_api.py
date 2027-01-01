"""Lee QuickBooks por su API oficial, con la aplicación propia de este proyecto. Solo lee.

    uv run python -m integraciones.conectores.quickbooks_api conectar        abre QuickBooks; un administrador autoriza una compañía
    uv run python -m integraciones.conectores.quickbooks_api probar          lee cada compañía conectada y muestra recuentos

Los dos datos de la aplicación van en `integraciones/conectores/.env`, que git ignora (modelo: `integraciones/conectores/.env.example`). En el
servidor pueden llegar como variables de entorno. La clave de cada compañía cambia sola y se guarda en el Llavero.

Sin más, trabaja en `desarrollo` (compañía de prueba del proveedor). Con `--produccion` al final, en las compañías reales.

La clave. El acceso dura una hora. Para renovarlo se usa otra clave, que el proveedor cambia: la anterior deja de servir.
Por eso la aplicación es aparte de la que ya usa la empresa, la última clave se guarda antes de consultar, y dos
procesos nunca la renuevan a la vez. Si se pierde, un administrador vuelve a conectar.

El permiso del proveedor no tiene versión de solo lectura: el límite lo pone este código. Solo hace GET, y solo a `LECTURAS`.

La API no entrega los movimientos que esperan en la bandeja del banco. `sin_categorizar` cuenta otra cosa: lo ya
asentado en cuentas sin categoría. Nunca se presenta como si fuera la bandeja.
"""

import base64
import fcntl
import getpass
import json
import os
import re
import secrets
import ssl
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import webbrowser
from datetime import date
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

import certifi

from integraciones.conectores.gmail import Llavero

_COMUN = {"autorizar": "https://appcenter.intuit.com/connect/oauth2",
          "claves": "https://oauth.platform.intuit.com/oauth2/v1/tokens/bearer"}
SITIOS = {"desarrollo": {**_COMUN, "api": "https://sandbox-quickbooks.api.intuit.com"},
          "produccion": {**_COMUN, "api": "https://quickbooks.api.intuit.com"}}
ALCANCE = "com.intuit.quickbooks.accounting"
PUERTO = 8790
VUELTA_LOCAL = f"http://localhost:{PUERTO}/quickbooks"
LECTURAS = {"companyinfo", "query", "reports/GeneralLedger"}
PAGINA = 1000
ENV = Path(__file__).with_name(".env")
SIN_CATEGORIA = re.compile(r"\s*(uncategori[sz]ed|sin categor)", re.I)


class SinPermiso(Exception):
    """Falta autorizar, o la autorización ya no sirve: hace falta una persona."""


class AppRechazada(SinPermiso):
    """Los datos de la aplicación están mal copiados o ya no valen. Volver a conectar no lo arregla."""


class NoDisponible(Exception):
    """QuickBooks no respondió, pidió esperar o respondió incompleto. No se concluye nada."""


class _SinReenvios(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *_):
        return None  # la clave no viaja a una dirección distinta


def _pedir(url, cabeceras, datos=None):
    pedido = urllib.request.Request(url, headers={"Accept": "application/json", **cabeceras},
                                    data=urllib.parse.urlencode(datos).encode() if datos is not None else None)
    abrir = urllib.request.build_opener(
        _SinReenvios, urllib.request.HTTPSHandler(context=ssl.create_default_context(cafile=certifi.where())))
    try:
        with abrir.open(pedido, timeout=60) as respuesta:
            return json.loads(respuesta.read() or b"{}")
    except urllib.error.HTTPError as error:
        if error.code in (400, 401, 403):
            if datos is not None and b"invalid_client" in error.read(2000):
                raise AppRechazada("QuickBooks no reconoce la aplicación: revisa que los dos datos estén completos y sean de este entorno, y "
                                   "corrígelos en integraciones/conectores/.env") from None
            raise SinPermiso(f"QuickBooks no aceptó el pedido ({error.code})") from None
        raise NoDisponible("QuickBooks pidió esperar: vuelve a intentar en un minuto" if error.code == 429
                           else f"QuickBooks respondió {error.code}") from None
    except (OSError, ValueError) as error:
        raise NoDisponible(f"sin respuesta de QuickBooks ({type(error).__name__})") from None


# --- Lo que se guarda: las claves en el Llavero; en la carpeta, solo qué compañías hay ----------------

def _base():
    carpeta = Path(os.environ.get("QUICKBOOKS_BASE") or Path.home() / "Documents/Finanzas/QuickBooks")
    carpeta.mkdir(parents=True, exist_ok=True)
    return carpeta


def _llavero(entorno, cuenta):
    return Llavero(f"com.inflight.agente-finanzas.quickbooks.{entorno}", cuenta)


def _app(entorno):
    """Los datos de la aplicación, del `.env` o del entorno. Desarrollo y producción tienen nombres distintos: no se mezclan."""
    lineas = ENV.read_text(encoding="utf-8").splitlines() if ENV.exists() else []
    puesto = {k.strip(): v.strip().strip("\"'") for k, igual, v in (x.partition("=") for x in lineas if not x.lstrip().startswith("#")) if igual}
    nombres = {d: f"QUICKBOOKS_{entorno.upper()}_{d.upper()}" for d in ("client_id", "client_secret", "vuelta")}
    app = {d: os.environ.get(nombre) or puesto.get(nombre, "") for d, nombre in nombres.items()}
    faltan = [nombres[d] for d in ("client_id", "client_secret") if not app[d]]
    if faltan:
        raise SinPermiso(f"Falta llenar en integraciones/conectores/.env: {', '.join(faltan)}")
    return app


def conectadas(entorno):
    """Las compañías autorizadas: {identificador: nombre}."""
    archivo = _base() / f"{entorno}.json"
    return json.loads(archivo.read_text(encoding="utf-8")) if archivo.exists() else {}


def _anotar(entorno, compania, nombre):
    archivo = _base() / f"{entorno}.json"
    parcial = archivo.with_suffix(".parcial")
    parcial.write_text(json.dumps({**conectadas(entorno), compania: nombre}, ensure_ascii=False, indent=1), encoding="utf-8")
    parcial.replace(archivo)


def _claves(entorno, app, datos):
    basica = base64.b64encode(f"{app['client_id']}:{app['client_secret']}".encode()).decode()
    hecho = _pedir(SITIOS[entorno]["claves"], {"Authorization": f"Basic {basica}"}, datos)
    if not hecho.get("access_token") or not hecho.get("refresh_token"):
        raise NoDisponible("QuickBooks no entregó la clave completa")
    return hecho


# --- Conectar una compañía, una sola vez --------------------------------------------------------------

def _esperar_vuelta(estado, espera, abrir):
    """Atiende en este equipo hasta que llega la vuelta de esta autorización. Lo demás se ignora."""
    recibido = {}

    class Respuesta(BaseHTTPRequestHandler):
        def log_message(self, *_):
            pass

        def do_GET(self):
            partes = urllib.parse.urlsplit(self.path)
            consulta = dict(urllib.parse.parse_qsl(partes.query))
            es = partes.path == "/quickbooks" and secrets.compare_digest(consulta.get("state", "").encode(), estado.encode())
            if es:
                recibido.update(consulta)
            self.send_response(200 if es else 404)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.end_headers()
            self.wfile.write(b"<p>Listo. Ya puedes cerrar esta hoja y volver a la terminal.</p>" if es else b"")

    try:
        servidor = HTTPServer(("127.0.0.1", PUERTO), Respuesta)
    except OSError:
        raise NoDisponible("Ya hay otra conexión esperando en este equipo: termínala en el navegador o ciérrala con Ctrl + C") from None
    with servidor:
        abrir()  # cuando ya hay quien reciba la vuelta
        limite = time.monotonic() + espera
        while not recibido and (queda := limite - time.monotonic()) > 0:
            servidor.timeout = queda
            servidor.handle_request()
    return recibido


def conectar(entorno, abrir, espera=900, pegar=None):
    """Un administrador de la compañía la autoriza en su navegador. Este código no ve su contraseña."""
    app, estado = _app(entorno), secrets.token_urlsafe(24)
    vuelta = VUELTA_LOCAL if entorno == "desarrollo" else app["vuelta"]
    if not vuelta.startswith(("https://", VUELTA_LOCAL)):
        raise SinPermiso("Falta en integraciones/conectores/.env la dirección de vuelta de producción, con https: QUICKBOOKS_PRODUCCION_VUELTA")
    pagina = SITIOS[entorno]["autorizar"] + "?" + urllib.parse.urlencode(
        {"client_id": app["client_id"], "redirect_uri": vuelta, "response_type": "code", "scope": ALCANCE, "state": estado})
    if entorno == "desarrollo":
        recibido = _esperar_vuelta(estado, espera, lambda: abrir(pagina))
    else:  # el proveedor exige una dirección https: mientras no haya servidor, la persona pega la que le quedó
        abrir(pagina)
        recibido = dict(urllib.parse.parse_qsl(urllib.parse.urlsplit(pegar()).query))
    compania = recibido.get("realmId", "")
    if not secrets.compare_digest(recibido.get("state", "").encode(), estado.encode()) or not recibido.get("code") \
            or not re.fullmatch(r"\d{1,25}", compania):
        raise SinPermiso("No se autorizó: no llegó una respuesta válida de QuickBooks")
    hecho = _claves(entorno, app, {"grant_type": "authorization_code", "code": recibido["code"], "redirect_uri": vuelta})
    _llavero(entorno, compania).guardar({"refresh_token": hecho["refresh_token"]})
    nombre = QuickBooks(entorno, compania, acceso=hecho).compania()["nombre"]
    _anotar(entorno, compania, nombre)
    return {"compania": compania, "nombre": nombre}


# --- Leer ---------------------------------------------------------------------------------------------

class QuickBooks:
    def __init__(self, entorno, compania, acceso=None):
        if not re.fullmatch(r"\d{1,25}", compania):
            raise ValueError("el identificador de la compañía no es válido")
        self._entorno, self._compania, self._acceso, self._vence = entorno, compania, None, 0
        if acceso:
            self._usar(acceso)

    def _usar(self, hecho):
        self._acceso, self._vence = hecho["access_token"], time.monotonic() + int(hecho.get("expires_in", 3600)) - 120

    def _renovar(self):
        """Una a la vez en este equipo. La clave nueva se guarda antes de usar el acceso que llegó con ella."""
        app, llavero = _app(self._entorno), _llavero(self._entorno, self._compania)
        with open(_base() / f".turno-{self._entorno}-{self._compania}", "w") as turno:
            fcntl.flock(turno, fcntl.LOCK_EX)
            guardado = llavero.leer()
            if not guardado:
                raise SinPermiso("Esta compañía no está conectada: corre la orden conectar")
            try:
                hecho = _claves(self._entorno, app, {"grant_type": "refresh_token", "refresh_token": guardado["refresh_token"]})
            except AppRechazada:
                raise
            except SinPermiso:
                raise SinPermiso("QuickBooks ya no acepta la clave guardada: un administrador tiene que volver a conectar "
                                 "la compañía con la orden conectar") from None
            if hecho["refresh_token"] != guardado["refresh_token"]:
                llavero.guardar({"refresh_token": hecho["refresh_token"]})
        self._usar(hecho)

    def _leer(self, ruta, **parametros):
        if ruta not in LECTURAS:
            raise ValueError(f"«{ruta}» no está en la lista de lecturas")
        if ruta == "companyinfo":
            ruta = f"companyinfo/{self._compania}"
        url = f"{SITIOS[self._entorno]['api']}/v3/company/{self._compania}/{ruta}"
        url += "?" + urllib.parse.urlencode(parametros) if parametros else ""
        nuevo = time.monotonic() >= self._vence
        if nuevo:
            self._renovar()
        try:
            return _pedir(url, {"Authorization": f"Bearer {self._acceso}"})
        except SinPermiso:
            if nuevo:
                raise
        self._renovar()  # el acceso pudo vencer antes de tiempo: se renueva una vez y no se insiste
        return _pedir(url, {"Authorization": f"Bearer {self._acceso}"})

    def compania(self):
        dato = self._leer("companyinfo").get("CompanyInfo") or {}
        if not dato.get("CompanyName"):
            raise NoDisponible("QuickBooks no dijo qué compañía es")
        return {"nombre": dato["CompanyName"], "pais": dato.get("Country", "")}

    def cuentas(self):
        """El plan de cuentas activo: identificador, nombre y tipo. Sin saldos."""
        todas = []
        while True:
            respuesta = self._leer("query", query=f"select * from Account startposition {len(todas) + 1} maxresults {PAGINA}")
            if "QueryResponse" not in respuesta:
                raise NoDisponible("QuickBooks no entregó el plan de cuentas")
            pagina = respuesta["QueryResponse"].get("Account", [])
            todas += [{"id": str(c["Id"]), "nombre": c["Name"], "tipo": c.get("AccountType", "")} for c in pagina]
            if len(pagina) < PAGINA:
                return todas

    def sin_categorizar(self, desde, hasta, cuentas=None):
        """Cuántos movimientos ya asentados hay en cada cuenta sin categoría. No es la bandeja del banco."""
        desde, hasta = date.fromisoformat(str(desde)).isoformat(), date.fromisoformat(str(hasta)).isoformat()
        buscadas = {c["id"]: c["nombre"] for c in cuentas or self.cuentas() if SIN_CATEGORIA.match(c["nombre"])}
        recuento = dict.fromkeys(buscadas, 0)
        if buscadas:
            informe = self._leer("reports/GeneralLedger", start_date=desde, end_date=hasta,
                                 account=",".join(buscadas), columns="tx_date,txn_type")
            opciones = {o.get("Name"): o.get("Value") for o in informe.get("Header", {}).get("Option", [])}
            filas = informe.get("Rows", {}).get("Row")
            if opciones.get("NoReportData") != "true":
                if not filas:
                    raise NoDisponible("QuickBooks entregó un informe incompleto")
                _contar(filas, None, recuento)
        return {"desde": desde, "hasta": hasta, "por_cuenta": {buscadas[c]: n for c, n in recuento.items()},
                "total": sum(recuento.values()), "pendientes_del_banco": None}


def _contar(filas, cuenta, recuento):
    """Suma las filas con fecha dentro de la sección de su cuenta. El saldo inicial y los totales no llevan fecha."""
    for fila in filas:
        titulo = (fila.get("Header", {}).get("ColData") or [{}])[0].get("id")
        aqui = titulo if titulo in recuento else cuenta
        if "Rows" in fila:
            _contar(fila["Rows"].get("Row", []), aqui, recuento)
        elif any(re.fullmatch(r"\d{4}-\d{2}-\d{2}", c.get("value", "")) for c in fila.get("ColData", [])):
            if aqui is None:
                raise NoDisponible("QuickBooks entregó movimientos sin decir de qué cuenta son")
            recuento[aqui] += 1


# --- Las dos órdenes -----------------------------------------------------------------------------------

def leer_todas(entorno):
    """Lo leído de cada compañía conectada, en lo que va del año. La que falla dice `sin_dato`, nunca cero."""
    hoy, salida = date.today(), []
    for compania, nombre in conectadas(entorno).items():
        try:
            conexion = QuickBooks(entorno, compania)
            nombre = conexion.compania()["nombre"]
            cuentas = conexion.cuentas()
            asentado = conexion.sin_categorizar(hoy.replace(month=1, day=1), hoy, cuentas)
        except (SinPermiso, NoDisponible) as error:
            salida.append({"nombre": nombre, "sin_dato": str(error)})
            continue
        salida.append({"nombre": nombre, "cuentas": len(cuentas),
                       "banco_y_tarjeta": sum(c["tipo"] in ("Bank", "Credit Card") for c in cuentas),
                       "asentado_sin_categoria": {k: asentado[k] for k in ("desde", "hasta", "total", "por_cuenta")}})
    return salida


def probar(entorno):
    leidas = leer_todas(entorno)
    if not leidas:
        raise SinPermiso("Todavía no hay compañías conectadas: corre la orden conectar")
    for una in leidas:
        if "sin_dato" in una:
            print(f"\n{una['nombre']}\n  Sin dato: {una['sin_dato']}")
            continue
        dato = una["asentado_sin_categoria"]
        print(f"\n{una['nombre']}\n  Conectada. Cuentas: {una['cuentas']}, de banco y tarjeta: {una['banco_y_tarjeta']}"
              f"\n  Sin categoría, ya asentado: {dato['total']} (del {dato['desde']} al {dato['hasta']})")
        for cuenta, cuantos in dato["por_cuenta"].items():
            print(f"    {cuenta}: {cuantos}")
        print("  Pendientes en la bandeja del banco: sin dato, la API no los entrega")
    return 1 if any("sin_dato" in una for una in leidas) else 0


def principal(argumentos):
    entorno = "produccion" if "--produccion" in argumentos else "desarrollo"
    orden = [a for a in argumentos if a != "--produccion"]
    try:
        if orden == ["conectar"]:
            print("Se abre QuickBooks. Entra un administrador de la compañía y pulsa «Connect». Hay 15 minutos.")
            hecho = conectar(entorno, webbrowser.open,
                             pegar=lambda: getpass.getpass("Pega la dirección completa que quedó en el navegador (no se ve): "))
            print(f"Conectada: {hecho['nombre']}")
        elif orden == ["probar"]:
            return probar(entorno)
        else:
            print(__doc__)
            return 2
    except (SinPermiso, NoDisponible) as error:
        print(error)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(principal(sys.argv[1:]))
