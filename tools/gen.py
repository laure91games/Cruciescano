import random,sys,itertools
words=sys.argv[1].split(",")
def fits(g,w,r,c,d):
    dr,dc=(0,1) if d=="A" else (1,0)
    if (r-dr,c-dc) in g or (r+dr*len(w),c+dc*len(w)) in g: return -1
    cross=0
    for i,ch in enumerate(w):
        p=(r+dr*i,c+dc*i)
        if p in g:
            if g[p][0]!=ch: return -1
            if d in g[p][1]: return -1
            cross+=1
        else:
            for nb in [(p[0]+dc,p[1]+dr),(p[0]-dc,p[1]-dr)]:
                if nb in g: return -1
    return cross
def place(g,w,r,c,d):
    dr,dc=(0,1) if d=="A" else (1,0)
    for i,ch in enumerate(w):
        p=(r+dr*i,c+dc*i)
        g.setdefault(p,[ch,set()])[1].add(d)
best=None
for t in range(40000):
    ws=words[:];random.shuffle(ws)
    g={};pl=[]
    place(g,ws[0],0,0,"A");pl.append((ws[0],0,0,"A"))
    for w in ws[1:]:
        opts=[]
        for (r,c),(ch,ds) in list(g.items()):
            for i,x in enumerate(w):
                if x!=ch: continue
                for d in "AD":
                    rr,cc=(r,c-i) if d=="A" else (r-i,c)
                    k=fits(g,w,rr,cc,d)
                    if k>0: opts.append((k,rr,cc,d))
        if not opts: continue
        k,rr,cc,d=max(opts,key=lambda o:(o[0],random.random()))
        place(g,w,rr,cc,d);pl.append((w,rr,cc,d))
    rs=[p[0] for p in g];cs=[p[1] for p in g]
    H=max(rs)-min(rs)+1;W=max(cs)-min(cs)+1
    crosses=sum(1 for v in g.values() if len(v[1])==2)
    score=(len(pl),crosses,-max(H,W),-H*W)
    if W<=11 and H<=11 and len(pl)<=10 and (best is None or score>best[0]):
        best=(score,[(w,r-min(rs),c-min(cs),d) for w,r,c,d in pl],H,W)
print(best[0],best[2],best[3])
for p in best[1]: print(p)
g={}
for w,r,c,d in best[1]:
    for i,ch in enumerate(w): g[(r+(i if d=="D" else 0),c+(i if d=="A" else 0))]=ch
for r in range(best[2]): print(" ".join(g.get((r,c),".") for c in range(best[3])))
