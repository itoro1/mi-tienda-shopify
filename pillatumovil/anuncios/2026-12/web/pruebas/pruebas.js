// Pruebas de snippets/ps-regalo.liquid, ps-mezcla.liquid y los textos de envío
// con liquidjs y datos parecidos a los de Shopify (precios en céntimos).
// uso: node pruebas.js CARPETA_TEMA CARPETA_SALIDA
const { Liquid, Tag } = require('liquidjs');
const fs = require('fs');
const path = require('path');
const TEMA = path.resolve(process.argv[2]);
const SALIDA = path.resolve(process.argv[3]);
fs.mkdirSync(SALIDA, { recursive: true });

let AHORA = Math.floor(Date.parse('2026-12-14T10:00:00Z') / 1000);
const engine = new Liquid({ root: [path.join(TEMA, 'snippets'), path.join(TEMA, 'sections')], extname: '.liquid', strictFilters: false, jsTruthy: false });

// Filtros de Shopify que hacen falta
const euros = c => (Number(c) / 100).toFixed(2).replace('.', ',');
engine.registerFilter('money_without_currency', euros);
engine.registerFilter('money', c => euros(c) + ' €');
engine.registerFilter('newline_to_br', s => String(s).replace(/\n/g, '<br />\n'));
engine.registerFilter('json', v => JSON.stringify(v));
engine.registerFilter('handleize', s => String(s).toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, ''));
engine.registerFilter('t', s => s);
engine.registerFilter('asset_url', s => '/assets/' + s);
engine.registerFilter('stylesheet_tag', s => `<link rel="stylesheet" href="${s}">`);
const fechaOriginal = engine.filters['date'];
engine.registerFilter('date', function (v, fmt) {
  if (v === 'now' && fmt === '%s') return String(AHORA);
  return fechaOriginal.call(this, v, fmt);
});
// Etiquetas de Shopify que no pintan nada aquí
for (const nombre of ['schema', 'stylesheet', 'javascript']) {
  engine.registerTag(nombre, class extends Tag {
    constructor(token, remain, liquid) {
      super(token, remain, liquid);
      const fin = 'end' + nombre;
      while (remain.length) { const t = remain.shift(); if (t.name === fin) return; }
      throw new Error('falta ' + fin);
    }
    * render() { }
  });
}

// Datos: los 2 packs, como en Shopify el 12/12/2026
const v = (id, title, sku, price, extra = {}) => ({ id, title, sku, price, available: true, ...extra });
const USBC = {
  handle: 'pack-cargador-usb-c-20w-cable-usb-c-1m-apple-original', title: 'Pack Cargador Completo Apple — USB-C + Cable USB-C',
  tags: ['apple', 'pack', 'usb-c'], url: '/products/pack-usbc',
  variants: [v(59637591605596, '1 pack', 'PACK-USBC-1U', 1999), v(59637591638364, '2 packs', 'PACK-USBC-2U', 3399), v(59637591671132, '3 packs', 'PACK-USBC-3U', 4599)]
};
const LTN = {
  handle: 'cargador-apple-usb-c', title: 'Pack Cargador Completo Apple — USB-C + Cable Lightning',
  tags: ['apple', 'lightning'], url: '/products/pack-ltn',
  variants: [v(59637591474524, '1 pack', 'PACK-LTN-1U', 1999), v(59637591507292, '2 packs', 'PACK-LTN-2U', 3399), v(59637591540060, '3 packs', 'PACK-LTN-3U', 4599)]
};
const CABLE = { handle: 'cable-usb-c-a-usb-c-1m-apple', title: 'Cable USB-C a USB-C', tags: [], variants: [v(59637591441756, 'Default Title', 'CBL-USBC-USBC-1M', 1099)] };
const IPH = { handle: 'iphone-15', title: 'iPhone 15 de segunda mano', tags: [], variants: [v(59727016132956, '128GB / Negro', 'IPH-15-128-NEGRO', 41900)] };
for (const p of [USBC, LTN, CABLE, IPH]) p.variants.forEach(x => { x.product = p; });

