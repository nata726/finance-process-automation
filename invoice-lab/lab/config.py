import os
from dataclasses import dataclass
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
LAB_TOKEN = "lab-only-not-a-real-secret"
ORG = "INFLIGHT-DEMO"
ACCOUNT = "daniel-demo"
ACTIVE_EXECUTOR = "playwright"


def local_origin(url: str, allowed_hosts: set[str]) -> str:
    p = urlsplit(url)
    if (p.scheme != "http" or p.hostname not in allowed_hosts or p.username
            or p.password or p.query or p.fragment or p.path not in ("", "/")):
        raise ValueError("Solo se permiten los servicios HTTP locales del laboratorio")
    # Accessing port also rejects malformed ports.
    if not p.port or p.port < 1024:
        raise ValueError("Se requiere un puerto local explícito >= 1024")
    return url.rstrip("/")


@dataclass(frozen=True)
class Settings:
    data: Path
    portal: str
    skyvern: str
    skyvern_enabled: bool = False
    skyvern_key: str = ""
    browser_channel: str = "chrome"
    timeout: int = 120

    @classmethod
    def load(cls):
        # Do not inherit external tracing from another project.
        os.environ["LANGSMITH_TRACING"] = "false"
        os.environ["LANGCHAIN_TRACING_V2"] = "false"
        s = cls(
            data=Path(os.getenv("LAB_DATA_DIR", str(ROOT / "data"))).resolve(),
            portal=local_origin(os.getenv("LAB_PORTAL_URL", "http://127.0.0.1:8765"),
                                {"127.0.0.1", "localhost", "portal", "host.docker.internal"}),
            # Legacy adapter settings remain for historical contract tests only.
            # Environment variables cannot enable another executor in the pilot.
            skyvern="http://127.0.0.1:8000",
            browser_channel=os.getenv("LAB_BROWSER_CHANNEL", "chrome"),
            timeout=min(600, max(30, int(os.getenv("LAB_TIMEOUT_SECONDS", "120")))),
        )
        s.data.mkdir(parents=True, exist_ok=True, mode=0o700)
        return s
