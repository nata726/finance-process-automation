// Arma los workflows de n8n que acompañan al agente. No llevan credenciales ni direcciones reales.
//   node armar.mjs    → agente-finanzas*.json, uno por workflow (también «Finanzas · Extractos PDF», la plantilla adaptada)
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

// Le cuenta al servicio lo que pasó (POST /eventos). Si falla, el flujo sigue: el supervisor lo nota igual.
const contar = (id, name, agente, cuerpo, x = 0, y = 0) => nodo(id, name, 'n8n-nodes-base.httpRequest', 4.2, x, y, {
  method: 'POST', url: `={{ ${agente} }}/eventos`, ...clave, sendBody: true, specifyBody: 'json',
  jsonBody: `={{ JSON.stringify(${cuerpo}) }}`, options: { timeout: 30000, response: { response: { neverError: true } } },
}, { onError: 'continueRegularOutput' });
const aviso = (estado, trabajo) => `{ tipo: 'notificacion', estado: '${estado}', nodo: $prevNode.name, workflow: $workflow.name, ejecucion: $execution.id, trabajo: ${trabajo}, hora: $now.toISO() }`;
// Cada correo que sale se cuenta: enviado (salida normal) o fallido (salida de error). Los que esperan una
// respuesta (sendAndWait) solo cuentan si fallan, porque su salida normal llega cuando la persona responde.
function contarAvisos(wf, agente, trabajo, [x, y], finales) {
  const envia = wf.nodes.filter((n) => n.type === 'n8n-nodes-base.gmail' && n.parameters.operation !== 'getAll');
  if (!envia.length) return;
  wf.nodes.push(contar('v1', 'Contar aviso enviado', agente, aviso('enviada', trabajo), x, y),
    contar('v2', 'Contar aviso fallido', agente, aviso('fallida', trabajo), x, y + 160));
  for (const n of envia) {
    n.onError = 'continueErrorOutput';
    const normal = wf.connections[n.name]?.main?.[0] ?? [];
    const exito = n.parameters.operation === 'sendAndWait' ? normal : [...normal, a('Contar aviso enviado')];
    // Si el aviso falla, un bucle (splitInBatches) sigue con el siguiente; nada se marca como visto.
    const bucle = normal.filter((s) => wf.nodes.find((m) => m.name === s.node)?.type === 'n8n-nodes-base.splitInBatches');
    wf.connections[n.name] = { main: [exito, [...bucle, a('Contar aviso fallido')]] };
  }
  finales.add('Contar aviso enviado');
  finales.add('Contar aviso fallido');
}

// Qué toca en esta vuelta. Siempre se lee el correo y la carpeta; las rutas diarias (millas, ERP y archivos)
// se agregan desde la hora diaria. La tabla entradas-vistas deja pasar la diaria una sola vez por día.
const queToca = `const c = $('Configuración').first().json;
const ahora = $now.setZone('America/Bogota');
const tareas = [{ json: { tarea: 'correo' } }, { json: { tarea: 'carpeta' } }];
if (ahora.hour >= Number(c.hora_diaria)) tareas.push({ json: { tarea: 'diaria', clave: 'diaria:' + ahora.toISODate() } });
return tareas;`;

