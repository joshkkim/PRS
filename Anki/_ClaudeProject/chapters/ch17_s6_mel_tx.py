# -*- coding: utf-8 -*-
"""Grabb ch17 — Section 6: melanoma staging, biopsy, and treatment."""
from ch17_assets import *

G17 = "[Grabb Ch. 17]"
J20 = "[Janis Ch. 20]"
M13 = "[Michigan Ch. 13]"

# ---------- STAGING ----------
card("Melanoma is diagnosed through {{c1::histopathology}}; treatment decisions are based on histological classification and risk calculation.",
     grabb="Melanoma is diagnosed through histopathology. Treatment decisions are based on histological classification and risk calculation. " + G17,
     tags=(GR,))

card("The AJCC melanoma classification is based on tumor {{c1::thickness}} and {{c1::ulceration}} (T stage), lymph node involvement (N stage), and metastasis (M stage).",
     grabb="The AJCC classification on melanoma is based on tumor thickness and ulceration (T stage), lymph node involvement (N stage), and metastasis (M stage). " + G17,
     janis=JT203,
     tags=(GR, JA20, MI13, RV25))

card("The most critical criterion for melanoma prognosis and treatment decisions is tumor {{c1::thickness}}.",
     grabb="The most critical criterion for assessing prognosis and future treatments, such as margins and SLNB, is tumor thickness. " + G17,
     janis="Tumor thickness (Breslow thickness) replaces level of invasion (Clark's level) as the most important prognostic variable of primary tumor invasion that best predicts survival. " + J20,
     tags=(GR, JA20, MI13, RV25, BR("Melanoma")))

card("After thickness, {{c1::ulceration}} is the most important prognostic marker in melanoma.",
     grabb="Ulceration is also important, as it is a marker for poor prognosis. " + G17,
     janis="Ulceration of the primary tumor (microscopic histopathologic ulceration) upstages the disease to the next highest T substage. " + J20,
     extra="Ulceration upstages the disease to the next highest T substage.",
     tags=(GR, JA20, MI13, RV25, BR("Melanoma")))

card("The AJCC updated melanoma classification to the {{c1::eighth}} edition in {{c2::2017}}.",
     grabb="The AJCC updated their melanoma classification to the eighth edition in 2017. " + G17,
     tags=(GR,))

card("In AJCC 8th edition melanoma staging, {{c1::mitotic counts}} are no longer used for staging.",
     grabb="In this new version, mitotic counts are no longer used for staging. " + G17,
     extra="In-service: mitotic rate is no longer a factor in determining T stage, whereas ulceration is. Clark level and lesion diameter are not independent predictors of outcome.",
     tags=(GR, BR("Melanoma")))

card("In AJCC 8th edition, melanoma tumor depth is rounded to tenths of a millimeter ({{c1::0.1 mm}}) instead of hundredths.",
     grabb="Tumor depth is now rounded to tenths of millimeters (0.1 mm) instead of a hundredth of millimeter (0.01 mm). This increases the practicality of measurement. " + G17,
     tags=(GR, BR("Melanoma")))

card("{{c1::Breslow thickness}} is a measurement of tumor thickness in millimeters, whereas {{c2::Clark level}} is determined by histologic invasion through skin layers.",
     janis="Breslow thickness: Measurement of tumor thickness in millimeters. Clark's level: Level determined by histologic invasion through skin layers. " + J20,
     mich=MT133C + "<br>Breslow thickness is reported in millimeters; thus, it is more accurate and reproducible than Clark level and is a better prognostic indicator. " + M13,
     tags=(JA20, MI13, BR("Melanoma")))

card("Clark level {{c1::II}} corresponds to invasion of the papillary dermis, with an 88% 5-year survival in Michigan.",
     mich=MT133C + "<br>Clark level is based on invasion through the histologic layers of the skin; more subjective. " + M13,
     tags=(MI13,))

card("Clark level {{c1::IV}} corresponds to invasion of the {{c2::reticular}} dermis, and level V to subcutaneous invasion.",
     mich=MT133C + "<br>Clark level is based on invasion through the histologic layers of the skin. " + M13,
     tags=(MI13,))

card("Michigan gives melanoma 5-year survival as {{c1::89%}} for Breslow depth &lt;0.76 mm and {{c2::25%}} for depth &gt;3.99 mm.",
     mich=MT133B + "<br>Breslow thickness is reported in millimeters. " + M13,
     tags=(MI13,))

