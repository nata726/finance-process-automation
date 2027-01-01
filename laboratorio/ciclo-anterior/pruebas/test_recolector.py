"""Gmail contra un servidor inventado en este equipo, y la bandeja de archivos. Ninguna prueba sale a internet."""

import base64
import json
import threading
import urllib.parse
import urllib.request
from datetime import date
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import gmail
import pytest
from caso_llc import crear_caso, extractos
from ciclo import un_ciclo
from recolector import recoger, recoger_bandeja
from test_ciclo import AGENTE, LAB

HOY = date(2026, 12, 15)
CREDENCIAL = {"client_id": "cliente-ficticio", "client_secret": "secreto-ficticio"}
PERMISO = {**CREDENCIAL, "refresh_token": "permiso-ficticio"}
BUENO = "extractos@banco.invalid"


class Google(BaseHTTPRequestHandler):
    def log_message(self, *_):
        pass

    def _dar(self, codigo, dato):
        cuerpo = json.dumps(dato).encode()
        self.send_response(codigo)
        self.send_header("Content-Length", str(len(cuerpo)))
        self.end_headers()
        self.wfile.write(cuerpo)

    def do_POST(self):
        s = self.server
        campos = {k: v[0] for k, v in urllib.parse.parse_qs(self.rfile.read(int(self.headers["Content-Length"])).decode()).items()}
        s.pedidos.append((self.path, campos))
        if self.path == "/revoke":
            s.vigente = False
            return self._dar(200, {})
        if not s.vigente or s.caido:
            return self._dar(503 if s.caido else 400, {"error": "invalid_grant"})
        self._dar(200, {"access_token": "pase", "scope": s.alcance, **({"refresh_token": "permiso-ficticio"} if "code" in campos else {})})

    def do_GET(self):
        s, ruta = self.server, urllib.parse.urlsplit(self.path)
        s.pedidos.append((self.path, {}))
        if self.headers.get("Authorization") != "Bearer pase":
            return self._dar(401, {})
        if ruta.path.endswith("/labels"):
            return self._dar(200, {"labels": [{"name": n, "id": f"L-{n}"} for n in s.etiquetas]})
        if ruta.path.endswith("/messages"):
            return self._dar(200, {"messages": [{"id": i} for i in s.mensajes]})
        self._dar(200, {"raw": base64.urlsafe_b64encode(s.mensajes[ruta.path.rsplit("/", 1)[1]]).decode().rstrip("=")})


@pytest.fixture
def google():
    s = ThreadingHTTPServer(("127.0.0.1", 0), Google)
    s.vigente, s.caido, s.alcance, s.etiquetas, s.mensajes, s.pedidos = True, False, gmail.ALCANCE, ["Extractos-Finanzas"], {}, []
    threading.Thread(target=s.serve_forever, daemon=True).start()
    s.url = f"http://127.0.0.1:{s.server_port}"
    yield s
    s.shutdown()


@pytest.fixture
def base(tmp_path):
    caso = crear_caso(tmp_path / "caso", HOY, con_extractos=False)
    politica = json.loads((LAB / "conductores/politica.json").read_text(encoding="utf-8"))
    politica["modo"] = "copia"
    politica["fuentes"].update(servidor_de_correo="mx.google.com", portal=False)
    (caso / "politica-ciclo.json").write_text(json.dumps(politica), encoding="utf-8")
    (caso / "accesos.json").write_text((AGENTE / "integraciones/conectores/accesos.ejemplo.json").read_text(encoding="utf-8"), encoding="utf-8")
    (tmp_path / "bandeja").mkdir()
    return tmp_path


def mensaje(de=BUENO, identidad="<1@banco.invalid>", cuenta="tarjeta", resultado="pass"):
    from email.message import EmailMessage
    m = EmailMessage()
    m["Authentication-Results"] = f"mx.google.com; dkim={resultado} header.i=@banco.invalid; spf={resultado} smtp.mailfrom={de}; dmarc={resultado}"
    m["From"], m["To"], m["Subject"], m["Message-ID"] = de, "finanzas@empresa.invalid", "Extracto", identidad
    m.set_content("Adjuntamos su extracto.")
    m.add_attachment(extractos(HOY)[cuenta].encode(), maintype="text", subtype="csv", filename="actividad.csv")
    return m.as_bytes()


def recoger_todo(base, google, permiso=PERMISO):
    return recoger(base / "caso", base / "bandeja", permiso, permisos=google.url, correo=google.url)


def test_del_correo_al_excel(base, google):
    google.mensajes = {"a1": mensaje(), "b2": mensaje("otro@malo.invalid", "<2@malo.invalid>")}
    assert recoger_todo(base, google)[0]["estado"] == "revisado"
    cierre = un_ciclo(base / "caso", HOY)
    assert cierre["estado"] == "con_pendientes" and cierre["escritos"] == 10
    assert {c["archivo"]: c["estado"] for c in cierre["correos"]} == {"gmail-a1.eml": "aceptado", "gmail-b2.eml": "cuarentena"}
    bajados = [p for p, _ in google.pedidos if "/messages/" in p]
    recoger_todo(base, google)
    assert [p for p, _ in google.pedidos if "/messages/" in p] == bajados  # lo que ya está no se baja otra vez


def test_solo_mira_la_etiqueta_y_los_remitentes_permitidos(base, google):
    recoger_todo(base, google)
    consulta = urllib.parse.parse_qs(next(p for p, _ in google.pedidos if "/messages?" in p).split("?")[1])
    assert consulta["labelIds"] == ["L-Extractos-Finanzas"] and f"from:{BUENO}" in consulta["q"][0]
    google.etiquetas = ["INBOX"]
    r = recoger_todo(base, google)[0]
    assert r["estado"] == "en_revision" and "no tiene la etiqueta" in r["motivo"]


