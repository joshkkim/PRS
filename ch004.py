import sys, os; sys.path.insert(0, os.path.expanduser("~/mnt/Anki/_ClaudeProject/scripts")); import upd
SOURCES = ["Gap-check of the existing 305-note set against the ISE Flaps deck (2010-2024, 72 questions) and the Hoppe in-service review: Flaps"]
I = " [ASPS in-service rationale]"
XT = {}
BR = "!!PSU::Board.Recall::Flaps"; NF = "!!PSU::Needs.Figure::Flaps"
J45 = upd.tag("janis", 45); J78 = upd.tag("janis", 78); J90 = upd.tag("janis", 90); J39 = upd.tag("janis", 39)
IMG = lambda cap, f: cap + '<br><img src="' + f + '.png" style="width: 450px;">'

NEW = [
dict(t="Compared with the radial forearm flap, the main advantage of the superficial circumflex iliac perforator flap is its {{c1::donor site}}.",
     x="closes primarily in a hidden groin scar<br>harder to raise, with a smaller and shorter pedicle",
     a="The main advantage of the superficial circumflex iliac perforator-based (SCIP) flap over the radial forearm flap (RFF) is the improved donor site outcome. The SCIP flap can be primarily closed in most cases, whereas most RFF donor sites need a split skin graft to get closure. The SCIP flap is a more difficult flap to raise compared with the RFF, and also has a smaller diameter and length of pedicle."+I, tags=[BR]),
dict(t="In a jumping man five-flap plasty, the central flap reaches its final position by {{c1::Y to V advancement}}.",
     x="lateral limbs at 60 degrees to the central limb<br>used at the medial canthus, web spaces and axilla",
     a="In the jumping man or five flap plasty, the central flap is advanced through a Y to V method where the tip of the V is advanced into an incision made in the opposing tissue. Traditionally, the lateral limbs are designed with 60-degree angles to the central limb and the opposing limbs are designed more obtusely to prevent ischemia at the base."+I, tags=[BR]),
dict(t="During scalp flap advancement, the layer that must be released is the {{c1::galeal aponeurosis}}.",
     x="provides most of the resistance to advancement<br>scored in parallel at 1 cm intervals",
     a="During a scalp advancement flap, release of the galeal aponeurosis is important, as this layer provides the majority of resistance to scalp advancement. Often scoring of the galea is performed in parallel 1-cm intervals to provide adequate release."+I, j=IMG("Figure 39.1. Layers of the scalp and cranium.", "Janis_ch39_fig39.1"), xt=dict(j=J39), tags=[BR]),
dict(t="The lateral arm flap pedicle emerges between the {{c1::brachialis}} anteriorly and the {{c1::lateral head of the triceps}} posteriorly.",
     x="a 12 by 6 cm flap still allows primary donor site closure",
     a="The dominant pedicle is the posterior radial collateral artery. This vessel originates from the radial collateral artery which is a branch of the brachial artery in the upper arm and emerges between the brachialis muscle anteriorly and the lateral head of the triceps posteriorly to supply the skin and soft tissue of the lateral arm.<br>For most adult patients, a 12 x 6-cm flap can be harvested and still allow for primary donor site closure."+I, j=IMG("Figure 90.2. Reverse lateral arm flap (forearm flap) and lateral arm flap.", "Janis_ch90_fig90.2"), xt=dict(j=J90), tags=[BR]),
dict(t="Anterolateral thigh flap perforators are {{c1::musculocutaneous}} through the vastus lateralis in the majority of cases.",
     x="a cuff of vastus lateralis taken with the perforators maximizes perfusion",
     a="Although classically thought of as providing septocutaneous perforators between the rectus femoris and the vastus lateralis muscle, increased familiarity with this flap and critical anatomical evaluation have shown that its perforators are primarily musculocutaneous through the vastus lateralis in the majority of cases. Once musculocutaneous perforators are found, it may be safer to harvest a cuff of vastus lateralis muscle with the perforators to maximize perfusion."+I, tags=[BR]),
dict(t="The fibula flap skin paddle is supplied by {{c1::septocutaneous}} perforators of the peroneal artery through the {{c2::posterior intermuscular septum}}.",
     x="peroneal septocutaneous perforators supply 95.8% of skin paddles",
     a="The blood supply for the fibula flap skin paddle used for reconstruction arises from septocutaneous perforators from the peroneal artery that traverse the posterior intermuscular septum.<br>While a majority (95.8%) of the skin paddles receive their blood supply from the peroneal septocutaneous perforators, a few receive vascular contribution from both peroneal and posterior tibial systems."+I, j=IMG("Soft tissue availability is very good; vascularized skin islands based on peroneal artery perforators. [Janis Ch. 45]<br>Figure 45.1. Free fibula flap.", "Janis_ch45_fig45.1"), xt=dict(j=J45), tags=[BR]),
dict(t="The fibula free flap provides up to {{c1::25 cm}} of bone.",
     x="donor morbidity: weak great toe flexion, claw toe, weakened dorsiflexion",
     a="The fibula free flap is commonly used for mandibular reconstruction because of the availability of up to 25 cm of bone. Common motor morbidity includes impaired flexor hallucis longus (FHL) function. As a result of loss of the FHL and decreased opposition to the long toe flexors, claw toe deformity and weakened dorsiflexion are also common."+I, j=IMG("Pedicle length: 6-10 cm. Average useable bone length: 24.4 cm (men), 22.6 cm (women). [Janis Ch. 45]<br>Figure 45.1. Free fibula flap.", "Janis_ch45_fig45.1"), xt=dict(j=J45), tags=[BR]),
dict(t="The iliac crest osteocutaneous flap is based on the {{c1::deep circumflex iliac}} artery.",
     x="arises from the external iliac artery<br>ascending branch: carries a portion of internal oblique muscle",
     a="The deep circumflex iliac artery arises from the external iliac artery and is the blood supply to the iliac crest osteocutaneous flap. A portion of the internal oblique muscle, based on the ascending branch of the deep circumflex iliac artery, can also be included with this flap."+I, j=IMG("Free iliac crest bone flap. Blood supply: Deep circumflex iliac artery (DCIA). Pedicle length: 5-7 cm. Usable bone length: 14-16 cm. [Janis Ch. 45]<br>Figure 45.2. Free iliac crest bone flap.", "Janis_ch45_fig45.2"), xt=dict(j=J45), tags=[BR]),
dict(t="An abnormal {{c1::Allen test}} is a major contraindication to the radial forearm flap.",
     x="sign of insufficient ulnar artery flow to the hand",
     a="The osteocutaneous radial forearm free flap (OCRFFF) is based on the radial artery, one of the major sources of blood to the hand. An abnormal Allen test is a sign of insufficient ulnar artery blood flow and would be a major contraindication to utilizing this flap."+I, tags=[BR]),
dict(t="No more than {{c1::one-third to one-half}} of the radius thickness is harvested with an osteocutaneous radial forearm flap.",
     x="avoids iatrogenic radius fracture<br>up to 10 cm or more of bone length",
     a="Many authors have reported safely harvesting up to 10 cm or more of bone length. The thickness of the bone is also a limitation and it is recommended that no more than one-third to one-half of the bone thickness be harvested to avoid an iatrogenic radial fracture, even when the remaining bone is prophylactically plated and/or bone grafted."+I, tags=[BR]),
dict(t="The groin flap is based on the {{c1::superficial circumflex iliac}} artery.",
     x="axis parallel to and 3 cm below the inguinal ligament<br>maximum reliable width 10 cm",
     a="The superficial circumflex iliac artery (SCIA) is the dominant pedicle for free or pedicled, fasciocutaneous groin flaps. The long axis of the flap is centered over a line parallel and 3 cm inferior to the inguinal ligament, with a maximum reliable width of 10 cm."+I, tags=[BR, NF]),
dict(t="The temporoparietal fascia flap is supplied by the {{c1::superficial temporal}} artery.",
     x="thin fascial flap for gliding surfaces over denuded tendons or exposed joints",
     a="The temporoparietal fascial flap is supplied by the superficial temporal artery. This flap is particularly useful in reconstruction of gliding surfaces with denuded tendons or exposed joints."+I, tags=[BR, NF]),
dict(t="A dog ear at the pivot point of a scalp rotation flap is managed by {{c1::observation}}.",
     x="most resolve over time<br>excision raises the length-to-width ratio and compromises flap blood supply",
     a="The most appropriate next step in management is observation. The temptation to excise should be resisted, as most of these dog ears resolve over time. Excision would only increase the length-to-width ratio and compromise blood supply to the flap."+I, tags=[BR]),
dict(t="Flap thrombosis in a patient recently given heparin warrants a {{c1::platelet count}} to look for heparin-induced thrombocytopenia.",
     x="occurs in up to 3-5% of patients on heparin<br>about 20% of those have thrombotic events",
     a="The most appropriate test is a platelet count to determine the possibility of heparin-induced thrombocytopenia (HIT) with thrombosis. This immune-mediated complication can occur in up to 3 to 5% of patients on heparin therapy. Approximately 20% of patients with HIT will have thrombotic events with potentially devastating consequences: 30% mortality and 30% limb loss."+I, tags=[BR]),
dict(t="Heparin-induced thrombocytopenia is presumed with a {{c1::30%}} fall in platelet count plus any thrombosis in a patient receiving heparin.",
     a="A 30% decrease in baseline platelet count combined with any form of thrombosis in a patient receiving heparin should be considered heparin-induced thrombocytopenia and thrombosis until proven otherwise."+I, tags=[BR]),
dict(t="Heparin-induced thrombocytopenia is caused by IgG antibodies against complexes of heparin and {{c1::platelet factor 4}}.",
     a="The pathogenesis of HIT involves the formation of multimolecular complexes between heparin and platelet factor 4. In some patients, immunoglobulin G-class antibodies are generated against the heparin: platelet factor 4 complexes. This results in potent platelet activation, platelet aggregation, and a marked increase in thrombin generation."+I, tags=[BR]),
dict(t="The essential step in treating heparin-induced thrombocytopenia is {{c1::stopping all heparin}}, including line flushes.",
     x="then an alternative anticoagulant such as argatroban until platelets return to baseline",
     a="The most essential element in the treatment of heparin-induced thrombocytopenia and thrombosis remains discontinuation of all heparin, including heparin line flushes, subcutaneous heparin, and heparin-coated indwelling catheters. Starting alternative anticoagulant therapy (eg, danaparoid sodium, lepirudin, or argatroban) as soon as there is a strong clinical suspicion of HIT is advocated. This should be continued until platelet levels have returned to baseline."+I, tags=[BR]),
dict(t="In sickle cell disease, flap perfusion is compromised by {{c1::sludging}} within the vessel lumen.",
     a="Abnormally elevated rheologic factors associated with hematologic disorders such as sickle cell disease can seriously compromise perfusion. This usually happens in the form of sludging within the vessel lumen, causing flap compromise."+I, tags=[BR]),
dict(t="W-plasty and geometric broken line closure are best indicated for scars that {{c1::cross the relaxed skin tension lines}}.",
     x="also over convex or concave surfaces<br>disadvantage: healthy tissue is removed on both sides of the scar",
     a="The W-plasty and geometric broken line closure (GBLC) techniques are commonly used for scar revisions and are best indicated for scars that cross the relaxed skin tension lines (RSTL) to redirect portions of the scar. Because of the flexibility these scars have, they are also indicated over convex or concave surfaces. The main disadvantage of the W-plasty and GBLC procedures is the need to remove a significant amount of healthy tissue on either side of the scar to be revised."+I, tags=[BR]),
dict(t="A W-plasty is a regular pattern of interdigitating triangular {{c1::advancement}} flaps.",
     a="The W-plasty was first described by Borges in 1953. The repair involves a regular pattern of interdigitating triangular advancement flaps. This repair allows for the scar to have an accordion-like effect secondary to the broken line configuration."+I, tags=[BR]),
dict(t="A dorsal thumb defect with exposed tendon lacking paratenon is covered with a {{c1::first dorsal metacarpal artery}} flap.",
     x="exposed tendon without paratenon: classic contraindication to skin grafting<br>donor site is back grafted",
     a="The residual defect includes exposed extensor tendon without paratenon. In the scenario described, a first dorsal metacarpal artery pedicled skin flap is used to reconstruct the thumb defect with the need for back grafting of the donor site. Skin grafting, whether split- or full-thickness, is not a reliable option in this patient because of the exposed tendon without paratenon. It is important to note that this is a classic contraindication to skin grafting."+I, j=IMG("First dorsal metacarpal artery flap (kite flap): commonly used for reconstruction of soft-tissue defects of the thumb. Pedicled island flap based on the first dorsal metacarpal artery, a branch from the dorsal carpal branch of the radial artery. [Janis Ch. 78]<br>Figure 78.11. First dorsal metacarpal artery flap.", "Janis_ch78_fig78.11"), xt=dict(j=J78), tags=[BR]),
dict(t="The main advantage of an arterialized venous flap is that no {{c1::major artery}} is sacrificed at the donor site.",
     x="thin fasciocutaneous flap for hand defects",
     a="Arterialized venous free flaps are thin fasciocutaneous flaps that are useful in reconstructing defects of the hand. The main advantage of an arterialized venous flap is the ease of harvesting a thin flap without the need to sacrifice a major artery at the donor site."+I, tags=[BR]),
]

UPD = {
 "uy8u$ZYQrm": dict(add=dict(a="A 30-degree angle is equal to a 25% increase in length, a 45-degree angle is equal to a 50% increase in length, a 75-degree angle is equal to a 100% increase in length, and a 90-degree angle is equal to a 120% increase in length."+I), tags_add=[BR]),
 "JSzad>DTw5": dict(add=dict(a="The most commonly used angle is 60 degrees, giving a 75% increase in length. To prevent undue tension, angles greater than 60 degrees should be avoided."+I), tags_add=[BR]),
 "n1tLtXevzN": dict(add=dict(a="A central limb of the Z-plasty is drawn parallel to the line of maximal tension, and subsequent limbs are drawn anywhere from 30 to 90 degrees from this. Wider angles give greater scar elongation at the expense of greater transverse tension."+I), tags_add=[BR]),
 "NPo+TlvVqL": dict(add=dict(a="The sartorius muscle classically has a type IV Mathes-Nahai vascular anatomy, which may limit its arc of rotation. For this reason, it is important to preserve as many segmental pedicles as possible when transferring this flap."+I), tags_add=[BR]),
 "4yyHHIbPsq": dict(add=dict(a="A prelaminated flap is an axial flap that is modified with the addition of various grafts (e.g., skin, mucosa, cartilage, bone), re-creating the missing tissues at the donor site prior to flap transfer."+I), tags_add=[BR]),
 "kTD1rRtU/Y": dict(add=dict(a="The rectus abdominis muscle is a Mathes and Nahai classification Type III muscle."+I), tags_add=[BR]),
 "PR5EiSXmWy": dict(add=dict(a="The latissimus dorsi muscle is a Mathes-Nahai Type V flap, with the main blood supply from the thoracodorsal artery and vein, and secondary segmental pedicles from the posterior intercostal and lumbar perforators."+I), tags_add=[BR]),
}
UPD["yKeZ7U71kl"] = dict(add=dict(j=IMG("Reverse lateral arm flap. Blood supply: Radial recurrent artery when based distally. [Janis Ch. 90]<br>Figure 90.2. Reverse lateral arm flap (forearm flap) and lateral arm flap.", "Janis_ch90_fig90.2")), tags_add=[J90])
DUP_OK = []
NOTES = [
 "Gap-check only: the chapter already had 305 notes from Grabb, Janis and Michigan. All 72 questions in the in-service Flaps deck were checked against the whole collection; 22 facts were missing and were added, and seven existing notes received their in-service rationale.",
 "Most named-flap anatomy in the Flaps deck (trapezius, gracilis, medial plantar, reverse sural, medial femoral condyle, posterior interosseous, omentum, propeller) was already carded under chapters 7, 108 and 110 and was left alone.",
 "In-service figures for anterolateral thigh flap size differ from the existing cards (8 by 25 cm with primary closure, flaps to 35 by 25 cm described); both are already on separate cards and were not changed.",
 "Four Janis figures were cropped for the new flap-anatomy cards (free fibula 45.1, iliac crest 45.2, first dorsal metacarpal artery flap 78.11, lateral arm 90.2); the scalp-layers figure already in the collection went on the galea card. The groin flap and temporoparietal fascia cards have no figure in Grabb, Janis or Michigan and are tagged Needs.Figure::Flaps.",
]

# ================= figure rerun (Card Instructions v15, section U.9), 2026-10-10: figures and tables only =================
# Pass 1: Grabb 4, Janis 4-5, Michigan 4-5 and Neligan V1 ch 23-24. Later passes add Flaps, Review of PRS, PRS Essentials,
# Operative Techniques, figures from outside the scope and generated diagrams. Keys used in ASSIGN that are not yet in K
# are dropped, so each pass builds; the final pass has every key.
import figrun, json as _json
_TB = '<table border="1" cellpadding="3" style="border-collapse:collapse;">'
def _row(cells, th=False):
    t = "th" if th else "td"
    return "<tr>" + "".join(f"<{t}>{c}</{t}>" if not isinstance(c, tuple) else f"<{t} colspan=\"{c[1]}\">{c[0]}</{t}>" for c in cells) + "</tr>"
