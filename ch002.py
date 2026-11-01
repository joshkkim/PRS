import sys, os; sys.path.insert(0, os.path.expanduser("~/mnt/Anki/_ClaudeProject/scripts")); import upd
SOURCES = ["Grabb ch2", "Michigan ch2 Surgical Techniques and Wound Management", "Review of PRS ch21", "ISE Wound healing deck (2010-2024)", "Hoppe in-service review: Wound Healing"]
G = " [Grabb Ch. 2]"; M = " [Michigan Ch. 2]"; I = " [ASPS in-service rationale]"; H = " [Hoppe in-service review]"; R = " [Review of PRS Ch. 21]"
XT = dict(m=upd.tag("michigan", 2))
BR = "!!PSU::Board.Recall::Wound.Healing"; RV = upd.tag("review", 21)
TD = ('<b>Table. Advanced wound dressings (from chapter prose).</b><br><table border="1" cellpadding="3" style="border-collapse:collapse;"><tr><th>Dressing</th><th>Composition</th><th>Use</th><th>Avoid</th></tr>'
      '<tr><td>Semipermeable film</td><td>Polyurethane film, permeable to gas only</td><td>Waterproofing another dressing</td><td>Highly exuding, infected</td></tr>'
      '<tr><td>Foam</td><td>Polyurethane, highly absorbent</td><td>Mildly to moderately exuding wounds, burns</td><td>Dry wounds</td></tr>'
      '<tr><td>Alginate</td><td>Calcium salts of alginic acid, absorbs 20 times its weight, hemostatic</td><td>Highly exuding or bleeding wounds</td><td>Dry wounds</td></tr>'
      '<tr><td>Hydrofiber</td><td>Sodium carboxymethyl cellulose fibers, more absorbent than alginate</td><td>Highly exuding wounds, autolytic debridement</td><td>Dry wounds</td></tr>'
      '<tr><td>Hydrocolloid</td><td>Gelatin, carboxymethylcellulose, pectin</td><td>Autolytic debridement, moisture</td><td>Infected wounds</td></tr>'
      '<tr><td>Hydrogel</td><td>Hydrophilic polymer, mostly water</td><td>Dry wounds and eschars, minimal to moderate exudate</td><td>Not an effective barrier</td></tr></table>' + G)
TT = ('<b>Table 2-1. Tetanus prophylaxis guidelines.</b><br><table border="1" cellpadding="3" style="border-collapse:collapse;"><tr><th>Tetanus toxoid history</th><th>Clean, minor wounds</th><th>Contaminated or major wounds</th></tr>'
      '<tr><td>Under 3 doses, or unknown</td><td>Tetanus toxoid</td><td>Tetanus toxoid and tetanus immunoglobulin</td></tr>'
      '<tr><td>3 or more doses</td><td>Nothing, except toxoid if over 10 years since last booster</td><td>Nothing, except toxoid if over 10 years since last booster</td></tr></table>' + M)

