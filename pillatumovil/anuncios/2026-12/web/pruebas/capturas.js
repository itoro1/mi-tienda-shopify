// Capturas a 390 px del arnés y pruebas de los botones de la oferta.
// uso: NODE_PATH=/opt/node22/lib/node_modules node capturas.js CARPETA_ARNES CARPETA_SALIDA
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');
const ARNES = path.resolve(process.argv[2]);
const SALIDA = path.resolve(process.argv[3]);
const TEMA_ASSETS = path.resolve(process.argv[4] || '');
fs.mkdirSync(SALIDA, { recursive: true });
const res = [];
const ok = (n, c, d) => { res.push({ n, ok: !!c, d }); };

(async () => {
  const browser = await chromium.launch({ args: ['--allow-file-access-from-files'] });
  const ctx = await browser.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, hasTouch: true, isMobile: true, locale: 'es-ES' });
  const page = await ctx.newPage();
  const errores = [];
  page.on('pageerror', e => errores.push(e.message));

  const abrir = async f => { await page.goto('file://' + path.join(ARNES, f)); await page.evaluate(() => document.fonts.ready); await page.waitForTimeout(250); };
  const sinDesborde = async nombre => {
    const w = await page.evaluate(() => [document.documentElement.scrollWidth, window.innerWidth]);
    ok(`${nombre}: sin scroll horizontal (${w[0]} ≤ ${w[1]})`, w[0] <= w[1], w);
  };

  // Carrito lateral con 1 pack: la oferta
  await abrir('cajon-1-pack.html');
  await page.screenshot({ path: path.join(SALIDA, 'cajon-1-pack-390.png') });
  const caja = await page.locator('cart-drawer .ps-oferta').boundingBox();
  ok('cajón 1 pack: la oferta se ve en la primera pantalla (844 px)', caja && caja.y + caja.height <= 844, caja);
  const btn = await page.locator('cart-drawer .ps-oferta__btn').boundingBox();
  ok('cajón: botón principal ≥ 44 px de alto', btn && btn.height >= 44, btn);
  const otro = await page.locator('cart-drawer .ps-oferta__otro').boundingBox();
  ok('cajón: botón secundario ≥ 44 px de alto', otro && otro.height >= 44, otro);
  const txt = (await page.locator('cart-drawer .ps-oferta').innerText()).replace(/\s+/g, ' ');
  ok('cajón: texto de la oferta', /Añada un 2\.º pack por 14,00 € más y llévese un cable de regalo \(hasta el 6 de enero\)\./.test(txt), txt);
  const grupo = await page.locator('cart-drawer .ps-oferta').getAttribute('aria-labelledby');
  ok('cajón: role=group con nombre accesible', grupo === 'PsOferta-cajon' && (await page.locator('#PsOferta-cajon').count()) === 1);
  // Contraste: texto marfil sobre noche, botón noche sobre oro
  const contraste = await page.evaluate(() => {
    const lum = c => { const [r, g, b] = c.match(/\d+/g).slice(0, 3).map(x => { x = x / 255; return x <= 0.03928 ? x / 12.92 : Math.pow((x + 0.055) / 1.055, 2.4); }); return 0.2126 * r + 0.7152 * g + 0.0722 * b; };
    const cr = (a, b) => { const [x, y] = [lum(a), lum(b)].sort((p, q) => q - p); return (x + 0.05) / (y + 0.05); };
    const o = document.querySelector('cart-drawer .ps-oferta'), t = o.querySelector('.ps-oferta__t'), b = o.querySelector('.ps-oferta__btn');
    return { texto: cr(getComputedStyle(t).color, getComputedStyle(o).backgroundColor), boton: cr(getComputedStyle(b).color, getComputedStyle(b).backgroundColor), fuente: getComputedStyle(b).fontFamily };
  });
  ok(`cajón: contraste texto ${contraste.texto.toFixed(1)}:1 y botón ${contraste.boton.toFixed(1)}:1 (≥ 4,5)`, contraste.texto >= 4.5 && contraste.boton >= 4.5, contraste);
  await sinDesborde('cajón 1 pack');
  // Un toque: ps-carrito.js manda el «1 pack» por AJAX (fetch a /cart/add) y pinta el carrito
  await page.evaluate(() => {
    window.__envios = [];
    customElements.define('cart-drawer-falso', class extends HTMLElement {});
    const cd = document.querySelector('cart-drawer');
    cd.getSectionsToRender = () => [{ id: 'cart-drawer' }, { id: 'cart-icon-bubble' }];
    cd.renderContents = r => { window.__pintado = r; };
    window.fetch = (url, op) => { const d = {}; for (const [k, v] of op.body.entries()) d[k] = v; window.__envios.push({ url, method: op.method, headers: op.headers, d }); return Promise.resolve({ json: () => Promise.resolve({ id: 1, sections: {} }) }); };
  });
  await page.addScriptTag({ path: path.join(TEMA_ASSETS, 'ps-carrito.js') });
  await page.locator('cart-drawer .ps-oferta__btn').tap();
  await page.waitForTimeout(200);
  const envios = await page.evaluate(() => window.__envios);
  ok('cajón: un toque = POST AJAX a /cart/add con el mismo «1 pack» (id 59637591605596, cantidad 1)', envios.length === 1 && envios[0].url === '/cart/add' && envios[0].method === 'POST' && envios[0].d.id === '59637591605596' && envios[0].d.quantity === '1' && !('return_to' in envios[0].d) && /cart-drawer/.test(envios[0].d.sections), envios);
  ok('cajón: tras añadir, se pinta el carrito (renderContents)', await page.evaluate(() => !!window.__pintado));

  // Carrito lateral 1 + 1 mezclado y 2 packs: el regalo una vez, sin oferta
  for (const [f, n] of [['cajon-mezclado.html', 'cajón 1+1 mezclado'], ['cajon-2-packs.html', 'cajón 2 packs']]) {
    await abrir(f);
    await page.screenshot({ path: path.join(SALIDA, f.replace('.html', '-390.png')) });
    const r = await page.locator('cart-drawer .ps-regalo').allInnerTexts();
    ok(`${n}: «+ 1 cable de regalo (USB‑C a USB‑C)» una vez`, r.length === 1 && /^\+ 1 cable de regalo \(USB.C a USB.C\)$/.test(r[0].trim()), r);
    ok(`${n}: sin oferta`, (await page.locator('cart-drawer .ps-oferta').count()) === 0);
    await sinDesborde(n);
  }

  // Página del carrito: botón con form="PsOfertaForm" → POST normal con id, quantity y return_to
  await abrir('carrito-pagina-1-pack.html');
  await page.screenshot({ path: path.join(SALIDA, 'carrito-pagina-1-pack-390.png'), fullPage: true });
  ok('página del carrito: la oferta no está dentro de un formulario anidado', await page.evaluate(() => !document.querySelector('form form') && document.querySelector('.ps-oferta__btn').form.getAttribute('id') === 'PsOfertaForm'));
  let enviado = null;
  await page.route('**/cart/add', async (route, req) => { enviado = req.postData(); await route.fulfill({ status: 200, body: 'ok' }); });
  // file:// no hace POST: se mira el FormData que mandaría el botón
  const fd = await page.evaluate(() => { const b = document.querySelector('.ps-oferta__btn'); const d = new FormData(b.form, b); const o = {}; for (const [k, v] of d.entries()) o[k] = v; return { o, action: b.form.getAttribute('action'), method: b.form.method }; });
  ok('página del carrito: el botón manda id=59637591474524 (Lightning), quantity=1 y return_to=/cart por POST a /cart/add', fd.o.id === '59637591474524' && fd.o.quantity === '1' && fd.o.return_to === '/cart' && fd.action === '/cart/add' && fd.method === 'post', fd);
  const fd2 = await page.evaluate(() => { const d = new FormData(document.getElementById('cart')); return [...d.keys()]; });
  ok('página del carrito: el formulario de Dawn (#cart) no se lleva los campos de la oferta', !fd2.includes('return_to') && !fd2.includes('id'), fd2);
  await sinDesborde('página del carrito');

  // Ficha y colección
  for (const [f, n] of [['ficha-usbc.html', 'ficha USB-C'], ['ficha-lightning.html', 'ficha Lightning'], ['coleccion-packs.html', 'colección packs']]) {
    await abrir(f);
    await page.screenshot({ path: path.join(SALIDA, f.replace('.html', '-390.png')), fullPage: true });
    const m = await page.locator('.ps-mezcla').allInnerTexts();
    ok(`${n}: «Puede combinar USB‑C y Lightning con la opción «1 pack»: 2 packs, 33,99 €; 3 packs, 45,99 €.» una vez`, m.length === 1 && /^Puede combinar USB.C y Lightning con la opción «1 pack»: 2 packs, 33,99 €; 3 packs, 45,99 €\.$/.test(m[0].trim()), m);
    await sinDesborde(n);
    if (n.startsWith('ficha')) {
      const env = (await page.locator('.ps-fi__promesas li').first().innerText()).trim();
      ok(`${n}: envío = «Envío gratis. Sin pedido mínimo.»`, env === 'Envío gratis. Sin pedido mínimo.', env);
      const fecha = await page.locator('.ps-cmp__fecha').first().innerText();
      ok(`${n}: «precio del 12/12/2026»`, fecha.trim() === 'precio del 12/12/2026', fecha);
      const cond = (await page.locator('.ps-regalo-cond').innerText()).replace(/\s+/g, ' ');
      ok(`${n}: condiciones con «uno por pedido» y mezclados`, /uno por pedido/.test(cond) && /mezclando USB.C y Lightning/.test(cond), cond);
      // Recorte de la zona de compra
      await page.addStyleTag({ content: '*{position:static}' === '' ? '' : '[class*="barra"],[data-ps-barra]{display:none!important}' });
      await page.evaluate(() => document.querySelectorAll('body *').forEach(e => { if (getComputedStyle(e).position === 'fixed') e.style.display = 'none'; }));
      const zona = await page.locator('.ps-fi__compra').boundingBox();
      await page.screenshot({ path: path.join(SALIDA, f.replace('.html', '-compra-390.png')), clip: { x: 0, y: zona.y, width: 390, height: Math.min(zona.height, 1400) }, fullPage: true });
    }
  }
  ok('sin errores de JavaScript en las páginas', errores.length === 0, errores);
  await browser.close();
  fs.writeFileSync(path.join(SALIDA, 'capturas.json'), JSON.stringify(res, null, 1));
  for (const r of res) console.log((r.ok ? 'OK   ' : 'FALLO') + ' ' + r.n + (r.ok ? '' : '  → ' + JSON.stringify(r.d)));
  console.log(`\n${res.filter(r => r.ok).length} de ${res.length} bien`);
})().catch(e => { console.error(e); process.exit(1); });
