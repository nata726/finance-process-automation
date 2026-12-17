"""Las cinco órdenes del agente de puntos: abrir, explorar, leer, puntos y cerrar.

Se conecta a una ventana de Chrome donde la persona ya entró. Solo lee: no pulsa nada, no
escribe en la página y nunca pide ni guarda claves. Hermes llama a estas órdenes; no maneja
la página. Solo admite la cuenta de práctica y LifeMiles.
Uso: python agente.py {abrir|explorar|leer|puntos|cerrar}
"""

import json
import os
import signal
import socket
import subprocess
import sys
import time
import urllib.request
from datetime import date
from pathlib import Path
from urllib.parse import urlsplit

AQUI = Path(__file__).resolve().parent
for carpeta in (AQUI, AQUI.parent / "portales"):
    sys.path.insert(0, str(carpeta))

from playwright.sync_api import Error, sync_playwright  # noqa: E402

from capturar import PAGINA, ejemplo  # noqa: E402

BASE = Path(os.environ.get("PUNTOS_BASE", Path.home() / "hermes-lifemiles"))
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
DUENO = "Titular"
MAPA = (AQUI / "explorar.js").read_text(encoding="utf-8")


class Alto(Exception):
    """Algo no está como debe. El texto dice qué pasó y qué hacer; no se supone nada."""


class FaltaSesion(Alto):
    """La ventana está en la entrada: la persona tiene que iniciar sesión."""


class Bloqueo(Alto):
    """El sitio bloqueó la ventana. No se insiste."""


def ajustes():
    """`datos/ajustes.json` lo escribe el instalador. El modo lo cambia el comando `puntos`."""
    propios = json.loads((BASE / "datos/ajustes.json").read_text(encoding="utf-8"))
    return {"modo": "practica", "puerto": 9222, "puerto_practica": 8765, "navegador": [CHROME], **propios}


def _escucha(puerto):
    with socket.socket() as s:
        s.settimeout(1)
        return s.connect_ex(("127.0.0.1", puerto)) == 0


def _perfil():
    return BASE / "chrome-debug"


def _duenos(puerto):
    """Procesos que escuchan en ese puerto, con su orden completa."""
    pids = subprocess.run(["lsof", "-nP", "-t", f"-iTCP:{puerto}", "-sTCP:LISTEN"], capture_output=True, text=True).stdout.split()
    return {int(p): subprocess.run(["ps", "-o", "command=", "-p", p], capture_output=True, text=True).stdout for p in pids}


def _es_practica(puerto):
    return any(str(Path(__file__).resolve()) in orden and "_portal" in orden for orden in _duenos(puerto).values())


def _es_nuestra(puerto):
    return any(str(_perfil()) in orden for orden in _duenos(puerto).values())


def _permitida(url, a):
    partes = urlsplit(url)
    if a["modo"] == "practica":
        return (partes.scheme, partes.hostname, partes.port) == ("http", "127.0.0.1", a["puerto_practica"])
    sitio = partes.hostname or ""
    return partes.scheme == "https" and (sitio == "lifemiles.com" or sitio.endswith(".lifemiles.com"))


def _inicio(a):
    return (f"http://127.0.0.1:{a['puerto_practica']}/cuenta" if a["modo"] == "practica"
            else "https://www.lifemiles.com/account/activity")


def _hay_ventana(a):
    with urllib.request.urlopen(f"http://127.0.0.1:{a['puerto']}/json/list", timeout=5) as respuesta:
        return any(hoja["type"] == "page" for hoja in json.load(respuesta))


def _conectar(pw, a, abrir_ventana=False):
    if not _escucha(a["puerto"]):
        raise Alto("No hay una ventana abierta. Escribe /abrir.")
    if not _es_nuestra(a["puerto"]):
        raise Alto("Otro programa está usando la conexión del navegador. Ciérralo y escribe /abrir.")
    # En Mac, al cerrar la ventana el navegador sigue vivo sin ninguna, y así no admite conexiones.
    if not _hay_ventana(a):
        if not abrir_ventana:
            raise Alto("No hay una ventana abierta. Escribe /abrir.")
        pedido = urllib.request.Request(f"http://127.0.0.1:{a['puerto']}/json/new?about:blank", method="PUT")
        urllib.request.urlopen(pedido, timeout=5).read()
    return pw.chromium.connect_over_cdp(f"http://127.0.0.1:{a['puerto']}", timeout=10000)


def _pestanas(navegador):
    return [p for c in navegador.contexts for p in c.pages]


