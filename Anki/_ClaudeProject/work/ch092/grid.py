# render pages with 50-pt grid; usage: grid.py out.jpg book p1,p2,...  (2 pages per row)
import sys, os, warnings; warnings.filterwarnings("ignore")
sys.path.insert(0, os.path.expanduser("~/mnt/Anki/_ClaudeProject/scripts")); import figrun
import pymupdf as fitz
from PIL import Image, ImageDraw
out, book, pages = sys.argv[1], sys.argv[2], [int(p) for p in sys.argv[3].split(",")]
doc = fitz.open(figrun._pdf(book)); z = 1.25; ims = []
for p in pages:
    pg = doc[p-1]; pix = pg.get_pixmap(matrix=fitz.Matrix(z, z))
    im = Image.frombytes("RGB", (pix.width, pix.height), pix.samples); d = ImageDraw.Draw(im)
    for x in range(0, int(pg.rect.width), 50):
        d.line([(x*z, 0), (x*z, im.height)], fill=(255, 0, 0) if x % 100 == 0 else (255, 170, 170), width=1)
        d.text((x*z+2, 2), str(x), fill=(255, 0, 0))
    for y in range(0, int(pg.rect.height), 50):
        d.line([(0, y*z), (im.width, y*z)], fill=(0, 0, 255) if y % 100 == 0 else (170, 170, 255), width=1)
        d.text((2, y*z+2), str(y), fill=(0, 0, 255))
    d.text((im.width-60, 2), f"p{p}", fill=(0, 128, 0)); ims.append(im)
W = max(i.width for i in ims); H = max(i.height for i in ims); cols = 2; rows = (len(ims)+1)//2
sh = Image.new("RGB", (W*cols, H*rows), "white")
for k, im in enumerate(ims): sh.paste(im, ((k % cols)*W, (k//cols)*H))
sh.save(os.path.join("work", out), quality=70)
