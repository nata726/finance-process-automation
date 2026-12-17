// Arma los dos workflows de n8n que acompañan al agente. No llevan credenciales ni direcciones reales.
//   node armar.mjs    → agente-finanzas.json, agente-finanzas-errores.json y agente-finanzas-consultar.json
// Los nombres de parámetros se revisaron contra el código de n8n del 2026-12-17.
import { writeFileSync } from 'node:fs';

const AGENTE = "$('Configuración').first().json.agente_url";
const APRUEBA = "={{ $('Configuración').first().json.aprueba }}";
const RESPUESTA = "$('Enviar al agente').item.json";
const clave = { authentication: 'genericCredentialType', genericAuthType: 'httpHeaderAuth' };
// Reintenta si el agente no responde; un error con respuesta (4xx, 5xx) lo atiende el Switch.
const reintentos = { retryOnFail: true, maxTries: 3, waitBetweenTries: 5000 };
const tiempo = 120000;
const nodo = (id, name, type, typeVersion, x, y, parameters, extra = {}) =>
  ({ id, name, type, typeVersion, position: [x, y], parameters, ...extra });
const carpeta = (nota) => ({ __rl: true, value: '', mode: 'list', cachedResultName: nota });
const tabla = { __rl: true, value: '', mode: 'list', cachedResultName: 'Elegir la tabla entradas-vistas' };
const siVerdadero = (expresion, id) => ({
  options: { caseSensitive: true, leftValue: '', typeValidation: 'loose', version: 2 }, combinator: 'and',
  conditions: [{ id, leftValue: expresion, rightValue: '', operator: { type: 'boolean', operation: 'true', singleValue: true } }],
});
const regla = (expresion, id, salida) => ({ conditions: siVerdadero(expresion, id), renameOutput: true, outputKey: salida });
const avisar = (id, name, x, y, asunto) => nodo(id, name, 'n8n-nodes-base.gmail', 2.1, x, y, {
  sendTo: APRUEBA, subject: asunto, emailType: 'text',
  message: '={{ $json.mensaje || $json.motivo || $json.error || "El agente no respondió." }}' +
    '{{ $json.falta ? "\\n\\nFalta: " + $json.falta : "" }}',
  options: { appendAttribution: false },
}, { onError: 'continueRegularOutput' });

// Qué toca en esta vuelta. Siempre se lee el correo y la carpeta; las rutas diarias (millas, ERP y archivos)
// se agregan desde la hora diaria. La tabla entradas-vistas deja pasar la diaria una sola vez por día.
const queToca = `const c = $('Configuración').first().json;
const ahora = $now.setZone('America/Bogota');
const tareas = [{ json: { tarea: 'correo' } }, { json: { tarea: 'carpeta' } }];
if (ahora.hour >= Number(c.hora_diaria)) tareas.push({ json: { tarea: 'diaria', clave: 'diaria:' + ahora.toISODate() } });
return tareas;`;

// Separa lo que entró, sin IA. Un CSV de un remitente permitido o un CSV de la carpeta es un extracto; un asunto
// de cancelación es un aviso; la vuelta diaria abre las tres rutas diarias; todo lo demás se aparta.
// Del aviso solo pasan cuatro campos, nunca el cuerpo.
const identificar = `const c = $('Configuración').first().json;
const permitidos = String(c.remitentes).split(',').map((r) => r.trim().toLowerCase()).filter(Boolean);
const salida = [];
for (const item of $input.all()) {
  const j = item.json;
  if (j.tarea === 'diaria') {
    for (const ruta of ['millas', 'erp', 'archivos']) salida.push({ json: { ruta, origen: 'horario', clave: j.clave } });
    continue;
  }
  if (!j.messageId && j.mimeType !== undefined) {
    const nombre = String(j.name || '');
    const csv = nombre.toLowerCase().endsWith('.csv');
    salida.push({ json: { ruta: csv ? 'extractos' : 'revisar', motivo: csv ? '' : 'El archivo de Entrada no es un CSV.',
      origen: 'carpeta', clave: 'archivo:' + j.id, id: j.id, asunto: nombre.slice(0, 200) } });
    continue;
  }
  const remitente = j.from?.value?.[0] ?? {};
  const de = (remitente.address || '').toLowerCase();
  const asunto = String(j.subject || '');
  const adjuntos = Object.values(item.binary || {}).filter((b) => (b.fileName || '').toLowerCase().endsWith('.csv'));
  let ruta = 'revisar';
  let motivo = '';
  if (!permitidos.includes(de)) motivo = 'El remitente no está en la lista de permitidos.';
  else if (adjuntos.length > 1) motivo = 'El correo trae más de un CSV.';
  else if (adjuntos.length === 1) ruta = 'extractos';
  else if (/cancel/i.test(asunto)) ruta = 'cancelaciones';
  else motivo = 'No es un extracto ni un aviso de cancelación.';
  const uno = { json: { ruta, motivo, origen: 'correo', clave: 'correo:' + j.id, mensaje_id: String(j.messageId || j.id || ''),
    aerolinea: String(remitente.name || de).slice(0, 80), fecha: String(j.date || '').slice(0, 10), asunto: asunto.slice(0, 200) } };
  if (ruta === 'extractos') uno.binary = { data: adjuntos[0] };
  salida.push(uno);
}
return salida;`;

