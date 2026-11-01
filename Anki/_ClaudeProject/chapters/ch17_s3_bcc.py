# -*- coding: utf-8 -*-
"""Grabb ch17 — Section 3: nonmelanoma margins + basal cell carcinoma."""
from ch17_assets import *

G17 = "[Grabb Ch. 17]"
J20 = "[Janis Ch. 20]"
M13 = "[Michigan Ch. 13]"

# ---------- NONMELANOMA MARGIN TABLE ----------
card("For basal cell carcinoma, recommended horizontal wide-excision margins are {{c1::4 mm}} for low risk and {{c2::5-10 mm}} for high risk.",
     grabb=T171 + "<br>Table 17.1. Recommended surgical margins of wide excisions of nonmelanocytic tumors of the skin and soft tissue. " + G17,
     tags=(GR,))

card("For squamous cell carcinoma, recommended horizontal wide-excision margins are {{c1::4-6 mm}} for low risk and {{c2::10 mm}} for high risk.",
     grabb=T171 + "<br>Table 17.1. Recommended surgical margins of wide excisions of nonmelanocytic tumors of the skin and soft tissue. " + G17,
     tags=(GR,))

card("For Merkel cell carcinoma, the recommended horizontal wide-excision margin is {{c1::10-20 mm}}.",
     grabb=T171 + "<br>Table 17.1. Recommended surgical margins of wide excisions of nonmelanocytic tumors of the skin and soft tissue. " + G17,
     tags=(GR,))

card("For sarcoma, recommended horizontal wide-excision margins are {{c1::10 mm}} for low risk and {{c2::20 mm}} for high risk.",
     grabb=T171 + "<br>Table 17.1. Recommended surgical margins of wide excisions of nonmelanocytic tumors of the skin and soft tissue. " + G17,
     tags=(GR,))

card("A nonmelanocytic tumor limited to the dermis should be excised with the {{c1::fat layer}} as the vertical margin.",
     grabb=T171V + "<br>Table 17.1. Vertical margin of wide excision of nonmelanocytic tumors. " + G17,
     tags=(GR,))

card("A nonmelanocytic tumor extending into the fat layer should be excised with the {{c1::deep fascia}} as the vertical margin.",
     grabb=T171V + "<br>Table 17.1. Vertical margin of wide excision of nonmelanocytic tumors. " + G17,
     tags=(GR,))

card("A nonmelanocytic tumor extending into the deep fascia should be excised with {{c1::skeletal muscle}} as the vertical margin.",
     grabb=T171V + "<br>Table 17.1. Vertical margin of wide excision of nonmelanocytic tumors. " + G17,
     tags=(GR,))

card("In wide excision of nonmelanocytic tumors, at least {{c1::one layer of barrier structure}} should be excised with the tumor.",
     grabb="In general, at least one layer of barrier structure should be excised. For example, for tumors that are limited to the fat layer, the deep fascia of skeletal muscle is considered as the barrier structure. " + G17 + "<br>" + T171V,
     tags=(GR,))

# ---------- BCC EPIDEMIOLOGY ----------
card("{{c1::Basal cell carcinoma}} is the most common cancer in humans worldwide.",
     grabb="BCC is the most common cancer in humans worldwide and is increasing in incidence because of widespread skin exposure and an aging population. " + G17,
     janis="BCC is the most common form of skin cancer. " + J20,
     mich="BCC is the most common skin cancer, accounting for approximately 80% of all skin cancers. " + M13,
     tags=(GR, JA20, MI13, RV25, BR("Skin")))

card("In the United States basal cell carcinoma accounts for approximately {{c1::80%}} of nonmelanoma skin cancers, with a lifetime incidence of {{c2::28% to 33%}}.",
     grabb="In the United States, it accounts for approximately 80% of nonmelanoma skin cancers, with a lifetime incidence of 28% to 33%. " + G17,
     tags=(GR,))

