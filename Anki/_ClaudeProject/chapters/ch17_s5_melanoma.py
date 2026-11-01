# -*- coding: utf-8 -*-
"""Grabb ch17 — Section 5: melanoma."""
from ch17_assets import *

G17 = "[Grabb Ch. 17]"
J20 = "[Janis Ch. 20]"
M13 = "[Michigan Ch. 13]"
M14 = "[Michigan Ch. 14]"

# ---------- EPIDEMIOLOGY ----------
card("Melanoma arises from {{c1::melanocytes}} within the stratum basale, eyes, and mucous membranes.",
     grabb="Melanoma arises from melanocytes within the stratum basale, eyes, and mucous membranes. " + G17,
     extra="In-service question: cutaneous melanomas arise in the stratum basale.",
     tags=(GR, MI13, BR("Melanoma")))

card("Melanoma is the least likely skin cancer to develop ({{c1::5%}}) but causes the majority of skin cancer deaths ({{c2::75%}}).",
     grabb="Although it is the least likely form of skin cancer to develop (5%), melanoma is responsible for the majority of skin cancer-related death (75%). " + G17,
     mich="Less than 3% of all skin cancers, but cause of 75% of skin cancer-related deaths. " + M13,
     extra="[GRABB: 5% of skin cancers; MICHIGAN: &lt;3%; PRS ESSENTIALS: 3% of skin cancers and 65% of deaths &mdash; use Grabb for boards.]",
     tags=(GR, MI13, PE7, BR("Melanoma"), NR("Melanoma")))

card("Melanoma incidence continues to increase by {{c1::3%}} annually in the United States, Australia, New Zealand, Norway, and Sweden.",
     grabb="The incidence continues to increase by 3% annually in the United States, Australia, New Zealand, Norway, and Sweden. " + G17,
     mich="2% to 3% increase in incidence per year in the United States as of 2009. " + M13,
     tags=(GR, MI13))

card("In 2016 there were approximately {{c1::76,380}} new melanoma cases in the United States, the {{c2::fifth}} most frequently diagnosed invasive cancer in men.",
     grabb="In 2016, there were approximately 76,380 new cases of melanoma in the United States, making it the fifth most frequently diagnosed invasive cancer in men and the seventh most frequently diagnosed in women. " + G17,
     tags=(GR,))

card("Melanoma is the {{c1::seventh}} most frequently diagnosed invasive cancer in women.",
     grabb="Making it the fifth most frequently diagnosed invasive cancer in men and the seventh most frequently diagnosed in women. " + G17,
     tags=(GR,))

card("Janis reports melanoma lifetime risk is {{c1::2.6%}} for whites, {{c2::0.1%}} for blacks, and {{c3::0.6%}} for Hispanics.",
     janis="Lifetime risk is 2.6% for whites, 0.1% for blacks, and 0.6% for Hispanics. " + J20,
     tags=(JA20,))

card("Janis reports melanoma lifetime risk is {{c1::1:27}} for males and {{c2::1:40}} for females.",
     janis="Males: 1:27 lifetime risk. Females: 1:40 lifetime risk. " + J20,
     tags=(JA20,))

card("Melanoma incidence is higher in women before age 50, but rates in men are {{c1::twice}} as high by age 65 and {{c2::three times}} as high by age 80.",
     janis="Before the age of 50, melanoma incidence rates are higher in women than in men; however, rates in men are twice as high by age of 65 and three times as high by age of 80. " + J20,
     tags=(JA20,))

card("Janis reports {{c1::82-85%}} of melanoma patients present with localized disease, {{c2::10-13%}} with regional disease, and {{c3::2-5%}} with distant disease.",
     janis="82-85% of patients present with localized disease, 10-13% with regional disease, and 2-5% with distant disease. " + J20,
     tags=(JA20,))

card("Janis gives melanoma 5-year survival as {{c1::15-20%}} for distant disease and {{c2::&gt;20-78%}} for regional stage III disease.",
     janis="5-year survival rate: Localized, &gt;1 mm thickness: &gt;50-97%. Regional disease, stage III: &gt;20-78% depending on nodal tumor burden. Distant disease: Generally 15-20%. " + J20,
     tags=(JA20,))

