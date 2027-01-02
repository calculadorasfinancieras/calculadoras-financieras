#!/usr/bin/env python3
"""Genera la web estática: una página por calculadora, sitemap y robots.

Uso: python3 build.py DESTINO
Edita los textos de PAGES y vuelve a ejecutar.
"""
import glob, html, json, os, re, subprocess, sys, datetime

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from guias import GUIDES  # noqa: E402

DOMAIN = "calculadorasdefinanzas.com"
BASE = f"https://{DOMAIN}/"
# El dominio está verificado en Search Console por DNS (registro TXT en IONOS), no hace falta etiqueta.
VERIFY = ""
SITE = "Calculadoras financieras"

# ID de editor de AdSense ("pub-" seguido de 16 cifras). Vacío = sin anuncios.
# Al rellenarlo se añade el script de AdSense a todas las páginas y se genera ads.txt.
ADSENSE = "pub-2653976190798275"

# Etiqueta de Google (Analytics). Vacío = sin medición.
GTAG = "GTM-MW8RC8H7"
# Países donde las cookies empiezan denegadas hasta que el visitante acepta (EEE, Reino Unido y Suiza)
CONSENT_REGIONS = ["AT", "BE", "BG", "HR", "CY", "CZ", "DK", "EE", "FI", "FR", "DE", "GR", "HU", "IS", "IE", "IT", "LV", "LI",
                   "LT", "LU", "MT", "NL", "NO", "PL", "PT", "RO", "SK", "SI", "ES", "SE", "GB", "CH"]

# Titular de la web (aviso legal, LSSI-CE art. 10)
OWNER = {
 "name": "Ivan Estebanez Gonzalez",
 "nif": "71532145Y",
 "address": "Calle Real 31, Villanueva de Valdueza (León), España",
 "email": os.environ.get("CONTACT_EMAIL", f"contacto@{DOMAIN}"),
}
UPDATED = "14 de diciembre de 2026"

# Países con calculadoras propias (src/calcs/*.js). código: (nombre, moneda ISO, slug de la página del país)
PAISES = {
 "es": ("España", "EUR", "espana"), "mx": ("México", "MXN", "mexico"), "ar": ("Argentina", "ARS", "argentina"),
 "co": ("Colombia", "COP", "colombia"), "cl": ("Chile", "CLP", "chile"), "pe": ("Perú", "PEN", "peru"),
 "us": ("Estados Unidos", "USD", "estados-unidos"), "ec": ("Ecuador", "USD", "ecuador"), "ve": ("Venezuela", "VES", "venezuela"),
 "gt": ("Guatemala", "GTQ", "guatemala"), "bo": ("Bolivia", "BOB", "bolivia"), "do": ("República Dominicana", "DOP", "republica-dominicana"),
 "hn": ("Honduras", "HNL", "honduras"), "py": ("Paraguay", "PYG", "paraguay"), "sv": ("El Salvador", "USD", "el-salvador"),
 "ni": ("Nicaragua", "NIO", "nicaragua"), "cr": ("Costa Rica", "CRC", "costa-rica"), "pa": ("Panamá", "USD", "panama"),
 "uy": ("Uruguay", "UYU", "uruguay"), "pr": ("Puerto Rico", "USD", "puerto-rico"),
}


def load_extras():
    """Calculadoras de la fábrica: un archivo src/calcs/<id>.js por calculadora.

    Formato: comentario /*PAGE {json} PAGE*/ con los textos de la página y, debajo, el objeto JS de la calculadora
    con el mismo formato que los del array C de la plantilla."""
    out = {}
    for f in sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), "calcs", "*.js"))):
        s = open(f, encoding="utf-8").read()
        m = re.match(r"\s*/\*PAGE\s*(\{.*?\})\s*PAGE\*/\s*(.*)$", s, re.S)
        if not m:
            raise SystemExit(f"{f}: falta el bloque /*PAGE {{...}} PAGE*/")
        meta = json.loads(m.group(1))
        js = m.group(2).strip().rstrip(",;")
        cid = re.match(r"\{id:'([^']+)',name:'([^']+)',desc:'([^']+)'", js)
        if not cid or cid.group(1) != os.path.basename(f)[:-3]:
            raise SystemExit(f"{f}: el objeto debe empezar por {{id:'<nombre del archivo>',name:'…',desc:'…'")
        year = str(datetime.date.today().year)
        for k in ("title", "desc", "h1", "intro"):
            meta[k] = meta.get(k, "").replace("{año}", year)
        meta.update(id=cid.group(1), name=cid.group(2), cdesc=cid.group(3), js=js, calc="")
        meta["art"] = [tuple(a) for a in meta["art"]]
        out[meta["id"]] = meta
    return out


EXTRAS = load_extras()

# Enlaces de afiliado aprobados (fabrica/afiliados.json): se muestran en un recuadro marcado como patrocinado.
_af = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "fabrica", "afiliados.json")
AFILIADOS = json.load(open(_af, encoding="utf-8")).get("enlaces", {}) if os.path.exists(_af) else {}


PRE = {}


def prerender(ids_cur):
    """Contenido inicial de cada calculadora calculado con node (tools/prerender.js)."""
    here = os.path.dirname(os.path.abspath(__file__))
    out = subprocess.run(["node", os.path.join(here, "..", "tools", "prerender.js"), json.dumps(ids_cur)],
                         capture_output=True, text=True, check=True).stdout
    PRE.update(json.loads(out))


def pais_calcs(code):
    return [e for e in EXTRAS.values() if e.get("pais") == code]

HOME = {
 "calc": "interes-compuesto",
 "title": "Calculadoras financieras gratis: interés compuesto, hipoteca y ahorro",
 "desc": "Calculadoras financieras gratis y sin registro: interés compuesto, hipoteca, alquilar o comprar, depósitos y TAE, salir de deudas, ahorro, jubilación, inflación y rentabilidad. Con gráfico y tabla.",
 "h1": "Haz los números antes de decidir",
 "intro": "Calculadoras gratis para ahorrar, invertir, comprar vivienda, salir de deudas y planificar tu jubilación. Cambia cualquier dato y el resultado, el gráfico y la tabla se actualizan al instante.",
 "art": [
  ("Calculadoras financieras gratis y sin registro",
   "Aquí puedes calcular cuánto crecerán tus ahorros con el interés compuesto, qué cuota pagarás por una hipoteca, cuánto tienes que ahorrar al mes para una meta o cuántos años te faltan para la independencia financiera. Todo se calcula en tu navegador: no pedimos datos personales y no guardamos nada en ningún servidor."),
  ("Cómo usarlas",
   "Elige una calculadora en la barra de arriba, cambia los valores de ejemplo por los tuyos y mira el resultado grande, el gráfico por años y la tabla. Puedes cambiar la moneda y copiar un resumen para guardarlo o compartirlo."),
 ],
}

