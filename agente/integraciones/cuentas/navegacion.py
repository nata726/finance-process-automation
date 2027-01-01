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

from agente_millas import CAPTCHA, CODIGO_O_RETO, _visible  # el agente de puntos: mismas señales de código y captcha
from lector_documentos import leer as leer_documento
from playwright.sync_api import Error
from playwright.sync_api import TimeoutError as Tarda
from validar_factura import validar

from .amazon import bajar_pedidos
from .descarga import guardar_descarga
from .factura_pdf import PEDIDO_ADOBE, leer_adobe, leer_amazon
from .hechos import Visita

CORREO = "#EmailPage-EmailField, input[type=email], input[name=username], #ap_email_login, #ap_email"
CLAVE = "#PasswordPage-PasswordField, input[type=password]"
CODIGO = CODIGO_O_RETO + ", input[inputmode=numeric], input[data-id*=Code i]"
SEGUIR = re.compile(r"^\s*(Continuar|Continue|Siguiente|Next)\s*$", re.I)
ENVIAR_CODIGO = re.compile(r"enviaremos un c[oó]digo|send you a (verification )?code", re.I)
USAR_CLAVE = re.compile(r"(use|enter|sign in with) (your |a |my )?password|(usar?|ingresar?|con) (la |tu |una )?contrase[ñn]a", re.I)
# Lo mismo que pulsar «Cancelar» cuando Chrome ofrece entrar con la llave del teléfono: ese aviso no es de la página.
SIN_LLAVE = """(() => {
  const c = window.CredentialsContainer && CredentialsContainer.prototype;
  if (!c) return;
  const original = c.get;
  c.get = function (o) {
    return o && o.publicKey ? Promise.reject(new DOMException('Cancelado', 'NotAllowedError')) : original.call(this, o);
  };
})()"""
BAJAR = re.compile(r"(Descargar|Download) PDF", re.I)


@dataclass(frozen=True)
class Proveedor:
    nombre: str
    entrada: str
    facturas: str
    login: tuple       # trozos de dirección que indican que sigue en el inicio de sesión
    cuenta: str        # comienzo de la dirección cuando ya está dentro
    leer: Callable     # texto de la factura → datos
    llavero: str = ""  # ítem del Llavero con el acceso
    solo_clave: bool = False  # si ofrece entrar con la llave del teléfono, la cancela y sigue con la clave
    reto: str = ""     # señales propias de una comprobación de seguridad: ahí se detiene
    factura: str = ""  # dirección de la factura de un pedido, cuando se abre por su número
    identidad: str = ""  # dónde muestra el sitio el correo de la sesión. Con otro correo ahí, se detiene. Por confirmar en cada sitio real
    bajar: Callable | None = None  # cómo lista y guarda lo que falta, si no es con botones de descarga


ADOBE = Proveedor("adobe", "https://account.adobe.com/", "https://account.adobe.com/orders/billing-history",
                  ("auth.services.adobe.com", "adobelogin.com"), "https://account.adobe.com", leer_adobe, "finanzas-adobe")
# `language=en_US`: sin eso el sitio sale en el idioma del equipo y los lectores solo entienden inglés.
# La dirección de la factura es la del resumen para imprimir de cada pedido. Por confirmar con la primera corrida real.
AMAZON = Proveedor("amazon", "https://www.amazon.com/your-orders/orders?timeFilter=months-3&language=en_US",
                   "https://www.amazon.com/your-orders/orders?timeFilter=months-3&language=en_US", ("/ap/", "/ax/"),
                   "https://www.amazon.com/your-orders", leer_amazon, "finanzas-amazon", solo_clave=True,
                   reto="#captchacharacters, form[action*=validateCaptcha], iframe[id*=aamation], iframe[id*=aa-challenge]",
                   factura="https://www.amazon.com/gp/css/summary/print.html?orderID={pedido}&language=en_US", bajar=bajar_pedidos)
PROVEEDORES = {"adobe": ADOBE, "amazon": AMAZON}


def enmascarar(correo):
    usuario, _, dominio = correo.partition("@")
    return f"{usuario[:2]}…@{dominio}" if dominio else f"{correo[:2]}…"


def _texto(pagina):
    try:
        return pagina.locator("body").inner_text(timeout=3000)
    except Error:
        return ""


def _opcion_de_clave(pagina):
    opciones = pagina.get_by_role("link", name=USAR_CLAVE).or_(pagina.get_by_role("button", name=USAR_CLAVE))
    return opciones.filter(visible=True)