const CONF = "$('Configuración').first().json";
const nodes = [
  // --- Disparador, como en el diagrama: uno solo ---------------------------------------------------
  nodo('t1', 'Cada 15 minutos', 'n8n-nodes-base.scheduleTrigger', 1.2, 0, 0, {
    rule: { interval: [{ field: 'minutes', minutesInterval: 15 }] },
  }, { notes: 'El único disparador: inicia la lectura y el reparto.', notesInFlow: true }),
  nodo('t2', 'Probar a mano', 'n8n-nodes-base.manualTrigger', 1, 0, 200, {}),
  nodo('r0', 'Registrar ejecución', 'n8n-nodes-base.set', 3.4, 220, 100, {
    assignments: { assignments: [
      { id: 'e', name: 'ejecucion', value: '={{ $execution.id }}', type: 'string' },
      { id: 'h', name: 'inicio', value: '={{ $now.toISO() }}', type: 'string' },
    ] }, options: {},
  }),
  nodo('c1', 'Configuración', 'n8n-nodes-base.set', 3.4, 440, 100, {
    includeOtherFields: true,
    assignments: { assignments: [
      { id: 'u', name: 'agente_url', value: 'https://CAMBIAR-POR-LA-DIRECCION-DEL-AGENTE', type: 'string' },
      { id: 'c', name: 'aprueba', value: 'CAMBIAR@correo-de-prueba', type: 'string' },
      { id: 'r', name: 'remitentes', value: 'CAMBIAR@correo-de-prueba', type: 'string' },
      { id: 'l', name: 'etiqueta', value: 'Finanzas-Prueba', type: 'string' },
      { id: 'd', name: 'hora_diaria', value: 7, type: 'number' },
    ] }, options: {},
  }, { notes: 'Dirección del agente, quién aprueba, remitentes permitidos y la hora de las rutas diarias.', notesInFlow: true }),
  nodo('q1', '¿Qué toca ahora?', 'n8n-nodes-base.code', 2, 660, 100, { jsCode: queToca }),
  nodo('q2', 'Qué leer', 'n8n-nodes-base.switch', 3.2, 880, 100, {
    rules: { values: [
      regla('={{ $json.tarea === "correo" }}', 'correo', 'Correo'),
      regla('={{ $json.tarea === "carpeta" }}', 'carpeta', 'Carpeta'),
      regla('={{ $json.tarea === "diaria" }}', 'diaria', 'Rutas diarias'),
    ] }, options: {},
  }),
  nodo('m1', 'Leer el correo', 'n8n-nodes-base.gmail', 2.1, 1100, -60, {
    resource: 'message', operation: 'getAll', returnAll: false, limit: 50, simple: false,
    filters: { labelIds: [], q: `={{ 'label:' + ${CONF}.etiqueta + ' newer_than:2d from:(' + ${CONF}.remitentes.split(',').map((r) => r.trim()).join(' OR ') + ')' }}` },
    options: { downloadAttachments: true, dataPropertyAttachmentsPrefixName: 'adjunto_' },
  }, { notes: 'Busca solo la etiqueta y los remitentes de la Configuración, de los últimos dos días. Simplify apagado.', notesInFlow: true }),
  nodo('m2', 'Leer la carpeta', 'n8n-nodes-base.googleDrive', 3, 1100, 100, {
    resource: 'fileFolder', searchMethod: 'query',
    queryString: "=trashed = false and createdTime > '{{ $now.toUTC().minus({ days: 2 }).toISO() }}'", returnAll: true,
    filter: { folderId: carpeta('Elegir la carpeta Entrada'), whatToSearch: 'files' }, options: { fields: ['*'] },
  }, { notes: 'Obligatorio: la carpeta Entrada. Sin carpeta buscaría en todo el Drive.', notesInFlow: true }),
  nodo('m3', '¿Ya lo vimos?', 'n8n-nodes-base.dataTable', 1, 1320, 100, {
    resource: 'row', operation: 'rowNotExists', dataTableId: tabla, matchType: 'allConditions',
    filters: { conditions: [{ keyName: 'clave', condition: 'eq',
      keyValue: "={{ $json.clave || (($json.messageId ? 'correo:' : 'archivo:') + $json.id) }}" }] },
  }, { notes: 'Tabla entradas-vistas, columnas clave, ruta y visto. Deja pasar solo lo nuevo.', notesInFlow: true }),
  nodo('m4', 'Identificar', 'n8n-nodes-base.code', 2, 1540, 100, { jsCode: identificar }),
  // Se anota como visto solo cuando el agente respondió, o cuando ya se avisó para revisar. Si el agente no
  // contestó (apagado, túnel cerrado) o pidió esperar turno, no se anota y la próxima vuelta lo intenta otra vez.
  // El agente descarta los repetidos por huella, así que reintentar no duplica.
  nodo('m6', '¿Respondió el agente?', 'n8n-nodes-base.if', 2.2, 3200, 700, {
    conditions: siVerdadero('={{ !!$json.estado && $json.estado !== "espera_turno" }}', 'respondio'), options: {},
  }),
  nodo('m5', 'Anotar como visto', 'n8n-nodes-base.dataTable', 1, 3420, 700, {
    resource: 'row', operation: 'upsert', dataTableId: tabla, matchType: 'allConditions',
    filters: { conditions: [{ keyName: 'clave', condition: 'eq', keyValue: "={{ $('Identificar').item.json.clave }}" }] },
    columns: { mappingMode: 'defineBelow', value: { clave: "={{ $('Identificar').item.json.clave }}",
      ruta: "={{ $('Identificar').item.json.ruta }}", visto: '={{ $now.toISO() }}' }, matchingColumns: [], schema: [] },
  }, { onError: 'continueRegularOutput' }),

  // --- Reparto por ruta, como en el diagrama -----------------------------------------------------
  nodo('r1', 'Switch por ruta', 'n8n-nodes-base.switch', 3.2, 1760, 100, {
    rules: { values: [
      regla('={{ $json.ruta === "extractos" }}', 'extractos', 'Extractos'),
      regla('={{ $json.ruta === "cancelaciones" }}', 'cancelaciones', 'Cancelaciones'),
      regla('={{ $json.ruta === "erp" }}', 'erp', 'ERP'),
      regla('={{ $json.ruta === "millas" || $json.ruta === "archivos" }}', 'otras', 'Millas y archivos'),
    ] }, options: { fallbackOutput: 'extra', renameFallbackOutput: 'Revisar' },
  }),

  // --- Extractos: archivo de Drive o adjunto del correo -----------------------------------------
  nodo('b1', 'Uno por uno', 'n8n-nodes-base.splitInBatches', 3, 2200, 100, { batchSize: 1, options: {} },
    { notes: 'La aprobación sale por cada archivo, no solo por el primero.', notesInFlow: true }),
  nodo('b2', '¿Ya trae el archivo?', 'n8n-nodes-base.if', 2.2, 2420, 100, {
    conditions: siVerdadero('={{ !!$binary.data }}', 'trae'), options: {},
  }),
  nodo('d1', 'Descargar archivo', 'n8n-nodes-base.googleDrive', 3, 2640, 200, {
    operation: 'download', fileId: { __rl: true, value: '={{ $json.id }}', mode: 'id' }, options: {},
  }),
  nodo('a1', 'Enviar al agente', 'n8n-nodes-base.httpRequest', 4.2, 2860, 100, {
    method: 'POST', url: `={{ ${AGENTE} }}/trabajos`, ...clave, sendBody: true, contentType: 'multipart-form-data',
    bodyParameters: { parameters: [
      { parameterType: 'formData', name: 'ruta', value: 'movimientos' },
      { parameterType: 'formBinaryData', name: 'archivo', inputDataFieldName: 'data' },
    ] }, options: { timeout: tiempo, response: { response: { neverError: true } } },
  }, { ...reintentos, notes: 'Credencial Header Auth: nombre Authorization, valor Bearer y la clave.', notesInFlow: true }),
  // Si un reintento llega después de que el agente ya procesó el archivo, responde «repetido» con el
  // mismo trabajo: si sigue esperando aprobación, se pide igual.
  nodo('s1', '¿Qué respondió?', 'n8n-nodes-base.switch', 3.2, 3080, 100, {
    rules: { values: [
      regla('={{ $json.estado === "esperando_aprobacion" }}', 'aprobar', 'Para aprobar'),
      regla('={{ $json.repetido === true }}', 'repetido', 'Ya decidido antes'),
    ] }, options: { fallbackOutput: 'extra', renameFallbackOutput: 'Avisar' },
  }),
  nodo('a2', 'Bajar la copia', 'n8n-nodes-base.httpRequest', 4.2, 3300, -40, {
    url: `={{ ${AGENTE} }}/trabajos/{{ $json.trabajo }}/copia`, ...clave,
    options: { timeout: tiempo, response: { response: { responseFormat: 'file', outputPropertyName: 'data' } } },
  }, reintentos),
  nodo('d2', 'Subir copia a Resultados', 'n8n-nodes-base.googleDrive', 3, 3520, -40, {
    name: `=Copia {{ ${RESPUESTA}.trabajo }}.xlsx`, driveId: { __rl: true, value: 'My Drive', mode: 'list' },
    folderId: carpeta('Elegir la carpeta Resultados'), options: {},
  }, { notes: 'Obligatorio: elegir la carpeta Resultados. Sin carpeta la subida falla.', notesInFlow: true }),
  nodo('g1', 'Pedir aprobación', 'n8n-nodes-base.gmail', 2.1, 3740, -40, {
    operation: 'sendAndWait', sendTo: APRUEBA,
    subject: `=Aprobar copia de movimientos {{ ${RESPUESTA}.trabajo }}`,
    message: `={{ ${RESPUESTA}.mensaje }}\n\nEscritas: {{ ${RESPUESTA}.resumen.escritas }}. ` +
      `Repetidas: {{ ${RESPUESTA}.resumen.repetidas }}. Pendientes de revisar: {{ ${RESPUESTA}.resumen.pendientes }}.\n` +
      'La copia está en la carpeta Resultados. El libro principal no se toca. ' +
      'Si no hay respuesta en 48 horas, cuenta como rechazo.',
    approvalOptions: { values: { approvalType: 'double', approveLabel: 'Aprobar', disapproveLabel: 'Rechazar' } },
    options: {
      appendAttribution: false,
      limitWaitTime: { values: { limitType: 'afterTimeInterval', resumeAmount: 48, resumeUnit: 'hours' } },
    },
  }),
  // Solo una aprobación explícita aprueba. Rechazar o dejar vencer el plazo, rechaza.
  nodo('a3', 'Enviar la decisión', 'n8n-nodes-base.httpRequest', 4.2, 3960, -40, {
    method: 'POST', url: `={{ ${AGENTE} }}/trabajos/{{ ${RESPUESTA}.trabajo }}/decision`, ...clave,
    sendBody: true, specifyBody: 'json',
    jsonBody: `={{ JSON.stringify({ accion: $json.data?.approved === true ? 'aprobar' : 'rechazar', huella: ${RESPUESTA}.huella }) }}`,
    options: { timeout: tiempo, response: { response: { neverError: true } } },
  }, reintentos),
  avisar('g2', 'Avisar el resultado', 4180, -40, '=Copia de movimientos: {{ $json.estado || "error" }}'),
  nodo('n1', 'Sin acción', 'n8n-nodes-base.noOp', 1, 3300, 140, {}),
  avisar('g3', 'Avisar', 3300, 300, '=Agente de Finanzas: {{ $json.estado || "error" }}'),

  // --- Cancelaciones, ERP, millas, archivos y lo que no se reconoce ------------------------------
  nodo('k1', 'Registrar el aviso', 'n8n-nodes-base.httpRequest', 4.2, 2200, -240, {
    method: 'POST', url: `={{ ${AGENTE} }}/trabajos`, ...clave, sendBody: true, contentType: 'multipart-form-data',
    bodyParameters: { parameters: ['mensaje_id', 'aerolinea', 'fecha', 'asunto'].reduce(
      (campos, campo) => [...campos, { parameterType: 'formData', name: campo, value: `={{ $json.${campo} }}` }],
      [{ parameterType: 'formData', name: 'ruta', value: 'cancelaciones' }]) },
    options: { timeout: tiempo, response: { response: { neverError: true } } },
  }, reintentos),
  avisar('k2', 'Avisar el aviso', 2420, -240, '=Aviso de cancelación: {{ $json.estado || "error" }}'),
  // El MCP Client sin IA llama una sola herramienta fija por nodo: la lista cerrada la da el propio flujo.
  nodo('e1', 'ERP · MCP (apagado)', '@n8n/n8n-nodes-langchain.mcpClient', 1.1, 2200, -400, {
    endpointUrl: 'https://CAMBIAR-POR-EL-MCP-DE-TECNOLOGIA', tool: { __rl: true, mode: 'id', value: 'listar_gastos' },
    inputMode: 'manual',
  }, { disabled: true, notes: 'Apagado hasta que Tecnología dé la dirección. Una herramienta de lectura por nodo.', notesInFlow: true }),
  nodo('k3', 'Consultar la ruta', 'n8n-nodes-base.httpRequest', 4.2, 2420, -480, {
    method: 'POST', url: `={{ ${AGENTE} }}/trabajos`, ...clave, sendBody: true, contentType: 'multipart-form-data',
    bodyParameters: { parameters: [{ parameterType: 'formData', name: 'ruta', value: '={{ $json.ruta || "erp" }}' }] },
    options: { timeout: tiempo, response: { response: { neverError: true } } },
  }, reintentos),
  avisar('k4', 'Avisar la ruta', 2640, -480, '=Ruta {{ $json.ruta }}: {{ $json.estado || "error" }}'),
  avisar('k5', 'Avisar: revisar', 2200, -80, '=Correo para revisar: {{ $json.asunto || "sin asunto" }}'),

  nodo('nota', 'Nota', 'n8n-nodes-base.stickyNote', 1, -40, -420, {
    width: 1000, height: 220,
    content: '## Agente de Finanzas · Flujo principal\nDatos de prueba. Un solo disparador, cada 15 minutos: lee el correo y la carpeta Entrada, y una vez al día abre millas, ERP y archivos. ' +
      'El Switch reparte por ruta. Los extractos los escribe el agente en una copia, la copia se sube a Resultados y ' +
      'el Project Manager aprueba o rechaza por correo. Los avisos de cancelación se registran sin el cuerpo. ' +
      'ERP, millas y archivos responden «por habilitar» mientras no tengan conexión.\n\n' +
      '**Antes de activar:** credenciales de Drive, Gmail y Header Auth; la etiqueta Finanzas-Prueba en «Leer el correo»; ' +
      'la Data Table entradas-vistas; las carpetas Entrada y Resultados; la Configuración; y en los ajustes, ' +
      '«Finanzas · Errores del agente» como Error Workflow.',
  }),
];

