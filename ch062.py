import sys, os; sys.path.insert(0, os.path.expanduser("~/mnt/Anki/_ClaudeProject/scripts")); import upd
SOURCES = ["Gap-check of the existing 66-note set against the ISE Breast augmentation and mastopexy deck (2010-2024, 109 questions)"]
I = " [ASPS in-service rationale]"
XT = {}
BR = "!!PSU::Board.Recall::Breast"
REG = 'Figure 62.2. Grades of breast ptosis (Normal, Pseudoptosis, Grade 1-3).<br><img src="GrabbSmith9_ch62_fig62.2.png" style="width: 500px;">'
RGS = "Regnault defined the degree of ptosis by evaluating the relationship of the nipple to the inframammary fold. In pseudoptosis, the nipple is above or at the level of the inframammary fold, with the majority of the breast tissue below. In Grade 1, or mild ptosis, the nipple is within 1 cm of the level of the inframammary fold and above the lower contour of the breast and skin envelopes. In Grade 2, or moderate ptosis, the nipple is 1 to 3 cm below the inframammary fold but above the lower contour of the breast and skin envelopes. In Grade 3, or severe ptosis, the nipple is more than 3 cm below the inframammary fold and below the lower contour of the breast and skin envelopes."

def c(t, a, x="", **k): return dict(t=t, x=x, a=a+I, tags=[BR], **k)
NEW = [
c("Polythelia is associated with abnormalities of the {{c1::renal}} system.",
  "The presence of a supernumerary nipple occurs in 2-6% of females. Polythelia is the presence of two or more supernumerary nipples. A correlation exists between renal disease and polythelia. Regular physical examination and urinalysis should be performed in patients with polythelia and any noted abnormality should alert the physician to the need for a renal ultrasound.",
  "supernumerary nipples occur in 2-6% of females"),
c("The most common location for ectopic breast tissue is the {{c1::axilla}}.",
  "The most common location for ectopic breast tissue is in the axillae, although it can be found anywhere along the milk line from the axillae to the groin. The tissue found in these ectopic locations is breast tissue with the same characteristics and propensity for disease as normally located breast tissue.",
  "anywhere along the milk line from axilla to groin<br>same propensity for disease as normal breast"),
c("{{c1::Amazia}} is absence of the mammary gland with the nipple-areolar complex present.",
  "Amazia is an absence of the mammary gland with a present nipple areolar complex, and amastia is complete absence of the mammary gland and nipple areolar complex. Athelia is an absence of the nipple.",
  "athelia: absence of the nipple"),
c("{{c1::Amastia}} is complete absence of the mammary gland and the nipple-areolar complex.",
  "Amazia is an absence of the mammary gland with a present nipple areolar complex, and amastia is complete absence of the mammary gland and nipple areolar complex. Athelia is an absence of the nipple."),
c("{{c1::Anterior thoracic hypoplasia}} is breast hypoplasia with a sunken chest wall but a normal sternum and pectoralis major.",
  "Anterior thoracic hypoplasia is characterized by hypoplasia of the breast in the context of normal sternum and normal pectoralis major muscle. It is distinguished from Poland syndrome by the normal pectoralis major muscle.<br>Anterior thoracic hypoplasia is a syndrome composed of an anterior chest wall depression resulting from posteriorly displaced ribs, hypoplasia of the ipsilateral breast, and a superiorly displaced nipple-areola complex.",
  "superiorly displaced nipple-areolar complex, posteriorly displaced ribs<br>Poland syndrome: pectoralis major abnormal"),
c("Postmenopausal involution of the breast follows the fall in {{c1::estrogen}} and progesterone.",
  "With the onset of menopause, there is a decrease in the secretion of estrogen and progesterone. As a result of the decrease in the circulating levels of these hormones, the breast undergoes regression and atrophy of the glandular elements."),
c("Breast ptosis results from tissue atrophy, loss of skin elasticity, and attenuation of the {{c1::Cooper ligaments}}.",
  "Breast ptosis is a complex interaction of events, informed by breast size, gravity, aging, lactation, and parity. It occurs through a combination of atrophy of the breast tissue, loss of elasticity of the skin envelope, and attenuation of Cooper ligaments."),
c("The hallmarks of tuberous breast are a {{c1::constricted base}}, a high inframammary fold, and herniation of parenchyma into the areola.",
  "The features noted in the tuberous breast deformity include a constricted breast base, decreased breast parenchyma, abnormal elevation of the inframammary fold, a decreased skin envelope, and herniation of the breast parenchyma through the central breast and into the areola.",
  "also hypoplastic parenchyma, deficient lower pole, enlarged areola, asymmetry"),
c("The proposed cause of tuberous breast is a constricting {{c1::fibrous ring}} at the periphery of the areola.",
  "A constricting fibrous ring at the level of the areola periphery, representing probably a thickening of the superficial fascia coupled with the normally absent fascial layer in the NAC, has been proposed as a likely cause. It is usually denser at the lower part of the breast and does not allow the developing breast parenchyma to expand during puberty.",
  "thickened superficial fascia, denser in the lower breast"),
c("Tuberous breast correction uses a periareolar approach with {{c1::radial release}} of the parenchymal bands and lowering of the inframammary fold.",
  "Surgical intervention usually includes reduction of the periareolar herniation with periareolar incisions and radial release of parenchymal bands.<br>In this patient, the inframammary crease must be lowered to accommodate the implant and improve the vertical skin deficiency. Radial release of the lower pole breast fascia is done with either a cautery or a knife. Multiple radial incisions are made, thereby allowing the tight crease to expand and decrease the chance for a double-bubble deformity."),
c("A double-bubble deformity is two parallel transverse lines in the lower pole, the upper one being the {{c1::native inframammary fold}}.",
  "A double-bubble breast deformity following breast augmentation mammaplasty is represented by the development of two parallel, curvilinear transverse lines in the lower pole of the breast. The native inframammary fold is disrupted and represented by the superior transverse line. The lower transverse line represents the lower limit of implant pocket dissection or the final position of implant descent.",
  "lower line: limit of pocket dissection or implant descent"),
c("Anatomy predisposing to a double-bubble deformity is a tuberous breast, a constricted fold, or a short {{c1::fold-to-nipple}} distance.",
  "Predisposing anatomic factors for the development of a double-bubble deformity include tuberous breasts, constricted inframammary folds, or a short inframammary fold-to-nipple distance. Other factors that can increase the risk for the development of a double-bubble deformity include glandular ptosis, postpartum involution of the breasts, excessive implant size, and overdissection of the implant pocket.",
  "also glandular ptosis, excessive implant size, overdissection of the pocket"),
c("Subpectoral implant placement {{c1::increases::increases/decreases}} the risk of double-bubble deformity relative to subglandular placement.",
  "Subpectoral placement of implants increases the risk for double-bubble deformity while subglandular placement of implants decreases the risk."),
c("A nonhealing implant wound weeks after surgery with negative routine cultures suggests {{c1::atypical mycobacterial}} infection.",
  "NTM infections can be more indolent and manifest weeks, or even months, following surgery. They occur most commonly with erythema, swelling, and clear drainage, although purulence may be seen. Fever may be absent. Routine Gram stains and cultures are usually negative. Therefore, it is imperative to request acid-fast bacilli staining and mycobacterial cultures if suspicion of NTM infection is high.<br>Given this patient's history of travel to Latin America for surgery, the diagnosis of an atypical mycobacterial infection, such as Mycobacterium abscessus, should be strongly considered.",
  "request acid-fast staining and mycobacterial cultures<br>Mycobacterium fortuitum, Mycobacterium abscessus<br>erythema, swelling, clear drainage, often no fever"),
c("Atypical mycobacterial implant infection needs implant removal, debridement, and {{c1::3 to 6 months}} of antibiotics.",
  "Removal of the prosthesis and thorough debridement of the periprosthetic space, followed by long-term (3 to 6 months) antibiotic therapy, is required to treat this infection. Culture sensitivities should guide the antibiotic regimen, but ciprofloxacin, trimethoprim-sulfamethoxazole (Bactrim), clarithromycin, and doxycycline are used commonly for treatment. Reimplantation of the prosthesis should not be considered for a period of at least 6 months.",
  "ciprofloxacin, trimethoprim-sulfamethoxazole, clarithromycin, doxycycline<br>no reimplantation for at least 6 months"),
c("Postoperative antibiotics have {{c1::not::have/have not}} been shown to prevent capsular contracture after augmentation.",
  "Though capsular contracture is the most common long-term implant complication of breast augmentation, routine postoperative antibiotics have not been shown to decrease this complication. Postoperative antibiotic therapy has not been demonstrated to be effective in preventing capsular contracture."),
c("The most common organism isolated from contracted breast implant capsules is {{c1::Staphylococcus epidermidis}}.",
  "The leading theory is that capsular contracture stems from a subacute infection leading to biofilm formation. In one study, the most common isolate was Staphylococcus epidermidis, implying contamination of the implant with insertion.",
  "implies contamination at insertion"),
c("Screening mammography of an augmented breast uses {{c1::Eklund}} views, with the implant pushed back and the breast tissue pulled forward.",
  "Current recommendations for breast cancer screening in women with augmentation mammaplasty include mammography with Eklund views. In the Eklund technique, the prosthesis is pushed back against the chest wall, and the breast tissue is pulled forward and around the prosthesis. The use of this technique increases the sensitivity of mammography for breast cancer."),
c("The most sensitive and specific study for silent rupture of a silicone breast implant is {{c1::MRI}}.",
  "MRI scan would be the most sensitive and specific method for detection of silent rupture of a silicone breast implant in this patient. Classic MRI findings indicating rupture include the linguini sign or the teardrop sign. Ultrasonography is a less costly method of implant evaluation but this method is highly operator-dependent.",
  "ultrasound: cheaper but operator dependent"),
c("The {{c1::linguine}} sign on MRI is the collapsed implant shell floating in gel and indicates {{c2::intracapsular}} rupture.",
  "The linguine sign describes multiple low-signal curvilinear lines on MRI that correlated to the collapsed implant shell. It is an indication of intracapsular rupture.<br>Of the options listed, only the linguine sign is consistent with intracapsular silicone prosthesis rupture and represents the prosthesis shell floating in free silicone gel."),
c("BIA-ALCL is a {{c1::CD30}}-positive, ALK-{{c2::negative}} T-cell lymphoma.",
  "This patient has breast implant-associated anaplastic large cell lymphoma (BIA-ALCL) which is a distinct form of CD30-positive T-cell, non-Hodgkin's lymphoma that arises in association with a breast implant. All known cases of BIA-ALCL are CD30-positive and -negative for ALK, distinct from systemic ALCL which is ALK-positive.",
  "systemic anaplastic large cell lymphoma: ALK positive"),
c("The most common presentation of BIA-ALCL is an isolated {{c1::late-onset seroma}}.",
  "BIA-ALCL patients typically present with a spontaneously occurring periprosthetic fluid collection or capsule-associated mass approximately 10 years following implantation of the breast implant. A recent systematic review revealed that 66% of BIA-ALCL patients presented with isolated late-onset seroma while only 8% presented with an isolated new breast mass.",
  "66% isolated late seroma, 8% isolated mass<br>about 10 years after implantation"),
c("The first study for a suspected BIA-ALCL fluid collection or mass is {{c1::ultrasound}}.",
  "Initial workup includes ultrasound for evaluation of a periprosthetic fluid collection or mass. Periprosthetic fluid collections should undergo fine-needle aspiration, while masses require tissue biopsy.<br>The sensitivity and specificity of ultrasound for detecting a seroma has been equal or better than MRI or 3D mammography.",
  "fluid: fine-needle aspiration<br>mass: tissue biopsy"),
c("Treatment of localized BIA-ALCL is removal of the implant with {{c1::complete capsulectomy}}.",
  "National Comprehensive Cancer Network (NCCN) guidelines for treatment of BIA-ALCL recommend complete removal of the lymphoma (fluid and/or mass), complete capsulectomy, and removal of the implant. More advanced disease may require chemotherapy, radiotherapy, and/or lymph node dissection.",
  "advanced disease: chemotherapy, radiotherapy, lymph node dissection"),
c("Most late seromas around textured implants are benign and come from a {{c1::double capsule}}.",
  "It is important to remember that BIA-ALCL is extremely rare and that most patients presenting with a late seroma will not have lymphoma, but will have peri-prosthetic fluid from the textured surface pulling away from the capsule and forming a double capsule.",
  "textured surface pulls away from the capsule<br>still aspirated for CD30 to rule out lymphoma"),
c("Capsular contracture risk in primary augmentation is lower with an {{c1::inframammary}} incision, textured implants, and subpectoral placement.",
  "Studies have shown a decreased relative risk for Baker grade 3-4 capsular contracture in primary breast augmentation associated with inframammary fold incision, textured implants, and subpectoral placement. The relative risk for capsular contracture was increased with periareolar or axillary incision, smooth implants, and subglandular placement. There is no evidence that wearing a support bra or implant massage will decrease the risk for capsular contracture.",
  "higher with periareolar or axillary incision, smooth implants, subglandular placement<br>no benefit from massage or a support bra"),
c("The capsular contracture benefit of textured implants is seen in the {{c1::subglandular}} position and is minimal in a subpectoral pocket.",
  "Texturing of the implant surface has been shown to decrease the rate of capsular contracture when compared with smooth implants when the implants are placed in the subglandular position. The benefit of textured implants may not be present when the implants are placed in a submuscular pocket.<br>Textured surface prostheses are superior to smooth prostheses in decreasing capsular contracture. However, this advantage is minimal when using saline prostheses in a subpectoral pocket."),
c("Increasing silicone cross-linking makes an implant more {{c1::cohesive}} and form stable, with less rippling and folding.",
  "The current, fifth-generation silicone breast implants derive their cohesiveness from the cross-linking of the silicone. Increasing the amount of cross-linking leads to an increase in cohesiveness and a firmer implant. This may lead to less rippling and folding because of resistance to collapse. Increasing cohesiveness, however, does have some disadvantages with potential risks for gel fracture and delamination of the implant shell.",
  "drawbacks: gel fracture, shell delamination"),
c("The main drawback of shaped implants is {{c1::rotation}}, which demands a precise surgical pocket.",
  "The biggest drawback of shaped implants is the need to place them in a precise surgical pocket lest they rotate, causing deformity and potentially requiring reoperation. Malrotation rates are low, typically in the 1.5% range.",
  "malrotation about 1.5%"),
c("Compared with smooth implants, textured implants have more visible {{c1::rippling}}.",
  "The use of textured prostheses is associated with a significant rate of rippling when compared with smooth prostheses. One study reported over a two-fold increase. Visible rippling can be minimized with subpectoral implantation as well as by limiting the use of these prostheses to patients with more native breast tissue. Rippling is more pronounced with saline-filled prostheses.",
  "more pronounced with saline fill and thin coverage<br>minimized by subpectoral placement"),
c("The most common complication of implant-based augmentation mammaplasty is {{c1::reoperation}}.",
  "Augmentation mammaplasty is known to have high rates of complications including reoperation. Infection, seroma, hematoma, and early implant rupture are rare in elective, cosmetic augmentation mammaplasty."),
c("In transaxillary augmentation, staying subdermal and out of the {{c1::axillary fat}} protects the intercostobrachial nerve.",
  "During transaxillary augmentation mammaplasty, prevention of sensory changes to the medial aspect of the upper extremity requires a subdermal dissection and avoids dissection into the axillary fat. Branches of the intercostobrachial and medial brachial cutaneous nerves provide sensory innervation to the medial upper extremity. Both nerves course superficially through the axillary fat posterior to the lateral border of the pectoralis major muscle.",
  "also the medial brachial cutaneous nerve<br>injury: numbness of the inner arm"),
c("Silicone breast implants have {{c1::no}} demonstrated causative association with connective tissue disease.",
  "Multiple cohort studies and case control studies in Europe and North America have failed to determine a causative association between silicone breast prostheses and any traditional or atypical connective tissue diseases."),
dict(t="In Regnault grade {{c1::I}} ptosis, the nipple lies within 1 cm of the inframammary fold and above the lower contour of the breast.", a=RGS+I, g=REG, tags=[BR]),
dict(t="In Regnault grade {{c1::II}} ptosis, the nipple lies 1 to 3 cm below the inframammary fold but above the lower contour of the breast.", a=RGS+I, g=REG, tags=[BR]),
dict(t="In {{c1::pseudoptosis}}, the nipple is at or above the inframammary fold with the majority of the breast tissue below it.", a=RGS+I, g=REG, tags=[BR]),
c("The most common complication of circumareolar mastopexy is {{c1::areolar widening}}.",
  "A common complication of the donut (circumareolar) mastopexy is widening of the areola. This can be minimized by using a Gore-Tex suture placed using the wagon-wheel technique and limiting the amount of skin resected to a 2:1 ratio of outside diameter to areolar diameter.<br>Areolar spreading is the most common complication of this technique.",
  "limited by a permanent wagon-wheel suture<br>skin resection kept to a 2:1 ratio of outer to areolar diameter"),
c("A nipple set too high after vertical mastopexy is lowered by resecting {{c1::lower pole skin}} at the inframammary fold.",
  "This case illustrates superior nipple malposition. The distance from nipple to inframammary (IMF) fold of 14 cm is much too long. The correct answer is to resect the lower pole skin at the IMF in order to move the nipple down. This would create a T scar and improve nipple position.",
  "converts the scar to a T"),
c("The mastopexy outcome most difficult to correct is a {{c1::high-riding nipple}}.",
  "Revisional surgery for correction of a high-riding nipple is complex, and it is difficult to achieve a favorable result because of the surgeon's and patient's desire to avoid a scar extending superior to the nipple areola. Further, the paucity of excess skin between the nipple and clavicle limits the reconstructive options.",
  "little spare skin between nipple and clavicle"),
c("The ideal upper pole to lower pole ratio of the breast is {{c1::45:55}}.",
  "Breasts with an upper pole-to-lower pole ratio of 45:55 were identified as defining the ideal breast."),
c("After massive weight loss the breast shows grade III ptosis, {{c1::medialization}} of the nipple-areolar complex, and a lateral axillary fat roll.",
  "Patients typically present with severe breast ptosis (Grade III), medialization of the nipple-areola complex, lateralization of the breast mound, and extension to a lateral axillary fat roll, which often extends well into the back.",
  "breast mound lateralized, flat upper pole"),
]