def pantalla(pagina, proveedor):
    """Qué muestra la ventana ahora: captcha, codigo, clave, correo, enviar_codigo, usar_clave, dentro o cargando."""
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
        if ENVIAR_CODIGO.search(_texto(pagina)):
            return "enviar_codigo"
        return "usar_clave" if proveedor.solo_clave and _opcion_de_clave(pagina).count() else "cargando"
    if pagina.url.startswith(proveedor.cuenta) and _texto(pagina).strip():
        return "dentro"
    return "cargando"


def _en_su_sitio(pagina, proveedor):
    """¿La ventana está en un sitio del proveedor? Solo ahí se escribe el correo, la clave o el código."""
    sitio = urlsplit(pagina.url).netloc
    propios = {urlsplit(direccion).netloc for direccion in (proveedor.entrada, proveedor.cuenta)}
    propios |= {trozo for trozo in proveedor.login if "." in trozo and "/" not in trozo}
    return any(sitio == propio or sitio.endswith("." + propio) for propio in propios)


_CORREO_ESCRITO = re.compile(r"[^\s@<>()]+@[^\s@<>()]+\w")


def _de_quien(pagina, proveedor, correo, visita, espera):
    """¿De quién es la sesión? «identidad_en_pagina», «otra_cuenta» o None si el sitio no lo dice. El correo no sale de aquí."""
    try:
        if proveedor.identidad:
            visto = _CORREO_ESCRITO.findall(pagina.locator(proveedor.identidad).first.inner_text(timeout=espera).lower())
            return None if not visto else "identidad_en_pagina" if correo.lower() in visto else "otra_cuenta"
        if not visita.con_clave:  # con la clave recién aceptada ya se sabe
            pagina.get_by_text(correo).first.wait_for(state="attached", timeout=espera)
            return "identidad_en_pagina"
    except Error:  # no lo muestra; el mensaje trae el correo y no se deja subir
        pass
    return None


def _ingresar(pagina, proveedor, acceso, pedir_codigo, limite, pausa, decir, persona=False, visita=None):
    usuario, clave = acceso
    hecho, vistas, actual = set(), [], None
    if proveedor.solo_clave:
        pagina.add_init_script(SIN_LLAVE)
    pagina.goto(proveedor.entrada, wait_until="domcontentloaded", timeout=60000)
    visita.abierta()  # el portal respondió: desde aquí es una visita
    fin = time.monotonic() + limite
    while time.monotonic() < fin:
        pagina.wait_for_timeout(pausa)
        actual = pantalla(pagina, proveedor)
        if not vistas or vistas[-1] != actual:
            vistas.append(actual)
            visita.pantalla(actual)
            decir(f"Pantalla: {actual}")
            if persona and actual == "captcha":
                decir("Pasa tú la comprobación de «soy humano» en la ventana. El agente no la toca: espera y sigue solo.")
        if persona and actual == "captcha":
            continue
        if actual in ("captcha", "dentro"):
            return actual, vistas
        if actual in ("correo", "codigo", "clave", "usar_clave") and not _en_su_sitio(pagina, proveedor):
            return "otro_sitio", vistas  # un formulario parecido en otro sitio: ahí no se escribe nada
        try:
            if actual == "correo" and "correo" not in hecho:
                pagina.locator(CORREO).first.fill(usuario)
                pagina.keyboard.press("Enter")
                visita.autenticar()
                hecho.add("correo")
            elif actual == "enviar_codigo" and "enviar_codigo" not in hecho:
                pagina.get_by_role("button", name=SEGUIR).first.click()
                hecho.add("enviar_codigo")
            elif actual == "usar_clave" and "usar_clave" not in hecho:
                _opcion_de_clave(pagina).first.click()
                hecho.add("usar_clave")
            elif actual == "codigo" and "codigo" not in hecho:
                codigo = pedir_codigo()
                if codigo:
                    pagina.locator(CODIGO).first.click()
                    pagina.keyboard.type(str(codigo))
                    visita.autenticar("codigo")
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
                visita.autenticar("clave")
                hecho.add("clave")
                pagina.wait_for_timeout(pausa * 3)
        except Error:
            # El mensaje del navegador trae lo que se iba a escribir: no se deja subir.
            return "no_se_pudo_escribir", vistas
    return {"codigo": "falta_codigo", "captcha": "captcha"}.get(actual, "sin_terminar"), vistas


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



_MESES = {m: i for i, nombres in enumerate(("ene jan", "feb", "mar", "abr apr", "may", "jun", "jul", "ago aug", "sep", "oct", "nov",
                                            "dic dec"), start=1) for m in nombres.split()}


