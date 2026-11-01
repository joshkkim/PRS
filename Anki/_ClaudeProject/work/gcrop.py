import pymupdf as fitz, json, os, re, sys, io
sys.path.insert(0, os.path.expanduser('~/mnt/Anki/_ClaudeProject/scripts')); import figrun, figidx
b=json.load(open('scripts/books.json')); d=fitz.open(os.path.expanduser('~/mnt/Texts/')+b['greens8']['pdf'])
caps={}
for line in open('work/greens_caps.txt'):
    m=re.match(r'p(\d+) \[(\d+),(\d+),(\d+),(\d+)\] Fig\. (\d+\.\d+)( cont)?',line)
    if m and not m.group(7): caps[m.group(6)]=(int(m.group(1)),[int(m.group(i)) for i in range(2,6)])
OMIT={'15.45','15.48','15.50','15.52','15.54','15.63','21.6','21.18','21.26','15.15'}
want=[k for k in caps if (k.startswith('15.') or k.startswith('21.')) and k not in OMIT]+['14.1','14.10','14.17','14.18','14.19','14.26','14.27']
out={}
for k in want:
    pg,cb=caps[k]; p=d[pg-1]
    rects=[r for im in p.get_images(full=True) for r in p.get_image_rects(im[0]) if r.width>20 and r.height>20]
    # column of caption
    col = (0, 612) if cb[2]-cb[0] > 300 else ((0, 306) if cb[0] < 300 else (306, 612))
    prevcaps=[c[1] for kk,c in caps.items() if c[0]==pg and c[1][3]<=cb[1] and kk!=k and not (c[1][2]<col[0] or c[1][0]>col[1])]
    top=max([c[3] for c in prevcaps], default=30)
    sel=[r for r in rects if r.y1<=cb[1]+4 and r.y0>=top-4 and not (r.x1<col[0] or r.x0>col[1])]
    side=False
    if not sel:  # caption to the side or below on same band
        sel=[r for r in rects if r.y0<cb[3] and r.y1>cb[1]-200 and not (r.x1<col[0] or r.x0>col[1])]
        side=True
    if not sel: out[k]=(pg,None); continue
    x0=min(r.x0 for r in sel); y0=min(r.y0 for r in sel); x1=max(r.x1 for r in sel); y1=max(r.y1 for r in sel)
    # labels: short text blocks overlapping the band
    for bl in p.get_text('blocks'):
        t=bl[4].strip()
        if len(t)<60 and bl[1]>=y0-12 and bl[3]<=y1+14 and bl[0]>=x0-90 and bl[2]<=x1+90 and not re.match(r'(Fig|TABLE)',t):
            x0=min(x0,bl[0]); x1=max(x1,bl[2]); y0=min(y0,bl[1]); y1=max(y1,bl[3])
    out[k]=(pg,[max(0,x0-5),max(0,y0-5),min(p.rect.width,x1+5),min(cb[1]-1,y1+5) if not side else y1+5])
json.dump(out,open('work/gboxes.json','w'))
miss=[k for k,v in out.items() if v[1] is None]; print('n',len(out),'missing',miss)
