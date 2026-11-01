import sys, os; sys.path.insert(0, os.path.expanduser("~/mnt/Anki/_ClaudeProject/scripts")); import upd
SOURCES = ["Gap-check of the existing 79-note set against the nipple-areolar items in the ISE Breast reconstruction, Breast reduction and Breast augmentation decks (2010-2024)"]
I = " [ASPS in-service rationale]"
XT = {}
BR = "!!PSU::Board.Recall::Breast.Reconstruction"

NEW = [
dict(t="After nipple-sparing mastectomy, remaining nipple sensation comes mainly from the {{c1::anterior::anterior/lateral}} branch of the fourth intercostal nerve.",
     x="anterior branches run superficially in the subcutaneous tissue<br>lateral branches run deep in the pectoral fascia and through the parenchyma, so they are resected",
     a="The nipple-areola complex is physiologically innervated by the lateral and anterior branches of the third to fifth intercostal nerves. However, the anterior branches take a superficial course within the subcutaneous tissues of the medial breast while the lateral branches take a deep course within the pectoral fascia and reach the nipple via the breast parenchyma. Therefore, the lateral branches are most likely resected during mastectomy and contribute little to the postoperative innervation of the nipple-areola complex.<br>According to this, the anterior branch of the fourth intercostal nerve is most likely providing sensitivity to the nipple-areolar complex after nipple-sparing mastectomy."+I, tags=[BR]),
dict(t="The dominant blood supply of the nipple-areolar complex is the {{c1::internal thoracic}} artery.",
     x="dominant medial supply in 71.3% on preoperative MRI<br>a dual blood supply makes nipple necrosis less likely",
     a="Multiple cadaver studies have examined the blood supply to the nipple-areola complex (NAC). Most studies have found that the internal thoracic artery is the dominant blood supply, anastomosing with other arteries in the anterior fat. A study of women who underwent nipple-sparing mastectomy with preoperative MRI demonstrated that a dominant medial blood supply occurred 71.3% of the time. NAC necrosis was less likely to occur in patients with a dual blood supply to the breasts."+I, tags=[BR]),
dict(t="The ideal candidate for nipple-sparing mastectomy is a thin nonsmoker with {{c1::small, nonptotic}} breasts.",
     x="severe macromastia and ptosis: poor nipple vascularity and nipple malposition",
     a="Patient selection remains paramount to successful nipple preservation. Typically, thin, non-smoking patients with small, non-ptotic breasts are considered ideal candidates. Severe macromastia and ptosis may not only increase risk of poor nipple vascularity, but also contribute to nipple malposition."+I, tags=[BR]),
]
UPD = {
 "lR2luEaCUC": dict(add=dict(a="Single-pedicle nipple reconstructions, which include such techniques as the skate flap, star flap, C-V flap, and opposing tab flaps as well as other variations, create nipples from remaining mastectomy skin through adjacent tissue transfer. The flap derives its blood supply from the subdermal plexus. The flap design must avoid previous scars at the flap base and must integrate the subcutaneous fat at the base of the pedicle."+I), tags_add=[BR]),
}
CV = 'Figure 72.1. CV flap design and inset.<br><img src="GrabbSmith9_ch72_fig72.1.png" style="width: 450px;">'
for _g in ("pnDndfIe5A", "u8tkOBsC9V", "1HRK9bvpZy", "HI5MJ9ygS9"): UPD[_g] = dict(add=dict(g=CV))
DUP_OK = []
NOTES = [
 "Gap-check only: the chapter already had 79 notes and the nipple reconstruction items in the in-service decks were covered. Three nipple-areolar facts tested in the nipple-sparing mastectomy questions were missing and were added here.",
 "Oncologic exclusion criteria for nipple-sparing mastectomy were not carded: the in-service rationales themselves carry later corrections (tumor-to-nipple distance 2 cm, then 1 cm), and mHFGcA/ll0 already holds the traditional cutoff.",
 "Figures: Grabb figure 72.1 (CV flap markings and inset), already in the collection, was propagated to the four other cards that test CV flap geometry. Grabb ch 72 has no drawing of the skate, star, S or bell flap, so those cards remain without a figure.",
]

