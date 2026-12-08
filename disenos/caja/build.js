// Monta el dossier de la caja ITORO a partir de plantilla.html y lo exporta a PDF y PNG.
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');
const DIR = __dirname;
const SP = path.join(DIR, '..');
const OUT = process.argv[2] || DIR;

const toroSvg = fs.readFileSync(path.join(SP, 'toro.svg'), 'utf8');
const TORO_D = toroSvg.match(/ d="([^"]+)"/)[1];
const TORO_VB = toroSvg.match(/viewBox="([^"]+)"/)[1];
const qrSvg = fs.readFileSync(path.join(SP, 'qr.svg'), 'utf8');

let gid = 0;
// Oro "foil": degradado metalico. El id cambia en cada uso para que no choquen.
function toro(w, extraStyle = '') {
  const id = 'g' + (++gid);
  return `<svg viewBox="${TORO_VB}" style="width:${w}mm;display:block;${extraStyle}" xmlns="http://www.w3.org/2000/svg">
    <defs><linearGradient id="${id}" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#8a6a16"/><stop offset=".22" stop-color="#d9b748"/>
      <stop offset=".42" stop-color="#f8eab0"/><stop offset=".58" stop-color="#c39a2a"/>
      <stop offset=".78" stop-color="#efd78c"/><stop offset="1" stop-color="#8f6c19"/></linearGradient></defs>
    <path fill-rule="evenodd" fill="url(#${id})" d="${TORO_D}"/></svg>`;
}
const marca = (top, it = 13, st = 5.2) => `<div class="marca" style="top:${top}mm">
  <div class="it oro-txt" style="font-size:${it}pt">ITORO</div>
  <div class="st oro-txt" style="font-size:${st}pt">STORE</div></div>`;

const TAPA = `<div class="tapa"><div class="uv"></div><div class="marco"></div>
  <div class="emb">${toro(44)}</div>${marca(67)}
  <div class="lema">IPHONE ORIGINALES</div></div>`;

const ICO = {
  original: '<path d="M12 2.5 4.5 5.5v6c0 4.6 3.2 8.6 7.5 10 4.3-1.4 7.5-5.4 7.5-10v-6z"/><path d="m8.6 12 2.4 2.4 4.6-4.8"/>',
  garantia: '<circle cx="12" cy="9" r="5.5"/><path d="m9.2 13.8-1.7 7.2 4.5-2.4 4.5 2.4-1.7-7.2"/><path d="m10 9 1.4 1.4 2.8-2.8"/>',
  envio: '<path d="M2.5 6.5h11v9h-11z"/><path d="M13.5 9.5h4l3 3v3h-7z"/><circle cx="6.5" cy="17.5" r="1.8"/><circle cx="17" cy="17.5" r="1.8"/>',
  soporte: '<path d="M4.5 13v-1.5a7.5 7.5 0 0 1 15 0V13"/><rect x="3" y="12.5" width="4" height="6" rx="1.5"/><rect x="17" y="12.5" width="4" height="6" rx="1.5"/><path d="M19 18.5c0 1.6-1.8 2.5-4.5 2.5H13"/>'
};
const icon = (k, t) => `<div class="ic"><svg viewBox="0 0 24 24" fill="none" stroke="url(#icg)" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round">${ICO[k]}</svg><span>${t}</span></div>`;
const ICONOS = `<svg width="0" height="0" style="position:absolute"><defs><linearGradient id="icg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#a7801f"/><stop offset=".5" stop-color="#f1dc92"/><stop offset="1" stop-color="#b58e25"/></linearGradient></defs></svg>
  <div class="iconos">${icon('original','100 % originales<br>nunca reparados')}${icon('garantia','Garantía<br>hasta 3 años')}${icon('envio','Envío gratis<br>24–48 h')}${icon('soporte','Soporte directo<br>por WhatsApp')}</div>`;

