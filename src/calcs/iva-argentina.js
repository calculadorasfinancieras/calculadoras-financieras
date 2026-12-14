/*PAGE
{
 "pais": "ar",
 "tema": "iva",
 "busqueda": "calculadora iva",
 "title": "Calculadora de IVA Argentina {año}: 21 %, 10,5 % y 27 %",
 "desc": "Calculá el IVA en Argentina: sumá el 21 %, 10,5 % o 27 % a un precio neto o discriminá el IVA contenido en un precio final. Gratis y al instante.",
 "h1": "Calculadora de IVA (Argentina)",
 "intro": "Escribí un importe y la alícuota: vas a ver el IVA que hay que sumar y, si el precio ya lo incluye, cuánto es neto gravado y cuánto IVA contenido. La tabla compara las tres alícuotas de la ley con el mismo importe.",
 "art": [
  [
   "¿Cuáles son las alícuotas del IVA en Argentina?",
   "El artículo 28 de la Ley de Impuesto al Valor Agregado (texto ordenado en 1997) fija una alícuota general del 21 %. La alícuota reducida del 10,5 % se aplica, entre otros, a la carne y los animales vivos, las frutas y verduras frescas, los granos y legumbres secas, la harina de trigo, el pan y las facturas, los fertilizantes y las labores agrícolas como la siembra y la cosecha. La alícuota incrementada del 27 % se aplica a la electricidad, el gas, el agua corriente y ciertos servicios de telecomunicaciones cuando no son para una vivienda y el comprador es responsable inscripto o monotributista."
  ],
  [
   "¿Cómo se suma el IVA a un precio neto?",
   "Multiplicá el neto por 1,21 (o por 1,105 o 1,27, según la alícuota). Un servicio de 100.000 pesos más IVA del 21 % suma 21.000 pesos de impuesto y el total facturado es de 121.000. Es la cuenta que se hace al emitir una factura A, en la que el IVA va discriminado."
  ],
  [
   "¿Cómo se discrimina el IVA de un precio final?",
   "Dividí el precio final entre 1,21 para obtener el neto gravado; la diferencia es el IVA contenido. No sirve restar el 21 % al precio: a 121.000 pesos le restarías 25.410 y el neto quedaría en 95.590, cuando en realidad es 100.000. Este cálculo sirve para saber cuánto IVA pagaste en una compra con factura B o ticket de consumidor final."
  ],
  [
   "¿Qué es el IVA crédito fiscal y el débito fiscal?",
   "El débito fiscal es el IVA que cobrás en tus ventas y el crédito fiscal, el que te facturaron tus proveedores. Los responsables inscriptos ingresan cada mes la diferencia entre ambos. Los monotributistas no discriminan IVA en sus facturas porque el impuesto está incluido en su cuota mensual, y los consumidores finales no pueden computar el IVA de sus compras."
  ],
  [
   "Ejemplo práctico",
   "Con un neto de 100.000 pesos al 21 %, el IVA es de 21.000 pesos y el precio final, 121.000. Si esos 100.000 pesos ya incluyen IVA, el neto gravado es de 82.644,63 pesos y el IVA contenido, 17.355,37. Con el mismo neto, el IVA sería de 10.500 pesos al 10,5 % y de 27.000 pesos al 27 %."
  ]
 ],
 "faq": [
  [
   "¿Cómo calculo el 21 % de IVA?",
   "Multiplicá el neto por 0,21 para obtener el IVA y por 1,21 para obtener el precio final."
  ],
  [
   "¿Cómo saco el IVA de un precio final?",
   "Dividí el precio final entre 1,21. El resultado es el neto gravado y la diferencia es el IVA contenido."
  ],
  [
   "¿Qué productos tienen IVA del 10,5 %?",
   "Entre otros, carnes, frutas y verduras frescas, granos, legumbres secas, harina de trigo, pan, miel a granel y fertilizantes, según el artículo 28 de la Ley de IVA."
  ],
  [
   "¿Cuándo se aplica el 27 %?",
   "A la electricidad, el gas, el agua corriente y ciertas telecomunicaciones que no son para una vivienda, cuando el comprador es responsable inscripto o monotributista."
  ],
  [
   "¿El monotributista cobra IVA?",
   "No lo discrimina en sus facturas: el componente impositivo de su cuota mensual reemplaza al IVA."
  ]
 ],
 "fuentes": [
  [
   "Ley de Impuesto al Valor Agregado, texto ordenado 1997, artículo 28 (Argentina.gob.ar)",
   "https://www.argentina.gob.ar/normativa/nacional/ley-23349-42701/actualizacion"
  ]
 ],
 "vigente": "diciembre de 2026"
}
PAGE*/
{id:'iva-argentina',name:'IVA (Argentina)',desc:'Suma el IVA del 21 %, 10,5 % o 27 % a un precio neto o discrimina el IVA de un precio final.',
 f:[['x','Importe',100000,'$'],['t','Alícuota de IVA',21,'%']],
 run(v){const x=Math.max(0,v.x),t=Math.max(0,v.t)/100,base=x/(1+t);
  const rows=[10.5,21,27].map(r=>[`${String(r).replace('.',',')} %`,x*r/100,x*(1+r/100),x-x/(1+r/100)]);
  return{big:fm2(x*(1+t)),bigl:'Precio final con IVA',
   stats:[['IVA a sumar',fm2(x*t)],['Si el precio ya incluye IVA: neto gravado',fm2(base)],['Si el precio ya incluye IVA: IVA contenido',fm2(x-base)]],
   chart:{L:rows.map(r=>r[0]),A:rows.map(()=>x),B:rows.map(r=>r[1]),an:'Neto gravado',bn:'IVA'},
   head:['Alícuota','IVA a sumar','Precio final','IVA contenido en el importe'],rows,
   note:'Alícuota general del 21 %, reducida del 10,5 % e incrementada del 27 % (Ley de IVA, t. o. 1997, art. 28). El 27 % se aplica a ciertos servicios públicos que no son para vivienda cuando el comprador es responsable inscripto o monotributista.'}}}
