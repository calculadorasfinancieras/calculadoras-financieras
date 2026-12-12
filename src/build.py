#!/usr/bin/env python3
"""Genera la web estática: una página por calculadora, sitemap y robots.

Uso: python3 build.py DESTINO
Edita los textos de PAGES y vuelve a ejecutar.
"""
import html, json, os, sys, datetime

BASE = "https://calculadorasfinancieras.github.io/calculadoras-financieras/"
VERIFY = '<meta name="google-site-verification" content="VNfVg-lLTxWsKZvLGAZRYpInCeOtVbYJbSjNbuJ-lYA">'
SITE = "Calculadoras financieras"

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
  "title": "Calculadora de interés compuesto con aportaciones mensuales",
  "desc": "Calcula cuánto crecerá tu dinero con interés compuesto y aportaciones mensuales. Gráfico por años, intereses generados y valor ajustado por inflación.",
  "h1": "Calculadora de interés compuesto",
  "intro": "Descubre cuánto puede crecer tu dinero si reinviertes los intereses y aportas una cantidad cada mes.",
  "art": [
   ("¿Qué es el interés compuesto?",
    "Es el interés que se calcula sobre el capital inicial más los intereses ya acumulados. Cada año ganas intereses sobre una base mayor, por eso el crecimiento se acelera con el tiempo. La fórmula básica es VF = P·(1 + r/m)^(m·n), donde P es el capital, r el tipo anual, m las veces que se capitaliza al año y n los años."),
   ("¿Cómo se calcula con aportaciones mensuales?",
    "La calculadora simula mes a mes: al saldo se le suma el interés del mes (tipo anual dividido entre 12) y después la aportación. Puedes indicar una subida anual de la aportación para reflejar que ahorrarás más cuando suba tu sueldo."),
   ("¿Por qué importa la inflación?",
    "Un saldo de 200.000 € dentro de 25 años no comprará lo mismo que hoy. El dato «en dinero de hoy» divide el saldo final entre la inflación acumulada para mostrar su poder de compra real."),
  ]},
 "prestamo": {
  "title": "Calculadora de hipoteca y préstamos: cuota y cuadro de amortización",
  "desc": "Calcula la cuota mensual de tu hipoteca o préstamo, los intereses totales y el cuadro de amortización anual por el sistema francés. Incluye amortización anticipada.",
  "h1": "Calculadora de hipoteca y préstamos",
  "intro": "Calcula la cuota mensual, cuánto pagarás de intereses y cómo baja la deuda cada año.",
  "art": [
   ("¿Cómo se calcula la cuota de una hipoteca?",
    "Casi todas las hipotecas y préstamos personales usan el sistema francés: una cuota fija durante toda la vida del préstamo. La fórmula es cuota = C·i / (1 − (1 + i)^−N), donde C es el importe, i el tipo mensual (TIN anual entre 12) y N el número de cuotas."),
   ("¿Por qué al principio pago casi todo intereses?",
    "Los intereses de cada mes se calculan sobre la deuda pendiente. Al principio la deuda es máxima, así que la mayor parte de la cuota son intereses; con los años la parte de capital amortizado va creciendo. Lo verás en el gráfico de barras."),
   ("¿Merece la pena amortizar anticipadamente?",
    "Cada euro que adelantas deja de generar intereses el resto del plazo. Prueba a poner una amortización anticipada anual y compara los intereses totales y los años que tardas en liquidar el préstamo. Revisa antes si tu banco cobra comisión por amortizar."),
  ]},
 "objetivo": {
  "title": "Calculadora de ahorro: cuánto ahorrar al mes para tu meta",
  "desc": "Calcula cuánto tienes que ahorrar cada mes para alcanzar una cantidad en un plazo, teniendo en cuenta tu ahorro actual y la rentabilidad.",
  "h1": "Calculadora de objetivo de ahorro",
  "intro": "Dinos cuánto quieres reunir y en cuánto tiempo, y te decimos cuánto apartar cada mes.",
  "art": [
   ("¿Cómo se calcula el ahorro mensual necesario?",
    "Primero se calcula en cuánto se convertirá tu ahorro actual con la rentabilidad indicada. Lo que falte hasta la meta se reparte en aportaciones mensuales iguales que también generan rentabilidad, usando la fórmula de una renta periódica."),
   ("Ideas para cumplir tu objetivo",
    "Programa una transferencia automática el día que cobras, guarda el dinero en una cuenta separada y, si el plazo es superior a cinco años, valora productos con algo más de rentabilidad. Para plazos cortos prioriza la seguridad: una cuenta remunerada o un depósito."),
  ]},
 "jubilacion": {
  "title": "Calculadora de jubilación e independencia financiera (FIRE)",
  "desc": "Calcula cuántos años te faltan para la independencia financiera con la regla del 4 %: patrimonio necesario, aportaciones y rentabilidad real.",
  "h1": "Calculadora de jubilación e independencia financiera",
  "intro": "Calcula cuánto patrimonio necesitas para vivir de tus inversiones y cuántos años tardarás en conseguirlo.",
  "art": [
   ("¿Qué es la regla del 4 %?",
    "Según estudios históricos con carteras de bolsa y bonos (Bengen, 1994, y el llamado estudio Trinity), retirar cada año un 4 % del patrimonio inicial, ajustado por inflación, resistió unos 30 años en casi todos los periodos analizados. Por eso el objetivo suele fijarse en 25 veces el gasto anual."),
   ("¿Qué rentabilidad debo poner?",
    "Usa la rentabilidad real, es decir, la esperada menos la inflación. Así el gasto anual que indicas está en dinero de hoy. Si tu jubilación puede durar más de 30 años, una tasa de retiro del 3 al 3,5 % es más prudente."),
   ("Qué no incluye",
    "El cálculo no incluye impuestos ni pensiones públicas. Si cuentas con una pensión, resta su importe anual del gasto deseado para estimar solo lo que deben cubrir tus inversiones."),
  ]},
 "inflacion": {
  "title": "Calculadora de inflación: pérdida de poder adquisitivo",
  "desc": "Calcula cuánto valor pierde tu dinero con la inflación y cuánto necesitarás en el futuro para comprar lo mismo que hoy.",
  "h1": "Calculadora de inflación",
  "intro": "Mira cuánto poder de compra pierde tu dinero parado y cuánto costarán las cosas dentro de unos años.",
  "art": [
   ("¿Cómo afecta la inflación a mis ahorros?",
    "Si los precios suben un 3 % al año, con la misma cantidad comprarás cada año un poco menos. El valor real de una cantidad dentro de n años es X / (1 + π)^n, donde π es la inflación anual."),
   ("¿Cómo protegerme?",
    "Para no perder poder adquisitivo tu dinero necesita una rentabilidad, después de impuestos, al menos igual a la inflación. Mantén en efectivo solo tu fondo de emergencia y valora invertir a largo plazo el resto."),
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
  ]},
 "comisiones": {
  "title": "Calculadora de comisiones de fondos de inversión",
  "desc": "Calcula cuánto dinero pierdes por las comisiones de un fondo de inversión o plan de pensiones a largo plazo, comparado con no pagarlas.",
  "h1": "Calculadora del coste de las comisiones",
  "intro": "Compara tu inversión con y sin comisiones para ver cuánto se queda la gestora a largo plazo.",
  "art": [
   ("¿Por qué las comisiones pesan tanto?",
    "La comisión de gestión se cobra cada año sobre todo tu patrimonio, no sobre las ganancias. Además, el dinero que pagas deja de generar rentabilidad compuesta, así que el coste crece con el tiempo."),
   ("¿Qué comisión es razonable?",
    "Los fondos indexados suelen cobrar entre un 0,1 % y un 0,5 % anual; muchos fondos de gestión activa y planes de pensiones, entre un 1,5 % y un 2 %. Busca en el folleto el gasto corriente o TER, que incluye todas las comisiones del fondo."),
  ]},
 "cuanta-hipoteca": {
  "title": "¿Cuánta hipoteca puedo pagar? Calculadora según tu sueldo",
  "desc": "Calcula el precio máximo de vivienda y la hipoteca que puedes pagar según tus ingresos, tus ahorros y el porcentaje que financia el banco.",
  "h1": "¿Cuánta hipoteca puedo pagar?",
  "intro": "Calcula qué precio de vivienda te puedes permitir con tus ingresos y tus ahorros, antes de ir al banco.",
  "art": [
   ("¿Cuánto me prestará el banco?",
    "Los bancos suelen exigir que la cuota de todas tus deudas no supere entre el 30 % y el 35 % de tus ingresos netos, y en vivienda habitual financian como máximo el 80 % del precio de tasación. El resto, la entrada, lo tienes que poner tú."),
   ("No te olvides de los gastos de compra",
    "Además de la entrada hay que pagar impuestos (en España, el ITP en vivienda usada o el IVA y AJD en obra nueva), notaría, registro y gestoría. En España suelen sumar entre un 10 % y un 12 % del precio según la comunidad autónoma; en otros países el porcentaje cambia."),
   ("Qué te limita: ingresos o ahorros",
    "La calculadora calcula dos precios máximos: el que permite tu cuota y el que permiten tus ahorros para la entrada y los gastos. El precio que puedes pagar es el menor de los dos, y te dice cuál de ellos te está frenando."),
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
  ]},
 "deposito": {
  "title": "Calculadora de depósitos a plazo fijo y TAE",
  "desc": "Calcula los intereses de un depósito a plazo fijo o cuenta remunerada, la TAE a partir del TIN y los intereses netos después de la retención.",
  "h1": "Calculadora de depósitos y TAE",
  "intro": "Calcula cuánto te pagará un depósito o una cuenta remunerada, en bruto y en neto.",
  "art": [
   ("Diferencia entre TIN y TAE",
    "El TIN es el tipo de interés que te paga el banco. La TAE tiene en cuenta cuántas veces al año te pagan los intereses y permite comparar productos: TAE = (1 + TIN/n)^n − 1, donde n es el número de pagos al año."),
   ("¿Cuánto se paga a Hacienda?",
    "En España los intereses son rendimientos del capital mobiliario. El banco retiene un 19 % al pagarlos y después, en la declaración de la renta, tributan en la base del ahorro: 19 % hasta 6.000 €, y más a partir de ahí. Ajusta la retención si vives en otro país."),
   ("¿Están garantizados?",
    "En la Unión Europea los depósitos están cubiertos por el fondo de garantía hasta 100.000 € por titular y entidad. Comprueba en qué país está registrado el banco."),
  ]},
 "deudas": {
  "title": "Calculadora para salir de deudas: método avalancha",
  "desc": "Crea un plan para pagar tarjetas de crédito y préstamos. Calcula cuándo quedarás libre de deudas y cuántos intereses ahorras pagando un extra cada mes.",
  "h1": "Calculadora para salir de deudas",
  "intro": "Introduce tus deudas y lo que puedes pagar de más cada mes, y descubre cuándo estarás libre de ellas.",
  "art": [
   ("Qué es el método avalancha",
    "Pagas el mínimo de todas tus deudas y todo el dinero extra va a la que tiene el interés más alto. Cuando la liquidas, su pago mínimo se suma al extra para atacar la siguiente. Es el método con el que menos intereses pagas."),
   ("¿Y el método bola de nieve?",
    "La bola de nieve empieza por la deuda más pequeña, no por la más cara. Pagas algo más de intereses, pero ver desaparecer deudas pronto ayuda a mantener la motivación. Si te cuesta ser constante, puede ser buena opción."),
   ("Cuidado con los pagos mínimos",
    "Con tarjetas revolving o de pago aplazado, pagar solo el mínimo puede alargar la deuda durante años. Compara en la calculadora el plazo con y sin pago extra."),
  ]},
}


