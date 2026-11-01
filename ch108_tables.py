# Tables for the ch 108 figure rerun (2026-10-31), typed from page images and checked against the page text (work/tblcheck.py).
TB = '<table border="1" cellpadding="3" style="border-collapse:collapse;">'
def _t(cap, head, rows, foot=""):
    h = ("<tr>" + "".join(c if c.startswith("<th") else f"<th>{c}</th>" for c in head) + "</tr>") if head else ""
    r = "".join("<tr>" + "".join(c if c.startswith("<td") else f"<td>{c}</td>" for c in row) + "</tr>" for row in rows)
    return f"<b>{cap}</b><br>{TB}{h}{r}</table>" + (f"<br>{foot}" if foot else "")
def _l(*xs): return "<br>".join("• " + x for x in xs)

# ---------------- Grabb 9e ch 108 (pages 3657-3658, 3659, 3664-3665)
G108_1 = _t("Table 108.1. Types of biologic and synthetic materials used for skeletal chest wall reconstruction.", ["", "Name of Product", "Advantages", "Disadvantages"], [
 ['<td colspan="4"><b>Synthetic</b></td>'],
 ["Polypropylene and polyethylene", "Marlex (Davol &amp; Bard, Warwick, RI)",
  '<td rowspan="2">' + _l("Malleable", "Easy to inset", "Permeable", "Inexpensive", "Macroporous") + "</td>",
  '<td rowspan="2">' + _l("Can cause visceral adhesion", "Not suitable for wounds with contamination") + "</td>"],
 ["Polypropylene", "Prolene (Ethicon, Inc., Somerville, NJ)"],
 ["Polytetrafluoroethylene", "Gore-Tex (W. L. Gore &amp; Associates, Flagstaff, AZ)", _l("Malleable", "Permeable", "Watertight closure"),
  _l("Prone to seroma formation", "No tissue ingrowth", "Not suitable for wounds with contamination")],
 ["Methyl methacrylate", "Simplex P (Stryker Howmedica Osteonics, Mahwah, NJ)", _l("Can be customized", "Rigid stability", "Malleable", "Inexpensive"),
  _l("Not suitable for wounds with contamination", "Prone to seroma formation", "Can fracture", "May cause thermal injury")],
 ['<td colspan="4"><b>Biologic</b></td>'],
 ["Bovine acellular dermal matrix", "SurgiMend (TEI Biosciences, Inc., Waltham, MA)",
  '<td rowspan="3">' + _l("Allows tissue ingrowth", "Higher tolerance against infection", "Semirigidity") + "</td>",
  '<td rowspan="3">' + _l("Expensive", "Can bulge or lose rigidity over time") + "</td>"],
 ["Human acellular dermal matrix", "AlloDerm (Allergan, Inc., Irvine, CA)<br>FlexHD (MTF Biologics, Edison, NJ)"],
 ["Porcine acellular dermal matrix", "Strattice (Allergan, Inc., Irvine, CA)"],
])
G108_2 = _t("Table 108.2. Locoregional flaps available for soft tissue chest wall reconstruction.", ["Flap", "Mathes and Nahai Classification", "Composition", "Vascular Supply"], [
 ["Pectoralis major", "V", "Muscle or myocutaneous", _l("Thoracoacromial", "Internal mammary perforators")],
 ["Latissimus dorsi", "V", "Muscle or myocutaneous", _l("Thoracodorsal vessels")],
 ["Serratus anterior", "III", "Muscle", _l("Lateral thoracic vessels", "Serratus vessels")],
 ["Rectus abdominis", "III", "Muscle or myocutaneous", _l("Superior and deep inferior epigastric vessels")],
 ["External oblique", "IV", "Myocutaneous", _l("Perforators of lumbar vessels")],
 ["Omentum", "-", "Adipose", _l("Left and right gastroepiploic vessels")],
 ["Intercostal artery perforator flap", "-", "Fasciocutaneous", _l("Intercostal perforators")],
 ["Thoracodorsal artery perforator flap", "-", "Fasciocutaneous", _l("Thoracodorsal perforators")],
])
G108_3 = _t("Table 108.3. Locoregional flaps available for posterior trunk reconstruction.", ["Flap", "Mathes and Nahai Classification", "Composition", "Vascular Supply", "Uses"], [
 ["Trapezius", "II", "Muscle or myocutaneous", _l("Transverse cervical vessels", "Intercostal perforators"), _l("Cervical and thoracic regions")],
 ["Latissimus dorsi", "V", "Muscle or myocutaneous", _l("Thoracodorsal vessels"), _l("Thoracic region")],
 ["Reverse latissimus dorsi", "V", "Muscle or myocutaneous", _l("Thoracic and lumbar perforating vessels"), _l("Thoracolumbar region")],
 ["Gluteal", "III", "Muscle or myocutaneous", _l("Superior and deep inferior gluteal vessels"), _l("Lumbosacral and sacral regions")],
 ["Paraspinous", "IV", "Muscle", _l("Perforators of lumbar vessels"), _l("Cervical, thoracic, and lumbar regions")],
 ["Omentum", "-", "Adipose", _l("Left and right gastroepiploic vessels"), _l("Thoracolumbar region")],
 ["Keystone", "-", "Fasciocutaneous", _l("Intercostal perforators"), _l("Thoracic and lumbar regions")],
 ["Lumbar artery perforator", "-", "Fasciocutaneous", _l("Thoracodorsal perforators"), _l("Lumbosacral region")],
])

