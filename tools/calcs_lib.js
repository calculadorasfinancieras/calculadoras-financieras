// Carga todas las calculadoras (array C de la plantilla + src/calcs/*.js) fuera del navegador.
// loadCalcs(moneda) -> {C, helpers:{fm,fm2,sym,pc}, metaErr, extraIds, metas}
const fs = require('fs');
const path = require('path');
const root = path.join(__dirname, '..');

function loadCalcs(cur = 'EUR') {
  const tpl = fs.readFileSync(path.join(root, 'src/template.html'), 'utf8');
  const build = fs.readFileSync(path.join(root, 'src/build.py'), 'utf8');
  let src = tpl.slice(tpl.indexOf("let cur='EUR'"), tpl.indexOf('let cal=C[0]'));
  src = src.replace("let cur='EUR'", () => `let cur=${JSON.stringify(cur)}`);
  src = src.replace(/\{const g=\(navigator[^\n]*\n/, '\n').replace(/try\{const s=JSON[^\n]*\n/, '\n');
  src = src.replace(/if\(document\.body[^\n]*\n/, '\n');
  const PAISES = [...build.matchAll(/^ "([a-z]{2})": \("/gm)].map((m) => m[1]).concat([...build.matchAll(/, "([a-z]{2})": \("/g)].map((m) => m[1]));
  const dir = path.join(root, 'src/calcs');
  const files = fs.existsSync(dir) ? fs.readdirSync(dir).filter((f) => f.endsWith('.js')).sort() : [];
  const metaErr = [], extraIds = new Set(), metas = {};
  const objs = files.map((f) => {
    const s = fs.readFileSync(path.join(dir, f), 'utf8');
    const m = s.match(/^\s*\/\*PAGE\s*(\{[\s\S]*?\})\s*PAGE\*\/\s*([\s\S]*)$/);
    if (!m) { metaErr.push(`${f}: falta el bloque PAGE`); return 'null'; }
    let meta; try { meta = JSON.parse(m[1]); } catch (e) { metaErr.push(`${f}: JSON del bloque PAGE no válido (${e.message})`); return 'null'; }
    const id = f.slice(0, -3); extraIds.add(id); metas[id] = meta;
    for (const k of ['pais', 'tema', 'title', 'desc', 'h1', 'intro', 'art', 'faq', 'fuentes', 'vigente']) if (!meta[k] || !meta[k].length) metaErr.push(`${id}: falta "${k}" en PAGE`);
    if (meta.pais && !PAISES.includes(meta.pais)) metaErr.push(`${id}: país "${meta.pais}" no está en PAISES de src/build.py`);
    const title = (meta.title || '').replace('{año}', '2026');
    if (title.length > 65) metaErr.push(`${id}: title de más de 65 caracteres`);
    if ((meta.desc || '').length < 110 || (meta.desc || '').length > 160) metaErr.push(`${id}: desc debe tener entre 110 y 160 caracteres`);
    if (!(meta.art || []).some((a) => a[0] === 'Ejemplo práctico')) metaErr.push(`${id}: falta el apartado "Ejemplo práctico"`);
    if ((meta.faq || []).length < 3) metaErr.push(`${id}: hacen falta al menos 3 preguntas frecuentes en "faq"`);
    const words = JSON.stringify([meta.intro, meta.art, meta.faq]).split(/\s+/).length;
    if (words < 400) metaErr.push(`${id}: texto corto (${words} palabras; mínimo 400)`);
    for (const fu of meta.fuentes || []) if (!/^https:\/\//.test(fu[1] || '')) metaErr.push(`${id}: fuente sin URL https`);
    return m[2].trim().replace(/[,;]\s*$/, '');
  });
  src = src.replace(/\n\/\*\{\{EXTRA\}\}\*\/\n/, () => (objs.length ? '\n,' + objs.join(',\n') + '\n' : '\n'));
  const out = new Function(src + '\nreturn {C,fm,fm2,sym,pc};')();
  return {C: out.C, helpers: out, metaErr, extraIds, metas, build};
}
module.exports = {loadCalcs};
