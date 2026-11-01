# =====================================================================================================
# CH 110 FIGURE RERUN (Card Instructions v15, section U.9), 2026-10-24. Executed at the end of ch110.py.
# Figures and tables only: no new cards, no Text or Extra change, nothing removed.
# Kim's decisions 2026-10-24: figure rerun of ch 110 with the full proposed scope, built in passes; the user's collection copy is
# current for ch 110 (ch 110 notes identical in the copy and the working collection, checked 2026-10-24). Scope additions:
# Op Tech P7-05, P7-20, P7-43, P7-44, Neligan V4-4 and Netter 7e plates 482, 483, 485, 490-492, 496, 503, 507-514, 520-525, 527,
# 529, 531-533 (figures/chapter_scopes.json).
# PASS 1 (this block): figures and tables of Grabb 110, Janis 67 and 68, Michigan 51.
# =====================================================================================================
import json as _json, importlib, sqlite3 as _sq, figrun
sys.path.insert(0, os.path.expanduser("~/mnt/Anki/_ClaudeProject/chapters/plans"))
import ch110_tables as TT; importlib.reload(TT)
SOURCES += ["2026-10-24 figure rerun, pass 1: figures and tables read from the pages of Grabb 110, Janis 67 and 68, Michigan 51"]
TJ67 = upd.tag("janis", 67); TJ68 = upd.tag("janis", 68); TM51 = upd.tag("michigan", 51)

# ---------------------------------------------------------------- the Oct 4 cards are rebuilt from the user's copy (later runs added to two of them)
_gmo = _json.load(open(os.path.expanduser("~/mnt/Anki/_ClaudeProject/chapters/plans/ch110_guids.json")))
_con = _sq.connect(f"file:{upd.BASE}?mode=ro&immutable=1", uri=True)
_UC = {g: (f.split("\x1f"), t.split()) for g, f, t in _con.execute("select guid, flds, tags from notes where mid=?", (upd.MID,))}; _con.close()
for _c in NEW:
    _gg = _gmo.get(upd.norm(_c["t"]))
    assert _gg in _UC, ("Oct 4 card not in the user's copy", _c["t"][:60])
    _F, _T = _UC[_gg]
    assert upd.norm(_F[0]) == upd.norm(_c["t"]), ("text differs in the user's copy", _gg)
    for _kk, _ix in upd.FIDX.items():
        if _kk != "t": _c[_kk] = _F[_ix]
    _c["tags"] = list(dict.fromkeys(_c.get("tags", []) + _T))
    for _kk in [k for k, v in list(_c.items()) if v == ""]: del _c[_kk]

# ---------------------------------------------------------------- carry-over for the 12 notes the Oct 4 plan updated (later runs added to them)
_st = _json.load(open(os.path.expanduser("~/mnt/Anki/_ClaudeProject/work/state_ch110.json")))
CARRIED = {}; RESTORED = {}
for _g, (_f, _t) in _st.items():
    _F = _f.split("\x1f"); _d = UPD.setdefault(_g, {}); _a = _d.setdefault("add", {})
    _W = _UC[_g][0]; _Wt = _UC[_g][1]
    _lost = {}
    for _k, _v in list(_a.items()):
        _ix = upd.FIDX[_k]; _pre = _F[_ix]; _cand = (_pre + "<br>" if _pre.strip() else "") + _v
        if upd.strip(_v)[:60] not in upd.strip(_W[_ix]) or not _W[_ix].startswith(_cand): _lost[_k] = _a.pop(_k); RESTORED.setdefault(_g, []).append(_k)
    for _k, _v in list(_a.items()):
        _ix = upd.FIDX[_k]
        if not (upd.strip(_v)[:60] in upd.strip(_F[_ix])): _F[_ix] = (_F[_ix] + "<br>" if _F[_ix].strip() else "") + _v
    for _k, _ix in upd.FIDX.items():
        if _F[_ix] == _W[_ix]: continue
        assert _k not in "tx" and _W[_ix].startswith(_F[_ix]), (_g, _k)
        _extra = _W[_ix][len(_F[_ix]):]
        _extra = _extra[4:] if _extra.startswith("<br>") else _extra
        if _k in _lost and upd.strip(_lost[_k])[:60] in upd.strip(_extra): del _lost[_k]
        _a[_k] = (_a[_k] + "<br>" if _a.get(_k) else "") + _extra; CARRIED.setdefault(_g, []).append(_k)
    for _k, _v in _lost.items(): _a[_k] = (_a[_k] + "<br>" if _a.get(_k) else "") + _v
    _tt = set(_t.split()) | set(_d.get("tags_add", []))
    _more = [x for x in _Wt if x not in _tt]
    if _more: _d["tags_add"] = list(dict.fromkeys(_d.get("tags_add", []) + _more)); CARRIED.setdefault(_g, []).append("tags")

