import sys, os; sys.path.insert(0, os.path.expanduser("~/mnt/Anki/_ClaudeProject/scripts")); import upd
SOURCES = ["Gap-check of the existing 260-note set against the ISE Skin lesions deck (87 questions) and Melanoma deck (23 questions), 2010-2024", "Michigan ch 14 (cutis laxa), Michigan ch 1, Janis ch 1 for the cutis laxa correction"]
I = " [ASPS in-service rationale]"
XT = {}
SK = "!!PSU::Board.Recall::Skin"; ME = "!!PSU::Board.Recall::Melanoma"
HUR = ('<br><b>Table (unnumbered). Hurley classification of hidradenitis suppurativa.</b><br><table border="1" cellpadding="3" style="border-collapse:collapse;"><tr><th>Stage</th><th>Findings</th></tr>'
       '<tr><td>I</td><td>Transient nonscarring inflammatory lesions</td></tr><tr><td>II</td><td>Separate lesions: recurrent abscesses with tunnel formation and scarring, separated by normal-looking skin</td></tr>'
       '<tr><td>III</td><td>Coalescent lesions with tunnel formation, scarring and inflammation</td></tr></table>')
HS = "The disease is classified according to the Hurley classification: stage I as transient nonscarring inflammatory lesions; stage II as separate lesions consisting of recurrent abscesses with tunnel formation and scarring, and single or multiple lesions separated by normal-looking skin; and stage III as coalescent lesions with tunnel formation, scarring and inflammation."

NEW = [
dict(t="Hidradenitis suppurativa affects {{c1::apocrine}} gland-bearing skin of the axillae, inframammary folds, groin and perineum.",
     a="Hidradenitis suppurativa (HS) is an inflammatory skin disease with a characteristic clinical presentation of recurrent or chronic painful or suppurating lesions in the apocrine gland-bearing regions. It is characterized by multiple nodules, abscesses, tunnels, and scars most commonly in the axillae, inframammary folds, groin, perigenital, and perineal region."+I, tags=[SK]),
dict(t="Hurley stage {{c1::II}} hidradenitis has recurrent abscesses with tunnels and scarring, separated by normal-looking skin.", a=HS+I+HUR, tags=[SK]),
dict(t="Hurley stage {{c1::III}} hidradenitis has coalescent lesions with tunnel formation, scarring and inflammation.", a=HS+I+HUR, tags=[SK]),
dict(t="First-line therapy for mild hidradenitis suppurativa is topical {{c1::clindamycin}}.",
     x="mild: a few abscesses without sinus tracts or scarring",
     a="Clindamycin applied topically is often used as a first-line therapy for mild hidradenitis. In a randomized, placebo-controlled trial, patients treated with twice-daily topical application of 1% clindamycin solution were found to have significantly less disease burden."+I, tags=[SK]),
dict(t="The lowest recurrence after surgery for hidradenitis suppurativa follows {{c1::wide excision}}.",
     x="recurrence: wide excision 13%, local excision 22%, deroofing 27%<br>all hair-bearing skin with a 1 to 2 cm clear margin",
     a="A systematic review by Mehdizadeh et al. concluded that a lower recurrence rate was found in procedures with wide excision (overall, 13%; primary closure, 15%; using flaps, 8%; grafting, 6%) compared with local excision (22%) or deroofing (27%).<br>Radical resection of all hair-bearing skin with a 1- to 2-cm clear margin of normal tissue is the gold standard and the most important factor in reducing risk of recurrence."+I, tags=[SK]),
dict(t="The highest density of eccrine sweat glands is on the {{c1::palms and soles}}.",
     x="absent from the vermilion, nail bed, external auditory canal, nipples, labia minora, glans penis and clitoris",
     a="Eccrine sweat glands are distributed throughout the body, except the vermilion border of the lip, nail bed, external auditory canal, nipples, labia minora, glans penis, and clitoris. The palms and soles have the highest density of eccrine sweat glands in the body."+I, tags=[SK]),
dict(t="The factor most associated with a high risk of recurrence of basal cell carcinoma is {{c1::perineural involvement}}.",
     x="others: poorly defined borders, recurrent lesion, immunosuppression, prior radiotherapy site, aggressive subtype",
     a="Perineural involvement is the factor most associated with high risk for recurrence of basal cell carcinoma. Poorly defined borders, a recurrent lesion, an immunosuppressed patient, the site of prior radiotherapy, perineural involvement, and an aggressive histologic subtype (morpheaform, basosquamous, sclerosing, mixed infiltrative, or micronodular) are the factors associated with a high risk for recurrence of basal cell carcinoma."+I, tags=[SK]),
dict(t="Multiple actinic keratoses in an area of chronic sun damage are first treated with {{c1::topical field-directed therapy}}.",
     x="5-fluorouracil, imiquimod, diclofenac, ingenol mebutate<br>cryotherapy for solitary or few lesions",
     a="Topical field-directed therapy is the most appropriate initial next step in treatment of multiple, widespread actinic keratoses within an area of chronic sun damage. Topical medications include 5-fluorouracil (5-FU), imiquimod, diclofenac sodium, and ingenol mebutate.<br>The most commonly used method of treatment for patients with solitary or few lesions is cryotherapy."+I, tags=[SK]),
dict(t="The most common neoplasm arising in a nevus sebaceous is the benign {{c1::trichoblastoma}}.",
     x="most common malignant tumor: basal cell carcinoma",
     a="Excision of nevus sebaceous is performed because of the cosmetic concerns and risk of secondary tumors. The most common neoplasia is trichoblastoma, which is a benign tumor, although more than 40 types of secondary tumors have been described. The most common malignant tumor is basal cell carcinoma."+I, tags=[SK]),
dict(t="Initial treatment of pyoderma gangrenosum is {{c1::systemic steroids}} or immunosuppression, with surgery a last resort.",
     x="surgery may exacerbate the condition",
     a="It is believed the disease is immune-related, such that initial treatments may be primarily medical, including systemic steroids or immunosuppression. Generally speaking, surgery is reserved as a last resort as it is believed that further surgery may exacerbate the condition."+I, tags=[SK]),
dict(t="For squamous cell carcinoma, Mohs surgery cures {{c1::97%}} of primary tumors and up to 95% of recurrent ones.",
     a="Mohs micrographic surgical technique has demonstrated cure rates of 97% for primary squamous cell carcinomas and up to 95% for recurrent squamous carcinomas."+I, tags=[SK]),
dict(t="Xanthelasmata are benign lipid deposits of the eyelids and are excised with {{c1::no margin}}.",
     a="The patient presents with xanthelasmata, which are localized accumulation of lipid deposits on the eyelids. As the lesions are benign, there is no indication for Mohs micrographic surgery and no margins are required."+I, tags=[SK]),
dict(t="Cylindromas are surgically excised because they may undergo {{c1::malignant transformation}}.",
     x="benign adnexal tumor of the scalp and face<br>high recurrence rates",
     a="Cylindromas are benign adnexal tumors showing an eccrine and an apocrine differentiation. They are found most commonly on the scalp and face, and are more common in women. Cylindromas may undergo malignant transformation, and therefore surgical excision is typically recommended, with close postoperative follow-up given high recurrence rates."+I, tags=[SK]),
dict(t="Multiple cylindromas, spiradenomas and trichoepitheliomas occur in {{c1::Brooke-Spiegler}} syndrome.",
     x="autosomal dominant with variable penetrance",
     a="Patients with Brooke-Spiegler syndrome have multiple spiradenomas, cylindromas, and trichoepitheliomas.<br>Multiple cylindromas can be seen in patients with Brooke-Spiegler syndrome as an autosomal dominant trait with variable penetrance."+I, tags=[SK]),
dict(t="A {{c1::spiradenoma}} is a benign dermal neoplasm presenting as a small, solitary, painful nodule, often with a bluish hue.",
     x="ages 15 to 35<br>completely excised: reassurance and observation",
     a="The most appropriate next step in management of a completely excised spiradenoma is reassurance and observation. Spiradenomas are well-differentiated, benign, dermal neoplasms. Most spiradenomas are seen in patients between 15 to 35 years of age. They usually present as small, solitary, painful nodules that can grow to several centimeters, often with a bluish hue."+I, tags=[SK]),
dict(t="Trichoepitheliomas are benign neoplasms of follicular differentiation, and once diagnosed {{c1::no further measures}} are needed.",
     x="multiple yellowish-pink translucent papules on the cheeks, eyelids and nasolabial area<br>can be confused with basal cell carcinoma",
     a="Trichoepitheliomas are neoplasms of follicular differentiation. Trichoepithelioma usually presents as multiple, yellowish-pink, translucent papules distributed symmetrically on the cheeks, eyelids, and nasolabial area. Lesions are benign but can be confused with basal cell carcinomas clinically and histologically. As they are benign, no further measures should be taken."+I, tags=[SK]),
dict(t="The most common malignant tumor of the hand is {{c1::squamous cell carcinoma}}.",
     x="about 75% of malignant skin lesions on the hand<br>basal cell carcinoma 10%, melanoma 3%",
     a="Malignant tumors are uncommon in the hand, and squamous cell cancer is by far the most common malignant tumor. Approximately 75% of malignant skin lesions on the hand are squamous cell cancer. Basal cell cancer is a common malignant skin tumor but only accounts for about 10% of hand skin cancers. Melanoma is unusual on the hand; it is responsible for about 3% of hand tumors."+I, tags=[SK]),
dict(t="Warts on the hands are most commonly caused by human papillomavirus types {{c1::2 and 4}}.",
     a="The cause of warts is the human papilloma virus (HPV). There are more than 100 known types of HPV. Types 2 and 4 are the most common cause of warts on the hands."+I, tags=[SK]),
dict(t="For basal cell carcinomas 2 cm or less, a {{c1::3 mm}} margin gives at least a 95% chance of cure.",
     x="most articles recommend 4 mm",
     a="Most articles recommend a 4-mm margin. A recent meta-analysis of the literature concluded that for basal cell carcinomas 2 cm or less, a 3-mm margin is sufficient to achieve at least a 95% chance of cure."+I, tags=[SK]),
dict(t="A glomus tumor presents with pain, point tenderness, and sensitivity to {{c1::cold}}.",
     x="benign hamartoma of the glomus body, a thermoregulatory structure",
     a="Glomus tumors are benign hamartomas originating from the glomus body, a structure comprised of vascular and neural elements that is responsible for thermoregulation in the skin. These often inconspicuous tumors present with pain, point tenderness, and sensitivity to cold."+I, tags=[SK]),
dict(t="On MRI, a glomus tumor appears as a bright, discrete mass on {{c1::T2}}-weighted images.",
     x="radiographs may show cortical erosion of the adjacent bone",
     a="X-ray studies may show cortical erosion of the bone adjacent to the lesion, and ultrasonography can provide confirmation. MRI is the most accurate imaging modality and the tumor appears as a bright, discrete mass on T2-weighted images."+I, tags=[SK]),
dict(t="Advanced rhinophyma is treated by excision with {{c1::secondary epithelialization}}.",
     x="end stage of acne rosacea with sebaceous gland overgrowth<br>early stages: isotretinoin and antibiotics<br>skin grafting unnecessary",
     a="Rhinophyma occurs on the far end of progressive acne rosacea involving the sebaceous glandular overgrowth of the skin. In early stages, rhinophyma can be treated with isoretinoin and antibiotics; however, in advanced states it needs to be resected. Since the procedure resects the skin to mid-dermis, skin grafting or other coverage is unnecessary and can lead to unsatisfactory aesthetic results. The best option is excision with secondary epithelialization."+I, tags=[SK]),
dict(t="Pilar cysts originate from the {{c1::outer root sheath}} of the hair and are the most common cutaneous cyst of the scalp.",
     x="also called trichilemmal cysts",
     a="Pilar cysts, also known as trichilemmal cysts, originate from the outer root sheath of the hair shaft. They are commonly found on the scalp where they are the most common cutaneous cyst."+I, tags=[SK]),
dict(t="Seborrheic keratoses often contain cystic inclusions of keratinous material called {{c1::horn cysts}}.",
     a="They arise from the basal layer of the epidermis and are composed of well-differentiated basal cells. They often contain cystic inclusions of keratinous material called horn cysts."+I, tags=[SK]),
dict(t="Cutaneous angiosarcoma is most commonly found on the {{c1::face and scalp}} of older Caucasian men.",
     x="purple plaque mistaken for a bruise or cellulitis<br>frequently multifocal: wide local excision, often with radiation",
     a="Angiosarcoma is a rare (2% of all soft-tissue sarcomas) but highly aggressive tumor that is most commonly found in the face and scalp in older Caucasian men. It appears initially as a purple plaque which is often confused with a bruise or cellulitis, which can delay diagnosis. It is frequently multifocal, and local recurrences are common, so wide local excision is recommended, frequently combined with radiation therapy."+I, tags=[SK]),
dict(t="{{c1::Stewart-Treves}} syndrome is an upper extremity lymphangiosarcoma that occurs in postmastectomy patients.",
     x="first step: tissue diagnosis by incisional biopsy",
     a="Stewart-Treves syndrome is an aggressive but rare upper extremity lymphangiosarcoma that occurs in postmastectomy patients. Initial tissue diagnosis, via incisional biopsy, is the critical first step in management."+I, tags=[SK]),
dict(t="The infection usually responsible for purpura fulminans is {{c1::Neisseria meningitidis}}.",
     x="septic shock with hemorrhagic bullae and massive desquamation",
     a="Purpura fulminans is a rapidly evolving autoimmune syndrome of septic shock and hemorrhagic bullae that can result in massive desquamation and is frequently fatal. Management includes prompt recognition of the infection (which is usually due to Neisseria meningitidis), initiation of broad-spectrum antibiotics, mechanical ventilation, and aggressive fluid resuscitation with inotropic support."+I, tags=[SK]),
dict(t="Dimpling of a dermatofibroma with lateral compression is the {{c1::Fitzpatrick}} sign.",
     a="They are diagnosed based on physical examination and commonly display a Fitzpatrick sign, which is the dimpling or retraction of the lesion beneath the skin with lateral compression."+I, tags=[SK]),
dict(t="Patients with cutis laxa are at higher risk of {{c1::ventral hernia}} formation.",
     x="scar formation and healing appear normal",
     a="Cutis laxa patients are at a higher risk for ventral hernia formation. Cutis laxa is a rare condition with hypoelasticity of the skin from a defect in elastin fibers. There is an increased risk of hernia formation. Scar formation and healing appear normal."+I, tags=[SK]),
dict(t="Before dermatologic surgery, aspirin taken for known cardiovascular disease is {{c1::not withheld}}.",
     x="withholding causes platelet rebound and a prothrombotic state<br>no significant increase in bleeding complications",
     a="For this patient with increased risk of cardiovascular events, the safest approach is not to withhold aspirin prior to dermatologic surgery. Withholding of daily aspirin in patients with known cardiovascular disease can lead to a platelet rebound phenomenon featuring increased thromboxane production, decreased fibrinolysis, and a prothrombotic state. Several studies revealed no significant increase in the risk of bleeding complications after cutaneous surgery in patients who continued taking aspirin perioperatively."+I, tags=[SK]),
dict(t="Cutaneous squamous cell carcinomas larger than 2 cm are {{c1::twice}} as likely to recur and {{c2::three times}} as likely to metastasize.",
     a="Squamous cell carcinomas of the skin larger than 2 cm are twice as likely to recur locally and three times as likely to metastasize than tumors that are less than 2 cm in diameter."+I, tags=[SK]),
dict(t="Of the malignancies that develop in large congenital nevi, {{c1::50%}} do so by age 3 years and {{c2::70%}} by puberty.",
     a="While the overall lifetime risk of congenital nevomelanocytic lesions is estimated in the 5 to 12% range, giant nevi tend to transform earlier. Some studies suggest that 50% of the malignancies that do develop in large nevi do so by age 3 years, and 70% occur by puberty."+I, tags=[ME]),
dict(t="In Gorlin syndrome, {{c1::5-10%}} of patients develop medulloblastoma.",
     a="The patient has basal cell nevus (Gorlin) syndrome. Clinical characteristics include multiple basal cell carcinomas, odontogenic cysts of the mandible, facial dysmorphism, and skeletal abnormalities of the vertebrae, skull, and ribs. 5 to 10% of patients will develop medulloblastoma."+I, tags=[SK]),
]

