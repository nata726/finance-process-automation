"""Create a readable report from actual observations, with a reproducibility manifest."""
import hashlib
import html
import importlib.metadata
import json
import subprocess
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ARTIFACTS = ROOT / "artifacts"
ARTIFACTS.mkdir(exist_ok=True)
labels = {"completed": "Factura verificada", "pending_document": "Factura pendiente", "needs_input": "Intervención necesaria",
          "needs_review": "Revisar ejecución", "blocked": "Sin configuración", "rejected": "Resultado rechazado", "failed": "Falló"}


def read_results(file):
    if not file.exists():
        return []
    data = json.loads(file.read_text())
    return data.get("results", [])


playwright_results = read_results(ARTIFACTS / "playwright-results.json")
skyvern_results = read_results(ARTIFACTS / "n8n-skyvern-diagnostic-results.json")
if not skyvern_results:
    skyvern_results = read_results(ARTIFACTS / "skyvern-results.json")
# Keep all targeted checks, including failures. Never select only a successful attempt.
targeted = {case: read_results(ARTIFACTS / f"skyvern-{case}-results.json") for case in ("T01", "T04")}
skyvern_results = ([*(targeted["T01"] or [r for r in skyvern_results if r["case_id"] == "T01"]),
                   *[r for r in skyvern_results if r["case_id"] == "T03"],
                   *(targeted["T04"] or [r for r in skyvern_results if r["case_id"] == "T04"]),
                   *[r for r in skyvern_results if r["case_id"] == "T05"]])
n8n_results = read_results(ARTIFACTS / "n8n-results.json")

# Add portal observations to old reports created before this diagnostic field was introduced.
# Do not change their status, verdict, document or duration.
import sys
sys.path.insert(0, str(ROOT))
from lab.audit import Audit
audit = Audit(ROOT / "data")
for item in playwright_results + skyvern_results + n8n_results:
    if item.get("executor_ran") and not item.get("portal_audit"):
        item["portal_audit"] = audit.summary(item["run_id"], item["case_id"])

historical_metadata = {}
historical_environment = ARTIFACTS / "environment-before-playwright.json"
if historical_environment.exists():
    historical_metadata = json.loads(historical_environment.read_text())

