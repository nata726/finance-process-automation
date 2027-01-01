"""Prepara la práctica: su configuración local y una exportación de gastos inventada.

    make configurar-practica MODELO=proveedor:modelo   crea lo que falte; no pisa lo que haya
    make datos-practica CORTE=1                        deja una exportación inventada: 1, 2, 3 (casos raros) o danado
    make comparar                                      compara el corte 3 con un reporte inventado del Project Manager

La clave del servicio se genera al azar y no se muestra. Nada de aquí lee configuración ni datos reales.
"""

import csv
import json
import os
import secrets
import subprocess
import sys
from datetime import date
from pathlib import Path

LAB = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(LAB))  # se corre como archivo desde «make»: así encuentra las demás carpetas

from integraciones.cuentas.entrega import leer_lista  # noqa: E402
from integraciones.cuentas.registro import Registro  # noqa: E402

CARPETA = LAB / "salidas" / "practica"
ENCABEZADOS = ("ID", "Date", "Expense", "Account", "Person", "Category", "PO", "Amount", "Currency", "Status", "Source")
FALTA, TIENE, ESPERA = "Waiting for the receipt", "Matched", "Waiting for charge"
UNO, DOS, TRES = (("Persona Uno", "Banco Prueba 1111"), ("Persona Dos", "Banco Prueba 2222"), ("Persona Tres", "Banco Prueba 3333"))
# (identificador, día, comercio, titular, importe, estado)
CARGOS = (
    ("p-01", "2026-10-06", "HOTEL DE PRUEBA", UNO, "-101.00", FALTA),
    ("p-02", "2026-10-14", "TAXI DE PRUEBA", DOS, "-12.50", FALTA),
    ("p-03", "2026-10-20", "CAFETERIA INVENTADA", DOS, "-8.40", TIENE),
    ("p-04", "2026-11-03", "ADOBE *000", UNO, "-10.70", FALTA),
    ("p-05", "2026-11-09", "PAPELERIA INVENTADA", TRES, "-23.15", FALTA),
    ("p-06", "2026-11-17", "HOTEL DE PRUEBA", TRES, "-140.00", TIENE),
    ("p-07", "2026-11-25", "TAXI DE PRUEBA", UNO, "-9.90", FALTA),
    ("p-08", "2026-12-03", "ADOBE *000", UNO, "-10.80", FALTA),
    ("p-09", "2026-12-07", "SOFTWARE DE PRUEBA", DOS, "-45.00", FALTA),
    ("p-10", "2026-12-11", "CAFETERIA INVENTADA", TRES, "-6.30", TIENE),
    ("p-11", "2026-12-14", "TAXI DE PRUEBA", TRES, "-14.20", ESPERA),
    ("p-12", "2026-12-16", "HOTEL DE PRUEBA", DOS, "-99.00", FALTA),
)
NUEVOS = (("p-13", "2026-12-21", "TAXI DE PRUEBA", UNO, "-11.10", FALTA),
          ("p-14", "2026-12-22", "PAPELERIA INVENTADA", DOS, "-30.00", TIENE))
# El tercer corte trae lo que el modelo separa: pagos, intereses, reembolsos, tarjetas sin persona y otros estados.
NADIE, NADIE_2 = ("", "Banco Prueba 4444"), ("", "Banco Prueba 5555")
RAROS = (("p-15", "2026-12-22", "PAYMENT THANK YOU - WEB", UNO, "300.00", FALTA),
         ("p-16", "2026-12-22", "INTEREST CHARGED", UNO, "-4.00", FALTA),
         ("p-17", "2026-12-04", "ADOBE *000", UNO, "10.80", FALTA),
         ("p-18", "2026-12-23", "TAXI DE PRUEBA", NADIE, "-7.00", FALTA),
         ("p-19", "2026-12-23", "PAPELERIA INVENTADA", NADIE_2, "-8.00", FALTA),
         ("p-20", "2026-12-24", "HOTEL DE PRUEBA", DOS, "-50.00", "Amount mismatch"),
         ("p-21", "2026-12-24", "PARQUEADERO INVENTADO", TRES, "-3.00", "Matched without receipt"),
         ("p-22", "2026-12-24", "TAXI DE PRUEBA", TRES, "-5.50", "Estado inventado"))
