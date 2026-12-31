"""Lo que hizo el agente, contado desde el registro: a qué cuentas entró, qué documentos tiene, qué falta y desde dónde sigue.

Son vistas: se calculan cada vez y no guardan nada. Las usan el agente, el Excel y la hoja de seguimiento, para que digan lo mismo.
Sin importes ni correos. De lo anterior a los hechos y a la bandeja de salida dicen «sin dato», no un cero.
"""

import hashlib
from collections import Counter

from .hechos import ACCESOS, SIN_DATO, contar
from .novedades import de_la_corrida, desde_que_hora, hora_local, momento, que_hacer
from .proveedores import CATALOGO

INGRESO = ("corrida", "fecha", "inicio", "fin", "proveedor", "cuenta", "solicitante", "modalidad", "autenticacion", "extraccion", "nuevos", "repetidos",
           "pendientes", "entrega", "proxima_accion")
DOCUMENTO = ("documento", "corrida", "proveedor", "cuenta", "periodo", "tipo", "referencia", "extraccion", "entrega", "estado", "creado", "drive",
             "verificacion")
PENDIENTE = ("proveedor", "cuenta", "periodo", "que", "continua", "hace_falta_entrar", "motivo")
ESTADO = ("proveedor", "cuenta", "empresa", "situacion", "ultima_corrida", "ultimo_resultado", "ultimo_acceso", "visitas", "accesos", "documentos", "en_drive",
          "por_verificar", "pendientes")

COMPROBADO = {"drive": "comprobada por Drive", "contrato_1": "comprobada por el flujo anterior"}
SIN_ABRIR = "no abrió el portal"
SEGUIR = {"pendiente": "entregar el archivo que ya está en el equipo", "fallida": "entregar el archivo que ya está en el equipo",
          "enviando": "comprobar en Drive si llegó, antes de enviarlo otra vez", "por_verificar": "comprobar en Drive si llegó, antes de enviarlo otra vez",
          "conflicto": "una persona decide cuál vale"}
SIGUE = {"falta": "buscarlo en la cuenta", "por revisar": "una persona revisa el documento", "pendiente": "una persona consigue el acceso a la cuenta"}


def _proveedor(texto):
    return str(texto or "").partition(":")[0]


def _modalidad(suyos, con_hechos):
    if not con_hechos:
        return SIN_DATO
    tipos = {h["tipo"] for h in suyos}
    if "visita" not in tipos:
        return SIN_ABRIR
    if "sesion_reutilizada" in tipos:
        return "sesión que seguía abierta"
    quien = next((h["responsable"] for h in suyos if h["tipo"] == "autenticacion_iniciada"), None)
    return {"agente": "acceso guardado", "persona": "lo hizo una persona"}.get(quien, "no llegó a ingresar")


def ingresos(registro, desde=None, cuenta=None, limite=500):
    """Una fila por corrida, la más reciente primero. Que haya fila no quiere decir que entró: lo dice `autenticacion`."""
    corte, hechos, salidas, filas = desde_que_hora(desde), {}, {}, []
    for h in registro.hechos():
        hechos.setdefault(h["corrida"], []).append(h)
    for s in registro.salidas():
        salidas.setdefault(s["corrida"], Counter())[s["estado"]] += 1
    con_hechos = registro.corridas_con_hechos()
    for c in registro.corridas(limite=limite):
        if (corte and momento(c["inicio"]) < corte) or (cuenta and cuenta.lower() not in c["proveedor"].lower()):
            continue
        suyos, fue = hechos.get(c["corrida"], []), salidas.get(c["corrida"], Counter())
        acceso = next((h["tipo"].removeprefix("acceso_").replace("_", " ") for h in reversed(suyos) if h["tipo"] in ACCESOS), None)
        sabe = c["corrida"] in con_hechos
        inicio, fin = hora_local(c["inicio"]) or "", hora_local(c["fin"]) or ""
        filas.append({
            "corrida": c["corrida"], "fecha": inicio[:10], "inicio": inicio[11:], "fin": fin[11:], "proveedor": _proveedor(c["proveedor"]),
            "cuenta": c["proveedor"], "solicitante": c["pidio"] or SIN_DATO, "modalidad": _modalidad(suyos, sabe),
            "autenticacion": acceso or ("no hubo" if sabe else SIN_DATO), "extraccion": c["estado"].replace("_", " "),
            "nuevos": c["nuevas"], "repetidos": c["ya_estaban"], "pendientes": sum(n for e, n in fue.items() if e not in ("confirmada", "descartada")),
            "entrega": ", ".join(f"{n} {e.replace('_', ' ')}" for e, n in sorted(fue.items())) or "sin entregas",
            "proxima_accion": que_hacer(c["estado"])})
    return filas


