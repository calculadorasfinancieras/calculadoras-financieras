/*PAGE
{
 "pais": "pe",
 "tema": "sueldo-neto",
 "busqueda": "calcular sueldo neto",
 "title": "Calculadora de sueldo neto Perú {año}: AFP, ONP y quinta",
 "desc": "Calcula tu sueldo neto mensual en Perú con la UIT de {año}: descuento de ONP o AFP y retención de renta de quinta categoría. Incluye gratificaciones. Gratis.",
 "h1": "Calculadora de sueldo neto (Perú)",
 "intro": "Aviso de cambio de año: a 21 de diciembre de 2026 el MEF aún no ha publicado en El Peruano la UIT de 2027, así que la calculadora usa la de 2026 (5500 soles); en cuanto salga el decreto, escríbela en el campo de la UIT. Escribe tu remuneración bruta mensual y el porcentaje que te descuentan para pensiones: la calculadora proyecta tus ingresos del año con las dos gratificaciones y la bonificación extraordinaria, calcula el impuesto a la renta de quinta categoría con la UIT que elijas y te dice cuánto llega a tu cuenta cada mes.",
 "art": [
  [
   "¿Qué descuentos aparecen en la boleta de pago?",
   "Un trabajador en planilla tiene dos descuentos obligatorios. El primero es el aporte para la pensión: el 13 % de la remuneración si estás en la ONP (Sistema Nacional de Pensiones) o, si estás en una AFP, el aporte a tu fondo más la prima de seguro y la comisión de tu administradora, que suman algo más. El segundo es la retención del impuesto a la renta de quinta categoría, que el empleador descuenta cada mes y paga a la SUNAT. EsSalud no se descuenta al trabajador: es un aporte del 9 % que paga la empresa aparte."
  ],
  [
   "¿Cómo se calcula la renta de quinta categoría?",
   "El empleador proyecta lo que vas a ganar en el año: doce remuneraciones, las gratificaciones de julio y diciembre y la bonificación extraordinaria que las acompaña. A ese total le resta 7 UIT (38.500 soles en 2026, con la UIT a 5500 soles) y aplica una escala progresiva por tramos: 8 % hasta 5 UIT, 14 % de 5 a 20 UIT, 17 % de 20 a 35 UIT, 20 % de 35 a 45 UIT y 30 % por encima. El impuesto del año se reparte entre los doce meses. Si ganas menos de unos 2715 soles al mes, la proyección no supera las 7 UIT y no te retienen nada."
  ],
  [
   "¿Las gratificaciones tienen descuentos?",
   "Las gratificaciones de Fiestas Patrias y Navidad no pagan aportes de pensión ni EsSalud, según la Ley 30334. Por eso cobras la gratificación completa más una bonificación extraordinaria igual al aporte de EsSalud que la empresa se ahorra (9 %, o 6,75 % si tienes EPS). En cambio, sí cuentan como renta de quinta: entran en la proyección anual y elevan la retención mensual. Por eso esta calculadora muestra dos cifras: el neto de un mes normal y el neto de todo el año con las gratificaciones."
  ],
  [
   "Ejemplo práctico",
   "Con una remuneración de 4000 soles al mes y aportes a la ONP, la renta proyectada del año es de 56.720 soles (14 remuneraciones más 720 de bonificación extraordinaria). Restadas las 7 UIT queda una renta neta de 18.220 soles, que paga un 8 %: 1457,60 soles de impuesto al año, es decir, 121,47 al mes. La ONP descuenta 520 soles. El sueldo neto de un mes normal es de 3358,53 soles, y en todo el año recibirías 49.022,40 soles."
  ]
 ],
 "faq": [
  [
   "¿Desde qué sueldo se paga quinta categoría en 2026?",
   "Desde unos 2715 soles brutos al mes. Con 14 remuneraciones más la bonificación, por debajo de esa cifra la renta del año no pasa de 7 UIT (38.500 soles)."
  ],
  [
   "¿Cuánto vale la UIT en 2027?",
   "Todavía no se ha publicado: el MEF la fija por decreto supremo, normalmente en la segunda quincena de diciembre. La de 2026 es de 5500 soles (Decreto Supremo 301-2025-EF) y es la que se usa para las retenciones hasta que salga la nueva."
  ],
  [
   "¿Qué porcentaje pongo si estoy en una AFP?",
   "El total que aparece en tu boleta: el aporte obligatorio al fondo más la prima de seguro y la comisión sobre la remuneración de tu AFP, que publica la SBS. Si tienes comisión mixta, suma solo la parte que se cobra sobre el sueldo."
  ],
  [
   "¿Puedo recuperar parte de la retención?",
   "Sí. En la declaración anual puedes deducir hasta 3 UIT adicionales por gastos como alquiler, honorarios médicos o servicios profesionales con comprobante electrónico; si te retuvieron de más, la SUNAT te devuelve la diferencia."
  ],
  [
   "¿Por qué mi retención cambia de un mes a otro?",
   "Porque el empleador recalcula la proyección en abril, mayo, agosto y diciembre, y suma los ingresos extraordinarios (bonos, horas extra) del mes en que los cobras."
  ]
 ],
 "fuentes": [
  [
   "Decreto Supremo 301-2025-EF: valor de la UIT para 2026 (El Peruano)",
   "https://busquedas.elperuano.pe/api/visor_html/2469116-1"
  ],
  [
   "Calcular el impuesto a la renta de quinta categoría (gob.pe)",
   "https://www.gob.pe/7319"
  ],
  [
   "SUNAT: tasa y cálculo del aporte al SNP (ONP)",
   "https://orientacion.sunat.gob.pe/08-tasa-y-calculo-del-aporte-al-snp-onp"
  ],
  [
   "Ley 30334: inafectación de las gratificaciones (Congreso de la República)",
   "https://leyes.congreso.gob.pe/Documentos/ExpVirPal/Texto_Consolidado/30334-TXM.pdf"
  ]
 ],
 "vigente": "diciembre de 2026"
}
PAGE*/
{id:'sueldo-neto-peru',name:'Sueldo neto (Perú)',desc:'Calcula tu sueldo neto mensual con el descuento de ONP o AFP y la retención de quinta categoría con la UIT del año.',
 f:[['s','Remuneración bruta mensual',4000,'$'],['p','Descuento de pensión (ONP 13 %; AFP, el total de tu boleta)',13,'%'],['uit','Valor de la UIT',5500,'$','5500 soles en 2026. La de 2027 aún no se ha publicado: cuando salga en El Peruano, escríbela aquí.']],
 run(v){const UIT=Math.max(1,v.uit||5500),T=[[0,8],[5*UIT,14],[20*UIT,17],[35*UIT,20],[45*UIT,30]];
  const tax=x=>{let t=0;for(let i=0;i<T.length;i++){const hi=i+1<T.length?T[i+1][0]:Infinity;if(x>T[i][0])t+=(Math.min(x,hi)-T[i][0])*T[i][1]/100}return t};
  const calc=(s,p)=>{const anual=s*14+s*2*0.09,base=Math.max(0,anual-7*UIT),ir=tax(base),pen=s*Math.min(100,p)/100;
   return{anual,base,ir,pen,ret:ir/12,neto:s-pen-ir/12,netoA:anual-12*pen-ir}};
  const s=Math.max(0,v.s),p=Math.max(0,v.p),r=calc(s,p);
  const L=[],A=[],B=[],rows=[];
  for(const x of [...new Set([1500,2750,4000,6000,8000,12000,20000,s].map(x=>Math.round(x)))].sort((a,b)=>a-b)){const q=calc(x,p);L.push(fm(x));A.push(q.neto);B.push(q.pen+q.ret);rows.push([fm(x),q.pen,q.ret,q.neto,q.netoA])}
  return{big:fm2(r.neto),bigl:'Sueldo neto de un mes normal',
   stats:[['Descuento de pensión al mes',fm2(r.pen)],['Retención de quinta categoría al mes (promedio)',fm2(r.ret)],['Renta bruta proyectada del año',fm2(r.anual)],['Renta neta (después de 7 UIT)',fm2(r.base)],['Impuesto a la renta del año',fm2(r.ir)],['Neto total del año con gratificaciones',fm2(r.netoA)]],
   chart:{L,A,B,an:'Sueldo neto mensual',bn:'Pensión + quinta'},
   head:['Remuneración','Pensión','Quinta categoría','Neto mensual','Neto del año'],rows,
   note:`UIT usada: ${fm(UIT)} (la de 2026 es 5500 soles, D. S. 301-2025-EF; la de 2027 aún no se ha publicado). Renta proyectada: 14 remuneraciones más la bonificación extraordinaria del 9 % sobre las dos gratificaciones; deducción de 7 UIT y escala de 8 %, 14 %, 17 %, 20 % y 30 %. La retención mensual es el promedio (impuesto del año / 12). Las gratificaciones no pagan aporte de pensión (Ley 30334). No incluye las 3 UIT de gastos deducibles que se aplican en la declaración anual.`}}}