UPD = {
 "BKQ24fRXwr": dict(add=dict(a="During puberty, estrogen controls the growth of the breast ducts. Progesterone controls the growth of the glandular buds."+I), tags_add=[BR]),
 "RGMV2jSM3o": dict(add=dict(a="Polythelia, or supernumerary nipples, occur as a result of incomplete involution of one of the many epithelial buds along the mammary ridge."+I), tags_add=[BR]),
 "jKNgpSJBgW": dict(add=dict(a="A dopamine agonist such as bromocriptine will cause decreased lactation in cases of galactorrhea/galactocele, thereby improving wound healing. Antibiotics are generally not required, because the exudate is sterile."+I), tags_add=[BR]),
 "fKGy0GCmYS": dict(add=dict(a="Mondor disease of the breast is a benign, self-limiting thrombophlebitis of the inframammary veins. Clinically, Mondor disease usually occurs 2 to 3 weeks postoperatively as a painful, tender cord within the superficial veins of the thoracoepigastric system. Management is observation and includes the use of warm, moist dressings and anti-inflammatory agents for symptomatic relief."+I), tags_add=[BR]),
 "UA5wwUaqwJ": dict(add=dict(a="Muscle contraction deformity and implant displacement are corrected with the removal of the implant and placement into a newly created subglandular plane from the current subpectoral plane."+I), tags_add=[BR]),
 "L3~(:*uNk6": dict(add=dict(a="The superior pedicle receives its arterial blood supply primarily from the internal mammary branch from the second interspace. The inferior pedicle and central pedicle designs are primarily supplied by branches of the internal mammary system from the fourth interspace. The medial pedicle design receives its arterial input mainly from the third superficial branch of the internal mammary artery. The lateral pedicle design receives its arterial supply from superficial branches of the lateral thoracic artery."+I), tags_add=[BR]),
 "1fxZYajVrK": dict(add=dict(a="The lateral cutaneous branch of the fourth intercostal nerve is most commonly responsible for nipple and areola sensitivity."+I), tags_add=[BR]),
 "iWvfGFikdn": dict(add=dict(a="The most important factor in determining the maximum acceptable prosthesis size in this patient is breast base width."+I), tags_add=[BR]),
 "xZw39GRsG0": dict(add=dict(a="The overwhelming majority of reported cases of breast implant-associated anaplastic large cell lymphoma (BIA-ALCL) have been associated with textured surface implants. Avoiding textured implants is the most likely strategy for minimizing BIA-ALCL."+I), tags_add=[BR]),
 "umJDMy2BYJ": dict(add=dict(a="The classic features of Poland syndrome include absence of the sternal head of the pectoralis major, hypoplasia and/or aplasia of the breast or nipple, deficiency of subcutaneous fat and axillary hair, abnormalities of the rib cage, and upper extremity anomalies."+I), tags_add=[BR]),
}
DUP_OK = ["The most common complication of circumareolar mastopexy is areolar widening."]   # different procedure and complication from 4feQfUumCC (breast reduction, delayed healing)
NOTES = [
 "This was the largest gap of the 13 chapters: 66 existing notes against a 109-question in-service deck. 41 cards were added, covering congenital breast anomalies, tuberous breast and double-bubble deformity, atypical mycobacterial infection, implant imaging, BIA-ALCL workup and treatment, contracture risk factors, implant characteristics, the remaining Regnault grades, and mastopexy complications.",
 "FDA rupture surveillance: the in-service rationales still quote MRI at 3 years and every 2 years after. The existing card nhW22ABSsL carries the current schedule (5 to 6 years, then every 2 to 3 years) and was left as it is; no card with the older schedule was added.",
 "Regnault grades: Michigan and the in-service rationale define grades by centimetres below the fold, Grabb and Janis qualitatively. The new grade I and II cards use the in-service wording; the discrepancy line already sits on ZUVDGyzZBO.",
 "Figures: the three new Regnault cards carry Grabb figure 62.2, already in the collection. No new figures were extracted.",
 "Not carded: malpractice and patient-selection items, PIP implants, seat belt injury, papilloma on core biopsy.",
]

# =====================================================================================================
# UPDATE RUN 2026-10-22 (Card Instructions v15, section U.2, with the figure and table mandates).
# Kim's decisions 2026-10-22: Ch 62 is next in the queue; the working copy is current for Ch 62; full scope in passes
# (pass 1 Grabb, Janis, Michigan, Review of PRS, PRS Essentials; pass 2 Neligan V5; pass 3 Operative Techniques).
# Review of PRS ch 9 moved out of this scope (to Grabb 73; its gynecomastia items wait for Grabb 64), and Janis ch 50
# belongs to Grabb 73: their anatomy and congenital figures and tables are placed on this chapter's cards where relevant.
# =====================================================================================================
import re as _re, json as _json, importlib, figrun
sys.path.insert(0, os.path.expanduser("~/mnt/Anki/_ClaudeProject/chapters/plans"))
import ch062_tables as TT; importlib.reload(TT)
SOURCES += ["2026-10-22 pass 3: Operative Techniques P4-01 to P4-04 and P4-06, figures and Table 1 of P4-04 read from the pages"]
SOURCES += ["2026-10-22 update run: Grabb ch62, Janis ch49, 50, 51, 52, 53, Michigan ch36, Review of PRS ch9 and ch11, PRS Essentials ch18, "
            "ISE Breast augmentation and mastopexy deck (isegap re-run, OPEN items read), figures and tables read from the pages"]
G = " [Grabb Ch. 62]"; M = " [Michigan Ch. 36]"; R11 = " [Review of PRS Ch. 11]"; R9 = " [Review of PRS Ch. 9]"; PE = " [PRS Essentials Ch. 18]"
J49 = " [Janis Ch. 49]"; J50 = " [Janis Ch. 50]"; J51 = " [Janis Ch. 51]"; J52 = " [Janis Ch. 52]"; J53 = " [Janis Ch. 53]"
TJ49 = upd.tag("janis", 49); TJ50 = upd.tag("janis", 50); TJ51 = upd.tag("janis", 51); TJ52 = upd.tag("janis", 52); TJ53 = upd.tag("janis", 53)
TM36 = upd.tag("michigan", 36); TR11 = upd.tag("review", 11); TR9 = upd.tag("review", 9); TPE18 = upd.tag("prs", 18)

# ---------------- figure and table library
K = {}
def _fig(cap, file, w=450): return f'{cap}<br><img src="{file}" style="width: {w}px;">'
def _k(key, col, cap, file, w=450, tags=()): K[key] = (col, _fig(cap, file, w), file, list(tags))
def _t(key, col, html, ident, tags=()): K[key] = (col, html, ident, list(tags))
_GF = "GrabbSmith9_ch62_fig"
_k("G1", "g", "Figure 62.1. Breast measurements. BW, breast base width; N-IMF, nipple-to-inframammary fold; SN-N, sternal notch-to-nipple.", _GF + "62.1.png", 400)
_k("G2", "g", "Figure 62.2. Grades of breast ptosis based on the position of the gland and nipple relative to the inframammary fold.", _GF + "62.2.png", 500)
_k("G3", "g", "Figure 62.3. Dual plane levels. Dual plane 1 is a complete division of the pectoralis major muscle (PMM) along the inframammary fold. Dual plane 2 is release of the breast tissue off the PMM up to the lower areola. Dual plane 3 is release of the breast tissue off the PMM up to the upper border of the areola.", _GF + "62.3.png", 400)
_k("G5", "g", "Figure 62.5. Periareolar mastopexy incision placement and final scar location.", _GF + "62.5.png", 400)
_k("G6", "g", "Figure 62.6. Vertical mastopexy incision placement and final scar location.", _GF + "62.6.png", 400)
_k("G7", "g", "Figure 62.7. Wise-pattern or inverted-T mastopexy incision placement and final scar location.", _GF + "62.7.png", 400)
_k("G8", "g", "Figure 62.8. Before and after augmentation mastopexy. Bilateral Wise pattern augmentation mastopexy with 405 mL moderate profile smooth round silicone implants placed submuscular (dual plane).", _GF + "62.8.png", 450)
T621 = ('<b>Table 62.1. Relative indications for staged augmentation mastopexy.</b><br><table border="1" cellpadding="3" style="border-collapse:collapse;">'
        '<tr><td>Obesity: BMI &gt; 30</td></tr><tr><td>Large, Pendulous Breasts—Needs volume reduction</td></tr>'
        '<tr><td>Significant Breast Ptosis—Nipple-areolar complex Elevation &gt; 5-6 cm</td></tr><tr><td>Vertical Excess &gt; 8-10 cm (or possibly &gt;6 cms)</td></tr>'
        '<tr><td>Unrealistic Expectations (Patient will not accept reoperation rate &gt;20%)</td></tr><tr><td>Smoker refusing to quit &gt;4 wk</td></tr>'
        '<tr><td>Previous surgery impacting blood supply</td></tr></table>')