card("In AJCC melanoma T classification, {{c1::T1}} is &lt;1.0 mm, {{c2::T2}} is 1.01-2.0 mm, T3 is 2.01-4.0 mm, and T4 is &gt;4.0 mm.",
     janis=JT203,
     extra="a: without ulceration; b: with ulceration.",
     tags=(JA20, RV25, BR("Melanoma")))

card("In AJCC 2010 melanoma staging, N1 is {{c1::one}} node, N2 is {{c2::two to three}} nodes, and N3 is {{c3::four or more}} nodes or matted nodes.",
     janis="NX Cannot be assessed. N1 One node. N2 Two to three nodes. N3 Four or more nodes, matted, or in transit satellites with metastatic nodes. " + J20,
     extra="N subcategories: a, micrometastasis (after sentinel lymph node biopsy); b, macrometastasis (clinically positive nodes); c, in-transit satellites without nodes (N2 only).",
     tags=(JA20,))

card("In AJCC melanoma staging, {{c1::M1a}} is skin, subcutaneous, or distant nodal metastasis, {{c2::M1b}} is lung, and {{c3::M1c}} is other viscera.",
     janis="M1a Metastases to skin, subcutaneous, distant nodes. M1b Metastases to lung. M1c Metastases to other viscera or any distant site combined with elevated serum LDH. " + J20,
     tags=(JA20, RV25, BR("Melanoma")))

card("The three melanoma distant-metastasis prognostic subgroups are skin and soft tissue ({{c1::best}}), lung ({{c2::intermediate}}), and other viscera such as liver and brain ({{c3::worst}}).",
     extra="Three subgroups of distant metastases are distinguished based on prognosis: skin/soft-tissue metastases (best prognosis), lung (intermediate), and liver (worst prognosis). Elevated lactate dehydrogenase in either of the first subgroups up-stages to the last subgroup. [Review of PRS Ch. 25]",
     janis="Subcategorization of stage IV metastatic disease is based on anatomic site of the metastasis and elevated serum lactate dehydrogenase (LDH). " + J20,
     tags=(RV25, JA20, BR("Melanoma")))

card("Elevated {{c1::lactate dehydrogenase}} upstages melanoma skin or lung metastases to the worst-prognosis subgroup.",
     extra="Elevated lactate dehydrogenase in either of the first subgroups up-stages to the last subgroup. [Review of PRS Ch. 25]",
     tags=(RV25, JA20, BR("Melanoma")))

card("In the AJCC 2010 melanoma staging, the {{c1::number}} of metastatic lymph nodes replaces the {{c2::size}} of lymph nodes in the N stage.",
     janis="Number of metastatic lymph nodes replaces the size of lymph nodes in the N stage. " + J20,
     tags=(JA20,))

card("Michigan states {{c1::lymph node involvement}} or in-transit metastases are more significant than any other prognostic factor in melanoma.",
     mich="Lymph node involvement or in-transit metastases are more significant than any other prognostic factors. " + M13,
     tags=(MI13, BR("Melanoma")))

card("Michigan reports {{c1::trunk}} melanoma lesions generally carry a worse prognosis than those on the extremities.",
     mich="Anatomic location: trunk lesions generally carry worse prognosis than those on the extremities. Sex: for a given melanoma, women generally have a better prognosis. " + M13,
     tags=(MI13,))

# ---------- BIOPSY ----------
card("For melanoma, {{c1::incisional}} or {{c1::excisional}} biopsies are performed; {{c2::shave}} biopsies are avoided as they may obscure thickness.",
     grabb="When performing a biopsy, incisional or excisional biopsies are performed. Shave biopsies are avoided as it may obscure the thickness of the melanoma. " + G17,
     mich="Avoid shave biopsies, since they forfeit the ability to stage the lesion based on thickness. " + M13,
     tags=(GR, JA20, MI13, RV25, BR("Melanoma")))

card("For melanoma, {{c1::standard}} staining should be used over frozen because it preserves cell architecture, morphology, and pigment.",
     grabb="Standard staining should be used over frozen, as standard staining preserves the architecture and morphology of cells and the pigment of the cells. " + G17,
     tags=(GR, BR("Melanoma")))