# ---------------------------------------------------------------- figure and table library: key -> (column, html, identity, tags)
K = {}
def _fig(cap, file, w=450): return f'{cap}<br><img src="{file}" style="width: {w}px;">'
def _k(key, col, cap, file, w=450, tags=()): K[key] = (col, _fig(cap, file, w), file, list(tags))
def _t(key, col, html, ident, tags=()): K[key] = (col, html, ident, list(tags))

# Grabb 110 (110.1 and 110.2 are in the collection since Oct 4)
_G = "GrabbSmith9_ch110_fig110.%s.png"
_k("G1", "g", "Figure 110.1. Sensory innervation of the lower extremity.", _G % "1", 420)
_k("G2", "g", "Figure 110.2. Compartments of the lower extremity.", _G % "2", 480)
_k("G3", "g", "Figure 110.3. A. An ALT flap is used to resurface the anterior tibial skin in the middle and proximal thirds, which highlights the thickness difference even in a lower-BMI patient. B. This patient had type 2 diabetes and partial wound healing issues around the periphery of this flap postoperatively.", _G % "3", 600)
_k("G4", "g", "Figure 110.4. A-C. The technique of an adipofascial instead of a fasciocutaneous reverse sural artery flap is depicted with a split-thickness skin graft and only a single 180&deg; turn. A. Skin markings for the adipofascial reverse sural flap, including the skin to be harvested as a skin graft only. B. Skin flaps are raised to keep an adipofascial flap intact with fat and sural crural fascia, the small saphenous vein, and the sural nerve together. C. Finished inset.", _G % "4", 500)
_k("G5", "g", "Figure 110.5. Four views of the foot and ankle demonstrate seven functionally and aesthetically different subunits.", _G % "5", 400)
_k("G6", "g", "Figure 110.6. A-C. A free latissimus dorsi flap is used to cover a composite defect in a multiple-subunit foot and ankle defect with need to access a proximally damaged posterior tibial artery for inflow.", _G % "6", 600)
_k("G7", "g", "Figure 110.7. A-D. The extended lateral arm flap, which highlights the safety, increased pedicle length, and optimal contour of distally harvested posterior forearm skin.", _G % "7", 500)
_k("G8", "g", "Figure 110.8. A-D. A free distal vastus lateralis muscle flap tunneled through Kager fat pad from the lateral defect to access end-to-side anastomoses with the posterior tibial vessels.", _G % "8", 500)
_k("G9", "g", "Figure 110.9. A-D. An ALT flap with adjacent TFL harvested to be rolled into itself for augmentation of a tenuous Achilles tendon repair in the setting of a large calcaneal degloving injury. B. ALT with TFL fascia for achilles reconstruction. The lateral femoral cutaneous nerve can be included for sensation.", _G % "9", 500)
_k("G10", "g", "Figure 110.10. A-E. A bimalleolar defect that was reconstructed with a composite descending lateral femoral circumflex artery flap utilizing anterolateral thigh skin and the vastus lateralis on separate perforators.", _G % "10", 600)
_k("G11", "g", "Figure 110.11. The latissimus dorsi and serratus anterior flaps combined on a single thoracodorsal pedicle to reconstruct a near-circumferential lower leg wound.", _G % "11", 450)
_k("G12", "g", "Figure 110.12. A gracilis inset to the forefoot after the epimysium was sharply incised to allow greater width and decreased bulk.", _G % "12", 350)
# Janis 67 and 68 (68.1 and 68.2: the PDF prints the two captions under each other's drawing; filed by the text's references, see NOTES)
_k("J1", "j", "Figure 67.1. Byrd classification of lower extremity trauma.", "Janis_ch067_fig67.1.png", 500, [TJ67])
_k("J2", "j", "Figure 67.2. Diagram detailing blood supply to the tibia.", "Janis_ch067_fig67.2.png", 450, [TJ67])
_k("J3", "j", "Figure 67.3. Bone transport using Ilizarov technique of distraction osteogenesis.", "Janis_ch067_fig67.3.png", 500, [TJ67])
_k("J4", "j", "Figure 67.4. Technique of longitudinal splitting of the tibialis anterior muscle.", "Janis_ch067_fig67.4.png", 400, [TJ67])
_k("J5", "j", "Figure 67.5. The distinct deep fascia perforators of Nakajima and colleagues can be considered more simply as either direct (cutaneous or septocutaneous) or indirect (musculocutaneous) perforators.", "Janis_ch067_fig67.5.png", 450, [TJ67])
_k("J6", "j", "Figure 67.6. I, The propeller flap concept. II and III, The perforator is the hub of the propeller and the pivot point of the flap and comprises two asymmetrical limbs (A and B). IV, The shorter limb of the flap (B) is useful for closing the donor defect, possibly obviating the need for a skin graft.", "Janis_ch067_fig67.6.png", 500, [TJ67])
_k("J81", "j", "Figure 68.1. Ulcer sites in the foot and their causes.", "Janis_ch068_fig68.1.png", 350, [TJ68])
_k("J82", "j", "Figure 68.2. Causal pathways to foot ulceration emphasizing the key role of the patient in ulcer prevention.", "Janis_ch068_fig68.2.png", 450, [TJ68])
# Michigan 51
_k("M1", "m", "Figure 51-1. Anatomy of the mid thigh in cross section.", "Michigan_ch051_fig51.1.png", 450, [TM51])
_k("M2", "m", "Figure 51-2. Lower leg in cross section.", "Michigan_ch051_fig51.2.png", 450, [TM51])
_k("M3", "m", "Figure 51-3. Cutaneous innervation of the lower extremity.", "Michigan_ch051_fig51.3.png", 400, [TM51])
_k("M4", "m", "Figure 51-4. Arterial anatomy of the lower extremity.", "Michigan_ch051_fig51.4.png", 350, [TM51])
# tables
for _key, _col, _h, _id, _tg in [
    ("T1101", "g", TT.T1101, "Table 110.1.", []), ("T1102", "g", TT.T1102, "<b>Table 110.2.", []), ("T1103", "g", TT.T1103, "<b>Table 110.3.", []),
    ("TJ671", "j", TT.TJ671, "<b>Table 67.1.", [TJ67]), ("TJ672", "j", TT.TJ672, "<b>Table 67.2.", [TJ67]), ("TJ673", "j", TT.TJ673, "<b>Table 67.3.", [TJ67]),
    ("TJ681", "j", TT.TJ681, "<b>Table 68.1.", [TJ68]), ("TJ682", "j", TT.TJ682, "<b>Table 68.2.", [TJ68]), ("TJ683", "j", TT.TJ683, "<b>Table 68.3.", [TJ68]),
    ("TM511", "m", TT.TM511, "<b>Table 51-1.", [TM51]), ("TM512", "m", TT.TM512, "<b>Table 51-2.", [TM51]), ("TM513", "m", TT.TM513, "<b>Table 51-3.", [TM51]),
    ("TM514", "m", TT.TM514, "<b>Table 51-4.", [TM51]), ("TM515", "m", TT.TM515, "<b>Table 51-5.", [TM51]), ("TM516", "m", TT.TM516, "<b>Table 51-6.", [TM51]),
    ("TM517", "m", TT.TM517, "<b>Table 51-7.", [TM51]), ("TM518", "m", TT.TM518, "<b>Table 51-8.", [TM51])]:
    _t(_key, _col, _h, _id, _tg)

