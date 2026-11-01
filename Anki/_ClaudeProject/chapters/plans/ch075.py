import sys, os; sys.path.insert(0, os.path.expanduser("~/mnt/Anki/_ClaudeProject/scripts")); import upd
SOURCES = ["Grabb ch75", "ISE Cosmetic liposuction abdominoplasty deck (2010-2024)", "Hoppe in-service review: Cosmetic lipo/abdominoplasty"]
G = " [Grabb Ch. 75]"; I = " [ASPS in-service rationale]"; H = " [Hoppe in-service review]"
XT = {}
BC = "!!PSU::Board.Recall::Body.Contouring"
def fig(n, cap, w=420): return f'Figure {n}. {cap}<br><img src="GrabbSmith9_ch75_fig{n}.png" style="width: {w}px;">'
F1 = fig("75.1", "Zones of adherence, where the superficial subcutaneous plane is adherent to the underlying muscle fascia: lateral gluteal depression, gluteal crease, distal posterior thigh, middle medial thigh, and inferolateral iliotibial tract.", 460)
F5 = fig("75.5", "A vertical ellipse is designed to correct the rectus diastasis. The marks are lateral to the medial border of the rectus muscle to allow simultaneous correction of the stretching of the rectus muscle itself.", 380)

NEW = [
# ---------------- liposuction
dict(t="Liposuction has little ability to {{c1::tighten skin}} and no effect on muscle laxity.",
     g="Although patients may express a desire to avoid scars, liposuction alone can only remove fatty tissue and has a modest effect on skin tightening and no effect on muscle tightening."+G,
     a="Liposuction alone may actually worsen the degree of skin laxity by deflating fat compartments or disrupting musculocutaneous suspensory fasciae."+I),
dict(t="Before abdominal liposuction the abdominal wall is examined for {{c1::hernias}}, to avoid cannula entry into the peritoneal cavity.",
     g="The abdominal wall is assessed for hernias. Inadvertent entry of the cannula into a hernia sac or the peritoneal cavity can have disastrous results."+G),
dict(t="The zone of adherence that is completely avoided in liposuction to preserve buttock shape is the {{c1::gluteal crease}}.",
     g="The gluteal crease is completely avoided to preserve buttock shape."+G+"<br>"+F1),
dict(t="During liposuction of the outer thigh, the zone of adherence that must be respected is the {{c1::lateral gluteal depression}}.",
     a="The lateral gluteal depression is just superior to the outer lateral thigh and attention to that zone is important when performing liposuction along the outer thigh area."+I+"<br>"+F1, tags=[BC]),
dict(t="The superficial abdominal fat layer lies 1 to 2 mm below the dermis and is {{c1::dense with numerous septations}}, whereas the deep layer is loose and areolar.",
     a="The superficial adipose layer is located 1 to 2 mm below the dermis and is dense and compact with numerous septations. The deep adipose layer is loose and areolar with few septa."+I),
dict(t="Large-volume liposuction is typically performed in a {{c1::hospital}} setting, with possible overnight monitoring.",
     g="Typically these procedures should be performed in a hospital setting as opposed to an outpatient surgery center with intravenous fluid replacement and possibly overnight monitoring."+G,
     a="Patients undergoing \"large volume\" liposuction are often considered for overnight observation as an inpatient admission."+I),
dict(t="With superwet or tumescent technique, blood loss is about {{c1::1%}} of the lipoaspirate volume.",
     g="Most procedures use a superwet or tumescent solution to keep blood loss approximately 1% of the lipoaspirate volume."+G,
     a="The best estimate of blood loss during either superwet or tumescent technique liposuction is 1% of the lipoaspirate."+I, tags=[BC]),
dict(t="The liposuction endpoint is judged by palpation, visualization, and change of the lipoaspirate to a {{c1::bloodier}} color.",
     g="The endpoint is determined by palpation, visualization, and change of the lipoaspirate to a bloodier concentration."+G),
dict(t="The most serious complications of liposuction are {{c1::venous thromboembolism}} and cannula injury to the {{c2::peritoneal organs}}.",
     g="The most serious potential complications include VTE and injury to the peritoneal organs from the liposuction cannula traversing through the abdominal wall or from an unsuspected hernia."+G),
dict(t="The leading cause of death after liposuction is {{c1::pulmonary embolism}}.",
     a="In one survey of board-certified plastic surgeons, PE was found to be the leading cause of death following liposuction."+I, tags=[BC]),
dict(t="Death after isolated liposuction is about 1 in 47,000 and rises to about {{c1::1 in 3,300}} when combined with abdominoplasty.",
     a="Death associated with isolated lipoplasty is rare (0.0021%, or one per 47,415), but mortality increases significantly when lipoplasty is combined with other procedures. When combined with non-abdominoplasty procedures, lipoplasty mortality increases to one per 7314; when combined with abdominoplasty, with or without other procedures, the lipoplasty mortality increases to one per 3281."+I, tags=[BC]),
dict(t="Contour irregularity, the most common complication of liposuction, occurs in about {{c1::20%}} of cases.",
     a="Contour irregularity is reported to occur in 20% of cases and is the most common complication in liposuction."+I, tags=[BC]),
dict(t="Mortality of fat embolism syndrome after liposuction is about {{c1::10 to 15%}}.", x="clinical examination is the gold standard for diagnosis",
     a="A known risk of liposuction is fat embolism syndrome (FES), and clinical examination remains the gold standard for diagnosis. Overall mortality from FES after liposuction is approximately 10 to 15%."+I),
dict(t="Only about {{c1::10 to 30%}} of the local anesthetic in wetting solution is removed in the lipoaspirate.", x="most tumescent solution stays in the body",
     a="Studies have shown that between approximately 10 and 30% of local anesthetic is present in the aspirate, and one study showed that a mean of 9.8% of wetting solution was removed. The knowledge that the majority of tumescent solution remains in vivo is important because lidocaine toxicity is a risk after tumescent liposuction."+I+"<br>70% of infiltrate remains in body in superwet technique"+H, tags=[BC]),
dict(t="In large-volume liposuction, lidocaine toxicity risk is lowered by reducing the lidocaine concentration or by using the {{c1::superwet}} technique.", x="instead of tumescent",
     a="According to the ASPS Safety Committee Advisory on Liposuction, two options are available to decrease the risk of lidocaine toxicity in large-volume liposuction cases: 1) decrease the concentration of lidocaine in the wetting solution; and 2) use smaller volumes of infiltrate by applying the superwet technique (1:1 ratio of infiltrate: lipoaspirate) rather than the tumescent technique."+I, tags=[BC]),
dict(t="The pressure and rate of infusion of wetting solution {{c1::do not}} affect the rate of lidocaine absorption.",
     a="The pressure and rate of infusion of the wetting solution do not affect the rate of lidocaine absorption."+I),
dict(t="The main advantage of ultrasound-assisted over suction-assisted liposuction is less {{c1::surgeon fatigue}}.", x="also helps in fibrous or scarred areas",
     a="The main advantage of ultrasound-assisted liposuction over suction-assisted liposuction is less surgeon fatigue. The main advantage of this is to decrease surgeon fatigue from the repetitive arm movements and also to help break apart the fat in fibrous areas or areas of scar from prior procedures."+I, tags=[BC]),
dict(t="Ultrasound-assisted liposuction carries a higher risk of {{c1::seroma}}, {{c1::thermal injury}} and neurapraxia.",
     a="Internal ultrasound-assisted lipoplasty (UAL) has been associated with an increased incidence of seroma formation, tissue damage, and thermal damage, as well as neurapraxia."+I+"<br>UAL has higher risk of seroma, thermal damage, neuropraxia"+H, tags=[BC]),
dict(t="In a randomized trial, the only measured benefit of laser-assisted over suction-assisted liposuction was less {{c1::postoperative pain}}.",
     a="No significant difference was noted between the two groups with respect to cosmetic outcome, ecchymosis, edema, skin retraction, or surgical time. The only measured potential benefit of the laser-assisted technique was an overall decrease in postoperative pain."+I),
dict(t="By Poiseuille's law, flow through a liposuction cannula is proportional to the radius to the {{c1::fourth}} power.",
     a="Poiseuille's law governs the flow of liquids through a tube. Flow is related to the radius of the tube to the fourth power. Doubling the radius of a tube increasing flow by a factor of 16."+I),
dict(t="After liposuction or abdominoplasty, fat {{c1::does not}} reaccumulate in untreated areas if the patient stays calorically neutral.",
     a="This evidence contradicts the commonly held notion (mostly by the lay public) that removal of fat in one location leads to \"return\" of fat in another."+I),
# ---------------- noninvasive
dict(t="Cryolipolysis destroys adipocytes by cold-induced {{c1::apoptosis}}, with damaged cells cleared within about 3 months.",
     a="Exposure of adipose cells to below normal temperatures results in apoptosis-mediated cell death. Adipose cells are more susceptible to thermal reduction as compared with adjacent tissue. The subsequent inflammatory response results in the removal of damaged adipose cells within 3 months."+I, tags=[BC]),
dict(t="The most common complication of cryolipolysis is {{c1::hypoesthesia}} of the treated area, which resolves within 6 months.",
     a="The most common complication following cryolipolysis is hypoesthesia or decreased sensation of the treated areas, which resolves within 6 months."+I, tags=[BC]),
dict(t="Localized fat hypertrophy in an area treated months earlier with cryolipolysis is {{c1::paradoxical adipose hyperplasia}}.",
     a="Paradoxical adipose hyperplasia (PAH) is a known complication of cryolipolysis and is usually characterized by localized hypertrophy of fat in a treated area."+I, tags=[BC]),
dict(t="Risk factors for paradoxical adipose hyperplasia include {{c1::male}} sex, a {{c2::large}} applicator, Hispanic background and abdominal treatment.",
     a="Known risk factors include: use of a large applicator, male sex, Hispanic background, and abdominal location of treatment. Age has not been shown to be a factor in the development of PAH."+I, tags=[BC]),
dict(t="Paradoxical adipose hyperplasia is treated with {{c1::power-assisted liposuction}} after waiting {{c2::6 to 9 months}} for the area to soften.",
     a="The treatment for PAH is power-assisted liposuction once the affected area has softened, which normally occurs 6 to 9 months after the initial cryolipolysis procedure."+I, tags=[BC]),
# ---------------- abdominoplasty anatomy and nerves
dict(t="Liposuction of the {{c1::central supraumbilical}} abdominoplasty flap is most likely to cause skin necrosis.", x="zone I; flanks and upper lateral abdomen are safe zones",
     a="Liposuction with abdominoplasty of the central abdomen, zone I, is associated with the highest rate of skin necrosis. “Safe zones” include the flanks and upper lateral abdomen."+I,
     g="Liposuction may be performed concurrently with an abdominoplasty; however, caution must be exercised with central liposuction and traditional abdominoplasty with full undermining as this may lead to wound healing problems and skin necrosis."+G, tags=[BC]),
dict(t="A preexisting {{c1::right subcostal}} scar is the incision most likely to cause wound healing problems in abdominoplasty.",
     a="Right subcostal incision most likely to lead to wound healing issues in abdominoplasty"+H, tags=[BC]),
dict(t="Skin necrosis after abdominoplasty is most common in the {{c1::suprapubic}} region.",
     a="Skin necrosis most common in suprapubic region following abdominoplasty"+H, tags=[BC]),
dict(t="The lateral femoral cutaneous nerve passes through the inguinal ligament about {{c1::1 cm medial}} to the anterior superior iliac spine.", x="injured in about 1.36% of abdominoplasties",
     g="Lateral femoral cutaneous: Passes through inguinal ligament 1 cm medial to ASIS. Numbness/pain along anterolateral thigh. (Table 75.2)"+G,
     a="In a review of the literature by Ducic et al., the lateral femoral cutaneous nerve (LFCN) was the nerve most commonly injured after abdominoplasty, with the pooled risk calculated for injury to the LFCN being 1.36% (n = 28/2061 patients). The LFCN is best protected by understanding the relationship with the anterior superior iliac spine (ASIS) and by leaving a swath of undissected loose areolar tissue covering this region."+I, tags=[BC]),
dict(t="Ilioinguinal nerve injury in abdominoplasty causes numbness of the {{c1::medial thigh}} and the scrotum or labia.",
     g="Ilioinguinal: Lateral aspect of low horizontal incision near inguinal ligament. Numbness along the medial thigh and scrotum/labia. (Table 75.2)"+G),
dict(t="Iliohypogastric nerve injury in abdominoplasty causes numbness or pain along the {{c1::inguinal crease}} and lateral gluteal region.",
     g="Iliohypogastric: Lateral aspect of low horizontal incision near inguinal ligament. Numbness/pain along the inguinal crease and lateral gluteal region. (Table 75.2)"+G),
dict(t="Suspected nerve injury after abdominoplasty is confirmed with a diagnostic {{c1::local anesthetic nerve block}}.",
     a="If a nerve injury is suspected, the diagnosis can be confirmed by injection of local anesthetic just proximal to the location of the pain or Tinel sign."+I+"<br>If suspected nerve injury after abdominoplasty -> lidocaine nerve block to diagnose"+H, tags=[BC]),
dict(t="After abdominoplasty, sensation is most decreased in the {{c1::infraumbilical}} region of the flap.", x="anterior cutaneous branches of intercostal nerves 6 to 12 are severed",
     a="The anterior cutaneous nerves perforate the anterior rectus sheath and are severed during the undermining of the abdominal flap during abdominoplasty. The hypogastric or infraumbilical region becomes the distal-most point for sensory innervation from the surrounding intact lateral cutaneous branches of the intercostal nerves that innervate the lateral anterior abdominal wall."+I),
# ---------------- abdominoplasty technique
dict(t="The lower abdominoplasty incision is marked {{c1::5 to 7 cm}} cephalad to the vulvar commissure.",
     g="The inferior incision is marked 5 to 7 cm cephalad to the vulva commissure and curves gently cephalad laterally."+G,
     a="Optimal aesthetic outcome for Mons in abdominoplasty achieved with incision 5cm above vulva"+H, tags=[BC]),
dict(t="Combined body contouring procedures are typically limited to about {{c1::7 hours}} of operative time.",
     g="Combined surgery may be considered and is typically limited to approximately 7 hours duration."+G),
dict(t="A {{c1::mini}} abdominoplasty suits lower abdominal skin excess with minimal upper abdominal excess and minimal abdominal wall deformity.",
     g="A mini abdominoplasty is chosen for patients most concerned with skin excess of the lower abdomen but with minimal upper abdominal excess and minimal abdominal wall deformity."+G,
     a="Miniabdominoplasty fails to include supraumbilical skin tensioning."+I),
dict(t="An {{c1::umbilical float}} abdominoplasty suits mild to moderate skin excess with full-length rectus diastasis.", x="stalk divided and reattached in place or 1 to 3 cm lower",
     g="An umbilical float abdominoplasty is suited for patients with mild to moderate skin excess and full-length rectus diastasis. The stalk is divided to allow access to abdominal wall repair. Once the repair is complete the umbilical stalk is sutured back down to the abdominal wall in its previous location or 1 to 3 cm lower."+G),
dict(t="In an umbilical float abdominoplasty, at least {{c1::8 cm}} of skin is left between the base of the umbilicus and the incision.",
     g="Furthermore, it is generally advised to leave at least 8 cm of skin between the base of the umbilicus and the incision."+G),
dict(t="In traditional abdominoplasty, undermining extends to the xiphoid and rib cage, leaving some {{c1::fat on the fascia}} to help prevent seroma.",
     g="A low transverse incision is made with wide undermining to the xiphoid process and rib cage. Care is taken to leave some fat on the fascia to help prevent seroma formation."+G),
dict(t="Rectus diastasis plication marks are placed {{c1::lateral}} to the medial rectus border, to also correct stretch of the muscle itself.",
     g="The marks should be made lateral to the medial edge of the rectus border to allow correction of both the diastasis and the rectus muscle stretch."+G+"<br>"+F5),
dict(t="In lipoabdominoplasty, undermining is limited to the {{c1::central upper abdomen}} to preserve the skin blood supply.",
     g="This variation involves full upper abdominal liposuction. To preserve the skin blood supply, undermining is typically limited to the central upper abdomen with enough space for rectus diastasis correction."+G),
dict(t="A {{c1::fleur-de-lis}} abdominoplasty adds a vertical ellipse excision and suits a double pannus of the upper and lower abdomen.", x="early reports had dehiscence at the T junction",
     g="A fleur-de-lis (FDL) abdominoplasty includes a traditional abdominoplasty with additional excision of a vertical ellipse. This approach is particularly beneficial for the patient with a double pannus of both the upper and lower abdomen. Early reports of the FDL approach had high rates of wound healing problems and dehiscence of the T junction."+G),
dict(t="The most common complication of abdominoplasty is {{c1::seroma}}.", x="[GRABB: a small area of delayed healing along the incision; ASPS in-service: seroma]",
     a="Seroma is the most common complication following abdominoplasty. Progressive tension sutures and/or use of drains have been shown to be effective in preventing this complication."+I,
     g="The most common complication after surgery is a small area of delayed healing along the incision."+G, tags=[BC]),
dict(t="A ballottable fluid collection after abdominoplasty is first treated with {{c1::needle aspiration}}.", x="often needs two to three aspirations",
     a="In this patient, a needle aspiration should be performed. It is not unusual for seroma to recur, and additional aspirations may be required on a weekly basis. The average seroma takes two to three aspirations to eradicate."+I+"<br>Needle aspiration most appropriate therapy for postop seroma"+H, tags=[BC]),
dict(t="Risk factors for seroma after abdominoplasty include BMI of 30 or more, concomitant {{c1::liposuction}} and large skin resections.", x="compression garments do not prevent seroma",
     a="Risk factors for increased seroma formation include BMI greater than or equal to 30, concomitant liposuction, large skin resections, and shear forces. Most plastic surgeons put their patients in compression garments postoperatively; however, studies have shown that garments do not prevent seromas."+I),
dict(t="A seroma that persists after repeated aspiration is treated with a percutaneous drain or {{c1::doxycycline}} sclerosis.",
     a="Doxycycline sclerosis is indicated when aspiration is unsuccessful or if the suction drains cannot be removed because of persistent high-volume output."+I+"<br>The most appropriate next management measure for this patient’s seroma is ultrasound-directed percutaneous closed suction drain placement."+I),
dict(t="The most serious complications of abdominoplasty are {{c1::pulmonary embolism}} and fat embolus.",
     g="The most serious complication that could occur includes either DVT/pulmonary embolism (PE) or fat embolus."+G),
dict(t="In accredited ambulatory surgery facilities, the procedure most often associated with death from pulmonary embolism is {{c1::abdominoplasty}}.",
     a="Abdominoplasty is the procedure associated most frequently with postoperative mortality from a pulmonary embolism in an ASC. Twelve of the 13 pulmonary embolism deaths were associated with abdominoplasty alone or in conjunction with another procedure."+I, tags=[BC]),
dict(t="The average risk of venous thromboembolism after abdominoplasty is about {{c1::1%}}.",
     a="It is, however, well-known that abdominoplasty has a higher risk for VTE events compared with other procedures. Though the specific rates of VTE vary per study, the average risk is about 1%."+I),
dict(t="On the 2005 Caprini scale, a family history of thrombosis or a personal history of venous thromboembolism scores {{c1::3}} points.",
     a="On the basis of this scale, the patient's family history of thrombosis contributes three points to her overall Caprini score."+I+"<br>In this patient, the highest Caprini risk factor is the history of a VTE, which carries a score of 3."+I, tags=[BC]),
dict(t="On the 2005 Caprini scale, major surgery longer than {{c1::45 minutes}} scores 2 points.", x="age, BMI and contraceptive use score 1 each",
     a="Abdominoplasty would be considered a major surgery since the time for surgery is longer than 45 minutes. As a result, this would contribute two points to the patient's Caprini score. The patient's age, BMI, and use of birth control pills each contribute 1 point to her score."+I, tags=[BC]),
dict(t="Maintaining intraoperative {{c1::normothermia}} reduces surgical site infection and bleeding in body contouring.",
     a="There is a significant and growing body of evidence showing that normal body temperature during surgery specifically reduces the likelihood of surgical site infections and reduces the risk of bleeding."+I, tags=[BC]),
dict(t="Abdominoplasty alone has a major complication rate of about {{c1::3%}}, which rises with each combined procedure.",
     a="In particular, abdominoplasty alone had a complication rate of 3.1%. / Abdominoplasty combined with liposuction – 3.8% / Abdominoplasty combined with a breast procedure – 4.3% / Abdominoplasty combined with a breast procedure and liposuction – 4.6%"+I),
# ---------------- belt lipectomy and massive weight loss
dict(t="A belt lipectomy combines an abdominoplasty, a {{c1::lateral thigh lift}} and a {{c1::buttock lift}} to treat circumferential skin excess.",
     g="A belt lipectomy, or lower body lift, addresses circumferential skin excess of the torso. It includes an abdominoplasty, lateral thigh lift, and buttock lift."+G),
dict(t="Before a belt lipectomy, weight should be stable for {{c1::3 to 6 months}}, with BMI typically below 37 to 38.",
     g="The patient should achieve a stable weight for 3 to 6 months with a body mass index (BMI) typically less than 37 to 38."+G,
     a="Thus, most recommendations call for waiting until patients are 12 to 18 months out from their bariatric surgery and at a stable weight for 3 to 6 months."+I, tags=[BC]),
dict(t="Body contouring is delayed until at least {{c1::12 to 18 months}} after bariatric surgery.",
     a="After bariatric surgery, patients can continue to lose weight as a result of the surgical procedure for approximately 2 years. Thus, most recommendations call for waiting until patients are 12 to 18 months out from their bariatric surgery and at a stable weight for 3 to 6 months."+I, tags=[BC]),
dict(t="The most common nutrient deficiency after massive weight loss is {{c1::iron}}, and it is corrected before body contouring.", x="microcytic anemia",
     g="Iron deficiency is the most common nutrient deficiency following massive weight loss. The most common manifestation of iron deficiency is in a microcytic anemia. Although transfusions before or after surgery can be done, iron deficiency should be corrected prior to surgery in an otherwise healthy young woman and may obviate the need for transfusions."+G,
     a="Iron deficiency occurs in 30 to 50% of post-bariatric patients despite a recommended daily multivitamin."+I, tags=[BC]),
dict(t="Confusion and lethargy after bariatric surgery or body contouring suggest {{c1::thiamine}} deficiency, which can progress to Wernicke encephalopathy.",
     a="Thiamine deficiency is most often identified shortly after bariatric surgery but can be diagnosed later. Some patients can develop Wernicke-Korsakoff encephalopathy (WKE)."+I+"<br>B1 deficiency may be seen in post-bariatric patients -> manifest as Wernicke encephalopathy"+H, tags=[BC]),
dict(t="Massive weight loss patients need at least {{c1::60 to 100 g}} of protein daily to avoid delayed wound healing.",
     a="Studies have indicated that a minimum of 60 to 100 g daily of protein is necessary to prevent malnutrition and avoid delayed wound healing in such patients."+I),
dict(t="Weight loss by {{c1::gastric bypass}} is associated with more complications after body contouring than other weight loss methods.",
     a="Weight loss via gastric bypass has been shown to be associated with higher rates of surgical complications following body contouring than other weight loss methods."+I),
dict(t="In body contouring patients, {{c1::male}} sex is an independent risk factor for hematoma and seroma.",
     a="Male gender is an increased risk factor for hematoma and seroma in body contouring patients, independent of hypertension."+I),
dict(t="Because a lower body lift flattens the buttocks, central tissue may be preserved for gluteal {{c1::autoaugmentation}}.",
     g="Because a lower body lift has a flattening effect of the buttocks, consideration is given for retention of autologous tissue centrally."+G,
     a="Gluteal augmentation in massive weight loss patients best performed with autologous tissue"+H, tags=[BC]),
dict(t="In a lower body lift, release of the {{c1::lateral gluteal depression}} zone of adherence best allows advancement of the flaps.", x="releasing the gluteal crease would blunt it",
     a="Continuous or discontinuous release of the lateral gluteal depression would be the most effective in allowing the advancement of the flaps in a lower body lift. Though the gluteal crease is in proximity of the flaps, release here would undesirably blunt this crease."+I+"<br>"+F1, tags=[BC]),
dict(t="After a lower body lift, drains are removed when output falls below {{c1::30 mL}} per day.",
     g="Drains are removed when output is less than 30 mL/d."+G),
dict(t="Medicare criteria for panniculectomy include a pannus hanging below the {{c1::pubis}} and intertrigo persisting for {{c2::3 months}} despite therapy.", x="stable weight 6 months, 18 months after gastric bypass",
     a="Medically necessary criteria for Medicare approval of abdominal lipectomy/panniculectomy include: / Inability to walk normally / Chronic pain and ulceration created by the abdominal skin fold / When the panniculus hangs below the level of the pubis / Intertrigo of the pannus that is persistent or recurrent over a 3-month period while receiving appropriate medical therapy / Stable weight for at least 6 months and 18 months after gastric bypass surgery"+I),
# ---------------- brachioplasty in-service items
dict(t="The nerve most often injured in brachioplasty is the {{c1::medial antebrachial cutaneous}} nerve.", x="pierces the deep fascia about 14 cm proximal to the medial epicondyle",
     a="The most likely nerve to be injured is the medial antebrachial cutaneous nerve. It perforates the antebrachial fascia at a fairly constant distance of 14 cm proximal to the medial epicondyle, putting it at a greater risk of injury than either the ulnar or median nerves, both of which lie deep to the brachial fascia."+I, tags=[BC]),
dict(t="In brachioplasty the medial antebrachial cutaneous nerve is protected by leaving a {{c1::1 cm}} cuff of fat on the deep fascia.", x="travels with the basilic vein",
     a="Distal to the axilla, the MABC nerve travels with the basilic vein. The recommended technique to protect the medial antebrachial cutaneous (MABC) nerve is to leave a 1-cm cuff of fat overlying the deep fascia. A smaller cuff is inadequate to protect the nerves"+I, tags=[BC]),
]

