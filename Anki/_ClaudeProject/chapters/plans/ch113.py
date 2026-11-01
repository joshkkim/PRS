# Chapter 113 - Pressure Injury Management and Reconstruction (Grabb 9e ch 113). FIGURE RERUN, Card Instructions v15 section U.9, 2026-10-25.
# Figures and tables only: no new cards, no Text or Extra change, nothing removed.
# Kim's decisions 2026-10-25: finish the in-progress chapters before new ones; this run is ch 113 at full proposed scope.
# The user's collection copy (2026-10-23) is current; the 98 ch 113 notes are identical in the copy and the working collection (checked 2026-10-25).
# History: the 2026-10-04 pressure-injury update run was built in the ch112 slot and is archived in _archive_ch112_pressure_injury/;
# figures/chapter_scopes.json pointed ch 113 at plan 112 (the lymphedema plan) until this run. This plan is the first ch113 plan.
import sys, os, json
sys.path.insert(0, os.path.expanduser("~/mnt/Anki/_ClaudeProject/scripts")); sys.path.insert(0, os.path.dirname(__file__))
import upd, figrun
SOURCES = ["2026-10-25 figure rerun: figures and tables read from the pages of Grabb 113, Janis 66, Michigan 50, Neligan V4 ch 16, PRS Essentials 14 (no figures or tables), "
           "Operative Techniques P5-29, P5-30, P5-31, P8-28, P8-29, Netter plates 334, 484, 485, 492, 493, 494"]
NEW = []
UPD = {}
TJ = upd.tag("janis", 66); TM = upd.tag("michigan", 50)
_OT = "!!PSU::Resources::Operative.Technique::Volume.III::"
OT29 = _OT + "Part.05::(029)_Gluteal_Flaps_for_Sacral_Pressure_Injuries"; OT30 = _OT + "Part.05::(030)_Posterior_Thigh_and_Hamstring_Flaps_for_Ischial_Ulcers"
OT31 = _OT + "Part.05::(031)_Tensor_Fascia_Lata_Flaps_for_Trochanteric_Ulcers"; OT828 = _OT + "Part.08::(028)_Pressure_Injuries_Sacral_and_Pelvic_Region"
OT829 = _OT + "Part.08::(029)_Pressure_Injuries"

