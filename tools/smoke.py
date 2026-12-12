#!/usr/bin/env python3
"""Prueba de humo de la web generada, en un navegador real (Playwright + Chromium).

- Sirve la carpeta del repositorio en local.
- Abre cada URL del sitemap: sin errores de JavaScript, con <title>, meta description, canonical y un solo <h1>.
- En las calculadoras comprueba que se muestra un resultado.
- Comprueba que ningún enlace interno da 404.
- Con --shots DIR guarda capturas (escritorio y móvil) de las páginas indicadas con --only.

Uso: python3 tools/smoke.py [--shots DIR] [--only /ruta/ /otra/]
Requisitos: pip install playwright && python3 -m playwright install chromium
"""
import argparse, functools, http.server, os, re, socketserver, sys, threading
from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOMAIN = "https://calculadorasdefinanzas.com"


def serve():
    class Quiet(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a):
            pass
    handler = functools.partial(Quiet, directory=ROOT)
    srv = socketserver.TCPServer(("127.0.0.1", 0), handler)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv, f"http://127.0.0.1:{srv.server_address[1]}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--shots")
    ap.add_argument("--only", nargs="*")
    a = ap.parse_args()
    sm = open(os.path.join(ROOT, "sitemap.xml"), encoding="utf-8").read()
    paths = [u.replace(DOMAIN, "") for u in re.findall(r"<loc>([^<]+)</loc>", sm)]
    calc_ids = re.findall(r"\{id:'([^']+)'", open(os.path.join(ROOT, "src/template.html"), encoding="utf-8").read())
    calc_ids += [f[:-3] for f in os.listdir(os.path.join(ROOT, "src/calcs")) if f.endswith(".js")] if os.path.isdir(os.path.join(ROOT, "src/calcs")) else []
    srv, base = serve()
    errors, links = [], set()
    with sync_playwright() as p:
        b = p.chromium.launch()
        ctx = b.new_context(locale="es-ES", viewport={"width": 1280, "height": 900})
        ctx.route(re.compile(r"googletagmanager|googlesyndication|fonts\.g"), lambda r: r.abort())
        for path in paths:
            pg = ctx.new_page()
            errs = []
            pg.on("pageerror", lambda e: errs.append(str(e)))
            resp = pg.goto(base + path)
            pg.wait_for_timeout(250)
            if not resp or resp.status != 200:
                errors.append(f"{path}: HTTP {resp.status if resp else '?'}")
            errors += [f"{path}: error JS {e}" for e in errs]
            if not pg.title():
                errors.append(f"{path}: sin <title>")
            if not pg.locator('meta[name="description"]').count():
                errors.append(f"{path}: sin meta description")
            canon = pg.locator('link[rel="canonical"]')
            if not canon.count() or canon.first.get_attribute("href") != DOMAIN + path:
                errors.append(f"{path}: canonical incorrecto")
            if pg.locator("h1").count() != 1:
                errors.append(f"{path}: debe tener un solo <h1>")
            slug = path.strip("/")
            if slug in calc_ids or path == "/":
                big = (pg.text_content("#big") or "").strip()
                if not big or "NaN" in big:
                    errors.append(f"{path}: la calculadora no muestra resultado ({big!r})")
            for h in pg.eval_on_selector_all("a[href]", "e=>e.map(a=>a.href)"):
                if h.startswith(base):
                    links.add(h.split("#")[0])
            pg.close()
        for h in sorted(links):
            st = ctx.request.get(h).status
            if st >= 400:
                errors.append(f"enlace roto: {h.replace(base, '')} ({st})")
        if a.shots:
            os.makedirs(a.shots, exist_ok=True)
            mob = b.new_context(locale="es-ES", viewport={"width": 390, "height": 844}, device_scale_factor=2)
            mob.route(re.compile(r"googletagmanager|googlesyndication|fonts\.g"), lambda r: r.abort())
            for path in a.only or paths:
                name = path.strip("/").replace("/", "_") or "inicio"
                for c, suf in ((ctx, ""), (mob, "-movil")):
                    pg = c.new_page()
                    pg.goto(base + path)
                    pg.wait_for_timeout(400)
                    pg.screenshot(path=os.path.join(a.shots, f"{name}{suf}.png"), full_page=(suf == ""))
                    pg.close()
        b.close()
    srv.shutdown()
    if errors:
        print("FALLOS:\n- " + "\n- ".join(errors))
        sys.exit(1)
    print(f"OK: {len(paths)} páginas y {len(links)} enlaces internos sin errores")


if __name__ == "__main__":
    main()
