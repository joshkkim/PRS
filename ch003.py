import sys, os; sys.path.insert(0, os.path.expanduser("~/mnt/Anki/_ClaudeProject/scripts")); import upd
SOURCES = ["Gap-check of the existing 165-note set against the ISE Wound healing deck (2010-2024), scar items, and Hoppe in-service review: Wound Healing"]
I = " [ASPS in-service rationale]"; H = " [Hoppe in-service review]"
XT = {}
SC = "!!PSU::Board.Recall::Scars"

NEW = [
dict(t="Intralesional 5-fluorouracil has efficacy similar to triamcinolone for pathologic scars, with a lower risk of {{c1::hypopigmentation}}.",
     a="Injection of 5-fluorouracil demonstrates similar efficacy to intralesional corticosteroid therapy (triamcinolone) and has the advantage of a lower risk of hypopigmentation."+I, tags=[SC]),
dict(t="The topical scar treatment supported by level I evidence for hypertrophic scars is {{c1::silicone gel}}.", x="vitamin E, onion extract, fat injection and microneedling have weaker evidence",
     a="Silicone gel has demonstrated efficacy in improving hypertrophic scars in a number of studies and is supported by level I evidence. Vitamin E, fat injection, allium cepa extract and microneedling are supported by lesser quality studies in a recent comprehensive review of the literature."+I, tags=[SC]),
dict(t="Predictors of keloid relapse after excision and radiation include {{c1::male}} sex, age 29 or younger, size over 5 cm and high-tension sites.", x="also a delay beyond 24 hours before radiation",
     a="A retrospective study by Shen et al. of 834 keloids treated with 18 Gy in two fractions a week apart showed that intervals of 24 to 48 hours between surgery and radiotherapy (hazard ratio = 1.52, p less than 0.02) and of greater than 48 hours (hazard ratio = 1.77, p less than 0.02) showed an increased relapse rate compared with the interval of less than or equal to 24 hours. Other predictors of relapse included male gender, age less than or equal to 29 years old, keloids greater than 5 cm, keloids in high-tension areas, and keloids that required skin grafts for reconstruction."+I),
dict(t="Keloid collagen bundles are thicker and wavier than normal and contain hallmark {{c1::collagen nodules}}.", x="hypertrophic scar collagen is more parallel",
     a="Collagen fibers are wavier in keloids and more parallel in hypertrophic scars. The collagen bundles are thicker and wavier, and the keloids contain hallmark ?collagen nodules? at the microstructural level."+I, tags=[SC]),
dict(t="After keloid excision, recurrence is about {{c1::14%}} with adjuvant radiation and 15% with adjuvant intralesional steroid.", x="radiation costs more and has more potential complications",
     a="Recurrence rate after excision with radiation therapy was found to be 14%. The recurrence rate after excision with intralesional corticosteroids was 15.4%. Although radiation therapy had an overall reduced recurrence rate, it was associated with higher cost and more significant potential complications."+I),
]

UPD = {
 "6VwOSf34o9": dict(add=dict(a="The use of hypofractionated electron-beam radiation therapy has been shown to reduce the probability of keloid recurrence after excision."+I), tags_add=[SC]),
 "+7SKk72gXf": dict(add=dict(a="Most common long term complication of radiation for keloids is altered pigmentation followed by telangiectasias"+H), tags_add=[SC]),
 "LvGXtSqLSs": dict(add=dict(a="Hypertrophic scars generally arise during the first few weeks following the initial scar, grow rapidly, and then regress. On the other hand, keloid scars appear later following the initial scar, and then gradually proliferate, often indefinitely."+I), tags_add=[SC]),
 "sGttQPEn2h": dict(add=dict(a="Both keloid and hypertrophic scars demonstrate increased fibroblast density. Keloid scars demonstrate increased fibroblast proliferation rates compared with hypertrophic scars."+I), tags_add=[SC]),
 "S9OZDt6tui": dict(add=dict(a="The two technical factors that increase the likelihood of a \"good\" scar are placement of sutures that will not leave permanent suture marks and wound-edge eversion."+I)),
 "3JeaFnEHkU": dict(add=dict(a="Compression decreases blood flow to active scars, leading to decreased production of collagen fibers. This results in a balance of collagen synthesis and lysis that produces a flatter, softer, less vascularized scar."+I)),
 "igUrvNhdr5": dict(add=dict(a="Initially, the pressure applied is low (15 to 17 mmHg). Then, as the scar progresses in maturation, custom-made pressure garments that provide 24 to 28 mmHg of pressure may be fabricated for the patient."+I)),
}
DUP_OK = []
NOTES = [
 "Gap-check only: the chapter already had 165 notes from Grabb, Janis and Michigan. Every scar item in the in-service wound healing deck was checked against the collection; five facts were missing and were added, and seven existing notes received their in-service rationale.",
 "Grabb figures 3.1 and 3.2 are clinical photographs of keloids and were not added; 20 notes in this chapter already carry figures.",
]

# ---------------- update run with figure mandate (Card Instructions v15), 2026-10-13: gap-fill from Neligan V1 ch16 and Janis 18, and full figure and table coverage
import figrun
SOURCES += ["Grabb ch3 (re-read in full)", "Janis ch18 (re-read in full)", "Neligan V1 ch16 Scar prevention, treatment, and revision (read in full)"]
NL = " [Neligan V1 Ch. 16]"
_TJ1, _TJ18, _TJ29, _TJ119 = upd.tag("janis", 1), upd.tag("janis", 18), upd.tag("janis", 29), upd.tag("janis", 119)
_TB = '<table border="1" cellpadding="3" style="border-collapse:collapse;">'
def _tbl(cap, head, rows, foot=""):
    h = ("<tr>" + "".join(f"<th>{c}</th>" for c in head) + "</tr>") if head else ""
    b = "".join("<tr>" + "".join((c if c.startswith("<t") else f"<td>{c}</td>") for c in r) + "</tr>" for r in rows)
    return f"<b>{cap}</b><br>" + _TB + h + b + "</table>" + (f"<br>{foot}" if foot else "")
