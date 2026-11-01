# -*- coding: utf-8 -*-
"""Grabb ch17 — Section 7: Merkel cell, DFSP, other rare skin cancers, sarcoma,
landmark papers, and in-service board-recall cards."""
from ch17_assets import *

G17 = "[Grabb Ch. 17]"
J20 = "[Janis Ch. 20]"
M13 = "[Michigan Ch. 13]"

# ---------- MERKEL CELL CARCINOMA ----------
card("{{c1::Merkel cell carcinoma}} is a rare but highly aggressive skin malignancy with {{c2::neuroendocrine}} features.",
     grabb="Merkel cell carcinoma (MCC) is a rare but highly aggressive skin malignancy with neuroendocrine features. " + G17,
     mich="Rare, malignant neuroendocrine tumor arising within the dermis from cells of neural crest origin. " + M13,
     tags=(GR, MI13, PE7, BR("Skin")))

card("The origin of Merkel cell carcinoma has not been identified and is thought to be a {{c1::Merkel cell precursor}}.",
     grabb="However, the origin of MCC has not been identified and is thought to be a Merkel cell precursor. " + G17,
     tags=(GR,))

card("More than {{c1::one third}} of Merkel cell carcinoma patients die of the disease, and almost one third present with {{c2::loco-regional metastasis}}.",
     grabb="As MCC is highly aggressive, more than one third of patients die of the disease. Almost one third of patients present with loco-regional metastasis at the time of diagnosis. " + G17,
     mich="Poor prognosis; 50% survival at five years. " + M13,
     tags=(GR, MI13))

card("Risk factors for Merkel cell carcinoma include the {{c1::elderly}}, UV exposure, {{c1::immunocompromise}}, and a history of other cutaneous tumors.",
     grabb="Risk factors include the elderly, UV exposure, immunocompromised patients, and patients with a history of other cutaneous tumors. " + G17,
     mich="Risk factors include age over 65; history of extensive sunlight exposure; fair skin; and immunosuppression (HIV; organ transplants). " + M13,
     tags=(GR, MI13, PE7))

card("Merkel cell polyomavirus has been implicated in {{c1::80%}} of Merkel cell carcinoma cases.",
     mich="Recent research has implicated Merkel cell polyomavirus in 80% of MCC cases. " + M13,
     extra="Risk factors include exposure to sun and ultraviolet light, immunosuppression, and the Merkel cell polyomavirus. [PRS Essentials Ch. 7]",
     tags=(MI13, PE7, BR("Skin")))

card("Merkel cell carcinoma presents as rapidly growing, {{c1::red or violet}}, solitary cutaneous or subcutaneous lesions in sun-exposed regions such as the head and neck.",
     grabb="Lesions present as rapidly growing, red/violet, solitary, cutaneous, or subcutaneous lesions in sun-exposed regions, such as the head and neck. " + G17,
     mich="Presents as a purple to red papulonodule or indurated plaque; 50% involve the head and neck, 40% the extremities, and 10% the trunk. " + M13,
     tags=(GR, MI13, PE7))

card("Michigan gives the distribution of Merkel cell carcinoma as {{c1::50%}} head and neck, {{c2::40%}} extremities, and {{c3::10%}} trunk.",
     mich="50% involve the head and neck, 40% the extremities, and 10% the trunk. " + M13,
     tags=(MI13,))

card("Merkel cell carcinoma lesions may be construed as benign lesions such as a {{c1::cyst or infection}}, leading to delay in diagnosis.",
     grabb="Lesions may be construed as benign lesions, such as a cyst or infection. This nonspecific presentation leads to a delay in diagnosis. " + G17,
     tags=(GR,))

card("Suspect Merkel cell carcinoma in a patient with a rapidly expanding asymptomatic nodule who is immunocompromised or over {{c1::50}} years of age with UV exposure history.",
     grabb="If a patient has an asymptomatic nodule that is rapidly expanding, is immunocompromised, and/or is over 50 years of age with a history of UV exposure, it is essential to have a higher degree of suspicion. " + G17,
     tags=(GR, BR("Skin")))

card("National consensus guidelines recommend a wide {{c1::1- to 2-cm}} excision of Merkel cell carcinoma down to fascia or pericranium, {{c2::regardless of tumor size}}.",
     grabb="National consensus guidelines recommend a wide 1- to 2-cm excision down to fascia or pericranium, regardless of tumor size. Large margins are intended to excise microscopic satellite metastasis. " + G17,
     mich="Treatment involves local excision with wide (up to 3 cm) margins; SLN biopsy, and postoperative radiation started several weeks later. " + M13,
     extra="[GRABB: 1-2 cm; MICHIGAN: up to 3 cm &mdash; use Grabb for boards.]",
     tags=(GR, MI13, PE7, NR("Skin")))

