import sys, json, re, warnings; warnings.filterwarnings("ignore")
sys.path.insert(0, "scripts"); import figrun, figidx
fitz = figrun._fitz(); d = fitz.open(figrun._pdf("primus"))
idx = [e for e in json.load(open("figures/figure_index.json")) if e["book"] == "primus"]
plan = {}; problems = []
bypage = {}
for e in idx: bypage.setdefault(e["page"], []).append(e)
for pg, es in sorted(bypage.items()):
    p = d[pg - 1]
    rects = [r for im in p.get_images(full=True) for r in p.get_image_rects(im[0]) if r.width > 25 and r.height > 25]
    caps = {}
    for b in p.get_text("blocks"):
        t = re.sub(r"\s+", " ", b[4]).strip()
        m = re.match(r"FIGURE (\d+(?:\.\d+)?)[-.](\d+)", t)
        if m: caps[f"{m.group(1)}.{m.group(2)}"] = fitz.Rect(b[:4])
    used = set()
    for e in es:
        c = caps.get(e["fig"])
        if c is None: problems.append((e["id"], "no caption block", list(caps))); continue
        cands = [(c.y0 - r.y1, i) for i, r in enumerate(rects) if i not in used and r.y1 <= c.y0 + 3 and min(r.x1, c.x1) - max(r.x0, c.x0) > 10]
        if not cands: problems.append((e["id"], "no image above caption")); continue
        _, i = min(cands); used.add(i); r = rects[i]
        plan[e["id"]] = (pg, [round(r.x0 - 5), round(r.y0 - 5), round(r.x1 + 5), round(min(r.y1 + 5, c.y0 - 1))])
json.dump(plan, open("work/prplan.json", "w"), indent=0)
print(len(plan), "planned;", "problems:", problems)