PAGES = {
 "interes-compuesto": {
  "title": "Calculadora de interés compuesto: aportaciones, mensual y diario",
  "desc": "Calculadora de interés compuesto gratis: capital inicial, aportaciones mensuales y capitalización anual, mensual o diaria. Gráfico y tabla año a año.",
  "h1": "Calculadora de interés compuesto",
  "intro": "10.000 € al 7 % con 200 € al mes se convierten en unos 219.269 € en 25 años; con interés simple serían unos 139.825 €. Descubre cuánto puede crecer tu dinero si reinviertes los intereses y aportas cada mes, en cuántos años se duplica y cuánto vale en dinero de hoy. Elige si los intereses se capitalizan cada año, cada mes o cada día.",
  "art": [
   ("¿Qué es el interés compuesto?",
    "Es el interés que se calcula sobre el capital inicial más los intereses ya acumulados. Cada año ganas intereses sobre una base mayor, por eso el crecimiento se acelera con el tiempo: al principio casi todo el saldo es dinero aportado y, con los años, los intereses pasan a ser la mayor parte. La fórmula básica es VF = P·(1 + r/m)^(m·n), donde P es el capital, r el tipo anual, m las veces que se capitaliza al año y n los años."),
   ("Interés simple frente a interés compuesto",
    "Con interés simple solo el capital inicial genera intereses; con interés compuesto también lo hacen los intereses anteriores. 10.000 € al 7 % durante 25 años se convierten en 27.500 € con interés simple y en unos 54.274 € con interés compuesto anual: casi el doble, con el mismo capital y el mismo tipo."),
   ("¿Cómo se calcula con aportaciones mensuales?",
    "La calculadora simula mes a mes: al saldo se le suma el interés del mes y después la aportación. Puedes indicar una subida anual de la aportación para reflejar que ahorrarás más cuando suba tu sueldo. Aportando 100 € al mes al 7 % anual reunirías unos 17.308 € en 10 años, 52.093 € en 20, 121.997 € en 30 y 262.481 € en 40, aunque solo habrías puesto 48.000 € de tu bolsillo en el último caso."),
   ("Capitalización anual, mensual o diaria",
    "Cuantas más veces se capitalizan los intereses, más crece el saldo, aunque la diferencia es pequeña. 10.000 € al 5 % durante 10 años terminan en unos 16.289 € con capitalización anual, 16.470 € con capitalización mensual y 16.487 € con capitalización diaria. La TAE resume ese efecto en un solo porcentaje: un 5 % capitalizado cada mes equivale a una TAE del 5,12 %."),
   ("¿Por qué importa la inflación?",
    "Un saldo de 200.000 € dentro de 25 años no comprará lo mismo que hoy. El dato «en dinero de hoy» divide el saldo final entre la inflación acumulada para mostrar su poder de compra real."),
   ("Ejemplo práctico",
    "Con 10.000 € iniciales, 200 € al mes y una rentabilidad del 7 % anual capitalizada cada mes, en 25 años reunirías unos 219.269 €. Tú habrías aportado 70.000 €; los otros 149.269 € son intereses, casi el 68 % del total. Con una inflación del 2,5 %, ese saldo equivale a unos 118.271 € de hoy."),
  ],
  "faq": [
   ("¿Cuál es la fórmula del interés compuesto?", "Capital final = capital inicial × (1 + i/m)^(m·n), con i el tipo anual en decimal, m las capitalizaciones al año y n los años. Si además haces aportaciones periódicas, cada aportación crece con la misma fórmula desde el momento en que la haces, y por eso conviene usar una calculadora."),
   ("¿Cuánto se tarda en duplicar el dinero con interés compuesto?", "Una regla rápida es la del 72: divide 72 entre la rentabilidad anual. Al 6 % el dinero se duplica en unos 12 años; al 9 %, en unos 8."),
   ("¿Qué rentabilidad pongo en la calculadora?", "La que esperes obtener de verdad después de comisiones: la de un depósito o cuenta remunerada si es tu caso, o una estimación prudente si inviertes en fondos o bolsa, cuyas rentabilidades no están garantizadas y varían cada año."),
   ("¿El interés compuesto funciona con un depósito?", "Solo si los intereses se reinvierten. En la mayoría de depósitos a plazo los intereses se pagan aparte; para que se compongan tienes que volver a invertirlos. En fondos de acumulación la reinversión es automática."),
   ("¿Se pagan impuestos por los intereses?", "Sí, en la mayoría de países los intereses y las ganancias tributan. Esta calculadora muestra el resultado antes de impuestos; en España, por ejemplo, tributan en la base del ahorro del IRPF."),
  ]},
 "interes-simple": {
  "title": "Calculadora de interés simple: fórmula, días, meses y años",
  "desc": "Calcula el interés simple de un capital por días, meses o años, con base 360 o 365, y qué tasa, capital o plazo necesitas. Comparado con el compuesto.",
  "h1": "Calculadora de interés simple",
  "intro": "El interés simple se calcula con I = C · i · t: 10.000 al 10 % anual durante 18 meses generan 1.500 de intereses y un capital final de 11.500, en euros, pesos o la moneda que elijas. Escribe el capital, la tasa anual y el plazo en días, meses o años; si quieres llegar a una cifra, te decimos qué tasa, qué capital o cuánto tiempo necesitas.",
  "art": [
   ("Fórmula del interés simple",
    "Los intereses se calculan siempre sobre el capital inicial: I = C · i · t, donde C es el capital, i la tasa anual en decimal y t el tiempo en años. El capital final o monto es M = C · (1 + i · t). Si el plazo va en meses, t = meses / 12; si va en días, t = días / 360 o días / 365. La tasa y el tiempo tienen que estar en la misma unidad: con una tasa mensual, el tiempo va en meses."),
   ("Base 360 o 365 días",
    "Con un plazo en días hay que elegir cuántos días tiene el año. El año comercial de 360 días lo usan muchos préstamos, pagarés, letras y cuentas bancarias porque da algo más de interés a quien cobra; el año natural de 365 es el habitual en muchos depósitos y cuando el contrato no dice otra cosa. A 10.000 al 10 % durante 90 días salen 250 de intereses con base 360 y 246,58 con base 365. Si dudas, mira qué base dice el contrato."),
   ("Cálculo inverso: tasa, capital o plazo",
    "Despejando la misma fórmula se obtiene cualquier dato que falte. Tasa necesaria: i = (M / C − 1) / t. Capital necesario: C = M / (1 + i · t). Plazo necesario: t = (M / C − 1) / i. Rellena el campo de capital final que quieres alcanzar y la calculadora hace las tres cuentas a la vez."),
   ("¿Cuándo se usa el interés simple?",
    "En operaciones a menos de un año en las que los intereses se cobran al final o se pagan aparte: depósitos y plazos fijos cortos, pagarés, letras, préstamos entre particulares, recargos por pagar tarde y muchos ejercicios de matemática financiera. Cuando los intereses se suman al capital y vuelven a generar intereses, se usa el interés compuesto, que a largo plazo da bastante más."),
   ("Ejemplo práctico",
    "Inviertes 10.000 al 10 % anual durante 18 meses. Los intereses son 10.000 × 0,10 × 18 / 12 = 1.500 y el capital final, 11.500: unos 83,33 al mes. Con interés compuesto capitalizado cada mes tendrías 11.611,12, es decir, 111,12 más. Para llegar a 12.000 en el mismo plazo necesitarías una tasa del 13,33 % anual, un capital inicial de 10.434,78 al 10 %, o esperar 24 meses en lugar de 18."),
  ],
  "faq": [
   ("¿Cómo se calcula el interés simple paso a paso?", "Pasa la tasa a decimal (10 % = 0,10), pasa el plazo a años (18 meses = 1,5) y multiplica: capital × tasa × tiempo. 10.000 × 0,10 × 1,5 = 1.500. Suma ese interés al capital y tienes el monto final: 11.500."),
   ("¿Cuál es la diferencia entre interés simple y compuesto?", "Con interés simple solo genera intereses el capital inicial, así que cada periodo cobras lo mismo. Con interés compuesto los intereses se suman al capital y también generan intereses. En plazos de meses la diferencia es pequeña; en 10 o 20 años es enorme."),
   ("¿Cómo calculo el interés simple de un préstamo de 50.000 pesos al 24 % anual por 6 meses?", "50.000 × 0,24 × 6 / 12 = 6.000 pesos de intereses, y devolverías 56.000. Si la tasa te la dan mensual (2 % al mes), el resultado es el mismo: 50.000 × 0,02 × 6."),
   ("¿Cómo saco la tasa de interés simple si sé el capital y el monto final?", "Divide el monto entre el capital, réstale 1 y divide entre el tiempo en años: i = (M / C − 1) / t. Si 10.000 se convierten en 12.000 en 18 meses, la tasa es (1,2 − 1) / 1,5 = 13,33 % anual."),
   ("¿Uso 360 o 365 días?", "Lo que diga el contrato o la oferta: la base de cálculo debe aparecer en las condiciones. En ejercicios de clase, si no lo indican, se usa el año comercial de 360 días."),
  ]},
 "prestamo": {
  "title": "Simulador de hipoteca y préstamos: calcula tu cuota mensual",
  "desc": "Calcula la cuota mensual de tu hipoteca o préstamo personal, los intereses totales y el cuadro de amortización (sistema francés). Con amortización anticipada.",
  "h1": "Calculadora de hipoteca y préstamos",
  "intro": "Una hipoteca de 180.000 € a 25 años al 3,2 % tiene una cuota de 872,42 € al mes y 81.727 € de intereses. Calcula la cuota de tu hipoteca o préstamo personal, los intereses totales, cómo baja la deuda cada año y los ingresos que necesitas para que la cuota no pase del 35 % de tu sueldo. Añade una amortización anticipada anual para ver cuántos años e intereses te ahorras.",
  "art": [
   ("¿Cómo se calcula la cuota de una hipoteca?",
    "Casi todas las hipotecas y préstamos personales usan el sistema francés: una cuota fija durante toda la vida del préstamo. La fórmula es cuota = C·i / (1 − (1 + i)^−N), donde C es el importe, i el tipo mensual (TIN anual entre 12) y N el número de cuotas."),
   ("¿Cuánto cambia la cuota según el plazo?",
    "Alargar el plazo baja la cuota, pero encarece mucho el préstamo. Con 180.000 € al 3,2 %, la cuota es de 1016,39 € a 20 años, 872,42 € a 25 años y 778,44 € a 30 años. Los intereses totales pasan de 63.934 € a 81.727 € y a 100.239 €: los cinco años extra del último tramo cuestan más de 18.000 € para ahorrar 94 € al mes. El tipo pesa igual: la misma hipoteca a 25 años al 4,2 % sube a 970,10 € al mes y 111.029 € de intereses."),
   ("¿Por qué al principio pago casi todo intereses?",
    "Los intereses de cada mes se calculan sobre la deuda pendiente. Al principio la deuda es máxima, así que la mayor parte de la cuota son intereses; con los años la parte de capital amortizado va creciendo. Lo verás en el gráfico de barras."),
   ("¿Merece la pena amortizar anticipadamente?",
    "Cada euro que adelantas deja de generar intereses el resto del plazo. En la hipoteca de 180.000 € al 3,2 % a 25 años, adelantar 2000 € al final de cada año manteniendo la cuota la liquida en 20 años y deja los intereses en 62.610 €, unos 19.000 € menos. Revisa antes si tu contrato cobra comisión por amortizar y compara con lo que ganarías invirtiendo ese dinero."),
   ("Ejemplo práctico",
    "Una hipoteca de 180.000 € a 25 años con un TIN del 3,2 % tiene una cuota de 872,42 € al mes. En total devolverías unos 261.727 €, de los que 81.727 € son intereses: por cada 100 € prestados acabas pagando 145,40 €. Un préstamo personal de 15.000 € a 5 años al 7 % tiene una cuota de 297,02 € y 2821 € de intereses."),
  ],
  "faq": [
   ("¿Qué diferencia hay entre TIN y TAE?", "El TIN es el tipo de interés nominal que se usa para calcular la cuota. La TAE añade la frecuencia de pago y las comisiones y gastos obligatorios, por eso sirve para comparar ofertas. En esta calculadora pon el TIN."),
   ("¿Qué es el sistema de amortización francés?", "Es el método en que todas las cuotas son iguales: al principio pagas sobre todo intereses y al final sobre todo capital. Es el que usan casi todas las hipotecas y préstamos al consumo."),
   ("¿Es mejor reducir cuota o reducir plazo al amortizar?", "Reducir plazo ahorra más intereses, porque la deuda desaparece antes. Reducir cuota alivia el presupuesto mensual. La calculadora muestra la opción de reducir plazo manteniendo la cuota."),
   ("¿Cuánto debería ser la cuota respecto a mi sueldo?", "Una referencia prudente es que todas tus deudas juntas no pasen del 30–35 % de tus ingresos netos. La calculadora de cuánta hipoteca puedo pagar hace esa cuenta al revés."),
   ("¿Qué sueldo necesito para una hipoteca de 180.000 euros?", "Con 180.000 € a 25 años al 3,2 % la cuota es de 872,42 €. Para que no pase del 35 % de tus ingresos, el hogar debería ingresar al menos unos 2493 € netos al mes; con el 30 % que piden muchos bancos, unos 2908 €."),
   ("¿Sirve para hipotecas de tipo variable?", "Sí, como estimación: pon el tipo actual (índice de referencia más diferencial). La cuota real cambiará en cada revisión si cambia el índice."),
  ]},
 "amortizar-hipoteca": {
  "title": "Amortizar hipoteca: calculadora para reducir cuota o plazo",
  "desc": "Calcula cuánto ahorras al amortizar hipoteca antes de tiempo: compara reducir cuota o plazo, con comisión y aportaciones anuales. Gratis y sin registro.",
  "h1": "Calculadora para amortizar hipoteca: ¿cuota o plazo?",
  "intro": "Al amortizar hipoteca, reducir plazo ahorra más intereses que reducir cuota. Con 120.000 € pendientes al 3 % y 20 años por delante, adelantar 10.000 € ahorra 7.633,69 € si reduces plazo y 3.310,34 € si reduces cuota. Escribe tus datos y compara las dos opciones, con la comisión de tu banco y las aportaciones que pienses hacer cada año.",
  "art": [
   ("¿Es mejor reducir cuota o plazo?",
    "Si buscas pagar menos intereses, plazo: sigues pagando la misma cuota, pero una parte mayor va a capital y terminas antes. En el ejemplo acabas 2 años y 2 meses antes. Si buscas aire cada mes, cuota: la mensualidad baja de 665,52 a 610,06 €, 55,46 € menos, y la fecha final no cambia. La elección no es solo de números: si tus ingresos son irregulares o esperas gastos, una cuota más baja te protege más que ahorrar intereses a largo plazo."),
   ("Por qué el plazo ahorra más",
    "Los intereses se calculan cada mes sobre lo que debes. Al reducir plazo, la deuda baja más rápido porque mantienes la cuota, y todos los meses que quitas del final dejan de generar intereses. Al reducir cuota devuelves el capital más despacio. Hay un punto medio: si reduces cuota y cada mes guardas la diferencia para volver a amortizar, te acercas al ahorro del plazo sin perder el margen."),
   ("Amortizar pronto o tarde",
    "Cuantos más años queden, más se ahorra. Adelantar 10.000 € de una deuda de 120.000 € al 3 % ahorra 7.633,69 € si quedan 20 años, pero solo 1.552,44 € si quedan 5. En el sistema francés los primeros años se pagan sobre todo intereses, por eso el mismo dinero rinde más al principio."),
   ("Repetirlo cada año",
    "Destinar 2.000 € de una paga extra cada año, además de los 10.000 € iniciales, lleva el ahorro del ejemplo a 15.574,92 € y adelanta el final 6 años y 5 meses. Pon la cantidad en «Aportación extra cada año» para ver tu caso."),
   ("La comisión por amortización anticipada",
    "En España depende de la fecha y del tipo de la hipoteca. Según el Banco de España, en las firmadas desde el 16 de junio de 2019 sobre vivienda, el máximo con tipo fijo es el 2 % durante los diez primeros años y el 1,5 % después; con tipo variable es el 0,25 % durante los tres primeros años o el 0,15 % durante los cinco primeros, según lo pactado, y después nada. En el ejemplo, un 2 % serían 200 € y el ahorro por plazo quedaría en 7.433,69 €. En otros países mira el contrato y la norma local."),
   ("¿Amortizar o invertir el dinero?",
    "Adelantar hipoteca equivale a ganar el tipo de interés de tu préstamo, sin riesgo: con una hipoteca al 3 %, dejas de pagar un 3 % anual por ese dinero. Para que compense más invertirlo, la inversión tendría que dar más que eso después de impuestos y comisiones, y aceptar que puede perder valor. Ten en cuenta también que el dinero amortizado ya no lo recuperas: conviene guardar antes un colchón para imprevistos."),
   ("Ejemplo práctico",
    "Debes 120.000 € al 3 %, te quedan 20 años y adelantas 10.000 € sin comisión. Sin amortizar pagarías 39.724,11 € de intereses. Reduciendo plazo mantienes la cuota de 665,52 €, terminas 2 años y 2 meses antes y ahorras 7.633,69 €. Reduciendo cuota pagas 610,06 € al mes y ahorras 3.310,34 €."),
  ],
  "faq": [
   ("¿Cuánto ahorro si amortizo 5.000 € de hipoteca?", "Con 120.000 € pendientes al 3 % y 20 años, 3.962,55 € reduciendo plazo y 1.655,17 € reduciendo cuota. Con un tipo más alto o más años, el ahorro crece."),
   ("¿Puedo cambiar de opción cada vez que amortizo?", "Sí, en cada amortización parcial puedes pedir reducir cuota o plazo. Puedes combinar las dos en momentos distintos."),
   ("¿Cuántas veces al año se puede amortizar?", "Las que quieras, salvo que tu contrato fije un importe mínimo por operación. Lo que cambia es el aviso previo y la comisión que tengas pactada."),
   ("¿Se puede desgravar la amortización?", "En España, solo si compraste tu vivienda habitual antes de 2013 y ya aplicabas la deducción: un 15 % de lo pagado en el año, con un máximo de 9.040 € entre cuotas y amortizaciones. La calculadora no incluye ese ahorro."),
   ("¿Qué interés pongo si mi hipoteca es variable?", "El TIN que pagas ahora (euríbor más diferencial). El resultado supone que no cambia; repite el cálculo con un punto más y otro menos para ver el margen."),
   ("¿Qué pasa si amortizo toda la hipoteca?", "Te ahorras todos los intereses pendientes. Después hay que cancelar la hipoteca en el Registro de la Propiedad, que tiene gastos aparte."),
  ]},
 "objetivo": {
  "title": "Calculadora de ahorro: cuánto ahorrar al mes para una meta",
  "desc": "Calcula cuánto tienes que ahorrar al mes (y al día) para reunir una cantidad en un plazo, con tu ahorro actual y la rentabilidad. Gratis, con tabla año a año.",
  "h1": "Calculadora de objetivo de ahorro",
  "intro": "Dinos cuánto quieres reunir, cuánto tienes ya y en cuánto tiempo, y te decimos cuánto apartar cada mes y cada día. La tabla muestra año a año cuánto habrás aportado y cuánto pone la rentabilidad.",
  "art": [
   ("¿Cómo se calcula el ahorro mensual necesario?",
    "Primero se calcula en cuánto se convertirá tu ahorro actual con la rentabilidad indicada. Lo que falte hasta la meta se reparte en aportaciones mensuales iguales que también generan rentabilidad, usando la fórmula de una renta periódica."),
   ("Ideas para cumplir tu objetivo",
    "Programa una transferencia automática el día que cobras, guarda el dinero en una cuenta separada y, si el plazo es superior a cinco años, valora productos con algo más de rentabilidad. Para plazos cortos prioriza la seguridad: una cuenta remunerada o un depósito."),
   ("El plazo importa más que la rentabilidad",
    "Empezar antes reduce el esfuerzo mucho más que buscar un punto más de rentabilidad. Para reunir 50.000 € partiendo de 5000 € al 4 %, hay que ahorrar 381,85 € al mes en 8 años, pero solo 166,19 € al mes en 15 años; en ese caso la rentabilidad pone 15.085 € en lugar de 8342 €. Con metas cercanas el efecto es pequeño: juntar 10.000 € en 3 años al 2 % pide 269,76 € al mes, y la rentabilidad solo aporta 289 €."),
   ("Ejemplo práctico",
    "Si quieres reunir 50.000 € en 8 años, ya tienes 5.000 € ahorrados y esperas un 4 % anual, necesitas apartar 381,85 € al mes, unos 12,55 € al día. Aportarás unos 41.658 € y la rentabilidad pondrá los 8.342 € restantes. Sin rentabilidad tendrías que ahorrar 468,75 € al mes."),
  ],
  "faq": [
   ("¿Cuánto tengo que ahorrar al mes para juntar 20.000 €?", "Depende del plazo: en 5 años, partiendo de cero y con un 3 % anual, unos 309,37 € al mes; sin rentabilidad, 333,33 €."),
   ("¿Qué rentabilidad pongo?", "Para metas de menos de cinco años, la de una cuenta o depósito sin riesgo, o directamente 0 %. Para plazos largos puedes usar una estimación prudente, sabiendo que la de la bolsa no está garantizada."),
   ("¿Tengo en cuenta la inflación?", "Si tu meta es un precio futuro (una entrada de vivienda, un coche), súbela con la inflación esperada antes de calcular. La calculadora de inflación te dice cuánto costará dentro de unos años."),
   ("¿Qué hago si no llego a la cuota necesaria?", "Hay tres palancas: alargar el plazo, bajar la meta o aumentar el ahorro inicial. Prueba cada una en la calculadora para ver cuál te cuesta menos."),
  ]},
 "jubilacion": {
  "title": "Calculadora de libertad financiera (FIRE) con la regla del 4 %",
  "desc": "Calculadora de libertad e independencia financiera: con la regla del 4 %, 24.000 al año de gasto piden 600.000 invertidos. Calcula cuántos años te faltan.",
  "h1": "Calculadora de libertad financiera e independencia (FIRE)",
  "intro": "Con la regla del 4 %, para la libertad financiera necesitas 25 veces tu gasto anual invertido: si gastas 24.000 al año, 600.000. Esta calculadora de libertad financiera te dice cuánto patrimonio necesitas para vivir de tus inversiones y cuántos años tardarás en conseguirlo: con 30.000 ya invertidos, 800 al mes y un 5 % de rentabilidad real, unos 25,5 años.",
  "art": [
   ("¿Qué es la regla del 4 %?",
    "Según estudios históricos con carteras de bolsa y bonos (Bengen, 1994, y el llamado estudio Trinity), retirar cada año un 4 % del patrimonio inicial, ajustado por inflación, resistió unos 30 años en casi todos los periodos analizados. Por eso el objetivo suele fijarse en 25 veces el gasto anual."),
   ("¿Qué rentabilidad debo poner?",
    "Usa la rentabilidad real, es decir, la esperada menos la inflación. Así el gasto anual que indicas está en dinero de hoy. Si tu jubilación puede durar más de 30 años, una tasa de retiro del 3 al 3,5 % es más prudente."),
   ("Qué no incluye",
    "El cálculo no incluye impuestos ni pensiones públicas. Si cuentas con una pensión, resta su importe anual del gasto deseado para estimar solo lo que deben cubrir tus inversiones."),
   ("Ejemplo práctico",
    "Para gastar 24.000 € al año con una tasa de retiro del 4 % necesitas 600.000 € invertidos. Si hoy tienes 30.000 € y aportas 800 € al mes con una rentabilidad real del 5 %, tardarías unos 25,5 años en llegar."),
  ]},
 "inflacion": {
  "title": "Calculadora de inflación: cuánto valdrá tu dinero en el futuro",
  "desc": "Calculadora de inflación: mira cuánto poder adquisitivo pierde tu dinero con los años y cuánto necesitarás para comprar lo mismo que hoy. Gratis, año a año.",
  "h1": "Calculadora de inflación",
  "intro": "Con una inflación del 3 % anual, 10.000 € guardados sin invertir compran dentro de 10 años lo que hoy cuesta 7.441 €: pierden un 25,6 % de su valor. Pon tu cantidad, la inflación que esperas y los años para ver cuánto poder de compra pierdes y cuánto te costará lo mismo que hoy.",
  "art": [
   ("¿Cómo afecta la inflación a mis ahorros?",
    "Si los precios suben un 3 % al año, con la misma cantidad comprarás cada año un poco menos. El valor real de una cantidad dentro de n años es X / (1 + π)^n, donde π es la inflación anual. El número de tu cuenta no baja; baja lo que puedes hacer con él."),
   ("Cuánto cambia según la inflación",
    "Para 10.000 € a 10 años: con un 2 % conservan 8.203 € de poder de compra; con un 3 %, 7.441 €; con un 5 %, 6.139 €. El plazo pesa igual: al 2 %, que es el objetivo del Banco Central Europeo a medio plazo, en 20 años quedan 6.730 €. Si no sabes qué inflación poner, haz el cálculo con un 2 % y con un 4 % y quédate con el rango."),
   ("¿Cómo protegerme?",
    "Para no perder poder adquisitivo, tu dinero necesita una rentabilidad, después de impuestos, al menos igual a la inflación. Lo habitual es dejar en efectivo el fondo de emergencia y buscar rentabilidad para el resto según el plazo: cuentas remuneradas o depósitos para pocos años, inversión diversificada para plazos largos, aceptando que puede haber años malos."),
   ("Rentabilidad real: el dato que importa",
    "Si una cuenta te da un 2 % y los precios suben un 3 %, no ganas un 2 %: pierdes poder de compra. La rentabilidad real se calcula dividiendo, (1 + rentabilidad) ÷ (1 + inflación) − 1; en este caso, −0,97 %. Restar los dos porcentajes da una aproximación rápida."),
   ("También te afecta en el sueldo y en las deudas",
    "Un sueldo de 2.000 € que no sube en 10 años con una inflación del 3 % equivale al final a 1.488 € de hoy; para quedarte igual tendrías que cobrar 2.688 €. Con una deuda a tipo fijo pasa lo contrario: la cuota no cambia y, si tu sueldo sube con los precios, cada año pesa menos."),
   ("Ejemplo práctico",
    "Con una inflación del 3 % anual, 1.000 € de hoy solo comprarán lo que hoy cuestan 554 € dentro de 20 años: una pérdida de poder adquisitivo del 44,6 %. Para comprar lo mismo que hoy necesitarás unos 1.806 €."),
  ],
  "faq": [
   ("¿Cuánto valdrán 10.000 € dentro de 20 años?", "Con un 2 % de inflación, 6.730 € de hoy; con un 3 %, 5.537 €."),
   ("¿En cuánto tiempo se duplican los precios?", "Divide 72 entre la inflación: con un 3 %, unos 24 años; con un 6 %, 12."),
   ("¿Qué diferencia hay entre inflación e IPC?", "La inflación es la subida general de los precios. El IPC es el índice con el que se mide: sigue el coste de una cesta de productos y servicios de consumo, y lo publica cada mes el organismo de estadística de cada país."),
   ("¿Sirve para saber cuánto valía el dinero en el pasado?", "Solo de forma aproximada, si pones la inflación media de esos años. Para una cifra exacta hace falta el índice oficial de las dos fechas, que es como se actualizan rentas y pensiones."),
   ("¿Es mala una inflación baja?", "Una subida moderada y estable es lo que buscan los bancos centrales. El problema para el ahorrador es dejar el dinero muchos años sin ningún rendimiento."),
  ]},
 "rentabilidad": {
  "title": "Calculadora de rentabilidad y CAGR de una inversión",
  "desc": "Calcula la rentabilidad total (ROI) y la rentabilidad anual compuesta (CAGR) de tu inversión, incluidos los dividendos, y en cuánto tiempo se duplicaría.",
  "h1": "Calculadora de rentabilidad y CAGR",
  "intro": "Calcula qué rentabilidad anual has obtenido de verdad con una inversión de varios años.",
  "art": [
   ("Diferencia entre ROI y CAGR",
    "El ROI es la ganancia total dividida entre lo invertido. Un 71 % en 5 años suena muy bien, pero no se puede comparar con una inversión a 2 años. El CAGR lo convierte en un porcentaje anual compuesto: CAGR = (valor final / valor inicial)^(1/años) − 1."),
   ("¿Incluyo los dividendos?",
    "Sí. Suma los dividendos o intereses cobrados para medir la rentabilidad total. Si los reinvertiste, ya están dentro del valor actual y debes dejar el campo de dividendos a cero."),
   ("Ejemplo práctico",
    "Si invertiste 10.000 €, cobraste 600 € de dividendos y cinco años después la inversión vale 16.500 €, tu ganancia es de 7.100 €: un 71 % en total, que equivale a un 11,33 % anual compuesto. A ese ritmo el dinero se duplica en unos 6,5 años."),
  ],
  "faq": [
   ("¿Cómo se calcula la rentabilidad de una inversión?", "Rentabilidad total = (valor final + dividendos − inversión inicial) / inversión inicial. Con 10.000 € que se convierten en 16.500 € y 600 € de dividendos, la rentabilidad es del 71 %."),
   ("¿Qué es el CAGR?", "La tasa de crecimiento anual compuesta: el porcentaje que, repetido cada año, lleva del valor inicial al final. En el ejemplo anterior, un 11,33 % anual durante 5 años."),
   ("¿Por qué no divido el 71 % entre 5 años?", "Porque la rentabilidad se acumula: el 14,2 % anual de la división simple sobrestima lo que has ganado cada año. El CAGR tiene en cuenta que cada año ganas sobre lo ganado antes."),
   ("¿Y si hice aportaciones durante esos años?", "Esta calculadora supone una sola inversión inicial. Con aportaciones en distintas fechas, la medida correcta es la rentabilidad ponderada por el dinero (TIR), que tiene en cuenta cuándo entró cada euro."),
   ("¿Cuenta la inflación?", "No: el resultado es una rentabilidad nominal. Para saber cuánto has ganado en poder de compra, resta aproximadamente la inflación media de esos años."),
  ]},
 "cagr": {
  "title": "Calculadora CAGR: tasa de crecimiento anual compuesto",
  "desc": "Calculadora CAGR gratis: con el valor inicial, el final y los años obtienes la tasa de crecimiento anual compuesto, la tabla año a año y la media simple.",
  "h1": "Calculadora CAGR (tasa de crecimiento anual compuesto)",
  "intro": "El CAGR o tasa de crecimiento anual compuesto se calcula como (valor final ÷ valor inicial)^(1 ÷ años) − 1: si algo pasa de 20.000 a 31.500 en 4 años, ha crecido un 12,03 % anual compuesto, aunque la media simple daría un 14,37 %. Esta calculadora CAGR sirve para inversiones, ventas, ingresos, clientes o cualquier cifra que cambie con los años: admite años y meses, caídas (CAGR negativo), proyecta los años siguientes y calcula qué tasa te haría falta para llegar a un objetivo.",
  "art": [
   ("Qué es el CAGR y para qué sirve",
    "CAGR son las siglas en inglés de compound annual growth rate. Es el porcentaje que, aplicado igual todos los años y sobre lo acumulado, lleva exactamente del primer valor al último. No describe lo que pasó cada año, sino el ritmo constante equivalente, y por eso permite comparar cosas que duran distinto: una inversión que ganó un 40 % en 3 años y otra que ganó un 60 % en 6, las ventas de dos tiendas, el número de clientes de una empresa o la subida del precio de la vivienda en una ciudad. Si una cifra pasa de 100 a 200 en 5 años, su CAGR es del 14,87 %."),
   ("Cómo se calcula el CAGR paso a paso",
    "Divide el valor final entre el inicial, eleva el resultado a 1 entre el número de años y réstale 1. Con 20.000 y 31.500 en 4 años: 31.500 ÷ 20.000 = 1,575; 1,575 elevado a 0,25 da 1,1203; restando 1 queda 0,1203, un 12,03 %. Los años cuentan los periodos que hay entre los dos valores, no las fechas: de 2022 a 2026 hay 4. Si el periodo no son años justos, se usan decimales: 3 años y 6 meses son 3,5. En una hoja de cálculo, la fórmula es =POTENCIA(final/inicial; 1/años) − 1."),
   ("CAGR frente a la media simple",
    "La media simple divide el crecimiento total entre los años y siempre sale igual o por encima del CAGR, porque no tiene en cuenta que cada año se crece sobre lo ya ganado. En el ejemplo, 57,5 % entre 4 años da un 14,37 %, y si de verdad crecieras un 14,37 % cada año acabarías en 34.226, no en 31.500: la última columna de la tabla enseña esa diferencia. Pasa algo parecido con la media de los rendimientos de cada año: un año de +50 % y otro de −50 % hacen una media del 0 %, pero 100 se queda en 75, y el CAGR real es del −13,40 %."),
   ("CAGR negativo y lo que el CAGR no dice",
    "Si el valor final es menor que el inicial, el CAGR es negativo y mide la caída anual: de 50.000 a 30.000 en 3 años y medio es un −13,58 % al año. No se puede calcular si el valor inicial es cero o negativo, ni cuando la cifra cambia de signo, como unas pérdidas que se convierten en beneficios. Tampoco refleja los altibajos del camino ni el dinero que se añade o se retira por el medio: con aportaciones en distintas fechas hay que usar la TIR, que está en la calculadora de VAN y TIR, y para una inversión con dividendos cobrados, la calculadora de rentabilidad."),
   ("Ejemplo práctico",
    "Las ventas de un negocio pasan de 20.000 € a 31.500 € en 4 años. El crecimiento total es del 57,50 % y el CAGR, del 12,03 % al año (un 0,95 % al mes); la media simple, del 14,37 %, se pasa en 2,35 puntos. Al ritmo del CAGR las ventas habrían sido de 22.405 € el primer año, 25.100 € el segundo, 28.118 € el tercero y 31.500 € el cuarto, y a ese ritmo se duplican en 6,1 años. Si se mantiene 3 años más, llegarían a 44.286 €; para alcanzar 50.000 € harían falta 4,07 años, o un CAGR del 16,65 % para lograrlo en 3."),
  ],
  "faq": [
   ("¿Qué es un buen CAGR?", "No hay una cifra válida para todo: compáralo con la inflación de esos mismos años y con el CAGR de otras opciones en el mismo periodo. Un CAGR del 3 % con una inflación media del 3 % es un crecimiento real nulo."),
   ("¿El CAGR puede ser negativo?", "Sí: cuando el valor final es menor que el inicial. Un −10 % de CAGR quiere decir que, de media compuesta, la cifra ha perdido un 10 % cada año."),
   ("¿Qué diferencia hay entre el CAGR y la TIR?", "El CAGR solo usa el valor inicial, el final y el tiempo. La TIR tiene en cuenta además cada entrada y salida de dinero con su fecha; sin aportaciones ni retiradas, las dos coinciden."),
   ("¿Cómo calculo el CAGR de un periodo con meses?", "Pasa los meses a fracción de año: 2 años y 9 meses son 2,75. En la calculadora puedes poner los años y los meses en casillas separadas."),
   ("¿Es lo mismo el CAGR que la TAE?", "Las dos son tasas anuales compuestas, pero la TAE es lo que un producto dice que paga según sus condiciones, y el CAGR mide lo que ocurrió de verdad entre dos valores."),
  ]},
 "roi": {
  "busqueda": "calculadora roi",
  "title": "Calculadora ROI: retorno de la inversión, anualizado y escenarios",
  "desc": "Calculadora ROI gratis: con la inversión, los costes y los ingresos sabes tu ROI, el ROI anualizado, el beneficio neto y cuánto ingresar para el ROI que buscas.",
  "h1": "Calculadora ROI (retorno de la inversión)",
  "intro": "El ROI se calcula como (ingresos − coste total) ÷ coste total: si inviertes 10.000 €, gastas otros 500 y recuperas 13.500, tu ROI es del 28,57 %. Con esta calculadora ROI escribe lo que pusiste, los costes añadidos, lo que recuperaste y cuántos meses pasaron: verás el beneficio neto, el ROI total y anualizado, los ingresos que necesitas para no perder o para llegar a tu objetivo, y una tabla con ingresos un 10, 20 y 30 % mayores o menores.",
  "art": [
   ("Qué es el ROI y cómo se calcula",
    "ROI son las siglas en inglés de return on investment, retorno de la inversión. Mide cuánto ganas o pierdes por cada unidad que pones, en porcentaje: un ROI del 25 % quiere decir que por cada 100 invertidos has recuperado 125. La fórmula es ROI = (ingresos − costes) ÷ costes × 100. Lo importante es meter en los costes todo lo que has pagado para conseguir esos ingresos (comisiones, impuestos, reformas, publicidad, horas pagadas) y en los ingresos todo lo que has cobrado, incluidos los dividendos, alquileres o intereses que hayas recibido por el camino."),
   ("ROI total frente a ROI anualizado",
    "El ROI total no dice cuánto tiempo has tardado, y no es lo mismo ganar un 28,57 % en 18 meses que en 6. El ROI anualizado lo convierte en un porcentaje por año con interés compuesto: (ingresos ÷ coste)^(12 ÷ meses) − 1. Con los datos del ejemplo, 18 meses dan un 18,24 % al año; si el mismo resultado llegara en 6 meses, sería un 65,31 % anual. Para comparar una inversión con un depósito, un fondo o la inflación, usa siempre el anualizado."),
   ("ROI de una campaña de marketing, de un piso o de una acción",
    "En marketing, el ROI se calcula con el beneficio que deja la campaña, no con las ventas: si gastas 2000 € en publicidad y las ventas atribuidas dejan 2600 € de margen, el ROI es del 30 %. Si solo divides las ventas entre el gasto obtienes el ROAS, que siempre sale más alto. En un piso comprado por 150.000 € con 15.000 € de gastos y vendido por 190.000 € cinco años después, el ROI es del 15,15 % en total, pero solo un 2,86 % al año. En acciones se suman los dividendos cobrados al precio de venta y se restan las comisiones."),
   ("Lo que el ROI no tiene en cuenta",
    "El ROI no distingue cuándo entra o sale cada pago: si hiciste aportaciones en distintas fechas o cobraste rentas cada mes, la medida correcta es la TIR, que está en la calculadora de VAN y TIR. Tampoco mide el riesgo: un 20 % en algo que podía hacerte perder la mitad no vale lo mismo que un 20 % casi seguro. Y no descuenta la inflación ni los impuestos que pagarás sobre el beneficio, salvo que los incluyas en los costes."),
   ("Ejemplo práctico",
    "Inviertes 10.000 €, tienes 500 € de otros costes y al cabo de 18 meses recuperas 13.500 €. El coste total es de 10.500 € y el beneficio neto, de 3000 €: (13.500 − 10.500) ÷ 10.500 = 28,57 % de ROI. Anualizado es un 18,24 % (un 1,41 % al mes) y recuperas 1,29 veces lo invertido. Para no perder dinero necesitabas ingresar 10.500 €, y para un ROI del 50 %, 15.750 €. Si los ingresos hubieran sido un 20 % menores (10.800 €), el ROI habría bajado al 2,86 %; un 30 % menos (9450 €) habría sido una pérdida del 10 %."),
  ],
  "faq": [
   ("¿Cuál es la fórmula del ROI?", "ROI = (ingresos − coste total) ÷ coste total × 100. Con 13.500 de ingresos y 10.500 de coste: 3000 ÷ 10.500 = 28,57 %."),
   ("¿Qué es un buen ROI?", "Depende del plazo y del riesgo. Compara el ROI anualizado con lo que te daría una alternativa segura en el mismo tiempo (un depósito o letras del Tesoro) y con la inflación: si no las supera, el riesgo no ha compensado."),
   ("¿Qué diferencia hay entre ROI, ROE y ROA?", "El ROI mide el retorno de una inversión concreta frente a su coste. El ROE mide el beneficio de una empresa frente a sus fondos propios y el ROA, frente a todos sus activos: son ratios de empresa, no de una inversión puntual."),
   ("¿El ROI puede ser negativo?", "Sí: cuando recuperas menos de lo que te ha costado. Un ROI del −100 % significa que lo has perdido todo."),
   ("¿Cómo calculo el ROI de 3 años?", "Divide el beneficio entre el coste para el ROI total y anualízalo con (ingresos ÷ coste)^(1 ÷ 3) − 1. Un 50 % en 3 años equivale a un 14,47 % anual compuesto."),
   ("¿Qué diferencia hay entre ROI y ROAS?", "El ROAS divide las ventas entre el gasto en publicidad; el ROI resta además el coste de lo vendido y los demás gastos. Un ROAS de 3 puede ser un ROI negativo si el margen es pequeño."),
  ]},
 "valor-presente": {
  "busqueda": "calculadora valor presente",
  "title": "Calculadora de valor presente: valor actual de un cobro o una renta",
  "desc": "Calculadora de valor presente gratis: cuánto vale hoy una cantidad futura o una serie de pagos con tu tasa de descuento, con factor de descuento y tabla por años.",
  "h1": "Calculadora de valor presente",
  "intro": "El valor presente es lo que vale hoy un dinero que cobrarás más adelante: 10.000 dentro de 10 años, descontados al 5 % anual, valen hoy 6139,13, porque esa es la cantidad que, invertida al 5 %, se convierte en 10.000. Con esta calculadora de valor presente escribe el valor futuro, la tasa y el plazo, y si quieres un pago fijo cada año, y verás el valor actual, el factor de descuento y cómo cambia según el año en que cobres.",
  "art": [
   ("Fórmula del valor presente",
    "VP = VF ÷ (1 + i)^n, donde VF es el valor futuro, i la tasa de descuento de cada periodo y n el número de periodos. Es la operación inversa del interés compuesto: si 6139,13 al 5 % durante 10 años se convierten en 10.000, el valor presente de 10.000 a 10 años y al 5 % son 6139,13. El número 1 ÷ (1 + i)^n se llama factor de descuento: 0,613913 en este caso, lo que quiere decir que cada unidad que cobres dentro de 10 años vale hoy algo más de 61 céntimos. Si la tasa viene como nominal con capitalización mensual, primero se pasa a efectiva anual: un 5 % nominal mensual es un 5,1162 % efectivo, y el valor presente baja a 6071,61."),
   ("Valor presente de una renta o serie de pagos",
    "Cuando en lugar de un único cobro hay una cantidad fija cada año, cada pago se descuenta por separado y se suman: VP = P × (1 − (1 + i)^−n) ÷ i. Es la fórmula de las rentas, la misma que usan los bancos para calcular cuánto te prestan por una cuota o cuánto vale hoy una pensión o un alquiler. Con 500 al año durante 10 años al 5 % salen 3860,87. Si además al final recibes 10.000, el total vale hoy exactamente 10.000: es lo que pasa con un bono de 10.000 que paga un cupón del 5 % cuando el mercado también pide un 5 %."),
   ("Qué tasa de descuento usar",
    "Depende de para qué lo calcules. Para comparar un cobro futuro con tener el dinero ya, usa la rentabilidad que podrías conseguir sin riesgo en el mismo plazo, como la de un depósito o la deuda pública. Para saber cuánto poder de compra tendrá ese dinero, usa la inflación esperada: 10.000 dentro de 10 años con un 2,5 % de inflación equivalen a 7811,98 de hoy. En un proyecto de empresa se usa el coste del capital o la rentabilidad mínima que se exige, y si hay varios flujos distintos lo adecuado es el VAN. Cuanto mayor sea la tasa, menos vale hoy el dinero futuro."),
   ("Ejemplo práctico",
    "Te ofrecen cobrar 10.000 dentro de 10 años o una cantidad hoy. Si puedes invertir al 5 % anual, el valor presente de esos 10.000 es de 6139,13: cualquier oferta mayor hoy te conviene más. Si además del pago final te dieran 500 cada año, el valor presente subiría a 10.000 justos (6139,13 + 3860,87). Y al revés: 1000 de hoy, al 5 % durante 10 años, serán 1628,89."),
  ],
  "faq": [
   ("¿Qué es el valor presente?", "Lo que vale hoy una cantidad que se cobrará o pagará en el futuro, una vez descontado el interés que podría ganar ese dinero mientras tanto."),
   ("¿Cuál es la fórmula del valor presente?", "VP = VF ÷ (1 + i)^n. Con 10.000 a 10 años y al 5 %: 10.000 ÷ 1,05^10 = 6139,13."),
   ("¿Qué diferencia hay entre valor presente y valor futuro?", "Son la misma operación al revés: el valor futuro capitaliza una cantidad de hoy con interés compuesto y el valor presente descuenta una cantidad futura hasta hoy."),
   ("¿Qué diferencia hay entre valor presente y VAN?", "El valor presente descuenta uno o varios cobros. El VAN (valor actual neto) suma los valores presentes de todos los cobros y pagos de un proyecto, incluida la inversión inicial, para saber si gana o pierde valor."),
   ("¿Cómo afecta la inflación al valor presente?", "Si usas la inflación como tasa, el valor presente te dice cuánto poder de compra de hoy tendrá ese dinero: con un 3 % anual, 10.000 dentro de 10 años equivalen a 7440,94 de hoy."),
  ]},
 "salario-por-hora": {
  "busqueda": "calculadora salario por hora",
  "title": "Calculadora de salario por hora: de mensual o anual a hora",
  "desc": "Calculadora de salario por hora gratis: pasa tu sueldo mensual, anual, semanal o quincenal a precio por hora y por día, con pagas extra y días libres pagados.",
  "h1": "Calculadora de salario por hora",
  "intro": "Para sacar el salario por hora se divide el sueldo anual entre las horas de trabajo del año: con 2000 al mes en 12 pagas y 40 horas a la semana son 24.000 ÷ 2080 = 11,54 por hora. Con esta calculadora de salario por hora escribe tu sueldo, cada cuánto lo cobras, tus pagas y tus horas semanales, y verás tu precio por hora, por día y por semana, y lo que ganas por cada hora que de verdad trabajas si descuentas vacaciones y festivos.",
  "art": [
   ("Cómo pasar el sueldo mensual a salario por hora",
    "El error más común es dividir el sueldo del mes entre 160 horas (4 semanas de 40). Un año tiene 52 semanas, no 48, así que un mes medio tiene 173,33 horas de jornada completa. Lo correcto es pasar primero el sueldo a anual (mensual × número de pagas) y dividirlo entre horas semanales × 52. Con 2000 al mes: 24.000 ÷ 2080 = 11,54, y no 12,50. Si cobras por semana, multiplica por 52; si cobras por quincena, por 24."),
   ("Pagas extra: 12 o 14 pagas",
    "En España muchos convenios reparten el sueldo en 14 pagas, con dos extra en verano y Navidad. Si escribes la nómina normal de un mes y tienes las extras aparte, pon 14 pagas: 2000 al mes en 14 pagas son 28.000 al año y 13,46 por hora. Si las pagas extra van prorrateadas en la nómina, ya están dentro del sueldo mensual y debes poner 12. En México y otros países se cobran 12 meses más prestaciones como el aguinaldo, que se pueden sumar al sueldo anual si quieres el valor completo de la hora."),
   ("Hora de contrato y hora realmente trabajada",
    "Las vacaciones y los festivos se cobran aunque no se trabajen. El salario por hora de contrato no cambia, pero lo que ganas por cada hora que de verdad pasas trabajando sube: con 22 días laborables de vacaciones y 14 festivos (36 días) y 40 horas semanales trabajas 1792 horas al año en lugar de 2080. Con 28.000 al año, la hora trabajada sale a 15,63 en lugar de 13,46. Es la cifra útil para comparar con un trabajo por cuenta propia o con un empleo a tiempo parcial, y para saber cuánto pedir por hora si dejas de ser asalariado. Para convertir tu horario de entrada y salida en horas semanales, usa la calculadora de horas trabajadas."),
   ("Ejemplo práctico",
    "Cobras 2000 al mes en 12 pagas y trabajas 40 horas a la semana: 24.000 al año, 2080 horas y 11,54 por hora; un día de 8 horas vale 92,31 y una semana, 461,54. Si tu empresa te paga 14 pagas de 2000, la hora sube a 13,46. Y si además tienes 36 días libres pagados, ganas 15,63 por cada hora realmente trabajada. Cada hora más de jornada a la semana sin subir el sueldo baja tu hora de contrato unos 28 céntimos."),
  ],
  "faq": [
   ("¿Cómo calculo mi salario por hora?", "Sueldo anual ÷ (horas a la semana × 52). Con 1800 al mes en 12 pagas y 40 horas: 21.600 ÷ 2080 = 10,38 por hora."),
   ("¿Cuántas horas tiene un mes de trabajo?", "Con 40 horas semanales, 173,33 horas de media (40 × 52 ÷ 12), no 160. Con 37,5 horas, 162,5."),
   ("¿Cuánto es 1500 al mes por hora?", "Con 40 horas a la semana y 12 pagas, 8,65 por hora. Con 14 pagas de 1500, 10,10 por hora."),
   ("¿El salario por hora es bruto o neto?", "Esta calculadora da el bruto. Para el neto, calcula antes tu sueldo neto con la calculadora de tu país y escribe ese neto como sueldo."),
   ("¿Cómo paso un precio por hora a sueldo mensual?", "Multiplícalo por las horas semanales y por 52, y divide entre 12: 12 por hora con 40 horas son 2080 al mes de media."),
  ]},
 "calcular-tin": {
  "busqueda": "calcular interes prestamo",
  "title": "Calcular interés de un préstamo: TIN y TAE desde la cuota",
  "desc": "Calcula el interés de un préstamo a partir del importe, la cuota y el plazo: TIN, TAE con comisiones, intereses totales y cuadro por años. Gratis.",
  "h1": "Calcular el interés de un préstamo desde la cuota (TIN y TAE)",
  "intro": "Para calcular el interés de un préstamo solo necesitas tres datos: lo que te prestan, la cuota y el número de cuotas. Si te dan 10.000 y pagas 60 cuotas de 200, el préstamo tiene un TIN del 7,42 % y una TAE del 7,68 %, que sube al 8,13 % con una comisión de apertura del 1 %. Escribe tus cifras y verás el tipo de interés que te cobran de verdad, los intereses totales, el coste con comisiones y cuánto devuelves cada año.",
  "art": [
   ("Por qué calcular el tipo desde la cuota",
    "Muchas ofertas anuncian sobre todo la cuota: «10.000 por 200 al mes». Es la cifra que más importa al bolsillo, pero no dice si el préstamo es caro. El tipo de interés sí permite comparar: dos préstamos con la misma cuota pueden costar muy distinto si uno dura 48 meses y otro 60. También sirve con un préstamo que ya tienes, cuando no recuerdas el tipo o tienes un préstamo entre particulares o una compra a plazos en la que solo te dijeron la cuota. No hay una fórmula directa para despejar el tipo, así que la calculadora lo busca por aproximaciones sucesivas hasta que la cuota del sistema francés coincide con la tuya al céntimo."),
   ("TIN y TAE: qué es cada uno",
    "El TIN (tipo de interés nominal) es el interés anual que se aplica a lo que debes, repartido entre los 12 meses: con un TIN del 7,42 % se cobra un 0,62 % al mes sobre el capital pendiente. La TAE (tasa anual equivalente) expresa ese coste como si los intereses se acumularan una vez al año, y además suma las comisiones y gastos obligatorios. Por eso la TAE siempre es igual o mayor que el TIN cuando pagas cada mes. Para comparar ofertas, mira la TAE; para saber cuánto interés pagas cada mes sobre lo que debes, el TIN."),
   ("Cómo pesan las comisiones",
    "Una comisión de apertura no cambia la cuota, pero reduce lo que recibes de verdad: con 10.000 y un 1 %, cobras 9900 y devuelves lo mismo que si te hubieran dado 10.000. Por eso la TAE con comisiones del ejemplo pasa del 7,68 % al 8,13 %. Cuanto más corto es el préstamo, más sube la TAE por la misma comisión, porque se reparte entre menos meses. Los seguros que contratas aparte no entran en este cálculo; si el prestamista los exige, suma su coste mensual a la cuota para ver el tipo real."),
   ("Ejemplo práctico",
    "Te prestan 10.000 a devolver en 60 cuotas mensuales de 200, con una comisión de apertura del 1 % (100). En total pagas 12.000 en cuotas: 2000 son intereses. El tipo que hace cuadrar esas cuotas es un 0,62 % al mes, un TIN del 7,42 % y una TAE del 7,68 %; con la comisión, la TAE es del 8,13 % y el coste total sube a 2100. El primer año pagas 2400, de los que 684,44 son intereses y 1715,56 capital; el último año, solo 93,74 de intereses."),
  ],
  "faq": [
   ("¿Cómo calculo el interés de un préstamo si sé la cuota?", "Necesitas el importe, la cuota y el número de cuotas. El tipo es el que hace que el valor actual de las cuotas iguale el importe; no se despeja con una fórmula, así que se busca por tanteo. Esta calculadora lo hace al instante."),
   ("¿Cuánto interés pago en un préstamo de 10.000 a 5 años?", "Depende del tipo: al 7,42 % de TIN, con cuotas de 200, pagas 2000 de intereses. Al 5 % serían unos 1323, con una cuota de 188,71."),
   ("¿Qué diferencia hay entre TIN y TAE?", "El TIN es el interés que se aplica sobre lo que debes; la TAE añade el efecto de pagar cada mes y las comisiones obligatorias. Para comparar préstamos, usa la TAE."),
   ("¿Qué pasa si la cuota no llega a devolver el préstamo?", "Si las cuotas suman menos que el importe, no hay ningún tipo de interés que las haga cuadrar: el préstamo no se devolvería. La calculadora te avisa y te dice la cuota mínima sin intereses."),
   ("¿Sirve para hipotecas?", "Sí, con cuota fija: 150.000 en 360 cuotas de 700 equivalen a un TIN del 3,81 % y una TAE del 3,88 %. En una hipoteca variable, calcula con la cuota actual y el plazo que queda."),
  ]},
 "contador-de-dias": {
  "busqueda": "contador de dias",
  "title": "Contador de días entre fechas: naturales, hábiles e intereses",
  "desc": "Contador de días gratis: cuántos días hay entre dos fechas, cuántos son hábiles de lunes a viernes, semanas, meses y el interés que generan esos días.",
  "h1": "Contador de días entre dos fechas",
  "intro": "Del 1 de enero al 30 de junio de 2027 hay 180 días, de los que 128 son de lunes a viernes. Con este contador de días escribe las dos fechas y verás los días naturales, los hábiles, los sábados y domingos, el plazo en semanas y en meses, el desglose mes a mes y, si pones un importe y un interés anual, cuánto interés generan esos días en base 365 y en base 360.",
  "art": [
   ("Contar el día inicial o no",
    "Es la duda que más errores provoca. En un plazo se cuenta desde el día siguiente al de partida: si un préstamo empieza el 1 de junio y termina el 30, ha durado 29 días, que es lo que da la resta entre las dos fechas. Si lo que quieres saber es cuántos días ocupa algo con los dos extremos dentro (una estancia, unas vacaciones, un contrato del 1 al 30), son 30: pon un 1 en «Contar también el día inicial». La diferencia es siempre de un día, pero en una factura de intereses o en la fecha de un vencimiento ese día importa."),
   ("Días hábiles y festivos",
    "El contador separa los días de lunes a viernes de los sábados y domingos, recorriendo el calendario día a día. No descuenta festivos porque cada país, cada región y cada ciudad tiene los suyos y cambian cada año. Si tu plazo es en días hábiles, resta tú los festivos que caen en medio: en el ejemplo, el 1 de enero es viernes y está contado como hábil, así que en un país donde es fiesta habría 127. Ojo también con lo que cada norma llama hábil: en algunos plazos administrativos el sábado es inhábil y en otros no, y los plazos fijados en meses se cuentan de fecha a fecha, no sumando 30 días."),
   ("Meses, semanas y años",
    "Los meses no tienen todos la misma longitud, así que el contador los cuenta de fecha a fecha: del 15 de enero al 15 de abril son 3 meses exactos aunque solo haya 90 días, y del 31 de enero al 28 de febrero es 1 mes porque febrero no tiene día 31. Las semanas son el número de días entre 7, con los días que sobran, y los años, los días entre 365,25 para tener en cuenta los bisiestos. Con fechas que abarcan más de dos años, la tabla resume por años en lugar de por meses."),
   ("Intereses por días: base 365 o 360",
    "Los intereses de depósitos, préstamos, pagarés o recargos se calculan muchas veces por días con interés simple: capital × tasa anual × días ÷ base. Con base 365 (año natural) 10.000 al 5 % durante 180 días generan 246,58; con base 360 (año comercial, frecuente en préstamos y en algunos mercados) son 250,00, porque cada día pesa un poco más. Comprueba en el contrato qué base usa tu entidad: en un año completo la diferencia es de 1,4 % de los intereses."),
   ("Ejemplo práctico",
    "Del viernes 1 de enero al miércoles 30 de junio de 2027, sin contar el día inicial: 180 días naturales, 128 de lunes a viernes, 26 sábados y 26 domingos, 25 semanas y 5 días, 5 meses y 29 días. Por meses: enero 30 días (20 hábiles, porque el día 1 no se cuenta), febrero 28 (20), marzo 31 (23), abril 30 (22), mayo 31 (21) y junio 30 (22). Si cuentas también el 1 de enero salen 181 días, 129 hábiles y 6 meses justos. Con 10.000 al 5 % anual, esos 180 días dan 246,58 de interés en base 365 y 250,00 en base 360."),
  ],
  "faq": [
   ("¿Cuántos días hay entre dos fechas?", "Resta la fecha inicial de la final: del 1 de enero al 30 de junio de 2027 son 180 días. Si cuentas los dos extremos, súmale uno (181)."),
   ("¿Cuántos días hábiles hay en un mes?", "Entre 20 y 23 de lunes a viernes, según en qué día de la semana empiece y cuántos días tenga. Marzo de 2027 tiene 23; febrero de 2027, 20. Después resta los festivos de tu calendario."),
   ("¿Cuántos días tiene un año?", "365, y 366 en los bisiestos (2028 es el próximo). Un año tiene 52 semanas y uno o dos días más."),
   ("¿Cuántos días son 6 meses?", "Depende de los meses: del 1 de enero al 1 de julio de 2027 son 181 días; del 1 de julio al 1 de enero, 184. Por eso los plazos en meses se cuentan de fecha a fecha."),
   ("¿Cómo calculo los intereses de unos días?", "Capital × tasa anual × días ÷ 365 (o ÷ 360 si el contrato usa año comercial). 5000 al 4 % durante 90 días son 49,32 en base 365."),
  ]},
 "presupuesto-50-30-20": {
  "title": "Regla 50/30/20: calculadora para repartir tu sueldo",
  "desc": "Calculadora de la regla 50/30/20 gratis: cuánto destinar a necesidades, deseos y ahorro según tus ingresos netos, comparado con lo que gastas hoy.",
  "h1": "Calculadora de la regla 50/30/20",
  "intro": "La regla 50/30/20 dice que de cada 2000 netos al mes, 1000 van a necesidades, 600 a deseos y 400 al ahorro o a pagar deudas. Escribe tus ingresos netos y, si quieres, lo que gastas ahora en lo imprescindible y en caprichos: la calculadora te da el reparto, te dice en qué partida te pasas y cuánto, cuánto tardarías en reunir un fondo de emergencia y cuánto tendrías en 10 años ahorrando el 20 %.",
  "art": [
   ("Qué es la regla 50/30/20",
    "Es una forma sencilla de hacer un presupuesto sin apuntar cada gasto: los ingresos netos (lo que cobras ya descontados impuestos y cotizaciones) se dividen en tres partes. El 50 % cubre las necesidades, lo que tendrías que pagar aunque recortaras todo lo demás. El 30 % es para los deseos, lo que haces porque te gusta. Y el 20 % se ahorra o se usa para devolver deudas más deprisa. La popularizó la senadora estadounidense Elizabeth Warren en un libro de finanzas personales de 2005 y desde entonces se usa en todo el mundo porque solo pide tres cifras."),
   ("Qué gastos van en cada partida",
    "Necesidades: alquiler o cuota de la hipoteca, comunidad, luz, agua, gas, internet básico, la compra de comida, transporte para ir a trabajar, seguros obligatorios, guardería y las cuotas mínimas de préstamos y tarjetas. Deseos: comer fuera, viajes, ropa que no hace falta, suscripciones de series o música, gimnasio, regalos, tecnología. Ahorro: el fondo de emergencia, lo que inviertes para la jubilación, la entrada de una vivienda y lo que pagas de una deuda por encima de la cuota mínima. La duda típica es la comida: la compra básica es necesidad; los caprichos del supermercado y los pedidos a domicilio, deseo."),
   ("Cuando el 50 % no llega",
    "En muchas ciudades la vivienda sola se lleva el 35 % o el 40 % del sueldo, y entonces el 50 % para necesidades es imposible. La regla se adapta: con un 60/20/20 se mantiene el ahorro a costa de los deseos, y con un 70/20/10 se acepta ahorrar menos mientras se reducen gastos fijos. Lo que no conviene tocar primero es el ahorro, porque es la parte que protege de un imprevisto. El gráfico compara lo que gastas con los tres repartos, y la nota te dice cuánto tendrías que dejar en deseos para seguir ahorrando el 20 %."),
   ("El fondo de emergencia, lo primero",
    "Antes de invertir, el 20 % suele ir a un colchón de entre 3 y 6 meses de gastos necesarios, guardado donde puedas sacarlo enseguida. Sirve para una avería, una baja o perder el empleo sin tener que pedir un préstamo. La calculadora lo multiplica por tus gastos necesarios (o por el 50 % de tus ingresos si no los escribes) y te dice cuántos meses tardas en reunirlo ahorrando el 20 %."),
   ("Ejemplo práctico",
    "Con 2000 netos al mes, la regla da 1000 para necesidades, 600 para deseos y 400 de ahorro. Si hoy gastas 1150 en necesidades y 550 en deseos, ahorras 300 (el 15 %): te pasas en 150 en necesidades, vas 50 por debajo en deseos y ahorras 100 menos de lo que marca la regla. Para llegar a 400 de ahorro con esos gastos fijos tendrías que dejar los deseos en 450. Un fondo de emergencia de 6 meses de gastos necesarios son 6900, que con 400 al mes reúnes en 18 meses, y ahorrando 400 al mes durante 10 años al 3 % anual tendrías 55.897."),
  ],
  "faq": [
   ("¿La regla 50/30/20 se calcula sobre el sueldo bruto o el neto?", "Sobre el neto: lo que te llega a la cuenta después de impuestos y cotizaciones. Si cobras pagas extra, suma todo lo del año y divídelo entre 12."),
   ("¿Las deudas van en el 50 o en el 20 %?", "La cuota mínima obligatoria de un préstamo o una tarjeta va en necesidades; lo que pagas de más para quitarte la deuda antes va en el 20 % de ahorro."),
   ("¿Qué hago si mis necesidades pasan del 50 %?", "Usa un reparto 60/20/20 o 70/20/10 mientras bajas gastos fijos (vivienda, seguros, suscripciones, transporte). Recorta primero los deseos antes que el ahorro."),
   ("¿Cuánto debería tener en el fondo de emergencia?", "Entre 3 y 6 meses de gastos necesarios; más si tus ingresos son irregulares, como los de un autónomo, o si mantienes tú solo a la familia."),
   ("¿Sirve la regla 50/30/20 con ingresos bajos?", "Como referencia, sí, pero con ingresos ajustados las necesidades suelen pasar del 50 %. Entonces lo importante es ahorrar algo cada mes, aunque sea un 5 o un 10 %, y no endeudarse para gastos de la partida de deseos."),
  ]},
 "bonos-tir": {
  "title": "Calculadora de bonos: TIR, precio, cupón corrido y duración",
  "desc": "Calculadora de bonos gratis: TIR a partir del precio o precio a partir de la TIR, cupón corrido, duración modificada, sensibilidad a los tipos y cobros.",
  "h1": "Calculadora de bonos: TIR y precio",
  "intro": "Un bono de 1000 con un cupón del 3,5 % anual que vence en 5 años y se compra al 97 % tiene una TIR del 4,177 %: pagas 970 y cobras 1175 hasta el vencimiento. Con esta calculadora de bonos calculas la rentabilidad a vencimiento a partir del precio o el precio que puedes pagar para obtener la TIR que buscas, con cupón anual, semestral, trimestral o mensual, el cupón corrido, la duración, lo que cambiaría el precio si los tipos suben o bajan un punto y la tabla con cada cobro.",
  "art": [
   ("Qué es la TIR de un bono",
    "La TIR, también llamada rentabilidad a vencimiento (en inglés, YTM), es el tipo de interés anual que iguala lo que pagas por el bono con el valor de hoy de todo lo que vas a cobrar: los cupones y el nominal al final. Si compras por debajo del nominal, la TIR es mayor que el cupón, porque al vencimiento ganas también la diferencia; si compras por encima, es menor. No hay fórmula directa para despejarla, así que la calculadora la busca por tanteo hasta que el precio cuadra, como hace la función TIR de una hoja de cálculo."),
   ("Cupón, rendimiento corriente y TIR no son lo mismo",
    "El cupón es el porcentaje fijo sobre el nominal que paga el emisor: 3,5 % de 1000 son 35 al año. El rendimiento corriente divide ese cupón entre el precio que pagas: 35 entre 970 es un 3,608 %. La TIR añade la ganancia o la pérdida entre el precio y el nominal repartida hasta el vencimiento. Cuando el bono cotiza a la par (al 100 %), las tres coinciden. Con cupón semestral, la TIR se expresa como tasa nominal anual; la calculadora enseña además la TIR efectiva anual, que tiene en cuenta que cobras dos veces al año."),
   ("Precio limpio, cupón corrido y precio sucio",
    "Los bonos cotizan sin el cupón que se ha ido generando desde el último pago: es el precio limpio. Si compras a mitad de periodo, pagas además al vendedor la parte del cupón que le corresponde, el cupón corrido, y el total es el precio sucio. Escribe los días desde el último cupón y la calculadora te da los dos importes. La TIR se calcula como si compraras el día del pago de un cupón, que es una buena aproximación salvo en bonos muy cortos."),
   ("Duración: cuánto se mueve el precio si cambian los tipos",
    "La duración de Macaulay es el plazo medio en que recuperas tu dinero, ponderando cada cobro por su valor actual. La duración modificada dice cuánto baja el precio, en porcentaje, por cada punto que suben los tipos: con 4,48, si la TIR del mercado sube del 4,18 % al 5,18 %, el bono pasa de 970 a unos 928. Por eso los bonos largos son más sensibles a los tipos que los cortos, y un bono cupón cero tiene una duración igual a su plazo. Si lo mantienes hasta el vencimiento y el emisor paga, esos vaivenes no te afectan: cobras lo previsto."),
   ("Ejemplo práctico",
    "Un bono de nominal 1000, cupón del 3,5 % anual y 5 años hasta el vencimiento, comprado al 97 %: pagas 970 y cobras 35 al año durante 5 años más 1000 al final, 1175 en total, una ganancia de 205 sin reinvertir los cupones. La TIR es del 4,177 % y el rendimiento corriente, del 3,608 %. La duración de Macaulay es de 4,67 años y la modificada, de 4,48: si la TIR subiera un punto el precio bajaría a 927,74, y si bajara un punto subiría a 1014,71. Si lo compras 120 días después del último cupón, pagas además 11,51 de cupón corrido, 981,51 en total. Y si quieres ganar exactamente un 4 %, lo máximo que puedes pagar por ese bono es 977,74."),
  ],
  "faq": [
   ("¿Cómo se calcula la TIR de un bono?", "Es el tipo que hace que el valor actual de los cupones y del nominal sea igual al precio que pagas. Se calcula por tanteo: la calculadora lo hace sola con el precio, el cupón, los años y la frecuencia de pago."),
   ("¿Por qué baja el precio de un bono cuando suben los tipos?", "Porque los bonos nuevos pagarán más, y el tuyo, con un cupón fijo más bajo, solo se puede vender más barato. Cuánto baja lo dice la duración modificada."),
   ("¿Qué significa que un bono cotiza al 97 %?", "Que su precio es el 97 % del nominal: 970 por cada 1000. Por debajo del 100 % cotiza con descuento y por encima, con prima."),
   ("¿La TIR de un bono está garantizada?", "Solo si lo mantienes hasta el vencimiento, el emisor paga todo y reinviertes los cupones a esa misma tasa. Si lo vendes antes, ganas o pierdes según el precio de ese momento."),
   ("¿Qué es un bono cupón cero?", "Uno que no paga cupones: se compra por debajo del nominal y la ganancia es la diferencia al vencimiento. Pon un cupón del 0 % en la calculadora."),
  ]},
 "van-tir": {
  "title": "Calculadora TIR y VAN: calcula la rentabilidad de una inversión",
  "desc": "Calculadora de TIR y VAN gratis: inversión inicial, flujos de caja con crecimiento o año a año, valor residual y tasa de descuento. Payback y tabla anual.",
  "h1": "Calculadora de TIR y VAN",
  "intro": "Una inversión de 50.000 que deja 12.000 el primer año, sube un 3 % al año durante 6 años y se vende por 10.000 al final tiene una TIR del 16,8 % y un VAN de 15.712 al 8 %: conviene. Escribe tu inversión, los flujos de caja y la tasa que le exiges para calcular la TIR, el VAN, en cuánto tiempo recuperas el dinero y la tabla año a año.",
  "art": [
   ("¿Qué es el VAN?",
    "El valor actual neto suma todos los flujos de caja de la inversión traídos a hoy y le resta lo que pones al principio: VAN = −I + Σ Fₜ / (1 + k)ᵗ, donde Fₜ es el flujo del año t y k la tasa de descuento. Un euro o un peso dentro de cinco años vale menos que hoy, porque mientras tanto podrías haberlo invertido en otra cosa. Si el VAN es positivo, la inversión gana más que esa alternativa; si es negativo, gana menos aunque al final recuperes más dinero del que pusiste."),
   ("¿Qué es la TIR y cómo se calcula?",
    "La tasa interna de retorno es la rentabilidad anual que da la inversión por sí sola: la tasa con la que el VAN queda exactamente en cero. No hay una fórmula directa para despejarla cuando hay más de dos flujos, así que se busca por tanteo, igual que hace la función TIR de una hoja de cálculo. Esta calculadora prueba tasas desde −99 % hasta 1.000 % y afina el resultado; si los flujos no cambian nunca de signo, avisa de que no existe."),
   ("Qué tasa de descuento poner",
    "La rentabilidad mínima que le pedirías al proyecto: el tipo de interés del préstamo con el que lo financias, lo que ganarías en una inversión de riesgo parecido o el coste de capital de la empresa. Cuanto más arriesgado es el proyecto, más alta debe ser. La TIR no depende de esta tasa; el VAN sí, y por eso conviene probar dos o tres tasas distintas."),
   ("VAN, TIR y periodo de recuperación juntos",
    "El VAN dice cuánto valor crea la inversión en dinero de hoy; la TIR, qué rentabilidad anual da; el periodo de recuperación (payback), cuántos años tardas en recuperar lo invertido. El payback descontado hace lo mismo con los flujos traídos a hoy y siempre es más largo. El índice de rentabilidad divide el valor actual de los flujos entre la inversión: por encima de 1, el proyecto crea valor. Para comparar dos proyectos de distinto tamaño, manda el VAN; la TIR puede engañar."),
   ("Ejemplo práctico",
    "Compras una máquina por 50.000. El primer año deja 12.000 netos y cada año un 3 % más; a los 6 años la vendes por 10.000, así que el último flujo es 23.911,29. Con una tasa de descuento del 8 %, el VAN es 15.712,38 y la TIR, 16,8 %: supera tu tasa en 8,8 puntos. Recuperas la inversión en 4 años (4 años y 11 meses con flujos descontados), el índice de rentabilidad es 1,31 y, sin descontar, ganas 37.620,92."),
  ],
  "faq": [
   ("¿Qué diferencia hay entre VAN y TIR?", "El VAN es una cantidad de dinero (cuánto gana la inversión por encima de tu tasa, en valor de hoy) y la TIR es un porcentaje (la rentabilidad anual del proyecto). Si la TIR es mayor que tu tasa de descuento, el VAN es positivo, y al revés."),
   ("¿Cómo se calcula la TIR con flujos distintos cada año?", "Rellena los campos de flujo distinto del año 1 al 6; sustituyen al flujo constante y al crecimiento. Por ejemplo, invirtiendo 1.000 y cobrando 500, 400 y 300 en tres años, la TIR es del 10,65 % y el VAN al 10 % es de 10,52."),
   ("¿Qué TIR es buena?", "No hay una cifra fija: es buena si supera la rentabilidad que podrías conseguir con un riesgo parecido o lo que te cuesta financiarte. Una TIR del 12 % es poco para un negocio arriesgado y mucho para una inversión casi segura."),
   ("¿Por qué no sale la TIR o salen dos?", "Si todos los flujos tienen el mismo signo (todo cobros o todo pagos), ninguna tasa hace el VAN cero y no hay TIR. Si los flujos cambian de signo más de una vez, puede haber varias: invertir 100, cobrar 230 y pagar 132 da una TIR del 10 % y otra del 20 %. En esos casos decide con el VAN."),
   ("¿Un VAN negativo significa que pierdo dinero?", "No necesariamente. Significa que la inversión rinde menos que la tasa de descuento que has puesto. Puedes recuperar todo lo invertido y aun así tener un VAN negativo, porque habrías ganado más en la alternativa."),
  ]},
 "leasing": {
  "busqueda": "simulador leasing",
  "title": "Simulador leasing: cuota, opción de compra, IVA y cuadro",
  "desc": "Simulador de leasing mobiliario o inmobiliario gratis: calcula la cuota prepagable o pospagable, la opción de compra, el IVA y el cuadro de amortización por años.",
  "h1": "Calculadora de leasing",
  "intro": "Con este simulador de leasing, un leasing de 30.000 € a 60 meses con un TIN del 6 % y una opción de compra del 10 % tiene una cuota de 534,31 € al mes sin IVA, 646,52 € con un IVA del 21 %, si las cuotas son prepagables. Escribe el valor del bien, la entrada, el tipo, el plazo y el valor residual para ver la cuota con y sin IVA, lo que pagas en total, los intereses año a año y cuánto te costaría lo mismo con un préstamo normal.",
  "art": [
   ("¿Cómo se calcula la cuota de un leasing?",
    "El leasing financiero es un préstamo disfrazado de alquiler: la entidad compra el bien, tú lo usas a cambio de una cuota mensual y al final puedes quedártelo pagando el valor residual. La cuota se obtiene igual que la de un préstamo francés, pero descontando antes el valor actual de esa opción de compra: cuota = (importe financiado − valor residual / (1 + i)^n) / factor de la renta, con i el TIN dividido entre 12 y n el número de cuotas. El factor es (1 − (1 + i)^−n) / i si pagas a final de mes y ese mismo número multiplicado por (1 + i) si pagas por adelantado."),
   ("Leasing prepagable o pospagable",
    "En un leasing prepagable la primera cuota se paga el día de la firma y las demás al principio de cada mes; en uno pospagable, al final de cada mes, como en un préstamo. En leasing es la modalidad más habitual. Como el dinero se devuelve un mes antes, la primera cuota no lleva intereses y todas salen un poco más baratas: en el ejemplo de 30.000 €, 534,31 € prepagable frente a 536,99 € pospagable, y 5.058,84 € de intereses frente a 5.219,14 €."),
   ("Cuánto pesa el valor residual",
    "Cuanto más alta es la opción de compra, más baja es la cuota, pero más intereses pagas, porque esa parte del capital sigue pendiente hasta el último mes. Con los mismos 30.000 € a 60 meses y al 6 %, sin valor residual la cuota es de 577,10 € y los intereses, 4.625,91 €; con un 10 %, 534,31 € y 5.058,84 €; con un 20 %, 491,53 € y 5.491,78 €. Muchos contratos fijan la opción de compra igual a una cuota más."),
   ("El IVA de las cuotas",
    "El IVA se suma a cada cuota, a la entrada y a la opción de compra, no al precio del bien de una vez. Por eso el campo viene en el 21 %, que es el tipo general del IVA en España según la Agencia Tributaria (artículo 90 de la Ley 37/1992); cámbialo por el de tu país o déjalo en 0 si no te lo cobran. Si eres empresa o autónomo y el bien se usa en tu actividad, el IVA que soportas normalmente se puede deducir en las condiciones que marque la ley de tu país, y entonces el coste real es la cuota sin IVA."),
   ("Leasing, préstamo o renting",
    "Con un préstamo compras el bien desde el primer día y lo pagas en cuotas; con un leasing es de la entidad hasta que ejerces la opción de compra; con un renting nunca es tuyo y la cuota suele incluir mantenimiento y seguro, así que su precio no sale de una fórmula financiera. Al mismo tipo de interés, el leasing con valor residual tiene una cuota más baja que el préstamo, pero suma algo más de intereses: la calculadora te lo compara con un préstamo del mismo importe y plazo."),
   ("Ejemplo práctico",
    "Una empresa financia una furgoneta de 30.000 € sin IVA, sin entrada, a 60 meses, con un TIN del 6 % y una opción de compra del 10 % (3.000 €), con cuotas prepagables. La cuota es de 534,31 € más 112,21 € de IVA: 646,52 € al mes. Entre cuotas y opción de compra paga 35.058,84 € sin IVA, de los que 5.058,84 € son intereses; con IVA, 42.421,20 €. Un préstamo normal de 30.000 € al mismo 6 % y 60 meses tendría una cuota de 579,98 € y 4.799,04 € de intereses: el leasing cuesta 259,80 € más en intereses a cambio de pagar 45,67 € menos cada mes."),
  ],
  "faq": [
   ("¿Cómo calculo la cuota de un leasing en Excel?", "Con la función PAGO: =PAGO(TIN/12; número de cuotas; −importe financiado; valor residual; 1). El último 1 indica que las cuotas son prepagables; pon 0 si son pospagables. Para 30.000 € al 6 % en 60 meses con 3.000 € de valor residual da 534,31 €, lo mismo que esta calculadora."),
   ("¿Qué es mejor, leasing o renting?", "Depende de si quieres quedarte con el bien. El leasing es financiación: pagas el bien con intereses y al final puedes comprarlo por el valor residual. El renting es un alquiler a largo plazo con servicios incluidos y sin opción de compra. Para comparar, suma todo lo que pagarías en cada caso y réstale lo que valdría el bien al final si te lo quedas."),
   ("¿Por qué el leasing paga más intereses que un préstamo al mismo tipo?", "Porque el valor residual no se devuelve hasta el último mes y genera intereses todo el plazo. En el ejemplo, la opción de compra del 10 % añade 432,93 € de intereses frente a un leasing sin valor residual; pagar por adelantado ahorra una parte y la diferencia con el préstamo queda en 259,80 €. Si pones el valor residual a 0 y las cuotas prepagables, el leasing sale incluso algo más barato que el préstamo."),
   ("¿La entrada de un leasing lleva IVA?", "Sí, la entrada o cuota inicial es un pago más al arrendador y lleva el mismo IVA que las cuotas. La calculadora la resta del importe financiado y la suma en el total del primer año de la tabla."),
   ("¿Qué pasa si no ejerzo la opción de compra?", "Devuelves el bien al final del contrato y no pagas el valor residual. En ese caso tu coste total son la entrada y las cuotas; mira en tu contrato si hay penalización o gastos por devolverlo."),
   ("¿Sirve para un leasing inmobiliario o mobiliario?", "Sí: la cuenta de la cuota es la misma para una furgoneta, una máquina o un local. En un leasing inmobiliario cambian las cifras: plazos largos (10, 15 o 20 años), opción de compra que suele ser una cuota más y el IVA del local en cada cuota. Por ejemplo, 200.000 € a 15 años (180 cuotas prepagables) al 4 % con una opción de compra igual a una cuota (un 0,734 % del valor) salen a unos 1.468,5 € al mes sin IVA; escríbelo en la calculadora con tus datos y verás el cuadro de amortización año a año. En el Impuesto sobre Sociedades, el régimen especial del leasing exige una duración mínima de 2 años en bienes muebles y de 10 en inmuebles (artículo 106 de la Ley 27/2014)."),
   ("¿Un particular puede hacer un leasing?", "Lo habitual es que el leasing se ofrezca a empresas y autónomos para bienes que usan en su trabajo, porque su ventaja está en el tratamiento fiscal de las cuotas. Un particular suele elegir un préstamo o un renting, aunque la cuenta de la cuota es la misma."),
  ]},
 "regla-del-72": {
  "title": "Regla del 72: calculadora de en cuántos años se duplica tu dinero",
  "desc": "Regla del 72 con calculadora: en cuántos años se duplica tu dinero a cada tipo de interés, comparada con el cálculo exacto, la regla del 70 y la inflación.",
  "h1": "Regla del 72: en cuántos años se duplica tu dinero",
  "intro": "La regla del 72 dice que tu dinero se duplica en 72 ÷ el tipo de interés anual: al 6 % tardas unos 12 años (el cálculo exacto da 11,90). Escribe la rentabilidad que esperas y verás los años para duplicar con la regla y sin ella, cuánto tardas en triplicar y en multiplicar por cuatro, y qué pasa con tu poder de compra si descuentas la inflación.",
  "art": [
   ("¿Qué es la regla del 72?",
    "Es un atajo para hacer de cabeza una cuenta de interés compuesto: divides 72 entre la rentabilidad anual en porcentaje y obtienes, de forma aproximada, los años que tarda un capital en duplicarse si reinviertes los intereses. Al 4 % son 18 años; al 8 %, 9; al 12 %, 6. Funciona igual al revés: si quieres duplicar en 10 años, necesitas cerca de un 7,2 % anual. Sirve para el dinero que invierte, para una deuda que crece y para los precios cuando hay inflación."),
   ("Por qué 72 y no otro número",
    "El cálculo exacto es ln 2 ÷ ln(1 + tipo), y ln 2 vale 0,693. Por eso con tipos muy bajos o con interés que se capitaliza continuamente acierta mejor la regla del 69,3 o la del 70. Se usa el 72 porque se divide de cabeza entre 2, 3, 4, 6, 8, 9 y 12, y porque compensa el error de los tipos habituales: entre el 6 % y el 10 % se equivoca menos de una décima de año. Al 1 % se pasa más de dos años (72 frente a 69,66) y al 20 % se queda corta en 0,2."),
   ("Triplicar, cuadruplicar y la inflación",
    "Para triplicar se usa la regla del 114 y para multiplicar por cuatro, la del 144, que es el doble de 72 porque son dos duplicaciones seguidas. Con la inflación pasa lo mismo, pero en tu contra: con precios que suben un 2 % al año, en 35 años todo cuesta el doble y el dinero parado vale la mitad. Por eso lo que importa es la rentabilidad real: la que queda después de la inflación. Un 6 % con una inflación del 2 % es un 3,92 % real, y con eso tu poder de compra tarda 18 años en duplicarse, no 12."),
   ("Lo que la regla no tiene en cuenta",
    "Supone una rentabilidad constante todos los años y que reinviertes todo. Una inversión real alterna años buenos y malos, y con la misma media puede tardar más. Tampoco descuenta comisiones ni impuestos: un fondo que da un 7 % y cobra un 1,5 % rinde un 5,5 %, y eso alarga la duplicación de 10,3 a 13,1 años según la propia regla. Para ver el efecto de aportar cada mes, usa la calculadora de interés compuesto."),
   ("Ejemplo práctico",
    "Inviertes 10.000 € y esperas un 6 % anual. Con la regla del 72 tu dinero se duplica en 72 ÷ 6 = 12 años; el cálculo exacto da 11,90 años (11 años y 11 meses), así que la regla se equivoca en una décima. A los 12 años tendrías 20.122 €. Para triplicarlo harían falta 18,85 años y para multiplicarlo por cuatro, 23,79. Si la inflación es del 2 %, los precios se duplican en 35 años, tu rentabilidad real es del 3,92 % y tu poder de compra se duplica en 18,02 años."),
  ],
  "faq": [
   ("¿En cuánto tiempo se duplica mi dinero al 3 %?", "Con la regla del 72, en 24 años; el cálculo exacto da 23,45 años. Al 2 %, en 36 con la regla y 35 exactos."),
   ("¿Qué rentabilidad necesito para duplicar mi dinero en 10 años?", "Un 7,2 % anual según la regla del 72 (72 ÷ 10). La exacta es un 7,18 %."),
   ("¿Cuál es más exacta, la regla del 72 o la del 70?", "Con tipos de entre el 6 % y el 10 % acierta más la del 72; con tipos bajos, de hasta el 3 %, la del 70. La tabla de la calculadora compara las dos con el resultado exacto."),
   ("¿Sirve la regla del 72 para las deudas?", "Sí: una deuda al 18 % que no pagas se duplica en unos 4 años. Por eso las tarjetas de crédito con intereses altos crecen tan deprisa."),
   ("¿Qué es la regla del 114 y la del 144?", "La versión para triplicar y para cuadruplicar: al 6 %, 114 ÷ 6 = 19 años para triplicar y 144 ÷ 6 = 24 para multiplicar por cuatro."),
  ]},
 "horas-trabajadas": {
  "title": "Calculadora horas trabajadas: al día, a la semana y al mes",
  "desc": "Calculadora de horas trabajadas gratis: pon la hora de entrada, la de salida y el descanso y ve tus horas al día, a la semana y al mes, con turnos de noche y pago.",
  "h1": "Calculadora de horas trabajadas",
  "intro": "Esta calculadora de horas trabajadas resta la entrada a la salida y quita el descanso: de 9:00 a 18:00 con una hora para comer son 8 horas al día, 40 a la semana en 5 días y 173 h 20 min al mes. Escribe tu horario y verás las horas en formato de reloj y en decimal, la semana, el mes y el año, si pasas de 40 horas y cuánto ganas por hora o cuánto cobras si te pagan por horas.",
  "art": [
   ("Cómo se calculan las horas trabajadas",
    "Pasa la hora de entrada y la de salida a minutos, réstalas y quita los descansos que no se pagan. De 8:30 a 17:15 hay 8 horas y 45 minutos; con 45 minutos de comida quedan 8 horas justas. Si sales de madrugada, la salida es menor que la entrada: se suman 24 horas, y de 22:00 a 6:00 son 8 horas. Para la semana se multiplica por los días que trabajas, y para el mes se usan 52 semanas entre 12 meses, es decir, 4,33 semanas por mes: por eso 40 horas semanales son 173 h 20 min al mes y no 160."),
   ("Horas y minutos o en decimal",
    "Los programas de nóminas y las hojas de cálculo trabajan con horas en decimal: los minutos se dividen entre 60. 7 horas y 45 minutos son 7,75 horas, y 7 horas y 30 minutos, 7,5. El error habitual es escribir 7,45 para 7 h 45 min: al multiplicar por lo que cobras por hora te faltaría un 3,9 %. La calculadora da los dos formatos para que puedas copiar el que te pidan."),
   ("Cuánto ganas por hora",
    "Si tienes un sueldo mensual, divide entre tus horas al mes. Con 1500 al mes y 40 horas a la semana ganas 8,65 por hora, no 9,38 (que saldría dividiendo entre 160). Si cobras por horas, es al revés: tu precio por hora por las horas del día, de la semana o del mes. Con el sueldo de 14 pagas, para comparar con otro empleo usa el sueldo anual entre 12 o multiplica la hora por las horas del año."),
   ("Descansos, horas extra y límite semanal",
    "Que el descanso cuente o no como tiempo de trabajo depende de la ley de tu país y de tu contrato: en muchas empresas la pausa corta del café se paga y la comida no. La calculadora te avisa si pasas de 40 horas a la semana, que es la referencia de la jornada máxima en muchos países de habla hispana; lo que se pague de más, como horas extra, lo marcan la ley y el convenio de cada sitio."),
   ("Ejemplo práctico",
    "Entras a las 9:00, sales a las 18:00 y tienes una hora para comer, de lunes a viernes. Trabajas 8 horas al día, 40 a la semana, 173 h 20 min al mes (173,33 en decimal) y 2080 al año, antes de restar vacaciones y festivos. Si cobras 1500 al mes, tu hora vale 8,65. En un turno de noche de 22:00 a 6:00 con 30 minutos de descanso trabajas 7 h 30 min al día; a 12 la hora y 5 noches a la semana son 450 a la semana y 1950 al mes."),
  ],
  "faq": [
   ("¿Cuántas horas al mes son 40 horas semanales?", "173 h 20 min (173,33 horas), porque un mes tiene de media 4,33 semanas (52 ÷ 12). Con 8 horas diarias de lunes a viernes, también 173,33."),
   ("¿Cómo paso minutos a horas en decimal?", "Divide los minutos entre 60: 15 minutos son 0,25 horas, 30 son 0,5 y 45 son 0,75. Así 8 h 45 min son 8,75 horas."),
   ("¿Cómo calculo las horas de un turno de noche?", "Si la salida es anterior a la entrada, súmale 24 horas a la salida. De 22:00 a 6:00 son 8 horas; la calculadora lo hace sola."),
   ("¿Se cuenta la hora de comida como trabajada?", "Normalmente no, salvo que tu contrato o convenio diga que es tiempo de trabajo. Escríbela en «Descanso sin pagar» para que se reste."),
   ("¿Cuántas horas se trabajan al año?", "Con 40 horas semanales, 2080 horas en 52 semanas. Si restas un mes de vacaciones y los festivos, queda entre 1750 y 1800, que es la jornada anual de muchos convenios."),
  ]},
 "calculadora-de-horas": {
  "title": "Calculadora de horas: sumar y restar horas y minutos",
  "desc": "Calculadora de horas gratis: suma y resta horas y minutos de varios tiempos, pasa el total a horas decimales y a minutos y mira a qué hora terminas.",
  "h1": "Calculadora de horas y minutos",
  "intro": "Para sumar horas y minutos se pasan todos los tiempos a minutos, se suman y el resultado se vuelve a repartir en horas de 60 minutos: 2 h 45 min + 3 h 50 min + 1 h 20 min − 40 min dan 7:15, que son 7,25 horas en decimal o 435 minutos. Esta calculadora de horas suma y resta hasta cuatro tiempos, acepta más de 59 minutos y horas con decimales, multiplica el total por los días que quieras y te dice a qué hora acabas si empiezas a una hora concreta.",
  "art": [
   ("Cómo sumar horas y minutos a mano",
    "El reloj cuenta en base 60, no en base 10, y por eso la suma normal falla. Se suman por separado las horas y los minutos y, si los minutos pasan de 59, cada bloque de 60 se convierte en una hora más. 4 h 35 min + 2 h 50 min dan 6 horas y 85 minutos; como 85 minutos son 1 hora y 25 minutos, el resultado es 7 h 25 min. Con muchos tiempos es más cómodo pasarlo todo a minutos (horas × 60 + minutos), sumar y dividir al final entre 60: el cociente son las horas y el resto, los minutos. Es lo que hace la calculadora, y por eso puedes escribir 150 minutos en una casilla sin preocuparte de convertirlos."),
   ("Cómo restar horas",
    "Para restar, si los minutos de arriba son menos que los de abajo, se pide prestada una hora y se suman 60 minutos. 8 h 15 min − 2 h 40 min: como 15 es menos que 40, se escribe 7 h 75 min y se resta, lo que deja 5 h 35 min. En la calculadora basta con poner un signo menos en las horas del tiempo que quieres quitar (o en los minutos si solo restas minutos). Sirve para descontar una pausa, saber cuánto te falta para completar una cifra de horas o comprobar la diferencia entre dos marcas de reloj, como de 9:45 a 17:20, que son 7 h 35 min. Si lo que tienes es la hora de entrada y la de salida de cada día, la calculadora de horas trabajadas lo hace directamente y suma la semana y el mes."),
   ("Horas en decimal y de decimal a horas y minutos",
    "Las nóminas, las facturas por horas y las hojas de cálculo usan horas en decimal, donde 0,5 es media hora y no 50 minutos. Para pasar minutos a decimal se dividen entre 60: 6 minutos son 0,1 horas, 15 son 0,25, 20 son 0,33, 40 son 0,67 y 50 son 0,83. Para el camino contrario se multiplica la parte decimal por 60: 3,8 horas son 3 h 48 min. La calculadora acepta horas con decimales en las casillas de horas, así que si te dan 7,75 horas y lo pones con 0 minutos verás 7:45. El fallo más caro es escribir 7,15 para 7 h 15 min: a 20 la hora, cobrarías 143 en lugar de 145."),
   ("Más de 24 horas, totales negativos y la hora a la que acabas",
    "El total no se reinicia al llegar a 24: 30 h 10 min por dos son 60 h 20 min, y la calculadora también lo da como 2 días, 12 h y 20 min. Si restas más de lo que sumas, el resultado sale en negativo (−2:30), lo que es útil para una bolsa de horas o un saldo que debes recuperar. Con la hora de inicio, la calculadora suma el total al reloj y avisa si se pasa de medianoche: empezando a las 22:30, 11 h 15 min te llevan a las 9:45 del día siguiente. Y con el campo de multiplicar repites el total, por ejemplo por los 5 días de una semana."),
   ("Ejemplo práctico",
    "Apuntas el tiempo que dedicas a un proyecto: 2 h 45 min, 3 h 50 min y 1 h 20 min, y quitas una reunión de 40 minutos que no cuenta. Has sumado 7 h 55 min y restado 40 min, así que el total es 7:15: 7,25 horas en decimal, 435 minutos o 26.100 segundos. Si empezaste a las 9:00, terminas a las 16:15. A 20 € la hora, son 145 €; si hubieras escrito 7,15 horas, habrías facturado 143 €, 2 € menos. Si repites lo mismo 5 días, la semana suma 36:15, es decir, 36,25 horas."),
  ],
  "faq": [
   ("¿Cuántas horas son 90 minutos?", "1 hora y 30 minutos, que en decimal son 1,5 horas. 120 minutos son 2 horas y 150 minutos, 2 h 30 min (2,5 horas)."),
   ("¿Cuánto es 7,45 horas en horas y minutos?", "7 horas y 27 minutos, porque 0,45 × 60 = 27. Si lo que querías escribir era 7 h 45 min, en decimal son 7,75 horas."),
   ("¿Cómo sumo horas en Excel?", "Escribe los tiempos como 2:45, súmalos con =SUMA() y da a la celda el formato personalizado [h]:mm; sin los corchetes, Excel vuelve a 0 al pasar de 24 horas. Para tener horas en decimal, multiplica la celda por 24."),
   ("¿Cómo calculo cuánto tiempo hay entre dos horas?", "Resta la hora menor a la mayor en minutos: de 9:45 a 17:20 hay 1040 − 585 = 455 minutos, que son 7 h 35 min. Si cruzas la medianoche, suma 24 horas a la hora final."),
   ("¿Cuántos minutos tiene un día y una semana?", "Un día tiene 1440 minutos (24 × 60) y 86.400 segundos; una semana, 10.080 minutos o 168 horas."),
  ]},
 "aportaciones-o-todo-de-golpe": {
  "title": "Invertir todo de golpe o poco a poco (DCA): calculadora",
  "desc": "¿Invertir todo de golpe o repartirlo en aportaciones mensuales (DCA)? Calcula qué te deja más dinero, con mercado al alza o con una caída, y desde qué caída compensa.",
  "h1": "Invertir todo de golpe o poco a poco: calculadora DCA",
  "intro": "Si el mercado sube, invertir todo de golpe deja más dinero que repartirlo poco a poco (DCA): 12.000 € invertidos de una vez al 7 % se convierten en 23.606 € en 10 años, y repartidos en 12 meses, en 23.021 €. Ir poco a poco solo gana si el mercado cae lo bastante mientras repartes: con estos datos, a partir de una caída de alrededor del 5 %. Escribe tu cantidad, los meses de reparto y un escenario de caída para comparar las dos estrategias.",
  "art": [
   ("Qué es invertir poco a poco o DCA",
    "El dollar cost averaging (DCA), o promediar el coste, consiste en dividir una cantidad que ya tienes en varias compras iguales, por ejemplo una al mes durante un año, en vez de invertirla toda el primer día. Al comprar siempre por el mismo importe, compras más participaciones cuando el precio baja y menos cuando sube, y tu precio medio se suaviza. No hay que confundirlo con aportar cada mes lo que ahorras de tu sueldo: eso no es una estrategia, es invertir el dinero en cuanto lo tienes."),
   ("Por qué todo de golpe suele ganar",
    "Si la inversión tiene una rentabilidad esperada mayor que la de la cuenta donde espera el dinero, cada mes que tardas en invertir es un mes que esa parte crece menos. En el ejemplo, repartir 12.000 € en 6 meses cuesta 269 € a los 10 años; en 12 meses, 585 €; y en 24 meses, 1191 €. Es el precio de esperar. A cambio, si el mercado cae justo después de invertir, el que fue poco a poco compró más barato y lo nota."),
   ("Cuándo compensa repartir",
    "Ir poco a poco gana cuando el mercado cae durante el reparto. Con una caída del 20 % a mitad de un reparto de 12 meses que luego se recupera, el precio medio de compra baja a 92,4 (si hoy es 100) y las mismas 12.000 € llegan a 25.668 € en 10 años, 2062 € más que todo de golpe. La calculadora busca la caída a partir de la cual ganaría repartir: si te parece probable, o si una caída fuerte al poco de invertir te haría vender, repartir es un seguro con un coste conocido."),
   ("El factor que no sale en la cuenta",
    "La cuenta dice que de golpe suele ganar, pero la peor decisión es vender en una caída por miedo. Si invertir de una vez te quitaría el sueño, repartir en 6 o 12 meses tiene un coste pequeño y te deja dormir. Lo que conviene evitar es alargar el reparto durante años o esperar a «un buen momento» que nunca llega: así el coste de esperar crece sin dar más seguridad."),
   ("Ejemplo práctico",
    "Tienes 12.000 € ahorrados y quieres meterlos en un fondo del que esperas un 7 % anual; el dinero que espera gana un 2 % en una cuenta. Invirtiendo todo hoy, a los 10 años tendrías 23.606 €. Repartiéndolo en 12 aportaciones de 1000 €, 23.021 €: 585 € menos (un 2,54 %), con un precio medio de compra de 103,1. Si a mitad del año el mercado cae un 20 % y luego se recupera, el resultado se da la vuelta: 25.668 € poco a poco frente a 23.606 € de golpe."),
  ],
  "faq": [
   ("¿Qué es mejor, DCA o invertir todo de golpe?", "Con un mercado que sube a largo plazo, todo de golpe gana la mayoría de las veces, porque el dinero está invertido antes. El DCA gana si hay una caída durante el reparto y sirve para reducir el arrepentimiento si la caída llega justo después de invertir."),
   ("¿En cuántos meses conviene repartir?", "Si decides repartir, en pocos meses: entre 3 y 12. Cuanto más largo el reparto, más cuesta esperar; en el ejemplo, pasar de 12 a 24 meses dobla el coste, de 585 € a 1191 €."),
   ("¿El DCA sirve para el dinero que ahorro cada mes?", "Ese dinero no lo tienes de golpe, así que no hay elección: lo invertirás conforme llegue. La calculadora compara una cantidad que ya tienes."),
   ("¿Qué hago con el dinero mientras espera?", "Lo habitual es dejarlo en una cuenta o un depósito que pague algo. Cuanto más pague, menor es el coste de repartir; pon ese interés en la calculadora."),
   ("¿Esto vale para criptomonedas o acciones sueltas?", "La cuenta es la misma, pero con activos muy volátiles las caídas grandes son más probables, y entonces repartir gana más veces. Prueba con una caída del 30 % o del 50 %."),
  ]},
 "fondo-indexado": {
  "title": "Calculadora fondo indexado: cuánto tendrás con aportaciones y TER",
  "desc": "Calculadora de fondo indexado: aportación inicial y mensual, rentabilidad esperada, comisión TER e inflación. Capital final, coste de comisiones y escenarios.",
  "h1": "Calculadora de fondo indexado",
  "intro": "Con 10.000 € al empezar y 200 € al mes en un fondo indexado durante 20 años, suponiendo un 5 % anual y una comisión del 0,2 %, tendrías unos 104.803 €: 58.000 € puestos por ti y 46.803 € de ganancia, o 70.530 € en dinero de hoy con un 2 % de inflación. Cambia la aportación, el plazo, la rentabilidad y el TER de tu fondo para ver tu proyección, lo que se lleva la comisión y qué pasa si el mercado rinde dos puntos más o menos.",
  "art": [
   ("Qué rentabilidad poner en la calculadora",
    "Nadie sabe cuánto dará un índice en los próximos 20 años, así que la rentabilidad es una hipótesis tuya. La calculadora parte de un 5 % anual antes de comisiones, una cifra prudente para una cartera de acciones mundial a largo plazo, pero un fondo de renta fija o una cartera mixta deberían ir con menos. Un fondo indexado copia el índice con sus subidas y sus caídas: hay años de −20 % o −30 % y otros de +25 %. Por eso el resultado muestra también el capital si el índice diera dos puntos menos o dos más: en el ejemplo, entre 81.313 € y 136.256 €."),
   ("Lo que se lleva la comisión de tu fondo",
    "El TER o gastos corrientes es la comisión total anual del fondo y sale cada día del valor de la participación, no de tu cuenta. La calculadora separa dos efectos: lo que el fondo cobra de verdad y la rentabilidad que ese dinero ya no genera. Con un TER del 0,2 % el ejemplo pierde 2.890 € en 20 años: 2.005 € cobrados y 886 € de crecimiento perdido. Con un 0,5 % serían 7.054 €. Si quieres comparar un indexado con un fondo de gestión activa, usa la calculadora del coste de las comisiones."),
   ("El capital en dinero de hoy",
    "Dentro de 20 años los precios serán más altos y 104.803 € comprarán menos que hoy. El dato en dinero de hoy divide el capital entre la inflación acumulada: con un 2 % anual, que es el objetivo de inflación del Banco Central Europeo, equivalen a 70.530 € actuales. Así sabes qué poder de compra tendrás de verdad."),
   ("Por qué el tiempo pesa más que la rentabilidad",
    "Con los mismos 10.000 € y 200 € al mes, a los 10 años tendrías 46.510 €; a los 30, 197.877 €, y a los 40, 346.481 €. Al principio casi todo el saldo es lo que has metido; en este ejemplo la ganancia supera a lo aportado a partir del año 24. A diferencia de la calculadora de interés compuesto, que trabaja con un tipo nominal y elige la capitalización, aquí la rentabilidad es anual efectiva, como la que publica un índice, y la comisión se descuenta mes a mes."),
   ("Ejemplo práctico",
    "Inviertes 10.000 € en un fondo indexado y añades 200 € cada mes durante 20 años. Si el índice da un 5 % anual y el fondo cobra un 0,2 %, tu rentabilidad neta es del 4,79 % y llegas a 104.803 €: 58.000 € aportados y 46.803 € de ganancia. Sin comisión tendrías 107.694 €, así que el fondo te cuesta 2.890 €, un 2,7 % del resultado. Con una inflación del 2 %, tu capital equivale a 70.530 € de hoy. Si el índice diera un 3 % llegarías a 81.313 €, y con un 7 %, a 136.256 €."),
  ],
  "faq": [
   ("¿Cuánto tendré si invierto 300 € al mes en un fondo indexado?", "Empezando desde cero, con 300 € al mes durante 25 años, un 5 % anual y un TER del 0,2 %, unos 170.564 €, de los que 90.000 € son aportaciones. Es una estimación: con un 3 % o un 7 % el resultado cambia mucho, y la calculadora te muestra los dos casos."),
   ("¿Cuánto rinde un fondo indexado al año?", "Lo mismo que su índice menos la comisión, año a año. No hay una rentabilidad fija: depende del índice que siga (acciones de todo el mundo, de un país, bonos…) y del periodo. Lo que ha pasado en el pasado no garantiza lo que pasará, por eso conviene probar con una cifra prudente y con un escenario malo."),
   ("¿La rentabilidad histórica de un fondo ya descuenta el TER?", "Sí: la rentabilidad publicada por un fondo es la de su valor liquidativo, que ya lleva restados sus gastos. Si usas ese dato en la calculadora, pon la comisión a 0 para no restarla dos veces; si usas la rentabilidad del índice, pon el TER del fondo."),
   ("¿Sirve para un ETF?", "Sí. Un ETF indexado se calcula igual: pon su TER y súmale lo que te cobre el bróker por custodia si es un porcentaje anual. Las comisiones por cada compra no se incluyen; si son importantes, réstalas de tu aportación mensual."),
   ("¿Qué pasa si la bolsa cae justo antes de retirar el dinero?", "Que el capital puede quedar muy por debajo de la proyección, porque la calculadora supone que el fondo sube lo mismo cada año. Por eso mucha gente pasa poco a poco a activos menos volátiles cuando se acerca la fecha en la que necesita el dinero."),
   ("¿Se pagan impuestos?", "En la mayoría de países la ganancia de un fondo tributa cuando vendes las participaciones. Esta calculadora muestra el resultado antes de impuestos; consulta las normas de tu país para saber cuánto te quedaría neto."),
  ]},
 "comisiones": {
  "title": "Calculadora de comisiones de fondos: cuánto ahorras en 30 años",
  "desc": "Calculadora de ahorro en comisiones: un 1,5 % anual se lleva el 28,5 % de tu fondo en 30 años. Compara dos fondos o planes y suma la custodia del bróker.",
  "h1": "Calculadora del coste de las comisiones",
  "intro": "Una comisión del 1,5 % anual se lleva el 28,5 % de lo que tendrías en 30 años: de 528.321 € a 377.831 € con 20.000 € iniciales y 300 € al mes al 7 %. Compara tu fondo o plan de pensiones con y sin comisiones para ver cuánto te cuestan a largo plazo.",
  "art": [
   ("¿Por qué las comisiones pesan tanto?",
    "La comisión de gestión se cobra cada año sobre todo tu patrimonio, no sobre las ganancias. Además, el dinero que pagas deja de generar rentabilidad compuesta, así que el coste crece con el tiempo."),
   ("¿Qué comisión es razonable?",
    "Los fondos indexados suelen cobrar entre un 0,1 % y un 0,5 % anual; muchos fondos de gestión activa y planes de pensiones, entre un 1,5 % y un 2 %. Busca en el folleto el gasto corriente o TER, que incluye todas las comisiones del fondo."),
   ("Ejemplo práctico",
    "Con 20.000 € iniciales, 300 € al mes y una rentabilidad bruta del 7 % durante 30 años, sin comisiones llegarías a unos 528.321 €. Con una comisión total del 1,5 % anual te quedarían 377.831 €: las comisiones se llevan unos 150.490 €, el 28,5 % del resultado."),
   ("Cuánto cuesta cada punto de comisión",
    "Con ese mismo ejemplo a 30 años, una comisión del 0,2 % cuesta 23.521 €; del 1 %, 106.515 €, y del 2 %, 189.289 €. El plazo también cuenta: con el 1,5 %, en 10 años pierdes 9.645 € (el 10,5 % del resultado), en 20 años 46.432 € (19,6 %) y en 30 años 150.490 € (28,5 %)."),
   ("Comisiones pagadas y rentabilidad perdida",
    "De esos 150.490 € de coste, solo 68.136 € son comisiones que el fondo te cobra directamente a lo largo de los 30 años. Los otros 82.354 € son la rentabilidad que ese dinero habría generado si se hubiera quedado invertido: es el interés compuesto trabajando en tu contra. Por eso una comisión que parece pequeña cada año acaba costando más del doble de lo que se paga."),
   ("Comparar dos fondos y sumar la custodia",
    "Escribe en «Comisión de otro fondo» la del producto alternativo y la calculadora te da los dos saldos y la diferencia. Con el mismo ejemplo, pasar de un fondo al 1,5 % a uno indexado al 0,2 % te deja 126.969 € más a 30 años: 504.800 € en lugar de 377.831 €. Si tu banco o bróker cobra una custodia fija, escríbela en dinero al año: se resta del saldo cada año y deja de dar rentabilidad, así que con importes pequeños pesa más de lo que parece. Las comisiones de suscripción y reembolso, que se pagan una sola vez, no se incluyen."),
  ],
  "faq": [
   ("¿Cuánto ahorro pasando a un fondo indexado?", "Con 20.000 € iniciales, 300 € al mes y un 7 % bruto durante 30 años, cambiar una comisión del 1,5 % por una del 0,2 % supone 126.969 € más al final. Pon las dos comisiones en la calculadora para verlo con tus cifras."),
   ("¿Cómo se calculan las comisiones de un fondo?", "El fondo descuenta cada día una parte de la comisión anual de su valor liquidativo. No ves un cargo en tu cuenta: simplemente la rentabilidad que obtienes ya viene reducida. La calculadora resta la comisión total a la rentabilidad bruta de cada año."),
   ("¿Cuánto me cuesta una comisión del 1,5 % sobre 10.000 €?", "El primer año, unos 150 €. En 20 años, sin aportar más y con una rentabilidad bruta del 7 %, la diferencia es de 10.421 €: terminarías con 29.966 € en lugar de 40.387 €. Con una comisión del 0,2 % la diferencia sería de 1.575 €."),
   ("¿Qué comisiones tengo que sumar?", "Las que se cobran cada año: gestión, depósito y otros gastos, que vienen juntos en el dato de gastos corrientes (TER). Si tu banco o plataforma cobra además custodia, súmala. Las de suscripción y reembolso se pagan una sola vez y aquí no se incluyen."),
   ("¿La rentabilidad que publica un fondo ya descuenta las comisiones?", "Sí, la rentabilidad del valor liquidativo es neta de gestión y depósito. Por eso en «Rentabilidad bruta» debes poner lo que daría la inversión antes de comisiones."),
   ("¿Compensa pagar más por un fondo de gestión activa?", "Solo si bate a su índice por más de lo que cobra de más, y de forma sostenida. Con un 1,3 % de diferencia de comisión, el gestor tiene que ganar un 1,3 % más cada año únicamente para empatar."),
  ]},
 "cuanta-hipoteca": {
  "title": "¿Cuánta hipoteca puedo pagar? Calculadora según tu sueldo",
  "desc": "Calcula el precio máximo de vivienda y la hipoteca que puedes pagar según tus ingresos, tus ahorros y el porcentaje que financia el banco.",
  "h1": "¿Cuánta hipoteca puedo pagar?",
  "intro": "Con 2.000 € netos al mes puedes pagar una cuota de unos 600 €, que al 3 % y 30 años equivale a una hipoteca de 142.314 €. Escribe tus ingresos, tus deudas y tus ahorros: verás qué hipoteca puedes pagar, el precio máximo de vivienda y si te frenan los ingresos o la entrada.",
  "art": [
   ("¿Cuánto me prestará el banco?",
    "Los bancos suelen exigir que la cuota de todas tus deudas no supere entre el 30 % y el 35 % de tus ingresos netos, y en vivienda habitual financian como máximo el 80 % del precio de tasación. El resto, la entrada, lo tienes que poner tú."),
   ("No te olvides de los gastos de compra",
    "Además de la entrada hay que pagar impuestos (en España, el ITP en vivienda usada o el IVA y AJD en obra nueva), notaría, registro y gestoría. En España suelen sumar entre un 10 % y un 12 % del precio según la comunidad autónoma; en otros países el porcentaje cambia."),
   ("Qué te limita: ingresos o ahorros",
    "La calculadora calcula dos precios máximos: el que permite tu cuota y el que permiten tus ahorros para la entrada y los gastos. El precio que puedes pagar es el menor de los dos, y te dice cuál de ellos te está frenando."),
   ("Ejemplo práctico",
    "Un hogar con 2.800 € netos al mes, 45.000 € ahorrados y un esfuerzo máximo del 30 % podría pagar la cuota de una vivienda de hasta unos 249.049 €. Pero, con una financiación del 80 % y un 10 % de gastos de compra, sus ahorros solo cubren la entrada y los gastos de una vivienda de 150.000 €. Ese es su límite real, con una hipoteca de 120.000 € y una cuota de 505,92 € a 30 años al 3 %."),
   ("Hipoteca según tu sueldo",
    "Con un esfuerzo del 30 %, sin otras deudas, al 3 % y 30 años: con 1.500 € netos al mes, la cuota es de 450 € y la hipoteca, de 106.735 €; con 2.000 €, 600 € y 142.314 €; con 3.000 €, 900 € y 213.470 €, y con 4.000 €, 1.200 € y 284.627 €. Para financiar el 80 % y pagar un 10 % de gastos necesitas ahorrado un 30 % del precio de la vivienda."),
  ],
  "faq": [
   ("¿Qué hipoteca me dan con un sueldo de 2.000 euros?", "Unos 142.000 € a 30 años al 3 %, con una cuota de 600 € y sin otras deudas. Si ya pagas 200 € al mes por un préstamo, baja a unos 94.900 €."),
   ("¿Cuánto tengo que ganar para una hipoteca de 160.000 €?", "Al 3 % y 30 años la cuota es de 674,57 €. Para que no pase del 30 % de tus ingresos necesitas unos 2.250 € netos al mes en el hogar."),
   ("¿Cuánto ahorro hace falta para comprar?", "Con una financiación del 80 % y un 10 % de gastos, el 30 % del precio: 60.000 € para una vivienda de 200.000 €."),
   ("¿Cuánto cambia si suben los tipos?", "Bastante. Con 2.000 € de ingresos, pasar del 3 % al 4 % baja la hipoteca que puedes pagar de 142.314 a 125.677 €, un 12 % menos."),
   ("¿Cuentan los ingresos de los dos si compramos en pareja?", "Sí, el banco suma los ingresos netos de los titulares y también sus deudas. Pon en la calculadora el total del hogar."),
  ]},
 "alquilar-o-comprar": {
  "title": "¿Alquilar o comprar vivienda? Calculadora comparativa",
  "desc": "Compara si te sale mejor comprar una vivienda o alquilar e invertir la diferencia. Patrimonio año a año con revalorización, hipoteca y gastos.",
  "h1": "¿Alquilar o comprar vivienda?",
  "intro": "Compara tu patrimonio dentro de unos años si compras o si alquilas e inviertes el dinero que no gastas en la compra.",
  "art": [
   ("Cómo se hace la comparación",
    "Si compras, tu patrimonio es el valor de la vivienda menos lo que te queda de hipoteca. Si alquilas, la comparación es justa solo si inviertes la entrada, los gastos de compra y la diferencia mensual entre lo que pagarías como propietario y el alquiler. Eso es lo que simula esta calculadora."),
   ("Qué datos pesan más",
    "La revalorización de la vivienda, la rentabilidad de tus inversiones y la subida del alquiler deciden casi siempre el resultado. Prueba escenarios prudentes y optimistas. Para plazos cortos, de menos de 5 a 7 años, los gastos de compra suelen hacer que alquilar salga mejor."),
   ("Lo que no se mide en euros",
    "Comprar da estabilidad y libertad para reformar; alquilar da flexibilidad para mudarte por trabajo o familia. Usa el resultado como una pieza más de la decisión."),
   ("Ejemplo práctico",
    "Con una vivienda de 250.000 €, un alquiler equivalente de 950 € que sube un 3 % al año, una revalorización del 2 % y un 5 % de rentabilidad si inviertes, a 20 años comprar sale mejor: unos 284.163 € de patrimonio frente a 151.036 € alquilando e invirtiendo. Cambia la revalorización o el plazo y verás que el resultado puede darse la vuelta."),
  ]},
 "deposito": {
  "title": "Calcular intereses de un depósito: simulador con neto y TAE",
  "desc": "Calcula los intereses de un depósito: 10.000 € al 2,5 % a 12 meses dan 250 € brutos y 202,50 € netos. Con plazo en días, tramos, TAE y lo que pagas en la renta.",
  "h1": "Calculadora de depósitos y TAE",
  "intro": "Para calcular los intereses de un depósito se multiplica el capital por el TIN y por la parte del año que dura: 10.000 € a 12 meses al 2,5 % generan 250 € brutos y 202,50 € netos tras la retención del 19 %. Escribe tu capital, el tipo, el plazo y cada cuánto te pagan los intereses para ver lo que cobras en bruto y en neto y la TAE del depósito, para compararlo con otros.",
  "art": [
   ("Diferencia entre TIN y TAE",
    "El TIN es el tipo de interés que te paga el banco. La TAE tiene en cuenta cuántas veces al año te pagan los intereses y permite comparar productos: TAE = (1 + TIN/n)^n − 1, donde n es el número de pagos al año."),
   ("¿Cuánto se paga a Hacienda?",
    "En España los intereses son rendimientos del capital mobiliario. El banco retiene un 19 % al pagarlos y después, en la declaración de la renta, tributan en la base del ahorro: 19 % hasta 6.000 €, y más a partir de ahí. Ajusta la retención si vives en otro país."),
   ("¿Están garantizados?",
    "En la Unión Europea los depósitos están cubiertos por el fondo de garantía hasta 100.000 € por titular y entidad. Comprueba en qué país está registrado el banco."),
   ("Ejemplo práctico",
    "Un depósito de 10.000 € a 12 meses con un TIN del 2,5 % y pago anual de intereses genera 250 € brutos. Tras la retención del 19 % (47,50 €) cobrarías 202,50 € netos. La TAE coincide con el TIN porque los intereses se pagan una sola vez al año."),
   ("Intereses de 10.000 € según el plazo",
    "Con el mismo TIN del 2,5 % y la retención del 19 %, 10.000 € dan 62,50 € brutos (50,63 € netos) a 3 meses, 125 € (101,25 € netos) a 6 meses, 250 € (202,50 € netos) a 12 meses y 500 € (405 € netos) a 24 meses si los intereses no se reinvierten. A plazos cortos el tipo anual se reparte: un depósito a 3 meses al 2,5 % no paga un 2,5 %, sino la cuarta parte."),
   ("Depósitos a días y depósitos por tramos",
    "Muchos depósitos se contratan en días (90, 180 o 365) y los intereses se calculan con base 365: capital × TIN × días ÷ 365. 10.000 € al 2,5 % a 90 días generan 61,64 € brutos y 49,93 € netos. Escribe los días en «Plazo en días» y la calculadora usará esa cifra en lugar de los meses. Otros depósitos pagan un tipo distinto según el tramo (más alto los primeros meses y más bajo después): con 6 meses al 3 % y otros 6 al 2 %, 10.000 € generan 250 € brutos, un tipo medio del 2,5 %. Para compararlos con un depósito de tipo fijo, fíjate en ese tipo medio o en los intereses totales, no en el tipo más alto del anuncio."),
   ("Lo que se paga de verdad en la renta",
    "La retención del 19 % es un pago a cuenta. En la declaración, los intereses se suman a tus demás rentas del ahorro (dividendos, ganancias de fondos o acciones) y tributan por tramos: 19 % hasta 6.000 €, 21 % de 6.000 a 50.000 €, 23 % de 50.000 a 200.000 €, 27 % de 200.000 a 300.000 € y 30 % a partir de ahí. Si tus intereses pasan de 6.000 € en el año, pagarás algo más que lo retenido: 7.500 € de intereses suponen 1.455 € de impuesto, 30 € más que los 1.425 € retenidos. La calculadora te da esa cifra suponiendo que no tienes otras rentas del ahorro."),
   ("¿Depósito o cuenta remunerada?",
    "El depósito fija el tipo durante todo el plazo, pero el dinero queda inmovilizado o con penalización si lo sacas antes. La cuenta remunerada permite disponer del dinero cuando quieras, aunque suele tener un saldo máximo remunerado y el banco puede cambiar el tipo. Para comparar una con otro, calcula los intereses netos de los dos en el mismo plazo; para la cuenta, usa la calculadora de cuenta remunerada."),
  ],
  "faq": [
   ("¿Cómo se calculan los intereses de un depósito?", "Intereses = capital × TIN × días del plazo / 365 (o meses / 12). A 10.000 € al 2,5 % durante 6 meses: 10.000 × 0,025 × 6 / 12 = 125 € brutos."),
   ("¿Cuánto me queda después de Hacienda?", "En España el banco retiene un 19 % de los intereses al pagarlos. De 250 € brutos cobras 202,50 €. En la declaración de la renta se ajusta según tu tramo del ahorro."),
   ("¿Qué diferencia hay entre TIN y TAE en un depósito?", "El TIN es el tipo con el que se calculan los intereses; la TAE además tiene en cuenta cada cuánto se pagan. Si te pagan una vez al año, coinciden; con pagos mensuales, la TAE es algo mayor."),
   ("¿Puedo sacar el dinero antes de que venza?", "Depende del contrato: muchos depósitos permiten cancelar con una penalización sobre los intereses y otros no permiten sacar el dinero hasta el vencimiento. Revisa la información precontractual antes de contratar."),
   ("¿Están garantizados los depósitos?", "En la Unión Europea el fondo de garantía de depósitos cubre hasta 100.000 € por titular y entidad."),
   ("¿Cómo se calcula la TAE de un depósito?", "TAE = (1 + TIN ÷ n)^n − 1, con n los pagos de intereses al año. Un 2,5 % de TIN con pago mensual es una TAE del 2,53 %; con un único pago al año, la TAE es igual al TIN. Pon 12 en «Pagos de intereses al año» para verlo."),
   ("¿Cuánto dan 10.000 € a 90 días?", "Al 2,5 % TIN, 61,64 € brutos (10.000 × 0,025 × 90 ÷ 365) y 49,93 € netos tras la retención del 19 %. Al 3 %, 73,97 € brutos y 59,92 € netos."),
   ("¿Cómo se calcula un depósito por tramos?", "Se calculan los intereses de cada tramo con su tipo y su duración y se suman. 10.000 € con 6 meses al 3 % y 6 meses al 2 % dan 150 + 100 = 250 € brutos, igual que un depósito a 12 meses al 2,5 %."),
   ("¿Cuántos intereses da un depósito de 50.000 €?", "Al 2,5 % durante 12 meses, 1250 € brutos y 1012,50 € netos tras la retención del 19 %. Al 3 %, 1500 € brutos y 1215 € netos."),
  ]},
 "cuenta-remunerada": {
  "title": "Calculadora de cuenta remunerada: intereses netos mes a mes",
  "desc": "Calculadora de cuenta remunerada: 10.000 € al 2 % TAE dan unos 200 € brutos al año. Con TAE de bienvenida, saldo máximo, aportaciones y neto tras el 19 %.",
  "h1": "Calculadora de cuenta remunerada",
  "intro": "Con esta calculadora de cuenta remunerada ves lo que cobras de verdad: 15.000 € en una cuenta al 2 % TAE, con un 3 % los cuatro primeros meses y 200 € al mes de ahorro, generan 372,03 € brutos en un año y 301,34 € netos. Escribe tu saldo, la TAE, la promoción y el saldo máximo que remunera tu banco: verás los intereses de cada mes y cuánto tendrás al final.",
  "art": [
   ("¿Cómo pagan los intereses las cuentas remuneradas?",
    "La mayoría liquida los intereses cada mes sobre el saldo que tienes, y los anuncia como TAE. Para pasar de la TAE al tipo de cada mes se usa (1 + TAE)^(1/12) − 1: con un 2 % TAE el mes rinde un 0,165 %. Como los intereses se quedan en la cuenta, el mes siguiente cobras también sobre ellos. Si la cuenta liquida una vez al año, el resultado anual es parecido, pero no ves el dinero hasta el final."),
   ("El saldo máximo remunerado",
    "Muchas cuentas solo pagan intereses hasta un saldo, por ejemplo 30.000 o 50.000 €; por encima de esa cifra el dinero no rinde nada. La calculadora aplica el tipo solo hasta ese límite y te dice cuánto dinero queda sin remunerar al final del plazo. Si lo superas, la TAE real sobre todo tu dinero es más baja que la anunciada."),
   ("Las TAE de bienvenida",
    "Es habitual un tipo más alto durante los primeros meses y uno más bajo después. Lo que importa es el total del año: un 3 % durante 4 meses y un 2 % el resto equivale aproximadamente a un 2,33 % anual. Pon la promoción y su duración y compara el resultado con el de un depósito a 12 meses con la calculadora de depósitos."),
   ("Ejemplo práctico",
    "Con 15.000 € de saldo inicial, 200 € de aportación al mes desde el segundo mes, un 3 % TAE de bienvenida durante 4 meses y un 2 % después, saldo máximo remunerado de 30.000 € y retención del 19 %: el primer mes cobras 36,99 € brutos, en un año suman 372,03 € brutos, Hacienda retiene 70,68 € y recibes 301,34 € netos. Has aportado 17.200 € y terminas con 17.501,34 €."),
  ],
  "faq": [
   ("¿Cuánto me da una cuenta remunerada de 10.000 €?", "Al 2 % TAE, unos 200 € brutos en un año si no tocas el dinero, y unos 162 € netos tras la retención del 19 %. Con la calculadora puedes ponerle tu TAE exacta."),
   ("¿Los intereses de la cuenta tributan?", "Sí. En España son rendimientos del capital mobiliario: el banco retiene un 19 % y después se declaran en la base del ahorro de la renta."),
   ("¿Qué es mejor, cuenta remunerada o depósito?", "La cuenta te deja el dinero disponible, pero el tipo puede bajar en cualquier momento; el depósito fija el tipo a cambio de inmovilizar el dinero. Compara los intereses netos en el mismo plazo."),
   ("¿Qué pasa si supero el saldo máximo remunerado?", "Lo que pase del límite no genera intereses. La calculadora muestra cuánto dinero queda fuera de la remuneración al final del plazo."),
   ("¿La TAE incluye la retención?", "No. La TAE es bruta: para saber lo que cobras de verdad hay que restar la retención, como hace la calculadora."),
   ("¿Cómo se calculan los intereses de una cuenta remunerada?", "Cada mes se aplica al saldo el tipo mensual equivalente a la TAE, (1 + TAE)^(1/12) − 1: con un 2 % TAE, un 0,165 % al mes. Con 10.000 € el primer mes son 16,52 € brutos y, como los intereses se quedan en la cuenta, el mes siguiente cobras algo más."),
   ("¿Qué rentabilidad real tengo si paso del saldo máximo?", "Menos que la TAE anunciada. Con 50.000 € en una cuenta al 2 % que solo remunera 30.000 €, cobras 594,57 € brutos en un año: un 1,19 % sobre todo tu dinero."),
  ]},
 "dividendos": {
  "title": "Calculadora de dividendos: cuánto cobras al mes y al año, neto",
  "desc": "Calculadora de dividendos: una acción de 20 € que paga 0,80 € rinde un 4 %. Calcula cuánto cobras al año y al mes, neto de retención, reinvirtiendo y aportando.",
  "h1": "Calculadora de dividendos",
  "intro": "La rentabilidad por dividendo es el dividendo anual por acción dividido entre su precio: una acción de 20 € que paga 0,80 € al año rinde un 4 %. Escribe la inversión, el precio, el dividendo y cuánto aportarás cada año: verás cuánto cobrarías en dividendos año a año, reinvirtiéndolos, y cuánto al mes al final del plazo.",
  "art": [
   ("Cómo calcular la rentabilidad por dividendo",
    "Rentabilidad por dividendo = dividendo anual por acción / precio de la acción × 100. Se usa el dividendo de los últimos doce meses o el anunciado para el año, sumando todos los pagos (muchas empresas pagan en dos o cuatro veces). Si la acción baja de precio y el dividendo se mantiene, la rentabilidad sube, por eso una rentabilidad muy alta puede ser una señal de que el mercado espera un recorte."),
   ("Rentabilidad sobre lo aportado (yield on cost)",
    "Es el dividendo que cobras hoy dividido entre lo que pusiste. Si la empresa sube el dividendo cada año, ese porcentaje crece aunque no inviertas más: en el ejemplo de la calculadora, con un 4 % inicial y un dividendo que crece un 5 % al año, a los 15 años el dividendo bruto supone un 10,06 % de todo lo aportado. Es un dato útil para ver el efecto del tiempo, pero no sirve para comparar con la rentabilidad de otras acciones a su precio actual."),
   ("¿Cuánto hay que invertir para cobrar dividendos cada mes?",
    "Con una rentabilidad del 4 % y una retención del 19 %, cada euro invertido da 3,24 céntimos netos al año. Para cobrar 100 € netos al mes hacen falta unos 37.037 €; para 500 €, unos 185.185 €, y para 1.000 €, unos 370.370 €. Con un 5 % de rentabilidad las cifras bajan una quinta parte. Pagar más impuestos o cobrar menos dividendo obliga a invertir más."),
   ("La retención del dividendo",
    "Al cobrar un dividendo el banco aplica una retención a cuenta del impuesto; en España es del 19 % y los dividendos tributan después en la base del ahorro de la renta. En acciones extranjeras puede aplicarse además una retención en el país de origen, que en parte se puede recuperar. Ajusta el porcentaje a tu caso."),
   ("Ejemplo práctico",
    "Inviertes 10.000 € en una acción de 20 € que paga 0,80 € al año (rentabilidad del 4 %): el primer año cobras 400 € brutos. Si el dividendo crece un 5 % al año, la acción se revaloriza un 3 %, aportas 1.200 € al año y reinviertes todo con una retención del 19 %, en el año 15 cobras 2.183,42 € netos (181,95 € al mes). Habrás aportado 26.800 € y la cartera valdrá 55.210,91 €."),
  ],
  "faq": [
   ("¿Qué es una buena rentabilidad por dividendo?", "No hay una cifra fija: depende del sector y de los tipos de interés. Más que el porcentaje, importa que la empresa pueda mantener el dividendo con sus beneficios."),
   ("¿Cómo se calcula el dividendo que voy a cobrar?", "Número de acciones × dividendo por acción, menos la retención. Con 500 acciones y 0,80 € por acción cobras 400 € brutos y 324 € netos con un 19 % de retención."),
   ("¿Qué pasa con el precio de la acción cuando paga el dividendo?", "El día en que la acción deja de dar derecho al dividendo, su precio suele bajar aproximadamente en el importe pagado. Por eso el dividendo no es un dinero gratis: es parte del valor de la empresa que pasa a tu cuenta."),
   ("¿Es mejor reinvertir los dividendos?", "Reinvertirlos compra más acciones que a su vez pagan dividendos, y el efecto se acumula con los años. La calculadora supone que reinviertes todo el dividendo neto."),
   ("¿Cuánto hay que invertir para cobrar 1000 € de dividendos al año?", "Con una rentabilidad por dividendo del 4 % y una retención del 19 %, unos 30.864 €: 1000 ÷ 0,81 ÷ 0,04. Si la acción cuesta 20 € y paga 0,80 €, son unas 1543 acciones."),
   ("¿Cuánto tributan los dividendos en España?", "Se retiene un 19 % al cobrarlos y en la declaración tributan en la base del ahorro: 19 % hasta 6.000 €, 21 % hasta 50.000 €, 23 % hasta 200.000 €, 27 % hasta 300.000 € y 30 % por encima."),
  ]},
 "descuentos": {
  "title": "Calculadora de descuentos: precio final y doble descuento",
  "desc": "Calcula un descuento al momento: precio final, cuánto ahorras, dos descuentos seguidos y qué porcentaje han rebajado de verdad. Gratis y sin registro.",
  "h1": "Calculadora de descuentos",
  "intro": "Para calcular un descuento, multiplica el precio por 1 menos el porcentaje: 80 € con un 20 % son 80 × 0,80 = 64 €. Si además hay un 10 % adicional, pagas 57,60 € y el descuento real es del 28 %, no del 30 %. Escribe el precio y los porcentajes para ver lo que pagas y lo que ahorras.",
  "art": [
   ("¿Cómo se calcula un descuento?",
    "Hay dos caminos con el mismo resultado. El largo: 80 × 20 ÷ 100 = 16 € de rebaja, y 80 − 16 = 64 €. El corto: multiplicar por lo que sí pagas, 80 × 0,80 = 64 €. Para hacerlo de cabeza, saca el 10 % moviendo la coma (8 €) y multiplica: el 20 % son dos veces 8 y el 30 %, tres."),
   ("Dos descuentos seguidos no se suman",
    "El segundo porcentaje se aplica al precio ya rebajado. Un 50 % más un 20 % adicional deja el precio en el 40 % del original: es un 60 % de descuento, no un 70 %. El orden da igual: primero el 20 % y después el 50 % cuesta lo mismo. Lo que sí cambia el total es un cupón de importe fijo: 10 € de descuento rebajan más si se restan después del porcentaje que antes."),
   ("2x1, 3x2 y segunda unidad: a cuánto equivalen",
    "Comparados por unidad, un 2x1 es un 50 %; un 3x2, un 33,33 %; la segunda unidad al 70 % de descuento, un 35 %, y la segunda al 50 %, un 25 %. Solo ahorras eso si necesitabas todas las unidades. Si ibas a comprar una, una rebaja directa del 20 % te cuesta menos dinero que un 2x1."),
   ("Saber qué porcentaje han rebajado",
    "Divide el precio rebajado entre el original y réstalo de 1. De 60 € a 45 €: 45 ÷ 60 = 0,75, es decir, un 25 %. Pon los dos precios en la calculadora, en «Precio original» y «Precio rebajado de la etiqueta». En la Unión Europea, el precio anterior que se anuncia en una rebaja tiene que ser, por norma general, el más bajo de los 30 días previos, así que ese es el que debes usar para comparar."),
   ("Volver al precio original",
    "Si pagaste 45 € con un 25 % de descuento, el precio original era 45 ÷ 0,75 = 60 €. Sumar el 25 % a 45 da 56,25 € y es un error frecuente: el porcentaje se calculó sobre el precio alto, no sobre el que pagaste. Por eso, para recuperar una bajada del 50 % hace falta una subida del 100 %."),
   ("Ejemplo práctico",
    "Una chaqueta de 80 € tiene un 20 % de rebaja y un cupón del 10 % adicional. Tras la rebaja cuesta 64 €; con el cupón, 57,60 €. Ahorras 22,40 €, un 28 % del precio original."),
  ],
  "faq": [
   ("¿Cuánto es el 20 % de descuento de 50 €?", "Ahorras 10 € y pagas 40 €."),
   ("¿Cuánto es un 15 % de descuento de 120 €?", "Ahorras 18 € y pagas 102 €."),
   ("¿Cómo se calcula un descuento del 30 % rápido?", "Multiplica el precio por 0,7. Para 90 €, 63 €."),
   ("¿El descuento se aplica antes o después del IVA?", "El precio final es el mismo: 100 € con un 10 % de descuento y un 21 % de IVA dan 108,90 € en los dos órdenes. En una factura, el descuento se resta de la base y el IVA se calcula sobre lo que queda."),
   ("¿Es mejor un 3x2 o un 30 % de descuento?", "Si vas a llevarte tres unidades, el 3x2, que equivale a un 33,33 %. Para una o dos, el 30 %."),
  ]},
 "porcentajes": {
  "title": "Calculadora de porcentajes: calcular, sumar, restar y comparar",
  "desc": "Calculadora de porcentajes gratis: cuánto es un % de una cantidad, cómo sumarlo o restarlo, cuánto ha subido un precio y cuál era el valor original.",
  "h1": "Calculadora de porcentajes",
  "intro": "Para calcular un porcentaje, multiplica la cantidad por el porcentaje y divide entre 100: el 15 % de 200 es 200 × 15 ÷ 100 = 30. Esta calculadora de porcentajes hace a la vez las seis cuentas habituales: el tanto por ciento, sumarlo, restarlo, comparar dos cifras, saber qué parte es una de otra y volver al valor original.",
  "art": [
   ("¿Cómo se calcula el porcentaje de una cantidad?",
    "Multiplica y divide entre 100, o mueve la coma dos lugares y multiplica: el 21 % es 0,21. Para hacerlo de cabeza, empieza por el 10 %, que es quitar un cero. Si el 10 % de 340 es 34, el 5 % es la mitad, 17, y el 15 %, la suma: 51. Otro atajo: el 8 % de 50 es igual que el 50 % de 8, o sea, 4."),
   ("Sumar o restar un porcentaje",
    "Sumar un 15 % es multiplicar por 1,15; restarlo, por 0,85. Con 200 salen 230 y 170. Para una subida de sueldo del 3,5 % sobre 1800 €, multiplica por 1,035: 1863 €, 63 € más al mes."),
   ("Cuánto ha subido o bajado algo",
    "Resta la cifra inicial a la final, divide entre la inicial y multiplica por 100. De 1500 a 1620 hay 120 de diferencia, y 120 ÷ 1500 es un 8 %. Siempre se divide entre el valor de partida: por eso pasar de 1620 a 1500 no es bajar un 8 %, sino un 7,41 %."),
   ("Volver a la cifra original",
    "Si un precio de 121 € ya lleva un 21 % sumado, antes era 121 ÷ 1,21 = 100 €. Restar el 21 % a 121 da 95,59 €, que es un error muy común al quitar impuestos. Si lo que tienes es un precio rebajado, divide entre lo que pagaste en tanto por uno: 45 € tras un 25 % de descuento son 45 ÷ 0,75 = 60 €."),
   ("Puntos porcentuales y porcentajes no son lo mismo",
    "Si una hipoteca pasa del 2 % al 3 %, el tipo sube un punto porcentual, pero los intereses suben un 50 %. Las noticias mezclan los dos a menudo. Pon 2 como valor inicial y 3 como valor final y verás la diferencia."),
   ("Subidas y bajadas seguidas",
    "Los porcentajes encadenados se multiplican. Dos subidas del 10 % son un 21 %, no un 20 %. Y si algo sube un 20 % y luego baja un 20 %, terminas con un 4 % menos: 100, 120 y 96. Después de perder un 50 % hace falta ganar un 100 % para recuperarlo."),
   ("Ejemplo práctico",
    "El alquiler de una oficina cuesta 1500 € y te proponen 1620 €. Escribe 1500 como valor inicial y 1620 como valor final: sube un 8 %. Si tu límite es un 3 %, pon 3 como porcentaje y 1500 como cantidad: son 45 €, y el alquiler quedaría en 1545 €."),
  ],
  "faq": [
   ("¿Cuánto es el 20 % de 50?",
    "10. Si lo sumas tienes 60, y si lo restas, 40."),
   ("¿Cuánto es el 30 % de 1000?",
    "300. Con ese 30 % sumado son 1300; restado, 700."),
   ("¿Cómo saco el porcentaje entre dos números?",
    "Divide la parte entre el total y multiplica por 100: 45 de 60 son 45 ÷ 60 × 100 = 75 %."),
   ("¿Cómo se calcula un porcentaje en el móvil?",
    "Escribe la cantidad, el signo de multiplicar, el porcentaje y la tecla %: 200 × 15 % = 30. Si tu calculadora no tiene esa tecla, multiplica por 0,15."),
   ("¿Cómo se calcula un porcentaje en Excel?",
    "Con la cantidad en A1 y el porcentaje en B1 escrito como 15 %, usa =A1*B1. Para sumarlo, =A1*(1+B1)."),
  ]},
 "margen-de-beneficio": {
  "title": "Calculadora de margen de beneficio y precio de venta",
  "desc": "Calcula el precio de venta para ganar el margen de beneficio que quieres, o el margen que deja un precio. Con IVA, descuentos, recargo y tabla por margen.",
  "h1": "Calculadora de margen de beneficio",
  "intro": "El margen de beneficio es lo que ganas dividido entre el precio de venta. Si algo te cuesta 60 € y lo vendes a 100 € sin IVA, ganas 40 € y tu margen es del 40 %. Para fijar el precio, divide el coste entre 1 menos el margen: 60 ÷ 0,60 = 100 €. La calculadora hace las dos cuentas y añade el IVA.",
  "art": [
   ("¿Cómo se calcula el precio de venta?",
    "Coste ÷ (1 − margen). Para ganar un 30 % con un coste de 10 €, 10 ÷ 0,70 = 14,29 € sin IVA, 17,29 € con el 21 %. Trabaja siempre sin IVA, tanto en el coste como en el precio: ese impuesto lo cobras para Hacienda y no es ganancia."),
   ("Margen y recargo: el error que sale caro",
    "Sumar un 40 % al coste no da un margen del 40 %. Con un coste de 60 €, sumar el 40 % deja el precio en 84 €, y el beneficio de 24 € es solo el 28,57 % de lo que cobras. Para un margen del 40 % hay que subir el coste un 66,67 %. La última columna de la tabla te da el recargo equivalente a cada margen."),
   ("Cuánto te cuesta hacer un descuento",
    "Una rebaja sale entera de tu beneficio, porque el coste no baja. Con coste 60 € y precio 100 €, un 10 % de descuento reduce la ganancia de 40 a 30 €: un 25 % menos. Si vendías 100 unidades, necesitas vender 134 para ganar lo mismo. Con un 20 % de descuento tendrías que vender el doble."),
   ("¿Qué es un buen margen?",
    "No hay una cifra que valga para todos. Un negocio que vende mucho puede vivir con un margen bajo por unidad; uno que vende poco necesita uno alto. Lo que cuenta es si el beneficio de todas las ventas cubre el alquiler, los sueldos y los demás gastos fijos. Compruébalo con el punto de equilibrio."),
   ("Qué meter en el coste",
    "Todo lo que pagas por vender una unidad más: el producto, el envío que asumes, el embalaje, la comisión del banco o de la plataforma y una parte de las devoluciones. Si cobras con tarjeta y te quitan un 1,5 %, en una venta de 121 € se van 1,82 €. Olvidar estos gastos pequeños es la forma más fácil de creer que ganas más de lo que ganas."),
   ("Ejemplo práctico",
    "Una tienda compra un bolso por 60 € sin IVA y quiere un margen del 40 %. Lo tiene que vender a 100 €, 121 € con IVA. Gana 40 € por bolso y 4000 € si vende 100 al mes. En rebajas lo baja un 10 %: cobra 108,90 € con IVA, gana 30 € por unidad y su margen cae al 33,33 %."),
  ],
  "faq": [
   ("¿Cómo se calcula el margen de beneficio en porcentaje?",
    "(Precio − coste) ÷ precio × 100, con las dos cifras sin IVA. Con 90 € de precio y 60 € de coste, un 33,33 %."),
   ("¿Cuál es la diferencia entre margen bruto y margen neto?",
    "El bruto solo descuenta el coste de lo vendido. El neto resta también gastos fijos, intereses e impuestos. Esta calculadora da el bruto."),
   ("¿Cuánto tengo que sumar para ganar un 50 %?",
    "Para un margen del 50 % sobre el precio, duplica el coste. Si te refieres a un 50 % sobre el coste, multiplica por 1,5 y tu margen será del 33,33 %."),
   ("¿El margen puede ser del 100 %?",
    "No, porque el coste tendría que ser cero. El recargo sobre el coste sí puede pasar del 100 %."),
   ("¿Puedo usarla para servicios?",
    "Sí. Pon como coste lo que te cuesta la hora o el proyecto, con tu propio tiempo incluido."),
  ]},
 "punto-de-equilibrio": {
  "title": "Punto de equilibrio: calculadora de unidades y ventas",
  "desc": "Calcula el punto de equilibrio de tu negocio: unidades y ventas al mes para cubrir gastos, cuántas para ganar lo que quieres y tu margen de seguridad.",
  "h1": "Calculadora de punto de equilibrio",
  "intro": "El punto de equilibrio son las ventas con las que no ganas ni pierdes. Se calcula dividiendo los gastos fijos entre lo que deja cada unidad: con 3000 € de gastos al mes, un precio de 25 € y un coste de 10 €, son 3000 ÷ 15 = 200 unidades. A partir de la 201 empiezas a ganar.",
  "art": [
   ("La fórmula del punto de equilibrio",
    "Gastos fijos ÷ (precio − coste variable). A lo que queda entre paréntesis se le llama margen de contribución: los euros que cada venta aporta para pagar el local y los sueldos. En dinero, multiplica las unidades por el precio: 200 × 25 = 5000 € de ventas al mes."),
   ("Gastos fijos y variables: cómo separarlos",
    "Pregúntate qué pagarías un mes sin ninguna venta. Alquiler, nóminas, seguros, gestoría, programas y cuota de autónomos son fijos. La materia prima, los envíos y las comisiones por venta son variables. La luz suele tener de los dos: pon como fija la factura de un mes flojo. Si no incluyes tu propio sueldo en los fijos, el resultado te dirá que cubres gastos cuando en realidad trabajas gratis."),
   ("Subir el precio o recortar gastos",
    "Con el ejemplo, subir el precio un 10 %, de 25 a 27,50 €, baja el punto de equilibrio de 200 a 172 unidades. Bajarlo un 10 % lo sube a 240. Un aumento de 2 € en el coste lo lleva a 231, y 600 € más de gastos fijos, a 240. Prueba los cuatro cambios con tus datos: casi siempre el precio es el que más mueve el resultado."),
   ("Cuánto pueden caer las ventas",
    "Si ya vendes 260 unidades y necesitas 200, puedes perder un 23,1 % de ventas antes de entrar en pérdidas. Es tu margen de seguridad. Con menos de un 10 %, un mes malo o un cliente que se va basta para perder dinero."),
   ("Si vendes varios productos o servicios",
    "Usa un ticket medio: divide las ventas del mes entre el número de ventas, y haz lo mismo con los costes variables. Un bar con un ticket de 12 € y 4 € de producto deja 8 € por cliente; con 6000 € de gastos fijos necesita 750 clientes al mes, 25 al día si abre los 30 días. En servicios, la unidad puede ser la hora."),
   ("Ejemplo práctico",
    "Irene abre un taller de cerámica. Paga 3000 € fijos al mes, vende cada pieza a 25 € sin IVA y gasta 10 € en material y envío. Necesita 200 piezas, 5000 € de ventas, para cubrir gastos. Con las 260 que vende ahora gana 900 € al mes. Para llegar a 1500 € tendría que vender 300."),
  ],
  "faq": [
   ("¿Cuál es la fórmula del punto de equilibrio en euros?",
    "Gastos fijos ÷ (1 − coste variable ÷ precio). Con 3000 € fijos y un coste de 10 sobre un precio de 25, 3000 ÷ 0,60 = 5000 €."),
   ("¿Es lo mismo punto de equilibrio que punto muerto?",
    "Sí. También se llama umbral de rentabilidad."),
   ("¿Cómo calculo las unidades para ganar una cantidad?",
    "Suma ese beneficio a los gastos fijos antes de dividir. Para ganar 1500 €, (3000 + 1500) ÷ 15 = 300 unidades."),
   ("¿Qué pasa si el coste es mayor que el precio?",
    "No existe punto de equilibrio: cada venta aumenta la pérdida. Hay que subir el precio o bajar el coste."),
   ("¿Se calcula con IVA o sin IVA?",
    "Sin IVA en precios y costes, salvo que tu actividad esté exenta y no puedas recuperar el IVA de tus compras. En ese caso, pon los costes con IVA."),
  ]},
 "deudas": {
  "title": "Calculadora para salir de deudas: método avalancha",
  "desc": "Crea un plan para pagar tarjetas de crédito y préstamos. Calcula cuándo quedarás libre de deudas y cuántos intereses ahorras pagando un extra cada mes.",
  "h1": "Calculadora para salir de deudas",
  "intro": "Para salir de deudas pagando menos intereses, cubre el mínimo de todas y pon cada euro extra en la que tiene el interés más alto. Con tres deudas que suman 12.500 €, añadir 150 € al mes acorta el plan de 4 años y 5 meses a 2 años y 8 meses. Escribe las tuyas y prueba distintas cantidades.",
  "art": [
   ("Qué es el método avalancha",
    "Pagas el mínimo de todas tus deudas y todo el dinero extra va a la que tiene el interés más alto. Cuando la liquidas, su pago mínimo se suma al extra para atacar la siguiente. Es el método con el que menos intereses pagas."),
   ("¿Y el método bola de nieve?",
    "La bola de nieve empieza por la deuda más pequeña, no por la más cara. Pagas algo más de intereses, pero ver desaparecer deudas pronto ayuda a mantener la motivación. Si te cuesta ser constante, puede ser buena opción."),
   ("Cuánto cambia cada euro extra",
    "Con las deudas del ejemplo (3.000 € al 22 %, 8.000 € al 9 % y 1.500 € al 26 %), 50 € más al mes ahorran 1.258 € de intereses; 100 €, 1.873 €; 150 €, 2.264 €; y 300 €, 2.908 €. Los primeros 50 € son los que más rinden, así que merece la pena empezar aunque la cantidad parezca pequeña."),
   ("Cuidado con los pagos mínimos",
    "Una tarjeta con 3.000 € al 22 % genera 55 € de intereses el primer mes. Si pagas justo 55 €, no la terminas nunca. Con 60 € al mes tardas 11 años y 5 meses y pagas 5.207 € de intereses; con 90 €, 4 años y 4 meses y 1.679 €; con 150 €, 2 años y 2 meses y 771 €. Mira en tu extracto qué parte del pago reduce de verdad la deuda."),
   ("Por dónde empezar",
    "Haz una lista con el saldo, el interés y el pago mínimo de cada deuda. Deja de usar la tarjeta que estás pagando. Guarda un colchón pequeño para que un imprevisto no te obligue a pedir más, y programa el pago extra para el día en que cobras. Si no llegas ni a los mínimos, llama a cada entidad antes del impago: renegociar el plazo cuesta menos que los recargos."),
   ("Ejemplo práctico",
    "Con tres deudas (3.000 € al 22 %, 8.000 € al 9 % y 1.500 € al 26 %) y 150 € extra al mes sobre los pagos mínimos, el método avalancha te deja libre de deudas en 2 años y 8 meses y pagas unos 2.126 € de intereses. Pagando solo los mínimos tardarías 4 años y 5 meses y pagarías 2.264 € más."),
  ],
  "faq": [
   ("¿Qué deuda conviene pagar primero?", "La que tiene el interés más alto, casi siempre la tarjeta de crédito. Es la que más dinero te cuesta cada mes que pasa."),
   ("¿Es mejor ahorrar o pagar deudas?", "Si la deuda cobra más interés del que te da tu ahorro, pagarla. Antes conviene tener un pequeño fondo para imprevistos."),
   ("¿Compensa reunificar las deudas?", "Solo si el total que pagarás, con comisiones, es menor. Alargar el plazo baja la cuota, pero puede subir los intereses aunque el tipo sea más bajo."),
   ("¿Qué pongo si tengo menos de tres deudas?", "Deja en 0 el saldo de las que no uses y la calculadora las ignora."),
   ("¿Y si tengo más de tres?", "Junta las que tengan un interés parecido: suma los saldos y los pagos mínimos en una sola línea."),
  ]},
}


