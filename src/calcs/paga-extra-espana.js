/*PAGE
{
 "pais": "es",
 "tema": "paga-extra",
 "busqueda": "calcular paga extra",
 "title": "Calculadora de paga extra {año}: 12 o 14 pagas (España)",
 "desc": "Calcula cuánto es tu paga extra en España, tu nómina en 12, 14 o 16 pagas y la paga extra proporcional si no trabajaste todo el periodo de devengo.",
 "h1": "Calculadora de pagas extra (España)",
 "intro": "Escribe tu salario bruto anual y el número de pagas: verás cuánto cobras en cada nómina, cuánto en cada paga extra y la parte proporcional que te corresponde si entraste o saliste de la empresa a mitad del periodo.",
 "art": [
  [
   "¿Cuántas pagas extra hay en España?",
   "El artículo 31 del Estatuto de los Trabajadores reconoce al menos dos gratificaciones extraordinarias al año: una con ocasión de las fiestas de Navidad y otra en el mes que fije el convenio colectivo o el acuerdo con la empresa, normalmente en junio o julio. El convenio fija también su cuantía, y puede añadir más pagas (de beneficios, de marzo…) o acordar que se prorrateen en las doce mensualidades. Por eso unos trabajadores cobran en 12 pagas y otros en 14, 15 o 16."
  ],
  [
   "¿Cobro más con 14 pagas que con 12?",
   "No. El salario bruto anual es el mismo; solo cambia cómo se reparte. Con 30.000 euros brutos, en 12 pagas cobras 2500 euros al mes y en 14 pagas, 2142,86 euros al mes más dos pagas extra de la misma cuantía. Lo que sí cambia es la liquidez: con 14 pagas cada nómina es más baja, pero llegan dos ingresos extra en verano y en Navidad. Las retenciones de IRPF y las cotizaciones totales del año tampoco cambian."
  ],
  [
   "¿Cómo se calcula la paga extra proporcional?",
   "Cada paga extra se va generando (devengando) durante un periodo: el semestre anterior, el año natural o el que diga el convenio. Si no trabajaste todo ese periodo, por ejemplo porque entraste en la empresa en septiembre, cobras la parte proporcional: paga completa × días trabajados ÷ días del periodo. Al terminar el contrato, la parte devengada y no cobrada de las pagas extra se incluye en el finiquito."
  ],
  [
   "¿Las pagas extra cotizan a la Seguridad Social?",
   "Sí, pero no en el mes en que se cobran: su importe se prorratea y se suma cada mes a la base de cotización. Por eso en la nómina de la paga extra no aparece descuento de Seguridad Social y solo se aplica la retención de IRPF. Si la paga se cobra prorrateada, el resultado es el mismo."
  ],
  [
   "Ejemplo práctico",
   "Con un salario bruto anual de 28.000 euros en 14 pagas, cada nómina ordinaria y cada paga extra son de 2000 euros brutos. Si las pagas se prorratean, la nómina mensual sube a 2333,33 euros. Si solo trabajaste 90 de los 180 días del semestre de devengo, la paga extra proporcional es de 1000 euros."
  ]
 ],
 "faq": [
  [
   "¿Cuándo se cobran las pagas extra?",
   "Una en Navidad, normalmente antes del 22 de diciembre, y la otra cuando diga el convenio, habitualmente en junio o julio."
  ],
  [
   "¿Se pueden prorratear las pagas extra?",
   "Sí, si lo permite el convenio colectivo. Entonces cada nómina incluye la parte proporcional de las pagas."
  ],
  [
   "¿La paga extra lleva IRPF?",
   "Sí, la misma retención que el resto de nóminas. No lleva descuento de Seguridad Social aparte."
  ],
  [
   "¿Me pagan la paga extra si me voy de la empresa?",
   "Sí, la parte proporcional devengada hasta tu salida se incluye en el finiquito."
  ],
  [
   "¿Cuánto es la paga extra si cobro el salario mínimo?",
   "Con el salario mínimo de 2026 (1221 euros al mes en 14 pagas) cada paga extra es de 1221 euros. En 2027 el mínimo sube a 1286 euros, y las pagas extra también."
  ]
 ],
 "fuentes": [
  [
   "Estatuto de los Trabajadores (RDLeg 2/2015), artículo 31 (Ministerio de Trabajo)",
   "https://www.mites.gob.es/ficheros/ministerio/sec_leyes/trabajo/estatuto06/Apdo_5_Estatuto.pdf"
  ],
  [
   "Real Decreto 126/2026, salario mínimo interprofesional 2026 (BOE)",
   "https://boe.es/buscar/pdf/2026/BOE-A-2026-3815-consolidado.pdf"
  ]
 ],
 "vigente": "diciembre de 2026"
}
PAGE*/
{id:'paga-extra-espana',name:'Pagas extra (España)',desc:'Cuánto es tu paga extra, el sueldo mensual en 12 o 14 pagas y la paga extra proporcional si no trabajaste todo el periodo.',
 f:[['s','Salario bruto anual',28000,'$'],['p','Número de pagas',14,'pagas'],['d','Días trabajados en el periodo de la paga',180,'días'],['t','Días del periodo de devengo',180,'días']],
 run(v){const s=Math.max(0,v.s),p=Math.min(16,Math.max(12,Math.round(v.p))),t=Math.max(1,v.t),d=Math.min(t,Math.max(0,v.d)),paga=s/p,prop=paga*d/t;
  const rows=[12,14,15,16].map(n=>[`${n} pagas`,s/n,n>12?s/n:0,s/n*12,n>12?s/n*(n-12):0]);
  return{big:fm2(prop),bigl:'Paga extra bruta (proporcional a los días trabajados)',
   stats:[['Paga extra completa',fm2(paga)],['Nómina mensual bruta',fm2(paga)],['Nómina con las extras prorrateadas',fm2(s/12)],['Parte del periodo trabajada',pc(d/t,1)]],
   chart:{L:rows.map(r=>r[0]),A:rows.map(r=>r[3]),B:rows.map(r=>r[4]),an:'12 nóminas ordinarias',bn:'Pagas extra'},
   head:['Reparto','Nómina mensual','Cada paga extra','Total en nóminas','Total en pagas extra'],rows,
   note:'El Estatuto de los Trabajadores fija al menos dos pagas extra al año (una en Navidad); el convenio decide su cuantía, su fecha, si se prorratean y si se devengan por semestre o por año. Importes brutos: la paga extra lleva retención de IRPF pero no cotización aparte, porque ya se cotiza por ella cada mes.'}}}
