/*PAGE
{
 "pais": "es",
 "tema": "factura-autonomo",
 "busqueda": "calculadora iva irpf",
 "title": "Calculadora de IVA e IRPF {año} para facturas de autónomo",
 "desc": "Calcula una factura de autónomo con IVA e IRPF: total a cobrar, cuánto facturar para recibir una cantidad exacta y qué parte del dinero es tuya de verdad.",
 "h1": "Calculadora de IVA e IRPF para facturas",
 "intro": "En una factura de autónomo sumas el IVA y restas el IRPF, los dos sobre la base. Con 1000 € de base, un 21 % de IVA y un 15 % de retención, cobras 1060 €. La calculadora de IVA e IRPF también funciona al revés: para que te ingresen 1000 € tienes que poner una base de 943,40 €.",
 "art": [
  [
   "Los tres números de la factura",
   "Base, lo que vale tu trabajo. Cuota de IVA, que cobras por cuenta de Hacienda. Retención, la parte de tu impuesto sobre la renta que tu cliente adelanta por ti. El total es base + IVA − retención. El error más común es aplicar la retención sobre el total con IVA: con 1000 € de base saldrían 181,50 € en lugar de 150."
  ],
  [
   "Cuánto facturar para cobrar una cantidad limpia",
   "Con los tipos generales cobras el 106 % de la base, así que divide lo que quieres recibir entre 1,06. Para 2000 € en el banco, la base es de 1886,79 €. Con el 7 % de retención se divide entre 1,14: 1000 € en la cuenta salen de una base de 877,19 €. Escribe la cantidad y pon un 1 en el segundo campo."
  ],
  [
   "¿Cuándo va la retención del 15 %, del 7 % o ninguna?",
   "Si haces una actividad profesional y tu cliente es empresa, autónomo o Administración, la factura lleva el 15 %. Los profesionales que empiezan pueden aplicar el 7 % el año del alta y los dos siguientes. A un particular no se le pone retención, porque no puede ingresarla. Las actividades empresariales, como una tienda, en general tampoco la llevan; en las que tributan por módulos puede ser del 1 %."
  ],
  [
   "De lo que cobras, ¿qué es tuyo?",
   "De los 1060 € del ejemplo, 210 son IVA que ingresarás en el modelo 303 después de restar el IVA de tus gastos. Quedan 850 €. De ahí salen tus gastos y la cuota de autónomos, y los 150 € retenidos descuentan de tu declaración de la renta. Si facturas a particulares cobras 1210 €, pero nadie ha adelantado tu IRPF: aparta una parte para el pago trimestral."
  ],
  [
   "Desglosar una factura o un tique",
   "¿Tienes solo el total con IVA? Pon un 2 en el segundo campo. Una factura de 1210 € con IVA del 21 % tiene 1000 € de base; con esa base se calcula la retención. Si hay líneas con tipos de IVA distintos, calcula cada grupo por separado y suma."
  ],
  [
   "Ejemplo práctico",
   "Nerea diseña una web por 1000 € para una empresa. Su factura pone: base 1000 €, IVA del 21 % 210 €, retención del 15 % −150 €, total 1060 €. Si estuviera en su primer año y usara el 7 %, cobraría 1140 €. En los dos casos el IVA que debe es el mismo; lo que cambia es cuánto IRPF ha adelantado."
  ]
 ],
 "faq": [
  [
   "¿El IRPF se calcula antes o después del IVA?",
   "Los dos se calculan sobre la base imponible, así que el orden da igual. Nunca se aplica uno sobre el resultado del otro."
  ],
  [
   "¿Cuánto cobro por una factura de 500 euros más IVA?",
   "Con IVA del 21 % e IRPF del 15 %, 530 €: 500 de base, más 105 de IVA, menos 75 de retención."
  ],
  [
   "¿Cómo calculo la base si sé el total a cobrar?",
   "Divide el total entre 1 más el IVA menos el IRPF. Con 21 % y 15 %, entre 1,06."
  ],
  [
   "¿Y si mi actividad está exenta de IVA?",
   "Pon 0 en IVA. Una factura de 1000 € con retención del 15 % se cobra por 850 €. Pasa, por ejemplo, en algunas clases y servicios sanitarios."
  ],
  [
   "¿Pierdo el dinero de la retención?",
   "No. Se resta de lo que debas en tu declaración de la renta, y si te han retenido de más, te lo devuelven."
  ]
 ],
 "fuentes": [
  [
   "Cuadro de tipos de retención del IRPF 2026 (Agencia Tributaria)",
   "https://sede.agenciatributaria.gob.es/static_files/Sede/Programas_ayuda/Retenciones/2026/CUADRO_TIPOS_RETENCION_IRPF_2026_10sept.pdf"
  ],
  [
   "Porcentajes de retención aplicables a las distintas rentas (Agencia Tributaria)",
   "https://sede.agenciatributaria.gob.es/Sede/irpf/retenciones-ingresos-cuenta-pagos-fraccionados/retenciones-ingresos-cuenta/porcentajes-retencion-aplicables-distintas-rentas.html"
  ],
  [
   "Ley 37/1992 del IVA, artículos 78, 90 y 91 (BOE)",
   "https://www.boe.es/buscar/pdf/1992/BOE-A-1992-28740-consolidado.pdf"
  ]
 ],
 "vigente": "diciembre de 2026"
}
PAGE*/
{id:'iva-irpf-factura-espana',name:'Factura con IVA e IRPF (España)',desc:'Total de una factura de autónomo con IVA y retención, o la base que debes facturar para cobrar una cantidad.',
 f:[['q','Cantidad',1000,'$','Tu precio sin impuestos, o lo que quieres cobrar si cambias el campo siguiente.'],['m','La cantidad es: 0 la base, 1 el total a cobrar, 2 el total con IVA',0,'','0 para hacer una factura; 1 para saber cuánto facturar; 2 para desglosar una factura o un tique.'],['iva','IVA',21,'%','21 % general, 10 % reducido, 4 % superreducido o 0 si está exenta.'],['irpf','Retención de IRPF',15,'%','15 % general, 7 % si empiezas, 0 si tu cliente es un particular.'],['g','Gastos deducibles de esa factura, sin IVA',0,'$','Opcional: para estimar lo que ganas con el trabajo.']],
 run(v){const q=Math.max(0,v.q),m=Math.min(2,Math.max(0,Math.round(v.m))),i=Math.max(0,v.iva)/100,r=Math.min(99,Math.max(0,v.irpf))/100,b=m===1?q/(1+i-r):m===2?q/(1+i):q,I=b*i,R=b*r,T=b+I-R,g=Math.max(0,v.g);
  const L=[],A=[],B=[],rows=[];for(const x of [...new Set([100,300,500,1000,1500,2000,3000,5000,Math.round(b*100)/100])].filter(x=>x>0).sort((a,c)=>a-c)){L.push(fm(x));A.push(x*(1-r));B.push(x*i);rows.push([fm2(x),fm2(x*i),fm2(x*r),fm2(x*(1+i)),fm2(x*(1+i-r))])}
  return{big:fm2(m===1?b:T),bigl:m===1?`Base que debes facturar para cobrar ${fm2(q)}`:'Total a cobrar',
   stats:[['Base imponible',fm2(b)],['IVA que sumas',fm2(I)],['Retención de IRPF que restas',fm2(R)],['Total con IVA, antes de la retención',fm2(b+I)],['Ingreso en tu cuenta',fm2(T)],['Tuyo al quitar el IVA y los gastos',fm2(T-I-g)]],
   chart:{L,A,B,an:'Base menos retención',bn:'IVA (no es tuyo)'},head:['Base','IVA','Retención','Total con IVA','Cobras'],rows,
   note:'Total a cobrar = base + IVA − retención. Los dos porcentajes se calculan sobre la base, nunca uno sobre el otro. El IVA cobrado se declara en el modelo 303 y la retención la ingresa tu cliente a cuenta de tu declaración de la renta.'}}}
