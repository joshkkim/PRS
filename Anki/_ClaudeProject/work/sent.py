"""sent.py <src-key> <regex> [<regex>...]: print the sentence(s) of work/src_<key>.txt (or a path) matching each regex, with the line around it."""
import sys, re, os
f = sys.argv[1]; p = f if os.path.exists(f) else f"work/src_{f}.txt"
t = re.sub(r"\s+", " ", open(p, encoding="utf-8", errors="replace").read()).replace("ﬁ", "fi").replace("ﬂ", "fl").replace("ﬀ", "ff")
for rx in sys.argv[2:]:
    ms = list(re.finditer(rx, t, re.I)); print(f"## {rx}: {len(ms)}")
    for m in ms[:4]:
        a = max(t.rfind(". ", 0, m.start()), t.rfind("• ", 0, m.start()), m.start() - 400) + 2
        b = t.find(". ", m.end()); b = len(t) if b < 0 else min(b + 1, m.end() + 500)
        print("   ", t[a:b])
