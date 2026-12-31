"""La agenda del supervisor: una descarga de facturas por proveedor al día, a su hora, sin n8n ni túnel.

Si la descarga no termina, no se repite ese día (nunca se reintenta un ingreso solo) y se avisa una vez.
"""

from datetime import datetime

import pytest
from test_supervisor import N8n, Servicio

import supervisor


class ConFacturas(Servicio):
    def __init__(self, facturas=None, **otros):
        super().__init__(**otros)
        self.pedidos, self.facturas = [], facturas or []

    def __call__(self, metodo, ruta, **opciones):
        if metodo == "POST" and ruta == "/trabajos":
            self.pedidos.append(opciones.get("data"))
            return {"trabajo": f"f-{len(self.pedidos)}", "estado": "en_proceso"}
        respuesta = super().__call__(metodo, ruta, **opciones)
        if ruta == "/trabajos":
            respuesta["facturas"] = self.facturas
        return respuesta


def _con_agenda(tmp_path, servicio, hora, agenda=(("adobe", 7),)):
    avisos = []
    s = supervisor.Supervisor(tmp_path / "supervision.sqlite", pedir=servicio, ordenar=N8n(), avisar_mac=avisos.append,
                              analizar=lambda h: "", chrome=lambda: True, ahora=lambda: hora, agenda=agenda)
    return s, avisos


def test_a_su_hora_pide_las_facturas_una_sola_vez_al_dia(tmp_path):
    servicio = ConFacturas()
    s, _ = _con_agenda(tmp_path, servicio, datetime(2026, 12, 22, 7, 5))
    informe = s.ciclo()
    s.ciclo()
    assert servicio.pedidos == [{"ruta": "facturas", "proveedor": "adobe", "clave": "adobe:2026-12-22"}]
    assert {"accion": "facturas", "trabajo": "f-1", "ok": True} in informe["acciones"]
    otro_dia, _ = _con_agenda(tmp_path, servicio, datetime(2026, 12, 23, 7, 1))
    otro_dia.ciclo()
    assert len(servicio.pedidos) == 2


def test_antes_de_la_hora_no_pide_nada(tmp_path):
    servicio = ConFacturas()
    s, _ = _con_agenda(tmp_path, servicio, datetime(2026, 12, 22, 6, 59))
    s.ciclo()
    assert servicio.pedidos == []


def test_cuando_pregunta_el_modelo_o_el_servicio_cae_no_pide(tmp_path):
    servicio = ConFacturas()
    s, _ = _con_agenda(tmp_path, servicio, datetime(2026, 12, 22, 8, 0))
    s.ciclo(recuperar=False, avisar=False)
    caido = ConFacturas(sano=False)
    s2, _ = _con_agenda(tmp_path / "otro", caido, datetime(2026, 12, 22, 8, 0))
    s2.ciclo()
    assert servicio.pedidos == [] and caido.pedidos == []


def test_si_la_descarga_no_termina_no_se_repite_y_se_avisa_una_vez(tmp_path):
    servicio = ConFacturas(facturas=[{"trabajo": "f-1", "proveedor": "adobe", "estado": "detenido",
                                      "mensaje": "El código de verificación no llegó a tiempo.",
                                      "creado": "2026-12-22T12:05:00+00:00"}])
    s, avisos = _con_agenda(tmp_path, servicio, datetime(2026, 12, 22, 7, 5))
    s.ciclo()
    informe = s.ciclo()
    assert len(servicio.pedidos) == 1
    assert any("no llegó a tiempo" in h["texto"] for h in informe["hallazgos"])
    assert len(avisos) <= 1


def test_la_agenda_sale_del_entorno(monkeypatch):
    monkeypatch.setenv("FACTURAS_AGENDA", "adobe@7, otro@9")
    assert supervisor.agenda_del_entorno() == (("adobe", 7), ("otro", 9))
    monkeypatch.delenv("FACTURAS_AGENDA")
    assert supervisor.agenda_del_entorno() == ()


def test_la_agenda_admite_varias_cuentas_del_mismo_proveedor(tmp_path, monkeypatch):
    monkeypatch.setenv("FACTURAS_AGENDA", "adobe@7, adobe:teamadmin@7")
    agenda = supervisor.agenda_del_entorno()
    assert agenda == (("adobe", 7), ("adobe:teamadmin", 7))
    servicio = ConFacturas()
    s, _ = _con_agenda(tmp_path, servicio, datetime(2026, 12, 22, 7, 5), agenda)
    s.ciclo()
    s.ciclo()
    assert [p["proveedor"] for p in servicio.pedidos] == ["adobe", "adobe:teamadmin"]


