# Calculadoras financieras (calculadorasdefinanzas.com)

- Web estática generada con `python3 src/build.py` desde `src/template.html` (calculadoras, array `C`), `src/build.py` (textos, páginas legales) y `src/guias.py` (guías). No edites a mano los `index.html` generados.
- Se publica sola en GitHub Pages al hacer push a `main`.
- Antes de cualquier cambio publicable: `node tools/check_calcs.js` y `python3 tools/smoke.py` deben decir OK.
- La ronda semanal de nuevas calculadoras y guías sigue `FABRICA.md`: todo va en una rama `fabrica/…` con PR y no se fusiona sin el visto bueno del dueño.
