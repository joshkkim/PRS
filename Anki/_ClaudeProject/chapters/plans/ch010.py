import sys, os, re; sys.path.insert(0, os.path.expanduser("~/mnt/Anki/_ClaudeProject/scripts")); import upd, figrun
# Ch 10 Principles of Tissue Expansion: update run under Card Instructions v15 (figure and table mandates), 2026-10-19.
SOURCES = ["Grabb ch10 (read in full, Table 10.1 typed from the page images p309-310)", "Janis ch6 (read in full)", "Michigan ch8 (read in full)",
           "Neligan V1 ch26 Tissue expansion and implants (read in full)",
           "Operative Techniques P3-05 Scalp Reconstruction With Tissue Expansion, P3-26 Cheek Reconstruction With Tissue Expanders, P5-36 Tissue Expansion for Trunk Defects, P8-18 Tissue Expansion for Congenital Nevi (read in full)",
           "Review of PRS ch21 Wound Healing and Tissue Expansion (tissue expansion section read)",
           "ISE Tissue Expansion deck (isegap: 6 used, 4 open, all 4 handled) and Hoppe in-service review: Tissue Expansion",
           "Figure captions of Neligan V1 19.32 and 20.8, Neligan V4 20.11 and 20.13, Grabb 66.2, 66.4 and 73.4 (outside-scope figures placed on topic cards)",
           "Netter plates 10, 54, 253, BP 1"]
I = " [ASPS in-service rationale]"; H = " [Hoppe in-service review]"
G = " [Grabb Ch. 10]"; J = " [Janis Ch. 6]"; M = " [Michigan Ch. 8]"; NL = " [Neligan V1 Ch. 26]"
def OT(c): return f" [Operative Techniques Ch. {c}]"
_TJ, _TM = upd.tag("janis", 6), upd.tag("michigan", 8)
_TJ39, _TR26, _TG58 = upd.tag("janis", 39), upd.tag("review", 26), upd.tag("greens", 58)
XT = {}   # cross-tags are given per card: several notes carry another Janis chapter's figure in the Janis column
_OTV = "!!PSU::Resources::Operative.Technique::"
OT305 = _OTV + "Volume.I::Part.03::(005)_Scalp_Reconstruction_With_Tissue_Expansion"
OT326 = _OTV + "Volume.I::Part.03::(026)_Cheek_Reconstruction_With_Tissue_Expanders"
OT536 = _OTV + "Volume.II::Part.05::(036)_Tissue_Expansion_for_Trunk_Defects"
OT818 = _OTV + "Volume.III::Part.08::(018)_Tissue_Expansion_for_Congenital_Nevi"
BR = "!!PSU::Board.Recall::Tissue.Expansion"; NR = "!!PSU::Needs.Review::Tissue.Expansion"; GENT = "!!PSU::Generated.Figure::Tissue.Expansion"

# ---------------- figure and table library
_TB = '<table border="1" cellpadding="3" style="border-collapse:collapse;">'
def _tbl(cap, head, rows, foot=""):
    h = ("<tr>" + "".join(f"<th>{c}</th>" for c in head) + "</tr>") if head else ""
    b = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f"<b>{cap}</b><br>" + _TB + h + b + "</table>" + (f"<br>{foot}" if foot else "")
def _fig(cap, file, w=450): return f'{cap}<br><img src="{file}" style="width: {w}px;">'
K = {}
def _k(key, col, cap, file, w=450, tags=()): K[key] = (col, _fig(cap, file, w), file, list(tags))
def _t(key, col, html, ident, tags=()): K[key] = (col, html, ident, list(tags))

_t("T101", "g", _tbl("Table 10.1. Changes in skin and soft tissue after tissue expansion.", ["Location", "Change"], [
    ["Epidermis", "Mitotic activity in epidermis—increase"],
    ["", "Epidermis thickens initially and then returns to normal"],
    ["", "Hair follicles may be compressed but are not damaged"],
    ["", "Melanocyte activity may initially increase"],
    ["Dermis", "Dermal thickness decreases"],
    ["", "A capsule forms around the implant"],
    ["", "Increase in collagen content"],
    ["Subcutaneous tissue", "Decreased adiposity in the subcutaneous tissue"],
    ["Muscle atrophy", "Muscle atrophy occurs regardless if expander placed above or below the muscle; the skeletal muscle returns to normal after removal"],
    ["Vascularity", "Increased vascularity, by increase in the number and caliber of vessels; this is believed to occur because of temporary hypoxia and mechanical stress"],
    ["Effects to bone", "Bony deformation occurs but resolves with removal of the expander"]]), "<b>Table 10.1. Changes in skin")
