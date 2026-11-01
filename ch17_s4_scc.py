# -*- coding: utf-8 -*-
"""Grabb ch17 — Section 4: squamous cell carcinoma and precursor lesions."""
from ch17_assets import *

G17 = "[Grabb Ch. 17]"
J20 = "[Janis Ch. 20]"
M13 = "[Michigan Ch. 13]"
M14 = "[Michigan Ch. 14]"

# ---------- EPIDEMIOLOGY ----------
card("Squamous cell carcinoma is the {{c1::second}} most common nonmelanoma skin cancer, with a US lifetime incidence of {{c2::7% to 11%}}.",
     grabb="SCC is the second-most common non-melanoma skin cancer. There is a lifetime incidence of 7% to 11% in the US, although the incidence is increasing. " + G17,
     janis="SCC is second most common skin cancer after BCC. Estimated to be 700,000 cases annually in the United States; 20% of nonmelanoma skin cancer. " + J20,
     tags=(GR, JA20, MI13))

card("Cutaneous squamous cell carcinoma originates from epidermal {{c1::keratinocytes}} or adnexal structures such as pilosebaceous units or eccrine glands.",
     grabb="SCC originates from epidermal keratinocytes or adnexal structures, such as the pilosebaceous units or eccrine glands. " + G17,
     janis="SCCs arise from the Malpighian or basal layer of epidermis. " + J20,
     tags=(GR, JA20))

card("Janis reports squamous cell carcinoma accounts for {{c1::20%}} of nonmelanoma skin cancer, at about {{c2::700,000}} cases annually in the United States.",
     janis="Estimated to be 700,000 cases annually in the United States; 20% of nonmelanoma skin cancer. " + J20,
     mich="Roughly 700,000 new cases annually in the United States. " + M13,
     tags=(JA20, MI13))

card("{{c1::Fifty-five percent}} of cutaneous squamous cell carcinomas present on the sun-exposed head and neck.",
     grabb="Fifty-five percent of cutaneous SCCs present on the sun-exposed head and neck, such as the scalp, face, and neck. " + G17,
     tags=(GR,))

card("After the head and neck, common squamous cell carcinoma sites are the extensor surfaces of the hands and forearms ({{c1::18%}}) and the legs ({{c2::13%}}).",
     grabb="Extensor surfaces of the hands and forearms (18%) and the legs (13%) are also common sites. " + G17,
     tags=(GR,))

card("Squamous cell carcinoma accounts for {{c1::60%}} of all tumors of the external ear.",
     janis="60% of all tumors of external ear. " + J20,
     tags=(JA20, BR("Skin")))

card("Most squamous cell carcinoma-related deaths result from {{c1::ear}} lesions.",
     janis="NOTE: Most SCC-related deaths result from ear lesions. " + J20,
     tags=(JA20, BR("Skin")))

# ---------- ACTINIC KERATOSIS ----------
card("{{c1::Actinic keratosis}} is a precancerous, intradermal precursor to squamous cell carcinoma.",
     grabb="Actinic keratosis (AK) is considered a precancerous, intradermal precursor to SCC. " + G17,
     mich="Actinic keratoses (AKs, or solar keratoses): histologically resembles SCC in situ (pre-malignant). Most common pre-malignant skin lesion. " + M14,
     tags=(GR, JA20, MI13, MI14, RV24))

card("Actinic keratosis presents as rough {{c1::erythematous}} papules in sun-exposed areas such as the helices of the ear, upper forehead, nasal bridge, and scalp.",
     grabb="AK presents as rough erythematous papules in sun-exposed areas, such as the helices of the ear, upper forehead, nasal bridge, and exposed scalp. " + G17,
     tags=(GR, MI14, RV24))

card("Grabb gives the risk of actinic keratosis transformation to squamous cell carcinoma as {{c1::0.60%}} at 1 year and {{c2::2.57%}} at 4 years.",
     grabb="The risk of transformation to SCC (in situ or invasive) is 0.60% at 1 year or 2.57% at 4 years. " + G17,
     mich="AK is considered a precursor lesion; up to 5% progress to SCC. " + M13,
     extra="[GRABB: 0.60% at 1 year, 2.57% at 4 years; MICHIGAN: up to 5%; MICHIGAN Ch. 14: 5%-20%; REVIEW OF PRS: 10%-20% over 10 years &mdash; use Grabb for boards.]",
     tags=(GR, MI13, MI14, RV24, NR("Skin")))

