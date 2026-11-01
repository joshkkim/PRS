import sys, os, re
sys.path.insert(0, os.path.expanduser('~/mnt/Anki/_ClaudeProject/scripts'))
import figrun, figidx
fitz = figrun._fitz(); d = fitz.open(figrun._pdf('neligan5_3'))
idx = {e['id']: e for e in figidx.index() if e['book'] == 'neligan5_3'}
for fid in sys.argv[1].split(','):
    e = idx['neligan5_3:' + fid]; fid = fid.split(':')[1]
    for pg in (e['page']-1, e['page'], e['page']+1):
        p = d[pg-1]
        cs = [(re.sub(r'\s+',' ',b[4])[:60], [round(v) for v in b[:4]]) for b in p.get_text('blocks') if re.match(r'\s*(Figure|Fig)', b[4])]
        if not any(fid in c[0] for c in cs): continue
        print('==', fid, 'page', pg, [round(v) for v in p.rect])
        for c in cs: print('  CAP', c)
        for im in p.get_images(full=True):
            for r in p.get_image_rects(im[0]):
                if r.width > 20: print('  IMG', [round(v) for v in r])
