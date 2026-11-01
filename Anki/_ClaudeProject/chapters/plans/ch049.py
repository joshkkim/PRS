import sys, os; sys.path.insert(0, os.path.expanduser("~/mnt/Anki/_ClaudeProject/scripts")); import upd
SOURCES = ["Gap-check of the existing 219-note set against the fat grafting items in the ISE Skin, fat and cartilage, Cosmetic liposuction and abdominoplasty, Cosmetic facelift, Breast augmentation, Breast reconstruction, Eyelid and Lymphedema decks (2010-2024), and the Hoppe in-service review: Skin, fat and cartilage grafting"]
I = " [ASPS in-service rationale]"; H = " [Hoppe in-service review]"
XT = {}
BR = "!!PSU::Board.Recall::Fat.Grafting"

NEW = [
dict(t="In Parry-Romberg syndrome, free tissue transfer waits until the disease has {{c1::stabilized}}, whereas fat grafting can begin while it is still active.",
     x="fat grafting needs more procedures",
     a="Free tissue transfer performed once the disease has stabilized has been shown to be a highly satisfactory correction. However, in recent years, fat grafting has become a more utilized option. Although more procedures are required, it can begin in younger patients even if the disease is still active."+I+"<br>In Perry-Romberg, only perform free tissue transfer once stabilized, prior to that -> fat grafting"+H, tags=[BR]),
dict(t="The most common adverse outcome of fat grafting for progressive facial atrophy is {{c1::inadequate correction}} after a single procedure.",
     a="Complication rates of fat grafting are low, especially when compared with complications of free tissue transfer for reconstruction of facial deformities. The most common adverse outcome of fat grafting is likely to be inadequate correction with a single-stage procedure."+I, tags=[BR]),
dict(t="The most frequent mammographic finding after fat transfer breast augmentation is bilateral scattered {{c1::microcalcifications}}, followed by oil cysts.",
     x="microcalcifications are a late evolution of fat necrosis, usually absent on early postoperative screening",
     a="The most frequent mammographic finding in the breast parenchyma after augmentation mammaplasty with fat transfer is bilateral scattered microcalcifications followed by radiolucent oil cysts with or without microcalcification. Microcalcifications represent an evolution in the mammographic appearance of fat necrosis and are usually not present in early postoperative screening."+I, tags=[BR]),
dict(t="Compared with fat grafting, gluteal silicone implants carry more perioperative complications, most commonly {{c1::wound dehiscence}}.",
     x="wound dehiscence 9.6%, seroma 4.6%, infection 1.9%, hematoma 0.6%<br>more complications with subfascial than intramuscular or submuscular placement",
     a="The use of silicone implants confers a greater risk for perioperative complications than fat grafting alone. The most common complication is wound dehiscence, which has been reported to occur in 9.6% of patients. Complications are more common after subfascial placement than after intra- or submuscular placement. Seroma, infection, and hematoma occur in 4.6, 1.9, and 0.6% of patients, respectively."+I, tags=[BR]),
]

UPD = {
 "m2Ka8SXEv9": dict(add=dict(a="The most common complication of fat injection remains to be the resorption of the grafted fat, ranging from 30 to 70%."+I), tags_add=[BR]),
 "j+Z4ZHT1Mp": dict(add=dict(a="Highest risk for blindness during fat injection is in the glabella"+H)),
 "sW2fdgQZtx": dict(add=dict(a="Delivery of overly large amounts of fat into inadequate substrate can lead to inadequate revascularization and fat necrosis."+I+"<br>Injecting fat in too large of volumes will lead to localized fat necrosis"+H), tags_add=[BR]),
 "bQUR3FahAx": dict(add=dict(a="Placement of the graft in multiple small aliquots increases the availability for vascularity, and creating a lattice-like framework when depositing the grafts avoids large-volume deposits. Placement of the grafts in a few large-volume deposits is avoided to minimize fat necrosis and creation of fatty oil cysts."+I), tags_add=[BR]),
 "36zpcMgB99": dict(add=dict(a="Surgical technique recommendations for minimizing fatal pulmonary embolism include avoiding injecting into the muscle, using a single-hole cannula greater than 4.1 mm in diameter, avoiding downward angulation of the cannula, and only injecting when the cannula is in motion."+I)),
}
DUP_OK = []
NOTES = [
 "Gap-check only: the chapter already had 219 notes, 57 of them in-service pearls taken from the examination syllabi. Thirty fat grafting items across seven in-service decks were checked against the whole collection; four facts were missing.",
 "Gluteal implant complications were filed here, as the alternative to gluteal fat grafting, because the fact was not carded under chapter 75.",
 "No figures added: none of the new cards is in a figure-required category.",
]
# ---------------- figure rerun (Card Instructions v15, section U.9), 2026-10-10: figures and tables only
import figrun
_TB = '<table border="1" cellpadding="3" style="border-collapse:collapse;">'
def _tbl(cap, head, rows, foot=""):
    h = ("<tr>" + "".join(f"<th>{c}</th>" for c in head) + "</tr>") if head else ""
    b = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f"<b>{cap}</b><br>" + _TB + h + b + "</table>" + (f"<br>{foot}" if foot else "")
def _fig(cap, file, w=450): return f'{cap}<br><img src="{file}" style="width: {w}px;">'
_TJ107 = upd.tag("janis", 107)
K = {}
def _k(key, col, cap, file, w=450, tags=()): K[key] = (col, _fig(cap, file, w), file, list(tags))
def _t(key, col, html, ident, tags=()): K[key] = (col, html, ident, list(tags))
# ---- tables, typed from the page images
TG491 = _tbl("Table 49.1. Broad restorative and regenerative indications for autologous fat grafting.", ["Restorative", "Regenerative"], [
 ["Volume restoration to the face, breasts, hands, and other extremities", "Remodeling scar tissue, fibrosis, burns, and difficult wounds"],
 ["Correction of congenital deformities, eg, Treacher Collin syndrome", "Treatment of neuropathic pain"],
 ["In isolation or in combination with antiaging suspension/lifting techniques in aesthetic surgery, eg, “lift-and-fill” facelift", "Improvement of radiation-induced skin soft tissue injury"],
 ["Treatment of lipoatrophy, eg, HIV-AIDS", "Reduction of localized symptoms in autoimmune disease, eg, Raynaud phenomenon, scleroderma"],
 ["Correction of postliposuction deformities", "Cushioning or protection of sensitive or injury-prone structures"]])
TG492 = _tbl("Table 49.2. Complications of fat grafting.", ["Donor Site", "Recipient Site"], [
 ["Contour irregularity", "Fat necrosis (firmness/fibrosis, oil cyst formation, calcification)"],
 ["Hematoma/ecchymosis", "Contour irregularity"], ["Infection", "Infection"],
 ["Damage to underlying structures", "Hematoma/ecchymosis"], ["", "Prolonged swelling"], ["", "Intravascular injection, embolization"]])
TG611 = _tbl("Table 61.1. Recommended fat grafting techniques to minimize risk of fat embolism.", ["Recommendation", "Rationale"], [
 ["Inject fat into the subcutaneous plane only", "Safest location for fat placement to minimize risk of fat embolus"],
 ["Inject with large bore cannula &gt;4 mm diameter", "Less likelihood of bending downward to deeper location"],
 ["Position patient and incisions to create paths that avoid direct muscle injection; avoid downward angulation of the cannula; maintain constant three-dimensional awareness of cannula tip position", "Avoid unintentional injection into muscle and/or deep vessel injury that could allow intraluminal fat entry"],
 ["Favor roller pump over manual syringe injection for larger volumes (&gt;200 mL)", "Better control of tip placement and limiting hand fatigue"],
 ["Consider direct visualization of fat placement by ultrasound", "To confirm placement only in subcutaneous plane"]])
TG751 = _tbl("Table 75.1. Commonly used wetting solution techniques.", ["Technique", "Infiltrate Volume", "Estimated Blood Loss (as % of Aspirate Volume)"], [
 ["Dry", "No infiltrate", "~20-40"], ["Wet", "200-300 mL/area", "~25"], ["Superwet", "1 mL infiltrate: 1 mL aspirate", "~1-4"],
 ["Tumescent", "To skin turgor 2-3 mL infiltrate: 1 mL aspirate", "~1"]],
 "<sup>a</sup>The essential difference among these techniques centers on the amount of solution infused into the tissue and the resultant blood loss with aspiration.")
