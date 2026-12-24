# Fábrica de calculadoras

Manual de la tanda diaria que amplía calculadorasdefinanzas.com, al estilo de las "fábricas de Claude": una cola de ideas que se alimenta de los datos, se construye, se prueba, se publica sola y se avisa a los buscadores. Lo ejecuta Claude cada día como tarea programada; también sirve para hacerlo a mano.

## Reglas fijas

- **Publicación automática solo si todo pasa las pruebas.** Si `check_calcs.js` o `smoke.py` fallan, la pieza no se publica: se arregla o se descarta y se anota en el informe. GitHub Actions vuelve a pasar las pruebas antes de desplegar, así que un fallo nunca llega a la web.
- **Ritmo escalonado (decisiones del dueño del 14, 17 y 19/12/2026).** El máximo de calculadoras nuevas por ejecución depende de `fabrica/ritmo.json`:
  - **10 al día (y 1 guía)** desde el 20/12/2026, aunque AdSense aún no muestre anuncios (decisión del dueño del 19/12/2026; antes eran 5). Se publican en lotes de 5. Misma estructura y mismas reglas de calidad que hasta ahora: búsqueda objetivo, top 3 analizado, fuentes oficiales, pruebas y mejoras de páginas existentes.
  - Cuando AdSense ya muestre anuncios (en Supermetrics `ADM`, `individual_ad_impressions` > 0 algún día), la tanda anota esa fecha en `adsense_activo_desde` y una semana después puede subir a **20 al día** (desde ese momento, hasta 4 guías por tanda).
  - Solo se sube de escalón si en la semana anterior los clics de Google no bajaron frente a la anterior y no saltó el freno de seguridad. Si salta el freno, se vuelve al escalón anterior (`nivel` en `ritmo.json`) y se anota el motivo en `historial`.
  - **Condición extra para subir (decisión del dueño del 17/12/2026):** además, al menos el 60 % de las calculadoras publicadas hace más de 3 semanas tienen que tener impresiones en Search Console (últimos 28 días). Si no se cumple, se mantiene el escalón y la tanda dedica el tiempo sobrante a mejorar las páginas que ya existen (apartado 3b). Una web nueva de finanzas que publica mucho y Google no indexa es la que acaba frenada entera.
  - **Primero España y México (decisión del dueño del 17/12/2026):** mientras la web tenga menos de 200 clics de Google a la semana, al menos 2 de cada 3 calculadoras nuevas son de España, de México o generales, que es donde Google ya está respondiendo. Los demás países solo entran con demanda medida (Keyword Planner o impresiones en Search Console) o por el calendario de temporadas.
  - **Estados Unidos en español (decisión del dueño del 23/12/2026):** cada tanda puede dedicar 1 de cada 10 calculadoras nuevas a hispanos que viven en EE. UU. (impuestos federales con el IRS, reembolso de impuestos, impuesto de trabajo por cuenta propia con formulario 1099, Seguro Social, salario por hora a anual, horas extra con la ley federal FLSA...), con fuentes solo de .gov (IRS, SSA, Departamento de Trabajo) y la demanda medida en Keyword Planner con `location` de EE. UU. e idioma español. Prioridad de enero a abril, que es la temporada de impuestos allí. Ojo: las "visitas" de EE. UU. que marca GA4 como tráfico directo suelen ser robots y centros de datos, no gente; para decidir vale lo que diga Search Console (impresiones y clics desde EE. UU.), no GA4.
  - Una sola tanda por ejecución: aunque sobre tiempo, no se empieza otra. Con 20 al día la tanda puede durar horas; si no da tiempo, se publica lo que esté listo y verificado. Nunca se rellena con páginas flojas o duplicadas para llegar al número: publicar muchas páginas de golpe es lo que Google castiga como "contenido a escala" (*scaled content abuse*).
- **Freno de seguridad.** No se publica nada nuevo en la tanda (solo mantenimiento y mejoras) si pasa cualquiera de estas cosas, y se avisa al dueño en el informe:
  - Los clics de Google de los últimos 7 días caen más del 40 % frente a los 7 anteriores (con al menos 50 clics en la semana anterior).
  - Más de la mitad de las calculadoras de país publicadas hace más de 8 semanas no tienen ni una impresión en Search Console (señal de que Google no las quiere: primero mejorar las que hay).
  - El dueño avisa de un correo de Google, una acción manual en Search Console o un aviso en el Centro de políticas de AdSense.