K = {}
def _fig(cap, file, w=450): return f'{cap}<br><img src="{file}" style="width: {w}px;">'
def _k(key, col, cap, file, w=450, tags=(), ident=None): K[key] = (col, _fig(cap, file, w), ident or file, list(tags))
# ---- Grabb 113 (Figures 113.1, 113.2, 113.4, 113.5 sit on the hand-written notes under pasted file names: identity is the caption)
_k("G1", "g", "Figure 113.1. Common pressure points when seated (A), supine (B), and prone (C).", "GrabbSmith9_ch113_fig113.1.png", 400, ident="Figure 113.1.")
_k("G3", "g", "Figure 113.3. Algorithm for determining if a patient is a reconstructive candidate.", "GrabbSmith9_ch113_fig113.3.png", 450)
_k("G4", "g", "Figure 113.4. Considerations using musculocutaneous versus fasciocutaneous flaps.", "GrabbSmith9_ch113_fig113.4.png", 450, ident="Figure 113.4.")
_k("G6", "g", "Figure 113.6. Flap options for pressure injury reconstruction. A. V-Y biceps femoris musculocutaneous advancement flap design for ischial pressure injury. B. Reconstructed ischial pressure injury with V-Y biceps femoris flap. C. Bilateral V-Y gluteal myocutaneous flaps extend from the edges of the sacral pressure injury at the sacrum medially and include the entire gluteal region. D. Closure is performed in a V-to-Y fashion.", "GrabbSmith9_ch113_fig113.6.png", 500)
# ---- Janis 66
_k("J1", "j", "Figure 66.1. Pressure-distribution maps (in mm Hg) of a male figure. A, Supine. B, Prone. C, Sitting with feet hanging freely. D, Sitting with feet supported.", "Janis_ch066_fig66.1.png", 450, [TJ])
_k("J2", "j", "Figure 66.2. National Pressure Ulcer Advisory Panel stages. A, Stage I. B, Stage II. C, Stage III. D, Stage IV. E, Unstageable. F, Suspected deep tissue injury.", "Janis_ch066_fig66.2.png", 450, [TJ])
_k("J3", "j", "Figure 66.3. Simple algorithm for wound care in full-thickness, noninfected, chronic wounds.", "Janis_ch066_fig66.3.png", 400, [TJ])
# ---- Michigan 50
_k("M1", "m", "Figure 50-1. Surface projection and palpable features of pelvis and femur which are common locations of pressure ulcers.", "Michigan_ch050_fig50.1.png", 450, [TM])
_k("M2", "m", "Figure 50-2. The International National Pressure Ulcer Advisory Panel Pressure Ulcer Stages/Categories.", "Michigan_ch050_fig50.2.png", 450, [TM])
_k("M3", "m", "Figure 50-3. Flaps for closure of sacral wounds. A: Transposition cutaneous flap. B: Rotation cutaneous flap. C: Gluteus maximus muscle flap. D: Double cutaneous rotation flap. E: Rotation musculocutaneous flap.", "Michigan_ch050_fig50.3.png", 450, [TM])
_k("M4", "m", "Figure 50-4. Flaps for closure of ischial pressure sores. A: Medially-based thigh flap. B: Gluteus maximus muscle flap. C: V-Y hamstring advancement flap. D: Gluteal island thigh flap. E: Gluteus maximus musculocutaneous flap. F: Tensor fascia lata musculocutaneous flap. G: Gracilis musculocutaneous flap.", "Michigan_ch050_fig50.4.png", 450, [TM])
# ---- Neligan V4 ch 16 (captions shortened by cutting)
_N = {1: ("Pressure in various components of the tissue microcirculation (diameter in μm).", 400),
      2: ("Distribution of pressure in a healthy adult male while (A) supine, (B) prone, (C) sitting with feet hanging freely, and (D) sitting with feet supported. Values expressed in mmHg.", 400),
      3: ("Pressure, shear, and friction are related but distinct forces which contribute to pressure sore development.", 400),
      4: ("The National Pressure Ulcer Advisory Panel staging system. (A,E) Stage I: Intact skin with nonblanchable redness of a localized area usually over a bony prominence. (B,F) Stage II: Partial-thickness loss of dermis presenting as a shallow open ulcer with a red pink wound bed, without slough. (C,G) Stage III: Full-thickness tissue loss. (D,H) Stage IV: Full-thickness tissue loss with exposed bone, tendon, or muscle.", 450),
      5: ("(A–D) Bone scan, computed tomography, and magnetic resonance imaging of severe sacral osteomyelitis.", 450),
      6: ("(A) The Jamshidi bone biopsy needle, cannula, and screw-on cap. (B) With the stylet locked in place, the cannula is advanced through the soft tissue until bone is reached. (C) The stylet is removed, and the bone cortex is penetrated with the cannula. (D) The probe is then inserted retrograde into the tip of the cannula to expel the specimen through the base.", 400),
      7: ("(A) Constant low-pressure surfaces seek to distribute pressure statically, while (B) alternating-pressure surfaces vary applied pressure over time.", 400),
      8: ("Low air loss mattress concept.", 350), 9: ("Fluidized bed.", 350),
      10: ("Hammocking effect of wheelchair sling seat producing pelvic obliquity. Paraplegics lack innervation of the lower trunk muscles and sit on their coccyx, with exaggerated posterior pelvic tilt.", 350),
      11: ("Compressive force exerted on tissue by bone in an individual lying or sitting on (left) a hard surface; (center) an effective pressure-reducing device; and (right) an ineffective pressure-reducing device that “bottoms out”.", 400),
      12: ("Depiction of excision of bursa and chronic scar tissue.", 400), 13: ("(A–F) Right gluteal musculocutaneous flap.", 450),
      14: ("(A–E) Right posterior hamstring musculocutaneous V–Y advancement flap.", 450), 15: ("(A–D) Left tensor fasciae latae flap with backgrafting.", 450),
      16: ("(A–D) Girdlestone arthroplasty.", 450), 17: ("Seat mapping.", 400), 18: ("(A–E) Readvanced right gluteal flap for recurrent sacral pressure sore.", 450),
      19: ("(A–E) Hemicorporectomy with right subtotal thigh flap.", 450)}
