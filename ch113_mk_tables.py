import sys, re, json, html, warnings; warnings.filterwarnings("ignore")
sys.path.insert(0, __import__("os").path.expanduser("~/mnt/Anki/_ClaudeProject/scripts"))
import figrun, pymupdf as fitz
E = html.escape
T0 = '<table border="1" cellpadding="3" style="border-collapse:collapse;">'
def tr(cells, th=False):
    tg = "th" if th else "td"
    return "<tr>" + "".join(f"<{tg}>{c}</{tg}>" for c in cells) + "</tr>"
def tbl(cap, rows, head=None, foot=None):
    h = f"<b>{cap}</b><br>{T0}" + (tr(head, True) if head else "") + "".join(tr(r) for r in rows) + "</table>"
    if foot: h += "<br>" + foot
    return h
def ext(book, p):
    pg = fitz.open(figrun._pdf(book))[p-1]; return pg.find_tables().tables[0].extract()
def flat(s): return E(re.sub(r"\s+", " ", (s or "")).strip())
def lines(s): return "<br>".join(E(re.sub(r"\s+", " ", l).strip()) for l in (s or "").split("\n") if l.strip())
OUT = {}
# ---------- Grabb 113.1 (typed from p3827-3828, checked below)
OUT["G113_1"] = ("g", tbl("Table 113.1. National Pressure Ulcer Advisory Panel staging system for pressure injuries.",
  [["Stage 1","Nonblanching erythema","Pressure relief"],
   ["Stage 2","Partial-thickness loss of dermis","Pressure relief, wound care"],
   ["Stage 3","Full-thickness loss; subcutaneous tissue visible (but no muscle or bone)","Pressure relief, wound care, possible surgical debridement"],
   ["Stage 4","Full-thickness loss with exposed bone, tendon, or muscle","Pressure relief, wound care, possible surgical debridement"],
   ["Unstageable","Full-thickness loss, unknown depth due to eschar or slough","Wound care, removal of devitalized tissue for proper staging, possible surgical debridement"],
   ["Deep tissue pressure injury","Purple/maroon-colored intact skin with unknown true depth, or epidermal separation revealing dark wound bed or blood-filled blister","Pressure relief, monitor wound over time, may go on to need surgical debridement"],
   ["Mucosal membrane","Found on mucous membranes with a history of a medical device used at the location. These are not staged",""]],
  head=["","Description","Treatment"]), "Table 113.1.")
B = lambda xs: "<br>".join("• " + x for x in xs)
OUT["G113_2"] = ("g", tbl("Table 113.2. Nonoperative patient optimization.",
  [["<b>Pressure Relief</b>"],[B(["Use of pressure-relieving mattresses","Adjunct pressure-offloading devices (ie, foam wedges)","Frequent repositioning"])],
   ["<b>Nutritional Optimization</b>"],[B(["Consult a nutritionist for assessment and recommendations","Daily caloric intake of 30-35 kcal/kg of body weight","Daily protein intake of 1.25-1.5 g/kg of body weight","Ensure an albumin level greater than 3 g/dL and prealbumin level greater than 20 mg/dL prior to reconstruction"])],
   ["<b>Medical Optimization</b>"],[B(["Control all underlying medical comorbidities. This may require evaluation by a primary care physician and/or medical specialist","Diabetes control with HgbA1c of &lt;6%","Smoking cessation","Control muscle spasms (if applicable)"])],
   ["<b>Infection Management</b>"],[B(["If the patient presents with signs of sepsis, evaluate the patient for pneumonia, urinary tract infections, and bacteremia as these are more common than infection of the pressure injury","Soft tissue infection: may require sharp debridement","Osteomyelitis:<br>&nbsp;&nbsp;&nbsp;◦ Diagnosis with MRI<br>&nbsp;&nbsp;&nbsp;◦ Treat with combined debridement and 6 wk of antibiotic therapy<br>&nbsp;&nbsp;&nbsp;◦ Allow postdebridement cultures to guide antibiotic therapy"])],
   ["<b>Wound Care</b>"],[B(["Consult wound care specialists to help guide wound care recommendations","Choose a wound care option that best suits the patient, wound, and moisture level","Consider NPWT alone or with instillation/dwell time"])]]), "Table 113.2.")
OUT["G113_3"] = ("g", tbl("Table 113.3. Options for wound dressings.",
  [["Hydrogel","Dry wounds","Promotes autolytic debridement and adds moisture to a dry wound bed","Can cause surrounding maceration","AquaSite<sup>@</sup>"],
   ["Hydrocolloid","Low-exudative wounds","Promotes moist wound healing","Minimally absorptive and can cause maceration","DuoDerm"],
   ["Film","Minimally exudative wound","Transparent and therefore able to observe the wound bed","No absorbent properties and can disturb re-epithelialization on removal","Tegaderm"],
   ["Alginate","Highly exudative wounds","Highly absorbent","Can dry and stick to wounds","Algisite M"],
   ["Foam","Moderate- to high-exudative wounds","Absorbent and comes with adhesive barrier to stick","Can dry out wounds","Mepilex"]],
  head=["Dressing","Use","Advantages","Disadvantages","Example"]), "Table 113.3.")
