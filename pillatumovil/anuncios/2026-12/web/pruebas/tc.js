// uso: node tc.js CARPETA_TEMA salida.json
const { themeCheckRun } = require('@shopify/theme-check-node');
(async () => {
  const root = require('path').resolve(process.argv[2]);
  const r = await themeCheckRun(root, undefined, () => {});
  const offenses = (r.offenses || r).map(o => ({ check: o.check, sev: o.severity, uri: o.uri.replace('file://' + root + '/', ''), msg: o.message, line: o.start && o.start.line }));
  require('fs').writeFileSync(process.argv[3], JSON.stringify(offenses, null, 1));
  const cnt = {};
  for (const o of offenses) { const k = ['ERROR','WARN','INFO'][o.sev] || o.sev; cnt[k] = (cnt[k] || 0) + 1; }
  console.log(offenses.length, 'offenses', JSON.stringify(cnt));
})().catch(e => { console.error(e); process.exit(1); });
