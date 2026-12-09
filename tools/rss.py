#!/usr/bin/env python3
"""Lee los RSS de prensa y guarda SOLO titular + enlace + medio en titulares.json.
Se ejecuta en GitHub Actions (los feeds no se pueden leer desde la sesión de Claude)."""
import json, re, sys, time, urllib.request, xml.etree.ElementTree as ET
from datetime import datetime, timezone
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36"
EP = "https://feeds.elpais.com/mrss-s/pages/ep/site/elpais.com/"
FEEDS = [  # (tema, medio, [urls candidatas])
 ("politica","El País",[EP+"section/espana/portada", EP+"portada"]),
 ("politica","ABC",["https://www.abc.es/rss/2.0/espana/","https://www.abc.es/rss/2.0/portada/"]),
 ("politica","El Mundo",["https://e00-elmundo.uecdn.es/elmundo/rss/espana.xml","https://e00-elmundo.uecdn.es/elmundo/rss/portada.xml"]),
 ("deporte","El País",[EP+"section/deportes/portada"]),
 ("deporte","ABC",["https://www.abc.es/rss/2.0/deportes/"]),
 ("deporte","El Mundo",["https://e00-elmundo.uecdn.es/elmundo/rss/deportes.xml","https://e00-elmundo.uecdn.es/elmundo/rss/futbol.xml"]),
 ("deporte","Marca",["https://www.marca.com/rss/portada.xml","https://www.marca.com/rss/futbol.xml"]),
 ("deporte","As",["https://as.com/rss/tags/ultimas_noticias.xml","https://feeds.as.com/mrss-s/pages/as/site/as.com/portada","https://as.com/rss/actualidad/portada.xml","https://as.com/rss/futbol/portada.xml"]),
]
def get(u):
    r = urllib.request.Request(u, headers={"User-Agent": UA, "Accept": "application/rss+xml, application/xml, text/xml, */*"})
    return urllib.request.urlopen(r, timeout=25).read()
def parse(b):
    t = b.decode("utf-8", "replace")
    t = re.sub(r"<(/?)([a-zA-Z0-9]+):", r"<\1", t)           # quita prefijos de espacio de nombres
    t = re.sub(r'\s(xmlns(:\w+)?|\w+:\w+)="[^"]*"', "", t)     # y atributos con prefijo
    root = ET.fromstring(t.encode("utf-8"))
    out = []
    for it in root.iter("item"):
        ti = (it.findtext("title") or "").strip(); li = (it.findtext("link") or "").strip()
        if not li:
            g = it.findtext("guid") or ""
            li = g.strip() if g.startswith("http") else ""
        fe = (it.findtext("pubDate") or "").strip()
        if re.search(r"/tiramillas/|/opinion/|/blogs?/|/branded|/patrocinad", li): continue
        if ti and li: out.append({"t": re.sub(r"\s+", " ", ti), "u": li, "f": fe})
    return out
res, estado = [], []
for tema, medio, urls in FEEDS:
    ok = False
    for u in urls:
        try:
            its = parse(get(u))
            if its:
                for i in its[:25]: res.append({"tema": tema, "medio": medio, **i})
                estado.append({"tema": tema, "medio": medio, "url": u, "n": len(its), "ok": True}); ok = True; break
            estado.append({"tema": tema, "medio": medio, "url": u, "n": 0, "ok": False, "err": "sin items"})
        except Exception as e:
            estado.append({"tema": tema, "medio": medio, "url": u, "n": 0, "ok": False, "err": str(e)[:80]})
    time.sleep(1)
json.dump({"generado": datetime.now(timezone.utc).isoformat(timespec="seconds"), "estado": estado, "noticias": res},
          open("titulares.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for e in estado: print(e)
print(len(res), "titulares")