UPD = {
 "2SHG1QNYYY": dict(set=dict(t="{{c1::Cutis laxa}} results from a defect in elastic fibers and is {{c2::not}} a contraindication to surgery."),
     add=dict(x="[MICHIGAN: ch 1 defective collagen synthesis with hyperextensible skin; ch 14 defect in elastic fibers]",
              m="Cutis laxa: Defect in elastic fibers. Skin hangs loose from folds. Wound healing unaffected. Patients with cutis laxa do not have impaired wound healing and can be candidates for surgery, while those with cutis hyperelastica have wound healing difficulties and may not tolerate surgery. [Michigan Ch. 14]",
              a="Cutis laxa is a rare condition with hypoelasticity of the skin from a defect in elastin fibers. The skin does not spring back in place immediately upon being stretched, as compared to Ehlers-Danlos syndrome, where the skin springs back without wrinkling."+I),
     tags_add=[upd.tag("michigan", 14)],
     why="Michigan ch 14, Janis ch 1 and the in-service rationale all define cutis laxa as an elastic fiber defect with lax skin that does not spring back. The stem repeated one Michigan ch 1 line (defective collagen synthesis, hyperextensible skin), which is the description of Ehlers-Danlos. Both cloze answers are unchanged."),
 "gGInjCLwuk": dict(sub=dict(x=("REVIEW OF PRS: 10%-20% over 10 years - use Grabb for boards.]", "REVIEW OF PRS: 10%-20% over 10 years; IN-SERVICE: about 10%]")),
     add=dict(a="While the true rate of malignant transformation of actinic keratosis remains unknown, best estimates report the progression rate to squamous cell or basal cell carcinoma is 10%.<br>The likelihood of malignant transformation to squamous cell carcinoma (SCC) is approximately 10%."+I), tags_add=[SK],
     why="Two in-service items (answer 10%) were added to the discrepancy line, and the appended advice to use the Grabb figure was removed because the in-service answer differs from it. The card keeps its Needs.Review tag: the tested number depends on the source."),
 "BuRmSEWfJh": dict(add=dict(a="Xeroderma pigmentosum (XP) is an autosomal recessive disorder demonstrating defective DNA repair. The most common defect in XP is a genetic defect whereby nucleotide excision repair (NER) enzymes are mutated, leading to a reduction in or elimination of NER."+I), tags_add=[SK]),
 "kmHQgpdxHF": dict(add=dict(a="About 80% of Merkel cell carcinomas are secondary to polyomavirus infection."+I), tags_add=[SK]),
 "t50fLFDYxC": dict(add=dict(a="As there is a high rate of occult nodal metastasis, and nodal status is associated with mortality rates, biopsy of the sentinel node is recommended for all cases regardless of primary tumor size."+I), tags_add=[SK]),
 "z26DiYr1MP": dict(add=dict(a="Merkel cell carcinoma is a radiosensitive tumor, and postoperative adjuvant radiation therapy has been shown to decrease local recurrence."+I), tags_add=[SK]),
 "MDuoA9RjWh": dict(add=dict(a="Given the patient's age, malignant transformation is very rare (around 2.5%). Until recently, the most common transformation has been thought to be basal cell carcinoma (1.1%). However, it is now thought that many of these were trichoblastomas."+I), tags_add=[SK]),
 "CdvqI4v4X9": dict(add=dict(a="Most DFSPs occur on the trunk (42%), followed by the upper extremities (23%), lower extremities (18%), then the head and neck (16%)."+I), tags_add=[SK]),
 "AtbCy08zpG": dict(add=dict(a="Using 1-cm margins around the primary tumor leaves residual microscopic tumor in more than 70% of patients, 2-cm margins in 20 to 40% of patients, 3-cm margins in 9 to 15.5% of patients.<br>Margins required for DFSP need to be no less than 2 cm for an acceptable non-recurrence rate. Predicted rate of recurrence is anywhere from 11 to 20% with a 3-cm margin."+I), tags_add=[SK]),
 "SJh7kbqt8/": dict(add=dict(a="Mohs micrographic surgery has demonstrated to have a much lower recurrence rate, with multiple studies demonstrating less than 10%. Subsequently, Mohs micrographic surgery is the best initial treatment plan for complete resection of DFSP."+I), tags_add=[SK]),
 "1jxq65wxOP": dict(add=dict(a="Patients with inoperable, recurrent, or metastatic disease may benefit from imatinib which is a tyrosine kinase inhibitor. It acts by inhibiting the platelet-derived growth factor receptor tyrosine kinase."+I), tags_add=[SK]),
 "PK0OmW4Tru": dict(add=dict(a="After thickness, ulceration is the most important prognostic indicator for melanoma, and has become an important component of T staging. Mitotic rate is no longer a factor in determining T stage, whereas ulceration is."+I), tags_add=[ME]),
 "klDldtEWdy": dict(add=dict(a="Nodular melanomas are the second most common subtype (10 to 20%) and are commonly seen in the trunk, head, and neck with a slightly increased incidence in men. These lesions are often dark and dome-shaped and have the appearance of a blood blister."+I), tags_add=[ME]),
 "m6pNTNjm9r": dict(add=dict(a="Apocrine glands are located in the areola, axilla, labia majora, scrotum, prepuce, periumbilical, and perianal areas. Their ducts deposit sweat into hair follicles."+I), tags_add=[SK]),
}
DUP_OK = []
NOTES = [
 "Gap-check only: the chapter already had 260 notes from Grabb, Janis, Michigan and Review of PRS. All 110 questions in the in-service Skin lesions and Melanoma decks were checked against the whole collection. Melanoma was already fully carded; the 33 new cards are skin-lesion facts, the largest gap being hidradenitis suppurativa, which had no card at all.",
 "CORRECTION 2SHG1QNYYY (cutis laxa): the stem said defective collagen synthesis with hyperextensible skin, copied from Michigan ch 1. Michigan ch 14, Janis ch 1 and the in-service rationale say elastic fiber defect with lax skin. The stem was changed and Michigan's internal inconsistency recorded in Extra.",
 "gGInjCLwuk (actinic keratosis transformation rate) stays tagged Needs.Review: Grabb gives 0.60% at 1 year and 2.57% at 4 years, the in-service answer is about 10%. The card still tests the Grabb numbers; decide which number you want to recall.",
 "jCJeBrTP9I (acral lentiginous melanoma prognosis, answer 'stage') was checked against the question: 'Tumor stage' is the keyed answer, so the card was left as written even though the rationale stresses thickness.",
 "Desmoid tumor items in the Skin lesions deck are carded with chapter 109 (abdominal wall). Keloid radiation timing was already carded in chapter 3.",
 "No figures added: the new cards are not in a figure-required category except the Hurley classification, which carries its table.",
]
# ---------------- figure rerun (Card Instructions v15, section U.9), 2026-10-09: figures and tables only
import figrun
_TB = '<table border="1" cellpadding="3" style="border-collapse:collapse;">'
def _tbl(cap, head, rows, foot=""):
    h = "<tr>" + "".join(f"<th>{c}</th>" for c in head) + "</tr>"
    b = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f"<b>{cap}</b><br>" + _TB + h + b + "</table>" + (f"<br>{foot}" if foot else "")