card("Melanoma risk is {{c1::10-20}} times higher for whites than blacks, but prognosis in darker skin is {{c2::worse}} because of delayed diagnosis.",
     janis="Risk is 10-20 times higher for whites than blacks. Prognosis in darker skin is worse because of delayed diagnosis. " + J20,
     mich="Race: incidence is lower, but prognosis is worse for African-Americans, due to delayed diagnosis and/or worse disease subtype. " + M13,
     tags=(JA20, MI13, BR("Melanoma")))

card("Unlike most cancers, {{c1::higher}} socioeconomic status correlates with higher melanoma risk.",
     janis="Higher socioeconomic status yields higher risk. " + J20,
     mich="Affluence: unlike most cancer types, higher socioeconomic status correlates with higher risk. " + M13,
     tags=(JA20, MI13, BR("Melanoma")))

card("Janis reports a positive family history in {{c1::10%}} of melanoma patients, with risk up to {{c2::eight}} times higher depending on the number of relatives.",
     janis="History is positive in 10% of patients. Risk may be up to eight times higher depending on number of relatives. Familial melanomas occur at a younger age. " + J20,
     tags=(JA20,))

card("Compared with black hair, melanoma risk is {{c1::3.6}} times higher for redheads, 2.8 times for brunettes, and 2.4 times for blondes.",
     janis="When compared with black hair: Redhead: 3.6 times higher; Brunette: 2.8 times higher; Blonde: 2.4 times higher. " + J20,
     tags=(JA20,))

card("Michigan reports the lower extremity is the most common melanoma site in {{c1::females}}, whereas {{c2::males}} more commonly have head and trunk lesions.",
     mich="Lower extremity is the most common site in females; males more commonly have lesions on the head and trunk. " + M13,
     tags=(MI13, BR("Melanoma")))

card("Michigan reports previous melanoma confers a {{c1::3% to 5%}} chance of developing a second melanoma.",
     mich="Previous melanoma is a strong predictive factor and confers a 3% to 5% chance of developing a second melanoma. " + M13,
     janis="Reports of second primary melanomas are 2-3.4%. " + J20,
     extra="[MICHIGAN: 3%-5%; JANIS: 2%-3.4%.]",
     tags=(MI13, JA20))

# ---------- SCREENING ----------
card("Total body skin examination includes the entire skin surface, {{c1::eyes}}, {{c1::oral mucosa}}, {{c1::nails}}, and {{c1::hair}}.",
     grabb="Total body skin examination (TBSE), which includes evaluation of the entire skin surface, eyes, oral mucosa, nails, and hair, is controversial. " + G17,
     tags=(GR,))

card("The United States Preventative Task Force found {{c1::insufficient evidence}} for routine total body skin examination, lacking randomized survival data.",
     grabb="The United States Preventative Task Force found insufficient evidence for routine TBSE because of the lack of randomized control data demonstrating improved survival or outcomes. " + G17,
     extra="Australia, New Zealand, Germany, the United Kingdom, and the Netherlands recommend screening in subsets of patients.",
     tags=(GR, BR("Melanoma")))

card("Johnson et al recommend annual melanoma screening for high-risk asymptomatic patients aged {{c1::35 to 75}} years in one of four categories.",
     grabb="Johnson et al recommend high-risk asymptomatic patients aged between 35 and 75 years should undergo annual screening if they fall into one of four categories. " + G17,
     extra="1. Personal history of melanoma, BCC, SCC, AK, or immunocompromise<br>2. Family history of melanoma in a first-degree relative or hereditary predisposition<br>3. High-risk physical features<br>4. UV overexposure including sunburn or indoor tanning",
     tags=(GR,))

card("High-risk melanoma features include Fitzpatrick {{c1::I-III}}, blonde or red hair, more than {{c2::40}} moles, or more than two atypical moles.",
     grabb="Physical features that suggest high risk, including lightly colored skin (Fitzpatrick skin types I-III), blonde or red hair, more than 40 moles, more than two atypical moles, freckles, or severely sun-damaged skin. " + G17,
     tags=(GR,))

