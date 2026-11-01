import sys,io,os
sys.path.insert(0,os.path.expanduser('~/mnt/Anki/_ClaudeProject/scripts'))
import figrun
fitz=figrun._fitz()
book,pg,out=sys.argv[1],int(sys.argv[2]),sys.argv[3]; dpi=int(sys.argv[4]) if len(sys.argv)>4 else 110
clip=None
if len(sys.argv)>5: clip=fitz.Rect(*[float(v) for v in sys.argv[5].split(',')])
p=fitz.open(figrun._pdf(book))[pg-1]
p.get_pixmap(dpi=dpi,clip=clip,alpha=False).save(os.path.expanduser('~/mnt/Anki/_ClaudeProject/work/')+out); print(out)
