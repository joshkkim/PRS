# ======================= FIGURE RERUN (U.9), 2026-10-31, pass 2 =======================
# Flaps ch11 and ch17, Review of PRS ch12, PRS Essentials ch13, Operative Techniques P5-01 to P5-06 and P5-32 to P5-35. exec'd from ch108_r1.py before figrun.apply.
from ch108_tables import R12_1, R12_2, P13_1
TR12 = upd.tag("review", 12); TP13 = upd.tag("prs", 13)
_OTOC = _json.load(open(os.path.join(upd.CP, "operative_technique_toc.json")))
def _otag(code):
    num = "(%s)_" % code.split("-")[1].zfill(3); part = "Part.%s::" % code.split("-")[0][1:].zfill(2)
    for (t,) in upd.ro().execute("select tags from notes where tags like ?", ("%Operative.Technique%" + part + num + "%",)):
        for x in t.split():
            if "Operative.Technique" in x and part + num in x: return x
    return "!!PSU::Resources::Operative.Technique::Volume.II::Part.%s::(%s)_%s" % (code.split("-")[0][1:].zfill(2), code.split("-")[1].zfill(3), upd.title_us(_OTOC[code]["title"]))
def _o(key, code, n, cap, w=450):
    lab = f"Tech Fig {n[1:]}" if n.startswith("T") else f"Figure {n}"
    _k(key, "a", f"Operative Techniques {lab}. {cap}", f"OpTech_ch{code}_fig{n}.png", w, [_otag(code)])
SOURCES += ["Figure rerun pass 2: Flaps ch11 Figures 11.1 to 11.10 and ch17 Figures 17.1 to 17.14; Review of PRS ch12 Figures and Tables 12.1 to 12.3; PRS Essentials ch13 Figures 1, 2 and Table 1; Operative Techniques P5-01 to P5-06 and P5-32 to P5-35"]

# ---- Flaps ch11 (Netter reprints) and ch17 (page crops, sheets k108_fl11, k108_fl17b)
for _n, _cap, _w in [("11.1", "Axilla (dissection): anterior view.", 500), ("11.2", "Anterior thoracic wall.", 500), ("11.3", "Arteries of anterior abdominal wall.", 500),
        ("11.4", "Muscles: back and scapula region.", 500), ("11.5", "Axilla: branches of the axillary artery.", 450), ("11.7", "Nerves of back.", 500),
        ("11.8", "Veins of anterior abdominal wall.", 500), ("11.9", "Nerves of anterior abdominal wall.", 500), ("11.10", "Nerves of posterior abdominal wall.", 500)]:
    _k("F" + _n, "a", f"Flaps Figure {_n}. {_cap}", f"Flaps_ch011_fig{_n}.png", _w)
