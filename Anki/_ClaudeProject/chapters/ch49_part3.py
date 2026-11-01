# -*- coding: utf-8 -*-
"""Part 3 - recipient site prep, engraftment physiology, placement, planes, regenerative, ASC biology."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ch49_build_common import *  # noqa

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "ch49_Fat_Grafting_WIP.txt")

R = []
GJM = (G49, J107, M9)

# ---------------------------------------------------------------- recipient prep
R.append(row(
    "Recipient site preparation aims to increase {{c1::oxygen tension}}, nutrition, and {{c2::vascularity}}, which theoretically improves graft survival.",
    grabb="Certain measures should be taken to increase oxygen tension, nutrition, and/or vascularity at the recipient site, which theoretically should improve graft survival. [Grabb Ch. 49]",
    tags=(G49, J107)))

R.append(row(
    "Recipient site preparation techniques include {{c1::hyperbaric oxygen}}, external or internal {{c1::volume pre-expansion}}, {{c1::pretunneling and scar release}}, and microneedling.",
    grabb="Such techniques include hyperbaric oxygen, external or internal volume pre-expansion, pretunneling and scar release, or various forms of controlled injury, eg, microneedling. [Grabb Ch. 49]",
    tags=(G49, J107)))

R.append(row(
    "Fibrotic tissue bands at the recipient site are {{c1::broken up}} before grafting to allow more uniform graft placement and improve {{c2::tissue expansion}}.",
    grabb="Often the areas of fat grafting have previously developed fibrotic tissue bands, which is broken up for more uniform graft placement and improve tissue expansion. [Grabb Ch. 49]",
    tags=(G49, J107)))

R.append(row(
    "The {{c1::BRAVA}} technique of preoperative external volume expansion, developed by {{c2::Khouri}}, requires wearing a bra-like device a few hours a day for {{c3::2 to 4 weeks}}.",
    grabb="In a technique developed by Khouri et al particularly for large-volume fat grafting to the breast, preoperative external volume expansion, also known as the BRAVA technique, requires the patient to wear a bra-like device a few hours a day for 2 to 4 weeks prior to the grafting procedure. [Grabb Ch. 49]",
    mich="Breast augmentation: three weeks of expansion via Brava System. [Michigan Ch. 9]",
    addl="Landmark: Khouri RK, Eisenmann-Klein M, Cardoso E, et al. Brava and autologous fat transfer is a safe and effective breast augmentation alternative: results of a 6-year, 81-patient, prospective multicenter study. Plast Reconstr Surg. 2012;129(5):1173-1187. (PMID 22261565)",
    tags=(G49, J107, M9, LM, J51)))

R.append(row(
    "External volume pre-expansion increases mechanical {{c1::compliance}} and tissue capacity while inducing {{c2::ischemia-induced angiogenesis}} in the recipient bed.",
    grabb="The goal of the device is to create increased mechanical compliance and tissue capacity for fat placement, while inducing an ischemia-induced angiogenesis for a more favorable recipient bed. [Grabb Ch. 49]",
    tags=(G49, J107, J51)))

R.append(row(
    "Limitations of the BRAVA technique include lack of consensus on {{c1::pre-expansion protocols}} and lack of {{c2::FDA approval}} for the available devices.",
    grabb="Several limitations currently exist, including lack of consensus on pre-expansion protocols and lack of FDA approval for the devices available. [Grabb Ch. 49]",
    addl="Landmark: Khouri RK, Rigotti G, Khouri RK Jr, et al. Tissue-engineered breast reconstruction with Brava-assisted fat grafting: a 7-year, 488-patient, multicenter experience. Plast Reconstr Surg. 2015;135(3):643-658. (PMID 25719686)",
    tags=(G49, LM, J51)))

R.append(row(
    "Survival of large-volume fat grafts is {{c1::higher}} when combined with {{c2::external tissue expansion}}.",
    janis="Survival of large-volume fat grafts is higher when combined with external tissue expansion. [Janis Ch. 107]",
    tags=(G49, J107, J51)))

# ---------------------------------------------------------------- engraftment
R.append(row(
    "Engraftment of grafted fat follows the theory of {{c1::spherical graft replacement}}, originally described by {{c2::Eto}}.",
    grabb="The mechanism for engraftment of fat tissue into the recipient site is based on the theory of spherical graft replacement originally described by Eto et al. [Grabb Ch. 49]<br>" + TBL_ZONES,
    addl="Landmark: Eto H, Kato H, Suga H, et al. The fate of adipocytes after nonvascularized fat grafting: evidence of early death and replacement of adipocytes. Plast Reconstr Surg. 2012;129(5):1081-1092. (PMID 22261562)",
    tags=(G49, LM)))

R.append(row(
    "Within the initial {{c1::3-month}} period after grafting, adipocytes within a fat particle experience {{c2::three}} distinct microenvironmental zones.",
    grabb="Within the initial 3-month period after grafting, transplanted adipocytes within a fat particle experience different microenvironments, defined as three distinct zones. [Grabb Ch. 49]<br>" + TBL_ZONES,
    tags=(G49, J107, M9)))

R.append(row(
    "In the outer {{c1::surviving}} zone of a fat graft, adipocytes are in direct contact with recipient tissue and both adipocytes and {{c2::ASCs survive}}.",
    grabb="The outer surviving zone consists of adipocytes in direct contact with surrounding recipient tissue. In this zone, both adipocytes and ASCs survive. [Grabb Ch. 49]<br>" + TBL_ZONES,
    mich="Surviving zone: both adipocytes and ASCs survive. [Michigan Ch. 9]",
    janis="Histologic zones of grafted fat: peripheral zone, viable adipocytes. [Janis Ch. 107]",
    tags=GJM))

R.append(row(
    "In the middle {{c1::regenerating}} zone of a fat graft, grafted adipocytes {{c2::die}} while ASCs survive, are activated, and differentiate into mature adipocytes.",
    extra="Fibrosis or oil cyst formation may or may not occur, depending on recipient site conditions.<br>[JANIS: labels the corresponding intermediate zone by its inflammatory cell infiltrate; GRABB/Eto label it by ASC-driven regeneration]",
    grabb="In the middle regenerating zone, grafted adipocytes die while ASCs survive. These ASCs are activated and differentiate into mature adipocytes to replace the dead cells, with or without fibrosis or oil cyst formation depending on the recipient site conditions. [Grabb Ch. 49]<br>" + TBL_ZONES,
    janis="Histologic zones of grafted fat: intermediate zone, inflammatory cells. [Janis Ch. 107]",
    mich="Regenerating zone. [Michigan Ch. 9]",
    tags=GJM))

R.append(row(
    "In the {{c1::central necrotic}} zone of a fat graft, relative {{c2::ischemia}} causes both adipocytes and ASCs to die without regeneration.",
    grabb="The central necrotic zone is farthest from the recipient tissue, and the relative ischemia causes both adipocytes and ASCs to die without regeneration. [Grabb Ch. 49]<br>" + TBL_ZONES,
    janis="Histologic zones of grafted fat: central zone, necrosis. [Janis Ch. 107]",
    tags=GJM))

R.append(row(
    "Mathematical modeling by {{c1::Khouri}} supports graft parcels {{c2::1 to 2 mm}} in thickness for the greatest chance of survival.",
    extra="This thickness maintains the surviving and regenerating zones while minimizing the necrotic zone.<br>[GRABB: 1-2 mm thickness; JANIS: ideal aliquot 3 mm in diameter]",
    grabb="With additional mathematical modeling studies by Khouri, it is recommended that graft sizes of 1 to 2 mm in thickness offer the greatest chance of survival, maintaining the surviving and regenerating zones while minimizing the necrotic zone. [Grabb Ch. 49]",
    janis="Ideal fat graft aliquot is 3 mm in diameter. [Janis Ch. 107]",
    addl="Landmark: Khouri RK Jr, Khouri RE, Lujan-Hernandez JR, et al. Diffusion and perfusion: the keys to fat grafting. Plast Reconstr Surg Glob Open. 2014;2(9):e220. (PMID 25426403)",
    tags=(G49, J107, LM)))

R.append(row(
    "Cannula size selection and injection speed must keep the fat graft parcel size below {{c1::2 mm}}.",
    grabb="Selection of an appropriate cannula size and maintaining proper injection speed are necessary measures to ensure graft parcel size remains below 2 mm. [Grabb Ch. 49]",
    tags=(G49, J107)))

R.append(row(
    "Grafted fat relies initially on {{c1::plasmatic imbibition}} from surrounding tissue before {{c2::neovascularization}} takes place.",
    janis="Grafted fat relies initially on plasmatic imbibition from surrounding tissue before neovascularization takes place. [Janis Ch. 107]",
    tags=(G49, J107)))

R.append(row(
    "The maximum viable percentage of a fat graft at {{c1::1.5 mm}} from the vascularized margin is {{c2::40%}}.",
    janis="Maximum viable percentage of graft at 1.5 mm from vascularized margin is 40%. [Janis Ch. 107]",
    addl="Landmark: Carpaneda CA, Ribeiro MT. Percentage of graft viability versus injected volume in adipose autotransplants. Aesthetic Plast Surg. 1994;18(1):17-19. (PMID 8122571)",
    tags=(G49, J107, LM)))

R.append(row(
    "If fat graft aliquots are too large, {{c1::central necrosis}} will occur.",
    janis="If graft aliquots are too large, central necrosis will occur. [Janis Ch. 107]",
    tags=(G49, J107)))

R.append(row(
    "Methods to improve fat graft survival include {{c1::diffuse infiltration}} with multiple passes and a {{c2::large surface area}} of graft-tissue contact.",
    mich="Possible methods to improve survival: greater exposure of each adipocyte to vasculature; diffuse infiltration with multiple passes; small amount of placement per pass; large surface area of contact between fat and surrounding tissue; pure fat. [Michigan Ch. 9]",
    tags=(G49, M9)))

R.append(row(
    "When the recipient site feels like a {{c1::large open space}} with each pass, it is probably best to {{c2::stop}} grafting.",
    mich="PEARL: Once recipient site for fat grafting feels like a large open space, probably it is best to stop grafting. [Michigan Ch. 9]",
    tags=(G49, M9)))

# ---------------------------------------------------------------- placement
R.append(row(
    "Key considerations for fat placement are avoiding excessive {{c1::shear}}, minimizing recipient site {{c2::injury}}, and delivering the ideal graft size for survival.",
    grabb="Key considerations for placement of fat in the recipient site include avoiding excessive shear, minimizing risk of recipient site injury, and delivering the ideal graft size for survival. [Grabb Ch. 49]",
    tags=(G49, J107)))

R.append(row(
    "The Coleman injection technique uses a Luer lock syringe attached to a {{c1::17-gauge}} {{c2::blunt}} cannula.",
    grabb="The Coleman technique uses a Luer lock syringe attached to a 17-gauge blunt cannula. [Grabb Ch. 49]",
    janis="Cannula selection: 7- or 9-cm injection cannula, 17-gauge lumen, 1- or 3-cc Luer-Lok syringe. [Janis Ch. 107]<br>" + FIG1075,
    mich="Blunt tip allows less traumatic introduction (Coleman: 17G cannula with a 1-mL syringe, injecting tiny amounts with each pass). [Michigan Ch. 9]",
    tags=GJM))

R.append(row(
    "The Coleman style {{c1::I}} cannula is capped on the tip with a lip extending {{c2::180 degrees}} over the distal aperture.",
    janis="The Coleman style I cannula is completely capped on the tip and has a lip that extends 180 degrees over the distal aperture. [Janis Ch. 107]<br>" + FIG1075,
    tags=(G49, J107)))

R.append(row(
    "The Coleman style {{c1::II}} cannula has a lip extending {{c2::130 to 150 degrees}} over the distal aperture.",
    janis="The Coleman style II cannula is similar, with a lip that extends 130 to 150 degrees over the distal aperture. [Janis Ch. 107]<br>" + FIG1075,
    tags=(G49, J107)))

R.append(row(
    "The Coleman style {{c1::III}} cannula is {{c2::flat}} on the end to allow dissection through scars or fibrous tissue.",
    janis="The Coleman style III cannula is flat on the end to allow dissection of tissues in specific situations, for example, when pushing through scars or fibrous tissue. [Janis Ch. 107]<br>" + FIG1075,
    tags=(G49, J107)))

R.append(row(
    'A sharp {{c1::"pickle fork"}} injection cannula tip is used to break up {{c2::fibrous}} tissue.',
    janis='Tip types: blunt; sharp: "pickle fork," used to break up fibrous tissue. [Janis Ch. 107]',
    mich="Can use pickle fork to folds. [Michigan Ch. 9]",
    tags=(G49, J107, M9)))

R.append(row(
    "A slow injection speed during fat placement has been proven to reduce {{c1::shear}} and {{c2::cellular damage}}.",
    grabb="Regardless, a slow injection speed has been proven to reduce shear and cellular damage. [Grabb Ch. 49]",
    extra="[In-service] A slower rate of reinjection, producing lower shear stress, increased fat graft survival in a mouse model.",
    tags=(G49, J107, BR)))

R.append(row(
    "Fat should be delivered in small aliquots using a {{c1::fanning and cross-hatching}} method, creating {{c2::ribbons}} of graft equally distributed in the recipient bed.",
    grabb="When performing fat placement, fat should be delivered in small aliquots using a fanning and cross-hatching method, with multiple passes creating ribbons of graft equally distributed within the recipient bed. [Grabb Ch. 49]",
    janis="Place fat in cross-hatched pattern using long radial passes from multiple directions. [Janis Ch. 107]",
    tags=GJM))

R.append(row(
    "Some authors inject approximately {{c1::0.05 mL}} of fat per pass, corresponding to {{c2::20 to 40}} passes per 1-mL syringe.",
    grabb="Some authors advocate for injecting approximately 0.05 mL of fat per pass, corresponding to 20 to 40 passes per 1 mL syringe, while others prefer a maximum of 0.1 mL per pass. [Grabb Ch. 49]",
    janis="Deposit in 0.1-cc aliquots to maximize surface area of contact with surrounding tissue. [Janis Ch. 107]",
    tags=GJM))

R.append(row(
    "Fat is deposited in small aliquots to maximize the {{c1::surface area of contact}} between the graft and the surrounding tissue.",
    janis="Deposit in 0.1-cc aliquots to maximize surface area of contact with surrounding tissue. [Janis Ch. 107]",
    mich="With fat grafting, very small volumes are injected with each pass to promote maximal contact between graft and surrounding bed. [Michigan Ch. 9]",
    tags=(G49, J107, M9, BR)))

R.append(row(
    "In large-volume fat grafting, a {{c1::larger}} cannula with more fat per pass is used, with a deliberate {{c2::lower speed}} of infiltration to reduce fat necrosis.",
    grabb="In cases of large-volume fat grafting, the high-frequency low-volume per pass method would lead to unreasonably long operative times - therefore, use of a larger cannula with more fat injection per pass is performed. In such cases, a deliberate, lower speed of infiltration reduces fat necrosis or oil cyst formation. [Grabb Ch. 49]",
    tags=(G49, J107)))

R.append(row(
    "To minimize intravascular injection, fat infiltration should be performed only on {{c1::withdrawal}} of the cannula, with the cannula kept in {{c2::constant motion}}.",
    grabb="To further minimize the risk of donor site injury, eg, intravascular injection, infiltration should only be performed on withdrawal of the cannula, with the cannula kept in constant motion. [Grabb Ch. 49]",
    janis="Advance cannula and inject on withdrawal. [Janis Ch. 107]",
    tags=GJM + (BR,)))

R.append(row(
    "A {{c1::blunt, smaller}} injection cannula reduces the risk of intravascular injection and of trauma-induced {{c2::bleeding}}.",
    extra="Trauma-induced bleeding at the recipient site can lead to hematoma.",
    grabb="A blunt, smaller-sized cannula reduces the risk of intravascular injection as well as trauma-induced bleeding, which has the possibility of leading to hematoma. [Grabb Ch. 49]",
    tags=(G49, J107)))

R.append(row(
    "A {{c1::larger}} injection cannula reduces {{c2::shear stress}} on the graft but creates larger tunnels, giving less-precise placement and parcels over 2 mm.",
    grabb="A larger cannula reduces shear stress on the graft upon infiltration, yet it creates larger tunnels leading to both less-precise placement and graft parcels larger than 2 mm. [Grabb Ch. 49]",
    tags=(G49, J107)))

R.append(row(
    "Each fat injection pass should create a {{c1::new tunnel}}, building multiple levels in a {{c2::three-dimensional}} manner.",
    mich="Each injection should be a new tunnel creating multiple levels in a three-dimensional manner. If clump injected, flatten with digital manipulation. [Michigan Ch. 9]",
    janis="Use digital manipulation to flatten clumps and minor irregularities. [Janis Ch. 107]",
    tags=(G49, J107, M9)))

R.append(row(
    "{{c1::Expansion-vibration lipofilling}}, described by {{c2::Del Vecchio and Wall}}, uses a 4-mm exploded-tip cannula on a power-assisted machine.",
    extra="It releases fibrotic bands while injecting fat, giving more even distribution than syringe injection, and in large-volume cases decreases contour irregularity.",
    grabb="A newer technique advocated by Del Vecchio and Wall, deemed expansion-vibration lipofilling, uses a 4-mm exploded-tip cannula connected to a power-assisted machine to provide release of any fibrotic bands while injecting fat. [Grabb Ch. 49]",
    addl="Landmark: Del Vecchio D, Wall S Jr. Expansion vibration lipofilling: a new technique in large-volume fat transplantation. Plast Reconstr Surg. 2018;141(5):639e-649e. (PMID 29465484)",
    tags=(G49, LM)))

R.append(row(
    "Larger cannulas with aggressive {{c1::exploded}} tips create a larger subcutaneous space, and the resulting {{c2::lower interstitial pressure}} favors graft survival.",
    grabb="Surgeons performing large-volume fat grafting advocate for larger cannulas with more aggressive tips (eg, exploded tip) to create a larger subcutaneous space. The resultant lower interstitial pressure provides a more hospitable environment for graft survival. [Grabb Ch. 49]",
    tags=(G49,)))

R.append(row(
    "Regional large-volume fat grafting of up to {{c1::4 to 6 L}} can be performed safely, but more commonly performed volumes are {{c2::200 to 300 cc}} per site.",
    janis="Up to 4 to 6 L of regional fat grafting can be performed safely, but more commonly performed volumes include 200 to 300 cc per site. [Janis Ch. 107]",
    tags=(G49, J107)))

R.append(row(
    "For large-volume fat injection, {{c1::10- and 60-cc}} syringes are used, and liposuction circuits can be {{c2::reversed}} to inject through the harvest cannula.",
    extra="Reversing the circuit allows a closed system, which improves adipocyte viability.",
    janis="10- and 60-cc syringes are used for large-volume injections to increase efficiency. Liposuction circuits can be reversed for injection through the harvest cannula, allowing use of a closed system to improve adipocyte viability. [Janis Ch. 107]",
    tags=(G49, J107)))

R.append(row(
    "Volumetric studies using Vectra imaging show {{c1::better}} long-term fat retention when a {{c2::larger}} volume of fat is injected.",
    janis="Volumetric studies using Vectra imaging have shown better long-term fat retention when a larger volume of fat is injected. [Janis Ch. 107]",
    tags=(G49, J107, J57)))

# ---------------------------------------------------------------- planes
R.append(row(
    "In gluteal fat grafting the {{c1::subcutaneous}} space is recommended, and advisory boards strongly condemn {{c2::intramuscular}} injection.",
    grabb="In certain cases, ie, gluteal fat grafting, the subcutaneous space is recommended to reduce the risk of intravascular injection, with advisory boards strongly condemning intramuscular injection. [Grabb Ch. 49]",
    janis=TBL_GLUTEAL + "<br>[Janis Ch. 107]",
    tags=(G49, J107, BR)))

R.append(row(
    "Studies have {{c1::not}} shown consistent results for increased volume retention with intramuscular, subcutaneous, or submuscular fat injection.",
    grabb="Studies have not shown consistent results for increased volume retention with intramuscular, subcutaneous, or submuscular injection. [Grabb Ch. 49]",
    extra="Submuscular injection has been described for the deltoid, calf, and breast augmentation.",
    tags=(G49,)))

R.append(row(
    "In facial fat grafting, placement in the {{c1::subdermal}} plane affects fine {{c2::rhytides}}, with small aliquots needed to avoid contour irregularity.",
    grabb="With regards to facial fat grafting, fat placement in the subdermal plane affects fine rhytides, with care taken to ensure small aliquots to reduce risk of contour irregularity. [Grabb Ch. 49]",
    mich="Usually placed just under the dermis. [Michigan Ch. 9]",
    tags=(G49, M9)))

R.append(row(
    "Fat placed in the facial {{c1::subcutaneous}} plane restores volume and rejuvenates the face.",
    grabb="Fat placed in the subcutaneous plane restores volume and rejuvenates the face. [Grabb Ch. 49]",
    tags=(G49,)))

R.append(row(
    "Injecting fat in the facial {{c1::supraperiosteal}} plane tends to the soft tissue {{c2::draping}} over the facial skeleton.",
    grabb="Injecting fat in the supraperiosteal plane tends to the soft tissue draping over the facial skeleton. [Grabb Ch. 49]",
    mich="Augmentation over mandible and malar region just over periosteum. [Michigan Ch. 9]",
    tags=(G49, M9)))

R.append(row(
    "In the {{c1::lift-and-fill}} facelift described by {{c2::Rohrich}}, fat is injected at different depths based on the specific facial fat compartment.",
    grabb="The lift-and-fill facelift, as described by Rohrich et al, highlights the injection of fat at different depths based on the specific compartment. [Grabb Ch. 49]",
    addl="Landmark: Rohrich RJ, Ghavami A, Constantine FC, Unger J, Mojallal A. Lift-and-fill face lift: integrating the fat compartments. Plast Reconstr Surg. 2014;133(6):756e-767e. (PMID 24569422)",
    tags=(G49, LM, BR)))

R.append(row(
    "In the lift-and-fill facelift, the {{c1::deep malar}} and {{c1::deep nasolabial}} compartments improve the facial foundation that ages most rapidly.",
    grabb="The deep malar and deep nasolabial compartments improve the facial foundation that accelerates more rapidly with aging, while the high and middle superficial malar compartments are grafted for further contour. [Grabb Ch. 49]",
    tags=(G49, BR)))

R.append(row(
    "In the lift-and-fill facelift, the {{c1::high and middle superficial malar}} compartments are grafted for further {{c2::contour}}.",
    grabb="The high and middle superficial malar compartments are grafted for further contour. [Grabb Ch. 49]",
    tags=(G49, BR)))

R.append(row(
    "For facial volume correction, fat is injected through {{c1::16-gauge}} stab incisions at each side of the {{c2::oral commissure}} into the upper lip and perinasal area.",
    mich="Injection of 16G needle stab incisions on each side of oral commissure and placement into upper lip, perinasal area. Submalar area with 18G blunt with 0.05 cc per pass. [Michigan Ch. 9]",
    tags=(G49, M9)))

R.append(row(
    "For periorbital rejuvenation, fat is injected along the {{c1::inferior orbital rim}} in a plane close to the {{c2::bone}}.",
    mich="Periorbital rejuvenation: inject along inferior orbital rim in plane close to the bone. [Michigan Ch. 9]",
    tags=(G49, M9)))

R.append(row(
    "For temporal rejuvenation, fat is placed subcutaneously in the plane {{c1::above}} the {{c2::temporalis fascia}}.",
    mich="Temporal rejuvenation: fat placed subcutaneously in plane above the temporalis fascia. [Michigan Ch. 9]",
    tags=(G49, M9)))

R.append(row(
    "In primary breast augmentation with fat, injection is into three planes: {{c1::subcutaneous, prepectoral, and intramuscular}}, avoiding the breast {{c2::parenchyma}}.",
    janis="Fat is injected into three planes: subcutaneous, prepectoral, and intramuscular. Avoid injection into breast parenchyma. [Janis Ch. 107]",
    mich="Fat injected subcutaneously and not directly into the breast tissue. [Michigan Ch. 9]",
    tags=(G49, J107, M9, J51)))

R.append(row(
    "Fat grafting for primary breast augmentation will not provide the same {{c1::upper pole fullness}} that an {{c2::implant}} provides.",
    extra="Fat grafting does improve upper pole fullness and cleavage relative to no treatment; the point here is that it does not match implant shaping, and larger volumes may need multiple stages.",
    janis="Important to counsel patients that fat graft will not provide the same aesthetic shaping (i.e. upper pole fullness) to the breast that an implant provides. Can require multiple stages if larger volumes are desired. [Janis Ch. 107]",
    tags=(G49, J107, J51)))

R.append(row(
    "{{c1::Composite}} breast augmentation combines an implant with fat to correct asymmetry, increase implant {{c2::soft-tissue coverage}}, or correct contour irregularities.",
    janis="Composite augmentation (implant + fat) can correct asymmetry, increase soft-tissue coverage of implants, or correct contour irregularities. Narrow the intermammary distance with subcutaneous fat grafting. [Janis Ch. 107]",
    tags=(G49, J107, J51)))

R.append(row(
    "In revision breast surgery, {{c1::lower pole}} fat grafting can correct a {{c2::double-bubble}} deformity.",
    janis="Lower pole fat grafting can correct a double-bubble deformity. [Janis Ch. 107]",
    tags=(G49, J107, J51, J58)))

R.append(row(
    "{{c1::SIEF}} (simultaneous implant exchange with fat) removes the breast implant and replaces its volume with {{c2::fat grafting}}.",
    extra="Phase 1: fat is injected into the subcutaneous space with implants still in place.<br>Phase 2: supplemental fat is injected after the implants are removed.<br>Removing the implant plus external tissue expansion allows a larger recipient-site capacity.",
    janis="SIEF - Simultaneous implant exchange with fat: breast implant is removed, and volume is replaced with fat grafting with maintenance of the volume. [Janis Ch. 107]",
    tags=(G49, J107, J51, J58)))

R.append(row(
    "{{c1::Percutaneous aponeurotomy and lipofilling}} uses {{c2::18-gauge}} needle nicks (4-5 per square centimeter) to release scar in a scaffold manner before lipoaspirate infill.",
    extra='The nicks are termed "Rigottomies" after Gino Rigotti.<br>Open, broad fasciotomies are avoided because large cavities collect fat that fails to revascularize.<br>Indications: subdermal scar release, congenital constriction band, radiation scarring, Dupuytren contracture.',
    janis='Percutaneous "Rigottomies" (named after Gino Rigotti, who incepted this technique; 4-5 nicks/cm2) with 18-gauge needle releases the scar in a scaffold manner and the 3D matrix interstices are filled with lipoaspirate in microliter aliquots. [Janis Ch. 107]',
    addl="Landmark: Hovius SER, Kan HJ, Smit X, et al. Extensive percutaneous aponeurotomy and lipografting: a new treatment for Dupuytren disease. Plast Reconstr Surg. 2011;128(1):221-228. (PMID 21701337)",
    tags=(G49, J107, J97, LM)))

emit(R, OUT)
