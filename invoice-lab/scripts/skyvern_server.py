"""Run the real Skyvern server with a local model and a browser network guard."""
import asyncio
import os
import sys
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data/skyvern"
DATA.mkdir(parents=True, exist_ok=True, mode=0o700)
os.chdir(DATA)

# Force a local provider; never inherit a cloud provider or tracing setting.
os.environ.update({
    "ENV": "local", "SKYVERN_ENV_FILE": str(DATA / ".env"), "SKYVERN_TELEMETRY": "false",
    "SKYVERN_BASE_URL": "http://127.0.0.1:8000",
    "DATABASE_STRING": f"sqlite+aiosqlite:///{DATA / 'skyvern.sqlite'}",
    "SECRET_KEY": "fictitious-only-skyvern-signing-key-0123456789abcdef0123456789abcdef",
    "ENABLE_OPENAI": "false", "ENABLE_ANTHROPIC": "false", "ENABLE_GEMINI": "false",
    "ENABLE_OPENAI_COMPATIBLE": "false", "ENABLE_OLLAMA": "true", "LLM_KEY": "OLLAMA",
    "SECONDARY_LLM_KEY": "", "OLLAMA_MODEL": "qwen3-vl:2b-instruct", "OLLAMA_SUPPORTS_VISION": "true",
    "OLLAMA_SERVER_URL": "http://127.0.0.1:11434", "BROWSER_TYPE": "chromium-headless",
    "CHROME_EXECUTABLE_PATH": "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "BROWSER_SESSION_BASE_PATH": str(DATA / "sessions"), "LOCAL_CREDENTIAL_VAULT_PATH": str(DATA / "vault"),
    "DOWNLOAD_PATH": str(DATA / "downloads"), "ARTIFACT_STORAGE_PATH": str(DATA / "artifacts"),
    "PLAYWRIGHT_BROWSERS_PATH": str(ROOT / ".cache/browsers"),
    "LOG_PATH": str(DATA / "logs"), "TEMP_PATH": str(DATA / "temp"),
    "VIDEO_PATH": str(DATA / "videos"), "HAR_PATH": str(DATA / "har"),
    "CODE_BLOCK_MODE": "disabled", "MAX_STEPS_PER_RUN": "12", "MAX_RETRIES_PER_STEP": "0",
    "ENABLE_URL_VALIDATION": "true", "ALLOWED_HOSTS": '["127.0.0.1"]',
    "ALLOWED_ORIGINS": '["http://127.0.0.1:8766"]',
    "BROWSER_DOWNLOAD_MAX_FILE_SIZE_BYTES": "2097152", "BROWSER_DOWNLOAD_MAX_FILES_PER_RUN": "1",
    "OTEL_ENABLED": "false", "LANGSMITH_TRACING": "false", "LANGCHAIN_TRACING_V2": "false",
    "ANONYMIZED_TELEMETRY": "false", "LITELLM_LOCAL_MODEL_COST_MAP": "true",
    "LLM_CONFIG_MAX_TOKENS": "1024", "BROWSER_ACTION_MAX_EXECUTION_SECONDS": "30",
})

from playwright.async_api import Browser, BrowserType

PORTAL_ORIGIN = ("http", "127.0.0.1", 8765)


def allowed(url):
    p = urlsplit(url)
    permitted_document = not p.path.startswith("/documents/") or p.path == "/documents/invoice.pdf"
    return ((p.scheme, p.hostname, p.port) == PORTAL_ORIGIN and not p.username and not p.password
            and permitted_document)


async def guard(context):
    async def route(request):
        if allowed(request.request.url):
            await request.continue_()
        else:
            await request.abort("blockedbyclient")

    await context.route("**/*", route)
    # The mock portal has no WebSocket endpoints. Block them all.
    await context.route_web_socket("**/*", lambda ws: ws.close())
    return context


original_new_context = Browser.new_context
original_persistent_context = BrowserType.launch_persistent_context


async def guarded_new_context(self, *args, **kwargs):
    kwargs["service_workers"] = "block"
    return await guard(await original_new_context(self, *args, **kwargs))


async def guarded_persistent_context(self, *args, **kwargs):
    kwargs["service_workers"] = "block"
    kwargs["channel"] = "chrome"
    kwargs["executable_path"] = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
    return await guard(await original_persistent_context(self, *args, **kwargs))


Browser.new_context = guarded_new_context
BrowserType.launch_persistent_context = guarded_persistent_context

# Official app factory. No changes to installed Skyvern source code.
import uvicorn

if __name__ == "__main__":
    from skyvern.webeye.actions.handler import ActionHandler
    original_handle_action = ActionHandler.handle_action
    action_counts = {}

    async def bounded_action(scraped_page, task, step, page, action, **kwargs):
        count = action_counts.get(task.task_id, 0) + 1
        action_counts[task.task_id] = count
        if count > 8:
            raise RuntimeError("LabActionBudgetExceeded: maximum 8 actions per run")
        async with asyncio.timeout(30):
            return await original_handle_action(scraped_page, task, step, page, action, **kwargs)

    ActionHandler.handle_action = staticmethod(bounded_action)
    uvicorn.run("skyvern.forge.api_app:create_api_app", factory=True, host="127.0.0.1", port=8000,
                access_log=False, loop="asyncio")