// Separa lo que entró, sin IA. Un CSV o un PDF de un remitente permitido, o de la carpeta, es un extracto; un asunto
// de cancelación es un aviso; la vuelta diaria abre las tres rutas diarias; todo lo demás se aparta.
// Del aviso solo pasan cuatro campos, nunca el cuerpo.
const identificar = `const c = $('Configuración').first().json;
const permitidos = String(c.remitentes).split(',').map((r) => r.trim().toLowerCase()).filter(Boolean);
const deComprobantes = String(c.remitentes_comprobantes || '').split(',').map((r) => r.trim().toLowerCase()).filter(Boolean);
const salida = [];
for (const item of $input.all()) {
  const j = item.json;
  if (j.tarea === 'diaria') {
    for (const ruta of ['millas', 'erp', 'archivos']) salida.push({ json: { ruta, origen: 'horario', clave: j.clave } });
    continue;
  }
  if (!j.messageId && j.mimeType !== undefined) {
    const nombre = String(j.name || '');
    const extracto = /\\.(csv|pdf)$/i.test(nombre);
    salida.push({ json: { ruta: extracto ? 'extractos' : 'revisar', motivo: extracto ? '' : 'El archivo de Entrada no es un CSV ni un PDF.',
      origen: 'carpeta', clave: 'archivo:' + j.id, id: j.id, asunto: nombre.slice(0, 200) } });
    continue;
  }
  const remitente = j.from?.value?.[0] ?? {};
  const de = (remitente.address || '').toLowerCase();
  const asunto = String(j.subject || '');
  const adjuntos = Object.values(item.binary || {}).filter((b) => /\\.(csv|pdf)$/i.test(b.fileName || ''));
  let ruta = 'revisar';
  let motivo = '';
  if (deComprobantes.some((r) => de === r || de.endsWith('@' + r) || de.endsWith('.' + r))) ruta = 'comprobantes';
  else if (!permitidos.includes(de)) motivo = 'El remitente no está en la lista de permitidos.';
  else if (adjuntos.length > 1) motivo = 'El correo trae más de un extracto (CSV o PDF).';
  else if (adjuntos.length === 1) ruta = 'extractos';
  else if (/cancel/i.test(asunto)) ruta = 'cancelaciones';
  else motivo = 'No es un extracto ni un aviso de cancelación.';
  const uno = { json: { ruta, motivo, origen: 'correo', clave: 'correo:' + j.id, gmail_id: String(j.id || ''), remitente: de,
    mensaje_id: String(j.messageId || j.id || ''),
    aerolinea: String(remitente.name || de).slice(0, 80), fecha: String(j.date || '').slice(0, 10), asunto: asunto.slice(0, 200) } };
  if (ruta === 'extractos') uno.binary = { data: adjuntos[0] };
  if (ruta === 'comprobantes') uno.json.texto = String(j.text || '').slice(0, 20000);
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
      { id: 'p', name: 'remitentes_comprobantes', value: 'uber.com,lyftmail.com,lyft.com', type: 'string' },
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
    filters: { labelIds: [], q: `={{ 'label:' + ${CONF}.etiqueta + ' newer_than:2d from:(' + (${CONF}.remitentes + ',' + (${CONF}.remitentes_comprobantes || '')).split(',').map((r) => r.trim()).filter(Boolean).join(' OR ') + ')' }}` },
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
      regla('={{ $json.ruta === "archivos" }}', 'archivos', 'Archivos'),
      regla('={{ $json.ruta === "millas" }}', 'millas', 'Millas'),
      regla('={{ $json.ruta === "comprobantes" }}', 'comprobantes', 'Comprobantes'),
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

  // --- Comprobantes de pago y cobro: el servicio extrae y compara con el ERP; el importe no sale de ahí --
  nodo('p1', 'Enviar comprobante', 'n8n-nodes-base.httpRequest', 4.2, 0, 0, {
    method: 'POST', url: `={{ ${AGENTE} }}/comprobantes`, ...clave, sendBody: true, specifyBody: 'json',
    jsonBody: '={{ JSON.stringify({ mensaje_id: $json.gmail_id, remitente: $json.remitente, fecha: $json.fecha, texto: $json.texto }) }}',
    options: { timeout: tiempo, response: { response: { neverError: true } } },
  }, reintentos),

  // --- Lo que n8n le cuenta al servicio para que el agente supervise -------------------------------
  contar('x1', 'Contar entrada', AGENTE, "{ tipo: 'entrada', ruta: $('Identificar').item.json.ruta, remitente: $('Identificar').item.json.remitente || '', mensaje_id: $('Identificar').item.json.gmail_id || $('Identificar').item.json.clave, trabajo: $json.trabajo || '', estado: $json.estado || '', ejecucion: $execution.id, hora: $now.toISO() }"),
  contar('x2', 'Contar ejecución', AGENTE, "{ tipo: 'ejecucion', estado: 'inicio', workflow: $workflow.name, ejecucion: $execution.id, hora: $now.toISO() }"),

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
  // --- Millas: el agente de login. Trabajo largo: n8n pide, espera el aviso del agente y sigue. -------------
  // El agente avisa a la dirección de retorno de esta ejecución ($execution.resumeUrl) cuando hace falta
  // que la persona inicie sesión y cuando termina. La clave y el código los escribe la persona en la ventana.
  nodo('l1', 'Pedir revisión de millas', 'n8n-nodes-base.httpRequest', 4.2, 0, 0, {
    method: 'POST', url: `={{ ${AGENTE} }}/trabajos`, ...clave, sendBody: true, contentType: 'multipart-form-data',
    bodyParameters: { parameters: [
      { parameterType: 'formData', name: 'ruta', value: 'millas' },
      { parameterType: 'formData', name: 'programa', value: 'lifemiles' },
      { parameterType: 'formData', name: 'aviso_url', value: '={{ $execution.resumeUrl }}' },
    ] }, options: { timeout: tiempo, response: { response: { neverError: true } } },
  }, reintentos),
  nodo('l2', '¿Empezó?', 'n8n-nodes-base.if', 2.2, 0, 0, {
    conditions: siVerdadero('={{ $json.estado === "en_proceso" }}', 'empezo'), options: {},
  }),
  nodo('l3', 'Esperar al agente', 'n8n-nodes-base.wait', 1.1, 0, 0, {
    resume: 'webhook', httpMethod: 'POST', limitWaitTime: true, limitType: 'afterTimeInterval',
    resumeAmount: 2, resumeUnit: 'hours', options: {},
  }, { notes: 'Sigue cuando el agente avisa: falta la sesión o terminó. Máximo 2 horas.', notesInFlow: true }),
  nodo('l4', '¿Qué pidió el agente?', 'n8n-nodes-base.switch', 3.2, 0, 0, {
    rules: { values: [
      regla('={{ $json.body?.estado === "esperando_inicio_sesion" }}', 'sesion', 'Falta la sesión'),
    ] }, options: { fallbackOutput: 'extra', renameFallbackOutput: 'Terminó' },
  }),
  nodo('l5', 'Pedir iniciar sesión', 'n8n-nodes-base.gmail', 2.1, 0, 0, {
    operation: 'sendAndWait', sendTo: APRUEBA, subject: '=Millas: inicia sesión en LifeMiles',
    message: '={{ $json.body.mensaje }}\n\nEl agente ya entró con el acceso guardado y abre la actividad solo. ' +
      'Si LifeMiles pide un código de verificación, escríbelo en la ventana de Chrome del equipo donde corre el agente ' +
      'y pulsa Listo. Si no te pide nada, pulsa Listo. Si no respondes en una hora, el agente vuelve a mirar (hasta 3 veces).',
    approvalOptions: { values: { approvalType: 'single', approveLabel: 'Listo' } },
    options: { appendAttribution: false,
      limitWaitTime: { values: { limitType: 'afterTimeInterval', resumeAmount: 1, resumeUnit: 'hours' } } },
  }),
  nodo('l6', 'Avisar sesión lista', 'n8n-nodes-base.httpRequest', 4.2, 0, 0, {
    method: 'POST', url: `={{ ${AGENTE} }}/trabajos/{{ $json.body?.trabajo ?? $('Pedir revisión de millas').first().json.trabajo }}/sesion-lista`, ...clave,
    sendBody: true, specifyBody: 'json', jsonBody: '={{ JSON.stringify({ aviso_url: $execution.resumeUrl }) }}',
    options: { timeout: tiempo, response: { response: { neverError: true } } },
  }, reintentos),
  nodo('l7', 'Esperar al agente otra vez', 'n8n-nodes-base.wait', 1.1, 0, 0, {
    resume: 'webhook', httpMethod: 'POST', limitWaitTime: true, limitType: 'afterTimeInterval',
    resumeAmount: 2, resumeUnit: 'hours', options: {},
  }),
  nodo('l9', 'Pedir explicación al agente', 'n8n-nodes-base.httpRequest', 4.2, 0, 0, {
    method: 'POST', url: `={{ ${AGENTE} }}/agente/explicar`, ...clave, sendBody: true, specifyBody: 'json',
    jsonBody: "={{ JSON.stringify({ trabajo: $json.body?.trabajo ?? $('Pedir revisión de millas').first().json.trabajo, ruta: 'millas' }) }}",
    options: { timeout: 180000, response: { response: { neverError: true } } },
  }, { onError: 'continueRegularOutput', notes: 'El agente persistente explica el resultado y lo recuerda. Si no responde, el correo sale igual.', notesInFlow: true }),
  nodo('l8', 'Avisar el resultado de millas', 'n8n-nodes-base.gmail', 2.1, 0, 0, {
    sendTo: APRUEBA,
    subject: "=Millas: {{ ($('Pedir explicación al agente').isExecuted ? $('¿Qué pidió el agente?').item.json.body?.estado : ($json.body?.estado || $json.estado)) || 'sin respuesta' }}",
    emailType: 'text',
    message: "={{ $('Pedir explicación al agente').isExecuted && $json.explicacion ? 'Lo que explica el agente:\\n' + $json.explicacion + '\\n\\n' : '' }}" +
      "{{ (r => (r.mensaje || 'El agente no avisó en el plazo.') + ((r.resultados || []).length ? '\\n\\n' + r.resultados.map(x => x.resultado + ' · ' + x.vuelo + ' · ' + x.motivo).join('\\n') : ''))" +
      "($('Pedir explicación al agente').isExecuted ? ($('¿Qué pidió el agente?').item.json.body || {}) : ($json.body || $json)) }}",
    options: { appendAttribution: false },
  }, { onError: 'continueRegularOutput' }),

  // --- Lo que espera a una persona corre en su propio workflow, para no frenar las demás rutas ----------
  // En n8n, una espera (Wait o sendAndWait) pausa toda la ejecución. Por eso la aprobación de la copia y
  // la revisión de millas se lanzan sin esperarlas y viven en «Finanzas · Aprobar copia» y «Finanzas · Millas».
  nodo('p1', 'Datos para aprobar', 'n8n-nodes-base.set', 3.4, 0, 0, {
    includeOtherFields: true, assignments: { assignments: [
      { id: 'u', name: 'agente_url', value: `={{ ${AGENTE} }}`, type: 'string' },
      { id: 'c', name: 'aprueba', value: APRUEBA, type: 'string' },
    ] }, options: {},
  }),
  nodo('p2', 'Lanzar aprobación', 'n8n-nodes-base.executeWorkflow', 1.2, 0, 0, {
    source: 'database', mode: 'each', options: { waitForSubWorkflow: false },
    workflowId: { __rl: true, mode: 'id', value: 'CAMBIAR-POR-EL-ID-DE-APROBAR-COPIA', cachedResultName: 'Finanzas · Aprobar copia' },
  }, { notes: 'No espera: la aprobación sigue en su propio workflow.', notesInFlow: true }),
  nodo('p3', 'Datos para millas', 'n8n-nodes-base.set', 3.4, 0, 0, {
    includeOtherFields: true, assignments: { assignments: [
      { id: 'u', name: 'agente_url', value: `={{ ${AGENTE} }}`, type: 'string' },
      { id: 'c', name: 'aprueba', value: APRUEBA, type: 'string' },
    ] }, options: {},
  }),
  nodo('p4', 'Lanzar millas', 'n8n-nodes-base.executeWorkflow', 1.2, 0, 0, {
    source: 'database', mode: 'once', options: { waitForSubWorkflow: false },
    workflowId: { __rl: true, mode: 'id', value: 'CAMBIAR-POR-EL-ID-DE-MILLAS', cachedResultName: 'Finanzas · Millas' },
  }, { notes: 'No espera: el login y su espera siguen en su propio workflow.', notesInFlow: true }),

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
  'Datos para aprobar': [3360, 0], 'Lanzar aprobación': [3600, 0],
  'Datos para millas': [2160, 1400], 'Lanzar millas': [2400, 1400],
  'Pedir revisión de millas': [2160, 1400], '¿Empezó?': [2400, 1400], 'Esperar al agente': [2640, 1400],
  '¿Qué pidió el agente?': [2880, 1400], 'Pedir iniciar sesión': [3120, 1340], 'Avisar sesión lista': [3360, 1340],
  'Esperar al agente otra vez': [3600, 1340], 'Pedir explicación al agente': [3120, 1520], 'Avisar el resultado de millas': [3360, 1520],
  '¿Respondió el agente?': [3120, 1100], 'Anotar como visto': [3360, 1100],
  'Nota': [-80, 160],
  'Enviar comprobante': [2780, 580],
  'Contar entrada': [3760, 1100], 'Contar ejecución': [3760, 1260],
  'Contar aviso enviado': [4040, 1100], 'Contar aviso fallido': [4040, 1260],
};
// [nombre, x, y, ancho, alto, color, texto]
const FRANJAS = [
  ['1. Disparador', -80, 420, 460, 660, 7, 'Cada 15 minutos, o a mano para probar.'],
  ['2. Qué toca y lectura', 420, 420, 1640, 660, 7, 'Lee el correo y la carpeta, deja pasar solo lo nuevo y decide la ruta.'],
  ['3. Extractos', 2100, -120, 1700, 600, 5, 'El agente escribe la copia. La aprobación sigue aparte, en «Finanzas · Aprobar copia».'],
  ['4. Cancelaciones', 2100, 500, 560, 240, 4, 'Registra el aviso, sin el cuerpo del correo.'],
  ['5. Rutas diarias', 2100, 760, 800, 240, 6, 'ERP y archivos, una vez al día. Hoy: por habilitar.'],
  ['6. Revisar', 2100, 1020, 560, 240, 3, 'Lo que no se reconoce va a una persona.'],
  ['7. Marcar como visto', 3040, 1020, 560, 240, 2, 'Solo cuando el agente respondió; si no, se reintenta.'],
  ['8. Millas · agente de login', 2100, 1280, 600, 260, 1, 'Una vez al día. Sigue aparte, en «Finanzas · Millas».'],
  ['9. Comprobantes de pago', 2700, 500, 560, 240, 4, 'Uber, Lyft, pagos y cobros: el servicio los compara con el ERP.'],
  ['10. Cuenta al agente', 3680, 1020, 800, 400, 2, 'Cada entrada, ejecución y aviso queda en el servicio: el agente lo supervisa.'],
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
  'Configuración': { main: [[a('¿Qué toca ahora?'), a('Contar ejecución')]] },
  '¿Qué toca ahora?': { main: [[a('Qué leer')]] },
  'Qué leer': { main: [[a('Leer el correo')], [a('Leer la carpeta')], [a('¿Ya lo vimos?')]] },
  'Leer el correo': { main: [[a('¿Ya lo vimos?')]] },
  'Leer la carpeta': { main: [[a('¿Ya lo vimos?')]] },
  '¿Ya lo vimos?': { main: [[a('Identificar')]] },
  'Identificar': { main: [[a('Switch por ruta')]] },
  'Switch por ruta': { main: [[a('Uno por uno')], [a('Registrar el aviso')], [a('ERP · MCP (apagado)')],
    [a('Consultar la ruta')], [a('Datos para millas')], [a('Enviar comprobante')], [a('Avisar: revisar')]] },
  'Enviar comprobante': { main: [[a('¿Respondió el agente?')]] },
  'Datos para millas': { main: [[a('Lanzar millas')]] },
  'Uno por uno': { main: [[], [a('¿Ya trae el archivo?')]] },
  '¿Ya trae el archivo?': { main: [[a('Enviar al agente')], [a('Descargar archivo')]] },
  'Descargar archivo': { main: [[a('Enviar al agente')]] },
  'Enviar al agente': { main: [[a('¿Qué respondió?'), a('¿Respondió el agente?')]] },
  '¿Qué respondió?': { main: [[a('Datos para aprobar')], [a('Sin acción')], [a('Avisar')]] },
  'Datos para aprobar': { main: [[a('Lanzar aprobación')]] },
  'Lanzar aprobación': { main: [[a('Uno por uno')]] },
  'Sin acción': { main: [[a('Uno por uno')]] },
  'Avisar': { main: [[a('Uno por uno')]] },
  'Registrar el aviso': { main: [[a('Avisar el aviso'), a('¿Respondió el agente?')]] },
  'ERP · MCP (apagado)': { main: [[a('Consultar la ruta')]] },
  'Consultar la ruta': { main: [[a('Avisar la ruta'), a('¿Respondió el agente?')]] },
  'Avisar: revisar': { main: [[a('Anotar como visto'), a('Contar entrada')]] },
  '¿Respondió el agente?': { main: [[a('Anotar como visto'), a('Contar entrada')], []] },
};
// Los nodos donde termina un camino a propósito: un aviso final o el registro de lo visto.
const FINALES = new Set(['Anotar como visto', 'Avisar el aviso', 'Avisar la ruta', 'Lanzar millas', 'Nota',
  'Contar entrada', 'Contar ejecución']);

// --- Los dos workflows que esperan a una persona --------------------------------------------------
// Toman los mismos nodos de arriba. Lo que antes leían de «Configuración» o de «Enviar al agente» lo reciben
// ahora del flujo principal, en el ítem que entra por «Cuando lo pide el flujo».
const ENTRADA = "$('Cuando lo pide el flujo').first().json";
function separar(nombre, propios, posiciones, conexiones, finales, texto) {
  const movidos = propios.map((n) => nodes.splice(nodes.findIndex((x) => x.name === n), 1)[0]);
  const ajustados = JSON.parse(JSON.stringify(movidos)
    .replaceAll("$('Configuración').first().json", ENTRADA)
    .replaceAll("$('Enviar al agente').item.json", ENTRADA));
  for (const n of ajustados) n.position = posiciones[n.name];
  const wf = {
    name: nombre, active: false, settings: { executionOrder: 'v1', timezone: 'America/Bogota' },
    nodes: [
      nodo('s0', 'Cuando lo pide el flujo', 'n8n-nodes-base.executeWorkflowTrigger', 1.1, 0, 200, { inputSource: 'passthrough' },
        { notes: 'Lo llama «Finanzas · Flujo principal», sin esperar a que termine.', notesInFlow: true }),
      ...ajustados,
      nodo('s9', 'Nota', 'n8n-nodes-base.stickyNote', 1, -60, -160, { width: 1100, height: 140, color: 5, content: `## ${nombre}\n${texto}` }),
    ],
    connections: { 'Cuando lo pide el flujo': { main: [[a(propios[0])]] }, ...conexiones },
  };
  if (JSON.stringify(wf).includes("$('Configuración')") || JSON.stringify(wf).includes("$('Enviar al agente')"))
    throw new Error(`${nombre}: quedó una referencia al flujo principal`);
  return { wf, finales };
}
const aprobar = separar('Finanzas · Aprobar copia',
  ['Bajar la copia', 'Subir copia a Resultados', 'Pedir aprobación', 'Enviar la decisión', 'Avisar el resultado'],
  { 'Bajar la copia': [240, 200], 'Subir copia a Resultados': [480, 200], 'Pedir aprobación': [720, 200],
    'Enviar la decisión': [960, 200], 'Avisar el resultado': [1200, 200] },
  { 'Bajar la copia': { main: [[a('Subir copia a Resultados')]] },
    'Subir copia a Resultados': { main: [[a('Pedir aprobación')]] },
    'Pedir aprobación': { main: [[a('Enviar la decisión')]] },
    'Enviar la decisión': { main: [[a('Avisar el resultado')]] } },
  new Set(['Avisar el resultado', 'Nota']),
  'Sube la copia a Resultados, pide la aprobación por correo (48 horas) y le manda la decisión al agente. Corre aparte para no frenar el flujo principal.');
