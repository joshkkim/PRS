import sys, os; sys.path.insert(0, os.path.expanduser("~/mnt/Anki/_ClaudeProject/scripts")); import upd
SOURCES = ["Grabb ch6", "Michigan ch3 Grafts", "ISE Skin, fat cartilage deck (2010-2024)", "Hoppe in-service review: Skin/fat/cartilage Grafting"]
G = " [Grabb Ch. 6]"; M = " [Michigan Ch. 3]"; I = " [ASPS in-service rationale]"; H = " [Hoppe in-service review]"
XT = dict(m=upd.tag("michigan", 3))
BR = "!!PSU::Board.Recall::Grafts"
F61 = 'Figure 6.1. Cross section of human skin demonstrating differences between full-thickness and split-thickness skin graft.<br><img src="GrabbSmith9_ch06_fig6.1.png" style="width: 500px;">'
F63 = 'Figure 6.3. Combined approach with skin substitute and skin grafting: open ankle fracture wound, Integra applied, vascularized neodermis after negative-pressure therapy, split-thickness graft, and healed result.<br><img src="GrabbSmith9_ch06_fig6.3.png" style="width: 500px;">'
T31 = ('<b>Table 3-1. Comparison between split-thickness and full-thickness skin grafts.</b><br><table border="1" cellpadding="3" style="border-collapse:collapse;"><tr><th>Split-thickness</th><th>Full-thickness</th></tr>'
       '<tr><td>Epidermis and part of dermis</td><td>Epidermis and entire dermis</td></tr><tr><td>More robust, easier take</td><td>Less robust, need more optimal recipient conditions</td></tr>'
       '<tr><td>Greater secondary contraction, less primary</td><td>Greater primary contraction, less secondary</td></tr><tr><td>Donor site heals by reepithelialization, can be reharvested</td><td>Donor site closed primarily</td></tr>'
       '<tr><td>Hair growth through graft not possible</td><td>Hair growth possible, with donor site characteristics</td></tr><tr><td>Limited ability to grow in children</td><td>Retain ability to grow in children</td></tr></table>' + M)
T32 = ('<b>Table 3-2. Comparison between cortical and cancellous bone grafts.</b><br><table border="1" cellpadding="3" style="border-collapse:collapse;"><tr><th>Cortical</th><th>Cancellous</th></tr>'
       '<tr><td>Nonporous, lamellar</td><td>Porous, trabecular</td></tr><tr><td>Structural support</td><td>Stimulates healing and bony ingrowth, easily remodeled</td></tr>'
       '<tr><td>Less osteoinductive and osteoconductive</td><td>More osteoinductive and osteoconductive</td></tr><tr><td>Slower revascularization</td><td>More quickly revascularized</td></tr></table>' + M)