O = {k: html.escape(v) for k, v in OWNER.items()}
MAIL = f'<a href="mailto:{O["email"]}">{O["email"]}</a>'

# Páginas de texto: (título, descripción, h1, entradilla, cuerpo HTML)
DOCS = {
 "sobre-nosotros": ("Sobre esta web", "Quién hace Calculadoras financieras, cómo funcionan las calculadoras y por qué son gratis.",
  "Sobre esta web", "Calculadoras financieras sencillas, gratis y sin registro, hechas para tomar mejores decisiones con tu dinero.", f"""
<h2>Quién está detrás</h2>
<p>Calculadoras financieras es un proyecto personal de {O["name"]}. Nació de una idea sencilla: antes de firmar una hipoteca, contratar un fondo o decidir cuánto ahorrar, conviene hacer los números con calma y entender de dónde sale cada cifra.</p>
<h2>Cómo funcionan las calculadoras</h2>
<p>Cada calculadora usa fórmulas financieras estándar (interés compuesto, sistema francés de amortización, TAE, CAGR, regla del 4 %…) que se explican en la propia página, junto con un ejemplo práctico. Los cálculos se hacen en tu navegador: no pedimos registro ni datos personales, y los valores que escribes no salen de tu dispositivo.</p>
<h2>Qué no son</h2>
<p>Los resultados son estimaciones con supuestos simplificados, como rentabilidades constantes o la ausencia de impuestos en la mayoría de los cálculos. Sirven para comparar escenarios y entender el efecto de cada variable, pero no sustituyen el asesoramiento de un profesional ni las condiciones concretas que te ofrezca tu banco o tu gestora.</p>
<h2>Por qué son gratis</h2>
<p>La web se mantiene con publicidad. Los anuncios no influyen en los cálculos ni en los textos, y no recomendamos productos financieros concretos.</p>
<h2>Sugerencias y errores</h2>
<p>Si encuentras un error o echas en falta una calculadora, escríbenos a {MAIL}. Cada mensaje se lee.</p>"""),
 "contacto": ("Contacto", "Cómo ponerte en contacto con Calculadoras financieras.",
  "Contacto", "¿Una duda, una sugerencia o un error en algún cálculo? Escríbenos.", f"""
<h2>Correo electrónico</h2>
<p>Puedes escribirnos a {MAIL}. Respondemos normalmente en unos pocos días laborables.</p>
<p>Si nos avisas de un posible error, indica la calculadora y los valores que usaste para que podamos reproducirlo.</p>
<h2>Lo que no podemos hacer</h2>
<p>No ofrecemos asesoramiento financiero personalizado ni recomendamos productos concretos. Para una decisión importante, consulta con un asesor financiero o con tu entidad.</p>
<h2>Datos del titular</h2>
<p>{O["name"]} · NIF {O["nif"]} · {O["address"]}. Más información en el <a href="../aviso-legal/">aviso legal</a>.</p>"""),
 "aviso-legal": ("Aviso legal", "Aviso legal y condiciones de uso de Calculadoras financieras.",
  "Aviso legal", f"Última actualización: {UPDATED}.", f"""
<h2>Datos identificativos</h2>
<p>En cumplimiento del artículo 10 de la Ley 34/2002, de servicios de la sociedad de la información y de comercio electrónico (LSSI-CE), se informa de que este sitio web, {DOMAIN}, es titularidad de:</p>
<ul><li>Titular: {O["name"]}</li><li>NIF: {O["nif"]}</li><li>Domicilio: {O["address"]}</li><li>Correo electrónico: {MAIL}</li></ul>
<h2>Objeto y condiciones de uso</h2>
<p>Este sitio ofrece calculadoras y contenidos informativos sobre finanzas personales de forma gratuita y sin necesidad de registro. El acceso y uso de la web atribuye la condición de usuario e implica la aceptación de este aviso legal. El usuario se compromete a hacer un uso adecuado de los contenidos, conforme a la ley y a la buena fe.</p>
<h2>Carácter informativo y exclusión de responsabilidad</h2>
<p>Los resultados de las calculadoras son estimaciones basadas en los datos introducidos por el usuario y en supuestos simplificados. Tienen carácter meramente informativo y orientativo y no constituyen asesoramiento financiero, fiscal ni legal, ni una oferta o recomendación de ningún producto. Las rentabilidades pasadas no garantizan rentabilidades futuras.</p>
<p>El titular procura que los cálculos y contenidos sean correctos y estén actualizados, pero no garantiza la ausencia de errores y no se hace responsable de las decisiones que se tomen basándose en ellos. Antes de contratar cualquier producto financiero, consulta sus condiciones concretas y, si es necesario, a un profesional.</p>
<h2>Propiedad intelectual</h2>
<p>Los textos, el diseño y el código de esta web son propiedad del titular o se usan con licencia. Se permite enlazar a cualquier página y citar fragmentos breves indicando la fuente. No se permite su reproducción total con fines comerciales sin autorización.</p>
<h2>Enlaces y publicidad</h2>
<p>La web puede incluir enlaces a sitios de terceros y anuncios servidos por terceros. El titular no controla esos sitios ni el contenido de los anuncios, y no se responsabiliza de ellos.</p>
<p><strong>Enlaces de afiliación.</strong> Algunas páginas incluyen enlaces patrocinados a productos de entidades financieras, identificados con el rótulo «Enlaces patrocinados». Si el usuario contrata a través de ellos, el titular puede recibir una comisión del anunciante, sin coste adicional para el usuario. Estos enlaces no modifican los resultados de las calculadoras ni constituyen una recomendación o asesoramiento. Los programas se gestionan a través de redes de afiliación como Awin y financeAds.</p>
<h2>Protección de datos y cookies</h2>
<p>El tratamiento de datos personales se explica en la <a href="../privacidad/">política de privacidad</a> y el uso de cookies en la <a href="../cookies/">política de cookies</a>.</p>
<h2>Legislación aplicable</h2>
<p>Este aviso legal se rige por la legislación española. Para cualquier controversia, las partes se someten a los juzgados y tribunales que correspondan conforme a la normativa aplicable, y en el caso de consumidores, a los de su domicilio.</p>"""),
 "privacidad": ("Política de privacidad", "Cómo trata Calculadoras financieras los datos personales de sus visitantes.",
  "Política de privacidad", f"Última actualización: {UPDATED}.", f"""
<h2>Responsable del tratamiento</h2>
<p>{O["name"]}, NIF {O["nif"]}, con domicilio en {O["address"]}. Contacto: {MAIL}.</p>
<h2>Las calculadoras no recogen tus datos</h2>
<p>Los cálculos se hacen en tu navegador. Los importes, plazos y demás valores que introduces no se envían a ningún servidor. Para que no tengas que volver a escribirlos, la web guarda tus valores y la moneda elegida en el almacenamiento local de tu navegador; puedes borrarlos en cualquier momento con el botón «Valores de ejemplo» o borrando los datos del sitio en tu navegador.</p>
<h2>Datos que sí se tratan</h2>
<ul>
<li><strong>Datos técnicos de la visita.</strong> La web está alojada en GitHub Pages (GitHub, Inc.), que puede registrar tu dirección IP para servir la página y por motivos de seguridad. Base jurídica: interés legítimo en mostrar la web de forma segura y correcta (art. 6.1.f RGPD).</li>
<li><strong>Correos que nos envías.</strong> Si nos escribes, usaremos tu dirección y tu mensaje solo para responderte, y los conservaremos el tiempo necesario para atender tu consulta. Base jurídica: tu consentimiento al escribirnos (art. 6.1.a RGPD).</li>
<li><strong>Estadísticas de uso.</strong> Usamos Google Analytics para saber cuántas personas visitan la web, qué páginas y calculadoras usan, desde qué país aproximado y con qué tipo de dispositivo. No enviamos a Google los importes que escribes en las calculadoras, solo qué calculadora se ha usado. En el Espacio Económico Europeo, el Reino Unido y Suiza, Analytics solo usa cookies si lo aceptas en el mensaje de consentimiento. Base jurídica: tu consentimiento (art. 6.1.a RGPD).</li>
<li><strong>Publicidad.</strong> La web muestra o puede mostrar anuncios de Google AdSense. Google y sus socios pueden usar cookies e identificadores para mostrar anuncios, medir su rendimiento y, si lo aceptas, personalizarlos. Para los usuarios del Espacio Económico Europeo y el Reino Unido se pide el consentimiento mediante un mensaje de consentimiento antes de usar cookies no necesarias. Base jurídica: tu consentimiento (art. 6.1.a RGPD), que puedes retirar en cualquier momento. Más información en <a href="https://policies.google.com/technologies/partner-sites" rel="noopener">cómo usa Google los datos de los sitios que usan sus servicios</a>.</li>
</ul>
<h2>Destinatarios y transferencias internacionales</h2>
<p>No vendemos ni cedemos tus datos. Los proveedores citados (GitHub y Google) pueden tratar datos en Estados Unidos con las garantías previstas en el RGPD, como las cláusulas contractuales tipo de la Comisión Europea o el Marco de Privacidad de Datos UE-EE. UU.</p>
<h2>Tus derechos</h2>
<p>Puedes ejercer tus derechos de acceso, rectificación, supresión, oposición, limitación del tratamiento y portabilidad escribiendo a {MAIL}. Si consideras que no hemos atendido correctamente tu solicitud, puedes reclamar ante la Agencia Española de Protección de Datos (<a href="https://www.aepd.es" rel="noopener">www.aepd.es</a>).</p>
<h2>Menores</h2>
<p>La web no está dirigida a menores de 14 años y no recoge conscientemente sus datos.</p>
<h2>Cambios en esta política</h2>
<p>Si cambiamos la forma de tratar los datos, actualizaremos esta página y su fecha.</p>"""),
 "cookies": ("Política de cookies", "Qué cookies y tecnologías similares usa Calculadoras financieras y cómo gestionarlas.",
  "Política de cookies", f"Última actualización: {UPDATED}.", f"""
<h2>Qué son las cookies</h2>
<p>Las cookies y tecnologías similares (como el almacenamiento local) son pequeños archivos o datos que una web guarda en tu dispositivo para recordar información sobre tu visita.</p>
<h2>Almacenamiento propio, técnico</h2>
<p>La web guarda en el almacenamiento local de tu navegador los valores que introduces en las calculadoras y la moneda elegida, para conservarlos entre visitas. Es necesario para el servicio que pides, no se envía a ningún servidor y está exento de consentimiento (art. 22.2 LSSI-CE).</p>
<h2>Cookies de análisis</h2>
<p>Usamos Google Analytics para medir cuántas visitas recibe la web y qué calculadoras se usan. Si lo aceptas, Google Analytics instala cookies propias de este sitio (como <code>_ga</code> y <code>_ga_*</code>) que distinguen visitantes de forma anónima y duran hasta 2 años. Si no lo aceptas, no se instalan y Google solo recibe señales sin cookies para estimar el número de visitas.</p>
<h2>Cookies de terceros para publicidad</h2>
<p>Cuando se muestran anuncios de Google AdSense, Google y sus socios publicitarios pueden instalar cookies para mostrar anuncios, limitar las veces que ves el mismo anuncio, medir resultados, prevenir el fraude y, si lo aceptas, personalizar los anuncios según tus intereses. Estas cookies solo se usan si das tu consentimiento en el mensaje que aparece al entrar en la web (salvo las estrictamente necesarias para servir el anuncio y prevenir el fraude, según la configuración de Google).</p>
<p>La lista de cookies que usa Google y su finalidad está en <a href="https://policies.google.com/technologies/cookies" rel="noopener">la política de cookies de Google</a>. Puedes gestionar la personalización de anuncios en <a href="https://adssettings.google.com" rel="noopener">la configuración de anuncios de Google</a>.</p>
<h2>Enlaces de afiliación</h2>
<p>Los enlaces del recuadro «Enlaces patrocinados» llevan a la web del anunciante a través de una red de afiliación (Awin o financeAds). Esta web no instala cookies por mostrarlos; al hacer clic, la red de afiliación y el anunciante pueden usar cookies o identificadores en sus propios sitios para atribuir la contratación al enlace, según sus políticas de privacidad y cookies, que puedes consultar en sus webs.</p>
<h2>Cómo cambiar o retirar tu consentimiento</h2>
<p>Puedes cambiar tu elección en cualquier momento desde el enlace de privacidad del mensaje de consentimiento, o borrando las cookies de este sitio en tu navegador. También puedes bloquear las cookies desde la configuración de tu navegador; si lo haces, las calculadoras seguirán funcionando.</p>
<h2>Más información</h2>
<p>Para cualquier duda, escribe a {MAIL} o consulta la <a href="../privacidad/">política de privacidad</a>.</p>"""),
}


