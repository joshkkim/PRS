
# =====================================================================================================
# 2026-10-20 update run under Card Instructions v15 (figure and table mandates), pass 1.
# FIGSCOPE/TBLSCOPE this pass: Grabb 11, Janis 12 and 13, Michigan 10. Selected Neligan V1-10, Neligan V6-4 and
# Operative Techniques figures are placed where they are the only textbook figure for a note; their chapters are
# accounted for in a later pass.
# =====================================================================================================
import re, json as _json, sqlite3 as _sq, figrun
SOURCES += ["Grabb ch11 (re-read in full; Tables 11.2 to 11.4 typed from the page images p332-334)", "Janis ch12 and ch13 (read in full; Tables 12.2 to 12.5, 13.1, 13.2 typed from page images)",
            "Michigan ch10 (re-read in full; Tables 10-2 to 10-4 typed from the page image p96-97)", "Review of PRS ch1 (read in full)",
            "Neligan V1 ch10, V2 ch4, V2 ch5, V2 ch6, V6 ch4 (read in full)", "Green's ch1 (read through the brachial plexus blocks)",
            "ISE Local anesthetic deck (isegap: 35 used, 88 open; the anesthesia items handled, perioperative-medicine items left for Grabb ch13)", "Hoppe in-service review: Anesthesia"]
J13 = " [Janis Ch. 13]"; RV = " [Review of PRS Ch. 1]"; NL1 = " [Neligan V1 Ch. 10]"; NL24 = " [Neligan V2 Ch. 4]"; NL25 = " [Neligan V2 Ch. 5]"; NL6 = " [Neligan V6 Ch. 4]"; GR1 = " [Green's Ch. 1]"
TJ12 = upd.tag("janis", 12); TJ13 = upd.tag("janis", 13); TM10 = upd.tag("michigan", 10); TRV1 = upd.tag("review", 1); TGR1 = upd.tag("greens", 1)
_OTV = "!!PSU::Resources::Operative.Technique::"
OT626 = _OTV + "Volume.III::Part.06::(026)_Carpal_Tunnel_Release"; OT259 = _OTV + "Volume.I::Part.02::(059)_Closed_Nasal_Fracture_Correction"
NR = "!!PSU::Needs.Review::Anesthesia"; GENT = "!!PSU::Generated.Figure::Anesthesia"

# ---- the Oct 4 cards are rebuilt from the user's current copy of each note, so this rebuild changes only what this plan changes
_gmo = _json.load(open(os.path.expanduser("~/mnt/Anki/_ClaudeProject/chapters/plans/ch011_guids.json")))
_bc = _sq.connect(f"file:{upd.BASE}?mode=ro", uri=True)
_BASE = {g: (f.split("\x1f"), t.split()) for g, f, t in _bc.execute("select guid, flds, tags from notes where mid=?", (upd.MID,))}; _bc.close()
for _c in NEW:
    _gg = _gmo.get(upd.norm(_c["t"]))
    if _gg in _BASE:
        _F, _T = _BASE[_gg]
        assert upd.norm(_F[0]) == upd.norm(_c["t"]), ("text differs in the user's copy", _gg)
        for _kk, _ix in upd.FIDX.items():
            if _kk != "t": _c[_kk] = _F[_ix]
        _c["tags"] = list(dict.fromkeys(_c.get("tags", []) + _T))
XT = {}   # cross-tags from here on are given per card (Janis 13 text goes in the Janis column too)
_NN0 = len(NEW)

# ---------------- figure and table library
_TB = '<table border="1" cellpadding="3" style="border-collapse:collapse;">'
def _tbl(cap, head, rows, foot=""):
    h = ("<tr>" + "".join(f"<th>{c}</th>" for c in head) + "</tr>") if head else ""
    b = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f"<b>{cap}</b><br>" + _TB + h + b + "</table>" + (f"<br>{foot}" if foot else "")
