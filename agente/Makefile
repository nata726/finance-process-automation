# Órdenes del agente de Finanzas, para trabajar desde la terminal.
# Se corre desde esta carpeta:  make <orden>     ·     make  (sin nada) muestra la lista.
# Solo «make real» trabaja con cuentas reales, y entra a ellas cuando la persona lo pide en el chat. El ciclo del supervisor solo se corre en seco: mira y no actúa.
SHELL := /bin/bash
.DEFAULT_GOAL := ayuda

PUERTO_SERVICIO ?= 8781
PUERTO_AGENTE   ?= 2025
PUERTO_CHAT     ?= 3000
# Carpeta del chat, que vive en otro repositorio. Se busca en estos lugares; si está en otro:  make practica CHAT=/ruta/al/chat
CHAT            ?= $(patsubst %/package.json,%,$(firstword $(wildcard ../chat/package.json $(HOME)/Documents/GitHub/copilotkit-finanzas/package.json) ../chat/package.json))
# La terminal no convierte el «~» de CHAT=~/ruta: se convierte aquí.
override CHAT   := $(patsubst ~/%,$(HOME)/%,$(CHAT))
NAVEGADORES     ?= $(HOME)/hermes-ensayo-t4/navegadores
CORRIDA         := salidas/practica
# Variables que, exportadas en la terminal, pisan a las de práctica y hacen que algo actúe sobre servicios reales.
RIESGO          := N8N_ORDENES_URL GMAIL_ETIQUETA SUPERVISOR_TUNEL_URL FACTURAS_AGENDA REPORTES_AGENDA CATEGORIAS_LUNES_HORA AGENTE_MODELO

DE_REAL         := PUERTO_SERVICIO=8780 PUERTO_AGENTE=2024 CORRIDA=salidas/real
# «make conversar» va a lo real. Con PRACTICA=1, a los datos inventados.
PUERTO_CONVERSAR = $(if $(PRACTICA),$(PUERTO_AGENTE),2024)

.PHONY: ayuda preparar lint pruebas demo conversar habilidades configurar-practica datos-practica comparar practica real apagar-real salud salud-real informe ciclo apagar _terminal-limpia _servicio _agente _servicio-real _agente-real _chat _esperar _cerrar-ventana-practica

ayuda: ## Muestra esta lista
	@grep -E '^[a-z-]+:.*## ' $(MAKEFILE_LIST) | awk -F':.*## ' '{printf "  make %-20s %s\n", $$1, $$2}'

preparar: ## Instala las dependencias del servicio y del agente
	uv sync --frozen
	cd nucleo && uv sync

lint: ## Revisa el estilo y los errores comunes, como la integración continua
	uvx ruff check .
	cd nucleo && uvx ruff check .
	cd ../laboratorio/ciclo-anterior && uvx ruff check .

pruebas: _terminal-limpia ## Corre las pruebas automáticas: modelo falso, sin red y sin cuentas
	SIN_NAVEGADOR=1 uv run pytest -q
	cd nucleo && uv run pytest -q
	cd ../laboratorio/ciclo-anterior && SIN_NAVEGADOR=1 uv run --project ../../agente pytest -q --ignore=pruebas/test_hermes.py

demo: ## Demostración completa con un caso inventado; no usa modelo, red ni cuentas
	./procesos/demo/finanzas.sh demo directo

configurar-practica: ## Crea la configuración local de práctica, sin mostrar claves ni pisar la que haya: MODELO=proveedor:modelo
	@uv run python comun/practica.py configurar "$(MODELO)"

datos-practica: ## Deja una exportación de gastos inventada: CORTE=1, 2 (más nueva), 3 (casos raros) o danado (incompleta)
	@uv run python comun/practica.py datos "$(CORTE)"

comparar: ## Compara un corte con el reporte del Project Manager: EXPORTACION=… REPORTE=… SALIDA=…. Sin nada, usa los de práctica
	@if [ -z "$(EXPORTACION)$(REPORTE)" ]; then uv run python comun/practica.py datos 3 && uv run python procesos/comparar_reporte.py $(CORRIDA)/gastos/corte-3.csv $(CORRIDA)/reporte-inventado.csv || echo "En la práctica es a propósito: hay un cargo inventado sin explicación."; \
	else uv run python procesos/comparar_reporte.py "$(EXPORTACION)" "$(REPORTE)" $(if $(SALIDA),--salida "$(SALIDA)"); fi