_t("GT621", "g", T621, "<b>Table 62.1.")
_JF = "Janis_ch0"
for _key, _f, _cap, _w, _tg in [
    ("J49_1", "49_fig49.1", "Figure 49.1. A-D, Toward the end of fetal development, acini develop around tips of lactiferous ducts creating mammary pit.", 450, TJ49),
    ("J49_2", "49_fig49.2", "Figure 49.2. Tanner stages 1 through 5 anterior and lateral views.", 450, TJ49),
    ("J49_3", "49_fig49.3", "Figure 49.3. Vascular supply of the breast.", 400, TJ49),
    ("J49_4", "49_fig49.4", "Figure 49.4. Innervation in the breast.", 400, TJ49),
    ("J49_5", "49_fig49.5", "Figure 49.5. Würinger's septum.", 450, TJ49),
    ("J49_6", "49_fig49.6", "Figure 49.6. Lobules are situated in a radial distribution.", 350, TJ49),
    ("J49_7", "49_fig49.7", "Figure 49.7. Ideal breast measurements. IMF, inframammary fold; INP, ideal nipple plane; MCP, midclavicular point; MHP, midhumeral plane; SN, sternal notch.", 450, TJ49),
    ("J49_8", "49_fig49.8", "Figure 49.8. Breast footprint.", 350, TJ49),
    ("J49_9", "49_fig49.9", "Figure 49.9. A, B, Underlying musculature.", 450, TJ49),
    ("J50_1", "50_fig50.1", "Figure 50.1. Milk line mammary ridge.", 300, TJ50),
    ("J50_2", "50_fig50.2", "Figure 50.2. Tubular breast reconstruction.", 450, TJ50),
    ("J51_1", "51_fig51.1", "Figure 51.1. Implant location. A, Subglandular augmentation. B, Completely submuscular augmentation. C, Biplanar augmentation.", 400, TJ51),
    ("J51_3", "51_fig51.3", "Figure 51.3. Development of subglandular capsular contracture in smooth versus textured implants at 10 years.", 450, TJ51),
    ("J52_1", "52_fig52.1", "Figure 52.1. Regnault classification of breast ptosis. A, Pseudoptosis. B, Grade I ptosis. C, Grade II ptosis. D, Grade III ptosis.", 450, TJ52),
    ("J52_2", "52_fig52.2", "Figure 52.2. Benelli periareolar mastopexy. Markings, undermining, and parenchymal coning.", 400, TJ52),
    ("J52_3", "52_fig52.3", "Figure 52.3. Vertical mastopexy without undermining. Inferior skin, fat, and gland are resected en bloc. The nipple is transposed to the desired position, followed by vertical closure of the medial and lateral breast pillars.", 450, TJ52),
    ("J52_4", "52_fig52.4", "Figure 52.4. Vertical scar mastopexy techniques of Lassus (left), Lejour (center), and Hammond (right).", 450, TJ52),
    ("J52_5", "52_fig52.5", "Figure 52.5. Skin incision patterns for inverted-T mastopexy techniques.", 450, TJ52),
    ("J52_6", "52_fig52.6", "Figure 52.6. Breast appearance after massive weight loss.", 450, TJ52),
    ("J52_7", "52_fig52.7", "Figure 52.7. Wise-pattern markings. Shading indicates areas to be de-epithelialized.", 350, TJ52),
    ("J52_8", "52_fig52.8", "Figure 52.8. Medial and lateral areas of breast are rotated to create the appropriate shape.", 400, TJ52),
    ("J52_9", "52_fig52.9", "Figure 52.9. The breast is anchored to rib periosteum, and gland is reshaped.", 400, TJ52),
    ("J53_1", "53_fig53.1", "Figure 53.1. Regnault classification of breast ptosis. A, Grade I. B, Grade II. C, Grade III.", 450, TJ53),
    ("J53_2", "53_fig53.2", "Figure 53.2. Pseudoptosis.", 400, TJ53),
    ("J53_3", "53_fig53.3", "Figure 53.3. A, Skin stretch. B, Nipple-to-inframammary fold (IMF) stretch. C, Vertical excess measurement.", 450, TJ53),
    ("J53_4", "53_fig53.4", "Figure 53.4. Algorithm for selecting mastopexy, one-stage augmentation-mastopexy, or two-stage mastopexy. N-IMF, nipple-to-IMF distance; SS, skin stretch; VE, vertical excess.", 400, TJ53)]:
    _k(_key, "j", _cap, _JF + _f + ".png", _w, [_tg])
_k("J51_2", "j", "Figure 51.2. Dual-plane augmentation techniques.", "Janis_ch51_fig51.2.png", 400, [TJ51])
_k("MI2", "m", "Figure 36-2. Vertical reduction technique (LeJour).", "Michigan_ch36_fig36.2.png", 400, [TM36])
_RP = "ReviewPRS_ch0"
for _key, _f, _cap, _w, _tg in [
    ("R11_1", "11_fig11.1", "Review of PRS Figure 11.1. Preoperative measures (taken before breast augmentation) include breast height (BH), breast width (BW), nipple to inframammary fold (N:IMF), intermammary distance (IMD), and suprasternal notch to nipple (SSN:N).", 400, TR11),
    ("R11_2", "11_fig11.2", "Review of PRS Figure 11.2. Statistical standards for the dimensions of the breast.", 400, TR11),
    ("R11_3", "11_fig11.3", "Review of PRS Figure 11.3. Breast ptosis classification as described by Regnault.", 250, TR11),
    ("R11_4", "11_fig11.4", "Review of PRS Figure 11.4. Different types of breast ptosis. IMF, inframammary fold.", 400, TR11),
    ("R9_1", "09_fig9.1", "Review of PRS Figure 9.1. The milk lines.", 300, TR9),
    ("R9_6", "09_fig9.6", "Review of PRS Figure 9.6. Comprehensive breast anatomy.", 500, TR9),
    ("R9_7", "09_fig9.7", "Review of PRS Figure 9.7. Stages of breast development at puberty. (A) Breast bud elevation. (B) Growth and protrusion of the nipple. (C) Elevation of the secondary areolar mound. (D) Regression of the areolar mound to the level of the general breast contour.", 400, TR9),
    ("R9_8", "09_fig9.8", "Review of PRS Figure 9.8. Preoperative appearance of a 19-year-old woman with a fully developed classic tuberous breast deformity.", 350, TR9),
    ("R9_10", "09_fig9.10", "Review of PRS Figure 9.10. (A) A 17-year-old female patient with Poland syndrome. (B) Custom silicone chest wall implant made from moulage. (C) Chest wall implant placed through inframammary incision. (D) Breast implant placed in front of chest wall implant at separate stage.", 450, TR9)]:
    _k(_key, "a", _cap, _RP + _f + ".png", _w, [_tg])
_PF = "PRSEssentials_ch018_"
for _key, _f, _cap, _w in [
    ("PE1", "fig1", "PRS Essentials Figure 1. Ideal nipple position is based on its relationship to the inframammary fold.", 300),
    ("PE2", "fig2", "PRS Essentials Figure 2. Periareolar mastopexy with mesh support.", 400),
    ("PE3", "fig3", "PRS Essentials Figure 3. Vertical mastopexy.", 450),
    ("PE4", "fig4", "PRS Essentials Figure 4. Wise pattern or inverted T mastopexy incision types.", 400),
    ("PE4b", "fig4b", "PRS Essentials Figure 4. Subpectoral implant placement. Release of pectoralis muscle allows the muscle to rise above the implant.", 400),
    ("PE5", "fig5", "PRS Essentials Figure 5. Anatomy and blood supply to the breast.", 400)]:
    _k(_key, "a", _cap, _PF + _f + ".png", _w, [TPE18])
_k("NT194", "n", "Netter Plate 194. Anterior thoracic wall.", "Netter_plate194.png", 500)
_k("NT416", "n", "Netter Plate 416. Pectoral, clavipectoral, and axillary fasciae.", "Netter_plate416.png", 500)
_k("NT190", "n", "Netter Plate 190. Lymph vessels and nodes of mammary gland.", "Netter_plate190.png", 500)
for _key, _col, _h, _id, _tg in [
    ("J501", "j", TT.J501, "<b>Table 50.1.", [TJ50]), ("J502", "j", TT.J502, "<b>Table 50.2.", [TJ50]), ("J503", "j", TT.J503, "<b>Table 50.3.", [TJ50]),
    ("J511", "j", TT.J511, "<b>Table 51.1.", [TJ51]), ("J512", "j", TT.J512, "<b>Table 51.2.", [TJ51]), ("J521", "j", TT.J521, "<b>Table 52.1.", [TJ52]),
    ("J531", "j", TT.J531, "<b>Table 53.1.", [TJ53]), ("J532", "j", TT.J532, "<b>Table 53.2.", [TJ53]), ("R111", "a", TT.R111, "Review of PRS Table 11.1.", [TR11])]:
    _t(_key, _col, _h, _id, _tg)

# ---- pass 2: Neligan V5 (captions from the book, cut, never rewritten)
import html as _html
GENT = "!!PSU::Generated.Figure::Breast"
_NC = _json.load(open(os.path.expanduser("~/mnt/Anki/_ClaudeProject/work/nel5_caps.json")))
_NC.update({"1.14": "Superficial fascial system; sagittal view. The corpus mammae is bounded by two layers of fascia and fat, the anterior and posterior lamina.",
            "1.16": "Superficial fascial system; transverse section. The anterior and posterior lamina connect to the deep fascia of the chest wall in a circular zone of adhesion called the circummammary ligament, which connects the breast to the chest, providing support and structure to the breast.",
            "3.10": "(A-D) The golden ratio in breast augmentation results.", "6.1": "(A-C) Characteristic breast presentation in massive weight loss patients."})
def _nk(num, w=400):
    ch = num.split(".")[0]
    cap = "Neligan V5 Figure %s. %s" % (num, _html.escape(_NC[num], quote=False).replace("–", "-"))
    _k("N" + num.replace(".", "_"), "a", cap, f"Neligan_V5_chV5-{ch}_fig{num}.png", w)
for _num in ("1.1 1.2 1.3 1.5 1.6 1.7 1.8 1.9 1.10 1.11 1.12 1.13 1.14 1.15 1.16 1.18 1.19 1.20 2.1 2.2 2.3 2.4 2.5 2.6 2.8 2.10 2.11 2.12 2.13 2.15 "
             "3.4 3.7 3.8 3.10 3.11 3.12 3.16 3.18 3.20 5.1 5.2 5.3 5.4 5.5 5.6 5.7 5.8 5.9 5.11 5.12 6.1 6.2 6.3 7.1 7.2 7.3 7.4 7.5 7.6 7.7 7.8 7.9 "
             "10.1 10.2 11.1 11.2 11.3 11.4 11.5 11.6 11.7 11.8 11.9 13.1 13.2 13.3 13.4 13.5 13.8 13.9 13.10 13.11 13.12 13.13 14.2 14.3 14.4").split():
    _nk(_num)
_k("N4_17", "a", "Neligan V5 Figure 4.17. Case example of autologous fat transfer + external vacuum expansion (EVE).", "Neligan_V5_chV5-4_fig4.17.png", 400)
for _key, _h, _id in [("N1T1", TT.N1T1, "Neligan V5 Table 1.1."), ("N1T2", TT.N1T2, "Neligan V5 Table 1.2."), ("N2T1", TT.N2T1, "Neligan V5 Table 2.1."),
                      ("N2T2", TT.N2T2, "Neligan V5 Table 2.2."), ("N5T1", TT.N5T1, "Neligan V5 Table 5.1."), ("N7T1", TT.N7T1, "Neligan V5 Table 7.1."),
                      ("N11T1", TT.N11T1, "Neligan V5 Table 11.1."), ("N13T1", TT.N13T1, "Neligan V5 Table 13.1."), ("N13T2", TT.N13T2, "Neligan V5 Table 13.2.")]:
    _t(_key, "a", _h, _id)