TN161 = _tbl("Neligan V2 Table 16.1. Coleman cannulas used by the authors in facial fat grafting.", [], [
 ["Coleman type I cannula", "Completely capped on the tip with a lip extending 180° over the distal aperture. This is the workhorse cannula for most facial fat grafting because it reduces the risk of iatrogenic traumatic injury to underlying structures."],
 ["Coleman type II cannula", "Similar to type I but it is partially capped. It has a lip extending over the distal aperture approximately 130–150°. This cannula is useful in the majority of situations, but it is a little more traumatic."],
 ["Coleman type III cannula", "Flat end (not capped) allowing dissection of tissues in cases of fibrotic tissue or old scars, or when subdermal infiltration is needed."],
 ["Coleman V-dissector and W-dissector", "Sharper cannulas used to release adhesions. Caution is needed to avoid injury to nerves and vessels."]])
TN162 = ("<b>Neligan V2 Table 16.2. Preoperative and postoperative patient’s instruction list.</b><br>" + _TB +
 "<tr><th>Preoperative care</th></tr><tr><td>• Consider obtaining medical evaluation and clearence<br>• Plan work and recovery arrangements<br>• Advise smoking cessation 4 weeks prior to surgery"
 "<br>• Avoid foods, drinks, and herbal supplements that can increase risk of bleeding and bruising. Avoid aspirin, ibuprofen, naproxen, motrin, blood thinners, vitamin E, omega-3, fish oil, and alcohol"
 "<br>• Avoid lotions, perfumes, hair products, etc., the day prior to surgery<br>• Nil by mouth after midnight"
 "<br>• On the day of surgery avoid wearing jewelry, piercings, make-up, lotions, contact lenses, hair products, deodorant, sunscreen</td></tr>"
 "<tr><th>Postoperative care</th></tr><tr><td>• Rest with the head elevated at 45°<br>• Apply intermittent cool (but not ice-cold) compresses to the face to reduce ecchymosis and swelling"
 "<br>• Dress donor site with foam and compressive garments<br>• Avoid pressure or trauma to the face. Caution when wearing glasses to avoid compression at the graft site"
 "<br>• Avoid facial dressings<br>• Avoid deep massage of the face for at least 3 months<br>• Avoid exercise for 2–4 weeks</td></tr></table>")
_t("GT491", "g", TG491, "<b>Table 49.1."); _t("GT492", "g", TG492, "<b>Table 49.2."); _t("GT611", "g", TG611, "<b>Table 61.1."); _t("GT751", "g", TG751, "<b>Table 75.1.")
_t("NT161", "a", TN161, "Neligan V2 Table 16.1."); _t("NT162", "a", TN162, "Neligan V2 Table 16.2.")
# ---- Grabb (49.1 and 75.1 already in the collection, referenced by name)
_k("G491", "g", "Figure 49.1. A 39-year-old woman with a history of breast cancer underwent bilateral implant-based reconstruction and left breast adjuvant radiation at an outside hospital, with significant radiation skin and soft tissue changes (A). She subsequently underwent staged revision reconstruction with bilateral latissimus muscle flap and tissue expander reconstruction (B). Finally, she underwent tissue expander to implant exchange with 80 mL of fat grafting to each of the upper breast poles, demonstrating improved contour and skin quality, particularly in the radiated left breast (C).", "GrabbSmith9_ch49_fig49.1.png")
_k("G751", "g", "Figure 75.1. These extensions, where the superficial subcutaneous plane is adherent to the underlying muscle fascia, are collectively called zones of adherence. These zones, which include the lateral gluteal depression, the gluteal crease, the distal posterior thigh, middle medial thigh, and inferolateral iliotibial tract, are much more susceptible to contour irregularities.", "GrabbSmith9_ch75_fig75.1.png", 460)
_k("G614", "g", "Figure 61.4. A. Gluteal vessels. B. Gluteal nerves. C. Danger triangle bounded by the posterior superior iliac spine, greater trochanter, and ischial tuberosity.", "GrabbSmith9_ch061_fig61.4.png", 500)
_k("G6111", "g", "Figure 61.11. (A) Ultrasound images demonstrating the tissue layers over the central buttock. (B) The same region is shown after initial fat injection into the deep subcutaneous plane, confirming proper placement.", "GrabbSmith9_ch061_fig61.11.png")
_k("G733", "g", "Figure 73.3. Grolleau classification of tuberous breast deformity.", "GrabbSmith9_ch073_fig73.3.png", 300)
# ---- Janis 107
_k("J1071", "j", "Figure 107.1. Liposuction access incisions are typically placed in areas easy to conceal.", "Janis_ch107_fig107.1.png", 450, [_TJ107])
_k("J1073", "j", "Figure 107.3. Zones of adherence. Liposuction in these areas has an increased risk for contour irregularities.", "Janis_ch107_fig107.3.png", 450, [_TJ107])
_k("J1075", "j", "Figure 107.5. A, The Coleman style I cannula is completely capped on the tip and has a lip that extends 180 degrees over the distal aperture. The Coleman style II cannula is similar, with a lip that extends 130 to 150 degrees over the distal aperture. The Coleman style III cannula is flat on the end to allow dissection of tissues in specific situations, for example, when pushing through scars or fibrous tissue. B, Structural fat placement is usually achieved using a blunt 17-gauge cannula with one distal aperture just proximal to the tip.", "Janis_ch107_fig107.5.png", 450, [_TJ107])
# ---- Neligan V1 ch22
_N22 = {1: "Large volume fat harvest and processing represents a logistical challenge in the operating room. A simple apparatus consists of a sterile collection chamber set up in-line on the sterile field. Machine-generated suction from a standard liposuction aspirator is applied through the system, and a standard liposuction cannula of 3 or 4 mm diameter used to harvest fat into the vessel (A). The aspirate is allowed to decant until the fat separates from the aqueous layer. The aqueous layer is then removed by aspiration with a suction cannula (B,C).",
 2: "An alternative to decanting the fat is to filter the fat in a medical grade sterile sieve.",
 3: "The sterile graft material can be handled by placing it in a vessel with a pour-spout (A), and then filling capped 30 mL syringe barrels from the back (B,C).",
 4: "For large-volume fat grafting, a 16-gauge blunt-tipped cannula can be used with the 30 mL syringes (A), and the fat should be easily flowable (B).",
 5: "For small-volume fat grafting, the Coleman processing method is highly efficient and reproducible. A tabletop centrifuge (A) with a sterile rotor and tubes, holds 10 mL syringes (B) and generates 1200 g-force at 3000 rpm. The fat is centrifuged for 3 minutes to separate the oil, fat, and aqueous layers. After draining the aqueous layer and wicking the oil with cotton gauze, the fat can be filled into 1 mL syringes (C), using a Luer connector or by filling the syringe from the back.",
 6: "For processing very small volumes for grafting, an easy method is filtering the fat graft on Telfa non-adherent gauze. This method yields a high retention rate, but lacks efficiency.",
 7: "(A–C) Head and neck cancer reconstruction using fat graft. This 57-year-old woman was treated for an aggressive squamous cell carcinoma with full-thickness cheek resection and reconstruction with a radial forearm free flap and subsequent radiation therapy. She presented 3 years after her cancer reconstruction, disease free, desiring further reconstruction, this time with fat grafting.",
 8: "(A–C) Intraoperative markings.", 9: "(A–C) Postoperative results 6 months after first-stage treatment.",
 10: "(A–C) Results 8 months after second round of fat grafting. All fat grafting procedures were done on an outpatient basis.",
 11: "(A) A 54-year-old woman 3 years status post left breast quadrantectomy and radiation therapy for invasive breast carcinoma. (B) Patient shown 5 months status post fat grafting with scar release of the left breast, and concurrent reduction of right breast for symmetry.",
 12: "Removal of breast implants and replacement with fat graft in the same procedure. (A–C) This 48-year-old woman had severe right breast capsular contracture with pain. This was a recurrent problem for this patient. She presented for explantation of the implants.",
 13: "(A–C) Patient 6 months after removal of 350 mL smooth round saline implants and simultaneous grafting of 380 mL of fat per breast.",
 14: "(A–C) The same patient shown 18 months after single-stage fat grafting.",
 15: "(A) A 45-year-old woman status post bilateral mastectomies. She has not been treated with radiation. (B) Patient is shown 3 years after breast reconstruction with external expansion (BRAVA) and three fat grafting treatments."}
