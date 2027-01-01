"""Vista derivada local del registro de facturas. Sin red ni escritura en el origen.

No es otro registro de facturas. Publica un CSV completo para Power Query y
conserva cortes inmutables. Los importes solo salen a la carpeta local indicada.
"""
import argparse
import csv
import fcntl
import hashlib
import io
import json
import os
import sqlite3
import sys
import uuid
from collections import Counter
from contextlib import closing
from datetime import UTC, date, datetime
from decimal import Decimal, InvalidOperation
from pathlib import Path
from urllib.parse import urlparse

FIELDS = (
    "id", "cuenta_id", "fecha", "mes", "moneda", "importe", "validacion",
    "pdf_verificado", "con_enlace", "cargo_vinculado", "documento_sha256",
    "version", "ultima_descarga_utc", "extraccion_utc", "corte_id",
    "esperadas", "nuevas", "modificadas", "sin_cambios", "anterior_corte_id",
)
SOURCE_FIELDS = {
    "proveedor", "clave", "cuenta", "fecha", "numero", "desde", "hasta",
    "moneda", "total", "archivo", "bajada", "enlace", "cargo", "validacion",
}
SCALES = {"USD": 2, "EUR": 2, "GBP": 2, "CAD": 2, "COP": 2, "JPY": 0, "KWD": 3}


class ControlError(ValueError):
    """Mensaje deliberadamente sin valores ni identificadores del origen."""


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(",", ":"),
                                     ensure_ascii=False).encode()).hexdigest()


def utc(value):
    try:
        dt = datetime.fromisoformat(value.replace("Z", "+00:00"))
        if dt.tzinfo is None:
            raise ValueError
        return dt.astimezone(UTC).isoformat()
    except (ValueError, TypeError, AttributeError):
        raise ControlError("Fecha de extracción sin zona horaria válida") from None


def normalize(rows, verify_pdf):
    """Identidad por proveedor/cuenta/número, nunca por fila o importe."""
    output, keys = [], set()
    for row in rows:
        if not SOURCE_FIELDS <= row.keys():
            raise ControlError("Faltan columnas obligatorias")
        if row["proveedor"] != "adobe" or not all(row[k] for k in ("clave", "cuenta", "numero")):
            raise ControlError("Identidad de factura incompleta")
        key = digest(["adobe", row["cuenta"], row["numero"]])
        if key in keys:
            raise ControlError("Identidad de factura duplicada o contradictoria")
        keys.add(key)
        try:
            fecha = date.fromisoformat(row["fecha"]).isoformat()
            if fecha != row["fecha"]:
                raise ValueError
            money = Decimal(row["total"])
            scale = SCALES[row["moneda"]]
            unit = Decimal(1).scaleb(-scale)
            if not money.is_finite() or money != money.quantize(unit) or abs(money) >= Decimal("1e12"):
                raise ValueError
        except (ValueError, TypeError, KeyError, InvalidOperation):
            raise ControlError("Fecha, moneda o importe no normalizable") from None
        if row["validacion"] != "consistente":
            raise ControlError("Factura pendiente de validación")
        url = row["enlace"] or ""
        if url and (urlparse(url).scheme != "https" or urlparse(url).hostname != "drive.google.com"):
            raise ControlError("Enlace documental no reconocido")
        pdf_hash = verify_pdf(row)
        result = dict(id=key, cuenta_id=digest(["adobe", row["cuenta"]]), fecha=fecha,
                      mes=fecha[:7], moneda=row["moneda"], importe=format(money.quantize(unit), "f"),
                      validacion="consistente", pdf_verificado="1", con_enlace=str(int(bool(url))),
                      cargo_vinculado=str(int(bool(row["cargo"]))), documento_sha256=pdf_hash,
                      ultima_descarga_utc=utc(row["bajada"]))
        # Incluye cambios de enlace y cargo sin exponerlos en la vista.
        result["version"] = digest([result, url, row["cargo"], row["desde"], row["hasta"]])
        output.append(result)
    if not output:
        raise ControlError("Origen vacío: conservar último corte válido")
    return sorted(output, key=lambda r: r["id"])