card("Approximately {{c1::65%}} of squamous cell carcinomas and {{c2::36%}} of basal cell carcinomas arise from actinic keratosis.",
     grabb="Approximately 65% of SCC and 36% of BCC arise from AK, suggesting the lesions are intimately related. " + G17,
     mich="65% of all SCC arise from sites of AKs. 36% of BCCs originate from the area of previously diagnosed actinic keratosis, but have distinct cells of origin. " + M13,
     tags=(GR, MI13, BR("Skin")))

card("Actinic keratosis lesions have a high probability of {{c1::spontaneous resorption}} and are typically treated with {{c2::cryotherapy}}.",
     grabb="AK lesions do have a high probability of spontaneous resorption and are typically treated with cryotherapy. " + G17,
     mich="Treatment: Imiquimod 5% (Aldara) or 5-fluorouracil, cryotherapy, topical tretinoin. " + M14,
     tags=(GR, MI14, RV24))

card("Actinic {{c1::cheilitis}} is the aggressive form of actinic keratosis involving the lips.",
     mich="Actinic chelitis (aggressive form involving lips). Histologically characterized by dyskeratosis, atypia in basal layer of epidermis. " + M14,
     tags=(MI14, BR("Skin")))

# ---------- SCC IN SITU / BOWEN ----------
card("Squamous cell carcinoma in situ is also called {{c1::Bowen disease}} and is a flat, scaling, pink lesion.",
     grabb="SCC in situ, or Bowen disease, is a flat, scaling, pink lesion that remains entirely in the dermis. " + G17,
     janis="Bowen's disease demonstrates in situ full-thickness cytologic atypia of keratinocytes with normal basal cells. Erythematous plaque with sharp borders and slight scaling. " + J20,
     extra="[VERIFY: Grabb states Bowen disease &quot;remains entirely in the dermis&quot;; carcinoma in situ by definition remains within the epidermis.]",
     tags=(GR, JA20, MI13, NR("Skin")))

card("Grabb reports squamous cell carcinoma in situ has a {{c1::3% to 11%}} chance of transformation into an invasive component.",
     grabb="SCC in situ has a 3% to 11% chance of transformation into its invasive component. " + G17,
     janis="In general, 10% malignant transformation. " + J20,
     extra="[GRABB: 3%-11%; JANIS: 10% &mdash; use Grabb for boards.]",
     tags=(GR, JA20))

card("Bowen disease demonstrates {{c1::full-thickness}} cytologic atypia of keratinocytes with {{c2::normal}} basal cells.",
     janis="Bowen's disease demonstrates in situ full-thickness cytologic atypia of keratinocytes with normal basal cells. " + J20,
     mich="Bowen's disease (SCC in situ) exhibits full-thickness cytologic atypia of the keratinocytes. " + M13,
     tags=(JA20, MI13))

card("{{c1::Erythroplasia of Queyrat}} is Bowen disease of the glans penis, vulva, or oral mucosa.",
     grabb="SCC in situ in the glans of the penis was described by Queryat in 1911. " + G17,
     janis="Erythroplasia of Queyrat: Bowen's disease of the glans penis, vulva, or oral mucosa; malignant transformation in 30%. " + J20,
     mich="Erythroplasia of Queyrat is SCC in situ of the glans penis. " + M13,
     tags=(GR, JA20, MI13, BR("Skin")))

card("Erythroplasia of Queyrat differs from Bowen disease in that {{c1::30%}} develop an invasive component; among those, {{c2::20%}} become metastatic.",
     grabb="Erythroplasia of Queryat differs from Bowen disease as 30% develop an invasive component. Among those with an invasive component, 20% can become metastatic. " + G17,
     janis="Erythroplasia of Queyrat: malignant transformation in 30%. " + J20,
     tags=(GR, JA20, BR("Skin")))