def _fecha_y_pedido(clave):
    """La fecha y el pedido que muestra la fila, iguales en español y en inglés. Así un cambio de idioma no la repite."""
    texto = clave.lower()
    dia_mes = re.search(r"(\d{1,2})\W+(?:de\W+)?([a-z]{3})[a-z]*\W+(?:de\W+)?(\d{4})", texto)
    mes_dia = re.search(r"([a-z]{3})[a-z]*\W+(\d{1,2})\W+(\d{4})", texto)
    dia, mes, anio = dia_mes.groups() if dia_mes else (mes_dia[2], mes_dia[1], mes_dia[3]) if mes_dia else (None, None, None)
    pedido = re.search(PEDIDO_ADOBE, clave)
    if mes not in _MESES or not pedido:
        return None, None
    return f"{anio}-{_MESES[mes]:02d}-{int(dia):02d}", pedido.group(0)


def bajar_una(pagina, boton, clave, proveedor, cuenta, registro, carpeta, ocr=None):
    """Descarga, lee y registra la factura de ese botón. Devuelve lo que se cuenta como nuevo, o None si ya estaba."""
    with pagina.expect_download(timeout=60000) as espera:
        boton.click()
    temporal = carpeta / f".descarga-{uuid.uuid4().hex}.pdf"  # propio: puede haber otra cuenta bajando a la vez
    espera.value.save_as(temporal)
    leido = leer_documento(temporal.read_bytes(), "factura.pdf", ocr)  # texto directo; OCR solo si no lo trae
    datos = proveedor.leer(leido["texto"])
    validacion = validar(datos)
    # Sin número legible, el nombre sale de la cuenta y la factura: así no pisa la de otra cuenta.
    numero = datos["numero"] or f"sin-numero-{hashlib.sha256(f'{cuenta}|{clave}'.encode()).hexdigest()[:8]}"
    nombre = f"{proveedor.nombre}-{datos['fecha'] or 'sin-fecha'}-{numero}.pdf"
    return guardar_descarga(registro, carpeta, temporal, proveedor.nombre, cuenta, clave, datos, nombre, leido["lectura"], validacion)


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
    claves = [_fecha_y_pedido(_clave(boton.nth(i).evaluate(_BLOQUE))) for i in range(boton.count())]
    for i in range(boton.count()):
        uno = boton.nth(i)
        clave = _clave(uno.evaluate(_BLOQUE))
        datos_de_la_fila = _fecha_y_pedido(clave)
        if registro.tiene(proveedor.nombre, clave, carpeta) or (
                claves.count(datos_de_la_fila) == 1 and registro.reconocer(proveedor.nombre, cuenta, clave, *datos_de_la_fila)
                and registro.tiene(proveedor.nombre, clave, carpeta)):
            ya_estaban += 1
            continue
        nueva = bajar_una(pagina, uno, clave, proveedor, cuenta, registro, carpeta, ocr)
        if nueva:
            nuevas.append(nueva)
        else:
            ya_estaban += 1
        pagina.wait_for_timeout(pausa)
    return nuevas, ya_estaban


def obtener(pagina, proveedor, acceso, registro, carpeta, pedir_codigo=lambda: None, limite=420, pausa=1500,
            decir=print, ocr=None, persona=False):
    """Entra y baja lo que falta. Devuelve el estado y lo bajado, sin clave, sin código y sin importes.

    Cada factura se lee y se valida al bajarla. `por_revisar` cuenta las que no cuadran o se leyeron con OCR.
    `persona`: hay alguien frente a la ventana, así que ante una comprobación de seguridad espera a que la pase."""
    registro = registro.de(acceso[0])
    visita, evidencia = Visita(registro), None
    try:
        estado, vistas = _ingresar(pagina, proveedor, acceso, pedir_codigo, limite, pausa, decir, persona, visita)
        if estado == "dentro":
            evidencia = _de_quien(pagina, proveedor, acceso[0], visita, max(1000, pausa * 2))
            estado = "otra_cuenta" if evidencia == "otra_cuenta" else estado
    except BaseException:
        visita.terminar("cortado")
        raise
    visita.terminar(estado, evidencia)
    nuevas, ya_estaban, demas = [], 0, {}
    if estado == "dentro":
        cuenta = enmascarar(acceso[0])
        with visita.extrayendo() as fin:  # lo que falle desde aquí no cambia que se haya entrado
            if proveedor.bajar:
                nuevas, ya_estaban, demas = proveedor.bajar(pagina, proveedor, cuenta, registro, carpeta, pausa, ocr,
                                                            lambda: pantalla(pagina, proveedor))
            else:
                nuevas, ya_estaban = _bajar(pagina, proveedor, cuenta, registro, carpeta, pausa, ocr)
            fin["motivo"] = demas.get("estado", "completa")
        estado = "completado"
    return {"proveedor": proveedor.nombre, "estado": estado, "nuevas": len(nuevas), "ya_estaban": ya_estaban,
            "por_revisar": sum(1 for f in nuevas if f["validacion"] != "consistente" or f["lectura"] != "texto"),
            "pantallas": vistas, "facturas": nuevas, **demas}