def _fig(cap, file, w=450): return f'{cap}<br><img src="{file}" style="width: {w}px;">'
K = {}
def _k(key, col, cap, file, w=450, tags=()): K[key] = (col, _fig(cap, file, w), file, list(tags))
def _t(key, col, html, ident, tags=()): K[key] = (col, html, ident, list(tags))
_NP = "Neligan_V1_chV1-16_fig16."
# ---- figures (all looked at on contact sheets)
_k("G31", "g", "Figure 3.1. Keloid scarring of the ear after ear piercing (A) and massive keloid scarring of the ear (B).", "GrabbSmith9_ch03_fig3.1.png")
_k("G32", "g", "Figure 3.2. Chest keloid due to acne scarring (A) and recurrence of the keloid after excision alone (B).", "GrabbSmith9_ch03_fig3.2.png")
_k("G211", "g", "Figure 21.1. Absorption spectrum of various chromophores.", "GrabbSmith9_ch21_fig21.1.png")
_k("G212", "g", "Figure 21.2. Penetration depth of common laser mediums.", "GrabbSmith9_ch21_fig21.2.png")
_k("G214", "g", "Figure 21.4. Explanation of ablative versus nonablative versus fractionated lasers.", "GrabbSmith9_ch21_fig21.4.png")
_k("G217", "g", "Figure 21.7. Preoperative (A) and 6 months postoperative (B) images of a flank burn scar treated with combination fractionated CO2 laser and pulsed dye laser.", "GrabbSmith9_ch21_fig21.7.png")
_k("G491", "g", "Figure 49.1. A 39-year-old woman with a history of breast cancer underwent bilateral implant-based reconstruction and left breast adjuvant radiation at an outside hospital, with significant radiation skin and soft tissue changes (A). She subsequently underwent staged revision reconstruction with bilateral latissimus muscle flap and tissue expander reconstruction (B). Finally, she underwent tissue expander to implant exchange with 80 mL of fat grafting to each of the upper breast poles, demonstrating improved contour and skin quality, particularly in the radiated left breast (C).", "GrabbSmith9_ch49_fig49.1.png")
_k("G10113", "g", "Figure 101.13. A. Marjolin ulcer of the thumb. B. Harvested dorsoradial forearm flap to resurface the defect. C. Well-settled flap and graft at 6 months.", "GrabbSmith9_ch101_fig101.13.png", 500)
_k("J11", "j", "Figure 1.1. Hypertrophic scar.", "Janis_ch001_fig1.1.png", tags=[_TJ1])
_k("J12", "j", "Figure 1.2. Keloid scar.", "Janis_ch001_fig1.2.png", 300, tags=[_TJ1])
_k("J13", "j", "Figure 1.3. Widened scar.", "Janis_ch001_fig1.3.png", tags=[_TJ1])
_k("J297", "j", "Figure 29.7. Preoperative markings for bilateral complete cleft lip repair (A) and postoperative repair after a bilateral complete cleft lip and nasal deformity (B).", "Janis_ch029_fig29.7.png", tags=[_TJ29])
_k("J1199", "j", "Figure 119.9. Standard brachioplasty incision.", "Janis_ch119_fig119.9.png", tags=[_TJ119])
_k("NBP1", "n", "Netter Plate BP 1. Cross section of skin.", "Netter_plateBP1.png", 500)
_k("N153", "a", "Neligan V1 Figure 15.3. Hypertrophic scars are raised in comparison to surrounding soft tissue but remain confined to the original laceration or injury.", "Neligan_V1_chV1-15_fig15.3.png")
_k("N154", "a", "Neligan V1 Figure 15.4. Keloid scars exceed original dimensions of the injury. This keloid occurred following a narrow, vertical surgical incision.", "Neligan_V1_chV1-15_fig15.4.png", 350)
_k("N1", "a", "Neligan V1 Figure 16.1. Phases of wound healing. Wounds progress through inflammation, proliferation, and finally remodeling. Chart shows how the different cell populations within a wound contribute to skin repair over time.", _NP + "1.png", 500)
_k("N3", "a", "Neligan V1 Figure 16.3. Hypertrophic scars.", _NP + "3.png")
_k("N4", "a", "Neligan V1 Figure 16.4. Keloids.", _NP + "4.png")
_k("N5", "a", "Neligan V1 Figure 16.5. Skin eversion technique. Application of deep stitches approximates the dermis and relieves tension on the epidermis, contributing to less scar widening.", _NP + "5.png", 350)
_k("N6", "a", "Neligan V1 Figure 16.6. Langer's lines.", _NP + "6.png", 300)
_k("N7", "a", "Neligan V1 Figure 16.7. Management flow chart for hypertrophic scarring.", _NP + "7.png", 500)
_k("N8", "a", "Neligan V1 Figure 16.8. Management flow chart for the management of keloid scars.", _NP + "8.png", 500)
_k("N9", "a", "Neligan V1 Figure 16.9. Management flow chart for the prevention of skin scars.", _NP + "9.png", 500)
_k("N10", "a", "Neligan V1 Figure 16.10. Serial excision.", _NP + "10.png")
_k("N11", "a", "Neligan V1 Figure 16.11. Simple Z-plasty.", _NP + "11.png", 350)
_k("N12", "a", "Neligan V1 Figure 16.12. Planimetric Z-plasty.", _NP + "12.png")
_k("N13", "a", "Neligan V1 Figure 16.13. Skew Z-plasty.", _NP + "13.png")
_k("N14", "a", "Neligan V1 Figure 16.14. Multiple Z-plasties.", _NP + "14.png")
_k("N15", "a", "Neligan V1 Figure 16.15. Four-flap Z-plasty.", _NP + "15.png")
_k("N16", "a", "Neligan V1 Figure 16.16. V-Y and Y-V advancement flaps.", _NP + "16.png", 350)
_k("N17", "a", "Neligan V1 Figure 16.17. W-plasty. RSTL, relaxed skin tension lines.", _NP + "17.png")
_k("N18", "a", "Neligan V1 Figure 16.18. Geometric broken line.", _NP + "18.png")
# ---- tables, typed from the page images (Janis p271-272, Neligan p277, p281, p290) and checked cell by cell
_P1 = "1–10 (1 = not at all, 10 = very much)"; _O1 = "1–10 (1 = like normal skin, 10 = worst scar imaginable)"
TJ182 = _tbl("Table 18.2. The Patient and Observer Scar Assessment Scale.", ["POSAS Patient Scale", "Score", ""], [
 ["Has the scar been painful the past few weeks?", _P1, ""],
 ["Has the scar been itching the past few weeks?", _P1, ""],
 ["Is the scar color different from the color of your normal skin at present?", _P1, ""],
 ["Is the stiffness of the scar different from your normal skin at present?", _P1, ""],
 ["Is the thickness of the scar different from your normal skin at present?", _P1, ""],
 ["Is the scar more irregular than your normal skin at present?", _P1, ""],
 ["What is your overall opinion of the scar compared to normal skin", "1–10 (1 = like normal skin, 10 = very different)", ""],
 ["<th>POSAS Observer Scale</th>", "<th></th>", "<th>Categories</th>"],
 ["Vascularity", _O1, "Pale, Pink, Red, Purple, Mix"],
 ["Pigmentation", _O1, "Hypo, Hyper, Mix"],
 ["Thickness", _O1, "Thicker, Thinner"],
 ["Relief", _O1, "More, Less, Mix"],
 ["Pliability", _O1, "Supple, Stiff, Mix"],
 ["Surface area", _O1, "Expansion, Contraction, Mix"],
 ["Overall opinion", _O1, ""]],
 "<i>POSAS,</i> Patient and Observer Scar Assessment Scale.<br>(Data from Draaijers LJ, Tempelman FR, Botman YA, et al. The patient and observer scar assessment scale: a reliable and feasible tool for scar evaluation. Plast Reconstr Surg 2004;113:1960–1965.)")