card("Squamous cell carcinoma in situ of the glans penis was described by {{c1::Queyrat}} in 1911.",
     grabb="SCC in situ in the glans of the penis was described by Queryat in 1911. " + G17,
     tags=(GR, LM("Skin")))

card("{{c1::Leukoplakia}} is the most common premalignant lesion of oral mucosa, with malignant transformation in {{c2::15%}}.",
     janis="Leukoplakia: Most common premalignant lesion of oral mucosa. Mucosal changes with white patch. Malignant transformation in 15%. " + J20,
     mich="Leukoplakia presents as a white patch on oral or other mucosa. Malignant transformation occurs in 15%. " + M13,
     tags=(JA20, MI13, MI14, BR("Skin")))

card("Leukoplakia is a white plaque on stratified squamous epithelium that {{c1::cannot be wiped away}} and is associated with alcohol or tobacco irritation.",
     mich="Associated with chronic inflammation/irritation (alcohol or tobacco). White plaque exists on stratified squamous epithelium; cannot be wiped away. Treatment: removal of irritant, biopsy may be warranted. " + M14,
     tags=(MI14,))

card("A {{c1::cutaneous horn}} is a well-circumscribed hyperkeratotic cone requiring {{c2::excisional biopsy}} with careful evaluation of the lesion base.",
     mich="Cutaneous horn: well-circumscribed cone with hyperkeratotic features. Resemble actinic keratoses; must be distinguished from squamous cell carcinoma. Treatment: excisional biopsy with careful evaluation of lesion base. " + M14,
     tags=(MI14, BR("Skin")))

card("{{c1::Verruca vulgaris}}, the common wart, is caused by {{c2::human papillomavirus}} and arises from the stratum granulosum.",
     mich="Common wart: caused by human papillomavirus (HPV). Scaly, rough appearance with a cap of friable keratotic material. Lesions arise from stratum granulosum. " + M14,
     tags=(MI14,))

# ---------- MARJOLIN ULCER ----------
card("Squamous cell carcinoma arising from a burn wound was first described by {{c1::Marjolin}} in {{c2::1828}}.",
     grabb="SCC from a burn wound was first described by Marjolin in 1828. " + G17,
     tags=(GR, LM("Skin"), BR("Skin")))

card("Marjolin ulcer most frequently presents in the {{c1::lower extremity}} with induration, elevation, weeping, and ulceration at an existing scar or ulcer.",
     grabb="Marjolin ulcer most frequently presents in the lower extremity, with induration, elevation, weeping, and ulceration at an existing scar or ulcer. " + G17,
     tags=(GR, JA20, MI13))

card("Besides burn wounds, Marjolin ulcer is associated with {{c1::venous stasis ulcers}}, arterial ulcers, {{c1::osteomyelitis}}, {{c1::pressure ulcers}}, and fistulas.",
     grabb="Although the majority of cases are burn wounds, Marjolin ulcer has been associated with venous stasis ulcers, arterial ulcers, osteomyelitis, pressure ulcers, and fistulas. " + G17,
     mich="Arise from chronic wounds (burn, pressure ulcer, fistula, osteomyelitis tracks). Commonly metastasize to lymph nodes. " + M13,
     tags=(GR, MI13))

card("Grabb reports the average latency from initial wound to diagnosis of Marjolin ulcer is {{c1::29 years}}.",
     grabb="The average latency from the initial wound to a diagnosis is 29 years. " + G17,
     janis="Latency period is proportional to age of injury, but average interim is 32.5 years. " + J20,
     extra="[GRABB: 29 years; JANIS: 32.5 years &mdash; use Grabb for boards.]",
     tags=(GR, JA20, NR("Skin")))

card("In Marjolin ulcer, up to {{c1::32%}} of patients have lymph node disease on presentation and {{c2::27%}} have distant metastasis.",
     grabb="There is a high rate of metastasis; up to 32% of patients have a disease in lymph nodes on presentation, and 27% have distant metastasis to the liver, lungs, brain, and bones. " + G17,
     tags=(GR, BR("Skin")))