card("Michigan recommends excisional biopsy for melanoma lesions {{c1::&lt;1.5 cm}} in diameter with {{c2::1- to 2-mm}} margins.",
     mich="Excisional biopsy is preferred for lesions &lt;1.5 cm in diameter. If possible, excise lesion with 1- to 2-mm margins. " + M13,
     janis="Excisional biopsy with 1-3 mm margins is recommended. " + J20,
     tags=(MI13, JA20, RV25))

card("Incisional biopsy of melanoma does {{c1::not}} increase risk of metastasis or affect patient survival.",
     mich="Incisional biopsy does not increase risk of metastasis or affect patient survival. " + M13,
     tags=(MI13, BR("Melanoma")))

card("Do not {{c1::cauterize}} or freeze a melanoma specimen, as tissue destruction makes it impossible to evaluate thickness and margins.",
     mich="Do not cauterize or freeze the specimen: tissue destruction makes it impossible to evaluate thickness and margins. " + M13,
     janis="TIP: Avoid cauterizing because margins may be distorted. " + J20,
     tags=(MI13, JA20, BR("Melanoma")))

card("Melanoma biopsy incisions on the extremity should be oriented {{c1::longitudinally}}.",
     janis="Obtain incisional biopsy for low-suspicion lesion or in cosmetically sensitive regions. Orient incision longitudinally in extremities. " + J20,
     mich="Extremity biopsies should use longitudinal incisions. Biopsy incisions should result in scars parallel to lymphatic drainage. " + M13,
     tags=(JA20, MI13, BR("Melanoma")))

card("Wide local excision for tissue diagnosis can {{c1::decrease the efficacy of future lymphatic mapping}} by disrupting local lymphatics.",
     mich="Wide local excision for tissue diagnosis can decrease the efficacy of future lymphatic mapping because of disruption of local lymphatics. " + M13,
     tags=(MI13, BR("Melanoma")))

card("Janis states a {{c1::5-7 mm}} punch biopsy is adequate for melanoma but may miss the thickest portion of the tumor.",
     janis="5-7 mm punch biopsy is adequate but may miss thickest portion of tumor. " + J20,
     tags=(JA20,))

card("Full-thickness biopsy is {{c1::not}} required in subungual melanoma because it offers no prognostic information, per Janis.",
     janis="Full-thickness biopsy is not required in subungual melanoma because it offers no prognostic information. " + J20,
     extra="[JANIS: full-thickness biopsy not required in subungual melanoma; the in-service rationale states a full-thickness biopsy of the pigmented area should be performed if there is concern for subungual melanoma.]",
     tags=(JA20, NR("Melanoma")))

# ---------- IMAGING ----------
card("Additional examination and {{c1::sonography}} of the lymph node basin should be performed in melanoma to exclude lymphogenic metastatic spread.",
     grabb="Additional examination and sonography of the lymph node basin should be performed to exclude lymphogenic metastatic spread. " + G17,
     tags=(GR,))

card("In melanoma with evidence of metastatic disease or high risk ({{c1::&gt;4 mm}} invasion), CT or MRI should be obtained to assess for distant spread.",
     grabb="In cases where there is evidence of metastatic or high risk (&gt;4 mm invasion), computed tomography or magnetic resonance imaging should be obtained to assess for distant spread. " + G17,
     tags=(GR,))

card("For melanoma stages {{c1::I and II}}, CT, PET/CT, and MRI are generally not recommended unless evaluating specific symptoms.",
     janis="Stages I and II: CT scan, PET/CT, and MRI generally not recommended unless evaluating specific symptoms; ultrasound with equivocal region nodal examination. " + J20,
     tags=(JA20,))

card("For melanoma stage {{c1::III}}, baseline imaging may include CT of chest and abdomen/pelvis and CT or MRI of the brain.",
     janis="Stage III: Can consider baseline imaging, including CT of chest, abdomen/pelvis, CT/MRI of brain with or without PET/CT. CT of pelvis in patients with inguinofemoral lymphadenopathy. " + J20,
     tags=(JA20,))

# ---------- SURGICAL MARGINS ----------
card("Grabb recommends {{c1::0.5-cm}} margins for melanoma in situ.",
     grabb=GT_MEL + "<br>For melanoma in situ, 0.5-cm margins are recommended. " + G17,
     mich=MT135,
     tags=(GR, JA20, MI13, RV25, PE7, BR("Melanoma")))

card("Grabb recommends {{c1::1- to 2-cm}} margins for melanoma tumors up to 2 mm thick.",
     grabb=GT_MEL + "<br>For tumors up to 2 mm, 1- to 2-cm margins are recommended. " + G17,
     mich=MT135,
     tags=(GR, MI13, RV25, PE7))