def _tbl(cap, head, rows, foot="", head2=None):
    h = _row(head, True) + (_row(head2, True) if head2 else "")
    return f"<b>{cap}</b><br>" + _TB + h + "".join(_row(r) for r in rows) + "</table>" + (f"<br>{foot}" if foot else "")
def _fig(cap, file, w=450): return f'{cap}<br><img src="{file}" style="width: {w}px;">'
K = {}
def _k(key, col, cap, file, w=450, tags=()):
    K[key] = (col, _fig(cap, file, w), file, list(tags))
def _t(key, col, html, ident, tags=()):
    K[key] = (col, html, ident, list(tags))
_GT = upd.grabb_tag(upd.ro(), 4)
_TJ4 = upd.tag("janis", 4); _TJ5 = upd.tag("janis", 5); _TM4 = upd.tag("michigan", 4); _TM5 = upd.tag("michigan", 5)
_TR26 = upd.tag("review", 26); _TPE6 = upd.tag("prs", 6)

# ---------- Grabb ch 4 (existing files are referenced by name; 4.2 is new) ----------
_k("G4_1", "g", "Figure 4.1. Early design and reconstruction of the nose using the Indian method, and inset of the forehead flap.", "GrabbSmith9_ch04_fig4.1.png", 450, [_GT])
_k("G4_2", "g", "Figure 4.2. Dermal plexus blood supply.", "GrabbSmith9_ch004_fig4.2.png", 450, [_GT])
_k("G4_3", "g", "Figure 4.3. Nasal reconstruction with an axially based nasolabial flap.", "GrabbSmith9_ch04_fig4.3.png", 450, [_GT])
_k("G4_4", "g", "Figure 4.4. Representation of the angiosome and perforasome concept; all of this skin is supplied by one angiosome and each color is one perforasome.", "GrabbSmith9_ch04_fig4.4.png", 450, [_GT])
_k("G4_5", "g", "Figure 4.5. Perforator types: purple, direct cutaneous; blue, musculocutaneous; green, septocutaneous.", "GrabbSmith9_ch04_fig4.5.png", 450, [_GT])
_k("G4_6", "g", "Figure 4.6. Mathes and Nahai classification of muscle vasculature.", "GrabbSmith9_ch04_fig4.6.png", 450, [_GT])
_k("G4_7", "g", "Figure 4.7. A reverse radial forearm flap based on retrograde flow across the palmar arch.", "GrabbSmith9_ch04_fig4.7.png", 450, [_GT])
_k("G4_8", "g", "Figure 4.8. A supercharged and turbocharged flap. Green, supercharging from an external blood supply; blue, turbocharging by connecting an inherent blood supply.", "GrabbSmith9_ch04_fig4.8.png", 450, [_GT])
_k("G4_9", "g", "Figure 4.9. An islandized thoracodorsal artery perforator flap for axillary reconstruction.", "GrabbSmith9_ch04_fig4.9.png", 450, [_GT])
_k("G4_10", "g", "Figure 4.10. Sixteenth-century depiction of a tubed flap from the arm to the nose.", "GrabbSmith9_ch04_fig4.10.png", 450, [_GT])
_k("G4_11", "g", "Figure 4.11. Computed tomographic angiography for deep inferior epigastric perforator planning.", "GrabbSmith9_ch04_fig4.11.png", 450, [_GT])
_k("G4_12", "g", "Figure 4.12. Indocyanine green angiography for flap evaluation.", "GrabbSmith9_ch04_fig4.12.png", 450, [_GT])
_k("G1_1", "g", "Figure 1.1. Reconstructive ladder demonstrating the concept of planning from simple to complex.", "GrabbSmith9_ch01_fig1.1.png", 450, [_GT])
# Grabb Table 4.1 typed from the page (p143-144). The Images column holds thumbnail pictures; their printed captions are reproduced.
_t("GT1", "g", _tbl("Table 4.1. Classification of flaps by movement type.", ["Flap Movement", "Subtypes", "Images"], [
 ["Rotation", "Rotation", "Figure 4.1 Rotation flap.<br>Figure 4.2 Rotation flap. A. Defect; B. Design of rotation flap; C. Inset and Closure."],
 ["Advancement", "V-to-Y<br>Keystone<br>Bipedicled", "Figure 4.3 V-to-Y advancement.<br>Figure 4.4 Karapandzic bilateral musculocutaneous advancement flaps. A. Defect; B. Advancement and inset."],
 ["Transposition", "Z-plasty<br>Rhomboid<br>Bilobed", "Figure 4.5 Z-plasty Transposition flaps.<br>Figure 4.6 Rhomboid transposition flap. A. Planned excision with flap marking; B. Defect with flap; C. Flap transposed and inset."]]),
 "Table 4.1. Classification of flaps by movement type.</b><br><table border=\"1\" cellpadding=\"3\" style=\"border-collapse:collapse;\"><tr><th>Flap Movement", [_GT])

# ---------- Janis ch 4 and 5 ----------
_JC = {1: "Cutaneous circulation.", 2: "The angiosomes of the source arteries of the body.", 3: "The six distinctive deep fascia perforators of Nakajima.",
 7: "Patterns of vascular anatomy of muscle.", 8: "Compound flaps classified by solitary or combined vascularity.",
 9: "Rectangular advancement flap; Burow triangles allow increased advancement and eliminate dog-ears.", 10: "V-Y advancement flap.",
 11: "Rotation flap, showing the pivot point, back-cut, and Burow triangle.", 12: "The effective length of a flap becomes shorter the farther the flap is rotated.",
 13: "Bilobed flap.", 14: "Z-plasty.", 15: "Double opposing semicircular flaps.", 16: "Rhomboid (Limberg) flap.",
 17: "Neurovascular island flap (Littler), a type of interpolation flap.", 18: "A new reconstructive ladder."}
for _n, _c in _JC.items(): _k(f"J4_{_n}", "j", f"Figure 4.{_n}. {_c}", f"Janis_ch04_fig4.{_n}.png", 450, [_TJ4])
_k("J4_4", "j", "Figure 4.4. The distinct deep fascial perforators of Nakajima can be considered more simply to be either direct or indirect perforators.", "Janis_ch004_fig4.4.png", 450, [_TJ4])
_k("J4_5", "j", "Figure 4.5. Different types of direct and indirect perforator vessels with regard to their surgical importance: direct perforator perforating the deep fascia only, indirect muscle perforator traveling through muscle before piercing the deep fascia, and indirect septal perforator traveling through the intermuscular septum before piercing the deep fascia.", "Janis_ch004_fig4.5.png", 450, [_TJ4])
_k("J4_6", "j", "Figure 4.6. Three types of venous flaps.", "Janis_ch004_fig4.6.png", 450, [_TJ4])
_J5C = {1: ("Common perforator flap of myocutaneous type, and the harvested perforator flap.", "Janis_ch05_fig5.1.png"),
 5: ("Perforasome concept; each perforator supplies its own vascular territory.", "Janis_ch05_fig5.5.png"),
 6: ("Zones of high perforator density, or hot spots.", "Janis_ch05_fig5.6.png"),
 7: ("Standardized muscle perforator nomenclature under the Canadian system, using the tensor fascia lata.", "Janis_ch05_fig5.7.png"),
 10: ("Propeller flap concept and propeller flap.", "Janis_ch05_fig5.10.png"), 11: ("Keystone flap.", "Janis_ch05_fig5.11.png"),
 2: ("Basic types of direct and indirect perforator vessels. 1, Direct perforator perforating the deep fascia only. 2, Indirect muscle perforator passing through muscle before piercing the deep fascia. 3, Direct septal perforator traveling between the intermuscular septum before piercing the deep fascia.", "Janis_ch005_fig5.2.png"),
 3: ("The classic six distinct types of deep fascia perforators originally described by Nakajima.", "Janis_ch005_fig5.3.png"),
 4: ("The angiosomes of the source arteries of the body.", "Janis_ch005_fig5.4.png"),
 8: ("Evolution in flap selection.", "Janis_ch005_fig5.8.png"),
 9: ("Common perforator flap donor site regions by source vessel territory. PAP, profunda femoris artery perforator; DIEA, deep inferior epigastric artery perforator; SIEA, superficial inferior epigastric artery.", "Janis_ch005_fig5.9.png")}
for _n, (_c, _f) in _J5C.items(): _k(f"J5_{_n}", "j", f"Figure 5.{_n}. {_c}", _f, 450 if _n != 4 else 300, [_TJ5])
# Janis tables, typed from the pages (p74, p77, p84, p90) and checked cell by cell
_t("JT41", "j", _tbl("Table 4.1. Theoretical gain in length of the central limb with various angles in Z-plasty.",
 ["Angle of Each Lateral Limb of Z-Plasty (Degrees)", "Theoretical Gain in Length of Central Limb (%)"], [["30", "25"], ["45", "50"], ["60", "75"], ["75", "100"], ["90", "120"]]),
 "Table 4.1. Theoretical gain in length of the central limb with various angles", [_TJ4])
_t("JT42", "j", _tbl("Table 4.2. Differences in blood flow regulation for skin and muscle.", ["", "Skin", "Muscle"], [
 [("<b>Neuronal Control</b>", 3)], ["Sympathetic vasoconstriction", "Most important", "Less important"],
 [("<b>Humoral Control</b>", 3)], ["Epinephrine", "Vasoconstriction", "Vasodilation"],
 [("<b>Metabolic Factors</b>", 3)], ["Autoregulation", "Important", "Most important"],
 [("<b>Physical Factors</b>", 3)], ["Temperature", "Important", "Not important"], ["Myogenic tone", "Less important", "More important"]]),
 "<b>Table 4.2. Differences in blood flow regulation for skin and muscle.</b>", [_TJ4])
_t("JT43", "j", _tbl("Table 4.3. Signs of arterial occlusion and venous congestion.", ["", "Arterial Occlusion", "Venous Congestion"], [
 ["Skin color", "Pale, mottled, bluish, or white", "Cyanotic, bluish, or dusky"], ["Capillary refill", "Sluggish", "Brisker than normal"],
 ["Tissue turgor", "Prunelike; turgor decreased", "Tense, swollen; turgor increased"], ["Dermal bleeding", "Scant amount of dark blood or serum", "Rapid bleeding of dark blood"],
 ["Temperature", "Cool", "Cool"]]), "Table 4.3. Signs of arterial occlusion", [_TJ4])
_t("JT51", "j", _tbl("Table 5.1. Pros and cons of perforator and muscle flaps.", ["", "Perforator Flaps", "Muscle Flaps"], [
 ["Accessibility", "+", "–"], ["Anatomic anomalies", "–", "+"], ["Availability", "+", "–"], ["Composite flaps", "+", "+"],
 ["Use in infected or irradiated wound", "+", "+"], ["Donor site morbidity", "–", "+"], ["Dynamic transfer", "–", "+"], ["Expendable", "+", "–"],
 ["Malleability", "–", "+"], ["Microsurgical tissue transfer", "=", "="], ["Reliability", "=", "="], ["Sensate", "+", "–"], ["Size", "+", "+"],
 ["Thinness", "+", "+"], ["Recovery time", "+", "–"], ["Fat necrosis", "–", "+"]],
 "+, Asset; –, detriment; =, no significant difference; ±, variable.<br>(Adapted from Weinzweig J. Plastic Surgery Secrets Plus. Philadelphia: Elsevier; 2010.)"),
 "Table 5.1. Pros and cons of perforator", [_TJ5])

# ---------- Michigan ch 4 and 5 ----------
_k("M4_1", "m", "Figure 4-1. Random pattern skin flap.", "Michigan_ch04_fig4-1.png", 450, [_TM4])
_k("M4_2", "m", "Figure 4-2. Reconstructive ladder.", "Michigan_ch04_fig4-2.png", 450, [_TM4])
_k("M4_3ABC", "m", "Figure 4-3. A, single-pedicled advancement flap with Burow triangles; B, V-Y advancement flap; C, rotation advancement flap.", "Michigan_ch04_fig4-3ABC.png", 450, [_TM4])
_k("M4_3D", "m", "Figure 4-3. D, rhomboid flap.", "Michigan_ch04_fig4-3D.png", 450, [_TM4])
_k("M4_4A", "m", "Figure 4-4. A, the standard Z-plasty.", "Michigan_ch04_fig4-4A.png", 450, [_TM4])
_k("M4_4B", "m", "Figure 4-4. B, percent length gained with the Z-plasty.", "Michigan_ch04_fig4-4B.png", 450, [_TM4])
_k("M4_4C", "m", "Figure 4-4. C, multiple Z-plasties.", "Michigan_ch04_fig4-4C.png", 450, [_TM4])
_k("M4_5", "m", "Figure 4-5. Mathes and Nahai classification of fasciocutaneous flaps.", "Michigan_ch04_fig4-5.png", 450, [_TM4])
_k("M4_6", "m", "Figure 4-6. Mathes and Nahai classification of musculocutaneous flaps.", "Michigan_ch04_fig4-6.png", 450, [_TM4])
_k("M5_1", "m", "Figure 5-1. Standard markings for the transverse rectus abdominis musculocutaneous flap or DIEP flap markings at our institution.", "Michigan_ch005_fig5.1.png", 400, [_TM5])
_k("M5_2", "m", "Figure 5-2. Vascular anatomy of the anterolateral thigh (ALT) and anterior thigh musculature. The descending branch of the lateral circumflex femoral artery (LCFA) is the dominant vascular supply to the ALT flap in 57% to 100% of cases.", "Michigan_ch005_fig5.2.png", 400, [_TM5])
# Michigan Table 4-1: the HTML already in the collection, checked cell by cell against p53
_t("MT41", "m", '<b>Table 4-1. Z-plasty angles and theoretical gain in length of the central limb.</b><br><table border="1" cellpadding="3" style="border-collapse:collapse;"><tr><th>Angle of Z-plasty limbs (degrees)</th><th>Gain in length (%)</th></tr><tr><td>30</td><td>25</td></tr><tr><td>45</td><td>50</td></tr><tr><td>60</td><td>75</td></tr><tr><td>75</td><td>100</td></tr><tr><td>90</td><td>120</td></tr></table>', "Table 4-1.", [_TM4])
_t("MT42", "m", _tbl("Table 4-2. Workhorse fasciocutaneous flap.", ["Name", "Class", "Arc of rotation (pedicled)", "Maximum size (cm)", "Pedicle", "Sensory nerve"], [
 ["Anterolateral thigh flap", "Type C", "Hip, thigh, groin, lower abdomen, perineum", "18 × 25", "Lateral circumflex femoral (descending branch)", "Lateral femoral cutaneous"],
 ["Groin flap", "Type A", "Abdominal wall, perineum, hand, forearm", "25 × 10", "Superficial circumflex iliac", "Lateral cutaneous of T12"],
 ["Lateral arm flap", "Type B", "Anterior, posterior shoulder", "15 × 8", "Posterior radial collateral", "Posterior brachial cutaneous"],
 ["Posterior interosseus flap", "Type B", "Elbow, antecubital fossa, proximal volar forearm", "18 × 8", "Posterior interosseus", "Medial and dorsal antebrachial cutaneous"],
 ["Radial forearm flap", "Type B", "Anterior, posterior forearm, elbow, upper arm", "10 × 40", "Radial", "Medial and lateral antebrachial cutaneous"],
 ["Reverse sural flap", "Type A", "Foot, heel, ankle, inferior one-third lower leg", "8 × 12", "Median superficial sural (via peroneal perforators)", "Sural"],
 ["Scapular/parascapular flap", "Type B", "Shoulder, axilla, thoracic wall", "20 × 7", "Circumflex scapular (transverse and descending branches, respectively)", "Intercostals (3–5)"],
 ["Temporoparietal fascia flap", "Type A", "Ear, ipsilateral face, floor of mouth", "12 × 9", "Superficial temporal", "Auriculotemporal"]]), "Table 4-2.", [_TM4])
_t("MT43", "m", _tbl("Table 4-3. Workhorse musculocutaneous flaps.", ["Name", "Class", "Arc of rotation (pedicled)", "Maximum size (cm)", "Dominant pedicle(s)", "Regional artery", "Minor pedicles", "Sensory or motor nerves"], [
 ["Gastrocnemius (medial and lateral) flap", "Type I", "Suprapatellar, knee, upper one-third of tibia", "20 × 8", "Medial and lateral sural", "Popliteal", "None", "S: saphenous, sural<br>M: tibial"],
 ["Gracilis flap", "Type II", "Groin, perineum, vagina, anus, ischium", "6 × 24", "Medial femoral circumflex (ascending branch)", "Profunda femoris", "Branches of superficial femoral", "S: anterior femoral cutaneous, obturator<br>M: obturator"],
 ["Gluteus maximus flap", "Type III", "Sacrum, ischium", "24 × 24", "Superior and inferior gluteal", "Internal iliac", "None", "S: L1–S3<br>M: inferior gluteal"],
 ["Latissimus dorsi flap", "Type V", "Neck, occiput, parietal scalp, face, chest, abdomen, upper arm, elbow", "25 × 35", "Thoracodorsal", "Subscapular", "1. Perforators off of posterior intercostals<br>2. Perforators off of lumbar artery", "S: intercostals<br>M: thoracodorsal"],
 ["Pectoralis major flap", "Type V", "Lower 1/2 face, neck, chest, neck, upper arm", "15 × 23", "Thoracoacromial", "Subclavian", "1. Pec branch of lateral thoracic<br>2. Internal mammary perforating vessels through first to sixth intercostal spaces<br>3. Perforating branches of fifth, sixth, and seventh intercostal arteries", "S: intercostals (2–7)<br>M: medial and lateral pectoral"],
 ["Rectus abdominis flap", "Type III", "Anterior thorax, inferior trunk, groin, perineum", "25 × 6", "Superior and inferior epigastric", "Sup: internal mammary<br>Inf: external iliac", "None", "S: intercostals (7–12)<br>M: intercostals (7–12)"],
 ["Soleus flap", "Type II", "Middle and lower 1/3 of leg", "8 × 28", "1. Prox 2 branches of post-tibial artery<br>2. Prox 2 branches of peroneal artery", "", "Segmental branch off post-tibial", "S: none<br>M: posterior tibial, medial popliteal"],
 ["Trapezius flap", "Type II", "Posterior skull, cervical and thoracic vertebral column, midface and neck", "20 × 8", "Transverse cervical artery (ascending and descending branches)", "Thyrocervical trunk (80%) or subclavian (20%)", "Dorsal scapular artery", "S: third and fourth cervical nerves and posterior cutaneous branch of intercostal<br>M: spinal accessory (XI)"]]), "Table 4-3.", [_TM4])
