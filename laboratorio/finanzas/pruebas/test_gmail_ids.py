"""El supervisor solo lista los ids de la etiqueta autorizada: nunca descarga un correo."""

import gmail
import pytest


def test_lista_solo_los_ids_de_la_etiqueta(monkeypatch):
    pedidos = []

    def pedir(url, datos=None, token=None):
        pedidos.append(url)
        if url.endswith("/token"):
            return {"access_token": "token-de-prueba"}
        if url.endswith("/labels"):
            return {"labels": [{"name": "Finanzas-Prueba", "id": "Label_7"}, {"name": "Otra", "id": "Label_8"}]}
        return {"messages": [{"id": "abc123", "threadId": "t1"}, {"id": "def456", "threadId": "t2"}]}
    monkeypatch.setattr(gmail, "_pedir", pedir)
    ids = gmail.ids_de_etiqueta({"refresh_token": "r", "client_id": "c", "client_secret": "s"}, "Finanzas-Prueba", dias=2)
    assert ids == ["abc123", "def456"]
    listado = pedidos[-1]
    assert "labelIds=Label_7" in listado and "newer_than%3A2d" in listado
    assert not any("format=" in u or "/messages/" in u for u in pedidos)  # nunca abre un mensaje


def test_sin_la_etiqueta_no_lista_nada(monkeypatch):
    monkeypatch.setattr(gmail, "_pedir", lambda url, datos=None, token=None: (
        {"access_token": "t"} if url.endswith("/token") else {"labels": []}))
    with pytest.raises(gmail.SinPermiso):
        gmail.ids_de_etiqueta({"refresh_token": "r"}, "Finanzas-Prueba")