card("Grabb recommends a {{c1::2-cm}} margin for melanoma tumors thicker than 2 mm.",
     grabb=GT_MEL + "<br>Tumors thicker than 2 mm require a 2-cm margin. " + G17,
     mich=MT135,
     tags=(GR, JA20, MI13, RV25, PE7))

card("Janis gives melanoma wide local excision margins as {{c1::1 cm}} for lesions &le;1 mm and {{c2::2 cm}} for lesions 2-4 mm.",
     janis="In situ: 0.5-1 cm margin. &le;1 mm: 1 cm margin. 1-2 mm: 1-2 cm margin. 2-4 mm: 2 cm margin. &gt;4 mm: 2 cm margin. " + J20,
     mich=MT135,
     extra="[JANIS and GRABB: 2 cm for &gt;4 mm; MICHIGAN: 2-3 cm for &gt;4 mm (controversial) &mdash; use Grabb for boards.]",
     tags=(JA20, MI13, NR("Melanoma")))

card("While wider melanoma margins may decrease local recurrence, there is little evidence they improve {{c1::overall survival}}.",
     grabb="While wider margins may decrease the risk of local recurrence, there is little evidence that they improve overall survival. Therefore, more narrow margins may be appropriate in certain cases. " + G17,
     tags=(GR, BR("Melanoma")))

card("Narrower melanoma margins may be appropriate on the {{c1::face}} or other cosmetically sensitive areas, or where wide margins would cause {{c2::functional impairment}}.",
     grabb="More narrow margins may be appropriate in certain cases, such as melanoma on the face or other cosmetically sensitive areas, or when wide margins would lead to functional impairment. " + G17,
     tags=(GR,))

card("Management of primary melanoma is wide local excision through the skin into the {{c1::subcutaneous}} layer.",
     grabb="Management of a primary disease is consistent of wide local excision through the skin into the subcutaneous layer. " + G17,
     janis="Depth of resection should not include fascial layer because this increases risk of metastatic disease without improving long-term survival. " + J20,
     tags=(GR, JA20))

card("In melanoma excision, the depth of resection should {{c1::not}} include the fascial layer, as this increases metastatic risk without improving long-term survival.",
     janis="Depth of resection should not include fascial layer because this increases risk of metastatic disease without improving long-term survival. " + J20,
     tags=(JA20, BR("Melanoma")))

card("For subungual melanoma, amputation is recommended proximal to the {{c1::distal interphalangeal}} joint, or the {{c2::interphalangeal}} joint of the thumb.",
     janis="For subungual melanoma, amputation is recommended proximal to distal interphalangeal joint (or IP joint of thumb). " + J20,
     mich="Subungual melanoma requires amputation proximal to the DIPJ for fingers and proximal to IP joint for the thumb. " + M13,
     extra="Melanoma in situ of the nail bed may be treated with wide local excision and grafting rather than amputation.",
     tags=(JA20, MI13, RV25, BR("Melanoma")))

card("If a melanoma patient is not a surgical candidate, topical {{c1::imiquimod}} or radiotherapy can be used for in situ disease or lentigo maligna.",
     janis="If not a surgical candidate, topical imiquimod or RT can be used for in situ disease or lentigo maligna. " + J20,
     extra="Imiquimod acts on toll-like receptor 7; clearance 50%-93% and recurrence 24.5% for lentigo maligna.",
     tags=(JA20, BR("Melanoma")))

# ---------- SENTINEL NODE ----------
card("Sentinel lymph node biopsy for melanoma is recommended for primary tumors greater than {{c1::1.0 mm}} in thickness.",
     grabb="SLNB to detect metastasis is recommended for primary melanomas greater &gt;1.0 mm in thickness. " + G17,
     janis="Indications: Stage IB melanoma or stage II; 0.76-1 mm thick with ulceration or mitotic rate of &ge;1 per mm2, or more than 1.0 mm thick. " + J20,
     tags=(GR, JA20, MI13, RV25, PE7, BR("Melanoma")))

card("Sentinel lymph node biopsy may be considered in melanoma {{c1::&lt;1.0 mm}} if additional factors such as young age or {{c2::ulceration}} are present.",
     grabb="SLNB may be considered in patients with melanoma &lt;1.0 mm if additional factors, such as young age or ulceration, are found together. " + G17,
     tags=(GR, JA20, RV25))

