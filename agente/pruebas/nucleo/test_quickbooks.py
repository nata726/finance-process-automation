"""La lectura de QuickBooks desde el chat: solo lee, y no se confunde con el reporte de los lunes."""

import json

import agente

import herramientas


def test_ver_quickbooks_pide_la_lectura_y_la_pasa_tal_cual(monkeypatch):
    pedidos = []
    dato = {"origen": "practica", "estado": "leido", "companias": [], "pendientes_del_banco": None}
    monkeypatch.setattr(herramientas.conexion, "pedir", lambda metodo, ruta, **o: pedidos.append((metodo, ruta)) or dato)
    assert json.loads(herramientas.ver_quickbooks.invoke({})) == dato and pedidos == [("GET", "/quickbooks")]


def test_no_necesita_permiso_porque_solo_lee():
    assert herramientas.ver_quickbooks in herramientas.GENERALES
    assert "ver_quickbooks" not in agente.PERMISOS
