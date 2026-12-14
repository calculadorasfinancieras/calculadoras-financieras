/*PAGE
{
 "pais": "es",
 "tema": "iva",
 "busqueda": "calculadora iva",
 "title": "Calculadora de IVA {año}: sumar o quitar el 21 %, 10 % y 4 %",
 "desc": "Calcula el IVA en España gratis: suma el 21 %, 10 % o 4 % a un precio o desglosa la base y la cuota de IVA de un importe que ya lo incluye.",
 "h1": "Calculadora de IVA (España)",
 "intro": "Escribe un importe y el tipo de IVA: verás cuánto IVA hay que sumar y, si el precio ya lo incluye, qué parte es base imponible y qué parte es impuesto. La tabla compara a la vez los tres tipos que existen en España.",
 "art": [
  [
   "¿Qué tipos de IVA hay en España?",
   "La Ley 37/1992 del Impuesto sobre el Valor Añadido fija tres tipos. El general es del 21 % (artículo 90) y se aplica a todo lo que no tenga un tipo especial: ropa, electrónica, servicios profesionales, reparaciones o suministros. El reducido del 10 % (artículo 91.Uno) se aplica, entre otros, a la mayoría de los alimentos, el agua, la vivienda nueva, la hostelería y la restauración, el transporte de viajeros y las entradas a cines, teatros y museos. El superreducido del 4 % (artículo 91.Dos) es para bienes de primera necesidad como el pan, la leche, los huevos, las frutas y verduras, el aceite de oliva, los libros y periódicos, los medicamentos de uso humano y las viviendas de protección oficial de régimen especial."
  ],
  [
   "¿Cómo se suma el IVA a un precio?",
   "Multiplica la base imponible por 1,21 si el tipo es del 21 %, por 1,10 si es del 10 % o por 1,04 si es del 4 %. Por ejemplo, una factura de 1000 euros más IVA al 21 % suma 210 euros de cuota y queda en 1210 euros. Es la operación habitual al preparar un presupuesto o una factura a partir de un precio sin impuestos."
  ],
  [
   "¿Cómo se quita el IVA de un precio que ya lo incluye?",
   "Divide el precio final entre 1,21 (o entre 1,10 o 1,04 según el tipo) para obtener la base imponible; la diferencia con el precio es la cuota de IVA. No es correcto restar el 21 % del total, porque el impuesto se calcula sobre la base y no sobre el precio final: restar el 21 % a 1210 euros daría 955,90 euros en lugar de 1000. La calculadora hace las dos operaciones a la vez para que elijas la que necesitas."
  ],
  [
   "¿Se paga IVA en Canarias, Ceuta y Melilla?",
   "No. El artículo 3 de la Ley del IVA excluye estos territorios. En Canarias se aplica el Impuesto General Indirecto Canario (IGIC), con un tipo general del 7 %, y en Ceuta y Melilla el Impuesto sobre la Producción, los Servicios y la Importación (IPSI). Si vendes desde la Península a esos territorios, la operación se trata como una exportación a efectos del IVA."
  ],
  [
   "Ejemplo práctico",
   "Con un importe de 1000 euros al 21 %: si el importe no incluye IVA, la cuota es de 210 euros y el total, 1210 euros. Si ya lo incluye, la base imponible es de 826,45 euros y el IVA, 173,55 euros. Con el mismo importe, el IVA sería de 100 euros al 10 % y de 40 euros al 4 %."
  ]
 ],
 "faq": [
  [
   "¿Cómo calculo el 21 % de IVA rápido?",
   "Multiplica la base por 0,21 para obtener la cuota de IVA y por 1,21 para obtener el total con IVA."
  ],
  [
   "¿Cómo saco la base imponible de un precio con IVA?",
   "Divide el precio entre 1,21 (o 1,10 o 1,04 según el tipo). El resultado es la base y el resto, el IVA."
  ],
  [
   "¿Qué lleva IVA del 10 %?",
   "Entre otros, la mayoría de alimentos que no tienen el 4 %, el agua, la vivienda nueva, la hostelería y restauración, el transporte de viajeros y las entradas a espectáculos culturales."
  ],
  [
   "¿Qué productos tienen IVA del 4 %?",
   "Pan, leche, quesos, huevos, frutas, verduras, legumbres, aceite de oliva, libros, periódicos, medicamentos de uso humano, compresas y tampones, entre otros (artículo 91.Dos de la Ley del IVA)."
  ],
  [
   "¿Hay alguna rebaja temporal del IVA en 2026?",
   "En 2026 hubo una rebaja temporal del IVA de la energía entre marzo y junio. A diciembre de 2026 rigen los tipos ordinarios del 21 %, 10 % y 4 %."
  ]
 ],
 "fuentes": [
  [
   "Ley 37/1992 del IVA, artículos 3, 90 y 91 (BOE)",
   "https://www.boe.es/buscar/pdf/1992/BOE-A-1992-28740-consolidado.pdf"
  ],
  [
   "Tipos impositivos del IVA en 2026 (Agencia Tributaria)",
   "https://sede.agenciatributaria.gob.es/static_files/Sede/Tema/IVA/IVA_reperc/Tipos_IVA_2026%2007%20mayo%202026.pdf"
  ]
 ],
 "vigente": "diciembre de 2026"
}
PAGE*/
{id:'iva-espana',name:'IVA (España)',desc:'Suma el IVA a un precio o desglosa el IVA incluido, con los tipos del 21 %, 10 % y 4 %.',
 f:[['x','Importe',1000,'$'],['t','Tipo de IVA',21,'%']],
 run(v){const x=Math.max(0,v.x),t=Math.max(0,v.t)/100,base=x/(1+t);
  const rows=[4,10,21].map(r=>[`${r} %`,x*r/100,x*(1+r/100),x-x/(1+r/100)]);
  return{big:fm2(x*(1+t)),bigl:'Total con IVA',
   stats:[['IVA a sumar',fm2(x*t)],['Si el importe ya incluye IVA: base imponible',fm2(base)],['Si el importe ya incluye IVA: cuota de IVA',fm2(x-base)]],
   chart:{L:rows.map(r=>r[0]),A:rows.map(()=>x),B:rows.map(r=>r[1]),an:'Base imponible',bn:'IVA'},
   head:['Tipo','IVA a sumar','Total con IVA','IVA incluido en el importe'],rows,
   note:'Tipo general del 21 %, reducido del 10 % y superreducido del 4 % (Ley 37/1992, arts. 90 y 91). En Canarias se aplica el IGIC y en Ceuta y Melilla el IPSI, no el IVA.'}}}
