/*PAGE
{
 "pais": "pe",
 "tema": "aguinaldo",
 "busqueda": "calcular gratificacion",
 "title": "Calculadora de gratificación {año}: julio y diciembre (Perú)",
 "desc": "Calcula tu gratificación de julio o diciembre en Perú, completa o trunca, con la bonificación extraordinaria del 9 % (EsSalud) o 6,75 % (EPS).",
 "h1": "Calculadora de gratificación (Perú)",
 "intro": "Escribe tu remuneración mensual y los meses completos que trabajaste en el semestre: verás la gratificación que te corresponde y la bonificación extraordinaria que se suma a ella. Cambio de año: la remuneración mínima vital sigue en 1230 soles (asignación familiar de 123) hasta que se publique el decreto del segundo tramo, que la subirá a 1300 soles durante el primer semestre de 2027 (D. S. 015-2026-TR); a 21 de diciembre de 2026 aún no ha salido.",
 "art": [
  [
   "¿Qué es la gratificación?",
   "Es un pago equivalente a una remuneración mensual que reciben los trabajadores del régimen laboral privado dos veces al año: por Fiestas Patrias en julio y por Navidad en diciembre (Ley 27735). La de julio corresponde al semestre de enero a junio y se paga hasta el 15 de julio; la de diciembre, al semestre de julio a diciembre, y se paga hasta el 15 de diciembre. La base incluye la remuneración básica, la asignación familiar y los conceptos variables que se cobran con regularidad."
  ],
  [
   "¿Cómo se calcula la gratificación trunca?",
   "Si no trabajaste todo el semestre, cobras un sexto de la remuneración por cada mes calendario completo trabajado. Para tener derecho hay que haber trabajado al menos un mes completo en el semestre. Si dejas la empresa antes de la fecha de pago, la gratificación trunca se incluye en tu liquidación de beneficios sociales."
  ],
  [
   "¿Qué es la bonificación extraordinaria?",
   "La Ley 30334 establece que las gratificaciones no están afectas a aportes ni descuentos, salvo los que fija la ley o autoriza el trabajador. Lo que el empleador habría aportado a EsSalud se paga al trabajador como bonificación extraordinaria: el 9 % de la gratificación si estás afiliado a EsSalud o el 6,75 % si tienes una EPS. Esta bonificación no es remunerativa ni pensionable."
  ],
  [
   "¿Se descuenta AFP u ONP de la gratificación?",
   "No. A diferencia del sueldo, la gratificación no lleva descuento de AFP ni ONP. Por eso el importe que llega a tu cuenta suele ser mayor que un sueldo neto normal. Con la remuneración mínima vital de 1230 soles vigente desde octubre de 2026, la asignación familiar es de 123 soles (el 10 %)."
  ],
  [
   "Ejemplo práctico",
   "Con una remuneración de 2000 soles, sin asignación familiar, los seis meses del semestre trabajados y afiliación a EsSalud, la gratificación es de 2000 soles y la bonificación extraordinaria, 180 soles: 2180 soles en total. Con 3 meses completos trabajados, la gratificación trunca sería de 1000 soles más 90 de bonificación."
  ]
 ],
 "faq": [
  [
   "¿Cuándo se paga la gratificación de diciembre?",
   "Hasta el 15 de diciembre."
  ],
  [
   "¿Cuánto es la bonificación extraordinaria?",
   "El 9 % de la gratificación con EsSalud o el 6,75 % con EPS."
  ],
  [
   "¿Cobro gratificación si trabajé menos de un mes?",
   "No. Hace falta al menos un mes calendario completo trabajado en el semestre."
  ],
  [
   "¿La asignación familiar entra en la gratificación?",
   "Sí, forma parte de la remuneración computable. Es el 10 % de la remuneración mínima vital: 123 soles ahora y 130 cuando entre en vigor la RMV de 1300 soles en 2027."
  ],
  [
   "¿Qué meses cuentan para la gratificación de diciembre?",
   "Los meses calendario completos trabajados en el semestre de julio a diciembre; para la de julio, los de enero a junio."
  ]
 ],
 "fuentes": [
  [
   "Ley 30334, texto consolidado (Congreso de la República)",
   "https://leyes.congreso.gob.pe/Documentos/ExpVirPal/Texto_Consolidado/30334-TXM.pdf"
  ],
  [
   "Cómo calcular la gratificación y la bonificación de diciembre (El Peruano, diario oficial)",
   "https://elperuano.pe/noticia/309806-cuanto-recibiras-de-gratificacion-conoce-como-calcular-el-beneficio-y-la-bonificacion-adicional-de-diciembre"
  ],
  [
   "Reglas del pago de gratificaciones (El Peruano, diario oficial)",
   "https://elperuano.pe/noticia/299611-pago-de-gratificaciones-las-reglas-que-empleadores-y-trabajadores-deben-tener-presentes"
  ],
  [
   "Decreto Supremo 015-2026-TR, remuneración mínima vital (El Peruano)",
   "https://busquedas.elperuano.pe/dispositivo/EX/2559163-1"
  ]
 ],
 "vigente": "diciembre de 2026"
}
PAGE*/
{id:'gratificacion-peru',name:'Gratificación (Perú)',desc:'Calcula tu gratificación de julio o diciembre, completa o trunca, con la bonificación extraordinaria del 9 % o 6,75 %.',
 f:[['r','Remuneración mensual',2000,'$'],['af','Asignación familiar (123 si tienes hijos)',0,'$','El 10 % de la RMV: 123 soles con la RMV de 1230; 130 cuando rija la de 1300 en 2027.'],['m','Meses completos trabajados en el semestre',6,'meses'],['b','Bonificación extraordinaria (9 EsSalud; 6,75 EPS)',9,'%']],
 run(v){const r=Math.max(0,v.r)+Math.max(0,v.af),m=Math.min(6,Math.max(0,Math.floor(v.m))),b=Math.max(0,v.b)/100,g=r*m/6;
  const L=[],A=[],B=[],rows=[];for(let k=1;k<=6;k++){const x=r*k/6;L.push(k);A.push(x);B.push(x*b);rows.push([`${k} ${k===1?'mes':'meses'}`,x,x*b,x*(1+b)])}
  return{big:fm2(g*(1+b)),bigl:'Gratificación + bonificación extraordinaria',
   stats:[['Gratificación',fm2(g)],['Bonificación extraordinaria',fm2(g*b)],['Remuneración computable',fm2(r)]],
   chart:{L,A,B,an:'Gratificación',bn:'Bonificación extraordinaria'},
   head:['Meses completos','Gratificación','Bonificación','Total'],rows,
   note:'Gratificación = remuneración computable × meses completos ÷ 6 (Ley 27735). Se paga hasta el 15 de julio (semestre enero-junio) y hasta el 15 de diciembre (julio-diciembre). No lleva descuentos de AFP, ONP ni EsSalud; la bonificación equivale al aporte a EsSalud que no paga el empleador (Ley 30334).'}}}
