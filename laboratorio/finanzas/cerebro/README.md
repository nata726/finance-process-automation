# Agente de Finanzas

Es el agente que piensa: planifica, decide qué herramienta usar, explica el resultado, pide permiso y propone lo que aprendió. El trabajo lo hace el [servicio de Finanzas](../servicio/README.md) con reglas fijas; el agente nunca calcula ni escribe cifras.

## Qué hace

| Pieza | Qué hace |
|---|---|
| `agente.py` | El agente profundo, con un subagente de millas, su plan paso a paso y la memoria de largo plazo en `/memories/` |
| `herramientas.py` | Estado y trabajos del servicio; revisar millas de LifeMiles (pide permiso); revisar AAdvantage con la actividad que copió la persona; movimientos guardados; exportar |
| `exportar.py` | Escribe CSV y Excel normalizados desde la memoria de millas, abre la carpeta y, si está configurado, los sube a Drive por n8n. El modelo no toca las cifras |
| `instrucciones.md` | Cómo trabaja y lo que nunca hace |
| `panel.py` y `panel.html` | Panel local: conversación, plan, cada paso, permisos y lecciones |
| `conversar.py` | La misma conversación desde la terminal |

## Reglas

- **Permiso:** pide permiso antes de entrar a una cuenta (`revisar_millas`).
- **Cifras:** salen de las herramientas tal cual. Al modelo le llegan recuentos y resultados por vuelo.
- **Memoria:** el agente propone lecciones en `/memories/propuestas/`. Solo lee las que una persona aprobó desde el panel, en `/memories/aprobadas/lecciones.md`, y no puede escribir ahí.
- **AAdvantage:** nunca abre el sitio de American, porque sus condiciones exigen un permiso escrito. La persona entra, copia su actividad y corre `../puntos/aadvantage_paso_a_paso.sh`.
- **Datos reales de Finanzas:** solo con la autorización de la Gerencia (P-03).

## Encenderlo

Tiene su propio entorno; `uv.lock` y `.env` no se versionan.

1. **`.env`** (no se versiona) con estas variables:
   - `AGENTE_MODELO`: el proveedor y el modelo;
   - `AGENTE_CLAVE_ENV`: el nombre de la variable donde el proveedor espera su clave;
   - `LANGSMITH_TRACING=false`;
   - `SERVICIO_URL=http://127.0.0.1:8780`;
   - y, para subir a Drive, `N8N_SUBIR_URL`.
2. **La clave del modelo** va en el Llavero del Mac, con el nombre `finanzas-modelo`: `security add-generic-password -U -s finanzas-modelo -a agente -w`. Con `-w` al final, la clave se pide sin que se vea.
3. **El servicio de Finanzas** tiene que estar encendido.
4. **`./encender.sh`** levanta el servidor local de LangGraph (127.0.0.1:2024) y el panel (http://127.0.0.1:8791).
   - Studio también funciona, en `https://smith.langchain.com/studio/?baseUrl=http://127.0.0.1:2024`, con una cuenta de LangSmith; los rastros quedan apagados.
5. **Desde la terminal:** `uv run python conversar.py "Revisa mis millas"`.

## Pruebas

`uv run pytest`. Usan un modelo falso que sigue un guion y comprueban que:
- las herramientas funcionan contra un servicio de prueba;
- el agente tiene su plan y no escribe en lo aprobado;
- lee las lecciones aprobadas;
- exporta con las mismas cifras de la memoria;
- el texto copiado de AAdvantage no vuelve al modelo.