def pdf_checker(folder, lab):
    """Reutiliza lector y validador del laboratorio, sin modelos externos."""
    sys.path[:0] = [r for r in (str(lab), str(lab / "procesos"), str(lab / "comun")) if r not in sys.path]
    from lector_documentos import leer
    from validar_factura import validar

    from integraciones.cuentas.factura_pdf import leer_adobe

    folder = folder.resolve()

    def check(row):
        try:
            path = (folder / row["archivo"]).resolve()
            if path.parent != folder or path.suffix.lower() != ".pdf":
                raise ValueError
            data = path.read_bytes()
            if not data.startswith(b"%PDF-"):
                raise ValueError
            invoice = leer_adobe(leer(data, path.name)["texto"])
            if validar(invoice)["estado"] != "consistente":
                raise ValueError
            if any(str(invoice[k]) != str(row[k]) for k in ("numero", "fecha", "desde", "hasta", "moneda", "total")):
                raise ValueError
            return hashlib.sha256(data).hexdigest()
        except Exception:
            raise ControlError("PDF ausente, ilegible o diferente del registro") from None

    return check


def extract(source, folder, lab):
    # mode=ro evita crear bases inexistentes; la transacción fija el corte.
    with closing(sqlite3.connect(source.resolve().as_uri() + "?mode=ro", uri=True)) as db:
        db.row_factory = sqlite3.Row
        db.execute("PRAGMA query_only=ON")
        db.execute("BEGIN")
        if db.execute("PRAGMA quick_check").fetchone()[0] != "ok":
            raise ControlError("Registro SQLite inconsistente")
        columns = {r[1] for r in db.execute("PRAGMA table_info(facturas)")}
        if not SOURCE_FIELDS <= columns:
            raise ControlError("Cambió el esquema del registro")
        rows = [dict(r) for r in db.execute("SELECT * FROM facturas WHERE proveedor = ?", ("adobe",))]
    return normalize(rows, pdf_checker(folder, lab))


def read_csv(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        if tuple(reader.fieldnames or ()) != FIELDS:
            raise ControlError("Cambió el esquema del CSV publicado")
        rows = list(reader)
    if not rows or len({r["id"] for r in rows}) != len(rows):
        raise ControlError("CSV publicado vacío o duplicado")
    if {r["esperadas"] for r in rows} != {str(len(rows))} or len({r["corte_id"] for r in rows}) != 1:
        raise ControlError("CSV publicado incompleto")
    if fingerprint(rows) != rows[0]["corte_id"]:
        raise ControlError("CSV publicado fue modificado")
    return rows


def fingerprint(rows):
    return digest([{k: r[k] for k in FIELDS[:13]} for r in sorted(rows, key=lambda r: r["id"])])


def totals(rows):
    result = Counter()
    for row in rows:
        result[row["moneda"]] += Decimal(row["importe"])
    return dict(result)


def encode(rows):
    stream = io.StringIO(newline="")
    writer = csv.DictWriter(stream, fieldnames=FIELDS)
    writer.writeheader()
    writer.writerows(rows)
    return stream.getvalue().encode("utf-8-sig")


def _atomic(path, data):
    temp = path.parent / ("." + uuid.uuid4().hex + ".tmp")
    try:
        with temp.open("xb") as stream:
            os.chmod(temp, 0o600)
            stream.write(data)
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temp, path)
        descriptor = os.open(path.parent, os.O_RDONLY)
        try:
            os.fsync(descriptor)
        finally:
            os.close(descriptor)
    finally:
        temp.unlink(missing_ok=True)


