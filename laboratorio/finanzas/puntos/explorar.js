() => {
  // Describe la página sin sacar datos: una palabra solo se muestra si está en esta lista.
  const CONOCIDAS = new Set(`mi mis tu tus la el los las de del y en a por para con sin al o un una su sus
    cuenta cuentas actividad movimientos movimiento historial resumen detalle detalles estado saldo total totales millas milla puntos punto
    fecha fechas concepto descripcion tipo ruta origen destino vuelo vuelos tiquete tiquetes ticket reserva aerolinea aliado aliados socio
    acumulacion acumulaciones acumuladas acumula redencion redenciones redimidas canje canjes usa compra comprar transferir multiplica tarjeta credito hoteles hotel
    calificables elite nivel programa vencimiento expiracion expiran vencen mes meses ano anos periodo desde hasta
    enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre
    ver mas menos todo todos todas filtrar filtro buscar ordenar descargar exportar imprimir siguiente anterior pagina
    iniciar inicia sesion cerrar salir perfil ayuda centro promociones inicio menu espanol ingles colombia volver continuar solicitar pendientes
    account activity summary details balance miles date description type route flight flights booking earned redeemed transactions transaction
    view more less all filter search download export next previous month year from to sign in out log profile help home page`.split(/\s+/));
  const llano = t => t.normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase();
  const tapar = t => t.trim().replace(/\s+/g, ' ').split(' ').slice(0, 10).map(p => {
    const limpia = llano(p).replace(/[^a-z]/g, '');
    return limpia && !/\d/.test(p) && CONOCIDAS.has(limpia) ? p : '···';
  }).join(' ').replace(/(···\s?)+/g, '··· ').trim();
  const visible = e => e.getClientRects().length > 0;
  const unicos = l => [...new Set(l)].filter(t => t && t !== '···');

  const todos = [];
  (function recorrer(raiz) {
    for (const e of raiz.querySelectorAll('*')) { todos.push(e); if (e.shadowRoot) recorrer(e.shadowRoot); }
  })(document);
  const vistos = todos.filter(visible);

  // Una clase solo con letras y guiones es del diseño de la página; las demás no se muestran.
  const nombre = e => e.tagName.toLowerCase() + [...e.classList].filter(c => /^[a-z][a-z_-]{2,40}$/i.test(c)).slice(0, 3).map(c => '.' + c).join('');
  const camino = e => { const p = []; for (let x = e; x && x !== document.body && p.length < 5; x = x.parentElement) p.unshift(nombre(x)); return p.join(' > '); };
  const MES = '(ene|feb|mar|abr|may|jun|jul|ago|sep|oct|nov|dic|jan|apr|aug|dec)[a-z]*\\.?';
  const TIPOS = [
    ['fecha', new RegExp(`^(\\d{4}-\\d{2}-\\d{2}|\\d{1,2}[/.-]\\d{1,2}[/.-]\\d{2,4}|\\d{1,2}[\\s-]+(de )?${MES}[\\s,-]+(de )?\\d{4}|${MES}\\s+\\d{1,2},?\\s+\\d{4})$`, 'i')],
    ['ruta', /^[A-Z]{3}\s*(-|–|—|→|>|\/)\s*[A-Z]{3}$/], ['tiquete', /^\d{3}-?\d{10}$/],
    ['millas', /^[+\-−]?\s?\d{1,3}([.,]\d{3})*(\s*(millas|miles))?$/i]];
  const grupos = {};
  for (const e of vistos) {
    if (e.children.length) continue;
    const t = (e.textContent || '').trim();
    const tipo = TIPOS.find(([, r]) => r.test(t));
    if (!tipo) continue;
    const forma = tipo[0] === 'fecha' ? t.replace(/\d/g, '9').replace(/[a-záéíóú]/gi, 'a') : '';
    const clave = [tipo[0], camino(e), forma].join('|');
    (grupos[clave] ??= {tipo: tipo[0], donde: camino(e), forma, veces: 0}).veces++;
  }
  return {
    ruta: location.pathname.split('/').map(p => p && CONOCIDAS.has(llano(p)) ? p : p && '···').join('/'),
    titulos: unicos(vistos.filter(e => /^H[1-5]$/.test(e.tagName)).map(e => tapar(e.textContent))),
    tablas: vistos.filter(e => e.matches('table, [role=table], [role=grid]')).map(t => {
      const filas = [...t.querySelectorAll('tr, [role=row]')], primera = filas[0];
      return {donde: camino(t), filas: Math.max(0, filas.length - 1),
              columnas: primera ? [...primera.children].map(c => tapar(c.textContent) || '(vacía)') : []};
    }),
    datos: Object.values(grupos).sort((a, b) => b.veces - a.veces).slice(0, 40),
    cerrados: vistos.filter(e => e.getAttribute('aria-expanded') === 'false' && !e.closest('nav, header, footer')).length,
    botones: unicos(vistos.filter(e => e.matches('button, a[href], [role=button]') && !e.closest('footer')).map(e => tapar(e.textContent))),
  };
}