_t("MT51", "m", _tbl("Table 5-1. Commonly used perforator flaps.", ["Flap", "Ease of dissection", ("Common uses", 2), "Additional tissue that can be harvested", "Contour", "Donor site morbidity", "Surface area", "Vascular pedicle"], [
 ["Deep inferior epigastric artery perforator (DIEAP) flap", "Easy", "Breast reconstruction, large soft tissue defects", "Groin, abdomen coverage", "Muscle", "Bulky", "Minimal", "Large", "Large, long"],
 ["Superficial inferior epigastric artery perforator (SIEAP) flap", "Variable", "Breast reconstruction, extremity reconstruction", "Groin coverage, staged upper extremity", "No", "Bulky", "Minimal", "Large", "Variable"],
 ["Superior gluteal artery perforator (SGAP) flap", "Moderate", "Breast reconstruction", "Sacral and lumbar coverage", "Muscle", "Bulky", "Moderate", "Limited", "Large, short"],
 ["Inferior gluteal artery perforator (IGAP) flap", "Difficult", "Breast reconstruction", "Ischial and perineal coverage", "Muscle", "Bulky", "Limited", "Limited", "Moderate, short"],
 ["Anterior lateral thigh (ALT) flap", "Moderate", "Large soft tissue defects", "Thigh, abdomen, perineum coverage", "Muscle, fascia", "Moderate", "Moderate", "Large", "Large, long"],
 ["Anterior medial thigh (AMT) flap", "Variable", "Large soft tissue defects", "Thigh and perineum coverage", "Muscle", "Moderate", "Moderate", "Moderate", "Small, short"],
 ["Tensor fascia lata (TFL) flap", "Difficult", "Large soft tissue defects", "Thigh, groin, lower abdomen coverage", "Muscle, fascia", "Moderate", "Moderate", "Moderate", "Moderate length and caliber"],
 ["Thoracodorsal artery perforator (TDAP) flap", "Easy", "Large soft tissue defects, breast reconstruction", "Breast and axillary reconstruction", "Muscle, bone", "Moderate", "Limited", "Large", "Large, long"],
 ["Posterior tibial artery perforator (PTAP) flap", "Easy", "Thin contour", "Lower extremity", "No", "Thin", "Minor", "Small", "Small, short"]],
 head2=["", "", "Free flap", "Pedicled flap", "", "", "", "", ""]), "Table 5-1.", [_TM5])

# ---------- Neligan 5e Vol 1, ch 23 (vascular territories) and ch 24 (flap classification and applications); col 12, no cross-tag namespace ----------
_NC = {
 "23.1": "Schematic representation of the arterial supply and venous drainage of the capillary bed.",
 "23.10": "Map of the arterial perforators of 0.5 mm diameter or more, which are color-coded to correspond to the underlying parent arteries and course with the associated perforating veins. They provide the basis for perforator flaps.",
 "23.11": "Schematic illustration of direct and indirect cutaneous vessels. D, Dermis; DC, direct cutaneous; DF, deep fascia; M, muscle; MC, musculocutaneous; SA, source artery; SC, septocutaneous; SF, superficial dermis.",
 "23.13": "(A) Arterial and (B) venous studies of the anterior torso.",
 "23.15": "The neurovascular patterns found in the integument.",
 "23.17": "Classification of muscle on the basis of nerve supply.",
 "23.18": "Schematic diagram (left) of (A) type I (latissimus dorsi), (B) type II (deltoid), (C) type III (gastrocnemius), and (D) type IV (rectus abdominis) muscles to match radiograph (right) of each muscle.",
 "23.22": "The technique by which the angiosomes were defined.",
 "23.23": "The angiosomes of the source arteries of the body.",
 "23.24": "The venosomes of the body.",
 "23.25": "Individual perforator angiosome and relationship between different perforators of a source artery.",
 "23.26": "The cutaneous perforators of the forearm, color-coded to match the angiosomes.",
 "23.29": "Cross-sectional studies of the forearm at the level of (A) the head of the radius, (B) insertion of the pronator teres, and (C) mid-forearm, showing the angiosomes of the forearm.",
 "23.30": "Vascular territories of the lower leg. The colored circles represent cutaneous perforators emerging from the deep fascia and depict relative size of the vessels.",
 "23.33": "(A–C) Vascular territories of the lower leg. Anterior view of the leg with cross-sections at three levels, viewed distally.",
 "23.34": "Fresh cadaver lead oxide arterial study of the lateral (A) and anterior (B) view of the composite skin and superficial musculoaponeurotic system (SMAS) unit in the head and neck.",
 "23.35": "(A) Lead oxide arterial study of the blood supply of the ear and adjacent tissues. Note the arcades formed between the superficial temporal and posterior auricular arteries, highlighted with arrows.",
 "23.37": "(A–D) The angiosomes of the head and neck.",
 "23.40": "Dotted line through choke connecting vessels of a large acromiothoracic perforator to define its anatomic territory.",
 "23.44": "Schematic diagrams of (A) the basic venous module, (B) its modified arrangement in different areas, and (C) how these modules interconnect to form a continuous network.",
 "23.45": "Top: Schematic diagram of the integument and underlying muscle (shaded) in a limb illustrating the superficial (S) and deep (D) venous systems with their interconnecting network.",
 "23.47": "Doppler probe for the design of skin flaps. The handheld Doppler can be used to identify cutaneous perforators for the design of skin flaps.",
 "23.48": "Use of computed tomography angiography (CTA) in the planning of deep inferior epigastric artery perforator flaps.",
 "23.49": "Some of the large axial cutaneous flaps that have been used or are available based on specific perforating arteries and their accompanying perforating veins, as defined by radiographic studies of the integument.",
 "23.50": "Propeller flap. (A) The flap is likened to the blades of a propeller. (B) The flap is designed based on the largest adjacent uninjured perforator to the wound; a = b + c + 1 cm. (C) The flap is elevated based on the perforator.",
 "23.51": "Perforator vascular territories of the human body.",
 "23.52": "Perforator flap nomenclature.",
 "23.53": "Diagrammatic representation of the same flap raised with and without a surgical delay to illustrate the necrosis line and the changes in the choke vessels.",
 "23.54": "Arteriogram of control (left) and delayed (right) rectus abdominis muscles of a dog 7 days postoperatively. Note the dilated choke vessels in the delayed flap by ligation of the deep inferior epigastric artery (arrow).",
 "23.55": "Arteriogram of control (left) and delayed (right) rectus abdominis muscle of a dog 12 weeks after re-anastomosis of the previously ligated deep inferior epigastric artery (arrow).",
 "23.56": "Time sequence of delay. Immediately after the surgical elevation of a flap, the overall vascular diameter is reduced by vasoconstriction.",
 "24.1": "(A) Advancement flap. (B) Rotation flap.",
 "24.2": "Keystone flap. (A,B) A keystone flap is a curvilinear-shaped trapezoidal-design flap essentially being two V–Y advancement flaps along the long axis of the flap.",
 "24.3": "Updated modified “atomic system” with “six Cs” of flap characteristics.",
 "24.4": "Example of a gracilis muscle flap.",
 "24.5": "Example of a musculo-fascio-cutaneous flap including the gracilis muscle and the combined skin and fascia.",
 "24.6": "Example of flap from the upper medial thigh, supplied only with a perforator without the gracilis muscle and the fascia.",
 "24.7": "Mathes–Nahai classification of muscle and musculocutaneous flaps.",
 "24.8": "Arc of muscle rotation (latissimus muscle).",
 "24.9": "Gluteus maximus segmental muscle transposition. (A) Superior half of gluteus maximus, arc to sacrum. (B) Inferior half of gluteus maximus muscle.",
 "24.10": "(A–E) Function-preserving muscle flap design.",
 "24.11": "(A,B) Pectoralis major muscle flap segmental transposition.",
 "24.12": "Tibialis anterior muscle flaps split for segmental transposition. (A) Segmental flap. (B) Posterior advancement. (C) Anterior turnover flap.",
 "24.13": "Mathes–Nahai classification of fascia/fasciocutaneous flaps.",
 "24.14": "Classification of fasciocutaneous flaps.",
 "24.15": "The six distinctive deep fascia perforators according to Nakajima and colleagues are indicated.",
 "24.16": "Evolution of the abdominal skin flap for breast reconstruction from transverse rectus abdominis muscle (TRAM) flap (A) to muscle-sparing TRAM (B) to deep inferior epigastic perforator (DIEP) flaps (C).",
 "24.17": "Each perforasome is linked with adjacent perforasomes by means of direct and indirect linking vessels.",
 "24.18": "Orientation of the perforators should be understood and utilized when designing flaps. The skin paddle orientation should be based on the direction of the linking vessels, which is axial in the extremities and perpendicular to the midline in the trunk.",
 "24.19": "Direction of perforator flow between articulations.",
 "24.20": "The different types of direct and indirect perforator vessels with regard to their surgical importance.",
 "24.21": "Layer of subcutaneous fat layer. Subcutaneous fat is divided into superficial fat layer with small fat lobule and deep fat layer with large fat lobule by superficial fascia.",
 "24.22": "One form of perforator-based local flap, the propeller flap, is an island flap that reaches the recipient site through an axial rotation.",
 "24.23": "Flap vascular connections to bone.",
 "24.24": "Deep circumflex iliac artery composite flap. (A) Marking. (B) Division of the external oblique aponeurosis and pedicle identification. (C) Division of the internal oblique. (D) Release of TFL. (E) Completion of dissection.",
 "24.25": "Independent vascularized segments of the scapula based on circumflex scapular and thoracodorsal pedicles.",
 "24.26": "An osteocutaneous flap with composition of radius bone, and attached fasciocutaneous flap is elevated based on the proximal radial artery and vein pedicle.",
 "24.27": "The calvarial osseous flap based on the superficial temporal artery with a segment of temporal fascia and muscle is elevated.",
 "24.28": "The genicular osseous–periosteal flap, also known as the medial femoral condyle flap, is based on the articular branch of the descending genicular artery and vein with periosteum and thin (0.5–1.0 mm) layer of outer cortical bone (A).",
 "24.29": "One of the most widely used bones, the fibula, has vascular supply from the peroneal artery, giving rise to multiple arcuate vessels along the fibula and a nutrient vessel in the mid-third of the fibula bone (A).",
 "24.30": "The extrinsic blood supply to the peripheral nerves consists of arteriae nervorum that rise directly from the perforating vessels (A).",
 "24.31": "The sural nerve flap, where an arterial supply such as the superficial sural artery, medial or lateral sural artery would be missing and the lesser saphenous vein would be arterialized.",
 "24.32": "Lymph node vascular supply, based on arterial inflow and venous outflow, should be elevated with the surrounding fat tissue.",
 "24.33": "A bipedicle flap is a flap with dual pedicle often used as a random pattern skin flap to cover the defect on the extremity or transabdominal bipedicle flap.",
 "24.34": "A flap based on the antegrade flow has a major pedicle that flows with the flap (A) but when the same flap has its orthograde pedicle ligated proximally, it becomes a flap based on the distal part of the major pedicle and the flow of the flap becomes reversed (B).",
 "24.35": "The reverse sural flap is elevated by ligating the sural artery and nerve proximally (A) and distally positioning the flap resulting in a reverse flow from the peroneal artery (B).",
 "24.36": "Supercharging is using an external power source to boost the engine’s performance (A). Turbocharging is using the engine’s exhaust for additional power, like using the same main vascular source to connect to an additional pedicle from the same flap (B).",
 "24.37": "The venous flap classification. Type I is a “through-and-along-valve” type which mimics similar blood flow as in a standard vein graft with a straight or Y-shaped pattern.",
 "24.39": "Standard delay flap modification. (A) Cutaneous territory of flap. (B) Delay incision. (C) Delay incision with partial distal flap elevation.",
 "24.40": "Compound flaps can be subdivided into solitary (composite) or combined types (conjoined and chimeric) based on primary source of vascularization.",
 "24.41": "The “conjoined flaps” are flaps with at least two anatomically distinct territories, each retaining their independent vascular supply but joined by means of some common physical boundary.",
 "24.42": "The “chimeric flaps” consist of multiple otherwise independent flaps that each have an independent vascular supply, but in turn all pedicles are linked to a larger common source vessel.",
 "24.43": "Chimeric flaps from the subscapular artery system.",
 "24.45": "Reconstructive ladder.",
 "24.46": "Reconstructive triangle.",
 "24.47": "The “reconstructive elevator” concept suggests the most appropriate floor from which to choose our reconstruction, based on the specific requirements of the patient, the wound and the circumstances.",
 "24.48": "The angiogram shows that the descending branches of the lateral femoral circumflex artery are the collateral vessels responsible for flow to the distal leg.",
 "24.49": "Using an available flap without changing position allows for a safe and faster surgery.",
 "24.50": "Vasoconstriction in surgical trauma and vascular damage in ischemia – reperfusion injury.",
 "24.51": "Pectoralis major flap. Standard arc to middle third of face.",
 "24.53": "Trapezius flap. Arc to face and anterior neck.",
 "24.57": "Various designs of superiorly pedicled TRAM flaps.",
 "24.59": "The LICAP flap is supplied by the lateral branch of the posterior intercostal artery found at the junction of the midaxillary line and the lower border of the corresponding rib.",
 "24.60": "Pectoralis major flap. (A) Standard flap to anterior mediastinum based on thoracoacromial pedicle. (B) Turnover arc to anterior mediastinum based on perforator vessels from internal mammary artery and associated veins.",
 "24.62": "Reconstructive zones of the abdomen.",
 "24.64": "The five zones of the abdomen are the periumbilical hub (green), the epigastric (red), left and right lateral (yellow), and infraumbilical (blue). They are shown with the preferred perforator flap for cutaneous coverage inscribed.",
 "24.66": "Rectus abdominis flap. (A) Arc to perineum. (B) Arc to internal pelvis.",
 "24.68": "Gastrocnemius flap. (A,B) Arc to knee and upper third of leg.",
 "24.70": "Soleus flap. (A,B) Arc to middle third of leg.",
 "24.71": "The propeller flap based on a single perforator can be elevated as a fasciocutaneous or a skin flap harvested above the fascia.",
 "24.72": "A patient is shown with a defect after sarcoma resection of the posterior aspect of the mid thigh. A perforator is mapped out using Doppler nearest to the defect (A).",
 "24.73": "The MSAP flap. The illustration shows that the first perforator is usually detected 8 cm from the midpoint of the popliteal crease within a distal half circle drawn with a 2 cm radius.",
 "24.74": "Flexor digitorum brevis flap. Arc to heel.",
 "24.75": "(Left) The common flaps that can be used to reconstruct an upper thoracic cervical defect include (A) the trapezius muscle flap and (B) the latissimus dorsi flap.",
 "24.77": "Gracilis flap. Arc of rotation to the perineum.",
 "24.79": "Gluteus maximus–gluteal thigh flap. (A) V–Y segmental muscle advancement (superior half of gluteus maximus muscle). Flap advancement for sacral coverage.",
 "24.82": "Angiosome of the buttock and the potential perforator flaps which can be used in this region.",
 "24.83": "(A) A patient with a pressure sore. After identifying a perforator near the defect, in this case an inferior gluteal artery perforator, the rest of the flap is designed based on the free-style principle and then rotated to cover the defect (B,C).",
 "24.84": "A line is drawn between the anterior superior iliac spine and superior lateral border of the patella on the donor thigh. The perforator branches are identified with Doppler near the midpoint of this line.",
 "24.85": "Descending branch of the lateral femoral circumflex artery is explored along with the perforator to the skin flap.",
 "24.86": "CT angiograms may help to choose the perforator with the best diameter and the least dissection of the muscular segment.",
 "24.87": "When a perforator is encountered, the caliber and location of the vessels are assessed and if possible should be maintained until the largest perforator can be selected.",
 "24.89": "Marking the anterior border of the latissimus dorsi muscle increases the possibility of including all perforators from this region.",
}
_NW = {"23.10": 500, "23.18": 500, "23.22": 500, "23.23": 500, "23.24": 500, "23.33": 500, "23.37": 500, "23.51": 500, "24.7": 500, "24.13": 400, "24.14": 500, "24.18": 400, "24.37": 350, "24.57": 400, "24.59": 350, "24.42": 500}
for _n, _c in _NC.items():
    _k("N" + _n.replace(".", "_"), "a", f"Neligan V1 Figure {_n}. {_c}", f"Neligan_V1_chV1-{_n.split('.')[0]}_fig{_n}.png", _NW.get(_n, 450))
