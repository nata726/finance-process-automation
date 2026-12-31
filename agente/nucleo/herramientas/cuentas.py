"""Las cuentas de los proveedores: actualizarlas, bajar sus facturas, entregarlas en Drive y ver qué pasó con cada una."""

import json

import httpx
from langchain_core.tools import tool

from . import conexion

VISIBLES_FACTURA = ("proveedor", "fecha", "numero", "desde", "hasta", "archivo", "enlace", "lectura", "validacion",
                    "motivo")
SIGUIENTE_FACTURAS = {
    "interrumpido": "Se cortó antes de terminar. El supervisor lo retoma una vez; si está apagado, la persona puede pedirlo otra vez: lo ya bajado no se repite.",
    "completado": "Cuenta cuántas facturas nuevas hubo y si quedaron en Drive. Para el detalle, `ver_facturas`.",
    "incompleto": "Unas cuentas terminaron y otras no. Di cuántas facturas nuevas hubo, si quedaron en Drive y, por cada "
                  "cuenta que no terminó, su motivo tal cual. No vuelvas a pedirlas: primero la persona revisa.",
    "esperando_codigo": "El sitio pidió un código de verificación. Llega al correo de la cuenta y se entrega al "
                        "servicio sin pasar por ti; la persona también puede escribirlo en la ventana de Chrome del "
                        "agente. Nunca pidas el código en el chat. Vuelve a mirar el trabajo con `ver_trabajo`.",
    "en_proceso": "Sigue en curso. Vuelve a mirarlo con `ver_trabajo`.",
    "espera_turno": "Ya había una descarga en curso: mira ese trabajo con `ver_trabajo`.",
    "bloqueado": "El sitio frenó al agente. No insistas ni lo pidas otra vez: avisa a la persona.",
    "detenido": "No terminó. Di el motivo tal cual. Si es la clave, no se reintenta: la persona revisa el Llavero.",
}


@tool
def obtener_facturas(proveedor: str = "adobe", cuenta: str = "", otra_vez: bool = False) -> str:
    """Baja las facturas que faltan de la cuenta de un proveedor: el servicio entra con el acceso guardado, descarga
    el PDF de cada pago, lo anota en el registro sin repetir y lo sube a Drive. Espera el resultado y lo devuelve,
    sin importes. Proveedores: `adobe` y `amazon` (sus pedidos recientes, para el inventario). `cuenta` vacía es la cuenta de siempre; otra cuenta del mismo proveedor va
    por su nombre corto (por ejemplo `teamadmin`), si su acceso está guardado. Con `cuenta="todas"` corre a la vez las
    cuentas de la lista del servicio y dice qué pasó con cada una: úsala cuando pidan todas, en un solo pedido.
    A una cuenta que ya está al día no entra: responde de memoria qué hay y cuándo se pidió. `otra_vez=True` entra igual, solo si
    la persona lo pide después de saberlo. Nunca reemplaza ni borra lo que ya está en Drive."""
    destino = f"{proveedor}:{cuenta}" if cuenta else proveedor
    inicio = conexion.pedir_en_turno({"ruta": "facturas", "proveedor": destino, "pidio": "chat", **({"otra_vez": "1"} if otra_vez else {})})
    if not inicio.get("trabajo"):
        return json.dumps(inicio, ensure_ascii=False)
    sobre = inicio if inicio.get("estado") == "espera_turno" else conexion.esperar(inicio["trabajo"])
    salida = {k: sobre.get(k) for k in ("trabajo", "proveedor", "estado", "mensaje", "resumen") if sobre.get(k)}
    salida["siguiente"] = SIGUIENTE_FACTURAS.get(sobre.get("estado"), "")
    return json.dumps(salida, ensure_ascii=False)


