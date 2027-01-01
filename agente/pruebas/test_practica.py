"""La práctica se arma sola, no pisa nada y no puede alcanzar servicios ni datos reales."""

import os
import subprocess
from pathlib import Path

import practica
from gastos_csv import leer, mas_reciente

from integraciones.cuentas.registro import Registro

LAB = Path(practica.__file__).resolve().parents[1]


def variables(ruta):
    return dict(linea.split("=", 1) for linea in ruta.read_text(encoding="utf-8").splitlines()
                if "=" in linea and not linea.startswith("#"))


def test_configurar_crea_la_clave_sin_mostrarla_y_no_pisa_lo_que_hay(tmp_path, capsys):
    servicio, asistente = tmp_path / "servicio/.env", tmp_path / "configuracion/practica/.env.prueba"
    practica.configurar("proveedor_a:un-modelo", servicio, asistente)
    clave = variables(servicio)["AGENTE_CLAVE"]
    assert len(clave) >= 32 and clave not in capsys.readouterr().out
    assert servicio.stat().st_mode & 0o077 == 0 and asistente.stat().st_mode & 0o077 == 0
    assert variables(asistente)["AGENTE_MODELO"] == "proveedor_a:un-modelo"
    practica.configurar("proveedor_b:otro", servicio, asistente)
    assert variables(servicio)["AGENTE_CLAVE"] == clave and variables(asistente)["AGENTE_MODELO"] == "proveedor_a:un-modelo"


def test_la_practica_deja_vacio_lo_que_llega_a_algo_real(tmp_path):
    practica.configurar("", tmp_path / "a", tmp_path / "b")
    v = variables(tmp_path / "b")
    for nombre in ("N8N_ORDENES_URL", "N8N_SUBIR_URL", "GMAIL_ETIQUETA", "SUPERVISOR_TUNEL_URL", "FACTURAS_AGENDA",
                   "REPORTES_AGENDA", "CATEGORIAS_LUNES_HORA"):
        assert v[nombre] == ""
    assert v["SERVICIO_URL"].endswith(":8781") and v["AGENTE_SERVIDOR"].endswith(":2025") and v["LANGSMITH_TRACING"] == "false"
    for nombre in ("MEMORIA_MILLAS", "TRABAJOS_MILLAS", "EXPORTES_MILLAS", "ACTIVIDAD_AADVANTAGE", "SUPERVISION_DB"):
        assert v[nombre].startswith(str(LAB / "salidas"))


def test_el_servicio_de_practica_no_lee_la_carpeta_real_de_finanzas():
    orden = subprocess.run(["make", "-n", "_servicio", "PUERTO_SERVICIO=1"], cwd=LAB, capture_output=True, text=True).stdout
    for nombre in ("FACTURAS_BASE", "GASTOS_CSV", "PUNTOS_BASE"):
        assert f'{nombre}="$PWD/salidas/practica/' in orden, nombre
    for nombre in ("AGENTE_AVISOS=", "N8N_CODIGOS_URL=", "FACTURAS_SUBIR_URL=", "FACTURAS_VISTA="):
        assert f"{nombre} " in orden, nombre


def test_los_cortes_inventados_se_leen_y_traen_facturas_para_cruzar(tmp_path):
    for nombre, cargos in (("1", 12), ("2", 14), ("3", 22), ("danado", 5)):
        practica.sembrar(nombre, tmp_path)
        assert len(leer(mas_reciente(tmp_path / "gastos"))["gastos"]) == cargos
    assert len(Registro(tmp_path / "facturas/facturas.sqlite").listar("adobe")) == 2


def test_el_chat_de_practica_solo_habla_con_el_asistente_de_practica():
    orden = subprocess.run(["make", "-n", "_chat", "PUERTO_CHAT=1"], cwd=LAB, capture_output=True, text=True).stdout
    assert 'FINANZAS_AGENT_URL="http://127.0.0.1:2025"' in orden and "CPK_INTELLIGENCE_API_KEY= " in orden


