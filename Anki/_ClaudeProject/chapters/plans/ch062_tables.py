# Tables for the ch 62 update run (2026-10-22), typed from the page images (150 dpi renders in work/t_*.png)
# and checked cell by cell against the page; words checked mechanically against pdftotext of each page.
_TB = '<table border="1" cellpadding="3" style="border-collapse:collapse;">'

def tbl(cap, head, rows, foot=""):
    h = ("<tr>" + "".join(f"<th>{c}</th>" for c in head) + "</tr>") if head else ""
    b = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f"<b>{cap}</b><br>" + _TB + h + b + "</table>" + (f"<br>{foot}" if foot else "")

# Janis p711
J501 = tbl("Table 50.1. Classification: polythelia and polymastia.", [], [
    ["Class I", "Complete breast, with glandular tissue, areola, and nipple"],
    ["Class II", "Supernumerary breast with glandular tissue and nipple, but <i>no areola</i>"],
    ["Class III", "Supernumerary breast with glandular tissue and areola, but <i>no nipple</i>"],
    ["Class IV", "Ectopic breast tissue, with <i>no areola or nipple</i>"],
    ["Class V", "<b>Pseudomamma:</b> Nipple and areola, but <i>no glandular tissue;</i> may have fatty tissue without parenchyma"],
    ["Class VI", "<b>Polythelia:</b> Nipple only"],
    ["Class VII", "<b>Polythelia areolaris:</b> Areola only"],
    ["Class VIII", "<b>Polythelia pilosa:</b> Patch of hair only"]])

# Janis p713
J502 = tbl("Table 50.2. Classification: athelia, amastia, and amazia.", [], [
    ["Group 1", "Bilateral amastia with associated ectodermal congenital defects"],
    ["Group 2", "Unilateral defects"],
    ["Group 3", "Bilateral amastia with no associated defects"]])

# Janis p714
J503 = tbl("Table 50.3. Tuberous breast grading system.",
    ["Type", "Breast Base", "Inframammary Fold", "Skin Envelope", "Breast Volume", "Ptosis"], [
    ["I", "Minor constriction", "Minor elevation medially", "Sufficient", "Minimally deficient", "None"],
    ["II", "Moderate constriction", "Elevation medially with minor elevation laterally", "Insufficient inferiorly", "Mild to moderate deficiency", "Minimal to moderate"],
    ["III", "Severe constriction", "Elevation of the entire fold", "Insufficient circumferentially", "Severe deficiency", "Severe"]])

# Janis p719
J511 = tbl("Table 51.1. Generations of silicone gel-filled breast implants.",
    ["Implant Generation", "Production Period", "Characteristics"], [
    ["First", "1960s", "Thick shell (0.25 mm average)<br>Thick viscous gel<br>Dacron patch"],
    ["Second", "1970s", "Thin shell (0.13 mm average)<br>Less viscous gel<br>No patch"],
    ["Third", "1980s", "Thick, silica-reinforced barrier coats shells"],
    ["Fourth", "1992–present", "Stricter manufacturing standards<br>Refined third-generation devices"],
    ["Fifth", "1993–present", "Cohesive silicone gel-filled devices<br>Form-stable devices"]],
    "(Adapted from Adams WP Jr, Mallucci P. Breast augmentation. Plast Reconstr Surg 2012; 130:598e–612e.)")

# Janis p723
J512 = tbl("Table 51.2. Incision options for breast augmentation.",
    ["Factor", "Axillary", "Periareolar", "Inframammary", "Transumbilical*"], [
    ["<b>Implant Plane</b>", "", "", "", ""],
    ["Submuscular", "+", "+", "+", "–"],
    ["Subglandular", "–", "+", "+", "+"],
    ["<b>Implant Type</b>", "", "", "", ""],
    ["Saline, round", "+", "+", "+", "+"],
    ["Saline, shaped", "–", "+", "+", "–"],
    ["Silicone, round or shaped", "–", "+", "+", "–"],
    ["<b>Preoperative Breast Volume</b>", "", "", "", ""],
    ["High (&gt;200 g)", "+", "+", "+", "+"],
    ["Low (&lt;200 g)", "+", "+", "–", "+"],
    ["<b>Preoperative Breast Base Position</b>", "", "", "", ""],
    ["High", "+", "+", "+", "+"],
    ["Low", "–", "+", "+", "+"],
    ["<b>Breast Shape</b>", "", "", "", ""],
    ["Tubular", "—", "+", "—", "—"],
    ["Glandular ptosis", "+", "+", "+", "+"],
    ["Ptosis (grades I and II)", "–", "+", "–", "–"],
    ["<b>Areolar Characteristics</b>", "", "", "", ""],
    ["Small diameter", "+", "—", "+", "+"],
    ["Light or indistinct", "+", "–", "+", "+"],
    ["<b>Inframammary Fold</b>", "", "", "", ""],
    ["None", "+", "+", "—", "+"],
    ["High", "+", "+", "–", "+"],
    ["Low", "+", "+", "+", "+"],
    ["<b>Secondary Procedure</b>", "–", "+", "+", "–"]],
    "*Included for completeness, but generally not recommended.<br>+, Applicable; –, not generally recommended.<br>(Adapted from Hidalgo DA. Breast augmentation: choosing the optimal incision, implant, and pocket plane. Plast Reconstr Surg 2000; 105:2202–2206.)")

