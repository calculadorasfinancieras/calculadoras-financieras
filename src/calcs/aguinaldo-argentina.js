/*PAGE
{
 "pais": "ar",
 "tema": "aguinaldo",
 "busqueda": "calcular aguinaldo",
 "title": "Calculadora de aguinaldo {año}: medio SAC (Argentina)",
 "desc": "Calculá tu medio aguinaldo (SAC) de junio o diciembre: 50 % del mejor sueldo del semestre, completo o proporcional, con los aportes descontados.",
 "h1": "Calculadora de aguinaldo / SAC (Argentina)",
 "intro": "Escribí tu mejor sueldo bruto del semestre y los días que trabajaste: vas a ver cuánto medio aguinaldo te corresponde, completo o proporcional, y una estimación del neto después de los aportes.",
 "art": [
  [
   "¿Cómo se calcula el aguinaldo?",
   "El Sueldo Anual Complementario (SAC) se paga en dos cuotas. Según el artículo 122 de la Ley de Contrato de Trabajo, cada cuota es el 50 % de la mayor remuneración mensual devengada por todo concepto en el semestre: de enero a junio para la primera y de julio a diciembre para la segunda. Por eso no se toma el promedio, sino el mejor mes, incluidas horas extra, comisiones y otros conceptos remunerativos de ese mes."
  ],
  [
   "¿Cuándo se paga el aguinaldo?",
   "La primera cuota vence el 30 de junio y la segunda, el 18 de diciembre. En la práctica, el empleador suele pagar dentro de los cuatro días hábiles siguientes, igual que el sueldo. Para la cuota de diciembre, como el sueldo de ese mes todavía no se cobró, se estima, y la diferencia se ajusta con el sueldo de diciembre."
  ],
  [
   "¿Y si no trabajé todo el semestre?",
   "Te corresponde la parte proporcional. La ley la define como la doceava parte de lo devengado en la fracción del semestre trabajada; en la práctica se calcula como 50 % del mejor sueldo × días trabajados ÷ días del semestre. El primer semestre tiene 181 días (182 en años bisiestos) y el segundo, 184. Si renunciás o te despiden, el aguinaldo proporcional se paga con la liquidación final (artículo 123)."
  ],
  [
   "¿El aguinaldo tiene descuentos?",
   "Sí. Lleva los mismos aportes que el sueldo: 11 % para jubilación, 3 % para el PAMI y 3 % para la obra social, en total 17 %, con el tope de la base imponible máxima. Si tus ingresos superan el mínimo no imponible, también puede tener retención del impuesto a las Ganancias, que esta calculadora no incluye. La Ley 27.802 de 2026 no cambió la forma de calcular ni de pagar el aguinaldo."
  ],
  [
   "Ejemplo práctico",
   "Con un mejor sueldo bruto de 1.000.000 de pesos en el semestre y los 184 días trabajados, el medio aguinaldo es de 500.000 pesos brutos. Después del 17 % de aportes (85.000 pesos), el neto estimado es de 415.000 pesos. Si solo trabajaste 92 días del semestre, te corresponden 250.000 pesos brutos."
  ]
 ],
 "faq": [
  [
   "¿Cuánto es el aguinaldo?",
   "La mitad del mejor sueldo bruto mensual del semestre, si trabajaste el semestre completo."
  ],
  [
   "¿Cuándo se cobra el aguinaldo de diciembre?",
   "Vence el 18 de diciembre."
  ],
  [
   "¿El aguinaldo se calcula con el sueldo bruto o el neto?",
   "Con el bruto. Después se le descuentan los aportes del 17 % y, si corresponde, Ganancias."
  ],
  [
   "¿Se cobra aguinaldo proporcional al renunciar?",
   "Sí, la parte proporcional del semestre se incluye en la liquidación final."
  ],
  [
   "¿Las horas extra entran en el aguinaldo?",
   "Sí, si el mes con horas extra es el de mayor remuneración del semestre, porque se toma la remuneración devengada por todo concepto."
  ]
 ],
 "fuentes": [
  [
   "Ley de Contrato de Trabajo, t. o. 1976, artículos 121 a 123 (biblioteca de ARCA)",
   "https://biblioteca.afip.gob.ar/dcp/TOR_C_020744_1976_05_13"
  ],
  [
   "Salario, aguinaldo y aportes (Argentina.gob.ar)",
   "https://www.argentina.gob.ar/trabajo/buscastrabajo/conocetusderechos/salario"
  ],
  [
   "Ley 27.802 de Modernización Laboral (biblioteca de ARCA)",
   "https://biblioteca.afip.gob.ar/dcp/LEY_C_027802_2026_02_27"
  ]
 ],
 "vigente": "diciembre de 2026"
}
PAGE*/
{id:'aguinaldo-argentina',name:'Aguinaldo / SAC (Argentina)',desc:'Calculá el medio aguinaldo (SAC): 50 % del mejor sueldo del semestre, completo o proporcional a los días trabajados.',
 f:[['m','Mejor sueldo bruto mensual del semestre',1000000,'$','La remuneración bruta más alta de enero a junio o de julio a diciembre.'],['d','Días trabajados en el semestre',184,'días','Si trabajaste todo el semestre, pon lo mismo que en el campo de abajo.'],['t','Días del semestre',184,'días','181 de enero a junio (182 en año bisiesto) y 184 de julio a diciembre.']],
 run(v){const m=Math.max(0,v.m),t=Math.max(1,v.t),d=Math.min(t,Math.max(0,v.d)),sac=m/2*d/t;
  const L=[],A=[],B=[],rows=[];for(let k=1;k<=6;k++){const x=m/2*k/6;L.push(k);A.push(x*0.83);B.push(x*0.17);rows.push([`${k} ${k===1?'mes':'meses'}`,x,x*0.17,x*0.83])}
  return{big:fm(sac),bigl:'Medio aguinaldo bruto',
   stats:[['Aguinaldo completo del semestre',fm2(m/2)],['Aportes del trabajador (17 %)',fm2(sac*0.17)],['Aguinaldo neto estimado',fm2(sac*0.83)],['Parte del semestre trabajada',pc(d/t,1)]],
   chart:{L,A,B,an:'Neto',bn:'Aportes (17 %)'},
   head:['Meses trabajados en el semestre','SAC bruto','Aportes','SAC neto'],rows,
   note:'SAC = 50 % de la mayor remuneración mensual devengada en el semestre (LCT, art. 122), proporcional al tiempo trabajado. Aportes del 17 % (11 % jubilación, 3 % PAMI, 3 % obra social) hasta la base imponible máxima; no incluye Ganancias. Primer semestre: 181 días (182 en años bisiestos); segundo: 184.'}}}