def esc(s):
    return html.escape(s, quote=True)


def render(tpl, key, p, root):
    url = BASE + ("" if key is None else key + "/")
    art = "".join(f"<{'h2' if i == 0 else 'h3'}>{esc(h)}</{'h2' if i == 0 else 'h3'}><p>{esc(t)}</p>" for i, (h, t) in enumerate(p["art"]))
    ld = {"@context": "https://schema.org", "@type": "WebApplication", "name": p["title"], "url": url,
          "description": p["desc"], "applicationCategory": "FinanceApplication", "operatingSystem": "Web",
          "inLanguage": "es", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"}}
    rep = {"{{TITLE}}": esc(p["title"]), "{{DESC}}": esc(p["desc"]), "{{URL}}": url, "{{VERIFY}}": VERIFY,
           "{{LD}}": json.dumps(ld, ensure_ascii=False).replace("</", "<\\/"), "{{CALC}}": key or p["calc"],
           "{{ROOT}}": root, "{{H1}}": esc(p["h1"]), "{{INTRO}}": esc(p["intro"]), "{{ARTICLE}}": art}
    for a, b in rep.items():
        tpl = tpl.replace(a, b)
    return tpl


def main(out):
    here = os.path.dirname(os.path.abspath(__file__))
    tpl = open(os.path.join(here, "template.html"), encoding="utf-8").read()
    os.makedirs(out, exist_ok=True)
    open(os.path.join(out, "index.html"), "w", encoding="utf-8").write(render(tpl, None, HOME, "./"))
    for k, p in PAGES.items():
        os.makedirs(os.path.join(out, k), exist_ok=True)
        open(os.path.join(out, k, "index.html"), "w", encoding="utf-8").write(render(tpl, k, p, "../"))
    today = datetime.date.today().isoformat()
    urls = [BASE] + [BASE + k + "/" for k in PAGES]
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    sm += "".join(f"  <url><loc>{u}</loc><lastmod>{today}</lastmod></url>\n" for u in urls) + "</urlset>\n"
    open(os.path.join(out, "sitemap.xml"), "w").write(sm)
    open(os.path.join(out, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nDisallow: /src/\n\nSitemap: {BASE}sitemap.xml\n")
    open(os.path.join(out, ".nojekyll"), "w").write("")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
