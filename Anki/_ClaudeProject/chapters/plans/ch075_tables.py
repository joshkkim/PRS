# Tables for the ch 75 figure rerun (2026-10-21), typed from the page text (pymupdf table extraction / text cache)
# and compared with the page images cell by cell. En dashes written as hyphens only where the book prints a hyphen.
_TB = '<table border="1" cellpadding="3" style="border-collapse:collapse;">'
def _tbl(cap, head, rows, foot="", sub=None):
    h = ""
    if sub: h += f'<tr><th colspan="{len(head)}">{sub}</th></tr>'
    if head: h += "<tr>" + "".join(f"<th>{c}</th>" for c in head) + "</tr>"
    b = ""
    for r in rows:
        if isinstance(r, str): b += f'<tr><td colspan="{len(head)}"><b>{r}</b></td></tr>'
        else: b += "<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>"
    return f"<b>{cap}</b><br>" + _TB + h + b + "</table>" + (f"<br>{foot}" if foot else "")
B = "&bull; "
def _bl(*items): return "<br>".join(B + i for i in items)
def _br(*items): return "<br>".join(items)

# ---------------- Grabb ch 74 (taken into this scope: Grabb 74 has no cards of its own) and ch 75
G741 = _tbl("Table 74.1. Common vitamins and elements that require supplementation after bariatric surgery.",
  ["Vitamin/Mineral", "Deficient Patients (%)", "Etiology of Malabsorption", "Symptoms/Complications of Deficiency", "Supplementation Recommendation<sup>b</sup>"], [
  ["Calcium", "40%-50%", "Absorption sites (duodenum and jejunum) bypassed", _bl("Muscle weakness/tetany", "Osteoporosis"), "Calcium citrate 1500 mg PO daily"],
  ["Iron (Fe)", "25%-50%", "Decreased gastric acid", _bl("Microcytic anemia", "Fatigue", "Generalized weakness"), "Iron sulfate 325 m PO daily"],
  ["Vitamin B<sub>1</sub> (thiamine)", "20%-30%", "Decreased oral intake; persistent nausea/vomiting", _bl("Neurologic manifestations", "Wernicke encephalopathy", "Beriberi"), "12 mg PO daily"],
  ["Vitamin B<sub>9</sub> (folate)", "30%-50%", "Poor dietary intake", _bl("Thrombocytopenia", "Changes in pigmentation or ulceration of skin or mucosa"), "500 &mu;g PO daily"],
  ["Vitamin B<sub>12</sub>", "10%-15%", "Decreased intrinsic factor (produced in antrum of stomach) required for absorption in terminal ileum", _bl("Megaloblastic anemia", "Peripheral neuropathy"), "PO: 500 &mu;g daily<br>IM or SQ: 1000 &mu;g injection monthly"],
  ["Vitamin D", "20%-40%", "Poor sun exposure", _bl("Osteoporosis", "Increased risk of infection, chronic disease"), "Ergocalciferol (D<sub>2</sub>) or cholecalciferol (D<sub>3</sub>) 3000 IU PO daily"],
  ["Zinc", "20%-40%", "Absorption sites (duodenum and jejunum) bypassed", _bl("Decrease immune system function", "Poor wound healing", "Hair loss", "Folate deficiency"), "10 mg PO daily"]],
  foot="<sup>a</sup>Signs of deficiency should be screened for at any visit to allow for correction before serious complications arise.<br><sup>b</sup>These are recommendations for supplementation in a person with already-established normal levels of micronutrients based on the American Society for Metabolic &amp; Bariatric Surgery. A patient with lower than reference range levels requires larger doses and closer monitoring. Recommendations for women attempting to get pregnant or currently pregnant are generally higher. This table is not all-encompassing, and there are several other doses and routes of administration for many of these supplements.<br>IM, intramuscular; IU, international units; PO, per os (oral); SQ, subcutaneous.")