# Neligan tables, typed from the pages (p455, p511, p513, p529, p544, p553) and checked cell by cell
_t("NT231", "a", _tbl("Neligan V1 Table 23.1. Classification of muscles based on their nerve supply.", ["Type I", "Type II", "Type III", "Type IV"], [[
 "Latissimus dorsi<br>Extensor indicis<br>Extensor pollicis longus<br>Abductor pollicis longus<br>Palmaris longus<br>Teres minor<br>Extensor hallucis longus<br>Plantaris<br>Popliteus",
 "Deltoid<br>Gluteus maximus<br>Trapezius<br>Vastus lateralis<br>Serratus anterior<br>Flexor carpi ulnaris<br>Biceps brachii<br>Brachialis<br>Flexor pollicis longus<br>Flexor hallucis longus<br>Pectineus<br>Adductor longus<br>Adductor brevis",
 "Gastrocnemius<br>Sartorius<br>Tibialis anterior<br>Flexor digitorum superficialis<br>Subscapularis<br>Teres major<br>Triceps<br>Extensor carpi ulnaris<br>Extensor digitorum longus<br>Gluteus medius<br>Gluteus minimus<br>Vastus medialis<br>Vastus intermedius<br>Peroneus longus<br>Soleus<br>Tibialis posterior",
 "Rectus abdominis<br>Levator scapulae<br>Internal oblique<br>Digastric<br>Erector spinae"]]), "Neligan V1 Table 23.1.")
_t("NT242", "a", _tbl("Neligan V1 Table 24.2. Perforator flap terminology.", ["Flap – abbreviation", "Flap – full name", "Nutrient artery"], [
 [("<b>Muscle perforator flaps</b>", 3)],
 ["DIEP", "Deep inferior epigastric perforator", "Deep inferior epigastric vessels"], ["TAP", "Thoracodorsal artery perforator", "Thoracodorsal vessels"],
 ["SGAP", "Superior gluteal artery perforator", "Superior gluteal vessels"], ["IGAP", "Inferior gluteal artery perforator", "Inferior gluteal vessels"],
 ["IMAP", "Internal mammary artery perforator", "Internal mammary vessels"], ["ICAP", "Intercostal perforator", "Intercostal vessels"],
 ["PLP", "Paralumbar perforator", "Paralumbar perforating vessels"], ["GP", "Gracilis perforator", "Medial circumflex femoris vessels"],
 ["TFLP", "Tensor fasciae latae perforator", "Transverse branch of the lateral circumflex femoris vessels"],
 ["ALTP", "Anterolateral thigh perforator", "Descending branch of the lateral circumflex femoris vessels"],
 ["AMTP", "Anteromedial thigh perforator", "Innominate branch of the descending branch of the lateral circumflex femoris vessels"],
 ["SAP", "Sural artery perforator", "Sural vessels"], ["PTAP", "Posterior tibial artery perforator", "Posterior tibial vessels"], ["ATAP", "Anterior tibial artery perforator", "Anterior tibial vessels"],
 [("<b>Septal perforator flaps</b>", 3)],
 ["RAP", "Radial artery perforator", "Radial vessels"], ["AP", "Adductor perforator", "Medial circumflex femoris vessels"],
 ["AMTP", "Anteromedial thigh perforator", "Innominate branch of the descending branch of the lateral circumflex femoris vessels (if perforator runs only in septum)"],
 ["ALTP", "Anterolateral thigh perforator", "Descending branch of the circumflex femoris lateralis vessels (if perforator runs only in the septum)"]],
 "From Blondeel PN, Van Landuyt KH, Monstrey SJ, et al. The “Gent” consensus on perforator flap terminology: preliminary definitions. Plast Reconstr Surg. 2003;112:1378–1383; quiz 1383, 1516; discussion 1384–1387."), "Neligan V1 Table 24.2.")
_t("NT243", "a", _tbl("Neligan V1 Table 24.3. Abdominal visceral flap classification.", ["Flap", "Type", "Circulation pattern", "Size"], [
 ["Colon", "Bowel", "Type I", "20–25 cm in length<br>Lumen diameter of 8 cm"],
 ["Jejunum", "Bowel", "Type I", "7–25 cm may be transferred on one pedicle<br>Lumen diameter of 3–5 cm"],
 ["Omentum", "Omentum", "Type III", "Variable; up to 40×60 cm"]]), "Neligan V1 Table 24.3.")
_t("NT244", "a", _tbl("Neligan V1 Table 24.4. Summary of currently available vascular-related imaging modalities for reconstructive surgeons.", ["", "CTA", "MRA", "HHD", "Thermography", "DU"], [
 ["Cost", "+++", "++++", "+", "+", "++"], ["Imaging speed", "++++", "+", "++++", "+++", "+++"], ["Learning curve", "", "", "+", "+", "+++"],
 ["Perforator imaging", "++", "++", "", "", "++++"], ["Flow physiology", "", "", "", "", "++++"], ["Depth of tissue information", "++++", "++++", "+", "+", "+++"]],
 "CTA, Computed tomography angiography; DU, duplex ultrasonography; HHD, hand-held Doppler; MRA, magnetic resonance angiography."), "Neligan V1 Table 24.4.")
_t("NT245", "a", _tbl("Neligan V1 Table 24.5. Flaps for abdominal reconstruction by location (zone).", ["Flaps", ("Zones", 4)], [
 ["Latissimus dorsi", "", "", "X", ""], ["Rectus abdominis", "", "", "", ""], ["Superiorly based", "X", "", "X", ""], ["Inferiorly based", "", "X", "", "X"],
 ["Advancement", "X", "X", "", ""], ["External oblique advancement", "", "", "", "X"], ["Tensor fascia lata", "", "", "", ""], ["Transposition", "", "X", "", "X"],
 ["Expansion", "X", "X", "X", "X"], ["Rectus femoris", "", "X", "", "X"]],
 "Modified from Mathes SJ, Steinwald PM, Foster RD, et al. Complex abdominal wall reconstruction: a comparison of flap and mesh closure. Ann Surg. 2000;232:586–596.",
 head2=["", "1 A", "1B", "2", "3"]), "Neligan V1 Table 24.5.")
_t("NT246", "a", _tbl("Neligan V1 Table 24.6. Regional flaps for posterior trunk midline defects.", ["Wound location", "Muscle flap"], [
 ["Cervical", "Trapezius muscle flap<br>Latissimus dorsi flap"],
 ["High thoracic<br>Small defect<br><br>Large defect", "<br>Trapezius muscle with split-thickness skin graft<br>Latissimus with skin island<br>Trapezius muscle (deep layer)"],
 ["Thoracic<br>Small defect<br><br><br>Large defect", "<br>Latissimus advancement flap<br>Reverse latissimus dorsi flap<br>Paraspinous turnover flap<br>Latissimus dorsi with skin island"],
 ["Thoracolumbar and low lumbar", "Latissimus dorsi with skin island<br>Unipedicled latissimus<br>Composite latissimus and gluteus maximus<br>Paraspinous turnover flap"]]), "Neligan V1 Table 24.6.")

# ---------- Flaps and Reconstructive Surgery 2e (Wei and Mardini): col 12, no cross-tag namespace ----------
_FC = {
 "1.1": "The reconstructive “ladder” or “elevator.” Both are really saying the same: do not merely use the simplest technique possible; use the simplest technique that will achieve optimal form and function.",
 "2.1": "The evolution of flaps has reflected a progression to better ensure the adequacy of their intrinsic circulation, beginning with the least reliable, nourished only via the subdermal plexus, and ultimately coming back again full circle to the subdermal vascular network “supercharged” by retained perforators.",
 "2.2": "The subtypes of fasciocutaneous flaps in Cormack and Lamberty’s classification schema differ according to the means of vascularization of the “fascial plexus.”",
 "2.3": "Mathes and Nahai’s tripartite system of fasciocutaneous flaps is based on the three major types of deep fascial perforators.",
 "2.4": "The six distinct deep fascia perforators according to Nakajima et al. A different type of fasciocutaneous flap can be sustained by each discrete type of perforator. S, source or “mother” vessel; F, deep fascia.",
 "2.5": "The deep fascia perforators of Nakajima et al. can be more simply considered to be either “direct” or “indirect” perforators. All perforators arise from the same source vessel (S) but only “indirect” perforators (dotted lines) first pass through another tissue intermediary (here depicted as muscle) before piercing the deep fascia.",
 "2.6": "The classic classification schema for muscle flaps by Mathes and Nahai is divided into five types, according to the predominant vascular pattern for that type muscle. D, dominant pedicle; M, minor; SS, secondary segmental; S, segmental.",
 "2.7": "Taylor’s alternative schema classified muscles according to the increasing complexity of their innervation, and concomitant diminished suitability for use as a dynamic muscle transfer. (A) Type I: single unbranched nerve entering muscle. (B) Type II: single nerve that branches just before entering muscle. (C) Type III: multiple branches from same nerve trunk. (D) Type IV: multiple branches from different nerve trunks.",
 "2.8": "Osseous flaps according to Serafin can be classified as either endosteal, where the blood supply directly enters the bone, usually via a nutrient foramen (left), or periosteal, which circumscribes the bone within the periosteum to eventually reach the bone indirectly.",
 "2.9": "Conjoined flaps have two subclasses distinguished by the distinctly different caliber of their source of vascularization.",
 "2.10": "Chimeric flaps can be stratified into three subclasses on the basis of either their intrinsic vasculature or whether prefabricated via a microanastomosis.",
 "2.11": "The “atomic system” that enumerates all known characteristics that are essential to fully describe any flap.",
 "3.1": "(A,B) Conventional and perforator-based workhorse flaps available in several regions of the body. Tissue types and some potential combinations that can be carried with the flaps are mentioned: B, bone; M, muscle; S, skin; F, fascia; Mu, mucosa.",
 "3.2": "(A) Although the bulk and contour of this latissimus dorsi muscle free flap used to cover the degloved plantar and posterior hindfoot was acceptable, the final appearance after the necessary skin graft was not ideal. (B) This can be compared with metachronous bilateral anterolateral thigh free flaps.",
 "3.3": "This scapular free flap was obviously too bulky for coverage of the dorsal foot subunit. A thin flap would have been a preferable choice to allow more immediate use of shoewear.",
 "3.4": "(A) A linear scar typical when primary closure of the anterolateral thigh free flap donor site is possible; (B) and the poor aesthetic result if a skin graft were necessary.",
 "3.5": "(A) Open left mid-tibia fracture with a large cavity surrounding the exposed bone (arrow); (B) undersurface of chimeric anterolateral (ALT) thigh free flap with two perforators (p), and a portion of vastus lateralis (VL) muscle that is separately supplied by the distal continuation (arrow) of the lateral circumflex femoral descending branch source vessel.",
 "26.14": "A conceptual diagram of the territory cones. Colored cones represent territories supplied by each branch arborized in the adipose tissue.",
 "27.2": "Kinking can result from having differing pedicle lengths.",
 "27.3": "End-to-side repair is advisable when there is a size discrepancy of more than 3:1.",
 "62.1": "The dominant cutaneous perforators emerging from the deep fascia, with different colors identifying their corresponding source arteries in the deep layers. Note their relationship to the intermuscular and the intramuscular septa.",
 "5.2": "Various algorithms in flap prefabrication.",
 "17.2": "Pectoralis major turnover with modifications. The muscle is turned over into the defect.",
 "15.6": "Free gracilis muscle transfer for smile restoration.",
 "16.3": "The pencil Doppler is used to monitor the arterial and venous signals following free flap reconstruction.",
 "13.15": "Anatomy of the dorsalis pedis artery.",
}
_FW = {"3.1": 450, "2.11": 500, "62.1": 500, "13.15": 500}
for _n, _c in _FC.items():
    _key = ("F" if _n.split(".")[0] in ("1", "2", "3", "26", "27", "62") else "FX") + _n.replace(".", "_")
    _k(_key, "a", f"Flaps Figure {_n}. {_c}", f"Flaps_ch{int(_n.split('.')[0]):03d}_fig{_n}.png", _FW.get(_n, 450))
# Flaps tables, typed from the page images (p57, p61-65, p68-69) and checked cell by cell
_FT_N = ["Ease of dissection", "Anatomic anomalies", "Potential for harvest as compound flap/component tissues that can be included", "Contour (thin → bulky)"]
_t("FT21", "a", _tbl("Flaps Table 2.1. The complete classification of a flap.", ["Primary characteristics", "Pedicled flap", "Free flap", "Secondary characteristics", "Pedicled flap", "Free flap"], [
 ["Circulation (blood supply)", "Direct vessels", "Direct vessels", "Contiguity (destination)", "Local", "Free flap"], ["", "Axial", "Axial", "", "Regional", ""], ["", "Septocutaneous", "Septocutaneous", "", "Distant", ""],
 ["", "Endosteal", "Endosteal", "Construction (flow)", "Unipedicled", "Orthograde flow"], ["", "Indirect vessels", "Indirect vessels", "", "Bipedicled", "Retrograde flow"],
 ["", "Myocutaneous", "Myocutaneous", "", "Orthograde flow", "Turbocharged"], ["", "Periosteal", "Periosteal", "", "Retrograde flow", "Supercharged"],
 ["Constituents (composition)", "Fasciocutaneous", "Fasciocutaneous", "", "Turbocharged", ""], ["", "Muscle/myocutaneous", "Muscle/myocutaneous", "", "Supercharged", ""],
 ["", "Visceral", "Visceral", "Conditioning (preparation)", "Delay", "Delay"], ["", "Nerve", "Nerve", "", "Tissue expansion", "Tissue expansion"], ["", "Bone", "Bone", "", "Prefabrication", "Prefabrication"],
 ["", "Cartilage", "Cartilage", "Conformation (geometry)", "Special configurations", "Tubed"], ["", "Other", "Other", "", "Tubed", "Combined flaps"], ["", "", "", "", "Combined flaps", ""]],
 "(Adapted from Cormack GC, Lamberty BGH. Alternative flap nomenclature and classification, the arterial anatomy of skin flaps, 2nd ed. Edinburgh: Churchill Livingstone; 1994. p. 514–22.)"), "Flaps Table 2.1.")
_t("FT31", "a", _tbl("Flaps Table 3.1. Comparison of attributes of the basic flap subtypes.", ["", "Bone", "Cutaneous non-perforator based", "Cutaneous perforator", "Intestine", "Muscle", "Toe"], [
 ["Ease of dissection", "Somewhat difficult", "Easy", "Difficult", "Requires laparotomy", "Easy", "Moderately difficult"],
 ["Anatomic anomalies", "Occasional", "Rarely important", "Expected", "Rare", "Rare", "Common"],
 ["Availability", "Always", "Always", "Usually", "Always", "Always", "Possible"],
 ["Potential for harvest as compound flap", "Sometimes", "Sometimes", "Always", "Never", "Usually", "Sometimes"],
 ["Contour (thin → bulky)", "N/A", "Variable", "Variable", "Moderate thickness", "Relatively thin", "N/A"],
 ["Potential for thinning", "No", "Secondarily", "Immediate", "No", "Yes", "No"],
 ["Donor site morbidity", "Potential", "If skin graft necessary", "If skin graft necessary", "Requires laparotomy", "Loss of function", "Potential, especially great toe"],
 ["Dynamic transfer", "No", "No", "No", "No", "Yes", "No"], ["Expendability", "Maybe", "Yes", "Yes", "Yes", "Maybe", "Maybe"],
 ["Reliability (blood supply)", "Usually good", "Can be precarious", "Usually good", "Always", "Best", "Sometimes"],
 ["Sensibility", "No", "Yes", "Yes", "No", "No", "Yes"], ["Surface area", "N/A", "Small", "Very large", "Moderate", "Large", "N/A"],
 ["Vascular pedicle caliber", "Large", "Variable", "Can be large", "Very large", "Large", "Large"],
 ["Vascular pedicle length", "Short", "Variable", "Exceedingly long", "Very long", "Medium", "Medium"],
 [("<b>When used as pedicled flap</b>", 7)],
 ["Arc of rotation", "Short", "Limited", "Wide", "N/A", "Wide", "N/A"], ["Reliability", "Usually good", "Can be precarious", "Usually good", "N/A", "Best", "N/A"],
 ["Need for supercharge", "Sometimes", "Usually not possible", "Sometimes", "N/A", "Not possible", "N/A"]], "N/A, not applicable."), "Flaps Table 3.1.")
