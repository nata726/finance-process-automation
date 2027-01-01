"""Varias cuentas del mismo proveedor: «adobe» es la cuenta de siempre y «adobe:teamadmin», otra.

Cada cuenta tiene su ítem del Llavero, su perfil de Chrome y su puerto, para que el sitio la reconozca y no pida
código cada vez. Sin navegador ni Llavero: solo nombres y carpetas.
"""

import pytest

from integraciones.cuentas import correr


@pytest.fixture
def casa(tmp_path, monkeypatch):
    monkeypatch.setattr(correr.Path, "home", lambda: tmp_path)
    monkeypatch.setattr(correr, "_libre", lambda puerto: True)
    return tmp_path


def test_separa_el_proveedor_y_la_cuenta():
    assert correr.separar("adobe") == ("adobe", "")
    assert correr.separar("adobe:teamadmin") == ("adobe", "teamadmin")


@pytest.mark.parametrize("texto", ["adobe", "adobe:teamadmin", "adobe:info", "adobe:ed-2"])
def test_acepta_cuentas_con_nombre_simple(texto):
    assert correr.valido(texto)


@pytest.mark.parametrize("texto", ["otro", "adobe:", "adobe:../x", "adobe:Team Admin", "adobe:a/b", "adobe:" + "x" * 40])
def test_rechaza_proveedores_desconocidos_y_nombres_raros(texto):
    assert not correr.valido(texto)


def test_cada_cuenta_tiene_su_llavero_su_perfil_y_su_puerto(casa):
    sm = correr.ventana("adobe")
    team = correr.ventana("adobe:teamadmin")
    info = correr.ventana("adobe:info")
    assert sm["llavero"] == "finanzas-adobe" and team["llavero"] == "finanzas-adobe-teamadmin"
    assert sm["perfil"] == casa / "hermes-adobe" / "chrome"
    assert team["perfil"] == casa / "hermes-adobe" / "teamadmin" / "chrome"
    assert sm["puerto"] == correr.PUERTO
    assert len({sm["puerto"], team["puerto"], info["puerto"]}) == 3


def test_el_puerto_de_una_cuenta_no_cambia_entre_corridas(casa):
    primero = correr.ventana("adobe:teamadmin")["puerto"]
    correr.ventana("adobe:info")
    assert correr.ventana("adobe:teamadmin")["puerto"] == primero
