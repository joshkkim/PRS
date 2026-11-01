import sys, re, json, html, warnings; warnings.filterwarnings("ignore")
sys.path.insert(0, 'scripts'); import figidx
import pymupdf as fitz
reg = json.load(open('scripts/books.json'))
T = '/sessions/rcw-01jduhtos3pidwicsqjeeh74/mnt/Texts/'
# (book, chapter keys, caption regex template, page offsets to search, display prefix)
spec = [('neligan5_6', ['V6-5', 'V6-7'], r"^Figure {n}\b", 'Neligan V6 Figure {n}.'),
        ('review_prs', ['17'], r"^Fig\. {n}\b", 'Review of PRS Figure {n}.'),
        ('greens8', ['7', '8'], r"Fig\. {n}\b", "Green's Figure {n}."),
        ('optech3', ['P6-05','P6-06','P6-07','P6-08','P6-09','P6-10','P6-11','P6-12'], r"^{tech}FIG {k}\b", 'Operative Techniques {lab}.')]
KEEP = ('year','soft','old','day','week','month','tendon','bone','screw','plate','pin','ulnar','radial','volar','dorsal','intra','extra','non','post','pre','mini','semi','co','two','three','short','long','well','high','low','self','re','side','step','wide','open','fracture','K','Y','T','V')
def clean(t):
    t = t.replace('ﬁ','fi').replace('ﬂ','fl').replace('ﬀ','ff').replace('ﬃ','ffi').replace('–','-').replace('—',' - ').replace('’',"'").replace('“','"').replace('”','"')
    t = re.sub(r"\s+", " ", t).strip()
    def hy(m):
        a, b = m.group(1), m.group(2)
        ws = re.findall(r"[A-Za-z0-9]+$", a)
        if not ws: return m.group(0)
        w = ws[0]
        return f"{a}-{b}" if (w in KEEP or w.lower() in KEEP or len(w) == 1 or w.isdigit()) else f"{a}{b}"
    t = re.sub(r"(\S+)- (\S)", hy, t); t = re.sub(r"(\S+)- (\S)", hy, t)
    t = re.sub(r"\s*\((?:[A-Z](?: and [A-Z])?, )?(?:From|Reprinted|Adapted|Courtesy|Copyright|Redrawn|Data from|Modified|Reproduced)[^)]*\)\.?", "", t)
    t = re.sub(r"\s*\(Copyright[^)]*\)", "", t)
    t = re.sub(r"(?<=[a-z\.])\d{1,2}(,\d{1,2})*(?=\s|$)", "", t)
    if len(t) > 480:
        cut = t[:480]; i = cut.rfind('. '); t = cut[:i+1] if i > 200 else cut.rsplit(' ', 1)[0] + '.'
    if not t.endswith('.'): t += '.'
    return html.escape(t, quote=False)
out = {}
for book, chs, pat, disp in spec:
    d = fitz.open(T + reg[book]['pdf'])
    for e in figidx.index():
        if e['book'] != book or str(e['ch']) not in chs: continue
        n = str(e['fig']); found = None
        if book == 'optech3':
            tech = 'TECH ' if n.startswith('T') else ''; k = n.lstrip('T')
            rx = re.compile(r"^" + tech + r"FIG " + k + r" •\s*"); lab = ("Tech Fig " if tech else "Figure ") + k
        else:
            rx = re.compile(pat.replace('{n}', re.escape(n)) + r"\s*"); lab = n
        rng = range(e['page'] - 4, e['page'] + 3)
        for pg in rng:
            if pg < 1: continue
            for b in d[pg - 1].get_text("blocks"):
                t = re.sub(r"\s+", " ", b[4]).strip()
                m = rx.search(t)
                if m and (book != 'greens8' or m.start() == 0 or t[m.start()-1] == ' '):
                    if book == 'optech3' and e['ch'] != ch_of(pg) if False else False: pass
                    found = t[m.end():]; break
            if found: break
        if found is None: found = e['cap']
        if book == 'greens8':
            found = re.split(r"\s+Fig\. \d+\.\d+ ", found)[0]
        if book == 'review_prs': found = re.sub(r'! (?=\d)', '< ', re.sub(r'" (?=\d)', '> ', found))
        pre = disp.replace('{n}', lab).replace('{lab}', lab)
        out[e['id']] = pre + ' ' + clean(found)
json.dump(out, open('work/ch086/captions.json', 'w'), indent=0, ensure_ascii=False)
print(len(out))
for k in list(out)[:3] + [k for k in out if 'optech' in k][:4] + [k for k in out if 'greens8:8:8.20' in k or 'greens8:7:7.63' in k]: print(k, '|', out[k][:300])
