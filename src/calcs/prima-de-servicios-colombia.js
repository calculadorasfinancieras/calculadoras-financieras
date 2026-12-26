/*PAGE
{
 "pais": "co",
 "tema": "prima",
 "busqueda": "calcular prima",
 "title": "Calculadora de prima de servicios {año} (Colombia)",
 "desc": "Calcula tu prima de servicios de junio o diciembre en Colombia: 15 días de salario por semestre con auxilio de transporte, completa o proporcional.",
 "h1": "Calculadora de prima de servicios (Colombia)",
 "intro": "Escribe tu salario mensual y los días que trabajaste en el semestre: verás la prima de servicios que te corresponde, con el auxilio de transporte incluido si ganas hasta dos salarios mínimos. Cambio de año: el Gobierno expidió el 23 de diciembre de 2026 los decretos 1985 y 1986, que fijan desde el 1 de enero de 2027 el salario mínimo en 1.927.746 pesos y el auxilio de transporte en 294.254, las cifras acordadas el 15 de diciembre; hasta el 31 de diciembre rigen y aquí se usan las cifras de 2026 (1.750.905 y 249.095 pesos). La prima de diciembre de 2026 se liquida con ellas; para la de junio de 2027, escribe tu salario de 2027 cuando lo conozcas.",
 "art": [
  [
   "¿Qué es la prima de servicios?",
   "Es una prestación social que el empleador paga a todos sus trabajadores, incluidos los del servicio doméstico y los choferes de servicio familiar. El artículo 306 del Código Sustantivo del Trabajo, modificado por la Ley 1788 de 2016, la fija en 30 días de salario por año, pagados en dos partes: la mitad a más tardar el 30 de junio y la otra mitad a más tardar el 20 de diciembre. Cada pago corresponde a 15 días de salario por un semestre completo trabajado."
  ],
  [
   "¿Cómo se calcula la prima?",
   "Prima = (salario mensual + auxilio de transporte) × días trabajados en el semestre ÷ 360. Si trabajaste el semestre completo (180 días), equivale a medio mes de salario. Si entraste o saliste a mitad de semestre, se paga en proporción a los días trabajados. Cuando el salario es variable, se toma el promedio de lo devengado en el semestre."
  ],
  [
   "¿El auxilio de transporte entra en la prima?",
   "Sí. La Ley 1 de 1963 incorpora el auxilio de transporte al salario para liquidar las prestaciones sociales, así que se suma a la base de la prima y de las cesantías (no a la de vacaciones). En 2026 el auxilio es de 249.095 pesos al mes y lo reciben quienes ganan hasta dos salarios mínimos, es decir, hasta 3.501.810 pesos. Para quienes teletrabajan, la Ley 2466 de 2025 lo cambia por un auxilio de conectividad del mismo valor."
  ],
  [
   "¿Qué pasa si no me pagan la prima a tiempo?",
   "La prima debe pagarse en las fechas legales. Si el contrato termina, la prima proporcional se incluye en la liquidación final. Si el empleador no la paga al terminar el contrato, puede deber la indemnización moratoria del artículo 65 del Código Sustantivo del Trabajo. Puedes acudir al Ministerio del Trabajo o a un inspector de trabajo para reclamarla."
  ],
  [
   "Ejemplo práctico",
   "Con un salario de 2.000.000 de pesos y el semestre completo trabajado, la base de liquidación es de 2.249.095 pesos (salario más 249.095 de auxilio de transporte) y la prima de servicios, 1.124.548 pesos. En el año, sumando junio y diciembre, son 2.249.095 pesos. Con 90 días trabajados en el semestre, la prima sería de 562.274 pesos."
  ]
 ],
 "faq": [
  [
   "¿Cuándo se paga la prima de servicios?",
   "La mitad a más tardar el 30 de junio y la otra mitad a más tardar el 20 de diciembre."
  ],
  [
   "¿Cuánto es la prima con el salario mínimo en 2026?",
   "Con el salario mínimo de 1.750.905 pesos y el auxilio de transporte de 249.095, la prima de un semestre completo es de 1.000.000 de pesos."
  ],
  [
   "¿La prima tiene descuentos?",
   "No se descuentan aportes a salud ni pensión. Puede tener retención en la fuente si tus ingresos laborales lo justifican."
  ],
  [
   "¿Los trabajadores con salario integral reciben prima?",
   "No. El salario integral ya incluye las prestaciones sociales, entre ellas la prima."
  ],
  [
   "¿Se paga prima en un contrato por prestación de servicios?",
   "No. La prima es una prestación de los contratos de trabajo, no de los contratos civiles de prestación de servicios."
  ]
 ],
 "fuentes": [
  [
   "Decreto 1985 del 23 de diciembre de 2026: salario mínimo de 2027 (Presidencia de la República)",
   "https://dapre.presidencia.gov.co/normativa/normativa/DECRETO%20No.%201985%20DEL%2023%20DE%20DICIEMBRE%20DE%202026.pdf"
  ],
  [
   "Decreto 1986 del 23 de diciembre de 2026: auxilio de transporte de 2027 (Presidencia de la República)",
   "https://dapre.presidencia.gov.co/normativa/normativa/DECRETO%20No.%201986%20DEL%2023%20DE%20DICIEMBRE%20DE%202026.pdf"
  ],
  [
   "Ley 1788 de 2016, que modifica el artículo 306 del Código Sustantivo del Trabajo (Colpensiones)",
   "https://normativa.colpensiones.gov.co/colpens/docs/ley_1788_2016.htm"
  ],
  [
   "Ley 1 de 1963, artículo 7: auxilio de transporte (Cancillería)",
   "https://cancilleria.gov.co/sites/default/files/Normograma/docs/ley_0001_1963.htm"
  ],
  [
   "Decreto 1469 de 2025, salario mínimo 2026 (MinTIC)",
   "https://normograma.mintic.gov.co/mintic/compilacion/docs/decreto_1469_2025.htm"
  ],
  [
   "Decreto 1470 de 2025, auxilio de transporte 2026 (MinTIC)",
   "https://normograma.mintic.gov.co/mintic/compilacion/docs/decreto_1470_2025.htm"
  ]
 ],
 "vigente": "diciembre de 2026"
}
PAGE*/
{id:'prima-de-servicios-colombia',name:'Prima de servicios (Colombia)',desc:'Calcula tu prima de servicios de junio o diciembre: 15 días de salario por semestre, con auxilio de transporte si aplica.',
 f:[['s','Salario mensual',2000000,'$'],['d','Días trabajados en el semestre',180,'días']],
 run(v){const SM=1750905,AUX=249095,s=Math.max(0,v.s),d=Math.min(180,Math.max(0,v.d)),aux=s>0&&s<=2*SM?AUX:0,base=s+aux,pr=base*d/360;
  const L=[],A=[],B=[],rows=[];for(let k=1;k<=6;k++){L.push(k);A.push(s*k*30/360);B.push(aux*k*30/360);rows.push([`${k} ${k===1?'mes':'meses'} (${k*30} días)`,s*k*30/360,aux*k*30/360,base*k*30/360])}
  return{big:fm(pr),bigl:'Prima de servicios del semestre',
   stats:[['Base de liquidación',fm(base)],['Auxilio de transporte incluido',aux?fm(aux):'No aplica (salario mayor de 2 SMMLV)'],['Prima de todo el año (dos pagos)',fm(base*Math.min(1,d/180)*180/360*2)]],
   chart:{L,A,B,an:'Por el salario',bn:'Por el auxilio de transporte'},
   head:['Tiempo trabajado','Por el salario','Por el auxilio','Prima'],rows,
   note:'Prima = (salario + auxilio de transporte) × días trabajados ÷ 360 (CST, art. 306). Se paga la mitad a más tardar el 30 de junio y la otra a más tardar el 20 de diciembre. Salario mínimo 2026: 1.750.905; auxilio de transporte: 249.095 para salarios de hasta 2 SMMLV.'}}}
