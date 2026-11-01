# -*- coding: utf-8 -*-
"""Shared assets for Grabb ch17 card generation: tags, figures, tables, row builder."""
import base64, secrets

# ---------------- TAGS ----------------
GR   = "!!PSU::Resources::Grabbs.Smith::Part.II::(017)_Benign_and_Malignant_Dermatologic_Conditions"
JA20 = "!!PSU::Resources::Janis::Part.II::(020)_Basal_Cell_Squamous_Cell_Carcinoma_and_Melanoma"
JA16 = "!!PSU::Resources::Janis::Part.II::(016)_The_Basics_of_Skin"
MI13 = "!!PSU::Resources::Michigan.Manuel::(013)_Malignant_Skin_and_Soft_Tissue_Lesions"
MI14 = "!!PSU::Resources::Michigan.Manuel::(014)_Benign_Skin_Lesions"
RV24 = "!!PSU::Resources::Review.of.PRS::Part.V::(024)_Benign_Skin_Conditions_and_Skin_Disorders"
RV25 = "!!PSU::Resources::Review.of.PRS::Part.V::(025)_Malignant_Skin_Conditions"
PE7  = "!!PSU::Resources::PRS.Essentials::(007)_Skin_and_Subcutaneous_Lesions"

def BR(topic):  return "!!PSU::Board.Recall::" + topic
def LM(topic):  return "!!PSU::Landmark.Studies::" + topic
def NR(topic):  return "!!PSU::Needs.Review::" + topic

# ---------------- FIGURES (Grabb, col 9) ----------------
FIG171 = ('Figure 17.1. Development of the skin at the fifth week, seventh week, and fourth month '
          'of fetal life and at birth.<br><img src="GrabbSmith9_ch17_fig17.1.png" style="width: 500px;">')
FIG172 = ('Figure 17.2. Glabrous versus nonglabrous (hair-bearing) skin layers.'
          '<br><img src="GrabbSmith9_ch17_fig17.2.png" style="width: 500px;">')
FIG173 = ('Figure 17.3. Seborrheic keratosis.'
          '<br><img src="GrabbSmith9_ch17_fig17.3.png" style="width: 450px;">')
FIG174 = ('Figure 17.4. Keratoacanthoma.'
          '<br><img src="GrabbSmith9_ch17_fig17.4.png" style="width: 450px;">')
FIG175 = ('Figure 17.5. Dermatofibrosarcoma protuberans on the abdomen.'
          '<br><img src="GrabbSmith9_ch17_fig17.5.png" style="width: 450px;">')

# ---------------- TABLES ----------------
_TS = '<table border="1" cellpadding="3" style="border-collapse:collapse;">'

# Grabb Table 17.1 — horizontal margins, wide excision of nonmelanocytic tumors
T171 = ('<b>Table 17.1. Recommended horizontal margins of wide excision of nonmelanocytic tumors of the '
        'skin and soft tissue.</b><br>' + _TS +
        '<tr><th>Tumor</th><th>Horizontal margin</th></tr>'
        '<tr><td>Basal cell carcinoma</td><td>Low risk: 4 mm; High risk: 5-10 mm</td></tr>'
        '<tr><td>Squamous cell carcinoma</td><td>Low risk: 4-6 mm; High risk: 10 mm</td></tr>'
        '<tr><td>Merkel cell carcinoma</td><td>10-20 mm</td></tr>'
        '<tr><td>Sarcoma</td><td>Low risk: 10 mm; High risk: 20 mm</td></tr></table>')

# Grabb Table 17.1 — vertical margin (deep barrier layer)
T171V = ('<b>Table 17.1. Vertical margin for wide excision of nonmelanocytic tumors.</b><br>' + _TS +
         '<tr><th>Tumor extends to</th><th>Excise with</th></tr>'
         '<tr><td>Limited to the dermis</td><td>Fat layer</td></tr>'
         '<tr><td>Into the fat layer</td><td>Deep fascia</td></tr>'
         '<tr><td>Into the deep fascia</td><td>Skeletal muscle</td></tr>'
         '<tr><td>Into skeletal muscle</td><td>Membranes of deeper structures such as cartilage or bone</td></tr>'
         '<tr><td>Into membranes of deeper structures</td><td>Deeper structures such as cartilage or bone</td></tr>'
         '</table>')