_k("GEN", "a", "Diagram (generated from Grabb Ch. 10). Changes in each soft tissue layer over an expander, drawn from Table 10.1.", "Gen_ch010_tissue_layer_changes.png", 500, tags=[GENT])
# Janis ch6 (Janis 6.1 is already in the collection; 6.2 and 6.3 cropped this run)
_k("J61", "j", "Figure 6.1. Viscoelastic properties of skin as a function of time.", "Janis_ch006_fig6.1.png", tags=[_TJ])
_k("J62", "j", "Figure 6.2. The access incision may be placed at the margin of the defect.", "Janis_ch006_fig6.2.png", tags=[_TJ])
_k("J63", "j", "Figure 6.3. Amount of tissue available equals circumference minus base diameter.", "Janis_ch006_fig6.3.png", 400, tags=[_TJ])
_k("J391", "j", "Figure 39.1. Layers of the scalp and cranium.", "Janis_ch39_fig39.1.png", tags=[_TJ39])
# Neligan V1 ch26 (26.1, 26.7, 26.9 already in the collection under their older file names)
_k("NE261", "a", "Neligan V1 Figure 26.1. (Left) Becker expander unfilled; (middle) Becker expander in situ after creating a subpectoral pocket; (right) intraoperative expansion of expander after closing of muscular pocket.", "Neligan_V1ch26_fig26.1.png")
_k("NE262", "a", "Neligan V1 Figure 26.2. Different surfaces of breast implants.", "Neligan_V1_chV1-26_fig26.2.png", 350)
_k("NE263", "a", "Neligan V1 Figure 26.3. Different shapes of breast implants.", "Neligan_V1_chV1-26_fig26.3.png", 350)
_k("NE264", "a", "Neligan V1 Figure 26.4. Different profiles of breast implants.", "Neligan_V1_chV1-26_fig26.4.png", 500)
_k("NE265", "a", "Neligan V1 Figure 26.5. Pinch test of upper and lower pole (A) and stretch test of the nipple (B).", "Neligan_V1_chV1-26_fig26.5.png", 500)
_k("NE266", "a", "Neligan V1 Figure 26.6. Different breast implant positions.", "Neligan_V1_chV1-26_fig26.6.png", 500)
_k("NE267", "a", "Neligan V1 Figure 26.7. (Left) Scarring in the hair-bearing area with alopecia; (middle) using scar for incision line at anterior border and the rectangular expander; (right) skin closure after positioning of the expander.", "Neligan_V1ch26_fig26.7.png")
_k("NE268", "a", "Neligan V1 Figure 26.8. (Left) Mastectomy without reconstruction; (middle) front view 6 months after implantation of Becker expander; (right) lateral view 6 months after secondary reconstruction.", "Neligan_V1_chV1-26_fig26.8.png", 500)
_k("NE269", "a", "Neligan V1 Figure 26.9. (Left) Locating the valve by means of a magnet; (right) injection of saline fluid for expansion.", "Neligan_V1ch26_fig26.9.png")
_k("NE2610", "a", "Neligan V1 Figure 26.10. Diagrams of sagittal breast axis of normal inframammary fold (IMF) anatomy (A); implant positioning in a correct dissection route (B); and double bubble, characterized by the presence of a groove or indentation which creates a double convexity (C), and bottoming out, characterized by a too lowered implant, without any double convexity and with an unaesthetic lengthening of the nipple to fold distance (D), deformities.", "Neligan_V1_chV1-26_fig26.10.png", 500)
# Operative Techniques (cropped this run; the figure index pages are one or two pages off for these chapters)
_k("O305_1", "a", "Operative Techniques Figure 1. This patient had scalp closure with a skin graft following excision of an adnexal tumor.", "OpTech_chP3-05_fig1.png", 300, tags=[OT305])
_k("O305_T1", "a", "Operative Techniques Tech Fig 1. A. The uninvolved scalp posterior to the alopecia (bottom of photo) is proposed for expansion and recruitment. The incision should be placed in healthy scalp to facilitate reliable healing of the suture line. B. The tissue expander (crescent shaped) and the remote port for filling access. C. Placement of the suture line posterior to the injured tissue and skin graft is crucial for healing.", "OpTech_chP3-05_figT1.png", 500, tags=[OT305])
_k("O305_T2", "a", "Operative Techniques Tech Fig 2. A. The scalp has been expanded. B. The expander is removed through the previous incision. The expanded scalp is elevated and the capsule is scored if necessary to allow for advancement. C. The expanded scalp is draped over the defect to be excised. The skin graft is not excised until it is ensured that the scalp flap is sufficient in dimension. D. The defect is excised, and the expanded scalp is advanced over the defect and closed, healthy tissue to healthy tissue. A drain is left in place.", "OpTech_chP3-05_figT2.png", 450, tags=[OT305])
_k("O326_T1", "a", "Operative Techniques Tech Fig 1. A,B. Markings for a Schrudde design flap wherein a triangle placed under the ear allows the flap to move without worry of needing to fill the defect from flap movement. The flap should not go right under the eyelid unless the lid is supported by fascial slings. C. The expanded flap is transilluminated so the back cuts do not interrupt blood supply. With the lights out in the OR, the vessels are easily visible. D. The flap should be supported by sutures to periosteum or fascia, indicated by arrows. E. Completed flap inset.", "OpTech_chP3-26_figT1.png", 450, tags=[OT326])
_k("O326_T2", "a", "Operative Techniques Tech Fig 2. A. An OR fire burned this woman. The graft to the lower eyelid was too small, the cheek had an expander attempt, and it became exposed. The red line indicates the delay incisions made at the time of expansion placement. The green line shows the incision for the final flap. B. Flap inset.", "OpTech_chP3-26_figT2.png", 450, tags=[OT326])
_k("O326_T3", "a", "Operative Techniques Tech Fig 3. A large AVM extending from the superomedial cheek to the superior ear required excision down to deep temporal fascia. A. The flap (indicated in yellow) will go thinly under the lid, as shown by the green arrow. B. The AVM will be removed to deep temporal fascia. The ear will be reduced. The upper brow will be supported by anchors (arrows) as the frontal branches are removed. C. Flap design. The neck expander was placed via a preauricular incision to provide additional soft tissue and allow primary donor-site closure for the deep-plane angle rotation cervicofacial flap.", "OpTech_chP3-26_figT3.png", 450, tags=[OT326])
_k("O536_T1", "a", "Operative Techniques Tech Fig 1. Tissue expander insertion. A. The advancement flaps are designed, with the incisions along the edges of the defect. B. Subcutaneous pockets are dissected to precisely fit the tissue expanders. C. The tissue expanders are inserted into the subcutaneous pockets. D. Meticulous layered closure is performed.", "OpTech_chP5-36_figT1.png", 450, tags=[OT536])
_k("O536_T2", "a", "Operative Techniques Tech Fig 2. Tissue expander removal and skin advancement. A. The advancement flap is re-elevated, and the tissue expander is removed. B. Capsulotomies perpendicular to the advancement vector can be performed to increase flap excursion.", "OpTech_chP5-36_figT2.png", 500, tags=[OT536])
_k("O818_1", "a", "Operative Techniques Figure 1. Facial nevus, involving the unilateral cheek and abutting the lower eyelid.", "OpTech_chP8-18_fig1.png", 300, tags=[OT818])
_k("O818_2", "a", "Operative Techniques Figure 2. A. Fully expanded lower cheek/neck tissue expander (B) ready for nevus excision and expanded flap reconstruction.", "OpTech_chP8-18_fig2.png", 450, tags=[OT818])
_k("O818_3", "a", "Operative Techniques Figure 3. Marking the incision for expander removal. The extent of the inferior extension of the incision is determined after expander removal.", "OpTech_chP8-18_fig3.png", 400, tags=[OT818])
_k("O818_T1", "a", "Operative Techniques Tech Fig 1. A. Limited release of the capsule with the skin flap on tension allows greater transposition of the flap without undue tension. However, the extent of release must be balanced with preserving as much vascular supply as possible. B. Options for skin release include extending the incision further down the nasolabial/melomental fold, backcutting into the flap, or both. C. The transposed flap, which covers the entire cheek at this stage.", "OpTech_chP8-18_figT1.png", 450, tags=[OT818])
_k("O818_T2", "a", "Operative Techniques Tech Fig 2. The nevus is excised at the level of the superficial musculoaponeurotic system (SMAS).", "OpTech_chP8-18_figT2.png", 400, tags=[OT818])
_k("O818_T3", "a", "Operative Techniques Tech Fig 3. Flap inset is designed to compensate for subsequent scar contraction, with the ipsilateral nostril slightly higher and the lip lower than the contralateral side.", "OpTech_chP8-18_figT3.png", 300, tags=[OT818])
# outside the scope, placed on cards of their topic (figure files already in the collection are reused by name)
_k("NV11932", "a", "Neligan V1 Figure 19.32. Surgical implantation procedure of the engineered ear framework. After 12 weeks of skin expansion, a thin kidney-shaped skin capsule with abundant capillaries forms (A). After removing the expander (B), an expanded skin flap (blue arrow), and a post-auricular neurovascular fascia flap (white arrow) are prepared, respectively (C). The in vitro engineered ear framework is inserted between the fascial flap and the expanded skin flap (D).", "Neligan_V1_chV1-19_fig19.32.png", 400)
_k("NV1208", "a", "Neligan V1 Figure 20.8. Schematic drawing of bone formation during distraction osteogenesis. After approximately 10 days of distraction and during the distraction period, the regenerated tissue can be divided into three zones: (1) an avascular fibrous interzone (FZ); (2) two mineralization zones (MZ) or fronts; (3) and two regenerate zones (RZ). Regenerate zones are adjacent to residual host bone segments (RHBS).", "Neligan_V1_chV1-20_fig20.8.png", 350)
_k("NV42011", "a", "Neligan V4 Figure 20.11. (A) Scar over the left forehead and eyebrow. (B) Resurfaced with expanded skin.", "Neligan_V4_chV4-20_fig20.11.png", 500)
_k("NV42013", "a", "Neligan V4 Figure 20.13. (A) Two expanders for more than 40% scalp alopecia, right lateral view. (B) Left lateral view.", "Neligan_V4_chV4-20_fig20.13.png", 450)
_k("G662", "g", "Figure 66.2. Total submuscular reconstruction can provide excellent vascularized coverage of a prosthesis but requires a two-stage reconstruction.", "GrabbSmith9_ch066_fig66.2.png", 500)
_k("G664", "g", "Figure 66.4. Prepectoral reconstruction avoids the morbidity of pectoralis major disinsertion and can be used with both two-stage and immediate implant techniques.", "GrabbSmith9_ch066_fig66.4.png", 500)
_k("G734", "g", "Figure 73.4. Anatomic representations of the classic Poland syndrome.", "GrabbSmith9_ch073_fig73.4.png", 400)
_k("NV305", "a", "Neligan V3 Figure 30.5. An expanded full-thickness skin graft provides both good functional and aesthetic reconstruction on the dorsum of the foot and lower quarter to one-third of the leg.", "Neligan_V3_chV3-30_fig30.5.png")
_k("NV307", "a", "Neligan V3 Figure 30.7. (A,B) This infant was born with a large nevus of nearly half the scalp and left lateral forehead. (C,D) Expanders were placed posterior to the nevus and beneath the normal forehead and adjacent scalp at 6 months of age.", "Neligan_V3_chV3-30_fig30.7.png")
_k("NV3011", "a", "Neligan V3 Figure 30.11. (A,B) This infant was born with a large nevus of the lower half of the back, buttocks, perineum, and upper thigh. (C,D) Expanded transposition flaps create the length and flap orientation to allow (E,F) repeat expansion and coverage of the remaining buttocks, perineum, and perianal areas.", "Neligan_V3_chV3-30_fig30.11.png")
_k("NV3012", "a", "Neligan V3 Figure 30.12. (A,B) This child, with circumferential nevus of the arm, was treated with an expanded pedicle flap from the abdomen and flank.", "Neligan_V3_chV3-30_fig30.12.png")
_k("NV3013", "a", "Neligan V3 Figure 30.13. (A,B) This young teen presented with a large nevus of the anterolateral thigh. (C) The appearance after 13 weeks of expansion. (D,E) The greater part of the nevus is excised (leaving only a small strip of nevus at its posterior border) and the flap transposed.", "Neligan_V3_chV3-30_fig30.13.png")
_k("GR5812", "a", "Green's Figure 58.12. A, Arm giant hairy nevus. B, Large tissue expanders have been placed in the lateral chest wall. C, Most of the lesion is able to be excised at the first stage, and a large wraparound chest wall pedicle flap is used for reconstruction (D).", "Greens_ch058_fig58.12.png", tags=[_TG58])
_k("NV41334", "a", "Neligan V4 Figure 13.34. Tissue expanders now in place over rib cage to provide full-thickness skin coverage of a bridging mesh.", "Neligan_V4_chV4-13_fig13.34.png")
_k("NV548", "a", "Neligan V5 Figure 4.8. Diagram of the external expansion process and magnetic resonance image documenting external vacuum expansion (EVE) effect.", "Neligan_V5_chV5-4_fig4.8.png")
_k("R261", "a", "Review of PRS Figure 26.1. A-D, Flap prefabrication technique. TE, tissue expansion.", "ReviewPRS_ch026_fig26.1.png", tags=[_TR26])
_k("R268", "a", "Review of PRS Figure 26.8. Arterial and nervous supply of the scalp.", "ReviewPRS_ch026_fig26.8.png", tags=[_TR26])
_k("R269", "a", "Review of PRS Figure 26.9. Local scalp flaps. (A and B) Scalp rotation flaps. (C) Pinwheel flap. (D) Bipedicle advancement flaps. (E) Double opposing rotation flaps. (F) Y to T flap. (G) Bipedicled fronto-occipital flaps.", "ReviewPRS_ch026_fig26.9.png", tags=[_TR26])
_k("R2610", "a", "Review of PRS Figure 26.10. Orticochea three-flap technique. Two flaps based on the superficial temporal artery are used to reconstruct the defect. A posterior-based flap based on the occipital vessels is used to fill the donor defect.", "ReviewPRS_ch026_fig26.10.png", tags=[_TR26])
_k("R2611", "a", "Review of PRS Figure 26.11. Arterial supply to the paramedian forehead flap.", "ReviewPRS_ch026_fig26.11.png", tags=[_TR26])
_k("NBP1", "n", "Netter Plate BP 1. Cross section of skin.", "Netter_plateBP1.png", 500)
_k("N10", "n", "Netter Plate 10. Superficial Arteries and Veins of Face and Scalp.", "Netter_plate10.png", 500)
_k("N54", "n", "Netter Plate 54. Facial Nerve Branches and Parotid Gland.", "Netter_plate54.png", 500)
_k("N253", "n", "Netter Plate 253. Anterior Abdominal Wall: Intermediate Dissection.", "Netter_plate253.png", 500)