const INTERIOR = `<div class="interior">
  <div class="msg">
    <div class="gr">Gracias por confiar en<br><span class="oro-txt">ITORO STORE</span></div>
    <div class="tx">Este iPhone es <b>100&nbsp;% original</b>. Si es nuevo, llega precintado de fábrica; si es de segunda mano, lo hemos revisado uno a uno y <b>nunca ha sido reparado ni reacondicionado</b>. Tienes nuestra garantía y nuestro WhatsApp para lo que necesites.</div>
    <div class="firma">Disfrútalo.</div>
  </div>
  ${ICONOS}
  <div class="qrbox"><div class="qrw">${qrSvg}</div>
    <div class="stars oro-txt">★★★★★</div>
    <div class="q1">Déjanos tu reseña</div><div class="q2">Escanea y valóranos en Google</div></div>
  <div class="pie"><span>ITORO<i> · </i>STORE</span><span>itorostore.com <i>·</i> WhatsApp 624 15 06 03 <i>·</i> @itorostore</span></div>
</div>`;

const phone = (l, t) => `<div class="phone" style="left:${l}mm;top:${t}mm;width:77mm;height:162mm;transform-origin:0 0;transform:rotate(-90deg) translateX(-77mm)">
  <div class="cam"><i style="left:2.5mm;top:2.5mm"></i><i style="left:12.5mm;top:2.5mm"></i><i style="left:2.5mm;top:12.5mm"></i></div></div>`;

function bandejaA(withPhone) {
  // iPhone en horizontal: hueco 166 x 81 centrado en 185 x 98
  const L = (185 - 166) / 2, T = (98 - 81) / 2;
  return `<div class="bandeja">
    <div class="cav" style="left:${L}mm;top:${T}mm;width:166mm;height:81mm;border-radius:11mm"></div>
    <div class="cav" style="left:${L - 4}mm;top:${49 - 8}mm;width:12mm;height:16mm;border-radius:8mm"></div>
    <div class="cav" style="left:${L + 158}mm;top:${49 - 8}mm;width:12mm;height:16mm;border-radius:8mm"></div>
    ${withPhone ? phone(L + 2, T + 2) : ''}
    <div class="cinta" style="left:${92.5 - 3}mm;top:${T + 81 - 1}mm;height:9mm"></div>
  </div>`;
}
const BANDEJA_A_INF = `<div class="bandeja" style="margin-top:6mm">
  <div class="cir" style="left:16mm;top:20mm;width:58mm;height:58mm"></div>
  <div class="slot" style="left:84mm;top:20mm;width:88mm;height:58mm;border-radius:2mm"></div>
  <div class="slot" style="left:84mm;top:84mm;width:30mm;height:4mm"></div>
  <div style="position:absolute;left:84mm;top:20mm;width:88mm;height:58mm;display:flex;align-items:center;justify-content:center;font:500 6pt Montserrat;color:rgba(239,230,207,.45);letter-spacing:.2em">TARJETA 85 × 55</div>
  <div style="position:absolute;left:16mm;top:20mm;width:58mm;height:58mm;display:flex;align-items:center;justify-content:center;font:500 6pt Montserrat;color:rgba(239,230,207,.45);letter-spacing:.2em">CABLE Ø 58</div>
  <div style="position:absolute;left:118mm;top:83mm;font:500 5.5pt Montserrat;color:rgba(239,230,207,.45);letter-spacing:.2em">SIM</div>
</div>`;
const BANDEJA_B = `<div class="bandeja">
  <div class="cav" style="left:3mm;top:3mm;width:179mm;height:92mm;border-radius:3mm"></div>
  <div style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font:500 7pt Montserrat;color:rgba(239,230,207,.4);letter-spacing:.25em">CAJA APPLE 179 × 92 × 36</div>
  <div class="cinta" style="left:${92.5 - 3}mm;top:86mm;height:9mm"></div></div>
  `;

// Tarjeta 85 x 55
const TARJETA_FRENTE = `<div style="width:85mm;height:55mm;border-radius:3mm;position:relative;background:radial-gradient(130% 140% at 30% 15%,#232325,#0b0b0b);box-shadow:0 2mm 6mm rgba(0,0,0,.6),inset 0 0 0 .3mm rgba(201,162,39,.45)">
  <div style="position:absolute;left:50%;top:9mm;transform:translateX(-50%)">${toro(18)}</div>${marca(30, 9, 4)}</div>`;
