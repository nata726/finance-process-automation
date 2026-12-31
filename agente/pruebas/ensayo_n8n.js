// Corre un flujo de n8n con un Drive y una hoja inventados. Solo entiende los nodos que usan los flujos de entrega.
// Entrada (JSON): { flujo, llega: {body, archivo?: {mimeType, contenido}}, drive: [...], hojas: {...}, sin_huella }. Salida: { respuesta, codigo, drive, hojas, pasos }.
const { createHash } = require('node:crypto');
const e = JSON.parse(require('node:fs').readFileSync(0, 'utf8'));
const nodos = Object.fromEntries(e.flujo.nodes.map((n) => [n.name, n]));
const salidas = {}, pasos = [], drive = e.drive || [], hojas = e.hojas || {};
let respuesta = null, codigo = null;
const $ = (nombre) => {
  if (!salidas[nombre]) throw new Error('no se ejecutó: ' + nombre);
  return { first: () => salidas[nombre][0], all: () => salidas[nombre] };
};
const valor = (v, item) => typeof v === 'string' && v.startsWith('=')
  ? v.slice(1).match(/^\{\{([\s\S]*)\}\}$/) && !v.slice(3).includes('{{') ? evaluar(v.slice(3, -2), item) : v.slice(1).replace(/\{\{([\s\S]*?)\}\}/g, (_, x) => evaluar(x, item)) : v;
const evaluar = (x, item) => new Function('$', '$json', `return (${x})`)($, item.json);
const buscar = (q) => {
  const nombre = /name = '([^']*)'/.exec(q), padre = /'([^']*)' in parents/.exec(q), carpeta = q.includes("mimeType = 'application/vnd.google-apps.folder'");
  return drive.filter((a) => (!nombre || a.name.toLowerCase() === nombre[1].toLowerCase()) && (!padre || a.parents.includes(padre[1])) && (!carpeta || a.mimeType.endsWith('.folder')));
};
const agregar = (a) => { const f = { id: `id-${drive.length + 1}`, ...a }; drive.push(f); return f; };
const correr = {
  code: (n, items) => new Function('$', '$input', n.parameters.jsCode)($, { all: () => items, first: () => items[0] }),
  googleDrive: (n, items) => {
    const p = n.parameters, i = items[0];
    if (p.operation === 'search') { const r = buscar(valor(p.queryString, i)).map((json) => ({ json })); return r.length ? r : [{ json: {} }]; }
    const padre = valor(p.folderId.value, i), name = valor(p.name, i);
    if (p.resource === 'folder') return [{ json: { id: agregar({ name, mimeType: 'application/vnd.google-apps.folder', parents: [padre] }).id } }];
    const b = i.binary[valor(p.inputDataFieldName, i)];
    return [{ json: { id: agregar({ name, mimeType: b.mimeType, parents: [padre], ...(e.sin_huella ? {} : { sha256Checksum: createHash('sha256').update(b.contenido).digest('hex') }) }).id } }];
  },
  googleSheets: (n, items) => items.map((i) => {
    const hoja = hojas[n.parameters.sheetName.value] ||= [], llave = n.parameters.columns.matchingColumns[0], esta = hoja.find((f) => f[llave] === i.json[llave]);
    esta ? Object.assign(esta, i.json) : hoja.push({ ...i.json });
    return { json: i.json };
  }),
  respondToWebhook: (n, items) => { respuesta = JSON.parse(valor(n.parameters.responseBody, items[0])); codigo = n.parameters.options.responseCode || 200; return items; },
};
const seguir = (nombre, items) => {
  const n = nodos[nombre], tipo = n.type.split('.').pop(), ramas = (e.flujo.connections[nombre] || { main: [] }).main;
  pasos.push(nombre);
  if (tipo === 'switch') {
    n.parameters.rules.values.forEach((r, k) => {
      const c = r.conditions.conditions[0], van = items.filter((i) => valor(c.leftValue, i) === c.rightValue);
      if (van.length) { salidas[nombre] = van; (ramas[k] || []).forEach((d) => seguir(d.node, van)); }
    });
    return;
  }
  salidas[nombre] = tipo === 'webhook' ? items : correr[tipo](n, items);
  (ramas[0] || []).forEach((d) => seguir(d.node, salidas[nombre]));
};
const inicio = e.flujo.nodes.find((n) => n.type.endsWith('.webhook')).name;
seguir(inicio, [{ json: { body: e.llega.body }, binary: e.llega.archivo ? { archivo: e.llega.archivo } : {} }]);
console.log(JSON.stringify({ respuesta, codigo, drive, hojas, pasos }));
