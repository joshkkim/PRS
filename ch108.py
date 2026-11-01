import sys, os; sys.path.insert(0, os.path.expanduser("~/mnt/Anki/_ClaudeProject/scripts")); import upd
SOURCES = ["Grabb ch108", "ISE Chest and ab wall recon deck (2010-2024), chest, sternum, back and congenital chest items", "Hoppe in-service review: Chest/abdomen/gyn"]
G = " [Grabb Ch. 108]"; I = " [ASPS in-service rationale]"; H = " [Hoppe in-service review]"
XT = {}
CW = "!!PSU::Board.Recall::Chest.Wall"
def fig(n, cap, w=420): return f'Figure {n}. {cap}<br><img src="GrabbSmith9_ch108_fig{n}.png" style="width: {w}px;">'
F1 = fig("108.1", "Musculoskeletal anatomy of the chest wall.", 560)
F3 = fig("108.3", "Sternal reconstruction with bilateral pectoralis major advancement flaps. A. Defect with exposed sternum, rib cartilages, and pericardium after coronary artery bypass graft surgery. B. Right split pectoralis advancement flaps. C. Inset of bilateral pectoralis advancement flaps.", 560)
F4 = fig("108.4", "Cross-sectional musculoskeletal anatomy at the cervical, thoracic, and lumbar levels.", 460)