class UnaALaVez(ConFacturas):
    """Como el servicio real: mientras hay una descarga en curso, la siguiente espera su turno."""

    def __init__(self, **otros):
        super().__init__(**otros)
        self.ocupado = False

    def __call__(self, metodo, ruta, **opciones):
        if metodo == "POST" and ruta == "/trabajos" and self.ocupado:
            return {"trabajo": "f-1", "estado": "espera_turno"}
        respuesta = super().__call__(metodo, ruta, **opciones)
        if metodo == "POST" and ruta == "/trabajos":
            self.ocupado = True
        return respuesta


def test_si_otra_descarga_esta_en_curso_la_cuenta_espera_al_siguiente_ciclo(tmp_path):
    servicio = UnaALaVez()
    s, _ = _con_agenda(tmp_path, servicio, datetime(2026, 12, 22, 7, 5), (("adobe", 7), ("adobe:teamadmin", 7)))
    s.ciclo()
    assert [p["proveedor"] for p in servicio.pedidos] == ["adobe"]
    servicio.ocupado = False
    s.ciclo()
    s.ciclo()
    assert [p["proveedor"] for p in servicio.pedidos] == ["adobe", "adobe:teamadmin"]


def test_si_se_corta_despues_de_pedir_vuelve_con_la_misma_clave(tmp_path):
    class SeCorta(ConFacturas):
        def __call__(self, metodo, ruta, **opciones):
            respuesta = super().__call__(metodo, ruta, **opciones)
            if metodo == "POST" and len(self.pedidos) == 1:
                raise ConnectionError("se cortó después de recibir el pedido")
            return respuesta

    servicio = SeCorta()
    s, _ = _con_agenda(tmp_path, servicio, datetime(2026, 12, 22, 7, 5))
    with pytest.raises(ConnectionError):
        s.ciclo()
    s.ciclo()
    s.ciclo()
    assert [p["clave"] for p in servicio.pedidos] == ["adobe:2026-12-22"] * 2  # el servicio responde con el mismo trabajo


# --- La agenda semanal: el lote de categorías para QuickBooks, los lunes -----------------------------------------

class ConCategorias(ConFacturas):
    def __call__(self, metodo, ruta, **opciones):
        if metodo == "POST" and ruta == "/trabajos" and (opciones.get("data") or {}).get("ruta") == "categorias":
            self.pedidos.append(opciones.get("data"))
            return {"trabajo": "c-1", "estado": "esperando_aprobacion", "resumen": {"cambiar": 2, "sin_par": 1}}
        return super().__call__(metodo, ruta, **opciones)


def _semanal(tmp_path, servicio, hora, n8n=None):
    return supervisor.Supervisor(tmp_path / "supervision.sqlite", pedir=servicio, ordenar=n8n or N8n(),
                                 avisar_mac=lambda _t: None, analizar=lambda h: "", chrome=lambda: True,
                                 ahora=lambda: hora, lunes_categorias=6)


def test_el_lunes_a_su_hora_prepara_el_lote_una_vez_y_avisa_sin_importes(tmp_path):
    servicio, n8n = ConCategorias(), N8n()
    lunes = datetime(2026, 12, 21, 6, 5)
    s = _semanal(tmp_path, servicio, lunes, n8n)
    informe = s.ciclo()
    s.ciclo()
    assert servicio.pedidos == [{"ruta": "categorias"}]
    assert {"accion": "categorias", "trabajo": "c-1", "ok": True} in informe["acciones"]
    assert ("notificar", "c-1") in n8n.ordenes and n8n.ordenes.count(("notificar", "c-1")) == 1
    martes = _semanal(tmp_path, servicio, datetime(2026, 12, 22, 9, 0))
    martes.ciclo()
    assert len(servicio.pedidos) == 1  # la misma semana no se repite