# ---------------- NEW cards (each carries its source sentence; figures appended after it, most relevant first)
NEW = []
def _N(t, figs=(), x="", m="", g="", j="", a="", tags=()):
    c = dict(t=t, x=x, m=m, g=g, j=j, a=a, n="", tags=list(tags))
    if "[Janis Ch. 6]" in j: c["tags"].append(_TJ)
    if "[Michigan Ch. 8]" in m: c["tags"].append(_TM)
    for key in figs:
        col, htm, ident, ft = K[key]
        c[col] = (c[col] + "<br>" if c[col] else "") + htm
        c["tags"] += [tg for tg in ft if tg not in c["tags"]]
    c["tags"] = list(dict.fromkeys(c["tags"]))
    NEW.append(c)

_N("The {{c1::parietal}} scalp has the greatest mobility, which helps local tissue recruitment for expansion.", ["J391", "O305_T1", "R269"],
   a="The parietal scalp has the greatest mobility and so can be helpful in local tissue recruitment. This quality can be used in tissue expansion." + OT("P3-05"), tags=[OT305])
_N("Scalp alopecia from a skin graft too large for serial excision is best corrected by {{c1::tissue expansion}} of adjacent hair-bearing scalp.", ["O305_1", "O305_T1", "O305_T2", "NE267"],
   x="latissimus free flap: no hair<br>hair transplantation: not for a large area, graft over periosteum cannot accept grafts<br>full-thickness scalp graft: donor site alopecia",
   g="Expansion is the ideal solution for defects of the scalp. Because no other tissue of the body mimics the scalp, utilizing adjacent scalp tissue is first-line treatment." + G,
   a="Tissue expansion effectively expands hair-bearing scalp that can then be rotated, advanced, and/or transposed over the area of alopecia to correct the deformity. A latissimus dorsi musculocutaneous free flap does not contain hair, and thus, would cause a similar area of alopecia. Follicular hair transplantation would not be efficacious for a large area of alopecia, and the split-thickness graft over periosteum would be insufficient tissue to accept the grafts. Serial excision of the skin graft is not possible because of the large defect and absence of normal scalp tissue on either side of the defect. A full-thickness graft from the hair-bearing scalp would cause a similar area of donor site alopecia." + I,
   tags=[BR])
_N("For cheek reconstruction, an expander in the {{c1::upper neck}} thins the skin less than one placed immediately adjacent to the defect.", ["O326_T3", "O818_2", "N54"],
   x="anterolateral neck skin: same color, texture and dermal appendages as most of the cheek",
   a="An expander placed in the upper neck (as opposed to an expander placed immediately adjacent to the defect) is preferred because this approach results in decreased skin thinning. Skin of the anterolateral neck shares essentially the same color, texture, and dermal appendages as the skin covering the majority of the cheek. This excellent match makes the neck an ideal donor site for cheek reconstruction with tissue expansion." + OT("P3-26"))
_N("Transillumination of an expanded flap shows its {{c1::axial vessels}}, which set the limit of the back cut.", ["O326_T1", "O326_T3"],
   a="Transillumination of the expander in situ is a helpful technique because this approach identifies the major blood vessels of the flap by enabling the surgeon to perform back cuts more accurately. When designing the back cut, transilluminate the flap to identify and mark the location of axial blood vessels. Division of these should be avoided and will determine the maximal extent of your back cut." + OT("P3-26"))
