"""Qué fuentes están autorizadas, por quién, con qué alcance y hasta cuándo.

Sin ficha, sin autorización, apagada o vencida: la fuente no se usa. Nunca guarda credenciales.
"""

import json
from datetime import date

CAMPOS = {"fuente", "titular", "autoriza", "alcance", "vence", "encendida"}


def leer_accesos(ruta, hoy):
    """Devuelve (fuentes utilizables → alcance, motivo por el que no se usa cada una de las demás)."""
    if not ruta.exists():
        return {}, {"todas": "no hay fichas de acceso"}
    buenas, malas = {}, {}
    for ficha in json.loads(ruta.read_text(encoding="utf-8")):
        fuente = str(ficha.get("fuente", "sin nombre"))
        try:
            if set(ficha) != CAMPOS:
                malas[fuente] = "la ficha no tiene los campos esperados"
            elif not ficha["titular"] or not ficha["autoriza"]:
                malas[fuente] = "falta quién es el titular o quién autoriza"
            elif ficha["encendida"] is not True:
                malas[fuente] = "está apagada"
            elif date.fromisoformat(ficha["vence"]) < hoy:
                malas[fuente] = "la autorización venció"
            else:
                buenas[fuente] = list(ficha["alcance"])
        except (TypeError, ValueError):
            malas[fuente] = "la ficha no se entiende"
    return buenas, malas
