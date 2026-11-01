import json, re, sys, io, contextlib
sys.path.insert(0, "scripts"); import figrun
mt = {int(k): v for k, v in json.load(open("work/k105/nmatch.json")).items()}
mt[83] = {"page": 611, "rects": [[83.0, 240.0, 267.0, 385.0]]}
caps = {}; cur = None
for ln in open("work/k105/nboxes.txt", encoding="utf-8"):
    m = re.match(r"## \S+ p(\d+)", ln)
    if m: cur = int(m.group(1)); caps[cur] = []; continue
    m = re.match(r"\s+txt ([\d.,-]+):", ln)
    if m: caps[cur].append([float(v) for v in m.group(1).split(",")])
done = {1, 13, 60, 62, 71, 72, 73}
only = [int(x) for x in sys.argv[1:]] or None
for n, d in sorted(mt.items()):
    if (only and n not in only) or (not only and n in done): continue
    x0 = min(r[0] for r in d["rects"]); y0 = min(r[1] for r in d["rects"]); x1 = max(r[2] for r in d["rects"]); y1 = max(r[3] for r in d["rects"])
    mg = [8, 8, 8, 8]
    for cx0, cy0, cx1, cy1 in caps.get(d["page"], []):
        if min(x1, cx1) > max(x0, cx0):
            if cy0 >= y1 - 2: mg[3] = min(mg[3], max(0, cy0 - y1 - 1.5))
            if cy1 <= y0 + 2: mg[1] = min(mg[1], max(0, y0 - cy1 - 1.5))
        if cy1 > y0 and cy0 < y1:
            if cx0 >= x1 - 2: mg[2] = min(mg[2], max(0, cx0 - x1 - 1.5))
            if cx1 <= x0 + 2: mg[0] = min(mg[0], max(0, x0 - cx1 - 1.5))
    box = (max(0, x0 - mg[0]), max(0, y0 - mg[1]), min(612, x1 + mg[2]), min(782, y1 + mg[3]))
    with contextlib.redirect_stdout(io.StringIO()):
        figrun.crop("neligan5_6", d["page"], f"Neligan_V6_chV6-19_fig19.{n}", [box])
    print(n, d["page"], [round(v) for v in box])
