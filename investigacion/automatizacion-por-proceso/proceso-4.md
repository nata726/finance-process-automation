---
tipo: investigacion
estado: borrador — insumo, no decisión
fecha: 2026-12-23
proceso: 4
vigencia: vigente
---
# Cómo se podría automatizar el proceso 4: puntos de fidelidad

Verificado el 2026-12-23 por una segunda revisión independiente: 55 afirmaciones revisadas, 40 confirmadas, 7 corregidas y 8 sin respaldo; el detalle está en verificacion.md.

Convenciones de este documento:

- Las referencias entre corchetes, por ejemplo [7], remiten a la lista de fuentes del final. Todas se consultaron el 2026-12-23.
- **Explícito**: lo dice el texto oficial, leído directamente en la página.
- **Explícito (copia archivada del AAAA-MM-DD)**: lo dice el texto oficial, leído en una copia de Wayback Machine (archivo de Internet) porque el sitio negó el acceso directo o no respondió. La versión vigente puede diferir: hay que comprobarla en un navegador antes de llevarla a `docs/`. Cuando la verificación no registró la fecha de la copia, se indica solo «copia archivada».
- **Por confirmar†**: el sitio negó el acceso directo, el texto solo se vio en el extracto del buscador y la segunda revisión no encontró texto primario legible ni copia archivada utilizable.
- **Inferido**: conclusión propia a partir de las fuentes citadas.
- **Por confirmar**: sin fuente oficial suficiente, o con solo una fuente secundaria.
- Los programas que se citan (de aerolíneas de EE. UU. y de Latinoamérica) son **ejemplos del mercado**. Este documento no identifica la aerolínea ni el programa que usa la empresa: se habla de «la aerolínea» y de «la cuenta de empresa».
- **Numeración única.** Cada ejemplo conserva su número en todas las secciones: el «ejemplo (1) de EE. UU.» es la misma aerolínea, con su programa para empresas, en las secciones (a), (b), (c) y (e); lo mismo vale para los ejemplos (2), (3) y (4) de EE. UU. y para los ejemplos (1), (2) y (3) de Latinoamérica.

## En cinco líneas

1. En los programas para empresas revisados, el viaje se acredita a la cuenta de empresa solo si el número de empresa (o el código de la empresa) va en la reserva, casi siempre **antes del vuelo**. En varios programas no hay reclamo retroactivo o el plazo es corto, así que un control posterior llega tarde (Explícito; [21] y [25] leídas directamente; [4], [8] y [15] en copias archivadas).
2. Los términos de uso de varias aerolíneas prohíben robots, extracción automatizada y agentes de IA sin permiso escrito, y algunos lo extienden a los asistentes del navegador aunque una persona supervise. Leer el segundo factor con un asistente choca con esas cláusulas y con las buenas prácticas de autenticación (Explícito; [10], [22] y [47] leídas directamente; [5], [17] y [18] en copias archivadas). Resolver el captcha también choca con ellas si se lo cuenta entre las medidas de seguridad que prohíben eludir; ninguna fuente lo nombra (Inferido).
3. No se encontró una API pública para leer la actividad de una cuenta de empresa. Los programas sí ofrecen un portal con reportes (algunos exportables) y extractos periódicos, y las agencias y herramientas de reserva pueden añadir el número de empresa en cada reserva (Inferido; [3] y [15] en copias archivadas, [7], [30]).
4. La vía con más futuro combina **prevención** (perfil del viajero, política de viajes, agencia o herramienta que añade el número) con una **revisión de excepciones**: una persona descarga una vez por periodo el reporte del portal, y un programa lo compara con la lista de tiquetes (Inferido).
5. Recomendación preliminar: automatizar los pasos 1, 6 y 7; automatizar una parte de los pasos 2 y 3; no automatizar los pasos 4 y 5, sino reemplazarlos por la descarga del reporte que hace una persona y por la comparación automática.

## Paso por paso

