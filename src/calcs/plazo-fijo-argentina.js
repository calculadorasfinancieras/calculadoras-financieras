/*PAGE
{
 "pais": "ar",
 "tema": "plazo-fijo",
 "busqueda": "simulador plazo fijo",
 "title": "Simulador plazo fijo {año}: cuánto ganás con la TNA de tu banco",
 "desc": "Simulá tu plazo fijo en pesos: interés con la TNA del banco, TEA, renovaciones sucesivas y si le ganás a la inflación. Gratis, con tabla plazo a plazo.",
 "h1": "Simulador de plazo fijo (Argentina)",
 "intro": "Escribí cuánta plata vas a depositar, la TNA que te ofrece el banco, los días del plazo y cuántas veces pensás renovarlo. Vas a ver los intereses del primer plazo, lo que tendrías al final si renovás capital más intereses, la tasa efectiva anual (TEA) y, con la inflación mensual que esperás, si el plazo fijo le gana o no a la suba de precios.",
 "art": [
  [
   "¿Cómo se calculan los intereses de un plazo fijo?",
   "Los bancos publican una tasa nominal anual (TNA). Según el texto ordenado de Depósitos e inversiones a plazo del Banco Central, los intereses se calculan con divisor fijo de 365 días: interés = capital × TNA × días / 365. Con 1.000.000 de pesos al 30 % de TNA durante 30 días, el interés es de 24.657,53 pesos. Por norma del BCRA, el plazo mínimo de un plazo fijo tradicional a tasa fija es de 30 días; para los depósitos en UVA el mínimo es de 90 días."
  ],
  [
   "TNA y TEA: ¿cuál hay que mirar?",
   "La TNA no tiene en cuenta que, al renovar, cobrás intereses sobre los intereses. La TEA sí: el BCRA la define como (1 + TNA × días / 365) elevado a 365 / días, menos 1. Una TNA del 30 % a 30 días equivale a una TEA del 34,50 %, que es lo que ganarías en un año si renovaras todo cada mes a la misma tasa. Para comparar un plazo fijo con otra inversión o con la inflación anual, usá la TEA. Para comparar dos bancos al mismo plazo alcanza con la TNA."
  ],
  [
   "¿Le gana el plazo fijo a la inflación?",
   "Depende de la tasa y de la inflación de esos meses, que nadie conoce de antemano. El simulador te deja poner la inflación mensual que esperás (podés mirar el último dato del INDEC) y calcula la ganancia real: cuánto crece tu poder de compra después de descontar la suba de precios. Si la ganancia real sale negativa, el depósito te protege solo en parte. El plazo fijo en UVA ajusta el capital por inflación y paga una tasa adicional, pero exige un mínimo de 90 días."
  ],
  [
   "Ejemplo práctico",
   "Con 1.000.000 de pesos a una TNA del 30 % y 30 días, el primer plazo te deja 24.657,53 pesos de interés. Si renovás capital más intereses 12 veces seguidas a la misma tasa, al final tenés 1.339.506,58 pesos: 339.506,58 de intereses. La TEA es del 34,50 %. Con una inflación del 2 % mensual, los precios suben un 26,82 % en esos 360 días, así que la ganancia real es del 5,62 %."
  ]
 ],
 "faq": [
  [
   "¿Puedo simular un plazo fijo en dólares?",
   "Sí: escribí el monto en dólares y la TNA que paga tu banco por los plazos fijos en dólares, que es mucho más baja que la de pesos. La fórmula es la misma (capital × TNA × días / 365). Dejá la inflación en 0 o poné la de Estados Unidos, porque la inflación argentina no se aplica a un depósito en dólares."
  ],
  [
   "¿Cuánto gano con un plazo fijo de 1.000.000 a 30 días?",
   "Capital × TNA × 30 / 365. Con una TNA del 30 % son 24.657,53 pesos. Poné en el simulador la TNA que te ofrece tu banco hoy para ver la cifra exacta."
  ],
  [
   "¿Cuál es el plazo mínimo de un plazo fijo?",
   "30 días para el plazo fijo tradicional a tasa fija y 90 días para el plazo fijo en UVA, según el texto ordenado de Depósitos e inversiones a plazo del BCRA."
  ],
  [
   "¿Los intereses del plazo fijo pagan Ganancias?",
   "Para las personas humanas, ARCA incluye entre las exenciones del impuesto a las ganancias los intereses de los depósitos a plazo fijo en moneda nacional."
  ],
  [
   "¿Conviene renovar capital más intereses?",
   "Si no necesitás la plata, renovar los intereses hace que el dinero crezca más rápido: es la diferencia entre la TNA y la TEA. En la tabla podés ver cuánto suma cada renovación."
  ],
  [
   "¿Por qué el banco me muestra un interés distinto?",
   "Puede cambiar si el plazo no es exactamente el que pusiste, si la tasa tiene más decimales o si el banco descuenta algún gasto. La fórmula base del BCRA es la misma: capital × TNA × días / 365."
  ]
 ],
 "fuentes": [
  [
   "BCRA: texto ordenado de Depósitos e inversiones a plazo (puntos 1.12, 2.3 y 3.5)",
   "https://www.bcra.gob.ar/archivos/Pdfs/Texord/t-depinv.pdf"
  ],
  [
   "ARCA: exenciones del impuesto a las ganancias",
   "https://arca.gob.ar/gananciasYBienes/ganancias/conceptos-basicos/exenciones.asp"
  ]
 ],
 "vigente": "diciembre de 2026"
}
PAGE*/
{id:'plazo-fijo-argentina',name:'Plazo fijo (Argentina)',desc:'Simulá un plazo fijo en pesos: interés con la TNA, TEA, renovaciones y ganancia real frente a la inflación.',
 f:[['c','Capital a depositar',1000000,'$'],['r','TNA del banco',30,'%','La tasa nominal anual que te ofrece tu banco.'],['d','Días del plazo',30,'días'],['n','Plazos seguidos (renovaciones)',12,'veces'],['i','Inflación mensual esperada',2,'%','Para saber si le ganas a la inflación: usa la última del INDEC o tu estimación.']],
 run(v){let cap=Math.max(0,v.c);const c0=cap,r=Math.max(0,v.r)/100,d=Math.min(3650,Math.max(1,Math.round(v.d))),n=Math.min(120,Math.max(1,Math.round(v.n))),inf=Math.max(-0.5,v.i/100);
  let I=0;const rows=[],L=[],A=[],B=[];
  for(let k=1;k<=n;k++){const it=cap*r*d/365;I+=it;rows.push([`Plazo ${k}`,cap,it,cap+it]);cap+=it;L.push(k);A.push(c0);B.push(cap-c0)}
  const tea=Math.pow(1+r*d/365,365/d)-1,infT=Math.pow(1+inf,n*d/30)-1,real=c0>0?(cap/c0)/(1+infT)-1:0;
  return{big:fm(cap),bigl:`Tendrás al final de ${n*d} días`,
   stats:[['Interés del primer plazo',fm2(c0*r*d/365)],['Intereses totales',fm2(I)],['TEA',pc(tea)],['Inflación en el período',pc(infT)],['Ganancia real (sobre la inflación)',pc(real)]],
   chart:{L,A,B,an:'Capital inicial',bn:'Intereses acumulados'},
   head:['Plazo','Capital al inicio','Interés','Capital al final'],rows,
   note:(d<30?'Atención: el plazo mínimo de un plazo fijo tradicional es de 30 días. ':'')+'Interés = capital × TNA × días / 365 y TEA = (1 + TNA × días / 365)^(365 / días) − 1 (BCRA, texto ordenado de Depósitos e inversiones a plazo). Supone que cada renovación se hace a la misma TNA; la tasa real de cada banco cambia.'}}}
