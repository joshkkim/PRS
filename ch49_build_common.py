# -*- coding: utf-8 -*-
"""Shared constants + emitter for the Grabb ch49 (Fat Grafting) card build."""
import base64
import secrets

# ---------------------------------------------------------------- tags
G49 = "!!PSU::Resources::Grabbs.Smith::Part.V::(049)_Fat_Grafting_in_Plastic_Surgery"
G71 = "!!PSU::Resources::Grabbs.Smith::Part.VI::(071)_Secondary_Procedures_for_Breast_Reconstruction_Fat_Grafting"
G75 = "!!PSU::Resources::Grabbs.Smith::Part.VII::(075)_Liposuction_Abdominoplasty_Lipectomy"  # existing tag, verbatim
G19 = "!!PSU::Resources::Grabbs.Smith::Part.II::(019)_Principles_of_Burn_Reconstruction"

J107 = "!!PSU::Resources::Janis::Part.VII::(107)_Fat_Grafting"
J18 = "!!PSU::Resources::Janis::Part.II::(018)_Scars_and_Scar_Management"
J31 = "!!PSU::Resources::Janis::Part.III::(031)_Velopharyngeal_Dysfunction"
J51 = "!!PSU::Resources::Janis::Part.IV::(051)_Breast_Augmentation"          # existing tag, verbatim
J57 = "!!PSU::Resources::Janis::Part.IV::(057)_Autologous_Breast_Reconstruction"   # existing
J58 = "!!PSU::Resources::Janis::Part.IV::(058)_Implant-Based_Breast_Reconstruction"  # existing
J97 = "!!PSU::Resources::Janis::Part.VI::(097)_Dupuytrens_Disease"

M9 = "!!PSU::Resources::Michigan.Manuel::(009)_Fat_Grafting_and_Adipose_Derived_Stem_Cells"

BR = "!!PSU::Board.Recall::Fat.Grafting"
LM = "!!PSU::Landmark.Studies::Fat.Grafting"
NR = "!!PSU::Needs.Review::Fat.Grafting"

# ---------------------------------------------------------------- figures
FIG491 = ('Figure 49.1. A 39-year-old woman with radiation skin and soft tissue changes after '
          'implant-based reconstruction, treated with staged revision and 80 mL of fat grafting '
          'to each upper breast pole.<br>'
          '<img src="GrabbSmith9_ch49_fig49.1.png" style="width: 450px;">')
FIG1073 = ('Figure 107.3. Zones of adherence; liposuction in these areas has an increased risk for '
           'contour irregularities.<br>'
           '<img src="Janis_ch107_fig107.3.png" style="width: 450px;">')
FIG1075 = ('Figure 107.5. Coleman style I, II, and III cannulas and the blunt 17-gauge cannula used '
           'for structural fat placement.<br>'
           '<img src="Janis_ch107_fig107.5.png" style="width: 450px;">')

# ---------------------------------------------------------------- tables
TBL_491 = (
    '<b>Table 49.1. Broad restorative and regenerative indications for autologous fat grafting.</b><br>'
    '<table border="1" cellpadding="3" style="border-collapse:collapse;">'
    '<tr><th>Restorative</th><th>Regenerative</th></tr>'
    '<tr><td>Volume restoration to the face, breasts, hands, and other extremities</td>'
    '<td>Remodeling scar tissue, fibrosis, burns, and difficult wounds</td></tr>'
    '<tr><td>Correction of congenital deformities, eg, Treacher Collins syndrome</td>'
    '<td>Treatment of neuropathic pain</td></tr>'
    '<tr><td>In isolation or with antiaging suspension/lifting techniques, eg, "lift-and-fill" facelift</td>'
    '<td>Improvement of radiation-induced skin soft tissue injury</td></tr>'
    '<tr><td>Treatment of lipoatrophy, eg, HIV-AIDS</td>'
    '<td>Reduction of localized symptoms in autoimmune disease, eg, Raynaud phenomenon, scleroderma</td></tr>'
    '<tr><td>Correction of postliposuction deformities</td>'
    '<td>Cushioning or protection of sensitive or injury-prone structures</td></tr>'
    '</table>')

TBL_492 = (
    '<b>Table 49.2. Complications of fat grafting.</b><br>'
    '<table border="1" cellpadding="3" style="border-collapse:collapse;">'
    '<tr><th>Donor site</th><th>Recipient site</th></tr>'
    '<tr><td>Contour irregularity</td><td>Fat necrosis (firmness/fibrosis, oil cyst formation, calcification)</td></tr>'
    '<tr><td>Hematoma/ecchymosis</td><td>Contour irregularity</td></tr>'
    '<tr><td>Infection</td><td>Infection</td></tr>'
    '<tr><td>Damage to underlying structures</td><td>Hematoma/ecchymosis</td></tr>'
    '<tr><td></td><td>Prolonged swelling</td></tr>'
    '<tr><td></td><td>Intravascular injection, embolization</td></tr>'
    '</table>')

