# Tables of the chapter 35 scope, recreated from the page images (Card Instructions 6.1). Imported by chapters/plans/ch035.py.
_TB = '<table border="1" cellpadding="3" style="border-collapse:collapse;">'
def _t(cap, head, rows, foot=()):
    h = "".join(f"<th>{c}</th>" for c in head) if head else ""
    body = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    out = f"<b>{cap}</b><br>{_TB}" + (f"<tr>{h}</tr>" if h else "") + body + "</table>"
    for f in foot: out += "<br>" + f
    return out
def _ti(cap, file, w=600): return f'<b>{cap}</b><br><img src="{file}" style="width: {w}px;">'

TBL = {}
TBL["TG1"] = ("g", _t("Table 35.1. Facial Trauma by Location and Anatomy.", ["", "Skeletal", "Soft Tissue", "Emergency"], [
    ["Upper third", "Skull", "Scalp", "Intracranial hematoma"],
    ["Middle third", "Orbit", "Eye<br>Periorbital tissue", "Open globe<br>Retrobulbar hematoma<br>Superior orbital fissure syndrome<br>Orbital apex syndrome<br>Entrapment<br>Canalicular injury"],
    ["", "Nasal bone", "Nose<br>Septum", "Septal hematoma<br>Uncontrolled epistaxis"],
    ["", "Zygoma<br>Maxilla", "Facial structures<br>Facial nerve<br>Parotid duct", "Facial nerve injuries<br>Parotid duct injuries"],
    ["", "", "Ear", "Hematoma<br>Ear avulsion"],
    ["Lower third", "Mandible", "Lips<br>Intraoral tissue<br>Tongue<br>Dentition/occlusion", "Uncontrolled bleeding<br>Airway compromise"]]), "Table 35.1. Facial Trauma by Location", [])
TBL["TG2"] = ("g", _t("Table 35.2. Mandibular Fractures, Treatment Options, and Considerations.", ["Fracture Type", "Considerations", "Fixation Options"], [
    ["Condyle", "External access risks facial nerve injury", "• MMF<br>• Miniplate"],
    ["Ramus", "External access risks facial nerve injury", "• Border plate<br>• Geometric plate"],
    ["Angle", "May need trocar for fixation", "• Superior tension band + inferior border plate<br>• Inferior border plate + MMF<br>• Champy miniplate<br>• Geometric plate"],
    ["Body", "Posterior body fracture—treat like angle Fractures", "• Superior tension band + inferior border plate<br>• Inferior border plate + MMF"],
    ["Parasymphysis", "Preserve mental nerve", "• Superior tension band + inferior border plate<br>• Inferior border plate + MMF"],
    ["Symphysis", "Resuspend mentalis", "• Superior tension band + inferior border plate<br>• Inferior border plate + MMF<br>• Lag screws"]]), "Table 35.2. Mandibular Fractures, Treatment", [])
TBL["TJ34"] = ("j", _t("Table 34.1. Tetanus Recommendations.", None, [
    ["", "<b>Not Tetanus Prone (Clean, Minor Wounds)</b>", "", "<b>Tetanus Prone (All Other Wounds)</b>", ""],
    ["<b>History of Immunization</b>", "<b>Td or TDap†</b>", "<b>TIG‡</b>", "<b>Td or TDap†</b>", "<b>TIG‡</b>"],
    ["Unknown or incomplete", "Yes", "No", "Yes", "Yes"],
    ["Complete + booster &gt;10 years ago", "Yes", "No", "Yes", "Yes"],
    ["Complete + booster &gt;5 years ago", "No", "No", "Yes", "No"],
    ["Complete + booster &lt;5 years ago", "No", "No", "No", "No"]],
    ["Notes: *Complete immunization consists of ≥3 doses. If &lt;3 doses received, immunization is considered incomplete.",
     "†Tetanus and diphtheria toxoid (Td) 0.5 mL intramuscular (IM).",
     "‡Recommended tetanus immune globulin (TIG) dosage is 250 units IM in adults and children ≥7 years of age. Children &lt;7 years should receive 4 units/kg IM."]), "Table 34.1. Tetanus Recommendations", [])
TBL["TJ35A"] = ("j", _t("Table 35.1. Prevalence of Concomitant Injuries in Patients with Panfacial Fracture.", ["Injury Type", "Prevalence (%)"], [
    ["Intracranial injury/hemorrhage", "18"], ["Abdominal organ injury", "16"], ["Pneumothorax", "13"], ["Pulmonary contusion", "13"], ["Cervical spine fracture", "13"],
    ["Rib/sternum fracture", "11"], ["Lower extremity fracture", "11"], ["Upper extremity fracture", "11"], ["Pelvic fracture", "8"], ["Noncervical spine fracture", "8"]]),
    "Table 35.1. Prevalence of Concomitant Injuries", [])
