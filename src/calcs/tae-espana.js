/*PAGE
{
 "pais": "es",
 "tema": "tae",
 "busqueda": "calcular tae",
 "title": "Calcular TAE de un préstamo: calculadora con comisiones {año}",
 "desc": "Calcula la TAE de un préstamo con el TIN, el plazo, la comisión de apertura y otros gastos. Gratis, con el método del Banco de España.",
 "h1": "Calcular TAE de un préstamo",
 "intro": "Para calcular la TAE se busca el tipo de interés anual que iguala el dinero que recibes con todas las cuotas y gastos que pagas. Un préstamo de 10.000 euros a 4 años con un TIN del 7 % y una comisión de apertura del 2 % tiene una TAE del 8,35 %; sin la comisión sería del 7,23 %. Escribe tu oferta y verás la TAE real, cuánto pagas de intereses y de gastos y cómo cambia la TAE si alargas o acortas el plazo.",
 "art": [
  [
   "¿Qué diferencia hay entre TIN y TAE?",
   "El TIN es el tipo de interés que se aplica al capital pendiente: con un TIN del 7 % y cuotas mensuales, cada mes pagas el 7 % ÷ 12 de lo que debes. La TAE añade dos cosas que el TIN no tiene en cuenta: la frecuencia de pago (pagar intereses cada mes equivale a pagar algo más de un 7 % anual) y las comisiones y gastos obligatorios. El Banco de España la define como el coste o rendimiento efectivo de una operación, calculado con una fórmula normalizada. Por eso, para comparar préstamos hay que mirar la TAE y no el TIN."
  ],
  [
   "¿Cómo se calcula la TAE de un préstamo?",
   "Se parte del importe que realmente recibes (el capital menos la comisión de apertura y los gastos pagados al firmar) y de todos los pagos futuros (cuotas más gastos periódicos, como un seguro obligatorio). La TAE es el tipo anual que hace que el valor actual de esos pagos sea igual a lo recibido. No tiene una fórmula cerrada: se resuelve por aproximaciones, que es lo que hace la calculadora. Seguimos los supuestos del simulador del Banco de España: cuotas mensuales constantes (sistema francés), interés mensual igual al capital pendiente por el TIN entre 1200, gastos iniciales pagados el día de la firma y primera cuota un mes después."
  ],
  [
   "¿Qué gastos entran en la TAE y cuáles no?",
   "Entran los intereses, las comisiones que cobra el prestamista (apertura, estudio) y los gastos que exige para dar el préstamo, como un seguro obligatorio. Según el Banco de España quedan fuera los gastos que puedes evitar ejerciendo derechos del contrato (por ejemplo, la comisión por amortizar antes de tiempo o los intereses de demora) y, con algunas excepciones, los que se pagan a terceros. Por eso una TAE baja no garantiza que el préstamo sea barato: suma también lo que pagas fuera de ella."
  ],
  [
   "¿Por qué la comisión pesa más en préstamos cortos?",
   "La comisión de apertura se paga una vez, pero la TAE la reparte entre los años del préstamo. En un préstamo a 12 meses una comisión del 2 % sube la TAE más de 4 puntos; a 10 años, menos de medio punto. La tabla de la calculadora lo muestra para tu oferta: si comparas un préstamo con comisión y otro sin ella, compáralos al mismo plazo."
  ],
  [
   "Ejemplo práctico",
   "Préstamo de 10.000 euros a 48 meses con un TIN del 7 % y una comisión de apertura del 2 % (200 euros), sin otros gastos. La cuota mensual es de 239,46 euros y pagas 1494,20 euros de intereses. Como solo recibes 9800 euros netos, la TAE es del 8,35 %, frente al 7,23 % que tendría sin la comisión. El coste total del préstamo (intereses y comisión) es de 1694,20 euros. A 12 meses, la misma oferta tendría una TAE del 11,36 %."
  ]
 ],
 "faq": [
  [
   "¿Cuál es la fórmula de la TAE sin comisiones?",
   "TAE = (1 + TIN ÷ n)^n − 1, donde n es el número de pagos al año. Con un TIN del 7 % y cuotas mensuales: (1 + 0,07 ÷ 12)^12 − 1 = 7,23 %."
  ],
  [
   "¿Puede la TAE ser menor que el TIN?",
   "En un préstamo sin bonificaciones, no: la frecuencia de pago y las comisiones siempre la suben. Solo con pagos anuales y sin gastos coinciden."
  ],
  [
   "¿Qué es mejor, más TIN sin comisión o menos TIN con comisión?",
   "Depende del plazo: compara la TAE de las dos ofertas al mismo plazo. En plazos cortos suele ganar la oferta sin comisión."
  ],
  [
   "¿La TAE incluye el seguro de vida?",
   "Solo si el prestamista lo exige para dar el préstamo. Si es voluntario, no entra en la TAE."
  ],
  [
   "¿Por qué mi banco me da una TAE distinta?",
   "Puede usar fechas reales de pago, días distintos en cada mes, carencias o gastos que no hayas puesto aquí. El Banco de España avisa de que la TAE de su simulador es teórica por esas mismas razones."
  ]
 ],
 "fuentes": [
  [
   "Banco de España, Portal del Cliente Bancario: cálculo de la TAE de un préstamo",
   "https://clientebancario.bde.es/pcb/es/menu-horizontal/podemosayudarte/simuladores/calculo_tae_prestamo_personal.html"
  ],
  [
   "Banco de España: glosario, tasa anual equivalente",
   "https://www.bde.es/webbe/es/estadisticas/recursos/glosario/conceptos/tasa-anual-equivalente.html"
  ]
 ],
 "vigente": "diciembre de 2026"
}
PAGE*/
{id:'tae-espana',name:'Calcular TAE de un préstamo',desc:'Calcula la TAE de un préstamo con el TIN, el plazo, la comisión de apertura y los gastos fijos.',
 f:[['C','Importe del préstamo',10000,'$','Lo que pides prestado, antes de comisiones.'],['tin','TIN',7,'%','El tipo de interés nominal anual de la oferta.'],['n','Plazo',48,'meses'],['ca','Comisión de apertura',2,'%','Pon 0 si no tiene.'],['g','Otros gastos al firmar',0,'$','Comisión de estudio u otros gastos obligatorios que pagas una vez.'],['gm','Gastos mensuales obligatorios',0,'$','Por ejemplo, un seguro que exige el prestamista. Pon 0 si no hay.']],
 run(v){const C=Math.max(0,v.C),tin=Math.max(0,v.tin),ca=Math.max(0,v.ca)/100,g=Math.max(0,v.g),gm=Math.max(0,v.gm);
  const cuotaDe=(n)=>{const r=tin/1200;return r>0?C*r/(1-Math.pow(1+r,-n)):C/n};
  const taeDe=(n)=>{const q=cuotaDe(n)+gm,neto=C-C*ca-g;if(C<=0||n<=0||neto<=0)return 0;
   const pv=i=>{let s=0;for(let k=1;k<=n;k++)s+=q/Math.pow(1+i,k);return s};
   let lo=0,hi=1;if(pv(0)<=neto)return 0;for(let it=0;it<200;it++){const m=(lo+hi)/2;if(pv(m)>neto)lo=m;else hi=m}
   return Math.pow(1+(lo+hi)/2,12)-1};
  const n=Math.max(1,Math.round(v.n)),cuota=cuotaDe(n),intereses=cuota*n-C,comis=C*ca+g+gm*n,tae=taeDe(n),taeSin=Math.pow(1+tin/1200,12)-1;
  const pcs=x=>(x*100).toLocaleString('es-ES',{minimumFractionDigits:2,maximumFractionDigits:2})+' %';
  const rows=[],L=[],A=[],B=[];
  for(const m of [...new Set([12,24,36,48,60,84,120,n])].sort((p,q)=>p-q)){const c=cuotaDe(m),it=c*m-C,co=C*ca+g+gm*m;rows.push([`${m} meses`,c,it,co,pcs(taeDe(m))]);L.push(`${m} m`);A.push(it);B.push(co)}
  return{big:pcs(tae),bigl:'TAE del préstamo',
   stats:[['Cuota mensual',fm2(cuota)],['TAE sin comisiones ni gastos',pcs(taeSin)],['Intereses totales',fm2(intereses)],['Comisiones y gastos',fm2(comis)],['Coste total del préstamo',fm2(intereses+comis)],['Dinero que recibes neto',fm2(C-C*ca-g)],['Total que devuelves',fm2(cuota*n+gm*n)]],
   chart:{L,A,B,an:'Intereses',bn:'Comisiones y gastos'},
   head:['Plazo','Cuota','Intereses','Comisiones y gastos','TAE'],rows,
   note:'TAE calculada con los supuestos del simulador del Banco de España: cuotas mensuales constantes (sistema francés), interés mensual = capital pendiente × TIN ÷ 1200, gastos iniciales pagados al firmar y primera cuota al mes. Es una TAE teórica: la de tu oferta puede variar por fechas reales de pago o gastos que no aparecen aquí.'}}}
