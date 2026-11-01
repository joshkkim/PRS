# -*- coding: utf-8 -*-
"""Grabb ch17 — Section 1: embryology, anatomy/histology, photobiology."""
from ch17_assets import *

G17 = "[Grabb Ch. 17]"
J20 = "[Janis Ch. 20]"
J16 = "[Janis Ch. 16]"
M13 = "[Michigan Ch. 13]"
M14 = "[Michigan Ch. 14]"

# ================= EMBRYOLOGY =================
card("The skin is the largest organ, weighing up to {{c1::16%}} of human body weight.",
     grabb="The skin is the largest organ weighing up to 16% of the human body weight. " + G17,
     extra="integere: Latin for &quot;to cover&quot; &mdash; the origin of the word integument.",
     tags=(GR,))

card("The epidermis begins developing from the superficial {{c1::ectoderm}} at the end of the {{c2::fourth week}} after fertilization.",
     grabb="The epidermis begins developing from the superficial ectoderm at the end of the fourth week after fertilization. " + G17 + "<br>" + FIG171,
     mich="Epidermis derives from ectoderm; dermis from mesoderm. " + M13,
     tags=(GR, MI13))

card("During the {{c1::fifth}} week the {{c2::periderm}} develops on top of the basal cell layer of the epidermis.",
     grabb="During the fifth week, the periderm develops on top of the basal cell, which generates the vernix caseosa. " + G17 + "<br>" + FIG171,
     tags=(GR,))

card("The periderm generates the {{c1::vernix caseosa}}, which protects the fetus from amniotic fluid and pathogens.",
     grabb="The periderm generates the vernix caseosa that envelopes the fetus to protect it from amniotic fluid and pathogens at birth. " + G17,
     tags=(GR,))

card("The embryonic basal layer of the epidermis develops into the {{c1::stratum germinativum}}, also called the stratum basale.",
     grabb="The basal layer develops into the stratum germinativum or basale. " + G17,
     tags=(GR,))

card("During the {{c1::11th}} week the stratum germinativum proliferates to create a transient multi-layered {{c2::intermediate}} layer.",
     grabb="During the 11th week, the stratum germinativum proliferates to create a top-laying, transient, multi-layered intermediate layer. " + G17,
     tags=(GR,))

card("Intermediate epidermal cells begin proliferating and maturing during the {{c1::20th}} week to form the distinct epidermal layers.",
     grabb="These intermediate cells begin proliferation and maturing during the 20th week to form distinct layers: the stratum spinosum, granulosum, lucidum, and corneum. " + G17,
     tags=(GR,))

card("Proliferation of the epidermis into the mesenchyme between the {{c1::12th and 14th}} weeks forms the {{c2::epidermal ridges}}, which form fingerprints.",
     grabb="Proliferation of the epidermis to the mesenchyme below between the 12th and 14th weeks forms the epidermal ridges, which forms fingerprints. " + G17,
     tags=(GR,))

card("The mesenchyme beneath the epidermis forms the {{c1::dermis}} and fills the gaps between the ridges to form {{c2::epidermal papillae}}.",
     grabb="The mesenchyme beneath the epidermis forms the dermis and fills the gaps between the ridges to form epidermal papillae. " + G17,
     tags=(GR,))

card("Cells migrating from the {{c1::neural crest}} into the epidermis become {{c2::Schwann cells}} and {{c2::melanocytes}}.",
     grabb="During this development, cells from the neural crest migrate into the epidermis, where the cells become Schwann cells and melanocytes. " + G17,
     mich="Melanocytes: neural crest. Merkel cells: neural cells. Langerhans cells: mesenchymal. " + M13,
     tags=(GR, MI13))

card("Hair papillae derive from {{c1::mesenchyme}}, whereas the first hair follicles differentiate from the {{c2::stratum basale}}.",
     grabb="The cells from the stratum basale differentiate into the first appearance of hair follicles. Hair papillae derives from the mesenchyme. " + G17,
     tags=(GR,))

card("Sebaceous glands originate from buds at the sides of the {{c1::epidermal root sheaths}} in hair follicles.",
     grabb="The sebaceous glands originate from the buds at the sides of the epidermal root sheaths in hair follicles. " + G17,
     tags=(GR,))

