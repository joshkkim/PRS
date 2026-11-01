import sys,re,io,contextlib
sys.path.insert(0,'scripts'); import figrun
fitz=figrun._fitz(); d=fitz.open(figrun._pdf('neligan5_6'))
CAP=re.compile(r"^(Figure|Fig\.?|Table|BOX|Box)\s*\d")
out=[]
for l in open('work/n78manual.txt'):
    if not l.strip(): continue
    ch,fig,pg,bx=l.split(); P=d[int(pg)-1]
    hints=[fitz.Rect(*[float(v) for v in b.split(',')]) for b in bx.split(';')]
    blocks=P.get_text("dict")["blocks"]
    caps=[]; paras=[]
    for b in P.get_text("blocks"):
        t=re.sub(r"\s+"," ",b[4]).strip(); r=fitz.Rect(b[:4])
        if CAP.match(t): caps.append((r,t))
        elif len(t)>120: paras.append(r)
    imgs=[r for im in P.get_images(full=True) for r in P.get_image_rects(im[0]) if r.width>8 and r.height>8]
    drw=[dr["rect"] for dr in P.get_drawings() if dr["rect"].width<560 and dr["rect"].height<700]
    spans=[(fitz.Rect(s["bbox"]),s["size"]) for b in blocks for ln in b.get("lines",[]) for s in ln["spans"] if s["text"].strip()]
    res=[]
    for H in hints:
        G=fitz.Rect(H.x0-25,H.y0-25,H.x1+25,H.y1+25)
        mycap=[c for c,t in caps if t.startswith(('Figure '+fig,'Figure  '+fig))]
        R=None
        for r in imgs+drw:
            if r.intersects(H) and (r & H).get_area()>0.3*r.get_area():
                R=fitz.Rect(r) if R is None else R|r
        if R is None: R=fitz.Rect(H)
        for it in range(3):
            G=fitz.Rect(R.x0-14,R.y0-14,R.x1+14,R.y1+14)
            for r,sz in spans:
                if sz<8.6 and r.intersects(G) and not any(r.intersects(c) for c,t in caps) and not any(r.intersects(p) for p in paras): R|=r
            for r in drw:
                if r.intersects(G) and not any(r.intersects(c) for c,t in caps) and r.get_area()<20000: R|=r
        R=fitz.Rect(max(0,R.x0-3),max(40,R.y0-3),min(P.rect.width,R.x1+3),R.y1+3)
        for c,t in caps:
            if c.y0>R.y0+20 and c.y0<R.y1 and c.x0<R.x1 and c.x1>R.x0 and not (c.x0>R.x1-10): R.y1=c.y0-1
        res.append(R)
    out.append(f"{ch} {fig} {pg} "+";".join(f"{r.x0:.0f},{r.y0:.0f},{r.x1:.0f},{r.y1:.0f}" for r in res))
open('work/n78manual2.txt','w').write("\n".join(out)+"\n"); print(len(out))