# ---------------------------------------------------------------- pass 1 assignment, most relevant first
_GUST = ["J1", "TJ671", "TM514", "TJ672"]
ASSIGN = {
 # thigh compartments and adductor canal
 "yPNYl9@qhe": ["M1", "TM511"], "fqk+W3#U:}": ["M1", "TM511"], "C37#Tci2}I": ["M1", "TM511"], "vSU{4+N@6O": ["M1", "TM511"],
 "z%/fICDaGS": ["M1", "TM511"], "nF/dwV?2,P": ["M1", "TM511"], "sW4##KB6p<": ["M1", "TM511", "M4"], "HCw84Ri0Qn": ["M1", "TM511", "G12", "TM516"],
 "Mr[96xZaQ)": ["M1", "M4"], "Cv@WU:K+:H": ["M1"], "COATy)q1dE": ["M1"], "b2(t*%LgUw": ["M1"],
 # thigh vessels
 "t{|X!/7u2w": ["M4"], "j{d/]]cx|k": ["M4", "M1"], "hzJi.(5TaI": ["M4", "TM516"], "vXa[Pw#!*b": ["M4", "M1"], "pBzj67TPVG": ["M4"], "BDK3Jvom_&": ["M4", "M1"],
 # leg compartments, vessels and nerves
 "M.t)WR0hBG": ["M2", "T1101", "TM512"], "4FmmpcDOQI": ["M2", "T1101", "TM512"], "AjI46T8cZH": ["M2", "T1101", "TM512"], "bhCoHjjFiz": ["M2", "T1101", "TM512"],
 "xj<.0%Rwln": ["M2"], "a1g1ihf8Vs": ["M2"], "90JqgLQL7R": ["TM518", "M2"], "PVRBe7zIaW": ["M2"], "qDfciZHTjl": ["M2", "TM512"], "D1kRNGVcOE": ["M2", "TJ671", "TM514"],
 "SWva2admqM": ["M3", "G1"], "8xgFXyKRFx": ["M3", "G1"], "pqtW9rqE0f": ["M3", "G1", "M2"], "eY1zBFeZoY": ["M3", "TM512"], "J+i7rPeSio": ["M3"], "apkm+IQGd4": ["M2", "TM512"],
 # open fractures
 "hiBxT4Nt7y": _GUST, "+VwQLsG18m": _GUST, "q8wnLJZ/jy": _GUST, "TjX5iSWdcT": _GUST, "rPdmWHFF+o": ["J1", "TJ671", "TM514", "TJ673"],
 "b1YBhxputC": ["J1", "TJ673"], "EWQmSi+u7f": ["J1", "T1102", "TM515", "TJ673"], "2FI4ij+HAT": ["J1", "T1102", "TM515", "TJ673"],
 "7T25gr5uEg": ["J1", "M4", "TJ671", "TM514"], "m3G/rHyPsv": ["J1", "TJ671", "TM514", "M4"], "3ZNnkkkqNs": ["J1", "TJ672"], "JZOt9cX3U0": ["J1", "TJ672", "M3"],
 "SzrTp/xF/+": ["M2", "T1101"], "N6uPFkmTtZ": ["M2", "T1101"],
 # diabetic and vascular
 "LgBpG3zaNt": ["J82", "J81", "TJ681", "TJ682", "TJ683"], "SGU2vxEh1I": ["G6", "G8", "TJ681"], "GR/3xKtPYp": ["G8", "G6"], "8IugdtAJw6": ["J82", "TJ681"],
 "x0SoGt2Vsr": ["TJ681"], "RyEyvr3p9M": ["TJ681"],
 # bone
 "/LR0t5MvDP": ["J3", "J2"], "Uf7DQn7/az": ["J3", "J2"], "AqrNcAT2Vg": ["J3"], "WwSvuXQxv8": ["M2"], "hOWYRncUzG": ["M2", "TM512"],
 # leg flaps
 "ONkkDIcml/": ["G3", "G11", "G10", "G12", "G6"], "zUf3Aj43vF": ["M2", "TM517"], "XdjK8Ly0D1": ["M2", "TM517"], "bWLB4qDM+8": ["M3", "M2", "TM517"],
 "zV0s3N6SCw": ["M2", "TM517", "J4"], "euZ9/hVKC6": ["TM517", "M2"], "sn2t/p3EOd": ["G11", "G3", "G6", "G8", "G10", "G7", "J5", "TM517", "T1103"],
 "6XmLOC0RZg": ["G4", "TM517", "J5"], "9gP2UqkiDV": ["G4", "M2", "TM517"], "1J/dN/rFFv": ["G4", "TM517"], "806jX1bGw2": ["G4"], "Dl+vEmkhc+": ["J6", "J5"],
 # foot
 "mb9Fr4bUYw": ["G5", "TM518", "T1103"], "pqN4fI4fnT": ["TM518", "TM513"], "S3wd1uyeOY": ["M3", "TM518", "TM513"], "4IIh95JJRq": ["TM518", "G5", "J81", "T1103", "TM513"],
 "u2VRzffBvR": ["G9", "TM516", "T1103"], "vy+NwZIPy2": ["G8"], "RKbsdX86/M": ["G3"],
 # nerve
 "66B9nf4bEp": ["M3"], "BQZ+iprSWP": ["M2", "T1101", "TM512"], "M68TNIYclF": ["M2", "M3"],
 # notes of other chapters that the Oct 4 plan updated
 "wB71+uY/qB": ["J1", "T1102", "TM515"], "+nfOy0bERF": ["J1", "TJ671", "TM514"], "QjYIqHXPq1": ["J3"], "NPo+TlvVqL": ["TM516", "M1"],
 "eH2K[z(-zr": ["M2", "TM517"], "UB9aAnhEJw": ["M3"], "MMNdyFt5+x": ["J82", "TJ683"],
}
# figures from later books of the scope for the six Oct 4 cards that no pass-1 book illustrates
_OTOC = upd.toc("operative_technique_toc.json")
def OTAG(code): return "!!PSU::Resources::Operative.Technique::Volume.III::Part.%s::(%s)_%s" % (code[1:3].zfill(2), code.split("-")[1].zfill(3), upd.title_us(_OTOC[code]["title"]))
_k("N513", "n", "Netter Plate 513. Venous drainage of leg.", "Netter_plate513.png", 500)
_k("N522", "n", "Netter Plate 522. Dorsum of foot: deep dissection.", "Netter_plate522.png", 500)
_k("O7171", "a", "Operative Techniques Figure 1. Example of an abnormal ankle-brachial index study.", "OpTech_chP7-17_fig1.png", 500, [OTAG("P7-17")])
_k("O7132", "a", "Operative Techniques Figure 2. Perfusion to the medial plantar flap is via perforators from the medial plantar artery and venae comitantes that course between the abductor hallucis and flexor digitorum brevis muscles.", "OpTech_chP7-13_fig2.png", 450, [OTAG("P7-13")])
_k("O7441", "a", "Operative Techniques Figure 1. Incisions for above-knee (AKA), below-knee (BKA), and through-knee amputation.", "OpTech_chP7-44_fig1.png", 350, [OTAG("P7-44")])
_k("NL833", "a", "Neligan V4 Figure 8.33. All nerves are carefully preserved for targeted muscle reinnervation (TMR). From left to right on top of yellow micro pads are the saphenous nerve, deep peroneal nerve (DPN), and superficial peroneal nerve (SPN).", "Neligan_V4_chV4-8_fig8.33.png", 300)
for _g, _ks in {"x0SoGt2Vsr": ["N513"], "RyEyvr3p9M": ["O7171"], "hVNz0Ou5n2": ["N522"], "pqN4fI4fnT": ["O7132"], "Mh/sOsu0Df": ["NL833"], "8AjrHZGE8B": ["O7441"],
                "mb9Fr4bUYw": ["O7132"], "S3wd1uyeOY": ["O7132"]}.items():
    ASSIGN[_g] = ASSIGN.get(_g, []) + _ks
