/*PAGE
{
 "pais": "es",
 "tema": "plan-pensiones",
 "busqueda": "simulador plan de pensiones",
 "title": "Simulador plan de pensiones {año}: cuánto desgrava en el IRPF",
 "desc": "Calcula cuánto te devuelve Hacienda por aportar a un plan de pensiones: límite de 1500 €, plan de empresa, tope del 30 % y lo que pagarás al rescatarlo.",
 "h1": "Simulador plan de pensiones: cuánto desgrava",
 "intro": "Este simulador de plan de pensiones calcula cuánto IRPF te ahorras por aportar: lo que metes en el plan se resta de tu base imponible, hasta 1500 euros al año en un plan individual. Con una base de 40.000 euros, aportar 1500 rebaja la factura de la renta en 555 euros, porque esa parte de tu sueldo tributaba al 37 %. Añade la aportación de tu empresa si tienes plan de empleo y el tipo que esperas pagar al rescatarlo para ver la ventaja real.",
 "art": [
  [
   "Cuánto se puede desgravar en 2026",
   "La Ley del IRPF (artículo 52) fija un límite conjunto: lo que aportas tú y lo que aporta tu empresa por ti no puede reducir la base en más de 1500 euros al año ni en más del 30 % de tus rendimientos netos del trabajo y de actividades económicas. El límite sube en 8500 euros por las contribuciones de la empresa a un plan de empleo y por lo que tú aportes a ese mismo plan, hasta un máximo conjunto de 10.000 euros. Para los autónomos, el límite sube en 4250 euros cuando aportan a planes de pensiones sectoriales o a planes simplificados para autónomos, dentro de ese mismo incremento máximo de 8500. Si tu cónyuge no tiene rentas del trabajo ni de actividades, o no pasan de 8000 euros, puedes aportar a su plan hasta 1000 euros más y reducirlos en tu declaración."
  ],
  [
   "Cuánto puedes aportar tú al plan de tu empresa",
   "Lo que el trabajador aporta al plan de empleo cuenta en el incremento según lo que pone la empresa: si la empresa aporta hasta 500 euros, puedes aportar hasta 2,5 veces esa cantidad; entre 500,01 y 1500 euros, 1250 euros más el 25 % de lo que pase de 500; y por encima de 1500 euros, lo mismo que la empresa. Si cobras más de 60.000 euros de esa empresa, el límite es siempre igual a su aportación. La calculadora supone que repartes tu aportación de la forma que más desgrava: primero al plan de empleo hasta ese tope y el resto, hasta 1500 euros, a un plan individual."
  ],
  [
   "Desgravar hoy no es no pagar: el rescate",
   "Una aportación no libra de impuestos: los aplaza. Cuando rescatas el plan, todo lo que cobras (aportaciones y rentabilidad) tributa como rendimiento del trabajo en la escala general del IRPF. La ventaja depende de la diferencia entre tu tipo marginal actual y el tipo al que tributarás al rescatar: si hoy pagas un 37 % y de jubilado un 24 %, ganas 13 puntos por cada euro; si los dos tipos son iguales, la ventaja es solo haber retrasado el pago. Rescatar todo de golpe en un año puede subirte de tramo, por eso el campo del tipo al rescatar es tuyo para probar escenarios."
  ],
  [
   "Ejemplo práctico",
   "Con una base imponible general de 40.000 euros y una aportación de 1500 euros a un plan individual, la reducción es de 1500 euros y el ahorro en la renta, de 555 euros: toda la aportación cae en el tramo del 37 %. Si al rescatar esos 1500 euros tributas al 19 %, pagarás 285 euros, así que la ventaja fiscal neta es de 270 euros. Con 25.000 euros de base el ahorro sería de 450 euros, y con 70.000, de 675."
  ]
 ],
 "faq": [
  [
   "¿Cuánto me devuelve Hacienda por 1500 euros en un plan de pensiones?",
   "Depende de tu tipo marginal: entre 285 euros (si tu base está en el tramo del 19 %) y 705 euros (en el del 47 %). Con bases de 20.200 a 35.200 euros, el ahorro habitual es de 450 euros."
  ],
  [
   "¿Qué pasa si aporto más del límite?",
   "Lo que no puedas reducir por el tope del 30 % o por no tener base suficiente se puede arrastrar a los ejercicios siguientes, pidiéndolo en la declaración. Lo que pase de los importes máximos de 1500 o 10.000 euros no reduce en ningún año, así que no conviene aportarlo pensando en Hacienda."
  ],
  [
   "¿Cuándo se nota el ahorro fiscal?",
   "En la declaración de la renta del año siguiente: la aportación baja tu base imponible y por tanto la cuota. No cambia la retención de tu nómina durante el año."
  ],
  [
   "¿Cuándo puedo rescatar un plan de pensiones?",
   "Al jubilarte, en caso de incapacidad, dependencia, enfermedad grave o desempleo de larga duración, y las aportaciones con más de diez años de antigüedad."
  ],
  [
   "¿Desgrava igual en todas las comunidades autónomas?",
   "La reducción es la misma, pero el tipo marginal cambia algo porque cada comunidad tiene su propia escala autonómica. La calculadora usa la escala general de retenciones, que suma la parte estatal y la autonómica de referencia."
  ]
 ],
 "fuentes": [
  [
   "Ley 35/2006 del IRPF, artículos 51 y 52 (Agencia Tributaria, apéndice normativo Renta 2025)",
   "https://sede.agenciatributaria.gob.es/static_files/Sede/Biblioteca/Manual/Practicos/IRPF/IRPF-2025/Normativa-IRPF25/Ley-35-2006.pdf"
  ],
  [
   "Algoritmo de cálculo del tipo de retención 2026: escala general (Agencia Tributaria)",
   "https://sede.agenciatributaria.gob.es/static_files/Sede/Programas_ayuda/Retenciones/2026/Algoritmo%20Retenciones-2026_10sept.pdf"
  ]
 ],
 "vigente": "diciembre de 2026"
}
PAGE*/
{id:'plan-pensiones-deduccion-espana',name:'Plan de pensiones: cuánto desgrava (España)',desc:'Calcula cuánto IRPF te ahorras con tus aportaciones a un plan de pensiones y la ventaja neta al rescatarlo.',
 f:[['b','Base imponible general',40000,'$','La de tu última declaración de la renta. Si no la tienes, tu sueldo bruto menos la Seguridad Social y 2000 € de gastos.'],['a','Tu aportación al año',1500,'$','Lo que pones tú en planes de pensiones este año.'],['e','Aportación de tu empresa al plan de empleo',0,'$','Solo si tu empresa tiene plan de pensiones para la plantilla. Pon 0 si no.'],['t','Tipo de IRPF al rescatar',19,'%','El tipo marginal que esperas tener cuando cobres el plan.']],
 run(v){const b=Math.max(0,v.b),a=Math.max(0,v.a),e=Math.max(0,v.e),t=Math.min(60,Math.max(0,v.t));
  const esc=x=>{let c=0,prev=0;for(const[l,r]of[[12450,.19],[20200,.24],[35200,.30],[60000,.37],[300000,.45],[Infinity,.47]]){if(x>prev)c+=(Math.min(x,l)-prev)*r;prev=l}return c};
  const cw=e<=500?2.5*e:e<=1500?1250+0.25*(e-500):e;
  const red=(b,a,e)=>{const aw=Math.min(a,cw),inc=Math.min(8500,e+aw);return Math.max(0,Math.min(a+e,1500+inc,0.3*b))};
  const R=red(b,a,e),ah=esc(b)-esc(Math.max(0,b-R)),res=R*t/100,ex=Math.max(0,a+e-R);
  const marg=[[12450,19],[20200,24],[35200,30],[60000,37],[300000,45],[Infinity,47]].find(x=>b<=x[0])[1];
  const L=[],A=[],B=[],rows=[];
  for(const x of [...new Set([15000,25000,40000,70000,150000,b])].sort((p,q)=>p-q)){const r=red(x,a,e),s=esc(x)-esc(Math.max(0,x-r)),rr=r*t/100;L.push(fm(x));A.push(Math.max(0,s-rr));B.push(rr);rows.push([fm(x),r,s,rr,s-rr])}
  return{big:fm2(ah),bigl:'Ahorro en la declaración de la renta',
   stats:[['Reducción aplicada en la base',fm2(R)],['Tu tipo marginal actual',`${marg} %`],['Impuesto al rescatar esa cantidad',fm2(res)],['Ventaja fiscal neta',fm2(ah-res)],...(e>0?[['Lo máximo que puedes aportar tú al plan de empleo',fm2(Math.min(cw,Math.max(0,8500-e)))]]:[]),...(ex>0?[['Aportación que no reduce este año',fm2(ex)]]:[])],
   chart:{L,A,B,an:'Ventaja fiscal neta',bn:'Impuesto al rescatar'},
   head:['Base imponible','Reducción','Ahorro en la renta','Impuesto al rescatar','Ventaja neta'],rows,
   note:'Límite del artículo 52 de la Ley del IRPF: el menor de 1500 € (más hasta 8500 € por el plan de empleo) y el 30 % de los rendimientos netos del trabajo y de actividades, que aquí se aproximan con la base imponible. Ahorro calculado con la escala general de retenciones de 2026 (19 % a 47 %, parte estatal y autonómica juntas); tu comunidad puede variar algún punto. El rescate se simplifica a un solo tipo sobre lo aportado, sin contar la rentabilidad del plan ni el límite de 60.000 € del plan de empleo.'}}}
