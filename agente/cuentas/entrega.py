"""La entrega de suscripciones: la factura y el recibo de cada cuenta y mes, en la carpeta compartida de Drive.

Va en secuencia, una cuenta a la vez: memoria → entrar → factura → recibo → comprobar → Drive → anotar. Cada paso queda en
el registro, así que si algo se corta se retoma donde quedó. Lo que ya está no se vuelve a bajar, salvo que se pida con
`otra_vez`. Si a una cuenta no le falta nada, o aún no llega su día de cobro, ni se entra.

    Subscription Receipts / Adobe / 2026-12 / Ana / Factura-<número>.pdf y Recibo-<número>.pdf
"""

import calendar
import hashlib
import re
import uuid
from dataclasses import dataclass
from datetime import date, timedelta
from pathlib import Path

from playwright.sync_api import TimeoutError as Tarda

from .drive import Destino  # noqa: F401 - parte de lo que se usa desde fuera
from .factura_pdf import PEDIDO_ADOBE
from .navegacion import _BLOQUE, BAJAR, _clave, _fecha_y_pedido, bajar_una
from .recibo import DE_OTRA, ES_LA_FACTURA, _fechas, completar_pagos, comprobar, traer

MES = re.compile(r"20\d{2}-(0[1-9]|1[0-2])")
NOMBRE = re.compile(r"[\w][\w .-]{0,39}")
LISTO, FALTA, NO_TOCA, NO_HAY, REVISAR, BAJADO = "en Drive", "falta", "aún no toca", "no hay", "por revisar", "descargado"
SIN_LISTA = "No cargó la lista de facturas."
POR_QUE = {"lista_sin_entender": "Cargó la lista de facturas, pero no se entendió.",
           "clave_rechazada": "Adobe no aceptó la clave guardada.", "falta_codigo": "Adobe pidió un código y nadie lo escribió.",
           "captcha": "Adobe pidió comprobar que es una persona.", "sin_acceso": "No hay acceso guardado para esta cuenta.",
           "ventana_cerrada": "Se cerró la ventana.", "sin_ventana": "No se pudo abrir la ventana.", "lista_ilegible": SIN_LISTA,
           "otro_sitio": "Adobe llevó a otro sitio para entrar; ahí el agente no escribe nada.", "sin_terminar": "La página de entrada no terminó."}


@dataclass(frozen=True)
class Cuenta:
    texto: str   # adobe:ana
    nombre: str  # el de su carpeta
    correo: str  # enmascarado, como está en el registro


def leer_lista(ruta):
    """Las cuentas que se entregan y las pendientes. Una por línea: `adobe:ana = Ana`, o `adobe:x = X ! motivo`."""
    activas, pendientes = [], []
    for linea in Path(ruta).read_text(encoding="utf-8").splitlines():
        linea = linea.strip()
        if not linea or linea.startswith("#"):
            continue
        resto, _, motivo = (x.strip() for x in linea.partition("!"))
        texto, _, nombre = (x.strip() for x in resto.partition("="))
        nombre = nombre or texto.partition(":")[2].capitalize()
        if not NOMBRE.fullmatch(nombre):
            raise ValueError(f"El nombre de la carpeta de {texto} solo puede llevar letras, números, espacios, puntos y guiones.")
        (pendientes if motivo else activas).append((texto, nombre, motivo) if motivo else (texto, nombre))
    return activas, pendientes


def dia_de_cobro(fechas, mes):
    """El día en que esa cuenta cobra ese mes, por sus últimas facturas. Quien cobra el 31 cobra el último día."""
    anio, numero = map(int, mes.split("-"))
    dia = max(f.day for f in sorted(fechas)[-3:])
    return date(anio, numero, min(dia, calendar.monthrange(anio, numero)[1]))


def _toca(facturas, mes, hoy):
    """¿Ya se puede buscar? Desde el día siguiente al cobro: Adobe tarda hasta 24 horas en mostrarla."""
    if mes > hoy.isoformat()[:7]:
        return False
    fechas = [date.fromisoformat(f["fecha"]) for f in facturas if f["fecha"]]
    return not fechas or hoy > dia_de_cobro(fechas, mes)