def _fig(cap, file, w=450): return f'{cap}<br><img src="{file}" style="width: {w}px;">'
TJ161 = _tbl("Table 16.1. Contents of skin layers.", ["", "Cells", "Appendages", "Function/Responses"], [
 ["Epidermis", "Keratinocyte (predominant)", "", "Protective barrier"],
 ["", "Melanocyte", "", "Pigmentation UV protection"],
 ["", "Langerhans cell", "", "Immunity (antigen presentation)"],
 ["", "Merkel cell", "", "Constant touch and pressure Static two-point discrimination"],
 ["Dermis", "Fibroblast", "", "Collagen/elastic fiber<br>Ground substance"],
 ["", "Macrophage", "", "Scavenger"],
 ["", "Mast cell", "Hair follicle", "Allergic response"],
 ["", "", "Sebaceous gland", "Sebum"],
 ["", "", "Eccrine sweat gland", "Thermoregulation"],
 ["", "", "Apocrine sweat gland", "Sweat"],
 ["", "", "Naked nerve fiber", "Pain<br>Temperature<br>Chemoreceptor"],
 ["", "", "Meissner's corpuscle", "Light touch<br>Dynamic two-point discrimination"],
 ["", "", "Pacinian corpuscle", "Vibration<br>Deep pressure"],
 ["", "", "Bulb of Krause", "Temperature (cold)"],
 ["", "", "Ruffini ending", "Sustained pressure Temperature (hot)"],
 ["Hypodermis", "Adipocyte", "", "Insulation<br>Energy"],
 ["Muscle", "Striated muscle cell", "", "Movement"]])
TJ162 = _tbl("Table 16.2. Five layers of epidermis.", ["Layer", "Cell Types", "Clinical Significance"], [
 ["Stratum corneum", "Nonviable keratinocytes", "Responsible for thickness of glabrous skin<br>Exfoliates with use of topical tretinoin"],
 ["Stratum lucidum", "Nonviable keratinocytes", ""],
 ["Stratum granulosum", "Marginally viable keratinocytes", "Thickens the most with tissue expansion"],
 ["Stratum spinosum", "Viable keratinocytes", ""],
 ["Stratum basale", "Mitotically active keratinocytes, mwelanocytes, tactile cells, nonpigmented granular dendrocytes", "Origin of various skin cancers"]])
TJ163 = _tbl("Table 16.3. Five types of collagen.", ["Type", "Structure", "Distribution"], [
 ["Type I", "Hybrid of two chains<br>Low in hydroxyzine and glycosylated hydroxyzine", "Bone<br>Tendon<br>Skin<br>Dentin<br>Ligament<br>Fascia<br>Arteries<br>Uterus"],
 ["Type II", "Relatively high in hydroxyzine and glycosylated hydroxyzine", "Hyaline cartilage<br>Eye tissues"],
 ["Type III", "High in hydroxyzine<br>Contains interchain disulfide bonds", "Skin<br>Arteries<br>Uterus<br>Bowel wall"],
 ["Type IV", "High in hydroxyzine and glycosylated hydroxyzine<br>May contain large globular regions", "Basement membrane"],
 ["Type V", "Similar to type IV", "Basement membrane"]])
TJ164 = _tbl("Table 16.4. Histologic findings in aging skin.", ["Epidermis", "Dermis"], [
 ["Compact laminated stratum corneum", "Dermal atrophy"],
 ["Flattened dermal–epidermal junction", "Fibroblasts enlarge and decrease mitotic activity"],
 ["Fewer layers of keratinocytes", ""],
 ["Melanocyte density decreases", "Pacini's and Meissner's corpuscles decrease in density by a third"],
 ["Langerhans cells decrease", "Decreased elastic fibers"],
 ["", "Increased ground substance"],
 ["", "Increased type III collagen"]])
TJ165 = _tbl("Table 16.5. Histologic findings in photoaging.", ["Epidermis", "Dermis"], [
 ["Atrophic and flat", "Dermoelastosis"],
 ["Loss of vertical polarity", "<i>Grenzzone</i> is characteristic"],
 ["Thick, ragged basement membrane", "Increased ground substance"],
 ["Pigmentary mottling", "Increased elastic fibers"]])
TJ201 = _tbl("Table 20.1. Fitzpatrick skin type classification.", ["Skin Type", "Characteristics", "Sun Exposure History"], [
 ["I", "Pale white, freckles, blue eyes, blond or red hair", "Always burns, never tans"],
 ["II", "Fair white, blue/green/hazel eyes, blond or red hair", "Usually burns, minimally tans"],
 ["III", "Cream white, any hair or eye color", "Sometimes burns, tans uniformly"],
 ["IV", "Moderate brown (Mediterranean)", "Rarely burns, always tans well"],
 ["V", "Dark brown (Middle Eastern)", "Rarely burns, tans easily"],
 ["VI", "Dark brown to black", "Never burns, tans easily"]])
TJ202 = _tbl("Table 20.2. Risk factors for recurrence of BCC and SCC.", ["", "Low Risk", "High Risk"], [
 ["<b>Location/size</b>", "&lt;20 mm trunk/extremity<br>≥10 mm cheek, forehead, scalp, neck<br>&lt;6 mm central face, genitalia, hands, feet", "≥20 mm trunk/extremity<br>&gt;10 mm cheek, forehead, scalp, neck<br>&gt;6 mm central face, genitalia, hands, feet"],
 ["<b>Defined borders</b>", "Well defined", "Poorly defined"],
 ["<b>Primary vs. recurrent</b>", "Primary", "Recurrent"],
 ["<b>Immunosuppression</b>", "–", "+"],
 ["<b>Prior radiotherapy</b>", "–", "+"],
 ["<b>Pathology</b>", "Nodular, superficial, keratotic, infundibulocystic", "Morpheaform, sclerosing, micronodular, mixed infiltrative, adenoid,* desmoplastic*"],
 ["<b>Perineural involvement</b>", "–", "+"],
 ["<b>Rapidly growing*</b>", "–", "+"],
 ["<b>Depth*</b>", "&lt;2 mm, Clark I–III", "&gt;2 mm, Clark IV and V"],
 ["<b>Lymphovascular invasion*</b>", "–", "+"],
 ["<b>Degree of differentiation*</b>", "Well differentiated", "Poorly differentiated"]],
 "*SCC only.<br>BCC, Basal cell carcinoma; SCC, squamous cell carcinoma.")
TJ203 = _tbl("Table 20.3. AJCC TNM melanoma staging classification, 2010.", ["Tumor Classification", "Depth of Invasion"], [
 ["TX", "Primary tumor cannot be assessed"],
 ["Tis", "Melanoma in situ"],
 ["T1", "&lt;1.0 mm"],
 ["T2", "1.01–2.0 mm"],
 ["T3", "2.01–4.0 mm"],
 ["T4", "&gt;4.0 mm"],
 ["<b>Node Classification</b>", ""],
 ["NX", "Cannot be assessed"],
 ["N1", "One node"],
 ["N2", "Two to three nodes"],
 ["N3", "Four or more nodes, matted, or in transit satellites with metastatic nodes"],
 ["<b>Metastatic Classification</b>", ""],
 ["M1a", "Metastases to skin, subcutaneous, distant nodes"],
 ["M1b", "Metastases to lung"],
 ["M1c", "Metastases to other viscera or any distant site combined with elevated serum LDH"]],
 "<i>AJCC</i>, American Joint Committee on Cancer; <i>TNM</i>, tumor-node-metastasis.<br>NOTE: a and b subcategories of T: a, without ulceration and mitosis 1/mm<sup>2</sup>; b, with ulceration or mitosis &gt;1/mm<sup>2</sup>.<br>NOTE: a, b, and c subcategories of N: a, micrometastasis (diagnosed after sentinel lymph node biopsy); b, macrometastasis (clinically positive nodes); c, in transit satellites without nodes (N2 only).")
TJ204 = _tbl("Table 20.4. Pathologic staging.", ["Stage", "Tumor", "Node", "Metastasis"], [
 ["Stage 0", "Tis", "N0", "N0"],
 ["Stage IA", "T1a", "N0", "N0"],
 ["Stage IB", "T1b<br>T2a", "N0<br>N0", "N0<br>N0"],
 ["Stage IIA", "T2b<br>T3a", "N0<br>N0", "N0<br>N0"],
 ["Stage IIB", "T3b<br>T4a", "N0<br>N0", "N0<br>N0"],
 ["Stage IIC", "T4b", "N0", "N0"],
 ["Stage IIIA", "T(1–4)a<br>T(1–4)a", "N1a<br>N2a", "N0<br>N0"],
 ["Stage IIIB", "T(1–4)b<br>T(1–4)a", "N1a or N2a<br>N1b, N2b, or N2c", "N0<br>N0"],
 ["Stage NIC", "T(1–4)b<br>Any T", "N1b, N2b, or N2c<br>N3", "N0<br>M0"],
 ["Stage IV", "Any T", "Any N", "M1"]])
TJ231 = _tbl("Table 23.1. Classification of congenital melanocytic nevi.", ["Size", "Comments"], [
 ["Small (&lt;1.5 cm<sup>2</sup>)", "Tan to brown, irregularly shaped maculae or papules with mottled freckling<br>Darken with puberty<br>May become elevated and develop hair"],
 ["Medium (M1: 1.5–10 cm<sup>2</sup>; M2: 10–20 cm<sup>2</sup>)", "Same properties as small congenital nevi"],
 ["Large (L1: &gt;20–30 cm<sup>2</sup>; L2: &gt;30–40 cm<sup>2</sup>)<br>Giant (G1: &gt;40 cm<sup>2</sup>; G2: &gt;60 cm<sup>2</sup>)", "Dark, hairy, with verrucous texture<br>Satellite lesions often present<br>Also called <i>bathing suit nevi, stocking,</i> or <i>coat-sleeve</i><br>May extend into the leptomeninges and have associated neurologic manifestations such as epilepsy<br>Those that overlie the vertebral column may be associated with spina bifida or meningomyelocele<br>May be associated with neurofibromatosis"]])
TM131 = _tbl("Table 13-1. Fitzpatrick classification of skin type.", ["", "Skin phototype", "Unexposed areas", "Tanning history"], [
 ["I", "Never tan, always burn", "Pale/milky white", "Red sunburn, painful swelling, skin peels"],
 ["II", "Sometimes tan, usually burn", "Very light brown, sometimes freckles", "Usually burn, pinkish or red coloring, light brown tan gradually develops"],
 ["III", "Usually tan, sometimes burn", "Light tan, brown, and olive", "Rarely burn with moderately rapid tanning response"],
 ["IV", "Always tan, rarely burn", "Brown, dark brown, or black", "Rarely burn with rapid tanning response"]])
TM132 = _tbl("Table 13-2. Anatomic sites of cutaneous melanoma according to sex.", ["Anatomic Site", "Men: Percent", "Men: Median age, y", "Women: Percent", "Women: Median age, y"], [
 ["Face", "8.2", "66", "10.1", "70"], ["Scalp", "5.1", "64", "2.0", "61"], ["Neck", "2.2", "57", "1.6", "56"],
 ["Anterior trunk", "16.3", "55", "7.7", "45"], ["Posterior trunk", "39.3", "55", "17.1", "48"], ["Genital region", "0.2", "59", "0.8", "65"],
 ["Upper extremity", "12.2", "58", "18.4", "59"], ["Lower extremity", "16.5", "52", "42.3", "56"]])
TM133 = _tbl("Table 13-3. Melanoma thickness grading.", ["Clark level", "Skin layer/depth", "5-y survival (%)"], [
 ["I", "In situ", "100"], ["II", "Papillary dermis", "88"], ["III", "Papillar-reticular dermis", "66"], ["IV", "Reticular dermis", "55"], ["V", "Subcutaneous", "22"],
 ["<b>Breslow depth (mm)</b>", "", "<b>5-y survival (%)</b>"],
 ["&lt;0.76", "", "89"], ["0.76–1.49", "", "75"], ["1.5–2.49", "", "58"], ["2.5–3.99", "", "46"], ["&gt;3.99", "", "25"]])
TM135 = _tbl("Table 13-5. Recommended surgical margins for melanoma excision.", ["Melanoma thickness (mm)", "Margin (cm)"], [
 ["In situ", "0.5"], ["&lt;1", "1"], ["1–4", "2"], ["&gt;4", "2–3 (controversial)"]])
TM136 = _tbl("Table 13-6. Tissue classification of soft tissue sarcomas.", ["Tissue of origin", "Benign soft tissue tumor", "Malignant soft tissue tumor"], [
 ["Fat", "Lipoma", "Liposarcoma"], ["Fibrous tissue", "Fibroma", "Fibrosarcoma"], ["Smooth muscle", "Leiomyoma", "Leiomyosarcoma"],
 ["Skeletal muscle", "Rhabdomyoma", "Rhabdomyosarcoma"], ["Cartilage", "Chondroma", "Chondrosarcoma"], ["Bone", "Osteoma", "Osteosarcoma"], ["Blood vessel", "Hemangioma", "Angiosarcoma"]])