def esc(s):
    return html.escape(s, quote=True)


def gtag_tag():
    if not GTAG:
        return ""
    on = "{ad_storage:'granted',ad_user_data:'granted',ad_personalization:'granted',analytics_storage:'granted'}"
    off = ("{ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied',analytics_storage:'denied',"
           f"wait_for_update:500,region:{json.dumps(CONSENT_REGIONS)}}}")
    return ("<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}"
            f"gtag('consent','default',{on});gtag('consent','default',{off});gtag('js',new Date());</script>\n"
            f'<script async src="https://www.googletagmanager.com/gtm.js?id={GTAG}"></script>')


def ads_tag():
    if not ADSENSE:
        return gtag_tag()
    return gtag_tag() + "\n" + _adsense()


def _adsense():
    pub = ADSENSE if ADSENSE.startswith("ca-") else "ca-" + ADSENSE
    return (f'<meta name="google-adsense-account" content="{pub}">\n'
            f'<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client={pub}" crossorigin="anonymous"></script>')


def sin_anuncios(page):
    """Quita el script de anuncios (deja la medición y la etiqueta de verificación de AdSense).

    AdSense prohíbe anuncios en páginas sin contenido propio (avisos legales, contacto, índices de navegación, 404):
    se usa en todas ellas para no arriesgar la cuenta."""
    return re.sub(r'\n?<script async src="https://pagead2\.googlesyndication\.com/[^"]*"[^>]*></script>', "", page)


