_TJ16 = upd.tag("janis", 16); _TJ20 = upd.tag("janis", 20); _TJ23 = upd.tag("janis", 23); _TM13 = upd.tag("michigan", 13)
_TG58 = upd.tag("greens", 58); _TG3 = upd.tag("greens", 3); _TR24 = upd.tag("review", 24); _TR25 = upd.tag("review", 25); _TR16 = upd.tag("review", 16); _TPE = upd.tag("prs", 7)
GENTAG = "!!PSU::Generated.Figure::Skin"
K = {}
def _k(key, col, cap, file, w=450, tags=()):
    K[key] = (col, _fig(cap, file, w), file, list(tags))
def _t(key, col, html, ident, tags=()):
    K[key] = (col, html, ident, list(tags))
# Grabb ch17 figures already in the collection (referenced by name) and tables
_k("G171", "g", "Figure 17.1. Development of the skin at the fifth week, seventh week, and fourth month of fetal life and at birth.", "GrabbSmith9_ch17_fig17.1.png", 500)
_k("G172", "g", "Figure 17.2. Glabrous versus nonglabrous (hair-bearing) skin layers.", "GrabbSmith9_ch17_fig17.2.png", 500)
_k("G173", "g", "Figure 17.3. Seborrheic keratosis.", "GrabbSmith9_ch17_fig17.3.png")
_k("G174", "g", "Figure 17.4. Keratoacanthoma.", "GrabbSmith9_ch17_fig17.4.png")
_k("G175", "g", "Figure 17.5. Dermatofibrosarcoma protuberans on the abdomen.", "GrabbSmith9_ch17_fig17.5.png")
_k("G10113", "g", "Figure 101.13. A. Marjolin ulcer of the thumb. B. Harvested dorsoradial forearm flap to resurface the defect. C. Well-settled flap and graft at 6 months.", "GrabbSmith9_ch101_fig101.13.png", 500)
_t("GT171", "g", TG171, "Table 17.1."); _t("GT172", "g", TG172, "Table 17.2.")
# Janis
_k("J161", "j", "Figure 16.1. Layers of the skin with adnexal structures.", "Janis_ch016_fig16.1.png", 500, [_TJ16])
_k("J162", "j", "Figure 16.2. Collagen synthesis.", "Janis_ch016_fig16.2.png", 450, [_TJ16])
_k("J163", "j", "Figure 16.3. The vascular plexuses of the integument and cutaneous nerves.", "Janis_ch016_fig16.3.png", 500, [_TJ16])
_k("J164", "j", "Figure 16.4. Histology of aging skin.", "Janis_ch016_fig16.4.png", 500, [_TJ16])
_k("J201", "j", "Figure 20.1. Histologic types of basal cell carcinoma.", "Janis_ch020_fig20.1.png", 500, [_TJ20])
_k("J202", "j", "Figure 20.2. Levels of tumor invasion according to the Clark microstaging criteria.", "Janis_ch020_fig20.2.png", 400, [_TJ20])
for _n, _h in [("161", TJ161), ("162", TJ162), ("163", TJ163), ("164", TJ164), ("165", TJ165)]: _t("JT" + _n, "j", _h, "<b>Table " + _n[:2] + "." + _n[2] + ".", [_TJ16])
for _n, _h in [("201", TJ201), ("202", TJ202), ("203", TJ203), ("204", TJ204)]: _t("JT" + _n, "j", _h, "<b>Table " + _n[:2] + "." + _n[2] + ".", [_TJ20])
_t("JT231", "j", TJ231, "<b>Table 23.1.", [_TJ23])
# Michigan
for _n, _h in [("131", TM131), ("132", TM132), ("133", TM133), ("135", TM135), ("136", TM136), ("137", TM137)]: _t("MT" + _n, "m", _h, "Table 13-" + _n[2] + ".", [_TM13])
# Netter (already in the collection)
_k("NET", "n", "Netter Plate BP 1. Cross section of skin.", "Netter_plateBP1.png", 500)
# Neligan V1 ch29
_NC = {1: "The human embryo at 3–4 weeks.", 3: "The T factor of the TNM classification system, as described by the Union for International Cancer Control (UICC).",
 4: "The N and M factors of the TNM classification system, as described by the Union for International Cancer Control (UICC).", 5: "(A,B) The regional lymph nodes, as described by the Union for International Cancer Control (UICC).",
 6: "Epidermal nevus of the upper arm.", 7: "Seborrheic keratosis on the temporal region.", 8: "Keratoacanthoma on the nose.", 9: "Epidermoid cyst with a central pore.", 10: "Giant atheroma.",
 11: "An epidermoid cyst (A) and the removal of the cyst with a minimal incision (B,C).", 12: "(A) Dermoid cyst on the supraorbital region; (B) the excised cyst.", 13: "Nevus sebaceous on the scalp.",
 14: "Pilomatricoma on the upper eyelid.", 15: "Solitary trichilemmal cyst on the scalp (A) and after its excision (B).", 16: "Apocrine cystadenoma on the earlobe.", 17: "Chondroid syringoma on the lower eyelid.",
 18: "Steatocystoma multiplex on the trunk.", 19: "Lentigo simplex on the forearm.", 20: "Intradermal nevus on the lower eyelid.", 21: "Medium-type congenital pigment cell nevus on the back.", 22: "Animal-skin nevus.",
 23: "Spitz nevus on the cheek.", 24: "Solitary nevus spilus on the knee.", 25: "Nevus spilus on the thigh of patient with neurofibromatosis type 1.", 26: "Nevus of Ota.", 27: "Nevus of Ito.",
 28: "Typical mongolian spot on an Asian infant.", 29: "Atypical mongolian spot on the back.", 30: "Schwannoma on the popliteal region.", 31: "Mild neurofibroma on a patient with neurofibromatosis type 1.",
 32: "Severe neurofibroma on a patient with neurofibromatosis type 1.", 34: "Xanthoma on the upper eyelid.", 35: "An adult-onset juvenile xanthogranuloma on the elbow.", 36: "Touton giant cell in a juvenile xanthogranuloma.",
 37: "Acrochordon.", 38: "Fibroma pendulum.", 39: "Typical keloids on the anterior chest of an Asian patient.", 40: "Typical hypertrophic scars on the thigh of an Asian patient.", 41: "Lipoma on the nape (A) and the lesion after excision (B).",
 42: "Lipoma on the face.", 43: "Multiple lipomatosis (A) and the lesions after excision (B).", 44: "Multiple symmetric lipomatosis.", 45: "Exostosis on the frontal bone (A) and the excised specimen (B).", 46: "Accessory auricle.",
 47: "Pyogenic granuloma on the back.", 48: "Foreign-body granuloma caused by a nasal implant.", 49: "Foreign-body granuloma caused by the implantation of a large wood splinter (A) and view of the patient just after surgery (B).",
 50: "Portwine stain on the face of an infant.", 51: "Portwine stain on the face of an adult.", 52: "Strawberry hemangioma on the frontal head of an infant.", 53: "Strawberry hemangioma on the trunk.", 54: "Cavernous hemangioma on the lower lip.",
 55: "Congenital mild arteriovenous malformation on the forearm.", 56: "Mucous cyst of the oral mucosa.", 57: "Actinic keratosis on the cheek of an elderly patient.", 58: "Squamous cell carcinoma on the cheek of an elderly patient.",
 59: "Squamous cell carcinoma on the sole that has arisen from traumatic scars.", 60: "Advanced squamous cell carcinoma on the face that shows necrosis and infection.", 61: "Basal cell carcinoma on the scalp.",
 62: "Meibomian gland carcinoma on the upper eyelid.", 63: "Malignant trichilemmal cyst.", 64: "Mapping biopsy for extramammary Paget's disease.", 65: "Merkel cell carcinoma on the eyelid.", 67: "Malignant fibrous histiocytoma on the axilla.",
 68: "Liposarcoma on the thigh.", 69: "Leiomyosarcoma on the face.", 70: "Computed tomography of an osteosarcoma on the frontal bone.", 71: "Angiosarcoma on the axilla."}