_t("TJ182", "j", TJ182, "Table 18.2. The Patient and Observer Scar Assessment Scale.", [_TJ18])
_NORM = "Normal: color that closely resembles the color of the rest of the body"
TN161 = _tbl("Neligan V1 Table 16.1. The Vancouver Scar Scale.", [], [
 ['<th colspan="2">Pigmentation</th>'], ["0", _NORM], ["1", "Hypopigmentation"], ["2", "Hyperpigmentation"],
 ['<th colspan="2">Vascularity</th>'], ["0", _NORM], ["1", "Pink"], ["2", "Red"], ["3", "Purple"],
 ['<th colspan="2">Pliability</th>'], ["0", "Normal"], ["1", "Supple: flexible with minimal resistance"], ["2", "Yielding: giving way to pressure"],
 ["3", "Firm: inflexible, not easily moved, resistant to manual pressure"], ["4", "Banding: rope-like tissue that blanches with extension of the scar"],
 ["5", "Contracture: permanent shortening of the scar, producing deformity or distortion"],
 ['<th colspan="2">Height</th>'], ["0", "Normal: flat"], ["1", "&lt;2 mm"], ["2", "&lt;5 mm"], ["3", "&gt;5 mm"]],
 "Reproduced from Sullivan T, Smith J, Kermode J, et al. Rating the burn scar. <i>J Burn Care Rehabil.</i> 1990;11:256–260.")
_t("TN161", "a", TN161, "Neligan V1 Table 16.1. The Vancouver Scar Scale.")
TN163 = _tbl("Neligan V1 Table 16.3. Types of scar.", ["", "Appearance", "Growth pattern", "Cause"], [
 ["Normal mature scar", "Hypo- or hyperpigmented, flat", "Contracts slowly over time", "Normal tissue repair"],
 ["Immature scar", "Red, slightly elevated, sometimes itchy", "Turns into mature scar", "Normal tissue repair"],
 ["Hypertrophic", "Raised, itchy, painful, confined to its borders", "Self-limited, but may take years", "Excess mechanical stress"],
 ["Keloid", "Raised, itchy, extending into normal tissue", "Continued growth; recurs", "Genetic predisposition, can result from minor trauma"]])
_t("TN163", "a", TN163, "Neligan V1 Table 16.3. Types of scar.")
TN164 = _tbl("Neligan V1 Table 16.4. Z-plasty gains in length.", ["Angle of lateral limb of Z-plasty", "Theoretical gain in length of central limb (%)"], [
 ["30", "25"], ["45", "50"], ["60", "75"], ["75", "100"], ["90", "120"]])
_t("TN164", "a", TN164, "Neligan V1 Table 16.4. Z-plasty gains in length.")