metadata = {
    "created_at": datetime.now(timezone.utc).isoformat(),
    "python_dependencies": {n: importlib.metadata.version(n) for n in ["langgraph", "playwright", "fastapi", "pypdf"]},
    "selected_executor": "playwright",
    "skyvern_status": "historical_only",
    "n8n": json.loads((ROOT / ".cache/n8n/node_modules/n8n/package.json").read_text())["version"],
    "model_required": False,
    "browser": subprocess.check_output(["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", "--version"], text=True).strip(),
    "files_sha256": {str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest() for p in
        [*sorted((ROOT / "lab").glob("*.py")), ROOT / "knowledge/procedure.json",
         ROOT / "uv.lock", *sorted((ROOT / "n8n").glob("*.json"))]},
}
(ARTIFACTS / "environment.json").write_text(json.dumps(metadata, indent=2, ensure_ascii=False) + "\n")
summary = {"environment": metadata, "playwright": playwright_results, "skyvern_historical": skyvern_results, "n8n": n8n_results}
(ARTIFACTS / "validation-summary.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False) + "\n")


def e(value):
    return html.escape(str(value))


def table(results):
    if not results:
        return "<p>Esta serie aún no está registrada.</p>"
    rows = []
    for r in results:
        audit = r.get("portal_audit") or {}
        passed = r.get("case_verdict") == "pass"
        rows.append(f"<tr><td>{e(r['case_id'])}</td><td>{e(labels.get(r['status'], r['status']))}</td>"
                    f"<td class={'pass' if passed else 'review'}>{'Aprobado' if passed else 'Revisar'}</td>"
                    f"<td>{e(r.get('elapsed_seconds', '—'))} s</td>"
                    f"<td>{e(audit.get('login_posts', '—'))}</td>"
                    f"<td>{e(audit.get('invoice_downloads', '—'))}</td>"
                    f"<td>{e(audit.get('receipt_downloads', '—'))}</td>"
                    f"<td>{'Sí' if r.get('deduplicated') else 'No'}</td></tr>")
    passed = sum(r.get("case_verdict") == "pass" for r in results)
    return (f"<p><strong>{passed} de {len(results)} pruebas aprobadas.</strong></p><div class=scroll><table>"
            "<thead><tr><th>Caso</th><th>Resultado</th><th>Veredicto</th><th>Duración</th><th>Logins</th>"
            "<th>Facturas descargadas</th><th>Comprobantes descargados</th><th>Duplicado evitado</th></tr></thead><tbody>" + "".join(rows) + "</tbody></table></div>")


doc = f"""<!doctype html><html lang="es"><meta charset="utf-8"><meta name="viewport" content="width=device-width">
<title>Resultados del laboratorio Inflight</title><style>
body{{font:16px/1.55 system-ui;color:#15384d;background:#f3f6f7;max-width:1120px;margin:48px auto;padding:0 24px}}
header,section{{background:white;border-radius:16px;padding:28px;margin:20px 0}}h1{{font-size:30px;margin:8px 0}}
h2{{font-size:22px}}.tag{{color:#526573;font-size:13px;letter-spacing:.08em;text-transform:uppercase}}
table{{border-collapse:collapse;width:100%;font-size:14px}}th,td{{padding:13px 10px;border-bottom:1px solid #dbe3e7;text-align:left}}
th{{background:#edf3f5}}.pass{{color:#006b46;font-weight:650}}.review{{color:#9b5200;font-weight:650}}.scroll{{overflow-x:auto}}
code{{background:#edf3f5;padding:3px 6px;border-radius:4px}}a{{color:#006a70}}
@media print{{body{{background:white;margin:0}}section,header{{padding:10px}}table{{font-size:11px}}}}
</style><header><div class=tag>Inflight · Etapa 1 · Datos ficticios</div><h1>Resultados del laboratorio de facturas</h1>
<p>Ejecutor elegido: <strong>Playwright</strong>. Recorrido: n8n → LangGraph → Playwright → portal ficticio → validación → informe.</p>
<p>Fecha de exportación: {e(metadata['created_at'])}. Cada fila corresponde a una ejecución real registrada.</p></header>
<section><h2>Playwright</h2>{table(playwright_results)}</section>
<section><h2>Historial de Skyvern — fuera del piloto activo</h2>{table(skyvern_results)}
<p>Configuración histórica: Skyvern {e(historical_metadata.get('skyvern', 'versión en los registros originales'))}, motor skyvern-1.0 y Qwen3-VL 2B Instruct.
Las filas reúnen las comprobaciones por caso de varias revisiones del laboratorio, incluidos sus fallos.
No constituyen una serie con una versión congelada; cada ejecución conserva su huella del harness en los datos.
Los resultados describen esta combinación y este portal; no permiten concluir el rendimiento de Skyvern con otros modelos.</p></section>
<section><h2>Flujo de n8n con Playwright</h2>{table(n8n_results)}
<p>T03 y T05 aprueban cuando el sistema identifica que falta la factura o que requiere intervención.
La duración corresponde al conductor; no incluye la cola ni las esperas de consulta de n8n.</p></section>
<section><h2>Controles y evidencia</h2><p>El portal registra independientemente cada login y descarga.
El verificador comprueba identidad, reserva, importe, moneda, periodo e integridad del PDF.
Los duplicados se contabilizan por motor y cuenta ficticia.</p>
<p>Playwright utiliza un contexto aislado de Chrome. Su control de navegación se ensayó contra un segundo servidor local:
<a href="network-guard-results.json">resultado de la restricción de origen</a>.</p>
<p>Después de observar descargas de comprobantes en T03, se añadió el bloqueo de ese documento en ambos navegadores.
La prueba independiente del control verifica ese bloqueo. Las filas históricas conservan las observaciones de sus respectivas revisiones.</p>
<p>Playwright es la elección para continuar el piloto. Estas pruebas tienen una muestra pequeña y no certifican todavía una operación de producción.
Los informes quedan locales; no se han enviado a ningún servicio externo.</p>
<p><a href="validation-summary.json">Datos de todas las pruebas</a> · <a href="environment.json">Versiones y huellas del código</a> ·
<a href="http://127.0.0.1:8766">Abrir laboratorio</a></p></section></html>"""
(ARTIFACTS / "resumen.html").write_text(doc)
print("Informe: " + str(ARTIFACTS / "resumen.html"))