def _situacion(registro, cuenta, meses, carpeta, hoy, motivos=None):
    """Qué hay y qué falta de cada mes, solo con la memoria."""
    motivos = motivos or {}
    facturas = registro.con_recibo(cuenta.texto.split(":")[0], cuenta.correo)
    antes = {f["mes"]: f for f in registro.entregas() if f["cuenta"] == cuenta.nombre}
    esta = lambda archivo: bool(archivo) and (carpeta / archivo).is_file()  # noqa: E731
    filas = []
    for mes in meses:
        del_mes = [f for f in facturas if (f["fecha"] or "").startswith(mes)]
        if not del_mes:
            estado = NO_HAY if antes.get(mes, {}).get("factura") == NO_HAY else FALTA if _toca(facturas, mes, hoy) else NO_TOCA
            filas.append({"cuenta": cuenta.nombre, "mes": mes, "factura": estado, "recibo": estado, "motivo": None if estado != FALTA else motivos.get(
                "cuenta") or motivos.get(mes) or "Adobe todavía no muestra la factura."})
            continue
        docs = [(LISTO if f["entrega"] else BAJADO if esta(f["archivo"]) else FALTA,
                 LISTO if f["r_entrega"] else REVISAR if f["r_estado"] == REVISAR else BAJADO if f["r_estado"] == BAJADO and esta(f["r_archivo"])
                 else FALTA, f) for f in del_mes]
        orden = (FALTA, REVISAR, BAJADO, LISTO)  # si hay varias facturas en el mes, vale la más atrasada
        factura, recibo = (min((d[i] for d in docs), key=orden.index) for i in (0, 1))
        porque = None if (factura, recibo) == (LISTO, LISTO) else (motivos.get("cuenta") if FALTA in (factura, recibo) else None) or next(
            (d[2]["r_motivo"] for d in docs if d[1] in (FALTA, REVISAR) and d[2]["r_motivo"]), None) or motivos.get("drive")
        filas.append({"cuenta": cuenta.nombre, "mes": mes, "factura": factura, "recibo": recibo, "motivo": porque,
                      "enlace_factura": docs[0][2]["entrega"], "enlace_recibo": docs[0][2]["r_entrega"],
                      "proveedor": docs[0][2]["proveedor"], "claves": "\n".join(d[2]["clave"] for d in docs)})
    return filas


def _el_recibo(pagina, boton, factura, registro, carpeta, ocr, espera):
    """Trae el recibo, comprueba que sea de esa factura y lo anota. Uno que ya estaba bien no se reemplaza."""
    contenido, motivo = traer(pagina, boton, espera)
    huella = hashlib.sha256(contenido).hexdigest() if contenido else None
    if contenido and huella == factura["huella"]:
        contenido, motivo = None, ES_LA_FACTURA
    tenia = factura["r_estado"] == BAJADO and (factura["r_entrega"] or (carpeta / factura["r_archivo"]).is_file())
    if not contenido:
        if not tenia:
            registro.anotar_recibo(factura["proveedor"], factura["clave"], FALTA, motivo=motivo)
        return
    motivo = DE_OTRA if registro.recibo_de_otra(factura["proveedor"], factura["clave"], huella) else comprobar(contenido, factura, ocr)
    if tenia and not motivo:
        return  # es el mismo pago: queda el que ya estaba
    nombre = f"recibo-{factura['proveedor']}-{factura['fecha']}-{factura['numero']}{f'-{huella[:8]}' if tenia or motivo else ''}.pdf"
    temporal = carpeta / f".recibo-{uuid.uuid4().hex}.pdf"
    temporal.write_bytes(contenido)
    temporal.replace(carpeta / nombre)
    if tenia:  # llegó otro distinto: se guardan los dos y sigue valiendo el primero hasta que alguien lo mire
        registro.anotar_recibo(factura["proveedor"], factura["clave"], BAJADO, factura["r_archivo"], None, f"Llegó otro distinto: {motivo}")
        return
    registro.anotar_recibo(factura["proveedor"], factura["clave"], REVISAR if motivo else BAJADO, nombre, huella, motivo)


_DE_ADENTRO_AFUERA = """boton => {
  const textos = [];
  for (let n = boton; n; n = n.parentElement || (n.getRootNode() && n.getRootNode().host)) textos.push(n.innerText || '');
  return textos;
}"""


def _fila_unica(boton, facturas):
    """(día, pedido, clave) cuando la lista tiene una sola factura, o None.

    No hay otra fila que marque el límite y Adobe la muestra con otra distribución: se toma el bloque más pequeño, alrededor
    del botón, que traiga una sola fecha. Si no muestra el pedido, vale el de la factura de ese día que ya se tenga."""
    for texto in boton.evaluate(_DE_ADENTRO_AFUERA):
        dias = _fechas(texto, date.today())
        if not dias:
            continue
        if len(dias) > 1:
            return None
        dia, pedido = dias.pop().isoformat(), re.search(PEDIDO_ADOBE, texto)
        pedido = pedido.group(0) if pedido else next((f["pedido"] for f in facturas if f["fecha"] == dia and f["pedido"]), None)
        return dia, pedido, f"{dia}|Factura|{pedido or 'sin pedido'}"
    return None