@tool
def entregar_a_drive() -> str:
    """Busca la factura y el recibo de Adobe que falten en la carpeta compartida de Drive y los deja en su mes y su cuenta.
    Solo lo que el registro marca como pendiente: no repite lo que ya está ni pide meses nuevos. Dice qué está y qué no.
    Úsala cuando pidan completar la entrega. Para solo mirar, `ver_cuentas`."""
    inicio = conexion.pedir_en_turno({"ruta": "facturas", "proveedor": "adobe:entrega", "pidio": "chat"})
    if not inicio.get("trabajo"):
        return json.dumps(inicio, ensure_ascii=False)
    sobre = inicio if inicio.get("estado") == "espera_turno" else conexion.esperar(inicio["trabajo"])
    salida = {k: sobre.get(k) for k in ("trabajo", "estado", "mensaje", "resumen") if sobre.get(k)}
    salida["siguiente"] = "Di qué quedó en Drive y qué falta, con su motivo tal cual. No lo repitas por tu cuenta."
    return json.dumps(salida, ensure_ascii=False)


SIGUIENTE_CUENTAS = {
    "completado": "Di cuántas facturas nuevas hubo por cuenta y dónde quedó el Excel.",
    "incompleto": "Di qué cuentas quedaron al día y, por cada una que no, su motivo tal cual. No vuelvas a pedirlas.",
    "detenido": "Di el motivo tal cual. No lo repitas por tu cuenta.",
    "esperando_persona": "El sitio necesita a la persona: que haga en la ventana de Chrome lo que dice el mensaje. Nunca pidas el código en "
                         "el chat. Si `espera` empieza por «m-», cuando avise que ya está usa `avisar_sesion_lista` con ese trabajo; después "
                         "mira el recorrido con `ver_trabajo`.",
    "en_proceso": "Sigue en curso. Vuelve a mirarlo con `ver_trabajo`.",
    "espera_turno": "Ya se estaban actualizando: mira ese trabajo con `ver_trabajo`.",
}


@tool
def actualizar_cuentas() -> str:
    """Actualiza todas las cuentas en un solo pedido: baja las facturas nuevas de Adobe y Amazon, lee la actividad de LifeMiles,
    sube a Drive lo que falte y actualiza el Excel de facturas. No repite lo que ya está. Si una cuenta falla, sigue con las demás.
    Úsala cuando pidan actualizar o sincronizar las cuentas; para una sola, `obtener_facturas` o `revisar_millas`."""
    inicio = conexion.pedir("POST", "/trabajos", data={"ruta": "cuentas"})
    if not inicio.get("trabajo"):
        return json.dumps(inicio, ensure_ascii=False)
    sobre = inicio if inicio.get("estado") == "espera_turno" else conexion.esperar(inicio["trabajo"])
    salida = {k: sobre[k] for k in ("trabajo", "estado", "mensaje", "pasos", "espera") if sobre.get(k)}
    return json.dumps({**salida, "siguiente": SIGUIENTE_CUENTAS.get(sobre.get("estado"), "")}, ensure_ascii=False)


@tool
def ver_cuentas() -> str:
    """Cómo está cada cuenta de proveedor: última vez que se entró, facturas registradas, nuevas, en Drive, por subir y por revisar;
    cómo va la entrega de cada mes en la carpeta compartida (factura, recibo y qué falta), y cómo terminó la última actualización.
    `al_dia` son las cuentas que ya se pidieron y están completas: a esas no hace falta entrar. Mírala antes de `obtener_facturas`.
    Solo lee. Sin importes."""
    return json.dumps(conexion.pedir("GET", "/cuentas"), ensure_ascii=False)


@tool
def ver_novedades(desde: str = "", cuenta: str = "") -> str:
    """La bitácora: todo lo que avisaron las corridas y n8n, de lo más viejo a lo más nuevo, lo que sigue pendiente y cómo
    va cada cuenta (`cuentas`: última vez, fallos seguidos, qué pasó y qué hacer). Úsala para «qué pasó», «por qué dejó de funcionar», «qué falló»,
    «qué se resolvió» o «qué falta». `desde`: un día (2026-12-30). `cuenta`: parte del nombre (ed, teamadmin). Solo lee."""
    filtros = {k: v for k, v in (("desde", desde), ("cuenta", cuenta)) if v}
    return json.dumps(conexion.pedir("GET", "/novedades", params=filtros or None), ensure_ascii=False)