card("The melanoma {{c1::ABCDE}} criteria are asymmetry, border irregularity, color variation, diameter, and evolution.",
     grabb="On examination, assessing for asymmetry, irregular border, multiple colors, large diameter, and evolution can help differentiate benign and malignant lesions. " + G17,
     janis="TIP: Melanomas are characterized by ABCDs: Asymmetry, Border irregularity, Color variation, and Diameter more than 6 mm. " + J20,
     mich="ABCDE: asymmetry, border irregularity, color variation, diameter &gt;6 mm, enlarging/evolving lesion. " + M13,
     tags=(GR, JA20, MI13, RV25, PE7, BR("Melanoma")))

card("In the melanoma ABCDE criteria, D stands for diameter greater than {{c1::6 mm}}.",
     janis="Diameter more than 6 mm. Pigmented lesions &gt;5-10 mm in diameter are more likely to be malignant than benign. " + J20,
     mich="Diameter &gt;6 mm. " + M13,
     tags=(JA20, MI13, RV25, PE7))

card("The {{c1::ugly duckling}} sign is a nevus with unique appearance relative to the patient's other nevi.",
     extra="Ugly duckling sign: unique appearance of the nevus relative to the patient's other nevi. [Review of PRS Ch. 25]",
     tags=(RV25, BR("Melanoma")))

card("Michigan reports physical examination alone is only {{c1::60% to 80%}} sensitive for diagnosing melanoma.",
     mich="Physical examination is only 60% to 80% sensitive for diagnosing melanoma. Full-body photography to monitor atypical nevi may increase sensitivity. " + M13,
     tags=(MI13,))

# ---------- MOLECULAR ----------
card("The {{c1::BRAF}} pathway is associated with melanoma through the nevus-prone pathway, characterized by young age at diagnosis and lack of chronic sun damage.",
     grabb="The BRAF pathway is associated with melanoma through the nevus prone pathway and is characterized by young age at diagnosis, a lack of chronic sun damage, and superficial spreading melanoma. " + G17,
     tags=(GR, BR("Melanoma")))

card("The BRAF melanoma pathway is associated with {{c1::early}} sun exposure, predisposition to nevi, and {{c2::intermittent}} sun exposure.",
     grabb="This pathway is associated with early sun exposure, predisposition to nevi, and intermittent sun exposure. " + G17,
     tags=(GR,))

card("BRAF mutations within a nevus cause constitutive pathway activation, producing {{c1::atypical nevi}} with higher likelihood of progressing to melanoma.",
     grabb="BRAF mutations can occur in a cell within a nevus and can lead to constitutive activation of the BRAF pathway. This results in the development of atypical nevi, which has a higher likelihood of progressing to melanoma. " + G17,
     tags=(GR,))

card("The {{c1::NRAS}} mutation in melanoma is associated with {{c2::chronic}} sun exposure and is not linked to the development of nevi.",
     grabb="The NRAS proto-oncogene GTPase (NRAS) mutation is a common mutation found in melanoma and is associated with chronic sun exposure. Unlike the BRAF pathway, the chronic sun-exposure pathway that is associated with NRAS mutations is not linked to the development of nevi. " + G17,
     tags=(GR, BR("Melanoma")))

card("NRAS-mutated melanomas occur in {{c1::older}} individuals in sun-exposed areas and are clinically {{c2::more aggressive}} than BRAF-mutated melanomas.",
     grabb="Melanomas with the NRAS mutation tend to occur in older individuals in sun-exposed areas and are clinically more aggressive than melanomas with BRAF mutations. " + G17,
     tags=(GR, BR("Melanoma")))

card("There are {{c1::no}} targeted therapies for NRAS-mutated melanoma, in contrast to BRAF-mutated disease.",
     grabb="There are no targeted therapies for treatment of this group. " + G17,
     tags=(GR,))

card("The {{c1::p16/CDKN2A}} tumor suppressor gene is mutated or deleted in the majority of melanoma cell lines.",
     mich="p16/CDKN2A gene: tumor suppressor gene that is mutated or deleted in the majority of melanoma cell lines; mutations found in some familial melanomas. " + M13,
     tags=(MI13, BR("Melanoma")))

card("The {{c1::MC1R}} gene is a pigmentation gene whose isoforms correlate with fair skin, poor tanning ability, and increased melanoma risk.",
     mich="MC1R gene: pigmentation gene; certain isoforms correlate with fair skin/poor tanning ability as well as increased risk of melanoma. " + M13,
     tags=(MI13,))

