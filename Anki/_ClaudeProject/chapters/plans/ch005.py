import sys, os; sys.path.insert(0, os.path.expanduser("~/mnt/Anki/_ClaudeProject/scripts")); import upd
SOURCES = ["Grabb ch5", "Janis ch8 Basics of Microsurgery (targeted)", "Janis ch3 (microsuture sizes)", "Michigan ch6", "ISE Microsurgery deck (2010-2024)", "Hoppe in-service review: Microsurgery"]
G = " [Grabb Ch. 5]"; J = " [Janis Ch. 8]"; J3 = " [Janis Ch. 3]"; M = " [Michigan Ch. 6]"; I = " [ASPS in-service rationale]"; H = " [Hoppe in-service review]"
XT = dict(j=upd.tag("janis", 8), m=upd.tag("michigan", 6))
BR = "!!PSU::Board.Recall::Microsurgery"
def fig(n, cap, w=450): return f'Figure {n}. {cap}<br><img src="GrabbSmith9_ch05_fig{n}.png" style="width: {w}px;">'
F54 = fig("5.4", "Anastomotic coupling device. Each vessel is passed through a plastic ring, everted, and impaled on the pins, and the rings are then closed together.")
F57 = fig("5.7", "Use of double-approximating microvascular clamps.")
F58 = fig("5.8", "End-to-side anastomosis using continuous sutures. The technique maintains distal flow in the recipient vessel.")
F510 = fig("5.10", "Use of the Acland test to confirm antegrade vascular flow through an anastomosis.", 500)

