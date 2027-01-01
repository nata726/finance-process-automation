"""Los hechos de cada cuenta: qué se pidió, cuándo se abrió el portal, si hubo que autenticarse y si de verdad se entró.

Una corrida no es una visita, una visita no es un intento y un intento no es un acceso. Cada cosa es un hecho aparte, con su hora:

    solicitud → corrida → visita → intento de autenticación (o sesión reutilizada) → reto → acceso → extracción → entrega

El comienzo y el final de la corrida ya están en `corridas`; aquí va lo que pasa adentro. Solo se agrega: un fallo posterior no
cambia el resultado del acceso. Lo que se escribe sale de listas cerradas: ni correos, ni claves, ni códigos, ni textos del sitio.
"""

import re
import uuid
from contextlib import contextmanager

HECHO = ("hecho", "hora", "tipo", "cuenta", "trabajo", "corrida", "visita", "intento", "reto", "entrega", "motivo", "evidencia", "responsable")
TIPOS = ("solicitud", "visita", "autenticacion_iniciada", "sesion_reutilizada",
         "verificacion_solicitada", "verificacion_resuelta", "verificacion_sin_resolver",
         "acceso_confirmado", "acceso_sin_comprobar", "acceso_rechazado", "acceso_bloqueado", "acceso_sin_terminar",
         "extraccion_iniciada", "extraccion_finalizada",
         "entrega_iniciada", "entrega_confirmada", "entrega_por_verificar", "entrega_en_conflicto", "entrega_fallida")
SIN_DATO = "sin dato"
ACCESOS = tuple(t for t in TIPOS if t.startswith("acceso_"))
_PALABRA = re.compile(r"[a-z][a-z0-9_]{0,39}")

# Cómo terminó el ingreso → el hecho que queda. Lo que no está aquí es un ingreso que no terminó.
_FINAL = {"clave_rechazada": "acceso_rechazado", "captcha": "acceso_bloqueado", "falta_codigo": "acceso_bloqueado",
          "otra_cuenta": "acceso_bloqueado", "otro_sitio": "acceso_bloqueado"}
_DE_INGRESO = ("correo", "clave", "codigo", "enviar_codigo", "usar_clave")
_RETOS = {"codigo": "codigo", "captcha": "soy_humano"}


def nuevo(letra):
    return f"{letra}-{uuid.uuid4().hex[:12]}"


def palabra(valor):
    """Un motivo de una sola palabra. Cualquier otra cosa puede traer datos y queda como «otro»."""
    return None if valor is None else valor if _PALABRA.fullmatch(str(valor)) else "otro"


class Visita:
    """Una apertura del portal, efectiva desde `abierta()`: antes de eso no deja ningún hecho. Lleva la cuenta de si hubo que autenticarse, qué retos aparecieron y cómo terminó."""

    def __init__(self, registro):
        self._registro, self.id, self._abierta = registro, nuevo("v"), False
        self._intento = self._reto = self._que_reto = self._con_clave = self._vio_ingreso = self._codigo_escrito = self._cerrada = None

    def abierta(self):
        self._abierta = True
        self._anotar("visita")

    def _anotar(self, tipo, **mas):
        self._registro.anotar_hecho(tipo, visita=self.id, intento=self._intento, **mas)

    def pantalla(self, actual):
        """Cada pantalla distinta que muestra el sitio. Aquí se abren y se cierran los retos."""
        self._vio_ingreso = self._vio_ingreso or actual in _DE_INGRESO
        if actual == "cargando" or actual == self._que_reto:
            return
        # Un código solo está resuelto cuando el sitio deja seguir: a la clave o adentro.
        if self._reto and (self._que_reto == "captcha" or actual in ("clave", "dentro")):
            self._cerrar_reto("verificacion_resuelta")
        if actual in _RETOS and not self._reto:
            self._reto, self._que_reto = nuevo("r"), actual
            self._anotar("verificacion_solicitada", reto=self._reto, motivo=_RETOS[actual])

    def _cerrar_reto(self, tipo, motivo=None):
        self._anotar(tipo, reto=self._reto, motivo=motivo or _RETOS[self._que_reto],
                     responsable="agente" if self._codigo_escrito and self._que_reto == "codigo" else "persona")
        self._reto = self._que_reto = None

    def autenticar(self, con=None):
        """Se empezó a dar el acceso guardado. `con`: «clave» o «codigo», cuando ya se escribió."""
        self._con_clave, self._codigo_escrito = self._con_clave or con == "clave", self._codigo_escrito or con == "codigo"
        if not self._intento:
            self._intento = nuevo("i")
            self._anotar("autenticacion_iniciada", responsable="agente")

    def terminar(self, estado, evidencia=None):
        """El resultado del acceso, una sola vez. `evidencia`: cómo se supo de quién es la sesión."""
        if self._cerrada or not self._abierta:  # si el portal no llegó a abrir, no hubo ni visita ni acceso
            return
        self._cerrada = True
        if self._reto:
            rechazado = self._codigo_escrito and self._que_reto == "codigo"
            self._cerrar_reto("verificacion_sin_resolver", "no_aceptada" if rechazado else "espera_a_una_persona" if estado == "captcha" else "vencida")
            estado = "codigo_rechazado" if rechazado and estado == "falta_codigo" else estado
        if estado in ("dentro", "otra_cuenta") and not self._intento:
            if self._vio_ingreso:  # lo escribió alguien en la ventana
                self._intento = nuevo("i")
                self._anotar("autenticacion_iniciada", responsable="persona")
            else:
                self._anotar("sesion_reutilizada")
        if estado == "dentro":
            evidencia = evidencia or ("credencial" if self._con_clave else None)
            self._anotar("acceso_confirmado" if evidencia else "acceso_sin_comprobar", evidencia=evidencia)
        else:
            self._anotar("acceso_rechazado" if estado == "codigo_rechazado" else _FINAL.get(estado, "acceso_sin_terminar"), motivo=estado)

    @property
    def con_clave(self):
        return bool(self._con_clave)

    @contextmanager
    def extrayendo(self):
        """Quien extrae deja en `fin["motivo"]` cómo terminó; si se cae, queda «cortada»."""
        fin = {"motivo": "cortada"}
        self._anotar("extraccion_iniciada")
        try:
            yield fin
        finally:
            self._anotar("extraccion_finalizada", motivo=fin["motivo"])


def contar(hechos):
    """Los recuentos de una cuenta. Solo suman hechos: nunca se deducen de cuántas corridas hubo."""
    cuantos = lambda *tipos: sum(1 for h in hechos if h["tipo"] in tipos)  # noqa: E731
    return {"visitas": cuantos("visita"), "autenticaciones": cuantos("autenticacion_iniciada"), "sesiones_reutilizadas": cuantos("sesion_reutilizada"),
            "accesos": cuantos("acceso_confirmado"), "accesos_sin_comprobar": cuantos("acceso_sin_comprobar"), "rechazos": cuantos("acceso_rechazado"),
            "bloqueos": cuantos("acceso_bloqueado"), "retos": cuantos("verificacion_solicitada")}
