/*PAGE
{
 "pais": "us",
 "tema": "sueldo-neto",
 "busqueda": "calculadora salario neto",
 "title": "Calculadora de salario neto en Estados Unidos {año}",
 "desc": "Calcula tu salario neto en Estados Unidos con los tramos federales del IRS de {año}, Seguro Social, Medicare, 401(k) e impuesto estatal. Gratis y en español.",
 "h1": "Calculadora de salario neto (Estados Unidos)",
 "intro": "Escribe tu salario bruto anual, lo que aportas a tu plan 401(k) y el tipo aproximado de impuesto de tu estado: verás el impuesto federal sobre la renta, las retenciones de Seguro Social y Medicare (FICA) y lo que te queda al año, al mes y en cada pago quincenal. También te mostramos cuánto cambiaría si presentaras la declaración en conjunto con tu cónyuge.",
 "art": [
  [
   "¿Qué te descuentan del cheque de pago?",
   "En la nómina de un empleado (formulario W-2) hay tres bloques de descuentos obligatorios. El primero es la retención del impuesto federal sobre la renta, que el empleador calcula a partir del formulario W-4. El segundo son los impuestos FICA: 6,2 % para el Seguro Social hasta un salario máximo de 184.500 dólares en 2026 y 1,45 % para Medicare sin límite, más un 0,9 % adicional sobre lo que pase de 200.000 dólares. El tercero son los impuestos estatales y, en algunas ciudades, locales. Aparte quedan los descuentos voluntarios, como el 401(k) o el seguro médico de la empresa."
  ],
  [
   "¿Cómo se calcula el impuesto federal de 2026?",
   "Primero se resta la deducción estándar: 16.100 dólares si declaras como soltero y 32.200 si declaras en conjunto con tu cónyuge. Lo que queda se reparte por tramos y cada tramo paga su tipo: para un soltero, 10 % hasta 12.400 dólares, 12 % hasta 50.400, 22 % hasta 105.700, 24 % hasta 201.775, 32 % hasta 256.225, 35 % hasta 640.600 y 37 % por encima. Subir de tramo no encarece todo el salario, solo la parte que entra en el tramo nuevo. Por eso el tipo medio que pagas siempre es más bajo que tu tramo marginal."
  ],
  [
   "¿Cómo influyen el 401(k) y el estado donde vives?",
   "Lo que aportas a un 401(k) tradicional se descuenta antes de calcular el impuesto federal, así que cada dólar ahorrado te cuesta menos de un dólar de sueldo neto; en cambio sí paga Seguro Social y Medicare. El impuesto estatal cambia mucho: Alaska, Florida, Nevada, Dakota del Sur, Tennessee, Texas, Washington y Wyoming no gravan los salarios, mientras que otros estados aplican tipos fijos o progresivos. Por eso la calculadora te deja poner el tipo medio de tu estado (y de tu ciudad, si la hay) en lugar de suponerlo."
  ],
  [
   "Ejemplo práctico",
   "Un soltero con un salario de 60.000 dólares al año que aporta el 5 % a su 401(k) (3000 dólares) y paga un 4 % de impuesto estatal tiene una renta gravable federal de 40.900 dólares. El impuesto federal es de 4660 dólares; el Seguro Social, de 3720, y Medicare, de 870. El impuesto estatal suma 2280 dólares. El salario neto anual es de 45.470 dólares: 3789,17 al mes o 1748,85 en cada uno de los 26 pagos cada dos semanas. Si declarara en conjunto con un cónyuge sin ingresos, el impuesto federal bajaría a 2480 dólares y el neto subiría a 47.650."
  ]
 ],
 "faq": [
  [
   "¿Cuánto es el neto de 60.000 dólares al año?",
   "Para un soltero sin 401(k) en un estado sin impuesto sobre la renta, unos 50.390 dólares: 5020 de impuesto federal y 4590 de FICA."
  ],
  [
   "¿Cuál es la deducción estándar en 2026?",
   "16.100 dólares para solteros y 32.200 para matrimonios que declaran en conjunto, según el IRS."
  ],
  [
   "¿Hasta qué salario se paga Seguro Social?",
   "En 2026, hasta 184.500 dólares. A partir de ahí el 6,2 % deja de retenerse, pero Medicare se sigue pagando."
  ],
  [
   "¿Por qué mi cheque no coincide con la calculadora?",
   "El empleador calcula la retención con tu W-4 y la frecuencia de pago, y puede descontar seguro médico, cuentas HSA o FSA, cuotas sindicales u otros conceptos que aquí no se incluyen. La cuenta exacta se hace en la declaración anual."
  ],
  [
   "¿Qué es el tramo marginal y el tipo efectivo?",
   "El tramo marginal es el porcentaje que paga tu último dólar; el tipo efectivo es el impuesto total dividido entre tu salario. La calculadora muestra los dos."
  ]
 ],
 "fuentes": [
  [
   "IRS: ajustes por inflación para el año fiscal 2026 (tramos y deducción estándar)",
   "https://www.irs.gov/newsroom/irs-releases-tax-inflation-adjustments-for-tax-year-2026-including-amendments-from-the-one-big-beautiful-bill"
  ],
  [
   "IRS: Revenue Procedure 2025-32",
   "https://www.irs.gov/pub/irs-drop/rp-25-32.pdf"
  ],
  [
   "Social Security Administration: salario máximo cotizable y tipos de FICA",
   "https://www.ssa.gov/OACT/cola/cbb.html"
  ],
  [
   "IRS: preguntas sobre el impuesto adicional de Medicare (0,9 %)",
   "https://www.irs.gov/ADMTfaqs"
  ]
 ],
 "vigente": "diciembre de 2026"
}
PAGE*/
{id:'sueldo-neto-estados-unidos',name:'Salario neto (Estados Unidos)',desc:'Calcula tu salario neto anual, mensual y quincenal con los tramos federales de 2026, FICA, 401(k) e impuesto estatal.',
 f:[['s','Salario bruto anual',60000,'$'],['k','Aportación al 401(k)',5,'%'],['e','Impuesto estatal y local (tipo medio)',4,'%']],
 run(v){const TS=[[0,10],[12400,12],[50400,22],[105700,24],[201775,32],[256225,35],[640600,37]],TJ=[[0,10],[24800,12],[100800,22],[211400,24],[403550,32],[512450,35],[768700,37]];
  const tax=(x,T)=>{let t=0;for(let i=0;i<T.length;i++){const hi=i+1<T.length?T[i+1][0]:Infinity;if(x>T[i][0])t+=(Math.min(x,hi)-T[i][0])*T[i][1]/100}return t};
  const marg=(x,T)=>{let m=0;for(const r of T)if(x>r[0])m=r[1];return m};
  const calc=(s,kp,ep)=>{const k=s*Math.min(100,kp)/100,base=s-k,gs=Math.max(0,base-16100),gj=Math.max(0,base-32200);
   const fed=tax(gs,TS),fedJ=tax(gj,TJ),ss=Math.min(s,184500)*0.062,med=s*0.0145+Math.max(0,s-200000)*0.009,st=base*ep/100;
   return{k,gs,fed,fedJ,ss,med,st,neto:base-fed-ss-med-st,netoJ:base-fedJ-ss-med-st}};
  const s=Math.max(0,v.s),kp=Math.max(0,v.k),ep=Math.max(0,v.e),r=calc(s,kp,ep);
  const L=[],A=[],B=[],rows=[];
  for(const x of [...new Set([30000,45000,60000,80000,100000,150000,250000,s].map(x=>Math.round(x)))].sort((p,q)=>p-q)){const q=calc(x,kp,ep);L.push(fm(x));A.push(q.neto);B.push(x-q.neto);rows.push([fm(x),q.fed,q.ss+q.med,q.st,q.neto])}
  return{big:fm2(r.neto),bigl:'Salario neto anual (soltero)',
   stats:[['Al mes',fm2(r.neto/12)],['Cada dos semanas (26 pagos)',fm2(r.neto/26)],['Impuesto federal sobre la renta',fm2(r.fed)],['Seguro Social (6,2 %)',fm2(r.ss)],['Medicare',fm2(r.med)],['Impuesto estatal y local',fm2(r.st)],['Aportación al 401(k)',fm2(r.k)],['Tramo marginal federal',marg(r.gs,TS)+' %'],['Tipo efectivo total (impuestos / salario)',s>0?pc((r.fed+r.ss+r.med+r.st)/s):'0 %'],['Neto si declaras en conjunto (un solo sueldo)',fm2(r.netoJ)]],
   chart:{L,A,B,an:'Salario neto',bn:'Impuestos y 401(k)'},
   head:['Salario bruto','Impuesto federal','FICA','Estatal','Salario neto'],rows,
   note:'Tramos federales y deducción estándar de 2026 (IRS, Rev. Proc. 2025-32) para soltero; la última línea usa los de declaración conjunta. FICA: 6,2 % de Seguro Social hasta 184.500 dólares y 1,45 % de Medicare, más 0,9 % por encima de 200.000. El 401(k) se resta antes del impuesto federal y estatal, pero no del FICA. No incluye créditos fiscales (por hijos, EITC) ni otras deducciones.'}}}