| Paso | Hoy | Opciones técnicas | Límites | Qué pide y a quién | Recomendación preliminar | Fuente |
|---|---|---|---|---|---|---|
| 1. Armar la lista de viajes del periodo | El asistente de IA arma la pestaña «Loyalty Programs» con vuelos, hoteles y autos, a partir de los cargos de tarjeta ya categorizados. | (a) Una regla fija sobre la categoría y el comercio, que ya existe en parte. (b) Completar con el número de tiquete y el nombre del pasajero, si el emisor de la tarjeta entrega datos de aerolínea. Algunos emisores corporativos los incluyen en sus archivos de datos. (c) Completar con la confirmación del correo (ver paso 3). | El descriptor del cargo no siempre trae el número de tiquete. Los datos de aerolínea dependen del emisor y del producto de tarjeta. No se deben llevar cifras al repositorio. | **Project Manager**: validar las categorías de viaje. **TI**: confirmar si el emisor entrega un archivo con datos de aerolínea, y por qué canal. | **Automatizar** con una regla fija y revisión humana de la lista. | [44], [45] |
| 2. Descartar lo que no aplica | El Project Manager descarta lo personal, otras aerolíneas y los hoteles. | (a) Una regla por aerolínea: los tres primeros dígitos del número de tiquete identifican a la aerolínea emisora (código contable IATA). (b) Una regla por tipo: dejar fuera hoteles y autos si el alcance es solo la aerolínea. (c) Marcar «personal» solo como sugerencia. | Separar lo personal de lo de empresa es una decisión de política, no técnica. Un tiquete puede ser emitido por una aerolínea y operado por otra. | **Project Manager**: confirmar las excepciones. **Gerente**: definir si hoteles y autos entran en el reporte. | **Automatizar una parte**: preclasificación automática; la persona confirma solo los casos dudosos. | [46], [25] |
| 3. Buscar el tiquete en el correo y abrir el sitio | Un asistente del navegador busca cada tiquete en el correo y abre el sitio de la aerolínea. | (a) API de Gmail con permiso de solo lectura y un filtro (remitente de la aerolínea, asunto, fechas) para extraer el número de tiquete, el pasajero, la fecha y, si aparece, el número de programa. (b) Leer los datos estructurados de la confirmación, si la aerolínea los incluye: el esquema de reserva de vuelo admite el número de tiquete y el programa de fidelidad. (c) Tomar el número de tiquete del archivo de la tarjeta (paso 1) y no tocar el correo. (d) Abrir el sitio: no automatizar. | El permiso de lectura de Gmail es «restringido». Una aplicación interna de la organización queda exenta de la revisión de Google, pero el administrador de Workspace puede bloquearla o limitarla. El filtro de búsqueda no funciona con el permiso que solo lee encabezados. No todas las confirmaciones traen datos estructurados ni muestran el número de empresa. Según las reglas del proyecto, la lectura de buzones es un frente posterior. | **TI**: decidir si se permite una aplicación interna de solo lectura, sobre qué buzón y con qué filtro. **Gerente**: autorizar el alcance, porque el buzón mezcla correo personal. **Project Manager**: indicar qué remitentes y asuntos usa la aerolínea. | **Automatizar una parte**: extraer datos del correo o de la tarjeta, sin navegar el sitio de la aerolínea. | [35], [36], [37], [39], [40], [41], [42], [43] |
| 4. Clave y captcha | El Project Manager escribe la clave y resuelve el captcha. | (a) No automatizar. (b) Reducir la frecuencia: una sola sesión por periodo para descargar el reporte del portal, en vez de una sesión por tiquete. (c) Pedir permiso escrito a la aerolínea, si se quiere algún acceso automatizado. | Los términos revisados prohíben eludir medidas técnicas y de seguridad [5][10][11][22] (Explícito). Que el captcha sea una de esas medidas es Inferido. Las solicitudes desde servidores reciben acceso denegado. | **Project Manager**: una sesión por periodo. **TI**: definir quién guarda la clave de la cuenta de empresa (gestor de contraseñas, sin compartirla con asistentes). | **No automatizar**; rediseñar para que ocurra una vez por periodo. | [10], [11], [22], [5] |
| 5. Segundo factor y búsqueda en la cuenta de empresa | El asistente del navegador lee el código del correo, entra y busca el tiquete en la cuenta de empresa. | (a) Una persona entra y descarga el reporte o extracto del portal: un programa ofrece reportes exportables y otro publica extractos mensuales; los reportes en CSV con filtros por fecha de un tercer programa están por confirmar. (b) El comprobador del laboratorio compara localmente ese archivo con la lista de tiquetes. (c) Pedir permiso escrito a la aerolínea para un asistente; uno de los programas publica un canal para solicitarlo. | Varias aerolíneas exigen permiso escrito para herramientas de IA de terceros, o prohíben agentes automatizados aunque una persona supervise, incluidas las funciones de agente del navegador. NIST SP 800-63B-4 establece que «Email SHALL NOT be used for out-of-band authentication», porque el correo puede abrirse solo con contraseña y puede interceptarse o desviarse; su FAQ dice que la guía no permite el correo como canal de autenticación de uno o varios factores, y los códigos de recuperación y los de verificación del correo no cuentan como autenticación (Explícito; [47], lectura directa). La guía obliga a las agencias federales de EE. UU.; aquí se usa como referencia de buena práctica (Inferido). Un asistente que lee el código anula el propósito del segundo factor (Inferido). | **TI**: revisar ya el uso actual del segundo factor y de la cuenta de empresa por un asistente. **Project Manager**: descargar el reporte. **Gerente**: decidir si se pide permiso a la aerolínea. | **No automatizar la entrada.** Automatizar la comparación con el archivo que descarga la persona. | [3], [5], [6], [7], [15], [17], [18], [19], [47] |
| 6. Anotar el resultado | Se anota en el libro; hoy solo dice «No». | Resultado estructurado por tiquete: programa, cuenta de empresa (enmascarada), fecha de consulta, estado (acreditado, no acreditado, no elegible, pendiente de publicar), motivo probable (sin número en la reserva, tarifa no elegible, otra aerolínea, viaje personal), plazo de reclamo y acción. | El estado «pendiente de publicar» depende del tiempo de publicación de cada programa. El plazo de reclamo cambia según el programa (ver pregunta a). | **Project Manager**: validar las categorías de estado y motivo. **Gerente**: validar qué columnas quiere ver. | **Automatizar** (salida del comparador). | [3], [8], [25] |
| 7. Entregar al Gerente | El Project Manager imprime la pestaña. El reporte todavía no se ha enviado. | Generar el resumen del periodo: tiquetes revisados, acreditados, no acreditados reclamables con su fecha límite, no reclamables y causa principal. Añadir una sección de prevención (reservas sin número detectadas antes del vuelo). | Sin cifras en el repositorio. El envío sigue siendo una decisión humana. | **Gerente**: aprobar el formato y la frecuencia. **Project Manager**: revisar antes del envío. | **Automatizar la generación**; el envío lo decide una persona. | Inferido |