for _n, (_c, _w) in _N.items(): _k(f"N{_n}", "a", f"Neligan V4 Figure 16.{_n}. {_c}", f"Neligan_V4_chV4-16_fig16.{_n}.png", _w)
# ---- Operative Techniques (captions cut at the last full sentence where the PDF continues on the next page)
_O = {("P5-29", "1"): ("Figure 1", "Sacral anatomy.", 400, OT29), ("P5-29", "2"): ("Figure 2", "Pressure injury staging.", 450, OT29),
      ("P5-29", "T1"): ("Tech Fig 1", "A. Sacral pressure injury prior to debridement. B. Wound following debridement. A right-sided gluteal rotation flap has been marked. C,D. Design of the gluteal rotation flap. E. A fasciocutaneous rotation flap based on the perforators of the inferior gluteal artery has been raised. F. The flap has been inset with absorbable suture. Note the back-cut or Burow triangle.", 450, OT29),
      ("P5-29", "T2"): ("Tech Fig 2", "A. A sacral wound has been debrided, and bilateral myocutaneous V-Y flaps have been designed. B. The flaps easily advance to the midline, filling the defect.", 450, OT29),
      ("P5-29", "T3"): ("Tech Fig 3", "A. This ambulatory patient suffered a pressure injury during hospitalization for an acute injury. She developed a chronic wound and osteomyelitis. A fasciocutaneous flap based on the inferior gluteal artery perforators is planned. B. Following debridement, the wound is much larger than anticipated. Therefore, bilateral flaps were designed. The area of bone that will undergo ostectomy is outlined in methylene blue.", 450, OT29),
      ("P5-30", "1"): ("Figure 1", "Key posterior thigh anatomy.", 400, OT30), ("P5-30", "2"): ("Figure 2", "The cruciate anastomosis.", 450, OT30),
      ("P5-30", "T1"): ("Tech Fig 1", "A. Stage III ischial pressure ulcer with undermining present. B. Ulcer opening with undermining and tunneling present. C. Infiltration of wetting solution containing epinephrine, “tumescent technique.” D. Methylene blue is applied to the tunneling ulcer to identify all tissue to be excised.", 450, OT30),
      ("P5-30", "T2"): ("Tech Fig 2", "A. Clean ischial wound, all ulcer tissue excised. Posterior thigh/hamstring V-Y flap outlined. B. The profunda femoris perforating vessels are encountered lateral to the sciatic nerve, approximately 10 cm inferior to the ischial tuberosity. C. The flap is rotated into the defect, and the donor site is closed in a V-Y fashion.", 450, OT30),
      ("P5-30", "T3"): ("Tech Fig 3", "The entire posterior thigh can be raised as a fasciocutaneous unit, the gluteal thigh flap.", 350, OT30),
      ("P5-30", "T4"): ("Tech Fig 4", "A. Hamstring complex is divided and the flap is freed to advance proximally. B. V-Y hamstring flap elevated laterally and medially following muscle division. C. The donor site is closed in a V-Y fashion, supporting the advanced skin island.", 450, OT30),
      ("P5-31", "1"): ("Figure 1", "Lateral leg anatomy.", 350, OT31),
      ("P5-31", "T1"): ("Tech Fig 1", "A. Left trochanteric ulcer prior to debridement. This ambulatory patient developed a pressure ulcer while recovering from a major surgery. B. Ulcer following debridement and ostectomy.", 400, OT31),
      ("P5-31", "T2"): ("Tech Fig 2", "TFL anatomical markings and flap design.", 450, OT31),
      ("P5-31", "T3"): ("Tech Fig 3", "A. TFL flap dissection completed in the subfascial plane. B. Flap inset. Two drains were used. Donor site is closed primarily.", 450, OT31),
      ("P8-28", "T2"): ("Tech Fig 2", "A. Ischial defect following debridement with gluteal rotation flap design outlined. B. Gluteal skin and muscle are incised and the flap elevated until it can be mobilized into the defect. C. Flap should be closed in layers over suction drains.", 450, OT828),
      ("P8-28", "T3"): ("Tech Fig 3", "A. Bilateral V-Y gluteal myocutaneous flaps extend from the edges of the sacral pressure injury at the sacrum medially and include the entire gluteal region. B. Closure is performed in a V-to-Y fashion.", 400, OT828),
      ("P8-29", "T1"): ("Tech Fig 1", "Debridement.", 450, OT829),
      ("P8-29", "T2"): ("Tech Fig 2", "Sacral and trochanteric pressure injuries. A. Design of the left superior gluteal perforator fasciocutaneous rotation flap. B. Flap elevated. Arrow points to perforator. C. Design of the right inferior gluteal myocutaneous flap. D. Sacral and right trochanteric pressure injuries closed. Arrows demonstrate direction of skin rotation.", 450, OT829),
      ("P8-29", "T3"): ("Tech Fig 3", "Bilateral ischial pressure injuries. A. Left side recurrent, note design of previous posterior thigh flap. B. After debridement. C. Design of right ischial closure with inferior gluteal myocutaneous flap with the skin designed to be moved as a V-Y and muscle extension to be folded under to fill dead space.", 450, OT829),
      ("P8-29", "T4"): ("Tech Fig 4", "Pressure injury of left medial heel. A. Initial eschar. B. After debridement. C. Design of medial inferior malleolar perforator flap. D. Elevation of flap (arrow points to perforator). E. Flap transposed and donor site closed with a skin graft. F. Stable closure demonstrated 6 months later.", 400, OT829),
      ("P8-29", "T5"): ("Tech Fig 5", "A. Right lateral malleolus and heel pressure injuries. B. After debridement C. Five weeks after wound care and nutritional repletion wound closed with a skin graft. D. Six months stable coverage of malleolus. Heel closed by secondary intention.", 400, OT829),
      ("P8-29", "T6"): ("Tech Fig 6", "A. Left elbow pressure sore.", 400, OT829)}
