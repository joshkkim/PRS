# usage: vbox.py book page x0,y0,x1,y1  -> union bbox of drawings/images/small text inside the rough region
import sys, json, os, pymupdf
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'scripts'))
import figrun
book, page = sys.argv[1], int(sys.argv[2]); R = pymupdf.Rect(*map(float, sys.argv[3].split(',')))
p = pymupdf.open(figrun._pdf(book))[page - 1]
print('page', p.rect, 'cropbox', p.cropbox, 'mediabox', p.mediabox)
rs = []
for d in p.get_drawings():
    r = d['rect']
    if r.intersects(R) and r.width < 600: rs.append(r)
for im in p.get_image_info():
    r = pymupdf.Rect(im['bbox'])
    if r.intersects(R): rs.append(r)
for b in p.get_text('dict')['blocks']:
    for l in b.get('lines', []):
        for s in l['spans']:
            r = pymupdf.Rect(s['bbox'])
            if r.intersects(R) and s['size'] < 8.5: rs.append(r)
u = pymupdf.Rect(rs[0])
for r in rs[1:]:
    u |= r & R if False else r
u &= pymupdf.Rect(R.x0-30, R.y0-30, R.x1+30, R.y1+30)
print('union', [round(v) for v in u])
