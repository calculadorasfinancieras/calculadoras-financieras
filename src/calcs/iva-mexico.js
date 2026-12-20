/*PAGE
{
 "pais": "mx",
 "tema": "iva",
 "busqueda": "calculadora iva",
 "title": "Calculadora de IVA México {año}: agregar o quitar el 16 %",
 "desc": "Calcula el IVA en México: agrega el 16 % a un precio o desglosa el IVA incluido. Con tasa del 8 % y del 0 % para comparar.",
 "h1": "Calculadora de IVA (México)",
 "intro": "El IVA en México es del 16 %: 100 pesos más IVA son 116 pesos. Con esta calculadora de IVA escribe un importe y la tasa: verás el IVA que hay que agregar y, si el precio ya lo incluye, cuánto es base y cuánto impuesto.",
 "art": [
  [
   "¿Cuál es la tasa del IVA en México?",
   "La tasa general del Impuesto al Valor Agregado es del 16 %, según el artículo 1 de la Ley del IVA. Algunos productos, como la mayoría de alimentos y las medicinas de patente, tributan al 0 % (artículo 2-A). En la región fronteriza existe un estímulo fiscal que permite aplicar el 8 % a los contribuyentes que cumplen sus requisitos. La tabla de la calculadora compara las tres tasas con el mismo importe."
  ],
  [
   "¿Cómo se agrega el IVA a un precio?",
   "Multiplica el importe sin impuesto por 1,16. Por ejemplo, 1000 pesos más IVA son 1160 pesos: 1000 de base y 160 de impuesto. Es lo que hay que hacer al preparar una cotización o una factura a partir de un precio neto."
  ],
  [
   "¿Cómo se quita el IVA de un precio que ya lo incluye?",
   "Divide el precio entre 1,16 para obtener la base; la diferencia es el IVA. No sirve restar el 16 % del total, porque el impuesto se calcula sobre la base y no sobre el precio final: restar el 16 % de 1160 daría 974,40 en lugar de 1000."
  ],
  [
   "Ejemplo práctico",
   "Con un importe de 10.000 pesos al 16 %: si el importe no incluye IVA, el impuesto es de 1600 pesos y el total, 11.600. Si ya lo incluye, la base es de 8620,69 pesos y el IVA, 1379,31."
  ]
 ],
 "faq": [
  [
   "¿Cuánto es el IVA de 100 pesos?",
   "16 pesos: 100 pesos más IVA son 116. Si los 100 pesos ya incluyen el IVA, la base es de 86,21 pesos y el impuesto, de 13,79."
  ],
  [
   "¿Cuánto es 1100 menos IVA?",
   "Si los 1100 pesos ya incluyen el IVA del 16 %, el precio sin IVA es 1100 entre 1,16: 948,28 pesos, y el IVA incluido, 151,72 pesos. Restar el 16 % directamente (924 pesos) da un resultado equivocado."
  ],
  [
   "¿Cómo saco el IVA de un total?",
   "Divide el total entre 1,16 para obtener el precio sin IVA; resta ese resultado del total y tendrás el IVA incluido."
  ],
  [
   "¿Cómo se suma o se quita el IVA en una calculadora normal?",
   "Para más IVA, escribe el precio y multiplica por 1.16. Para quitar el IVA, escribe el total y divide entre 1.16. Con 500 pesos: 580 con IVA agregado, o 431,03 de precio sin IVA si ya lo incluía."
  ],
  [
   "¿Qué diferencia hay entre tasa 0 % y exento?",
   "En la tasa 0 % la operación causa IVA a una tasa de cero y quien vende puede acreditar el IVA de sus compras. En las operaciones exentas no se causa el impuesto y tampoco se puede acreditar el IVA pagado en las compras relacionadas."
  ],
  [
   "¿Qué es el IVA trasladado y el IVA acreditable?",
   "El trasladado es el IVA que cobras a tus clientes en tus ventas; el acreditable, el que te trasladaron tus proveedores y puedes restar del que cobraste. La diferencia es lo que se paga al SAT."
  ],
  [
   "¿Qué productos tienen IVA al 0 %?",
   "Entre otros, la mayoría de alimentos y las medicinas de patente, con las excepciones que señala el artículo 2-A de la Ley del IVA."
  ]
 ],
 "fuentes": [
  [
   "Ley del Impuesto al Valor Agregado, artículos 1 y 2-A (Cámara de Diputados)",
   "https://www.diputados.gob.mx/LeyesBiblio/pdf/LIVA.pdf"
  ]
 ],
 "vigente": "diciembre de 2026"
}
PAGE*/
{id:'iva-mexico',name:'IVA (México)',desc:'Agrega el 16 % de IVA a un precio o desglosa el IVA que ya incluye.',
 f:[['x','Importe',10000,'$'],['t','Tasa de IVA',16,'%']],
 run(v){const x=Math.max(0,v.x),t=Math.max(0,v.t)/100,base=x/(1+t);
  const rows=[0,8,16].map(r=>[`${r} %`,x,x*r/100,x*(1+r/100)]);
  return{big:fm2(x*(1+t)),bigl:'Total con IVA agregado',
   stats:[['IVA a agregar',fm2(x*t)],['Si ya incluye IVA: base',fm2(base)],['Si ya incluye IVA: impuesto',fm2(x-base)]],
   chart:{L:rows.map(r=>r[0]),A:rows.map(r=>r[1]),B:rows.map(r=>r[2]),an:'Base',bn:'IVA'},
   head:['Tasa','Base','IVA','Total'],rows,
   note:'Tasa general del 16 %. El 0 % aplica a la mayoría de alimentos y medicinas, y el 8 % solo a contribuyentes de la región fronteriza con el estímulo fiscal.'}}}
