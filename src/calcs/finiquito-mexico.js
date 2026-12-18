/*PAGE
{
 "pais": "mx",
 "tema": "finiquito",
 "busqueda": "calculadora finiquito",
 "title": "Calculadora de finiquito México {año}: renuncia voluntaria",
 "desc": "Calcula tu finiquito por renuncia en México: sueldo pendiente, aguinaldo y vacaciones proporcionales y prima vacacional según la Ley Federal del Trabajo.",
 "h1": "Calculadora de finiquito (México)",
 "intro": "Escribe tu sueldo, tu antigüedad y los días trabajados: verás el finiquito que te corresponde al renunciar, concepto por concepto. Las vacaciones se calculan con la tabla de la reforma de 2023 (12 días el primer año).",
 "art": [
  [
   "¿Qué incluye el finiquito?",
   "El finiquito es el pago de lo que la empresa te debe al terminar la relación laboral, sea cual sea el motivo: los días de sueldo trabajados y no pagados, la parte proporcional del aguinaldo del año (artículo 87 de la Ley Federal del Trabajo), las vacaciones proporcionales al tiempo trabajado desde tu último aniversario (artículos 76 y 79), la prima vacacional de al menos el 25 % sobre esas vacaciones (artículo 80) y las vacaciones de años anteriores que no hayas disfrutado. Si renuncias con 15 años de servicio o más, también te corresponde la prima de antigüedad de 12 días de salario por año (artículo 162)."
  ],
  [
   "¿Cuántos días de vacaciones me corresponden?",
   "Desde 2023, el artículo 76 de la LFT da 12 días de vacaciones al cumplir el primer año, que suben 2 días por año hasta llegar a 20 en el quinto. A partir del sexto año se suman 2 días por cada cinco años de servicio: 22 días del sexto al décimo año, 24 del undécimo al decimoquinto, y así sucesivamente. Al renunciar se paga la parte proporcional de los días del año de servicio en curso."
  ],
  [
   "¿Finiquito o liquidación?",
   "El finiquito se paga siempre que termina la relación de trabajo. La liquidación es la indemnización adicional que corresponde cuando el despido es injustificado: tres meses de salario, prima de antigüedad y, en ciertos casos, 20 días por año. Si renuncias voluntariamente, solo te corresponde el finiquito (y la prima de antigüedad si tienes 15 años o más). Si te despidieron sin causa, usa la calculadora de liquidación."
  ],
  [
   "¿Cuándo deben pagarme el finiquito?",
   "La ley no fija un plazo exacto, pero lo habitual es pagarlo al terminar la relación laboral, contra la firma de un recibo. Antes de firmar, revisa que cada concepto esté bien calculado. Si la empresa no paga, puedes pedir asesoría gratuita a la Procuraduría Federal de la Defensa del Trabajo (PROFEDET) e iniciar la conciliación ante el Centro Federal de Conciliación y Registro Laboral o el centro de tu estado."
  ],
  [
   "Ejemplo práctico",
   "Con un sueldo de 15.000 pesos al mes (salario diario de 500 pesos), 2 años cumplidos, 120 días desde el último aniversario, 300 días trabajados en el año y 10 días de sueldo pendientes, el finiquito bruto es de 14.452,05 pesos: 5000 de sueldo pendiente, 6164,38 de aguinaldo proporcional, 2630,14 de vacaciones proporcionales (16 días por año en el tercer año) y 657,53 de prima vacacional."
  ]
 ],
 "faq": [
  [
   "¿Cómo se calcula el aguinaldo proporcional en el finiquito?",
   "Salario diario × 15 días × días trabajados en el año ÷ 365."
  ],
  [
   "¿Me pagan prima de antigüedad si renuncio?",
   "Solo si tienes 15 años de servicio o más (artículo 162 de la LFT)."
  ],
  [
   "¿Me pueden pagar las vacaciones en lugar de disfrutarlas?",
   "Mientras sigues trabajando, no: la ley prohíbe cambiarlas por dinero. Al terminar la relación laboral sí se pagan las pendientes y las proporcionales."
  ],
  [
   "¿El finiquito paga ISR?",
   "Sí, en parte. El aguinaldo y la prima vacacional tienen una parte exenta y el resto se grava como sueldo. La calculadora muestra importes brutos."
  ],
  [
   "¿Cuál es el salario diario para el finiquito?",
   "El sueldo mensual entre 30, más las prestaciones que recibas en efectivo de forma regular."
  ]
 ],
 "fuentes": [
  [
   "Salario mínimo 2027: 348,12 pesos el general y 462,91 en la frontera (Presidencia de la República)",
   "https://www.gob.mx/presidencia/prensa/salario-minimo-acumula-alza-historica-de-173-en-terminos-reales-en-2027-sera-de-348-12-pesos-el-general-y-462-91-en-frontera-presidenta"
  ],
  [
   "Ley Federal del Trabajo, artículos 76, 79, 80, 87 y 162 (Cámara de Diputados)",
   "https://www.diputados.gob.mx/LeyesBiblio/pdf/LFT.pdf"
  ],
  [
   "Salarios mínimos 2026, resolución de la CONASAMI (DOF)",
   "https://dof.gob.mx/nota_detalle_popup.php?codigo=5775534"
  ]
 ],
 "vigente": "diciembre de 2026"
}
PAGE*/
{id:'finiquito-mexico',name:'Finiquito (México)',desc:'Finiquito por renuncia: sueldo pendiente, aguinaldo y vacaciones proporcionales y prima vacacional según la LFT.',
 f:[['s','Sueldo mensual',15000,'$','Bruto mensual, antes de impuestos.'],['an','Años de servicio cumplidos',2,'años'],['dv','Días desde tu último aniversario en la empresa',120,'días'],['da','Días trabajados este año (desde el 1 de enero)',300,'días'],['dp','Días de sueldo pendientes de pago',10,'días'],['pv','Prima vacacional',25,'%']],
 run(v){const sd=Math.max(0,v.s)/30,an=Math.max(0,Math.floor(v.an)),dv=Math.min(365,Math.max(0,v.dv)),da=Math.min(365,Math.max(0,v.da)),dp=Math.max(0,v.dp),pv=Math.max(0,v.pv)/100;
  const vac=y=>y<=5?12+2*(y-1):20+2*Math.floor((y-1)/5),dvac=vac(an+1);
  const sp=sd*dp,ag=sd*15*da/365,va=sd*dvac*dv/365,pr=va*pv,pa=an>=15?12*Math.min(sd,(new Date().getFullYear()>=2027?696.24:630.08))*(an+dv/365):0,tot=sp+ag+va+pr+pa;
  const rows=[['Sueldo pendiente',`${Math.round(dp)} días`,sp],['Aguinaldo proporcional','15 × '+Math.round(da)+'/365 días',ag],['Vacaciones proporcionales',dvac+' × '+Math.round(dv)+'/365 días',va],['Prima vacacional',pc(pv,0),pr],['Prima de antigüedad',an>=15?'12 días por año':'Desde 15 años',pa]];
  const L=[],A=[],B=[];for(let mth=1;mth<=12;mth++){const d=Math.round(365*mth/12);L.push(mth);A.push(sd*15*d/365);B.push(sd*dvac*d/365*(1+pv))}
  return{big:fm2(tot),bigl:'Finiquito bruto estimado',
   stats:[['Salario diario',fm2(sd)],['Días de vacaciones de tu año en curso',`${dvac} días`],['Aguinaldo + vacaciones + prima',fm2(ag+va+pr)]],
   chart:{L,A,B,an:'Aguinaldo proporcional',bn:'Vacaciones y prima vacacional'},
   head:['Concepto','Cálculo','Importe'],rows,
   note:'Salario diario = sueldo mensual ÷ 30. Vacaciones según el artículo 76 de la LFT (12 días el primer año, +2 por año hasta 20 y +2 cada cinco años después). Si tienes vacaciones de años anteriores sin disfrutar, súmalas aparte. La gráfica muestra aguinaldo y vacaciones según los meses trabajados. Importes brutos antes de ISR.'}}}