@tool
def ver_actividad(desde: str = "", cuenta: str = "") -> str:
    """A qué cuentas se entró de verdad, con qué resultado, y desde dónde se sigue. Úsala para «¿a qué cuentas ingresaste hoy?»,
    «¿cuántos intentos hubo?», «¿qué quedó a medias?» o «¿desde dónde continúas?». Una corrida no es un acceso: usa `totales` tal cual,
    y si dice «sin dato», dilo así. `pendientes` trae el primer paso que falta y si obliga a entrar. `desde`: un día (2026-12-31).
    `cuenta`: parte del nombre. Solo lee. Sin importes."""
    filtros = {k: v for k, v in (("desde", desde), ("cuenta", cuenta)) if v}
    return json.dumps(conexion.pedir("GET", "/actividad", params=filtros or None), ensure_ascii=False)


def novedades_al_empezar():
    """Lo pendiente, las cuentas que fallan y las últimas diez novedades que dicen algo, para que el agente las tenga antes de responder. Si el servicio no responde, lo dice."""
    try:
        visto = conexion.pedir("GET", "/novedades", params={"limite": 100}, plazo=5)
        if "novedades" not in visto:
            raise ValueError
    except (httpx.HTTPError, RuntimeError, OSError, ValueError):
        return "No se pudo leer: el servicio de Finanzas no responde. Si preguntan qué pasó, dilo así."
    lineas = [f"- {p['cuenta']} {p['mes']}: factura {p['factura']}, recibo {p['recibo']}. {p['motivo'] or ''}".rstrip() for p in visto["pendiente"]]
    ultimas = [f"- {n['hora']} [{n['tipo']}] {n['cuenta'] or n['origen']}: {n['mensaje']}" for n in visto["novedades"]
               if n["tipo"] != "empezo" and not n["mensaje"].startswith("Pantalla: ")][-10:]  # el paso a paso se ve con `ver_novedades`
    caidas = [f"- {c['cuenta']}: {c['fallos_seguidos']} {'fallo seguido' if c['fallos_seguidos'] == 1 else 'fallos seguidos'}. Última vez "
              f"{c['ultima_vez']}: {c['que_paso']} Último ingreso bueno: {c['ultimo_bueno'] or 'ninguno'}."
              for c in visto.get("cuentas") or [] if c["fallos_seguidos"]]
    callado = visto.get("supervisor_hace_min")
    alerta = [f"El supervisor lleva {callado} minutos sin revisar: puede estar caído."] if callado is not None and callado > 45 else []
    return "\n".join([*([visto["practica"]] if visto.get("practica") else []), *alerta, "Pendiente:", *(lineas or ["- nada"]),
                      *(["Cuentas que no funcionaron la última vez:", *caidas] if caidas else []), "Últimas novedades:", *(ultimas or ["- ninguna"])])


@tool
def ver_facturas(proveedor: str = "") -> str:
    """Las facturas ya bajadas de las cuentas de proveedores: cuántas hay, cuántas faltan por subir a Drive y las
    12 más recientes con fecha, número, periodo y enlace. Sin importes. `proveedor` filtra (por ejemplo `adobe`)."""
    respuesta = conexion.pedir("GET", "/facturas", params={"proveedor": proveedor} if proveedor else None)
    filas = respuesta.get("facturas")
    if filas is None:
        return json.dumps(respuesta, ensure_ascii=False)
    return json.dumps({"total": len(filas), "sin_subir": sum(1 for f in filas if not f.get("enlace")),
                       "facturas": [{k: f.get(k) for k in VISIBLES_FACTURA} for f in filas[:12]]}, ensure_ascii=False)
