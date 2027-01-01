"""Las millas: revisar la cuenta, leer la memoria de movimientos y entregar el archivo."""

import json
import os
import sqlite3
from pathlib import Path

import exportar
from langchain_core.tools import tool

from . import conexion

AGENTE = Path(__file__).resolve().parents[1]  # la carpeta agente/
MEMORIA_MILLAS = Path(os.environ.get("MEMORIA_MILLAS", Path.home() / "hermes-lifemiles/datos/memoria-millas.sqlite"))
TRABAJOS_MILLAS = Path(os.environ.get("TRABAJOS_MILLAS", AGENTE / "salidas/agente/millas/millas.sqlite"))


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
def revisar_millas(programa: str = "lifemiles") -> str:
    """Lanza la revisión de millas: el servicio entra a la cuenta con el acceso guardado, abre toda la actividad,
    la guarda en su memoria y compara los vuelos. Espera el resultado y lo devuelve. Solo `lifemiles`."""
    if programa != "lifemiles":
        return json.dumps({"estado": "no_permitido", "mensaje": "Solo LifeMiles. AAdvantage exige un permiso escrito."},
                          ensure_ascii=False)
    inicio = conexion.pedir("POST", "/trabajos", data={"ruta": "millas", "programa": programa})
    if not inicio.get("trabajo"):
        return json.dumps(inicio, ensure_ascii=False)
    return json.dumps(_cerrar_millas(_resumen_millas(conexion.esperar(inicio["trabajo"]))), ensure_ascii=False)


FINALES_MILLAS = ("completado", "detenido", "bloqueado", "sin_sesion")


def _cerrar_millas(salida):
    """Si la revisión terminó, n8n manda el aviso por correo, igual que cuando la lanza n8n."""
    if salida.get("estado") in FINALES_MILLAS:
        salida["aviso"] = conexion.ordenar("notificar", salida.get("trabajo", ""))
    return salida


@tool
def avisar_sesion_lista(trabajo: str) -> str:
    """Avisa al servicio que la persona ya escribió el código en la ventana, y espera el resultado de la revisión."""
    respuesta = conexion.pedir("POST", f"/trabajos/{trabajo}/sesion-lista", json={})
    if respuesta.get("error"):
        return json.dumps(respuesta, ensure_ascii=False)
    return json.dumps(_cerrar_millas(_resumen_millas(conexion.esperar(trabajo))), ensure_ascii=False)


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
            "agente/integraciones/puntos/aadvantage_paso_a_paso.sh. El agente no abre el sitio de American.")}, ensure_ascii=False)
    with open(ruta, "rb") as f:
        sobre = conexion.pedir("POST", "/trabajos", data={"ruta": "millas", "programa": "aadvantage"},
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
    sobre = conexion.pedir("GET", f"/trabajos/{trabajo}") if trabajo else {}
    movimientos, meses = exportar.leer_memoria(MEMORIA_MILLAS, programa)
    rutas = exportar.escribir(exportar.CARPETA, sobre, movimientos, meses, programa=programa)
    exportar.abrir_en_finder(rutas["excel"])
    drive = exportar.subir(rutas, os.environ.get("N8N_SUBIR_URL", ""), conexion.clave())
    return json.dumps({"archivos": rutas, "carpeta": str(exportar.CARPETA), "movimientos": len(movimientos),
                       "vuelos": len(sobre.get("resultados") or []), "trabajo": trabajo, **drive}, ensure_ascii=False)


@tool
def subir_millas_a_drive() -> str:
    """Sube a la carpeta compartida los movimientos de LifeMiles ya guardados, en CSV y Excel, a LifeMiles / mes / persona, junto
    a la carpeta de Adobe. No entra a la cuenta y no reemplaza nada: si esos mismos movimientos ya están ese mes, no los repite.
    Úsala cuando pidan dejar LifeMiles o las millas en Drive. Para leer la cuenta antes, `revisar_millas`."""
    movimientos = exportar.leer_memoria(MEMORIA_MILLAS, "lifemiles")[0] if MEMORIA_MILLAS.exists() else []
    if not movimientos:
        return json.dumps({"error": "Todavía no hay movimientos guardados: falta una revisión de millas."}, ensure_ascii=False)
    nombres = [Path(r).name for r in exportar.para_drive(exportar.CARPETA, movimientos)]
    dice = conexion.pedir("POST", "/millas/drive", json={"archivos": nombres}, plazo=300)
    return json.dumps({**dice, "movimientos": len(movimientos),
                       "siguiente": "Di en qué carpeta quedó y qué ya estaba, o el motivo tal cual si no se pudo. No lo repitas por tu cuenta."},
                      ensure_ascii=False)
