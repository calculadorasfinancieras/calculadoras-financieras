"""Guías: artículos que responden búsquedas concretas y enlazan a una calculadora.

Las cifras de los ejemplos salen del mismo código que las calculadoras (src/template.html).
Cada guía: slug, calc (calculadora relacionada), title, desc, h1, intro, body (HTML).
"""

GUIDES = [
 {
  "slug": "cuota-hipoteca-150000-euros",
  "calc": "prestamo",
  "title": "¿Cuánto se paga al mes por una hipoteca de 150.000 €? Tabla por plazo y tipo",
  "desc": "Cuota mensual e intereses totales de una hipoteca de 150.000 € a 15, 20, 25 y 30 años con tipos del 2 % al 4 %. Tabla, ejemplos y cuándo conviene amortizar.",
  "h1": "¿Cuánto se paga al mes por una hipoteca de 150.000 €?",
  "intro": "La cuota depende de dos cosas: el plazo y el tipo de interés. Aquí tienes la tabla completa y lo que de verdad cuesta cada opción.",
  "body": """
<h2>Cuota mensual de una hipoteca de 150.000 €</h2>
<p>Con el sistema francés, el habitual en España, la cuota es fija durante todo el préstamo. Esta tabla muestra la cuota mensual para cada combinación de plazo y tipo de interés (TIN):</p>
<div class="tblw"><table>
<thead><tr><th>Plazo</th><th>2 %</th><th>2,5 %</th><th>3 %</th><th>3,5 %</th><th>4 %</th></tr></thead>
<tbody>
<tr><td>15 años</td><td>965,26 €</td><td>1.000,18 €</td><td>1.035,87 €</td><td>1.072,32 €</td><td>1.109,53 €</td></tr>
<tr><td>20 años</td><td>758,83 €</td><td>794,85 €</td><td>831,90 €</td><td>869,94 €</td><td>908,97 €</td></tr>
<tr><td>25 años</td><td>635,78 €</td><td>672,93 €</td><td>711,32 €</td><td>750,94 €</td><td>791,76 €</td></tr>
<tr><td>30 años</td><td>554,43 €</td><td>592,68 €</td><td>632,41 €</td><td>673,57 €</td><td>716,12 €</td></tr>
</tbody></table></div>
<h2>Lo que pagas en intereses</h2>
<p>Alargar el plazo baja la cuota, pero encarece mucho el préstamo. Intereses totales que pagarías por los mismos 150.000 €:</p>
<div class="tblw"><table>
<thead><tr><th>Plazo</th><th>2 %</th><th>3 %</th><th>4 %</th></tr></thead>
<tbody>
<tr><td>15 años</td><td>23.747 €</td><td>36.457 €</td><td>49.716 €</td></tr>
<tr><td>20 años</td><td>32.118 €</td><td>49.655 €</td><td>68.153 €</td></tr>
<tr><td>25 años</td><td>40.734 €</td><td>63.395 €</td><td>87.527 €</td></tr>
<tr><td>30 años</td><td>49.595 €</td><td>77.666 €</td><td>107.804 €</td></tr>
</tbody></table></div>
<p>Al 3 %, pasar de 25 a 30 años baja la cuota unos 79 € al mes, pero añade más de 14.000 € de intereses.</p>
<h2>Cómo se calcula la cuota</h2>
<p>La fórmula del sistema francés es <code>cuota = C·i / (1 − (1 + i)^−N)</code>, donde C es el importe (150.000 €), i el tipo mensual (TIN anual entre 12) y N el número de cuotas. Al 3 % y 25 años: i = 0,0025 y N = 300, lo que da 711,32 € al mes.</p>
<h2>¿Y si amortizo un poco cada año?</h2>
<p>En el mismo ejemplo (150.000 € al 3 % a 25 años), adelantar 3.000 € al año manteniendo la cuota liquida la hipoteca en unos 17 años en lugar de 25, y los intereses bajan de 63.395 € a unos 41.241 €. Antes de hacerlo, revisa si tu banco cobra comisión por amortización anticipada.</p>
<h2>Lo que no incluye la cuota</h2>
<p>A la cuota hay que sumar seguros (hogar y, a menudo, vida) si el banco los exige o bonifica el tipo, y en hipotecas variables la cuota cambia en cada revisión según el índice de referencia. Los gastos de compra (impuestos, notaría y registro) se pagan aparte, al firmar.</p>
<p>Si más adelante adelantas dinero, la <a href="/amortizar-hipoteca/">calculadora para amortizar hipoteca</a> compara cuánto ahorras reduciendo cuota o plazo.</p>
"""},
 {
  "slug": "diferencia-tin-tae",
  "calc": "deposito",
  "title": "Diferencia entre TIN y TAE explicada con ejemplos",
  "desc": "Qué es el TIN, qué es la TAE y por qué no coinciden. Ejemplos con depósitos y préstamos, fórmula de la TAE y cuál mirar para comparar productos.",
  "h1": "TIN y TAE: qué son y en qué se diferencian",
  "intro": "Son los dos porcentajes que aparecen en cualquier depósito, cuenta o préstamo. Uno dice cuánto te pagan o cobran; el otro sirve para comparar.",
  "body": """
<h2>Qué es el TIN</h2>
<p>El TIN (tipo de interés nominal) es el porcentaje que el banco aplica sobre tu dinero o tu deuda en un año, sin tener en cuenta cada cuánto te paga los intereses ni las comisiones. Es el tipo que se usa para calcular cada pago.</p>
<h2>Qué es la TAE</h2>
<p>La TAE (tasa anual equivalente) traduce ese tipo a una cifra anual comparable. Tiene en cuenta la frecuencia con que se pagan los intereses y, en los préstamos, también las comisiones y algunos gastos obligatorios. Por eso es la cifra que debes mirar para comparar dos productos.</p>
<p>Sin comisiones, la fórmula es <code>TAE = (1 + TIN/n)^n − 1</code>, donde n es el número de pagos de intereses al año.</p>
<h2>Ejemplo con un depósito</h2>
<p>Un depósito de 10.000 € a 12 meses con un TIN del 3 %:</p>
<ul>
<li>Si paga los intereses una vez al año, la TAE es del 3 %.</li>
<li>Si los paga cada mes, la TAE sube al 3,04 %, porque puedes reinvertir cada pago y generar intereses sobre intereses.</li>
</ul>
<p>En los dos casos cobras 300 € brutos en el año. En España el banco retiene un 19 % a cuenta del IRPF (57 €), así que recibes 243 € netos.</p>
<h2>En un préstamo, la TAE suele ser mayor que el TIN</h2>
<p>En hipotecas y préstamos personales la TAE incluye comisiones de apertura y otros costes obligatorios. Un préstamo con un TIN bajo pero una comisión de apertura alta puede tener una TAE peor que otro con un TIN algo más alto y sin comisiones. Por eso, para pedir dinero prestado, compara siempre la TAE.</p>
<h2>Resumen rápido</h2>
<ul>
<li><strong>TIN:</strong> lo que se usa para calcular los intereses de cada pago.</li>
<li><strong>TAE:</strong> el coste o rendimiento real anual, útil para comparar.</li>
<li>Para ahorrar, busca la TAE más alta; para pedir prestado, la más baja.</li>
</ul>
<p>Para saber la TAE real de una oferta de préstamo con su comisión de apertura y sus gastos, usa la <a href="/tae-espana/">calculadora para calcular la TAE de un préstamo</a>.</p>
"""},
 {
  "slug": "interes-compuesto-ejemplos",
  "calc": "interes-compuesto",
  "title": "Interés compuesto: cuánto ganas ahorrando 100, 200 o 500 € al mes",
  "desc": "Ejemplos reales de interés compuesto con aportaciones mensuales de 100, 200 y 500 € a 10, 20 y 30 años. Cuánto aportas, cuánto ganas y qué valor tendrá con inflación.",
  "h1": "Cuánto ganas con el interés compuesto: ejemplos mes a mes",
  "intro": "El interés compuesto hace que tus ganancias generen nuevas ganancias. Con aportaciones pequeñas y tiempo suficiente, la diferencia es enorme.",
  "body": """
<h2>Qué es el interés compuesto</h2>
<p>Cuando reinviertes los intereses, el año siguiente ganas intereses sobre una cantidad mayor. Cada año la base crece, y el crecimiento se acelera. La fórmula básica es <code>VF = P·(1 + r)^n</code>, y con aportaciones periódicas se calcula mes a mes.</p>
<h2>Ejemplos con una rentabilidad del 6 % anual</h2>
<p>Partiendo de cero, aportando cada mes y con una rentabilidad constante del 6 % anual:</p>
<div class="tblw"><table>
<thead><tr><th>Aportación</th><th>10 años</th><th>20 años</th><th>30 años</th></tr></thead>
<tbody>
<tr><td>100 € al mes</td><td>16.388 €</td><td>46.204 €</td><td>100.452 €</td></tr>
<tr><td>200 € al mes</td><td>32.776 €</td><td>92.408 €</td><td>200.903 €</td></tr>
<tr><td>500 € al mes</td><td>81.940 €</td><td>231.020 €</td><td>502.258 €</td></tr>
</tbody></table></div>
<p>Con 200 € al mes durante 30 años aportas 72.000 €; el resto, 128.903 €, lo ponen los intereses. Con 500 € al mes llegarías a algo más de medio millón habiendo aportado 180.000 €.</p>
<h2>El tiempo pesa más que la cantidad</h2>
<p>Fíjate en que pasar de 20 a 30 años más que duplica el resultado. 10.000 € invertidos una sola vez al 7 % anual se convierten en unos 81.165 € en 30 años sin aportar nada más: el 88 % del saldo final son intereses.</p>
<h2>No te olvides de la inflación</h2>
<p>Si los precios suben un 2 % al año, esos 200.903 € dentro de 30 años equivalen a unos 110.913 € de hoy. Siguen siendo muchos más que los 72.000 € aportados, pero conviene pensar en dinero de hoy.</p>
<h2>Cosas a tener en cuenta</h2>
<ul>
<li>Las rentabilidades reales no son constantes: hay años buenos y malos.</li>
<li>Los impuestos y las comisiones reducen el resultado; una comisión del 1,5 % anual puede llevarse más de una cuarta parte en 30 años.</li>
<li>Las rentabilidades pasadas no garantizan las futuras.</li>
</ul>
"""},
 {
  "slug": "comisiones-fondos-inversion",
  "calc": "comisiones",
  "title": "Cuánto te quitan las comisiones de un fondo de inversión en 20 o 30 años",
  "desc": "Compara un fondo indexado con comisión del 0,2 % frente a fondos del 1 % y 1,8 %. Ejemplo con 10.000 € y 200 € al mes: lo que pierdes a 20 y 30 años.",
  "h1": "Cuánto cuestan de verdad las comisiones de un fondo",
  "intro": "Un 1,8 % al año parece poco. Pero se cobra cada año sobre todo tu dinero, y a largo plazo puede llevarse casi un tercio del resultado.",
  "body": """
<h2>El ejemplo</h2>
<p>Invertimos 10.000 € iniciales, aportamos 200 € al mes y suponemos una rentabilidad bruta del 6 % anual. Sin ninguna comisión tendríamos 125.510 € a 20 años y 261.129 € a 30 años. Esto es lo que se pierde según la comisión anual total:</p>
<div class="tblw"><table>
<thead><tr><th>Comisión anual</th><th>Coste a 20 años</th><th>Coste a 30 años</th><th>Parte perdida a 30 años</th></tr></thead>
<tbody>
<tr><td>0,2 % (fondo indexado barato)</td><td>3.450 €</td><td>11.007 €</td><td>4,2 %</td></tr>
<tr><td>1 %</td><td>16.177 €</td><td>50.000 €</td><td>19,1 %</td></tr>
<tr><td>1,8 % (gestión activa típica)</td><td>27.354 €</td><td>82.085 €</td><td>31,4 %</td></tr>
</tbody></table></div>
<h2>Por qué pesan tanto</h2>
<p>La comisión de gestión no se cobra sobre lo que ganas, sino sobre todo tu patrimonio, cada año. Además, el dinero que se va en comisiones deja de generar rentabilidad compuesta. Por eso el coste crece mucho más que en proporción al tiempo.</p>
<h2>Dónde ver la comisión real</h2>
<p>Busca en el documento de datos fundamentales del fondo (DFI) los «gastos corrientes» o el TER. Incluye la comisión de gestión, la de depósito y otros gastos. Los fondos indexados suelen estar entre el 0,1 % y el 0,5 %; muchos fondos de gestión activa y planes de pensiones, entre el 1,5 % y el 2 %.</p>
<h2>¿Merece la pena pagar más?</h2>
<p>Solo si el fondo bate a su índice de referencia, después de comisiones, de forma sostenida. Muchos fondos de gestión activa no lo consiguen a largo plazo, así que conviene comparar su rentabilidad neta con la de un indexado equivalente antes de decidir. Esto no es una recomendación de inversión: compara con tus propios datos.</p>
"""},
 {
  "slug": "cuanto-ahorrar-para-jubilarse",
  "calc": "jubilacion",
  "title": "¿Cuánto dinero necesito para jubilarme? La regla del 4 % con ejemplos",
  "desc": "Cuánto patrimonio necesitas para vivir de tus inversiones según la regla del 4 %, cuántos años tardarás ahorrando 500 o 1.000 € al mes y qué tasa de retiro es prudente.",
  "h1": "¿Cuánto dinero necesito para jubilarme?",
  "intro": "La regla del 4 % da una respuesta sencilla: unas 25 veces lo que gastas al año. Veamos de dónde sale y cuánto se tarda en llegar.",
  "body": """
<h2>La regla del 4 %</h2>
<p>Estudios históricos con carteras de acciones y bonos (Bengen en 1994 y el llamado estudio Trinity) encontraron que retirar cada año un 4 % del patrimonio inicial, ajustado por inflación, aguantó unos 30 años en casi todos los periodos analizados. De ahí sale el objetivo de ahorrar 25 veces tu gasto anual.</p>
<div class="tblw"><table>
<thead><tr><th>Gasto anual</th><th>Al mes</th><th>Patrimonio (4 %)</th><th>Más prudente (3,5 %)</th></tr></thead>
<tbody>
<tr><td>18.000 €</td><td>1.500 €</td><td>450.000 €</td><td>514.286 €</td></tr>
<tr><td>24.000 €</td><td>2.000 €</td><td>600.000 €</td><td>685.714 €</td></tr>
<tr><td>30.000 €</td><td>2.500 €</td><td>750.000 €</td><td>857.143 €</td></tr>
</tbody></table></div>
<h2>¿Cuánto se tarda en llegar?</h2>
<p>Supongamos que quieres gastar 24.000 € al año (600.000 € de objetivo), ya tienes 20.000 € invertidos y consigues una rentabilidad real del 4 % anual (después de inflación):</p>
<ul>
<li>Ahorrando 500 € al mes, tardarías unos 37,3 años.</li>
<li>Ahorrando 1.000 € al mes, unos 25,9 años.</li>
</ul>
<h2>Qué tener en cuenta</h2>
<ul>
<li>Usa rentabilidad <strong>real</strong> (ya descontada la inflación), así el gasto queda expresado en dinero de hoy.</li>
<li>Si tu jubilación puede durar más de 30 años, una tasa del 3 al 3,5 % es más prudente.</li>
<li>Si vas a cobrar una pensión pública, resta su importe anual del gasto: solo necesitas cubrir la diferencia.</li>
<li>El cálculo no incluye impuestos.</li>
</ul>
"""},
 {
  "slug": "que-hipoteca-puedo-pagar-segun-sueldo",
  "calc": "cuanta-hipoteca",
  "title": "¿Qué hipoteca puedo pagar con mi sueldo? Ejemplos con 1.500, 2.000 y 3.000 €",
  "desc": "Precio máximo de vivienda y cuota según tus ingresos netos, con la regla del 30 %, la financiación del 80 % y los gastos de compra. Ejemplos y el límite de los ahorros.",
  "h1": "¿Qué hipoteca puedo pagar con mi sueldo?",
  "intro": "Los bancos miran dos cosas: que la cuota no supere cierto porcentaje de tus ingresos y que tengas ahorros para la entrada y los gastos.",
  "body": """
<h2>La regla del 30–35 %</h2>
<p>Los bancos suelen pedir que la cuota de todas tus deudas no supere entre el 30 % y el 35 % de tus ingresos netos. Además, en vivienda habitual financian como máximo el 80 % del precio de tasación: el 20 % restante y los gastos de compra los tienes que poner tú.</p>
<h2>Precio máximo según tus ingresos</h2>
<p>Con una cuota máxima del 30 % de los ingresos, hipoteca a 30 años al 3 %, financiación del 80 % y un 10 % de gastos de compra:</p>
<div class="tblw"><table>
<thead><tr><th>Ingresos netos al mes</th><th>Cuota máxima</th><th>Precio de vivienda</th><th>Hipoteca</th><th>Ahorro necesario</th></tr></thead>
<tbody>
<tr><td>1.500 €</td><td>450 €</td><td>133.419 €</td><td>106.735 €</td><td>40.026 €</td></tr>
<tr><td>2.000 €</td><td>600 €</td><td>177.892 €</td><td>142.314 €</td><td>53.368 €</td></tr>
<tr><td>2.500 €</td><td>750 €</td><td>222.365 €</td><td>177.892 €</td><td>66.710 €</td></tr>
<tr><td>3.000 €</td><td>900 €</td><td>266.838 €</td><td>213.470 €</td><td>80.051 €</td></tr>
</tbody></table></div>
<p>El ahorro necesario es el 20 % de entrada más el 10 % de gastos: un 30 % del precio.</p>
<h2>A menudo el límite son los ahorros</h2>
<p>Con 2.000 € de ingresos podrías pagar la cuota de una vivienda de unos 177.892 €. Pero si solo tienes 30.000 € ahorrados, tu límite real es una vivienda de 100.000 €: con ese dinero cubres justo la entrada y los gastos. La calculadora te dice cuál de los dos límites te frena.</p>
<h2>Gastos de compra</h2>
<p>En España, además del precio, se pagan impuestos (ITP en vivienda usada; IVA y AJD en obra nueva), notaría, registro y gestoría. Suelen sumar entre un 10 % y un 12 % del precio según la comunidad autónoma.</p>
"""},
 {
  "slug": "alquilar-o-comprar-que-sale-mejor",
  "calc": "alquilar-o-comprar",
  "title": "¿Alquilar o comprar vivienda? Qué sale mejor según los años",
  "desc": "Comparamos el patrimonio a 5, 10 y 20 años comprando una vivienda o alquilando e invirtiendo la diferencia. Qué variables deciden el resultado.",
  "h1": "¿Alquilar o comprar? Qué sale mejor según los años",
  "intro": "No hay una respuesta única. Depende sobre todo de cuántos años vas a quedarte, de cuánto se revalorice la vivienda y de lo que rinda el dinero que no gastas en comprar.",
  "body": """
<h2>Cómo se compara de forma justa</h2>
<p>Si compras, tu patrimonio es el valor de la vivienda menos la hipoteca que te queda. Si alquilas, la comparación solo es justa si inviertes la entrada, los gastos de compra y, cada mes, la diferencia entre lo que pagarías como propietario y el alquiler.</p>
<h2>El ejemplo</h2>
<p>Vivienda de 250.000 €, 20 % de entrada, 10 % de gastos de compra, hipoteca al 3 % a 30 años (cuota de 843,21 €), gastos anuales del propietario del 1 % y un alquiler equivalente de 950 € que sube un 3 % al año. Con una revalorización del 2 % anual y un 5 % de rentabilidad para lo invertido:</p>
<div class="tblw"><table>
<thead><tr><th>Años</th><th>Comprando</th><th>Alquilando e invirtiendo</th><th>Sale mejor</th></tr></thead>
<tbody>
<tr><td>5</td><td>98.207 €</td><td>99.914 €</td><td>Alquilar (por 1.706 €)</td></tr>
<tr><td>10</td><td>152.709 €</td><td>122.525 €</td><td>Comprar (por 30.184 €)</td></tr>
<tr><td>20</td><td>284.163 €</td><td>151.036 €</td><td>Comprar (por 133.127 €)</td></tr>
</tbody></table></div>
<h2>Las variables que lo cambian todo</h2>
<p>Con el mismo ejemplo a 20 años, si la vivienda solo se revaloriza un 1 % anual y tus inversiones rinden un 7 %, sale mejor alquilar, por unos 19.723 €. Si la vivienda sube un 3 % y las inversiones rinden un 4 %, comprar gana por unos 239.710 €.</p>
<ul>
<li><strong>Plazo:</strong> a menos de 5–7 años, los gastos de compra suelen hacer que alquilar salga mejor.</li>
<li><strong>Revalorización y rentabilidad:</strong> prueba escenarios prudentes y optimistas.</li>
<li><strong>Disciplina:</strong> alquilar solo gana si de verdad inviertes la diferencia.</li>
</ul>
<h2>Lo que no se mide en euros</h2>
<p>Comprar da estabilidad y libertad para reformar; alquilar da flexibilidad para mudarte por trabajo o familia. Usa los números como una pieza más de la decisión. Si ya tienes vivienda y piensas venderla en España, calcula antes la <a href="/plusvalia-municipal-espana/">plusvalía municipal</a> que cobra el ayuntamiento.</p>
"""},
 {
  "slug": "metodo-avalancha-bola-de-nieve-deudas",
  "calc": "deudas",
  "title": "Método avalancha o bola de nieve: cómo pagar tus deudas antes",
  "desc": "Cómo funcionan los métodos avalancha y bola de nieve para salir de deudas, con un ejemplo de tres deudas: cuánto tardas y cuántos intereses ahorras pagando un extra.",
  "h1": "Método avalancha o bola de nieve para salir de deudas",
  "intro": "Si tienes varias deudas, el orden en que las pagas cambia cuánto tardas y cuántos intereses pagas. Estos son los dos métodos más usados.",
  "body": """
<h2>Método avalancha</h2>
<p>Pagas el mínimo de todas las deudas y todo el dinero extra va a la que tiene el interés más alto. Cuando la liquidas, su pago mínimo se suma al extra para atacar la siguiente más cara. Es el método con el que menos intereses pagas.</p>
<h2>Método bola de nieve</h2>
<p>Igual que el anterior, pero empiezas por la deuda más pequeña, no por la más cara. Pagas algo más de intereses, pero ver desaparecer deudas pronto ayuda a mantener la motivación.</p>
<h2>Un ejemplo con tres deudas</h2>
<ul>
<li>Tarjeta: 3.000 € al 22 %, pago mínimo de 90 €.</li>
<li>Préstamo: 8.000 € al 9 %, pago mínimo de 180 €.</li>
<li>Tarjeta de pago aplazado: 1.500 € al 26 %, pago mínimo de 50 €.</li>
</ul>
<div class="tblw"><table>
<thead><tr><th>Estrategia</th><th>Libre de deudas en</th><th>Intereses pagados</th></tr></thead>
<tbody>
<tr><td>Solo pagos mínimos</td><td>4 años y 5 meses</td><td>4.390 €</td></tr>
<tr><td>Avalancha con 150 € extra al mes</td><td>2 años y 8 meses</td><td>2.126 €</td></tr>
<tr><td>Avalancha con 300 € extra al mes</td><td>1 año y 11 meses</td><td>1.481 €</td></tr>
</tbody></table></div>
<p>Con 150 € extra al mes te ahorras unos 2.264 € de intereses y casi dos años de deuda.</p>
<h2>Cuidado con las tarjetas revolving</h2>
<p>Con tarjetas revolving o de pago aplazado, pagar solo el mínimo puede alargar la deuda durante años, porque una gran parte de cada pago se va en intereses. Si puedes, empieza por ellas.</p>
"""},
 {
  "slug": "tramos-irpf-ahorro-intereses",
  "calc": "deposito",
  "title": "Tramos del IRPF del ahorro: cuánto pagan tus intereses (19 % a 30 %)",
  "desc": "Escala del IRPF del ahorro en España: 19 %, 21 %, 23 %, 27 % y 30 %. Ejemplos de cuánto pagan intereses, depósitos y Letras del Tesoro, con tabla calculada.",
  "h1": "Tramos del IRPF del ahorro: cuánto pagan tus intereses",
  "intro": "Los intereses de cuentas y depósitos, los rendimientos de las Letras del Tesoro, los dividendos y las ganancias al vender inversiones no tributan con la escala del sueldo, sino con una escala propia y más baja: la del ahorro.",
  "body": """
<h2>La escala del ahorro</h2>
<p>Se aplica sumando la parte estatal (artículo 66.1 de la Ley del IRPF) y la autonómica (artículo 76), que tienen los mismos tramos. Según el Manual práctico de Renta 2025 de la Agencia Tributaria, el resultado es este:</p>
<div class="tblw"><table>
<thead><tr><th>Base liquidable del ahorro</th><th>Tipo estatal</th><th>Tipo autonómico</th><th>Tipo total</th></tr></thead>
<tbody>
<tr><td>Hasta 6.000 €</td><td>9,5 %</td><td>9,5 %</td><td>19 %</td></tr>
<tr><td>De 6.000 a 50.000 €</td><td>10,5 %</td><td>10,5 %</td><td>21 %</td></tr>
<tr><td>De 50.000 a 200.000 €</td><td>11,5 %</td><td>11,5 %</td><td>23 %</td></tr>
<tr><td>De 200.000 a 300.000 €</td><td>13,5 %</td><td>13,5 %</td><td>27 %</td></tr>
<tr><td>Más de 300.000 €</td><td>15 %</td><td>15 %</td><td>30 %</td></tr>
</tbody></table></div>
<p>Como en la escala del sueldo, cada tipo se aplica solo a la parte de la base que cae dentro de su tramo: quien tiene 10.000 € de rentas del ahorro no paga el 21 % sobre todo, sino el 19 % sobre los primeros 6.000 € y el 21 % sobre los 4.000 € restantes.</p>
<h2>Cuánto se paga según lo que ganes</h2>
<div class="tblw"><table>
<thead><tr><th>Rentas del ahorro del año</th><th>IRPF</th><th>Tipo medio</th></tr></thead>
<tbody>
<tr><td>1.000 €</td><td>190 €</td><td>19 %</td></tr>
<tr><td>6.000 €</td><td>1.140 €</td><td>19 %</td></tr>
<tr><td>10.000 €</td><td>1.980 €</td><td>19,8 %</td></tr>
<tr><td>30.000 €</td><td>6.180 €</td><td>20,6 %</td></tr>
<tr><td>60.000 €</td><td>12.680 €</td><td>21,13 %</td></tr>
<tr><td>250.000 €</td><td>58.380 €</td><td>23,35 %</td></tr>
<tr><td>400.000 €</td><td>101.880 €</td><td>25,47 %</td></tr>
</tbody></table></div>
<p>La mayoría de ahorradores no pasa del primer tramo: hasta 6.000 € de intereses, dividendos y ganancias al año, el impuesto es un 19 % justo.</p>
<h2>Lo que se suma: todas tus rentas del ahorro del año</h2>
<p>Los tramos se aplican sobre el total del año, no sobre cada producto. Si ya tienes 10.000 € de ganancias por vender un fondo y además cobras 212,33 € de una Letra del Tesoro, esa letra no paga el 19 % (40,34 €) sino el 21 % de tu tramo, 44,59 €. Por eso el <a href="/letras-del-tesoro-espana/">simulador de Letras del Tesoro</a> tiene un campo para tus otras rentas del ahorro.</p>
<h2>Retención: cuándo te la descuentan y cuándo no</h2>
<p>En las cuentas y los depósitos el banco suele retener una parte de los intereses a cuenta del impuesto, que después se descuenta en la declaración. Las Letras del Tesoro son una excepción: el artículo 75.3 del Reglamento del IRPF las deja sin retención, así que cobras los intereses íntegros y pagas todo el impuesto en la declaración de la renta del año en que vencen o las vendes. Conviene apartar ese dinero para no llevarse una sorpresa en junio.</p>
<h2>Cómo usarlo para comparar</h2>
<p>Para comparar un depósito con una Letra del Tesoro o un fondo monetario, mira la rentabilidad neta: la TAE menos el impuesto de tu tramo. Con la <a href="/deposito/">calculadora de depósitos</a> ves los intereses brutos de cualquier plazo, y con esta tabla sabes qué parte se quedará Hacienda. Si lo que vendes son acciones o fondos, la <a href="/ganancia-patrimonial-espana/">calculadora de ganancia patrimonial</a> aplica estos tramos a tu venta con el método FIFO, la <a href="/plusvalia-municipal-espana/">calculadora de plusvalía municipal</a> estima el impuesto del ayuntamiento si vendes un inmueble, y la <a href="/dividendos/">calculadora de dividendos</a> resta la retención a lo que cobras cada año.</p>
<p><small>Fuentes: Agencia Tributaria, Manual práctico de Renta 2025 (gravamen estatal y autonómico de la base liquidable del ahorro, artículos 66.1 y 76 de la Ley 35/2006); Reglamento del IRPF, Real Decreto 439/2007, artículo 75.3. Revisado en diciembre de 2026.</small></p>
"""},
 {
  "slug": "regla-dos-meses-acciones",
  "calc": "ganancia-patrimonial-espana",
  "title": "Regla de los dos meses en acciones: cuándo no puedes compensar pérdidas",
  "desc": "Qué es la regla de los dos meses de Hacienda al vender acciones o fondos con pérdidas, cuándo se aplica, qué pasa si recompras solo una parte y ejemplos con cifras.",
  "h1": "La regla de los dos meses en acciones y fondos",
  "intro": "Si vendes acciones con pérdidas y compras acciones iguales en los dos meses anteriores o posteriores, no puedes restar esa pérdida en la declaración de ese año: queda aplazada hasta que vendas las recompradas.",
  "body": """
<h2>Qué dice la norma</h2>
<p>La Ley del IRPF no deja computar una pérdida patrimonial por la venta de valores que cotizan en un mercado regulado si, dentro de los <b>dos meses anteriores o posteriores</b> a esa venta, has comprado valores homogéneos (de la misma empresa y la misma clase) que siguen en tu patrimonio. Para valores que <b>no cotizan</b> en un mercado regulado, el plazo es de <b>un año</b> antes o después. Busca impedir que se venda con pérdidas solo para pagar menos impuestos y se vuelva a comprar enseguida.</p>
<p>La pérdida no se pierde: se queda <b>aplazada</b> y se integra en la declaración del año en que vendas de forma definitiva los títulos recomprados.</p>
<h2>Ejemplo: venta con pérdidas y recompra completa</h2>
<p>Compraste 100 acciones a 50 € (5.000 €). Las vendes a 40 € (4.000 €): pérdida de 1.000 €. Tres semanas después recompras 100 acciones a 41 € (4.100 €).</p>
<ul>
<li>Ese año no puedes restar los 1.000 € de pérdida: hay recompra dentro de los dos meses.</li>
<li>Al año siguiente vendes las 100 acciones a 45 € (4.500 €) sin volver a comprar. Esa venta da una ganancia de 400 € (4.500 − 4.100) y, a la vez, se integra la pérdida aplazada de 1.000 €. El resultado de ese año es una pérdida neta de 600 €.</li>
</ul>
<p>En total, el resultado fiscal es el mismo (−1.000 + 400 = −600 €); lo que cambia es el año en que lo declaras.</p>
<h2>Si recompras solo una parte</h2>
<p>Si en el ejemplo anterior recompras solo 40 acciones dentro de los dos meses, la parte de la pérdida que corresponde a esos 40 títulos (400 €) queda aplazada y los otros 600 € se pueden compensar ese mismo año. Cuando hay varias compras en los dos meses anteriores, la Agencia Tributaria limita la recompra al número de valores que te quedan después de la venta.</p>
<h2>Cuándo no se aplica</h2>
<ul>
<li>Si la venta da <b>ganancia</b>: la regla solo afecta a las pérdidas.</li>
<li>Si compras valores <b>distintos</b>: otra empresa, o un fondo distinto, no son valores homogéneos.</li>
<li>Si esperas más de dos meses (un año en valores no cotizados) para volver a comprar.</li>
</ul>
<h2>Cómo encaja con el método FIFO</h2>
<p>Con títulos iguales comprados en varias veces, Hacienda considera que vendes primero los más antiguos (FIFO). Así se sabe qué títulos generan la pérdida y cuáles quedan. Para calcular la ganancia o pérdida de una venta con dos compras distintas y el IRPF que corresponde, usa la <a href="/ganancia-patrimonial-espana/">calculadora de ganancia patrimonial</a>; los tramos que se aplican están en la guía de <a href="/guias/tramos-irpf-ahorro-intereses/">tramos del IRPF del ahorro</a>.</p>
<h2>Qué pasa con la pérdida que sí puedes compensar</h2>
<p>Una pérdida computable se resta primero de las ganancias por ventas del mismo año; si sobra, de los intereses y dividendos hasta el 25 % de su importe, y el resto se arrastra a los cuatro años siguientes.</p>
<p><small>Fuentes: Agencia Tributaria, Manual práctico de Renta 2025 (pérdidas patrimoniales que no se computan como tales e integración y compensación de rentas en la base imponible del ahorro); CNMV, Guía de fiscalidad de las acciones 2026. Revisado en diciembre de 2026. No es asesoramiento fiscal: en País Vasco y Navarra rige la normativa foral.</small></p>
"""},
 {
  "slug": "tabla-isr-2027",
  "calc": "isr-mensual-mexico",
  "title": "Tabla ISR 2027: mensual, quincenal, semanal, anual y subsidio",
  "desc": "Tabla ISR 2027 del SAT (Anexo 8, DOF 29/12/2026): tarifas mensual, quincenal, semanal y anual, subsidio para el empleo 2027 y cuánto te retienen según tu sueldo.",
  "h1": "Tabla ISR 2027: tarifas del SAT y subsidio para el empleo",
  "intro": "La tabla ISR 2027 es la misma que la de 2026: el SAT la publicó en el Anexo 8 de la Resolución Miscelánea Fiscal el 29 de diciembre de 2026 sin cambiar ningún límite ni porcentaje (del 1,92 % al 35 %). Lo que sí cambia es el subsidio para el empleo: llega a sueldos de hasta 12.699,39 pesos al mes y vale 635,50 pesos en enero, así que quien gana entre unos 10.600 y 12.700 pesos paga bastante menos ISR que en 2026.",
  "body": """
<h2>Tabla ISR 2027 mensual</h2>
<p>Tarifa del artículo 96 de la Ley del ISR para retenciones de sueldos pagados por mes, en pesos. Para usarla se busca la fila del ingreso gravable, se resta el límite inferior, al resultado se le aplica el porcentaje y se suma la cuota fija:</p>
<div class="tblw"><table>
<thead><tr><th>Límite inferior</th><th>Límite superior</th><th>Cuota fija</th><th>% sobre el excedente</th></tr></thead>
<tbody>
<tr><td>0,01</td><td>844,59</td><td>0,00</td><td>1,92 %</td></tr><tr><td>844,60</td><td>7.168,51</td><td>16,22</td><td>6,4 %</td></tr><tr><td>7.168,52</td><td>12.598,02</td><td>420,95</td><td>10,88 %</td></tr><tr><td>12.598,03</td><td>14.644,64</td><td>1.011,68</td><td>16 %</td></tr><tr><td>14.644,65</td><td>17.533,64</td><td>1.339,14</td><td>17,92 %</td></tr><tr><td>17.533,65</td><td>35.362,83</td><td>1.856,84</td><td>21,36 %</td></tr><tr><td>35.362,84</td><td>55.736,68</td><td>5.665,16</td><td>23,52 %</td></tr><tr><td>55.736,69</td><td>106.410,50</td><td>10.457,09</td><td>30 %</td></tr><tr><td>106.410,51</td><td>141.880,66</td><td>25.659,23</td><td>32 %</td></tr><tr><td>141.880,67</td><td>425.641,99</td><td>37.009,69</td><td>34 %</td></tr><tr><td>425.642,00</td><td>En adelante</td><td>133.488,54</td><td>35 %</td></tr>
</tbody></table></div>
<p>Ejemplo con 20.000 pesos al mes: caen en la fila que empieza en 17.533,65. El excedente es 2466,35 pesos; al 21,36 % son 526,81, y con la cuota fija de 1856,84 el ISR es de <b>2383,65 pesos</b>, el 11,92 % del sueldo. Es la misma cantidad que en 2026, porque a ese nivel de sueldo no hay subsidio.</p>
<h2>Subsidio para el empleo 2027</h2>
<p>El decreto que modifica el subsidio, firmado el 23 de diciembre de 2026 y vigente desde el 1 de enero de 2027, cambia dos cosas:</p>
<ul>
<li><b>Límite de ingresos:</b> el subsidio se da a quien gana hasta 12.699,39 pesos al mes (en 2026, 11.492,66).</li>
<li><b>Monto:</b> el 17,13 % del valor mensual de la UMA, 635,38 pesos al mes según el propio decreto (en 2026, el 15,02 %: 535,65 pesos). En enero, como la UMA de 2027 entra en vigor el 1 de febrero, se calcula con el 17,82 % de la UMA de 2026: 635,50 pesos.</li>
</ul>
<p>Si te pagan por quincena o por semana, el monto mensual se divide entre 30,4 y se multiplica por los días del periodo: unos 313,51 pesos por quincena desde febrero. El subsidio solo resta del ISR; si es mayor que el impuesto, la retención queda en cero y no se paga la diferencia. Quien gana el salario mínimo (348,12 pesos diarios en 2027, unos 10.583 al mes) no tiene retención de ISR por ese salario.</p>
<h2>Cuánto ISR te retienen en 2027 según tu sueldo</h2>
<p>Retención mensual con la tarifa y el subsidio de cada año, para un sueldo sin otros conceptos gravados. Las diferencias entre 2026 y 2027 solo aparecen en los sueldos bajos:</p>
<div class="tblw"><table>
<thead><tr><th>Sueldo mensual</th><th>ISR según tarifa</th><th>Retención 2026</th><th>Retención enero 2027</th><th>Retención desde febrero 2027</th></tr></thead>
<tbody>
<tr><td>8.000,00</td><td>511,42</td><td>0,00</td><td>0,00</td><td>0,00</td></tr><tr><td>10.000,00</td><td>729,02</td><td>193,37</td><td>0,00 (salario mínimo)</td><td>0,00 (salario mínimo)</td></tr><tr><td>11.000,00</td><td>837,82</td><td>302,17</td><td>202,32</td><td>202,44</td></tr><tr><td>12.000,00</td><td>946,62</td><td>946,62</td><td>311,12</td><td>311,24</td></tr><tr><td>12.699,39</td><td>1.027,90</td><td>1.027,90</td><td>392,40</td><td>392,52</td></tr><tr><td>13.000,00</td><td>1.076,00</td><td>1.076,00</td><td>1.076,00</td><td>1.076,00</td></tr><tr><td>15.000,00</td><td>1.402,82</td><td>1.402,82</td><td>1.402,82</td><td>1.402,82</td></tr><tr><td>30.000,00</td><td>4.519,65</td><td>4.519,65</td><td>4.519,65</td><td>4.519,65</td></tr>
</tbody></table></div>
<p>El mayor cambio está justo por encima del antiguo límite: con 12.000 pesos al mes en 2026 no había subsidio y te retenían 946,62 pesos; en 2027 te retienen unos 311 pesos, más de 635 pesos menos cada mes. Ojo con el salto del límite: con 12.699,39 pesos la retención es de 392,40, y con 13.000 pesos ya es de 1076, porque al pasar del límite se pierde el subsidio completo. Con 10.000 pesos al mes ya no hay retención porque es menos que el salario mínimo de 2027.</p>
<h2>Tabla ISR 2027 quincenal</h2>
<p>Se aplica a lo que cobras en la quincena (15 días); el patrón no calcula el mes y lo divide entre dos:</p>
<div class="tblw"><table>
<thead><tr><th>Límite inferior</th><th>Límite superior</th><th>Cuota fija</th><th>% sobre el excedente</th></tr></thead>
<tbody>
<tr><td>0,01</td><td>416,70</td><td>0,00</td><td>1,92 %</td></tr><tr><td>416,71</td><td>3.537,15</td><td>7,95</td><td>6,4 %</td></tr><tr><td>3.537,16</td><td>6.216,15</td><td>207,75</td><td>10,88 %</td></tr><tr><td>6.216,16</td><td>7.225,95</td><td>499,20</td><td>16 %</td></tr><tr><td>7.225,96</td><td>8.651,40</td><td>660,75</td><td>17,92 %</td></tr><tr><td>8.651,41</td><td>17.448,75</td><td>916,20</td><td>21,36 %</td></tr><tr><td>17.448,76</td><td>27.501,60</td><td>2.795,25</td><td>23,52 %</td></tr><tr><td>27.501,61</td><td>52.505,25</td><td>5.159,70</td><td>30 %</td></tr><tr><td>52.505,26</td><td>70.006,95</td><td>12.660,75</td><td>32 %</td></tr><tr><td>70.006,96</td><td>210.020,70</td><td>18.261,30</td><td>34 %</td></tr><tr><td>210.020,71</td><td>En adelante</td><td>65.866,05</td><td>35 %</td></tr>
</tbody></table></div>
<p>Con 7500 pesos por quincena (15.000 al mes), el ISR es de 709,86 pesos por quincena, sin subsidio. Con 6000 pesos por quincena (unos 12.160 al mes), la tarifa da 475,71 pesos y, restando 313,51 de subsidio, la retención es de 162,20 pesos.</p>
<h2>Tabla ISR 2027 semanal</h2>
<p>Para quien cobra cada semana (7 días), con los mismos porcentajes:</p>
<div class="tblw"><table>
<thead><tr><th>Límite inferior</th><th>Límite superior</th><th>Cuota fija</th><th>% sobre el excedente</th></tr></thead>
<tbody>
<tr><td>0,01</td><td>194,46</td><td>0,00</td><td>1,92 %</td></tr><tr><td>194,47</td><td>1.650,67</td><td>3,71</td><td>6,4 %</td></tr><tr><td>1.650,68</td><td>2.900,87</td><td>96,95</td><td>10,88 %</td></tr><tr><td>2.900,88</td><td>3.372,11</td><td>232,96</td><td>16 %</td></tr><tr><td>3.372,12</td><td>4.037,32</td><td>308,35</td><td>17,92 %</td></tr><tr><td>4.037,33</td><td>8.142,75</td><td>427,56</td><td>21,36 %</td></tr><tr><td>8.142,76</td><td>12.834,08</td><td>1.304,45</td><td>23,52 %</td></tr><tr><td>12.834,09</td><td>24.502,45</td><td>2.407,86</td><td>30 %</td></tr><tr><td>24.502,46</td><td>32.669,91</td><td>5.908,35</td><td>32 %</td></tr><tr><td>32.669,92</td><td>98.009,66</td><td>8.521,94</td><td>34 %</td></tr><tr><td>98.009,67</td><td>En adelante</td><td>30.737,49</td><td>35 %</td></tr>
</tbody></table></div>
<h2>Tabla ISR 2027 anual</h2>
<p>Tarifa del artículo 152 para el ejercicio 2027. La usa el patrón en el cálculo anual de diciembre de 2027 y tú en la declaración anual de abril de 2028. Para la declaración de abril de 2027, la de los ingresos de 2026, vale la <a href="/guias/tabla-isr-2026/">tabla ISR 2026</a>, que tiene las mismas cifras:</p>
<div class="tblw"><table>
<thead><tr><th>Límite inferior</th><th>Límite superior</th><th>Cuota fija</th><th>% sobre el excedente</th></tr></thead>
<tbody>
<tr><td>0,01</td><td>10.135,11</td><td>0,00</td><td>1,92 %</td></tr><tr><td>10.135,12</td><td>86.022,11</td><td>194,59</td><td>6,4 %</td></tr><tr><td>86.022,12</td><td>151.176,19</td><td>5.051,37</td><td>10,88 %</td></tr><tr><td>151.176,20</td><td>175.735,66</td><td>12.140,13</td><td>16 %</td></tr><tr><td>175.735,67</td><td>210.403,69</td><td>16.069,64</td><td>17,92 %</td></tr><tr><td>210.403,70</td><td>424.353,97</td><td>22.282,14</td><td>21,36 %</td></tr><tr><td>424.353,98</td><td>668.840,14</td><td>67.981,92</td><td>23,52 %</td></tr><tr><td>668.840,15</td><td>1.276.925,98</td><td>125.485,07</td><td>30 %</td></tr><tr><td>1.276.925,99</td><td>1.702.567,97</td><td>307.910,81</td><td>32 %</td></tr><tr><td>1.702.567,98</td><td>5.107.703,92</td><td>444.116,23</td><td>34 %</td></tr><tr><td>5.107.703,93</td><td>En adelante</td><td>1.601.862,46</td><td>35 %</td></tr>
</tbody></table></div>
<h2>Tabla RESICO 2027</h2>
<p>En el Régimen Simplificado de Confianza las personas físicas no usan la tarifa progresiva: pagan una tasa fija sobre lo cobrado sin IVA. En 2027 las tasas no cambian, pero la reforma a la Ley del ISR publicada en el DOF el 13 de noviembre de 2026 sube el tope del régimen de 3,5 a 5 millones de pesos al año:</p>
<div class="tblw"><table>
<thead><tr><th>Ingresos del mes hasta</th><th>Ingresos del año hasta</th><th>Tasa</th></tr></thead>
<tbody>
<tr><td>25.000,00</td><td>300.000,00</td><td>1,00 %</td></tr><tr><td>50.000,00</td><td>600.000,00</td><td>1,10 %</td></tr><tr><td>83.333,33</td><td>1.000.000,00</td><td>1,50 %</td></tr><tr><td>208.333,33</td><td>2.500.000,00</td><td>2,00 %</td></tr><tr><td>5.000.000,00</td><td>5.000.000,00</td><td>2,50 %</td></tr>
</tbody></table></div>
<p>La tasa de la fila se aplica a todo lo cobrado: con 60.000 pesos en el mes, el 1,50 %, 900 pesos. Puedes calcularlo con la <a href="/resico-mexico/">calculadora RESICO</a>.</p>
<h2>¿Por qué no cambió la tabla en 2027?</h2>
<p>El artículo 152 de la Ley del ISR solo obliga a actualizar las tarifas cuando la inflación acumulada desde la última actualización supera el 10 %. La última fue la de 2026, así que para 2027 el SAT repitió las mismas cifras. Por eso, si tu sueldo no cambia y ganas más de 12.699,39 pesos, tu retención de ISR en 2027 es la misma que en 2026; si te suben el sueldo, la calculadora te dice cuánto más te retienen.</p>
<h2>Calcula tu caso</h2>
<p>Con la <a href="/isr-mensual-mexico/">calculadora de ISR</a> eliges mensual, quincenal o semanal y ves tu fila y el subsidio de 2027. Para el neto con las cuotas del IMSS, usa la <a href="/sueldo-neto-mexico/">calculadora de sueldo neto</a>; para el recibo con faltas y horas extra, la <a href="/nomina-mexico/">calculadora de nómina</a>, y si cobras como asimilado, la <a href="/asimilados-salarios-mexico/">calculadora de asimilados a salarios</a>, que no lleva subsidio.</p>
<p><small>Fuentes: <a href="https://www.sat.gob.mx/minisitio/NormatividadRMFyRGCE/documentos2027/rmf/anexos/Anexo8_RMF2027_DOF-29122026.pdf" rel="noopener">SAT, Anexo 8 de la Resolución Miscelánea Fiscal para 2027 (DOF 29/12/2026)</a>, tarifas mensual, quincenal, semanal y anual; <a href="https://sidof.segob.gob.mx/notas/docFuente/5809124" rel="noopener">Decreto por el que se modifica el diverso que otorga el subsidio para el empleo (SIDOF, Secretaría de Gobernación)</a>; <a href="https://www.diputados.gob.mx/LeyesBiblio/pdf/LISR.pdf" rel="noopener">Ley del ISR, artículos 96, 113-E, 113-F y 152 (Cámara de Diputados)</a>; <a href="https://sidof.segob.gob.mx/notas/getNewsletter/13-11-2026/Matutina/330805" rel="noopener">Decreto de reforma a la Ley del ISR, DOF 13/11/2026</a>; <a href="https://www.gob.mx/presidencia/prensa/salario-minimo-acumula-alza-historica-de-173-en-terminos-reales-en-2027-sera-de-348-12-pesos-el-general-y-462-91-en-frontera-presidenta" rel="noopener">salario mínimo 2027 (Presidencia de la República)</a>. Revisado en enero de 2027. No es asesoría fiscal.</small></p>
"""},
 {
  "slug": "tabla-isr-2026",
  "calc": "isr-mensual-mexico",
  "title": "Tabla ISR 2026: mensual, anual, quincenal, semanal y RESICO",
  "desc": "Tabla ISR 2026 del SAT para salarios: tarifa de retención mensual, quincenal y semanal, tabla anual y tabla RESICO mensual y anual (1 % a 2,5 %), con ejemplos.",
  "h1": "Tabla ISR 2026: tarifas mensual, anual, quincenal, semanal y RESICO",
  "intro": "La tabla ISR 2026 tiene 11 filas con porcentajes del 1,92 % al 35 %: buscas la fila de tu sueldo, aplicas el porcentaje a lo que pasa del límite inferior y sumas la cuota fija. Con 15.000 pesos al mes, el ISR es de 1402,82 pesos.",
  "body": """
<p><b>Ya está la tabla de 2027:</b> el SAT la publicó el 29 de diciembre de 2026 con las mismas cifras; cambia el subsidio para el empleo. Consulta la <a href="/guias/tabla-isr-2027/">tabla ISR 2027</a>. Esta página sigue valiendo para tu declaración anual de abril de 2027, la de los ingresos de 2026.</p>
<h2>Tabla ISR 2026 mensual</h2>
<p>Es la tarifa del artículo 96 de la Ley del ISR para los pagos mensuales, publicada por el SAT en el Anexo 8 de la Resolución Miscelánea Fiscal para 2026 (Diario Oficial del 28 de diciembre de 2025). Las cantidades son pesos:</p>
<div class="tblw"><table>
<thead><tr><th>Límite inferior</th><th>Límite superior</th><th>Cuota fija</th><th>% sobre el excedente</th></tr></thead>
<tbody>
<tr><td>0,01</td><td>844,59</td><td>0,00</td><td>1,92 %</td></tr><tr><td>844,60</td><td>7.168,51</td><td>16,22</td><td>6,4 %</td></tr><tr><td>7.168,52</td><td>12.598,02</td><td>420,95</td><td>10,88 %</td></tr><tr><td>12.598,03</td><td>14.644,64</td><td>1.011,68</td><td>16 %</td></tr><tr><td>14.644,65</td><td>17.533,64</td><td>1.339,14</td><td>17,92 %</td></tr><tr><td>17.533,65</td><td>35.362,83</td><td>1.856,84</td><td>21,36 %</td></tr><tr><td>35.362,84</td><td>55.736,68</td><td>5.665,16</td><td>23,52 %</td></tr><tr><td>55.736,69</td><td>106.410,50</td><td>10.457,09</td><td>30 %</td></tr><tr><td>106.410,51</td><td>141.880,66</td><td>25.659,23</td><td>32 %</td></tr><tr><td>141.880,67</td><td>425.641,99</td><td>37.009,69</td><td>34 %</td></tr><tr><td>425.642,00</td><td>En adelante</td><td>133.488,54</td><td>35 %</td></tr>
</tbody></table></div>
<h2>Cómo usar la tabla: ejemplo con 15.000 pesos</h2>
<ol>
<li>Busca la fila en la que cae tu ingreso gravable del periodo: 15.000 pesos están entre 14.644,65 y 17.533,64.</li>
<li>Resta el límite inferior: 15.000 − 14.644,65 = 355,35 pesos de excedente.</li>
<li>Aplica el porcentaje de la fila: 355,35 × 17,92 % = 63,68 pesos.</li>
<li>Suma la cuota fija: 63,68 + 1339,14 = <b>1402,82 pesos de ISR</b>.</li>
</ol>
<p>Si tu sueldo mensual no pasa de 11.492,66 pesos, a ese impuesto se le resta el subsidio para el empleo de 2026, 535,65 pesos al mes (el 15,02 % de la UMA mensual). El subsidio solo reduce el impuesto: si es mayor, la retención queda en cero.</p>
<h2>Cuánto ISR se paga según el sueldo</h2>
<p>Retención mensual con la tarifa y el subsidio de 2026, sin otros conceptos gravados:</p>
<div class="tblw"><table>
<thead><tr><th>Sueldo mensual</th><th>ISR según tarifa</th><th>ISR a retener</th><th>Tasa efectiva</th></tr></thead>
<tbody>
<tr><td>8.000,00</td><td>511,42</td><td>0,00</td><td>0 %</td></tr><tr><td>10.000,00</td><td>729,02</td><td>193,37</td><td>1,93 %</td></tr><tr><td>12.000,00</td><td>946,62</td><td>946,62</td><td>7,89 %</td></tr><tr><td>15.000,00</td><td>1.402,82</td><td>1.402,82</td><td>9,35 %</td></tr><tr><td>20.000,00</td><td>2.383,65</td><td>2.383,65</td><td>11,92 %</td></tr><tr><td>30.000,00</td><td>4.519,65</td><td>4.519,65</td><td>15,07 %</td></tr><tr><td>50.000,00</td><td>9.107,82</td><td>9.107,82</td><td>18,22 %</td></tr><tr><td>80.000,00</td><td>17.736,08</td><td>17.736,08</td><td>22,17 %</td></tr>
</tbody></table></div>
<p>La tasa efectiva sube poco a poco: aunque 30.000 pesos estén en la fila del 21,36 %, el impuesto total es menos del 16 % del sueldo, porque ese porcentaje solo se aplica a lo que pasa del límite inferior.</p>
<h2>Tabla ISR 2026 quincenal</h2>
<p>Si te pagan cada quincena, el empleador aplica esta tarifa a lo que cobras en la quincena (no divide el ISR mensual entre dos):</p>
<div class="tblw"><table>
<thead><tr><th>Límite inferior</th><th>Límite superior</th><th>Cuota fija</th><th>% sobre el excedente</th></tr></thead>
<tbody>
<tr><td>0,01</td><td>416,70</td><td>0,00</td><td>1,92 %</td></tr><tr><td>416,71</td><td>3.537,15</td><td>7,95</td><td>6,4 %</td></tr><tr><td>3.537,16</td><td>6.216,15</td><td>207,75</td><td>10,88 %</td></tr><tr><td>6.216,16</td><td>7.225,95</td><td>499,20</td><td>16 %</td></tr><tr><td>7.225,96</td><td>8.651,40</td><td>660,75</td><td>17,92 %</td></tr><tr><td>8.651,41</td><td>17.448,75</td><td>916,20</td><td>21,36 %</td></tr><tr><td>17.448,76</td><td>27.501,60</td><td>2.795,25</td><td>23,52 %</td></tr><tr><td>27.501,61</td><td>52.505,25</td><td>5.159,70</td><td>30 %</td></tr><tr><td>52.505,26</td><td>70.006,95</td><td>12.660,75</td><td>32 %</td></tr><tr><td>70.006,96</td><td>210.020,70</td><td>18.261,30</td><td>34 %</td></tr><tr><td>210.020,71</td><td>En adelante</td><td>65.866,05</td><td>35 %</td></tr>
</tbody></table></div>
<h2>Tabla ISR 2026 semanal</h2>
<p>Para pagos cada semana, con los mismos porcentajes y límites ajustados a 7 días:</p>
<div class="tblw"><table>
<thead><tr><th>Límite inferior</th><th>Límite superior</th><th>Cuota fija</th><th>% sobre el excedente</th></tr></thead>
<tbody>
<tr><td>0,01</td><td>194,46</td><td>0,00</td><td>1,92 %</td></tr><tr><td>194,47</td><td>1.650,67</td><td>3,71</td><td>6,4 %</td></tr><tr><td>1.650,68</td><td>2.900,87</td><td>96,95</td><td>10,88 %</td></tr><tr><td>2.900,88</td><td>3.372,11</td><td>232,96</td><td>16 %</td></tr><tr><td>3.372,12</td><td>4.037,32</td><td>308,35</td><td>17,92 %</td></tr><tr><td>4.037,33</td><td>8.142,75</td><td>427,56</td><td>21,36 %</td></tr><tr><td>8.142,76</td><td>12.834,08</td><td>1.304,45</td><td>23,52 %</td></tr><tr><td>12.834,09</td><td>24.502,45</td><td>2.407,86</td><td>30 %</td></tr><tr><td>24.502,46</td><td>32.669,91</td><td>5.908,35</td><td>32 %</td></tr><tr><td>32.669,92</td><td>98.009,66</td><td>8.521,94</td><td>34 %</td></tr><tr><td>98.009,67</td><td>En adelante</td><td>30.737,49</td><td>35 %</td></tr>
</tbody></table></div>
<h2>Tabla ISR 2026 anual</h2>
<p>Es la tarifa del artículo 152 de la Ley del ISR para el ejercicio 2026, la que usa el patrón en el cálculo anual de diciembre (artículo 97) y la que usas tú en la declaración anual de abril de 2027 sobre tus ingresos del año:</p>
<div class="tblw"><table>
<thead><tr><th>Límite inferior</th><th>Límite superior</th><th>Cuota fija</th><th>% sobre el excedente</th></tr></thead>
<tbody>
<tr><td>0,01</td><td>10.135,11</td><td>0,00</td><td>1,92 %</td></tr><tr><td>10.135,12</td><td>86.022,11</td><td>194,59</td><td>6,4 %</td></tr><tr><td>86.022,12</td><td>151.176,19</td><td>5.051,37</td><td>10,88 %</td></tr><tr><td>151.176,20</td><td>175.735,66</td><td>12.140,13</td><td>16 %</td></tr><tr><td>175.735,67</td><td>210.403,69</td><td>16.069,64</td><td>17,92 %</td></tr><tr><td>210.403,70</td><td>424.353,97</td><td>22.282,14</td><td>21,36 %</td></tr><tr><td>424.353,98</td><td>668.840,14</td><td>67.981,92</td><td>23,52 %</td></tr><tr><td>668.840,15</td><td>1.276.925,98</td><td>125.485,07</td><td>30 %</td></tr><tr><td>1.276.925,99</td><td>1.702.567,97</td><td>307.910,81</td><td>32 %</td></tr><tr><td>1.702.567,98</td><td>5.107.703,92</td><td>444.116,23</td><td>34 %</td></tr><tr><td>5.107.703,93</td><td>En adelante</td><td>1.601.862,46</td><td>35 %</td></tr>
</tbody></table></div>
<p>Se usa igual que la mensual, con el ingreso del año menos las deducciones personales. A lo que sale se le restan las retenciones de todo el año: si te retuvieron de más, tienes saldo a favor.</p>
<h2>Tabla RESICO 2026: mensual y anual</h2>
<p>Si eres persona física en el Régimen Simplificado de Confianza (RESICO), no usas la tarifa anterior: pagas un porcentaje fijo de lo que cobras sin IVA, sin restar gastos. La tasa de la fila en la que caen tus ingresos se aplica a todo lo cobrado, no solo al excedente.</p>
<div class="tblw"><table>
<thead><tr><th>Ingresos del mes hasta (artículo 113-E)</th><th>Ingresos del año hasta (artículo 113-F)</th><th>Tasa</th></tr></thead>
<tbody>
<tr><td>25.000,00</td><td>300.000,00</td><td>1,00 %</td></tr><tr><td>50.000,00</td><td>600.000,00</td><td>1,10 %</td></tr><tr><td>83.333,33</td><td>1.000.000,00</td><td>1,50 %</td></tr><tr><td>208.333,33</td><td>2.500.000,00</td><td>2,00 %</td></tr><tr><td>3.500.000,00</td><td>3.500.000,00</td><td>2,50 %</td></tr>
</tbody></table></div>
<p>Ejemplos con la tabla mensual: con 25.000 pesos cobrados en el mes, el ISR es de 250 pesos (1,00 %); con 40.000, de 440 pesos (1,10 %), y con 60.000, de 900 pesos (1,50 %). Al pasar de una fila a la siguiente la tasa sube para todo el ingreso: con 25.000,01 pesos ya son 275 pesos. Si facturas a empresas, te retienen el 1,25 % y lo restas del pago del mes, que se presenta a más tardar el día 17 del mes siguiente. En la declaración anual se aplica la tabla anual a los ingresos de todo el año: con 400.000 pesos, el 1,10 %, 4400 pesos, menos los pagos mensuales y las retenciones.</p>
<p>Para 2027, la reforma publicada en el DOF el 13 de noviembre de 2026 sube el límite de ingresos del RESICO de 3,5 a 5 millones de pesos al año; las tasas y los demás tramos no cambian y la última fila pasa a llegar hasta 5.000.000 en las dos tablas. Calcula tu pago del mes con la <a href="/resico-mexico/">calculadora RESICO</a>.</p>
<h2>Qué cambió respecto a 2025</h2>
<p>Los límites de cada fila subieron porque la inflación acumulada desde la última actualización superó el 10 %, como pide el artículo 152 de la Ley del ISR; los porcentajes, del 1,92 % al 35 %, son los mismos. Con un mismo sueldo, la retención de 2026 es algo menor que la de 2025. El subsidio para el empleo pasó a ser el 15,02 % de la UMA mensual para sueldos de hasta 11.492,66 pesos.</p>
<h2>Calcúlalo con tu sueldo</h2>
<p>La <a href="/isr-mensual-mexico/">calculadora de ISR</a> hace estos pasos con la tarifa mensual, quincenal o semanal y te marca tu fila. Para ver también las cuotas del IMSS y lo que te llega a la cuenta, usa la <a href="/sueldo-neto-mexico/">calculadora de sueldo neto</a>; para el ajuste del año, la <a href="/impuesto-renta-anual-mexico/">calculadora de la declaración anual</a>, y para la parte exenta del aguinaldo, la <a href="/aguinaldo-mexico/">calculadora de aguinaldo</a>. El <a href="/ptu-mexico/">reparto de utilidades</a> y la <a href="/prima-dominical-mexico/">prima dominical</a> también tienen una parte exenta. Si facturas por tu cuenta, usa la <a href="/honorarios-mexico/">calculadora de honorarios</a>.</p>
<p><small>Fuentes: <a href="https://www.sat.gob.mx/minisitio/NormatividadRMFyRGCE/documentos2026/rmf/anexos/Anexo-8-RMF-2026_DOF-28122025.pdf" rel="noopener">SAT, Anexo 8 de la Resolución Miscelánea Fiscal para 2026 (DOF 28/12/2025)</a>, tarifas mensual, quincenal, semanal y anual; Decreto que modifica el diverso que otorga el subsidio para el empleo (DOF 31/12/2025); <a href="https://www.diputados.gob.mx/LeyesBiblio/pdf/LISR.pdf" rel="noopener">Ley del ISR, artículos 113-E, 113-F y 113-J (Cámara de Diputados)</a>; <a href="https://sidof.segob.gob.mx/notas/getNewsletter/13-11-2026/Matutina/330805" rel="noopener">Decreto de reforma a la Ley del ISR, DOF 13/11/2026</a>. Revisado en diciembre de 2026.</small></p>
"""},
 {
  "slug": "factor-de-integracion-2026",
  "calc": "salario-diario-integrado-mexico",
  "title": "Factor de integración 2026: tabla por años de antigüedad",
  "desc": "Tabla del factor de integración 2026 para el SDI del IMSS por años de servicio, con 15 o 30 días de aguinaldo y prima del 25 % o del 50 %. Fórmula y ejemplos.",
  "h1": "Factor de integración 2026: tabla por antigüedad",
  "intro": "El factor de integración 2026 con prestaciones de ley es 1,0493 el primer año de servicio y sube con los días de vacaciones: 1,0548 el quinto año y 1,0562 del sexto al décimo. Multiplicado por el salario diario da el salario diario integrado (SDI) con el que cotizas al IMSS.",
  "body": """
<h2>Fórmula del factor de integración</h2>
<p>Factor = (365 + días de aguinaldo + días de vacaciones × prima vacacional) ÷ 365. Con las prestaciones mínimas de la Ley Federal del Trabajo, el aguinaldo es de 15 días (artículo 87), la prima vacacional del 25 % (artículo 80) y las vacaciones, desde la reforma de 2023, de 12 días el primer año, 2 más por año hasta 20 en el quinto y 2 más cada cinco años después (artículo 76). El salario diario integrado es el salario diario multiplicado por ese factor, más la parte diaria de otras prestaciones fijas que integren según el artículo 27 de la Ley del Seguro Social.</p>
<h2>Tabla del factor de integración 2026</h2>
<p>Factor por año de servicio en curso. La última columna es el SDI de un sueldo de 15.000 pesos al mes (500 pesos diarios) con prestaciones de ley:</p>
<div class="tblw"><table>
<thead><tr><th>Año de servicio</th><th>Vacaciones</th><th>Ley (15 días, 25 %)</th><th>30 días de aguinaldo, 25 %</th><th>15 días, prima del 50 %</th><th>SDI con 500 pesos diarios</th></tr></thead>
<tbody>
<tr><td>1</td><td>12 días</td><td>1,0493</td><td>1,0904</td><td>1,0575</td><td>524,66</td></tr><tr><td>2</td><td>14 días</td><td>1,0507</td><td>1,0918</td><td>1,0603</td><td>525,34</td></tr><tr><td>3</td><td>16 días</td><td>1,0521</td><td>1,0932</td><td>1,0630</td><td>526,03</td></tr><tr><td>4</td><td>18 días</td><td>1,0534</td><td>1,0945</td><td>1,0658</td><td>526,71</td></tr><tr><td>5</td><td>20 días</td><td>1,0548</td><td>1,0959</td><td>1,0685</td><td>527,40</td></tr><tr><td>6 a 10</td><td>22 días</td><td>1,0562</td><td>1,0973</td><td>1,0712</td><td>528,08</td></tr><tr><td>11 a 15</td><td>24 días</td><td>1,0575</td><td>1,0986</td><td>1,0740</td><td>528,77</td></tr><tr><td>16 a 20</td><td>26 días</td><td>1,0589</td><td>1,1000</td><td>1,0767</td><td>529,45</td></tr><tr><td>21 a 25</td><td>28 días</td><td>1,0603</td><td>1,1014</td><td>1,0795</td><td>530,14</td></tr><tr><td>26 a 30</td><td>30 días</td><td>1,0616</td><td>1,1027</td><td>1,0822</td><td>530,82</td></tr><tr><td>31 a 35</td><td>32 días</td><td>1,0630</td><td>1,1041</td><td>1,0849</td><td>531,51</td></tr>
</tbody></table></div>
<h2>Ejemplo paso a paso</h2>
<ol>
<li>Sueldo de 15.000 pesos al mes: 15.000 ÷ 30 = 500 pesos diarios.</li>
<li>Tercer año de servicio: 16 días de vacaciones; la prima del 25 % equivale a 4 días.</li>
<li>Factor: (365 + 15 + 4) ÷ 365 = 384 ÷ 365 = 1,0521.</li>
<li>SDI: 500 × 1,0521 = <b>526,03 pesos diarios</b>.</li>
</ol>
<h2>Límites del IMSS en 2026</h2>
<p>El salario base de cotización no puede ser menor que el salario mínimo (315,04 pesos diarios en 2026 fuera de la zona libre de la frontera norte, y 348,12 desde el 1 de enero de 2027) ni mayor que 25 veces la UMA (artículo 28 de la Ley del Seguro Social). Con la UMA vigente desde el 1 de febrero de 2026, de 117,31 pesos diarios según el INEGI, el tope es de 2932,75 pesos diarios. El factor no cambia con el año: lo que cambia cada año son el salario mínimo (en enero) y la UMA (en febrero), y con ellos los límites.</p>
<h2>Calcúlalo con tu sueldo</h2>
<p>La <a href="/salario-diario-integrado-mexico/">calculadora de salario diario integrado</a> hace la cuenta con tus días de aguinaldo, tu prima vacacional y otras prestaciones fijas, y aplica los límites del IMSS. El SDI también se usa para la <a href="/liquidacion-mexico/">liquidación por despido injustificado</a>; para el cálculo de tus días de descanso, usa la <a href="/vacaciones-mexico/">calculadora de vacaciones y prima vacacional</a>. También puedes calcular la <a href="/prima-antiguedad-mexico/">prima de antigüedad</a> y las <a href="/horas-extra-mexico/">horas extras</a>. Las cifras nuevas del mínimo están en la guía del <a href="/guias/salario-minimo-2027-mexico/">salario mínimo 2027</a>.</p>
<p><small>Fuentes: Ley Federal del Trabajo, artículos 76, 80 y 87 (Cámara de Diputados); Ley del Seguro Social, artículos 27 y 28 (IMSS); INEGI, valor de la UMA 2026; CONASAMI, salarios mínimos 2026 (DOF). Revisado en diciembre de 2026.</small></p>
"""},
 {
  "slug": "tabla-de-vacaciones-mexico",
  "calc": "vacaciones-mexico",
  "title": "Tabla de vacaciones 2027 México: días por año y prima vacacional",
  "desc": "Tabla de vacaciones de la LFT para 2026 y 2027: 12 días el primer año, 20 el quinto y 2 más cada 5 años. Prima vacacional y proporcionales, con ejemplos.",
  "h1": "Tabla de vacaciones 2026 y 2027 (México): días por año de antigüedad",
  "intro": "Con 1 año de antigüedad te tocan 12 días de vacaciones pagadas; cada año suman 2 hasta llegar a 20 días al cumplir 5 años, y desde ahí 2 días más por cada 5 años: 22 días del sexto al décimo año, 24 del undécimo al decimoquinto, y así. Encima cobras una prima vacacional de al menos el 25 %: con 500 pesos diarios y 3 años cumplidos son 16 días, 8000 pesos de salario y 2000 de prima. La tabla es la misma en 2026 y en 2027.",
  "body": """
<h2>Tabla de días de vacaciones por año de antigüedad</h2>
<p>Es la tabla del artículo 76 de la Ley Federal del Trabajo desde la reforma conocida como «vacaciones dignas» (DOF del 27 de diciembre de 2022, en vigor desde el 1 de enero de 2023). Los días son laborables y corresponden al año de servicio que acabas de cumplir. Las tres últimas columnas son un ejemplo con un sueldo de 15.000 pesos al mes (500 pesos diarios) y la prima mínima del 25 %:</p>
<div class="tblw"><table>
<thead><tr><th>Años cumplidos</th><th>Días de vacaciones</th><th>Salario de esos días</th><th>Prima vacacional (25 %)</th><th>Total</th></tr></thead>
<tbody>
<tr><td>1</td><td>12</td><td>6.000,00</td><td>1.500,00</td><td>7.500,00</td></tr><tr><td>2</td><td>14</td><td>7.000,00</td><td>1.750,00</td><td>8.750,00</td></tr><tr><td>3</td><td>16</td><td>8.000,00</td><td>2.000,00</td><td>10.000,00</td></tr><tr><td>4</td><td>18</td><td>9.000,00</td><td>2.250,00</td><td>11.250,00</td></tr><tr><td>5</td><td>20</td><td>10.000,00</td><td>2.500,00</td><td>12.500,00</td></tr><tr><td>6 a 10</td><td>22</td><td>11.000,00</td><td>2.750,00</td><td>13.750,00</td></tr><tr><td>11 a 15</td><td>24</td><td>12.000,00</td><td>3.000,00</td><td>15.000,00</td></tr><tr><td>16 a 20</td><td>26</td><td>13.000,00</td><td>3.250,00</td><td>16.250,00</td></tr><tr><td>21 a 25</td><td>28</td><td>14.000,00</td><td>3.500,00</td><td>17.500,00</td></tr><tr><td>26 a 30</td><td>30</td><td>15.000,00</td><td>3.750,00</td><td>18.750,00</td></tr><tr><td>31 a 35</td><td>32</td><td>16.000,00</td><td>4.000,00</td><td>20.000,00</td></tr><tr><td>36 a 40</td><td>34</td><td>17.000,00</td><td>4.250,00</td><td>21.250,00</td></tr><tr><td>41 a 45</td><td>36</td><td>18.000,00</td><td>4.500,00</td><td>22.500,00</td></tr>
</tbody></table></div>
<p>La ley no pone tope: después de los 45 años la cuenta sigue con 2 días más cada cinco años. Son días mínimos; tu contrato o el contrato colectivo pueden darte más, nunca menos.</p>
<h2>Cuánto cobras: prima vacacional con ejemplo</h2>
<p>Durante las vacaciones cobras tu salario normal y, además, la prima vacacional, que no puede ser menor del 25 % del salario de los días de vacaciones (artículo 80). La cuenta es: salario diario × días de vacaciones × 25 %.</p>
<ol>
<li>Sueldo de 15.000 pesos al mes: 15.000 ÷ 30 = 500 pesos diarios.</li>
<li>Has cumplido 3 años: te tocan 16 días.</li>
<li>Salario de esos días: 500 × 16 = 8000 pesos.</li>
<li>Prima vacacional: 8000 × 25 % = <b>2000 pesos</b>.</li>
</ol>
<p>Con el salario mínimo de 2027, 348,12 pesos diarios fuera de la frontera norte, el primer año son 12 días: 4177,44 pesos de salario y 1044,36 de prima. La prima no paga ISR hasta 15 veces la UMA diaria en el año (artículo 93, fracción XIV, de la Ley del ISR): 1759,65 pesos con la UMA vigente desde febrero de 2026. En el ejemplo de 2000 pesos, solo 240,35 se suman al sueldo gravable.</p>
<h2>Cuándo se toman las vacaciones</h2>
<ul>
<li><b>Plazo:</b> el patrón tiene que darte las vacaciones dentro de los seis meses siguientes a cada aniversario (artículo 81). Cada año te debe entregar una constancia con tu antigüedad, los días que te tocan y la fecha en que vas a disfrutarlos.</li>
<li><b>Días seguidos:</b> al menos 12 días tienen que ser continuos; el resto lo puedes repartir como lo necesites (artículo 78).</li>
<li><b>Días que no cuentan:</b> como son días laborables, tus días de descanso semanal y los festivos obligatorios que caigan dentro de las vacaciones no se descuentan.</li>
<li><b>No se cambian por dinero:</b> mientras sigues en la empresa, las vacaciones no se pueden pagar en lugar de disfrutarlas (artículo 79).</li>
<li><b>Trabajos de temporada:</b> quien trabaja de forma discontinua o por temporadas tiene vacaciones en proporción a los días trabajados en el año (artículo 77).</li>
</ul>
<h2>Vacaciones proporcionales al terminar el trabajo</h2>
<p>Si la relación laboral termina, por renuncia o por despido, te tienen que pagar en el finiquito las vacaciones que no hayas disfrutado y la parte proporcional del año en curso, con su prima (artículo 79). La cuenta es: días del año en curso × días trabajados desde tu último aniversario ÷ 365.</p>
<div class="tblw"><table>
<thead><tr><th>Caso (500 pesos diarios)</th><th>Días proporcionales</th><th>Vacaciones</th><th>Prima (25 %)</th></tr></thead>
<tbody>
<tr><td>Sales a los 182 días de entrar (primer año, 12 días)</td><td>12 × 182 ÷ 365 = 5,98</td><td>2.991,78</td><td>747,95</td></tr>
<tr><td>Sales con 3 años cumplidos y 120 días más (cuarto año, 18 días)</td><td>18 × 120 ÷ 365 = 5,92</td><td>2.958,90</td><td>739,73</td></tr>
</tbody></table></div>
<p>En el segundo caso, si no disfrutaste los 16 días del tercer año, se suman: 8000 pesos más 2000 de prima. Las acciones para reclamar prestaciones laborales prescriben en un año (artículo 516), así que no conviene dejarlo pasar.</p>
<h2>¿Cambia algo en 2027?</h2>
<p>No. Los días de vacaciones y la prima vacacional son los mismos en 2027: los artículos 76 a 81 no se han vuelto a reformar desde 2022. La reforma de la jornada laboral publicada en el DOF el 1 de mayo de 2026 baja la jornada máxima de 48 a 46 horas semanales en 2027 y hasta 40 en 2030, pero no toca las vacaciones. En la Cámara de Diputados hay iniciativas sobre vacaciones, como la de marzo de 2026 para poder intercambiar o ceder días entre compañeros, pero mientras no se aprueben y se publiquen en el DOF no son ley. Lo que sí cambia en 2027 es el salario mínimo, y con él lo que cobran por vacaciones quienes ganan el mínimo.</p>
<h2>Preguntas frecuentes</h2>
<h3>¿Cuántos días de vacaciones me tocan con 5 años?</h3>
<p>20 días. Al cumplir 6 años pasan a 22 y se quedan así hasta el décimo año.</p>
<h3>¿Cuántos días de vacaciones me tocan con 10 años?</h3>
<p>22 días. Al cumplir 11 años suben a 24.</p>
<h3>¿Tengo vacaciones antes de cumplir el primer año?</h3>
<p>El derecho a los 12 días nace al cumplir el año. Si dejas la empresa antes, te pagan la parte proporcional con su prima.</p>
<h3>¿Se acumulan las vacaciones que no tomé?</h3>
<p>La ley obliga a darlas dentro de los seis meses siguientes al aniversario. Si no te las dieron, puedes reclamarlas, dentro del plazo de un año para reclamar, y al terminar la relación laboral te tienen que pagar las pendientes.</p>
<h2>Calcúlalo con tu sueldo</h2>
<p>La <a href="/vacaciones-mexico/">calculadora de vacaciones y prima vacacional</a> te dice los días de este año, la prima y la parte exenta de ISR con tu sueldo y tu porcentaje de prima. Si dejas el trabajo, la <a href="/finiquito-mexico/">calculadora de finiquito</a> suma las vacaciones proporcionales al aguinaldo y a los días pendientes, y la de <a href="/liquidacion-mexico/">liquidación</a>, la indemnización si te despiden sin causa. Los días de vacaciones también cambian tu <a href="/guias/factor-de-integracion-2026/">factor de integración</a> y tu cotización al IMSS.</p>
<p><small>Fuentes: <a href="https://www.diputados.gob.mx/LeyesBiblio/pdf/LFT.pdf" rel="noopener">Ley Federal del Trabajo, artículos 76 a 81 y 516 (Cámara de Diputados)</a>; <a href="https://gaceta.diputados.gob.mx/PDF/65/2022/dic/DOF27DIC2022-Arts76y78LeyFedTrabajoVacaciones.pdf" rel="noopener">Decreto que reforma los artículos 76 y 78 de la LFT, DOF 27/12/2022 (Cámara de Diputados)</a>; <a href="https://www.diputados.gob.mx/LeyesBiblio/ref/lft/LFT_ref52_01may26.pdf" rel="noopener">Decreto de reforma de la jornada laboral, DOF 01/05/2026 (Cámara de Diputados)</a>; <a href="https://gaceta.diputados.gob.mx/PDF/66/2026/mar/20260304-II-5.pdf" rel="noopener">Gaceta Parlamentaria del 4 de marzo de 2026, iniciativa sobre los artículos 78 y 81</a>; <a href="https://wwwmat.sat.gob.mx/articulo/15199/articulo-93" rel="noopener">Ley del ISR, artículo 93, fracción XIV (SAT)</a>. Revisado en diciembre de 2026.</small></p>
"""},
 {
  "slug": "pensiones-2027",
  "calc": "pension-jubilacion-espana",
  "title": "Subida pensiones 2027: cuánto suben, máxima y mínimas",
  "desc": "Las pensiones de 2027 suben un 3,5 % y las mínimas entre un 8,8 % y un 14,2 %. Tabla con lo que cobrarás al mes, la pensión máxima y las cuantías mínimas.",
  "h1": "Subida de las pensiones en 2027: cuánto suben y cuánto vas a cobrar",
  "intro": "Las pensiones contributivas suben un 3,5 % en 2027: una de 1.200 € pasa a 1.242 € al mes. La pensión máxima queda en 3.481 € al mes y las mínimas suben entre un 8,8 % y un 14,2 %. La subida se aplica desde el 1 de enero, sin que tengas que pedir nada.",
  "body": """
<h2>Tabla: cuánto cobrarás en 2027 según tu pensión actual</h2>
<p>Pensión contributiva en euros brutos al mes, en 14 pagas, con la subida general del 3,5 %:</p>
<div class="tblw"><table>
<thead><tr><th>Pensión en 2026</th><th>Pensión en 2027</th><th>Más al mes</th><th>Más al año</th></tr></thead>
<tbody>
<tr><td>800,00</td><td>828,00</td><td>28,00</td><td>392,00</td></tr><tr><td>1.000,00</td><td>1.035,00</td><td>35,00</td><td>490,00</td></tr><tr><td>1.200,00</td><td>1.242,00</td><td>42,00</td><td>588,00</td></tr><tr><td>1.400,00</td><td>1.449,00</td><td>49,00</td><td>686,00</td></tr><tr><td>1.600,00</td><td>1.656,00</td><td>56,00</td><td>784,00</td></tr><tr><td>1.800,00</td><td>1.863,00</td><td>63,00</td><td>882,00</td></tr><tr><td>2.000,00</td><td>2.070,00</td><td>70,00</td><td>980,00</td></tr><tr><td>2.500,00</td><td>2.587,50</td><td>87,50</td><td>1.225,00</td></tr><tr><td>3.000,00</td><td>3.105,00</td><td>105,00</td><td>1.470,00</td></tr>
</tbody></table></div>
<p>Si tienes hijos y tu pensión se causó desde febrero de 2021, súmale el complemento para reducir la brecha de género: 38,20 € al mes por hijo en 2027, hasta 4 hijos. Hazlo con la <a href="/complemento-brecha-genero-espana/">calculadora del complemento de brecha de género</a>.</p>
<p>Para otra cantidad, multiplica tu pensión por 1,035. Según el Ministerio, la pensión media de jubilación sube unos 774,50 € al año. La subida es bruta: si tu pensión paga IRPF, la retención también puede cambiar un poco.</p>
<h2>Pensiones mínimas de 2027</h2>
<p>Las mínimas suben más que el resto. En 14 pagas:</p>
<div class="tblw"><table>
<thead><tr><th>Pensión</th><th>Al mes (14 pagas)</th><th>Al año</th></tr></thead>
<tbody>
<tr><td>Jubilación, 65 años o más, sin cónyuge a cargo</td><td>1.019,00</td><td>14.266,00</td></tr><tr><td>Jubilación, 65 años o más, con cónyuge a cargo</td><td>1.434,90</td><td>20.088,60</td></tr><tr><td>Jubilación, menos de 65 años, sin cónyuge a cargo</td><td>953,40</td><td>13.347,60</td></tr><tr><td>Jubilación, menos de 65 años, con cónyuge a cargo</td><td>1.434,90</td><td>20.088,60</td></tr><tr><td>No contributiva de jubilación o invalidez</td><td>717,50</td><td>10.045,00</td></tr><tr><td>SOVI no concurrente</td><td>652,70</td><td>9.137,80</td></tr>
</tbody></table></div>
<p>La mínima de jubilación con 65 años o más y sin cónyuge a cargo era de 13.106,80 € al año en 2026: sube 1.159,20 €, 82,80 € más en cada paga. Con cónyuge a cargo pasa de 17.592,40 a 20.088,60 €, 178,30 € más por paga.</p>
<h2>¿Quién cobra el complemento a mínimos?</h2>
<p>Si tu pensión calculada no llega a la mínima, la Seguridad Social añade la diferencia, siempre que tus otros ingresos no pasen de un límite. En 2027 ese límite es de 9.773 € al año sin cónyuge a cargo y de 11.399 € con cónyuge a cargo. Por ejemplo, con una pensión propia de 850 € al mes, 65 años y sin cónyuge a cargo, el complemento sería de 169 € por paga hasta los 1.019 €.</p>
<h2>Pensión máxima en 2027</h2>
<p>El tope pasa de 3.359,60 a <b>3.481 € al mes</b>, 48.734 € al año en 14 pagas. Nadie cobra más de esa cifra en pensiones públicas, aunque por sus cotizaciones le saliera una cantidad mayor.</p>
<h2>Otras cuantías que cambian</h2>
<ul>
<li>Ingreso Mínimo Vital y pensiones no contributivas: suben un 14,1 %.</li>
<li>Complemento para reducir la brecha de género: 38,20 € al mes por cada hijo.</li>
<li>Cotización al Mecanismo de Equidad Intergeneracional (MEI): sube al 1 %, un 0,83 % a cargo de la empresa y un 0,17 % del trabajador.</li>
</ul>
<h2>Si te jubilas en 2027</h2>
<p>La subida del 3,5 % es para quien ya cobra una pensión. Si te jubilas el año que viene, cambian las reglas de cálculo: la edad ordinaria llega a los 67 años, o a los 65 si has cotizado al menos 38 años y 6 meses, y para cobrar el 100 % de la base reguladora hacen falta 37 años cotizados (en 2026 bastan 36 años y 6 meses). Con una base media de 2.200 € y 20 años cotizados, la pensión sería de 1.176,31 € al mes si te jubilas en 2026 y de 1.157,83 € en 2027. Puedes ver tu caso en la <a href="/pension-jubilacion-espana/">calculadora de pensión de jubilación</a>, que tiene los dos años.</p>
<h2>Preguntas frecuentes</h2>
<h3>¿Es definitiva la subida de las pensiones de 2027?</h3>
<p>Está en vigor por el Real Decreto-ley 46/2026, publicado en el BOE el 16 de diciembre. Como todo decreto-ley, el Congreso tiene que convalidarlo en los 30 días hábiles siguientes a su publicación.</p>
<h3>¿Tengo que hacer algún trámite?</h3>
<p>No. La Seguridad Social aplica la subida de oficio y envía una carta con la cuantía nueva.</p>
<h3>¿Sube también la paga extra?</h3>
<p>Sí. Las 14 pagas suben igual, así que las de verano y Navidad de 2027 ya llevan la cantidad nueva.</p>
<p>Si todavía trabajas, la <a href="/sueldo-neto-espana/">calculadora de sueldo neto</a> y la de <a href="/plan-pensiones-deduccion-espana/">planes de pensiones</a> te ayudan a planificar lo que te falta; si eres autónomo, tu base de cotización se elige al fijar la <a href="/cuota-autonomos-espana/">cuota de autónomos</a>.</p>
<p><small>Fuentes: La Moncloa y Ministerio de Inclusión, Seguridad Social y Migraciones, revalorización de las pensiones en 2027 (17/12/2026); Real Decreto-ley 46/2026 (BOE 16/12/2026); Ley General de la Seguridad Social, artículos 205 y 210. Revisado en diciembre de 2026.</small></p>
"""},
 {
  "slug": "salario-minimo-2027-mexico",
  "calc": "sueldo-neto-mexico",
  "title": "Salario mínimo 2027 en México: por día, semana, quincena y mes",
  "desc": "El salario mínimo 2027 en México es de 348,12 pesos diarios y 462,91 en la frontera norte. Tabla por hora, semana, quincena y mes, y cómo cambia tu aguinaldo.",
  "h1": "Salario mínimo 2027 en México: cuánto es por día, semana, quincena y mes",
  "intro": "El salario mínimo 2027 en México es de 348,12 pesos diarios, unos 10.588 pesos al mes, desde el 1 de enero. En la Zona Libre de la Frontera Norte es de 462,91 pesos diarios. Sube un 10,5 % y un 5 % sobre 2026.",
  "body": """
<h2>Tabla del salario mínimo 2027</h2>
<p>Cantidades en pesos. La columna de la derecha es lo que aumenta la zona general frente a 2026, cuando el mínimo es de 315,04 pesos diarios:</p>
<div class="tblw"><table>
<thead><tr><th>Periodo</th><th>Zona general</th><th>Frontera norte</th><th>Aumento, zona general</th></tr></thead>
<tbody>
<tr><td>Por hora (jornada de 8 horas)</td><td>43,52</td><td>57,86</td><td>4,13</td></tr><tr><td>Por día</td><td>348,12</td><td>462,91</td><td>33,08</td></tr><tr><td>Por semana (7 días)</td><td>2.436,84</td><td>3.240,37</td><td>231,56</td></tr><tr><td>Por catorcena (14 días)</td><td>4.873,68</td><td>6.480,74</td><td>463,12</td></tr><tr><td>Por quincena (15 días)</td><td>5.221,80</td><td>6.943,65</td><td>496,20</td></tr><tr><td>Por mes de 30 días</td><td>10.443,60</td><td>13.887,30</td><td>992,40</td></tr><tr><td>Promedio mensual (365 ÷ 12)</td><td>10.588,65</td><td>14.080,18</td><td>1.006,18</td></tr><tr><td>Por año (365 días)</td><td>127.063,80</td><td>168.962,15</td><td>12.074,20</td></tr>
</tbody></table></div>
<h2>¿Por qué unos dicen 10.443 y otros 10.588 pesos al mes?</h2>
<p>Las dos cifras salen del mismo salario diario. Si se multiplica por 30 días dan 10.443,60 pesos, que es como se hace en la mayoría de las nóminas mensuales y en los cálculos de prestaciones. Si se reparten los 365 días del año en 12 meses, dan 10.588,65, el promedio que usa la CONASAMI en sus comunicados. Lo que la ley protege es el salario por día: nadie puede ganar menos de 348,12 pesos por jornada.</p>
<h2>¿Cuándo empieza a pagarse?</h2>
<p>El 1 de enero de 2027. La quincena o semana que incluya días de diciembre y de enero se paga con los dos valores: 315,04 pesos por cada día de 2026 y 348,12 por cada día de 2027. No tienes que pedirlo ni firmar nada. El anuncio y la tabla son de la Presidencia y de la CONASAMI; a 19 de diciembre no hemos localizado todavía la resolución en el Diario Oficial de la Federación, y añadiremos el enlace cuando esté.</p>
<h2>Qué prestaciones suben con el mínimo</h2>
<p>Para quien gana el salario mínimo, todo lo que se calcula con el salario diario sube en la misma proporción:</p>
<div class="tblw"><table>
<thead><tr><th>Prestación mínima</th><th>Zona general</th><th>Frontera norte</th></tr></thead>
<tbody>
<tr><td><a href="/aguinaldo-mexico/">Aguinaldo</a> de 15 días por un año completo</td><td>5.221,80</td><td>6.943,65</td></tr><tr><td>12 días de <a href="/vacaciones-mexico/">vacaciones</a> del primer año</td><td>4.177,44</td><td>5.554,92</td></tr><tr><td>Prima vacacional del 25 % de esos 12 días</td><td>1.044,36</td><td>1.388,73</td></tr><tr><td><a href="/prima-dominical-mexico/">Prima dominical</a> por domingo trabajado</td><td>87,03</td><td>115,73</td></tr><tr><td>Una <a href="/horas-extra-mexico/">hora extra</a> doble</td><td>87,03</td><td>115,73</td></tr><tr><td>Tope diario para la <a href="/prima-antiguedad-mexico/">prima de antigüedad</a> (2 salarios mínimos)</td><td>696,24</td><td>925,82</td></tr>
</tbody></table></div>
<p>El tope de la prima de antigüedad afecta también a quien gana más: si tu salario diario supera los 696,24 pesos, la prima se calcula con esa cifra desde enero.</p>
<h2>Ejemplo: cuánto cobrarás por quincena</h2>
<p>Ana gana el mínimo en la zona general. En diciembre cobra 4.725,60 pesos por quincena (315,04 × 15). Desde la primera quincena de enero serán 5.221,80 pesos (348,12 × 15): 496,20 más. Si además trabaja dos domingos, suma 174,06 pesos de prima dominical.</p>
<h2>Preguntas frecuentes</h2>
<h3>¿El salario mínimo 2027 paga ISR?</h3>
<p>No. A quien solo gana el salario mínimo no se le retiene ISR, y su cuota del IMSS la cubre el patrón. Si cobras más que el mínimo, calcula lo que te queda con la <a href="/sueldo-neto-mexico/">calculadora de sueldo neto</a>.</p>
<h3>¿Me tienen que subir el sueldo si gano más que el mínimo?</h3>
<p>La ley solo obliga a que nadie quede por debajo del mínimo nuevo. Si ganas, por ejemplo, 10.200 pesos por un mes de 30 días, tu sueldo quedaría por debajo de los 10.443,60 y te lo deben subir al menos hasta esa cantidad. Si ya ganas más, el aumento depende de tu contrato o de la empresa.</p>
<h3>¿Cambia el salario mínimo de los oficios?</h3>
<p>Sí. La CONASAMI fija además salarios mínimos profesionales para una lista de oficios, como albañilería, cocina o manejo de camiones, que son iguales o mayores que el general. Revisa el tuyo en su tabla.</p>
<h3>¿Qué municipios cobran el salario mínimo de la frontera norte?</h3>
<p>Según la resolución de 2026, los de la Zona Libre de la Frontera Norte: siete de Baja California (entre ellos Tijuana, Mexicali y Ensenada), once de Sonora (como Nogales y San Luis Río Colorado), ocho de Chihuahua (como Juárez y Ojinaga), ocho de Coahuila (como Piedras Negras y Acuña), Anáhuac en Nuevo León y diez de Tamaulipas (como Nuevo Laredo, Reynosa y Matamoros). Cuenta el lugar donde trabajas.</p>
<h3>¿Las multas y los créditos suben igual?</h3>
<p>No. Las multas, los topes del IMSS y muchas exenciones de impuestos se miden en UMA, no en salarios mínimos. La UMA de 2027 la publica el INEGI en enero y entra en vigor el 1 de febrero.</p>
<p><small>Fuentes: <a href="https://www.gob.mx/presidencia/prensa/salario-minimo-acumula-alza-historica-de-173-en-terminos-reales-en-2027-sera-de-348-12-pesos-el-general-y-462-91-en-frontera-presidenta" rel="noopener">Presidencia de la República, salario mínimo 2027</a>; <a href="https://www.gob.mx/cms/uploads/attachment/file/1119691/Tabla_de_Salarios_Mi_nimos_2027.pdf" rel="noopener">CONASAMI, tabla de salarios mínimos vigentes a partir del 1 de enero de 2027</a>; CONASAMI, salarios mínimos 2026 (DOF 09/12/2025); Ley Federal del Trabajo, artículos 67, 71, 76, 80, 87, 162 y 486. Revisado en diciembre de 2026.</small></p>
"""},
 {
  "slug": "tin-y-tae",
  "calc": "calcular-tin",
  "title": "TIN y TAE: diferencia, cómo se calculan y cuál mirar",
  "desc": "TIN y TAE explicados con cifras: un TIN del 7 % es una TAE del 7,23 % pagando cada mes, y con un 2 % de comisión sube al 8,14 %. Tabla y ejemplos.",
  "h1": "TIN y TAE: qué son, en qué se diferencian y cuál mirar",
  "intro": "El TIN es el interés que se aplica a lo que debes o a lo que ahorras; la TAE es ese mismo interés expresado en un año completo, con la frecuencia de pago y las comisiones dentro. Un préstamo al 7 % de TIN con cuotas mensuales tiene una TAE del 7,23 % sin comisiones y del 8,14 % si cobra un 2 % de apertura a 5 años. Para comparar ofertas, la cifra buena es la TAE.",
  "body": """
<h2>Qué es el TIN</h2>
<p>El tipo de interés nominal (TIN) es el precio del dinero que pactas con la entidad: lo que te cobra por prestarte o lo que te paga por tu depósito. Se expresa en tanto por ciento anual, pero se aplica repartido entre los periodos de pago. Con un TIN del 6 % y cuotas mensuales, cada mes se cobra un 0,5 % sobre el capital pendiente. El TIN sirve para saber cuánto interés pagas en cada cuota, pero no recoge las comisiones ni el efecto de pagar varias veces al año.</p>
<h2>Qué es la TAE</h2>
<p>La tasa anual equivalente (TAE) parte del TIN y le suma el efecto de la frecuencia de pago y las comisiones y gastos ligados al producto, como explica el Banco de España. Por eso, en un préstamo con cuotas mensuales y sin comisiones, la TAE ya es algo mayor que el TIN: los intereses de cada mes se pagan antes y, en términos de un año, pesan más. Si además hay comisión de apertura, recibes menos dinero y devuelves lo mismo, y la TAE sube otra vez. En una cuenta o un depósito pasa lo contrario: una comisión de mantenimiento o una tarjeta obligatoria bajan la TAE por debajo del TIN anunciado.</p>
<h2>Tabla: de TIN a TAE según cada cuánto se paga</h2>
<p>TAE sin comisiones que corresponde a cada TIN, con pagos mensuales, trimestrales y semestrales:</p>
<div class="tblw"><table>
<thead><tr><th>TIN</th><th>TAE pago mensual</th><th>TAE pago trimestral</th><th>TAE pago semestral</th></tr></thead>
<tbody>
<tr><td>2 %</td><td>2,02 %</td><td>2,02 %</td><td>2,01 %</td></tr><tr><td>3 %</td><td>3,04 %</td><td>3,03 %</td><td>3,02 %</td></tr><tr><td>4 %</td><td>4,07 %</td><td>4,06 %</td><td>4,04 %</td></tr><tr><td>5 %</td><td>5,12 %</td><td>5,09 %</td><td>5,06 %</td></tr><tr><td>6 %</td><td>6,17 %</td><td>6,14 %</td><td>6,09 %</td></tr><tr><td>7 %</td><td>7,23 %</td><td>7,19 %</td><td>7,12 %</td></tr><tr><td>8 %</td><td>8,30 %</td><td>8,24 %</td><td>8,16 %</td></tr><tr><td>10 %</td><td>10,47 %</td><td>10,38 %</td><td>10,25 %</td></tr><tr><td>12 %</td><td>12,68 %</td><td>12,55 %</td><td>12,36 %</td></tr><tr><td>15 %</td><td>16,08 %</td><td>15,87 %</td><td>15,56 %</td></tr><tr><td>20 %</td><td>21,94 %</td><td>21,55 %</td><td>21,00 %</td></tr>
</tbody></table></div>
<p>La fórmula es TAE = (1 + TIN ÷ pagos al año)<sup>pagos al año</sup> − 1. Con un TIN del 7 % y 12 pagos: (1 + 0,07 ÷ 12)<sup>12</sup> − 1 = 7,23 %. Cuanto más alto es el tipo, más se separan las dos cifras.</p>
<h2>Cuánto sube la TAE una comisión de apertura</h2>
<p>Préstamo de 10.000 a 60 meses con un TIN del 7 %: la cuota es de 198,01 y pagas 1880,72 de intereses. La comisión no cambia la cuota, pero sí la TAE:</p>
<div class="tblw"><table>
<thead><tr><th>Comisión de apertura</th><th>Lo que recibes</th><th>TAE</th></tr></thead>
<tbody>
<tr><td>0 %</td><td>10.000</td><td>7,23 %</td></tr><tr><td>1 %</td><td>9900</td><td>7,68 %</td></tr><tr><td>2 %</td><td>9800</td><td>8,14 %</td></tr><tr><td>3 %</td><td>9700</td><td>8,61 %</td></tr>
</tbody></table></div>
<p>El plazo también cuenta: con la misma comisión del 2 % y el mismo TIN del 7 %, la TAE es del 11,36 % a 12 meses, del 9,38 % a 24, del 8,70 % a 36, del 8,14 % a 60 y del 7,72 % a 120, porque la comisión se reparte entre menos cuotas cuanto más corto es el préstamo. Por eso un préstamo pequeño y corto con comisión puede salir más caro que otro con un TIN más alto y sin ella.</p>
<h2>Cuál mirar en cada caso</h2>
<ul>
<li><b>Para comparar préstamos o depósitos:</b> la TAE, siempre que compares el mismo plazo e importe.</li>
<li><b>Para saber cuánto interés pagas cada mes:</b> el TIN, dividido entre 12, por el capital que debes.</li>
<li><b>Hipotecas variables:</b> la TAE se calcula suponiendo que el índice de referencia no cambia, así que es orientativa; mira también el diferencial.</li>
<li><b>Cuentas y depósitos con condiciones:</b> lee qué exigen para el TIN anunciado (domiciliar la nómina, una tarjeta, un saldo máximo remunerado): todo eso se refleja en la TAE.</li>
</ul>
<p>Si solo sabes la cuota de un préstamo, saca el TIN y la TAE con la <a href="/calcular-tin/">calculadora del interés de un préstamo</a>. Si tienes el TIN y las comisiones, usa la <a href="/tae-espana/">calculadora de TAE</a>, y para ver la cuota de un importe, el <a href="/prestamo/">simulador de préstamos</a>.</p>
<h2>Preguntas frecuentes</h2>
<h3>¿Qué es mejor, un TIN bajo o una TAE baja?</h3>
<p>Una TAE baja, porque incluye las comisiones. Un TIN bajo con una comisión de apertura alta puede acabar con una TAE mayor que otra oferta sin comisiones.</p>
<h3>¿Por qué la TAE es mayor que el TIN si no hay comisiones?</h3>
<p>Porque pagas los intereses cada mes y no al final del año. Con un TIN del 5 % mensual, la TAE es del 5,12 %.</p>
<h3>¿Puede la TAE ser menor que el TIN?</h3>
<p>En una cuenta o un depósito, sí: si tiene comisiones, la rentabilidad real baja. En un préstamo con pago mensual, no.</p>
<h3>¿Cómo paso de TAE a TIN?</h3>
<p>Sin comisiones: TIN = 12 × ((1 + TAE)<sup>1/12</sup> − 1). Una TAE del 6,17 % equivale a un TIN del 6 % con pagos mensuales.</p>
<p><small>Fuentes: <a href="https://clientebancario.bde.es/pcb/es/menu-horizontal/productosservici/relacionados/tiposinteres/" rel="noopener">Banco de España, Portal del Cliente Bancario: tipos de interés</a>; <a href="https://clientebancario.bde.es/pcb/es/blog/Publicidad-%E2%80%A6_s_7848a1695820461-html.html" rel="noopener">Banco de España: ¿Publicidad?… siempre nos quedará la TAE</a>. Cifras calculadas con las fórmulas de la página. Revisado en diciembre de 2026.</small></p>
"""},
 {
  "slug": "smi-2027",
  "calc": "sueldo-neto-espana",
  "title": "SMI 2027: salario mínimo al mes, al año y por jornada (tabla)",
  "desc": "El SMI 2027 es de 1.286 € al mes en 14 pagas, 18.004 € al año. Tabla por jornada, cuánto queda neto, precio por hora y qué cambia en embargos y finiquitos.",
  "h1": "SMI 2027: cuánto es el salario mínimo en España",
  "intro": "El SMI 2027 es de 1.286 € brutos al mes en 14 pagas, o 1.500,33 € en 12. Son 18.004 € al año, 910 € más que en 2026 (un 5,3 %). Está en vigor desde el 1 de enero de 2027.",
  "body": """
<h2>Tabla del salario mínimo 2026 y 2027</h2>
<p>Cantidades brutas en euros para una jornada completa:</p>
<div class="tblw"><table>
<thead><tr><th>Periodo</th><th>2026</th><th>2027</th><th>Diferencia</th></tr></thead>
<tbody>
<tr><td>Al día</td><td>40,70</td><td>42,87</td><td>2,17</td></tr><tr><td>Al mes, en 14 pagas</td><td>1.221,00</td><td>1.286,00</td><td>65,00</td></tr><tr><td>Al mes, en 12 pagas</td><td>1.424,50</td><td>1.500,33</td><td>75,83</td></tr><tr><td>Al año</td><td>17.094,00</td><td>18.004,00</td><td>910,00</td></tr>
</tbody></table></div>
<h2>SMI 2027 a media jornada y por horas semanales</h2>
<p>Si trabajas menos horas cobras la parte proporcional. La tabla supone que la jornada completa de tu empresa es de 40 horas; si es menor, divide tus horas entre las de tu convenio.</p>
<div class="tblw"><table>
<thead><tr><th>Jornada semanal</th><th>Al mes, 14 pagas</th><th>Al mes, 12 pagas</th><th>Al año</th></tr></thead>
<tbody>
<tr><td>40 horas</td><td>1.286,00</td><td>1.500,33</td><td>18.004,00</td></tr><tr><td>35 horas</td><td>1.125,25</td><td>1.312,79</td><td>15.753,50</td></tr><tr><td>30 horas</td><td>964,50</td><td>1.125,25</td><td>13.503,00</td></tr><tr><td>25 horas</td><td>803,75</td><td>937,71</td><td>11.252,50</td></tr><tr><td>20 horas</td><td>643,00</td><td>750,17</td><td>9.002,00</td></tr><tr><td>15 horas</td><td>482,25</td><td>562,62</td><td>6.751,50</td></tr><tr><td>10 horas</td><td>321,50</td><td>375,08</td><td>4.501,00</td></tr>
</tbody></table></div>
<h2>¿Cuánto queda neto con el salario mínimo de 2027?</h2>
<p>De la nómina se descuenta un 6,52 % de Seguridad Social: 1.173,86 € al año. La retención de IRPF desaparece a ese nivel de sueldo, porque el Real Decreto-ley 38/2026 la rebaja en hasta 1.033,58 € al año para quien gana 18.004 € o menos. Con un contrato indefinido a jornada completa quedan unos <b>16.830,14 € netos al año</b>:</p>
<ul>
<li>En 14 pagas, 1.188,18 € en cada nómina normal y 1.286 € en cada paga extra.</li>
<li>En 12 pagas, 1.402,51 € todos los meses.</li>
</ul>
<h2>Salario mínimo por hora</h2>
<p>El decreto solo da un precio por hora para las empleadas y empleados de hogar que trabajan por horas: <b>10,06 €</b>, con vacaciones y pagas extra ya incluidas. Los trabajadores eventuales y temporeros con contratos de hasta 120 días en una empresa cobran al menos 60,88 € por jornada. Para el resto, el valor de la hora sale de dividir 18.004 € entre las horas anuales del convenio: con 1.780 horas, 10,11 €.</p>
<h2>¿Me tienen que subir el sueldo?</h2>
<p>Suma todo lo que cobras en un año a jornada completa. Si no llega a 18.004 €, la empresa tiene que subirte hasta esa cifra. Si ya la superas, el decreto no te da derecho a un aumento, aunque tu salario base sea menor que 1.286 €: la norma permite compensar la subida con otros pagos que ya recibes.</p>
<p>Ejemplo: Rosa cobra 1.240 € en 14 pagas, 17.360 € al año, sin complementos. Desde enero le faltan 644 € para el mínimo, así que su paga sube 46 €, hasta 1.286 €.</p>
<h2>Qué más cambia con el SMI</h2>
<ul>
<li><b>Embargos.</b> La parte del sueldo que no se puede tocar pasa de 1.221 a 1.286 € al mes. Con 2.000 € netos, el máximo baja de 233,70 a 214,20 €: haz tu cuenta en la <a href="/embargo-nomina-espana/">calculadora de embargo de nómina</a>.</li>
<li><b>Pagas extra.</b> Cada una es de 1.286 € si cobras el mínimo. Si te vas a mitad de año, la parte generada va en el <a href="/finiquito-espana/">finiquito</a>.</li>
<li><b>IRPF.</b> Quien cobre hasta 23.171,89 € al año tendrá una retención menor. Puedes ver la de 2026 en la <a href="/retencion-irpf-espana/">calculadora de retención</a>.</li>
</ul>
<h2>Preguntas frecuentes</h2>
<h3>¿Cuánto es el SMI 2027 en 12 pagas?</h3>
<p>1.500,33 € brutos al mes, que es el resultado de repartir 18.004 € en doce nóminas.</p>
<h3>¿Desde cuándo se cobra?</h3>
<p>Desde el 1 de enero de 2027. El Real Decreto 1013/2026 salió en el BOE el 19 de noviembre de 2026, así que no habrá atrasos: la nómina de enero ya tiene que llevar la cifra nueva.</p>
<h3>¿Se paga el salario mínimo en un contrato de formación?</h3>
<p>Sí, en proporción al tiempo de trabajo efectivo. Las horas dedicadas a formarse no cuentan para esa proporción.</p>
<h3>¿Puede un convenio pagar menos?</h3>
<p>No por la jornada completa de un año. Ningún sueldo puede quedar por debajo de 18.004 € al año, diga lo que diga el convenio.</p>
<p><small>Fuentes: <a href="https://www.boe.es/boe/dias/2026/11/19/pdfs/BOE-A-2026-24189.pdf" rel="noopener">Real Decreto 1013/2026, salario mínimo interprofesional para 2027 (BOE)</a>; <a href="https://sede.agenciatributaria.gob.es/Sede/irpf/novedades-impuesto/novedades-normativa-2026/real-decreto-ley-38-2026.html" rel="noopener">Agencia Tributaria, novedades del Real Decreto-ley 38/2026</a>; Real Decreto-ley 46/2026, cotización al Mecanismo de Equidad Intergeneracional en 2027. Revisado en diciembre de 2026.</small></p>
"""},
 {
  "slug": "coeficientes-reductores-jubilacion-anticipada",
  "calc": "jubilacion-anticipada-espana",
  "title": "Coeficientes reductores de la jubilación anticipada (2026-2027)",
  "desc": "Tablas completas de coeficientes reductores de la jubilación anticipada voluntaria (24 meses) e involuntaria (48 meses), con la pensión máxima y ejemplos.",
  "h1": "Coeficientes reductores de la jubilación anticipada: tablas completas",
  "intro": "Los coeficientes reductores de la jubilación anticipada recortan la pensión entre un 2,81 % y un 21 % si te jubilas voluntariamente hasta 24 meses antes, y entre un 0,50 % y un 30 % si es involuntaria, hasta 48 meses antes. El porcentaje depende de los meses de adelanto y de los años cotizados.",
  "body": """
<h2>Cómo se aplican los coeficientes reductores</h2>
<p>La pensión anticipada se calcula en dos pasos. Primero, la que te correspondería a la edad ordinaria: base reguladora por el porcentaje de tus años cotizados. Después se le resta un coeficiente que depende de los meses que adelantas la jubilación y de tu periodo cotizado, en cuatro tramos (menos de 38 años y 6 meses; hasta 41 años y 6 meses; hasta 44 años y 6 meses; y a partir de ahí). El recorte se mide mes a mes desde la reforma de la Ley 21/2021 y es definitivo: no se recupera al cumplir la edad ordinaria.</p>
<p>Los meses se cuentan hasta tu edad ordinaria, que en 2026 es de 66 años y 10 meses (65 con 38 años y 3 meses cotizados) y en 2027 de 67 años (65 con 38 años y 6 meses cotizados).</p>
<h2>Tabla de la jubilación anticipada voluntaria (artículo 208)</h2>
<p>Requisitos: 35 años cotizados y adelanto máximo de 24 meses. La pensión reducida tiene que superar la mínima que te correspondería a los 65 años. Porcentaje de reducción sobre la pensión:</p>
<div class="tblw"><table>
<thead><tr><th>Meses de adelanto</th><th>Menos de 38 años y 6 meses</th><th>De 38 años y 6 meses a menos de 41 y 6</th><th>De 41 años y 6 meses a menos de 44 y 6</th><th>44 años y 6 meses o más</th></tr></thead>
<tbody>
<tr><td>24</td><td>21,00 %</td><td>19,00 %</td><td>17,00 %</td><td>13,00 %</td></tr><tr><td>23</td><td>17,60 %</td><td>16,50 %</td><td>15,00 %</td><td>12,00 %</td></tr><tr><td>22</td><td>14,67 %</td><td>14,00 %</td><td>13,33 %</td><td>11,00 %</td></tr><tr><td>21</td><td>12,57 %</td><td>12,00 %</td><td>11,43 %</td><td>10,00 %</td></tr><tr><td>20</td><td>11,00 %</td><td>10,50 %</td><td>10,00 %</td><td>9,20 %</td></tr><tr><td>19</td><td>9,78 %</td><td>9,33 %</td><td>8,89 %</td><td>8,40 %</td></tr><tr><td>18</td><td>8,80 %</td><td>8,40 %</td><td>8,00 %</td><td>7,60 %</td></tr><tr><td>17</td><td>8,00 %</td><td>7,64 %</td><td>7,27 %</td><td>6,91 %</td></tr><tr><td>16</td><td>7,33 %</td><td>7,00 %</td><td>6,67 %</td><td>6,33 %</td></tr><tr><td>15</td><td>6,77 %</td><td>6,46 %</td><td>6,15 %</td><td>5,85 %</td></tr><tr><td>14</td><td>6,29 %</td><td>6,00 %</td><td>5,71 %</td><td>5,43 %</td></tr><tr><td>13</td><td>5,87 %</td><td>5,60 %</td><td>5,33 %</td><td>5,07 %</td></tr><tr><td>12</td><td>5,50 %</td><td>5,25 %</td><td>5,00 %</td><td>4,75 %</td></tr><tr><td>11</td><td>5,18 %</td><td>4,94 %</td><td>4,71 %</td><td>4,47 %</td></tr><tr><td>10</td><td>4,89 %</td><td>4,67 %</td><td>4,44 %</td><td>4,22 %</td></tr><tr><td>9</td><td>4,63 %</td><td>4,42 %</td><td>4,21 %</td><td>4,00 %</td></tr><tr><td>8</td><td>4,40 %</td><td>4,20 %</td><td>4,00 %</td><td>3,80 %</td></tr><tr><td>7</td><td>4,19 %</td><td>4,00 %</td><td>3,81 %</td><td>3,62 %</td></tr><tr><td>6</td><td>4,00 %</td><td>3,82 %</td><td>3,64 %</td><td>3,45 %</td></tr><tr><td>5</td><td>3,83 %</td><td>3,65 %</td><td>3,48 %</td><td>3,30 %</td></tr><tr><td>4</td><td>3,67 %</td><td>3,50 %</td><td>3,33 %</td><td>3,17 %</td></tr><tr><td>3</td><td>3,52 %</td><td>3,36 %</td><td>3,20 %</td><td>3,04 %</td></tr><tr><td>2</td><td>3,38 %</td><td>3,23 %</td><td>3,08 %</td><td>2,92 %</td></tr><tr><td>1</td><td>3,26 %</td><td>3,11 %</td><td>2,96 %</td><td>2,81 %</td></tr>
</tbody></table></div>
<h2>Tabla de la jubilación anticipada involuntaria (artículo 207)</h2>
<p>Para quien pierde el empleo por despido colectivo u objetivo, cierre o concurso de la empresa y otras causas no imputables al trabajador. Requisitos: 33 años cotizados, seis meses inscrito como demandante de empleo y adelanto máximo de 48 meses. Estos coeficientes también se aplican a la voluntaria si antes has cobrado el subsidio por desempleo al menos tres meses (artículo 208.3).</p>
<div class="tblw"><table>
<thead><tr><th>Meses de adelanto</th><th>Menos de 38 años y 6 meses</th><th>De 38 años y 6 meses a menos de 41 y 6</th><th>De 41 años y 6 meses a menos de 44 y 6</th><th>44 años y 6 meses o más</th></tr></thead>
<tbody>
<tr><td>48</td><td>30,00 %</td><td>28,00 %</td><td>26,00 %</td><td>24,00 %</td></tr><tr><td>47</td><td>29,38 %</td><td>27,42 %</td><td>25,46 %</td><td>23,50 %</td></tr><tr><td>46</td><td>28,75 %</td><td>26,83 %</td><td>24,92 %</td><td>23,00 %</td></tr><tr><td>45</td><td>28,13 %</td><td>26,25 %</td><td>24,38 %</td><td>22,50 %</td></tr><tr><td>44</td><td>27,50 %</td><td>25,67 %</td><td>23,83 %</td><td>22,00 %</td></tr><tr><td>43</td><td>26,88 %</td><td>25,08 %</td><td>23,29 %</td><td>21,50 %</td></tr><tr><td>42</td><td>26,25 %</td><td>24,50 %</td><td>22,75 %</td><td>21,00 %</td></tr><tr><td>41</td><td>25,63 %</td><td>23,92 %</td><td>22,21 %</td><td>20,50 %</td></tr><tr><td>40</td><td>25,00 %</td><td>23,33 %</td><td>21,67 %</td><td>20,00 %</td></tr><tr><td>39</td><td>24,38 %</td><td>22,75 %</td><td>21,13 %</td><td>19,50 %</td></tr><tr><td>38</td><td>23,75 %</td><td>22,17 %</td><td>20,58 %</td><td>19,00 %</td></tr><tr><td>37</td><td>23,13 %</td><td>21,58 %</td><td>20,04 %</td><td>18,50 %</td></tr><tr><td>36</td><td>22,50 %</td><td>21,00 %</td><td>19,50 %</td><td>18,00 %</td></tr><tr><td>35</td><td>21,88 %</td><td>20,42 %</td><td>18,96 %</td><td>17,50 %</td></tr><tr><td>34</td><td>21,25 %</td><td>19,83 %</td><td>18,42 %</td><td>17,00 %</td></tr><tr><td>33</td><td>20,63 %</td><td>19,25 %</td><td>17,88 %</td><td>16,50 %</td></tr><tr><td>32</td><td>20,00 %</td><td>18,67 %</td><td>17,33 %</td><td>16,00 %</td></tr><tr><td>31</td><td>19,38 %</td><td>18,08 %</td><td>16,79 %</td><td>15,50 %</td></tr><tr><td>30</td><td>18,75 %</td><td>17,50 %</td><td>16,25 %</td><td>15,00 %</td></tr><tr><td>29</td><td>18,13 %</td><td>16,92 %</td><td>15,71 %</td><td>14,50 %</td></tr><tr><td>28</td><td>17,50 %</td><td>16,33 %</td><td>15,17 %</td><td>14,00 %</td></tr><tr><td>27</td><td>16,88 %</td><td>15,75 %</td><td>14,63 %</td><td>13,50 %</td></tr><tr><td>26</td><td>16,25 %</td><td>15,17 %</td><td>14,08 %</td><td>13,00 %</td></tr><tr><td>25</td><td>15,63 %</td><td>14,58 %</td><td>13,54 %</td><td>12,50 %</td></tr><tr><td>24</td><td>15,00 %</td><td>14,00 %</td><td>13,00 %</td><td>12,00 %</td></tr><tr><td>23</td><td>14,38 %</td><td>13,42 %</td><td>12,46 %</td><td>11,50 %</td></tr><tr><td>22</td><td>13,75 %</td><td>12,83 %</td><td>11,92 %</td><td>11,00 %</td></tr><tr><td>21</td><td>12,57 %</td><td>12,00 %</td><td>11,38 %</td><td>10,00 %</td></tr><tr><td>20</td><td>11,00 %</td><td>10,50 %</td><td>10,00 %</td><td>9,20 %</td></tr><tr><td>19</td><td>9,78 %</td><td>9,33 %</td><td>8,89 %</td><td>8,40 %</td></tr><tr><td>18</td><td>8,80 %</td><td>8,40 %</td><td>8,00 %</td><td>7,60 %</td></tr><tr><td>17</td><td>8,00 %</td><td>7,64 %</td><td>7,27 %</td><td>6,91 %</td></tr><tr><td>16</td><td>7,33 %</td><td>7,00 %</td><td>6,67 %</td><td>6,33 %</td></tr><tr><td>15</td><td>6,77 %</td><td>6,46 %</td><td>6,15 %</td><td>5,85 %</td></tr><tr><td>14</td><td>6,29 %</td><td>6,00 %</td><td>5,71 %</td><td>5,43 %</td></tr><tr><td>13</td><td>5,87 %</td><td>5,60 %</td><td>5,33 %</td><td>5,07 %</td></tr><tr><td>12</td><td>5,50 %</td><td>5,25 %</td><td>5,00 %</td><td>4,75 %</td></tr><tr><td>11</td><td>5,18 %</td><td>4,94 %</td><td>4,71 %</td><td>4,47 %</td></tr><tr><td>10</td><td>4,89 %</td><td>4,67 %</td><td>4,44 %</td><td>4,22 %</td></tr><tr><td>9</td><td>4,63 %</td><td>4,42 %</td><td>4,21 %</td><td>4,00 %</td></tr><tr><td>8</td><td>4,40 %</td><td>4,20 %</td><td>4,00 %</td><td>3,80 %</td></tr><tr><td>7</td><td>4,19 %</td><td>4,00 %</td><td>3,81 %</td><td>3,62 %</td></tr><tr><td>6</td><td>3,75 %</td><td>3,50 %</td><td>3,25 %</td><td>3,00 %</td></tr><tr><td>5</td><td>3,13 %</td><td>2,92 %</td><td>2,71 %</td><td>2,50 %</td></tr><tr><td>4</td><td>2,50 %</td><td>2,33 %</td><td>2,17 %</td><td>2,00 %</td></tr><tr><td>3</td><td>1,88 %</td><td>1,75 %</td><td>1,63 %</td><td>1,50 %</td></tr><tr><td>2</td><td>1,25 %</td><td>1,17 %</td><td>1,08 %</td><td>1,00 %</td></tr><tr><td>1</td><td>0,63 %</td><td>0,58 %</td><td>0,54 %</td><td>0,50 %</td></tr>
</tbody></table></div>
<p>Entre 7 y 21 meses de adelanto los coeficientes coinciden con los de la voluntaria, salvo en un caso: con 21 meses y el tercer tramo de cotización la tabla del BOE pone un 11,38 %, frente al 11,43 % de la voluntaria. Con menos de 7 meses, o con 22 a 24, los de la involuntaria son más bajos.</p>
<h2>Jubilación anticipada con la pensión máxima</h2>
<p>La pensión máxima es de 3.359,60 € al mes en 2026 y de 3.481 € en 2027. Si tu pensión calculada a la edad ordinaria la supera, el recorte cambia según la modalidad:</p>
<ul>
<li><b>Voluntaria:</b> el coeficiente se aplica sobre la pensión máxima, no sobre tu pensión, y es más bajo que el general. Va subiendo cada año hasta 2033, cuando será igual que el de la tabla voluntaria. Valores de 2026 / 2027 en porcentaje:</li>
</ul>
<div class="tblw"><table>
<thead><tr><th>Meses de adelanto</th><th>Menos de 38 años y 6 meses</th><th>De 38 años y 6 meses a menos de 41 y 6</th><th>De 41 años y 6 meses a menos de 44 y 6</th><th>44 años y 6 meses o más</th></tr></thead>
<tbody>
<tr><td>24</td><td>9,10 / 10,80</td><td>8,50 / 10,00</td><td>7,90 / 9,20</td><td>6,70 / 7,60</td></tr><tr><td>23</td><td>8,08 / 9,44</td><td>7,75 / 9,00</td><td>7,30 / 8,40</td><td>6,40 / 7,20</td></tr><tr><td>22</td><td>7,20 / 8,27</td><td>7,00 / 8,00</td><td>6,80 / 7,73</td><td>6,10 / 6,80</td></tr><tr><td>21</td><td>6,22 / 7,13</td><td>6,05 / 6,90</td><td>5,88 / 6,67</td><td>5,45 / 6,10</td></tr><tr><td>20</td><td>5,75 / 6,50</td><td>5,60 / 6,30</td><td>5,45 / 6,10</td><td>5,21 / 5,78</td></tr><tr><td>19</td><td>5,38 / 6,01</td><td>5,25 / 5,83</td><td>5,12 / 5,66</td><td>4,97 / 5,46</td></tr><tr><td>18</td><td>4,74 / 5,32</td><td>4,62 / 5,16</td><td>4,50 / 5,00</td><td>4,38 / 4,84</td></tr><tr><td>17</td><td>4,50 / 5,00</td><td>4,39 / 4,86</td><td>4,28 / 4,71</td><td>4,17 / 4,56</td></tr><tr><td>16</td><td>4,30 / 4,73</td><td>4,20 / 4,60</td><td>4,10 / 4,47</td><td>4,00 / 4,33</td></tr><tr><td>15</td><td>3,78 / 4,21</td><td>3,69 / 4,08</td><td>3,60 / 3,96</td><td>3,51 / 3,84</td></tr><tr><td>14</td><td>3,64 / 4,02</td><td>3,55 / 3,90</td><td>3,46 / 3,78</td><td>3,38 / 3,67</td></tr><tr><td>13</td><td>3,51 / 3,85</td><td>3,43 / 3,74</td><td>3,35 / 3,63</td><td>3,27 / 3,53</td></tr><tr><td>12</td><td>3,05 / 3,40</td><td>2,98 / 3,30</td><td>2,90 / 3,20</td><td>2,83 / 3,10</td></tr><tr><td>11</td><td>2,95 / 3,27</td><td>2,88 / 3,18</td><td>2,81 / 3,08</td><td>2,74 / 2,99</td></tr><tr><td>10</td><td>2,87 / 3,16</td><td>2,80 / 3,07</td><td>2,73 / 2,98</td><td>2,67 / 2,89</td></tr><tr><td>9</td><td>2,44 / 2,75</td><td>2,38 / 2,67</td><td>2,31 / 2,58</td><td>2,25 / 2,50</td></tr><tr><td>8</td><td>2,37 / 2,66</td><td>2,31 / 2,58</td><td>2,25 / 2,50</td><td>2,19 / 2,42</td></tr><tr><td>7</td><td>2,31 / 2,58</td><td>2,25 / 2,50</td><td>2,19 / 2,42</td><td>2,14 / 2,35</td></tr><tr><td>6</td><td>1,90 / 2,20</td><td>1,85 / 2,13</td><td>1,79 / 2,06</td><td>1,74 / 1,98</td></tr><tr><td>5</td><td>1,85 / 2,13</td><td>1,80 / 2,06</td><td>1,74 / 1,99</td><td>1,69 / 1,92</td></tr><tr><td>4</td><td>1,80 / 2,07</td><td>1,75 / 2,00</td><td>1,70 / 1,93</td><td>1,65 / 1,87</td></tr><tr><td>3</td><td>1,41 / 1,71</td><td>1,36 / 1,64</td><td>1,31 / 1,58</td><td>1,26 / 1,52</td></tr><tr><td>2</td><td>1,36 / 1,65</td><td>1,32 / 1,59</td><td>1,27 / 1,53</td><td>1,23 / 1,47</td></tr><tr><td>1</td><td>1,33 / 1,60</td><td>1,28 / 1,54</td><td>1,24 / 1,48</td><td>1,19 / 1,42</td></tr>
</tbody></table></div>
<ul>
<li><b>Involuntaria y voluntaria tras el subsidio:</b> el coeficiente de la tabla se aplica sobre tu pensión, y el resultado no puede superar la pensión máxima rebajada un 0,50 % por cada trimestre o fracción de adelanto. Con 24 meses (8 trimestres) el tope es la máxima menos un 4 %: 3.225,22 € en 2026 y 3.341,76 € en 2027.</li>
</ul>
<h2>Ejemplo con cifras</h2>
<p>Luis tiene 36 años cotizados y una pensión calculada de 1.800 € al mes a la edad ordinaria. Si se jubila voluntariamente 24 meses antes, le corresponde el 21 %: cobrará 1.422 € al mes, 378 € menos en cada paga y 5.292 € menos al año. Si se jubila igual de pronto porque lo han despedido, el coeficiente es del 15 % y la pensión, de 1.530 €. Con 34 años cotizados y un despido 48 meses antes de su edad ordinaria, el recorte sería del 30 %: 1.260 € al mes.</p>
<p>Marta tiene 40 años cotizados, así que su edad ordinaria es 65 años y puede jubilarse voluntariamente a los 63. Con una pensión de 1.800 € el recorte es del 19 % y cobra 1.458 €; si fuera involuntaria, del 14 %, 1.548 €.</p>
<p>Con la pensión máxima: a Jorge le saldrían 4.000 € a la edad ordinaria y tiene 36 años cotizados. Con 24 meses de adelanto voluntario cobra la máxima menos un 9,10 % en 2026 (3.053,88 €) o menos un 10,80 % en 2027 (3.105,05 €). Si el adelanto fuera involuntario, 4.000 € menos el 15 % serían 3.400 €, pero el tope lo deja en 3.225,22 € en 2026 y en 3.341,76 € en 2027.</p>
<p>Puedes hacer tu cuenta con la <a href="/jubilacion-anticipada-espana/">calculadora de jubilación anticipada</a>, que aplica estas tablas y te dice la edad a la que te jubilas. Si aún no sabes qué pensión te correspondería a la edad ordinaria, calcúlala antes con el <a href="/pension-jubilacion-espana/">simulador de pensión de jubilación</a>.</p>
<h2>Preguntas frecuentes</h2>
<h3>¿Cuánto se pierde por cada mes de jubilación anticipada?</h3>
<p>Depende del mes: los primeros meses pesan poco y los últimos mucho. En la voluntaria, con menos de 38 años y 6 meses cotizados, pasar de 23 a 24 meses de adelanto sube el recorte del 17,60 % al 21 %. En la involuntaria, a partir de 22 meses cada mes suma un 0,625 % en el primer tramo.</p>
<h3>¿Los coeficientes son los mismos para autónomos?</h3>
<p>En la voluntaria, sí. La involuntaria no está abierta a los autónomos, porque exige un cese por causa ajena a la voluntad del trabajador.</p>
<h3>¿El coeficiente se aplica sobre la base reguladora?</h3>
<p>No. Se aplica sobre la pensión ya calculada con el porcentaje de tus años cotizados; en la voluntaria, si esa pensión supera la máxima, se aplica sobre la máxima con el coeficiente reducido del año.</p>
<p><small>Fuentes: <a href="https://boe.es/buscar/pdf/2015/BOE-A-2015-11724-consolidado.pdf" rel="noopener">Ley General de la Seguridad Social, artículos 207, 208 y 210 (BOE, texto consolidado)</a>; <a href="https://boe.es/buscar/pdf/2021/BOE-A-2021-21652-consolidado.pdf" rel="noopener">Ley 21/2021, tablas de coeficientes y disposición transitoria trigésima cuarta (BOE)</a>; Ley 27/2011, calendario de la edad ordinaria (BOE); La Moncloa, pensión máxima de 2026 y de 2027 (Real Decreto-ley 46/2026). Revisado en diciembre de 2026.</small></p>
"""},
 {
  "slug": "iprem-2026",
  "calc": "paro-espana",
  "title": "IPREM 2026: 600 € al mes, 8.400 € al año (tabla y usos)",
  "desc": "El IPREM 2026 es de 600 € al mes, 20 € al día y 8.400 € al año con pagas extra. Tabla de múltiplos, topes del paro que salen de él y qué pasa en 2027.",
  "h1": "IPREM 2026: cuánto es y para qué sirve",
  "intro": "El IPREM 2026 es de 600 € al mes, 20 € al día y 7.200 € al año, o 8.400 € si la norma que lo usa cuenta las pagas extra. Es la misma cifra que en 2023, 2024 y 2025, porque sigue en vigor la que fijó la Ley de Presupuestos de 2023. Para 2027 todavía no hay una cifra nueva publicada.",
  "body": """
<h2>Tabla del IPREM 2026</h2>
<div class="tblw"><table>
<thead><tr><th>Periodo</th><th>IPREM 2026</th></tr></thead>
<tbody>
<tr><td>Diario</td><td>20,00 €</td></tr><tr><td>Mensual</td><td>600,00 €</td></tr><tr><td>Anual (12 pagas)</td><td>7.200,00 €</td></tr><tr><td>Anual (14 pagas)</td><td>8.400,00 €</td></tr>
</tbody></table></div>
<p>¿Cuál de las dos cifras anuales vale? La que diga la ayuda o la norma concreta. Cuando una ley se refería antes al salario mínimo y ahora se remite al IPREM sin aclarar nada, se usa la de 14 pagas, 8.400 €. Si la ley excluye expresamente las pagas extra, la de 7.200 €.</p>
<h2>Múltiplos del IPREM más usados</h2>
<p>Muchas ayudas, becas, la justicia gratuita o el acceso a vivienda protegida ponen el límite de ingresos en "veces el IPREM". Esta tabla te ahorra la cuenta:</p>
<div class="tblw"><table>
<thead><tr><th>Veces el IPREM</th><th>Al mes</th><th>Al año (12 pagas)</th><th>Al año (14 pagas)</th></tr></thead>
<tbody>
<tr><td>0,5</td><td>300</td><td>3.600</td><td>4.200</td></tr><tr><td>1</td><td>600</td><td>7.200</td><td>8.400</td></tr><tr><td>1,5</td><td>900</td><td>10.800</td><td>12.600</td></tr><tr><td>2</td><td>1.200</td><td>14.400</td><td>16.800</td></tr><tr><td>2,5</td><td>1.500</td><td>18.000</td><td>21.000</td></tr><tr><td>3</td><td>1.800</td><td>21.600</td><td>25.200</td></tr><tr><td>4</td><td>2.400</td><td>28.800</td><td>33.600</td></tr><tr><td>5</td><td>3.000</td><td>36.000</td><td>42.000</td></tr>
</tbody></table></div>
<p>Antes de dar por hecho que cumples, mira en las bases de la ayuda si cuentan los ingresos de toda la unidad familiar o solo los tuyos, y si son brutos o netos: cada convocatoria lo define a su manera. Para pasar tus ingresos a veces el IPREM y compararlos con los límites de la justicia gratuita y del bono social, usa la <a href="/iprem-espana/">calculadora IPREM</a>.</p>
<h2>El IPREM y el paro: los topes de 2026</h2>
<p>La prestación contributiva por desempleo tiene un mínimo y un máximo que salen del IPREM incrementado en una sexta parte (700 € al mes), según el artículo 270 de la Ley General de la Seguridad Social:</p>
<div class="tblw"><table>
<thead><tr><th>Situación</th><th>Porcentaje</th><th>Al mes en 2026</th></tr></thead>
<tbody>
<tr><td>Mínimo sin hijos</td><td>80 %</td><td>560 €</td></tr><tr><td>Mínimo con hijos a cargo</td><td>107 %</td><td>749 €</td></tr><tr><td>Máximo sin hijos</td><td>175 %</td><td>1.225 €</td></tr><tr><td>Máximo con un hijo</td><td>200 %</td><td>1.400 €</td></tr><tr><td>Máximo con dos o más hijos</td><td>225 %</td><td>1.575 €</td></tr>
</tbody></table></div>
<p>Ejemplo: con una base media de 1.800 € al mes, el 70 % de los primeros seis meses serían 1.260 €, pero sin hijos el paro se queda en el máximo de 1.225 €. Con una base de 1.000 € no hay tope que aplicar: 700 € los seis primeros meses y 600 € después. Con un hijo a cargo, esa misma persona cobraría el mínimo de 749 €. Calcula tu caso, con la duración y el neto, en la <a href="/paro-espana/">calculadora de paro</a>.</p>
<p>Si trabajabas a tiempo parcial, los topes se reducen en la misma proporción que tu jornada.</p>
<h2>IPREM 2027: qué se sabe</h2>
<p>El IPREM lo fija cada año la Ley de Presupuestos Generales del Estado o, si no hay presupuestos nuevos, una norma con rango de ley. Los presupuestos de 2023 siguen prorrogados y no se ha aprobado otra cifra, así que el IPREM sigue en 600 €. A 22 de diciembre de 2026 no hay ninguna norma publicada que lo cambie para 2027: si no se aprueba, en enero seguirá valiendo 600 € y los topes del paro serán los mismos. Actualizaremos esta página en cuanto el BOE publique una cifra nueva.</p>
<h2>IPREM y salario mínimo no son lo mismo</h2>
<p>El salario mínimo (SMI) es lo menos que puede cobrar un trabajador: 1.221 € al mes en 14 pagas en 2026 y 1.286 € en 2027. El IPREM nació en 2004 precisamente para separar las ayudas públicas del salario mínimo, de modo que subir el sueldo mínimo no encareciera automáticamente todas las prestaciones. Por eso el SMI sube casi todos los años y el IPREM sigue desde 2023 en la misma cifra. Tienes los detalles del sueldo mínimo en la guía del <a href="/guias/smi-2027/">SMI 2027</a>.</p>
<h2>Preguntas frecuentes</h2>
<h3>¿Cuánto es el IPREM mensual en 2026?</h3>
<p>600 € al mes. Es la cifra que usa la mayoría de ayudas cuando hablan del IPREM "mensual".</p>
<h3>¿Cuánto es 1,5 veces el IPREM en 2026?</h3>
<p>900 € al mes, 10.800 € al año en 12 pagas o 12.600 € en 14 pagas.</p>
<h3>¿Cuánto es el IPREM anual con pagas extra?</h3>
<p>8.400 €, es decir, 600 € por 14 pagas.</p>
<h3>¿Ha subido el IPREM en 2026?</h3>
<p>No. Es el mismo que en 2023, 2024 y 2025, porque no se han aprobado unos presupuestos nuevos que lo cambien.</p>
<p><small>Fuentes: <a href="https://www.hacienda.gob.es/DocLeyes/repositorio%20normativa/80884.htm" rel="noopener">Ley 31/2022, de Presupuestos Generales del Estado para 2023, disposición adicional nonagésima (Ministerio de Hacienda)</a>; <a href="https://www.exteriores.gob.es/Consulados/losangeles/en/ServiciosConsulares/Documents/IPREM.pdf" rel="noopener">Ministerio de Asuntos Exteriores, tabla del IPREM</a>; <a href="https://www.hacienda.gob.es/Documentacion/Boletines/2015/47318.pdf" rel="noopener">Ley General de la Seguridad Social, artículo 270 (Ministerio de Hacienda)</a>. Revisado en diciembre de 2026.</small></p>
"""},
 {
  "slug": "ingreso-minimo-vital-2027-cuantias",
  "calc": "ingreso-minimo-vital-espana",
  "title": "Ingreso mínimo vital 2026 y 2027: cuantías por tipo de hogar",
  "desc": "Tabla del ingreso mínimo vital: 733,60 € al mes en 2026 y 837,08 € en 2027 para una persona sola, con todos los tipos de hogar, monoparental y complemento por hijos.",
  "h1": "Ingreso mínimo vital 2026 y 2027: cuánto se cobra",
  "intro": "En 2026 la renta garantizada del ingreso mínimo vital es de 733,60 € al mes para una persona sola. En 2027 sube un 14,1 %, hasta 837,08 €, porque está ligada a la pensión no contributiva, que el Real Decreto-ley 46/2026 fija en 10.045 € al año. Aquí tienes la tabla de los dos años por tipo de hogar y cómo se calcula lo que cobra cada familia.",
  "body": """
<h2>Tabla de cuantías del ingreso mínimo vital</h2>
<p>Renta garantizada mensual según quién vive en casa. Es el máximo que se cobra si el hogar no tuvo ningún ingreso el año anterior; se paga en 12 mensualidades.</p>
<div class="tblw"><table>
<thead><tr><th>Hogar</th><th>2026</th><th>2027</th></tr></thead>
<tbody>
<tr><td>1 adulto solo</td><td>733,60 €</td><td>837,08 €</td></tr>
<tr><td>2 miembros (2 adultos, o 1 adulto y 1 menor)</td><td>953,68 €</td><td>1.088,21 €</td></tr>
<tr><td>3 miembros</td><td>1.173,76 €</td><td>1.339,33 €</td></tr>
<tr><td>4 miembros</td><td>1.393,84 €</td><td>1.590,46 €</td></tr>
<tr><td>5 miembros o más</td><td>1.613,92 €</td><td>1.841,58 €</td></tr>
</tbody></table></div>
<h2>Familias monoparentales</h2>
<p>Un adulto que vive solo con menores a su cargo suma un complemento del 22 % de la cuantía individual: 161,39 € al mes en 2026 y 184,16 € en 2027.</p>
<div class="tblw"><table>
<thead><tr><th>Hogar monoparental</th><th>2026</th><th>2027</th></tr></thead>
<tbody>
<tr><td>1 adulto y 1 menor</td><td>1.115,07 €</td><td>1.272,37 €</td></tr>
<tr><td>1 adulto y 2 menores</td><td>1.335,15 €</td><td>1.523,49 €</td></tr>
<tr><td>1 adulto y 3 menores</td><td>1.555,23 €</td><td>1.774,62 €</td></tr>
<tr><td>1 adulto y 4 menores o más</td><td>1.775,31 €</td><td>2.025,74 €</td></tr>
</tbody></table></div>
<p>Si en el hogar vive alguien con una discapacidad reconocida del 65 % o más, se añade también un 22 % de la cuantía individual: los mismos 161,39 € en 2026 y 184,16 € en 2027.</p>
<h2>Cómo se calcula lo que cobras</h2>
<p>El IMV no es una cantidad fija: es la diferencia entre la renta garantizada de tu hogar y lo que ingresó el hogar el año anterior, en media mensual. Por eso una persona sola que tuvo 3.000 € de ingresos en el año (250 € al mes) cobraría en 2027 unos 837,08 − 250 = 587,08 € al mes. Si la diferencia sale por debajo de 10 € al mes, no se paga. Parte de los ingresos del trabajo no se cuenta, para que trabajar no haga perder la ayuda (Real Decreto 789/2022), así que la cifra real puede ser algo mayor.</p>
<p>Las cuentas son: cuantía individual × 1 para una persona, × 1,3 para dos, × 1,6 para tres, × 1,9 para cuatro y × 2,2 para cinco o más, porque cada miembro a partir del segundo suma un 30 % con un tope del 220 % (artículo 13 de la Ley 19/2021). Con tu hogar y tus ingresos lo calcula el <a href="/ingreso-minimo-vital-espana/">simulador del ingreso mínimo vital</a>.</p>
<h2>El complemento de ayuda para la infancia</h2>
<p>Además, cada menor da derecho a un complemento mensual según su edad el 1 de enero: 115 € si tiene menos de 3 años, 80,50 € de 3 a 5 años y 57,50 € de 6 a 17 en 2026. Tiene sus propios límites de ingresos y patrimonio, más altos que los del IMV, así que lo cobran también familias que no llegan a cobrar la renta garantizada. El Real Decreto-ley 46/2026 no recoge cifras nuevas del complemento para 2027.</p>
<h2>Por qué sube tanto en 2027</h2>
<p>La ley fija la renta garantizada de una persona en la doceava parte de la pensión no contributiva anual. El Real Decreto-ley 46/2026, publicado en el BOE el 16 de diciembre de 2026, sube la pensión no contributiva de jubilación e invalidez a 10.045 € al año, así que la renta garantizada pasa de 8.803,20 € a 10.045 € al año. La subida se aplica en la nómina de enero de 2027 sin pedirla.</p>
<h2>Preguntas frecuentes</h2>
<h3>¿Cuánto cobra una persona sola de ingreso mínimo vital en 2027?</h3>
<p>Como máximo 837,08 € al mes, si no tuvo ingresos el año anterior. En 2026 son 733,60 €.</p>
<h3>¿Cuánto cobra una familia con dos hijos?</h3>
<p>Dos adultos y dos menores son cuatro miembros: hasta 1.590,46 € al mes en 2027 (1.393,84 € en 2026), menos los ingresos del hogar, más el complemento por cada hijo.</p>
<h3>¿El ingreso mínimo vital tiene pagas extra?</h3>
<p>No. Se cobra en 12 mensualidades; la cuantía anual es la mensual por 12.</p>
<h3>¿Hay que pedir la subida de 2027?</h3>
<p>No. La Seguridad Social revisa la cuantía cada 1 de enero con los ingresos del año anterior.</p>
<p><small>Fuentes: <a href="https://www.seg-social.es/wps/portal/wss/internet/Trabajadores/PrestacionesPensionesTrabajadores/65850d68-8d06-4645-bde7-05374ee42ac7" rel="noopener">Seguridad Social, cuantías del ingreso mínimo vital en 2026</a>; <a href="https://www.boe.es/buscar/act.php?id=BOE-A-2021-21007" rel="noopener">Ley 19/2021, artículo 13 (BOE)</a>; <a href="https://boe.es/buscar/pdf/2026/BOE-A-2026-26373-consolidado.pdf" rel="noopener">Real Decreto-ley 46/2026, artículo 2.5 (BOE)</a>; <a href="https://www.boe.es/buscar/pdf/2022/BOE-A-2022-15764-consolidado.pdf" rel="noopener">Real Decreto 789/2022 (BOE)</a>.</small></p>
"""},
 {
  "slug": "semanas-cotizadas-para-pensionarse-por-ano",
  "calc": "semanas-cotizadas-imss-mexico",
  "title": "Semanas cotizadas para pensionarse por año (Ley 97 y Ley 73)",
  "desc": "Tabla oficial de semanas cotizadas para pensionarse en el IMSS de 2021 a 2031: 875 en 2026, 900 en 2027 y 1000 desde 2031 con la Ley 97; 500 con la Ley 73.",
  "h1": "Semanas cotizadas para pensionarse por año (Ley 97 y Ley 73)",
  "intro": "En 2027 necesitas 900 semanas cotizadas en el IMSS para pensionarte con la Ley 97, 25 más que las 875 de 2026; el mínimo sube 25 cada año hasta llegar a 1000 semanas en 2031 y se queda ahí. Con la Ley 73, la de quienes cotizaron antes del 1 de julio de 1997, siguen bastando 500 semanas. Lo que cuenta es el año en que pides la pensión, no el año en que empezaste a trabajar.",
  "body": """
<h2>Tabla de semanas cotizadas por año, 2021 a 2031</h2>
<p>Es la escala del cuarto transitorio de la reforma de la Ley del Seguro Social publicada en el Diario Oficial de la Federación el 16 de diciembre de 2020: 750 semanas al entrar en vigor, el 1 de enero de 2021, y 25 más cada año hasta llegar en 2031 a las 1000 que fijan los artículos 154 y 162. La tercera columna es el tiempo cotizado equivalente, con 52,18 semanas por año:</p>
<div class="tblw"><table>
<thead><tr><th>Año en que pides la pensión</th><th>Semanas, Ley 97</th><th>Equivale a años cotizados</th><th>Semanas, Ley 73</th></tr></thead>
<tbody>
<tr><td>2021</td><td>750</td><td>14,4</td><td>500</td></tr><tr><td>2022</td><td>775</td><td>14,9</td><td>500</td></tr><tr><td>2023</td><td>800</td><td>15,3</td><td>500</td></tr><tr><td>2024</td><td>825</td><td>15,8</td><td>500</td></tr><tr><td>2025</td><td>850</td><td>16,3</td><td>500</td></tr><tr><td>2026</td><td>875</td><td>16,8</td><td>500</td></tr><tr><td>2027</td><td>900</td><td>17,2</td><td>500</td></tr><tr><td>2028</td><td>925</td><td>17,7</td><td>500</td></tr><tr><td>2029</td><td>950</td><td>18,2</td><td>500</td></tr><tr><td>2030</td><td>975</td><td>18,7</td><td>500</td></tr><tr><td>2031</td><td>1.000</td><td>19,2</td><td>500</td></tr>
</tbody></table></div>
<p>Desde 2032 el mínimo de la Ley 97 sigue en 1000 semanas, unos 19 años y 2 meses de trabajo con alta. La misma escala se usa durante la transición para la pensión garantizada del artículo 170, la que el Estado completa cuando el saldo de la Afore no alcanza para una pensión.</p>
<h2>¿Eres de la Ley 97 o de la Ley 73?</h2>
<ul>
<li><b>Ley 73:</b> si cotizaste alguna vez en el IMSS antes del 1 de julio de 1997, aunque fuera poco tiempo. Te bastan 500 semanas y, al pensionarte, puedes elegir entre la Ley 73 y la Ley 97.</li>
<li><b>Ley 97:</b> si tu primera alta es del 1 de julio de 1997 en adelante. Te pensionas con el saldo de tu cuenta individual de la Afore y te aplica la tabla de arriba.</li>
</ul>
<p>En los dos regímenes la pensión de cesantía en edad avanzada se puede pedir desde los 60 años, si no tienes un trabajo remunerado, y la de vejez desde los 65.</p>
<h2>Por qué importa el año en que te pensionas</h2>
<p>El mínimo no se congela el año en que empiezas a cotizar ni cuando cumples 60: se mira el del año en que pides la pensión. Mientras dure la transición, cada año que esperas el requisito sube 25 semanas, pero tú sumas unas 52 si sigues trabajando todo el año, así que te acercas 27 semanas por año. Si cotizas menos de 25 semanas al año, el mínimo se aleja hasta 2031.</p>
<p>Ejemplo: con 800 semanas en enero de 2027 te faltan 100. Trabajando todo el año, en 2028 tendrías 852 frente a 925, en 2029, 904 frente a 950, en 2030, 956 frente a 975, y en 2031, 1008 frente a 1000: es el primer año en que cumples. Es el caso que resuelve con tus datos la <a href="/semanas-cotizadas-imss-mexico/">calculadora de semanas cotizadas IMSS</a>, que además convierte tus años y meses trabajados en semanas.</p>
<h2>Cómo se cuentan las semanas</h2>
<p>El IMSS suma los días cotizados y los divide entre siete; si el sobrante es de más de tres días, cuenta como otra semana. Un año entero con alta son 52 semanas y uno o dos días: 10 años seguidos dan 522 semanas y 20 años, 1044. La cifra que vale es la de tu constancia de semanas cotizadas, que el IMSS da gratis en línea con tu CURP, tu número de seguridad social y un correo electrónico.</p>
<h2>Si a los 60 años no te alcanzan</h2>
<ul>
<li><b>Ley 97:</b> puedes retirar en una sola exhibición el saldo de tu cuenta individual o seguir cotizando hasta completar las semanas. Con al menos 750 semanas conservas la atención médica del IMSS (artículos 154 y 162).</li>
<li><b>Ley 73:</b> no hay pensión hasta juntar 500 semanas. Si te diste de baja hace menos de 5 años puedes volver a cotizar por tu cuenta en la <a href="/modalidad-40-mexico/">modalidad 40</a>.</li>
<li><b>Semanas antiguas:</b> no caducan. Si vuelves a cotizar tras menos de tres años sin hacerlo, se te reconocen todas; de tres a seis años, al sumar 26 semanas nuevas, y con más de seis, al sumar 52 (artículo 151).</li>
</ul>
<h2>Preguntas frecuentes</h2>
<h3>¿Cuántas semanas necesito para pensionarme en 2026?</h3>
<p>875 con la Ley 97 y 500 con la Ley 73.</p>
<h3>¿Cuántas semanas pedirá el IMSS en 2028?</h3>
<p>925 con la Ley 97: 25 más que en 2027. En 2029 serán 950, en 2030, 975, y desde 2031, 1000.</p>
<h3>¿La reforma de 2020 cambió las semanas de la Ley 73?</h3>
<p>No. La escala de 750 a 1000 semanas es para la Ley 97. La Ley 73 sigue pidiendo 500 semanas, y con ellas la pensión se calcula con tu salario promedio de las últimas 250 semanas en la <a href="/pension-imss-ley-73-mexico/">calculadora de pensión IMSS Ley 73</a>.</p>
<h3>¿Antes de la reforma cuántas semanas pedía la Ley 97?</h3>
<p>1250 semanas. La reforma las bajó a 750 en 2021 y las sube poco a poco hasta 1000 en 2031.</p>
<p>Para ver cuánto tendrás en tu cuenta al retirarte, usa la <a href="/calculadora-afore-mexico/">calculadora de Afore</a>.</p>
<p><small>Fuentes: <a href="https://www.diputados.gob.mx/LeyesBiblio/ref/lss/LSS_ref25_16dic20.pdf" rel="noopener">Reforma de la Ley del Seguro Social del 16/12/2020, cuarto transitorio (Cámara de Diputados)</a>; <a href="https://dof.gob.mx/nota_detalle_popup.php?codigo=5607729" rel="noopener">Decreto de reforma de la Ley del Seguro Social y de la Ley del SAR (DOF 16/12/2020)</a>; <a href="https://www.imss.gob.mx/sites/all/statics/pdf/leyes/LSS.pdf" rel="noopener">Ley del Seguro Social vigente, artículos 151, 154, 162 y 170 (IMSS)</a>; <a href="https://www.consar.gob.mx/gobmx/aplicativo/calculadora/imss/PDF/Metodolog%C3%ADa_Calculadora_de_Retiro.pdf" rel="noopener">CONSAR, metodología de la calculadora de retiro: 875 semanas en 2026</a>; <a href="https://www.imss.gob.mx/sites/all/statics/pdf/informes/20252026/15-anexos.pdf" rel="noopener">IMSS, Informe al Ejecutivo Federal 2025-2026, anexos</a>; <a href="https://www.imss.gob.mx/pensiones/preguntas-frecuentes/como-se-calculan-las-semanas-cotizadas" rel="noopener">IMSS, cómo se calculan las semanas cotizadas</a>; <a href="https://www.imss.gob.mx/node/1217" rel="noopener">IMSS, requisitos de la pensión Ley 73</a>; <a href="https://www.imss.gob.mx/tramites/imss02025a" rel="noopener">IMSS, constancia de semanas cotizadas</a>. Revisado en diciembre de 2026.</small></p>
"""},
 {
  "slug": "gastos-hipoteca-quien-paga",
  "calc": "cuanta-hipoteca",
  "title": "Gastos de hipoteca: quién paga qué al firmar (banco o cliente)",
  "desc": "Gastos de hipoteca desde la Ley 5/2019: el cliente paga la tasación y sus copias; el banco, notaría, registro, gestoría y AJD. Tabla, hipotecas antiguas y qué reclamar.",
  "h1": "Gastos de hipoteca: quién paga cada uno",
  "intro": "Desde el 16 de junio de 2019, con la Ley 5/2019 de crédito inmobiliario, el cliente solo paga la tasación de la vivienda y las copias de la escritura que pida; la notaría de la escritura de hipoteca, el registro, la gestoría y el impuesto de actos jurídicos documentados (AJD) los paga el banco. Aquí tienes la tabla completa, lo que cambia en las hipotecas firmadas antes y los gastos de la compraventa, que no entran en ese reparto.",
  "body": """
<h2>Tabla: quién paga cada gasto de la hipoteca</h2>
<div class="tblw"><table>
<thead><tr><th>Gasto</th><th>Hipotecas firmadas desde el 16/06/2019</th><th>Hipotecas anteriores (criterio del Tribunal Supremo)</th></tr></thead>
<tbody>
<tr><td>Tasación de la vivienda</td><td>Cliente</td><td>Banco</td></tr>
<tr><td>Notaría (escritura de hipoteca)</td><td>Banco</td><td>Mitad cada uno</td></tr>
<tr><td>Copias de la escritura</td><td>Quien las pide (el cliente, si las solicita)</td><td>Mitad cada uno</td></tr>
<tr><td>Registro de la Propiedad (inscripción de la hipoteca)</td><td>Banco</td><td>Banco</td></tr>
<tr><td>Gestoría</td><td>Banco</td><td>Banco</td></tr>
<tr><td>Impuesto de actos jurídicos documentados (AJD)</td><td>Banco (desde el 10/11/2018)</td><td>Cliente</td></tr>
<tr><td>Comisión de apertura</td><td>Cliente, si está pactada (se cobra una sola vez)</td><td>Cliente, si estaba pactada</td></tr>
</tbody></table></div>
<p>La columna de las hipotecas nuevas es la que recoge el Banco de España a partir de la Ley 5/2019. La del AJD cambió antes: el Real Decreto-ley 17/2018 convirtió al prestamista en el sujeto pasivo del impuesto en las escrituras de préstamo con garantía hipotecaria firmadas desde el 10 de noviembre de 2018. La de las hipotecas antiguas resume la doctrina del Tribunal Supremo para las cláusulas que cargaban todos los gastos al cliente.</p>
<h2>Qué paga el cliente en una hipoteca nueva</h2>
<p>Solo dos cosas, además de la comisión de apertura si el contrato la tiene: la tasación de la vivienda, que el banco necesita para conceder la hipoteca, y las copias de la escritura que pidas para ti. Todo lo demás de la formalización del préstamo es del banco, y una cláusula que diga lo contrario no se puede aplicar.</p>
<p>Ojo a lo que no es un gasto de formalización: los seguros o productos vinculados que contrates para conseguir un tipo más bajo (seguro de hogar, de vida, domiciliar la nómina) los pagas tú, porque son contratos aparte. Antes de firmar, la Ficha Europea de Información Normalizada (FEIN) y la Ficha de Advertencias Estandarizadas (FiAE) deben detallarte todos los gastos y quién los asume, y el notario te explica el contrato antes de firmar.</p>
<h2>Los gastos de la compraventa no entran en este reparto</h2>
<p>La Ley 5/2019 se refiere únicamente a los gastos de formalización del préstamo hipotecario. Si a la vez compras la vivienda, los gastos de la compraventa son otros y los paga el comprador, salvo que se pacte otra cosa con el vendedor: el impuesto de transmisiones patrimoniales si la vivienda es usada (o el IVA y el AJD de la compraventa si es nueva), la notaría de la escritura de compraventa y su inscripción en el registro. Son los que más pesan, y el impuesto cambia según la comunidad autónoma: conviene tenerlos ahorrados aparte de la entrada.</p>
<p>Para saber qué precio de vivienda encaja con tu sueldo y tus ahorros, contando la entrada y esos gastos, usa la <a href="/cuanta-hipoteca/">calculadora de cuánta hipoteca me dan</a>; para la cuota mes a mes, el <a href="/prestamo/">simulador de hipoteca y préstamos</a>.</p>
<h2>Hipotecas firmadas antes de 2019: qué se puede reclamar</h2>
<p>Si tu escritura anterior al 16 de junio de 2019 tiene una cláusula que carga todos los gastos al cliente, esa cláusula se puede declarar abusiva. Según el criterio del Tribunal Supremo que recoge el Banco de España, el banco tendría que devolverte la tasación, el registro y la gestoría, y la mitad de la notaría; el AJD de esas hipotecas, en cambio, correspondía al cliente. Si una cláusula es abusiva o no lo decide un juez, no el Banco de España: el primer paso es reclamar por escrito al servicio de atención al cliente de la entidad, y si no te responde en el plazo o no estás de acuerdo, puedes acudir al Servicio de Reclamaciones del Banco de España.</p>
<h2>Preguntas frecuentes</h2>
<h3>¿Quién paga la tasación de la hipoteca?</h3>
<p>El cliente, en las hipotecas firmadas desde el 16 de junio de 2019. En las anteriores, según el criterio del Tribunal Supremo, correspondía al banco.</p>
<h3>¿Quién paga la notaría de la hipoteca?</h3>
<p>El banco paga la escritura de hipoteca; tú solo pagas las copias que pidas. La notaría de la compraventa, si compras a la vez, es aparte y la paga normalmente el comprador.</p>
<h3>¿Quién paga el impuesto de actos jurídicos documentados de la hipoteca?</h3>
<p>El banco, desde el 10 de noviembre de 2018 (Real Decreto-ley 17/2018). El AJD de la escritura de compraventa de una vivienda nueva lo sigue pagando el comprador.</p>
<h3>¿Los gastos de hipoteca son los mismos que los gastos de compra de una vivienda?</h3>
<p>No. Los gastos de hipoteca son los de formalizar el préstamo y casi todos los paga el banco; los de compra (impuestos, notaría y registro de la compraventa) los paga el comprador y son mucho mayores.</p>
<p><small>Fuentes: <a href="https://www.boe.es/buscar/act.php?id=BOE-A-2019-3814" rel="noopener">Ley 5/2019, de 15 de marzo, reguladora de los contratos de crédito inmobiliario, artículo 14 (BOE)</a>; <a href="https://clientebancario.bde.es/pcb/es/blog/que-gastos-te-toca-pagar-cuando-contratas-una-hipoteca-.html" rel="noopener">Banco de España, ¿qué gastos te toca pagar cuando contratas una hipoteca?</a>; <a href="https://clientebancario.bde.es/pcb/es/menu-horizontal/productosservici/financiacion/hipotecas/guia-textual/primerospasoscon/Gastos_asociados_a_la_hipoteca.html" rel="noopener">Banco de España, gastos asociados a la hipoteca</a>; Real Decreto-ley 17/2018, de 8 de noviembre (BOE). Revisado en diciembre de 2026.</small></p>
"""},
 {
  "slug": "jornada-laboral-2027-mexico-46-horas",
  "calc": "horas-extra-mexico",
  "title": "Jornada laboral 2027 en México: 46 horas y calendario hasta 40",
  "desc": "Desde el 1 de enero de 2027 la jornada máxima en México baja a 46 horas semanales sin bajar el sueldo. Calendario hasta las 40 horas, horas extra y ejemplos.",
  "h1": "Jornada laboral 2027 en México: de 48 a 46 horas a la semana",
  "intro": "Desde el 1 de enero de 2027 la jornada laboral máxima en México es de 46 horas a la semana, dos menos que en 2026, y el sueldo no puede bajar por ello. Es el segundo paso de la reforma de las 40 horas, que se completa en 2030.",
  "body": """
<h2>Calendario de la reducción de la jornada</h2>
<p>La reforma del artículo 123 de la Constitución (DOF del 3 de marzo de 2026) fijó la jornada de 40 horas semanales, y la reforma de la Ley Federal del Trabajo publicada el 1 de mayo de 2026 la aplica de forma gradual, siempre a partir del 1 de enero de cada año:</p>
<div class="tblw"><table>
<thead><tr><th>Año</th><th>Jornada máxima semanal</th><th>Horas extra permitidas a la semana</th></tr></thead>
<tbody>
<tr><td>2026</td><td>48 horas</td><td>9</td></tr>
<tr><td>2027</td><td>46 horas</td><td>9</td></tr>
<tr><td>2028</td><td>44 horas</td><td>10</td></tr>
<tr><td>2029</td><td>42 horas</td><td>11</td></tr>
<tr><td>2030</td><td>40 horas</td><td>12</td></tr>
</tbody></table></div>
<p>La jornada diaria máxima no cambia: 8 horas la diurna, 7 la nocturna y 7 y media la mixta (artículo 61). Lo que baja es el total de la semana, así que en 2027 una semana de seis días de 8 horas ya no cabe dentro de la jornada ordinaria: o se reparten las 46 horas de otra forma, o las 2 horas que sobran se pagan como extra.</p>
<h2>Qué cambia en tu sueldo</h2>
<p>Nada a la baja: el transitorio cuarto de la reforma constitucional prohíbe que la reducción de la jornada implique una disminución del sueldo. Si ganas lo mismo por menos horas, tu hora vale más:</p>
<div class="tblw"><table>
<thead><tr><th>Sueldo semanal</th><th>Por hora con 48 h (2026)</th><th>Con 46 h (2027)</th><th>Con 40 h (2030)</th></tr></thead>
<tbody>
<tr><td>2.436,84 (salario mínimo 2027, 7 días)</td><td>50,77</td><td>52,97</td><td>60,92</td></tr>
<tr><td>3.500 (500 diarios)</td><td>72,92</td><td>76,09</td><td>87,50</td></tr>
<tr><td>7.000 (1.000 diarios)</td><td>145,83</td><td>152,17</td><td>175,00</td></tr>
</tbody></table></div>
<p>Las cuentas se hacen con el sueldo de los 7 días de la semana, porque el día de descanso se paga (artículo 69). Para pasar tu sueldo mensual o quincenal a diario y a hora, usa la <a href="/salario-diario-mexico/">calculadora de salario diario</a>.</p>
<h2>Horas extra con la jornada de 46 horas</h2>
<p>Lo que trabajes por encima de la jornada pactada, dentro de los límites de la ley, se paga con un 100 % más (hora doble). En 2027 se pueden trabajar hasta 9 horas extra a la semana; lo que pase de lo permitido se paga con un 200 % más (hora triple). La jornada ordinaria más las extras no puede pasar de 12 horas en un día. Ejemplo: con una hora de 76,09 pesos y una semana de 48 horas en 2027, las 2 horas que pasan de 46 son extra y se pagan a 152,17 cada una: 304,35 pesos más por semana. Calcula tu caso con la <a href="/horas-extra-mexico/">calculadora de horas extra</a>.</p>
<h2>Registro electrónico de la jornada desde 2027</h2>
<p>La misma reforma obliga al patrón a llevar un registro electrónico de la hora de entrada y de salida de cada trabajador (artículo 132, fracción XXXIV) a partir del 1 de enero de 2027. Sirve para comprobar las horas extra: guarda tus propios registros si trabajas más de la jornada.</p>
<h2>Preguntas frecuentes</h2>
<h3>¿Cuándo entra en vigor la jornada de 40 horas?</h3>
<p>El 1 de enero de 2030. Antes hay cuatro escalones: 48 horas en 2026, 46 en 2027, 44 en 2028 y 42 en 2029.</p>
<h3>¿Me pueden bajar el sueldo por trabajar menos horas?</h3>
<p>No. La Constitución dice que la reducción de la jornada no puede implicar una disminución de sueldos ni de prestaciones.</p>
<h3>¿Cuántos días de descanso tengo con la nueva jornada?</h3>
<p>Al menos un día de descanso pagado por cada seis de trabajo, igual que antes. La reforma reduce las horas de la semana, no garantiza todavía dos días de descanso.</p>
<h3>¿La jornada de 46 horas incluye la hora de comida?</h3>
<p>Si durante el descanso no puedes salir del lugar de trabajo, ese tiempo cuenta como trabajado (artículo 64). Si sales libremente, no cuenta.</p>
<p><small>Fuentes: <a href="https://dof.gob.mx/nota_detalle_popup.php?codigo=5781417" rel="noopener">Decreto de reforma del artículo 123 constitucional, jornada de 40 horas (DOF 03/03/2026)</a>; <a href="https://sidof.segob.gob.mx/notas/docFuente/5786537" rel="noopener">Decreto de reforma de la Ley Federal del Trabajo en materia de reducción de la jornada laboral (DOF 01/05/2026)</a>; <a href="https://sidof.segob.gob.mx/notas/docFuente/5808309" rel="noopener">Salarios mínimos 2027, CONASAMI (DOF 21/12/2026)</a>.</small></p>
"""},
 {
  "slug": "calendario-laboral-2027",
  "calc": "contador-de-dias",
  "title": "Calendario laboral 2027: festivos por comunidad y puentes",
  "desc": "Calendario laboral 2027 del BOE: festivos nacionales y de cada comunidad, días laborables, puentes, el 15 de agosto en domingo y cómo se paga un festivo.",
  "h1": "Calendario laboral 2027: festivos, puentes y días laborables por comunidad",
  "intro": "En 2027 hay 9 fiestas nacionales comunes a toda España, pero solo 7 caen entre semana: el 1 de mayo y el 25 de diciembre son sábado, y la Asunción (15 de agosto) cae en domingo. Con las fiestas de cada comunidad, el calendario laboral 2027 tiene 12 festivos autonómicos y nacionales más 2 locales, y deja 249 o 250 días laborables de lunes a viernes.",
  "body": """
<h2>Las 9 fiestas nacionales comunes de 2027</h2>
<p>Son festivo en todas las comunidades autónomas y en Ceuta y Melilla, según la Resolución de 8 de octubre de 2026 de la Dirección General de Trabajo (BOE del 13 de octubre):</p>
<div class="tblw"><table>
<thead><tr><th>Fecha</th><th>Día</th><th>Fiesta</th></tr></thead>
<tbody>
<tr><td>1 de enero</td><td>viernes</td><td>Año Nuevo</td></tr>
<tr><td>6 de enero</td><td>miércoles</td><td>Epifanía del Señor</td></tr>
<tr><td>26 de marzo</td><td>viernes</td><td>Viernes Santo</td></tr>
<tr><td>1 de mayo</td><td>sábado</td><td>Fiesta del Trabajo</td></tr>
<tr><td>12 de octubre</td><td>martes</td><td>Fiesta Nacional de España</td></tr>
<tr><td>1 de noviembre</td><td>lunes</td><td>Todos los Santos</td></tr>
<tr><td>6 de diciembre</td><td>lunes</td><td>Día de la Constitución Española</td></tr>
<tr><td>8 de diciembre</td><td>miércoles</td><td>Inmaculada Concepción</td></tr>
<tr><td>25 de diciembre</td><td>sábado</td><td>Natividad del Señor</td></tr>
</tbody></table></div>
<p>La Asunción de la Virgen también es fiesta nacional, pero el 15 de agosto de 2027 es domingo: unas comunidades pasan el descanso al lunes 16 y otras lo cambian por una fiesta propia (lo verás en la tabla siguiente). El Jueves Santo, 25 de marzo, es festivo en todas salvo Cataluña y la Comunitat Valenciana.</p>
<h2>Festivos de 2027 por comunidad autónoma y días laborables</h2>
<p>Además de las 9 comunes, cada comunidad tiene estas fiestas. Los días laborables son los de lunes a viernes que quedan después de restar los festivos que caen entre semana: 2027 tiene 365 días, 52 sábados y 52 domingos, así que parte de 261. Las dos últimas columnas no incluyen las fiestas locales de tu municipio; la última supone que las dos caen entre semana.</p>
<div class="tblw"><table>
<thead><tr><th>Comunidad</th><th>Jueves Santo (25 mar)</th><th>Otras fiestas de la comunidad</th><th>Festivos de lunes a viernes</th><th>Días laborables sin fiestas locales</th><th>Con las 2 locales</th></tr></thead>
<tbody>
<tr><td>Andalucía</td><td>Sí</td><td>lun 1 mar: Día de Andalucía (trasladado del domingo 28); lun 16 ago: descanso de la Asunción</td><td>10</td><td>251</td><td>249</td></tr>
<tr><td>Aragón</td><td>Sí</td><td>vie 23 abr: San Jorge, Día de Aragón; lun 16 ago: descanso de la Asunción</td><td>10</td><td>251</td><td>249</td></tr>
<tr><td>Asturias</td><td>Sí</td><td>lun 16 ago: descanso de la Asunción; mié 8 sep: Día de Asturias</td><td>10</td><td>251</td><td>249</td></tr>
<tr><td>Illes Balears</td><td>Sí</td><td>lun 1 mar: Día de las Illes Balears; lun 29 mar: Lunes de Pascua</td><td>10</td><td>251</td><td>249</td></tr>
<tr><td>Canarias</td><td>Sí</td><td>lun 16 ago: descanso de la Asunción; más la fiesta de cada isla (ver abajo)</td><td>10</td><td>251</td><td>249</td></tr>
<tr><td>Cantabria</td><td>Sí</td><td>mié 28 jul: Día de las Instituciones de Cantabria; mié 15 sep: La Bien Aparecida</td><td>10</td><td>251</td><td>249</td></tr>
<tr><td>Castilla-La Mancha</td><td>Sí</td><td>jue 27 may: Corpus Christi; lun 31 may: Día de Castilla-La Mancha</td><td>10</td><td>251</td><td>249</td></tr>
<tr><td>Castilla y León</td><td>Sí</td><td>vie 23 abr: Fiesta de Castilla y León; lun 16 ago: descanso de la Asunción</td><td>10</td><td>251</td><td>249</td></tr>
<tr><td>Cataluña</td><td>No</td><td>lun 29 mar: Lunes de Pascua (en Arán, jue 17 jun); jue 24 jun: Sant Joan; sáb 11 sep: Diada Nacional de Cataluña</td><td>9</td><td>252</td><td>250</td></tr>
<tr><td>Comunitat Valenciana</td><td>No</td><td>vie 19 mar: San José; lun 29 mar: Lunes de Pascua; sáb 9 oct: Día de la Comunitat Valenciana</td><td>9</td><td>252</td><td>250</td></tr>
<tr><td>Extremadura</td><td>Sí</td><td>mié 8 sep: Día de Extremadura; lun 11 oct: descanso de la Asunción</td><td>10</td><td>251</td><td>249</td></tr>
<tr><td>Galicia</td><td>Sí</td><td>vie 19 mar: San José; lun 17 may: Día de las Letras Gallegas</td><td>10</td><td>251</td><td>249</td></tr>
<tr><td>Comunidad de Madrid</td><td>Sí</td><td>vie 19 mar: San José; lun 16 ago: descanso de la Asunción</td><td>10</td><td>251</td><td>249</td></tr>
<tr><td>Región de Murcia</td><td>Sí</td><td>vie 19 mar: San José; mié 9 jun: Día de la Región de Murcia</td><td>10</td><td>251</td><td>249</td></tr>
<tr><td>Navarra</td><td>Sí</td><td>vie 19 mar: San José; lun 29 mar: Lunes de Pascua</td><td>10</td><td>251</td><td>249</td></tr>
<tr><td>País Vasco</td><td>Sí</td><td>lun 29 mar: Lunes de Pascua; jue 7 oct: Aniversario del primer Gobierno Vasco</td><td>10</td><td>251</td><td>249</td></tr>
<tr><td>La Rioja</td><td>Sí</td><td>lun 29 mar: Lunes de Pascua; mié 9 jun: Día de La Rioja</td><td>10</td><td>251</td><td>249</td></tr>
<tr><td>Ceuta</td><td>Sí</td><td>lun 17 may: Fiesta del Sacrificio (Eid al-Adha); jue 5 ago: Nuestra Señora de África</td><td>10</td><td>251</td><td>249</td></tr>
<tr><td>Melilla</td><td>Sí</td><td>mié 10 mar: Fiesta del Eid Fitr; lun 17 may: Fiesta del Sacrificio (Eid al-Adha)</td><td>10</td><td>251</td><td>249</td></tr>
</tbody></table></div>
<p>Cataluña y la Comunitat Valenciana tienen un día laborable más porque una de sus fiestas propias cae en sábado. Si una de tus fiestas locales cae en fin de semana, súmale un día a la última columna. Las fechas de la tabla coinciden con los decretos y resoluciones que cada comunidad publicó en su boletín oficial; si alguna cambia su calendario después, lo actualizaremos aquí.</p>
<h3>Canarias: la fiesta de cada isla</h3>
<p>El Decreto 115/2026 añade una fiesta propia en cada isla, que completa los 12 festivos: Tenerife, martes 2 de febrero (Virgen de la Candelaria); La Palma, jueves 5 de agosto (Nuestra Señora de las Nieves); Gran Canaria, miércoles 8 de septiembre (Nuestra Señora del Pino); Lanzarote y La Graciosa, miércoles 15 de septiembre (Nuestra Señora de los Volcanes); Fuerteventura, viernes 17 de septiembre (Nuestra Señora de la Peña); El Hierro, viernes 24 de septiembre (Nuestra Señora de los Reyes), y La Gomera, lunes 4 de octubre (Nuestra Señora de Guadalupe). Todas caen entre semana, y por eso Canarias suma 10 festivos de lunes a viernes, igual que la mayoría.</p>
<h3>Fiestas locales</h3>
<p>Cada municipio tiene además hasta 2 fiestas locales, que publica el boletín de la comunidad o de la provincia. En Navarra, el 3 de diciembre (San Francisco Javier, viernes) es una de esas dos en toda la comunidad, y cada ayuntamiento elige la otra. En Melilla son el 8 de septiembre (miércoles) y el 17 de septiembre (viernes, Día de Melilla). En Barcelona, el 17 de mayo (Lunes de Pascua Granada) y el 24 de septiembre (La Mercè).</p>
<h2>Días laborables de 2027 mes a mes</h2>
<p>Días de lunes a viernes de cada mes y lo que queda después de restar las fiestas nacionales comunes que caen entre semana. Para tu comunidad, resta además las fiestas de la tabla anterior y las locales.</p>
<div class="tblw"><table>
<thead><tr><th>Mes</th><th>Días naturales</th><th>De lunes a viernes</th><th>Fiestas nacionales entre semana</th><th>Laborables sin fiestas autonómicas ni locales</th></tr></thead>
<tbody>
<tr><td>Enero</td><td>31</td><td>21</td><td>2 (1 y 6)</td><td>19</td></tr>
<tr><td>Febrero</td><td>28</td><td>20</td><td>0</td><td>20</td></tr>
<tr><td>Marzo</td><td>31</td><td>23</td><td>1 (26)</td><td>22</td></tr>
<tr><td>Abril</td><td>30</td><td>22</td><td>0</td><td>22</td></tr>
<tr><td>Mayo</td><td>31</td><td>21</td><td>0 (el 1 es sábado)</td><td>21</td></tr>
<tr><td>Junio</td><td>30</td><td>22</td><td>0</td><td>22</td></tr>
<tr><td>Julio</td><td>31</td><td>22</td><td>0</td><td>22</td></tr>
<tr><td>Agosto</td><td>31</td><td>22</td><td>0 (el 15 es domingo)</td><td>22</td></tr>
<tr><td>Septiembre</td><td>30</td><td>22</td><td>0</td><td>22</td></tr>
<tr><td>Octubre</td><td>31</td><td>21</td><td>1 (12)</td><td>20</td></tr>
<tr><td>Noviembre</td><td>30</td><td>22</td><td>1 (1)</td><td>21</td></tr>
<tr><td>Diciembre</td><td>31</td><td>23</td><td>2 (6 y 8)</td><td>21</td></tr>
<tr><td><b>Total</b></td><td>365</td><td>261</td><td>7</td><td>254</td></tr>
</tbody></table></div>
<p>Ejemplo: en la Comunidad de Madrid, marzo tiene 23 días de lunes a viernes; menos San José (19), Jueves Santo (25) y Viernes Santo (26) quedan 20 laborables antes de las fiestas locales.</p>
<h2>Puentes de 2027</h2>
<p>Un puente aparece cuando un festivo cae en martes o en jueves: con un día libre en medio, el fin de semana se alarga a cuatro días. Los festivos en lunes o viernes dan fines de semana de tres días sin pedir nada.</p>
<ul>
<li><b>Semana Santa:</b> del jueves 25 al domingo 28 de marzo donde el Jueves Santo es festivo. En Illes Balears, Navarra, País Vasco y La Rioja, que también tienen el Lunes de Pascua, son cinco días, del 25 al 29. En Cataluña y la Comunitat Valenciana, del viernes 26 al lunes 29.</li>
<li><b>Fiesta Nacional, martes 12 de octubre:</b> puente el lunes 11, del sábado 9 al martes 12. En Extremadura el lunes 11 ya es festivo, así que son cuatro días sin puente. En el País Vasco, con el jueves 7 festivo, cogiendo el viernes 8 y el lunes 11 se juntan seis días seguidos, del 7 al 12.</li>
<li><b>Diciembre:</b> el lunes 6 y el miércoles 8 son festivos. Con el martes 7 libre, se encadenan cinco días, del sábado 4 al miércoles 8.</li>
<li><b>Jueves festivos de una sola comunidad:</b> Corpus Christi el 27 de mayo en Castilla-La Mancha (puente el viernes 28), Sant Joan el 24 de junio en Cataluña (viernes 25), Nuestra Señora de África el 5 de agosto en Ceuta (viernes 6).</li>
<li><b>Fines de semana de tres días:</b> 1 al 3 de enero en toda España; 30 de octubre al 1 de noviembre y 4 al 6 de diciembre en toda España; 27 de febrero al 1 de marzo en Andalucía e Illes Balears; 19 al 21 de marzo en la Comunitat Valenciana, Galicia, Madrid, Murcia y Navarra; 23 al 25 de abril en Aragón y Castilla y León; 15 al 17 de mayo en Galicia, Ceuta y Melilla; 29 al 31 de mayo en Castilla-La Mancha; 14 al 16 de agosto en Andalucía, Aragón, Asturias, Canarias, Castilla y León y Madrid.</li>
</ul>
<p>Los festivos en miércoles (6 de enero y 8 de diciembre en toda España; 10 de marzo en Melilla; 9 de junio en Murcia y La Rioja; 28 de julio y 15 de septiembre en Cantabria; 8 de septiembre en Asturias y Extremadura) no hacen puente. Un puente no es festivo: si la empresa no lo da por convenio o por su calendario, se pide como día de vacaciones.</p>
<h2>¿Qué pasa si un festivo cae en domingo?</h2>
<p>El artículo 37.2 del Estatuto de los Trabajadores dice que el descanso de las fiestas que coinciden con domingo se traslada al lunes siguiente. Las comunidades pueden, en lugar de ese lunes, poner una fiesta propia. En 2027 ocurre con la Asunción, el domingo 15 de agosto:</p>
<ul>
<li><b>Descanso el lunes 16 de agosto:</b> Andalucía, Aragón, Asturias, Canarias, Castilla y León y Comunidad de Madrid.</li>
<li><b>Descanso en otra fecha:</b> Extremadura lo pasa al lunes 11 de octubre; Galicia, al 17 de mayo (Letras Gallegas); Castilla-La Mancha, al 31 de mayo (Día de Castilla-La Mancha), y Cantabria, al 15 de septiembre (La Bien Aparecida).</li>
<li><b>Sin descanso por la Asunción:</b> el resto usa ese día para sus fiestas propias de la tabla.</li>
</ul>
<p>También caen en domingo el Día de Andalucía (28 de febrero, que la Junta pasa al lunes 1 de marzo), Santiago Apóstol (25 de julio: Galicia mantiene en su lugar San José y Cantabria pone el Día de las Instituciones, el 28 de julio) y el 26 de diciembre, Sant Esteve, que no está en el calendario catalán de 2027. Los festivos que caen en <b>sábado</b> no se trasladan: el 1 de mayo, el 25 de diciembre, la Diada (11 de septiembre) y el 9 de octubre en la Comunitat Valenciana se pierden si tu semana es de lunes a viernes, salvo que tu convenio diga otra cosa.</p>
<h2>¿Cómo se pagan las horas trabajadas en un festivo?</h2>
<p>Según el artículo 37.2 del Estatuto de los Trabajadores, las fiestas laborales son retribuidas y no recuperables, con un máximo de 14 al año (dos de ellas locales): cobras el día aunque no trabajes y la empresa no puede pedirte que lo recuperes otro día. Si excepcionalmente tienes que trabajar un festivo, el artículo 47 del Real Decreto 2001/1983, que sigue en vigor, obliga a la empresa a darte un descanso compensatorio o, si no, a pagarte esas horas con un incremento del 75 % como mínimo, además del salario de la semana. Tu convenio colectivo puede mejorarlo, por ejemplo con un plus por festivo o con más días de descanso. Si trabajas siempre en festivos porque tu turno lo incluye (hostelería, sanidad, comercio), mira el convenio de tu sector: allí está la compensación concreta.</p>
<h2>Cómo contar un plazo en días hábiles</h2>
<p>En los trámites con la Administración, los plazos en días hábiles excluyen sábados, domingos y festivos (artículo 30.2 de la Ley 39/2015). Para la Administración General del Estado, los días inhábiles de 2027 están en la Resolución de 5 de noviembre de 2026 de la Secretaría de Estado de Función Pública, y cada comunidad y cada ayuntamiento añade los suyos. Para saber qué día vence un plazo concreto, usa la <a href="/plazos-administrativos-espana/">calculadora de plazos administrativos</a>, que ya lleva los días inhábiles de 2027 de cada comunidad.</p>
<p>Con el <a href="/contador-de-dias/">contador de días</a> se hace en dos pasos: escribe las dos fechas y mira los días de lunes a viernes; después resta los festivos de tu comunidad y de tu municipio que caen en medio, que tienes en la tabla de arriba. Ejemplo: te notifican una resolución el lunes 22 de marzo de 2027 en Madrid y tienes 10 días hábiles para recurrir. El plazo empieza a contar el día siguiente. Del 22 de marzo al miércoles 7 de abril el contador da 16 días naturales y 12 de lunes a viernes; menos el Jueves y el Viernes Santo (25 y 26 de marzo) quedan los 10 hábiles, así que el último día es el 7 de abril. En Navarra o el País Vasco, donde el Lunes de Pascua (29 de marzo) también es fiesta, el plazo acabaría un día después, el jueves 8, si no hay fiestas locales en medio.</p>
<h2>Preguntas frecuentes</h2>
<h3>¿Cuántos festivos hay en 2027?</h3>
<p>14 en cada municipio: 12 nacionales y autonómicos, que fija cada comunidad a partir de los nacionales, y 2 locales. De los 12, entre 9 y 10 caen de lunes a viernes, según la comunidad.</p>
<h3>¿Es festivo el lunes 16 de agosto de 2027?</h3>
<p>Solo en Andalucía, Aragón, Asturias, Canarias, Castilla y León y la Comunidad de Madrid, donde es el descanso de la Asunción. En el resto es laborable, salvo que coincida con una fiesta local.</p>
<h3>¿Es festivo el 19 de marzo de 2027?</h3>
<p>Solo en la Comunitat Valenciana, Galicia, la Comunidad de Madrid, la Región de Murcia y Navarra. Es viernes, así que allí hay fin de semana de tres días. En el resto es laborable, salvo fiesta local.</p>
<h3>¿El 24 y el 31 de diciembre son festivos?</h3>
<p>No. En 2027 son viernes laborables en toda España, salvo que tu convenio o tu empresa los den libres.</p>
<h3>¿Puede cambiar el calendario laboral de 2027?</h3>
<p>Las fiestas nacionales y autonómicas ya están fijadas. Lo que cada año se publica más tarde son las fiestas locales de algunos municipios; si todavía no ves las tuyas, consulta el boletín de tu comunidad o provincia o pregunta en tu ayuntamiento.</p>
<p>Si quieres repartir tus días libres entre los puentes, la <a href="/vacaciones-espana/">calculadora de vacaciones</a> te dice cuántos días te corresponden; si dejas el trabajo a mitad de año, los que te queden sin disfrutar van en el <a href="/finiquito-espana/">finiquito</a>, y lo que cobras cada mes lo ves en la <a href="/sueldo-neto-espana/">calculadora de sueldo neto</a>. Las cifras del salario mínimo de 2027 están en la guía del <a href="/guias/smi-2027/">SMI 2027</a>.</p>
<p><small>Fuentes: <a href="https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-21254" rel="noopener">Resolución de 8 de octubre de 2026, de la Dirección General de Trabajo, relación de fiestas laborales para el año 2027 (BOE 13/10/2026)</a>; boletines de cada comunidad: <a href="https://www.juntadeandalucia.es/boja/2026/84/1" rel="noopener">Andalucía, Decreto 84/2026 (BOJA 05/05/2026)</a>, <a href="https://www.boa.aragon.es/cgi-bin/EBOA/BRSCGI?CMD=VEROBJ&amp;MLKOB=1466225130707" rel="noopener">Aragón, Decreto 163/2026 (BOA 16/09/2026)</a>, <a href="https://www.asturias.es/bopa/2026/02/26/2026-01506.pdf" rel="noopener">Asturias, Decreto 7/2026 (BOPA 26/02/2026)</a>, <a href="https://www.caib.es/sites/calendarilaboral/es/aao_2027/" rel="noopener">Illes Balears, calendario laboral 2027 (CAIB)</a>, <a href="https://www.gobiernodecanarias.org/boc/2026/133/2334.html" rel="noopener">Canarias, Decreto 115/2026 (BOC 03/07/2026)</a>, <a href="https://www.cantabria.es/web/comunicados/w/el-gobierno-de-cantabria-publica-el-calendario-de-fiestas-laborales-para-el-a%C3%B1o-2027" rel="noopener">Cantabria (BOC 15/07/2026)</a>, <a href="https://transparencia.castillalamancha.es/sites/default/files/2026-07/Publicacion%20en%20DOCM%20del%20Calendario%20Laboral%202027%20CLM.pdf" rel="noopener">Castilla-La Mancha, Decreto 34/2026 (DOCM 13/07/2026)</a>, <a href="https://bocyl.jcyl.es/boletin.do?fechaBoletin=30%2F03%2F2026" rel="noopener">Castilla y León, Decreto 7/2026 (BOCYL 30/03/2026)</a>, <a href="https://ajuntament.barcelona.cat/calendarifestius/ca/" rel="noopener">Cataluña, calendario de festivos 2027 (Ajuntament de Barcelona)</a>, <a href="https://www.alicante.es/es/node/50182" rel="noopener">Comunitat Valenciana, Decreto 42/2026 del Consell (Ayuntamiento de Alicante)</a>, <a href="https://doe.juntaex.es/otrosFormatos/html.php?xml=2026040142&amp;anio=2026&amp;doe=1080o" rel="noopener">Extremadura, Decreto 119/2026 (DOE 08/06/2026)</a>, <a href="https://www.xunta.gal/dog/Publicados/2026/20260702/AnuncioG0767-250626-0001_es.html" rel="noopener">Galicia, Decreto 68/2026 (DOG 02/07/2026)</a>, <a href="https://www.bocm.es/boletin/CM_Orden_BOCM/2026/10/01/BOCM-20261001-19.PDF" rel="noopener">Comunidad de Madrid, Decreto 82/2026 (BOCM 01/10/2026)</a>, <a href="https://www.borm.es/services/anuncio/ano/2026/numero/3718/pdf?id=844400" rel="noopener">Región de Murcia (BORM 27/07/2026)</a>, Navarra, Resolución 232/2026 (BON 28/05/2026), <a href="https://www.euskadi.eus/bopv2/datos/2026/07/2603215a.shtml" rel="noopener">País Vasco, Decreto 90/2026 (BOPV 16/07/2026)</a>, <a href="https://web.larioja.org/bor-portada/boranuncio?n=anu-577043" rel="noopener">La Rioja (BOR 08/05/2026)</a>, <a href="https://www.melilla.es/melillaportal/contenedor.jsp?seccion=s_fact_d4_v1.jsp&amp;contenido=46179&amp;nivel=1400&amp;tipo=2&amp;anuncio=1" rel="noopener">Melilla, calendario laboral 2027</a>; Estatuto de los Trabajadores, artículo 37.2; Real Decreto 2001/1983, artículos 45 a 47; Ley 39/2015, artículo 30; Resolución de 5 de noviembre de 2026, días inhábiles de la Administración General del Estado para 2027 (BOE 14/11/2026). Revisado en diciembre de 2026.</small></p>
"""},
{
  "slug": "dias-festivos-2027-mexico",
  "calc": "salario-diario-mexico",
  "title": "Días festivos 2027 en México: descanso obligatorio y puentes",
  "desc": "Los 8 días de descanso obligatorio de 2027 en México según la LFT, los 4 puentes, la jornada electoral del 6 de junio y cuánto te pagan si trabajas un festivo.",
  "h1": "Días festivos 2027 en México: descansos obligatorios y puentes",
  "intro": "En 2027 hay 8 días de descanso obligatorio en México según el artículo 74 de la Ley Federal del Trabajo, uno más que en 2026 porque el domingo 6 de junio hay elección federal, y 4 puentes oficiales: del 1 al 3 de enero, del 30 de enero al 1 de febrero, del 13 al 15 de marzo y del 13 al 15 de noviembre. Si trabajas uno de esos días te pagan el salario doble además del día, es decir, triple.",
  "body": """
<h2>Calendario de descanso obligatorio 2027</h2>
<div class="tblw"><table>
<thead><tr><th>Fecha</th><th>Día</th><th>Motivo (art. 74 LFT)</th><th>¿Puente?</th></tr></thead>
<tbody>
<tr><td>1 de enero</td><td>viernes</td><td>Año Nuevo</td><td>Sí, del viernes 1 al domingo 3</td></tr>
<tr><td>1 de febrero</td><td>lunes</td><td>Aniversario de la Constitución (primer lunes de febrero)</td><td>Sí, del sábado 30 de enero al lunes 1</td></tr>
<tr><td>15 de marzo</td><td>lunes</td><td>Natalicio de Benito Juárez (tercer lunes de marzo)</td><td>Sí, del sábado 13 al lunes 15</td></tr>
<tr><td>1 de mayo</td><td>sábado</td><td>Día del Trabajo</td><td>No</td></tr>
<tr><td>6 de junio</td><td>domingo</td><td>Jornada electoral federal</td><td>No</td></tr>
<tr><td>16 de septiembre</td><td>jueves</td><td>Día de la Independencia</td><td>No (el viernes 17 se trabaja)</td></tr>
<tr><td>15 de noviembre</td><td>lunes</td><td>Aniversario de la Revolución (tercer lunes de noviembre)</td><td>Sí, del sábado 13 al lunes 15</td></tr>
<tr><td>25 de diciembre</td><td>sábado</td><td>Navidad</td><td>No</td></tr>
</tbody></table></div>
<p>El 1 de octubre solo es descanso obligatorio cada seis años, cuando cambia el titular del Poder Ejecutivo Federal: no toca en 2027. Los festivos que caen en sábado o domingo (1 de mayo, 6 de junio y 25 de diciembre) no se pasan a otro día: la ley no prevé moverlos.</p>
<h2>La jornada electoral del 6 de junio de 2027</h2>
<p>La fracción IX del artículo 74 hace descanso obligatorio el día que fijen las leyes electorales para la jornada electoral. El calendario del Proceso Electoral Federal 2026-2027 la pone el domingo 6 de junio de 2027, en la que se eligen las 500 diputaciones federales y coinciden elecciones locales. Como cae en domingo, para la mayoría no cambia nada; quien trabaja los domingos tiene ese día descanso obligatorio, y si lo trabaja cobra el pago triple más la prima dominical.</p>
<h2>¿Cuánto me pagan si trabajo un día festivo?</h2>
<p>El artículo 75 de la LFT dice que, si trabajas un día de descanso obligatorio, el patrón te paga un salario doble por el servicio, además del salario que ya te corresponde por ese día. En total cobras tres veces tu salario diario. Con el salario mínimo de 2027, 348,12 pesos diarios fuera de la frontera norte:</p>
<div class="tblw"><table>
<thead><tr><th>Salario diario</th><th>Salario del día (ya incluido en tu sueldo)</th><th>Pago doble adicional</th><th>Total por trabajar el festivo</th></tr></thead>
<tbody>
<tr><td>348,12 (mínimo general 2027)</td><td>348,12</td><td>696,24</td><td>1044,36</td></tr>
<tr><td>462,91 (mínimo frontera norte 2027)</td><td>462,91</td><td>925,82</td><td>1388,73</td></tr>
<tr><td>500,00</td><td>500,00</td><td>1000,00</td><td>1500,00</td></tr>
<tr><td>800,00</td><td>800,00</td><td>1600,00</td><td>2400,00</td></tr>
</tbody></table></div>
<p>Si el festivo cae en domingo (como el 6 de junio) y lo trabajas, se suma la prima dominical de al menos el 25 % del salario diario (artículo 71): con el mínimo general, 87,03 pesos más. Calcula tu salario diario en la <a href="/salario-diario-mexico/">calculadora de salario diario</a> y la prima del domingo en la <a href="/prima-dominical-mexico/">calculadora de prima dominical</a>.</p>
<h2>Días que no son descanso obligatorio</h2>
<p>Jueves y Viernes Santo (25 y 26 de marzo de 2027), el 6 de enero, el 5 de mayo, el 10 de mayo, el 2 de noviembre y el 12 de diciembre no están en el artículo 74: se trabajan salvo que tu contrato, tu contrato colectivo o tu empresa digan otra cosa. Los días sin clases del calendario escolar de la SEP tampoco son festivos laborales. En el sector público federal los días inhábiles los fija cada dependencia.</p>
<h2>Festivos y jornada de 46 horas</h2>
<p>Desde el 1 de enero de 2027 la jornada máxima baja a 46 horas a la semana. Los días de descanso obligatorio no se descuentan del sueldo ni de esas horas: en una semana con festivo trabajas menos días y cobras lo mismo. Si te piden trabajar el festivo, esas horas no son horas extra: se pagan con el salario doble del artículo 75. Tienes el calendario de la reducción en la guía de la <a href="/guias/jornada-laboral-2027-mexico-46-horas/">jornada laboral 2027</a>.</p>
<h2>Preguntas frecuentes</h2>
<h3>¿Cuántos días festivos hay en 2027 en México?</h3>
<p>Ocho días de descanso obligatorio: 1 de enero, 1 de febrero, 15 de marzo, 1 de mayo, 6 de junio, 16 de septiembre, 15 de noviembre y 25 de diciembre.</p>
<h3>¿Cuántos puentes hay en 2027?</h3>
<p>Cuatro fines de semana largos por festivo oficial: el de Año Nuevo (1 al 3 de enero), el de la Constitución (30 de enero al 1 de febrero), el de Benito Juárez (13 al 15 de marzo) y el de la Revolución (13 al 15 de noviembre).</p>
<h3>¿El 16 de septiembre de 2027 hay puente?</h3>
<p>No. Cae en jueves y el viernes 17 es un día laboral normal, salvo que tu empresa lo dé libre.</p>
<h3>¿Si el festivo cae en mi día de descanso me pagan algo extra?</h3>
<p>La ley no obliga a pagar nada adicional ni a dar otro día si el festivo coincide con tu día de descanso semanal. Solo hay pago doble adicional si trabajas el festivo.</p>
<h3>¿Me pueden obligar a trabajar un día festivo?</h3>
<p>Sí, si la empresa lo necesita: trabajadores y patrón acuerdan quiénes trabajan, y si no se ponen de acuerdo resuelve el Tribunal. Quien trabaja cobra el salario doble además del salario del día.</p>
<p><small>Fuentes: <a href="https://www.diputados.gob.mx/LeyesBiblio/pdf/LFT.pdf" rel="noopener">Ley Federal del Trabajo, artículos 71, 73, 74 y 75 (Cámara de Diputados, última reforma DOF 14/05/2026)</a>; <a href="https://www.te.gob.mx/RepoJED/Calendarios/Calendario_Electoral_Federal.pdf" rel="noopener">Tribunal Electoral, calendario del Proceso Electoral Federal 2026-2027</a>; <a href="https://sidof.segob.gob.mx/notas/docFuente/5808309" rel="noopener">Salarios mínimos 2027, CONASAMI (DOF 21/12/2026)</a>. Revisado en diciembre de 2026.</small></p>
"""},
]