def _pagina(navegador, a):
    """La pestaña de la cuenta. Si está en otro sitio, en la entrada o bloqueada, se detiene."""
    todas = _pestanas(navegador)
    buenas = [p for p in todas if _permitida(p.url, a)]
    if not buenas:
        if any((urlsplit(p.url).hostname or "").endswith(("aa.com", "americanairlines.com")) for p in todas):
            raise Alto("American no se lee: sus condiciones exigen un permiso escrito para usar herramientas como esta.")
        raise Alto("La ventana está en otra página. Escribe /abrir para volver a la cuenta.")
    pagina = next((p for p in reversed(buenas) if p.evaluate("document.visibilityState") == "visible"), buenas[-1])
    estado = pagina.evaluate("""() => {
      const texto = document.body ? document.body.innerText : '';
      const visible = e => e.getClientRects().length > 0;
      return {bloqueo: texto.length < 1500 && /access denied|acceso denegado|request blocked|unusual traffic|are you (a )?(human|robot)/i.test(texto),
              entrada: [...document.querySelectorAll('input[type=password], input[name=codigo], input[autocomplete=one-time-code]')].some(visible),
              vacia: !texto.trim()}}""")
    if estado["bloqueo"]:
        raise Bloqueo("El sitio bloqueó esta ventana. No se insiste: es un límite que hay que anotar.")
    if estado["entrada"] or (urlsplit(pagina.url).hostname or "").startswith("sso."):
        raise FaltaSesion("Falta iniciar sesión. Entra tú en la ventana, abre tu actividad y vuelve a pedirlo.")
    if estado["vacia"]:
        raise Alto("La página está vacía o no terminó de cargar. Espera y vuelve a pedirlo.")
    return pagina


def abrir(a):
    """Abre la ventana en la cuenta. La persona entra."""
    if a["modo"] == "practica" and not _escucha(a["puerto_practica"]):
        subprocess.Popen([sys.executable, str(Path(__file__).resolve()), "_portal"], stdin=subprocess.DEVNULL,
                         stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True)
        for _ in range(50):
            if _escucha(a["puerto_practica"]):
                break
            time.sleep(0.1)
    if a["modo"] == "practica" and not _es_practica(a["puerto_practica"]):
        raise Alto(f"El puerto {a['puerto_practica']} está ocupado por otro programa. Vuelve a instalar el agente para usar otro.")
    if not _escucha(a["puerto"]):
        subprocess.Popen([*a["navegador"], f"--remote-debugging-port={a['puerto']}", f"--user-data-dir={_perfil()}",
                          "--no-first-run", "--no-default-browser-check", "about:blank"],
                         stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True)
        for _ in range(150):
            if _escucha(a["puerto"]):
                break
            time.sleep(0.1)
    with sync_playwright() as pw:
        navegador = _conectar(pw, a, abrir_ventana=True)
        pagina = next((p for p in _pestanas(navegador) if _permitida(p.url, a)), None)
        if pagina is None:
            pagina = next((p for p in _pestanas(navegador) if p.url == "about:blank"), None) or navegador.contexts[0].new_page()
            respuesta = pagina.goto(_inicio(a), wait_until="domcontentloaded", timeout=20000)
            if respuesta and respuesta.status in (401, 403, 429):
                raise Bloqueo("El sitio bloqueó esta ventana. No se insiste: es un límite que hay que anotar.")
        pagina.bring_to_front()
    if a["modo"] == "practica":
        from portal_millas import CLAVE, CODIGO, USUARIO
        return (f"Ventana abierta en la cuenta de práctica. Entra tú con estos datos inventados:\n"
                f"  Usuario: {USUARIO}\n  Clave: {CLAVE}\n  Código: {CODIGO}\nDespués escribe /puntos.")
    return ("Ventana abierta en LifeMiles. Entra tú con tu clave y tu código; aquí no los escribas.\n"
            "Después abre tu actividad y escribe /explorar.")


def explorar(a):
    """Describe la página sin mostrar sus datos: solo palabras de una lista conocida y cantidades."""
    with sync_playwright() as pw:
        pagina = _pagina(_conectar(pw, a), a)
        mapa = pagina.evaluate(MAPA)
    ruta = BASE / "datos" / "exploracion.json"
    _guardar(ruta, mapa)
    tipos = {"fecha": "fechas", "ruta": "rutas", "tiquete": "tiquetes", "millas": "cantidades de millas o números"}
    lineas = ["Esto hay en la página, sin tus datos:"]
    if mapa["titulos"]:
        lineas.append("- Secciones: " + "; ".join(mapa["titulos"][:12]))
    for t in mapa["tablas"]:
        lineas.append(f"- Tabla de {t['filas']} filas. Columnas: " + ", ".join(t["columnas"]))
    for tipo, nombre in tipos.items():
        cuantos = sum(g["veces"] for g in mapa["datos"] if g["tipo"] == tipo)
        lineas.append(f"- {nombre.capitalize()}: {cuantos or 'no se ven'}")
    if mapa["cerrados"]:
        lineas.append(f"- Secciones sin desplegar: {mapa['cerrados']}. Ábrelas tú si quieres que se lean.")
    if mapa["botones"]:
        lineas.append("- Botones y enlaces: " + "; ".join(mapa["botones"][:15]))
    lineas.append("«···» son palabras que no se muestran por si son datos tuyos.")
    return "\n".join(lineas)