G742 = _tbl("Table 74.2. Guidelines for selecting procedure combinations.", ["Generally Favorable Combinations of Procedures", "Caveats and Pitfalls"], [
  [_br("Abdominoplasty and mastopexy (a)", "Abdominoplasty and brachioplasty (b)", "Circumferential lower body lift and brachioplasty", "Circumferential lower body lift and mastopexy", "Transverse upper body lift/torsoplasty and mastopexy", "Mastopexy and brachioplasty", "Mastopexy and vertical thigh lift", "Brachioplasty and vertical thigh lift"),
   _br("(a) A loose inframammary fold may be displaced during abdominoplasty and impact planned markings for mastopexy", "(b) Brachioplasty concurrent with another procedure may limit a patient&rsquo;s ability to get out of bed independently in the early postoperative period")],
  ["<b>Combinations that Require Caution and Planning</b>", "<b>Caveats and Pitfalls</b>"],
  [_br("Circumferential lower body lift and vertical thigh left (c)", "Circumferential lower body lift and transverse upper body lift (d)", "Transverse upper body lift/torsoplasty and brachioplasty (e)"),
   _br("(c) There is a high magnitude of recovery for this combination, as well as opposing vectors of tension", "(d) Opposing vectors of tension may result in displacement of scar position", "(e) Extension of brachioplasty scar inferiorly onto lateral chest may result in confluence of scars (&ldquo;T&rdquo; point) that is prone to breakdown")]])
G752 = _tbl("Table 75.2. Nerves at risk for injury during an abdominoplasty.", ["Nerve", "Danger Zone", "Symptoms of Injury"], [
  ["Lateral femoral cutaneous", "Passes through inguinal ligament 1 cm medial to ASIS", "Numbness/pain along anterolateral thigh"],
  ["Iliohypogastric", "Lateral aspect of low horizontal incision near inguinal ligament", "Numbness/pain along the inguinal crease and lateral gluteal region"],
  ["Ilioinguinal", "Lateral aspect of low horizontal incision near inguinal ligament", "Numbness along the medial thigh and scrotum/labia"],
  ["Intercostal", "Plane between the internal oblique and transversus abdominis. Lateral branches penetrate fascia at midaxillary line and travel in subcutaneous tissues", "Numbness in abdominal/flank dermatome"]])

# ---------------- Janis
J1181 = _tbl("Table 118.1. Volume of infiltrate by technique.", ["Technique", "Infiltrate"], [
  ["Dry", "No infiltrate"], ["Wet", "200&ndash;300 mL/area*"], ["Superwet", "1 mL infiltrated 1 mL aspirate*"], ["Tumescent", "Infiltrate to skin turgor<br>2&ndash;3 mL infiltrate: 1 mL aspirate"]],
  foot="*Infiltrate may contain lidocaine, epinephrine, and/or sodium bicarbonate, depending on surgeon&rsquo;s preference.")
J1182 = _tbl("Table 118.2. Estimated blood loss by technique.", ["Technique", "Estimate of Blood Loss (As % of Volume)"], [
  ["Dry", "20&ndash;40"], ["Wet", "4&ndash;30"], ["Superwet", "1"], ["Tumescent", "1"]])
J1183 = _tbl("Table 118.3. Surgical endpoints for UAL and SAL/PAL.", ["Endpoint", "UAL", "SAL/PAL"], [
  ["Primary", "Loss of tissue resistance Blood aspirate", "Final contour<br>Symmetrical pinch test results"],
  ["Secondary", "Treatment time<br>Treatment volume", "Treatment time<br>Treatment volume"]],
  foot="PAL, power-assisted liposuction; SAL, suction-assisted liposuction; UAL, ultrasound-assisted liposuction.")