def _forma(boton):
    """Cómo está escrita la fila que no se entendió, sin datos: las letras salen como «a» y los dígitos como «9»."""
    textos = [t for t in boton.evaluate(_DE_ADENTRO_AFUERA) if re.search(r"\d", t)]
    lineas = [x.strip()[:40] for x in (textos[0] if textos else "").split("\n") if x.strip()][:12]
    return " / ".join(re.sub(r"[^\W\d_]", "a", re.sub(r"\d", "9", x)) for x in lineas) or "sin texto con números cerca del botón"


def _bajar_meses(meses, otra_vez, espera):
    """Lo que hace el agente ya dentro de la cuenta: mes por mes, la factura y después su recibo."""
    def bajar(pagina, proveedor, cuenta, registro, carpeta, pausa, ocr, ver):
        carpeta = Path(carpeta)
        carpeta.mkdir(parents=True, exist_ok=True)
        pagina.goto(proveedor.facturas, wait_until="domcontentloaded", timeout=60000)
        botones = pagina.get_by_role("button", name=BAJAR)
        try:
            botones.first.wait_for(timeout=max(1, espera) * 1000)
        except Tarda:
            return [], 0, {"estado": "captcha" if ver() == "captcha" else "lista_ilegible"}
        pagina.wait_for_timeout(pausa)
        cuantos = botones.count()
        filas = [(*_fecha_y_pedido(clave), i, clave) for i in range(cuantos) for clave in [_clave(botones.nth(i).evaluate(_BLOQUE))]]
        sola = _fila_unica(botones.first, registro.con_recibo(proveedor.nombre, cuenta)) if cuantos == 1 and not filas[0][0] else None
        if sola:
            filas = [(sola[0], sola[1], 0, sola[2])]
        if not any(f[0] for f in filas):
            return [], 0, {"estado": "lista_sin_entender", "detalle": f"{cuantos} con «Descargar PDF». Forma: {_forma(botones.first)}"}
        cerca = lambda dia: any((date.fromisoformat(dia) + timedelta(days=d)).isoformat()[:7] in meses for d in (-1, 0, 1))  # noqa: E731
        nuevas, ya_estaban = [], 0
        for dia, pedido, i, clave in sorted((f for f in filas if f[0] and cerca(f[0])), key=lambda f: f[0]):
            boton, unica = botones.nth(i), sum(1 for f in filas if f[:2] == (dia, pedido)) == 1
            if not registro.tiene(proveedor.nombre, clave) and unica:
                registro.reconocer(proveedor.nombre, cuenta, clave, dia, pedido)
            buscar = lambda clave=clave: next((f for f in registro.con_recibo(proveedor.nombre, cuenta)  # noqa: E731
                                               if f["clave"] == registro.clave_de(proveedor.nombre, clave)), None)
            factura = buscar()
            if factura is None or "factura" in otra_vez or not (factura["entrega"] or (carpeta / (factura["archivo"] or "")).is_file()):
                try:
                    nueva = bajar_una(pagina, boton, clave, proveedor, cuenta, registro, carpeta, ocr)
                except Tarda:  # el clic se trabó: se recarga la lista y se intenta una sola vez más, si la fila sigue siendo la misma
                    pagina.goto(proveedor.facturas, wait_until="domcontentloaded", timeout=60000)
                    boton.wait_for(timeout=60000)
                    if not sola and _clave(boton.evaluate(_BLOQUE)) != clave:
                        raise
                    nueva = bajar_una(pagina, boton, clave, proveedor, cuenta, registro, carpeta, ocr)
                nuevas += [nueva] if nueva else []
                boton.wait_for(timeout=60000)
                factura = buscar()
            else:
                ya_estaban += 1
            if factura is None or (factura["fecha"] or "")[:7] not in meses:
                continue
            if "recibo" in otra_vez or not (factura["r_entrega"] or factura["r_estado"] == REVISAR or (
                    factura["r_estado"] == BAJADO and (carpeta / factura["r_archivo"]).is_file())):
                _el_recibo(pagina, boton, factura, registro, carpeta, ocr, espera)
                botones.first.wait_for(timeout=60000)
            pagina.wait_for_timeout(pausa)
        return nuevas, ya_estaban, {}
    return bajar


