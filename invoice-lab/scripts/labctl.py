"""Start and stop only the processes owned by this local laboratory."""
import argparse
import json
import os
import shutil
import signal
import subprocess
import sys
import time
from pathlib import Path
from urllib.request import ProxyHandler, Request, build_opener

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from lab.config import Settings


def load_lab_env():
    file = ROOT / ".env"
    if not file.exists():
        return
    allowed = {"LAB_PORTAL_URL", "LAB_BROWSER_CHANNEL", "LAB_TIMEOUT_SECONDS", "LAB_NODE_BIN"}
    for raw in file.read_text().splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        key, sep, value = line.partition("=")
        if not sep or key not in allowed:
            raise ValueError(f"Variable no admitida en .env: {key}")
        os.environ[key] = value.strip()


def node_bin():
    if configured := os.getenv("LAB_NODE_BIN"):
        return configured
    bundled = Path.home() / ".cache/codex-runtimes/codex-primary-runtime/dependencies/node/bin/node"
    for candidate in [str(bundled), shutil.which("node")]:
        if not candidate or not Path(candidate).exists():
            continue
        major = subprocess.check_output([candidate, "--version"], text=True).strip().lstrip("v").split(".")[0]
        if major == "24":
            return candidate
    raise RuntimeError("n8n necesita Node 24 LTS. Configura LAB_NODE_BIN con su ruta.")


def n8n_env():
    return {**os.environ, "N8N_USER_FOLDER": str(ROOT / "data/n8n"),
            "N8N_ENCRYPTION_KEY": "fictitious-local-lab-encryption-key-0001",
            "N8N_LISTEN_ADDRESS": "127.0.0.1", "N8N_HOST": "localhost", "N8N_PORT": "5678",
            "N8N_SECURE_COOKIE": "false", "N8N_DIAGNOSTICS_ENABLED": "false",
            "N8N_VERSION_NOTIFICATIONS_ENABLED": "false", "N8N_TEMPLATES_ENABLED": "false",
            "N8N_PERSONALIZATION_ENABLED": "false", "GENERIC_TIMEZONE": "America/Bogota",
            "N8N_ENFORCE_SETTINGS_FILE_PERMISSIONS": "true"}


def n8n_command(*args):
    entry = ROOT / ".cache/n8n/node_modules/n8n/bin/n8n"
    if not entry.exists():
        raise RuntimeError("Falta instalar n8n; consulta el README.")
    return [node_bin(), str(entry), *args]


def alive(pid):
    try:
        os.kill(pid, 0)
        return True
    except ProcessLookupError:
        return False


def start(name, command, env):
    folder = ROOT / "data/processes"
    folder.mkdir(parents=True, exist_ok=True)
    pidfile = folder / f"{name}.pid"
    if pidfile.exists() and alive(int(pidfile.read_text())):
        print(f"{name}: ya está iniciado")
        return
    with (folder / f"{name}.log").open("a") as log:
        process = subprocess.Popen(command, cwd=ROOT, env=env, stdout=log, stderr=log, start_new_session=True)
    pidfile.write_text(str(process.pid))
    probes = {"portal": "http://127.0.0.1:8765/health", "api": "http://127.0.0.1:8766/health",
              "n8n": "http://127.0.0.1:5678/healthz", "ollama": "http://127.0.0.1:11434/api/version",
              "skyvern": "http://127.0.0.1:8000/api/v1/heartbeat"}
    opener = build_opener(ProxyHandler({}))
    for _ in range(90):
        if process.poll() is not None:
            raise RuntimeError(f"{name} no inició. Revisa {folder / (name + '.log')}")
        try:
            with opener.open(Request(probes[name]), timeout=1) as response:
                if response.status == 200:
                    break
        except OSError:
            pass
        time.sleep(0.5)
    else:
        raise RuntimeError(f"{name} sigue iniciando. Revisa su registro antes de ejecutar pruebas.")
    print(f"{name}: iniciado (PID {process.pid})")


def stop(names=None):
    folder = ROOT / "data/processes"
    for file in folder.glob("*.pid"):
        if names is not None and file.stem not in names:
            continue
        pid = int(file.read_text())
        if alive(pid):
            # Ensure a recycled PID cannot cause an unrelated process to be stopped.
            command = subprocess.check_output(["ps", "-p", str(pid), "-o", "command="], text=True)
            owned_ollama = file.stem == "ollama" and "/Ollama.app/Contents/Resources/ollama serve" in command
            if not owned_ollama and str(ROOT) not in command and "lab.portal:app" not in command and "lab.service:app" not in command:
                raise RuntimeError(f"PID {pid} no parece pertenecer al laboratorio; no se detuvo")
            os.killpg(pid, signal.SIGTERM)
            for _ in range(100):
                status = subprocess.run(["ps", "-p", str(pid), "-o", "stat="], capture_output=True, text=True).stdout.strip()
                if not status or status.startswith("Z"):
                    break
                time.sleep(0.1)
            else:
                raise RuntimeError(f"{file.stem} sigue deteniéndose; no se inicia otra instancia")
        file.unlink()
        print(f"{file.stem}: detenido")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("action", choices=["start", "stop", "status", "import-n8n", "run-n8n", "restart-core", "stop-experiments"])
    parser.add_argument("--n8n", action="store_true")
    parser.add_argument("--executor", choices=["playwright"], default="playwright")
    args = parser.parse_args()
    load_lab_env()
    settings = Settings.load()
    if args.action in {"start", "restart-core"}:
        if args.action == "restart-core":
            stop({"portal", "api"})
        env = {**os.environ, "LANGSMITH_TRACING": "false", "LANGCHAIN_TRACING_V2": "false"}
        start("portal", [sys.executable, "-m", "uvicorn", "lab.portal:app", "--host", "127.0.0.1", "--port", "8765"], env)
        start("api", [sys.executable, "-m", "uvicorn", "lab.service:app", "--host", "127.0.0.1", "--port", "8766"], env)
        if args.n8n:
            start("n8n", n8n_command("start"), n8n_env())
        print("Laboratorio: http://127.0.0.1:8766")
    elif args.action == "stop":
        stop()
    elif args.action == "stop-experiments":
        stop({"skyvern", "ollama"})
    elif args.action == "status":
        import httpx
        for name, port, path in [("portal", 8765, "/health"), ("api", 8766, "/health"),
                                 ("n8n", 5678, "/healthz")]:
            try:
                r = httpx.get(f"http://127.0.0.1:{port}{path}", timeout=2, trust_env=False)
                print(f"{name}: HTTP {r.status_code}")
            except httpx.RequestError:
                print(f"{name}: detenido")
    elif args.action == "import-n8n":
        subprocess.run(n8n_command("import:workflow", f"--input={ROOT / 'n8n/invoice-pilot.json'}"),
                       env=n8n_env(), check=True)
    else:
        # The CLI executes the imported workflow without creating any personal/cloud account.
        env = {**n8n_env(), "N8N_RUNNERS_BROKER_PORT": "5689"}
        subprocess.run(n8n_command("execute", "--id=InflightInvoiceLab01"), env=env, check=True)