def _fig(cap, file, w=450): return f'{cap}<br><img src="{file}" style="width: {w}px;">'
K = {}
def _k(key, col, cap, file, w=450, tags=()): K[key] = (col, _fig(cap, file, w), file, list(tags))
def _t(key, col, html, ident, tags=()): K[key] = (col, html, ident, list(tags))

_k("G111", "g", "Figure 11.1. American Society of Regional Anesthesia and Pain Medicine lipid emulsion protocol for local anesthetic toxicity.", "GrabbSmith9_ch11_fig11.1.png", 480)
_k("G112", "g", "Figure 11.2. Location of nerves for minor nerve blocks of the face.", "GrabbSmith9_ch11_fig11.2.png", 420)
_k("G113", "g", "Figure 11.3. The ear, its sensory nerves, and cutaneous dermatomes.", "GrabbSmith9_ch11_fig11.3.png", 450)
_k("G114", "g", "Figure 11.4. Location of nerves in the hand and wrist and where to perform blocks. A, digital nerves at the A1 pulley. B, median and ulnar nerves at the wrist. C, radial sensory nerve at the radial styloid.", "GrabbSmith9_ch11_fig11.4.png", 600)
_k("G115", "g", "Figure 11.5. Supraclavicular regional block. A, ultrasound-guided placement of the catheter above the clavicle. B, ultrasound image of the block demonstrating needle placement, the location of the nerves of the supraclavicular plexus, and the subclavian artery.", "GrabbSmith9_ch011_fig11.5.png", 500)
_k("J121", "j", "Figure 12.1. Sequence of local anesthetic blockade.", "Janis_ch012_fig12.1.png", 450, [TJ12])
_k("J122", "j", "Figure 12.2. Ester and amide bonds.", "Janis_ch012_fig12.2.png", 380, [TJ12])
_k("J123", "j", "Figure 12.3. Features of local anesthetic toxicity with increasing plasma concentration.", "Janis_ch012_fig12.3.png", 380, [TJ12])
_k("J131", "j", "Figure 13.1. Pathway of transmission of pain signals from peripheral to central signaling.", "Janis_ch013_fig13.1.png", 380, [TJ13])
_k("J132", "j", "Figure 13.2. Sample multimodal analgesia (MMA) protocol for abdominal wall reconstruction.", "Janis_ch013_fig13.2.png", 500, [TJ13])
_k("J133", "j", "Figure 13.3. Sample multimodal analgesia (MMA) protocol for microvascular breast reconstruction.", "Janis_ch013_fig13.3.png", 500, [TJ13])
for _n, _cap in [("1", "Median nerve block."), ("2", "Ulnar nerve block."), ("3", "Radial sensory nerve block."), ("4", "Digital block, dorsal approach."),
                 ("5", "Digital block, volar approach."), ("6", "Digital block, sheath approach."), ("7", "Supraorbital, infraorbital, and mental nerve block."),
                 ("8", "Intercostal nerve block. The star indicates site of injection.")]:
    _k("M10" + _n, "m", f"Figure 10-{_n}. {_cap}", f"Michigan_ch010_fig10.{_n}.png", 450, [TM10])