def _guardar(ruta, datos):
    ruta.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    with os.fdopen(os.open(ruta, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600), "w", encoding="utf-8") as archivo:
        json.dump(datos, archivo, ensure_ascii=False, indent=1)


def _comparador(pw):
    """La misma página del comprobador, sin copiar sus reglas."""
    hoja = pw.chromium.launch(headless=True).new_page()
    hoja.goto(PAGINA.as_uri())
    return hoja


def _leer(pw, a):
    pagina = _pagina(_conectar(pw, a), a)
    bruto = pagina.evaluate("""() => ({
      tablas: [...document.querySelectorAll('table, [role=table], [role=grid]')].filter(t => t.getClientRects().length)
        .map(t => [...t.querySelectorAll('tr, [role=row]')].map(f => [...f.querySelectorAll('td, th, [role=cell], [role=gridcell], [role=columnheader]')]
          .map(c => c.innerText.replace(/[\\s;]+/g, ' ').trim()).join(';')).join('\\n')),
      texto: (document.querySelector('main') || document.body).innerText})""")
    hoja = _comparador(pw)
    orden = "t => Comprobador.leerActividad(t, 'dm')"
    leidas = [hoja.evaluate(orden, t) for t in bruto["tablas"]]
    leida = max(leidas, key=lambda x: len(x["filas"]), default=None)
    origen = "tabla"
    if leida is None or not leida["filas"]:
        leida, origen = hoja.evaluate(orden, bruto["texto"]), "texto"
    if not leida["filas"]:
        raise Alto("Estoy en la página, pero no reconozco ningún movimiento. Abre tu actividad o escribe /explorar.")
    # Solo se puede afirmar algo desde el movimiento o el mes más antiguo que se ve.
    desde = min([f["fecha"] for f in leida["filas"]] + [f"{m}-01" for m in leida["mesesSinDetalle"]])
    hoy = ejemplo()["hoy"] if a["modo"] == "practica" else date.today().isoformat()
    cuenta = {"programa": "lifemiles", "dueno": DUENO, "desde": desde, "hasta": hoy, "origen": origen, **leida}
    _guardar(BASE / "datos" / f"actividad-{a['modo']}.json", cuenta)
    return cuenta, hoja


def _resumen(cuenta):
    filas = cuenta["filas"]
    cuantas = lambda campo: sum(bool(f[campo]) for f in filas)
    texto = (f"Leí {len(filas)} movimientos, desde el {cuenta['desde']}. Con ruta: {cuantas('ruta')}. "
             f"Con tiquete: {cuantas('tiquete')}.")
    if cuenta["mesesSinDetalle"]:
        texto += f" Meses sin todo el detalle: {', '.join(cuenta['mesesSinDetalle'])}."
    if cuenta["sinEntender"]:
        texto += f" Líneas que no entendí: {len(cuenta['sinEntender'])}."
    return texto


def leer(a):
    """Lee los movimientos y los guarda en este equipo."""
    with sync_playwright() as pw:
        cuenta, _ = _leer(pw, a)
    return _resumen(cuenta) + "\nQuedaron guardados solo en este equipo."


def _vuelos(a):
    """La lista de vuelos: inventada en la práctica; en LifeMiles, un archivo que llena la persona."""
    if a["modo"] == "practica":
        titulos, *filas = ejemplo()["vuelos"]
        return "\n".join([titulos, *(f.replace("Viajero A", DUENO) for f in filas if ";LifeMiles;" in f)])
    ruta = BASE / "vuelos-lifemiles.csv"
    if not ruta.exists():
        ruta.write_text("fecha;ruta;tiquete\n", encoding="utf-8")
        ruta.chmod(0o600)
    titulos, *filas = [f for f in ruta.read_text(encoding="utf-8-sig").splitlines() if f.strip(" ;")] or [""]
    if not filas:
        if a.get("abrir_archivos", True):
            subprocess.run(["open", "-t", str(ruta)], check=False)
        raise Alto("Faltan tus vuelos. Te abrí el archivo: escribe uno por línea, guárdalo y vuelve a pedir /puntos.\n"
                   "Ejemplo: 2026-12-03;BOG-MDE;1340000000001   (el tiquete es opcional)")
    return "\n".join([f"programa;viajero;{titulos}", *(f"LifeMiles;{DUENO};{f}" for f in filas)])


