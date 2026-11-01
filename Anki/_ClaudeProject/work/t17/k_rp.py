TR241 = _tbl("Review of PRS Table 24.1. Key features of genodermatoses.", ["Syndrome", "Inheritance", "Genetic Mutation", "Noncutaneous Features", "Cutaneous Features"], [
 ["Gardner syndrome (familial adenomatous polyposis)", "AD", "<i>APC</i>", "GI polyps and adenocarcinoma, osteomas, supernumerary or unerupted teeth", "Epidermoid cysts, lipomas, Gardner fibroma, desmoid tumor"],
 ["Gorlin syndrome (nevoid BCC syndrome)", "AD", "<i>PTCH</i>", "Odontogenic keratocysts, medulloblastoma, calcification of the falx, bifid ribs, ovarian fibromas, macrocephaly, frontal bossing, pectus deformity", "Palmar pits, BCCs"],
 ["Multiple endocrine neoplasia, type 1 (Wermer syndrome)", "AD", "<i>MEN1</i>", "Endocrine tumors including parathyroid, pituitary, adrenocortical, gastrinoma", "Multiple angiofibromas, collagenomas, lipomas"],
 ["Muir-Torre syndrome", "AD", "<i>MSH2</i> and <i>MLH1</i>", "Colorectal, breast, genitourinary cancers", "Keratoacanthomas, sebaceous adenoma, sebaceous epithelioma, sebaceous carcinoma"],
 ["Neurofibromatosis (von Recklinghausen disease)", "AD", "<i>Neurofibromin</i>", "Lisch nodules of the iris, optic nerve glioma, sphenoid dysplasia", "Café-au-lait macules, axillary freckling, numerous neurofibromas (often including plexiform neurofibroma)"],
 ["Porphyria cutanea tarda", "AD", "<i>Uroporphyrinogen decarboxylase</i>", "Liver function abnormalities", "Blisters, erosions, milia on the dorsal hands and photoexposed sites, hypertrichosis, hyperpigmentation, sclerodermoid plaques"],
 ["Tuberous sclerosis", "AD", "<i>Tuberin (TSC2)</i> and <i>hamartin (TSC1)</i>", "Retinal nodular hamartoma, cortical tuber, subependymal nodule, subependymal giant cell astrocytoma, epilepsy, mental retardation, cardiac rhabdomyoma, lymphangiomyomatosis, renal angiomyolipoma", "Adenoma sebaceum (angiofibromas), periungual fibromas, shagreen patch, hypopigmented ash leaf macules"]],
 "<i>AD</i>, autosomal dominant; <i>APC</i>, adenomatous polyposis coli; <i>AR</i>, autosomal recessive; <i>BCC</i>, basal cell carcinoma; <i>GI</i>, gastrointestinal; <i>MEN1</i>, multiple endocrine neoplasia 1; <i>MLH1</i>, human mutL homolog 1; <i>MSH2</i>, human mutS homolog 2; <i>PTCH</i>, patched.")
TR251 = _tbl("Review of PRS Table 25.1. Melanoma TNM classification.", ["Tumor (T) Classification", "Tumor Thickness (Breslow Depth)", "Mitotic Rate/ Ulceration Status"], [
 ["Tis", "In situ", "None"], ["T1", "≤1.0 mm or less", "a: Mitosis &lt; 1/mm<sup>2</sup>, no ulceration<br>b: Mitosis ≥ 1/mm<sup>2</sup>, or ulceration"],
 ["T2", "1.01–2.0 mm", "a: No ulceration<br>b: Ulceration"], ["T3", "2.01–4.0 mm", "a: No ulceration<br>b: Ulceration"], ["T4", "&gt;4.0 mm", "a: No ulceration<br>b: Ulceration"],
 ["<b>Nodal (N) Classification</b>", "<b>Number of Metastatic Nodes</b>", "<b>Nodal Metastatic Mass</b>"],
 ["N1", "1", "a: Micrometastasis<br>b: Macrometastasis"], ["N2", "2–3", "a: Micrometastasis<br>b: Macrometastasis<br>c: In-transit metastases/satellite lesions without metastatic nodes"],
 ["N3", "≥4", "Matted nodes, in-transit metastases/satellite lesions with metastatic nodes"],
 ["<b>Metastases (M) Classification</b>", "<b>Site of Metastases</b>", "<b>Serum LDH Level</b>"],
 ["M0", "None", "Normal"], ["M1a", "Skin, subcutaneous, distant lymph nodes", "Normal"], ["M1b", "Lung", "Normal"], ["M1c", "All other visceral sites, distant metastasis", "Normal, elevated"]],
 "<i>LDH</i>, lactase dehydrogenase.")