def documentos(registro):
    """Una fila por documento: cada factura, cada recibo y cada versión que salió hacia una carpeta."""
    salidas, filas = {}, []
    for s in registro.salidas():
        if s["estado"] != "descartada":
            salidas.setdefault((s["proveedor"], s["clave"], s["tipo"]) if s["clave"] else s["entrega"], []).append(s)

    def fila(llave, d, s):
        dudoso = s and s["estado"] in ("enviando", "por_verificar", "conflicto")
        estado = s["estado"].replace("_", " ") if dudoso else "en Drive" if d["entrega"] else d["estado"]
        return {"documento": f"d-{hashlib.sha256('|'.join(map(str, llave)).encode()).hexdigest()[:12]}", "corrida": d["corrida"],
                "proveedor": d["proveedor"], "cuenta": (s and s["cuenta"]) or d["cuenta"] or SIN_DATO, "periodo": d["periodo"] or SIN_DATO,
                "tipo": d["tipo"], "referencia": d["referencia"] or "", "extraccion": hora_local(d["bajada"]), "entrega": hora_local(d["entregada"]),
                "estado": estado, "creado": {"creado": "creado", "ya_estaba": "reutilizado"}.get(s and s["resultado"], SIN_DATO if d["entrega"] else ""),
                "drive": (s and s["remoto"]) or "", "verificacion": COMPROBADO.get(s and s["origen_huella"]) or (
                    s["estado"].replace("_", " ") if dudoso else SIN_DATO if d["entrega"] else "sin entregar")}

    for d in _papeles(registro):
        suyas = salidas.pop((d["proveedor"], d["clave"], d["tipo"]), [])
        filas.append(fila((d["proveedor"], d["clave"], d["tipo"]), d, suyas[-1] if suyas else None))
    for sueltas in salidas.values():
        for s in sueltas:
            filas.append(fila((s["entrega"],), {**s, "bajada": s["creada"], "entregada": s["confirmada"], "entrega": s["enlace"], "estado": s["estado"]}, s))
    return sorted(filas, key=lambda f: (f["proveedor"], f["cuenta"], str(f["periodo"]), f["tipo"], f["referencia"], f["documento"]))


def _papeles(registro):
    """Cada documento con su cuenta: la de su corrida o, en los viejos que no la guardaron, la única que se ve con ese correo tapado."""
    corridas, vistas = {}, {}
    for c in registro.corridas(limite=100_000):
        corridas[c["corrida"]] = c["proveedor"]
        if c["cuenta"]:
            vistas.setdefault((_proveedor(c["proveedor"]), c["cuenta"]), set()).add(c["proveedor"])
    salida = []
    for d in registro.documentos():
        posibles = vistas.get((d["proveedor"], d.pop("tapado")), ())
        salida.append({**d, "cuenta": corridas.get(d["corrida"]) or (next(iter(posibles)) if len(posibles) == 1 else None)})
    return salida


def _meses_pedidos(registro, papeles):
    """Lo que se debe: (cuenta, mes) → su fila de `entregas`.

    Esa tabla usa el nombre de la carpeta. De qué cuenta es sale de la lista autorizada o, si aún no se anotó, de sus facturas ya entregadas."""
    por_clave, filas = {d["clave"]: d["cuenta"] for d in papeles if d["cuenta"]}, registro.entregas()
    alias = {(_proveedor(por_clave[c]), e["cuenta"]): por_clave[c] for e in filas for c in (e["claves"] or "").split("\n") if c in por_clave}
    alias.update({(c["proveedor"], c["carpeta"]): c["cuenta"] for c in registro.cuentas()})
    salida = {}
    for e in filas:  # las filas de un mes que aún no tocaba no decían el proveedor: vale si ese nombre es de una sola cuenta
        suyas = [texto for (p, nombre), texto in alias.items() if nombre == e["cuenta"] and e["proveedor"] in (None, "", p)]
        salida[suyas[0] if len(suyas) == 1 else e["cuenta"], e["mes"]] = e
    return salida


def por_entregar(registro):
    """Los documentos que ya están en el equipo y faltan en la carpeta compartida: solo de cuentas y meses que se pidieron.

    Mira los documentos y no lo que dice `entregas`, que guarda cómo estaba todo la última vez que se entregó."""
    papeles = _papeles(registro)
    pedidos = _meses_pedidos(registro, papeles)
    return [d for d in papeles if not d["entrega"] and (d["cuenta"], d["periodo"]) in pedidos and (d["estado"] == "descargado" or d["tipo"] == "factura")]