TM137 = _tbl("Table 13-7. AJCC \"GTNM\" classification and stage groupings of soft tissue sarcomas.", ["Stage", "Description"], [
 ["<i>Histologic grade</i>", ""], ["G1", "Well-differentiated"], ["G2", "Moderately well-differentiated"], ["G3", "Poorly differentiated"], ["G4", "Undifferentiated"],
 ["<i>Primary tumor size</i>", ""], ["T1", "Tumor ≤5 cm in greatest diameter"], ["T2", "Tumor &gt;5 cm in greatest diameter"],
 ["<i>Regional lymphatic involvement</i>", ""], ["N0", "No known metastases to lymph nodes"], ["N1", "Verified metastases to lymph nodes"],
 ["<i>Distant metastasis</i>", ""], ["M0", "No known distant metastases"], ["M1", "Known distant metastases"]]) + \
 "<br>" + _TB + "<tr><th>Stage</th><th>Groupings</th><th>5-y survival (%)</th></tr>" + "".join(f"<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>" for a, b, c in [
 ("IA", "G1, T1, N0, M0", "80"), ("IB", "G1, T2, N0, M0", ""), ("IIA", "G2, T1, N0, M0", "60"), ("IIB", "G2, T2, N0, M0", ""),
 ("IIIA", "G3-4, T1, N0, M0", "35"), ("IIIB", "G3-4, T2, N0, M0", ""), ("IVA", "Any G, any T, N1, M0", "&lt;10"), ("IVB", "Any G, any T, N1, M1", "")]) + "</table>"
TG171 = ("<b>Table 17.1. Recommended surgical margins of wide excisions of nonmelanocytic tumors of the skin and soft tissue.</b><br>" + _TB +
 "<tr><th colspan=\"2\">Horizontal margin</th></tr>"
 "<tr><td>Basal cell carcinoma</td><td>Low risk: 4 mm<br>High risk: 5-10 mm</td></tr>"
 "<tr><td>Squamous cell carcinoma</td><td>Low risk: 4-6 mm<br>High risk: 10 mm</td></tr>"
 "<tr><td>Merkel cell carcinoma</td><td>10-20 mm</td></tr>"
 "<tr><td>Sarcoma</td><td>Low risk: 10 mm<br>High risk: 20 mm</td></tr>"
 "<tr><th colspan=\"2\">Vertical margin</th></tr>"
 "<tr><td>With fat layer</td><td>Tumors that are limited to the dermis</td></tr>"
 "<tr><td>With deep fascia</td><td>Tumors that extend into the fat layer</td></tr>"
 "<tr><td>With skeletal muscle</td><td>Tumors that extend into the deep fascia</td></tr>"
 "<tr><td>With the membranes of deeper structures such as cartilage or bone</td><td>Tumors that extend into skeletal muscle</td></tr>"
 "<tr><td>With deeper structures like cartilage or bone</td><td>Tumors that extend into membranes of deeper structures like cartilage or bone</td></tr>"
 "<tr><th colspan=\"2\">Others</th></tr>"
 "<tr><td colspan=\"2\">The margins of wide tumor excisions that occur in anatomically complicated and special regions (eg, eyelid, vulva, penis, finger/toe tip, and ear) will vary on a case-by-case basis. This is also true for soft-tissue tumors. In general, at least one layer of barrier structure should be excised. For example, for tumors that are limited to the fat layer, the deep fascia of skeletal muscle is considered as the barrier structure and should be removed with the tumor upon wide excision.</td></tr></table>")
TG172 = _tbl("Table 17.2. Indication for Mohs excision in primary lesions.", ["Indication"], [
 ["Areas with high rate of treatment failure (periorbital, periauricular, nose, paranasal)"],
 ["Tumor with poorly delineated clinical borders or arising from scar tissue"],
 ["Tumors with aggressive malignant features"],
 ["SCC: Breslow depth &gt;2 mm, poorly differentiated or undifferentiated, spindle cell, acantholytic, sclerosing, small cell, clear cell, lymphoepithelioma-like, sarcomatoid"],
 ["BCC: Morpheaform (sclerosing), micronodular, basosquamous(metatypical), infiltrating"],
 ["Location in critical structures such as the eyelid or where desirable to preserve as much uninvolved tissue as possible"],
 ["1. Perineural invasion"],
 ["1. Dermatofibrosarcoma protuberans"],
 ["Microcystic adnexal carcinoma"]], "BCC, basal cell carcinoma; SCC, squamous cell carcinoma.")
TN291 = _tbl("Neligan V1 Table 29.1. Clinical staging (Union for International Cancer Control).", ["", "", "", ""], [
 ["<b>Carcinoma of the skin (general staging system)</b>", "", "", ""],
 ["Stage 0", "Tis", "N0", "M0"], ["Stage I", "T1", "N0", "M0"], ["Stage II", "T2", "N0", "M0"], ["Stage III", "T3", "N0", "M0"],
 ["", "T1, 2, 3", "N1", "M0"], ["Stage IVA", "T1, 2, 3", "N2, 3", "M0"], ["", "T4", "Any T", "M0"], ["Stage IVB", "Any T", "Any N", "M1"],
 ["<b>Carcinoma of the skin of the eyelid</b>", "", "", ""],
 ["Stage 0", "Tis", "N0", "M0"], ["Stage IA", "T1", "N0", "M0"], ["Stage IB", "T2a", "N0", "M0"], ["Stage IIA", "T2b, T2c, T3", "N0", "M0"],
 ["Stage IIB", "T4", "N0", "M0"], ["Stage IIIA", "Any T", "N1", "M0"], ["Stage IIIB", "Any T", "N2", "M0"], ["Stage IV", "Any T", "Any N", "M1"]])
TN301 = _tbl("Neligan V1 Table 30.1. \"ABCDE\" rule.", ["", ""], [
 ["A", "Asymmetrical lesion"], ["B", "Border irregular"], ["C", "Color – multiple/variegated"], ["D", "Diameter &gt;6 mm"], ["E", "Evolution – history of change"]])
TN302 = _tbl("Neligan V1 Table 30.2. WHO classification of melanoma subtypes.", ["Group", "Pathway", "Subtype", "CSD"], [
 ["A", "I", "SSM", "Low"], ["", "II", "LLM", "High"], ["", "III", "Desmoplastic melanomas (DM)", "High"],
 ["B", "IV", "Spitz melanomas", "Not associated"], ["", "V", "Acral melanomas", "Not associated"], ["", "VI", "Mucosal melanomas", "Not associated"],
 ["", "VII", "Melanomas arising in congenital nevi", "Not associated"], ["", "VIII", "Melanomas arising in blue nevi", "Not associated"], ["", "IX", "Uveal melanomas", "Not associated"],
 ["C", "Any", "NM", "±"]])
TN303 = _tbl("Neligan V1 Table 30.3. Clark's levels for depth of melanoma invasion.", ["Clark's level", "Anatomical depth of melanoma invasion"], [
 ["I", "Confined to the epidermis (melanoma <i>in situ</i>)"], ["II", "Into the papillary dermis, but do not fill or expand this layer"],
 ["III", "Fill or expand the papillary dermis and reach the junction with the reticular dermis"], ["IV", "Into the reticular dermis"], ["V", "Into subcutaneous tissue"]])
TN304 = _tbl("Neligan V1 Table 30.4. Summary of NCCN recommendations for imaging in patients at diagnosis or resected with no evidence of residual disease.", ["Stage (AJCC 8th Edition)", "Baseline imaging", "Surveillance imaging"], [
 ["0 (in situ)", "None", "None"], ["IA, IB, IIA", "None", "None"],
 ["IIB, IIC", "Consider cross-sectional", "Consider cross-sectional ± brain MRI every 3–12 months for 2 years followed by every 6–12 months until 5 years"],
 ["IIIA<sup>b</sup>", "Consider cross-sectional", ""],
 ["IIIB,<sup>b</sup> IIIC,<sup>b</sup>", "Cross-sectional ± brain MRI", ""],
 ["IV", "Cross-sectional ± brain MRI", ""]],
 "<sup>a</sup>Cross-sectional imaging is either computed tomography (CT) or positron emission tomography (PET)/CT (the latter may be more sensitive), with intravenous contrast for the CT unless contraindicated.<br><sup>b</sup>Consider adding ultrasound of nodal basin if completion regional lymphadenectomy not carried out.")
TN305 = _tbl("Neligan V1 Table 30.5. Prospective randomized trials addressing surgical excision margins for primary cutaneous melanoma.",
 ["Surgical trials", "Breslow thickness (mm)", "Number of randomized patients (N analyzed)", "Treatment comparisons, in cm (N patients)", "Primary site", "Outcome time points, years (average follow-up)", "Risk ratios (95%CIs) (narrow: wide)", "References"], [
 ["<b>Thin melanoma</b>", "", "", "", "", "", "", ""],
 ["French Cooperative Study (French)", "≤2<br>≤0.5<br>0.5–1.0<br>1.01–1.5<br>≥1.5<br>Missing", "337 (326)<br>18<br>141<br>105<br>61<br>1", "2 vs. 5<br>(167 vs. 170)", "Extremities, trunk, head, and neck", "5 and 10<br>(16)", "Local: 0.26 (0.03, 2.27)<br>Nodal: 1.21 (0.56, 2.62)<br>Distant: 0.41 (0.13, 1.28)<br>Death: 1.13 (0.72, 1.78)", "Khayat et al. (2003)<br>Banzet et al. (1993)"],
 ["Swedish Melanoma Study Group I (SMSGI)", "≤2<br>&lt;0.5–1.0<br>&gt; 1–2", "989 (989)<br>244<br>745", "2 vs. 5<br>(476 vs. 513)", "Trunk, limbs", "5 and 10<br>(11)", "Local: 0.65 (0.16, 2.69)<br>Nodal: 1.24 (0.90, 1.70)<br>Distant: 1.08 (0.79, 1.46)<br>Death: 0.94 (0.76, 1.17)", "Ringborg et al. (1996)<br>Cohn-Cedermark et al. (2000)"],
 ["WHO Melanoma Program (WHO)", "≤2<br>≤0.5<br>0.51–1.0<br>1.1–1.5<br>1.51–2.0<br>≥2.1<br>Missing", "703 (612)<br>112<br>244<br>148<br>97<br>9<br>2", "1 vs. 3<br>(305 vs. 307)", "Trunk, limbs", "4, 8, 12<br>(&gt;8)", "Local: 2.68 (0.72, 10.02)<br>Nodal: 0.88 (0.50, 1.55)<br>Distant: 1.22 (0.61, 2.44)<br>Death: 0.85 (0.57, 1.27)", "Veronesi et al. (1988)<br>Veronesi and Cascinelli (1991)<br>Cascinelli (1998)"],
 ["<b>Combined (1–4 mm)</b>", "", "", "", "", "", "", ""],
 ["MelMarT", "&gt;1<br>1–2<br>2–4<br>&gt;4", "400 (377)<br>223<br>121<br>33", "1 vs. 2<br>(185 vs. 192)", "Trunk, extremities, head, and neck", "1<br>(&gt;1)", "None reported", "Moncrieff et al. (2018)"],
 ["Intergroup Melanoma Surgical Trial (Intergroup)", "1–4<br>1–1.99<br>2–2.99<br>3–4.0", "486 (470/468)<br>272<br>141<br>73", "2 vs. 4<br>(244 vs. 242)", "Trunk, proximal limb", "5 and 10<br>(10)", "Local: 0.83 (0.26, 2.67)<br>Nodal: 0.96 (0.60, 1.53)<br>Distant: 1.21 (0.87, 1.67)<br>Death: 1.29 (0.95, 1.76)", "Balch et al. (1993)<br>Karakousis et al. (1996)<br>Balch et al. (2001)"],
 ["<b>Thick melanoma</b>", "", "", "", "", "", "", ""],
 ["UK Melanoma Study Group (UKMSG)<sup>a</sup>", "&gt;2<br>&lt;1<br>1.01–2<br>2.01–4<br>&gt;4<br>Missing", "900 (900)<br>2<br>99<br>555<br>242<br>2", "1 vs. 3<br>(453 vs. 447)", "Trunk, limbs", "5 and 10", "Local: 1.14 (0.55, 2.37)<br>In-transit/ regional: 1.41 (0.54. 3.67)<br>Nodal: 1.13 (0.92, 1.39)<br>Distant: 1.25 (0.79, 1.98)<br>Death: 1.04 (0.92, 1.17)", "Thomas et al. (2004)<br>Hayes et al. (2016)"],
 ["Swedish Melanoma Study Group II (SMSGII)", "&gt;2<br>≤3<br>&gt;3–4<br>&gt;4<br>Missing", "936 (936)<br>460<br>204<br>270<br>2", "2 vs. 4<br>(465 vs. 471)", "Trunk, limbs", "5 and 10", "Local: 2.25 (1.04, 4.89)<br>In-transit/regional: 1.28 (0.66, 2.49)<br>Nodal: 0.89 (0.70, 1.13)<br>Distant: 0.71 (0.48, 1.06)<br>Death: 1.04 (0.88, 1.22)", "Gillgren et al. (2011)"]],
 "<sup>a</sup>Local and regional node recurrences were combined (this was not planned in the original trial protocol) and patients did not have regional node staging by SNB or ELND, so the groups may not have been balanced.")
