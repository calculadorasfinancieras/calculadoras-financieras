# Calculadoras financieras (calculadorasdefinanzas.com)

- Web estática generada con `python3 src/build.py` desde `src/template.html` (calculadoras generales, array `C`), `src/calcs/*.js` (calculadoras por país, una por archivo), `src/build.py` (textos, países, páginas legales) y `src/guias.py` (guías). No edites a mano los `index.html` generados.
- Se publica sola en GitHub Pages al hacer push a `main`; GitHub Actions repite las pruebas antes de desplegar y avisa a los buscadores por IndexNow.
- Antes de cualquier cambio publicable: `node tools/check_calcs.js` y `python3 tools/smoke.py` deben decir OK.
- La fábrica (tanda diaria) sigue `FABRICA.md`: ritmo escalonado según `fabrica/ritmo.json`: 5 calculadoras al día desde el 17/12/2026 aunque AdSense aún no muestre anuncios, y después 10 y 20 al día semana a semana si las visitas de Google no caen y se cumplen las condiciones de FABRICA.md (decisiones del dueño del 14 y 17/12/2026; una sola tanda por ejecución), freno de seguridad si caen las visitas, cifras legales solo de fuentes oficiales, y se publica directamente en `main` si todas las pruebas pasan (decisión del dueño del 12/12/2026). La cola está en `fabrica/cola.json`.