# ---- new cards (gap-fill), each with its figures placed directly, most relevant first
def _nc(keys, **c):
    c.setdefault("tags", [])
    for k in keys:
        col, htm, ident, tg = K[k]
        c[col] = (c[col] + "<br>" if c.get(col) else "") + htm; c["tags"] = list(dict.fromkeys(c["tags"] + tg))
    NEW.append(c)
_nc(["N3", "N153", "TN163"], t="Pain and pruritus in hypertrophic scars are thought to be due to release of {{c1::substance P}} from nerve endings.",
    a="Hypertrophic scars are often painful and pruritic. This is thought to be due to release of proinflammatory neuropeptide substance P from nerve endings following injury." + NL)
_nc(["N4", "G31", "TN163"], t="Keloid formation shows a genetic predisposition with {{c1::autosomal dominant}} features.", x="occurs predominantly in darkly pigmented individuals",
    a="True keloid scars are not common and occur predominantly in darkly pigmented individuals, with an incidence of 6-16% in African populations. This demonstrates genetic predisposition with autosomal-dominant features." + NL)
_nc(["N4", "G31"], t="Keloids enlarge because collagen {{c1::deposition outpaces degradation}}.", x="relatively acellular centrally, fibroblasts along the enlarging borders",
    a="Keloids consist primarily of collagen. They are relatively acellular in their central portions with fibroblasts present along their enlarging borders. Keloids do not, however, contain a significantly elevated number of fibroblasts. Rather, it appears that collagen deposition outpaces degradation, allowing the lesion to enlarge." + NL)
_nc(["N4", "TN163"], t="Keloid scars show {{c1::decreased::increased/decreased}} expression of apoptotic genes.", x="proposed mechanism: absent stop signals for healing",
    a="In this proposed mechanism, a lack of stop signals in the wound results in continued and unchecked repair. Studies of apoptotic cell numbers have found similar amounts of apoptotic cells at the advancing wound edge in both normal and hypertrophic scars. In keloid scars, however, decreased expression of apoptotic genes was found." + NL)
_nc(["N7"], t="An exquisitely painful scar should be examined for {{c1::Tinel's sign}}, which may suggest entrapment of a cutaneous nerve.", x="excision or repair of a neuroma is often part of scar revision",
    a="An exquisitely painful scar should be examined for Tinel's sign, which may suggest entrapment of a cutaneous nerve. Excision or repair of a neuroma is often an important part of scar revision." + NL)
_nc(["J13", "N10"], t="Unless the original wound widened from {{c1::infection and dehiscence}}, direct excision alone is rarely effective for scar revision.",
    a="Unless an initial wound was widened due to infection and dehiscence, direct excision alone is rarely effective." + NL)
_nc(["N6"], t="In scar revision, restoring {{c1::anatomic landmarks}} takes priority over minimizing scar characteristics.",
    x="vermilion border, eyelid position, alar base<br>a larger flap scar is preferred over local tissue recruitment that distorts facial landmarks",
    a="Restoration of anatomic landmarks such as the vermilion border, eyelid position, or alar base should take priority over minimizing scar characteristics. The use of local flaps in the face to prevent distortion of anatomic landmarks is an example of this principle. In this instance, the larger scar of a flap is preferred when local tissue recruitment would result in deformity of facial landmarks." + NL)
_nc(["N12", "N11", "TN164"], t="The planimetric Z-plasty keeps the flaps in the same {{c1::plane}} and is ideal for scar release on {{c2::flat}} surfaces.",
    x="most often planned at 75 degrees<br>avoids the contour deformities of a simple Z-plasty",
    a="The planimetric Z-plasty is a variation of the classic Z-plasty that maintains the flaps in the same plane. By minimizing the amount of rotation and excising redundant tissue, this flap design avoids the contours and depressions created by simple Z-plasty. Flaps may theoretically be designed with lateral limb angles ranging from 60° to 90°, though most often they are planned at 75° angles. The planimetric Z-plasty is ideal for scar releases on flat surfaces where lengthening is the primary objective and contour deformities would be suboptimal." + NL)
_nc(["N13", "N11"], t="In a skew Z-plasty, the narrow flap transposes easily but tends to form a {{c1::dog-ear}}.",
    x="wider flap: difficult to transpose, more stretch at its base<br>deformational forces hard to predict, use avoided",
    a="Skew Z-plasties have lateral limbs departing at different angles from one another. Furnas and Fischer's topographic study in dogs revealed that the narrow flap transposed easily but was likely to form a \"dog-ear\", while the wider flap was difficult to transpose and caused more stretch at its base. For this reason, deformational forces created by skew Z-plasty flaps can be difficult to predict and its use should be avoided." + NL)
_nc(["N17", "N18"], t="W-plasty removes tissue without elongating the scar, giving a net increase in tension {{c1::perpendicular::parallel/perpendicular}} to the scar.",
    a="W-plasty uses a zigzag pattern excision of the scar followed by reapproximation of small interdigitated limbs. There is no elongation of the scar and tissue is removed, therefore a net increase in tension is produced in the axis perpendicular to the scar." + NL)
_nc(["N11", "N17", "TN164"], t="Z-plasty trades relaxation along the scar axis for perpendicular tension, giving {{c1::no change}} in overall tension.",
    a="In contrast, Z-plasty trades relaxation in the axis of scar for tension perpendicular to the scar, resulting in no change in overall tension." + NL)
_nc(["N16"], t="V-Y and Y-V advancement flaps are not transposed and therefore do not require {{c1::undermining}}.",
    a="V-Y and Y-V advancement flaps allow for the incorporation of adjacent tissue without the threat to vasculature necessary for Z-plasty. These flaps are not transposed and therefore do not require undermining." + NL)
