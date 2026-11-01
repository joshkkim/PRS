import re, json, sys
pages = {}; cur = None
for ln in open("work/k105/nboxes.txt", encoding="utf-8"):
    m = re.match(r"## \S+ p(\d+)", ln)
    if m: cur = int(m.group(1)); pages[cur] = {"img": [], "cap": []}; continue
    m = re.match(r"\s+img ([\d.,-]+)", ln)
    if m: pages[cur]["img"].append([float(v) for v in m.group(1).split(",")]); continue
    m = re.match(r"\s+txt ([\d.,-]+): Figure 19\.(\d+)", ln)
    if m: pages[cur]["cap"].append((int(m.group(2)), [float(v) for v in m.group(1).split(",")]))
out = {}
for p, d in pages.items():
    for im in d["img"]:
        x0, y0, x1, y1 = im; best = None
        for n, (cx0, cy0, cx1, cy1) in d["cap"]:
            ov = min(x1, cx1) - max(x0, cx0)
            if cy0 >= y1 - 6 and ov > 20:   # caption below, overlapping column
                s = cy0 - y1
            elif cx0 >= x1 - 6 and cy1 >= y0 and cy0 <= y1 + 10:   # caption to the right, beside the image
                s = 40 + (cx0 - x1)
            else: continue
            if best is None or s < best[0]: best = (s, n)
        if best: out.setdefault(best[1], {"page": p, "rects": []})["rects"].append(im)
        else: print("unmatched image", p, im)
for n in sorted(out): print(n, out[n])
json.dump(out, open("work/k105/nmatch.json", "w"))
print("figures matched:", len(out), "missing:", [n for n in range(1, 84) if n not in out])
