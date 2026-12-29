"""Controles con datos inventados. No abren facturas ni cuentas reales."""
import csv
import fcntl
import io
import sqlite3
from pathlib import Path

import pytest

from analitica.adobe_csv import ControlError, extract, normalize, publish, read_csv, totals


def source(**changes):
    return dict(proveedor="adobe", clave="demo-clave", cuenta="demo-cuenta", numero="demo-1",
                fecha="2026-12-01", desde="2026-12-01", hasta="2026-12-31", moneda="USD", total="12.50",
                archivo="demo.pdf", bajada="2026-12-28T12:00:00+00:00", enlace="", cargo="",
                validacion="consistente", **{}) | changes


def normalized(*rows):
    return normalize(list(rows) or [source()], lambda row: "a" * 64)


def test_initial_and_identical(tmp_path):
    assert publish(normalized(), tmp_path)["nuevas"] == 1
    before = (tmp_path / "actual.csv").read_bytes()
    assert publish(normalized(), tmp_path)["estado"] == "sin_cambios"
    assert before == (tmp_path / "actual.csv").read_bytes()
    assert len(list((tmp_path / "cortes").glob("*.csv"))) == 1


def test_new_invoice_and_equal_legitimate_values(tmp_path):
    publish(normalized(), tmp_path)
    added = normalized(source(), source(numero="demo-2", clave="demo-2"))
    assert publish(added, tmp_path)["nuevas"] == 1
    assert len(read_csv(tmp_path / "actual.csv")) == 2


@pytest.mark.parametrize("changes", [dict(enlace="https://drive.google.com/file/d/demo"),
                                     dict(cargo="demo-cargo"), dict(bajada="2026-12-29T12:00:00Z")])
def test_changed_evidence(tmp_path, changes):
    publish(normalized(), tmp_path)
    assert publish(normalized(source(**changes)), tmp_path)["modificadas"] == 1


def test_changed_document(tmp_path):
    publish(normalized(), tmp_path)
    changed = normalize([source()], lambda row: "b" * 64)
    assert publish(changed, tmp_path)["modificadas"] == 1


def test_row_and_column_order(tmp_path):
    rows = [source(), source(numero="demo-2", clave="demo-2")]
    publish(normalized(*rows), tmp_path)
    reverse = [dict(reversed(list(r.items()))) for r in reversed(rows)]
    assert publish(normalized(*reverse), tmp_path)["estado"] == "sin_cambios"


@pytest.mark.parametrize("changes", [dict(total="NaN"), dict(total="Infinity"), dict(total="12,50"),
    dict(total="12.501"), dict(total="1000000000000"), dict(moneda="XXX"), dict(fecha="01/12/2026"),
    dict(fecha="20261201"), dict(cuenta=""), dict(numero=""), dict(validacion="requiere_revision"),
    dict(bajada="2026-12-01T12:00:00"), dict(enlace="http://drive.google.com/demo"),
    dict(enlace="https://ejemplo.test/demo")])
def test_bad_fields(changes):
    with pytest.raises(ControlError):
        normalized(source(**changes))


def test_missing_column():
    row = source()
    del row["numero"]
    with pytest.raises(ControlError):
        normalized(row)


def test_duplicate_identity():
    with pytest.raises(ControlError):
        normalized(source(), source(clave="otra", total="13.00"))


def test_separate_accounts():
    assert len(normalized(source(), source(cuenta="demo-otra"))) == 2


def test_currencies_separate(tmp_path):
    rows = normalized(source(), source(numero="demo-2", moneda="EUR"), source(numero="demo-3", moneda="JPY", total="1250"))
    publish(rows, tmp_path)
    assert totals(rows) == totals(read_csv(tmp_path / "actual.csv"))
    assert set(totals(rows)) == {"USD", "EUR", "JPY"}


@pytest.mark.parametrize("failure", ["empty", "partial", "connection", "pdf"])
def test_preserve_last_valid(tmp_path, failure):
    rows = normalized(source(), source(numero="demo-2"))
    publish(rows, tmp_path)
    before = (tmp_path / "actual.csv").read_bytes()

    def broken():
        if failure in ("connection", "pdf"):
            raise ControlError("Fallo simulado")
        return [] if failure == "empty" else rows[:1]

    with pytest.raises(ControlError):
        publish(broken, tmp_path)
    assert (tmp_path / "actual.csv").read_bytes() == before


def test_interrupt_then_retry(tmp_path):
    publish(normalized(), tmp_path)
    before = (tmp_path / "actual.csv").read_bytes()

    def interrupt():
        raise RuntimeError("interrupción simulada")

    rows = normalized(source(), source(numero="demo-2"))
    with pytest.raises(RuntimeError):
        publish(rows, tmp_path, before_commit=interrupt)
    assert (tmp_path / "actual.csv").read_bytes() == before
    assert publish(rows, tmp_path)["nuevas"] == 1
    assert publish(rows, tmp_path)["estado"] == "sin_cambios"


def test_parallel_writer_blocked(tmp_path):
    publish(normalized(), tmp_path)
    with (tmp_path / ".publicacion.lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        with pytest.raises(ControlError):
            publish(normalized(), tmp_path)


def test_manual_table_untouched(tmp_path):
    manual = tmp_path / "decisiones.csv"
    manual.write_text("id,decision\ndemo,revisar\n")
    publish(normalized(), tmp_path)
    publish(normalized(source(enlace="https://drive.google.com/demo")), tmp_path)
    assert manual.read_text() == "id,decision\ndemo,revisar\n"


def test_tampered_csv_blocked(tmp_path):
    publish(normalized(), tmp_path)
    path = tmp_path / "actual.csv"
    text = path.read_text(encoding="utf-8-sig").replace("12.50", "13.50")
    path.write_text(text, encoding="utf-8-sig")
    with pytest.raises(ControlError):
        publish(normalized(), tmp_path)


def test_repository_output_blocked():
    with pytest.raises(ControlError):
        publish(normalized(), Path(__file__).parent / "salidas")


def test_missing_source_not_created(tmp_path):
    db = tmp_path / "missing.sqlite"
    with pytest.raises(sqlite3.Error):
        extract(db, tmp_path, tmp_path)
    assert not db.exists()


def test_csv_structure_corruption(tmp_path):
    publish(normalized(), tmp_path)
    path = tmp_path / "actual.csv"
    rows = list(csv.reader(io.StringIO(path.read_text(encoding="utf-8-sig"))))
    rows[0].pop()
    with path.open("w", newline="") as stream:
        csv.writer(stream).writerows(rows)
    with pytest.raises(ControlError):
        read_csv(path)
