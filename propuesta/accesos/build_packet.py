"""Build the review packet; it never logs in to providers or modifies the lab."""
import json
from pathlib import Path
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT, TA_CENTER
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas
from reportlab.platypus import Paragraph, Table, TableStyle

ROOT = Path(__file__).resolve().parents[2]
DATA = json.loads((Path(__file__).parent / "catalogo_plataformas.json").read_text())
OUT = ROOT / "output/pdf/mapa_plataformas_y_accesos_inflight.pdf"
OUT.parent.mkdir(parents=True, exist_ok=True)
pdfmetrics.registerFont(TTFont("ArialDoc", "/System/Library/Fonts/Supplemental/Arial.ttf"))
pdfmetrics.registerFont(TTFont("ArialDocBold", "/System/Library/Fonts/Supplemental/Arial Bold.ttf"))
pdfmetrics.registerFontFamily("ArialDoc", normal="ArialDoc", bold="ArialDocBold", italic="ArialDoc", boldItalic="ArialDocBold")

W, H = landscape(A4)
M = 32
CW = W - 2 * M
NAVY = colors.HexColor("#16394D")
TEAL = colors.HexColor("#076D72")
GRAY = colors.HexColor("#536570")
PALE = colors.HexColor("#F1F5F7")
BLUE = colors.HexColor("#E7F1FA")
AMBER = colors.HexColor("#FFF0CC")
AMBER_TEXT = colors.HexColor("#825100")
GREEN = colors.HexColor("#E4F3EB")
LINE = colors.HexColor("#CBD7DD")
C = canvas.Canvas(str(OUT), pagesize=(W, H))
C.setTitle("Inflight - Plataformas, administradores y accesos del piloto")
C.setAuthor("Propuesta de ingeniería para Daniel y Fabián")
C.setSubject("Mapa lógico, inventario y ficha de acceso. Sin credenciales ni cuentas autorizadas todavía.")


def paragraph(text, x, top, width, size=10, leading=None, color=NAVY, bold=False, align=TA_LEFT):
    style = ParagraphStyle("p", fontName="ArialDocBold" if bold else "ArialDoc", fontSize=size,
                           leading=leading or size * 1.32, textColor=color, alignment=align)
    p = Paragraph(text, style)
    _, height = p.wrap(width, H)
    p.drawOn(C, x, H - top - height)
    return height


def card(x, top, width, height, title, body="", fill=PALE, size=10.2, title_size=11.2):
    C.setFillColor(fill)
    C.setStrokeColor(LINE)
    C.roundRect(x, H-top-height, width, height, 9, fill=1, stroke=1)
    used = paragraph(title, x+12, top+10, width-24, title_size, bold=True)
    if body:
        used += 6 + paragraph(body, x+12, top+16+used, width-24, size)
    if used > height - 17:
        raise ValueError(f"Texto fuera de tarjeta: {title}: {used:.1f} > {height-17}")


def line(points, dotted=False, arrow=True, color=GRAY):
    C.setStrokeColor(color)
    C.setFillColor(color)
    C.setLineWidth(1.1)
    if dotted:
        C.setDash(3, 3)
    p = C.beginPath()
    p.moveTo(points[0][0], H-points[0][1])
    for x, y in points[1:]:
        p.lineTo(x, H-y)
    C.drawPath(p)
    C.setDash()
    if arrow:
        x0, t0 = points[-2]
        x1, t1 = points[-1]
        import math
        angle = math.atan2(-(t1-t0), x1-x0)
        x, y = x1, H-t1
        tip = C.beginPath()
        tip.moveTo(x, y)
        for a in (angle+2.65, angle-2.65):
            tip.lineTo(x+6*math.cos(a), y+6*math.sin(a))
        tip.close()
        C.drawPath(tip, fill=1, stroke=0)


def header(number, title, subtitle):
    C.setFillColor(NAVY)
    C.rect(0, H-28, W, 28, fill=1, stroke=0)
    paragraph("INFLIGHT  /  INGENIERÍA DEL PILOTO", M, 8, CW, 9, color=colors.white, bold=True)
    paragraph(title, M, 42, CW, 21, leading=25, bold=True)
    paragraph(subtitle, M, 76, CW, 10, color=GRAY)
    C.setStrokeColor(LINE)
    C.line(M, 29, W-M, 29)
    paragraph("Borrador para confirmar con Daniel y Fabián · 10 diciembre 2026 · No contiene secretos", M, H-23, CW-45, 7.5, color=GRAY)
    paragraph(f"{number} / 5", W-M-35, H-23, 35, 7.5, color=GRAY, align=TA_CENTER)


