/*PAGE
{
 "pais": "es",
 "tema": "embargo-nomina",
 "busqueda": "calculadora embargo nomina",
 "title": "Calculadora de embargo de nómina {año}: cuánto te quitan",
 "desc": "Calcula cuánto te pueden embargar de la nómina en 2026 y 2027 según tu sueldo neto, las pagas extra y el salario mínimo. Con tabla y ejemplos.",
 "h1": "Calculadora de embargo de nómina",
 "intro": "No te pueden embargar nada si cobras hasta 1221 € netos al mes en 2026, o hasta 1286 € en 2027. Por encima, se quedan con un porcentaje que sube por tramos, del 30 % al 90 %. Con 2000 € netos en 14 pagas, el embargo máximo es de 233,70 € en 2026 y de 214,20 € en 2027. Esta calculadora de embargo de nómina hace la cuenta con tu sueldo.",
 "art": [
  [
   "¿Cuánto me pueden embargar de la nómina?",
   "El artículo 607 de la Ley de Enjuiciamiento Civil divide el sueldo en trozos del tamaño del salario mínimo (SMI). El primero no se toca. Del segundo se llevan el 30 %; del tercero, el 50 %; del cuarto, el 60 %; del quinto, el 75 %, y de lo que pase de cinco salarios mínimos, el 90 %. Cada porcentaje se aplica solo a su trozo, nunca al sueldo entero."
  ],
  [
   "Con 1286 € de salario mínimo, te embargan menos en 2027",
   "El SMI sube un 5,3 % el 1 de enero de 2027 y con él crecen todos los tramos. Con 1500 € netos, el embargo baja de 83,70 a 64,20 €. Con 3000 €, de 645,30 a 599,80 €. No tienes que pedirlo: la empresa aplica la cifra nueva desde la nómina de enero. Compara los dos años cambiando el último campo."
  ],
  [
   "12 o 14 pagas: el mínimo protegido cambia",
   "El SMI se fija en 14 pagas. Si cobras las extras repartidas en 12 nóminas, lo que se protege cada mes es el salario mínimo anual entre doce: 1500,33 € en 2027. Con 2000 € netos en 12 pagas, el embargo baja a 149,90 €. Si cobras las extras aparte, el mes en que llega una se comparan la nómina y la paga con dos salarios mínimos. Es la forma habitual de calcularlo; la ley no lo detalla, así que revisa la diligencia que haya recibido tu empresa."
  ],
  [
   "Qué se cuenta como sueldo neto",
   "El cálculo parte de lo que queda después de la retención de IRPF y de la Seguridad Social. Si tienes dos empleos, o un sueldo y una pensión, se suman y el mínimo se protege una sola vez. Las dietas quedan fuera: el Tribunal Económico-Administrativo Central ha dicho que no son salario y que se pueden embargar enteras."
  ],
  [
   "Cómo pagar menos: cargas familiares",
   "Si mantienes a hijos u otras personas, puedes pedir en el juzgado que rebajen los porcentajes entre un 10 y un 15 %. No es automático y no afecta al tramo del 90 %. Con 2000 € netos en 2027 y una rebaja del 10 %, pasarías de 214,20 a 192,78 € al mes."
  ],
  [
   "Ejemplo práctico",
   "Andrés cobra 2000 € netos en 14 pagas y tiene una deuda de 3000 €. En 2026 se protegen los primeros 1221 €. Sobre los 779 € restantes se aplica el 30 %: le embargan 233,70 € y le quedan 1766,30 €. Desde enero de 2027 se protegen 1286 € y el embargo es de 214,20 €: saldar la deuda le llevaría unos 14 meses, sin contar pagas extra, intereses ni costas."
  ]
 ],
 "faq": [
  [
   "¿Cuánto me embargan si cobro 1300 euros?",
   "Muy poco: 23,70 € en 2026 y 4,20 € en 2027, con 14 pagas. Es el 30 % de lo que pasa del salario mínimo."
  ],
  [
   "¿Pueden embargarme si cobro el salario mínimo?",
   "Por una deuda normal, no. La excepción es la pensión de alimentos a hijos o al cónyuge, donde el juzgado fija la cantidad sin ese límite."
  ],
  [
   "¿Me pueden embargar la paga extra?",
   "Sí, también cuenta como salario. Con 2000 € de nómina y 2000 € de extra en el mismo mes de 2027, el máximo es de 428,40 €."
  ],
  [
   "¿Qué pasa si tengo varios embargos?",
   "No se suman los porcentajes. El límite de la tabla es para toda tu nómina, y las deudas se cobran por orden hasta agotar esa parte."
  ],
  [
   "¿Cuánto se puede embargar de un sueldo de 3000 euros?",
   "Con 14 pagas, 645,30 € en 2026 y 599,80 € en 2027. Te quedarían 2354,70 y 2400,20 €."
  ]
 ],
 "fuentes": [
  [
   "Ley de Enjuiciamiento Civil, artículo 607 (BOE)",
   "https://www.boe.es/buscar/act.php?id=BOE-A-2000-323"
  ],
  [
   "Real Decreto 1013/2026: salario mínimo de 2027 (BOE)",
   "https://www.boe.es/boe/dias/2026/11/19/pdfs/BOE-A-2026-24189.pdf"
  ],
  [
   "Embargos: sueldos, salarios y pensiones (Agencia Tributaria)",
   "https://sede.agenciatributaria.gob.es/Sede/deudas-apremios-embargos-subastas/embargos.html"
  ],
  [
   "Resolución 00/01068/2025: las dietas son embargables sin límite (TEAC, Ministerio de Hacienda)",
   "https://serviciostelematicosext.hacienda.gob.es/TEAC/DYCTEA/criterio.aspx?id=00%2F01068%2F2025%2F00%2F0%2F1"
  ]
 ],
 "vigente": "diciembre de 2026"
}
PAGE*/
{id:'embargo-nomina-espana',name:'Embargo de nómina (España)',desc:'Qué parte de tu sueldo neto te pueden embargar y cuánto tienen que dejarte con el SMI de 2026 y 2027.',
 f:[['n','Nómina neta del mes',2000,'$','Lo que te ingresan, ya descontados IRPF y Seguridad Social. Si tienes dos sueldos o una pensión, súmalos.'],['p','Número de pagas',14,'pagas','14 si cobras las extras aparte; 12 si van prorrateadas en cada nómina.'],['x','Paga extra neta cobrada este mes',0,'$','Solo en los meses en que te ingresan una extra. Si no, 0.'],['g','Rebaja por cargas familiares',0,'%','0 si no la ha concedido el juzgado. Puede ser del 10 al 15 %.'],['y','Año (2026 o 2027)',new Date().getFullYear()>=2027?2027:2026,'','El salario mínimo pasa de 1221 a 1286 euros el 1 de enero de 2027.']],
 run(v){const Y=v.y>=2027?2027:2026,S=Y===2027?1286:1221,doce=Math.round(v.p)<=12,g=Math.min(15,Math.max(0,v.g))/100,R=[0,.3,.5,.6,.75,.9];
  const E=(n,x)=>{const U=doce?S*14/12:x>0?2*S:S;let e=0;for(let j=1;j<=5;j++){const a=Math.min(Math.max(0,n+x-j*U),j===5?Infinity:U);e+=a*R[j]*(j<=4?1-g:1)}return{e,U}};
  const n=Math.max(0,v.n),x=Math.max(0,v.x),o=E(n,x),T=n+x,L=[],A=[],B=[],rows=[];
  for(const q of [...new Set([1200,1400,1600,1800,2000,2500,3000,4000,5000,Math.round(n*100)/100])].filter(q=>q>0).sort((a,b)=>a-b)){const z=E(q,0).e;L.push(fm(q));A.push(q-z);B.push(z);rows.push([fm2(q),fm2(z),fm2(q-z),pc(z/q,1)])}
  return{big:fm2(o.e),bigl:'Máximo que te pueden embargar este mes',
   stats:[['Lo que tienen que dejarte',fm2(T-o.e)],['Parte que no se puede tocar',fm2(Math.min(T,o.U))],['Parte del sueldo embargada',pc(T>0?o.e/T:0,1)],[`Salario mínimo ${Y} en 14 pagas`,fm2(S)],['Si el embargo dura un año, sin extras',fm2(E(n,0).e*12)]],
   chart:{L,A,B,an:'Te queda',bn:'Embargo'},head:['Nómina neta','Embargo máximo','Te queda','Porcentaje'],rows,
   note:`Escala del artículo 607 de la Ley de Enjuiciamiento Civil sobre ${fm2(o.U)}${doce?' (salario mínimo con las pagas extra prorrateadas)':x>0?' (dos salarios mínimos, porque este mes cobras nómina y paga extra)':''}. No sirve para deudas por pensión de alimentos: ahí la cantidad la fija el juzgado.`}}}