OUT["G113_4"] = ("g", tbl("Table 113.4. Risk factors for postoperative complications.",
  [["<b>Recurrence/Reoperation</b>"],[B(["Young age (&lt;45 y)","Low albumin &lt;3.5 g/dL","African American","Ischial location","Flap choice: V-Y thigh flap<sup>a</sup>","Smoking","Premature sitting","Anemia requiring perioperative blood transfusion"])],
   ["<b>Infection</b>"],[B(["Diabetes","American Society of Anesthesiologists class &gt;3","Perioperative blood transfusion","Longer operative times"])],
   ["<b>Wound Dehiscence/Flap Failure</b>"],[B(["Ischial location","Low albumin &lt;3.5 g/dL","Anemia requiring perioperative blood transfusion","Longer operative time","Acute osteomyelitis","HgbA1c &gt;6%"])]],
  foot="<sup>a</sup> Controversial because of tension on closure."), "Table 113.4.")
# ---------- Neligan tables from the PDF table structure
r = ext("neligan5_4", 584)
OUT["NT1"] = ("a", tbl("Neligan V4 Table 16.1. Staging of pressure ulcers.", [[flat(a), flat(b)] for a, b in r[2:7]], head=["Stage","Description"], foot=flat(r[7][0])), "Neligan V4 Table 16.1.")
r = ext("neligan5_4", 590)
HEAD = ["1. Completely limited","2. Very limited","3. Slightly limited","4. No impairment","1. Constantly moist","2. Very moist","3. Occasionally moist","4. Rarely moist",
        "1. Bedfast","2. Chairfast","3. Walks occasionally","4. Walks frequently","1. Completely immobile","2. Very limited","3. Slightly limited","4. No limitation",
        "1. Very poor","2. Probably inadequate","3. Adequate","4. Excellent","1. Problem","2. Potential problem","3. No apparent problem"]
ROWH = [("Sensory perception","Ability to respond meaningfully to pressure-related discomfort"),("Moisture","Degree to which skin is exposed to moisture"),("Activity","Degree of physical activity"),
        ("Mobility","Ability to change and control body position"),("Nutrition","Usual food intake pattern"),("Friction and shear","")]
def braden(c):
    s = re.sub(r"[ \t]+", " ", c or "").strip()
    if not s: return ""
    parts, cur = [], []
    for l in s.split("\n"):
        l = l.strip()
        if l == "or": parts.append(" ".join(cur)); cur = []
        elif l: cur.append(l)
    parts.append(" ".join(cur))
    first = parts[0]; h = next(x for x in HEAD if first.startswith(x)); parts[0] = first[len(h):].strip()
    return f"{E(h)}<br>" + "<br>or<br>".join(E(p) for p in parts)
rows = []
for i, row in enumerate(r[1:7]):
    nm, sub = ROWH[i]; c0 = re.sub(r"\s+", " ", row[0]).strip(); assert c0 == (nm + (" " + sub if sub else "")), c0
    rows.append([f"<b>{E(nm)}</b>" + (f"<br>{E(sub)}" if sub else "")] + [braden(x) for x in row[1:]])
rows.append(["", "", "", "", "<b>Total score</b>"])
OUT["NT2"] = ("a", tbl("Neligan V4 Table 16.2. The Braden scale for predicting pressure sore risk.", rows, foot=lines(r[8][0])), "Neligan V4 Table 16.2.")
r = ext("neligan5_4", 594)
rows = [[flat(x) for x in row] for row in r[2:9] if row[0] and not row[0].startswith("(")]
# the Films and Hydrogel rows are merged by the extraction: split them (checked against the page)
fh = [i for i, row in enumerate(rows) if row[0].startswith("Films")][0]
rows[fh:fh+1] = [["Films","Semipermeable","Transparent","Low absorbency","Sheets","Every 1–7 days"],
                 ["Hydrogel","","Donate moisture to wound; cooling effect, pain relief","May predispose to maceration,<sup>139</sup> yeast<sup>140</sup>","Sheet or amorphous gel","Every 1–7 days"]]
rows = [[re.sub(r"wound137,138", "wound<sup>137,138</sup>", re.sub(r"exudate141", "exudate<sup>141</sup>", c)) for c in row] for row in rows]
OUT["NT3"] = ("a", tbl("Neligan V4 Table 16.3. Overview of wound dressings, in increasing order of absorbency.", rows, head=[flat(x) for x in r[1]], foot=flat(r[-1][0])), "Neligan V4 Table 16.3.")
for key, p, cap in (("NT4", 598, "Neligan V4 Table 16.4. Reconstructive options in sacral pressure sores."), ("NT5", 600, "Neligan V4 Table 16.5. Reconstructive options in ischial pressure sores."),
                    ("NT6", 602, "Neligan V4 Table 16.6. Reconstructive options in trochanteric pressure ulcers.")):
    r = ext("neligan5_4", p)
    OUT[key] = ("a", tbl(cap, [[lines(a), lines(b)] for a, b in r[1:-1]], foot=flat(r[-1][0])), cap.split(" Reconstructive")[0])
json.dump(OUT, open(__import__("os").path.expanduser("~/mnt/Anki/_ClaudeProject/work/ch113/tables.json"), "w"), indent=0, ensure_ascii=False)
for k, (c, h, i) in OUT.items(): print(k, c, i, len(h))