for _n, _c in _N22.items(): _k(f"N22_{_n}", "a", f"Neligan V1 Figure 22.{_n}. {_c}", f"Neligan_V1_chV1-22_fig22.{_n}.png")
# ---- Neligan V2 ch16
_N16 = {1: "(A) The patient preoperatively. (B) Rejuvenation of the jawline and neck was accomplished with placement of structural fat along the border of the mandible back to the angle of the mandible and forward into the chin. Significant augmentation of the lower lip also adds to her improved proportion and rejuvenation.",
 2: "The patient (A) before and (B) 6 years after fat grafting to the lower face: 17 cc to chin; 12.5 cc to the left border of the mandible; and 8 cc to the lower lip.",
 3: "(A,B) This young woman presented for improved balance of her lower face; 5 cc of fat was placed into her anterior and inferior chin to elongate it. Note that the natural dimple was preserved.",
 4: "This 50-year-old woman had fat grafting to her upper and lower lips in three stages to minimize the postoperative swelling. (A) The patient before and (B) 15 months after her last fat grafting procedure.",
 5: "This 22-year-old woman presented after multiple reconstructive attempts at treating her Treacher Collins syndrome. (A) She presented with not only malproportion of her face, but also impending extrusion of hardware in her zygoma. (B) Diffuse fat grafting from the lateral lower eyelids extending out to the zygomatic arch not only reinforced the thin lateral eyelid skin, but also covered the obvious hardware visible through the thin cheek skin.",
 6: "(A) This patient presented with idiopathic facial atrophy with the primary involvement on the left side of the face. At her first procedure, 13 cc was placed into the left cheek and 4 cc into the right. At the second procedure, an additional 12.2 cc was placed diffusely over the left cheek and nothing further was done on the right. (B) Shows the patient 15 months after the second procedure."}
for _n, _c in _N16.items(): _k(f"N16_{_n}", "a", f"Neligan V2 Figure 16.{_n}. {_c}", f"Neligan_V2_chV2-16_fig16.{_n}.png")
# ---- Neligan V5 ch4
_N4 = {1: "Droplets ribbons with the survival zones (modified from Yoshimura). Only fat droplets 2–3mm across (approximately 10 μL) can totally revascularize and survive. Since grafting consists of delivering fat ribbons while retracting the cannula, the ribbons should not be more than 3mm wide. An isolated 1-mL fat graft droplet will have three zones; an outermost, fraction of mm thick, is where the fat will promptly revascularize and survive; a slightly deeper 1–1.5-mm thick zone where the fat will die before angiogenesis reaches it, but where the accompanying more ischemia resistant mesenchymal cells can survive till neovascularization nourishes them and will then differentiate into adipocytes. This is called the regenerating zone. Deeper than 1.5mm all cells will die. This is called the necrotic zone.",
 2: "The 1-mL/10-cm rule: simple geometry and conservation of matter. To deliver 1 mL (1000 mm3) of paste as 3-mm thick ribbons (10 mm2 cross-section) on graduated paper, the ribbon has to be 10 cm (100 mm) long. This regardless of the size of the grafting cannula and the rate of injection in mL/min. The smaller the syringe the greater precision in delivery.",
 3: "Graph of tissue compliance: percentage volume change from fluid addition vs. interstitial tissue pressure increase. Healthy intact subcutaneous tissue is most compliant. It is our buffer for edema, and can expand up to 50% before its interstitial pressure reaches levels that choke the circulation. On the other hand, scarred, radiated tissue, or muscle with its intact enveloping fascia, are much less compliant and are unable to accept much added tissue before their circulation comes to a standstill from increased interstitial pressure.",
 4: "Graft-to-recipient stoichiometry and graft survival. To survive, a graft (G) has to intimately contact with an appropriate recipient (R) to yield a surviving graft-recipient complex (RG). Adding more grafts to an established number of recipients will not increase the desired outcome of surviving grafts (RG). More than anything else, percentage graft survival is a reflection of the graft-to-recipient mismatch.",
 5: "Cicatrix to matrix. Beyond tissue deficiency, contour defects are tethered down by a complex fibrous scar. Mesh expansion of that fibrous cicatrix is crucial to correct the contour. Unfortunately, too aggressive a release destroys the nutritive vascular network and also leads to cavities where the grafts will die.",
 6: "The rate-limiting step effect. Widening the highway from five to seven lanes has no effect on ultimate traffic flow when a single-file passage downstream is the bottleneck. Similarly, graft additives and widely different fat harvesting and preparation methods, while in themselves possibly beneficial, have no effect on the clinical outcome because they are not rate-limiting steps.",
 7: "As the amount of fat grafted into a recipient site increases, the augmentation percentage (% augmentation) of that recipient (yellow line) and survival percentage (% survival) of the fat graft (white line) follow different curves. Grafting beyond the capacity of the recipient is counterproductive as both the % survival and the % augmentation precipitously drop.",
 8: "Diagram of the external expansion process and magnetic resonance image documenting external vacuum expansion (EVE) effect. EVE generates in situ an ideally vascularized scaffold that can be seeded with lipoaspirate to tissue engineer a breast mound.",
 9: "Following removal of an implant the breast tissue configuration changes from dome to disk. The laxity of the resultant disk is an internal expansion process that can be judiciously filled back with more surviving grafts.",
 10: "Palm measure of donor site surface and multiple needle-puncture liposuction harvest site entry points to harvest an even thin layer from a wide surface. LipoGrafter harvesting with constant low pressure, low airflow syringe connected to a collection bag through a valve.",
 11: "Comparing compacted centrifuged fat with loose sedimented fat and comparing the attributes of compacted vs. loose sedimented fat.",
 12: "Lipoaspirate sedimenting in collection bag. Note the absence of free oil and the gradation from deep yellow (low density adipocytes, full of oil) top, to near white (high-density pre-adipocytes, finer and less oil filled) at the bottom of the supernatant fat layer.",
 13: "Effect of injection technique. Left side: Surgeon A took 45 min to meticulously inject 300 mL of colored lipoaspirate using a 3-mL syringe mounted on a 2-mm wide, 15-cm long cannula through 10 needle puncture wounds (PW) entry sites and &gt; 3000 passes through the tissue. Right side: Surgeon B within 5 min injected the same amount using a 20-mL syringe mounted on a 4-mm 25-cm long cannula through two PW entry sites and about 30 passes.",
 14: "Injecting the graft: face clock diagram of 14 G needle puncture points for fat grafting entry sites. Grafting is done with a curved 2.5-mm, 20-cm long cannula connected to 3-mL syringe with an interposed valve that allows direct aspiration of the graft from the collection bag and its re-injection through the cannula.",
 15: "Reverse abdominoplasty with fat transfer (RAFT), the incision-free flap transfer procedure.",
 16: "Postoperative immobilization of the grafted breast with an adhesive bra brace that becomes rigid to mold it and prevent the deflation of its post operative swelling. The brace is applied on post op day 2-5, and most patients return 3-4 weeks later to have it removed and a new one reapplied for a total of 6-8 weeks of splinting.",
 17: "Case example of autologous fat transfer + external vacuum expansion (EVE). (A) young nulliparous woman with a 250 ml baseline breast volume (small B cups). (B) she used EVE for a total of 200 hrs. over the 15 days immediately prior to grafting and temporarily increased her breast volume to 650 ml. (C) 1 year follow up result. MRI confirmed an augmentation of about 250 ml/breast. (D) Pre and post mammograms show that the graft has increased the thickness of preglandular subcutaneous fat and also increased the radiolucency of her originally dense parenchyma.",
 18: "Case example of external vacuum expansion (EVE) + autologous fat transfer (AFT) + reverse abdominoplasty with fat transfer (RAFT). (A) Multiparous woman with AA breast cups and a BMI of 17 asking for maximal totally autologous breast augmentation. (B) 1-year follow-up, the combination of AFT + RAFT gave her a 320 mL/ breast augmentation. (D) Pre- and 1-year post-MRI document the augmentation with normal appearing fat and no fat necrosis or oil cysts.",
 19: "Case example of autologous fat transfer (AFT) with expansion reversal (ER). The AFT-ER procedure is ideally suited for women who wish to replace their implant with autologous fat. (E) Pre and post-MRIs document the replacement of the silicone implant augmentation with normal appearing well vascularized autologous tissue without cysts or fat necrosis."}
