src=open("tools/rss.py").read().split("res, estado = [], []")[0]
ns={};exec(src,ns)
from email.utils import parsedate_to_datetime as p
c=["https://e00-elmundo.uecdn.es/elmundodeporte/rss/portada.xml","https://e00-elmundo.uecdn.es/elmundodeporte/rss/futbol.xml","https://e00-elmundo.uecdn.es/elmundodeporte/rss/baloncesto.xml","https://e00-elmundo.uecdn.es/elmundodeporte/rss/tenis.xml","https://e00-elmundo.uecdn.es/elmundodeporte/rss/motor.xml","https://e00-elmundo.uecdn.es/elmundo/rss/deportes.xml","https://e00-elmundo.uecdn.es/elmundo/rss/futbol.xml","https://e00-elmundo.uecdn.es/elmundo/rss/deporte.xml","https://www.elmundo.es/rss/deportes.xml","https://www.elmundo.es/rss/futbol.xml","https://e00-elmundo.uecdn.es/elmundo/rss/baloncesto.xml","https://e00-elmundo.uecdn.es/elmundo/rss/portada.xml"]
for u in c:
    try:
        its=ns["parse"](ns["get"](u));ds=[]
        for i in its:
            try: ds.append(p(i["f"]))
            except Exception: pass
        print("OK ",len(its),max(ds).isoformat() if ds else "-",u,"|",its[0]["t"][:50] if its else "")
    except Exception as e: print("ERR",str(e)[:40],u)
