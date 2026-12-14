/*PAGE
{
 "pais": "pe",
 "tema": "iva",
 "busqueda": "calcular igv",
 "title": "Calculadora de IGV Perú {año}: agregar o quitar el 18 %",
 "desc": "Calcula el IGV en Perú: agrega el 18 % a un valor de venta o saca el IGV de un precio. Con el reparto de 2026 entre IGV (15,5 %) e IPM (2,5 %).",
 "h1": "Calculadora de IGV (Perú)",
 "intro": "Escribe un importe y verás el IGV que hay que agregar o, si el precio ya lo incluye, cuánto es valor de venta y cuánto impuesto. La calculadora separa la parte del Impuesto General a las Ventas y la del Impuesto de Promoción Municipal, que en 2026 cambió de proporción.",
 "art": [
  [
   "¿Cuánto es el IGV en Perú en 2026?",
   "La tasa que se cobra en una venta gravada sigue siendo del 18 %, pero desde el 1 de enero de 2026 se reparte de otra forma. La Ley 32387 traslada medio punto al año del IGV al Impuesto de Promoción Municipal (IPM): en 2026 son 15,5 % de IGV y 2,5 % de IPM; en 2027 serán 15 % y 3 %; en 2028, 14,5 % y 3,5 %; y en 2029, 14 % y 4 %. Para quien compra no cambia nada: paga el 18 %. Para quien vende tampoco cambia el total que declara, pero la recaudación del IPM va a las municipalidades."
  ],
  [
   "¿Cómo se agrega el IGV a un precio?",
   "Multiplica el valor de venta por 1,18. Una venta de 1000 soles más IGV suma 180 soles de impuesto (155 de IGV y 25 de IPM) y el precio de venta queda en 1180 soles. Así se calcula una factura o una cotización a partir de un precio sin impuestos."
  ],
  [
   "¿Cómo se quita el IGV de un precio que ya lo incluye?",
   "Divide el precio entre 1,18 para obtener el valor de venta; la diferencia es el impuesto. No sirve restar el 18 % del total: de 1180 soles daría 967,60 en lugar de 1000. Es útil para saber cuánto IGV puedes usar como crédito fiscal en una factura de compra."
  ],
  [
   "¿Qué es el IGV reducido para restaurantes y hoteles?",
   "Las micro y pequeñas empresas de restaurantes, hoteles y alojamientos turísticos que cumplen los requisitos de la Ley 31556 (al menos el 70 % de sus ingresos de esa actividad y ventas de hasta 1700 UIT, entre otros) aplican una tasa especial. Según la Ley 32219, en 2026 esa tasa es del 8 % más el IPM, en total 10,5 %. En 2027 subirá al 12 % más el IPM. Además, los bienes del Apéndice I de la Ley del IGV, como la papa fresca, la leche cruda, el plátano o el pescado fresco, están exonerados hasta el 31 de diciembre de 2028."
  ],
  [
   "Ejemplo práctico",
   "Con un valor de venta de 1000 soles al 18 %, el impuesto es de 180 soles: 155 de IGV y 25 de IPM, y el precio de venta es de 1180 soles. Si esos 1000 soles ya incluyen el impuesto, el valor de venta es de 847,46 soles y el impuesto, 152,54. Un restaurante MYPE acogido a la tasa especial cobraría 105 soles de impuesto sobre la misma venta."
  ]
 ],
 "faq": [
  [
   "¿Cómo calculo el 18 % de IGV?",
   "Multiplica el valor de venta por 0,18 para obtener el impuesto y por 1,18 para obtener el precio de venta."
  ],
  [
   "¿Cómo saco el IGV de un total?",
   "Divide el total entre 1,18. El resultado es el valor de venta y la diferencia es el IGV con el IPM incluido."
  ],
  [
   "¿Bajó el IGV en 2026?",
   "No para el comprador: la tasa total sigue siendo 18 %. Lo que cambia es el reparto: el IGV baja a 15,5 % y el IPM sube a 2,5 %."
  ],
  [
   "¿Qué productos están exonerados del IGV?",
   "Los del Apéndice I de la Ley del IGV, como papa fresca, leche cruda entera, plátanos, pescado fresco, naranjas, café verde y libros infantiles para colorear. La exoneración rige hasta el 31 de diciembre de 2028."
  ],
  [
   "¿El IPM se declara aparte?",
   "No. El vendedor cobra y declara el 18 % en su declaración mensual a la SUNAT, que luego distribuye el IPM a los municipios."
  ]
 ],
 "fuentes": [
  [
   "Tasa del IGV e IPM 2026 a 2029, Ley 32387 (SUNAT)",
   "https://orientacion.sunat.gob.pe/node/1737"
  ],
  [
   "Ley 32387 (El Peruano)",
   "https://busquedas.elperuano.pe/api/visor_html/2410141-1"
  ],
  [
   "IGV reducido para restaurantes y hoteles MYPE (SUNAT)",
   "https://emprender.sunat.gob.pe/principales-impuestos/imp-general-las-ventas-igv/reduccion-igv-para-restaurantes-hoteles"
  ],
  [
   "Ley 32219, tasas especiales 2025 a 2027 (El Peruano)",
   "https://busquedas.elperuano.pe/api/visor_html/2357993-3"
  ],
  [
   "Apéndice I de la Ley del IGV, operaciones exoneradas (SUNAT)",
   "https://www.sunat.gob.pe/legislacion/igv/ley/apendiceI.pdf"
  ]
 ],
 "vigente": "diciembre de 2026"
}
PAGE*/
{id:'igv-peru',name:'IGV (Perú)',desc:'Agrega el 18 % de IGV a un precio o desglósalo: IGV (15,5 %) e IPM (2,5 %) de 2026.',
 f:[['x','Importe',1000,'$'],['t','Tasa total (IGV + IPM)',18,'%']],
 run(v){const x=Math.max(0,v.x),t=Math.max(0,v.t)/100,base=x/(1+t),ipm=t>0.025?0.025:t,igv=t-ipm;
  const cases=[['General',15.5,2.5],['MYPE restaurantes',8,2.5],['Exonerado',0,0]];
  const rows=cases.map(([n,g,m])=>[`${n} (${String(g+m).replace('.',',')} %)`,x,x*g/100,x*m/100,x*(1+(g+m)/100)]);
  return{big:fm2(x*(1+t)),bigl:'Precio de venta con IGV',
   stats:[['IGV (sin IPM)',fm2(x*igv)],['Impuesto de Promoción Municipal',fm2(x*ipm)],['Si el importe ya incluye IGV: valor de venta',fm2(base)],['Si el importe ya incluye IGV: impuesto',fm2(x-base)]],
   chart:{L:cases.map(c=>c[0]),A:rows.map(r=>r[2]),B:rows.map(r=>r[3]),an:'IGV',bn:'IPM'},
   head:['Régimen','Valor','IGV','IPM','Total'],rows,
   note:'En 2026 la tasa total sigue siendo 18 %: 15,5 % de IGV y 2,5 % de IPM (Ley 32387). El IPM se toma como 2,5 % y el resto como IGV. La tasa MYPE de restaurantes y hoteles es 8 % + IPM hasta el 31/12/2026.'}}}
