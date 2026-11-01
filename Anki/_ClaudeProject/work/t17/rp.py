# render pages: rp.py <book> <page> [x0,y0,x1,y1] [dpi]  -> work/t17/<book>_<page>.png ; also text dump
import sys, os
sys.path.insert(0, os.path.expanduser("~/mnt/Anki/_ClaudeProject/scripts"))
import figrun
fitz = figrun._fitz()
book, pg = sys.argv[1], int(sys.argv[2])
clip = None; dpi = 110
for a in sys.argv[3:]:
    if "," in a: clip = fitz.Rect(*[float(v) for v in a.split(",")])
    else: dpi = int(a)
d = fitz.open(figrun._pdf(book)); p = d[pg-1]
tag = os.environ.get("T", ""); out = os.path.expanduser(f"~/mnt/Anki/_ClaudeProject/work/t17/{book}_{pg}{'_c' if clip else ''}{tag}.png")
open(out,"wb").write(p.get_pixmap(dpi=dpi, clip=clip, alpha=False).tobytes("png"))
open(out[:-4]+".txt","w").write(p.get_text())
print(out)