TN307 = _tbl("Neligan V1 Table 30.7. Neck lymph node levels.", ["Level", "Subdivisions", "Boundaries"], [
 ["I", "Ib: posterior to ipsilateral anterior digastric belly anterior border", "Anterior belly of contralateral digastric hyoid bone<br>Inferior border of mandible<br>Vertical plane at posterior border of submandibular gland"],
 ["II", "IIa: anterior/below line of spinal accessory nerve<br>IIb: posterior/above line of spinal accessory nerve", "Vertical plane at posterior border of submandibular gland<br>Inferior border of mandible<br>Posterior border of sternocleidomastoid level of hyoid"],
 ["III", "n/a", "Level of hyoid<br>Medial border of carotid artery<sup>a</sup><br>Posterior border of sternocleidomastoid<br>lower level of cricoid cartilage"],
 ["IV", "n/a", "Lower level of cricoid cartilage<br>Upper border of clavicle<br>Medial border of carotid artery<sup>a</sup><br>Posterior border of sternocleidomastoid"],
 ["V", "Va: above lower level of cricoid cartilage<br>Vb: below lower level of cricoid cartilage", "Posterior border of sternocleidomastoid<br>Anterior border of trapezius<br>Upper border of clavicle<br>Base of skull"],
 ["VI", "n/a", "Medial borders of carotid arteries<sup>a</sup><br>Inferior border of hyoid<br>Upper border of sternum/clavicles"]],
 "<sup>a</sup>Surgically can instead use lateral border of sternohyoid.")
TN308 = _tbl("Neligan V1 Table 30.8. Gregoire modification of head and neck nodal levels from the American Head and Neck Society and the American Academy of Otolaryngology-Head and Neck Surgery.", ["Level", "Anatomic location", "Receives drainage from"], [
 ["Ia", "Submental group", "Chin, lower lip, tip of tongue, anterior floor of mouth"],
 ["Ib", "Submandibular group", "Midface, level Ia, inferior nasal cavity, palate, alveolar ridge, cheek, lips, anterior tongue"],
 ["II", "Upper jugular group", "Face, parotid, levels Ia and Ib, retropharyngeal nodes, nasal cavity, pharynx, larynx, external auditory canal, middle ear, sublingual submandibular glands"],
 ["III", "Middle jugular group", "Levels II and V, retropharyngeal and pre- and paratracheal nodes, pharynx, larynx, thyroid"],
 ["IVa", "Lower jugular group", "Levels III and V, retropharyngeal and pre-and paratracheal nodes, pharynx, larynx, thyroid"],
 ["IVb", "Medial supraclavicular group", "Levels IVa and Vc, pre- and paratracheal nodes, hypopharynx, esophagus, larynx, trachea, thyroid"],
 ["V", "Posterior triangle group", ""],
 ["Va", "Upper posterior triangle nodes", "Occipital and parietal scalp, skin of lateral and posterior neck and shoulder, occipital and retroauricular nodes, nasopharynx, pharynx, thyroid"],
 ["Vb", "Lower posterior triangle nodes", "Occipital and parietal scalp, skin of lateral and posterior neck and shoulder, occipital and retroauricular nodes, nasopharynx, pharynx, thyroid"],
 ["Vc", "Lateral supraclavicular group", "Levels Va and Vb"],
 ["VI", "Anterior compartment group", ""],
 ["VIa", "Anterior jugular nodes", "Lower face anterior neck skin"],
 ["VIb", "Prelaryngeal, pretracheal, and paratracheal nodes", "Anterior floor of mouth, tip of tongue, lower lip, thyroid, larynx, pharynx, esophagus"],
 ["VII", "Prevertebral compartment group", ""],
 ["VIIa", "Retropharyngeal nodes", "Nasopharynx, soft palate"],
 ["VIIb", "Retro-styloid nodes", "Nasopharynx"],
 ["VIII", "Parotid group", "Forehead, temporal scalp, eyelid, orbit, auricle, ear canal, tympanic membrane, nasal cavity, nasopharynx"],
 ["IX", "Bucco-facial group", "Nose, eyelids, cheek"],
 ["X", "Posterior skull group", ""],
 ["Xa", "Retroauricular and subauricular nodes", "Posterior auricle, ear canal, scalp posterior to ear canal"],
 ["Xb", "Occipital nodes", "Posterior scalp"]])
TN309 = _tbl("Neligan V1 Table 30.9. Key trials of adjuvant checkpoint blockade immunotherapy.", ["Study", "No. of patients enrolled", "Stage (AJCC 7th Edition)", "Treatment arms", "Median follow-up", "Primary endpoint", "Summary of key findings"], [
 ["EORTC 18071 (Eggermont et al., 2016)", "945", "IIIA,<br>IIIB,<br>IIIC", "Ipilimumab<br>Placebo", "2.74 years<br>5.3 years", "RFS<br>RFS<br>OS", "Median RFS 26.1 months with ipilimumab vs. 17.1 months with placebo (HR 0.75; <i>P</i> = 0.0013)<br>5-year RFS 40.8% with ipilimumab vs. 30.3% with placebo (HR 0.76; <i>P</i> &lt;0.001) 5-year OS 65.4% with ipilimumab vs. 54.4% with placebo (HR 0.72; <i>P</i> = 0.001)"],
 ["Checkmate 238 (Weber et al., 2017)", "906", "IIIB,<br>IIIC, IV", "Nivolumab<br>Ipilimumab", "19.5 months", "RFS", "12-month RFS 70.5% with nivolumab vs. 60.8% with ipilimumab (HR 0.65; <i>P</i> &lt;0.001)<br>24-month RFS 63% with nivolumab vs. 50% with ipilimumab (HR 0.66, <i>P</i> &lt;0.0001)"],
 ["KEYNOTE-054 (Eggermont et al., 2018)", "1,019", "IIIA,<br>IIIB,<br>IIIC", "Pembrolizumab<br>Placebo", "15 months", "RFS", "12-month RFS 75.4% with pembrolizumab vs. 61.0% with placebo (HR 0.57; <i>P</i> &lt;0.001)"],
 ["COMBI-AD (Long et al., 2017; Hauschild et al., 2018)", "870", "IIIA, IIIB, IIIC", "Dabrafenib/ trametinib<br>Placebo", "2.8 years", "RFS", "3-year RFS 58% with combination therapy vs. 39% with placebo (HR 0.47; <i>P</i> &lt;0.001)<br>4-year RFS 54% with combination therapy vs. 38% with placebo (HR 0.49; 95% CI, 0.40 to 0.59)"]],
 "HR, Hazard ratio; OS, overall survival; RFS, relapse-free survival.")
