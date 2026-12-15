#!/usr/bin/env node
// Calcula con los valores de ejemplo el contenido inicial de cada calculadora (formulario, resultado, datos y tabla)
// para que llegue ya en el HTML: sin saltos al cargar (CLS) y con las cifras visibles para Google.
// Uso: node tools/prerender.js '{"id":"EUR",...}'  -> JSON {id: {t,d,big,bigl,form,stats,tbl,note}}
const {loadCalcs} = require('./calcs_lib');
const want = JSON.parse(process.argv[2] || '{}');
const esc = (s) => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
const byCur = {};
const out = {};
for (const [id, cur] of Object.entries(want)) {
  const L = (byCur[cur] ||= loadCalcs(cur));
  const cal = L.C.find((c) => c.id === id);
  if (!cal) continue;
  const {fm, sym} = L.helpers;
  const v = Object.fromEntries(cal.f.map(([k, , d]) => [k, d]));
  const r = cal.run(v);
  const f = (x, j) => (j && typeof x === 'number' ? fm(x) : x);
  out[id] = {
    t: esc(cal.name), d: esc(cal.desc), big: esc(r.big), bigl: esc(r.bigl),
    form: cal.f.map(([k, l, d, u, h]) => `<label>${esc(l)}<div class="f"><input id="in-${id}-${k}" name="${k}" type="number" inputmode="decimal" step="any" value="${d}"><span>${esc(u === '$' ? sym() : u)}</span></div>${h ? `<small class="h">${esc(h)}</small>` : ''}</label>`).join(''),
    stats: r.stats.map(([l, x]) => `<div><small>${esc(l)}</small><b>${esc(x)}</b></div>`).join(''),
    tbl: `<thead><tr>${r.head.map((h) => `<th>${esc(h)}</th>`).join('')}</tr></thead><tbody>${r.rows.map((row) => `<tr>${row.map((x, j) => `<td>${esc(f(x, j))}</td>`).join('')}</tr>`).join('')}</tbody>`,
    note: esc(r.note),
  };
}
process.stdout.write(JSON.stringify(out));