NEW = [
# ---- history (findings, not authors)
dict(t="Carrel reported the first end-to-end vascular anastomosis and introduced {{c1::triangulation}} for vessel repair.",
     g="In 1902, he reported the first end-to-end vascular anastomosis and introduced the concept of triangulation for vessel repair. He was awarded the Nobel Prize in 1912 for his work."+G),
dict(t="The first free flap for a lower extremity soft-tissue defect was the free {{c1::groin}} flap of Daniel and Taylor in 1973.",
     g="In 1973, Rollin Daniel and G. Ian Taylor reported the first free groin flap transfer to cover a lower extremity soft-tissue defect."+G),
dict(t="In 1975 Taylor described the first free vascularized {{c1::fibula}} for large segmental bone defects.",
     g="Then in 1975, G. Ian Taylor described the first use of a free vascularized fibula for large segmental bone defects."+G),
dict(t="Godina championed radical debridement and {{c1::early}} soft-tissue coverage in traumatic limb salvage.",
     g="Marko Godina championed expeditious radical debridement and early soft-tissue coverage in traumatic limb salvage."+G),
dict(t="Buncke performed the first rabbit ear replantation and the first great toe-to-{{c1::thumb}} transplant in a monkey.",
     g="In 1964, he performed the first successful rabbit ear replantation and the first great toe-to-thumb transplant in a rhesus monkey."+G),
# ---- applications
dict(t="The {{c1::Capanna}} technique combines a large cadaveric allograft with an intramedullary vascularized fibula.",
     g="The Capanna technique for long bone reconstruction combines the use of a large cadaveric allograft with an intramedullary vascularized fibula graft, which may allow for accelerated bony union and hypertrophy."+G),
dict(t="The {{c1::omentum}} is a preferred donor for vascularized lymph node transplant because of negligible donor site lymphedema risk.",
     g="The omentum is the authors' preferred choice for vascularized lymph node transplant (VLNT) given the negligible risk of donor site lymphedema and its immunologic properties."+G),
dict(t="Free tissue transfer is the standard for Gustilo {{c1::IIIB and IIIC}} injuries, particularly in the distal third of the leg.",
     g="Free tissue transfer is the standard for severely traumatized lower extremities with open fracture and significant tissue loss (ie, Gustilo classification IIIB and C), particularly for defects of the distal third of the lower extremity."+G),
dict(t="Supermicrosurgery for lymphatics handles vessels under {{c1::0.5 mm}}.",
     g="The latter options may necessitate supermicrosurgery instruments that are able to handle and intubate thin walled and less than 0.5 mm lymphatics, as well as a high-power microscope."+G),
# ---- patient factors
dict(t="In free flap breast reconstruction, smoking raises the risk of mastectomy and abdominal skin {{c1::necrosis}} and hernia.",
     x="cessation beyond 4 weeks may reduce these<br>free flap loss itself: not greater in smokers",
     g="In breast free flap reconstruction, smoking is associated with an increased risk of mastectomy/abdominal wall skin necrosis and hernia formation, and cessation beyond 4 weeks may reduce the risk of these complications."+G,
     j="Smoking: free flaps do not have greater flap loss in smokers, so smoking is not an absolute contraindication; however, smokers have approximately 50% greater chance of wound healing complications."+J),
dict(t="Smoking after digital replantation is associated with a failure rate of {{c1::80-90%}}.",
     j="Smoking after digital replantation has been associated with 80 to 90% failure rate. Patients must be counseled before replantation."+J),
dict(t="Before free fibula harvest, {{c1::CT angiography}} is critical to detect vascular abnormalities that risk limb compromise.",
     g="Preoperative CTA for patients undergoing free fibula flap harvest is critical to detect vascular abnormalities that may result in unsuccessful flap harvest or limb compromise."+G),
dict(t="Among autoimmune diseases, {{c1::systemic lupus erythematosus}} is the one most associated with a hypercoagulable state.",
     x="antibodies against platelet membrane phospholipids",
     a="In some cases, patients with systemic lupus erythematosus (SLE) can develop antibodies against platelet membrane phospholipids, increasing adhesion and aggregation of platelets, and producing a state of hypercoagulability."+I+"<br>SLE most likely to be associated with hypercoagulable state."+H, tags=[BR]),
dict(t="Radiated recipient vessels get {{c1::less::less/more}} adventitial trimming because they delaminate and tear easily.",
     g="Less, if any, adventitial trimming is performed of radiated vessels as they are more fragile and more likely to delaminate and tear with excessive trimming."+G),
dict(t="Irrigating vessels with topical {{c1::heparin}} decreases thrombosis at the anastomosis, whereas systemic heparin does not reduce pedicle thrombosis.",
     a="Systemic heparin has not been shown to decrease pedicle thrombosis. However, vessel irrigation with topical heparin has been shown to decrease thrombosis at the anastomosis site in animal models, and therefore, most microsurgeons perform this practice."+I, tags=[BR]),
# ---- technique
dict(t="The anastomotic coupler gives {{c1::intima-to-intima}} contact without intraluminal suture material.",
     g="The microvascular anastomotic coupler is a single-use implantable device used in the anastomosis of veins of calibers ranging from 1.5 mm and greater. The coupler provides intima-to-intima contact without intraluminal suture material."+G+"<br>"+F54,
     m="Anastomotic coupler: ring sizes vary from 1 to 4 mm allowing coupling of vessels from 0.8 to 4.3 mm. Excellent patency rates, saves time versus hand-sewn anastomosis."+M),
dict(t="The proven benefit of the venous coupler over hand-sewn anastomosis is decreased {{c1::operative time}}.",
     a="The only reliable information gleaned from available data is that the use of a coupler for venous anastomoses does decrease the operative time in performing the vascular technique."+I,
     g="The coupler is proven to be at least as efficacious as hand-sewn techniques and reduces operative time."+G+"<br>"+F54, tags=[BR]),
dict(t="The coupler size with the highest venous thrombosis rate is {{c1::1.5 mm}}.",
     a="In a large retrospective study, Hansen et al, found that based on 5643 reconstructions, the 1.5-mm diameter coupler had an overall thrombosis rate of 6.9%. This is significantly higher than all other coupler sizes."+I, tags=[BR]),
dict(t="An absolute contraindication to the arterial anastomotic coupler is {{c1::atherosclerotic calcification}}.",
     a="Atherosclerotic calcification absolute contraindication to use of arterial coupler."+H, tags=[BR]),
dict(t="{{c1::9-0}} suture is used for 3 to 4 mm vessels such as the internal mammary artery.",
     x="[JANIS: 8-0 for 4 mm, 9-0 for 3 to 4 mm, 10-0 for 1 to 2 mm; MICHIGAN: 8-0 over 1 mm, 9-0 to 10-0 under 1 mm, 11-0 under 0.5 mm]",
     j="8-0 is used for large (4 mm) vessels (e.g., radial and ulnar arteries). 9-0 is used for 3 to 4 mm vessels (e.g., internal mammary, dorsalis pedis, and posterior tibial arteries). 10-0 is used for 1 to 2 mm structures (e.g., digital arteries and nerves). 11-0 is used for very small vessels, such as those in children and infants."+J3,
     m="Suture: 8.0 for over 1 mm (wrist vessels, internal mammary arteries, thoracodorsal, most head and neck vessels, larger nerves). 9.0 to 10.0 for under 1 mm (digital arteries/nerves). 11.0 for under 0.5 mm (distal digital vessels, pediatric)."+M,
     xt=dict(j=upd.tag("janis", 3))),
dict(t="{{c1::10-0}} suture is used for 1 to 2 mm structures such as digital arteries and nerves.",
     j="10-0 is used for 1 to 2 mm structures (e.g., digital arteries and nerves)."+J3, xt=dict(j=upd.tag("janis", 3)),
     g="Size ranges from 8- to 9-0 suture for standard anastomoses of the breast, H&N, and limb salvage cases, up to 11-0 for lymphatic cases and digital replantation."+G),
dict(t="With an experienced microsurgeon, loupes and the operating microscope give {{c1::equivalent}} outcomes.",
     x="loupes: 3.5x to 4.5x<br>microscope: 6x to over 40x",
     g="Microsurgical outcomes are less dependent on the method of magnification used (ie, loupes vs microscope) and more so related to surgeon experience and comfort with their choice. When using loupes for microsurgery, most surgeons use 3.5x to 4.5x magnification. The dual-surgeon operating microscope magnification typically ranges from 6x to over 40x."+G),
dict(t="Vasopressors used after adequate fluid resuscitation have {{c1::no}} impact on thrombotic events or flap loss.",
     g="After ensuring adequate fluid resuscitation, if a patient remains hypotensive, vasopressors may be used with likely no impact on thrombotic events or flap loss."+G,
     a="Numerous studies have examined the effect of intraoperative vasopressors on free flap reconstructions and have generally not found an increased risk of postoperative complications."+I, tags=[BR]),
dict(t="An end-to-side arterial anastomosis is chosen in the extremity to preserve {{c1::distal blood flow}}.",
     g="The end-to-end arterial anastomosis is familiar to all microsurgeons and end-to-side proves useful for extremity microsurgery to preserve distal limb perfusion."+G+"<br>"+F58,
     a="In this clinical scenario, the patient has a one-vessel runoff in the lower extremity. Preservation of the distal blood supply is critical and that is the main advantage of an end-to-side anastomosis."+I, tags=[BR]),
dict(t="An end-to-side anastomosis begins with the {{c1::heel}} and {{c1::toe}} stitches.",
     g="When suturing an end-to-side anastomosis, a heel and toe stitch are first placed and tied to approximate the flap vessel to the opening in the recipient vessel wall."+G+"<br>"+F58,
     m="End-to-side: suture toe and heel first with interrupted sutures."+M),
dict(t="The halving technique places the first two sutures {{c1::180 degrees}} apart, and triangulation places three sutures {{c2::120 degrees}} apart.",
     m="Halving technique: place first two sutures 180 degrees apart. Triangulation: place three sutures 120 degrees apart, leaving long tails."+M,
     g="Most commonly by first placing two separate orienting sutures 180° apart through the recipient and donor vessel walls, followed by three to four interrupted sutures evenly spaced in between on the front and back wall."+G+"<br>"+F57),
dict(t="{{c1::Interrupted}} sutures are preferred when the recipient and flap vessels are mismatched in size.",
     g="Interrupted sutures are preferred in cases of size mismatch between recipient and flap vessels."+G),
dict(t="Options for a vessel size discrepancy are {{c1::spatulation}}, a vein graft, or wedge excision of the larger vessel.",
     m="Options if size discrepancy: spatulation, vein graft, wedge excision out of larger vessel and subsequent anastomosis to small vessel."+M),
dict(t="A {{c1::backwall}} suture catches the opposite vessel wall through the lumen and occludes it.",
     m="No backwall sutures (accidentally grabbing the opposite wall through the lumen while suturing, thereby occluding the lumen)."+M),
dict(t="Microvascular clamps with a closing pressure under {{c1::30 g/mm<sup>2</sup>}} prevent trauma to the endothelium.",
     j="Single clamps of various sizes temporarily occlude vessels during microvascular anastomosis. Closing pressure under 30 g/mm2 prevents trauma to endothelium."+J, g=F57),
dict(t="Papaverine vasodilates as a {{c1::phosphodiesterase inhibitor}}, raising cyclic AMP in vascular smooth muscle.",
     x="[JANIS: calcium channel blocker; IN-SERVICE: phosphodiesterase inhibitor]",
     a="Papaverine is a phosphodiesterase inhibitor and is a commonly used vasodilating agent in microsurgery. The proposed mechanism of action of papaverine is by induced increase in cyclic adenosine monophosphate (AMP) levels, causing smooth muscle relaxation in the vessels."+I,
     j="Topical papaverine: calcium channel blocker, used to stop vasospasm."+J, tags=[BR]),
dict(t="Papaverine {{c1::precipitates}} when mixed with heparin.",
     m="Papaverine (30 mg/mL): use for vasospasm, causes smooth muscle vasodilation (caution: precipitates with heparin)."+M),
dict(t="A plump superficial vein after a DIEP anastomosis signals a superficial dominant flap that benefits from a {{c1::second vein anastomosis}}.",
     g="An overly distended or plump superficial vein during the flap harvest or following anastomosis may signify a superficial dominant flap system that would benefit from a second vein anastomosis using the superficial vein."+G),
dict(t="Vein grafts are marked before use to show the direction of blood flow relative to the {{c1::valves}}.",
     g="It is important to orient the vein grafts with a marker or clip so that the surgeon knows the direction of blood flow in relation to the valves."+G),
# ---- postoperative
dict(t="The gold standard for free flap monitoring is {{c1::clinical examination}}.",
     x="hourly checks for the first 24 to 48 hours",
     g="Despite the innumerable adjuncts for postoperative flap monitoring, nothing supersedes clinical assessment."+G,
     m="Clinical evaluation (the gold standard): Q1 hour checks for 24 to 48 hours by nurse, periodic checks by surgical team."+M),
dict(t="The flap monitoring method with the highest salvage rate after vascular compromise is {{c1::near-infrared spectroscopy}}.",
     x="detects compromise before it is clinically obvious<br>implantable Doppler: improved salvage but more false positives",
     a="Near-infrared spectroscopy has been shown to detect vascular compromise before it becomes clinically obvious, which likely explains the improved salvage rates seen in studies comparing it with clinical monitoring alone. Implantable Doppler probes have also been shown to result in improved salvage rates when compared with clinical monitoring, but they do have a higher false-positive rate."+I, tags=[BR]),
dict(t="Nearly {{c1::90%}} of microvascular thromboses occur within 24 hours of the anastomosis.",
     x="head and neck: most within 12 hours<br>usually technical",
     a="During head and neck reconstruction, a microvascular thrombosis is most likely to occur within 12 hours of completion of the anastomosis. Nearly 90% of all thromboses occur within 24 hours. Most commonly, thromboses occur as a result of technical issues."+I,
     g="Thrombosis is most common in the first 24 hours and the most likely cause is technical in nature."+G, tags=[BR]),
dict(t="A swollen, purple flap with a preserved arterial signal indicates {{c1::venous thrombosis}} and needs immediate return to the operating room.",
     g="An early and concerning change in flap monitoring should be managed by immediate return to the operating room for exploration and possible revision of the anastomoses. In this case, the flap is mottled, which indicates likely venous thrombosis, while the arterial signal is still present."+G,
     m="Venous congestion: purple, tense, brisk capillary refill. Arterial compromise: pale, cool, slow, or no capillary refill."+M),
dict(t="The need for {{c1::multiple reexplorations}} predicts unsuccessful free flap salvage.",
     a="The need for multiple reexplorations has been found to be a predictor for unsuccessful free flap salvage."+I, tags=[BR]),
dict(t="Perioperative anticoagulation has {{c1::no proven}} effect on preventing thrombosis or flap failure.",
     g="The concern surrounding the use of anticoagulation perioperatively is the potential increased risk of bleeding, with no proven effect on preventing thrombosis or flap failure."+G,
     m="Anticoagulation: controversial, surgeon-dependent, no definitive data supporting use of any postoperative anticoagulants."+M),
dict(t="Dextran can cause flash {{c1::pulmonary edema}} and acute {{c1::renal failure}}.",
     x="also anaphylaxis",
     m="Dextran: volume expander, inhibits platelet aggregation, modifies fibrin. Can cause flash pulmonary edema and acute renal failure."+M,
     j="Potential adverse effects of dextran include anaphylaxis, pulmonary edema, and nephrotoxicity."+J,
     a="Dextran complications include pulmonary edema and acute renal failure."+H, tags=[BR]),
dict(t="After free tissue transfer, a restrictive transfusion strategy uses a hemoglobin threshold under {{c1::7 g/dL}}.",
     g="Restrictive transfusion strategy (Hg level under 7 g/dL or clinically symptomatic) reduces associated morbidity and hospital costs."+G),
dict(t="In flap salvage, {{c1::2.5 mg}} of rt-PA is injected into the arterial side of the flap and can be repeated after 15 minutes.",
     g="A 2.5-mg dose of rt-PA is injected into the arterial side of the flap circulation, and the dose can be repeated after 15 minutes if flow is not restored."+G,
     a="Intraflap tPA indicated in salvage of flap following artery/vein thrombosis."+H),
dict(t="Intraflap tPA during anastomotic revision decreases later {{c1::fat necrosis}} but does not change flap salvage rates.",
     a="Administration of tissue plasminogen activator (tPA) during revision of a microanastomosis has a decreased rate of subsequent fat necrosis. The administration of tPA as an adjunct to microanastomotic revision has no effect on flap salvage rates."+I,
     g="Despite the uncertain impact on improving the likelihood of flap salvage, chemical thrombolysis may prevent fat necrosis through the dissolution of thrombi in the microvasculature."+G, tags=[BR]),
dict(t="Mechanical thrombectomy of a flap pedicle uses a {{c1::3-F Fogarty}} balloon catheter.",
     g="Direct mechanical thrombectomy with a 3-F Fogarty unicameral balloon at the proximal pedicle stump adjacent to the anastomosis may be effective."+G),
dict(t="Leeches are used for venous congestion only after all {{c1::technical}} causes have been excluded.",
     x="may be futile after free flap breast reconstruction",
     g="Medicinal leeches, Hirudo medicinalis, should only be used to aid venous egress when all other potential technical issues have been excluded. Such efforts may be futile in patients after free flap breast reconstruction and total flap removal may be a better option."+G),
]
UPD = {
 "lmY666r!6s": dict(add=dict(g="When used for the extremity, fasciocutaneous flaps are more easily re-elevated than muscle flaps when future secondary or revision procedures are necessary."+G)),
 "bWM9!2$lsB": dict(add=dict(g="Vascularized bone grafts are preferable to nonvascularized alternatives for bone defects greater than 5 to 6 cm and can be harvested from the fibula, iliac crest, radius, scapula, or medial femoral condyle."+G)),
 "p/H/_/X~Bi": dict(add=dict(g="Muscle has less tolerance to ischemia when compared to fasciocutaneous flaps, whereas bone flaps have the greatest ability to withstand hypoxia."+G)),
 "qD+VEeRkU6": dict(add=dict(g="Muscle has less tolerance to ischemia when compared to fasciocutaneous flaps, whereas bone flaps have the greatest ability to withstand hypoxia."+G)),
 "P[Lm5H(V|b": dict(add=dict(g="Upon completion of the anastomoses, the double-opposing clamp is removed, followed by the venous clamp to restore outflow and finally the more proximal recipient arterial clamp."+G)),
 "oE3@7{yN3|": dict(add=dict(g="Topical lidocaine or papaverine can be used to reduce spasm and the flap is irrigated with warm saline."+G)),
 "uH]|fT`sZM": dict(add=dict(g="Topical lidocaine or papaverine can be used to reduce spasm and the flap is irrigated with warm saline."+G, m="Papaverine (30 mg/mL): use for vasospasm, causes smooth muscle vasodilation."+M)),
 "o!EQ`Hjr%/": dict(add=dict(g=F510)),
 "kuEpE78S[H": dict(add=dict(g=F510)),
 "ipy=;13yA=": dict(add=dict(g="When it is not possible to perform a tension-free primary anastomosis of the donor and recipient vessels, an autogenous interposition vein graft may be used."+G)),
 "qAuq@FBb<": dict(add=dict(g="Synthetic grafts are not used given the associated high risk of thrombosis."+G)),
 "lN(;8*=Qk3": dict(add=dict(g="The greater and lesser saphenous vein grafts are the most common conduits used, the latter being of slightly smaller vessel diameter."+G)),
 "i+pCk<sf1L": dict(add=dict(g="Regardless of the site, the diameter of the graft should approximate the donor and recipient vessel luminal diameters."+G)),
 "hpcB=agv_$": dict(add=dict(g="Vein grafts should be harvested longer than the desired length to accommodate for contraction."+G)),
 "i0F(NZ}Ewj": dict(add=dict(g="Although arterial grafts can be used, vein grafts are preferred and a neointima is formed by ingrowth of smooth muscle cells from the recipient vessel and the wall thickens."+G)),
 "vnU8I?Z:b;": dict(add=dict(g="Arterial thrombosis is less common than venous thrombosis and when detected late, has a higher risk of ultimate flap failure."+G,
                             a="Arterial thrombosis is associated with lower flap salvage rates than venous thrombosis or mechanical causes. Bui et al. demonstrated salvage rates of 40%, 71%, and 90% for arterial thrombosis, venous thrombosis, or hematoma, respectively."+I)),
 "C0K=g7YSn8": dict(add=dict(g="The most common causes of early reexploration following microvascular reconstruction is pedicle thrombosis followed by bleeding/hematoma."+G)),
 "bJq?l&z^t#": dict(add=dict(g="For any take back, it is worthwhile to discuss the potential for a vein graft with the patient and family as part of the informed consent, as well as potential donor sites for the vein."+G)),
}
NOTES = ["Leech pharmacology, dextran, tissue oximetry basics, no-reflow and aspirin mechanism were already carded under the flap chapters and were not repeated.",
         "Flap-anatomy items in the Microsurgery in-service deck (PAP, gracilis, fibula, posterior interosseous, ulnar artery perforator) are deferred to the chapter 7 run.",
         "Papaverine mechanism differs between sources (Janis: calcium channel blocker; in-service: phosphodiesterase inhibitor); the in-service answer is on the card and both are recorded."]