_k("GEN_NTM", "a", "Diagram (generated from ASPS in-service rationale). Nontuberculous mycobacterial breast implant infection: presentation, workup, treatment and reimplantation.", "Gen_ch062_ntm_implant_infection.png", 450, [GENT])
_k("GEN_EKL", "a", "Diagram (generated from ASPS in-service rationale). The Eklund technique for screening mammography after augmentation.", "Gen_ch062_eklund_view.png", 450, [GENT])
# ---- pass 3 (same build): Operative Techniques Part 4 chapters 1 to 4 and 6 (Volume II by the book's contents; P4-05 is gender-affirming mastectomy, not this scope)
_OTV = "!!PSU::Resources::Operative.Technique::Volume.II::Part.04::"
OT401 = _OTV + "(001)_Transaxillary_Breast_Augmentation"; OT402 = _OTV + "(002)_Breast_Augmentation_Subglandular_Subfascial_and_Submuscular_Implant_Placement"
OT403 = _OTV + "(003)_Breast_Augmentation_Plane_Dual_Plane"; OT404 = _OTV + "(004)_Breast_Augmentation_with_Round_and_Anatomic_Implants"
OT406 = _OTV + "(006)_Mastopexy_Periareolar_Vertical_and_Wise_Pattern"
_OTG = {"P4-01": OT401, "P4-02": OT402, "P4-03": OT403, "P4-04": OT404, "P4-06": OT406}
for _key, _c, _f, _cap, _w in [
 ("O1_T1", "P4-01", "T1", "In this patient, an S-shaped incision was planned. This incision design was used due to the narrow width of the segment of hair-bearing skin. This design permits a longer functional length to attempt to minimize potential damage to the device during placement, and minimize ultimate incision visibility during recovery.", 400),
 ("O1_T4", "P4-01", "T4", "A. In preparation for device placement, two 1-in. Deaver retractors are used to open access to the tissue tunnel. One is placed parallel to the clavicle and one parallel to the lateral rib cage to maximize the opening. An insertion sleeve is used to assist in placement and to minimize device contact with skin and subcutaneous tissues.", 450),
 ("O2_1", "P4-02", "1", "Subglandular implant placement is deep to the breast tissue but superficial to the pectoralis fascia.", 300),
 ("O2_2", "P4-02", "2", "Subfascial implant placement is deep to the breast tissue and the pectoralis major fascia but superficial to the muscle.", 330),
 ("O2_3", "P4-02", "3", "A. Submuscular position of the implant with overlying pectoralis muscle and breast parenchyma. Note that the released inferior edge of the pectoralis major allows lower pole expansion (arrow). B. Anterior view of the implant placement below the pectoralis major.", 450),
 ("O2_4", "P4-02", "4", "A. Arterial blood supply of the breast. B. Nerve branches supplying the breast. C. Muscular attachments to the chest. The pectoralis major is removed on the right side of the picture revealing the underlying pectoralis minor.", 500),
 ("O2_5", "P4-02", "5", "Breast anatomy showing pectoralis fascia posterior to the breast tissue.", 350),
 ("O2_6", "P4-02", "6", "Histologic slide of the inframammary fold (IMF) showing the superficial and deep fascia fusing together.", 300),
 ("O2_7", "P4-02", "7", "Necessary physical exam breast measurements.", 380),
 ("O2_8", "P4-02", "8", "A. Upper pole pinch test less than 2 cm and (B) more than 2 cm.", 450),
 ("O2_9", "P4-02", "9", "Examples of chest wall abnormalities.", 400),
 ("O2_11", "P4-02", "11", "A. The inframammary fold is a natural boundary where the chest and the breast meet. B. Autorotation of the breast. N:IMF is 6 cm at rest. N:IMF is 8 cm on stretch/autorotation.", 450),
 ("O2_T1", "P4-02", "T1", "A. Paramedian line drawn from the nipple to the IMF. Note the 5 cm incision length. B. 5-cm inframammary incision. C. Cuff of Scarpa fascia. D. Upward rotation of the breast with retractor exposes the underlying pectoralis muscle.", 500),
 ("O2_T2", "P4-02", "T2", "A. Periareolar incision noted with dark purple line. B. Periareolar incision along inferior border of NAC. Solid black line is the IMF. C. Periareolar incision along inferior border of NAC with counter tension. Be careful not to aggressively undermine the NAC. Solid black line is the IMF. D. Schematic of the transparenchymal and subcutaneous approach. E. Periareolar transparenchymal approach with electrocautery.", 450),
 ("O2_T3", "P4-02", "T3", "A. Elevation of the overlying breast tissue with underlying pectoralis muscle and fascia. B. Subglandular pocket with pectoralis muscle/fascia visible posterior to the pocket.", 400),
 ("O2_T4", "P4-02", "T4", "Creation of the subfascial plane. The deep pectoralis fascia is elevated with the breast tissue exposing the underlying pectoralis major muscle.", 250),
 ("O2_T5", "P4-02", "T5", "A. Irrigation of breast pocket prior to implant placement. B. Insertion of breast implant into subglandular pocket with Keller funnel. C. Hand-assisted implant pocket assessment and breast tissue redraping. D. Note the pocket control and the medial projection of the implant in the supine position.", 400),
 ("O2_T7", "P4-02", "T7", "A. Inferior/lateral border of the pectoralis major after it was released along the IMF. B. Inferior release of the pectoralis major heading medially toward the sternum. C. Transition zone (TZ) and transition point (TP). Dashed line reveals pectoralis muscle release medially up to the TP. Solid line represents the inframammary fold (IMF).", 450),
 ("O2_15", "P4-02", "15", "A. Waterfall deformity with the breast tissue falling off of the implant. Black curvilinear line represents the breast-implant interface. B, C. Double-bubble deformity resulting from overdissection deep to the pectoralis major muscle attachments on the chest.", 450),
 ("O3_3", "P4-03", "3", "Dual-plane augmentation techniques. The inferior origins of the pectoralis major muscle are disinserted, with preservation of the sternal origins. The more cephalad the dissection between the muscle and the parenchyma, the more cephalad the retraction of the pectoralis muscle.", 400),
 ("O3_4", "P4-03", "4", "Preoperative markings of a 25-year-old female undergoing breast augmentation. Dual plane technique type I was used on the right breast, and dual plane technique type II on the left. The lower pole envelope of the right breast is minimally stretched, compared to the more stretched lower envelope on the left breast.", 400),
 ("O3_T2", "P4-03", "T2", "A,B. The Keller funnel is used for placement of the implants. The no-touch technique is used. There is direct transfer of the implant to the funnel without touching the implant.", 450),
 ("O4_1", "P4-04", "1", "A. Lateral view of a moderate projection (left), full projection (center), and extra full projection (right) 400 mL smooth round silicone gel implant. As the projection increases, the height and the width of the device decrease. B. Moderate height, full projection (left) and full height, full projection (right) anatomic 420-mL gel implants as seen from above.", 450),
 ("O4_3", "P4-04", "3", "The markings are made in the preoperative area and reviewed with the patient. A. Markings for round implants. B. Markings for shaped implants.", 400),
 ("O4_T1", "P4-04", "T1", "A. Tegaderm is applied over the nipple-areolar complex. B. Inframammary incision made to the level of Scarpa fascia. C. Dissection continues in a cephalad direction. D,E. After breast tissue division, the pectoralis major muscle is encountered. F. Dual plane dissection is performed before proceeding with pocket creation.", 450),
 ("O4_T2", "P4-04", "T2", "A,B. The medial origin of the pectoralis major muscle is identified and will be incised to achieve lower pole expansion.", 450),
 ("O4_T3", "P4-04", "T3", "A. Patient in the upright seated position with tester gel implants placed. B-E. The no-touch technique incorporating the Keller funnel is used for placement of the implants.", 450),
 ("O6_1", "P4-06", "1", "Regnault classification of breast ptosis. Grade 1: nipple-areolar complex at the level of the inframammary fold. Grade 2: nipple-areolar complex below the level of the inframammary fold. Grade 3: nipple-areolar complex at the lowest portion of the breast.", 300),
 ("O6_2", "P4-06", "2", "A,B. Preoperative photographs of an ideal patient for periareolar mastopexy with grade 1 ptosis and deflated breast parenchyma. C,D. Preoperative photographs of a patient with grade 2 breast ptosis with planned vertical mastopexy and augmentation mammaplasty. E,F. Preoperative photos of a patient before undergoing revision mastopexy for treatment of pseudoptosis. G,H. Preoperative photos of patient with grade 2 ptosis and asymmetry after mild weight loss.", 400),
 ("O6_T1", "P4-06", "T1", "A. Markings begin by identifying the midline, inframammary fold, and breast meridian for each breast. The estimated degree of nipple elevation is marked at the 12 o'clock position, addressing any asymmetry in nipple height that may be present. Finally, the outer diameter of the new nipple areolar border is drawn, with the skin to be de-epithelialized shaded in red. B. Three rules to aid preoperative planning of periareolar mastopexies. (Adapted from Spear SL, Kassan M, Little JW. Guidelines in concentric mastopexy. Plast Reconstr Surg. 1990;85(6):961-966.)", 450),
 ("O6_T2", "P4-06", "T2", "Preoperative marking photographs of a vertical mastopexy in a patient with grade 2 ptosis. A. The markings begin with midline, breast meridian, and inframammary folds.", 450),
 ("O6_T3", "P4-06", "T3", "A. Intraoperative photograph following nipple incision guided by 42-mm cookie cutter. Incision around nipple with 42-mm cookie cutter and incision around the planned periareolar de-epithelized portion. B. Intraoperative photograph after de-epithelialization. The remainder of the skin within vertical mastopexy incision may be excised just below level of the dermis. C. Medial and lateral parenchymal pillars are created to allow for autoaugmentation of the breast. D. Demonstration of a periareolar wagon wheel Gore-Tex suture technique to prevent widening of the nipple-areolar complex.", 450),
 ("O6_T4", "P4-06", "T4", "A. Intraoperative view of medial and lateral pillars being sutured together with absorbable monofilament suture. B. Intraoperative view demonstrating medial and lateral pillars sutured together. C. The pillars are supported with an inferior sling of acellular dermal matrix to prevent the recurrence of pseudoptosis or “bottoming out.”", 500),
 ("O6_T5", "P4-06", "T5", "Preoperative markings for Wise pattern mastopexy begin by marking the midline, breast meridian, upper border of the breast, and inframammary folds in black marker. The inframammary fold is then transposed anteriorly onto the breast skin to estimate nipple placement. This is represented by the lower horizontal dotted black line. The keyhole breast template is used to mark new nipple diameter and vertical incision, also in black marker. The red marker represents the dermoglandular pedicle, which will be de-epithelialized to maintain nipple blood supply.", 400),
 ("O6_T6", "P4-06", "T6", "A. The nipple incision is carried out after measurement with a 38- to 45-mm cookie cutter. In contrast to a breast reduction, all the skin within the Wise pattern is de-epithelialized. B. The breast are retracted superiorly with skin hooks to allow de-epithelialization of the inferior Wise pattern skin. C. After the lower pole skin has been removed, incisions are carried through the breast tissue to chest wall. This develops lateral and medial pillars. (The later pillar is shown here in the retractor.) D. The medial and lateral pillars are displayed here. E. The medial and lateral pillars are tucked under the dermoglandular pedicle supporting the nipple to provide autoaugmentation.", 500)]:
    _lab = f"Tech Fig {_f[1:]}" if _f.startswith("T") else f"Figure {_f}"
    _k(_key, "a", f"Operative Techniques {_lab}. {_html.escape(_cap, quote=False)}", f"OpTech_ch{_c}_fig{_f}.png", _w, [_OTG[_c]])
_t("O4TBL", "a", TT.OT41, "Operative Techniques Table 1. Calculations for Lowering the Inframammary Fold", [OT404])

# ---------------- new cards
def C(t, x="", m="", g="", j="", jt=None, a="", k=(), tags=()):
    d = dict(t=t, x=x, m=m, g=g, j=j, a=a, tags=list(tags), _k=list(k))
    if m: d.setdefault("xt", {})["m"] = TM36
    if j: d.setdefault("xt", {})["j"] = jt
    return d
