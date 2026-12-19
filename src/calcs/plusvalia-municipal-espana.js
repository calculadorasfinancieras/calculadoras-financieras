/*PAGE
{
 "pais": "es",
 "tema": "plusvalia-municipal",
 "busqueda": "calculadora plusvalia municipal",
 "title": "Calculadora plusvalía municipal {año}: método real y objetivo",
 "desc": "Calcula la plusvalía municipal al vender o heredar un piso con los coeficientes vigentes desde el 1 de diciembre de 2026. Compara los dos métodos. Gratis.",
 "h1": "Calculadora de plusvalía municipal",
 "intro": "La plusvalía municipal se calcula de dos formas y pagas la más baja: valor catastral del suelo por un coeficiente según los años, o la parte de tu ganancia real que corresponde al suelo. Con un suelo de 40.000 € y 10 años, son 2640 € como máximo. Los coeficientes cambiaron el 1 de diciembre de 2026 y esta calculadora ya usa los nuevos.",
 "art": [
  [
   "¿Cómo se calcula la plusvalía municipal?",
   "Método objetivo: valor catastral del suelo × coeficiente de los años completos que has tenido la vivienda. Método real: (precio de venta − precio de compra) × porcentaje que supone el suelo en el valor catastral total. Sobre la base menor se aplica el tipo de tu ayuntamiento, que no puede pasar del 30 %. El método real no se aplica solo: tienes que pedirlo y aportar las escrituras de compra y de venta."
  ],
  [
   "Coeficientes vigentes desde el 1 de diciembre de 2026",
   "Los fija el artículo 10 del Real Decreto-ley 29/2026 y son máximos. Menos de un año: 0,17. Un año y dos: 0,16. Tres y cuatro: 0,17. Cinco: 0,19. Seis: 0,21. Siete: 0,23. Ocho: 0,24. Nueve: 0,25. Diez: 0,22. Once: 0,18. Doce: 0,14. Trece: 0,12. De 14 a 17: 0,11. Dieciocho: 0,13. Diecinueve: 0,20. Veinte o más: 0,30. Tu ayuntamiento puede tener aprobados otros más bajos: mira la ordenanza antes de dar el resultado por bueno."
  ],
  [
   "Vender con pérdidas: no se paga",
   "Si vendes por lo mismo o por menos de lo que te costó, no hay incremento de valor y no estás sujeto al impuesto, pero debes declarar la venta al ayuntamiento y aportar los títulos. En la comparación no cuentan los gastos ni los impuestos de la compra: solo los precios de las escrituras, o el valor comprobado por la Administración si es mayor."
  ],
  [
   "Si heredas o te donan el piso",
   "Paga quien recibe el inmueble, y como valor de partida se toma el declarado en el Impuesto sobre Sucesiones y Donaciones. En las herencias el ayuntamiento puede bonificar hasta el 95 % de la cuota a descendientes, cónyuge y ascendientes; la calculadora no la resta, porque cada municipio decide. En una venta paga el vendedor."
  ],
  [
   "Dónde encontrar tus datos",
   "El valor catastral del suelo y el de la construcción vienen separados en el recibo del IBI. Los precios están en las escrituras. El tipo de gravamen y los coeficientes propios están en la ordenanza fiscal de tu ayuntamiento, en su web. Navarra y el País Vasco tienen normas forales propias, así que allí este cálculo no sirve."
  ],
  [
   "Ejemplo práctico",
   "Compraste un piso por 150.000 € y lo vendes por 200.000 € diez años después. El valor catastral es de 100.000 €, de los que 40.000 son suelo. Método objetivo: 40.000 × 0,22 = 8800 € de base. Método real: 50.000 € de ganancia × 40 % = 20.000 €. Conviene el objetivo: con un tipo del 30 % pagas 2640 €. Si lo vendieras por 165.000 €, la base real sería de 6000 € y la cuota bajaría a 1800 €."
  ]
 ],
 "faq": [
  [
   "¿Cuándo hay que pagar la plusvalía municipal?",
   "En una venta o donación tienes 30 días hábiles desde la transmisión para declararla. En una herencia, seis meses desde el fallecimiento, que se pueden ampliar hasta un año si lo pides."
  ],
  [
   "¿Qué pasa si he tenido la vivienda menos de un año?",
   "El coeficiente de 0,17 se prorratea por meses completos. Con seis meses y un suelo de 40.000 €, la base es de 3400 € y la cuota máxima, de 1020 €."
  ],
  [
   "¿Y si la tengo desde hace más de 20 años?",
   "Se aplica el coeficiente de 20 años o más, 0,30, aunque hayan pasado 30 o 40."
  ],
  [
   "¿Es lo mismo que la ganancia patrimonial del IRPF?",
   "No. Son dos impuestos: la plusvalía va al ayuntamiento y la ganancia patrimonial, a la declaración de la renta. La plusvalía que pagas como vendedor se resta del valor de venta en el IRPF."
  ],
  [
   "¿Se paga plusvalía en una dación en pago?",
   "No, si entregas tu vivienda habitual para cancelar la hipoteca y no tienes otros bienes con los que pagar la deuda."
  ]
 ],
 "fuentes": [
  [
   "Real Decreto-ley 29/2026, artículo 10: coeficientes desde el 1 de diciembre de 2026 (BOE)",
   "https://www.boe.es/buscar/act.php?id=BOE-A-2026-20823"
  ],
  [
   "Ley Reguladora de las Haciendas Locales, artículos 104 a 110 (BOE)",
   "https://www.boe.es/buscar/act.php?id=BOE-A-2004-4214"
  ],
  [
   "Real Decreto-ley 26/2021: método objetivo, método real y supuestos sin incremento (BOE)",
   "https://www.boe.es/buscar/pdf/2021/BOE-A-2021-18276-consolidado.pdf"
  ]
 ],
 "vigente": "diciembre de 2026"
}
PAGE*/
{id:'plusvalia-municipal-espana',name:'Plusvalía municipal (España)',desc:'Cuánto pagas al ayuntamiento al vender, heredar o donar un inmueble: método objetivo y real comparados.',
 f:[['vs','Valor catastral del suelo',40000,'$','Viene en el recibo del IBI, separado del de la construcción.'],['vt','Valor catastral total',100000,'$','Suelo más construcción, también en el recibo del IBI.'],['pc','Precio de compra',150000,'$','El de la escritura, sin gastos ni impuestos. Si lo heredaste, el valor declarado en Sucesiones.'],['pv','Precio de venta',200000,'$','El de la escritura de venta, o el valor declarado si es herencia o donación.'],['n','Años completos que lo has tenido',10,'años','Solo años enteros: 10 años y 11 meses son 10. Pon 0 si es menos de un año.'],['m','Meses, si es menos de un año',6,'meses','Solo cuenta cuando has puesto 0 años.'],['t','Tipo de tu ayuntamiento',30,'%','Está en la ordenanza fiscal. El máximo legal es el 30 %.']],
 run(v){const K=[.17,.16,.16,.17,.17,.19,.21,.23,.24,.25,.22,.18,.14,.12,.11,.11,.11,.11,.13,.2,.3],vt=Math.max(0,v.vt),vs=Math.max(0,v.vs),q=vt>0?Math.min(1,vs/vt):1,n=Math.max(0,Math.floor(v.n)),ms=Math.min(11,Math.max(0,Math.floor(v.m))),t=Math.min(30,Math.max(0,v.t))/100;
  const j=Math.min(20,n),k=n<1?K[0]*ms/12:K[j],bo=vs*k,g=Math.max(0,v.pv)-Math.max(0,v.pc),br=Math.max(0,g*q),b=Math.min(bo,br),cu=b*t,N=x=>String(Math.round(x*10000)/10000).replace('.',',');
  const L=[],A=[],B=[],rows=[];K.forEach((c,y)=>{const o=vs*c*t,p=Math.min(o,br*t);L.push(y);A.push(p);B.push(o-p);rows.push([(y===j?'▶ ':'')+(y===0?'Menos de 1 año (12 meses)':y===20?'20 o más':y===1?'1 año':`${y} años`),N(c),fm2(vs*c),fm2(o),fm2(p)])});
  return{big:fm2(cu),bigl:g<=0?'No hay incremento de valor: no se paga, pero hay que declararlo':'Plusvalía municipal que pagarías',
   stats:[['Método más barato para ti',g<=0?'Sin incremento':bo<=br?'Objetivo':'Real'],['Cuota con el método objetivo',fm2(bo*t)],['Cuota con el método real',fm2(br*t)],['Coeficiente aplicado',N(k)],['Parte del suelo en el valor catastral',pc(q)],['Ganancia de la venta',fm2(g)],['Te ahorras eligiendo bien',fm2(Math.abs(bo-br)*t)]],
   chart:{L,A,B,an:'Cuota que pagarías',bn:'Ahorro por el método real'},head:['Años completos','Coeficiente','Base objetiva','Cuota objetiva','Cuota más baja'],rows,
   note:'Coeficientes máximos del artículo 107.4 de la Ley de Haciendas Locales, vigentes para transmisiones desde el 1 de diciembre de 2026 (Real Decreto-ley 29/2026). Tu ayuntamiento puede tener coeficientes más bajos, reducciones o bonificaciones por herencia. No vale para Navarra ni el País Vasco.'}}}
