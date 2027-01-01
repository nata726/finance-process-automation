---
tipo: laboratorio
estado: borrador
fecha: 2026-12-31
vigencia: respaldo
---

# El ciclo anterior

Prueba de concepto del 16 al 18 de diciembre, con **datos ficticios**. El agente vigente está en [`agente/`](../../agente/README.md). Las reglas, el Excel y los datos inventados los toma de esa carpeta.

Antes del agente actual, este ciclo quedaba encendido y corría solo en el horario de su política. [Qué hace, cómo se conecta y qué demostró](../../docs/archivo/05-prueba-de-concepto/README.md).

```bash
./agente.sh ensayar              # el ensayo completo, con un corte a la mitad
./agente.sh preparar CARPETA     # un caso ficticio, con su política en modo sombra
./agente.sh iniciar CARPETA      # encender
./agente.sh estado CARPETA       # si está encendido y qué ha hecho
./agente.sh detener              # apagar
python3 registro/comprobar_registro.py CARPETA/salida/registro
```

Para consultar el registro desde un asistente hay un servidor MCP de solo lectura. El asistente lo abre con esta orden, con las dos rutas completas:

```bash
python conductores/servidor_consulta.py CARPETA/salida/registro
```

La persona cambia `politica-ciclo.json` (horario, modo, remitentes y límites) y `accesos.json` (qué fuentes se pueden usar) en la carpeta del caso. El agente los lee y no los puede ampliar.

## Qué tiene

| Carpeta o archivo | Qué es |
|---|---|
| `conductores/` | El ciclo, su política, Hermes y la comparación con LangGraph. [Propuesta y resultados](conductores/HERMES.md) |
| `registro/` | Comprobador del historial y orden de los pendientes |
| `agente.sh` | Enciende, apaga y ensaya el ciclo |
| `finanzas_local.py` e `instalar-local.sh` | La copia que se instala en el equipo |
| `pruebas/` | Sus pruebas: `uv run --project ../../agente pytest` |

```mermaid
flowchart TB
    subgraph conductores["Quién inicia (intercambiable)"]
        directo["Orden directa"]
        hermes["Hermes"]
        propio["LangGraph propio (futuro)"]
    end
    subgraph codigo["Código propio"]
        paquete["Paquete Finanzas"]
        categorizar["T4: categorizar y escribir la copia"]
        cancelados["T9: buscar el abono"]
        millas["T6: seguir los puntos"]
        informe["Informe escrito por código"]
    end
    daniel["Daniel: decide los pendientes"]
    directo --> paquete
    hermes --> paquete
    propio -.-> paquete
    paquete --> categorizar
    categorizar --> cancelados
    categorizar --> millas
    cancelados --> informe
    millas --> informe
    informe --> daniel
    daniel -->|"Anota su decisión"| paquete
```

**Un conductor solo pide pasos.** No recibe rutas, reglas, importes, autorizaciones ni decisiones. Por eso se puede cambiar Hermes por LangGraph sin tocar las reglas. LangGraph se justifica cuando un mismo flujo necesite varias aprobaciones o esperas.

## Instalado en el equipo, con las reglas de Inflight LLC

```bash
./instalar-local.sh              # crea ~/AgenteFinanzas, con un caso ficticio
~/AgenteFinanzas/finanzas ahora
```

Usa el formato supuesto de Chase, las pestañas CC y ChK y las reglas del modelo. [Guía completa](../../docs/archivo/05-prueba-de-concepto/5-instalar-y-usar.md).

Con Hermes, la demostración se corre desde `agente/`: `./procesos/demo/finanzas.sh demo hermes`.

## Quién hace qué

| Rol | Responsabilidad |
|---|---|
| Daniel | Valida las reglas y decide los pendientes |
| Miki | Autoriza datos, accesos, plazos y autonomía |
| Fabián | Equipo donde corre, ERP y tecnología |
| El código | Reglas, cálculos, Excel, registro e informe |
| El conductor | Iniciar, abrir enlaces y mostrar el informe |

## Resultados del 2026-12-16

- **285 pruebas pasan** con `uv run pytest`, contra resultados escritos a mano.
- **Hermes y la orden directa dejan el mismo libro y el mismo informe.** Hermes usó un modelo simulado.
- **Tiempo de la demostración completa, dos vueltas:** 1,5 segundos directa; 80 segundos con Hermes.
- Repetir no duplica. Un corte al escribir el libro se recupera.
- Un abono no cierra dos casos. Un importe distinto va a revisión. Solo una decisión anotada cierra un caso.

**Límites:**

- El aislamiento de Hermes usa una función de macOS que Apple marca como obsoleta. No sirve para operar.
- Una revisión independiente de este código está pendiente.

## Con un modelo real

La persona crea `~/hermes-ensayo-t4/proveedor.env`, fuera del repositorio, y corre `conductores/conductor-hermes.sh CARPETA real`.

- **Local:** `PROVEEDOR=custom`, `MODELO=` y `URL=http://127.0.0.1:11434/v1`. Con Ollama, la ventana se fija en un `Modelfile` (`PARAMETER num_ctx 65536`).
- **En la nube:** `PROVEEDOR`, `MODELO`, `VARIABLE`, `CLAVE` y `SITIO`, el único destino permitido. Con una clave exclusiva y un tope de gasto.
