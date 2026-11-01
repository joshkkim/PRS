
# ======================= FIGURE RERUN (U.9), 2026-10-31 =======================
# Figures and tables only: no new cards, no Text or Extra change. Scope confirmed with Kim: figures/chapter_scopes.json entry "108" (full proposed scope).
# Pass 1: Grabb 108, Janis 61 and 63, Michigan 49, Neligan V4-10, V4-11, V4-12.
import json as _json, figrun
sys.path.insert(0, upd.PLANS)
from ch108_tables import G108_1, G108_2, G108_3, J61_1, J61_2, J63_1
SOURCES = SOURCES + ["Figure rerun 2026-10-31: Grabb ch108 Figures 108.1 to 108.7 and Tables 108.1 to 108.3; Janis ch61 Figures 61.1 to 61.4 and Tables 61.1, 61.2; Janis ch63 Figures 63.1 to 63.4 and Table 63.1; Michigan ch49 Figures 49-1, 49-2; Neligan V4 ch10, ch11, ch12 Figures and Tables 12.1, 12.2; figures already in the collection (Grabb 73.4, Review of PRS 9.10, Operative Techniques P4-02 Figure 9)"]
# ---- later additions by other chapters to notes this plan rebuilds, read from the working collection 2026-10-31 (work/ch108_carrycheck.py)
_CARRY = _json.load(open(os.path.join(upd.PLANS, "ch108_carry.json")))
_GM = _json.load(open(os.path.join(upd.PLANS, "ch108_guids.json")))
for _c in NEW:
    _d = _CARRY.get(_GM.get(upd.norm(_c["t"])))
    if not _d: continue
    for _k, _v in _d.items():
        if _k == "tags": _c["tags"] = list(dict.fromkeys(_c.get("tags", []) + _v))
        else: _c[_k] = _c.get(_k, "") + _v
for _g, _d in _CARRY.items():
    if _g not in UPD: continue
    _u = UPD[_g]; _a = _u.setdefault("add", {})
    for _k, _v in _d.items():
        if _k == "tags": _u["tags_add"] = list(dict.fromkeys(_u.get("tags_add", []) + _v))
        else: _a[_k] = _a.get(_k, "") + (_v[4:] if _k not in _a and _v.startswith("<br>") else _v)   # the build joins an add to the field with <br> already

