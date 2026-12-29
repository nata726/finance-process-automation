"""La parte de QuickBooks que usa la sincronización de categorías: tres operaciones y nada más.

    listar_cuentas()                          el plan de cuentas: id, número y nombre
    listar_gastos(desde, hasta)               los gastos registrados entre dos fechas, con su cuenta y su versión
    cambiar_cuenta(id, version, cuenta_id)    cambia la cuenta de un gasto, solo si la versión es la vigente

QuickBooks lleva una versión por registro: si alguien más lo cambió entre la lectura y la escritura, la versión ya
no coincide y la escritura se rechaza (`ConflictoDeVersion`). Aquí eso nunca se fuerza: se informa.

Hoy solo existe `QuickBooksFicticio`, para pruebas y demostraciones, con datos inventados en un archivo local.
El cliente real se escribe contra la empresa de prueba de QuickBooks cuando Tecnología dé el acceso (P-49); su
credencial irá en el Llavero, nunca en el repositorio.
"""

import json
from pathlib import Path


class ConflictoDeVersion(Exception):
    """El registro cambió en QuickBooks después de leerlo."""


class QuickBooksFicticio:
    def __init__(self, ruta, inicial=None):
        self._ruta = Path(ruta)
        if inicial is not None or not self._ruta.exists():
            self._ruta.parent.mkdir(parents=True, exist_ok=True)
            self._guardar(inicial or {"cuentas": [], "gastos": []})

    def _leer(self):
        return json.loads(self._ruta.read_text(encoding="utf-8"))

    def _guardar(self, datos):
        self._ruta.write_text(json.dumps(datos, ensure_ascii=False, indent=1), encoding="utf-8")

    def listar_cuentas(self):
        return self._leer()["cuentas"]

    def listar_gastos(self, desde, hasta):
        return [g for g in self._leer()["gastos"] if str(desde) <= g["fecha"] <= str(hasta)]

    def cambiar_cuenta(self, ident, version, cuenta_id):
        datos = self._leer()
        numero = next(c["numero"] for c in datos["cuentas"] if str(c["id"]) == str(cuenta_id)) if any(
            str(c["id"]) == str(cuenta_id) for c in datos["cuentas"]) else None
        if numero is None:
            raise KeyError(f"la cuenta {cuenta_id} no existe")
        gasto = next(g for g in datos["gastos"] if g["id"] == ident)
        if str(gasto["version"]) != str(version):
            raise ConflictoDeVersion(ident)
        gasto["cuenta"], gasto["version"] = numero, str(int(gasto["version"]) + 1)
        self._guardar(datos)
        return {"id": ident, "version": gasto["version"], "cuenta": numero}