Paso nuevo que se sugiere evaluar, **antes del vuelo**: al llegar la confirmación de una reserva, comprobar si lleva el número de empresa y, si falta, avisar para añadirlo antes de la salida. En al menos un programa, en reservas por agencia, el número puede añadirse hasta antes de la salida, y en otro no existe acreditación retroactiva, así que este es el momento en que el control todavía sirve (Inferido a partir de [4], copia archivada de 2026, y de [25]).

## Respuestas a las preguntas (a) a (e)

### (a) Programas para empresas: acreditación, plazos, reportes y acceso

**Cómo se acredita el viaje a la cuenta de empresa**

- **Ejemplo de EE. UU. (1).** Al reservar con la sesión iniciada y elegir el tipo de viaje «Business», el número de la cuenta de empresa se añadiría solo a la reserva (Por confirmar†: no se pudo leer la fuente; [1]; la copia archivada de [3] no lo menciona).
  - Las agencias deben poner el número de empresa en el campo SSR CLID, con las observaciones del programa en SSR OTHS, antes de la salida (Explícito; copia archivada de 2026 de [4]).
  - La empresa acumula aunque el viajero no esté registrado; el viajero solo obtiene beneficios propios si se registra en la cuenta de empresa (Explícito; copias archivadas de [3] y [4]).
  - En reservas por agencia, los datos del viajero deben estar en la reserva antes de la salida para ganar beneficios propios (Explícito; copia archivada de 2026 de [4]).
- **Ejemplo de EE. UU. (2).** El número de empresa puede guardarse en el perfil del viajero en el sitio de la aerolínea, y se añade solo a los tiquetes cuando se elige la pestaña de viaje de negocios (Explícito; copia archivada del 2023-09-28 de [8]; la página vigente [7] menciona ese campo del perfil).
  - También puede escribirse al pagar (Explícito; [7]).
  - El número personal del viajero va en la reserva, en el formato SSR o OSI que pida cada sistema de reservas (Explícito; [13]).
- **Ejemplo de EE. UU. (3).** El programa sigue los viajes por los números personales de los viajeros registrados en la cuenta de empresa o por un código único asignado a la empresa (tour code) (Explícito; copia archivada del 2026-08-12 de [15]).
  - Desde el 1 de febrero de 2024, los clientes del programa con sede en EE. UU. solo pueden emitir a través de una agencia de viajes (Explícito; copia archivada del 2026-08-12 de [15]).
- **Ejemplo de EE. UU. (4).** Solo acumulan las reservas hechas por los canales de la aerolínea para empresas: su portal, la conexión directa o los sistemas de reservas de las agencias (Explícito; [21]).
  - El viajero debe dar su número personal y el código de la empresa al reservar o antes del viaje (Explícito; [21]).
  - Las tarifas básicas, los premios y los vuelos chárter no acumulan (Explícito; [21]).
- **Ejemplo de Latinoamérica (1).** Para acumular hay que usar la cuenta de la empresa registrada en el portal corporativo o, si se compra por agencia, compartir el «Tour Code» de acumulación (Explícito; copia archivada de [24]).
  - La aerolínea no se haría responsable de los errores de las agencias o de los administradores internos al gestionar los beneficios (Por confirmar†: no se pudo leer la fuente; [23]).
- **Ejemplo de Latinoamérica (2).** El colaborador debe dar su cuenta individual y el número de la cuenta de empresa al reservar, por cualquier canal, agencias incluidas (Explícito; [25]).
- **Ejemplo de Latinoamérica (3).** Las millas del negocio se concentrarían en un solo número de empresa, con un portal que tiene roles (Por confirmar†: no se pudo leer la fuente; [26]).
  - No se encontraron las reglas de acreditación por reserva (Por confirmar).

**Plazos para reclamar créditos retroactivos**

- **Ejemplo de EE. UU. (1).** En reservas por agencia, el número de empresa puede añadirse en cualquier momento antes de la salida (Explícito; copia archivada de 2026 de [4]). Para reservas directas no se verificó (Por confirmar). No se encontró un procedimiento para viajes ya volados (Por confirmar).
- **Ejemplo de EE. UU. (2).** Los términos oficiales del programa (copia archivada en Wayback Machine del 2023-09-28 de [8]) dicen: «If the [número de empresa] isn’t included at the time of booking or ticketing, retroactive credit is allowed for a nine (9) month period for qualifying flights purchased and flown after enrollment date». Los administradores principales y secundarios y las agencias designadas pueden enviar hasta veinte tiquetes elegibles al mes (Explícito, versión archivada; falta confirmar la vigente). La fuente secundaria [14] coincide. El mismo texto dice que no da crédito retroactivo para corregir errores de emisión de la agencia designada (Explícito, versión archivada). Las reglas del programa individual piden reportar las discrepancias por escrito dentro de nueve meses desde la actividad (Explícito; [12]).
- **Ejemplo de EE. UU. (3).** Desde el 31 de marzo de 2024 no se concede crédito retroactivo si el código de la empresa (tour code) no estaba en la reserva original. Las disputas sobre el gasto se presentan por escrito dentro de seis meses desde el viaje (Explícito; copia archivada del 2026-08-12 de [15]).
- **Ejemplo de EE. UU. (4).** Sus términos no describen un reclamo retroactivo. Los puntos se calculan cuando el tiquete se completa (Explícito; [21]).
- **Ejemplo de Latinoamérica (2).** Indica que la acumulación retroactiva **no aplica**, que los vuelos anteriores a la inscripción no acumulan y que la acumulación aparece hasta diez días después del vuelo (Explícito; [25]).
- **Inferido.** En la mayoría de los ejemplos, el número que falta en la reserva no se recupera después, o se recupera con límites. Esto refuerza la prevención frente al control posterior.