for _n, _c in _N4.items(): _k(f"N4_{_n}", "a", f"Neligan V5 Figure 4.{_n}. {_c}", f"Neligan_V5_chV5-4_fig4.{_n}.png", 500 if _n in (1, 3, 4, 7, 8, 9) else 450)
# ---- Operative Techniques
_OT = {"O15_T1": ("P1-15", "T1", "Tech Fig 1. Fat harvest."),
 "O15_T2": ("P1-15", "T2", "Tech Fig 2. A. Luer Lock plugged syringe and centrifuge carriers. B. Centrifuged syringes with ruptured adipocytes in the top layer and an aqueous layer at the bottom; fat to be injected is in the middle and then (C) transferred to 1-cc syringes."),
 "O15_T3": ("P1-15", "T3", "Tech Fig 3. Injection cannula."),
 "O15_T4": ("P1-15", "T4", "Tech Fig 4. Fat injection into the deep malar compartment."),
 "O15_T5": ("P1-15", "T5", "Tech Fig 5. Fat injection into the prejowl sulcus."),
 "O15_1": ("P1-15", "1", "Fig 1. A–D. A 54-year-old female seen prior to and following an extended SMAS facelift. Autologous fat (3 cc) was injected into the central deep malar compartment, and 2 cc of autologous fat were injected into the lateral aspect of the deep malar compartment."),
 "O32_T1": ("P4-32", "T1", "Tech Fig 1. A. Cross-sectional anatomy of the skin and subcutaneous fat. Liposuction fat harvesting for small-volume fat grafting of the breast should be performed in the deep subcutaneous fat layer while the subdermal and superficial fat layers are avoided to prevent donor site contour abnormalities such as dimpling. B. Technique for donor site autologous fat harvesting. The donor site tissue (abdominal tissue in this figure) is rolled between the thumb and index finger of the nondominant hand while the liposuction cannula makes broad passes between the digits."),
 "O32_T2": ("P4-32", "T2", "Tech Fig 2. A. Harvested and processed fat is slowly injected into any recipient site contour deformities through the access incision as the cannula is withdrawn. In this figure, the recipient site access incision is hidden in the anterior axillary line."),
 "O33_T5": ("P4-33", "T5", "Tech Fig 5. A–C. A 34-year-old woman with ptosis and asymmetry. D–F. She underwent bilateral mastopexy with minimal parenchymal dissection and 350cc of fat grafting to the left breast to balance the asymmetry in volume. Postoperative views are shown at 4 months."),
 "O36_1": ("P1-36", "1", "Fig 1. Upper eyelid anatomy. Sagittal section through the upper eyelid demonstrating the anterior and posterior lamella and the relationship with the orbital septum."),
 "O36_2": ("P1-36", "2", "Fig 2. Upper eyelid anatomy highlighting the relationship between the levator muscle, the tarsus, and lateral canthal tendon."),
 "O36_3": ("P1-36", "3", "Fig 3. Periorbital fat compartments of the lower eyelid and cheek. A. The medial suborbicularis oculi fat compartment (MSOOF). B. The deep medial cheek fat compartment. C. Addition of the MSOOF, DMC, and the lateral suborbicularis oculi fat compartment (LSOOF)."),
 "O36_4": ("P1-36", "4", "Fig 4. The arcus marginalis is shown on cadaveric dissection. It is the bony origin of the orbital septum, orbital periosteum, and the maxillary periosteum."),
 "O36_5": ("P1-36", "5", "Fig 5. The 7-step checklist for blepharoplasty planning. This examination included seven key findings: vector analysis, snap, distraction, scleral show, canthal tilt, lateral canthal-orbital rim distance, midface position, and vertical restriction."),
 "O36_T1": ("P1-36", "T1", "Tech Fig 1. Malar fat grafting port sites for injection."),
 "O36_T2": ("P1-36", "T2", "Tech Fig 2. A. Arcus marginalis on cadaveric specimen is shown after release from the medial canthus along the infraorbital rim to the level of the mid-pupil. B. Color map analysis of clinical patient following lower blepharoplasty with fat excision followed by arcus marginalis release."),
 "O36_6": ("P1-36", "6", "Fig 6. 3D color map of clinical patient following malar augmentation to the deep medial cheek, medial SOOF, and lateral SOOF."),
 "O36_7": ("P1-36", "7", "Fig 7. Representative patient example following periorbital rejuvenation. This patient underwent autologous fat grafting to the MSOOF, LSOOF, DMC, and temporal hollows."),
 "O38_1": ("P1-38", "1", "Fig 1. Correcting upper orbital hollowing. A. Patient with an unnaturally hollow upper eyelid appearance (“owl eyes”) following blepharoplasty performed by an unknown surgeon. B. Same patient seen after fat injections to the upper orbit."),
 "O38_2": ("P1-38", "2", "Fig 2. Filling the hollow lower orbit with fat. A. Patient with an unnaturally hollow and elderly infraorbital appearance. The lower eyelid appears “long,” and there is a distinct line of demarcation between the lower eyelid and the cheek. B. Same patient seen after face-lift and fat injections to the infraorbital area."),
 "O38_3": ("P1-38", "3", "Fig 3. Positioning patient for fat harvest. If the patient is carefully positioned in a semilateral decubitus position, fat can be simultaneously harvested from multiple sites including the hip waist, flank, inner knee, outer and inner thighs, buttocks, and inner knee. Obtaining fat from multiple sites is particularly important in thin patients with minimal fat stores or when multiple site fat grafting is being performed."),
 "O38_T1": ("P1-38", "T1", "Tech Fig 1. Fat harvesting instruments. A. Specially designed harvesting cannulas ranging in size from 2.1 to 2.4 mm are attached to 10-cc Luer-Lok syringes and are used to extract fat from donor sites using gentle syringe suction. Fat harvested with these cannulas easily passes through injection cannulas as small as 0.7 mm."),
 "O38_T2": ("P1-38", "T2", "Tech Fig 2. Centrifuging fat. Harvested fat is generally not uniform in character as extracted from donor sites as each syringe will contain a variable amount of fat, blood, local anesthetic, and ruptured fat cells (“oil”), and some type of processing is necessary to obtain uniform material for injection. Centrifugation allows separation of the “oil” and “water” fractions from the fat cells and concentrates high-density adipocytes (“stem cells”). A. Small portable countertop centrifuge. B. Close-up view of centrifuge rotor being loaded with unprocessed fat in 10-cc syringes."),
 "O38_T3": ("P1-38", "T3", "Tech Fig 3. Centrifuged fat. Harvested fat seen after centrifugation. Three layers can be seen in the centrifuged material: an upper “oil” layer (ruptured fat cells), a middle layer of intact fat cells, and a bottom layer of blood and local anesthetic."),
 "O38_T5": ("P1-38", "T5", "Tech Fig 5. Transferring centrifuged fat to 1-cc syringes. Fat is transferred from 10-cc Luer-Lok syringes into 1-cc Luer-Lok syringes after centrifugation, and the oil and water fractions have been discarded using a transfer coupling. Proper injection in the very small quantities that are needed in the face cannot be made with larger syringes."),
 "O38_T6": ("P1-38", "T6", "Tech Fig 6. Method of holding syringe to control volume expressed during injection. More control can be maintained, and overinjection better avoided, if the syringe is held with the end of the plunger in the palm of the hand. Held in this manner, a slight closing of the hand results in a small amount of fat only being expressed."),
 "O38_T7": ("P1-38", "T7", "Tech Fig 7. Incision sites and plan for injecting fat into the upper orbital (“upper eyelid”) area. Fat grafting of the upper orbital area is typically performed with a 4-cm 0.7-mm (22-gauge) cannula, and fat is placed deep in a suborbicularis oculi/preperiosteal plane. Typically, 2 to 3 cc of fat is placed in each upper orbit."),
 "O38_T8": ("P1-38", "T8", "Tech Fig 8. Incision sites and plan for injecting fat into the infraorbital (“lower eyelid”) area. Fat grafting of the infraorbital area is typically performed with a 4-cm 0.7-mm (22-gauge) cannula, and fat is placed deep in a suborbicularis oculi/preperiosteal plane. Typically, 2 to 3 cc of fat is placed on each side although occasionally more will be needed."),
 "O38_T9": ("P1-38", "T9", "Tech Fig 9. Incision sites and plan for injecting fat into the nasojugal (“tear trough”) areas. Fat grafting of the nasojugal “tear trough” area is typically performed with a 4-cm 0.7-mm (22-gauge) injection cannula, and fat is placed deep in a preperiosteal/suborbicularis oculi plane. Typically, 0.5 to 1.5 cc of fat is placed on each side depending on how far inferiorly and laterally the “tear trough” extends onto the cheek."),
 "O38_T10": ("P1-38", "T10", "Tech Fig 10. Filling the “tear trough” with Fat. A. Patient with hollow nasojugal groove (“tear trough”) and an unnaturally hollow and elderly infra-orbital appearance. B. Same patient seen after fat injections."),
 "O38_4": ("P1-38", "4", "Fig 4. Periorbital fat grafting case example. A. Patient with no previous surgery and hollow appearance around the eyes. B. Same patient seen after facial fat injections including the upper and lower orbit."),
 "O38_5": ("P1-38", "5", "Fig 5. Periorbital fat grafting case example. A. Patient with no previous surgery and hollow appearance around the eyes. B. Same patient seen after facial fat injections including to the upper and lower orbit."),
 "O38_6": ("P1-38", "6", "Fig 6. Periorbital fat grafting case example. A. Patient with previous upper and lower blepharoplasty and hollow appearance around the eyes. B. Same patient seen after facial fat injections including to the upper and lower orbit along with face-lift and forehead lift."),
 "O57_T1": ("P6-57", "T1", "Tech Fig 1. Percutaneous needle aponeurotomy. A. Cords and portals. B. Start distally with portal anesthetic injection. C. Insertion of 25-gauge needle with bevel perpendicular to cord. Left thumb is used to hold tension on the cord without extending the digit. D. Needle maneuvers. E. Ring finger manipulation to rupture cord."),
 "O71_3": ("P8-71", "3", "Fig 3. The major arteries of the face. These arteries arise from the external carotid system (in red) and the internal carotid system (in green)."),
}
for _key, (_ch, _f, _c) in _OT.items():
    _k(_key, "a", f"Operative Techniques {_c}", f"OpTech_ch{_ch}_fig{_f}.png", 500 if _key in ("O32_T1", "O36_1", "O36_2", "O36_3", "O36_5", "O71_3") else 450)
