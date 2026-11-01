import json, os, sys, io, contextlib
sys.path.insert(0, os.path.expanduser('~/mnt/Anki/_ClaudeProject/scripts')); import figrun
bx=json.load(open('work/gboxes.json')); only=sys.argv[1:]
for k,(pg,b) in sorted(bx.items(), key=lambda x:[int(v) for v in x[0].split('.')]):
    if not b or (only and k not in only): continue
    ch=int(k.split('.')[0]); name=f"Greens_ch{ch:03d}_fig{k}"
    with contextlib.redirect_stdout(io.StringIO()): figrun.crop('greens', pg, name, [tuple(b)], dpi=250)
print('done')