LFCN_A = "In several studies of complications of abdominoplasty, the most common nerve injury was to the lateral femoral cutaneous nerve. Symptoms include anterior and lateral thigh burning, tingling, and/or numbness that increase with standing, walking, or hip extension." + I
UPD = {
 "HSHMCHGNYC": dict(add=dict(g=F1, a="The key element to avoid postoperative deformities in liposuction is avoiding the zones of adherence. These are zones where the superficial fascial system sends elements through the deep compartment attaching to the investing fascia of the underlying musculature."+I)),
 "m(Gw4utV}E": dict(add=dict(g=F1)),
 "xXRkar5fCT": dict(add=dict(g="Zones of adherence include the lateral gluteal depression, gluteal crease, distal posterior thigh, mid medial thigh, and inferolateral iliotibial tract."+G+"<br>"+F1)),
 "NRPJ[X<nY3": dict(add=dict(a=LFCN_A), tags_add=[BC]),
 "|!1EE4)Mn": dict(add=dict(a="Lipoaspirate volumes over 5000 mL are what are widely considered to define \"large volume\" liposuction."+I), tags_add=[BC]),
 "F2dDvl=r+S": dict(add=dict(a="Most common complication of liposuction in general is contour deformity"+H), tags_add=[BC]),
 "H}e9l;1CCK": dict(add=dict(a="The safe dosage of lidocaine in liposuction is 35 to 55 mg/kg. Peak lidocaine levels are reported to be 8 to 18 hours after infiltration."+I)),
 "kf+q/;<fF&": dict(add=dict(a="Peak plasma levels of lidocaine, when injected into fatty tissue, occur 10 to 14 hours after infiltration."+I)),
 "iq`-u6%EMi": dict(add=dict(a="Following abdominoplasty, elevation of the abdominal flap disrupts the blood supply from zones I and II, leaving the flap to be perfused by blood vessels from zone III."+I), tags_add=[BC]),
 "YZ5DbrpdXj": dict(add=dict(a="Fat embolism is a rare complication after liposuction that presents with three classical symptoms: respiratory distress, cerebral dysfunction, and petechial rash. Symptoms generally commence 24 to 72 hours after the liposuction procedure and require urgent evaluation and management."+I)),
 "aOgVX05lg3": dict(add=dict(a="Progressive tension sutures are placed from Scarpa’s fascia to the abdominal wall fascia. This helps close the dead space, minimize flap movement, and minimize seroma rate."+I,
                             g="If performing a drainless abdominoplasty, quilting sutures are placed to tack and advance the abdominal wall inferiorly."+G)),
 "pcFPsmif7q": dict(add=dict(a="A transversus abdominis plane (TAP) block is best performed between the internal oblique muscle and the transversus abdominis muscle, and it is often used during abdominoplasty surgery and abdominal wall reconstruction surgery."+I)),
 "x*V3>Z71Ef": dict(add=dict(g="Smoking must be discontinued for a minimum of 4 weeks before and after."+G)),
 "tixUvpQeJY": dict(add=dict(a="Originally, liposuction was performed without wetting solutions. However, this technique was associated with reported estimated blood loss of up to 45% of aspirate."+I)),
}
DUP_OK = ["The most common complication of abdominoplasty is seroma."]
NOTES = [
 "Most common abdominoplasty complication: Grabb ch75 says a small area of delayed healing along the incision, in-service rationales say seroma. The new card answers seroma and records the Grabb statement in Extra.",
 "Existing card s3s0TOk7dU already flags that Grabb prints 'deep superficial' for the zone I supply; unchanged. In-service rationale gives zone II as external iliac supply, Grabb gives superficial and deep circumflex iliac.",
 "Lidocaine in tumescent solution: in-service rationales quote both 35 mg/kg and 35 to 55 mg/kg; existing card keeps 55 mg/kg with the rationale attached.",
 "TAP block dermatomes: in-service rationales give T6 to L1 in one item and T7 to L1 in two others; existing card LhcC6N02v9 (T6 to L1) left unchanged.",
 "Cryolipolysis and two brachioplasty nerve cards come from the same in-service deck and are filed under this chapter tag because the user has no separate chapter for them; they are not in Grabb ch75.",
 "Hoppe fluid rule (IV fluid plus infiltrate equals twice the aspirate) was not carded: single unsourced line, not confirmed in Grabb or a rationale.",
 "Janis and Michigan body contouring chapters were not mined in this run.",
]

