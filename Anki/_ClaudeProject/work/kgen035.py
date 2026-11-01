"""kgen035.py: captions of every placed figure of the ch35 scope -> work/k035.json {fig id: [key, field, caption, file, width]}"""
import re, json, subprocess, sys
sys.path.insert(0, "scripts")
def clean(s):
    s = s.replace("ﬁ ", "fi").replace("ﬁ", "fi").replace("ﬂ ", "fl").replace("ﬂ", "fl").replace("ﬀ", "ff").replace("Classiﬁ cation", "Classification")
    s = re.sub(r"\s*\((?:Reprinted|Adapted|Reproduced|Redrawn|Modi(?:fi|ﬁ)ed|From|After|Printed|Asset|Data)[^)]*\)?", "", s)
    s = re.sub(r"\s+", " ", s).strip()
    for a, b in [("four- point", "four-point"), ("three- plate", "three-plate"), ("egg- shaped", "egg-shaped"), ("frac- ture", "fracture"), ("naso- orbito", "naso-orbito"), ("Pre- (top row)", "Pre- (top row)")]: s = s.replace(a, b)
    return s
def cut(s, n=300):
    if len(s) <= n: return s if s.endswith(".") else s + "."
    parts = re.split(r"(?<=\.)\s+(?=[A-Z(])", s); out = ""
    for p in parts:
        if len(out) + len(p) + 1 > n and out: break
        out = (out + " " + p).strip()
    if len(out) > n + 120: out = out[:n].rsplit(" ", 1)[0].rstrip(",;:") + "."
    out = re.sub(r"\s(?:\(?[A-H]\)?(?:\s?[,–\-]\s?[A-H])*|[A-H] and [A-H])\.$", "", out)
    return out if out.endswith(".") else out + "."
cap = {}
cur = None
for l in open("work/caps035.txt", encoding="utf-8"):
    m = re.match(r"### (\S+)", l)
    if m: cur = m.group(1); continue
    m = re.match(r"\s+cap p\d+ @[^:]*: (.*)", l)
    if m and cur:
        num = cur.split(":")[-1]
        t = m.group(1)
        if re.match(r"(FIGURE|Figure|Fig\.)\s*" + re.escape(num) + r"\b", t) and cur not in cap: cap[cur] = t
for l in open("work/capsot035.txt", encoding="utf-8"):
    i, c = l.split(" | ", 1); fid = i.split()[0]; cap[fid] = re.sub(r"^\[cap p\d+\] ", "", c.strip())
json.dump(cap, open("work/caps035_all.json", "w"), indent=0, ensure_ascii=False)
print(len(cap))