card("Wide margins in Merkel cell carcinoma are intended to excise microscopic {{c1::satellite metastasis}}.",
     grabb="Large margins are intended to excise microscopic satellite metastasis. " + G17,
     tags=(GR,))

card("Sentinel lymph node biopsy is used in Merkel cell carcinoma for {{c1::staging}} because of its propensity for spreading.",
     grabb="SLNB is used for staging purposes because of its propensity for spreading. " + G17,
     tags=(GR, MI13, PE7))

card("In Merkel cell carcinoma, reconstruction should be {{c1::delayed}} until negative margins are verified and sentinel lymph node biopsy is performed.",
     grabb="Reconstruction should be delayed until negative margins are verified and SLNB is performed. " + G17,
     tags=(GR, BR("Skin")))

card("Adjuvant {{c1::radiation}} therapy is recommended for Merkel cell carcinoma because it responds well; systemic chemotherapy is reserved for advanced cases.",
     grabb="Adjuvant radiation therapy to the tumor bed and possibly lymph nodes are recommended, as MCC responds well. Systemic chemotherapy is reserved for advanced cases. " + G17,
     mich="Merkel cell carcinoma behaves much like an aggressive melanoma; unlike melanoma, Merkel cell tumors respond to radiotherapy. " + M13,
     tags=(GR, MI13, PE7, BR("Skin")))

card("Unlike melanoma, Merkel cell tumors {{c1::respond to radiotherapy}}.",
     mich="PEARL: Merkel cell carcinoma has increasing incidence and behaves much like an aggressive melanoma; unlike melanoma, Merkel cell tumors respond to radiotherapy. " + M13,
     tags=(MI13, BR("Skin")))

# ---------- DFSP ----------
card("{{c1::Dermatofibrosarcoma protuberans}} is a rare dermal soft-tissue sarcoma typically affecting middle-aged adults in the {{c2::third to fifth}} decade.",
     grabb="Dermatofibrosarcoma protuberans (DFSP) is a rare, dermal soft-tissue sarcoma that typically affects middle-aged adults in the third to fifth decade of life. " + G17 + "<br>" + FIG175,
     tags=(GR, PE7, BR("Skin")))

card("Dermatofibrosarcoma protuberans originates from dermal {{c1::fibroblasts}} and presents as a slow-growing, firm, fixed plaque or nodule.",
     grabb="DFSP originates from dermal fibroblasts and presents as a slow-growing, firm, and fixed plaque or nodule that may be flesh-colored, pink, or brown. " + G17 + "<br>" + FIG175,
     tags=(GR, PE7))

card("Dermatofibrosarcoma protuberans shows uniform spindle cell fascicles in a {{c1::storiform}} infiltrative pattern with strong {{c2::CD34}} immunoreactivity.",
     grabb="Histopathologically, it is classically composed of uniform spindle cell fascicles with a storiform, infiltrative growth pattern with strong CD34 immunoreactivity. " + G17,
     tags=(GR, BR("Skin")))

card("Dermatofibrosarcoma protuberans is known for its propensity to {{c1::recur after incomplete excision}} because it infiltrates surrounding tissue.",
     grabb="DFSP is known for its propensity to recur after incomplete excision because of its ability to infiltrate surrounding tissue. " + G17,
     tags=(GR, PE7))

card("For dermatofibrosarcoma protuberans, a {{c1::2- to 4-cm}} lateral margin with excision of investing fascia is generally acceptable in Grabb.",
     grabb="There is no agreement on the standard optimal width of DFSP. However, a 2- to 4-cm lateral margin is generally acceptable, with the excision of investing fascia. " + G17,
     extra="[GRABB: 2-4 cm lateral margin; PRS ESSENTIALS: wide surgical excision with 2-3 cm margins &mdash; use Grabb for boards.]",
     tags=(GR, PE7, NR("Skin")))

card("Many studies cite {{c1::lower}} recurrence rates for Mohs micrographic excision of dermatofibrosarcoma protuberans, but Mohs has higher cost and requires delayed closure.",
     grabb="Many studies have cited lower recurrence rates for Mohs micrographical excision. However, Mohs has a higher medical cost, requires delayed closure, and may be time-consuming. " + G17,
     tags=(GR, PE7))

card("{{c1::Radiotherapy}} can be considered for dermatofibrosarcoma protuberans with positive margins when no further resection is possible.",
     grabb="Should margins be positive and no further resection is possible, radiotherapy can be considered as DFSP is responsive to radiation. " + G17,
     tags=(GR,))