NEW = [
# ---------------- biology
dict(t="Platelet {{c1::alpha granules}} release PDGF and TGF-beta, which recruit neutrophils, macrophages, and fibroblasts.",
     g="Platelets contribute to the hemostatic plug and exert numerous chemotactic roles through alpha-granules released from their cytoplasm. These contain GFs and cytokines (eg, platelet-derived growth factor and transforming growth factor beta) that recruit neutrophils, macrophages, and fibroblasts."+G),
dict(t="Cells appear in an acute wound in the order platelets, {{c1::neutrophils}}, {{c2::macrophages}}, lymphocytes, and fibroblasts.",
     a="The appearance of cell types in an acute wound occurs in the following order: platelets, neutrophils, macrophages, lymphocytes, and fibroblasts, during the inflammatory phase."+I, tags=[BR]),
dict(t="One to two weeks after injury, fibroblasts differentiate into {{c1::myofibroblasts}}, which express smooth muscle actin and contract the wound.",
     g="Fibroblasts are stimulated by PDGF, EGF, fibroblast growth factor, TGF-beta, and connective tissue growth factor; after 1 or 2 weeks, they differentiate into myofibroblasts (expressing smooth muscle actin) and promote wound closure by contraction."+G,
     a="The myofibroblast is a terminally differentiated fibroblast that functions as a smooth muscle-like cell expressing alpha-smooth muscle actin."+I),
dict(t="During remodeling, type {{c1::III}} collagen is replaced by type {{c2::I}} collagen.",
     g="MMPs modulate changes in composition and mechanical properties of the ECM (eg, type III collagen and proteoglycans are substituted by type I collagen), and the orientation of ECM fibrils is better organized."+G),
dict(t="{{c1::Lysyl oxidase}} is the enzyme required for collagen cross-linking.",
     a="Lysyl oxidase is a particularly important enzyme in the wound healing cascade and is required for collagen cross-linking."+I, tags=[BR]),
dict(t="Vitamin C is a cosubstrate for the {{c1::hydroxylase}} enzymes involved in collagen production.",
     x="deficiency: scurvy<br>supplementation in the nondeficient patient: no proven benefit",
     a="Vitamin C is the vitamin which plays the greatest role in wound healing. It is required as a cosubstrate for hydroxylase enzymes, which are involved in the production of collagen."+I, tags=[BR]),
dict(t="A skin incision has about {{c1::10%}} of its ultimate tensile strength at 2 weeks.",
     x="1 week 5%, 3 weeks 20%, 4 weeks 40%, 6 weeks 80%",
     a="Classic studies by Madden and Peacock showed that a cutaneous wound achieves 5% of its ultimate strength after 1 week, 10% after 2 weeks, 20% after 3 weeks, 40% after 4 weeks, and 80% after 6 weeks."+I+"<br>Wound tensile strengths: 1 week 5%, 2 weeks 10%, 3 weeks 20%, 4 weeks 40%, 6 weeks 80%."+H, tags=[BR]),
dict(t="Of the immunosuppressants used in transplantation, only {{c1::antilymphocyte}} therapy does not impair wound repair.",
     a="Immunosuppressive agents can be categorized as antilymphocytes, antimetabolites, calcineurin inhibitors, and glucocorticosteroids. Only antilymphocyte therapy has been shown not to impair wound repair."+I+"<br>Antilymphocyte therapy has not been associated with wound healing complications."+H, tags=[BR]),
dict(t="Radiation damages wound bed vessels by obliterative endarteritis, which lowers wound {{c1::oxygen tension}}.",
     x="irradiated wounds do not respond with increased angiogenesis",
     a="Direct damage to blood vessels in the wound bed (obliterative endarteritis) produces decreased oxygen tension. Unlike nonirradiated wounds, radiated wounds do not respond with increased angiogenesis."+I, tags=[BR]),
dict(t="A single perioperative dose of corticosteroid {{c1::does not::does/does not}} cause wound healing complications.",
     x="mild increase in glycemia",
     a="A single perioperative dose has not been associated with wound healing problems or complications. There is, however, a mild increase in glycemia, even in patients without diabetes."+I, tags=[BR]),
dict(t="Vitamin A at {{c1::20,000 IU}} daily reverses the wound healing suppression of chronic corticosteroids.",
     a="A 20,000-IU daily dosage can be useful for wound healing in immunosuppressed or irradiated patients and appears to reverse the wound healing-suppressive effects of the medication."+I, tags=[BR]),
dict(t="Anemia {{c1::does not::does/does not}} affect wound healing.", a="Anemia does not affect wound healing."+H, tags=[BR]),
dict(t="Isotretinoin impairs {{c1::epithelialization}} in wound healing.", a="Isotretinoin impairs epithelialization in wound healing."+H, tags=[BR]),
dict(t="The epidermis of a closed incision is restored at {{c1::24 hours}}.", a="Epidermis restored at 24 hours."+H, tags=[BR]),
dict(t="The components of cigarette smoke most harmful to healing are nicotine, {{c1::carbon monoxide}}, and {{c1::hydrogen cyanide}}.",
     a="The detrimental effects of smoking on wound healing are due primarily to nicotine, carbon monoxide, and hydrogen cyanide."+I, tags=[BR]),
# ---------------- chronic wounds
dict(t="Venous ulcers account for about {{c1::70%}} of vascular chronic wounds.", g="Vascular CW include venous (70% of cases), arterial (10%), or mixed (15%) etiology."+G),
dict(t="Venous ulcers are typically located above the {{c1::medial malleolus}}.",
     g="Venous CW are typically located above the medial malleolus, have irregular edges, and tend to be superficial; clinical presentation is accompanied by visible varicose veins and tissue edema."+G),
dict(t="Venous ulcers are {{c1::superficial}} with irregular edges, exudate, and indurated hyperpigmented surrounding skin.",
     g="Venous CW are typically located above the medial malleolus, have irregular edges, and tend to be superficial. The wound bed is yellow/pale red and exudate is common. Surrounding skin is indurated and hyperpigmented because of fibrosis."+G),
dict(t="Venous ulceration follows valvular incompetence, which raises {{c1::venous pressure}} and causes capillary leak of fibrin and hemosiderin.",
     g="Valvular incompetence of veins in lower extremities drives backflow of blood and increased venous pressure, which leads to endothelial inflammation and capillary leakage of plasma constituents (eg, fibrin, hemosiderin). This causes lipodermatosclerotic alterations of soft tissues and ultimately ulceration."+G),
dict(t="Arterial ulcers have a {{c1::punched-out}} appearance and lie on the lateral lower leg, distally, or over bony prominences.",
     g="Arterial CW have a punched-out appearance and are classically located on the lateral side of the lower leg and/or distally and over bony prominences (eg, toes, heels, and ankles)."+G),
dict(t="Compared with venous ulcers, arterial ulcers are smaller, {{c1::deeper}}, and more {{c1::painful}}.",
     x="necrotic eschar, pale atrophic hairless surrounding skin",
     g="Arterial CW usually have a smaller size compared to venous CW but extend deeper (involving muscles, tendons, and bones) and are more painful. The wound bed has necrotic eschars, while the surrounding skin has signs of atrophy, with pale color and loss of hair."+G),
dict(t="A diabetic ulcer carries a more than {{c1::10-fold}} increased risk of lower extremity amputation.",
     g="A diabetic CW carries a >10-fold increased risk of LEA and a two/threefold increased risk of death."+G),
dict(t="Neuropathic diabetic ulcers occur over high-pressure areas of the plantar foot, typically the {{c1::metatarsal head}}.",
     g="Neuropathic CW occur in areas of high pressure on the plantar surface of the foot (typically the metatarsal head) and might follow initial distortion of the bony structure (Charcot foot) and callus formation."+G),
dict(t="Hyperglycemia enhances expression of {{c1::matrix metalloproteinases}}, impairing angiogenesis and cell migration.",
     g="Hyperglycemia enhances expression of MMPs, leading to changes of the ECM that exacerbate inflammation and impair angiogenesis, cell migration, and proliferation."+G),
dict(t="Osteomyelitis is treated with antibiotics for {{c1::6 weeks}} or more.",
     g="Chronic and subacute osteomyelitis requires prolonged antibiotic treatment (six or more weeks) and an antibiotic-free period before bone cultures to confirm eradication of infection. Osteomyelitis must be treated for 6 weeks or more."+G),
dict(t="Wounds with exposed bone have a greater than {{c1::85%}} chance of osteomyelitis.", m="Extent of exposed tissue: over 85% chance of osteomyelitis in wounds with exposed bone."+M),
dict(t="Compression therapy for venous insufficiency is applied at about {{c1::20 to 30 mm Hg}}.",
     x="up to the knee or thigh<br>multicomponent elastic devices beat inelastic wraps",
     g="Multicomponent devices with an elastic are superior to inelastic wraps, and compression should be at up to the knee or thigh, and at about 20 to 30 mm Hg."+G),
dict(t="For peripheral arterial disease, the most effective preventive measure against chronic wounds is {{c1::exercise rehabilitation}}.",
     g="For patients with PAD, exercise rehabilitation therapy is the most effective preventive measure, also improving glucose metabolism, cholesterol levels, and cardiovascular fitness."+G),
dict(t="{{c1::Total contact casting}} is the standard offloading method for plantar diabetic wounds.",
     g="TCC is the standard for plantar CW and best allows physical therapy and physical activity."+G,
     a="Total contact casting is a useful technique which allows off-loading of pressure so that a chronic DFU might heal."+I),
dict(t="Semmes-Weinstein monofilament testing at four plantar forefoot sites identifies {{c1::90%}} of patients with sensation loss.",
     g="Screening for peripheral neuropathy is essential: Semmes-Weinstein monofilament testing on four plantar sites on the forefoot identifies 90% of patients with sensation loss."+G),
dict(t="A transcutaneous oxygen pressure under {{c1::40 mm Hg}} indicates poor perfusion.",
     x="[GRABB: under 40 mm Hg is poor perfusion; HOPPE: toe value over 30 to heal a foot wound]",
     g="Transcutaneous oximetry (TcPO2) (time-consuming and most helpful in diabetic CW; under 40 mm Hg indicates poor perfusion)."+G,
     a="Toe transcutaneous oxygen should be greater than 30 to facilitate foot wound healing."+H),
dict(t="For a diabetic foot wound, {{c1::weight-bearing}} radiographs correlate the wound with the underlying bony problem.",
     g="Weight-bearing x-rays of the foot/ankle can identify foreign bodies, bone deformities, Charcot arthropathy, or even chronic osteomyelitis (non-weight-bearing radiographs do not topographically correlate the wound with the bony issue)."+G),
dict(t="The WIfI classification grades {{c1::wound}}, {{c1::ischemia}}, and {{c1::foot infection}} to estimate 1-year amputation risk.",
     g="The Society for Vascular Surgery (SVS) WIfI system is based on three factors (wound, ischemia, and foot infection) with a 4-grade scale to each factor: the combined score estimates risk of LEA at 1 year and/or the need for/benefit of revascularization."+G),
dict(t="Chronic venous disease is staged with the {{c1::CEAP}} classification.", x="clinical, etiological, anatomical, pathological",
     g="Chronic venous disease is staged with the CEAP (clinical, etiological, anatomical, and pathological) classification."+G),
dict(t="With significant peripheral vascular disease, wound debridement waits until {{c1::revascularization}} is complete.",
     x="exception: overt infection such as wet gangrene",
     m="If there is evidence of significant peripheral vascular disease, wounds should not be debrided until revascularization procedures are complete to optimize wound healing. Exception: wounds must be debrided regardless of vascular status if there are signs of overt infection."+M),
dict(t="{{c1::Calciphylaxis}} is an important underlying cause of chronic wounds in end-stage renal disease.",
     m="Calciphylaxis is an important underlying cause of chronic wounds in patients with end-stage renal disease."+M),
# ---------------- adjuncts
dict(t="Hyperbaric oxygen is indicated for diabetic foot ulcers of Wagner grade {{c1::3}} or greater.",
     x="grade 3: bone involvement or deep abscess<br>grade 4: gangrene of part of the forefoot<br>grades 1 and 2: no support for routine use",
     a="Studies support its use in deep ulcers to improve healing and decrease amputation risk. These include Wagner grade 3 ulcers (bone involvement, deep abscess) and grade 4 ulcers (gangrene of a portion of the forefoot). Data have not supported routine use of HBOT in DFUs involving only soft tissue (Wagner grades 1 and 2)."+I, tags=[BR]),
dict(t="Hyperbaric oxygen may be indicated for {{c1::chronic::acute/chronic}} osteomyelitis.",
     a="HBOT may be indicated in the treatment of chronic osteomyelitis but not in the acute setting."+I, tags=[BR]),
dict(t="Hyperbaric oxygen has no proven utility for extravasation injury, {{c1::pressure sores}}, or pyoderma gangrenosum.",
     a="Hyperbaric oxygen: no proven utility in the treatment of extravasation injury, pressure sores, or pyoderma gangrenosum."+R, tags=[RV]),
dict(t="In diabetic foot infection, {{c1::granulocyte colony-stimulating factor}} reduces the likelihood of below-knee amputation.",
     a="Of these treatments, the application of granulocyte colony-stimulating factor was found to reduce the likelihood of below-the-knee amputation."+I, tags=[BR]),
dict(t="{{c1::Becaplermin}} is recombinant human PDGF, the only growth factor approved by the FDA for wounds.", x="Regranex gel, for diabetic wounds",
     g="Recombinant hPDGF is the only GF currently approved by the Food and Drug Administration: Becaplermin gel (Regranex), the first commercially available PDGF for diabetic CW."+G),
dict(t="Becaplermin gel carries a black box warning for increased mortality from {{c1::malignancy}} with prolonged use.",
     g="Becaplermin gel (Regranex) contains an FDA black box warning for increased mortality risk secondary to malignancy with prolonged use."+G),
dict(t="As a skin graft bolster, negative pressure wound therapy {{c1::improves::improves/worsens}} graft take.",
     a="Multiple studies have shown the benefits of negative pressure wound therapy when used in conjunction with skin grafts, both as a bolster over a skin graft as well as wound bed preparation."+I, tags=[BR]),
dict(t="In damage-control laparotomy, negative pressure therapy shows no benefit over standard dressings and may raise the rate of {{c1::enteric fistula}}.",
     a="When used for damage control laparotomy and abdominal compartment syndrome, studies have failed to show any benefit of NPWT over standard dressings. Furthermore, at least one study has suggested an increased rate of enteric fistula formation is associated with NPWT."+I, tags=[BR]),
# ---------------- dressings
dict(t="Semipermeable film dressings are permeable to {{c1::gas}} but not to bacteria or liquids.", g=TD,
     m="Semiocclusive dressings (e.g., Tegaderm): sheet dressings that are impermeable to fluids but allow passage of gas molecules. Usually used to cover graft donor sites to keep area moist."+M),
dict(t="Semipermeable film dressings are avoided in {{c1::highly exuding}} wounds, where fluid pools and macerates.", g=TD),
dict(t="Polyurethane foam dressings are indicated for {{c1::mildly to moderately}} exuding wounds.", x="[GRABB: mildly to moderately exuding; MICHIGAN: moderately to heavily exudative]", g=TD,
     m="Foam (e.g., Mepilex): usually composed of nonadhering polyurethane. Highly absorptive, but nonhydrating. Use in moderately to heavily exudative wounds."+M),
dict(t="Alginate dressings absorb exudate up to {{c1::20 times}} their weight.", g=TD, m="Alginates: derived from seaweed. Can absorb 20x the dry weight of the dressing. Use in highly exudative wounds."+M),
dict(t="Alginate dressings have a {{c1::hemostatic}} effect because their calcium ions aid clotting.", g=TD),
dict(t="Alginate dressings are indicated for {{c1::highly exuding}} wounds and contraindicated in dry wounds.", g=TD, m="Alginates: use in highly exudative wounds."+M),
dict(t="Hydrofiber dressings are made of sodium {{c1::carboxymethyl cellulose}} and absorb more than alginates.", g=TD,
     a="Hydrofibers are highly absorbent dressings. On contact with water, they turn into a gel and thus maintain a moist wound environment. They are typically used for wounds with moderate-to-high exudate."+I),
dict(t="Hydrocolloid dressings contain gelatin, carboxymethylcellulose, and {{c1::pectin}}, and absorb exudate to form a gel.", g=TD,
     a="Hydrocolloids consist of cross-linked carboxymethyl cellulose, gelatin, and pectin. They absorb wound exudate and form a gel."+I),
dict(t="Hydrocolloid dressings promote {{c1::autolytic}} debridement and are not recommended in infected wounds.", g=TD,
     m="Hydrocolloids (e.g., Duoderm): fully adhesive, minimally absorptive. Cannot use in infected wounds. Induces autolytic debridement within wound."+M),
dict(t="Prolonged hydrocolloid use risks wound {{c1::hypergranulation}}, allergic contact dermatitis, and malodor.",
     g="Additional risks and limitations associated with prolonged use of hydrocolloids are wound hypergranulation, allergic contact dermatitis, malodor, and the need for frequent dressing changes."+G),
dict(t="Hydrogel dressings rehydrate {{c1::dry}} wounds and eschars and promote autolytic debridement.", x="about 90% water<br>do not absorb exudate", g=TD,
     a="Hydrogels are cross-linked hydrophilic polymers with a high (90%) water content. They do not absorb exudate. They are used for dry and minimally exudative wounds, like eschars and granulation tissue."+I),
dict(t="Medical honey draws fluid osmotically to the wound surface and makes the wound environment more {{c1::acidic}}.",
     a="Honey works through two key mechanisms of action: it acts as an osmotic engine to draw fluid from deeper tissues to the wound surface to promote removal of devitalized tissue, and it makes the wound environment more acidic and more favorable for healing."+I, tags=[BR]),
dict(t="Collagenase debrides by cleaving {{c1::denatured collagen}} at seven specific sites along the strand.",
     a="Collagenase debrides by cleaving necrotic tissue at seven specific sites along the denatured collagen strand."+I,
     g="Enzymatic debridement adopts chemicals or enzymes (eg, bromelain and collagenase) to degrade necrotic tissue."+G, tags=[BR]),
dict(t="Wet-to-dry dressings debride {{c1::mechanically}} when the dried gauze is removed.",
     m="Allowing the gauze to dry prior to removal results in mechanical debridement of the wound during each dressing change."+M),
dict(t="Wet-to-wet dressings are used over exposed tendon, bone, and neurovascular structures to minimize {{c1::desiccation}}.",
     m="Wet to wet dressing: used over exposed tendon, bone, and neurovascular structures to minimize desiccation."+M),
dict(t="Xeroform is gauze impregnated with 3% {{c1::bismuth tribromophenate}}.", m="Xeroform: 3% bismuth tribromophenate-impregnated gauze."+M),
dict(t="Topical {{c1::hypochlorous acid}} is effective against wound infection with low cytotoxicity.", x="silver dressings: efficacy not always validated, possibly cytotoxic",
     g="Clinical efficacy of silver-based dressings is not always validated, and they might have cytotoxicity on healing tissues. Topical hypochlorous acid is effective and with low cytotoxicity."+G),
# ---------------- debridement and irrigation
dict(t="Maggot debridement uses larvae that secrete {{c1::proteolytic enzymes}} and ingest necrotic tissue while sparing healthy tissue.",
     g="Larvae secrete proteolytic enzymes that degrade necrotic tissue, and then specifically ingest it while sparing healthy tissue."+G),
dict(t="For necrotic bone or osteomyelitis, only {{c1::surgical}} debridement is effective.", g="For necrotic bone or osteomyelitis, only surgical debridement is effective and it requires dedicated tools (eg, sagittal saw)."+G),
dict(t="Wound irrigation is usually done with warm isotonic {{c1::saline}}, and antiseptic solutions are unnecessary and can be cytotoxic.",
     g="Warm isotonic saline is most commonly used, and antiseptic substances (eg, iodine, chlorhexidine, hydrogen peroxide, sodium hypochlorite) are not necessary and could even be cytotoxic."+G),
dict(t="High-pressure irrigation is favored for {{c1::highly infected}} wounds.", g="Some evidence suggests higher efficacy for high-pressure irrigation, although this technique is assumed to cause minor tissue damage; despite such risks, high-pressure irrigation is favored for highly infected wounds."+G),
# ---------------- skin substitutes
dict(t="Apligraf is a bovine collagen scaffold seeded with allogeneic neonatal {{c1::fibroblasts}} and {{c1::keratinocytes}}.",
     g="Apligraf and Dermagraft are composed of a scaffold (respectively, of bovine collagen and of polyglactin) seeded with allogenic human neonatal fibroblasts and/or neonatal keratinocytes; instead, Epicel uses autologous cultured epithelial grafts."+G),
dict(t="Dermagraft is a {{c1::polyglactin}} scaffold seeded with allogeneic neonatal fibroblasts.",
     g="Apligraf and Dermagraft are composed of a scaffold (respectively, of bovine collagen and of polyglactin) seeded with allogenic human neonatal fibroblasts and/or neonatal keratinocytes; instead, Epicel uses autologous cultured epithelial grafts."+G),
dict(t="Epicel is an {{c1::autologous}} cultured epithelial graft.",
     g="Apligraf and Dermagraft are composed of a scaffold seeded with allogenic human neonatal fibroblasts and/or neonatal keratinocytes; instead, Epicel uses autologous cultured epithelial grafts."+G),
dict(t="Skin regenerated over a dermal regeneration template lacks {{c1::dermal appendages}} such as hair follicles and sweat glands.",
     a="Regenerated skin, even when resurfaced with a split-thickness skin graft, however, does not have the dermal appendages such as hair follicles and sweat glands, that are present throughout normal skin."+I, tags=[BR]),
# ---------------- wound assessment (Michigan 2)
dict(t="Wounds closed after remaining open {{c1::6 to 8 hours}} have an increased rate of infection.", m="Timing: injuries that are closed after 6 to 8 hours of remaining open have increased rate of infection."+M),
dict(t="Wounds with bacterial counts over {{c1::10<sup>5</sup>}} CFU per gram of tissue heal very poorly without debridement.", m="Bacterial counts of over 10^5 CFU/g of tissue heal very poorly without debridement."+M),
dict(t="Beta-hemolytic streptococci inhibit wound healing at concentrations over {{c1::10<sup>3</sup>}} CFU per gram of tissue.", m="Beta-hemolytic streptococci can inhibit wound healing at concentrations over 10^3 CFU/g of tissue."+M),
dict(t="A {{c1::colonized}} wound has proliferating bacteria without a host response.",
     x="contaminated: bacteria present, not proliferating<br>critically colonized: host response, not overcome<br>infected: host response overcome",
     m="Contaminated: bacteria present without proliferation. Colonized: bacteria present and proliferating but without causing host response. Critically colonized: bacteria present, proliferating, and causing host response, but not enough to overcome host's resistance. Infected: expanding bacterial counts that have overcome the host's ability to respond."+M),
dict(t="A contaminated wound in a patient with under 3 tetanus toxoid doses is given {{c1::tetanus toxoid and tetanus immunoglobulin}}.", m=TT),
dict(t="A patient with 3 or more tetanus toxoid doses needs toxoid only if over {{c1::10 years}} have passed since the last booster.", m=TT),
# ---------------- in-service extras
dict(t="Allergic contact dermatitis to antibiotic ointment is a type {{c1::IV}} hypersensitivity reaction.", x="T-cell mediated, delayed",
     a="Allergic contact dermatitis is a type IV, T-cell mediated, delayed hypersensitivity reaction in which a foreign substance comes into contact with the skin and is linked to skin protein, forming an antigen complex that leads to sensitization."+I, tags=[BR]),
dict(t="Hyaluronidase injected within {{c1::1 hour}} of extravasation disperses the extravasated agent.",
     a="When injected locally within 1 hour of extravasation, it breaks down hyaluronic acid and decreases the viscosity of the extracellular matrix, and facilitates absorption and dispersal of the extravasated chemical."+I, tags=[BR]),
dict(t="Ischemia from extravasated vasoconstrictors such as norepinephrine is reversed with local {{c1::phentolamine}}.",
     a="The ischemic effects of extravasated vasoconstrictive agents such as norepinephrine and dopamine may be reversed with local infiltration of phentolamine."+I, tags=[BR]),
dict(t="The endpoint of dermabrasion is pinpoint bleeding on a white background, in the {{c1::papillary dermis}}.",
     x="reticular dermis: yellowish white, raises scarring risk",
     a="The appropriate level in the papillary dermis is visualized as pinpoint bleeding in a white dermal background. Removal of tissue into the reticular dermis, either superficial or deep, increases the risk for scarring."+I, tags=[BR]),
]
UPD = {
 "nyjcBLWl4b": dict(add=dict(a="Classic studies by Madden and Peacock showed that a cutaneous wound achieves 5% of its ultimate strength after 1 week, 10% after 2 weeks, 20% after 3 weeks, 40% after 4 weeks, and 80% after 6 weeks."+I)),
}
NOTES = ["Grabb ch2 has no figures; dressing and tetanus tables were rendered from the text.",
         "Basic wound-healing physiology (phases, cell timing, collagen types, NPWT, nutrition, ABI) was already covered by about 115 hand-written Janis cards and was not re-carded.",
         "Transplant-immunology and radiation-dose in-service items in the Wound healing deck were left for their own topics."]