def test_antes_de_la_hora_del_lunes_no_prepara_y_a_la_semana_siguiente_si(tmp_path):
    servicio = ConCategorias()
    _semanal(tmp_path, servicio, datetime(2026, 12, 21, 5, 59)).ciclo()
    assert servicio.pedidos == []
    _semanal(tmp_path, servicio, datetime(2026, 12, 21, 6, 0)).ciclo()
    _semanal(tmp_path, servicio, datetime(2026, 12, 28, 6, 30)).ciclo()
    assert len(servicio.pedidos) == 2


def test_si_el_equipo_estuvo_apagado_el_lunes_lo_prepara_cuando_vuelve_esa_semana(tmp_path):
    servicio = ConCategorias()
    _semanal(tmp_path, servicio, datetime(2026, 12, 23, 10, 0)).ciclo()  # miércoles
    assert servicio.pedidos == [{"ruta": "categorias"}]


def test_el_supervisor_solo_prepara_nunca_decide_y_cuando_pregunta_el_modelo_ni_eso(tmp_path):
    servicio = ConCategorias()
    s = _semanal(tmp_path, servicio, datetime(2026, 12, 21, 7, 0))
    s.ciclo(recuperar=False, avisar=False)
    assert servicio.pedidos == []
    s.ciclo()
    assert all(isinstance(p, dict) and p.get("ruta") == "categorias" for p in servicio.pedidos)  # ningún pedido de decisión


def test_la_hora_del_lunes_sale_del_entorno(monkeypatch):
    monkeypatch.setenv("CATEGORIAS_LUNES_HORA", "6")
    assert supervisor.lunes_del_entorno() == 6
    monkeypatch.delenv("CATEGORIAS_LUNES_HORA")
    assert supervisor.lunes_del_entorno() is None


def test_la_entrega_a_drive_se_pide_una_vez_al_dia(tmp_path):
    servicio = ConFacturas()
    s, _ = _con_agenda(tmp_path, servicio, datetime(2027, 1, 1, 8, 5), agenda=(("adobe:entrega", 8),))
    s.ciclo()
    s.ciclo()
    assert servicio.pedidos == [{"ruta": "facturas", "proveedor": "adobe:entrega", "clave": "adobe:entrega:2027-01-01"}]


# --- Retomar lo que cortó un reinicio ---------------------------------------------------------------------------------

def _cortado(creado="2026-12-22T06:00:00", estado="interrumpido"):
    return {"trabajo": "f-9", "proveedor": "adobe:entrega", "estado": estado, "mensaje": "Se cortó.", "creado": creado}


def test_retoma_lo_interrumpido_y_lo_anota(tmp_path):
    servicio = ConFacturas(facturas=[_cortado()])
    s, _ = _con_agenda(tmp_path, servicio, datetime(2026, 12, 22, 7, 5), agenda=())
    assert s.ciclo(en_seco=True)["haria"] == [{"accion": "retomar", "trabajo": "f-9"}] and servicio.pedidos == []
    s.ciclo(recuperar=False, avisar=False)
    assert servicio.pedidos == []
    informe = s.ciclo()
    assert servicio.pedidos == [{"ruta": "facturas", "retomar": "f-9"}]
    assert {"accion": "retomar", "trabajo": "f-9", "ok": True} in informe["acciones"]


@pytest.mark.parametrize("trabajo", [_cortado(creado="2026-12-20T06:00:00"), _cortado(estado="detenido"), _cortado(estado="completado")])
def test_no_retoma_lo_viejo_ni_lo_que_termino(tmp_path, trabajo):
    servicio = ConFacturas(facturas=[trabajo])
    s, _ = _con_agenda(tmp_path, servicio, datetime(2026, 12, 22, 7, 5), agenda=())
    s.ciclo()
    assert servicio.pedidos == []


def test_cada_ciclo_deja_su_senal_y_en_seco_no(tmp_path):
    class ConLatido(ConFacturas):
        latidos = 0

        def __call__(self, metodo, ruta, **opciones):
            if ruta == "/latido":
                self.latidos += 1
                return {"ok": True}
            return super().__call__(metodo, ruta, **opciones)
    servicio = ConLatido()
    s, _ = _con_agenda(tmp_path, servicio, datetime(2026, 12, 22, 7, 5), agenda=())
    s.ciclo(en_seco=True)
    s.ciclo(recuperar=False, avisar=False)
    assert servicio.latidos == 0
    s.ciclo()
    assert servicio.latidos == 1
