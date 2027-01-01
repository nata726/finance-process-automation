"""El servicio web que llama n8n. Todo pide la clave, salvo `/salud`.

    POST /trabajos                    ruta, cuenta y el archivo (formulario): CSV, o PDF con control de saldos
    GET  /trabajos?estado=…           los últimos 20, o los de un estado
    GET  /rutas                       qué hace hoy cada ruta y qué le falta
    GET  /trabajos/{id}               cómo va
    POST /trabajos/{id}/decision      {"accion": "aprobar" | "rechazar", "huella": "..."}
    POST /trabajos/{id}/sesion-lista  la persona ya inició sesión en la ventana (millas)
    GET  /trabajos/{id}/copia         el Excel de esa versión
    GET  /trabajos/{p-id}/texto       el texto de un PDF sin reglas, en trozos, para que el núcleo lo lea con el modelo
    POST /trabajos/{p-id}/movimientos lo que transcribió el modelo; pasa por el mismo control de saldos
    POST /trabajos/{f-id}/codigo      el código de verificación que pidió el sitio (facturas); no se guarda
    GET  /facturas?proveedor=…        las facturas ya bajadas, sin importes
    GET  /cruce?proveedor=…           de qué cuenta es cada cargo sin recibo, sin importes
    POST /cruce/confirmar             una persona da por buenas las parejas que vio; ahí se anotan y se aprende
    POST /cruce/rechazar              una persona descarta una pareja, con su motivo
    POST /cruce/exportar              el cruce en CSV y Excel, con importes, en una carpeta del equipo
    GET  /pedidos                     los pedidos de Amazon, su cargo y cuántas filas de inventario proponen, sin importes
    POST /pedidos/exportar            el Excel con las filas propuestas y el cruce, en una carpeta del equipo
    POST /trabajos (ruta=categorias)   prepara el lote semanal de categorías para QuickBooks; no escribe
    POST /trabajos/{c-id}/decision    una persona aprueba o rechaza el lote; solo entonces se escribe
    GET  /gastos/reporte?desde=&hasta= los gastos del módulo por tarjeta y mes: recibo, categoría y PO, sin importes
    POST /gastos/reporte/exportar     el detalle en CSV y Excel, con importes, en una carpeta del equipo
    GET  /gastos/pendientes           los recibos pendientes por titular, a la fecha de la exportación; sin nombres
    POST /gastos/pendientes/exportar  el Excel de trabajo: resumen por titular, recibos listos para subir y detalle
    POST /trabajos (ruta=reporte)     recorre los pasos de un reporte y lo deja por revisar
    POST /trabajos/{r-id}/decision    una persona da por bueno el reporte que vio, o lo rechaza con un motivo
    GET  /fuentes                     de qué fuentes hay datos reales, cuáles son de práctica y cuáles faltan
    GET  /quickbooks                  lo que lee la API en la compañía de prueba del proveedor; no es el reporte de los lunes
    GET  /estado                      si la copia cuadra con lo registrado
    POST /eventos                     n8n cuenta una entrada, una notificación, una ejecución o un error
    GET  /novedades?desde=…&cuenta=…  la bitácora: lo que avisaron las corridas y n8n, y lo pendiente
    GET  /eventos?tipo=…&desde=…      la actividad de n8n, para el agente persistente
    POST /comprobantes                un comprobante de pago o cobro que llegó por correo (lo compara con el ERP)
    GET  /comprobantes?estado=…       en_erp, falta_en_erp, por_revisar o sin_erp
"""

import hmac
import json
import os
import re
import urllib.request
from datetime import UTC, date, datetime
from pathlib import Path

from pdf_extracto import es_pdf
from starlette.applications import Starlette
from starlette.concurrency import run_in_threadpool
from starlette.datastructures import UploadFile
from starlette.responses import FileResponse, JSONResponse
from starlette.routing import Route

from .categorias import MENSAJES as MENSAJES_CATEGORIAS
from .categorias import Categorias, leer_categorizados_ficticios, quickbooks_ficticio
from .comprobantes import Comprobantes, leer_erp_ficticio
from .corridas import MENSAJES as MENSAJES_CORRIDAS
from .corridas import REPORTES, Corridas
from .cruce import Cruce, leer_cargos_ficticios
from .decisiones import Decisiones
from .eventos import Eventos, TipoDesconocido
from .explicar import explicar, valido
from .extractos_pdf import MENSAJES as MENSAJES_PDF
from .extractos_pdf import ExtractosPdf
from .facturas import MENSAJES as MENSAJES_FACTURAS
from .facturas import Facturas
from .flujo_excel import MENSAJES, Agente
from .gastos import Gastos
from .millas import COPIAR_AADVANTAGE, FALTA_AADVANTAGE, LectorPuntos, Millas, avisar_por_http, aviso_permitido
from .millas import MENSAJES as MENSAJES_MILLAS
from .origen import AVISO, PRACTICA, REAL, SIN_FUENTE, SinFuente, practica_del_entorno
from .pedidos import Pedidos
from .recorrido import Recorrido, pasos_de_cuentas
from .rutas import CAMPOS_AVISO, CUENTAS, POR_HABILITAR, cuenta_por_nombre