def source_link(label, url, x, top, width, size=8):
    h = paragraph(label, x, top, width, size, color=TEAL)
    C.linkURL(url, (x, H-top-h-2, x+width, H-top+2), relative=0, thickness=0)
    return h


# Page 1: operational map with evidence and unresolved ownership made visible.
header(1, "Plataformas, responsables y primer piloto", "Mapa de trabajo propuesto. La reunión menciona las fuentes; no identifica administradores ni concede acceso a sus cuentas.")
width = (CW-32)/3
xs = [M, M+width+16, M+2*(width+16)]
card(xs[0], 116, width, 71, "Daniel", "Muestra el proceso, entrega ejemplos y documenta el flujo Cowork mencionado.", BLUE)
card(xs[1], 116, width, 71, "Fabián", "Contacto ERP/MCP y seguridad. Administrador de proveedores: por confirmar.", BLUE, size=9.7)
card(xs[2], 116, width, 71, "Administrador por cuenta", "POR CONFIRMAR. Identificar también titular, responsable de MFA y suplente.", AMBER)
for x in xs:
    line([(x+width/2,187),(x+width/2,202),(W/2,202)], arrow=False)
line([(W/2,202),(W/2,215)])
card(W/2-166, 215, 332, 58, "Ficha por organización y cuenta", "URL, titular, rol, MFA, sesión, datos y destino.", BLUE, size=9.7)
line([(W/2,273),(W/2,280)], arrow=False)
line([(W/2,305),(W/2,312)])
paragraph("Solo avanzar tras confirmar cuenta, alcance y permiso", W/2-180, 283, 360, 8.7, color=AMBER_TEXT, align=TA_CENTER)
card(M, 315, 220, 78, "P0 · Laboratorio", "Playwright + LangGraph + n8n. Casos ficticios; login real todavía no validado.", GREEN)
card(278, 315, 252, 78, "P1 · Expedia candidata", "Una cuenta y una organización. Condicionado a acceso autorizado y soporte disponible.", AMBER)
card(556, 315, W-M-556, 78, "Resultado del piloto", "Documento clasificado y validado, metadatos, evidencia e informe local. Sin escribir en ERP.", BLUE)
line([(M+220,354),(278,354)])
line([(530,354),(556,354)])
line([(404,393),(404,414),(M+width/2,414),(M+width/2,432)], dotted=True)
line([(404,414),(xs[1]+width/2,414),(xs[1]+width/2,432)], dotted=True)
line([(404,414),(xs[2]+width/2,414),(xs[2]+width/2,432)], dotted=True)
card(xs[0],432,width,78,"P2 · Otros portales", "Uber, Lyft, Booking y Airbnb. Priorizar con volumen, cuentas y permisos confirmados.", PALE, size=9.5)
card(xs[1],432,width,78,"Paralelo · Reporting", "Excel / Google Sheets: inventario y cash flow, si Daniel autoriza archivos y reglas.", PALE, size=9.5)
card(xs[2],432,width,78,"Fases posteriores", "Gmail; programa «Advantage»; Plaid y Bancolombia. Alcances y permisos independientes.", PALE, size=9.5)
paragraph("P1/P2 es una propuesta para este piloto, no una prioridad acordada en la reunión. Si Expedia no es elegible, evaluar Uber for Business, siempre que exista una cuenta adecuada. Las líneas punteadas indican proyección.", M, 523, CW, 8.5, color=GRAY)
C.showPage()