card("Janis reports basal cell carcinoma is {{c1::four to five}} times more common than squamous cell carcinoma.",
     janis="It is four to five times more common than squamous cell carcinoma (SCC). 1.2 million cases/year in the United States. " + J20,
     mich="The ratio of BCC to SCC to melanoma is approximately 40:10:1. " + M13,
     tags=(JA20, MI13))

card("Michigan gives the ratio of basal cell carcinoma to squamous cell carcinoma to melanoma as {{c1::40:10:1}}.",
     mich="The ratio of BCC to SCC to melanoma is approximately 40:10:1. " + M13,
     tags=(MI13, BR("Skin")))

card("Janis reports {{c1::95%}} of basal cell carcinoma cases occur between {{c2::40 and 79}} years of age.",
     janis="95% of cases occur between 40 and 79 years of age. " + J20,
     tags=(JA20,))

card("Basal cell carcinoma is the most common malignancy of the {{c1::eyelid}}.",
     janis="It is the most common malignancy of the eyelid. " + J20,
     tags=(JA20, BR("Skin")))

card("Michigan states more than {{c1::20%}} of the US population develops a skin cancer during their lifetime.",
     mich="More than 20% of the US population develops a skin cancer during their lifetime. Each year in the United States, there are more new cases of skin cancer than combined new cases of breast, prostate, lung, and colon cancers. " + M13,
     tags=(MI13,))

# ---------- BCC BIOLOGY ----------
card("Basal cell carcinoma arises from pluripotent stem cells within the {{c1::stratum basale}}.",
     grabb="BCC arises from pluripotent stem cells within the stratum basale. " + G17,
     janis="Tumors originate from the pluripotential epithelial cells of epidermis and hair follicles (basal keratinocytes) at the dermoepidermal junction. " + J20,
     tags=(GR, JA20, MI13))

card("Basal cell carcinoma is locally aggressive and tends to have {{c1::local recurrence}} rather than metastasis.",
     grabb="Known to be locally aggressive, BCC tends to have local recurrence rather than metastasis. Therefore, there is limited role for lymph node biopsy. " + G17,
     janis="Metastasis is rare, with less than 0.1% incidence overall to lymph nodes, lungs, and bones. " + J20,
     tags=(GR, JA20, MI13))

card("Janis reports basal cell carcinoma metastasis is rare, with less than {{c1::0.1%}} incidence overall.",
     janis="Metastasis is rare, with less than 0.1% incidence overall to lymph nodes, lungs, and bones. " + J20,
     tags=(JA20,))

card("In basal cell carcinoma, UV damage to the {{c1::PTCH1}} gene on chromosome {{c2::9q}}, coding the sonic hedgehog receptor, causes constitutive activation.",
     grabb="UV damage to the PTCH1 gene on chromosome 9q, which codes for the sonic hedgehog (SHH) receptor, leads to constitutive downstream activation and cell division. " + G17,
     janis="Mutations in PTCH (patched) gene coding for the sonic hedgehog signaling pathway. " + J20,
     tags=(GR, JA20, BR("Skin")))

card("Novel therapeutics for advanced basal cell carcinoma are {{c1::hedgehog pathway}} inhibitors.",
     grabb="Novel therapeutics for advanced BCC are hedgehog pathway inhibitors. " + G17,
     extra="In-service answer: novel therapy for advanced BCC targets the sonic hedgehog receptor &mdash; not p53, BRAF, or NRAS.",
     tags=(GR, JA20, BR("Skin")))

card("UV-induced mutations in the tumor suppressor gene {{c1::p53}} are also common in basal cell carcinoma.",
     grabb="UV-induced mutations in the tumor suppressor gene p53 are also common. " + G17,
     janis="UV-induced mutations in tumor suppressive gene p53. " + J20,
     tags=(GR, JA20))

card("{{c1::Vismodegib}} is a hedgehog pathway inhibitor used when all surgical and radiation options for advanced basal cell carcinoma are exhausted.",
     janis="Vismodegib: Hedgehog pathway inhibitor. For patients in whom all surgical and radiation options for advanced BCC have been exhausted. FDA approved. " + J20,
     extra="Adverse events: muscle spasm, alopecia, taste loss, weight loss, fatigue.",
     tags=(JA20, PE7, BR("Skin")))