const TARJETA_DORSO = `<div style="width:85mm;height:55mm;border-radius:3mm;position:relative;background:#0f0f10;box-shadow:0 2mm 6mm rgba(0,0,0,.6),inset 0 0 0 .3mm rgba(201,162,39,.45);padding:5mm 6mm">
  <div style="font:600 5.6pt Montserrat;letter-spacing:.3em" class="oro-txt">CERTIFICADO DE GARANTÍA</div>
  <div style="font:400 5.2pt/1.6 Montserrat;color:rgba(239,230,207,.8);margin-top:1.6mm">Nuevos precintados: 3 años · Segunda mano: 1 año</div>
  ${['Modelo', 'IMEI', 'Fecha de compra'].map((t, i) => `<div style="margin-top:${i ? 2.6 : 3}mm;display:flex;gap:2mm;align-items:flex-end;font:500 5pt Montserrat;color:rgba(239,230,207,.6);letter-spacing:.12em"><span style="white-space:nowrap">${t.toUpperCase()}</span><span style="flex:1;border-bottom:.2mm solid rgba(201,162,39,.5);height:3mm"></span></div>`).join('')}
  <div style="position:absolute;left:6mm;right:6mm;bottom:4mm;display:flex;justify-content:space-between;font:500 4.6pt Montserrat;color:rgba(239,230,207,.55);letter-spacing:.1em"><span>itorostore.com</span><span>WhatsApp 624 15 06 03</span></div></div>`;
const SELLO = `<div style="width:40mm;height:40mm;border-radius:50%;position:relative;background:radial-gradient(circle at 35% 30%,#262628,#0b0b0b);box-shadow:0 2mm 5mm rgba(0,0,0,.6),inset 0 0 0 .4mm rgba(201,162,39,.7),inset 0 0 0 1.6mm #0b0b0b,inset 0 0 0 1.8mm rgba(201,162,39,.45)">
  <div style="position:absolute;left:50%;top:8mm;transform:translateX(-50%)">${toro(17)}</div>
  <div style="position:absolute;left:0;right:0;top:26.5mm;text-align:center;font:600 4.6pt Cinzel;letter-spacing:.35em;padding-left:.35em" class="oro-txt">ITORO</div></div>`;

// Caja cerrada en 3D (CSS). Medidas en mm: 191 x 104 x 46.

// Version B: sin marco, con una curva dorada que cruza la tapa (doble linea foil).
const CURVA = `<svg viewBox="0 0 191 104" preserveAspectRatio="none" style="position:absolute;inset:0;width:100%;height:100%" xmlns="http://www.w3.org/2000/svg">
  <defs><linearGradient id="cv" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#8a6a16"/><stop offset=".3" stop-color="#e3c46a"/><stop offset=".5" stop-color="#fbefc0"/>
    <stop offset=".7" stop-color="#c39a2a"/><stop offset="1" stop-color="#8f6c19"/></linearGradient></defs>
  <path d="M38 0 C 22 40, 60 92, 191 99" fill="none" stroke="url(#cv)" stroke-width="1.1"/>
  <path d="M33.5 0 C 17 42, 56 95.5, 191 102" fill="none" stroke="url(#cv)" stroke-width=".35" opacity=".85"/></svg>`;
const TAPA_B = `<div class="tapa"><div class="uv"></div>${CURVA}
  <div class="emb" style="left:58%;top:20mm">${toro(42)}</div>${marca(64).replace('class="marca"', 'class="marca" style="left:16%"')}</div>`;

