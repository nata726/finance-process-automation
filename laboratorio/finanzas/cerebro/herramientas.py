"""Las herramientas del agente: llaman al servicio de Finanzas que corre en el equipo y leen la memoria de millas.

El servicio hace el trabajo de forma determinista (navegador, reglas, Excel). Aquí solo se pide y se lee.
"""

import json
import os
import sqlite3
import time
from pathlib import Path

import httpx
from langchain_core.tools import tool

import exportar

AQUI = Path(__file__).resolve().parent
SERVICIO = os.environ.get("SERVICIO_URL", "http://127.0.0.1:8780")
MEMORIA_MILLAS = Path(os.environ.get("MEMORIA_MILLAS", Path.home() / "hermes-lifemiles/datos/memoria-millas.sqlite"))
TRABAJOS_MILLAS = Path(os.environ.get("TRABAJOS_MILLAS", AQUI.parent / "salidas/agente/millas/millas.sqlite"))
ESPERA_MILLAS = int(os.environ.get("ESPERA_MILLAS", "420"))  # segundos que se espera a que termine una revisión
ACTIVOS = ("en_proceso",)


def _clave():
    if os.environ.get("AGENTE_CLAVE"):
        return os.environ["AGENTE_CLAVE"]
    for linea in (AQUI.parent / "servicio/.env").read_text(encoding="utf-8").splitlines():
        if linea.startswith("AGENTE_CLAVE="):
            return linea.split("=", 1)[1].strip().strip('"')
    raise RuntimeError("Falta la clave del servicio (servicio/.env).")


def _pedir(metodo, ruta, **opciones):
    with httpx.Client(base_url=SERVICIO, timeout=30, headers={"Authorization": f"Bearer {_clave()}"}) as cliente:
        respuesta = cliente.request(metodo, ruta, **opciones)
    try:
        return respuesta.json()
    except ValueError:
        return {"error": f"El servicio respondió {respuesta.status_code} sin datos."}


def _esperar(trabajo, dormir=time.sleep, reloj=time.monotonic):
    fin = reloj() + ESPERA_MILLAS
    while True:
        sobre = _pedir("GET", f"/trabajos/{trabajo}")
        if sobre.get("estado") not in ACTIVOS or reloj() > fin:
            return sobre
        dormir(3)


def _resumen_millas(sobre):
    estado = sobre.get("estado")
    salida = {k: sobre.get(k) for k in ("trabajo", "estado", "mensaje", "resumen", "resultados") if sobre.get(k) is not None}
    if estado == "esperando_inicio_sesion":
        salida["siguiente"] = ("Pide a la persona que escriba el código en la ventana de Chrome del equipo y que avise. "
                               "Después llama `avisar_sesion_lista` con este trabajo.")
    elif estado == "en_proceso":
        salida["siguiente"] = "Sigue en curso. Vuelve a mirarlo con `ver_trabajo`."
    return salida


@tool
def estado_finanzas() -> str:
    """Estado general del servicio de Finanzas: rutas, trabajos pendientes y lo que falta habilitar."""
    return json.dumps(_pedir("GET", "/estado"), ensure_ascii=False)


@tool
def listar_trabajos(estado: str = "") -> str:
    """Lista los últimos trabajos del servicio. `estado` filtra (por ejemplo «esperando_aprobacion»); vacío, todos."""
    return json.dumps(_pedir("GET", "/trabajos", params={"estado": estado} if estado else None), ensure_ascii=False)


@tool
def ver_trabajo(trabajo: str) -> str:
    """Muestra un trabajo del servicio por su identificador (los de millas empiezan con «m-»)."""
    return json.dumps(_pedir("GET", f"/trabajos/{trabajo}"), ensure_ascii=False)


@tool
def revisar_millas(programa: str = "lifemiles") -> str:
    """Lanza la revisión de millas: el servicio entra a la cuenta con el acceso guardado, abre toda la actividad,
    la guarda en su memoria y compara los vuelos. Espera el resultado y lo devuelve. Solo `lifemiles`."""
    if programa != "lifemiles":
        return json.dumps({"estado": "no_permitido", "mensaje": "Solo LifeMiles. AAdvantage exige un permiso escrito."},
                          ensure_ascii=False)
    inicio = _pedir("POST", "/trabajos", data={"ruta": "millas", "programa": programa})
    if not inicio.get("trabajo"):
        return json.dumps(inicio, ensure_ascii=False)
    return json.dumps(_resumen_millas(_esperar(inicio["trabajo"])), ensure_ascii=False)


@tool
def avisar_sesion_lista(trabajo: str) -> str:
    """Avisa al servicio que la persona ya escribió el código en la ventana, y espera el resultado de la revisión."""
    respuesta = _pedir("POST", f"/trabajos/{trabajo}/sesion-lista", json={})
    if respuesta.get("error"):
        return json.dumps(respuesta, ensure_ascii=False)
    return json.dumps(_resumen_millas(_esperar(trabajo)), ensure_ascii=False)


