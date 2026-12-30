"""Conversar con el agente desde la terminal: cada paso, las pausas para aprobar y la respuesta.

Uso: uv run python conversar.py ["primer pedido"]     Salir: escribe «salir» o Ctrl+C.
Usa el mismo servidor local que el panel (127.0.0.1:2024); las conversaciones se ven también en el panel.
"""

import os
import subprocess
import sys
import time

from langgraph_sdk.client import get_sync_client

SERVIDOR = os.environ.get("AGENTE_SERVIDOR", "http://127.0.0.1:2024")
NOMBRES = {"ver_reportes": "mira cómo va cada reporte", "preparar_reporte": "prepara el reporte",
           "ver_corrida": "mira cómo quedó el reporte", "decidir_reporte": "anota tu decisión sobre el reporte",
           "estado_finanzas": "consulta el estado del servicio", "listar_trabajos": "lista los trabajos",
           "ver_trabajo": "mira un trabajo", "revisar_millas": "revisa las millas en LifeMiles",
           "avisar_sesion_lista": "avisa que la sesión está lista", "movimientos_millas": "lee los movimientos guardados",
           "task": "delega en un subagente", "write_todos": "escribe su plan", "write_file": "escribe en su memoria",
           "edit_file": "edita su memoria", "read_file": "lee un archivo", "ls": "mira sus archivos"}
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
            if aprobar and any(a["name"] == "revisar_millas" for a in pedidos):
                print(f"{GRIS}  Mira la ventana de Chrome del agente: ahí abre LifeMiles. Tarda unos minutos.{FIN}")
                _ventana_al_frente()
            cliente.runs.create(hilo, "finanzas", command={"resume": {"decisions": [decision]}})
            time.sleep(1)
            continue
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
            cliente.runs.create(hilo, "finanzas", input={"messages": [{"role": "user", "content": pedido}]})
            time.sleep(1)
            vistos = _esperar(cliente, hilo, vistos)
        pedido = ""


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print()
