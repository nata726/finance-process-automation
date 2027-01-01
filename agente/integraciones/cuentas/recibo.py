"""El recibo de una factura: la prueba de que se pagó. Adobe lo entrega aparte, en la misma fila de la factura.

Puede llegar como descarga, como PDF en otra pestaña, como una página, que se guarda en PDF, o encima de la misma lista. Si no aparece o se abre de
otra forma, se dice qué botones había en la fila (sin números ni correos) para poder ajustarlo.
"""

import base64
import re
import time
from datetime import date, datetime
from urllib.parse import urljoin

from control_saldos import numero
from lector_documentos import leer as leer_documento
from playwright.sync_api import Error

from .navegacion import _MESES

NO_APARECE = "Adobe no muestra el recibo de esta factura."
EN_GRIS = "Adobe tiene el recibo de esta factura desactivado: no se puede bajar."
DE_OTRA = "Adobe entregó un recibo que ya es de otra factura."
OTRA_FORMA = "El recibo se abrió de una forma que el agente no conoce."
ES_LA_FACTURA = "Adobe entregó la factura en lugar del recibo."

# Marca el control del recibo dentro del bloque de esa factura (el más grande con un solo botón de descarga). Si ninguno se
# llama así, marca los íconos que están junto al de descargar, para leer qué dice cada uno al pasar el cursor.
_MARCAR = r"""boton => {
  const todos = (n, sel) => [...n.querySelectorAll('*')].flatMap(x => [...(x.matches(sel) ? [x] : []), ...(x.shadowRoot ? todos(x.shadowRoot, sel) : [])]);
  const sube = n => n.parentElement || (n.getRootNode() && n.getRootNode().host);
  const CONTROL = 'button, a, [role=button], [role=link], [role=menuitem]';
  const igual = '[aria-label="' + boton.getAttribute('aria-label') + '"]';
  let nodo = boton, bloque = boton, junto = null;
  while (true) {
    const padre = sube(nodo);
    if (!padre || todos(padre, igual).length > 1) break;
    nodo = bloque = padre;
    if (!junto && todos(padre, CONTROL).length > 1) junto = padre;
  }
  for (const marca of ['data-recibo-agente', 'data-icono-agente'])
    todos(document, '[' + marca + ']').forEach(x => x.removeAttribute(marca));
  const nombre = x => (x.getAttribute('aria-label') || x.getAttribute('title') || x.innerText || '').trim();
  const controles = todos(bloque, CONTROL), iconos = junto ? todos(junto, CONTROL).filter(x => x !== boton) : [];
  const recibo = [...iconos, ...controles].find(x => /recibo|receipt/i.test(nombre(x)));
  if (recibo) recibo.setAttribute('data-recibo-agente', '1');
  else iconos.forEach((x, i) => x.setAttribute('data-icono-agente', i));
  return {hay: Boolean(recibo), iconos: recibo ? 0 : iconos.length, botones: controles.map(nombre)};
}"""
_EN_GRIS = """x => { for (let n = x; n; n = n.getRootNode().host)
  if (n.matches(':disabled, [disabled], [aria-disabled=true]')) return true; return false; }"""
_DICE_RECIBO = re.compile(r"^\s*(?:ver (?:el )?recibo|view receipt)\s*$", re.I)
_BAJAR = re.compile(r"descargar|download", re.I)
_VENTANA = "[role=dialog], [role=alertdialog], dialog[open]"
_BLOB = """async u => { const b = new Uint8Array(await (await fetch(u)).arrayBuffer());
  let s = ''; for (const x of b) s += String.fromCharCode(x); return btoa(s); }"""


def _botones(nombres):
    limpios = [re.sub(r"\S*[@\d]\S*", "…", " ".join(n.split()))[:40] for n in nombres if n]
    return list(dict.fromkeys(limpios))[:12]


def _de_la_pagina(abierta, origen):
    """El PDF de lo que se abrió: el archivo mismo, si lo es, o la página guardada como PDF."""
    try:
        abierta.wait_for_load_state("load", timeout=20000)
    except Error:
        pass  # el visor de PDF no siempre avisa que terminó
    direccion = abierta.url
    if direccion.startswith("blob:"):
        return base64.b64decode(origen.evaluate(_BLOB, direccion))
    if direccion.startswith("http"):
        contenido = abierta.context.request.get(direccion, timeout=30000).body()
        if contenido.startswith(b"%PDF"):
            return contenido
    for _ in range(20):  # una página que se arma sola: se espera a que tenga un importe
        if re.search(r"\d[.,]\d{2}\b", abierta.locator("body").inner_text(timeout=5000)):
            return abierta.pdf(format="Letter", print_background=True)
        abierta.wait_for_timeout(500)
    return None


