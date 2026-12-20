/*PAGE
{
 "pais": "mx",
 "tema": "credito-hipotecario",
 "busqueda": "simulador credito hipotecario",
 "title": "Simulador de crédito hipotecario México {año}: pago y CAT",
 "desc": "Simulador de crédito hipotecario en México: pago mensual con seguros, enganche y gastos de la firma, CAT estimado y el ingreso que necesitas. Sin registro.",
 "h1": "Simulador de crédito hipotecario (México)",
 "intro": "Por una casa de 2.000.000 de pesos con 20 % de enganche, a 20 años y con una tasa del 10,5 %, pagarías 16.874,08 pesos al mes con seguros. Este simulador de crédito hipotecario te dice además cuánto dinero necesitas el día de la firma y qué ingreso mensual conviene tener.",
 "art": [
  [
   "¿Cuánto se paga al mes por un crédito hipotecario?",
   "El pago tiene dos partes: la mensualidad fija de capital e intereses y los seguros de vida y de daños. Como regla rápida, al 10,5 % y 20 años cada 100.000 pesos de crédito cuestan unos 998 pesos al mes, sin seguros. Un crédito de 1.600.000 son 15.974,08 pesos; con 900 de seguros, 16.874,08."
  ],
  [
   "El dinero que piden el primer día",
   "El enganche es solo una parte. Hay que sumar la comisión por apertura, el avalúo y la escrituración, que incluye notario, impuestos y registro. En el ejemplo son 400.000 pesos de enganche, 16.000 de apertura, 9000 de avalúo y 120.000 de escrituras: 545.000 pesos. El porcentaje de escrituración cambia mucho entre estados; el 6 % es un valor de partida para que lo sustituyas por la cotización de tu notario."
  ],
  [
   "CAT y tasa: para comparar bancos, el CAT",
   "La tasa solo mide los intereses. El Costo Anual Total añade comisiones y seguros, y se publica sin IVA. Con una tasa del 10,5 %, el CAT estimado del ejemplo es del 12,2 %. Un banco con tasa más baja y seguros caros puede salir peor. Pide la oferta vinculante: es gratuita y el banco tiene que respetarla durante 20 días naturales."
  ],
  [
   "15 o 20 años",
   "A 15 años, el mismo crédito cuesta 18.586,38 pesos al mes: 1712,30 más. A cambio pagas 1.583.549 pesos de intereses en lugar de 2.233.779, unos 650.000 menos. Si la mensualidad corta te aprieta, otra opción es contratar a 20 años y adelantar capital cuando puedas. Pregunta antes si el banco cobra por los pagos anticipados."
  ],
  [
   "¿Cuánto cambia un punto de tasa?",
   "Con el mismo crédito a 20 años, una tasa del 9,5 % deja el pago en 15.814,10 pesos y una del 11,5 %, en 17.962,87. Cada punto son algo más de 1000 pesos al mes, por lo que vale la pena cotizar en varios bancos. Los intereses de un crédito para comprar casa habitación no llevan IVA; los de un crédito personal, sí."
  ],
  [
   "Ejemplo práctico",
   "Sofía quiere una casa de 2.000.000 de pesos y tiene 545.000 ahorrados, justo lo que piden enganche y gastos. Pide 1.600.000 a 20 años al 10,5 %. Pagará 16.874,08 pesos al mes con seguros. Para que eso no pase del 30 % de lo que gana, necesita ingresos de unos 56.247 pesos mensuales; puede sumar los de su pareja si firman juntos."
  ]
 ],
 "faq": [
  [
   "¿Cuánto debo ganar para un crédito de un millón y medio?",
   "Al 10,5 % y 20 años, la mensualidad es de 14.975,70 pesos. Con 900 de seguros, necesitas unos 52.919 pesos al mes para que el pago sea el 30 % de tu ingreso."
  ],
  [
   "¿Cuánto es el enganche mínimo?",
   "Depende del banco. La CONDUSEF habla de entre el 5 y el 20 % del valor. Con un 10 % en el ejemplo, el pago sube a 18.870,84 pesos."
  ],
  [
   "¿El simulador sirve para INFONAVIT?",
   "No. El INFONAVIT descuenta el pago de tu nómina y usa sus propias tasas según tu salario. Aquí calculas un crédito bancario en pesos con tasa fija."
  ],
  [
   "¿Por qué al principio casi todo son intereses?",
   "Porque se calculan sobre lo que debes. El primer año del ejemplo pagas 166.826 pesos de intereses y 24.863 de capital. La tabla muestra cómo cambia cada año."
  ],
  [
   "¿Los intereses de la hipoteca se deducen?",
   "Los intereses reales de la casa donde vives se pueden deducir en la declaración anual, con los límites de la Ley del ISR. Pide al banco la constancia de intereses."
  ]
 ],
 "fuentes": [
  [
   "Cómo seleccionar un crédito hipotecario (CONDUSEF)",
   "https://www.condusef.gob.mx/?idc=848&idcat=1&p=contenido"
  ],
  [
   "Comprar una vivienda: costos de la operación (CONDUSEF)",
   "https://webappsos.condusef.gob.mx/EducaTuCartera/eventos_comprarcasa.html"
  ],
  [
   "Ley del IVA, artículo 15, fracciones I y X: créditos hipotecarios (Cámara de Diputados)",
   "https://www.diputados.gob.mx/LeyesBiblio/pdf/LIVA.pdf"
  ],
  [
   "Ley del ISR, artículo 151: intereses reales de créditos hipotecarios (Cámara de Diputados)",
   "https://www.diputados.gob.mx/LeyesBiblio/pdf/LISR.pdf"
  ]
 ],
 "vigente": "diciembre de 2026"
}
PAGE*/
{id:'credito-hipotecario-mexico',name:'Crédito hipotecario (México)',desc:'Pago mensual con seguros, enganche, CAT estimado e ingreso que necesitas para un crédito hipotecario en pesos.',
 f:[['V','Valor de la vivienda',2000000,'$','El menor entre el precio de venta y el avalúo.'],['e','Enganche',20,'%','Lo que pagas de tu bolsa. Con menos enganche la tasa suele ser más alta.'],['r','Tasa de interés anual fija',10.5,'%','La de tu oferta, no el CAT.'],['n','Plazo',20,'años'],['s','Seguros de vida y daños al mes',900,'$','Aparecen en la tabla de amortización que te da el banco.'],['a','Comisión por apertura',1,'%','Sobre el crédito. Pon 0 si el banco no la cobra.'],['g','Gastos de escrituración',6,'%','Notario, impuestos y registro, sobre el valor. Cambia según el estado: pide la cotización al notario.'],['o','Avalúo y otros gastos iniciales',9000,'$']],
 run(v){const V=Math.max(0,v.V),e=Math.min(95,Math.max(0,v.e))/100,C=V*(1-e),N=Math.max(1,Math.min(40,Math.round(v.n)))*12,i=Math.max(0,v.r)/1200,s=Math.max(0,v.s),ap=C*Math.max(0,v.a)/100,o=Math.max(0,v.o),pay=(c,i,N)=>i?c*i/(1-(1+i)**-N):c/N,q=pay(C,i,N);
  const neto=C-ap-o;let cat=0;if(C>0&&neto>0&&(q+s)*N>neto){let lo=0,hi=1;for(let k=0;k<80;k++){const m=(lo+hi)/2;(q+s)*(1-(1+m)**-N)/m>neto?lo=m:hi=m}cat=(1+(lo+hi)/2)**12-1}
  const L=[],A=[],B=[],rows=[];let b=C;for(let y=1;y<=N/12;y++){let ii=0,cc=0;for(let m=0;m<12;m++){const t=b*i;ii+=t;cc+=q-t;b-=q-t}L.push(y);A.push(cc);B.push(ii);rows.push([y,cc,ii,s*12,Math.max(0,b)])}
  const p5=N>60?pay(C,i,N-60):0;
  return{big:fm2(q+s),bigl:'Pago mensual con seguros',
   stats:[['Monto del crédito',fm(C)],['Mensualidad de capital e intereses',fm2(q)],['CAT estimado, sin IVA',pc(cat,1)],['Dinero que necesitas al firmar',fm(V*e+V*Math.max(0,v.g)/100+ap+o)],['Intereses en todo el plazo',fm(q*N-C)],['Ingreso mensual recomendado (pago del 30 %)',fm((q+s)/.3)],...(p5?[[`Mensualidad a ${N/12-5} ${N/12-5===1?'año':'años'}`,fm2(p5+s)]]:[])],
   chart:{L,A,B,an:'Capital',bn:'Intereses'},head:['Año','Capital pagado','Intereses','Seguros','Saldo del crédito'],rows,
   note:'Tasa fija en pesos y pagos iguales. El CAT estimado suma intereses, comisión por apertura, avalúo y seguros; no incluye los gastos notariales. El de tu banco puede variar porque los seguros suelen calcularse sobre el saldo o el valor de la vivienda. Los intereses de un crédito para comprar casa habitación están exentos de IVA.'}}}