NEW = [
# ---------------- skin graft physiology and numbers
dict(t="Primary contraction is over {{c1::40%}} in full-thickness grafts and under {{c2::20%}} in split-thickness grafts.",
     m="Primary contraction: occurs at the time of graft harvest/application. Due to elastin fibers in dermis. Greater in FTSGs (over 40%) compared with STSGs (under 20%)."+M+"<br>"+T31),
dict(t="Secondary contraction of a skin graft occurs over {{c1::6 to 18 months}} and is greater in split-thickness grafts.",
     m="Secondary contraction: occurs after graft take, during healing phase of graft over 6 to 18 months. Greater in STSGs. Dermal components of FTSGs suppress myofibroblast activities responsible for secondary contraction."+M),
dict(t="Wider meshing of a skin graft results in {{c1::more::more/less}} secondary contraction.",
     a="Studies have shown that thicker grafts result in decreased scar depth and secondary contraction, whereas thinner grafts contract more. Wider meshing results in more secondary contraction."+I,
     m="Meshed grafts increase secondary contraction (may be desired in some locations, but should be avoided over joints and face)."+M, tags=[BR]),
dict(t="Revascularization of a skin graft, the ingrowth of capillaries, occurs at {{c1::4 to 7 days}}.",
     m="Revascularization (4 to 7 days): ingrowth of capillaries into graft."+M,
     g="Current thinking emphasizes angiogenesis through the fibrin interface beginning about 1 day post graft, with reperfusion of the native circulation beginning within 2 to 3 days until roughly day 10."+G),
dict(t="During imbibition a skin graft becomes edematous and gains up to {{c1::30-40%}} in mass.",
     a="Immediately after placement onto the wound, the graft becomes edematous and may increase its mass up to 30 to 40%."+I, tags=[BR]),
dict(t="Reinnervation of a skin graft begins {{c1::2 to 4 weeks}} after grafting.",
     x="split-thickness: sensation returns quicker<br>full-thickness: more complete innervation",
     m="Reinnervation begins 2 to 4 weeks after grafting. Process takes several months to years. STSGs regain sensation quicker, but FTSGs regain more complete innervation."+M),
dict(t="Sensation returns to a skin graft in the order {{c1::pain}}, then {{c2::touch}}, then {{c3::temperature}}.", m="Pain returns first, then touch, then temperature."+M),
dict(t="In a skin graft, sweating assumes the characteristics of the {{c1::recipient}} site, whereas sebaceous glands and hair retain those of the {{c2::donor}} site.",
     m="Sweating assumes characteristics of recipient site when glands are reinnervated. Sebaceous glands retain characteristics of donor site. Hair growth: assumes characteristics of donor site, but only has potential to return after FTSGs."+M),
dict(t="In children, {{c1::full::split/full}}-thickness skin grafts retain the ability to grow.",
     m="Growth potential: STSGs have limited ability to grow in pediatric patients, FTSGs have potential to grow."+M+"<br>"+T31),
dict(t="The major cause of skin graft failure is {{c1::hematoma}}.",
     x="[GRABB: inadequate nutrition from the wound bed and shear; MICHIGAN and IN-SERVICE: hematoma]",
     m="Hemostasis: hematoma is the major cause of graft failure."+M,
     a="The most important aspect of recipient site management to optimize graft survival and outcome in this patient undergoing dorsal hand skin grafting is meticulous hemostasis. This is because hematoma is the leading cause of skin graft loss."+I, tags=[BR]),
dict(t="A split-thickness donor site reepithelializes from multipotent stem cells in the {{c1::hair follicles}}.",
     x="stem cells reside in the bulge area",
     a="Hair follicles contain multipotent stem cells that are activated upon wounding to provide cells for hair follicle and epidermal regeneration. In the hair follicle, stem cells reside in the bulge area."+I,
     g="At the donor site, retained follicular and adnexal structures enable healing by budding epithelialization."+G, tags=[BR]),
dict(t="A {{c1::semiocclusive}} dressing on a split-thickness donor site gives the fastest reepithelialization and the least pain.",
     x="Tegaderm, OpSite<br>petrolatum gauze such as Xeroform: nonmoist, most painful",
     m="Semiocclusive dressings encourage faster reepithelialization, least painful, nearly maintenance free, and keep wound moist."+M,
     a="Petrolatum-based dressings, such as Adaptic or Xeroform, are considered nonmoist dressings. Moist dressings at a skin graft donor site are associated with less pain as compared to nonmoist dressings."+I+"<br>Semi-occlusive (tegaderm) dressing on STSG donor site leads to most rapid re-epithelialization."+H, tags=[BR]),
dict(t="The best site for reharvesting a split-thickness skin graft is the {{c1::back}}.", m="It is possible to reharvest skin at the same site after donor site is healed; back is the best site for reharvesting."+M),
dict(t="Glabrous palmar skin has {{c1::Meissner}} corpuscles in the dermal papillae and Vater-Pacini corpuscles in the deep dermis.",
     x="grafts from nonglabrous skin lack these and regain sensibility poorly<br>no pilosebaceous structures in glabrous skin",
     a="The skin on the palm has specialized, encapsulated nerve endings called Meissner corpuscles in the dermal papillae and Vater-Pacini corpuscles in the deep dermis. These special dermal neural mechanoreceptors are unique to glabrous skin. Skin grafts from nonglabrous donor sites lack this feature and will have poor return of sensibility."+I+"<br>Glabrous skin (palm) characterized by neural mechanoreceptors and absence of pilosebaceous structures."+H,
     g=F61, tags=[BR]),
# ---------------- technique (Grabb)
dict(t="Common full-thickness skin graft donor sites are postauricular, upper eyelid, {{c1::supraclavicular}}, inguinal, and medial antebrachial skin.",
     g="Common harvest sites include postauricular, upper eyelid, supraclavicular, inguinal, and medial antebrachial skin."+G,
     m="Common harvest sites: preauricular, supraclavicular, forehead sites for head and neck recipient sites; groin, lower abdomen, and medial forearm for hand recipient sites."+M),
dict(t="A full-thickness skin graft is elevated just deep to the reticular dermis at the level of the {{c1::subdermal plexus}}.",
     g="A sharp knife is used to elevate the dermis-epidermis unit from the underlying adipose tissue just deep the reticular dermis at the level of the subdermal plexus, trying to leave as little adipose tissue on the graft as possible."+G+"<br>"+F61),
dict(t="After injecting local anesthetic with epinephrine, at least {{c1::10 minutes}} should elapse before graft harvest.",
     x="vasodilation from the amide comes first, epinephrine vasoconstriction is slower",
     g="At least 10 minutes elapses from injection to harvest, because time frames shorter than this enable the vasodilatory effect of the amide anesthetic to take hold but not the vasoconstricting effect of the epinephrine, which is slower onsetting."+G),
dict(t="A powered dermatome enters the skin at {{c1::45°}} and is then lowered to nearly parallel.",
     g="If a powered dermatome is being used, the operator then approaches the skin at a 45° angle and allows the blade to enter the dermis to the maximum depth that has been set. Once the initial cut is made at 45°, the angle of incidence should be reduced to virtually parallel."+G),
dict(t="A tie-over bolster is left in place for {{c1::5 to 7 days}}.", g="The silk sutures are then tied over this bundle of petroleum gauze and cotton balls. This will stay in place for 5 to 7 days, most often."+G),
dict(t="Negative-pressure bolstering of a skin graft uses continuous suction at {{c1::100 to 125 mm Hg}} for 4 or 5 days.",
     g="Common settings include low, continuous suction at 100 to 125 mm Hg negative pressure. This dressing most often stays in place for 4 or 5 days."+G),
dict(t="Routine split-thickness skin grafts are meshed at {{c1::1.5:1}}.", x="extreme cases: up to 9:1",
     g="Although many routine wounds are grafted with split-thickness skin grafts meshed 1.5:1, larger and less ideal wounds may require more expanded grafts. Widely expanded meshing up to 9:1 may be employed in extreme situations."+G,
     m="1.5:1 meshing is most commonly used to allow egress of fluid or blood."+M),
dict(t="The {{c1::Meek}} micrografting technique is used mostly for burns over 30% total body surface area and poor quality wound beds.",
     g="Variations of the Meek micrografting technique, using small, widely meshed pieces of skin, have seen a resurgence of use, most commonly in over 30% total body surface area burns and poor quality wound beds."+G),
dict(t="Granulation tissue is debrided tangentially before grafting because its most superficial millimeter carries the highest {{c1::bacterial count}}.",
     g="There is a substantially greater bacterial count in the most superficial millimeter or so of granulation tissue compared to deeper tissue, so tangential debridement, such as curettage, provides the optimal wound bed."+G),
dict(t="With negative-pressure bolstering, skin grafts on irradiated wound beds take in over {{c1::85%}} of patients.",
     g="There have been at least two large series published from high-volume centers demonstrating adequate skin graft take in more than 85% of patients, eliminating the need for further operations. Much of this paradigm reversal is attributed to the widespread utilization of negative-pressure therapy as a bolster technique."+G),
dict(t="Subcutaneous fat of the {{c1::face}} is richly vascularized and accepts skin grafts as readily as muscle or fascia.",
     g="Fat tissue in the face, and to some extent the neck, is richly vascularized and will often accept skin grafts as readily as muscle or fascia."+G),
dict(t="Exposed skull without periosteum can be skin grafted after the {{c1::diploe}} is intentionally exposed.",
     g="Exposed medullary bone can be carefully grafted, a fact which is most often leveraged in skull reconstruction when the diploe is intentionally exposed and covered with skin graft."+G),
dict(t="A bolster is not used when a skin graft is placed over a transferred {{c1::muscle flap}}.",
     x="avoids compression and allows flap checks",
     m="Bolster not used when graft placed over a transferred muscle flap (e.g., soleus flap for lower extremity defect) due to undesired compression and need to check flap viability."+M),
dict(t="Excess harvested skin graft can be stored at {{c1::4°C}} for several weeks.", m="Excess harvested skin may be stored on donor site or at 4°C for several weeks (viability of graft decreases with time) to use for delayed application."+M),
dict(t="A full-thickness skin graft should never be harvested from the {{c1::volar wrist}}.", x="social stigma of a wrist scar",
     m="Harvest of FTSGs from volar wrist should never be performed due to social stigma of wrist scar."+M),
dict(t="Reverdin is credited with developing the {{c1::pinch graft}}.", g="A Swiss surgeon, Reverdin, is credited with developing the pinch graft technique in the mid-1800s."+G),
dict(t="The Ollier-Thiersch graft is a {{c1::split-thickness}} skin graft with minimal dermal inclusion, and the Wolfe-Krause graft is {{c2::full-thickness}}.",
     g="The split-thickness skin graft is attributed to Ollier of France and similarly to Thiersch of Germany, leading to the term Ollier-Thiersch graft, with minimal dermal inclusion. In the 1870s, several German surgeons, including Wolfe, Lawson, and Krause, described and popularized the use of full-thickness skin grafts."+G),
# ---------------- skin substitutes
dict(t="The dermal layer of Integra is bovine collagen with {{c1::chondroitin-6-sulfate}} glycosaminoglycan.",
     g="The first dermal replacement matrix, Integra, is still popular today, consisting of bovine collagen and chondroitin-6-sulfate glycosaminoglycan as dermis and silicone sheeting as the epidermis."+G+"<br>"+F63,
     a="The dermal replacement layer is composed of a cross-linked bovine tendon collagen-glycosaminoglycan (chondroitin-6-sulfate) matrix."+I),
dict(t="Negative-pressure therapy over a dermal regeneration template {{c1::increases::increases/decreases}} matrix take.",
     a="The application of negative-pressure therapy results in an increase in matrix take."+I, g=F63, tags=[BR]),
dict(t="Exposed extensor tendon without paratenon is covered with {{c1::artificial dermis}} followed by skin grafting, which allows tendon gliding.",
     a="Split-thickness and full-thickness skin grafting directly over extensor tendons will lead to scarring due to lack of paratenon. Paratenon is necessary for tendon gliding. The use of artificial dermis can allow for tendon gliding."+I, g=F63, tags=[BR]),
dict(t="Exposed skull without periosteum in a poor surgical candidate is managed with a {{c1::bilaminar dermal matrix}} followed by staged skin grafting.",
     g="A 72-year-old patient with multiple medical comorbidities sustains a full-thickness scalp injury with a 5 cm2 area of exposed skull without periosteum. Most appropriate definitive management: early bilaminar dermal matrix application followed by staged skin graft reconstruction."+G),
dict(t="Apligraf does not take like a skin graft, and instead its viable cells release {{c1::growth factors and matrix proteins}}.",
     a="Apligraf and OrCel are bilayered constructs of bovine collagen with human keratinocytes and fibroblasts. Although it appears like normal skin, it does not take like a skin graft, but rather the viable cells in the construct release and stimulate growth factors and matrix."+I+"<br>Apligraf release matrix proteins to promote growth."+H, tags=[BR]),
dict(t="{{c1::MatriDerm}} is a dermal replacement matrix that accepts a skin graft in a single stage.", g="Options also exist for dermal replacement matrices accepting of skin grafting in a single stage, such as MatriDerm."+G),
dict(t="RECELL sprays noncultured autologous cells and expands the donor to recipient ratio to {{c1::1:80}}.",
     g="The RECELL method allows immediate spraying of noncultured autologous cells, expanding donor site to recipient site size ratios to 1:80."+G),
dict(t="The lowest bacterial count that causes loss of a cultured epithelial autograft is {{c1::10<sup>2</sup>}}.", a="Lowest bacterial count that will lead to infection of CEA is 10^2."+H, tags=[BR]),
# ---------------- bone grafts
dict(t="{{c1::Osteoconduction}} is the scaffold function by which a graft allows ingrowth of host capillaries and osteoprogenitor cells.",
     x="creeping substitution<br>example: nonvascularized cortical bone graft",
     m="Osteoconduction: scaffold or template function that graft provides to allow ingrowth of capillaries, osteoprogenitor cells, and matrix components from host tissue. (Example: nonvascularized bone graft)"+M,
     a="Osteoconduction (creeping substitution) is the primary method by which cortical bone grafts heal."+I, tags=[BR]),
dict(t="{{c1::Osteoinduction}} is the recruitment of host stem cells to form osteoblasts by growth factors such as BMP in the graft.",
     x="example: cancellous bone, demineralized bone matrix",
     m="Osteoinduction: growth factors (BMPs) present within graft recruit host stem cells to form bone-producing cells (osteoblasts). (Example: cancellous bone)"+M,
     a="Osteoinduction refers to the direct stimulation of mesenchymal cells at the recipient site by bone morphogenetic protein to differentiate into osteoprogenitor cells."+I, tags=[BR]),
dict(t="{{c1::Osteogenesis}} is the production of new bone by graft cells that survive transplantation.",
     x="primary healing mechanism of vascularized bone and cancellous grafts",
     m="Osteogenesis: production of new bone by cells in graft that survive transplantation. (Example: vascularized bone graft)"+M,
     a="Osteogenesis is the formation of new bone by cells in a flap/graft that survive the transfer. This is the primary mechanism by which a vascularized bone graft heals."+I, tags=[BR]),
dict(t="{{c1::Osseointegration}} is the direct chemical bonding of an alloplast to bone without intervening fibrous tissue.",
     x="hydroxyapatite: osteoconduction and osseointegration",
     a="Osseointegration is defined as the direct chemical bonding of an alloplast to the surface of bone without an intervening layer of fibrous tissue. Hydroxyapatite is a bone substitute that has capacity for both osteoconduction and osseointegration."+I, tags=[BR]),
dict(t="Compared with cortical bone grafts, cancellous grafts are {{c1::more::more/less}} osteoinductive and osteoconductive and revascularize faster.", m=T32,
     a="Cancellous bone grafts offer superior osteogenesis, osteoinduction, and graft take in comparison with cortical grafts and allografts."+I, tags=[BR]),
dict(t="Large segmental defects of the femur and tibia are reconstructed with intercalary allografts because of their high {{c1::mechanical strength}}.",
     a="Large defects of the femur and tibia are typically reconstructed with intercalary allografts due to their high mechanical strength. This type of reconstruction can be augmented with an intramedullary free fibula flap."+I, tags=[BR]),
dict(t="Calvarial bone graft uses the outer table in adults and both tables in children because of the osteogenic potential of the {{c1::dura}}.",
     m="Cranium: large quantity of cortical bone (outer table used in adults; both inner and outer tables used in children due to osteogenic potential of dura)."+M),
dict(t="The diploic space is not fully formed until age {{c1::4}}, so split calvarial graft cannot be harvested before then.", x="use particulate graft",
     a="Diploic space has not fully formed until 4y, difficult to harvest split calvarial prior to this, use particulate."+H, tags=[BR]),
dict(t="The optimal ribs for rib graft harvest are ribs {{c1::five through seven}}.", x="seventh rib lies over the abdominal cavity, lowering pneumothorax risk",
     a="Ribs five through seven are commonly described as the ideal sites for harvesting because of ease of access and ample bone material. The seventh rib has the added advantage of being situated over the abdominal cavity, reducing the risk for pneumothorax during harvest."+I, tags=[BR]),
dict(t="{{c1::Gerdy tubercle}} on the proximal lateral tibia is a source of cancellous bone graft.",
     a="The lateral tibial tubercle (Gerdy's tubercle), on the proximal lateral tibia, is an excellent source of cancellous bone graft."+I, tags=[BR]),
dict(t="Freeze-dried bone allografts have {{c1::lower::lower/higher}} immunogenicity and disease transmission risk than fresh-frozen allografts.",
     m="Freeze-dried allografts have higher availability, lower immunogenicity, and lower risk of disease transfer compared with fresh-frozen allografts."+M),
# ---------------- cartilage and composite grafts
dict(t="The most consistent complication of costal cartilage grafting is {{c1::warping}}.", x="worse when perichondrium is left on the graft",
     a="The most consistent complication of costal cartilage grafting is the propensity to warp or change shape over time. This may be due to the presence of perichondrium or the nonuniform composition of the matrix."+I,
     m="Costal cartilage disadvantages: tend to warp with time, donor site morbidity (pneumothorax and pain)."+M, tags=[BR]),
dict(t="Cartilage warping is reduced by symmetric carving and waiting at least {{c1::30 minutes}} after carving before placement.",
     m="Symmetric carving, K-wire stabilization, harvest without perichondrium, making central rather than peripheral cuts, and waiting at least 30 minutes after carving before placement at recipient site can be employed to decrease warping."+M,
     a="Minimize cartilage warping by symmetrically carving at least 30min prior to insertion."+H, tags=[BR]),
dict(t="The most common long-term complication of auricular cartilage harvest is {{c1::sensory impairment}}.",
     a="In long-term follow-up, sensory impairment was the most common complication of ear cartilage harvest."+I+"<br>Sensory impairment most common long term complication of auricular cartilage harvest."+H, tags=[BR]),
dict(t="Auricular cartilage is {{c1::elastic}} cartilage, whereas septal and costal cartilage are {{c2::hyaline}}.",
     m="Hyaline cartilage: trachea, larynx, nasal septum, nasal ala, and ribs. Elastic cartilage: external ear, external auditory meatus, eustachian tube, and epiglottis."+M),
dict(t="A scored cartilage graft bends {{c1::away from}} the scored side.", m="Scoring allows graft to be shaped (bending away from scored side)."+M),
dict(t="Autologous cartilage grafts resorb less than {{c1::20%}}.", m="Limited inflammatory reaction with little graft resorption (under 20% in autografts)."+M,
     a="Cartilage has least resorption and loss of volume of commonly used grafts."+H),
dict(t="No portion of a composite graft should be more than {{c1::1 cm}} from a wound edge.", x="revascularizes only from the wound edges<br>surviving width limited to 1.0 to 1.5 cm",
     m="Initial survival dependent on revascularization solely from wound edges; thus no portion of the graft should be over 1 cm from wound edges. Metabolic demand of graft limits size that will survive to 1.0 to 1.5 cm width."+M),
dict(t="An atypical mycobacterial infection presents {{c1::weeks}} after surgery without systemic signs and with negative routine cultures.",
     a="Atypical mycobacterial infection presents weeks after surgery without systemic signs and negative cultures."+H, tags=[BR]),
]
UPD = {
 "x]dlB}T9d|": dict(add=dict(x="[GRABB: dermis pale and less shiny; MICHIGAN: dermal side is the shiny side, placed down]", m="Dermal side of skin graft can be distinguished from epidermal surface by its shiny appearance (graft placed shiny side [dermis] down)."+M)),
 "OM|{QvUuI6": dict(add=dict(m="Perform recipient site tissue culture if history or concern for infection (counts under 10^5 CFU/g tissue for most pathogens required before grafting)."+M)),
 "salMSMon)w": dict(add=dict(m=T31)),
 "kluXRwiw7E": dict(add=dict(g=F61)),
 "K:0:jHIIzo": dict(add=dict(g=F61)),
 "f%yAeo6L<Z": dict(add=dict(x="[GRABB: inadequate nutrition and shear; MICHIGAN: hematoma is the major cause]", m="Hemostasis: hematoma is the major cause of graft failure. Graft failure (due to hematoma, seroma, infection, poor graft fixation, and smoking)."+M)),
 "tR(H10i-N!": dict(add=dict(g="The first dermal replacement matrix, Integra, is still popular today, consisting of bovine collagen and chondroitin-6-sulfate glycosaminoglycan as dermis and silicone sheeting as the epidermis."+G+"<br>"+F63)),
}
NOTES = ["Graft take, wound bed, meshing and donor-site basics from Grabb were already carded by hand; new cards come from Michigan ch3, the in-service deck, the Hoppe review, and Grabb's technique and skin-substitute sections.",
         "Bone, cartilage and composite graft cards are filed here because Grabb has no separate chapter for them.",
         "Fat-grafting questions in the Skin, fat cartilage deck belong to chapter 49 and were not re-carded.",
         "x]dlB}T9d|: Grabb calls the dermis pale and less shiny, Michigan calls the dermal side shiny; recorded on the card, not changed."]

