/*PAGE
{
 "pais": "es",
 "tema": "indemnizacion-despido",
 "busqueda": "calculadora indemnizacion despido",
 "title": "Calculadora de indemnización por despido {año} (España)",
 "desc": "Calcula tu indemnización por despido improcedente (33 días por año), objetivo (20 días) o fin de contrato (12 días) según el Estatuto de los Trabajadores.",
 "h1": "Calculadora de indemnización por despido (España)",
 "intro": "Escribe tu salario bruto anual y tu antigüedad: verás la indemnización que corresponde si el despido es improcedente, si es un despido objetivo procedente y si se trata del fin de un contrato temporal. Si empezaste a trabajar en la empresa antes del 12 de febrero de 2012, indica cuántos años trabajaste hasta esa fecha.",
 "art": [
  [
   "¿Cuánto es la indemnización por despido improcedente?",
   "El artículo 56 del Estatuto de los Trabajadores fija 33 días de salario por año de servicio, con un máximo de 24 mensualidades. Los periodos inferiores a un año se prorratean por meses: con 8 años y 6 meses de antigüedad se cuentan 8,5 años. Cuando el despido se declara improcedente, la empresa elige entre readmitir al trabajador o pagarle esta indemnización. Si el despido es nulo (por ejemplo, por vulnerar derechos fundamentales), no hay indemnización sino readmisión obligatoria."
  ],
  [
   "¿Y si el contrato es anterior a 2012?",
   "La reforma laboral de 2012 rebajó la indemnización de 45 a 33 días por año. Según la disposición transitoria undécima del Estatuto, para contratos anteriores al 12 de febrero de 2012 se calculan 45 días por año por el tiempo trabajado hasta esa fecha y 33 días por año por el tiempo posterior. El total no puede superar 720 días de salario, salvo que el periodo anterior a 2012 ya dé más; en ese caso se cobra lo que resulte de ese periodo, con un máximo de 42 mensualidades. La calculadora aplica esta regla si rellenas el campo de años trabajados antes de 2012."
  ],
  [
   "¿Cuánto se cobra en un despido objetivo o al acabar un contrato temporal?",
   "En el despido por causas objetivas (económicas, técnicas, organizativas o de producción, ineptitud sobrevenida o falta de adaptación), el artículo 53 fija 20 días de salario por año, con un máximo de 12 mensualidades. Si el juez lo declara improcedente, se pasa a los 33 días. Al terminar un contrato temporal, el artículo 49.1.c da derecho a 12 días de salario por año trabajado, salvo en los contratos formativos y de interinidad."
  ],
  [
   "¿Qué salario se usa para calcularla?",
   "Se usa el salario bruto que cobrabas en el momento del despido, incluida la parte proporcional de las pagas extra y los complementos salariales fijos. La forma más habitual de obtener el salario diario es dividir el salario bruto anual entre 365. Las dietas y otros conceptos extrasalariales no cuentan. Si tu salario varía mucho de un mes a otro, se suele usar la media de los últimos doce meses."
  ],
  [
   "Ejemplo práctico",
   "Con un salario bruto anual de 30.000 euros, el salario diario es de 82,19 euros. Con 8 años de antigüedad y un contrato posterior a febrero de 2012, la indemnización por despido improcedente es de 21.698,63 euros (33 días × 8 años). Si el despido fuera objetivo y procedente, serían 13.150,68 euros, y al terminar un contrato temporal de la misma duración, 7890,41 euros."
  ]
 ],
 "faq": [
  [
   "¿Cuántos días de indemnización corresponden por año trabajado?",
   "33 días por despido improcedente, 20 días por despido objetivo procedente y 12 días por fin de contrato temporal."
  ],
  [
   "¿Cuál es el máximo de indemnización por despido?",
   "24 mensualidades en el despido improcedente (hasta 42 para contratos anteriores a 2012) y 12 mensualidades en el objetivo."
  ],
  [
   "¿Hay indemnización en un despido disciplinario?",
   "Si el despido disciplinario se declara procedente, no hay indemnización. Si se declara improcedente, corresponden los 33 días por año."
  ],
  [
   "¿La indemnización por despido paga IRPF?",
   "La indemnización obligatoria por ley está exenta de IRPF hasta 180.000 euros. Lo que se cobre por encima de la cuantía legal sí tributa."
  ],
  [
   "¿Se incluye el finiquito en la indemnización?",
   "No. El finiquito (salario pendiente, vacaciones no disfrutadas y parte proporcional de pagas extra) se cobra además de la indemnización."
  ]
 ],
 "fuentes": [
  [
   "Estatuto de los Trabajadores (RDLeg 2/2015), artículos 49, 53 y 56 y disposición transitoria undécima (Ministerio de Trabajo)",
   "https://www.mites.gob.es/ficheros/ministerio/sec_leyes/trabajo/estatuto06/Apdo_5_Estatuto.pdf"
  ]
 ],
 "vigente": "diciembre de 2026"
}
PAGE*/
{id:'indemnizacion-despido-espana',name:'Indemnización por despido (España)',desc:'Indemnización por despido improcedente, objetivo o fin de contrato según el Estatuto de los Trabajadores.',
 f:[['s','Salario bruto anual (con pagas extra)',30000,'$'],['a','Antigüedad: años',8,'años'],['m','Antigüedad: meses adicionales',0,'meses'],['p','Años trabajados antes del 12/02/2012',0,'años']],
 run(v){const s=Math.max(0,v.s),dia=s/365,mens=s/12,n=Math.max(0,Math.round(v.a))*12+Math.min(11,Math.max(0,Math.round(v.m))),Y=n/12,pre=Math.min(Y,Math.max(0,v.p)),post=Y-pre;
  const improc=y=>{const p=Math.min(y,pre),q=y-p,d45=45*p;
   if(p>0&&d45>720)return Math.min(d45*dia,42*mens);
   return Math.min((d45+33*q)*dia,p>0?720*dia:24*mens)};
  const obj=y=>Math.min(20*y*dia,12*mens),temp=y=>12*y*dia;
  const I=improc(Y),O=obj(Y),T=temp(Y);
  const rows=[['Despido improcedente',pre>0?'45 y 33 días':'33 días',pre>0?'720 días o 42 meses':'24 meses',I],
   ['Despido objetivo','20 días','12 meses',O],['Fin de contrato','12 días','Sin tope',T]];
  const L=[],A=[],B=[];const top=Math.max(1,Math.min(40,Math.ceil(Y)));
  for(let y=1;y<=top;y++){L.push(y);A.push(obj(y));B.push(Math.max(0,improc(y)-obj(y)))}
  return{big:fm2(I),bigl:'Indemnización por despido improcedente',
   stats:[['Salario diario',fm2(dia)],['Antigüedad computada',`${String(Math.round(Y*100)/100).replace('.',',')} años`],['Despido objetivo (20 días por año)',fm2(O)],['Fin de contrato temporal (12 días por año)',fm2(T)]],
   chart:{L,A,B,an:'Despido objetivo',bn:'Extra si es improcedente'},
   head:['Tipo de extinción','Días por año','Tope','Indemnización'],rows,
   note:'Salario diario = salario bruto anual (con pagas extra) ÷ 365. Los periodos inferiores a un año se prorratean por meses. Importes brutos; la indemnización legal por despido está exenta de IRPF dentro de los límites de la ley.'}}}
