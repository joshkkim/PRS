import sys, re, json, warnings; warnings.filterwarnings("ignore")
sys.path.insert(0, '/sessions/rcw-01jduhtos3pidwicsqjeeh74/mnt/Anki/_ClaudeProject/scripts'); import figidx
import pymupdf as fitz
reg = json.load(open('/sessions/rcw-01jduhtos3pidwicsqjeeh74/mnt/Anki/_ClaudeProject/scripts/books.json'))
want = [tuple(a.split(':')) for a in sys.argv[1:]]
docs = {}
for e in figidx.index():
    if (e['book'], str(e['ch'])) not in want: continue
    d = docs.setdefault(e['book'], fitz.open('/sessions/rcw-01jduhtos3pidwicsqjeeh74/mnt/Texts/' + reg[e['book']]['pdf']))
    num = e['fig']; cap = None
    for pg in (e['page'], e['page'] + 1, e['page'] - 1):
        if pg < 1 or pg > len(d): continue
        for b in d[pg - 1].get_text("blocks"):
            t = re.sub(r"\s+", " ", b[4]).strip()
            pat = (r"^(FIGURE|Figure|FIG\.?|TECH FIG)\s*" + re.escape(str(num).replace('T','')) + r"\b") if not str(num).startswith('T') else (r"^TECH FIG\s*" + re.escape(str(num)[1:]) + r"\b")
            if re.match(pat, t, re.I): cap = (pg, t); break
        if cap: break
    print(e['id'], f"p{cap[0] if cap else e['page']}", (cap[1] if cap else '?? ' + e['cap'])[:700])