# ======================= FIGURE RERUN (U.9), 2026-10-28 =======================
# Figures and tables only: no new cards, no Text or Extra change. Scope confirmed with Kim: figures/chapter_scopes.json entry "5" (full proposed scope).
import json as _json, figrun
sys.path.insert(0, upd.PLANS)
from ch005_tables import J8_1, F29_2
SOURCES = SOURCES + ["Figure rerun 2026-10-28: Grabb ch5 Figures 5.1 to 5.11; Janis ch8 Figures 8.1 to 8.12 and Table 8.1; Michigan ch6 Figure 6-1; Neligan V1 ch25 Figures 25.1 to 25.25; PRS Essentials ch22 Figures 1 to 9; Flaps ch25, ch28, ch29 (Tables 29.1, 29.2) and ch30; also Neligan V6 ch11 Figure 11.8, Green's ch60 Figures 60.7 and 60.22, and figures already in the collection (Grabb 70.5, 70.6; Neligan V1 24.50, V4 3.4.8, V5 30.18, V6 27.19; Flaps 13.19, 16.3; Review of PRS 2.1, 26.19)"]
# ---- later additions by other chapters (ch 110 and others) to notes this plan rebuilds, read from the working collection 2026-10-28 (work/ch005_carrycheck.py)
_CARRY = _json.load(open(os.path.join(upd.PLANS, "ch005_carry.json")))
_GM = _json.load(open(os.path.join(upd.PLANS, "ch005_guids.json")))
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
        else: _a[_k] = _a.get(_k, "") + _v

