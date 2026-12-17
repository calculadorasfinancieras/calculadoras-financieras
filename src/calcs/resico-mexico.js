/*PAGE
{
 "pais": "mx",
 "tema": "resico",
 "busqueda": "calculadora resico",
 "title": "Calculadora RESICO personas físicas {año}: ISR mensual",
 "desc": "Calcula el ISR mensual del RESICO de personas físicas con la tabla del artículo 113-E (del 1 % al 2,5 %) y la retención del 1,25 % de las personas morales.",
 "h1": "Calculadora RESICO (personas físicas)",
 "intro": "En el RESICO de personas físicas pagas cada mes entre el 1 % y el 2,5 % de lo que cobras, sin deducciones: con 40.000 pesos cobrados en el mes (sin IVA) la tasa es del 1,10 % y el ISR, 440 pesos. Escribe tus ingresos cobrados y qué parte facturas a empresas: la calculadora resta la retención del 1,25 % que te hacen las personas morales y te dice cuánto pagar antes del día 17 del mes siguiente.",
 "art": [
  [
   "¿Cómo se calcula el ISR del RESICO?",
   "El artículo 113-E de la Ley del Impuesto sobre la Renta fija una tabla mensual: hasta 25.000 pesos, 1,00 %; hasta 50.000, 1,10 %; hasta 83.333,33, 1,50 %; hasta 208.333,33, 2,00 %, y por encima, 2,50 %. Los ingresos son los efectivamente cobrados en el mes, amparados por facturas (CFDI) y sin IVA. El cálculo se hace «sin aplicar deducción alguna»: no restas gastos, a diferencia del régimen de actividades empresariales y profesionales. La tasa que corresponde a tus ingresos del mes se aplica a todo lo cobrado, por eso al pasar de un tramo al siguiente el impuesto da un pequeño salto."
  ],
  [
   "¿Qué es la retención del 1,25 %?",
   "Cuando facturas a una persona moral (una empresa), el artículo 113-J la obliga a retenerte el 1,25 % del pago sin IVA y a reflejarlo en el CFDI. Esa retención es un adelanto de tu ISR: la restas del impuesto del mes. Como la tasa de los dos primeros tramos es menor (1 % y 1,10 %), si casi todo lo facturas a empresas las retenciones pueden superar el impuesto del mes; en ese caso no pagas nada ese mes y la diferencia se revisa en la declaración anual."
  ],
  [
   "¿Quién puede tributar en el RESICO y qué cambia en 2027?",
   "Pueden optar las personas físicas que solo tengan actividades empresariales, servicios profesionales o arrendamiento, con ingresos del año anterior dentro del límite. Quedan fuera, entre otros, los socios o accionistas de personas morales y quienes tengan partes relacionadas. Con la reforma publicada en el DOF el 13 de noviembre de 2026, que entra en vigor el 1 de enero de 2027, el límite anual pasa a 5 millones de pesos (antes, 3,5 millones); los porcentajes de la tabla siguen siendo los mismos. Si en cualquier momento del año superas el límite, dejas de tributar en el RESICO a partir del mes siguiente."
  ],
  [
   "Pagos mensuales y declaración anual",
   "El pago mensual se presenta a más tardar el día 17 del mes siguiente. En abril del año siguiente presentas la declaración anual con la tabla anual del artículo 113-F, también sin deducciones, y restas los pagos mensuales y las retenciones. El IVA no cambia por estar en el RESICO: se calcula aparte con sus propias reglas."
  ],
  [
   "Ejemplo práctico",
   "Una diseñadora cobra 40.000 pesos sin IVA en el mes, la mitad a empresas. La tasa es del 1,10 % y el ISR del mes, 440 pesos. Las empresas le retuvieron el 1,25 % de 20.000 pesos, es decir 250 pesos, así que paga 190 pesos antes del día 17. Si un mes cobra 60.000 pesos, la tasa sube al 1,50 % y el ISR es de 900 pesos."
  ]
 ],
 "faq": [
  [
   "¿Cuánto pago de ISR en el RESICO si gano 25.000 pesos al mes?",
   "250 pesos: el 1,00 % de lo cobrado sin IVA, menos las retenciones que te hayan hecho."
  ],
  [
   "¿Cuál es la tasa máxima del RESICO?",
   "El 2,50 %, para ingresos de más de 208.333,33 pesos al mes."
  ],
  [
   "¿Puedo deducir gastos en el RESICO?",
   "No. El ISR se calcula sobre los ingresos cobrados sin aplicar deducción alguna."
  ],
  [
   "¿Cuál es el límite de ingresos del RESICO en 2027?",
   "5 millones de pesos al año, según la reforma publicada en el DOF el 13 de noviembre de 2026."
  ],
  [
   "¿Qué día se paga el ISR del RESICO?",
   "A más tardar el día 17 del mes siguiente al que corresponden los ingresos."
  ]
 ],
 "fuentes": [
  [
   "Ley del Impuesto sobre la Renta, artículos 113-E a 113-J (Cámara de Diputados)",
   "https://www.diputados.gob.mx/LeyesBiblio/pdf/LISR.pdf"
  ],
  [
   "Decreto de reforma a la LISR, DOF 13/11/2026 (Cámara de Diputados)",
   "https://www.diputados.gob.mx/LeyesBiblio/ref/lisr/LISR_ref09_13nov26.pdf"
  ]
 ],
 "vigente": "diciembre de 2026"
}
PAGE*/
{id:'resico-mexico',name:'RESICO personas físicas (México)',desc:'Calcula el ISR mensual del RESICO con la tabla del 1 % al 2,5 % y la retención del 1,25 % de las personas morales.',
 f:[['i','Ingresos cobrados en el mes',40000,'$','Sin IVA y con factura (CFDI). Solo lo que ya te pagaron.'],['pm','Parte facturada a personas morales',50,'%','Empresas que te retienen el 1,25 %. Pon 0 si solo facturas a particulares.']],
 run(v){const T=[[25000,1],[50000,1.1],[83333.33,1.5],[208333.33,2],[Infinity,2.5]];
  const tasa=x=>{for(const [h,t] of T)if(x<=h)return t;return 2.5};
  const i=Math.max(0,v.i),pm=Math.min(100,Math.max(0,v.pm))/100,t=tasa(i),isr=i*t/100,ret=i*pm*0.0125,pagar=Math.max(0,isr-ret),favor=Math.max(0,ret-isr);
  const rows=[],L=[],A=[],B=[];
  for(const x of [...new Set([10000,20000,25000,30000,50000,60000,83333.33,100000,208333.33,250000,i].map(x=>Math.round(x*100)/100))].sort((p,q)=>p-q)){const tx=tasa(x);rows.push([fm2(x),`${tx.toFixed(2).replace('.',',')} %`,x*tx/100,Math.max(0,x*tx/100-x*pm*0.0125)])}
  for(const x of [20000,40000,60000,100000,150000,250000]){const tx=tasa(x);L.push(fm(x));A.push(x*tx/100);B.push(x*pm*0.0125)}
  return{big:fm2(pagar),bigl:'ISR a pagar este mes',
   stats:[['Tasa aplicable',`${t.toFixed(2).replace('.',',')} %`],['ISR del mes',fm2(isr)],['Retenciones de personas morales (1,25 %)',fm2(ret)],['Retenciones por encima del impuesto',fm2(favor)],['ISR al año si cobras lo mismo cada mes',fm2(isr*12)],['Ingresos al año (límite: 5 millones desde 2027)',fm2(i*12)]],
   chart:{L,A,B,an:'ISR del mes',bn:'Retenciones del 1,25 %'},
   head:['Ingresos del mes','Tasa','ISR del mes','A pagar tras retenciones'],rows,
   note:'Tabla mensual del artículo 113-E de la LISR: hasta 25.000 pesos 1 %, hasta 50.000 1,10 %, hasta 83.333,33 1,50 %, hasta 208.333,33 2 % y más 2,50 %, sobre el total cobrado sin IVA y sin deducciones. Retención del 1,25 % de las personas morales (art. 113-J). No incluye IVA, actualizaciones ni recargos.'}}}