for _n, _cap, _w in [
    ("17.1", "Pectoralis major advancement and island flap. (A) Pectoralis major vascular supply showing pectoral branch of thoracoacromial artery and internal mammary perforators (left). Elevation of medial pectoralis major muscle for advancement (right). (B) Medial advancement of bilateral pectoralis major muscles.", 500),
    ("17.3", "Anterolateral chest defects covered by vertical rectus abdominis myocutaneous flap. The rectus abdominis muscle and overlying skin is rotated into the chest defect based on the superior epigastric vessels. The inferior epigastric vessels are divided inferiorly.", 400),
    ("17.4", "Omentum flap. The omentum flap based on the right gastroepiploic vessels. The short gastric vessels are divided along the inferior stomach. Modification to increase reach of the flap is shown with division of the internal arcades.", 400),
    ("17.5", "Anterior chest defects covered by latissimus dorsi and serratus anterior. Latissimus dorsi dissected free from origin and rotated to anterior chest based on the thoracodorsal vessels. Serratus anterior may be harvested with the latissimus dorsi based off the serratus branch off the thoracodorsal vessels.", 400),
    ("17.6", "External oblique flap. Elevation of external oblique (left). Closure of donor site in V-Y fashion to allow further advancement (right).", 400),
    ("17.8", "Intrathoracic pectoralis major and serratus anterior. The flap of choice is elevated on its pedicle and adjacent ribs are removed to allow intrathoracic placement.", 400),
    ("17.9", "Trapezius back coverage. (A) Trapezius turnover flap based on the posterior intercostal vessels. (B) Dorsal scapular artery perforator flap with skin paddle.", 500),
    ("17.10", "Latissimus dorsi back coverage. (A) Rotation/advancement flap. The muscle is detached from the origins on the vertebrae and advanced into the defect based on the thoracodorsal vessels. (B) Turnover flap. The muscle is disinserted from the humerus and the thoracodorsal vessels and nerve are divided.", 500),
    ("17.11", "(A) Resected recurrent chest wall osteosarcoma specimen. (B) Resultant chest wall defect showing exposed lung, diaphragm, and liver. (C) Reconstructed chest wall and diaphragm with biologic mesh. (D) Reconstructed chest and abdominal wall with biologic mesh, omentum flap in upper right corner.", 450),
    ("17.12", "(A) Preoperative sternal wound from metastatic adenocarcinoma. (B) Resected oncologic specimen. (C) Chest wall defect remaining after oncologic resection and laparotomy incision for harvest of omentum flap. (D) Omentum available for harvest. (E) Inset of omentum flap in sternal defect.", 450),
    ("17.13", "(A) Resected chondrosarcoma specimen and chest wall defect with exposed lung. Resection included four ribs, including a portion of the diaphragm. (B) Chest wall reconstruction with Gore-Tex mesh. (C) Markings for vertical rectus abdominis myocutaneous (VRAM) flap.", 400)]:
    _k("F" + _n, "a", f"Flaps Figure {_n}. {_cap}", f"Flaps_ch017_fig{_n}.png", _w)

# ---- Review of PRS ch12 (page crops, sheet k108_rv) and tables
for _n, _cap, _w in [
    ("12.1", "Anterior chest wall showing the sternum. Note where the costal cartilages articulate with the sternum. In the intercostal space lie different structures: several kinds of intercostal muscles, intercostal arteries, and associated veins, lymphatics, and nerves.", 450),
    ("12.2", "Omentum anatomy.", 500), ("12.3", "Anatomy of the anterior abdominal wall.", 500), ("12.4", "Anatomy of the lateral trunk.", 450),
    ("12.7", "Cross-sectional illustration showing external oblique muscle release.", 350),
    ("12.8", "The pivot points of the vascular leash of all of the various musculocutaneous, fasciocutaneous, and perforator flaps in the region are all located within a circle, with a radius of 10 cm centered over the perineum.", 450),
    ("12.12", "Cross-section of lumbar spine area. Skin flaps are elevated to expose the thoracolumbar fascia and reach the region of the lateral pedicle entering the erector spinae muscles. The thoracolumbar fascia is incised to allow a medial movement of the muscles.", 450),
    ("12.13", "The muscles are approximated in the midline. The erector spinae muscles unfurl, changing shape from circular to elliptical.", 450),
    ("12.14", "Fasciocutaneous flaps in meningomyelocele repair. (A) Bilateral crescentic V-Y advancement. (B) Classic bilateral V-Y advancement. (C) Modified bipedicle V-Y advancement. (D) Superior and inferior rotational transposition. (E) Unequal Z plasty. (F) Z advancement. (G) Bilobed transposition.", 450),
    ("12.15", "Muscle and musculocutaneous flaps in meningomyelocele repair. (A) Distally based latissimus musculocutaneous advancement. (B) Bilateral latissimus V-Y musculocutaneous advancement. (C) Paraspinous muscle advancement or turnover.", 450),
    ("12.16", "The National Pressure Ulcer Advisory Panel staging system. (A,E) Stage I: intact skin with non-blanchable redness of a localized area, usually over a bony prominence. (B,F) Stage II: partial-thickness loss of dermis.", 450)]:
    _k("R" + _n, "a", f"Review of PRS Figure {_n}. {_cap}", f"ReviewPRS_ch012_fig{_n}.png", _w, [TR12])