VUELVEN = ("p-03",)  # tenía recibo y en el tercer corte vuelve a faltar
FUENTE = {"compania": "Compañía inventada", "formato_fecha": "mes/dia", "signo_del_cargo": "negativo"}
# El reporte inventado del Project Manager: qué cargos trae, a nombre de quién cambia y qué filas agrega.
EN_EL_REPORTE = ("p-03", "p-04", "p-07", "p-08", "p-09", "p-12", "p-13", "p-13", "p-14", "p-18", "p-19", "p-20")
OTRO_TITULAR = {"p-18": "Persona Tres", "p-19": "Persona Dos"}
AGREGADOS = (("Persona Uno", "2026-09-15", "HOTEL DE PRUEBA", "1111", "61.00"),
             ("Persona Dos", "2026-12-10", "COMERCIO QUE NADIE CONOCE", "2222", "77.00"))
DIFERENCIAS = {"ya_en_el_libro": 1, "sin_regla": 3, "titular": 2, "por_revisar": 1, "otra_hora": 1, "otro_periodo": 1, "repetido": 1,
               "sin_explicar": 1}
LLEGARON = ("p-01", "p-02")  # en el segundo corte ya tienen su recibo
FACTURAS = (("2026-11-03", "INV-PRUEBA-1", "10.70"), ("2026-12-03", "INV-PRUEBA-2", "10.80"))


