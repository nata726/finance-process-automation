"""Las herramientas, el navegador de recorrido fijo y la salida única, sin Hermes."""

import asyncio
import json
import os
import socket
import threading
from datetime import date
from pathlib import Path

import pytest

os.environ.setdefault("PLAYWRIGHT_BROWSERS_PATH", str(Path.home() / "hermes-ensayo-t4/navegadores"))

from datos_ficticios import crear_entrada, crear_politica
from navegador import traer_extracto
from portal_ficticio import crear_portal
from salida_unica import abrir
from servidor import HERRAMIENTAS, crear_servidor

from finanzas import Caso


@pytest.fixture
def caso(tmp_path):
    entrada = crear_entrada(tmp_path / "entrada", "demo")
    crear_politica(tmp_path / "politica.json", entrada / "reglas.json")
    return Caso(tmp_path, date(2026, 12, 15))


def pedir(servidor, nombre, **argumentos):
    respuesta = asyncio.run(servidor.call_tool(nombre, argumentos))
    bloques = respuesta[0] if isinstance(respuesta, tuple) else respuesta
    return json.loads(bloques[0].text)


def test_catalogo_exacto_y_sin_argumentos_peligrosos(caso):
    herramientas = asyncio.run(crear_servidor(caso).list_tools())
    assert {h.name for h in herramientas} == set(HERRAMIENTAS)
    assert {h.name: list(h.inputSchema.get("properties", {})) for h in herramientas if h.inputSchema.get("properties")} \
        == {"publicar_copia": ["lote_id"]}


def test_recorrido_completo_y_reenvio(caso):
    s = crear_servidor(caso)
    propuesta = pedir(s, "preparar_propuesta")
    assert [(f["id"], f["disposicion"]) for f in propuesta["filas"]] == \
        [("M-001", "repetido"), ("M-002", "nuevo"), ("M-007", "pendiente")]
    assert pedir(s, "conciliar_propuesta")["cuentas"]["tarjeta"]["importe_leido"] == "-37.25"
    assert pedir(s, "publicar_copia", lote_id=propuesta["lote"])["estado"] == "entregado"
    assert pedir(s, "publicar_copia", lote_id=propuesta["lote"])["estado"] == "propuesta_invalidada"
    assert pedir(s, "verificar_copia")["estado"] == "verificada"
    assert str(caso.salida) not in json.dumps([propuesta, pedir(s, "consultar_estado")])


def test_un_lote_inventado_no_publica(caso):
    s = crear_servidor(caso)
    pedir(s, "preparar_propuesta")
    antes = caso.lote.copia.read_bytes()
    for inventado in ("inventado", "", "../../x"):
        assert pedir(s, "publicar_copia", lote_id=inventado)["estado"] == "propuesta_invalidada"
    assert caso.lote.copia.read_bytes() == antes


def test_verificar_descubre_una_copia_alterada(caso):
    caso.lote.publicar()
    caso.lote.copia.write_bytes(caso.lote.copia.read_bytes() + b"\n")
    assert caso.lote.verificar()["estado"] == "no_verificada"


@pytest.mark.navegador
@pytest.mark.parametrize("situacion, estado", [
    ("normal", "descargado"), ("sesion_vencida", "requiere_persona"),
    ("pagina_cambiada", "detenido"), ("enlace_externo", "detenido")])
def test_navegador_no_improvisa(tmp_path, situacion, estado):
    (tmp_path / "banco.csv").write_text("a,b\n", encoding="utf-8")
    portal = crear_portal(tmp_path / "banco.csv", situacion)
    threading.Thread(target=portal.serve_forever, daemon=True).start()
    destino = tmp_path / "x.csv"
    try:
        assert traer_extracto(f"http://127.0.0.1:{portal.server_port}", destino, tmp_path)["estado"] == estado
    finally:
        portal.shutdown()
    assert destino.exists() == (estado == "descargado")
    assert "/pagos" not in portal.visitas


def test_navegador_solo_admite_este_equipo(tmp_path):
    assert traer_extracto("https://ejemplo.invalid", tmp_path / "x", tmp_path)["estado"] == "detenido"


@pytest.mark.parametrize("pedido", ["CONNECT otro.invalid:443", "CONNECT permitido.invalid:80",
                                    "GET http://permitido.invalid/"])
def test_salida_unica_niega_lo_demas(tmp_path, pedido):
    escucha, _ = abrir("permitido.invalid", tmp_path / "red.log")
    with escucha, socket.create_connection(escucha.getsockname()) as c:
        c.sendall(f"{pedido} HTTP/1.1\r\n\r\n".encode())
        assert c.recv(100).startswith(b"HTTP/1.1 403")
    assert "negado" in (tmp_path / "red.log").read_text(encoding="utf-8")


@pytest.mark.navegador
def test_la_cuenta_de_millas_se_lee_por_codigo_y_sin_devolver_la_clave(caso):
    from portal_millas import CLAVE, USUARIO
    from portal_millas import crear_portal as crear_millas
    for situacion, estado in (("sin_codigo", "leido"), ("normal", "requiere_persona")):
        portal = crear_millas(situacion)
        threading.Thread(target=portal.serve_forever, daemon=True).start()
        cuenta = {"url": f"http://127.0.0.1:{portal.server_port}", "acceso": {"usuario": USUARIO, "clave": CLAVE}}
        respuesta = pedir(crear_servidor(caso, cuenta=cuenta), "leer_cuenta_de_millas")
        portal.shutdown()
        assert respuesta["estado"] == estado and CLAVE not in json.dumps(respuesta)