- **Mantenimiento antes que crecer.** En cada tanda se revisan primero los avisos de `check_calcs.js` ("cifras revisadas hace N meses"): se comprueba la fuente oficial, se actualiza la cifra y la fecha `vigente`. Una página con cifras de hace más de 13 meses hace fallar las pruebas y bloquea la publicación de toda la web hasta que se revisa.
- **Utilidad real antes que palabras.** Cada página nueva tiene que resolver algo que la competencia no resuelve (un dato que nadie pide, un caso, una tabla). Nunca se alarga el texto con relleno para llegar a las 400 palabras.
- **Cifras legales y fiscales solo de fuentes oficiales** del país (boletín/diario oficial, ley consolidada, agencia tributaria, seguridad social, banco central, ministerio de trabajo). Cada calculadora de país cita sus fuentes con URL en el bloque `PAGE` y la fecha de revisión en `vigente`. Si una cifra no se puede verificar en una fuente oficial, esa calculadora no se hace y vuelve a la cola como "bloqueada". **Decisión del dueño (14/12/2026): cada calculadora se basa en el gobierno de su país.** Todas las fuentes citadas tienen que ser webs oficiales del gobierno o de organismos públicos de ese país (dominios .gob/.gov, BOE, Seguridad Social, SII, El Peruano, INEGI, Banxico, IRS…); nunca periódicos, blogs, bancos privados ni otras calculadoras. `tools/check_calcs.js` lo comprueba y bloquea la publicación si una fuente no es oficial; si hace falta un organismo público con dominio propio que no esté en la lista `OFICIAL`, se añade solo tras comprobar que es público.
- **Cada página es distinta de verdad:** una variante por país solo existe si cambia algo real (ley, tasa, tramos, prestación, plazos). Copiar la misma calculadora cambiando solo el nombre del país está prohibido (Google lo trata como contenido duplicado y AdSense lo rechaza). `check_calcs.js` lo comprueba solo: si dos páginas comparten el 30 % o más del texto (secuencias de 5 palabras, con las cifras contadas como iguales) la prueba falla; a partir del 20 % avisa y conviene reescribir.
- **Sin asesoramiento:** no se recomiendan productos ni entidades concretas en los textos ni en los resultados.
- **Afiliados (decisión del dueño del 14/12/2026):** solo en el recuadro "Enlaces patrocinados" que genera `src/build.py` a partir de `fabrica/afiliados.json`, con programas ya aprobados en financeAds o Awin y adecuados al tema de la calculadora (hipotecas en las de hipoteca, cuentas y depósitos en las de ahorro, inversión en las de inversión). Enlaces siempre con `rel="sponsored nofollow"`. La fábrica no se da de alta en redes ni programas por su cuenta: propone al dueño los programas nuevos que encajen y él los solicita.
- **Anuncios solo en páginas con contenido propio** (calculadoras y guías). Las páginas legales, contacto, índices de país, índice de guías y 404 no llevan el script de AdSense (`sin_anuncios` en `src/build.py`); las páginas nuevas de ese tipo tampoco.
- No se tocan las páginas legales, la medición (GTM, eventos), AdSense, el dominio ni el diseño general sin que el dueño lo pida.
- El dueño puede pedir en cualquier momento que se retire o cambie algo: se hace en la siguiente tanda.

## Objetivo: salir el primero en Google

Cada página se construye y se mejora para ganar **una búsqueda concreta** (la "búsqueda objetivo") y sus variantes. Es la prioridad de la fábrica después de la calidad y las cifras oficiales.