card("Sentinel lymph node biopsy is a {{c1::staging}} procedure, not a therapeutic treatment.",
     janis="Sentinel lymph node biopsy (SLNB): Staging procedure, not a therapeutic treatment. Low false-negative rate and complication rate. Performed in conjunction with WLE for primary tumor. " + J20,
     tags=(JA20, BR("Melanoma")))

card("Janis reports skip metastasis in sentinel lymph node biopsy for melanoma occurs in {{c1::0-2%}}.",
     janis="Skip metastasis reported in 0-2%. " + J20,
     tags=(JA20,))

card("In the sentinel node theory, the sentinel node is the {{c1::first}} lymph node seeded by tumor cells, so its excision alone determines nodal status.",
     mich="In the sentinel node theory, a sentinel node will be the first lymph node seeded by tumor cells, and therefore, excision of sentinel node(s) alone is adequate to determine nodal status. " + M13,
     tags=(MI13,))

card("Michigan reports sentinel nodes can be detected in {{c1::&gt;90% to 95%}} of melanoma patients.",
     mich="The morbidity of SLNB is considerably less than ELND. Sentinel node(s) can be detected in &gt;90% to 95% of patients. SLNB is now widely considered the standard of care. " + M13,
     tags=(MI13,))

card("Preoperative melanoma nuclear imaging uses radiolabeled colloid {{c1::technetium-99}} injected {{c2::intradermally}} at the primary tumor.",
     mich="Preoperative nuclear imaging is performed with radiolabeled colloid solution (technetium-99) injected intradermally at the primary tumor. Lymphoscintigraphic imaging localizes the sentinel node basin(s). " + M13,
     janis="Sentinel lymph node dissection maps the first node in basin by injection of radiolabeled technetium colloid and local lymphoscintigraphy with blue lymphangiography dye. " + J20,
     tags=(MI13, JA20, BR("Melanoma")))

card("In sentinel node biopsy, {{c1::lymphazurin}} or {{c1::methylene blue}} dye is injected intradermally at the periphery of the primary tumor before excision.",
     mich="In the operating room, a lymphangiography dye (lymphazurin or methylene blue) can be injected intradermally at the periphery of the primary tumor site prior to excision of the primary tumor. " + M13,
     extra="Mark edges of the lesion before injection to avoid obscuring them with the dye.<br>Dye injection may briefly interfere with pulse-oximeter readings &mdash; alert the anesthesiologist.<br>Risk of allergy or anaphylaxis with dye injection.",
     tags=(MI13, BR("Melanoma")))

card("Blue dye injection during sentinel node biopsy may briefly interfere with {{c1::pulse-oximeter}} readings and carries a risk of {{c2::anaphylaxis}}.",
     mich="Dye injection may briefly interfere with pulse-oximeter readings; alert anesthesiologist at the time of injection. Caution: risk of allergy or anaphylaxis with dye injection. " + M13,
     tags=(MI13, BR("Melanoma")))

card("Sentinel node histologic analysis requires {{c1::permanent}} sections, because frozen sections cannot reliably differentiate normal from neoplastic melanocytes.",
     mich="Histologic analysis of sentinel node with immunohistochemical staining identifies micrometastases. Permanent sections are required; frozen sections cannot reliably differentiate normal from neoplastic melanocytes. " + M13,
     tags=(MI13, BR("Melanoma")))

card("After excising the melanoma primary, {{c1::drapes, instruments, gowns, and gloves are changed}} before exploring the regional nodal basin.",
     mich="Following excision of the primary tumor, drapes, instruments, gowns, and gloves are changed and regional lymph node basin(s) identified by lymphoscintigraphy are explored. All radioactive and/or blue nodes are excised. " + M13,
     tags=(MI13, BR("Melanoma")))

card("{{c1::Complete}} dissection of the lymphatic node basin is considered after detection of melanoma metastasis.",
     grabb="Complete dissection of the lymphatic node basin is considered after the detection of metastasis. " + G17,
     extra="Completion lymph node dissection is currently indicated for a positive sentinel node or a clinically palpable node. [PRS Essentials Ch. 7]",
     tags=(GR, JA20, PE7))

card("There is {{c1::no}} role for elective lymph node dissection in melanoma if sentinel lymph node biopsy is negative or disease is nonpalpable.",
     janis="No role for elective lymph node dissection if SLNB is negative or disease is nonpalpable. " + J20,
     tags=(JA20, BR("Melanoma")))