def _subir(registro, cuenta, meses, carpeta, destino, proveedor):
    """Manda a su carpeta lo descargado, uno por uno. Devuelve el motivo si algo no quedó."""
    for f in registro.con_recibo(cuenta.texto.split(":")[0], cuenta.correo):
        mes = (f["fecha"] or "")[:7]
        if mes not in meses:
            continue
        for tipo, archivo, entrega, listo in (("factura", f["archivo"], f["entrega"], True), ("recibo", f["r_archivo"], f["r_entrega"], f["r_estado"] == BAJADO)):
            if entrega or not listo or not archivo or not (carpeta / archivo).is_file():
                continue
            enlace = destino.guardar(carpeta / archivo, proveedor, mes, cuenta.nombre, f"{tipo.capitalize()}-{f['numero'] or 'sin-numero'}.pdf")
            if not enlace:
                return "No se pudo guardar en Drive. Se reintenta sin volver a entrar a la cuenta."
            registro.anotar_entrega(f["proveedor"], f["clave"], tipo, enlace)
    return None


def _tipo(fila):
    """Qué clase de novedad es el estado de un mes."""
    hay = {fila["factura"], fila["recibo"]}
    return "necesita_persona" if REVISAR in hay else "falta" if hay & {FALTA, BAJADO} else "aviso" if NO_TOCA in hay else "listo"


def entregar(cuentas, meses, registro, carpeta, entrar, destino, decir=print, hoy=None, otra_vez=(), espera=30, proveedor="Adobe",
             antes_de_subir=lambda: None, ocr=None):
    """Deja en Drive lo que falte de esas cuentas y meses. `entrar(cuenta, bajar)` abre la cuenta y corre `bajar` adentro.

    Devuelve una fila por cuenta y mes, sin importes ni correos."""
    hoy, carpeta, meses = hoy or date.today(), Path(carpeta), sorted(set(meses))
    motivo = destino.comprobar()
    if motivo:
        return {"estado": "sin_drive", "motivo": motivo, "entregas": []}
    entregas = []
    for n, cuenta in enumerate(cuentas, start=1):
        def aviso(texto, tipo="aviso", mes=None, n=n, cuenta=cuenta):
            registro.anotar_novedad(tipo, texto, cuenta.texto, mes, origen="entrega")
            decir(f"[{n}/{len(cuentas)}] {cuenta.nombre} · {texto}")
        motivos, estado = {}, None
        try:
            filas = _situacion(registro, cuenta, meses, carpeta, hoy)
            if otra_vez or any(FALTA in (f["factura"], f["recibo"]) for f in filas):
                aviso("entrando por lo que falta")
                visto = entrar(cuenta, _bajar_meses(meses, set(otra_vez), espera))
                estado = visto["estado"]
                if visto.get("detalle"):
                    aviso(visto["detalle"])
                if estado != "completado":
                    motivos["cuenta"] = POR_QUE.get(estado, f"No se pudo ({estado}).")
            else:
                aviso("no hace falta entrar")
            antes_de_subir()
            motivos["drive"] = _subir(registro, cuenta, meses, carpeta, destino, proveedor)
        except Exception as error:  # noqa: BLE001 - una cuenta que falla no frena a las demás; el detalle puede traer datos
            motivos["cuenta"] = f"Falló ({type(error).__name__})."
            aviso(motivos["cuenta"], "fallo")
        filas = _situacion(registro, cuenta, meses, carpeta, hoy, motivos)
        if estado == "completado":  # se vio la lista: si hay facturas posteriores y ninguna de ese mes, ese mes no tuvo
            ultima = max((f["fecha"] or "" for f in registro.con_recibo(cuenta.texto.split(":")[0], cuenta.correo)), default="")
            for f in filas:
                if f["factura"] == FALTA and ultima[:7] > f["mes"] and "enlace_factura" not in f:
                    f.update(factura=NO_HAY, recibo=NO_HAY, motivo="Adobe no tiene factura de ese mes.")
        registro.anotar_situacion(filas)
        for f in filas:
            completo = (f["factura"], f["recibo"]) == (LISTO, LISTO)
            aviso(f"{f['mes']}: " + ("completo, factura y recibo en Drive" if completo else f"factura {f['factura']}, recibo {f['recibo']}")
                  + (f". {f['motivo']}" if f["motivo"] else ""), _tipo(f), f["mes"])
        entregas += filas
    completar_pagos(registro, carpeta, ocr)
    bien = [f for f in entregas if {f["factura"], f["recibo"]} <= {LISTO, NO_HAY, NO_TOCA}]
    alguno = any(LISTO in (f["factura"], f["recibo"]) for f in entregas)
    return {"estado": "completado" if len(bien) == len(entregas) else "incompleto" if alguno else "ninguna", "entregas": entregas}
