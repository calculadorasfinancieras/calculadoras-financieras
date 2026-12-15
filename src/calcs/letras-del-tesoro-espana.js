/*PAGE
{
 "pais": "es",
 "tema": "letras-tesoro",
 "busqueda": "simulador letras del tesoro",
 "title": "Simulador de Letras del Tesoro {año}: rentabilidad e IRPF",
 "desc": "Simula tus Letras del Tesoro: precio que pagas, intereses al vencimiento, TAE e IRPF del ahorro (sin retención). Con el tipo de la última subasta. Gratis.",
 "h1": "Simulador de Letras del Tesoro (España)",
 "intro": "Escribe cuánto quieres invertir, el tipo de interés de la subasta y los días hasta el vencimiento: verás el precio que pagas hoy, lo que cobras al vencer, la TAE equivalente y cuánto IRPF te tocará pagar en la próxima declaración por esos intereses. El simulador usa la misma fórmula con la que el Tesoro pasa del tipo de interés al precio, así que con los datos oficiales de una subasta obtienes el mismo precio que publica el BOE.",
 "art": [
  [
   "¿Cómo funcionan las Letras del Tesoro?",
   "Son valores de deuda pública a corto plazo que el Tesoro emite a 3, 6, 9 y 12 meses. Cada letra tiene un valor nominal de 1.000 euros y se emite al descuento: pagas menos de 1.000 euros al comprarla y al vencimiento recibes los 1.000 completos. La diferencia es tu interés. Se adjudican en subastas periódicas y, según la CNMV, el importe mínimo por petición es de 1.000 euros y las peticiones mayores deben ser múltiplos de 1.000. Por eso el simulador redondea la inversión al millar inferior."
  ],
  [
   "¿Cómo se pasa del tipo de interés al precio?",
   "En las letras, el tipo de interés que publica el Tesoro es simple y en base 360: precio = 100 / (1 + tipo × días / 360), expresado en porcentaje del nominal. Los días son los que van de la fecha de emisión a la de amortización, que no siempre son 91, 182, 273 o 364 exactos. En la subasta del 10 de noviembre de 2026, por ejemplo, la letra a 3 meses se emitió el 13 de noviembre de 2026 y vence el 5 de febrero de 2027 (84 días); con su tipo medio del 2,652 % el precio sale 99,385 %, igual que el que publicó el BOE. Para comparar con un depósito conviene mirar la TAE, que el simulador calcula aparte: anualiza la ganancia con capitalización compuesta y base 365."
  ],
  [
   "¿Cómo tributan las Letras del Tesoro?",
   "El rendimiento es la diferencia entre lo que cobras al vencimiento (o al vender) y lo que pagaste, y se declara como rendimiento del capital mobiliario en la base del ahorro del IRPF. La particularidad es que no tiene retención: el artículo 75.3 del Reglamento del IRPF excluye de retención los rendimientos de las Letras del Tesoro. Eso significa que cobras los intereses íntegros al vencimiento, pero el impuesto lo pagas después, en la declaración de la renta del año en que venció o vendiste la letra. La escala del ahorro (estatal más autonómica) es del 19 % hasta 6.000 euros, 21 % hasta 50.000, 23 % hasta 200.000, 27 % hasta 300.000 y 30 % por encima. Si ese año ya tienes otros intereses, dividendos o ganancias, súmalos en el campo correspondiente: los tramos se aplican sobre el total y el simulador calcula solo el impuesto que añaden las letras."
  ],
  [
   "Ejemplo práctico",
   "Con 10.000 euros en la letra a 9 meses de la subasta del 10 de noviembre de 2026 (tipo medio 2,936 %, 266 días del 13 de noviembre de 2026 al 6 de agosto de 2027), pagas 9.787,67 euros, un 97,877 % del nominal, como recoge el BOE. Al vencimiento cobras 10.000 euros: 212,33 euros de intereses, una TAE del 2,99 %. Si no tienes otras rentas del ahorro ese año, el IRPF es el 19 %, 40,34 euros, y te quedan 171,99 euros netos."
  ]
 ],
 "faq": [
  [
   "¿Cuánto se gana con 10.000 euros en Letras del Tesoro a 12 meses?",
   "Depende del tipo de la subasta. Con un tipo del 2,936 % y 364 días pagarías unos 9.711,70 euros y cobrarías 10.000, es decir, unos 288 euros brutos. Cambia el tipo y los días en el simulador por los de la última subasta para ver tu caso."
  ],
  [
   "¿Hacienda me retiene algo al vencimiento?",
   "No. Las Letras del Tesoro no tienen retención (artículo 75.3 del Reglamento del IRPF). Cobras el nominal íntegro y declaras el rendimiento en la renta del año siguiente."
  ],
  [
   "¿Qué diferencia hay entre el tipo de interés y la TAE de una letra?",
   "El tipo de la subasta es simple y en base 360; la TAE es compuesta y en base 365. Para plazos inferiores al año la TAE sale algo más alta y es la cifra que se puede comparar con la de un depósito."
  ],
  [
   "¿Puedo vender una letra antes de que venza?",
   "Sí, en el mercado secundario, pero el precio de venta depende de los tipos en ese momento: puedes ganar algo más o algo menos de lo previsto. Si la mantienes hasta el vencimiento cobras exactamente el nominal."
  ],
  [
   "¿Qué pasa si las reinvierto al vencer?",
   "Cada letra que vence genera su propio rendimiento, que se declara en el año del vencimiento. Si reinviertes, la nueva letra se compra al tipo de la nueva subasta, que puede ser distinto."
  ]
 ],
 "fuentes": [
  [
   "Resolución de 12 de noviembre de 2026 de la Dirección General del Tesoro: resultados de las subastas de Letras a 3 y 9 meses (BOE)",
   "https://www.boe.es/boe/dias/2026/11/20/pdfs/BOE-A-2026-24424.pdf"
  ],
  [
   "CNMV: productos de renta fija pública (Letras del Tesoro)",
   "https://www.cnmv.es/portal/inversor/rentafija-publica?lang=es"
  ],
  [
   "Reglamento del IRPF (Real Decreto 439/2007), artículo 75.3 (Agencia Tributaria)",
   "https://sede.agenciatributaria.gob.es/static_files/Sede/Biblioteca/Manual/Practicos/IRPF/IRPF-2025/Normativa-IRPF25/RD-439-2007.pdf"
  ],
  [
   "Agencia Tributaria, Manual práctico de Renta 2025: gravamen estatal de la base liquidable del ahorro (artículo 66.1 de la Ley del IRPF)",
   "https://sede.agenciatributaria.gob.es/Sede/en_gb/ayuda/manuales-videos-folletos/manuales-practicos/irpf-2025/c15-calculo-impuesto-determinacion-cuotas-integras/gravamen-base-liquidable-ahorro/gravamen-estatal.html"
  ],
  [
   "Agencia Tributaria, Manual práctico de Renta 2025: gravamen autonómico de la base liquidable del ahorro (artículo 76 de la Ley del IRPF)",
   "https://sede.agenciatributaria.gob.es/Sede/en_gb/ayuda/manuales-videos-folletos/manuales-practicos/irpf-2025/c15-calculo-impuesto-determinacion-cuotas-integras/gravamen-base-liquidable-ahorro/gravamen-autonomico.html"
  ]
 ],
 "vigente": "diciembre de 2026"
}
PAGE*/
{id:'letras-del-tesoro-espana',name:'Letras del Tesoro (España)',desc:'Precio, intereses, TAE e IRPF de una inversión en Letras del Tesoro según el tipo de la subasta.',
 f:[['n','Importe nominal a invertir',10000,'$'],['r','Tipo de interés de la subasta',2.936,'%','El tipo medio de la última subasta, que publica el Tesoro Público.'],['d','Días hasta el vencimiento',266,'días'],['o','Otras rentas del ahorro del año',0,'$','Intereses, dividendos y ganancias que ya tengas este año: pueden cambiar tu tramo de IRPF.']],
 run(v){const N=Math.floor(Math.max(0,v.n)/1000)*1000,r=Math.max(0,v.r)/100,d=Math.min(728,Math.max(1,Math.round(v.d))),o=Math.max(0,v.o);
  const T=[[6000,.19],[50000,.21],[200000,.23],[300000,.27],[Infinity,.30]];
  const cuota=b=>{let c=0,lo=0;for(const[hi,t]of T){if(b>lo)c+=(Math.min(b,hi)-lo)*t;lo=hi}return c};
  const pr=p=>N/(1+r*p/360),irpf=i=>cuota(o+i)-cuota(o);
  const P=pr(d),i=N-P,tax=irpf(i),tae=P>0?Math.pow(N/P,365/d)-1:0;
  const pl=[['3 meses',91],['6 meses',182],['9 meses',273],['12 meses',364]];
  const rows=pl.map(([l,p])=>{const x=pr(p),g=N-x,t=irpf(g);return[`${l} (${p} días)`,x,g,t,g-t]});
  return{big:fm2(i),bigl:'Intereses brutos al vencimiento',
   stats:[['Pagas hoy',fm2(P)],['Precio (% del nominal)',(N>0?P/N*100:0).toFixed(3).replace('.',',')+' %'],['Cobras al vencimiento',fm2(N)],['TAE equivalente',pc(tae)],['IRPF a pagar en la declaración',fm2(tax)],['Ganancia neta',fm2(i-tax)]],
   chart:{L:pl.map(x=>x[0]),A:rows.map(x=>x[4]),B:rows.map(x=>x[3]),an:'Interés neto',bn:'IRPF'},
   head:['Plazo (con el mismo tipo)','Pagas','Intereses','IRPF','Neto'],rows,
   note:'Precio = nominal / (1 + tipo × días / 360), como en las subastas del Tesoro. Nominal en múltiplos de 1.000 euros. Sin retención (art. 75.3 del Reglamento del IRPF); IRPF con la escala del ahorro: 19 % hasta 6.000 euros, 21 % hasta 50.000, 23 % hasta 200.000, 27 % hasta 300.000 y 30 % más. No incluye comisiones de custodia de bancos o brókers.'}}}