_N("Expander access incisions are kept at least {{c1::2 to 3 cm}} from the expansion and never {{c2::parallel}} to the expander edges.", ["J62", "O326_T1"],
   x="parallel incisions raise exposure risk<br>preferred: perpendicular to the expander, or a V or W with its base toward the expander",
   a="Access incisions should be kept away from the expansion process (greater than 2-3 cm) and never oriented parallel to expander edges as this increases exposure risk. Incisions should be either perpendicular to the expander or in the shape of a V or W with the broad base directed toward the expander." + OT("P3-26"))
_N("In the head and neck, {{c1::remote}} filling ports are preferred over integrated valves.", ["O305_T1", "NE269"],
   x="usual port sites: postauricular scalp or neck",
   a="Remote filling ports are preferred in the head and neck over integrated filling valves and are typically placed in the postauricular scalp or neck." + OT("P3-26") + "<br>A remote internal port is used in all cases. The port should be placed over firm underlying structures to facilitate palpation." + OT("P8-18"),
   tags=[OT818])
_N("An expanded single back-cut flap suits {{c1::triangular}} defects, and a double back-cut flap suits {{c2::round or rectangular}} lesions.", ["O326_T1", "O818_T1"],
   x="double back cut: maximal gain of advancement, allows re-expansion for serial excision",
   a="The single back-cut flap is ideal for triangular defects. The single back cut allows the flap to be advanced and/or transposed and is a workhorse technique. The double back-cut flap provides maximal gain of soft tissue advancement and is best for round or rectangular lesions. These flaps are amenable to re-expansion for serial excisions." + OT("P3-26"))
_N("An unevacuated hematoma around an expander leads to {{c1::capsular scarring}} that makes flap movement difficult.", ["O536_T2", "O305_T2"],
   g="Large hematomas should be evacuated so as not to compromise the tissue or act as nidus for infection." + G,
   a="Hematoma: Requires washout as hematomas that are not evacuated will lead to capsular scarring, which would make flap movement very difficult." + OT("P5-36"))
_N("Lower abdominal wall defects may be better covered by regional {{c1::anterolateral thigh}} tissue than by expansion, but it may not reach the {{c2::epigastric}} region.", ["O536_T1", "N253"],
   a="In the lower abdominal wall, regional transfer of tissues from the anterolateral thigh may be a better option for soft tissue coverage than tissue expansion. However, in the epigastric region, those flaps may not have sufficient reach. In addition, the epigastric region often has a scarcity of soft tissue, which increases the usefulness of tissue expansion in this area." + OT("P5-36"))
_N("After skin grafting of complex abdominal wounds, tissue expansion lets the graft be excised and replaced with {{c1::vascularized and innervated}} local tissue.", ["O536_T1", "O536_T2", "NV41334"],
   j="Skin grafting is often performed in the management of complex abdominal wounds following trauma, infection, and dehiscence of midline incisions. Tissue expansion allows for excision of the grafted skin and coverage with vascularized and innervated local tissue." + J)
_N("Including the expander {{c1::capsule}} along the flap border in the deep closure unfolds it and maximizes venous return.", ["O818_T1", "O818_T3"],
   a="It is of utmost importance to include the expander capsule along the entire border of the flap in the closure of the deep layer and in the placement of dermal sutures. This ensures that the capsule is “unfolded,” maximizing the venous return. Folds or wrinkles in the capsule due to incomplete or incorrect inset can significantly affect the viability of the flap." + OT("P8-18"))
_N("In head and neck expansion, infection during expansion is more common in the {{c1::neck}} than at other sites.", ["O818_2"],
   x="usually managed with antibiotics",
   a="Infection during expansion can occur and is more common in the neck compared with other sites in the head and neck. Infection can usually be managed with antibiotics, occasionally for the remainder of the expansion process." + OT("P8-18"))
_N("After expanded cheek flap reconstruction of a nevus, the thin lower eyelid skin is replaced later with a {{c1::full-thickness skin graft}}.", ["O818_1", "O818_T3", "O818_T2"],
   a="The thin skin of the lower eyelid cannot be satisfactorily reconstructed with a cheek flap and is best addressed with full-thickness skin graft at a subsequent procedure." + OT("P8-18"))
_N("When a nevus needs expanded scalp, forehead, and cheek flaps, the {{c1::cheek}} is reconstructed last.", ["NV307", "O818_2", "O818_T2"],
   a="When excision of nevus involves expanded flap reconstruction of the forehead and scalp as well as neck, the reconstruction should be sequenced to address the scalp, forehead, and cheek; the cheek should be reconstructed last." + OT("P8-18"))
_N("Expander-based excision of a large congenital nevus can begin as early as {{c1::6 months}} of age.", ["NV307", "O818_2", "O818_3", "O818_T2"],
   x="[NELIGAN: scalp and forehead expanders placed at 6 months of age; OP TECH SCALP: no scalp expansion under age 3]",
   a="Early excision is recommended. Procedures can be safely carried out starting as early as 6 months of age." + OT("P8-18") + "<br>Children under the age of 3 should not have scalp expansion because of unfavorable effects on open cranial sutures." + OT("P3-05"),
   tags=[OT305])
_N("After expanded flap reconstruction of a nevus, flap compromise is always {{c1::partial}} and generally limited to the distal flap.", ["O818_T1"],
   a="The main complication of the second stage is vascular compromise of the expanded flap. The increased vascularity afforded by expansion lowers this risk. Flap compromise is always partial; total flap compromise does not occur. Partial flap necrosis is generally limited to the distal aspect of the flap." + OT("P8-18"))
_N("Expanded skin is often dry with pigmentary changes and has decreased appreciation of {{c1::pain, temperature, pressure, and light touch}}.", ["GEN", "NBP1", "T101"],
   m="Clinically, expanded skin is often dry with pigmentary changes, and there is decreased appreciation of pain, temperature, pressure, and light touch." + M)
_N("A tissue expander is usually placed adjacent to the defect and {{c1::parallel}} to its long axis.", ["J62", "NE267"],
   x="incision: perpendicular to the direction of expansion",
   m="The expander is usually placed adjacent and parallel to the long axis of the soft tissue defect; if placed in the extremities, the expander should not cross any joints or impinge on joint motion." + M)
_N("Skin necrosis under {{c1::10 cm}} over an expander or implant can be treated with local debridement and primary closure.", ["O326_T2"],
   a="To ensure vascularity and avoid ischemia or necrosis, a major axial vessel should be preserved in the expanded tissue and any expander’s inflation should not be performed overly aggressively. Skin necrosis less than 10 cm can be treated successfully with local debridement, including primary closure." + NL)
_N("Expansion of the {{c1::flank}} creates a pedicled flap for distal upper extremity coverage, followed by pedicle division.", ["NV3012", "GR5812"],
   j="Keep in mind other expansion options to reconstruct extremity defects: expanded transposition flaps from the back or shoulder for proximal upper extremity coverage; expansion of the flank, creating a pedicled flap, for distal upper extremity coverage followed by pedicle division; expanded full-thickness skin graft from abdomen or groin for the digits, webs, and hand; and expanded free flaps (transverse rectus abdominis myocutaneous (TRAM), latissimus dorsi, scapular) for large circumferential upper extremity or large lower extremity defects." + J)
_N("Breast expanders are commonly {{c1::overinflated}} to achieve natural ptosis after the permanent implant is placed.", ["NE261", "G662"],
   a="For breast expanders, overinflation is commonly performed to achieve natural ptosis of the breast after the permanent implant is placed." + NL)