TBL["TJ35B"] = ("j", _t("Table 35.2. Subjective Complaints Suggestive of Craniomaxillofacial Injury.", ["Complaint", "Suggestive of"], [
    ["Diplopia", "Orbital fracture"], ["Numbness of the cheek/maxillary teeth", "Zygomaticomaxillary fracture (infraorbital nerve)"], ["Numbness of the chin", "Mandible fracture (mental nerve)"],
    ["Malocclusion", "Mandible or maxillary fracture"], ["Visual change/blindness", "Orbital fracture, globe injury"], ["Loss of hearing or otorrhea", "Temporal bone fracture"],
    ["Rhinorrhea", "Cribriform fracture, frontal sinus fracture"], ["Trismus", "Mandible or zygomatic arch fracture"]]), "Table 35.2. Subjective Complaints", [])
TBL["TM2"] = ("m", _ti("Table 28-2. Frontal Sinus Fracture Treatment Algorithm.", "Michigan_ch028_tbl28.2.png", 500), "Michigan_ch028_tbl28.2.png", [])
TBL["TN1"] = ("a", _t("Neligan V3 Table 1.1. ATLS survey and considerations in craniomaxillofacial injury.", ["ATLS survey", "Considerations in craniomaxillofacial injury"], [
    ["Airway", "Facial swelling, trismus, oronasal bleeding, airway obstruction from mandibular fractures, aspiration of bone/tooth fragments"],
    ["Breathing", "Aspiration of bone/tooth fragments"],
    ["Circulation", "Oronasal hemorrhage, pseudoaneurysms of branches of external carotid artery, facial/scalp lacerations"],
    ["Disability", "Head injury, substance abuse, cranial nerve injury"],
    ["Exposure/ Environment", "Facial piercings, dentures, contact lenses, glasses, hearing aids, orthodontic appliances"]]), "Neligan V3 Table 1.1.", [])
TBL["TN2"] = ("a", _ti("Neligan V3 Table 1.2. Methods of intermaxillary fixation (IMF).", "Neligan_V3_chV3-1_tbl1.2.png", 550), "Neligan_V3_chV3-1_tbl1.2.png", [])
TBL["TP1"] = ("a", _t("Neligan V3 Table 22.1. Authors’ classification system for adverse outcomes in pediatric facial fractures.", ["Classification", "Definition", "Example"], [
    ["Type 1", "Intrinsic to fracture", "Loss of permanent tooth with mandible fracture"],
    ["Type 2", "Secondary to intervention", "Marginal mandibular nerve injury during open reduction, internal fixation of mandibular fracture"],
    ["Type 3", "Subsequent to growth and development", "Asymmetric mandibular growth after condylar fracture"]]), "Neligan V3 Table 22.1.", [])
TBL["TP2"] = ("a", _t("Neligan V3 Table 22.2. The authors’ orbital fracture classification system.", ["Type 1", "Pure orbital fractures"], [
    ["1a", "Floor fractures"], ["1b", "Medial wall fractures"], ["1c", "Roof fractures"], ["1d", "Lateral wall fractures"], ["1e", "Combined floor and medial wall fractures"],
    ["Type 2", "Craniofacial fractures"], ["2a", "Growing skull fractures"], ["Type 3", "Orbital fractures associated with common fracture patterns"],
    ["3a", "Fractures of the floor and inferior orbital rim"], ["3b", "Zygomaticomaxillary fractures"], ["3c", "Naso-orbito-ethmoid fractures"], ["3d", "Other fracture patterns"]]),
    "Neligan V3 Table 22.2.", [])
TBL["TP3"] = ("a", _t("Neligan V3 Table 22.3. Age-specific norms for interorbital distance (IOD).", ["Age", "Normal interorbital distance"], [
    ["Newborn", "10–15 mm"], ["2-year-old", "20 mm"], ["12-year-old", "25 mm"], ["Adult", "35 mm"]],
    ["Radiographically: IOD = dacryon to dacryon. Clinically: IOD = Medial intercanthal distance (MICD): 4–6 mm."]), "Neligan V3 Table 22.3.", [])
TBL["TO56A"] = ("a", _t("Operative Techniques Table 1. Approaches to the Medial Orbital Wall.", ["Approach", "Advantage", "Disadvantage", "Major Indication"], [
    ["Coronal", "Full exposure of the superior and medial orbit", "Higher level of invasiveness; extensive external scar; risk to temporal nerve; significant postoperative edema", "Complex fractures involving orbit and surrounding structures; NOE fractures"],
    ["Medial transcutaneous (Lynch incision)", "Direct and wide exposure of entire medial orbital wall", "Risk of injury to medial canthal tendon and lacrimal structures", "Resection of large lesions involving the nose and ethmoid sinus"],
    ["Transcaruncular", "No skin incision", "Limited access to larger defects involving the orbital floor", "Isolated medial orbital injuries"],
    ["Transconjunctival with transcaruncular extension", "Wide exposure of the orbital floor and medial orbital wall", "Larger incision with greater risk of conjunctival scarring and ectropion/ectropion", "Orbital wall injuries involving both the floor and the medial orbital wall"],
    ["Transnasal endoscopic", "No incisions", "Requires endoscopic equipment and expertise; potentially difficult reduction of soft tissues; limited reconstructive options; no direct access to orbit", "Small to medium-sized isolated medial orbital fractures"]]),
    "Operative Techniques Table 1. Approaches to the Medial Orbital Wall", [])