card("{{c1::Imatinib mesylate}} can be used as neoadjuvant and adjuvant targeted therapy for unresectable dermatofibrosarcoma protuberans.",
     grabb="Imatinib mesylate can be used both as a neoadjuvant and an adjuvant targeted therapy in treatment for unresectable disease. " + G17,
     extra="Molecular targeted therapy with imatinib mesylate (Gleevec) is indicated for DFSP. [PRS Essentials Ch. 7]",
     tags=(GR, PE7, BR("Skin")))

card("{{c1::90%}} of dermatofibrosarcoma protuberans tumors have the translocation {{c2::t(17;22)}} fusing COL1A1 with the platelet-derived growth factor gene.",
     extra="90% of DFSP tumors have the chromosomal translocation t(17;22) that fuses the collagen gene COL1A1 with the platelet-derived growth factor gene. [PRS Essentials Ch. 7]<br>This fusion explains the responsiveness to imatinib.",
     tags=(PE7, BR("Skin")))

card("Dermatofibrosarcoma protuberans is most common on the {{c1::trunk}}, followed by the proximal extremities.",
     extra="Most common on the trunk followed by the proximal extremities. [PRS Essentials Ch. 7]",
     tags=(PE7,))

# ---------- OTHER RARE SKIN CANCERS ----------
card("{{c1::Microcystic adnexal carcinoma}} is invasive and locally destructive, presenting as a white to pink papule-plaque primarily on the head and neck.",
     mich="Microcystic adnexal carcinoma: pathophysiology is subject of debate, but many authors support dual follicular and eccrine differentiation. Tumor is invasive and locally destructive. Presents as a white to pink papule-plaque primarily on the head and neck. " + M13,
     tags=(MI13, GR))

card("{{c1::Sebaceous gland carcinoma}} is derived from adnexal epithelium of sebaceous glands; most are {{c2::periocular}} and resemble a chalazion.",
     mich="Sebaceous gland carcinoma: malignant tumor derived from adnexal epithelium of sebaceous glands. Most are periocular; sebaceous gland carcinomas elsewhere are vanishingly rare. Yellowish to pink, slowly growing papulonodule on eyelid (resembles chalazion). " + M13,
     tags=(MI13, BR("Skin")))

card("{{c1::Verrucous carcinoma}} is a variant of squamous cell carcinoma requiring wide local excision with negative margins.",
     extra="Verrucous carcinoma: a variant of squamous cell carcinoma &mdash; requires wide local excision with negative margins for treatment. [PRS Essentials Ch. 7]",
     tags=(PE7,))

card("{{c1::Paget disease of the breast}} presents with eczematous skin changes of the nipple-areolar complex and is often associated with ipsilateral breast cancer.",
     extra="Paget's disease of the breast presents with eczematous skin changes of the nipple areolar complex; often associated with ipsilateral breast cancer. [PRS Essentials Ch. 7]",
     tags=(PE7, BR("Skin")))

card("{{c1::Extramammary Paget disease}} is an intraepithelial carcinoma of the vulvar, perianal, scrotal, and penile regions, with {{c2::7% to 40%}} associated malignancy.",
     extra="Extramammary Paget disease: intraepithelial carcinoma involving the vulvar, perianal, perineal, scrotal, and penile regions. Presents as well-defined, moist, erythematous plaques associated with pruritis. 7% to 40% rate of associated malignancy &mdash; treated with wide local excision. [PRS Essentials Ch. 7]",
     tags=(PE7, BR("Skin")))

# ---------- SOFT TISSUE SARCOMA ----------
card("Soft tissue sarcomas represent {{c1::1%}} of all malignancies in adults and {{c2::15%}} of those in children.",
     mich="6,000 to 7,000 new cases are diagnosed annually in the United States. 1% of all malignancies in adults and 15% of those in children. 50% are located in the extremities. " + M13,
     tags=(MI13,))

card("{{c1::50%}} of soft tissue sarcomas are located in the extremities.",
     mich="50% are located in the extremities. " + M13,
     tags=(MI13,))

card("Radiation-associated sarcomas typically have a {{c1::10- to 20-year}} latency period after exposure.",
     mich="Radiation exposure associated with osteosarcomas and malignant fibrous histiocytomas. Typically, there is a 10- to 20-year latency period after exposure. " + M13,
     tags=(MI13, BR("Skin")))

card("{{c1::Thorotrast}}, a thorium dioxide contrast agent used in the 1940s-50s, is linked with a high incidence of hepatic {{c2::angiosarcoma}}.",
     mich="Thorium dioxide (Thorotrast) is a contrast agent used in 1940 to 1950s for radiologic procedures; linked with a high incidence of hepatic angiosarcoma. " + M13,
     tags=(MI13, BR("Skin")))