**Reportes o extractos**

- **Ejemplo de EE. UU. (1).** La copia archivada de [3] solo dice que el portal permite revisar la actividad de la cuenta, la lista de viajeros y las millas ganadas (Explícito; copia archivada de [3]). Los reportes exportables en CSV, los filtros por fecha y los extractos mensuales no se pudieron leer en una fuente directa (Por confirmar†). Que las millas de la empresa vayan separadas de las personales tampoco se pudo leer ([2], Por confirmar†).
- **Ejemplo de EE. UU. (2).** Ofrece reportes de extracto de viajes, de tarjeta y de usuarios, con datos «detallados y exportables» (Explícito; [7]).
- **Ejemplo de EE. UU. (3).** Acredita los puntos cada mes y avisa por correo a la empresa cuando el extracto del mes anterior está publicado en su sitio (Explícito; copia archivada del 2026-08-12 de [15]).
- **Ejemplos (4) de EE. UU. y (2) de Latinoamérica.** Sus términos no mencionan reportes (Explícito; [21], [25]).

**API oficial o acceso para socios y agencias**

- No se encontró una API pública para leer la actividad de una cuenta de empresa (Inferido, tras búsqueda; Por confirmar con cada aerolínea).
- **Lo que sí existe es acceso en el momento de reservar.**
  - Las agencias añaden el número o el código de la empresa en la reserva (Explícito; copia archivada de 2026 de [4] y copia archivada de [24]).
  - Las API de reserva permiten enviar el identificador del programa para empresas en la búsqueda. Una de ellas advierte que los proveedores «a menudo no validan» el programa ingresado y que un dato inválido puede dejar el viaje sin acumular (Explícito; [30]).
  - Los proveedores de tecnología para aerolíneas ofrecen productos de reconocimiento corporativo del lado de la aerolínea, no de la empresa cliente (Explícito; [48]).

### (b) Términos de uso sobre acceso automatizado, scraping y bots

- **Ejemplo de EE. UU. (1), términos de plataforma de la aerolínea.** Exige verificar que el proveedor de una herramienta de IA de terceros tenga consentimiento escrito de la aerolínea. Prohíbe usar herramientas no autorizadas para gestionar reservas o cuentas del programa, y publica un correo para solicitar la aprobación (Explícito; copia archivada del 2026-11-17 de [5]).
  - Los términos de su programa de fidelidad prohíben dar acceso a la cuenta a servicios en línea de terceros. Admiten que una persona del hogar o supervisada directamente use el número y la clave, con aprobación, solo para apoyo administrativo (Explícito; copia archivada del 2026-12-07 de [6]).
- **Ejemplo de EE. UU. (2), términos de uso del sitio de la aerolínea.** Prohíbe usar «crawler, indexer, robot, spider, scraper» u otro dispositivo automatizado sin permiso escrito, y prohíbe eludir medidas técnicas o las directivas de `robots.txt`. Esas conductas son «uso no autorizado» (Explícito; [10]).
  - Sobre agentes de terceros: quien usa un asistente de IA lo hace «a su propio riesgo», y la aerolínea puede negarse a reconocerlo o atenderlo (Explícito; [10]).
  - Sus términos de IA, que rigen las herramientas de IA de la propia aerolínea (chatbots, búsqueda con IA, atención por voz), prohíben acceder al servicio «through unauthorized means» y eludir sus medidas de seguridad (Explícito; [11]).
- **Ejemplo de EE. UU. (3), términos del sitio de la aerolínea actualizados en noviembre de 2026.** Ningún «Automated Agent» puede usar el sitio o la aplicación sin permiso escrito previo (Explícito; copia archivada del 2026-12-01 de [17]).
  - La definición de «Automated Agent» cubre asistentes o agentes de IA, bots, extractores, extensiones y funciones del navegador o de apps que actúan de forma autónoma o semiautónoma, «whether or not a person supervises or approves its actions». No restringe la tecnología de asistencia, los navegadores comunes operados por una persona (pero no las funciones de agente del navegador), los buscadores que indexan páginas públicas ni las herramientas de la aerolínea (Explícito; copia archivada del 2026-12-01 de [17], «Last updated: 11/11/2026»; [20] coincide).
  - Su página de ayuda indica que hoy no permite que agentes personales de IA de terceros entren a la cuenta o actúen en nombre del cliente, aunque este les dé su clave o su permiso (Explícito; copia archivada de [18]).
  - Su contrato de transporte define «AI Agent» y cuenta el uso de agentes de IA para hacer, modificar o gestionar un tiquete entre las prácticas prohibidas; esas reservas pueden cancelarse (Explícito; copia archivada de [19]).
