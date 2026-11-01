import sys, re, json, warnings; warnings.filterwarnings("ignore")
sys.path.insert(0, ".")
import figrun, pymupdf as fitz
book, a, b = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
doc = fitz.open(figrun._pdf(book))
for p in range(a, b+1):
    pg = doc[p-1]
    imgs = [tuple(round(v) for v in r) for info in pg.get_image_info() for r in [info["bbox"]] if (r[2]-r[0])*(r[3]-r[1]) > 2000]
    caps = [(tuple(round(v) for v in bl[:4]), re.sub(r"\s+"," ",bl[4])[:150]) for bl in pg.get_text("blocks") if re.match(r"\s*(TECH FIG|FIGURE|Figure|Fig\.|TABLE|Table)\s*\d", bl[4])]
    if caps or imgs: print(p, "imgs", len(imgs), "union", (min(r[0] for r in imgs),min(r[1] for r in imgs),max(r[2] for r in imgs),max(r[3] for r in imgs)) if imgs else "-", *[f"\n   {c[0]} {c[1]}" for c in caps])