1. **Elegir la búsqueda que se puede ganar.** Con Keyword Planner, la variante con más búsquedas al mes; pero si en los 10 primeros resultados (WebSearch) solo hay bancos, ministerios y medios muy grandes, apuntar también a una variante más concreta con menos competencia ("simulador plazo fijo 30 días", "cuota hipoteca 150.000 euros") y cubrirla en un apartado o una guía.
2. **Guardarla en la página:** campo `"busqueda"` del bloque `PAGE` (por ejemplo `"busqueda": "simulador plazo fijo"`). `check_calcs.js` avisa si el `title`, el `h1` o la `intro` no la contienen.
3. **Ganar a los 3 primeros resultados:** antes de escribir, leer los 3 primeros (WebFetch) y anotar qué datos piden, qué preguntas responden y qué les falta. La página tiene que tener todo eso y al menos una cosa más (un caso con cifras reales, una tabla comparativa, una pregunta que ellos no responden, un dato oficial más reciente), sin copiar textos.
4. **Responder arriba:** la calculadora y el resultado primero; la respuesta directa a la búsqueda en la `intro` (una frase con el dato clave: "El IVA general en México es del 16 %"), para optar al fragmento destacado de Google.
5. **Enlaces internos hacia la página:** desde su página de país, desde 2–3 calculadoras o guías relacionadas y, si está entre las más buscadas, desde la lista `TOP`.
   - Desde el 19/12/2026 `build.py` lo hace en parte solo: cada calculadora de país enlaza las guías de su país ("Guías relacionadas"), cada guía enlaza primero las de su país o tema ("Otras guías") y "Más calculadoras para…" pone primero las de `TOP`.
   - `TOP` (enlazada desde todas las páginas) admite guías con la forma `"guias/<slug>"`. En la pasada semanal, mete en `TOP` las páginas con más búsquedas medidas en Keyword Planner que ya están en posiciones 4–20: es lo que más rápido las sube a la primera página. Deja anotado al lado el volumen y la fecha de la medición.
6. **Seguimiento semanal de posiciones** (los lunes, o en la primera tanda de la semana): con Search Console (`query,pagepath,impressions,clicks,position`, 28 días) comprobar la posición de cada búsqueda objetivo:
   - Posición 1–3: no tocar salvo para actualizar cifras.
   - Posición 4–10: mejorar `title`/`desc` para ganar clics y añadir lo que tengan los que van por delante.
   - Posición 11–30: ampliar la página con lo que pide la búsqueda (apartado, preguntas frecuentes, ejemplo) y sumar enlaces internos.
   - Sin aparecer tras 4 semanas: revisar si la búsqueda elegida era demasiado difícil y cambiar a una variante más concreta.
   Anotar en el informe las 5 búsquedas que más han subido y las 5 que más cerca están del top 3.

## Revisión de la competencia (decisión del dueño del 21/12/2026)

Además de analizar los 3 primeros resultados al crear una página (punto 3 de arriba), **cada tanda revisa 2 páginas ya publicadas** frente a su competencia y las mejora. No cuenta para el límite de calculadoras nuevas del escalón.

1. **Qué páginas:** primero las de más búsquedas al mes (Keyword Planner) que están en posiciones 4–40 de su búsqueda objetivo; después el resto, por turnos, sin repetir una página revisada hace menos de 6 semanas. `fabrica/competencia.json` guarda el historial.
2. **Con quién se compara:** los 3–5 primeros resultados de Google para la búsqueda objetivo (WebSearch y WebFetch), dejando fuera ministerios y bancos si no son calculadoras.
3. **Qué se mira**, en una lista: qué datos piden, qué resultados dan (desglose, tabla, gráfico, paso a paso), opciones que nosotros no tenemos (periodos, regímenes, cálculo inverso de neto a bruto, comparación con el año anterior, cálculo anual), qué preguntas responden, si sus cifras están al día y cómo se ve en el móvil.
4. **Qué se hace:** añadir a nuestra página lo que les sirve a los usuarios y nos falta (una opción nueva en la calculadora, una pregunta frecuente, una tabla, un ejemplo), con cifras de fuente oficial y sin copiar textos. Si un competidor tiene cifras viejas o un error, no se dice en la página: se apunta en `competencia.json` como ventaja nuestra y se refuerza en la `intro` que nuestras cifras son las vigentes.
5. **Pruebas:** la opción nueva se prueba a mano con varios valores (también los extremos) además de `check_calcs.js` y `smoke.py`, y el ejemplo práctico tiene que seguir cuadrando.
6. **Registro:** una entrada por página en `fabrica/competencia.json` (`id`, `fecha`, `busqueda`, `competidores` (URL), `nos_faltaba`, `les_falta`, `hecho`), y una línea en el resumen al dueño.

