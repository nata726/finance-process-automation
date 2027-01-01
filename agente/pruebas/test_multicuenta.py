"""Varias empresas, proveedores y cuentas sin mezclarse, y el cambio de llave sobre una copia. Todo inventado."""

import shutil
import sqlite3
from datetime import date

import pytest

from integraciones.cuentas import correr as corrida
from integraciones.cuentas import entrega, migrar
from integraciones.cuentas.navegacion import enmascarar
from integraciones.cuentas.registro import Registro, titular_de

HOY = date(2026, 12, 10)
FACTURA = {"moneda": "USD", "total": "1"}


@pytest.fixture
def reg(tmp_path):
    return Registro(tmp_path / "facturas.sqlite")


class Destino:
    """La carpeta compartida, inventada: recuerda qué llegó y a dónde."""

    def __init__(self):
        self.guardado = []

    def comprobar(self):
        return None

    def entregar(self, fila, ruta):
        from integraciones.cuentas.drive import Recibido
        self.guardado.append((fila["proveedor"], fila["periodo"], fila["carpeta"], fila["nombre"]))
        return Recibido("confirmada", f"https://drive.ejemplo/{len(self.guardado)}", f"id-{len(self.guardado)}", "drive", True)

    def buscar(self, fila):
        return None


def fila(cuenta, proveedor, mes="2026-11", **mas):
    return {"cuenta": cuenta, "mes": mes, "factura": "en Drive", "recibo": "en Drive", "proveedor": proveedor, **mas}


def bajar(reg, carpeta, texto, correo, numero, dia="2026-11-23"):
    """Lo que deja una corrida de esa cuenta: una factura con su recibo."""
    carpeta.mkdir(exist_ok=True)
    proveedor, propio = texto.split(":")[0], reg.empezar_corrida(texto)[0].de(correo)
    for tipo in ("factura", "recibo"):
        (carpeta / f"{tipo}-{numero}.pdf").write_bytes(f"%PDF {tipo} {numero}".encode())
    propio.registrar(proveedor, enmascarar(correo), f"c{numero}", {**FACTURA, "numero": numero, "fecha": dia}, f"factura-{numero}.pdf", huella=f"h{numero}")
    propio.anotar_recibo(proveedor, f"c{numero}", "descargado", f"recibo-{numero}.pdf", f"r{numero}")


def cuenta(texto, nombre, correo):
    return entrega.Cuenta(texto, nombre, enmascarar(correo), titular_de(correo))


# --- Los criterios de aceptación ---------------------------------------------------------------------------------

def test_el_mismo_alias_en_dos_proveedores_convive(reg):
    reg.anotar_situacion([fila("Finanzas", "adobe"), fila("Finanzas", "amazon", factura="falta")])
    assert [(e["proveedor"], e["cuenta"], e["factura"]) for e in reg.entregas()] == [("adobe", "Finanzas", "en Drive"), ("amazon", "Finanzas", "falta")]


def test_dos_cuentas_que_se_ven_igual_al_taparlas_no_se_mezclan(reg, tmp_path):
    uno, dos = "ana@empresa.test", "andres@empresa.test"  # las dos se muestran «an…@empresa.test»
    assert enmascarar(uno) == enmascarar(dos)
    bajar(reg, tmp_path / "f", "adobe:ana", uno, "1")
    bajar(reg, tmp_path / "f", "adobe:andres", dos, "2")
    for correo, numero in ((uno, "1"), (dos, "2")):
        assert [f["numero"] for f in reg.con_recibo("adobe", enmascarar(correo), titular_de(correo))] == [numero]
    destino = Destino()
    entrega.entregar([cuenta("adobe:ana", "Ana", uno), cuenta("adobe:andres", "Andres", dos)], ["2026-11"], reg, tmp_path / "f",
                     lambda *_: pytest.fail("no hacía falta entrar"), destino, decir=lambda *_: None, hoy=HOY)
    assert [(c, n) for _, _, c, n in destino.guardado] == [("Ana", "Factura-1.pdf"), ("Ana", "Recibo-1.pdf"), ("Andres", "Factura-2.pdf"), ("Andres", "Recibo-2.pdf")]


def test_lo_bajado_antes_de_guardar_el_titular_se_sigue_viendo(reg):
    reg.guardar("adobe", "an…@empresa.test", "vieja", {**FACTURA, "numero": "9", "fecha": "2026-10-23"}, "a.pdf")
    assert [f["numero"] for f in reg.con_recibo("adobe", "an…@empresa.test", titular_de("ana@empresa.test"))] == ["9"]