J1201 = _tbl("Table 120.1. Indications.", ["Procedure", "Excess Fat", "Excess Skin", "Skin Tone", "Diastasis"], [
  ["Liposuction", "Mild", "None", "Good", "None"],
  ["Liposuction and endoscopic repair", "Mild", "None", "Good", "Present"],
  ["Mini-abdominoplasty", "Infraumbilical", "Infraumbilical", "Good", "Present"],
  ["Traditional or lipoabdominoplasty", "Significant and not confined to infraumbilical region", "Significant and not confined to infraumbilical region", "Fair to poor", "Present"],
  ["Circumferential", "Mild to moderate", "Extends to back", "Fair to poor", "Present"],
  ["High lateral tension", "Mild to moderate", "Lateral abdominal area and thigh", "Poor", "Present"],
  ["Fleur-de-lis", "Mild to moderate", "Vertical and horizontal", "Fair to poor", "Present"],
  ["Reverse abdominoplasty", "Mild to moderate", "Upper abdomen", "Fair to poor", "Present"]])
J1221 = _tbl("Table 122.1. NIH classification by body mass index (BMI).", ["BMI (kg/m<sup>2</sup>)", "Class"], [
  ["25&ndash;29.9", "Overweight"], ["30&ndash;34.9", "Class I (low risk) obesity"], ["35&ndash;39.9", "Class II (medium risk) obesity"], ["&ge;40", "Class III (high risk) obesity"]])
J1222 = _tbl("Table 122.2. Body mass index (BMI) and operative recommendations.", ["BMI", "Recommendation"], [
  ["30&ndash;34.9", "Body contouring in appropriate candidates"], ["34&ndash;39.9", "Encourage more weight loss"], ["40+", "Do not operate"]])
J1223 = _tbl("Table 122.3. Classification and procedure selection.", ["Type", "Back Fat Distribution", "Buttock Projection"], [
  ["I", "Minimal upper and lower back fat, lower back pinch test &lt; 5 cm", "Deflated buttock"],
  ["II", "Minimal upper back fat with substantial lower back fat, lower back pinch test &gt; 5 cm", "Deflated buttock"],
  ["III", "Substantial upper and lower back fat, lower back pinch test &gt; 5 cm", "Deflated buttock"],
  ["IV", "Back fat distribution is not taken into account", "Good buttock projection"]])

# ---------------- Neligan V2 (col 12)
_FOD = "Data from Fodor PB. Wetting solutions in aspirative lipoplasty: a plea for safety in liposuction. <i>Aesthet Plast Surg</i>. 1995;19:379&ndash;380."
N2521 = _tbl("Neligan V2 Table 25.2.1. Estimated blood loss with different liposuction techniques.", ["Technique", "Estimated blood loss as percentage of volume aspirated"], [
  ["Dry", "20%&ndash;45%"], ["Wet", "4%&ndash;30%"], ["Superwet", "1%"], ["Tumescent", "1%"]], foot=_FOD)
N2522 = _tbl("Neligan V2 Table 25.2.2. Techniques of liposuction and infiltrates.", ["Technique", "Infiltrate", "Volume aspirate"], [
  ["Dry", "No infiltrate", "To treatment endpoint"], ["Wet", "200&ndash;300 mL/area", "To treatment endpoint"],
  ["Superwet", "1 mL infiltrate:1 mL aspirate", "1 mL aspirate/infiltrate (treatment endpoints)"], ["Tumescent", "Infiltrate to skin turgor", "2&ndash;3 mL aspirate/mL"]], foot=_FOD)
N2523 = _tbl("Neligan V2 Table 25.2.3. The most common formulations of wetting solutions.", ["Wetting solution contents", "Quantity"], [
  "Klein&rsquo;s formula", ["Normal saline solution", "1000 mL"], ["1% lidocaine", "50 mL"], ["1:1000 epinephrine", "1 mL"], ["8.4% sodium bicarbonate", "12.5 mL"],
  "Hunstad&rsquo;s formula", ["Ringer&rsquo;s lactate solution", "1000 mL at 38&ndash;40&deg;C"], ["1% lidocaine", "50 mL"], ["1:1000 epinephrine", "1 mL"],
  "Fodor&rsquo;s formula", ["Ringer&rsquo;s lactate solution", "1000 mL"], ["Aspirates &lt;2000 mL 1:500 epinephrine", "1 mL"], ["Aspirates 2000&ndash;4000 mL 1:1000 epinephrine", "1 mL"], ["Aspirates &gt;4000 mL 1: 500 epinephrine", "1 mL"],
  "UT Southwestern formula", ["Ringer&rsquo;s lactate solution", "1000 mL at 21&deg;C"], ["Aspirates &lt;5000 mL 1% lidocaine", "30 mL"], ["Aspirates &gt;5000 mL 1% lidocaine", "15 mL"], ["1:1000 epinephrine", "1 mL"]])