_nc(["N8", "G32"], t="Radiation after keloid excision remains controversial because of the underexplored long-term risk of {{c1::malignant transformation}}.",
    a="A short low dose of radiotherapy following keloid excision is highly advised and shown to reduce recurrence in multiple studies. Despite its efficacy, radiation treatment following excision remains a controversial option due to the underexplored risks of long-term malignant transformation." + NL)
_nc(["N8", "N4"], t="Common side effects of keloid cryotherapy are {{c1::hypopigmentation, hyperpigmentation, blistering, and pain}}.", x="side effects often limit it to smaller lesions",
    a="Cryotherapy treats skin lesions with low-temperatures to freeze lesions and has been implemented as a second-line therapy for keloid lesions. Despite being a low-cost and effective method, side effects are common and include hypopigmentation, hyperpigmentation, blistering and postoperative pain. Unfortunately, despite its encouraging efficacy, its side effects often limit its use to smaller lesions." + NL)
_nc(["N5"], t="When closing tissues of differing thickness, take a {{c1::deeper::deeper/more superficial}} bite of the thinner tissue.",
    a="When tissues of differing thicknesses are closed, care should be taken to capture a deeper bite of the thinner tissue and a more superficial bite of the thicker tissue for proper alignment." + NL)
_nc(["N5"], t="When wound edges sit at differing heights, a deeper bite of the {{c1::lower::higher/lower}} edge brings the tissue level.",
    a="Likewise, when tissues are at differing heights, taking a deeper bite of the lower tissue can help bring that tissue level." + NL)
_nc(["N5"], t="Permanent sutures such as polypropylene or nylon incite {{c1::less::more/less}} inflammatory reaction than absorbable sutures.",
    a="Permanent sutures such as polypropylene (e.g., Prolene, Ethicon) or nylon incite less of an inflammatory reaction than absorbable biodegradable sutures." + NL)
_nc(["N8", "N4"], t="New keloids are often {{c1::more::more/less}} responsive to steroid injection than older lesions.",
    a="Triamcinolone acetonide (Kenalog) at 10 mg/mL is typically chosen as a starting regimen for steroid treatment. Following active monitoring doses up to 40 mg/mL may be used. Injections into a well-developed keloid scar may be painful. New keloids are often more responsive to therapy than older lesions." + NL)
_nc(["N8"], t="Intralesional 5-fluorouracil for pathologic scars can cause skin {{c1::ulceration}} and pain.", tags=[_TJ18],
    j="5-Fluorouracil: inhibits fibroblast proliferation. Effective in the treatment of hypertrophic scars and keloids. Can lead to skin ulceration and pain. [Janis Ch. 18]")

# ---- source sentences added to existing notes (additive), and two discrepancy lines (logged)
def _ua(guid, a, **kw):
    d = UPD.setdefault(guid, {}); ad = d.setdefault("add", {}); ad["a"] = (ad["a"] + "<br>" if ad.get("a") else "") + a; d.update(kw)
_ua("hUcp6Cy3W5", "Hypertrophic scars usually form secondary to excessive tensile forces across the wound and are most common in wounds across flexion surfaces, the extremities, breasts, sternum, and neck." + NL)
_ua("cS1KVjhUip", "Unless planning to excise the entire scar, surgery should be deferred until scar maturity is achieved. Surgical timing should therefore be based on clinical exam, though some suggest delay for at least 18 months." + NL)
_ua("KCfTSGz>2A", "Silicone gel sheeting should also be considered a first-line prophylaxis. Treatment should begin shortly after wound epithelialization, be worn 12-24 hours per day and continued for at least 1 month." + NL)
_ua("+Z1uNoZbEV", "The optimal onset and duration of treatment with silicone treatments is unknown, although daily application for at least 12 hours is recommended for a minimum of 2 months." + NL,
    set=dict(x="[MICHIGAN: at least 3 months; NELIGAN: minimum of 2 months]"), why="Neligan V1 Ch. 16 recommends silicone for a minimum of 2 months, Michigan Ch. 1 at least 3 months; the disagreement is recorded in the U.4 form, the stem keeps Michigan's value")
_ua("KhY/9f4TRt", "Pressure therapy should be started immediately after reepithelialization of the skin injury, and applied for 8-24 hours a day for at least 6 months of skin healing." + NL,
    set=dict(x="[JANIS: 24-hour compliance; NELIGAN: 8 to 24 hours a day for at least 6 months]"), why="Neligan V1 Ch. 16 gives 8 to 24 hours a day for at least 6 months, Janis Ch. 18 24-hour compliance; the disagreement is recorded in the U.4 form, the stem keeps Janis's value")
_ua("uvhJeiwYyg", "A single large Z-plasty at a specific angle will therefore create more length than multiple small Z-plasties at that same angle." + NL)
_ua("dh291qE1ED", "Among them, the Limberg's four-flap and Mustardé's \"jumping man\" five-flap Z-plasties are frequently used for release of first-webspace contractures." + NL)
_ua("qxvLj8Z3tM", "The ear lobes are one of the most amendable anatomical areas to apply pressure dressings." + NL)
_ua("QXGa9E0omf", "The Embrace device has shown to decrease postoperative scar formation in a level 1 evidence clinical trial." + NL)
_ua("Q/X4S+Yjdt", "More serious acne scars, however, require formal excision to achieve adequate depth. Focal excision with release of tethered tissue can be extremely effective but should first be applied to one or two test lesions to assess patient-specific results." + NL)