def test_varias_facturas_del_mismo_mes_se_entregan_todas(reg, tmp_path):
    for numero, dia in (("1", "2026-11-05"), ("2", "2026-11-20"), ("3", "2026-11-28")):
        bajar(reg, tmp_path / "f", "adobe:ana", "ana@empresa.test", numero, dia)
    destino = Destino()
    r = entrega.entregar([cuenta("adobe:ana", "Ana", "ana@empresa.test")], ["2026-11"], reg, tmp_path / "f", lambda *_: pytest.fail("entró"), destino,
                         decir=lambda *_: None, hoy=HOY)
    assert r["estado"] == "completado" and len(destino.guardado) == 6 and len(reg.salidas()) == 6


def test_dos_facturas_y_un_recibo_que_falta_dejan_el_mes_a_medias(reg, tmp_path):
    for numero in ("1", "2"):
        bajar(reg, tmp_path / "f", "adobe:ana", "ana@empresa.test", numero)
    reg.anotar_recibo("adobe", "c2", "falta", motivo="No lo muestra.")
    r = entrega.entregar([cuenta("adobe:ana", "Ana", "ana@empresa.test")], ["2026-11"], reg, tmp_path / "f", lambda *_: {"estado": "completado"}, Destino(),
                         decir=lambda *_: None, hoy=HOY)
    assert (r["entregas"][0]["factura"], r["entregas"][0]["recibo"]) == ("en Drive", "falta")
    assert sum(1 for s in reg.salidas() if s["estado"] == "confirmada") == 3


def test_dos_empresas_con_el_mismo_proveedor_no_comparten_nada(reg, tmp_path):
    lista = tmp_path / "lista.txt"
    lista.write_text("adobe:ana = Ana [norte]\nadobe:beto = Beto [sur]\nadobe:caro = Caro\nadobe:dani = Dani [sur] ! sin acceso\n")
    assert entrega.leer_lista(lista) == ([("adobe:ana", "Ana"), ("adobe:beto", "Beto"), ("adobe:caro", "Caro")], [("adobe:dani", "Dani", "sin acceso")])
    reg.anotar_cuentas(entrega.leer_cuentas(lista))
    assert {c["cuenta"]: (c["empresa"], c["estado"]) for c in reg.cuentas()} == {
        "adobe:ana": ("norte", "activa"), "adobe:beto": ("sur", "activa"), "adobe:caro": (None, "activa"), "adobe:dani": ("sur", "pendiente")}
    bajar(reg, tmp_path / "f", "adobe:ana", "ana@norte.test", "1")
    bajar(reg, tmp_path / "f", "adobe:beto", "beto@sur.test", "2")
    entrega.entregar([cuenta("adobe:ana", "Ana", "ana@norte.test"), cuenta("adobe:beto", "Beto", "beto@sur.test")], ["2026-11"], reg, tmp_path / "f",
                     lambda *_: pytest.fail("entró"), Destino(), decir=lambda *_: None, hoy=HOY)
    assert {(s["empresa"], s["referencia"]) for s in reg.salidas()} == {("norte", "1"), ("sur", "2")}


def test_dos_cuentas_no_pueden_compartir_carpeta(tmp_path):
    lista = tmp_path / "lista.txt"
    lista.write_text("adobe:ana = Ana\nadobe:otra = ana\n")
    with pytest.raises(ValueError, match="misma carpeta"):
        entrega.leer_lista(lista)
    lista.write_text("adobe:ana = Ana\namazon:ana = Ana\n")  # en otro proveedor sí
    assert len(entrega.leer_lista(lista)[0]) == 2


def test_una_cuenta_bloqueada_no_detiene_a_las_demas(reg, tmp_path):
    bajar(reg, tmp_path / "f", "adobe:beto", "beto@sur.test", "2")
    r = entrega.entregar([cuenta("adobe:ana", "Ana", "ana@norte.test"), cuenta("adobe:beto", "Beto", "beto@sur.test")], ["2026-11"], reg, tmp_path / "f",
                         lambda *_: {"estado": "captcha"}, Destino(), decir=lambda *_: None, hoy=HOY)
    assert [(e["cuenta"], e["factura"]) for e in r["entregas"]] == [("Ana", "falta"), ("Beto", "en Drive")]


# --- El cambio de llave, siempre sobre una copia -----------------------------------------------------------------

