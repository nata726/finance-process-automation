"""La agenda del supervisor: una descarga de facturas por proveedor al día, a su hora, sin n8n ni túnel.

Si la descarga no termina, no se repite ese día (nunca se reintenta un ingreso solo) y se avisa una vez.
"""

from datetime import datetime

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
    assert servicio.pedidos == [{"ruta": "facturas", "proveedor": "adobe"}]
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