# =====================================================================================================
# 2026-10-20 update run under Card Instructions v15 (figure and table mandates). Everything above this line is the
# 2026-10-04 run, kept so its 79 cards rebuild under their GUIDs; the two post-processing steps below correct it.
# =====================================================================================================
import figrun, re, json as _json
SOURCES += ["Grabb ch2 (re-read in full 2026-10-20)", "Janis ch1 Wound Healing, ch2 General Management of Complex Wounds, ch10 Negative Pressure Wound Therapy (read in full; Tables 1.1, 1.2, 2.1 typed from page images p36, p38, p50)",
            "Michigan ch1 Tissue Injury and Repair (read in full; Table 1-1 typed from the page image p23), Michigan ch2 Table 2-1 re-checked against the page image p30",
            "Neligan V1 ch15 Wound healing (read in full)", "Review of PRS ch21 Wound Healing and Tissue Expansion (read in full; Tables 21.1 to 21.3 typed from page images p236, p237, p240)",
            "PRS Essentials ch5 Wounds (read in full)", "ISE Wound healing deck (isegap: 27 used, 38 open, every open item decided)", "Hoppe in-service review: Wound Healing"]
J1 = " [Janis Ch. 1]"; J2 = " [Janis Ch. 2]"; J10 = " [Janis Ch. 10]"; M1 = " [Michigan Ch. 1]"; NL = " [Neligan V1 Ch. 15]"; PE = " [PRS Essentials Ch. 5]"
TJ1, TJ2, TJ10, TJ16 = upd.tag("janis", 1), upd.tag("janis", 2), upd.tag("janis", 10), upd.tag("janis", 16)
TM1, TM2, TPE = upd.tag("michigan", 1), upd.tag("michigan", 2), upd.tag("prs", 5)
NRV = "!!PSU::Needs.Review::Wound.Healing"; GENT = "!!PSU::Generated.Figure::Wound.Healing"

# ---------------- correction 1: the composed dressing table (TD) is replaced by each card's own Grabb sentence (Kim, 2026-10-20)
_GDR = {
 "Semipermeable film dressings are permeable": "Semipermeable films: Made of thin elastic polyurethane films and are permeable to gas but not to bacteria and liquids. They control some moisture evaporation, provide a biological barrier to contamination, and allow direct visual inspection.",
 "Semipermeable film dressings are avoided": "They should be avoided in highly exuding wounds (fluid will pool and cause maceration), delayed healing, and infection; in addition, they can be painful/traumatic to remove.",
 "Polyurethane foam dressings are indicated": "Main indications include mildly to moderately exuding CW and burns. Contraindications include dry/nonexuding wounds or CW requiring frequent care.",
 "Alginate dressings absorb exudate": "When applied to a wound, they form sodium alginate, a hydrophilic gel, with high absorption of exudates up to 20 times their weight.",
 "Alginate dressings have a": "Their main advantage are the high absorption capacity (maintain wound moisture, avoid maceration), the nonadherence for easy removal, a hemostatic effect (calcium ions aid clotting), and their adaptability to different wound shapes.",
 "Alginate dressings are indicated": "Main indications are highly exuding wounds, especially when combined to bleeding. Contraindications are dry wounds.",
 "Hydrofiber dressings are made": "Hydrofibers: Are nonwoven sodium carboxymethyl cellulose spun into fibers. They have similar properties to those of alginates but with higher absorbing capacity.",
 "Hydrocolloid dressings contain": "Hydrocolloids: Contain agents (eg, gelatin, sodium carboxymethylcellulose, and pectin) that absorb exudate to form a gel.",
 "Hydrocolloid dressings promote": "Hydrocolloids promote moisture and support autolytic debridement when necrotic tissue is present. Their use is not recommended in infected wounds, given the semiocclusive environment.",
 "Hydrogel dressings rehydrate": "These polymers expand in water to hydrate/rehydrate wounds/eschars and to promote autolytic debridement. Hydrogels provide a moist environment but are not an effective barrier.",
}
# ---------------- correction 2: Michigan Table 2-1 retyped from the page (the old copy dropped "consider immunoglobulin if toxoid is not administered")
_TB = '<table border="1" cellpadding="3" style="border-collapse:collapse;">'
def _tbl(cap, head, rows, foot=""):
    h = ("<tr>" + "".join(f"<th>{c}</th>" for c in head) + "</tr>") if head else ""
    b = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f"<b>{cap}</b><br>" + _TB + h + b + "</table>" + (f"<br>{foot}" if foot else "")
TT2 = _tbl("Table 2-1. Tetanus prophylaxis guidelines (CDC Guidelines, 1998).", ["Tetanus toxoid history", "Clean, minor wounds", "Contaminated or major wounds"], [
    ["&lt;3 doses, or unknown", "Tetanus toxoid", "Tetanus toxoid<br>Tetanus immunoglobulin"],
    ["&ge;3 doses", "Nothing (except tetanus toxoid if &gt;10 y since last booster)", "Nothing (except tetanus toxoid if &gt;10 y since last booster; consider immunoglobulin if toxoid is not administered)"]]) + M
# The Oct 4 cards are rebuilt from the user's current copy of each note (later runs added sources, tables and tags to some of them),
# so this rebuild changes only what the 2026-10-20 plan changes.
import sqlite3 as _sq
_gmo = _json.load(open(os.path.expanduser("~/mnt/Anki/_ClaudeProject/chapters/plans/ch002_guids.json")))
_bc = _sq.connect(f"file:{upd.BASE}?mode=ro", uri=True)
_BASE = {g: (f.split("\x1f"), t.split()) for g, f, t in _bc.execute("select guid, flds, tags from notes where mid=?", (upd.MID,))}; _bc.close()
for _c in NEW:
    _gg = _gmo.get(upd.norm(_c["t"]))
    if _gg in _BASE:
        _F, _T = _BASE[_gg]
        assert upd.norm(_F[0]) == upd.norm(_c["t"]), ("text differs in the user's copy", _gg)
        for _kk, _ix in upd.FIDX.items():
            if _kk != "t": _c[_kk] = _F[_ix]
        _c["tags"] = list(dict.fromkeys(_c.get("tags", []) + _T))
for _c in NEW:
    if TD in _c.get("g", ""):
        _k = [k for k in _GDR if _c["t"].startswith(k)]; assert len(_k) == 1, _c["t"]
        _c["g"] = _c["g"].replace(TD, _GDR[_k[0]] + G)
    if TT in _c.get("m", ""): _c["m"] = _c["m"].replace(TT, TT2)
assert sum(TD in _c.get("g", "") for _c in NEW) == 0 and sum(TT2 in _c.get("m", "") for _c in NEW) == 2

# ---------------- figure and table library
def _fig(cap, file, w=450): return f'{cap}<br><img src="{file}" style="width: {w}px;">'
K = {}
def _k(key, col, cap, file, w=450, tags=()): K[key] = (col, _fig(cap, file, w), file, list(tags))
def _t(key, col, html, ident, tags=()): K[key] = (col, html, ident, list(tags))
_N15 = "Neligan_V1_chV1-15_"
_k("NF1", "a", "Neligan V1 Figure 15.1. Wound healing phases: hemostasis, inflammation, proliferation, and maturation. Maturation can last up to 2 years.", _N15 + "fig15.1.png", 500)
_k("NF2", "a", "Neligan V1 Figure 15.2. Abnormal wound healing. Chronic wounds remain in the inflammatory phase for weeks or months. Fibrosis is characterized by abnormal fibroblast proliferation that causes excessive growth of granulation tissue and prolonged wound contraction.", _N15 + "fig15.2.png")
_k("NF3", "a", "Neligan V1 Figure 15.3. Hypertrophic scars are raised in comparison to surrounding soft tissue but remain confined to the original laceration or injury.", _N15 + "fig15.3.png")
_k("NF4", "a", "Neligan V1 Figure 15.4. Keloid scars exceed original dimensions of the injury.", _N15 + "fig15.4.png", 350)
_k("NF5", "a", "Neligan V1 Figure 15.5. Factors affecting wound healing. Multiple local and systemic factors can affect or modulate wound healing.", _N15 + "fig15.5.png")
_k("NF6", "a", "Neligan V1 Figure 15.6. Laceration with primary closure.", _N15 + "fig15.6.png", 300)
_k("NF7", "a", "Neligan V1 Figure 15.7. Superficial burn injury. The superficial second-degree burn on the scalp (A) healed in approximately 2 weeks following daily dressing changes with occlusive dressings (B).", _N15 + "fig15.7.png")
_k("NF8", "a", "Neligan V1 Figure 15.8. Deep partial-thickness burn injury. Deep burn injuries (A) require debridement and grafting, as there is no regeneration potential within the area of burned skin.", _N15 + "fig15.8.png", 350)
_k("NF9", "a", "Neligan V1 Figure 15.9. Diabetic foot ulcer.", _N15 + "fig15.9.png")
_k("NF10", "a", "Neligan V1 Figure 15.10. Trochanteric pressure sore. Pressure overlying bony prominences can erode the overlying soft tissue, with exposure of deeper structures.", _N15 + "fig15.10.png", 350)
_k("NF11", "a", "Neligan V1 Figure 15.11. Venous stasis ulcer.", _N15 + "fig15.11.png", 350)
_k("NF12", "a", "Neligan V1 Figure 15.12. Moist wound dressing types, their indications, water vapor transmission rates (WVTR), absorptive capacities, wear times, and example brands.", _N15 + "fig15.12.png", 500)
_k("NF13", "a", "Neligan V1 Figure 15.13. A foam is secured to the soft tissue injury with an occlusive outer layer and connected to a pump, which provides suction and removes exudate.", _N15 + "fig15.13.png", 350)
_k("NA1", "a", "Neligan V1 Algorithm 15.1. Treatment algorithm for acute lacerations.", _N15 + "alg15.1.png", 500)
_k("NA2", "a", "Neligan V1 Algorithm 15.2. Treatment algorithm for diabetic foot ulcers.", _N15 + "alg15.2.png", 500)
_k("RF211", "a", "Review of PRS Figure 21.1. The temporal patterns of repair phase, cellular influx, and vascular response during wound repair.", "ReviewPRS_ch021_fig21.1.png", 500, [RV])
_k("JF11", "j", "Figure 1.1. Hypertrophic scar.", "Janis_ch001_fig1.1.png", 300, [TJ1])
_k("JF12", "j", "Figure 1.2. Keloid scar.", "Janis_ch001_fig1.2.png", 300, [TJ1])
_k("JF13", "j", "Figure 1.3. Widened scar.", "Janis_ch001_fig1.3.png", 300, [TJ1])
_k("JF21", "j", "Figure 2.1. Reconstructive ladder.", "Janis_ch002_fig2.1.png", 350, [TJ2])
_k("JF22", "j", "Figure 2.2. Hyperbolic representation of the optimal solutions for a given patient and surgeon.", "Janis_ch002_fig2.2.png", 400, [TJ2])
_k("J162", "j", "Figure 16.2. Collagen synthesis.", "Janis_ch016_fig16.2.png", 450, [TJ16])
_k("MF11", "m", "Figure 1-1. Cross section of the skin. A: All skin layers. B: Epidermis.", "Michigan_ch001_fig1.1.png", 500, [TM1])
_k("MF12", "m", "Figure 1-2. Anatomy of peripheral nerve. Nerves are composed of fascicles, each of which contain multiple nerve fibers (axons).", "Michigan_ch001_fig1.2.png", 500, [TM1])
_k("MF21", "m", "Figure 2-1. The phases of wound healing.", "Michigan_ch002_fig2.1.png", 450, [TM2])
_k("GABI", "a", "Diagram (generated from Janis Ch. 2). Ankle-brachial index ranges.", "Gen_ch002_abi_ranges.png", 450, [GENT])
_k("GLAB", "a", "Diagram (generated from Janis Ch. 2). Albumin and prealbumin levels of malnutrition.", "Gen_ch002_malnutrition_labs.png", 450, [GENT])
_k("GBAC", "a", "Diagram (generated from Michigan Ch. 2). Bacterial burden of a wound, from contaminated to infected.", "Gen_ch002_bacterial_burden.png", 450, [GENT])
_k("GVA", "a", "Diagram (generated from Grabb Ch. 2). Venous and arterial chronic wounds compared.", "Gen_ch002_venous_vs_arterial.png", 450, [GENT])
_k("GWAG", "a", "Diagram (generated from the ASPS in-service rationale). Wagner grade of diabetic foot ulcers and hyperbaric oxygen.", "Gen_ch002_wagner_hbo.png", 450, [GENT])
_k("GEPI", "a", "Diagram (generated from Janis Ch. 1). The four stages of epithelialization.", "Gen_ch002_epithelialization.png", 500, [GENT])

