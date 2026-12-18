/*PAGE
{
 "pais": "mx",
 "tema": "ptu",
 "busqueda": "reparto de utilidades",
 "title": "Reparto de utilidades {año}: calculadora de PTU (México)",
 "desc": "Calcula cuánto te toca de PTU: el 10 % de la utilidad de la empresa, mitad por días y mitad por salario, con el tope de tres meses y la parte exenta de ISR.",
 "h1": "Calculadora de reparto de utilidades (PTU)",
 "intro": "En el reparto de utilidades la empresa divide el 10 % de su ganancia fiscal entre los trabajadores: la mitad según los días que trabajó cada uno y la otra mitad según su salario. En una empresa con 2.000.000 de pesos de utilidad y unos 20 trabajadores, quien gana 12.000 pesos al mes y trabajó todo el año recibe 9269,84 pesos. Escribe los datos de tu empresa y los tuyos para saber cuánto te toca.",
 "art": [
  [
   "¿Cómo se calcula el reparto de utilidades?",
   "Se toma la renta gravable de la declaración anual y se saca el 10 %. Esa bolsa se parte en dos mitades iguales. La primera se divide entre todos los días trabajados por la plantilla y te toca esa cantidad por cada día tuyo. La segunda se divide entre la suma de los salarios y te toca una parte por cada peso que ganaste. Así, dos personas con el mismo sueldo cobran distinto si una trabajó medio año. Si quedó PTU sin cobrar del año anterior, se suma a la bolsa."
  ],
  [
   "¿De dónde saco los datos de la empresa?",
   "El patrón tiene que entregar a los trabajadores una copia de su declaración anual en los diez días siguientes a presentarla (artículo 121 de la Ley Federal del Trabajo): ahí está la renta gravable. La suma de días y de salarios la lleva la comisión mixta que prepara el proyecto de reparto, que debe colocarse en un lugar visible del centro de trabajo (artículo 125). Si solo conoces el número de compañeros, usa 365 días por cada uno y un sueldo medio: tendrás una cifra aproximada."
  ],
  [
   "El tope de tres meses",
   "Desde la reforma de 2021 nadie puede recibir más de tres meses de salario o, si es mayor, el promedio de la PTU que cobró en los tres últimos años. La calculadora aplica el que más te conviene. En el ejemplo, si la empresa ganara 10 millones en lugar de 2, te tocarían 46.349,21 pesos por la fórmula, pero cobrarías 36.000: tres meses de sueldo."
  ],
  [
   "¿Cuándo se paga y quién tiene derecho?",
   "Las empresas pagan a más tardar el 30 de mayo y los patrones personas físicas, el 29 de junio: 60 días después de la fecha de su declaración anual. Cobran los trabajadores de planta, aunque ya no estén en la empresa, y los eventuales con al menos 60 días trabajados en el año. No participan los directores, administradores y gerentes generales. Tampoco reparten las empresas en su primer año de funcionamiento."
  ],
  [
   "Ejemplo práctico",
   "Renta gravable de 2.000.000 de pesos, 7000 días trabajados entre todos y 3.600.000 pesos de salarios. La bolsa es de 200.000 pesos: 100.000 por días (14,2857 pesos por día) y 100.000 por salarios (0,0278 por peso). Con 365 días y 12.000 pesos al mes (146.000 al año) te tocan 5214,29 por días y 4055,56 por salario: 9269,84 pesos. Si se paga en 2027, 5221,80 están exentos y 4048,04 pagan ISR."
  ]
 ],
 "faq": [
  [
   "¿Cuánto me toca de utilidades si trabajé 6 meses?",
   "La mitad, aproximadamente, porque cuentan los días y lo que ganaste en ellos. En el ejemplo, con 180 días serían 4571,43 pesos."
  ],
  [
   "¿Las utilidades pagan ISR?",
   "Solo lo que pase de 15 días de salario mínimo: 4725,60 pesos en 2026 y 5221,80 en 2027, según el criterio del manual laboral y fiscal del SAT. Algunas empresas hacen el cálculo con 15 UMA (1759,65 pesos en 2026), y entonces retienen algo más; si fue de más, lo recuperas en la declaración anual."
  ],
  [
   "¿Qué hago si no me pagan las utilidades?",
   "Tienes un año para reclamarlas desde que debieron pagarte. Puedes pedir ayuda gratuita a la PROFEDET o a la procuraduría del trabajo de tu estado."
  ],
  [
   "Si ya no trabajo en la empresa, ¿me tocan utilidades?",
   "Sí, por los días que trabajaste en ese ejercicio. Si eras eventual, necesitas haber sumado al menos 60 días en el año."
  ],
  [
   "¿Las horas extras cuentan para el reparto?",
   "No. Solo el salario por cuota diaria, sin horas extras, gratificaciones ni prestaciones. Si ganas por comisión o a destajo se usa el promedio del año."
  ],
  [
   "¿Los trabajadores de confianza reciben utilidades?",
   "Sí, excepto los directores, administradores y gerentes generales. Su salario cuenta como máximo el del trabajador de base mejor pagado más un 20 %."
  ]
 ],
 "fuentes": [
  [
   "Reparto de utilidades 2026: manual laboral y fiscal (SAT y Secretaría del Trabajo)",
   "https://www.sat.gob.mx/minisitio/RepartodeUtilidades/documentos/manuallaboralfiscal2026.pdf"
  ],
  [
   "Ley Federal del Trabajo, artículos 117 a 131 (Cámara de Diputados)",
   "https://www.diputados.gob.mx/LeyesBiblio/pdf_mov/Ley_Federal_del_Trabajo.pdf"
  ],
  [
   "Ley del ISR, artículo 93: ingresos exentos (SAT)",
   "https://wwwmat.sat.gob.mx/articulo/15199/articulo-93"
  ],
  [
   "Salario mínimo 2027: 348,12 pesos el general y 462,91 en la frontera (Presidencia de la República)",
   "https://www.gob.mx/presidencia/prensa/salario-minimo-acumula-alza-historica-de-173-en-terminos-reales-en-2027-sera-de-348-12-pesos-el-general-y-462-91-en-frontera-presidenta"
  ]
 ],
 "vigente": "diciembre de 2026"
}
PAGE*/
{id:'ptu-mexico',name:'PTU: reparto de utilidades (México)',desc:'Cuánto te toca de utilidades: parte por días, parte por salario, tope de tres meses y parte exenta de ISR.',
 f:[['R','Utilidad fiscal de la empresa (renta gravable)',2000000,'$','Viene en la declaración anual que la empresa debe enseñar a los trabajadores.'],['D','Días trabajados por todos los trabajadores',7000,'días','La suma de los días de toda la plantilla con derecho. Con 20 personas todo el año son 7300.'],['W','Salarios de todos los trabajadores en el año',3600000,'$','Suma de los salarios por cuota diaria, sin horas extra ni prestaciones.'],['s','Tu sueldo mensual',12000,'$','Solo el salario fijo, sin bonos ni horas extra.'],['d','Días que trabajaste en el año',365,'días','Cuentan también incapacidad por riesgo de trabajo, maternidad y vacaciones.'],['p','Promedio de tu PTU en los últimos 3 años',0,'$','Déjalo en 0 si no lo sabes: solo sirve para subir el tope.'],['y','Año en que te pagan',2027,'','Cambia el salario mínimo con el que se calcula la exención.']],
 run(v){const R=Math.max(0,v.R),D=Math.max(1,v.D),W=Math.max(1,v.W),d=Math.min(365,Math.max(0,v.d)),s=Math.max(0,v.s),an=s/30*d,E=R*.1,Y=v.y>=2027?2027:2026,sm=Y===2027?348.12:315.04;
  const fd=E/2/D,fs=E/2/W,pd=Math.min(E/2,fd*d),ps=Math.min(E/2,fs*an),bru=pd+ps,tope=Math.max(3*s,Math.max(0,v.p)),tot=Math.min(bru,tope),ex=Math.min(tot,15*sm);
  const f4=x=>new Intl.NumberFormat('es-ES',{minimumFractionDigits:4,maximumFractionDigits:4}).format(x);
  const L=[],A=[],B=[],rows=[];for(const k of [60,90,120,180,240,300,365]){const a=Math.min(E/2,fd*k),b=Math.min(E/2,fs*s/30*k);L.push(k);A.push(a);B.push(b);rows.push([`${k} días`,a,b,Math.min(a+b,tope)])}
  return{big:fm2(tot),bigl:'PTU que te toca, antes de impuestos',
   stats:[['Utilidad a repartir (10 %)',fm2(E)],['Por días trabajados',fm2(pd)],['Por salario',fm2(ps)],['Tope legal',fm2(tope)],...(bru>tope?[['Lo que pasa del tope',fm2(bru-tope)]]:[]),[`Exento de ISR en ${Y}`,fm2(ex)],['Parte que paga ISR',fm2(tot-ex)]],
   chart:{L,A,B,an:'Por días trabajados',bn:'Por salario'},head:['Días trabajados','Por días','Por salario','PTU con tope'],rows,
   note:`Factor por día: ${f4(fd)} pesos. Factor por peso de salario: ${f4(fs)}. Tope: tres meses de salario o el promedio de tu PTU de los tres últimos años, lo que sea mayor (artículo 127, fracción VIII, de la LFT). Exención de 15 salarios mínimos (${fm2(sm)} al día en ${Y}), según el manual laboral y fiscal del SAT. Si tu contrato es eventual necesitas al menos 60 días trabajados en el año.`}}}