card("Janis reports burn scars have a {{c1::2%}} lifetime malignant degeneration potential.",
     janis="Burn scars have 2% lifetime malignant degeneration potential. " + J20,
     tags=(JA20, BR("Skin")))

# ---------- SCC RISK FACTORS ----------
card("For squamous cell carcinoma, {{c1::cumulative}} UV radiation exposure is the key risk factor, along with fair skin (Fitzpatrick 1 and 2).",
     grabb="Cumulative UV radiation exposure (exposure to UV as a child or outdoor occupations), fair skin (Fitzpatrick 1 and 2), HPV (18, 6, 11), and immunosuppression (organ transplantation) are risk factors for developing SCC. " + G17,
     janis="Sun exposure: Cumulative exposure strongly correlated to SCC. " + J20,
     tags=(GR, JA20, MI13))

card("Grabb lists human papillomavirus subtypes {{c1::18, 6, and 11}} as risk factors for squamous cell carcinoma.",
     grabb="HPV (18, 6, 11) are risk factors for developing SCC. " + G17,
     tags=(GR,))

card("Janis reports a {{c1::253-fold}} increased risk for squamous cell carcinoma in {{c2::renal transplant}} patients.",
     janis="Immunosuppression: 253-fold increased risk for SCC in renal transplant patients, more aggressive SCC in these patients because of greater number of tumors and/or tumor behavior. " + J20,
     tags=(JA20, BR("Skin")))

card("In immunosuppressed transplant and AIDS patients the ratio of squamous cell carcinoma to basal cell carcinoma reverses to {{c1::2:1}}.",
     mich="Impaired immunity: immunosuppression for transplants and AIDS. Ratio of SCC to BCC in these patients is 2:1. " + M13,
     tags=(MI13, BR("Skin")))

card("{{c1::PUVA}} (psoralen and ultraviolet A) therapy for psoriasis is a risk factor for squamous cell carcinoma.",
     janis="Psoralen and ultraviolet A light (PUVA) for psoriasis treatment. " + J20,
     mich="Long-term exposure to psoralens and UVA therapy (i.e., PUVA therapy for psoriasis). " + M13,
     tags=(JA20, MI13))

card("Rare inherited conditions increasing squamous cell carcinoma risk include {{c1::albinism}} and {{c1::xeroderma pigmentosum}}.",
     grabb="Other rare inherited conditions, such as albinism and xeroderma pigmentosum, also significantly increase risk. " + G17,
     tags=(GR,))

card("Patients with skin of color may present with squamous cell carcinoma in {{c1::sun-protected}} sites and areas of chronic inflammation such as scars.",
     grabb="There is increasing awareness that patients with skin color may present with SCC in sun-protected sites and areas of chronic inflammation, such as scars. " + G17,
     tags=(GR, BR("Skin")))

# ---------- SCC PRESENTATION ----------
card("Classically, cutaneous squamous cell carcinoma presents with a {{c1::nonhealing wound}}, hyperkeratosis, crusting, and erosions.",
     grabb="Classically, cutaneous SCC presents with a nonhealing wound, hyperkeratosis, crusting, and erosions. " + G17,
     tags=(GR,))

card("Squamous cell carcinoma of the genital region is often associated with {{c1::human papillomavirus}} and presents as a new or enlarging wart-like growth.",
     grabb="SCC of the genital region is often associated with HPV and presents as a new or enlarging wart-like growth. " + G17,
     tags=(GR,))

card("Squamous cell carcinoma can be more aggressive in the {{c1::ears}}, {{c1::lips}}, and {{c1::mucosa}}.",
     grabb="SCC can be more aggressive in the ears, lips, and mucosa. " + G17,
     tags=(GR,))

card("Paresthesia and pain in squamous cell carcinoma represent a {{c1::perineural invasive}} component and upstage the lesion to {{c2::T3}}.",
     grabb="Paresthesia and pain represent a perineural invasive component and upstages the lesion to T3. " + G17,
     tags=(GR, BR("Skin")))

