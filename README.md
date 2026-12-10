# Finance process automation

Proyecto de ingeniería de Inflight Solutions para automatizar tareas operativas de Daniel con n8n, LangGraph, harness y tools de Playwright.

## Estado

Laboratorio local con datos ficticios. El piloto real, los administradores de cuentas, el login/MFA, el RAG semántico y la entrega final a Claude siguen en levantamiento o implementación. Expedia es una candidata condicionada.

## Documentación y contexto

- [Inicio de Obsidian](docs/00%20Inicio.md)
- [Contexto compartido de Codex y Claude Code](CONTEXTO_COMPARTIDO.md)
- [Arquitectura y diagrama](docs/02%20Arquitectura/Arquitectura%20propuesta.md)
- [Mapa editable de Canvas](docs/02%20Arquitectura/Mapa%20del%20proyecto.canvas)
- [Plataformas por categoría](docs/04%20Plataformas/Inventario%20de%20plataformas.md)
- [Ficha del piloto](docs/03%20Piloto/Ficha%20del%20primer%20piloto.md)
- [Próximas acciones](docs/06%20Seguimiento/Proximas%20acciones.md)
- [Guía del laboratorio](invoice-lab/README.md)
- [Ficha PDF](output/pdf/mapa_plataformas_y_accesos_inflight.pdf)

## Usar con Obsidian

Abrir la carpeta raíz de este repositorio con «Abrir una carpeta como bóveda». Entrar en docs/00 Inicio.md y abrir el mapa de Canvas. No se requieren plugins comunitarios ni Obsidian Sync para leer y editar estas notas. Las plantillas se pueden copiar desde docs/99 Plantillas.

Git versiona los archivos; no sincroniza chats privados ni crea memoria automática para el agente. Antes de trabajar desde otra copia, conciliar los cambios del repositorio.

## Usar con los asistentes

Codex dispone de AGENTS.md. Claude Code dispone de CLAUDE.md, que importa las instrucciones y el contexto compartido. Las decisiones, fuentes y bitácora mantienen la continuidad entre ambos.

## Datos y acceso

El repositorio excluye credenciales, sesiones de navegador, perfiles autenticados, bases de datos, registros y artefactos de ejecución. Los originales empresariales permanecen fuera del repositorio salvo una decisión explícita sobre su destino y alcance.

No activar cuentas reales, lectura de correo o escritura en ERP como consecuencia de abrir este proyecto.