card("Adverse events of vismodegib include {{c1::muscle spasm}}, {{c1::alopecia}}, {{c1::taste loss}}, weight loss, and fatigue.",
     janis="Adverse events: Muscle spasm, alopecia, taste loss, weight loss, fatigue. " + J20,
     tags=(JA20,))

# ---------- BCC LOCATION & RISK ----------
card("The most common sites of basal cell carcinoma are the head and neck ({{c1::80%}}), followed by the trunk ({{c2::15%}}) and the arms and legs.",
     grabb="The most common areas of presentation are the head and neck (80%), followed by the trunk (15%) and arms and legs. " + G17,
     janis="More than 80% occur in the head and neck. " + J20,
     tags=(GR, JA20))

card("Michigan notes more than {{c1::90%}} of basal cell carcinomas are found on the head and neck because these areas have high concentrations of {{c2::pilosebaceous follicles}}.",
     mich="BCC is most common in areas with high concentrations of pilosebaceous follicles and thus &gt;90% are found on the head and neck. " + M13,
     tags=(MI13,))

card("For squamous cell carcinoma {{c1::cumulative}} sun exposure matters most, whereas basal cell carcinoma also depends on UV timing, pattern, and amount.",
     grabb="Although the primary cause of BCC is reported to be UV light, unlike SCC, for which cumulative sun exposure is the most important factor, timing, pattern, and amount of UV light is also important. " + G17,
     tags=(GR, BR("Skin")))

card("For basal cell carcinoma, exposure to {{c1::intense intermittent}} sun increases risk more than a similar degree of continuous exposure.",
     grabb="Exposure to intense intermittent sun increases risk more than a similar degree of continuous exposure. Incidence increased in those with childhood and adolescent exposure recreationally. " + G17,
     tags=(GR, BR("Skin")))

card("Risk factors for basal cell carcinoma include Fitzpatrick {{c1::I-II}}, family history of skin cancer, {{c2::male}} sex, human papilloma virus, and immunodeficiency.",
     grabb="Other risk factors include Fitzpatrick I-II, a family history of skin cancer, male sex, human papilloma virus (HPV), immunodeficiency, and exposure to radiation, arsenic, hydrocarbons, or systemic drugs for transplant recipients. " + G17,
     janis=JT201,
     tags=(GR, JA20))

card("Chemical carcinogen exposures increasing basal cell carcinoma risk include {{c1::arsenic}}, {{c1::hydrocarbons}}, and ionizing radiation.",
     grabb="Exposure to radiation, arsenic, hydrocarbons, or systemic drugs for transplant recipients. " + G17,
     janis="Carcinogen exposure: UV and ionizing radiation, arsenic, hydrocarbons. " + J20,
     tags=(GR, JA20))

card("Basal cell carcinoma is associated with {{c1::Gorlin}} syndrome, {{c1::xeroderma pigmentosum}}, and {{c1::Bazex}} syndrome.",
     grabb="BCC is also associated with Gorlin syndrome, xeroderma pigmentosum, and Bazex syndrome. " + G17,
     tags=(GR, BR("Skin")))

card("Nevoid basal cell syndrome ({{c1::Gorlin}} syndrome) is {{c2::autosomal dominant}} on chromosome 9q22.3-q31.",
     janis="Nevoid basal cell syndrome (Gorlin's syndrome): Autosomal dominant inheritance pattern on chromosome 9q22.3-q31. " + J20,
     mich="Basal cell nevus syndrome (Gorlin's syndrome): autosomal dominant inheritance. " + M13,
     addl="Landmark: Gorlin RJ, Goltz RW. Multiple nevoid basal-cell epithelioma, jaw cysts and bifid rib. A syndrome. N Engl J Med. 1960;262:908-912. (PMID 13851319)",
     tags=(JA20, MI13, BR("Skin")))