- **Ejemplo de EE. UU. (4), términos y condiciones del sitio de la aerolínea.** Prohíbe usar «page-scrape, robot, crawl, index, spider», un «Internet agent» u otro medio automático; prohíbe recolectar información y eludir las medidas contra violaciones (Explícito; [22]).
  - Declara que la cuenta es personal y que no se debe dar acceso a otra persona mediante las credenciales (Explícito; [22]).
- **Ejemplo de Latinoamérica (3).** No se encontró en el extracto la cláusula sobre medios automatizados (Por confirmar†; [27]).
- **Postura frente a la automatización del navegador con las credenciales del usuario (Inferido).**
  - Lo que se ha revisado no la ampara: los términos piden permiso escrito, prohíben eludir medidas técnicas o declaran que la cuenta no se comparte.
  - Que una persona esté presente no basta en al menos un caso: el ejemplo (3) de EE. UU. [17], [20].
  - La salida legítima es pedir permiso escrito, o que la persona haga el acceso y el programa trabaje solo con el archivo descargado.

### (c) Alternativas oficiales

- **Agencias y herramientas de gestión de viajes.**
  - El perfil del viajero guarda los números de fidelidad, y la herramienta los copia en cada reserva nueva (Explícito; [31]).
  - En otra herramienta, el administrador configuraría los códigos corporativos y podría compartir con el proveedor el perfil del viajero junto con esos códigos (Por confirmar†: no se pudo leer la fuente; [33]).
  - En una tercera herramienta, el número se agrega en el perfil y se aplica a las búsquedas y reservas futuras (Explícito; fuente universitaria [34]). No se encontró qué pasa con las reservas ya hechas (Por confirmar).
  - En ninguna se encontró un reporte documentado con «número de empresa por reserva». Una herramienta marcaría las reservas importadas o hechas fuera de la plataforma (Por confirmar†: la página no tiene contenido legible; [32]).
- **NDC.** Es un estándar abierto de IATA, basado en XML, para la comunicación entre aerolíneas y vendedores (Explícito; [28]).
  - Entre sus capacidades estaría la compra «con programa de fidelidad de la aerolínea» (Por confirmar†: la fuente pide iniciar sesión; [29]).
  - Sirve para que la agencia o la herramienta envíe el identificador en la reserva. No sirve para consultar después la acreditación (Inferido).
- **Extractos del programa.** Hay un extracto mensual con aviso por correo en el ejemplo (3) de EE. UU. (Explícito; copia archivada del 2026-08-12 de [15]) y reportes exportables en el ejemplo (2) (Explícito; [7]). Es la fuente más directa para la revisión de excepciones (Inferido).
- **Datos de la tarjeta.** Algunos emisores de tarjeta corporativa entregan archivos con el nombre del viajero y el número de tiquete (Explícito; [44], [45]). En [44] se trata del archivo de una cuenta de viajes centralizada, no de una tarjeta individual.
  - Esos archivos ayudan a armar la lista de tiquetes (paso 1), pero no dicen si el viaje acumuló en la cuenta de empresa (Inferido).

### (d) Leer itinerarios desde el correo

- **Viabilidad técnica.**
  - La API de Gmail permite buscar con la misma sintaxis avanzada del buscador de Gmail, con el parámetro `q` (Explícito; [36]).
  - El parámetro `q` no se puede usar con el permiso que solo lee metadatos (Explícito; [37]).
  - Las confirmaciones pueden traer datos estructurados de reserva de vuelo, con número de reserva, pasajero, número de tiquete y membresía del programa de fidelidad (Explícito; [42], [43]). Que estén depende de cada aerolínea (Inferido).
- **Permisos.**
  - `gmail.readonly` es un permiso restringido (Explícito; [35]).
  - Una aplicación interna de la organización, con pantalla de consentimiento de tipo interno, no requiere la revisión adicional de Google (Explícito; [39]).
  - Si una aplicación externa guarda o transmite datos de permisos restringidos desde servidores, debe pasar una evaluación de seguridad (Explícito; [35], [40]).
  - El administrador de Workspace puede bloquear, limitar o marcar como confiable cada aplicación, y restringir los permisos de Gmail de alto riesgo (Explícito; [41]).
- **Límites de uso.** La API tiene cuotas por usuario y por minuto, holgadas para el volumen de tiquetes de un periodo (Explícito; [38]; Inferido el ajuste al volumen).
- **Privacidad.**
  - El buzón mezcla correo personal y de trabajo. Conviene un filtro estrecho (remitentes de la aerolínea y periodo), extraer solo los campos necesarios y no guardar el cuerpo del correo (Inferido).
  - La autorización debe venir de quien responde por el buzón, no del hecho de tener acceso (Inferido; regla del proyecto: la lectura de buzones es un frente posterior).
- **Si el buzón no es de Gmail**, el equivalente sería la API del proveedor de correo (Por confirmar).

### (e) Prevención antes que control