def publish(rows, output, *, before_commit=None):
    """Una sola sustitución publica datos y controles juntos. Fallo: queda el previo.

    Bloquea cualquier desaparición respecto del corte anterior. La primera carga
    solo certifica el registro local, no cobertura del portal ni del periodo.
    """
    output = output.resolve()
    repo = Path(__file__).resolve().parents[3]
    if output == repo or repo in output.parents:
        raise ControlError("Las salidas reales deben quedar fuera del repositorio")
    output.mkdir(mode=0o700, parents=True, exist_ok=True)
    with (output / ".publicacion.lock").open("a") as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            raise ControlError("Otra publicación está en curso") from None
        # La función de extracción se ejecuta bajo el mismo bloqueo que publica,
        # para que dos invocaciones no publiquen cortes leídos en orden inverso.
        if callable(rows):
            rows = rows()
        if not rows or len({r["id"] for r in rows}) != len(rows):
            raise ControlError("Lote vacío o con identidad duplicada")
        current = output / "actual.csv"
        previous = read_csv(current) if current.exists() else []
        old = {r["id"]: r for r in previous}
        new = {r["id"]: r for r in rows}
        if old.keys() - new.keys():
            raise ControlError("Lote perdió identidades: conservar último corte válido")
        changed = sum(r["version"] != old[k]["version"] for k, r in new.items() if k in old)
        added = len(new.keys() - old.keys())
        identical = len(rows) - changed - added
        cut = fingerprint(rows)
        if previous and previous[0]["corte_id"] == cut:
            return dict(estado="sin_cambios", facturas=len(rows), nuevas=0, modificadas=0, sin_cambios=len(rows))
        extracted = datetime.now(UTC).isoformat()
        final = [{**r, "extraccion_utc": extracted, "corte_id": cut, "esperadas": str(len(rows)),
                  "nuevas": str(added), "modificadas": str(changed), "sin_cambios": str(identical),
                  "anterior_corte_id": previous[0]["corte_id"] if previous else ""} for r in rows]
        payload = encode(final)
        parsed = list(csv.DictReader(io.StringIO(payload.decode("utf-8-sig"))))
        if len(parsed) != len(rows) or totals(rows) != totals(parsed):
            raise ControlError("No se conserva el lote al releer el CSV")
        history = output / "cortes"
        history.mkdir(mode=0o700, exist_ok=True)
        # El mismo contenido puede reaparecer después de otro corte. Se conserva
        # una ocurrencia distinta por publicación para no perder la secuencia.
        archive = history / (uuid.uuid4().hex + ".csv")
        _atomic(archive, payload)
        if before_commit:
            before_commit()
        _atomic(current, payload)
        return dict(estado="publicado", facturas=len(rows), nuevas=added, modificadas=changed, sin_cambios=identical)


def publish_accounts(names, output):
    """Nombre enmascarado de cada cuenta, aparte del corte: solo sirve para leer el reporte."""
    stream = io.StringIO(newline="")
    writer = csv.writer(stream)
    writer.writerow(("cuenta_id", "cuenta"))
    writer.writerows(sorted((digest(["adobe", name]), name) for name in set(names)))
    _atomic(output.resolve() / "cuentas.csv", stream.getvalue().encode("utf-8-sig"))


def publicar_registro(source, folder, output):
    """Del registro a la carpeta que lee Excel. Lanza ControlError si el corte no pasa; queda el anterior."""
    result = publish(lambda: extract(source, folder, Path(__file__).resolve().parents[2]), output)
    with closing(sqlite3.connect(source.resolve().as_uri() + "?mode=ro", uri=True)) as db:
        names = [r[0] for r in db.execute("SELECT DISTINCT cuenta FROM facturas WHERE proveedor = ?", ("adobe",))]
    publish_accounts(names, output)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--origen", type=Path, required=True)
    parser.add_argument("--pdf", type=Path, required=True)
    parser.add_argument("--salida", type=Path, required=True)
    args = parser.parse_args()
    os.umask(0o077)
    try:
        result = publicar_registro(args.origen, args.pdf, args.salida)
        print(json.dumps(result, ensure_ascii=False))
    except (ControlError, sqlite3.Error, OSError):
        # Las excepciones de bibliotecas pueden incluir datos o rutas del origen.
        print('{"estado":"bloqueado","mensaje":"No se publicó. Revisar origen, PDF, esquema, cobertura y bloqueo local."}')
        raise SystemExit(1) from None


if __name__ == "__main__":
    main()
