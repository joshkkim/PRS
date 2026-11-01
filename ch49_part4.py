# -*- coding: utf-8 -*-
"""Part 4 - regenerative surgery, ASC biology, complications, postoperative care."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ch49_build_common import *  # noqa

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "ch49_Fat_Grafting_WIP.txt")

R = []
GJM = (G49, J107, M9)

# ---------------------------------------------------------------- regenerative
R.append(row(
    "Fat grafting as {{c1::regenerative}} surgery was first reported by {{c2::Coleman}} (2006) in a three-patient series with improved volume, skin quality, and scar remodeling.",
    grabb="The concept of autologous fat grafting for tissue regeneration was first reported by Coleman in 2006 in a three-patient case series, where he demonstrated improvement in volume, skin quality, and favorable scar remodeling. [Grabb Ch. 49]",
    addl="Landmark: Coleman SR. Structural fat grafting: more than a permanent filler. Plast Reconstr Surg. 2006;118(3 Suppl):108S-120S. (PMID 16936550)",
    tags=(G49, J107, M9, LM)))

R.append(row(
    "The regenerative properties of grafted fat come from {{c1::preadipocytes}} and multipotent {{c2::ASCs}} within the stromal vascular fraction of lipoaspirate.",
    grabb="Grafted fat is thought to provide both mechanical properties (eg, structural support, cushion, and filler) and regenerative properties because of the presence of preadipocytes and multipotent ASCs in the stromal vascular fraction of lipoaspirate. [Grabb Ch. 49]",
    tags=GJM))

R.append(row(
    "Besides progenitor cells, the extracellular matrix of grafted fat contains {{c1::growth factors}}, {{c1::cytokines}}, and {{c1::immune cells}}.",
    grabb="In addition to these progenitor cells, among the extracellular matrix exists a host of growth factors, cytokines, and immune cells. [Grabb Ch. 49]",
    tags=(G49, J107)))

R.append(row(
    "ASCs are {{c1::immunomodulatory}} and {{c1::antifibrotic}}, and reduce scar {{c2::thickness}} and hypertrophy while improving skin quality and malleability.",
    grabb="The immunomodulatory, antifibrotic, and regenerative properties inherent to ASCs have been shown to reduce scar thickness and hypertrophy, improve skin quality and malleability, and lead to greater patient satisfaction and quality of life. [Grabb Ch. 49]",
    janis="Fat grafts have volumetric effect on depressed scars, but also induce neoangiogenesis, likely through adipose-derived stem cells (ADSCs). Fat grafts and ADSCs have been shown to improve scar pliability, including in radiated fields. [Janis Ch. 18]",
    tags=(G49, J107, J18, G19)))

R.append(row(
    "Irradiated skin over time exhibits {{c1::hypovascularity}} and a fibrotic, {{c2::dysfunctional dermis}}.",
    grabb="In particular with irradiated skin, which over time exhibits hypovascularity and fibrotic, dysfunctional dermis, subcutaneous fat graft placement improves collagen deposition and increases vascular density. [Grabb Ch. 49]<br>" + FIG491,
    tags=(G49, J107, G71)))

R.append(row(
    "After fat grafting to irradiated tissue, patients often experience reduced {{c1::pain}}, less skin {{c2::retraction and tightness}}, and improved aesthetic deformity.",
    grabb="Clinically patients often experience reduced pain, skin retraction and tightness, and aesthetic deformity. [Grabb Ch. 49]<br>" + FIG491,
    janis="After fat grafting, irradiated skin becomes softer and more pliable, with resolution of ulceration and improvement in scar index. [Janis Ch. 107]",
    addl="Landmark: Rigotti G, Marchi A, Galie M, et al. Clinical treatment of radiotherapy tissue damage by lipoaspirate transplant: a healing process mediated by adipose-derived adult stem cells. Plast Reconstr Surg. 2007;119(5):1409-1422. (PMID 17415234)",
    tags=(G49, J107, G71, LM)))

R.append(row(
    "In irradiated tissue, fat grafting reduces {{c1::epidermal thickening}}, downregulates the {{c2::fibrotic}} response, and restores {{c3::collagen organization}}.",
    extra="[GRABB: fat grafting increases vascular density in irradiated skin; JANIS: reports a decrease in vascular density - the texts disagree on the vascular endpoint]",
    janis="Histologic and electron micrographic evaluation reveals progressive regeneration of tissue ultrastructure: reduction of epidermal thickening, decrease in vascular density, downregulation of fibrotic response to radiation, restoration of collagen organization. [Janis Ch. 107]",
    tags=(G49, J107, NR)))

R.append(row(
    "{{c1::Coleman}} recommends injecting fat in a {{c2::superficial}} plane when the goal is to enhance skin quality and fine rhytides.",
    grabb="Coleman recommends injection in a superficial plane when intending to enhance skin quality and fine rhytides. [Grabb Ch. 49]",
    tags=(G49,)))

R.append(row(
    "Aging and photodamaged skin benefits from transferred fat through dermal {{c1::remodeling}} and {{c2::elastinolysis}}.",
    grabb="Through dermal remodeling and elastinolysis, aging and photodamaged skin will receive additional benefit from the transferred fat. [Grabb Ch. 49]",
    tags=(G49,)))

R.append(row(
    "Other conditions showing promise with fat grafting include {{c1::inflammatory pain}} conditions, {{c1::autoimmune disease}}, and {{c1::hair restoration}}.",
    grabb="Other conditions demonstrating promise in fat grafting include inflammatory pain conditions, autoimmune disease, and hair restoration. [Grabb Ch. 49]",
    tags=(G49, J107)))

R.append(row(
    "Fat grafting provides mechanical {{c1::release}} of scarred tissue with structural support while also delivering {{c2::ASCs}} to the area.",
    grabb="Fat grafting provides mechanical release of tissue with structural support, while also delivering ASCs to the area. [Grabb Ch. 49]",
    tags=(G49, J107, J18, G19)))

# ---------------------------------------------------------------- ASC biology
R.append(row(
    "ASCs are {{c1::positive}} for CD44, CD90, CD29, CD105, and CD49, and {{c2::negative}} for the hematopoietic markers CD45, CD34, and CD117.",
    mich="ASC cell surface markers: positive for CD44 (hyaluronate), CD90, integrin beta1 (CD29), endoglin (CD105), and integrin alpha4 (CD49). Negative for the hematopoietic markers CD45, CD34, and cKit (CD117). [Michigan Ch. 9]<br>" + TBL_ASC,
    tags=(G49, M9)))

R.append(row(
    "The {{c1::International Fat Applied Technology Society}} consensus defines ASCs as a {{c2::plastic-adherent}}, multipotent cell population.",
    mich="International Fat Applied Technology Society reached a consensus: ASCs to describe plastic-adherent, multipotent cell population. [Michigan Ch. 9]",
    tags=(G49, M9)))

R.append(row(
    "ASCs may reside within {{c1::perivascular}} tissue, since they express cell surface antigens similar to {{c2::pericytes}}.",
    mich="The exact location of ASCs is unknown: ASCs may exist within the perivascular tissue since they express similar cell surface antigens to pericytes. [Michigan Ch. 9]",
    tags=(G49, M9)))

R.append(row(
    "The yield of adherent ASCs is significantly {{c1::higher}} in the {{c2::adipocyte}} (processed lipoaspirate) layer than in the liposuction aspirate fluid.",
    mich="ASCs can be harvested from both layers; however, the yield of adherent ASCs is significantly higher in the adipocyte layer than in the liposuction aspirate fluid cells. [Michigan Ch. 9]",
    tags=(G49, M9)))

R.append(row(
    "When adipose tissue is harvested by liposuction, the supernatant is the {{c1::processed lipoaspirate}} (PLA) layer of adipocytes with endothelium and stroma.",
    extra="The bottom layer, the liposuction aspirate fluid, consists of injected saline, erythrocytes, and denser pieces of the PLA layer.",
    mich="Supernatant or processed lipoaspirate (PLA) layer: consists of the suctioned adipocytes as well as their surrounding endothelium and stroma. The bottom layer or liposuction aspirate fluid consists of injected saline, erythrocytes, and denser pieces of the PLA layer. [Michigan Ch. 9]",
    tags=(G49, M9)))

R.append(row(
    "ASCs are {{c1::mesodermal}} and can differentiate into adipogenic, {{c1::osteogenic}}, chondrogenic, myogenic, cardiomyogenic, angiogenic, tenogenic, and periodontogenic lineages.",
    mich="ASCs are mesodermal and can differentiate into adipogenic, osteogenic, chondrogenic, myogenic, cardiomyogenic, angiogenic, tenogenic, and periodontogenic lineages. [Michigan Ch. 9]",
    janis="ASCs have been shown to contain cell lines that can differentiate into adipocytes, chondrocytes, osteoblasts, myocytes, and cardiomyocytes. [Janis Ch. 107]",
    tags=(G49, J107, M9)))

R.append(row(
    "ASCs secrete {{c1::HGF}}, {{c1::VEGF}}, {{c1::TGF-beta}}, IGF-1, and bFGF among many other soluble factors.",
    extra="Also granulocyte-macrophage colony-stimulating factor, TNF-alpha, interleukins 6, 7, 8, and 11, adiponectin, angiotensin, and cathepsin D.",
    mich="ASCs secrete hepatocyte growth factor (HGF), vascular endothelial growth factor (VEGF), transforming growth factor-beta (TGF-beta), insulin-like growth factor (IGF)-1, basic fibroblast growth factor (bFGF), granulocyte-macrophage colony-stimulating factor, tumor necrosis factor (TNF)-alpha, interleukin-6, -7, -8, -11, adiponectin, angiotensin, and cathepsin D. [Michigan Ch. 9]",
    tags=(G49, M9)))

R.append(row(
    "The beneficial impact of ASCs may be due to {{c1::soluble factors}} they produce rather than their {{c2::differentiation}} capability.",
    mich="Beneficial impact of ASCs may be due to soluble factors produced by ASCs rather than their differentiation capability toward different mature lineages. [Michigan Ch. 9]",
    tags=(G49, M9)))

R.append(row(
    "ASCs display a cell doubling time of {{c1::2 to 4 days}}, and the culture medium should be changed every {{c2::2 to 3 days}}.",
    mich="ASCs display a cell doubling time of 2 to 4 days, and the medium should be changed every 2 to 3 days. [Michigan Ch. 9]",
    tags=(G49, M9)))

R.append(row(
    "ASCs are isolated in vitro by digesting adipose tissue in {{c1::0.075% collagenase}} at 37 degrees C for {{c2::1 hour}}, then neutralizing with 10% fetal bovine serum.",
    mich="Adipose tissue placed in 0.075% collagenase in Hank's buffered solution in 37 degree shaking water bath for 1 hour venting every 15 minutes. Collagenase neutralized with 10% fetal bovine serum (FBS) in PBS. [Michigan Ch. 9]",
    tags=(G49, M9)))

R.append(row(
    "{{c1::Pparg}} (peroxisome proliferator-activated receptor gamma) plays a key role in {{c2::adipogenic}} differentiation.",
    mich="Peroxisome proliferators-activated receptor gamma (Ppar-gamma) has been shown to play a key role in adipogenic differentiation. [Michigan Ch. 9]",
    tags=(G49, M9)))

R.append(row(
    "Adipogenic differentiation of cultured ASCs is assessed with the {{c1::Oil Red O}} stain.",
    mich="To assess adipogenic differentiation, use Oil Red O stain. [Michigan Ch. 9]",
    tags=(G49, M9)))

R.append(row(
    "{{c1::Runx-2}} and {{c1::Osx}} are considered the master regulation genes for bone formation.",
    extra="BMP-2, BMP-4, and BMP-7 (members of the TGF-beta family) drive osteoblast differentiation via BMP receptor types I and II, phosphorylating Smad 1, 5, and 8.",
    mich="Runx-2 and Osx are considered the master regulation genes for bone formation. [Michigan Ch. 9]",
    tags=(G49, M9)))

R.append(row(
    "There is an {{c1::inverse}} relationship between adipocytes and {{c2::osteoblasts}} in bone marrow.",
    mich="Inverse relationship between adipocytes and osteoblasts in bone marrow. [Michigan Ch. 9]",
    tags=(G49, M9)))

R.append(row(
    "Fat containing supraphysiologic concentrations of ASCs ({{c1::cell-enriched lipotransfer}}) shows a higher survival rate and more prominent {{c2::microvasculature}}.",
    janis="When compared with conventional lipotransfer, fat containing supraphysiologic concentrations of ASCs (cell-enriched lipotransfer) has a higher survival rate and more prominent microvasculature on histologic evaluation. [Janis Ch. 107]",
    tags=(G49, J107)))

R.append(row(
    "The {{c1::ASAPS/ASPS}} joint position on cell-enriched lipotransfer is that scientific evidence on both {{c2::safety and efficacy}} is limited.",
    janis="The ASAPS/ASPS joint position on cell-enriched lipotransfer is that scientific evidence on both safety and efficacy is limited. [Janis Ch. 107]",
    tags=(G49, J107, BR)))

R.append(row(
    "Infusion of {{c1::platelet-rich plasma}} improves fat graft survival and neovascularization, and reduces the rate of {{c2::oil cyst}} formation.",
    janis="Infusion of platelet-rich plasma (PRP) improves fat graft survival and neovascularization. PRP reduces inflammatory reaction and reduces rate of oil cyst formation. [Janis Ch. 107]",
    tags=(G49, J107)))

R.append(row(
    "Addition of the {{c1::stromal vascular fraction}} can improve maintenance of fat graft {{c2::volume}}.",
    janis="Addition of stromal vascular fraction (SVF) can improve maintenance of fat graft volume. [Janis Ch. 107]",
    tags=(G49, J107)))

R.append(row(
    "Adipocyte viability is improved by harvesting with {{c1::dilute local anesthetic}} and low suction pressure, and by keeping the lipoaspirate in a {{c2::closed system}}.",
    janis="To improve adipocyte viability: harvest with dilute local anesthetic and low suction pressure; maintain lipoaspirate in a closed system; clear cellular debris with washing rather than centrifugation; enrich the lipoaspirate with stem cells or SVF. [Janis Ch. 107]",
    tags=(G49, J107)))

R.append(row(
    "Lower fat graft adipocyte viability is seen in patients with a higher {{c1::body mass index}}.",
    janis="Lower viability is seen in patients with higher body mass index. [Janis Ch. 107]",
    tags=(G49, J107)))

R.append(row(
    "The primary role of adipose-derived stem cells in wound healing is direct {{c1::differentiation}} into {{c2::keratinocytes}}, endothelial cells, and dermal fibroblasts.",
    extra="[In-service 2020] ADSCs also act by paracrine modulation of the inflammatory milieu; they do not mediate immediate chemotaxis and do not act as a scaffold.",
    addl="Source: ASPS In-Service Examination 2020 syllabus, Q221.",
    tags=(G49, M9, BR)))

# ---------------------------------------------------------------- complications
R.append(row(
    "Donor site complications of fat grafting are {{c1::contour irregularity}}, hematoma/ecchymosis, {{c1::infection}}, and damage to underlying structures.",
    grabb="Table 49.2 lists donor and recipient site complications of autologous fat grafting. [Grabb Ch. 49]<br>" + TBL_492,
    tags=GJM))

R.append(row(
    "The most common donor site complication of fat grafting is {{c1::contour irregularity}}, caused by {{c2::uneven suctioning}} within an area.",
    grabb="The most common - and often technique-driven - complication is contour irregularity caused by uneven suctioning within a particular area. [Grabb Ch. 49]<br>" + TBL_492,
    tags=(G49, J107, G75)))

R.append(row(
    "Recipient site complications of fat grafting include {{c1::fat necrosis}}, contour irregularity, infection, hematoma, prolonged swelling, and {{c2::intravascular injection}}.",
    grabb="Table 49.2 lists donor and recipient site complications of autologous fat grafting. [Grabb Ch. 49]<br>" + TBL_492,
    tags=GJM))

R.append(row(
    "Chronic inflammation after fat grafting induces progressive {{c1::calcification}}, which in the breast often leads to unnecessary {{c2::biopsies}}.",
    grabb="Chronic inflammation induces progressive calcification as well. In fat grafting to the breast, this often leads to unnecessary biopsies. [Grabb Ch. 49]",
    janis="Fat grafting to the breast may result in microcalcifications, which can be misinterpreted as a sign of malignancy on subsequent mammogram. This does not interfere with detection of malignancy if evaluated by an experienced radiologist. [Janis Ch. 107]",
    tags=(G49, J107, G71, J57)))

R.append(row(
    "Fat grafting to the breast {{c1::does not::does/does not}} interfere with detection of malignancy if subsequent mammograms are read by an {{c2::experienced radiologist}}.",
    janis="Fat grafting to the breast does not interfere with malignancy detection if subsequent mammograms are evaluated by an experienced radiologist. [Janis Ch. 107]",
    extra="[In-service] Fat grafting to the breast increases the incidence of benign lesions (cysts and calcifications) but is not associated with recurrent breast cancer, infection, or hypopigmentation.",
    tags=(G49, J107, G71, J57, J58, BR)))

R.append(row(
    "Risk factors for fat necrosis after breast fat grafting include prior {{c1::radiation}} and prior {{c1::lumpectomy or mastectomy}} without radiation.",
    grabb="Known risk factors for fat necrosis include prior radiation, prior lumpectomy/mastectomy without radiation, concurrent implant exchange with fat grafting, and grafting of volumes >450 g. [Grabb Ch. 49]",
    tags=(G49, G71, J57, J58, BR)))

R.append(row(
    "Risk factors for fat necrosis after breast fat grafting include concurrent {{c1::implant exchange}} and grafting volumes greater than {{c2::450 g}}.",
    grabb="Known risk factors for fat necrosis include prior radiation, prior lumpectomy/mastectomy without radiation, concurrent implant exchange with fat grafting, and grafting of volumes >450 g. [Grabb Ch. 49]",
    tags=(G49, G71, J57, J58, BR)))

R.append(row(
    "Treatment of fat necrosis after fat grafting includes {{c1::steroid injection}}, percutaneous {{c2::drainage}} of oil cysts, or excision via small discrete incisions.",
    grabb="Treatment of fat necrosis includes steroid injection, percutaneous drainage of oil cysts, or excision via small, discrete incisions. [Grabb Ch. 49]",
    tags=(G49, J107, G71)))

R.append(row(
    "Some surgeons overfill the recipient site by up to {{c1::20%}} to compensate for resorption, but this often causes {{c2::additional fat necrosis}}.",
    extra="[GRABB: overfill up to 20%; MICHIGAN: overcorrection by 50% recommended, although debated - the two texts give substantially different overcorrection targets]",
    grabb="To compensate for an assumed percentage of fat resorption or necrosis, some surgeons advocate for overfilling the recipient site with fat by up to 20%. However, this often unintentionally leads to additional fat necrosis in a more recipient bed with less compliance. [Grabb Ch. 49]",
    mich="Overcorrection needed to optimize results and account for graft loss. Overcorrection by 50% recommended (although debated). [Michigan Ch. 9]",
    tags=(G49, M9, NR)))

R.append(row(
    "If fibrous banding or scars are inadequately {{c1::released}}, contour irregularities occur at the recipient site, worsened by delivery of {{c2::large aliquots}} in a single area.",
    grabb="If fibrous banding or scars are inadequately released, contour irregularities and aesthetic deformity will also occur at the recipient site, which is exacerbated by uneven grafting or delivery of large aliquots of fat in a single area. [Grabb Ch. 49]",
    tags=(G49, J107)))

R.append(row(
    "The most dreaded recipient site complication of fat grafting is {{c1::intravascular fat infiltration}}, leading to tissue ischemia, {{c2::blindness}}, stroke, or death.",
    grabb="The most dreaded recipient site complication is intravascular fat infiltration, which leads to devastating sequelae of embolization at different sites, including tissue ischemia, blindness, stroke, or death. [Grabb Ch. 49]",
    tags=GJM + (BR,)))

R.append(row(
    "Key anatomic areas to avoid during fat injection are the {{c1::facial artery}} and the {{c2::venous plexus}} beneath the gluteal muscles.",
    grabb="Knowledge of key areas to avoid, eg, the facial artery or the venous plexus beneath the gluteal muscles, prevents this issue. [Grabb Ch. 49]",
    tags=(G49, J107, BR)))

R.append(row(
    "{{c1::Glabellar}} injection during facial fat grafting can cause {{c2::blindness}}.",
    mich="*Glabellar injection can cause blindness. [Michigan Ch. 9]",
    extra="Marked in the Michigan Manual as a common in-service examination topic.",
    tags=(G49, M9, BR)))

R.append(row(
    "To avoid blindness during facial fat grafting, do {{c1::not::do/do not}} use sharp cannulas or needles, and inject with {{c2::epinephrine}} to vasoconstrict surrounding arteries.",
    extra="Also limit the volume of each injection to 0.1 cc per pass.<br>[In-service] A slightly larger, blunt cannula reduces the risk of piercing an arterial wall; a sharp extra-small cannula increases it.",
    janis="Arterial occlusion leading to blindness, stroke, and skin necrosis: do not use sharp cannulas and needles when injecting the face; inject into the face with epinephrine to vasoconstrict surrounding arteries; limit volume of each injection to 0.1 cc per pass. [Janis Ch. 107]",
    tags=(G49, J107, BR)))

R.append(row(
    "Fat embolus after gluteal fat grafting arises when high-pressure extravascular fat enters the circulation through tears in the large {{c1::gluteal veins}}.",
    janis="Mechanism: high-pressure extravascular grafted fat entering the circulation via tears in the large gluteal veins with subsequent embolization to the heart and lungs. [Janis Ch. 107]<br>" + TBL_GLUTEAL,
    tags=(G49, J107, BR)))

R.append(row(
    "Fat emboli are most commonly associated with {{c1::intramuscular gluteal}} fat grafting, embolizing to the pulmonary vasculature and causing {{c2::respiratory distress}}.",
    janis="Fat particles embolize into the pulmonary vasculature causing respiratory distress and often mortality. Most commonly associated with intramuscular gluteal fat grafting. [Janis Ch. 107]<br>" + TBL_GLUTEAL,
    tags=(G49, J107, BR)))

R.append(row(
    "{{c1::Lipoid meningitis}} is a reported complication of fat grafting.",
    janis="Complications: lipoid meningitis. [Janis Ch. 107]",
    tags=(G49, J107)))

R.append(row(
    "Other recipient complications of fat grafting include {{c1::pseudocyst}} formation and graft size fluctuation with {{c2::weight}} changes.",
    janis="Complications: pseudocyst formation; graft size fluctuation with weight changes. [Janis Ch. 107]",
    tags=(G49, J107)))

R.append(row(
    "Fat graft viability in general varies from as high as {{c1::70%}} to as low as {{c2::30%}}, and decreases with infection and trauma.",
    extra="Michigan lists the 6-month viability of a fat graft as approximately 50%.<br>[In-service] Volumetric radiologic analysis of breast fat grafting shows retention between 50 and 80%.",
    mich="In general, graft viability varies from as high as 70% to as low as 30%. Survival rate decreases with infection and trauma. [Michigan Ch. 9]",
    tags=(G49, M9, BR)))

R.append(row(
    "The most common complication after fat grafting overall is {{c1::resorption}}.",
    mich="QUESTIONS YOU WILL BE ASKED: What is the most common complication after fat grafting? Resorption. [Michigan Ch. 9]",
    extra="Contrast with the most common *recipient site* complication, fat necrosis, and the most common *donor site* complication, contour irregularity.",
    tags=(G49, M9, BR)))

R.append(row(
    "For fat grafting after thermal or radiation injury, an average of {{c1::two}} treatments are needed, with the second transplantation typically {{c2::3 months}} after the first.",
    mich="For most patients included in studies examining the effect of fat grafting after thermal or radiation injury, an average of two treatments are needed. Often the second fat transplantation occurs 3 months after the initial procedure. [Michigan Ch. 9]",
    tags=(G49, M9, G19)))

R.append(row(
    "Considerable postoperative {{c1::edema}} after fat grafting results from the {{c2::multiple passes}} used during injection.",
    mich="Patients can have considerable postoperative edema due to multiple passes with injection. [Michigan Ch. 9]",
    tags=(G49, M9)))

# ---------------------------------------------------------------- postop care
R.append(row(
    "After fat grafting, a compression garment is worn at all times for {{c1::2 weeks}}, then at {{c2::night}} for 2 weeks.",
    janis="Compression garment at all times for 2 weeks, then at night for 2 weeks. [Janis Ch. 107]",
    extra="Compression garments prevent graft migration, contour deformity, and seroma.",
    tags=(G49, J107)))

R.append(row(
    "After fat grafting, edema is minimized with {{c1::elevation}} and {{c1::cold packs}} to prevent fat {{c2::migration}} and resorption.",
    janis="Edema minimized to prevent fat migration and resorption: elevation and application of cold packs. [Janis Ch. 107]",
    tags=(G49, J107)))

R.append(row(
    "Swelling and bruising after fat grafting may persist up to {{c1::4 to 5 months}}, and permanent results are not seen until {{c2::6 months}} postoperatively.",
    janis="Swelling and bruising possible up to 4 to 5 months. Permanent results not seen until 6 months postoperatively. [Janis Ch. 107]",
    tags=(G49, J107)))

R.append(row(
    "Massage or manipulation of a fat-grafted area is minimized for at least {{c1::1 week}} to prevent graft {{c2::migration}}; full activity resumes at {{c3::3 weeks}}.",
    janis="Massage or manipulation of grafted area is minimized for at least 1 week to prevent graft migration. Full activity is resumed 3 weeks after procedure. [Janis Ch. 107]",
    tags=(G49, J107)))

R.append(row(
    "{{c1::Six months}} are needed to determine permanent results before repeating fat grafting.",
    janis="Fat resorption: six months needed to determine permanent results before repeating fat grafting. [Janis Ch. 107]",
    tags=(G49, J107)))

emit(R, OUT)
