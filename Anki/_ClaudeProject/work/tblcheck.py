import sys, re, html, importlib
sys.path.insert(0, '.'); sys.path.insert(0, '../chapters/plans')
import figrun
fitz = figrun._fitz()
def _lig(s): return s.replace("ﬁ ", "fi").replace("ﬂ ", "fl").replace("ﬁ","fi").replace("ﬂ","fl").replace("\u00ad","")
def words(s): return re.findall(r"[a-z0-9]+", _lig(html.unescape(re.sub(r"<[^>]+>", " ", s))).lower())
def pwords(s): return re.findall(r"[a-z0-9]+", _lig(s).lower())
def check(mod, spec):
    T = importlib.import_module(mod)
    for name, (book, pages) in spec.items():
        d = fitz.open(figrun._pdf(book)); txt = " ".join(d[p-1].get_text() for p in pages)
        pw = set(pwords(txt)) | set(pwords(''.join(chr(ord(c)+31) if 33<=ord(c)<=95 else c for c in txt)))
        h = getattr(T, name); h = h.split("[VERIFY")[0]
        miss = [w for w in words(h) if w not in pw]
        print(name, "OK" if not miss else f"MISSING {sorted(set(miss))}")
if __name__ == "__main__":
    spec = eval(sys.argv[2]); check(sys.argv[1], spec)