def viejo(ruta):
    """Un registro como los de antes: la entrega solo se distingue por cuenta y mes."""
    with sqlite3.connect(ruta) as c:
        c.execute("CREATE TABLE entregas (cuenta TEXT NOT NULL, mes TEXT NOT NULL, factura TEXT, recibo TEXT, motivo TEXT, enlace_factura TEXT, "
                  "enlace_recibo TEXT, actualizada TEXT, proveedor TEXT, claves TEXT, PRIMARY KEY (cuenta, mes))")
        c.executemany("INSERT INTO entregas (cuenta, mes, factura, recibo, proveedor, claves) VALUES (?, ?, ?, ?, ?, ?)", [
            ("Ana", "2026-11", "en Drive", "en Drive", "adobe", "c1"), ("Ana", "2026-12", "aún no toca", "aún no toca", None, None),
            ("Beto", "2026-11", "falta", "falta", None, "c2")])
    r = Registro(ruta)
    r.guardar("adobe", "be…@x.test", "c2", {**FACTURA, "numero": "2", "fecha": "2026-11-23"}, "b.pdf")
    return r


def test_abrir_un_registro_viejo_no_le_cambia_la_llave_y_sigue_sirviendo(tmp_path):
    r = viejo(tmp_path / "v.sqlite")
    assert r.version() == 1 and len(r.entregas()) == 3
    r.anotar_situacion([fila("Ana", "adobe", factura="falta")])
    assert next(e for e in r.entregas() if (e["cuenta"], e["mes"]) == ("Ana", "2026-11"))["factura"] == "falta"
    r.anotar_situacion([fila("Ana", "amazon")])  # con la llave vieja no caben los dos: no se pisa, y se dice
    assert [e["proveedor"] for e in r.entregas() if e["mes"] == "2026-11" and e["cuenta"] == "Ana"] == ["adobe"]
    assert "llave" in r.novedades()[-1]["mensaje"]


def test_la_migracion_conserva_todo_y_se_puede_revertir(tmp_path):
    ruta = tmp_path / "v.sqlite"
    antes = viejo(ruta).entregas()
    original = ruta.read_bytes()
    r = migrar.migrar(ruta, tmp_path / "copia.sqlite", proveedor="adobe")
    assert ruta.read_bytes() == original  # el de origen no se toca
    assert (r["estado"], r["antes"]["entregas"], r["despues"]["entregas"], r["integridad"]) == ("completado", 3, 3, "ok")
    assert (r["proveedor_por_sus_facturas"], r["proveedor_por_defecto"]) == (1, 1)
    nuevo = Registro(tmp_path / "copia.sqlite")
    assert nuevo.version() == 2 and {e["proveedor"] for e in nuevo.entregas()} == {"adobe"}
    assert {(e["cuenta"], e["mes"], e["factura"]) for e in nuevo.entregas()} == {(e["cuenta"], e["mes"], e["factura"]) for e in antes}
    nuevo.anotar_situacion([fila("Ana", "amazon")])
    assert len(nuevo.entregas()) == 4
    nuevo._sql("DELETE FROM entregas WHERE proveedor = 'amazon'")
    v = migrar.revertir(tmp_path / "copia.sqlite", tmp_path / "vuelta.sqlite")
    assert v["estado"] == "completado" and Registro(tmp_path / "vuelta.sqlite").version() == 1
    assert {(e["cuenta"], e["mes"], e["factura"]) for e in Registro(tmp_path / "vuelta.sqlite").entregas()} == {(e["cuenta"], e["mes"], e["factura"]) for e in antes}


def test_revertir_se_niega_si_perderia_datos(tmp_path):
    r = Registro(tmp_path / "n.sqlite")
    r.anotar_situacion([fila("Ana", "adobe"), fila("Ana", "amazon")])
    v = migrar.revertir(tmp_path / "n.sqlite", tmp_path / "vuelta.sqlite")
    assert v["estado"] == "bloqueado" and not (tmp_path / "vuelta.sqlite").exists()


def test_la_migracion_no_adivina_ni_escribe_encima(tmp_path):
    ruta = tmp_path / "v.sqlite"
    viejo(ruta)
    r = migrar.migrar(ruta, tmp_path / "copia.sqlite")  # sin decir de quién son las que no lo dicen
    assert r["estado"] == "bloqueado" and r["ambiguas"] == 1 and not (tmp_path / "copia.sqlite").exists()
    with pytest.raises(ValueError):
        migrar.migrar(ruta, ruta, proveedor="adobe")
    shutil.copy(ruta, tmp_path / "ya.sqlite")
    with pytest.raises(ValueError):
        migrar.migrar(ruta, tmp_path / "ya.sqlite", proveedor="adobe")


def test_la_migracion_avisa_si_dos_cuentas_se_ven_igual(tmp_path):
    ruta = tmp_path / "v.sqlite"
    r = viejo(ruta)
    for texto in ("adobe:ana", "adobe:andres"):
        corrida.con_traza(r, texto, lambda _: {"estado": "completado", "cuenta": "an…@x.test"})
    assert migrar.migrar(ruta, tmp_path / "c.sqlite", proveedor="adobe")["cuentas_que_se_ven_igual"] == 1