const L = 191, W = 104, H = 46;
const renderCaja = (png) => `<div class="escena" style="left:118mm;top:22mm;width:170mm;height:170mm;perspective:5200px">
  <div style="position:absolute;left:26mm;top:100mm;width:140mm;height:24mm;border-radius:50%;background:radial-gradient(closest-side,rgba(0,0,0,.85),rgba(0,0,0,0));filter:blur(3mm)"></div>
  <div class="caja3d" style="left:-14mm;top:20mm;width:${L}mm;height:${W}mm;transform:rotateX(50deg) rotateZ(16deg) scale(.74)">
    <div class="cara" style="left:0;top:0;width:${L}mm;height:${W}mm;transform:translateZ(${H}mm)"><img src="${png}" style="width:${L}mm;height:${W}mm;display:block;border-radius:1.2mm">
      <div style="position:absolute;inset:0;border-radius:1.2mm;background:linear-gradient(125deg,rgba(255,255,255,.10),rgba(255,255,255,0) 35%,rgba(255,255,255,0) 70%,rgba(255,255,255,.05))"></div></div>
    <div class="cara" style="left:0;top:${W}mm;width:${L}mm;height:${H}mm;transform-origin:top;transform:translateZ(${H}mm) rotateX(-90deg);background:linear-gradient(180deg,#141415,#060606)">
      <div style="position:absolute;left:0;right:0;top:3.2mm;height:.25mm;background:rgba(255,255,255,.06)"></div>
      <div style="position:absolute;left:0;right:0;top:22mm;text-align:center;font:600 8.5pt Cinzel;letter-spacing:.55em;padding-left:.55em" class="oro-txt">ITORO STORE</div></div>
    <div class="cara" style="left:${L}mm;top:0;width:${H}mm;height:${W}mm;transform-origin:left;transform:translateZ(${H}mm) rotateY(90deg);background:linear-gradient(90deg,#0c0c0d,#1b1b1d)">
      <div style="position:absolute;top:0;bottom:0;left:3.2mm;width:.25mm;background:rgba(255,255,255,.05)"></div>
      <div style="position:absolute;left:50%;top:50%;transform:translate(-50%,-50%) rotate(90deg)">${toro(16)}</div></div>
  </div></div>`;

(async () => {
const head = fs.readFileSync(path.join(DIR, 'plantilla.html'), 'utf8').split('<body>')[0];
const b0 = await chromium.launch(); const p0 = await b0.newPage({ deviceScaleFactor: 4 });
async function shot(markup) { await p0.setContent(head + '<body style="background:transparent">' + markup + '</body></html>', { waitUntil: 'networkidle' }); await p0.evaluate(() => document.fonts.ready); await p0.waitForTimeout(400); return 'data:image/png;base64,' + (await (await p0.$('.tapa')).screenshot({ omitBackground: true })).toString('base64'); }
await p0.evaluate(() => document.fonts.ready); await p0.waitForTimeout(500);
const TAPA_PNG = await shot(TAPA); const TAPA_B_PNG = await shot(TAPA_B); await b0.close();
let html = fs.readFileSync(path.join(DIR, 'plantilla.html'), 'utf8')
  .replace('{{RENDER_CERRADA}}', renderCaja(TAPA_PNG)).replace('{{RENDER_CERRADA_B}}', renderCaja(TAPA_B_PNG)).replace('{{TAPA_B}}', TAPA_B)
  .split('{{INTERIOR}}').join(INTERIOR)
  .replace('{{TAPA}}', TAPA)
  .replace('{{BANDEJA_A_CON_PHONE}}', bandejaA(true))
  .replace('{{BANDEJA_A}}', bandejaA(false)).replace('{{BANDEJA_A_INF}}', BANDEJA_A_INF.replace('margin-top:6mm',''))
  .replace('{{BANDEJA_B}}', BANDEJA_B)
  .replace('{{TARJETA_FRENTE}}', TARJETA_FRENTE)
  .replace('{{TARJETA_DORSO}}', TARJETA_DORSO)
  .replace('{{SELLO}}', SELLO);
fs.writeFileSync(path.join(DIR, 'dossier.html'), html);

  const br = await chromium.launch();
  const pg = await br.newPage({ viewport: { width: 1123, height: 794 }, deviceScaleFactor: 2 });
  await pg.goto('file://' + path.join(DIR, 'dossier.html'), { waitUntil: 'networkidle' });
  await pg.evaluate(() => document.fonts.ready);
  await pg.waitForTimeout(800);
  await pg.pdf({ path: path.join(OUT, 'ITORO-packaging-dossier.pdf'), width: '297mm', height: '210mm', printBackground: true });
  const pages = await pg.$$('section.page');
  for (let i = 0; i < pages.length; i++) await pages[i].screenshot({ path: path.join(OUT, `pagina-${i + 1}.png`) });
  await br.close();
  console.log('ok', pages.length);
})();
