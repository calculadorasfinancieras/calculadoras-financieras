/*PAGE
{
 "pais": "mx",
 "tema": "aguinaldo",
 "busqueda": "calculadora aguinaldo",
 "title": "Calculadora de aguinaldo México {año}: completo y proporcional",
 "desc": "Calcula tu aguinaldo en México según la Ley Federal del Trabajo: 15 días de salario como mínimo o la parte proporcional si no trabajaste todo el año.",
 "h1": "Calculadora de aguinaldo (México)",
 "intro": "Escribe tu sueldo mensual y los días que trabajaste este año: verás cuánto aguinaldo te corresponde y cuánto sería con más días.",
 "art": [
  [
   "¿Cuánto aguinaldo me corresponde?",
   "La Ley Federal del Trabajo (artículo 87) establece que el aguinaldo equivale como mínimo a 15 días de salario y debe pagarse antes del 20 de diciembre. Es una prestación obligatoria para todos los trabajadores del sector privado, sean de planta, eventuales o por temporada. Muchas empresas dan más días por contrato o convenio colectivo; en ese caso cambia el campo «Días de aguinaldo» y la calculadora te mostrará la diferencia frente al mínimo legal."
  ],
  [
   "¿Cómo se calcula el aguinaldo proporcional?",
   "Si no trabajaste el año completo, tienes derecho a la parte proporcional al tiempo trabajado, sin importar el motivo: ingreso a mitad de año, renuncia o despido. Se calcula así: salario diario × días de aguinaldo × días trabajados ÷ 365. El salario diario es el sueldo mensual entre 30. Por eso, quien entra en julio cobra aproximadamente la mitad del aguinaldo completo."
  ],
  [
   "¿El aguinaldo paga impuestos?",
   "Una parte del aguinaldo está exenta del ISR y lo que excede de ese límite paga impuesto. Esta calculadora muestra el importe bruto que marca la ley, antes de la retención que haga tu empleador. Si tu sueldo es bajo o medio, lo habitual es que la mayor parte del aguinaldo mínimo quede dentro de la parte exenta."
  ],
  [
   "Ejemplo práctico",
   "Con un sueldo de 12.000 pesos al mes, el salario diario es de 400 pesos. Con los 15 días mínimos y el año completo trabajado, el aguinaldo es de 6000 pesos. Si solo trabajaste 182 días, te corresponden unos 2992 pesos."
  ]
 ],
 "faq": [
  [
   "¿Cuándo se paga el aguinaldo en México?",
   "Antes del 20 de diciembre de cada año, según el artículo 87 de la Ley Federal del Trabajo. La empresa puede pagarlo antes, pero no después de esa fecha."
  ],
  [
   "¿Tengo derecho a aguinaldo si renuncié o me despidieron?",
   "Sí. Aunque ya no trabajes en la empresa en diciembre, te corresponde la parte proporcional al tiempo que trabajaste en el año, y debe incluirse en tu finiquito."
  ],
  [
   "¿Los trabajadores eventuales o por temporada reciben aguinaldo?",
   "Sí. La ley no distingue entre trabajadores de planta y eventuales: todos tienen derecho al aguinaldo en proporción al tiempo trabajado."
  ],
  [
   "¿Me pueden descontar parte del aguinaldo?",
   "No, salvo los descuentos que permite la propia Ley Federal del Trabajo, como la retención de impuestos que corresponda."
  ],
  [
   "¿Qué hago si no me pagan el aguinaldo?",
   "Puedes pedir asesoría gratuita a la Procuraduría Federal de la Defensa del Trabajo (PROFEDET), que orienta y representa a los trabajadores en estos casos."
  ]
 ],
 "fuentes": [
  [
   "Ley Federal del Trabajo, artículo 87 (Cámara de Diputados)",
   "https://www.diputados.gob.mx/LeyesBiblio/pdf/LFT.pdf"
  ],
  [
   "Preguntas frecuentes sobre el aguinaldo (PROFEDET, gob.mx)",
   "https://www.gob.mx/cms/uploads/attachment/file/874276/PROFEDET_Preguntas_Frecuentes_Aguinaldo_2023.pdf"
  ]
 ],
 "vigente": "diciembre de 2026"
}
PAGE*/
{id:'aguinaldo-mexico',name:'Aguinaldo (México)',desc:'Aguinaldo completo o proporcional según la Ley Federal del Trabajo: 15 días de salario como mínimo.',
 f:[['s','Sueldo mensual',12000,'$'],['d','Días de aguinaldo',15,'días'],['t','Días trabajados en el año',365,'días']],
 run(v){const dia=Math.max(0,v.s)/30,dias=Math.max(0,v.d),t=Math.min(365,Math.max(0,v.t)),ag=dia*dias*t/365;
  const rows=[];for(let m=1;m<=12;m++){const dt=Math.round(365*m/12);rows.push([m,dia*15*dt/365,dia*dias*dt/365])}
  return{big:fm2(ag),bigl:'Tu aguinaldo bruto',
   stats:[['Salario diario',fm2(dia)],['Parte del año trabajada',pc(t/365,1)],['Con el mínimo legal (15 días)',fm2(dia*15*t/365)]],
   chart:{L:rows.map(r=>r[0]),A:rows.map(r=>r[1]),B:rows.map(r=>Math.max(0,r[2]-r[1])),an:'Mínimo legal',bn:'Días extra'},
   head:['Meses trabajados','Mínimo legal (15 días)','Con tus días de aguinaldo'],rows,
   note:'Debe pagarse antes del 20 de diciembre. Importe bruto: una parte está exenta de ISR y el resto puede llevar retención. El salario diario se calcula como sueldo mensual entre 30.'}}}
