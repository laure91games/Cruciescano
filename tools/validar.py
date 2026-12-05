"""Valida noticias.json. Uso: python3 tools/validar.py [noticias.json]"""
import json,sys,re
MEDIOS={"ABC","El Mundo","El País","EFE"}  # EFE solo en tableros antiguos
CORTE_EFE="2026-12-05"  # desde el día siguiente, EFE no se admite
d=json.load(open(sys.argv[1] if len(sys.argv)>1 else "noticias.json"))
err=[];fechas=[x["fecha"] for x in d]
if fechas!=sorted(fechas) or len(set(fechas))!=len(fechas): err.append("fechas desordenadas o repetidas")
for b in d:
    f=b["fecha"];g={};pl=set()
    for k in ("t","nota","w"):
        if k not in b: err.append(f"{f}: falta {k}")
    for w in b["w"]:
        a=w["a"]
        if not re.fullmatch("[A-ZÑ]{3,9}",a): err.append(f"{f} {a}: palabra no válida (solo A-Z/Ñ, 3-9 letras)")
        if len(w.get("p",[]))!=3: err.append(f"{f} {a}: necesita 3 pistas")
        for k in ("res","m","u"):
            if not w.get(k): err.append(f"{f} {a}: falta {k}")
        if w.get("m") and w["m"] not in MEDIOS: err.append(f"{f} {a}: medio no permitido {w['m']}")
        if f>CORTE_EFE and (w.get("m")=="EFE" or re.search(r"infobae|efe\.com|agencias",w.get("u",""))): err.append(f"{f} {a}: EFE ya no está permitido; usa ABC, El Mundo o El País")
        if f>CORTE_EFE and w.get("u") and not re.match(r"https://(www\.)?(abc\.es|elmundo\.es|elpais\.com)/",w["u"]): err.append(f"{f} {a}: el enlace debe ser de abc.es, elmundo.es o elpais.com")
        if w.get("u") and not w["u"].startswith("https://"): err.append(f"{f} {a}: enlace no https")
        if a.lower() in " ".join(w.get("p",[])).lower(): err.append(f"{f} {a}: la palabra aparece en sus pistas")
        dr,dc=(0,1) if w["d"]=="A" else (1,0)
        for i,ch in enumerate(a):
            p=(w["r"]+dr*i,w["c"]+dc*i)
            if g.get(p,ch)!=ch: err.append(f"{f} {a}: choque en {p}")
            g[p]=ch
        pl.add((w["r"],w["c"],w["d"],a))
    if not g: continue
    H=max(r for r,c in g)+1;W=max(c for r,c in g)+1
    if min(r for r,c in g)<0 or min(c for r,c in g)<0: err.append(f"{f}: coordenadas negativas")
    if W>11 or H>11: err.append(f"{f}: tablero {H}x{W} demasiado grande (máx 11x11)")
    if f>"2026-12-04" and len(b["w"])!=10: err.append(f"{f}: tiene {len(b['w'])} palabras y deben ser 10")
    for d_,(dr,dc) in (("A",(0,1)),("D",(1,0))):
        for (r,c) in g:
            if (r-dr,c-dc) in g: continue
            s="";rr,cc=r,c
            while (rr,cc) in g: s+=g[(rr,cc)];rr+=dr;cc+=dc
            if len(s)>1 and (r,c,d_,s) not in pl: err.append(f"{f}: secuencia suelta '{s}' en {(r,c)} {d_}")
    # conectado
    seen={next(iter(g))};st=list(seen)
    while st:
        r,c=st.pop()
        for n in ((r+1,c),(r-1,c),(r,c+1),(r,c-1)):
            if n in g and n not in seen: seen.add(n);st.append(n)
    if len(seen)!=len(g): err.append(f"{f}: el tablero no está conectado")
# Palabras repetidas: ninguna palabra puede repetirse si ya salió en los 30 días anteriores
from datetime import date
ultima={}
for b in d:
    fb=date.fromisoformat(b["fecha"])
    for w in b["w"]:
        a=w["a"]
        if a in ultima and (fb-ultima[a]).days<=30:
            err.append(f"{b['fecha']} {a}: palabra repetida (salió el {ultima[a]}, hace menos de un mes)")
        ultima[a]=fb
print("\n".join(err) if err else f"OK · {len(d)} tableros")
sys.exit(1 if err else 0)