_t("FT32", "a", _tbl("Flaps Table 3.2. Comparison of attributes of “workhorse” muscle-free and pedicled flaps.", ["", "Gracilis", "Gastrocnemius", "Gluteus", "Latissimus dorsi", "Pectoralis major", "Rectus abdominis", "Soleus", "Trapezius"], [
 ["Ease of dissection", "Easy", "Minimal difficulty", "Moderate difficulty", "Easy", "Easy", "Easy", "Minimal difficulty", "Moderate difficulty"],
 ["Anatomic anomalies", "Not important", "Not important", "No", "No", "Not important", "No", "Not important", "Sometimes"],
 [_FT_N[2], "Yes/skin", "Yes/skin, tendon", "Yes/skin, bone unusual", "Most versatile/ skin, rib, scapula bone", "Yes/skin, rib", "Yes/skin", "Not usually", "Yes/skin, scapula bone"],
 [_FT_N[3], "Moderately thin", "Moderately thick", "Thick", "Moderately thick", "Moderately thick", "Thin", "Moderately thick", "Thin"],
 ["Potential for thinning", "Yes", "Yes", "Yes", "No", "No", "Difficult due to inscriptions", "Yes", "No"],
 ["Dynamic transfer", "Best", "Pedicle transfer", "No", "Minimal value", "Minimal value", "Segmental innervation", "Pedicle transfer", "Yes, for shoulder"],
 ["Donor site morbidity", "None", "Some, if athletic", "Significant, if ambulatory", "Minimal", "Limited", "Can be significant", "Some, if athletic", "Possible, shoulder drop"],
 ["Surface area", "Narrow", "Moderate", "Small", "Largest", "Moderate", "Small", "Moderate", "Moderate"],
 ["Vascular pedicle caliber", "Moderate", "Moderate", "Large", "Large", "Moderate", "Large", "Small", "Moderate"],
 ["Vascular pedicle length", "Medium", "Medium", "Short", "Long", "Short", "Long", "Variable", "Medium"],
 [("<b>When used as pedicled flap</b>", 9)],
 ["Arc of rotation", "Moderate", "Limited", "Limited", "Great", "Great", "Wide", "Limited", "Great"],
 ["Reliability", "Very good", "Always", "Usually", "Always", "Very", "Usually", "Usually adequate", "Usually"],
 ["Need for supercharge", "No", "No", "No", "No", "No", "Possible", "No", "Possible"],
 ["Potential for harvest as distally based", "No", "Unusual", "No", "Yes, on secondary pedicles", "Yes, on secondary pedicles", "Yes, has two dominant pedicles", "Only if distal perforator present", "No"],
 ["Need for delay procedure", "No", "No", "No", "No", "Sometimes, if composite flap", "Sometimes, if composite flap", "No", "No"],
 ["Splitting into subportions", "Maybe", "No", "Yes", "Yes", "Yes", "No", "Yes", "Maybe"]]), "Flaps Table 3.2.")
_t("FT33", "a", _tbl("Flaps Table 3.3. Comparison of attributes of “workhorse” fasciocutaneous pedicled and free flaps.", ["", "Deltopectoral", "Groin", "Lateral arm", "Parascapular", "Radial forearm", "Scapular", "Temporoparietal"], [
 ["Ease of dissection", "Unusual", "Difficult", "Moderately difficult", "Easy", "Easy", "Easy", "Moderately difficult"],
 ["Anatomic anomalies", "Sometimes", "Major concern", "Minimal", "No", "No", "No", "Rarely"],
 [_FT_N[2], "Usually not", "Usually not", "Minimal/bone, tendon", "Excellent/ bone, muscle", "Minimal/bone, tendon", "Excellent/ bone, muscle", "Yes/bone, hair"],
 [_FT_N[3], "Medium thickness", "Usually bulky", "Medium thickness", "Usually thick", "Moderately thin", "Usually thick", "Very thin"],
 ["Potential for thinning", "Not immediate", "Not immediate", "Not immediate", "Not immediate", "No", "Not immediate", "No"],
 ["Donor site morbidity", "Disfiguring", "Most easily hidden", "Minimal", "Minimal", "Maximal", "Minimal", "Little"],
 ["Surface area", "Medium", "Maximum", "Small", "Long", "Medium", "Medium", "Small"],
 ["Vascular pedicle caliber", "Large", "Variable", "Medium", "Large", "Large", "Large", "Small"],
 ["Vascular pedicle length", "Variable", "Variable", "Medium", "Long", "Long", "Long", "Short"],
 [("<b>When used as pedicled flap</b>", 8)],
 ["Arc of rotation", "Medium", "Long", "Marginal", "Medium", "Moderate", "Medium", "Limited"],
 ["Reliability", "Moderate", "Unpredictable", "Good", "Good", "Good", "Good", "Moderate"],
 ["Need for supercharge", "No", "No", "No", "No", "Sometimes, especially if distally based", "No", "No"],
 ["Potential for harvest as distally based", "No", "Not usually", "Yes", "No", "Yes", "No", "Unusual"],
 ["Need for delay procedure", "Sometimes to extend length", "No", "No", "No", "No", "No", "No"]]), "Flaps Table 3.3.")
_t("FT34", "a", _tbl("Flaps Table 3.4. Comparison of attributes of “workhorse” perforator flaps.", ["", "ALT", "AMT", "DIEAP", "Freestyle", "IGAP", "PTAP", "SIEA", "SGAP", "TFL", "TDAP"], [
 ["Ease of dissection", "Moderate", "Depends on anatomy", "Easy", "Depends on anatomy", "Difficult", "Easy", "Depends on anatomy", "Moderate", "Difficult", "Easy"],
 ["Anatomic anomalies", "Can be compensated for", "Major concern", "Sometimes", "Depends on location", "Variable", "Minimal", "Major concern", "Not a problem", "Not usually", "Can be compensated for"],
 [_FT_N[2], "Yes/muscle, fascia", "Yes/muscle", "Yes/ muscle", "Depends on chosen perforator", "Yes/ muscle", "No", "No", "Yes/ muscle", "Yes/ muscle, fascia", "Yes/muscle, bone"],
 [_FT_N[3], "Moderate", "Moderate", "Very bulky", "Variable", "Extremely bulky", "Thin", "Very bulky", "Extremely bulky", "Moderate", "Moderate"],
 ["Potential for thinning", "Yes", "Yes", "Yes", "Variable", "Difficult", "No", "Possible", "Difficult", "Yes", "Possible"],
 ["Donor site morbidity", "Moderate", "Moderate", "Least", "Variable", "Limited", "Minor", "Least", "Somewhat", "Moderate", "Limited"],
 ["Surface area", "Large", "Moderate", "Huge", "Variable", "Limited", "Small", "Large", "Limited", "Moderate", "Large"],
 ["Vascular pedicle caliber", "Large", "Small", "Large", "Variable", "Moderate", "Small", "Variable", "Large", "Moderate", "Large"],
 ["Vascular pedicle length", "Long", "Short", "Long", "Short", "Short", "Short", "Variable", "Short", "Moderate", "Long"],
 [("<b>When used as pedicled flap</b>", 11)],
 ["Arc of rotation", "Wide", "Limited", "Large", "Limited", "Limited", "Limited", "Limited", "Limited", "Wide", "Wide"],
 ["Reliability", "Good", "Variable", "Great", "Good", "Moderate", "Good", "Unreliable", "Good", "Moderate", "Good"],
 ["Need for supercharge", "Sometimes, if distal-based", "No", "Possible", "No", "No", "No", "No", "No", "No", "No"],
 ["Need for delay procedure", "No", "No", "No", "No", "No", "No", "No", "No", "No", "No"]],
 "DIEAP, deep inferior epigastric artery perforator; SIEA, superficial inferior epigastric artery; SGAP, superior gluteal artery perforator; IGAP, inferior gluteal artery perforator; ALT, anterolateral thigh; AMT, anteromedial thigh; TFL, tensor fascia lata; TDAP, thoracodorsal artery perforator; PTAP, posterior tibial artery perforator."), "Flaps Table 3.4.")
_t("FT35", "a", _tbl("Flaps Table 3.5. Comparison of attributes of “workhorse” bone pedicled and free flaps.", ["", "Fibula bone with peroneal perforator flap", "Humerus bone with lateral arm flap", "Iliac bone with iliac flap", "Rib bone with pectoralis major flap", "Radius bone with radial forearm flap", "Scapula bone with scapular/parascapular flap", "Scapula bone with trapezius flap"], [
 ["Ease of dissection", "Easy", "Moderate", "Difficult", "Easy", "Moderate", "Moderate", "Moderate"],
 ["Anatomic anomalies", "No", "No", "Minimal", "No", "No", "Sometimes", "Sometimes"],
 [_FT_N[2], "Yes/muscle, skin", "Yes/fascia, tendon", "Yes/muscle", "Yes/skin", "Yes/fascia, tendon", "Yes/muscle", "Yes/skin"],
 [_FT_N[3], "Thin", "Moderate thickness", "Bulky", "Moderate thinness", "Thin", "Moderate thickness", "Thin"],
 ["Implant osseointegration", "Yes", "No", "Yes", "No", "Unlikely", "Maybe", "Maybe"],
 ["Donor site morbidity", "Limited", "Minor", "Sometimes significant", "Minimal", "Major", "Minimal", "Minimal"],
 ["Bone length", "Long", "Very short", "Moderate", "Minimal", "Short", "Short", "Short"],
 ["Vascular pedicle caliber", "Large", "Moderate", "Moderate", "Moderate", "Large", "Large", "Moderate"],
 ["Vascular pedicle length", "Moderate", "Moderate", "Moderate", "Minimal", "Long", "Long", "Minimal"],
 [("<b>When used as pedicled flap</b>", 8)],
 ["Arc of rotation", "Moderate", "Limited", "Very limited", "Large", "Moderate", "Large", "Moderate"],
 ["Reliability", "Best", "Somewhat", "Good", "Somewhat", "Moderate", "Very", "Somewhat"],
 ["Need for supercharge", "No", "No", "No", "No", "Possible, if distally based", "No", "No"],
 ["Potential for harvest as distally based", "Possible", "Possible", "No", "No", "Yes", "No", "No"],
 ["Need for delay procedure", "No", "No", "No", "No", "No", "No", "No"]]), "Flaps Table 3.5.")
_t("FT36", "a", _tbl("Flaps Table 3.6. Comparison of attributes for “workhorse specialized” tissue flaps.", ["", "Colon", "Glabrous skin", "Jejunum", "Joints", "Nail beds", "Toe"], [
 ["Ease of dissection", "Simple", "Not easy", "Easy", "Moderate", "Difficult", "Moderate"],
 ["Anatomic anomalies", "No", "Usually", "No", "Common", "No", "Common"],
 [_FT_N[2], "No", "No", "No", "Yes/bone, skin", "Yes/any part of toe", "Yes/any part of foot"],
 [_FT_N[3], "Bulky", "Thin", "Moderate thickness", "N/A", "N/A", "N/A"],
 ["Implant osseointegration", "N/A", "N/A", "N/A", "No", "N/A", "Yes"],
 ["Donor site morbidity", "Laparotomy needed", "Minimal", "Laparotomy needed", "Can be minimal", "Loss of nail", "First toe, yes; Second toe, minimal"],
 ["Bone length", "N/A", "N/A", "N/A", "Shorter", "Variable", "Short"],
 ["Vascular pedicle caliber", "Large", "Small", "Very large", "Large", "Small", "Large"],
 ["Vascular pedicle length", "Long", "Short", "Very long", "Medium", "Short", "Medium"],
 [("<b>When used as pedicled flap</b>", 7)],
 ["Arc of rotation", "Wide", "Limited", "Moderate", "N/A", "N/A", "N/A"], ["Reliability", "Good", "Moderate", "Good", "N/A", "N/A", "N/A"],
 ["Potential for harvest as distally based", "N/A", "Yes", "N/A", "N/A", "N/A", "N/A"]], "N/A, not applicable."), "Flaps Table 3.6.")
_IH = ["Flap", ("Free microvascular transfer", 2), ("Pedicled", 2)]; _IH2 = ["", "Typical indication", "Atypical indications", "Typical indication", "Atypical indications"]
_t("FT37", "a", _tbl("Flaps Table 3.7. Typical and atypical indications for the free and pedicled version of “workhorse” flaps harvested from the head and neck, chest, abdomen, and back regions.", _IH, [
 ["Temporoparietal fascia", "Thin, gliding surface to cover tendons, especially hand", "Hair transplant", "Ear salvage", "Beard or eyebrow reconstruction"],
 ["Pectoralis major", "None", "None", "Closure of chest or facial wounds", "Repair of esophagus or trachea"],
 ["Deltopectoral", "None", "None", "Oropharynx", "Chest wounds"],
 ["Rectus abdominis", "Breast reconstruction", "Lower extremity", "Breast reconstruction", "Groin"],
 ["Jejunum", "Cervical esophagus", "Oropharynx lining", "N/A", "N/A"],
 ["Trapezius", "None", "None", "Midline posterior neck coverage", "Lateral face"],
 ["Scapular and parascapular", "Large defects", "Bone flap", "Axillary contractures", "Head and neck coverage"],
 ["Latissimus flap", "Large defects", "Quadriceps function restoration", "Breast, chest wounds, thoracic spine", "Axillary contractures, head and neck, dynamic upper extremity"]],
 "N/A, not applicable.", head2=_IH2), "Flaps Table 3.7.")
_t("FT38", "a", _tbl("Flaps Table 3.8. Typical and atypical indications for the free and pedicled version of “workhorse” flaps harvested from the upper extremities, pelvis, groin, buttock, and lower extremities.", _IH, [
 ["Lateral arm", "Small defect of arm or leg", "Short segment bone or tendon defect", "Elbow coverage", "Axilla"],
 ["Radial forearm", "Oral lining", "Foot or distal third leg", "Hand coverage", "Elbow coverage"],
 ["Iliac", "Mandible", "Long bone segmental defects", "Pubis", "Sacrum"],
 ["Groin", "Large defect if cosmetic donor site imperative", "Extremities", "Thigh or abdomen", "Staged upper extremity pedicle flaps"],
 ["Gluteus", "Breast reconstruction", "None", "Sacral or ischial pressure sores", "Lumbar pressure sores"],
 ["Tensor fascia lata", "Vascularized fascia, Achilles repair", "Abdominal wall", "Abdominal wall", "Groin"],
 ["Gracilis", "Small extremity wound, facial reanimation", "Breast reconstruction", "Groin, perineum or vagina", "Scrotum, penis"],
 ["Gastrocnemius", "None", "Pressure sore", "Knee wound", "Cross-leg flap"],
 ["Soleus", "None", "None", "Proximal leg", "Distal leg"],
 ["Fibula", "Mandible or large bone segmental gap", "Pelvis", "Knee arthrodesis", "Ipsilateral tibia segmental gap"],
 ["Glabrous skin", "Hand", "Foot", "Foot", "None"], ["Toe", "Hand", "Nail transfer", "N/A", "N/A"]],
 "N/A, not applicable.", head2=_IH2), "Flaps Table 3.8.")
_t("FT39", "a", _tbl("Flaps Table 3.9. Typical and atypical indications for the free and pedicled version of “workhorse” perforator flaps.", _IH, [
 ["Deep inferior epigastric artery perforator flap", "Breast reconstruction", "Large soft tissue defect", "Groin coverage", "Abdomen"],
 ["Superficial inferior epigastric artery perforator flap", "Breast reconstruction", "Extremity defect", "Groin", "Staged upper extremity coverage"],
 ["Superior gluteal artery perforator flap", "Breast reconstruction", "None", "Sacral pressure sores", "Lumbar pressure sores"],
 ["Inferior gluteal artery perforator flap", "Breast reconstruction", "None", "Ischial pressure sores", "Perineum"],
 ["Anterolateral thigh (ALT) flap", "Large soft tissue defect", "Achilles tendon", "Thigh wounds", "Abdomen"],
 ["Anteromedial thigh flap", "Large soft tissue defect if ALT flap unavailable", "None", "Thigh wounds", "Groin"],
 ["Thoracodorsal artery perforator flap", "Large soft tissue defects", "Breast reconstruction", "Breast reconstruction", "Axilla"],
 ["Posterior tibial artery perforator flap", "Thin contour required", "None", "Distal lower extremity", "None"]], head2=_IH2), "Flaps Table 3.9.")