for (_ch, _f), (_lab, _c, _w, _tg) in _O.items(): _k(f"O{_ch}_{_f}", "a", f"Operative Techniques {_lab}. {_c}", f"OpTech_ch{_ch}_fig{_f}.png", _w, [_tg])
# ---- Netter (485 and 492 belong to the ch 110 scope; placed here as figures outside the scope)
for _n, _t in {334: "Bony Framework of Pelvis", 484: "Muscles of Hip and Thigh: Lateral View", 485: "Muscles of Hip and Thigh: Posterior Views",
               492: "Arteries and Nerves of Thigh: Posterior View", 493: "Nerves of Hip and Buttock", 494: "Hip Bursae: Posterior and Anterolateral Views"}.items():
    _k(f"P{_n}", "n", f"Netter Plate {_n}. {_t}.", f"Netter_plate{_n}.png", 500)
# ---- tables (recreated from the page images and checked cell by cell, ch113_mk_tables.py)
_TB = json.load(open(os.path.join(os.path.dirname(__file__), "ch113_tables.json")))
for _key, (_col, _html, _ident) in _TB.items():
    K[{"G113_1": "GT1", "G113_2": "GT2", "G113_3": "GT3", "G113_4": "GT4"}.get(_key, _key)] = (_col, _html, _ident, [])