for _n, _c in _NC.items():
    _k(f"N29_{_n}", "a", f"Neligan V1 Figure 29.{_n}. {_c}", f"Neligan_V1_chV1-29_fig29.{_n}.png", 500 if _n in (1, 3, 4, 5) else 350)
_t("TN291", "a", TN291, "Neligan V1 Table 29.1.")
# Neligan V1 ch30
_MC = {1: "(A) A superficial spreading melanoma showing asymmetry of pattern and color, multiple colors, and irregular brown dots under dermoscopy. (B) For the same lesion, round and dendritic atypical cells can be seen at the level of the dermo-epidermal junction under reflectance confocal microscopy.",
 2: "(A) Acral melanoma in situ on the glaborous skin of the lateral aspect of the left foot. (B) Parallel ridge pattern, asymmetrical structure and colors, diffuse pigmentation of various shades of brown color not respecting furrows or ridges can be seen on dermoscopy.",
 3: "Acral lentiginous melanoma in situ. (A) Irregular brown to black pigmented patch on the sole. (B) Dermoscopy shows a parallel ridge pattern with asymmetric distribution of pigment. (C) Histopathologic findings showing proliferation of scattered hyperchromatic melanocytes with lymphocytic infiltration in the papillary dermis.",
 4: "(A) A superficial spreading melanoma on the arm. (B,C) Under dermoscopy, the lesion shows classical signs of asymmetry of pattern, variegated colors and peripheral dots.",
 5: "(A,B) An amelanotic nodular melanoma of 2.3 mm Breslow thickness on the right upper back showing under dermoscopy structural asymmetry and regression with white areas, crystalline structures, and polymorphous vessels.",
 6: "A lentigo maligna melanoma on the nose with green ink markings showing extent of in situ changes extending beyond its clinical boundaries, as mapped with reflectance confocal microscopy.",
 7: "(A,B) A right forehead 0.6 mm Breslow thickness desmoplastic melanoma showing milky red areas and atypical linear and dotted vessels under dermoscopy. (C) Reflectance confocal microscopy is used to delineate the radial margins of an amelanotic melanoma on the right forehead.",
 8: "(A) Parallel ridge pattern typical of acral lentiginous melanoma. (B) Asymmetry of pattern and color with irregular black-grey and pink blotches, and some irregular black dots. (C) Irregular longitudinal melanonychia that is wider proximally than distally; concerning for subungual melanoma.",
 9: "Lymphatic drainage pathways as predicted by Sappey's lines.",
 10: "SPECT/CT hybrid imaging technology combines multiplanar gamma camera images with conventional CT imaging to reveal the precise anatomical location of the sentinel lymph nodes for a left forehead melanoma in the left parotid gland.",
 11: "(A) Sentinel node biopsy for a left temple melanoma. Preoperative lymphoscintgram mapped sentinel lymph nodes to left preauricular region and left neck level II. (B) Additional intraoperative mapping with intradermal patent blue injection allowed lymphatic pathways to be visualized. (C) Intraparotid blue and hot sentinel node identified. (D) Accessory nerve (green arrow) and internal jugular vein (blue arrow) visualized after removal of neck level II sentinel nodes.",
 12: "Left parotidectomy and neck dissection levels II–V for clinically detected metastatic melanoma showing dissection and preservation of the facial nerve and its pes anserinus (green arrow), divisions and branches, and accessory nerve (blue arrow).",
 13: "Lymphatic anatomy of the axilla shows three subgroups of axillary lymph nodes routinely removed in therapeutic axillary dissection, levels I (lateral), II (deep), and III (medial), in relation to the pectoralis minor muscle.",
 14: "Iliofemoral and iliac/obturator nodal basins.",
 15: "Anti-CTLA-4 and anti-PD-1 antibodies inhibit activation of co-receptors on T cells, resulting in T-cell activation that leads to destruction of melanoma cells.",
 16: "(A) The MAPK pathway in its inactivated state. (B) The MAPK pathway following activation by binding of a ligand to a cell surface tyrosine kinase receptor (TKR), e.g., stem cell factor to C-Kit. (C) An activating BRAFV600E mutation leading to constitutive activation of the MAPK pathway without a ligand binding to the TKR, resulting in proliferation and increased survival of the melanoma cells. (D) Dual-targeted therapy inhibition at both the BRAF and MEK levels of a BRAFV600E constitutively activated MAPK pathway."}