card("{{c1::Well}}-differentiated squamous cell carcinoma appears as thick, scaly papules and plaques.",
     grabb="Well-differentiated lesions appear as thick, scaly papules and plaques. " + G17,
     tags=(GR,))

card("{{c1::Poorly}} differentiated squamous cell carcinoma lesions are soft, ulcerated, nonscaly, or hemorrhagic.",
     grabb="Poorly differentiated lesions are soft, ulcerated, nonscaly, or hemorrhagic. " + G17,
     tags=(GR,))

card("If nodal disease is clinically suspected in squamous cell carcinoma, the lymph nodes require {{c1::fine-needle aspiration}} with accompanying imaging.",
     grabb="If nodal disease is clinically suspected, the lymph nodes require fine-needle aspiration with accompanying imaging. " + G17,
     mich="FNA: confirm spread of SCC to palpable lymph node. " + M13,
     tags=(GR, MI13))

# ---------- SCC TYPES ----------
card("{{c1::Verrucous}} squamous cell carcinoma is exophytic, slow growing, common on palms and soles, and less likely to metastasize.",
     janis="Verrucous: Exophytic and slow growing. Common on palms and soles. Less likely to metastasize. " + J20,
     mich="Verrucous SCC: slow-growing, exophytic, and less likely to metastasize. " + M13,
     tags=(JA20, MI13, PE7))

card("{{c1::Ulcerative}} squamous cell carcinoma is aggressive with raised borders and central ulceration, and commonly metastasizes to regional lymph nodes.",
     janis="Ulcerative: Aggressive with raised borders and central ulceration. Commonly metastasizes to regional lymph nodes. " + J20,
     mich="Ulcerative SCC has very aggressive growth characteristics, raised borders, and central ulceration. " + M13,
     tags=(JA20, MI13))

card("Michigan reports {{c1::&lt;50%}} 5-year survival if ulcerative squamous cell carcinoma spreads to lymph nodes in the head and neck.",
     mich="&lt;50% 5-year survival if spread to lymph nodes in the head and neck. " + M13,
     tags=(MI13,))

card("{{c1::Subungual}} squamous cell carcinoma presents as erythema, swelling, and localized pain followed by nodularity and ulceration.",
     janis="Subungual: Squamous changes involving the nail bed. Presents as erythema, swelling, and localized pain followed by nodularity and ulceration. " + J20,
     tags=(JA20,))

card("Squamous cell carcinoma tumor {{c1::grade}} is the degree of cellular differentiation, measuring the ratio of atypical pleomorphic and anaplastic cells to normal epithelium.",
     janis="Tumor grade is the degree of cellular differentiation and measures the ratio of atypical pleomorphic and anaplastic cells to the normal epithelium. " + J20,
     tags=(JA20,))

# ---------- SCC STAGING & METASTASIS ----------
card("There is {{c1::no universally accepted}} staging criterion for cutaneous squamous cell carcinoma.",
     grabb="There is no universally accepted staging criteria for cutaneous SCC. National consensus guidelines categorize cutaneous SCC into low risk, high risk, and very high risk. " + G17,
     tags=(GR,))

card("National consensus guidelines categorize cutaneous squamous cell carcinoma into {{c1::low risk}}, {{c1::high risk}}, and {{c1::very high risk}}.",
     grabb="National consensus guidelines categorize cutaneous SCC into low risk, high risk, and very high risk. The intention is to provide direct management, rather than providing prognostic information. " + G17,
     tags=(GR,))

card("Beginning in {{c1::2022}}, national consensus guidelines added a {{c2::very high risk}} category for cutaneous squamous cell carcinoma.",
     grabb="Beginning in 2022, national consensus guidelines added an additional very high risk category. " + G17,
     tags=(GR,))

card("In cutaneous squamous cell carcinoma, high-risk lesions carry elevated risk of {{c1::local recurrence}}; very-high-risk lesions add {{c2::metastasis}}.",
     grabb="High-risk lesions indicate an elevated risk of local recurrence. The very-high-risk group has an elevated risk of local recurrence and metastasis. " + G17,
     tags=(GR,))