# =====================================================================================================
# FIGURE RERUN (Card Instructions v15, section U.9), 2026-10-21: figures and tables only. No new cards, no Text or Extra change.
# Kim's decisions 2026-10-21: figure rerun of ch 75 with the full proposed scope; the user's collection copy (Oct 20) is current.
# Grabb ch 74 (Principles of Plastic Surgery After Massive Weight Loss) has no cards and no figures of its own; its two tables
# bear on this chapter's massive-weight-loss cards, so ch 74 is taken into this scope (as Grabb ch 18 was for ch 19).
# =====================================================================================================
import re as _re, importlib, figrun
sys.path.insert(0, os.path.expanduser("~/mnt/Anki/_ClaudeProject/chapters/plans"))
import ch075_tables as TT; importlib.reload(TT)
SOURCES += ["2026-10-21 figure rerun: figures and tables read from the pages of Grabb ch74 and ch75, Janis ch118, ch120, ch122 (and Fig 127.1), Michigan ch33, Review of PRS ch30, PRS Essentials ch19, Neligan V2 ch25.2, 25.3, 27, 28, 31 to 34, Operative Techniques P5-12 to P5-16, Netter plate 529"]
TJ118 = upd.tag("janis", 118); TJ120 = upd.tag("janis", 120); TJ122 = upd.tag("janis", 122); TJ127 = upd.tag("janis", 127)
TM33 = upd.tag("michigan", 33); TRV30 = upd.tag("review", 30); TPE19 = upd.tag("prs", 19)
_OT = "!!PSU::Resources::Operative.Technique::Volume.III::Part.05::"
OT12 = _OT + "(012)_Abdominoplasty"; OT13 = _OT + "(013)_Abdominal_Panniculectomy"; OT14 = _OT + "(014)_Abdominal_Panniculectomy_in_Super_Obese_Patients"
OT15 = _OT + "(015)_Buttock_Lift"; OT16 = _OT + "(016)_Circumferential_Body_Lift"

K = {}
def _fig(cap, file, w=450): return f'{cap}<br><img src="{file}" style="width: {w}px;">'
def _k(key, col, cap, file, w=450, tags=()): K[key] = (col, _fig(cap, file, w), file, list(tags))
def _t(key, col, html, ident, tags=()): K[key] = (col, html, ident, list(tags))

