# -*- coding: utf-8 -*-
"""Part 2 - anesthesia, donor site, harvest technique, processing, storage."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ch49_build_common import *  # noqa

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "ch49_Fat_Grafting_WIP.txt")

R = []
GJM = (G49, J107, M9)

# ---------------------------------------------------------------- anesthesia
R.append(row(
    "Fat grafting is typically performed under {{c1::general}} anesthesia because of discomfort at both the donor and recipient sites.",
    grabb="Fat grafting is typically performed under general anesthesia because of the discomfort with both donor and recipient site treatment. [Grabb Ch. 49]",
    tags=(G49, J107)))

# ---------------------------------------------------------------- donor site
R.append(row(
    "No study has found a significant difference in fat graft {{c1::volume retention}} or cell viability among the abdomen, flanks, thighs, or knees.",
    grabb="No study to date has found a significant difference in volume retention or cell viability of fat grafts from the abdomen, flanks, medial or lateral thighs, or knees. [Grabb Ch. 49]",
    janis="Adipocyte viability is not affected by choice of donor site. [Janis Ch. 107]",
    mich="Donor site has not proven to affect outcome: most commonly abdomen, buttocks, and thigh. [Michigan Ch. 9]",
    tags=GJM + (BR,)))

R.append(row(
    "In nude mice, {{c1::Ullmann}} (2005) found greater vascularity in {{c2::abdominal}} fat, while {{c3::medial thigh}} fat had improved structural integrity.",
    grabb="In a study on nude mice in 2005, Ullmann et al identified greater vascularity of abdominal fat, while medial thigh fat had improved structural integrity. [Grabb Ch. 49]",
    extra="Grabb notes evidence is inconsistent regarding how in vitro results translate to in vivo retention.",
    addl="Landmark: Ullmann Y, Shoshani O, Fodor A, et al. Searching for the favorable donor site for fat injection: in vivo study using the nude mice model. Dermatol Surg. 2005;31(10):1304-1307.",
    tags=(G49, LM)))

R.append(row(
    "The patient-specific ideal fat donor site is the area of greatest {{c1::excess adiposity}}, ease of {{c2::accessibility}}, and ability to improve donor site contour.",
    grabb="A patient-specific approach to the ideal donor site is considered as the area of greatest excess adiposity available for harvest, ease of accessibility, and the ability to improve donor site contour, along with patient and surgeon preference. [Grabb Ch. 49]",
    tags=(G49, J107)))

R.append(row(
    "Donor site selection for fat grafting depends mostly on {{c1::positioning}}: {{c2::supine}} gives the abdomen and medial thigh; prone gives the back, flank, and buttock.",
    janis="TIP: Donor-site selection depends mostly on positioning. Supine: abdomen and medial thigh. Prone: back, flank, and buttock. [Janis Ch. 107]",
    tags=(G49, J107)))

R.append(row(
    "The liposuction zones of adherence are the distal {{c1::iliotibial tract}}, {{c1::gluteal crease}}, lateral gluteal depression, middle medial thigh, and distal posterior thigh.",
    extra="Liposuction in these areas carries an increased risk for contour irregularities.",
    janis="Be aware of zones of adherence: distal iliotibial tract, gluteal crease, lateral gluteal depression, middle medial thigh, distal posterior thigh. [Janis Ch. 107]<br>" + FIG1073,
    tags=(G49, J107, G75)))

R.append(row(
    "The inner thighs and lower abdomen have the {{c1::highest}} proportion of adipose-derived stem cells compared with the back or gluteal region.",
    extra="[In-service 2023] Asked as best donor site for midface fat grafting when the abdomen has had prior surgery.",
    addl="Source: ASPS In-Service Examination 2023 syllabus, Q168.",
    tags=(G49, J107, BR)))

# ---------------------------------------------------------------- donor prep
R.append(row(
    "In Grabb, the {{c1::wet}} technique uses a 1:1 ratio of fluid infiltration to fat harvest, whereas the {{c2::superwet}} technique requires a 3:1 ratio.",
    extra="[GRABB: wet 1:1, superwet 3:1; ASPS in-service: wet is a fixed 200-300 mL per anatomic area, superwet is 1:1, tumescent is 2:1 to 3:1 - know the in-service definitions for the exam]",
    grabb="The wet technique employs a 1:1 ratio of fluid infiltration to fat harvest, whereas the superwet technique requires a 3:1 ratio. [Grabb Ch. 49]<br>" + TBL_WETTING,
    tags=(G49, G75, BR, NR)))

R.append(row(
    "By ASPS in-service convention, the {{c1::superwet}} technique instills 1 mL of wetting solution per 1 mL of anticipated lipoaspirate.",
    extra="Dry: no wetting solution.<br>Wet: 200-300 mL per anatomic area, irrespective of aspirate.<br>Tumescent: 2:1 to 3:1.<br>[GRABB Ch. 49 defines wet as 1:1 and superwet as 3:1 - the definitions differ between sources]",
    addl="Source: ASPS In-Service Examination syllabi 2019 Q186, 2020 Q163, 2022 Q187.",
    grabb=TBL_WETTING + "<br>[Grabb Ch. 49]",
    tags=(G49, G75, BR)))

R.append(row(
    "Liposuction without wetting solution (the {{c1::dry}} technique) was associated with estimated blood loss of up to {{c2::45%}} of the aspirate.",
    extra="[In-service repeat] Wetting solutions with epinephrine and lidocaine improve hemostasis and pain control.",
    addl="Source: ASPS In-Service Examination syllabi 2019, 2020, 2022.",
    tags=(G49, G75, BR)))

R.append(row(
    "The tumescent technique was developed by {{c1::Klein}} to reduce blood loss and pain, and infiltrates wetting solution {{c2::without a set ratio}}.",
    grabb="The tumescent technique, which was initially developed by Klein as a method for reducing blood loss and pain as well as facilitating easier fat removal, requires infiltrating a significant amount of wetting solution into the subcutaneous tissues without considering a particular ratio. [Grabb Ch. 49]<br>" + TBL_WETTING,
    tags=(G49, G75)))

R.append(row(
    "The {{c1::tumescent}} technique is preferred for large-volume fat grafting and where {{c2::lipocontouring}} of the donor site is a desired secondary benefit.",
    grabb="In general, the tumescent technique is used for large-volume fat grafting and in areas with desired secondary benefit of lipocontouring at the time of fat harvest. [Grabb Ch. 49]",
    tags=(G49, G75)))

R.append(row(
    "Under local anesthesia, the Coleman technique infiltrates the donor site with {{c1::0.5%}} lidocaine and {{c2::1:200,000}} epinephrine.",
    grabb="The widely popular Coleman technique uses a solution of 0.5% lidocaine with 1:200,000 epinephrine for local anesthetic cases. [Grabb Ch. 49]",
    janis="Infiltration of donor site with 1:1 wetting solution: if under local anesthesia, 0.5% lidocaine with 1:200,000 epinephrine. [Janis Ch. 107]",
    tags=(G49, J107)))

R.append(row(
    "For large-volume cases under general anesthesia, the Coleman technique infiltrates {{c1::0.2%}} lidocaine with {{c2::1:400,000}} epinephrine.",
    grabb="The Coleman technique uses 0.2% lidocaine with 1:400,000 epinephrine for large-volume general anesthetic cases. [Grabb Ch. 49]",
    janis="If under general anesthesia, 1:400,000 epinephrine in lactated Ringer's solution. [Janis Ch. 107]",
    tags=(G49, J107)))

R.append(row(
    "Local anesthetics decrease adipocyte viability only at concentrations {{c1::exceeding}} that of standard tumescent solution.",
    grabb="While there is evidence that exposure to local anesthetics decreases adipocyte viability, this is at concentrations exceeding that of standard tumescent solution. Rather, tumescent solution does not appear to have a detrimental effect on the viability of fat cells or outcomes of volume retention. [Grabb Ch. 49]",
    extra="[In-service] Lidocaine inhibits adipocyte growth and metabolism in vitro, but the effect disappears once lidocaine is removed from the harvested fat, so long-term graft viability is unaffected.",
    tags=(G49, J107, BR)))

R.append(row(
    "In vitro human studies comparing the dry and wet donor site techniques show {{c1::no conclusive difference}} in cell viability or volume retention.",
    grabb="In vitro studies using human cells have shown no conclusive difference in cell viability or volume retention using either dry or wet technique. [Grabb Ch. 49]",
    tags=(G49,)))

R.append(row(
    "Wait {{c1::7 to 10 minutes}} after donor site infiltration before fat harvest to allow adequate {{c2::epinephrine}} effect.",
    janis="Wait 7 to 10 minutes after infiltration before harvest to allow adequate epinephrine effect. [Janis Ch. 107]",
    tags=(G49, J107)))

R.append(row(
    "Infiltration with an epinephrine-containing solution reduces {{c1::blood loss}} and reduces the {{c2::blood fraction}} of the harvested tissue.",
    janis="Infiltration with epinephrine-containing solution reduces blood loss and reduces blood fraction of harvested tissue. [Janis Ch. 107]",
    tags=(G49, J107)))

# ---------------------------------------------------------------- harvest technique
R.append(row(
    "Other than the use of a {{c1::blunt cannula}}, there is little consensus on the optimal fat harvest technique.",
    grabb="Gentle harvesting of fat remains the overall theme with regards to harvest technique. Yet, other than the use of a blunt cannula, there is little consensus on the optimal technique. [Grabb Ch. 49]",
    tags=(G49, J107)))

R.append(row(
    "A {{c1::larger}} liposuction cannula diameter yields higher adipocyte viability, with {{c2::4- to 6-mm}} cannulas outperforming smaller cannulas.",
    grabb="In general, a larger liposuction cannula diameter yields higher adipocyte viability, with studies demonstrating that 4- to 6-mm cannulas yielded better cell viability and retention with less fibrosis than smaller cannulas. [Grabb Ch. 49]",
    janis="Graft viability increases with the use of large-bore harvest cannulas and low pressure. [Janis Ch. 107]",
    addl="Landmark: Kirkham JC, Lee JH, Medina MA III, et al. The impact of liposuction cannula size on adipocyte viability. Ann Plast Surg. 2012;69(4):479-481. (PMID 22964677)",
    tags=(G49, J107, LM, BR)))

R.append(row(
    "Larger harvest cannulas improve adipocyte viability by decreasing {{c1::shear stress}}; larger fat globules keep a protected {{c2::inner core}} of adipocytes.",
    grabb="This is because of the decreased shear stress, with larger fat globules maintaining structural integrity via a protected inner core of adipocytes and preserved stromal components required for survival. [Grabb Ch. 49]",
    tags=(G49, J107)))

R.append(row(
    "Comparing harvest cannula sizes in the {{c1::2- to 4-mm}} range, there is little evidence of a difference in graft viability between them.",
    grabb="When comparing smaller cannula sizes in the range of 2 to 4 mm, there is less evidence to show a difference between them. [Grabb Ch. 49]",
    tags=(G49,)))

R.append(row(
    "Cannula {{c1::fenestration type}} has not been shown to affect graft viability, but a multiperforated tip assists with {{c2::speed}} of harvest.",
    grabb="Cannula fenestration type has not been shown to affect graft viability, but a multiperforated tip or larger fenestration area should be used to assist with ease and speed of harvest. [Grabb Ch. 49]",
    tags=(G49,)))

R.append(row(
    "The current Coleman harvest cannula is a {{c1::nine-hole}} fenestrated, blunt-tip cannula, typically {{c2::3 mm}}, attached to a 10-mL syringe.",
    grabb="In the most recent evolution of the technique, a nine-hole fenestrated, blunt-tip cannula of variable size (typically 3 mm) is attached to a 10-mL syringe for faster harvesting with less clogging and minimal tissue disruption. [Grabb Ch. 49]",
    janis="Harvesting cannula: 3 mm diameter, 17-gauge lumen, 15 or 23 cm length, blunt tip; connected to a 10-cc Luer-Lok syringe. [Janis Ch. 107]<br>" + FIG1075,
    mich="Coleman technique: 3-mm incisions; blunt tip attached to 10-mL Luer-Lok syringe. [Michigan Ch. 9]",
    addl="Landmark: Egro FM, Roy E, Rubin JP, Coleman SR. Evolution of the Coleman technique. Plast Reconstr Surg. 2022;150(2):329e-336e. (PMID 35666154)",
    tags=GJM + (LM,)))

R.append(row(
    "In Coleman harvest, negative pressure is generated by pulling the plunger back only a {{c1::few millimeters}} to ensure suction with minimal trauma.",
    grabb="Negative-pressure suction is performed by pulling back the plunger only a few millimeters to ensure adequate suction with minimal trauma. [Grabb Ch. 49]",
    janis="TIP: Maintain continuous negative pressure in the harvest syringe, with the plunger pulled back to the 2- or 3-cc mark. [Janis Ch. 107]",
    tags=(G49, J107, M9)))

R.append(row(
    "During Coleman harvest the syringe is passed in a {{c1::fanning, cross-hatched}} motion to dislocate fat globules into the cannula.",
    grabb="The syringe is passed in a fanning, cross-hatched motion to dislocate fat globules and pass them into the cannula for harvest. [Grabb Ch. 49]",
    janis="Cannula is advanced and retracted in long, even radial strokes through subcutaneous tissue. [Janis Ch. 107]",
    tags=(G49, J107)))

R.append(row(
    "A longer harvest cannula increases {{c1::torque}} on the Luer-Lok aperture and can break the {{c2::syringe tip}} during extraction.",
    janis="The harvesting cannula is usually 15 cm long. A longer cannula increases torque on the Luer-Lok aperture and can break the syringe tip during extraction. [Janis Ch. 107]",
    tags=(G49, J107)))

R.append(row(
    "Automated negative-pressure liposuction is used for {{c1::large-volume}} fat grafting, as syringe-assisted manual harvest is tedious and {{c2::labor intensive}}.",
    grabb="Automated negative-pressure liposuction is used for expedient fat graft harvest and is commonly employed for large-volume fat grafting (eg, breast and body recipient site treatment). [Grabb Ch. 49]",
    janis="Suction provides a more efficient method of fat harvest in large-volume fat grafting, and larger lipoaspirate volumes can be harvested. [Janis Ch. 107]",
    tags=(G49, J107)))

R.append(row(
    "Fat graft survival improves at suction pressures around {{c1::220 to 225 mm Hg}} compared with pressures over {{c2::400 and 720 mm Hg}}.",
    grabb="The exact pressure has not been identified, but the literature has shown improved survival at levels around 220 to 225 mm Hg compared with pressures of over 400 and 720 mm Hg. [Grabb Ch. 49]",
    extra="High negative pressure has consistently provided worse outcomes than low pressure, regardless of the suction method used.",
    tags=(G49, J107)))

R.append(row(
    "Maintaining {{c1::low-pressure}} machine-assisted suction yields results similar to {{c2::syringe}} harvesting, despite earlier studies favoring the syringe.",
    grabb="While earlier studies demonstrated higher adipocyte viability with syringe harvesting, maintaining a low-pressure machine-assisted suction should yield similarly successful results. [Grabb Ch. 49]",
    extra="[In-service] Harvest technique, handheld syringe versus suction device, has not been shown to influence graft viability.",
    tags=(G49, J107, BR)))

R.append(row(
    "A larger {{c1::oil layer}} after suction-assisted fat harvest indicates {{c2::fat cell rupture}} from mechanical shear trauma in the suction circuit.",
    janis="A larger oil layer is often observed after suction-assisted fat harvest, indicating fat cell rupture. Fat cell rupture is likely caused by mechanical shear trauma from travel through the suction circuit. [Janis Ch. 107]",
    tags=(G49, J107)))

R.append(row(
    "Power-assisted and ultrasound-assisted fat harvest reduce {{c1::surgeon fatigue}} and have not been shown to be {{c2::detrimental}} to graft outcome.",
    grabb="These techniques reduce surgeon fatigue, and while further research is necessary to determine their true effect on adipocyte viability and long-term volume retention, use of these harvest techniques has not been shown to be detrimental. [Grabb Ch. 49]",
    extra="[In-service caveat] Ultrasonic liposuction is designed to rupture fat cells and would likely hinder graft survival - know the in-service answer.",
    tags=(G49, BR)))

R.append(row(
    "Donor site contour irregularities are minimized by the {{c1::S.A.F.E.}} technique: {{c2::Separation}}, Aspiration, and Fat equalization.",
    extra="Separation: pretunnel the area with the cannula off suction.<br>Aspiration: suction-assisted lipectomy of the treatment area.<br>Fat equalization: tunnel the treated area with the cannula off suction to equalize uneven areas of the remaining fat layer.",
    janis="Donor-site contour irregularities are minimized by using the S.A.F.E. technique. [Janis Ch. 107]<br>" + FIG1073,
    addl="Landmark: Wall S Jr. SAFE circumferential liposuction with abdominoplasty. Clin Plast Surg. 2010;37(3):485-501.",
    tags=(G49, J107, G75, LM)))

# ---------------------------------------------------------------- processing
R.append(row(
    "The greatest area of debate in autologous fat grafting is which {{c1::processing}} technique yields the greatest cell viability for graft take.",
    grabb="The area of greatest debate in autologous fat grafting is regarding which adipose tissue processing technique yields the greatest cell viability for future graft take. [Grabb Ch. 49]",
    tags=(G49, J107)))

R.append(row(
    "The goal of fat processing is to remove impurities from harvest: {{c1::infiltrate, blood, cellular debris}}, and {{c2::oil}} from ruptured fat cells.",
    grabb="The overarching goal is to remove impurities caused by harvest, including infiltrate, blood, cellular debris, or oil from ruptured fat cells. [Grabb Ch. 49]",
    tags=(G49, J107)))

R.append(row(
    "Published fat processing methods include {{c1::gravity separation}} (decantation), {{c1::washing}}, {{c1::filtration}}, and {{c1::centrifugation}}.",
    grabb="A myriad of methods have been published and compared, including gravity separation (also known as decantation or sedimentation), washing, filtration, and centrifugation. [Grabb Ch. 49]",
    janis="Three methods: centrifugation, washing, or sedimentation. All three techniques have generally shown equivalent results, although there are individual studies that can show discrepant results. [Janis Ch. 107]",
    tags=GJM))

R.append(row(
    "Surveys of plastic surgeons show the most popular fat processing technique is {{c1::decantation}}, followed by {{c2::centrifugation}}.",
    grabb="Surveys of plastic surgeons have shown the most popular technique to be decantation, in which lipoaspirate is separated into its major components via gravity, followed by centrifugation, popularized by Dr. Coleman. [Grabb Ch. 49]",
    tags=(G49, J107)))

R.append(row(
    "The current Coleman processing technique centrifuges 10-mL syringes at {{c1::3000 rpm}} for {{c2::2 minutes}}, targeting a gravitational force of {{c3::1286 g}}.",
    extra="[GRABB: 3000 rpm for 2 minutes, ~1286 g; JANIS: 3000 rpm for 3 minutes (ideal 1500-3000 rpm for 2-3 minutes); MICHIGAN: 3000 rpm or 1300 G for 3 minutes - the spin time differs between texts]",
    grabb="The lipoaspirate is placed in a centrifuge via 10-mL syringes and run at 3000 rpm for 2 minutes, which aims for a gravitational force of 1286 g. [Grabb Ch. 49]",
    janis="Syringe is centrifuged at approximately 3,000 rpm for 3 minutes. Ideal centrifugation is approximately 1,500 to 3,000 rpm for 2 to 3 minutes. [Janis Ch. 107]",
    mich="Adipose tissue centrifuged at 3,000 rpm or 1300G for 3 minutes (though different providers use different settings). [Michigan Ch. 9]",
    tags=GJM))

R.append(row(
    "{{c1::Kurita}} (2008) found a centrifugation force of {{c2::1200 g}} optimal, with improved engraftment and higher concentrations of progenitor cells and angiogenesis factors.",
    grabb="This force was determined to be optimal in a study by Kurita et al in 2008, which showed improved engraftment and higher concentrations of progenitor cells and angiogenesis factors at 1200 g. [Grabb Ch. 49]",
    addl="Landmark: Kurita M, Matsumoto D, Shigeura T, et al. Influences of centrifugation on cells and tissues in liposuction aspirates: optimized centrifugation for lipotransfer and cell isolation. Plast Reconstr Surg. 2008;121(3):1033-1041. (PMID 18317153)",
    tags=(G49, LM)))

R.append(row(
    "After centrifugation the lipoaspirate separates into three layers: {{c1::oil}} on top, {{c2::adipose tissue}} in the middle, and {{c3::blood, water, and lidocaine}} below.",
    janis="The harvested material is now separated into three layers: 1. upper layer: oil from ruptured fat cells; 2. middle layer: parcels of adipose tissue; 3. lower layer: blood, water, lidocaine. [Janis Ch. 107]",
    grabb="Once the syringe contents have separated, the aqueous layer is drained from the Luer lock end and the top layer of excess oil is wicked away with cotton gauze. [Grabb Ch. 49]",
    tags=GJM))

R.append(row(
    "The most viable adipose cells are consistently found at the {{c1::bottom}} of the {{c2::fat}} layer after centrifugation.",
    janis="Most viable adipose cells are consistently found at bottom of the fat layer. [Janis Ch. 107]",
    tags=(G49, J107)))

R.append(row(
    "After {{c1::2 to 3 minutes}} of centrifugation no further separation occurs, and further spinning causes {{c2::fat cell destruction}}.",
    janis="After 2 to 3 minutes, no further separation occurs, and fat cell destruction takes place. [Janis Ch. 107]",
    tags=(G49, J107)))

R.append(row(
    "During Coleman refinement, exposure to {{c1::air}} is minimized to prevent {{c2::desiccation}} and fat cell lysis.",
    janis="Exposure to air is minimized to prevent desiccation and fat cell lysis. [Janis Ch. 107]",
    tags=(G49, J107)))

R.append(row(
    "The standard filtration method for fat processing is the {{c1::cotton gauze rolling}} method, which isolates fat from the supernatant of tumescent, oil, and blood.",
    grabb="The standard being the cotton gauze rolling method. In this method, the lipoaspirate is poured onto cotton gauze and rolled out until the fat component is isolated from the supernatant component (ie, tumescent, oil, and blood). [Grabb Ch. 49]",
    janis="Cotton-gauze rolling: low trauma method; the fat is gently rolled and kneaded along the gauze with an instrument handle for 5 minutes. Aqueous and oil layers are removed nearly completely, but the stromal component is largely retained. [Janis Ch. 107]",
    tags=(G49, J107)))

R.append(row(
    "Cotton-gauze rolling retains the {{c1::stromal}} component and has been reported to give the {{c2::highest}} graft retention in vivo.",
    janis="Reported as having the highest graft retention in vivo. [Janis Ch. 107]",
    addl="Landmark: Canizares O Jr, Thomson JE, Allen RJ Jr, et al. The effect of processing technique on fat graft survival. Plast Reconstr Surg. 2017;140(5):933-943.",
    tags=(G49, J107, LM)))

R.append(row(
    "Sedimentation is the {{c1::least traumatic}} fat processing method but can take up to {{c2::1 hour}}.",
    janis="Sedimentation, decantation, and straining: least traumatic method; harvested tissue allowed to sediment in the harvest syringe; can take up to 1 hour. [Janis Ch. 107]",
    tags=(G49, J107)))

R.append(row(
    "Closed-system automated fat processing pairs {{c1::filtration}} with {{c2::washing}} using normal saline or lactated Ringer solution to remove nonviable cells and contaminants.",
    grabb="These systems often pair filtration with a washing technique, which instills normal saline or lactated Ringer solution to assist with removal of nonviable cells and contaminants. [Grabb Ch. 49]",
    janis="Washing solution options are normal saline, 5% glucose, lactated Ringer's, or sterile water. [Janis Ch. 107]",
    tags=(G49, J107)))

R.append(row(
    "In fat processing, {{c1::passive}} washing instills fluid and then filters, whereas {{c2::active}} washing uses a spinning handle to mix the lipoaspirate with the instilled fluid.",
    grabb="Passive washing entails instilling fluid and then filtering, versus active washing, which uses a spinning handle to mix the lipoaspirate with the instilled fluid. [Grabb Ch. 49]",
    tags=(G49,)))

R.append(row(
    "{{c1::Hanson}} (2022) randomized passive washing, active washing, and Coleman centrifugation and found {{c2::no significant difference}} in complications or fat necrosis.",
    extra="Also no difference in the need for additional fat grafting procedures.",
    grabb="A prospective, randomized trial by Hanson et al compared clinical outcomes of fat graft processing utilizing two commonly used closed system filtration techniques with those of the Coleman centrifugation technique. The study found no significant difference in complications, fat necrosis, or need for additional fat grafting procedures. [Grabb Ch. 49]",
    addl="Landmark: Hanson SE, Garvey PB, Chang EI, et al. A prospective, randomized comparison of clinical outcomes with different processing techniques in autologous fat grafting. Plast Reconstr Surg. 2022;150(5):955-962. (PMID 35994347)",
    tags=(G49, LM)))

R.append(row(
    "The osmotic gradient created by the washing solution may itself affect {{c1::adipocyte viability}}.",
    janis="Osmotic gradient created by the washing solution may affect adipocyte viability. [Janis Ch. 107]",
    tags=(G49, J107)))

R.append(row(
    "Harvested fat should be injected {{c1::as soon as possible}} after harvest and processing.",
    grabb="Studies have shown that harvested fat should be injected as soon after harvest and processing as possible. [Grabb Ch. 49]",
    janis="At room temperature, aspirated fat should be transplanted as quickly as possible. [Janis Ch. 107]",
    extra="[In-service] Grafting soon after harvest is the single listed factor most likely to increase fat grafting success.",
    tags=(G49, J107, BR)))

# ---------------------------------------------------------------- storage
R.append(row(
    "Fat cells begin to degenerate rapidly at {{c1::4 hours}} after harvest at room temperature.",
    janis="Fat cells begin to degenerate rapidly at 4 hours after harvest. [Janis Ch. 107]",
    extra="[In-service] There may be complete loss of stem cell viability by 4 hours at room temperature and 24 hours at 4 degrees C.",
    addl="Landmark: Matsumoto D, Shigeura T, Sato K, et al. Influences of preservation at various temperatures on liposuction aspirates. Plast Reconstr Surg. 2007;120(6):1510-1517. (PMID 18040181)",
    tags=(G49, J107, BR, LM)))

R.append(row(
    "Tissue viability drops significantly with {{c1::cryopreservation}}, and adipose-derived stem cell yield is significantly {{c2::less}} in cryopreserved than in fresh fat.",
    janis="Tissue viability drops significantly with cryopreservation. Adipose-derived stem cell yield is significantly less in cryopreserved fat than that obtained from fresh fat. [Janis Ch. 107]",
    tags=(G49, J107)))

R.append(row(
    "Adding a {{c1::cryopreservative}} agent to improve adipocyte viability is controversial because most agents are {{c2::cytotoxic}}.",
    janis="Addition of a cryopreservative agent to improve adipocyte viability is controversial: most agents are cytotoxic; effect on metabolic activity is variable. [Janis Ch. 107]",
    tags=(G49, J107)))

# ---------------------------------------------------------------- FDA
R.append(row(
    "Mechanical disruption by {{c1::emulsification}} with filtration produces a purer, thinner graft termed {{c2::microfat}} or {{c2::nanofat}}.",
    grabb="Mechanical disruption via emulsification with filtration isolates a purer, thinner graft for treatment of recipient sites with minimal space to accept fat grafting, particularly in the face. Termed \"microfat\" or \"nanofat,\" this isolated stromal vascular cell layer qualifies under FDA guidelines. [Grabb Ch. 49]",
    tags=(G49, J107)))

R.append(row(
    "Nanofat is used where the recipient site has {{c1::minimal space}} to accept fat grafting, particularly in the {{c2::face}}.",
    grabb="Mechanical disruption via emulsification with filtration isolates a purer, thinner graft for treatment of recipient sites with minimal space to accept fat grafting, particularly in the face. [Grabb Ch. 49]",
    addl="Landmark: Tonnard P, Verpaele A, Carvas M. Fat grafting for facial rejuvenation with nanofat grafts. Clin Plast Surg. 2020;47(1):53-62.",
    tags=(G49, LM)))

R.append(row(
    "{{c1::Cell-assisted lipotransfer}}, in which the stromal vascular layer is isolated {{c2::enzymatically}} and mixed with fat, is FDA-classified as excessive manipulation.",
    grabb="Other newer treatments, such as cell-assisted lipotransfer, in which the stromal vascular layer is isolated by enzymatic treatment and mixed with fat for transfer, are considered excessive manipulation. [Grabb Ch. 49]",
    extra="Mechanically emulsified microfat/nanofat qualifies under FDA guidelines; enzymatically isolated SVF does not.",
    tags=(G49, J107)))

emit(R, OUT)