# ---------- PRECURSOR / BENIGN PIGMENTED ----------
card("Atypical mole syndrome, also called {{c1::B-K mole}} syndrome or familial atypical multiple-mole melanoma, carries a {{c2::10%}} risk of melanoma.",
     janis="Atypical mole syndrome: B-K mole syndrome, familial atypical multiple-mole melanoma (FAMMM). More than 100 melanocytic nevi measuring 6-15 mm. 10% risk of melanoma. " + J20,
     tags=(JA20, RV25, BR("Melanoma")))

card("Atypical mole syndrome is defined by more than {{c1::100}} melanocytic nevi measuring 6-15 mm, one or more measuring {{c2::&gt;8 mm}}, and one or more with atypical features.",
     janis="More than 100 melanocytic nevi measuring 6-15 mm. One or more measuring &gt;8 mm. One or more with clinically atypical features. Nevi present at birth and increase in number around puberty. " + J20,
     tags=(JA20,))

card("A {{c1::dysplastic nevus}} carries a {{c2::6-10%}} lifetime risk of malignant degeneration and is clinically indistinguishable from melanoma in situ.",
     janis="Dysplastic nevus: Atypical melanocytes with potential for transformation. 6-10% lifetime risk of malignant degeneration. Histopathologic diagnosis. Clinically indistinguishable from melanoma in situ. " + J20,
     tags=(JA20, MI14))

card("Janis reports congenital nevus carries a {{c1::6%}} lifetime melanoma risk depending on size.",
     janis="Congenital nevus: 6% lifetime risk depending on size. Typical moles: increased risk in people with 50 or more moles. " + J20,
     mich="Giant hairy nevi: confer a 5% to 20% lifetime risk of melanoma. " + M13,
     extra="[JANIS: 6%; MICHIGAN giant hairy nevi: 5%-20%; in-service rationale: 0.7%-2.9% for giant congenital melanocytic nevi versus 0.6% in the general population.]",
     tags=(JA20, MI13, NR("Melanoma")))

card("Michigan states the malignant potential of congenital nevi is more dependent on {{c1::histology}} than on size.",
     mich="Congenital nevi: malignant potential is more dependent on histology than on size. " + M13,
     tags=(MI13,))

card("Acquired melanocytic nevi typically appear at {{c1::6 to 12 months}} of age, are usually &lt;5 mm, and increase in number through the {{c2::fourth}} decade.",
     mich="Acquired melanocytic nevi: typically appear at 6 to 12 months of age; usually &lt;5 mm. Increase in number through the fourth decade then slowly regress. The greater the number of nevi, the greater the chance of melanoma. " + M13,
     tags=(MI13,))

card("{{c1::Lentigo maligna}} is also known as Hutchinson freckle, senile freckle, or circumscribed precancerous melanosis.",
     janis="Lentigo maligna: Also known as Hutchinson freckle, senile freckle, or circumscribed precancerous melanosis. Nonnested proliferation of variably atypical melanocytes and atrophic dermis. " + J20,
     mich="Melanoma in situ / atypical junctional melanocytic hyperplasia (AJMH), also termed lentigo maligna; Hutchinson freckle. " + M13,
     tags=(JA20, MI13, RV25, BR("Melanoma")))

card("Michigan recommends {{c1::5-mm}} margins for lentigo maligna, though re-excision is often needed.",
     mich="Needs to be fully excised; 5-mm margins are recommended, but re-excision is often needed. " + M13,
     extra="In-service: 5-mm margins have 8%-20% recurrence; staged excision showing 10-mm or greater margins were required in a majority of patients, with 1.7% recurrence at 2 years.",
     tags=(MI13, BR("Melanoma")))

card("{{c1::Junctional}} nevi are flat, uniform-colored, smooth macular lesions on palms, soles, genitalia, and mucosa appearing around ages 4-12.",
     janis="Junctional nevi: Flat, uniform color on palms, soles, genitalia, and mucosa. Pale to dark brown. Smooth macular and sharply defined. Usually appear around ages 4-12. " + J20,
     mich="Junctional nevus: nevus cells located at epidermal-dermal junction. " + M14,
     tags=(JA20, MI14))