card("Neurofibromatosis (von Recklinghausen syndrome) carries a {{c1::5%}} lifetime risk of developing neurofibroma or {{c2::neurofibrosarcoma}}.",
     mich="Neurofibromatosis (von Recklinghausen syndrome): 5% lifetime risk of developing neurofibroma or neurofibrosarcoma. " + M13,
     tags=(MI13, BR("Skin")))

card("Mutation in the {{c1::p53}} tumor suppressor gene causes {{c2::Li-Fraumeni}} syndrome, associated with a variety of sarcomas.",
     mich="Mutation in Rb1 tumor suppressor gene: retinoblastoma. Mutation in p53 tumor suppressor gene: Li-Fraumeni syndrome (variety of sarcomas). " + M13,
     tags=(MI13, BR("Skin")))

card("Chronic lymphedema carries a {{c1::10- to 20-year}} latency for development of {{c2::lymphangiosarcoma}}.",
     mich="Lymphedema following surgical procedures, radiation therapy, or parasitic infection; 10- to 20-year latency for the development of lymphangiosarcoma. " + M13,
     tags=(MI13, BR("Skin")))

card("{{c1::Kaposi sarcoma}} is strongly associated with {{c2::HIV}} infection.",
     mich="Kaposi's sarcoma: strongly associated with HIV infection. " + M13,
     tags=(MI13,))

card("Suspicious findings for extremity sarcoma include a mass {{c1::&gt;5 cm}}, an enlarging or symptomatic mass, or a mass present for {{c2::&gt;4 weeks}}.",
     mich="Suspicious findings include: mass &gt;5 cm, enlarging or symptomatic mass, mass present for &gt;4 weeks. MRI is the preferred imaging modality. " + M13,
     tags=(MI13, BR("Skin")))

card("{{c1::MRI}} is the preferred imaging modality for extremity sarcoma, and {{c2::pulmonary}} metastases are the most common site of metastatic disease.",
     mich="MRI is the preferred imaging modality. Pulmonary metastases are the most common location for metastatic disease. Approximately 75% 5-year survival rate. " + M13,
     tags=(MI13, BR("Skin")))

card("In sarcoma, major {{c1::fascial planes}} typically act as barriers to local invasion, and a {{c2::pseudocapsule}} forms as the tumor compresses adjacent tissue.",
     mich="A pseudocapsule forms as the tumor expands and compresses adjacent tissue. Major fascial planes typically act as barriers to local invasion. " + M13,
     tags=(MI13,))

card("There is {{c1::no survival benefit}} of amputation compared with a limb-sparing procedure for extremity sarcoma.",
     mich="There is no survival benefit of amputation compared to limb-sparing procedure. " + M13,
     tags=(MI13, BR("Skin")))

card("Radiation therapy is not indicated for {{c1::small (&lt;5 cm), low-grade}} sarcomas because of excellent prognosis with wide local excision alone.",
     mich="Radiation therapy is not indicated for small (&lt;5 cm) low-grade tumors due to excellent prognosis with WLE alone. " + M13,
     tags=(MI13,))

card("{{c1::Fibrosarcoma}} is generally not sensitive to chemotherapy or radiation therapy.",
     mich="PEARL: Fibrosarcoma is generally not sensitive to chemotherapy or radiation therapy. " + M13,
     tags=(MI13, BR("Skin")))

# ---------- LANDMARK PAPERS ----------
card("{{c1::Gorlin}} and Goltz (1960) described the syndrome of multiple nevoid basal cell epithelioma, jaw cysts, and bifid rib.",
     addl="Landmark: Gorlin RJ, Goltz RW. Multiple nevoid basal-cell epithelioma, jaw cysts and bifid rib. A syndrome. N Engl J Med. 1960;262:908-912. <a href=\"https://pubmed.ncbi.nlm.nih.gov/13851319/\">PubMed</a> (PMID 13851319)",
     tags=(GR, JA20, LM("Skin")))

card("{{c1::Rowe}}, Carroll, and Day (1992) defined prognostic factors for local recurrence, metastasis, and survival in squamous cell carcinoma of the skin, ear, and lip.",
     addl="Landmark: Rowe DE, Carroll RJ, Day CL Jr. Prognostic factors for local recurrence, metastasis, and survival rates in squamous cell carcinoma of the skin, ear, and lip. Implications for treatment modality selection. J Am Acad Dermatol. 1992;26(6):976-990. <a href=\"https://pubmed.ncbi.nlm.nih.gov/1607418/\">PubMed</a> (PMID 1607418)",
     grabb="Mohs excision has lower recurrence rates for both primary and recurrent SCC than standard excision for SCC of the head and neck. " + G17,
     tags=(GR, JA20, LM("Skin")))