for _n, _c in _MC.items():
    _k(f"N30_{_n}", "a", f"Neligan V1 Figure 30.{_n}. {_c}", f"Neligan_V1_chV1-30_fig30.{_n}.png", 500)
for _n, _h in [("301", TN301), ("302", TN302), ("303", TN303), ("304", TN304), ("305", TN305), ("307", TN307), ("308", TN308), ("309", TN309)]: _t("TN" + _n, "a", _h, "Neligan V1 Table 30." + _n[2] + ".")
# Neligan V3 ch30 (congenital melanocytic nevi)
_VC = {1: "(A) This child with near-total body nevus shows marked variation in nevus thickness, color, and surface architecture. Multiple areas of thick, neural nevus are present. (B) A T1-weighted image on magnetic resonance imaging demonstrates several lesions typical of neurocutaneous melanosis.",
 2: "Nevi present with widely variable appearance and size. (A,B) Small and medium nevi may be flat with uniform color and border, or thick and verrucous. (C) They may present as large nevi with multiple small and medium satellite nevi, or (D) on the lower extremity they may become thick, cerebriform-like, and associated with severe pruritus and chronic breakdown.",
 3: "(A) This infant has a giant nevus and multiple satellite nevi. (B) The light area within the nevus was dermabraded in the neonatal period. (C) At 7 years of age, despite partial-thickness excision with a dermatome at 3 months of age, nevus cells are present throughout the back and even in the initially dermabraded area, despite its continued lighter appearance.",
 4: "A medium-sized nevus of the cheek is excised in three surgeries with the benefit of reducing the length of the final scar as well as avoiding potential distortion of the surrounding facial structures.",
 5: "An expanded full-thickness skin graft provides both good functional and aesthetic reconstruction on the dorsum of the foot and lower quarter to one-third of the leg.",
 6: "(A) This case, treated early in our giant nevus experience, had the unusual feature of fixation of the nevus to the deep tissues of the back and invasion of the underlying latissimus muscle, requiring a deeper-plane excision. (B) At 1 week post-excision, the non-meshed split-thickness skin graft was healing well. (C,D) A significant contour deformity is seen 22 years later, after excision of the remaining nevus only to fascial level.",
 7: "(A,B) This infant was born with a large nevus of nearly half the scalp and left lateral forehead. (C,D) Expanders were placed posterior to the nevus and beneath the normal forehead and adjacent scalp at 6 months of age.",
 8: "(A) This infant was born with a thick mamillated hairy nevus with deeply pigmented areas centrally and light pigmentation along the borders, which gradually darkened. (B) Three expanders are shown in place and, with hair trimmed, the full extent of the nevus is visible. (C) Nevus of the forehead, cheek, nose, and scalp is excised following well-planned expander placement.",
 9: "(A,B) This large nevus covers the greater part of the back and wraps around to the right half of the lower chest and abdomen. (C,D) At completion of the first expansion of the back, the flaps are transposed to cover most of the back.",
 10: "(A,B) This patient showed thick, deeply pigmented nevus over the occiput, neck, and upper back with multiple satellite nevi on the remaining trunk, extremities, and face. (C,D) The first expanders were placed in the occiput above the nevus and bilateral back/flanks below the nevus.",
 11: "(A,B) This infant was born with a large nevus of the lower half of the back, buttocks, perineum, and upper thigh. (C,D) Expanded transposition flaps create the length and flap orientation to allow (E,F) repeat expansion and coverage of the remaining buttocks, perineum, and perianal areas.",
 12: "(A,B) This child, with circumferential nevus of the arm, was treated with an expanded pedicle flap from the abdomen and flank.",
 13: "(A,B) This young teen presented with a large nevus of the anterolateral thigh. (C) The appearance after 13 weeks of expansion. (D,E) The greater part of the nevus is excised (leaving only a small strip of nevus at its posterior border) and the flap transposed.",
 14: "(A) The flexibility of the infant's leg is used to advantage for the excision of this circumferential nevus extending from the knee to just above the ankle. (B) The posterior thigh was expanded starting at 4 months of age."}