def pendientes(registro):
    """Lo que falta y el primer paso que falta. Lo que ya está en el equipo o en Drive no obliga a entrar a la cuenta."""
    filas, vistas, en_camino = [], set(), set()

    def falta(cuenta, periodo, que, continua, entrar, motivo, proveedor=None):
        filas.append({"proveedor": proveedor or _proveedor(cuenta), "cuenta": cuenta, "periodo": periodo, "que": que, "continua": continua,
                      "hace_falta_entrar": "sí" if entrar else "no", "motivo": motivo or ""})

    for s in registro.salidas():
        if s["estado"] in SEGUIR:
            en_camino.add((s["proveedor"], s["clave"], s["tipo"]))
            falta(s["cuenta"], s["periodo"], f"{s['tipo']} {s['referencia']}", SEGUIR[s["estado"]], False, s["motivo"], s["proveedor"])
    papeles = _papeles(registro)
    for d in por_entregar(registro):
        if (d["proveedor"], d["clave"], d["tipo"]) not in en_camino:
            falta(d["cuenta"], d["periodo"], f"{d['tipo']} {d['referencia'] or ''}".strip(), SEGUIR["pendiente"], False, None, d["proveedor"])
    for (cuenta, mes), e in _meses_pedidos(registro, papeles).items():
        suyas = {t: {d["clave"]: d["estado"] for d in papeles if (d["cuenta"], d["periodo"], d["tipo"]) == (cuenta, mes, t)} for t in ("factura", "recibo")}
        dice = {"factura": e["factura"], "recibo": e["recibo"]}
        if suyas["factura"]:  # lo que hay manda sobre lo anotado antes
            dice["factura"] = None
            if e["recibo"] not in ("no hay", "por revisar"):
                dice["recibo"] = ("falta" if set(suyas["factura"]) - set(suyas["recibo"]) else
                                  "por revisar" if "por revisar" in suyas["recibo"].values() else None)
        for tipo, como in dice.items():
            if como in SIGUE:
                falta(cuenta, mes, f"{tipo} {como}", SIGUE[como], como == "falta", e["motivo"], e["proveedor"] or (None if ":" in cuenta else SIN_DATO))
    for c in registro.corridas(limite=500):
        if c["proveedor"] in vistas:
            continue
        vistas.add(c["proveedor"])
        if c["estado"] not in ("completado", "en_curso"):
            falta(c["proveedor"], "", "la última corrida no terminó", que_hacer(c["estado"]), True, de_la_corrida(c["estado"])[1])
    return filas


def cuentas(registro):
    """Cómo está cada cuenta: la situación sale de la lista autorizada, y los accesos, de los hechos."""
    fichas, resumen = {c["cuenta"]: c for c in registro.cuentas()}, {c["cuenta"]: c for c in registro.resumen_por_cuenta()}
    papeles, falta = {}, Counter(p["cuenta"] for p in pendientes(registro))
    for d in documentos(registro):
        papeles.setdefault(d["cuenta"], []).append(d["estado"])
    accesos = {h["cuenta"]: h["hora"] for h in registro.hechos() if h["tipo"] == "acceso_confirmado"}
    filas = []
    for texto in sorted({*fichas, *resumen, *papeles} - {SIN_DATO}):
        ficha, suyo, docs = fichas.get(texto, {}), resumen.get(texto, {}), papeles.get(texto, [])
        politica = CATALOGO.get(_proveedor(texto))
        filas.append({
            "proveedor": politica.nombre if politica else _proveedor(texto), "cuenta": texto, "empresa": ficha.get("empresa") or "por confirmar",
            "situacion": ficha.get("estado") or "fuera de la lista", "ultima_corrida": suyo.get("ultima_vez") or "",
            "ultimo_resultado": (suyo.get("ultimo") or "nunca se ha pedido").replace("_", " "),
            "ultimo_acceso": hora_local(accesos[texto]) if texto in accesos else SIN_DATO if suyo.get("corridas_sin_dato") else "",
            "visitas": suyo.get("visitas", 0), "accesos": suyo.get("accesos", 0), "documentos": len(docs),
            "en_drive": docs.count("en Drive"), "por_verificar": sum(e in ("por verificar", "enviando", "conflicto") for e in docs),
            "pendientes": falta[texto]})
    return filas


def ver(registro, desde=None, cuenta=None):
    """Para el agente: los totales de ese tramo, los ingresos y lo que falta. Los totales salen de los hechos, no de contar corridas."""
    corte = desde_que_hora(desde)
    suya = lambda texto: not cuenta or cuenta.lower() in str(texto or "").lower()  # noqa: E731
    hechos = [h for h in registro.hechos() if suya(h["cuenta"]) and (corte is None or momento(h["hora"]) >= corte)]
    filas, falta = ingresos(registro, desde, cuenta), [p for p in pendientes(registro) if suya(p["cuenta"])]
    sin_dato = sum(1 for f in filas if f["modalidad"] == SIN_DATO)
    return {"desde": desde or "siempre", "totales": {"corridas": len(filas), "corridas_sin_dato": sin_dato, **(
                contar(hechos) if len(filas) > sin_dato or hechos else dict.fromkeys(contar([]), SIN_DATO))},
            "entro_a": sorted({h["cuenta"] for h in hechos if h["tipo"] == "acceso_confirmado" and h["cuenta"]}),
            "ingresos": filas[:30], "pendientes": falta[:30], "pendientes_en_total": len(falta)}
