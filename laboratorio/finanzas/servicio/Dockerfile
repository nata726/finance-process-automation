# El agente en un contenedor. Se construye desde laboratorio/finanzas: ver compose.yaml.
FROM python:3.13-slim

COPY --from=ghcr.io/astral-sh/uv:0.12 /uv /bin/uv
RUN apt-get update && apt-get install -y --no-install-recommends tzdata && rm -rf /var/lib/apt/lists/*

WORKDIR /app
ENV UV_COMPILE_BYTECODE=1 UV_LINK_MODE=copy PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
COPY pyproject.toml uv.lock ./
RUN uv sync --frozen --no-dev --no-install-project

COPY comun comun
COPY procesos procesos
COPY datos datos
COPY servicio servicio

RUN useradd --create-home agente && mkdir /datos && chown agente /datos
USER agente
ENV AGENTE_DATOS=/datos AGENTE_HOST=0.0.0.0 AGENTE_PUERTO=8780
EXPOSE 8780
HEALTHCHECK --interval=30s --timeout=5s CMD ["/app/.venv/bin/python", "-c", "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8780/salud')"]
CMD ["/app/.venv/bin/python", "-m", "servicio"]