TJ8 = upd.tag("janis", 8); TM6 = upd.tag("michigan", 6); TP22 = upd.tag("prs", 22); TG60 = upd.tag("greens", 60)
TR2 = upd.tag("review", 2); TR26 = upd.tag("review", 26)
GENT = "!!PSU::Generated.Figure::Microsurgery"
K = {}
def _fig(cap, file, w=450): return f'{cap}<br><img src="{file}" style="width: {w}px;">'
def _k(key, col, cap, file, w=450, tags=()): K[key] = (col, _fig(cap, file, w), file, list(tags))
def _t(key, col, html, ident, tags=()): K[key] = (col, html, ident, list(tags))
# Grabb ch5 (Oct 4 files reused by name; new files are embedded images, sheet1)
K["F54"] = ("g", F54, "GrabbSmith9_ch05_fig5.4.png", []); K["F57"] = ("g", F57, "GrabbSmith9_ch05_fig5.7.png", []); K["F58"] = ("g", F58, "GrabbSmith9_ch05_fig5.8.png", [])
_k("G1", "g", "Figure 5.1. Virtual surgical planning using computer-aided design and computer-aided modeling demonstrating: A. Anticipated maxillary resection. B. Desired bone reconstruction, three-segment template. C. Fibula cutting guide application to create the three-segment construct.", "GrabbSmith9_ch005_fig5.1.png", 500)
_k("G2", "g", "Figure 5.2. A. Magnetic resonance angiography of posteromedial thighs demonstrating profunda artery perforators (PAP). B. Three-dimensional perforator map in the preoperative planning of a patient undergoing breast reconstruction with PAP flaps.", "GrabbSmith9_ch005_fig5.2.png", 500)
_k("G5", "g", "Figure 5.5. A. Standard 3.5× loupes, Xenosys, with mounted headlight used for perforator dissection and anastomosis. B. Conventional microscope used for the microsurgical anastomoses. C. Symani Surgical System robot being trialed.", "GrabbSmith9_ch005_fig5.5.png", 500)
_k("G6", "g", "Figure 5.6. Donor and recipient vessel preparation. The excess adventitial tissue near the cut edge of the vessel is removed with dissecting scissors to prevent intrusion into the lumen during the anastomosis. Care is taken to avoid excessive thinning, which can result in vessel tears during the placement of sutures.", "Grabb.Smith.9th I.png", 350)   # the figure already in the collection under a pasted name (FIGUSED)
_k("G9", "g", "Figure 5.9. Forceps countertraction to facilitate needle placement and penetration. A. In select cases, partially open blunt jeweler’s forceps tips are placed into the vessel lumen to evert the vessel wall, avoid inclusion of the back wall in sutures, and provide countertraction for needle penetration. Extreme care must be taken to avoid traumatizing the vessel intima; some microsurgeons avoid this technique for this reason. B. When the needle is passed from inside the vessel lumen to outside the lumen, it is often useful to use the tips of the forceps to provide countertraction on the adventitial surface of the vessel to facilitate needle penetration.", "GrabbSmith9_ch005_fig5.9.png", 500)
_k("G10", "g", "Figure 5.10. Use of the Acland test to confirm antegrade vascular flow through an anastomosis. A. The direction of blood flow is indicated by the arrow. B. Two jeweler’s forceps are used to gently occlude the vessel distal to the venous anastomosis. C. Blood is milked out of the vessel between the two forceps by gently sliding the distal forceps along the vessel without injuring it. This results in a segment of collapsed vessel between the proximal and distal forceps. D. Releasing the proximal forceps allows the collapsed vessel segment to be filled by antegrade flow if the anastomosis is patent. The distal forceps prevent retrograde filling of the collapsed segment. This test should be performed sparingly to minimize potential trauma to the vessel intima.", "Grabb.Smith.9th I copy.png", 500)   # already on the Acland notes under a pasted name (FIGUSED)
_k("G11", "g", "Figure 5.11. Myocutaneous vertical rectus abdominis muscle flap. A. Following dissection. B. SPY Portable Handheld Imaging (SPY-PHI) angiography demonstrating adequate perfusion of the flap following transfer for soft-tissue coverage of the lower extremity. The distal tip/portion of the flap (screen left) may benefit from excision given the darkened appearance on SPY-PHI.", "GrabbSmith9_ch005_fig5.11.png", 500)
# Grabb ch70 figures already in the collection (by name)
_k("G705", "g", "Figure 70.5. Lymphovenous anastomosis. A. ICG-mapped incision over the lymphatic and end-to-end drawing. B. End-to-side. C. Fluorescent confirmation of patency. D. Telescoping of three lymphatics into a vein.", "GrabbSmith9_ch070_fig70.5.png", 450)
_k("G706", "g", "Figure 70.6. Supraclavicular VLNT: incision 2 cm above the clavicle, nodes on the transverse cervical artery and vein, omohyoid divided, and inset to the posterior tibial vessels.", "GrabbSmith9_ch070_fig70.6.png", 450)
# Janis ch8 (page crops, sheets 1, 2, 6 to 8) and Table 8.1
for _key, _n, _cap, _w in [("J1", "8.1", "Nomenclature of a microsuture needle (Ethicon, NJ, USA).", 350), ("J2", "8.2", "(A, B) Microvascular coupler.", 400),
        ("J3", "8.3", "Proper vessel preparation.", 450), ("J4", "8.4", "Signs of microvascular trauma.", 450), ("J5", "8.5", "Spurt test.", 350),
        ("J6", "8.6", "Strip test to check vessel.", 450), ("J7", "8.7", "Seven main anastomotic techniques.", 450), ("J8", "8.8", "Ideal characteristics of an end-to-side anastomosis.", 300),
        ("J9", "8.9", "Methods of performing an arteriotomy.", 450), ("J10", "8.10", "End-to-side anastomosis. A–D, Running suture technique. E, Interrupted sutures.", 450),
        ("J11", "8.11", "Size discrepancies can be corrected by spatulation or longitudinal wedge resection.", 450), ("J12", "8.12", "Modified Kunlin’s technique for microsurgical end-to-end anastomoses.", 300)]:
    _k(_key, "j", f"Figure {_n}. {_cap}", f"Janis_ch008_fig{_n}.png", _w, [TJ8])