# Janis p753
J521 = tbl("Table 52.1. Breast contouring at time of explantation and choice of technique.",
    ["Ptosis Type", "Characteristics", "Technique"], [
    ["Pseudoptosis", "• Adequate volume<br>• Good nipple position<br>• Nipple to inframammary fold: 6 cm", "Inframammary fold wedge excision"],
    ["Grade I", "• Nipple repositioned &lt;2 cm<br>• Areola: &lt;50 mm diameter", "Periareolar mastopexy<br>Vertical mastopexy"],
    ["Grade II", "• Nipple repositioned 2–4 cm", "Wise-pattern mastopexy"],
    ["Grade III", "• Nipple repositioned &gt;4 cm<br>• &lt;4 cm breast thickness", "Delayed mastopexy<br>(3 months, smoker)"]])

# Janis p762
J531 = tbl("Table 53.1. Complication rates for one-stage augmentation-mastopexy.",
    ["Complication", "Rate for Stevens et al (321 patients) (%)", "Rate for Calobrace et al (235 primary augmentation-mastopexy patients) (%)"], [
    ["Reoperation", "14.6", "20"], ["Tissue related", "3.7", "11.5"], ["Implant related", "10.9", "8.5"],
    ["Implant rupture", "3.7", "0.4"], ["Unattractive scarring", "2.5", "2.1"], ["Recurrent ptosis or bottoming out", "2.2", "3.0"],
    ["Nipple malposition or asymmetry", "2.2", "3.0"], ["Capsular contracture", "1.9", "3.8"], ["Breast asymmetry", "1.6", "2.1"],
    ["Infection", "1.3", "0.4"], ["Loss of nipple sensation", "1.2", "NA"], ["Nipple loss or depigmentation", "0.6", "2.6"],
    ["Implant malposition", "0.3", "0.4"], ["Hematoma", "0.6", "1.3"], ["Seroma", "NA", "0.4"]],
    "(Adapted from Stevens WG, Freeman ME, Stoker DA, et al. One-stage mastopexy with breast augmentation: a review of 321 patients. Plast Reconstr Surg 2007; 120:1674–1679; and Calobrace MB, Herdt DR, Cothron KJ. Simultaneous augmentation/mastopexy: a retrospective 5-year review of 332 consecutive cases. Plast Reconstr Surg 2013; 131:145–156.)")

# Janis p763
J532 = tbl("Table 53.2. Comparison of complication rates in the series from Adams.",
    ["Procedure", "Number", "Complication Rate (%)", "Reoperation Rate (%)"], [
    ["One-stage augmentation-mastopexy", "91", "10", "6.5"],
    ["Two-stage augmentation-mastopexy", "14", "7", "7"],
    ["Mastopexy alone", "71", "14", "1.4"]],
    "(Adapted from Lee MR, Unger JG, Adams WP. The tissue triad: a process approach to augmentation mastopexy. Plast Reconstr Surg 2014; 134(2):215–225.)")

# Review of PRS p121
R111 = tbl("Review of PRS Table 11.1. Grades of capsular contracture divided into the following four types.",
    ["Grade", "Description"], [
    ["I", "Capsular contracture of the augmented breast feels as soft as an unoperated breast"],
    ["II", "Capsular contracture is minimal, breast is less soft than an unoperated breast, implant can be palpated but is not visible"],
    ["III", "Capsular contracture is moderate, breast is firmer, implant can be palpated easily and may be distorted or visible"],
    ["IV", "Capsular contracture is severe and breast is hard, tender, and painful, with significant distortion present. The capsule thickness is not directly proportional to palpable firmness, although some relationship may exist"]],
    "(Reproduced with permission from Spear SL, Baker JL Jr. Classification of capsular contracture after prosthetic breast reconstruction. Plast Reconstr Surg. 1995;96(5):1119–1124.)")