card("Gorlin syndrome features multiple basal cell carcinomas, {{c1::odontogenic keratocysts}}, {{c1::palmar and plantar pits}}, and {{c1::bifid ribs}}.",
     janis="Multiple basal cells, odontogenic keratocysts, palmar and plantar pits, calcification of falx cerebri, bifid ribs, hypertelorism, broad nasal root. " + J20,
     tags=(JA20, MI13, BR("Skin")))

card("Xeroderma pigmentosum is {{c1::autosomal recessive}} with impaired {{c2::DNA repair}}, UV intolerance, and multiple epithelial malignancies.",
     janis="Xeroderma pigmentosum (XP): Autosomal recessive inheritance pattern, impaired DNA repair mechanism, intolerance to UV radiation, multiple epithelial malignancies. " + J20,
     mich="XP typically presents in childhood with multiple BCCs; SCCs and melanomas typically cause death. " + M13,
     tags=(JA20, MI13, BR("Skin")))

card("In albinism there is defective production of melanin from {{c1::tyrosine}}; type 1 has affected {{c2::tyrosinase}} activity and type 2 has normal tyrosinase activity.",
     janis="Albinism: Defective production of melanin from tyrosine. Type 1: Tyrosinase-related oculocutaneous albinism with affected activity of tyrosinase. Type 2: Tyrosinase-positive oculocutaneous albinism with normal tyrosinase activity. " + J20,
     tags=(JA20,))

card("Janis reports a {{c1::13-fold}} increase in 10-year incidence of nonmetastatic skin cancer in the transplant population versus the general population.",
     janis="13-fold increase in 10-year incidence of nonmetastatic skin cancer in transplant population versus general population. " + J20,
     tags=(JA20,))

# ---------- BCC SUBTYPES ----------
card("There are more than {{c1::26}} subtypes of basal cell carcinoma in the literature.",
     grabb="There are more than 26 subtypes in the literature. The most common types are nodular, superficial, micronodular, infiltrating, and morpheaform (sclerosing). " + G17,
     janis="There are 26 identified subtypes that follow particular histologic patterns. Mixed patterns are found in 38.5% of cases. " + J20,
     tags=(GR, JA20))

card("{{c1::Nodular}} basal cell carcinoma is the classic and most common form, comprising {{c2::50% to 79%}} of cases in Grabb.",
     grabb="Nodular BCC (NBCC) is the classic and most common form (50%-79%), presenting as a pearly papule with overlying telangiectasias and a rolled border. " + G17,
     janis="Nodular: most common histologic type, 50-60%. " + J20,
     extra="[GRABB: 50%-79%; JANIS: 50%-60% &mdash; use Grabb for boards.]",
     tags=(GR, JA20, MI13, BR("Skin")))

card("Nodular basal cell carcinoma presents as a {{c1::pearly}} papule with overlying {{c2::telangiectasias}} and a rolled border.",
     grabb="Nodular BCC presents as a pearly papule with overlying telangiectasias and a rolled border. As it grows, it may have a central ulceration. " + G17,
     mich="Histology demonstrates palisading nuclei. " + M13,
     tags=(GR, JA20, MI13))

card("An ulcerated nodular basal cell carcinoma with a central ulcer surrounded by a rolled border was historically called a {{c1::rodent ulcer}}.",
     janis="May be ulcerated: Central ulcer surrounded by rolled border; historically called rodent ulcer. " + J20,
     mich="Lesion breakdown over time leads to nodulo-ulcerative BCC (rodent ulcer). " + M13,
     tags=(JA20, MI13, PE7, BR("Skin")))

card("Nodular basal cell carcinoma is most frequently found on the face, especially the {{c1::cheeks}}, {{c1::nasolabial folds}}, {{c1::forehead}}, and {{c1::eyelids}}.",
     grabb="NBCC is most frequently found on the face, especially the cheeks, nasolabial folds, forehead, and eyelids. " + G17,
     tags=(GR,))

card("Histology of nodular basal cell carcinoma demonstrates {{c1::palisading}} nuclei.",
     mich="Histology demonstrates palisading nuclei. " + M13,
     tags=(MI13, BR("Skin")))

