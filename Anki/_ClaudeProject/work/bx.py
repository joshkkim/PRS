import sys,re,warnings; warnings.filterwarnings("ignore"); sys.path.insert(0,'_ClaudeProject/scripts'); import figrun
f=figrun._fitz()
b=sys.argv[1]; d=f.open(figrun._pdf(b))
for pg in [int(x) for x in sys.argv[2].split(",")]:
    p=d[pg-1]
    rects=[r for im in p.get_images(full=True) for r in p.get_image_rects(im[0]) if r.width>25 and r.height>25]
    dr=p.get_drawings()
    caps=[]
    for bl in p.get_text("blocks"):
        t=re.sub(r"\s+"," ",bl[4]).strip()
        if re.match(r"(Figure|FIG|TECH FIG|Fig)",t): caps.append("%.0f,%.0f,%.0f,%.0f:%s"%(bl[0],bl[1],bl[2],bl[3],t[:40]))
    bb=""
    if dr:
        xs=[x['rect'] for x in dr if x['rect'].width<600]
        if xs: bb="%.0f,%.0f,%.0f,%.0f n=%d"%(min(r.x0 for r in xs),min(r.y0 for r in xs),max(r.x1 for r in xs),max(r.y1 for r in xs),len(dr))
    print(b,pg,"%.0fx%.0f"%(p.rect.width,p.rect.height),"imgs:"," ".join("%.0f,%.0f,%.0f,%.0f"%(r.x0,r.y0,r.x1,r.y1) for r in rects),"| draw:",bb,"|",caps)