const millas = separar('Finanzas · Millas',
  ['Pedir revisión de millas', '¿Empezó?', 'Esperar al agente', '¿Qué pidió el agente?', 'Pedir iniciar sesión',
   'Avisar sesión lista', 'Esperar al agente otra vez', 'Pedir explicación al agente', 'Avisar el resultado de millas'],
  { 'Pedir revisión de millas': [240, 200], '¿Empezó?': [480, 200], 'Esperar al agente': [720, 200],
    '¿Qué pidió el agente?': [960, 200], 'Pedir iniciar sesión': [1200, 80], 'Avisar sesión lista': [1440, 80],
    'Esperar al agente otra vez': [1680, 80], 'Pedir explicación al agente': [1200, 340], 'Avisar el resultado de millas': [1440, 340] },
  { 'Pedir revisión de millas': { main: [[a('¿Empezó?')]] },
    '¿Empezó?': { main: [[a('Esperar al agente')], [a('Avisar el resultado de millas')]] },
    'Esperar al agente': { main: [[a('¿Qué pidió el agente?')]] },
    '¿Qué pidió el agente?': { main: [[a('Pedir iniciar sesión')], [a('Pedir explicación al agente')]] },
    'Pedir explicación al agente': { main: [[a('Avisar el resultado de millas')]] },
    'Pedir iniciar sesión': { main: [[a('Avisar sesión lista')]] },
    'Avisar sesión lista': { main: [[a('Esperar al agente otra vez')]] },
    'Esperar al agente otra vez': { main: [[a('¿Qué pidió el agente?')]] } },
  new Set(['Avisar el resultado de millas', 'Nota']),
  'El agente abre LifeMiles en el equipo. Si falta la sesión, pide por correo que la persona entre y pulse Listo, y espera. Al final avisa vuelo por vuelo.');