# ---- tables
for _key, _col, _h, _id, _tg in [
    ("G741T", "g", TT.G741, "<b>Table 74.1.", []), ("G742T", "g", TT.G742, "<b>Table 74.2.", []), ("G752T", "g", TT.G752, "<b>Table 75.2.", []),
    ("J1181T", "j", TT.J1181, "<b>Table 118.1.", [TJ118]), ("J1182T", "j", TT.J1182, "<b>Table 118.2.", [TJ118]), ("J1183T", "j", TT.J1183, "<b>Table 118.3.", [TJ118]),
    ("J1201T", "j", TT.J1201, "<b>Table 120.1.", [TJ120]), ("J1221T", "j", TT.J1221, "<b>Table 122.1.", [TJ122]), ("J1222T", "j", TT.J1222, "<b>Table 122.2.", [TJ122]),
    ("J1223T", "j", TT.J1223, "<b>Table 122.3.", [TJ122]),
    ("N2521", "a", TT.N2521, "Neligan V2 Table 25.2.1.", []), ("N2522", "a", TT.N2522, "Neligan V2 Table 25.2.2.", []), ("N2523", "a", TT.N2523, "Neligan V2 Table 25.2.3.", []),
    ("N2524", "a", TT.N2524, "Neligan V2 Table 25.2.4.", []), ("N2525", "a", TT.N2525, "Neligan V2 Table 25.2.5.", []), ("N2526", "a", TT.N2526, "Neligan V2 Table 25.2.6.", []),
    ("N271", "a", TT.N271, "Neligan V2 Table 27.1.", []), ("N273", "a", TT.N273, "Neligan V2 Table 27.3.", []), ("N274", "a", TT.N274, "Neligan V2 Table 27.4.", []),
    ("N275", "a", TT.N275, "Neligan V2 Table 27.5.", []), ("N276", "a", TT.N276, "Neligan V2 Table 27.6.", []), ("N341", "a", TT.N341, "Neligan V2 Table 34.1.", []),
    ("PE1", "a", TT.PE1, "PRS Essentials Table 1.", [TPE19])]:
    _t(_key, _col, _h, _id, _tg)
# Grabb Table 75.1 as already typed on kjDWYSce7P (checked against p2557 again on 2026-10-21)
_T751 = '<b>Table 75.1. Commonly used wetting solution techniques.</b><br><table border="1" cellpadding="3" style="border-collapse:collapse;"><tr><th>Technique</th><th>Infiltrate Volume</th><th>Estimated Blood Loss (as % of Aspirate Volume)</th></tr><tr><td>Dry</td><td>No infiltrate</td><td>~20-40</td></tr><tr><td>Wet</td><td>200-300 mL/area</td><td>~25</td></tr><tr><td>Superwet</td><td>1 mL infiltrate: 1 mL aspirate</td><td>~1-4</td></tr><tr><td>Tumescent</td><td>To skin turgor 2-3 mL infiltrate: 1 mL aspirate</td><td>~1</td></tr></table><br><sup>a</sup>The essential difference among these techniques centers on the amount of solution infused into the tissue and the resultant blood loss with aspiration.'
_t("T751", "g", _T751, "<b>Table 75.1.", [])

# ---- Grabb 75 (G1 and G5 already in the collection)
K["G1"] = ("g", F1, "GrabbSmith9_ch75_fig75.1.png", []); K["G5"] = ("g", F5, "GrabbSmith9_ch75_fig75.5.png", [])
_GC = "GrabbSmith9_ch075_fig"
_k("G2", "g", "Figure 75.2. This patient is marked for abdominal liposuction with concentric circles. Access incisions commonly include two flank incisions, two periumbilical incisions, and two incisions just below the inframammary fold to allow maximal volume reduction and crosshatching.", _GC + "75.2.png", 400)
_k("G3", "g", "Figure 75.3. An abdominoplasty lower incision is marked 5 to 7 cm from the vulva commissure on stretch. This line is carried laterally with a gentle upward curve. An approximate upper incision is marked at the level of the umbilicus; however, the true mark will not be determined until undermining is complete and the patient flexed.", _GC + "75.3.png", 420)
_k("G4", "g", "Figure 75.4. The abdominal undermining is carried to the xiphoid process and ribcage, taking care to leave some fat on the fascia to help prevent seroma formation.", _GC + "75.4.png", 420)
_k("G6", "g", "Figure 75.6. The rectus diastasis correction is complete with two layers of 0-Ethibond sutures. The excess skin is then removed.", _GC + "75.6.png", 420)
_k("G7", "g", "Figure 75.7. This patient had breast ptosis and excess skin of the abdomen with rectus diastasis (A). She underwent bilateral augmentation mastopexy and abdominoplasty (B).", _GC + "75.7.png", 500)
_k("G8", "g", "Figure 75.8. This patient had massive weight loss (A). She underwent fleur-de-lis lower body lift (B and C).", _GC + "75.8.png", 550)
# ---- Janis
for _key, _f, _cap, _w, _tg in [
 ("J1181f", "118.1", "Differences in subcutaneous tissues in various areas of the body.", 450, TJ118),
 ("J1182f", "118.2", "Zones of adherence.", 500, TJ118),
 ("J1184", "118.4", "Markings. Circled X&rsquo;s are over zones of prominence and lines are over zones of adherence.", 400, TJ118),
 ("J1185", "118.5", "Incisions for buttocks and medial thighs.", 400, TJ118),
 ("J1186", "118.6", "Abdominal incisions.", 300, TJ118),
 ("J1187", "118.7", "Exploded tip cannula.", 400, TJ118),
 ("J1201f", "120.1", "Layers of fat. (SFS, superficial fascial system.)", 450, TJ120),
 ("J1202", "120.2", "Huger vascular zones.", 500, TJ120),
 ("J1203", "120.3", "Lateral femoral cutaneous nerve. A, Diagram of the nerve anatomy. B, Location of the ASIS in relation to the umbilicus.", 500, TJ120),
 ("J1204", "120.4", "Blood supply to the umbilicus.", 450, TJ120),
 ("J1206", "120.6", "Plication sutures of abdomen, including horizontal sutures.", 250, TJ120),
 ("J1207", "120.7", "A, B Progressive tension sutures.", 450, TJ120),
 ("J1208", "120.8", "Central (selective undermining) of abdominoplasty flap.", 500, TJ120),
 ("J1209", "120.9", "Mini-abdominoplasty. A, Skin elevated and skin cut out. B, Musculofascial repair. C, Scar.", 500, TJ120),
 ("J12011", "120.11", "Reverse abdominoplasty.", 400, TJ120),
 ("J12012", "120.12", "Caprini&rsquo;s risk assessment model.", 550, TJ120),
 ("J1221f", "122.1", "Restrictive procedures.", 450, TJ122),
 ("J1222f", "122.2", "Truncal body contour after massive weight loss. The trunk takes on the form of a cone. The soft tissue is narrow at the rib cage and wider at the pelvic rim. A belt lipectomy eliminates the inferior aspect of the cone.", 300, TJ122),
 ("J1223f", "122.3", "Markings for fleur-de-lis abdominoplasty. The redundant vertical tissue above the umbilicus is removed as a triangle connected to the redundant skin in the lower abdomen, which is marked as a standard abdominoplasty. Points A and B will join as an inverted-T closure in the midline at the pubic symphysis (C).", 350, TJ122),
 ("J1224f", "122.4", "Markings for belt lipectomy. A, The midline is marked initially. The horizontal pubic incision is marked below the natural hairline to allow elevation of the mons. The inferior midline of the closure should be level with the pubic symphysis.", 500, TJ122),
 ("J1228f", "122.8", "Surgical approach and markings.", 280, TJ122),
 ("J1271", "127.1", "A, Flat applicator for relatively flat surfaces (e.g., back or inner thigh). B, Concave applicator for curved surfaces (&ldquo;muffin top&rdquo; or &ldquo;love handles&rdquo;).", 450, TJ127)]:
    _ch = _f.split(".")[0]
    _k(_key, "j", f"Figure {_f}. {_cap}", f"Janis_ch{_ch}_fig{_f}.png", _w, [_tg])