// --- Orden del lienzo: franjas de izquierda a derecha, como el diagrama -----------------------------
// Cada nodo tiene su lugar por nombre. Las notas de fondo marcan las secciones.
const POS = {
  'Cada 15 minutos': [0, 520], 'Probar a mano': [0, 720],
  'Registrar ejecución': [240, 720],
  'Configuración': [480, 720], '¿Qué toca ahora?': [720, 720], 'Qué leer': [960, 720],
  'Leer el correo': [1200, 580], 'Leer la carpeta': [1200, 860], '¿Ya lo vimos?': [1440, 720],
  'Identificar': [1680, 720], 'Switch por ruta': [1920, 720],
  'Uno por uno': [2160, 100], '¿Ya trae el archivo?': [2400, 100], 'Descargar archivo': [2640, 240],
  'Enviar al agente': [2880, 100], '¿Qué respondió?': [3120, 100], 'Sin acción': [3360, 200], 'Avisar': [3360, 360],
  'Bajar la copia': [3360, 0], 'Subir copia a Resultados': [3600, 0], 'Pedir aprobación': [3840, 0],
  'Enviar la decisión': [4080, 0], 'Avisar el resultado': [4320, 0],
  'Registrar el aviso': [2160, 580], 'Avisar el aviso': [2400, 580],
  'ERP · MCP (apagado)': [2160, 840], 'Consultar la ruta': [2400, 840], 'Avisar la ruta': [2640, 840],
  'Avisar: revisar': [2160, 1100],
  '¿Respondió el agente?': [3120, 1100], 'Anotar como visto': [3360, 1100],
  'Nota': [-80, 160],
};
// [nombre, x, y, ancho, alto, color, texto]
const FRANJAS = [
  ['1. Disparador', -80, 420, 460, 660, 7, 'Cada 15 minutos, o a mano para probar.'],
  ['2. Qué toca y lectura', 420, 420, 1640, 660, 7, 'Lee el correo y la carpeta, deja pasar solo lo nuevo y decide la ruta.'],
  ['3. Extractos', 2100, -120, 2380, 600, 5, 'El agente escribe la copia, se sube a Resultados y se pide la aprobación.'],
  ['4. Cancelaciones', 2100, 500, 560, 240, 4, 'Registra el aviso, sin el cuerpo del correo.'],
  ['5. Rutas diarias', 2100, 760, 800, 240, 6, 'Millas, ERP y archivos, una vez al día. Hoy: por habilitar.'],
  ['6. Revisar', 2100, 1020, 560, 240, 3, 'Lo que no se reconoce va a una persona.'],
  ['7. Marcar como visto', 3040, 1020, 560, 240, 2, 'Solo cuando el agente respondió; si no, se reintenta.'],
];
for (const n of nodes) {
  if (!POS[n.name]) throw new Error(`falta la posición de ${n.name}`);
  n.position = POS[n.name];
}
nodes.push(...FRANJAS.map(([t, x, y, w, h, color, texto], i) =>
  nodo(`f${i + 1}`, `Franja ${t}`, 'n8n-nodes-base.stickyNote', 1, x, y, { width: w, height: h, color, content: `## ${t}\n${texto}` })));