# ======================= v14 rerun (2026-10-07): figures and tables only, no new cards, no Text or Extra change =======================
import json as _json
SOURCES += ["Rerun 2026-10-07 (figures and tables only): Grabb ch6 figures and Table 6.1", "Janis ch19 Tables 19.1 and 19.2", "Neligan V1 ch17 Skin grafting (figures 17.1 to 17.10, Table 17.1)",
            "Operative Techniques P8-23 Harvesting a Skin Graft", "Netter plate BP 1", "single figures from Neligan V1 ch19 and ch20, Green's ch44, Janis ch9 and ch16, PRS Essentials ch6, Review of PRS ch8, Operative Techniques P2-10 and P7-11"]
XT["j"] = upd.tag("janis", 19)
_TB = '<table border="1" cellpadding="3" style="border-collapse:collapse;">'
def _fig(cap, file, w=450): return f'{cap}<br><img src="{file}" style="width: {w}px;">'
_NV = "Neligan V1 Figure "; _N17 = "Neligan_V1_chV1-17_fig17."; _N19 = "Neligan_V1_chV1-19_fig19."; _N20 = "Neligan_V1_chV1-20_fig20."
_TJ9 = upd.tag("janis", 9); _TJ16 = upd.tag("janis", 16); _TG44 = upd.tag("greens", 44); _TPE = upd.tag("prs", 6); _TRP = upd.tag("review", 8)
GENTAG = "!!PSU::Generated.Figure::Grafts"
# key: (field, html, identity string used to avoid a second copy, tags the figure brings)
_K = {
 "G61": ("g", F61, "GrabbSmith9_ch06_fig6.1.png", []),
 "G62": ("g", _fig("Figure 6.2. Wound envisioned as geometric pattern to facilitate skin graft donor site measurement and preparation.", "GrabbSmith9_ch006_fig6.2.png", 300), "GrabbSmith9_ch006_fig6.2.png", []),
 "G63": ("g", F63, "GrabbSmith9_ch06_fig6.3.png", []),
 "GT1": ("g", '<b>Table 6.1. Predisposing factors to poor skin graft success.</b><br>' + _TB + '<tr><th>Medications/Exposures</th><th>Diseases/Conditions</th></tr>'
         '<tr><td>Chemotherapy</td><td>Congestive heart failure</td></tr><tr><td>Radiation (prior or planned)</td><td>Severe diabetes mellitus</td></tr><tr><td>Glucocorticoids</td><td>Obesity</td></tr>'
         '<tr><td>Smoking</td><td>Peripheral artery disease especially with venous stasis</td></tr><tr><td></td><td>Acquired immunodeficiency syndrome (though not human immunodeficiency virus infection alone)</td></tr></table>', "Table 6.1.", []),
 "T31": ("m", T31, "Table 3-1.", []),
 "T32": ("m", T32, "Table 3-2.", []),
 "JT1": ("j", '<b>Table 19.1. STSG versus FTSG.</b><br>' + _TB + '<tr><th></th><th>Advantages</th><th>Disadvantages</th></tr>'
         '<tr><td><b>STSG</b><br>All epidermis and part of dermis:<br>Thin: 5–12/1,000 inch<br>Medium: 12–16/1,000 inch<br>Thick: &gt;16/1,000 inch</td>'
         '<td>• Higher chance of graft survival due to decreased dermis<br>• Ability to reharvest from prior donor site<br>• Greater availability of donor sites<br>• Faster reinnervation</td>'
         '<td>• Greater secondary contracture<br>• Poor color/texture match<br>• Hair growth not possible</td></tr>'
         '<tr><td><b>FTSG</b><br>Includes all of dermis and epidermis</td>'
         '<td>• Less secondary contracture<br>• Ability to close donor site<br>• Better color/texture match<br>• Dermal appendages more likely to regenerate<br>• More robust reinnervation (pain, touch, then temperature)</td>'
         '<td>• Lower chance of graft survival<br>• The need to close donor site limits size of harvested graft</td></tr></table><br>FTSG, Full-thickness skin graft; STSG, split-thickness skin graft.', "Table 19.1.", []),
 "JT2": ("j", '<b>Table 19.2. Common donor site dressings.</b><br>' + _TB + '<tr><th>Xeroform (Covidien, Dublin, Ireland)</th><th>Mepitel (Molnlycke, Norcross, Georgia)</th><th>Aquacel Burn (ConvaTec, Bridgewater, NJ)</th><th>DuoDERM (ConvaTec, Bridgewater, NJ)</th></tr>'
         '<tr><td>Bismuth tribromophenate impregnated petroleum gauze</td><td>Transparent breathable silicone film</td><td>Silver impregnated hydrofiber</td><td>Hydrocolloid</td></tr>'
         '<tr><td>• Common dressing<br>• Widely available<br>• Inexpensive<br>• Antimicrobial<br>• Becomes dry dressing, forming eschar<br>• May demonstrate increased donor site pain</td>'
         '<td>• Nonadherent<br>• Moist wound environment<br>• Nonocclusive, allowing fluid egress<br>• Persistent drainage until epithelialization<br>• Can remain in place for 14 days</td>'
         '<td>• Antimicrobial<br>• Absorbent<br>• Nonocclusive<br>• Can remain in place for up to 21 days<br>• Forms dry eschar similar to Xeroform that is peeled off donor site</td>'
         '<td>• Hydrocolloid absorbs exudate to form soft gel<br>• Promotes moist environment<br>• Occlusive, waterproof<br>• Improved degree of epithelialization<br>• Dressing can remain in place for 7 days</td></tr></table>', "Table 19.2.", []),
 "J161": ("j", _fig("Figure 16.1. Layers of the skin with adnexal structures.", "Janis_ch016_fig16.1.png", 500), "Janis_ch016_fig16.1.png", [_TJ16]),
 "J91": ("j", _fig("Figure 9.1. Integra bilayered dermal regeneration template on exposed extensor tendons.", "Janis_ch009_fig9.1.png"), "Janis_ch009_fig9.1.png", [_TJ9]),
 "NET": ("n", _fig("Netter Plate BP 1. Cross section of skin.", "Netter_plateBP1.png", 500), "Netter_plateBP1.png", []),
 "N1": ("a", _fig(_NV + "17.1. Excision and grafting. The burn is excised (A) until a viable wound bed is reached, the graft (B) is harvested from a non-affected area, and the skin graft is placed over the excised area (C).", _N17 + "1.png", 500), _N17 + "1.png", []),
 "N2": ("a", _fig(_NV + "17.2. Split-thickness donor sites. Split-thickness donor sites are commonly chosen from the anterior thigh or abdomen.", _N17 + "2.png"), _N17 + "2.png", []),
 "N3": ("a", _fig(_NV + "17.3. Skin grafts. (A) Split-thickness skin grafts consist of the partial-thickness dermis and the epidermis. (B) Full-thickness skin grafts consist of the complete dermal and epidermal layer, including hair follicles and glandular structures. (C) Hair follicle: the presence of epidermal cells as far as the bulb explains the fast re-epithelialization after STSG harvest at the donor site.", _N17 + "3.png", 500), _N17 + "3.png", []),
 "N4": ("a", _fig(_NV + "17.4. Split-thickness harvest and grafting. (A) Harvest with an electrically driven dermatome at the anterior thigh. (B) The skin graft positioned flat on the mesh template. (C) Expansion of the graft up to six times its original size. (D) Meshed STSGs are ideal to cover large and uneven wounds.", _N17 + "4.png"), _N17 + "4.png", []),
 "N5": ("a", _fig(_NV + "17.5. Meshed split-thickness skin graft (STSG) and re-epithelialization. (A) The meshed skin graft can be fixed with staples or sutures. (B) Open surfaces will be gradually re-epithelialized from the skin stripes.", _N17 + "5.png"), _N17 + "5.png", []),
 "N6": ("a", _fig(_NV + "17.6. Full-thickness skin graft (FTSG) harvest and preparation. (A) Sharp excision of the graft. (B) Defatting with scissors by stretching the graft upside down over the index finger. (C) FTSG incised with a sharp knife in multiple sites to allow fluid exit from the wound bed.", _N17 + "6.png", 300), _N17 + "6.png", []),
 "N7": ("a", _fig(_NV + "17.7. Fixation of a skin graft. (A to D) Bolster dressing. (E) Vacuum-assisted closure dressing to fix skin grafts.", _N17 + "7.png", 500), _N17 + "7.png", []),
 "N8": ("a", _fig(_NV + "17.8. The concept of revascularization of the graft. (1) Plasma imbibition. (2) Blood vessel connection. (3) Revascularization of the skin graft.", _N17 + "8.png", 500), _N17 + "8.png", []),
 "N9": ("a", _fig(_NV + "17.9. Keratinocyte cultures. Epidermal cells can be harvested from a small biopsy from the patient and expanded manifold in vitro.", _N17 + "9.png"), _N17 + "9.png", []),
 "N10": ("a", _fig(_NV + "17.10. Skin regeneration with dermal substitutes. If large, deep skin defects have to be covered with thin split-thickness skin grafts, dermal substitutes can be used to augment the dermal layer.", _N17 + "10.png", 300), _N17 + "10.png", []),
 "NT": ("a", '<b>Neligan V1 Table 17.1. Permanent and temporary dermal and epidermal skin substitutes.</b><br>' + _TB + '<tr><th>Product</th><th>Tissue (cells)</th><th>Other</th><th>Origin</th></tr>'
        '<tr><td>Epicel (Genzyme, MA)</td><td>Epidermis (cultured epidermal autograft, CEA)</td><td>Tissue cultures expanded from biopsy in the lab over several weeks</td><td>Autologous</td></tr>'
        '<tr><td>RECELL (Avita Medical, Valencia, CA)</td><td>Epidermis and dermis</td><td>Cell suspension made from patient donor skin delivered with a spray, bedside kit to create spray, takes about 30 minutes</td><td>Autologous</td></tr>'
        '<tr><td>Integra (Integra Lifesciences, NJ)</td><td>Dermis (bovine tendon type I collagen on a silicone sheet)</td><td>Apply to wound bed and typically has vascularized and is ready for skin graft in 3 weeks</td><td>Xenogeneic</td></tr>'
        '<tr><td>Alloderm (LifeCell Corporation, NJ)</td><td>Dermis (human acellular lyophilized cadaver dermis)</td><td>On the shelf, can place skin graft on top after it has vascularized</td><td>Allogeneic</td></tr>'
        '<tr><td>Biodegradable Temporizing Matrix (NovoSorb; PolyNovo, Melbourne, VIC)</td><td>Dermal matrix (synthetic polymer)</td><td>Apply to wound bed and typically has vascularized and is ready for skin graft in 3 weeks</td><td>Synthetic</td></tr></table>', "Table 17.1.", []),
 "PE1": ("a", _fig("PRS Essentials Figure 1. Components of a split thickness versus a full thickness skin graft.", "PRSEssentials_ch006_fig1.png"), "PRSEssentials_ch006_fig1.png", [_TPE]),
 "GR4": ("a", _fig("Green's Figure 44.4. The Weck-Goulian skin graft knife set before assembly. Depth gauges of many thicknesses make it possible to remove a graft of uniform thickness.", "Greens_ch044_fig44.4.png"), "Greens_ch044_fig44.4.png", [_TG44]),
 "GR5": ("a", _fig("Green's Figure 44.5. The Padgett gas-turbine-driven dermatome. Guards with variable openings control the width of the graft.", "Greens_ch044_fig44.5.png"), "Greens_ch044_fig44.5.png", [_TG44]),
 "GR6": ("a", _fig("Green's Figure 44.6. A meshed split-thickness graft placed over an innervated gracilis muscle to the forearm.", "Greens_ch044_fig44.6.png"), "Greens_ch044_fig44.6.png", [_TG44]),
 "GR7": ("a", _fig("Green's Figure 44.7. (A) The mesher device with a dermacarrier board in front. (B) Oblique troughs in the board control the size of mesh of graft.", "Greens_ch044_fig44.7.png", 300), "Greens_ch044_fig44.7.png", [_TG44]),
 "GR8": ("a", _fig("Green's Figure 44.8. (A) Full-thickness skin graft donor site marked on hypothenar area of hand. (B) Donor site after primary closure.", "Greens_ch044_fig44.8.png", 300), "Greens_ch044_fig44.8.png", [_TG44]),
 "OT1": ("a", _fig("Operative Techniques Tech Fig 1. (A) Infiltrating Pitkin solution. (B) Postinjection. (C) Harvesting with powered dermatome. (D) Stopping to check thickness. (E) Harvested site. (F) Dilute lidocaine with epinephrine soak.", "OpTech_chP8-23_figT1.png"), "OpTech_chP8-23_figT1.png", []),
 "OT2": ("a", _fig("Operative Techniques Tech Fig 2. (A) Applying Kaltostat alginate dressing. (B) Bulky occlusive dressing.", "OpTech_chP8-23_figT2.png"), "OpTech_chP8-23_figT2.png", []),
 "OC":  ("a", _fig("Operative Techniques Figure 2. CT scan demonstrating diploic architecture of calvarial bone.", "OpTech_chP2-10_fig2.png", 300), "OpTech_chP2-10_fig2.png", []),
 "OTT3": ("a", _fig("Operative Techniques Tech Fig 3. (A) Incision for proximal tibia cancellous graft harvest, V marks the tibial tubercle. (B) Cortical window allowing access to cancellous bone of proximal tibia. (C) Curettage of cancellous bone from the proximal tibia. (D) Typical harvest yield from proximal tibia.", "OpTech_chP7-11_figT3.png", 500), "OpTech_chP7-11_figT3.png", []),
 "RP814": ("a", _fig("Review of PRS Figure 8.14. Osseointegrated implants with ear prosthesis.", "ReviewPRS_ch008_fig8.14.png", 500), "ReviewPRS_ch008_fig8.14.png", [_TRP]),
 "C1": ("a", _fig(_NV + "19.1. Histology of (A) hyaline cartilage, (B) fibrocartilage, and (C) elastic cartilage (silver staining).", _N19 + "1.png", 300), _N19 + "1.png", []),
 "C2": ("a", _fig(_NV + "19.2. The surgical technique for harvesting the maximal amount of conchal cartilage graft.", _N19 + "2.png"), _N19 + "2.png", []),
 "C5": ("a", _fig(_NV + "19.5. Harvest of a small composite graft (&lt;1 cm) with primary closure by running the dog-ear anteriorly into the hairline.", _N19 + "5.png"), _N19 + "5.png", []),
 "C15": ("a", _fig(_NV + "19.15. Donor site for costal cartilage grafts in auricular framework and chin graft construction. E, ear base block; H, helix; C1, chin graft, first layer; C2, chin graft, second layer.", _N19 + "15.png"), _N19 + "15.png", []),
 "C16": ("a", _fig(_NV + "19.16. Schematic illustration of the new method of costal cartilage harvest.", _N19 + "16.png"), _N19 + "16.png", []),
 "B1": ("a", _fig(_NV + "20.1. Diagrammatic representation of axial compact cortical bone microarchitecture.", _N20 + "1.png"), _N20 + "1.png", []),
 "B9": ("a", _fig(_NV + "20.9. A technique for removal of cancellous bone from the ilium.", _N20 + "9.png", 500), _N20 + "9.png", []),
 "B11": ("a", _fig(_NV + "20.11. Tibial bone grafts. (A) Incision for removal of the graft. (B) Removal of the graft with an osteotome.", _N20 + "11.png", 300), _N20 + "11.png", []),
 "B12": ("a", _fig(_NV + "20.12. Ribs 5 to 7 are the most commonly used donor ribs.", _N20 + "12.png", 300), _N20 + "12.png", []),
 "B17": ("a", _fig(_NV + "20.17. (A) The outer table of the parietal bone is harvested with a curved osteotome after a trough is created around the periphery of the bone flap.", _N20 + "17.png"), _N20 + "17.png", []),
 "B18": ("a", _fig(_NV + "20.18. The parietal bone donor site.", _N20 + "18.png"), _N20 + "18.png", []),
 "GEN": ("a", _fig("Diagram (generated from Hoppe in-service review). Atypical mycobacterial infection after surgery.", "Gen_ch006_atypical_mycobacterial_infection.png"), "Gen_ch006_atypical_mycobacterial_infection.png", [GENTAG]),
}
_COMP = ["G61", "N3", "PE1", "JT1", "T31"]; _THK = ["JT1", "G61", "PE1", "N3"]; _PROPS = ["JT1", "T31", "G61", "N3", "PE1"]
_ANAT = ["NET", "J161", "G61", "N3"]; _TAKE = ["N8"]; _BED = ["N1", "N8"]; _MESH = ["N5", "N4", "GR7", "GR6"]; _DONOR = ["JT2", "OT2", "N2"]
ASSIGN = {
 # composition and thickness of split- and full-thickness grafts
 "kluXRwiw7E": _COMP, "K:0:jHIIzo": _COMP, "c%FLARc<u9": _THK, "iFafI1fBQF": _THK, "nUabR#ne|V": _THK, "cKVXlQC5Fm": ["G61", "N3", "PE1"], "ROVRTAY1JE": ["N3", "G61"],
 # split- versus full-thickness behaviour
 "z+WQK?zU[n": _PROPS, "h)r)6jJOa^": _PROPS, "G[4}jR?d)a": _PROPS, "ld/SP~Nt#G": _PROPS, "c_z5tFl^F)": _PROPS, "qind!h=N*k": _PROPS, "salMSMon)w": _PROPS, "pBL8WrCQJr": _PROPS,
 "pJip-0TTs.": _PROPS + ["NET"], "knq}MwugC[": _PROPS, "H<XFI:Kfp!": _PROPS, "faw,-ui]C<": _PROPS, "t4z5_|:eeh": _PROPS, "dGUAZl+SUs": _PROPS, "G666gHglfy": _PROPS, "ONzCN7vL35": _PROPS, "7YLC/p+vAF": _PROPS,
 "VJzk3gwLT+": ["N5", "N4", "JT1", "T31"],
 # skin anatomy
 "FxrrWoqTbI": _ANAT, "lND]h$Z9YE": _ANAT, "iAk&?$]5w": _ANAT, "G,[CP#gj%e": _ANAT, "MN6/oxWi4t": ["NET", "J161", "G61"], "uUNtrJLdf+": ["N3", "NET", "J161", "N2"], "0oVhQjimsB": ["G61", "N6", "N3", "NET"],
 # graft take
 "O$L.9@TP;>": _TAKE, "A*Y%MUeL00": _TAKE, "j8nvPvW^in": _TAKE, "q:p#)j?6&Y": _TAKE, "tKs6:Bu|??": _TAKE, "N..+4}b#.V": _TAKE, "L=JgB-3jd&": _TAKE, "nr/^hPCJq#": _TAKE, "N&MZbJ_Z01": _TAKE, "iXs{$<i+Nt": _TAKE,
 "I/ujRVlyM9": _TAKE, "paOZf/ziNP": _TAKE, "vAhi.:]+22": ["N8", "N7"], "I1[AfyBLfM": _TAKE, "s3/tk#J~j4": _TAKE, "ymPCzSWIc9": ["JT1", "NET", "J161"], "HJr65TWZ6L": ["JT1", "NET", "J161"],
 # wound bed and recipient site
 "mU!gjb1(.K": ["GT1"] + _BED, "kIn;@i+#l<": ["GT1"] + _BED, "cSqez-Sx{3": _BED, "F48HtNJibO": _BED, "P=,=o#_A*k": _BED, "D.@`,A*O}J": _BED, "Cv:Fk*AJ-T": _BED, "Et_jL34|sm": _BED, "M:$eVqI>,?": _BED,
 "l%&oeRVM,>": _BED, "z}#3+ZVc8!": _BED, "OM|{QvUuI6": _BED, "F{`3MLnakR": _BED, "SXi7HC3Qxj": _BED, "uglTZhldk9": _BED, "A`3<uPq%9.": _BED + ["J91"], "M(w68uZvXA": ["GT1", "N8", "N1"],
 "EAi560Q2jg": ["OC", "N1"], "NrCF7sHgnt": ["N10", "G63", "NT", "OC"],
 # fixation, bolster, negative pressure
 "yD!2G7Rt*z": ["N7", "GT1"], "QSr1Mg06yE": ["N7", "GT1"], "lV]-ZbfE1T": ["N7"], "GS8i0r0/Qy": ["N7"], "bBnuI61QeE": ["N7"], "NlXHLtjQuX": ["GR6", "N7"], "7PllONcM3w": ["N7", "G63", "N10", "NT"],
 "f%yAeo6L<Z": ["N7", "GT1", "N8"], "nf0+/F3LbN": ["N7", "GT1", "N8"],
 # meshed and sheet grafts
 "s3x,g[EPBo": _MESH, "vkC1KQojfo": _MESH, "s{k61rzAuF": _MESH, "t_9Z.q>H)-": _MESH, "AaG4L{8~SU": _MESH, "r!y4HI|I9j": _MESH, "j^G^l9t/}2": _MESH, "i#+|;!]@U~": ["N5", "N4"], "Ll=XH+)Y:1": ["N5", "N4"],
 "3RnGomk8In": ["N4", "N5", "GR7", "GR6"], "8YUhSdxcKW": ["N4", "N5", "N1"],
 # orientation, inset, sizing
 "x]dlB}T9d|": ["N4", "G61", "N3"], "cmF<is8h~i": ["N4", "G61", "N3"], "DcA3:{[y;j": ["N6"], "nXqO&$+NA8": ["G62"], "lY*g+c=)<6": ["G62"],
 # donor site and harvest
 "dba`)Qg_KO": _DONOR + ["NET"], "IO(Enn~/LZ": _DONOR, "D0kl1(XsKZ": _DONOR, "LphvEicXeH": _DONOR, "k<h>n)HxML": _DONOR, "LDATX6nfHq": _DONOR, "6DrnbpyoBA": ["N2", "JT1", "T31"],
 "ulawk+Fe5d": ["N6", "GR8", "N3"], "uOlJvP5yhA": ["GR8", "N6"], "LWQPlbWo8l": ["N4", "OT1"], "vOq+p7XDF3": ["OT1", "N4"], "Spz48dB4ZS": ["OT1", "N4", "GR5", "GR4"],
 # skin substitutes
 "tR(H10i-N!": ["G63", "N10", "J91", "NT"], "W+Wxg+xIU6": ["G63", "N10", "J91", "NT"], "K4QdF90neJ": ["J91", "G63", "N10", "NT"], "nxhMs5qyc3": ["N9", "N10", "NT"], "MgW3yynaNr": ["G63", "N10", "NT"],
 "wcR8mB81HS": ["NT", "N9"], "akODRa1F1L": ["N9", "NT"],
 # bone, cartilage and composite grafts
 "2KHGBwinFL": ["T32", "B1", "B9"], "KUBC7WeqpY": ["T32", "B1", "B9"], "3k/jkQH8L0": ["T32", "B1", "B9"], "gRt9eL1fg2": ["T32", "B1", "B9"], "fmiBgvReIe": ["RP814", "B1"], "lIJZG39erp": ["B1"], "K8+wrrKpff": ["B1"],
 "tsFqAMflrO": ["B17", "B18", "OC"], "8ypkXQLgT1": ["OC", "B18", "B17"], "QV0Q55lfr1": ["B12"], "yYiChI1AIi": ["OTT3", "B11"],
 "I6j6+YZTlk": ["C1", "C2", "C15"], "9r8G7EuZR+": ["C15", "C16"], "YTYYKDwR8m": ["C15", "C16"], "BzmKsc+PzG": ["C2"], "9VL1M6ItJE": ["C15", "C1"], "FPnkYqhGQs": ["C15", "C1"], "l/3yAh+jPF": ["C5"],
 "3jKwFNRbPf": ["GEN"],
}
# ---- apply: append each figure or table to its column unless the note already carries it (checked against the note as it was before this chapter's plan)
_gm = _json.load(open(os.path.join(upd.PLANS, "ch006_guids.json")))
_newby = {_gm[upd.norm(_c["t"])]: _c for _c in NEW if upd.norm(_c["t"]) in _gm}
_sf = os.path.join(upd.CP, "work", "state_ch006.json"); _st = _json.load(open(_sf)) if os.path.exists(_sf) else {}
_con = upd.ro(); _ch = {g: f for g, f, t in upd.chapter_notes(_con, 6)}; _con.close()
_missing = [g for g in _ch if g not in ASSIGN]; assert not _missing, ("chapter notes without a figure assignment", _missing)
_unknown = [g for g in ASSIGN if g not in _ch and g not in _st]   # tR(H10i-N! is an Integra note of another chapter that this plan already updates; assert not _unknown, ("ASSIGN guid not in chapter 6", _unknown)
for _g, _keys in ASSIGN.items():
    _isnew = _g in _newby
    if _isnew: _have = "\x1f".join(str(v) for k, v in _newby[_g].items() if k in "txmgjna")
    else: _have = (_st[_g][0] if _g in _st else _ch[_g]) + "\x1f" + "\x1f".join(UPD.get(_g, {}).get("add", {}).values())
    _add = {}; _tags = []
    for _k in _keys:
        _col, _html, _ident, _tg = _K[_k]
        if _ident in _have: continue
        _add.setdefault(_col, []).append(_html); _have += _html; _tags += _tg
    if _isnew:
        _c = _newby[_g]
        for _col, _parts in _add.items(): _c[_col] = (_c[_col] + "<br>" if _c.get(_col) else "") + "<br>".join(_parts)
        _c["tags"] = list(dict.fromkeys(_c.get("tags", []) + _tags))
    elif _add or _tags:
        _d = UPD.setdefault(_g, {}); _a = _d.setdefault("add", {})
        for _col, _parts in _add.items(): _a[_col] = (_a[_col] + "<br>" if _a.get(_col) else "") + "<br>".join(_parts)
        if _tags: _d["tags_add"] = list(dict.fromkeys(_d.get("tags_add", []) + _tags))