# ---------- Review of Plastic Surgery ch 26 (and ch 2 for the clotting cascade) ----------
_RC = {
 "26.1": "A-D, Flap prefabrication technique. TE, tissue expansion.", "26.2": "Classification of venous flaps. (A) Type I. (B) Type II. (C) Type III.",
 "26.3": "Mathes-Nahai classification of muscle and musculocutaneous flaps.",
 "26.4": "Z-plasty technique. (A) Central limb designed along the scar. Both limbs are equal in length, and angles A and B are 60 degrees. (B) The flaps are transposed and sutured. Note that the original central limb has been lengthened and the scar is reoriented.",
 "26.5": "W-plasty. (A and B) W-plasty for repair of a straight scar. Triangles become smaller at the end of the scar. A W-plasty, however, results in excision of nonscarred skin.",
 "26.6": "Rhomboid flap.",
 "26.7": "Closure of nasal defect with bilobed flap. (B) Bilobe flap designed for repair. Anticipated standing cutaneous deformity marked for excision in alar groove. Linear axis of each lobe designed 45 degrees from each other, with primary lobe axis positioned 45 degrees from axis of defect. (C) Transfer of flap requires complete undermining of entire nasal skin.",
 "26.8": "Arterial and nervous supply of the scalp.",
 "26.9": "Local scalp flaps. (A and B) Scalp rotation flaps. (C) Pinwheel flap. (D) Bipedicle advancement flaps. (E) Double opposing rotation flaps. (F) Y to T flap. (G) Bipedicled fronto-occipital flaps.",
 "26.10": "Orticochea three-flap technique. Two flaps based on the superficial temporal artery are used to reconstruct the defect. A posterior-based flap based on the occipital vessels is used to fill the donor defect.",
 "26.11": "Arterial supply to the paramedian forehead flap.",
 "26.12": "Recommended dissection plane for the paramedian forehead flap. The paramedian forehead flap can be elevated in the subcutaneous plane distally, with a transition proximally to the subperiosteal plane to include the supratrochlear artery.",
 "26.13": "(A) Superiorly based facial artery musculomucosal (FAMM) flap may be used for defects of the anterior palate, alveolus, maxillary antrum, nose, upper lip, and orbit. (B) Inferiorly based FAMM flap may be used for defects of the posterior palate, tonsillar fossa, alveolus, floor of mouth, and lower lip.",
 "26.15": "Anatomic landmarks and flap markings. Typical preoperative markings preparatory to a myocutaneous flap based on the dorsal scapular artery.",
 "26.17": "(A and B) Mathes-Nahai classification of fascia/fasciocutaneous flaps.",
 "26.18": "Radial forearm flap. (A) Standard arc to antecubital fossa. (B) Reverse arc to palmar surface of hand.",
 "26.19": "Groin flap elevation. (A) The dominant pedicle is the superficial circumflex iliac artery; (B) venae comitantes and superficial circumflex iliac vein.",
 "26.20": "Gracilis muscle flap elevation. It is a type II circulation pattern (the dominant pedicle is the terminal branch of the medial circumflex femoral artery, and one or two minor pedicles arise as branches of the superficial femoral artery).",
 "26.21": "The anterolateral thigh flap. Numerous perforators are found along the region of intermuscular septum between the vastus lateralis and rectus femoris. These perforators usually drain into the descending branch of the lateral femoral circumflex artery.",
 "26.22": "The reverse sural artery flap is a fasciocutaneous flap based on the median superficial sural artery and its communication with the perforating branch of the peroneal artery situated in the region of the lateral malleolar gutter. Reverse flow is established after elevation of the flap and with division of the sural artery and the nerve proximally.",
}
for _n, _c in _RC.items():
    _k("R" + _n.replace(".", "_"), "a", f"Review of PRS Figure {_n}. {_c}", f"ReviewPRS_ch026_fig{_n}.png", 450 if _n not in ("26.9", "26.17") else 500, [_TR26])
_TR2 = upd.tag("review", 2)
_k("RPX2_1", "a", "Review of PRS Figure 2.1. The cascade of clotting factors and sites of action of warfarin and heparin.", "ReviewPRS_ch002_fig2.1.png", 500, [_TR2])
# ---------- PRS Essentials ch 6 (and ch 22) ----------
_PC = {"2": "Multi-segment fibula flap with fibula bone osteotomies, harvest of soleus muscle cuff based on muscle perforators, and independent skin paddle based on cutaneous perforators.",
 "3": "(Top) Advancement flap design. (Below) V-Y flap. Both are often designed as random flaps.", "4": "(Top) bilobe flap. (Below) Rhomboid flap. Both may be designed as random flaps.",
 "5": "Axial/arterial pattern skin flaps.",
 "6": "Mathes and Nahai classified fascial and fasciocutaneous flaps based on their vascular anatomy. Type A (left) are those flaps with a direct cutaneous pedicle to the fascia. Type B (center) are those flaps with a pedicle that has a septocutaneous perforator. Type C (right) are those with a musculocutaneous perforator."}
for _n, _c in _PC.items(): _k("PE6_" + _n, "a", f"PRS Essentials Figure {_n}. {_c}", f"PRSEssentials_ch006_fig{_n}.png", 400, [_TPE6])
_TPE22 = upd.tag("prs", 22)
_k("PEX22_7", "a", "PRS Essentials Figure 7. Implantable Doppler used to monitor a left cheek free flap reconstruction. A small silastic cuff probe (left lower) is placed around the vessel (right) and connected to an external flow monitor (upper left).", "PRSEssentials_ch022_fig7.png", 400, [_TPE22])
# ---------- Operative Techniques in Plastic Surgery (Chung) ----------
_OC = [("OT37_1", "Figure 1", "Keystone flaps may be designed based on knowledge of the location of major perforators and their vascular territories.", "OpTech_chP5-37_fig1.png", 400),
 ("OT37_T1", "Tech Fig 1", "A. Keystone flap closure of an elliptical defect. The donor site is closed in a V-Y fashion, and this aids in flap advancement. B. With a circular defect, the inner corners of the defect must not be excessively narrow. C. As an alternative to converting a circular defect into an elliptical defect, the keystone flap may be modified to avoid excising normal tissue.", "OpTech_chP5-37_figT1.png", 500),
 ("OT42_1", "Figure 1", "Basic design and types of keystone flaps. A. An ellipse is formed as though the defect is to be closed primarily. Then, a keystone flap is designed beside it with sharp dissection undertaken through the skin and deep fascia. B. V-Y closure is performed at the flap margins during flap advancement. C. A skin graft may be used for closure of the secondary defect.", "OpTech_chP7-42_fig1.png", 400),
 ("OT42_T2", "Tech Fig 2", "A. Islandization of the skin is performed by sharp incision while preserving the underlying soft tissues that contain important superficial venous drainage, lymphatics, and nerves.", "OpTech_chP7-42_figT2.png", 500),
 ("OT51_1", "Figure 1", "Diagram of different pedicle dissections in propeller flap harvest; A. subcutaneous propeller flap, muscle-based propeller flap (B), and “true” skeletonized propeller flap (C).", "OpTech_chP7-51_fig1.png", 350),
 ("OT51_2", "Figure 2", "Schematic of lower extremity vascular territories and their feeding vessels. ATA: anterior tibial artery, PTA: posterior tibial artery, PA: peroneal artery. Small dots represent location of reliably found septocutaneous perforators within each angiosome.", "OpTech_chP7-51_fig2.png", 400),
 ("OT51_3", "Figure 3", "The distance between the marked perforator (red star) and most distal aspect of the planned defect is measured (distance a). This distance is then transposed proximally, and 1 to 2 cm is added to determine the total length of the flap (length = 2a + 1–2 cm). Half a centimeter is added to the anticipated defect width (to allow for contraction of the flap) to determine flap width (b + 0.5 cm).", "OpTech_chP7-51_fig3.png", 450)]
for _key, _lab, _c, _f, _w in _OC: _k(_key, "a", f"Operative Techniques {_lab}. {_c}", _f, _w)

# ---------- figures from outside the scope, for notes the scope does not illustrate ----------
_TJ32 = upd.tag("janis", 32); _TJ6 = upd.tag("janis", 6); _TJ89 = upd.tag("janis", 89)
_TG60 = upd.tag("greens", 60); _TG45 = upd.tag("greens", 45); _TG48 = upd.tag("greens", 48)
_k("JX32_4", "j", "Figure 32.4. A, The outline of the temporoparietal fascia flap is shown in blue. The red lines represent the superficial temporal artery with its anterior and posterior branches.", "Janis_ch032_fig32.4.png", 400, [_TJ32])
_k("JX6_1", "j", "Figure 6.1. Viscoelastic properties of skin as a function of time.", "Janis_ch006_fig6.1.png", 450, [_TJ6])
_k("JX89_8", "j", "Figure 89.8. Surgical anatomy of the great toe. d, First dorsal metatarsal artery (dominant pedicle); e, extensor pollicis longus; f, flexor pollicis longus; m, first metatarsal artery (minor pedicle); n1, dorsal digital nerve; n2, plantar digital nerve; v, superficial vein.", "Janis_ch089_fig89.8.png", 450, [_TJ89])
_NX = [("NVX5_3018", "V5", "30.18", "Venous insufficiency/congestion in a deep inferior epigastric perforator (DIEP) flap noted in situ (while flap is still perfusing on the deep inferior epigastric vessels).", "Neligan_V5_chV5-30_fig30.18.png", 500),
 ("NVX5_3112", "V5", "31.12", "(A,B) Indocyanine green infrared fluorescence angiography of a TRAM flap with left pedicle is performed while clamping a spared perforator on the right side. (C,D) After the release of the clamp, the area of perfusion expands to the right lateral end of the flap.", "Neligan_V5_chV5-31_fig31.12.png", 500),
 ("NVX5_3113", "V5", "31.13", "(A) An indocyanine green infrared fluorescent angiogram shows a perfusion defect at the nipple and surrounding skin. (B,C) The skin necrosis occurs and is salvaged with banked skin, which was spared as the angiogram indicated.", "Neligan_V5_chV5-31_fig31.13.png", 450),
 ("NVX4_348", "V4", "3.4.8", "Omentum VLNT anatomy.", "Neligan_V4_chV4-3.4_fig3.4.8.png", 400),
 ("NVX3_327", "V3", "3.27", "Traditional nasal lining options: the (A) prelaminated flap for lining.", "Neligan_V3_chV3-3_fig3.27.png", 300),
 ("NVX3_1518", "V3", "15.18", "Combination of temporalis and masseter muscle transposition for facial reanimation of the lower half of the face.", "Neligan_V3_chV3-15_fig15.18.png", 350),
 ("NVX6_283", "V6", "28.3", "Infrared thermography. (A) Normal temperature in the palm. (B) Ischemic fingers.", "Neligan_V6_chV6-28_fig28.3.png", 300),
 ("NVX6_2719", "V6", "27.19", "Venous flow coupler for continuous monitoring of buried flaps. The device contains a Doppler probe for detection of blood flow in order to confirm vessel patency for up to 7 days post-surgery.", "Neligan_V6_chV6-27_fig27.19.png", 400),
 ("NVX6_2720", "V6", "27.20", "Monitoring skin paddle (black arrow) to facilitate monitoring of muscle flaps.", "Neligan_V6_chV6-27_fig27.20.png", 400),
 ("NVX4_937", "V4", "9.3.7", "ALT flap inset with ViOptix tissue oximeter in place.", "Neligan_V4_chV4-9.3_fig9.3.7.png", 400),
 ("NVX4_519", "V4", "5.19", "The superficial circumflex iliac perforator flap is nourished by only a perforator of the superficial circumflex iliac system. A large dimension of skin from the inguinal region can be sufficiently supplied by a single perforator.", "Neligan_V4_chV4-5_fig5.19.png", 300),
 ("NVX6_276", "V6", "27.6", "Relevant muscle physiology. (A) The overlap of actin and myosin filaments is dependent on the muscle tension. (C) The length–tension relationship of skeletal muscle.", "Neligan_V6_chV6-27_fig27.6.png", 400),
 ("NVX5_302", "V5", "30.2", "Internal mammary vessel anatomy. The internal mammary artery and two comitantes veins on the right side are depicted after removing part of the costal cartilage.", "Neligan_V5_chV5-30_fig30.2.png", 400)]
for _key, _v, _n, _c, _f, _w in _NX: _k(_key, "a", f"Neligan {_v} Figure {_n}. {_c}", _f, _w)
_k("GRX60_7", "a", "Green's Figure 60.7. A, Interposition vein grafting may be used to repair damaged arterial segments that would be under tension with an end-to-end repair.", "Greens_ch060_fig60.7.png", 350, [_TG60])
_k("GRX45_3", "a", "Green's Figure 45.3. The design and vascular and neural anatomy of a free lateral arm flap.", "Greens_ch045_fig45.3.png", 450, [_TG45])
_k("GRX48_38", "a", "Green's Figure 48.38. A to D, Modified Mustarde’s “jumping man” used to solve a first web contracture.", "Greens_ch048_fig48.38.png", 450, [_TG48])
_k("GRX60_2", "a", "Green's Figure 60.2. The Allen test is represented schematically. Blood is exsanguinated from the hand, and both the radial and ulnar arteries are compressed (left). After release of the ulnar artery (middle), no blood flows through the occluded artery, and the palm remains pale. With release of the radial artery (right), the entire hand will fill rapidly through the radial artery if the arch is complete.", "Greens_ch060_fig60.2.png", 450, [_TG60])

# ---------- generated diagrams (section 7, tier 3): every label is a source sentence of the cards they sit on ----------
GENTAG = "!!PSU::Generated.Figure::Flaps"
_k("GEN_PHARM", "a", "Diagram (generated from Janis Ch. 4). Pharmacologic factors in flap survival.", "Gen_ch004_flap_pharmacology.png", 500, [GENTAG])
_k("GEN_LEECH", "a", "Diagram (generated from Janis Ch. 4). Medicinal leeches: mechanism, risks and prophylaxis.", "Gen_ch004_medicinal_leeches.png", 500, [GENTAG])
_k("GEN_VASO", "a", "Diagram (generated from Janis Ch. 4). Regulation of blood flow to skin.", "Gen_ch004_skin_blood_flow_regulation.png", 500, [GENTAG])
_k("GEN_MON", "a", "Diagram (generated from Janis Ch. 4). Postoperative flap monitoring.", "Gen_ch004_flap_monitoring.png", 500, [GENTAG])
_k("GEN_FAIL", "a", "Diagram (generated from Grabb Ch. 4). Troubleshooting a compromised flap.", "Gen_ch004_compromised_flap.png", 500, [GENTAG])
_k("GEN_HIT", "a", "Diagram (generated from ASPS in-service rationale). Heparin-induced thrombocytopenia with thrombosis.", "Gen_ch004_heparin_induced_thrombocytopenia.png", 500, [GENTAG])
_k("GEN_NOTE", "a", "Diagram (generated from Michigan Ch. 4). Triangular note flap.", "Gen_ch004_note_flap.png", 400, [GENTAG])
_k("GEN_CRANE", "a", "Diagram (generated from Michigan Ch. 4). Crane principle.", "Gen_ch004_crane_principle.png", 500, [GENTAG])
_k("N23_42", "a", "Neligan V1 Figure 23.42. The interconnecting arcades of the small intestine.", "Neligan_V1_chV1-23_fig23.42.png", 400)