_STAGE = ["J2", "N4", "M2", "OP5-29_2", "NT1"]
_SAC = ["OP5-29_T1", "M3", "N13", "OP5-29_T2", "OP8-28_T3", "G6", "OP8-29_T2", "NT4", "OP5-29_1", "P493"]
_ISC = ["OP5-30_T2", "M4", "N14", "G6", "OP5-30_1", "OP5-30_T3", "OP5-30_T4", "OP8-28_T2", "OP8-29_T3", "NT5", "P485", "P492"]
_TRO = ["OP5-31_T2", "N15", "OP5-31_1", "OP5-31_T1", "OP5-31_T3", "NT6", "P484"]
_DEB = ["N12", "OP5-30_T1", "OP8-29_T1", "P494"]
ASSIGN = {
 # definition, etiology, physiology
 "DX|:#eOn@(": ["N3", "J1", "N2", "M1", "OP8-29_T4", "OP8-29_T5", "OP8-29_T6"],
 "olAZMo0]nM": _STAGE, "BRe>?~e<)O": ["N1", "J1", "N2", "N11"], "F)oOV[5L;9": [], "vNw^$Pf!Y": ["J2", "N4", "NT1"],
 "Da*ZonBVs]": [], "kH)#*V.FdT": ["GT2"], "wK0Se(E&t5": ["N1"], "F0NC}Na_e7": ["N1", "N11"], "K-sDPTN|v@": ["N11"], "lf0<ubU/Jx": ["N11"],
 "G_id^-t-h*": [], "e1C}R|gL%?": [],
 "dnN1+Qctu5": ["N10", "M1"], "+tT9OzmsYD": ["NT2", "N3"], "s5a7Y+VGvG": ["N3"], "rTBzFREu8A": ["N1", "J1", "N2", "N11"],
 "q2Kscv4YNy": ["N7", "N8", "N9", "N11"],
 # staging
 "CO)4!bdr}": ["J2", "N4", "NT1", "G3"], "s#g;B;2@Y9": ["G3", "J2", "N4", "NT1"],
 "flmTQ;G3xE": _STAGE, "q[{[ubaim{": _STAGE, "Gx7qcyM&$b": _STAGE, "m*2?=|b]z}": _STAGE, "G9FzL|^q-;": ["J2", "N4", "NT1"], "w/q;[.{mEx": ["J2"], "JH$vo}:^iZ": [],
 # optimization, nutrition, medical
 "teH]LNIub<": ["GT2", "G3"], "m]U$=dX0z7": [], "GdH}<yO.78": [], "ooVrsCpC%N": [], "C%^&pv_59v": [], "E<fLVMbGt$": [],
 "35eNKQPTf6": ["G3", "GT2"], "vsrmbPYA+h": ["G3", "GT2"], "M8lGW8RI4Y": ["GT4", "G3", "GT2"], "6qLpZZMjn2": ["GT2", "G3"], "9RdA1Z14f9": ["GT2", "G3"],
 "rtZocovWQX": ["G1"], "rHjFXj78bJ": ["GT4", "G1"], "4t5ikS5ef9": ["G1"], "m1t9moBkh1": ["G1"], "7ZpwBgtRPj": ["G1"],
 # infection, osteomyelitis, debridement, wound care
 "O^~`WHVE`=": ["N5", "OP8-29_T1"], "JvO.7O_W3x": [], "K;;{(2C0S.": ["OP8-29_T1", "OP5-30_T1", "N12"], "K.|0d<Zw@A": ["OP8-29_T1", "OP5-30_T1", "N12"],
 "Oy0=uo~V4J": ["N6"], "G>PRK-t]~u": ["N5", "N6"], "csXA-PyDT%": ["N5", "N6"], "sA<Z?Ck,-B": ["GT4", "N5"], "C-Ok]cR)Ma": ["OP5-31_T1", "OP5-29_T3"],
 "qLetFW9o0f": ["GT2", "N5", "OP8-29_T1"], "FU0nQ+/tgi": ["GT3", "J3", "NT3"], "D-1rO#I$pM": [], "qd%s^-.~6}": [], "zr.)K6;hLh": _DEB,
 # operative principles
 "N*uPt)q0Yv": ["G3"], "M}@Cv~Eh!y": [], "eLwQG96X68": [], "wpGM(u%h=9": [], "fdhD.~f)E>": [], "m/68[a|j*u": ["NT4", "NT5", "NT6"],
 "t3@i)%]QPE": ["OP5-29_T3", "OP5-31_T1"], "eA^Ow::P)c": ["N18", "OP8-29_T3"], "QxWHkOh7D0": ["N18", "OP8-29_T3"], "KH/NwIvlaw": ["N16", "N19"],
 "8o+co+L0zf": ["N17", "N11"],
 # locations
 "zvC/$bmuv+": ["M1", "J1", "N2", "P334"], "f+c395j%ZO": ["J1", "N2", "M1", "P334"], "O`yN^UyNvP": ["J1", "N2", "N17", "N10", "M1"],
 "ejU^yJ8|@]": ["M1", "P494"],
 # sacral
 "jnMls&f2:Z": _SAC, "nEItUJnb2C": ["OP5-29_1", "P493", "OP5-29_T1", "OP8-29_T2", "M3"], "4+icGfYvr7": ["OP5-29_T3", "OP5-29_T1", "G4"],
 # ischial
 "s6GlLa}?z6": _ISC, "Q>HPUk4vf-": ["GT4", "M4"], "P{?9|[a[S6": ["GT4", "OP8-29_T3", "N14"],
 "HQ0eCm0Q9p": ["OP5-30_2", "OP5-30_1", "P492", "M4"], "BLLS0Wqmax": ["OP5-30_T3", "OP5-30_1", "OP5-30_2", "P492", "M4"],
 "anlyVS7GTj": ["OP5-30_1", "P485", "OP5-30_T4", "N14"], "K5j1vQiiyO": ["OP5-30_T4", "N14", "G6", "M4"], "YwGVW8xcIx": ["OP8-29_T3", "N18"],
 # trochanteric
 "EHsnQKeS8k": _TRO, "7FwBmcn+9O": ["OP5-31_T2", "N15", "OP5-31_1", "OP5-31_T3", "P484", "NT6"], "djD0uURlom": ["N15", "OP5-31_1", "P484"],
 "Tc9xt4meFe": ["OP5-31_T2", "N15", "OP5-31_T3"], "mJRCZX5mM4": ["P484", "N15"], "Snt4f6LBEa": ["OP5-31_T1"],
 # complications and outcomes
 "OZ)$Ugq$tF": ["GT4"], "hXeZ_A*dJk": ["GT4"], "uKhJpP-/k-": ["GT4"], "P@:~$PB`~7": [], "Yf43fVcW30": ["GT4", "G3"], "KLWiuA0n+s": ["GT4", "G3"],
 "edgP8tpgUp": ["GT4", "OP8-29_T3"], "8EwbHE3hgt": ["GT4", "N10"], "riT0yPoosG": ["GT4", "G3"],
}
figrun.apply(113, NEW, UPD, K, ASSIGN)