# ===================== FIGURE RERUN 2026-10-20 (Card Instructions v15, section U.9) =====================
# Figures only: no new cards, no Text or Extra change. Every figure was looked at on a contact sheet (work/s72a-f.jpg).
import figrun
SOURCES += ["Figure rerun: Grabb ch72 figures 72.1-72.7, Janis ch60 figures 60.1-60.14, Neligan V5 ch51 figures 51.1-51.4, Operative Techniques P4-29, P4-30 and P4-31 (all figures), Netter plates 188 and 189, single figure Janis ch49 (49.4)"]
_TJ60, _TJ49 = upd.tag("janis", 60), upd.tag("janis", 49)
def _fig(cap, file, w=450): return f'{cap}<br><img src="{file}" style="width: {w}px;">'
K = {}
def _k(key, col, cap, file, w=450, tags=()): K[key] = (col, _fig(cap, file, w), file, list(tags))
# ---- Grabb (col 9). 72.1-72.3, 72.5, 72.6 are already in the collection; 72.4 and 72.7 are new.
_k("G1", "g", "Figure 72.1. A. Preoperative markings for CV flap, note the superior scar with the CV flap vascular pedicle on the inferior aspect. B. Incisions created for the CV flap with contraction of the flaps and widening of the wound. C. Deep dermal closure of the lateral incisions. D. Lateral V arms wrapped to form the base of the nipple with the C flap creating the top of the nipple, final closure.", "GrabbSmith9_ch72_fig72.1.png")
_k("G2", "g", "Figure 72.2. A. Anterior view of CV flap nipple reconstruction after dressing removal with adequate early healing at 1 week. B. Lateral view with retained projection at 1 week postoperatively.", "GrabbSmith9_ch72_fig72.2.png")
_k("G3", "g", "Figure 72.3. A. Preoperative image of patient with left breast cancer prior to mastectomy and reconstruction. B. Postoperative image after mastectomy, immediate autologous reconstruction with deep inferior epigastric artery perforator flap, and CV flap nipple reconstruction. C. The same patient after 3D nipple and areolar tattoo.", "GrabbSmith9_ch72_fig72.3.png")
_k("G4", "g", "Figure 72.4. A. Postoperative image of patient with right breast deep inferior epigastric artery perforator flap reconstruction with S flap markings; this technique was beneficial because of the ideal position of the nipple positioned along the superior flap scar. B. Anterior view of post S flap nipple reconstruction. C. Inferior view displaying the postprocedure nipple projection. D. Anterior view of S flap nipple reconstruction after dressing removal with adequate early healing at 1 week.", "GrabbSmith9_ch072_fig72.4.png")
_k("G5", "g", "Figure 72.5. A. Anterior view, 3 months postoperatively following S flap nipple reconstruction. B. Lateral view, 3 months postoperatively showing loss of projection over time.", "GrabbSmith9_ch72_fig72.5.png")
_k("G6", "g", "Figure 72.6. A. Anterior view, right breast lumpectomy deformity after nipple-areolar complex (NAC) was excised with nipple-sharing reconstruction procedure from the left nipple with 3D NAC tattoo. B. Close view of nipple graft take and 3D tattoo shading.", "GrabbSmith9_ch72_fig72.6.png")
_k("G7", "g", "Figure 72.7. Bilateral deep inferior epigastric artery perforator flap reconstruction in a patient with left-sided CV flap nipple reconstruction and 3D tattoo and right-sided 3D tattoo only.", "GrabbSmith9_ch072_fig72.7.png")
# ---- Janis (col 10), captions cut before the "(From ...)" credit
_J = "Janis_ch060_fig60."
_k("J1", "j", "Figure 60.1. Positioning of the nipple-areola complex.", _J + "1.png", tags=[_TJ60])
_k("J2", "j", "Figure 60.2. Symmetry of the nipple-areola complex (NAC) with the contralateral breast.", _J + "2.png", tags=[_TJ60])
_k("J3", "j", "Figure 60.3. A–C, Skate flap with primary closure of donor site. D–F, With skin graft.", _J + "3.png", tags=[_TJ60])
_k("J4", "j", "Figure 60.4. Modified skate flap without areolar grafting. A and B, Modified C-V flaps. C, Vascularized flap base. D, De-epithelialized and resected. E, New areola.", _J + "4.png", tags=[_TJ60])
_k("J6", "j", "Figure 60.6. In a fishtail flap, the angle of the flaps may vary according to local conditions.", _J + "6.png", tags=[_TJ60])
_k("J7", "j", "Figure 60.7. Star flap.", _J + "7.png", tags=[_TJ60])
_k("J8", "j", "Figure 60.8. Bell flap.", _J + "8.png", tags=[_TJ60])
_k("J9", "j", "Figure 60.9. Modified double-opposing tab (MDOT) flap.", _J + "9.png", tags=[_TJ60])
_k("J10", "j", "Figure 60.10. S flap.", _J + "10.png", tags=[_TJ60])
_k("J11", "j", "Figure 60.11. Techniques in nipple sharing.", _J + "11.png", tags=[_TJ60])
_k("J12", "j", "Figure 60.12. Areolar reconstruction.", _J + "12.png", tags=[_TJ60])
_k("J13", "j", "Figure 60.13. Three-dimensional tattooing of the areola.", _J + "13.png", 300, tags=[_TJ60])
_k("J14", "j", "Figure 60.14. The steps for correction of inverted nipple.", _J + "14.png", 300, tags=[_TJ60])
_k("J494", "j", "Figure 49.4. Innervation in the breast.", "Janis_ch049_fig49.4.png", tags=[_TJ49])
# ---- Neligan V5 ch51 (col 12)
_N = "Neligan_V5_chV5-51_fig51."
_k("N1", "a", "Neligan V5 Figure 51.1. Advances in tattooing techniques have demonstrated remarkably natural results with non-surgical 3D tattooing with a pigmented areola and the illusion of nipple projection.", _N + "1.png")
_k("N2", "a", "Neligan V5 Figure 51.2. The skate flap (Hartrampf design). (A) Skin markings for flap design with wide base superior to the inner circle. The inner circle resides within the central cone with wings as the lateral extensions. (B) Lateral wing elevation with a small thickness of the dermis toward the central cone. (C) Elevation of the central cone at a depth of 4–7 mm (depending on nipple size) based on a superior pedicle. (D) The elevated lateral wings and central cone resemble the “skate” fish with closure of the central cone donor site. (E) The lateral wings are wrapped around the central cone of adipose tissue. (F) Flap closure often requires a skin graft over the inferior donor site.", _N + "2.png", 500)
_k("N3", "a", "Neligan V5 Figure 51.3. The modified star or C-V flap is a derivative of the skate flap that allows for primary closure of the donor site. (A) Skin markings for flap design. (B) The lateral and central flaps are elevated to a depth of 1 mm into the adipose tissue layer. (C) A central core of fat 5-mm thick is elevated at the central base of the flap. (D) The lateral wings are wrapped around the central core and inset into the skin. (E) The cap of the central flap is brought over the top of the overlapped lateral wings. The donor sites can be closed primarily.", _N + "3.png", 500)
_k("N4", "a", "Neligan V5 Figure 51.4. The fishtail flap is a derivative of the skate flap that allows for primary closure, but unlike the modified star or C-V flap, it does not require a cap to cover the top of the nipple. (A) Skin markings for flap design with the lateral wings approximately 120° apart. (B) The lateral wings are elevated with 1–2 mm of adipose tissue on the deep surface. (C) Lateral wings are raised toward the central core with 3–5 mm of adipose tissue raised at the central core. (D) Lateral flaps are then wrapped around each other by stacking one upon the other to cover the central core.", _N + "4.png", 500)
# ---- Operative Techniques P4-29 (skate), P4-30 (C-V), P4-31 (star, keyhole, augmentation) (col 12)
_k("O1", "a", "Operative Techniques Figure 1. A. Skate fish. B. Skate flap centered on breast mound. D represents the diameter of nipple and pedicle of nipple; H represents the desired height of the nipple. The length of the flap wings measures at least 3D, and the height of wings measures 2H.", "OpTech_chP4-29_fig1.png")
_k("O2", "a", "Operative Techniques Figure 2. A. Traditional landmarks for nipple position. Sternal notch to nipple distance of 19 to 21 cm. Distance from midline to nipple measuring 9 to 11 cm. Distance from nipple to inframammary fold measuring 7 to 8 cm. B. Ideal nipple position in asymmetric breasts. Maintain ratios of nipple in relation to the medial breast border, lateral breast border, inframammary fold, and superior breast extent.", "OpTech_chP4-29_fig2.png", 500)
_k("O3", "a", "Operative Techniques Tech Fig 1. A. Preoperative use of ECG leads to confirm desired nipple-areolar position. B. Design of Cordeiro modification of the skate flap. Nipple position is marked with 1-cm diameter circle at the appropriate point. D represents the diameter of the areola, and the areolar is marked using a cookie cutter template of appropriate size (38, 42, or 48 mm) based on contralateral side. C,D. Position of nipple-areolar complex in relation to mastectomy scar. (C) Cranial scar position resulting in superiorly based skate flap. (D) Caudal scar position resulting in inferiorly based skate flap.", "OpTech_chP4-29_figT1.png", 500)
_k("O4", "a", "Operative Techniques Tech Fig 2. Intraoperative steps of skate flap elevation. A. De-epithelialization of superior hemicircle. B. Raising skate flap wings in subcutaneous plane. C. Wrapping of skate flap wings to create the nipple. D. Folding cap over nipple and trimming of lateral dog-ears. E. Securing full-thickness skin graft into place over areolar bed. F. Delivery of nipple through areolar skin graft. G. Irrigation with angiocatheter under pie-crusted full-thickness skin graft.", "OpTech_chP4-29_figT2.png", 500)
_k("O5", "a", "Operative Techniques Tech Fig 3. A. Design of Hammond flap modification. Routinely, the radius (R) is measured to be 21 mm and the diameter (D) is marked at 42 mm. The projection (P) is generally marked at 1 cm. In most instances, C (cap length) will equal the projection of the nipple to allow for a tension-free closure. B. Intraoperative markings of Cordeiro modifications of skate flap with abdominal harvest of full-thickness skin graft.", "OpTech_chP4-29_figT3.png", 500)
_k("O6", "a", "Operative Techniques Tech Fig 4. Intraoperative steps of Hammond purse-string skate flap elevation. A. Full-thickness incisions of construct, excluding base of skate flap. B. Skate flap wing elevation in the subcutaneous plane. C. Primary closure of superior and inferior areolar skin islands after elevation of skate flap wings. D. Wrap of skate flap wings to the midline and closure. E. Cap closure. F. Closure of periareolar purse string. G. Dressing with eye patch and adhesive dressing.", "OpTech_chP4-29_figT4.png", 500)
_k("O7", "a", "Operative Techniques Tech Fig 1. Design of C-V flap. A nipple with a base of 1 cm and height of 1 cm is designed. The lateral V flaps are marked measuring 2 to 2.5 cm in length, and the C flap is designed with a height of 0.5 to 1 cm depending on skin laxity.", "OpTech_chP4-30_figT1.png", 300)
_k("O8", "a", "Operative Techniques Tech Fig 2. Intraoperative incisions of C and V flaps. A. Care made to not transect the base or the C flap attachment to the vertical wall. B. V flaps elevated in a lateral to medial fashion with subcutaneous tissue. C. C flap is elevated to the base with care to maintain fat along the base. D. Donor-site closure primarily. E. V flaps are advanced and wrapped around the base, and the C flap is closed over the top of the V flaps as a cap.", "OpTech_chP4-30_figT2.png", 500)
_k("O9", "a", "Operative Techniques Figure 1. A. Silicone nipples or telemetry pads can be used to mark the site of the new nipple. B. The silicone nipple can be traced to form the outside of the keyhole pattern.", "OpTech_chP4-31_fig1.png")
_k("O10", "a", "Operative Techniques Tech Fig 1. A. Basic design of the start flap. B. The lateral wings are elevated in a subdermal plane. C. The central wing is elevated subdermally, progressively recruiting subcutaneous tissue to add bulk. D. The lateral wings are wrapped around the central base. E. The central wing is closed over top. The donor sites are closed primarily.", "OpTech_chP4-31_figT1.png", 500)
_k("O11", "a", "Operative Techniques Tech Fig 2. A. Lateral limbs are elevated subdermally. B. The central C-shaped portion is elevated, including a layer of subcutaneous tissue. C. Lateral limbs are wrapped centrally. D. The C limb is closed over top of the lateral limbs and donor sites closed primarily.", "OpTech_chP4-31_figT2.png")
_k("O12", "a", "Operative Techniques Tech Fig 3. A. Basic design of the keyhole flap. B. The incisions are made sharply. C. The central portion is elevated, progressively recruiting subcutaneous tissue. D. The central portion is folded on itself and secured with 5-0 nylon. E. The apex of the remaining inner circular edge is secured as a tristitch with the central portion. F. The apex of the outer circular edge is secured with a tristitch. G. The donor site is closed with interrupted deep dermal 5-0 Vicryl suture followed by running 5-0 nylon. H. Postoperative result of bilateral nipple reconstructions using the keyhole technique, followed by tattoo.", "OpTech_chP4-31_figT3.png", 500)
_k("O13", "a", "Operative Techniques Tech Fig 4. Postoperative results after left breast subdermal cartilage allograft placement, followed by tattoo.", "OpTech_chP4-31_figT4.png")
# ---- Netter (col 11)
_k("NT188", "n", "Netter Plate 188. Mammary gland.", "Netter_plate188.png", 500)
_k("NT189", "n", "Netter Plate 189. Arteries of mammary gland.", "Netter_plate189.png", 500)