N2524 = _tbl("Neligan V2 Table 25.2.4. Surgical endpoints for suction-assisted liposuction/power-assisted liposuction (SAL/PAL) and ultrasound-assisted liposuction (UAL).",
  ["Modality", "Mechanism", "Primary treatment endpoints", "Secondary treatment endpoints"], [
  ["SAL/PAL", "Direct tissue cutting/avulsion at cannula holes", "Final contour and symmetrical pinch test", "Treatment time, number of cannula strokes, and treatment volume"],
  ["UAL", "Cavitation to disrupt and emulsify tissue, followed by aspiration. Direct cutting less important", "Loss of tissue resistance and appearance of blood in aspirate", "Treatment time and aspiration volume"]])
N2525 = _tbl("Neligan V2 Table 25.2.5. Typical cannula size and location utilized.", ["Site", "Evacuation (mm)", "Contouring (mm)"], [
  ["Neck", "2.4", "2.4 and 1.8"], ["Arms", "3.7", "3.0 and 2.4"], ["Back", "3.7", "3.0"], ["Hips", "4.6 (deep plane only)", "3.7 and 3.0"],
  ["Abdomen", "3.7 (deep plane only)", "3.7 and 3.0"], ["Thighs", "3.7 (deep plane only)", "3.0"], ["Knees", "3.0", "2.4"], ["Calves/ankles", "3.0", "2.4"]])
N2526 = ("<b>Neligan V2 Table 25.2.6. UT Southwestern modification of Davison&ndash;Caprini model.</b><br>" + _TB
  + '<tr><th colspan="4">Step I: exposing risk factors</th></tr><tr><th>1 Factor</th><th>2 Factors</th><th>3 Factors</th><th>5 Factors</th></tr>'
  + "<tr><td>Minor surgery</td><td>Major surgery (general anesthesia or time &gt;1 h)<br>Immobilization<br>Central venous access<br>BMI &gt;30</td><td>Previous MI/CHF<br>Severe sepsis<br>Free flap<br>Circumferential abdominoplasty</td><td>Hip/pelvis/leg fracture<br>Stroke<br>Multiple trauma</td></tr>"
  + '<tr><th colspan="4">Step II: predisposing factors</th></tr><tr><th colspan="2">Clinical setting (factors)</th><th>Inherited (factors)</th><th>Acquired (factors)</th></tr>'
  + '<tr><td colspan="2">Age 40&ndash;60 (1)<br>Age &gt;60 (2)<br>History of DVT/PE (3)<br>Pregnancy (1)<br>Malignancy (2)<br>OCP/HRT therapy (2)</td><td>Any genetic hypercoagulable state (3)</td><td>Lupus anticoagulant (3)<br>Antiphospholipid antibody (3)<br>Myeloproliferative disorder (3)<br>HIT (3)<br>Homocystinemia (3)<br>Hyperviscosity (3)</td></tr>'
  + '<tr><th colspan="4">Total of step I and step II</th></tr><tr><th colspan="4">Step III: orders</th></tr>'
  + '<tr><td>1 Factor</td><td>Low risk</td><td colspan="2">Ambulate t.i.d.</td></tr>'
  + '<tr><td>2 Factors</td><td>Moderate risk</td><td colspan="2">Intermittent pneumatic compression device and elastic compression stocking on patient at all times while not ambulating</td></tr>'
  + '<tr><td>3 Factors</td><td>High risk</td><td colspan="2">Intermittent pneumatic compression device and elastic compression stocking on patient at all times while not ambulating</td></tr>'
  + '<tr><td>&gt;4 Factors</td><td>Highest risk</td><td colspan="2">Intermittent pneumatic compression device and elastic compression stocking on patient at all times while not ambulating<br>+<br>Lovenox 40 mg subcutaneously daily postoperative</td></tr>'
  + "</table><br>BMI, body mass index; CHF, congestive heart failure; DVT, deep venous thrombosis; HIT, heparin-induced thrombocytopenia; HRT, hormone replacement therapy; MI, myocardial infarction; OCP, over-the-counter progesterone; PE, pulmonary embolism.")
