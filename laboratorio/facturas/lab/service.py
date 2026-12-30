import asyncio
import fcntl
import json
from contextlib import asynccontextmanager, suppress
from typing import Literal

from fastapi import Depends, FastAPI, Header, HTTPException, Request
from fastapi.responses import FileResponse, HTMLResponse, PlainTextResponse
from langgraph.checkpoint.sqlite.aio import AsyncSqliteSaver
from pydantic import BaseModel, ConfigDict, Field
from starlette.middleware.trustedhost import TrustedHostMiddleware

from lab.config import ACTIVE_EXECUTOR, LAB_TOKEN, Settings
from lab.fixtures import CASES, INVOICE
from lab.graph import build_graph
from lab.store import Store

settings = Settings.load()
store = Store(settings.data)


async def worker(graph):
    while True:
        job = store.claim()
        if not job:
            await asyncio.sleep(0.3)
            continue
        try:
            await graph.ainvoke({"run_id": job["run_id"], "case_id": job["request"]["case_id"],
                                 "executor": job["request"]["executor"]},
                                config={"configurable": {"thread_id": job["run_id"]}})
        except asyncio.CancelledError:
            raise
        except Exception as error:
            store.event(job["run_id"], "worker_error", type(error).__name__)
            if store.get(job["run_id"])["status"] == "running":
                store.finish(job["run_id"], {"status": "needs_review", "reason": "worker_error",
                                           "error_type": type(error).__name__})


