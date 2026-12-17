"""El servicio que llama n8n: recibe el archivo, escribe en la copia, espera la aprobación y la aplica.

Todo con datos de prueba. Cada prueba arranca con una carpeta vacía, como un contenedor nuevo.
"""

import re
from datetime import date

import pytest
from starlette.testclient import TestClient

from datos_ficticios import DATOS
from inventario import leer_hoja
from servicio.app import crear_app
from t4 import huella

CLAVE = "clave-de-prueba-que-no-sirve-fuera"
CON_CLAVE = {"Authorization": f"Bearer {CLAVE}"}
HOY = date(2026, 12, 15)
TARJETA = (DATOS / "evaluacion" / "tarjeta.csv").read_bytes()
CORRIENTE = (DATOS / "evaluacion" / "corriente.csv").read_bytes()


def abrir(base):
    return TestClient(crear_app(base, CLAVE, hoy=lambda: HOY))


def subir(cliente, contenido=TARJETA, nombre="tarjeta-diciembre.csv", **campos):
    return cliente.post("/trabajos", headers=CON_CLAVE, data={"ruta": "movimientos", **campos},
                        files={"archivo": (nombre, contenido, "text/csv")})


def decidir(cliente, trabajo, accion, huella_):
    return cliente.post(f"/trabajos/{trabajo}/decision", headers=CON_CLAVE,
                        json={"accion": accion, "huella": huella_})


def ids(base):
    copia = base / "caso" / "salida" / "copia.xlsx"
    datos = leer_hoja(copia, "Movimientos").filas
    return sorted(datos[n]["A"] for n in datos if n > 1 and datos[n].get("A"))


@pytest.fixture
def base(tmp_path):
    return tmp_path / "agente"


def test_sin_clave_no_responde(base):
    cliente = abrir(base)
    assert cliente.post("/trabajos", data={"ruta": "erp"}).status_code == 401
    assert cliente.get("/trabajos/x", headers={"Authorization": "Bearer otra"}).status_code == 401
    assert cliente.get("/salud").status_code == 200


def test_archivo_nuevo_queda_esperando_aprobacion(base):
    cliente = abrir(base)
    respuesta = subir(cliente)
    assert respuesta.status_code == 200, respuesta.text
    cuerpo = respuesta.json()
    assert cuerpo["estado"] == "esperando_aprobacion"
    assert cuerpo["resumen"]["escritas"] == 2
    assert {"M-002", "M-003"} <= set(ids(base))
    copia = cliente.get(f"/trabajos/{cuerpo['trabajo']}/copia", headers=CON_CLAVE)
    assert copia.status_code == 200
    assert copia.content == (base / "caso" / "salida" / "copia.xlsx").read_bytes()
    # La respuesta no lleva importes: n8n la reenvía por correo.
    assert '"importe"' not in respuesta.text and '"descripcion"' not in respuesta.text
    assert not re.search(r"-?\d+\.\d{2}\b", respuesta.text)


def test_el_mismo_archivo_no_se_procesa_dos_veces(base):
    cliente = abrir(base)
    primero = subir(cliente).json()
    antes = ids(base)
    otra_vez = subir(cliente, nombre="copia de tarjeta.csv").json()
    assert otra_vez["trabajo"] == primero["trabajo"] and otra_vez["repetido"] is True
    decidir(cliente, primero["trabajo"], "aprobar", primero["huella"])
    despues = subir(cliente).json()
    assert despues["trabajo"] == primero["trabajo"] and despues["estado"] == "aprobado"
    assert ids(base) == antes


def test_aprobar_con_la_huella_correcta(base):
    cliente = abrir(base)
    trabajo = subir(cliente).json()
    respuesta = decidir(cliente, trabajo["trabajo"], "aprobar", trabajo["huella"])
    assert respuesta.status_code == 200, respuesta.text
    assert respuesta.json()["estado"] == "aprobado"
    assert cliente.get(f"/trabajos/{trabajo['trabajo']}", headers=CON_CLAVE).json()["estado"] == "aprobado"
    assert decidir(cliente, trabajo["trabajo"], "aprobar", trabajo["huella"]).status_code == 409


