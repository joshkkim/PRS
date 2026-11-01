import sys, re, html, types, os, pymupdf
sys.path.insert(0, 'scripts'); import figrun as FR, upd
ns = dict(SOURCES=[], NOTES=[], NEW=[], UPD={}, upd=upd)
src = open('work/ch009_rerun_block.py').read().replace('import figrun', 'figrun = types.SimpleNamespace(apply=lambda *a, **k: 0)')
ns['types'] = types
exec(src, ns)
K = ns['K']
pages = {"JT871": ("janis3", [1244]), "JT872": ("janis3", [1244]), "JT873": ("janis3", [1245]), "JT874": ("janis3", [1245]), "JT875": ("janis3", [1245]),
         "NT611": ("neligan5_4", [256]), "NT612": ("neligan5_4", [257]), "NT401": ("neligan5_6", [1126]), "NT402": ("neligan5_6", [1126]), "NT403": ("neligan5_6", [1129]),
         "NT224": ("neligan5_6", [679]), "GT501": ("greens8", [2220]), "GT531": ("greens8", [2284]), "GT532": ("greens8", [2285]), "T91": ("grabb9", list(range(276, 282)))}
def norm(s): return re.sub(r'[^a-z0-9+]+', ' ', html.unescape(s).lower().replace('ﬁ', 'fi').replace('ﬂ', 'fl'))
for k, (b, pg) in pages.items():
    d = pymupdf.open(FR._pdf(b)); txt = norm(' '.join(d[p - 1].get_text() for p in pg)).replace(' ', '')
    h = K[k][1]; cells = re.findall(r'<t[dh]>(.*?)</t[dh]>', h) + [re.sub('<[^>]+>', ' ', h.split('</table>')[-1])]
    bad = []
    for c in cells:
        for part in re.split(r'<br>', c):
            w = norm(re.sub('<[^>]+>', ' ', part)).replace(' ', '')
            if w and w not in txt: bad.append(part[:70])
    print(k, len(cells), 'cells', 'OK' if not bad else 'MISSING: ' + ' | '.join(bad))
