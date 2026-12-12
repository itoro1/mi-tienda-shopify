// Arnés estático: pinta con liquidjs los archivos reales del tema parcheado
// (carrito lateral, página del carrito, ficha del pack y colección) con datos
// como los de Shopify, y los guarda como HTML con el CSS del tema.
// uso: node arnes.js CARPETA_TEMA CARPETA_SALIDA
const { Liquid, Tag } = require('liquidjs');
const fs = require('fs');
const path = require('path');
const TEMA = path.resolve(process.argv[2]);
const SALIDA = path.resolve(process.argv[3]);
const REPO = '/home/user/mi-tienda-shopify/pillatumovil';
fs.mkdirSync(SALIDA, { recursive: true });

const engine = new Liquid({ root: [path.join(TEMA, 'snippets'), path.join(TEMA, 'sections')], extname: '.liquid', strictFilters: false, jsTruthy: false });
const euros = c => { const [e, d] = (Number(c) / 100).toFixed(2).split('.'); return e.replace(/\B(?=(\d{3})+(?!\d))/g, '.') + ',' + d; };
const es = JSON.parse(fs.readFileSync(path.join(TEMA, 'locales/es.json'), 'utf8').replace(/^\s*\/\*[\s\S]*?\*\//, ''));
engine.registerFilter('money_without_currency', euros);
engine.registerFilter('money', c => euros(c) + ' €');
engine.registerFilter('money_with_currency', c => euros(c) + ' EUR');
engine.registerFilter('newline_to_br', s => String(s).replace(/\n/g, '<br />\n'));
engine.registerFilter('json', v => JSON.stringify(v));
engine.registerFilter('t', (k, ...args) => {
  let v = String(k).split('.').reduce((o, p) => (o && o[p] !== undefined ? o[p] : undefined), es);
  if (typeof v !== 'string') return '';
  const ops = {}; for (const a of args) if (Array.isArray(a)) ops[a[0]] = a[1];
  return v.replace(/\{\{\s*(\w+)\s*\}\}/g, (m, n) => (ops[n] !== undefined ? ops[n] : ''));
});
engine.registerFilter('asset_url', s => 'file://' + path.join(TEMA, 'assets', s));
engine.registerFilter('stylesheet_tag', s => `<link rel="stylesheet" href="${s}">`);
engine.registerFilter('inline_asset_content', s => { try { return fs.readFileSync(path.join(TEMA, 'assets', s), 'utf8'); } catch (e) { return ''; } });
engine.registerFilter('image_url', (img) => (img && (img.src || img)) || '');
engine.registerFilter('image_tag', function (src, ...args) {
  const ops = {}; for (const a of args) if (Array.isArray(a)) ops[a[0]] = a[1];
  return `<img src="${src}" alt="${ops.alt || ''}"${ops.class ? ` class="${ops.class}"` : ''} loading="eager">`;
});
for (const f of ['structured_data', 'standard_event_data', 'font_face', 'placeholder_svg_tag', 'payment_type_svg_tag']) engine.registerFilter(f, () => '');
engine.registerFilter('font_modify', v => v);
// liquidjs lee «1.0» como el entero 1; en Shopify es decimal. Para el arnés, «times: 1.0» → «times: 1.000001».
const flotante = t => String(t).replace(/times: 1\.0\b/g, 'times: 1.000001');
for (const k of ['readFile', 'readFileSync']) { const o = engine.options.fs[k].bind(engine.options.fs); engine.options.fs[k] = k === 'readFile' ? async f => flotante(await o(f)) : f => flotante(o(f)); }
const leerTema = f => flotante(fs.readFileSync(f, 'utf8'));
// Shopify: entero entre entero da entero (redondeo hacia abajo)
engine.registerFilter('divided_by', (a, b) => (Number.isInteger(Number(a)) && Number.isInteger(Number(b)) ? Math.floor(Number(a) / Number(b)) : Number(a) / Number(b)));
const hex = h => { h = h.replace('#', ''); return { red: parseInt(h.slice(0, 2), 16), green: parseInt(h.slice(2, 4), 16), blue: parseInt(h.slice(4, 6), 16), alpha: 1, rgb: `${parseInt(h.slice(0, 2), 16)} ${parseInt(h.slice(2, 4), 16)} ${parseInt(h.slice(4, 6), 16)}`, toString() { return '#' + h; }, valueOf() { return '#' + h; } }; };
engine.registerFilter('color_brightness', c => c ? (c.red * 299 + c.green * 587 + c.blue * 114) / 1000 : 0);
const mezclar = (c, k) => ({ ...c, red: Math.round(c.red + (k > 0 ? (255 - c.red) : c.red) * k / 100), green: Math.round(c.green + (k > 0 ? (255 - c.green) : c.green) * k / 100), blue: Math.round(c.blue + (k > 0 ? (255 - c.blue) : c.blue) * k / 100) });
engine.registerFilter('color_lighten', (c, k) => mezclar(c, k));
engine.registerFilter('color_darken', (c, k) => mezclar(c, -k));

const CSS_SECCIONES = [];
class Crudo extends Tag {
  constructor(token, remain, liquid, nombre, guardar) {
    super(token, remain, liquid);
    const fin = 'end' + nombre; let txt = '';
    while (remain.length) { const t = remain.shift(); if (t.name === fin) break; txt += t.getText(); }
    if (guardar) CSS_SECCIONES.push(txt);
  }
  * render() { }
}
engine.registerTag('schema', class extends Crudo { constructor(t, r, l) { super(t, r, l, 'schema', false); } });
engine.registerTag('doc', class extends Crudo { constructor(t, r, l) { super(t, r, l, 'doc', false); } });
engine.registerTag('javascript', class extends Crudo { constructor(t, r, l) { super(t, r, l, 'javascript', false); } });
engine.registerTag('stylesheet', class extends Crudo { constructor(t, r, l) { super(t, r, l, 'stylesheet', true); } });
// {% style %} ... {% endstyle %} → <style> con el contenido pintado
const bloque = (nombre, abrir, cerrar) => class extends Tag {
  constructor(token, remain, liquid) {
    super(token, remain, liquid); this.tpls = []; this.args = token.args;
    const s = this.liquid.parser.parseStream(remain).on('tag:end' + nombre, () => s.stop()).on('template', t => this.tpls.push(t)).on('end', () => { throw new Error('falta end' + nombre); });
    s.start();
  }
  * render(ctx, emitter) { emitter.write(abrir(this.args)); yield this.liquid.renderer.renderTemplates(this.tpls, ctx, emitter); emitter.write(cerrar); }
};
engine.registerTag('style', bloque('style', () => '<style>', '</style>'));
engine.registerTag('form', bloque('form', a => {
  const id = (a.match(/id:\s*'([^']+)'/) || [])[1]; const cls = (a.match(/class:\s*'([^']+)'/) || [])[1];
  return `<form method="post" action="/cart/add"${id ? ` id="${id}"` : ''}${cls ? ` class="${cls}"` : ''}${/data-ps-anadir/.test(a) ? ' data-ps-anadir' : ''}>`;
}, '</form>'));
engine.registerTag('paginate', bloque('paginate', () => '', ''));

// Ajustes: datos del tema + valores por defecto del esquema
const datos = JSON.parse(fs.readFileSync(path.join(TEMA, 'config/settings_data.json'), 'utf8').replace(/^\s*\/\*[\s\S]*?\*\//, ''));
const actuales = typeof datos.current === 'string' ? datos.presets[datos.current] : datos.current;
const schema = JSON.parse(fs.readFileSync(path.join(TEMA, 'config/settings_schema.json'), 'utf8'));
const settings = {};
for (const g of schema) for (const s of (g.settings || [])) if (s.id && 'default' in s) settings[s.id] = s.default;
Object.assign(settings, actuales);
settings.color_schemes = Object.entries(actuales.color_schemes).map(([id, sc]) => {
  const st = {}; for (const [k, val] of Object.entries(sc.settings)) st[k] = /^#[0-9a-f]{6}$/i.test(val) ? hex(val) : val;
  return { id, settings: st };
});
settings.type_body_font = { family: 'Archivo', fallback_families: 'sans-serif', style: 'normal', weight: 400 };
settings.type_header_font = { family: 'Unbounded', fallback_families: 'sans-serif', style: 'normal', weight: 600 };

// Productos (como en Shopify el 12/12/2026), con las fotos de la tienda
const foto = f => ({ src: 'file://' + path.join(REPO, 'fotos', f), alt: '', width: 1600, height: 1600, media_type: 'image', id: f });
const v = (id, title, sku, price) => ({ id, title, sku, price, available: true, options: [title], url: '/products/x?variant=' + id });
const pvp = val => ({ custom: { pvp_apple: { value: val } } });
const USBC = { id: 1, handle: 'pack-cargador-usb-c-20w-cable-usb-c-1m-apple-original', title: 'Pack Cargador Completo Apple — USB-C + Cable USB-C', tags: ['apple', 'pack', 'usb-c'], url: '/products/pack-usbc', type: 'Cargador', available: true, metafields: pvp('38,00 €'),
  variants: [v(59637591605596, '1 pack', 'PACK-USBC-1U', 1999), v(59637591638364, '2 packs', 'PACK-USBC-2U', 3399), v(59637591671132, '3 packs', 'PACK-USBC-3U', 4599)], featured_image: foto('pack-cargador-cable-usb-c_shopify.jpg') };
const LTN = { id: 2, handle: 'cargador-apple-usb-c', title: 'Pack Cargador Completo Apple — USB-C + Cable Lightning', tags: ['apple', 'lightning'], url: '/products/pack-ltn', type: 'Cargador', available: true, metafields: pvp('38,00 €'),
  variants: [v(59637591474524, '1 pack', 'PACK-LTN-1U', 1999), v(59637591507292, '2 packs', 'PACK-LTN-2U', 3399), v(59637591540060, '3 packs', 'PACK-LTN-3U', 4599)], featured_image: foto('pack-cargador-cable-lightning_shopify.jpg') };
const CABLE = { id: 3, handle: 'cable-usb-c-a-usb-c-1m-apple', title: 'Cable USB-C a USB-C 1m — Apple Original', tags: [], url: '/products/cable', type: 'Cable', available: true, metafields: pvp('19,00 €'), variants: [v(59637591441756, 'Default Title', 'CBL-USBC-USBC-1M', 1099)], featured_image: foto('cable-usb-c-usb-c-1m_shopify.jpg'), has_only_default_variant: true };
const CABLE_L = { id: 4, handle: 'cable-usb-c-a-lightning-1m-apple', title: 'Cable USB-C a Lightning 1m — Apple Original', tags: ['lightning'], url: '/products/cable-l', type: 'Cable', available: true, metafields: pvp('19,00 €'), variants: [v(59637591408988, 'Default Title', 'CBL-USBC-LTN-1M', 1099)], featured_image: foto('cable-usb-c-lightning-1m_shopify.jpg'), has_only_default_variant: true };
const ADAP = { id: 5, handle: 'cargador-usb-c-20w-apple-original', title: 'Cargador USB-C 20W Apple Original', tags: [], url: '/products/adaptador', type: 'Cargador', available: true, metafields: pvp('19,00 €'), variants: [v(59637591572828, 'Default Title', 'CHRG-USBC-20W', 1299)], featured_image: foto('cargador-usb-c-20w_shopify.jpg'), has_only_default_variant: true };
for (const p of [USBC, LTN, CABLE, CABLE_L, ADAP]) {
  p.variants.forEach(x => { x.product = p; x.featured_media = { id: 'm' + p.id }; });
  p.images = [p.featured_image]; p.media = [p.featured_image]; p.selected_or_first_available_variant = p.variants[0];
  p.price = p.variants[0].price; p.price_min = p.price; p.price_varies = p.variants.length > 1; p.has_only_default_variant = !!p.has_only_default_variant;
  p.options_with_values = [];
  p.description = '<p>Todo lo necesario para cargar un iPhone…</p>';
}

let n = 0;
const linea = (p, titulo, cantidad, descuento) => {
  const va = p.variants.find(x => x.title === titulo || titulo === undefined); n++;
  return { index: n - 1, key: `${va.id}:k${n}`, id: va.id, sku: va.sku, quantity: cantidad, title: p.title, variant: va, product: p, url: p.url, image: p.featured_image,
    original_price: va.price, final_price: va.price, original_line_price: va.price * cantidad, final_line_price: va.price * cantidad - (descuento || 0),
    line_level_discount_allocations: descuento ? [{ amount: descuento, discount_application: { title: 'Precio de 2 packs' } }] : [], options_with_values: [{ name: 'Packs', value: va.title }], properties: {} };
};
const carro = items => ({ items, item_count: items.reduce((a, b) => a + b.quantity, 0), total_price: items.reduce((a, b) => a + b.final_line_price, 0), items_subtotal_price: items.reduce((a, b) => a + b.final_line_price, 0), cart_level_discount_applications: [], empty: false, note: '', requires_shipping: true, currency: { iso_code: 'EUR' } });

const render = (tpl, scope) => {
  const globals = { settings, routes: { cart_add_url: '/cart/add', cart_url: '/cart', cart_change_url: '/cart/change', root_url: '/', all_products_collection_url: '/collections/all' }, collections: { packs: { products: [USBC, LTN] } }, shop: { url: 'https://pillatumovil.com', customer_accounts_enabled: false }, template: { name: scope.template || 'index' }, ...scope };
  return engine.parseAndRender(tpl, globals, { globals });
};

const fuentes = `@font-face{font-family:Archivo;src:url(file://${REPO}/tools/fuentes/Archivo.ttf);font-weight:100 900}
@font-face{font-family:Unbounded;src:url(file://${REPO}/tools/fuentes/Unbounded.ttf);font-weight:200 900}`;
const enlaces = ['base.css', 'ps-base.css', 'component-cart-drawer.css', 'component-cart-items.css', 'component-cart.css', 'component-totals.css', 'component-price.css', 'component-discounts.css', 'quantity-popover.css']
  .filter(f => fs.existsSync(path.join(TEMA, 'assets', f))).map(f => `<link rel="stylesheet" href="file://${path.join(TEMA, 'assets', f)}">`).join('\n');

(async () => {
  const tl = fs.readFileSync(path.join(TEMA, 'layout/theme.liquid'), 'utf8');
  const estilo = await render(tl.slice(tl.indexOf('{% style %}'), tl.indexOf('{% endstyle %}') + '{% endstyle %}'.length), {});
  const cabeza = await render(`{% render 'ps-regalo', modo: 'cabeza' %}`, {});
  const pagina = async (nombre, cuerpo, extraHead = '') => {
    const css = CSS_SECCIONES.join('\n');
    const html = `<!doctype html><html lang="es" class="js ps-js"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<style>${fuentes}</style>${estilo}${enlaces}<style>${css}</style>${cabeza}${extraHead}
<script>window.routes={cart_add_url:'/cart/add',cart_change_url:'/cart/change',cart_update_url:'/cart/update',cart_url:'/cart'};
window.StandardEvents={createViewEventElement:function(B){return class extends B{}}};window.Shopify={};</script>
${['constants.js','pubsub.js','global.js'].map(f => `<script defer src="file://${path.join(TEMA, 'assets', f)}"></script>`).join('')}
</head><body class="gradient">${cuerpo}</body></html>`;
    fs.writeFileSync(path.join(SALIDA, nombre + '.html'), html);
  };

  // 1-2) Carrito lateral abierto: 1 pack (oferta) y 1 + 1 mezclado (regalo)
  const cajon = async (items) => (await render(`{% render 'cart-drawer' %}`, { cart: carro(items) }))
    .replace('<cart-drawer class="drawer', '<cart-drawer class="drawer active animate');
  await pagina('cajon-1-pack', await cajon([linea(USBC, '1 pack', 1)]));
  await pagina('cajon-mezclado', await cajon([linea(USBC, '1 pack', 1, 300), linea(LTN, '1 pack', 1, 299)]));
  await pagina('cajon-2-packs', await cajon([linea(USBC, '2 packs', 1)]));

  // 3) Página del carrito con 1 pack (oferta con form="PsOfertaForm")
  const cp = await render(`{% render 'main-cart-items' %}`, { cart: carro([linea(LTN, '1 pack', 1)]), template: 'cart', section: { id: 'cart-items', settings: { color_scheme: 'scheme-3', padding_top: 24, padding_bottom: 24 } } });
  await pagina('carrito-pagina-1-pack', cp);

  // 4) Ficha del pack USB-C (sección ps-ficha) con los ajustes por defecto
  const fichaSrc = leerTema(path.join(TEMA, 'sections/ps-ficha.liquid'));
  const fichaSchema = JSON.parse(fichaSrc.slice(fichaSrc.indexOf('{% schema %}') + 12, fichaSrc.indexOf('{% endschema %}')));
  const fichaSet = {}; for (const s of fichaSchema.settings) if (s.id && 'default' in s) fichaSet[s.id] = s.default;
  for (const [nombre, p] of [['ficha-usbc', USBC], ['ficha-lightning', LTN]]) {
    const f = await render(fichaSrc, { product: p, section: { id: 'ficha', settings: fichaSet, blocks: [] } });
    await pagina(nombre, f);
  }

  // 5) Colección «Packs cargador y cable»
  const colSrc = leerTema(path.join(TEMA, 'sections/ps-coleccion.liquid'));
  const col = await render(colSrc, { collection: { title: 'Packs cargador y cable', description: '', products: [USBC, LTN], products_count: 2, url: '/collections/packs' }, paginate: { pages: 1 }, section: { id: 'col', settings: { por_pagina: 24 } } });
  await pagina('coleccion-packs', col);
  console.log('arnés escrito en', SALIDA, fs.readdirSync(SALIDA).join(' '));
})().catch(e => { console.error(e); process.exit(1); });