for _n, _c in _VC.items():
    _k(f"V3_{_n}", "a", f"Neligan V3 Figure 30.{_n}. {_c}", f"Neligan_V3_chV3-30_fig30.{_n}.png", 500)
_t("TNV301", "a", TNV301, "Neligan V3 Table 30.1.")
_k("NV2_2024", "a", "Neligan V2 Figure 20.24. Preoperative (B,D,F) and postoperative (C,E,G) photographs of a patient with rhinophyma treated by shaving the external skin, and delayed spreader and radix grafts.", "Neligan_V2_chV2-20_fig20.24.png", 500)
# Review of PRS
_k("R24_2", "a", "Review of PRS Figure 24.2. Actinic keratoses (AKs). (A) Multiple AKs on the face of an elderly woman with fair complexion, blue eyes, and moderate-to-severe photodamage; on the left forehead, the red nodule with slight scale-crust represents a well-differentiated squamous cell carcinoma. (B) Pink-colored, atrophic AK with minimal scale on the forehead. (C) Numerous hypertrophic AKs on the bald scalp. (D) Multiple large, hypertrophic AKs on the shin of an elderly woman; note the thick scale.", "ReviewPRS_ch024_fig24.2.png", 500, [_TR24])
_k("R24_4", "a", "Review of PRS Figure 24.4. Nevus sebaceous. A typical lesion on the scalp of a prepubertal male.", "ReviewPRS_ch024_fig24.4.png", 400, [_TR24])
_k("R24_5", "a", "Review of PRS Figure 24.5. Spitz nevus. Red, dome-shaped papule on the ear of a child.", "ReviewPRS_ch024_fig24.5.png", 350, [_TR24])
_k("R24_6", "a", "Review of PRS Figure 24.6. Nevus of Ota (oculodermal melanocytosis). Unilateral, bluish-gray discoloration of the face, which is either mottled or confluent. There is also involvement of the sclera.", "ReviewPRS_ch024_fig24.6.png", 350, [_TR24])
_k("R24_7", "a", "Review of PRS Figure 24.7. Dermal melanocytosis (Mongolian spots) in a child with type 1 neurofibromatosis. Surrounding each café-au-lait macule is an absence of the characteristic blue discoloration.", "ReviewPRS_ch024_fig24.7.png", 350, [_TR24])
_k("R24_8", "a", "Review of PRS Figure 24.8. Common blue nevus. (A) A well-circumscribed, blue, dome-shaped papule. (B) Histologically, heavily pigmented, spindle-shaped melanocytes as well as melanophages are within the dermis.", "ReviewPRS_ch024_fig24.8.png", 500, [_TR24])
_k("R24_9", "a", "Review of PRS Figure 24.9. Rosacea and rhinophyma. Chronic rosacea of the nose has caused irreversible hypertrophy (rhinophyma).", "ReviewPRS_ch024_fig24.9.png", 350, [_TR24])
_k("R24_12", "a", "Review of PRS Figure 24.12. Dermatofibroma.", "ReviewPRS_ch024_fig24.12.png", 350, [_TR24])
_k("R25_1", "a", "Review of PRS Figure 25.1. Melanoma with characteristic changes. (A) Asymmetry of lesion shape. (B) Border irregularity. (C) Color variegation. (D) Diameter &gt;6 mm.", "ReviewPRS_ch025_fig25.1.png", 500, [_TR25])
_k("R25_3", "a", "Review of PRS Figure 25.3. Clinical spectrum of nodular basal cell carcinoma (BCC). (A) Translucent papulonodule with prominent telangiectasia on the infraorbital cheek. (B) Classic presentation with a pearly, rolled border and central, hemorrhagic crust. (C) Dermoscopy of a pigmented BCC demonstrating arborizing telangiectasia and multiple, bluish-gray, ovoid globules. (D) Larger plaque with rolled borders and multiple telangiectasias.", "ReviewPRS_ch025_fig25.3.png", 500, [_TR25])
_k("R16_9", "a", "Review of PRS Figure 16.9. Glomus tumor. A benign tumor of the neuromyoarterial apparatus responsible for controlling skin circulation, presenting in a subungual location. (A) Glomus tumor in situ. (B) Glomus tumor excised. (C) Magnetic resonance imaging scan of glomus tumor in the distal phalanx.", "ReviewPRS_ch016_fig16.9.png", 400, [_TR16])
_t("RT241", "a", TR241, "Review of PRS Table 24.1.", [_TR24]); _t("RT251", "a", TR251, "Review of PRS Table 25.1.", [_TR25]); _t("RT252", "a", TR252, "Review of PRS Table 25.2.", [_TR25])
# PRS Essentials
_k("E1", "a", "PRS Essentials Figure 1. Keratoacanthoma demonstrating rapid growth over a 3-month period.", "PRSEssentials_ch007_fig1.png", 450, [_TPE])
_k("E2", "a", "PRS Essentials Figure 2. Pyogenic granuloma. These lesions occur most commonly on the face (above). (Below) This lesion on the left supraclavicular fossa shows evidence of recent bleeding (arrowhead).", "PRSEssentials_ch007_fig2.png", 300, [_TPE])
_k("E3", "a", "PRS Essentials Figure 3. (Above, left) Superficial basal cell carcinoma. (Above, right) Nodular basal cell carcinoma. (Below, left) Infiltrative basal cell carcinoma. (Below, right) Pigmented basal cell carcinoma.", "PRSEssentials_ch007_fig3.png", 450, [_TPE])
_k("E4", "a", "PRS Essentials Figure 4. ABCDE signs of melanoma. A 75-year-old man with a left cheek lesion presenting with asymmetry, borders irregularity, color variation, and diameter of 2.5 cm evolving over an 8-year period.", "PRSEssentials_ch007_fig4.png", 400, [_TPE])
# Green's ch58
_GC = {1: "Layers of skin to include adnexal structures and origin of benign and malignant skin tumors.", 2: "Cellular layers of the epidermis.", 3: "Topical application of 5-FU may be used to treat a variety of superficial epidermal lesions.",
 4: "A, Periungual verruca vulgaris on two fingers. B, The lesions have been curettaged after nail plate removal.", 5: "Diagrammatic representation of cryotherapy with cotton-tipped applicator dipped in liquid nitrogen.",
 6: "A and B, Diagrammatic illustration of shave biopsy. The lesion is plumped up first by local anesthetic infiltration and then by pinching the skin between index and thumb. Tangential excision of the lesion is thus facilitated. C and D, Clinical demonstration of shave biopsy.",
 7: "A, Different size punches (3 mm, 4 mm, 5 mm). B, Illustration shows how the cutting punch creates a cylinder of tissue that can then be lifted up and cut loose. C and D, The core of tissue can be lifted up by fine forceps or by piercing it with the tip of a hypodermic needle.",
 8: "Method of \"dog ear\" excision following elliptical excision of a lesion.",
 9: "A, Margin around a pigmented lentigo maligna lesion is marked out prior to infiltration of local anesthetic. B, Resulting soft tissue wound. C, If clear clinical margins are assured, a flap reconstruction may possibly be performed, showing the outline of a Limberg transposition flap. D to H, However, always select the simplest and most effective method of wound closure.",
 10: "A and B, Bowen carcinoma. It is difficult to define the tumor margins by clinical inspection. Mohs surgery is performed (C and D) and skin grafting done (E), with the long-term outcome shown (F and G).",
 11: "Characteristic appearance of seborrheic keratoses on dorsum of the hand.", 12: "A, Arm giant hairy nevus. B, Large tissue expanders have been placed in the lateral chest wall. C, Most of the lesion is able to be excised at the first stage, and a large wraparound chest wall pedicle flap is used for reconstruction (D).",
 13: "A and B, Child with multiple dysplastic nevi on trunk and upper and lower extremities, including plantar and palmar surfaces (acral nevi).",
 14: "A, Nail has become completely involved by dark pigmentation. B, Nail plate has been removed to reveal germinal matrix nail bed pigmentation. Biopsy showed cellular atypia but no invasive melanoma. C, Subungual melanoma showing Hutchinson sign with pigmentation encroaching on the proximal eponychium.",
 15: "A, Dark-colored dermatofibroma showing central \"umbilication.\" B, Finger dermatofibroma.", 16: "A, Patient who had prior fingertip traumatic amputation now presents with an apical finger mass. B, Radiograph shows pressure indentation of the distal phalanx. C, Fingertip inclusion cyst is excised. D and E, Palmar finger inclusion cyst.",
 17: "A, Small, slightly tender and erythematous lesion over dorsum of proximal phalanx of little finger. B, Characteristic calcification of pilomatricoma is seen histologically. C, Patient with neurofibromatosis. D and E, The patient has a simple tender digital neurofibroma, which is excised.",
 18: "A, Characteristic appearance of \"kissing\" lesions of infantile digital fibromas. B and C, Treated by wide excision and flap or full-thickness skin graft wound coverage. D, Pathognomonic histology shows intracytoplasmic eosinophilic inclusion bodies.",
 19: "A and B, Pyogenic granulomas are common on the fingers. They have friable surfaces that bleed on contact. C and D, Silver nitrate sticks may be used to treat smaller lesions.", 20: "A and B, Examples of cutaneous horns on the hand and finger.",
 21: "Extremity porokeratosis of Mibelli.", 22: "A and B, Keratoacanthoma at dorsal base of thumb. It shows the characteristic central keratinous plug.", 23: "Scaly lesion of actinic keratosis.", 24: "Palmar Bowen carcinoma.",
 25: "Squamous cell carcinoma in situ of the nail bed. Surgical margins are defined (A); the excision is performed, removing the nail bed (B); and reconstruction is performed with a full-thickness skin graft (C).",
 26: "A to C, Periungual Bowen lesion treated by ablation of nail bed and perionychial tissues in full-thickness down to periosteum and full-thickness skin grafting of the wound.", 27: "A and B, Characteristic facial appearance of patient with Gorlin syndrome.",
 28: "A and B, Patient with xeroderma pigmentosum has developed melanoma.", 29: "Clinical different BCC subtypes: A, pigmented; B, superficial ulcerative; C, adenoid cystic; D, superficial spreading; E, sclerosing (morpheaform).",
 30: "A to D, Superficial spreading BCC of forearm is excised and then treated with fasciocutaneous bilobed transposition flap and good final healed outcome following frozen section confirmation of clear margins intraoperatively.",
 31: "A, Excision of a large but well-defined BCC on the little fingers. B, Diagram sent to pathologist to help orient the excised specimen. C, Excised specimen placed on diagram of hand and marking sutures placed (one, two, and three sutures) for further descriptive orientation. D, Excised wound.",
 32: "A to D, Open wound initially treated with moist dressings. Bilobed flaps may be very useful on the upper extremity since they may be transposed across the web space and also take tissue from areas of tissue laxity (that are easily closed) to areas where there is less tissue laxity.",
 33: "A and B, Renal transplant patient has multiple upper extremity SCCs.", 34: "A, Digital SCC is deeply adherent and measured. B, Excised lesion orientated in situ and marking sutures placed. C, Excised specimen showing marking orientating sutures. D, Resulting wound with exposed digital nerve.",
 35: "Invasive squamous cell carcinoma of the thumb. The lesion is outlined with margins marked (A). The oncologic resection is performed, and a first dorsal metacarpal artery (FDMA) flap is designed to cover the defect (B).",
 36: "A and B, SCC invasive into bone and joint is best treated by digital ray amputation.", 37: "Periungual SCC.", 38: "Superficial spreading melanoma showing irregular borders and variable pigmentation.", 39: "Different melanoma subtypes: A, superficial spreading; B, lentigo maligna; C, nodular.",
 40: "A, Patient with upper extremity melanoma and palpable axillary lymph node. B, Melanoma pigmentation is seen macroscopically in the involved node. C, Axillary dissection clearing all the way to the apical nodes. D, Glandular axillary tissue removed as a single specimen.",
 41: "A and B, Sentinel lymph node mapping may be performed and facilitated by both intralesional injection of a vital dye and radiocolloid. C, A sterile probe detects that node with the highest radioactivity count. D, The sentinel node also takes up the vital dye stain.",
 42: "A to C, Merkel cell tumor treated by finger ray amputation, wound closure by dorsal hand transposition flap, and also axillary node dissection.", 43: "A and B, Cutaneous lesions of Kaposi sarcoma in an HIV patient.",
 44: "A and B, Dermatofibrosarcoma protuberans of shoulder. C, MRI scan shows lesion confined to skin and subcutaneous tissue. D, Wide lesion excision is followed by split-thickness skin grafting.",
 45: "Patient presents with multiple tender fingertip lesions. These were excised and examined histologically and proved to be metastatic renal cell tumors in a patient previously undiagnosed for renal carcinoma."}
