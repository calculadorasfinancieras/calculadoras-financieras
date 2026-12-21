/*PAGE
{
 "pais": "es",
 "tema": "revision-hipoteca",
 "busqueda": "simulador revisión hipoteca",
 "title": "Simulador revisión hipoteca {año}: tu cuota nueva con el euríbor",
 "desc": "Simulador de revisión de hipoteca variable: pon el capital pendiente, el euríbor y tu diferencial y mira la cuota nueva, cuánto sube o baja al mes y al año.",
 "h1": "Simulador de revisión de hipoteca con el euríbor",
 "intro": "Con el euríbor oficial de noviembre de 2026, un 3,314 %, una hipoteca de 150.000 € pendientes a 20 años con un diferencial del 0,90 % pasa a pagar 925,97 € al mes, 85,26 € más que con el 2,217 % de un año antes. Este simulador de revisión de hipoteca calcula tu cuota nueva con tu capital pendiente, el plazo que te queda y el euríbor del mes que diga tu escritura, y compara varios escenarios.",
 "art": [
  [
   "Cómo se revisa una hipoteca variable",
   "El tipo de una hipoteca variable es la suma de un índice de referencia, casi siempre el euríbor a 12 meses, y un diferencial fijo que se pactó al firmar. Cada seis meses o cada año, según la escritura, el banco toma el valor del índice de un mes concreto (normalmente uno o dos meses antes de la fecha de revisión), le suma el diferencial y recalcula la cuota con el capital que queda por devolver y los meses que faltan. Por eso dos hipotecas con el mismo euríbor no cambian igual: pesa mucho cuánto debes todavía y cuántos años te quedan."
  ],
  [
   "Dónde consultar el euríbor oficial",
   "El Banco de España publica el primer día hábil de cada mes los tipos oficiales de referencia del mercado hipotecario del mes anterior, y el BOE los recoge al día siguiente en una resolución. El euríbor a un año de noviembre de 2026 fue del 3,314 %, frente al 3,239 % de octubre y el 2,217 % de noviembre de 2025. Busca en tu escritura qué mes se usa: si se revisa en enero, lo habitual es que cuente el dato de noviembre o diciembre."
  ],
  [
   "¿Puede bajar el tipo por debajo de cero o tener suelo?",
   "No. Desde la Ley 5/2019, de crédito inmobiliario, en los préstamos variables no se puede fijar un límite a la baja del tipo de interés, y el interés que se paga tampoco puede ser negativo. El simulador lo aplica: si el euríbor más el diferencial da menos de cero, calcula la cuota con un 0 %. Además, el banco no puede cambiar el tipo en tu perjuicio fuera de lo pactado sin tu consentimiento por escrito."
  ],
  [
   "Ejemplo práctico",
   "Quedan 150.000 € por pagar a 20 años, el diferencial es del 0,90 % y la última revisión se hizo con un euríbor del 2,217 %. Con el 3,314 % el tipo pasa del 3,117 % al 4,214 % y la cuota sube de 840,71 € a 925,97 €: 85,26 € más al mes y 1023,18 € más en un año. De esa cuota nueva, en los próximos doce meses 6227,38 € serán intereses. Para seguir pagando los 840,71 € habría que alargar el plazo de 20 años a 23 años y 5 meses. Si en la siguiente revisión el euríbor bajara al 2,5 %, la cuota quedaría en 862,25 €."
  ]
 ],
 "faq": [
  [
   "¿Cuánto sube mi hipoteca si el euríbor sube un punto?",
   "Depende de lo que debas y del plazo. Con 150.000 € a 20 años, cada punto de euríbor suma entre 73 y 81 € al mes. Con 100.000 € serían unos 50 €. Pon tus datos y mira la tabla de escenarios."
  ],
  [
   "¿Qué euríbor se aplica en mi revisión?",
   "El del mes que fije tu escritura, que suele ser uno o dos meses antes de la fecha de revisión. Si se revisa en enero de 2027, lo normal es usar el de noviembre de 2026 (3,314 %) o el de diciembre, que el Banco de España publica a principios de enero."
  ],
  [
   "¿Cómo calculo la revisión de mi hipoteca si no sé el euríbor anterior?",
   "Escribe tu cuota actual en el campo de la cuota: el simulador compara con ella y no necesita el euríbor anterior. La tienes en el recibo del banco."
  ],
  [
   "¿Cada cuánto se revisa una hipoteca variable?",
   "Normalmente cada 6 o cada 12 meses. Con revisión semestral la cuota se adapta antes al euríbor, para bien y para mal."
  ],
  [
   "¿Me conviene reducir cuota o plazo si amortizo antes de la revisión?",
   "Reducir plazo ahorra más intereses; reducir cuota alivia más el mes a mes. Puedes compararlo en la calculadora de amortizar hipoteca."
  ]
 ],
 "fuentes": [
  [
   "El euríbor se sitúa en el 3,314 % en noviembre (Banco de España, nota de 1 de diciembre de 2026)",
   "https://www.bde.es/f/webbe/GAP/Secciones/SalaPrensa/NotasInformativas/26/presbe2026-115.pdf"
  ],
  [
   "Resolución de 1 de diciembre de 2026, del Banco de España, tipos oficiales de referencia del mercado hipotecario (BOE)",
   "https://www.boe.es/boe/dias/2026/12/02/pdfs/BOE-A-2026-25354.pdf"
  ],
  [
   "Ley 5/2019, reguladora de los contratos de crédito inmobiliario, artículo 21 (BOE)",
   "https://www.boe.es/buscar/pdf/2019/BOE-A-2019-3814-consolidado.pdf"
  ],
  [
   "Hipoteca a tipo fijo o variable (Portal del Cliente Bancario, Banco de España)",
   "https://clientebancario.bde.es/pcb/es/menu-horizontal/productosservici/financiacion/hipotecas/guia-textual/primerospasoscon/Hipoteca_a_tipo_2ada24e53ab1d51.html"
  ]
 ],
 "vigente": "diciembre de 2026"
}
PAGE*/
{id:'revision-hipoteca-espana',name:'Revisión de hipoteca (España)',desc:'Cuota nueva de tu hipoteca variable con el euríbor: diferencia al mes y al año y escenarios.',
 f:[['C','Capital pendiente',150000,'$','Lo que te queda por devolver. Sale en el último recibo o en la banca online.'],['n','Plazo que te queda',20,'años','Puedes poner decimales: 18,5 son 18 años y 6 meses.'],['e','Euríbor nuevo (12 meses)',3.314,'%','Oficial de noviembre de 2026: 3,314 % (Banco de España). Usa el del mes que diga tu escritura.'],['d','Diferencial',0.9,'%','El que suma tu banco al euríbor. Está en la escritura o en el recibo.'],['q','Cuota actual (0 si no la sabes)',0,'$','Si la pones, se compara con ella; si no, se calcula con el euríbor anterior.'],['a','Euríbor de la revisión anterior',2.217,'%','Noviembre de 2025: 2,217 %. Solo se usa si dejas la cuota actual en 0.'],['p','Revisión: 12 anual, 6 semestral',12,'meses','Meses que dura la cuota nueva hasta la siguiente revisión.']],
 run(v){const C=Math.max(0,v.C),N=Math.max(1,Math.min(600,Math.round(Math.max(0,v.n)*12))),d=v.d,P=Math.round(v.p)===6?6:12;
  const tipo=x=>Math.max(0,x+d),cuota=t=>{const i=t/1200;return i?C*i/(1-(1+i)**-N):C/N};
  const tn=tipo(v.e),cn=cuota(tn),q=Math.max(0,v.q),usaQ=q>0,ta=tipo(v.a),ca=usaQ?q:cuota(ta),dif=cn-ca;
  const N2=x=>String(Math.round(x*1000)/1000).replace('.',','),i=tn/1200;
  let mant='';if(ca>0&&dif>0){if(ca<=C*i)mant='No alcanza: la cuota actual no cubre ni los intereses';else{const m=Math.ceil(-Math.log(1-C*i/ca)/Math.log(1+i));mant=`${Math.floor(m/12)} años y ${m%12} meses`}}
  const L=[],A=[],B=[],rows=[];
  for(const x of [...new Set([1,1.5,2,2.5,3,3.314,3.5,4,4.5,Math.round(v.e*1000)/1000])].sort((p,q)=>p-q)){const t=tipo(x),c=cuota(t),int=C*t/1200;L.push(N2(x)+' %');A.push(c-int);B.push(int);rows.push([`${N2(x)} %`,`${N2(t)} %`,c,c-ca,(c-ca)*12])}
  let ip=0,b=C;for(let m=0;m<Math.min(12,N);m++){const t=b*i;ip+=t;b-=cn-t}
  return{big:fm2(cn),bigl:'Cuota nueva al mes',
   stats:[['Tipo aplicable (euríbor + diferencial)',`${N2(tn)} %`],[usaQ?'Cuota actual (la que has puesto)':`Cuota anterior con euríbor del ${N2(v.a)} %`,fm2(ca)],[dif>=0?'Pagas de más al mes':'Pagas de menos al mes',fm2(Math.abs(dif))],[dif>=0?'Pagas de más en un año':'Pagas de menos en un año',fm2(Math.abs(dif)*12)],[`Diferencia hasta la próxima revisión (${P} meses)`,fm2(Math.abs(dif)*P)],['Intereses en los próximos 12 meses',fm2(ip)],...(mant?[['Plazo para mantener la cuota actual',mant]]:[])],
   chart:{L,A,B,an:'Capital en la primera cuota',bn:'Intereses en la primera cuota'},
   head:['Euríbor','Tipo aplicable','Cuota','Diferencia al mes','Diferencia al año'],rows,
   note:(tipo(v.e)===0&&v.e+d<0?'El euríbor más el diferencial da negativo: por la Ley 5/2019 el interés no puede ser negativo, así que se calcula al 0 %. ':'')+'Sistema francés con cuotas iguales hasta la siguiente revisión. No incluye seguros vinculados ni bonificaciones del diferencial; si tu banco te las aplica, pon el diferencial que te cobra de verdad. Las diferencias de la tabla se miden contra tu cuota actual.'}}}