card("{{c1::Brodland}} and Zitelli (1992) established surgical margins for excision of primary cutaneous squamous cell carcinoma.",
     addl="Landmark: Brodland DG, Zitelli JA. Surgical margins for excision of primary cutaneous squamous cell carcinoma. J Am Acad Dermatol. 1992;27(2 Pt 1):241-248. <a href=\"https://pubmed.ncbi.nlm.nih.gov/1430364/\">PubMed</a> (PMID 1430364)",
     janis="Most recent recommendations are based on size, grade, location of tumor, and depth of invasion. " + J20,
     tags=(JA20, LM("Skin")))

card("{{c1::Fitzpatrick}} (1988) published the validity and practicality of sun-reactive skin types I through VI.",
     addl="Landmark: Fitzpatrick TB. The validity and practicality of sun-reactive skin types I through VI. Arch Dermatol. 1988;124(6):869-871. <a href=\"https://pubmed.ncbi.nlm.nih.gov/3377516/\">PubMed</a> (PMID 3377516)",
     janis=JT201,
     tags=(JA20, LM("Skin")))

card("{{c1::Jacobs}}, Rippey, and Altini (1982) described prediction of aggressive behavior in basal cell carcinoma by histologic subtype.",
     addl="Landmark: Jacobs GH, Rippey JJ, Altini M. Prediction of aggressive behavior in basal cell carcinoma. Cancer. 1982;49(3):533-537. <a href=\"https://pubmed.ncbi.nlm.nih.gov/7059912/\">PubMed</a> (PMID 7059912)",
     tags=(JA20, LM("Skin")))

card("{{c1::Connolly}} et al (2012) published the AAD/ACMS/ASDSA/ASMS appropriate use criteria for {{c2::Mohs}} micrographic surgery.",
     addl="Landmark: Connolly SM, Baker DR, Coldiron BM, et al. AAD/ACMS/ASDSA/ASMS 2012 appropriate use criteria for Mohs micrographic surgery. J Am Acad Dermatol. 2012;67(4):531-550. <a href=\"https://pubmed.ncbi.nlm.nih.gov/22959232/\">PubMed</a> (PMID 22959232)",
     grabb=T172 + "<br>Table 17.2 is reprinted from the Connolly 2012 appropriate use criteria. " + G17,
     tags=(GR, LM("Skin")))

card("{{c1::Gulleth}} et al (2010) published a meta-analysis on the best surgical margin for basal cell carcinoma.",
     addl="Landmark: Gulleth Y, Goldberg N, Silverman RP, et al. What is the best surgical margin for a basal cell carcinoma: a meta-analysis of the literature. Plast Reconstr Surg. 2010;126(4):1222-1231. <a href=\"https://pubmed.ncbi.nlm.nih.gov/20885244/\">PubMed</a> (PMID 20885244)",
     tags=(MI13, LM("Skin")))

card("{{c1::McGovern}} et al (1973) published the classification of malignant melanoma and its histologic reporting, the basis of {{c2::Clark}} microstaging.",
     addl="Landmark: McGovern VJ, Mihm MC Jr, Bailly C, et al. The classification of malignant melanoma and its histologic reporting. Cancer. 1973;32(6):1446-1457. <a href=\"https://pubmed.ncbi.nlm.nih.gov/4757934/\">PubMed</a> (PMID 4757934)",
     janis="Clark's level: Level determined by histologic invasion through skin layers. " + J20,
     tags=(JA20, LM("Melanoma")))

card("{{c1::Kimyai-Asadi}} et al (2005) reported the efficacy of narrow-margin excision of well-demarcated primary facial basal cell carcinomas.",
     addl="Landmark: Kimyai-Asadi A, Alam M, Goldberg LH, Peterson SR, Silapunt S, Jih MH. Efficacy of narrow-margin excision of well-demarcated primary facial basal cell carcinomas. J Am Acad Dermatol. 2005;53(3):464-468. <a href=\"https://pubmed.ncbi.nlm.nih.gov/16112354/\">PubMed</a> (PMID 16112354)",
     janis="Current literature recommends 4 mm margin for small primary BCC on face or other low-risk lesions. " + J20,
     tags=(JA20, LM("Skin")))

card("{{c1::Maubec}} et al (2011) reported a phase II study of cetuximab as first-line single-drug therapy for unresectable cutaneous squamous cell carcinoma.",
     addl="Landmark: Maubec E, Petrow P, Scheer-Senyarich I, et al. Phase II study of cetuximab as first-line single-drug therapy in patients with unresectable squamous cell carcinoma of the skin. J Clin Oncol. 2011;29(25):3419-3426. <a href=\"https://pubmed.ncbi.nlm.nih.gov/21810686/\">PubMed</a> (PMID 21810686)",
     tags=(JA20, LM("Skin")))

