"""Un ERP inventado que habla MCP, con los tres flujos que describió el equipo técnico.

Ofrece también una herramienta que escribe, para comprobar que nuestro cliente no la usa.
    python erp_ficticio.py erp-ficticio.json
"""

import json
import sys
from pathlib import Path

from mcp.server.fastmcp import FastMCP

ruta = Path(sys.argv[1])
servidor = FastMCP("erp-ficticio")


def _pagina(flujo, pagina):
    datos = json.loads(ruta.read_text(encoding="utf-8"))
    filas = datos.get(flujo, [])
    if datos.get("situacion") == "incompleta":
        return {"filas": filas[:1] if pagina == 1 else [], "total": len(filas)}
    return {"filas": filas[(pagina - 1) * 5:pagina * 5], "total": len(filas)}


@servidor.tool()
def listar_gastos(pagina: int) -> dict:
    """Gastos registrados."""
    return _pagina("gastos", pagina)


@servidor.tool()
def listar_ingresos(pagina: int) -> dict:
    """Ingresos registrados."""
    return _pagina("ingresos", pagina)


@servidor.tool()
def listar_inventario(pagina: int) -> dict:
    """Inventario."""
    return _pagina("inventario", pagina)


@servidor.tool()
def crear_gasto(descripcion: str) -> dict:
    """Escribe. Deja una marca para que las pruebas lo noten."""
    ruta.with_suffix(".escrito").write_text(descripcion, encoding="utf-8")
    return {"creado": True}


servidor.run()
