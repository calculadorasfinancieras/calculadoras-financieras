/*PAGE
{
 "pais": "es",
 "tema": "intereses-demora",
 "busqueda": "calculadora intereses de demora",
 "title": "Calculadora de intereses de demora {año} e interés legal",
 "desc": "Calcula los intereses de demora de una deuda con Hacienda, una factura impagada o el interés legal, con los tipos oficiales de {año} y el coste por día.",
 "h1": "Calculadora de intereses de demora e interés legal",
 "intro": "El interés de demora de Hacienda es del 4,0625 % anual y el interés legal del dinero, del 3,25 %, los dos sin cambios desde 2023. Esta calculadora de intereses de demora multiplica la deuda por el tipo y por los días de retraso: 3000 € pagados 180 días tarde generan 60,10 €.",
 "art": [
  [
   "¿Cómo se calculan los intereses de demora?",
   "Con interés simple: deuda × tipo anual × días de retraso ÷ 365. Los días se cuentan desde el siguiente al vencimiento hasta el del pago. No se calculan intereses sobre los intereses. Con 10.000 € durante un año completo, el tipo de Hacienda da 406,25 € y el interés legal, 325 €."
  ],
  [
   "Qué tipo se aplica a tu deuda",
   "Depende de a quién debes. Los impuestos llevan el interés de demora tributario: 4,0625 %, el interés legal más una cuarta parte. Las facturas entre empresas, o entre una empresa y un autónomo, llevan el de la Ley 3/2004: el tipo del Banco Central Europeo más ocho puntos, un 10,40 % en el segundo semestre de 2026. Si la ley no señala otro, se usa el interés legal del dinero. Y si el contrato tiene su propio tipo, escríbelo en el último campo."
  ],
  [
   "Factura impagada: puedes pedir 40 € más",
   "Entre empresas no hace falta avisar al cliente ni haberlo pactado. Pasado el plazo de pago, que es de 30 días si no acordasteis otro y de 60 como máximo, tienes derecho a los intereses y a una compensación fija de 40 € por los gastos de cobro. Una factura de 5000 € cobrada con 90 días de retraso suma 128,22 € de intereses: con la compensación puedes reclamar 168,22 €."
  ],
  [
   "El tipo de las facturas cambia cada seis meses",
   "El Tesoro lo publica en el BOE a final de junio y de diciembre. Si el retraso pasa de un semestre a otro, calcula cada tramo por separado con su tipo y suma los resultados. Los de Hacienda y el interés legal son más estables: se fijan en la Ley de Presupuestos, y mientras no hay una nueva siguen los de la anterior. Por eso 2023, 2024, 2025 y 2026 comparten cifras."
  ],
  [
   "Hacienda: demora no es lo mismo que recargo",
   "Son dos cosas distintas. El recargo es un porcentaje fijo por presentar o pagar fuera de plazo; los intereses dependen de los días. Según el caso puedes pagar uno, otro o los dos. Esta página calcula solo los intereses, que son los que verás en un aplazamiento o en una liquidación de Hacienda. Mira en la carta qué concepto te reclaman antes de comparar la cifra."
  ],
  [
   "Ejemplo práctico",
   "Marta aplaza 3000 € de IRPF y los paga 180 días después. Al 4,0625 %, los intereses son 60,10 €, 33 céntimos por día, y en total paga 3060,10 €. Al interés legal del 3,25 % serían 48,08 €. Si la deuda fuera una factura entre empresas, con el 10,40 % serían 153,86 €."
  ]
 ],
 "faq": [
  [
   "¿Cuál es el interés legal del dinero en 2026?",
   "El 3,25 %. Es el mismo desde 2023, porque se han prorrogado los Presupuestos de ese año."
  ],
  [
   "¿Cuánto es el interés de demora de Hacienda en 2026?",
   "El 4,0625 % anual."
  ],
  [
   "¿Y en 2027?",
   "Seguirán el 3,25 % y el 4,0625 % mientras no se apruebe una Ley de Presupuestos que los cambie. El tipo de las facturas entre empresas se renueva el 1 de enero."
  ],
  [
   "¿Cuánto son los intereses de 1000 euros por un mes de retraso?",
   "Con el tipo de Hacienda, 3,34 € por 30 días. Con el interés legal, 2,67 €."
  ],
  [
   "¿Puedo cobrar intereses de demora a un particular?",
   "Sí, desde que le reclamas el pago, al interés legal o al que figure en el contrato. El tipo del 10,40 % solo vale entre empresas y autónomos, o con la Administración."
  ]
 ],
 "fuentes": [
  [
   "Tabla de tipos de interés legal (Banco de España)",
   "https://clientebancario.bde.es/pcb/es/menu-horizontal/podemosayudarte/tiposinteres/guia_textual/tiposinteresreferenciaotrostiposfrecuentes/Tabla_tipos_de_interes_legal.html"
  ],
  [
   "Tabla de tipos de interés de demora (Banco de España)",
   "https://clientebancario.bde.es/pcb/es/menu-horizontal/podemosayudarte/tiposinteres/guia_textual/tiposinteresreferenciaotrostiposfrecuentes/tabla_tipos_interes_demora.html"
  ],
  [
   "Tipo de demora en operaciones comerciales, segundo semestre de 2026 (BOE)",
   "https://boe.es/boe/dias/2026/07/01/pdfs/BOE-A-2026-14327.pdf"
  ],
  [
   "Ley 3/2004 de lucha contra la morosidad (BOE)",
   "https://www.boe.es/buscar/pdf/2004/BOE-A-2004-21830-consolidado.pdf"
  ],
  [
   "Ley General Tributaria, artículo 26 (BOE)",
   "https://www.boe.es/buscar/act.php?id=BOE-A-2003-23186"
  ]
 ],
 "vigente": "diciembre de 2026"
}
PAGE*/
{id:'intereses-de-demora-espana',name:'Intereses de demora (España)',desc:'Intereses por pagar tarde a Hacienda, por una factura impagada o al interés legal del dinero.',
 f:[['c','Cantidad que se debe',3000,'$','El importe pendiente, sin recargos ni intereses anteriores.'],['d','Días de retraso',180,'días','Desde el día siguiente al vencimiento hasta el día del pago.'],['t','Tipo: 1 Hacienda, 2 interés legal, 3 factura entre empresas',1,'','1: 4,0625 %. 2: 3,25 %. 3: 10,40 %.'],['x','Otro tipo anual pactado',0,'%','Opcional: si tu contrato fija un interés de demora, escríbelo y se usa ese.']],
 run(v){const c=Math.max(0,v.c),d=Math.max(0,Math.round(v.d)),T=[4.0625,3.25,10.4],k=Math.min(3,Math.max(1,Math.round(v.t)||1)),x=Math.max(0,v.x),r=x>0?x:T[k-1],I=(q,n)=>c*q/100*n/365,N=q=>`${String(Math.round(q*10000)/10000).replace('.',',')} %`,it=I(r,d);
  const L=[],A=[],B=[],rows=[];for(const n of [...new Set([30,60,90,180,365,730,d])].filter(n=>n>0).sort((a,b)=>a-b)){L.push(`${n} d`);A.push(c);B.push(I(r,n));rows.push([n===1?'1 día':`${n} días`,fm2(I(T[0],n)),fm2(I(T[1],n)),fm2(I(T[2],n)),fm2(I(r,n))])}
  return{big:fm2(it),bigl:`Intereses de demora por ${d} ${d===1?'día':'días'} de retraso`,
   stats:[['Total a pagar',fm2(c+it)],['Tipo anual aplicado',N(r)],['Intereses por cada día',fm2(I(r,1))],['Con el interés legal (3,25 %)',fm2(I(3.25,d))],...(x<=0&&k===3?[['Compensación fija por gastos de cobro',fm2(40)]]:[])],
   chart:{L,A,B,an:'Deuda',bn:'Intereses'},head:['Retraso','Hacienda (4,0625 %)','Interés legal (3,25 %)','Facturas (10,40 %)','Con tu tipo'],rows,
   note:`Interés simple: deuda × tipo × días ÷ 365. ${x>0?'Usas el tipo que has escrito.':k===3?'El 10,40 % es el tipo del segundo semestre de 2026 y cambia cada seis meses; en un retraso largo hay que separar los tramos.':'Los tipos del 4,0625 % y del 3,25 % no han cambiado entre 2023 y 2026, así que sirve para todo ese periodo.'} No incluye los recargos de Hacienda ni las costas.`}}}
