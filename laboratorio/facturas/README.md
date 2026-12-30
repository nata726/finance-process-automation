---
tipo: laboratorio
estado: exploración con datos ficticios
vigencia: respaldo
---

# Piloto de facturas de Inflight con Playwright

> **Vigencia (2026-12-23).** Respaldo. Es una exploración técnica de T7 con datos ficticios, no el piloto en curso. El [orden de trabajo](../../docs/00-inicio.md) cambió el 2026-12-22: T7 entra en el proceso 1, recibos pendientes por titular ([investigación](../../investigacion/automatizacion-por-proceso/proceso-1.md)).

Playwright es el único ejecutor habilitado para este piloto, por decisión de la usuaria. El flujo utiliza n8n y LangGraph, conserva los resultados y trabaja exclusivamente con facturas y accesos ficticios.

Los ensayos anteriores de Skyvern se conservan como historial. Su ejecución está deshabilitada en la API, el conductor y los comandos del piloto. No se necesita Ollama ni un modelo local para ejecutar esta etapa.

## 1 Abrir el piloto

Abre [el panel del laboratorio](http://127.0.0.1:8766). Selecciona y ejecuta **T01 → T03 → T04 → T04 → T05**.

| Caso | Qué se comprueba | Resultado esperado |
| --- | --- | --- |
| T01 | Factura disponible con sesión válida | completed; PDF verificado y guardado |
| T03 | Solo hay comprobante de reserva | pending_document; no descargar el comprobante |
| T04 | Se vuelve a solicitar la factura de T01 | completed, deduplicated: true; una sola factura canónica |
| T05 | La sesión está vencida | needs_input; cero intentos de login y cero descargas |

El endpoint ficticio /fixtures/{caso} prepara una sesión válida para T01, T03 y T04, y una vencida para T05. Las pruebas todavía no validan el login de plataformas reales ni la renovación de sesiones con MFA.

Puedes explorar [el portal ficticio](http://127.0.0.1:8765) con **daniel@demo.invalid**, contraseña **solo-laboratorio-123**. Son valores públicos de prueba; no ingreses credenciales empresariales.

## 2 Recorrido y responsabilidades

**n8n → API de trabajos → LangGraph → tools de Playwright → verificación → registro persistente → informe**

- **n8n** inicia solicitudes, espera y consulta los informes.
- **LangGraph** conduce las etapas prepare, collect, verify, persist y report.
- **Playwright** abre un contexto de navegador aislado, observa la sesión y descarga la factura permitida.
- **Harness**: el conductor y las tools limitan las acciones; el portal registra lo observado; el verificador comprueba PDF, identidad, reserva, importe, moneda, periodo e integridad. El registro evita duplicados.
- **Memoria persistente**: trabajos, documentos y eventos se conservan en SQLite. Los checkpoints de LangGraph se almacenan por separado.

La navegación solo permite el portal local. Dentro de /documents/, únicamente admite /documents/invoice.pdf; bloquea comprobantes, otras rutas de documentos, orígenes externos y WebSockets. La identidad autorizada la fija el servidor y la solicitud no acepta URLs ni credenciales arbitrarias.

Esta etapa ejecuta acciones deterministas. El supervisor inteligente, el RAG semántico y la integración con el asistente de IA de la empresa se incorporarán después. Elegir Playwright define la herramienta del navegador; LangGraph sigue siendo el conductor de la arquitectura agéntica.

## 3 Ejecutar desde n8n

Abre [el flujo de Playwright](http://127.0.0.1:5678/workflow/InflightInvoiceLab01). El acceso ficticio local es **operador@demo.invalid**, contraseña **SoloLaboratorio2026!**. No corresponde a una cuenta externa ni conecta n8n Cloud.

El flujo permanece inactivo para ejecutarlo manualmente:

1. **Inicio manual**.
2. **Elegir caso**: case_id admite T01, T03, T04, T05 o ALL.
3. **Casos ficticios**: con ALL prepara los cinco intentos y fija executor: playwright.
4. **Uno por vez**.
5. **Crear ejecución**: POST /lab/runs devuelve el identificador del trabajo.
6. **Esperar 2 segundos**.
7. **Consultar ejecución**: GET /lab/runs/{run_id}.
8. **Sigue en proceso**: vuelve a esperar si el trabajo sigue en cola o ejecutándose.
9. **Leer informe** y volver al bucle.
10. **Resultados del piloto**: reúne los resultados y cuenta los casos aprobados.

Para importar o ejecutar el flujo desde esta carpeta:

    .venv/bin/python scripts/build_workflow.py
    .venv/bin/python scripts/labctl.py import-n8n
    .venv/bin/python scripts/labctl.py run-n8n

El archivo activo es n8n/invoice-pilot.json. Una ejecución verde de n8n significa que terminó el flujo; revisa case_verdict y el contador de **Resultados del piloto** para comprobar la aceptación funcional.

## 4 Verificar y leer resultados

    .venv/bin/python -m pytest -q
    .venv/bin/python scripts/check_guards.py
    .venv/bin/python scripts/smoke.py --executor playwright
    .venv/bin/python scripts/labctl.py status

check_guards.py prueba el mismo control utilizado por Playwright con un segundo servidor ficticio y un intento de descargar el comprobante. smoke.py prueba los cuatro casos, repite T04 y comprueba que reenviar la misma clave devuelva el mismo trabajo.

| Ubicación | Contenido |
| --- | --- |
| data/ledger.sqlite | Trabajos, eventos y documentos canónicos |
| data/checkpoints.sqlite | Estado de LangGraph por ejecución |
| data/portal-audit.sqlite | Observaciones independientes del portal |
| data/documents/playwright | Facturas verificadas, sin duplicados canónicos |
| data/runs/{run_id} | Capturas de las ejecuciones |
| knowledge/procedure.json | Procedimiento local versionado, todavía sin índice vectorial RAG |
| artifacts/playwright-results.json | Última serie de prueba por API |
| artifacts/n8n-results.json | Última serie ejecutada desde n8n |

T03 y T05 aprueban al dejar pendiente la factura o solicitar intervención; no requieren una descarga. La duración corresponde al conductor y excluye la cola y las esperas de n8n. La validación de estos PDF ficticios no sustituye un análisis de malware ni una validación de formatos externos.

## 5 Iniciar y detener

    .venv/bin/python scripts/labctl.py start --n8n
    .venv/bin/python scripts/labctl.py stop

restart-core reinicia portal y conductor. stop-experiments detiene exclusivamente los procesos de Skyvern y Ollama que pertenezcan a este laboratorio. No borra modelos, documentos ni resultados históricos.

Los trabajos interrumpidos pasan a needs_review al reiniciar; no se repiten automáticamente operaciones de efecto incierto. Los trabajos en cola se conservan, pero el conductor bloquea cualquier ejecutor distinto de Playwright. Solo se admite un trabajador local.

## 6 Reproducir la instalación

Requiere macOS con Chrome, Python 3.12, uv y Node 24 LTS. Las dependencias Python están fijadas en uv.lock.

    UV_CACHE_DIR=/private/tmp/inflight-uv uv sync --frozen --python python3.12
    npm install --prefix .cache/n8n --no-audit --no-fund n8n@2.50.9
    .venv/bin/python scripts/build_workflow.py
    .venv/bin/python scripts/labctl.py start --n8n
    .venv/bin/python scripts/labctl.py import-n8n

Si Node 24 no es el predeterminado, configura LAB_NODE_BIN y úsalo también al instalar n8n. .env.example ya no incluye claves de modelos.

La instalación local usa n8n 2.50.9 por npm. Antes del despliegue se debe revisar la distribución oficial vigente y la infraestructura de Fabián. [Instalación oficial de n8n](https://docs.n8n.io/deploy/host-n8n/install-options/install-using-docker-compose.md).

## 7 Siguientes etapas e historial

La elección de Playwright queda aplicada al piloto. La siguiente validación será robustez y recuperación con datos ficticios; después habrá que confirmar cuentas, permisos, almacenamiento de secretos, MFA, API oficial de cada plataforma e infraestructura disponible cuando Daniel no esté.

El RAG semántico y la memoria del agente necesitan un diseño adicional. La persistencia actual guarda el estado operativo y los resultados. [Persistencia en LangGraph](https://docs.langchain.com/oss/python/langgraph/persistence).

Los informes permanecen locales. La entrega de informes al asistente de IA de la empresa se implementará mediante una integración autorizada. El código, la instalación y las evidencias de Skyvern se conservan para consulta histórica; no forman parte del arranque ni de las dependencias necesarias del piloto activo.