# ---- figure and table assignment for every chapter note, most relevant first
_HK = ["N4", "N3", "TN163"]; _ST = ["N7", "N8"]; _SI = ["N7", "N9"]; _RA = ["G32", "N8"]; _BIO = ["N1"]
ASSIGN = {
 # hypertrophic scar versus keloid: definition, course, sites, risk
 "iJx8J:hcD$": ["N154", "N4", "J12", "TN163"], "H9DtY~-77#": ["N153", "N3", "J11", "TN163"],
 "LvGXtSqLSs": ["TN163", "N3", "N4"], "rHn98FtMpT": ["TN163", "N3", "N4"], "2pd644jeSO": ["TN163", "N4", "N3"],
 "x56dygVv2l": ["N3", "N14", "TN163"], "PCrz+kQKOZ": ["N3", "N153", "J11"], "rhG1zW2tgg": ["N4", "J12", "TN163"],
 "KHafKqaACT": ["N4", "J12"], "ZpnnC59ESS": ["N4", "J12"], "q3oqEiJhh8": ["N4", "TN163"], "B8yeZhlP1W": ["G31", "N4", "J12"],
 "hUcp6Cy3W5": ["N3", "N153", "J11"], "CoPubfHa/u": ["N3", "J11"], "7MyuxkjomH": ["N3", "N6"], "MrThyBjBxq": ["N3", "TN163"],
 "TpFKI/PmFe": ["N3", "TN163"], "jD7limgtt/": ["N3", "N153"], "wVCngx9n9B": ["N3", "N4", "N1"], "GhCV7bj4tc": ["N3", "N4"],
 "1+jWpa0Fms": _HK, "NaqLkHUBDD": ["N7", "N8"], "zqJjaGf9Kl": ["TN163", "N3", "N4"], "KLXFiUX/2m": ["N3"],
 "Q0i1TRs+TV": ["N4"], "UZUtGJCiMe": ["N4", "J12"],
 # histology and molecular biology
 "uIJHqAzyhZ": ["N3", "N4"], "mHa3/dAv3O": ["N3", "N1"], "CfEkpQlIrz": ["N3"], "b6x6DeXQrE": ["N1", "N3", "N4"],
 "+mw97nKxuj": ["N3", "N1"], "sGttQPEn2h": ["N4", "N3"], "g5LueZa/gF": ["N4"], "krQnXTXzi1": ["N4"],
 "9XiWrtXw6X": ["N3", "N4", "N1"], "5V0tFR6yy9": ["N4"], "dbQsH2c8Gl": _BIO, "TyamlvbU2g": _BIO,
 # widened scars
 "3GCizHjkSS": ["J13", "N5"], "CGPFhU84Aa": ["J13"],
 # fetal and normal healing
 "Qgjt53/lLW": _BIO, "z2+QscG5vV": _BIO, "s70pQ31+8M": _BIO, "dg8PJrQFMD": _BIO, "aSn8gg0C3x": _BIO, "BL3WR+kYYH": _BIO,
 "HRPXqzMVu+": _BIO, "OhqtSqMKS+": ["NBP1", "N1"], "nyjcBLWl4b": _BIO, "2WYHnnp1U0": _BIO, "FTFdV6SB9Z": ["N1", "NBP1"],
 "LVQajKoSwX": ["N14", "N1"], "hp3LzjnS2r": ["NBP1", "N1"], "2SHG1QNYYY": ["NBP1"], "U2KYYVaBtj": ["N1"], "10Q25r85Em": ["G10113"],
 # scar assessment
 "LG4zcjNIF5": ["N7", "TN161"], "y3ufSYz+tl": ["N7", "TN161"], "ttmr80ziN+": ["N7", "TN161"],
 "XMks5QI/Mq": ["N7", "TJ182", "TN161"], "wS+CEphxwY": ["N7", "TJ182"],
 # risk factors, placement and closure technique
 "HScYu/Ntwe": ["N9"], "/PiwWVG/zq": ["N9"], "8jsBaahPl6": ["N9", "N6"], "Szmke00QPB": ["N6", "N17"], "r+Kkd/N/+y": ["N6"],
 "clee9LQQwW": ["N5"], "S9OZDt6tui": ["N5"], "N0o5lNCef5": ["N5"], "14qq1F7Ubc": ["N5", "N9"], "dcnInOhkTl": ["N5", "N8"],
 "+6mdlFPNTC": ["N11", "N14"],
 # postoperative management: massage, silicone, pressure, topicals, sun
 "2HSl/P9GLe": ["N9", "N7"], "3LzTf/I6VS": ["N9"], "K29A6zL0AN": ["N9"], "YWvLZDUj7c": ["N9"], "IGcrpasMHG": ["N9"], "PDwlWL/KWq": ["N9"],
 "qXScsNL+jF": _SI, "KwcS4JNnWq": _SI, "+Z1uNoZbEV": _SI, "W1rbbRBd66": _SI, "x50xAyl9E5": _SI, "ftUtyznMnT": _SI, "iBAvy5ZDIq": _SI,
 "Q9CNI+aYqK": _SI, "KCfTSGz>2A": ["N9", "N7"], "21wavpTi1j": _SI, "9kndYjRTzw": _SI, "9lCeZsRiWo": ["N9", "N7"], "ZYKm28NzVo": _SI,
 "QXGa9E0omf": ["N9"],
 "7phLGRAIW7": ["N7", "N9"], "Juzn24X6IA": ["N7", "N9"], "igUrvNhdr5": ["N7", "N9"], "3JeaFnEHkU": ["N7"], "NazKrPxzyZ": ["N7"],
 "KhY/9f4TRt": ["N7", "N9"], "qxvLj8Z3tM": ["G31", "N8"], "bVqw/HZXBQ": ["N8", "G31"],
 "pAzw/Rqwc4": ["N9"], "6i+reJuq/J": ["N9"], "H62wRI8YWr": ["N9"], "AKvsPkJGUq": ["N9"], "Mb3nq0KVRs": ["N9"],
 # injectables and other therapies
 "EPz9dRo+wj": _ST, "sI07xhSEQJ": _ST, "hn3yIkyzve": ["N8", "N7"], "1OjKkzicJZ": _ST, "esiwG6AvH8": _ST, "aS4kwiw0YE": _ST,
 "WH9VPanhhY": _ST, "65t8m4czQa": ["N7"], "9Bja8la/sN": ["N8"], "1Ie+Obqxyw": ["N7", "N8"], "JA/YGBJK0G": ["N8"],
 "sequaOGtib": ["N8", "N7"], "07wblofYnt": ["N8"], "YZCxQ58q9g": ["N8", "N7"], "u3DrfGZ0nO": ["N8"], "qfiI5yEksG": ["N8"],
 "K9lLkV1ykh": ["N8"], "skuCk6kokk": ["G491"],
 # lasers
 "rj2v6U40Sw": ["G211", "G217"], "pPbV7E0bhp": ["G211"], "CClE/B/iSi": ["G214"], "Lxe6T5sRL/": ["G217", "G214"], "3Kz5g0IsmD": ["G217"],
 "I8YH/Wk/2t": ["G211", "G217"], "q59K73AncD": ["N7"], "RO2+zltq3S": ["G217", "N7"], "Ptw98e5RHP": ["G214", "G217"], "LxUui2R/nh": ["G211"],
 "gfdST8MWkS": ["G211", "G214"], "ge96zi94ir": ["G214"], "gnqsDiWRb6": ["G211", "G212"], "CmB32KVoqb": ["G211", "G212"],
 "KOPZlMiw8l": ["G211", "G212"], "z+a++st/nx": ["G217", "G211"], "gg/yaY36D3": [], "100pbJNi4D": ["G214"], "YCshysZl53": ["G214", "N4"],
 # radiation and surgery for keloids
 "SDC8Uqm8Xm": _RA, "j0WMMTVpLm": ["N8"], "CFa4B0p8fA": ["N8"], "LIjTwMIo06": _RA, "KJsMBb0UUV": _RA, "4knJNBOm+u": _RA,
 "+7SKk72gXf": _RA, "6VwOSf34o9": ["N8"], "p4LZxXA3a2": _RA, "0QLe5egz1a": _RA,
 "HEQ0VI9yIX": ["N8"], "n2YWlD+jDp": ["N8"], "dcyQtrvzO/": ["N8"],
 # surgical revision of hypertrophic scars and contractures
 "cS1KVjhUip": ["N10", "N7"], "InmmwCQnUF": ["N14", "N11"], "DwqjQ2MCp2": ["N11", "N10"], "v5DotcviAj": ["N14", "N3"],
 "9ehj0yiakO": ["N11", "TN164"], "O1Iizk2eKd": ["TN164", "N11"], "dh291qE1ED": ["N15"],
 # in-service pearls on other operations
 "gstlKXuxjj": ["N10"], "330WF/viLn": ["N10"], "Q/X4S+Yjdt": ["N10"], "TassECxeJ5": [], "gpOjBbyfpZ": ["J297"],
 "jwayGf+PGt": ["J1199", "J13"], "nR0CyaZpQ2": ["J1199", "J13"], "y2+XMUeU8B": ["J1199", "N3"],
 # Z-plasty and related notes filed under other chapters (additive)
 "MGl3_,Ll~T": ["TN164", "N11"], "uy8u$ZYQrm": ["TN164", "N11"], "sU]:px=wo,": ["TN164", "N11"], "iD4a`p7He~": ["TN164", "N11"],
 "Ol~cN~Ip%?": ["TN164", "N11"], "CPTssGSr2z": ["TN164", "N14"], "uvhJeiwYyg": ["N14"], "c:x/;T<iRL": ["N11"],
 "us3segNefc": ["N11"], "GkKYYtgKN7": ["N11"], "7Yi/dmmrcZ": ["N11", "N17"], "6G5GVrMwBV": ["N17", "N18"], "a8KpnswatY": ["N17"],
}
figrun.apply(3, NEW, UPD, K, ASSIGN)
FIGSCOPE = ["grabb 3", "janis 18", "neligan V1-16"]
TBLSCOPE = list(FIGSCOPE)
FIGSKIP = {
 "neligan5_1:V1-16:16.2": "diagram of mouse dermal fibroblast lineages (papillary, reticular, adipocyte precursors) by embryonic day; animal research with no clinical threshold, sign or treatment rule",
}
TBLSKIP = {
 "neligan5_1:V1-16:tbl16.2": "MCFONTZL mnemonic coding system for facial soft-tissue injuries (area, side, thickness, extension, relaxed skin tension line conformality, index laceration, soft-tissue defect, CPT code); a research and billing classification with no grade, threshold or treatment rule",
}
NOTES += [
 "Update run 2026-10-13 (figures and cards): gap-fill from Neligan V1 ch16, which had never been read, plus a re-read of Grabb 3 and Janis 18. Grabb 3 was already fully carded. Nineteen new cards: hypertrophic scar and keloid biology, scar revision principles, Z-plasty variants and W-plasty, suture technique, keloid cryotherapy and radiation, and one Janis 18 item (5-FU side effects).",
 "Every chapter note now carries an image. Out-of-scope figures were borrowed where they show a card's fact better: Janis 1.1 to 1.3 (scar types, chapter 2 scope), Neligan V1 15.3 and 15.4 (chapter 2 scope), Janis 29.7 (cleft lip), Janis 119.9 (brachioplasty), and Grabb 21.1, 21.2, 21.4, 21.7, 49.1, 101.13 and Netter BP1, which were already in the collection.",
 "Neligan Table 16.4 (Z-plasty gains in length) and Figures 16.11 and 16.14 were also placed on the hand-written Z-plasty angle cards filed under chapter 4, and the W-plasty figures on the W-plasty notes.",
 "Not carded: Neligan's dressing left on for 48-72 hours 'the time needed for epidermal closure', because it conflicts with an existing card that the epidermis of a closed incision is restored at 24 hours (DDf9lP3ZEK). Neligan's keloid steroid schedule ('once a week every 3-6 weeks for 6-12 months') is internally inconsistent and was not added to 1OjKkzicJZ.",
 "Recorded, not resolved: Neligan says keloids do not contain a significantly elevated number of fibroblasts, whereas in-service rationales on sGttQPEn2h and 1+jWpa0Fms state increased fibroblast density and proliferation. The new keloid enlargement card tests only collagen deposition outpacing degradation.",
 "Neligan Table 16.1 (Vancouver Scar Scale) differs from Janis Table 18.1: pliability grade 4 is 'Banding' (Janis 'Ropes') and height grade 2 is '<5 mm' (Janis '2-5 mm'). Both tables sit on the VSS cards as printed.",
 "Janis Table 18.2 repeats the 'POSAS Patient Scale / Score' header on its continuation page; the observer rows are recreated under the 'POSAS Observer Scale / Categories' header of the first page.",
 "Silicone duration (+Z1uNoZbEV) and pressure garment hours (KhY/9f4TRt) now carry a discrepancy line with Neligan's values.",
]
DUP_OK += ["Keloid scars show decreased expression of apoptotic genes."]
NOTES += ["DUP_OK: the apoptotic-gene card is worded like g5LueZa/gF (decreased MMP expression in keloids) but tests a different molecule."]

