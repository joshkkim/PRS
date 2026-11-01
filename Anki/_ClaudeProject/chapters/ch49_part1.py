# -*- coding: utf-8 -*-
"""Part 1 — history, definitions, key points, indications, adipose biology."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ch49_build_common import *  # noqa

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "ch49_Fat_Grafting_WIP.txt")

R = []
GJ = (G49, J107, M9)
GJM = (G49, J107, M9)

# ---------------------------------------------------------------- definitions
R.append(row(
    "Fat grafting is the free {{c1::nonvascularized}} transfer of adipose tissue, used to correct soft-tissue {{c2::contour}} deformities.",
    janis="Fat grafting is the free nonvascularized transfer of adipose tissue. Used to correct soft-tissue contour deformities. [Janis Ch. 107]",
    tags=GJM))

R.append(row(
    "The main drawback of fat grafting is {{c1::unpredictable}} long-term results from graft {{c2::volume loss}} over time.",
    extra="Successful long-term volume maintenance is the goal of every step of the technique.",
    janis="The main drawback is unpredictable long-term results from graft volume loss over time. [Janis Ch. 107]",
    tags=GJM))

R.append(row(
    "Peer's {{c1::cell survival}} theory holds that the number of {{c2::viable adipocytes}} at transplantation correlates with ultimate fat graft survival volume.",
    extra="The competing model is the replacement theory, in which host cells replace grafted cells.",
    janis="Peer's cell survival theory: the number of viable adipocytes at the time of transplantation correlates with ultimate fat graft survival volume. [Janis Ch. 107]",
    addl="Landmark: Peer LA. Cell survival theory versus replacement theory. Plast Reconstr Surg. 1955;16(3):161-168.",
    tags=(G49, J107, LM)))

R.append(row(
    "Fat grafting transfers three components: {{c1::adipocytes}}, {{c1::preadipocytes}}, and the surrounding {{c1::stroma}}.",
    janis="Fat grafting transfers adipocytes, preadipocytes, and surrounding stroma. [Janis Ch. 107]",
    tags=GJM))

R.append(row(
    "Preadipocytes are adipogenic precursor cells that tolerate {{c1::ischemia}} better than mature adipocytes and can {{c2::differentiate}} into adipocytes after grafting.",
    janis="Preadipocytes: adipogenic precursor cells (stem cells); tolerate ischemia better than mature adipocytes; have the potential to differentiate into adipocytes and proliferate after grafting. [Janis Ch. 107]",
    tags=GJM))

# ---------------------------------------------------------------- key points
R.append(row(
    "The benefits of autologous fat grafting are {{c1::mechanical}} (structure, cushion, volume) and {{c2::regenerative}} (multipotent adipose-derived stem cells).",
    grabb="The benefits of autologous fat grafting include its mechanical properties, which provide structure, cushion, and volume enhancement, as well as its regenerative properties due to the presence of multipotent adipose-derived stem cells. [Grabb Ch. 49]",
    tags=GJM))

R.append(row(
    "There is {{c1::no consensus}} as to the optimal technique of autologous fat grafting, including harvest, preparation, and infiltration.",
    grabb="There is no consensus as to the optimal technique of autologous fat grafting, including harvest, preparation, and infiltration of fat. [Grabb Ch. 49]",
    tags=GJM))

R.append(row(
    "The most common recipient site complication after fat grafting is {{c1::fat necrosis}}, leading to firmness, {{c2::oil cysts}}, and calcifications.",
    grabb="The most common recipient site complication after fat grafting is fat necrosis, leading to firmness, oil cysts, and calcifications. [Grabb Ch. 49]<br>" + TBL_492,
    tags=GJM))

R.append(row(
    "Fat grafting is biocompatible and lacks {{c1::immunogenicity}}, which makes it the preferred method for many reconstructive and cosmetic challenges.",
    grabb="The technique provides inherent biocompatible properties and lacks immunogenicity. [Grabb Ch. 49]",
    janis="Advantages: safe, biocompatible, nonimmunogenic, avoids synthetic fillers, abundant, natural appearance, inexpensive, soft-tissue contouring at the donor site, low donor site morbidity. [Janis Ch. 107]",
    tags=GJM))

# ---------------------------------------------------------------- history
R.append(row(
    "The first recorded attempt at fat grafting was in 1889, when {{c1::Meulen}} grafted {{c2::omental}} fat to treat a diaphragmatic hernia.",
    grabb="Its first recorded attempt dates back to 1889 in which Meulen et al grafted omental fat to treat a diaphragmatic hernia. [Grabb Ch. 49]",
    tags=(G49, J107)))

R.append(row(
    "In 1893, {{c1::Neuber}} harvested forearm adipose tissue to improve a facial scar caused by osteomyelitis, the first fat grafting for {{c2::aesthetic}} purposes.",
    grabb="In 1893, Neuber et al harvested adipose tissue from the forearm to improve the contour of a facial scar caused by osteomyelitis, demonstrating the first attempt at fat grafting for aesthetic purposes. [Grabb Ch. 49]",
    tags=(G49, J107)))

R.append(row(
    "In 1895, {{c1::Czerny}} transferred a large {{c2::gluteal lipoma}} to the breast.",
    grabb="Two years later, Czerny transferred a large gluteal lipoma to the breast. [Grabb Ch. 49]",
    extra="Grabb dates this two years after Neuber's 1893 report.",
    tags=(G49, J107)))

R.append(row(
    "In the early 20th century, {{c1::Brunning}} first used a needle and syringe to transplant fat into the subcutaneous space.",
    grabb="In the early 20th century, Brunning et al were the first to demonstrate the use of a needle and syringe to transplant fat into the subcutaneous space. [Grabb Ch. 49]",
    tags=(G49, J107)))

R.append(row(
    "{{c1::Miller}} introduced the use of a {{c2::metal cannula}} for fat transfer in a report of 36 patients undergoing facial fat transfer for cicatricial correction.",
    grabb="Miller et al later introduced the use of a metal cannula in a report of 36 patients undergoing fat transfer to the face for cicatricial correction. [Grabb Ch. 49]",
    tags=(G49, J107)))

R.append(row(
    "{{c1::Hollander}} documented the first known use of fat in surgical enhancement in 1912, treating {{c2::lipoatrophy}} of the face.",
    mich="Eugene Hollander documented the first known use of fat in surgical enhancement in 1912 when he used this technique in patients presenting with lipoatrophy of the face. [Michigan Ch. 9]",
    extra="[GRABB: dates the first recorded fat graft to Meulen 1889 (omental fat, diaphragmatic hernia); MICHIGAN: credits Hollander 1912 with the first surgical enhancement use - the two claims describe different endpoints, not a contradiction]",
    tags=(G49, M9)))

R.append(row(
    "Modern liposuction using metal cannulas was developed in 1975 by {{c1::Fischer and Fischer}}.",
    grabb="Major refinements did not occur again until 1975, with the development of the modern technique of liposuction using metal cannulas by Fischer and Fischer. [Grabb Ch. 49]",
    tags=(G49, G75)))

R.append(row(
    "{{c1::Illouz}} popularized liposuction in 1977 with better suction equipment for use with Fischer cannulas.",
    grabb="Illouz et al further popularized this technique in 1977 with better suction equipment for use with Fischer cannulas. [Grabb Ch. 49]",
    tags=(G49, G75)))

R.append(row(
    "In 1990, {{c1::Coleman}} proposed a method of harvesting fat that minimized adipocyte trauma, termed {{c2::structural fat grafting}}.",
    grabb="Liposuction only truly emerged in 1990, when pioneering plastic surgeon Sydney Coleman and colleagues proposed a new method of harvesting fat tissue that minimized adipocyte trauma, termed \"structural fat grafting.\" [Grabb Ch. 49]",
    tags=(G49, J107, LM)))

R.append(row(
    "In 1993, {{c1::Klein}} described preparing the harvest site with a {{c2::tumescent}} solution to maximize harvest while providing hemostasis and local anesthesia.",
    grabb="This was supplemented in 1993 by Dr. Klein's technique of preparing the harvest site with a tumescent solution to maximize harvesting while providing adequate hemostasis and local anesthesia. [Grabb Ch. 49]",
    tags=(G49, G75)))

R.append(row(
    "A report of poor outcomes after autologous lipoaspirate transplantation in the {{c1::1980s}} delayed acceptance of fat grafting.",
    mich="Report of fat grafting that quoted poor outcomes in patients who had received autologous lipoaspirate transplants in the 1980s delayed acceptance of this technique. [Michigan Ch. 9]",
    tags=(G49, M9)))

# ---------------------------------------------------------------- indications
R.append(row(
    "Restorative indications for fat grafting include volume restoration to the {{c1::face, breasts, and hands}} and correction of {{c2::postliposuction}} deformities.",
    grabb="Table 49.1 lists broad restorative and regenerative indications for autologous fat grafting. [Grabb Ch. 49]<br>" + TBL_491,
    tags=GJM))

R.append(row(
    "Regenerative indications for fat grafting include remodeling {{c1::scar tissue, fibrosis, burns}}, and difficult wounds, and treatment of {{c2::neuropathic pain}}.",
    grabb="Table 49.1 lists broad restorative and regenerative indications for autologous fat grafting. [Grabb Ch. 49]<br>" + TBL_491,
    tags=(G49, J107, M9, G19)))

R.append(row(
    "Fat grafting is a regenerative option for reducing localized symptoms of autoimmune disease such as {{c1::Raynaud phenomenon}} and {{c1::scleroderma}}.",
    grabb="Regenerative indications include reduction of localized symptoms in autoimmune disease, eg, Raynaud phenomenon, scleroderma. [Grabb Ch. 49]<br>" + TBL_491,
    tags=(G49, J107)))

R.append(row(
    "Fat grafting corrects congenital deformities such as {{c1::Treacher Collins}} syndrome and treats lipoatrophy such as that of {{c2::HIV-AIDS}}.",
    grabb="Restorative indications include correction of congenital deformities, eg, Treacher Collins syndrome, and treatment of lipoatrophy, eg, HIV-AIDS. [Grabb Ch. 49]<br>" + TBL_491,
    tags=(G49, J107)))

R.append(row(
    "Patients are appropriate candidates for fat grafting if they have adequate {{c1::donor site adiposity}}, which varies with the procedure and recipient site.",
    grabb="Patients are considered appropriate candidates for fat grafting if they have adequate donor site adiposity, which varies depending on the procedure and recipient site needs. [Grabb Ch. 49]",
    tags=GJM))

R.append(row(
    "In facial fat grafting, {{c1::even the thinnest}} patients should have sufficient donor volume, whereas breast, hand, or body grafting {{c2::limits}} the achievable correction.",
    grabb="In smaller areas, such as the face, less fat is necessary, and even the thinnest of patients should have sufficient volume for treatment. However, fat grafting to the breast, hands, or body requires more volume and limits the correction that should be obtained. [Grabb Ch. 49]",
    tags=(G49, J107)))

R.append(row(
    "Encouraging preoperative {{c1::weight gain}} before fat grafting is useful only if the patient intends to {{c2::maintain}} that weight.",
    grabb="Surgeons should consider encouraging patients to gain weight prior to a fat grafting procedure; however, this is only useful if the patient intends to maintain this weight. [Grabb Ch. 49]",
    janis="Graft volume fluctuates with weight change. [Janis Ch. 107]",
    tags=GJM))

R.append(row(
    "Patients must understand that fat graft take is always {{c1::less than 100%}}, regardless of how properly the technique is performed.",
    grabb="Patients should understand that, while proper techniques are employed to ensure the highest possible volume retention, there will inevitably be less than 100% fat graft take. [Grabb Ch. 49]",
    janis="Patient expectations: patient must be informed of the tenuous nature of fat grafting and the possible need for multiple procedures for desired cosmetic result. [Janis Ch. 107]",
    tags=GJM))

R.append(row(
    "Gluteal fat grafting carries the {{c1::highest}} risk of mortality of any aesthetic procedure, reported as high as {{c2::1:3,000}}.",
    janis="CAUTION: Gluteal fat grafting is associated with the highest risk of mortality of any aesthetic procedure (reported as high as 1:3,000). [Janis Ch. 107]",
    tags=(G49, J107, BR)))

R.append(row(
    "Extrinsic factors that impair fat graft viability include {{c1::smoking}}, poor nutritional status, sympathomimetic drugs, {{c2::obesity}}, diabetes, and COPD.",
    extra="COPD: chronic obstructive pulmonary disease.",
    janis="Extrinsic factors can affect graft viability: smoking, nutritional status, sympathomimetic drugs, obesity, diabetes, chronic obstructive pulmonary disease. [Janis Ch. 107]",
    tags=(G49, J107)))

R.append(row(
    "Fat grafting indications in the hand include {{c1::dorsal hand rejuvenation}} and adjunctive treatment at {{c2::Dupuytren}} contracture release.",
    janis="Hand rejuvenation indications: dorsal hand rejuvenation; Dupuytren's contracture release. [Janis Ch. 107]",
    addl="Landmark: Coleman SR. Hand rejuvenation with structural fat grafting. Plast Reconstr Surg. 2002;110(7):1731-1744. (PMID 12447057)",
    tags=(G49, J107, J97)))

R.append(row(
    "Breast indications for fat grafting include contour irregularity after reconstruction, {{c1::tuberous breast}} deformity, and damaged skin after {{c2::radiotherapy}}.",
    janis="Breast indications: contour irregularity after reconstruction or augmentation, primary breast augmentation, composite breast augmentation, primary breast reconstruction, micromastia, tuberous breast or other congenital breast deformity, deformity following partial mastectomy, damaged skin resulting from radiotherapy, nipple reconstruction. [Janis Ch. 107]",
    grabb=FIG491 + "<br>[Grabb Ch. 49]",
    tags=(G49, J107, G71, J51, J57, J58)))

R.append(row(
    "In irradiated breast skin, fat grafting decreases {{c1::collagen deposition}}, attenuates the thickened {{c2::epidermis}}, and improves hyperpigmentation.",
    janis="Damaged skin resulting from radiotherapy: decreases collagen deposition, attenuates thickened epidermis, improves hyperpigmentation. [Janis Ch. 107]",
    extra="[GRABB: subcutaneous fat grafting to irradiated skin improves collagen deposition and increases vascular density; JANIS: decreases collagen deposition and decreases vascular density - the two texts describe the histologic change in opposite directions]",
    grabb="Clinically patients often experience reduced pain, skin retraction and tightness, and aesthetic deformity. [Grabb Ch. 49]<br>" + FIG491,
    tags=(G49, J107, G71, NR)))

R.append(row(
    "Facial indications for fat grafting include {{c1::lipoatrophy}}, posttraumatic contour deformity, cosmetic rejuvenation, and depressed {{c2::acne scars}}.",
    janis="Face indications: lipoatrophy (HIV, drug-related, facial aging), posttraumatic contour deformity, cosmetic facial rejuvenation, depressed acne scars (intradermal fat grafting). [Janis Ch. 107]",
    tags=(G49, J107, J18)))

# ---------------------------------------------------------------- adipose biology
R.append(row(
    "Five macroscopic types of adipose tissue exist: {{c1::bone marrow, brown, mammary, mechanical, and white}}, each with a distinct biological function.",
    mich="Macroscopically, at least five different types of adipose tissue exist: bone marrow, brown, mammary, mechanical, and white. Each serves a distinct biological function. [Michigan Ch. 9]",
    tags=(G49, M9)))

R.append(row(
    "Adipose tissue is organized into lobules of mature {{c1::adipocytes}}, which make up approximately {{c2::90%}} of its volume.",
    mich="Adipose tissue is composed mainly of fat cells organized into lobules: mature adipocytes (90% volume); stromal vascular fraction (SVF). [Michigan Ch. 9]",
    tags=(G49, M9)))

R.append(row(
    "The stromal vascular fraction contains preadipocytes, fibroblasts, vascular smooth muscle cells, {{c1::endothelial cells}}, monocytes/macrophages, lymphocytes, and {{c2::ASCs}}.",
    extra="ASCs: adipose-derived stem/stromal cells.<br>SVF: stromal vascular fraction.",
    mich="Stromal vascular fraction (SVF): preadipocytes, fibroblasts, vascular smooth muscle cells, endothelial cells, resident monocytes/macrophages, lymphocytes, and adipose-derived stem/stromal cells (ASCs). [Michigan Ch. 9]",
    janis="SVF is a heterogeneous mesenchymal cell population that includes adipose stromal cells, hematopoietic stem cells, endothelial cells, fibroblasts, macrophages, and pericytes. [Janis Ch. 107]",
    tags=GJM))

R.append(row(
    "Adipocytes account for approximately {{c1::20%}} of all cells within the subcutaneous tissue.",
    mich="Adipocytes account for approximately 20% of all cells within the subcutaneous tissue. [Michigan Ch. 9]",
    extra="Contrast with the 90% of adipose tissue *volume* they occupy - volume and cell count are different measures.",
    tags=(G49, M9)))

R.append(row(
    "Adipocyte {{c1::beta-1}} receptors, located in metabolically active fat of the upper body, face, and breast, release {{c2::lipase}} in response to catecholamines.",
    mich="Beta-1 receptors - located in areas of metabolically active fat such as upper body, face, and breast - respond to catecholamines by releasing lipase, splitting triglycerides into glycerol and fatty acids. [Michigan Ch. 9]",
    tags=(G49, M9)))

R.append(row(
    "Adipocyte {{c1::alpha-2}} receptors, located in diet-resistant areas such as the lateral thighs, buttocks, and abdomen, {{c2::block}} lipolysis.",
    mich="Alpha-2 receptors - located in diet-resistant areas such as the lateral thighs, buttocks, and abdomen - are antagonists of beta-1 receptors and block lipolysis. [Michigan Ch. 9]",
    tags=(G49, M9, G75)))

R.append(row(
    "Beta-1 adipocyte receptors split {{c1::triglycerides}} into {{c2::glycerol and fatty acids}} via lipase.",
    mich="Beta-1 receptors respond to catecholamines by releasing lipase, splitting triglycerides into glycerol and fatty acids. [Michigan Ch. 9]",
    tags=(G49, M9)))

R.append(row(
    'The term "fat grafting" covers minimally processed {{c1::composite grafts}}, {{c1::processed injectable fat}}, and highly sorted {{c1::adipose-derived MSCs}}.',
    extra="MSCs: mesenchymal stem cells, here sorted by fluorescence-activated cell sorting.",
    mich='In general, "fat grafting" may be used to describe three alternatives: composite grafts of fat that have been minimally modified/processed; modified and processed portions of fat that can be injected after processing; highly sorted adipose-derived mesenchymal stem cells (MSCs) organized by fluorescence-activated cell sorting. [Michigan Ch. 9]',
    tags=(G49, M9)))

emit(R, OUT, header=True)
