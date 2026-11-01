# -*- coding: utf-8 -*-
"""Grabb ch17 — Section 2: common benign cutaneous tumors and lesions."""
from ch17_assets import *

G17 = "[Grabb Ch. 17]"
J20 = "[Janis Ch. 20]"
M14 = "[Michigan Ch. 14]"
M13 = "[Michigan Ch. 13]"

# ---------- SEBORRHEIC KERATOSIS ----------
card("{{c1::Seborrheic keratosis}} is the most common benign pigmented neoplasm found in elderly individuals.",
     grabb="Seborrheic keratosis is the most common benign pigmented neoplasm found in elderly individuals. " + G17 + "<br>" + FIG173,
     tags=(GR, MI14, RV24))

card("Seborrheic keratosis derives from the {{c1::basal layer}} of the epidermis and consists of {{c2::keratinocytes}}.",
     grabb="It derives from the basal layer of the epidermis and consists of keratinocytes. " + G17 + "<br>" + FIG173,
     mich="Derived from basal layer of epidermis. Cystic inclusions of keratinous material. " + M14,
     tags=(GR, MI14))

card("Seborrheic keratoses present as multiple yellow to brown raised lesions with a {{c1::&quot;stuck on&quot;}}, waxy appearance.",
     grabb="They present as multiple yellow to brown, raised lesions with a &quot;stuck on,&quot; waxy appearance. " + G17 + "<br>" + FIG173,
     tags=(GR, MI14, RV24))

card("Seborrheic keratoses can occur anywhere but are generally found on the {{c1::face}} or {{c1::upper trunk}}.",
     grabb="The lesions can occur anywhere but are generally found in the face or upper trunk. " + G17,
     mich="Anatomic location: head, neck, and trunk. " + M14,
     tags=(GR, MI14))

card("The {{c1::Leser-Trelat}} sign is abrupt eruption of seborrheic keratoses in a patient with malignancy, usually {{c2::adenocarcinoma of the stomach}}.",
     grabb="Leser-Trelat sign is a paraneoplastic phenomenon where there is an abrupt eruption of seborrheic keratosis in a patient with malignancy, usually adenocarcinoma of the stomach. " + G17,
     extra="A paraneoplastic phenomenon &mdash; classic board association.",
     tags=(GR, RV24, BR("Skin")))

card("Treatment of seborrheic keratosis is {{c1::not necessary}}; options include excision, shave excision, cryosurgery, curettage, electrodesiccation, or laser ablation.",
     grabb="Treatment of seborrheic keratosis is not necessary. Other options include surgical excision, shave excision, cryosurgery, curettage, electrodesiccation, or laser ablation. " + G17,
     tags=(GR, MI14))

card("Seborrheic keratosis is a benign pigmented lesion that can {{c1::mimic melanoma}}.",
     janis="TIP: Seborrheic keratosis can mimic melanoma. Multiple, variously colored, raised verrucous papules, most commonly found on trunk. " + J20,
     tags=(JA20, GR))

# ---------- SEBACEOUS HYPERPLASIA ----------
card("{{c1::Sebaceous hyperplasia}} is a benign condition of the sebaceous glands arising in middle-aged or older adults.",
     grabb="Sebaceous hyperplasia is a benign condition of the sebaceous glands that arises in middle-aged or older adults. " + G17,
     tags=(GR,))

card("Sebaceous hyperplasia presents as small, smooth, pale yellow or white bumps on the {{c1::forehead}}, {{c1::cheeks}}, or near hair follicles.",
     grabb="These lesions present as small, smooth, pale yellow or white bumps on the forehead, cheeks, or near hair follicles. " + G17,
     tags=(GR,))

card("Sebaceous hyperplasia lesions may appear as an umbilicated dome or have multiple lobules ranging from {{c1::1 to 4 mm}} in diameter.",
     grabb="They may appear as an umbilicated dome or have multiple lobules ranging from 1 to 4 mm in diameter. " + G17,
     tags=(GR,))

