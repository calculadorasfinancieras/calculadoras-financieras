#!/usr/bin/env node
// Comprueba todas las calculadoras de src/template.html sin navegador:
// - cada una tiene id, nombre, descripción y campos únicos
// - con los valores de ejemplo y con valores aleatorios razonables no devuelve NaN/Infinity
// - el id tiene página en src/build.py
// Uso: node tools/check_calcs.js   (sale con código 1 si algo falla)
const fs = require('fs');
const path = require('path');
const root = path.join(__dirname, '..');
const tpl = fs.readFileSync(path.join(root, 'src/template.html'), 'utf8');
const build = fs.readFileSync(path.join(root, 'src/build.py'), 'utf8');

let src = tpl.slice(tpl.indexOf("let cur='EUR'"), tpl.indexOf('let cal=C[0]'));
src = src.replace(/\{const g=\(navigator[^\n]*\n/, '\n').replace(/try\{const s=JSON[^\n]*\n/, '\n');
const {C} = new Function(src + '\nreturn {C};')();

const errors = [];
const bad = (x) => typeof x === 'number' && !Number.isFinite(x);
const scan = (obj, where) => {
  const s = JSON.stringify(obj, (k, v) => (bad(v) ? '__BAD__' : v));
  if (s.includes('__BAD__') || /NaN|Infinity/.test(s)) errors.push(`${where}: valor no numérico (NaN/Infinity)`);
};

const ids = new Set();
for (const c of C) {
  if (!c.id || !c.name || !c.desc || !Array.isArray(c.f) || typeof c.run !== 'function') { errors.push(`${c.id || '?'}: definición incompleta`); continue; }
  if (ids.has(c.id)) errors.push(`${c.id}: id repetido`);
  ids.add(c.id);
  if (!new RegExp(`^ "${c.id}": \\{`, 'm').test(build)) errors.push(`${c.id}: falta su página en PAGES de src/build.py`);
  const keys = c.f.map((f) => f[0]);
  if (new Set(keys).size !== keys.length) errors.push(`${c.id}: campos repetidos`);
  const def = Object.fromEntries(c.f.map(([k, , d]) => [k, d]));
  const runs = [['ejemplo', def]];
  for (let i = 0; i < 25; i++) {
    const v = {};
    for (const [k, , d, u] of c.f) {
      const span = u === '%' ? 2 : 3;
      v[k] = Math.max(0, d * (0.1 + Math.random() * span));
      if (u === 'años' || u === 'meses' || u === 'veces') v[k] = Math.max(1, Math.round(v[k]));
    }
    runs.push([`aleatorio ${i}`, v]);
  }
  runs.push(['ceros', Object.fromEntries(c.f.map(([k]) => [k, 0]))]);
  for (const [label, v] of runs) {
    try {
      const r = c.run(v);
      if (!r || typeof r.big !== 'string' || !Array.isArray(r.stats) || !Array.isArray(r.rows) || !r.chart) { errors.push(`${c.id} (${label}): resultado incompleto`); continue; }
      if (label !== 'ceros') scan({big: r.big, stats: r.stats, rows: r.rows, chart: r.chart}, `${c.id} (${label})`);
      if (r.rows.some((row) => row.length !== r.head.length)) errors.push(`${c.id} (${label}): filas y cabecera de la tabla no cuadran`);
    } catch (e) {
      errors.push(`${c.id} (${label}): error ${e.message}`);
    }
  }
}
for (const m of build.matchAll(/^ "([a-z0-9-]+)": \{\n  "title"/gm)) if (!ids.has(m[1])) errors.push(`${m[1]}: está en PAGES pero no en el array C`);

if (errors.length) { console.error('FALLOS:\n- ' + [...new Set(errors)].slice(0, 60).join('\n- ')); process.exit(1); }
console.log(`OK: ${C.length} calculadoras comprobadas (${[...ids].join(', ')})`);