NEW2 = [
# ---- anatomy and development
C("The breast derives from {{c1::ectoderm}}, and its lactiferous ducts are modified {{c2::sweat glands}}.",
  x="mammary ridge: 6th week, axilla to groin",
  j="Breast derives from ectoderm and develops during 4th week of gestation. Mammary (milk) ridge develops in the 6th week and extends from axilla to groin. Primary bud gives rise to secondary bud, which in turn gives rise to lactiferous ducts (modified sweat glands)." + J49, jt=TJ49,
  a="The breasts, or mammary glands, are modified sweat glands. They are ingrowths from the ectoderm that form the lactiferous ducts and alveoli." + I,
  k=["J49_1", "R9_1", "J50_1"], tags=[BR]),
C("{{c1::Polythelia}} is the most common congenital anomaly of the breast.",
  j="Polythelia is the most common congenital breast anomaly, occurring in 2% of the population" + J49, jt=TJ49,
  k=["J501", "J50_1", "R9_1"]),
C("In Tanner stage {{c1::IV}}, the areola and nipple form a secondary mound above the level of the breast.",
  j="Stage 4: Enlargement of areola and increased areolar pigmentation with secondary mound formed by nipple and areola above the level of breast" + J49, jt=TJ49,
  a="Stage IV: areola/nipple forms a secondary mound projecting above the underlying breast mound" + R9,
  k=["J49_2", "R9_7"], tags=[TR9]),
C("Sensation of the upper breast comes from the {{c1::supraclavicular}} nerves of the cervical plexus.", x="C3, C4",
  j="Supraclavicular nerves from lower fibers of the cervical plexus (C3, C4) provide innervation to upper and lateral portions of the breast" + J49, jt=TJ49,
  a="Superior pole: supraclavicular branches of the cervical plexus" + R9 + "<br>The supraclavicular innervates the skin of the upper breast." + I,
  k=["J49_4", "R9_6", "PE5"], tags=[TR9, BR]),
C("Würinger's horizontal septum arises from the pectoral fascia along the {{c1::fifth}} rib and carries the main nerve to the nipple.",
  x="lateral cutaneous branch of the fourth intercostal nerve",
  j="Horizontal septum originates from the pectoral fascia along the fifth rib; Würinger's septum. Main contributory nerve to the nipple (LCB of fourth intercostals) was always found within the septum" + J49, jt=TJ49,
  k=["J49_5", "J49_3", "PE5"]),
C("The medial nipple-areola complex is innervated mainly by the {{c1::anterior cutaneous}} branches of the third and fourth intercostal nerves.",
  j="Anterior cutaneous branch (ACB) had superficial course to supply medial aspect of NAC" + J49, jt=TJ49,
  a="The most common medial innervation of the nipple-areola complex is mainly 57% from the anterior cutaneous branches of the third and fourth intercostal nerves." + I,
  k=["J49_4", "PE5", "R9_6"], tags=[BR]),
C("Axillary node levels are defined by the {{c1::pectoralis minor}}: level I lateral, level II behind, and level III medial to it.",
  j="Most of the breast drains into axillary nodes, with three levels identified: Level I: Lateral to lateral border of pectoralis minor. Level II: Behind pectoralis minor and below axillary vein. Level III: Medial to medial border of pectoralis minor" + J49, jt=TJ49,
  k=["NT190", "R9_6", "NT194"]),
C("{{c1::Rotter}} nodes lie between the pectoralis major and minor.",
  j="Rotter's nodes are between pectoralis major and minor" + J49, jt=TJ49,
  k=["NT190", "R9_6"]),
C("The medial pectoral nerve passes through the {{c1::pectoralis minor}} to supply the lateral and inferior pectoralis major.", x="from the medial cord",
  a="Medial pectoral nerve: from medial cord of brachial plexus and innervates the lateral and inferior portion of pectoralis major (after passing up through pectoralis minor)" + R9,
  k=["NT194", "NT416", "J49_9"], tags=[TR9]),
C("Medial cleavage is determined by the medial origin of the {{c1::pectoralis major}} and the medial extent of the parenchyma.",
  x="difficult to create if absent in the native breast",
  j="Medial cleavage: Determined by medial origin of the pectoralis major and the medial most extent of the breast parenchyma" + J49, jt=TJ49,
  k=["J49_9", "J49_7"]),
C("Of the breast footprint borders, the {{c1::medial and inferior}} are relatively fixed, while the superior and lateral are mobile.",
  a="The medial and inferior borders are relatively fixed, while the superior and lateral borders are relatively mobile" + R9,
  k=["J49_8"], tags=[TR9]),
C("Postpartum breast deflation reflects a decrease in the number and size of differentiated {{c1::lobules}}.",
  a="Postpartum involutional changes can manifest clinically as breasts that appear deflated, commonly due to a loss of volume and skin that has been stretched. On a histologic level, these clinical manifestations occur due to a decrease in the number and area of differentiated lobules that were enlarged and specialized for milk production." + I,
  k=["J49_6"], tags=[BR]),
# ---- augmentation: implants
C("Silicone implants for cosmetic augmentation require an age of at least {{c1::22}} years, and saline implants at least {{c2::18}}.",
  m="Minimum age for silicone implants is 22." + M,
  j="Smooth silicone implants are currently approved in the United States for: Breast reconstruction. Breast augmentation in patients over 22 years of age" + J51, jt=TJ51,
  a="Must be at least 22 yo to have silicone prostheses. Must be at least 18 yo to have augmentation mammoplasty with saline implants (unless for reconstructive purposes)" + R11,
  k=["N2_1", "J51_1"], tags=[TR11, BR]),
C("{{c1::Second}}-generation silicone implants had a thin shell and less viscous gel, with a higher rupture rate.",
  j="Second: Thin shell and thin filler, less palpable, but higher rupture rate" + J51, jt=TJ51,
  a="Second generation (1973-1985): thinner shell, lower viscosity gel that resulted in softer and more natural-feeling prosthesis. Removed from market because of rates of rupture, bleed, and capsular contracture" + R11,
  k=["J511", "N2_1", "J51_1"], tags=[TR11]),
C("{{c1::Polyurethane}}-covered implants had contracture rates under 1% but were withdrawn over a carcinogenic breakdown product.",
  x="textured implants were developed to mimic polyurethane",
  j="Polyurethane (PU)-covered (no longer available in the US). Advantage: Dramatically low contracture rates (&lt;1% over 10 years). Disadvantage: Pulled from U.S. market because PU breaks down as a carcinogenic compound (although levels likely insignificant). Textured implants were developed to mimic the effect of PU on the capsule" + J51, jt=TJ51,
  k=["N2_15", "N2T2", "N2T1", "J51_3"]),
C("About {{c1::125 to 150 mL}} of implant volume increases breast size by one cup.", x="larger body frames need larger volumes",
  j="Surgeon's experience: 125-150 mL to increase by one cup size. Larger body frames may require larger implant volumes to increase cup size" + J51, jt=TJ51,
  k=["N1_11", "G1", "R11_1"]),
C("Underfilling a saline implant increases the risk of {{c1::rupture}}.", x="overfilling: less wrinkling, firmer implant",
  m="Overfilling not only leads to less wrinkling but also makes implant more firm. Underfilling leads to increased rupture." + M,
  k=["J51_1"]),
# ---- augmentation: incisions and pockets
C("Periareolar augmentation access is adequate when the areolar diameter exceeds {{c1::3.5 cm}}.",
  j="Periareolar: Well hidden at interface of NAC and skin. Good access if diameter of areola is &gt;3.5 cm" + J51, jt=TJ51,
  k=["J512", "G5"]),
C("Transumbilical breast augmentation can use only {{c1::saline}} implants.",
  j="Transumbilical: Difficult, blind dissection. Can only use saline implants" + J51, jt=TJ51,
  m="Transumbilical breast augmentation: Blind dissection with least control of implant position. Can only use saline implants" + M,
  k=["J512", "J51_1"]),
C("Animation deformity after subpectoral augmentation has a median incidence of {{c1::58%}}, reduced to about 30% with a dual plane.",
  j="Incidence of animation deformity varies with the median percentage of 58%. However, utilizing the dual-plane technique or the triple-plane technique can reduce the rates to 30 or 33%, respectively" + J51, jt=TJ51,
  k=["N3_18", "J51_1", "G3", "J51_2"]),
C("A lower pole pinch under {{c1::0.4 cm}} rules out a dual plane and requires a completely retromuscular pocket.",
  j="Contraindication: IMF pinch test &lt;0.4 cm: Requires complete retromuscular pocket placement" + J51, jt=TJ51,
  k=["N1_8", "J51_1", "J51_2", "G3"]),
C("Releasing the {{c1::sternal}} attachments of the pectoralis causes window-shading and decreases implant coverage.",
  j="TIP: Do not release the sternal attachments of the pectoralis because it will cause window-shading and decrease implant coverage." + J51, jt=TJ51,
  k=["G3", "N3_18", "J51_2", "NT194"]),
C("Subpectoral implant placement gives the best {{c1::mammographic}} visualization of breast tissue.",
  m="Subpectoral (complete submuscular): Best for mammographic visualization of breast tissue" + M,
  j="Subglandular disadvantages: Higher contracture rate. Implant edges may be palpable. Interference with mammography" + J51, jt=TJ51,
  k=["J51_1", "PE4b"]),
C("In the ideal breast, the nipple points {{c1::20 degrees}} superiorly from a horizontal plane.",
  j="Ideal breast: Mildly concave upper pole. Convex lower pole. Nipple points 20 degrees superiorly from a horizontal plane. 45:55 upper pole to lower pole ratio" + J51, jt=TJ51,
  k=["J49_7", "PE1"]),
C("Triple antibiotic pocket irrigation combines {{c1::bacitracin, gentamicin, and cefazolin}}.",
  x="[JANIS: FDA removed the povidone-iodine warning in 2017; REVIEW OF PRS: iodine contraindicated with saline implants]",
  j="Triple antibiotic solution (TAB): Mix 50,000 units bacitracin, 80 mg gentamicin, and 1 g cefazolin in 500 cc normal saline solution (soak pocket 5 minutes)" + J51, jt=TJ51,
  a="Triple-antibiotic solution for irrigation: 10% povidone iodine, gentamicin, and cefazolin (for silicone implants). Bacitracin, gentamicin, and cefazolin (for saline implants). Iodine contraindicated with saline implants" + R11,
  k=["J51_1"], tags=[TR11]),
# ---- augmentation: capsular contracture and implant problems
C("Most early capsular contractures occur within {{c1::2 years}} of augmentation.", x="late: systemic bacterial seeding or capsular maturation",
  j="Time course: Most early contractures occur within 2 years. Late occurrence may be secondary to systemic bacterial seeding or capsular maturation" + J51, jt=TJ51,
  k=["J51_3", "R111", "N7T1"]),
C("Capsular contracture rates are close to 30% with subglandular and {{c1::10%}} with subpectoral implants.",
  x="[MICHIGAN: close to 30% and 10%; JANIS (before 1992): 32% and 12%]",
  m="Rates close to 30% for subglandular and 10% for subpectoral" + M,
  j="Historical rates and risk factors before 1992 FDA ban. Pocket location: Subglandular: 32% contracture rate. Subpectoral: 12% contracture rate" + J51, jt=TJ51,
  k=["J51_1", "J51_3"]),
C("{{c1::Closed}} capsulotomy is not recommended because of implant rupture, bleeding, and high recurrence.", x="recurrence 31-80%",
  j="Closed capsulotomy: Manual external compression in an attempt to break capsule. Not recommended because of risk of implant rupture and bleeding. 31-80% recurrence" + J51, jt=TJ51,
  m="Closed capsular release is not recommended due to high recurrence and complication rates." + M,
  k=["R111", "N7T1", "J51_3", "N10_1"]),
C("After subpectoral augmentation, the posterior capsule is scored or curetted rather than excised because of the risk of {{c1::pneumothorax}}.",
  j="Disadvantages: Posteriorly: Risk of pneumothorax (in case of previous subpectoral implant). Subpectoral/dual plane: Anterior capsulectomy alone and posterior scoring or curettage; posterior capsule densely adherent to chest wall; risk of entering chest cavity" + J51, jt=TJ51,
  k=["N10_1", "N14_2", "J51_1"]),
C("Capsular calcification is related to implant age and is present in all implants older than {{c1::23}} years.",
  x="none under 10 years<br>removed by capsulectomy",
  j="Capsular calcifications: Related to implant age. 0% occurrence for implants &lt;10 years old. 100% occurrence for implants &gt;23 years old. Remove by capsulectomy" + J51, jt=TJ51,
  k=["J51_3", "N10_1"]),
C("Capsular contracture that recurs after multiple revisions can be treated with a {{c1::latissimus}} flap.",
  a="If contracture persists after multiple revisions (capsulectomies with implant replacement), next step is latissimus flap" + R11,
  k=["N7_1", "R111", "J51_3"], tags=[TR11]),
C("On ultrasound, free silicone from a ruptured implant gives a {{c1::snowstorm}} appearance.",
  m="\"Linguine sign\" on magnetic resonance imaging (MRI) and \"snowstorm\" appearance of free silicone in the breast tissue on ultrasound are indicative of implant rupture." + M,
  j="Ultrasound: Findings: Snowstorm, stepladder appearance. Moderate sensitivity, moderate specificity, moderate expense" + J51, jt=TJ51,
  k=["N13T1", "N13_3", "N13_8"]),
C("In a type {{c1::A}} double-bubble deformity the implant sits above the breast mound, and in type {{c2::B}} it falls below the native IMF.",
  j="Double-bubble deformity type A (waterfall deformity): Implant is Above breast mound. Double-bubble deformity type B: Implant is Below breast mound. With significant over-dissection of IMF, implant can slide caudal to the breast mound and create a second IMF below the native IMF and breast mound" + J51, jt=TJ51,
  a="Double bubble deformity: Type A: implant sits above the native breast parenchyma. Type B: implant has fallen below the IMF and sits below the native breast parenchyma" + R11,
  k=["N7_2", "N1_13", "J51_1"], tags=[TR11]),
C("Bottoming out after augmentation is a nipple-to-IMF distance greater than {{c1::half the base width}}.",
  x="causes: poor tissue, large implant, over-dissection of the IMF",
  j="Bottoming out: Increased N-IMF distance, greater than half of base width. Related to poor tissue characteristics, large implant size, and over-dissection of IMF" + J51, jt=TJ51,
  k=["N7_6", "G1", "R11_1"]),
C("A waterfall deformity over soft, well-positioned subpectoral implants is corrected with {{c1::mastopexy}}.",
  x="snoopy nose deformity<br>implant exchange alone does not correct it",
  m="Snoopy nose: Breast tissue hangs off inferior aspect of implant secondary to ptosis." + M,
  a="The described patient has a \"snoopy nose deformity\" or \"waterfall breast deformity,\" with the ptotic breast hanging off of the implant. Correction of this problem is best performed with an appropriately chosen form of mastopexy. Implant exchange alone would not correct the ptotic breast." + I,
  k=["N7_2", "J51_1", "G2"], tags=[BR]),
C("With appropriate imaging, breast implants {{c1::do not::do/do not}} increase breast cancer risk or delay its diagnosis.",
  x="Eklund displacement views",
  j="With appropriate imaging, no increased risk for cancer is found; diagnosis not delayed; no difference in survival or recurrence" + J51, jt=TJ51,
  a="Women with breast prostheses are not more likely to develop breast cancer. Women with breast prostheses who have developed breast cancer are not diagnosed at a more advanced stage and do not have a worse prognosis or survival when compared with women without prostheses." + I,
  k=["J51_1"], tags=[BR]),
C("Galactorrhea after augmentation is more common in {{c1::parous}} women, with no relation found to incision, pocket, or implant type.",
  a="Although no one knows exactly what leads to postoperative galactorrhea, it is observed to occur more often in parous women. No relationship has been identified between incision placement (peri-areolar, inframammary, transaxillary, or even peri-thelial) and postoperative galactorrhea. Similarly no relationship has been identified between device positioning (dual-plane, subglandular, and submuscular) and postoperative galactorrhea. Again, no relationship has been observed in implant type, saline versus silicone, and postoperative galactorrhea." + I,
  k=["J49_6"], tags=[BR]),
# ---- BIA-ALCL
C("The chronic inflammation thought to lead to BIA-ALCL is driven mainly by {{c1::T}} cells.",
  j="Etiology: Current studies suggest that chronic inflammation coupled with biofilms and bacterial growth chronically stimulate the immune system, specifically T-cells potentially leading to BIA-ALCL" + J51, jt=TJ51,
  a="Evidence suggests that chronic inflammation is the stimulus responsible for the development of breast implant–associated anaplastic large cell lymphoma (ALCL) and T-cells are the predominant cell type responding to this antigenic stimulus." + I,
  k=["N11_3", "N11_2"], tags=[BR]),
C("The risk of BIA-ALCL with textured implants is about 1 in {{c1::1,000 to 30,000}}, depending on the manufacturing technique.",
  j="The baseline risk of breast ALCL is 1:1,000 to 1:30,000 in patients with textured implants depending on manufacturing technique" + J51, jt=TJ51,
  k=["N2T2", "N11_9", "N2_15", "N11_2"]),
C("There is {{c1::no}} role for prophylactic removal of asymptomatic textured implants.",
  j="No current role for prophylactic breast implant removal (even if textured)" + J51, jt=TJ51,
  k=["N11_9", "N10_1"]),
# ---- mastopexy
C("The Benelli round-block mastopexy closes the periareolar incision with a {{c1::purse-string}} of permanent suture.",
  j="Benelli technique: Periareolar incision is closed in purse-string fashion with permanent sutures" + J52, jt=TJ52,
  m="Periareolar mastopexy (Benelli): Best for patients with grade I ptosis and good to fair skin quality. Periareolar incision with purse-string suture around NAC" + M,
  k=["J52_2", "PE2", "N5_11", "G5"]),
C("After a Benelli mastopexy, simultaneous augmentation is safe only in the {{c1::submuscular}} plane.", x="periareolar disruption of the parenchymal supply to the NAC",
  j="With the Benelli technique, augmentation is only safe in the submuscular plane due to disruption of the parenchymal contribution of blood supply to the NAC" + J52, jt=TJ52,
  k=["J52_2", "J51_1"]),
C("A {{c1::crescent}} mastopexy suits grade I ptosis when the NAC needs no more than 1 cm of elevation.",
  j="Crescent mastopexy: Ideal when repositioning of the nipple is the only goal. A crescent excision is performed in the direction of desired nipple movement" + J52, jt=TJ52,
  a="Type I can be treated with a crescent mastopexy, when the degree of nipple-areola complex elevation does not exceed 1 cm. Type I or II ptosis can be treated with a periareolar mastopexy, when the distance of nipple-areola complex elevation ranges from 1 to 2 cm." + I,
  k=["N5_3", "G5", "J52_1"], tags=[BR]),
C("The {{c1::Lassus}} vertical mastopexy resects inferior skin, fat, and gland en bloc without undermining.",
  j="Vertical mastopexy without undermining (Lassus): Inferior, ptotic skin, fat, and gland are resected en bloc, and the nipple is transposed superiorly without undermining. Medial and lateral breast pillars are closed" + J52, jt=TJ52,
  k=["J52_3", "J52_4"]),
C("The {{c1::Lejour}} vertical mastopexy adds liposuction and wide undermining to a superior pedicle.",
  j="Vertical mastopexy with undermining and liposuction (Lejour): Liposuction is performed in larger breasts to reduce parenchymal volume and mobilize superior dermal-parenchymal pedicle. Wide undermining is performed, and medial and lateral breast pillars are closed inferiorly" + J52, jt=TJ52,
  m="LeJour vertical reduction: Nipple pedicle: Superior. Liposuction is performed if desired." + M,
  k=["J52_4", "MI2", "PE3"]),
C("The {{c1::SPAIR}} mastopexy of Hammond carries the NAC on an inferior pedicle with a periareolar and vertical closure.",
  x="short scar periareolar inferior pedicle reduction<br>not typically used when augmentation is planned",
  j="Short-scar periareolar inferior-pedicle reduction (SPAIR) mammaplasty/mastopexy (Hammond): NAC is transposed to desired location based on an inferior pedicle. Inferior skin is tailor-tacked to create desired contour and closed in a vertical pattern. Technique not typically employed when augmentation is planned" + J52, jt=TJ52,
  k=["J52_4"]),
C("Because the Hall-Findlay vertical mastopexy can {{c1::raise::raise/lower}} the IMF, its incision should not extend below the native fold.",
  j="Medial pedicle vertical mammaplasty/mastopexy (Hall-Findlay): This technique can raise the IMF; therefore, incision should not extend below the native IMF" + J52, jt=TJ52,
  k=["J52_4", "G6"]),
C("The medial pedicle vertical mastopexy can be combined with {{c1::subglandular or submuscular}} augmentation because the medial perforators stay intact.",
  j="The technique can be combined with both subglandular and submuscular augmentation as the contribution from the medial perforators is left intact" + J52, jt=TJ52,
  k=["J52_4", "G6", "PE5"]),
C("To limit inferior skin redundancy, the vertical mastopexy closure is brought obliquely laterally into a {{c1::J}}.",
  x="avoids a medial horizontal scar",
  j="TIP: To limit redundancy in inferior pole skin, the vertical closure is brought obliquely laterally (creating a J shape). This eliminates excessive inferior skin redundancy and prevents a medial horizontal scar." + J52, jt=TJ52,
  g="If present, a small amount of vertical skin redundancy can be removed by extending the vertical incision into a \"J\" laterally or removing a small wedge of tissue, leaving a \"T\" at the bottom of the breast." + G,
  k=["G6", "PE3"]),
C("Of all mastopexy techniques, the {{c1::inverted-T}} carries the greatest scar burden.", x="T-junction skin necrosis<br>recurrent ptosis without parenchymal support",
  j="Inverted-T disadvantages: Scar burden, greatest of all mastopexy techniques. Recurrent ptosis probable if parenchymal support not used. Potential for skin necrosis at the T-junction, as seen in reduction mammoplasty" + J52, jt=TJ52,
  a="Wise-pattern mastopexy has largest scar burden of any mastopexy technique and can lead to \"bottoming out\" or recurrent ptosis of the gland when used with an inferior pedicle" + PE,
  k=["G7", "J52_5", "PE4", "N5_3", "N5T1"], tags=[TPE18]),
C("In an inverted-T mastopexy, large areolae need a wide vertical limb angle, which can cause lower pole {{c1::flattening or boxiness}}.",
  a="For a patient undergoing a full-scar, inverted T skin resection as part of mastopexy, large areolae may require that the vertical limbs diverge more widely than would otherwise be necessary to tighten excess skin. This can create lower pole deformities such as flattening or boxiness." + I + "<br>In Wise pattern, inverted T resection, large areola will require a wide vertical limb angle which can lead to lower pole deformities (e.g., flattening, boxiness)" + R11,
  k=["G7", "J52_5", "N5T1"], tags=[BR, TR11]),
C("Recurrent ptosis after mastopexy is thought to be decreased by inferior {{c1::parenchymal::dermal/parenchymal}} support.",
  j="Inferior parenchymal (not dermal) support is thought to decrease the likelihood of recurrent ptosis" + J52, jt=TJ52,
  k=["J52_3", "G6", "PE3"]),
C("Sagging after mastopexy mainly reflects an increase in the {{c1::nipple-to-IMF}} distance.", x="sternal notch-to-nipple distance changes very little",
  a="The nipple-to-inframammary crease dimension is most likely to increase over time. This leads to pseudoptosis (bottoming out) and the appearance of a sagging breast. The suprasternal notch-to-nipple distance changes very little postoperatively." + I,
  k=["N7_6", "G1", "R11_4"], tags=[BR]),
C("Among mastopexy techniques, {{c1::periareolar}} techniques have the highest revision rate and surgeon dissatisfaction.",
  j="Based on a survey of board-certified plastic surgeons, periareolar techniques had highest rate of surgeon dissatisfaction and the highest rate of revision" + J52, jt=TJ52,
  k=["G5", "J52_2"]),
C("No mastopexy or reduction technique significantly increases breast or {{c1::upper pole projection}}.",
  j="Swanson reviewed 82 publications on mastopexy and reduction. Breast projection and upper pole projection were not increased significantly by any of the mastopexy or reduction procedures" + J52, jt=TJ52,
  k=["J52_1", "R11_4"]),
C("Mastopexy is not performed in active {{c1::smokers}} because of wound-healing problems.",
  j="Wound healing problems: Mostly present in inverted-T procedures. More common among smokers: Mastopexy not performed on active smokers for this reason" + J52, jt=TJ52,
  k=["G7"]),
C("After explantation, mastopexy is delayed at least {{c1::3 months}} when the soft tissue over the implant is under 4 cm.",
  x="also delayed for severe ptosis, smokers, or over 4 cm of nipple elevation",
  j="Mastopexy should be staged at least 3 months after explantation in patients with sparse soft tissue coverage, severe ptosis, smokers, and in patients requiring &gt;4 cm of nipple elevation. Good candidates are nonsmokers with mild to moderate ptosis, and adequate soft tissue coverage (&gt;4 cm) over the implant" + J52, jt=TJ52,
  a="If the amount of native breast parenchyma overlying the implant is inadequate (&lt;4 cm), or there is severe ptosis requiring nipple elevation &gt;4 cm, mastopexy should be delayed for at least 3 months following explantation to reduce the risk of NAC compromise" + R11,
  k=["J521", "N14_3", "N14_4", "N14_2"], tags=[TR11]),
C("In massive weight loss, {{c1::dermal suspension}} autoaugmentation uses the lateral roll and anchors de-epithelialized flaps to rib periosteum.",
  j="Dermal suspension autoaugmentation-mastopexy: For patients with sufficient parenchymal volume, severe ptosis, and lateral skin fold. Mark the patient with a Wise pattern, encompassing the lateral roll of tissue. De-epithelialize the entire Wise-pattern area. Suspend the dermal edge of flaps to rib periosteum" + J52, jt=TJ52,
  k=["N6_3", "N6_2", "J52_9", "J52_8", "J52_7", "J52_6"]),
C("A tuberous breast with severe inferior pole skin deficiency needs {{c1::tissue expansion}}.",
  j="TIP: Tissue expansion is necessary if there is severe inferior pole skin deficiency." + J52, jt=TJ52,
  k=["J50_2", "J503", "N2_10", "R9_8"]),
C("In Meara type {{c1::III}} tuberous breast, the entire fold is elevated and the base severely constricted.",
  j="The Meara classification is the most popular (Table 50.3)" + J50, jt=TJ50,
  k=["J503", "J50_2", "R9_8"]),
# ---- augmentation-mastopexy
C("The reoperation rate after one-stage augmentation-mastopexy is about {{c1::8-20%}}.",
  x="two-stage: at least 100% by definition<br>[JANIS: 8-20%; PRS ESSENTIALS: revision about 10-30%]",
  j="The revision rate of a single-stage combined procedure is high (8-20%). However, reoperation rate of a two-stage procedure is at least 100%, since a second surgery is always required" + J53, jt=TJ53,
  a="Mastopexy-augmentation: Can be staged in two operations or perform simultaneously. Revision rates ~10-30% range" + PE,
  k=["J531", "J532", "J53_4", "G8"], tags=[TPE18]),
C("Augmentation-mastopexy is staged when the vertical excess exceeds {{c1::6 cm}}.",
  x="[GRABB: over 8 to 10 cm, possibly over 6 cm; JANIS: over 6 cm]",
  j="TIP: When the vertical excess is &gt;6 cm, perform the augmentation-mastopexy as a two-stage procedure." + J53, jt=TJ53,
  g="That said, there remain patients in whom a staged procedure may be more appropriate (Table 62.1)." + G,
  k=["J53_4", "J53_3", "GT621"]),
C("Augmentation alone is chosen when skin stretch is under {{c1::4 cm}} and nipple-to-IMF under {{c2::10 cm}}.",
  j="No mastopexy required if patient has, as per Lee et al, skin stretch &lt;4 cm and nipple-to-IMF (N-IMF) distance &lt;10 cm" + J53, jt=TJ53,
  k=["J53_4", "J53_3"]),
C("In a two-stage augmentation-mastopexy, the mastopexy comes first when the main goal is {{c1::ptosis correction}}.",
  x="implant first when the goal is projection or upper pole fullness",
  j="If primary goal is ptosis correction, perform mastopexy first, and stage augmentation. If primary goal is improved projection or upper pole fullness, place implant first, and stage the mastopexy" + J53, jt=TJ53,
  k=["J53_4"]),
C("In one-stage augmentation-mastopexy, the {{c1::implant}} is placed first and the skin resection is then tailor-tacked.",
  x="avoids being skin-short",
  j="Place implant first, then perform mastopexy. Determine whether augmentation provides adequate ptosis correction. Tailor-tacking helps to determine final skin excision and prevents over-resection of skin" + J53, jt=TJ53,
  a="Implant should be inserted first, before the mastopexy is performed" + R11,
  k=["N7_7", "J53_3", "N5_6", "G8"], tags=[TR11]),
C("Periareolar mastopexy with augmentation requires the nipple no more than {{c1::2 cm}} below the fold.",
  x="NAC at or above the breast border<br>no more than 3 to 4 cm of breast ptosis",
  j="Periareolar mastopexy with augmentation requires: Nipple no more than 2 cm below the fold. NAC at or above breast border, not pointing inferiorly. No more than 3-4 cm of associated breast ptosis" + J53, jt=TJ53,
  k=["G5", "J53_1"]),
C("Compared with mastopexy alone, one-stage augmentation-mastopexy improves {{c1::upper pole projection}}.",
  x="higher complication and revision rates",
  a="The advantage of the simultaneous insertion of implants is the improved superior pole projection that cannot be achieved by mastopexy alone." + I + "<br>Augmentation/mastopexy: Combination improves upper pole projection" + R11,
  k=["G8", "J53_4"], tags=[BR, TR11]),
C("A mastopexy with wide undermining of the skin flaps should {{c1::not::should/should not}} be combined with augmentation.",
  x="risk of flap necrosis<br>two-stage: 3 to 6 months apart",
  m="Any mastopexy that involves wide undermining of skin flaps should NOT be combined with augmentation due to the risk of flap necrosis. Two-stage procedure separates mastopexy and augmentation by 3 to 6 months to allow delay of skin flaps and preserve blood supply." + M,
  k=["N5_8", "G8", "J52_4"]),
]
# pass 3: Operative Techniques figures on this run's new cards (first matching pattern's keys are appended after the card's own)
_OTN = [(r"Periareolar augmentation access", ["O2_T2"]), (r"Releasing the \{\{c1::sternal", ["O4_T2", "O2_T7"]), (r"Medial cleavage is determined", ["O4_T2", "O2_4"]),
        (r"Triple antibiotic pocket irrigation", ["O2_T5"]), (r"Benelli round-block", ["O6_T1"]), (r"carries the greatest scar burden", ["O6_T5"]),
        (r"inferior \{\{c1::parenchymal", ["O6_T4"]), (r"Animation deformity after subpectoral", ["O2_3"]), (r"supraclavicular", ["O2_4"]),
        (r"medial pectoral nerve passes", ["O2_4"]), (r"waterfall deformity over soft", ["O2_15"]), (r"type \{\{c1::A\}\} double-bubble", ["O2_15"]),
        (r"Periareolar mastopexy with augmentation requires", ["O6_T1"]), (r"Subpectoral implant placement gives the best", ["O2_3"])]
