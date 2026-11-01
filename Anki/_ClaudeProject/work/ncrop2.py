import sys, os, re, io, json
sys.path.insert(0, os.path.expanduser('~/mnt/Anki/_ClaudeProject/scripts'))
import figrun, figidx
from PIL import Image
fitz = figrun._fitz(); d = fitz.open(figrun._pdf('neligan5_3'))
MEDIA = os.path.expanduser('~/mnt/Anki/Cards/media_updates')
args = sys.argv[1].split(','); over = json.loads(sys.argv[2]) if len(sys.argv) > 2 else {}
idx = {e['id']: e for e in figidx.index() if e['book'] == 'neligan5_3'}
def caps(p):
    out = []
    for b in p.get_text('blocks'):
        t = re.sub(r'\s+', ' ', b[4]).strip()
        m = re.match(r'(?:Figure|Fig\.?)\s*(\d+\.\d+(?:\.\d+)?)', t)
        if m: out.append((m.group(1), fitz.Rect(b[:4])))
    return out
def hov(a, b): return min(a.x1, b.x1) - max(a.x0, b.x0)
for fid in args:
    e = idx['neligan5_3:' + fid]; num = e['fig']; pg = None
    for p in (e['page'], e['page'] - 1, e['page'] + 1):
        if any(c[0] == num for c in caps(d[p - 1])): pg = p; break
    if not pg: print('NOCAP', fid); continue
    p = d[pg - 1]; C = caps(p); cb = [c for c in C if c[0] == num][0][1]
    rects = [r for im in p.get_images(full=True) for r in p.get_image_rects(im[0]) if r.width > 20 and r.height > 20]
    own = []
    for r in rects:
        below = [c for c in C if c[1].y0 >= r.y1 - 6 and hov(c[1], r) > 5]
        if below:
            o = min(below, key=lambda c: c[1].y0 - r.y1)
        else:   # side caption: nearest caption overlapping vertically
            side = [c for c in C if c[1].y0 < r.y1 and c[1].y1 > r.y0]
            if not side: continue
            o = min(side, key=lambda c: min(abs(c[1].x0 - r.x1), abs(r.x0 - c[1].x1)))
        if o[0] == num: own.append(r)
    if fid in over: U = fitz.Rect(*over[fid])
    else:
        if not own: print('NOIMG', fid, 'p', pg); continue
        U = fitz.Rect(own[0])
        for r in own[1:]: U |= r
        E = fitz.Rect(U.x0 - 40, U.y0 - 25, U.x1 + 40, U.y1 + 20)
        for b in p.get_text('dict')['blocks']:
            for l in b.get('lines', []):
                for s in l['spans']:
                    R = fitz.Rect(s['bbox']); t = s['text'].strip()
                    if t and s['size'] < 8.2 and R.intersects(E) and not R.intersects(cb) and not any(R.intersects(c[1]) for c in C): U |= R
        U = fitz.Rect(max(U.x0 - 4, 0), max(U.y0 - 4, 0), min(U.x1 + 4, p.rect.width), min(U.y1 + 3, p.rect.height))
    name = figidx.canonical('neligan5_3:' + fid).replace('.png', '')
    im = Image.open(io.BytesIO(p.get_pixmap(clip=U, dpi=220, alpha=False).tobytes('png'))).convert('RGB')
    if im.width > 1800: im = im.resize((1800, int(im.height * 1800 / im.width)), Image.LANCZOS)
    im.save(f'{MEDIA}/{name}.png', optimize=True); print('ok', fid, pg, [round(v) for v in U])
