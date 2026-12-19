/*PAGE
{
 "pais": "mx",
 "tema": "honorarios",
 "busqueda": "calculadora de honorarios",
 "title": "Calculadora de honorarios {año}: ISR, IVA y retenciones",
 "desc": "Calcula tu recibo de honorarios en México: IVA, retención de ISR del 10 % y de IVA, y cuánto te depositan. También al revés: cuánto cobrar para recibir un neto.",
 "h1": "Calculadora de honorarios (México)",
 "intro": "Por 10.000 pesos de honorarios a una empresa facturas 11.600 con IVA y te depositan 9533,33: te retiene 1000 pesos de ISR (10 %) y 1066,67 de IVA (dos terceras partes). Esta calculadora de honorarios hace el desglose del recibo y también la cuenta al revés, desde lo que quieres recibir.",
 "art": [
  [
   "¿Cómo se calculan los honorarios con retenciones?",
   "Se parte del precio de tu servicio sin IVA, el subtotal. Le sumas el IVA del 16 % y tienes el total de la factura. Si tu cliente es una persona moral, resta dos retenciones: el 10 % del subtotal a cuenta de tu ISR (artículo 106 de la Ley del ISR) y dos terceras partes del IVA (artículo 3 del Reglamento de la Ley del IVA), que equivalen al 10,6667 % del subtotal. Lo que queda es el 95,33 % de tu precio."
  ],
  [
   "Cuánto cobrar para recibir una cantidad exacta",
   "Divide lo que quieres recibir entre 0,953333. Para que te depositen 10.000 pesos tienes que cobrar 10.489,51 más IVA: la factura suma 12.167,83 y las retenciones, 2167,83. Pon un 1 en «La cantidad es lo que quiero recibir» y la calculadora lo hace sola."
  ],
  [
   "¿Si el cliente es una persona física?",
   "No hay retenciones: te paga el total de la factura, 11.600 pesos en el ejemplo. Eso no significa que ganes más. El IVA completo y el ISR los declaras tú, así que conviene apartar ese dinero el mismo día en que cobras."
  ],
  [
   "El depósito no es todo tuyo",
   "De los 9533,33 pesos que recibes de la empresa, 533,33 son la tercera parte del IVA que no te retuvieron: los entregas al SAT en la declaración mensual, después de restar el IVA de tus gastos. Quitando esa parte te quedan 9000 pesos, y sobre tu utilidad calculas el pago provisional de ISR con la tarifa del mes. Los 1000 pesos retenidos se restan de ese pago."
  ],
  [
   "Honorarios o RESICO: qué cambia",
   "En el Régimen Simplificado de Confianza la empresa retiene solo el 1,25 % de ISR en lugar del 10 %. Con el mismo servicio de 10.000 pesos te depositan 10.408,33, y el IVA se retiene igual. A cambio, en RESICO no puedes deducir gastos para el ISR. Pon un 1 en el campo de RESICO para comparar los dos casos con tus cifras."
  ],
  [
   "Ejemplo práctico",
   "Un diseñador cobra 10.000 pesos por un proyecto a una empresa. Su recibo lleva 10.000 de honorarios más 1600 de IVA, 11.600 en total. La empresa le retiene 1000 pesos de ISR y 1066,67 de IVA, y le deposita 9533,33. Al mes siguiente declara los 533,33 pesos de IVA que faltan y resta los 1000 de su pago provisional de ISR."
  ]
 ],
 "faq": [
  [
   "¿Qué porcentaje se retiene en un recibo de honorarios?",
   "El 10 % de ISR y el 10,6667 % de IVA, las dos terceras partes del 16 %. En total, el 20,67 % del subtotal, si el cliente es una persona moral."
  ],
  [
   "¿La retención del 10 % es el impuesto definitivo?",
   "No. Es un adelanto: lo acreditas en tus pagos provisionales del mes y en la declaración anual. Según tus ingresos y gastos, puedes tener que pagar más o recuperar parte."
  ],
  [
   "¿Los honorarios médicos llevan IVA?",
   "Depende del servicio: algunos servicios profesionales de medicina están exentos. Si es tu caso, pon 0 % en el campo de IVA y la calculadora quita también su retención."
  ],
  [
   "¿Es lo mismo que honorarios asimilados a salarios?",
   "No. En los asimilados no facturas IVA ni haces pagos mensuales: quien te paga retiene el ISR con la tarifa de sueldos y te entrega un recibo de nómina."
  ],
  [
   "¿Cómo sé si mi cliente es persona moral?",
   "Por su RFC: el de una persona moral tiene 12 caracteres; el de una persona física, 13."
  ]
 ],
 "fuentes": [
  [
   "Ley del Impuesto sobre la Renta, artículo 106 (Cámara de Diputados)",
   "https://www.diputados.gob.mx/LeyesBiblio/pdf/LISR.pdf"
  ],
  [
   "Retención del 10 % por servicios profesionales: reforma DOF 9/12/2019 (Cámara de Diputados)",
   "https://www.diputados.gob.mx/LeyesBiblio/ref/lisr/LISR_ref03_09dic19.pdf"
  ],
  [
   "Reglamento de la Ley del IVA, artículo 3: retención de dos terceras partes",
   "https://www.gob.mx/cms/uploads/attachment/file/431963/28_riva.pdf"
  ]
 ],
 "vigente": "diciembre de 2026"
}
PAGE*/
{id:'honorarios-mexico',name:'Honorarios (México)',desc:'Desglose del recibo de honorarios: IVA, retenciones de ISR e IVA y cuánto te depositan, o cuánto cobrar para un neto.',
 f:[['m','Cantidad',10000,'$','Tu precio sin IVA, o lo que quieres recibir si marcas 1 en el campo siguiente.'],['q','La cantidad es lo que quiero recibir: 1 sí, 0 no',0,'','0: es tu precio antes de IVA. 1: calcula cuánto facturar para que te depositen eso.'],['e','El cliente es una empresa: 1 sí, 0 no',1,'','1 si es persona moral (RFC de 12 caracteres). Las personas físicas no retienen.'],['r','Estás en RESICO: 1 sí, 0 no',0,'','En RESICO te retienen el 1,25 % de ISR en vez del 10 %.'],['iva','IVA',16,'%','16 % general, 8 % con estímulo de la región fronteriza o 0 si tu servicio está exento.']],
 run(v){const m=Math.max(0,v.m),q=Math.round(v.q)>=1,e=Math.round(v.e)>=1,r=Math.round(v.r)>=1,i=Math.min(16,Math.max(0,v.iva))/100,ti=e?(r?.0125:.1):0,tv=e?i*2/3:0,k=1+i-ti-tv;
  const c=x=>({s:x,iv:x*i,t:x*(1+i),ri:x*ti,rv:x*tv,n:x*k}),o=c(q?m/k:m),L=[],A=[],B=[],rows=[];
  for(const x of [...new Set([1000,5000,10000,15000,20000,30000,50000,Math.round(o.s*100)/100])].filter(x=>x>0).sort((a,b)=>a-b)){const z=c(x);L.push(fm(x));A.push(z.n);B.push(z.ri+z.rv);rows.push([fm2(x),fm2(z.n),fm2(z.t),fm2(z.ri),fm2(z.rv)])}
  return{big:fm2(q?o.s:o.n),bigl:q?`Honorarios sin IVA que debes cobrar para recibir ${fm2(m)}`:'Lo que te depositan',
   stats:[['Honorarios (subtotal)',fm2(o.s)],['IVA',fm2(o.iv)],['Total de la factura',fm2(o.t)],['Retención de ISR',fm2(o.ri)],['Retención de IVA (dos terceras partes)',fm2(o.rv)],['Depósito en tu cuenta',fm2(o.n)],['IVA que declaras tú (sin restar el de tus gastos)',fm2(o.iv-o.rv)]],
   chart:{L,A,B,an:'Te depositan',bn:'Retenciones'},head:['Honorarios','Te depositan','Factura con IVA','Ret. ISR','Ret. IVA'],rows,
   note:e?`Retención de ISR del ${r?'1,25 % (RESICO, artículo 113-J)':'10 % (artículo 106)'} de la LISR sobre el subtotal y de dos terceras partes del IVA (artículo 3 del Reglamento de la LIVA). Las retenciones se acreditan en tus declaraciones; no son el impuesto definitivo.`:'Con un cliente persona física no hay retenciones: tú declaras todo el IVA y el ISR.'}}}