# ---------------- updates to existing notes
def _rend(s): return re.sub(r"\s+", " ", upd.strip(re.sub(r"\{\{c\d+::(.*?)(::[^}]*)?\}\}", r"\1", s))).strip()
_con = upd.ro()
_CH = {g: _rend(f.split("\x1f")[0]) for g, f, t in upd.chapter_notes(_con, 10)}
_ALL = {g: _rend(f.split("\x1f")[0]) for g, f in _con.execute("select guid, flds from notes where mid=?", (upd.MID,))}
_FLDS = {g: f for g, f in _con.execute("select guid, flds from notes where mid=?", (upd.MID,))}
_con.close()
import json as _json
_sf = os.path.expanduser("~/mnt/Anki/_ClaudeProject/work/state_ch010.json")
_gf = os.path.expanduser("~/mnt/Anki/_ClaudeProject/chapters/plans/ch010_guids.json")
if os.path.exists(_gf):   # this plan's own NEW cards are not lookup targets
    for _ng in _json.load(open(_gf)).values(): _CH.pop(_ng, None); _ALL.pop(_ng, None)
if os.path.exists(_sf):   # rebuild: match stems against the notes as they were before this chapter's plan
    for _g0, (_f0, _t0) in _json.load(open(_sf)).items():
        _FLDS[_g0] = _f0; _ALL[_g0] = _rend(_f0.split("\x1f")[0])
        if _g0 in _CH: _CH[_g0] = _ALL[_g0]
def _g(sub, pool=None):
    pool = pool or _CH; hits = [g for g, s in pool.items() if sub in s]
    assert len(hits) == 1, ("stem match", sub, hits); return hits[0]
def _gx(sub): return _g(sub, _ALL)

UPD = {}
def _u(sub, why=None, sub_t=None, x=None, tags=(), **add):
    g = _g(sub); d = UPD.setdefault(g, {})
    if sub_t: d.setdefault("sub", {})["t"] = sub_t
    if why: d["why"] = why
    a = {k: v for k, v in add.items() if v}
    if x: a["x"] = x
    if a: d.setdefault("add", {}).update(a)
    tg = list(tags)
    if "[Janis Ch. 6]" in add.get("j", ""): tg.append(_TJ)
    if "[Michigan Ch. 8]" in add.get("m", ""): tg.append(_TM)
    if tg: d["tags_add"] = list(dict.fromkeys(d.get("tags_add", []) + tg))

# corrections (Text changes, logged with before, after and reason)
_u("incision should be made parallel to the direction of expansion",
   why="Grabb Ch. 10, Janis Ch. 6 and Michigan Ch. 8 all place the access incision perpendicular to the direction of expansion. Grabb: incisions parallel to the direction of expansion increase tension on the suture line.",
   sub_t=("{{c1::parallel}}", "{{c1::perpendicular}}"),
   g="If incisions are placed parallel to the direction of expansion, there will be increased tension on the suture line; incisions placed perpendicular to the direction of expansion will have less tension on the suture line." + G,
   j="Made perpendicular to the direction of expansion (long axis of the expander) to avoid tension across the incision" + J,
   m="Incisions are placed radial to the expander pocket and perpendicular to the direction of expansion to minimize tension on the incision during the expansion process; undue tension placed on the incision during expansion can cause dehiscence and exposure of the expander." + M)
_u("Round expanders increase surface area by around 25%",
   why="Janis Ch. 6 and Michigan Ch. 8 give 25% as the share of the calculated (theoretical) tissue gain that a round expander actually achieves, not a 25% increase in surface area.",
   sub_t=("increase surface area by around {{c1::25}}% and", "achieve about {{c1::25}}% of the calculated tissue expansion and"),
   j="Amount of tissue expanded in vivo is only a fraction of that expected by mathematical calculation. Round expander: 25% of calculated tissue expansion." + J,
   m="Round expanders are most commonly used in breast reconstruction and result in the least amount of actual tissue gain (approximately 25% of theoretical tissue gain)." + M)
_u("Crescentic expanders increase surface area by around 33%",
   why="Janis Ch. 6 gives 32% of the calculated tissue expansion for a crescent expander. 33% is in no source read, and the figure is a share of the calculated gain, not an increase in surface area.",
   sub_t=("increase surface area by around {{c1::33}}% and", "achieve about {{c1::32}}% of the calculated tissue expansion and"),
   j="Crescent expander: 32% of calculated tissue expansion. Crescent shapes often used in the scalp." + J,
   m="Crescent expanders are useful in scalp reconstruction and gain more tissue centrally than peripherally." + M)
_u("Rectangular expanders increase surface area by around 40%",
   why="Michigan Ch. 8 gives about 40% (Janis Ch. 6: 38%) as the share of the theoretical tissue gain a rectangular expander achieves, not a 40% increase in surface area.",
   sub_t=("increase surface area by around {{c1::40}}%, and", "achieve about {{c1::40}}% of the calculated tissue expansion and"),
   x="[JANIS: 38%; MICHIGAN: 40%]",
   j="Rectangular expander: 38% of calculated tissue expansion. Rectangular expanders give the most skin expansion (relative to what is mathematically expected) of all shapes of expanders." + J,
   m="Rectangular expanders are useful on the trunk and extremities, and result in the greatest amount of actual tissue gain (approximately 40% of theoretical tissue gain)." + M,
   a="Crescentic and rectangular tissue expanders tend to be best suited for abdominal wall defects. Rectangular expanders tend to have the highest yield." + OT("P5-36"), tags=[OT536])
# source sentences and discrepancy lines (additive)
_u("expansion starts within 1 to 3 weeks", x="[GRABB: as early as 1 week; JANIS: 1 to 3 weeks; MICHIGAN: 2 to 3 weeks; NELIGAN: 1 to 2 weeks]",
   g="Expansion may begin as early as 1 week after surgery." + G,
   j="Expansion usually starts within 1 to 3 weeks of expander placement and takes 6 to 12 weeks to complete depending on desired amount of tissue" + J,
   m="The expansion process usually begins 2 to 3 weeks postoperatively and continues on a weekly basis thereafter." + M,
   a="Serial inflation usually begins 1-2 weeks after surgery." + NL + "<br>Expansions are initiated 2 weeks after placement." + OT("P3-05"), tags=[OT305])
_u("base of a tissue expander should be around 2 to 2.5", x="[JANIS: 2 to 2.5 times; MICHIGAN: 2 to 3 times]",
   j="Base diameter of expander should be 2 to 2.5 times the diameter of the defect to be closed" + J,
   m="Use the largest expander possible with a base diameter approximately two to three times that of the diameter of the soft tissue defect to be reconstructed." + M,
   a="The base diameter of the expander should be approximately 2 to 2.5 times the size of the defect." + OT("P3-05"), tags=[OT305])
_u("Tissue expanders can be increased after 3 to 4 days", x="[GRABB: small volumes every 3 to 5 days; JANIS: repeat after 3 to 4 days]",
   g="Patients may tolerate small volumes every 3 to 5 days better than larger volumes far apart." + G,
   j="Expansion can be repeated after 3 to 4 days but is usually done weekly or bi-weekly to facilitate scheduled clinic visits" + J)
_u("Expanded tissue can be re-expanded 3 to 6 months", x="[MICHIGAN: 3 to 6 months; OP TECH: rounds at least 4 months apart]",
   a="In the majority of cases requiring multiple rounds of expansion, each round is separated by at least 4 months." + OT("P8-18"), tags=[OT818])
_u("absolutely contraindicated when in proximity to a malignancy", x="[JANIS: absolute: malignancy, skin graft, open infection; MICHIGAN: no absolute contraindications]",
   j="Absolute: Proximity to a malignancy. Under skin graft. Open infection." + J,
   m="No absolute contraindications, but irradiated bed, infection, extremities in children are all relative contraindications." + M, tags=[NR])