_t("TJ11", "j", _tbl("Table 1.1. Growth factors.", ["Growth Factor", "Function"], [
    ["FGF", "Fibroblast and keratinocyte proliferation; fibroblast chemotaxis"], ["VEGF", "Angiogenesis: Endothelial cell proliferation and migration"],
    ["TGF-beta", "Fibroblast migration and proliferation"],
    ["PDGF", "Proliferation and chemotaxis of neutrophils, macrophages, fibroblasts, endothelial and smooth muscle cells; induces production of extracellular matrix proteins/collagen"],
    ["EGF", "Keratinocyte and fibroblasts division and migration"]],
    "EGF, epidermal growth factor; FGF, fibroblast growth factor; PDGF, platelet-derived growth factor; TGF-β, transforming growth factor-β; VEGF, vascular endothelial growth factor."), "Table 1.1. Growth factors.", [TJ1])
_t("TJ12", "j", _tbl("Table 1.2. Diseases and conditions.", ["", "Defect", "Characteristics", "Surgical Intervention"], [
    ["Ehlers-Danlos syndrome", "Mutation in <i>COL5A1</i>, <i>COL5A2</i>, or <i>COL1A1</i> genes", "Hyperflexible joints<br>Stretchy, fragile skin<br>Easy bruising<br>Vascular aneurysms", "Not recommended"],
    ["Progeria", "Mutation in <i>LMNA</i> gene", "Limited growth<br>Full body alopecia<br>Wrinkled skin<br>Atherosclerosis<br>Large head, narrow face, beaked nose", "Not recommended"],
    ["Werner syndrome", "Mutation in <i>WRN</i> gene", "Graying of hair<br>Hoarse voice<br>Thickened skin<br>Diabetes mellitus<br>Atherosclerosis<br>Cataracts", "Not recommended, but reported for temporary improvements"],
    ["Pseudoxanthoma elasticum", "Fragmentation and mineralization of elastic fibers", "Cutaneous laxity<br>Yellow skin papules<br>Vision loss", "Redundant skin folds can be treated with surgical excision"],
    ["Cutis laxa", "Mutation in elastic fibers", "Loose, wrinkled skin<br>Hypermobile joints", "Surgical excision of redundant skin produces temporary benefit but patients do not have wound healing problems"]]),
    "Table 1.2. Diseases and conditions.", [TJ1])
_t("TJ21", "j", _tbl("Table 2.1. Biologic dressings.", ["Product", "Composition"], [
    ["Acelagraft (Celgene Cellular Therapeutics, Cedar Knolls, NJ)", "Decellularized, dehydrated, frozen amniotic membrane"],
    ["ACell line of products (Columbia, MD)", "Porcine urinary bladder matrix; available in powder and sheet formulations"],
    ["AlloDerm (Allergan, Madison, NJ)", "Cadaveric human acellular dermis"], ["AmnioGraft (Bio-Tissue, Doral, FL)", "Amniotic membrane; ocular use"],
    ["Apligraf (Organogenesis, Canton, MA)", "Bilayer of bovine collagen and human fibroblast matrix under human keratinocytes"],
    ["Biobrane (Smith and Nephew, Andover, MA)", "Nylon fibers embedded in silicone with chemically bound collagen"],
    ["Dermagraft (Organogenesis, Canton, MA)", "Human fibroblast-derived dermal substitute"], ["Epicel (Genzyme Biosurgery, Cambridge, MA)", "Cultured Epidermal Autograft (CEA)"],
    ["Integra Bilayer Wound Matrix (Integra LifeSciences, Plainsboro, NJ)", "Bilayer of outer silicone and inner bovine collagen and glycosaminoglycan matrix"],
    ["Hyalomatrix (Anika, Boston, MA)", "Dermal substitute made of HYAFF, an extended derivative of hyaluronic acid"],
    ["Matriderm (MedSkin Solutions DR. Suwelack AG, Billerbeck, Germany; available in Europe)", "Dermal matrix made of acellular lyophilized collagen (types I, III, and IV) and elastin"],
    ["NEVELIA (Symatese, Ivry-le-Temple, France; available in Europe)", "Bilayer matrix with dermal collagen and silicone sheeting"],
    ["ReCell system (Avita Medical, Cambridge, United Kingdom)", "Autologous noncultured cell therapy delivered as cellular suspension"],
    ["StrataGraft (Stratatech Corporation, Madison, WI)", "Full-thickness skin substitute with dermal component containing human dermal fibroblasts and a fully stratified epidermis"],
    ["SurgiMend (Integra LifeSciences, Plainsboro, NJ)", "Bovine-derived acellular dermal matrix"]]), "Table 2.1. Biologic dressings.", [TJ2])
_t("TM11", "m", _tbl("Table 1-1. Classification of nerve injury.", ["Sunderland", "Seddon", "Injury", "Prognosis", "Tinel", "EMG fibrillations", "Motor unit potentials"], [
    ["First degree", "Neuropraxia", "Segmental demyelination disrupting nerve conduction", "Complete; hours to weeks", "&minus;", "&minus;", "Normal"],
    ["Second degree", "Axonotmesis", "Axonal disruption", "Complete; 1 mm/d", "+ Advances", "+", "+"],
    ["Third degree", "Axonotmesis", "Axonal and endoneurium disruption", "Incomplete; slow (&le;1 mm/d)", "+ Advances", "+", "+"],
    ["Fourth degree", "Axonotmesis", "Perineural disruption", "None", "Stationary", "+", "&minus;"],
    ["Fifth degree", "Neurotmesis", "Epineural injury", "None", "Stationary", "+", "&minus;"],
    ["&mdash;", "", "Combination of any of the previous five levels of injury", "Mixes", "Variable", "+", "+"]], "EMG, electromyography."), "Table 1-1. Classification of nerve injury.", [TM1])
_t("TR211", "a", _tbl("Review of PRS Table 21.1. Partial list of growth factors present in the wound site.", ["Growth Factor Abbreviation", "Growth Factor", "Cellular Source", "Target Cells", "Biologic Activity"], [
    ["CTGF", "Connective tissue growth factor", "Fibroblasts, endothelial cells", "Fibroblasts", "Downstream of TGF-β<sub>1</sub>"],
    ["EGF", "Epidermal growth factor", "Platelets, macrophages, keratinocytes", "Keratinocytes, fibroblasts, endothelial cells", "Proliferation, chemotaxis"],
    ["FGF-1, FGF-2, FGF-4", "Fibroblast growth factor-1, -2, and -4", "Macrophage, fibroblasts, endothelial cells", "Keratinocytes, fibroblasts, endothelial cells, chondrocytes", "Angiogenesis, proliferation, chemotaxis"],
    ["FGF-7 (KGF-1), FGF-10 (KGF-2)", "Fibroblast growth factor-7 (keratinocyte growth factor-1), fibroblast growth factor-10 (keratinocyte growth factor-2)", "Fibroblasts", "Keratinocytes", "Proliferation, chemotaxis"],
    ["IGF-1/Sm-C", "Insulin-like growth factor-1/somatostatin-C", "Fibroblasts, macrophages, serum", "Fibroblasts, endothelial cells", "Proliferation, collagen synthesis"],
    ["IL-1α and IL-1β", "Interleukin-1α and -1β", "Macrophages, neutrophils", "Macrophages, fibroblasts, keratinocytes", "Proliferation, collagenase synthesis, chemotaxis"],
    ["PDGF", "Platelet-derived growth factor", "Macrophage, platelets, fibroblasts, endothelial cells, vascular smooth-muscle cells", "Neutrophils, macrophages, fibroblasts, endothelial cells, vascular smooth-muscle cells", "Chemotaxis, proliferation, matrix production"],
    ["TGF-α", "Transforming growth factor-α", "Macrophages, platelets, keratinocytes", "Keratinocytes, fibroblasts, endothelial cells", "Proliferation"],
    ["TGF-β<sub>1</sub> and -β<sub>2</sub>", "Transforming growth factor-β<sub>1</sub> and -β<sub>2</sub>", "Macrophages, platelets, fibroblasts, keratinocytes", "Inflammatory cells, keratinocytes, fibroblasts", "Chemotaxis, proliferation, matrix production (fibrosis)"],
    ["TGF-β<sub>3</sub>", "Transforming growth factor-β<sub>3</sub>", "Macrophages", "Fibroblasts", "Antiscarring"],
    ["TNF-α", "Tumor necrosis factor-α", "Neutrophils", "Macrophages, keratinocytes, fibroblasts", "Activation of growth factor expression"],
    ["VEGF", "Vascular endothelial cell growth factor", "Macrophages, keratinocytes, fibroblasts", "Endothelial cells", "Angiogenesis"]],
    "(Modified from Lorenz HP, Longaker MT. Wounds: biology, pathology, and management. In: Norton J, Barie P, Bollinger R, et al., eds. Surgery: Basic Science and Clinical Evidence. 2nd ed. New York: Springer; 2000:191–208.)"),
    "Review of PRS Table 21.1.", [RV])
_t("TR212", "a", _tbl("Review of PRS Table 21.2. Factors that may impair normal healing and lead to chronic nonhealing wounds.", ["Etiopathology", "", "Examples"], [
    ["Vascular", "Arterial", "Arteriosclerosis, arterial aneurysm, fat embolism with arterial obstruction, hypertension (Martorell ulcer)"],
    ["", "Lymphatic", "Lymphatic edema, lymphangiodysplasia"], ["", "Venous", "Chronic venous insufficiency, necrotizing thrombophlebitis"],
    ["", "Mixed arteriovenous", "Combined arteriosclerosis with venous insufficiency, arteriovenous malformations/dysplasia; steal phenomenon (e.g., arteriovenous shunts, vascular compression/obstruction; due to tumors, enlarged lymphatic nodes, etc.)"],
    ["", "Vasculitis", "Wegener’s granulomatosis, Churg-Strauss vasculitis, Henoch-Schönlein purpura, Sneddon syndrome, systemic lupus erythematosus, rheumatoid arthritis, Felty syndrome, Takayasu arteritis, polyarteritis nodosa, Kawasaki syndrome, pyoderma gangrenosum, necrobiosis lipoidica diabeticorum, thromboangiitis obliterans (Buerger’s disease), allergic reactions"],
    ["", "Vasculopathic syndromes", "Raynaud’s syndrome, systemic scleroderma, CREST, Klippel-Trenaunay syndrome, proteus syndrome, CLOVES syndrome, Kasabach-Merritt syndrome"],
    ["Physical, chemical, and biological causes", "Pressure", "Immobility, intra- and postoperative bedding, tight shoes and casts, compression therapy"],
    ["", "Trauma", "Lacerations, any type of soft-tissue and bone injury, vascular rupture"], ["", "Thermal", "Burns/frostbite, electrical injury (electrical current/high voltage/lightning)"],
    ["", "Radiation", "Radiation therapy"], ["", "Chemical-toxic", "Extravasation, chemical burns (acids/bases), sclerotherapy"],
    ["", "Infections", "Erysipelas, necrotizing fasciitis, septic cutaneous embolism, osteomyelitis, complications after cutaneous infection<br>Herpes simplex, cytomegalovirus, human immunodeficiency virus, syphilis, leprosy, tuberculosis<br>Tropical ulcers, parasitic and vermicular infections"],
    ["Neuropathic", "Posttraumatic", "Spinal lesions with palsy, peripheral nerve injury"], ["", "Congenital", "Spina bifida, syringomyelia, multiple sclerosis, neurological syndromes"],
    ["", "Systemic neuropathic diseases", "Diabetes mellitus, ethylene oxide toxic neuropathy, degenerative central and peripheral neuropathies<br>Poliomyelitis, leprosy, tabes dorsalis"],
    ["Hemopathologic", "Systemic diseases", "Polycythemia vera, sickle cell anemia, other anemias, thalassemia, thrombocythemia vera, thrombocytopenic purpura, increased blood viscosity (paraneoplastic, paraproteinemia, hyperglobulinemia, leukemia), complication after blood transfusion"],
    ["", "Disturbed hemostasiology", "Factor V Leiden syndrome, antiphospholipid syndrome, disturbed fibrinolysis, factor XIII deficiency syndrome, antithrombin-III deficiency, proteins C and S deficiency, Marcumar necrosis, disseminated intravascular coagulation, necrosis due to vitamin K antagonist therapy"],
    ["Neoplastic diseases", "Cutaneous tumors", "Basal and squamous cell carcinoma, melanoma, Bowen syndrome, Marjolin ulcer (scar carcinoma), tumors with cutaneous metastasis or penetration (e.g., Paget syndrome)"],
    ["Therapeutic modalities", "", "Steroids, vaccination ulcer (BCG), cytostatic drugs, NSAIDs, extravasation of various drugs"],
    ["Systemic diseases", "", "Hepatic and/or renal insufficiency, immunosuppression, sarcoidosis, homocysteinemia, hemochromatosis"],
    ["Other causes", "", "Alcoholism, obesity, gout, smoking, advanced age, malnutrition (e.g., vitamin, protein, and micronutrient deficiency; scurvy); psychiatric diseases with self-harming, neglect, intravenous drug abuse; foreign bodies/projectiles with fistulas"]],
    "<i>BCG,</i> bacillus Calmette-Guérin; <i>CLOVES,</i> congenital lipomatous overgrowth, vascular malformations, epidermal nevi, and spinal/skeletal; <i>CREST,</i> calcinosis, Raynaud’s syndrome, esophageal dysmotility, sclerodactyly, and telangiectasia; <i>NSAIDs,</i> nonsteroidal antiinflammatory drugs. (Reprinted from Neligan PC, Chang J, eds. Plastic Surgery. 3rd ed. Elsevier; 2013.)"),
    "Review of PRS Table 21.2.", [RV])