card("{{c1::MSLT-1}} concluded that for intermediate-thickness melanoma, {{c2::sentinel node status}} was the most powerful predictor of outcome.",
     extra="MSLT-1 defined intermediate thickness as 1-4 mm. An interim report appeared in 2006 and the final report in 2014.",
     addl="Landmark: Morton DL, Thompson JF, Cochran AJ, et al. Final trial report of sentinel-node biopsy versus nodal observation in melanoma. N Engl J Med. 2014;370(7):599-609. <a href=\"https://pubmed.ncbi.nlm.nih.gov/24521106/\">PubMed</a> (PMID 24521106)",
     janis="Therapeutic lymph node dissection performed for positive SLNB patients or clinically palpable disease (MSLT1). " + J20,
     tags=(JA20, LM("Melanoma"), BR("Melanoma")))

card("Michigan cites {{c1::Netscher}} et al (2011) on cutaneous malignancies, melanoma and nonmelanoma types.",
     addl="Recommended reading: Netscher DT, Leong M, Orengo I, Yang D, Berg C, Krishnan B. Cutaneous malignancies: melanoma and nonmelanoma types. Plast Reconstr Surg. 2011;127(3):37e-56e.",
     tags=(MI13, JA20, LM("Skin")))

# ---------- IN-SERVICE / BOARD RECALL ----------
card("Basal cell carcinomas arise from basal cells in the {{c1::stratum basale}}, the same layer melanocytes occupy.",
     extra="In-service rationale: melanomas arise from melanocytes in the stratum basale; basal cell carcinomas arise from basal cells in the stratum basale.",
     grabb="BCC arises from pluripotent stem cells within the stratum basale. " + G17,
     tags=(GR, BR("Skin")))

card("In the stratum {{c1::spinosum}}, keratinocytes form intercellular connections via {{c2::desmosomes}}.",
     extra="In-service rationale: in the stratum spinosum, keratinocytes form intercellular connections via desmosomes; in the stratum granulosum, keratinocytes have keratohyalin granules.",
     tags=(GR, BR("Skin")))

card("In the stratum {{c1::granulosum}}, keratinocytes contain {{c2::keratohyalin granules}}.",
     extra="In-service rationale: in the stratum corneum, the cells are compact and surrounded by a lipid layer, giving skin its barrier function.",
     tags=(GR, BR("Skin")))

card("Melanoma risk in giant congenital melanocytic nevus ranges from {{c1::0.7 to 2.9%}}, compared with {{c2::0.6%}} in the general population.",
     extra="In-service rationale: multiple studies have shown that surgical treatment of giant congenital melanocytic nevi does not reduce the risk of melanoma. The risk is highest in trunk lesions. Melanoma does not always occur within the giant nevus itself but may arise from a satellite lesion.",
     tags=(BR("Melanoma"), RV25))

card("Surgical treatment of giant congenital melanocytic nevi {{c1::does not reduce}} the risk of melanoma.",
     extra="In-service rationale: melanoma appears to be a generic biologic risk rather than related to the nevus itself. The risk of melanoma is highest in trunk lesions.",
     tags=(BR("Melanoma"),))

card("A giant congenital nevus is most constantly defined as one {{c1::20 cm}} in greatest dimension in an adult, or expected to reach that size at full growth.",
     extra="In-service rationale: this translates to roughly a 9-cm nevus on the head and neck or a 6-cm nevus on the body of an infant.<br>Other definitions: about 1% of body surface area in the head and neck or 2% in the trunk, greater than 100 cm2, or a nevus that cannot be excised in one stage.",
     tags=(BR("Melanoma"), RV25))

card("A congenital melanocytic nevus overlying the {{c1::spine}} is associated with {{c2::occult spina bifida}} and neurocutaneous melanosis.",
     extra="In-service rationale: basal cell carcinomas are associated with nevus sebaceous, not congenital melanocytic nevus. Renal anomalies and vascular malformations are not associated with congenital melanocytic nevus.",
     tags=(BR("Melanoma"),))

card("For a giant congenital nevus of the scalp with biopsy-proven severe dysplasia, the most appropriate management is {{c1::tissue expansion}}, excision, and closure.",
     extra="In-service rationale: the lifetime risk of malignant transformation in giant nevi as a whole is approximately 4%, but biopsy-proven severe dysplasia mandates a more aggressive approach than observation. Serial excision would take longer than tissue expansion.",
     tags=(BR("Melanoma"),))

card("{{c1::Lentigo maligna}} is the most common type of cutaneous melanoma in situ, with a lifetime risk of progression to invasive disease of approximately {{c2::5%}}.",
     extra="In-service rationale: lentigo maligna arises in chronically sun-exposed areas such as the face and neck. Up to a third of all lentigo maligna specimens are upstaged to invasive melanoma after definitive excision.",
     tags=(BR("Melanoma"), MI13))