# Grabb Table 17.2 — indications for Mohs excision in primary lesions
T172 = ('<b>Table 17.2. Indications for Mohs excision in primary lesions.</b><br>' + _TS +
        '<tr><th>Indication</th><th>Detail</th></tr>'
        '<tr><td>High treatment-failure areas</td><td>Periorbital, periauricular, nose, paranasal</td></tr>'
        '<tr><td>Poorly delineated borders</td><td>Or tumor arising from scar tissue</td></tr>'
        '<tr><td>Aggressive squamous cell carcinoma</td><td>Breslow depth &gt;2 mm, poorly differentiated or '
        'undifferentiated, spindle cell, acantholytic, sclerosing, small cell, clear cell, '
        'lymphoepithelioma-like, sarcomatoid</td></tr>'
        '<tr><td>Aggressive basal cell carcinoma</td><td>Morpheaform (sclerosing), micronodular, '
        'basosquamous (metatypical), infiltrating</td></tr>'
        '<tr><td>Critical structures</td><td>Eyelid, or where maximal preservation of uninvolved tissue is desired</td></tr>'
        '<tr><td>Perineural invasion</td><td>&nbsp;</td></tr>'
        '<tr><td>Other tumor types</td><td>Dermatofibrosarcoma protuberans, microcystic adnexal carcinoma</td></tr>'
        '</table>')

# Janis Table 20.1 — Fitzpatrick
JT201 = ('<b>Table 20.1. Fitzpatrick skin type classification.</b><br>' + _TS +
         '<tr><th>Type</th><th>Characteristics</th><th>Sun exposure history</th></tr>'
         '<tr><td>I</td><td>Pale white, freckles, blue eyes, blond or red hair</td><td>Always burns, never tans</td></tr>'
         '<tr><td>II</td><td>Fair white, blue/green/hazel eyes, blond or red hair</td><td>Usually burns, minimally tans</td></tr>'
         '<tr><td>III</td><td>Cream white, any hair or eye color</td><td>Sometimes burns, tans uniformly</td></tr>'
         '<tr><td>IV</td><td>Moderate brown (Mediterranean)</td><td>Rarely burns, always tans well</td></tr>'
         '<tr><td>V</td><td>Dark brown (Middle Eastern)</td><td>Rarely burns, tans easily</td></tr>'
         '<tr><td>VI</td><td>Dark brown to black</td><td>Never burns, tans easily</td></tr></table>')

# Janis Table 20.2 — recurrence risk factors BCC/SCC
JT202 = ('<b>Table 20.2. Risk factors for recurrence of basal cell and squamous cell carcinoma.</b><br>' + _TS +
         '<tr><th>Factor</th><th>Low risk</th><th>High risk</th></tr>'
         '<tr><td>Size, trunk/extremity</td><td>&lt;20 mm</td><td>&ge;20 mm</td></tr>'
         '<tr><td>Size, cheek/forehead/scalp/neck</td><td>&ge;10 mm</td><td>&gt;10 mm</td></tr>'
         '<tr><td>Size, central face/genitalia/hands/feet</td><td>&lt;6 mm</td><td>&gt;6 mm</td></tr>'
         '<tr><td>Borders</td><td>Well defined</td><td>Poorly defined</td></tr>'
         '<tr><td>Primary vs. recurrent</td><td>Primary</td><td>Recurrent</td></tr>'
         '<tr><td>Immunosuppression</td><td>&ndash;</td><td>+</td></tr>'
         '<tr><td>Prior radiotherapy</td><td>&ndash;</td><td>+</td></tr>'
         '<tr><td>Pathology</td><td>Nodular, superficial, keratotic, infundibulocystic</td>'
         '<td>Morpheaform, sclerosing, micronodular, mixed infiltrative, adenoid, desmoplastic</td></tr>'
         '<tr><td>Perineural involvement</td><td>&ndash;</td><td>+</td></tr>'
         '<tr><td>Depth (SCC)</td><td>&lt;2 mm, Clark I-III</td><td>&gt;2 mm, Clark IV and V</td></tr>'
         '<tr><td>Differentiation (SCC)</td><td>Well differentiated</td><td>Poorly differentiated</td></tr>'
         '</table>')

