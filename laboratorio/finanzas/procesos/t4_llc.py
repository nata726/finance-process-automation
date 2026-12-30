"""El lote de categorización con el formato de Inflight LLC: CSV de Chase, pestañas CC y ChK y sus reglas.

Los pasos, el registro, la recuperación y la autorización son los de `t4.Lote`.
"""

import json

import libro_llc
from chase import comprobar_saldos, identificar, leer_csv
from t4 import Lote
from t4_reglas import Configuracion, clave_aplazada, decidir
from tablas import DECISIONES, decisiones_de, leer_tabla

APLAZADAS = {"R-002", "R-003"}


class LoteLLC(Lote):
    DISPOSICIONES = ("nuevo", "repetido", "pendiente", "omitido")
    leer_extracto = staticmethod(leer_csv)

    @property
    def insumos(self):
        *otros, copia = super().insumos
        return [*otros, *(r for r in (self._ruta_decisiones,) if r.exists()), copia]

    @property
    def _ruta_decisiones(self):
        return self.entrada.parent / "decisiones.csv"

    @staticmethod
    def leer_libro(ruta):
        return libro_llc.leer_libro(ruta, identificar)

    def _configuracion(self):
        return Configuracion(json.loads((self.entrada / "reglas.json").read_text(encoding="utf-8")))

    def _respuestas(self):
        """Lo que respondió una persona sobre la categorización: «confirmar» o «cerrar»."""
        return {i: d["decision"] for i, d in decisiones_de(leer_tabla(self._ruta_decisiones, DECISIONES), "t4").items()}

    def _decidir(self, filas, registro):
        libro = self.leer_libro(self.copia)
        corriente = [v for v in libro if v["cuenta"] == "corriente"]
        corte = max((v["fecha"] for v in corriente), default=None)
        arriba = next((v["saldo"] for v in corriente if v["fecha"] == corte), None)
        comprobar_saldos([f for f in filas if f["cuenta"] == "corriente"], arriba, corte)
        decididas = decidir(filas, libro, self._configuracion(), self.hoy, registro.vistas(), self._respuestas())
        registro.recordar_claves(clave_aplazada(f) for f in decididas if f["disposicion"] == "pendiente" and f["regla"] in APLAZADAS)
        return [{"categoria": "", **f} for f in decididas]

    def _armar(self, preparada, nuevas):
        return libro_llc.escribir(self.copia, preparada, nuevas, self._configuracion(), self.salida)

    def _con_dudas(self, resultado):
        """Las filas que ya se escribieron y todavía esperan que Daniel las mire."""
        respuestas = self._respuestas()
        resultado["dudas"] = [f for filas in self.entregados().values() for f in filas if f["dudas"] and f["id"] not in respuestas]
        return resultado

    def publicar(self, pedido=None):
        return self._con_dudas(super().publicar(pedido))

    def preparar(self):
        return self._con_dudas(super().preparar())

    def movimientos(self):
        return self.para_viajes(self.leer_libro(self.copia))

    def para_viajes(self, filas):
        """Vuelos y millas comparan aerolínea y categoría: aquí se pasan a los nombres que esperan."""
        ruta = self.entrada / "programas.json"
        programas = json.loads(ruta.read_text(encoding="utf-8")) if ruta.exists() else {}
        patrones = {nombre: a["patron"] for nombre, a in programas.get("aerolineas", {}).items() if "patron" in a}
        categorias = programas.get("categorias", {})
        return [{**f, "descripcion": next((n for n, p in patrones.items() if p in f["descripcion"].upper()), f["descripcion"]),
                 "categoria": categorias.get(f"{f.get('J', '')}|{f.get('K', '')}", f.get("J", ""))} for f in filas]