card("Up to {{c1::one third}} of lentigo maligna specimens are upstaged to invasive melanoma after definitive excision.",
     extra="In-service rationale: surgical excision is the treatment of choice as it allows assessment of margins. Treatment is excision with 5- to 10-mm margins.",
     tags=(BR("Melanoma"),))

card("For a patient with lentigo maligna who refuses surgery, the most appropriate second-line treatment is topical {{c1::5% imiquimod}} or radiation.",
     extra="In-service rationale: imiquimod is an immune response modifier acting on toll-like receptor 7. Clearance rate 50%-93% and recurrence rate 24.5% for lentigo maligna. Topical 5-fluorouracil, cryotherapy, electrodessication and curettage, and laser lack high-quality supporting data.",
     tags=(BR("Melanoma"),))

card("Imiquimod is an immune response modifier that acts on toll-like receptor {{c1::7}}.",
     extra="In-service rationale: imiquimod is also used for treatment of warts, actinic keratosis, and basal cell carcinoma.",
     tags=(BR("Skin"), JA20))

card("For a large lentigo maligna of the cheek, the surgeon should {{c1::await permanent pathology results}} before performing a cervicofacial rotation flap.",
     extra="In-service rationale: sending final Mohs margins for rush permanent section is termed &quot;slow Mohs.&quot; Wood lamp evaluation is not adequate for determining surgical margins. Confocal microscopy availability is limited.",
     tags=(BR("Melanoma"),))

card("Sending final Mohs margins for rush permanent section evaluation to verify clear margins is called {{c1::slow Mohs}}.",
     extra="In-service rationale: proposed because of difficulty interpreting melanocyte proliferation on frozen section in lentigo maligna.",
     tags=(BR("Melanoma"),))

card("In acral lentiginous melanoma, the factor most pertinent in determining prognosis and 5-year survival is tumor {{c1::stage}}.",
     extra="In-service rationale: 5-year survival for acral lentiginous melanoma is 80% versus 91% for all melanomas. The poor survival may be due to delay in diagnosis. Tumor location does not directly influence prognosis; it correlates with diagnosis at a later stage.",
     tags=(BR("Melanoma"), RV25))

card("Five-year survival for acral lentiginous melanoma is {{c1::80%}} versus {{c2::91%}} for all melanomas.",
     extra="In-service rationale: acral lentiginous melanoma is the least common subtype of melanoma but makes up the highest percentage of cutaneous melanomas in dark-skinned patients.",
     tags=(BR("Melanoma"),))

card("Subungual melanoma accounts for {{c1::0.7 to 3.5%}} of all melanomas and is often diagnosed at a more advanced stage than typical cutaneous melanoma.",
     extra="In-service rationale: the differential diagnosis of subungual pigmentation includes subungual hematoma, onychomycosis, and Addison disease. Benign melanonychia is more common in dark-skinned patients.",
     tags=(BR("Melanoma"),))

card("{{c1::Multiple digit}} involvement of pigmented nail streaks suggests a {{c2::benign}} lesion rather than subungual melanoma.",
     extra="In-service rationale: single finger involvement is a concerning feature. Other concerning features: age 50-70, band &gt;3 mm or irregular border, change in size or color, and Hutchinson sign.",
     tags=(BR("Melanoma"), RV25))

card("Subungual melanoma {{c1::in situ}} can be appropriately treated with wide local excision alone rather than amputation.",
     extra="In-service rationale: while the literature lacks randomized control data, there is mounting evidence that melanoma in situ can be appropriately treated with wide local excision alone, with considerably less morbidity than amputation. Radiation and chemotherapy are not appropriate in this setting.",
     tags=(BR("Melanoma"), RV25))

card("Pigmented lesions of the nails greater than {{c1::2 mm}} have a higher likelihood of being invasive melanoma, but lesion width is not part of {{c2::staging}}.",
     extra="In-service rationale: regardless of margin status, prognosis in acral lentiginous melanoma is determined by depth at diagnosis.",
     tags=(BR("Melanoma"),))

card("For a 1.5-mm melanoma in a pregnant patient, the excision margin is {{c1::1 cm}}, and nonurgent surgery is best performed in the {{c2::second}} trimester.",
     extra="In-service rationale: the American College of Obstetricians and Gynecologists recommends performing nonurgent surgery in the second trimester to minimize the risk of preterm contractions and spontaneous abortion. An alternative is wide local excision under local anesthetic with delayed sentinel node biopsy after delivery.",
     tags=(BR("Melanoma"), RV25))