FIGSCOPE = ["grabb 113", "janis 66", "michigan 50", "neligan V4-16", "prs_essentials 14", "optech P5-29", "optech P5-30", "optech P5-31", "optech P8-28", "optech P8-29",
            "netter 334", "netter 484", "netter 493", "netter 494"]
TBLSCOPE = [s for s in FIGSCOPE if not s.startswith("netter")]
FIGSKIP = {
 "optech3:P5-29:3": "prone positioning on the operating table (padding and gel rolls), an operating-room set-up drawing with no sign, marking or step",
 "optech3:P5-31:2": "lateral decubitus positioning with padding, an operating-room set-up drawing with no sign, marking or step",
 "optech3:P8-28:T1": "the PDF prints the caption with an empty image box; the same drawing (V-Y biceps femoris flap design and closure) is Grabb Figure 113.6 A and B, placed on the ischial and V-Y cards",
}
TBLSKIP = {
 "optech3:P5-30:tbl1": "Posterior Thigh Flaps: the PDF renders the table clipped at the right page edge, so the dominant-pedicle column is cut off mid-word and the table cannot be reproduced cell for cell",
}
NOTES = [
 "Figure rerun of ch 113 at full scope in one pass. Every chapter note now ends with an image; Text, Extra and ankihub_id untouched.",
 "Scope map corrected: ch 113 had been mapped to plan 112 (the lymphedema plan), which is why the manifest listed it IN PROGRESS with the lymphedema chapters in its scope. It now has its own plan (ch113.py).",
 "Grabb Figures 113.1, 113.2, 113.4 and 113.5 and Tables 113.1 and 113.2 already sit on the 64 hand-written notes under pasted file names; those notes were matched by caption and not given a second copy.",
 "Operative Techniques P5-30 Table 1 (Posterior Thigh Flaps) is clipped at the page edge in the PDF; omitted. Check it in the print book if the dominant pedicle of each posterior thigh flap is wanted on the cards.",
 "Operative Techniques P8-28 Tech Fig 1 has a caption and no image in the PDF; the same drawing is Grabb Figure 113.6, placed.",
 "Review of PRS ch 12 Figure 12.16 (NPUAP staging) is a reprint of Neligan V4 Figure 16.4, which is placed here. Review of PRS ch 12 belongs to the ch 108 scope, so 12.16 was left for that run, which can record it as already shown by Neligan 16.4.",
 "Netter plates 485 and 492 belong to the ch 110 scope (not yet placed there); placed on the ischial and posterior thigh cards here as figures outside the scope.",
 "Discrepancy recorded, not changed: KLWiuA0n+s lists age under 45 as a dehiscence risk factor; Grabb Table 113.4 lists young age (under 45) under recurrence and reoperation, not under wound dehiscence and flap failure. Review in the next update run.",
 "No card covers the heel, the second most common pressure-sore location per Neligan, or the elbow; Operative Techniques P8-29 Tech Figs 4 to 6 (heel, malleolus, elbow) were placed on the definition card. Gap for the next update run.",
 "Five notes on spinal cord injury anesthesia and medical management (succinylcholine, autonomic dysreflexia, bladder distention, fecal soiling, anemia) have no figure showing their fact in any book in scope; they carry Grabb Figure 113.1 as the topic figure.",
]