# ---- Flaps ch7
_F7 = {1: "FLAP vs PALF vs relaxing incisions: Z-plasty flap transposition (top) is compared with the PALF procedure (middle) and the fasciotomy/relaxing incisions (bottom), simulated on a surgical glove with incisions outlined with a blue marker. (A,B) In the classic Z-plasty flap transposition, a 5 cm vertical tightness is expanded to 7 cm at the expense of a horizontal tightness. PALF uses a series of small percutaneous nicks to mesh the deeper tissues that restrict advancement. (C,D) Mesh expansion of the restrictive subcutaneous tissue enlarges the flap from 8 to 11 cm, while leaving behind a network of small gaps where fat grafts can survive. (E,F) In the fasciotomies or relaxing incisions, instead of meshing the tissue with multiple tiny nicks, two large cuts are made.",
 2: "Scalp defect closed with PALF instead of a flap. (A) 4 × 5 cm scalp defect surrounded by scars from previous cancer excisions. (B) Wound edges approximated under extreme tension with retention sutures over bolster. (C) Percutaneously meshing 8 cm on both sides of the defect led to a tensionless closure with 5-0 nylon. (D) Uneventful healing 1 week postoperatively.",
 3: "(A,B) Palmar wound closed with PALF tissue regeneration instead of flap. Mesh expansion of the native palmar aponeurosis allowed tensionless closure with 5-0 nylon stitches. Lipofilling the gaps in the mesh pattern prevented recurrence of the tightness and helped regenerate the needed tissue. This is the principle of the recently described modification of the Dupuytren release technique.",
 4: "Mid-palmar stellate contracture of the hand treated with PALF. With the contracture under tension, the restrictive scar was mesh-expanded through multiple punctures and the resultant loosened structure was grafted with 30 mL of dilute lipoaspirate, diffusely injected into the palm (C–G). Results 6 months postoperatively are shown (H,I).",
 5: "Axillary contracture treated with PALF. A 42-year-old male with second- and third-degree burns to the trunk, axilla, and left upper extremity treated with skin grafts. Despite therapy and extension splints, he presented 1 year later with a severe axillary contracture (A). After tumescent lipofilling of the burn scar with 150 mL of dilute lipoaspirate, and with the contracture maintained under tension by extending and abducting the shoulder, a percutaneous aponeurotomy of the restrictive scar was performed through hundreds of staggered skin nicks over a wide area. At 3 months follow-up, a 45° abduction gain was achieved, and the scar was significantly softened (C).",
 6: "(A,B) A scar is like a restrictive solid brick wall tethering down the tissues and separating two fatty compartments. Rigottomies and “Jackhammer grafting” can mesh-expand the brick wall, loosen the scar, and create openings or microcavities where the graft can lodge and survive. The cicatrix becomes a matrix for fat grafting.",
 7: "Eleven 4 mm yellow droplets can be evenly spread inside a 42 droplet-sized recipient bed without crowding, coalescence, or increased IFP of the recipient. However, squeezing another 10 droplets results in two problems: (1) confluence as droplets coalesce to become &gt;4 mm and endup with central necrosis; and (2) an inability of the recipient bed to expand enough to accommodate the additional size increase, upon which IFP will rise to choke the circulation and cause additional necrosis.",
 8: "Lipografter™ set up in harvesting mode. A 12G, 12-hole cannula is connected to the K-VAC spring-loaded syringe via the AT-Valve. Fat is drawn into the syringe as the plunger is pulled by the ribbon springs of the K-VAC at a constant 300 mmHg vacuum pressure along its entire excursion.",
 9: "Paste-like appearance of compacted fat from lipoaspirate centrifuged at 1200g (top), compared with the loose slurry of lipoaspirate centrifuged at 15g (bottom).",
 11: "(A,B) A 49-year-old woman, 1 year following a right mastectomy and recent positive BRCA diagnosis, presents for reconstruction of her right breast and a prophylactic mastectomy with immediate reconstruction to her left breast. (C) Prior to the left mastectomy, she used Brava for 3 weeks to regenerate a recipient scaffold over the right mastectomy defect. (D) Defect after left mastectomy. (E) Immediately after the mastectomy, we grafted the exposed left pectoralis muscle and the Brava-expanded right mastectomy.",
 12: "(E) Diagram illustrating how point B over the epigastrium is advanced by the reverse abdominoplasty maneuver to become the new inframammary fold, while the old fold is recruited into the breast.",
 14: "(A) A 40-year-old woman presented 2 years after a bilateral mastectomy. She was not interested in having implants or flap reconstruction. After three Brava + AFT procedures, she regenerated &gt;600 mL per breast and improved her body contour without any incisions. (B) At 6 months later, she feels she has gained back her lost breasts; they feel soft, natural, and have near normal sensation.",
 15: "(A,B,C) A 30-year-old Asian woman with minimal amounts of available fat and a tight breast envelope. After Brava expansion, we plan to recruit the crescent of epigastric tissue to supplement a conventional Brava + AFT with a RAFT. Initial lateral view after 150 mL of AFT alone (D,E,F). Additional 150 mL of recruited tissue provided by the RAFT purse string tied and suspended to the pectoralis (G,H,I,J). At the 6-month follow-up showing the final augmentation from Brava + AFT + RAFT (K,L,M)."}