def test_la_carpeta_del_chat_admite_la_virgulilla_y_sin_chat_lo_dice(tmp_path):
    chat = tmp_path / "Documents/chat"
    chat.mkdir(parents=True)
    (chat / "package.json").write_text("{}", encoding="utf-8")
    entorno = {**os.environ, "HOME": str(tmp_path)}
    orden = subprocess.run(["make", "-n", "_chat", "CHAT=~/Documents/chat"], cwd=LAB, env=entorno, capture_output=True, text=True)
    assert f'cd "{chat}"' in orden.stdout  # la terminal no convierte «~» en CHAT=~/…: llega tal cual
    falta = subprocess.run(["make", "_chat", "PUERTO_CHAT=1", "CHAT=/no/existe"], cwd=LAB, capture_output=True, text=True)
    assert falta.returncode != 0 and "/no/existe" in falta.stdout


# --- Con cuentas reales -----------------------------------------------------------------------------------------------

def test_configurar_real_copia_solo_el_modelo_y_arma_la_lista_de_cuentas(tmp_path):
    prueba, real, lista, casa = tmp_path / ".env.prueba", tmp_path / "real/.env.real", tmp_path / "cuentas.txt", tmp_path / "hermes"
    prueba.write_text("AGENTE_MODELO=proveedor:modelo\nAGENTE_CLAVE_ENV=PROVEEDOR_API_KEY\nN8N_ORDENES_URL=https://no.debe.pasar\n")
    for nombre in ("uno", "dos", "sin-clave"):
        (casa / nombre / "chrome").mkdir(parents=True)
    (casa / "sin-ventana").mkdir()
    practica.configurar_real(prueba, real, lista, casa, tiene_acceso=lambda c: c not in ("adobe:sin-clave", "adobe"), entrega=tmp_path / "no-hay")
    v = variables(real)
    assert (v["AGENTE_MODELO"], v["SERVICIO_URL"], v["N8N_ORDENES_URL"]) == ("proveedor:modelo", "http://127.0.0.1:8780", "")
    assert "practica" not in v["MEMORIA_MILLAS"] and "@" not in real.read_text()
    assert practica.cuentas_adobe(lista) == "adobe:dos,adobe:uno"
    lista.write_text("# solo una\nadobe:uno\n")
    practica.configurar_real(prueba, real, lista, casa, tiene_acceso=lambda c: True)
    assert practica.cuentas_adobe(lista) == "adobe:uno"  # lo que la persona recortó se respeta


def test_lo_real_no_entra_a_las_cuentas_pendientes(tmp_path):
    prueba, lista, casa, entrega = tmp_path / ".env.prueba", tmp_path / "cuentas.txt", tmp_path / "hermes", tmp_path / "entrega.txt"
    prueba.write_text("AGENTE_MODELO=proveedor:modelo\n")
    for nombre in ("uno", "dos", "tres"):
        (casa / nombre / "chrome").mkdir(parents=True)
    (casa / "chrome").mkdir()
    entrega.write_text("adobe:uno = Uno\nadobe:dos = Dos ! clave rechazada\nadobe:tres = Tres\n")
    practica.configurar_real(prueba, tmp_path / ".env.real", lista, casa, tiene_acceso=lambda c: c != "adobe:tres", entrega=entrega)
    assert practica.cuentas_adobe(lista) == "adobe:uno"


def test_conversar_va_a_lo_real_y_la_practica_hay_que_pedirla():
    def destino(*extra):
        return subprocess.run(["make", "-n", "conversar", *extra], cwd=LAB, capture_output=True, text=True).stdout
    assert "127.0.0.1:2024" in destino() and "2025" not in destino()
    assert "127.0.0.1:2025" in destino("PRACTICA=1") and "2024" not in destino("PRACTICA=1")


def test_make_real_no_usa_la_practica_ni_enciende_lo_que_no_toca():
    orden = subprocess.run(["make", "-n", "_servicio-real", "PUERTO_SERVICIO=1"], cwd=LAB, capture_output=True, text=True).stdout
    assert "AGENTE_MILLAS_MODO=lifemiles" in orden and "FACTURAS_PERSONA=1" in orden and "agente-prueba" not in orden
    for vacia in ("AGENTE_PRACTICA=", "FACTURAS_PRACTICA=", "FACTURAS_SUBIR_URL=", "AGENTE_AVISOS=", "N8N_CODIGOS_URL="):
        assert f"{vacia} " in orden