@asynccontextmanager
async def lifespan(app):
    # This lab intentionally runs ONE worker. A second API process fails closed.
    with (settings.data / "worker.lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        store.recover()
        async with AsyncSqliteSaver.from_conn_string(str(settings.data / "checkpoints.sqlite")) as saver:
            graph = build_graph(settings, store, saver)
            task = asyncio.create_task(worker(graph))
            yield
            task.cancel()
            with suppress(asyncio.CancelledError):
                await task


app = FastAPI(title="Inflight invoice lab", lifespan=lifespan)
app.add_middleware(TrustedHostMiddleware, allowed_hosts=["localhost", "127.0.0.1", "api", "testserver"])


def auth(authorization: str = Header(default="")):
    if authorization != f"Bearer {LAB_TOKEN}":
        raise HTTPException(401, "Se requiere el token ficticio del laboratorio")


class RunRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    case_id: Literal["T01", "T03", "T04", "T05"]
    executor: Literal["playwright"] = ACTIVE_EXECUTOR
    idempotency_key: str = Field(min_length=4, max_length=160, pattern=r"^[a-zA-Z0-9_.:-]+$")


@app.get("/health")
def health():
    return {"status": "ok", "mode": "fictitious_only", "executor": ACTIVE_EXECUTOR,
            "worker": "single_local", "portal_url": settings.portal}


@app.get("/lab/scenarios", dependencies=[Depends(auth)])
def scenarios():
    return CASES


@app.post("/lab/runs", status_code=202, dependencies=[Depends(auth)])
def create_run(body: RunRequest):
    try:
        job, created = store.create(body.model_dump())
    except ValueError as error:
        raise HTTPException(409, str(error)) from error
    return {"run_id": job["run_id"], "status": job["status"], "created": created,
            "status_path": f"/lab/runs/{job['run_id']}"}


def get_job(run_id):
    job = store.get(run_id)
    if not job:
        raise HTTPException(404)
    return job


@app.get("/lab/runs", dependencies=[Depends(auth)])
def runs():
    return store.recent()


@app.get("/lab/runs/{run_id}", dependencies=[Depends(auth)])
def get_run(run_id: str):
    return {**get_job(run_id), "events": store.events(run_id)}


@app.get("/lab/runs/{run_id}/report", dependencies=[Depends(auth)])
def report(run_id: str, format: Literal["json", "text"] = "json"):
    job = get_job(run_id)
    if job["status"] in {"queued", "running"}:
        raise HTTPException(409, "La ejecución aún no ha terminado")
    result = job["result"] or {}
    if format == "json":
        return result
    text = (f"Informe ficticio Inflight\n\nCaso: {job['request']['case_id']}\n"
            f"Motor: {job['request']['executor']}\nEstado: {job['status']}\n"
            f"Validación del caso: {result.get('case_verdict', 'needs_review')}\n"
            f"Motivo: {result.get('reason')}\n"
            f"Documento duplicado evitado: {result.get('deduplicated', False)}\n"
            f"Documentos canónicos del motor: {result.get('document_count')}\n"
            f"Duración: {result.get('elapsed_seconds')} segundos\n\n"
            "Este informe usa solo datos ficticios. No se ha enviado a ningún servicio externo.\n")
    return PlainTextResponse(text)


@app.get("/lab/documents/{executor}/{document_id}", dependencies=[Depends(auth)])
def download(executor: Literal["playwright", "skyvern"], document_id: str):
    if document_id != INVOICE["document_id"]:
        raise HTTPException(404)
    doc = store.existing(executor, document_id)
    if not doc:
        raise HTTPException(404)
    return FileResponse(doc["path"], media_type="application/pdf", filename=f"{document_id}.pdf")


@app.get("/", response_class=HTMLResponse)
def index():
    return """<!doctype html><html lang="es"><meta charset="utf-8"><title>Laboratorio Inflight</title>
    <style>body{font:17px system-ui;color:#15384d;background:#f3f6f7;max-width:880px;margin:40px auto;padding:24px}
    button,select{padding:12px;font:inherit;margin:8px 8px 8px 0}button{cursor:pointer}
    pre{background:white;padding:20px;white-space:pre-wrap;border-radius:12px}a{color:#006a70}</style>
    <h1>Laboratorio de facturas</h1><p>Datos y accesos ficticios. No se conectan cuentas reales.</p>
    <p><a href="http://127.0.0.1:8765" target="_blank">Abrir portal ficticio</a> ·
    <a href="http://127.0.0.1:5678" target="_blank">Abrir n8n local</a></p>
    <label>Caso <select id="case"><option>T01</option><option>T03</option><option>T04</option><option>T05</option></select></label>
    <p>Ejecutor del piloto: <strong>Playwright</strong></p>
    <button id="run">Ejecutar caso</button><p id="state">Listo para probar con Playwright.</p>
    <p id="summary">Primero T01; luego T03, T04 y T05.</p>
    <details><summary>Ver datos de la ejecución</summary><pre id="output">Aún no hay resultados.</pre></details>
    <script>
    const headers={'Content-Type':'application/json','Authorization':'Bearer lab-only-not-a-real-secret'};
    document.querySelector('#run').onclick=async()=>{
      const button=document.querySelector('#run'); button.disabled=true;
      try {
        const r=await fetch('/lab/runs',{method:'POST',headers,body:JSON.stringify({
          case_id:document.querySelector('#case').value,executor:'playwright',
          idempotency_key:'ui-'+crypto.randomUUID()})});
        if(!r.ok) throw new Error('No se pudo crear la ejecución');
        const job=await r.json();
        for(let n=0;n<310;n++){
          const response=await fetch(job.status_path,{headers}); if(!response.ok) throw new Error('No se pudo consultar');
          const data=await response.json(); document.querySelector('#state').textContent=data.status;
          document.querySelector('#output').textContent=JSON.stringify(data,null,2);
          if(!['queued','running'].includes(data.status)) {
            const labels={completed:'Factura verificada',pending_document:'Factura pendiente: solo hay comprobante',
              needs_input:'Sesión vencida: se necesita intervención',needs_review:'Se necesita revisar la ejecución',
              rejected:'El control de verificación rechazó el resultado',blocked:'Falta configurar el motor',failed:'La ejecución falló'};
            const result=data.result||{};
            document.querySelector('#summary').textContent=(labels[data.status]||data.status)+
              ' · Caso '+(result.case_verdict==='pass'?'aprobado':'no aprobado')+
              ' · Facturas guardadas: '+(result.document_count??0)+
              (result.deduplicated?' · Duplicado evitado':'');
            break;
          }
          await new Promise(resolve=>setTimeout(resolve,2000));
        }
      } catch(error) { document.querySelector('#state').textContent=error.message; }
      finally {button.disabled=false;}
    };
    </script></html>"""