card("Therapeutic lymph node dissection is the only potential {{c1::cure}} for metastatic nodal melanoma, but prognosis is poor with clinically palpable nodes.",
     janis="Therapeutic lymph node dissection (LND): Performed for positive SLNB patients or clinically palpable disease (MSLT1). Only potential cure for metastatic nodal disease. Poor prognosis for patients with clinically palpable nodes. " + J20,
     tags=(JA20,))

card("Patients with inguinal lymphadenopathy are candidates for pelvic lymph node dissection if {{c1::&gt;3}} superficial nodes are involved or if {{c2::Cloquet}} node is positive.",
     janis="Patients with inguinal lymphadenopathy are candidates for pelvic LND if &gt;3 superficial lymph nodes are involved, when superficial lymph nodes are clinically positive, or when Cloquet's node is positive. " + J20,
     tags=(JA20, BR("Melanoma")))

# ---------- ADJUVANT / SYSTEMIC ----------
card("Adjuvant therapy may be considered for melanoma stages {{c1::2B, 2C, 3, and resectable 4}} to prevent relapse and improve survival.",
     grabb="Adjuvant therapy may be considered for patients with Stage 2b, Stage 2C, Stage 3, and resectable Stage 4 melanoma to prevent disease relapse, metastasis, and improve survival. " + G17,
     tags=(GR,))

card("Melanoma adjuvant options include {{c1::immune checkpoint inhibitors}} or {{c1::targeted therapy}}, depending on the tumor's molecular profile.",
     grabb="Treatment options may include immune checkpoint inhibitors or targeted therapy, depending on the molecular profile of the tumor and characteristics of the patient. " + G17,
     tags=(GR, PE7))

card("{{c1::BRAF inhibitors}} are targeted therapy for BRAF-mutated melanoma and have shown promising outcomes.",
     grabb="BRAF inhibitors are a type of targeted therapy for treatment of BRAF-mutated melanoma and have been shown to have promising outcomes. " + G17,
     extra="Vemurafenib and dabrafenib improve survival but develop rapid resistance with associated relapse. [PRS Essentials Ch. 7]",
     tags=(GR, JA20, PE7, BR("Melanoma")))

card("{{c1::Ipilimumab}} is a monoclonal antibody that binds and blocks the immune checkpoint receptor {{c2::CTLA-4}}.",
     janis="Ipilimumab: Monoclonal antibody that binds and blocks the immune checkpoint receptor CTLA-4. Shown to improve progression-free survival and overall survival in patients with unresectable or metastatic melanoma. " + J20,
     tags=(JA20, PE7, BR("Melanoma")))

card("{{c1::Nivolumab}} and {{c1::pembrolizumab}} are anti-{{c2::PD-1}} antibodies that enhance T-cell activation.",
     janis="Programmed cell death protein 1 antibodies interfere with ligand binding by the T-cell surface receptor PD-1. It results in enhanced T-cell activation. Nivolumab and pembrolizumab considered as a treatment option in postoperative patients with stage III-IV disease. " + J20,
     tags=(JA20, PE7, BR("Melanoma")))

card("Adjuvant {{c1::dabrafenib/trametinib}} combination therapy is recommended for resected stage III or recurrent melanoma harboring a {{c2::BRAF V600}} activating mutation.",
     janis="Adjuvant dabrafenib/trametinib combination therapy is recommended for resected stage III or recurrent disease which harbors a BRAF V600 activated mutation. Not recommended for stage IV disease. " + J20,
     tags=(JA20,))

card("The NCCN Melanoma Panel no longer recommends {{c1::interferon alfa}} for adjuvant treatment of cutaneous melanoma.",
     janis="High dose INF alfa has been widely used for many years; however, a large body of current evidence has now shown that it is ineffective in melanoma. NCCN Melanoma Panel, therefore, no longer recommends INF alfa for adjuvant treatment of cutaneous melanoma. " + J20,
     extra="A recent meta-analysis reported improvements in 5- and 10-year event-free survival and overall survival of &lt;4%.",
     tags=(JA20, BR("Melanoma")))

card("For melanoma in-transit disease, {{c1::resection}} is the mainstay of treatment.",
     janis="In transit disease: Resection is mainstay. " + J20,
     tags=(JA20,))