_u("amount of tissue available for advancement after a tissue expander", x="[JANIS: dome circumference minus base diameter; OP TECH: about half the circumference]",
   j="The amount of tissue available for advancement is equal to the circumference minus the base width of the expander. Expanded circumference (dome length) minus the base diameter of the expander estimates the amount of tissue available for a simple advancement flap." + J,
   a="The amount of tissue available for rotation/advancement is approximately equal to half the circumference of the inflated expander." + OT("P3-05") + "<br>Filling is continued until the length of the flap overlying the tissue expander is at least equal to the wound diameter plus the base width of the expander. Judicious overfilling is preferable." + OT("P5-36"),
   tags=[OT305, OT536])
_u("expanders are placed between the external and internal oblique",
   a="Some authors have described expansion of the external oblique, of the internal oblique-external oblique complex, or of the entire abdominal wall musculofascia using intraperitoneal tissue expanders. However, these techniques lead to thinning and attenuation of the musculofascial layer and have not gained widespread use." + OT("P5-36"), tags=[OT536])
_u("the epidermis thickness increases due to hyperkeratosis",
   a="Data have shown that there are predictable changes that occur to the layers of the skin and soft tissue in response to tissue expansion. Of all the layers listed, only the epidermis displays an increased thickness as a result of tissue expansion. Specifically, the epidermis becomes thicker through a process of hyperkeratosis. There is also narrowing of intercellular spaces and an increase in mitotic activity. The dermis actually thins up to 50% with fragmentation of the elastin fibers and flattening of dermal papillae. Sweat glands and hair follicles drift farther apart. Muscle decreases in both thickness and mass, although its function remains unchanged. Fat thins with some permanent loss of total fat mass. In cases of aggressive expansion, fat necrosis and fibrosis may also occur." + I + "<br>Epidermis thickens through hyperkeratosis with narrowing of intercellular spaces and increased mitotic activity, dermis thins 50% with fragmentation of elastin fibers and flattening of dermal papillae" + H,
   tags=[BR])
_u("angiogenic factors including VEGF",
   a="The most likely change to the area undergoing expansion is increased blood flow. Expansion causes increased angiogenesis and vascularity to the tissues, which improves survival when flaps are rotated or transposed. Tissue expansion also causes 1) thickening of the epidermis and hyperkeratosis (this resolves after removal of the expander); 2) thinning of the dermis (which normalizes after approximately 2 years); 3) thinning and reduced muscle mass (without diminished function); and 4) permanent loss of up to 50% of adipose tissue." + I,
   tags=[BR])
_u("complication rates are highest in genital",
   a="This patient's risk factor for expander-related complications is the device being implanted in an extremity. Several large studies have shown that the scalp and extremities are the locations with the highest rate of complications. The patient's BMI of 28 kg/m2 is not a significant risk factor (if anything, a recent study shows that low BMI is associated with higher risk). A history of treated malignancy does not mean this patient is immunocompromised or increase their risk." + I,
   tags=[BR])
_u("Partial or late expander exposure",
   j="TIP: An exposed expander can be salvaged, and expansion resumed in some cases." + J,
   a="Rarely, it may be possible to continue expansion if the port or expander itself becomes exposed as long as there are no signs of infection." + OT("P3-05"), tags=[OT305])
_u("Tissue expander volume is a minor issue",
   j="TIP: Volume is a minor issue because most expanders, can be overfilled (even to several times their listed volume without rupture)." + J,
   a="Compared to the expander base area, expander volume is less important due to the minimal risk of hyperinflation up to 10 times above the manufacturer’s stated nominal capacity." + OT("P3-26"), tags=[OT326])
_u("advanced expanded cheek flap is secured",
   a="Deep suture fixation at several points is key to preventing downward migration of the flap and resultant ectropion." + OT("P8-18"), tags=[OT818])
_u("Placing cheek and neck expanders superficial to the platysma",
   a="Of note is that the marginal mandibular nerve lies deep to the platysma, and if dissection remains superficial to the SMAS plane, the marginal mandibular nerve is spared." + OT("P8-18"), tags=[OT818])
_u("capsule may be scored perpendicular",
   j="May be scored perpendicular to the direction of advancement to increase flap mobilization" + J,
   a="Perform capsulotomies in the tissue expander capsule. These should be performed perpendicular to the desired direction of advancement. Multiple capsulotomies can be performed, spaced approximately 1 cm from each other. Capsulectomies are not recommended, as they can decrease flap vascularity." + OT("P5-36"), tags=[OT536])
_u("Expansion continues until the flap is about 20%",
   a="The tissues should ideally be overexpanded at least 20% larger than the size of the defect for tension-free closure after tissue recoil." + OT("P3-05") + "<br>Expansion is complete when the cutaneous tissue generated is able to cover a surface area approximately 20% greater than the defect itself to accommodate for primary flap contraction after expander removal." + OT("P3-26"),
   tags=[OT305, OT326])
_u("remote port tunnel that is too wide",
   a="The width of the tunnel should be limited to the diameter of the port, to prevent migration of the expander along the tunnel." + OT("P8-18"), tags=[OT818])
_u("Port site infections can sometimes be managed",
   a="Late infections are usually related to iatrogenic contamination during the course of inflation. These infections should be managed with port externalization, irrigation, and antibiotic therapy." + OT("P3-26"), tags=[OT326])
_u("expander pocket that is too large allows",
   a="The pocket base should be as large as the expander base in order to prevent expander movement. Subsequent dislocation is a result of extensive enlargement of the expander pocket during the operation." + NL)
_u("filled until the patient sense discomfort",
   g="The amount of expansion at each visit is determined by patients’ pain and tissue tolerance, the end point being tenseness and mild discomfort. The overlying tissue should be evaluated and checked for capillary refill." + G,
   j="Expander is filled until patient senses discomfort or the overlying skin blanches" + J,
   m="Regardless of the volume infused, the expander is filled until the patient expresses discomfort or the overlying skin blanches." + M)
_u("expansion completes at 6 to 12 weeks", x="[JANIS: 6 to 12 weeks; OP TECH NEVI: 8 to 12 weeks]",
   j="Expansion usually starts within 1 to 3 weeks of expander placement and takes 6 to 12 weeks to complete depending on desired amount of tissue" + J,
   a="Total expansion time may range from 8 to 12 weeks." + OT("P8-18"), tags=[OT818])