# ---- Neligan V5 (pass 2), typed from 150 dpi page renders (work/tn*.png)
_FOOT = "Adjustments for individual patients:<br>• Subtract 0.5 cm for: loose skin, prepectoral position or if patient desires more upper pole fullness<br>• Add 0.5 cm for: tight skin, &gt;3 cm upper pole pinch thickness or if patient desires more lower pole fullness."
N1T1 = tbl("Neligan V5 Table 1.1. Guidelines for lowering IMF for textured implants (Randquist).", ["Base diameter", "Distance to new IMF (nipple on stretch)"], [
    ["11.5 cm", "8.0 cm"], ["12.0 cm", "8.5 cm"], ["12.5 cm", "9.0 cm"], ["13.0 cm", "9.5 cm"], ["13.5 cm", "10 cm (never more)"]], _FOOT)
N1T2 = tbl("Neligan V5 Table 1.2. Guidelines for lowering IMF for smooth implants.", ["Base diameter", "Distance to new IMF (nipple on stretch)"], [
    ["11.5 cm", "7 cm"], ["12.0 cm", "7.5 cm"], ["12.5 cm", "8 cm"], ["13.0 cm", "8.5 cm"], ["13.5 cm", "9 cm (never more)"]], _FOOT)
N2T1 = tbl("Neligan V5 Table 2.1. ISO classification of implants by surface roughness.", ["Surface", "Size", "Examples"], [
    ["Smooth", "&lt;10 micron", "All smooth<br>SilkSurface Motiva<br>Nano surface Sebbin"],
    ["Microtextured", "10–50 micron", "Siltex Mentor<br>POLYtxt (POLYTECH)<br>Microcell (Allergan)"],
    ["Macrotextured", "&gt;50 micron", "Biocell and polyurethanes"]])
N2T2 = tbl("Neligan V5 Table 2.2. Jones and Deva classification of implants by surface area.", ["Surface area", "Group", "Examples"], [
    ["Minimal", "1", "All smooth<br>Silk surface Motiva"], ["Low", "2", "Mentor – Siltex<br>Nagor"],
    ["Intermediate", "3", "Biocell<br>Eurosilicone"], ["High", "4", "All polyurethanes"]])
N5T1 = tbl("Neligan V5 Table 5.1. Vertical limb length based on desired cup size.", ["Desired cup size", "Vertical limb length (cm)"], [
    ["B cup", "5"], ["C cup", "6"], ["D cup", "7"], ["DD cup", "8"]])
N7T1 = tbl("Neligan V5 Table 7.1. Capsular contracture classification.", ["Stage", "Palpation"], [
    ["Baker Grade I", "Breast is soft; implant is not palpable"], ["Baker Grade II", "Breast is solid; implant is palpable but not visible"],
    ["Baker Grade III", "Breast is hardened; implant is palpable and visible"], ["Baker Grade IV", "Breast is hard, deformed, painful; implant is palpable and visible"]])
N11T1 = tbl("Neligan V5 Table 11.1. MD Anderson Cancer Center TNM staging for breast implant-associated anaplastic large cell lymphoma.",
    ["Tumor extent", "T1", "T2", "T3", "T4"], [
    ["T", "Confined to effusion or a layer on luminal side of capsule", "Early capsule infiltration", "Cell aggregates or sheets infiltrating the capsule", "Lymphoma infiltrates beyond the capsule"],
    ["<b>Lymph nodes</b>", "<b>N0</b>", "<b>N1</b>", "<b>N2</b>", ""],
    ["N", "No lymph node involvement", "One regional lymph node (+)", "Multiple regional lymph nodes (+)", ""],
    ["<b>Metastasis</b>", "<b>M0</b>", "<b>M1</b>", "", ""],
    ["M", "No distant spread", "Spread to other organs/ distant sites", "", ""],
    ["<b>Stages</b>", "", "", "", ""],
    ["IA", "T1N0M0", "", "", ""], ["IB", "T2N0M0", "", "", ""], ["IC", "T3N0M0", "", "", ""], ["IIA", "T4N0M0", "", "", ""],
    ["IIB", "T1-3N1M0", "", "", ""], ["III", "T(4)N(1–2)M0", "", "", ""], ["IV", "T(any)N(any)M1", "", "", ""]],
    "TNM, tumor, lymph node, metastasis.")
