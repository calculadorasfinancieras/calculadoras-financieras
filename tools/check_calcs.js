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
src = src.replace(/if\(document\.body[^\n]*\n/, '\n');
// calculadoras de la fábrica (src/calcs/<id>.js): se añaden al array C y se revisa su bloque PAGE
const PAISES = [...build.matchAll(/^ "([a-z]{2})": \("/gm)].map((m) => m[1]).concat([...build.matchAll(/, "([a-z]{2})": \("/g)].map((m) => m[1]));
const extraDir = path.join(root, 'src/calcs');
const extras = fs.existsSync(extraDir) ? fs.readdirSync(extraDir).filter((f) => f.endsWith('.js')).sort() : [];
const metaErr = [], extraIds = new Set();
const objs = extras.map((f) => {
  const s = fs.readFileSync(path.join(extraDir, f), 'utf8');
  const m = s.match(/^\s*\/\*PAGE\s*(\{[\s\S]*?\})\s*PAGE\*\/\s*([\s\S]*)$/);
  if (!m) { metaErr.push(`${f}: falta el bloque PAGE`); return 'null'; }
  let meta; try { meta = JSON.parse(m[1]); } catch (e) { metaErr.push(`${f}: JSON del bloque PAGE no válido (${e.message})`); return 'null'; }
  const id = f.slice(0, -3); extraIds.add(id);
  for (const k of ['pais', 'title', 'desc', 'h1', 'intro', 'art', 'fuentes', 'vigente']) if (!meta[k] || !meta[k].length) metaErr.push(`${id}: falta "${k}" en PAGE`);
  if (meta.pais && !PAISES.includes(meta.pais)) metaErr.push(`${id}: país "${meta.pais}" no está en PAISES de src/build.py`);
  if ((meta.title || '').length > 70) metaErr.push(`${id}: title de más de 70 caracteres`);
  if ((meta.desc || '').length > 165) metaErr.push(`${id}: desc de más de 165 caracteres`);
  if (!(meta.art || []).some((a) => a[0] === 'Ejemplo práctico')) metaErr.push(`${id}: falta el apartado "Ejemplo práctico"`);
  for (const fu of meta.fuentes || []) if (!/^https:\/\//.test(fu[1] || '')) metaErr.push(`${id}: fuente sin URL https`);
  return m[2].trim().replace(/[,;]\s*$/, '');
});
src = src.replace(/\n\/\*\{\{EXTRA\}\}\*\/\n/, () => (objs.length ? '\n,' + objs.join(',\n') + '\n' : '\n'));
const {C} = new Function(src + '\nreturn {C};')();

const errors = [];
if (typeof metaErr !== 'undefined') errors.push(...metaErr);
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
  if (!extraIds.has(c.id) && !new RegExp(`^ "${c.id}": \\{`, 'm').test(build)) errors.push(`${c.id}: falta su página en PAGES de src/build.py`);
  const keys = c.f.map((f) => f[0]);
  if (new Set(keys).size !== keys.length) errors.push(`${c.id}: campos repetidos`);
  const def = Object.fromEntries(c.f.map(([k, , d]) => [k, d]));
  const runs = [['ejemplo', def]];
  for (let i = 0; i < 25; i++) {
    const v = {};
    for (const [k, , d, u] of c.f) {
      const span = u === '%' ? 2 : 3;
      v[k] = Math.max(0, d * (0.1 + Math.random() * span));
      if (u === 'años' || u === 'meses' || u === 'veces' || u === 'días') v[k] = Math.max(1, Math.round(v[k]));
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
