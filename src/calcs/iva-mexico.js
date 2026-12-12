/*PAGE
{
 "pais": "mx",
 "title": "Calculadora de IVA México: agregar o quitar el 16 %",
 "desc": "Calcula el IVA en México: agrega el 16 % a un precio o desglosa el IVA incluido. Con tasa del 8 % y del 0 % para comparar.",
 "h1": "Calculadora de IVA (México)",
 "intro": "Escribe un importe y la tasa: verás el IVA que hay que agregar y, si el precio ya lo incluye, cuánto es base y cuánto impuesto.",
 "art": [
  ["¿Cuál es la tasa del IVA en México?", "La tasa general del Impuesto al Valor Agregado es del 16 %, según el artículo 1 de la Ley del IVA. Algunos productos, como la mayoría de alimentos y las medicinas de patente, tributan al 0 % (artículo 2-A). En la región fronteriza existe un estímulo fiscal que permite aplicar el 8 % a los contribuyentes que cumplen sus requisitos."],
  ["¿Cómo se agrega el IVA a un precio?", "Multiplica el importe sin impuesto por 1,16. Por ejemplo, 1000 pesos más IVA son 1160 pesos: 1000 de base y 160 de impuesto."],
  ["¿Cómo se quita el IVA de un precio que ya lo incluye?", "Divide el precio entre 1,16 para obtener la base; la diferencia es el IVA. No sirve restar el 16 % del total, porque el impuesto se calcula sobre la base y no sobre el precio final."],
  ["Ejemplo práctico", "Con un importe de 10.000 pesos al 16 %: si el importe no incluye IVA, el impuesto es de 1600 pesos y el total, 11.600. Si ya lo incluye, la base es de 8620,69 pesos y el IVA, 1379,31."]
 ],
 "fuentes": [
  ["Ley del Impuesto al Valor Agregado, artículos 1 y 2-A (Cámara de Diputados)", "https://www.diputados.gob.mx/LeyesBiblio/pdf/LIVA.pdf"]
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
