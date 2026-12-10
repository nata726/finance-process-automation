# Cómo contribuir

**Estado:** borrador · **Fecha:** 2026-12-10

Este repositorio documenta la automatización del trabajo manual de Finanzas. Sigue el flujo de git del equipo técnico, descrito en la guía [Development workflow](https://inflightllc-team.atlassian.net/wiki/x/AQCH) de Confluence, con las adaptaciones de abajo para un repositorio de documentación.

## Reglas del flujo

1. **Dos ramas largas:**
   - **`dev`** es la rama de integración. Todo el trabajo entra aquí por PR.
   - **`main`** es la versión estable. Recibe un PR de `dev` al cerrar un hito, por ejemplo la validación de una fase.
2. **Nunca se hace commit directamente en `dev` ni en `main`.** Las ramas no están protegidas en GitHub, así que es un código de honor.
3. **Una rama por cambio** o por conjunto de cambios relacionados, creada desde `dev` actualizada. Su PR va a `dev`.
4. **PR pequeños.**
   - Un mismo trabajo puede tener varios PR.
   - Si un PR mezcla temas independientes (por ejemplo, dos procesos distintos, o contenido y formato), se divide.
5. **Revisión de dos personas**, de las que al menos una aprueba formalmente.
   - La aprobación es «Approve» en GitHub; un comentario «LGTM» no cuenta como aprobación.
   - Hay que tener en cuenta la disponibilidad de quien revisa.
6. **Un cambio está terminado solo cuando su PR está aprobado e integrado.** Antes de eso sigue en curso.

## Ramas

**Formato:** `<tipo>/<CLAVE>-<descripcion>`, donde `<CLAVE>` es la del ticket de Jira. Sin ticket: `<tipo>/<descripcion>`.

- **Tipos:** `feat`, `fix`, `hotfix`, `refactor`, `perf`, `test`, `docs`, `ci`, `build`, `chore` y `revert`. Aquí casi siempre `docs/`, y `chore/` para mantenimiento.
- **Descripción:**
  - en minúsculas, en kebab-case y sin tildes ni ñ;
  - concreta;
  - sin nombres de personas.
- **Ejemplos:** `docs/IFCORE-619-levantamiento-gastos`, `docs/IFCORE-619-reglas-de-negocio`, `chore/plantilla-pr`.
- **Ticket de este trabajo:** [IFCORE-619](https://inflightllc-team.atlassian.net/browse/IFCORE-619), dentro de la épica [IFCORE-618](https://inflightllc-team.atlassian.net/browse/IFCORE-618) (ver [P-22](docs/01-contexto/preguntas-abiertas.md)).
  - Si una tarea tiene su propio ticket, se usa el de esa tarea.
  - Los cambios de mantenimiento que no son de ningún ticket van sin clave.
- **Nunca se usan claves inventadas ni de ejemplo.**

## Commits

**Formato:** Conventional Commits, `<tipo>(<alcance>): <descripción>`.

- **Tipo:** en inglés.
- **Alcance y descripción:** en español.
- **Descripción:**
  - en infinitivo y en minúscula;
  - sin punto final;
  - de 72 caracteres como máximo.
- **Clave de Jira:** opcional, al final, como `[IFCORE-619]`. Nunca sustituye a la descripción.
- **Ejemplos:**
  - `docs(metodologia): añadir la auditoría de la skill`
  - `docs(t1-inventario): registrar la validación del modelo`
  - `chore(repositorio): añadir la plantilla de pull request`
- **Alcances habituales:** `metodologia`, `bitacora`, `contexto`, `entendimiento`, `restricciones`, `tareas`, `repositorio`, y el código de cada tarea (`t1-inventario`).
- **Cada commit es un cambio lógico.**
- **Nunca llevan:**
  - cifras financieras;
  - líneas de coautoría;
  - líneas de generación automática.

## Pull requests

- **Título:** con el mismo formato que un commit. Con squash and merge, el título se convierte en el commit que queda en `dev`.
- **Cuerpo:**
  - sigue la plantilla del repositorio, [.github/pull_request_template.md](.github/pull_request_template.md);
  - se rellena en la descripción del PR;
  - **el archivo de la plantilla no se modifica**.
- **Jira:** la URL completa del ticket, por ejemplo `[IFCORE-619](https://inflightllc-team.atlassian.net/browse/IFCORE-619)`. Si el PR no corresponde a ningún ticket: `N/A: sin ticket de Jira`.
- **Casillas:** solo se marcan si se hizo lo que dicen.
- **Evidencia:**
  - el resultado de la verificación de documentos (solo ubicaciones, nunca el texto encontrado);
  - quién validó el contenido y cuándo;
  - **nunca** capturas con datos de la empresa.
- **Integración:** squash and merge hacia `dev`, y después se borra la rama.
- **PR que dependen de otro:** van contra la rama del PR anterior y lo dicen en «Notas». Cuando el anterior se integra, se actualizan con `dev` y su base pasa a `dev`.

## Revisores

| Papel | Persona | Qué revisa |
|---|---|---|
| Líder técnico | Fabián | Convenciones del repositorio y, más adelante, el código |
| Dueño del proceso | Daniel | Que el contenido refleje el trabajo real |

Cuando un PR cierra la validación de un modelo (fase 2 de la [metodología](docs/00-metodologia.md)):

- la aprobación de Daniel es obligatoria;
- su validación se registra también en la [bitácora](docs/00-bitacora.md).

Los usuarios de GitHub de los revisores están pendientes ([P-23](docs/01-contexto/preguntas-abiertas.md)).

## Confidencialidad

- **Ninguna cifra financiera** en documentos, commits, PR ni comentarios.
- **Los ejemplos usan datos sintéticos.**
- **`fuentes/` nunca se versiona.** Contiene las transcripciones y grabaciones originales.
- **La configuración local de herramientas no se versiona.**

## Verificación

Antes de abrir un PR se ejecuta la verificación de documentos. Revisa:

- que no haya cifras financieras;
- que no haya menciones no permitidas;
- que los enlaces relativos entre documentos funcionen.

Si el PR lo abre otra persona, Natalia ejecuta la verificación durante la revisión.

## Dudas pendientes del flujo

Algunas reglas del equipo técnico todavía no están definidas, por ejemplo:

- el método de merge oficial;
- qué hacer con las casillas de pruebas que no aplican;
- el plazo de respuesta de una revisión.

Están recogidas en [P-21](docs/01-contexto/preguntas-abiertas.md). Mientras tanto se aplica lo descrito en este documento.