ASSIGN = {
 # positioning, symmetry, timing, indications
 "6NmZIDe2U7": ["J2", "J1", "O2"],
 "XhFw7Ou4SO": ["J2", "G3"],
 "2mIYXo37tQ": ["G3", "J2"],
 "5ZBA3oA0eR": ["G3", "NT188"],
 "NY8816IStH": ["G3", "G7"],
 "EMHLdtPmfE": ["J1", "O2"],
 "U381KbuxNI": ["J2", "J1"],
 "AemSCBPsZw": ["O3", "J2"],
 "KImmpA2CmH": ["O2", "J1", "O9"],
 "q1WJFYHIQb": ["J1", "J2"],
 "St5ANZ7nLt": ["O2", "J1"],
 "eVNy1W7rf7": ["O9", "O3", "J1"],
 # local flap principles
 "lR2luEaCUC": ["J4", "J6", "J3", "N2"],
 "Uze4dwczBW": ["G2", "NT188"],
 "eJqoTHkp3t": ["G5", "G2"],
 "KL8ONqPlkj": ["G5"],
 # C-V flap
 "pnDndfIe5A": ["O7", "G1", "N3", "O8", "O11"],
 "u8tkOBsC9V": ["G1", "O8", "O7", "N3"],
 "ZmBxvE7pXZ": ["G1", "O7", "N3", "G3", "G7"],
 "HI5MJ9ygS9": ["G1", "O7", "N3"],
 "kPivEayjgk": ["G1", "O8", "O11", "N3"],
 "LpD1yhcFpP": ["G2", "G3", "G7", "J13", "N1"],
 "1HRK9bvpZy": ["O7", "N3", "G1", "O11"],
 "XLeip8JvpJ": ["N3", "O11", "G1"],
 "FKg7y4p5bn": ["N3", "J4", "G1", "O7"],
 # star flap
 "wkQ37B4bHl": ["O10", "J7", "N3"],
 "joDdswuCkI": ["O10", "J7"],
 "yCGnYD4Am1": ["J7", "O10", "N3"],
 "xYY2awpYqf": ["J7", "N2", "J3", "O1"],
 # skate flap and its modifications
 "wqu7CTCLLT": ["J3", "N2", "O1", "O4"],
 "ES0IUkFAsM": ["O3", "O4", "J3", "N2", "O1"],
 "k0qrqobeIM": ["O5", "O6", "J3"],
 # S flap and double-opposing tab
 "gmnET5rjTq": ["J10", "G4", "J9"],
 "G1JlOnqMIo": ["G4", "J10", "G5"],
 "AHJHThX1Iu": ["J9", "J10"],
 "3IVyOcEUs9": ["J9", "J7"],
 "lCXv7XYCar": ["J9", "J10"],
 "pEMDXfIX4d": ["J12", "J9"],
 # bell, fishtail, keyhole
 "EF2t52qXpO": ["J8"],
 "0VVgeYeYGO": ["J8"],
 "cY1XXebKVe": ["J6", "N4"],
 "07ob38HZ9A": ["O12", "O9"],
 "xw9kJegSmR": ["J4", "O6", "J8"],
 "ZhJmhWLsHx": ["O6", "J8", "J4"],
 # nipple sharing and grafts
 "oOLvmQnnjS": ["J11", "G6"],
 "VnodFFpJB4": ["J11", "G6"],
 "VV4iIlqusa": ["J11", "G6"],
 "rqpZO3TsTi": ["G6", "J11"],
 "PNA2CCljEx": ["J11", "G6", "NT188"],
 "PuIMkgoZGB": ["G6", "J12"],
 "UUQ9xOhzpY": ["J11"],
 "oXlvm8SN5g": ["J11", "G6"],
 "i7HNoXfddp": ["J12", "J3", "O4"],
 "ADnEwvW6D4": ["J12", "O4", "J3"],
 "lfTessuWgP": ["J3", "O4", "J10"],
 "Yew6HGonuE": ["J12", "J3"],
 "Iq4AANLogl": ["J12", "J11"],
 "bSfSVZCZxU": ["J12"],
 # tattooing
 "5qEHPqtR6F": ["N1", "J13", "G3", "G7"],
 "HLXRBYAfp1": ["J13", "N1", "G7"],
 "R7u1VA5it5": ["J13", "N1"],
 "P2u9Ym7Cfn": ["J13", "J12"],
 "lPOnMM9gqP": ["J13", "J12"],
 "v5WXr2DOgG": ["J12", "J13", "G3"],
 "nxMRpPZYOy": ["N1", "J13", "G7"],
 # augmentation materials and devices
 "lqj9Ctk1xI": ["O13", "O11"],
 "VQQ4lUw0cg": ["O13", "O11"],
 "wax7FrKK6d": ["O13", "O11"],
 "E20FSvN8Yt": ["O13", "G5"],
 "teWJhNS6UD": ["O13", "O11", "G5"],
 # complications, projection loss, technique pitfalls
 "EYHcCxQwLa": ["G5", "G2"],
 "Ho1O2ALbw2": ["G5", "J8"],
 "SAQ18O7Gt0": ["G5", "G2"],
 "60ZxpzK8nJ": ["G5", "O7", "J9"],
 "w4bqnccWlY": ["G5"],
 "RQ7WPqkOaq": ["O6", "G2"],
 "YmMfv51xLN": ["O8", "O4", "N2"],
 "c0yyLu0p6O": ["O3", "G5"],
 # inverted nipple, nipple-sparing mastectomy anatomy
 "kh00iMKzxd": ["J14", "NT188"],
 "CwUNV6ZZqZ": ["J494", "NT188"],
 "wK1yRhe9i0": ["NT189"],
 "ampT+P2S/M": ["NT188"],
}
figrun.apply(72, NEW, UPD, K, ASSIGN)
FIGSCOPE = ["grabb 72", "janis 60", "neligan V5-51", "optech P4-29", "optech P4-30", "optech P4-31", "netter 188", "netter 189"]
TBLSCOPE = list(FIGSCOPE)
FIGSKIP = {
 "janis3:60:60.5": "caption only, no image in the Janis PDF (C-V flap: V width sets projection, C diameter sets nipple diameter); the same drawing content is placed from Neligan 51.3, OpTech P4-30 Tech Fig 1 and Grabb 72.1",
 "optech3:P4-29:3": "case photographs before and 8 months after a Cordeiro skate flap; a result only, no marking, step or finding",
 "optech3:P4-29:4": "case photographs before and 8 months after a Hammond flap on a DIEP reconstruction; a result only, no marking, step or finding",
 "optech3:P4-30:2": "case photographs before and 12 months after a C-V flap; a result only, no marking, step or finding",
}
FIGUSED = {"optech3:P4-30:1": "OpTech_chP4-29_fig2.png"}
TBLSKIP = {}
NOTES += [
 "Figure rerun 2026-10-20: every one of the 82 chapter notes now carries at least one image (74 had none). Scope: Grabb 72, Janis 60, Neligan V5 ch51, Operative Techniques P4-29, P4-30, P4-31, Netter plates 188 and 189. No numbered tables in any scope chapter.",
 "OpTech P4-30 Figure 1 (traditional landmarks for nipple position) is the same drawing and the same numbers as P4-29 Figure 2; it is recorded in FIGUSED against OpTech_chP4-29_fig2.png rather than shipped a second time.",
 "Janis Figure 60.5 has a caption and no image in the PDF. The drawing on p848 directly above the Figure 60.6 caption is the fishtail flap.",
 "The OpTech figure index is one to two pages off for P4-29 (Figures 1 and 2 are on p3584, Tech Fig 2 spans p3588 to p3589 and was stacked from both pages), P4-30 (Figure 1 p3599, Tech Fig 1 p3600) and P4-31 (Figure 1 p3607, Tech Figs 1 to 4 on p3608 to p3612).",
 "Out-of-scope figures placed because they show the tested fact: Janis Figure 49.4 (innervation in the breast) on the nipple-sensation card CwUNV6ZZqZ; Netter plate 189 on the internal thoracic artery card wK1yRhe9i0; Netter plate 188 on the nipple-sparing mastectomy candidate, inverted nipple, nipple duct, indications and erectile-tissue cards.",
 "OpTech P4-31 Tech Fig 4 (result after subdermal cartilage allograft) is a result photograph but is the only figure in the library that shows a nipple augmentation material; placed on the five augmentation cards rather than omitted.",
 "Existing caption text not changed (a figure rerun only appends): LpD1yhcFpP carries the line 'Nipple settles over the next few months; tattoo ≥3 months after nipple creation.' above Figure 72.2, and the older notes put Grabb captions under the image. Candidate cleanups for the next update run.",
 "Cards whose only figure is topic level, because no book draws the fact: KL8ONqPlkj and w4bqnccWlY (patient factors and radiotherapy complications, Figure 72.5), Uze4dwczBW (erectile tissue and sensation), ampT+P2S/M (nipple-sparing candidate), pEMDXfIX4d (Shestak double-opposing periareolar flap, no drawing in any book).",
]
