/*PAGE
{
 "pais": "es",
 "tema": "actualizar-alquiler",
 "busqueda": "actualizar alquiler ipc",
 "title": "Actualizar alquiler {año}: IPC, IRAV y tope del 2 %",
 "desc": "Calcula cuánto puede subir tu alquiler con el IPC o el IRAV. Aplica el tope del 2 % vigente hasta el 31 de diciembre de 2027 y te da la renta nueva.",
 "h1": "Actualizar el alquiler con el IPC o el IRAV",
 "intro": "Para actualizar el alquiler con el IPC o el IRAV, multiplica la renta por 1 más el índice, pero hasta el 31 de diciembre de 2027 la subida no puede pasar del 2 % si no hay un acuerdo nuevo. Un alquiler de 800 € sube como máximo a 816 €, aunque el IPC de noviembre de 2026 fuera del 4 % y el IRAV, del 2,32 %.",
 "art": [
  [
   "¿Cuánto pueden subirme el alquiler?",
   "Como mucho un 2 %, salvo que firmes otra cosa. Lo fija la disposición final sexta del Real Decreto-ley 29/2026, para las rentas que toca actualizar entre el 8 de octubre de 2026 y el 31 de diciembre de 2027. Alcanza a los contratos sujetos a la Ley de Arrendamientos Urbanos, sea cual sea el índice que tengan escrito. El 2 % es un techo, no una subida automática: si tu índice marca menos, se aplica el índice."
  ],
  [
   "Cuándo no puede subir nada",
   "Hay dos casos. El primero: tu renta ya está por encima del precio máximo que da el sistema estatal de índices de referencia (SERPAVI). Entonces el decreto dice que no procede ningún incremento. El segundo: tu contrato no dice que la renta se actualice. Sin esa cláusula, el artículo 18 de la Ley de Arrendamientos Urbanos no permite subirla mientras dure el contrato."
  ],
  [
   "¿IPC o IRAV? Qué índice te toca",
   "Mira la fecha de la firma. En los contratos desde el 26 de mayo de 2023, el límite es el IRAV, el índice que el INE publica cada mes para los alquileres de vivienda. En los anteriores manda lo que ponga el contrato, casi siempre el IPC. Mientras siga el tope del 2 %, la diferencia solo importa si uno de los dos baja de esa cifra."
  ],
  [
   "Cómo se comunica la subida",
   "La renta se actualiza cuando el contrato cumple un año más, no en enero para todos. Quien la pide tiene que avisar por escrito, indicar el porcentaje aplicado y, si la otra parte lo reclama, aportar el certificado del INE. La renta nueva se paga desde el mes siguiente al aviso. Los meses en que no se avisó no se pueden cobrar después."
  ],
  [
   "¿Qué pasará después de 2027?",
   "Si nadie prorroga el tope, las actualizaciones de 2028 volverán al índice del contrato. Puedes simularlo poniendo un 0 en el campo «La renta se actualiza antes de 2028»: con un índice del 4 %, 800 € pasarían a 832 €. El decreto también puede cambiar antes, así que comprueba la fecha de revisión de esta página."
  ],
  [
   "Ejemplo práctico",
   "Laura paga 800 € al mes y su contrato cumple un año en enero de 2027. Su índice es el IRAV de noviembre, un 2,32 %, que daría 818,56 €. Como no ha firmado ningún acuerdo nuevo, se aplica el tope: 816 €, 16 € más al mes y 192 € más al año. Si su contrato usara el IPC del 4 %, el tope le ahorraría 192 € en doce meses."
  ]
 ],
 "faq": [
  [
   "¿Cuánto sube un alquiler de 1000 euros?",
   "Con el tope del 2 %, 20 € al mes: pasa a 1020 €. Sin tope, con un IRAV del 2,32 %, serían 1023,20 €."
  ],
  [
   "¿Puede el casero pedirme más del 2 %?",
   "Puede proponértelo, pero solo vale si tú aceptas un acuerdo nuevo. Si no firmas, la subida se queda en el 2 % como máximo."
  ],
  [
   "¿Qué mes del índice se usa?",
   "El que diga tu contrato. Si no dice nada, el último publicado en la fecha de la actualización."
  ],
  [
   "¿El tope vale para locales y plazas de garaje?",
   "La norma habla de contratos de arrendamiento de vivienda. En un local se aplica lo pactado."
  ],
  [
   "¿El tope se aplica también si el casero es un particular?",
   "Sí. El decreto no distingue entre grandes tenedores y pequeños propietarios."
  ]
 ],
 "fuentes": [
  [
   "Real Decreto-ley 29/2026, disposición final sexta: límite a la actualización de la renta (BOE)",
   "https://www.boe.es/buscar/pdf/2026/BOE-A-2026-20823-consolidado.pdf"
  ],
  [
   "Índice de referencia de arrendamientos de vivienda, IRAV (INE)",
   "https://www.ine.es/uc/oC7D0Ncd"
  ],
  [
   "IPC de noviembre de 2026 (INE)",
   "https://www.ine.es/dyngs/Prensa/IPC1126.pdf"
  ],
  [
   "Ley 29/1994 de Arrendamientos Urbanos, artículo 18 (BOE)",
   "https://www.boe.es/buscar/act.php?id=BOE-A-1994-26003"
  ]
 ],
 "vigente": "diciembre de 2026"
}
PAGE*/
{id:'actualizar-alquiler-espana',name:'Actualizar el alquiler (España)',desc:'Cuánto puede subir tu alquiler este año con el IPC o el IRAV y el tope del 2 %.',
 f:[['r','Alquiler mensual actual',800,'$','La renta, sin comunidad, suministros ni garaje si van aparte.'],['i','Subida del índice de tu contrato (IRAV o IPC)',2.32,'%','IRAV de noviembre de 2026: 2,32 %. El IPC de ese mes fue del 4 %.'],['t','La renta se actualiza antes de 2028: 1 sí, 0 no',1,'','1 aplica el tope del 2 %, en vigor hasta el 31 de diciembre de 2027.'],['a','Subida pactada en un acuerdo nuevo',0,'%','Déjalo en 0 si no has firmado nada nuevo con la otra parte.'],['s','La renta supera el máximo de referencia: 1 sí, 0 no',0,'','Consúltalo en el SERPAVI, el índice oficial del Ministerio de Vivienda. Si lo supera, no puede subir.']],
 run(v){const r=Math.max(0,v.r),i=Math.max(0,v.i),t=Math.round(v.t)>=1,s=t&&Math.round(v.s)>=1,a=Math.max(0,v.a),P=s?0:t?(a>0?a:Math.min(i,2)):i,n=r*(1+P/100),sin=r*(1+i/100),N=x=>`${String(Math.round(x*100)/100).replace('.',',')} %`;
  const L=[],A=[],B=[],rows=[];for(const x of [...new Set([500,600,700,800,900,1000,1200,1500,r])].filter(x=>x>0).sort((p,q)=>p-q)){const z=x*P/100;L.push(fm(x));A.push(x);B.push(z);rows.push([fm2(x),fm2(x+z),fm2(z),fm2(z*12),fm2(x*(1+i/100))])}
  return{big:fm2(n),bigl:'Alquiler máximo después de actualizar',
   stats:[['Subida aplicada',N(P)],['Pagas de más cada mes',fm2(n-r)],['Pagas de más en un año',fm2((n-r)*12)],['Con el índice completo, sin tope',fm2(sin)],['El tope ahorra al inquilino en un año',fm2(Math.max(0,sin-n)*12)]],
   chart:{L,A,B,an:'Renta actual',bn:'Subida'},head:['Renta actual','Renta nueva','Subida al mes','Subida al año','Con el índice sin tope'],rows,
   note:s?'La renta está por encima del precio máximo de referencia: no procede ningún incremento (disposición final sexta del Real Decreto-ley 29/2026).':t?(a>0?'Has indicado un acuerdo nuevo: la subida es la que hayáis pactado, no la del 2 %.':`Sin acuerdo nuevo, la subida no puede pasar del 2 % aunque tu índice marque el ${N(i)}. Si el índice es menor que el 2 %, se aplica el índice.`):'Fuera del tope extraordinario se aplica el índice de tu contrato. En los contratos firmados desde el 26 de mayo de 2023 el límite es el IRAV.'}}}