_t("RT1", "a", R12_1, "Review of PRS Table 12.1.", [TR12]); _t("RT2", "a", R12_2, "Review of PRS Table 12.2.", [TR12])
# ---- PRS Essentials ch13
_k("P1", "a", "PRS Essentials Figure 1. Abdominal wall anatomy.", "PRSEssentials_ch013_fig1.png", 400, [TP13])
_k("P2", "a", "PRS Essentials Figure 2. Common pedicled flaps for chest wall reconstruction.", "PRSEssentials_ch013_fig2.png", 500, [TP13])
_t("PT1", "a", P13_1, "PRS Essentials Table 1.", [TP13])

# ---- Operative Techniques (autobox page crops, sheets k108_p2c, k108_p2d, k108_ot; P5-01 Fig 1 and P5-35 Tech Fig 1 stacked across two pages)
_o("O011", "P5-01", "1", "A. Muscular anatomy of anterior chest and shoulder. B. Origin and insertions of the pectoralis major. C. Vascular anatomy of blood supply to pectoralis major.", 450)
_o("O013", "P5-01", "3", "Markings for thoracoacromial pedicle.", 400)
_o("O01T1", "P5-01", "T1", "Rotation-advancement flap harvest. Release of medial, inferior, and lateral insertion of muscle while preserving thoracoacromial pedicle attachment.", 450)
_o("O01T2", "P5-01", "T2", "Turnover flap. Thoracoacromial pedicle is ligated to allow for turnover of the lateral portion of the muscle medially. Medial blood supply from internal mammary vessels is preserved.", 450)
_o("O01T3", "P5-01", "T3", "Bilateral advancement of pectoralis major. A. Design of flap. B. Large sternal wound before debridement. C. Pectoralis major muscle dissected off the chest wall.", 400)
_o("O021", "P5-02", "1", "A. The sternum represents an anterior anchor point for the pectoral girdle, attaching via the sternoclavicular joint bilaterally. The superior thoracic aperture houses the trachea, esophagus, and thoracic duct, as well as a variety of nerves and vessels.", 450)
_o("O022", "P5-02", "2", "A. Axial CT demonstrating fluid collection resulting in the separation of the sternum into two distinct halves. B. 99mTc-leukocyte scan taken at 4 hours (left) and 20 hours (right) after leukocyte radiolabeling.", 450)
_o("O03T1", "P5-03", "T1", "A. Large right chest wall chondrosarcoma to be resected, just inferior and medial to right nipple, measuring more than 5 cm. B. A contralateral vertical rectus abdominis musculocutaneous flap is designed based on the above defect.", 400)
_o("O041", "P5-04", "1", "A. Anatomy of the greater omentum within the abdominal cavity. B. Vascular anatomy of the omental flap.", 400)
_o("O042", "P5-04", "2", "Potential reach of the pedicled omental flap.", 400)
_o("O04T1", "P5-04", "T1", "A. Open approach to omental flap harvest. B. Harvest of omental flap and extension technique.", 450)
_o("O04T3", "P5-04", "T3", "Pedicled omental flap harvest. Thoracic reconstruction for major resection involving all layers of the right thoracic cage. Resection included pleural cavity breach indicating ADM use for structural support. A pedicled omental flap was harvested based on the right gastroepiploic artery.", 450)
_o("O04T4", "P5-04", "T4", "A. Pedicled omental flap inset. The omental flap covered the entire ADM. B. Skin grafting of the omental flap for complete cover.", 450)
_o("O051", "P5-05", "1", "Latissimus dorsi muscle.", 400)
_o("O052", "P5-05", "2", "Preoperative markings.", 350)
_o("O05T1", "P5-05", "T1", "Chimeric thoracodorsal artery perforator (TAP) flap based on the thoracodorsal system. LD, latissimus dorsi muscle.", 400)
_o("O061", "P5-06", "1", "Skeletal anatomy of the chest wall.", 450)
_o("O062", "P5-06", "2", "Musculature and neurovascular anatomy of the chest wall.", 500)
_o("O063", "P5-06", "3", "Vascular branching patterns of serratus perforators from thoracodorsal artery.", 400)
_o("O064", "P5-06", "4", "Thorax anatomic cross section.", 450)
_o("O06T1", "P5-06", "T1", "Preoperative markings.", 300)
_o("O06T2", "P5-06", "T2", "A. Incision and initial dissection. B. Postdissection wound.", 400)
_o("O06T3", "P5-06", "T3", "A. Retraction of latissimus and exposure of serratus. B. Serratus flap elevation. C. Optional rib harvesting step. D. Elevated serratus.", 400)
_o("O06T4", "P5-06", "T4", "Intrathoracic flap insetting and subsequent coverage with acellular dermal matrix (*) for defect reconstruction.", 400)
_o("O321", "P5-32", "1", "Innervation of the abdominal wall.", 450)
_o("O322", "P5-32", "2", "CT Scan of a patient with a flank hernia.", 350)
_o("O324", "P5-32", "4", "Preoperative markings.", 300)
_o("O32T1", "P5-32", "T1", "A,B. Incision and exposure of the hernia sac.", 400)
_o("O32T2", "P5-32", "T2", "Mesh placement illustration. A. Mesh is placed deep to the external oblique if the deep muscle layers are brought together easily. B. Mesh is placed intraperitoneally if there is tension on the closure.", 450)
_o("O32T3", "P5-32", "T3", "Mesh placement illustration—here, the internal oblique and the transversus abdominis are closed and the mesh is being placed deep to the external oblique.", 400)
_o("O32T4", "P5-32", "T4", "A. Diagram of mesh placement. B. Narrow mesh sutured into position.", 450)
_o("O32T5", "P5-32", "T5", "A. Diagram of closure of external oblique over mesh. Closure of muscular layer after mesh placement, creating three load-bearing suture lines. B. Patient with closed external oblique over mesh.", 450)
_o("O33T1", "P5-33", "T1", "A. Cross-sectional anatomy of superficial aspect of dissection for creation of erector spinae muscle flaps. B. Superficial dissection.", 400)
_o("O341", "P5-34", "1", "Regional anatomy of the back.", 450)
_o("O34T1", "P5-34", "T1", "Trapezius myocutaneous flap based on the dorsal scapular artery. SCA, superficial cervical artery; SAN, spinal accessory artery; DSN, dorsal scapular nerve.", 450)
_o("O34T2", "P5-34", "T2", "A. Elevated trapezius myocutaneous flap based on the superficial cervical artery. SCA, superficial cervical artery; SAN, spinal accessory artery; DSN, dorsal scapular nerve.", 350)
_o("O351", "P5-35", "1", "Anatomic landmarks of piriformis, superior gluteal artery, and superior cluneal nerve.", 450)
_o("O35T1", "P5-35", "T1", "A. Surface landmarks for identification of superior gluteal artery entrance into the upper buttock soft tissues.", 350)