card("Histologically, sebaceous hyperplasia consists of mature {{c1::sebaceous lobules}} gathered around a central {{c2::duct}}.",
     grabb="Histologically, they consist of mature sebaceous lobules gathered around a central duct. " + G17,
     tags=(GR,))

card("Sebaceous hyperplasia is stable in size, yellow, without ulceration, and has vessels only {{c1::between lobules}}.",
     grabb="Sebaceous hyperplasia is stable in size, has a yellow appearance, does not have ulceration, and has vessels only between lobules. " + G17,
     extra="Contrast with basal cell carcinoma: grows, red or pink, may ulcerate centrally, disorganized vascularity.",
     tags=(GR,))

card("Unlike sebaceous hyperplasia, basal cell carcinoma tends to {{c1::grow}}, is red or pink, may ulcerate centrally, and has {{c2::disorganized}} vascularity.",
     grabb="BCC tends to grow, is red or pink in color, may have central ulceration, and has disorganized vascularity. " + G17,
     tags=(GR, BR("Skin")))

card("Sebaceous hyperplasia is treated only for cosmetic concerns, with shave excision, cryotherapy, lasers, or topical {{c1::retinoids}} to reduce sebum.",
     grabb="No treatment is necessary unless there are cosmetic concerns. Treatment options include shave excision, cryotherapy, lasers, or topical retinoids to reduce sebum production. " + G17,
     tags=(GR,))

# ---------- DERMATOFIBROMA ----------
card("{{c1::Dermatofibroma}} is also known as superficial benign fibrous histiocytoma.",
     grabb="Dermatofibroma, also known as superficial benign fibrous histiocytoma, is a common lower-extremity lesion. " + G17,
     tags=(GR,))

card("Dermatofibroma is a common {{c1::lower-extremity}} lesion presenting as a firm, round or oval nodule ranging from tan to red brown.",
     grabb="A common lower-extremity lesion that presents as a firm, round- or oval-shaped nodule of the skin ranging from tan to red brown. " + G17,
     tags=(GR,))

card("Dermatofibromas are more common in {{c1::women}} and present between the ages of {{c2::20 and 50}} years.",
     grabb="They are more common in women and present between the ages of 20 and 50 years. " + G17,
     tags=(GR,))

card("The cause of dermatofibroma is unknown, but {{c1::trauma}} or {{c1::insect bites}} are possible triggers.",
     grabb="The cause is unknown, but trauma or insect bites have been known to be possible triggers. " + G17,
     tags=(GR,))

# ---------- PYOGENIC GRANULOMA ----------
card("Pyogenic granuloma is also known as {{c1::lobular capillary hemangioma}}.",
     grabb="Pyogenic granuloma, also known as lobular capillary hemangioma, is a common benign vascular lesion. " + G17,
     tags=(GR,))

card("Pyogenic granuloma is characterized by rapidly growing, {{c1::friable}}, red to violaceous nodules.",
     grabb="A common benign vascular lesion characterized by rapidly growing, friable, red to violaceous nodules. " + G17,
     janis="Short development course of days to weeks; commonly occurs at site after minor trauma; raised with surrounding inflammation; painless. " + J20,
     tags=(GR, JA20))

card("Pyogenic granulomas commonly appear on the {{c1::head}}, {{c1::neck}}, {{c1::fingers}}, and {{c1::oral mucosa}}.",
     grabb="They commonly appear on the head, neck, fingers, and oral mucosa. " + G17,
     janis="Most common on hands and around mouth. " + J20,
     tags=(GR, JA20))

card("Pyogenic granulomas are common in oral mucosa during {{c1::pregnancy}}.",
     grabb="They are common in oral mucosa during pregnancy. " + G17,
     tags=(GR,))

card("Topical or oral {{c1::beta blockers}} have been effective for pyogenic granuloma in young children.",
     grabb="Topical or oral beta blockers have been effective in young children. " + G17,
     tags=(GR,))