def pais_of(calc):
    return EXTRAS.get(calc, {}).get("pais")


def guides_for(calc, n=4):
    """Guías para el bloque "Guías relacionadas": primero la de esta calculadora, luego las del mismo país
    (o de calculadoras generales relacionadas), para que ninguna guía quede casi sin enlaces internos."""
    pais = pais_of(calc)
    rel = RELACIONADAS.get(calc, [])
    exact = [g for g in GUIDES if g["calc"] == calc]
    near = [g for g in GUIDES if g not in exact and (
        (pais and pais_of(g["calc"]) == pais) or (not pais and g["calc"] in rel))]
    return (exact + near)[:max(n, len(exact))]


def render_guide(tpl, g):
    names = dict((i, n) for i, n, _ in calc_list(tpl))
    names.update({k: e["name"].split(" (")[0] for k, e in EXTRAS.items()})
    name = names.get(g["calc"], "la calculadora")
    pais = pais_of(g["calc"])
    rest = [o for o in GUIDES if o["slug"] != g["slug"]]
    cerca = [o for o in rest if (pais and pais_of(o["calc"]) == pais) or
             (not pais and not pais_of(o["calc"]) and o["calc"] in RELACIONADAS.get(g["calc"], []) + [g["calc"]])]
    others = (cerca + [o for o in rest if o not in cerca])[:5]
    body = (g["body"] +
            f'<div class="cta"><p><b>Haz tus propios números</b></p><p>Cambia los datos del ejemplo por los tuyos en la '
            f'<a href="/{g["calc"]}/">calculadora de {esc(name.lower())}</a>: gratis y sin registro.</p></div>'
            '<h2>Otras guías</h2><ul>' + "".join(f'<li><a href="/guias/{o["slug"]}/">{esc(o["h1"])}</a></li>' for o in others) + "</ul>")
    out = render_doc(tpl, "guias/" + g["slug"], (g["title"], g["desc"], g["h1"], g["intro"], body))
    out = out.replace('href="../', 'href="/')
    url = BASE + "guias/" + g["slug"] + "/"
    art = {"@context": "https://schema.org", "@type": "Article", "headline": g["h1"], "description": g["desc"],
           "inLanguage": "es", "mainEntityOfPage": url, "datePublished": "2026-12-12",
           "author": {"@type": "Person", "name": OWNER["name"]}, "publisher": {"@type": "Organization", "name": SITE, "url": BASE},
           "image": BASE + "og.png"}
    crumbs = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": SITE, "item": BASE},
        {"@type": "ListItem", "position": 2, "name": "Guías", "item": BASE + "guias/"},
        {"@type": "ListItem", "position": 3, "name": g["h1"], "item": url}]}
    out = re.sub(r'<script type="application/ld\+json">.*?</script>',
                 lambda m: '<script type="application/ld+json">' + json.dumps([art, crumbs], ensure_ascii=False).replace("</", "<\\/") + "</script>",
                 out, count=1, flags=re.S)
    out = out.replace('<meta property="og:type" content="website">', '<meta property="og:type" content="article">')
    return out