def _escribir(ruta, texto):
    """Crea el archivo solo para la persona dueña del equipo. Si ya existe, lo deja como está."""
    ruta.parent.mkdir(parents=True, exist_ok=True)
    try:
        abierto = os.open(ruta, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    except FileExistsError:
        print(f"  ya existe   {ruta.name}: no se tocó")
        return
    with os.fdopen(abierto, "w", encoding="utf-8") as archivo:
        archivo.write(texto)
    print(f"  creado      {ruta.name}")


def _variable(modelo):
    proveedor = modelo.partition(":")[0]
    return f"{proveedor.removesuffix('_genai').upper()}_API_KEY" if proveedor else ""


def configurar(modelo="", servicio=LAB / "servicio/.env", asistente=LAB / "nucleo/configuracion/practica/.env.prueba"):
    _escribir(servicio, f"# Solo práctica.\nAGENTE_CLAVE={secrets.token_hex(32)}\n")
    texto = (LAB / "nucleo/configuracion/practica/ejemplo.env").read_text(encoding="utf-8")
    for marca, valor in (("@MODELO@", modelo), ("@VARIABLE@", _variable(modelo)), ("@CARPETA@", str(CARPETA)),
                         ("@LAB@", str(LAB))):
        texto = texto.replace(marca, valor)
    _escribir(asistente, texto)


def _acceso_en_el_llavero(cuenta):
    """¿Hay un acceso guardado para esa cuenta? Solo mira si existe: no lo lee."""
    item = f"finanzas-{cuenta.replace(':', '-')}"
    return subprocess.run(["security", "find-generic-password", "-s", item], capture_output=True).returncode == 0


def configurar_real(prueba=LAB / "nucleo/configuracion/practica/.env.prueba", real=LAB / "nucleo/configuracion/real/.env.real",
                    lista=LAB / "salidas/real/cuentas-adobe.txt", casa=None, tiene_acceso=_acceso_en_el_llavero,
                    entrega=LAB / "salidas/real/entrega-adobe.txt"):
    """El asistente con cuentas reales usa el mismo modelo de la práctica, y nada más de ella."""
    casa = casa or Path.home() / "hermes-adobe"
    if not prueba.exists():
        raise SystemExit("Falta la configuración del asistente. Créala con: make configurar-practica MODELO=proveedor:modelo")
    modelo = dict(x.split("=", 1) for x in prueba.read_text(encoding="utf-8").splitlines() if "=" in x and not x.startswith("#"))
    texto = (LAB / "nucleo/configuracion/practica/ejemplo.env").read_text(encoding="utf-8")
    for marca, valor in (("@CARPETA@/puntos", str(Path.home() / "hermes-lifemiles")), ("@CARPETA@", str(LAB / "salidas/real")),
                         ("agente-prueba", "agente-real"), ("@LAB@", str(LAB)), (":8781", ":8780"), (":2025", ":2024"),
                         ("@MODELO@", modelo.get("AGENTE_MODELO", "")), ("@VARIABLE@", modelo.get("AGENTE_CLAVE_ENV", ""))):
        texto = texto.replace(marca, valor)
    _escribir(real, "\n".join(x for x in texto.splitlines() if not x.startswith("#")).strip() + "\n")
    # Las cuentas que ya tienen ventana propia y acceso guardado. La persona borra las que no quiera.
    propias = sorted(f"adobe:{c.name}" for c in casa.iterdir() if c.name != "chrome" and (c / "chrome").is_dir()) if casa.exists() else []
    if (casa / "chrome").is_dir():
        propias.insert(0, "adobe")
    if entrega.exists():  # si ya hay lista de entrega, manda ella: a las pendientes no se entra
        activas = {texto for texto, _ in leer_lista(entrega)[0]}
        propias = [c for c in propias if c in activas]
    _escribir(lista, "\n".join(["# Las cuentas de Adobe que se actualizan, una por línea. Borra las que no quieras.",
                                *(c for c in propias if tiene_acceso(c))]) + "\n")


def cuentas_adobe(lista=LAB / "salidas/real/cuentas-adobe.txt"):
    lineas = (x.strip() for x in Path(lista).read_text(encoding="utf-8").splitlines()) if Path(lista).exists() else ()
    return ",".join(x for x in lineas if x and not x.startswith("#"))


def cargos(corte):
    if corte == "danado":  # la exportación se cortó a la mitad
        return CARGOS[:5]
    if corte in ("2", "3"):
        segundo = tuple((*c[:5], TIENE) if c[0] in LLEGARON else c for c in CARGOS) + NUEVOS
        return segundo if corte == "2" else tuple((*c[:5], FALTA) if c[0] in VUELVEN else c for c in segundo) + RAROS
    return CARGOS


def reporte_inventado():
    por_id = {c[0]: c for c in cargos("3")}
    for ident in EN_EL_REPORTE:
        _, dia, comercio, (persona, cuenta), importe, _ = por_id[ident]
        yield OTRO_TITULAR.get(ident, persona), dia, comercio, cuenta[-4:], importe.lstrip("-")
    yield from AGREGADOS


def sembrar(corte="1", carpeta=CARPETA):
    carpeta = Path(carpeta)
    (carpeta / "gastos").mkdir(parents=True, exist_ok=True)
    (carpeta / "gastos" / "fuente.json").write_text(json.dumps(FUENTE, ensure_ascii=False) + "\n", encoding="utf-8")
    if corte == "3":
        with open(carpeta / "reporte-inventado.csv", "w", encoding="utf-8", newline="") as archivo:
            csv.writer(archivo).writerows([("Titular", "Fecha", "Comercio", "Tarjeta", "Importe"), *reporte_inventado()])
    ruta = carpeta / "gastos" / f"corte-{corte}.csv"
    with open(ruta, "w", encoding="utf-8", newline="") as archivo:
        csv.writer(archivo).writerows([ENCABEZADOS, *(
            (ident, dia, comercio, cuenta, persona, "", "", importe, "USD", estado, "Bank charge")
            for ident, dia, comercio, (persona, cuenta), importe, estado in cargos(corte))])
    (carpeta / "facturas").mkdir(exist_ok=True)
    registro = Registro(carpeta / "facturas" / "facturas.sqlite")
    for dia, numero, total in FACTURAS:
        registro.guardar("adobe", "cuenta-de-prueba", numero, {"fecha": date.fromisoformat(dia), "numero": numero,
                                                               "moneda": "USD", "total": total}, f"{numero}.pdf")
    ajustes = carpeta / "puntos" / "datos" / "ajustes.json"  # millas de práctica, sin la carpeta de la cuenta real
    if not ajustes.exists():
        ajustes.parent.mkdir(parents=True, exist_ok=True)
        ajustes.write_text('{"modo": "practica"}\n', encoding="utf-8")
    return ruta


def main(argumentos):
    orden, valor = (argumentos + ["", ""])[:2]
    if orden == "configurar":
        if valor and ":" not in valor:
            raise SystemExit("El modelo va como proveedor:modelo")
        configurar(valor)
        if not valor:
            print("  falta el modelo: escribe AGENTE_MODELO y AGENTE_CLAVE_ENV en nucleo/configuracion/practica/.env.prueba, si no están")
    elif orden == "configurar-real":
        configurar_real()
    elif orden == "cuentas-adobe":
        print(cuentas_adobe())
    elif orden == "datos" and (valor or "1") in ("1", "2", "3", "danado"):
        print(f"  exportación inventada: {sembrar(valor or '1').relative_to(LAB)}")
    else:
        raise SystemExit("Uso: python comun/practica.py configurar [proveedor:modelo] | datos [1|2|3|danado]")


if __name__ == "__main__":
    main(sys.argv[1:])