card("Biopsy of a pyogenic granuloma is necessary to rule out {{c1::basal cell carcinoma}} or {{c1::malignant melanoma}}.",
     grabb="Biopsy is necessary to rule out lesions with similar appearances, such as BCC or malignant melanoma. " + G17,
     tags=(GR, BR("Skin")))

# ---------- CHERRY ANGIOMA ----------
card("Cherry angiomas are also known as {{c1::Campbell de Morgan}} spots.",
     grabb="Cherry angiomas, also known as Campbell de Morgan spots, are common benign vascular lesions that appear with increasing age. " + G17,
     tags=(GR,))

card("Cherry angiomas appear as red or purple, dome-shaped {{c1::compressible}} papules on the trunk, arms, and legs.",
     grabb="Typically appearing as red or purple, dome-shaped compressible papules on the skin, they are found on the trunk, arms, and legs. " + G17,
     tags=(GR,))

card("Cherry angiomas {{c1::blanch}} with pressure and may bleed with trauma and friction.",
     grabb="They blanch with pressure and may bleed with trauma and friction. Laser ablation or electrodessication is an effective therapy. " + G17,
     tags=(GR,))

# ---------- ACROCHORDON ----------
card("{{c1::Acrochordons}}, or skin tags, are pedunculated benign neoplasms commonly localized in skin folds.",
     grabb="Acrochordon, or skin tags, are very common, pedunculated benign neoplasms commonly localized in skin folds. " + G17,
     tags=(GR,))

card("Skin tags are raised, brown lesions generally measuring {{c1::2 to 4 mm}} in diameter.",
     grabb="They are raised, brown lesions generally measuring 2 to 4 mm in diameter. " + G17,
     tags=(GR,))

card("Skin tags are associated with increased age, {{c1::pregnancy}}, and metabolic conditions such as obesity, cardiovascular disease, and {{c2::diabetes}}.",
     grabb="They are associated with increased age, pregnancy, or metabolic conditions, such as obesity, cardiovascular disease, and diabetes. " + G17,
     tags=(GR,))

# ---------- KERATOACANTHOMA ----------
card("{{c1::Keratoacanthomas}} are rapidly growing squamoproliferative tumors that resemble squamous cell carcinoma.",
     grabb="Keratoacanthomas are common, rapidly growing squamoproliferative tumors that resemble squamous cell carcinoma. " + G17 + "<br>" + FIG174,
     tags=(GR, MI14, RV24, PE7))

card("Keratoacanthoma presents as a papule with a developing {{c1::crater-like central keratotic core}}.",
     grabb="These lesions present as a papule with a developing crater-like central, keratotic core. " + G17 + "<br>" + FIG174,
     tags=(GR, MI14, RV24))

card("Keratoacanthomas may grow {{c1::1 to 2 cm}} over weeks to months on the face or upper extremity, with a slower involutional phase.",
     grabb="These lesions may grow 1 to 2 cm over weeks and months on the face or upper extremity with a slower involutional phase. " + G17 + "<br>" + FIG174,
     tags=(GR,))

card("The predominant risk factor for keratoacanthoma is {{c1::UV light exposure}}.",
     grabb="The predominant risk factor is UV light exposure, but factors can also include human papillomavirus, genetic risk factors, chemical carcinogens, trauma, and smoking. " + G17,
     tags=(GR,))

card("{{c1::Excisional biopsy}} is the treatment of choice for keratoacanthoma because of its histopathological resemblance to squamous cell carcinoma.",
     grabb="Excisional biopsy is the treatment of choice because of the histopathological resemblance to SCC. " + G17 + "<br>" + FIG174,
     mich="Excision is the treatment of choice; may be difficult to differentiate from SCC histologically. " + M13,
     tags=(GR, MI13, RV24, BR("Skin")))

card("For keratoacanthoma, {{c1::5-mm}} margins for noninvasive squamous cell carcinoma achieving {{c2::95%}} resection can be used as a guideline.",
     grabb="Although no satisfactory margin criteria are established, 5-mm margins for noninvasive SCC to achieve 95% resection can be used as a guideline. " + G17,
     tags=(GR,))