def _por_lo_que_dice(pagina, cuantos):
    """El ícono que dice «Ver recibo» al pasar el cursor. Solo mira los que están junto al de descargar."""
    def dice():
        return any(x.is_visible() for x in pagina.get_by_text(_DICE_RECIBO).all())
    for i in range(min(cuantos, 8)):
        pagina.mouse.move(0, 0)
        pagina.wait_for_timeout(200)
        if dice():
            return None  # ya estaba escrito en la página: no se sabe de qué ícono es
        icono = pagina.locator(f"[data-icono-agente='{i}']").first
        try:
            icono.hover(timeout=3000, force=True)
        except Error:
            continue
        for _ in range(6):
            pagina.wait_for_timeout(200)
            if dice():
                return icono
    return None


def _marcos(pagina):
    return {x.get_attribute("src") or x.get_attribute("data") or "" for x in pagina.locator("iframe, embed, object").all()} - {""}


def _de_un_marco(pagina, direccion):
    """El PDF que se muestra dentro de la página, si lo es."""
    if direccion.startswith("blob:"):
        contenido = base64.b64decode(pagina.evaluate(_BLOB, direccion))
    else:
        completa = urljoin(pagina.url, direccion)
        if not completa.startswith("http"):
            return None
        contenido = pagina.context.request.get(completa, timeout=30000).body()
    return contenido if contenido.startswith(b"%PDF") else None


def traer(pagina, boton, espera=30):
    """El recibo de la factura de ese botón. Devuelve (contenido, None) o (None, motivo)."""
    hallado = boton.evaluate(_MARCAR)
    control = pagina.locator("[data-recibo-agente]").first if hallado["hay"] else _por_lo_que_dice(pagina, hallado["iconos"])
    if control is None:
        return None, f"{NO_APARECE} Botones de la fila: {', '.join(_botones(hallado['botones'])) or 'ninguno'}."
    if control.evaluate(_EN_GRIS):
        return None, EN_GRIS
    descargas, abiertas, antes = [], [], pagina.url
    marcos, ventanas = _marcos(pagina), sum(x.is_visible() for x in pagina.locator(_VENTANA).all())

    def bajo(descarga):
        descargas.append(descarga)

    def nueva(otra):
        abiertas.append(otra)
        otra.on("download", bajo)
    pagina.on("download", bajo)
    pagina.context.on("page", nueva)
    contenido, motivo, encima, pedido = None, OTRA_FORMA, False, False
    try:
        control.click(timeout=10000)
        fin, vista = time.monotonic() + espera, None
        while time.monotonic() < fin and not descargas:
            pagina.wait_for_timeout(250)
            abierta = abiertas[0] if abiertas else pagina if pagina.url != antes else None
            if abierta is not None:
                vista = vista or time.monotonic()
                if time.monotonic() - vista > 1.5:  # se da un momento, por si lo que abrió es una descarga
                    contenido = _de_la_pagina(abierta, pagina)
                    break
                continue
            # Encima de la misma página: el PDF que muestra o, si no, su botón de descargar.
            for direccion in _marcos(pagina) - marcos:
                encima = True
                contenido = contenido or _de_un_marco(pagina, direccion)
            if contenido:
                break
            sobre = [x for x in pagina.locator(_VENTANA).all() if x.is_visible()]
            if len(sobre) > ventanas:
                encima = True
                bajar = sobre[-1].get_by_role("button", name=_BAJAR).or_(sobre[-1].get_by_role("link", name=_BAJAR))
                if not pedido and bajar.count() == 1:
                    pedido = True
                    bajar.click(timeout=10000)
                elif not pedido:
                    nombres = [x.get_attribute("aria-label") or x.inner_text() for x in sobre[-1].get_by_role("button").all()]
                    motivo = f"{OTRA_FORMA} Botones de la ventana: {', '.join(_botones(nombres)) or 'ninguno'}."
        if descargas:
            with open(descargas[0].path(), "rb") as archivo:
                contenido = archivo.read()
        elif encima and contenido:  # el navegador también puede bajar lo que mostraba: que termine antes de seguir
            pagina.wait_for_timeout(1000)
    except Error:
        contenido = None
    finally:
        pagina.remove_listener("download", bajo)
        pagina.context.remove_listener("page", nueva)
        for otra in abiertas:
            try:
                otra.close()
            except Error:
                pass
        if encima or pagina.url != antes:  # se vuelve a cargar la lista: así nada queda tapando la fila siguiente
            pagina.goto(antes, wait_until="domcontentloaded", timeout=60000)
    if contenido and contenido.startswith(b"%PDF"):
        return contenido, None
    return None, motivo


_MARCA = r"(?:visa|master\s?card|american express|amex|discover)"
_TARJETA = (r"(?:[*•xX·]{2,}[ -]*)+(\d{4})(?!\d)", r"(?:ending (?:in|with)|terminad[ao] en|terminaci[oó]n)[^\d\n]{0,4}(\d{4})(?!\d)",
            _MARCA + r"(?:\s+(?:card|cr[eé]dito|credit))?[ \t:#-]{1,4}(\d{4})(?!\d)")
