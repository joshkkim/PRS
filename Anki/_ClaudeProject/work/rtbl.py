import sys,os,pymupdf
sys.path.insert(0,os.path.join(os.path.dirname(__file__),'..','scripts')); import figrun
book,page,out=sys.argv[1],int(sys.argv[2]),sys.argv[3]
clip=pymupdf.Rect(*map(float,sys.argv[4].split(','))) if len(sys.argv)>4 else None
dpi=int(sys.argv[5]) if len(sys.argv)>5 else 150
p=pymupdf.open(figrun._pdf(book))[page-1]
p.get_pixmap(clip=clip,dpi=dpi).save(os.path.join(os.path.dirname(__file__),out)); print(out)
