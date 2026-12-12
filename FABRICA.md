# Fábrica de calculadoras

Manual de la ronda semanal que analiza los datos de calculadorasdefinanzas.com y prepara calculadoras y guías nuevas. Lo ejecuta Claude cada lunes; también sirve para hacerlo a mano.

## Reglas fijas

- **Nada se publica sin aprobación.** Todo se prepara en una rama `fabrica/AAAA-MM-DD` con un pull request a `main`. Publicar = fusionar el PR (el despliegue a GitHub Pages es automático desde `main`).
- **Máximo por ronda:** 2 calculadoras nuevas y 4 guías nuevas. Menos si no hay ideas con datos o argumentos que lo justifiquen.
- **Una ronda sin buenas ideas no construye nada.** Se envía el informe igualmente.
- **Calidad antes que cantidad:** cada calculadora resuelve una pregunta concreta de alguien que busca en Google, con un resultado claro, gráfico/tabla y un texto explicativo con un ejemplo práctico.
- **Cifras legales y fiscales** (IRPF, cotizaciones, ITP, límites legales…): solo de fuentes oficiales (BOE, Agencia Tributaria, Seguridad Social, Banco de España, CNMV), citadas en el informe del PR, con el año al que se refieren. Si no se pueden verificar, esa calculadora no se hace.
- **Sin asesoramiento:** no se recomiendan productos ni entidades concretas.
- No se tocan las páginas legales, la medición (GTM, eventos), AdSense ni el dominio sin que el dueño lo pida.

## 1. Datos (Supermetrics, conector "Supermetrics Marketing Analytics")

Cuentas: GA4 `569398550`, Search Console `sc-domain:calculadorasdefinanzas.com`, AdSense `ca-pub-2653976190798275`. Zona horaria `Europe/Madrid`.

| Qué | ds_id | fields | rango |
|---|---|---|---|
| Búsquedas que nos muestran | GW (report_type STANDARD) | `query,pagepath,impressions,clicks,position` | last_28_days |
| Uso de cada calculadora | GAWA (Default), filtro `eventName == calculator_use` | `pagePath,eventCount` | last_28_days |
| Visitas por página | GAWA (Default) | `pagePath,screenPageViews,activeUsers,averageSessionDuration` | last_28_days |
| Ingresos por página | ADM | `date,earnings_eur,page_views,page_views_rpm` (y por URL si hay canal de URL) | last_28_days |

La respuesta de `data_query` viene en `data.data` como tabla (fila 0 = nombres) y se mapea con `requested_field_ids`. Si `status` no es `completed`, llamar a `get_async_query_results`.

## 2. Decidir qué construir

Puntuación de cada idea (más alto = mejor):

1. **Demanda vista en Search Console** (peso alto): búsquedas con impresiones que no tienen una página que las responda bien (posición > 10 o la página que sale no trata ese tema). Agrupar búsquedas parecidas en un tema.
2. **Éxito de lo parecido** (peso medio): si una calculadora tiene mucho uso (`calculator_use` / páginas vistas) o RPM alto, las variantes cercanas a ella puntúan más.
3. **Backlog** (peso bajo, sirve cuando aún no hay datos): ideas de la lista de abajo, en orden.
4. Penalizar ideas que dependan de cifras legales que cambian cada año (más mantenimiento) o que dupliquen una calculadora existente; mejor añadir campos o una guía.

Para guías: preguntas con impresiones (Search Console) cercanas a una calculadora existente, o dudas que surgen al usarla. Cada guía enlaza a su calculadora.

### Backlog inicial (sin datos todavía)

1. Amortizar hipoteca: reducir cuota o reducir plazo (comparativa).
2. Fondo de emergencia: cuántos meses de gastos y cuánto ahorrar al mes.
3. Presupuesto 50/30/20 a partir del sueldo neto.
4. Aportaciones periódicas (DCA) frente a aportar todo de golpe.
5. Interés simple.
6. TAE real de un préstamo con comisiones.
7. Coste total de financiar un coche.
8. Ahorro para la entrada de una vivienda.
9. Sueldo neto mensual a partir del bruto anual (12 o 14 pagas) — requiere tablas IRPF y cotizaciones oficiales del año; solo con fuentes verificadas.
10. Rentabilidad por dividendo y renta pasiva.

Al construir una idea del backlog, tacharla aquí en el mismo PR.

## 3. Cómo se añade una calculadora

1. **Lógica y campos:** añadir un objeto al array `C` en `src/template.html`, con el mismo formato que los demás:
   `{id, name, desc, f:[[clave, etiqueta, valor_ejemplo, unidad]], run(v){… return {big, bigl, stats, chart, head, rows, note}}}`.
   Unidades: `'$'` (moneda elegida), `'%'`, `'años'`, `'meses'`, `'veces'`. Reutilizar `grow`, `fm`, `fm2`, `pc`, `rowsChart`.
2. **Página:** añadir su entrada en `PAGES` de `src/build.py` (title ≤ 65 caracteres con la búsqueda principal, desc ≤ 160, h1, intro y `art` con 2–3 apartados y un **"Ejemplo práctico"** cuyas cifras salgan de ejecutar `run` con los valores de ejemplo).
3. **Guías:** en `src/guias.py`, con `calc` apuntando a la calculadora. Cifras siempre calculadas con el código, nunca a mano.
4. Ejecutar `python3 src/build.py` (regenera páginas, menú, sitemap, enlaces).

## 4. Verificación (obligatoria antes del PR)

```bash
python3 src/build.py
node tools/check_calcs.js          # lógica de todas las calculadoras
python3 tools/smoke.py --shots /tmp/capturas --only /nueva-calculadora/ /guias/nueva-guia/
```

Las dos pruebas deben decir `OK`. Mirar las capturas (escritorio y móvil) antes de abrir el PR.

## 5. Pull request y aviso

- Rama `fabrica/AAAA-MM-DD`, un commit por pieza.
- Descripción del PR: datos que motivaron cada pieza (búsquedas, impresiones, uso), qué se ha construido, fuentes oficiales si las hay, resultado de las pruebas.
- Avisar al dueño con un resumen corto y las capturas, y preguntar si fusiona el PR. Solo con su "sí" se fusiona.

## Informe semanal (aunque no se construya nada)

- Visitas, sesiones y páginas vistas de la semana frente a la anterior.
- Calculadoras más usadas y páginas con más búsquedas.
- Búsquedas con impresiones y sin página propia (oportunidades).
- Ingresos de AdSense (cuando los haya).
- Qué se propone construir y por qué.