card("Eccrine and apocrine sweat glands develop from downward growth of buds of the {{c1::stratum basale}} into the dermis.",
     grabb="Eccrine and apocrine sweat glands, the latter confined to the axilla, pubic area, and areola, develop from downward growth of buds of stratum basale into the dermis. " + G17,
     tags=(GR,))

card("Apocrine sweat glands are confined to the {{c1::axilla}}, {{c1::pubic area}}, and {{c1::areola}}.",
     grabb="Eccrine and apocrine sweat glands, the latter confined to the axilla, pubic area, and areola. " + G17,
     tags=(GR,))

card("Skin and skin-related soft-tissue tumors may be classified by embryonic origin as {{c1::epithelial}}, {{c1::neural crest}}, {{c1::cutaneous appendage}}, or {{c1::mesenchymal}}.",
     grabb="When considering skin and skin-related soft-tissue tumors, the tumors may be classified into their embryonic origin: epithelial, neural crest, cutaneous appendage, or mesenchymal. " + G17,
     tags=(GR,))

card("In Michigan Manual embryology, {{c1::Langerhans cells}}, macrophages, mast cells, and fibroblasts derive from {{c2::mesoderm}}.",
     mich="Mesoderm: Langerhans cells, macrophages, mast cells, Merkel cells, fibroblasts, blood vessels, lymph vessels, fat cells. " + M14,
     extra="[MICHIGAN Ch. 13: Merkel cells are listed as neural cells; Michigan Ch. 14 lists them under mesoderm &mdash; the two chapters disagree.]",
     tags=(MI14, MI13, NR("Skin_Embryology")))

# ================= ANATOMY / HISTOLOGY =================
card("The dermis is on average {{c1::30}} times thicker than the epidermis.",
     grabb="While there is varying thickness depending on the body area, the dermis on average is 30 times thicker than the epidermis. " + G17 + "<br>" + FIG172,
     tags=(GR,))

card("{{c1::Glabrous}} skin, devoid of hair, is found principally on the palms and soles and tends to be thicker.",
     grabb="Glabrous skin, devoid of hair, is found principally on the palms and soles and tends to be thicker in nature. " + G17 + "<br>" + FIG172,
     tags=(GR,))

card("The epidermis from deep to superficial comprises the stratum {{c1::basale}}, {{c1::spinosum}}, {{c1::granulosum}}, {{c1::lucidum}}, and {{c1::corneum}}.",
     grabb="The epidermis, from deep to superficial, comprises the stratum basale, spinosum, granulosum, lucidum, and corneum. " + G17 + "<br>" + FIG172,
     extra="Mnemonic: <b>B</b>ritish <b>S</b>pies <b>G</b>o <b>L</b>ooking for <b>C</b>lues (deep to superficial).",
     tags=(GR, MI14))

card("The stratum {{c1::lucidum}} is found primarily in glabrous skin.",
     grabb="The stratum lucidum is found primarily in glabrous skin. " + G17 + "<br>" + FIG172,
     extra="Glabrous skin has an additional layer between the stratum granulosum and stratum corneum called stratum lucidum.",
     tags=(GR,))

card("{{c1::Keratinocytes}} are the primary cells of the epidermis, arising as basal or stem cells from the stratum basale.",
     grabb="Keratinocytes are the primary cells in the epidermis. They arise as basal cells or stem cells from the stratum basale and proliferate upwards through keratinization. " + G17,
     mich="Keratinocytes start in the basal layer (stratum germinativum or basale) and make their way to the surface becoming a dead cornified layer (stratum corneum). " + M13,
     tags=(GR, MI13))

card("It takes {{c1::30 days}} for cells to migrate from the basal layer to the stratum corneum, where they are shed.",
     grabb="It takes 30 days for cells to migrate from the basal layer to the stratum corneum where they are shed. " + G17,
     tags=(GR,))

card("Besides keratinocytes, the epidermis contains {{c1::melanocytes}}, {{c1::Langerhans cells}}, and {{c1::Merkel cells}}.",
     grabb="Melanocytes, Langerhans cells, and Merkel cells are also found in the epidermis. " + G17,
     tags=(GR, MI14))

