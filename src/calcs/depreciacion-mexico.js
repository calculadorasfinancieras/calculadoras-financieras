/*PAGE
{
 "pais": "mx",
 "tema": "depreciacion",
 "busqueda": "calculadora de depreciacion",
 "title": "Calculadora de depreciación fiscal {año} (México, LISR art. 34)",
 "desc": "Depreciación fiscal con los porcentajes de la LISR: autos 25 % con tope de 175.000 pesos, cómputo 30 %, mobiliario 10 % y tabla año por año.",
 "h1": "Calculadora de depreciación fiscal (México)",
 "intro": "La depreciación fiscal en México se calcula multiplicando el monto original de la inversión, sin IVA, por el porcentaje máximo del artículo 34 de la Ley del ISR: 25 % al año para automóviles, 30 % para computadoras, 10 % para mobiliario y equipo de oficina y 5 % para construcciones. Un auto de 300.000 pesos solo se deduce hasta 175.000, así que su deducción anual es de 43.750 pesos. Escribe el costo, el tipo de bien y los meses que lo usaste el primer año, y verás la deducción de cada año hasta terminar.",
 "art": [
  [
   "Porcentajes máximos de depreciación de la LISR",
   "El artículo 34 fija el porcentaje máximo que se puede deducir cada año por cada tipo de activo fijo: construcciones, 5 % (10 % si son monumentos históricos certificados); mobiliario y equipo de oficina, 10 %; automóviles, autobuses, camiones, montacargas y remolques, 25 %; computadoras personales de escritorio y portátiles, servidores e impresoras, 30 %; dados, troqueles, moldes y herramental, 35 %; bicicletas convencionales y bicicletas y motocicletas eléctricas, 25 %; adaptaciones para personas con discapacidad y equipo de energía renovable, 100 %. La maquinaria y el equipo que no estén en esa lista se deducen según la actividad del artículo 35 (por ejemplo, 10 % en general, 20 % en restaurantes, 25 % en la construcción). Son máximos: se puede deducir menos, pero el porcentaje que se elige no se cambia cada año a capricho."
  ],
  [
   "El tope de los automóviles",
   "Para los coches de turismo, el artículo 36, fracción II, solo deja deducir la inversión hasta 175.000 pesos, o hasta 250.000 si el auto es eléctrico o híbrido (eléctrico con motor de combustión o de hidrógeno). Si el coche costó más, la deducción anual se calcula sobre el tope: 175.000 × 25 % = 43.750 pesos al año, y lo que pase de esa cifra no se deduce nunca. El tope no aplica a quien se dedica a alquilar coches, y la reforma de la LISR publicada el 13 de noviembre de 2026 no lo cambia. Para los coches arrendados el límite es otro: 200 pesos diarios de renta deducible (285 si es eléctrico)."
  ],
  [
   "Primer año, último año y actualización",
   "Según el artículo 31, la deducción empieza en el ejercicio en que se empieza a usar el bien o en el siguiente. Si empiezas a usarlo en medio del año, ese año solo se deducen los meses completos de uso: por ejemplo, 9 de 12 si lo usas desde abril. Lo mismo pasa en el año en que se termina de deducir. El monto original de la inversión incluye el precio, los impuestos pagados que no se recuperan, los fletes, la instalación y los seguros, pero no el IVA acreditable. Además, la deducción de cada año se puede actualizar con el factor del INPC desde el mes de adquisición hasta el último mes de la primera mitad del periodo de uso de ese año: la calculadora te deja escribir ese factor si ya lo tienes. Si el bien deja de servir, se deduce de golpe lo que falte y se deja un peso en la contabilidad."
  ],
  [
   "Ejemplo práctico",
   "Compras un auto de gasolina de 300.000 pesos sin IVA y empiezas a usarlo en abril, así que el primer año lo usas 9 meses completos. La base deducible es el tope de 175.000 pesos y el porcentaje, el 25 %: 43.750 pesos al año. El primer año deduces 43.750 × 9 ÷ 12 = 32.812,50; del segundo al cuarto, 43.750 cada año; y en el quinto, los 10.937,50 que faltan. En total deduces 175.000 pesos en cinco ejercicios; los 125.000 que pasan del tope no se deducen."
  ]
 ],
 "faq": [
  [
   "¿Cuánto se deprecia un auto al año fiscalmente?",
   "El 25 % anual, con un tope de inversión de 175.000 pesos (250.000 si es eléctrico o híbrido). Como máximo, 43.750 pesos al año, o 62.500 en un eléctrico."
  ],
  [
   "¿Qué porcentaje de depreciación tiene un equipo de cómputo?",
   "El 30 % anual para computadoras personales de escritorio y portátiles, servidores, impresoras y lectores ópticos (LISR art. 34, fr. VII). Se termina de deducir en algo más de tres años."
  ],
  [
   "¿La depreciación se calcula con IVA?",
   "No. El IVA que puedes acreditar no forma parte del monto original de la inversión. Sí entran los fletes, la instalación, los seguros y los impuestos que no recuperas."
  ],
  [
   "¿Qué pasa si compro el activo a mitad de año?",
   "Ese año solo deduces la parte de los meses completos en que lo usaste. Si empiezas a usarlo en octubre, deduces 3 de 12 meses de la deducción anual."
  ],
  [
   "¿Cuál es la diferencia entre depreciación contable y fiscal?",
   "La contable sigue la vida útil que estima la empresa con las normas de información financiera; la fiscal usa los porcentajes máximos de la Ley del ISR y es la que cuenta para el impuesto."
  ]
 ],
 "fuentes": [
  [
   "Ley del Impuesto sobre la Renta, artículos 31 a 36 (Cámara de Diputados, última reforma DOF 13/11/2026)",
   "https://www.diputados.gob.mx/LeyesBiblio/pdf/LISR.pdf"
  ],
  [
   "Reforma de la LISR publicada en el DOF el 13/11/2026 (Cámara de Diputados)",
   "https://www.diputados.gob.mx/LeyesBiblio/ref/lisr/LISR_ref09_13nov26.pdf"
  ]
 ],
 "vigente": "diciembre de 2026"
}
PAGE*/
{id:'depreciacion-mexico',name:'Depreciación fiscal (México)',desc:'Calcula la deducción anual de un activo fijo con los porcentajes de la LISR, el tope de los autos y los meses del primer año.',
 f:[['m','Monto original de la inversión sin IVA',300000,'$','Precio más fletes, instalación y seguros, sin el IVA que acreditas.'],['t','Tipo de bien (1 auto, 2 auto eléctrico o híbrido, 3 cómputo, 4 mobiliario de oficina, 5 construcción, 6 camión o remolque, 7 maquinaria en general, 8 dados y moldes)',1,'','Los porcentajes son los máximos de los artículos 34 y 35 de la LISR.'],['pc','Otro porcentaje anual (opcional)',0,'%','Si tu bien tiene otro porcentaje de la ley o eliges uno menor. 0 para usar el del tipo de bien.'],['mu','Meses completos de uso en el primer año',9,'meses','De 1 a 12. Si empiezas a usarlo en abril, son 9.'],['a','Año en que empiezas a deducir',2026,'','Para fechar la tabla.'],['fa','Factor de actualización (opcional)',1,'','Del INPC, si quieres la deducción actualizada. Déjalo en 1 si no lo tienes.']],
 run(v){const num=x=>Number.isFinite(x)?x:0;
  const M=Math.max(0,num(v.m)),t=Math.min(8,Math.max(1,Math.round(num(v.t)||1))),mu=Math.min(12,Math.max(1,Math.round(num(v.mu)||12))),a0=Math.min(2100,Math.max(1990,Math.round(num(v.a)||2026))),fa=num(v.fa)>0?num(v.fa):1;
  const PCT=[0,25,25,30,10,5,25,10,35],NOM=['','automóvil','automóvil eléctrico o híbrido','equipo de cómputo','mobiliario y equipo de oficina','construcción','camión, autobús o remolque','maquinaria y equipo (otras actividades)','dados, troqueles y moldes'];
  const pc=(num(v.pc)>0?Math.min(100,num(v.pc)):PCT[t])/100;
  const tope=t===1?175000:t===2?250000:Infinity,B=Math.min(M,tope),an=B*pc;
  const rows=[],L=[],A=[],Bc=[];let acum=0,k=0,y1=an*mu/12;
  while(acum<B-0.005&&k<200){const d=Math.min(k===0?y1:an,B-acum);acum+=d;rows.push([String(a0+k),d,d*fa,acum,B-acum]);L.push(String(a0+k));A.push(acum-d);Bc.push(d);k++}
  const n2=x=>new Intl.NumberFormat('es-ES',{maximumFractionDigits:2}).format(x);
  let nota=`${NOM[t].charAt(0).toUpperCase()+NOM[t].slice(1)}: ${n2(pc*100)} % anual${num(v.pc)>0?' (porcentaje que escribiste)':' (LISR arts. 34 y 35)'}. `;
  if(M>tope)nota+=`La inversión pasa del tope del artículo 36 (${fm2(tope)}): ${fm2(M-tope)} no se deducen nunca. `;
  nota+=`Primer año: ${mu} de 12 meses (art. 31). `;
  if(fa!==1)nota+=`La columna de deducción actualizada multiplica cada año por el factor ${n2(fa)}; en la práctica el factor cambia cada año con el INPC. `;
  nota+='No incluye la deducción inmediata de inversiones ni estímulos especiales.';
  return{big:fm2(an),bigl:'Deducción fiscal por año completo',
   stats:[['Monto original de la inversión',fm2(M)],['Base deducible',fm2(B)],['Porcentaje anual',`${n2(pc*100)} %`],[`Primer año (${mu} meses)`,fm2(y1)],['Años para deducirlo todo',`${k} ejercicios`],['Total deducible',fm2(B)],['No deducible por el tope',fm2(Math.max(0,M-B))],['Deducción del primer año actualizada',fm2(y1*fa)]],
   chart:{L,A,B:Bc,an:'Ya deducido',bn:'Deducción del año'},
   head:['Ejercicio','Deducción','Deducción actualizada','Deducido acumulado','Pendiente'],rows,
   note:nota}}}