const principal = {
  name: 'Finanzas · Flujo principal', nodes, connections, active: false,
  settings: { executionOrder: 'v1', timezone: 'America/Bogota' },
};

contarAvisos(principal, AGENTE, "($('Enviar al agente').isExecuted ? $('Enviar al agente').first().json.trabajo || '' : '')",
  [4040, 1100], FINALES);
contarAvisos(aprobar.wf, `${ENTRADA}.agente_url`, `(${ENTRADA}.trabajo || '')`, [1440, 360], aprobar.finales);
contarAvisos(millas.wf, `${ENTRADA}.agente_url`, "($('Pedir revisión de millas').first().json.trabajo || '')",
  [1680, 340], millas.finales);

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
    nodo('e3', 'Configuración', 'n8n-nodes-base.set', 3.4, 240, 200, {
      includeOtherFields: true,
      assignments: { assignments: [
        { id: 'u', name: 'agente_url', value: 'https://CAMBIAR-POR-LA-DIRECCION-DEL-AGENTE', type: 'string' },
      ] }, options: {},
    }, { notes: 'La misma dirección del agente que en el flujo principal.', notesInFlow: true }),
    nodo('e4', 'Contar al agente', 'n8n-nodes-base.httpRequest', 4.2, 480, 200, {
      method: 'POST', url: `={{ $('Configuración').first().json.agente_url }}/eventos`, ...clave,
      sendBody: true, specifyBody: 'json',
      jsonBody: '={{ JSON.stringify({ workflow: $(\'Falló un workflow\').first().json.workflow?.name, ' +
        'ejecucion: String($(\'Falló un workflow\').first().json.execution?.id ?? \'\'), ' +
        'nodo: $(\'Falló un workflow\').first().json.execution?.lastNodeExecuted, ' +
        'mensaje: $(\'Falló un workflow\').first().json.execution?.error?.message, hora: $now.toISO() }) }}',
      options: { timeout: 30000, response: { response: { neverError: true } } },
    }, { onError: 'continueRegularOutput', notes: 'El agente persistente guarda el error para explicarlo y vigilar.', notesInFlow: true }),
  ],
  connections: {
    'Falló un workflow': { main: [[a('Avisar del error'), a('Configuración')]] },
    'Configuración': { main: [[a('Contar al agente')]] },
  },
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