- **En el perfil del viajero.** Guardar el número de empresa en el perfil del sitio de la aerolínea, donde el programa lo permite, y reservar con la sesión iniciada eligiendo el tipo de viaje de negocios (Explícito para el ejemplo (2) de EE. UU.: copia archivada del 2023-09-28 de [8]; Por confirmar† para el ejemplo (1): [1]).
- **En la herramienta o agencia.** Configurar el número o código de la empresa en el perfil de empresa, para que viaje en cada reserva (SSR o código de tour) (Explícito para las agencias: copia archivada de 2026 de [4] y copia archivada de [24]; Por confirmar† para la herramienta de [33]). En el ejemplo (3) de EE. UU., desde el 1 de febrero de 2024, la agencia es el único canal de emisión para los clientes con sede en EE. UU. (Explícito; copia archivada del 2026-08-12 de [15]).
- **En la política de viajes.**
  - Toda reserva de negocios lleva el número de empresa y el número personal del viajero.
  - Los viajeros frecuentes se registran en la cuenta de empresa.
  - Las reservas por canales que no acumulan se justifican (Inferido; base en [4], [21]).
- **Control temprano.** Revisar la confirmación justo después de reservar y corregir antes de la salida, porque en varios programas el número no se puede añadir después del vuelo [15], [25] (Inferido).
- **Efecto esperado.** El control del periodo baja a una revisión de excepciones: reservas sin número, tarifas no elegibles, viajes en otras aerolíneas (Inferido).

## Riesgos y límites

- **Términos de uso.** El uso actual de un asistente del navegador que entra a la cuenta de empresa, lee el segundo factor y busca tiquetes puede incumplir los términos de varias aerolíneas, con riesgo de bloqueo o suspensión de la cuenta (Explícito sobre las cláusulas: [10] y [22] leídas directamente, [5] y [17] en copias archivadas; Inferido sobre el caso concreto).
- **Seguridad.**
  - NIST SP 800-63B-4 establece que «Email SHALL NOT be used for out-of-band authentication», porque el correo puede abrirse solo con contraseña y puede interceptarse o desviarse. Su FAQ dice que la guía no permite el correo como canal de autenticación de uno o varios factores. Los códigos de recuperación y los de verificación del correo no cuentan como autenticación (Explícito; [47], lectura directa).
  - La guía obliga a las agencias federales de EE. UU.; aquí se usa como referencia de buena práctica (Inferido).
  - Un asistente que lee el código anula el propósito del segundo factor (Inferido).
  - TI debe revisar quién guarda la clave y quién recibe el código (Inferido).
- **Bloqueo de servidores.** Durante esta investigación, varias páginas públicas de aerolíneas negaron el acceso o no respondieron a solicitudes automatizadas, aunque eran páginas de información sin sesión (Explícito: observado el 2026-12-23 y de nuevo en la segunda revisión). Cualquier diseño que dependa de consultar esos sitios desde un servidor es frágil (Inferido).
- **Plazos.** Si el número no estaba en la reserva, el viaje puede no ser recuperable (Explícito; [25]). El valor del reporte está en detectar la causa a tiempo, no solo en contar los «No» (Inferido).
- **Privacidad del correo.** Leer el buzón expone correo personal. Hace falta autorización explícita, un filtro mínimo y no guardar contenido (Inferido; [41]).
- **Datos incompletos.** Las confirmaciones y los archivos de tarjeta no siempre traen el número de tiquete o el número de empresa (Inferido; [42], [44]).
- **Laboratorio.** El agente que lee otro programa de puntos con una cuenta de práctica no debe pasar a la cuenta real de la aerolínea sin permiso escrito de esta (Inferido; [5], [17]).

## Por confirmar

1. Qué programa para empresas usa la aerolínea y cuáles son sus términos vigentes: acreditación, reclamo retroactivo y plazo, reportes y su formato. Responde el Project Manager con TI, leyendo los términos desde un navegador.
2. Si el portal del programa ofrece un reporte o extracto descargable con los viajes acreditados, y con qué campos (tiquete, pasajero, fecha).
3. Si las reservas se hacen por el sitio de la aerolínea, por una agencia o por una herramienta de viajes, y si alguna añade hoy el número de empresa.
4. Si los viajeros están registrados en la cuenta de empresa y si tienen el número de empresa guardado en su perfil.
5. Por qué la última reserva acreditada es de hace meses. Hipótesis por validar: falta el número en la reserva, cambió el canal de compra, las tarifas no son elegibles o vence la membresía.
6. Si el emisor de la tarjeta corporativa entrega datos de aerolínea (número de tiquete, pasajero) y por qué canal.
7. Si TI autoriza una aplicación interna de solo lectura sobre el correo, en qué buzón y con qué filtro. Y si el correo es de Gmail o de otro proveedor.
8. Si conviene pedir permiso escrito a la aerolínea para algún acceso automatizado, y quién lo pide.
9. El plazo retroactivo del ejemplo (2) de EE. UU.: confirmar que el plazo de nueve meses sigue vigente; solo se leyó la versión archivada de 2023.
10. Si alguna herramienta de viajes reporta el número de empresa por reserva. No se encontró documentado.
11. Resuelto con el texto primario de [17] (copia archivada del 2026-12-01): el alcance de la prohibición de agentes del ejemplo (3) de EE. UU. frente a un navegador usado por una persona queda descrito en la sección (b).
12. Lo que la segunda revisión dejó sin respaldo (marcado con †), que hay que leer en un navegador: el añadido automático del número con el tipo de viaje «Business» y los reportes en CSV y extractos mensuales del ejemplo (1) de EE. UU. [1], [3]; la separación de millas de empresa y personales [2]; la exención de responsabilidad del ejemplo (1) de Latinoamérica [23]; el portal con roles del ejemplo (3) de Latinoamérica [26]; la compra con programa de fidelidad en NDC [29], y las funciones de las herramientas [32] y [33]. También, si en el ejemplo (1) de EE. UU. el número puede añadirse antes de la salida en las reservas directas.

