#!/usr/bin/env node
// Comprueba todas las calculadoras de src/template.html sin navegador:
// - cada una tiene id, nombre, descripción y campos únicos
// - con los valores de ejemplo y con valores aleatorios razonables no devuelve NaN/Infinity
// - el id tiene página en src/build.py
// Uso: node tools/check_calcs.js   (sale con código 1 si algo falla)
const fs = require('fs');
const path = require('path');
const root = path.join(__dirname, '..');
const {C, metaErr, extraIds, metas, build} =require('./calcs_lib').loadCalcs('EUR');
const errors = [];
errors.push(...metaErr);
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

// Protección contra contenido duplicado o a escala (políticas de Google y AdSense):
// dos páginas de país no pueden compartir mucho texto. Se comparan secuencias de 5 palabras
// (los números cuentan como iguales, para pillar "misma página cambiando cifras y país").
const warnings = [];
const DUP_FAIL = 0.30, DUP_WARN = 0.20;
const norm = (s) => s.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/[0-9.,]+/g, '#')
  .replace(/[^a-zñ# ]+/g, ' ').split(/\s+/).filter(Boolean);
const shingles = (m) => {
  const w = norm(JSON.stringify([m.intro, m.art, m.faq]));
  const s = new Set();
  for (let i = 0; i + 5 <= w.length; i++) s.add(w.slice(i, i + 5).join(' '));
  return s;
};
const mids = Object.keys(metas);
const sh = Object.fromEntries(mids.map((i) => [i, shingles(metas[i])]));
for (let a = 0; a < mids.length; a++) for (let b = a + 1; b < mids.length; b++) {
  const A = sh[mids[a]], B = sh[mids[b]];
  if (!A.size || !B.size) continue;
  let n = 0;
  for (const x of A) if (B.has(x)) n++;
  const r = n / Math.min(A.size, B.size);
  const msg = `${mids[a]} y ${mids[b]} comparten el ${Math.round(r * 100)} % del texto`;
  if (r >= DUP_FAIL) errors.push(`${msg} (máximo ${DUP_FAIL * 100} %): reescribe una de las dos con lo que cambia de verdad en ese país`);
  else if (r >= DUP_WARN) warnings.push(msg);
}

// Cifras caducadas: una página con cifras legales sin revisar en más de un año engaña al usuario
// y es la clase de página que Google considera poco útil.
const MESES = ['enero', 'febrero', 'marzo', 'abril', 'mayo', 'junio', 'julio', 'agosto', 'septiembre', 'octubre', 'noviembre', 'diciembre'];
const now = new Date();
for (const id of mids) {
  const v = (metas[id].vigente || '').toLowerCase();
  const mm = v.match(new RegExp(`(${MESES.join('|')})\\s+(?:de\\s+)?(\\d{4})`));
  if (!mm) { errors.push(`${id}: "vigente" debe ser "mes de año" (p. ej. "enero de 2027")`); continue; }
  const months = (now.getFullYear() - Number(mm[2])) * 12 + now.getMonth() - MESES.indexOf(mm[1]);
  if (months > 13) errors.push(`${id}: cifras revisadas hace ${months} meses (${metas[id].vigente}); revisa la fuente oficial y actualiza "vigente"`);
  else if (months > 10) warnings.push(`${id}: cifras revisadas hace ${months} meses; toca revisarlas pronto`);
  // Cambio de año: el título dice el año en curso ({año}), así que las cifras tienen que ser las de este año.
  else if (Number(mm[2]) < now.getFullYear()) warnings.push(`${id}: CAMBIO DE AÑO: cifras revisadas en ${metas[id].vigente}; comprueba en la fuente oficial las de ${now.getFullYear()} (FABRICA.md, "Cambio de año")`);
}
// Fuentes del gobierno de cada país: cada calculadora por país cita al menos una fuente y todas
// son webs oficiales (dominios .gob/.gov, boletines oficiales, agencias tributarias, seguridad social,
// bancos centrales y supervisores). Una fuente no oficial bloquea la publicación.
const OFICIAL = /(^|\.)(gob|gov)(\.[a-z]{2})?$|(^|\.)(boe\.es|ine\.es|seg-social\.es|cnmv\.es|bde\.es|tesoro\.es|sii\.cl|spensiones\.cl|bcentral\.cl|cmfchile\.cl|elperuano\.pe|inegi\.org\.mx|banxico\.org\.mx|condusef\.gob\.mx|irs\.gov|ssa\.gov|banrep\.gov\.co|bcrp\.gob\.pe|comunidad\.madrid)$/;
for (const id of mids) {
  const f = metas[id].fuentes || [];
  if (!f.length) { errors.push(`${id}: faltan las fuentes oficiales del gobierno del país en PAGE`); continue; }
  for (const [nombre, url] of f) {
    let host = '';
    try { host = new URL(url).hostname.toLowerCase(); } catch (e) { errors.push(`${id}: URL de fuente no válida (${nombre})`); continue; }
    if (!OFICIAL.test(host)) errors.push(`${id}: la fuente "${nombre}" (${host}) no es una web oficial del gobierno; usa el boletín oficial, la ley o el organismo público`);
  }
}
// Búsqueda objetivo: la frase más buscada (Keyword Planner) que la página quiere ganar en Google
const normKw = (t) => String(t || '').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[^a-z0-9ñ ]+/g, ' ').replace(/\bcalcul(ar|adora|adoras|o|a)\b/g, 'calcul').replace(/\s+/g, ' ').trim();
for (const id of mids) {
  const m = metas[id], kw = normKw(m.busqueda);
  if (!kw) { warnings.push(`${id}: falta "busqueda" (frase objetivo con más búsquedas) en PAGE`); continue; }
  const words = kw.split(' ').filter((w) => w.length > 2 && !['de', 'del', 'la', 'el', 'los', 'las', 'en', 'para', 'con'].includes(w));
  const inT = (t) => words.every((w) => normKw(String(t || '').replace('{año}', String(new Date().getFullYear()))).includes(w));
  if (!inT(m.title)) warnings.push(`${id}: el title no contiene la búsqueda objetivo "${m.busqueda}"`);
  if (!inT(m.h1) && !inT(m.intro)) warnings.push(`${id}: ni el h1 ni la intro contienen la búsqueda objetivo "${m.busqueda}"`);
}
if (warnings.length) console.log('AVISOS:\n- ' + warnings.join('\n- '));

if (errors.length) { console.error('FALLOS:\n- ' + [...new Set(errors)].slice(0, 60).join('\n- ')); process.exit(1); }
console.log(`OK: ${C.length} calculadoras comprobadas (${[...ids].join(', ')})`);