const a = (node, index = 0) => ({ node, type: 'main', index });
const connections = {
  'Cada 15 minutos': { main: [[a('Registrar ejecución')]] },
  'Probar a mano': { main: [[a('Registrar ejecución')]] },
  'Registrar ejecución': { main: [[a('Configuración')]] },
  'Configuración': { main: [[a('¿Qué toca ahora?')]] },
  '¿Qué toca ahora?': { main: [[a('Qué leer')]] },
  'Qué leer': { main: [[a('Leer el correo')], [a('Leer la carpeta')], [a('¿Ya lo vimos?')]] },
  'Leer el correo': { main: [[a('¿Ya lo vimos?')]] },
  'Leer la carpeta': { main: [[a('¿Ya lo vimos?')]] },
  '¿Ya lo vimos?': { main: [[a('Identificar')]] },
  'Identificar': { main: [[a('Switch por ruta')]] },
  'Switch por ruta': { main: [[a('Uno por uno')], [a('Registrar el aviso')], [a('ERP · MCP (apagado)')],
    [a('Consultar la ruta')], [a('Avisar: revisar')]] },
  'Uno por uno': { main: [[], [a('¿Ya trae el archivo?')]] },
  '¿Ya trae el archivo?': { main: [[a('Enviar al agente')], [a('Descargar archivo')]] },
  'Descargar archivo': { main: [[a('Enviar al agente')]] },
  'Enviar al agente': { main: [[a('¿Qué respondió?'), a('¿Respondió el agente?')]] },
  '¿Qué respondió?': { main: [[a('Bajar la copia')], [a('Sin acción')], [a('Avisar')]] },
  'Bajar la copia': { main: [[a('Subir copia a Resultados')]] },
  'Subir copia a Resultados': { main: [[a('Pedir aprobación')]] },
  'Pedir aprobación': { main: [[a('Enviar la decisión')]] },
  'Enviar la decisión': { main: [[a('Avisar el resultado')]] },
  'Avisar el resultado': { main: [[a('Uno por uno')]] },
  'Sin acción': { main: [[a('Uno por uno')]] },
  'Avisar': { main: [[a('Uno por uno')]] },
  'Registrar el aviso': { main: [[a('Avisar el aviso'), a('¿Respondió el agente?')]] },
  'ERP · MCP (apagado)': { main: [[a('Consultar la ruta')]] },
  'Consultar la ruta': { main: [[a('Avisar la ruta'), a('¿Respondió el agente?')]] },
  'Avisar: revisar': { main: [[a('Anotar como visto')]] },
  '¿Respondió el agente?': { main: [[a('Anotar como visto')], []] },
};
// Los nodos donde termina un camino a propósito: un aviso final o el registro de lo visto.
const FINALES = new Set(['Anotar como visto', 'Avisar el aviso', 'Avisar la ruta', 'Nota']);