// El agente sube sus archivos a Drive (por ejemplo, las millas en CSV y Excel). Un archivo por pedido.
// La misma Header Auth de la clave del servicio protege el webhook; la carpeta es Resultados.
const subir = {
  name: 'Finanzas · Subir a Drive', active: false,
  settings: { executionOrder: 'v1', timezone: 'America/Bogota' },
  nodes: [
    nodo('s1', 'Llega un archivo del agente', 'n8n-nodes-base.webhook', 2, 0, 0, {
      httpMethod: 'POST', path: 'finanzas-subir', authentication: 'headerAuth', responseMode: 'responseNode', options: {},
    }, { notes: 'Obligatorio: elegir la credencial Header Auth de la clave del agente.', notesInFlow: true }),
    nodo('s2', 'Guardar en Resultados', 'n8n-nodes-base.googleDrive', 3, 240, 0, {
      name: '={{ $binary[Object.keys($binary)[0]].fileName }}', inputDataFieldName: '={{ Object.keys($binary)[0] }}',
      driveId: { __rl: true, value: 'My Drive', mode: 'list' }, folderId: carpeta('Elegir la carpeta Resultados'), options: {},
    }, { notes: 'Obligatorio: elegir la carpeta Resultados.', notesInFlow: true }),
    nodo('s3', 'Responder con el enlace', 'n8n-nodes-base.respondToWebhook', 1.1, 480, 0, {
      respondWith: 'json', options: {},
      responseBody: '={{ JSON.stringify({ enlace: "https://drive.google.com/file/d/" + $json.id + "/view", id: $json.id }) }}',
    }),
    nodo('s4', 'Nota', 'n8n-nodes-base.stickyNote', 1, -60, -220, { width: 700, height: 180, color: 5,
      content: '## Finanzas · Subir a Drive\nEl agente manda un archivo (CSV o Excel) y queda en la carpeta Resultados. Responde con el enlace. Hay que publicarlo para que su dirección de producción funcione.' }),
  ],
  connections: {
    'Llega un archivo del agente': { main: [[a('Guardar en Resultados')]] },
    'Guardar en Resultados': { main: [[a('Responder con el enlace')]] },
  },
};