N271 = _tbl("Neligan V2 Table 27.1. Abdominoplasty system of classification and treatment for abdominal contour surgery: based on the treatable soft-tissue layers of the skin, fat, and muscle.",
  ["Type", "Skin", "Fat", "Musculofacial system", "Treatment"], [
  ["I", "Minimal laxity", "Variable", "Minimal diastasis", "Suction-assisted lipectomy"], ["II", "Mild laxity", "Variable", "Lower diastasis", "Mini-abdominoplasty"],
  ["III", "Moderate laxity", "Variable", "Lower &plusmn; upper diastasis", "Modified abdominoplasty"], ["IV", "Severe laxity", "Variable", "Complete upper and lower diastasis", "Standard abdominoplasty with or without suction lipectomy"]])
N273 = _tbl("Neligan V2 Table 27.3. CosmetAssure database of complications based on their insured patients who returned to the operating room within 30 days of their abdominoplasty.",
  ["Complication", "%"], [["Infection", "1.63"], ["Hemorrhage", "1.17"], ["Fluid overload", "0.33"], ["R/O DVT<sup>b</sup>", "0.3"], ["Hypoxia", "0.24"], ["Pulmonary dysfunction", "0.22"],
  ["R/O PE<sup>b</sup>", "0.22"], ["PE", "0.19"], ["Severe hypertension", "0.16"], ["DVT", "0.16"], ["Overall R/O rate of abdominoplasties", "4.7"], ["Overal R/O rate of other cosmetic procedures", "1.37"]],
  foot="Abbreviations: DVT, deep venous thrombosis; PE, pulmonary embolism; R/O, reportable occurrence.<br><sup>a</sup>Abdominoplasty alone 37%; abdominoplasty with multiple procedures 67%.<br><sup>b</sup>About half of suspected DVTs were DVTs; almost all suspected PEs were positive.")
_MAT = "Data from the author national survey of American Society of Plastic Surgeons members on complications in abdominoplasty. Matarasso A, Swift R, Rankin M. Abdominoplasty and abdominal contour surgery: a national plastic surgery survey. <i>Plast Reconstr Surg</i>. 2006;117(6):1797&ndash;1808."
N274 = _tbl("Neligan V2 Table 27.4. Local abdominal contour surgery complications.", ["Complications", "Liposuction (%)", "Limited abdominoplasties (%)", "Full abdominoplasties (%)"], [
  ["Contour irregularity", "9.2", "4.9", "5"], ["Major skin necrosis (requiring re-operation)", "0", "1", "1"], ["Minor skin necrosis (healed spontaneously)", "0", "4", "4.4"],
  ["Scar revision", "0.03", "2.4", "4.9"], ["Hematoma", "0.04", "0.08", "1.4"], ["Wound infection", "1", "0.02", "1.1"], ["Wound dehiscence", "0", "1", "1"],
  ["Umbilical abnormality (requiring re-operation)", "0", "0.05", "1.2"], ["Dissatisfied patient (unfulfilled expectations)", "3.3", "2.9", "2.2"], ["Need for second surgery", "3.5", "2.4", "3.4"]], foot=_MAT)