card("{{c1::Superficial}} basal cell carcinoma is the second most common type ({{c2::15%}} in Grabb) and frequently appears on the trunk and extremities.",
     grabb="Superficial BCC (SBCC) is the second most common type (15%) and frequently appears on the trunk and extremities. " + G17,
     janis="Superficial spreading: 9-15% of BCCs, second most common type; located in epidermis, no dermal invasion. " + J20,
     tags=(GR, JA20, MI13))

card("Superficial basal cell carcinoma presents as a sharply circumscribed, scaly, erythematous, {{c1::multicentric}} patch and may be misdiagnosed as {{c2::fungal infection or eczema}}.",
     grabb="It presents as a sharply circumscribed, scaly, erythematous, multicentric patch and may be misdiagnosed as a fungal infection or eczema. Its multifocal nature makes incomplete excision more likely. " + G17,
     janis="Often mistaken for fungal infection, actinic keratosis, psoriasis, or eczema. " + J20,
     tags=(GR, JA20))

card("{{c1::Morpheaform}} basal cell carcinoma, also called sclerosing, is the most aggressive type.",
     grabb="Morpheaform BCC (MBCC) is the most aggressive type and has the appearance of a firm, shiny, smooth, indurated plaque within a scar. " + G17,
     janis="Morpheaform (sclerosing or fibrosing): 2-3% of BCCs, most aggressive. " + J20,
     tags=(GR, JA20, MI13, BR("Skin")))

card("Morpheaform basal cell carcinoma appears as a firm, shiny, smooth, {{c1::indurated plaque within a scar}} and spreads subclinically.",
     grabb="MBCC has the appearance of a firm, shiny, smooth, indurated plaque within a scar. MBCC spreads subclinically, leading to extensive local destruction. " + G17,
     janis="Typically described by patients as an enlarging scar without history of trauma. Rarely ulcerates. " + J20,
     tags=(GR, JA20))

card("Histologically, morpheaform basal cell carcinoma exhibits numerous {{c1::thin extensions into the deep dermis}}, leading to inadequate resection and frequent recurrence.",
     grabb="Histologically, MBCC exhibits numerous thin extensions into the deep dermis, leading to inadequate resection and frequent recurrence. " + G17,
     mich="High incidence of recurrence or incomplete excision due to finger-like extensions. " + M13,
     tags=(GR, JA20, MI13))

card("Janis gives {{c1::micronodular}} basal cell carcinoma as 15% of cases, with small rounded tumor nodules the size of {{c2::hair bulbs}}.",
     janis="Micronodular: 15% of BCCs. Small rounded nodules of tumor the size of hair bulbs. " + J20,
     tags=(JA20,))

card("Janis gives {{c1::infiltrative}} basal cell carcinoma as 7% of cases, opaque yellow-white in color, blending with surrounding skin.",
     janis="Infiltrative: 7% of BCCs. Opaque yellow-white color, blends with surrounding skin. Tumor islands of variable size with jagged configuration. " + J20,
     tags=(JA20,))

card("{{c1::Pigmented}} basal cell carcinoma is 6% of cases in Janis and is often confused with {{c2::melanoma}}.",
     janis="Pigmented: 6% of BCCs. Pigmented with melanin. Often confused with melanoma. " + J20,
     mich="Pigmented BCC: similar to nodular BCC; easily confused with melanoma due to its deep pigmentation and nodularity. " + M13,
     tags=(JA20, MI13, PE7))

card("Janis reports mixed histologic patterns are found in {{c1::38.5%}} of basal cell carcinoma cases.",
     janis="Mixed patterns are found in 38.5% of cases. " + J20,
     tags=(JA20,))

# ---------- BCC WORKUP & TREATMENT ----------
card("Clinical workup of basal cell carcinoma requires a {{c1::full-thickness}} biopsy, because superficial biopsies frequently miss the deeper advancing margin.",
     grabb="Clinical workup begins with a history and physical, full-skin examination and a biopsy through the dermis. Full-thickness biopsies are recommended as superficial biopsies frequently miss deeper advancing margins of the tumor. " + G17,
     tags=(GR, BR("Skin")))