card("The overall incidence of metastasis in cutaneous squamous cell carcinoma is {{c1::5%}}.",
     grabb="While the overall incidence is low (5%), the absolute number of metastatic SCC is increasing, and overall survival decreased compared to local disease. " + G17,
     janis="Metastasis from primary lesion: 2-5% on trunk; 10-20% on face/extremity. " + J20,
     tags=(GR, JA20))

card("Janis reports squamous cell carcinoma metastasis from the primary lesion in {{c1::2-5%}} on the trunk and {{c2::10-20%}} on the face or extremity.",
     janis="Metastasis from primary lesion: 2-5% on trunk; 10-20% on face/extremity. " + J20,
     tags=(JA20,))

card("The {{c1::7th}} edition of the AJCC first included cutaneous squamous cell carcinoma-specific staging by size and additional risk factors.",
     grabb="The 7th edition American Joint Committee on Cancer (AJCC) first included cutaneous SCC-specific staging by size and additional risk factors, such as depth, degree of differentiation, anatomic location, invasion of nerves, and involvement of underlying skeletal structures. " + G17,
     tags=(GR,))

card("The {{c1::Brigham and Women's Hospital}} staging system attempted to improve on AJCC 7th edition because of poor stratification among stage groups.",
     grabb="The Brigham and Women's Hospital (BWH) attempted to improve on the AJCC 7th edition because of poor stratification among stage groups. " + G17,
     tags=(GR, BR("Skin")))

card("The {{c1::8th}} edition AJCC incorporated features of the Brigham and Women's system but only stages {{c2::head and neck}} cutaneous squamous cell carcinoma.",
     grabb="The 8th edition of the AJCC incorporated features of the BWH, but only consists of staging for the head and neck. " + G17,
     tags=(GR, BR("Skin")))

card("Nodal disease not detected on physical examination may be identified in up to {{c1::21%}} of high-risk cutaneous squamous cell carcinoma patients.",
     grabb="Nodal disease not detected on physical examination may be identified in up to 21% of patients in high-risk cohorts. " + G17,
     tags=(GR,))

card("Sentinel lymph node biopsy is recommended before excision in {{c1::very high-risk}} cutaneous squamous cell carcinomas that are recurrent or have multiple high-risk factors.",
     grabb="National consensus guidelines recommend sentinel lymph node biopsy (SLNB) before the time of excision in very high-risk cancers that are recurrent or have multiple high-risk factors, despite a negative nodal basin exam. " + G17,
     mich="SLN biopsy: considered for high-risk SCC without palpable nodes (controversial). " + M13,
     tags=(GR, JA20, MI13))

card("Predictors of squamous cell carcinoma recurrence by differentiation are {{c1::7%}} well differentiated, {{c2::23%}} moderately differentiated, and {{c3::28%}} poorly differentiated.",
     janis="Well differentiated: 7% recurrence. Moderately differentiated: 23% recurrence. Poorly differentiated: 28% recurrence. " + J20,
     addl="Landmark: Rowe DE, Carroll RJ, Day CL Jr. Prognostic factors for local recurrence, metastasis, and survival rates in squamous cell carcinoma of the skin, ear, and lip. J Am Acad Dermatol. 1992;26(6):976-990. (PMID 1607418)",
     tags=(JA20, LM("Skin")))

card("All recurrent squamous cell carcinomas should be considered to have {{c1::perineural invasion}} until proven otherwise.",
     janis="CAUTION: All recurrent SCCs should be considered to have perineural invasion until proven otherwise. " + J20,
     tags=(JA20, BR("Skin")))

card("Squamous cell carcinomas that penetrate the dermis or are thicker than {{c1::8 mm}} are associated with high risk for death.",
     janis="Tumors that penetrate dermis or are thicker than 8 mm are associated with high risk for death. " + J20,
     tags=(JA20, BR("Skin")))

card("Janis reports the risk of any second squamous cell carcinoma is approximately {{c1::18%}} at 3 years and {{c2::30%}} at 5 years.",
     janis="The estimated risk for any second SCC is estimated to be approximately 18% at 3 years and 30% at 5 years. " + J20,
     tags=(JA20,))