TJ61 = upd.tag("janis", 61); TJ63 = upd.tag("janis", 63); TM49 = upd.tag("michigan", 49); TR9 = upd.tag("review", 9)
TOT402 = "!!PSU::Resources::Operative.Technique::Volume.II::Part.04::(002)_Breast_Augmentation_Subglandular_Subfascial_and_Submuscular_Implant_Placement"
K = {}
def _fig(cap, file, w=450): return f'{cap}<br><img src="{file}" style="width: {w}px;">'
def _k(key, col, cap, file, w=450, tags=()): K[key] = (col, _fig(cap, file, w), file, list(tags))
def _t(key, col, html, ident, tags=()): K[key] = (col, html, ident, list(tags))
# Grabb ch108 (108.1, 108.3, 108.4 are the Oct 4 files; the rest embedded images, sheet k108_sheet1)
K["G1"] = ("g", F1, "GrabbSmith9_ch108_fig108.1.png", []); K["G3"] = ("g", F3, "GrabbSmith9_ch108_fig108.3.png", []); K["G4"] = ("g", F4, "GrabbSmith9_ch108_fig108.4.png", [])
_k("G2", "g", "Figure 108.2. Soft tissue chest wall reconstruction. A. A 40-year-old woman with inflammatory breast cancer after resection. B. Right pedicled myocutaneous latissimus dorsi flap. C. Postoperative result.", "GrabbSmith9_ch108_fig108.2.png", 560)
_k("G5", "g", "Figure 108.5. Posterior cervical reconstruction after wound dehiscence secondary to radiotherapy. A. Right pedicled myocutaneous trapezius flap. B. Postoperative result.", "GrabbSmith9_ch108_fig108.5.png", 500)
_k("G6", "g", "Figure 108.6. Reconstruction of thoracic defect with a pedicled latissimus dorsi flap. A. Wide local excision of melanoma. B. Ipsilateral pedicled myocutaneous latissimus dorsi flap. C. Postoperative result.", "GrabbSmith9_ch108_fig108.6.png", 560)
_k("G7", "g", "Figure 108.7. Coverage of exposed spinal hardware in the setting of previous radiotherapy. A. Exposed spinal hardware at the lumbosacral region with radiation skin changes. B. Left keystone fasciocutaneous flap and right pedicled superior gluteal artery perforator flap. C. Postoperative result.", "GrabbSmith9_ch108_fig108.7.png", 560)
_t("GT1", "g", G108_1, "Table 108.1."); _t("GT2", "g", G108_2, "Table 108.2."); _t("GT3", "g", G108_3, "Table 108.3.")
_k("G734", "g", "Figure 73.4. Anatomic representations of the classic Poland syndrome.", "GrabbSmith9_ch073_fig73.4.png", 400)
# Janis ch61, ch63 (page crops, sheets k108_sheet1 to 1c) and tables
for _key, _n, _cap, _w, _tg in [("J611", "61.1", "The bony thorax.", 400, TJ61), ("J612", "61.2", "A, The neurovascular bundle and B, the intercostal musculature.", 450, TJ61),
        ("J613", "61.3", "AMSTERDAM classification (assiduous mediastinal sternal debridement and aimed management).", 500, TJ61), ("J614", "61.4", "Transverse sternal plate fixation.", 400, TJ61),
        ("J631", "63.1", "Cross-sectional musculoskeletal anatomy at the cervical, thoracic, and lumbar levels.", 450, TJ63),
        ("J632", "63.2", "A, Thoracic spine wound with exposed hardware and underlying spinal cord after vertebrectomy for metastatic renal cell carcinoma. B, Dead space obliterated, cord protected, and hardware covered with bilateral paraspinous muscle advancement flaps.", 500, TJ63),
        ("J633", "63.3", "A, Defect after S3 level partial sacrectomy for chordoma. B, Defect reconstructed with pedicled superior gluteal artery perforator (SGAP) flap.", 500, TJ63),
        ("J634", "63.4", "Three-dimensional reconstructed computed tomographic image after T10–T11 vertebrectomy for chordoma. T10 and T11 vertebral bodies reconstructed with free fibula flap. Hardware is highlighted in blue coloration.", 300, TJ63)]:
    _k(_key, "j", f"Figure {_n}. {_cap}", f"Janis_ch0{_n.split('.')[0]}_fig{_n}.png", _w, [_tg])