def sesion(a):
    """Dice si la cuenta está abierta y lista para leer. Si no, el Alto dice por qué."""
    with sync_playwright() as pw:
        _pagina(_conectar(pw, a), a)
    return "lista"


def comparar(a):
    """Lee la cuenta y la compara con los vuelos. Devuelve datos, no texto: una fila por vuelo."""
    texto = _vuelos(a)
    with sync_playwright() as pw:
        cuenta, hoja = _leer(pw, a)
        salida = hoja.evaluate("""([texto, cuenta]) => {
          const leido = Comprobador.leerVuelos(texto, 'dm');
          const ajustes = {hoy: cuenta.hasta, programas: {lifemiles: {espera: 8, meses: 12, empresa: false}}};
          return {problema: leido.problema, orden: Object.values(Comprobador.RESULTADOS),
                  vuelos: Comprobador.evaluar(leido.vuelos, [cuenta], ajustes).map((r, i) => ({
                    resultado: Comprobador.RESULTADOS[r.resultado], motivo: r.motivo,
                    vuelo: `${leido.vuelos[i].fecha ?? 'sin fecha'}  ${leido.vuelos[i].ruta?.join('-') ?? 'sin ruta'}`}))}}""", [texto, cuenta])
    if salida["problema"]:
        raise Alto(f"No entendí la lista de vuelos. {salida['problema']}")
    vuelos = sorted(salida["vuelos"], key=lambda v: salida["orden"].index(v["resultado"]))
    for v in vuelos:
        v["motivo"] = v["motivo"].replace(f"la cuenta de {DUENO}", "la cuenta")
    return {"vuelos": vuelos, "cuenta": cuenta}


def puntos(a):
    """Lee la cuenta, la compara con los vuelos y dice cuáles faltan."""
    datos = comparar(a)
    vuelos, cuenta = datos["vuelos"], datos["cuenta"]
    bien = sum(v["resultado"] == "Registrado" for v in vuelos)
    lineas = [f"{bien} de {len(vuelos)} vuelos tienen sus puntos registrados.", ""]
    for v in vuelos:
        lineas += [f"{v['resultado'].upper()}  {v['vuelo']}", f"   {v['motivo']}"]
    return "\n".join([*lineas, "", _resumen(cuenta)])


def cerrar(a):
    """Cierra la ventana de la cuenta y, en la práctica, el sitio inventado."""
    cerrado = False
    if _escucha(a["puerto"]) and _es_nuestra(a["puerto"]):
        with sync_playwright() as pw:
            _conectar(pw, a, abrir_ventana=True).new_browser_cdp_session().send("Browser.close")
        cerrado = True
    if _es_practica(a["puerto_practica"]):
        for pid in _duenos(a["puerto_practica"]):
            os.kill(pid, signal.SIGTERM)
        cerrado = True
    return "Ventana cerrada. Cuando la abras de nuevo, quizá debas volver a entrar." if cerrado else "No había ninguna ventana abierta."


def _portal(a):
    from portal_millas import crear_portal
    cuenta = next(c for c in ejemplo()["cuentas"] if c["programa"] == "lifemiles")
    crear_portal(actividad=cuenta["filas"], nombre="Cuenta de práctica.", puerto=a["puerto_practica"]).serve_forever()


ORDENES = {"abrir": abrir, "explorar": explorar, "leer": leer, "puntos": puntos, "cerrar": cerrar}


def ejecutar(nombre):
    try:
        return ORDENES[nombre](ajustes())
    except Alto as alto:
        return str(alto)
    except Error as error:
        with (BASE / "datos" / "errores.log").open("a", encoding="utf-8") as registro:
            registro.write(f"{time.strftime('%Y-%m-%d %H:%M:%S')} /{nombre}: {error}\n")
        return f"El navegador falló: {str(error).splitlines()[0][:160]}\nEl detalle quedó en {BASE / 'datos' / 'errores.log'}."


if __name__ == "__main__":
    if sys.argv[1:] == ["_portal"]:
        _portal(ajustes())
    elif len(sys.argv) == 2 and sys.argv[1] in ORDENES:
        print(ejecutar(sys.argv[1]))
    else:
        sys.exit(__doc__)
