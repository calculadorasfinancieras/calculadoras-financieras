#!/usr/bin/env python3
"""Avisa a los buscadores que usan IndexNow (Bing, Yandex, Seznam, Naver…) de las páginas nuevas o cambiadas.

Uso (en GitHub Actions, tras publicar): python3 tools/indexnow.py SHA_ANTERIOR
Compara SHA_ANTERIOR con HEAD y envía las URL de los index.html que han cambiado.
Google no usa IndexNow: descubre las páginas por el sitemap y los enlaces internos."""
import glob, json, os, subprocess, sys, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HOST = "calculadorasdefinanzas.com"
KEY = next(os.path.basename(f)[:-4] for f in glob.glob(os.path.join(ROOT, "*.txt")) if len(os.path.basename(f)) == 36)


def main():
    before = sys.argv[1] if len(sys.argv) > 1 else ""
    if not before or set(before) == {"0"}:
        print("Sin commit anterior: no se avisa.")
        return
    files = subprocess.run(["git", "diff", "--name-only", "--diff-filter=AM", before, "HEAD"], cwd=ROOT,
                           capture_output=True, text=True, check=True).stdout.split()
    urls = [f"https://{HOST}/" + f[: -len("index.html")] for f in files
            if f.endswith("index.html") and not f.startswith(("src/", "tools/"))]
    if not urls:
        print("No hay páginas nuevas ni cambiadas.")
        return
    body = json.dumps({"host": HOST, "key": KEY, "keyLocation": f"https://{HOST}/{KEY}.txt", "urlList": urls[:10000]}).encode()
    req = urllib.request.Request("https://api.indexnow.org/indexnow", data=body,
                                 headers={"Content-Type": "application/json; charset=utf-8"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            print(f"IndexNow: {r.status} para {len(urls)} URL")
    except Exception as e:  # un fallo aquí no debe tumbar la publicación
        print(f"IndexNow no respondió bien: {e}")


if __name__ == "__main__":
    main()
