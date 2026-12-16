/*PAGE
{
 "pais": "es",
 "tema": "finiquito",
 "busqueda": "calcular finiquito",
 "title": "Calcular finiquito {año}: baja voluntaria o fin de contrato",
 "desc": "Calcula tu finiquito en España: días del último mes, vacaciones no disfrutadas, pagas extra, 12 días por año si acaba un contrato temporal y preaviso.",
 "h1": "Calcular finiquito (España)",
 "intro": "Para calcular el finiquito se suman tres cosas que la empresa te debe al irte: el salario de los días trabajados del último mes, las vacaciones generadas y no disfrutadas y la parte de las pagas extra que aún no has cobrado. Si termina un contrato temporal se añaden 12 días de salario por año trabajado; si dimites sin el preaviso de tu convenio, te pueden descontar esos días.",
 "art": [
  [
   "Qué entra en el finiquito",
   "El finiquito es la liquidación de lo que ya has ganado y no se te ha pagado; se cobra siempre, también si te vas por voluntad propia. Lleva el salario del último mes hasta el día de la baja, la parte proporcional de las pagas extraordinarias que el Estatuto de los Trabajadores reconoce (dos al año, una en Navidad) si no las tienes prorrateadas en la nómina, y las vacaciones pendientes: el artículo 38 dice que no se pueden cambiar por dinero, salvo cuando el contrato termina antes de disfrutarlas. Las comisiones, horas extra o pluses devengados y no pagados también se suman, aunque la calculadora no los incluye. La indemnización es otra cosa: solo existe en ciertos tipos de despido o al acabar un contrato temporal."
  ],
  [
   "Finiquito por baja voluntaria y por fin de contrato",
   "En una baja voluntaria cobras el finiquito pero no indemnización ni, en general, prestación por desempleo. El artículo 49 exige avisar con el preaviso que fije tu convenio colectivo o la costumbre del lugar (en muchos convenios son 15 días); si no lo das, la empresa puede descontar el salario de los días que faltaron. Cuando termina un contrato temporal, además del finiquito te corresponden 12 días de salario por año trabajado, en proporción si es menos de un año. No la tienen los contratos de sustitución ni los formativos. La tabla de la calculadora compara los dos casos con tus datos."
  ],
  [
   "Cómo se calcula cada parte",
   "El salario de los días del último mes es tu nómina mensual dividida entre 30 y multiplicada por los días trabajados. Las vacaciones se valoran a salario diario (sueldo anual entre 365): con 30 días naturales al año se generan 2,5 días por mes trabajado, a los que restas los ya disfrutados. Para las pagas extra se toma el importe de una paga por cada seis meses trabajados desde que cobraste la última, que es el reparto más habitual; tu convenio puede fijar otro periodo de devengo. Todo es salario bruto: en el recibo se descuentan la cotización y la retención de IRPF."
  ],
  [
   "Ejemplo práctico",
   "Con un sueldo de 24.000 euros brutos en 14 pagas, la nómina es de 1714,29 euros. Si la baja es el día 15, cinco meses después de la última paga extra y con 10 días de vacaciones sin disfrutar, el finiquito es de 2943,25 euros brutos: 857,14 euros de salario del mes, 1428,57 de pagas extra y 657,53 de vacaciones. Si en lugar de dimitir terminara un contrato temporal de un año, se sumarían 789,04 euros de indemnización."
  ]
 ],
 "faq": [
  [
   "¿Tengo derecho a finiquito si me doy de baja voluntaria?",
   "Sí. El finiquito no es un premio por despido: es lo que ya has ganado y no te han pagado. Lo que no hay en una baja voluntaria es indemnización."
  ],
  [
   "¿Cuántos días de preaviso tengo que dar?",
   "Los que diga tu convenio colectivo o, si no dice nada, la costumbre del lugar. En muchos convenios son 15 días; revisa el tuyo antes de comunicar la baja."
  ],
  [
   "¿Qué pasa si me fui de vacaciones más días de los generados?",
   "La empresa puede descontar del finiquito los días disfrutados de más. Pon un número negativo de días de vacaciones pendientes para verlo."
  ],
  [
   "¿Tengo que firmar el finiquito?",
   "Puedes firmarlo como recibido y añadir \"no conforme\" si no estás de acuerdo con las cantidades; así conservas la posibilidad de reclamar. Puedes pedir que esté presente un representante de los trabajadores."
  ],
  [
   "¿El finiquito paga IRPF?",
   "Sí: el salario, las pagas extra y las vacaciones son rendimientos del trabajo y llevan cotización y retención como una nómina normal."
  ]
 ],
 "fuentes": [
  [
   "Estatuto de los Trabajadores (RDLeg 2/2015), artículos 31, 38 y 49 (Ministerio de Trabajo)",
   "https://www.mites.gob.es/ficheros/ministerio/sec_leyes/trabajo/estatuto06/Apdo_5_Estatuto.pdf"
  ]
 ],
 "vigente": "diciembre de 2026"
}
PAGE*/
{id:'finiquito-espana',name:'Finiquito (España)',desc:'Calcula tu finiquito: salario del último mes, vacaciones pendientes, pagas extra y, si acaba un contrato temporal, 12 días por año.',
 f:[['s','Salario bruto anual',24000,'$','Todo lo que cobras al año en bruto, pagas extra incluidas.'],['p','Número de pagas',14,'pagas','12 si las pagas extra van prorrateadas en la nómina; 14 si las cobras aparte.'],['d','Días trabajados en el último mes',15,'días','Desde el día 1 hasta el último día de contrato, ambos incluidos.'],['m','Meses desde la última paga extra cobrada',5,'meses','Con pagas prorrateadas no cuenta. Si cobraste la de verano en junio y te vas en noviembre, son 5.'],['v','Días de vacaciones pendientes',10,'días','Generas 2,5 días por mes trabajado del año; resta los que ya disfrutaste.'],['a','Años de contrato temporal que termina',0,'años','Solo si se acaba un contrato temporal: 12 días por año. Pon 0 si dimites.'],['x','Días de preaviso que no diste',0,'días','Si dimites sin avisar con la antelación del convenio, la empresa puede descontarlos.']],
 run(v){const s=Math.max(0,v.s),p=Math.min(16,Math.max(12,Math.round(v.p)||14)),d=Math.min(31,Math.max(0,v.d)),m=p>12?Math.min(12,Math.max(0,v.m)):0;
  const nom=s/p,dia=s/365,vv=Math.min(60,v.v||0),a=Math.max(0,v.a),x=Math.max(0,v.x);
  const sal=nom/30*Math.min(30,d),extra=p>12?nom*(p-12)/2*m/6:0,vac=dia*vv,ind=dia*12*a,pre=dia*x;
  const fin=sal+extra+vac,tot=fin+ind-pre;
  const rows=[['Salario de los días del último mes',sal],['Pagas extra pendientes',extra],['Vacaciones no disfrutadas',vac],['Indemnización por fin de contrato (12 días por año)',ind],['Descuento por preaviso no dado',pre?-pre:0],['Total',tot]];
  const esc=[['Baja voluntaria con preaviso',fin],['Baja voluntaria sin 15 días de preaviso',fin-dia*15],['Fin de contrato temporal',fin+dia*12*Math.max(1,a)]];
  return{big:fm2(tot),bigl:'Finiquito bruto',
   stats:[['Salario del último mes',fm2(sal)],['Pagas extra pendientes',fm2(extra)],['Vacaciones no disfrutadas',fm2(vac)],['Indemnización por fin de contrato',fm2(ind)],['Descuento por preaviso',fm2(pre?-pre:0)],['Nómina mensual',fm2(nom)],['Salario por día',fm2(dia)]],
   chart:{L:esc.map(e=>e[0]),A:esc.map(e=>Math.max(0,e[1])),B:esc.map(()=>0),an:'Finiquito bruto',bn:''},
   head:['Concepto','Importe'],rows,
   note:`Cantidades brutas. Nómina = salario anual entre ${p} pagas; salario del mes por días sobre 30; vacaciones e indemnización a salario diario (anual entre 365). Pagas extra: una por cada seis meses desde la última cobrada${p>12?'':' (no hay: las tienes prorrateadas)'}. En la comparación, el fin de contrato usa ${Math.max(1,a)} año${Math.max(1,a)>1?'s':''} de antigüedad y la baja sin preaviso, 15 días.`}}}