card("In Janis, keratoacanthoma grows rapidly over {{c1::1-6 weeks}} then spontaneously regresses over {{c2::2-12 months}}, healing with scarring.",
     janis="Smooth dome-shaped mass of squamous cells and keratin grows rapidly over 1-6 weeks and ulcerates with central crusting. Once stabilized, tumors spontaneously regress over 2-12 months and heal with scarring. " + J20,
     mich="Typically has a rapid 6-week growth phase followed by involution over the next 6 months. " + M13,
     tags=(JA20, MI13))

card("Michigan reports keratoacanthoma progresses to squamous cell carcinoma in {{c1::5% to 10%}} of cases.",
     mich="Can progress to SCC in 5% to 10% of cases. " + M13,
     tags=(MI13,))

card("Keratoacanthoma originates on the {{c1::vermillion border of the lower lip}} and in areas with hair follicles.",
     grabb="Keratoacanthoma, considered by many as a subtype of SCC, originates on the vermillion border of the lower lip, as well as areas with hair follicles. " + G17,
     tags=(GR,))

card("Numerous keratoacanthomas are found in {{c1::Ferguson-Smith}}, {{c1::Muir-Torre}}, {{c1::Witten-Zak}}, and {{c1::Grzybowski}} syndromes.",
     grabb="Although keratoacanthoma generally present singularly, numerous keratoacanthomas can be found in Ferguson-Smith syndrome, Muir-Torre syndrome, Witten-Zak syndrome, and Grzybowski syndrome. " + G17,
     tags=(GR, BR("Skin")))

# ---------- PILOMATRIXOMA ----------
card("Pilomatrixoma is also known as benign calcifying epithelioma of {{c1::Malherbe}}.",
     grabb="Pilomatrixomas, also known as benign calcifying epithelioma of Malherbe, is a benign, slow-growing, adnexal skin tumor. " + G17,
     mich="Pilomatrixoma (calcifying epithelioma of Malherbe). " + M14,
     tags=(GR, MI14))

card("Pilomatrixoma arises from {{c1::hair follicle matrix}} cells, usually in those younger than {{c2::20}} years.",
     grabb="A benign, slow-growing, adnexal skin tumor arising from hair follicle matrix cells usually found in those younger than 20 years. " + G17,
     mich="Typically seen in younger patients (&lt;20 years old). " + M14,
     tags=(GR, MI14))

card("Pilomatrixomas are solitary, dermal, round lesions found on the arms, torso, and legs, ranging from {{c1::0.3 to 3 cm}} in size.",
     grabb="Rarely malignant, these solitary, dermal, round lesions are found in the arms, torso, and legs and range from 0.3 to 3 cm in size. " + G17,
     tags=(GR,))

card("Only {{c1::20% to 30%}} of pilomatrixomas are diagnosed preoperatively.",
     grabb="Accurate diagnosis is low; 20% to 30% are diagnosed preoperatively. " + G17,
     tags=(GR,))

card("Pilomatrixoma typically has {{c1::no capsule}}, so care is required to achieve complete excision.",
     grabb="Treatment is surgical excision. There is typically no capsule, so care is required for complete excision. " + G17,
     mich="Treatment: excision (with up to 1 to 2 cm margins) with up to 10% recurrence rate. " + M14,
     tags=(GR, MI14))

card("Up to {{c1::80%}} of pilomatrixomas have a {{c2::beta-catenin}} mutation leading to WNT activation.",
     grabb="Up to 80% of pilomatrixomas have beta-catenin mutation leading to WNT activation. " + G17,
     tags=(GR, BR("Skin")))

card("Pilomatrixomas are associated with {{c1::Turner}} syndrome and {{c1::Stickler}} syndrome.",
     grabb="Pilomatrixomas are associated with genetic syndromes such as Turner syndrome and Stickler syndrome. " + G17,
     tags=(GR, BR("Skin")))

