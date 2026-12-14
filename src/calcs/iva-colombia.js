/*PAGE
{
 "pais": "co",
 "tema": "iva",
 "busqueda": "calculadora iva",
 "title": "Calculadora de IVA Colombia {año}: sumar o quitar el 19 %",
 "desc": "Calcula el IVA en Colombia: suma el 19 % o el 5 % a un valor o saca el IVA incluido para conocer la base gravable. Gratis y con la tarifa vigente.",
 "h1": "Calculadora de IVA (Colombia)",
 "intro": "Escribe un valor y la tarifa: verás el IVA que hay que sumar y, si el precio ya lo trae incluido, cuánto es base gravable y cuánto impuesto. La tabla compara la tarifa general del 19 %, la diferencial del 5 % y los bienes excluidos o exentos.",
 "art": [
  [
   "¿Cuáles son las tarifas del IVA en Colombia?",
   "La tarifa general del impuesto sobre las ventas es del 19 %, según el artículo 468 del Estatuto Tributario, y se aplica a todos los bienes y servicios que no tengan otra tarifa expresa. El artículo 468-1 fija una tarifa diferencial del 5 % para una lista cerrada de bienes, entre ellos algunos alimentos procesados, los licores, vinos y aperitivos, y las baterías de vehículos eléctricos. Además hay bienes excluidos (artículo 424), que no causan IVA, y bienes exentos (artículos 477 y siguientes), que tienen tarifa 0 % pero permiten al productor recuperar el IVA de sus compras."
  ],
  [
   "¿Cómo se suma el IVA a un valor?",
   "Multiplica la base gravable por 1,19 si la tarifa es la general o por 1,05 si es la diferencial. Un servicio de 1.000.000 de pesos más IVA del 19 % causa 190.000 pesos de impuesto y el total facturado es de 1.190.000 pesos."
  ],
  [
   "¿Cómo se saca el IVA de un precio que ya lo incluye?",
   "Divide el precio entre 1,19 (o entre 1,05) para obtener la base gravable; la diferencia es el IVA. No sirve restar el 19 % del total, porque el impuesto se calcula sobre la base: restar el 19 % a 1.190.000 pesos daría 963.900 y no 1.000.000. Este cálculo es útil para separar el IVA descontable de una factura de compra."
  ],
  [
   "¿Qué diferencia hay entre excluido y exento?",
   "Los bienes excluidos no están sometidos al IVA: no se cobra el impuesto y quien los vende no puede pedir la devolución del IVA que pagó en sus compras. Los bienes exentos sí están gravados, pero a la tarifa del 0 %, y el productor puede pedir la devolución o compensación del IVA de sus insumos. Para el comprador final el efecto es el mismo: no paga IVA. Un ejemplo de bienes excluidos son las bicicletas y las motos eléctricas de hasta 50 UVT; las exportaciones son operaciones exentas."
  ],
  [
   "Ejemplo práctico",
   "Con un valor de 1.000.000 de pesos a la tarifa general del 19 %, el IVA es de 190.000 pesos y el total, 1.190.000. Si ese 1.000.000 ya incluye IVA, la base gravable es de 840.336 pesos y el IVA incluido, 159.664. A la tarifa del 5 %, el IVA sería de 50.000 pesos."
  ]
 ],
 "faq": [
  [
   "¿Cómo calculo el 19 % de IVA?",
   "Multiplica el valor sin IVA por 0,19 para obtener el impuesto y por 1,19 para obtener el total."
  ],
  [
   "¿Cómo quito el IVA a un valor?",
   "Divide el valor entre 1,19. El resultado es la base gravable y la diferencia es el IVA."
  ],
  [
   "¿Qué productos tienen IVA del 5 %?",
   "Los que enumera el artículo 468-1 del Estatuto Tributario, entre ellos algunos alimentos procesados como harinas, pastas, café, azúcar o chocolate, los licores, vinos y aperitivos y las baterías para vehículos eléctricos."
  ],
  [
   "¿Cuánto vale la UVT en 2026?",
   "52.374 pesos, según la Resolución DIAN 000238 de 2025. Algunos límites del IVA, como el de las motos eléctricas excluidas, se expresan en UVT."
  ],
  [
   "¿Va a cambiar el IVA en 2027?",
   "En diciembre de 2026 el Congreso tramita un proyecto de ley que propone cambios en el IVA de algunos productos. Mientras no se apruebe, rigen las tarifas del 19 % y el 5 %; si cambian, actualizaremos la calculadora."
  ]
 ],
 "fuentes": [
  [
   "Concepto DIAN 8857 de 2025: tarifa general del 19 % y tarifa del 5 % (artículos 468 y 468-1 del Estatuto Tributario)",
   "https://normograma.dian.gov.co/dian/compilacion/docs/oficio_dian_8857_2025.htm"
  ],
  [
   "Concepto DIAN 3084 de 2026: bienes excluidos y tarifa del 5 % de motos eléctricas",
   "https://normograma.dian.gov.co/dian/compilacion/docs/oficio_dian_3084_2026.htm"
  ],
  [
   "Listado de bienes de la canasta familiar con tarifa del 5 % y 0 % (DIAN)",
   "https://www.dian.gov.co/impuestos/Reforma%20Tributaria%20Estructural/Listado%20completo%20IVA%20Canasta%20Familiar.pdf"
  ],
  [
   "Concepto DIAN 4031 de 2026: tarifa del 5 % de licores, vinos y aperitivos",
   "https://normograma.dian.gov.co/dian/compilacion/docs/oficio_dian_4031_2026.htm"
  ],
  [
   "Resolución DIAN 000238 de 2025: valor de la UVT 2026",
   "https://normograma.dian.gov.co/dian/compilacion/docs/resolucion_dian_0238_2025.htm"
  ]
 ],
 "vigente": "diciembre de 2026"
}
PAGE*/
{id:'iva-colombia',name:'IVA (Colombia)',desc:'Suma el IVA del 19 % o del 5 % a un precio o desglosa el IVA que ya viene incluido.',
 f:[['x','Valor',1000000,'$'],['t','Tarifa de IVA',19,'%']],
 run(v){const x=Math.max(0,v.x),t=Math.max(0,v.t)/100,base=x/(1+t);
  const rows=[['Excluido o exento',0],['Diferencial',5],['General',19]].map(([n,r])=>[`${n} (${r} %)`,x*r/100,x*(1+r/100),x-x/(1+r/100)]);
  return{big:fm(x*(1+t)),bigl:'Valor total con IVA',
   stats:[['IVA a cobrar',fm(x*t)],['Si el valor ya incluye IVA: base gravable',fm(base)],['Si el valor ya incluye IVA: IVA incluido',fm(x-base)]],
   chart:{L:rows.map(r=>r[0]),A:rows.map(()=>x),B:rows.map(r=>r[1]),an:'Base',bn:'IVA'},
   head:['Tarifa','IVA a sumar','Total con IVA','IVA incluido en el valor'],rows,
   note:'Tarifa general del 19 % (Estatuto Tributario, art. 468) y diferencial del 5 % (art. 468-1). Los bienes excluidos no causan IVA y los exentos tienen tarifa 0 %. Valores redondeados a pesos.'}}}