_t("TR213", "a", _tbl("Review of PRS Table 21.3. Diagnostic criteria for distinction between hypertrophic scars and keloids.", ["", "Hypertrophic Scar", "Keloid"], [
    ["Clinical symptoms", "Remain within the boundaries of the wound", "Grow beyond the wound borders"],
    ["", "Rarely more than 1 cm in thickness or width", "Size variations; growth may be widespread, vertical, or both"], ["", "Form scar contractures", "No contractures"],
    ["", "Less pruritic and painful", "Pruritic and painful"], ["", "Occur after injury only: Disruption of skin continuity, burns", "Spontaneous appearance without skin injury possible"],
    ["", "Generally arise within 4 weeks, grow intensely for several months, then regress often within 1 year", "Appear within several months after initial scar, then gradually proliferate indefinitely"],
    ["", "Occur on points with excessive tensile forces: Across joint surfaces, sternum, neck, palm, and soles after injury", "Occur often on the chest, shoulders, trunk, back of the neck, and earlobes; rarely on the palms or soles"],
    ["", "Regress spontaneously", "Do not regress spontaneously"],
    ["Histologic features", "Fine and thin collagen fibers oriented parallel to the epidermis", "Large and thick collagen fibers; closely packed collagen fibrils; increased ratio of type 2 to type 3 collagen"],
    ["", "Nodules with increased fibroblast density", "Increased fibroblast density in enlarging borders, acellular in keloid center"],
    ["", "Presence of α-smooth-muscle actin-expressing myofibroblasts is typical", "Lack of α-smooth-muscle actin-expressing myofibroblasts"]],
    "(Reprinted from Neligan PC, Chang J, eds. Plastic Surgery. 3rd ed. Elsevier; 2013.)"), "Review of PRS Table 21.3.", [RV])

# ---------------- shared source blocks (each sits on every card that carries a figure or diagram drawn from it)
ABI_J = "Ankle-brachial index: Greater than 1.2: Noncompressible (calcified). 0.9 to 1.2: Normal. 0.5 to 0.9: Mixed arterial/venous disease. Less than 0.5: Critical stenosis. Less than 0.2: Ischemic gangrene likely." + J2
LAB_J = "Albumin (t1/2 approximately 20 days): Mild malnutrition: 2.8 to 3.5 g/dL. Moderate malnutrition: 2.1 to 2.7 g/dL. Severe malnutrition: Less than 2.1 g/dL. Prealbumin (t1/2 approximately 3 days), “Rule of fives”: Normal: Greater than 15 mg/dL. Mild deficiency: Less than 15 mg/dL. Moderate deficiency: Less than 10 mg/dL. Severe deficiency: Less than 5 mg/dL." + J2
EPI_J = "Epithelialization: Mobilization: Loss of contact inhibition—cells at edge of wound or in appendages (in partial thickness wounds) flatten and break contact (integrins) with neighboring cells. Migration: Cells move across wound until meeting cells from other side, then contact inhibition is reestablished. Mitosis: As cells at edge migrate, basal cells further back from the wound edge proliferate to support cell numbers needed to bridge wound. Differentiation: Reestablishment of epithelial layers is from basal layer to stratum corneum after migration ceases." + J1
VEN_G = "Vascular CW include venous (70% of cases), arterial (10%), or mixed (15%) etiology. Venous CW are typically located above the medial malleolus, have irregular edges, and tend to be superficial. The wound bed is yellow/pale red and exudate is common. Surrounding skin is indurated and hyperpigmented because of fibrosis. Pain is not always present." + G
ART1_G = "Arterial CW have a punched-out appearance and are classically located on the lateral side of the lower leg and/or distally and over bony prominences (eg, toes, heels, and ankles)." + G
ART2_G = "Arterial CW usually have a smaller size compared to venous CW but extend deeper (involving muscles, tendons, and bones) and are more painful. The wound bed has necrotic eschars, while the surrounding skin has signs of atrophy, with pale color and loss of hair." + G

# ---------------- NEW cards (2026-10-20)
def _N(t, figs=(), x="", m="", g="", j="", a="", tags=()):
    c = dict(t=t, x=x, m=m, g=g, j=j, a=a, n="", tags=list(tags))
    if "[Janis Ch. 1]" in j: c["tags"].append(TJ1)
    if "[Janis Ch. 2]" in j: c["tags"].append(TJ2)
    if "[Janis Ch. 10]" in j: c["tags"].append(TJ10)
    if "[Michigan Ch. 1]" in m: c["tags"].append(TM1)
    if "[Michigan Ch. 2]" in m: c["tags"].append(TM2)
    if "[Review of PRS Ch. 21]" in a: c["tags"].append(RV)
    if "[PRS Essentials Ch. 5]" in a: c["tags"].append(TPE)
    if I in a or H in a: c["tags"].append(BR)
    for key in figs:
        col, htm, ident, ft = K[key]
        c[col] = (c[col] + "<br>" if c[col] else "") + htm
        c["tags"] += [tg for tg in ft if tg not in c["tags"]]
    c["tags"] = list(dict.fromkeys(c["tags"]))
    NEW.append(c)

_NN0 = len(NEW)
_N("Platelets release {{c1::thromboxane A2}}, causing transient vasoconstriction that aids hemostasis.", ["NF1", "RF211"],
   m="Coagulation: Platelets arrive and degranulate, releasing thromboxane A2 that causes transient vasoconstriction to facilitate hemostasis with thrombus formation. PDGF and TGFB are also released." + M1)
_N("Myofibroblasts appear on day {{c1::3}} and reach their maximum on days {{c2::10 to 21}}.", ["MF21", "NF1"],
   j="Myofibroblast: Specialized fibroblast with contractile cytoplasmic microfilaments. Appear on day 3; maximal on days 10–21; disappear as contraction is complete." + J1,
   m="Myofibroblasts appear at day 3 and reach the maximum level at days 10 to 21." + M1)
_N("Collagen deposition in a healing wound is greatest during the {{c1::proliferative}} phase.", ["RF211", "NF1"],
   a="Collagen deposition occurs equally during all phases of wounding healing is incorrect because collagen deposition is heaviest during the proliferative phase." + I
     + "<br>Proliferative/fibroblastic: 3 to 5 days after injury, fibroblasts migrate into the wound and become predominant cell type. It is during this time that the greatest rate of collagen synthesis occurs in the wound." + R)
_N("Procollagen is converted to collagen by removal of its {{c1::amino and carboxy terminal}} groups.", ["J162", "NF1"],
   a="Amino and carboxy terminal groups removed from procollagen to produce collagen." + H)
_N("A chronic wound fails to achieve anatomic and functional integrity over {{c1::3 months}}.", ["NF2", "NF5"],
   x="[MICHIGAN: over 3 months; NELIGAN: no significant progress toward healing within 30 days, or skin integrity still broken at 3 months]",
   m="Chronic wound failure (nonhealing wounds): Failure to achieve anatomic/functional integrity over 3 months." + M1,
   a="Wounds are defined as chronic if they have not shown significant progress towards healing within 30 days of the initial injury. Chronic wounds are classified as wounds that have not proceeded normally through the different stages in wound healing, and skin integrity remains broken at 3 months." + NL)
_N("Chronic wounds show {{c1::increased::increased/decreased}} matrix metalloproteinases and {{c2::decreased::increased/decreased}} tissue inhibitors of metalloproteinases.", ["NF2"],
   m="Abnormal ECM dynamics: Increased MMPs, decreased TIMPs." + M1,
   a="The chronic wound microenvironment: imbalance between matrix-degrading enzymes and their inhibitors. Metalloproteinase levels are elevated, resulting in extracellular matrix degradation." + R)
_N("Within 12 months, about {{c1::40%}} of diabetic wounds and {{c2::70%}} of venous wounds recur.", ["NF9", "NF11"],
   g="CW have a high rate of recurrence (eg, 40% of diabetic wounds and 70% of venous wounds within 12 months)." + G)
_N("After pressure ulcers, {{c1::venous}} wounds are the most common chronic wounds.", ["NF11", "NF10"],
   g="Venous CW: These are the most common CW (after pressure ulcers)." + G)
_N("An ankle-brachial index of {{c1::0.90}} or less is strongly associated with risk of chronic wounds.", ["GABI"],
   g="PAD is usually screened using an ankle-brachial index (ABI), with a value of 0.90 or less strongly association with risk of CW." + G, j=ABI_J, tags=[GENT])
_N("Plain radiographs have a sensitivity of only {{c1::14-54%}} for osteomyelitis.", ["NF5", "NF2"], x="MRI: 80-90% sensitivity, 60-90% specificity",
   j="Plain films: Osteomyelitis (14–54% sensitivity; 70% specificity). MRI/MRA: Osteomyelitis (80–90% sensitivity; 60–90% specificity)." + J2)
_N("Accurate wound cultures require {{c1::excisional biopsy}} of tissue or bone, as superficial swabs are not diagnostically useful.", ["NF5", "NF2"],
   j="Proper culture technique requires excisional biopsy of tissue/bone, preferably post debridement if taken operatively. Superficial swabs are NOT diagnostically useful." + J2)
_N("Systemic antibiotics for an infected chronic wound are given as a {{c1::10-day}} course after debridement.", ["NF5", "NF2"], x="local antibiotics: not continued over 10 days",
   g="For infected wounds, systemic antibiotic therapy (parenteral or oral, 10-day course) is required, following adequate debridement of necrotic and infected tissue. Local antibiotics are generally less effective and should not be continued for more than 10 days." + G)
_N("Systemic antibiotics help a contaminated acute wound only if a therapeutic tissue level is reached within {{c1::4 hours}} of injury or debridement.", ["NA1", "NF6"],
   a="Antibiotics - systemic antibiotics are only of use if a therapeutic tissue level can be reached within four hours of injury or debridement." + PE)
_N("The chemotherapy agents most detrimental to wound healing are {{c1::doxorubicin, cyclophosphamide, methotrexate, BCNU, and nitrogen mustard}}.", ["NF5", "TR212"],
   m="Chemotherapy: Most detrimental agents are doxorubicin, cyclophosphamide, methotrexate, bischloroethylnitrosourea (BCNU), and nitrogen mustard." + M1)
_N("Vitamin A counteracts most corticosteroid effects on wound healing except {{c1::wound contraction}} and {{c1::infection}}.", ["NF5", "TR212"],
   x="usual regimen: 10,000 to 25,000 IU orally daily for 5 to 14 days",
   a="Since then, supplementation of vitamin A in patients receiving corticosteroids has been shown to counteract most of the deleterious effects of corticosteroids in wound healing, with the exception of wound contraction and infection. Most proposed regimens include oral administration of 10,000 to 25,000 international units (IU) per day for 5 to 14 days." + I)
_N("After bariatric surgery, patients should take {{c1::60 to 70 g}} of protein daily for 2 to 4 weeks before and 1 to 2 months after elective surgery.", ["NF5"],
   a="It is recommended that postbariatric patients consume 60 to 70 g/day of protein 2 to 4 weeks prior to surgery and for 1 to 2 months postoperatively." + I
     + "<br>After bariatric surgery, patients are recommended to consume 60–70 g of protein per day for 2–4 weeks prior to elective surgery and 1–2 months postoperatively to improve wound healing rates." + R)
_N("E-cigarettes impair wound healing through nicotine-induced peripheral {{c1::microvascular vasoconstriction}}.", ["NF5", "TR212"],
   a="Nicotine-induced vasoconstriction in the periphery leads to relative skin ischemia and poor wound healing." + I
     + "<br>E-cigarettes have similar negative effects on wound healing as traditional cigarettes due to their nicotine content, which leads to peripheral microvascular vasoconstriction and also contributes to increased platelet aggregation." + R)
_N("Patients with hemophilia need factor VIII levels of {{c1::80%}} of normal in the perioperative period.", ["NF5"],
   j="Hemophilia: 80% of normal factor VIII levels are recommended in perioperative period." + J2)