for _n, _c in _F7.items(): _k(f"F7_{_n}", "a", f"Flaps Figure 7.{_n}. {_c}", f"Flaps_ch007_fig7.{_n}.png", 300 if _n == 12 else 450)
# ---- other Neligan chapters and books, placed because they show a card's fact (outside the scope)
_k("N252_1", "a", "Neligan V2 Figure 25.2.1. Surgical layers of subcutaneous fat: superficial, intermediate, and deep.", "Neligan_V2_chV2-25.2_fig25.2.1.png")
_k("N252_2", "a", "Neligan V2 Figure 25.2.2. The zones of adherence are areas where the fibrous support structures of the subcutaneous fat and skin are adherent to the underlying deep fascia.", "Neligan_V2_chV2-25.2_fig25.2.2.png")
_k("N99_1", "a", "Neligan V2 Figure 9.9.1. Fat compartments. The superficial fat compartments of the cheek include the superficial middle and lateral malar fat. The deep midfacial fat compartments include the deep medial malar fat and the nasolabial fat.", "Neligan_V2_chV2-9.9_fig9.9.1.png", 500)
_k("N13_14", "a", "Neligan V2 Figure 13.14. Arterial supply to the periorbital region.", "Neligan_V2_chV2-13_fig13.14.png", 500)
_k("N26_19", "a", "Neligan V3 Figure 26.19. Photograph of gravity separation of fat graft prior to purification and injection.", "Neligan_V3_chV3-26_fig26.19.png")
_k("N27_2", "a", "Neligan V3 Figure 27.2. Phenotypic spectrum of Parry–Romberg syndrome (progressive hemifacial atrophy) and scleroderma en coup de sabre (ECDS). (A) Patient with two right-sided ECDS lesions (hyperpigmentation, dermal atrophy, subcutaneous atrophy) of the forehead extending to the superior orbital rim. (B) Patient with right-sided ECDS lesion (hyperpigmentation, dermal atrophy) of the forehead extending inferiorly to the nasal tip and left-sided PRS involvement of the zygomatic and mandibular areas. (C) Patient with left-sided PRS involvement of the infraorbital, zygomatic, and mandibular areas.", "Neligan_V3_chV3-27_fig27.2.png")
_k("N219_5", "a", "Neligan V3 Figure 21.9.5. Lateral view of inadequate velopharyngeal closure for speech due to a short soft palate (velopharyngeal insufficiency). The arrows represent the escape of air, pressure, and acoustic energy through the nasal cavity during speech.", "Neligan_V3_chV3-21.9_fig21.9.5.png", 350)
_k("N9_21", "a", "Neligan V5 Figure 9.21. Mammographic evidence of fat necrosis following reduction mammaplasty.", "Neligan_V5_chV5-9_fig9.21.png", 350)
_k("N20_3", "a", "Neligan V1 Figure 20.3. Schematic representation of mesenchymal stem cell (MSC) differentiation pathways. MSCs are pluripotent stem cells that are capable of differentiating into several lineages with distinct growth and differentiation cues. These lineages include osteogenic, chondrogenic, adipogenic, and myogenic lineages. Lineage-specific differentiation is a well-coordinated process that is regulated by master regulators, such as MyoD for myogenesis, peroxisome proliferator-accepted receptor (PPAR)-γ for adipogenesis, SOX9 for chondrogenesis, and RUNX2 and Osterix for osteogenesis.", "Neligan_V1_chV1-20_fig20.3.png", 400)
_k("N42_1", "a", "Neligan V6 Figure 42.1. The aged hand. Dorsal aspect (A) and volar aspect (B).", "Neligan_V6_chV6-42_fig42.1.png")
_k("N42_2", "a", "Neligan V6 Figure 42.2. Anatomy of the dorsal hand. (A) Histologic slide demonstrating dorsal superficial lamina, dorsal superficial fascia, and dorsal intermediate lamina. (B) Duplex ultrasound image demonstrating sagittal section of hand, showing the veins in the dorsal intermediate lamina.", "Neligan_V6_chV6-42_fig42.2.png", 500)
_k("N42_23", "a", "Neligan V6 Figure 42.23. ADSC isolation.", "Neligan_V6_chV6-42_fig42.23.png", 350)
# ---- assignment: every chapter note, most relevant figure or table first
_RAD = ["G491", "N22_11", "N22_7", "N4_3"]
_BBL = ["G614", "G6111", "GT611"]
_ASC = ["N42_23", "N20_3"]
_WET = ["GT751", "O32_T1", "J1071", "N22_1"]
_ZONES = ["N4_1", "F7_7"]
_POST = ["NT162", "N4_16"]
_PALF = ["F7_1", "F7_2", "F7_3", "F7_4", "F7_5", "F7_6"]
_PERI = ["O38_T8", "O38_T9", "O38_T7", "O36_3", "O36_T1", "O36_T2", "O36_6", "O38_2", "O38_1", "O38_T10", "O38_4", "O38_5", "O38_6", "O36_7", "N13_14"]
_BRAVA = ["N4_8", "N22_15", "F7_14", "N4_17", "F7_11"]
_FAC_ART = ["N13_14", "O71_3"]
ASSIGN = {
 # definition, general outcome, retention
 "f1Wio2wshn": ["O32_T2", "N4_1", "GT491"], "5JC8sruI/e": ["N4_7", "N4_4", "N4_1"], "KpJPPWgt0l": ["N4_1", "GT491"],
 "DkgEctjn/4": ["N4_5", "N20_3", "GT491"], "zgA0hSp2he": ["N4_7", "N4_4"], "QDfv+bGnTg": ["N4_1", "N4_7", "GT492"],
 "m2Ka8SXEv9": ["N4_7", "N4_1", "GT492"], "HccC8XHxqH": ["N4_18", "N4_7", "G491"], "1yhGalm+b8": ["N4_7", "N4_4", "N4_18"],
 "iDfCueVOfj": ["N4_7", "N4_4", "F7_7"], "0jZHi18bkd": ["N4_13", "O38_T6", "N4_6"],
 # history and landmark papers
 "YOWu03tk0+": ["G491"], "tCVHE33mkN": ["J1071", "O38_T1"], "KIgWJvwNA2": ["J1071", "N22_1"], "OUnirW896G": ["J1075", "N22_5", "O38_T2"],
 "kjDWYSce7P": ["GT751", "O32_T1", "J1071"], "YhlFDK5MlQ": ["N4_5", "F7_6", "N20_3"], "lXmjxlZgbM": ["G491", "N22_11", "N42_23"],
 "pqiGU6CzQE": ["F7_9", "N22_5", "N4_11"], "RjK8tSkYtS": ["N4_6", "N22_2", "N4_11"],
 # graft components, adipose biology
 "zS4aMHBUxb": ["N4_1", "N4_4"], "MQ7vnMJe4A": ["N4_12", "N42_23", "N20_3"], "Ns1HKNO4Pt": ["N4_1", "N4_12"],
 "rbBtXP96Zw": ["N42_23", "N22_5", "N4_11"], "JijmYMQciz": ["N252_1", "N42_23"], "m4xQRV5DdH": ["N42_23", "N20_3"],
 "blEY/EWSXR": ["N252_1"], "NGXLygOAro": ["N252_1"], "LL7HGiAkw1": ["N252_1"],
 # adipose-derived stem cells and additives
 "IJK+HBwiSl": _ASC, "OE5HYAs7sm": _ASC, "2KhHgXNsdO": ["N42_23", "N20_3", "F7_6"], "VZ13d/ev2s": _ASC, "c/QpmT4Btq": _ASC,
 "PkMqQIQNZK": ["N42_23", "N22_5", "N4_12"], "Gx7i06u1HD": ["N42_23", "N22_5", "N4_12"], "noCKeou+vy": ["N20_3", "N42_23"],
 "zfgByaxrc8": _ASC, "yCO4/realn": _ASC, "rIEoJmaVMu": ["N20_3", "N42_23"], "Myz5cskVQN": _ASC,
 "ZcTtOKUFHd": ["N42_23", "N4_6"], "sE3DFgHMu6": ["N42_23", "N4_6"], "v5W5TKL0SL": ["N42_23", "N4_6"], "/q/kGzqvAN": ["N42_23", "N4_6"],
 "DG2TfqK6LN": ["N4_6", "N42_23"], "XfJS8QGmLc": ["N4_10", "F7_8", "N22_1"], "poAJoZwpZq": ["N4_10", "N4_1"],
 # indications
 "Y9B14WyzJr": ["GT491", "N16_1", "N16_5", "G491", "N42_1"], "c8gAsV1M7K": ["GT491", "F7_5", "F7_6", "N22_11"],
 "2vZ+BkE7/L": ["GT491", "N27_2"], "Wls9vN0u/e": ["N16_5", "GT491"], "MSAQuTFujI": ["N42_2", "N42_1", "F7_3", "F7_4", "O57_T1"],
 "jWRW8qbpC/": ["G491", "G733", "N22_11", "F7_11", "F7_12", "GT491"], "PVPRj98nXR": ["N16_1", "N16_2", "N16_6", "N22_7", "GT491"],
 "btYW/ytxOz": ["GT491", "N27_2"], "gCeHVwOWVE": ["N16_1", "N16_4"], "fshr/wVb1L": ["N16_4", "N16_1"],
 # patient selection
 "iNs3WHRGH8": ["N4_10", "O38_3"], "hEjeIYV/E1": ["O38_3", "N4_10"], "Vp3UhlgfLs": ["N4_10", "O38_3"], "dH5NBdK+O+": ["N4_1", "N4_7"],
 # anesthesia and donor site
 "z+WjDZEzUj": ["O38_3", "N4_10"], "s4kdnkuOhW": ["O38_3", "J1071", "N4_10"], "bBbBs8kgN6": ["N4_10", "O38_3", "J1071"],
 "/dr7DwolnW": ["O38_3", "J1071"], "xOneBMgse8": ["O38_3", "N42_23"], "xXRkar5fCT": ["G751", "J1073", "N252_2"],
 # wetting solutions
 "bnMwphSa/D": _WET, "ybJ5sZMvyr": _WET, "tixUvpQeJY": _WET, "6yr9AJW/yX": _WET, "hAwom+XrzG": _WET,
 "3V9vyCSqqv": _WET, "hZj6KnqAF7": _WET, "u8OIGZUZf6": ["O32_T1", "GT751"], "UIa9W1xk0t": _WET,
 "ZySrO0e0sJ": ["O32_T1", "GT751"], "u3iq7TV20j": _WET,
 # harvest
 "kfPutshwgO": ["O38_T1", "J1075", "O32_T1"], "Lh5CNGOVmQ": ["O38_T1", "F7_8"], "U9VOPwfoaj": ["O38_T1", "F7_8"], "DSPH99wx5W": ["O38_T1", "F7_8"],
 "a2JcA1wds3": ["O38_T1", "F7_8", "N4_10"], "Dsc0k3kzXy": ["J1075", "O38_T1", "O15_T1"], "IGiS/BQ+su": ["O15_T1", "O38_T1"],
 "E9w3bwiuEC": ["O32_T1", "O15_T1"], "vZsnvldp4A": ["N22_1", "N4_10", "F7_8"], "YsbQ5ZrY/v": ["F7_8", "N4_10"],
 "oxmdz83Z4F": ["N4_10", "F7_8", "N22_1"], "q42WklsCpe": ["O38_T3", "N22_5"], "IXJSc5sX7L": ["N22_1", "O32_T1"],
 "L8vszm7NGX": ["N22_1", "O38_T1"], "w+wX+l/8Vx": ["O38_T1", "F7_8"],
 # donor site complications
 "zIQAXa7Sm/": ["J1073", "G751", "N252_2"], "LUiDNZWh+n": ["J1073", "G751", "N252_1", "O32_T1", "GT492"], "SVnWo14xR+": ["GT492", "J1073", "O32_T1"],
 # processing
 "0CH8Oze56P": ["O38_T3", "O15_T2", "N22_5"], "InnJ68fRPy": ["N22_1", "N22_2", "N22_5", "N22_6", "N26_19"], "FWNkrRr2s3": ["N26_19", "N22_1", "N22_5"],
 "/RODWF7nF6": ["N22_5", "O38_T2", "O15_T2"], "tvNhUdD6Vz": ["O38_T3", "O15_T2", "N22_5"], "LkMPssoJIp": ["O38_T3", "N4_12"],
 "Z+Aj4mHiNP": ["N22_5", "O38_T2"], "iO2wuJnxd6": ["O38_T5", "O15_T2", "N22_3"], "TdKA5Vr4up": ["N22_6", "N22_2"], "/QrhWq9Ce1": ["N22_6"],
 "jHhkVUwgi+": ["N4_12", "N4_11", "N26_19"], "MfzTo54rEc": ["N22_1", "N4_12"], "XspoDBEpQt": ["N22_2", "N22_1"], "YxAco/+3Kb": ["N22_1"],
 "mlIGarbS/W": ["N22_3", "O38_T5"], "QtPU7sHM9d": ["N22_3"], "4jgB5jtQYA": ["N22_3"], "fl9eHr2TVX": ["N22_3"],
 "IIsO+Wk/pH": ["N4_11", "N22_6"], "ZWv4LxuRPB": ["N16_4", "N4_11"],
 # recipient site preparation and external expansion
 "IahANckvRq": ["N4_8", "N4_3"], "rVJy874txr": ["N4_8", "F7_6", "N4_5"], "Po37HvKjSO": ["F7_6", "N4_5", "F7_1"],
 "AczKoSwV6h": _BRAVA, "Lt1lJE71E2": ["N4_8", "N4_3"], "CA8yNddctq": ["N4_8", "N22_15"], "wML3ZEty8j": _BRAVA,
 # engraftment
 "2f4eE6tPiu": _ZONES, "4KBhtNbmjG": _ZONES, "G0TTG5bqrq": _ZONES, "MWqfzxiGOI": _ZONES, "8j9h+G/2uF": _ZONES,
 "mBJ4SmwlJC": ["N4_1", "N4_2", "F7_7"], "FbSEerUhos": ["N4_1", "N4_2"], "NcusY9nWyj": ["N4_1", "N4_4"], "PnVqjoUr36": ["N4_1"],
 "sW2fdgQZtx": ["F7_7", "N4_1", "N4_13"], "O3dMJLt3WW": ["N4_13", "N4_2", "N4_4"], "A5CtgxUj+j": ["N4_3", "N4_7", "F7_7"],
 "ldYAvulOMK": ["N4_2", "N4_13"], "wjHqA4DfCW": ["N4_1", "N4_4", "F7_7"], "bQUR3FahAx": ["N4_2", "N4_1", "O32_T2"],
 "MFdYaAsEDP": ["N4_2", "O38_T6"], "9XCbDwaEpi": ["N4_13", "O32_T2", "N4_14"],
 # injection technique
 "pzPXB8fnSk": ["J1075", "O15_T3", "NT161"], "0Bvl3G8Apy": ["J1075", "NT161"], "ZNIb7JO1Zm": ["J1075", "NT161"], "f/i977QKBq": ["J1075", "NT161"],
 "6v1M6h47pM": ["NT161", "J1075"], "mnqsNk7KJv": ["O32_T2", "N4_13"], "xa28Ul2pMg": ["N22_4", "N4_13"], "Q2u2SH9bQP": ["O32_T2", "N4_2"],
 "01qkLzLxYF": ["O15_T3", "J1075", "NT161"], "ARkoDYv9zV": ["N4_13", "N22_4", "O15_T3"], "sbtchZO2qk": ["N4_13", "N22_4"],
 "VA/MEnVxNy": ["N4_3", "N4_13"], "HUT1hF55kX": ["N22_1", "N22_4", "N22_3"], "OB/Tj3Eg37": ["N22_3", "N22_4", "F7_8"],
 "oiljgeBc5o": ["O32_T2", "N4_3"],
 # face
 "FXp2VbKz9Y": ["N16_4", "NT161"], "8toX+IaPbn": ["N16_1", "N16_2"], "Q/+pm4nebl": ["N16_3", "N16_2"],
 "lCa4a5Ji9/": ["N99_1", "O15_T4", "O15_1", "GT491"], "Oh6g1QFjcQ": ["N99_1", "O15_T4", "O15_1"], "63qOFxz7zF": ["N99_1", "O15_1"],
 "jJ0nBoIl1x": ["N16_4"], "u1iN8dTMrz": _PERI, "n2MtjztKZ/": ["O36_7"], "hxqI9VG4dQ": ["O15_T5", "O15_1", "O15_T4", "N99_1"],
 "qsY5I+95gE": ["N16_6", "N27_2"], "5CAomZFMp5": ["N16_6", "N27_2"], "2527A4TTpZ": ["N16_6", "N27_2"], "mYOQdkjOuc": ["N16_6", "N27_2"],
 "jghoLcvDiQ": ["N219_5"], "pGOBoHwnIr": ["N22_4"],
 # breast
 "IzZEPPveFu": ["N4_14", "N4_17", "N4_18", "N4_15", "F7_15"], "sTc/9MEdxH": ["N4_17", "N4_18", "N4_15", "F7_15"],
 "I9zaLYYw9V": ["O33_T5", "N4_9"], "jWMTh0/PdG": ["O33_T5", "N22_11"],
 "u3pKhzODQl": ["N22_12", "N22_13", "N22_14", "N4_9", "N4_19"], "+U2CbvqdlS": ["N22_12", "N4_9"],
 # irradiated tissue
 "xsYtTwkXop": ["G491", "N22_11"], "1hxYFDyIQn": _RAD, "ip4cMindc3": ["G491", "N22_11", "N22_7", "N22_9", "N22_10"],
 "8mXSYwDk0z": _RAD, "PidqoMyW6o": ["N22_7", "N22_8", "N22_9", "N22_10", "G491"], "A94wVB4LPD": ["N4_3", "G491"],
 # scar release, PALF, Dupuytren
 "SCxTpTklgB": ["F7_6", "N4_5", "F7_5"], "Ub2+6pcaAy": _PALF, "g3TIg4lTgQ": ["F7_3", "F7_4", "O57_T1"], "5FcwKQ5fw+": ["F7_6", "N4_5", "O32_T2"],
 # recipient complications
 "f1UDvzCgJO": ["GT492", "N9_21", "N4_1"], "TY1gjcf4s0": ["GT492", "N4_1", "N9_21"], "h/KqGAEIUM": ["N9_21", "GT492"],
 "D50EDBbjO4": ["N9_21", "N4_17"], "LGEa7QcGjW": ["N9_21", "N22_11", "N22_12"], "SWIGH0gqpR": ["N9_21", "N22_11", "N22_12"],
 "RpT1/u3bU2": ["N9_21", "GT492"], "FgHGvJKbCp": ["GT492", "N4_7"], "6hHvu6eIqH": ["N9_21", "N4_18"], "EyPKyahZCf": ["N9_21"],
 "ZjLuziM1Gk": ["N9_21", "N4_17"],
 "/vtx39ZoJL": ["N13_14", "O71_3", "GT492", "GT611"], "eZPbYNo0t7": ["O71_3", "G614", "N13_14"], "j+Z4ZHT1Mp": _FAC_ART,
 "oDuWplOKfn": ["N13_14", "O15_T3", "J1075"], "lGm9nwU7xl": ["GT492", "O71_3"],
 # postoperative care
 "rIdztKi24a": _POST, "INdlJjCc4O": _POST, "fcxQ+3mpo/": _POST, "58aUsh5u4P": ["NT162", "N16_4"], "+rSoATxRi8": _POST,
 "wfEMN6ej4f": ["N22_9", "N22_10", "N16_4"],
 # gluteal fat grafting and fat embolism
 "tKzRuZaOVJ": _BBL, "oEdEp15XrC": ["G6111", "G614", "GT611"], "P00LAHSyhj": ["G614", "GT611"], "+/9PUTAsqg": _BBL,
 "36zpcMgB99": ["GT611", "G6111", "G614"], "PJ+/xBSSji": ["GT611", "G614"], "7rxxODJENw": ["G614", "GT611"],
 "jxnfF9/d2e": ["G614", "GT611"], "hWOF4L0nBz": ["G614"], "YZ5DbrpdXj": ["G614", "GT611"],
 "kXGi/W/J0c": ["G6111", "GT611", "G614"], "jSR7QUuRxs": ["G614", "G6111"],
 # coding
 "SN/6ejV9hV": ["O32_T1", "O32_T2"],
 # eyelid anatomy figures of the newly scoped Operative Techniques P1-36, placed on the eyelid cards of other chapters
 "TassECxeJ5": ["O36_1", "O36_4"], "H0:xnY3y+P": ["O36_5", "O36_1"], "E-Yy*XCC4=": ["O36_2"], "jCvv]LU8BD": ["O36_2"],
}
figrun.apply(49, NEW, UPD, K, ASSIGN)
FIGSCOPE = ["grabb 49", "janis 107", "michigan 9", "neligan V1-22", "neligan V2-16", "neligan V5-4", "optech P1-15", "optech P4-32", "optech P4-33",
            "optech P1-36", "optech P1-38", "flaps 7"]
