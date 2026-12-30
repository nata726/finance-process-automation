"""El agente de cuentas: entra a la cuenta de un proveedor y baja las facturas que todavía no tiene.

Reconoce cada pantalla del inicio de sesión en el orden en que llegue y hace cada acción una sola vez. Lo propio
de cada proveedor (direcciones y cómo leer su factura) va en `Proveedor`; el recorrido es el mismo.

Se detiene, sin insistir, ante un captcha o una clave que el sitio no acepta. El código de verificación llega por
`pedir_codigo`: lo entrega n8n desde el correo de la cuenta o, si no, lo escribe la persona en la ventana.
La clave y el código no se imprimen, no se guardan y no van en el resultado.
"""

import hashlib
import re
import time
import uuid
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path
from urllib.parse import urlsplit

from agente import CAPTCHA, CODIGO_O_RETO, _visible  # el agente de puntos: mismas señales de código y captcha
from lector_documentos import leer as leer_documento
from playwright.sync_api import Error
from playwright.sync_api import TimeoutError as Tarda
from validar_factura import validar

from .amazon import bajar_pedidos
from .factura_pdf import leer_adobe, leer_amazon

CORREO = "#EmailPage-EmailField, input[type=email], input[name=username]"
CLAVE = "#PasswordPage-PasswordField, input[type=password]"
CODIGO = CODIGO_O_RETO + ", input[inputmode=numeric], input[data-id*=Code i]"
SEGUIR = re.compile(r"^\s*(Continuar|Continue|Siguiente|Next)\s*$", re.I)
ENVIAR_CODIGO = re.compile(r"enviaremos un c[oó]digo|send you a (verification )?code", re.I)
BAJAR = "Descargar PDF"


@dataclass(frozen=True)
class Proveedor:
    nombre: str
    entrada: str
    facturas: str
    login: tuple       # trozos de dirección que indican que sigue en el inicio de sesión
    cuenta: str        # comienzo de la dirección cuando ya está dentro
    leer: Callable     # texto de la factura → datos
    llavero: str = ""  # ítem del Llavero con el acceso
    reto: str = ""     # señales propias de una comprobación de seguridad: ahí se detiene
    factura: str = ""  # dirección de la factura de un pedido, cuando se abre por su número
    bajar: Callable | None = None  # cómo lista y guarda lo que falta, si no es con botones de descarga


ADOBE = Proveedor("adobe", "https://account.adobe.com/", "https://account.adobe.com/orders/billing-history",
                  ("auth.services.adobe.com", "adobelogin.com"), "https://account.adobe.com", leer_adobe, "finanzas-adobe")
# La dirección de la factura es la del resumen para imprimir de cada pedido. Por confirmar con la primera corrida real.
AMAZON = Proveedor("amazon", "https://www.amazon.com/your-orders/orders?timeFilter=months-3",
                   "https://www.amazon.com/your-orders/orders?timeFilter=months-3", ("/ap/", "/ax/"),
                   "https://www.amazon.com/your-orders", leer_amazon, "finanzas-amazon",
                   reto="#captchacharacters, form[action*=validateCaptcha], iframe[id*=aamation], iframe[id*=aa-challenge]",
                   factura="https://www.amazon.com/gp/css/summary/print.html?orderID={pedido}", bajar=bajar_pedidos)
PROVEEDORES = {"adobe": ADOBE, "amazon": AMAZON}


def enmascarar(correo):
    usuario, _, dominio = correo.partition("@")
    return f"{usuario[:2]}…@{dominio}" if dominio else f"{correo[:2]}…"


def _texto(pagina):
    try:
        return pagina.locator("body").inner_text(timeout=3000)
    except Error:
        return ""


def pantalla(pagina, proveedor):
    """Qué muestra la ventana ahora: captcha, codigo, clave, correo, enviar_codigo, dentro o cargando."""
    if _visible(pagina, CAPTCHA + (f", {proveedor.reto}" if proveedor.reto else "")):
        return "captcha"
    if _visible(pagina, CODIGO):
        return "codigo"
    if _visible(pagina, CLAVE):
        return "clave"
    if _visible(pagina, CORREO):
        return "correo"
    en_login = any(trozo in pagina.url for trozo in proveedor.login)
    if en_login:
        return "enviar_codigo" if ENVIAR_CODIGO.search(_texto(pagina)) else "cargando"
    if pagina.url.startswith(proveedor.cuenta) and _texto(pagina).strip():
        return "dentro"
    return "cargando"


def _en_su_sitio(pagina, proveedor):
    """¿La ventana está en un sitio del proveedor? Solo ahí se escribe el correo, la clave o el código."""
    sitio = urlsplit(pagina.url).netloc
    propios = {urlsplit(direccion).netloc for direccion in (proveedor.entrada, proveedor.cuenta)}
    propios |= {trozo for trozo in proveedor.login if "." in trozo and "/" not in trozo}
    return any(sitio == propio or sitio.endswith("." + propio) for propio in propios)