def _add(guid, *keys):
    A[guid] = list(A.get(guid, [])) + [k for k in keys if k not in A.get(guid, [])]
# chest wall anatomy
_add("Ux0u6Pv0kO", "R12.1", "O061", "O021", "F11.2"); _add("MPXzbHyJfl", "R12.1", "O064", "F11.2"); _add("FOLNY2hXdy", "O064", "R12.1", "O062", "F11.2")
# skeletal reconstruction
for _g in ["AAIqbQL+9q", "Pm3I7Q6ViB", "3s2GBZS/Jm", "soFRR+Uwld", "T1fnVKV+SE"]: _add(_g, "PT1")
_add("AAIqbQL+9q", "F17.13", "F17.11"); _add("cHN+asfkND", "F17.11", "F17.13", "O04T3"); _add("uWF9y8OVns", "F17.13"); _add("UMVe+XV1oD", "F17.11", "O04T3", "O06T4")
# flaps for the chest
_add("o4tvfP/Mjh", "O011", "F17.1", "P2", "RT1", "F17.8", "F11.5", "F11.2"); _add("0PXGet2vni", "O011", "F17.1", "O01T2", "O01T1", "O013", "F11.5")
_add("56T/oIlWj1", "F17.1", "O01T3", "O01T1"); _add("nZJDq9lNjz", "O01T3"); _add("/A2DvMWFrB", "F17.3", "O01T2", "O03T1", "F11.3"); _add("lIn2nzItos", "F17.3", "O03T1", "P2", "RT1", "F11.3")
_add("XvPgJNFu5C", "O063", "F17.5", "F17.8", "O06T3", "O06T1", "O06T2", "O06T4", "O062", "P2", "RT1", "F11.5", "F11.1")
_add("CatsLktxga", "F17.6", "RT1"); _add("l2pWLw+lX9", "O041", "R12.2", "F17.4", "O04T1", "P2", "F17.12"); _add("zePx/ulVgN", "F17.4", "O042", "O04T1", "O04T4", "F17.12", "F17.11", "R12.2")
_add("J90gpnwPCl", "O051", "F17.5", "O052", "P2", "RT1", "F17.10", "F11.5", "F11.1")
# sternal wounds
for _g in ["gqfLmhC4pi", "ZZ61XAlil8", "GoGavp0Qz+"]: _add(_g, "RT2")
_add("ZZ61XAlil8", "O022"); _add("GoGavp0Qz+", "O022"); _add("PNWyTttVGn", "O022", "RT2"); _add("DE5HHvZIFw", "RT2"); _add("pMdHIvZq3j", "O021")
# posterior trunk
_add("nAVad4cdgr", "O341", "F11.4", "O051", "RT1"); _add("T3s5jodcoM", "O34T2", "O34T1", "F17.9", "O341", "F11.4", "F11.7", "RT1"); _add("jD37w1rtsK", "O341", "F17.9", "O34T1", "F11.7", "RT1")
_add("H/uOIY+0g0", "O34T1", "F17.9"); _add("XnaKBaT0Kf", "O33T1", "R12.13", "R12.12"); _add("fnBgYn7hEY", "R12.12", "O33T1", "R12.13"); _add("D3xoNwoint", "O33T1", "R12.13")
_add("EU118?Z4:)", "R12.12"); _add("9uYdiODXT/", "F17.10"); _add("R3/iu0KFCo", "O042", "R12.2"); _add("zDSYU18NId", "O351", "O35T1"); _add("ToLTYSHSCf", "O351", "O35T1")
_add("igzCY2ttbJ", "R12.14", "R12.15"); _add("NnLNL0/r3d", "R12.15", "R12.14"); _add("kt3Y4rKOb5", "R12.14")
# notes of other chapters: axilla, abdominal wall, flank hernia, perineum, pressure injury staging
_add("SEwKgHbx7T", "F11.1", "F11.4"); _add("RAJiC8mPxz", "O05T1"); _add("d6?n<yX*9t", "O011")
_add("NL`jg{knT6", "O01T1", "F17.1"); _add("QfI,;[5f:K", "O013")
_add("PF7O(R!d1j", "F11.3"); _add("srR7zfNBiO", "F11.3"); _add("kTD1rRtU/Y", "F11.3")
_add("rPQn8BAd~-", "F11.8"); _add("sq666ulzTd", "F11.8")
_add("Famyuolk7P", "F11.9", "O321"); _add("Rm4WfS22b/", "O321", "F11.9", "F11.10"); _add("HlT6gf1uV7", "F11.10", "F11.9"); _add("qc5AYbWvva", "F11.10", "F11.9"); _add("L$;w[g?}#6", "F11.9")
_add("OxWf+0qlem", "R12.3", "P1", "R12.4"); _add("+vED8iu4gJ", "R12.3"); _add("r2yYQuKNGO", "R12.3"); _add("+wHwTmLzgg", "R12.7", "R12.4"); _add("kAmU2LPefp", "R12.7", "P1")
_add("Wcm+vG/iBT", "R12.4", "F11.4")
_add("95QaL+NCnm", "O322", "O32T2", "O32T3", "O32T4", "O32T5", "O32T1", "O324")
_add("Mibk+iMMFX", "R12.8"); _add("s6GlLa}?z6", "R12.8")
for _g in ["flmTQ;G3xE", "q[{[ubaim{", "Gx7qcyM&$b", "m*2?=|b]z}", "G9FzL|^q-;", "w/q;[.{mEx"]: _add(_g, "R12.16")