K["J12010"] = ("j", _fig("Figure 120.10. Fleur-de-lis abdominoplasty.", "Janis_ch120_fig120.10.png"), "Janis_ch120_fig120.10.png", [TJ120])
# ---- Michigan
_k("M1", "m", "Figure 33-1. Cross-tunneling technique.", "Michigan_ch033_fig33.1.png", 450, [TM33])
_k("M2", "m", "Figure 33-2. Blood supply to the abdominal wall and Huger Zones.", "Michigan_ch033_fig33.2.png", 500, [TM33])
_k("M3", "m", "Figure 33-3. General markings for panniculectomy with vertical wedge resection (Fleur-de-lis abdominoplasty).", "Michigan_ch033_fig33.3.png", 400, [TM33])
_k("M4", "m", "Figure 33-4. Brachioplasty technique. Example of preoperative brachioplasty markings (left) and postoperative result (right).", "Michigan_ch033_fig33.4.png", 450, [TM33])
# ---- Review of PRS
_k("RP1", "a", "Review of PRS Figure 30.1. Abdominal nerves.", "ReviewPRS_ch030_fig30.1.png", 500, [TRV30])
_k("RP2", "a", "Review of PRS Figure 30.2. Lateral femoral cutaneous nerve.", "ReviewPRS_ch030_fig30.2.png", 400, [TRV30])
_k("RP3", "a", "Review of PRS Figure 30.3. (A) Sagittal view of arm anatomy. (B) Distal portion of arm, highlighting nerves, arteries, veins, and fascial planes at this level.", "ReviewPRS_ch030_fig30.3.png", 450, [TRV30])
# ---- Netter (529 new; 258, 260, 405 already in the collection)
_k("NT529", "n", "Netter Plate 529. Femoral Nerve and Lateral Femoral Cutaneous Nerve.", "Netter_plate529.png", 500)
_k("NT258", "n", "Netter Plate 258. Arteries of Anterior Abdominal Wall.", "Netter_plate258.png", 500)
_k("NT260", "n", "Netter Plate 260. Nerves of Anterior Abdominal Wall.", "Netter_plate260.png", 500)
_k("NT405", "n", "Netter Plate 405. Cutaneous nerves and superficial veins of proximal upper limb.", "Netter_plate405.png", 500)
# ---- Neligan V2
_k("NL1", "a", "Neligan V2 Figure 25.2.1. Surgical layers of subcutaneous fat: superficial, intermediate, and deep.", "Neligan_V2_chV2-25.2_fig25.2.1.png")
_k("NL2", "a", "Neligan V2 Figure 25.2.2. The zones of adherence are areas where the fibrous support structures of the subcutaneous fat and skin are adherent to the underlying deep fascia.", "Neligan_V2_chV2-25.2_fig25.2.2.png")
for _key, _f, _cap, _w in [
 ("N25_3", "25.2.3", "Patient examples of three types of patients (I&ndash;III): first six images, patient type I; second six images, patient type II.", 500),
 ("N25_4", "25.2.4", "Patients committed to a healthy lifestyle are more likely to be satisfied with the result of liposuction.", 550),
 ("N25_6", "25.2.6", "Patient examination in the supine position confirming integrity of the abdominal wall.", 400),
 ("N25_8", "25.2.8", "Patient has been marked prior to surgery. Markings demonstrate the contours of the areas to be suctioned as well as the planned incision sites.", 300),
 ("N25_11", "25.2.11", "Ultrasound-assisted liposuction: superficial to deep.", 400),
 ("N25_12", "25.2.12", "Ultrasound-assisted liposuction: deep to superficial.", 400),
 ("N25_18", "25.2.18", "The violin deformity may require fat grafting to the zone of depression in addition to liposuction of the surrounding areas of excess fullness.", 450),
 ("N25_20", "25.2.20", "Computed tomography scan showing a cannula injury to the spleen.", 400),
 ("N25_3_1", "25.3.1", "(A&ndash;D) Examples of contour deformities from liposuction.", 450),
 ("N25_3_2", "25.3.2", "(A,B) Examples of fibrotic and scarred areas after thermal liposuction.", 500),
 ("N25_3_3", "25.3.3", "(A,B) Examples of extensive subcutaneous scar tissue after liposuction of the abdomen.", 500),
 ("N25_3_4", "25.3.4", "Process of repeat liposuction with thermal devices. RF, radiofrequency; UAL, Ultrasound-assisted liposuction.", 300),
 ("N25_3_6", "25.3.6", "Liposuction of protuberant areas, avoiding areas of depression, while fat grafting the depressed areas &ndash; the &ldquo;spot approach&rdquo;.", 450),
 ("N27_1", "27.1", "The abdominoplasty system of classification and treatment. The common abdominal procedures: type I, liposuction; type II, mini-abdominoplasty; type III, modified abdominoplasty; type IV, full abdominoplasty with liposuction (lipoabdominoplasty) or without liposuction. E, Excision; SAL, suction-assisted lipectomy; U, undermining.", 400),
 ("N27_2", "27.2", "The Miami beach chair position. Significant operating room bed flexion is often necessary to ensure removal of all the lower abdominal skin including the old umbilical site.", 400),
 ("N27_3", "27.3", "Nerve entrapment associated with abdominoplasty.", 400),
 ("N27_4", "27.4", "Topical locations for nerve injuries.", 400),
 ("N27_11", "27.11", "Before and after type III modified abdominoplasty in a 61-year-old patient with a cholecystectomy scar.", 450),
 ("N27_13", "27.13", "Three alternatives to a full abdominoplasty (green) that avoid umbilical circumscription and scarring. SAL, Suction-assisted lipoplasty.", 450),
 ("N27_22", "27.22", "The hernia is prepared for repair. Resection to the hernia is approached from the lateral aspect in order to maintain the umbilical stack blood supply.", 400),
 ("N27_26", "27.26", "In patients who have rectus muscle repair. It is done to the full extent feasible. It is not advised in patients with a preponderance of visceral fat as it has little benefit and pushing the tissue in the anteroposterior direction can make the waistline appear wider.", 550),
 ("N27_28", "27.28", "A 68-year-old man with a preponderance of visceral fat who is not considered a good candidate for abdominal contour surgery.", 450),
 ("N27_29", "27.29", "A 51-year-old man not considered an ideal candidate for abdominoplasty because his condition is predominantly due to visceral fat.", 450),
 ("N27_30", "27.30", "The Matarasso maneuver. Grasping the tissue from umbilicus to pubis ensures that with proper flap undermining and operating room bed positioning the lower half of abdominal skin and old umbilical site can be resected when using a pre-excision technique.", 400),
 ("N27_31", "27.31", "Surgical markings are made confining the incisions to reasonable undergarments (paired hashmarks at either side of skin fold). This is verified intraoperatively with underlying criss-crossed silk sutures. The black line ellipse is marked for excision.", 450),
 ("N27_32", "27.32", "The upper flap is undermined in an inverted &ldquo;V&rdquo; pattern (zone of complete undermining), enough to allow the rectus fascia plication. Then additional selective undermining is done to reduce any excessive skin bunching that occurs after plication.", 450),
 ("N27_33", "27.33", "Suction areas (SA) 1 through 4. Suction area 4 is the pannus that is excised. Suction area 1 is the region where lateral intercostal blood supply that perfuses the abdominoplasty flap originates from. Suction areas 2 and 3 are the undermined flap. These are random pattern perfused areas from suction area 1. Suction area 3 is the &ldquo;terrible abdominoplasty triangle&rdquo;; if ischemia occurs, it is most likely at this location.", 450),
 ("N27_34", "27.34", "The Huger blood zones (I&ndash;III) supply in the unoperated abdomen (left) and after the flap is elevated (right).", 400),
 ("N27_35", "27.35", "Abdominal wall blood supply superimposed on the areas of undermining. This confirms how the pattern of surgical flap undermining preserves the blood supply postoperatively.", 400),
 ("N27_36", "27.36", "Rectus muscle after repair in an abdominoplasty with an ocular conformer sutured to the umbilicus. Five areas of the muscle sequence consideration.", 500),
 ("N28_1", "28.1", "Zone 1 &ndash; light green: liposuction traditional; zone 2 &ndash; dark green: definition area negative effect (more intense liposuction, surface superficial and profound); zone 3 &ndash; yellow: liposuction soft traditional; zone 4 &ndash; red: little or no liposuction.", 350),
 ("N28_3", "28.3", "Height of the medial horizontal line above the vulvar notch, between 7 and 8 cm.", 400),
 ("N28_13", "28.13", "Preservation of Scarpa&rsquo;s fascia.", 400),
 ("N28_14", "28.14", "Tunnel undermining between the edges of internal rectus abdominis muscles.", 400),
 ("N28_15", "28.15", "Rectus abdominis diastasis plication.", 400),
 ("N31_1", "31.1", "The zones of adherence of the trunk. Note the inferomedial descent of tissues that occurs with aging and/or weight loss.", 500),
 ("N31_8", "31.8", "The &ldquo;translation of pull&rdquo; is demonstrated in this figure. The patient in the middle picture is demonstrating the potential distant effects of the proposed resection, simulated by the pinching hands.", 500),
 ("N31_12", "31.12", "Overall, the scar in a lower bodylift type II is more inferiorly placed than in a belt lipectomy. Anteriorly, the final scar is below the anterior superior iliac spine in a lower bodylift type II, and above it in a belt lipectomy.", 400),
 ("N31_13", "31.13", "The black arrows indicate the amount of tension that will be created at closure after the proposed resection of the abdominoplasty ellipse. The greatest amount of tension is central and trails off to zero at the lateral edge of the elliptical closure.", 350),
 ("N31_14", "31.14", "In a patient with circumferential deformities above and below the proposed area of excision, there is a need to maintain excisional tension circumferentially, to attain the appropriate improvements in all the involved areas.", 500),
 ("N31_15", "31.15", "Note in this massive weight loss patient the improvements attained by a traditional abdominoplasty are limited to the central anterior abdomen. Because there is no tension created by the abdominoplasty laterally and posteriorly, there is no improvement in these areas.", 500),
 ("N31_16", "31.16", "The horizontal mark of the mons pubis. Note the mons pubis is elevated to a pleasing appearance and the mark is made 1&ndash;3 cm above the pubic bone.", 350),
 ("N31_17", "31.17", "The mark from the lateral edge of the mons pubis to the anterior superior iliac spine. The mark is made with the nondominant hand pushing the tissues superomedially to simulate the pull of the resected abdominal flap on the inferior line of resection.", 350),
 ("N31_18", "31.18", "The superior lateral mark should be marked without much angulation, especially if the patient is marked in the supine position. A severely angulated mark, shown in red, could lead to central abdominal flap necrosis due to a significant reduction in the remaining blood supply.", 350),
 ("N31_19", "31.19", "Marking the extent of central midline of the back excision is done with the patient in the flexed position to simulate the position that the patient will be in after their abdominoplasty component is completed.", 400),
 ("N31_20", "31.20", "The inferior posterior mark is made in a smooth shallow &ldquo;S&rdquo;-shaped fashion. Because the greatest descent occurs out laterally, at the posterior axillary line, this shape of excision allows for the greatest resection at this level.", 350),
 ("N31_21", "31.21", "The posterior superior mark is made by lifting the inferior mark at a number of points, noting the appropriate buttock contour created by the lift, and then connecting these points.", 400),
 ("N31_22", "31.22", "All infraumbilical elevations are performed at, or just deep to, Scarpa&rsquo;s fascia level. This figure demonstrates flap elevation in a &ldquo;thick panniculus&rdquo; patient, where the authors routinely liposuction the supraumbilical flap. To avoid vascular supply issues, this type of patient has a very limited supraumbilical elevation, just to the medial edges of the rectus muscle, to allow for a full complement of rectus perforators to remain intact.", 450),
 ("N31_24", "31.24", "The pattern of quilting sutures utilized by the authors.", 300),
 ("N31_26", "31.26", "The level of elevation of the inferiorly based flap during the back resection is dependent on the presenting anatomy and the desired goals of the patient. In patients with high BMIs and/or overprojected buttocks, the dissection is deepened to just above the muscle fascia (A). In patients with low BMIs and/or underprojected buttocks, the dissection is deepened to the superficial fascial system level to maintain fullness and increase final projection (B).", 450),
 ("N31_33", "31.33", "This figure demonstrates the most common approach that the authors utilize when a &ldquo;chevron&rdquo; cholecystectomy scar is encountered. The superior proposed line of excision is incised first. The supraumbilical elevation is limited to the medial edges of the rectus muscles.", 500),
 ("N32_2", "32.2", "Patients with group 1 (A), group 2 (B), and group 3 (C) gluteal deformity showing the three different types of gluteal shape.", 450),
 ("N32_3", "32.3", "Superficial lobular fat separated by the superficial fascia from the deep lamellar fat.", 350),
 ("N32_4", "32.4", "Bodylift markings showing the future scar line in red.", 500),
 ("N32_5", "32.5", "Marking of the posterior vectors is necessary to avoid a &ldquo;tent-like&rdquo; appearance of the back after the bodylift. Schematic (A) and intraoperative (B) demonstration of posterior vector lines. Intraoperative lateral view after incision of vectors (C).", 500),
 ("N32_7", "32.7", "Liposuction should only be performed within the area of resection to avoid compromised blood supply.", 400),
 ("N32_8", "32.8", "Schematic (above) and intraoperative (below) presentation of the gluteal autoaugmentation (transposition-gluteoplasty).", 450),
 ("N32_9", "32.9", "Preparation above Scarpa&rsquo;s fascia on lower abdomen to preserve lymphatic vessels.", 400),
 ("N32_10", "32.10", "Rectus plication in a crosswise technique treating vertical and horizontal muscle relaxation.", 400),
 ("N33_1", "33.1", "The desired level of the scar is marked at the level of the gluteal apex.", 400),
 ("N33_2", "33.2", "Bimanual pinch is used to estimate and mark the extent of skin resection.", 400),
 ("N33_3", "33.3", "The area of intended augmentation is marked within the resection pattern, and in this case labeled &ldquo;purse-string gluteoplasty&rdquo;.", 400),
 ("N33_4", "33.4", "The complete markings are shown, with realignment marks drawn in blue.", 400),
 ("N33_6", "33.6", "The gluteoplasty mounds are de-epithelialized, and dissection around the mounds is performed straight down to the deep fascia, taking care not to bevel or undermine the augmentation mounds.", 400),
 ("N33_7", "33.7", "The purse-string suture is placed in the superficial fascial system in running fashion and tightened, narrowing the base of the gluteoplasty mound, imparting shape and projection to the soft tissue.", 400),
 ("N33_8", "33.8", "The gluteoplasty mounds are secured to a central remnant of superficial fascia tissue to keep the mounds from migrating laterally.", 400),
 ("N33_9", "33.9", "Undermining of the buttock soft tissue is done inferiorly to create a pocket for the gluteoplasty mound to fit in and allow proper soft-tissue recruitment to facilitate closure.", 400),
 ("N34_1", "34.1", "(A&ndash;F) Circumferential bodylift/excisional buttock lift and buttock flattening.", 500),
 ("N34_4", "34.4", "Island gluteal flaps: (A&ndash;D) Centeno &ndash; island flap; (E,F) Hunstad &ndash; purse-string flap.", 450),
 ("N34_5", "34.5", "Incremental gluteal flaps: (A) Pascal; (B) Raposa&ndash;Amaral; (C) Koller.", 350),
 ("N34_6", "34.6", "Transpositional gluteal flaps: (A&ndash;E) Centeno &ndash; moustache flap; (F) Sozer &ndash; split gluteal turnover flap; (G,H) Rohde.", 500),
 ("N34_10", "34.10", "(A&ndash;H) Incision placement and buttock lengthening/shortening. (E&ndash;H) Gluteal flattening effects of circumferential bodylift.", 500),
 ("N34_11", "34.11", "Aggregate retrospective circumferential bodylift (CBL) vs. CBL/autologous gluteal autoaugmentation (AGA) complication rates.", 350)]:
    _ch = "V2-" + (".".join(_f.split(".")[:2]) if _f.startswith("25.") else _f.split(".")[0])
    _k(_key, "a", f"Neligan V2 Figure {_f}. {_cap}", f"Neligan_V2_ch{_ch}_fig{_f}.png", _w)