card("Distant metastasis of squamous cell carcinoma occurs by {{c1::hematogenous}} dissemination, most commonly to the lungs, liver, brain, skin, or bone.",
     janis="Distant metastasis occurs by hematogenous dissemination most commonly to the lungs, liver brain, skin, or bone. " + J20,
     tags=(JA20,))

# ---------- SCC TREATMENT ----------
card("Standard low-risk cutaneous squamous cell carcinoma can be treated with a {{c1::4- to 6-mm}} margin down to the {{c2::subcutaneous fat}}.",
     grabb="Regarding excision, standard low-risk cutaneous SCC can be treated with 4- to 6-mm margin down to the subcutaneous fat. " + G17,
     janis="Generally, 4-6 mm margins are recommended. " + J20,
     addl="Landmark: Brodland DG, Zitelli JA. Surgical margins for excision of primary cutaneous squamous cell carcinoma. J Am Acad Dermatol. 1992;27(2 Pt 1):241-248. (PMID 1430364)",
     tags=(GR, JA20, MI13, LM("Skin")))

card("For high-risk and very high-risk cutaneous squamous cell carcinoma, a margin {{c1::&gt;6 mm}} should be taken.",
     grabb="For high-risk and very high-risk cutaneous SCC, a margin &gt;6 mm should be taken. " + G17,
     tags=(GR,))

card("When Mohs excision is unavailable for squamous cell carcinoma, standard excision of {{c1::6 to 10 mm}} peripherally should be considered.",
     grabb="When possible, standard excision of 6 to 10 mm peripherally should be considered if Mohs excision is unavailable. " + G17,
     tags=(GR,))

card("Janis recommends {{c1::&gt;4 mm}} margins for squamous cell carcinoma smaller than 2 cm, grade 1, low-risk region, depth to dermis.",
     janis="For smaller than 2 cm, grade 1, low-risk region, depth to dermis: &gt;4 mm margins. " + J20,
     mich="If &lt;2 cm, low grade and extends to dermis, 4-mm margin. " + M13,
     tags=(JA20, MI13))

card("Janis recommends {{c1::6 mm}} margins for squamous cell carcinoma larger than 2 cm, grade 2-4, high-risk region, or depth to subcutaneous fat.",
     janis="For larger than 2 cm, grade 2, 3, or 4, high-risk region, depth to subcutaneous fat: 6 mm margins. " + J20,
     mich="If &gt;2 cm, grade 2 to 4, high risk or extension into fat, 6-mm margin. " + M13,
     tags=(JA20, MI13))

card("Mohs excision has {{c1::lower}} recurrence rates than standard excision for both primary and recurrent squamous cell carcinoma of the head and neck.",
     grabb="Mohs excision has lower recurrence rates for both primary and recurrent SCC than standard excision for SCC of the head and neck. " + G17,
     janis="5-year recurrence rate for primary cutaneous SCC is 3.1% (versus 8.1% for surgical excision, and 10% for RT). " + J20,
     addl="Landmark: Rowe DE, Carroll RJ, Day CL Jr. J Am Acad Dermatol. 1992;26(6):976-990. (PMID 1607418)",
     tags=(GR, JA20, LM("Skin")))

card("The 5-year recurrence rate for primary cutaneous squamous cell carcinoma is {{c1::3.1%}} after Mohs, {{c2::8.1%}} after surgical excision, and {{c3::10%}} after radiotherapy.",
     janis="5-year recurrence rate for primary cutaneous SCC is 3.1% (versus 8.1% for surgical excision, and 10% for RT). " + J20,
     tags=(JA20, BR("Skin")))

card("Janis reports Mohs micrographic surgery has a {{c1::95%}} cure rate for primary squamous cell carcinoma.",
     janis="Mohs micrographic surgery: 95% cure rate for primary SCC. Lower recurrence rates with tissue preservation. " + J20,
     mich="Mohs surgery: highest cure rate for SCC, 94% to 99%. " + M13,
     tags=(JA20, MI13))

