"""Arma el diagrama del orquestador persistente (Excalidraw y SVG), con el estilo de los demás diagramas del proyecto.

    python3 armar_orquestador.py            -> orquestador.excalidraw y orquestador.svg en esta carpeta
    python3 armar_orquestador.py --copiar   -> además lo deja en el portapapeles para pegarlo en Excalidraw

Corto a propósito: un flujo, dos marcos y lo que falta. El detalle está en orquestacion.md y credenciales.md.
Sin cifras y sin claves.
"""

import json
import random
import subprocess
import sys
from html import escape
from pathlib import Path

AQUI = Path(__file__).resolve().parent
random.seed(1218)

AZUL = ("#1971c2", "#a5d8ff")
AMARILLO = ("#f08c00", "#ffec99")
NARANJA = ("#e8590c", "#ffd8a8")
MARCO_AZUL = ("#1971c2", "#e7f5ff")
MARCO_NARANJA = ("#e8590c", "#fff4e6")
TINTA = "#1e1e1e"
LETRA = 5  # Excalifont, la letra a mano de Excalidraw

elementos, svg, CAJAS = [], [], {}


def _base(tipo, id_, x, y, w, h, **extra):
    e = {"id": id_, "type": tipo, "x": x, "y": y, "width": w, "height": h, "angle": 0, "strokeColor": TINTA,
         "backgroundColor": "transparent", "fillStyle": "solid", "strokeWidth": 2, "strokeStyle": "solid",
         "roughness": 1, "opacity": 100, "groupIds": [], "frameId": None, "roundness": None,
         "seed": random.randint(1, 2**31), "version": 1, "versionNonce": random.randint(1, 2**31), "isDeleted": False,
         "boundElements": [], "updated": 1766000000000, "link": None, "locked": False}
    e.update(extra)
    return e


def _texto(id_, contenido, x, y, w, h, tam, color, contenedor=None, alinear="center", vertical="middle"):
    return _base("text", id_, x, y, w, h, strokeColor=color, text=contenido, originalText=contenido, fontSize=tam,
                 fontFamily=LETRA, textAlign=alinear, verticalAlign=vertical, containerId=contenedor, lineHeight=1.25,
                 autoResize=True)


def _svg_lineas(cx, cy, texto, tam, color, anchor="middle"):
    lineas = texto.split("\n")
    for i, linea in enumerate(lineas):
        y = cy + (i - (len(lineas) - 1) / 2) * tam * 1.25 + tam * 0.35
        svg.append(f'<text x="{cx}" y="{y:.1f}" font-size="{tam}" fill="{color}" text-anchor="{anchor}">'
                   f'{escape(linea)}</text>')


def caja(id_, texto, x, y, w, h, color=AZUL, tam=16, punteada=False, forma="rectangle"):
    trazo, fondo = color
    CAJAS[id_] = (x, y, w, h)
    elementos.append(_base(forma, id_, x, y, w, h, strokeColor=trazo, backgroundColor=fondo,
                           strokeStyle="dashed" if punteada else "solid",
                           roundness={"type": 3} if forma == "rectangle" else {"type": 2},
                           boundElements=[{"type": "text", "id": f"{id_}-t"}]))
    margen = w * 0.22 if forma == "diamond" else 10
    elementos.append(_texto(f"{id_}-t", texto, x + margen, y + 10, w - 2 * margen, h - 20, tam, TINTA, contenedor=id_))
    dash = ' stroke-dasharray="7 6"' if punteada else ""
    if forma == "diamond":
        puntos = f"{x + w / 2},{y} {x + w},{y + h / 2} {x + w / 2},{y + h} {x},{y + h / 2}"
        svg.append(f'<polygon points="{puntos}" fill="{fondo}" stroke="{trazo}" stroke-width="2"{dash}/>')
    else:
        svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{fondo}" stroke="{trazo}" '
                   f'stroke-width="2"{dash}/>')
    _svg_lineas(x + w / 2, y + h / 2, texto, tam, TINTA)


def marco(id_, titulo, x, y, w, h, color=MARCO_AZUL):
    trazo, fondo = color
    elementos.append(_base("rectangle", id_, x, y, w, h, strokeColor=trazo, backgroundColor=fondo, strokeWidth=1))
    svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fondo}" stroke="{trazo}" stroke-width="1.5"/>')
    texto(f"{id_}-t", titulo, x + 16, y + 10, 16, trazo, w - 32)