_k("N31_2", "a", "Neligan V2 Figure 31.2. The figure demonstrates the typical shape of the lower trunk after massive weight loss; a 3D &ldquo;inverted cone&rdquo;.", "Neligan_V2_chV2-31_fig31.2.png", 300)
_k("NV39_1", "a", "Neligan V2 Figure 39.1. Application of tumescent fluid 50&ndash;100 mL per sector.", "Neligan_V2_chV2-39_fig39.1.png", 400)
_k("OT48", "a", "Operative Techniques TECH FIG 2. Tumescent liposuction of the proximal thigh.", "OpTech_chP7-48_figT2.png", 450)
GENT = "!!PSU::Generated.Figure::Body.Contouring"
_k("GEN_MORT", "a", "Diagram (generated from ASPS in-service rationale). Mortality associated with lipoplasty alone and combined with other procedures.", "Gen_ch075_lipoplasty_mortality.png", 500, [GENT])
_k("GEN_NORM", "a", "Diagram (generated from ASPS in-service rationale). Effects of normal body temperature during surgery.", "Gen_ch075_normothermia.png", 450, [GENT])
_k("GEN_FES", "a", "Diagram (generated from ASPS in-service rationale). Fat embolism syndrome after liposuction.", "Gen_ch075_fat_embolism.png", 450, [GENT])
# ---- Operative Techniques
for _key, _c, _f, _lab, _cap, _w, _tg in [
 ("O12_1", "P5-12", "1", "Figure 1", "The abdominolipoplasty system of classification and treatment. Type I, liposuction alone. Type II, mini abdominoplasty. Type III, modified abdominoplasty. Type IV, full standard abdominoplasty with or without liposuction. Types I and II are limited abdominoplasties. Pink, suction-assisted lipectomy; yellow, undermining; green, excision; blue cross-hatching, fascial plication; arrows, transitional area.", 450, OT12),
 ("O12_2", "P5-12", "2", "Figure 2", "The Miami beach chair position. The surgeon must verify that the operating table can reach full flexion prior to beginning the case.", 350, OT12),
 ("O12_T1", "P5-12", "T1", "Tech Fig 1", "A. The abdominal blood supply before and after abdominoplasty. B. Suction areas (SA) 1 to 4 are determined by these patterns of blood supply. Suction area 4 is not suctioned; it is excised.", 450, OT12),
 ("O12_T2", "P5-12", "T2", "Tech Fig 2", "A. The upper flap is pulled down to the proposed lower incision before the lower incision is made so that the ability to close is ensured. B. The plication is marked as an ellipse above and below the umbilicus, shown here sutured to an ocular conformer.", 500, OT12),
 ("O12_T3", "P5-12", "T3", "Tech Fig 3", "The rectus fascia has been plicated in two layers from xyphoid to pubis. Anatomic landmarks are highlighted: 1, toward the xyphoid; 2, supraumbilical region; 3, arcuate line of Douglas; 4, pubic bulge; 5, level of waistline suture (if indicated).", 400, OT12),
 ("O13_1", "P5-13", "1", "Figure 1", "Physical exam should include inspection as well as palpation. The relationship of the panniculus to the pubis should be assessed, as well as intertrigo. Photographs with the panniculus lifted help to identify hyperchromia and intertrigo.", 500, OT13),
 ("O13_2", "P5-13", "2", "Figure 2", "CT scan can help delineate the extent of a hernia and can help with preoperative planning.", 350, OT13),
 ("O13_3", "P5-13", "3", "Figure 3", "The umbilicus should be assessed. In this case, the umbilicus is within the panniculus, and the stalk is likely greater than 5 cm. It may need to be sacrificed.", 350, OT13),
 ("O13_T1", "P5-13", "T1", "Tech Fig 1", "A. The lateral extent of the incision can be measured in both directions from the midline to increase symmetry. B. It can also be measured from the umbilicus, which provides a reference on both the mediolateral dimension as well as the craniocaudal dimension.", 500, OT13),
 ("O13_T2", "P5-13", "T2", "Tech Fig 2", "The fat superficial to Scarpa fascia is more lobular than the fat deep to it, and the deep fatty layer can be thin. A. Upper forceps demonstrate fat superficial to Scarpa fascia, and the lower forceps demonstrate fat deep to Scarpa fascia. B. The forceps indicate Scarpa fascia.", 500, OT13),
 ("O13_T3", "P5-13", "T3", "Tech Fig 3", "A. The umbilicus is marked in its natural fold. An umbilicus that is too small can be difficult to clean. B. A suture is placed at 12 o&rsquo;clock to ensure proper orientation at inset and can aid in traction during incision.", 500, OT13),
 ("O13_T4", "P5-13", "T4", "Tech Fig 4", "A. The fully dissected flap. B&ndash;D. If there is a fleur-de-lis component, the skin can be imbricated to determine a safe amount for resection.", 500, OT13),
 ("O14_1", "P5-14", "1", "Figure 1", "A. Presence of hernia on CT scan. B. Intraoperative view of hernia.", 450, OT14),
 ("O14_2", "P5-14", "2", "Figure 2", "A,B. Morbidly obese panniculectomy. Patient is a 53-year-old woman, BMI 52, with biopsy-proven cervical cancer and need for hysterectomy.", 450, OT14),
 ("O14_T1", "P5-14", "T1", "Tech Fig 1", "Hoyer lift is employed for retraction. Steinmann pins are placed under sterile conditions and attached to Kocher clamps.", 400, OT14),
 ("O15_1", "P5-15", "1", "Figure 1", "A. The 10 gluteal aesthetic units are shown. The diamond zone includes the inner gluteal/leg injection. B. From superficial to deep, anatomy of the buttocks includes the skin, fat, pseudofascial plane in the fat, muscle fascia, and muscles.", 450, OT15),
 ("O15_T1", "P5-15", "T1", "Tech Fig 1", "A. The patient is marked while standing. Markings are based on skin laxity as well as incision placement goal through a grasping technique and putting the skin on traction. B. Incision is made in the skin to the level of the deep fascia, leaving soft tissue intact, and dissection proceeds inferiorly. C. Skin removal is determined with tailor tacking. D. Closure of the lower back incision looks like a gull wing over the buttocks.", 450, OT15),
 ("O15_T2", "P5-15", "T2", "Tech Fig 2", "A. Autologous gluteal augmentation flap is marked in mirror image to the buttocks in the lower back skin excision marked. B,C. The tissue marked is de-epithelialized, and tissue between and lateral to the flaps is excised full thickness to deep muscular fascia.", 500, OT15),
 ("O16_1", "P5-16", "1", "Figure 1", "The superficial fascial system between the superficial and deep fat compartments of the abdomen.", 400, OT16),
 ("O16_2", "P5-16", "2", "Figure 2", "Blood supply to the abdomen.", 450, OT16),
 ("O16_3", "P5-16", "3", "Figure 3", "Pinch test to evaluate buttock projection for whether autoaugmentation is needed during a lower body lift.", 350, OT16),
 ("O16_T1", "P5-16", "T1", "Tech Fig 1", "A. Transposition of ASIS to posterior aspect as a reference point. B. Superior and inferior markings of the resection with area of autoaugmentation marked. C. Lateral view of the markings showing the extent of the posterior excision.", 500, OT16),
 ("O16_T2", "P5-16", "T2", "Tech Fig 2", "A,B. Patient in the prone position with superior and inferior body lift markings. C. De-epithelialized and dissected buttock flaps. D. Pockets made for the inferior rotation of the gluteal flaps.", 500, OT16),
 ("O16_T3", "P5-16", "T3", "Tech Fig 3", "A. Patient now in supine position. Dog-ears from the back can be seen laterally on the abdomen. B. Closed abdomen following completion of the abdominoplasty and lateral dog-ear excision.", 450, OT16),
 ("O16_T4", "P5-16", "T4", "Tech Fig 4", "A. Anterior, posterior (B), and lateral views (C) of preoperative markings for a lower body lift without autoaugmentation flaps.", 500, OT16)]:
    _k(_key, "a", f"Operative Techniques {_lab}. {_cap}", f"OpTech_ch{_c}_fig{_f}.png", _w, [_tg])