card("In squamous cell carcinoma, reconstruction with flaps or extensive undermining should be {{c1::avoided}} until clear margins are obtained.",
     grabb="Reconstruction with flaps or extensive undermining should be avoided until clear margins are obtained. Furthermore, reconstruction should be delayed if SLNB is considered. Temporary dressings and grafts are acceptable. " + G17,
     mich="Should you undermine the wound arising from excision of a suspected malignant skin lesion to facilitate wound closure? No. It will permit spread of malignancy. " + M13,
     tags=(GR, MI13, BR("Skin")))

card("Most frequently used topical treatments for squamous cell carcinoma are {{c1::5-fluorouracil}}, {{c1::imiquimod}}, and {{c1::trichloroacetic acid}}.",
     grabb="Most frequently used topical treatments include 5-fluorouracil, imiquimod, and trichloroacetic acid. Topical treatments are useful in HPV-associated, multifocal, cutaneous SCC. " + G17,
     tags=(GR,))

card("Janis reports the cure rate for primary radiotherapy in squamous cell carcinoma is {{c1::90%}}.",
     janis="Cure rate for primary RT is 90%. Reserved for debilitated patients who are poor surgical candidates, adjuvant therapy in late-stage large tumors, and recurrent tumors requiring multimodal therapy. " + J20,
     tags=(JA20,))

card("Imiquimod for squamous cell carcinoma in situ has initial clearance rates of {{c1::70-100%}}, higher than 5-fluorouracil's {{c2::27-93%}}.",
     janis="Imiquimod is effective for treating patients with SCC in situ. High rates of initial clearance, 70-100%, and low rates of recurrence. 5-FU clearance rates tend to be lower than topical imiquimod and vary between 27 and 93%. " + J20,
     tags=(JA20,))

card("{{c1::Cetuximab}} showed tumor regression in a phase II study of unresectable cutaneous squamous cell carcinoma with a low toxicity profile.",
     janis="Cetuximab shown to have tumor regression in one phase II study; low toxicity profile. " + J20,
     addl="Landmark: Maubec E, et al. Phase II study of cetuximab as first-line single-drug therapy in patients with unresectable squamous cell carcinoma of the skin. J Clin Oncol. 2011;29(25):3419-3426. (PMID 21810686)",
     tags=(JA20, LM("Skin")))

card("Elective lymph node dissection in squamous cell carcinoma is indicated for tumor extending to the {{c1::parotid capsule}} or a contiguous nodal drainage basin.",
     janis="Elective lymph node dissection (ELND) involves removal of clinically negative nodes from a nodal basin. Technique is indicated for tumor extending to parotid capsule or contiguous nodal drainage basin. " + J20,
     mich="ELND: indicated for a tumor extending down to parotid capsule or a large lesion contiguous with a draining nodal basin. " + M13,
     tags=(JA20, MI13))

card("In patients with a history of squamous cell carcinoma, {{c1::13% to 50%}} will develop another squamous cell carcinoma within {{c2::5 years}}.",
     grabb="In patients with a history of SCC, 13% to 50% of patients will develop another SCC in 5 years. " + G17,
     tags=(GR,))

card("Squamous cell carcinoma surveillance is every {{c1::3 to 12 months}} for the first 2 years, then every 6 to 12 months for 3 years, then annually for life.",
     grabb="Exam is necessary for every 3 to 12 months in the first 2 years, then every 6 to 12 months for 3 years, and annually for life. " + G17,
     janis="Local disease: H&amp;P, skin and nodal examinations every 3-6 months for 2 years, then every 6-12 months for 3 years, then yearly. " + J20,
     tags=(GR, JA20))

card("Squamous cell carcinoma commonly affects the {{c1::lower lip}} and {{c2::upper eyelid}}, whereas basal cell carcinoma characteristically affects the upper lip and lower eyelid.",
     mich="PEARL: SCC commonly affects the lower lip and upper eyelid; BCC characteristically affects the upper lip and lower eyelid. " + M13,
     tags=(MI13, BR("Skin")))

if __name__ == "__main__":
    print(len(ROWS), "cards in section 4")