const principal = {
  name: 'Finanzas · Flujo principal', nodes, connections, active: false,
  settings: { executionOrder: 'v1', timezone: 'America/Bogota' },
};

const errores = {
  name: 'Finanzas · Errores del agente', active: false,
  settings: { executionOrder: 'v1', timezone: 'America/Bogota' },
  nodes: [
    nodo('e1', 'Falló un workflow', 'n8n-nodes-base.errorTrigger', 1, 0, 0, {}),
    nodo('e2', 'Avisar del error', 'n8n-nodes-base.gmail', 2.1, 240, 0, {
      sendTo: 'CAMBIAR@correo-de-prueba', subject: '=Falló: {{ $json.workflow.name }}', emailType: 'text',
      message: '=Nodo: {{ $json.execution.lastNodeExecuted }}\nMotivo: {{ $json.execution.error.message }}\n' +
        'Ejecución: {{ $json.execution.url }}',
      options: { appendAttribution: false },
    }),
  ],
  connections: { 'Falló un workflow': { main: [[a('Avisar del error')]] } },
};

// La herramienta del asistente «Financial agent»: solo consultas de lectura al servicio. No aprueba ni escribe.
const leer = (id, name, ruta, x, y) => nodo(id, name, 'n8n-nodes-base.httpRequest', 4.2, x, y, {
  url: `={{ $('Configuración').first().json.agente_url }}${ruta}`, ...clave,
  options: { timeout: 30000, response: { response: { neverError: true } } },
}, reintentos);
const consultar = {
  name: 'Finanzas · Consultar al agente', active: false,
  settings: { executionOrder: 'v1', timezone: 'America/Bogota' },
  nodes: [
    nodo('a0', 'Cuando lo pide el asistente', 'n8n-nodes-base.executeWorkflowTrigger', 1.1, 0, 200, {
      inputSource: 'workflowInputs',
      workflowInputs: { values: [{ name: 'consulta', type: 'string' }, { name: 'estado', type: 'string' }, { name: 'trabajo', type: 'string' }] },
    }, { notes: 'consulta: estado, trabajos, trabajo o rutas. estado filtra la lista; trabajo es el id.', notesInFlow: true }),
    nodo('a1', 'Configuración', 'n8n-nodes-base.set', 3.4, 220, 200, {
      includeOtherFields: true,
      assignments: { assignments: [
        { id: 'u', name: 'agente_url', value: 'https://CAMBIAR-POR-LA-DIRECCION-DEL-AGENTE', type: 'string' },
      ] }, options: {},
    }, { notes: 'La misma dirección del agente que en el flujo principal.', notesInFlow: true }),
    nodo('a2', 'Qué consulta', 'n8n-nodes-base.switch', 3.2, 440, 200, {
      rules: { values: [
        regla('={{ $json.consulta === "estado" }}', 'estado', 'Estado'),
        regla('={{ $json.consulta === "trabajos" }}', 'trabajos', 'Trabajos'),
        regla('={{ $json.consulta === "trabajo" && !!$json.trabajo }}', 'trabajo', 'Un trabajo'),
        regla('={{ $json.consulta === "rutas" }}', 'rutas', 'Rutas'),
      ] }, options: { fallbackOutput: 'extra', renameFallbackOutput: 'No entendí' },
    }),
    leer('a3', 'Estado general', '/estado', 660, 0),
    leer('a4', 'Lista de trabajos', "/trabajos{{ $json.estado ? '?estado=' + encodeURIComponent($json.estado) : '' }}", 660, 140),
    leer('a5', 'Un trabajo', "/trabajos/{{ encodeURIComponent($json.trabajo) }}", 660, 280),
    leer('a6', 'Rutas y lo que falta', '/rutas', 660, 420),
    nodo('a8', 'Nota', 'n8n-nodes-base.stickyNote', 1, -60, -200, { width: 900, height: 180, color: 5,
      content: '## Finanzas · Consultar al agente\nLa herramienta del asistente de Slack. Solo lee del agente: estado, trabajos, un trabajo o rutas. Nunca aprueba ni escribe.' }),
    nodo('a7', 'No entendí', 'n8n-nodes-base.set', 3.4, 660, 560, {
      assignments: { assignments: [{ id: 'e', name: 'error', type: 'string',
        value: 'Consulta desconocida. Usa estado, trabajos, trabajo (con su id) o rutas.' }] }, options: {},
    }),
  ],
  connections: {
    'Cuando lo pide el asistente': { main: [[a('Configuración')]] },
    'Configuración': { main: [[a('Qué consulta')]] },
    'Qué consulta': { main: [[a('Estado general')], [a('Lista de trabajos')], [a('Un trabajo')], [a('Rutas y lo que falta')], [a('No entendí')]] },
  },
};