## Cambio de año (decisión del dueño del 17/12/2026, prioridad máxima en diciembre, enero y febrero)

Los títulos dicen el año en curso (`{año}`), así que el 1 de enero todas las páginas pasan a decir "2027". Si las cifras siguen siendo las de 2026, la página engaña y pierde puestos frente a la competencia que ya ha actualizado. `fabrica/temporadas.json` → `cambio_de_anio` dice qué cambia en cada país, quién lo publica y qué páginas afecta.

1. **Del 15 de diciembre al último día de febrero**, cada tanda empieza por aquí, antes de las calculadoras nuevas: buscar en la fuente oficial de cada país si ya se ha publicado la cifra del año nuevo (salario mínimo, UMA, UVT, UIT, tablas de ISR/IRPF, bases de cotización, tramos del IRS…).
2. Cifra publicada → actualizar la calculadora (valores en `run`, textos, ejemplo práctico recalculado ejecutando `run`, preguntas frecuentes), la fuente oficial nueva y `vigente`. Si la cifra nueva entra en vigor más tarde (la UMA de México el 1 de febrero), la página explica las dos y la calculadora usa la que está en vigor ese día.
3. Cifra aún no publicada a 1 de enero → la página lo dice claramente arriba ("La cifra de 2027 aún no se ha publicado en el DOF; mientras tanto se usa la de 2026") y se revisa en cada tanda hasta que salga.
4. Páginas cuyas cifras no cambian (por ejemplo tipos de IVA) → comprobar en la fuente oficial que siguen vigentes y poner `vigente` del mes actual.
5. `check_calcs.js` avisa ("CAMBIO DE AÑO") de cada página con `vigente` del año anterior; el informe de la tanda lista las que quedan pendientes. El objetivo es tenerlas todas revisadas antes del 31 de enero.
6. Las guías con el año en el título (p. ej. "Tabla ISR 2026") tienen su versión del año nuevo en cuanto la fuente oficial la publique; la del año anterior enlaza a la nueva.

## Calendario de temporadas (decisión del dueño del 17/12/2026)

Casi todo lo que buscamos es estacional (aguinaldo en noviembre-diciembre, renta en abril, prima en junio y diciembre…). `fabrica/temporadas.json` → `temporadas` dice, por país y tema, los meses de pico y los meses en que hay que prepararlo (4-8 semanas antes).

- Al empezar cada tanda, mirar qué temporadas están en su mes de `preparar`: sus páginas pasan delante en la mejora del apartado 3b (cifras revisadas, título con la búsqueda de temporada, preguntas frecuentes de esa época, enlaces desde la portada del país) y las que tengan `"paginas": []` suben a lo alto de la cola como idea nueva (+40 de prioridad).
- En los meses de `pico` no se cambia nada grande de esas páginas (solo cifras y errores): Google tiene que verlas estables cuando más se buscan.
- Si Search Console enseña un pico que no está en el calendario, se añade.

## 1. Datos

### Desde el 26/12/2026: Windsor.ai (decisión del dueño del 24/12/2026)

La prueba de Supermetrics caduca el 26/12/2026 y el dueño no la paga. Los datos de Search Console se leen con el conector **Windsor.ai** (plan gratis: 1 sola fuente, que es Search Console; no conectar otras fuentes, que el plan no lo permite).

- `get_fields` / `get_data` con `connector: "searchconsole"`, `accounts: ["sc-domain:calculadorasdefinanzas.com"]`.
- Campos: `date`, `query`, `pagepath`, `page`, `country`, `device`, `impressions`, `clicks`, `ctr`, `position` (la posición no se suma: se pide sin desglose para el total).
- Rangos con `date_preset` (`last_7d`, `last_28d`) o `date_from`/`date_to`. El plan gratis solo guarda los últimos 30 días: para comparar semanas basta.
- Si la llamada vuelve `pending`, se repite igual hasta que llegue.
- Equivalencias con la tabla de abajo: "Búsquedas que nos muestran" = `query,pagepath,impressions,clicks,position` con `last_28d`; "Visitas desde Google por página" = `pagepath,clicks,impressions` con `last_7d`.
- **Sin Supermetrics no hay** GA4, AdSense, Bing ni Keyword Planner:
  - AdSense: lo vigila la tarea "Revisión AdSense" desde Chrome; la tanda no lo consulta y no sube a 20 al día hasta que el dueño confirme que AdSense ya muestra anuncios.
  - Volúmenes de búsqueda: sin Keyword Planner, la prioridad de las ideas nuevas sale de las impresiones de Search Console (búsquedas en las que ya aparecemos), de las variantes de la búsqueda que muestre Google (autocompletado y "búsquedas relacionadas" vistas con WebSearch) y de la competencia. Los volúmenes ya guardados en `busquedas_mes` siguen valiendo.
  - Uso de calculadoras (GA4) y Bing: no se consultan.