TBLSCOPE = list(FIGSCOPE)
FIGUSED = {
 "optech3:P4-33:T1": "Neligan_V1_chV1-22_fig22.1.png",   # Operative Techniques reprints Neligan Fig 22.1 and 22.3 as Tech Fig 1
 "optech3:P4-33:T2": "Neligan_V1_chV1-22_fig22.4.png",   # reprint of Neligan Fig 22.4
 "optech3:P4-33:T3": "Neligan_V1_chV1-22_fig22.11.png",  # reprint of Neligan Fig 22.11
 "optech3:P4-33:T4": "Neligan_V1_chV1-22_fig22.12.png",  # reprint of Neligan Fig 22.12 (A–C) and 22.14 (D–F)
}
FIGSKIP = {
 "janis3:107:107.2": "caption only: the PDF has the caption of the 15 cm harvesting cannula and a blank space, no image to place",
 "janis3:107:107.4": "caption only: the PDF has the caption of the three centrifugation layers and a blank space, no image to place (the layers are shown by Operative Techniques P1-38 Tech Fig 3 and P1-15 Tech Fig 2)",
 "flaps2:7:7.13": "caption only: the PDF has the panel letters and caption of a RAFT breast case and no photographs",
 "optech3:P1-38:T4": "photograph of a syringe rack used to hold syringes during fat processing; equipment set-up, no finding, sign or step",
}
TBLUSED = {}
TBLSKIP = {
 "michigan2:9:tbl9.1": "laboratory recipe of adipogenic culture medium (FBS, insulin, dexamethasone, indomethacin, IBMX concentrations for mouse and human ASCs); no clinical threshold or decision",
}
NOTES += [
 "Figure rerun 2026-10-10 under Card Instructions v15, figures and tables only: no new cards, no Text or Extra change. Every one of the 223 chapter notes now carries at least one image.",
 "Scope: Grabb 49, Janis 107, Michigan 9, Neligan V1 22, V2 16, V5 4, Operative Techniques P1-15, P4-32, P4-33, Flaps 7 (as proposed in chapter_scopes.json), plus Operative Techniques P1-36 and P1-38 (periorbital fat grafting), added to the scope at the user's request this run. No Netter plates this run (user decision: fat grafting has no single region).",
 "Michigan 9 has no figures. Janis 107.2 and 107.4 and Flaps 7.13 have a caption and no image in the PDF. Flaps 7.11 and 7.12 are only partly present in the PDF (7.11 panels A–E, 7.12 panel E, the RAFT diagram); the captions on the cards are cut to the panels shown.",
 "Flaps Figure 7.10 (14G grafting cannula on a 3 mL syringe) is the same photograph as Neligan V5 Figure 4.14, which is placed; Flaps 7.10 is not in the figure index and is not placed a second time. Operative Techniques P4-33 Tech Figs 1 to 4 are reprints of Neligan V1 Figures 22.1, 22.3, 22.4, 22.11, 22.12 and 22.14 and are recorded in FIGUSED.",
 "Figures outside the scope placed because they show a card's fact: Grabb Fig 61.4 (gluteal vessels and danger triangle), Fig 61.11 (ultrasound of the deep subcutaneous plane), Table 61.1 (techniques to minimize fat embolism) on the gluteal fat grafting and embolism cards (user decision: place only what fits, keep Grabb 61, Neligan V2-35.3 and Janis 123 out of this scope); Grabb Fig 75.1 (zones of adherence, already in the collection) and Table 75.1 (wetting solution techniques); Grabb Fig 73.3 (Grolleau tuberous breast); Neligan V2 25.2.1, 25.2.2, 9.9.1, 13.14; V3 26.19, 27.2, 21.9.5; V5 9.21; V1 20.3; V6 42.1, 42.2, 42.23; Operative Techniques P6-57 Tech Fig 1 and P8-71 Fig 3. No Grabb 61, 73 or 75 chapter tag was added for these, so the notes stay out of those chapters' counts.",
 "The eyelid anatomy figures of the newly scoped Operative Techniques P1-36 (Figs 1, 2, 4, 5) have no fat grafting card; they are placed on the existing eyelid cards of the orbital fracture chapter: TassECxeJ5 (orbital septum scarring and ectropion), H0:xnY3y+P (ectropion), E-Yy*XCC4= and jCvv]LU8BD (lateral canthotomy). The collection has no card on the levator aponeurosis, arcus marginalis or lower lid laxity tests (a card gap for the blepharoplasty chapter, not filled here).",
 "Topic-level figures only (no textbook shows the fact itself, and none of these is in a §7.0 rule 4 category): the adipocyte receptor cards carry Neligan V2 Fig 25.2.1 (layers of subcutaneous fat); the ASC marker, secretion and additive cards carry Neligan V6 Fig 42.23 (ADSC isolation) and V1 Fig 20.3 (MSC differentiation, which shows PPAR-γ for adipogenesis); the history cards carry the figure of the technique they name; the CPT code card carries the Operative Techniques harvest and injection drawings; the calf augmentation card carries Neligan V1 Fig 22.4 (large-volume injection cannula); lipoid meningitis carries Table 49.2 and the facial arteries.",
 "Discrepancies recorded, not changed (a correction belongs to an update run): Grabb Table 75.1 gives wet 200-300 mL/area, superwet 1:1 and tumescent 2-3:1 with dry blood loss about 20-40%, which matches the in-service values already in the Extra of bnMwphSa/D and ybJ5sZMvyr and differs from the Grabb 49 text (wet 1:1, superwet 3:1); tixUvpQeJY states dry-technique blood loss up to 45% (in-service rationale) against the table's 20-40%. Neligan V1 Fig 22.5 gives 1200 g at 3000 rpm for 3 minutes for the Coleman centrifuge, against Grabb's 3000 rpm for 2 minutes, about 1286 g (/RODWF7nF6 already records the Grabb, Janis and Michigan values).",
 "Tables are typed from the page images and keep the book's characters, including en dashes, ° and comparison symbols (Grabb Table 61.1 '>4 mm', '>200 mL'; Table 75.1 '~20-40'). Printed oddities kept as printed: Grabb Table 49.1 'Treacher Collin syndrome'; Neligan V2 Table 16.2 'clearence'.",
 "The Table 49.1 already on Y9B14WyzJr and c8gAsV1M7K (from an earlier run) is abridged (row 3 shortened, 'Treacher Collins' for the book's 'Treacher Collin'); resource fields are only appended to in a rerun, so that copy is unchanged and the complete page version is placed on the other notes. The Table 49.2 already on f1UDvzCgJO and SVnWo14xR+ matches the page apart from header capitals and is left as it is.",
 "The figures of Neligan V1 22.7 to 22.10 (head and neck cancer reconstruction with fat after radiation) and the periorbital case photographs of Operative Techniques P1-38 Figs 4 to 6 and P1-36 Fig 7 are case results; they are placed on the irradiated-tissue and periorbital cards they illustrate rather than omitted.",
]