def texto(id_, contenido, x, y, tam, color=TINTA, ancho=900):
    alto = int(tam * 1.25 * (contenido.count("\n") + 1))
    elementos.append(_texto(id_, contenido, x, y, ancho, alto, tam, color, alinear="left", vertical="top"))
    for i, linea in enumerate(contenido.split("\n")):
        svg.append(f'<text x="{x}" y="{y + tam + i * tam * 1.25:.1f}" font-size="{tam}" fill="{color}">'
                   f'{escape(linea)}</text>')


def flecha(de, a, puntos, etiqueta="", punteada=False):
    """`puntos`: recorrido absoluto desde el borde de `de` hasta el borde de `a`, con sus codos."""
    x0, y0 = puntos[0]
    relativos = [[px - x0, py - y0] for px, py in puntos]
    id_ = f"f-{de}-{a}"
    xs, ys = [p[0] for p in relativos], [p[1] for p in relativos]
    f = _base("arrow", id_, x0, y0, max(xs) - min(xs), max(ys) - min(ys), strokeStyle="dashed" if punteada else "solid",
              points=relativos, startBinding={"elementId": de, "focus": 0, "gap": 4},
              endBinding={"elementId": a, "focus": 0, "gap": 4}, startArrowhead=None, endArrowhead="arrow",
              roundness=None, lastCommittedPoint=None)
    for c in (de, a):
        next(e for e in elementos if e["id"] == c)["boundElements"].append({"type": "arrow", "id": id_})
    elementos.append(f)
    dash = ' stroke-dasharray="6 6"' if punteada else ""
    svg.append(f'<polyline points="{" ".join(f"{px},{py}" for px, py in puntos)}" fill="none" stroke="{TINTA}" '
               f'stroke-width="2"{dash} marker-end="url(#p)"/>')
    if etiqueta:  # sobre el último tramo
        (ax, ay), (bx, by) = puntos[-2], puntos[-1]
        mx, my = (ax + bx) / 2, (ay + by) / 2
        elementos.append(_texto(f"{id_}-e", etiqueta, mx - 30, my - 24, 60, 18, 15, TINTA))
        svg.append(f'<text x="{mx}" y="{my - 8}" font-size="15" fill="{TINTA}" text-anchor="middle">{escape(etiqueta)}</text>')


def guardar(nombre, copiar=False):
    escena = {"type": "excalidraw", "version": 2, "source": "https://excalidraw.com", "elements": elementos,
              "appState": {"viewBackgroundColor": "#ffffff", "gridSize": None}, "files": {}}
    (AQUI / f"{nombre}.excalidraw").write_text(json.dumps(escena, ensure_ascii=False, indent=1), encoding="utf-8")
    xs = [e["x"] for e in elementos] + [e["x"] + e["width"] for e in elementos]
    ys = [e["y"] for e in elementos] + [e["y"] + e["height"] for e in elementos]
    minx, miny, maxx, maxy = min(xs) - 30, min(ys) - 30, max(xs) + 30, max(ys) + 30
    marcador = ('<defs><marker id="p" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" '
                'orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#1e1e1e"/></marker></defs>')
    (AQUI / f"{nombre}.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{minx} {miny} {maxx - minx} {maxy - miny}" '
        f'font-family="Comic Sans MS, Chalkboard SE, sans-serif"><rect x="{minx}" y="{miny}" width="{maxx - minx}" '
        f'height="{maxy - miny}" fill="#ffffff"/>{marcador}' + "".join(svg) + "</svg>\n", encoding="utf-8")
    if copiar:
        portapapeles = {"type": "excalidraw/clipboard", "elements": elementos, "files": {}}
        subprocess.run(["pbcopy"], input=json.dumps(portapapeles, ensure_ascii=False).encode(), check=True)


# --- El diagrama --------------------------------------------------------------------------------------

