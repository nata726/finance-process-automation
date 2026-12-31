"""Conversar con el agente desde la terminal: cada paso, las pausas para aprobar y la respuesta.

Uso: uv run python conversar.py ["primer pedido"]     Salir: escribe «salir» o Ctrl+C.
Usa el mismo servidor local que el panel (127.0.0.1:2024); las conversaciones se ven también en el panel.
"""

import os
import subprocess
import sys
import time

from langgraph_sdk.client import get_sync_client

from permisos import DE_UNA_PERSONA
from traza import NOMBRES

SERVIDOR = os.environ.get("AGENTE_SERVIDOR", "http://127.0.0.1:2024")
GRIS, MAR, NARANJA, NEGRITA, FIN = "\033[90m", "\033[36m", "\033[33m", "\033[1m", "\033[0m"


def _texto(contenido):
    if isinstance(contenido, str):
        return contenido
    return "\n".join(p.get("text", "") for p in contenido or [] if isinstance(p, dict) and p.get("type") == "text")


def _ventana_al_frente():
    """Trae al frente la ventana de Chrome del agente, para ver la revisión."""
    pid = subprocess.run(["lsof", "-nP", "-t", "-iTCP:9222", "-sTCP:LISTEN"], capture_output=True, text=True).stdout.split()
    if pid:
        subprocess.run(["osascript", "-e", f'tell application "System Events" to set frontmost of '
                        f'(first process whose unix id is {pid[0]}) to true'], capture_output=True)


def _mostrar(mensajes, desde):
    for m in mensajes[desde:]:
        if m.get("type") == "ai":
            for llamada in m.get("tool_calls") or []:
                args = llamada.get("args", {})
                extra = (f" → {args.get('subagent_type')}" if llamada["name"] == "task"
                         else f" → {args.get('file_path')}" if llamada["name"] in ("write_file", "edit_file") else "")
                print(f"{MAR}  · {NOMBRES.get(llamada['name'], llamada['name'])}{extra}{FIN}")
                if llamada["name"] == "task" and args.get("subagent_type") == "millas":
                    print(f"{GRIS}    Si entra a LifeMiles, lo verás en la ventana de Chrome del agente. Tarda unos minutos.{FIN}")
                    _ventana_al_frente()
            if m.get("tool_calls") and m.get("type") == "ai" and llamada.get("name") == "write_todos":
                for t in llamada["args"].get("todos", []):
                    print(f"{GRIS}      {'●' if t['status'] == 'completed' else '◐' if t['status'] == 'in_progress' else '○'} {t['content']}{FIN}")
            texto = _texto(m.get("content")).strip()
            if texto and not m.get("tool_calls"):
                print(f"\n{NEGRITA}Agente:{FIN} {texto}\n")
        elif m.get("type") == "tool":
            print(f"{GRIS}    listo: {NOMBRES.get(m.get('name'), m.get('name'))}{FIN}")
    return len(mensajes)


def _esperar(cliente, hilo, vistos):
    while True:
        info = cliente.threads.get(hilo)
        estado = cliente.threads.get_state(hilo)
        vistos = _mostrar((estado.get("values") or {}).get("messages", []), vistos)
        if info["status"] == "interrupted":
            pedidos = [a for t in estado.get("tasks", []) for i in t.get("interrupts", [])
                       for a in (i.get("value") or {}).get("action_requests", [])]
            nombres = ", ".join(NOMBRES.get(a["name"], a["name"]) for a in pedidos) or "una acción"
            respuesta = input(f"{NARANJA}{NEGRITA}El agente pide permiso para: {nombres}. ¿Apruebas? (s/n) {FIN}").strip().lower()
            aprobar = respuesta.startswith("s")
            decision = {"type": "approve"} if aprobar else {"type": "reject", "message": "La persona no lo aprobó."}
            # Sin la marca de `permisos.py`: vale la del pedido que se detuvo, y la respuesta cae en lo que se preguntó.
            cliente.runs.create(hilo, "finanzas", command={"resume": {"decisions": [decision] * max(1, len(pedidos))}})
            time.sleep(1)
            continue
        if info["status"] == "error":
            fallo = info.get("error") or {}
            tipo, detalle = (fallo.get("error", ""), str(fallo.get("message") or "")) if isinstance(fallo, dict) else ("", str(fallo))
            print(f"\n{NARANJA}{NEGRITA}El agente se detuvo por un fallo del programa.{FIN} Lo ya hecho quedó guardado. Escribe «salir» y empieza otra "
                  f"conversación.\n{GRIS}  {tipo}: {(detalle.splitlines() or ['sin detalle'])[0][:160]}{FIN}\n")
            return vistos
        if info["status"] != "busy":
            return vistos
        time.sleep(1.5)


def main():
    cliente = get_sync_client(url=SERVIDOR)
    pedido = " ".join(sys.argv[1:]).strip()
    hilo = cliente.threads.create(metadata={"titulo": (pedido or "Conversación en la terminal")[:60]})["thread_id"]
    vistos = 0
    print(f"{NEGRITA}Agente de Finanzas{FIN} {GRIS}(escribe «salir» para terminar; esta conversación también se ve en el panel){FIN}\n")
    while True:
        if not pedido:
            pedido = input(f"{NEGRITA}Tú:{FIN} ").strip()
        else:
            print(f"{NEGRITA}Tú:{FIN} {pedido}")
        if pedido.lower() in ("salir", "chao", "exit"):
            return
        if pedido:
            cliente.runs.create(hilo, "finanzas", input={"messages": [{"role": "user", "content": pedido}]}, config=DE_UNA_PERSONA)
            time.sleep(1)
            vistos = _esperar(cliente, hilo, vistos)
        pedido = ""


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print()