// Las órdenes del agente persistente: él decide y n8n ejecuta. Es el único workflow que se publica (webhook).
// leer_correo corre el flujo principal ya (no duplica: entradas-vistas y la huella); notificar y reenviar mandan
// por correo el resultado de un trabajo o el mensaje del supervisor.
const ORDEN = "$('Llega una orden').first().json.body";
const AGENTE_ORDENES = "$('Configuración').first().json.agente_url";
const ordenes = {
  name: 'Finanzas · Órdenes del agente', active: false,
  settings: { executionOrder: 'v1', timezone: 'America/Bogota' },
  nodes: [
    nodo('o1', 'Llega una orden', 'n8n-nodes-base.webhook', 2, 0, 200, {
      httpMethod: 'POST', path: 'finanzas-ordenes', authentication: 'headerAuth', responseMode: 'onReceived', options: {},
    }, { notes: 'Obligatorio: la credencial Header Auth de la clave del agente. Publicar para la dirección de producción.', notesInFlow: true }),
    nodo('o2', 'Configuración', 'n8n-nodes-base.set', 3.4, 240, 200, {
      includeOtherFields: true,
      assignments: { assignments: [
        { id: 'u', name: 'agente_url', value: 'https://CAMBIAR-POR-LA-DIRECCION-DEL-AGENTE', type: 'string' },
        { id: 'c', name: 'aprueba', value: 'CAMBIAR@correo-de-prueba', type: 'string' },
      ] }, options: {},
    }, { notes: 'La misma dirección del agente y el mismo correo que en el flujo principal.', notesInFlow: true }),
    nodo('o3', '¿Qué orden?', 'n8n-nodes-base.switch', 3.2, 480, 200, {
      rules: { values: [
        regla(`={{ ${ORDEN}.accion === "leer_correo" }}`, 'leer', 'Leer el correo'),
        regla(`={{ ["notificar", "reenviar"].includes(${ORDEN}.accion) }}`, 'avisar', 'Avisar'),
      ] }, options: { fallbackOutput: 'extra', renameFallbackOutput: 'No permitida' },
    }),
    nodo('o4', 'Leer el correo ahora', 'n8n-nodes-base.executeWorkflow', 1.2, 720, 60, {
      source: 'database', workflowId: { __rl: true, value: '', mode: 'list', cachedResultName: 'Elegir «Finanzas · Flujo principal»' },
      mode: 'once', options: { waitForSubWorkflow: false },
    }, { notes: 'Entra por «Cuando lo pide el asistente» del principal.', notesInFlow: true }),
    nodo('o5', '¿Hay trabajo?', 'n8n-nodes-base.if', 2.2, 720, 220, {
      conditions: siVerdadero(`={{ !!${ORDEN}.trabajo }}`, 'trabajo'), options: {},
    }),
    nodo('o6', 'Traer el trabajo', 'n8n-nodes-base.httpRequest', 4.2, 960, 160, {
      url: `={{ ${AGENTE_ORDENES} }}/trabajos/{{ ${ORDEN}.trabajo }}`, ...clave,
      options: { timeout: 30000, response: { response: { neverError: true } } },
    }, reintentos),
    nodo('o7', 'Enviar aviso', 'n8n-nodes-base.gmail', 2.1, 1200, 220, {
      sendTo: "={{ $('Configuración').first().json.aprueba }}",
      subject: `={{ ${ORDEN}.trabajo ? 'Finanzas: ' + ${ORDEN}.trabajo + ' · ' + ($json.estado || 'sin estado') : 'Finanzas: aviso del supervisor' }}`,
      emailType: 'text',
      message: `={{ ${ORDEN}.mensaje || (($json.mensaje || 'Sin mensaje.') + (($json.resultados || []).length ? '\n\n' + $json.resultados.map(x => x.resultado + ' · ' + x.vuelo + ' · ' + x.motivo).join('\n') : '')) }}`,
      options: { appendAttribution: false },
    }),
    nodo('o8', 'No permitida', 'n8n-nodes-base.noOp', 1, 720, 380, {}),
    nodo('o9', 'Nota', 'n8n-nodes-base.stickyNote', 1, -60, -40, { width: 1500, height: 180, color: 5,
      content: '## Finanzas · Órdenes del agente\nEl agente persistente orquesta: pide leer el correo ahora, avisar el resultado de un trabajo o reenviar un aviso que falló. Cada aviso se cuenta al servicio, enviado o fallido.' }),
  ],
  connections: {
    'Llega una orden': { main: [[a('Configuración')]] },
    'Configuración': { main: [[a('¿Qué orden?')]] },
    '¿Qué orden?': { main: [[a('Leer el correo ahora')], [a('¿Hay trabajo?')], [a('No permitida')]] },
    '¿Hay trabajo?': { main: [[a('Traer el trabajo')], [a('Enviar aviso')]] },
    'Traer el trabajo': { main: [[a('Enviar aviso')]] },
  },
};
const finalesOrdenes = new Set(['Leer el correo ahora', 'No permitida', 'Nota']);
contarAvisos(ordenes, AGENTE_ORDENES, `(${ORDEN}.trabajo || '')`, [1440, 220], finalesOrdenes);

// La plantilla pública «Extracto bancario PDF a Google Sheets con IA», adaptada para analizarla en n8n. Conserva su
// forma (Drive avisa, solo PDF, saltar lo procesado, uno por uno, descargar, leer, controlar, guardar y avisar), pero
// leer y controlar los saldos lo hace el servicio, en código y con pruebas. No se publica junto al Flujo principal:
// los dos leen la carpeta Entrada.
const PDF = "$('Uno por uno').first().json";
const AGENTE_PDF = "$('Configuración').first().json.agente_url";
const APRUEBA_PDF = "={{ $('Configuración').first().json.aprueba }}";
const notaPdf = (id, titulo, x, y, w, h, texto, color = 7) =>
  nodo(id, titulo, 'n8n-nodes-base.stickyNote', 1, x, y, { width: w, height: h, color, content: `## ${titulo}\n${texto}` });