# ---- correct the Janis Table 18.1 recreated in the September run: two rows were merged ("Ropes / contracture 4-5") and the header and total row were reworded
import sqlite3 as _sq, re as _re
_c = _sq.connect(f"file:{upd.BASE}?mode=ro&immutable=1", uri=True)
_OLD181 = None
for _g, _f in _c.execute("select guid, flds from notes where guid in ('LG4zcjNIF5','y3ufSYz+tl','ttmr80ziN+')"):
    _m = _re.search(r"<b>Table 18\.1\. Vancouver Scar Scale\.</b><br><table.*?</table>", _f.split("\x1f")[6]); _OLD181 = _m.group(0)
_c.close()
def _rs(n, name): return f'<td rowspan="{n}">{name}</td>'
TJ181 = ("<b>Table 18.1. Vancouver Scar Scale.</b><br>" + _TB + "<tr><th></th><th>Scar Characteristic</th><th>Score</th></tr>"
 + f"<tr>{_rs(4,'<b>Vascularity</b>')}<td>Normal</td><td>0</td></tr><tr><td>Pink</td><td>1</td></tr><tr><td>Red</td><td>2</td></tr><tr><td>Purple</td><td>3</td></tr>"
 + f"<tr>{_rs(3,'<b>Pigmentation</b>')}<td>Normal</td><td>0</td></tr><tr><td>Hypopigmentation</td><td>1</td></tr><tr><td>Hyperpigmentation</td><td>2</td></tr>"
 + f"<tr>{_rs(6,'<b>Pliability</b>')}<td>Normal</td><td>0</td></tr><tr><td>Supple</td><td>1</td></tr><tr><td>Yielding</td><td>2</td></tr><tr><td>Firm</td><td>3</td></tr><tr><td>Ropes</td><td>4</td></tr><tr><td>Contracture</td><td>5</td></tr>"
 + f"<tr>{_rs(4,'<b>Height</b>')}<td>Flat</td><td>0</td></tr><tr><td>&lt;2 mm</td><td>1</td></tr><tr><td>2–5 mm</td><td>2</td></tr><tr><td>&gt;5 mm</td><td>3</td></tr>"
 + "<tr><td><b>Total Score</b></td><td></td><td><b>13</b></td></tr></table>")