def render_guides_index(tpl):
    body = "<ul class=\"glist\">" + "".join(
        f'<li><a href="{g["slug"]}/"><b>{esc(g["h1"])}</b></a><br><span>{esc(g["desc"])}</span></li>' for g in GUIDES) + "</ul>"
    out = render_doc(tpl, "guias", ("Guías de finanzas personales", "Guías con ejemplos y cifras reales sobre hipotecas, ahorro, inversión, jubilación y deudas, cada una con su calculadora.",
                                     "Guías de finanzas personales", "Respuestas claras, con ejemplos y números, a las dudas más habituales sobre tu dinero.", body))
    return out


def render_doc(tpl, key, d):
    """Página de texto: misma cabecera, estilos y pie que las calculadoras, sin calculadora."""
    title, desc, h1, intro, body = d
    p = {"calc": "", "title": f"{title} | {SITE}", "desc": desc, "h1": h1, "intro": intro, "art": []}
    out = render(tpl, key, p, "../")
    out = re.sub(r'\s*<label class="cur">.*?</label>', "", out, flags=re.S)
    start = out.index('<div class="band" style="padding-block:0 16px">')
    end = out.index("<footer")
    mid = f'<section class="band doc"><div class="wrap">{body}\n<a class="back" href="../">← Volver a las calculadoras</a></div></section>\n\n'
    out = out[:start] + mid + out[end:]
    out = re.sub(r"<script>\n\{.*?</script>\n", "", out, flags=re.S)
    return out


