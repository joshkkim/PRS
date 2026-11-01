import re, json, sys, os
sys.path.insert(0, "work"); sys.path.insert(0, "scripts")
from kgen035 import clean, cut
import figidx
cap = json.load(open("work/caps035_all.json")); cap.update(json.load(open("work/capfix035.json")))
ids = [l.split()[0] for l in open("work/ids035.txt") if l.strip()]
OMIT_OT = set(l.strip() for l in open(os.path.expanduser("~/b.txt"))) - set(l.strip() for l in open(os.path.expanduser("~/a.txt")))
OMIT_OT |= {"optech3:P2-49:2"}
ell_place = set(open(os.path.expanduser("~/ellis_place.txt")).read().split()) - {"ellis3:3:3.15"}
out = []
def key(fid):
    b, ch, n = fid.split(":")
    if b == "janis3": return {"34": "JA", "35": "JB", "36": "JC"}[ch] + n.split(".")[1]
    if b == "michigan2": return "M" + n.split(".")[1]
    if b == "review_prs": return "R" + n.split(".")[1]
    if b == "neligan5_3": return ("N" if ch == "V3-1" else "P") + n.split(".")[1]
    if b == "ellis3": return "E" + n.replace(".", "_")
    if b == "optech3": return ("O" + ch[3:] if ch.startswith("P2-") else "OP" + ch[1:].replace("-", "")) + "_" + n
for fid in ids:
    b, ch, n = fid.split(":")
    if b == "grabb9": continue
    if b == "optech3" and fid in OMIT_OT: continue
    if b == "ellis3" and fid not in ell_place: continue
    c = cap.get(fid) or {"michigan2:28:28.1":"Figure 28-1. Mandible anatomy.","michigan2:28:28.2":"Figure 28-2. Skeletal orbital anatomy and the relationship of the superior and inferior orbital fissures and optic foramen.","michigan2:28:28.3":"Figure 28-3. Vertical and transverse buttresses of the facial skeleton.","michigan2:28:28.4":"Figure 28-4. Le Fort fracture patterns.","neligan5_3:V3-1:1.21":"Figure 1.21 Saddle nose deformity related to collapse of the nasal dorsum from bilateral naso-orbito-ethmoid fractures.","neligan5_3:V3-22:22.18":"Figure 22.18 Fracture of frontal bone."}.get(fid)
    if not c: print("NOCAP", fid); continue
    c = re.sub(r"^(TECH FIG|FIGURE|Figure|Fig\.|FIG)\s*[\w.\-]+\s*(•\s*)?", "", c).strip()
    c = re.sub(r":\d+[-–]\d+\.\)", "", c)
    c = cut(clean(c), 260)
    if fid == "neligan5_3:V3-22:22.19": c = "The fracture shown in Fig. 22.18 has been reconstructed according to the method depicted in Fig. 22.17."
    if b == "janis3": f, pre = "j", f"Figure {n}. "
    elif b == "michigan2": f, pre = "m", f"Figure {n.replace('.', '-')}. "
    elif b == "review_prs": f, pre = "a", f"Review of PRS Figure {n}. "
    elif b == "neligan5_3": f, pre = "a", f"Neligan V3 Figure {n}. "
    elif b == "ellis3": f, pre = "a", f"Ellis Figure {n}. "
    else: f, pre = "a", ("Operative Techniques Tech Fig " + n[1:] if n.startswith("T") else "Operative Techniques Fig " + n) + ". "
    out.append([key(fid), fid, f, pre + c, figidx.canonical(fid)])
json.dump(out, open("work/k035.json", "w"), indent=0, ensure_ascii=False)
print(len(out))
