/*PAGE
{
 "pais": "ar",
 "tema": "credito-uva",
 "busqueda": "simulador credito uva",
 "title": "Simulador crédito UVA Argentina {año}: cuota en pesos e inflación",
 "desc": "Simulá tu crédito hipotecario UVA: cuota inicial en pesos con el valor UVA del BCRA, cuánto sube con la inflación y qué parte de tu sueldo se lleva cada año.",
 "h1": "Simulador de crédito UVA (Argentina)",
 "intro": "Con este simulador de crédito UVA, un préstamo de 60.000.000 de pesos a 20 años con una tasa del 4,5 % sobre UVA arranca con una cuota de 379.590 pesos, usando el valor UVA de 2245,53 pesos que publicó el BCRA para el 15/12/2026. Lo que no te dice el banco es cuánto va a ser esa cuota después: poné la inflación y el aumento de sueldo que esperás y mirá, año por año, cuánto pesa en tu ingreso.",
 "art": [
  [
   "¿Cómo funciona un crédito en UVA?",
   "La UVA (unidad de valor adquisitivo) es una unidad que se ajusta todos los días por el CER, el coeficiente que sigue a la inflación. Según el texto ordenado de Política de crédito del Banco Central (sección 6), el día del desembolso tu deuda en pesos se convierte en UVA: 60.000.000 de pesos divididos por 2245,53 son 26.719,75 UVA. Desde ahí debés UVA, no pesos. Cada cuota se calcula en UVA con la tasa del contrato y se paga en pesos al valor de la UVA del día en que pagás. El BCRA calcula la UVA multiplicando 14,05 pesos, su valor al 31 de marzo de 2016, por la variación del CER desde esa fecha."
  ],
  [
   "La cuota en UVA es fija; la cuota en pesos, no",
   "Con el sistema francés, la cuota medida en UVA es siempre la misma: en el ejemplo, 169,04 UVA durante 240 meses. Lo que se mueve es su precio. Si la inflación es del 25 % anual, la UVA también sube más o menos eso y la cuota en pesos crece al mismo ritmo. Por eso conviene comparar la cuota con tu sueldo: si tu ingreso sube igual que la inflación, el esfuerzo se mantiene; si sube menos, cada año la cuota te come una parte mayor. La tabla del simulador muestra esa evolución para los escenarios que vos elijas."
  ],
  [
   "¿Cuánto tengo que ganar para un crédito UVA?",
   "El Banco Central no fija para los préstamos en UVA un porcentaje máximo de cuota sobre ingreso: su norma pide a las entidades que presten especial atención a la relación cuota/ingreso, y cada banco pone su propio tope en sus condiciones. Preguntá en tu banco qué porcentaje usa y si suma los ingresos de los cotitulares. Con el simulador podés ver qué porcentaje de tu ingreso neto representa la primera cuota y cómo cambia en el tiempo, para compararlo con lo que te pidan."
  ],
  [
   "Ejemplo práctico",
   "Martín y Julia piden 60.000.000 de pesos a 20 años al 4,5 % anual sobre UVA, con la UVA a 2245,53 pesos (15/12/2026). Deben 26.719,75 UVA y su cuota es de 169,04 UVA: 379.590 pesos el primer mes, el 12,7 % de los 3.000.000 que ganan entre los dos. Si la inflación fuera del 25 % anual y sus sueldos subieran un 20 %, dentro de cinco años la cuota sería de 1.158.416 pesos y pesaría el 15,5 % de su ingreso; en el último año llegaría al 27,5 %. En total devolverían 40.570 UVA: 91.101.510 pesos de hoy, aunque en pesos corrientes, con esa inflación, sumarían 1.733.928.415."
  ]
 ],
 "faq": [
  [
   "¿Cuánto vale hoy la UVA?",
   "El BCRA publica el valor diario por adelantado en sus Comunicaciones \"B\". Según la Comunicación \"B\" 13256, el 15/12/2026 vale 2245,53 pesos. Si firmás otro día, cambiá el valor en el simulador por el de esa fecha."
  ],
  [
   "¿Cómo se calcula la cuota de un crédito UVA?",
   "Dividí el monto en pesos por el valor de la UVA para saber cuántas UVA debés. Con la tasa y el plazo sale la cuota fija en UVA por sistema francés. Para pasarla a pesos, multiplicala por el valor de la UVA del día de pago."
  ],
  [
   "¿La cuota del crédito UVA siempre aumenta?",
   "Aumenta en pesos mientras haya inflación, porque la UVA sigue al CER. En UVA, en cambio, la cuota no cambia en todo el plazo con el sistema francés. Si un mes la inflación fuera negativa, la cuota en pesos bajaría."
  ],
  [
   "¿Por qué el saldo en pesos crece aunque pague todos los meses?",
   "Porque en los primeros años la cuota amortiza poco capital y la UVA sube con la inflación. El saldo en UVA baja desde la primera cuota, como muestra la tabla, pero multiplicado por una UVA más cara puede valer más pesos que lo que pediste."
  ],
  [
   "¿El simulador incluye seguros y gastos?",
   "No. Al otorgar el crédito hay seguros de vida e incendio, tasación, escritura y sellos, que cada banco y cada provincia cobran distinto. Pedí el costo financiero total (CFT) de la oferta para compararla."
  ]
 ],
 "fuentes": [
  [
   "BCRA: Comunicación \"B\" 13256, valores diarios de la UVA del 16/11/2026 al 15/12/2026",
   "https://www.bcra.gob.ar/archivos/Pdfs/comytexord/B13256.pdf"
  ],
  [
   "BCRA: texto ordenado de Política de crédito, sección 6 (financiaciones en UVA)",
   "https://www.bcra.gob.ar/archivos/Pdfs/Texord/t-polcre.pdf"
  ]
 ],
 "vigente": "diciembre de 2026"
}
PAGE*/
{id:'credito-uva-argentina',name:'Crédito UVA (Argentina)',desc:'Simulá un crédito hipotecario en UVA: cuota inicial en pesos, cuota en UVA, cuánto sube con la inflación y qué parte de tu ingreso se lleva.',
 f:[['M','Monto del crédito',60000000,'$','Lo que te presta el banco, en pesos.'],['u','Valor de la UVA hoy',2245.53,'$','Valor del 15/12/2026 publicado por el BCRA. Cambialo por el del día en que firmás.'],['r','Tasa anual sobre UVA (TNA)',4.5,'%','La tasa fija que el banco cobra además del ajuste por inflación.'],['n','Plazo',20,'años'],['y','Ingreso mensual neto del hogar',3000000,'$','Lo que cobran en mano quienes firman el crédito.'],['inf','Inflación anual esperada',25,'%','La UVA sigue al CER, que sigue a la inflación. Probá varios escenarios.'],['s','Aumento anual de tu ingreso',20,'%','Si tu sueldo sube menos que la inflación, la cuota pesa cada vez más.']],
 run(v){const M=Math.max(0,v.M),u=v.u>0?v.u:2245.53,r=Math.max(0,v.r)/1200,n=Math.max(1,Math.min(40,Math.round(v.n)||1)),N=n*12,y=Math.max(0,v.y),inf=Math.max(-0.5,v.inf/100),s=Math.max(-0.5,v.s/100);
  const U=M/u,qU=r?U*r/(1-(1+r)**-N):U/N,q0=qU*u;
  const rows=[],L=[],A=[],B=[];let b=U,tot=0,totI=0;
  for(let k=1;k<=n;k++){const f=(1+inf)**(k-1),uk=u*f,qk=qU*uk,yk=y*(1+s)**(k-1);let ca=0,ia=0;
   for(let mm=1;mm<=12;mm++){const fm_=(1+inf)**((12*(k-1)+mm-1)/12),it=b*r;ia+=it*u*fm_;ca+=(qU-it)*u*fm_;b-=qU-it}
   tot+=ca+ia;totI+=ia;L.push(k);A.push(ca);B.push(ia);
   rows.push([`Año ${k}`,uk,qk,yk>0?pc(qk/yk,1):'—',`${Math.max(0,b).toLocaleString('es-AR',{maximumFractionDigits:0})} UVA`,Math.max(0,b)*u*(1+inf)**k])}
  const q5=qU*u*(1+inf)**5,y5=y*(1+s)**5;
  return{big:fm(q0),bigl:'Cuota inicial en pesos',
   stats:[['Préstamo en UVA',`${U.toLocaleString('es-AR',{maximumFractionDigits:2})} UVA`],['Cuota fija en UVA',`${qU.toLocaleString('es-AR',{maximumFractionDigits:2})} UVA`],['La cuota se lleva de tu ingreso hoy',y>0?pc(q0/y,1):'—'],[`Cuota estimada dentro de 5 años`,fm(q5)],['Y su peso en tu ingreso entonces',y5>0?pc(q5/y5,1):'—'],['Total que pagarías en pesos (con esa inflación)',fm(tot)],['Lo mismo en pesos de hoy (sin la inflación)',fm(qU*N*u)],['Total pagado en UVA',`${(qU*N).toLocaleString('es-AR',{maximumFractionDigits:0})} UVA`]],
   chart:{L,A,B,an:'Capital',bn:'Intereses'},
   head:['Año','Valor UVA estimado','Cuota en pesos (primer mes del año)','Cuota / ingreso','Saldo en UVA','Saldo en pesos'],rows,
   note:'Sistema francés en UVA: la cuota se fija en UVA y se paga en pesos al valor de la UVA del día de pago (BCRA, Política de crédito, sección 6). Supone que la UVA sube al mismo ritmo que la inflación que pusiste; en la realidad sigue al CER. La cuota inicial usa el valor UVA que escribiste. No incluye seguros, gastos de otorgamiento, sellos ni escritura. El tope de cuota/ingreso lo fija cada banco.'}}}