# Page 2: platform register. Null ownership is an explicit finding, not an invented assignment.
header(2, "Inventario que debemos completar", "Todas las cuentas, organizaciones, URLs de login y administradores están por confirmar. Contacto de levantamiento no significa administrador.")
rows = [["Plataforma", "Información buscada", "Prioridad propuesta", "Administrador real", "Dato que debemos pedir / contacto"]]
specs = [
    ("ERP / MCP Inflight", "Gastos, transacciones y documentos", "Base P1", "POR CONFIRMAR\nContacto técnico: Fabián", "Fabián + Daniel: URL, tenant/organización, tools MCP, autenticación, permisos y destino. [M1]"),
    ("Expedia", "Soporte de reserva: tipo por verificar", "P1 candidata", "POR CONFIRMAR", "Daniel: flujo Cowork/MD, producto, titular, cuenta, MFA y ejemplo del documento que realmente obtiene. [M1]"),
    ("Uber", "Recibos de viajes y gastos", "P2", "POR CONFIRMAR", "¿Existe Uber for Business? Administrador, usuarios, cobertura de viajes e integración de gastos compatible. [M1, W2]"),
    ("Lyft", "Recibos, reportes y facturas elegibles", "P2", "POR CONFIRMAR", "¿Existe Lyft Business? Tipo de contrato, rol de billing y exportación. Algunas facturas exigen Org Admin/full access. [M1, W3]"),
    ("Booking", "Soportes de reservas autorizadas", "P2 si hay uso", "POR CONFIRMAR", "Confirmar uso, producto y URL: Booking.com, Business u otro portal. Identificar quién obtiene el documento. [M1]"),
    ("Airbnb", "Recibos y detalle de viajes", "P2", "POR CONFIRMAR", "¿Airbnb for Work o cuentas individuales? Titularidad, viajes visibles y rol de lectura. No modificar reservas. [M1]"),
    ("Plaid / «Play»", "Transacciones y referencia de cuenta", "Posterior", "POR CONFIRMAR", "Fabián: confirmar proveedor exacto y datos ya expuestos por ERP/MCP. Usar integración autorizada; no login bancario por UI. [M1]"),
    ("Bancolombia", "Movimientos y extractos", "Estudio aparte", "POR CONFIRMAR", "Fabián + titular: vía oficial/API/exportación, tipo de cuenta, consentimiento y periodicidad. Viabilidad no confirmada. [M1]"),
    ("«Advantage»", "Millas y puntos de la empresa", "Loyalty después", "POR CONFIRMAR", "Daniel: listado, nombre comercial exacto, identificador y titularidad. No asumir alianzas ni mezclar puntos personales. [M1]"),
    ("Excel / Sheets", "Inventario, cash flow y reporting", "Paralelo", "POR CONFIRMAR", "Daniel: propietario de archivos/carpetas, ubicación, versiones, reglas y ejemplo del informe correcto. [M1]"),
    ("Gmail / correo", "Mensajes y adjuntos autorizados", "Futuro explícito", "POR CONFIRMAR", "Titulares + administrador del dominio: buzones, consentimiento y scopes. Fuera del primer piloto por decisión de la usuaria. [M1]"),
]
body_style = ParagraphStyle("cell", fontName="ArialDoc", fontSize=8.15, leading=10.1, textColor=NAVY)
head_style = ParagraphStyle("head", parent=body_style, fontName="ArialDocBold", textColor=colors.white)
for row in specs:
    rows.append(list(row))
cells = []
for i,row in enumerate(rows):
    cells.append([Paragraph(escape(t).replace("\n", "<br/>"), head_style if i==0 else body_style) for t in row])
table = Table(cells, colWidths=[98,153,70,128,CW-449])
table.setStyle(TableStyle([
    ("BACKGROUND",(0,0),(-1,0),NAVY), ("BACKGROUND",(3,1),(3,-1),AMBER),
    ("ROWBACKGROUNDS",(0,1),(2,-1),[colors.white,PALE]),
    ("VALIGN",(0,0),(-1,-1),"TOP"), ("LEFTPADDING",(0,0),(-1,-1),7),
    ("RIGHTPADDING",(0,0),(-1,-1),7), ("TOPPADDING",(0,0),(-1,-1),5),
    ("BOTTOMPADDING",(0,0),(-1,-1),5), ("LINEBELOW",(0,0),(-1,-1),0.4,LINE),
]))
_,height=table.wrap(CW,H)
if height>405:
    raise ValueError(f"Inventario demasiado alto: {height}")
table.drawOn(C,M,H-113-height)
note_top=113+height+12
paragraph("M1: reunión, pp.19-23. Los nombres «Play/Plaid» y «Advantage» requieren validación del producto exacto. La prioridad de automatización aquí propuesta no sustituye el orden del ERP explicado en la reunión.", M,note_top,CW,8.5,color=GRAY)
paragraph("Una integración comercial disponible no acredita que la cuenta de Inflight sea elegible. Si el proveedor exige privilegios excesivos, revisar exportación supervisada o una alternativa; no otorgar admin al agente por comodidad.", M,note_top+30,CW,8.5,color=GRAY)
C.showPage()