# ---------------- Janis 3e ch 61 and ch 63 (pages 866, 869, 898)
J61_1 = _t("Table 61.1. Starzynski classification of sternal defects.", ["Defect", "Physiologic Deficit"], [
 ["Loss of upper sternal body and adjacent ribs", "Minimal"],
 ["Loss of entire sternal body and adjacent ribs", "Moderate"],
 ["Loss of manubrium and upper sternal body with adjacent ribs", "Severe"],
])
J61_2 = _t("Table 61.2. Commonly used locoregional flaps for chest wall reconstruction.", ["Flap", "Mathes/Nahai Flap", "Origin", "Insertion", "Dominant Pedicle"], [
 ["Pectoralis major", "V", "Clavicle<br>Sternum<br>Upper seven ribs", "Humerus", "Pectoral branch of thoracoacromial artery"],
 ["Latissimus dorsi", "V", "Spinous processes of lower six thoracic vertebrae<br>Thoracolumbar fascia<br>Iliac crest", "Humerus", "Thoracodorsal artery"],
 ["Serratus anterior", "III", "Upper eight ribs", "Scapula", "Lateral thoracic artery and the serratus branch of the thoracodorsal artery"],
 ["Rectus abdominis", "III", "Pubic symphysis and crest", "Costal cartilages of ribs five to seven", "Superior and inferior epigastric artery"],
 ["Omentum", "III", "Stomach<br>Duodenum<br>Gastrosplenic ligament", "Transverse colon and gastrocolic ligament", "Right and left gastroepiploic artery"],
])
J63_1 = _t("Table 63.1. Common local and regional flaps for posterior trunk reconstruction.",
 ['<th rowspan="2">Flap</th>', '<th rowspan="2">Included Tissues</th>', '<th rowspan="2">Vascular Supply</th>', '<th colspan="4">Flap Recipient Sites</th>'], [
 ["<th>Lateral Posterior Trunk</th>", "<th>Cervical</th>", "<th>Thoracic</th>", "<th>Lumbosacral</th>"],
 ["Paraspinous", "Muscle", "Thoracic and lumbar perforators", "", "X", "X", "X"],
 ["Trapezius", "Muscle or myocutaneous", "Transverse cervical; dorsal scapular", "", "X", "X", ""],
 ["Latissimus dorsi", "Muscle or myocutaneous", "Thoracodorsal", "X", "", "X", ""],
 ["Reverse latissimus dorsi", "Muscle or myocutaneous", "Thoracic and lumbar perforators", "X", "", "X", "X"],
 ["Omentum", "Visceral adipose", "Right or left gastroepiploic", "", "", "X", "X"],
 ["Gluteal", "Muscle, myocutaneous, or fasciocutaneous", "Superior gluteal, inferior gluteal", "", "", "", "X"],
 ["Lumbar perforator", "Fasciocutaneous", "Lumbar perforator", "X", "", "", "X"],
 ["Intercostal artery perforator", "Fasciocutaneous", "Intercostal perforator", "X", "", "X", ""],
 ["Keystone flap", "Fasciocutaneous", "Random", "X", "X", "X", "X"],
 ["Rotation-advancement flap", "Fasciocutaneous", "Random", "X", "X", "X", "X"],
])