_N("Acute wound dehiscence most commonly occurs {{c1::7 to 10 days}} after surgery.", ["NF5", "NF6"],
   m="Acute wound failure (dehiscence): Postoperative separation of the surgical incision. Most commonly happens at 7 to 10 days postoperatively, can happen any time from day 1 to more than 20 days after surgery." + M1)
_N("{{c1::Technical error}} is the most common cause of early fascial dehiscence after abdominal surgery.", ["NF5"],
   m="Surgeon factors: Technical error (most common cause for early fascial dehiscence within several days after abdominal surgery)." + M1)
_N("{{c1::Seroma}} is the most common cause of late skin dehiscence after post-bariatric body contouring.", ["NF5"], x="early dehiscence: often patient movement",
   m="Local factors: Seroma (the most common cause of late postoperative skin dehiscence following post-bariatric body contouring)." + M1,
   a="Early wound dehiscence (immediate postoperative period) may be caused by patient movement. Late wound dehiscence is often due to underlying seroma, although infection and skin necrosis can occur." + R
     + "<br>Seroma MCC of trunk procedures in MWL patients -> leads to wound dehiscence." + H)
_N("The main advantage of alginate over saline gauze dressings is {{c1::less frequent}} dressing changes.", ["NF12"],
   a="They are more expensive than traditional saline-gauze dressings but are typically far more absorptive, allowing for less frequent dressing changes." + I
     + "<br>Main advantage to alginate over traditional gauze dressings is a decrease in dressing change frequency." + R)
_N("Hydroactive multilayered polymer dressings trap exudate and suit highly exuding superficial wounds such as {{c1::venous}} ulcers.", ["NF12", "NF11"],
   g="Hydroactive (foamlike) multilayered polymers: Are highly absorbent dressings that trap—but do not remove, differently from foam dressings—exudate to maintain moisture. These dressings are ideal for highly exuding superficial wounds (eg, venous CW, and minor burns), cavity CW, or CW over joints." + G)
_N("Hydrocolloid dressings create an {{c1::acidic}} environment that inhibits bacterial growth.", ["NF12"],
   g="In addition, they create an acidic environment that inhibits potential bacterial growth." + G)
_N("In negative pressure wound therapy, blood flow increases most at {{c1::80 mm Hg}} of subatmospheric pressure.", ["NF13"],
   x="[JANIS: 50 to 125 mm Hg applied; NELIGAN: 80 to 125 mm Hg maintained continuously]",
   j="Pressure of –50 to –125 mm Hg applied. Maximum increase in blood flow seen at –80 mm Hg." + J10,
   a="Typically, a negative pressure of −80 mmHg to −125 mmHg is maintained continuously on the wound." + NL)
_N("Black polyurethane NPWT foam has a pore size of {{c1::400 to 600}} μm to maximize tissue growth.", ["NF13"], x="white polyvinyl alcohol foam: denser pores, 60 to 270 μm",
   j="Polyurethane “black” foam: Hydrophobic. Average pore size range of 400 to 600 μm to maximize tissue growth. Polyvinyl alcohol “white” foam: Hydrophilic. Denser pore distribution, 60 to 270 μm." + J10)
_N("Intermittent or cyclical negative pressure produces {{c1::more rapid}} granulation tissue deposition than continuous pressure.", ["NF13"],
   j="Continuous, cyclical, or intermittent pressure applications available. Intermittent and cyclical pressure shown to produce more rapid granulation tissue deposition." + J10)
_N("In negative pressure wound therapy, {{c1::lower::lower/higher}} negative pressure is used in poorly perfused tissue.", ["NF13"], x="large amount of exudate: higher negative pressure",
   j="Higher negative pressure beneficial when amount of exudate is large. Lower negative pressure beneficial in poorly perfused tissue." + J10)
_N("Negative pressure wound therapy is contraindicated in a wound containing {{c1::malignancy}}.", ["NF13"],
   g="It is contraindicated or should be used with caution in the presence of necrotic tissue or slough, exposed structures (eg, blood vessels, organs, tendons, or nerves), malignancy, fistulas, osteomyelitis, and active bleeding." + G,
   j="Contraindications to negative pressure wound therapy: exposed vessels, nerves, and organs; malignancy in wound; untreated osteomyelitis; nonenteric or unexplored fistulas; fresh anastomotic site; necrotic tissue with eschar present." + J10,
   a="In addition to exposed vessels, NPWT should not be used in the setting of active, uncontrolled infection, malignant wounds, wounds with unexplored and/or nonenteric fistulas, and poorly debrided wounds." + I)
_N("Negative pressure wound therapy over an undebrided wound most likely causes {{c1::infection}} from retained necrotic tissue.", ["NF13", "NF10"],
   x="next most common: bleeding, usually in anticoagulated patients",
   a="Infection due to retained necrotic tissue would be the most likely complication in this patient. The vacuum-assisted negative pressure wound closure device should not be used in place of good wound care principles such as debridement. Bleeding is the next most common complication, but is usually seen in anticoagulated patients and after debridement." + I)
_N("Negative pressure wound therapy removes interstitial fluid so interstitial pressure falls below {{c1::capillary filling}} pressure and wound bed capillaries reopen.", ["NF13"],
   x="does not auto-debride<br>collagen synthesis: not directly affected",
   a="The fluid-based mechanism involves the removal of excess interstitial fluid from the wound bed by the vacuum, which results in the interstitial pressure decreasing below the capillary filling pressures, thus allowing “re-opening” of these wound bed capillaries. Collagen synthesis is not directly affected by NPWT. NPWT does not auto-debride wounds." + I)
_N("Washing a sutured skin wound with tap water within {{c1::12 hours}} of surgery does not raise the surgical site infection rate.", ["NF6"],
   a="This includes a rigorous randomized control trial in which patients with defects following skin lesion removal were divided into groups with tap water wound washing within 12 hours of surgery versus those asked to keep wound dry for 48 hours, where the incidence of surgical site infection in the wash group was not inferior to the dry group." + I)
_N("Cyanoacrylate skin adhesive is contraindicated over {{c1::mucosa}} and over contaminated wounds such as dog bites.", ["NF6", "NA1"],
   a="The U.S. Food and Drug Administration–approved package insert for a major brand of skin adhesive specifically indicates use on mucosa and over dirty wounds such as dog bites to be contraindicated." + I
     + "<br>Topical skin adhesive: Contraindicated for use over mucosa or in contaminated wounds (e.g., dog bites)." + R)
_N("Cyanoacrylate glue as the only closure has a {{c1::higher::higher/lower}} dehiscence rate than suture closure.", ["NF6"],
   a="This simplicity of closure does come with the cost of a higher dehiscence rate, so glue closures may be inappropriate for longer, more complex wounds." + I
     + "<br>Topical skin adhesive: Disadvantages: higher risk of dehiscence compared with suture closure." + R)
_N("Most chemotherapy extravasation injuries are managed {{c1::nonoperatively}}.", ["NF5", "TR212"], x="paclitaxel: a vesicant<br>minimal symptoms: line removal and observation",
   a="Although operative debridement is sometimes indicated in extravasation injuries, it is unusual, and expectant management is the norm. The vast majority of extravasations are managed non-operatively." + I)
_N("Extravasation of concentrated calcium solution is treated with local {{c1::hyaluronidase}} injection.", ["NF5", "TR212"],
   a="Extravasation of concentrated calcium solutions should be treated with local injection of hyaluronidase." + R)
_N("Lower-grade radiation dermatitis is treated with a low- to medium-potency topical {{c1::corticosteroid}}.", ["NF5"], x="example: hydrocortisone 1% cream",
   a="For the lower grade changes described for this patient, topical corticosteroids with low to medium potency, such as hydrocortisone 1% cream, are recommended." + I
     + "<br>Radiation dermatitis is one of the most common side effects of radiation, characterized by erythema, edema, and dry desquamation. In addition to skin washing, for lower-grade changes, topical corticosteroids (e.g., hydrocortisone) is recommended." + R)
_N("A chronic wound at the site of a prior malignancy that fails months of wound care needs {{c1::biopsy}} and culture.", ["NF2", "TR212"],
   a="Based on the clinical scenario described, wound biopsy and culture is the most appropriate management option. Despite wound debridement and moist wound care, the wound has not improved and is in the region of a previous malignancy." + I)
_N("Leg elevation above the heart for about {{c1::120 minutes}} daily promotes venous ulcer healing.", ["NF11"],
   a="Simple leg elevation, in which the patient lies recumbent, and the lower extremities are elevated above the heart, promotes ulcer healing when done for approximately 120 minutes daily." + NL)
_N("Adjunct {{c1::pentoxifylline}} can contribute to better venous ulcer outcomes.", ["NF11"],
   g="Adjunct venotonic/venoactive therapy with pentoxifylline can also contribute to better outcomes." + G)
_N("Failure of macrophages to transition to the {{c1::M2}} phenotype is associated with chronic wounds.", ["NF2", "NF1"], x="M1: proinflammatory<br>M2: anti-inflammatory, transition to proliferation",
   a="Proinflammatory macrophages, termed “M1” macrophages, are responsible for the actions described within the inflammatory phase. As the inflammatory phase ends, anti-inflammatory macrophages, termed “M2” macrophages, are necessary to transition to a proliferative phase. A failure of macrophages to transition to the M2 phenotype is associated with the development of chronic wounds." + NL)
_N("Epithelialization proceeds from the wound margins toward the center at {{c1::1 mm}} per day under ideal circumstances.", ["NF1", "MF11"],
   a="Healing by secondary intention: Epithelialization proceeds from wound margins towards center at 1 mm/day under ideal circumstances." + PE)

# ---------------- updates to existing notes
def _rend(s): return re.sub(r"\s+", " ", upd.strip(re.sub(r"\{\{c\d+::(.*?)(::[^}]*)?\}\}", r"\1", s))).strip()
_con = upd.ro()
_ALL = {g: _rend(f.split("\x1f")[0]) for g, f in _con.execute("select guid, flds from notes where mid=?", (upd.MID,))}
_CHN = [g for g, f, t in upd.chapter_notes(_con, 2)]
_con.close()
_sf = os.path.expanduser("~/mnt/Anki/_ClaudeProject/work/state_ch002.json")
_gf = os.path.expanduser("~/mnt/Anki/_ClaudeProject/chapters/plans/ch002_guids.json")
_gm0 = _json.load(open(_gf)) if os.path.exists(_gf) else {}
_OWN = set(_gm0.values())
for _c in NEW[_NN0:]:   # this run's own new cards are never lookup targets
    _ALL.pop(_gm0.get(upd.norm(_c["t"])), None)
if os.path.exists(_sf):   # rebuild: match stems against the notes as they were before this chapter's plan
    for _g0, (_f0, _t0) in _json.load(open(_sf)).items(): _ALL[_g0] = _rend(_f0.split("\x1f")[0])
def _gx(sub):
    hits = [g for g, s in _ALL.items() if sub in s and (g not in _OWN or g in _CHN)]
    assert len(hits) == 1, ("stem match", sub, hits); return hits[0]

def _u(sub, why=None, sub_t=None, x=None, tags=(), **add):
    g = _gx(sub); d = UPD.setdefault(g, {})
    if sub_t: d.setdefault("sub", {})["t"] = sub_t
    if why: d["why"] = why
    a = {k: v for k, v in add.items() if v}
    if x: a["x"] = x
    if a:
        dd = d.setdefault("add", {})
        for k, v in a.items(): dd[k] = (dd[k] + "<br>" if dd.get(k) else "") + v
    tg = list(tags)
    for tok, tgv in [("[Janis Ch. 1]", TJ1), ("[Janis Ch. 2]", TJ2), ("[Janis Ch. 10]", TJ10)]:
        if tok in add.get("j", ""): tg.append(tgv)
    for tok, tgv in [("[Michigan Ch. 1]", TM1), ("[Michigan Ch. 2]", TM2)]:
        if tok in add.get("m", ""): tg.append(tgv)
    if "[Review of PRS Ch. 21]" in add.get("a", ""): tg.append(RV)
    if "[PRS Essentials Ch. 5]" in add.get("a", ""): tg.append(TPE)
    if I in add.get("a", "") or H in add.get("a", ""): tg.append(BR)
    if tg: d["tags_add"] = list(dict.fromkeys(d.get("tags_add", []) + tg))
    return g
NEWBY = {}   # this plan's earlier NEW cards are edited through their dicts, not UPD
_gm = _json.load(open(_gf)) if os.path.exists(_gf) else {}
for _c in NEW:
    _n = upd.norm(_c["t"])
    if _n in _gm: NEWBY[_gm[_n]] = _c
def _nadd(guid, **add):   # additive source on an earlier NEW card of this chapter
    c = NEWBY[guid]
    for k, v in add.items():
        if k == "tags": c["tags"] = list(dict.fromkeys(c.get("tags", []) + v)); continue
        c[k] = (c[k] + "<br>" if c.get(k) else "") + v

# corrections (Text changes, logged with before, after and reason)
_u("mixed arterial and venous disease has a value from", sub_t=("{{c1::0.6}}", "{{c1::0.5}}"),
   why="Janis Ch. 2 gives 0.5 to 0.9 for mixed arterial/venous disease (and less than 0.5 for critical stenosis); the card had 0.6.", j=ABI_J, tags=[GENT])