DUP_OK = []
NOTES = [
 "Update run under Card Instructions v15 (figure and table mandates) after the Oct 4 supplement run (122 cards from Grabb, Janis and Michigan). New cards come mostly from the four Operative Techniques chapters, Michigan, Neligan V1 ch26 and the in-service deck.",
 "Four hand-written cards corrected (logged): the incision card said parallel to the direction of expansion where Grabb, Janis and Michigan all say perpendicular; the round, crescent and rectangular expander cards said the shape 'increases surface area by' 25/33/40%, where Janis and Michigan give the share of the calculated tissue gain actually achieved (Janis 25/32/38%, Michigan 25%/40%).",
 "Grabb ch10 Question 1 key lists (a) dermis, but its own explanation, Janis and Michigan say the epidermis is the layer that thickens. The cards follow the explanation; nothing was carded from the key.",
 "Operative Techniques P3-05 says children under age 3 should not have scalp expansion (open cranial sutures); Operative Techniques P8-18 starts expander surgery at 6 months, and Neligan V3 Fig 30.7 shows scalp and forehead expanders placed at 6 months. Recorded on the 6-month card as a discrepancy, not carded on its own.",
 "Operative Techniques P5-36 says expansion between the obliques thins the musculofascia and has not gained widespread use; Janis and Michigan describe it. Recorded on the obliques card (tnXwMNjBNL) as a source sentence.",
 "Janis lists absolute contraindications (malignancy, skin graft, open infection); Michigan says there are none. Recorded on w;p(}WL9fK, tagged Needs.Review because the keyed answer depends on the source.",
 "Expander pocket size is not consistent across sources (Op Tech P8-18 and P3-26: 1 cm larger than the expander; Op Tech P5-36: precisely the expander; Neligan: base as large as the expander base). Not carded as a number.",
 "Grabb ch10 has no figures, only Table 10.1. Michigan ch8 has no figures. Review of PRS ch21 (tissue expansion section read) is in Ch 2's figure scope and has no tissue expansion figure.",
 "Neligan V1 ch26 is half breast implants. Its implant figures (26.2 to 26.6, 26.10) were placed on the matching Ch 62 and Ch 66 notes (user decision 2026-10-19).",
 "Operative Techniques P8-18's two tables (projected adult size factors and the Krengel classification of congenital melanocytic nevi) are left for a Grabb Ch 24 run, which has no cards yet (user decision 2026-10-19). TBLSCOPE leaves out P8-18; its figures are placed.",
 "The figure index pages for Operative Techniques P3-05, P3-26, P5-36 and P8-18 are one or two pages off; every figure was located by its caption on the page. Tech Fig 1 of P3-26 and of P8-18 cross a page break and were stacked from two crops.",
 "The Op Tech cross-tags of the Ch 86 plan read Volume.III::Part.06, but the Op Tech contents put Parts 4 to 6 in Volume II. Not changed here; this plan uses Volume.I for Part 3, Volume.II for Part 5 and Volume.III for Part 8.",
 "One generated diagram (Gen_ch010_tissue_layer_changes.png) carries the rows of Grabb Table 10.1, which sits on every note that carries the diagram.",
 "Hand-written Extra fields carry the user's own pasted expander image and web links; they were not touched.",
]

# ---------------- figure and table assignment (every chapter note listed, most relevant first)
_P = ["J61"]; _L = ["GEN", "T101"]; _S = ["GEN", "T101", "NBP1"]
_GROUPS = [
 (["Mechanical creep occurs when", "Mechanical creep is the basis", "In mechanical creep, the collagen", "In mechanical creep, elastic", "In mechanical creep, water",
   "In mechanical creep, adjacent", "Biological creep occurs", "Stress relaxation is a phenomenon", "Creep is the stretching", "Stress is the average",
   "Strain is the amount", "Stress relaxation lets"], _P),
 (["In biological creep, cellular", "In biological creep, stretch", "Tissue expansion generates new skin", "Expanded skin gains surface area"], _P + _L),
 (["epidermis displays", "the epidermis thickness", "epidermis has narrowing", "changes to the epidermis normalize", "Epidermal thickening with tissue expansion",
   "melanocyte activity", "hair follicles may be compressed", "The dermis is comprised", "the dermis thickness decreases", "the dermis has increased",
   "the dermis demonstrates", "the dermis collagen fibers", "fragmentation of elastic fibers", "flattening of the dermal papillae", "dispersion of dermal appendages",
   "changes in the dermis return", "papillary dermis keeps", "rupture of elastin"], _S),
 (["muscle thickness decreases", "muscle mass decreases", "muscle myofibrils", "mitochondria size", "mitochondria number", "function is unchanged",
   "Muscle atrophy from tissue expansion", "Skeletal muscle atrophied", "subcutaneous fat layers", "loss of fat mass", "aggressive tissue expansion, fat",
   "Fat is sensitive", "permanent loss of up to 50%", "Capsules can form", "Capsules layers", "Capsules are comprised", "the inner layer is",
   "the central layer", "the transitional layer", "the outer layer", "the four layers from internal", "Highest density of vessels", "Angiogenesis occurs rapidly",
   "delay phenomenon", "Flaps raised on expanded", "angiogenic factors including VEGF", "attributed to temporary hypoxia",
   "return to normal during the 4 to 6 weeks", "Bony deformation beneath"], _L),
 (["Forehead expansion can reduce brow"], ["J391", "NV42011"] + _L),
 (["Skeletal remodeling, edge thickening"], ["O305_T2"] + _L),
 (["The goal of tissue expansion"], ["O305_T2", "J63"]),
 (["Neumann"], ["NV11932"]), (["Radovan described"], ["NE261", "G662"]), (["origins in distraction osteogenesis"], ["NV1208"]),
 (["basic design of internal tissue expanders"], ["NE269", "NE261"]), (["two most commonly used ports"], ["NE269", "O305_T1"]),
 (["integrated port in a tissue expander is incorporated", "located by palpation or a magnetic finder", "accessed with a 23-gauge", "risks of an integrated port"], ["NE269"]),
 (["benefit of an integrated port"], ["NE269", "O305_T1"]),
 (["remote port in a tissue expander is connected", "Remote port expanders are safer"], ["O305_T1", "NE269"]),
 (["remote port in a tissue expander is placed in", "Remote ports in tissue expanders minimize", "may flip in the subcutaneous", "Complications of remote ports",
   "remote port tunnel that is too wide", "Port site infections"], ["O305_T1"]),
 (["solid base that is stable"], ["NE267", "O305_T1"]), (["soft base allows"], ["NE267"]), (["rigid expander backing"], ["NE267", "O536_T1"]),
 (["Textured tissue expanders allow ingrowth", "Textured tissue expanders are associated"], ["NE262"]), (["Expander texturing is most useful"], ["NE262", "NE263"]),
 (["Round expanders increase"], ["J63", "NE261"]), (["Crescentic expanders increase"], ["O305_T1", "J63"]), (["Rectangular expanders increase"], ["NE267", "J63"]),
 (["Common expander choices are a rectangle"], ["NE267", "O305_T1"]), (["multiple small expanders are used"], ["NV42013", "O536_T1"]),
 (["Crescent expanders gain more tissue"], ["O305_T1"]), (["base of a tissue expander should be"], ["J63", "J62"]), (["Tissue expander volume is a minor"], ["NE269", "NV42013"]),
 (["filled with air tend to be lighter", "air is often exchanged for saline", "Air used for the initial expander fill", "AeroForm", "self-expansion during air travel",
   "Methylene blue", "Huber needle", "needle enters the expander port at 90", "About 50 to 100 cc", "integrated drainage port in tissue expanders is a second",
   "integrated drainage port in tissue expanders enables", "Self-inflating expanders contain", "osmotic expanders absorb", "osmotic expanders reduce",
   "self-inflating expanders is continued"], ["NE269"]),
 (["scalp expander is inflated to 15-20%"], ["NE267", "O305_T1"]), (["Partial intraoperative fill"], ["O305_T1", "NE269"]),
 (["outer compartment comprised of silicone gel", "inner compartment that is a saline", "Becker expander-implant"], ["NE261", "NE268"]), (["SPECTRUM"], ["NE261", "G662"]),
 (["Variations in thickness", "can be isotropic", "can be anisotropic"], ["NE263", "NE261"]),
 (["Continuous external tissue expansion", "External tissue expansion can close", "External tissue expansion devices"], ["NV548"]),
 (["previous or anticipated radiation", "Prior radiation therapy raises"], ["O305_T1"]), (["avoided near open wounds", "absolutely contraindicated"], ["O305_1", "O305_T1"]),
 (["extreme caution in smokers"], ["O536_T1"]),
 (["usually used for simple advancement"], ["O305_T2", "O536_T2"]), (["manipulation of scar location", "reconstruction timing is delayed"], ["O305_T2"]),
 (["expanded repeatedly", "re-expanded 3 to 6 months"], ["NV3011"]), (["multiple operations are required"], ["O305_T1", "O305_T2"]),
 (["aesthetic deformity exists"], ["NV42013"]), (["risk of pain or infection"], ["NE269"]), (["cannot be excised in three"], ["NV3011", "O536_T1"]),
 (["most frequently expanded region"], ["NE261", "O305_T2"]),
 (["incision should be made parallel"], ["J62", "O326_T1"]), (["incision is made at the junction of the defect"], ["J62", "O305_T1", "O818_3"]),
 (["remote incisions lead to lower"], ["NV3013", "J62"]), (["pocket that is too large"], ["O536_T1"]), (["exposure or extrusion is most commonly due"], ["O326_T2", "O536_T1"]),
 (["expansion starts within 1 to 3", "filled until the patient sense", "can be increased after 3 to 4", "skin over an expander turns white"], ["NE269"]),
 (["expansion completes at 6 to 12"], ["NV3013", "NE269"]), (["Rapid tissue expansion is associated"], ["NE269", "O326_T2"]),
 (["amount of tissue available for advancement", "Expansion continues until the flap is about 20%"], ["J63", "O305_T2"]),
 (["capsule may be scored"], ["O536_T2", "O818_T1"]), (["capsule is highly vascular"], ["O818_T1", "O536_T2"]), (["only the coverable part"], ["O305_T2", "O536_T2"]),
 (["Minor complications of tissue expansion"], ["NV42013"]), (["highest in genital"], ["NV3013", "NV3011"]),
 (["In children, tissue expansion complications are highest", "premature pediatric expander removal"], ["NV3013", "NV307"]),
 (["safest anatomic site"], ["O536_T1", "NV3011"]), (["pediatric burn patients"], ["NV42013"]), (["highest below the knee"], ["NV3013"]),
 (["especially those under age 7"], ["NV307"]), (["seroma around an expander", "Early expander infections come from", "Expander deflation is most often"], ["NE269"]),
 (["pockets in the neck, groin"], ["O536_T1"]), (["Erythema over an expander"], ["NV42013"]), (["infected expander is washed out", "infection becomes periprosthetic",
   "hematoma around an expander"], ["O536_T2"]), (["Early expander exposure", "Partial or late expander exposure", "partial-thickness necrosis is managed"], ["O326_T2"]),
 (["Infection late in the expansion process"], ["O305_T2"]), (["preserving a major axial vessel"], ["O326_T1"]),
 (["50% of the scalp"], ["O305_T2", "NV42013", "NE267"]), (["Scalp tissue expanders are placed in the subgaleal", "Galeotomies"], ["J391", "O305_T2"]),
 (["Most scalp avulsions"], ["J391"]), (["Scalp expansion is estimated"], ["O305_T2", "NV42013"]), (["Expanded scalp flaps incorporate"], ["R268", "N10", "O305_T2"]),
 (["Total or near-total scalp defects"], ["R269", "R268"]), (["Orticochea flaps can cover", "Orticochea flaps give a worse", "Orticochea flaps are a three-flap"], ["R2610", "R268"]),
 (["Juri flaps"], ["R268", "N10"]), (["Scalp and forehead expansion risks the temporal"], ["N54", "NV307"]),
 (["Forehead expansion and advancement"], ["NV42011", "NV307"]), (["Forehead defects under 25%"], ["NV42011"]), (["Forehead defects over 70%"], ["NV305", "NV42011"]),
 (["Forehead expanders are placed beneath the frontalis"], ["J391", "NV307"]), (["Pre-expanding the forehead"], ["R2611"]),
 (["Cheek expanders are placed through a preauricular"], ["O326_T3", "O818_2"]), (["Placing cheek and neck expanders"], ["N54", "O818_2"]),
 (["advanced expanded cheek flap is secured"], ["O326_T1", "O818_T3"]), (["Lateral facial expanders"], ["N54", "O326_T3"]), (["Facial expansion risks endangering"], ["N54"]),
 (["For ear reconstruction"], ["NV11932"]), (["abdominal myofascial defects"], ["N253", "O536_T1"]), (["components separation can close"], ["NV41334", "N253"]),
 (["Early subcutaneous breast expanders"], ["G662", "NE261"]), (["Total submuscular expander coverage leads"], ["G662"]), (["Total submuscular expander coverage uses"], ["G662", "NE261"]),
 (["Acellular dermal matrix with a partial"], ["G664", "G662"]), (["Prepectoral expander placement improves", "Prepectoral expander placement decreases"], ["G664"]),
 (["thin or poorly vascularized mastectomy flaps"], ["G662", "G664"]), (["Poland syndrome"], ["G734"]),
 (["arms and legs expands most readily", "should not cross any joints"], ["NV3013", "GR5812"]), (["Extremity tissue expanders are placed suprafascial", "expander capsule adds glide"], ["NV3013"]),
 (["proximal upper extremity is often resurfaced", "deltoid region"], ["GR5812"]),
 (["placed beneath the vascular pedicle", "Pre-expansion of a pedicled or free flap"], ["R261", "NV3012"]),
 (["expanded full-thickness graft for a facial subunit", "vacuum-assisted closure device over an expanded"], ["NV305"]),
]
ASSIGN = {}
for subs, keys in _GROUPS:
    for s in subs:
        g = _g(s); l = ASSIGN.setdefault(g, [])
        for k in keys:
            if k == "J61" and "Fig 6.1.png" in _FLDS[g]: continue   # the same Janis figure is already on the note under its older file name
            if k not in l: l.append(k)