_t("JT1", "j", J8_1, "Table 8.1.", [TJ8])
# Michigan ch6
_k("M1", "m", "Figure 6-1. Vessel suturing technique in microsurgery. A: The “back wall” has been sutured and the surgeon is now beginning to suture the “front wall” of the anastomosis. The vessel dilator is placed into the lumen of the vessel, preventing the needle from inadvertently entering the back wall. B: The surgeon passes the needle through the other vessel wall at right angles.", "Michigan_ch006_fig6.1.png", 450, [TM6])
# Neligan V1 ch25 (page crops, sheets 2 to 4 and 6)
for _key, _n, _cap, _w in [
    ("N1", "25.1", "Horizontal vessel orientation allows both lumens of the vessel to be adequately visualized.", 300), ("N2", "25.2", "Loose intima.", 400),
    ("N3", "25.3", "Intraluminal irrigation of vessels.", 400), ("N4", "25.4", "Cross-sectional view of artery (left) and vein (right).", 450),
    ("N5", "25.5", "Sharp trimming of adventitia.", 350), ("N6", "25.6", "More radical resection of adventitia.", 350), ("N7", "25.7", "Gentle luminal dilatation of the vessel end.", 400),
    ("N8", "25.8", "Using artery forceps to bring the clamps together.", 400), ("N9", "25.9", "Interrupted suturing techniques by placement of three stay sutures at 120° or at 180° to ease subsequent placement of sutures.", 350),
    ("N10", "25.10", "Knot tying with a double throw.", 400), ("N11", "25.11", "(A,B) Placing a halving suture may facilitate accurate stitch placement when performing end-to-end anastomosis with interrupted suturing.", 500),
    ("N12", "25.12", "Back wall first.", 350), ("N13", "25.13", "Continuous suture. (A) Complete anastomosis using one continuous suture. (B) Using stay sutures placed at 180° and performing continuous sutures between the two and tying off to each stay suture prevents purse-stringing of the lumen.", 400),
    ("N14", "25.14", "Open-loop suture.", 400), ("N15", "25.15", "Sleeve anastomosis.", 400), ("N16", "25.16", "End-to-side anastomosis. Making the arteriotomy.", 400),
    ("N17", "25.17", "End-to-side anastomosis. In cases where there is insufficient length to rotate the vessel, the back wall needs to be sutured first.", 400),
    ("N18", "25.18", "Application of the coupler device. (A) The vessel is oriented at 90° to the applicator and the vessel end impaled evenly on the pins. (B) The vessel is anastomosed and released by turning the applicator handle.", 500),
    ("N19", "25.19", "Size-discrepant vessels. (A) The smaller vessel end can be dilated and stretched to match the larger one, cut obliquely to increase the diameter or a longitudinal side cut of the smaller vessel can be made. (B) The smaller vessel can be sutured as widely to as much of the larger vessel. A clip can be brought across obliquely to taper the remaining end of the larger vessel and may help to reduce turbulence.", 500),
    ("N20", "25.20", "Use of forceps to provide counterpressure to minimize trauma and separation of the intima.", 350),
    ("N21", "25.21", "Empty-and-refill test. (A) Direction of flow across the anastomosis. (B) Two atraumatic forceps are placed downstream of the anastomosis. (C) The forceps furthest away from the anastomosis is used to empty the vessel downstream. (D) The proximal forceps is released whilst the distal one continues to occlude the vessel. The vessel should immediately refill confirming patency.", 500),
    ("N22", "25.22", "Osteointegrated teeth in a fibula osteoseptocutaneous flap reconstructed neo-mandible. (A) Segmental defect of the mandible after tumor excision. (B) Double-barreled fibula inset. (C) Final appearance of the mandible after osteointegrated teeth implantations.", 300),
    ("N23", "25.23", "Perforator flap harvest via an intramuscular dissection of the perforators. *Perforator. *****Source artery of the perforators: descending branch of the circumflex iliac artery. The white dotted line shows the edge of the dissected vastus lateralis muscle.", 450),
    ("N24", "25.24", "Chimeric flap with muscle and skin component.", 450), ("N25", "25.25", "Thinning of a thick cutaneous flap. Image shows the edge of the flap where flap has been excised safely to thin the flap according to requirements.", 450)]:
    _k(_key, "a", f"Neligan V1 Figure {_n}. {_cap}", f"Neligan_V1_chV1-25_fig{_n}.png", _w)