// Comprobaciones: nombres únicos, conexiones a nodos que existen, nada sin salida, todo alcanzable y sin credenciales.
function comprobar(wf, finales = new Set()) {
  const nombres = new Set(wf.nodes.map((n) => n.name));
  if (nombres.size !== wf.nodes.length) throw new Error(`${wf.name}: dos nodos con el mismo nombre`);
  for (const [de, { main }] of Object.entries(wf.connections))
    for (const s of main.flat()) if (!nombres.has(de) || !nombres.has(s.node)) throw new Error(`conexión rota: ${de}`);
  const esNota = (n) => n.type === 'n8n-nodes-base.stickyNote';
  const sinSalida = wf.nodes.filter((n) => !esNota(n) && !finales.has(n.name) && !wf.connections[n.name] && n.name !== 'Avisar del error');
  if (sinSalida.length) throw new Error('nodos sin salida: ' + sinSalida.map((n) => n.name).join(', '));
  const destinos = new Set(Object.values(wf.connections).flatMap(({ main }) => main.flat().map((s) => s.node)));
  const sueltos = wf.nodes.filter((n) => !esNota(n) && !n.type.toLowerCase().includes('trigger') && !destinos.has(n.name));
  if (sueltos.length) throw new Error('nodos a los que no llega nada: ' + sueltos.map((n) => n.name).join(', '));
  const texto = JSON.stringify(wf, null, 2);
  if (wf.nodes.some((n) => n.credentials) || /Bearer [A-Fa-f0-9]{32,}/.test(texto)) throw new Error('lleva una credencial');
  return texto;
}
// El lienzo: ningún par de nodos encimados y cada nodo dentro de una franja.
const trabajo = nodes.filter((n) => n.type !== 'n8n-nodes-base.stickyNote');
for (const [i, p] of trabajo.entries()) for (const q of trabajo.slice(i + 1))
  if (Math.abs(p.position[0] - q.position[0]) < 200 && Math.abs(p.position[1] - q.position[1]) < 110)
    throw new Error(`encimados: ${p.name} y ${q.name}`);