- Si el conector Supermetrics vuelve a funcionar (el dueño lo paga), se puede volver a usar la tabla de abajo.

### Hasta el 26/12/2026: Supermetrics (conector "Supermetrics Marketing Analytics")

Cuentas: GA4 `569398550`, Search Console `sc-domain:calculadorasdefinanzas.com`, AdSense `ca-pub-2653976190798275`. Zona horaria `Europe/Madrid`.

| Qué | ds_id | fields | rango |
|---|---|---|---|
| Búsquedas que nos muestran | GW (report_type STANDARD) | `query,pagepath,impressions,clicks,position` | last_28_days |
| Visitas desde Google por página | GW (report_type STANDARD) | `pagepath,clicks,impressions` | last_7_days |
| Uso de cada calculadora | GAWA, filtro `eventName == calculator_use` | `pagePath,eventCount` | last_28_days |
| Visitas por página y país | GAWA | `pagePath,country,screenPageViews` | last_28_days |
| Ingresos | ADM | `date,earnings_eur,page_views,page_views_rpm` | last_28_days |
| Visitas desde Bing (desde el 19/12/2026) | BW, cuenta `https://calculadorasdefinanzas.com/`, report_type `RankAndTrafficStats` | `date,impressions,clicks` | last_7_days_inc |

`data_query` devuelve `data.data` como tabla (fila 0 = nombres); se mapea con `requested_field_ids`. Si `status` no es `completed`, `get_async_query_results`. Si aún no hay datos (web nueva), se sigue con la cola tal cual.

### Volumen de búsqueda (Google Ads Keyword Planner)

Herramienta `google_ads_keyword_planner` del conector Supermetrics, cuenta `6296063080`, `language: "es"`, `location` = código del país. Solo lectura de volúmenes: **nunca crear campañas ni gastar dinero en Google Ads.**

- `action: "volumes"` con 10–20 variantes de la búsqueda ("calculadora X", "simulador X", "calcular X", "X {año}") antes de construir cada calculadora: guarda el mayor en `busquedas_mes` de la cola y usa **la variante más buscada** en el `title` y el `h1` (por ejemplo, "simulador plazo fijo" tiene 25 veces más búsquedas que "calculadora plazo fijo" en Argentina).
- `action: "ideas"` con los temas que funcionan para encontrar ideas nuevas al rellenar la cola.
- Prioridad base de una idea con volumen medido: 80 + min(60, miles de búsquedas/mes × valor del país), con valor 1 para España y EE. UU., 0,5 para México y Chile, 0,35 para el resto.

## 2. La cola (`fabrica/cola.json`)

Lista de ideas pendientes, la fuente de verdad. Cada entrada:

```json
{"id": "sueldo-neto-colombia", "pais": "co", "tema": "Sueldo neto", "prioridad": 80,
 "motivo": "por qué (datos o patrón)", "estado": "pendiente", "nota": ""}
```

Estados: `pendiente`, `hecha` (con fecha), `bloqueada` (sin fuente oficial verificable; explicar en `nota`), `descartada`.

**Rellenar la cola** cuando queden menos de 20 pendientes:

1. **Lo que ya funciona, a más países.** Las páginas con más visitas desde Google o más uso (`calculator_use`) se replican en los demás países hispanohablantes donde el concepto exista con reglas propias (ver `PAISES` en `src/build.py`). Ejemplo: si funciona *aguinaldo-mexico*, toca *aguinaldo-argentina* (SAC), *prima-colombia*, *gratificacion-peru*…
2. **Búsquedas con impresiones y sin página propia** (Search Console, posición > 10 o página que no responde a esa búsqueda).
3. **Temas por país con demanda conocida**, por orden: sueldo neto/salario líquido, aguinaldo y pagas extra, IVA/IGV/ITBIS, liquidación/finiquito/indemnización por despido, vacaciones, horas extra, impuesto sobre la renta anual, pensión/jubilación pública, crédito hipotecario con instrumentos del país (UF, UVA, UVR, INFONAVIT), cuota de préstamo con tasa máxima legal, inflación con el índice oficial del país.
4. Prioridad: demanda vista en datos (alta) > éxito de lo parecido (media) > lista de temas (baja). Penalizar lo que cambia cada año (más mantenimiento).
5. **Valor de cada visita (ingresos).** Una visita no vale lo mismo en todos los países ni en todos los temas. Ajuste a la prioridad:
   - País: España y Estados Unidos +15; México, Chile, Puerto Rico +5; resto 0.
   - Tema: hipoteca, préstamo, crédito, seguros, inversión, impuestos sobre la renta y sueldo neto +10 (los anunciantes pagan más); IVA, aguinaldo y prestaciones laborales 0 (mucho volumen, pago bajo).
   - Inversión (depósitos, plazo fijo, CETES, CDT, letras del Tesoro, bonos, dividendos, fondos, planes de pensiones): +10 adicional; es lo más buscado y lo que mejor paga. Las ideas sin país (`"pais": ""`) son calculadoras generales: van en el array `C` de `src/template.html` y en `PAGES`.
   - Volumen: temas que la gente busca cada mes o cada año (sueldo neto, IVA, aguinaldo, finiquito) +5.

## 3. Cómo se añade una calculadora de país

Un archivo por calculadora: `src/calcs/<id>.js` (id en minúsculas con guiones, terminado en el país: `iva-colombia`). Formato (ver `src/calcs/iva-mexico.js` y `aguinaldo-mexico.js`):

```
/*PAGE
{ "pais": "co", "tema": "iva", "busqueda": "calculadora iva colombia", "title": "≤ 65 car.: Calculadora de … (País) {año}", "desc": "110–160 car.",
  "h1": "Calculadora de … (País)", "intro": "…",
  "art": [["Pregunta 1", "texto"], ["Pregunta 2", "texto"], ["Ejemplo práctico", "cifras sacadas de ejecutar run con los valores de ejemplo"]],
  "faq": [["Pregunta frecuente", "respuesta corta"], …3 a 6…],
  "fuentes": [["Nombre de la norma o del organismo", "https://…oficial…"]],
  "vigente": "mes y año de la revisión" }
PAGE*/
{id:'<id>',name:'Tema (País)',desc:'…',f:[[clave,etiqueta,valor_ejemplo,unidad]],run(v){… return {big,bigl,stats,chart,head,rows,note}}}
```

- Unidades: `'$'` (moneda; en páginas de país se pone sola la del país), `'%'`, `'años'`, `'meses'`, `'días'`, `'veces'`.
- Funciones disponibles: `fm`, `fm2` (moneda), `pc` (porcentaje de una fracción), `grow`. En `rows` la primera columna puede ser texto; las demás, números (se muestran como moneda) o texto.
- `chart` = barras apiladas `{L, A, B, an, bn}`; puede ser por años, por meses o por escenarios.
- Textos en español neutro con el vocabulario del país (sueldo/salario, impuesto/tributo, tasa/tipo).
- No hace falta tocar `build.py`: la página, el menú del país, la página `/pais/<país>/`, el sitemap y los enlaces se generan solos. Si el país no está en `PAISES`, se añade allí (nombre, moneda ISO, slug).
- Calculadoras generales (sin país) siguen yendo en el array `C` de `src/template.html` y `PAGES` de `src/build.py`; guías en `src/guias.py`.

### Lista SEO de cada página (la comprueba `check_calcs.js`)