NEW = [
# ---------------- anatomy and principles
dict(t="Ribs 1 to 7 are {{c1::true}} ribs, ribs 8 to 10 are {{c2::false}} ribs and ribs 11 and 12 are {{c3::floating}} ribs.",
     g="The first seven ribs are true ribs that are directly attached to the body of the sternum. The eighth, ninth, and tenth ribs are considered as false ribs as they are attached to the inferior portion of the sternum via the costal cartilages. The 11th and 12th ribs are known as floating ribs as they do not directly articulate with the sternum."+G+"<br>"+F1),
dict(t="The primary muscles of respiration are the {{c1::diaphragm}} and the {{c1::intercostal}} muscles.", x="accessory inspiratory: scalene, pectoralis major, sternocleidomastoid",
     g="The primary muscles of respiration include the diaphragm and the intercostal muscles. Accessory inspiratory muscles include the scalene, pectoralis major, and sternocleidomastoid muscles."+G),
dict(t="The intercostal nerve runs between the {{c1::internal}} and {{c1::innermost}} intercostal muscles.",
     a="The ventral ramus runs between the internal and innermost internal intercostal muscles before crossing over the internal thoracic vessels and penetrating through the intercostal muscles to supply the anterior chest skin."+I+"<br>Intercostal nerve located between internal and innermost muscles"+H, tags=[CW]),
dict(t="Skeletal chest wall reconstruction is indicated for defects larger than {{c1::5 cm}} or involving more than {{c2::four}} ribs.", x="anterior or lateral chest wall",
     g="Traditionally, the indications for chest wall skeletal reconstruction include defects larger than 5 cm in diameter or involving more than four to five ribs on the anterior or lateral chest wall."+G,
     a="Generally, reconstruction of the lateral bony chest wall seems necessary if four or more consecutive ribs are resected or if the diameter of the total defect is larger than 5 cm."+I+"<br>Skeletal recon of chest wall usually indicated if 4 ribs or > 5cm"+H, tags=[CW]),
dict(t="Without skeletal reconstruction, a large chest wall defect causes flail chest with {{c1::paradoxical}} respiration.",
     g="Without reconstruction, patients may experience flail chest, which leads to paradoxical respiration and abnormal ventilation."+G),
dict(t="Posterior chest wall defects often need no skeletal reconstruction because of support from the thoracic spine and {{c1::scapula}}.",
     g="In contrast, skeletal chest wall defects along the posterior chest wall often do not require reconstruction due to support from the thoracic spine and scapula."+G,
     a="Posterior chest wall defects under the scapula (above the fourth rib) and anterior chest wall wounds under the pectoralis major do not require skeletal reconstruction"+I),
dict(t="Previously irradiated chest walls tolerate larger skeletal defects because radiation {{c1::fibrosis}} stiffens the chest wall.", x="no paradoxical motion",
     g="Lastly, patients with previously irradiated chest walls often tolerate larger defects due to rigid skeletal stability from the radiation-induced fibrosis."+G,
     a="In patients who have had radiation therapy, larger defects may be tolerated without rigid chest wall stabilization owing to fibrosis. As many as five ribs may be resected in patients who have undergone radiation therapy before reconstruction is considered because increased fibrosis produces chest wall stiffness."+I, tags=[CW]),
dict(t="The part of the chest wall most susceptible to flail mechanics after resection is the {{c1::lateral}} chest wall.",
     a="The lateral thoracic wall is most susceptible to such alterations since it the most mobile part of the chest wall. Anterior and posterior defects are typically better tolerated than lateral defects."+I),
# ---------------- skeletal materials
dict(t="Synthetic mesh for chest wall reconstruction is used only in {{c1::clean}} wounds, whereas contaminated wounds receive {{c2::biologic}} mesh.",
     g="Conventionally, synthetic materials are used in a clean wound with no contamination. In wounds with contamination, biologic meshes are used. These materials can revascularize and incorporate into the patient, providing a greater resistance to infection."+G, tags=[CW]),
dict(t="In a bilayer synthetic chest wall repair, the deep layer against the lung is {{c1::PTFE}}, which limits erosion and visceral adhesions.", x="watertight but no tissue ingrowth, prone to seroma",
     g="For the deep mesh, PTFE is typically used to prevent erosions and adhesions to the deep viscera."+G),
dict(t="{{c1::Methyl methacrylate}} is sandwiched between two mesh layers to add rigidity to a chest wall reconstruction.", x="risks excessive rigidity, fracture, infection and pain",
     g="Methyl methacrylate is typically placed between two layers of the mesh to further strengthen the rigidity of the reconstruction. However, it is associated with excessive rigidity, fracture of the construct, higher risk of infection, and increased pain."+G),
dict(t="The ideal chest wall prosthetic is semirigid, malleable, inert and {{c1::radiolucent}}.", x="Le Roux and Sherma",
     g="Le Roux and Sherma had defined the characteristics of an ideal prosthetic material: (1) semirigidity to prevent paradoxical movement, (2) malleability for contouring at the time of operation, (3) inertness to promote tissue ingrowth, and (4) radiolucency to recreate an anatomic reference."+G),
dict(t="Among biologic meshes for chest wall reconstruction, bovine and porcine xenografts are favored over allograft for tensile strength and resistance to {{c1::bulging}}.",
     g="Studies have shown that bovine or porcine meshes are favored over allografts due to their superior tensile strength and resistance against bulging."+G),
# ---------------- soft tissue
dict(t="Skin grafts are avoided for chest wall coverage in patients who need adjuvant {{c1::radiation}}.", x="muscle or myocutaneous flaps preferred, especially over mesh",
     g="In patients with need of adjuvant radiation, skin grafts are avoided because they generally do not lead to successful reconstruction in the setting of radiation. Therefore, soft tissue reconstruction with muscle or myocutaneous flaps is preferred in these patients, especially those with mesh or hardware placement for the skeletal chest wall reconstruction."+G),
dict(t="A late ulcer in an irradiated chest wall first requires {{c1::biopsy}} to rule out malignancy.", x="then excise all radiation-damaged tissue",
     a="If a patient presents with a late ulcer after radiotherapy, malignancy needs to be ruled out. A biopsy of the ulcer edge should be performed. Once malignancy has been ruled out, excision of all radiation-damaged tissue, rather than just the ulcer, will result in more durable reconstructive outcomes."+I, tags=[CW]),
dict(t="The serratus anterior is a Mathes and Nahai type {{c1::III}} muscle supplied by the lateral thoracic and thoracodorsal serratus branches.",
     g="Serratus anterior: III. Muscle. Lateral thoracic vessels, serratus vessels. (Table 108.2)"+G,
     a="The lateral thoracic artery is one of two dominant pedicles supplying the serratus anterior muscle (Mathes/Nahai type III)."+I),
dict(t="The external oblique flap is a Mathes and Nahai type {{c1::IV}} flap.", g="External oblique: IV. Myocutaneous. Perforators of lumbar vessels. (Table 108.2)"+G),
dict(t="The omental flap is based on the right or left {{c1::gastroepiploic}} vessels.", x="needs a skin graft, risks hernia and bowel injury",
     g="The omental flap can be pedicled superiorly into the mediastinum using either the right or left gastroepiploic vessels. While the omental flap provides advantages of well- vascularized coverage of large defects, it requires a skin graft or the native chest skin for soft tissue coverage."+G, tags=[CW]),
dict(t="A latissimus dorsi flap is unreliable for chest wall coverage after a prior {{c1::posterolateral thoracotomy}}.",
     a="Although a latissimus dorsi musculocutaneous flap would provide an adequate amount of tissue from outside of the field of radiation, it would be unreliable in the setting of prior posterolateral thoracotomy, unless there is documentation that the latissimus was spared."+I, tags=[CW]),
# ---------------- sternum
dict(t="Sternal wound infection complicates {{c1::1% to 4%}} of cardiac operations.", x="threefold increased risk of death over 4 years",
     g="Currently, the incidence of sternal wound infection ranges between 1% and 4% after cardiac surgery, and these patients have a threefold increased risk of death in a 4-year follow-up period."+G),
dict(t="The most common organisms in post-sternotomy mediastinitis are {{c1::Staphylococcus aureus}} and Staphylococcus epidermidis.",
     a="The most common organisms are Staphylococcus aureus and Staphylococcus epidermidis, but mixed gram-positive and gram-negative infections are not uncommon."+I),
dict(t="A type {{c1::1}} sternal wound occurs in the first few days, with serosanguinous drainage and no cellulitis or osteomyelitis.", x="Pairolero classification; local wound care and antibiotics",
     g="type 1—characterized by mild erythema with serosanguinous incisional drain during the first few days of surgery. In general, patients with type 1 wound can be treated with conservative treatments including local wound care and oral antibiotics."+G,
     a="Early – 1st few days, negative cultures, debride and rewire"+H, tags=[CW]),
dict(t="A type {{c1::2}} sternal wound occurs in the first few weeks, with cellulitis, purulence and positive cultures.",
     g="type 2—characterized by cellulitis, purulence, and positive bacterial cultures within the first few weeks of surgery"+G,
     a="Intermediate – few weeks, positive cultures, washout/VAC, delayed flap"+H, tags=[CW]),
dict(t="A type {{c1::3}} sternal wound occurs months to years after surgery, with sinus tracts and chronic osteomyelitis.",
     g="type 3—characterized by chronic wound infection with sinus tracts, osteomyelitis, and cellulitis occurring months or years after surgery."+G,
     a="Late – months to years, sinus tracts, osteo, debridement, closure"+H, tags=[CW]),
dict(t="The first step for a type 2 or 3 sternal wound is aggressive {{c1::debridement}} with removal of sternal wires and hardware.",
     g="For patients with type 2 or 3 wounds, aggressive debridement is the first and foremost step prior to considering reconstruction. Any indwelling sternal wires and hardware should be removed."+G,
     a="Broad-spectrum antibiotic therapy to include coverage of MRSA infection and Pseudomonas should be instituted. Nevertheless, debridement is the mainstay of therapy."+I),
dict(t="The workhorse flap for sternal reconstruction is the {{c1::pectoralis major}} flap.",
     g="The workhorse flap for sternal reconstruction is the pectoralis major flap."+G+"<br>"+F3, tags=[CW]),
dict(t="The pectoralis major turnover flap is based on the {{c1::internal mammary perforators}}, and the advancement flap on the {{c2::thoracoacromial}} vessels.",
     g="There are two types of pectoralis flap: (1) the pectoralis major turnover flap based on the internal mammary perforators and (2) the pectoralis major advancement flap based on the thoracoacromial vessels."+G+"<br>"+F3,
     a="Turnover pectoralis flaps for sternal reconstruction based on the internal mammary perforators are generally well perfused."+I, tags=[CW]),
dict(t="Pectoralis major advancement flaps reliably cover only the {{c1::superior two-thirds}} of the sternum.",
     g="In general, the pectoralis major advancement flaps cover the superior two-thirds of the sternum. Bilateral pectoralis advancement flaps would not adequately provide coverage over the xiphoid process."+G+"<br>"+F3, tags=[CW]),
dict(t="A pectoralis turnover flap and a rectus abdominis flap are unavailable on the side where the {{c1::internal mammary artery}} was harvested.",
     g="In general, the pectoralis major turnover flap is not available in patients with sternal wounds as the ipsilateral internal mammary artery has been frequently harvested as bypass grafts. In general, the rectus abdominis flap is not performed on the side with previous harvest of the internal mammary vessels."+G,
     a="A left rectus abdominis turnover flap would not be an appropriate option for two reasons: 1) the left IMA has been harvested, thereby compromising the superior epigastric vessel on which this flap would be based"+I, tags=[CW]),
dict(t="A sternal defect from clavicle to xiphoid after left internal mammary harvest is covered with a {{c1::right vertical rectus abdominis}} flap.",
     g="The most appropriate option for this patient is right vertical rectus abdominis flap. Given that the left internal mammary artery has been used, left vertical rectus abdominis flap and left pectoralis turn-over flap are not available. Owing to the size of the defect, right vertical rectus abdominis flap can provide sufficient soft tissue coverage from the clavicle to the xiphoid process."+G, tags=[CW]),
dict(t="A total sternal defect after failed bilateral pectoralis flaps is covered with an {{c1::omental}} flap and skin graft.",
     a="The most appropriate option in the patient described is an omental flap with skin grafting. An omental flap has an axial blood supply that is not compromised (the gastroepiploic) and the ability to completely span the defect and obliterate the dead space; the skin graft provides the skin coverage needed to complete the reconstruction."+I, tags=[CW]),
dict(t="After sternal wound infection, rigid sternal fixation is reserved for {{c1::sternoclavicular or sternomanubrial}} instability.", x="most surgeons use soft tissue flaps alone",
     g="Owing to the concerns of foreign bodies within the infected wound, the majority of reconstructive surgeons prefer sternum reconstruction with soft tissue flaps only. Therefore, sternal stabilization is only reserved for patients with instability of the sternomanubrial or sternoclavicular joints, which can lead to destabilization of the shoulder and upper extremity."+G),
dict(t="Recurrent sternal dehiscence after pectoralis flap coverage is more frequent in obese {{c1::women}} with large pendulous breasts.",
     a="Jones et al. found that recurrent dehiscence after tissue-flap coverage of the sternum occurs more frequently in obese women with large pendulous breasts. An association between female sex and recurrent wound dehiscence was also found in the study."+I),
# ---------------- posterior trunk
dict(t="The trapezius extends from the occiput to the {{c1::T7}} vertebra, and the latissimus dorsi attaches from T7 to L5.",
     g="In the midline of the cervical region, the trapezius muscle is located the most superficial and extends from the occiput to the T7 vertebrae. In the midthoracic region, the latissimus dorsi muscle is attached to the spinous processes of vertebrae T7 to L5 and overlaps with the trapezius muscle from T7 to T12."+G+"<br>"+F4),
dict(t="The workhorse flap for posterior cervical defects is the {{c1::trapezius}} flap, based on the superficial branch of the transverse cervical artery.",
     g="In general, a muscle or musculocutaneous rotation flap based on the superficial branch of the transverse cervical artery is the workhorse flap for the reconstruction of the posterior cervical region."+G, tags=[CW]),
dict(t="The trapezius is a Mathes and Nahai type {{c1::II}} muscle.", g="Trapezius: II. Muscle or myocutaneous. Transverse cervical vessels, intercostal perforators. Cervical and thoracic regions. (Table 108.3)"+G),
dict(t="The workhorse flap for midline spinal wounds with exposed hardware is the {{c1::paraspinous}} muscle flap.",
     g="For the midline defects, the paraspinous muscle flap is the workhorse flap."+G+"<br>"+F4, tags=[CW]),
dict(t="Paraspinous muscle flaps are mobilized by incising the fascia at the {{c1::lateral}} border so the muscles can be medialized.",
     g="The skin and subcutaneous tissue above the muscles are dissected off until the lateral border is encountered. Then, the fascia is incised to allow for medialization of muscles into the midline defect."+G),
dict(t="The reverse latissimus dorsi flap is based on segmental paraspinous perforators located about {{c1::5 cm}} from the midline.", x="covers lower thoracic and thoracolumbar defects, not lumbosacral",
     g="The segmental intercostal and paraspinous blood vessels are typically used for the design of the reverse latissimus dorsi flap. These vessels are typically located 5 cm from the midline, and the flap can be used to cover lower thoracic defects."+G,
     a="The latissimus flap is a Mathes/Nahai type V flap that can be transferred on its dominant pedicle (thoracodorsal artery) or on multiple segmental paraspinal perforators."+I, tags=[CW]),
dict(t="For posterior trunk defects, the omental flap is tunneled {{c1::retroperitoneally}} through the lumbar fascia and is a last resort.",
     g="The omental flap can be based either the left or right gastroepiploic vessels and tunneled retroperitoneally through the lumbar fascia. Owing to the complexity of the procedure, need for laparotomy, and possible donor-site complications including bowel injury, this option of reconstruction should be reserved as a last resort after exhausting all available reconstructive options."+G),
dict(t="The muscle flap for lower lumbar and lumbosacral defects with exposed hardware is the {{c1::gluteus maximus}}.", x="type III, superior and inferior gluteal arteries",
     g="The gluteus maximus muscle is a Mathes and Nahai type III muscle with the superior and inferior gluteal arteries as its blood supply. As it originates from the posterior superior iliac crest and inserts into the iliotibial tract and the great trochanter of the femur, it is a good muscle flap for coverage of lower lumbar defects with exposed bone or spinal instrumentation."+G),
dict(t="Free flaps to the lumbosacral region usually require an {{c1::arteriovenous loop}} because recipient vessels are scarce and short.",
     g="However, the majority of these patients required an arteriovenous loop to increase the length of the recipient vessel as the majority of these vessels are difficult to access and have short pedicle length."+G),
dict(t="A lumbosacral dehiscence with cerebrospinal fluid leak after spinal instrumentation is closed with bilateral {{c1::paraspinous muscle}} flaps plus skin advancement.",
     g="The most appropriate option for this patient is bilateral paraspinous muscle flap and skin advancement flap. Therefore, a combination of muscle and skin flaps is needed to provide a reliable muscle coverage over the dural repair and a reliable soft tissue coverage to prevent further wound dehiscence."+G, tags=[CW]),
dict(t="Chronic spinal hardware infection is defined as infection more than {{c1::6 months}} after hardware placement.",
     g="For patients with chronic hardware infections (>6 months after hardware placement), aggressive debridements with antibiotic irrigation, administration of intravenous antibiotics, and preoperative imaging to rule out any deep space infection should be performed."+G),
# ---------------- myelomeningocele
dict(t="Myelomeningocele is repaired within the first {{c1::48 hours}} of life, chiefly to prevent meningitis.",
     a="Postnatal repair of myelomeningocele is performed within the first 48 hours of life. Later repair is associated with worse outcomes."+I+"<br>The major indication to repair a myelomeningocele defect in the early postnatal period is to prevent infection and bacterial meningitis."+I, tags=[CW]),
dict(t="Myelomeningocele closure requires a vascularized layer between the dural and skin repairs, usually {{c1::paraspinous muscle and fascia}} flaps.",
     a="The major principle of myelomeningocele repair is to obtain a well-vascularized layer of soft-tissue coverage between the dural and skin repairs. The fascia overlying the paraspinous muscles can be turned over as flaps, followed by paraspinous muscle advancement flaps to cover the underlying dural repair."+I+"<br>Myelomeningocele should be covered with vascularized layer between dura and skin, usually paraspinous flaps"+H, tags=[CW]),
dict(t="Compared with postnatal repair, prenatal myelomeningocele repair reduces the need for {{c1::cerebrospinal fluid shunting}} and improves motor outcomes.",
     a="In this randomized trial, the authors found a decreased need for cerebrospinal fluid shunt placement and improved motor function outcomes."+I),
# ---------------- congenital chest wall
dict(t="The pathognomonic feature of Poland syndrome is absence of the {{c1::sternocostal head}} of the pectoralis major.",
     a="The pathognomonic feature is the absence of the sternocostal head of the pectoralis major muscle."+I, tags=[CW]),
dict(t="The hand anomaly associated with Poland syndrome is ipsilateral {{c1::brachysyndactyly}}.", x="short, webbed fingers",
     a="This complex includes breast and/or nipple-areola complex hypoplasia, absence of the sternal head of the pectoralis major, rib abnormalities, and syndactyly or symbrachydactyly, fused and shortened digits."+I+"<br>A variety of other ipsilateral chest wall and upper extremity malformations may be present, including absence of ribs two through five, foreshortening of the limb, brachysyndactyly, hypoplasia/aplasia of the breast and nipple-areola complex, and absence/hypotrophy of various trunk muscles including the latissimus dorsi, serratus anterior and external oblique."+I, tags=[CW]),
dict(t="Poland syndrome is sporadic, three times more common in {{c1::males}}, and attributed to {{c2::subclavian artery}} hypoplasia in the sixth week.",
     a="There is a male-to-female predilection of 3:1, with a right-sided predominance in boys of 2:1."+I+"<br>The patient suffers from Poland syndrome, which is a congenital disorder of unknown etiology with the prevailing theory being hypoplasia of the subclavian artery or its branches during the sixth week of embryogenesis."+I),
dict(t="Before planning a latissimus flap for breast reconstruction in Poland syndrome, confirm the muscle is present, since it may be {{c1::hypoplastic or absent}}.",
     a="One of the main ways to approach breast reconstruction in these patients is to utilize the latissimus muscle. However, the latissimus dorsi muscle can be hypoplastic or even missing completely."+I),
dict(t="The most common congenital chest wall deformity is {{c1::pectus excavatum}}, occurring in about 1 in 400 births.", x="more common in males, Marfan and Ehlers-Danlos association",
     a="Pectus excavatum is the most common congenital chest wall deformity, occurring in approximately 1 in 400 live births. The condition is more common in males, and there is a positive family history in 30 to 40% of patients."+I, tags=[CW]),
dict(t="The Nuss procedure corrects pectus excavatum with a retrosternal {{c1::support bar}} left in place for 2 to 4 years.",
     a="Treatment options have shifted from the traditional open technique involving sternal osteotomy and resection of abnormal costal cartilage to minimally invasive options such as the Nuss procedure and minimally invasive technique for repair of excavatum (MIRPE), which utilizes thoracoscopy and placement of intrathoracic retrosternal support bars to reposition the sternum and allow gradual remodeling over a period of 2 to 4 years."+I),
dict(t="Residual pectus excavatum contour deformity in an adult woman is camouflaged with a custom {{c1::silicone elastomer implant}}.",
     a="However, reinsertion of a correction bar is not always successful in correcting the thoracic deformity in post-adolescent patients whose bones have ossified, and is only done in extreme cases. Augmentation mammaplasty is also unsuccessful, regardless of implant volume, since, as stated above, only a small portion of the defect is actually caused by breast tissue asymmetry."+I),
]