card("Risk assessment for local basal cell carcinoma is based on risk of {{c1::recurrence}}; any single high-risk factor places the patient at high risk.",
     grabb="Risk assessment for local BCC is based on the risk of recurrence. Any present high-risk factor places the patient at high risk. " + G17,
     janis=JT202,
     tags=(GR, JA20))

card("The head and neck {{c1::H zone}}, or mask area, comprises the central face, eyebrows, nose, lips, chin, ear, and temple.",
     grabb="When considering location on the head and neck, mask areas or the H zone (central face, eyebrows, nose, lips, chin, ear, temple) were more likely to recur than moderate risk locations. " + G17,
     extra="Moderate-risk locations: cheek, forehead, scalp, neck, jawline.",
     tags=(GR, BR("Skin")))

card("Moderate-risk head and neck locations for basal cell carcinoma recurrence are the {{c1::cheek}}, {{c1::forehead}}, {{c1::scalp}}, {{c1::neck}}, and {{c1::jawline}}.",
     grabb="Moderate risk locations (cheek, forehead, scalp, neck, jawline). " + G17,
     tags=(GR,))

card("For low-risk basal cell carcinoma a surgical margin of {{c1::4 mm}} is recommended.",
     grabb="For low-risk tumors, a margin of 4 mm is recommended. " + G17,
     janis="Current literature recommends 4 mm margin for small primary BCC on face or other low-risk lesions. " + J20,
     addl="Landmark: Kimyai-Asadi A, et al. Efficacy of narrow-margin excision of well-demarcated primary facial basal cell carcinomas. J Am Acad Dermatol. 2005;53(3):464-468. (PMID 16112354)",
     tags=(GR, JA20, PE7, BR("Skin")))

card("For high-risk basal cell carcinoma, margins to excise 95% of tumor range from {{c1::4 to 6 mm}}, and the NCCN therefore recommends {{c2::no specified margin}}.",
     grabb="For high-risk BCC, there is a wide variability in margins to excise 95% of the tumor, ranging from 4 to 6 mm. The National Comprehensive Cancer Network guideline does not recommend a margin in primary surgical excision for high-risk BCC for this reason. Instead, they recommend postoperative margin assessment and identification of clear margins. " + G17,
     tags=(GR,))

card("Janis recommends {{c1::10 mm}} margins for primary resection of high-risk larger basal cell carcinomas on the trunk or extremities.",
     janis="10 mm margins are recommended for primary resection of high-risk larger tumors on trunk or extremities. " + J20,
     mich="Wide local excision of BCC: 3- to 5-mm margins for nonaggressive types and 7-mm margins for morpheaform type. " + M13,
     extra="[GRABB: low risk 4 mm, high risk 5-10 mm; JANIS: 4 mm low risk, 10 mm high risk; MICHIGAN: 3-5 mm nonaggressive, 7 mm morpheaform &mdash; use Grabb for boards.]",
     tags=(JA20, MI13, NR("Skin")))

card("{{c1::Mohs}} excision obtains margin control with {{c2::frozen section}} histology, creating saucer-like layers examined to map the tumor.",
     grabb="Mohs excision is a method to obtain margin control with frozen section histology. Saucer-like layers are created and examined to create a map of the tumor and to mark areas for further excision. " + G17 + "<br>" + T172,
     janis="Sequential horizontal excision using topographic map of lesion and repeat excision until all positive margins are tumor free. Performed under local anesthesia in office. " + J20,
     tags=(GR, JA20, MI13))

card("Mohs excision is recommended for {{c1::recurrent}} or {{c1::high-risk}} basal cell lesions.",
     grabb="Mohs excision is recommended for recurrent or high-risk basal cell lesions. " + G17 + "<br>" + T172,
     tags=(GR, JA20))

card("Janis reports the Mohs cure rate for primary basal cell carcinoma is {{c1::99%}}, with significant tissue conservation.",
     janis="Cure rate is 99% for primary tumors with significant tissue conservation. " + J20,
     addl="Landmark: Connolly SM, et al. AAD/ACMS/ASDSA/ASMS 2012 appropriate use criteria for Mohs micrographic surgery. J Am Acad Dermatol. 2012;67(4):531-550. (PMID 22959232)",
     tags=(JA20, LM("Skin")))