FIGSCOPE = FIGSCOPE + ["flaps 11", "flaps 17", "review_prs 12", "prs_essentials 13", "optech P5-01", "optech P5-02", "optech P5-03", "optech P5-04", "optech P5-05", "optech P5-06",
                       "optech P5-32", "optech P5-33", "optech P5-34", "optech P5-35"]
FIGSKIP.update({
 "flaps2:11:11.6": "Netter plate of the veins of the posterior abdominal wall (IVC, renal, lumbar and iliac veins); no card in the collection covers posterior abdominal wall venous anatomy (a card gap, not placed)",
 "flaps2:17:17.7": "lateral and anterior intercostal artery perforator flaps; no card in the collection covers intercostal artery perforator flaps (a card gap, not placed)",
 "flaps2:17:17.14": "case photographs of a raised lateral intercostal artery perforator flap for a lower pole breast defect; no card covers intercostal artery perforator flaps (a card gap, not placed)",
 "review_prs:12:12.9": "schematic of the vaginal vault (anterior and posterior walls); no card in the collection covers vaginal reconstruction (a card gap, not placed)",
 "review_prs:12:12.10": "classification of acquired vaginal defects (type I partial, type II circumferential); no card covers vaginal reconstruction (a card gap, not placed)",
 "review_prs:12:12.11": "algorithm for vaginal reconstruction by defect type; no card covers vaginal reconstruction (a card gap, not placed)",
 "optech3:P5-01:2": "operating-table positioning, supine with the arm adducted and tucked; set-up, no finding, sign or step",
 "optech3:P5-04:T2": "laparoscopic port positions for omental harvest (10 mm and 5 mm ports); set-up, no finding, sign or step",
 "optech3:P5-04:3": "postoperative anterior, lateral and posterior views after omental flap thoracic reconstruction; a result, no finding, sign or step",
 "optech3:P5-05:3": "case photographs before and 6 months after latissimus flap reconstruction of an irradiated chest wall; a result, no finding, sign or step",
 "optech3:P5-32:3": "lateral decubitus positioning on the operating table; set-up, no finding, sign or step",
 "optech3:P5-32:T6": "photograph of the operating table flexed to facilitate closure; set-up, no finding, sign or step",
})
TBLSKIP.update({"review_prs:12:tbl12.3": "flap options for vaginal reconstruction by defect type; no card in the collection covers vaginal reconstruction (a card gap, not placed)"})
NOTES += [
 "Pass 2 (2026-10-31): Flaps 11 and 17, Review of PRS 12, PRS Essentials 13, Operative Techniques P5-01 to P5-06 and P5-32 to P5-35.",
 "Review of PRS ch12 is a combined chapter (chest, abdominal wall, perineum, vagina, posterior trunk, pressure sores); kept whole in this scope as figures/chapter_scopes.json proposes. Its abdominal wall, perineal and pressure-staging figures are placed on the abdominal wall, perineal and pressure-injury notes; the vaginal figures and table are omitted as a card gap.",
 "Operative Techniques P5-32 (flank and lumbar hernia repair) is placed on the flank hernia note 95QaL+NCnm of the abdominal wall chapter.",
 "Operative Techniques Figure P5-01 Fig 1 and Tech Fig P5-35 Tech Fig 1 run over two PDF pages and were stacked from both. Their cross-tags reuse the collection's spelling where one exists (Volume.II::Part.05 for P5-01 and P5-33); the others are coined as Volume.II::Part.05, the volume the existing trunk-chapter tags use.",
 "PRS Essentials Table 1 is a raster image in the PDF; typed from the page image and checked by eye. Its reference superscripts are kept.",
 "Review of PRS Table 12.2 (Pairolero) matches the Pairolero type 1 to 3 cards gqfLmhC4pi, ZZ61XAlil8, GoGavp0Qz+; placed on them.",
 "Card gaps logged for a future update run: vaginal reconstruction (Review of PRS 12.9 to 12.11, Table 12.3), posterior abdominal wall venous anatomy.",
]
