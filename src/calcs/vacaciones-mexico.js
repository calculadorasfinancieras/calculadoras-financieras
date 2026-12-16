/*PAGE
{
 "pais": "mx",
 "tema": "vacaciones",
 "busqueda": "calcular prima vacacional",
 "title": "Calculadora de vacaciones y prima vacacional México {año}",
 "desc": "Cuántos días de vacaciones te tocan en México según tu antigüedad (tabla de 2023, 12 días el primer año) y cuánto es tu prima vacacional del 25 %.",
 "h1": "Calculadora de vacaciones y prima vacacional (México)",
 "intro": "Escribe tu sueldo y los años que llevas en la empresa: verás cuántos días de vacaciones te corresponden este año, cuánto vale tu prima vacacional y cómo crecen los días con la antigüedad.",
 "art": [
  [
   "¿Cuántos días de vacaciones me tocan?",
   "Desde la reforma de enero de 2023, conocida como «vacaciones dignas», el artículo 76 de la Ley Federal del Trabajo da 12 días de vacaciones pagadas al cumplir el primer año de servicio. Suben 2 días por cada año hasta llegar a 20 días en el quinto año. A partir del sexto año se suman 2 días por cada cinco años de servicio: 22 días del sexto al décimo año, 24 del undécimo al decimoquinto, 26 del decimosexto al vigésimo, y así sucesivamente."
  ],
  [
   "¿Cómo se toman las vacaciones?",
   "El artículo 78 establece que el trabajador debe disfrutar al menos 12 días continuos; el resto se puede repartir como acuerden trabajador y patrón. Las vacaciones deben concederse dentro de los seis meses siguientes al cumplimiento del año de servicio. No se pueden cambiar por dinero mientras sigue la relación laboral (artículo 79): solo se pagan en efectivo las pendientes y las proporcionales al terminar el contrato."
  ],
  [
   "¿Qué es la prima vacacional y cómo se calcula?",
   "Es un pago adicional de al menos el 25 % del salario que corresponde a los días de vacaciones (artículo 80). Se calcula así: salario diario × días de vacaciones × 25 %. Muchas empresas dan una prima mayor por contrato o convenio; en ese caso cambia el porcentaje en la calculadora."
  ],
  [
   "¿Qué pasa con las vacaciones si renuncio o me despiden?",
   "Al terminar la relación laboral te deben pagar las vacaciones que no hayas disfrutado y la parte proporcional del año en curso, más su prima vacacional. Estos importes forman parte del finiquito, que se paga sea cual sea el motivo de la salida. La calculadora de finiquito hace ese cálculo con los días trabajados desde tu último aniversario."
  ],
  [
   "Ejemplo práctico",
   "Con un sueldo de 15.000 pesos al mes (salario diario de 500 pesos) y 3 años cumplidos en la empresa, te corresponden 16 días de vacaciones. El salario de esos días es de 8000 pesos y la prima vacacional del 25 %, 2000 pesos. Al cumplir 6 años tendrás 22 días y una prima de 2750 pesos."
  ]
 ],
 "faq": [
  [
   "¿Cuántos días de vacaciones tengo el primer año?",
   "12 días, desde la reforma de 2023."
  ],
  [
   "¿Cuántos días de vacaciones tengo con 5 años?",
   "20 días."
  ],
  [
   "¿Cuánto es la prima vacacional?",
   "Al menos el 25 % del salario de los días de vacaciones."
  ],
  [
   "¿Cómo se calcula la prima vacacional en 2026?",
   "Se multiplica el salario diario por los días de vacaciones que te tocan y por el 25 % como mínimo. Con 500 pesos diarios y 3 años de antigüedad (16 días), el salario de las vacaciones es de 8000 pesos y la prima vacacional, de 2000 pesos."
  ],
  [
   "¿Me pueden pagar las vacaciones en lugar de disfrutarlas?",
   "No mientras sigas trabajando; solo se pagan al terminar la relación laboral."
  ],
  [
   "¿Los días de vacaciones son hábiles o naturales?",
   "La ley habla de días laborables, así que no se cuentan los días de descanso ni los festivos."
  ]
 ],
 "fuentes": [
  [
   "Ley Federal del Trabajo, artículos 76 a 81 (Cámara de Diputados)",
   "https://www.diputados.gob.mx/LeyesBiblio/pdf/LFT.pdf"
  ]
 ],
 "vigente": "diciembre de 2026"
}
PAGE*/
{id:'vacaciones-mexico',name:'Vacaciones y prima vacacional (México)',desc:'Cuántos días de vacaciones te tocan según tu antigüedad (tabla de 2023) y cuánto es tu prima vacacional.',
 f:[['s','Sueldo mensual',15000,'$'],['a','Años de servicio cumplidos',3,'años'],['pv','Prima vacacional',25,'%']],
 run(v){const sd=Math.max(0,v.s)/30,a=Math.max(1,Math.floor(v.a)),pv=Math.max(0,v.pv)/100;
  const vac=y=>y<=5?12+2*(y-1):20+2*Math.floor((y-1)/5),dias=vac(a),pago=sd*dias,prima=pago*pv;
  const rows=[[1,'1'],[2,'2'],[3,'3'],[4,'4'],[5,'5'],[6,'6 a 10'],[11,'11 a 15'],[16,'16 a 20'],[21,'21 a 25'],[26,'26 a 30'],[31,'31 a 35']].map(([y,l])=>[l,`${vac(y)} días`,sd*vac(y),sd*vac(y)*pv]);
  const L=[],A=[],B=[];for(let y=1;y<=Math.max(10,Math.min(35,a+5));y++){L.push(y);A.push(sd*vac(y));B.push(sd*vac(y)*pv)}
  return{big:`${dias} días`,bigl:'Días de vacaciones de este año',
   stats:[['Prima vacacional',fm2(prima)],['Salario de tus días de vacaciones',fm2(pago)],['Salario diario',fm2(sd)]],
   chart:{L,A,B,an:'Salario de las vacaciones',bn:'Prima vacacional'},
   head:['Años cumplidos','Vacaciones','Salario de esos días','Prima vacacional'],rows,
   note:'Días según el artículo 76 de la LFT (reforma de 2023): 12 días el primer año, +2 por año hasta 20 en el quinto y +2 cada cinco años después. Prima vacacional mínima del 25 % (art. 80). Salario diario = sueldo mensual ÷ 30.'}}}