def test_una_huella_vieja_no_se_acepta(base):
    cliente = abrir(base)
    trabajo = subir(cliente).json()
    assert decidir(cliente, trabajo["trabajo"], "aprobar", "0" * 64).status_code == 409
    assert decidir(cliente, trabajo["trabajo"], "aprobar", None).status_code == 409
    assert decidir(cliente, trabajo["trabajo"], "quizas", trabajo["huella"]).status_code == 422
    assert cliente.get(f"/trabajos/{trabajo['trabajo']}", headers=CON_CLAVE).json()["estado"] == \
        "esperando_aprobacion"


def test_rechazar_devuelve_la_copia_a_como_estaba(base):
    cliente = abrir(base)
    trabajo = subir(cliente).json()
    aprobado = decidir(cliente, trabajo["trabajo"], "aprobar", trabajo["huella"])
    assert aprobado.status_code == 200
    copia = base / "caso" / "salida" / "copia.xlsx"
    antes = huella(copia)
    segundo = subir(cliente, CORRIENTE, "corriente-diciembre.csv").json()
    assert segundo["estado"] == "esperando_aprobacion" and huella(copia) != antes
    rechazo = decidir(cliente, segundo["trabajo"], "rechazar", segundo["huella"])
    assert rechazo.status_code == 200 and rechazo.json()["estado"] == "rechazado"
    assert huella(copia) == antes
    assert not {"C-002", "C-003"} & set(ids(base))
    estado = cliente.get("/estado", headers=CON_CLAVE).json()
    assert estado["copia_verificada"] is True


def test_si_se_apaga_durante_la_pausa_sigue_esperando(base):
    trabajo = subir(abrir(base)).json()
    de_nuevo = abrir(base)
    assert de_nuevo.get(f"/trabajos/{trabajo['trabajo']}", headers=CON_CLAVE).json()["estado"] == \
        "esperando_aprobacion"
    assert decidir(de_nuevo, trabajo["trabajo"], "aprobar", trabajo["huella"]).json()["estado"] == "aprobado"


def test_otro_archivo_espera_su_turno(base):
    cliente = abrir(base)
    subir(cliente)
    otro = subir(cliente, CORRIENTE, "corriente-diciembre.csv")
    assert otro.status_code == 409 and otro.json()["estado"] == "espera_turno"


def test_las_rutas_sin_conexion_responden_por_habilitar(base):
    cliente = abrir(base)
    for ruta in ("erp", "archivos"):
        respuesta = cliente.post("/trabajos", headers=CON_CLAVE, data={"ruta": ruta})
        assert respuesta.status_code == 200 and respuesta.json()["estado"] == "por_habilitar"
        assert respuesta.json()["falta"]
    assert cliente.post("/trabajos", headers=CON_CLAVE, data={"ruta": "otra"}).status_code == 422


def test_un_archivo_mal_formado_no_toca_la_copia(base):
    cliente = abrir(base)
    malo = subir(cliente, b"columna,otra\n1,2\n").json()
    assert malo["estado"] == "detenido"
    assert not (base / "caso" / "salida" / "copia.xlsx").exists() or ids(base) == ["C-001", "M-001", "M-008"]
    assert subir(cliente).json()["estado"] == "esperando_aprobacion"


def test_sin_cuenta_reconocible_pide_decirla(base):
    cliente = abrir(base)
    assert subir(cliente, nombre="extracto.csv").status_code == 422
    assert subir(cliente, nombre="extracto.csv", cuenta="tarjeta").json()["estado"] == "esperando_aprobacion"


def test_un_corte_despues_de_escribir_se_retoma_sin_duplicar(base, monkeypatch):
    import t4

    publicar = t4.Lote.publicar

    def publica_y_se_corta(self, pedido=None):
        publicar(self, pedido)
        raise ConnectionAbortedError("corte justo después de escribir en la copia")

    monkeypatch.setattr(t4.Lote, "publicar", publica_y_se_corta)
    with pytest.raises(ConnectionAbortedError):
        subir(abrir(base))
    escritas = ids(base)
    monkeypatch.setattr(t4.Lote, "publicar", publicar)
    cliente = abrir(base)  # al encender retoma lo que quedó a medias
    trabajos = cliente.get("/estado", headers=CON_CLAVE).json()["trabajos"]
    assert trabajos == {"esperando_aprobacion": 1}
    assert ids(base) == escritas and len(escritas) == len(set(escritas))
    otra_vez = subir(cliente).json()
    assert otra_vez["repetido"] is True and otra_vez["estado"] == "esperando_aprobacion"
    assert decidir(cliente, otra_vez["trabajo"], "aprobar", otra_vez["huella"]).json()["estado"] == "aprobado"


