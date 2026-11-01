# -*- coding: utf-8 -*-
"""Part 5 - in-service / board recall cards and landmark paper cards."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ch49_build_common import *  # noqa

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "ch49_Fat_Grafting_WIP.txt")

R = []
ISE = "Source: ASPS In-Service Examination syllabus."

# ---------------------------------------------------------------- board recall
R.append(row(
    "Of the steps of fat grafting, injecting with a {{c1::low-shear}} device is the strategy shown to most improve long-term fat graft {{c2::viability}}.",
    extra="Donor site does not matter.<br>Syringe versus suction pump harvest has not been shown to influence viability.<br>Centrifugation has no objective evidence of decreasing viability.<br>Injection with larger cannulas has increased survival in a few studies.",
    addl="Source: ASPS In-Service Examination 2019 syllabus, Q32.",
    tags=(G49, J107, BR)))

R.append(row(
    "Radiologic volumetric analysis of fat grafting in breast surgery demonstrates volume retention between {{c1::50 and 80%}}.",
    extra="[In-service 2018] The single best answer for expected fat graft survival after DIEP reconstruction was 60%.<br>Resorption may be from apoptosis, reduction in adipocyte volume after survival, or reduction in fluid content of the grafted mixture.",
    addl="Source: ASPS In-Service Examination 2018 syllabus, Q12.",
    tags=(G49, J107, G71, J57, BR)))

R.append(row(
    "There may be complete loss of fat graft stem cell viability by {{c1::4 hours}} at room temperature and {{c2::24 hours}} at 4 degrees C.",
    extra="[In-service 2018] Grafting soon after harvest was the listed factor most likely to increase the success of fat grafting.",
    addl="Source: ASPS In-Service Examination 2018 syllabus, Q26.",
    tags=(G49, J107, BR)))

R.append(row(
    "{{c1::Ultrasonic}} liposuction is designed to {{c2::rupture}} fat cells and would likely hinder fat graft survival.",
    extra="[In-service 2018] Contrast with Grabb, which states that ultrasound-assisted harvest has not been shown to be detrimental.",
    addl="Source: ASPS In-Service Examination 2018 syllabus, Q26.",
    tags=(G49, BR)))

R.append(row(
    "Fat grafting to the reconstructed breast increases the incidence of {{c1::benign lesions}} such as cysts and calcifications, but not {{c2::recurrent breast cancer}}.",
    extra="[In-service 2018] A large systematic review confirmed the oncologic safety of the technique.<br>Infection and hypopigmentation are not increased.",
    addl="Source: ASPS In-Service Examination 2018 syllabus, Q38.",
    tags=(G49, G71, J57, J58, BR)))

R.append(row(
    "In a patient with a palpable firm mass after mastectomy, reconstruction, and fat grafting, the first step in management is {{c1::imaging}}, usually {{c2::ultrasound}}.",
    extra="Ultrasound can usually characterize the nodule as fat necrosis. If it cannot, mammogram or MRI is the second option.",
    grabb="Grabb chapter 49 review question 4: the first step in any patient with a palpable mass after mastectomy and reconstruction is imaging. [Grabb Ch. 49]",
    tags=(G49, G71, J57, J58, BR)))

R.append(row(
    "In gluteal fat grafting, avoiding {{c1::intramuscular}} injection is the single technique that most reduces the risk of fatal pulmonary {{c2::fat embolism}}.",
    extra="[In-service 2020, 2021] The most common causative mechanism is a mechanical tear of a large gluteal vein followed by intravascular injection or migration of extravascular fat into an injured vein by a pressure gradient.",
    janis=TBL_GLUTEAL + "<br>[Janis Ch. 107]",
    addl="Source: ASPS In-Service Examination 2020 syllabus Q173 and 2021 syllabus Q162.",
    tags=(G49, J107, BR)))

R.append(row(
    "Per ASERF recommendations, gluteal fat macroembolism risk is greatest with intramuscular injection, cannulas smaller than {{c1::4 mm}}, and a {{c2::downward}} cannula trajectory.",
    extra="Recommended: a single-hole cannula greater than 4.1 mm in diameter, injecting only while the cannula is in motion.<br>Long cannulas narrower than 4 mm may bend and inadvertently perforate the muscle.",
    addl="Source: ASPS In-Service Examination 2021 syllabus, Q162 (Aesthetic Surgery Education and Research Foundation task force).",
    tags=(G49, J107, BR)))

R.append(row(
    "{{c1::Macroscopic}} fat embolism presents {{c2::intraoperatively}} with acute cardiorespiratory failure from direct occlusion of critical vessels.",
    extra="It necessitates immediate transfer to a tertiary care center for intensive care.",
    addl="Source: ASPS In-Service Examination 2024 rationales, Q193. Cardenas-Camarena L, et al. Plast Reconstr Surg. 2018;141(4):880-890. (PMID 29257003)",
    tags=(G49, J107, BR, LM)))

R.append(row(
    "{{c1::Microscopic}} fat embolism syndrome usually presents {{c2::48 to 72 hours}} after surgery, and treatment is {{c3::supportive}}.",
    extra="Supportive care means rehydration, oxygenation or mechanical ventilation, and maintenance of blood pressure.",
    addl="Source: ASPS In-Service Examination 2024 rationales, Q193.",
    tags=(G49, J107, BR)))

R.append(row(
    "Microscopic fat emboli incite inflammation through {{c1::lipase}} hydrolysis, releasing {{c2::free fatty acids}} toxic to alveolar and endothelial cells.",
    addl="Source: ASPS In-Service Examination 2024 rationales, Q193.",
    tags=(G49, BR)))

R.append(row(
    "The classic triad of fat embolism after liposuction is {{c1::respiratory distress}}, {{c1::cerebral dysfunction}}, and a {{c1::petechial rash}}, commencing {{c2::24 to 72 hours}} postoperatively.",
    extra="Lidocaine toxicity may cause cerebral and respiratory changes but not a petechial rash.",
    addl="Source: ASPS In-Service Examination 2020 syllabus, Q197.",
    tags=(G49, G75, BR)))

R.append(row(
    "Adding {{c1::lipografting}} to needle aponeurotomy for Dupuytren disease reduces recurrence by inhibiting {{c2::myofibroblast}} proliferation.",
    addl="Source: ASPS In-Service Examination 2019 syllabus, Q88. Hovius SER, et al. Plast Reconstr Surg. 2011;128(1):221-228. (PMID 21701337)",
    tags=(G49, J107, J97, BR)))

R.append(row(
    "For mild-to-moderate soft-tissue deficits of {{c1::Parry-Romberg}} syndrome (progressive hemifacial atrophy), {{c2::autologous fat grafting}} is the appropriate correction.",
    extra="For more severe soft-tissue deficits, an adipofascial free flap is used. With skeletal or dental abnormalities, distraction osteogenesis and bone grafting may be necessary. Free silicone injection is not recommended.",
    addl="Source: ASPS In-Service Examination 2018 syllabus Q17 and 2024 rationales Q on localized scleroderma.",
    tags=(G49, J107, BR)))

R.append(row(
    "Compared with single-stage structural fat grafting, a free adipofascial parascapular flap for hemifacial atrophy offers {{c1::increased retained volume}}.",
    extra="The free flap costs more scar burden, more operative time, and more donor site morbidity, and often needs revision liposuction or recontouring.",
    addl="Source: ASPS In-Service Examination 2023 syllabus, Q124.",
    tags=(G49, BR)))

R.append(row(
    "Velopharyngeal dysfunction augmented with {{c1::structural fat grafting}} carries an {{c2::11%}} risk of postoperative obstructive sleep apnea (OSA).",
    extra="Sphincter pharyngoplasty carries the highest OSA risk, 50 to 69%.",
    janis="Velar fat grafting: injection of autologous fat into the posterior velum can be effective for small gap VPD. Posterior pharyngeal wall fat grafting has resulted in complications of obstructive sleep apnea as the fat hypertrophied following weight gain, and cerebrovascular compromise due to fat embolus. [Janis Ch. 31]",
    addl="Source: ASPS In-Service Examination 2022 syllabus, Q104.",
    tags=(G49, J31, BR)))

R.append(row(
    "In calf augmentation, fat grafting has a global complication rate of {{c1::1.5%}}, with only minor complications such as {{c2::hyperpigmented scars}} and transient hypoesthesia.",
    extra="Submuscular implant augmentation had the lowest overall complication rate (0.9%); subfascial implants the highest (5.7%). No fat embolism or donor-site seroma was recorded in the fat grafting group.",
    addl="Source: ASPS In-Service Examination 2021 syllabus, Q77.",
    tags=(G49, BR)))

R.append(row(
    "For recurrent capsular contracture, only {{c1::site change}} and implant exchange consistently decrease recurrence; {{c2::fat grafting}} around the pocket does not.",
    extra="Botulinum toxin type A has been described for prevention but without consensus. There are no data supporting total over partial capsulectomy.",
    addl="Source: ASPS In-Service Examination 2018 syllabus, Q178.",
    tags=(G49, J51, J58, BR)))

R.append(row(
    "The CPT code for {{c1::fat grafting}} is {{c2::20926}}.",
    extra="Replacement of a tissue expander with a permanent prosthesis is 11970. Revision of a reconstructed breast (19380) applies only to revision of a preexisting reconstruction.",
    addl="Source: ASPS In-Service Examination 2018 syllabus, Q241.",
    tags=(G49, G71, BR)))

R.append(row(
    "In a chronic draining radiated wound with fibrotic bands, fat grafting is precluded and the correct reconstruction is a {{c1::vascularized flap}} after {{c2::debridement}}.",
    extra="Adjacent tissue transfer is inappropriate because surrounding radiated tissue risks breakdown; split-thickness skin grafting is not useful in radiated wounds.",
    grabb="Grabb chapter 49 review question 1: the extent of injury is likely too large and the presence of a wound precludes fat grafting; debridement creates a large wound bed requiring vascularized coverage. [Grabb Ch. 49]",
    tags=(G49, BR)))

R.append(row(
    "In a patient with facial hollowing plus jowling and neck laxity, adding {{c1::fat grafting}} to rhytidectomy is what addresses the aged appearance.",
    extra="A brow lift would uncover an already hollow appearance; liposuction would worsen it; laser resurfacing improves texture only.",
    grabb="Grabb chapter 49 review question 2: a facelift and neck lift improve skin laxity but will not tend to the hollowed-out nature of the face; the lift-and-fill facelift manages facial hollowing. [Grabb Ch. 49]",
    addl="Source: also ASPS In-Service Examination 2021 syllabus, Q152.",
    tags=(G49, BR)))

R.append(row(
    "Large aliquot fat injections have {{c1::better}} survival when injected {{c2::intramuscularly}}, but this raises the risk of fat embolism and death (1:3,000).",
    extra="This tension is why current advisories require a subcutaneous-only gluteal plane despite the retention data.",
    janis="Large aliquot fat injections have better survival when injected intramuscularly; however, concerns for increased risk of fat embolism and death (1:3,000) have called surgical techniques into question. [Janis Ch. 107]",
    tags=(G49, J107, BR)))

R.append(row(
    "When harvesting fat, {{c1::larger syringes}} or plunger-locking devices create increased {{c2::pressure}} that risks damaging the tissue.",
    mich="PEARL: When harvesting fat for grafting, larger syringes or plunger-locking devices may create increased pressure that risks damage to tissue. [Michigan Ch. 9]",
    tags=(G49, M9, BR)))

# ---------------------------------------------------------------- landmark papers
R.append(row(
    "{{c1::Coleman}} (2006) reported fat grafting as more than a permanent filler, showing improvement in {{c2::volume, skin quality}}, and scar remodeling in three patients.",
    addl='Landmark: Coleman SR. Structural fat grafting: more than a permanent filler. Plast Reconstr Surg. 2006;118(3 Suppl):108S-120S. <a href="https://pubmed.ncbi.nlm.nih.gov/16936550/">PMID 16936550</a>',
    tags=(G49, J107, M9, LM)))

R.append(row(
    "{{c1::Eto}} (2012) described the fate of adipocytes after nonvascularized fat grafting: early {{c2::death}} and replacement of adipocytes.",
    extra="This paper established the three-zone spherical graft replacement model.",
    addl='Landmark: Eto H, Kato H, Suga H, et al. The fate of adipocytes after nonvascularized fat grafting: evidence of early death and replacement of adipocytes. Plast Reconstr Surg. 2012;129(5):1081-1092. <a href="https://pubmed.ncbi.nlm.nih.gov/22261562/">PMID 22261562</a>',
    tags=(G49, LM)))

R.append(row(
    "{{c1::Khouri}} (2012) reported a 6-year, {{c2::81-patient}} prospective multicenter study showing Brava plus autologous fat transfer is a safe breast augmentation alternative.",
    addl='Landmark: Khouri RK, Eisenmann-Klein M, Cardoso E, et al. Plast Reconstr Surg. 2012;129(5):1173-1187. <a href="https://pubmed.ncbi.nlm.nih.gov/22261565/">PMID 22261565</a>',
    tags=(G49, J107, J51, LM)))

R.append(row(
    "{{c1::Khouri}} (2015) reported a 7-year, {{c2::488-patient}} multicenter experience with tissue-engineered breast reconstruction using Brava-assisted fat grafting.",
    addl='Landmark: Khouri RK, Rigotti G, Khouri RK Jr, et al. Plast Reconstr Surg. 2015;135(3):643-658. <a href="https://pubmed.ncbi.nlm.nih.gov/25719686/">PMID 25719686</a>',
    tags=(G49, J57, LM)))

R.append(row(
    "{{c1::Kurita}} (2008) studied the influence of centrifugation on liposuction aspirates and identified {{c2::1200 g}} as the optimized force for lipotransfer.",
    addl='Landmark: Kurita M, Matsumoto D, Shigeura T, et al. Plast Reconstr Surg. 2008;121(3):1033-1041. <a href="https://pubmed.ncbi.nlm.nih.gov/18317153/">PMID 18317153</a>',
    tags=(G49, LM)))

R.append(row(
    "{{c1::Rigotti}} (2007) showed clinical treatment of radiotherapy tissue damage by lipoaspirate transplant is a healing process mediated by {{c2::adipose-derived adult stem cells}}.",
    addl='Landmark: Rigotti G, Marchi A, Galie M, et al. Plast Reconstr Surg. 2007;119(5):1409-1422. <a href="https://pubmed.ncbi.nlm.nih.gov/17415234/">PMID 17415234</a>',
    tags=(G49, J107, J18, LM)))

R.append(row(
    "{{c1::Del Vecchio and Wall}} (2018) introduced {{c2::expansion vibration lipofilling}} as a new technique in large-volume fat transplantation.",
    addl='Landmark: Del Vecchio D, Wall S Jr. Plast Reconstr Surg. 2018;141(5):639e-649e. <a href="https://pubmed.ncbi.nlm.nih.gov/29465484/">PMID 29465484</a>',
    tags=(G49, LM)))

R.append(row(
    "{{c1::Rohrich}} (2014) described the {{c2::lift-and-fill}} face lift, integrating SMAS manipulation with fat compartment augmentation.",
    addl='Landmark: Rohrich RJ, Ghavami A, Constantine FC, Unger J, Mojallal A. Lift-and-fill face lift: integrating the fat compartments. Plast Reconstr Surg. 2014;133(6):756e-767e. <a href="https://pubmed.ncbi.nlm.nih.gov/24569422/">PMID 24569422</a>',
    tags=(G49, LM)))

R.append(row(
    "{{c1::Kirkham}} (2012) quantified the impact of liposuction {{c2::cannula size}} on adipocyte viability.",
    addl='Landmark: Kirkham JC, Lee JH, Medina MA III, McCormack MC, Randolph MA, Austen WG Jr. Ann Plast Surg. 2012;69(4):479-481. <a href="https://pubmed.ncbi.nlm.nih.gov/22964677/">PMID 22964677</a>',
    tags=(G49, LM)))

R.append(row(
    "{{c1::Carpaneda}} (1994) related percentage of graft viability to injected volume, finding {{c2::40%}} viability at 1.5 mm from the vascularized margin.",
    addl='Landmark: Carpaneda CA, Ribeiro MT. Aesthetic Plast Surg. 1994;18(1):17-19. <a href="https://pubmed.ncbi.nlm.nih.gov/8122571/">PMID 8122571</a>',
    tags=(G49, J107, LM)))

R.append(row(
    "{{c1::Cardenas-Camarena}} (2018) defined the critical differences between {{c2::microscopic}} and macroscopic fat embolism during liposuction and gluteal lipoinjection.",
    addl='Landmark: Cardenas-Camarena L, Duran H, Robles-Cervantes JA, Bayter-Marin JE. Plast Reconstr Surg. 2018;141(4):880-890. <a href="https://pubmed.ncbi.nlm.nih.gov/29257003/">PMID 29257003</a>',
    tags=(G49, LM, BR)))

R.append(row(
    "{{c1::Hanson}} (2022) randomized fat processing techniques and found {{c2::no difference}} in complications, fat necrosis, or need for repeat grafting.",
    addl='Landmark: Hanson SE, Garvey PB, Chang EI, et al. Plast Reconstr Surg. 2022;150(5):955-962. <a href="https://pubmed.ncbi.nlm.nih.gov/35994347/">PMID 35994347</a>',
    tags=(G49, LM)))

R.append(row(
    "{{c1::Hovius}} (2011) described extensive percutaneous {{c2::aponeurotomy and lipografting}} as a treatment for Dupuytren disease.",
    addl='Landmark: Hovius SER, Kan HJ, Smit X, Selles RW, Cardoso E, Khouri RK. Plast Reconstr Surg. 2011;128(1):221-228. <a href="https://pubmed.ncbi.nlm.nih.gov/21701337/">PMID 21701337</a>',
    tags=(G49, J97, LM)))

R.append(row(
    "{{c1::Coleman}} (2002) described {{c2::hand}} rejuvenation with structural fat grafting.",
    addl='Landmark: Coleman SR. Hand rejuvenation with structural fat grafting. Plast Reconstr Surg. 2002;110(7):1731-1744. <a href="https://pubmed.ncbi.nlm.nih.gov/12447057/">PMID 12447057</a>',
    tags=(G49, J107, LM)))

R.append(row(
    "{{c1::Matsumoto}} (2007) studied the influence of {{c2::preservation temperature}} on liposuction aspirates.",
    addl='Landmark: Matsumoto D, Shigeura T, Sato K, et al. Plast Reconstr Surg. 2007;120(6):1510-1517. <a href="https://pubmed.ncbi.nlm.nih.gov/18040181/">PMID 18040181</a>',
    tags=(G49, J107, LM)))

R.append(row(
    "{{c1::Egro}} (2022) documented the {{c2::evolution of the Coleman technique}} of fat harvest, refinement, and placement.",
    addl='Landmark: Egro FM, Roy E, Rubin JP, Coleman SR. Plast Reconstr Surg. 2022;150(2):329e-336e. <a href="https://pubmed.ncbi.nlm.nih.gov/35666154/">PMID 35666154</a>',
    tags=(G49, LM)))

R.append(row(
    "{{c1::James}} (2018) examined the architecture of fat grafting and the impact of {{c2::cannula diameter}}.",
    addl='Landmark: James IB, Bourne DA, DiBernardo G, et al. The architecture of fat grafting II: impact of cannula diameter. Plast Reconstr Surg. 2018;142(5):1219-1225. <a href="https://pubmed.ncbi.nlm.nih.gov/30511975/">PMID 30511975</a>',
    tags=(G49, LM)))

R.append(row(
    "{{c1::Khouri}} (2014) framed {{c2::diffusion and perfusion}} as the keys to fat grafting, supporting graft parcels 1 to 2 mm thick.",
    addl='Landmark: Khouri RK Jr, Khouri RE, Lujan-Hernandez JR, Khouri KR, Lancerotto L, Orgill DP. Plast Reconstr Surg Glob Open. 2014;2(9):e220. <a href="https://pubmed.ncbi.nlm.nih.gov/25426403/">PMID 25426403</a>',
    tags=(G49, LM)))

R.append(row(
    "{{c1::Gir}} (2012) published the evidence-based review of autologous fat {{c2::harvesting, processing, reinjection, and storage}}.",
    addl='Landmark: Gir P, Brown SA, Oni G, Kashefi N, Mojallal A, Rohrich RJ. Plast Reconstr Surg. 2012;130(1):249-258. <a href="https://pubmed.ncbi.nlm.nih.gov/22743888/">PMID 22743888</a>',
    tags=(G49, M9, LM, BR)))

emit(R, OUT)