card("A thin {{c1::basement membrane}} separates the epidermis from the dermis.",
     grabb="A thin basement membrane separates the epidermis from the dermis. " + G17,
     tags=(GR,))

card("The dermis has two zones: the thinner upper {{c1::papillary}} layer and the thicker lower {{c2::reticular}} dermis.",
     grabb="The dermis has two zones: the thinner upper papillary layer and a thicker lower reticular dermis. " + G17,
     mich="Papillary dermis has similar thickness to epidermis; reticular dermis is the majority of the dermal layer. " + M13,
     tags=(GR, MI13, MI14))

card("A dense matrix of {{c1::collagen}} and {{c1::elastin}} provides strength and elasticity to the dermis.",
     grabb="A dense matrix of collagen and elastin provides strength and elasticity to the dermis. " + G17,
     tags=(GR,))

card("The dermis houses skin appendages including {{c1::hair follicles}}, {{c1::sebaceous glands}}, and the {{c1::apocrine and eccrine sweat glands}}.",
     grabb="The dermis also houses skin appendages, such as hair follicles, sebaceous glands, and the apocrine and eccrine sweat glands. " + G17,
     tags=(GR,))

card("Melanocytes originate from the {{c1::neural crest}}, are located in the {{c2::stratum basale}}, and produce melanin.",
     grabb="Melanocytes, originating from the neural crest, are located in the stratum basale and produce melanin. " + G17,
     tags=(GR, MI13))

card("{{c1::Merkel}} cells are mechanoreceptors for light touch and are found in the stratum basale.",
     mich="Merkel cells: Mechanoreceptors. " + M13,
     grabb="Merkel cell carcinoma is named after the Merkel cells, which are mechanoreceptors for light touch. " + G17,
     tags=(GR, MI13))

card("{{c1::Langerhans}} cells are the antigen-presenting cells of the epidermis and are found in the stratum {{c2::spinosum}}.",
     mich="Langerhans cells: Antigen-presenting cells in stratum spinosum. " + M13,
     tags=(MI13,))

card("The papillary dermis has a high content of type {{c1::III}} collagen and is the site of {{c2::collagenase}} activity.",
     mich="Papillary dermis: high content of type III collagen, less type I; site of collagenase activity. " + M13,
     tags=(MI13,))

card("The papillary dermis contains terminal networks of {{c1::Meissner corpuscles}} and capillaries and intertwines with the epidermal {{c2::rete ridges}}.",
     mich="Papillary dermis intertwines with the rete ridges of the epidermis and contains terminal networks of Meissner corpuscles and capillaries. " + M13,
     tags=(MI13,))

card("The reticular dermis is composed mostly of type {{c1::I}} collagen bundles with elastic fibers between them.",
     mich="Reticular dermis: mostly type I collagen bundles with elastic fibers between. " + M13,
     tags=(MI13,))

card("The reticular dermis contains the roots of {{c1::hair}}, sebaceous glands, sweat glands, receptors, nails, and blood vessels.",
     mich="Reticular dermis contains roots of the hair, sebaceous glands, sweat glands, receptors, nails, and blood vessels. " + M13,
     tags=(MI13,))

card("In adult skin the ratio of type I to type III collagen is {{c1::4:1}}, whereas in immature scar it is {{c2::2:1}}.",
     mich="Type I to type III collagen: 4:1 ratio in adult skin; immature scar 2:1 ratio. " + M13,
     tags=(MI13,))

card("Elastin interdigitates with collagen, is important in skin recoil, and is composed of the protein {{c1::fibrillin}}.",
     mich="Elastin interdigitates with collagen, important in skin recoil and decreases with aging, composed of the protein fibrillin. " + M13,
     extra="[VERIFY: Michigan states elastin is &quot;composed of the protein fibrillin&quot;; fibrillin is the scaffold microfibril protein rather than elastin itself.]",
     tags=(MI13, NR("Skin_Histology")))

card("Dermal ground substance is composed of {{c1::glycosaminoglycans}}, including hyaluronic acid and proteoglycans.",
     mich="Ground substance: noncellular component of extracellular matrix with fibers, composed of glycosaminoglycans (hyaluronic acid and proteoglycans). " + M13,
     tags=(MI13,))

