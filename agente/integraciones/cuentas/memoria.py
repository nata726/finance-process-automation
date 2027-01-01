"""Lo que el agente recuerda de una cuenta antes de entrar: si ya se pidió, qué se guardó y desde cuándo hay algo nuevo que buscar.

Solo lee el registro. Una cuenta está al día si su última revisión completa terminó bien, cada factura está guardada (en el equipo o en
Drive) y todavía no llega el día de cobro siguiente. Si algo de eso no se cumple, se entra. Con «otra vez», también.
"""

from datetime import date
from pathlib import Path

from .entrega import dia_de_cobro
from .novedades import hora_local


def hoy():
    return date.today()


def _mes_siguiente(dia):
    return f"{dia.year + dia.month // 12}-{dia.month % 12 + 1:02d}"


def al_dia(registro, texto, carpeta, dia=None):
    """None si hay que entrar. Si no, `mensaje`, `facturas` y `proxima`: sin importes, correos ni enlaces."""
    dia, nombre = dia or hoy(), texto.partition(":")[0]
    # Las de la entrega solo miran unos meses: no dicen si falta algo más viejo. Las anteriores a `alcance` se distinguen porque no
    # anotaban quién las pidió.
    revisiones = [c for c in registro.corridas(texto, limite=200) if c["proveedor"] == texto and (
        c["alcance"] == "completa" or (c["alcance"] is None and c["pidio"]))]
    if nombre != "adobe" or not revisiones or revisiones[0]["estado"] != "completado" or not revisiones[0]["cuenta"]:
        return None
    facturas = [f for f in registro.con_recibo(nombre, revisiones[0]["cuenta"], registro.titular_de_la_corrida(
        revisiones[0]["corrida"])) if f["fecha"]]
    if not facturas or not all(f["entrega"] or (f["archivo"] and (Path(carpeta) / f["archivo"]).is_file()) for f in facturas):
        return None
    ultima = facturas[-1]
    proxima = dia_de_cobro([date.fromisoformat(f["fecha"]) for f in facturas], _mes_siguiente(date.fromisoformat(ultima["fecha"])))
    if dia >= proxima:
        return None
    donde = ("la factura y el recibo están en Drive" if ultima["entrega"] and ultima["r_entrega"] else "la factura está en Drive" if ultima["entrega"]
             else "la factura está guardada en el equipo y todavía no está en Drive")
    return {"cuenta": texto, "facturas": len(facturas), "proxima": proxima.isoformat(),
            "mensaje": f"Ya se había pedido y está al día: {len(facturas)} {'factura guardada' if len(facturas) == 1 else 'facturas guardadas'}. La última es del {ultima['fecha']}; {donde}. "
                       f"Última revisión: {hora_local(revisiones[0]['inicio'])}. La próxima se busca desde el {proxima.isoformat()}."}
