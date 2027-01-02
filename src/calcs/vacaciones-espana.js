/*PAGE
{
 "pais": "es",
 "tema": "vacaciones",
 "busqueda": "calculadora dias de vacaciones",
 "title": "Calculadora días de vacaciones {año}: naturales y laborables",
 "desc": "Calcula los días de vacaciones que te tocan en España: 2,5 naturales por mes trabajado, cuántos laborables son y cuánto te pagan si no los disfrutas.",
 "h1": "Calculadora de vacaciones en España",
 "intro": "En España te corresponden al menos 30 días naturales de vacaciones por año trabajado, 2,5 días por mes. Con 6 meses son 15 días naturales, unos 11 laborables. Escribe tus meses trabajados y los días que ya has cogido: esta calculadora de días de vacaciones te dice cuántos te quedan y cuánto valen si tu contrato termina.",
 "art": [
  [
   "¿Cuántos días de vacaciones me corresponden?",
   "El artículo 38 del Estatuto de los Trabajadores fija un mínimo de 30 días naturales al año. Si no has trabajado el año entero, se calcula la parte proporcional: días al año × meses trabajados ÷ 12. Por 3 meses son 7,5 días; por 9, 22,5. Tu convenio colectivo o tu contrato pueden dar más, nunca menos: cambia el campo «Días de vacaciones al año» si es tu caso."
  ],
  [
   "Días naturales o días laborables",
   "Los naturales cuentan todos los días de la semana, también sábados, domingos y festivos. Los laborables solo cuentan los que trabajas. Con una semana de lunes a viernes, 30 días naturales equivalen a unos 22 laborables, que es como lo escriben muchos convenios. Antes de comparar con tu empresa, comprueba en qué unidad está escrito tu convenio: 22 días naturales serían menos del mínimo legal."
  ],
  [
   "¿Se pueden cobrar las vacaciones no disfrutadas?",
   "Mientras sigues en la empresa, no: la ley prohíbe cambiarlas por dinero. Solo se pagan cuando el contrato termina y quedan días pendientes, sea por despido, por baja voluntaria o por fin de contrato. Entonces van en el finiquito, con el valor de un día de salario (sueldo bruto anual entre 365) por cada día natural. Llevan cotización y retención de IRPF, como el resto del sueldo."
  ],
  [
   "¿Quién decide las fechas?",
   "La empresa y tú, de común acuerdo y según lo que diga el convenio. Ni la empresa puede imponerlas sin más ni tú cogerlas por tu cuenta. Si ya has usado más días de los generados y te vas antes de fin de año, la empresa puede descontarte la diferencia en el finiquito; la calculadora te avisa con los días en negativo."
  ],
  [
   "Ejemplo práctico",
   "Carlos gana 24.000 € brutos al año y empezó el 1 de enero. A 30 de junio lleva 6 meses: ha generado 15 días naturales, unos 11 laborables. Ya ha disfrutado 5, así que le quedan 10. Si su contrato terminara ese día, la empresa le pagaría 657,53 € brutos por ellos: 65,75 € por día."
  ]
 ],
 "faq": [
  [
   "¿Cuántas vacaciones corresponden por mes trabajado?",
   "2,5 días naturales, o 1,83 laborables si trabajas de lunes a viernes y tienes 22 al año."
  ],
  [
   "¿Cuántos días me tocan por un contrato de 3 meses?",
   "7,5 días naturales, unos 5,5 laborables. Si no los coges antes de que acabe el contrato, te los tienen que pagar."
  ],
  [
   "¿Tengo menos vacaciones si trabajo a media jornada?",
   "No. Los días son los mismos que a jornada completa; lo que baja es lo que cobras por cada uno, porque tu sueldo es menor. Si trabajas menos días a la semana, cambia la equivalencia en días laborables."
  ],
  [
   "¿Los festivos cuentan como vacaciones?",
   "Si tus vacaciones se miden en días naturales, un festivo dentro del periodo cuenta como un día más. Si se miden en laborables, no."
  ],
  [
   "¿Cuánto vale un día de vacaciones?",
   "Tu sueldo bruto anual entre 365. Con 18.000 € son 49,32 € por día natural; con 30.000 €, 82,19 €."
  ]
 ],
 "fuentes": [
  [
   "Estatuto de los Trabajadores, artículo 38: vacaciones anuales (BOE)",
   "https://www.boe.es/buscar/act.php?id=BOE-A-2015-11430"
  ],
  [
   "Jornada, vacaciones y permisos en España: mínimo de 30 días naturales (Punto de Acceso General)",
   "https://administracion.gob.es/pag_Home/en/Tu-espacio-europeo/derechos-obligaciones/ciudadanos/trabajo-jubilacion/condiciones-trabajo/jornada-permisos"
  ]
 ],
 "vigente": "diciembre de 2026"
}
PAGE*/
{id:'vacaciones-espana',name:'Vacaciones (España)',desc:'Días de vacaciones que te corresponden por los meses trabajados, los que te quedan y lo que valen en el finiquito.',
 f:[['m','Meses trabajados este año',6,'meses','Desde el 1 de enero, o desde que empezaste si fue después. Máximo, 12.'],['x','Días sueltos además de los meses',0,'días','Si llevas 6 meses y 10 días, pon 10.'],['g','Días de vacaciones ya disfrutados',5,'','En días naturales: una semana entera son 7.'],['t','Días de vacaciones al año',30,'','Naturales. 30 es el mínimo legal; pon más si tu convenio lo mejora.'],['w','Días que trabajas a la semana',5,'','Para pasar el resultado a días laborables.'],['s','Salario bruto anual',24000,'$','Con pagas extra. Sirve para saber cuánto valen si se acaba el contrato.']],
 run(v){const me=Math.min(12,Math.max(0,v.m)+Math.min(30,Math.max(0,v.x))/30),t=Math.min(90,Math.max(0,v.t)),w=Math.min(7,Math.max(1,Math.round(v.w)||5)),g=Math.max(0,v.g),gen=t*me/12,q=gen-g,dia=Math.max(0,v.s)/365,lab=w===5?22/30:w/7;
  const N=x=>{const r=Math.round(x*100)/100;return String(r===0?0:r).replace('.',',').replace('-','−')},D=x=>`${N(x)} ${Math.abs(Math.round(x*100)/100)===1?'día':'días'}`;
  const L=[],A=[],B=[],rows=[];for(let k=1;k<=12;k++){const d=t*k/12;L.push(k);A.push(dia*Math.min(d,g));B.push(dia*Math.max(0,d-g));rows.push([k===1?'1 mes':`${k} meses`,N(d),N(d*lab),N(d-g),fm2(dia*d)])}
  return{big:D(q),bigl:q<0?'Has disfrutado más días de los generados (naturales)':'Días naturales de vacaciones que te quedan',
   stats:[['Generados hasta hoy',`${N(gen)} naturales`],['Equivalen a',`${N(gen*lab)} laborables`],['Te quedan en laborables',N(q*lab)],['Generas cada mes',`${N(t/12)} naturales`],['Salario por día',fm2(dia)],[q<0?'Posible descuento en el finiquito':'Si acaba el contrato te pagan (bruto)',fm2(Math.abs(q)*dia)]],
   chart:{L,A,B,an:'Valor de los días disfrutados',bn:'Valor de los pendientes'},head:['Tiempo trabajado','Días naturales','Días laborables','Te quedarían','Valor bruto'],rows,
   note:`Días generados = días al año × meses ÷ 12. Paso a laborables: ${w===5?'22 por cada 30 naturales, la equivalencia habitual de lunes a viernes':`${w} de cada 7 días`}. Valor de un día = salario anual ÷ 365.${t<30?' Ojo: menos de 30 días naturales al año está por debajo del mínimo legal.':''} Tu convenio puede mejorar los días o redondear a tu favor.`}}}
