"""stitch.py <book> <name> <page>:<x0,y0,x1,y1> [<page>:<box> ...] : crop boxes from several pages and stack them vertically."""
import sys, io, os; sys.path.insert(0, "scripts"); import figrun
from PIL import Image
fitz = figrun._fitz(); d = fitz.open(figrun._pdf(sys.argv[1])); ims = []
for s in sys.argv[3:]:
    pg, b = s.split(":"); p = d[int(pg) - 1]
    ims.append(Image.open(io.BytesIO(p.get_pixmap(clip=fitz.Rect(*map(float, b.split(","))), dpi=300, alpha=False).tobytes("png"))).convert("RGB"))
W = max(i.width for i in ims); im = Image.new("RGB", (W, sum(i.height for i in ims) + 10 * (len(ims) - 1)), "white"); y = 0
for i in ims: im.paste(i, ((W - i.width) // 2, y)); y += i.height + 10
if im.width > 1800: im = im.resize((1800, int(im.height * 1800 / im.width)), Image.LANCZOS)
out = f"{figrun.MEDIA}/{sys.argv[2]}.png"; im.save(out, optimize=True); print("saved", sys.argv[2], im.size, os.path.getsize(out) // 1024, "KB")