# Page 3: readable state flow. It is explicitly a target, not a claim of deployed real login.
header(3, "Ingreso y continuidad sin esperas infinitas", "Diseño objetivo por implementar para cuentas reales. Hoy solo hay sesiones ficticias, una cuenta y un trabajador local.")
card(32,117,190,64,"1 · Alcance habilitado", "Cuenta, organización, permiso y plazo de trabajo confirmados.",BLUE,size=9.6)
card(255,117,249,64,"2 · Contexto aislado", "Cargar sesión cifrada; permitir solo portal y dominios SSO necesarios.",BLUE,size=9.6)
card(547,117,W-M-547,64,"3 · ¿Sesión válida?", "Verificar también cuenta, organización y permisos vigentes.",AMBER,size=9.6)
line([(222,149),(255,149)])
line([(504,149),(547,149)])
card(32,232,190,65,"4 · ¿Reto interactivo?", "MFA, CAPTCHA, consentimiento o bloqueo de la cuenta.",AMBER,size=9.6)
card(255,232,249,65,"5 · Renovar si está permitido", "Máximo un intento mediante flujo oficial; volver a comprobar identidad.",BLUE,size=9.6)
card(547,232,W-M-547,65,"6 · Extraer y validar", "Solo lectura y soporte permitido. No inventar una factura ausente.",GREEN,size=9.6)
line([(720,181),(720,232)])
paragraph("Sí",727,199,30,9,color=TEAL,bold=True)
line([(580,181),(580,207),(127,207),(127,232)])
paragraph("No",499,192,30,9,color=GRAY,bold=True)
line([(222,264),(255,264)])
paragraph("No",226,246,28,8.5,color=GRAY)
line([(504,264),(547,264)])
paragraph("Válida",507,246,43,8,color=TEAL)
card(32,352,190,65,"7 · needs_input", "Guardar estado, liberar trabajador y señalar quién debe intervenir.",AMBER,size=9.5)
card(255,352,249,65,"8 · Intervención humana", "Responsable MFA + suplente, por identificar. Reanudar explícitamente.",AMBER,size=9.5)
card(547,352,W-M-547,65,"9 · Informe y evidencia", "Guardar sin duplicados; indicar completed, pending_document o needs_review.",GREEN,size=9.5)
line([(127,297),(127,352)])
paragraph("Sí",136,316,25,9,color=AMBER_TEXT,bold=True)
line([(381,297),(381,324),(127,324)],arrow=False)
paragraph("Falló / no disponible",256,304,133,8,color=GRAY)
line([(222,385),(255,385)])
line([(678,297),(678,352)])
line([(381,352),(381,338),(525,338),(525,102),(381,102),(381,117)],dotted=True)
paragraph("Reanudación humana",385,102,139,7.4,color=GRAY)
card(32,445,242,78,"Presupuestos propuestos", "30 s por navegación; 120 s por cuenta; 2 reintentos de red solo en lecturas. Sin reintentos ciegos de contraseña.",PALE,size=9.1)
card(290,445,242,78,"Secretos fuera del agente", "storage_state es sensible: vault aprobado, cifrado, caducidad y separación por cuenta. No va en prompts, RAG ni logs.",PALE,size=9.1)
card(548,445,W-M-548,78,"La cola continúa", "La cuenta que requiere ayuda queda pendiente; otras cuentas pueden seguir. Multicuenta y recuperación explícita están por implementar.",PALE,size=9.1)
paragraph("La reutilización de estado depende del sitio: cookies/localStorage no resuelven todos los SSO ni sessionStorage. No se elude MFA. Si exige intervención en cada acceso, el caso seguirá supervisado o se elegirá otro portal. [W1]",M,533,CW,8.1,color=GRAY)
C.showPage()


# Page 4: actual fillable intake sheet. Empty values do not imply authorization.
header(4, "Ficha por plataforma y cuenta", "Para completar con Daniel, Fabián y el titular/administrador. Duplicar esta página por cuenta y organización.")
paragraph("No escribir contraseñas, tokens, cookies, semillas ni códigos MFA. Esta ficha pide metadatos y responsables; no concede por sí sola permisos de acceso.",M,99,CW,9.2,color=AMBER_TEXT,bold=True)
fields = [
    ("plataforma_producto_url", "Plataforma, producto y URL exacta"),
    ("cuenta_referencia", "Referencia de cuenta / identificador mascarado"),
    ("organizacion", "Organización y alcance empresarial o personal"),
    ("titular_autoriza", "Titular de los datos y quién autoriza el alcance"),
    ("administrador", "Administrador del proveedor: nombre y equipo"),
    ("rol_operador", "Operador actual y rol mínimo permitido"),
    ("responsable_mfa", "Responsable de resolver login / MFA"),
    ("suplente_mfa", "Suplente, disponibilidad y canal autorizado"),
    ("tipo_login_sso", "Login / SSO y dominios de red necesarios"),
    ("tipo_mfa", "Tipo de MFA / reto (solo el tipo; sin códigos)"),
    ("sesion_caducidad", "Caducidad observada y política de sesión"),
    ("renovacion_permitida", "Renovación oficial o reautorización permitida"),
    ("datos_periodo", "Datos, viajes / reservas y periodo autorizado"),
    ("documento_ejemplos", "Documento disponible y ejemplos anonimizados"),
    ("salida_retencion", "Destino del informe / soporte y retención"),
    ("ventana_sla", "Ventana de ejecución y plazo para responder incidentes"),
    ("integracion_permitida", "API / exportación / Playwright: vía autorizada"),
    ("aceptacion", "Criterio de aceptación y persona que valida"),
]
col_w=(CW-20)/2
for i,(name,label) in enumerate(fields):
    col=i%2; row=i//2; x=M+col*(col_w+20); top=130+row*43
    paragraph(label,x,top,col_w,9,bold=True)
    C.acroForm.textfield(name=name,tooltip=label,x=x,y=H-top-36,width=col_w,height=21,
                         value="",fontName="Helvetica",fontSize=9,textColor=NAVY,
                         borderColor=LINE,fillColor=colors.HexColor("#FAFCFD"),
                         borderStyle="solid",borderWidth=0.6,forceBorder=True,maxlen=220)