card("A {{c1::halo}} nevus is a compound nevus surrounded by a depigmented ring of skin.",
     janis="Halo nevus is compound nevus surrounded by depigmented ring of skin. " + J20,
     tags=(JA20, BR("Melanoma")))

card("A {{c1::compound}} nevus contains both junctional and intradermal components.",
     mich="Compound nevus: contains both junctional and intradermal components. Appears a dark-brown papule with regular borders, most commonly on trunk. " + M14,
     janis="Compound nevi: Darker and palpable raised border. Appear during puberty and fade. " + J20,
     tags=(MI14, JA20))

card("{{c1::Intradermal}} nevi are raised pale papules located entirely within the dermis, occurring in the second or third decade, most commonly on the face and neck.",
     janis="Intradermal nevi: Raised pale papules with pigment in flecks. Occur in second or third decade of life. Most commonly found on face and neck. " + J20,
     mich="Intradermal nevus: located entirely within the dermis. " + M14,
     tags=(JA20, MI14))

card("A {{c1::blue}} nevus is a blue-black lesion &lt;5 mm that remains stable with time and has very rare degeneration potential.",
     janis="Blue nevi: Blue-black lesion &lt;5 mm that remains stable with time. Usually found on dorsum of hands or feet, head, neck, and buttocks. Very rare degeneration potential. " + J20,
     mich="Common blue nevus: appears during adolescence, blue or blue-black papule on head, neck, and dorsum of hands/feet. " + M14,
     tags=(JA20, MI14, RV24))

card("Cutaneous {{c1::metastasis of malignant melanoma}} can resemble a blue nevus.",
     mich="Cutaneous metastasis of malignant melanoma can resemble blue nevus. " + M14,
     tags=(MI14, BR("Melanoma")))

card("{{c1::Spitz nevus}}, also called epithelioid and spindle-cell nevus, was formerly termed juvenile melanoma of children and young adults.",
     janis="Spitz nevus (epithelioid and spindle-cell nevus): Juvenile melanoma of children and young adults. Smooth surface, dome shaped, red or pink. Telangiectasias are typically present. Most common on head and neck. " + J20,
     mich="Spitz nevus: benign lesion most commonly found in children and young adults (formerly called juvenile melanoma). NOT a melanoma precursor lesion. " + M13,
     tags=(JA20, MI13, MI14, RV24))

card("Spitz nevus looks like melanoma even under a microscope but {{c1::does not metastasize}}.",
     mich="PEARL: Spitz nevus looks like melanoma (even under a microscope) but does not metastasize; if it spreads, then it is not a Spitz nevus after all. " + M13,
     tags=(MI13, BR("Melanoma")))

card("Spitz nevi have mutations in the {{c1::HRAS}} gene, distinct from the BRAF and NRAS mutations seen in melanoma.",
     mich="Recent data indicate that Spitz nevi have mutations in the HRAS gene, distinct from the BRAF/NRAS mutations seen in melanoma. " + M13,
     tags=(MI13, BR("Melanoma")))

card("{{c1::Nevus of Ota}} is a blue-gray patch in the distribution of the first and second branches of the {{c2::trigeminal}} nerve, found in patients of Asian ancestry.",
     mich="Nevus of Ota: found in patients with Asian ancestry, appears at birth as large, blue-gray patch in areas innervated by first and second branches of trigeminal nerve. Treatment: laser therapy (Q-switched Nd:YAG). " + M14,
     tags=(MI14, RV24, BR("Skin")))

card("{{c1::Nevus of Ito}} occurs in the acromiodeltoid region and posterior shoulder, innervated by the posterior supraclavicular and lateral cutaneous brachial nerves.",
     mich="Nevus of Ito: posterior shoulder and areas innervated by posterior supraclavicular and lateral cutaneous brachial nerves. " + M14,
     tags=(MI14, RV24))

card("{{c1::Mongolian spots}}, or congenital dermal melanocytosis, are bluish-gray lumbosacral patches that typically disappear by {{c2::10 years}} of age.",
     extra="Mongolian spot: caused by entrapment of melanocytes within the dermis during development; most commonly affects Native American, Asian, and Hispanic infants; lesions typically disappear by 10 years of age. [Review of PRS Ch. 24]",
     tags=(RV24, BR("Skin")))

