# autobox: estimate a figure's crop box from its caption on a PDF page (images + drawings + short labels, grown from the caption)
import sys, re
sys.path.insert(0, __import__('os').path.expanduser('~/mnt/Anki/_ClaudeProject/scripts')); import figrun
f = figrun._fitz()
def elements(p):
    W = p.rect.width; els = []
    for i in p.get_image_info():
        r = f.Rect(i['bbox'])
        if r.width > 8 and r.height > 8 and r.y0 > 40: els.append(('img', r))
    for d in p.get_drawings():
        r = d['rect']
        if r.y1 < 45 or (r.width > W * 0.8 and r.height < 4) or r.is_empty and r.width < 1 and r.height < 1: continue
        els.append(('drw', f.Rect(r)))
    caps, body = [], []
    for b in p.get_text('blocks'):
        r = f.Rect(b[:4]); t = re.sub(r'\s+', ' ', b[4]).strip()
        if r.y1 < 45: continue
        if re.match(r'(Figure|Fig\.|Table|TABLE) ?\d', t): caps.append((r, t))
        elif len(t.split()) <= 12 and r.width < 220: els.append(('lbl', r))
        else: body.append(r)
    return els, caps, body
def box(p, num):
    els, caps, body = elements(p)
    C = [r for r, t in caps if re.match(r'(Figure|Fig\.) ?%s[ .]' % re.escape(num), t)]
    if not C: return None
    C = C[0]
    above = [r for k, r in els if r.y1 <= C.y0 + 3 and r.y1 >= C.y0 - 40 and r.x1 > C.x0 - 260 and r.x0 < C.x1 + 260]
    if above: seed = above
    else: seed = [r for k, r in els if r.y0 < C.y1 + 15 and r.y1 > C.y0 - 15 and (r.x1 < C.x0 or r.x0 > C.x1)]
    if not seed: return None
    R = f.Rect(seed[0])
    for s in seed: R |= s
    others = [r for r, t in caps if r != C] + body
    changed = True
    while changed:
        changed = False
        for k, r in els:
            if r in seed: continue
            g = f.Rect(R.x0 - 10, R.y0 - 10, R.x1 + 10, R.y1 + 10)
            if not (g & r).is_empty and r.y1 <= max(C.y0, R.y1) + 3 and not (r.contains(R)):
                U = R | r
                if any(not (U & o).is_empty and (U & o).get_area() > 0.3 * o.get_area() for o in others): continue
                if U != R: R = U; changed = True
    return f.Rect(R.x0 - 4, R.y0 - 4, R.x1 + 4, min(R.y1 + 4, C.y0 - 1) if R.y1 <= C.y0 + 3 else R.y1 + 4)
if __name__ == '__main__':
    d = f.open(figrun._pdf(sys.argv[1]))
    for spec in sys.argv[2:]:
        pg, num = spec.split(':'); b = box(d[int(pg) - 1], num)
        print(spec, None if b is None else '%.0f,%.0f,%.0f,%.0f' % tuple(b))