@tool
def movimientos_millas(desde: str = "", hasta: str = "") -> str:
    """Movimientos de millas que el agente ya leyó y guardó, sin duplicados. Fechas AAAA-MM-DD opcionales.
    Incluye los meses que se leyeron completos."""
    if not MEMORIA_MILLAS.exists():
        return json.dumps({"movimientos": [], "mensaje": "Todavía no hay movimientos guardados: falta una revisión."},
                          ensure_ascii=False)
    with sqlite3.connect(f"file:{MEMORIA_MILLAS}?mode=ro", uri=True) as c:
        filas = c.execute("SELECT fecha, concepto, ruta, tiquete, millas FROM movimientos WHERE programa = 'lifemiles' "
                          "AND fecha >= ? AND fecha <= ? ORDER BY fecha", (desde or "0000", hasta or "9999")).fetchall()
        meses = [m for (m,) in c.execute("SELECT mes FROM meses WHERE programa = 'lifemiles' ORDER BY mes")]
    return json.dumps({"movimientos": [dict(zip(("fecha", "concepto", "ruta", "tiquete", "millas"), f)) for f in filas],
                       "meses_completos": meses}, ensure_ascii=False)


ACTIVIDAD_AADVANTAGE = Path(os.environ.get("ACTIVIDAD_AADVANTAGE", Path.home() / "Documents/Finanzas/Millas/AAdvantage"))


@tool
def revisar_aadvantage(archivo: str = "") -> str:
    """Revisa AAdvantage con la actividad que la persona copió de su cuenta y guardó en la carpeta
    Documentos/Finanzas/Millas/AAdvantage (el más reciente si no se indica `archivo`). No abre el sitio de American:
    si no hay archivo, pide a la persona que entre ella, copie su actividad y use el script paso a paso."""
    ruta = Path(archivo) if archivo else max(ACTIVIDAD_AADVANTAGE.glob("actividad-*.txt"), key=lambda p: p.stat().st_mtime,
                                             default=None)
    if ruta is None or not ruta.exists():
        return json.dumps({"estado": "falta_actividad", "mensaje": (
            "Falta la actividad de AAdvantage. La persona entra a su cuenta en su navegador, copia la actividad y corre "
            "laboratorio/finanzas/puntos/aadvantage_paso_a_paso.sh. El agente no abre el sitio de American.")}, ensure_ascii=False)
    with open(ruta, "rb") as f:
        sobre = _pedir("POST", "/trabajos", data={"ruta": "millas", "programa": "aadvantage"},
                       files={"archivo": (ruta.name, f.read())})
    return json.dumps({k: sobre.get(k) for k in ("trabajo", "estado", "mensaje", "resumen", "resultados")
                       if sobre.get(k) is not None}, ensure_ascii=False)


@tool
def exportar_millas(trabajo: str = "", programa: str = "lifemiles") -> str:
    """Entrega las millas en archivos: tres CSV (movimientos, vuelos y resumen) y un Excel, en la carpeta
    Documentos/Finanzas/Millas del equipo, y los sube a Drive si está configurado. Abre la carpeta en Finder.
    `trabajo` es la revisión de millas (m-...); vacío, la última completada. `programa`: lifemiles o aadvantage.
    Úsala siempre que pidan los datos o un CSV."""
    if not MEMORIA_MILLAS.exists():
        return json.dumps({"error": "Todavía no hay movimientos guardados: falta una revisión de millas."}, ensure_ascii=False)
    trabajo = trabajo or (exportar.ultimo_trabajo(TRABAJOS_MILLAS, programa) if TRABAJOS_MILLAS.exists() else None)
    sobre = _pedir("GET", f"/trabajos/{trabajo}") if trabajo else {}
    movimientos, meses = exportar.leer_memoria(MEMORIA_MILLAS, programa)
    rutas = exportar.escribir(exportar.CARPETA, sobre, movimientos, meses, programa=programa)
    exportar.abrir_en_finder(rutas["excel"])
    drive = exportar.subir(rutas, os.environ.get("N8N_SUBIR_URL", ""), _clave())
    return json.dumps({"archivos": rutas, "carpeta": str(exportar.CARPETA), "movimientos": len(movimientos),
                       "vuelos": len(sobre.get("resultados") or []), "trabajo": trabajo, **drive}, ensure_ascii=False)


GENERALES = [estado_finanzas, listar_trabajos, ver_trabajo, movimientos_millas, exportar_millas, revisar_aadvantage]
DE_MILLAS = [revisar_millas, avisar_sesion_lista, movimientos_millas, ver_trabajo, exportar_millas, revisar_aadvantage]
