#!/usr/bin/env python3
"""Valida noticias-deporte.json. Regla fija: NINGUNA palabra se repite entre tableros de Crucisport.
Uso: python3 tools/validar_deporte.py   (sale con código 1 si hay errores)"""
import json,sys,unicodedata,collections
def norm(s): return ''.join(c for c in unicodedata.normalize('NFD',s.lower()) if unicodedata.category(c)!='Mn')
d=json.load(open('noticias-deporte.json'));err=[]
seen=collections.defaultdict(list)
for b in d:
    f=b['fecha']
    if len(b['w'])!=10: err.append(f"{f}: {len(b['w'])} palabras (deben ser 10)")
    if f>'2026-12-08' and sum(1 for w in b['w'] if w.get('m')=='Trivial')<3: err.append(f"{f}: debe llevar al menos 3 de trivial (7 noticias + 3 trivial)")
    g={}
    for w in b['w']:
        a=w['a'];seen[a].append(f)
        if not (3<=len(a)<=9 and a.isalpha() and a==a.upper()): err.append(f"{f}: palabra no válida {a}")
        if norm(a) in norm(' '.join(w['p'])): err.append(f"{f}: {a} aparece en sus pistas")
        if len(w['p'])!=3: err.append(f"{f}: {a} no tiene 3 pistas")
        PRENSA=('Marca','As','ABC','El Mundo','El País')
        if w.get('m') not in ('EFE','DAZN','Trivial')+PRENSA: err.append(f"{f}: {a} sin m válido (EFE/DAZN/Marca/As/ABC/El Mundo/El País/Trivial)")
        if w.get('m') in PRENSA and not str(w.get('u','')).startswith('http'): err.append(f"{f}: {a} ({w.get('m')}) necesita enlace u a la noticia")
        if w.get('m') in ('EFE','DAZN','Trivial') and 'u' in w: err.append(f"{f}: {a} ({w.get('m')}) no lleva enlace")
        for i,ch in enumerate(a):
            r=w['r']+(i if w['d']=='D' else 0);c=w['c']+(i if w['d']=='A' else 0)
            if r>10 or c>10 or g.setdefault((r,c),ch)!=ch: err.append(f"{f}: {a} choca o se sale de la cuadrícula")
for a,v in seen.items():
    if len(v)>1: err.append(f"REPETIDA {a}: {', '.join(v)}")
print("\n".join(err) if err else "OK: sin palabras repetidas ni errores");sys.exit(1 if err else 0)