TR252 = _tbl("Review of PRS Table 25.2. Melanoma staging.", ["Stage", "T", "N", "M"], [
 ["0", "Tis", "N0", "M0"], ["IA", "T1a", "N0", "M0"], ["IB", "T1b or T2a", "N0", "M0"], ["IIA", "T2b or T3a", "N0", "M0"], ["IIB", "T3b or T4a", "N0", "M0"], ["IIC", "T4b", "N0", "M0"],
 ["IIIA", "T1a-T4a", "N1a or N2a", "M0"], ["IIIB", "T1b-T4b<br>T1a-T4a<br>T1a-T4a", "N1a or N2a<br>N1b or N2b<br>N2c", "M0<br>M0<br>M0"],
 ["IIIC", "T1b-T4b<br>T1b-T4b<br>Any T", "N1b or N2b<br>N2c<br>N3", "M0<br>M0<br>M0"], ["IV", "Any T", "Any N", "M1 (a, b, or c)"]])
TGR581 = _tbl("Green's Table 58.1. Lesions amenable to nonexcisional destruction.", ["Location", "", "Treatment"], [
 ["Epidermal", "Seborrheic keratosis", "Electrodesiccation with curettage, cryotherapy, or tangential shave"], ["", "Actinic keratosis", "Cryotherapy, electrodesiccation with curettage, topical treatment"],
 ["", "Verruca vulgaris", "Cryotherapy, duct tape, tangential shave followed by curettage"], ["", "Nevus-junctional, compound", "Tangential shave"],
 ["Dermal", "Milia", "Topical skin care including tretinoin, extraction after lancing each individual milium, cryotherapy, laser therapy"],
 ["", "Spider angioma", "Electrodessication, pulse-dye laser"], ["", "Pyogenic granuloma", "Curettage and electrodessication"]])
TGR582 = ("<b>Green's Table 58.2. Tumor, node, and metastatic staging.</b><br>" + _TB +
 "<tr><th colspan=\"3\">TUMOR CHARACTERISTICS</th></tr><tr><th>T Category</th><th>Thickness</th><th>Ulceration Status<sup>a</sup></th></tr>"
 "<tr><td>Tis (melanoma in situ)</td><td>Not applicable</td><td>Not applicable</td></tr>"
 "<tr><td>T1<br>T1a<br>T1b</td><td>≤1.0 mm<br>&lt;0.8 mm<br>&lt;0.8 mm<br>0.8–1.0 mm</td><td>Unknown or unspecified<br>Without ulceration<br>With ulceration<br>With or without ulceration</td></tr>"
 "<tr><td>T2<br>T2a<br>T2b</td><td>&gt;1.0–2.0 mm<br>&gt;1.0–2.0 mm<br>&gt;1.0–2.0 mm</td><td>Unknown or unspecified<br>Without ulceration<br>With ulceration</td></tr>"
 "<tr><td>T3<br>T3a<br>T3b</td><td>&gt;2.0–4.0 mm<br>&gt;2.0–4.0 mm<br>&gt;2.0–4.0 mm</td><td>Unknown or unspecified<br>Without ulceration<br>With ulceration</td></tr>"
 "<tr><td>T4<br>T4a<br>T4b</td><td>&gt;4.0 mm<br>&gt;4.0 mm<br>&gt;4.0 mm</td><td>Unknown or unspecified<br>Without ulceration<br>With ulceration</td></tr>"
 "<tr><th colspan=\"3\">REGIONAL LYMPH NODE CHARACTERISTICS</th></tr><tr><th>N Category</th><th>Number of Nodes</th><th>Clinically Detectable/Microsatellite Instability (MSI)</th></tr>"
 "<tr><td>N1</td><td>0–1 node</td><td>A: Clinically occult, no MSI<br>B: Clinically detected, no MSI<br>C: 0 Nodes, MSI present</td></tr>"
 "<tr><td>N2</td><td>1–3 nodes</td><td>A: 2–3 Nodes clinically occult, no MSI<br>B: 2–3 Nodes clinically detected, no MSI<br>C: 1 Node clinical or occult, MSI present</td></tr>"
 "<tr><td>N3</td><td>&gt;1 node</td><td>A: &gt;3 Nodes, all clinically occult, no MSI<br>B: &gt;3 Nodes, ≥1 clinically detected or matted, no MSI<br>C: &gt;1 Node clinical or occult, MSI present</td></tr>"
 "<tr><th colspan=\"3\">DISTANT METASTASIS CHARACTERISTICS</th></tr><tr><th>M Category</th><th>Site</th><th>Serum Lactate Dehydrogenase (LDH)</th></tr>"
 "<tr><td>M1a-d</td><td>Skin/subcutaneous/nodule (a); lung (b); other visceral (c); brain (d)</td><td>Not assessed</td></tr>"
 "<tr><td>M1a-d(0)</td><td>Skin/subcutaneous/nodule (a); lung (b); other visceral (c); brain (d)</td><td>Normal</td></tr>"
 "<tr><td>M1a-d(1)</td><td>Skin/subcutaneous/nodule (a); lung (b); other visceral (c); brain (d)</td><td>Elevated</td></tr></table>"
 "<br><sup>a</sup>The presence of ulceration on histopathology upstages the tumor to Tb compared with a nonulcerated melanoma (Ta).")