card("The dermal cell types are the {{c1::fibroblast}}, {{c1::macrophage}}, and {{c1::mast cell}}.",
     mich="Dermis cell types: fibroblast, macrophage, and mast cell. " + M13,
     tags=(MI13,))

# ================= PHOTOBIOLOGY =================
card("Fitzpatrick type refers to {{c1::six}} phenotypes of skin based on {{c2::melanin content}}.",
     grabb="Fitzpatrick type refers to six phenotypes (I-VI) of skin based on the melanin content, with the highest being the one with the most melanin content. " + G17,
     janis=JT201 + "<br>Fitzpatrick skin type is a risk factor for basal cell carcinoma. " + J20,
     extra="Roman numerals I-VI. Type I always burns and never tans; type VI never burns.",
     tags=(GR, JA20, MI13))

card("The difference between Fitzpatrick types is not the number of melanocytes but rather the level of {{c1::basal melanogenesis}}.",
     grabb="The difference in Fitzpatrick type is not the number of melanocytes but rather levels of basal melanogenesis. Fair-skinned individuals have lower levels of basal melanogenesis. " + G17,
     janis=JT201,
     extra="High-yield: melanocyte <i>number</i> is roughly constant across skin types.",
     tags=(GR, JA20, BR("Skin")))

card("Ultraviolet light reaching the earth's surface is {{c1::95%}} UVA and {{c2::5%}} UVB.",
     grabb="UV light that reaches the surface of the earth is 95% UVA and 5% UVB. " + G17,
     tags=(GR,))

card("Long {{c1::UVA}} rays penetrate deeper to the dermis and contribute to premature aging.",
     grabb="Long UVA rays penetrate deeper to the dermis and contribute to premature aging. " + G17,
     tags=(GR,))

card("Shorter {{c1::UVB}} penetrates the epidermis and is the most carcinogenic, damaging DNA by forming {{c2::pyridine dimers}}.",
     grabb="However, shorter UVB penetrates the epidermis and is the most carcinogenic causing damage to DNA structures by the formation of pyridine dimers. " + G17,
     extra="[VERIFY: Grabb writes &quot;pyridine dimers&quot;; the standard term is <i>pyrimidine</i> dimers.]",
     tags=(GR, NR("Skin")))

card("UVB exposure increases melanogenesis but causes {{c1::sunburn}} when DNA damage overwhelms a cell and triggers {{c2::apoptosis}}.",
     grabb="UVB exposure increases melanogenesis but can lead to sunburn when DNA damage overwhelms a cell causing apoptosis. " + G17,
     tags=(GR,))

card("{{c1::Chemical}} sunscreens tend to protect against UVB radiation only.",
     grabb="Chemical sunscreens tend to protect against UVB radiation. " + G17,
     tags=(GR,))

card("Physical sun barriers such as {{c1::zinc oxide}} block both UVA and UVB and are more protective than chemical sunscreens.",
     grabb="Physical sun barriers, such as zinc oxide, block both UVA and UVB and are more protective. " + G17,
     tags=(GR,))

card("Photoaged skin is hallmarked by fine and coarse {{c1::wrinkles}}, roughness, laxity, scaling, and dryness with increased risk of benign and malignant lesions.",
     grabb="Photoaged skin is hallmarked by fine and course wrinkles, roughness, laxity, scaling, and dryness with an increased risk of benign and malignant lesions. " + G17,
     tags=(GR,))

card("{{c1::Solar elastosis}} describes a photodamaged dermal extracellular matrix with abnormal elastin and decreased, disorganized collagen fibrils.",
     grabb="On a molecular level, solar elastosis describes a photodamaged extracellular matrix of dermis with abnormal elastin and decreased, disorganized collagen fibrils. " + G17,
     tags=(GR,))

card("{{c1::Retinoids}} reverse sun damage by increasing dermal collagen production, inducing epidermal hyperplasia, and decreasing keratinocyte and melanocyte atypia.",
     grabb="Retinoids are commonly used to reverse the effects of sun damage by increasing collagen production in the dermis, inducing epidermal hyperplasia, and decreasing keratinocyte and melanocyte atypia. " + G17,
     tags=(GR,))

if __name__ == "__main__":
    print(len(ROWS), "cards in section 1")
