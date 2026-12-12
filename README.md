# Calculadoras financieras

Web estática con calculadoras de interés compuesto, hipoteca, ahorro, jubilación, inflación, rentabilidad y comisiones.

Las páginas se generan desde `src/template.html` y los textos de `src/build.py`:

```bash
python3 src/build.py
```

También genera las páginas legales (aviso legal, privacidad, cookies, contacto y sobre esta web), `CNAME`, `sitemap.xml`, `robots.txt` y `ads.txt`. El dominio, el ID de AdSense (`ADSENSE`) y los datos del titular (`OWNER`) están al principio de `src/build.py`. El email de contacto sale de la variable de entorno `CONTACT_EMAIL` y, si no existe, es `contacto@` + dominio.