TBL_ZONES = (
    '<b>Zones of a fat graft parcel (Eto spherical graft replacement, first 3 months).</b><br>'
    '<table border="1" cellpadding="3" style="border-collapse:collapse;">'
    '<tr><th>Zone</th><th>Adipocytes</th><th>ASCs</th><th>Result</th></tr>'
    '<tr><td>Surviving (outer)</td><td>Survive</td><td>Survive</td><td>Direct contact with recipient tissue</td></tr>'
    '<tr><td>Regenerating (middle)</td><td>Die</td><td>Survive</td>'
    '<td>ASCs differentiate into mature adipocytes; fibrosis or oil cyst may form</td></tr>'
    '<tr><td>Necrotic (central)</td><td>Die</td><td>Die</td><td>Relative ischemia; no regeneration</td></tr>'
    '</table>')

TBL_GLUTEAL = (
    '<b>Table. Multi-Society Gluteal Fat Grafting Task Force safety advisory.</b><br>'
    '<table border="1" cellpadding="3" style="border-collapse:collapse;">'
    '<tr><td>1</td><td>Stay as far from the gluteal veins and sciatic nerve as possible (subcutaneous at all times)</td></tr>'
    '<tr><td>2</td><td>If the goal requires more fat than the subcutaneous layer holds, consider staging</td></tr>'
    '<tr><td>3</td><td>Concentrate on cannula tip position throughout every stroke, especially over the medial buttock</td></tr>'
    '<tr><td>4</td><td>Use access incisions allowing a superficial trajectory; avoid deep angulation; palpate externally</td></tr>'
    '<tr><td>5</td><td>Use instrumentation offering cannula control; avoid bendable cannulas and mobile Luer connections</td></tr>'
    '<tr><td>6</td><td>Inject only while the cannula is in motion to avoid high-pressure bolus injection</td></tr>'
    '<tr><td>7</td><td>Discuss the risk of death with every prospective gluteal fat grafting patient</td></tr>'
    '</table>')

TBL_ASC = (
    '<b>Table. Adipose-derived stem cell (ASC) surface marker profile.</b><br>'
    '<table border="1" cellpadding="3" style="border-collapse:collapse;">'
    '<tr><th>Positive</th><th>Negative</th></tr>'
    '<tr><td>CD44 (hyaluronate), CD90, integrin &beta;1 (CD29), endoglin (CD105), integrin &alpha;4 (CD49)</td>'
    '<td>CD45, CD34, cKit (CD117)</td></tr>'
    '</table>')

TBL_WETTING = (
    '<b>Table. Donor-site wetting solution techniques (infiltrate : aspirate ratio).</b><br>'
    '<table border="1" cellpadding="3" style="border-collapse:collapse;">'
    '<tr><th>Technique</th><th>Grabb Ch. 49</th><th>ASPS in-service</th></tr>'
    '<tr><td>Dry</td><td>No infiltration</td><td>0 mL, no infiltration</td></tr>'
    '<tr><td>Wet</td><td>1:1</td><td>200&ndash;300 mL per anatomic area</td></tr>'
    '<tr><td>Superwet</td><td>3:1</td><td>1:1</td></tr>'
    '<tr><td>Tumescent</td><td>No set ratio (Klein)</td><td>2:1 to 3:1</td></tr>'
    '</table>')

HEADER = ("#separator:tab\n#html:true\n#guid column:1\n#notetype column:2\n"
          "#deck column:3\n#tags column:15\n")


def guid():
    return base64.b64encode(secrets.token_bytes(8)).decode('ascii')[:10]


def row(text, extra="", mich="", grabb="", janis="", netter="", addl="", tags=()):
    """Emit one 15-column TSV row."""
    cols = [guid(), "!Plastic Surgery", "!Plastic Surgery", text, extra,
            "", "", mich, grabb, janis, netter, addl, "", "", " ".join(tags)]
    cleaned = []
    for c in cols:
        c = c.replace("\t", " ").replace("\n", " ")
        cleaned.append(c)
    assert len(cleaned) == 15
    return "\t".join(cleaned)


def emit(rows, path, header=False):
    mode = "w" if header else "a"
    with open(path, mode, encoding="utf-8") as f:
        if header:
            f.write(HEADER)
        for r in rows:
            f.write(r + "\n")
    print("wrote %d rows -> %s" % (len(rows), path))
