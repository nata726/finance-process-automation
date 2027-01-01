"""El cambio de llave de la entrega: de (cuenta, mes) a (proveedor, cuenta, mes). Siempre sobre una copia; el origen no se toca.

    uv run python principal.py cuentas migrar ~/copia-de-trabajo.sqlite ~/copia-migrada.sqlite adobe
    uv run python principal.py cuentas revertir ~/copia-migrada.sqlite ~/copia-de-vuelta.sqlite

Con la llave anterior, dos proveedores con el mismo nombre de cuenta se pisarían. Lo demás del registro ya distingue el proveedor.
El último dato es de quién son las filas que no lo dicen y que tampoco se saben por sus facturas: no se adivina.
Poner la copia en lugar del registro de trabajo es otra decisión, y la toma una persona con el servicio apagado.
"""

import sqlite3
from contextlib import closing
from pathlib import Path

from .registro import ENTREGA, Registro, crear_entregas


def _conteos(c):
    tablas = [t for t, in c.execute("SELECT name FROM sqlite_master WHERE type = 'table' AND name NOT LIKE 'sqlite_%'")]
    return {t: c.execute(f"SELECT COUNT(*) FROM {t}").fetchone()[0] for t in sorted(tablas)}  # noqa: S608 - nombres del propio esquema


def _preparar(origen, destino):
    """Copia íntegra en un archivo aparte, con las columnas de hoy. Devuelve su ruta y los recuentos del origen."""
    origen, destino = Path(origen).resolve(), Path(destino).resolve()
    if not origen.is_file() or origen == destino or destino.exists():
        raise ValueError("Hace falta un origen que exista y un destino que todavía no.")
    temporal = destino.with_name(f".{destino.name}.parcial")
    temporal.unlink(missing_ok=True)
    with closing(sqlite3.connect(f"{origen.as_uri()}?mode=ro", uri=True)) as de, closing(sqlite3.connect(temporal)) as a:
        antes = _conteos(de)
        de.backup(a)
    temporal.chmod(0o600)
    return temporal, destino, antes, Registro(temporal)


def _cerrar(temporal, destino, antes, extra):
    with closing(sqlite3.connect(temporal)) as c:
        despues, integridad = _conteos(c), c.execute("PRAGMA integrity_check").fetchone()[0]
    if integridad != "ok" or any(despues.get(t) != n for t, n in antes.items()):
        temporal.unlink()
        return {"estado": "bloqueado", "motivo": "Los recuentos o la integridad no coinciden: no se dejó la copia.", "antes": antes, "despues": despues}
    temporal.replace(destino)
    return {"estado": "completado", "antes": antes, "despues": {t: despues[t] for t in antes}, "integridad": integridad, **extra}


def _cambiar_llave(temporal, por_proveedor, filas):
    with closing(sqlite3.connect(temporal, isolation_level=None)) as c:
        c.execute("BEGIN IMMEDIATE")
        c.execute("DROP TABLE entregas")
        c.execute(crear_entregas(por_proveedor))
        c.executemany(f"INSERT INTO entregas ({', '.join(ENTREGA)}) VALUES ({', '.join('?' * len(ENTREGA))})", [[f[x] for x in ENTREGA] for f in filas])
        c.execute("COMMIT")


def migrar(origen, destino, proveedor=None):
    temporal, destino, antes, r = _preparar(origen, destino)
    if r.version() == 2:
        temporal.unlink()
        return {"estado": "bloqueado", "motivo": "Ya tiene la llave nueva."}
    filas, por_facturas, por_defecto, ambiguas, sueltas = r.entregas(), 0, 0, 0, 0
    for f in filas:
        claves = [x for x in (f["claves"] or "").split("\n") if x]
        de = {x["proveedor"] for clave in claves for x in r._sql("SELECT proveedor FROM facturas WHERE clave = ?", clave)}
        sueltas += bool(claves) and not de
        if f["proveedor"]:
            continue
        if len(de) == 1:
            f["proveedor"], por_facturas = de.pop(), por_facturas + 1
        elif proveedor and not de:
            f["proveedor"], por_defecto = proveedor, por_defecto + 1
        else:
            ambiguas += 1
    iguales = len(r._sql("SELECT cuenta FROM corridas WHERE cuenta IS NOT NULL GROUP BY cuenta HAVING COUNT(DISTINCT proveedor) > 1"))
    extra = {"proveedor_por_sus_facturas": por_facturas, "proveedor_por_defecto": por_defecto, "ambiguas": ambiguas,
             "entregas_sin_su_factura": sueltas, "cuentas_que_se_ven_igual": iguales}
    if ambiguas:
        temporal.unlink()
        return {"estado": "bloqueado", "motivo": "Hay entregas que no dicen de qué proveedor son. Hay que decirlo.", **extra}
    _cambiar_llave(temporal, True, filas)
    return _cerrar(temporal, destino, antes, extra)


def revertir(origen, destino):
    """Vuelve a la llave anterior. Se niega si dos proveedores comparten cuenta y mes: ahí se perdería una fila."""
    temporal, destino, antes, r = _preparar(origen, destino)
    filas = r.entregas()
    if len({(f["cuenta"], f["mes"]) for f in filas}) != len(filas):
        temporal.unlink()
        return {"estado": "bloqueado", "motivo": "Dos proveedores comparten cuenta y mes: con la llave anterior se perdería una fila."}
    _cambiar_llave(temporal, False, filas)
    return _cerrar(temporal, destino, antes, {})