practica: _terminal-limpia ## Solo para revisar el código: enciende todo con datos inventados
	@mkdir -p $(CORRIDA)
	@ls $(CORRIDA)/gastos/*.csv >/dev/null 2>&1 || $(MAKE) --no-print-directory datos-practica
	@$(MAKE) --no-print-directory _servicio _agente _chat _esperar
	@$(MAKE) --no-print-directory salud
	@[ ! -f "$(CHAT)/package.json" ] || echo "Chat: http://localhost:$(PUERTO_CHAT)  (con «localhost»: en 127.0.0.1 abre, pero no responde)"

real: _terminal-limpia ## Enciende el chat con las cuentas reales: sin horarios, sin correos y sin subir a Drive
	@if lsof -ti tcp:$(PUERTO_SERVICIO) -sTCP:LISTEN >/dev/null 2>&1 || lsof -ti tcp:$(PUERTO_AGENTE) -sTCP:LISTEN >/dev/null 2>&1; then \
	  echo "La práctica estaba encendida: se apaga primero."; $(MAKE) --no-print-directory apagar; fi
	@$(MAKE) --no-print-directory _cerrar-ventana-practica
	@mkdir -p salidas/real
	@uv run python comun/practica.py configurar-real
	@$(MAKE) --no-print-directory $(DE_REAL) _servicio-real _agente-real _chat _esperar
	@$(MAKE) --no-print-directory $(DE_REAL) salud
	@echo "Cuentas de Adobe que se actualizan: salidas/real/cuentas-adobe.txt"
	@[ ! -f "$(CHAT)/package.json" ] || echo "Chat: http://localhost:$(PUERTO_CHAT)  ·  pide «actualiza las cuentas»  ·  para apagar: make apagar-real"

conversar: ## Habla con el agente de las cuentas reales, desde la terminal. PEDIDO="…" es opcional
	@if ! curl -s -o /dev/null -m 3 "http://127.0.0.1:$(PUERTO_CONVERSAR)/ok"; then \
	  echo "El agente está apagado. Enciéndelo con: $(if $(PRACTICA),make practica,make real)"; exit 1; fi
	@echo "$(if $(PRACTICA),Agente de práctica: los datos son inventados.,Agente con las cuentas reales.)"
	@cd nucleo && AGENTE_SERVIDOR="http://127.0.0.1:$(PUERTO_CONVERSAR)" exec uv run python conversar.py $(if $(PEDIDO),"$(PEDIDO)")

habilidades: ## Muestra las habilidades que propuso el agente y las copia para revisarlas. No activa ninguna
	@cd nucleo && AGENTE_SERVIDOR="http://127.0.0.1:$(PUERTO_CONVERSAR)" uv run python habilidades.py

apagar-real: ## Apaga lo que encendió «make real»
	@$(MAKE) --no-print-directory $(DE_REAL) apagar

salud-real: ## Comprueba que respondan el servicio, el asistente y el chat de las cuentas reales
	@$(MAKE) --no-print-directory $(DE_REAL) salud

salud: ## En la práctica: comprueba que servicio, asistente y chat respondan, y que la terminal esté limpia
	@mal=""; \
	piezas="servicio:$(PUERTO_SERVICIO)/salud asistente:$(PUERTO_AGENTE)/ok"; \
	if [ -f "$(CHAT)/package.json" ]; then piezas="$$piezas chat:$(PUERTO_CHAT)/"; else echo "  (sin chat: no está en $(CHAT))"; fi; \
	for par in $$piezas; do \
	  nombre=$${par%%:*}; ruta=$${par#*:}; \
	  codigo=$$(curl -s -o /dev/null -m 5 -w '%{http_code}' "http://127.0.0.1:$$ruta"); \
	  if [ "$$codigo" = 200 ]; then echo "  bien    $$nombre"; else echo "  FALLA   $$nombre (respondió $$codigo)"; mal=1; fi; \
	done; \
	for v in $(RIESGO); do if [ -n "$${!v:-}" ]; then echo "  AVISO   $$v está exportada en esta terminal"; mal=1; fi; done; \
	[ -z "$$mal" ] && echo "Todo responde." || { echo "Hay algo por revisar."; exit 1; }

informe: _terminal-limpia ## Informe del supervisor: solo lee, no actúa
	@curl -s -o /dev/null -m 5 "http://127.0.0.1:$(PUERTO_SERVICIO)/salud" || { echo "El servicio de práctica no responde en $(PUERTO_SERVICIO). Corre primero: make practica"; exit 1; }
	cd nucleo && uv run python supervisor.py informe --env configuracion/practica/.env.prueba

ciclo: _terminal-limpia ## Un ciclo del supervisor en seco: dice lo que haría, sin hacerlo
	@curl -s -o /dev/null -m 5 "http://127.0.0.1:$(PUERTO_SERVICIO)/salud" || { echo "El servicio de práctica no responde en $(PUERTO_SERVICIO). Corre primero: make practica"; exit 1; }
	cd nucleo && uv run python supervisor.py ciclo --en-seco --env configuracion/practica/.env.prueba

apagar: ## Apaga servicio, asistente y chat, y comprueba que los puertos queden libres
	@$(MAKE) --no-print-directory _cerrar-ventana-practica
	@for nombre in chat agente servicio; do \
	  if [ -f $(CORRIDA)/$$nombre.pid ]; then p=$$(cat $(CORRIDA)/$$nombre.pid); pkill -P $$p 2>/dev/null; kill $$p 2>/dev/null; rm -f $(CORRIDA)/$$nombre.pid; fi; \
	done; sleep 1; \
	for puerto in $(PUERTO_CHAT) $(PUERTO_AGENTE) $(PUERTO_SERVICIO); do \
	  p=$$(lsof -ti tcp:$$puerto -sTCP:LISTEN 2>/dev/null); [ -z "$$p" ] || kill $$p 2>/dev/null; \
	done; sleep 1; \
	queda=""; for puerto in $(PUERTO_CHAT) $(PUERTO_AGENTE) $(PUERTO_SERVICIO); do \
	  if lsof -ti tcp:$$puerto -sTCP:LISTEN >/dev/null 2>&1; then echo "  sigue ocupado el puerto $$puerto"; queda=1; fi; \
	done; \
	[ -z "$$queda" ] && echo "Apagado: los tres puertos quedaron libres." || exit 1

# --- piezas internas ---

# La ventana de LifeMiles de la práctica sigue viva al apagar y ocupa la conexión de la real. Solo cierra la de esta carpeta.
_cerrar-ventana-practica:
	@pkill -f "$(CURDIR)/[s]alidas/practica/puntos/chrome-debug" || true
	@pkill -f "$(CURDIR)/[i]ntegraciones/puntos/agente_millas.py _portal" || true

_terminal-limpia:
	@malas=""; for v in $(RIESGO); do if [ -n "$${!v:-}" ]; then malas="$$malas $$v"; fi; done; \
	if [ -n "$$malas" ]; then echo "Esta terminal tiene variables que pisan a las de práctica:$$malas"; echo "Abre una terminal nueva o quítalas con: unset$$malas"; exit 1; fi

_servicio:
	@if lsof -ti tcp:$(PUERTO_SERVICIO) -sTCP:LISTEN >/dev/null 2>&1; then echo "  servicio: ya hay algo escuchando en $(PUERTO_SERVICIO)"; \
	elif [ ! -f servicio/.env ]; then echo "Falta servicio/.env. Créalo con: make configurar-practica MODELO=proveedor:modelo"; exit 1; \
	else \
	  ( set -a; . servicio/.env; set +a; \
	    export AGENTE_PUERTO=$(PUERTO_SERVICIO) AGENTE_DATOS="$$PWD/salidas/agente-prueba" AGENTE_PRACTICA=1 FACTURAS_PRACTICA=1 AGENTE_MILLAS_MODO=practica PLAYWRIGHT_BROWSERS_PATH="$(NAVEGADORES)"; \
	    export FACTURAS_BASE="$$PWD/$(CORRIDA)/facturas" GASTOS_CSV="$$PWD/$(CORRIDA)/gastos" PUNTOS_BASE="$$PWD/$(CORRIDA)/puntos"; \
	    export AGENTE_AVISOS= N8N_CODIGOS_URL= FACTURAS_SUBIR_URL= FACTURAS_CUENTAS= FACTURAS_PRACTICA_SUBIR_URL= FACTURAS_VISTA= AGENTE_CEREBRO_URL="http://127.0.0.1:$(PUERTO_AGENTE)"; \
	    nohup uv run python -m servicio > $(CORRIDA)/servicio.log 2>&1 < /dev/null & echo $$! > $(CORRIDA)/servicio.pid ); \
	  echo "  servicio: encendiendo en $(PUERTO_SERVICIO)"; fi

_servicio-real:
	@if lsof -ti tcp:$(PUERTO_SERVICIO) -sTCP:LISTEN >/dev/null 2>&1; then echo "  servicio: ya hay algo escuchando en $(PUERTO_SERVICIO)"; exit 1; \
	elif [ ! -f servicio/.env ]; then echo "Falta servicio/.env. Créalo con: make configurar-practica MODELO=proveedor:modelo"; exit 1; \
	else \
	  ( set -a; . servicio/.env; set +a; \
	    export AGENTE_PUERTO=$(PUERTO_SERVICIO) AGENTE_DATOS="$$PWD/salidas/agente-real" AGENTE_MILLAS_MODO=lifemiles FACTURAS_PERSONA=1 PLAYWRIGHT_BROWSERS_PATH="$(NAVEGADORES)"; \
	    export FACTURAS_CUENTAS="$$(uv run python comun/practica.py cuentas-adobe)" AGENTE_CEREBRO_URL="http://127.0.0.1:$(PUERTO_AGENTE)"; \
	    export AGENTE_PRACTICA= FACTURAS_PRACTICA= AGENTE_AVISOS= N8N_CODIGOS_URL= FACTURAS_SUBIR_URL= FACTURAS_VISTA= ; \
	    unset FACTURAS_BASE PUNTOS_BASE; \
	    nohup uv run python -m servicio > $(CORRIDA)/servicio.log 2>&1 < /dev/null & echo $$! > $(CORRIDA)/servicio.pid ); \
	  echo "  servicio: encendiendo en $(PUERTO_SERVICIO)"; fi

_agente-real:
	@if ! grep -qE '^AGENTE_MODELO=.+:.+' nucleo/configuracion/real/.env.real; then echo "Falta el modelo en nucleo/configuracion/real/.env.real"; exit 1; fi
	@registro="$$PWD/$(CORRIDA)"; \
	( cd nucleo/configuracion/real || exit 1; export SESIONES_AGENTE="$(HOME)/Documents/Finanzas/Agente/sesiones"; \
	  nohup uv run langgraph dev --no-browser --port $(PUERTO_AGENTE) > "$$registro/agente.log" 2>&1 < /dev/null & echo $$! > "$$registro/agente.pid" ); \
	echo "  asistente: encendiendo en $(PUERTO_AGENTE)"

_agente:
	@if lsof -ti tcp:$(PUERTO_AGENTE) -sTCP:LISTEN >/dev/null 2>&1; then echo "  asistente: ya hay algo escuchando en $(PUERTO_AGENTE)"; \
	elif [ ! -f nucleo/configuracion/practica/.env.prueba ]; then echo "Falta nucleo/configuracion/practica/.env.prueba. Créalo con: make configurar-practica MODELO=proveedor:modelo"; exit 1; \
	elif ! grep -qE '^AGENTE_MODELO=.+:.+' nucleo/configuracion/practica/.env.prueba; then echo "Falta el modelo: escribe AGENTE_MODELO=proveedor:modelo en nucleo/configuracion/practica/.env.prueba"; exit 1; \
	else \
	  registro="$$PWD/$(CORRIDA)"; \
	  ( cd nucleo/configuracion/practica || exit 1; export SESIONES_AGENTE="$$registro/sesiones"; \
	    nohup uv run langgraph dev --no-browser --port $(PUERTO_AGENTE) > "$$registro/agente.log" 2>&1 < /dev/null & echo $$! > "$$registro/agente.pid" ); \
	  echo "  asistente: encendiendo en $(PUERTO_AGENTE)"; fi

_chat:
	@if lsof -ti tcp:$(PUERTO_CHAT) -sTCP:LISTEN >/dev/null 2>&1; then echo "  chat: ya hay algo escuchando en $(PUERTO_CHAT)"; \
	elif [ ! -f "$(CHAT)/package.json" ]; then echo "  chat: no está en $(CHAT). Indica su carpeta con: make practica CHAT=/ruta/al/chat"; exit 1; \
	else \
	  registro="$$PWD/$(CORRIDA)"; \
	  ( cd "$(CHAT)" || exit 1; \
	    export CPK_INTELLIGENCE_API_KEY= COPILOTKIT_TELEMETRY_DISABLED=true FINANZAS_AGENT_URL="http://127.0.0.1:$(PUERTO_AGENTE)"; \
	    nohup npm run dev:ui -- --port $(PUERTO_CHAT) > "$$registro/chat.log" 2>&1 < /dev/null & echo $$! > "$$registro/chat.pid" ); \
	  echo "  chat: encendiendo en $(PUERTO_CHAT)"; fi

_esperar:
	@for intento in $$(seq 1 60); do \
	  listo=1; \
	  curl -s -o /dev/null -m 2 "http://127.0.0.1:$(PUERTO_SERVICIO)/salud" || listo=""; \
	  curl -s -o /dev/null -m 2 "http://127.0.0.1:$(PUERTO_AGENTE)/ok" || listo=""; \
	  if [ -f "$(CHAT)/package.json" ]; then curl -s -o /dev/null -m 2 "http://127.0.0.1:$(PUERTO_CHAT)/" || listo=""; fi; \
	  [ -n "$$listo" ] && break; sleep 2; \
	done