paragraph("Entrega mínima para definir P1: cuenta y URL; titular/admin; rol; MFA y suplente; flujo actual o MD de Cowork; documento real disponible; destino y aceptación. Compartir secretos únicamente por el mecanismo seguro que defina Fabián.",M,530,CW,8.5,color=GRAY)
C.showPage()


# Page 5: stages, gates and sources. No invented deadline or access owner.
header(5, "Proyección y condiciones para avanzar", "Las etapas están propuestas para revisión. El calendario y el orden entre proveedores dependen de acceso, valor y disponibilidad del equipo.")
stages=[
    ("E0 · Hecho en laboratorio", "Playwright + n8n + LangGraph; cuatro casos y repetición de T04. No acredita login real, operación multicuenta ni permisos de Inflight.",GREEN),
    ("E1 · Levantamiento actual", "Completar la ficha, observar a Daniel y obtener su MD de Cowork. Identificar administrador, titular y suplente. Gate: cuenta y alcance verificables.",BLUE),
    ("E2 · Piloto supervisado", "Una organización, una cuenta y un periodo; lectura y descarga. Expedia es candidata, no selección cerrada. Gate: soporte aceptado, cero cruces de cuenta y cero duplicados.",AMBER),
    ("E3 · Ejecución programada", "Después de validar sesión, revocación, MFA, timeouts y reanudación. Worker disponible, cola por cuenta, alertas y responsable. No depende de que Daniel converse con Claude.",BLUE),
    ("E4 · Extensión gradual", "Priorizar Uber/Lyft/Booking/Airbnb; consultar informes por MCP en Claude; RAG de procedimientos aprobados. Correo, bancos y loyalty requieren alcance independiente.",PALE),
]
top=111
for title,body,fill in stages:
    card(M,top,CW,55,title,body,fill,size=9.25,title_size=10.5)
    top+=63
paragraph("Orden del ERP mencionado en la reunión: Inflight LLC → personal/Grupo Somos → Colombia → Dubái, y después ingresos. Este orden no autoriza mezclar entidades ni habilita al agente para acceder a cuentas personales. [M1, pp.19-20]",M,432,CW,8.6,color=GRAY)
paragraph("Fuentes de la propuesta y verificación técnica",M,473,CW,10,bold=True)
paragraph("M1 · Reunión del 9 de diciembre, pp.19-23: plataformas, límites y trabajo de Daniel (documento aportado).", M,491,CW,7.8,color=GRAY)
source_link("W1 · Playwright: autenticación y estado sensible", "https://playwright.dev/python/docs/auth",M,507,365,7.8)
source_link("W2 · Uber for Business: integración de gastos", "https://help.uber.com/en/embedded-helpdot/business/article/connecting-your-expense-management-system?nodeId=a101e97f-3805-4af7-b7e6-2cfb4295401e",420,507,390,7.8)
source_link("W3 · Lyft Business: facturas, rol y contrato", "https://help.lyft.com/business/hc/en-us/articles/4818354392-How-to-view-your-monthly-invoices-in-the-Lyft-Business-Portal",M,522,365,7.8)
source_link("W4 · Expedia Rapid: acceso para socios; no acredita acceso a una cuenta de consumidor", "https://developers.expediagroup.com/docs/products/rapid/setup/getting-started",420,522,390,7.8)
source_link("FigJam · Diagramas editables para revisar y completar",DATA["figjam"],M,541,CW,7.8)
C.showPage()
C.save()
print(OUT)