_u("noncompressible veins have a value", sub_t=("noncompressible veins", "noncompressible vessels"),
   why="The ankle-brachial index measures arterial pressure; Janis Ch. 2: greater than 1.2 is noncompressible (calcified). 'Veins' changed to 'vessels'; the tested value is unchanged.", j=ABI_J, tags=[GENT])
_u("normal veins have a value from", sub_t=("normal veins", "normal vessels"),
   why="The ankle-brachial index measures arterial pressure, not veins (Janis Ch. 2: 0.9 to 1.2 is normal). 'Veins' changed to 'vessels'; the tested values are unchanged.", j=ABI_J, tags=[GENT])
for _s in ["critical stenosis has a value", "likely ischemic gangrene has a value"]: _u(_s, j=ABI_J, tags=[GENT])
_cx = upd.ro(); _XF = {g: f.split("\x1f")[1] for g, f in _cx.execute("select guid, flds from notes where mid=?", (upd.MID,))}; _cx.close()
if os.path.exists(_sf):
    for _g0, (_f0, _t0) in _json.load(open(_sf)).items(): _XF[_g0] = _f0.split("\x1f")[1]
for _s in ["mixed arterial and venous disease has a value", "noncompressible veins have a value", "normal veins have a value", "critical stenosis has a value", "likely ischemic gangrene has a value"]:
    _g1 = _gx(_s)
    if "0.9 - 0.6" in _XF.get(_g1, ""):
        UPD[_g1].setdefault("sub", {})["x"] = ("0.9 - 0.6", "0.9 - 0.5")
        UPD[_g1]["why"] = (UPD[_g1].get("why", "") + " " if UPD[_g1].get("why") else "") + "Extra: the hand-written ABI list gave mixed arterial/venous disease as 0.9 - 0.6; Janis Ch. 2 gives 0.5 to 0.9."


# discrepancies and second sources on existing notes (additive)
_u("The tensile strength during remodeling is", x="[JANIS: 80% at 3 months; MICHIGAN: 80% at 2 months and beyond; GRABB: 70-80% at 6 weeks or later]",
   j="Tensile strength: 3% at 1 week, 30% at 3 weeks, 80% at 3 months." + J1, m="The wound achieves 3% of its original strength at 1 week, 30% original strength at 3 weeks, and 80% original strength at 2 months and beyond." + M1,
   g="Ultimately, wounds repair into a scar, which has 20% of initial biomechanical strength at 3 weeks and 70% to 80% at 6 weeks or later." + G)
_u("Fibroblasts are the dominant cell at", x="[JANIS: dominant at 7 days; MICHIGAN: predominant at 3 to 5 days]",
   j="Fibroblasts: Move into wound on days 2–3, dominant cell at 7 days, high rate of collagen synthesis from day 5 to week 3." + J1,
   m="Fibroblasts are the predominant cell population at 3 to 5 days and transform into myofibroblasts to promote wound contraction." + M1)
_u("The three phases of wound healing are", x="[JANIS: three phases; GRABB: four phases, hemostasis first]",
   j="Three phases of wound healing: 1. Inflammatory phase (days 1 to 6). 2. Fibroproliferative phase (day 4 to week 3). 3. Maturation/remodeling phase (week 3 to 1 year)." + J1,
   g="Wound healing is a highly orchestrated phenomenon, classically divided into four overlapping and interacting phases: hemostasis, inflammation, proliferation, and remodeling." + G)
_nadd("+VLxysfZdh", x="[JANIS: 25,000 IU by mouth daily; REVIEW OF PRS: 15,000 IU daily for 7 days]",
      j="Vitamin A: Reverses delayed wound healing from steroids; does not affect immunosuppression. 25,000 IU by mouth once per day increases tensile strength, or 200,000 IU topical every 8 hours increases epithelialization." + J1,
      a="Vitamin A has been shown in multiple studies to offset the detrimental effects of corticosteroids on wound healing." + I
        + "<br>Impairment of wound healing caused by use of corticosteroids can be reversed by the oral administration of vitamin A (retinoic acid), 15,000 IU daily, for 7 days." + R, tags=[TJ1])
_u("In smokers, nicotine can", x="IN-SERVICE: nicotine has no direct effect on platelets", tags=[NRV],
   j="Nicotine: Constricts blood vessels, increases platelet adhesiveness." + J1,
   a="Platelet aggregation is incorrect. Nicotine does not have a direct effect on platelets. In some studies, platelet aggregation appears to be reduced with long-term administration of nicotine." + I)
_nadd("MJmKuLKyMd", x="[MICHIGAN: over 10 years for all wounds; PRS ESSENTIALS: booster within 5 years for contaminated wounds]",
      a="Updated tetanus vaccine. Administer if not within 10 years of booster for clean minor wounds or within 5 years for contaminated wounds." + PE, tags=[TPE, NRV])
_nadd("jyPHEGqu/V", x="[JANIS: lowest fistula rates with NPWT, standard of care for temporary abdominal closure; IN-SERVICE: no benefit, possible higher fistula rate]",
      j="NPWT is used for open abdomen after damage control laparotomy in trauma. It functions as a temporary abdominal closure (TAC). Highest closure rates with NPWT. Lowest fistula rates with NPWT. Recognized as the standard of care for TAC." + J10, tags=[TJ10, NRV])
_nadd("2N65rElS3y", x="IN-SERVICE: more than ten times its weight",
      a="Calcium alginates are fibers made of brown seaweed fibers, and they can hold more than ten times their weight in fluid." + I + "<br>Alginates absorb up to 20 times their weight and are used to manage exudative wounds." + R, tags=[RV])
_u("recommended dressing changes are", x="[JANIS: three times weekly; GRABB: every 3 to 4 days; NELIGAN: every 48 to 72 hours]",
   g="Dressings are changed every 3 to 4 days with devices available for inpatient and outpatient/home care." + G,
   a="VAC dressings are commonly changed every 48–72 hours, although they can be maintained longer if no infection is present." + NL)
_nadd("DDf9lP3ZEK", m="Primary intention: Immediate primary closure of a surgical incision (epithelialization occurs in ~24 hours)." + M1, tags=[TM1])
_nadd("wvswGN5MT4", m="Anemia by itself does not impair wound healing." + M1,
      a="Anemia, even to severe levels, has not been found to impair wound healing when circulation is maintained." + R, tags=[TM1, RV])
_nadd("D9m8+j6xYA", j="Transcutaneous oxygen tension (TcPO2): Greater than 40 mm Hg: Normal. Less than 30 mm Hg: Abnormal." + J2,
      a="It is known that wounds in the lower extremities will not heal if the partial oxygen pressure is less than 30 mmHg." + NL, tags=[TJ2])
_u("is due to COL5A1, COL5A2, or COL1A1", a="Classical EDS is caused by an autosomal dominant mutation involving the COL5A1 or COL5A2 genes, which are involved in collagen type V synthesis. Common symptoms include skin hyperextensibility, widened atrophic “cigarette paper” scars, generalized joint hypermobility involving three or more joints, and easy bruising." + I)
_u("not recommended if there are exposed", a="The presence of exposed vessels is an absolute contraindication to its use; arterial rupture has been reported with multiple fatalities." + I)
_u("persistent or untreated", a="The use of negative pressure therapy (NPT) is contraindicated in wounds with active infection including osteomyelitis. Negative pressure dressings in these wounds convert an open, draining wound into a closed wound, which could potentially lead to abscess formation and/or sepsis." + I)
_u("follows the rule of fives, and normal levels are", x="[JANIS: over 15 mg/dL; MICHIGAN: over 17]",
   m="Assess nutrition with albumin level (normal >3.5 g/dL, 20 day half-life) or pre-albumin level (normal >17 g/dL, 3 day half-life)." + M1)
for _s in ["Albumin levels for mild malnutrition", "Albumin levels for moderate malnutrition", "Albumin levels for severe malnutrition", "Prealbumin is also known as",
           "follows the rule of fives, and normal levels are", "follows the rule of fives, and mild", "follows the rule of fives, and moderate", "follows the rule of fives, and severe",
           "Prealbumin is considered an", "The half-life of albumin is", "The half-life of prealbumin is"]:
    _u(_s, j=LAB_J, tags=[GENT])
for _s in ["The first stage of epithelialization", "The second stage of epithelialization", "The third stage of epithelialization", "The fourth stage of epithelialization"]:
    _u(_s, j=EPI_J, tags=[GENT])
_nadd("zNu+Q2+Fy7", g=VEN_G + "<br>" + ART1_G, tags=[GENT])
_nadd("rl8uHOjoFn", g=ART2_G + "<br>" + VEN_G, tags=[GENT])
_nadd("AwQPcSsbJy", tags=[GENT]); _nadd("z9XkH9RGFh", tags=[GENT])

DUP_OK = []
NOTES += [
 "2026-10-20 update run under Card Instructions v15 (figure and table mandates): 42 new cards, mostly from Michigan ch1, Janis ch2 and ch10, Review of PRS ch21, Neligan V1 ch15, PRS Essentials ch5 and the in-service deck.",
 "The composed 'Advanced wound dressings (from chapter prose)' table of the Oct 4 run was removed from the 10 dressing cards (Kim's decision 2026-10-20); each now carries its own Grabb sentence plus Neligan Figure 15.12, the book's own dressing chart.",
 "Michigan Table 2-1 (tetanus) was retyped from the page image: the Oct 4 copy dropped 'consider immunoglobulin if toxoid is not administered' and paraphrased the cells. Corrected on both tetanus cards.",
 "Text corrections (hand-written ABI cards): mixed arterial/venous disease 0.6 to 0.9 corrected to Janis's 0.5 to 0.9; 'noncompressible veins' and 'normal veins' corrected to 'vessels'.",
 "Discrepancies recorded on cards, not resolved: tensile strength at maturity (Janis, Michigan, Grabb); dominant fibroblast day (Janis 7, Michigan 3 to 5); three versus four phases; vitamin A dose (in-service 20,000, Janis 25,000, Review of PRS 15,000); NPWT dressing-change interval; alginate absorption (20 times vs more than 10 times); prealbumin normal (15 vs 17).",
 "Needs.Review: the nicotine/platelet card (Janis says nicotine increases platelet adhesiveness, the in-service rationale says nicotine has no direct effect on platelets); the tetanus 10-year card (PRS Essentials boosts contaminated wounds at 5 years); the NPWT-laparotomy card (Janis: lowest fistula rates and standard of care for temporary abdominal closure; the in-service rationale: no benefit, possible higher fistula rate).",
 "Review of PRS Table 21.3 prints 'increased ratio of type 2 to type 3 collagen' for keloids and Table 21.1 prints 'somatostatin-C' for IGF-1; both copied as printed (T3). The collagen-ratio cards follow Michigan (3.5:1, 2:1, 18:1).",
 "Neligan V1 Figures 15.3 and 15.4 were already in the collection from the Ch 3 run and are referenced by name; Neligan Figures 15.11 and 15.17 and Algorithms 15.1 and 15.2 are not in the figure index. 15.11 (venous stasis ulcer) and both algorithms are placed; 15.17 (a 3D wound camera) is omitted for the same reason as 15.14 to 15.16.",
 "Janis Figure 10.1 has a caption and three blank panels in the PDF: omitted. Janis ch1 Figures 1.1 to 1.3 and Table 1.3 were placed in the Ch 3 run and are reused by name.",
 "Michigan ch1 also covers bone, tendon, cartilage and nerve healing. Its nerve figure (1-2) and Table 1-1 (Sunderland and Seddon) were placed on the Ch 8 nerve anatomy and classification cards. Bone, tendon and cartilage facts were not carded here (they belong to the fracture, tendon and cartilage chapters).",
 "Six generated diagrams (tag Generated.Figure::Wound.Healing): ABI ranges, albumin and prealbumin grades (Janis Ch. 2), bacterial burden (Michigan Ch. 2), venous vs arterial chronic wounds (Grabb Ch. 2), Wagner grade and HBOT (in-service rationale), the four stages of epithelialization (Janis Ch. 1). The source text of each sits on every card that carries it.",
 "In-service items left for their own chapters: hand radiation exposure doses (Grabb 20), xeroderma pigmentosum (17), facial reanimation, transplant infection timing and rejection (VCA), keloid radiation complications (3), aplasia cutis (scalp), mandible fracture infection, antibiotic prophylaxis in breast surgery.",
 "Biobrane, TransCyte, CEA culture time and Integra on-label use (Review of PRS ch21) belong to the Ch 6 skin substitute cards and were not carded here; Janis Table 2.1 now sits on the skin substitute cards.",
 "No Netter plate covers wound healing; none is in the scope.",
]

