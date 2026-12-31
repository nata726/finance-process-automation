"""El supervisor: revisa el proceso sin n8n y sin modelo, recupera solo lo seguro y avisa una vez."""

from datetime import datetime, timedelta

import pytest

import supervisor

AHORA = datetime(2026, 12, 18, 10, 0, 0)


class Servicio:
    """Imita las respuestas del servicio de Finanzas."""

    def __init__(self, sano=True, trabajos=None, millas=None, eventos=None):
        self.sano, self.trabajos, self.millas, self.eventos = sano, trabajos or [], millas or [], eventos or []

    def __call__(self, metodo, ruta, **opciones):
        if not self.sano:
            return {"error": "El servicio no responde."}
        if ruta == "/salud":
            return {"ok": True}
        if ruta == "/trabajos":
            return {"trabajos": self.trabajos, "millas": self.millas}
        if ruta == "/eventos":
            tipo = (opciones.get("params") or {}).get("tipo")
            return {"eventos": [e for e in self.eventos if not tipo or e.get("tipo", "error") == tipo]}
        raise AssertionError(ruta)


class N8n:
    def __init__(self, responde=True):
        self.ordenes, self.responde = [], responde

    def __call__(self, accion, trabajo="", mensaje=""):
        self.ordenes.append((accion, trabajo))
        return {"estado": "recibida"} if self.responde else {"error": "n8n no responde"}


def _supervisor(tmp_path, servicio=None, n8n=None, gmail=None, **otros):
    avisos_mac, analisis = [], []
    s = supervisor.Supervisor(
        tmp_path / "supervision.sqlite", pedir=servicio or Servicio(), ordenar=n8n or N8n(),
        gmail_ids=gmail, avisar_mac=avisos_mac.append, analizar=lambda h: analisis.append(h) or "Causa probable.",
        chrome=lambda: True, **otros)
    return s, avisos_mac, analisis


def test_si_todo_esta_bien_registra_el_ciclo_sin_acciones(tmp_path):
    n8n = N8n()
    s, avisos, analisis = _supervisor(tmp_path, n8n=n8n, ahora=lambda: AHORA)
    informe = s.ciclo()
    assert informe["estado"] == "ok" and informe["hallazgos"] == [] and informe["acciones"] == []
    assert n8n.ordenes == [] and avisos == [] and analisis == []
    assert s.informe()["ultimo_ciclo"]["estado"] == "ok"


def test_si_el_servicio_cae_avisa_aunque_n8n_tampoco_responda(tmp_path):
    n8n = N8n(responde=False)
    s, avisos, _ = _supervisor(tmp_path, servicio=Servicio(sano=False), n8n=n8n, ahora=lambda: AHORA)
    informe = s.ciclo()
    assert informe["estado"] == "falla"
    assert ("notificar", "") in n8n.ordenes
    assert avisos and "servicio" in avisos[0]


def test_un_correo_sin_procesar_ordena_leer_una_vez_por_hora(tmp_path):
    reloj = {"t": AHORA}
    n8n = N8n()
    s, _, _ = _supervisor(tmp_path, n8n=n8n, gmail=lambda: ["g1"], ahora=lambda: reloj["t"])
    s.ciclo()  # primera vez que se ve: todavía no es un pendiente
    assert n8n.ordenes == []
    reloj["t"] = AHORA + timedelta(minutes=31)
    assert s.ciclo()["correos"]["pendientes"] == ["g1"]
    assert n8n.ordenes == [("leer_correo", "")]
    reloj["t"] = AHORA + timedelta(minutes=45)
    s.ciclo()
    assert n8n.ordenes == [("leer_correo", "")]  # no se repite dentro de la hora
    reloj["t"] = AHORA + timedelta(minutes=95)
    s.ciclo()
    assert n8n.ordenes.count(("leer_correo", "")) == 2


def test_un_correo_ya_procesado_no_es_pendiente(tmp_path):
    servicio = Servicio(eventos=[{"tipo": "entrada", "mensaje_id": "g1", "trabajo": "t-1",
                                  "hora": "2026-12-18T09:00:00Z"}])
    reloj = {"t": AHORA}
    s, _, _ = _supervisor(tmp_path, servicio=servicio, gmail=lambda: ["g1"], ahora=lambda: reloj["t"])
    s.ciclo()
    reloj["t"] = AHORA + timedelta(hours=2)
    assert s.ciclo()["correos"] == {"estado": "conectado", "en_etiqueta": 1, "procesados": 1, "pendientes": []}


def test_sin_permiso_de_gmail_lo_dice_sin_tratarlo_como_falla(tmp_path):
    s, _, _ = _supervisor(tmp_path, gmail=None, ahora=lambda: AHORA)
    informe = s.ciclo()
    assert informe["correos"]["estado"] == "sin_conectar" and informe["estado"] == "ok"