TNV301 = _tbl("Neligan V3 Table 30.1. A schema to standardize the description of congenital melanocytic nevi.", ["CMN parameter", "Terminology", "Definition"], [
 ["CMN projected adult size", "Small", "&lt;1.5 cm"], ["", "Medium", ""], ["", "M1", "1.5–10 cm"], ["", "M2", "10–20 cm"], ["", "Large", ""], ["", "L1", "&gt;20–30 cm"], ["", "L2", "&gt;30–40 cm"],
 ["", "Giant", ""], ["", "G1", "&gt;40–60 cm"], ["", "G2", "&gt;60 cm"], ["", "Multiple", "&gt;3 medium CMN without a single predominant CMN"],
 ["CMN localization", "", ""], ["Head", "Face, scalp", ""], ["Trunk", "Neck, shoulder, upper/mid/lower back, breast/chest, abdomen, flank, gluteal region, genital region", ""], ["Extremities", "Upper arm, forearm, hand, thigh, lower leg, foot", ""],
 ["Number of satellites (refers to the number within the first year of life)", "S0", "No satellites"], ["", "S1", "&lt;20 satellites"], ["", "S2", "20–50 satellites"], ["", "S3", "&gt;50 satellites"],
 ["Additional morphologic features", "C0, C1, C2", "None, moderate, marked color heterogeneity"], ["", "R0, R1, R2", "None, moderate, marked surface rugosity"], ["", "N0, N1, N2", "None, scattered, extensive nodules"], ["", "H0, H1, H2", "None, notable, marked hypertrichosis"]])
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
EMB = ["G171", "N29_1"]
EPI = ["GR_2", "JT162", "G172", "NET", "J161"]
APPEND = ["J161", "NET", "G172", "GR_1", "JT161"]
COLLAGEN = ["J162", "JT163", "J161"]
SUN = ["J164", "NET", "JT165"]
PHOTOAGE = ["J164", "R24_2", "JT165", "JT164"]
SK = ["G173", "N29_7", "GR_11", "GRT1"]
SEBH = ["J161", "NET", "R25_3"]
DF = ["R24_12", "GR_15"]
PG = ["N29_47", "E2", "GR_19", "GRT1"]
TAG = ["N29_37", "N29_38"]
KA = ["G174", "N29_8", "E1", "GR_22"]
PILO = ["N29_14", "GR_17"]
NS = ["N29_13", "R24_4"]
MARG_V = ["O3", "GR_44", "GT171"]
BCC = ["R25_3", "N29_61", "E3", "O1", "GR_29", "J201"]
BCC_SUB = ["J201", "E3", "GR_29", "R25_3"]
BCC_RISK = ["R25_3", "N29_61", "JT202"]
BCC_MARG = ["O3", "GR_31", "GR_30", "GT171", "JT202", "GR_32"]
MOHS = ["OT1", "GR_10", "GT172"]
GORLIN = ["GR_27", "RT241"]
XP = ["GR_28", "RT241"]
SCC = ["N29_58", "O1", "N29_60", "GR_33"]
SCC_STAGE = ["N29_3", "N29_4", "N29_5", "TN291"]
SCC_MARG = ["O3", "GR_34", "GR_35", "GT171"]
SCC_HAND = ["GR_33", "GR_34", "GR_35", "GR_36", "GR_37", "O1", "GR_45"]
AK = ["N29_57", "R24_2", "GR_23", "GRT1"]
BOWEN = ["GR_24", "GR_10", "GR_25", "GR_26"]
MARJ = ["N29_59", "G10113"]
MEL = ["E4", "R25_1", "N30_1", "GR_38", "TN301"]
ABCDE = ["E4", "R25_1", "N30_4", "TN301"]
SSM = ["N30_4", "GR_38", "GR_39", "N30_1", "TN302"]
NM = ["GR_39", "N30_5", "TN302"]
LMM = ["N30_6", "GR_39", "GR_9", "TN302"]
ALM = ["N30_3", "N30_2", "N30_8", "O1", "TN302"]
DESMO = ["N30_7", "TN302"]
SUBUNG = ["GR_14", "N30_8", "O1"]
MEL_MOLEC = ["N30_16", "TN302"]
DEPTH = ["J202", "TN303", "MT133", "JT203"]
AJCC_T = ["J202", "JT203", "RT251", "GRT2"]
AJCC_M = ["E4", "JT203", "RT251", "GRT2"]
BIOPSY = ["GR_6", "GR_7", "GR_9"]
MEL_MARG = ["GR_9", "MT135", "TN305"]
SLNB = ["N30_11", "GR_41", "N30_10", "N30_9"]
PAROTID = ["N30_12", "N30_11", "N30_10", "TN307", "TN308"]
LND = ["GR_40", "N30_13", "N30_14", "N30_12"]
IMAGING = ["N30_10", "TN304"]
IMMUNO = ["N30_15", "TN309"]
TARGET = ["N30_16", "TN309"]
NEVUS = ["N29_20", "N29_19"]
DYSPL = ["GR_13"]
CMN = ["N29_21", "V3_2", "N29_22", "JT231", "TNV301"]
GCMN = ["N29_22", "V3_3", "V3_2", "V3_1", "JT231", "TNV301"]
GCMN_TX = ["V3_7", "V3_4", "V3_5", "V3_8", "V3_9", "V3_10", "V3_11", "V3_12", "V3_13", "V3_14", "V3_6", "GR_12", "V3_3", "JT231"]
SPITZ = ["N29_23", "R24_5"]; BLUE = ["R24_8"]; OTA = ["N29_26", "R24_6"]; ITO = ["N29_27"]; MONGOL = ["N29_28", "N29_29", "R24_7"]; SPILUS = ["N29_24", "N29_25"]
LM = ["N30_6", "GR_9"]
MERKEL = ["N29_65", "GR_42"]
DFSP = ["G175", "GR_44", "GT172"]
SARC = ["N29_67", "N29_68", "N29_69", "N29_70", "MT136", "MT137"]
ANGIO = ["N29_71", "MT136"]
HS = ["OT42"]
FLP = ["GR_1", "N29_6", "N29_12", "N29_16", "N29_17", "N29_18", "N29_19", "GR_21", "N29_30", "N29_35", "N29_36", "N29_41", "N29_42", "N29_43", "N29_44", "N29_45", "N29_55", "GR_18", "N29_46", "N29_48", "N29_49", "N29_56"]
ASSIGN = {
 # skin development and anatomy
 "svOrtMc7Q3": EMB, "p5rw3MEqJd": EMB, "Xg4WHi/Cf2": ["G171", "GR_2", "JT162"], "h66jsMiZlj": ["N29_1", "G171"], "m6pNTNjm9r": APPEND, "FLP7R1duZJ": FLP,
 "or/YeDMgC7": ["G172", "NET", "JT162"], "z7+qrlXm73": EPI, "Tb8QadaDey": ["G172", "GR_2", "JT162"], "edxVMnKjPA": ["GR_2", "JT161", "JT162"], "XeetZm85dZ": ["GR_2", "JT162"],
 "0ivT75IYnN": ["GR_2", "JT161", "J161"], "KUHWiMxH89": ["GR_2", "J161", "NET"], "7ZjjWdswuR": ["J161", "G172", "NET"], "I1PPrFYidK": ["J161", "J162", "JT163"], "CKzbEEp347": APPEND,
 "mW+gtTdvQq": ["GR_2", "N29_1", "JT161"], "ZG13kgmlvL": ["GR_2", "JT161", "J161"], "P/Gf3Bp//i": ["J164", "GR_2", "JT161"], "iJeywTpuXx": ["J161", "JT163", "J162"], "j4GT2d/28d": ["J161", "JT163", "J162"],
 "isx0w+d5M8": ["GR_2", "JT162"], "FwPO2ZFpna": ["GR_2", "JT162"], "Ok8102t31z": ["J161", "NET", "G172"],
 "/aLg7d7F6+": ["N29_1", "G171", "JT161"], "Tj2uUiCoH7": ["J163", "J161", "NET", "JT161"], "RDqsYOfJJU": ["J161", "NET", "G172"], "oyUhz8xt+M": COLLAGEN, "O19UmeOcm6": ["J161", "NET"],
 "mErwrF5J3U": ["J161", "JT161"], "8j74Psjwds": ["J161", "JT161"],
 # pigmentation, UV and photoaging
 "cqBsqvw6M5": ["GR_2", "JT201", "MT131"], "7u3SZv4Ojh": ["GR_2", "JT201", "MT131"], "i6BhhoPqhk": ["GR_2", "JT201"], "cyLdpqEbXE": ["GR_2", "MT131", "JT201"],
 "SmODIsHmuq": SUN, "xulZVwpXyW": SUN, "D5SPzQXf+Y": SUN, "g/sHSWEAPB": ["J164", "NET"], "BnWmarU+1T": SUN, "8QU8uakazK": SUN, "2rQzxlKrUP": PHOTOAGE, "pcL25mNXIO": ["J164", "JT165", "R24_2"],
 "FvZDqCDFKt": PHOTOAGE, "nm4P5vVT58": SUN, "9QWaJ7dWsr": SUN, "BqKfo6cf5Y": SUN, "c99ZF8ekBq": ["J164", "GR_2"], "u4OkkPrlRl": SUN,
 # benign lesions
 "8NzXomCuWR": SK, "ZCe6YSzkK9": SK, "Qh3MmFNlUe": SK, "kTlrX/twfX": SK, "/Sp7DPdnRl": SK, "BeKzB5XDfo": ["G173", "GRT1", "GR_11", "N29_7"], "s1cU4uCrWG": SK, "bDvq9XE+Ra": SK,
 "Vy1fqZMYAj": SEBH, "hgWNgYzqri": SEBH, "qbCZSf+FyD": SEBH, "O90/1VvAnq": SEBH, "hAjxXPZj/N": SEBH, "uWBCR04RU3": ["R25_3", "N29_61", "J161"], "PVSRI94CEi": SEBH,
 "clKp75Nuw5": DF, "yaXwhDY64n": DF, "xfvzAsqa1N": DF, "wPwU2hXiZe": DF, "LIwqsN5Ytp": ["GR_15", "R24_12"],
 "64JNMN20o9": PG, "bq0SyZY8YW": PG, "f8OT8vnZdd": PG, "J2SoPIlEmL": PG, "gfRKIf5lbW": PG, "pFkySZGJ5w": PG,
 "bcD0hJ31Sz": ["GEN_CH"], "oY5nJvxaC6": ["GEN_CH"], "MpYam/BYDu": ["GEN_CH"],
 "QYJuSa5xfm": TAG, "ThFAh1dSNV": TAG, "lM43qFAa80": TAG,
 "03VpA+xhOd": KA, "vxOc+ovTyc": KA, "pZvZVU6J9B": ["E1", "G174", "N29_8"], "KownlcUeg6": KA, "x0omL6bVNt": KA, "aHQWzjR2/1": ["G174", "GT171", "N29_8"], "jlSW0tDBvC": KA,
 "m367gu/mc+": ["G174", "RT241", "N29_8"], "vpjtLZRO1y": ["E1", "G174", "N29_8"], "ltjY1ewdT+": KA,
 "PcqyLT7Pym": PILO, "6Yb6HgwD+n": PILO, "fugnOo9Ysp": PILO, "XGd4zZF4tJ": PILO, "2jJTe/HVNt": PILO, "SWMowp6FO0": PILO, "nbquF+XUWG": PILO, "q9mPFnmXRk": PILO,
 "b7hhu9MJJY": NS, "JzSyJ4VqJV": NS, "xtq/7RT568": NS, "iFLgDYhBhE": NS, "MDuoA9RjWh": NS, "GRf0IU/15z": NS, "gBQr+/IOGt": NS, "3rtlm3LIPx": NS, "5IKw6QtEEC": NS,
 "XrZh4kSBEw": ["N29_15", "N29_63"], "bDVE6iKF3t": ["N29_34"], "h7+HCHtLaG": ["NV2_2024", "R24_9"], "8Q/OnihvYP": ["GR3_10"],
 "lFg5aePPbY": ["GEN_ADX"], "90PnN3XzLm": ["GEN_ADX"], "rmGD/9Ie19": ["GEN_ADX"], "og2OZTP1S3": ["GEN_ADX"],
 "l/XZMqkknV": ["R16_9"], "XCTLpuiwsj": ["R16_9"], "lSGYVWkHIG": ["GR_4", "GRT1"], "4jY5JkIHPy": ["GR_4", "GRT1"], "YQJA3Tge6D": ["GR_20"],
 "Vb4nyRzMLx": HS, "BL6NcIrLHd": HS, "AT6jTdCkbG": HS, "mbaOdw1Rtx": HS, "wgpoADTyjy": HS,
 "X3/8MuzXaw": ["GEN_PF"], "PVHjeZKR3r": ["GEN_CL"], "tGvj8IfJ64": ["GEN_ASA"],
 # excision margins (Grabb Table 17.1)
 "4dexZkIMNs": ["O3", "GR_31", "GT171", "R25_3"], "IQJhFuBi6d": SCC_MARG, "6fBCLdCx+k": ["GR_42", "N29_65", "GT171"], "C0ucDIv95w": ["N29_68", "GT171", "MT136", "N29_67"],
 "iG5MZd/1CM": MARG_V, "Ins0RI8tot": MARG_V, "oQaO2yh80v": MARG_V, "1O3XUiAIfs": MARG_V,
 # basal cell carcinoma
 "ZlPyoFdpyA": BCC, "1fGEGCDMzd": BCC, "pKU78z4rZz": ["J201", "GR_1", "R25_3"], "+hNWnkZFUP": BCC, "JNEKIkKumU": ["GR_27", "RT241", "R25_3"], "LP7L6tAh/r": ["R25_3", "GR_27"],
 "QdMr5nrTSc": BCC, "ScnVwvxDUc": ["N29_61", "R25_3", "O1"], "zzkPBVKEu4": ["N29_58", "R25_3"], "U1IwhBxI3b": BCC, "UxAjNF73Gb": ["R25_3", "JT201", "MT131"], "stVKMcqolg": BCC,
 "AZIa1SAh3R": ["GR_27", "GR_28", "RT241"], "qHt0RKSj01": ["R25_3", "E3", "J201", "GR_29"], "qhRrXtKQI1": ["R25_3", "O1", "E3", "J201"], "vQtsTAMQl8": ["R25_3", "E3"],
 "PKVB2cygyZ": ["E3", "GR_30", "GR_29", "J201"], "eEWybybOma": ["E3", "GR_30", "GR_29", "J201"], "Z5Nu7XYB93": ["GR_29", "J201", "E3"], "XtkF297x8T": ["GR_29", "J201"], "vToj1vI/Kp": ["J201", "GR_29"],
 "VVLGmZhZun": ["GR_7", "GR_6", "J201"], "SkjssyAuKi": BCC_RISK, "s2kRuHZYC5": BCC_RISK, "/6BSq8JI8J": BCC_RISK, "I5hB9nkJUR": BCC_RISK, "Sp5GBynIM5": BCC_MARG, "XOV22vEAFF": BCC_MARG,
 "YpK8Z3AJE/": MOHS, "EMIZx8mBqO": MOHS, "AOpCMUO3hH": ["OT1", "GT172", "GR_10"], "USmznJTjyC": MOHS, "iOppZuvDJC": ["OT1", "GT172", "GR_29"], "mtwsNLWLhr": ["OT1", "GT172", "G175"],
 "1gr9On5Nn7": ["OT1", "N30_6"], "R4oNj99xFO": ["GR_5", "GRT1", "R25_3"], "6SmAh/Gfrw": BCC, "s6TvOKPDp4": ["GR_3", "E3"], "slHlpDG2Ji": ["R25_3", "GR_27"], "fhgiIpKela": BCC, "WOUOQgYks1": BCC,
 "yCmfQjHCU2": GORLIN, "rcCVOfORM7": GORLIN, "m+ZsLvW2s6": GORLIN, "rjHe07PSfR": GORLIN, "BuRmSEWfJh": XP,
 "Z0RGyGlkhz": BCC, "tWDid+rygw": ["R25_3", "N29_58", "E4"], "QaLkxYBpJ2": BCC, "SePVXbn0ub": ["R25_3", "N29_61"], "SNWjSHsByC": BCC, "uRIthbUVbn": BCC, "eAXGxX6EZI": ["R25_3", "GR_27"],
 "d8gPKhEXuh": ["R25_3", "GR_27"], "eoJu0/AcHC": ["N29_61", "R25_3", "J161"], "2YH04FkVby": ["R25_3", "N29_61"], "TSW9a5RWOf": ["J201", "R25_3"], "/YChDWrGn5": BCC_SUB, "S4Aw70t+t/": ["E3", "J201", "GR_29"],
 "nHJ+ziGrUw": ["E3", "GR_29", "R25_3"], "6iKLF0XitD": BCC_MARG, "sGq7sNfnh+": MOHS, "1eOM+uQrBi": BCC, "3KJRTsZi2o": ["GR_3", "E3"], "llqGULsbs6": ["GR_3", "E3"], "CaOdxxV1CS": ["R25_3", "GRT1"],
 "f3WFcZzUBC": ["GR_5"], "RxmdCeF/rg": ["GR_5"], "9F+UTICCaT": ["R25_3"], "/1+2M3fE7Y": BCC,
 # squamous cell carcinoma and precursors
 "NnrFPkuEeC": SCC, "0YLO34Rmxe": ["N29_58", "GR_2", "GR_1"], "6EST3HGTfN": SCC, "P5GchnnXeY": ["O1", "GR_33", "N29_58"], "+NxvN6oySC": AK, "dSvoLXRqCw": AK, "gGInjCLwuk": AK, "ZsxXPPE6he": AK,
 "vVhTF2zwXq": ["N29_57", "GR_5", "GR_23", "GRT1"], "u73u+lBsAK": BOWEN, "qj4u7E4Sgp": BOWEN, "2SRxz1jwzH": ["GR_24", "GR_10"], "Odcf9s+olR": ["GR_24", "GR_10"],
 "7ibSpLUokJ": MARJ, "0FxoLifkOL": MARJ, "IV0rtqq/sK": MARJ, "w9Pnvx20D+": MARJ, "Jed2gqRA7k": MARJ, "Qmg35xZkm/": MARJ,
 "TkEbveYBRn": ["N29_58", "N29_57", "MT131"], "HWAwCV8LGa": ["N29_58", "GR_4"], "E738ieEusL": ["GR_28", "N29_58"], "3LrtXrxbts": ["N29_59", "N29_58"], "yY4sk6Idyy": ["N29_58", "O1", "N29_60"],
 "Kdre4hPTF+": SCC, "jblmHfp0Z+": SCC, "mDNW4QhwrQ": ["N29_3", "N29_58", "TN291"], "QzQA/0SJs8": ["N29_58", "GR_33"], "HadT3taOLe": ["N29_60", "N29_58"], "aY7axoRMp7": ["N29_5", "N29_4"],
 "4qIv7Teq8W": SCC_STAGE, "Ys5zq4mxPK": ["N29_58", "JT202"], "lKqlbFkKvJ": ["N29_58", "JT202"], "MrQSbcKgWp": ["N29_5", "N29_58"], "Q+FANw8i4q": SCC_STAGE, "KtucfpbNsT": SCC_STAGE,
 "dHOL3E4GEN": ["N29_5", "N29_4"], "SN6EzvG0yV": ["N29_5", "GR_41"], "/NXanGQpy5": SCC_MARG, "FmmPUGQYlk": SCC_MARG, "Se7o0c9d9b": SCC_MARG, "/59nR7EbW5": ["OT1", "GT172"],
 "dmxAPQ//5i": ["O2", "GR_35", "O3"], "kQgCMYFk9S": ["GR_3", "GRT1"], "oooi0lZf8v": SCC, "JtsYGAEjj1": SCC, "Ul8mM+U2I9": AK, "py2khjJiLX": ["GR_24", "N29_57"], "RlDZArwmIt": ["R24_2", "GR_3", "N29_57"],
 "xWQQIoBYpx": ["OT1", "GT172"], "eBcC0z07zQ": SCC_HAND, "xZdKsYJOtx": ["N29_3", "N29_58", "TN291"],
 "q4biigVKpu": SCC, "LguvCbBUuf": SCC, "h3qpBZGcke": SCC, "wuOwKm9UDr": AK, "NheSyEQ2ut": BOWEN, "EuqwEqW0dx": ["N29_58"], "7uDyuwcOHQ": ["N29_58"], "33vYIe7qiO": ["GR_33"], "F91jSiTWkk": ["GR_33"],
 "AXzdAGT8Ca": ["GR_33"], "qcpRX8T84b": SCC, "yQCJHjkMHP": ["N29_59", "GR_37", "N29_58"], "I5O+bupGl+": ["N29_60", "N29_59", "N29_58"], "RzkkWwOD+O": ["N29_60", "N29_5"],
 "dyl63nmATK": ["GR_37", "GR_25", "O1"], "6/n4t1d67s": SCC, "6WOYUX2lRt": ["N29_5", "N29_58"], "AxPNfp7Qe2": SCC, "GKluPiAiOk": SCC, "+s7qEfUFJL": ["N29_3", "N29_58"], "67OJzTvpB9": SCC,
 "nwVlwnNSFq": ["N29_4", "N29_58"], "0mUl53XZ0W": SCC_MARG, "fup7xNZgz6": SCC_MARG, "4C4bm+fEU4": ["OT1", "O3"], "LzQx4LpSCr": ["OT1", "GT172"], "uoYodedZD2": SCC, "3VjBNQt+8/": ["GR_3", "GR_24"],
 "XVCqowvwO/": SCC, "LNKzA+Zwm9": ["N29_5", "TN307"], "dVV0zjYHPJ": ["N29_58", "N29_61"], "P+LwHfJVkO": ["N29_59", "N29_58"], "R2XfAz53I1": ["N29_58", "R25_3"],
 # melanoma: epidemiology, diagnosis, biology
 "uQH94SXTQQ": ["GR_2", "E4", "N30_1"], "fgx16gh1Ze": MEL, "I8u+1G0Xvd": MEL, "qcSTier9Gs": MEL, "MBUzaFmEXa": MEL, "6oDtJ7lS1+": ["MT131", "E4", "R25_1"], "pf7eU9uF6x": ABCDE,
 "R/sqGI5uSc": MEL_MOLEC, "Sr1xYBo0kd": MEL_MOLEC, "ezbdPT45kH": ["N30_16", "GR_13"], "+TUJuf9GZL": MEL_MOLEC, "o8/Ph6/W65": MEL_MOLEC, "PLqqCTVgCm": ["N30_16", "TN309"],
 "hkZoFO7mxE": MEL, "1NC5qrr2LM": MEL, "KbCMRVokTE": ["E4", "JT204", "RT252"], "9bJckyk9et": MEL, "+gasfNUaJt": MEL, "J2btSffpv2": MEL, "Kv/qc3JEq2": ["MT132", "GR_38", "E4"], "II4zDmJLFh": MEL,
 "eT5HVAzApG": ABCDE, "1fIqRZjBJ6": ["R25_1", "E4"], "48qGBTSfg1": ["N30_1", "N30_4"], "jMDl25cISd": MEL_MOLEC, "d9yOBQls7l": ["MT132", "E4"],
 # melanoma subtypes
 "CDhNzob6Fi": ["J202", "GR_39", "TN303"], "LC237+HtxW": SSM, "klDldtEWdy": NM, "j80A2b0znD": ["GR_39", "N30_5"], "SvNXGLiiw/": LMM, "K1NGdbo69r": ALM, "fDXLqie/4M": ALM + ["GR_14"],
 "CCYfJBok05": ["N30_5"], "Wv586jDe2x": DESMO, "JHj7JYKBFk": ["GR_39", "N30_5", "J202"], "MR7j7KDDbg": ALM, "6spha8tJJy": SUBUNG, "lxKeIfaOud": SUBUNG,
 "6bj0q5xC/1": SSM, "sixevALN8A": SSM, "vMLrpLFOmT": NM, "mCvndXRDE1": ["N30_5"], "aQTlEhQJiz": LMM, "ngxNTr62vJ": LMM, "k29n9Sp6qy": LMM, "sKboV5aiC8": ["N30_8", "GR_14"],
 "i7RqJCKNvM": SUBUNG, "A9z8myVs1+": ["GR_14", "O1", "N30_8"], "d6hbFDp3VC": DESMO, "z5UOqnbrHl": ["GR_39", "TN302"], "9SV+ZRKk0S": ["GR_39", "TN302"], "J7g5G7NTxs": ["GR_39", "TN302"],
 "e8senX4D4Q": ["GR_40", "N30_13"], "jCJeBrTP9I": ALM + ["JT204"], "4Dx/EEMfNO": ["N30_8", "GR_14"], "8/mOwi+k+/": ["GR_14", "N30_8"], "lPMpynWl8A": SUBUNG, "aK48rZJQY/": ["O1", "GR_14"],
 # melanoma staging
 "6i89y3nxxF": AJCC_T, "upZRWO2i0E": ["J202", "MT133", "JT203", "GRT2"], "PK0OmW4Tru": ["J202", "GRT2", "RT251", "JT203"], "BxuEK07SdO": ["J202", "GRT2", "RT251"], "bMnnNzLizw": ["J202", "GRT2"],
 "om08+62ULK": DEPTH, "uaSpLqX3St": ["J202", "TN303", "MT133"], "eFbtA7gJBi": ["J202", "TN303", "MT133"], "cCEasQ4WH0": ["J202", "MT133"], "05Q1pkmHc0": AJCC_T,
 "kbGv17c67I": ["N30_11", "JT203", "RT251"], "dcxFOEQlz1": AJCC_M, "I7HQXVcAdc": AJCC_M, "cq2Q5Cz8Mx": AJCC_M, "FvSw3kMpoM": ["N30_11", "JT203", "RT251"], "AZai9uZ7g9": ["N30_11", "GR_40"],
 "DOPkE369h6": ["N30_15", "TN309", "JT204"],
 # melanoma biopsy, imaging, excision
 "evnevoSvn7": BIOPSY, "aTsE3PaJ50": BIOPSY, "jmDw1s13MP": BIOPSY, "C8AFIgvr2S": BIOPSY, "M2PtAtuEzl": BIOPSY, "pzOrGODOF9": BIOPSY, "1DKSwFMIvX": ["GR_7", "GR_6"], "89xCuDOKn+": ["N30_11", "GR_41"],
 "HPaFx0JulX": IMAGING, "uOoZaqhhVj": IMAGING, "x3czqsWq9j": IMAGING, "m4PVGvfALs": IMAGING, "KvMS2+5/C6": IMAGING, "gMZbMM05f/": IMAGING,
 "nHrJbIEFyv": MEL_MARG, "oSiOKMV51W": MEL_MARG, "wxYeVaoP8C": MEL_MARG, "C+91+3n+06": ["TN305", "GR_9", "MT135"], "UEO0e9BU5z": MEL_MARG, "/Ug12Cm1rR": MEL_MARG, "F/DEjeb61S": MEL_MARG,
 "d9tjskDJw3": MEL_MARG, "fvfsEegcP/": MEL_MARG, "f7HCMf+YBT": ["GR_9", "TN305"], "ngaXLZQfte": ["GR_9"],
 # lentigo maligna
 "v0umgvuoBr": LM, "vZCglCqZ1e": LM, "xjnRmsE1mn": ["GR_9", "N30_6"], "ypYHfzfP0t": LM, "JqroRumZrf": ["GR_9", "GR_8", "N30_6"], "UCfdmSI6VZ": LM, "SLL6fTTeD2": LM, "bjhptqoCMC": ["N30_6"],
 "UvXKmnMIYG": ["N30_6", "N30_7"], "FRjtmDnbKf": ["OT1", "GT172"],
 # sentinel node and lymphadenectomy
 "ERl/FdnGCw": SLNB, "1cu8KE/P4K": SLNB, "LOqamhrslE": SLNB, "Nl7O0063G/": SLNB, "F0OEgjSdlv": SLNB, "bZDVnvBq/N": SLNB, "NqmsK7r7tO": SLNB, "tLnMCx5+mq": SLNB,
 "AqexfL16LL": ["N30_10", "GR_41", "N30_11"], "gNwg2P4X0w": ["GR_41", "N30_11"], "kd4IC6MpiV": ["GR_41", "N30_11"], "D4r1pj5tbp": SLNB, "vapQ3lLpZL": ["GR_40", "N30_11"], "xagqCgSQS6": SLNB,
 "pwb5P+FR/n": PAROTID, "Ai8TzqTnIs": LND, "RB+cFZ0eqq": LND, "SrT3E2GTvG": ["GR_40", "N30_13"], "uXN8kHf7BK": ["N30_14"], "ZlMj6bMSHh": ["GR_40", "N30_13"],
 # melanoma systemic therapy and recurrence
 "AxnN9mICMx": ["N30_15", "N30_16", "TN309"], "PT/As+qi8O": TARGET, "tNycjuq6ZO": IMMUNO, "QoA+aVY/8X": IMMUNO, "J/eh/4VAWh": TARGET, "v76slzFtYU": ["N30_15", "TN309"],
 "F1aEBbdK8H": ["E4", "RT251"], "/hGrHi4jS2": ["N30_16", "N30_15"], "GvpipA/kwN": ["N30_15", "N30_16"], "sr4RlAFVqK": ["N30_16"], "nbFMJcEraN": ["E4", "RT251"], "wI61Sl0FG4": ["E4", "RT252"],
 # nevi
 "UT1VIi5pE8": NEVUS, "9uGFTtraJ0": ["N29_19", "N29_20"], "yQaO9Qjt1L": ["N29_20"], "ziSrfTuBtR": NEVUS, "8kfm0YS1hu": ["N29_20"], "qaPQ45qKIN": BLUE, "Svv1p09Lre": BLUE,
 "NZpJ5bWuz6": SPITZ, "XogSDUpvEA": SPITZ, "ZHnhvoRS63": SPITZ, "faxys5Hr8H": OTA, "9jq2hS0FKj": ITO, "EqKruOEOEX": MONGOL, "G20YjJ1Bts": SPILUS,
 "YVm/Fd9i29": DYSPL, "B8ogzoLSG+": DYSPL, "SCpfGBdyp7": DYSPL, "NJo+Wrwa0f": DYSPL, "FcheLyAvek": DYSPL, "07Gjqq5w5I": DYSPL,
 "6FKJJgLAAB": CMN, "CxVX3mhhy9": CMN, "B7A6hNyJfU": ["V3_3", "N29_22", "JT231"], "Mo8k00je0R": ["V3_1", "JT231"], "leRvYJEt99": GCMN_TX, "D9J8C4Z1Zw": GCMN, "Z4tfH1299F": GCMN,
 "MtQMEjvhsI": ["N29_22", "JT231", "TNV301", "V3_2"],
 # other malignancies
 "wkvM824jnr": MERKEL, "c8csQssrdH": MERKEL, "6Od+Y06aFq": MERKEL, "Huy1/37BaU": MERKEL, "OGMFr1ruZO": MERKEL, "N29olQNaWm": ["GR_42", "N29_65", "GT171"], "Ymw8lBsDMI": MERKEL,
 "t50fLFDYxC": ["GR_42", "N29_65", "GR_41"], "yJuAEbKJtZ": MERKEL, "z26DiYr1MP": MERKEL, "kmHQgpdxHF": MERKEL, "gRPIm8iRJH": MERKEL, "pGKR1M5DnI": MERKEL,
 "Bz0whJ1sXb": DFSP, "ZzTvp4F1l7": DFSP, "dKjtfpg7bS": DFSP, "76PLvm1bdt": DFSP, "AtbCy08zpG": ["GR_44", "G175", "GT171"], "SJh7kbqt8/": ["OT1", "G175", "GT172"], "aLBXqfK/Br": DFSP, "1jxq65wxOP": DFSP,
 "vKKSTU5iPb": DFSP, "CdvqI4v4X9": DFSP, "3+xDdJup1O": ["OT1", "GT172"], "w5Gh7PZDzE": ["N29_62"], "r6M7L1tSCR": ["N29_64"], "Tq2zetmvlt": ["N29_64"],
 "VCnF7zCEco": ANGIO, "MhI9fWVFmx": ANGIO, "QYjGf2aS+Z": ANGIO, "FZ8Pd0WIKz": ANGIO, "CSbShYiNBY": ["GR_43"],
 "x37mC3RMUs": SARC, "zVUrJvulMO": SARC, "bqR+dAFZYk": SARC, "FyVF1qKa6u": SARC, "NyNOXaMTjB": SARC, "C3Awlx3uBa": ["N29_70", "MT137", "N29_68"], "U7rfx9c333": ["N29_68", "N29_67", "MT136"],
 "Xe1dOILRio": ["N29_68", "MT137"], "NTUGJEG820": ["N29_68", "MT137"], "4c3HGS8Z7h": ["N29_67", "MT136"], "UdokyupyNZ": ["N29_31", "N29_32", "GR_17", "RT241"],
 # notes of other chapters that carry a figure of this scope
 "B8yeZhlP1W": ["N29_39"], "iJx8J:hcD$": ["N29_39"], "H9DtY~-77#": ["N29_40"], "uIJHqAzyhZ": ["N29_39", "N29_40"],
 "+dPnq9mXWK": ["N29_50", "N29_51"], "1RLXWXpIhm": ["N29_51", "N29_50"], "SmtTlu2vBs": ["N29_50", "N29_51"], "I0Z2z3BC8t": ["N29_52", "N29_53"], "WOYSmN0wgF": ["N29_54"],
 "IFh;Bl[k!Q": ["GR_16", "N29_9"], "et|}ILlqpl": ["GR_16"], "G+V{^]oo9-": ["GR_16", "N29_9", "N29_11", "N29_10"],
}
figrun.apply(17, NEW, UPD, K, ASSIGN)
FIGSCOPE = ["grabb 17", "janis 16", "janis 20", "janis 23", "michigan 13", "michigan 14", "neligan V1-29", "neligan V1-30", "neligan V3-30",
            "review_prs 24", "review_prs 25", "prs_essentials 7", "greens 58", "optech P6-76", "netter BP1"]