N275 = _tbl("Neligan V2 Table 27.5. Systemic abdominal contour surgery complications.", ["Complications", "Liposuction", "Limited abdominoplasties (%)", "Full abdominoplasties (%)"], [
  ["Local anesthesia (i.e., wetting solution)", "0", "0", "0"], ["Major anesthesia", "0", "0", "0"], ["Malpractice action", "0", "0", "0.01"], ["Blood transfusion", "0", "0", "0.04"],
  ["Deep vein thrombophlebitis", "0", "0.01", "0.04"], ["Pulmonary embolism", "0", "0", "0.02"], ["Intra-abdominal perforation", "0", "0", "0"], ["Death", "0", "0", "0"], ["Readmission to hospital", "0.01", "0.01", "0.05"]], foot=_MAT)
N276 = _tbl("Neligan V2 Table 27.6. Comparison of results of abdominoplasty complications.", ["Complication", "Matarasso et al., 2006", "Hester et al., 1989", "Grazer and Goldwyn, 1977", "Pitanguy, 1983", "Teimourian and Rogers, 1989"], [
  ["No. of procedures", "11,016", "563", "10,490", "539", "25,562"], "Local (%) complications",
  ["Necrosis minor", "4.4", "0.9 (minimal slough)", "5.4 (wound dehiscence)", "1.4", ""], ["Necrosis major", "1", "", "", "0.3", ""], ["Seroma", "", "2.5", "", "5.8", "8.58"],
  ["Infection", "1.1", "1.1", "7.3", "", ""], ["Blood loss", "&lt;1.0", "14.2", "", "", ""], ["Hypertrophic scars", "&lt;1.0", "", "", "3.7", ""], ["Hematoma", "1.4", "", "6", "", ""],
  ["Wound infection", "1", "", "", "", ""], ["Dehiscence", "1", "", "", "0.3", ""], ["Umbilical abnormality", "1.2", "", "", "0.3", ""], ["Dissatisfied patient", "2.2", "", "", "", ""],
  ["Need for second operation", "3.4", "", "", "", ""], ["Scar revision", "4.9", "", "", "", ""], ["Contour irregularity", "5", "", "", "", ""], "Systemic (%) complications",
  ["Deep vein thrombosis", "0.04", "", "1.1", "", "0.29"], ["Pulmonary embolism", "0.02", "1.1", "0.8", "", "0.25"], ["Pulmonary fat embolism", "0", "", "", "", "0.02"],
  ["Blood transfusion", "0.04", "", "", "", "0.04"], ["Death", "0", "", "0.16", "", "0.04"], ["Anesthesia complications", "0", "", "", "", "0.01"], ["Readmission to hospital", "0.05", "", "", "", ""],
  ["Malpractice action", "0.01", "", "0.18", "", ""]])
N341 = _tbl("Neligan V2 Table 34.1. Body mass index (BMI) and gluteal contouring procedure selection.", ["BMI", "Gluteal contouring procedures"], [
  ["BMI &lt;25", "CBL/EBL with AGA &plusmn; fat transfer &plusmn; adjunctive excisional procedures"], ["BMI 25&ndash;30", "Fat transfer, &plusmn; adjunctive excisional procedures &plusmn; CBL with AGA"],
  ["BMI &gt;30", "CBL/EBL, liposuction &plusmn; fat transfer &plusmn; adjunctive excisional procedures"]],
  foot="AGA, Autologous gluteal autoaugmentation; CBL, circumferential bodylift; EBL, excisional buttock lift.")
PE1 = _tbl("PRS Essentials Table 1. Types of tumescent solutions.", ["Tumescent Technique", "Infiltrate", "Estimate of Blood Loss (as a % of volume aspirated)"], [
  ["Dry", "No infiltrate", "20-45"], ["Wet", "200-300 cc&rsquo;s/area", "4-30"], ["Superwet", "1 cc / 1 cc aspirate", "&lt;1"], ["Tumescent", "2-3 cc infiltrate per 1 cc aspirate", "&lt;1"]])