# other Neligan figures: V6 11.8 cropped (sheet4); the rest already in the collection
_k("V8", "a", "Neligan V6 Figure 11.8. Minimizing ischemic time is critical in proximal amputations, as muscle tissue is prone to injury even with short periods of ischemia. Vascular shunts are placed in such situations to re-establish circulation prior to repair of structures.", "Neligan_V6_chV6-11_fig11.8.png", 450)
_k("N50", "a", "Neligan V1 Figure 24.50. Vasoconstriction in surgical trauma and vascular damage in ischemia – reperfusion injury.", "Neligan_V1_chV1-24_fig24.50.png", 450)
_k("NV4", "a", "Neligan V4 Figure 3.4.8. Omentum VLNT anatomy.", "Neligan_V4_chV4-3.4_fig3.4.8.png", 400)
_k("NV5", "a", "Neligan V5 Figure 30.18. Venous insufficiency/congestion in a deep inferior epigastric perforator (DIEP) flap noted in situ (while flap is still perfusing on the deep inferior epigastric vessels).", "Neligan_V5_chV5-30_fig30.18.png", 500)
_k("NV27", "a", "Neligan V6 Figure 27.19. Venous flow coupler for continuous monitoring of buried flaps. The device contains a Doppler probe for detection of blood flow in order to confirm vessel patency for up to 7 days post-surgery.", "Neligan_V6_chV6-27_fig27.19.png", 400)
# Flaps (vector crops, sheets 4 to 6) and figures already in the collection; Table 29.2
_k("FL254", "a", "Flaps Figure 25.4. Graph showing the relationship between clamp size, recommended vessel diameter and clamp pressure. Vessel diameter refers to the external diameter of the vessel in its natural state of full dilatation.", "Flaps_ch025_fig25.4.png", 400)
_k("F301", "a", "Flaps Figure 30.1. Patient-centered decision-making tree. Involving five steps, this algorithm allows for an objective decision to be reached for patients with a failed first free flap reconstruction.", "Flaps_ch030_fig30.1.png", 350)
_k("F302", "a", "Flaps Figure 30.2. Reconstructive choices. Matched list of flap choices available for the failed free flap reconstruction (categorized by anatomic regions).", "Flaps_ch030_fig30.2.png", 350)
_k("FL13", "a", "Flaps Figure 13.19. Anatomy of the great and small saphenous veins.", "Flaps_ch013_fig13.19.png", 500)
_k("FL163", "a", "Flaps Figure 16.3. The pencil Doppler is used to monitor the arterial and venous signals following free flap reconstruction.", "Flaps_ch016_fig16.3.png", 450)
_t("FT292", "a", F29_2, "Flaps Table 29.2.")
# PRS Essentials ch22 (page crops, sheets 5, 6, 9)
for _key, _n, _cap, _w in [
    ("P1", "1", "Free tissue transfer (“free flap”) for breast reconstruction following mastectomy. Abdominal tissue is transferred to the former breast site, including the Deep and/or Superficial Inferior Epigastric Artery/Vein (DIEA/V, SIEA/V).", 350),
    ("P2", "2", "Right hand reconstruction following blast injury. Free tissue transfer of 3 toes, including bone, tendon, artery, vein, and nerve reconstruction. Lower image and x-ray are 15 years post-op. Patient has function and sensation.", 350),
    ("P3", "3", "Hand-sewn arterial anastomosis under the microscope. Interrupted 8-0 nylon sutures (0.04 mm) were used to sew two ~2.5 mm arteries together. A pair of silver “Acland” clamps obstructs blood flow to enable visualization.", 400),
    ("P4", "4", "Vein anastomosis using a vessel coupler. The end of each vein has been pulled through the rings and everted onto the sharp pins. As the coupler is closed, opposing pins will interdigitate to seal the veins together.", 400),
    ("P5", "5", "Clinical photograph (left) and sketch (right) of a free flap with 1 artery and 2 veins attached. Clamps have been removed with good flow/vessel filling. DIEA/V (Deep inferior epigastric artery/vein); IMA/V (internal mammary artery/vein); Superficial inferior epigastric vein (SIEV).", 500),
    ("P6", "6", "Breast reconstruction complicated by venous congestion of the left breast DIEP flap (upper right), while the right flap continued to have a good color (lower right).", 500)]:
    _k(_key, "a", f"PRS Essentials Figure {_n}. {_cap}", f"PRSEssentials_ch022_fig{_n}.png", _w, [TP22])