AVISO = {"ruta": "cancelaciones", "mensaje_id": "<prueba-1@correo.invalid>", "aerolinea": "Aerolínea Faro",
         "fecha": "2026-12-12", "asunto": "Tu vuelo fue cancelado", "cuerpo": "TEXTO COMPLETO QUE NO SE GUARDA"}


def test_un_aviso_de_cancelacion_se_registra_una_vez_y_sin_el_cuerpo(base):
    cliente = abrir(base)
    primero = cliente.post("/trabajos", headers=CON_CLAVE, data=AVISO)
    assert primero.status_code == 200, primero.text
    assert primero.json()["estado"] == "aviso_registrado" and primero.json()["repetido"] is False
    assert primero.json()["falta"]
    otra_vez = cliente.post("/trabajos", headers=CON_CLAVE, data=AVISO).json()
    assert otra_vez["repetido"] is True and otra_vez["aviso"] == primero.json()["aviso"]
    guardado = b"".join(r.read_bytes() for r in base.rglob("*.sqlite*"))
    assert b"TEXTO COMPLETO" not in guardado and "TEXTO COMPLETO" not in primero.text


def test_un_aviso_sin_identificador_no_se_registra(base):
    cliente = abrir(base)
    sin_id = {k: v for k, v in AVISO.items() if k != "mensaje_id"}
    assert cliente.post("/trabajos", headers=CON_CLAVE, data=sin_id).status_code == 422
    mala_fecha = {**AVISO, "fecha": "12/12/2026"}
    assert cliente.post("/trabajos", headers=CON_CLAVE, data=mala_fecha).status_code == 422


def test_la_lista_de_trabajos_no_trae_importes_y_filtra_por_estado(base):
    cliente = abrir(base)
    trabajo = subir(cliente).json()
    decidir(cliente, trabajo["trabajo"], "aprobar", trabajo["huella"])
    subir(cliente, CORRIENTE, "corriente-diciembre.csv")
    todos = cliente.get("/trabajos", headers=CON_CLAVE)
    assert todos.status_code == 200, todos.text
    lista = todos.json()["trabajos"]
    assert [t["estado"] for t in lista] == ["esperando_aprobacion", "aprobado"]
    assert '"importe"' not in todos.text and not re.search(r"-?\d+\.\d{2}\b", todos.text)
    pendientes = cliente.get("/trabajos?estado=esperando_aprobacion", headers=CON_CLAVE).json()["trabajos"]
    assert len(pendientes) == 1 and pendientes[0]["cuenta"] == "corriente"
    assert cliente.get("/trabajos?estado=otro", headers=CON_CLAVE).status_code == 422
    assert cliente.get("/trabajos").status_code == 401


def test_las_rutas_dicen_que_falta(base):
    cliente = abrir(base)
    cliente.post("/trabajos", headers=CON_CLAVE, data=AVISO)
    rutas = cliente.get("/rutas", headers=CON_CLAVE)
    assert rutas.status_code == 200, rutas.text
    cuerpo = rutas.json()
    assert cuerpo["movimientos"]["estado"] == "funciona"
    assert cuerpo["cancelaciones"]["avisos_registrados"] == 1 and cuerpo["cancelaciones"]["falta"]
    for ruta in ("erp", "archivos"):
        assert cuerpo[ruta]["estado"] == "por_habilitar" and cuerpo[ruta]["falta"]
    assert cuerpo["millas"]["estado"] == "en_prueba" and cuerpo["millas"]["falta"]
    assert "TEXTO COMPLETO" not in rutas.text
    assert cliente.get("/rutas").status_code == 401