for (const n of trabajo) {
  const [x, y] = n.position;
  if (!FRANJAS.some(([, fx, fy, w, h]) => x >= fx + 20 && x + 100 <= fx + w - 20 && y >= fy + 60 && y + 100 <= fy + h - 10))
    throw new Error(`fuera de su franja: ${n.name}`);
}
const aPedido = ['n8n-nodes-base.manualTrigger', 'n8n-nodes-base.executeWorkflowTrigger'];
const disparadores = nodes.filter((n) => /trigger/i.test(n.type) && !aPedido.includes(n.type));
if (disparadores.length !== 1 || disparadores[0].type !== 'n8n-nodes-base.scheduleTrigger')
  throw new Error('debe haber un solo disparador programado: ' + disparadores.map((n) => n.name).join(', '));
writeFileSync(new URL('./agente-finanzas.json', import.meta.url), comprobar(principal, FINALES) + '\n');
writeFileSync(new URL('./agente-finanzas-errores.json', import.meta.url), comprobar(errores) + '\n');
const finalesConsulta = new Set(['Estado general', 'Lista de trabajos', 'Un trabajo', 'Rutas y lo que falta', 'No entendí']);
const textoConsulta = comprobar(consultar, finalesConsulta);
if (/method['"]?\s*:\s*['"](POST|PUT|PATCH|DELETE)/.test(JSON.stringify(consultar.nodes))) throw new Error('la consulta solo puede leer');
writeFileSync(new URL('./agente-finanzas-consultar.json', import.meta.url), textoConsulta + '\n');
console.log(`principal: ${nodes.length} nodos; errores: ${errores.nodes.length}; consultar: ${consultar.nodes.length}; sin credenciales`);
