import sys, json, warnings; warnings.filterwarnings("ignore")
sys.path.insert(0,'scripts'); import figrun
fitz=figrun._fitz()
# usage: render.py book page out [dpi] [x0,y0,x1,y1]
b,pg,out=sys.argv[1],int(sys.argv[2]),sys.argv[3]; dpi=int(sys.argv[4]) if len(sys.argv)>4 else 110
p=fitz.open(figrun._pdf(b))[pg-1]
clip=fitz.Rect(*map(float,sys.argv[5].split(','))) if len(sys.argv)>5 else None
p.get_pixmap(dpi=dpi,clip=clip).save('work/'+out); print('ok',out)