_t("JT611", "j", J61_1, "Table 61.1.", [TJ61]); _t("JT612", "j", J61_2, "Table 61.2.", [TJ61]); _t("JT631", "j", J63_1, "Table 63.1.", [TJ63])
# Michigan ch49 (49-1 stacked from pages 565 and 566)
_k("M1", "m", "Figure 49-1. Vascular anatomy of the chest wall, axilla, and upper arm. (A) Anterior view. (B) Posterior view.", "Michigan_ch049_fig49.1.png", 450, [TM49])
_k("M2", "m", "Figure 49-2. Common pedicled flaps for thoracic or abdominal wall reconstruction and their arterial anatomy.", "Michigan_ch049_fig49.2.png", 450, [TM49])
# Neligan V4 ch10 to ch12 (page crops, sheets k108_nel10 to nel12c)
_NC = {
 "10.1": "(A–D) Surface anatomy of the human trunk.", "10.2": "Angiosomes of the human body.", "10.3": "Cadaver dissection of the pectoralis major muscle.",
 "10.4": "Cadaver dissection of the pectoralis major muscle elevated to show its blood supply.", "10.5": "Cadaver dissection of the anterior chest showing the intercostal muscles.",
 "10.6": "The subscapular vessel system gives rise to numerous flaps through the circumflex scapular vessels and thoracodorsal vessels.", "10.7": "Cadaver dissection of the muscles of the back.",
 "10.8": "Cadaver dissection of a scapula flap showing the triangular space.", "10.9": "Cadaver dissection of the deep back muscles.", "10.10": "Clinical example of a deep inferior epigastric perforator.",
 "10.11": "Cadaver dissection of the medial and lateral row perforators of the deep inferior epigastric system.", "10.12": "Cadaver dissection of the semilunar line showing the junction between the oblique muscles and the rectus abdominis muscle.",
 "10.13": "Cadaver dissection showing the deeper layers of the lateral abdominal wall.", "10.14": "The deep inferior epigastric system and intercostal nerves.", "10.15": "The femoral vessels in the groin.",
 "10.16": "Cadaver dissection of the sartorius muscle in the groin.", "10.17": "Cadaver dissection of the gracilis muscle in the groin.", "10.18": "Schematic of the male (A) and female (B) perineum.",
 "10.19": "Schematic of the muscles of the buttock.", "10.20": "The skeletal structure of the trunk.",
 "11.3": "(A) Patient presenting with recurrence of osteosarcoma following initial reconstruction with latissimus flap. (B) Resection of tumor, prior latissimus flap, prior mesh, and multiple ribs. Reconstruction of rib defect with biologic mesh (C) and free anterolateral thigh (ALT) flap to the deep inferior epigastric artery (DIEA) and vein (DIEV) (D).",
 "11.4": "Patient with osteoradionecrosis of the left chest wall (A) treated with radical debridement and reconstruction with free anterolateral thigh (ALT) flap (B).",
 "11.5": "(A,B) Cerclage parasternal wires to assist with sternal plating.", "11.6": "Sternal non-union (A) treated with removal of cerclage wires and placement of sternal plates (B).",
 "11.7": "(A–C) Use of biologic mesh to reconstruct sternal and anterior rib defect and coverage with vertical rectus abdominis flap (VRAM) flap.",
 "11.8": "Use of synthetic mesh to reconstruct diaphragmatic defect (A), biologic mesh to reconstruct rib defect (B), and covered with free ALT flap (C,D).",
 "11.9": "Pectoralis major muscle flap vascular anatomy.", "11.10": "(A,B) Bilateral pectoralis major muscle flap advancement for sternal coverage.", "11.11": "Rectus abdominis muscle flap vascular anatomy.",
 "11.12": "(A,B) VRAM flap based on intercostal artery and supercharged to the contralateral IMA for sternal coverage.", "11.13": "Latissimus dorsi muscle flap vascular anatomy.",
 "11.14": "(A–D) Latissimus dorsi myocutaneous flap used to reconstruct a defect following resection of a chronic anterolateral chest wall wound.", "11.15": "Serratus anterior muscle flap vascular anatomy.",
 "11.16": "(A–C) Serratus anterior used to cover intrathoracic defect.", "11.17": "External oblique muscle flap vascular anatomy.", "11.18": "Omentum flap vascular anatomy.",
 "11.19": "Trans-diaphragmatic tunneling of omentum.", "11.20": "(A–C) Reconstruction of lateral chest wall wound with biologic mesh and omentum flap.", "11.21": "(A,B) Right-sided Poland syndrome treated with fat grafting from the left chest.",
 "12.1": "Extrinsic muscles of the back. The extrinsic muscles of the back include the two workhorse flaps in the region: the latissimus dorsi and trapezius muscle flaps.",
 "12.2": "Intrinsic muscles of the back. The intrinsic muscles of the back include the paraspinous (erector spinae) muscle group, which are often utilized for the deep layer of a multilayered closure of midline back wounds.",
 "12.3": "Muscles of the gluteal region. Due to its proximity to the lumbar region of the posterior trunk, gluteal flaps are often utilized for reconstruction of inferiorly located back wounds.",
 "12.4": "Regions of the posterior trunk. The four reconstructive regions of the posterior trunk are shown below. The regions each contain a preferred flap option, which can serve as a starting point to help to guide reconstructive efforts.",
 "12.5": "Classification of perforator flaps. Perforators can be classified into direct cutaneous (type A), septocutaneous (type B), and musculocutaneous (type C) branches.",
 "12.6": "Distribution of thoracic and lumbar perforators. The posterior trunk contains perforator “hot spots”, regions in which the likelihood of finding a perforator is high. The cluster of perforators decreases in density toward the periphery.",
 "12.7": "Thoracic and lumbar perforator densities.", "12.8": "Heat map of posterior trunk perforator density in the (A) thoracic and (B) lumbar regions of the posterior trunk.",
 "12.9": "Distance of thoracic and lumbar perforators from midline (left vs. right). The grand mean distance from midline of both left and right thoracic perforators is 14.11 cm (9.34 SD). The grand mean distance from midline of both left and right lumbar perforators is 9.59 cm (5.14 SD).",
 "12.10": "Perforasome theory. Each perforasome communicates with adjacent perforasomes via two main mechanisms: direct flow through linking vessels, which travel in the suprafascial plexus, and indirect flow through non-linking vessels that travel in the subdermal plexus.",
 "12.11": "Trapezius flap. The dissection plane and blood supply to the trapezius muscle flap. The deep and superficial branches of the transverse cervical artery are noted with red and the spinal accessory nerve is noted with yellow.",
 "12.12": "Trapezius flap variations. (A) Demonstrates a turnover trapezius muscle flap based off the posterior intercostal arteries. (B) Demonstrates a fasciocutaneous pedicled perforator flap based off the dorsal scapular artery.",
 "12.13": "Subscapular system. The subscapular system is the origin of the axial blood supply for many flaps within the upper thoracic and middle thoracic posterior trunk region.",
 "12.14": "Scapular and parascapular flaps. The scapular and parascapular flaps are based off the circumflex scapular artery. The scapular flap is oriented parallel to the scapular spine, while the parascapular flap is oriented perpendicular to it.",
 "12.15": "Latissimus dorsi flap variations. (A) Is a traditional latissimus dorsi flap based off the thoracodorsal artery, this can be used as a locoregional flap or a free flap. (B) Demonstrates a turnover latissimus dorsi muscle flap based off the posterior intercostal arteries.",
 "12.16": "Thoracodorsal artery perforator (TDAP) flap variations. The TDAP flap is based off perforators from either the transverse or vertical branch of the thoracodorsal artery.",
 "12.17": "Paraspinous muscle flap. A paraspinous muscle flap can be used for deep closure of the defect. Paraspinal perforators originate from the dorsal intercostal artery (DICA). The perforators split into the medial and lateral branch.",
 "12.18": "Paraspinous and latissimus dorsi muscle flaps. Case example of a midline posterior trunk defect and spinal hardware after lumbar arthrodesis reconstructed with paraspinous and latissimus dorsi muscle flaps.",
 "12.20": "Lumbar artery perforators (A) and flap design (B). The lumbar muscles and their relationship to the lumbar perforators are shown.",
 "12.21": "CT image of lumbar artery perforator. A preoperative computed tomographic angiogram (CTA) or magnetic resonance angiogram (MRA) can help to choose and localize the best perforator, which is then confirmed preoperatively with the Doppler.",
 "12.22": "Lumbar artery pedicled perforator. The defect was reconstructed with a lumbar artery pedicled perforator flap, designed as a propeller flap around the chosen perforator to allow for rotation of no more than 180°.",
 "12.23": "Superior gluteal artery perforator flap. (A) A sacral pressure ulcer on a paraplegic patient covered with a propeller flap design, based on a superior gluteal artery perforator.",
 "12.25": "Combined lumbar, gluteal, and thigh flaps. Lumbosacral squamous cell carcinoma resection and immediate reconstruction with bilateral lumbar pedicled perforator flaps with axes perpendicular to the midline, with a superior gluteal artery perforator (SGAP) flap.",
 "12.26": "Gluteal artery perforator flap. The superior gluteal artery perforator (SGAP) and inferior gluteal artery perforator (IGAP) flaps can be used as a locoregional adjunct for reconstruction of defects in the lumbar region of the posterior trunk.",
 "12.27": "Keystone flap. (A,B) A 10 × 8cm defect after melanoma excision on the back closed with a keystone multi-perforator flap. The flap was dissected in periphery and the fascia cut for added mobility.",
 "12.28": "Keystone flap. A large sarcoma of the back reconstructed with a large unilateral keystone multi-perforator flap.",
 "12.29": "Keystone flap. A chronic left chest seroma cavity in irradiated tissue; the posterolateral trunk was reconstructed with two keystone fasciocutaneous flaps.",
 "12.30": "Myelomeningocele. A 10 × 5 cm lumbosacral neural tube defect. (A) Neural elements are clearly visible within the defect. (B) The edges of the defect were resected down to healthy bleeding tissues. (C) The defect was then closed using a combination of bilateral keystone flaps.",
 "12.31": "Keystone flap variations. The four classification types are as follows: type I – direct skin closure; type II – direct skin closure +/− skin graft; type III – double keystone flap; and type IV – rotation advancement flap +/− skin graft.",
 "12.32": "Vertical rectus abdominis myocutaneous. The vertical rectus abdominis myocutaneous (VRAM) can be used to aid in closure of posterior trunk defects when locoregional options are insufficient or otherwise unavailable.",
 "12.33": "Omental flap. The omental flap can offer additional soft-tissue bulk for reconstruction of wounds in the posterior trunk. The illustration shows the avenue of intra-abdominal flap transposition (A) and deliverance of the flap to the posterior trunk for wound coverage (B,C).",
 "12.34": "Muscle and myocutaneous flap options for closure of midline wounds in the posterior trunk. Numbers 1 through 5 signify different levels of posterior trunk defects.",
}
for _n, _cap in _NC.items():
    _c = _n.split(".")[0]; _w = 500 if _n in ("10.1", "10.2", "10.18", "10.20", "12.1", "12.13", "12.15", "12.18", "12.25", "12.28", "12.29", "12.30", "12.34") else 450
    _k("N" + _n, "a", f"Neligan V4 Figure {_n}. {_cap}", f"Neligan_V4_chV4-{_c}_fig{_n}.png", _w)
