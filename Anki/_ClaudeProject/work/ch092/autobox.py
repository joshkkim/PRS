# autobox.py <book> <fig-regex-prefix> <page,...>  -> proposes crop boxes: union of image rects above each caption in its column
import sys, os, re, json, warnings; warnings.filterwarnings("ignore")
sys.path.insert(0, os.path.expanduser("~/mnt/Anki/_ClaudeProject/scripts")); import figrun
import pymupdf as fitz
book, pref, pages = sys.argv[1], sys.argv[2], [int(p) for p in sys.argv[3].split(",")]
doc = fitz.open(figrun._pdf(book))
for p in pages:
    pg = doc[p-1]; W = pg.rect.width
    rects = set()
    for info in pg.get_image_info():
        b = info["bbox"]; r = tuple(round(v) for v in b)
        if (r[2]-r[0]) > 3 and (r[3]-r[1]) > 3: rects.add(r)
    caps = []
    for b in pg.get_text("blocks"):
        t = b[4].replace("\n", " ")
        m = re.match(r"\s*(Fig\.?|FIGURE|Figure|TECH FIG)\s*(" + pref + r"[\w.\-]*)", t)
        if m: caps.append((b[0], b[1], b[2], b[3], m.group(2)))
    caps.sort(key=lambda c: c[1])
    for (x0, y0, x1, y1, num) in caps:
        col = (x0, x1) if (x1 - x0) < W*0.55 else (0, W)
        prev = max([c[3] for c in caps if c[3] <= y0 and not (c[2] < col[0] or c[0] > col[1])] + [0])
        sel = [r for r in rects if r[3] <= y0 + 4 and r[1] >= prev - 2 and not (r[2] < col[0] + 5 or r[0] > col[1] - 5)]
        if not sel: print(f"p{p} {num}: NO IMAGE (vector?) cap at {round(x0)},{round(y0)}"); continue
        u = (min(r[0] for r in sel), min(r[1] for r in sel), max(r[2] for r in sel), max(r[3] for r in sel))
        print(f"p{p} {num}: {u[0]-5},{u[1]-5},{u[2]+5},{min(u[3]+5, y0-1)}")