for _n, _c in _GC.items():
    _k(f"GR_{_n}", "a", f"Green's Figure 58.{_n}. {_c}", f"Greens_ch058_fig58.{_n}.png", 500 if _n in (1, 9, 10, 31) else 400, [_TG58])
_k("GR3_10", "a", "Green's Figure 3.10. Pyoderma gangrenosum is a mimicker of hand infections, but it is important to identify this condition because its treatment is nonsurgical. A, The ulcer is a centrifugally creeping one surrounded by a rough, serpentine, undermining black-blue rim. B, With oral cortisone, skin returns to normal because the deep layers of dermis are still intact.", "Greens_ch003_fig3.10.png", 400, [_TG3])
_t("GRT1", "a", TGR581, "Green's Table 58.1.", [_TG58]); _t("GRT2", "a", TGR582, "Green's Table 58.2.", [_TG58])
# Operative Techniques
_k("O1", "a", "Operative Techniques Fig 1. A. Basal cell carcinoma on the dorsum of the hand. Note the raised pearly borders. B. Squamous cell carcinoma of the dorsum of the hand with ulceration. C. Squamous cell carcinoma with nail involvement. D. Subungual melanoma with a Hutchinson sign, extension of pigment from the nail bed to the proximal nail fold.", "OpTech_chP6-76_fig1.png", 500)
_k("O2", "a", "Operative Techniques Fig 2. SCC excision requiring a local flap for closure. A. Preoperative markings for a rhomboid flap for reconstruction. B. Closure after advancement of the flap.", "OpTech_chP6-76_fig2.png", 450)
_k("O3", "a", "Operative Techniques Fig 3. Wide local excision of a SCC. A. The inner circle represents the boundaries of the lesion and the outer circle is the excision of a margin of normal tissue. B. The specimen is marked with sutures for pathologic orientation. C. Closure of dorsal hand defect with a split-thickness skin graft.", "OpTech_chP6-76_fig3.png", 450)
_k("OT1", "a", "Operative Techniques Tech Fig 1. Mohs micrographic surgery. A. Gross tumor with a thin margin is excised. B. The sample is divided and mapped with color to help pinpoint any areas of residual tumor with frozen section analysis. C. Microscopic evaluation reveals that there is residual tumor in segment 4. D–F. The process is repeated, focusing on re-excision of the involved quadrant until all clear margins are obtained.", "OpTech_chP6-76_figT1.png", 450)
_k("OT42", "a", "Operative Techniques Tech Fig 4. A. Medically refractory hidradenitis suppurative in the left axilla prior to excision. B. The area to be excised is marked along with a lateral intercostal perforator-based keystone perforator island flap.", "OpTech_chP7-42_figT4.png", 500)
# generated diagrams
_k("GEN_PF", "a", "Diagram (generated from ASPS in-service rationale). Purpura fulminans: cause, presentation and management.", "Gen_ch017_purpura_fulminans.png", 450, [GENTAG])
_k("GEN_ASA", "a", "Diagram (generated from ASPS in-service rationale). Withholding versus continuing aspirin before dermatologic surgery.", "Gen_ch017_aspirin_dermatologic_surgery.png", 450, [GENTAG])
_k("GEN_CH", "a", "Diagram (generated from Grabb Ch. 17). Cherry angiomas: appearance, location, signs and therapy.", "Gen_ch017_cherry_angioma.png", 450, [GENTAG])
_k("GEN_ADX", "a", "Diagram (generated from ASPS in-service rationale). Cylindroma, spiradenoma and trichoepithelioma, and Brooke-Spiegler syndrome.", "Gen_ch017_adnexal_tumors.png", 500, [GENTAG])
_k("GEN_CL", "a", "Diagram (generated from ASPS in-service rationale). Cutis laxa: defect, healing and hernia risk.", "Gen_ch017_cutis_laxa.png", 450, [GENTAG])