- `tema`: palabra corta común a todas las versiones del mismo cálculo (`iva`, `aguinaldo`, `sueldo-neto`…). Con ella la web enlaza sola "Esta calculadora en otros países".
- `title` ≤ 65 caracteres: empieza por la búsqueda principal tal como la escribe la gente ("Calculadora de …", "Cuánto …"), con el país y `{año}` si la cifra depende del año (se sustituye solo al generar). Usar las palabras de las búsquedas reales de Search Console cuando las haya.
- `desc` de 110 a 160 caracteres: qué calcula, para quién y un beneficio ("gratis", "con la ley de {año}").
- Al menos 400 palabras entre `intro`, `art` y `faq`; `art` con 2–4 apartados + "Ejemplo práctico".
- `faq`: 3–6 preguntas reales que la gente hace sobre el tema (las de "Otras preguntas de los usuarios" de Google y las de Search Console), con respuestas cortas y exactas.
- **Antes de escribir, mirar la competencia:** buscar con WebSearch la búsqueda principal en el país (por ejemplo "calculadora aguinaldo México") y revisar los primeros resultados: qué datos piden, qué preguntas responden y qué variantes de la búsqueda aparecen. La página tiene que cubrir todo eso y algo más (un caso práctico, una tabla, una pregunta que ellos no responden), sin copiar textos.
- Vocabulario del país en títulos y textos (aguinaldo/paga extra, sueldo/salario, IGV/ITBIS…).
- El formulario y el resultado salen ya en el HTML (`tools/prerender.js`): no hay que hacer nada, pero `run` no puede usar el DOM.

### Usabilidad (decisión del dueño del 15/12/2026: fácil e intuitiva, que la gente se quede)
- Cada campo importante lleva una ayuda corta como quinto elemento: `['s','Sueldo mensual',12000,'$','Bruto, antes de impuestos, como viene en tu contrato.']`. Dice qué poner y de dónde sacarlo, en una línea.
- El resultado principal (`big`) responde a lo que busca la gente (por ejemplo, el neto, no solo el bruto) y `stats` lo desglosa como un recibo: bruto, exento, impuesto, neto.
- La plantilla ya pone la ruta (Inicio › País › Calculadora), la fecha de actualización, la barra fija con el resultado en el móvil, el botón Compartir y el bloque "Sigue calculando" con 4 calculadoras relacionadas; no se quitan.
- Al revisar a la competencia (top 3), anota también qué hace fácil su calculadora (campos, ayudas, cómo enseña el resultado) y copia la idea, nunca el texto.

## 3b. Mejorar las páginas que ya existen (cada tanda, hasta 5)

**Pasada semanal "a punto de primera página" (decisión del dueño del 17/12/2026).** En la primera tanda de cada semana, antes que nada nuevo: con Search Console de 28 días, las 5 páginas con más impresiones que estén entre los puestos 5 y 20. Para cada una:
- Leer las búsquedas exactas que la traen (`query` filtrado por esa página) y responder las preguntas concretas arriba: en la `intro` o en un resultado de la calculadora si se puede calcular ("¿cuántos días de aguinaldo me tocan?", "¿cuánto me toca por 2 meses?", "¿cuánto me toca si renuncio con 6 años?"), y como pregunta frecuente con la misma forma en que la escribe la gente.
- Si falta un caso que la gente busca (por ejemplo "aguinaldo proporcional"), añadirlo a la calculadora como campo o resultado, no solo como texto.
- Volver a mirar los 3 primeros resultados y añadir lo que tengan y nos falte.
- Anotar la posición de partida en el informe para medir el efecto 2-4 semanas después.
Esta pasada cuenta dentro de las 5 mejoras de la tanda.