_k("P7", "a", "PRS Essentials Figure 7. Implantable Doppler used to monitor a left cheek free flap reconstruction. A small silastic cuff probe (left lower) is placed around the vessel (right) and connected to an external flow monitor (upper left).", "PRSEssentials_ch022_fig7.png", 400, [TP22])
# Green's ch60 (60.22 cropped, sheet4; 60.7 already in the collection) and Review of PRS (already in the collection)
_k("GR7", "a", "Green's Figure 60.7. A, Interposition vein grafting may be used to repair damaged arterial segments that would be under tension with an end-to-end repair.", "Greens_ch060_fig60.7.png", 350, [TG60])
_k("GR22", "a", "Green's Figure 60.22. Technique of local bypass using reversed saphenous vein to go around the occluded segment.", "Greens_ch060_fig60.22.png", 350, [TG60])
_k("R21", "a", "Review of PRS Figure 2.1. The cascade of clotting factors and sites of action of warfarin and heparin.", "ReviewPRS_ch002_fig2.1.png", 500, [TR2])
_k("R19", "a", "Review of PRS Figure 26.19. Groin flap elevation. (A) The dominant pedicle is the superficial circumflex iliac artery; (B) venae comitantes and superficial circumflex iliac vein.", "ReviewPRS_ch026_fig26.19.png", 450, [TR26])
# Generated diagrams (work/gen005.py; every label from a source sentence on the card that carries it)
for _key, _f, _src, _cap, _w in [
    ("GPAP", "papaverine_mechanism", "ASPS in-service rationale", "Papaverine as a phosphodiesterase inhibitor.", 350),
    ("GSLE", "sle_hypercoagulability", "ASPS in-service rationale", "Systemic lupus erythematosus and hypercoagulability.", 350),
    ("GRTPA", "rtpa_salvage", "Grabb Ch. 5", "rt-PA in flap salvage.", 350),
    ("GFOG", "fogarty_thrombectomy", "Grabb Ch. 5", "Direct mechanical thrombectomy.", 350),
    ("GTX", "restrictive_transfusion", "Grabb Ch. 5", "Restrictive transfusion strategy.", 350),
    ("GDEX", "dextran", "Michigan Ch. 6 and Janis Ch. 8", "Dextran actions and adverse effects.", 450),
    ("GTIM", "thrombosis_timing", "ASPS in-service rationale and Grabb Ch. 5", "Timing of microvascular thrombosis.", 500),
    ("GSAL", "salvage_rates", "ASPS in-service rationale", "Flap salvage rates by cause.", 400),
    ("GTPA", "tpa_revision", "ASPS in-service rationale", "tPA as an adjunct to microanastomotic revision.", 450)]:
    _k(_key, "a", f"Diagram (generated from {_src}). {_cap}", f"Gen_ch005_{_f}.png", _w, [GENT])

A = {
 # flap selection and tissue tolerance
 "lmY666r!6s": ["N23", "N24", "N25"], "bWM9!2$lsB": ["G1", "N22"], "p/H/_/X~Bi": ["V8", "N24", "N50"], "qD+VEeRkU6": ["V8", "G1", "N22"],
 "JXoOYtbrEw": ["G1", "N22"], "QjYIqHXPq1": [], "p5CJgnlcvx": ["G1", "G2"], "+nfOy0bERF": [], "wB71+uY/qB": [],
 "ZcaoRTMFni": ["R19"], "d03b340/Bs": ["P2"], "zESrsB6Wvi": ["NV4", "G706"], "0xLZA/5D8c": ["G705"], "tCh9CK1W2e": ["P1"], "VdIY4SEQTs": ["V8"],
 "qm+WLiRsPF": ["P5", "P1"], "RnGz48FUGF": ["G5"],
 # vessel preparation
 "k.qg#/:a]C": ["G6", "J3", "N5", "N6", "N4", "N2"], "S5a2mWzzbs": ["G6", "N2", "J4", "N5", "N6"], "91yMCnIjRa": ["N3", "R21"],
 "as1t7b9aDh": ["FL254", "N8", "J4"],
 # sutures and anastomotic technique
 "NykU0lwp3w": ["JT1", "J1", "P3"], "vIJommaJzP": ["JT1", "J1", "P3"], "PR+SquONBV": ["N9", "J7"],
 "k7ggGMRPBX": ["N9", "N11", "J7", "M1"], "RNucuDUY9n": ["N19", "J11", "J7", "N13", "N14", "N10"], "MYUIUliKpr": ["J11", "N19", "J12", "N15", "N7"],
 "nxfeBEAn3t": ["M1", "G9", "N12", "N20", "N1"], "oRHuPdHB9Z": ["J8", "J9", "N16", "J10"], "mTOHLeq24q": ["J10", "N17", "J8", "N16"],
 # coupler
 "5LmEowRIGh": ["J2", "N18", "P4"], "75fCVb8Z1B": ["J2", "N18", "P4"], "HTBh4v8uCQ": ["J2", "N18", "P4"], "LgcG9T+Aqe": ["N18", "J2"],
 # completion and patency testing
 "P[Lm5H(V|b": ["P5"], "o!EQ`Hjr%/": ["G10", "J6", "N21", "J5"], "kuEpE78S[H": ["G10", "J6", "N21"],
 # vein grafts
 "ipy=;13yA=": ["GR7", "GR22"], "qAuq@FBb<": ["GR7"], "lN(;8*=Qk3": ["FL13", "GR22"], "i+pCk<sf1L": ["GR7", "GR22"], "hpcB=agv_$": ["GR7", "GR22"],
 "i0F(NZ}Ewj": ["GR7"], "zW52KDUp1B": ["GR22", "GR7"],
 # pharmacology
 "oE3@7{yN3|": ["N50"], "uH]|fT`sZM": ["N50"], "s0i0w9qFiY": ["GPAP", "N50"], "fU5Gl593Gg": ["N3", "R21"], "ZxHO14cKs/": ["R21"],
 "P3LCJV7MG5": ["GSLE", "R21"], "lB9ahXDhxe": ["GDEX"], "GnYisbIYNX": ["N50"], "bYrmMMhEw5": ["GTX"],
 # monitoring, thrombosis and salvage
 "4qyP51GpR3": ["P6", "FL163", "P7", "NV27"], "pAVZykhrAw": ["P7", "NV27", "FL163", "G11"], "CQwYKOcuka": ["GTIM"],
 "cHl+wepW0p": ["P6", "NV5"], "bCs8J/AQLf": ["NV5", "P6"], "vnU8I?Z:b;": ["GSAL", "P6"], "C0K=g7YSn8": ["NV5", "P6"], "bJq?l&z^t#": ["GR7", "F301"],
 "HqcoSSFgAm": ["F301", "F302"], "QkgDlcwXCp": ["GRTPA"], "RZ49VJj6By": ["GTPA"], "+Rt7ebIA8O": ["GFOG"],
 # Caprini notes of other chapters (Flaps Table 29.2)
 "KedympieTH": ["FT292"], "u4UNSdYcNg": ["FT292"],
}
figrun.apply(5, NEW, UPD, K, A, strict=True)

