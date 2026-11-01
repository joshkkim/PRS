#!/usr/bin/env python3
"""ise.py <deck regex> [chars=600] [start=0] [n=999] - condensed Q/A view of an in-service deck."""
import sys, re, subprocess, os
a = sys.argv[1:]; n = int(a[1]) if len(a) > 1 else 600; st = int(a[2]) if len(a) > 2 else 0; cnt = int(a[3]) if len(a) > 3 else 999
t = subprocess.run([sys.executable, os.path.join(os.path.dirname(__file__), "rd.py"), "ise", a[0]], capture_output=True, text=True).stdout
s = re.split(r"\n(?=--- s\d+:)", t); out = []
for i, x in enumerate(s):
    if re.search(r"correct response is", x):
        q = s[i - 1] if i > 0 else ""; qm = re.findall(r"[A-Z][^.?/]*\?", q)
        ans = re.sub(r"The correct response is Option \w\.? ?/? ?", "", x[x.find(":") + 2:])
        ans = re.sub(r"\(Please note that this pictorial[^)]*\)\s*/?\s*", "", ans)
        out.append("Q: " + (qm[-1] if qm else q[q.find(":") + 2:][:150]).strip()[:170] + "\nA: " + ans[:n].replace("\n", " "))
print(len(out), "questions"); print("\n".join(out[st:st + cnt]))
