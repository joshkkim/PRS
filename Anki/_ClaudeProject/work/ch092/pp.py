import sys, os, io, warnings; warnings.filterwarnings("ignore")
sys.path.insert(0, os.path.expanduser("~/mnt/Anki/_ClaudeProject/scripts")); import figrun
import pymupdf as fitz
from PIL import Image
out, book = sys.argv[1], sys.argv[2]; specs = sys.argv[3:]   # page or page:y0-y1
doc = fitz.open(figrun._pdf(book)); ims = []
for s in specs:
    p, _, r = s.partition(":"); pg = doc[int(p)-1]; R = pg.rect
    if r: y0, y1 = map(float, r.split("-")); R = fitz.Rect(0, y0, R.width, y1)
    ims.append(Image.open(io.BytesIO(pg.get_pixmap(clip=R, dpi=110, alpha=False).tobytes("png"))))
W = sum(i.width for i in ims) + 10*(len(ims)-1); H = max(i.height for i in ims)
im = Image.new("RGB", (W, H), "white"); x = 0
for i in ims: im.paste(i, (x, 0)); x += i.width + 10
im.save(os.path.expanduser(f"~/mnt/Anki/_ClaudeProject/work/ch092/{out}"), quality=85); print(out, im.size)
