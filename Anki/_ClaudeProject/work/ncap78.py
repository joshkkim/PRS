import sys, re, json, warnings; warnings.filterwarnings("ignore")
sys.path.insert(0, "scripts")
import figrun
fitz = figrun._fitz(); d = fitz.open(figrun._pdf("neligan5_6"))
out = {}
for p in range(40, 160):
    pg = d[p-1]
    for b in pg.get_text("blocks"):
        t = " ".join(b[4].split())
        m = re.match(r"Figure ([123]\.\d+)\b", t)
        if m and m.group(1) not in out:
            out[m.group(1)] = (p, t)
json.dump(out, open("work/ncap78.json", "w"), indent=0, ensure_ascii=False)
for k in sorted(out, key=lambda s: tuple(map(int, s.split(".")))):
    print(k, out[k][0], out[k][1][:400]); print()