def dibujar():
    texto("titulo", "Orquestador persistente: el agente decide, n8n y las herramientas ejecutan", 30, 10, 26,
          ancho=1130)
    texto("hoy", "Hoy: pruebas en local, en un Mac. Las claves viven en el Llavero y nunca pasan por el modelo ni "
          "por Git.", 30, 50, 16, "#495057", 1100)

    # 1. El agente decide y ordena
    marco("m1", "1. El agente decide y ordena; las herramientas ejecutan", 30, 90, 1130, 560)
    caja("inicio", "Inicio: horario,\ncorreo o archivo\nnuevo", 50, 320, 140, 90)
    caja("n8n", "n8n trae Gmail\ny Drive y registra\nla entrada", 230, 320, 150, 90)
    caja("agente", "Agente LangGraph:\n¿qué toca?", 420, 285, 210, 160, AMARILLO, forma="diamond")
    ramas = [("millas", "Millas: Playwright\n+ Llavero", 150, AZUL, False),
             ("extractos", "Extractos CSV y PDF,\ncomprobantes: reglas\ny control de saldos", 260, AZUL, False),
             ("cancel", "Cancelaciones:\nabre el caso", 370, AZUL, False),
             ("erp", "Recibos y pagos:\nMCP del ERP\n(Tecnología)", 480, NARANJA, True),
             ("archivos", "Archivos: Droneview,\n36PP, seguros\n(por modelar)", 590, AZUL, True)]
    caja("registro", "Registro\nnormalizado\nen SQLite", 990, 320, 150, 90)
    flecha("inicio", "n8n", [(190, 365), (230, 365)])
    flecha("n8n", "agente", [(380, 365), (420, 365)])
    for id_, texto_, cy, color, punteada in ramas:
        caja(id_, texto_, 760, cy - 40, 170, 80, color, tam=15, punteada=punteada)
        flecha("agente", id_, [(630, 365), (690, 365), (690, cy), (760, cy)], punteada=punteada)
        flecha(id_, "registro", [(930, cy), (960, cy), (960, 365), (990, 365)], punteada=punteada)

    # 2. Validar, aprobar y entregar
    marco("m2", "2. Validar, aprobar y entregar al ERP", 30, 700, 1130, 230)
    flecha("m1", "m2", [(595, 650), (595, 700)])
    caja("reglas", "Aplica las reglas.\nBusca repetidos", 50, 760, 150, 80)
    caja("valido", "¿Resultado\nválido?", 225, 740, 210, 120, AMARILLO, tam=15, forma="diamond")
    caja("pendiente", "Queda pendiente\ny avisa", 470, 740, 160, 70)
    caja("aprueba", "Project Manager\naprueba", 470, 840, 160, 70)
    caja("get", "GET: sale solo\nlo aprobado", 680, 840, 160, 70)
    caja("importa", "El ERP importa\ny sincroniza", 890, 840, 160, 70, NARANJA, punteada=True)
    caja("supervisor", "Supervisor cada 15 min: revisa\nque todo se disparó y avisa", 680, 740, 370, 70, AZUL, tam=15)
    flecha("reglas", "valido", [(200, 800), (225, 800)])
    flecha("valido", "pendiente", [(435, 800), (450, 800), (450, 775), (470, 775)], "No")
    flecha("valido", "aprueba", [(435, 800), (450, 800), (450, 875), (470, 875)], "Sí")
    flecha("aprueba", "get", [(630, 875), (680, 875)])
    flecha("get", "importa", [(840, 875), (890, 875)], punteada=True)

    # Lo que falta
    marco("m3", "Qué se le pide a Tecnología. La línea punteada es lo que falta habilitar", 30, 960, 1130, 130,
          MARCO_NARANJA)
    pedidos = ["1. Servidor: n8n,\nagente y SQLite", "2. Usuario de solo\nlectura: recibos y\npagos (MCP)",
               "3. Formato para que\nel ERP importe (GET)", "4. Gestor de secretos\npara las claves"]
    for i, p in enumerate(pedidos):
        caja(f"pt{i}", p, 50 + i * 275, 995, 250, 80, NARANJA, tam=15)
    marco("m4", "Qué ponen los demás", 30, 1110, 1130, 130, MARCO_NARANJA)
    otros = ["Gerente: autoriza datos\nreales y buzones", "Project Manager: reglas\nvigentes y aprueba",
             "American: permiso\nescrito para AAdvantage", "Dueño de cada cuenta:\nguarda su clave en el Llavero"]
    for i, p in enumerate(otros):
        caja(f"po{i}", p, 50 + i * 275, 1145, 250, 80, NARANJA, tam=15)


if __name__ == "__main__":
    dibujar()
    guardar("orquestador", copiar="--copiar" in sys.argv)
    print(f"{len(elementos)} elementos")
