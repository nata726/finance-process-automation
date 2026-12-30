"""Cliente MCP de solo lectura: pide consultas de una lista cerrada y nada más.

La lista la fija este código, no el servidor. Aunque el servidor ofrezca herramientas que
escriben, aquí no hay forma de llamarlas. Una respuesta incompleta se dice: no se concluye
nada con ella.
"""

import asyncio
import json
from datetime import timedelta

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

CONSULTAS = {"listar_gastos", "listar_ingresos", "listar_inventario"}
PAGINAS = 20


class ConsultaNoPermitida(Exception):
    pass


class RespuestaIncompleta(Exception):
    pass


async def _leer(orden, argumentos, consulta, segundos):
    async with stdio_client(StdioServerParameters(command=orden, args=argumentos)) as (lee, escribe):
        async with ClientSession(lee, escribe, read_timeout_seconds=timedelta(seconds=segundos)) as sesion:
            await sesion.initialize()
            if consulta not in {h.name for h in (await sesion.list_tools()).tools}:
                raise RespuestaIncompleta(f"el servidor no ofrece «{consulta}»")
            filas = []
            for pagina in range(1, PAGINAS + 1):
                respuesta = await sesion.call_tool(consulta, {"pagina": pagina})
                if respuesta.isError:
                    raise RespuestaIncompleta("el servidor respondió con un error")
                datos = json.loads(respuesta.content[0].text)
                filas += datos["filas"]
                if len(filas) >= datos["total"]:
                    return filas
                if not datos["filas"]:
                    break
            raise RespuestaIncompleta(f"llegaron {len(filas)} filas y faltan más")


def leer(orden, argumentos, consulta, permitidas, segundos=20):
    """`permitidas` es el alcance autorizado para esta fuente; nunca amplía CONSULTAS."""
    if consulta not in CONSULTAS or consulta not in permitidas:
        raise ConsultaNoPermitida(f"«{consulta}» no está autorizada")

    async def con_limite():
        return await asyncio.wait_for(_leer(orden, argumentos, consulta, segundos), segundos)
    try:
        return asyncio.run(con_limite())
    except RespuestaIncompleta:
        raise
    except BaseExceptionGroup as grupo:
        hoja = grupo
        while isinstance(hoja, BaseExceptionGroup):
            hoja = hoja.exceptions[0]
        if isinstance(hoja, RespuestaIncompleta):
            raise hoja from None
        if not isinstance(hoja, Exception):
            raise hoja from None
        raise RespuestaIncompleta(f"no se pudo leer ({type(hoja).__name__})") from None
    except (OSError, ValueError, KeyError, TimeoutError) as error:
        raise RespuestaIncompleta(f"no se pudo leer ({type(error).__name__})") from None