TBLSCOPE = ["grabb 17", "janis 16", "janis 20", "janis 23", "michigan 13", "michigan 14", "neligan V1-29", "neligan V1-30", "neligan V3-30",
            "review_prs 24", "review_prs 25", "prs_essentials 7", "greens 58", "optech P6-76"]
FIGUSED = {
 "neligan5_1:V1-29:29.2": "GrabbSmith9_ch17_fig17.1.png",     # Grabb Fig 17.1 is the same drawing, reprinted from Neligan
 "neligan5_1:V1-29:29.66": "GrabbSmith9_ch17_fig17.5.png",    # Grabb Fig 17.5 is the same photograph, reprinted from Neligan
 "review_prs:24:24.1": "Neligan_V1_chV1-29_fig29.8.png", "review_prs:25:25.5": "Neligan_V1_chV1-29_fig29.8.png",
 "review_prs:24:24.3": "Neligan_V1_chV1-29_fig29.7.png", "review_prs:24:24.11": "Neligan_V1_chV1-29_fig29.14.png",
 "review_prs:25:25.2": "Neligan_V1_chV1-29_fig29.22.png", "review_prs:25:25.4": "Neligan_V1_chV1-29_fig29.59.png",
 "review_prs:25:25.6": "GrabbSmith9_ch17_fig17.5.png",
}
FIGSKIP = {
 "review_prs:24:24.10": "clinical photograph of chondrodermatitis nodularis of the helix; no card in the collection covers chondrodermatitis and it is not a skin tumor, so no card of this chapter can carry it (a card gap, not placed)",
}
TBLUSED = {}
TBLSKIP = {
 "michigan2:13:tbl13.4": "AJCC melanoma staging system (1998): superseded thresholds (T1 under 0.75 mm, Clark levels inside the T category); beside the AJCC 8th edition staging cards it would teach outdated cut-offs",
 "neligan5_1:V1-30:tbl30.6": "modern neoadjuvant trials for stage III melanoma: phase II results of experimental neoadjuvant regimens (patient numbers, pathologic response rates); no card tests neoadjuvant therapy and experimental therapies are outside the deck's scope",
}
NOTES += [
 "Figure rerun 2026-10-09 under Card Instructions v15, figures and tables only: no new cards, no Text or Extra change. Every one of the 293 chapter notes and the 213 unfiled skin and melanoma notes that the manifest assigns to this chapter now carries at least one image.",
 "Scope: Grabb 17, Janis 16, 20, 23, Michigan 13, 14, Neligan V1 29, V1 30, V3 30, Review of PRS 24, 25, PRS Essentials 7, Green's 58, Operative Techniques P6-76 and Netter plate BP 1, as proposed in chapter_scopes.json.",
 "Seven Review of PRS figures and two Neligan figures are reprints of a figure already placed (the same photograph or drawing under another book's number). They are recorded in FIGUSED against the placed file so no card shows the same picture twice. Neligan Fig 29.33 (sclerosing hemangioma) is the same photograph as Review of PRS Fig 24.12 (dermatofibroma), which is the one placed.",
 "Figures outside the scope placed because they show a card's fact better: Grabb Fig 101.13 (Marjolin ulcer), Neligan V2 Fig 20.24 (rhinophyma shaving), Review of PRS Fig 16.9 (glomus tumor with MRI), Green's Fig 3.10 (pyoderma gangrenosum) and Operative Techniques P7-42 Tech Fig 4 (hidradenitis excision).",
 "Neligan figures not in the figure index (29.16, 29.18, 29.24, 29.30, 29.36, 29.37, 29.52, 29.56, 29.65, 29.68) and Neligan Table 30.4 (NCCN imaging) were met on the page and placed all the same.",
 "Lesion photographs with no card of their own anywhere in the collection (epidermal nevus, dermoid cyst, apocrine cystadenoma, chondroid syringoma, steatocystoma, lentigo simplex, schwannoma, juvenile xanthogranuloma, lipomas, exostosis, accessory auricle, foreign-body granulomas, arteriovenous malformation, oral mucous cyst, infantile digital fibroma, porokeratosis) are placed on FLP7R1duZJ, the card that classifies skin tumors by embryonic origin. Each is a card gap for a later update run.",
 "Keloid, hypertrophic scar, port-wine stain, hemangioma, venous malformation and epidermal inclusion cyst photographs are placed on the existing cards of chapters 1, 3, 21 and 96 that test those lesions.",
 "Generated diagrams (no textbook figure, and web figures cannot be downloaded from either shell): purpura fulminans, aspirin before dermatologic surgery, cherry angiomas, cylindroma/spiradenoma/trichoepithelioma with Brooke-Spiegler syndrome, cutis laxa. Every label is a phrase of the card's own source sentence; the notes are tagged Generated.Figure.",
 "UV, sunscreen and SPF cards carry topic-level figures only (Janis aging-skin histology, Netter skin cross section); the H-zone cards carry BCC photographs and the risk table, as no book in scope draws the H zone.",
 "Tables are typed from the page images and keep the book's own characters, including en dashes and comparison symbols. Printed oddities kept as printed: Janis Table 16.2 'mwelanocytes'; Janis Table 16.3 'hydroxyzine' throughout the structure column (the book's misprint, likely hydroxylysine/hydroxyproline; not corrected); Janis Table 20.2 low-risk cheek size '≥10 mm'; Janis Table 20.4 'Stage NIC' (IIIC) and N0 in the metastasis column for stage 0; Review of PRS Table 25.1 'lactase dehydrogenase'.",
 "Janis Table 20.3 prints 'Melanoma in situ <1.0 mm' on the T1 row and leaves Tis blank, a layout shift; the words are split back to Tis and T1 as the existing card already had them.",
 "The Table 20.2 already on SkjssyAuKi (from an earlier run) omits the rows 'Rapidly growing' and 'Lymphovascular invasion'; resource fields are only appended to in a rerun, so that copy is unchanged and the complete table is placed on the other notes.",
 "The Hurley table caption on the two Hurley-stage cards of the gap-check (BL6NcIrLHd, AT6jTdCkbG) was changed from 'Table.' to 'Table (unnumbered).' so the v14 table gate accepts it; the table itself is unchanged.",
 "Grabb Table 17.2 already on YpK8Z3AJE/ and EMIZx8mBqO is a rearranged two-column version; it stays, and the single-column page version is placed on the other Mohs cards.",
]