_DIA_DE_PAGO = r"(?:payment date|date paid|paid on|fecha de(?:l)? pago|pagad[ao](?: el)?)[\s:|]{0,5}"
_FORMAS = ((r"[A-Za-z]{3,9} \d{1,2}, \d{4}", ("%B %d, %Y", "%b %d, %Y")), (r"\d{1,2}-[A-Za-z]{3}-\d{4}", ("%d-%b-%Y",)),
           (r"\d{4}-\d{2}-\d{2}", ("%Y-%m-%d",)))  # 03/04/2026 no: no se sabe cuál es el mes


def leer_pago(texto):
    """La terminación de la tarjeta y el día del pago. Lo que no está claro, o sale de dos formas distintas, queda en None."""
    tarjetas = {t for patron in _TARJETA for t in re.findall(patron, texto, re.I)}
    dias = set()
    for forma, formatos in _FORMAS:
        for dia in re.findall(_DIA_DE_PAGO + f"({forma})", texto, re.I):
            for formato in formatos:
                try:
                    dias.add(datetime.strptime(dia.title(), formato).date().isoformat())
                    break
                except ValueError:
                    continue
    for dia in re.findall(_DIA_DE_PAGO + r"(\d{1,2} (?:de )?[a-z]{3,10}\.? (?:de )?\d{4})", texto, re.I):  # así lo escribe Adobe en español
        dias |= {d.isoformat() for d in _fechas(dia, date.today())}
    return {"tarjeta": tarjetas.pop() if len(tarjetas) == 1 else None, "pagado": dias.pop() if len(dias) == 1 else None}


def completar_pagos(registro, carpeta, ocr=None):
    """Lee la tarjeta y el día de los recibos que ya están en el equipo, sin entrar a ninguna cuenta."""
    for r in registro.recibos_sin_leer():
        archivo = carpeta / r["archivo"]
        if not archivo.is_file():
            continue
        try:
            leido = leer_documento(archivo.read_bytes(), archivo.name, ocr)
        except Exception:  # noqa: BLE001 - un PDF dañado no frena la entrega; queda vacío
            continue
        registro.anotar_pago(r["proveedor"], r["clave"], **leer_pago(leido["texto"] or ""))


def _fechas(texto, cerca):
    """Todas las fechas del texto. Las de solo números se leen de las dos formas y vale la más próxima a `cerca`."""
    halladas = set()

    def suma(anio, mes, dia):
        try:
            return date(int(anio), int(mes), int(dia))
        except ValueError:
            return None
    for dia, mes, anio in re.findall(r"\b(\d{1,2})[ .-]+(?:de )?([a-záéíóú]{3})[a-z]*\.?[ ,.-]+(?:de )?(\d{4})\b", texto, re.I):
        halladas.add(suma(anio, _MESES.get(mes.lower(), 0), dia))
    for mes, dia, anio in re.findall(r"\b([a-z]{3})[a-z]*\.? (\d{1,2}),? (\d{4})\b", texto, re.I):
        halladas.add(suma(anio, _MESES.get(mes.lower(), 0), dia))
    for anio, mes, dia in re.findall(r"\b(\d{4})-(\d{2})-(\d{2})\b", texto):
        halladas.add(suma(anio, mes, dia))
    for a, b, anio in re.findall(r"\b(\d{1,2})/(\d{1,2})/(\d{4})\b", texto):
        posibles = [x for x in (suma(anio, a, b), suma(anio, b, a)) if x]
        halladas.add(min(posibles, key=lambda x: abs((x - cerca).days)) if posibles else None)
    return halladas - {None}


def comprobar(contenido, factura, ocr=None):
    """¿El recibo es de esa factura? None si lo es, o el motivo.

    En Adobe todos los meses de una cuenta llevan el mismo pedido y casi siempre el mismo valor: esos dos datos no dicen de qué
    mes es. Por eso tiene que traer el número de la factura o, si solo trae el pedido, también su fecha."""
    texto = leer_documento(contenido, "recibo.pdf", ocr)["texto"] or ""
    if not (factura["numero"] and re.search(rf"(?<!\d){re.escape(factura['numero'])}(?!\d)", texto)):
        if not (factura["pedido"] and factura["pedido"] in texto):
            return "El recibo no corresponde a esta factura: no trae su número ni su pedido."
        dia = date.fromisoformat(factura["fecha"])
        fechas = _fechas(texto, dia)
        if not fechas or not 0 <= (min(fechas) - dia).days <= 3:  # la primera: el periodo que cubre llega hasta el mes siguiente
            return "No se pudo comprobar que el recibo sea de ese mes."
    importes = {numero(x.rstrip(".,")) for x in re.findall(r"\d[\d.,]*", texto)}
    if factura["total"] is None or numero(factura["total"]) not in importes:
        return "El total del recibo no es el de la factura."
    return None