for _c in NEW2:
    for _rx, _keys in _OTN:
        if _re.search(_rx, _c["t"]): _c["_k"] += [k for k in _keys if k not in _c["_k"]]; break
_USED2 = set()
for _c in NEW2:
    _USED2 |= set(_c["_k"])
    for _key in _c.pop("_k"):
        _col, _htm, _ident, _tg = K[_key]
        _c[_col] = (_c[_col] + "<br>" if _c.get(_col) else "") + _htm
        _c["tags"] = list(dict.fromkeys(_c["tags"] + _tg))
    for _kk in [k for k, v in list(_c.items()) if v == ""]: del _c[_kk]

# ---- the Oct 5 cards are rebuilt from the working copy (later runs may have added to them), so this rebuild changes only what this plan changes
_gmo = _json.load(open(os.path.expanduser("~/mnt/Anki/_ClaudeProject/chapters/plans/ch062_guids.json")))
_con = upd.ro(); _WC = {g: (f.split("\x1f"), t.split()) for g, f, t in _con.execute("select guid, flds, tags from notes where mid=?", (upd.MID,))}; _con.close()
for _c in NEW:
    _gg = _gmo.get(upd.norm(_c["t"]))
    if _gg in _WC:
        _F, _T = _WC[_gg]
        assert upd.norm(_F[0]) == upd.norm(_c["t"]), ("text differs in the working copy", _gg)
        for _kk, _ix in upd.FIDX.items():
            if _kk != "t": _c[_kk] = _F[_ix]
        _c["tags"] = list(dict.fromkeys(_c.get("tags", []) + _T))
