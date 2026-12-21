/*PAGE
{
 "pais": "pe",
 "tema": "cts",
 "busqueda": "calculadora cts",
 "title": "Calculadora de CTS {año}: depósito de mayo y noviembre (Perú)",
 "desc": "Calcula tu CTS en Perú: remuneración computable con un sexto de la gratificación y depósito por meses y días trabajados en mayo o noviembre.",
 "h1": "Calculadora de CTS (Perú)",
 "intro": "Escribe tu remuneración, tu asignación familiar y tu última gratificación: verás la remuneración computable y el depósito de CTS que corresponde por los meses y días trabajados en el periodo. Cambio de año: la remuneración mínima vital sigue en 1230 soles (asignación familiar de 123) hasta que se publique el decreto que la subirá a 1300 en el primer semestre de 2027, y el retiro libre del 100 % de la CTS de la Ley 32322 vence el 31 de diciembre de 2026.",
 "art": [
  [
   "¿Qué es la CTS?",
   "La Compensación por Tiempo de Servicios es un beneficio de los trabajadores del régimen laboral privado que funciona como un seguro de desempleo: el empleador la deposita dos veces al año en la cuenta CTS que elija el trabajador. Según el TUO aprobado por el Decreto Supremo 001-97-TR, los depósitos se hacen en los primeros 15 días naturales de mayo y de noviembre. El de mayo corresponde al periodo de noviembre a abril y el de noviembre, al de mayo a octubre."
  ],
  [
   "¿Cómo se calcula la CTS?",
   "Primero se obtiene la remuneración computable: la remuneración básica, la asignación familiar y los conceptos que se cobran con regularidad, más un sexto de la gratificación del semestre (artículo 18). Después se deposita un doceavo de esa remuneración por cada mes completo trabajado en el periodo y un treintavo de ese doceavo por cada día (artículo 21). Con un periodo completo de seis meses, la CTS equivale más o menos a medio sueldo más un doceavo de la gratificación."
  ],
  [
   "¿Qué gratificación se usa?",
   "El depósito de noviembre incluye un sexto de la gratificación de julio, y el de mayo, un sexto de la gratificación de diciembre. Si en el periodo no correspondía gratificación, ese sexto no se suma. La bonificación extraordinaria del 9 % no forma parte de la remuneración computable porque no es remunerativa."
  ],
  [
   "¿Puedo retirar mi CTS?",
   "La CTS es intangible salvo las excepciones que fija la ley. La Ley 32322 autorizó la libre disposición del 100 % de los depósitos de CTS hasta el 31 de diciembre de 2026. Fuera de esas autorizaciones, el saldo se puede retirar al terminar la relación laboral. Para tener derecho al depósito hay que trabajar al menos un mes completo en el periodo y una jornada mínima de cuatro horas diarias."
  ],
  [
   "Ejemplo práctico",
   "Con una remuneración de 2000 soles, sin asignación familiar, una gratificación de 2000 soles y los seis meses del periodo trabajados, la remuneración computable es de 2333,33 soles (2000 más un sexto de 2000). El depósito de CTS es de 1166,67 soles: 194,44 soles por cada mes completo."
  ]
 ],
 "faq": [
  [
   "¿Cuándo se deposita la CTS?",
   "En los primeros 15 días naturales de mayo y de noviembre."
  ],
  [
   "¿Cuánto es la CTS de un semestre completo?",
   "Medio sueldo más un doceavo de la gratificación, aproximadamente."
  ],
  [
   "¿La asignación familiar entra en la CTS?",
   "Sí, forma parte de la remuneración computable. Desde octubre de 2026 es de 123 soles."
  ],
  [
   "¿Puedo retirar mi CTS en 2027?",
   "La Ley 32322 permite disponer del 100 % solo hasta el 31 de diciembre de 2026. Desde 2027 deja de aplicarse salvo que se apruebe una nueva ley: en noviembre de 2026 se presentó en el Congreso una propuesta para ampliarla hasta 2028, que a 21 de diciembre aún no se ha aprobado."
  ],
  [
   "¿Qué pasa si el empleador no deposita la CTS?",
   "Sigue obligado a depositarla con sus intereses. Puedes denunciarlo ante la SUNAFIL."
  ]
 ],
 "fuentes": [
  [
   "TUO de la Ley de CTS, Decreto Supremo 001-97-TR (El Peruano, diario oficial)",
   "https://diariooficial.elperuano.pe/Normas/obtenerDocumento?idNorma=37"
  ],
  [
   "Ley 32322, libre disposición de la CTS (Congreso de la República)",
   "https://leyes.congreso.gob.pe/Documentos/2021_2026/ADLP/Texto_Consolidado/32322-TXM.pdf"
  ],
  [
   "CTS de noviembre y aumento de la RMV (El Peruano, diario oficial)",
   "https://elperuano.pe/noticia/307480-cts-de-noviembre-como-influye-el-aumento-de-la-rmv-en-el-calculo-de-este-beneficio-laboral"
  ],
  [
   "Decreto Supremo 015-2026-TR, remuneración mínima vital en dos tramos (El Peruano)",
   "https://busquedas.elperuano.pe/dispositivo/EX/2559163-1"
  ],
  [
   "Propuesta para ampliar la libre disposición de la CTS hasta 2028 (El Peruano, diario oficial)",
   "https://elperuano.pe/noticia/308663--congreso-proponen-ampliar-libre-disposicion-de-la-cts-hasta-diciembre-de-2028"
  ]
 ],
 "vigente": "diciembre de 2026"
}
PAGE*/
{id:'cts-peru',name:'CTS (Perú)',desc:'Calcula tu depósito de CTS de mayo o noviembre: remuneración computable con 1/6 de la gratificación, por meses y días.',
 f:[['r','Remuneración mensual',2000,'$'],['af','Asignación familiar (123 si tienes hijos)',0,'$','El 10 % de la RMV: 123 soles con la RMV de 1230; 130 cuando rija la de 1300 en 2027.'],['g','Última gratificación recibida',2000,'$'],['m','Meses completos del periodo',6,'meses'],['d','Días adicionales',0,'días']],
 run(v){const rc=Math.max(0,v.r)+Math.max(0,v.af)+Math.max(0,v.g)/6,m=Math.min(6,Math.max(0,Math.floor(v.m))),d=Math.min(29,Math.max(0,Math.round(v.d))),cts=rc/12*m+rc/360*d;
  const L=[],A=[],B=[],rows=[];const base=Math.max(0,v.r)+Math.max(0,v.af),sx=Math.max(0,v.g)/6;
  for(let k=1;k<=6;k++){L.push(k);A.push(base/12*k);B.push(sx/12*k);rows.push([`${k} ${k===1?'mes':'meses'}`,base/12*k,sx/12*k,rc/12*k])}
  return{big:fm2(cts),bigl:'Depósito de CTS',
   stats:[['Remuneración computable',fm2(rc)],['Sexto de la gratificación',fm2(sx)],['CTS por mes completo',fm2(rc/12)]],
   chart:{L,A,B,an:'Por la remuneración',bn:'Por el sexto de gratificación'},
   head:['Meses completos','Por la remuneración','Por la gratificación','CTS'],rows,
   note:'CTS = remuneración computable ÷ 12 por mes completo y ÷ 360 por día (DS 001-97-TR, art. 21). La remuneración computable suma 1/6 de la gratificación del semestre. Se deposita en los primeros 15 días de mayo y de noviembre.'}}}