const avisoPdf = (id, name, x, y, asunto, cuerpo) => nodo(id, name, 'n8n-nodes-base.gmail', 2.1, x, y, {
  sendTo: APRUEBA_PDF, subject: asunto, emailType: 'text', message: cuerpo, options: { appendAttribution: false },
});
const extractosPdf = {
  name: 'Finanzas · Extractos PDF', active: false,
  settings: { executionOrder: 'v1', timezone: 'America/Bogota' },
  nodes: [
    nodo('x1', 'PDF nuevo en Entrada', 'n8n-nodes-base.googleDriveTrigger', 1, 0, 0, {
      pollTimes: { item: [{ mode: 'everyMinute' }] }, triggerOn: 'specificFolder',
      folderToWatch: carpeta('Elegir la carpeta Entrada'), event: 'fileCreated', options: {},
    }, { notes: 'Como la plantilla: Drive avisa cada archivo nuevo de la carpeta.', notesInFlow: true }),
    nodo('x2', 'Probar a mano', 'n8n-nodes-base.manualTrigger', 1, 0, 240, {}),
    nodo('x3', 'Buscar PDF en Entrada', 'n8n-nodes-base.googleDrive', 3, 220, 240, {
      resource: 'fileFolder', searchMethod: 'query', returnAll: true,
      queryString: "=mimeType = 'application/pdf' and trashed = false and createdTime > '{{ $now.toUTC().minus({ days: 2 }).toISO() }}'",
      filter: { folderId: carpeta('Elegir la carpeta Entrada'), whatToSearch: 'files' }, options: { fields: ['*'] },
    }, { notes: 'Para probar sin esperar a Drive: los PDF de los últimos dos días.', notesInFlow: true }),
    nodo('x4', 'Configuración', 'n8n-nodes-base.set', 3.4, 440, 100, {
      includeOtherFields: true,
      assignments: { assignments: [
        { id: 'u', name: 'agente_url', value: 'https://CAMBIAR-POR-LA-DIRECCION-DEL-AGENTE', type: 'string' },
        { id: 'c', name: 'aprueba', value: 'CAMBIAR@correo-de-prueba', type: 'string' },
      ] }, options: {},
    }, { notes: 'La misma dirección del servicio y el mismo correo que en el Flujo principal.', notesInFlow: true }),
    nodo('x5', '¿Es PDF?', 'n8n-nodes-base.if', 2.2, 660, 100, {
      conditions: siVerdadero("={{ $json.mimeType === 'application/pdf' || /\\.pdf$/i.test($json.name || '') }}", 'pdf'), options: {},
    }),
    nodo('x6', '¿Ya lo vimos?', 'n8n-nodes-base.dataTable', 1, 880, 100, {
      resource: 'row', operation: 'rowNotExists', dataTableId: tabla, matchType: 'allConditions',
      filters: { conditions: [{ keyName: 'clave', condition: 'eq', keyValue: "={{ 'archivo:' + $json.id }}" }] },
    }, { notes: 'En la plantilla eran las filas de la hoja; aquí, la tabla entradas-vistas.', notesInFlow: true }),
    nodo('x7', 'Uno por uno', 'n8n-nodes-base.splitInBatches', 3, 1100, 100, { batchSize: 1, options: {} }),
    nodo('x8', 'Descargar PDF', 'n8n-nodes-base.googleDrive', 3, 1320, 100, {
      operation: 'download', fileId: { __rl: true, value: '={{ $json.id }}', mode: 'id' }, options: {},
    }),
    nodo('x9', 'Enviar al servicio', 'n8n-nodes-base.httpRequest', 4.2, 1540, 100, {
      method: 'POST', url: `={{ ${AGENTE_PDF} }}/trabajos`, ...clave, sendBody: true, contentType: 'multipart-form-data',
      bodyParameters: { parameters: [
        { parameterType: 'formData', name: 'ruta', value: 'movimientos' },
        { parameterType: 'formBinaryData', name: 'archivo', inputDataFieldName: 'data' },
      ] }, options: { timeout: tiempo, response: { response: { neverError: true } } },
    }, { ...reintentos, notes: 'Reemplaza a «extraer texto», «partir», el modelo y el nodo Code de la plantilla.', notesInFlow: true }),
    nodo('x10', '¿Respondió el servicio?', 'n8n-nodes-base.if', 2.2, 1760, 100, {
      conditions: siVerdadero('={{ !!$json.estado && $json.estado !== "espera_turno" }}', 'respondio'), options: {},
    }, { notes: 'Si no respondió o pidió esperar turno, no se anota: la próxima vuelta lo intenta otra vez.', notesInFlow: true }),
    nodo('x11', '¿Qué respondió?', 'n8n-nodes-base.switch', 3.2, 1980, 100, {
      rules: { values: [
        regla('={{ $json.estado === "esperando_aprobacion" }}', 'aprobar', 'Cuadra: aprobar'),
        regla('={{ $json.estado === "formato_desconocido" }}', 'modelo', 'Banco sin reglas'),
      ] }, options: { fallbackOutput: 'extra', renameFallbackOutput: 'No cuadra u otro' },
    }),
    nodo('x12', 'Datos para aprobar', 'n8n-nodes-base.set', 3.4, 2200, -80, {
      includeOtherFields: true, assignments: { assignments: [
        { id: 'u', name: 'agente_url', value: `={{ ${AGENTE_PDF} }}`, type: 'string' },
        { id: 'c', name: 'aprueba', value: APRUEBA_PDF, type: 'string' },
      ] }, options: {},
    }),
    nodo('x13', 'Lanzar aprobación', 'n8n-nodes-base.executeWorkflow', 1.2, 2420, -80, {
      source: 'database', mode: 'each', options: { waitForSubWorkflow: false },
      workflowId: { __rl: true, mode: 'id', value: 'CAMBIAR-POR-EL-ID-DE-APROBAR-COPIA', cachedResultName: 'Finanzas · Aprobar copia' },
    }, { notes: 'La misma aprobación que un CSV: copia a Resultados y correo para aprobar.', notesInFlow: true }),
    avisoPdf('x14', 'Avisar: banco sin reglas', 2200, 100, `=Extracto PDF sin reglas: {{ ${PDF}.name }}`,
      '={{ $json.mensaje }}\n\nTrabajo {{ $json.trabajo }}. En el chat del agente: «lee el extracto {{ $json.trabajo }} con el modelo». Pide permiso.'),
    avisoPdf('x15', 'Avisar el control', 2200, 280, `=Extracto PDF {{ ${PDF}.name }}: {{ $json.estado }}`,
      '={{ $json.mensaje || $json.error || "El servicio no respondió." }}{{ $json.extracto_pdf && $json.extracto_pdf.motivo ? "\\n\\nMotivo: " + $json.extracto_pdf.motivo : "" }}'),
    nodo('x16', 'Anotar como visto', 'n8n-nodes-base.dataTable', 1, 2640, 100, {
      resource: 'row', operation: 'upsert', dataTableId: tabla, matchType: 'allConditions',
      filters: { conditions: [{ keyName: 'clave', condition: 'eq', keyValue: `={{ 'archivo:' + ${PDF}.id }}` }] },
      columns: { mappingMode: 'defineBelow', value: { clave: `={{ 'archivo:' + ${PDF}.id }}`, ruta: 'extractos',
        visto: '={{ $now.toISO() }}' }, matchingColumns: [], schema: [] },
    }, { onError: 'continueRegularOutput' }),
    notaPdf('xn0', 'Finanzas · Extractos PDF (plantilla adaptada)', -60, -500, 2920, 170,
      'Versión de la plantilla «Extracto bancario PDF a Google Sheets con IA» con la lógica del proyecto: **n8n trae el PDF y el servicio lo lee y controla los saldos en código.** ' +
      'Es para analizarla y compararla: no se publica junto al Flujo principal, que ya lee la carpeta Entrada y acepta PDF. ' +
      'Errores: en Ajustes, elegir «Finanzas · Errores del agente» (la plantilla traía su propio Error Trigger).', 5),
    notaPdf('xn1', '1. Entrada', -60, -300, 1140, 880,
      '**Plantilla:** Drive avisa un archivo nuevo, deja pasar solo los PDF y lee las filas de la hoja para saltar los ya procesados.\n' +
      '**Aquí:** igual, pero lo ya visto está en la tabla entradas-vistas, la misma del Flujo principal, no en una hoja.'),
    notaPdf('xn2', '2. Uno por uno', 1080, -300, 440, 880,
      '**Plantilla:** un archivo a la vez y lo descarga.\n**Aquí:** igual. Un PDF que falla no frena a los demás.'),
    notaPdf('xn3', '3. Leer y controlar', 1520, -300, 440, 880,
      '**Plantilla:** extrae el texto, lo parte en trozos de 6000 caracteres, Gemini (plan gratuito) devuelve JSON y un nodo Code une los trozos y controla los saldos.\n' +
      '**Aquí:** todo eso lo hace el servicio, con pruebas: reglas fijas por banco, el modelo de pago solo si el banco no tiene reglas y con permiso, y el mismo control de saldos. n8n no ve importes.'),
    notaPdf('xn4', '4. Resultado', 1960, -300, 900, 880,
      '**Plantilla:** agrega las filas a Google Sheets con la columna Control (OK, DIFERENCIA, SIN SALDO, ERROR) y avisa por correo.\n' +
      '**Aquí:** si cuadra, copia de Excel y aprobación del Project Manager; si no, un aviso con la fila y el motivo; si el banco no tiene reglas, un aviso para leerlo con el modelo desde el agente.'),
  ],
  connections: {
    'PDF nuevo en Entrada': { main: [[a('Configuración')]] },
    'Probar a mano': { main: [[a('Buscar PDF en Entrada')]] },
    'Buscar PDF en Entrada': { main: [[a('Configuración')]] },
    'Configuración': { main: [[a('¿Es PDF?')]] },
    '¿Es PDF?': { main: [[a('¿Ya lo vimos?')], []] },
    '¿Ya lo vimos?': { main: [[a('Uno por uno')]] },
    'Uno por uno': { main: [[], [a('Descargar PDF')]] },
    'Descargar PDF': { main: [[a('Enviar al servicio')]] },
    'Enviar al servicio': { main: [[a('¿Respondió el servicio?')]] },
    '¿Respondió el servicio?': { main: [[a('¿Qué respondió?')], [a('Uno por uno')]] },
    '¿Qué respondió?': { main: [[a('Datos para aprobar')], [a('Avisar: banco sin reglas')], [a('Avisar el control')]] },
    'Datos para aprobar': { main: [[a('Lanzar aprobación')]] },
    'Lanzar aprobación': { main: [[a('Anotar como visto')]] },
    'Avisar: banco sin reglas': { main: [[a('Anotar como visto')]] },
    'Avisar el control': { main: [[a('Anotar como visto')]] },
    'Anotar como visto': { main: [[a('Uno por uno')]] },
  },
};
const finalesPdf = new Set();
contarAvisos(extractosPdf, AGENTE_PDF, `(${PDF}.trabajo || '')`, [2420, 280], finalesPdf);
// Los avisos fallidos también vuelven al bucle, para que un correo que no sale no frene los demás PDF.
for (const n of ['Avisar: banco sin reglas', 'Avisar el control']) extractosPdf.connections[n].main[1].push(a('Uno por uno'));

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
  const esEntrada = (n) => n.type.toLowerCase().includes('trigger') || n.type === 'n8n-nodes-base.webhook';
  const sueltos = wf.nodes.filter((n) => !esNota(n) && !esEntrada(n) && !destinos.has(n.name));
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
writeFileSync(new URL('./agente-finanzas-errores.json', import.meta.url), comprobar(errores, new Set(['Contar al agente'])) + '\n');
writeFileSync(new URL('./agente-finanzas-aprobar.json', import.meta.url), comprobar(aprobar.wf, aprobar.finales) + '\n');
writeFileSync(new URL('./agente-finanzas-millas.json', import.meta.url), comprobar(millas.wf, millas.finales) + '\n');
writeFileSync(new URL('./agente-finanzas-subir.json', import.meta.url), comprobar(subir, new Set(['Responder con el enlace'])) + '\n');
writeFileSync(new URL('./agente-finanzas-ordenes.json', import.meta.url), comprobar(ordenes, finalesOrdenes) + '\n');
writeFileSync(new URL('./agente-finanzas-extractos-pdf.json', import.meta.url), comprobar(extractosPdf, finalesPdf) + '\n');
const finalesConsulta = new Set(['Estado general', 'Lista de trabajos', 'Un trabajo', 'Rutas y lo que falta', 'No entendí']);
const textoConsulta = comprobar(consultar, finalesConsulta);
if (/method['"]?\s*:\s*['"](POST|PUT|PATCH|DELETE)/.test(JSON.stringify(consultar.nodes))) throw new Error('la consulta solo puede leer');
writeFileSync(new URL('./agente-finanzas-consultar.json', import.meta.url), textoConsulta + '\n');
console.log(`órdenes: ${ordenes.nodes.length}; principal: ${nodes.length}; errores: ${errores.nodes.length}; consultar: ${consultar.nodes.length}; aprobar: ${aprobar.wf.nodes.length}; millas: ${millas.wf.nodes.length}; subir: ${subir.nodes.length}; extractos PDF: ${extractosPdf.nodes.length}; sin credenciales`);
