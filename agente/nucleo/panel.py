"""El panel del agente: la conversación, el plan, cada paso, las pausas para aprobar y la memoria.

Corre solo en el equipo (127.0.0.1). Habla con el servidor local de LangGraph.
Uso: uv run python panel.py   →   http://127.0.0.1:8791
"""

import os
from datetime import date
from pathlib import Path

import httpx
import uvicorn
from langgraph_sdk import get_client
from starlette.applications import Starlette
from starlette.responses import HTMLResponse, JSONResponse
from starlette.routing import Route

from permisos import DE_UNA_PERSONA

AQUI = Path(__file__).resolve().parent
SERVIDOR = os.environ.get("AGENTE_SERVIDOR", "http://127.0.0.1:2024")
NAMESPACE = ["finanzas"]
LECCIONES = "/aprobadas/lecciones.md"
cliente = get_client(url=SERVIDOR)


def _texto(contenido):
    if isinstance(contenido, str):
        return contenido
    return "\n".join(p.get("text", "") for p in contenido or [] if isinstance(p, dict) and p.get("type") == "text")


def _pasos(mensajes):
    pasos = []
    for m in mensajes:
        tipo = m.get("type")
        if tipo == "human":
            pasos.append({"tipo": "persona", "texto": _texto(m.get("content"))})
        elif tipo == "ai":
            if _texto(m.get("content")).strip():
                pasos.append({"tipo": "agente", "texto": _texto(m.get("content"))})
            for llamada in m.get("tool_calls") or []:
                pasos.append({"tipo": "herramienta", "nombre": llamada["name"], "args": llamada.get("args", {})})
        elif tipo == "tool":
            pasos.append({"tipo": "resultado", "nombre": m.get("name"), "texto": _texto(m.get("content"))[:4000]})
    return pasos


def _archivo(item):
    contenido = item["value"].get("content", "")
    return "\n".join(contenido) if isinstance(contenido, list) else contenido


async def hilos(_pedido):
    lista = await cliente.threads.search(limit=30, sort_by="updated_at", sort_order="desc")
    return JSONResponse([{"id": h["thread_id"], "estado": h["status"], "creado": h["created_at"],
                          "titulo": (h.get("metadata") or {}).get("titulo", "")} for h in lista])


async def hilo(pedido):
    estado = await cliente.threads.get_state(pedido.path_params["id"])
    info = await cliente.threads.get(pedido.path_params["id"])
    valores = estado.get("values") or {}
    pausas = [{"id": i.get("id"), "valor": i.get("value")} for t in estado.get("tasks", []) for i in t.get("interrupts", [])
              ] if info["status"] == "interrupted" else []
    return JSONResponse({"estado": info["status"], "plan": valores.get("todos", []),
                         "pasos": _pasos(valores.get("messages", [])), "pausas": pausas})


async def enviar(pedido):
    datos = await pedido.json()
    id_hilo = datos.get("hilo")
    if not id_hilo:
        id_hilo = (await cliente.threads.create(metadata={"titulo": datos["texto"][:60]}))["thread_id"]
    await cliente.runs.create(id_hilo, "finanzas", input={"messages": [{"role": "user", "content": datos["texto"]}]}, config=DE_UNA_PERSONA)
    return JSONResponse({"hilo": id_hilo})


async def decidir(pedido):
    datos = await pedido.json()
    decision = {"type": "approve"} if datos["aprobar"] else {"type": "reject", "message": "La persona no lo aprobó."}
    estado = await cliente.threads.get_state(datos["hilo"])
    preguntas = sum(len((i.get("value") or {}).get("action_requests", [])) for t in estado.get("tasks", []) for i in t.get("interrupts", []))
    # Sin la marca de `permisos.py`: vale la del pedido que se detuvo, y un «No» cae en lo que se preguntó.
    await cliente.runs.create(datos["hilo"], "finanzas", command={"resume": {"decisions": [decision] * max(1, preguntas)}})
    return JSONResponse({"ok": True})


async def memoria(_pedido):
    items = await cliente.store.search_items(NAMESPACE, limit=200)
    archivos = [{"clave": i["key"], "texto": _archivo(i)} for i in items["items"]]
    return JSONResponse({"propuestas": [a for a in archivos if a["clave"].startswith("/propuestas/")],
                         "aprobadas": next((a["texto"] for a in archivos if a["clave"] == LECCIONES), "")})


async def leccion(pedido):
    """Una persona aprueba o descarta una lección propuesta. Lo aprobado se agrega a las lecciones."""
    datos = await pedido.json()
    propuesta = await cliente.store.get_item(NAMESPACE, datos["clave"])
    if datos["aprobar"]:
        try:
            actual = await cliente.store.get_item(NAMESPACE, LECCIONES)
        except Exception:  # noqa: BLE001 - todavía no hay lecciones aprobadas
            actual = None
        previo = _archivo(actual) if actual else "# Lecciones aprobadas\n"
        nuevo = f"{previo.rstrip()}\n\n## {date.today().isoformat()} · {datos['clave'].split('/')[-1]}\n\n{_archivo(propuesta).strip()}\n"
        await cliente.store.put_item(NAMESPACE, LECCIONES, {"content": nuevo, "encoding": "utf-8"})
    await cliente.store.delete_item(NAMESPACE, datos["clave"])
    return JSONResponse({"ok": True})


async def salud(_pedido):
    """El panel responde; dice además si el servidor del agente contesta."""
    try:
        async with httpx.AsyncClient(timeout=2) as http:
            agente = (await http.get(f"{SERVIDOR}/ok")).status_code == 200
    except httpx.HTTPError:
        agente = False
    return JSONResponse({"ok": True, "agente": agente, "servidor": SERVIDOR})


async def pagina(_pedido):
    return HTMLResponse((AQUI / "panel.html").read_text(encoding="utf-8"))


app = Starlette(routes=[
    Route("/", pagina), Route("/salud", salud), Route("/api/hilos", hilos), Route("/api/hilos/{id}", hilo),
    Route("/api/enviar", enviar, methods=["POST"]), Route("/api/decidir", decidir, methods=["POST"]),
    Route("/api/memoria", memoria), Route("/api/leccion", leccion, methods=["POST"]),
])

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=int(os.environ.get("PANEL_PUERTO", "8791")))