TBL["TO56B"] = ("a", _t("Operative Techniques Table 2. Comparison of Commonly Used Reconstructive Materials for Orbital Wall Repair.", ["Implant Type", "Advantages", "Disadvantages"], [
    ["Split autologous bone graft (calvarium, rib, iliac)", "Readily available; osteoconductive; minimal scarring in revision setting; radiopaque; most cost-effective", "Unpredictable resorption; added donor site morbidity; not advisable with intracranial injury or thin bones (eg, elderly patients)"],
    ["Porous polyethylene", "Moldable; soft tissue ingrowth stabilizes position", "Difficult to remove (dense adhesions to orbital soft tissues); possible higher infection rate; high cost"],
    ["Titanium", "Moldable; easy to use; low infection rate", "Difficult to remove (dense adhesions to orbital soft tissues); high cost; unclear safety profile in children"],
    ["Absorbable plates", "Easily moldable; minimal infection rate; low adhesion profile in revision setting", "Cost; less applicable to large defects"],
    ["Custom 3D-printed implant", "Custom design for most accurate fit over defect", "Cost; requires presurgical virtual surgical planning session; infection risk unclear; long-term outcomes unclear"]]),
    "Operative Techniques Table 2. Comparison of Commonly Used Reconstructive Materials", [])
TBL["TO71A"] = ("a", _t("Operative Techniques Table 1. The Physical Exam Findings Behind Injuries of the Facial Nerve Branches.", ["Facial Nerve Branch Injured", "Weakness Observed on Physical Exam"], [
    ["Temporal branch", "Inability to elevate eyebrow"], ["Zygomatic branch", "Inability to close eye"], ["Buccal branch", "Inability to elevate upper lip"],
    ["Marginal mandibular branch", "Inability to evert lower lip"], ["Cervical branch", "Inability to activate platysma"]]),
    "Operative Techniques Table 1. The Physical Exam Findings Behind Injuries of the Facial Nerve", [])
TBL["TO71B"] = ("a", _t("Operative Techniques Table 2. Appropriate Suture Choice for Specific Facial Laceration Locations.", ["Location", "Suture Material<sup>a</sup>", "Suture Size", "Suture Half-life", "Removal"], [
    ["Scalp<br>Galea<br>Skin", "Vicryl/PDS<br>Prolene or staples<br>Or chromic gut", "2-0<br>3-0", "2–3 wk/4 wk<br>Permanent<br>2 wk", "Absorbable<br>7–14 d<br>Absorbable"],
    ["General face<br>Muscle<br>Deep dermal<br>Epidermis", "Vicryl/PDS<br>Monocryl<br>Nylon or Prolene", "3-0<br>or<br>4-0<br>4-0<br>or<br>5-0<br>5-0<br>or<br>6-0", "2–3 wk/4 wk<br>1–2 wk<br>Permanent", "Absorbable<br>Absorbable<br>5 d"],
    ["Eyelids<br>Orbicularis<br>Skin", "Vicryl<br>Nylon", "6-0<br>6-0", "2–3 wk<br>Permanent", "Absorbable<br>3–5 d"],
    ["Ear<br>Cartilage/skin", "Nylon or Prolene", "5-0<br>or<br>6-0", "Permanent", "5 d"],
    ["Nose<br>Cartilage<br>Skin", "PDS/clear nylon<br>Nylon or Prolene", "4-0<br>5-0<br>or<br>6-0", "4 wk/permanent<br>Permanent", "Absorbable/permanent<br>3–5 d"],
    ["Lip<br>Muscle<br>Mucosa<br>Vermilion border", "Vicryl/PDS<br>Chromic gut<br>Nylon or Prolene", "3-0<br>or<br>4-0<br>3-0<br>or<br>4-0<br>6-0", "2–3 wk/4 wk<br>2 wk<br>Permanent", "Absorbable<br>Absorbable<br>5 d"],
    ["Intraoral mucosa", "Chromic or Vicryl Rapide", "3-0<br>or<br>4-0", "2 wk", "Absorbable"],
    ["Pediatric skin", "Fast absorbing plain gut", "6-0<br>or<br>6-0", "5 d", "Absorbable"]],
    ["<sup>a</sup>All suture materials refer to those supplied by Ethicon, Inc. (Somerville, NJ)."]),
    "Operative Techniques Table 2. Appropriate Suture Choice", [])