FIGSCOPE = ["grabb 6", "janis 19", "michigan 3", "neligan V1-17", "optech P8-23", "netter BP1"]
FIGSKIP = {}
FIGUSED = {}
TBLSCOPE = ["grabb 6", "janis 19", "michigan 3", "neligan V1-17", "optech P8-23"]
TBLSKIP = {}
TBLUSED = {}
NOTES += [
 "Rerun 2026-10-07 under Card Instructions v14, figures and tables only: no new cards, no Text or Extra change. Every one of the 130 notes now carries at least one image.",
 "Janis ch19 and Michigan ch3 have no figures in the PDF text or image layers; their tables are placed (Janis 19.1, 19.2; Michigan 3-1, 3-2).",
 "Review of PRS ch26 and PRS Essentials ch6 are combined grafts and flaps chapters and are not in this chapter's figure scope: their flap figures belong with Grabb ch4 and ch7. PRS Essentials Figure 1 (split versus full thickness) is placed here.",
 "Bone, cartilage and composite graft cards take single figures from Neligan V1 ch19 and ch20, Operative Techniques and Review of PRS; those chapters are not otherwise in scope and their remaining figures stay open for a later run.",
 "Janis Figure 10.1 (skin graft under negative pressure) has a caption but no image in the PDF and could not be used.",
 "The figure index lists the Operative Techniques P8-23 figures two pages late; they are on PDF pages 6565 and 6566.",
 "Janis Table 19.1 gives split-thickness graft thickness as thin 5 to 12, medium 12 to 16 and thick over 16 thousandths of an inch; the hand-written thickness cards use 8, 10 to 18 and 20. The table is attached and the cards are unchanged.",
 "3jKwFNRbPf (atypical mycobacterial infection): no textbook figure fits and neither shell can download a published figure, so the card carries a generated box diagram whose three labels are the source sentence; tagged Generated.Figure.",
 "No cross-tag namespace exists in the collection for Neligan, and the Operative Techniques volume and part of these chapters was not confirmed, so those figures carry no cross-tag. Netter plate BP 1 is likewise untagged.",
 "Tables are typed from the page images and keep the book's own characters, including en dashes in ranges.",
]