card("{{c1::Nevus spilus}} appears at birth as a tan patch with speckled hyperpigmented macules and papules, commonly on the trunk.",
     mich="Nevus spilus: appears at birth. Tan patch with speckled hyperpigmented macules and papules, commonly on trunk. " + M14,
     tags=(MI14,))

card("{{c1::Atypical (dysplastic)}} nevi appear after puberty as a central brown macule with an irregular {{c2::pink}} rim, most commonly on the trunk.",
     mich="Atypical (dysplastic) nevus: appear after puberty. Appears as a central brown macule with irregular pink rim. More irregular pigmentation and borders compared with typical nevi. Anatomic location: trunk. " + M14,
     tags=(MI14,))

card("Patients with dysplastic nevi and a family history of melanoma in a {{c1::first-degree relative}} are at high risk of melanoma.",
     mich="Patients with dysplastic nevi and a family history of melanoma in a first-degree relative are at a high risk of melanoma. " + M14,
     tags=(MI14, BR("Melanoma")))

card("Dysplastic nevus syndrome (FAMMM) patients typically have at least {{c1::50}} melanocytic nevi, with mutations in {{c2::CDKN2A}} typical.",
     mich="Dysplastic nevus syndrome (familial atypical multiple mole and melanoma [FAMMM] syndrome): patients have a first- or second-degree relative with malignant melanoma and typically have at least 50 melanocytic nevi. Mutations in CDKN2A typical. " + M13,
     tags=(MI13, BR("Melanoma")))

# ---------- GROWTH PATTERNS ----------
card("Histological growth patterns of melanoma are less important in prognosis than {{c1::thickness}} and {{c2::ulceration}}.",
     grabb="Although histological growth patterns can be made, these subtypes are less important in prognosis than thickness and ulceration. " + G17,
     tags=(GR, BR("Melanoma")))

card("{{c1::Superficial spreading}} is the most common melanoma pattern ({{c2::70%}} in Grabb), characterized by a radial growth pattern.",
     grabb="Superficial spreading is the most common pattern (70%) and is characterized by radial growth pattern. " + G17,
     janis="Superficial spreading melanoma: Most common: 50-70%. Usually arises from preexisting nevus. Long horizontal growth phase before vertical growth. " + J20,
     mich="Superficial spreading melanoma: most common type, approximately 70% cases. " + M13,
     tags=(GR, JA20, MI13, RV25, PE7, BR("Melanoma")))

card("Superficial spreading melanoma usually arises from a {{c1::preexisting nevus}} and has a long {{c2::radial}} growth phase before vertical growth.",
     janis="Usually arises from preexisting nevus. Long horizontal growth phase before vertical growth. " + J20,
     mich="Most likely to arise from a preexisting nevus. Radial growth phase early, vertical growth phase late. " + M13,
     tags=(JA20, MI13, PE7))

card("Superficial spreading melanoma affects both genders equally at a median age of {{c1::50}} years, on the {{c2::upper back}} in men and lower legs in women.",
     mich="Superficial spreading melanoma: affects both genders equally. Median age at diagnosis is 50 years. Upper back in men and lower legs in women are most common sites. " + M13,
     tags=(MI13,))

card("{{c1::Nodular}} melanoma is the second most common pattern, with a dark, dome-shaped appearance mimicking a {{c2::blood blister}}.",
     grabb="Nodular, the second most common pattern, has a dark, dome-shaped appearance that mimics a blood blister. Nodular melanoma has a vertical growth pattern and can be more advanced when it spreads. " + G17,
     janis="Nodular melanoma: 15-30% of all cases. Aggressive. Typically arises de novo in normal skin. Resembles a blood blister. " + J20,
     tags=(GR, JA20, MI13, RV25, PE7, BR("Melanoma")))

card("Nodular melanoma has a {{c1::vertical}} growth pattern with no radial growth phase, and typically arises {{c2::de novo}} in normal skin.",
     grabb="Nodular melanoma has a vertical growth pattern and can be more advanced when it spreads. " + G17,
     janis="Keeps sharp demarcation because of lack of horizontal growth pattern. Typically arises de novo in normal skin. " + J20,
     mich="Vertical growth phase is a hallmark feature; no radial growth. Typically do not arise from preexisting nevi. " + M13,
     tags=(GR, JA20, MI13, BR("Melanoma")))