# ---------- assignment: every chapter note, plus the 56 hand-written notes carrying only the Janis ch 4 tag (figures/missing/unfiled.tsv) ----------
_G = _json.load(open(os.path.expanduser("~/mnt/Anki/_ClaudeProject/chapters/plans/ch004_figguids.json")))
IDX, UNF = _G["IDX"], _G["U"]          # IDX: the 327 chapter notes in note-id order; UNF: the unfiled Janis ch 4 notes
_MNZ = ["J4_7", "G4_6", "M4_6", "N24_7", "F2_6", "R26_3", "MT43"]
_FCMN = ["M4_5", "N24_13", "F2_3", "R26_17", "PE6_6", "MT42"]
_ZP = ["J4_14", "M4_4A", "R26_4", "M4_4B", "JT41", "MT41"]
_ZANG = ["M4_4B", "J4_14", "JT41", "MT41", "R26_4"]
_RHO = ["J4_16", "M4_3D", "R26_6", "PE6_4"]
_BIL = ["J4_13", "R26_7", "PE6_4"]
_ADV = ["J4_9", "M4_3ABC", "N24_1", "PE6_3"]
_VY = ["J4_10", "M4_3ABC", "PE6_3"]
_ROT = ["J4_11", "M4_3ABC", "N24_1"]
_KEY = ["J5_11", "N24_2", "OT37_1", "OT42_1"]
_PROP = ["J5_10", "N24_22", "N23_50", "OT51_3", "OT51_1", "N24_71"]
_DELAY = ["N23_56", "N23_53", "N24_39", "N23_54", "N23_55"]
_ANGIO = ["G4_4", "J4_2", "J5_4", "N23_23", "N23_22"]
_PERFT = ["G4_5", "J4_5", "J5_2", "N23_11", "N24_20"]
_NAKA = ["J4_3", "J5_3", "J4_4", "N24_15", "F2_4", "F2_5"]
_COMP = ["J4_8", "N24_40"]
_LEECH = ["GEN_LEECH"]
_PHARM = ["GEN_PHARM"]
_VASO = ["GEN_VASO", "JT42", "N24_50"]
_MON = ["GEN_MON"]
_HIT = ["GEN_HIT", "RPX2_1"]
_FAIL = ["GEN_FAIL", "JT43"]
_NOM = ["J5_7", "N23_52", "NT242", "J5_9"]
_LADDER = ["M4_2", "G1_1", "J4_18", "F1_1", "N24_45", "N24_46", "N24_47"]
_DIEP = ["M5_1", "N23_48", "MT51"]
_ALT = ["M5_2", "R26_21", "N24_84", "N24_85", "N24_48", "MT51"]
A = {
 0: ["N24_1", "M4_3ABC", "J4_9", "GT1"], 1: ["J4_9", "N24_1", "M4_3ABC", "J4_10", "PE6_3", "GT1"], 2: ["J4_11", "N24_1", "M4_3ABC", "GT1"],
 3: ["J4_12", "J4_13", "J4_16", "GT1"], 4: ["J4_12", "GT1"], 5: ["J4_12"], 6: ["J4_14", "M4_4A", "R26_4", "GT1"], 7: _ZP,
 8: _ZANG, 9: _ZANG, 10: _ZANG, 11: _ZANG, 12: _ZANG, 13: ["J4_14", "M4_4B", "JT41", "MT41", "R26_4"],
 14: ["N24_14", "F2_2"], 15: ["N24_14", "F2_2"], 16: ["N24_14", "F2_2"], 17: ["N24_14", "F2_2"],
 18: ["G4_5", "J4_1", "N24_13", "N24_14", "F2_3"],
 19: _FAIL + ["NVX5_3018"], 20: _FAIL, 21: ["GEN_FAIL", "F27_2"], 22: ["GEN_FAIL", "F27_3", "F27_1"], 23: ["GEN_FAIL", "NVX5_3018"],
 24: ["G4_8", "GEN_FAIL", "N24_36"], 25: ["GEN_FAIL", "NVX5_3018"], 26: ["GEN_FAIL", "GEN_LEECH"],
 27: ["J4_11", "M4_3ABC", "N24_1"], 28: ["N24_3", "F2_11", "M4_1"], 29: ["G4_1", "F2_1"], 30: ["G4_1", "R26_11", "R26_12", "N23_37"],
 31: ["M4_1", "G4_2", "F2_1"], 32: ["R26_11", "R26_19", "N23_49"], 33: ["J5_8", "N24_16", "JT51"], 34: ["J5_8", "J5_1", "JT51", "N24_16"],
 35: ["N24_3", "F2_11", "FT21", "GT1", "N24_30", "N24_31"], 36: ["F3_1", "J4_18", "FT31"],
 37: ["F3_1", "N24_46", "J4_18", "N24_64", "N24_62", "NT245", "N24_75", "NT246"], 38: ["M4_1", "G4_2", "FT31"], 39: ["F3_3", "F3_2", "FT31"],
 40: ["J4_1", "N24_13", "F2_3", "G4_5"], 41: ["N24_13", "N24_21", "F2_3"], 42: ["JX32_4", "N23_35", "R26_8", "MT42", "FT37"],
 43: ["N23_17", "F2_7", "NT231", "FX15_6"], 44: ["NVX3_1518", "F2_7"], 45: ["FX15_6", "R26_20", "N24_4", "F2_7", "MT43", "FT32", "FT38"],
 46: ["F2_8", "N24_23", "N24_29", "N24_26", "N24_27", "N24_28", "FT35"], 47: ["N24_29", "PE6_2", "N23_33", "FT35", "FT38"], 48: ["N24_32", "NVX4_348"], 49: ["NVX4_348", "N24_32", "NT243"],
 50: ["M4_1", "G4_2", "F2_1"], 51: ["M4_1", "G4_2"], 52: ["M4_1", "G4_2"], 53: ["G4_3", "G4_9", "N23_49", "PE6_5"],
 54: ["G4_4", "J4_2", "N23_23", "N23_49", "PE6_5"], 55: ["J4_2", "N23_23", "J5_4"], 56: ["G4_4", "N23_23", "N23_22"],
 57: ["G4_4", "J5_5", "N23_25", "N24_17", "F26_14"], 58: ["J5_5", "N24_17", "N23_1"], 59: ["G4_4", "N23_25", "N23_22"], 60: ["J5_6", "N23_10", "F62_1", "N23_51", "OT37_1"],
 61: ["N24_13", "N24_14", "F2_3", "J4_1"], 62: ["N24_14", "F2_2"], 63: _NAKA, 64: _PERFT, 65: _NAKA, 66: _PERFT,
 67: _MNZ, 68: _MNZ, 69: _MNZ, 70: _MNZ, 71: _MNZ, 72: _MNZ, 73: _MNZ,
 74: ["M4_6", "J4_7", "N24_7", "N24_68", "F2_6", "MT43"], 75: ["G4_6", "N24_70", "N24_77", "R26_20", "MT43", "N24_7"],
 76: ["M4_6", "N24_66", "N24_9", "N24_79", "MT43"], 77: ["M4_6", "J4_7", "N24_12", "N24_7"], 78: ["M4_6", "N24_8", "N24_51", "N24_11", "N24_60", "MT43"],
 79: _FCMN, 80: ["M4_5", "N24_13", "R26_18", "MT42", "FT33"], 81: ["M4_5", "N24_13", "R26_21", "M5_2", "MT42"], 82: _FCMN,
 83: ["N24_20", "J4_5", "N23_11"], 84: ["N24_13", "F3_4"], 85: ["N24_13", "F2_3"], 86: ["N24_7", "F3_2", "F3_5", "FT31", "FT32"],
 87: ["N24_8", "R26_18", "FT37"], 88: ["G4_9", "N24_22", "F26_4"], 89: ["N24_8", "N24_51", "N24_53", "N24_68", "N24_70", "N24_74", "N24_77", "F26_4", "F26_3"],
 90: ["F3_1", "FT37", "FT38"], 91: ["G4_7", "N24_34", "N24_35", "R26_18", "R26_22"], 92: ["G4_7", "N24_34", "R26_18", "N23_29", "N23_26"],
 93: ["N24_34", "N23_45", "N24_35", "R26_22"],
 94: _DELAY, 95: ["N24_57", "M5_1", "N23_54", "N23_55"], 96: ["N23_56", "N23_54"], 97: ["N23_56", "N24_50"], 98: ["N23_53", "N23_54", "N23_40"],
 99: ["N23_56", "N24_50"], 100: ["N23_56", "N24_39"], 101: ["N23_53", "N23_56"], 102: ["N24_39", "N23_53"], 103: ["N23_54", "N23_56"],
 104: ["G4_10"], 105: ["G4_10"], 106: ["G4_8", "N24_36"], 107: _COMP, 108: ["J4_8", "N24_41", "F2_9"], 109: ["N24_41", "F2_9", "N24_17"],
 110: ["J4_8", "N24_42", "F2_10"], 111: ["N24_43", "N24_25", "N24_42"], 112: ["N24_43", "N24_42", "F3_5"], 113: ["N24_41", "F2_9", "J4_8"],
 114: ["GT1", "F2_11", "N24_3", "FT21"], 115: ["GT1", "N24_1", "J4_11", "J4_9", "J4_12"], 116: ["GT1", "J4_17", "G4_10", "N24_3"], 117: ["G4_9", "N24_89", "N24_22"],
 118: ["G4_10"], 119: ["G4_10"], 120: _ADV, 121: ["J4_9", "M4_3ABC", "PE6_3"], 122: ["N24_33", "J4_9"], 123: ["J4_9", "N24_33"], 124: ["J4_9", "N24_33"],
 125: ["J4_9", "J4_10", "N24_2"], 126: _VY, 127: ["J4_10", "PE6_3"], 128: ["J4_10", "PE6_3"], 129: ["J4_11", "J4_12"], 130: ["M4_3ABC", "J4_11"],
 131: ["J4_11", "M4_3ABC", "R26_9"], 132: ["M4_3ABC", "J4_11"], 133: ["J4_11"], 134: ["J4_11", "R26_9", "N24_9", "N24_79", "N24_82"], 135: ["J4_11"],
 136: ["J4_12"], 137: ["J4_13", "J4_16"], 138: ["M4_4A", "J4_14", "R26_4"], 139: ["M4_4A", "J4_14", "R26_4"], 140: ["M4_4B", "J4_14", "JT41", "MT41"],
 141: ["J4_14", "R26_4"], 142: ["J4_14", "R26_4"], 143: ["J4_14", "JT41"], 144: ["M4_4C", "J4_14"], 145: ["R26_5", "J4_14"], 146: ["J4_14", "R26_4"],
 147: ["J4_15"], 148: _RHO, 149: _RHO, 150: _RHO, 151: _RHO, 152: ["J4_16"], 153: ["J4_16"], 154: _BIL, 155: ["J4_13", "R26_7"], 156: ["R26_7", "J4_13"],
 157: ["GEN_NOTE", "J4_12"], 158: ["J4_17"], 159: ["J4_17", "G4_9"], 160: ["N24_60", "JX41_8", "FX17_2"], 161: ["R26_19", "N23_49"],
 162: _KEY, 163: ["J5_11", "N24_2", "OT42_T2"], 164: _KEY, 165: ["N24_2", "J5_11"], 166: ["J5_11", "N24_2"], 167: ["OT42_1", "OT37_1", "J5_11"],
 168: ["J5_11", "OT42_T2", "OT37_T1"], 169: _PROP, 170: ["J5_10", "N23_50"], 171: _PROP, 172: _PROP + ["N23_47"],
 173: ["JX6_1"], 174: ["JX6_1"], 175: ["R26_1", "FX5_1"], 176: ["NVX3_327", "FX5_2"], 177: ["R26_1", "FX5_1"], 178: ["R26_1", "FX5_1"],
 179: ["NVX3_327"], 180: ["R26_1", "FX5_1"], 181: ["FX5_1", "FX5_2"], 182: ["NVX3_327"], 183: ["GEN_CRANE"],
 184: ["F3_3", "F3_2", "F3_1"], 185: ["F3_1", "J4_18"], 186: ["F1_1", "M4_2", "J4_18"], 187: ["F1_1", "M4_2"], 188: ["GRX60_7"],
 189: ["F3_3", "M4_2", "N24_47"], 190: ["F27_3", "F27_2"], 191: ["F3_4"], 192: ["N24_10", "N23_17"], 193: ["N24_49"],
 194: ["N23_47", "NT244"], 195: ["G4_11", "N23_48", "N24_86", "NT244"], 196: ["NT244", "G4_11"], 197: ["NT244", "NVX6_283"], 198: ["G4_11"],
 199: ["G4_12", "NVX5_3112"], 200: ["JT43", "F27_2", "GEN_FAIL"], 201: ["JT43", "NVX5_3018"], 202: ["F27_1", "F27_3"], 203: ["GEN_FAIL", "JT43"],
 204: ["NVX5_3018", "GEN_FAIL"], 205: ["GEN_MON", "JT43"], 206: ["GEN_MON", "JT43"], 207: ["GEN_MON", "JT43"], 208: ["JT43", "F27_2"], 209: ["N24_50", "JT43"],
 210: ["N24_50", "GEN_VASO", "JT42"], 211: ["GEN_VASO", "JT42"], 212: _VASO, 213: ["GEN_VASO", "N24_50"], 214: ["GEN_VASO"], 215: ["GEN_VASO", "JT42"],
 216: ["JT42", "GEN_VASO"], 217: ["JT42", "GEN_VASO"], 218: ["N24_50"], 219: ["N24_50"], 220: ["N24_50"],
 221: _PHARM, 222: _PHARM, 223: ["RPX2_1", "GEN_PHARM"], 224: ["RPX2_1", "GEN_PHARM"], 225: ["GEN_PHARM", "RPX2_1"], 226: _PHARM, 227: _PHARM,
 228: _PHARM, 229: _PHARM, 230: _PHARM, 231: _PHARM, 232: _LEECH, 233: ["GEN_FAIL"],
 234: ["GEN_MON", "G4_12"], 235: ["GEN_MON", "G4_12"], 236: ["G4_12", "NVX5_3113", "GEN_MON"], 237: _MON, 238: ["GEN_MON", "FX16_3"],
 239: ["GEN_MON", "NVX6_2719"], 240: ["GEN_MON", "N23_56"], 241: _MON, 242: ["FX28_1", "PEX22_7", "GEN_MON"],
 243: ["FX23_21", "NVX6_276", "N23_18", "F2_7"], 244: ["F2_7", "N23_17", "NT231", "R26_20", "FT32"], 245: ["GRX45_3", "N23_15"], 246: ["R26_18", "N23_26", "N23_15", "MT42"],
 247: ["FX13_15", "N23_15"], 248: ["F2_8", "N24_23"], 249: ["JX89_8", "FT36"], 250: ["N24_23", "F2_8"], 251: _LADDER, 252: ["N24_47", "F1_1", "J4_18"],
 253: ["N24_47", "F1_1", "J4_18"], 254: ["N24_46", "J4_18"], 255: ["F1_1", "M4_2"], 256: ["N24_16", "J5_8"], 257: ["J5_1", "N24_20", "N23_11"],
 258: ["G4_5", "F26_13", "N24_21"], 259: ["G4_5", "F26_13", "N24_21"], 260: ["G4_5", "F26_13", "N24_21"], 261: ["N24_21", "F26_5", "F26_6"],
 262: ["N24_16", "M5_1"], 263: _NOM, 264: _NOM, 265: ["J5_7", "N23_52"], 266: ["J5_7"], 267: ["J5_7", "N23_52"], 268: ["J5_7", "N24_59"],
 269: ["JT51", "J5_8", "J5_1"], 270: ["N24_36", "G4_8", "N23_45"], 271: ["N23_10", "N24_87"], 272: ["M5_1", "N23_48", "MT51"],
 273: ["N24_87", "GEN_PHARM"], 274: ["N24_87", "N24_85"], 275: ["N23_25", "N24_17", "F26_14"], 276: ["N24_87", "F27_2"], 277: ["N23_45", "N24_17"],
 278: ["F62_1", "F62_2", "N24_72", "N24_83"], 279: ["J5_9", "MT51", "M5_1", "M5_2", "F3_1", "N23_51", "N24_73", "N24_82", "N24_89", "FT34", "FT39"], 280: ["M5_2", "N24_84", "R26_21", "MT51", "FT34"],
 281: ["N24_21", "F26_17", "F26_6"], 282: ["M5_2", "N24_48"], 283: _DIEP, 284: ["M5_1", "N23_48"], 285: ["M5_1", "N23_48"], 286: ["N23_45", "M5_1"],
 287: ["M5_1", "N24_57"], 288: ["M5_1"], 289: ["NVX5_302"], 290: ["N24_29", "PE6_2"], 291: ["GEN_FAIL", "JT43"], 292: ["N24_5", "N24_7", "R26_15"],
 293: ["N24_57", "M5_1"], 294: ["R26_19", "N23_49", "PE6_5"], 295: ["N24_18", "N24_17", "F26_2", "F26_1"], 296: ["N24_17"], 297: ["N24_19", "N24_17"],
 298: ["N23_49", "G4_2", "F2_1"], 299: ["N24_87", "N23_25"], 300: ["J4_12", "F26_4"], 301: ["J4_16", "M4_3D", "R26_6"], 302: ["J4_14", "M4_4B", "JT41", "MT41"],
 303: ["J4_14", "JT41"], 304: ["M4_1", "GT1"], 305: ["FX43_2", "NVX4_519"], 306: ["GRX48_38"], 307: ["R26_9", "R26_10", "R26_8"], 308: ["GRX45_3", "MT42", "FT33"],
 309: _ALT, 310: ["N24_29", "PE6_2", "N23_33", "N23_30", "OT51_2", "FT35"], 311: ["N24_29", "PE6_2", "FT35"], 312: ["N24_24", "FT35"], 313: ["GRX60_2", "R26_18", "N23_29"], 314: ["N24_26", "FT35"],
 315: ["R26_19", "N23_49", "PE6_5", "MT42", "FT33", "FT38"], 316: ["R26_8", "N23_34", "JX32_4", "N24_27", "MT42", "FT33", "FT37"], 317: ["R26_9"], 318: _HIT, 319: _HIT, 320: _HIT, 321: _HIT,
 322: ["N23_1"], 323: ["R26_5"], 324: ["R26_5"], 325: [], 326: ["J4_6", "N24_37", "R26_2"],
}
UA = {
 "l#^GI!m~Cz": ["N24_3", "F2_11", "GT1"], "nTF0=0#(R$": ["N24_3", "F2_1"], "f#9UN}dA+>": ["J4_1", "G4_2", "N23_1"], "L%e1J$)*=!": ["J4_5", "J5_2", "N24_20"],
 "seg|{sh*QO": ["J4_5", "J5_2", "N24_20"], "z`hCm1vfRV": ["G4_2", "J4_1"], "vu3b$qPH-*": ["J5_4", "J4_2", "N23_23"], "v]cN4X!C#t": ["N23_1", "N23_53", "N23_13", "N23_56"],
 "rmbz^dvw22": ["J4_1", "N24_13", "N23_11"], "ood&up@Lm+": ["J4_1", "J4_4", "N24_20"], "vw9TJt,YoR": ["N23_44", "N23_45", "N23_24"], "n0oC_Yp6?=": ["N23_1", "N23_44", "N23_24"],
 "pAu%Hp[t`(": ["J5_1", "N24_20", "N24_6"], "b:)?Q@R]~=": _NOM, "yU[_I`)oU}": ["J5_7", "N23_52", "NT242"], "x6d739Rw.3": ["N23_42", "NT243", "FT36", "FT37"],
 "*E0|(RGcf": _COMP, "GKjUr,INn{": _COMP, "P<z6TM.aG%": ["NVX3_327", "FX5_2"], "H,>m?s=U^k": ["NVX3_327"], "r_gf.=fNq2": ["NVX3_327"],
 "hwOiJqI+|x": ["N24_50"], "KbVe~h}vXa": ["N24_50"], "DxSf|=*T*/": ["GEN_VASO", "JT42"], "MQLVRKy=M2": ["GEN_VASO", "JT42"], "GjD^HYzF<4": ["GEN_VASO", "JT42"],
 "PfbsNXX4pY": ["N24_50", "GEN_VASO"], "sm!F(|Wzu#": ["N24_47", "F1_1"], "f/NS7gd]D$": ["GEN_FAIL"], "xw-%.Rcc;%": ["N24_50"], "z^C&j_oU^t": ["JT42", "GEN_VASO"],
 "wlA=`b/0TU": ["RPX2_1", "GEN_PHARM"], "r_EI,F^Vr+": ["GEN_PHARM", "GEN_FAIL"], "v@qg,euhfT": _LEECH, "G=@S/}U[3g": _LEECH + ["RPX2_1"], "xZilyLhnuW": _LEECH,
 "cQgp5@+Vl/": _LEECH, "g&>(w^(+q2": _LEECH, "Q[?UtqREME": _LEECH, "OD-)L$!Y<b": _LEECH, "lkx]mmO|ej": _LEECH, "A,pP=j1K@L": _LEECH, "s><p1Z?gm@": _PHARM,
 "L3Z&$jue(~": ["NVX4_937", "GEN_MON"], "gl^uSaj@-#": ["NVX4_937", "GEN_MON"], "yYY_acYS+@": ["NVX4_937", "NVX6_2720"], "g<v%9kpu`L": ["NVX5_3018", "JT43"],
 "Hc[}`!NlS-": ["NVX5_3018", "GEN_MON"], "d]VfxDxGo|": ["GEN_MON", "NVX6_2720", "NVX6_2719"], "DTTj8<w~,w": ["JT43", "NVX6_2720"], "D2)8k[95Fw": ["GEN_MON", "JT43"],
 "q8vDCKXCv:": ["GEN_MON", "JT43"], "vro+/ws,^&": ["G4_12", "NVX5_3112", "GEN_MON"], "yjh%+C99=1": ["NVX4_937"], "C57#KfUnrC": ["NVX4_937"], "k@jd9,Wa9+": ["NVX4_937"],
}
# notes that already carry an older rendering of a table: the faithful rendering is not added a second time (see NOTES)
OLDT = {"GT1": {"u|jLcvX1ZX", "0G09!$y8{"}, "JT41": {"MGl3_,Ll~T", "uy8u$ZYQrm"}, "JT42": {"RgoHyWWLAe", "b2LXDTu4yn"}}
ASSIGN = {}
for _i, _g in enumerate(IDX): ASSIGN[_g] = A[_i]
ASSIGN.update(UA)
# notes of other chapters that carry a figure of this scope (U.9: a plan may update a note tagged to another chapter)
ASSIGN.update({"j/CY1k1EXf": ["R26_13"], "H/uOIY+0g0": ["R26_15"], "WAEzccMwxf": ["R26_10"], "yu2aNii1s4": ["R26_10"],
 "6XmLOC0RZg": ["R26_22"], "9gP2UqkiDV": ["R26_22"], "80S9wgr8bM": ["R26_20"]})
