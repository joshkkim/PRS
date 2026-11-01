import sys, os, json, sqlite3, re
sys.path.insert(0, os.path.expanduser("~/mnt/Anki/_ClaudeProject/scripts")); import upd
plan = upd.load_plan(21)
gm = json.load(open(f"{upd.PLANS}/ch021_guids.json")); st = json.load(open(f"{upd.CP}/work/state_ch021.json"))
def load(p):
    c = sqlite3.connect(f"file:{p}?mode=ro", uri=True); return {g: (f, t) for g, f, t in c.execute("select guid,flds,tags from notes")}
W = load(f"{upd.CP}/work/collection.anki2"); U = load(f"{upd.ROOT}/joshkikm/collection.anki2")
exp = {}
for c in plan.NEW:
    g = gm[upd.norm(c["t"])]; F = [""] * 11
    for k, ix in upd.FIDX.items(): F[ix] = c.get(k, "")
    exp[g] = F
for g, d in plan.UPD.items():
    f, t = st[g]; F = f.split("\x1f")
    for k, v in d.get("set", {}).items(): F[upd.FIDX[k]] = v
    for k, v in d.get("add", {}).items():
        ix = upd.FIDX[k]
        if upd.strip(v) and upd.strip(v)[:60] in upd.strip(F[ix]): continue
        F[ix] = (F[ix] + "<br>" if F[ix].strip() else "") + v
    for k, (a, b) in d.get("sub", {}).items(): F[upd.FIDX[k]] = F[upd.FIDX[k]].replace(a, b)
    exp[g] = F
print(len(exp), "notes produced by ch021 plan;", len(st), "in state")
names = "t x l q m g j n a o h".split()
for g, F in exp.items():
    for lbl, D in (("work", W), ("user", U)):
        if g not in D: print(g, lbl, "MISSING"); continue
        C = D[g][0].split("\x1f")
        for i, (a, b) in enumerate(zip(F, C)):
            if a != b: print(g, lbl, names[i], "| plan:", len(a), "| now:", len(b), "| tail now:", b[len(a)-0:][:160] if b.startswith(a) else "DIFFERENT START: "+b[:120])
# tags: what build would produce vs now
GT = "!!PSU::Resources::Grabbs.Smith::Part.II::(021)_Lasers_in_Plastic_Surgery"
carry = {}
for c in plan.NEW:
    g = gm[upd.norm(c["t"])]
    tags = [GT] + [plan.XT.get(k) for k in "mjn" if c.get(k) and k in plan.XT] + c.get("tags", [])
    now = U[g][1].split()
    extra = [x for x in now if x not in tags]
    if extra: print("TAGS", g, extra)
    carry.setdefault(g, {})["tags"] = extra
for g, d in plan.UPD.items():
    f, t = st[g]; tags = t.split() + [x for x in d.get("tags_add", []) if x not in t.split()]
    for k in "mj":
        pass
    now = U[g][1].split(); extra = [x for x in now if x not in tags]
    if extra: print("TAGS UPD", g, extra)
    carry.setdefault(g, {})["tags"] = extra
for g, F in exp.items():
    C = U[g][0].split("\x1f")
    for i, (a, b) in enumerate(zip(F, C)):
        if a != b:
            assert b.startswith(a), g
            carry.setdefault(g, {})[names[i]] = b[len(a):]
carry = {g: {k: v for k, v in d.items() if v} for g, d in carry.items()}; carry = {g: d for g, d in carry.items() if d}
json.dump(carry, open(f"{upd.PLANS}/ch021_carry.json", "w"), indent=1, ensure_ascii=False)
print("carry notes", len(carry), {g: list(d) for g, d in carry.items()})