card("In isolated limb perfusion for melanoma, {{c1::melphalan}} remains the most widely used drug, often combined with actinomycin D or {{c2::TNF-alpha}}.",
     janis="Isolation limb perfusion: Although other agents have been used, Melphalan is still the most widely used drug, often in combination with actinomycin D or TNF-alpha. " + J20,
     tags=(JA20, BR("Melanoma")))

card("Melanoma chemotherapy agents such as {{c1::dacarbazine}} are generally palliative, with overall response rates under {{c2::20%}}.",
     janis="Agents such as dacarbazine (DTIC), temozolomide, cisplatin, vinblastin, carboplatin, paclitaxel as monotherapy or combination therapy. Generally palliative only. Overall modest response rates under 20% in first-line and second-line settings. " + J20,
     tags=(JA20,))

card("{{c1::Imatinib}} is used for melanomas with {{c2::KIT}} mutations.",
     janis="Imatinib is for tumors with KIT mutations. " + J20,
     tags=(JA20,))

card("Radiation is rarely primary treatment of cutaneous melanoma, except for {{c1::lentigo maligna}} or {{c1::desmoplastic}} melanoma, or unresectable close margins.",
     janis="Rarely indicated as primary treatment of cutaneous melanoma, except lentigo maligna or desmoplastic melanomas or close margins where re-resection is not possible. " + J20,
     tags=(JA20,))

card("Adjuvant radiation to the melanoma nodal bed should be considered for {{c1::three or more}} positive nodes, nodes {{c2::3 cm}} or larger, or macroscopic extranodal extension.",
     janis="Adjuvant RT to nodal bed should be considered for three or more positive nodes, nodes 3 cm or larger, or macroscopic extranodal soft tissue expansion. " + J20,
     extra="Benefit of radiation therapy: cervical &gt; axillary &gt; inguinal.",
     tags=(JA20, BR("Melanoma")))

card("Melanoma vaccines including {{c1::GM2/BCG}} and MAGE-A3 protein vaccine have shown disappointing results.",
     janis="Vaccines have shown disappointing results: GM2/BCG vaccine, MAGE-A3 protein vaccine; cultured melanoma cell vaccine (Canvaxin). " + J20,
     tags=(JA20,))

# ---------- SURVEILLANCE ----------
card("Local melanoma recurrence usually occurs within {{c1::5 cm}} of the original lesion within {{c2::3-5 years}}, usually from incomplete resection.",
     janis="Local recurrence usually occurs within 5 cm of original lesion within 3-5 years, usually resulting from incomplete resection of primary tumor. " + J20,
     mich="Local recurrences typically occur within 5 cm of the original lesion, usually within 3 to 5 years after primary excision. " + M13,
     tags=(JA20, MI13, BR("Melanoma")))

card("For melanoma stages {{c1::IA-IIA}}, surveillance is history, physical, and skin/nodal examination every 3-12 months for 5 years, then annually.",
     janis="Stages IA-IIA: H&amp;P and skin/nodal examination every 3-12 months for 5 years, then annually. Stages IIB-IV: every 3-6 months for 2 years, then every 3-12 months for 3 years, then annually. " + J20,
     tags=(JA20,))

card("Routine imaging to screen for asymptomatic melanoma recurrence after {{c1::5 years}} is not recommended.",
     janis="Routine imaging to screen for asymptomatic disease after 5 years is not recommended. " + J20,
     tags=(JA20,))

card("The most common sites of melanoma recurrence are the {{c1::skin}} and {{c1::subcutaneous tissues}}, followed by {{c2::distant lymph nodes}}.",
     mich="The most common sites of recurrence are the skin, subcutaneous tissues, distant lymph nodes, then other sites (lung, liver, brain, bone, GI tract). " + M13,
     tags=(MI13,))

card("Mean survival with disseminated melanoma is {{c1::6 months}}; {{c2::respiratory failure}} and central nervous system complications are the commonest causes of death.",
     mich="Mean survival with disseminated disease is 6 months. Respiratory failure and CNS complications are the most common causes of death. " + M13,
     tags=(MI13,))

card("{{c1::Re-excision}} is the primary treatment for local melanoma recurrence.",
     janis="Re-excision is the primary treatment of local recurrences. Regional recurrence can also be treated with radiation or chemotherapy. " + J20,
     mich="Re-excision is the primary treatment for local, small, isolated lesions. " + M13,
     tags=(JA20, MI13))

if __name__ == "__main__":
    print(len(ROWS), "cards in section 6")
