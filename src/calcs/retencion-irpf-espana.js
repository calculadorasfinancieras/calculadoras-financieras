/*PAGE
{
 "pais": "es",
 "tema": "retencion-nomina",
 "busqueda": "calcular retencion irpf",
 "title": "Calcular la retención de IRPF {año} en tu nómina",
 "desc": "Calcula el porcentaje de retención de IRPF que te toca en la nómina según sueldo, hijos, pareja, discapacidad y contrato, con las reglas de Hacienda.",
 "h1": "Calcular la retención de IRPF de la nómina",
 "intro": "Con 25.000 € brutos al año y sin hijos, la retención de IRPF que te corresponde en 2026 es del 14,09 %: 251,61 € en cada una de las 14 pagas. Para calcular la retención de IRPF de tu nómina escribe tu sueldo, tus hijos y tu situación familiar, y compara el resultado con el porcentaje que aparece en tu recibo.",
 "art": [
  [
   "De dónde sale el porcentaje",
   "Tu empresa no elige el tipo: sigue el procedimiento que publica la Agencia Tributaria. Resta del sueldo anual la cotización a la Seguridad Social, 2000 € de gastos y, en sueldos bajos, una reducción. Al resultado le aplica una escala que empieza en el 19 % y descuenta el impuesto que corresponde a tu mínimo personal y familiar, 5550 € si no tienes hijos. Divide la cuota entre el sueldo bruto y ese es tu porcentaje, con dos decimales y sin redondear hacia arriba."
  ],
  [
   "Tabla de retenciones según sueldo e hijos",
   "Sin hijos: 20.000 € llevan un 8,86 %; 30.000 €, un 16,42 %; 40.000 €, un 19,36 %; 50.000 €, un 22,4 %, y 60.000 €, un 24,44 %. Con dos hijos repartidos entre los dos progenitores, 25.000 € bajan del 14,09 al 12,15 %, y 30.000 €, del 16,42 al 14,8 %. La tabla de la calculadora se rehace con tu familia para que veas otros sueldos."
  ],
  [
   "Situación 1, 2 o 3: cuál marcar",
   "Es la casilla del modelo 145, el papel que firmas en la empresa. La 1 es para quien vive solo con sus hijos. La 2, para quien está casado y cuyo cónyuge gana como mucho 1500 € al año. La 3 es todo lo demás: solteros sin hijos, parejas en las que trabajan los dos y parejas no casadas. Con 25.000 € y dos hijos, pasar de la 3 a la 2 baja la retención del 12,15 al 9,86 %."
  ],
  [
   "¿Mis hijos cuentan enteros o a medias?",
   "Si los dos progenitores tenéis derecho a aplicarlos, cada uno usa la mitad, también en la nómina. Por eso la calculadora viene con un 1 en ese campo. Los menores de 3 años suman 2800 € más al mínimo. Un hijo de 1 año, a medias, baja la retención de 25.000 € al 12,11 %; uno de 10 años, al 13,18 %."
  ],
  [
   "Me retienen menos de lo que sale: ¿es un problema?",
   "Suele pasar si cambiaste de empresa, si te subieron el sueldo a mitad de año o si el modelo 145 está sin actualizar. No pierdes dinero: la declaración de la renta ajusta la diferencia, aunque quizá te salga a pagar. Puedes pedir por escrito un porcentaje mayor. Uno menor que el calculado, no."
  ],
  [
   "Ejemplo práctico",
   "Pablo gana 25.000 € en 14 pagas, está casado, su mujer también trabaja y tienen un hijo de 10 años. Marca la situación 3 y deja el hijo repartido. Su retención es del 13,18 %: 3295 € al año, 235,36 € en cada paga. Sin el hijo sería del 14,09 % y pagaría 227,50 € más al año."
  ]
 ],
 "faq": [
  [
   "¿Cuánto me retienen con 30.000 euros brutos?",
   "El 16,42 % sin hijos: 4926 € al año, 351,86 € en cada una de 14 pagas."
  ],
  [
   "¿Desde qué sueldo se retiene IRPF?",
   "En la situación 3, desde 15.876 € al año sin hijos, 16.342 con uno y 16.867 con dos o más. Si tu cónyuge casi no tiene ingresos, desde 17.197 € sin hijos."
  ],
  [
   "¿Cuál es la retención mínima en un contrato temporal?",
   "El 2 % si dura menos de un año. Es un mínimo: si el cálculo da más, se aplica el resultado. Si tu sueldo no llega al límite por debajo del cual no se retiene (artículo 81 del Reglamento del IRPF), no te retienen nada, ni siquiera ese 2 %."
  ],
  [
   "¿Baja la retención por tener una discapacidad?",
   "Sí. Con 25.000 € y un grado del 33 al 64 %, pasa del 14,09 al 8,17 %."
  ],
  [
   "¿Qué cambia en la retención de 2027?",
   "Los sueldos de menos de 23.171,89 € tendrán una rebaja de hasta 1033,58 € al año en la retención, de modo que quien cobre el salario mínimo (18.004 €) no tenga IRPF. Está en el Real Decreto-ley 38/2026. El cálculo de esta página es el de 2026 hasta que Hacienda publique el procedimiento del año nuevo."
  ]
 ],
 "fuentes": [
  [
   "Algoritmo de cálculo del tipo de retención 2026 (Agencia Tributaria)",
   "https://sede.agenciatributaria.gob.es/static_files/Sede/Programas_ayuda/Retenciones/2026/ALGORITMO_2026.pdf"
  ],
  [
   "Retenciones sobre rendimientos del trabajo 2026: límites, mínimos y situaciones familiares (Agencia Tributaria)",
   "https://sede.agenciatributaria.gob.es/static_files/common/internet/dep/aplicaciones/modelos/rw/retenciones2026.pdf"
  ],
  [
   "Novedades del Real Decreto-ley 38/2026 en retenciones de 2027 (Agencia Tributaria)",
   "https://sede.agenciatributaria.gob.es/Sede/irpf/novedades-impuesto/novedades-normativa-2026/real-decreto-ley-38-2026.html"
  ]
 ],
 "vigente": "diciembre de 2026"
}
PAGE*/
{id:'retencion-irpf-espana',name:'Retención de IRPF en nómina (España)',desc:'Porcentaje de IRPF que te corresponde en la nómina según sueldo, familia, hijos, discapacidad y contrato.',
 f:[['b','Sueldo bruto anual',25000,'$','Con pagas extra y variables previstos para todo el año.'],['s','Situación familiar (1, 2 o 3)',3,'','1: sin pareja y con hijos solo a tu cargo. 2: cónyuge con rentas de hasta 1500 € al año. 3: cualquier otra.'],['h','Hijos menores de 25 años a tu cargo',0,'hijos','Que vivan contigo y apenas tengan ingresos propios.'],['k','De ellos, menores de 3 años',0,'hijos'],['m','Los hijos se reparten con el otro progenitor: 1 sí, 0 no',1,'','1 es lo normal en pareja: cada uno aplica la mitad del mínimo por hijos.'],['g','Discapacidad: 0 no, 1 del 33 al 64 %, 2 del 65 % o más',0,''],['e','Tu edad',40,''],['t','Contrato de menos de un año: 1 sí, 0 no',0,'','La retención no puede bajar del 2 %.']],
 run(v){const s=Math.min(3,Math.max(1,Math.round(v.s)||3)),H=Math.min(10,Math.max(0,Math.floor(v.h))),K=Math.min(H,Math.max(0,Math.floor(v.k))),q=Math.round(v.m)>=1&&s!==1?.5:1,g=Math.min(2,Math.max(0,Math.round(v.g))),ed=v.e,t=Math.round(v.t)>=1;
  const esc=x=>{let c=0,p=0;for(const[l,r]of[[12450,.19],[20200,.24],[35200,.30],[60000,.37],[300000,.45],[Infinity,.47]]){if(x>p)c+=(Math.min(x,l)-p)*r;p=l}return c};
  const LIM={1:[0,17644,18694],2:[17197,18130,19262],3:[15876,16342,16867]};
  const calc=(b,s,H,K,q,g)=>{const m=b/12,base=Math.min(m,5101.2);let sol=0;if(m>5101.2){sol+=(Math.min(m,5611.32)-5101.2)*.0019;if(m>5611.32)sol+=(Math.min(m,7651.8)-5611.32)*.0021;if(m>7651.8)sol+=(m-7651.8)*.0024}
   const ss=(base*(t?.0655:.065)+sol)*12,rn=Math.max(0,b-ss),ga=Math.min(2000+[0,3500,7750][g],rn),red=rn<=14852?7302:rn<=17673.52?7302-1.75*(rn-14852):rn<=19747.5?2364.34-1.14*(rn-17673.52):0;
   const bas=Math.max(0,rn-ga-Math.max(0,red)-(H>2?600:0));let mf=5550+[0,3000,12000][g]+(ed>=65?1150:0)+(ed>=75?1400:0);for(let i=0;i<H;i++)mf+=([2400,2700,4000][i]??4500)*q;mf+=K*2800*q;
   let c=Math.max(0,esc(bas)-esc(mf));const s1=s===1&&H===0?3:s,lim=LIM[s1][Math.min(2,H)];if(b<=lim)c=0;else if(b<=35200)c=Math.min(c,.43*(b-lim));
   let T=b>0?Math.floor(c/b*10000+1e-6)/100:0;if(t&&b>lim)T=Math.max(2,T);return{T,I:Math.round(b*T)/100,ss,lim,mf}};
  const b=Math.max(0,v.b),o=calc(b,s,H,K,q,g),z=calc(b,3,0,0,1,0),N=x=>`${String(x).replace('.',',')} %`,L=[],A=[],B=[],rows=[];
  for(const x of [...new Set([17094,20000,25000,30000,35000,40000,50000,60000,b])].filter(x=>x>0).sort((a,c)=>a-c)){const w=calc(x,s,H,K,q,g),y=calc(x,3,0,0,1,0);L.push(fm(x));A.push(x-w.I);B.push(w.I);rows.push([fm(x),N(w.T),fm2(w.I),fm2(w.I/14),N(y.T)])}
  return{big:N(o.T),bigl:'Retención de IRPF que te corresponde en la nómina',
   stats:[['IRPF al año',fm2(o.I)],['IRPF en cada una de las 14 pagas',fm2(o.I/14)],['IRPF al mes con 12 pagas',fm2(o.I/12)],['Sin hijos ni otras circunstancias sería',N(z.T)],['Mínimo personal y familiar',fm2(o.mf)],['Sin retención hasta un sueldo de',fm(o.lim)]],
   chart:{L,A,B,an:'Sueldo sin la retención',bn:'IRPF'},head:['Bruto anual','Tu retención','IRPF al año','IRPF por paga (14)','Sin hijos'],rows,
   note:`Procedimiento de la Agencia Tributaria para 2026, con cotización del ${t?'6,55':'6,50'} % a la Seguridad Social.${s===1&&H===0?' La situación 1 exige tener hijos: se usa la 3.':''} No incluye ascendientes, pensión compensatoria, movilidad geográfica, vivienda comprada con préstamo antes de 2013, ni Ceuta, Melilla, Navarra y País Vasco.`}}}