# figures already in the collection, referenced by name
_k("R910", "a", "Review of PRS Figure 9.10. (A) A 17-year-old female patient with Poland syndrome. (B) Custom silicone chest wall implant made from moulage. (C) Chest wall implant placed through inframammary incision. (D) Breast implant placed in front of chest wall implant at separate stage.", "ReviewPRS_ch009_fig9.10.png", 450, [TR9])
_k("OT9", "a", "Operative Techniques Figure 9. Examples of chest wall abnormalities.", "OpTech_chP4-02_fig9.png", 400, [TOT402])

_ES = ["N12.2", "J631", "N10.9", "N12.17", "N12.1"]          # erector spinae anatomy
A = {
 # erector spinae and paraspinous anatomy
 "wHKpcjnW2+": _ES, "9HAB0T3m0": _ES, "IowM`W~b|U": _ES, "ODv?h*ptSf": _ES, "sBdpj%</zU": _ES, "l;xkgJ/nv5": _ES, "q6-whA[l3=": _ES, "k].dhRy$+3": _ES,
 "rb4KBBW~]?": _ES, "jVmQJm_U%[": _ES,
 "i5u1eEz+|_": ["N12.17", "N12.2", "GT3", "N10.2", "J631"], "EU118?Z4:)": ["N12.17", "N12.2", "N10.9", "N10.2"], "p9X,Jpf)-w": ["GT3", "JT631", "N12.17", "N12.2"],
 # thoracic skeleton and respiration
 "Ux0u6Pv0kO": ["J611", "N10.20", "M1"], "MPXzbHyJfl": ["J612", "N10.5"], "FOLNY2hXdy": ["J612", "N10.5", "M1"],
 # skeletal reconstruction
 "AAIqbQL+9q": ["J611", "N10.20", "N11.3", "GT1"], "soFRR+Uwld": ["J611", "N10.20"], "Pm3I7Q6ViB": ["N10.20", "J611", "N10.1"], "3s2GBZS/Jm": ["N11.4", "J611"],
 "T1fnVKV+SE": ["J611", "N10.20"], "cHN+asfkND": ["GT1", "N11.8", "N11.7", "N11.3", "N11.20"], "uWF9y8OVns": ["GT1", "N11.8"], "NJ1Jxh3UZf": ["GT1", "N11.8"],
 "6CYEGqMeU5": ["GT1", "N11.8"], "UMVe+XV1oD": ["GT1", "N11.7", "N11.3", "N11.20"],
 # soft tissue coverage and irradiated chest wall
 "fvgg1MwHfG": ["G2", "GT2", "N11.4"], "9gPNLEc81w": ["N11.4", "G2"],
 # locoregional flaps for the chest
 "XvPgJNFu5C": ["N11.15", "N11.16", "GT2", "JT612", "M2", "N10.6"], "CatsLktxga": ["N11.17", "GT2"],
 "l2pWLw+lX9": ["N11.18", "M2", "GT2", "JT612", "N11.19", "N11.20"], "zePx/ulVgN": ["N11.18", "N11.19", "N11.20", "GT2"],
 "J90gpnwPCl": ["N11.13", "G6", "G2", "N11.14", "N12.15", "M2", "GT2", "JT612", "N10.6"],
 # sternal wounds
 "bW1J4aYGYv": ["J613", "JT611"], "PNWyTttVGn": ["J613"], "gqfLmhC4pi": ["J613"], "ZZ61XAlil8": ["J613"], "GoGavp0Qz+": ["J613"],
 "DE5HHvZIFw": ["N11.6", "J613", "N11.5"], "pMdHIvZq3j": ["J614", "N11.5", "N11.6", "J613"], "nZJDq9lNjz": ["G3", "N11.10"],
 "o4tvfP/Mjh": ["N11.9", "G3", "N11.10", "N10.3", "N10.4", "GT2", "JT612", "M2"], "0PXGet2vni": ["N11.9", "N10.4", "GT2", "JT612", "N10.3"],
 "56T/oIlWj1": ["G3", "N11.10", "N11.9"], "/A2DvMWFrB": ["N11.11", "N11.9", "N11.12", "N12.32"], "lIn2nzItos": ["N11.11", "N11.12", "N11.7", "N12.32"],
 # posterior trunk
 "nAVad4cdgr": ["N12.1", "N10.7", "N10.1"], "T3s5jodcoM": ["G5", "N12.11", "N12.12", "GT3", "JT631", "N12.4", "N12.34"], "jD37w1rtsK": ["N12.11", "N12.12", "GT3", "JT631"],
 "XnaKBaT0Kf": ["J632", "N12.17", "N12.18", "N12.34", "N12.4", "GT3", "JT631"], "fnBgYn7hEY": ["N12.17", "J632", "N12.18"],
 "9uYdiODXT/": ["N12.15", "N12.9", "N12.6", "N12.7", "N12.8", "GT3"], "R3/iu0KFCo": ["N12.33", "GT3", "JT631"],
 "zDSYU18NId": ["G7", "N12.26", "N12.3", "N10.19", "J633", "N12.25", "N12.4", "N12.34", "GT3", "JT631"], "uTqBo0ehc3": ["J634", "G7"],
 "D3xoNwoint": ["N12.17", "J632"], "1ZV1MmIsgi": ["J632", "G7"],
 # myelomeningocele
 "igzCY2ttbJ": ["N12.30"], "NnLNL0/r3d": ["N12.30"], "kt3Y4rKOb5": ["N12.30"],
 # Poland syndrome and pectus
 "umJDMy2BYJ": ["G734", "N11.21"], "+D5y1c3nyl": ["G734", "N11.21"], "NzIXFWJguY": ["G734", "N11.21"], "LzWaV1EnqB": ["G734", "N11.21"],
 "A9koH00pbZ": [], "KrFkj6sBKm": ["OT9"], "jGTk/C2pkh": ["OT9", "R910"],
 # notes of other chapters updated in the Oct 4 plan
 "d6?n<yX*9t": ["N11.9", "GT2", "JT612"], "H/uOIY+0g0": ["N12.11", "N12.12", "GT3"], "kTD1rRtU/Y": ["N11.11", "GT2"], "IBPOxbtv7R": ["G7", "N12.31", "N12.27", "N12.28", "N12.29", "GT3", "JT631"],
 # notes of other chapters carrying a scope figure (anatomy outside the chest and back)
 "SEwKgHbx7T": ["N10.8", "N12.14", "N10.6", "N12.13"], "RAJiC8mPxz": ["N12.16", "N12.13"], "bh[;ymO9G>": ["N10.6"],
 "srR7zfNBiO": ["N10.11", "N10.10"], "PF7O(R!d1j": ["N10.14", "N10.10"], "Famyuolk7P": ["N10.14"],
 "OxWf+0qlem": ["N10.12"], "+wHwTmLzgg": ["N10.12"], "r2yYQuKNGO": ["N10.12"], "+vED8iu4gJ": ["N10.13"],
 "j{d/]]cx|k": ["N10.15"], "NPo+TlvVqL": ["N10.16"], "Cv@WU:K+:H": ["N10.16"], "CW.wYC?%ID": ["N10.17"], "EMS~@zi%pb": ["N10.17"], "80S9wgr8bM": ["N10.17"],
 "Mibk+iMMFX": ["N10.18"], "4+icGfYvr7": ["N10.19", "N12.23"], "ToLTYSHSCf": ["N12.26", "N12.23", "J633"],
 "vu3b$qPH-*": ["N10.2"], "UKNPnbhePc": ["N10.2"], "pc8Y5M/uNl": ["N10.2"],
 "osR1lxZ?pY": ["N12.5"], "IL.z/PR4MB": ["N12.5"], "K3$@xa)UA&": ["N12.5"], "yo=M+0*V)J": ["N12.5"],
 "B6uqvrT7vb": ["N12.10"], "DUVB9zcsQR": ["N12.10"], "LwNNIAzCrI": ["N12.10"],
 "i8t41HlqxN": ["N12.20", "N12.21", "N12.22"], "ZK32tny3v+": ["N12.20", "N12.21"], "bur2NB9Pop": ["N12.20"],
 "h8QgEcIEce": ["N12.31", "N12.27"], "Pl/WTrrxiz": ["N12.31"], "f/F+HGwxjS": ["N12.27", "N12.31"], "7lZtRUJZoW": ["N12.27", "N12.31"], "qMqazD2b7d": ["N12.27"], "ebe8uiHYor": ["N12.27"],
}
FIGSCOPE = ["grabb 108", "janis 61", "janis 63", "michigan 49", "neligan V4-10", "neligan V4-11", "neligan V4-12"]
FIGSKIP = {
 "neligan5_4:V4-11:11.1": "Eloesser flap for empyema drainage; no card in the collection covers the Eloesser flap or empyema (a card gap, not placed)",
 "neligan5_4:V4-11:11.2": "latissimus flap reinforcing a bronchial stump closure; no card in the collection covers bronchopleural fistula or bronchial stump coverage (a card gap, not placed)",
 "neligan5_4:V4-12:12.19": "intercostal artery perforator flap variations (DICAP, DLICAP, LICAP, AICAP); no card in the collection covers intercostal artery perforator flaps (a card gap, not placed)",
 "neligan5_4:V4-12:12.24": "single postoperative back photograph after a lumbar artery perforator propeller flap; a result, no finding, sign, marking or step",
}
TBLSKIP = {
 "neligan5_4:V4-12:tbl12.1": "per-cadaver counts and distances of thoracic perforators from C7 and the midline in a five-cadaver study (a study series); the grand mean is carried in the Figure 12.9 caption",
 "neligan5_4:V4-12:tbl12.2": "per-cadaver counts and distances of lumbar perforators in the same five-cadaver study (a study series); the grand mean is carried in the Figure 12.9 caption",
}
NOTES = NOTES + [
 "FIGURE RERUN 2026-10-31 (U.9). Scope with Kim: the full proposed scope (figures/chapter_scopes.json entry 108). Pass 1: Grabb 108, Janis 61 and 63, Michigan 49, Neligan V4-10, V4-11, V4-12. No Text or Extra change.",
 "Grabb Table 108.3 prints the lumbar artery perforator flap's vascular supply as 'Thoracodorsal perforators' and the gluteal flap's as 'Superior and deep inferior gluteal vessels'; typed as printed. Janis Table 63.1 gives 'Lumbar perforator' for the lumbar artery perforator flap.",
 "Neligan V4-10 is a whole-trunk anatomy chapter: its abdominal wall, groin, perineum and buttock figures (10.10 to 10.19) are placed on the matching notes of the abdominal wall, breast, thigh, perineal and pressure-injury chapters.",
 "Figures already in the collection placed by name: Grabb 73.4 (Poland), Review of PRS 9.10 (custom silicone chest wall implant), Operative Techniques P4-02 Figure 9 (chest wall abnormalities). No scope book has a figure of pectus repair.",
 "Card gaps logged for a future update run: Eloesser flap, bronchial stump reinforcement, intercostal artery perforator flaps.",
]
# pass 2 (Flaps, Review of PRS, PRS Essentials, Operative Techniques) is read from ch108_r2.py when it exists
_P2 = os.path.join(upd.PLANS, "ch108_r2.py")
if os.path.exists(_P2): exec(open(_P2).read())
figrun.apply(108, NEW, UPD, K, A, strict=True)
# the user's copy (Oct 26) carries the tag 'leech' on 9HAB0T3m0, which the working collection lacks; keep it so the import does not drop it
UPD.setdefault("9HAB0T3m0", {}); UPD["9HAB0T3m0"]["tags_add"] = list(dict.fromkeys(UPD["9HAB0T3m0"].get("tags_add", []) + ["leech"]))
TBLSCOPE = FIGSCOPE
