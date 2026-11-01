import sys, os, re, io, json
sys.path.insert(0, os.path.expanduser('~/mnt/Anki/_ClaudeProject/scripts'))
import figrun, figidx
from PIL import Image
fitz = figrun._fitz(); d = fitz.open(figrun._pdf('neligan5_3'))
MEDIA = os.path.expanduser('~/mnt/Anki/Cards/media_updates')
ids = sys.argv[1].split(',')
idx = {e['id']: e for e in figidx.index() if e['book'] == 'neligan5_3'}
def capblocks(p):
    out = []
    for b in p.get_text('blocks'):
        t = re.sub(r'\s+', ' ', b[4]).strip()
        m = re.match(r'(?:Figure|Fig\.?)\s*(\d+\.\d+(?:\.\d+)?)', t)
        if m: out.append((m.group(1), fitz.Rect(b[:4]), t))
    return out
res = {}
for fid in ids:
    e = idx['neligan5_3:' + fid]; num = e['fig']; pg = None
    for p in (e['page'], e['page'] - 1, e['page'] + 1):
        caps = capblocks(d[p - 1])
        if any(c[0] == num for c in caps): pg = p; break
    if not pg: print('NOCAP', fid); continue
    p = d[pg - 1]; caps = capblocks(p); cb = [c for c in caps if c[0] == num][0][1]
    rects = [r for im in p.get_images(full=True) for r in p.get_image_rects(im[0]) if r.width > 20 and r.height > 20]
    # vector drawings as fallback
    above_caps = [c[1] for c in caps if c[0] != num and c[1].y1 <= cb.y0 + 2 and (min(c[1].x1, cb.x1) - max(c[1].x0, cb.x0)) > 0]
    top = max([c.y1 for c in above_caps], default=0)
    cand = [r for r in rects if r.y1 <= cb.y0 + 4 and r.y0 >= top - 2]
    side = False
    if not cand:   # caption beside the figure: rects overlapping caption vertically
        cand = [r for r in rects if r.y0 < cb.y1 and r.y1 > cb.y0 - 200 and (r.x1 <= cb.x0 + 4 or r.x0 >= cb.x1 - 4)]; side = True
    if not cand: print('NOIMG', fid, 'p', pg); continue
    U = fitz.Rect(cand[0])
    for r in cand[1:]: U |= r
    E = fitz.Rect(U.x0 - 30, U.y0 - 20, U.x1 + 30, U.y1 + 20)
    for b in p.get_text('blocks'):
        R = fitz.Rect(b[:4]); t = re.sub(r'\s+', ' ', b[4]).strip()
        if len(t) <= 45 and R.intersects(E) and not R.intersects(cb) and not re.match(r'(Figure|Fig)', t): U |= R
    U = fitz.Rect(max(U.x0 - 5, 0), max(U.y0 - 5, 0), min(U.x1 + 5, p.rect.width), min(U.y1 + 4, cb.y0 - 1 if not side else U.y1 + 4))
    name = figidx.canonical('neligan5_3:' + fid).replace('.png', '')
    im = Image.open(io.BytesIO(p.get_pixmap(clip=U, dpi=220, alpha=False).tobytes('png'))).convert('RGB')
    if im.width > 1800: im = im.resize((1800, int(im.height * 1800 / im.width)), Image.LANCZOS)
    im.save(f'{MEDIA}/{name}.png', optimize=True); res[fid] = dict(name=name, page=pg, box=[round(v) for v in U]); print('ok', fid, name, pg, [round(v) for v in U])
json.dump(res, open(os.path.expanduser('~/mnt/Anki/_ClaudeProject/work/ncrop_out.json'), 'a'))