## Fuentes

Todas consultadas el 2026-12-23. La marca † indica que la página negó el acceso directo o no respondió, que el texto solo se vio en el extracto del buscador y que la segunda revisión no encontró texto primario legible ni copia archivada utilizable. «Copia archivada» indica que la segunda revisión leyó el texto oficial en Wayback Machine (archivo de Internet); la versión vigente puede diferir. Las fuentes que solo se habían visto en el extracto del buscador y que la segunda revisión leyó directamente ya no llevan marca.

1. AAdvantage Business — Business travelers (FAQ). https://www.aa.com/pubcontent//en_US/aadvantage-business/tab-content/faqs-travelers.html † (sin copia archivada utilizable) — consultado el 2026-12-23.
2. AAdvantage Business — Managing your account (FAQ para gestores). https://www.aa.com/i18n/aadvantage-business/tab-content/faqs-travel-managers.html † (la copia archivada no tiene contenido legible) — consultado el 2026-12-23.
3. AAdvantage Business — How it works. https://www.aa.com/i18n/aadvantage-business/how-it-works.html (copia archivada) — consultado el 2026-12-23.
4. AAdvantage Business — Booking as an agency (guía de emisión). https://saleslink.aa.com/en-US/documents/Archives/AgencyRef/AAdvantage_Business_Program_ticketing_guide.pdf (copia archivada de 2026) — consultado el 2026-12-23.
5. American Airlines — Platform terms and conditions. https://www.aa.com/web/i18n/customer-service/support/legal-information.html (copia archivada del 2026-11-17) — consultado el 2026-12-23.
6. AAdvantage terms and conditions. https://www.aa.com/web/i18n/aadvantage-program/aadvantage-terms-and-conditions.html?locale=en_CA (copia archivada del 2026-12-07) — consultado el 2026-12-23.
7. Delta — Business Experience on delta.com. https://www.delta.com/us/en/corporate-travel/business-experience — consultado el 2026-12-23.
8. Delta — SkyMiles for Business Terms and Conditions. https://skybonus.delta.com/content/skybonus/corporate/us/en/about/SKYMILESFORBUSINESSTERMSANDCONDITIONS.html (copia archivada del 2023-09-28) — consultado el 2026-12-23.
9. Delta — Delta.com Reservations Instructions (SkyBonus). https://skybonus.delta.com/content/skybonus/corporate/us/en/about/reservations/delta-com.html † (no se leyó; lo que respaldaba se confirmó en [7] y en la copia archivada de [8]) — consultado el 2026-12-23.
10. Delta — Terms of Use. https://www.delta.com/legal/terms — consultado el 2026-12-23.
11. Delta — AI Terms of Service. https://www.delta.com/us/en/legal/ai-terms-of-use — consultado el 2026-12-23.
12. Delta — Mileage Credit Rules & Conditions. https://www.delta.com/content/www/en_US/skymiles/request-mileage-credit/mileage-credit-rules.html — consultado el 2026-12-23.
13. Delta Professional — SkyMiles: Frequent Flyer Numbers in a Reservation. https://pro.delta.com/content/agency/sg/en/policy-library/reservations-and-ticketing/skymiles----frequent-flyer-numbers-in-a-reservation.html — consultado el 2026-12-23.
14. The Points Guy — How to claim your missing Delta SkyMiles (fuente secundaria). https://thepointsguy.com/guide/claim-missing-delta-miles — consultado el 2026-12-23.
15. United PerksPlus — Terms. https://unitedperksplus.united.com/terms.aspx (copia archivada del 2026-08-12) — consultado el 2026-12-23.
16. United PerksPlus — Program details / FAQ. https://unitedperksplus.united.com/UPPdetails.aspx † (no se leyó; lo que respaldaba se confirmó en la copia archivada de [15]) — consultado el 2026-12-23.
17. United — Terms, Conditions and Legal Notices for United.com. https://www.united.com/en/us/fly/website-terms-conditions-legal-notices.html (copia archivada del 2026-12-01) — consultado el 2026-12-23.
18. United — Unauthorized third-party AI agents or assistants. https://www.united.com/en/us/fly/help-center/digital-trust-center/artificial-intelligence/third-party-ai-agents.html (copia archivada) — consultado el 2026-12-23.
19. United — Contract of Carriage. https://www.united.com/en/us/fly/contract-of-carriage.html (copia archivada) — consultado el 2026-12-23.
20. Search Engine Journal — nota sobre los términos de agentes automatizados de una aerolínea (fuente secundaria). https://searchenginejournal.com/united-ai-agents-permission-search-indexing/597418 — consultado el 2026-12-23.
21. Southwest — Rapid Rewards Business Terms and Conditions. https://business.southwest.com/Terms-and-Conditions — consultado el 2026-12-23.
22. Southwest — General Terms & Conditions. https://www.southwest.com/about-southwest/terms-and-conditions/ — consultado el 2026-12-23.
23. LATAM — Términos y condiciones Corporate Partner (ES, noviembre de 2025). https://b2b.corporate.latamairlines.com/content/dam/corporate/pdf/tc-corp/nov25/TC%20Corporate%20Partner%20ES%20(1).pdf † (sin copia archivada) — consultado el 2026-12-23.
24. LATAM — Corporate Partner, Mileage/point accumulation. https://b2b.corporate.latamairlines.com/un/en/value-proposition/benefits-for-your-company/mileage-point-accumulation (copia archivada) — consultado el 2026-12-23.
25. Aeroméxico Rewards Business — Terms and conditions (acumulación con Aeroméxico). https://cmscorporativo.clubpremier.com/in/corp/earn/airlines/aeromexico/terms-and-conditions — consultado el 2026-12-23.
26. Avianca — Lifemiles empresas. https://www.avianca.com/en/lifemiles/discover-lifemiles/lifemiles-empresas † (sin copia archivada) — consultado el 2026-12-23.
27. Avianca — Términos y condiciones de uso de canales digitales. https://www.avianca.com/es/informacion-legal/terminos-y-condiciones-uso-canales-digitales † (la segunda revisión no la revisó) — consultado el 2026-12-23.
28. IATA — New Distribution Capability (NDC). https://www.iata.org/en/programs/airline-distribution/retailing/ndc/ — consultado el 2026-12-23.
29. IATA — NDC@Scale capabilities definitions. https://www.iata.org/contentassets/a00d606cc0614ffb81f3ddf5c547cb2e/ndcscale-capabilities-definitions.pdf † (redirige a un inicio de sesión) — consultado el 2026-12-23.
30. Duffel — Adding corporate loyalty programme accounts. https://duffel.com/docs/guides/adding-corporate-loyalty-programme-accounts — consultado el 2026-12-23.
31. Navan — Traveler profile (glosario). https://navan.com/resources/glossary/traveler-profile — consultado el 2026-12-23.
32. Navan — Booking report FAQ (centro de ayuda). https://app.navan.com/app/helpcenter/articles/travel/admin/reporting/booking-report-faq † (aplicación sin contenido legible) — consultado el 2026-12-23.
33. SAP Concur — Guía de códigos de descuento de proveedores en TripLink. https://community.concur.com/marav43842/attachments/marav43842/Resources/498/2/Guide_Update%20Supplier%20Discount%20Codes%20TripLink.pdf † (no se pudo leer); y SAP Learning — Introducing Manage Corporate Discounts. https://learning.sap.com/courses/managing-company-specific-configuration-features-in-legacy-concur-travel/introducing-manage-corporate-discounts † (la página no existe) — consultados el 2026-12-23.
34. Indiana University — Add loyalty rewards in Egencia (fuente secundaria). https://training.iu.edu/documentation/travel/system-overview/add-loyalty-rewards-egencia.html — consultado el 2026-12-23.
35. Google for Developers — Choose Gmail API scopes. https://developers.google.com/workspace/gmail/api/auth/scopes — consultado el 2026-12-23.
36. Google for Developers — Searching for messages (Gmail API). https://developers.google.com/workspace/gmail/api/guides/filtering — consultado el 2026-12-23.
37. Google for Developers — users.messages.list. https://developers.google.com/workspace/gmail/api/reference/rest/v1/users.messages/list — consultado el 2026-12-23.
38. Google for Developers — Gmail API usage limits. https://developers.google.com/workspace/gmail/api/reference/quota — consultado el 2026-12-23.
39. Google for Developers — Configure the OAuth consent screen and choose scopes. https://developers.google.com/workspace/guides/configure-oauth-consent — consultado el 2026-12-23.
40. Google for Developers — Restricted scope verification. https://developers.google.com/identity/protocols/oauth2/production-readiness/restricted-scope-verification — consultado el 2026-12-23.
41. Google Workspace Admin Help — Control which third-party & internal apps access Google Workspace data. https://support.google.com/a/answer/7281227 — consultado el 2026-12-23.
42. Google for Developers — Flight reservation (email markup). https://developers.google.com/workspace/gmail/markup/reference/flight-reservation — consultado el 2026-12-23.
43. Schema.org — FlightReservation. https://schema.org/FlightReservation — consultado el 2026-12-23.
44. American Express — Business Travel Account e-Data File (Singapur). https://www.americanexpress.com/content/dam/amex/en-sg/business/customer-centre/programme-administrators/bta-account-management-tools/BTA_e-Data_File_6639.pdf — consultado el 2026-12-23.
45. American Express — Customized Reporting Data Dictionary (@Work). https://www.americanexpress.com/content/dam/amex/en-us/business/resource-center/reports-insights/articles/customized-reports-data-dictionary.pdf — consultado el 2026-12-23.
46. IATA — SIS for Suppliers (código contable en los tres primeros caracteres del número de tiquete). https://www.iata.org/en/services/finance/sis/suppliers/ — consultado el 2026-12-23.
47. NIST — SP 800-63B-4, Digital Identity Guidelines: Authentication and Authenticator Management. https://pages.nist.gov/800-63-4/sp800-63b.html; y NIST SP 800-63 FAQ. https://pages.nist.gov/800-63-FAQ/ — consultados el 2026-12-23.
48. Amadeus — Altéa Corporate Recognition. https://amadeus.com/en/portfolio/airlines/altea-corporate-recognition — consultado el 2026-12-23.