def calc_list(tpl):
    """(id, nombre, descripción) de cada calculadora, leídos del array C del script de la plantilla."""
    return re.findall(r"\{id:'([^']+)',name:'([^']+)',desc:'([^']+)'", tpl)


def nav_html(tpl, key, root):
    items = ([(e["id"], e["name"]) for e in pais_calcs(EXTRAS[key]["pais"])] if key in EXTRAS
             else [(i, n) for i, n, _ in calc_list(tpl)])
    return "".join(f'<a href="{root}{i}/" data-id="{i}"' + (' aria-current="page"' if i == key else "") + f">{esc(n)}</a>"
                   for i, n in items)


# Las más buscadas (Google Ads Keyword Planner, búsquedas/mes): enlazadas desde todas las páginas.
# La fábrica actualiza esta lista cuando mide volúmenes nuevos (FABRICA.md).
TOP = ["sueldo-neto-espana", "plazo-fijo-argentina", "interes-compuesto", "prestamo", "letras-del-tesoro-espana",
       "iva-espana", "prima-antiguedad-mexico", "finiquito-mexico", "iva-mexico", "cetes-mexico", "aguinaldo-mexico", "pension-jubilacion-espana",
       # 19/12/2026, Keyword Planner México: "calculadora isr" 22.200, "tabla isr 2026" 14.800, "calculadora prima vacacional" 5.400,
       # "calculadora de sueldo neto" 3.600 al mes; ya salen en posiciones 4-12 y tenían pocos enlaces internos.
       # 01/01/2027: la guía de 2027 sustituye a la de 2026 en TOP ("tabla isr 2026" 14.800/mes; "tabla isr 2027" 30 y subiendo con el año nuevo).
       "isr-mensual-mexico", "guias/tabla-isr-2027", "vacaciones-mexico", "sueldo-neto-mexico",
       # 20/12/2026, Keyword Planner España: "smi 2026" 60.500 al mes y "smi 2027" 3.600 antes de que entre en vigor.
       "guias/smi-2027",
       # 28/12/2026, Keyword Planner España: "calendario laboral 2027" 14.800 al mes, "festivos 2027" 6.600, "puentes 2027" 880.
       "guias/calendario-laboral-2027"]