card("Indications for Mohs in primary lesions include areas of high treatment failure: {{c1::periorbital}}, {{c1::periauricular}}, {{c1::nose}}, and {{c1::paranasal}}.",
     grabb=T172 + "<br>Table 17.2. Indications for Mohs excision in primary lesions. " + G17,
     janis="Indications: recurrent tumors; cosmetically sensitive areas (periorbital, periauricular, paranasal). " + J20,
     tags=(GR, JA20, BR("Skin")))

card("Mohs is indicated for squamous cell carcinoma with Breslow depth {{c1::&gt;2 mm}}, poor or absent differentiation, or spindle cell features.",
     grabb=T172 + "<br>Table 17.2. Indications for Mohs excision in primary lesions. " + G17,
     tags=(GR,))

card("Mohs is indicated for basal cell carcinoma of {{c1::morpheaform}}, {{c1::micronodular}}, {{c1::basosquamous}}, or {{c1::infiltrating}} subtype.",
     grabb=T172 + "<br>Table 17.2. Indications for Mohs excision in primary lesions. " + G17,
     tags=(GR, JA20))

card("Beyond basal and squamous cell carcinoma, Mohs is indicated for {{c1::dermatofibrosarcoma protuberans}} and {{c1::microcystic adnexal carcinoma}}.",
     grabb=T172 + "<br>Table 17.2. Indications for Mohs excision in primary lesions. " + G17,
     janis="Other tumor types: Squamous cell with perineural invasion, dermatofibrosarcoma protuberans, microcystic adnexal carcinoma. " + J20,
     tags=(GR, JA20))

card("{{c1::Melanoma}} is not an indication for Mohs surgery, because frozen-section detection of atypical melanocytes at the specimen periphery remains controversial.",
     grabb="Surgical treatment of melanoma is still the standard. There remains controversy regarding the accuracy of frozen sections in detecting atypical melanocytes in the specimen periphery. The processing technique in Mohs and sun-damaged skin increases difficulty in identification. " + G17,
     extra="Direct in-service question: which is NOT an indication for Mohs? Answer: melanoma.",
     tags=(GR, BR("Skin")))

card("Destructive therapies for basal cell carcinoma include {{c1::radiotherapy}}, {{c1::electrodessication}}, and {{c1::cryotherapy}}.",
     grabb="Destructive therapies aim to destroy tissue, including radiotherapy, electrodessication, and cryotherapy. " + G17,
     tags=(GR, JA20, MI13))

card("Radiation for basal cell carcinoma is used for persistent margins after high-risk excision, extensive {{c1::perineural}} involvement, or {{c2::nonsurgical candidates}}.",
     grabb="Radiation therapy is considered if margins are persistent after high-risk BCC excision, extensive perineural involvement is seen, or for nonsurgical candidates with low risk or high-risk BCC. " + G17,
     janis="Radiotherapy: option for nonsurgical candidates, reserved for age &gt;60 years. Overall cure rate of primary lesions: 92%. " + J20,
     tags=(GR, JA20))

card("Janis reserves radiotherapy for basal cell carcinoma for patients aged {{c1::&gt;60}} years, with an overall primary-lesion cure rate of {{c2::92%}}.",
     janis="Radiotherapy: Option for nonsurgical candidates, reserved for age &gt;60 years. Overall cure rate of primary lesions: 92%. " + J20,
     extra="Avoid in verrucous cancer and genetic conditions predisposing to skin cancer. Associated risks of osteitis and skin necrosis.",
     tags=(JA20,))

card("Topical {{c1::imiquimod}} and {{c1::5-fluorouracil}} may be used for basal cell carcinoma but are inferior to surgical excision.",
     grabb="Medical therapies include topical or systemic medications. Imiquimod, topical 5-fluorouracil have been used, although they are inferior to surgical excision. " + G17,
     mich="Imiquimod: immune stimulant, FDA-approved only for superficial BCCs, with cure rates between 80% and 90%. " + M13,
     tags=(GR, JA20, MI13))

