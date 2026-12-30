"""Amazon con el mismo agente de cuentas: entra, baja los pedidos que faltan, los lee y los une con los cargos.

El portal, los pedidos y los valores son inventados. Nada sale a internet.
"""

from datetime import date
from decimal import Decimal

import pytest
from cruce_pedidos import cruzar_pedidos, filas_inventario
from playwright.sync_api import sync_playwright
from validar_factura import validar

from cuentas import correr as corrida
from cuentas import portal_amazon
from cuentas.agente import PROVEEDORES, obtener
from cuentas.factura_pdf import leer_amazon
from cuentas.registro import Registro

DOS_ENVIOS = """Final Details for Order #000-0000001-0000001
Order Placed: November 18, 2026
Amazon.com order number: 000-0000001-0000001
Order Total: $64.20
Shipped on November 18, 2026
Items Ordered Price
2 of: Teclado inventado con cable, modelo 2 de $10.00
prueba, Negro
Sold by: Tienda inventada (seller profile)
Condition: New
Shipping Address: Item(s) Subtotal: $20.00
Persona Shipping & Handling: $0.00
Total before tax: $20.00
Sales Tax: $1.40
Shipping Speed: Total for This Shipment: $21.40
Shipped on November 20, 2026
Items Ordered Price
1 of: Monitor inventado de 24 pulgadas
Sold by: Tienda inventada
Condition: New
$40.00
Shipping Address: Item(s) Subtotal: $40.00
Shipping & Handling: $0.00
Total before tax: $40.00
Sales Tax: $2.80
Total for This Shipment: $42.80
Payment information
Item(s) Subtotal: $60.00
Grand Total: $64.20
"""


# --- Leer la factura --------------------------------------------------------------------------------------------

def test_lee_el_pedido_con_sus_envios_y_articulos():
    f = leer_amazon(DOS_ENVIOS)
    assert (f["numero"], f["fecha"], f["moneda"], f["total"]) == ("000-0000001-0000001", date(2026, 11, 18), "USD", Decimal("64.20"))
    assert [(e["fecha"], e["total"]) for e in f["envios"]] == [(date(2026, 11, 18), Decimal("21.40")), (date(2026, 11, 20), Decimal("42.80"))]
    primero, segundo = (e["articulos"][0] for e in f["envios"])
    assert (primero["cantidad"], primero["precio"]) == (2, Decimal("10.00")) and primero["descripcion"] == "Teclado inventado con cable, modelo 2 de prueba, Negro"
    assert (segundo["cantidad"], segundo["precio"], segundo["descripcion"]) == (1, Decimal("40.00"), "Monitor inventado de 24 pulgadas")
    assert validar(f)["estado"] == "consistente"


@pytest.mark.parametrize(("antes", "despues"), [
    ("Total for This Shipment: $42.80", "Total for This Shipment: $42.90"),  # el envío no suma
    ("2 of: Teclado", "3 of: Teclado"),                                       # la cantidad no da el subtotal
    ("Order Total: $64.20", "Order Total: $94.20"),                           # falta un envío
    ("\n$40.00\n", "\n"),                                                     # un artículo sin precio
])
def test_si_algo_no_cuadra_pide_revision(antes, despues):
    texto = DOS_ENVIOS.replace(antes, despues)
    assert texto != DOS_ENVIOS
    assert validar(leer_amazon(texto))["estado"] == "requiere_revision"


def test_un_pedido_sin_despachar_se_reconoce():
    assert leer_amazon(DOS_ENVIOS)["pendiente"] is False
    assert leer_amazon(DOS_ENVIOS.replace("Shipped on November 20, 2026", "Not Yet Shipped"))["pendiente"] is True


# --- El agente contra el portal inventado -----------------------------------------------------------------------

@pytest.fixture
def practica(tmp_path):
    portal = portal_amazon.encender()
    with sync_playwright() as pw:
        navegador = pw.chromium.launch()
        pagina = navegador.new_context(accept_downloads=True).new_page()
        yield {"portal": portal, "pagina": pagina, "registro": Registro(tmp_path / "facturas.sqlite"), "carpeta": tmp_path / "amazon"}
        navegador.close()
    portal.apagar()


def bajar(p, **cambios):
    opciones = {"acceso": (portal_amazon.USUARIO, portal_amazon.CLAVE), "pedir_codigo": lambda: portal_amazon.CODIGO,
                "limite": 20, "pausa": 100, "decir": lambda *_: None, **cambios}
    return obtener(p["pagina"], p["portal"].proveedor, registro=p["registro"], carpeta=p["carpeta"], **opciones)


