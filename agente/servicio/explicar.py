"""El servicio le pide al agente persistente que explique un trabajo que terminó n8n.

Cierra el circuito: n8n trae y reparte, el servicio hace el trabajo con reglas fijas, y el agente lo explica,
lo recuerda y propone lecciones. Cada proceso tiene un hilo por día en el agente, así que en el panel se ve
como una conversación «n8n · <ruta> · <fecha>». Si el agente no responde, n8n sigue sin explicación.
"""

import json
import os
import re
import urllib.request
import uuid

ESPACIO = uuid.UUID("6f1c2b7e-3a51-4c58-9d6e-0f2a4b8c1d93")
RUTAS = {"millas", "movimientos", "cancelaciones"}
TRABAJO = re.compile(r"^[A-Za-z0-9-]{1,40}$")
PEDIDO = ("n8n terminó el trabajo {trabajo} de la ruta {ruta}. Míralo con ver_trabajo y explícalo en pocas líneas, "
          "vuelo por vuelo o caso por caso, sin copiar movimientos ni tablas: qué salió, qué conviene hacer y hasta "
          "cuándo. No lances revisiones nuevas. Si aprendiste algo útil, proponlo como lección.")


def valido(trabajo, ruta):
    return bool(TRABAJO.match(trabajo or "")) and ruta in RUTAS


def hilo_de(ruta, dia):
    return str(uuid.uuid5(ESPACIO, f"n8n:{ruta}:{dia}"))


def _post(url, cuerpo, espera):
    pedido = urllib.request.Request(url, data=json.dumps(cuerpo).encode("utf-8"), method="POST",
                                    headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(pedido, timeout=espera) as respuesta:
        return json.loads(respuesta.read() or b"{}")


def _texto(mensaje):
    contenido = mensaje.get("content")
    if isinstance(contenido, str):
        return contenido
    return "\n".join(p.get("text", "") for p in contenido or [] if isinstance(p, dict) and p.get("type") == "text")


def explicar(trabajo, ruta, dia, url=None, espera=85):
    """Devuelve {explicacion, hilo}; explicacion es None si el agente no respondió a tiempo."""
    url = (url or os.environ.get("AGENTE_CEREBRO_URL") or "http://127.0.0.1:2024").rstrip("/")
    hilo = hilo_de(ruta, dia)
    try:
        _post(f"{url}/threads", {"thread_id": hilo, "if_exists": "do_nothing",
                                 "metadata": {"titulo": f"n8n · {ruta} · {dia}", "origen": "n8n"}}, 15)
        estado = _post(f"{url}/threads/{hilo}/runs/wait", {
            "assistant_id": "finanzas",
            "config": {"configurable": {"pedido_de": "programa"}},
            "input": {"messages": [{"role": "user", "content": PEDIDO.format(trabajo=trabajo, ruta=ruta)}]},
        }, espera)
    except (OSError, ValueError) as error:
        return {"explicacion": None, "hilo": hilo, "motivo": f"El agente no respondió: {type(error).__name__}."}
    mensajes = estado.get("messages", []) if isinstance(estado, dict) else []
    respuesta = next((_texto(m) for m in reversed(mensajes) if m.get("type") == "ai" and _texto(m).strip()), "")
    if not respuesta:
        return {"explicacion": None, "hilo": hilo, "motivo": "El agente terminó sin una explicación."}
    return {"explicacion": respuesta.strip(), "hilo": hilo}