**Modo "pocos clics" (decisión del dueño del 24/12/2026: optimizar al máximo).** Mientras la web tenga menos de 50 clics de Google a la semana, cada tanda (no solo la primera de la semana) empieza por esta pasada, antes de cualquier calculadora nueva, y le dedica al menos 3 de las 5 mejoras:
- Lista de trabajo: con Search Console de 28 días por `pagepath` y `query`, las páginas con impresiones y 0 clics, ordenadas por impresiones. Saltar las que se tocaron en los últimos 14 días (anotadas en `fabrica/competencia.json` o en el historial de git), para que Google tenga tiempo de reaccionar.
- **Título y descripción pensados para el clic**: el `title` empieza por la búsqueda exacta con más impresiones de esa página tal como la escribe la gente, lleva el año si la cifra cambia cada año y una promesa concreta y verdadera que los competidores no ponen ("con el salario mínimo de 2027", "neto y bruto", "con ejemplo resuelto", "paso a paso"). La `desc` dice en 1–2 frases el resultado que da la calculadora y un dato concreto (una cifra oficial del año). Sin promesas falsas ni mayúsculas de reclamo.
- **Que la página responda nada más entrar**: la búsqueda principal tiene su respuesta en la primera frase de la `intro` (con una cifra si se puede) y en el resultado grande de la calculadora con los valores por defecto realistas del país.
- **Búsquedas largas que ya nos enseñan**: si una página sale por una búsqueda concreta (por ejemplo "cuánto me toca de aguinaldo si entré en junio"), añadir esa pregunta tal cual como pregunta frecuente con la respuesta calculada, y si se puede, como campo de la calculadora.
- **Si una página sale en el puesto 30 o peor** por su búsqueda principal tras 4 semanas, mirar con WebSearch los 3 primeros resultados y anotar en la cola qué les falta de verdad a nosotros (un caso, una tabla, una calculadora inversa); no basta con cambiar el título.
- Anotar en el informe de la tanda cada página tocada con su posición e impresiones de partida, para medir 2–4 semanas después qué cambios suben y repetir lo que funcione.
- El modo se apaga solo cuando la web pasa de 50 clics a la semana dos semanas seguidas; entonces se vuelve a la pasada semanal de arriba.

Con Search Console de los últimos 28 días:

1. **CTR bajo con buena posición** (posición 3–15 y CTR por debajo del 2 %): reescribir `title` y `desc` para que coincidan con la búsqueda que más impresiones trae y hagan más apetecible el clic.
2. **Posición 8–20 con muchas impresiones**: ampliar el texto con lo que esa búsqueda pide (un apartado o 2 preguntas frecuentes nuevas) y añadir enlaces desde las guías o calculadoras relacionadas.
3. **Búsquedas que traen tráfico a una página que no las responde bien**: nueva calculadora o guía específica (va a la cola).
4. **Calculadoras generales sin preguntas frecuentes** (entradas de `PAGES` en `src/build.py` sin `"faq"`): mejorar 2 por ejecución hasta completarlas todas, con el mismo nivel que `interes-compuesto` (más apartados con cifras calculadas, 4–6 preguntas frecuentes, título con las variantes que la gente busca). No cuentan para el límite de calculadoras nuevas del escalón.
5. **Lista «Las más buscadas»** (`TOP` en `src/build.py`, enlazada desde todas las calculadoras): mantener ahí las 10–12 calculadoras con más búsquedas al mes (Keyword Planner) o más clics en Search Console. Cuando una calculadora nueva supere a alguna de la lista, sustituirla.
6. Anotar en el informe qué se cambió y por qué, y revisar la evolución en la tanda de 4 semanas después.

## 4. Verificación (obligatoria)

```bash
python3 src/build.py
node tools/check_calcs.js          # lógica de todas las calculadoras y bloques PAGE
python3 tools/smoke.py --shots /tmp/capturas --only /nueva-1/ /nueva-2/
```

Las dos deben decir `OK`. Mirar las capturas de escritorio y móvil de cada página nueva. Comprobar a mano que el "Ejemplo práctico" coincide con lo que muestra la calculadora y que cada fuente abre y dice lo que la página afirma.

## 5. Publicar y avisar

1. Un commit por calculadora en `main`, con la fuente en el mensaje. Push → GitHub Actions repite las pruebas, despliega y avisa a Bing/Yandex por IndexNow (`tools/indexnow.py`). Google las encuentra por el sitemap y los enlaces internos.
2. Comprobar que el despliegue termina en `success` (`gh run list -R calculadorasfinancieras/calculadoras-financieras -L 1`) y que las URL nuevas responden 200.
3. Actualizar `fabrica/cola.json` (estados) en el mismo push.

## 6. Informe de cada tanda

Notificación corta al dueño y registro en el panel (store `data/fabrica/rondas/<fecha>` y `data/fabrica/ideas/*`):

- Qué se ha publicado (URL) y por qué (datos que lo motivaron).
- Qué se ha bloqueado o descartado y por qué.
- Páginas existentes mejoradas y por qué.
- Visitas de Google de los últimos 7 días frente a los 7 anteriores, páginas que más suben, ingresos si los hay.
- Pendientes en la cola.