def test_una_notificacion_fallida_se_reenvia_una_sola_vez(tmp_path):
    servicio = Servicio(eventos=[{"tipo": "notificacion", "estado": "fallida", "trabajo": "m-1",
                                  "hora": "2026-12-18T09:50:00Z"}])
    n8n = N8n()
    s, _, _ = _supervisor(tmp_path, servicio=servicio, n8n=n8n, ahora=lambda: AHORA)
    s.ciclo()
    s.ciclo()
    assert n8n.ordenes.count(("reenviar", "m-1")) == 1


def test_un_trabajo_colgado_no_se_reintenta_y_se_avisa_una_vez(tmp_path):
    servicio = Servicio(millas=[{"trabajo": "m-2", "estado": "en_proceso", "creado": "2026-12-18T09:00:00"}])
    n8n = N8n()
    s, _, analisis = _supervisor(tmp_path, servicio=servicio, n8n=n8n, ahora=lambda: AHORA)
    informe = s.ciclo()
    assert informe["estado"] == "atencion"
    assert any("m-2" in h["texto"] for h in informe["hallazgos"])
    s.ciclo()
    assert all(accion in ("notificar",) for accion, _ in n8n.ordenes)  # nunca relanza millas
    assert n8n.ordenes.count(("notificar", "")) == 1 and len(analisis) == 1


def test_cuando_pregunta_el_modelo_no_recupera_ni_avisa(tmp_path):
    servicio = Servicio(eventos=[{"tipo": "notificacion", "estado": "fallida", "trabajo": "m-1",
                                  "hora": "2026-12-18T09:50:00Z"}])
    n8n = N8n()
    s, avisos, analisis = _supervisor(tmp_path, servicio=servicio, n8n=n8n, ahora=lambda: AHORA)
    informe = s.ciclo(recuperar=False, avisar=False)
    assert informe["hallazgos"] and n8n.ordenes == [] and avisos == [] and analisis == []


def test_el_informe_del_dia_cuenta_la_actividad_de_n8n(tmp_path):
    servicio = Servicio(eventos=[
        {"tipo": "entrada", "mensaje_id": "g1", "hora": "2026-12-18T08:00:00Z"},
        {"tipo": "entrada", "mensaje_id": "g2", "hora": "2026-12-18T08:05:00Z"},
        {"tipo": "notificacion", "estado": "enviada", "hora": "2026-12-18T08:06:00Z"},
        {"tipo": "ejecucion", "estado": "fin", "hora": "2026-12-18T08:07:00Z"},
        {"tipo": "error", "nodo": "Enviar al agente", "hora": "2026-12-18T08:08:00Z"}])
    s, _, _ = _supervisor(tmp_path, servicio=servicio, ahora=lambda: AHORA)
    s.ciclo()
    dia = s.informe()["hoy"]
    assert dia == {"ciclos": 1, "entradas": 2, "notificaciones_enviadas": 1, "notificaciones_fallidas": 0,
                   "ejecuciones": 1, "errores": 1, "acciones": 0}


def test_un_aviso_fallido_sin_trabajo_no_se_reenvia_y_se_avisa(tmp_path):
    servicio = Servicio(eventos=[{"tipo": "notificacion", "estado": "fallida", "trabajo": "", "nodo": "Avisar la ruta",
                                  "hora": "2026-12-18T09:50:00Z"}])
    n8n = N8n()
    s, _, _ = _supervisor(tmp_path, servicio=servicio, n8n=n8n, ahora=lambda: AHORA)
    informe = s.ciclo()
    assert ("reenviar", "") not in n8n.ordenes
    assert any("Avisar la ruta" in h["texto"] for h in informe["hallazgos"])


def test_vigilar_repite_el_ciclo_y_un_fallo_no_lo_detiene(tmp_path):
    s, _, _ = _supervisor(tmp_path, ahora=lambda: AHORA)
    esperas, llamadas = [], []
    original = s.ciclo

    def ciclo_que_falla_una_vez():
        llamadas.append(1)
        if len(llamadas) == 2:
            raise RuntimeError("falla de prueba")
        return original()
    s.ciclo = ciclo_que_falla_una_vez
    supervisor.vigilar(s, cada=900, veces=3, dormir=esperas.append)
    assert len(llamadas) == 3 and esperas == [900, 900]


# --- En seco: mira y dice lo que haría, sin hacerlo --------------------------------------------------------------

class Anota(Servicio):
    """Como `Servicio`, pero guarda cada llamada para comprobar que no se pidió nada."""

    def __init__(self, **datos):
        super().__init__(**datos)
        self.llamadas = []

    def __call__(self, metodo, ruta, **opciones):
        self.llamadas.append((metodo, ruta))
        return super().__call__(metodo, ruta, **opciones)


def _no_debe_llamarse(*_a, **_k):
    raise AssertionError("en seco no se consulta nada fuera del servicio local")