def test_baja_los_pedidos_recientes_con_el_numero_de_orden_como_nombre(practica):
    r = bajar(practica)
    # De cinco pedidos: uno es viejo y otro no ha salido. Los tres restantes están en dos páginas.
    assert (r["estado"], r["nuevas"], r["ya_estaban"], r["en_camino"], r["por_revisar"]) == ("completado", 3, 0, 1, 0)
    assert sorted(a.name for a in practica["carpeta"].iterdir()) == [
        "000-0000001-0000001.pdf", "000-0000001-0000002.pdf", "000-0000001-0000003.pdf"]
    pedidos = practica["registro"].pedidos("amazon")
    assert {p["pedido"]: len(p["envios"]) for p in pedidos} == {
        "000-0000001-0000001": 2, "000-0000001-0000002": 1, "000-0000001-0000003": 1}


def test_actualizar_otra_vez_no_repite_y_trae_lo_que_ya_salio(practica):
    bajar(practica)
    practica["portal"].despachado = True
    r = bajar(practica)
    assert (r["nuevas"], r["ya_estaban"], r["en_camino"]) == (1, 3, 0)
    antes = practica["registro"].pedidos("amazon")
    r = bajar(practica)
    assert (r["nuevas"], r["ya_estaban"]) == (0, 4) and practica["registro"].pedidos("amazon") == antes


def test_solo_abre_paginas_no_envia_nada_fuera_del_ingreso(practica):
    bajar(practica)
    assert practica["portal"].envios_fuera_del_ingreso == [] and practica["portal"].compras == 0


def test_ante_la_comprobacion_de_seguridad_se_detiene(practica):
    practica["portal"].captcha = True
    r = bajar(practica)
    assert (r["estado"], r["nuevas"]) == ("captcha", 0) and practica["portal"].intentos_de_clave == 0


def test_una_clave_rechazada_no_se_reintenta(practica):
    r = bajar(practica, acceso=(portal_amazon.USUARIO, "otra"))
    assert r["estado"] == "clave_rechazada" and practica["portal"].intentos_de_clave == 1


def test_si_no_entiende_la_lista_lo_dice_en_vez_de_dar_cero(practica):
    practica["portal"].lista_rara = True
    assert bajar(practica)["estado"] == "lista_ilegible"


def test_si_la_sesion_se_cierra_a_mitad_no_guarda_nada_raro(practica):
    practica["portal"].cierra_en_factura = True
    r = bajar(practica)
    assert (r["estado"], r["nuevas"]) == ("sesion_cerrada", 0) and practica["registro"].pedidos("amazon") == []


def test_el_resultado_no_trae_clave_codigo_ni_importes(practica):
    r = str(bajar(practica))
    assert not [s for s in (portal_amazon.CLAVE, portal_amazon.CODIGO, "64.20", "21.40") if s in r]


# --- Ventanas -----------------------------------------------------------------------------------------------------

def test_cada_proveedor_y_cuenta_tiene_su_puerto(tmp_path, monkeypatch):
    monkeypatch.setattr(corrida.Path, "home", lambda: tmp_path)
    monkeypatch.setattr(corrida, "_libre", lambda puerto: True)
    todas = ("adobe", "amazon", "adobe:uno", "amazon:uno", "amazon:dos")
    primera = {c: corrida.ventana(c) for c in todas}
    assert len({v["puerto"] for v in primera.values()}) == len(todas)
    assert primera["adobe"]["puerto"] == corrida.PUERTO  # la ventana de siempre no cambia
    assert {c: corrida.ventana(c) for c in reversed(todas)} == primera
    assert primera["amazon"]["llavero"] == "finanzas-amazon" and "amazon" in PROVEEDORES


# --- Unir cargo y pedido ------------------------------------------------------------------------------------------

def pedido(numero, dia, *envios, articulos=()):
    return {"pedido": numero, "fecha": dia, "moneda": "USD", "total": str(sum(Decimal(t) for _, t in envios)),
            "envios": [{"envio": i, "fecha": f, "total": t} for i, (f, t) in enumerate(envios, 1)],
            "articulos": list(articulos), "enlace": None, "validacion": "consistente", "lectura": "texto"}


def cargo(ident, dia, importe, **mas):
    return {"id": ident, "fecha": dia, "comercio": "AMAZON MKTPL*000", "tarjeta": "1111", "importe": importe, "moneda": "USD", **mas}


def estados(filas):
    return {f["cargo"]: (f["estado"], f["pedido"]) for f in filas if f["cargo"]}