# ---------------- topic groups (most relevant first) and the rules that map each chapter note to one group
_LAY = ["J1181f", "J1201f", "G1", "NL1", "O16_1", "N32_3", "O13_T2"]
_ZOA = ["J1182f", "G1", "NL2", "N31_1", "J1184", "N25_18"]
_WET = ["T751", "J1181T", "N2522", "J1182T", "N2521", "PE1"]
_EBL = ["T751", "J1182T", "N2521", "PE1", "J1181T", "N2522", "NV39_1", "OT48"]
_TUM = ["N2523", "J1181T", "N2522", "PE1", "T751", "NV39_1", "OT48"]
_UAL = ["N25_11", "N25_12", "N2524", "J1183T", "N25_3_4", "N25_3_2"]
_TECH = ["J1187", "N25_3_6", "G2", "J1186", "J1185", "N25_8", "M1", "N2525", "N2524", "J1183T", "J1184"]
_CONT = ["N25_3_1", "N274", "N25_3_4", "N25_3_6", "N25_3_3", "G1", "M1"]
_HUG = ["J1202", "M2", "N27_34", "NT258", "O16_2", "O12_T1", "N27_35"]
_NRV = ["G752T", "N27_4", "N27_3", "RP1", "NT260"]
_LFCN = ["G752T", "J1203", "RP2", "NT529", "N27_4", "N27_3", "RP1"]
_TYPE = ["N27_13", "N27_1", "N271", "O12_1", "J1201T", "J1209", "J12011"]
_PLIC = ["G5", "G6", "J1206", "N27_36", "O12_T3", "O12_T2", "N28_15", "N32_10", "N27_26"]
_SERO = ["J1207", "N31_24", "G4", "N28_13", "N32_9", "N276"]
_VTE = ["J12012", "N2526", "N273", "N275", "N276"]
_PERF = ["N27_33", "O12_T1", "J1208", "N31_22", "N32_7", "N27_35", "N28_1", "N31_18"]
_BELT = ["J1222f", "N31_2", "J1224f", "N31_15", "N31_14", "N31_13", "N31_12", "N32_4", "O16_T4", "O16_T1", "N31_16", "N31_17", "N31_18", "N31_19", "N31_20",
         "N31_21", "N31_8", "N32_5", "O16_T3", "G8", "J1201T"]
_GLUT = ["N34_1", "N32_8", "J1223T", "N341", "O16_3", "N34_4", "N34_5", "N34_6", "N34_10", "N33_3", "N33_1", "N33_2", "N33_4", "N33_6", "N33_7", "N33_8",
         "N33_9", "O15_T2", "O15_T1", "O15_1", "O16_T2", "N32_2", "N31_26", "N34_11"]
_PANN = ["O13_1", "O14_2", "M3", "O13_3", "O13_T1", "O13_T3", "O14_T1", "O14_1", "O13_2"]
_MWLN = ["G741T", "J1221f"]
_RULES = [
 (r"^Ideal liposuction candidates", ["J1201T", "N271", "N25_3", "N27_28", "N27_29", "N27_1"]),
 (r"Large-volume liposuction is defined", ["N2523", "N2522", "J1181T", "PE1"]),
 (r"Large-volume liposuction can lead", ["N2523", "J1181T", "N2522"]),
 (r"Large-volume liposuction is typically performed", ["G2", "N25_8", "N2523", "J1181T"]),
 (r"Adipose tissue exists in a", _LAY),
 (r"liberally performed in the", _LAY + ["N25_12"]),
 (r"superficial abdominal fat layer lies", _LAY),
 (r"Adipocyte \{\{c1::alpha-2", ["J1181f", "NL1"]),
 (r"lower body lift, release of the", ["N31_1", "J1182f", "G1", "NL2"] + _BELT[:4]),
 (r"outer thigh, the zone of adherence", ["N25_18", "J1182f", "G1", "NL2", "N31_1", "J1184"]),
 (r"[Zz]ones? of adherence", _ZOA),
 (r"three-step approach.*first step|S\.A\.F\.E\.", _TECH),
 (r"three-step approach", ["N25_3_6", "J1187", "G2", "M1", "N2525", "N25_3_1"]),
 (r"liposuction endpoint", ["J1183T", "N2524", "G2", "N25_8", "J1186", "J1185"]),
 (r"Poiseuille", ["N2525", "J1187"]),
 (r"[Ee]stimated blood loss|blood loss is about|estimated blood loss of up to", _EBL),
 (r"Tumescence in liposuction|Wet infiltrate|Superwet infiltrate|Tumescent infiltrate|\{\{c1::wet\}\} technique|\{\{c1::superwet\}\} technique instills|tumescent technique was developed|\{\{c1::tumescent\}\} technique is preferred", _WET),
 (r"Klein\}\} \(1993\)", ["N2523", "J1181T"]),
 (r"Fischer and Fischer|Illouz", []),
 (r"[Tt]umescent.*anesthesia|lidocaine|[Tt]umescent injection|local anesthetic in wetting", _TUM),
 (r"[Uu]ltrasound-assisted liposuction carries", ["N25_3_2", "N25_3_4"] + _UAL),
 (r"ultrasound- or laser-assisted|[Uu]ltrasound-assisted|laser-assisted", _UAL),
 (r"contour irregularity|[Cc]ontour irregularity", _CONT),
 (r"Mortality of fat embolism", ["GEN_FES", "N276", "N275"]),
 (r"[Ff]at embolism", ["N276", "N275"]),
 (r"most serious complications of liposuction", ["N25_20", "N275", "N274"]),
 (r"leading cause of death after liposuction", ["N275", "N276", "N2526", "J12012"]),
 (r"Death after isolated liposuction", ["GEN_MORT", "N275", "N276", "N273"]),
 (r"examined for \{\{c1::hernias", ["N25_6", "N25_20", "O13_2", "O14_1"]),
 (r"little ability to \{\{c1::tighten skin", ["J1201T", "N271", "N27_1", "N27_28", "N27_29", "N25_3"]),
 (r"reaccumulate", ["N25_4"]),
 (r"[Cc]ryolipolysis|[Pp]aradoxical adipose", ["J1271"]),
 (r"perfusion is primarily through zone", ["N27_34", "N27_35", "O12_T1", "J1202", "M2", "N27_33", "NT258"]),
 (r"Blood supply of the abdominal wall|Huger", _HUG),
 (r"umbilicus blood supply", ["J1204", "N27_22", "O13_3", "O13_T3"]),
 (r"lateral femoral cutaneous", _LFCN),
 (r"[Ii]lioinguinal|[Ii]liohypogastric|nerve block|sensation is most decreased", _NRV),
 (r"Redraping", ["G4", "N27_30", "N27_32"]),
 (r"lower abdominoplasty incision is marked", ["G3", "N28_3", "N27_31", "N27_30", "O13_T1", "N31_16", "N27_2", "O12_2", "O12_T2"]),
 (r"Combined body contouring procedures", ["G742T", "G7", "N273"]),
 (r"\{\{c1::mini\}\} abdominoplasty", ["J1209", "J1201T", "N271", "N27_1", "O12_1", "N27_13", "J12011"]),
 (r"umbilical float", _TYPE),
 (r"undermining extends to the xiphoid", ["G4", "N27_32", "J1208", "N27_35", "N28_13", "O13_T2", "N27_2", "O12_2", "O12_T2"]),
 (r"plication marks", _PLIC),
 (r"lipoabdominoplasty, undermining", ["J1208", "N27_32", "N27_33", "N28_14", "N28_1", "O12_T1", "N27_35"]),
 (r"fleur-de-lis", ["J12010", "J1223f", "M3", "O13_T4", "G8", "J1201T"]),
 (r"independent risk factor for hematoma", ["N274", "N276", "J1207", "G4"]),
 (r"[Ss]eroma|fluid collection", _SERO),
 (r"[Pp]ulmonary embolism|thromboembolism|Caprini", _VTE),
 (r"normothermia", ["GEN_NORM", "N273", "N274"]),
 (r"major complication rate", ["N273", "N274", "N275", "N276", "G7", "G742T"]),
 (r"central supraumbilical", _PERF),
 (r"right subcostal", ["N31_33", "N27_11", "N27_34"]),
 (r"necrosis after abdominoplasty is most common", ["N27_34", "N27_33", "N274", "O12_T1"]),
 (r"belt lipectomy combines", _BELT),
 (r"Before a belt lipectomy", ["J1222T", "J1221T", "J1221f", "N341"]),
 (r"after bariatric surgery\.?$|12 to 18 months", ["J1221f", "J1222T"]),
 (r"nutrient deficiency|thiamine|protein daily", _MWLN),
 (r"gastric bypass", ["J1221f", "G741T"]),
 (r"autoaugmentation", _GLUT),
 (r"drains are removed", ["N31_24", "J1207", "O16_T3"]),
 (r"panniculectomy", _PANN),
 (r"brachioplasty", ["RP3", "J1228f", "M4", "NT405"]),
]
_PASTED = "Grabb Smith 9th I copy-c62e81cddf9b6e6a0c11f98bfdb26595d595e8b4.png"   # hand notes that already carry Grabb Figs 75.1, 75.2 and Table 75.1
_con = upd.ro(); ASSIGN = {}; _unmatched = []
for _g, _f, _tg in upd.chapter_notes(_con, 75):
    _stem = _re.sub(r"<[^>]+>", "", _f.split("\x1f")[0])
    for _rx, _keys in _RULES:
        if _re.search(_rx, _stem):
            _keys = list(_keys)
            if _PASTED in _f: _keys = [k for k in _keys if k not in ("G1", "G2", "T751")]
            ASSIGN[_g] = _keys; break
    else: _unmatched.append(_stem)
_con.close()
assert not _unmatched, _unmatched
_unused = [k for k in K if not any(k in v for v in ASSIGN.values())]
assert not _unused, ("K entries placed on no card", _unused)
# ---- keep what later chapters added to the notes this plan updated in Oct (ch011, ch049, ch109 and others): the build diffs against the
#      Oct 4 pre-chapter state, so content added since then is carried as part of this plan's additions instead of being dropped.
import json as _json
_st = _json.load(open(os.path.expanduser("~/mnt/Anki/_ClaudeProject/work/state_ch075.json")))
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
figrun.apply(75, NEW, UPD, K, ASSIGN)

FIGSCOPE = ["grabb 75", "grabb 74", "janis 118", "janis 120", "janis 122", "michigan 33", "neligan V2-25.1", "neligan V2-25.2", "neligan V2-25.3", "neligan V2-26",
            "neligan V2-27", "neligan V2-28", "neligan V2-29", "neligan V2-31", "neligan V2-32", "neligan V2-33", "neligan V2-34", "review_prs 30", "prs_essentials 19",
            "optech P5-12", "optech P5-13", "optech P5-14", "optech P5-15", "optech P5-16", "netter 529"]