card("Michigan calls nodular melanoma the {{c1::most aggressive}} type, affecting men {{c2::twice}} as frequently as women.",
     mich="Nodular melanoma: second most common, 15% to 30% cases. Most aggressive type. Men are affected twice as frequently as women. " + M13,
     janis="More common in men (2:1). 1-2 cm, dome shaped. 5% amelanotic. " + J20,
     tags=(MI13, JA20))

card("{{c1::5%}} of nodular melanomas are amelanotic, associated with poorer prognosis because of delayed diagnosis.",
     mich="5% are amelanotic&mdash;associated with a poorer prognosis because of delayed diagnosis. " + M13,
     janis="5% amelanotic. " + J20,
     tags=(MI13, JA20))

card("{{c1::Lentigo maligna melanoma}} is more common in older individuals with sun-damaged skin, presenting as irregular brown macules.",
     grabb="Lentigo maligna melanoma is more common in older individuals with sun-damaged skin, presenting as irregular brown macules. " + G17,
     janis="Lentigo maligna: 4-10% of all cases. Least aggressive subtype. Clearly related to sun exposure. More common in women. " + J20,
     tags=(GR, JA20, MI13, RV25, PE7))

card("Janis and Michigan agree lentigo maligna melanoma is the {{c1::least aggressive}} subtype and is most clearly associated with {{c2::sunlight}} exposure.",
     janis="Lentigo maligna: Least aggressive subtype. Clearly related to sun exposure. Radial growth phase of precursor lesion (Hutchinson freckle). " + J20,
     mich="Lentigo maligna melanoma: least aggressive type. Most clearly associated with sunlight/UV exposure. " + M13,
     tags=(JA20, MI13, BR("Melanoma")))

card("Michigan reports lentigo maligna melanoma is {{c1::10% to 15%}} of cutaneous melanomas, affects {{c2::women}} more than men, with median age at diagnosis of {{c3::70}} years.",
     mich="Lentigo maligna melanoma (LMM): 10% to 15% of cutaneous melanomas. Women are affected more frequently than men. The median age at diagnosis is 70 years. " + M13,
     janis="Lentigo maligna: 4-10% of all cases. " + J20,
     extra="[MICHIGAN: 10%-15%; JANIS: 4%-10%; PRS ESSENTIALS: 4%.]",
     tags=(MI13, JA20))

card("In lentigo maligna, transition from radial to {{c1::vertical}} growth marks the transition to lentigo maligna melanoma.",
     janis="Radial growth phase of precursor lesion (Hutchinson freckle). Transition to vertical growth marks transition to melanoma. " + J20,
     mich="Precursor lesion is lentigo maligna or Hutchinson freckle. Transition to vertical growth phase marks development of LMM. " + M13,
     tags=(JA20, MI13, BR("Melanoma")))

card("{{c1::Acral lentiginous}} melanoma accounts for greater than {{c2::30%}} of cases in dark-skinned individuals in Grabb.",
     grabb="Acral lentiginous melanoma is less common in Caucasians but accounts for greater than 30% of cases in dark-skinned individuals and is typically found on the palm of hands, soles of feet, and under nails. " + G17,
     janis="Acral-lentiginous melanoma: 2-8% of cases in whites, but 35-60% of cases in nonwhites. " + J20,
     mich="2% to 8% of melanomas in Caucasians, 35% to 60% of melanomas in African-Americans, Hispanics, and Asians. " + M13,
     tags=(GR, JA20, MI13, RV25, PE7, BR("Melanoma")))

card("Acral lentiginous melanoma is typically found on the {{c1::palms}}, {{c1::soles}}, and {{c1::under the nails}}.",
     grabb="Typically found on the palm of hands, soles of feet, and under nails. " + G17,
     mich="Most common site is great toe or thumb. " + M13,
     tags=(GR, JA20, MI13, RV25))

card("{{c1::Melanonychia}} is a linear pigmented streak in the nail that must be distinguished from acral lentiginous melanoma.",
     janis="Melanonychia: Linear pigmented streak in the nail. " + J20,
     mich="Must be distinguished from melanonychia, a benign, linear, pigmented streak in the nail, common in African and Asian populations. " + M13,
     tags=(JA20, MI13, BR("Melanoma")))

