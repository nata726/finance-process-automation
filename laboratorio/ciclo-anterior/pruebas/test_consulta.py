"""El servidor de consulta, con un cliente MCP real: entrega todo el registro y no cambia nada."""

import asyncio
import hashlib
import json
import sys

import pytest
from ciclo import un_ciclo
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from prioridad import ordenar
from test_ciclo import HOY, LAB, base, correo  # noqa: F401  (base es la carpeta de prueba)

HERRAMIENTAS = {"resumen_del_dia", "ver_pendientes", "leer_ciclo", "buscar_movimiento", "comprobar_historial"}


def pedir(registro, *pedidos):
    async def sesion():
        servidor = StdioServerParameters(command=sys.executable, args=[str(LAB / "conductores/servidor_consulta.py"), str(registro)])
        async with stdio_client(servidor) as (lee, escribe), ClientSession(lee, escribe) as s:
            await s.initialize()
            lista = (await s.list_tools()).tools
            respuestas = [await s.call_tool(n, a) for n, a in pedidos]
            return lista, [r if r.isError else json.loads(r.content[0].text) for r in respuestas]
    return asyncio.run(asyncio.wait_for(sesion(), 30))


def arbol(carpeta):
    return {str(p.relative_to(carpeta)): hashlib.sha256(p.read_bytes()).hexdigest() for p in carpeta.rglob("*") if p.is_file()}


@pytest.fixture
def registro(base):  # noqa: F811
    correo(base, "uno")
    un_ciclo(base, HOY)
    un_ciclo(base, HOY)
    return base / "salida/registro"


def test_entrega_todo_y_no_cambia_nada(registro):
    antes = arbol(registro)
    lista, (resumen, pendientes, ciclo, movimiento, historial) = pedir(
        registro, ("resumen_del_dia", {}), ("ver_pendientes", {}), ("leer_ciclo", {"numero": 1}),
        ("buscar_movimiento", {"id": "V-02"}), ("comprobar_historial", {}))
    assert {h.name for h in lista} == HERRAMIENTAS
    assert all(h.annotations.readOnlyHint for h in lista)
    assert [c["estado"] for c in resumen["ciclos"]] == ["con_pendientes", "sin_novedades"]
    assert [c["escritos"] for c in resumen["ciclos"]] == [10, 0]
    assert pendientes["total"] == len(pendientes["pendientes"]) > 0
    assert ciclo["informe"].startswith("# Informe") and "Categorizar" in ciclo["recorrido"]
    assert {f["disposicion"] for f in ciclo["detalle"]["t4"]["filas"]} == {"nuevo", "repetido", "pendiente"}
    assert movimiento["apariciones"][0]["ciclo"] == 1
    assert {a["donde"] for a in movimiento["apariciones"]} >= {"categorización", "vuelos cancelados"}
    assert historial["estado"] == "integro"
    assert arbol(registro) == antes


def test_un_historial_cambiado_se_avisa_en_cada_respuesta(registro):
    informe = next(registro.glob("00001-*")) / "INFORME.md"
    informe.write_text("todo bien", encoding="utf-8")
    _, respuestas = pedir(registro, ("resumen_del_dia", {}), ("ver_pendientes", {}), ("leer_ciclo", {"numero": 1}),
                          ("buscar_movimiento", {"id": "V-02"}), ("comprobar_historial", {}))
    assert all(r["historial"] == "alterado" for r in respuestas[:4]) and respuestas[4]["estado"] == "alterado"


@pytest.mark.parametrize("numero", [0, 99, -1])
def test_un_ciclo_que_no_existe_se_dice(registro, numero):
    _, (respuesta,) = pedir(registro, ("leer_ciclo", {"numero": numero}))
    assert respuesta["estado"] == "no_existe"


def test_una_ruta_no_sirve_como_ciclo(registro):
    _, (respuesta,) = pedir(registro, ("leer_ciclo", {"numero": "../../politica"}))
    assert respuesta.isError


def test_sin_registro_lo_dice(tmp_path):
    _, (resumen,) = pedir(tmp_path / "nada", ("resumen_del_dia", {}))
    assert resumen["estado"] == "sin_registro"


def test_orden_de_los_pendientes():
    def p(proceso, id_, estado, quien="Daniel"):
        return {"proceso": proceso, "id": id_, "estado": estado, "motivo": "", "quien": quien}
    mezclados = [p("Millas", "V-05", "por volar", "Nadie: esperar"), p("Categorización", "M-007", "pendiente"),
                 p("Vuelos cancelados", "V-02", "propuesto"), p("Correo", "x.eml", "cuarentena"),
                 p("Categorización", "el lote", "detenido")]
    orden = ordenar(mezclados)
    assert [x["id"] for x in orden] == ["el lote", "x.eml", "V-02", "M-007", "V-05"]
    assert [x["orden"] for x in orden] == [1, 2, 3, 4, 5] and all(x["por_que_este_orden"] for x in orden)


def test_lo_escrito_antes_de_un_corte_tambien_trae_su_detalle(registro):
    _, (ciclo,) = pedir(registro, ("leer_ciclo", {"numero": 1}))
    assert len(ciclo["detalle"]["escritos"]) == ciclo["cierre"]["escritos"] == 10
