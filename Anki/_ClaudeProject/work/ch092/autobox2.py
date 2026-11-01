# like autobox.py but also unions vector drawings and image rects; prints union above each caption within its column
import sys, os, re, warnings; warnings.filterwarnings("ignore")
sys.path.insert(0, os.path.expanduser("~/mnt/Anki/_ClaudeProject/scripts")); import figrun
import pymupdf as fitz
book, pref, pages = sys.argv[1], sys.argv[2], [int(p) for p in sys.argv[3].split(",")]
doc = fitz.open(figrun._pdf(book))
for p in pages:
    pg = doc[p-1]; W = pg.rect.width; H = pg.rect.height
    rects = [tuple(i["bbox"]) for i in pg.get_image_info()]
    for d in pg.get_drawings():
        r = d["rect"]
        if r.width < W*0.9 and (r.width > 2 or r.height > 2): rects.append(tuple(r))
    # text blocks that are short labels (inside figures) are not used; body text blocks bound the figure
    caps = []
    for b in pg.get_text("blocks"):
        t = b[4].replace("\n", " ")
        m = re.match(r"\s*(Fig\.?|FIGURE|Figure|TECH FIG)\s*(" + pref + r"[\w.\-]*)", t)
        if m: caps.append((b[0], b[1], b[2], b[3], m.group(2)))
    caps.sort(key=lambda c: c[1])
    for (x0, y0, x1, y1, num) in caps:
        col = (x0 - 5, x1 + 5) if (x1 - x0) < W*0.55 else (0, W)
        prev = max([c[3] for c in caps if c[3] <= y0 and not (c[2] < col[0] or c[0] > col[1])] + [0])
        sel = [r for r in rects if r[3] <= y0 + 3 and r[1] >= prev - 2 and r[0] >= col[0] - 300 and not (r[2] < col[0] or r[0] > col[1]) and r[1] > 20]
        if not sel: print(f"p{p} {num}: none (cap {round(x0)},{round(y0)},{round(x1)},{round(y1)})"); continue
        u = [min(r[0] for r in sel), min(r[1] for r in sel), max(r[2] for r in sel), max(r[3] for r in sel)]
        print(f"p{p} {num}: {max(0,u[0]-4):.0f},{max(0,u[1]-4):.0f},{min(W,u[2]+4):.0f},{min(y0-1,u[3]+4):.0f}   cap {round(x0)},{round(y0)},{round(x1)},{round(y1)}")