# ---------------- figure and table assignment (every chapter note listed, most relevant first)
_GROUPS = [
 # Grabb ch2 cards
 (["High levels of TGF-beta1"], ["NF2", "TR211", "TJ11", "NF3"]),
 (["lose their scarless healing", "heal without scars in the oral", "Fetal healing shows a less robust", "Fetal wounds in the first two trimesters heal without scarring", "Fetal wounds in the first two trimesters are abundant", "Fetal healing can be scarless"], ["NF1"]),
 (["Adult scars lack skin appendages"], ["MF11", "NF1"]),
 (["A healing wound has 20%", "A skin incision has about 10%"], ["RF211", "NF1"]),
 (["Remodeling of collagen defines scar"], ["NF1", "RF211"]),
 (["long-standing scar or injury impairs"], ["NF2", "TR212"]),
 (["Platelet alpha granules release"], ["NF1", "MF21", "TJ11", "TR211"]),
 (["Cells appear in an acute wound"], ["MF21", "RF211", "NF1"]),
 (["fibroblasts differentiate into myofibroblasts"], ["NF1", "MF21"]),
 (["type III collagen is replaced by type I"], ["J162", "NF1"]), (["Lysyl oxidase is the enzyme"], ["J162"]), (["Vitamin C is a cosubstrate"], ["J162", "NF5"]),
 (["Of the immunosuppressants used", "Radiation damages wound bed vessels", "components of cigarette smoke"], ["NF5", "TR212"]),
 (["single perioperative dose of corticosteroid", "Vitamin A at 20,000 IU", "Anemia does not affect wound healing"], ["NF5"]),
 (["Isotretinoin impairs"], ["NF5", "MF11"]), (["The epidermis of a closed incision"], ["MF11", "NF6"]),
 (["Venous ulcers account for about 70%", "Venous ulceration follows valvular"], ["NF11", "TR212"]),
 (["typically located above the medial malleolus", "Venous ulcers are superficial", "Compression therapy for venous", "staged with the CEAP"], ["NF11"]),
 (["Arterial ulcers have a punched-out"], ["GVA", "NF2"]), (["Compared with venous ulcers, arterial"], ["GVA", "NF11"]),
 (["A diabetic ulcer carries"], ["NF9", "NA2"]), (["Neuropathic diabetic ulcers occur", "Semmes-Weinstein monofilament", "weight-bearing radiographs correlate", "transcutaneous oxygen pressure under"], ["NF9"]),
 (["Hyperglycemia enhances expression"], ["NF9", "NF2"]), (["Total contact casting is the standard", "The WIfI classification grades"], ["NF9", "NA2"]),
 (["Osteomyelitis is treated with antibiotics", "Wounds with exposed bone have", "most effective preventive measure against chronic", "Hyperbaric oxygen may be indicated for", "Topical hypochlorous acid"], ["NF5"]),
 (["wound debridement waits until revascularization"], ["NA2", "NF9"]), (["Calciphylaxis is an important"], ["NF2", "TR212"]),
 (["indicated for diabetic foot ulcers of Wagner"], ["GWAG", "NF9", "NA2"]), (["Hyperbaric oxygen has no proven utility"], ["NF10"]),
 (["granulocyte colony-stimulating factor reduces"], ["NF9"]), (["Becaplermin is recombinant human PDGF", "Becaplermin gel carries"], ["NA2", "TJ11", "TR211"]),
 (["As a skin graft bolster", "In damage-control laparotomy"], ["NF13"]),
 (["Semipermeable film dressings are permeable", "Semipermeable film dressings are avoided", "Polyurethane foam dressings are indicated", "Alginate dressings absorb", "Alginate dressings have a",
   "Alginate dressings are indicated", "Hydrofiber dressings are made", "Hydrocolloid dressings contain", "Hydrocolloid dressings promote", "Prolonged hydrocolloid use",
   "Hydrogel dressings rehydrate", "Medical honey draws", "Wet-to-dry dressings", "Wet-to-wet dressings", "Xeroform is gauze"], ["NF12"]),
 (["Collagenase debrides by cleaving", "Maggot debridement uses", "only surgical debridement is effective"], ["NF2"]),
 (["Wound irrigation is usually done", "High-pressure irrigation is favored"], ["NA1"]),
 (["Apligraf is a bovine collagen", "Dermagraft is a polyglactin", "Epicel is an autologous"], ["TJ21", "JF21"]),
 (["Skin regenerated over a dermal regeneration"], ["TJ21", "JF21", "MF11"]),
 (["Wounds closed after remaining open", "A contaminated wound in a patient with under 3", "needs toxoid only if over"], ["NA1", "NF6"]),
 (["bacterial counts over", "Beta-hemolytic streptococci inhibit"], ["NF5"]), (["wound has proliferating bacteria without"], ["GBAC"]),
 (["Allergic contact dermatitis to antibiotic"], ["NF6"]), (["Hyaluronidase injected within", "Ischemia from extravasated vasoconstrictors"], ["NF5", "TR212"]),
 (["The endpoint of dermabrasion is"], ["MF11"]),
 # hand-written Janis ch1, ch2, ch10 notes (no Grabb tag)
 (["The three phases of wound healing are", "The inflammatory phase of wound healing occurs", "The fibroproliferative phase of wound healing occurs", "The maturation or remodeling phase of wound healing occurs"], ["NF1", "RF211", "MF21"]),
 (["lymphocytes infiltrate at", "neutrophils infiltrate at", "macrophase infiltrate at"], ["RF211", "MF21", "NF1"]),
 (["Fibroblasts are the dominant cell at", "Fibroblasts have a high rate of collagen"], ["MF21", "RF211"]),
 (["The tensile strength during remodeling is"], ["RF211", "NF1", "MF21"]),
 (["Chronic wounds are hallmarked by", "The goal of debridement for chronic wounds", "A negative culture does not rule out", "Intraoperative cultures should be obtained"], ["NF2"]),
 (["Hypertrophic scars are primarily type", "Hypertrophic scars are characterized by abundant", "Hypertrophic scars have collagen oriented parallel", "Hypertrophic scars are common in areas of tension"], ["JF11", "NF3", "TR213"]),
 (["Keloid scars are primarily type", "Keloid scars are characterized by hypocellular"], ["JF12", "NF4", "TR213"]), (["Keloid scars require multimodal"], ["JF12", "NF4"]),
 (["Angiogenesis is the formation of new blood", "Vasculogenesis is the process", "Myofibroblasts are specialized fibroblasts", "Myofibroblasts are implicated in Dupuytren"], ["NF1"]),
 (["Angiogenesis is stimulated by low"], ["NF1", "TJ11", "TR211"]),
 (["equilibrium is reached between collagen", "remodeling phase of a wound, glycosaminoglycans", "remodeling phase of a wound, water content", "remodeling phase of a wound, vascularity"], ["RF211", "NF1"]),
 (["Type I and III collagen normally exist", "Type I collagen is the most abundant", "Type II collagen comprises", "Type III collagen comprises", "Type IV collagen comprises"], ["J162"]),
 (["The first stage of epithelialization", "The second stage of epithelialization", "The third stage of epithelialization", "The fourth stage of epithelialization"], ["GEPI", "MF11"]),
 (["less secondary contraction when more dermis"], ["MF11", "NF8"]),
 (["Primary wound healing is closed within"], ["NF6", "NA1"]), (["Secondary wound healing is when"], ["NF7", "NF1"]), (["When a subacute or chronic wound is converted"], ["NA1"]),
 (["Fitzpatrick skin type is a system"], ["MF11"]),
 (["Ehlers-Danlos syndrome is due to COL5A1", "Progeria is due to an LMNA", "Werner syndrome is due to a WRN", "Pseudoxanthoma elasticum is due to", "Pseudoxanthoma elasticum can be managed",
   "Cutis laxa is due to mutations"], ["NF5", "TJ12"]),
 (["Vitamin A may reverse delayed wound healing", "Vitamin E in large doses", "Zinc deficiency causes impaired", "In smokers, nicotine can", "Smoking cessation should occur",
   "Chronic steroids thin the dermis", "Clinical infection can lower oxygen", "Clinical infection can lower pH", "Clinical infection can raise collagenase", "Clinical infection can lowers",
   "Irradiated wounds demonstrate slower", "Chemotherapy has minimal effect", "Warmth improves wound healing", "Recommend a hemoglobin A1c below", "Hyperglycemia can result in immune",
   "Tight blood glucose control with intensive", "Hemoglobin A1c represents the average", "Preoperative serum albumin level was"], ["NF5"]),
 (["A moist wound environment speeds"], ["NF5", "NF12"]), (["Widened scars result from tension perpendicular"], ["JF13"]),
 (["Albumin levels for mild malnutrition", "Albumin levels for moderate malnutrition", "Albumin levels for severe malnutrition", "Prealbumin is also known as",
   "follows the rule of fives, and normal", "follows the rule of fives, and mild", "follows the rule of fives, and moderate", "follows the rule of fives, and severe",
   "Prealbumin is considered an", "The half-life of albumin is", "The half-life of prealbumin is"], ["GLAB"]),
 (["noncompressible veins have a value", "normal veins have a value", "mixed arterial and venous disease has a value", "critical stenosis has a value", "likely ischemic gangrene has a value"], ["GABI"]),
 (["Negative pressure wound therapy increases local", "Negative pressure therapy functions by inducing", "Negative pressure wound therapy removes fluid exudates",
   "not recommended if there are exposed", "persistent or untreated", "not recommended if there are unexplored", "Silver foam is"], ["NF13"]),
 (["AlloDerm is comprised of"], ["TJ21", "JF21"]),
 # other chapters: tables and figures of this scope placed on the cards they bear on
 (["Keloids are a fibroproliferative disorder that grows", "Hypertrophic scars are a fibroproliferative disorder that grows", "Hypertrophic scars are common on the knees",
   "Keloids are common on the chest", "Hypertrophic scars have well-organized collagen", "Under standard light microscopy, hypertrophic scar", "Normal skin collagen is basket-weave",
   "histologic hallmark of hypertrophic scar", "The type I to type III collagen ratio is 3.5:1", "Hypertrophic scars contain alpha-smooth muscle actin", "Keloids show increased fibroblast proliferation",
   "A hypertrophic scar becomes apparent about", "Hypertrophic scars can regress without", "Hypertrophic scars recur earlier", "Keloids may appear spontaneously",
   "Hypertrophic scars form scar contractures", "Hypertrophic scars are rarely more than 1 cm", "Increased fibroblast density occurs in both", "Keloid collagen bundles are thicker",
   "Keloids are only seen in humans", "Keloids are less common than hypertrophic"], ["TR213"]),
 (["Fetal wound healing is characterized by a high concentration of TGF-beta3", "TGF-beta1 and TGF-beta2 increase scar", "Anti-TGF-beta1 antibodies and recombinant",
   "both overexpress the fibrogenic cytokines", "Corticosteroids inactivate TGF-beta1"], ["TR211", "TJ11"]),
 (["syndrome is autosomal dominant, with joint laxity", "results from a defect in elastic fibers and is", "Patients with cutis laxa are at higher risk"], ["TJ12"]),
 (["Integra is composed of a bilayer", "The dermal layer of Integra is bovine", "Apligraf does not take like a skin graft", "MatriDerm is a dermal replacement", "RECELL sprays"], ["TJ21"]),
 (["The two classifications of nerve injury are", "A Sunderland classification first degree is equivalent", "A Sunderland classification second, third, and fourth",
   "A Sunderland classification fifth and sixth", "Sunderland classification first degree nerve", "Sunderland classification second degree nerve", "Sunderland classification third degree nerve",
   "Sunderland classification fourth degree nerve", "Sunderland classification fifth degree nerve", "Sunderland classification sixth degree nerve", "The loss of axon integrity spans",
   "A fourth-degree Sunderland injury"], ["TM11", "MF12"]),
 (["The vasa nervorum enter the nerve segmentally", "The perineurium is an extension of the", "Intrafascicular vessels within a peripheral nerve", "A fascicular group is a bundle",
   "The connective tissue sutured in a fascicular nerve repair", "The mesoneurium is the outermost"], ["MF12"]),
 (["The reconstructive ladder is a paradigm"], ["JF21", "JF22"]), (["The reconstructive elevator recognizes"], ["JF22", "JF21"]),
]
UPD["nyjcBLWl4b"].get("add", {}).pop("a", None)   # the Oct 4 Madden sentence is already on the note; left in, it would make the build skip the figures appended after it
ASSIGN = {}
for subs, keys in _GROUPS:
    for s in subs:
        g = _gx(s); l = ASSIGN.setdefault(g, [])
        for k in keys:
            if k not in l: l.append(k)
_missing = [g for g in _CHN if g not in ASSIGN and g not in [_gm.get(upd.norm(c["t"])) for c in NEW[_NN0:]]]
assert not _missing, ("chapter notes without an assignment", [(g, _ALL.get(g, "")[:70]) for g in _missing])
figrun.apply(2, NEW, UPD, K, ASSIGN)

FIGSCOPE = ["grabb 2", "janis 1", "janis 2", "janis 10", "michigan 1", "neligan V1-15", "review_prs 21", "prs_essentials 5"]
TBLSCOPE = list(FIGSCOPE)
FIGSKIP = {
 "janis3:10:10.1": "caption only: the PDF has three blank panels (split-thickness skin graft under NPWT on an ankle wound), nothing to place",
 "neligan5_1:V1-15:15.14": "photograph of a handheld wound-measurement camera (Aranz Silhouette), a product with no finding, sign or step",
 "neligan5_1:V1-15:15.15": "photograph of a laser speckle contrast perfusion imaging device, a product with no finding, sign or step",
 "neligan5_1:V1-15:15.15.200": "index entry is a fragment of the caption of Figure 15.15, not a separate figure",
 "neligan5_1:V1-15:15.16": "photograph of a violet-light fluorescence bacterial imaging device, a product with no finding, sign or step",
 "neligan5_1:V1-15:15.18": "flowchart of the research stages for developing a wound care product (in vitro, animal, clinical), no board content",
 "neligan5_1:V1-15:15.19": "wound healing research models (scratch assay, rodent chamber, porcine burn device, donor-site model), no board content",
}
FIGUSED = {}
TBLSKIP = {}
TBLUSED = {}