PS = "The paraspinous muscles consist of iliocostalis, longissimus, and spinalis muscles, and it is a Mathes and Nahai type IV muscle flap. The blood supply of the paraspinous muscles include perforating vessels from the intercostal, thoracic, and lumbar vessels." + G
UPD = {
 "wHKpcjnW2+": dict(add=dict(g="The paraspinous muscles consist of iliocostalis, longissimus, and spinalis muscles, and they stabilize the spine during sitting and standing."+G+"<br>"+F4)),
 "p9X,Jpf)-w": dict(add=dict(g=PS)),
 "i5u1eEz+|_": dict(add=dict(g=PS)),
 "d6?n<yX*9t": dict(add=dict(g="The pectoralis major flap is a Mathes and Nahai type V muscle (the thoracoacromial vessels and perforators of the internal mammary vessels)."+G)),
 "H/uOIY+0g0": dict(add=dict(g="The blood supply of the trapezius muscle are the transverse cervical artery and the dorsal scapular artery."+G)),
 "kTD1rRtU/Y": dict(add=dict(g="The rectus abdominis flap is a Mathes and Nahai type III muscle, which is supplied by the deep inferior epigastric artery and the superior epigastric artery."+G)),
 "IBPOxbtv7R": dict(add=dict(g="The keystone flap is based on perforators randomly located in the area of the flap, and flaps are designed large to increase the number of perforators within the flap."+G)),
}
DUP_OK = ["The external oblique flap is a Mathes and Nahai type IV flap.", "The trapezius is a Mathes and Nahai type II muscle."]
NOTES = [
 "Rib count for skeletal reconstruction: Grabb says more than four to five ribs, in-service rationales say four or more ribs or more than four ribs. Card answer is 'more than four' with all sources attached.",
 "Sternal wound infection incidence: Grabb 1% to 4%; in-service rationales quote 0.2% to 3% and 0.2% to 8%. Card follows Grabb.",
 "The user's existing paraspinous cards give the blood supply as segmental from the thoracic and abdominal aorta; Grabb 9e wording is perforators from intercostal, thoracic and lumbar vessels. Consistent, Grabb sentence attached, text unchanged.",
 "Poland syndrome, pectus excavatum and myelomeningocele are in-service items from the chest and abdominal wall deck that are not in Grabb ch108; filed here as chest wall and posterior trunk topics.",
 "Abdominal wall, hernia, gynecomastia and perineal items from the same deck are left for the ch109 gap-check and other chapters.",
 "Janis and Michigan trunk chapters were not mined in this run.",
]

# ======================= FIGURE RERUN (U.9), 2026-10-31: ch108_r1.py (and ch108_r2.py) =======================
exec(open(os.path.join(upd.PLANS, "ch108_r1.py")).read())
# the rerun scope, written out here so figmanifest.py can read it from this file (same list as ch108_r1.py plus ch108_r2.py)
FIGSCOPE = ["grabb 108", "janis 61", "janis 63", "michigan 49", "neligan V4-10", "neligan V4-11", "neligan V4-12", "flaps 11", "flaps 17", "review_prs 12", "prs_essentials 13",
            "optech P5-01", "optech P5-02", "optech P5-03", "optech P5-04", "optech P5-05", "optech P5-06", "optech P5-32", "optech P5-33", "optech P5-34", "optech P5-35"]
TBLSCOPE = FIGSCOPE