TBLSCOPE = list(FIGSCOPE)
_RES = "before and after result photographs; a result only, no sign, marking or step a card tests"
FIGSKIP = {
 "janis3:118:118.3": "photograph of three commercial power-assisted cannula tips; a product photograph",
 "janis3:118:118.8": "before and after photographs of fat grafting to accentuate musculature; a result only, and no card tests high-definition liposuction",
 "janis3:120:120.5": "the PDF holds only the caption and the panel letters B and C; there is no image to place",
 "janis3:122:122.5": "medial thigh lift markings; no card in this chapter tests the medial thigh lift",
 "janis3:122:122.6": "skin avulsion technique of the medial thigh lift; no card in this chapter tests the medial thigh lift",
 "janis3:122:122.7": "breast reconstruction patterns in massive-weight-loss patients; no card in this chapter tests the massive-weight-loss breast",
 "review_prs:30:30.4": "femoral triangle and saphenous vein for thighplasty; no card in this chapter tests thigh lift anatomy",
 "neligan5_2:V2-25.2:25.2.5": "photograph of a patient examined in front of a mirror; no sign or finding",
 "neligan5_2:V2-25.2:25.2.7": "computer imaging software screen; no sign, threshold or step",
 "neligan5_2:V2-25.2:25.2.9": "prone positioning and padding; no card tests positioning",
 "neligan5_2:V2-25.2:25.2.10": "blank intraoperative data sheet; a form",
 "neligan5_2:V2-25.2:25.2.13": "Liposonix ultrasonic liposuction machine; an equipment photograph",
 "neligan5_2:V2-25.2:25.2.14": "VASER system console; an equipment photograph",
 "neligan5_2:V2-25.2:25.2.15": "patient presenting with back rolls; no card tests back-roll liposuction",
 "neligan5_2:V2-25.2:25.2.16": "positioning for suction of back rolls; no card tests positioning or back rolls",
 "neligan5_2:V2-25.2:25.2.17": "female versus male hip configuration photographs; no card tests sex differences in hip contour",
 "neligan5_2:V2-25.2:25.2.19": "masculinized female buttock contour photographs; no card tests this deformity",
 "neligan5_2:V2-25.3:25.3.5": "preoperative marking photograph of one SAFE liposuction patient; no marking rule a card tests",
 "neligan5_2:V2-27:27.15": "flowchart of situations leading to secondary abdominal contour surgery; no card tests secondary abdominoplasty",
 "neligan5_2:V2-27:27.19": "female abdominal aesthetic units for liposuction; no card tests aesthetic units",
 "neligan5_2:V2-27:27.20": "male abdominal aesthetic units for liposuction; no card tests aesthetic units",
 "neligan5_2:V2-27:27.21": "umbilical hernia repair with a Ventralex patch; a product photograph",
 "neligan5_2:V2-27:27.23": "schematics of waistline narrowing in abdominoplasty; no card tests waist narrowing",
 "neligan5_2:V2-27:27.27": "abdominal dimensions measured 6 months after abdominoplasty; author's measurements, no card tests them",
 "neligan5_2:V2-28:28.2": "operating room lighting set-up; no board content",
 "neligan5_2:V2-28:28.4": "contour of the inguinal folds in definition lipoabdominoplasty; no card tests abdominal etching",
 "neligan5_2:V2-28:28.5": "alignment points B1 to B2 and C1 to C2 at closure of definition lipoabdominoplasty; no card tests this technique",
 "neligan5_2:V2-28:28.6": "back demarcation in definition liposuction; no card tests etching",
 "neligan5_2:V2-28:28.7": "Pillet (hyperextended) position; no card tests positioning",
 "neligan5_2:V2-28:28.8": "linea alba liposuction in definition lipoabdominoplasty; no card tests abdominal etching",
 "neligan5_2:V2-28:28.9": "semilunar line liposuction in definition lipoabdominoplasty; no card tests abdominal etching",
 "neligan5_2:V2-28:28.10": "definition of the semilunar lines; no card tests abdominal etching",
 "neligan5_2:V2-28:28.12": "subcostal lozenge liposuction; no card tests abdominal etching",
 "neligan5_2:V2-28:28.16": "star-shaped omphaloplasty; no card tests umbilicoplasty design",
 "neligan5_2:V2-28:28.17": "shape of the new navel in star-shaped omphaloplasty; no card tests umbilicoplasty design",
 "neligan5_2:V2-31:31.3": "presentation photographs of an overweight patient; no sign or marking",
 "neligan5_2:V2-31:31.4": "presentation photographs of one patient's goals; no sign or marking",
 "neligan5_2:V2-31:31.5": _RES, "neligan5_2:V2-31:31.6": "presentation photographs of six massive-weight-loss patients; no sign or marking",
 "neligan5_2:V2-31:31.7": "apple and pear fat-deposition photographs; no card tests fat-deposition pattern",
 "neligan5_2:V2-31:31.9": "photographs of six panniculi; no sign or marking", "neligan5_2:V2-31:31.10": "photographs of six buttock shapes; no sign or marking",
 "neligan5_2:V2-31:31.11": "photographs of six back-roll presentations; no sign or marking",
 "neligan5_2:V2-31:31.23": "three-point umbilical fixation sutures; no card tests umbilical inset",
 "neligan5_2:V2-31:31.25": "lateral decubitus positioning; no card tests positioning",
 "neligan5_2:V2-32:32.1": "preoperative photo series of one patient; no sign or marking",
 "neligan5_2:V2-32:32.6": "temporary Opsite dressing for turning the patient; a dressing photograph",
 "neligan5_2:V2-32:32.11": "the Scarpa lift for thigh contouring; no card tests it",
 "neligan5_2:V2-32:32.12": "straight versus arch-shaped back scar; no card tests back scar design",
 "neligan5_2:V2-33:33.5": "towel clamps checking the markings in the operating room; no rule a card tests",
 "neligan5_2:V2-34:34.2": "skeletal changes after massive weight loss; no card tests them",
 "neligan5_2:V2-34:34.3": "buttock implant position; no card in this chapter tests buttock implants",
 "neligan5_2:V2-34:34.7": "Centeno gluteal aesthetic unit classification; belongs with buttock augmentation, no card in this chapter",
 "neligan5_2:V2-34:34.8": "Mendieta buttock shape classification; belongs with buttock augmentation, no card in this chapter",
 "neligan5_2:V2-34:34.9": "Mendieta gluteus maximus and pelvic height evaluation; belongs with buttock augmentation, no card in this chapter",
 "optech3:P5-14:T2": "skin closure and incisional VAC after super-obese panniculectomy; no step a card tests",
 "optech3:P5-15:2": "prone positioning safety measures; no card tests positioning",
}
for _fid in ["neligan5_2:V2-25.3:25.3.7", "neligan5_2:V2-25.3:25.3.8", "neligan5_2:V2-25.3:25.3.9", "neligan5_2:V2-25.3:25.3.10",
             "neligan5_2:V2-27:27.5", "neligan5_2:V2-27:27.6", "neligan5_2:V2-27:27.7", "neligan5_2:V2-27:27.8", "neligan5_2:V2-27:27.9", "neligan5_2:V2-27:27.10",
             "neligan5_2:V2-27:27.12", "neligan5_2:V2-27:27.14", "neligan5_2:V2-27:27.16", "neligan5_2:V2-27:27.17", "neligan5_2:V2-27:27.18", "neligan5_2:V2-27:27.24",
             "neligan5_2:V2-27:27.25", "neligan5_2:V2-27:27.37", "neligan5_2:V2-27:27.38", "neligan5_2:V2-27:27.39", "neligan5_2:V2-27:27.40", "neligan5_2:V2-27:27.41",
             "neligan5_2:V2-28:28.18", "neligan5_2:V2-28:28.19", "neligan5_2:V2-28:28.20", "neligan5_2:V2-28:28.21", "neligan5_2:V2-28:28.22",
             "neligan5_2:V2-31:31.27", "neligan5_2:V2-31:31.28", "neligan5_2:V2-31:31.29", "neligan5_2:V2-31:31.30", "neligan5_2:V2-31:31.31", "neligan5_2:V2-31:31.32",
             "neligan5_2:V2-32:32.13", "neligan5_2:V2-33:33.12", "neligan5_2:V2-33:33.13", "neligan5_2:V2-33:33.14", "neligan5_2:V2-34:34.12", "neligan5_2:V2-34:34.13",
             "optech3:P5-12:3", "optech3:P5-13:4", "optech3:P5-16:4"]:
    FIGSKIP[_fid] = _RES
TBLSKIP = {
 "janis3:122:tbl122.4": "Pittsburgh rating scale of the massive-weight-loss breast; no card in this chapter tests the breast",
 "janis3:122:tbl122.5": "surgical approach to the massive-weight-loss breast; no card in this chapter tests the breast",
 "janis3:122:tbl122.6": "components to treat massive-weight-loss breasts; no card in this chapter tests the breast",
 "neligan5_2:V2-27:tbl27.2": "list of historical milestones of abdominoplasty; no classification or threshold",
 "neligan5_2:V2-27:tbl27.7": "sex comparison of abdominal skin, diastasis, fat and waist-hip ratio; no card tests it",
 "neligan5_2:V2-28:tbl28.1": "the author's own series of definition lipoabdominoplasty results",
}
NOTES += [
 "2026-10-21 figure rerun (Card Instructions v15, U.9) with the full proposed scope plus Grabb ch74 and Netter plate 529: no Text or Extra was changed and no card was added.",
 "Grabb ch74 (Principles of Plastic Surgery After Massive Weight Loss) has no cards and no figures; its Tables 74.1 and 74.2 were added to this scope and placed on the nutrition and combined-procedure cards.",
 "Figures placed from outside the scope because they show a card's fact: Janis Fig 127.1 (cryolipolysis applicators) on the five cryolipolysis cards; Janis Figs 118.6 and 118.7, which the figure index misses, on the liposuction technique cards.",
 "Figures reused from the collection by file name (not in this package): Grabb Figs 75.1 and 75.5, Janis Fig 120.10, Neligan V2 Figs 25.2.1 and 25.2.2, Netter plates 258, 260 and 405.",
 "Hand-written notes already carry Grabb Figs 75.1 and 75.2 and Table 75.1 as pasted images and a hand-typed table; those were not added a second time.",
 "Discrepancies seen in the tables and figures, recorded and not changed: wet technique blood loss ~25% (Grabb Table 75.1, card x!qaBH,x+0) versus 4-30% (Janis Table 118.2, Neligan Table 25.2.1, PRS Essentials Table 1); dry technique 20-40% (Grabb, Janis) versus 20-45% (Neligan, PRS Essentials); superwet ~1-4% (Grabb) versus 1% or under 1% (others); lower abdominoplasty incision 5 to 7 cm from the vulvar commissure (Grabb Fig 75.3, card xNs7QAfwUu) versus 7 to 8 cm above the vulvar notch (Neligan V2 Fig 28.3).",
 "Book misprints copied as printed: Grabb Table 74.1 'Iron sulfate 325 m PO daily' (the unit is cut off in the book); Grabb Table 74.2 'vertical thigh left'; Janis Table 118.1 '1 mL infiltrated 1 mL aspirate' (no colon); Janis Table 122.2 BMI rows '30-34.9' and '34-39.9' (overlapping); Neligan Table 27.3 'Overal R/O rate'; Neligan Table 27.7 not placed.",
 "No figure was found for the history cards (Fischer, Illouz); they keep their existing images.",
 "Content that chapters 11, 49, 109 and others added after Oct 4 to eight notes this plan updated in Oct (xXRkar5fCT, H}e9l;1CCK, kf+q/;<fF&, YZ5DbrpdXj, aOgVX05lg3, pcFPsmif7q, x*V3>Z71Ef, tixUvpQeJY) is carried in this plan, so the rebuild does not drop it.",
]