FIGSCOPE = ["grabb 5", "janis 8", "michigan 6", "neligan V1-25", "prs_essentials 22", "flaps 25", "flaps 28", "flaps 29", "flaps 30"]
TBLSCOPE = FIGSCOPE
FIGUSED = {"grabb9:5:5.6": "Grabb.Smith.9th I.png", "grabb9:5:5.10": "Grabb.Smith.9th I copy.png"}   # confirmed by the Figure 5.6 and 5.10 captions beside them on k.qg#/:a]C, o!EQ`Hjr%/ and kuEpE78S[H
_NOIMG = "; only the labels and leader lines render in this PDF, the drawing itself is missing, so there is no image to place"
_NOPHOTO = "; the photograph is missing from this PDF (only arrows and panel letters render), so there is no image to place"
FIGSKIP = {
 "grabb9:5:5.3": "photographs of microsurgical instruments and a green sizing background mat; equipment, no finding, sign or step",
 "prs_essentials:22:8": "photograph of residents practicing microsurgical technique in a training laboratory; no finding, sign or step",
 "prs_essentials:22:9": "hand-sewn anastomosis on a chicken-vessel training model; a training set-up, no finding, sign or step",
 "flaps2:25:25.1": "a selection of microsurgical instruments (equipment)" + _NOIMG,
 "flaps2:25:25.2": "Pierse forceps with a hole in the tip (equipment)" + _NOIMG,
 "flaps2:25:25.3": "microvascular coupler system" + _NOIMG,
 "flaps2:25:25.5": "placement of the second half of the second suture" + _NOIMG,
 "flaps2:25:25.6": "steps of the one way up anastomosis" + _NOIMG,
 "flaps2:25:25.7": "steps of continuous suture technique" + _NOIMG,
 "flaps2:25:25.8": "spiral interrupted suturing" + _NOIMG,
 "flaps2:25:25.9": "arteriotomy with a stay stitch" + _NOIMG,
 "flaps2:25:25.10": "radial suture placement at an arteriotomy" + _NOIMG,
 "flaps2:25:25.11": "oblique cut for a 2:1 to 3:1 vessel size mismatch" + _NOIMG,
 "flaps2:25:25.12": "suturing of vessels with severe size discrepancy" + _NOIMG,
 "flaps2:25:25.13": "beveling the vessel edge" + _NOIMG,
 "flaps2:25:25.14": "positioning of the hands" + _NOIMG,
 "flaps2:25:25.15": "discrepancy in vessel wall thickness" + _NOIMG,
 "flaps2:25:25.16": "ligating the vein when harvesting a vein graft" + _NOIMG,
 "flaps2:28:28.1": "implantable Doppler sleeve kinking a vein with thrombus" + _NOPHOTO,
 "flaps2:28:28.2": "scalp flap inset with a triangular extension to avoid pedicle tension (case)" + _NOPHOTO,
 "flaps2:28:28.3": "double paddle thigh flap with bedside suture release (case)" + _NOPHOTO,
 "flaps2:28:28.4": "skin marking warning against pedicle compression" + _NOPHOTO,
 "flaps2:28:28.5": "twisted pedicle in a subcutaneous tunnel with arterial ischemia (case)" + _NOPHOTO,
 "flaps2:28:28.6": "milking test" + _NOPHOTO,
 "flaps2:28:28.7": "thrombosed DIEP flap vein with clot retrieved by Fogarty catheter (case)" + _NOPHOTO,
 "flaps2:30:30.3": "failed DIEP flap salvaged with latissimus flap and implant (case result)" + _NOPHOTO,
 "flaps2:30:30.4": "free jejunal flap monitoring segment with venous congestion and repeat transfer (case result)" + _NOPHOTO,
 "flaps2:30:30.5": "DIEP flap with irreversible pedicle thrombosis salvaged with latissimus flap (case result)" + _NOPHOTO,
}
TBLSKIP = {"flaps2:29:tbl29.1": "revised cardiac risk index predictors and probability of cardiac events; general perioperative cardiac risk, and no card in the collection covers cardiac risk stratification (a card gap, not placed)"}
NOTES = NOTES + [
 "FIGURE RERUN 2026-10-28 (U.9). Scope with Kim: the full proposed scope (Grabb 5, Janis 8, Michigan 6, Neligan V1-25, PRS Essentials 22, Flaps 25, 28, 29, 30). No Text or Extra change.",
 "Flaps ch25 (except Figure 25.4), ch28 and Figures 30.3 to 30.5 have no drawing or photograph in this PDF (labels, arrows and panel letters only), the same fault met in Flaps ch22 and ch27; omitted for that reason.",
 "Placed from outside the scope: Neligan V1 Figure 25.5 (sharp trimming of adventitia, not in the figure index); Neligan V6 Figure 11.8 and Green's Figure 60.22 (cropped); Grabb 70.5, 70.6, Neligan V1 24.50, V4 3.4.8, V5 30.18, V6 27.19, Flaps 13.19, 16.3, Review of PRS 2.1 and 26.19 (already in the collection, referenced by name).",
 "Flaps Table 29.2 (Caprini) placed on the Caprini notes KedympieTH and u4UNSdYcNg of other chapters; their point values (family history of thrombosis 3, major surgery over 45 minutes 2) match the table.",
 "Card gap logged for a future update run: revised cardiac risk index (Flaps Table 29.1).",
 "Grabb Figures 5.6 and 5.10 are already in the collection as pasted files ('Grabb.Smith.9th I.png' under the Figure 5.6 caption on k.qg#/:a]C; 'Grabb.Smith.9th I copy.png' under the Figure 5.10 caption on o!EQ`Hjr%/ and kuEpE78S[H): recorded in FIGUSED and reused by name (5.6 also placed on S5a2mWzzbs); no second copy shipped.",
 "Papaverine notes oE3@7{yN3| and uH]|fT`sZM keep a Wikipedia structure image in Extra in the pre-v14 form; Extra is not touched by a figure rerun, so it was left as it is.",
 "Generated diagrams (tier 3, tag Generated.Figure::Microsurgery): s0i0w9qFiY, P3LCJV7MG5, QkgDlcwXCp, +Rt7ebIA8O, bYrmMMhEw5, lB9ahXDhxe, CQwYKOcuka, vnU8I?Z:b;, RZ49VJj6By. No textbook figure shows these facts, and web figures cannot be fetched from this session.",
 "Pharmacology, anticoagulation and perioperative notes carry topic-level figures (vasoconstriction in ischemia, clotting cascade, intraluminal irrigation); no textbook figure shows their tested fact.",
]