# Calculadoras generales relacionadas para el bloque "Sigue calculando"
RELACIONADAS = {
    "presupuesto-50-30-20": ["objetivo", "deudas", "interes-compuesto", "jubilacion", "porcentajes"],
    "bonos-tir": ["van-tir", "rentabilidad", "cagr", "deposito", "interes-compuesto"],
    "interes-compuesto": ["interes-simple", "objetivo", "regla-del-72", "jubilacion", "comisiones", "dividendos"],
    "prestamo": ["calcular-tin", "amortizar-hipoteca", "cuanta-hipoteca", "alquilar-o-comprar", "deudas", "interes-compuesto"],
    "amortizar-hipoteca": ["prestamo", "cuanta-hipoteca", "deudas", "interes-compuesto"],
    "objetivo": ["interes-compuesto", "cuenta-remunerada", "deposito", "inflacion"],
    "jubilacion": ["interes-compuesto", "comisiones", "objetivo", "inflacion"],
    "inflacion": ["interes-compuesto", "descuentos", "deposito", "cuenta-remunerada"],
    "rentabilidad": ["roi", "cagr", "van-tir", "interes-compuesto", "dividendos", "comisiones", "inflacion"],
    "comisiones": ["fondo-indexado", "interes-compuesto", "rentabilidad", "jubilacion", "dividendos"],
    "cuanta-hipoteca": ["prestamo", "amortizar-hipoteca", "alquilar-o-comprar", "objetivo"],
    "alquilar-o-comprar": ["cuanta-hipoteca", "prestamo", "interes-compuesto", "inflacion"],
    "deposito": ["cuenta-remunerada", "interes-simple", "interes-compuesto", "inflacion", "objetivo"],
    "cuenta-remunerada": ["deposito", "interes-compuesto", "objetivo", "inflacion"],
    "dividendos": ["rentabilidad", "interes-compuesto", "comisiones", "jubilacion"],
    "deudas": ["prestamo", "amortizar-hipoteca", "objetivo", "descuentos"],
    "descuentos": ["porcentajes", "margen-de-beneficio", "inflacion", "deudas"],
    "porcentajes": ["descuentos", "margen-de-beneficio", "interes-compuesto", "inflacion"],
    "margen-de-beneficio": ["roi", "punto-de-equilibrio", "porcentajes", "descuentos", "rentabilidad"],
    "punto-de-equilibrio": ["margen-de-beneficio", "porcentajes", "prestamo", "rentabilidad"],
    "interes-simple": ["interes-compuesto", "deposito", "prestamo", "porcentajes"],
    "van-tir": ["rentabilidad", "punto-de-equilibrio", "margen-de-beneficio", "interes-compuesto"],
    "leasing": ["prestamo", "interes-simple", "punto-de-equilibrio", "margen-de-beneficio"],
    "fondo-indexado": ["comisiones", "aportaciones-o-todo-de-golpe", "interes-compuesto", "inflacion", "jubilacion", "objetivo"],
    "regla-del-72": ["interes-compuesto", "inflacion", "rentabilidad", "fondo-indexado"],
    "horas-trabajadas": ["calculadora-de-horas", "porcentajes", "descuentos", "margen-de-beneficio", "objetivo"],
    "calculadora-de-horas": ["horas-trabajadas", "porcentajes", "descuentos", "margen-de-beneficio"],
    "cagr": ["rentabilidad", "regla-del-72", "interes-compuesto", "van-tir", "inflacion"],
    "roi": ["rentabilidad", "cagr", "van-tir", "margen-de-beneficio", "punto-de-equilibrio"],
    "valor-presente": ["interes-compuesto", "van-tir", "bonos-tir", "inflacion", "objetivo"],
    "salario-por-hora": ["horas-trabajadas", "calculadora-de-horas", "porcentajes", "presupuesto-50-30-20"],
    "calcular-tin": ["prestamo", "comisiones", "interes-simple", "deudas"],
    "contador-de-dias": ["calculadora-de-horas", "horas-trabajadas", "interes-simple", "deposito"],
    "aportaciones-o-todo-de-golpe": ["fondo-indexado", "interes-compuesto", "comisiones", "rentabilidad", "regla-del-72"],
}


# Calculadoras de país que se enlazan primero entre sí (en los dos sentidos) en "Más calculadoras para…" y "Sigue calculando".
# Sin esto, las páginas nuevas de un país con muchas calculadoras solo recibirían el enlace de su página de país.
RELACIONADAS_PAIS = [
    ("complemento-brecha-genero-espana", "pension-jubilacion-espana"), ("complemento-brecha-genero-espana", "pension-viudedad-espana"), ("complemento-brecha-genero-espana", "jubilacion-anticipada-espana"), ("complemento-brecha-genero-espana", "incapacidad-permanente-espana"),
    ("ppr-mexico", "impuesto-renta-anual-mexico"), ("ppr-mexico", "calculadora-afore-mexico"), ("ppr-mexico", "pension-ley-97-mexico"),
    ("fondo-ahorro-mexico", "sueldo-neto-mexico"), ("fondo-ahorro-mexico", "nomina-mexico"), ("fondo-ahorro-mexico", "isr-mensual-mexico"),
    ("salario-diario-mexico", "salario-diario-integrado-mexico"), ("salario-diario-mexico", "finiquito-mexico"), ("salario-diario-mexico", "horas-extra-mexico"), ("salario-diario-mexico", "aguinaldo-mexico"),
    ("depreciacion-mexico", "resico-mexico"), ("depreciacion-mexico", "honorarios-mexico"), ("depreciacion-mexico", "credito-automotriz-mexico"),
    ("impuesto-matriculacion-espana", "prestamo-personal-espana"), ("impuesto-matriculacion-espana", "tae-espana"),
    ("prestamo-personal-espana", "tae-espana"), ("prestamo-personal-espana", "revision-hipoteca-espana"), ("prestamo-personal-espana", "intereses-de-demora-espana"),
    ("permiso-lactancia-espana", "reduccion-jornada-espana"), ("permiso-lactancia-espana", "prestacion-nacimiento-espana"),
    ("cat-mexico", "tarjeta-credito-mexico"), ("cat-mexico", "credito-automotriz-mexico"), ("cat-mexico", "credito-fonacot-mexico"),
    ("recargos-sat-mexico", "isr-mensual-mexico"), ("recargos-sat-mexico", "impuesto-renta-anual-mexico"), ("recargos-sat-mexico", "resico-mexico"),
    ("retencion-irpf-espana", "sueldo-neto-espana"), ("retencion-irpf-espana", "paga-extra-espana"),
    ("embargo-nomina-espana", "sueldo-neto-espana"), ("embargo-nomina-espana", "retencion-irpf-espana"),
    ("embargo-nomina-espana", "finiquito-espana"), ("embargo-nomina-espana", "intereses-de-demora-espana"),
    ("iva-irpf-factura-espana", "iva-espana"), ("iva-irpf-factura-espana", "cuota-autonomos-espana"),
    ("iva-irpf-factura-espana", "retencion-irpf-espana"), ("intereses-de-demora-espana", "iva-irpf-factura-espana"),
    ("intereses-de-demora-espana", "tae-espana"), ("actualizar-alquiler-espana", "plusvalia-municipal-espana"),
    ("actualizar-alquiler-espana", "ganancia-patrimonial-espana"), ("actualizar-alquiler-espana", "intereses-de-demora-espana"),
    ("credito-hipotecario-mexico", "credito-automotriz-mexico"), ("credito-hipotecario-mexico", "sueldo-neto-mexico"),
    ("credito-hipotecario-mexico", "impuesto-renta-anual-mexico"), ("credito-automotriz-mexico", "cetes-mexico"),
    ("credito-automotriz-mexico", "iva-mexico"), ("credito-automotriz-mexico", "sueldo-neto-mexico"),
    # 21/12/2026: calculadoras nuevas de la tanda
    ("nomina-mexico", "sueldo-neto-mexico"), ("nomina-mexico", "isr-mensual-mexico"), ("nomina-mexico", "horas-extra-mexico"),
    ("pension-imss-ley-73-mexico", "modalidad-40-mexico"), ("pension-imss-ley-73-mexico", "salario-diario-integrado-mexico"),
    ("modalidad-40-mexico", "salario-diario-integrado-mexico"),
    # 02/01/2027: jubilación ISSSTE décimo transitorio junto a las pensiones del IMSS y la Afore
    ("issste-decimo-transitorio-mexico", "pension-imss-ley-73-mexico"), ("issste-decimo-transitorio-mexico", "calculadora-afore-mexico"),
    ("issste-decimo-transitorio-mexico", "pension-ley-97-mexico"), ("indemnizacion-despido-espana", "finiquito-espana"), ("indemnizacion-despido-espana", "paro-espana"),
    ("jubilacion-anticipada-espana", "pension-jubilacion-espana"), ("pension-viudedad-espana", "pension-jubilacion-espana"),
    ("pension-viudedad-espana", "jubilacion-anticipada-espana"), ("baja-laboral-espana", "sueldo-neto-espana"),
    ("baja-laboral-espana", "finiquito-espana"), ("revision-hipoteca-espana", "tae-espana"),
    ("indemnizacion-despido-argentina", "aguinaldo-argentina"),
    # 22/12/2026: cuotas IMSS e IEPS
    ("cuotas-imss-mexico", "salario-diario-integrado-mexico"), ("cuotas-imss-mexico", "nomina-mexico"),
    ("ieps-mexico", "iva-mexico"),
    ("isr-aguinaldo-mexico", "aguinaldo-mexico"), ("isr-aguinaldo-mexico", "isr-mensual-mexico"),
    ("credito-fonacot-mexico", "credito-automotriz-mexico"), ("credito-fonacot-mexico", "sueldo-neto-mexico"),
    ("coste-empresa-trabajador-espana", "sueldo-neto-espana"), ("coste-empresa-trabajador-espana", "retencion-irpf-espana"),
    ("paro-espana", "finiquito-espana"), ("paro-espana", "indemnizacion-despido-espana"), ("paro-espana", "baja-laboral-espana"),
    ("rentabilidad-alquiler-espana", "actualizar-alquiler-espana"), ("rentabilidad-alquiler-espana", "revision-hipoteca-espana"),
    ("credito-uva-argentina", "plazo-fijo-argentina"),
]


def orden_pais(key):
    """Orden de las calculadoras del mismo país: primero las relacionadas con esta, luego las de TOP."""
    cerca = {b if a == key else a for a, b in RELACIONADAS_PAIS if key in (a, b)}
    top = {i: n for n, i in enumerate(TOP)}
    return lambda e: (e["id"] not in cerca, top.get(e["id"], 99))


def top_html(tpl, root):
    names = {i: n for i, n, _ in calc_list(tpl)}
    names.update({k: e["name"] for k, e in EXTRAS.items()})
    names.update({"guias/" + g["slug"]: g["h1"].split(":")[0] for g in GUIDES})
    return "".join(f'<a href="{root}{i}/">{esc(names[i])}</a>' for i in TOP if i in names)


def all_html(tpl, root):
    gen = "".join(f'<a href="{root}{i}/"><b>{esc(n)}</b><span>{esc(d)}</span></a>' for i, n, d in calc_list(tpl))
    paises = "".join(f'<a href="{root}pais/{PAISES[c][2]}/"><b>Calculadoras de {esc(PAISES[c][0])}</b>'
                     f'<span>{len(pais_calcs(c))} con las leyes y cifras oficiales de {esc(PAISES[c][0])}.</span></a>'
                     for c in PAISES if pais_calcs(c))
    return gen + paises


def render_pais(tpl, code):
    nombre, _, slug = PAISES[code]
    cs = pais_calcs(code)
    body = (f"<p>Calculadoras adaptadas a {esc(nombre)}: usan las leyes, impuestos y cifras oficiales del país, "
            "con la fuente citada en cada una.</p><ul class=\"glist\">" +
            "".join(f'<li><a href="/{e["id"]}/"><b>{esc(e["name"])}</b></a><br><span>{esc(e["cdesc"])}</span></li>' for e in cs) +
            "</ul><p>Además puedes usar las <a href=\"/\">calculadoras generales</a> (interés compuesto, préstamos, ahorro…) "
            f"en la moneda de {esc(nombre)}.</p>")
    out = render_doc(tpl, "pais/" + slug, (f"Calculadoras financieras para {nombre}",
                                            f"Calculadoras gratis para {nombre}: " + ", ".join(e["name"].split(" (")[0] for e in cs[:6]) + ". Con cifras oficiales.",
                                            f"Calculadoras financieras para {nombre}",
                                            f"{len(cs)} calculadoras con las normas y cifras oficiales de {nombre}.", body))
    return out.replace('href="../', 'href="/')


def render(tpl, key, p, root):
    url = BASE + ("" if key is None else key + "/")
    art = "".join(f"<{'h2' if i == 0 else 'h3'}>{esc(h)}</{'h2' if i == 0 else 'h3'}><p>{esc(t)}</p>" for i, (h, t) in enumerate(p["art"]))
    ex = EXTRAS.get(key)
    if p.get("faq"):
        art += "<h3>Preguntas frecuentes</h3>" + "".join(
            f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in p["faq"])
    if ex:
        otros = [e for e in EXTRAS.values() if e.get("tema") == ex.get("tema") and e["id"] != key]
        if otros:
            art += ("<h3>Esta calculadora en otros países</h3><ul>" +
                    "".join(f'<li><a href="{root}{e["id"]}/">{esc(e["h1"])}</a></li>' for e in otros) + "</ul>")
        mas = sorted([e for e in pais_calcs(ex["pais"]) if e["id"] != key], key=orden_pais(key))[:8]
        if mas:
            art += (f"<h3>Más calculadoras para {esc(PAISES[ex['pais']][0])}</h3><ul>" +
                    "".join(f'<li><a href="{root}{e["id"]}/">{esc(e["h1"])}</a></li>' for e in mas) + "</ul>")
        art += ("<h3>Fuentes oficiales</h3><ul>" +
                "".join(f'<li><a href="{esc(u)}" rel="noopener" target="_blank">{esc(n)}</a></li>' for n, u in ex["fuentes"]) +
                f"</ul><p>Cifras revisadas: {esc(ex['vigente'])}. Si la norma cambia, actualizamos la calculadora.</p>")
    afs = AFILIADOS.get(key or p.get("calc") or "", [])
    if afs:
        art = ('<aside class="afi" aria-label="Enlaces patrocinados"><p class="afi-t">Enlaces patrocinados</p><ul>' +
               "".join(f'<li><a href="{esc(a["url"])}" rel="sponsored nofollow noopener" target="_blank">{esc(a["marca"])}</a>'
                       f'<span>{esc(a["texto"])}</span></li>' for a in afs) +
               '</ul><p class="afi-n">Si contratas a través de estos enlaces, la web puede recibir una comisión sin coste para ti. '
               'No cambia los resultados de la calculadora ni supone una recomendación.</p></aside>') + art
    rel = guides_for(key) if key else GUIDES
    if rel and p["art"]:
        art += ("<h3>Guías relacionadas</h3><ul>" +
                "".join(f'<li><a href="{root}guias/{g["slug"]}/">{esc(g["h1"])}</a></li>' for g in rel) + "</ul>")
    if p["art"]:
        ld = {"@context": "https://schema.org", "@type": "WebApplication", "name": p["title"], "url": url,
              "description": p["desc"], "applicationCategory": "FinanceApplication", "operatingSystem": "Web",
              "inLanguage": "es", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"}}
    else:
        ld = {"@context": "https://schema.org", "@type": "WebPage", "name": p["title"], "url": url,
              "description": p["desc"], "inLanguage": "es"}
    if key is None:
        ld = [ld, {"@context": "https://schema.org", "@type": "WebSite", "name": SITE, "url": BASE, "inLanguage": "es"}]
    else:
        items = [{"@type": "ListItem", "position": 1, "name": SITE, "item": BASE}]
        if ex:
            items.append({"@type": "ListItem", "position": 2, "name": PAISES[ex["pais"]][0], "item": BASE + "pais/" + PAISES[ex["pais"]][2] + "/"})
        items.append({"@type": "ListItem", "position": len(items) + 1, "name": p.get("h1") or p["title"], "item": url})
        ld = [ld, {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": items}]
        if p.get("faq"):
            ld.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
                {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in p["faq"]]})
    # Ruta de navegación visible, fecha de actualización y "Sigue calculando" (permanencia y enlazado interno)
    crumbs = rel = upd = ""
    if key is not None:
        cr = [f'<a href="{root}">Inicio</a>']
        if ex:
            cr.append(f'<a href="{root}pais/{PAISES[ex["pais"]][2]}/">{esc(PAISES[ex["pais"]][0])}</a>')
        cr.append(f'<span aria-current="page">{esc(p.get("h1") or p["title"])}</span>')
        crumbs = '<nav class="crumbs" aria-label="Ruta">' + '<span aria-hidden="true">›</span>'.join(cr) + "</nav>"
    if p["art"]:
        mes = ex["vigente"] if ex else UPDATED.split(" ", 2)[2]
        upd = f'<p class="upd">Actualizado: {esc(mes)} · {"cifras de fuentes oficiales" if ex else "fórmulas explicadas paso a paso"}</p>'
        if ex:
            cand = sorted((e for e in pais_calcs(ex["pais"]) if e["id"] != key), key=orden_pais(key))
            cards = [(e["id"], e["name"], e["cdesc"]) for e in cand[:4]]
        else:
            gl = {i: (n, d) for i, n, d in calc_list(tpl)}
            pref = RELACIONADAS.get(key or p.get("calc"), [])
            ids = [i for i in pref if i in gl] + [i for i in gl if i not in pref and i != (key or p.get("calc"))]
            cards = [(i, gl[i][0], gl[i][1]) for i in ids[:4]]
        if cards:
            rel = ('<section class="band rel"><div class="wrap"><h2>Sigue calculando</h2><div class="cards">' +
                   "".join(f'<a href="{root}{i}/"><b>{esc(n)}</b><span>{esc(d)}</span></a>' for i, n, d in cards) +
                   "</div></div></section>")
    rep = {"{{HOMEATTR}}": " data-home" if key is None else "", "{{CRUMBS}}": crumbs, "{{UPD}}": upd, "{{REL}}": rel,
           "{{TITLE}}": esc(p["title"]), "{{DESC}}": esc(p["desc"]), "{{URL}}": url, "{{VERIFY}}": VERIFY, "{{ADS}}": ads_tag(), "{{BASE}}": BASE,
           "{{NAV}}": nav_html(tpl, key or p.get("calc"), root), "{{TOP}}": top_html(tpl, root), "{{ALL}}": all_html(tpl, root),
           "{{LD}}": json.dumps(ld, ensure_ascii=False).replace("</", "<\\/"), "{{CALC}}": key or p["calc"],
           "{{ROOT}}": root, "{{H1}}": esc(p["h1"]), "{{INTRO}}": esc(p["intro"]), "{{ARTICLE}}": art,
           "{{CUR}}": PAISES[ex["pais"]][1] if ex else ""}
    pre = PRE.get(key or p.get("calc"), {})
    for k in ("t", "d", "big", "bigl", "form", "stats", "tbl", "note"):
        rep["{{P_" + k.upper() + "}}"] = pre.get(k, "")
    for a, b in rep.items():
        tpl = tpl.replace(a, b)
    return tpl.replace("/*{{EXTRA}}*/", "," + ex["js"] if ex else "")


def main(out):
    here = os.path.dirname(os.path.abspath(__file__))
    tpl = open(os.path.join(here, "template.html"), encoding="utf-8").read()
    os.makedirs(out, exist_ok=True)
    prerender({**{k: "EUR" for k in PAGES}, **{k: PAISES[e["pais"]][1] for k, e in EXTRAS.items()}})
    open(os.path.join(out, "index.html"), "w", encoding="utf-8").write(render(tpl, None, HOME, "./"))
    for k, p in {**PAGES, **EXTRAS}.items():
        os.makedirs(os.path.join(out, k), exist_ok=True)
        open(os.path.join(out, k, "index.html"), "w", encoding="utf-8").write(render(tpl, k, p, "../"))
    for k, d in DOCS.items():
        os.makedirs(os.path.join(out, k), exist_ok=True)
        open(os.path.join(out, k, "index.html"), "w", encoding="utf-8").write(sin_anuncios(render_doc(tpl, k, d)))
    os.makedirs(os.path.join(out, "guias"), exist_ok=True)
    open(os.path.join(out, "guias", "index.html"), "w", encoding="utf-8").write(sin_anuncios(render_guides_index(tpl)))
    for g in GUIDES:
        os.makedirs(os.path.join(out, "guias", g["slug"]), exist_ok=True)
        open(os.path.join(out, "guias", g["slug"], "index.html"), "w", encoding="utf-8").write(render_guide(tpl, g))
    for code, (_, _, slug) in PAISES.items():
        if pais_calcs(code):
            os.makedirs(os.path.join(out, "pais", slug), exist_ok=True)
            open(os.path.join(out, "pais", slug, "index.html"), "w", encoding="utf-8").write(sin_anuncios(render_pais(tpl, code)))
    nf = ("Página no encontrada", "Esta página no existe.", "Página no encontrada",
          "La dirección que buscas no existe o ha cambiado.",
          '<h2>Prueba con una calculadora</h2><p>Vuelve al inicio o elige una calculadora:</p><p>' +
          " · ".join(f'<a href="/{i}/">{esc(n)}</a>' for i, n, _ in calc_list(tpl)) + "</p>")
    page = render_doc(tpl, "404", nf).replace('href="../', 'href="/').replace('<meta name="robots" content="index, follow">', '<meta name="robots" content="noindex">')
    page = sin_anuncios(re.sub(r'\s*<link rel="canonical"[^>]*>', "", page))
    open(os.path.join(out, "404.html"), "w", encoding="utf-8").write(page)
    today = datetime.date.today().isoformat()
    urls = ([BASE] + [BASE + k + "/" for k in PAGES] + [BASE + k + "/" for k in EXTRAS]
            + [BASE + "pais/" + PAISES[c][2] + "/" for c in PAISES if pais_calcs(c)] + [BASE + "guias/"] + [BASE + "guias/" + g["slug"] + "/" for g in GUIDES]
            + [BASE + k + "/" for k in DOCS])
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    sm += "".join(f"  <url><loc>{u}</loc><lastmod>{today}</lastmod></url>\n" for u in urls) + "</urlset>\n"
    open(os.path.join(out, "sitemap.xml"), "w").write(sm)
    open(os.path.join(out, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nDisallow: /src/\n\nSitemap: {BASE}sitemap.xml\n")
    open(os.path.join(out, ".nojekyll"), "w").write("")
    open(os.path.join(out, "CNAME"), "w").write(DOMAIN + "\n")
    ads = os.path.join(out, "ads.txt")
    if ADSENSE:
        pub = ADSENSE.removeprefix("ca-")
        open(ads, "w").write(f"google.com, {pub}, DIRECT, f08c47fec0942fa0\n")
    elif os.path.exists(ads):
        os.remove(ads)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