def test_une_por_total_y_por_envio():
    pedidos = [pedido("P1", "2026-11-18", ("2026-11-18", "21.40"), ("2026-11-20", "42.80")),
               pedido("P2", "2026-11-19", ("2026-11-19", "10.00"), ("2026-11-19", "5.00"), ("2026-11-19", "3.00"))]
    filas = cruzar_pedidos([cargo("a", "2026-11-19", "-21.40"), cargo("b", "2026-11-21", "-42.80"),
                            cargo("c", "2026-11-20", "-15.00"), cargo("d", "2026-11-20", "-3.00")], pedidos)
    assert estados(filas) == {"a": ("emparejado", "P1"), "b": ("emparejado", "P1"), "c": ("emparejado", "P2"), "d": ("emparejado", "P2")}


def test_dos_pedidos_iguales_no_se_adivinan():
    pedidos = [pedido("P1", "2026-11-18", ("2026-11-18", "10.00")), pedido("P2", "2026-11-18", ("2026-11-18", "10.00"))]
    fila = cruzar_pedidos([cargo("a", "2026-11-19", "-10.00")], pedidos)[0]
    assert fila["estado"] == "ambiguo" and fila["pedido"] is None and fila["candidatos"] == ["P1", "P2"]


def test_no_asigna_a_un_pedido_mas_de_lo_que_costo():
    filas = cruzar_pedidos([cargo("a", "2026-11-19", "-10.00"), cargo("b", "2026-11-19", "10.00")],
                           [pedido("P1", "2026-11-18", ("2026-11-18", "10.00"))])
    assert {e for e, _ in estados(filas).values()} == {"ambiguo"}


def test_sin_pedido_lejos_en_fecha_u_otro_comercio():
    pedidos = [pedido("P1", "2026-09-01", ("2026-09-01", "10.00"))]
    filas = cruzar_pedidos([cargo("a", "2026-11-19", "-10.00"), cargo("b", None, "-10.00"),
                            {**cargo("c", "2026-09-02", "-10.00"), "comercio": "CAFETERIA"}], pedidos)
    assert estados(filas) == {"a": ("sin_pedido", None), "b": ("por_revisar", None)}


def test_un_pedido_por_revisar_no_se_empareja_solo():
    malo = {**pedido("P1", "2026-11-18", ("2026-11-18", "10.00")), "validacion": "requiere_revision"}
    assert estados(cruzar_pedidos([cargo("a", "2026-11-19", "-10.00")], [malo])) == {"a": ("sin_pedido", None)}


# --- Proponer las filas del inventario ----------------------------------------------------------------------------

def art(linea, descripcion, cantidad, precio="10.00"):
    return {"linea": linea, "envio": 1, "descripcion": descripcion, "cantidad": cantidad, "precio": precio}


def test_una_fila_por_unidad_y_lo_que_decide_una_persona_va_vacio():
    p = pedido("P1", "2026-11-18", ("2026-11-18", "30.00"), articulos=[art(1, "Silla inventada", 3)])
    filas = filas_inventario([p], cruzar_pedidos([cargo("a", "2026-11-19", "-30.00", categoria="5220 - Equipo")], [p]))
    assert [f["clave"] for f in filas] == ["P1-1-1", "P1-1-2", "P1-1-3"]
    assert {(f["subcategoria"], f["estado"], f["ubicacion"], f["serial"], f["revisar"]) for f in filas} == {("", "", "", "", "")}
    assert filas == filas_inventario([p], cruzar_pedidos([cargo("a", "2026-11-19", "-30.00", categoria="5220 - Equipo")], [p]))


def test_un_paquete_o_una_cantidad_sin_leer_no_se_multiplican():
    p = pedido("P1", "2026-11-18", ("2026-11-18", "30.00"), articulos=[
        art(1, "Cable inventado 10-Pack", 2), art(2, "Mouse inventado", None), art(3, "2 Pack Regleta inventada", 1)])
    filas = filas_inventario([p], [])
    assert len(filas) == 3 and all(f["revisar"] for f in filas) and filas[0]["cantidad"] == 2


def test_lo_que_no_es_equipo_no_se_propone_y_sin_cuenta_se_revisa():
    p1 = pedido("P1", "2026-11-18", ("2026-11-18", "10.00"), articulos=[art(1, "Suscripción inventada", 1)])
    p2 = pedido("P2", "2026-11-18", ("2026-11-18", "11.00"), articulos=[art(1, "Monitor inventado", 1)])
    filas = filas_inventario([p1, p2], cruzar_pedidos(
        [cargo("a", "2026-11-19", "-10.00", categoria="6143 - Suscripciones"), cargo("b", "2026-11-19", "-11.00")], [p1, p2]))
    assert [f["pedido"] for f in filas] == ["P2"] and "cuenta" in filas[0]["revisar"]
