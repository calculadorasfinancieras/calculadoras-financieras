/*PAGE
{
 "pais": "es",
 "tema": "letras-tesoro",
 "busqueda": "simulador letras del tesoro",
 "title": "Calculadora de Letras del Tesoro {año}: simulador, TAE e IRPF",
 "desc": "Calculadora y simulador de Letras del Tesoro: precio, intereses, TAE e IRPF con los tipos de la última subasta (diciembre de 2026), o desde el precio de compra.",
 "h1": "Simulador de Letras del Tesoro (España)",
 "intro": "Con 10.000 euros en la Letra del Tesoro a 9 meses de la última subasta (9 de diciembre de 2026, tipo medio del 2,979 %) pagas 9.779,08 euros y al vencimiento cobras 10.000: 220,92 euros de intereses, una TAE del 3,03 %. Este simulador de Letras del Tesoro hace la cuenta con tu importe, el tipo y los días, o al revés: si ya sabes el precio de compra, calcula el tipo equivalente. También te dice cuánto IRPF pagarás en la declaración (las letras no tienen retención), la comisión del Banco de España si te transfiere el reembolso y, en la tabla, lo que sacarías a 3, 6, 9 y 12 meses con los tipos vigentes de las subastas de diciembre de 2026, publicados en el BOE. Usa la misma fórmula con la que el Tesoro pasa del tipo al precio, así que con los datos oficiales de una subasta obtienes el precio que publica el BOE.",
 "art": [
  [
   "¿Cómo funcionan las Letras del Tesoro?",
   "Son valores de deuda pública a corto plazo que el Tesoro emite a 3, 6, 9 y 12 meses. Cada letra tiene un valor nominal de 1.000 euros y se emite al descuento: pagas menos de 1.000 euros al comprarla y al vencimiento recibes los 1.000 completos. La diferencia es tu interés. Se adjudican en subastas periódicas y, según la CNMV, el importe mínimo por petición es de 1.000 euros y las peticiones mayores deben ser múltiplos de 1.000. Por eso el simulador redondea la inversión al millar inferior."
  ],
  [
   "¿Cómo se pasa del tipo de interés al precio?",
   "En las letras, el tipo de interés que publica el Tesoro es simple y en base 360: precio = 100 / (1 + tipo × días / 360), expresado en porcentaje del nominal. Los días son los que van de la fecha de emisión a la de amortización, que no siempre son 91, 182, 273 o 364 exactos. En la subasta del 9 de diciembre de 2026, por ejemplo, la letra a 3 meses se emitió el 11 de diciembre de 2026 y vence el 5 de marzo de 2027 (84 días); con su tipo medio del 2,723 % el precio sale 99,369 %, igual que el que publicó el BOE. La cuenta también se hace al revés: tipo = (100 / precio − 1) × 360 / días. Es útil si tu banco te da un precio en lugar de un tipo o si miras una letra que ya cotiza. Para comparar con un depósito conviene mirar la TAE, que el simulador calcula aparte: anualiza la ganancia con capitalización compuesta y base 365."
  ],
  [
   "Tipos de las últimas subastas (diciembre de 2026)",
   "Las subastas de diciembre de 2026 dejaron estos tipos medios, según las resoluciones del Tesoro publicadas en el BOE: a 3 meses, 2,723 % (precio medio 99,369 %, 84 días, del 11 de diciembre de 2026 al 5 de marzo de 2027); a 6 meses, 2,892 % (98,559 %, 182 días, del 4 de diciembre de 2026 al 4 de junio de 2027); a 9 meses, 2,979 % (97,791 %, 273 días, del 11 de diciembre de 2026 al 10 de septiembre de 2027), y a 12 meses, 3,071 % (96,931 %, 371 días, del 4 de diciembre de 2026 al 10 de diciembre de 2027). Las letras a 3 y 9 meses se subastaron el 9 de diciembre y las de 6 y 12 meses, el 1 de diciembre. A 12 meses la fórmula da 96,932 % porque el tipo publicado está redondeado a tres decimales; la diferencia es de diez céntimos por cada 10.000 euros. Las siguientes emisiones son el 15 de enero de 2027 (6 y 12 meses) y el 22 de enero de 2027 (3 y 9 meses)."
  ],
  [
   "¿Qué comisiones tienen?",
   "Comprar en la subasta a través de una cuenta directa del Banco de España no tiene comisión de compra ni de custodia, pero las transferencias de efectivo sí: el 1,5 por mil del importe, con un mínimo de 0,90 euros y un máximo de 200. Si al vencimiento pides que te transfieran los 10.000 euros a tu banco, pagas 15 euros, que en una letra a 3 meses son casi una cuarta parte de los intereses. Si reinviertes en una nueva letra no hay transferencia. Los bancos y brókers aplican sus propias comisiones, que el simulador no incluye."
  ],
  [
   "¿Cómo tributan las Letras del Tesoro?",
   "El rendimiento es la diferencia entre lo que cobras al vencimiento (o al vender) y lo que pagaste, y se declara como rendimiento del capital mobiliario en la base del ahorro del IRPF. La particularidad es que no tiene retención: el artículo 75.3 del Reglamento del IRPF excluye de retención los rendimientos de las Letras del Tesoro. Eso significa que cobras los intereses íntegros al vencimiento, pero el impuesto lo pagas después, en la declaración de la renta del año en que venció o vendiste la letra. La escala del ahorro (estatal más autonómica) es del 19 % hasta 6.000 euros, 21 % hasta 50.000, 23 % hasta 200.000, 27 % hasta 300.000 y 30 % por encima. Si ese año ya tienes otros intereses, dividendos o ganancias, súmalos en el campo correspondiente: los tramos se aplican sobre el total y el simulador calcula solo el impuesto que añaden las letras."
  ],
  [
   "Ejemplo práctico",
   "Con 10.000 euros en la letra a 9 meses de la subasta del 9 de diciembre de 2026 (tipo medio 2,979 %, 273 días del 11 de diciembre de 2026 al 10 de septiembre de 2027), pagas 9.779,08 euros, un 97,791 % del nominal, como recoge el BOE. Al vencimiento cobras 10.000 euros: 220,92 euros de intereses, una TAE del 3,03 %. Si no tienes otras rentas del ahorro ese año, el IRPF es el 19 %, 41,97 euros, y te quedan 178,94 euros netos. Si además el Banco de España te transfiere el reembolso a tu banco, la comisión es de 15 euros y la ganancia neta baja a 163,94 euros. Si en lugar del tipo escribes el precio del BOE, 97,791 %, el simulador da un tipo equivalente del 2,979 % y 220,90 euros de intereses: dos céntimos menos, porque el precio publicado está redondeado."
  ]
 ],
 "faq": [
  [
   "¿Cuánto se gana con 10.000 euros en Letras del Tesoro a 12 meses?",
   "Con el tipo medio de la subasta del 1 de diciembre de 2026, 3,071 % a 371 días, pagas unos 9.693 euros y cobras 10.000: unos 307 euros brutos y 248,49 netos tras el 19 % de IRPF, una TAE del 3,11 %. Para la próxima subasta, cambia el tipo y los días en el simulador."
  ],
  [
   "¿Cómo se usa la calculadora de Letras del Tesoro con el precio de compra?",
   "Escribe el precio en porcentaje del nominal (el del BOE o el que te dé tu banco, por ejemplo 97,791) y los días hasta el vencimiento. El simulador calcula el tipo equivalente, los intereses y el IRPF. Si dejas el precio en 0, usa el tipo de interés."
  ],
  [
   "¿Cuándo son las próximas subastas de Letras del Tesoro?",
   "Las siguientes emisiones son el 15 de enero de 2027, de letras a 6 y 12 meses, y el 22 de enero de 2027, a 3 y 9 meses. En el Banco de España, las peticiones con transferencia o cheque conformado se admiten hasta las 14:00 del 8 de enero y del 15 de enero de 2027, respectivamente."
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
  ]
 ],
 "fuentes": [
  [
   "Resolución de 3 de diciembre de 2026 de la Dirección General del Tesoro: resultados de las subastas de Letras a 6 y 12 meses (BOE)",
   "https://www.boe.es/boe/dias/2026/12/14/pdfs/BOE-A-2026-26232.pdf"
  ],
  [
   "Resolución de 10 de diciembre de 2026 de la Dirección General del Tesoro: resultados de las subastas de Letras a 3 y 9 meses (BOE)",
   "https://www.boe.es/boe/dias/2026/12/21/pdfs/BOE-A-2026-26764.pdf"
  ],
  [
   "Banco de España: próximas subastas de Letras del Tesoro",
   "https://www.bde.es/wbe/es/punto-informacion/contenidos/mercado-primario-de-deuda/proximas-subasta/"
  ],
  [
   "Banco de España: cuentas directas y comisión por transferencias de efectivo",
   "https://www.bde.es/wbe/es/punto-informacion/contenidos/gestiones/cuentas-directas/"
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
{id:'letras-del-tesoro-espana',name:'Letras del Tesoro (España)',desc:'Precio, intereses, TAE e IRPF de una inversión en Letras del Tesoro según el tipo de la subasta o el precio de compra.',
 f:[['n','Importe nominal a invertir',10000,'$','En múltiplos de 1.000 euros (mínimo 1.000): se redondea al millar inferior.'],['r','Tipo de interés de la subasta',2.979,'%','El tipo medio de la última subasta del plazo que te interesa (abajo, en la tabla y en el texto).'],['d','Días hasta el vencimiento',273,'días','De la fecha de emisión a la de amortización: 84, 182, 273 y 371 en las últimas subastas de diciembre de 2026.'],['p','Precio de compra (% del nominal), opcional',0,'%','Si ya sabes el precio (el del BOE o el que te da tu banco), escríbelo, p. ej. 97,791, y el simulador saca el tipo. Déjalo en 0 para usar el tipo.'],['o','Otras rentas del ahorro del año',0,'$','Intereses, dividendos y ganancias que ya tengas este año: pueden cambiar tu tramo de IRPF.'],['c','¿El Banco de España te transfiere el reembolso a tu banco? 1 sí, 0 no',0,'','1: comisión del 1,5 por mil del importe (mínimo 0,90 €, máximo 200 €). 0 si reinviertes o compras a través de tu banco.']],
 run(v){const N=Math.floor(Math.max(0,v.n)/1000)*1000,d=Math.min(728,Math.max(1,Math.round(v.d))),o=Math.max(0,v.o),pp=v.p>0&&v.p<100?v.p:0;
  const r=pp?(100/pp-1)*360/d:Math.max(0,v.r)/100;
  const T=[[6000,.19],[50000,.21],[200000,.23],[300000,.27],[Infinity,.30]];
  const cuota=b=>{let c=0,lo=0;for(const[hi,t]of T){if(b>lo)c+=(Math.min(b,hi)-lo)*t;lo=hi}return c};
  const irpf=i=>cuota(o+i)-cuota(o);
  const P=pp?N*pp/100:N/(1+r*d/360),i=N-P,tax=irpf(i),tae=P>0?Math.pow(N/P,365/d)-1:0,com=Math.round(v.c)>=1&&N>0?Math.min(200,Math.max(0.9,N*0.0015)):0;
  const pl=[['3 meses',2.723,84,'9/12/2026'],['6 meses',2.892,182,'1/12/2026'],['9 meses',2.979,273,'9/12/2026'],['12 meses',3.071,371,'1/12/2026']];
  const rows=pl.map(([l,t,p,f])=>{const x=N/(1+t/100*p/360),g=N-x,q=irpf(g);return[`${l}: ${String(t).replace('.',',')} %, ${p} días (subasta del ${f})`,x,g,q,g-q]});
  const S=[['Pagas hoy',fm2(P)],['Precio (% del nominal)',(N>0?P/N*100:pp||100/(1+r*d/360)).toFixed(3).replace('.',',')+' %'],['Cobras al vencimiento',fm2(N)],['TAE equivalente',pc(tae)],['IRPF a pagar en la declaración',fm2(tax)]];
  if(pp)S.splice(2,0,['Tipo de interés equivalente a ese precio',(r*100).toFixed(3).replace('.',',')+' %']);
  if(com)S.push(['Comisión del Banco de España por transferir el reembolso',fm2(com)]);
  S.push(['Ganancia neta'+(com?' (tras IRPF y comisión)':' (tras IRPF)'),fm2(i-tax-com)]);
  return{big:fm2(i),bigl:'Intereses brutos al vencimiento',stats:S,
   chart:{L:pl.map(x=>x[0]),A:rows.map(x=>x[4]),B:rows.map(x=>x[3]),an:'Interés neto',bn:'IRPF'},
   head:['Letra de la última subasta (tipo medio, días)','Pagas','Intereses','IRPF','Neto'],rows,
   note:'Precio = nominal / (1 + tipo × días / 360), como en las subastas del Tesoro; con el precio, tipo = (100 / precio − 1) × 360 / días. Nominal en múltiplos de 1.000 euros. Sin retención (art. 75.3 del Reglamento del IRPF); IRPF sobre los intereses íntegros con la escala del ahorro: 19 % hasta 6.000 euros, 21 % hasta 50.000, 23 % hasta 200.000, 27 % hasta 300.000 y 30 % más. La tabla usa tu importe con los tipos medios de las últimas subastas: 3 y 9 meses del 9 de diciembre de 2026, 6 y 12 meses del 1 de diciembre de 2026 (BOE). La comisión del Banco de España es la de las transferencias de efectivo de las cuentas directas; las de bancos y brókers no se incluyen.'}}}
