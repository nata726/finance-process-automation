"""Los pedidos de Amazon: recorre «Your Orders» y guarda la factura de cada pedido que falta. Solo abre páginas.

Usa el mismo ingreso que las demás cuentas (`agente.py`). Aquí va lo que cambia: la lista de pedidos y la página de
la factura, que se guarda como PDF con el número de orden por nombre. No compra, no cancela y no pulsa botones.

- Un pedido que todavía no sale completo no se guarda: su factura cambia. Se cuenta en `en_camino` y se vuelve a mirar.
- Si el sitio cierra la sesión, muestra una comprobación de seguridad o cambia la lista, se detiene y lo dice.
"""

import os
import re
import uuid
from datetime import date, datetime, timedelta
from pathlib import Path

from lector_documentos import leer as leer_documento
from validar_factura import validar

POR_PAGINA, MAXIMO_DE_PAGINAS = 10, 30
PEDIDO = re.compile(r"\d{3}-\d{7}-\d{7}")
_TARJETA = re.compile(r"Order placed\s+([A-Z][a-z]+ \d{1,2},\s*\d{4})(?:(?!Order placed).)*?Order #\s*([\w-]+)", re.I | re.S)
_SIN_PEDIDOS = re.compile(r"\b0 orders\b|not placed any orders", re.I)


def dias():
    """Cuántos días hacia atrás se miran: FACTURAS_DIAS, 60 si no se dice. La lista llega a tres meses."""
    try:
        return min(90, max(1, int(os.environ.get("FACTURAS_DIAS") or 60)))
    except ValueError:
        return 60


def _abrir(pagina, direccion, proveedor, ver):
    """Abre una página de la cuenta. Devuelve el motivo si hay que parar, o None si se puede leer."""
    pagina.goto(direccion, wait_until="domcontentloaded", timeout=60000)
    if ver() == "captcha":
        return "captcha"
    return "sesion_cerrada" if any(trozo in pagina.url for trozo in proveedor.login) else None


def _pedidos_recientes(pagina, proveedor, desde, pausa, ver):
    """Los números de los pedidos hechos desde esa fecha, los que no se saben leer y el motivo si hubo que parar."""
    numeros, raros = [], 0
    for vuelta in range(MAXIMO_DE_PAGINAS):
        freno = _abrir(pagina, f"{proveedor.facturas}&startIndex={vuelta * POR_PAGINA}", proveedor, ver)
        if freno:
            return numeros, raros, freno
        pagina.wait_for_timeout(pausa)
        texto = pagina.locator("body").inner_text(timeout=10000)
        tarjetas = [(datetime.strptime(re.sub(r"\s+", " ", dia), "%B %d, %Y").date(), numero)
                    for dia, numero in _TARJETA.findall(texto)]
        if not tarjetas:
            return numeros, raros, None if vuelta or _SIN_PEDIDOS.search(texto) else "lista_ilegible"
        nuevos = [n for dia, n in tarjetas if dia >= desde and n not in numeros]
        numeros += [n for n in nuevos if PEDIDO.fullmatch(n)]
        raros += sum(1 for n in nuevos if not PEDIDO.fullmatch(n))
        if not nuevos or len(tarjetas) < POR_PAGINA:
            break
    return numeros, raros, None


def bajar_pedidos(pagina, proveedor, cuenta, registro, carpeta, pausa, ocr, ver):
    """Baja lo que falta. Devuelve lo nuevo, cuántos ya estaban y lo demás que pasó, sin importes."""
    carpeta = Path(carpeta)
    carpeta.mkdir(parents=True, exist_ok=True)
    numeros, sin_leer, freno = _pedidos_recientes(pagina, proveedor, date.today() - timedelta(days=dias()), pausa, ver)
    nuevas, ya_estaban, en_camino = [], 0, 0
    for numero in numeros if freno is None else []:
        if registro.tiene(proveedor.nombre, numero):
            ya_estaban += 1
            continue
        freno = _abrir(pagina, proveedor.factura.format(pedido=numero), proveedor, ver)
        if freno:
            break
        pagina.wait_for_timeout(pausa)
        contenido = pagina.pdf(format="Letter", print_background=True)
        leido = leer_documento(contenido, f"{numero}.pdf", ocr)
        datos = proveedor.leer(leido["texto"])
        if datos["pendiente"]:
            en_camino += 1
            continue
        if datos["numero"] != numero:  # la página no es la factura de ese pedido: no se guarda como si lo fuera
            sin_leer += 1
            continue
        validacion = validar(datos)
        temporal = carpeta / f".descarga-{uuid.uuid4().hex}.pdf"
        temporal.write_bytes(contenido)
        temporal.replace(carpeta / f"{numero}.pdf")
        registro.guardar(proveedor.nombre, cuenta, numero, datos, f"{numero}.pdf", leido["lectura"], validacion)
        nuevas.append({"fecha": str(datos["fecha"] or ""), "numero": numero, "archivo": f"{numero}.pdf",
                       "lectura": leido["lectura"], "validacion": validacion["estado"]})
    return nuevas, ya_estaban, {"en_camino": en_camino, "sin_leer": sin_leer, **({"estado": freno} if freno else {})}
