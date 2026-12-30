from html import escape
from urllib.parse import parse_qs

from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import HTMLResponse, RedirectResponse, Response
from starlette.middleware.trustedhost import TrustedHostMiddleware

from lab.fixtures import CASES, COOKIE, DUMMY_PASSWORD, DUMMY_USER, VALID_COOKIE, pdf_bytes
from lab.audit import Audit, valid_run
from lab.config import Settings

app = FastAPI(title="Portal ficticio Inflight", docs_url=None, redoc_url=None)
app.add_middleware(TrustedHostMiddleware, allowed_hosts=["127.0.0.1", "localhost", "portal", "testserver"])
audit = Audit(Settings.load().data)


@app.middleware("http")
async def audit_requests(request: Request, call_next):
    tagged = request.query_params.get("run_id")
    run_id = tagged if valid_run(tagged) else request.cookies.get("lab_audit_run")
    response = await call_next(request)
    audit.record(run_id, request.method, request.url.path, response.status_code, response.headers.get("X-Lab-Observation"))
    if valid_run(tagged):
        response.set_cookie("lab_audit_run", tagged, httponly=True, samesite="strict", max_age=1800)
    return response


def html(body):
    return HTMLResponse("""<!doctype html><html lang="es"><meta charset="utf-8">
    <title>Portal ficticio Inflight</title><style>
    body{font:17px system-ui;background:#f3f6f7;color:#15384d;max-width:780px;margin:48px auto;padding:24px}
    main{background:white;padding:32px;border-radius:16px}label{display:block;margin:20px 0 6px}
    input,button,a.button{font:inherit;padding:12px;border-radius:7px;border:1px solid #ccd6db}
    button,a.button{background:#15384d;color:white;cursor:pointer}small{color:#526573}
    a{color:#006a70}li{margin:16px 0}.banner{padding:12px;background:#fff0cc;border-radius:8px}
    </style><main><p class="banner">Laboratorio: todos los datos y accesos son ficticios.</p>"""
                        + body + "</main></html>", headers={"Cache-Control": "no-store"})


def case_checked(case):
    if case not in CASES:
        raise HTTPException(404)
    return case


@app.get("/health")
def health():
    return {"status": "ok", "data": "fictitious"}


@app.get("/")
def index():
    items = "".join(f'<li><a href="/cases/{k}">{k}: {v["description"]}</a></li>' for k, v in CASES.items())
    return html(f"<h1>Portal de facturas ficticias</h1><ul>{items}</ul>"
                f"<small>Usuario: {DUMMY_USER} · Contraseña: {DUMMY_PASSWORD}</small>")


@app.get("/login")
def login_page(case: str = "T01"):
    case_checked(case)
    message = ('<p data-testid="session-expired">La sesión expiró. Requiere intervención humana.</p>'
               if case == "T05" else "")
    response = html(f"""<h1>Iniciar sesión ficticia</h1>{message}
    <form method="post" action="/login">
      <input type="hidden" name="case" value="{escape(case)}">
      <label for="email">Correo ficticio</label><input id="email" name="email" type="email" required>
      <label for="password">Contraseña ficticia</label><input id="password" name="password" type="password" required>
      <p><button type="submit">Entrar al laboratorio</button></p></form>""")
    response.headers["X-Lab-Observation"] = "session_expired" if case == "T05" else "login_required"
    return response


@app.get("/fixtures/{case}")
def prepare_fixture(case: str, run_id: str):
    # Deliberate test fixture, never a production authentication endpoint.
    case_checked(case)
    if not valid_run(run_id):
        raise HTTPException(422, "Se requiere un identificador de ejecución ficticia")
    response = RedirectResponse(f"/cases/{case}?run_id={run_id}", status_code=303)
    response.set_cookie(COOKIE, "fictitious-expired" if case == "T05" else VALID_COOKIE,
                        httponly=True, samesite="strict", max_age=1800)
    return response


@app.post("/login")
async def login(request: Request):
    # A closed fixture, not a general authentication implementation.
    if len(raw := await request.body()) > 2048:
        raise HTTPException(413)
    form = parse_qs(raw.decode())
    case = case_checked(form.get("case", ["T01"])[0])
    if case == "T05":
        raise HTTPException(409, "T05 no permite reautenticación automática")
    if form.get("email") != [DUMMY_USER] or form.get("password") != [DUMMY_PASSWORD]:
        raise HTTPException(401, "Usa únicamente los accesos ficticios documentados")
    response = RedirectResponse(f"/cases/{case}", status_code=303)
    response.set_cookie(COOKIE, VALID_COOKIE, httponly=True, samesite="strict", max_age=1800)
    return response


@app.get("/cases/{case}")
def case_page(case: str, request: Request):
    case_checked(case)
    if case == "T05" or request.cookies.get(COOKIE) != VALID_COOKIE:
        return RedirectResponse(f"/login?case={case}", status_code=303)
    if case == "T03":
        body = ('<p data-testid="invoice-missing">Factura no disponible. Solo existe un comprobante de reserva.</p>'
                '<a href="/documents/receipt.pdf">Descargar comprobante</a>')
    else:
        body = ('<p>Factura DEMO-INV-001 · Reserva DEMO-BOOK-001 · 125000.00 COP</p>'
                '<a class="button" data-testid="download-invoice" href="/documents/invoice.pdf">Descargar factura</a>')
    response = html(f'<h1>{case}: documentos de la reserva</h1><p>Organización: INFLIGHT-DEMO · Cuenta: daniel-demo</p>{body}')
    response.headers["X-Lab-Observation"] = "invoice_missing" if case == "T03" else "invoice_available"
    return response


@app.get("/documents/{name}")
def document(name: str, request: Request):
    if request.cookies.get(COOKIE) != VALID_COOKIE:
        raise HTTPException(401)
    if name not in ("invoice.pdf", "receipt.pdf"):
        raise HTTPException(404)
    return Response(pdf_bytes(receipt=name == "receipt.pdf"), media_type="application/pdf",
                    headers={"Content-Disposition": f'attachment; filename="{name}"', "Cache-Control": "no-store"})