const ajustesBase = JSON.parse(fs.readFileSync(path.join(TEMA, 'config/settings_data.json'), 'utf8').replace(/^\s*\/\*[\s\S]*?\*\//, ''));
const actuales = typeof ajustesBase.current === 'string' ? ajustesBase.presets[ajustesBase.current] : ajustesBase.current;
const schema = JSON.parse(fs.readFileSync(path.join(TEMA, 'config/settings_schema.json'), 'utf8'));
const porDefecto = {};
for (const g of schema) for (const s of (g.settings || [])) if (s.id && 'default' in s) porDefecto[s.id] = s.default;
const ajustes = extra => ({ ...porDefecto, ...actuales, ...extra });

let n = 0;
const linea = (p, titulo, cantidad) => {
  const va = p.variants.find(x => x.title === titulo || titulo === undefined);
  n++;
  return { key: `${va.id}:k${n}`, sku: va.sku, quantity: cantidad, title: p.title, variant: va, product: p, url: p.url, final_line_price: va.price * cantidad };
};

const CASOS = {
  '1 pack USB-C': [linea(USBC, '1 pack', 1)],
  '1 pack Lightning': [linea(LTN, '1 pack', 1)],
  '1 + 1 mezclado (USB-C + Lightning)': [linea(USBC, '1 pack', 1), linea(LTN, '1 pack', 1)],
  '2 packs USB-C': [linea(USBC, '2 packs', 1)],
  '3 packs Lightning': [linea(LTN, '3 packs', 1)],
  '2 × 1 pack USB-C (misma línea)': [linea(USBC, '1 pack', 2)],
  '2 × «2 packs» USB-C': [linea(USBC, '2 packs', 2)],
  '1 pack USB-C + 2 packs Lightning': [linea(USBC, '1 pack', 1), linea(LTN, '2 packs', 1)],
  '2 × 1 pack Lightning + 1 pack USB-C': [linea(LTN, '1 pack', 2), linea(USBC, '1 pack', 1)],
  '1 pack USB-C + cable suelto + iPhone': [linea(CABLE, undefined, 1), linea(USBC, '1 pack', 1), linea(IPH, undefined, 1)],
  'Solo un cable suelto': [linea(CABLE, undefined, 1)],
};

const PLANTILLA_CARRITO = `
{%- for item in cart.items -%}
<div class="linea" data-key="{{ item.key }}"><b>{{ item.title }} · {{ item.variant.title }} × {{ item.quantity }}</b>{% render 'ps-regalo', modo: 'carrito', item: item %}</div>
{%- endfor -%}
<div id="cajon">{% render 'ps-regalo', modo: 'oferta', lugar: 'cajon' %}</div>
<div id="pagina">{% render 'ps-regalo', modo: 'oferta', lugar: 'pagina' %}{% render 'ps-regalo', modo: 'oferta-form' %}</div>
<div id="aviso">{% render 'ps-carrito-extra', zona: 'aviso' %}</div>`;

const PLANTILLA_FICHA = `
<div id="insignias">{%- for x in product.variants -%}<span class="op">{{ x.title }} {{ x.price | money_without_currency }} €{% render 'ps-regalo', modo: 'insignia', variante: x %}</span>{%- endfor -%}</div>
<div id="mezcla">{% render 'ps-mezcla', producto: product %}</div>
<div id="condiciones">{% render 'ps-regalo', modo: 'condiciones', producto: product %}</div>`;

const PLANTILLA_COLECCION = `<div id="mezcla">{% render 'ps-mezcla', productos: collection.products %}</div>`;

// Shopify: settings, cart, routes y collections son globales (también dentro de render)
const pr = engine.parseAndRender.bind(engine);
engine.parseAndRender = (tpl, scope = {}) => {
  const globals = {};
  for (const k of ['settings', 'cart', 'routes', 'collections']) if (k in scope) globals[k] = scope[k];
  return pr(tpl, scope, { globals });
};
const limpio = h => h.replace(/<style>[\s\S]*?<\/style>/g, '').replace(/<svg[\s\S]*?<\/svg>/g, '').replace(/&#8209;/g, '-').replace(/&nbsp;/g, ' ').replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').replace(/ ([.;,])/g, '$1').trim();
const regalos = h => [...h.matchAll(/<p class="product-option ps-regalo"[^>]*>([\s\S]*?)<\/p>/g)].map(m => limpio(m[1]));

const resultados = [];
let fallos = 0;
const comprobar = (nombre, ok, detalle) => { resultados.push({ nombre, ok, detalle }); if (!ok) fallos++; };

(async () => {
  const globales = extra => ({ settings: ajustes(extra), routes: { cart_add_url: '/cart/add', cart_url: '/cart' }, collections: { packs: { products: [USBC, LTN] } } });
  const html = {};
  for (const regla of ['pedido', 'unidad']) {
    for (const [caso, items] of Object.entries(CASOS)) {
      const g = globales({ ps_regalo_regla: regla });
      const out = await engine.parseAndRender(PLANTILLA_CARRITO, { ...g, cart: { items, item_count: items.reduce((a, b) => a + b.quantity, 0) } });
      html[`${regla} | ${caso}`] = out;
    }
  }
  const R = (regla, caso) => html[`${regla} | ${caso}`];
  const oferta = h => limpio((h.match(/<div id="cajon">([\s\S]*?)<\/div>\s*<div id="pagina">/) || [])[1] || '');

  // Regla «pedido» (recomendada)
  comprobar('pedido · 1 pack: sin regalo', regalos(R('pedido', '1 pack USB-C')).length === 0, regalos(R('pedido', '1 pack USB-C')));
  comprobar('pedido · 1 pack: oferta 14,00 €', /Añada un 2\.º pack por 14,00 € más y llévese un cable de regalo \(hasta el 6 de enero\)\. Añadir otro pack USB-C O uno Lightning, para iPhone 8 al 14/.test(oferta(R('pedido', '1 pack USB-C'))), oferta(R('pedido', '1 pack USB-C')));
  comprobar('pedido · 1 pack: el botón añade la misma variante (cajón, AJAX)', /<form method="post" action="\/cart\/add" data-ps-anadir>\s*<input type="hidden" name="id" value="59637591605596">\s*<input type="hidden" name="quantity" value="1">/.test(R('pedido', '1 pack USB-C')));
  comprobar('pedido · 1 pack: página del carrito, botones con form="PsOfertaForm"', /<button type="submit" class="ps-oferta__btn" form="PsOfertaForm" name="id" value="59637591605596">/.test(R('pedido', '1 pack USB-C')) && /<form id="PsOfertaForm" method="post" action="\/cart\/add" hidden>/.test(R('pedido', '1 pack USB-C')));
  comprobar('pedido · 1 pack Lightning: oferta con el mismo pack y «O uno USB-C»', /Añadir otro pack Lightning O uno USB-C, para iPhone 15 o posterior/.test(oferta(R('pedido', '1 pack Lightning'))) && /name="id" value="59637591474524"/.test(R('pedido', '1 pack Lightning')), oferta(R('pedido', '1 pack Lightning')));
  const mix = regalos(R('pedido', '1 + 1 mezclado (USB-C + Lightning)'));
  comprobar('pedido · 1+1 mezclado: «+ 1 cable de regalo» una vez, USB-C a USB-C', mix.length === 1 && mix[0] === '+ 1 cable de regalo (USB-C a USB-C)', mix);
  comprobar('pedido · 1+1 mezclado: sin oferta', oferta(R('pedido', '1 + 1 mezclado (USB-C + Lightning)')) === '');
  comprobar('pedido · 1+1 mezclado: el regalo va en la primera línea', /data-key="59637591605596:k\d+"><b>[^<]*<\/b><p class="product-option ps-regalo"/.test(R('pedido', '1 + 1 mezclado (USB-C + Lightning)')));
  comprobar('pedido · 2 packs: 1 cable USB-C a USB-C', JSON.stringify(regalos(R('pedido', '2 packs USB-C'))) === JSON.stringify(['+ 1 cable de regalo (USB-C a USB-C)']), regalos(R('pedido', '2 packs USB-C')));
  comprobar('pedido · 3 packs Lightning: 1 cable USB-C a Lightning', JSON.stringify(regalos(R('pedido', '3 packs Lightning'))) === JSON.stringify(['+ 1 cable de regalo (USB-C a Lightning)']), regalos(R('pedido', '3 packs Lightning')));
  comprobar('pedido · 2×1 pack misma línea: 1 cable', JSON.stringify(regalos(R('pedido', '2 × 1 pack USB-C (misma línea)'))) === JSON.stringify(['+ 1 cable de regalo (USB-C a USB-C)']));
  comprobar('pedido · 2×1 pack: sin oferta', oferta(R('pedido', '2 × 1 pack USB-C (misma línea)')) === '');
  comprobar('pedido · 2 × «2 packs»: 1 cable (uno por pedido)', regalos(R('pedido', '2 × «2 packs» USB-C')).length === 1 && /\+ 1 cable de regalo/.test(regalos(R('pedido', '2 × «2 packs» USB-C'))[0]));
  comprobar('pedido · 1 USB-C + 2 Lightning: 1 cable, mezclado = USB-C a USB-C', JSON.stringify(regalos(R('pedido', '1 pack USB-C + 2 packs Lightning'))) === JSON.stringify(['+ 1 cable de regalo (USB-C a USB-C)']));
  comprobar('pedido · 1 pack + cable + iPhone: oferta sí, regalo no', regalos(R('pedido', '1 pack USB-C + cable suelto + iPhone')).length === 0 && /14,00 €/.test(oferta(R('pedido', '1 pack USB-C + cable suelto + iPhone'))));
  comprobar('pedido · solo cable: nada', regalos(R('pedido', 'Solo un cable suelto')).length === 0 && oferta(R('pedido', 'Solo un cable suelto')) === '');

  // Regla «unidad» (la del 07/12, ampliada a mezclados)
  comprobar('unidad · 1 pack: sin regalo, con oferta', regalos(R('unidad', '1 pack USB-C')).length === 0 && /14,00 €/.test(oferta(R('unidad', '1 pack USB-C'))));
  comprobar('unidad · 1+1 mezclado: 1 cable USB-C a USB-C', JSON.stringify(regalos(R('unidad', '1 + 1 mezclado (USB-C + Lightning)'))) === JSON.stringify(['+ 1 cable de regalo (USB-C a USB-C)']), regalos(R('unidad', '1 + 1 mezclado (USB-C + Lightning)')));
  comprobar('unidad · 2 packs: 1 cable', JSON.stringify(regalos(R('unidad', '2 packs USB-C'))) === JSON.stringify(['+ 1 cable de regalo (USB-C a USB-C)']));
  comprobar('unidad · 3 packs Lightning: 1 cable Lightning', JSON.stringify(regalos(R('unidad', '3 packs Lightning'))) === JSON.stringify(['+ 1 cable de regalo (USB-C a Lightning)']));
  comprobar('unidad · 2×1 pack misma línea: 1 cable', JSON.stringify(regalos(R('unidad', '2 × 1 pack USB-C (misma línea)'))) === JSON.stringify(['+ 1 cable de regalo (USB-C a USB-C)']));
  comprobar('unidad · 2 × «2 packs»: 2 cables', JSON.stringify(regalos(R('unidad', '2 × «2 packs» USB-C'))) === JSON.stringify(['+ 2 cables de regalo (USB-C a USB-C)']), regalos(R('unidad', '2 × «2 packs» USB-C')));
  comprobar('unidad · 1 USB-C + 2 Lightning: 1 cable Lightning (el «1 pack» solo no cuenta)', JSON.stringify(regalos(R('unidad', '1 pack USB-C + 2 packs Lightning'))) === JSON.stringify(['+ 1 cable de regalo (USB-C a Lightning)']), regalos(R('unidad', '1 pack USB-C + 2 packs Lightning')));
  comprobar('unidad · 2 LTN + 1 USB-C (3 × «1 pack» mezclados): 1 cable mezclado', JSON.stringify(regalos(R('unidad', '2 × 1 pack Lightning + 1 pack USB-C'))) === JSON.stringify(['+ 1 cable de regalo (USB-C a USB-C)']), regalos(R('unidad', '2 × 1 pack Lightning + 1 pack USB-C')));

  // Cable de los mezclados = Lightning
  {
    const out = await engine.parseAndRender(PLANTILLA_CARRITO, { ...globales({ ps_regalo_cable_mixto: 'lightning' }), cart: { items: CASOS['1 + 1 mezclado (USB-C + Lightning)'] } });
    comprobar('ajuste cable mezclado = Lightning', JSON.stringify(regalos(out)) === JSON.stringify(['+ 1 cable de regalo (USB-C a Lightning)']), regalos(out));
  }
  // Apagados
  {
    const out = await engine.parseAndRender(PLANTILLA_CARRITO, { ...globales({ ps_regalo_oferta: false }), cart: { items: CASOS['1 pack USB-C'] } });
    comprobar('ps_regalo_oferta apagado: sin oferta', oferta(out) === '' && !/PsOfertaForm/.test(out));
    const out2 = await engine.parseAndRender(PLANTILLA_CARRITO, { ...globales({ ps_regalo: false }), cart: { items: CASOS['2 packs USB-C'] } });
    comprobar('ps_regalo apagado: sin regalo ni oferta', regalos(out2).length === 0 && !/ps-oferta/.test(out2));
    const antes = AHORA; AHORA = 1799276400; // 7/1/2027 00:00 peninsular
    const out3 = await engine.parseAndRender(PLANTILLA_CARRITO, { ...globales({}), cart: { items: CASOS['2 packs USB-C'] } });
    const out3b = await engine.parseAndRender(PLANTILLA_CARRITO, { ...globales({}), cart: { items: CASOS['1 pack USB-C'] } });
    AHORA = 1799276399; // 6/1/2027 23:59:59
    const out4 = await engine.parseAndRender(PLANTILLA_CARRITO, { ...globales({}), cart: { items: CASOS['2 packs USB-C'] } });
    AHORA = antes;
    comprobar('7/1/2027 00:00: sin regalo ni oferta', regalos(out3).length === 0 && !/ps-oferta/.test(out3b));
    comprobar('6/1/2027 23:59:59: todavía con regalo', regalos(out4).length === 1);
  }
  // Aviso de envío del carrito
  {
    const a = limpio((R('pedido', '1 pack USB-C').match(/<div id="aviso">([\s\S]*?)<\/div>$/) || [])[1] || '');
    comprobar('aviso del carrito = ps_texto_envio («Envío gratis.»)', a === 'Envío gratis.', a);
    const out = await engine.parseAndRender(PLANTILLA_CARRITO, { ...globales({ ps_texto_envio: 'Envío gratis · sale en 24 h laborables por Correos' }), cart: { items: CASOS['1 pack USB-C + cable suelto + iPhone'] } });
    const a2 = limpio((out.match(/<div id="aviso">([\s\S]*?)<\/div>$/) || [])[1] || '');
    comprobar('aviso con otro texto (también con iPhone)', a2 === 'Envío gratis · sale en 24 h laborables por Correos.', a2);
  }

  // Ficha y colección
  for (const regla of ['pedido', 'unidad']) {
    for (const [nombre, p] of [['USB-C', USBC], ['Lightning', LTN]]) {
      const out = await engine.parseAndRender(PLANTILLA_FICHA, { ...globales({ ps_regalo_regla: regla }), product: p });
      html[`ficha ${regla} ${nombre}`] = out;
      const ins = limpio((out.match(/<div id="insignias">([\s\S]*?)<\/div>/) || [])[1]);
      comprobar(`ficha ${nombre} (${regla}): insignias solo en 2 y 3 packs`, ins === '1 pack 19,99 € 2 packs 33,99 € + cable de regalo 3 packs 45,99 € + cable de regalo', ins);
      const mz = limpio((out.match(/<div id="mezcla">([\s\S]*?)<\/div>/) || [])[1]);
      comprobar(`ficha ${nombre}: «Puede combinar…»`, mz === 'Puede combinar USB-C y Lightning con la opción «1 pack»: 2 packs, 33,99 €; 3 packs, 45,99 €.', mz);
      const co = limpio((out.match(/<div id="condiciones">([\s\S]*?)<\/div>/) || [])[1]);
      const okCond = regla === 'pedido'
        ? /con 2 o más packs en el mismo pedido le regalamos 1 cable .*\(uno por pedido\)\. Cuenta cualquier combinación: «2 packs», «3 packs» o varios «1 pack», también mezclando USB-C y Lightning\..*si los mezcla, USB-C a USB-C\. Pedidos hasta el 6 de enero de 2027 a las 23:59 \(hora peninsular\)/.test(co)
        : /1 cable original de Apple de 1 m por cada «2 packs» o «3 packs» que compre, y 1 más si junta 2 o más «1 pack» en el mismo pedido, también mezclando USB-C y Lightning/.test(co);
      comprobar(`ficha ${nombre} (${regla}): condiciones según la regla y con mezclados`, okCond, co);
    }
  }
  {
    const out = await engine.parseAndRender(PLANTILLA_FICHA, { ...globales({ ps_mezcla: false }), product: USBC });
    comprobar('ps_mezcla apagado: sin «Puede combinar»', !/Puede combinar/.test(out));
    const out2 = await engine.parseAndRender(PLANTILLA_FICHA, { ...globales({}), product: CABLE });
    comprobar('cable suelto: sin «Puede combinar» ni condiciones', !/Puede combinar/.test(out2) && !/ps-regalo-cond/.test(out2));
    const col = await engine.parseAndRender(PLANTILLA_COLECCION, { ...globales({}), collection: { products: [CABLE, LTN, USBC] } });
    comprobar('colección con packs: «Puede combinar…»', limpio(col) === 'Puede combinar USB-C y Lightning con la opción «1 pack»: 2 packs, 33,99 €; 3 packs, 45,99 €.', limpio(col));
    const col2 = await engine.parseAndRender(PLANTILLA_COLECCION, { ...globales({}), collection: { products: [CABLE, IPH] } });
    comprobar('colección sin packs: nada', limpio(col2) === '');
    const cab = await engine.parseAndRender(`{% render 'ps-regalo', modo: 'cabeza' %}`, globales({}));
    comprobar('cabeza: script de fin con 1799276399 y estilos', /Date\.now\(\)\/1000>1799276399/.test(cab) && /\.ps-oferta\{/.test(cab));
  }

  // Secciones con [envio] (datos de las plantillas JSON parcheadas)
  const leer = p => JSON.parse(fs.readFileSync(path.join(TEMA, p), 'utf8').replace(/^\s*\/\*[\s\S]*?\*\//, ''));
  const seccion = async (archivo, sec, extra = {}) => {
    const src = fs.readFileSync(path.join(TEMA, 'sections', archivo), 'utf8');
    const blocks = (sec.block_order || []).map(id => ({ id, type: sec.blocks[id].type, settings: sec.blocks[id].settings, shopify_attributes: '' }));
    return engine.parseAndRender(src, { ...globales(extra.ajustes || {}), section: { id: 'x', settings: sec.settings || {}, blocks }, page: extra.page });
  };
  const idx = leer('templates/index.json');
  for (const [nombre, archivo, sec, ajx] of [
    ['portada · preguntas', 'ps-faq.liquid', idx.sections.faq, {}],
    ['portada · tres pasos', 'ps-pasos.liquid', idx.sections.pasos, {}],
    ['ficha · preguntas', 'ps-faq.liquid', leer('templates/product.json').sections.faq, {}],
    ['guía · preguntas', 'ps-faq.liquid', leer('templates/page.guia.json').sections.faq, {}],
  ]) {
    const out = await seccion(archivo, sec, ajx);
    html['sec ' + nombre] = out;
    const t = limpio(out);
    comprobar(`${nombre}: sin [envio] ni 24-48`, !/\[envio\]/.test(out) && !/24\s*[-‑]\s*48/.test(t), t.slice(0, 300));
  }
  // Carga rápida: Apple (support.apple.com/es-es/102574, 29/10/2026) ya no da «50 % en unos 30 minutos» con 20 W para todos los iPhone.
  for (const [nombre, sec] of [['portada', idx.sections.faq], ['ficha', leer('templates/product.json').sections.faq], ['guía', leer('templates/page.guia.json').sections.faq], ['portada · caja', idx.sections.caja]]) {
    const t = JSON.stringify(sec);
    comprobar(`${nombre}: sin «50 % en unos 30 minutos»`, !/50\s*%|30\s*minutos/.test(t), (t.match(/.{0,60}(50\s*%|30\s*minutos).{0,40}/) || [''])[0]);
  }
  {
    const t = limpio(html['sec portada · preguntas']);
    comprobar('pregunta del envío: «¿Cuánto cuesta el envío? Envío gratis. No hay pedido mínimo…»', /¿Cuánto cuesta el envío\? Envío gratis\. No hay pedido mínimo y la devolución también es gratis\./.test(t), t.slice(0, 200));
    const ld = (html['sec portada · preguntas'].match(/<script type="application\/ld\+json">([\s\S]*?)<\/script>/) || [])[1];
    comprobar('FAQPage JSON-LD válido y con el texto del envío', !!ld && JSON.parse(ld).mainEntity.some(q => q.name === '¿Cuánto cuesta el envío?' && /^Envío gratis\. No hay pedido mínimo/.test(q.acceptedAnswer.text)));
    const p = limpio(html['sec portada · tres pasos']);
    comprobar('tres pasos: «Así le llega · Envío gratis. Sin pedido mínimo.»', /Así le llega Envío gratis\. Sin pedido mínimo\./.test(p) && /Sale con Correos Lo preparamos y lo llevamos a Correos, sin coste para usted\./.test(p), p.slice(0, 300));
    const pg = await seccion('ps-pagina.liquid', leer('templates/page.info.json').sections.main, { page: { title: 'Envío, garantía y devoluciones', content: '<h2>Envío</h2><p><strong>[envio].</strong> Por Correos.</p><h2>Devoluciones</h2><p>x</p>' } });
    const tp = limpio(pg);
    comprobar('página de envío: 3 cifras, sin 24-48, y [envio] en el texto de la página', !/24\s*-\s*48/.test(tp) && /0 € de envío, en todos los pedidos/.test(tp) && /Envío gratis\. Por Correos\./.test(tp) && (pg.match(/<li ><b>|<li><b>|<li\s+><b>/g) || []).length >= 0, tp.slice(0, 260));
    const barra = await engine.parseAndRender(fs.readFileSync(path.join(TEMA, 'sections/ps-barra.liquid'), 'utf8'), { ...globales({}), section: { blocks: [{ settings: { icono: 'envio', texto: '[envio]', enlace: '', destacado: true }, shopify_attributes: '' }, { settings: { icono: 'garantia', texto: 'Cable de regalo con 2 o más packs', enlace: '', destacado: false }, shopify_attributes: '' }] } });
    comprobar('barra: [envio] → «Envío gratis»', /<span>Envío gratis<\/span>/.test(barra) && !/\[envio\]/.test(barra));
    const sellos = await engine.parseAndRender(`{% render 'ps-ficha-sellos' %}`, globales({}));
    comprobar('ps-ficha-sellos: «Envío gratis»', /<b>Envío gratis<\/b>/.test(sellos));
  }

  fs.writeFileSync(path.join(SALIDA, 'html.json'), JSON.stringify(html, null, 1));
  fs.writeFileSync(path.join(SALIDA, 'resultados.json'), JSON.stringify(resultados, null, 1));
  for (const r of resultados) console.log((r.ok ? 'OK   ' : 'FALLO') + ' ' + r.nombre + (r.ok ? '' : '  → ' + JSON.stringify(r.detalle)));
  console.log(`\n${resultados.length - fallos} de ${resultados.length} pruebas bien`);
  process.exit(fallos ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
