"""Baja las facturas nuevas de una cuenta:  uv run python principal.py cuentas adobe   (o adobe:teamadmin)

Amazon:  uv run python principal.py cuentas amazon   (FACTURAS_DIAS dice cuántos días hacia atrás; 60 si no se dice)

Las últimas corridas:  uv run python principal.py cuentas corridas amazon   (qué pasó en cada una, sin claves ni importes)

Cómo va cada cuenta:  uv run python principal.py cuentas resumen   (cuándo entró, si funcionó y, si no, qué pasó y qué hacer)

Varias a la vez:  FACTURAS_CUENTAS="adobe:uno, adobe:dos" uv run python principal.py cuentas adobe:todas

La factura y el recibo de cada cuenta, en la carpeta compartida de Drive, una cuenta a la vez:
    uv run python principal.py cuentas entregar 2026-11 2026-12             (todas las de la lista)
    uv run python principal.py cuentas entregar 2026-11 2026-12 adobe:ana    (solo una)
    uv run python principal.py cuentas entregar 2026-11 adobe:ana --otra-vez recibo   (volver a bajarlo, porque alguien lo pidió)

La hoja de seguimiento, sin entrar a ninguna cuenta:  uv run python principal.py cuentas seguimiento

Qué hizo el agente y desde dónde sigue:  uv run python principal.py cuentas actividad 2026-12-31   (sin fecha, todo)

La clave de ese flujo, una sola vez:  uv run python principal.py cuentas clave-drive

Usa una ventana de Chrome propia, que queda abierta y conserva la sesión: así el sitio casi nunca pide código.
Si lo pide, la persona lo escribe en esa ventana. El acceso sale del Llavero del Mac.
"""

import json
import os
import sys

from .correr import correr, valido
from .navegacion import PROVEEDORES
from .novedades import pidiendo


def main(nombre, otra_vez=False):
    if not valido(nombre):
        raise SystemExit(f"Proveedor desconocido: {nombre}. Hay: {', '.join(PROVEEDORES)}, y otra cuenta va como adobe:<nombre>.")
    os.environ.setdefault("FACTURAS_PERSONA", "1")  # desde la terminal hay alguien frente a la ventana
    with pidiendo("terminal", otra_vez):
        resultado = correr(nombre)
    print(json.dumps(resultado, ensure_ascii=False, indent=1))
    return 0 if resultado["estado"] == "completado" else 1


def entregar(partes):
    from .correr import entregar_suscripciones

    otra_vez = ()
    if "--otra-vez" in partes:
        donde = partes.index("--otra-vez")
        partes, otra_vez = partes[:donde], partes[donde + 1:]
        if not otra_vez or not set(otra_vez) <= {"factura", "recibo"} or not any(":" in p for p in partes):
            raise SystemExit("Para volver a bajar hay que decir la cuenta, el mes y qué: --otra-vez factura, recibo o los dos.")
    os.environ.setdefault("FACTURAS_PERSONA", "1")
    with pidiendo("terminal"):
        r = entregar_suscripciones([p for p in partes if ":" not in p], [p for p in partes if ":" in p], otra_vez)
    print()
    for f in r["entregas"]:
        print(f"{f['cuenta']:<14} {f['mes']}   factura: {f['factura']:<13} recibo: {f['recibo']:<13} {f['motivo'] or ''}")
    print(f"\nResultado: {r['estado']}. {r.get('motivo', '')}")
    if r.get("reporte"):
        print("Excel:", r["reporte"].get("excel") or r["reporte"].get("motivo"))
    return 0 if r["estado"] == "completado" else 1


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "entregar":
        sys.exit(entregar(sys.argv[2:]))
    if len(sys.argv) > 1 and sys.argv[1] == "clave-drive":
        from .correr import crear_clave_drive

        crear_clave_drive()
        print("Lista. La clave quedó en tu Llavero y copiada: pégala en n8n, en la credencial «Finanzas Drive». No se muestra aquí.")
        sys.exit(0)
    if len(sys.argv) > 1 and sys.argv[1] == "revalidar":  # uv run python principal.py cuentas revalidar adobe
        from .correr import revalidar

        print(json.dumps(revalidar(sys.argv[2] if len(sys.argv) > 2 else "adobe"), ensure_ascii=False))
        sys.exit(0)
    if len(sys.argv) > 1 and sys.argv[1] == "novedades":  # uv run python principal.py cuentas novedades 2026-12-30 teamadmin
        from .correr import registro
        from .novedades import hora_local

        dias = [p for p in sys.argv[2:] if p[:1].isdigit()]
        cuentas = [p for p in sys.argv[2:] if p not in dias]
        for f in registro().novedades(dias[0] if dias else None, cuentas[0] if cuentas else None):
            print(f"{hora_local(f['hora'])}  {f['tipo']:<16} {f['cuenta'] or f['origen']:<20} {f['mensaje']}")
        sys.exit(0)
    if len(sys.argv) > 1 and sys.argv[1] == "resumen":
        from .correr import registro

        for c in registro().resumen_por_cuenta():
            print(f"{c['cuenta']:<20} {c['ultima_vez']}  corridas: {c['corridas']:<4} accesos: {c['accesos']:<9} bien: {c['bien']:<4} fallos seguidos: "
                  f"{c['fallos_seguidos']:<3} {c['que_paso']}")
        sys.exit(0)
    if len(sys.argv) > 3 and sys.argv[1] in ("migrar", "revertir"):  # siempre a otro archivo: ver migrar.py
        from . import migrar

        hecho = migrar.migrar(*sys.argv[2:5]) if sys.argv[1] == "migrar" else migrar.revertir(*sys.argv[2:4])
        print(json.dumps(hecho, ensure_ascii=False, indent=1))
        sys.exit(0 if hecho["estado"] == "completado" else 1)
    if len(sys.argv) > 1 and sys.argv[1] == "seguimiento":
        from .correr import seguimiento

        hecho = seguimiento()
        print(json.dumps(hecho, ensure_ascii=False))
        sys.exit(0 if hecho["estado"] == "completado" else 1)
    if len(sys.argv) > 1 and sys.argv[1] == "actividad":
        from .actividad import ver
        from .correr import registro

        print(json.dumps(ver(registro(), *sys.argv[2:4]), ensure_ascii=False, indent=1))
        sys.exit(0)
    if len(sys.argv) > 1 and sys.argv[1] == "corridas":
        from .correr import registro

        print(json.dumps(registro().corridas(sys.argv[2] if len(sys.argv) > 2 else None, limite=10), ensure_ascii=False, indent=1))
        sys.exit(0)
    partes = [p for p in sys.argv[1:] if p != "--otra-vez"]  # --otra-vez: entrar aunque la cuenta esté al día
    sys.exit(main(partes[0] if partes else "adobe", len(partes) < len(sys.argv) - 1))
