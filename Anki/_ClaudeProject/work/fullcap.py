import sys, os, re, json
sys.path.insert(0, os.path.expanduser('~/mnt/Anki/_ClaudeProject/scripts'))
import figrun, figidx
fitz = figrun._fitz(); d = fitz.open(figrun._pdf('neligan5_3'))
idx = {e['id']: e for e in figidx.index() if e['book'] == 'neligan5_3'}
out = {}
for fid in sys.argv[1].split(','):
    e = idx['neligan5_3:' + fid]; num = e['fig']; got = None
    for pg in (e['page'], e['page'] - 1, e['page'] + 1):
        for b in d[pg-1].get_text('blocks'):
            t = re.sub(r'\s+', ' ', b[4]).strip()
            if re.match(r'(Figure|Fig\.?)\s*' + re.escape(num) + r'\b', t): got = t; break
        if got: break
    out[fid] = got or e['cap']
    print(fid, '|', out[fid])
