/*PAGE
{
 "pais": "mx",
 "tema": "credito-automotriz",
 "busqueda": "simulador de credito automotriz",
 "title": "Simulador de crédito automotriz {año}: mensualidad y costo",
 "desc": "Simulador de crédito automotriz en México: mensualidad con IVA, pago inicial, seguro y costo total del auto a 12, 24, 36, 48, 60 y 72 meses. Gratis.",
 "h1": "Simulador de crédito automotriz (México)",
 "intro": "Un auto de 350.000 pesos con 20 % de enganche, a 48 meses y al 14 % anual, deja una mensualidad de 7969,74 pesos con IVA, más unos 1250 del seguro. El simulador de crédito automotriz compara todos los plazos y suma lo que acabas pagando por el auto: 459.043 pesos en este caso.",
 "art": [
  [
   "Qué incluye la mensualidad de un auto",
   "Capital, intereses e IVA de los intereses. El IVA es la parte que muchos anuncios dejan fuera: un crédito para uso personal paga el 16 % sobre los intereses, y en el ejemplo son 14.144 pesos. Sin ese impuesto la mensualidad parecería de 7651,41 pesos. Pregunta siempre si el número que te dan ya lo lleva."
  ],
  [
   "¿A cuántos meses conviene financiarlo?",
   "Alargar el plazo baja el pago y encarece el auto. Con los datos del ejemplo, a 24 meses pagas 13.741,80 al mes y 49.803 pesos entre intereses e IVA. A 60 meses son 6844,81 al mes, pero 130.689 pesos de financiamiento. Además, un auto pierde valor rápido: en plazos largos puedes deber más de lo que te darían por él."
  ],
  [
   "El pago inicial",
   "Al recoger el auto pagas el enganche, la comisión por apertura con su IVA y el primer año de seguro. Son 70.000 + 6496 + 15.000 = 91.496 pesos, sin contar placas, tenencia ni accesorios. Algunas financieras suman el seguro al crédito: la mensualidad sube y pagas intereses también por la póliza."
  ],
  [
   "Cómo saber si la tasa es buena",
   "Según el Banco de México, los créditos automotrices que dieron los bancos entre noviembre de 2024 y octubre de 2025 tuvieron una tasa promedio del 14,1 % antes de IVA, con un plazo medio de 55 meses. Si te ofrecen el 12 %, la mensualidad del ejemplo baja a 7640,18 pesos. Ojo con las promociones de tasa cero: compara el precio del auto con el que tendría pagando de contado, porque el descuento perdido también es un costo."
  ],
  [
   "Más enganche, menos intereses",
   "Pasar del 20 al 40 % de enganche reduce el crédito de 280.000 a 210.000 pesos y la mensualidad, a 5977,30. El financiamiento cuesta 76.910 pesos con IVA en lugar de 102.547. Si vas a vender tu auto actual, cuenta ese dinero como enganche."
  ],
  [
   "Ejemplo práctico",
   "Luis compra un auto de 350.000 pesos. Da 70.000 de enganche y financia 280.000 a 48 meses al 14 %. Paga 7969,74 pesos cada mes, 88.403 de intereses y 14.144 de IVA en total. Con la comisión por apertura, el auto le cuesta 459.043 pesos, 109.043 más que de contado. Su CAT estimado, sin IVA ni seguro, es del 16,2 %."
  ]
 ],
 "faq": [
  [
   "¿Cuánto se paga al mes por un auto de 350.000 pesos?",
   "Con 20 % de enganche y una tasa del 14 %, 9877,18 pesos a 36 meses, 7969,74 a 48 y 6844,81 a 60, con IVA y sin seguro."
  ],
  [
   "¿El seguro es obligatorio?",
   "Las financieras piden cobertura amplia mientras dure el crédito. Puedes cotizarla por tu cuenta antes de aceptar la de la agencia."
  ],
  [
   "¿Puedo pagar el crédito antes de tiempo?",
   "Pregunta por las condiciones antes de firmar. Si adelantas capital al principio ahorras más, porque los intereses se calculan sobre lo que debes."
  ],
  [
   "¿Por qué mi CAT es más alto que mi tasa?",
   "Porque el CAT suma la comisión por apertura y otros cargos, y expresa los intereses como costo anual compuesto."
  ],
  [
   "¿Es mejor crédito o arrendamiento?",
   "Con el crédito el auto es tuyo al terminar. En el arrendamiento pagas por usarlo y al final eliges si lo compras. Compara el costo total de los dos, con seguro y valor final."
  ]
 ],
 "fuentes": [
  [
   "Indicadores básicos de créditos automotrices, datos a octubre de 2025 (Banco de México)",
   "https://www.banxico.org.mx/publicaciones-y-prensa/rib-creditos-automotrices/%7BA7049ADE-932D-F95A-BBB6-F1188DE67C39%7D.pdf"
  ],
  [
   "Crédito de auto: cuánto cuesta con el seguro (CONDUSEF)",
   "https://www.condusef.gob.mx/documentos/rcd/quien_es_quien/qq-cred-auto-junio-2025.pdf"
  ],
  [
   "Ley del IVA, artículos 15, fracción X, y 18-A: IVA de los intereses (Cámara de Diputados)",
   "https://www.diputados.gob.mx/LeyesBiblio/pdf/LIVA.pdf"
  ]
 ],
 "vigente": "diciembre de 2026"
}
PAGE*/
{id:'credito-automotriz-mexico',name:'Crédito automotriz (México)',desc:'Mensualidad de un auto a crédito con IVA de los intereses, comisión por apertura y seguro, y comparación por plazo.',
 f:[['P','Precio del auto',350000,'$','Precio de lista con IVA, menos el bono o descuento que te den.'],['e','Enganche',20,'%','También cuenta el auto que dejes a cuenta.'],['r','Tasa de interés anual, sin IVA',14,'%','El promedio de los bancos fue del 14,1 % entre noviembre de 2024 y octubre de 2025 (Banxico).'],['n','Plazo',48,'meses'],['a','Comisión por apertura, sin IVA',2,'%','Sobre el crédito.'],['s','Seguro de cobertura amplia, al año',15000,'$','Es obligatorio mientras debes el auto.'],['i','IVA sobre los intereses',16,'%','Déjalo en 16 si eres persona física sin actividad empresarial.']],
 run(v){const P=Math.max(0,v.P),en=P*Math.min(95,Math.max(0,v.e))/100,C=P-en,N=Math.max(1,Math.min(96,Math.round(v.n))),w=Math.max(0,v.i)/100,r=Math.max(0,v.r)/1200,s=Math.max(0,v.s),cm=C*Math.max(0,v.a)/100,pay=(i,n)=>i?C*i/(1-(1+i)**-n):C/n;
  const z=n=>{const q=pay(r*(1+w),n),f=q*n-C;return{q,it:f/(1+w),iv:f-f/(1+w)}},o=z(N),q0=pay(r,N);let cat=0;if(C>0&&q0*N>C-cm&&C>cm){let lo=0,hi=1;for(let k=0;k<80;k++){const m=(lo+hi)/2;q0*(1-(1+m)**-N)/m>C-cm?lo=m:hi=m}cat=(1+(lo+hi)/2)**12-1}
  const L=[],A=[],B=[],rows=[];for(const n of [...new Set([12,24,36,48,60,72,N])].sort((a,b)=>a-b)){const x=z(n);L.push(n);A.push(C);B.push(x.it+x.iv);rows.push([n===1?'1 mes':`${n} meses`,fm2(x.q),fm2(x.it+x.iv),fm2(P+x.it+x.iv+cm*(1+w)),fm2(x.q+s/12)])}
  return{big:fm2(o.q),bigl:`Mensualidad durante ${N} ${N===1?'mes':'meses'}`,
   stats:[['Monto del crédito',fm(C)],['Intereses',fm(o.it)],['IVA de los intereses',fm(o.iv)],['Mensualidad más seguro',fm2(o.q+s/12)],['Pago inicial: enganche, apertura y seguro',fm(en+cm*(1+w)+s)],['Costo total del auto, sin seguro',fm(P+o.it+o.iv+cm*(1+w))],['CAT estimado, sin IVA ni seguro',pc(cat,1)]],
   chart:{L,A,B,an:'Crédito',bn:'Intereses con IVA'},head:['Plazo','Mensualidad','Intereses con IVA','Costo total del auto','Mensualidad más seguro'],rows,
   note:'Mensualidad fija con el IVA de los intereses incluido. La Ley del IVA permite a las financieras calcular ese impuesto sobre el interés real, descontando la inflación: si la tuya lo hace, pagarás algo menos. La comisión por apertura lleva IVA y se paga al contratar.'}}}