NEW += NEW2
# additions to two Oct 5 cards (they are rebuilt from NEW, so they are changed here, not through UPD); guarded so a rebuild does not repeat them
_g2c = {_gmo.get(upd.norm(_c["t"])): _c for _c in NEW}
for _g, _col, _txt, _tg in [
    ("d1042z0tus", "a", "When a patient has a high and tight inframammary crease, this crease must be released to accommodate an implant and allow correction of the deformity. If this native crease does not fully expand, then a double bubble will occur. Over time, the lower pole skin stretches in response to the implant and this double bubble often improves spontaneously." + I, []),
    ("vVE0rFAbs8", "a", "Most common complication following periareolar mastopexy is areolar spreading" + R11, [TR11])]:
    _c = _g2c[_g]
    if upd.strip(_txt)[:60] not in upd.strip(_c.get(_col, "")): _c[_col] = (_c[_col] + "<br>" if _c.get(_col) else "") + _txt
    _c["tags"] = list(dict.fromkeys(_c.get("tags", []) + _tg))

# ---------------- updates to existing notes (additive)
def _add(guid, **kw):
    tg = kw.pop("tags_add", []); d = UPD.setdefault(guid, {}); a = d.setdefault("add", {})
    for k, v in kw.items(): a[k] = (a[k] + "<br>" if a.get(k) else "") + v
    if tg: d["tags_add"] = list(dict.fromkeys(d.get("tags_add", []) + tg))
# Grabb Table 62.1 retyped from p2182-2183: the earlier copy on two notes paraphrased four of the seven rows (resource field only)
_con = upd.ro(); _st62 = _json.load(open(os.path.expanduser("~/mnt/Anki/_ClaudeProject/work/state_ch062.json")))
for _g in ("wlJA4xSk0d", "TmEUqUbFQ0"):
    _f = (_st62[_g][0] if _g in _st62 else _con.execute("select flds from notes where guid=?", (_g,)).fetchone()[0]).split("\x1f")[upd.FIDX["g"]]
    _old = _re.search(r"<b>Table 62\.1\..*?</table>", _f).group(0)
    UPD.setdefault(_g, {}).setdefault("sub", {})["g"] = (_old, T621)
_con.close()

# ---- keep what later chapters added to the notes the Oct 5 plan updated (the build diffs against the Oct 4 pre-chapter state)
_st = _json.load(open(os.path.expanduser("~/mnt/Anki/_ClaudeProject/work/state_ch062_2026-10-05.json")))   # the 10 notes of the Oct 5 plan (state_ch062.json now holds all 83 of this run)
_con = upd.ro(); _cur = {g: (f, t) for g, f, t in _con.execute("select guid, flds, tags from notes where guid in (%s)" % ",".join("?" * len(_st)), list(_st))}; _con.close()
CARRIED = {}
for _g, (_f, _t) in _st.items():
    _F = _f.split("\x1f"); _d = UPD.setdefault(_g, {}); _a = _d.setdefault("add", {})
    for _k, _v in list(_a.items()):
        _ix = upd.FIDX[_k]
        if not (upd.strip(_v)[:60] in upd.strip(_F[_ix])): _F[_ix] = (_F[_ix] + "<br>" if _F[_ix].strip() else "") + _v
    _W = _cur[_g][0].split("\x1f")
    for _k, _ix in upd.FIDX.items():
        if _F[_ix] == _W[_ix]: continue
        assert _k not in "tx" and _W[_ix].startswith(_F[_ix]), (_g, _k)
        _extra = _W[_ix][len(_F[_ix]):]
        _extra = _extra[4:] if _extra.startswith("<br>") else _extra
        _a[_k] = (_a[_k] + "<br>" if _a.get(_k) else "") + _extra; CARRIED.setdefault(_g, []).append(_k)
    _tt = set(_t.split()) | set(_d.get("tags_add", []))
    _more = [x for x in _cur[_g][1].split() if x not in _tt]
    if _more: _d["tags_add"] = list(dict.fromkeys(_d.get("tags_add", []) + _more)); CARRIED.setdefault(_g, []).append("tags")

# ---- this run's additive updates (after the carry-over, so the carry-over compares only the Oct 5 additions)
_add("3UbTaAfPRU", a="The thoracoacromial artery and vein travel just deep to the pectoralis major muscle, supplying circulation to the overlying breast tissue and skin. Subglandular augmentation mammaplasty disrupts the connection between the thoracoacromial vessels and the overlying breast. The submuscular plane of dissection maintains the connection between the thoracoacromial vessel and overlying breast and skin, allowing better potential healing." + I, tags_add=[BR])
_add("UA5wwUaqwJ", j="Subpectoral disadvantage: Potential animation deformity during pectoralis contraction. Incidence of animation deformity varies with the median percentage of 58%" + J51, tags_add=[TJ51])
_add("LrHhpDnZjg", m="Baker classification: I: Normal, soft, no visible or palpable firmness. II: Palpable, minimal contracture with palpable but not visible firmness. III: Visible, moderate contracture with palpable and visible firmness. IV: Painful, severe contracture with palpable and visible firmness plus pain. Grade III and IV contractures can only be treated with open capsulotomy or capsulectomy." + M, tags_add=[TM36])

# ---------------- figures and tables on existing notes: topic groups (most relevant first) and the rules that map each chapter note to one
_MEAS = ["G1", "R11_1", "J49_7", "R11_2", "J53_3"]
_PTOS = ["G2", "J52_1", "J53_1", "R11_3", "R11_4"]
_POCK = ["J51_1", "PE4b", "G3", "J51_2", "NT416"]
_DUAL = ["G3", "J51_2", "J51_1", "PE4b"]
_CONT = ["J51_3", "R111"]
_PERI = ["G5", "J52_2", "PE2"]
_VERT = ["G6", "J52_4", "J52_3", "PE3"]
_WISE = ["G7", "J52_5", "PE4"]
_AUGM = ["G8", "J53_4", "J53_3", "J531", "J532", "GT621"]
_TUB = ["J50_2", "J503", "R9_8"]
_CONG = ["J50_1", "R9_1", "J501"]
_RULES = [
 (r"^Standard breast measurements", _MEAS + ["N1_7", "N1_3", "N1_5", "N3_4"]),
 (r"pinch", ["N1_8", "J51_1", "PE4b", "R11_1", "G1"]),
 (r"base width is measured|base diameter|High Five", ["G1", "N1_20", "N1_7", "R11_1", "J49_8"]),
 (r"complication of circumareolar", ["N5_12"] + _PERI),
 (r"Circumareolar|circumareolar", _PERI + ["N5_11"]),
 (r"\{\{c1::pseudoptosis\}\}", ["J53_2", "R11_4", "G2", "J52_1", "N5_2"]),
 (r"Regnault", _PTOS + ["N5_2"]),
 (r"high or low breasted", ["N1_6", "J49_8", "N1_10", "J49_7"]),
 (r"higher-profile implant", ["N2_4", "N2_5", "N2_12", "N1_2", "N1_1"]),
 (r"weigh \{\{c1::more", ["J51_1"]),
 (r"Motiva", ["N2T1", "N2T2", "N2_15"]),
 (r"smooth\}\} implants are now used", ["N2_15", "N2T1", "N2T2"]),
 (r"IMF\}\} is the preferred|incision length", ["N3_8", "N3_12", "N1_19", "J512"]),
 (r"anterior and posterior leaves", ["N1_14", "N1_16", "N1_15", "J49_3", "PE5"]),
 (r"IMF expansion test|Nipple-to-fold on stretch|optimal nipple-to-fold", ["N1_19", "N1_18", "N1T1", "N1T2", "N3_7", "N3_11", "G1", "R11_1", "J53_3"]),
 (r"Dual plane level|dual-plane\}\} technique", _DUAL + ["N3_18"]),
 (r"neosubpectoral", ["N7_3", "N7_2", "J51_1"]),
 (r"waterfall", ["N7_9", "N7_2", "J51_1", "G3"]),
 (r"double-bubble deformity relative", ["N1_13", "J51_1"]),
 (r"Baker", ["R111", "N7T1", "J51_3"]),
 (r"Contracture prevention", ["N7_1", "N3_16", "J51_3"]),
 (r"\{\{c1::Capsular contracture\}\} is the number-one|biofilm|Contracture prevention|antibiotics have|Staphylococcus epidermidis|benefit of textured", _CONT),
 (r"Capsular contracture risk in primary", ["J51_3", "J512"]),
 (r"inferior\}\} pedicle is avoided|sternal border", ["N5_1", "PE5", "J49_3"]),
 (r"musculocutaneous perforators", ["N5_1", "J51_1", "PE5"]),
 (r"shaped implants is", ["N1_12", "N2_3", "N2_2", "N2_6", "N2_4"]),
 (r"pocket|Animation deformity|lower\}\} capsular contracture rates than", _POCK),
 (r"skin excision pattern|Mastopexy alone", ["G2", "N5_3", "G5", "G6", "G7", "J52_1"]),
 (r"superior or superomedial\}\} pedicle suits", ["PE5", "G7", "G6"]),
 (r"Circumvertical|Hall-Findlay\}\} vertical", _VERT),
 (r"inverted-T\}\} Wise|\{\{c1::Wise\}\} pattern", _WISE + ["N5_3", "N5T1"]),
 (r"lower pole mastopexy", ["N5_3", "N7_6", "N5_12", "J52_5", "G7"]),
 (r"single-stage", _AUGM + ["N5_5", "N5_6", "N5_4", "N5_7", "N5_8", "N5_9"]),
 (r"\{\{c1::staged\}\} augmentation", _AUGM),
 (r"lower-profile\}\} implants|Loss of upper pole volume", ["G8"]),
 (r"Nipple sensation changes", ["J49_4", "PE5"]),
 (r"saline\}\} implant shell", ["N14_3", "J511"]),
 (r"1% per year", ["N2_1", "J511", "N13T2"]),
 (r"cohesive", ["N2_13", "N2_11", "N1_12", "J511"]),
 (r"ischemia of the NAC", ["N7_4", "PE5"]),
 (r"Stevens \(2014\)", ["J531", "G8"]),
 (r"transaxillary", ["J512", "NT416"]),
 (r"nipple set too high", ["G6", "G7"]),
 (r"high-riding nipple", ["PE1", "J49_7"]),
 (r"upper pole to lower pole ratio", ["J49_7", "N3_10"]),
 (r"massive weight loss", ["N6_1", "J52_6", "J52_7", "J52_8", "J52_9"]),
 (r"[Pp]olythelia|ectopic breast", _CONG),
 (r"\{\{c1::Amastia\}\}", ["J502", "N2_8", "N3_20", "J50_1"]),
 (r"Amazia", ["J502", "J50_1"]),
 (r"involution|Cooper ligaments", ["J49_6", "J49_3"]),
 (r"Anatomy predisposing to a double-bubble", ["N1_9", "N1_13", "J503"]),
 (r"Tuberous breast correction", ["J50_2", "N2_10", "J503", "R9_8"]),
 (r"(?i)tuberous", _TUB),
 (r"Anterior thoracic hypoplasia", ["NT194"]),
 (r"\{\{c1::hematoma\}\}", ["N7_5"]),
 (r"Infection after primary augmentation|Skin preparation with", ["N3_16"]),
 (r"FDA silicone implant surveillance", ["N13_9", "N13_1", "N13_2", "N13_13", "N13T1", "N13T2"]),
 (r"\{\{c1::Implant malposition\}\} is the second", ["N7_2", "N7_3", "N1_5"]),
 (r"All BIA-ALCL cases", ["N11_9", "N2T2", "N11_2"]),
 (r"A seroma \{\{c1::1 year\}\}", ["N11_5", "N11T1", "N13_4", "N11_1", "N11_6", "N11_4"]),
 (r"Delayed mastopexy complications", ["N7_8", "N7_6"]),
 (r"Fat grafting improves", ["N4_17"]),
 (r"double-bubble deformity is two parallel", ["N1_13", "N7_2"]),
 (r"mycobacterial", ["GEN_NTM"]),
 (r"Eklund", ["GEN_EKL", "N13T1"]),
 (r"silent rupture", ["N13_3", "N13_8", "N13T1", "N13T2"]),
 (r"linguine", ["N13_8", "N13T1"]),
 (r"CD30\}\}-positive", ["N11_1"]),
 (r"presentation of BIA-ALCL", ["N11_8", "N13_10", "N13_11"]),
 (r"first study for a suspected BIA-ALCL", ["N13_4", "N13_11", "N13_12"]),
 (r"Treatment of localized BIA-ALCL", ["N11_7", "N10_1", "N11_5", "N11T1", "N11_6", "N11_4"]),
 (r"late seromas around textured", ["N13_11", "N13_4", "N13_10", "N13_12"]),
 (r"rippling", ["N2_11"]),
 (r"most common complication of implant-based", ["N7_2"]),
 (r"connective tissue disease", ["N2_1"]),
 (r".", []),   # no rule figure: the insertion-sleeve card BGlagcoxTj gets the Operative Techniques Keller funnel and sleeve figures below
]
_con = upd.ro(); ASSIGN = {}
_N2G = {_gmo.get(upd.norm(_c["t"])) for _c in NEW2}   # this run's new cards (in the working copy after the first build): their figures come from their own lists
for _g, _f, _tg in upd.chapter_notes(_con, 62):
    if _g in _N2G: continue
    _stem = _re.sub(r"<[^>]+>", "", _f.split("\x1f")[0])
    for _rx, _keys in _RULES:
        if _re.search(_rx, _stem): ASSIGN[_g] = list(_keys); break