# Neligan V1 ch26 breast implant figures on the matching Ch 62 and Ch 66 notes
for s, keys in [("In the United States, smooth implants are now used", ["NE262"]), ("All BIA-ALCL cases with a known history", ["NE262"]),
                ("Capsular contracture risk in primary augmentation is lower", ["NE262", "NE266"]), ("Most late seromas around textured implants", ["NE262"]),
                ("main drawback of shaped implants", ["NE263"]), ("For a given volume, a higher-profile implant", ["NE264", "NE263"]), ("lower-profile implants are chosen", ["NE264"]),
                ("Upper pole pinch under 2 cm", ["NE265", "NE266"]), ("upper pole pinch thickness of at least 2 cm", ["NE265", "NE266"]), ("Standard breast measurements", ["NE265"]),
                ("Dual plane level I is", ["NE266"]), ("Dual plane level II is", ["NE266"]), ("Dual plane level III is", ["NE266"]), ("dual-plane technique of Tebbetts", ["NE266"]),
                ("subglandular or subfascial pocket avoids", ["NE266"]), ("Animation deformity is unique", ["NE266"]), ("Submuscular breast implant placement has lower", ["NE266"]),
                ("lower pole fat grafting can correct a double-bubble", ["NE2610"]), ("Implant malposition is often corrected with a new pocket", ["NE2610"]),
                ("The IMF is formed by fusion", ["NE2610"])]:
    ASSIGN[_gx(s)] = keys
_missing = [g for g in _CH if g not in ASSIGN]
assert not _missing, ("chapter notes without an assignment", [(g, _CH[g][:70]) for g in _missing])
figrun.apply(10, NEW, UPD, K, ASSIGN)

FIGSCOPE = ["grabb 10", "janis 6", "michigan 8", "neligan V1-26", "optech P3-05", "optech P3-26", "optech P5-36", "optech P8-18",
            "netter 10", "netter 54", "netter BP1", "netter 253"]
TBLSCOPE = ["grabb 10", "janis 6", "michigan 8", "neligan V1-26", "optech P3-05", "optech P3-26", "optech P5-36"]
FIGSKIP = {
 "optech3:P3-05:2": "six-month postoperative photograph of normal hair coverage, a result only with no finding, marking or step",
 "optech3:P3-26:1": "follow-up photographs of the patients of Tech Figs 1 to 3, results only",
 "optech3:P3-26:2": "second part of the same follow-up figure (lower lid result after grafting), a result only",
 "optech3:P8-18:T4": "completed reconstruction on the table and the mature result before residual nevus excision, results only",
}
FIGUSED = {}
TBLSKIP = {}
TBLUSED = {}
