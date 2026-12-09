import sys,re
sys.argv=['x']
import importlib.util,urllib.request
spec=importlib.util.spec_from_file_location("rss","tools/rss.py")
src=open("tools/rss.py").read().split("res, estado = [], []")[0]
ns={};exec(src,ns)
base="https://e00-marca.uecdn.es/rss/"
c=["portada.xml","futbol.xml","futbol/primera-division.xml","futbol/champions-league.xml","futbol/real-madrid.xml","futbol/barcelona.xml","futbol/atletico.xml","baloncesto.xml","baloncesto/nba.xml","tenis.xml","motor.xml","motor/formula1.xml","motor/motogp.xml","ciclismo.xml","ultimas-noticias.xml","deportes.xml","mercado/fichajes.xml","futbol/mercado.xml","otros-deportes.xml","futbol/segunda-division.xml","futbol/copa-del-rey.xml","futbol/seleccion.xml"]
urls=[base+x for x in c]+["https://www.marca.com/rss/portada.xml","https://www.marca.com/rss/futbol.xml","https://www.marca.com/rss/ultimas-noticias.xml"]
from email.utils import parsedate_to_datetime as p
for u in urls:
    try:
        its=ns["parse"](ns["get"](u))
        ds=[]
        for i in its:
            try: ds.append(p(i["f"]))
            except Exception: pass
        print("OK ",len(its),max(ds).isoformat() if ds else "-",u)
    except Exception as e: print("ERR",str(e)[:50],u)