ASSIGN = {g: [k for k in ks if k in K and g not in OLDT.get(k, ())] for g, ks in ASSIGN.items()}
NF = "!!PSU::Needs.Figure::Flaps"
figrun.apply(4, NEW, UPD, K, ASSIGN)
for _c in NEW:                                         # a new card of the earlier run that now carries a figure loses its Needs.Figure tag
    if NF in _c.get("tags", []) and any("<img" in str(_c.get(f, "")) for f in "mgjna"): _c["tags"] = [t for t in _c["tags"] if t != NF]

FIGSCOPE = ["grabb 4", "janis 4", "janis 5", "michigan 4", "michigan 5", "neligan V1-23", "neligan V1-24", "flaps 1", "flaps 2", "flaps 3", "flaps 26", "flaps 27", "flaps 62",
            "review_prs 26", "prs_essentials 6", "optech P5-37", "optech P7-42", "optech P7-51"]
TBLSCOPE = list(FIGSCOPE)
_RES = "cadaver injection study from the anatomic research behind the angiosome concept; a research specimen with no named flap, sign, measurement or step"
FIGSKIP = {
 "neligan5_1:V1-23:23.2": "Tompsett's corrosion cast of a newborn's arterial tree; historical research specimen",
 "neligan5_1:V1-23:23.3": "Manchot's 1889 maps of cutaneous vascular territories; historical illustration",
 "neligan5_1:V1-23:23.4": "Salmon's 1936 maps of cutaneous vascular territories; historical illustration",
 "neligan5_1:V1-23:23.5": "cadaver with body landmarks and incision lines marked for the injection studies; research method photograph",
 "neligan5_1:V1-23:23.6": "lateral and anterior radiographs of injected female cadavers; " + _RES,
 "neligan5_1:V1-23:23.7": "montage of cadaver radiographs of the cutaneous arteries with and without deep fascia; " + _RES,
 "neligan5_1:V1-23:23.8": "sectional strip radiographs of breast, thigh, sole and buttock; " + _RES,
 "neligan5_1:V1-23:23.9": "CT angiography of a cadaver pelvis processed with research software; research method image",
 "neligan5_1:V1-23:23.12": "venogram montage of a cadaver integument; " + _RES,
 "neligan5_1:V1-23:23.14": "venous injection radiographs of the supraspinatus, gracilis and sartorius muscles; " + _RES,
 "neligan5_1:V1-23:23.16": "arterial injection radiograph of the upper limb and torso with nerves marked; " + _RES,
 "neligan5_1:V1-23:23.19": "arteriograms of pig skin; animal research specimen",
 "neligan5_1:V1-23:23.20": "injection studies of the anterior torso in human, dog, pig and rabbit; comparative animal anatomy",
 "neligan5_1:V1-23:23.21": "comparative study of the rectus abdominis in several mammals; comparative animal anatomy",
 "neligan5_1:V1-23:23.27": "muscle-by-muscle angiosome territories of the forearm flexors; anatomic detail no card or exam item tests",
 "neligan5_1:V1-23:23.28": "muscle-by-muscle angiosome territories of the forearm extensors; anatomic detail no card or exam item tests",
 "neligan5_1:V1-23:23.31": "muscle-by-muscle angiosome territories of the anterior and lateral leg compartments; anatomic detail no card or exam item tests",
 "neligan5_1:V1-23:23.32": "muscle-by-muscle angiosome territories of the superficial and deep posterior leg; anatomic detail no card or exam item tests",
 "neligan5_1:V1-23:23.36": "angiosomes of the individual muscles of facial expression and mastication; anatomic detail no card or exam item tests",
 "neligan5_1:V1-23:23.38": "radiograph of an injected tongue; " + _RES,
 "neligan5_1:V1-23:23.39": "diagram of how growth could modify the course of fixed perforators; developmental theory, no tested fact",
 "neligan5_1:V1-23:23.41": "radiographs of the integument of the upper limb and hand with and without deep fascia; " + _RES,
 "neligan5_1:V1-23:23.43": "a moth wing and a tree leaf showing arcades; decorative analogy",
 "neligan5_1:V1-23:23.46": "arterial and venous injection studies of the upper limb integument; " + _RES,
 "neligan5_1:V1-24:24.38": "case series (A-H) of a venous flap to the thumb; shows a result, no finding, sign or marking",
 "neligan5_1:V1-24:24.44": "case photographs of a sequential chimeric flap for a tibial defect; shows a result",
 "neligan5_1:V1-24:24.52": "case photographs of a pectoralis major flap for head and neck reconstruction; shows a result",
 "neligan5_1:V1-24:24.54": "case photographs of a vertical trapezius flap; shows a result",
 "neligan5_1:V1-24:24.55": "case photographs of a facial artery perforator flap; shows a result, no landmark",
 "neligan5_1:V1-24:24.56": "single postoperative photograph of a submental perforator flap; shows a result",
 "neligan5_1:V1-24:24.58": "case photographs of a TRAM breast reconstruction; shows a result",
 "neligan5_1:V1-24:24.61": "case photographs of bilateral pectoralis flaps for the mediastinum; shows a result",
 "neligan5_1:V1-24:24.63": "case photographs of a rectus femoris flap with mesh for an abdominal defect; shows a result",
 "neligan5_1:V1-24:24.65": "case photographs of gracilis and gluteal thigh flaps for a perineal defect; shows a result",
 "neligan5_1:V1-24:24.67": "case photographs of a rectus abdominis flap for groin coverage; shows a result",
 "neligan5_1:V1-24:24.69": "case photographs of a gastrocnemius flap for a knee defect; shows a result",
 "neligan5_1:V1-24:24.76": "case photographs of freestyle propeller flaps on the back; shows results",
 "neligan5_1:V1-24:24.78": "case photographs of a gracilis flap for an ischial sore; shows a result",
 "neligan5_1:V1-24:24.80": "case photographs of a gluteus maximus flap for a sacral sore; shows a result",
 "neligan5_1:V1-24:24.81": "case photographs of an inferior gluteus maximus flap for an ischial sore; shows a result",
 "flaps2:26:26.1": "caption only in this PDF: the figure region is blank in both MuPDF and Poppler renders (the file is damaged here), so there is no image to place",
 "flaps2:26:26.2": "caption only in this PDF: the figure region is blank in both MuPDF and Poppler renders (the file is damaged here), so there is no image to place",
 "flaps2:26:26.3": "caption only in this PDF: the figure region is blank in both MuPDF and Poppler renders (the file is damaged here), so there is no image to place",
 "flaps2:26:26.4": "caption only in this PDF: the figure region is blank in both MuPDF and Poppler renders (the file is damaged here), so there is no image to place",
 "flaps2:26:26.5": "caption only in this PDF: the figure region is blank in both MuPDF and Poppler renders (the file is damaged here), so there is no image to place",
 "flaps2:26:26.6": "caption only in this PDF: the figure region is blank in both MuPDF and Poppler renders (the file is damaged here), so there is no image to place",
 "flaps2:26:26.7": "caption only in this PDF: the figure region is blank in both MuPDF and Poppler renders (the file is damaged here), so there is no image to place",
 "flaps2:26:26.8": "caption only in this PDF: the figure region is blank in both MuPDF and Poppler renders (the file is damaged here), so there is no image to place",
 "flaps2:26:26.9": "caption only in this PDF: the figure region is blank in both MuPDF and Poppler renders (the file is damaged here), so there is no image to place",
 "flaps2:26:26.10": "caption only in this PDF: the figure region is blank in both MuPDF and Poppler renders (the file is damaged here), so there is no image to place",
 "flaps2:26:26.12": "caption only in this PDF: the figure region is blank in both MuPDF and Poppler renders (the file is damaged here), so there is no image to place",
 "flaps2:26:26.13": "caption only in this PDF: the figure region is blank in both MuPDF and Poppler renders (the file is damaged here), so there is no image to place",
 "flaps2:26:26.15": "caption only in this PDF: the figure region is blank in both MuPDF and Poppler renders (the file is damaged here), so there is no image to place",
 "flaps2:26:26.16": "caption only in this PDF: the figure region is blank in both MuPDF and Poppler renders (the file is damaged here), so there is no image to place",
 "flaps2:26:26.17": "caption only in this PDF: the figure region is blank in both MuPDF and Poppler renders (the file is damaged here), so there is no image to place",
 "flaps2:26:26.18": "caption only in this PDF: the figure region is blank in both MuPDF and Poppler renders (the file is damaged here), so there is no image to place",
 "flaps2:27:27.1": "only the labels render in this PDF; the vessel drawing itself is missing (damaged file), so there is no image to place",
 "flaps2:62:62.2": "case photographs of one patient; shows a result, no finding, sign, marking or step (free-style flap cases)",
 "flaps2:62:62.3": "case photographs of one patient; shows a result, no finding, sign, marking or step (free-style flap cases)",
 "flaps2:62:62.4": "case photographs of one patient; shows a result, no finding, sign, marking or step (free-style flap cases)",
 "flaps2:62:62.5": "case photographs of one patient; shows a result, no finding, sign, marking or step (free-style flap cases)",
 "review_prs:26:26.14": "printed caption (prominent mandible angle: mandible angle ostectomy) does not match the drawing (facial artery and its submental branch), a layout error in the book; the figure cannot be placed under its own caption",
 "optech3:P5-37:2": "case photographs of one patient; shows a result, no finding, sign, marking or step (keystone or propeller flap closures)",
 "optech3:P5-37:3": "case photographs of one patient; shows a result, no finding, sign, marking or step (keystone or propeller flap closures)",
 "optech3:P5-37:T2": "case photographs of one patient; shows a result, no finding, sign, marking or step (keystone or propeller flap closures)",
 "optech3:P5-37:T3": "case photographs of one patient; shows a result, no finding, sign, marking or step (keystone or propeller flap closures)",
 "optech3:P5-37:T4": "case photographs of one patient; shows a result, no finding, sign, marking or step (keystone or propeller flap closures)",
 "optech3:P7-42:T1": "case photographs of one patient; shows a result, no finding, sign, marking or step (keystone or propeller flap closures)",
 "optech3:P7-42:T3": "case photographs of one patient; shows a result, no finding, sign, marking or step (keystone or propeller flap closures)",
 "optech3:P7-51:T1": "case photographs of one patient; shows a result, no finding, sign, marking or step (keystone or propeller flap closures)",
 "optech3:P7-51:T2": "case photographs of one patient; shows a result, no finding, sign, marking or step (keystone or propeller flap closures)",
}
TBLSKIP = {
 "neligan5_1:V1-23:tbl23.2": "list of which source artery supplies each leg muscle; muscle-by-muscle angiosome detail no card or exam item tests",
 "neligan5_1:V1-23:tbl23.3": "list of the angiosome supply of each head and neck muscle; muscle-by-muscle detail no card or exam item tests",
 "neligan5_1:V1-23:tbl23.4": "list of the angiosome supply of the aerodigestive tract structures; detail no card or exam item tests",
 "neligan5_1:V1-24:tbl24.1": "timeline of historical milestones in flap surgery; historical list",
}
FIGUSED = {}
NOTES += [
 "Figure rerun 2026-10-10 (Card Instructions v15, U.9): figures and tables only. No Text or Extra was changed and no card was added. Built in passes; this plan holds every pass, and keys of later passes are dropped until their figures exist.",
 "The 56 hand-written notes that carry only the Janis ch 4 tag (figures/missing/unfiled.tsv, suggested chapter 4) are included. A Grabb ch 4 figure placed on one of them brings the Grabb chapter tag, which files the note under this chapter.",
 "Older table renderings left in place: Grabb Table 4.1 on u|jLcvX1ZX and 0G09!$y8{ omits the book's Images column; Janis Table 4.1 on MGl3_,Ll~T and uy8u$ZYQrm rewords the two column headers; Janis Table 4.2 on RgoHyWWLAe and b2LXDTu4yn drops the four section rows (Neuronal Control, Humoral Control, Metabolic Factors, Physical Factors) and reads 'Metabolic autoregulation' where the book has 'Autoregulation'. The faithful rendering went on every other note; replacing the old ones is a field edit for an update run.",
 "Discrepancy recorded, not fixed: jv/NdROfpN says increased flap temperature suggests venous insufficiency, while Janis Table 4.3 lists temperature as Cool for both arterial occlusion and venous congestion.",
 "Discrepancy recorded, not fixed: Janis ch 4 (p49) prints that hirudin 'inhibits the conversion of fibrin to fibrinogen'; the card G=@S/}U[3g states fibrinogen to fibrin, which is the correct direction. The generated leech diagram leaves the direction out.",
 "Flaps and Reconstructive Surgery 2e: most chapter 26 figures and Figure 27.1 do not render from the PDF (blank or labels only) and were omitted as caption-only; Flaps 28.1, 28.5, 23.21 and 30.4 (out of scope, considered for monitoring and functional-transfer cards) are blank for the same reason, so Neligan and PRS Essentials equivalents were used.",
 "Review of PRS Figure 26.14: the printed caption describes a mandible angle ostectomy but the drawing shows the facial artery and its submental branch (the text cites Fig. 26.14 for the submental flap). Not placed; the submental card WJazmsiarZ keeps its existing material.",
 "Neligan V3 Figure 3.27 is reproduced as panel A only (the prelaminated forehead flap); panels B and C are not on that PDF page. The caption is the book's caption cut to panel A.",
 "Out-of-scope figures were placed where no in-scope figure shows the card's fact (section 7.0 rule 4): Janis 6.1, 32.4, 89.8; Neligan V3 3.27, 15.18; V4 3.4.8, 5.19, 9.3.7; V5 30.2, 30.18, 31.12, 31.13; V6 27.6, 27.19, 27.20, 28.3; Green's 45.3, 48.38, 60.2, 60.7; Review of PRS 2.1; PRS Essentials 22 Fig 7; Flaps 5.2, 13.15, 15.6, 16.3, 17.2.",
 "Eight generated diagrams (Gen_ch004_*, tagged !!PSU::Generated.Figure::Flaps) cover flap pharmacology, leeches, regulation of skin blood flow, monitoring, the compromised flap, heparin-induced thrombocytopenia, the note flap and the crane principle. Every label is a sentence of Janis Ch. 4, Grabb Ch. 4, Michigan Ch. 4 or the ASPS rationales on the cards that carry them.",
 "Seven notes of other chapters received one figure of this scope: FAMM flap (j/CY1k1EXf), dorsal scapular supply of trapezius (H/uOIY+0g0), Orticochea flaps (WAEzccMwxf, yu2aNii1s4), reverse sural flap (6XmLOC0RZg, 9gP2UqkiDV), TUG flap (80S9wgr8bM).",
 "0PfoojgR8k already carried Janis Figure 4.7 twice before this run; fields are only appended to in a figure rerun, so the repeat is left for an update run to remove.",
 "Neligan V1 Fig 24.45 (Reconstructive ladder) is not in the figure index (its caption is broken in the text cache); it was cropped and placed with the ladder cards all the same.",
]