_con.close()
# notes of other chapters that the same figures show
for _g, _keys in [("RGMV2jSM3o", _CONG), ("BKQ24fRXwr", ["J49_2", "R9_7"]), ("1fxZYajVrK", ["J49_5", "J49_4", "PE5"]), ("L3~(:*uNk6", ["PE5", "J49_3"]),
                  ("umJDMy2BYJ", ["R9_10", "J49_9"]), ("Ko*ATA{k/?", ["J49_4", "PE5"]), ("Ovgq*L;gs}", ["J49_3", "R9_6"]), ("Mti-*IbXkt", ["J49_3", "R9_6"]),
                  ("St5ANZ7nLt", ["J49_7", "R11_2", "PE1"]), ("AVs?+ny5:}", ["J49_8"]), ("z&3H>>&)9V", ["J49_8"]), ("M[%AqSVe44", ["J49_8"]), ("O+I8#uC&M!", ["J49_8"]),
                  ("bqp8#kXIJR", ["NT194", "NT416"]), ("lRcoL4YiNX", ["J49_6", "J49_3", "N1_14"]),
                  ("I]@xUv&|1s", ["N10_2"]), ("qEbaMU)S(i", ["N10_1", "N14_2"]), ("pcFPsmif7q", ["N13_5"])]:
    ASSIGN.setdefault(_g, []); ASSIGN[_g] = list(dict.fromkeys(ASSIGN[_g] + _keys))
# pass 3: Operative Techniques figures and table on existing notes (after their earlier figures)
for _g, _keys in [("yy9AJfoNKx", ["O1_T1", "O1_T4", "O2_4"]), ("BGlagcoxTj", ["O3_T2", "O1_T4", "O4_T3", "O2_T5"]),
                  ("lhfmmC8sL2", ["O2_1", "O2_2", "O2_T3", "O2_T4", "O2_5"]), ("zJbFtQHUJC", ["O2_3"]), ("VWmsluumfl", ["O2_3", "O2_1"]), ("UA5wwUaqwJ", ["O2_3"]),
                  ("eYBMb2yQy9", ["O2_7", "O2_8"]), ("FsbZLLnK7g", ["O2_7"]), ("iWvfGFikdn", ["O2_7"]), ("yBejsJJFVK", ["O2_8"]), ("WjNXWnNJRI", ["O2_8"]),
                  ("KCeP77VMYa", ["O2_6", "O2_11", "O2_5"]), ("gyrtRete26", ["O2_11"]), ("nQJfm6cRYT", ["O4TBL", "O2_11"]), ("cpSw7Mx7pD", ["O4TBL"]),
                  ("EB7okcP8vd", ["O2_T1"]), ("cX8eg2RgWX", ["O2_T1"]), ("NLJtMnj2Eh", ["O2_T1"]),
                  ("dsrMN9dgI1", ["O3_3", "O2_T7", "O3_4"]), ("ACuX8z9Xvg", ["O3_3", "O2_T7"]), ("tn62Rz~^uE", ["O3_3", "O3_4"]), ("cv?~![MZaA", ["O3_3"]),
                  ("joO3br7jQa", ["O2_15"]), ("vgZr0OUQIG", ["O2_15"]), ("79Cp3ympQy", ["O2_15"]), ("d1042z0tus", ["O2_15"]),
                  ("UOd4Pa0vYr", ["O4_1"]), ("GNlQiJuIFE", ["O4_1", "O4_3", "O4TBL"]), ("TtxZvGBrPq", ["O2_T5", "O4_T1", "O3_T2"]),
                  ("ZUVDGyzZBO", ["O6_1"]), ("eCGwragPxs", ["O6_1"]), ("e//4HzwTVz", ["O6_1"]), ("JJLeqRWvUn", ["O6_1"]), ("X4Em01yhZU", ["O6_2"]),
                  ("mMX9CSgG6j", ["O6_T1", "O6_2"]), ("vVE0rFAbs8", ["O6_T1"]), ("0FsZag3KBQ", ["O6_T1"]), ("K1Ew0eM0eM", ["O6_T2", "O6_T3"]),
                  ("lvdPAaDRw5", ["O6_T4", "O6_T3"]), ("iswj4AAJF3", ["O6_T5", "O6_T6"]), ("GSidIO81RE", ["O6_T5", "O6_T6"]),
                  ("3UbTaAfPRU", ["O2_4"]), ("e0twaGSuOe", ["O2_4"]), ("A9koH00pbZ", ["O2_9"])]:
    ASSIGN.setdefault(_g, []); ASSIGN[_g] = list(dict.fromkeys(ASSIGN[_g] + _keys))
_used = set(k for v in ASSIGN.values() for k in v) | _USED2
_unused = [k for k in K if k not in _used]
assert not _unused, ("K entries placed on no card", _unused)
figrun.apply(62, NEW, UPD, K, ASSIGN)

FIGSCOPE = ["grabb 62", "janis 49", "janis 51", "janis 52", "janis 53", "michigan 36", "review_prs 11", "prs_essentials 18", "netter 194", "netter 416",
            "neligan V5-1", "neligan V5-2", "neligan V5-3", "neligan V5-5", "neligan V5-6", "neligan V5-7", "neligan V5-10", "neligan V5-11", "neligan V5-12", "neligan V5-13", "neligan V5-14",
            "optech P4-01", "optech P4-02", "optech P4-03", "optech P4-04", "optech P4-06"]
TBLSCOPE = list(FIGSCOPE)
_RES = "before and after result photographs; a result only, no sign, marking or step a card tests"
FIGSKIP = {
 "neligan5_5:V5-1:1.4": "before and after photographs of expander-based reconstruction after mastectomy; a result only",
 "neligan5_5:V5-1:1.17": "the authors' preoperative planning sheet; a chart form, no sign, marking or step a card tests",
 "neligan5_5:V5-2:2.14": "photograph of a lightweight implant cut in half; a product photograph",
 "neligan5_5:V5-3:3.1": "sample preoperative planning document; a form",
 "neligan5_5:V5-3:3.2": "one surgeon's patient-satisfaction chart; single-surgeon observations, no threshold or classification",
 "neligan5_5:V5-3:3.3": "photograph of a consultation; no finding",
 "neligan5_5:V5-3:3.5": "body-configuration documentation sketches; a form",
 "neligan5_5:V5-3:3.6": "one author's personal implant-selection protocol (ABC); not a standard classification or threshold",
 "neligan5_5:V5-3:3.15": "operating-room draping photograph; equipment and set-up",
 "neligan5_5:V5-3:3.17": "photograph of local anesthetic infiltration; no step a card tests",
 "neligan5_5:V5-3:3.19": "one author's antibiotic mixture (cefuroxime and gentamicin); not the triple antibiotic or povidone-iodine regimens the cards test",
 "neligan5_5:V5-13:13.6": "photograph of a portable ultrasound machine; equipment",
 "neligan5_5:V5-13:13.7": "sample informed consent document; a form",
}
for _fid in ["neligan5_5:V5-2:2.7", "neligan5_5:V5-2:2.9", "neligan5_5:V5-3:3.9", "neligan5_5:V5-3:3.13", "neligan5_5:V5-3:3.14", "neligan5_5:V5-3:3.21",
             "neligan5_5:V5-3:3.22", "neligan5_5:V5-3:3.23", "neligan5_5:V5-5:5.10", "neligan5_5:V5-6:6.4", "neligan5_5:V5-14:14.5", "neligan5_5:V5-14:14.6"]:
    FIGSKIP[_fid] = _RES
for _fid, _why in [
 ("P4-01:1", "preoperative photographs of one thin-tissue patient; no sign or finding a card tests"),
 ("P4-01:2", "one patient's frontal markings for a lowered fold; no marking rule a card tests"),
 ("P4-01:3", "endoscopic instrument tray; equipment"), ("P4-01:4", "operating-room set-up of the endoscopic tower; equipment and positioning"),
 ("P4-01:T2", "endoscope and camera orientation; equipment"),
 ("P4-01:T3", "endoscopic and external views of the transaxillary pectoralis release and fold lowering; no labeled structure or step a card tests"),
 ("P4-01:T5", "layered closure and fold taping on day 1; no step a card tests"), ("P4-01:5", _RES), ("P4-01:6", _RES), ("P4-01:7", _RES),
 ("P4-02:10", "one patient's chest wall prominence photograph; the chest wall shapes are shown by Fig 9, which is placed"),
 ("P4-02:12", "supine arm positioning; positioning"), ("P4-02:13", "syringe and spinal needle for local infiltration; no step a card tests"),
 ("P4-02:T6", "upright symmetry check and fold-stabilizing closure; no step a card tests"), ("P4-02:14", _RES),
 ("P4-03:1", "three-dimensional imaging output of one patient; device output, no threshold a card tests"),
 ("P4-03:2", "photograph of marking in the preoperative area; no marking rule a card tests"),
 ("P4-03:T1", "lighted retractor between the pectoral muscles; an intraoperative view with no labeled structure"), ("P4-03:5", _RES),
 ("P4-04:2", "three-dimensional imaging and simulation of one patient; device output"),
 ("P4-04:T4", "layered closure and taping; no step a card tests"), ("P4-04:4", _RES), ("P4-04:5", _RES), ("P4-06:3", _RES)]:
    FIGSKIP["optech3:" + _fid] = _why
FIGUSED = {"grabb9:62:62.4": "62.4.png"}
TBLSKIP = {
 "optech3:P4-02:tbl1": "one author's local anesthetic mixture for the breast block (lidocaine, bupivacaine, epinephrine, saline); no card tests an infiltration recipe",
 "janis3:51:tbl51.3": "manufacturer-by-manufacturer core-study rates (Allergan, Mentor, IDEAL, Sientra) for capsular contracture, reoperation, removal and rupture; product-specific series data, no threshold or classification a card tests",
}
NOTES += [
 "2026-10-22 update run, pass 1 (Grabb, Janis 49/51/52/53, Michigan 36, Review of PRS 11, PRS Essentials 18, Netter 194 and 416). Review of PRS ch 9 and Janis ch 50 moved to Grabb 73's scope (Kim); their anatomy and congenital figures and tables were placed on this chapter's cards.",
 "Grabb Table 62.1 was retyped from the page on wlJA4xSk0d and TmEUqUbFQ0: the earlier copy paraphrased four of its seven rows (resource field only, Text and Extra unchanged).",
 "PRS Essentials ch18 states BIA-ALCL cytology as CD30+ and ALK+; Grabb, Janis and the in-service give ALK negative. Not carded; existing card BS/2QpCRwE (ALK negative) left as it is.",
 "Pass 2 (same build): Neligan V5 ch 1, 2, 3, 5, 6, 7, 10 to 14. Neligan Fig 13.5 (ultrasound-guided TAP block) was placed on the TAP block card pcFPsmif7q of chapter 75; Fig 4.17 (fat grafting, chapter 49 scope, already in the collection) on mQJDTkRMYZ.",
 "The figure index places Neligan V5 Fig 11.7 on p235 with a text line as caption; the figure is on p238 (survival curves by treatment) and was cropped from there.",
 "Generated diagrams (Generated.Figure::Breast): Gen_ch062_ntm_implant_infection.png on the two nontuberculous mycobacterial cards, Gen_ch062_eklund_view.png on the Eklund card. No textbook shows either; web figures cannot be downloaded from either shell.",
 "Discrepancy seen in a table, not changed: Neligan V5 Table 1.1 and 1.2 give nipple-to-new-IMF distances by base diameter (8.0 to 10 cm textured, 7 to 9 cm smooth) that differ from Grabb's 7, 8 and 9 cm at 11, 12 and 13 cm (card nQJfm6cRYT).",
 "Breast blood supply, the 4th intercostal NAC innervation, the footprint borders and the ideal nipple landmarks were already carded on other chapters' notes; this run placed the Janis 49, Review of PRS 9 and PRS Essentials figures on those notes instead of adding cards.",
 "Not carded: Janis 51 history (Czerny, Cronin and Gerow, FDA dates), contraindication lists, menstrual-cycle and pregnancy physiology, Montgomery glands, Kajava and Trier class-by-class cards, Rubin and Toy massive-weight-loss grades, Swanson nipple over-elevation figures, malpractice, PIP and seat belt items.",
 "Pass 3 (same build): Operative Techniques P4-01, P4-02, P4-03, P4-04 and P4-06 (Volume II, Part 4 by the book's contents; P4-05 gender-affirming mastectomy is outside this scope). The figure index runs two pages high for these chapters; crops were taken from the real pages (work/optech_crops062.py). P4-02 Fig 4 joins panels A and B (p3155) to C (p3156).",
 "Operative Techniques P4-04 Table 1 prints 10.0 cm as the fifth implant width; both columns step by 0.5 cm, so 13.0 cm is implied. Typed as printed with a VERIFY line under the table.",
 "Operative Techniques tags: this run uses Volume.II::Part.04, as in the book's contents (Volume II opens with Part 4). Earlier runs tagged Part 5 and Part 6 chapters Volume.III; not changed here.",
 "Neligan V5 Fig 13.11 was re-cut to x1 316 (right-column text bled into the first crop).",
 "Discrepancies recorded on cards: contracture rate by pocket (Michigan vs Janis pre-1992), povidone-iodine irrigation (Janis vs Review of PRS), staging threshold for vertical excess (Grabb vs Janis), one-stage revision rate (Janis vs PRS Essentials).",
]