card("Concerning features for subungual melanoma include a longitudinal band {{c1::&gt;3 mm}} or with irregular border, change in size or color, and {{c2::single}} finger involvement.",
     extra="Characteristics concerning for subungual melanoma: age 50-70, longitudinal band &gt;3 mm or irregular border, change of lesion size or coloration, extension onto periungual skin (Hutchinson sign), personal or family history of melanoma, and single finger involvement. [Review of PRS Ch. 25]<br>Multiple-digit involvement suggests a benign lesion.",
     tags=(RV25, BR("Melanoma")))

card("Extension of subungual pigment onto the periungual skin is the {{c1::Hutchinson}} sign.",
     extra="Extension onto periungual skin (Hutchinson sign) is concerning for subungual melanoma. [Review of PRS Ch. 25]",
     tags=(RV25, BR("Melanoma")))

card("{{c1::Amelanotic}} melanomas lack pigment and are difficult to diagnose, usually diagnosed in the {{c2::vertical}} growth phase.",
     grabb="Amelanotic melanomas lack pigment and are difficult to diagnose. " + G17,
     janis="Amelanotic melanoma: No pigment observed by light microscopy. Diagnosis by immunohistochemical staining. Usually diagnosed in vertical growth phase. " + J20,
     tags=(GR, JA20, RV25))

card("{{c1::Desmoplastic}} melanoma is rare and aggressive locally but does not easily metastasize.",
     grabb="Desmoplastic melanoma is rare and aggressive locally but does not easily metastasize. " + G17,
     janis="Desmoplastic melanoma: 1% of all cases. Propensity for perineural invasion. Immunohistochemical stain reactive to S-100 protein. High rate of regional lymph node spread. " + J20,
     extra="[GRABB: does not easily metastasize; JANIS: high rate of regional lymph node spread &mdash; the two texts conflict on nodal behavior.]",
     tags=(GR, JA20, RV25, PE7, NR("Melanoma")))

card("Desmoplastic melanoma has a propensity for {{c1::perineural}} invasion and stains for {{c2::S-100}} protein.",
     janis="Desmoplastic melanoma: Propensity for perineural invasion. Immunohistochemical stain reactive to S-100 protein. " + J20,
     tags=(JA20, BR("Melanoma")))

card("{{c1::Mucosal}} melanoma is 2% of all cases, arises on mucosal surfaces, is usually large at diagnosis, and has a {{c2::poor}} prognosis.",
     janis="Noncutaneous melanoma: 2% of all cases. Mucosal melanoma arises on mucosal surfaces, usually large at diagnosis, poor prognosis. " + J20,
     mich="Mucosal melanomas represent &lt;2% of melanomas, most commonly presenting within the genital tract, anorectal region, and head and neck mucosal surfaces. " + M13,
     tags=(JA20, MI13))

card("{{c1::Ocular}} melanoma is 2-5% of cases; vision interference leads to earlier diagnosis and {{c2::liver}} metastases are common.",
     janis="Ocular melanoma: 2-5% of all cases. Vision interference leads to earlier diagnosis. Liver metastases are common. " + J20,
     mich="The eye has no lymphatic drainage; therefore, no nodal metastasis is seen. The liver is the main site of metastatic disease. Treatment is by enucleation. " + M13,
     tags=(JA20, MI13, BR("Melanoma")))

card("The eye has {{c1::no lymphatic drainage}}, so ocular melanoma shows no nodal metastasis; treatment is by {{c2::enucleation}}.",
     mich="The eye has no lymphatic drainage; therefore, no nodal metastasis is seen. Treatment is by enucleation. " + M13,
     tags=(MI13, BR("Melanoma")))

card("Melanoma with an unknown primary represents {{c1::3%}} of melanomas, diagnosed by exclusion, most commonly presenting as {{c2::nodal metastases}}.",
     mich="Melanoma with an unknown primary: represent 3% of melanomas. Diagnosis is by exclusion. Nodal metastases are the most common presentation. Prognosis is similar to metastatic melanomas with a known primary. " + M13,
     tags=(MI13,))

if __name__ == "__main__":
    print(len(ROWS), "cards in section 5")