def _ingresar(pagina, proveedor, acceso, pedir_codigo, limite, pausa, decir):
    usuario, clave = acceso
    hecho, vistas, actual = set(), [], None
    pagina.goto(proveedor.entrada, wait_until="domcontentloaded", timeout=60000)
    fin = time.monotonic() + limite
    while time.monotonic() < fin:
        pagina.wait_for_timeout(pausa)
        actual = pantalla(pagina, proveedor)
        if not vistas or vistas[-1] != actual:
            vistas.append(actual)
            decir(f"Pantalla: {actual}")
        if actual in ("captcha", "dentro"):
            return actual, vistas
        if actual in ("correo", "codigo", "clave") and not _en_su_sitio(pagina, proveedor):
            return "otro_sitio", vistas  # un formulario parecido en otro sitio: ahí no se escribe nada
        try:
            if actual == "correo" and "correo" not in hecho:
                pagina.locator(CORREO).first.fill(usuario)
                pagina.keyboard.press("Enter")
                hecho.add("correo")
            elif actual == "enviar_codigo" and "enviar_codigo" not in hecho:
                pagina.get_by_role("button", name=SEGUIR).first.click()
                hecho.add("enviar_codigo")
            elif actual == "codigo" and "codigo" not in hecho:
                codigo = pedir_codigo()
                if codigo:
                    pagina.locator(CODIGO).first.click()
                    pagina.keyboard.type(str(codigo))
                    pagina.wait_for_timeout(pausa)
                    if pantalla(pagina, proveedor) == "codigo":
                        pagina.keyboard.press("Enter")
                    hecho.add("codigo")
            elif actual == "clave":
                if "clave" in hecho:
                    if pagina.locator(CLAVE).first.input_value() == "":
                        return "clave_rechazada", vistas
                    continue
                pagina.locator(CLAVE).first.fill(clave)
                pagina.keyboard.press("Enter")
                hecho.add("clave")
                pagina.wait_for_timeout(pausa * 3)
        except Error:
            # El mensaje del navegador trae lo que se iba a escribir: no se deja subir.
            return "no_se_pudo_escribir", vistas
    return ("falta_codigo" if actual == "codigo" else "sin_terminar"), vistas


# El bloque de una factura es el contenedor más grande que tiene un solo botón de descarga. Así da igual si el
# sitio la muestra como fila de una tabla o como tarjeta (cambia con el ancho de la ventana).
_BLOQUE = """boton => {
  const cuantos = n => n.querySelectorAll('[aria-label="' + boton.getAttribute('aria-label') + '"]').length;
  let nodo = boton, bloque = boton;
  while (true) {
    const padre = nodo.parentElement || (nodo.getRootNode() && nodo.getRootNode().host);
    if (!padre || cuantos(padre) > 1) break;
    nodo = bloque = padre;
  }
  return bloque.innerText;
}"""
_ETIQUETA = re.compile(r"^[^:|]{1,25}:\s*")


def _clave(texto):
    """Fecha, tipo y número de pedido de una factura, iguales en tabla y en tarjeta."""
    lineas = [_ETIQUETA.sub("", linea.strip()) for linea in texto.split("\n") if linea.strip()]
    return "|".join(lineas[:3])


def _bajar(pagina, proveedor, cuenta, registro, carpeta, pausa, ocr=None):
    carpeta = Path(carpeta)
    carpeta.mkdir(parents=True, exist_ok=True)
    pagina.goto(proveedor.facturas, wait_until="domcontentloaded", timeout=60000)
    boton = pagina.get_by_role("button", name=BAJAR)
    try:
        boton.first.wait_for(timeout=30000)
    except Tarda:
        return [], 0
    nuevas, ya_estaban = [], 0
    for i in range(boton.count()):
        uno = boton.nth(i)
        clave = _clave(uno.evaluate(_BLOQUE))
        if registro.tiene(proveedor.nombre, clave):
            ya_estaban += 1
            continue
        with pagina.expect_download(timeout=60000) as espera:
            uno.click()
        temporal = carpeta / f".descarga-{uuid.uuid4().hex}.pdf"  # propio: puede haber otra cuenta bajando a la vez
        espera.value.save_as(temporal)
        leido = leer_documento(temporal.read_bytes(), "factura.pdf", ocr)  # texto directo; OCR solo si no lo trae
        datos = proveedor.leer(leido["texto"])
        validacion = validar(datos)
        # Sin número legible, el nombre sale de la cuenta y la factura: así no pisa la de otra cuenta.
        numero = datos["numero"] or f"sin-numero-{hashlib.sha256(f'{cuenta}|{clave}'.encode()).hexdigest()[:8]}"
        nombre = f"{proveedor.nombre}-{datos['fecha'] or 'sin-fecha'}-{numero}.pdf"
        temporal.replace(carpeta / nombre)
        registro.guardar(proveedor.nombre, cuenta, clave, datos, nombre, leido["lectura"], validacion)
        nuevas.append({"fecha": str(datos["fecha"] or ""), "numero": datos["numero"], "archivo": nombre,
                       "lectura": leido["lectura"], "validacion": validacion["estado"]})
        pagina.wait_for_timeout(pausa)
    return nuevas, ya_estaban


def obtener(pagina, proveedor, acceso, registro, carpeta, pedir_codigo=lambda: None, limite=420, pausa=1500,
            decir=print, ocr=None):
    """Entra y baja lo que falta. Devuelve el estado y lo bajado, sin clave, sin código y sin importes.

    Cada factura se lee y se valida al bajarla. `por_revisar` cuenta las que no cuadran o se leyeron con OCR."""
    estado, vistas = _ingresar(pagina, proveedor, acceso, pedir_codigo, limite, pausa, decir)
    nuevas, ya_estaban, demas = [], 0, {}
    if estado == "dentro":
        cuenta = enmascarar(acceso[0])
        if proveedor.bajar:
            nuevas, ya_estaban, demas = proveedor.bajar(pagina, proveedor, cuenta, registro, carpeta, pausa, ocr,
                                                        lambda: pantalla(pagina, proveedor))
        else:
            nuevas, ya_estaban = _bajar(pagina, proveedor, cuenta, registro, carpeta, pausa, ocr)
        estado = "completado"
    return {"proveedor": proveedor.nombre, "estado": estado, "nuevas": len(nuevas), "ya_estaban": ya_estaban,
            "por_revisar": sum(1 for f in nuevas if f["validacion"] != "consistente" or f["lectura"] != "texto"),
            "pantallas": vistas, "facturas": nuevas, **demas}
