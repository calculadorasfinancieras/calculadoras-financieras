/*PAGE
{
 "pais": "cl",
 "tema": "iva",
 "busqueda": "calculadora iva",
 "title": "Calculadora de IVA Chile {año}: agregar o sacar el 19 %",
 "desc": "Calcula el IVA en Chile: agrega el 19 % a un monto neto o saca el IVA de un precio con IVA incluido. Con impuestos adicionales a bebidas y lujo.",
 "h1": "Calculadora de IVA (Chile)",
 "intro": "Escribe un monto y verás el IVA del 19 % que hay que agregar o, si el precio ya lo incluye, cuánto es neto y cuánto impuesto. Si el producto paga un impuesto adicional (bebidas, licores o artículos de lujo), agrégalo en su campo y la calculadora lo suma sobre la misma base.",
 "art": [
  [
   "¿Cuál es la tasa del IVA en Chile?",
   "La tasa del Impuesto al Valor Agregado es del 19 % sobre la base imponible, según el artículo 14 del Decreto Ley 825, vigente desde octubre de 2003. Se aplica a la venta de bienes y, desde la Ley 21.420 de 2023, también a la mayoría de los servicios. Quedan fuera, entre otros, las prestaciones de salud ambulatoria, la educación, el transporte de pasajeros y el arriendo de inmuebles sin amoblar. Las personas que emiten boleta de honorarios no cobran IVA, sino que tienen retención de impuesto a la renta."
  ],
  [
   "¿Cómo se agrega y cómo se saca el IVA?",
   "Para agregar el IVA a un monto neto, multiplícalo por 1,19: 100.000 pesos netos quedan en 119.000 con IVA. Para sacar el IVA de un precio que ya lo incluye, divide el precio entre 1,19: de 119.000 pesos, 100.000 son neto y 19.000 son IVA. Restar el 19 % al precio final es un error frecuente: de 119.000 daría 96.390, no 100.000."
  ],
  [
   "¿Qué son los impuestos adicionales?",
   "Algunos productos pagan, además del IVA, un impuesto adicional que se calcula sobre la misma base. Según el artículo 42 del DL 825, las bebidas analcohólicas pagan un 10 % (18 % si tienen más de 15 gramos de azúcar por 240 ml), los vinos, cervezas y sidras un 20,5 % y los licores, pisco y whisky un 31,5 %. El artículo 37 grava con un 15 % artículos de lujo como joyas, artículos de oro o platino y pieles finas. La tabla de la calculadora muestra cada caso con tu monto."
  ],
  [
   "¿Boleta o factura?",
   "En la venta al consumidor final se emite boleta y el precio publicado ya incluye el IVA. La factura se usa cuando el comprador es contribuyente y la compra tiene relación con su giro: solo la factura le da derecho a usar ese IVA como crédito fiscal y descontarlo del IVA de sus ventas. Por eso las empresas suelen trabajar con precios netos y los comercios minoristas con precios con IVA incluido."
  ],
  [
   "Ejemplo práctico",
   "Con un monto neto de 100.000 pesos al 19 %, el IVA es de 19.000 pesos y el total, 119.000. Si esos 100.000 pesos ya incluyen IVA, el neto es de 84.034 pesos y el IVA, 15.966. Para una bebida azucarada de 100.000 pesos netos, al 19 % de IVA se suma un 18 % de impuesto adicional y el total sube a 137.000 pesos."
  ]
 ],
 "faq": [
  [
   "¿Cómo calculo el IVA de un monto en Chile?",
   "Multiplica el monto neto por 0,19 para obtener el IVA y por 1,19 para obtener el total."
  ],
  [
   "¿Cómo saco el neto de un precio con IVA?",
   "Divide el precio entre 1,19. La diferencia entre el precio y el neto es el IVA."
  ],
  [
   "¿Los servicios pagan IVA en Chile?",
   "Sí, desde 2023 la mayoría de los servicios paga IVA (Ley 21.420). Hay excepciones como la salud ambulatoria, la educación, el transporte de pasajeros y las sociedades de profesionales inscritas en el registro del SII."
  ],
  [
   "¿Las compras en plataformas extranjeras pagan IVA?",
   "Sí. Los servicios digitales de proveedores extranjeros pagan el 19 % y, desde octubre de 2025, también los bienes de hasta 500 dólares comprados a vendedores extranjeros por internet."
  ],
  [
   "¿El impuesto adicional se calcula sobre el precio con IVA?",
   "No. Se calcula sobre la misma base neta que el IVA, y los dos se suman al neto."
  ]
 ],
 "fuentes": [
  [
   "Decreto Ley 825, Ley sobre Impuesto a las Ventas y Servicios, artículos 14, 37 y 42 (SII)",
   "https://www.sii.cl/normativa_legislacion/dl825.pdf"
  ],
  [
   "IVA en los servicios desde 2023, Ley 21.420 (SII)",
   "https://www.sii.cl/destacados/iva_prestacion_servicios/"
  ],
  [
   "Boleta y factura: cuándo corresponde cada una (SII)",
   "https://www.sii.cl/noticias/2024/191224noti01smn.htm"
  ]
 ],
 "vigente": "diciembre de 2026"
}
PAGE*/
{id:'iva-chile',name:'IVA (Chile)',desc:'Agrega el 19 % de IVA a un monto neto o desglosa el IVA de un precio con IVA incluido.',
 f:[['x','Monto',100000,'$'],['t','Tasa de IVA',19,'%'],['a','Impuesto adicional (si aplica)',0,'%']],
 run(v){const x=Math.max(0,v.x),t=Math.max(0,v.t)/100,a=Math.max(0,v.a)/100,base=x/(1+t+a);
  const cases=[['Solo IVA',0],['Sin alcohol',10],['Azucaradas',18],['Lujo',15],['Vino y cerveza',20.5],['Licores',31.5]];
  const rows=cases.map(([n,r])=>[`${n} (${String(r).replace('.',',')} %)`,x,x*0.19,x*r/100,x*(1.19+r/100)]);
  return{big:fm(x*(1+t+a)),bigl:'Total con impuestos',
   stats:[['IVA',fm(x*t)],['Impuesto adicional',fm(x*a)],['Si el monto ya incluye impuestos: neto',fm(base)],['Si el monto ya incluye impuestos: IVA',fm(base*t)]],
   chart:{L:cases.map(c=>c[0]),A:rows.map(r=>r[2]),B:rows.map(r=>r[3]),an:'IVA (19 %)',bn:'Impuesto adicional'},
   head:['Producto','Neto','IVA 19 %','Adicional','Total'],rows,
   note:'IVA del 19 % (DL 825, art. 14). Los impuestos adicionales de los artículos 37 y 42 se calculan sobre la misma base que el IVA y se suman a él. Los montos se redondean a pesos.'}}}