# Janis Table 20.3 — AJCC melanoma T classification (2010)
JT203 = ('<b>Table 20.3. American Joint Committee on Cancer melanoma T classification, 2010.</b><br>' + _TS +
         '<tr><th>T</th><th>Depth of invasion</th></tr>'
         '<tr><td>Tis</td><td>Melanoma in situ</td></tr>'
         '<tr><td>T1</td><td>&lt;1.0 mm</td></tr>'
         '<tr><td>T2</td><td>1.01-2.0 mm</td></tr>'
         '<tr><td>T3</td><td>2.01-4.0 mm</td></tr>'
         '<tr><td>T4</td><td>&gt;4.0 mm</td></tr></table>'
         '<br>a: without ulceration; b: with ulceration.')

# Michigan Table 13-3 — Clark level and Breslow depth 5-year survival
MT133C = ('<b>Table 13-3. Clark level and 5-year survival.</b><br>' + _TS +
          '<tr><th>Clark level</th><th>Skin layer</th><th>5-year survival</th></tr>'
          '<tr><td>I</td><td>In situ</td><td>100%</td></tr>'
          '<tr><td>II</td><td>Papillary dermis</td><td>88%</td></tr>'
          '<tr><td>III</td><td>Papillary-reticular dermis</td><td>66%</td></tr>'
          '<tr><td>IV</td><td>Reticular dermis</td><td>55%</td></tr>'
          '<tr><td>V</td><td>Subcutaneous</td><td>22%</td></tr></table>')

MT133B = ('<b>Table 13-3. Breslow depth and 5-year survival.</b><br>' + _TS +
          '<tr><th>Breslow depth</th><th>5-year survival</th></tr>'
          '<tr><td>&lt;0.76 mm</td><td>89%</td></tr>'
          '<tr><td>0.76-1.49 mm</td><td>75%</td></tr>'
          '<tr><td>1.5-2.49 mm</td><td>58%</td></tr>'
          '<tr><td>2.5-3.99 mm</td><td>46%</td></tr>'
          '<tr><td>&gt;3.99 mm</td><td>25%</td></tr></table>')

# Michigan Table 13-5 — melanoma excision margins
MT135 = ('<b>Table 13-5. Recommended surgical margins for melanoma excision.</b><br>' + _TS +
         '<tr><th>Melanoma thickness</th><th>Margin</th></tr>'
         '<tr><td>In situ</td><td>0.5 cm</td></tr>'
         '<tr><td>&lt;1 mm</td><td>1 cm</td></tr>'
         '<tr><td>1-4 mm</td><td>2 cm</td></tr>'
         '<tr><td>&gt;4 mm</td><td>2-3 cm (controversial)</td></tr></table>')

# Grabb melanoma margins (chapter prose, rendered as a table)
GT_MEL = ('<b>Table. Grabb wide local excision margins for melanoma.</b><br>' + _TS +
          '<tr><th>Tumor</th><th>Margin</th></tr>'
          '<tr><td>Melanoma in situ</td><td>0.5 cm</td></tr>'
          '<tr><td>Up to 2 mm</td><td>1-2 cm</td></tr>'
          '<tr><td>Thicker than 2 mm</td><td>2 cm</td></tr></table>')

# ---------------- ROW BUILDER ----------------
_used = set()
def guid():
    while True:
        g = base64.b64encode(secrets.token_bytes(8)).decode('ascii')[:10]
        if g not in _used:
            _used.add(g); return g

ROWS = []
def card(text, extra="", mich="", grabb="", janis="", netter="", addl="", tags=()):
    """Append one 15-column row. Cols: guid, notetype, deck, Text, Extra, Lecture,
    Missed, Michigan, Grabb, Janis, Netter, Additional, OneByOne, ankihub_id, Tags."""
    for f in (text, extra, mich, grabb, janis, netter, addl):
        assert "\t" not in f and "\n" not in f, "field contains tab/newline"
    ROWS.append([guid(), "!Plastic Surgery", "!Plastic Surgery", text, extra, "", "",
                 mich, grabb, janis, netter, addl, "", "", " ".join(tags)])

HEADER = ("#separator:tab\n#html:true\n#guid column:1\n#notetype column:2\n"
          "#deck column:3\n#tags column:15\n")

def write(path):
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(HEADER)
        for r in ROWS:
            assert len(r) == 15
            fh.write("\t".join(r) + "\n")
    return len(ROWS)