def test_en_seco_no_ordena_no_pide_no_avisa_y_no_deja_registro(tmp_path):
    # Viernes a las 10: la agenda de facturas (desde las 7) y el lote semanal (lunes a las 6) ya tocarían.
    servicio = Anota(eventos=[{"tipo": "notificacion", "estado": "fallida", "trabajo": "m-1", "hora": "2026-12-18T09:00:00",
                               "nodo": "Avisar"}])
    n8n = N8n()
    s, avisos, analisis = _supervisor(tmp_path, servicio=servicio, n8n=n8n, gmail=_no_debe_llamarse,
                                      tunel=_no_debe_llamarse, ahora=lambda: AHORA, agenda=(("adobe", 7),),
                                      lunes_categorias=6)
    informe = s.ciclo(en_seco=True)
    assert informe["en_seco"] is True
    assert n8n.ordenes == [] and avisos == [] and analisis == [] and "aviso" not in informe
    assert all(metodo == "GET" for metodo, _ruta in servicio.llamadas)
    assert {"accion": "facturas", "proveedor": "adobe"} in informe["haria"]
    assert {"accion": "categorias"} in informe["haria"]
    assert {"accion": "reenviar", "trabajo": "m-1"} in informe["haria"]
    assert informe["acciones"] == [] and informe["correos"] == {"estado": "sin_revisar"}
    resumen = s.informe()
    assert resumen["ultimo_ciclo"] is None and resumen["hoy"]["ciclos"] == 0 and resumen["hoy"]["acciones"] == 0


def test_el_mismo_ciclo_sin_el_modo_en_seco_si_actua(tmp_path):
    servicio, n8n = Anota(), N8n()
    s, _avisos, _analisis = _supervisor(tmp_path, servicio=servicio, n8n=n8n, ahora=lambda: AHORA, agenda=(("adobe", 7),))
    informe = s.ciclo()
    assert ("POST", "/trabajos") in servicio.llamadas and "en_seco" not in informe


# --- Servicio apagado: es un hallazgo, no una caída del supervisor ---------------------------------------------

def _apagado(*_a, **_k):
    raise ConnectionError("conexión rechazada")


def test_si_el_servicio_esta_apagado_el_ciclo_lo_informa_y_no_se_cae(tmp_path):
    n8n = N8n(responde=False)
    s, avisos, _ = _supervisor(tmp_path, servicio=_apagado, n8n=n8n, ahora=lambda: AHORA)
    informe = s.ciclo()
    assert informe["estado"] == "falla" and informe["hallazgos"][0]["clave"] == "servicio"
    assert avisos and "servicio" in avisos[0]


def test_el_informe_responde_aunque_el_servicio_este_apagado(tmp_path):
    s, _avisos, _ = _supervisor(tmp_path, servicio=_apagado, ahora=lambda: AHORA)
    resumen = s.informe()
    assert resumen["servicio"] == "no responde" and resumen["hoy"]["ciclos"] == 0


# --- Armado en seco: sin las piezas que actúan -------------------------------------------------------------------

def test_en_seco_el_supervisor_se_arma_sin_nada_que_pueda_actuar(tmp_path, monkeypatch):
    import herramientas
    monkeypatch.setenv("SUPERVISION_DB", str(tmp_path / "supervision.sqlite"))
    monkeypatch.setenv("GMAIL_ETIQUETA", "Finanzas-Prueba")
    monkeypatch.setenv("SUPERVISOR_TUNEL_URL", "https://tunel.invalid")
    monkeypatch.setenv("FACTURAS_AGENDA", "adobe@7")
    monkeypatch.setattr(herramientas.conexion, "pedir", lambda metodo, ruta, **_k: {"ok": True, "pidio": (metodo, ruta)})
    s = supervisor.desde_el_entorno(en_seco=True)
    assert s.gmail_ids is None and s.tunel is None and s.analizar is None and s.avisar_mac is None
    assert s.agenda == (("adobe", 7),)
    assert s.pedir("GET", "/salud")["ok"] is True
    with pytest.raises(RuntimeError):
        s.pedir("POST", "/trabajos", data={"ruta": "facturas", "proveedor": "adobe"})
    with pytest.raises(RuntimeError):
        s.ordenar("notificar", "", "hola")


# --- La orden de terminal ----------------------------------------------------------------------------------------

def test_la_orden_ciclo_en_seco_arma_y_corre_el_ciclo_en_seco(monkeypatch, capsys):
    pedido = {}

    class Falso:
        def ciclo(self, **opciones):
            pedido["ciclo"] = opciones
            return {"en_seco": True}

    def armar(**opciones):
        pedido["armado"] = opciones
        return Falso()

    monkeypatch.setattr(supervisor, "desde_el_entorno", armar)
    supervisor.main(["ciclo", "--en-seco"])
    assert pedido == {"armado": {"en_seco": True}, "ciclo": {"en_seco": True}}
    assert '"en_seco": true' in capsys.readouterr().out


def test_en_seco_solo_vale_para_un_ciclo_no_para_vigilar(monkeypatch):
    monkeypatch.setattr(supervisor, "desde_el_entorno", _no_debe_llamarse)
    with pytest.raises(SystemExit):
        supervisor.main(["vigilar", "--en-seco"])