LIMITE = 5 * 1024 * 1024
CODIGO = re.compile(r"\d{4,8}")
CLAVE_PEDIDO = re.compile(r"[A-Za-z0-9][A-Za-z0-9:._-]{0,99}")
QUICKBOOKS_DE_PRUEBA = "Es la compañía de prueba del proveedor: no son datos de Inflight y no sirven para informar."
EXCEL = "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
ESTADOS = set(MENSAJES) | set(MENSAJES_MILLAS) | set(MENSAJES_PDF) | set(MENSAJES_FACTURAS) | set(MENSAJES_CATEGORIAS) | set(MENSAJES_CORRIDAS) | {"completado", "incompleto", "detenido", "bloqueado"}


def crear_app(base, clave, hoy=date.today, lector_millas=None, avisar=None, avisos_permitidos=None, leer_erp=None,
              correr_facturas=None, registro_facturas=None, pedir_codigo_a=None, leer_cargos=None,
              carpeta_cruce=None, gastos_csv=None, leer_categorizados=None, quickbooks=None,
              practica=None, leer_quickbooks=None):
    """`avisos_permitidos`: sitios a los que el agente puede avisar, como la instancia de n8n (AGENTE_AVISOS).

    `practica`: usa los datos inventados donde falte una fuente (AGENTE_PRACTICA=1). Apagada, se responde sin fuente."""
    if not clave or len(clave) < 16:
        raise ValueError("Falta la clave del agente, o tiene menos de 16 caracteres.")
    practica = practica_del_entorno() if practica is None else practica
    datos_prueba = Path(__file__).resolve().parents[1] / "datos"

    def origen_de(*conectadas):
        return PRACTICA if practica else REAL if all(c is not None for c in conectadas) else SIN_FUENTE

    def sin_fuente():
        raise SinFuente
    agente = Agente(base, hoy)
    extractos = ExtractosPdf(base, agente)
    if avisos_permitidos is None:
        avisos_permitidos = tuple(s.strip() for s in os.environ.get("AGENTE_AVISOS", "").split(",") if s.strip())
    eventos = Eventos(base)
    origen_erp = origen_de(leer_erp)
    if leer_erp is None and practica:
        ruta_erp = os.environ.get("ERP_COMPROBANTES") or datos_prueba / "erp-ficticio-comprobantes.json"
        leer_erp = lambda: leer_erp_ficticio(ruta_erp)  # noqa: E731 - el ERP real entra por MCP cuando exista (P-05)
    comprobantes = Comprobantes(base, leer_erp or sin_fuente, origen_erp)
    url_codigos = os.environ.get("N8N_CODIGOS_URL", "")
    if pedir_codigo_a is None and url_codigos and aviso_permitido(url_codigos, avisos_permitidos):
        def pedir_codigo_a(aviso):
            """Le pide a n8n que busque el código en el correo de la cuenta («Finanzas · Códigos de verificación»)."""
            pedido = urllib.request.Request(url_codigos, data=json.dumps(aviso).encode(), method="POST", headers={
                "Authorization": f"Bearer {clave}", "Content-Type": "application/json"})
            urllib.request.urlopen(pedido, timeout=20).read()  # noqa: S310 - dirección configurada y permitida
    def bajadas():
        if registro_facturas is not None:
            return registro_facturas
        from integraciones.cuentas.correr import registro  # el registro real vive fuera del repositorio

        return registro()

    def del_recorrido():
        """El registro y las carpetas del recorrido: los de trabajo, o los inventados de la práctica."""
        from integraciones.cuentas import correr

        return bajadas() if registro_facturas is not None else correr.registro_practica() if practica else correr.registro()

    def a_la_bitacora(origen):
        return lambda tipo, mensaje, cuenta: del_recorrido().anotar_novedad(tipo, mensaje, cuenta, origen=origen)

    millas = Millas(Path(base) / "millas", lector_millas or LectorPuntos(os.environ.get("AGENTE_MILLAS_MODO") or None),
                    avisar or avisar_por_http, a_la_bitacora("millas"))
    facturas = Facturas(Path(base) / "facturas", correr_facturas, pedir_codigo_a,
                        a_la_bitacora("servicio"))

    esperada = f"Bearer {clave}".encode()

    def con_clave(manejar):
        async def envuelto(request):
            if not hmac.compare_digest(request.headers.get("authorization", "").encode(), esperada):
                return JSONResponse({"error": "falta la clave del agente"}, status_code=401)
            return await manejar(request)
        return envuelto

    if carpeta_cruce is None:  # lo que se exporta en práctica no se mezcla con los archivos de trabajo
        carpeta_cruce = (Path(base) / "practica" if practica else
                         Path(os.environ.get("FACTURAS_BASE") or Path.home() / "Documents/Finanzas/Facturas")) / "cruce"
    # Los gastos reales llegan de la exportación del módulo (GASTOS_CSV).
    gastos = Gastos(gastos_csv or os.environ.get("GASTOS_CSV") or None, carpeta_cruce)
    de_la_exportacion = leer_cargos is None and gastos.configurado
    if de_la_exportacion:
        leer_cargos = gastos.cargos
    if leer_cargos is None and practica:
        ruta_cargos = os.environ.get("ERP_CARGOS") or datos_prueba / "erp-ficticio-cargos.json"
        leer_cargos = lambda: leer_cargos_ficticios(ruta_cargos)  # noqa: E731 - el módulo real, cuando haya lectura
    conectados = leer_cargos

    def origen_cargos():
        if de_la_exportacion and not practica:
            return gastos.fuente()["estado"]
        return origen_de(conectados)
    cruce = Cruce(bajadas, leer_cargos or sin_fuente, carpeta_cruce, Decisiones(Path(base) / "decisiones.sqlite"), origen=origen_cargos)
    origen_lote = origen_de(leer_categorizados, quickbooks)
    if leer_categorizados is None and practica:  # el módulo real entra por su MCP cuando Tecnología dé el acceso (P-05)
        ruta_categorias = os.environ.get("ERP_CATEGORIAS") or datos_prueba / "erp-ficticio-categorias.json"
        leer_categorizados = lambda: leer_categorizados_ficticios(ruta_categorias)  # noqa: E731
    if quickbooks is None and practica:  # el QuickBooks real entra por su API, primero en la empresa de prueba (P-49)
        quickbooks = quickbooks_ficticio(base, datos_prueba / "quickbooks-ficticio.json")
    categorias = Categorias(Path(base) / "categorias", leer_categorizados or sin_fuente, quickbooks,
                            Path(carpeta_cruce).parent / "categorias", hoy, origen=origen_lote)
    corridas = Corridas(Path(base) / "corridas", gastos, bajadas, practica, a_la_bitacora("reportes"))
    gastos.conectar(cruce, corridas.reabiertos)

    def destinos():
        from integraciones.cuentas.correr import destinos_del_recorrido

        return destinos_del_recorrido(practica)

    def subir():
        from integraciones.cuentas.correr import subir_todo

        return subir_todo(del_recorrido(), practica)

    def publicar():
        from integraciones.cuentas.correr import publicar_reporte

        return publicar_reporte(del_recorrido(), practica)
    recorrido = Recorrido(Path(base) / "recorrido", pasos_de_cuentas(facturas, millas, destinos, subir, publicar),
                          a_la_bitacora("recorrido"))

    def pedidos_en_practica():
        from integraciones.cuentas.correr import registro_practica_amazon

        return registro_practica_amazon()[0]
    if practica:
        from integraciones.cuentas.portal_amazon import cargos as cargos_inventados

        pedidos = Pedidos(bajadas if registro_facturas is not None else pedidos_en_practica, cargos_inventados, carpeta_cruce, PRACTICA)
    else:
        pedidos = Pedidos(bajadas, gastos.todos if gastos.configurado else None, carpeta_cruce)

    latido = Path(base) / "latido"

    def supervisor_hace():
        """Minutos desde el último ciclo del supervisor, o None si nunca ha corrido. Para que un monitoreo note si se cae."""
        try:
            return max(0, int((datetime.now(UTC) - datetime.fromisoformat(latido.read_text())).total_seconds() // 60))
        except (OSError, ValueError):
            return None

    async def salud(request):
        return JSONResponse({"ok": True, "supervisor_hace_min": supervisor_hace()})

    async def late(request):
        latido.write_text(datetime.now(UTC).isoformat())
        return JSONResponse({"ok": True})

    async def nuevo(request):
        formulario = await request.form(max_files=1, max_fields=10)
        ruta = str(formulario.get("ruta") or "movimientos")
        if ruta in POR_HABILITAR:
            return JSONResponse({"estado": "por_habilitar", "ruta": ruta, **POR_HABILITAR[ruta]})
        if ruta == "millas":
            programa = str(formulario.get("programa") or "lifemiles")
            if programa == "aadvantage":
                archivo = formulario.get("archivo")
                if archivo is None or not hasattr(archivo, "read"):
                    return JSONResponse({"ruta": "millas", "programa": programa, "estado": "falta_actividad",
                                         "mensaje": COPIAR_AADVANTAGE, "falta": FALTA_AADVANTAGE})
                texto = (await archivo.read()).decode("utf-8", "replace")
                return JSONResponse(await run_in_threadpool(millas.procesar_copiada, programa, texto))
            if programa != "lifemiles":
                return JSONResponse({"error": "programa desconocido: lifemiles o aadvantage"}, status_code=422)
            aviso = str(formulario.get("aviso_url") or "") or None
            if aviso and not aviso_permitido(aviso, avisos_permitidos):
                return JSONResponse({"error": "el aviso solo puede ir a un sitio permitido (AGENTE_AVISOS)"}, status_code=422)
            respuesta = await run_in_threadpool(millas.iniciar, programa, aviso)
            return JSONResponse(respuesta, status_code=409 if respuesta["estado"] == "espera_turno" else 200)
        if ruta == "cuentas":
            respuesta = await run_in_threadpool(recorrido.iniciar)
            return JSONResponse(respuesta, status_code=409 if respuesta["estado"] == "espera_turno" else 200)
        if ruta == "facturas":
            from integraciones.cuentas.correr import valido
            from integraciones.cuentas.navegacion import PROVEEDORES

            retomar = str(formulario.get("retomar") or "")
            cortado = await run_in_threadpool(facturas.ver, retomar) if retomar else None
            proveedor = cortado["proveedor"] if cortado else str(formulario.get("proveedor") or "")
            if retomar and not cortado:
                return JSONResponse({"error": "no existe ese trabajo"}, status_code=409)
            if not valido(proveedor):
                return JSONResponse({"error": f"proveedor desconocido; hay: {', '.join(PROVEEDORES)}, y otra cuenta "
                                              "del mismo va como <proveedor>:<nombre>"}, status_code=422)
            if practica and correr_facturas is None and proveedor not in ("practica", "practica:todas", "practica:amazon"):  # en práctica no se entra a una cuenta real
                return JSONResponse({"error": "en práctica solo se usa el portal inventado: proveedor «practica», con cuenta "
                                              "vacía, «todas» o «amazon»"}, status_code=409)
            pedido = str(formulario.get("clave") or "") or None
            if pedido and not CLAVE_PEDIDO.fullmatch(pedido):
                return JSONResponse({"error": "la clave del pedido lleva letras, números y «:._-»"}, status_code=422)
            quien = "horario" if pedido else "chat" if formulario.get("pidio") == "chat" else "servicio"
            respuesta = await run_in_threadpool(*((facturas.retomar, retomar) if retomar else (facturas.iniciar, proveedor, pedido, quien, formulario.get("otra_vez") == "1")))
            return JSONResponse(respuesta, status_code=409 if respuesta.get("estado", "espera_turno") == "espera_turno" else 200)
        if ruta == "reporte":
            reporte, pedido = str(formulario.get("reporte") or ""), str(formulario.get("clave") or "") or None
            if reporte not in REPORTES:
                return JSONResponse({"error": f"ese reporte todavía no se prepara; hoy: {', '.join(REPORTES)}"}, status_code=422)
            if pedido and not CLAVE_PEDIDO.fullmatch(pedido):
                return JSONResponse({"error": "la clave del pedido lleva letras, números y «:._-»"}, status_code=422)
            return JSONResponse(await run_in_threadpool(corridas.preparar, reporte, pedido))
        if ruta == "categorias":
            desde, hasta = formulario.get("desde"), formulario.get("hasta")
            fechas = _rango({"desde": desde, "hasta": hasta}) if (desde or hasta) else (None, None)
            if fechas is None:
                return JSONResponse({"error": "desde y hasta van como AAAA-MM-DD, en orden"}, status_code=422)
            return JSONResponse(await run_in_threadpool(categorias.preparar, *fechas))
        if ruta == "cancelaciones":
            aviso = {campo: str(formulario.get(campo) or "").strip() for campo in CAMPOS_AVISO}
            if not aviso["mensaje_id"] or any(len(v) > CAMPOS_AVISO[k] for k, v in aviso.items()):
                return JSONResponse({"error": "el aviso necesita mensaje_id, y cada campo tiene un largo máximo"},
                                    status_code=422)
            if aviso["fecha"]:
                try:
                    date.fromisoformat(aviso["fecha"])
                except ValueError:
                    return JSONResponse({"error": "la fecha va como AAAA-MM-DD"}, status_code=422)
            return JSONResponse(await run_in_threadpool(agente.registrar_aviso, aviso))
        if ruta != "movimientos":
            return JSONResponse({"error": f"ruta desconocida: {ruta}"}, status_code=422)
        archivo = formulario.get("archivo")
        if not isinstance(archivo, UploadFile):
            return JSONResponse({"error": "falta el archivo"}, status_code=422)
        contenido = await archivo.read(LIMITE + 1)
        if len(contenido) > LIMITE:
            return JSONResponse({"error": "el archivo pasa de 5 MB"}, status_code=413)
        cuenta = str(formulario.get("cuenta") or "") or cuenta_por_nombre(archivo.filename)
        if es_pdf(contenido) or (archivo.filename or "").lower().endswith(".pdf"):
            if cuenta and cuenta not in CUENTAS:
                return JSONResponse({"error": "la cuenta es tarjeta o corriente"}, status_code=422)
            respuesta = await run_in_threadpool(extractos.recibir, contenido, archivo.filename, cuenta or None)
            return JSONResponse(respuesta, status_code=409 if respuesta["estado"] == "espera_turno" else 200)
        if cuenta not in CUENTAS:
            return JSONResponse({"error": "no se sabe de qué cuenta es: manda el campo cuenta, "
                                          "tarjeta o corriente"}, status_code=422)
        respuesta = await run_in_threadpool(agente.recibir, contenido, archivo.filename, cuenta)
        return JSONResponse(respuesta, status_code=409 if respuesta["estado"] == "espera_turno" else 200)

    async def lista(request):
        estado = request.query_params.get("estado") or None
        if estado and estado not in ESTADOS:
            return JSONResponse({"error": "estado desconocido", "estados": sorted(ESTADOS)}, status_code=422)
        respuesta = await run_in_threadpool(agente.listar, estado)
        respuesta["millas"] = await run_in_threadpool(millas.listar, estado)
        respuesta["extractos_pdf"] = await run_in_threadpool(extractos.listar, estado)
        respuesta["facturas"] = await run_in_threadpool(facturas.listar, estado)
        respuesta["cuentas"] = await run_in_threadpool(recorrido.listar, estado)
        respuesta["categorias"] = await run_in_threadpool(categorias.listar, estado)
        respuesta["reportes"] = await run_in_threadpool(corridas.listar, estado)
        return JSONResponse(respuesta)

    async def rutas(request):
        return JSONResponse(await run_in_threadpool(agente.rutas))

    async def ver(request):
        trabajo = request.path_params["trabajo"]
        ver_uno = {"m-": millas.ver, "p-": extractos.ver, "f-": facturas.ver, "c-": categorias.ver,
                   "r-": corridas.ver, "u-": recorrido.ver}.get(trabajo[:2], agente.ver)
        respuesta = await run_in_threadpool(ver_uno, trabajo)
        return JSONResponse(respuesta or {"error": "no existe ese trabajo"}, status_code=200 if respuesta else 404)

    async def decision(request):
        try:
            cuerpo = await request.json()
        except ValueError:
            cuerpo = None
        if not isinstance(cuerpo, dict):
            return JSONResponse({"error": "se espera un JSON con accion y huella"}, status_code=422)
        trabajo = request.path_params["trabajo"]
        if trabajo.startswith("c-"):  # el lote de categorías: aprobar es lo único que escribe en QuickBooks
            codigo, respuesta = await run_in_threadpool(categorias.decidir, trabajo, cuerpo.get("accion"),
                                                        cuerpo.get("huella"), cuerpo.get("quien") or "")
            return JSONResponse(respuesta, status_code=codigo)
        if trabajo.startswith("r-"):
            codigo, respuesta = await run_in_threadpool(corridas.decidir, trabajo, cuerpo.get("accion"), cuerpo.get("huella"),
                                                        cuerpo.get("motivo") or "", cuerpo.get("quien") or "")
            return JSONResponse(respuesta, status_code=codigo)
        codigo, respuesta = await run_in_threadpool(agente.decidir, trabajo,
                                                    cuerpo.get("accion"), cuerpo.get("huella"))
        return JSONResponse(respuesta, status_code=codigo)

    async def sesion_lista(request):
        try:
            cuerpo = await request.json()
        except ValueError:
            cuerpo = {}
        aviso = (cuerpo or {}).get("aviso_url") if isinstance(cuerpo, dict) else None
        if aviso and not aviso_permitido(aviso, avisos_permitidos):
            return JSONResponse({"error": "el aviso solo puede ir a un sitio permitido (AGENTE_AVISOS)"}, status_code=422)
        codigo, respuesta = await run_in_threadpool(millas.sesion_lista, request.path_params["trabajo"], aviso)
        return JSONResponse(respuesta, status_code=codigo)

    async def codigo(request):
        """El código de verificación de un trabajo de facturas. Se usa una vez y no se guarda ni se registra."""
        try:
            cuerpo = await request.json()
        except ValueError:
            cuerpo = None
        valor = str(cuerpo.get("codigo") or "").strip() if isinstance(cuerpo, dict) else ""
        if not CODIGO.fullmatch(valor):
            return JSONResponse({"error": "se espera un JSON con codigo, de 4 a 8 dígitos"}, status_code=422)
        estado_http, respuesta = await run_in_threadpool(facturas.entregar_codigo, request.path_params["trabajo"],
                                                         valor)
        return JSONResponse(respuesta, status_code=estado_http)

    async def ver_facturas(request):
        proveedor = request.query_params.get("proveedor") or None
        filas = await run_in_threadpool(lambda: bajadas().listar(proveedor))
        return JSONResponse({"total": len(filas), "facturas": filas})

    async def ver_cuentas(request):
        """Por cuenta: cuántas facturas hay, cuántas en Drive y cuántas por revisar, y a cuáles no hace falta entrar. Sin importes."""
        def juntar():
            from sincronizar_facturas import por_cuenta

            from integraciones.cuentas.correr import base as carpeta_facturas
            from integraciones.cuentas.correr import cuentas_de
            from integraciones.cuentas.memoria import al_dia

            listas = [] if practica else [al_dia(del_recorrido(), c, carpeta_facturas() / "adobe") for c in cuentas_de("adobe")]

            ultimo = recorrido.listar(limite=1)
            return {**({"practica": AVISO} if practica else {}), "cuentas": por_cuenta(del_recorrido()), "al_dia": [c for c in listas if c], "entregas": [
                {c: e[c] for c in ("cuenta", "mes", "factura", "recibo", "motivo", "actualizada")} for e in del_recorrido().entregas()], "ultimo": ultimo[0] if ultimo else None}
        return JSONResponse(await run_in_threadpool(juntar))

    async def ver_novedades(request):
        """La bitácora: lo que avisaron las corridas y n8n, en orden de hora, y lo que sigue pendiente. Sin importes ni correos."""
        from integraciones.cuentas.novedades import de_n8n, pendientes
        consulta = request.query_params
        limite = min(200, int(consulta["limite"])) if consulta.get("limite", "").isdigit() else 50

        def juntas():
            anotado = del_recorrido()
            return {**({"practica": AVISO} if practica else {}), "supervisor_hace_min": supervisor_hace(), "pendiente": pendientes(anotado.entregas()),
                    "cuentas": anotado.resumen_por_cuenta(), "novedades": anotado.novedades(
                consulta.get("desde") or None, consulta.get("cuenta") or None, limite, [de_n8n(e) for e in eventos.listar(limite=500)["eventos"]][::-1])}
        return JSONResponse(await run_in_threadpool(juntas))

    async def ver_actividad(request):
        """A qué cuentas se entró, qué pasó y desde dónde se sigue. Solo lee. Sin importes ni correos."""
        from integraciones.cuentas.actividad import ver

        consulta = request.query_params
        dice = await run_in_threadpool(lambda: ver(del_recorrido(), consulta.get("desde") or None, consulta.get("cuenta") or None))
        return JSONResponse({**({"practica": AVISO} if practica else {}), **dice})

    async def ver_cruce(request):
        proveedor = request.query_params.get("proveedor") or ""
        if not cruce.conoce(proveedor):
            return JSONResponse({"error": "proveedor desconocido para el cruce"}, status_code=422)
        return JSONResponse(await run_in_threadpool(cruce.ver, proveedor))

    async def ver_pedidos(request):
        return JSONResponse(await run_in_threadpool(pedidos.ver))

    async def exportar_pedidos(request):
        return JSONResponse(await run_in_threadpool(pedidos.exportar))

    async def _cuerpo(request):
        try:
            cuerpo = await request.json()
        except ValueError:
            cuerpo = None
        return cuerpo if isinstance(cuerpo, dict) else {}

    async def _proveedor_del_cuerpo(request):
        proveedor = str((await _cuerpo(request)).get("proveedor") or "")
        return proveedor if cruce.conoce(proveedor) else None

    async def decidir_cruce(request):
        """Confirmar las parejas que la persona vio, o rechazar una."""
        cuerpo, proveedor = await _cuerpo(request), await _proveedor_del_cuerpo(request)
        if proveedor is None:
            return JSONResponse({"error": "proveedor desconocido para el cruce"}, status_code=422)
        if cruce.origen() != REAL:  # confirmar escribe en el registro real de facturas
            return JSONResponse({"error": "solo se decide un cruce hecho con cargos reales", "origen": cruce.origen()},
                                status_code=409)
        una, quien = cuerpo.get("huella") or "", cuerpo.get("quien") or ""
        if request.url.path.endswith("/rechazar"):
            codigo, dice = await run_in_threadpool(cruce.rechazar, proveedor, una, str(cuerpo.get("cargo") or ""), cuerpo.get("motivo"), quien)
        else:
            codigo, dice = await run_in_threadpool(cruce.confirmar, proveedor, una, quien)
        return JSONResponse(dice, status_code=codigo)

    async def millas_a_drive(request):
        from integraciones.cuentas import millas_drive

        if practica:
            return JSONResponse({"error": "en práctica no se sube nada a la carpeta compartida"}, status_code=409)
        try:
            nombres = (await request.json()).get("archivos")
        except (ValueError, AttributeError):
            nombres = None
        if not isinstance(nombres, list) or not all(isinstance(n, str) for n in nombres):
            return JSONResponse({"error": "faltan los nombres de los archivos"}, status_code=422)
        return JSONResponse(await run_in_threadpool(millas_drive.entregar_guardados, nombres))

    async def exportar_cruce(request):
        proveedor = await _proveedor_del_cuerpo(request)
        if proveedor is None:
            return JSONResponse({"error": "proveedor desconocido para el cruce"}, status_code=422)
        if cruce.origen() == SIN_FUENTE:
            return JSONResponse({"error": "no hay cargos con qué cruzar", "origen": SIN_FUENTE}, status_code=409)
        return JSONResponse(await run_in_threadpool(cruce.exportar, proveedor))

    def _rango(datos):
        try:
            desde, hasta = date.fromisoformat(str(datos.get("desde"))), date.fromisoformat(str(datos.get("hasta")))
        except ValueError:
            return None
        return (desde, hasta) if desde <= hasta else None

    def _marcado(respuesta):
        return {**respuesta, "origen": PRACTICA, "practica": AVISO} if practica else respuesta

    async def reporte_gastos(request):
        rango = _rango(request.query_params)
        if rango is None:
            return JSONResponse({"error": "desde y hasta van como AAAA-MM-DD, en orden"}, status_code=422)
        return JSONResponse(_marcado(await run_in_threadpool(gastos.reporte, *rango)))

    async def exportar_gastos(request):
        try:
            cuerpo = await request.json()
        except ValueError:
            cuerpo = None
        rango = _rango(cuerpo) if isinstance(cuerpo, dict) else None
        if rango is None:
            return JSONResponse({"error": "desde y hasta van como AAAA-MM-DD, en orden"}, status_code=422)
        return JSONResponse(await run_in_threadpool(gastos.exportar, *rango))

    async def pendientes_gastos(request):
        return JSONResponse(_marcado(await run_in_threadpool(gastos.pendientes)))

    async def exportar_pendientes(request):
        return JSONResponse(await run_in_threadpool(gastos.exportar_pendientes))

    async def copia(request):
        trabajo = request.path_params["trabajo"]
        ruta = await run_in_threadpool(agente.copia_de, trabajo)
        if ruta is None:
            return JSONResponse({"error": "la copia ya no es la de este trabajo"}, status_code=409)
        return FileResponse(ruta, media_type=EXCEL, filename=f"copia-{trabajo}.xlsx")

    async def texto_pdf(request):
        """El texto de un PDF sin reglas fijas, en trozos. Lo pide el núcleo para que el modelo lo transcriba."""
        codigo, respuesta = await run_in_threadpool(extractos.partes, request.path_params["trabajo"])
        return JSONResponse(respuesta, status_code=codigo)

    async def transcrito(request):
        try:
            datos = await request.json()
        except ValueError:
            datos = None
        if not isinstance(datos, dict):
            return JSONResponse({"error": "se espera un JSON con las partes transcritas"}, status_code=422)
        codigo, respuesta = await run_in_threadpool(extractos.transcrito, request.path_params["trabajo"], datos)
        return JSONResponse(respuesta, status_code=codigo)

    async def explicar_trabajo(request):
        """n8n pide al agente persistente que explique un trabajo terminado. No lanza trabajo nuevo."""
        try:
            datos = await request.json()
        except ValueError:
            datos = {}
        trabajo, ruta = str(datos.get("trabajo") or ""), str(datos.get("ruta") or "millas")
        if not valido(trabajo, ruta):
            return JSONResponse({"error": "trabajo o ruta no válidos"}, status_code=422)
        return JSONResponse(await run_in_threadpool(explicar, trabajo, ruta, hoy().isoformat()))

    async def nuevo_evento(request):
        try:
            datos = await request.json()
        except ValueError:
            datos = None
        if not isinstance(datos, dict):
            return JSONResponse({"error": "se espera un JSON con el error de la ejecución"}, status_code=422)
        try:
            return JSONResponse(await run_in_threadpool(eventos.registrar, datos))
        except TipoDesconocido as error:
            return JSONResponse({"error": str(error)}, status_code=422)

    async def ver_eventos(request):
        consulta = request.query_params
        return JSONResponse(await run_in_threadpool(eventos.listar, consulta.get("desde") or None,
                                                    consulta.get("tipo") or None))

    async def nuevo_comprobante(request):
        try:
            datos = await request.json()
        except ValueError:
            datos = None
        if not isinstance(datos, dict) or not (datos.get("texto") and datos.get("mensaje_id")):
            return JSONResponse({"error": "se espera un JSON con mensaje_id, remitente, fecha y texto"}, status_code=422)
        ahora = datetime.now(UTC).isoformat(timespec="seconds")
        return JSONResponse(await run_in_threadpool(comprobantes.registrar, datos, ahora))

    async def ver_comprobantes(request):
        return JSONResponse(await run_in_threadpool(comprobantes.listar, request.query_params.get("estado") or None))

    def _fuentes():
        del_modulo = gastos.fuente()
        if practica and del_modulo["estado"] == REAL:
            del_modulo = {**del_modulo, "estado": PRACTICA, "mensaje": AVISO}
        return {"practica": practica, "fuentes": {
            "gastos": del_modulo,
            "millas": {"estado": PRACTICA if practica else SIN_FUENTE,
                       "mensaje": AVISO if practica else "Falta una vía aprobada para leer la cuenta de la empresa."},
            "comprobantes": {"estado": comprobantes.origen},
            "categorias": {"estado": categorias.origen}}, "corridas": corridas.ultimas()}

    async def ver_fuentes(request):
        return JSONResponse(await run_in_threadpool(_fuentes))

    def _quickbooks():
        """Solo la compañía de prueba. Las reales esperan su autorización y se rotularían aparte."""
        if leer_quickbooks:
            companias = leer_quickbooks()
        else:
            from integraciones.conectores.quickbooks_api import leer_todas

            companias = leer_todas("desarrollo")
        rotulo = {"origen": PRACTICA, "aviso": QUICKBOOKS_DE_PRUEBA}
        if not companias:
            return {**rotulo, "estado": "sin_conexion", "mensaje": "Nadie ha conectado una compañía de QuickBooks en este equipo."}
        return {**rotulo, "estado": "leido", "companias": companias, "pendientes_del_banco": None,
                "mensaje": "La API no entrega los pendientes de la bandeja del banco. Lo asentado sin categoría es otra cosa."}

    async def ver_quickbooks(request):
        return JSONResponse(await run_in_threadpool(_quickbooks))

    async def estado(request):
        return JSONResponse(await run_in_threadpool(agente.estado))

    app = Starlette(routes=[
        Route("/salud", salud),
        Route("/latido", con_clave(late), methods=["POST"]),
        Route("/trabajos", con_clave(nuevo), methods=["POST"]),
        Route("/trabajos", con_clave(lista), methods=["GET"]),
        Route("/rutas", con_clave(rutas)),
        Route("/trabajos/{trabajo}", con_clave(ver)),
        Route("/trabajos/{trabajo}/decision", con_clave(decision), methods=["POST"]),
        Route("/trabajos/{trabajo}/sesion-lista", con_clave(sesion_lista), methods=["POST"]),
        Route("/trabajos/{trabajo}/codigo", con_clave(codigo), methods=["POST"]),
        Route("/trabajos/{trabajo}/copia", con_clave(copia)),
        Route("/facturas", con_clave(ver_facturas)),
        Route("/gastos/reporte", con_clave(reporte_gastos)),
        Route("/gastos/reporte/exportar", con_clave(exportar_gastos), methods=["POST"]),
        Route("/gastos/pendientes", con_clave(pendientes_gastos)),
        Route("/gastos/pendientes/exportar", con_clave(exportar_pendientes), methods=["POST"]),
        Route("/pedidos", con_clave(ver_pedidos)),
        Route("/pedidos/exportar", con_clave(exportar_pedidos), methods=["POST"]),
        Route("/millas/drive", con_clave(millas_a_drive), methods=["POST"]),
        Route("/cuentas", con_clave(ver_cuentas)),
        Route("/novedades", con_clave(ver_novedades)),
        Route("/actividad", con_clave(ver_actividad)),
        Route("/cruce", con_clave(ver_cruce)),
        Route("/cruce/confirmar", con_clave(decidir_cruce), methods=["POST"]),
        Route("/cruce/rechazar", con_clave(decidir_cruce), methods=["POST"]),
        Route("/cruce/exportar", con_clave(exportar_cruce), methods=["POST"]),
        Route("/trabajos/{trabajo}/texto", con_clave(texto_pdf)),
        Route("/trabajos/{trabajo}/movimientos", con_clave(transcrito), methods=["POST"]),
        Route("/estado", con_clave(estado)),
        Route("/fuentes", con_clave(ver_fuentes)),
        Route("/quickbooks", con_clave(ver_quickbooks)),
        Route("/comprobantes", con_clave(nuevo_comprobante), methods=["POST"]),
        Route("/comprobantes", con_clave(ver_comprobantes), methods=["GET"]),
        Route("/eventos", con_clave(nuevo_evento), methods=["POST"]),
        Route("/eventos", con_clave(ver_eventos), methods=["GET"]),
        Route("/agente/explicar", con_clave(explicar_trabajo), methods=["POST"]),
    ])
    app.state.agente = agente
    return app