card("A positive {{c1::tent sign}} &mdash; stretching of overlying skin yielding multiple peaks &mdash; suggests pilomatrixoma.",
     mich="Positive tent sign: stretching of overlying skin yields multiple peaks. " + M14,
     tags=(MI14, BR("Skin")))

# ---------- NEVUS SEBACEOUS ----------
card("Nevus sebaceous of {{c1::Jadassohn}} is a hamartoma of the epidermis, hair follicles, sebaceous glands, and apocrine glands.",
     grabb="Sebaceous nevi, also known as nevus sebaceous of Jadassohn, are hamartomas of the epidermis, hair follicles, sebaceous glands, and apocrine glands. " + G17,
     tags=(GR, RV24))

card("{{c1::Two thirds}} of nevi sebaceous appear at birth; a third arise in infancy or early childhood.",
     grabb="Two thirds appear at birth, and a third arise in infancy or early childhood. " + G17,
     tags=(GR,))

card("Nevus sebaceous lesions are typically solitary, oval, and {{c1::yellow}}, frequently presenting on the {{c2::scalp}}.",
     grabb="Typically, their lesions are solitary, oval, and yellow, frequently presenting on the scalp. " + G17,
     tags=(GR, RV24))

card("Malignancies arising in nevus sebaceous tend to be {{c1::basal cell carcinoma}} (most common), sebaceous carcinoma, or squamous cell carcinoma.",
     grabb="These cancers tend to be BCC (most common), sebaceous carcinoma, or SCC. However, the majority of these cancers tend to be in adulthood. " + G17,
     tags=(GR, BR("Skin")))

card("In a literature review of basal cell carcinomas arising in nevus sebaceous, only {{c1::12%}} were reported in children under 18 years of age.",
     grabb="In a recent literature review of all reported BCCs (n = 119) for sebaceous nevi, 12% were reported in children under 18 years of age. Therefore, close monitoring may be an option for young children to mature. " + G17,
     tags=(GR,))

card("Grabb reports nevus sebaceous of Jadassohn has a {{c1::2.5%}} rate of malignant transformation &mdash; {{c2::1.1%}} to basal cell carcinoma and 0.57% to squamous cell carcinoma.",
     grabb="Nevus sebaceous of Jadassohn has a 2.5% rate of malignant transformation, 1.1% of which is to BCC and 0.57% to SCC. " + G17,
     janis="Nevus sebaceus of Jadassohn: 10-15% malignant degeneration to BCC. " + J20,
     mich="Approximately 15% undergo malignant transformation to BCC. " + M13,
     extra="[GRABB: 2.5% overall, 1.1% to BCC; JANIS: 10-15% to BCC; MICHIGAN: ~15%; REVIEW OF PRS: ~1% &mdash; use Grabb for boards.]",
     tags=(GR, JA20, MI13, RV24, NR("Skin")))

card("In a series of {{c1::706}} patients, all malignant degeneration of nevus sebaceous occurred in {{c2::adulthood}}.",
     grabb="In a series of 706 patients, all malignant degeneration occurred in adulthood. Therefore, it is reasonable to delay prophylactic excision into puberty, adulthood, or if changes arise. " + G17,
     tags=(GR,))

card("Janis describes nevus sebaceus as a hairless, {{c1::yellowish}} plaque present at birth that becomes {{c2::verrucous and nodular}} at puberty.",
     janis="Present at birth on scalp or face; well-circumscribed, hairless, yellowish plaque that becomes verrucous and nodular at puberty. " + J20,
     tags=(JA20,))

card("Review of Plastic Surgery attributes nevus sebaceous to mutations in the {{c1::RAS}} pathway.",
     extra="Nevus sebaceous results from mutations in the RAS pathway and can have malignant degeneration into basal cell carcinoma. [Review of PRS Ch. 24]",
     tags=(RV24,))

if __name__ == "__main__":
    print(len(ROWS), "cards in section 2")
