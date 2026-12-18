/*PAGE
{
 "pais": "mx",
 "tema": "liquidacion",
 "busqueda": "calculadora liquidacion",
 "title": "Calculadora de liquidación por despido México {año}",
 "desc": "Calcula tu liquidación por despido injustificado en México: 3 meses de salario, prima de antigüedad, 20 días por año y partes proporcionales según la LFT.",
 "h1": "Calculadora de liquidación por despido (México)",
 "intro": "Escribe tu sueldo y tu antigüedad: verás la liquidación que corresponde por un despido injustificado, con la indemnización de tres meses, la prima de antigüedad y las prestaciones proporcionales. También verás cuánto suman los 20 días por año en los casos en que proceden.",
 "art": [
  [
   "¿Qué incluye la liquidación por despido injustificado?",
   "Según el artículo 48 de la Ley Federal del Trabajo, el trabajador despedido sin causa puede pedir la reinstalación o una indemnización de tres meses de salario (la llamada indemnización constitucional). Además le corresponde la prima de antigüedad de 12 días de salario por año de servicio (artículo 162), que en caso de despido se paga sin importar la antigüedad, y las prestaciones devengadas: aguinaldo, vacaciones y prima vacacional proporcionales, igual que en un finiquito."
  ],
  [
   "¿Cuándo se pagan los 20 días por año?",
   "El artículo 50 de la LFT añade 20 días de salario por cada año de servicio cuando el patrón se niega a reinstalar al trabajador en los casos del artículo 49 (por ejemplo, trabajadores de confianza o con menos de un año de antigüedad) y cuando el trabajador rescinde la relación por causas imputables al patrón (artículo 52). En un despido injustificado en que el trabajador elige la indemnización, la práctica de los tribunales suele limitarse a los tres meses. Por eso la calculadora los muestra aparte: consulta tu caso concreto."
  ],
  [
   "¿Qué salario se usa?",
   "La indemnización de tres meses y los 20 días por año se calculan con el salario integrado del artículo 89: el salario diario más la parte proporcional de prestaciones como el aguinaldo y la prima vacacional. La calculadora usa las prestaciones mínimas de ley; si tu empresa da más, tu salario integrado será mayor. La prima de antigüedad tiene un tope: el salario para calcularla no puede ser mayor que el doble del salario mínimo (artículos 485 y 486). En 2026 ese tope es de 630,08 pesos diarios en la zona general y de 881,74 en la Zona Libre de la Frontera Norte; desde el 1 de enero de 2027 sube a 696,24 y 925,82, con el nuevo salario mínimo."
  ],
  [
   "¿Y los salarios vencidos?",
   "Si el caso llega a juicio y el patrón no prueba la causa del despido, debe pagar además los salarios vencidos desde el despido, con un máximo de 12 meses, e intereses del 2 % mensual sobre 15 meses de salario si el juicio se alarga (artículo 48). Como dependen de la duración del juicio, no se incluyen en la calculadora."
  ],
  [
   "Ejemplo práctico",
   "Con un sueldo de 15.000 pesos al mes y 5 años de servicio, el salario diario es de 500 pesos y el integrado, de 528,08 (con 22 días de vacaciones del sexto año). La liquidación es de 88.212,33 pesos: 47.527,40 de indemnización de tres meses, 30.000 de prima de antigüedad, 6164,38 de aguinaldo proporcional (300 días), 3616,44 de vacaciones proporcionales (120 días) y 904,11 de prima vacacional. Si además procedieran los 20 días por año, se sumarían 52.808,22 pesos, hasta 141.020,55."
  ]
 ],
 "faq": [
  [
   "¿Cuánto me corresponde si me despiden sin causa?",
   "Tres meses de salario integrado, 12 días por año de prima de antigüedad y las partes proporcionales de aguinaldo, vacaciones y prima vacacional."
  ],
  [
   "¿Me corresponde prima de antigüedad si tengo menos de 15 años?",
   "Sí, si te despiden. El requisito de 15 años solo se aplica cuando renuncias."
  ],
  [
   "¿Cuál es el tope de la prima de antigüedad en 2026 y en 2027?",
   "El doble del salario mínimo. En 2026, 630,08 pesos diarios en la zona general y 881,74 en la Zona Libre de la Frontera Norte; en 2027, 696,24 y 925,82."
  ],
  [
   "¿La liquidación paga ISR?",
   "Las indemnizaciones por despido están exentas hasta 90 UMA por año de servicio; lo que excede se grava. La calculadora muestra importes brutos."
  ],
  [
   "¿Dónde reclamo si no me pagan?",
   "Primero en el Centro de Conciliación (federal o de tu estado). La PROFEDET da asesoría y representación gratuita."
  ]
 ],
 "fuentes": [
  [
   "Salario mínimo 2027: 348,12 pesos el general y 462,91 en la frontera (Presidencia de la República)",
   "https://www.gob.mx/presidencia/prensa/salario-minimo-acumula-alza-historica-de-173-en-terminos-reales-en-2027-sera-de-348-12-pesos-el-general-y-462-91-en-frontera-presidenta"
  ],
  [
   "Ley Federal del Trabajo, artículos 48 a 50, 76, 80, 87, 89, 162, 485 y 486 (Cámara de Diputados)",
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
{id:'liquidacion-mexico',name:'Liquidación por despido (México)',desc:'Liquidación por despido injustificado: 3 meses de salario, prima de antigüedad, 20 días por año y partes proporcionales.',
 f:[['s','Sueldo mensual',15000,'$'],['a','Años de servicio',5,'años'],['dv','Días desde tu último aniversario en la empresa',120,'días'],['da','Días trabajados este año (desde el 1 de enero)',300,'días']],
 run(v){const sd=Math.max(0,v.s)/30,a=Math.max(0,v.a),dv=Math.min(365,Math.max(0,v.dv)),da=Math.min(365,Math.max(0,v.da));
  const vac=y=>y<=5?12+2*(y-1):20+2*Math.floor((y-1)/5),dvac=vac(Math.floor(a)+1),sdi=sd*(1+(15+dvac*0.25)/365);
  const tres=90*sdi,pa=12*Math.min(sd,(new Date().getFullYear()>=2027?696.24:630.08))*a,veinte=20*sdi*a,ag=sd*15*da/365,va=sd*dvac*dv/365,pr=va*0.25,base=tres+pa+ag+va+pr;
  const rows=[['3 meses de salario (art. 48)','90 días integrados',tres],['Prima de antigüedad (art. 162)','12 días por año',pa],['Aguinaldo proporcional','15 × '+Math.round(da)+'/365 días',ag],['Vacaciones proporcionales',dvac+' × '+Math.round(dv)+'/365 días',va],['Prima vacacional','25 %',pr],['20 días por año (art. 50)','Si procede',veinte]];
  const L=[],A=[],B=[];const top=Math.max(1,Math.min(40,Math.ceil(a)));for(let y=1;y<=top;y++){L.push(y);A.push(90*sdi+12*Math.min(sd,(new Date().getFullYear()>=2027?696.24:630.08))*y);B.push(20*sdi*y)}
  return{big:fm2(base),bigl:'Liquidación bruta estimada (sin 20 días por año)',
   stats:[['Con 20 días por año, si proceden',fm2(base+veinte)],['Salario diario',fm2(sd)],['Salario diario integrado',fm2(sdi)]],
   chart:{L,A,B,an:'3 meses + prima de antigüedad',bn:'20 días por año'},
   head:['Concepto','Cálculo','Importe'],rows,
   note:'Salario integrado con las prestaciones mínimas de ley (aguinaldo de 15 días y prima vacacional del 25 %). Tope de la prima de antigüedad: doble del salario mínimo general (630,08 al día en 2026 y 696,24 en 2027). No incluye salarios vencidos ni intereses de un juicio. Importes brutos.'}}}