for _g in ("LG4zcjNIF5", "y3ufSYz+tl", "ttmr80ziN+"):
    UPD.setdefault(_g, {}).setdefault("sub", {})["j"] = (_OLD181, TJ181)
NOTES += ["Janis Table 18.1 on LG4zcjNIF5, y3ufSYz+tl and ttmr80ziN+ was re-typed from the page: the September version merged pliability grades 4 and 5 into one row ('Ropes / contracture, 4-5'), relabelled the header ('Parameter / Characteristic') and the total row ('Maximum total score'). Now one row per grade, the book's header and 'Total Score 13'. The book prints vascularity grade 1 as 'Punk', an obvious misprint; it stays 'Pink' as in the September run."]
for _g in ("nyjcBLWl4b", "Szmke00QPB"):   # the placed figure now shows the tested fact: wound strength curve (Neligan 16.1), Langer's lines (Neligan 16.6)
    UPD.setdefault(_g, {})["tags_rm"] = ["!!PSU::Needs.Figure::Scars"]
NOTES += ["Needs.Figure kept on uIJHqAzyhZ and mHa3/dAv3O: both test collagen histology, and the scope has only clinical photographs of the scars; no textbook in the library shows the histology. Removed from nyjcBLWl4b and Szmke00QPB, whose placed figures show the fact."]