card("In melanoma, distant metastasis to the {{c1::liver}} carries a poorer prognosis than metastasis to lung, lymph nodes, or subcutaneous tissue.",
     extra="In-service rationale: three subgroups of distant metastases are distinguished &mdash; skin and soft tissue (best), lung (intermediate), and other visceral such as liver and brain (worst).",
     tags=(BR("Melanoma"), RV25))

card("For a 1.2-mm melanoma with no ulceration, appropriate treatment in addition to wide local excision is {{c1::sentinel lymph node biopsy}}.",
     extra="In-service rationale: NCCN guidelines state melanomas with Breslow thickness greater than 1 mm should be treated with wide local excision and sentinel lymph node biopsy. Since randomized studies failed to show a survival advantage for elective lymph node dissection, sentinel lymph node biopsy has replaced it.",
     tags=(BR("Melanoma"), GR))

card("The decision to perform sentinel node biopsy in a 2.01-mm melanoma is most heavily influenced by {{c1::Breslow thickness}}.",
     extra="In-service rationale: mitotic rate does not affect staging above 1-mm thick lesions. In thinner melanomas a positive deep margin may be an indication for sentinel node biopsy, but not for a tumor greater than 1 mm thick.",
     tags=(BR("Melanoma"),))

card("For head and neck melanoma mapping to the {{c1::parotid}} region, the surgeon should be prepared to perform parotidectomy with {{c2::facial nerve}} preservation.",
     extra="In-service rationale: more recent data from multiple high-volume institutions conclude that identification of the sentinel node for head and neck melanoma is as accurate as at other sites, with similar false-negative rates.",
     tags=(BR("Melanoma"),))

card("Nodular melanoma histology shows a sharply circumscribed {{c1::epidermal}} component with extensive {{c2::dermal}} proliferation of atypical melanocytes.",
     extra="In-service rationale: the absence of lateral extension of the intra-epidermal component distinguishes nodular from superficial spreading melanoma.",
     tags=(BR("Melanoma"), GR))

card("A 35-year-old with a 5-mm nonhealing facial wound present for two months warrants {{c1::immediate biopsy}}.",
     mich="QUESTION YOU WILL BE ASKED: A 35-year-old breast augmentation patient also mentions a 5-mm, nonhealing wound on the face that has been present for two months. What do you recommend? Immediate biopsy. " + M13,
     tags=(MI13, BR("Skin")))

card("Commercial sunscreens with SPF values were developed primarily to block {{c1::UVB}} rays, wavelength {{c2::290-320 nm}}.",
     extra="ASPS in-service study guide: UVA wavelength is 320-400 nm. UVC is 1-290 nm and is absorbed completely by the stratosphere.<br>[VERIFY: the ASPS guide writes these wavelengths as &quot;mm&quot;; the correct unit is nanometers.]",
     tags=(BR("Skin"), GR, NR("Skin")))

card("{{c1::SPF}}, or sun protective factor, is the ratio of a fixed dose to produce minimal erythema in protected versus unprotected skin exposed to UV radiation.",
     extra="ASPS in-service study guide: the minimal erythema dose is abbreviated MED.",
     tags=(BR("Skin"),))

card("Environmental factors increasing ultraviolet radiation exposure are {{c1::latitude}}, {{c1::altitude}}, {{c1::time of day}}, and {{c1::season}}.",
     extra="ASPS in-service study guide.",
     tags=(BR("Skin"), MI13))

card("Historically, the sunscreen agent most likely responsible for an allergy to sun blocks is {{c1::PABA}} (paraaminobenzoic acid).",
     extra="ASPS in-service study guide: since 2012, most if not all sunscreens do not contain PABA.",
     tags=(BR("Skin"),))

card("Besides DNA replication errors, ultraviolet light promotes skin cancer through {{c1::immunosuppression}} by loss of {{c2::Langerhans cells}}.",
     extra="ASPS in-service study guide.",
     tags=(BR("Skin"),))

card("Actinic keratoses are epidermal precursors of {{c1::squamous cell carcinoma only}}, not basal cell carcinoma.",
     extra="ASPS in-service study guide: this is a classic true/false trap.<br>[Note: Michigan reports 36% of basal cell carcinomas originate from the area of a previously diagnosed actinic keratosis, but with distinct cells of origin.]",
     tags=(BR("Skin"), GR, MI13))

card("{{c1::Arsenical keratoses}} are usually acral or palmar/plantar punctate lesions that lead to {{c2::Bowen disease}}.",
     extra="ASPS in-service study guide: arsenic exposure was historically most commonly from medicinal solutions, otherwise industrial contact.",
     tags=(BR("Skin"),))

if __name__ == "__main__":
    print(len(ROWS), "cards in section 7")
