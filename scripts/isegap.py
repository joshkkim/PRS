#!/usr/bin/env python3
"""isegap.py <deck regex> [chars=700] [filter regex] - in-service gap check for update runs.
For each question in the matching in-service deck(s), reports whether a sentence of its rationale is already on a
note in the working collection (USED <guid>) or not (OPEN, printed in full). Optional filter keeps only Q/A matching it.
OPEN means only that the rationale text is not attached anywhere: the fact may still be carded. Check with q.py."""
import sys, re, subprocess, os
sys.path.insert(0, os.path.dirname(__file__)); import upd
a = sys.argv[1:]; n = int(a[1]) if len(a) > 1 else 700; flt = re.compile(a[2], re.I) if len(a) > 2 else None
nz = lambda s: re.sub(r"[^a-z0-9 ]", "", re.sub(r"\s+", " ", s.lower()))
con = upd.ro(); notes = [(g, nz(upd.strip(f))) for g, f in con.execute("select guid, flds from notes where mid=?", (upd.MID,))]
t = subprocess.run([sys.executable, os.path.join(os.path.dirname(__file__), "rd.py"), "ise", a[0]], capture_output=True, text=True).stdout
s = re.split(r"\n(?=--- s\d+:)", t); used = opn = 0
for i, x in enumerate(s):
    if not re.search(r"correct response is", x): continue
    q = s[i - 1] if i > 0 else ""; q = q[q.find(":") + 2:]
    ans = re.sub(r"The correct response is Option \w\.? ?/? ?", "", x[x.find(":") + 2:])
    ans = re.sub(r"\(Please note that this pictorial[^)]*\)\s*/?\s*", "", ans)
    if flt and not flt.search(q + " " + ans): continue
    sents = [nz(z) for z in re.split(r"(?<=[.?])\s+|\s/\s", ans) if len(z) > 60]
    hit = set()
    for z in sents[:8]:
        k = z[:70]
        for g, f in notes:
            if k in f: hit.add(g)
    sl = re.match(r"--- (s\d+)", x).group(1)
    if hit: used += 1; print(f"[USED {sl}] {' '.join(sorted(hit)[:4])} :: {q[:110]}")
    else: opn += 1; print(f"\n[OPEN {sl}] Q: {q[:330]}\nA: {ans[:n]}\n")
print(f"\n{used} used, {opn} open")
