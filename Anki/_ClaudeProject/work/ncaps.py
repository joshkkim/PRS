import sys, os, re, json
sys.path.insert(0, os.path.expanduser('~/mnt/Anki/_ClaudeProject/scripts'))
import figidx, figrun
fitz = figrun._fitz()
chs = sys.argv[1].split(',')
idx = [e for e in figidx.index() if e['book'].startswith('neligan') and e['ch'] in chs]
docs = {}
out = {}
for e in idx:
    b = e['book']; d = docs.setdefault(b, fitz.open(figrun._pdf(b)))
    num = e['fig']; pg = e['page']; cap = None
    for p in (pg, pg - 1, pg + 1):
        if p < 1 or p > len(d): continue
        for bl in d[p - 1].get_text('blocks'):
            t = re.sub(r'\s+', ' ', bl[4]).strip()
            if re.match(r'(Fig(ure)?\.?|FIG\.?)\s*' + re.escape(num) + r'\b', t): cap = (p, t); break
        if cap: break
    out[e['id']] = dict(page=cap[0] if cap else pg, cap=cap[1] if cap else e['cap'])
json.dump(out, open(os.path.expanduser('~/mnt/Anki/_ClaudeProject/work/ncap22.json'), 'w'), indent=0)
for k, v in out.items(): print(k, 'p%d' % v['page'], v['cap'][:300])