@pytest.mark.parametrize("cambio, estado", [({"vigente": False}, "en_revision"), ({"caido": True}, "sin conexión")])
def test_permiso_vencido_o_servicio_caido_no_detiene_lo_demas(base, google, cambio, estado):
    vars(google).update(cambio)
    (base / "bandeja/Chase0303_Activity.csv").write_text(extractos(HOY)["tarjeta"], encoding="utf-8")
    r = recoger_todo(base, google)
    assert [x["estado"] for x in r] == [estado, "aceptado"]
    cierre = un_ciclo(base / "caso", HOY)
    assert cierre["escritos"] == 10 and any(p["proceso"] == "Bandeja" for p in cierre["pendientes"]) == (estado == "en_revision")


def test_sin_internet_y_sin_conectar(base, google):
    google.shutdown()
    google.server_close()
    assert recoger_todo(base, google)[0]["estado"] == "sin conexión"
    assert recoger_todo(base, google, None)[0]["motivo"] == "el correo no está conectado"


def test_una_ficha_apagada_no_toca_el_correo(base, google):
    fichas = json.loads((base / "caso/accesos.json").read_text(encoding="utf-8"))
    fichas[0]["encendida"] = False
    (base / "caso/accesos.json").write_text(json.dumps(fichas), encoding="utf-8")
    assert recoger_todo(base, google)[0]["motivo"] == "está apagada" and google.pedidos == []


def navegador(google, **cambios):
    """Hace el papel de la persona que autoriza en la página de Google."""
    vistos = {}

    def abrir(url):
        vistos.update({k: v[0] for k, v in urllib.parse.parse_qs(urllib.parse.urlsplit(url).query).items()})
        vuelta = {"code": "codigo", "state": vistos["state"], **cambios}

        def responder():
            try:
                urllib.request.urlopen(f"{vistos['redirect_uri']}/?{urllib.parse.urlencode(vuelta)}").read()
            except OSError:
                pass
        threading.Thread(target=responder, daemon=True).start()
    return abrir, vistos


def test_autorizar_pide_solo_lectura_y_usa_pkce(google):
    abrir, vistos = navegador(google)
    assert gmail.autorizar(CREDENCIAL, abrir, 5, google.url) == PERMISO
    assert vistos["scope"] == gmail.ALCANCE and vistos["code_challenge_method"] == "S256" and vistos["redirect_uri"].startswith("http://127.0.0.1:")
    canje = google.pedidos[0][1]
    import hashlib
    assert base64.urlsafe_b64encode(hashlib.sha256(canje["code_verifier"].encode()).digest()).rstrip(b"=").decode() == vistos["code_challenge"]


@pytest.mark.parametrize("cambio, alcance", [({"state": "otro"}, gmail.ALCANCE), ({"code": "", "error": "access_denied"}, gmail.ALCANCE),
                                             ({}, "https://mail.google.com/"), ({}, gmail.ALCANCE + " https://mail.google.com/")])
def test_no_se_guarda_una_autorizacion_rara(google, cambio, alcance):
    google.alcance = alcance
    abrir, _ = navegador(google, **cambio)
    with pytest.raises(gmail.SinPermiso):
        gmail.autorizar(CREDENCIAL, abrir, 5, google.url)


def test_desconectar_retira_el_permiso(base, google):
    gmail.revocar(PERMISO, google.url)
    assert google.pedidos == [("/revoke", {"token": "permiso-ficticio"})]
    assert recoger_todo(base, google)[0]["estado"] == "en_revision"


# --- Bandeja ------------------------------------------------------------------------------------

def test_bandeja_reconoce_la_cuenta_por_el_contenido(base):
    bandeja, entrada = base / "bandeja", base / "caso/entrada"
    (bandeja / "descarga.csv").write_text(extractos(HOY)["corriente"], encoding="utf-8")
    (bandeja / "Processed - viejo.csv").write_text("no se abre", encoding="utf-8")
    (bandeja / "a medias.csv.crdownload").write_text("x", encoding="utf-8")
    (bandeja / "foto.pdf").write_text("x", encoding="utf-8")
    (bandeja / "otro.csv").write_text("a,b\n1,2\n", encoding="utf-8")
    r = {x["archivo"]: x["estado"] for x in recoger_bandeja(bandeja, entrada)}
    assert r == {"descarga.csv": "aceptado", "foto.pdf": "en_revision", "otro.csv": "en_revision"}
    assert (entrada / "corriente.csv").read_text(encoding="utf-8") == extractos(HOY)["corriente"]
    assert [p.name.startswith("Processed - ") for p in (bandeja / "procesados").iterdir()] == [True]


def test_h03_dos_extractos_distintos_los_elige_una_persona(base):
    bandeja, entrada = base / "bandeja", base / "caso/entrada"
    antes = (entrada / "tarjeta.csv").read_bytes()
    texto = extractos(HOY)["tarjeta"]
    (bandeja / "uno.csv").write_text(texto, encoding="utf-8")
    (bandeja / "dos.csv").write_text(texto + "0303,11/20/2026,11/20/2026,OTRO,Gas,Sale,-1.00,\n", encoding="utf-8")
    assert {x["estado"] for x in recoger_bandeja(bandeja, entrada)} == {"en_revision"}
    assert (entrada / "tarjeta.csv").read_bytes() == antes and (bandeja / "uno.csv").exists()