figrun.apply(110, NEW, UPD, K, ASSIGN, strict=False)   # later passes add the Neligan, Op Tech, Flaps and Netter figures; the build reports notes still without an image

FIGSCOPE = ["grabb 110", "janis 67", "janis 68", "michigan 51"]
TBLSCOPE = list(FIGSCOPE)
FIGSKIP = {}
TBLSKIP = {}
NOTES += [
 "2026-10-24 figure rerun pass 1: Grabb 110 (12 figures, 3 tables), Janis 67 and 68 (8 figures, 6 tables), Michigan 51 (4 figures, 8 tables incl. Table 51-5, which the table index does not list).",
 "Janis Figures 68.1 and 68.2: the PDF prints 'Ulcer sites in the foot and their causes' under the causal-pathway flowchart and 'Causal pathways to foot ulceration' under the foot drawing with numbered ulcer sites. The text cites Fig. 68.1 for ulcer locations and Fig. 68.2 for causes, so the foot drawing is filed as 68.1 and the flowchart as 68.2.",
 "Grabb Table 110.2 and Michigan Table 51-5 (Godina) print bone healing times of 68 mo, 123 mo and 29 mo; typed as printed with a VERIFY line under each table.",
 "Grabb Table 110.1 prints 'Flexor digitorum profundus' in the deep posterior compartment and Table 110.3's footnote prints 'ATL'; typed as printed. Table 110.1 was already on the hand-written thigh and leg notes as a screenshot; the typed table goes only on the leg-compartment notes without it.",
 "Janis Table 68.1 prints 'Food numbness' under diabetic symptoms; typed as printed.",
]

# ---- pass 2 (Neligan V4)
exec(compile(open(os.path.expanduser("~/mnt/Anki/_ClaudeProject/chapters/plans/ch110_r2p2.py")).read(), "ch110_r2p2.py", "exec"))
