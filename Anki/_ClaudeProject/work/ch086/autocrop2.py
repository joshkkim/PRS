import sys, re, json, warnings, subprocess; warnings.filterwarnings("ignore")
sys.path.insert(0, 'scripts'); import figidx, figrun
import pymupdf as fitz
book, chs = sys.argv[1], sys.argv[2].split(',')
reg = json.load(open('scripts/books.json')); d = fitz.open('/sessions/rcw-01jduhtos3pidwicsqjeeh74/mnt/Texts/' + reg[book]['pdf'])
want = {e['fig']: e for e in figidx.index() if e['book'] == book and str(e['ch']) in chs}
out = []
for pg in range(min(e['page'] for e in want.values()) - 2, max(e['page'] for e in want.values()) + 3):
    p = d[pg - 1]
    caps = []
    for b in p.get_text("blocks"):
        t = re.sub(r"\s+", " ", b[4]).strip()
        for m in re.finditer(r"Fig\. (\d+\.\d+)", t):
            if t.startswith(m.group(0)) or m.start() > 0 and t[m.start()-1] == ' ' and 'Fig' not in t[:m.start()]:
                pass
        m = re.match(r"Fig\. (\d+\.\d+)", t)
        if m and m.group(1) in want: caps.append((m.group(1), fitz.Rect(b[:4])))
        # a second caption inside the same block
        for m2 in re.finditer(r"(?<=\s)Fig\. (\d+\.\d+) [A-Z]", t):
            if m2.group(1) in want and m2.group(1) not in [c[0] for c in caps]: caps.append((m2.group(1), fitz.Rect(b[:4])))
    if not caps: continue
    rects = [r for im in p.get_images(full=True) for r in p.get_image_rects(im[0]) if r.width > 8 and r.height > 8]
    groups = {c[0]: [] for c in caps}
    for r in rects:
        best = None
        for num, cr in caps:
            hov = min(r.x1, cr.x1) - max(r.x0, cr.x0)
            if hov <= 0: continue
            dy = cr.y0 - r.y1
            score = dy if dy >= -2 else 1000 + abs(dy)
            if best is None or score < best[0]: best = (score, num)
        if best is None:
            best = min(((abs(cr.y0 - r.y1), num) for num, cr in caps))
        groups[best[1]].append(r)
    for num, cr in caps:
        g = groups[num]
        if not g: out.append((num, pg, None)); continue
        u = fitz.Rect(g[0])
        for r in g[1:]: u |= r
        u = fitz.Rect(max(u.x0 - 6, 0), max(u.y0 - 6, 0), min(u.x1 + 6, p.rect.width), min(u.y1 + 6, cr.y0 - 1 if cr.y0 > u.y1 else u.y1 + 6))
        out.append((num, pg, u))
done = set()
for num, pg, u in out:
    e = want[num]
    if num in done: continue
    if u is None: print('NOBOX', num, pg); continue
    done.add(num)
    name = subprocess.run([sys.executable, 'scripts/figidx.py', 'name', e['id']], capture_output=True, text=True).stdout.strip()[:-4]
    import os
    if os.environ.get("DOCROP") or not os.path.exists(f"../Cards/media_updates/{name}.png"): figrun.crop(book, pg, name, [(u.x0, u.y0, u.x1, u.y1)])
    print(num, pg, f"{u.x0:.0f},{u.y0:.0f},{u.x1:.0f},{u.y1:.0f}", name)
print('MISSING', sorted(set(want) - done, key=lambda s: [int(x) for x in s.split('.')]))