_k("N101", "a", "Neligan V1 Figure 10.1. Images of ultrasound-guided pectoral nerves block (PEC). (A) PEC 1 block. (B) PEC 2 block. The needle tip initially touches the fourth rib prior to injection of local anesthetic. PMM, pectoralis major muscle; PmM, pectoralis minor muscle; SAM, serratus anterior muscle; LA, local anesthetic.", "Neligan_V1_chV1-10_fig10.1.png", 380)
_k("N102", "a", "Neligan V1 Figure 10.2. To perform pectoral plane nerve block (PEC I), a linear high-frequency ultrasound transducer is placed in the transverse plane just below the midpoint of the clavicle. The fourth rib will be the needle target for the PEC 2 block.", "Neligan_V1_chV1-10_fig10.2.png", 420)
_k("N103", "a", "Neligan V1 Figure 10.3. Transversus abdominis plane block anatomy. EO, external oblique; IO, internal oblique; LD, latissimus dorsi; PM, psoas major; QL, quadratus lumborum; TA, transversus abdominis muscle.", "Neligan_V1_chV1-10_fig10.3.png", 500)
_k("N104", "a", "Neligan V1 Figure 10.4. (A) Ultrasound-guided transversus abdominis plane (TAP) block performed intraoperatively. (B) Ultrasound image of TAP anatomy. (C) The external anatomy and probe position for TAP block.", "Neligan_V1_chV1-10_fig10.4.png", 600)
_k("N105", "a", "Neligan V1 Figure 10.5. Paravertebral anatomy.", "Neligan_V1_chV1-10_fig10.5.png", 450)
_k("N64", "a", "Neligan V6 Figure 4.4. (A,B) Interscalene block, functional anatomy, and (C) technique.", "Neligan_V6_chV6-4_fig4.4.png", 450)
_k("N65", "a", "Neligan V6 Figure 4.5. Functional anatomy of supraclavicular block.", "Neligan_V6_chV6-4_fig4.5.png", 420)
_k("N66", "a", "Neligan V6 Figure 4.6. Functional anatomy of infraclavicular block.", "Neligan_V6_chV6-4_fig4.6.png", 500)
_k("N67", "a", "Neligan V6 Figure 4.7. (A,B) Functional anatomy and (C) technique of axillary block.", "Neligan_V6_chV6-4_fig4.7.png", 500)
_k("O262", "a", "Operative Techniques Figure 2. Typical setup for Bier block anesthesia. Note the intravenous line in the dorsum of the hand and the double tourniquet.", "OpTech_chP6-26_fig2.png", 450, [OT626])
_k("O259", "a", "Operative Techniques Tech Fig 1. A, Application of topical anesthetic via pledgets. B, Pledgets with topical anesthetic in place (7 to 10 minutes).", "OpTech_chP2-59_figT1.png", 450, [OT259])
for _key, _file, _src, _cap, _w in [
    ("GTUM", "Gen_ch011_tumescent_peaks.png", "Grabb Ch. 11", "Timing of peak plasma lidocaine after tumescent infiltration above and below the clavicles.", 500),
    ("GLIP", "Gen_ch011_liposomal_bupivacaine.png", "Grabb Ch. 11", "Liposomal bupivacaine release and its interaction with non-bupivacaine local anesthetics.", 480),
    ("GEPI", "Gen_ch011_epinephrine_concentrations.png", "Michigan Ch. 10", "Epinephrine concentrations in anesthetic solutions and in plain vials.", 450),
    ("GMET", "Gen_ch011_methemoglobinemia.png", "Michigan Ch. 10", "Methemoglobinemia from prilocaine: cause, signs, and treatment.", 500),
    ("GSED", "Gen_ch011_sedation_continuum.png", "Grabb Ch. 11", "The ASA continuum of sedation.", 500),
    ("GASA", "Gen_ch011_asa_sedation.png", "Janis Ch. 12", "ASA physical status and the setting for conscious sedation.", 500),
    ("GMH", "Gen_ch011_malignant_hyperthermia.png", "Review of PRS Ch. 1", "Malignant hyperthermia: triggers, manifestations, laboratory findings, and treatment.", 550),
    ("GPONV", "Gen_ch011_ponv.png", "Review of PRS Ch. 1", "Postoperative nausea and vomiting: risk factors, the chemoreceptor trigger zone, and treatment.", 500),
    ("GANA", "Gen_ch011_anaphylaxis.png", "the ASPS in-service rationale", "Management of anaphylaxis.", 500),
    ("GEMLA", "Gen_ch011_emla_timeline.png", "Michigan Ch. 10", "EMLA onset and duration.", 450)]:
    _k(_key, "a", f"Diagram (generated from {_src}). {_cap}", _file, _w, [GENT])