N13T1 = tbl("Neligan V5 Table 13.1. Comparison of imaging modalities.", ["", "Mammography", "Ultrasound", "MRI"], [
    ["<b>Rupture</b>", "Saline-shell collapse<br>Silicone – intra/ extra capsular", "Horizontally stacked echo lines", "Linguine sign"],
    ["<b>Capsular contracture (CC)</b>", "Spherical not oval, bulge", "Thick echogenic capsule", "Increased anterior-posterior (AP) diameter"],
    ["<b>Periprosthetic fluid</b>", "", "Echo patterns", "Increased T2 signal"],
    ["<b>Autologous fat</b>", "Microcalcifications, radiolucent masses", "Echogenic cysts, hypoechoic solid", "Architectural distortion, mass"]],
    "<b>CC</b> – ultrasound: the presence of horizontally stacked echogenic lines corresponding to the displaced envelope within the anechoic silicone gel, or the “stepladder sign,” may be seen, which is in contrast to the normal vertical extensions of radial folds. Magnetic resonance imaging (MRI): increased AP diameter may be seen.<br>"
    "<b>Rupture</b> – MRI. The ruptured envelope is seen as multiple, low signal curvilinear lines within the high-signal silicone gel on T2-weighted and silicone-sensitive sequences, often referred to as the “linguine sign”.<br>"
    "<b>Autologous fat –</b> mammographic findings include scattered microcalcifications, single or multiple radiolucent masses with or without peripheral eggshell calcification, and spiculated masses. Sonographic findings are variable, ranging from simple or complicated cysts with low level internal echoes to cysts with an echogenic anterior margin and associated posterior shadowing resulting from calcification or a hypoechoic solid mass. MRI: calcifications may occasionally be seen as focal signal voids. Fibrosis is seen as focal architectural distortion or as a spiculated mass. Fat necrosis can show enhancement on MRI, with more intense enhancement observed in the early stages of fat necrosis.")
N13T2 = tbl("Neligan V5 Table 13.2. Assessment of implant rupture.", ["", "True positive", "False positive", "Sensitivity", "Specificity", "Positive predictive value"], [
    ["Clinical exam", "5/12", "7/12", "42%", "50%", ""], ["Ultrasound (US)", "6/12", "1/12", "50%", "90%", "86%"],
    ["Magnetic resonance imaging (MRI)", "10/12", "1/12", "84%", "90%", "91%"]],
    "Review of 60 implants/12 ruptures. US and MRI had a concordance of 87% across the group, coming to the same diagnostic conclusion in 52⁄60 implants.<br>"
    "Implant rupture rate in this group was 20%. The patients in this study were self-presenting and symptomatic, and hence this may not be a true reflection of the incidence of rupture in a more general implant population.<br>"
    "Ruptured implants in this group were older implants, consistent with the literature.<br>"
    "The cost of US is significantly less than MRI, which is of increasing importance in a cost-effectiveness driven⁄oriented health service.<br>"
    "Perhaps the greatest limitation of US is that it is highly operator dependent, and in our study there was a 50% sensitivity, meaning significant numbers of false negatives i.e. missed ruptures. US proved to be just as specific as MRI, suggesting that if US detects a suspected ruptured implant, it is extremely likely to be ruptured.<br>"
    "<b>Sensitivity</b>: the true positive rat. Sensitivity = true (+) / true (+) + false (–). Probability of a + test given that the patient is ill.<br>"
    "<b>Specificity</b>: the true negative rate. Specificity = true (–) / true (–) + false (+). Probability of a (–) test given that the patient is well.<br>"
    "We therefore recommend use of MRI in circumstances where clinical suspicion is high.")

# Operative Techniques P4-04 Table 1 (p3212-3213, the table runs over the page break). Printed as in the book: the fifth row reads 10.0 cm.
OT41 = tbl("Operative Techniques Table 1. Calculations for Lowering the Inframammary Fold for Anatomic Implants.",
    ["Breast Implant Width", "Nipple to Fold Distance<sup>a</sup>"], [
    ["11.0 cm", "7.0 ± 0.5 cm"], ["11.5 cm", "7.5 ± 0.5 cm"], ["12.0 cm", "8.0 ± 0.5 cm"], ["12.5 cm", "8.5 ± 0.5 cm"],
    ["10.0 cm", "9.0 ± 0.5 cm"], ["13.5 cm", "9.5 ± 0.5 cm"], ["14.0 cm", "10.0 cm<sup>b</sup>"]],
    "<sup>a</sup>Under maximal stretch.<br><sup>b</sup>No more than 10 cm.<br>[VERIFY: the book prints 10.0 cm in the fifth row; the half-centimetre steps of both columns imply 13.0 cm.]")
