"""Lee extractos que llegan por correo, desde archivos .eml de una carpeta. No abre buzones.

El correo no decide nada: aporta un archivo que después valida la categorización. El texto
del mensaje no se interpreta y sus enlaces no se abren. Ante la duda, no entra.
"""

import hashlib
import re
from email import policy
from email.parser import BytesParser
from email.utils import getaddresses

from t4 import LoteDetenido, leer_csv

LIMITE = 2 * 1024 * 1024
FALLO = re.compile(r"\b(spf|dkim|dmarc)=(fail|softfail|permerror|temperror)\b")


def _autenticado(mensaje, servidor):
    """Solo vale el resultado que anotó nuestro servidor, que es el primero."""
    primero = str((mensaje.get_all("Authentication-Results") or [""])[0]).strip().lower()
    if primero.split(";")[0].strip() != servidor.lower():
        return None
    if FALLO.search(primero):
        return False
    return True if all(f"{m}=pass" in primero for m in ("spf", "dkim", "dmarc")) else None


def _revisar(crudo, fuentes, vistos, carpeta, leer):
    mensaje = BytesParser(policy=policy.default).parsebytes(crudo)
    de = [d.lower() for _, d in getaddresses([str(v) for v in mensaje.get_all("From", [])])]
    responder = [d.lower() for _, d in getaddresses([str(v) for v in mensaje.get_all("Reply-To", [])])]
    if len(de) != 1 or de[0] not in fuentes["remitentes"]:
        return "cuarentena", "el remitente no está permitido", None
    if responder and responder != de:
        return "cuarentena", "pide responder a otra dirección", None
    autentico = _autenticado(mensaje, fuentes["servidor_de_correo"])
    if autentico is False:
        return "cuarentena", "no pasó la autenticación del correo", None
    if autentico is None:
        return "en_revision", "no se pudo comprobar la autenticación", None
    identidad = str(mensaje.get("Message-ID", "")).strip()
    if not identidad:
        return "en_revision", "el mensaje no tiene identificador", None
    adjuntos = list(mensaje.iter_attachments())
    if not adjuntos:
        return "en_revision", "no trae adjunto: pedir la exportación oficial", None
    if len(adjuntos) > 1:
        return "en_revision", "trae más de un adjunto", None
    nombre = (adjuntos[0].get_filename() or "").lower()
    contenido = adjuntos[0].get_payload(decode=True) or b""
    huella = hashlib.sha256(contenido).hexdigest()
    if nombre.endswith(".pdf"):
        return "en_revision", "es un PDF, que todavía no se lee", None
    if not nombre.endswith(".csv") or len(contenido) > LIMITE:
        return "cuarentena", "el tipo o el tamaño del adjunto no está permitido", None
    if identidad in vistos or huella in vistos:
        return "repetido", "ese mensaje o ese archivo ya se procesó", None
    cuenta = fuentes["remitentes"][de[0]]
    prueba = carpeta / ".adjunto"
    prueba.write_bytes(contenido)
    try:
        leer(prueba, cuenta)
    except (LoteDetenido, UnicodeDecodeError, ValueError) as error:
        return "en_revision", f"el archivo no tiene el formato esperado ({error})", None
    finally:
        prueba.unlink()
    return "aceptado", "remitente, autenticación y formato correctos", \
        {"cuenta": cuenta, "contenido": contenido, "claves": [identidad, huella]}


def revisar(origen, fuentes, vistos, carpeta, leer=leer_csv):
    """Devuelve (resultados, extracto por cuenta, claves para no repetir). `vistos` son las ya anotadas."""
    resultados, extractos, claves = [], {}, []
    for ruta in sorted(origen.glob("*.eml")) if origen.is_dir() else []:
        crudo = ruta.read_bytes()
        propia = "mensaje:" + hashlib.sha256(crudo).hexdigest()
        if propia in vistos:
            continue
        claves.append(propia)
        estado, motivo, extracto = _revisar(crudo, fuentes, vistos, carpeta, leer)
        resultado = {"archivo": ruta.name, "estado": estado, "motivo": motivo}
        resultados.append(resultado)
        if extracto:
            extractos.setdefault(extracto["cuenta"], []).append((resultado, extracto))
    aceptados = {}
    for cuenta, lista in extractos.items():
        if len({e["claves"][1] for _, e in lista}) > 1:
            for resultado, _ in lista:
                resultado.update(estado="en_revision", motivo="hay dos extractos nuevos de la misma cuenta: elige una persona")
            continue
        aceptados[cuenta] = lista[0][1]["contenido"]
        claves += [c for _, e in lista for c in e["claves"]]
        for resultado, _ in lista[1:]:
            resultado.update(estado="repetido", motivo="es el mismo archivo que otro de hoy")
    return resultados, aceptados, claves