# ---------------- Review of PRS ch 12 (pages 124-125) and PRS Essentials ch 13 (page 110, a raster table checked by eye)
R12_1 = _t("Review of PRS Table 12.1. Extrathoracic chest wall muscles.", ["Muscle", "Origin", "Insertion", "Artery", "Nerve", "Action", "Use and Consequence"], [
 ["Trapezius", "Midline from the external occipital protuberance, nuchal ligament, medial part superior nuchal line, spinous processes vertebrae C7–T12", "At the shoulders, into the lateral third of the clavicle, the acromion process, into the spine of the scapula", "Transverse cervical artery", "Cranial nerve XI; cervical nerves III and IV receive information about pain", "Retraction of scapula", "Used for upper chest and neck defects"],
 ["Latissimus dorsi", "Spinous processes of thoracic T6–T12, thoracolumbar fascia, iliac crest, inferior 3 or 4 ribs", "Floor of intertubercular groove of the humerus", "Subscapular artery, dorsal scapular artery", "Thoracodorsal nerve", "Pulls the forelimb dorsally and caudally", "Lateral and anterior chest wall defect; excellent musculocutaneous collaterals allow significant skin to be taken"],
 ["Pectoralis major", "Anterior surface of medial half of clavicle sternocostal head, anterior surface of the sternum, superior 6 costal cartilages", "Intertubercular groove of the humerus", "Pectoral branch thoracoacromial trunk and internal mammary, lateral intercostal arteries, lateral thoracic perforators", "Lateral and medial pectoral nerve clavicular head: C5/6; sternocostal head: C7/8 T1", "Clavicular head; flexes the humerus sternocostal head; extends the humerus; as a whole, adducts and medially rotates the humerus; draws scapula anterioinferiorly", "Anterior and midline (sternal defects); used as a pedicle graft based on the primary blood supply or as a turnover flap based on secondary supply, possible displacement of the breast and abduction medial rotation loss of arm"],
 ["Serratus anterior", "Fleshy slips from the outer surface of upper 8 or 9 ribs", "Costal aspect of medial margin of the scapula", "Lateral thoracic artery (upper part), thoracodorsal artery (lower part)", "Long thoracic nerve from roots of brachial plexus C5–C7", "Protracts and stabilizes scapula, assists in upward rotation", "Small muscle best suited as an intrathoracic flap"],
 ["Rectus abdominis", "Pubis", "Costal cartilages of ribs 5–7, xiphoid process of sternum", "Superior epigastric artery supply and deep inferior epigastric artery", "Segmentally by thoracoabdominal nerves T7–T12", "Flexion of trunk/lumbar vertebrae postural muscle; assists with breathing, helps to create intra-abdominal pressure", "Lower anterior chest wall; some muscle atrophy occurs owing to denervation; if based on superior epigastric, adequate blood flow by way of the IMA required"],
 ["External oblique", "Fleshy digitations from lower 8 costae; broad, thin, and irregularly quadrilateral, its muscular portion occupying the side", "Lower iliac crest, inguinal ligament, upper aponeurosis anterior abdominal wall, decussates at the linea alba with contralateral fibers", "Lower thoracic intercostal vessels", "Intercostal nerves T5–T11, subcostal nerve T12", "Rotates torso", "Upper abdomen and lower thoracic defects as far as the inframammary fold"],
], "<i>IMA</i>, internal mammary artery.")
R12_2 = _t("Review of PRS Table 12.2. Classification of infected sternotomy wounds.", ["Type I", "Type II", "Type III"], [
 ["Occurs within first few days<br>Serosanguineous drainage<br>Cellulitis absent<br>Mediastinum soft and pliable<br>Osteomyelitis and costochondritis absent<br>Cultures usually negative",
  "Occurs within first few weeks<br>Purulent drainage<br>Cellulitis present<br>Mediastinal suppuration<br>Osteomyelitis frequent, costochondritis rare<br>Cultures positive",
  "Occurs months to years later<br>Chronic draining sinus tract<br>Cellulitis localized<br>Mediastinitis rare<br>Osteomyelitis, costochondritis, or retained foreign body always present<br>Cultures positive"],
])
P13_1 = _t("PRS Essentials Table 1. Considerations during chest wall reconstruction.", [], [
 ["Size of the defect", "• Some authors advocate skeletal reconstruction when the defect is four ribs or more<sup>98,99</sup><br>• Others use the actual size of the defect and believe that defects more than 5 cm in diameter are more likely to benefit from prosthetic reconstruction<sup>92,100</sup><br>• Soft tissue–only reconstruction is often considered adequate for smaller defects"],
 ["Location of the defect", "• Defects in the anterior (and anterolateral) chest wall require stability reconstruction more often than posterior chest wall because they more mobile and have stronger impact on the respiratory function<sup>101</sup><br>• Prosthetic stability reconstruction is thought to be required less often in the posterior chest wall than in the anterolateral chest wall because the scapula and its surrounding muscle attachment provide more stability in the former<br>• Small (&lt;5-cm) posterior defects under the scapula or above the fourth rib can often be closed with soft tissue, without reconstructing the skeletal component<sup>97</sup>"],
 ["Condition of the chest wall", "• Radiation leads to chest wall stiffness and fibrosis; therefore, muscle flaps alone often provide enough stabilization for large irradiated defects without causing flail segments<sup>102</sup>"],
])