card("Michigan reports imiquimod 5% cream for superficial basal cell carcinoma is applied {{c1::5 times per week for 6 weeks}} or longer, with cure rates of {{c2::80% to 90%}}.",
     mich="Imiquimod: FDA-approved only for superficial BCCs, with cure rates between 80% and 90%. The 5% cream is applied 5 times per week for 6 weeks or longer. " + M13,
     tags=(MI13,))

card("Michigan reports 5-fluorouracil 5% for superficial basal cell carcinoma is applied {{c1::2 times per day for 3 to 6 weeks}}.",
     mich="5-Fluorouracil (5-FU): FDA-approved for superficial BCCs, with similar cure rates to imiquimod. Five percent liquid or ointment is rubbed onto the tumor 2 times per day for 3 to 6 weeks. " + M13,
     tags=(MI13,))

card("Curettage and electrodesiccation cure rates are {{c1::96% to 100%}} for basal cell tumors &lt;2 mm, with an overall cure rate of {{c2::74%}}.",
     janis="Cure rates are 96-100% for tumors &lt;2 mm. Overall cure rate is 74%. " + J20,
     extra="Avoid in hair-bearing areas and in tumors extending into the subcutaneous layer; allows healing by secondary intention.",
     tags=(JA20,))

card("Cryosurgery destroys malignant tissue by cooling tumor cells to {{c1::-40&deg;C}} during repetitive {{c2::freeze-thaw}} cycles.",
     janis="Cooling tumor cells to -40 degrees C during repetitive freeze-thaw cycles destroys malignant tissue. " + J20,
     tags=(JA20, BR("Skin")))

card("Cryosurgery is not indicated for basal cell tumors deeper than {{c1::3 mm}} unless thermocouples are used to measure depth of freeze.",
     janis="It is not indicated for tumors deeper than 3 mm unless thermocouples are used to measure depth of freeze. " + J20,
     extra="Contraindications: cold intolerance, morpheaform, recurrent BCC, cosmetically sensitive areas.<br>Causes prolonged edema (4-6 weeks) and permanent pigment loss.",
     tags=(JA20,))

card("Photodynamic therapy uses light-activated photosensitizing drugs to create {{c1::oxygen free radicals}} that selectively destroy target cells.",
     janis="Light-activated photosensitizing drugs (methylaminolevulinate, porfirmer sodium, topical aminolevulinic acid) create oxygen free radicals that selectively destroy target cells. It is used for premalignant or superficial low-risk lesions. " + J20,
     tags=(JA20,))

card("{{c1::Sonic hedgehog pathway inhibitors}} or immunotherapy treat residual basal cell carcinoma after multiple excisions of a high-risk lesion.",
     grabb="Systemic therapies, including SHH pathway inhibitors and immunotherapy, are recommended for residual disease after multiple excision of a high-risk BCC or if primary treatment with surgical excision or radiotherapy is not feasible. " + G17,
     tags=(GR,))

card("After treatment, basal cell carcinoma patients require complete skin examination every {{c1::6 to 12 months}} for the first {{c2::5 years}}, then annually for life.",
     grabb="Once treated, patients with BCC require complete skin examination with or without imaging 6 to 12 months for the first 5 years and then annually for life. " + G17,
     tags=(GR, JA20))

card("Patients treated for basal cell carcinoma have a {{c1::10-fold}} increased risk compared with the general population of developing another basal cell carcinoma.",
     grabb="There remains a 10-fold increased risk compared with the general population for developing another BCC. Patients are also at risk of developing SCC and melanoma. " + G17,
     tags=(GR, BR("Skin")))

card("Janis reports {{c1::30% to 50%}} of basal cell carcinomas will recur within {{c2::5 years}}.",
     janis="30-50% will recur within 5 years. New lesions tend to be of same histopathologic type as previous lesion. " + J20,
     tags=(JA20,))

if __name__ == "__main__":
    print(len(ROWS), "cards in section 3")
