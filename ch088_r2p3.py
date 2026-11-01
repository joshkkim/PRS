# =====================================================================================================
# CH 88 RUN 2, PASS 3 (2026-10-22): Green's 15 (Distal Radius Fractures) and Green's 21 (Disorders of the Forearm) in full scope;
# the fracture-related figures of Green's 14 (DRUJ), which moved to ch 94's scope (Kim, 2026-10-22). Executed at the end of ch088_r2p2.py.
# =====================================================================================================
import re as _re3
SOURCES += ["2026-10-22 pass 3: Green's ch 15 and ch 21 figures, captions and tables read from the pages; Green's ch 15 and 21 body text read for the AP distance, "
            "Soong criteria, carpal tunnel release incisions and posterior interosseous nerve passages; Green's ch 14 figures 14.1, 14.10, 14.17 to 14.19, 14.26, 14.27"]
TG15 = upd.tag("greens", 15); G15 = " [Green's Ch. 15]"
_TGB = {"14": TG14, "15": TG15, "21": TG21}
# ---------------------------------------------------------------- captions straight from the pages (work/greens_caps.txt), credit lines cut
_CAPS = {}
for _line in open(os.path.expanduser("~/mnt/Anki/_ClaudeProject/work/greens_caps.txt"), encoding="utf-8"):
    _m = _re3.match(r"p\d+ \[[\d,]+\] Fig\. (\d+\.\d+)( cont.d)? (.*)", _line.strip())
    if not _m: continue
    _txt = _m.group(3)
    _txt = _re3.sub(r"\s*\((?:[A-F](?: and [A-F])?, )?(?:Copyright|Redrawn|From|Courtesy|Adapted|Reprinted|Images copyright|D redrawn|B redrawn|A, Redrawn|C modi)[^()]*(?:\([^()]*\)[^()]*)*\)\.?", "", _txt)
    _txt = _txt.replace("ﬁ", "fi").replace("ﬂ", "fl").replace("ﬀ", "ff").replace("%", "ffi").replace("- ", "-") if False else _txt.replace("ﬁ", "fi").replace("ﬂ", "fl").replace("ﬀ", "ff")
    _txt = _re3.sub(r"(\w)- (\w)", r"\1\2", _txt).replace("∼", "about ").strip()
    if not _txt.endswith("."): _txt += "."
    _CAPS[_m.group(1)] = (_CAPS[_m.group(1)] + " " + _txt) if (_m.group(2) and _m.group(1) in _CAPS) else _txt
_CAPS.setdefault("15.13", "Coronal shift. The posteroanterior radiograph with a residual ulnar translation of the radius shaft.")   # caption block merged with body text on p671
_CAPS.setdefault("15.67", "After fixation of a distal radius fracture, the TFCC is tested using a manual Schuck test.")
def _gk(n): return "GR" + n
def _kf(key, col, cap, file, w=450, tags=()): K[key] = (col, _fig(cap, file, w), file, list(tags))
for _n in ["14.1", "14.10", "14.17", "14.18", "14.19", "14.26", "14.27"] + [f"15.{i}" for i in range(1, 86) if i not in (15, 45, 48, 50, 52, 54, 63)] \
        + [f"21.{i}" for i in range(1, 35) if i not in (6, 17, 18, 26)]:
    _ch = _n.split(".")[0]
    _w = 450 if not _n.startswith("21.") else 400
    _kf(_gk(_n), "a", f"Green's Figure {_n}. " + _CAPS[_n], f"Greens_ch0{_ch}_fig{_n}.png", _w, [_TGB[_ch]])
T211 = ("<b>Green's Table 21.1. Classification of heterotopic ossification.</b><br>" + TB + "<tr><th>Class</th><th>Description</th></tr>"
        "<tr><td>Class I</td><td>HO that does not cause functional limitation</td></tr><tr><td>Class II</td><td>HO that causes subtotal limitation of motion</td></tr>"
        "<tr><td>Class IIA</td><td>Partial loss of elbow flexion-extension</td></tr><tr><td>Class IIB</td><td>Partial loss of forearm supination-pronation</td></tr>"
        "<tr><td>Class IIC</td><td>Partial loss of both flexion-extension and supination-pronation</td></tr><tr><td>Class III</td><td>Complete ankylosis of the elbow or forearm, or both</td></tr></table>"
        "<br>HO, Heterotopic ossification.")
_t("GRT21", "a", T211, "<b>Green's Table 21.1.", [TG21])
_P3KEYS = [k for k in K if k.startswith("GR1") and k[2:].split(".")[0] in ("14", "15") or k.startswith("GR21") or k == "GRT21"]
_P3KEYS = [k for k in _P3KEYS if k not in ("GR1515",)]

# ---------------------------------------------------------------- new cards from Green's 15 and 21
NEW4 = [
C("An increased {{c1::AP distance}} on the lateral radiograph indicates discontinuity between the volar and dorsal rims of the lunate facet.",
  j="AP distance: Measured on lateral radiograph as the distance between the apices of the dorsal and volar rims. Normal = 19.1 mm, slight gender disparity exists (men = 17.8 mm, women = 19.1 mm). Indicates discontinuity between the volar and dorsal rims when elevated." + JK,
  a="Another useful facet measurement on the lateral film is the anteroposterior (AP) distance, measured between the distal dorsal and volar rims of the lunate facet. The average AP distance is 18 to 20 mm." + G15,
  x="[JANIS: normal 19.1 mm; GREEN'S: 18 to 20 mm]", tags=[TG15], k=["GR15.10", "GR15.45" if False else "GR15.43"]),
C("The {{c1::Soong}} criteria grade volar plate prominence relative to the volar teardrop as a risk factor for flexor tendon rupture.",
  a="The Soong criteria grades the prominence of the plate in relation to the volar teardrop. A line is drawn parallel to the volar radius border. A parallel line is drawn through the tip of the teardrop. A plate protruding volarly of the line infers an increased risk of flexor tendon rupture and should be avoided." + G15,
  x="plate volar to the line through the teardrop tip: higher flexor rupture risk", tags=[TG15], k=["GR15.39", "GR15.38"]),
C("A carpal tunnel release added to distal radius fixation uses a {{c1::separate}} incision to protect the palmar cutaneous branch of the median nerve.",
  a="If a carpal tunnel release is added to the distal radius fracture repair, two single incisions should be used, not one, thereby avoiding injury to the palmar cutaneous branch of the median nerve." + G15,
  tags=[TG15], k=["GR15.73", "N452"]),
C("The posterior interosseous nerve crosses the proximal radius {{c1::5 to 6 cm}} distal to the radiocapitellar joint.",
  a="The PIN crosses the proximal radius 5 to 6 cm distal to the radiocapitellar joint before exiting the supinator. This nerve is particularly vulnerable to injury in this region." + G21,
  x="vulnerable in proximal radius exposures", tags=[TG21], k=["GR21.5", "GR21.4"]),
]
NEW += NEW4

# ---------------------------------------------------------------- placement: figure -> targets (GUID, or "N:" + start of a stem of this plan's new cards)
_F3 = {
 "14.1": ["yXqBBTrycq", "azZ2rcZtiV"], "14.10": ["86A7JGURV/"], "14.17": ["0Ebn+wQdbK"], "14.18": ["+nB4BsK6hI"], "14.19": ["BsJ8EU8ytE", "d2XKHQHftO"],
 "14.26": ["Quoc2wWAh6"], "14.27": ["5vLNeYE2Lk"],
 "15.1": ["giJBRB3fkS", "5vLNeYE2Lk"], "15.2": ["N:The three concave articular", "OXmyZfr/QG", "N3tyXFDzDP"], "15.3": ["atOGAlW8RQ", "gomWacm9Bk"],
 "15.4": ["N:Coronal plane radial", "azZ2rcZtiV", "yXqBBTrycq"], "15.5": ["t5DewsGzWe", "/8MbPzUMnW", "N:Deep distal dissection"],
 "15.6": ["+efx0M39Ot", "zSXdDrUSrq", "STHDx20G+C", "86A7JGURV/"], "15.7": ["vNYj4zGS1C"], "15.8": ["wJfQ0uNFJs", "UZSAUWubSq"], "15.9": ["wJfQ0uNFJs"],
 "15.11": ["IBzjvtiuu0"], "15.12": ["N:Articular step-off is"], "15.13": ["N:Coronal plane radial"],
 "15.14": ["giJBRB3fkS", "RaiDqLjm55", "4ozFQGCQGi"], "15.16": ["XjpWOay9Kh"], "15.17": ["N:The radial column", "N3tyXFDzDP", "azZ2rcZtiV"],
 "15.18": ["C4R3pbpAwr", "oCxteAUSIZ", "uaOZPuAsqt"], "15.19": ["qM50JztCvN", "N:Chronic loss of volar tilt"],
 "15.20": ["VwUuKkbP8z", "9OoIYshih5", "N:A reduced distal radius fracture in a splint"], "15.21": ["K4TF/qsL1O", "kQjgAblUyL"],
 "15.22": ["qM50JztCvN", "AQH2eCTvCk", "OXmyZfr/QG"], "15.23": ["qM50JztCvN"], "15.24": ["N:Finger-trap traction"], "15.25": ["1NsS5Pnn29"],
 "15.26": ["Cm0cUGc1o+"], "15.27": ["AQH2eCTvCk"], "15.28": ["MFrwjxo4R2"], "15.29": ["nbh3qn3wda"], "15.30": ["ZMO+DglZoZ"],
 "15.31": ["N:Proximal external fixator pins enter", "N:The distal pins of a wrist-spanning", "7n41nveLGa"], "15.32": ["N:The dorsal approach to the distal radius passes"],
 "15.33": ["NYpUik+TtV"], "15.34": ["N:Locking plates gain"], "15.35": ["LE9EpX5LFD", "N:Coronal plane radial"],
 "15.36": ["IGhb/3VzFw", "N:The volar approach to the distal radius uses"], "15.37": ["IGhb/3VzFw"], "15.38": ["htXdQJSVsS", "xg9uohK185"],
 "15.39": ["xg9uohK185"], "15.40": ["hmiVJtgNhS", "N:The volar approach to the distal radius uses"], "15.42": ["IBzjvtiuu0"],
 "15.44": ["IBzjvtiuu0"], "15.46": ["IBzjvtiuu0"], "15.47": ["MMTxquilh5", "4ozFQGCQGi"], "15.49": ["nIF2m+HEg7"], "15.51": ["uaOZPuAsqt", "C4R3pbpAwr"],
 "15.53": ["N:Carpal fractures accompany"], "15.55": ["N:Scapholunate ligament injury", "1QdWWYVelK"], "15.56": ["N:Comminuted dorsal ulnar corner"],
 "15.57": ["8u71ZyrQNU"], "15.59": ["IBzjvtiuu0"], "15.60": ["N:Articular step-off is"], "15.64": ["N:Comminuted dorsal ulnar corner"],
 "15.65": ["8u71ZyrQNU", "N:A dorsal spanning bridge plate is fixed"], "15.66": ["BsJ8EU8ytE", "EG5ZHzjBXJ", "d2XKHQHftO"],
 "15.67": ["N:After distal radius fixation, DRUJ stability", "N:DRUJ instability is defined"], "15.68": ["N:Coronal plane radial"],
 "15.69": ["URz1+H2EXB", "N:Coronal plane radial"], "15.70": ["N:The ulna is approached"], "15.71": ["TJVdy/WaDO"], "15.72": ["ca7fvJu6UE"],
 "15.73": ["XeFQqYoftb"], "15.74": ["N:Scapholunate ligament injury"], "15.75": ["N:Scapholunate ligament injury"], "15.76": ["N:Scapholunate ligament injury"],
 "15.77": ["N:Scapholunate ligament injury"], "15.78": ["xg9uohK185", "N:EPL rupture after volar plating"], "15.79": ["5vLNeYE2Lk"], "15.80": ["5vLNeYE2Lk"],
 "15.81": ["Quoc2wWAh6"], "15.82": ["Quoc2wWAh6", "N:A {{c1::3 mm}}" if False else "N:A 3 mm change in ulnar variance"], "15.83": ["Quoc2wWAh6"], "15.84": ["5vLNeYE2Lk"],
 "15.85": ["N:Nonunion after distal radius fixation"],
 "15.41": [], "15.43": [], "15.58": ["5R5thspDBw"], "15.61": [], "15.62": [],
 "21.1": ["atOGAlW8RQ", "gomWacm9Bk"], "21.2": ["URz1+H2EXB", "gIU2hmTtRJ", "KJQGDKDG/O"], "21.3": ["8QY4JAOqi3", "Sm1HbrP7E9", "N:The posterior interosseous nerve crosses"],
 "21.4": ["Sm1HbrP7E9"], "21.7": ["gomWacm9Bk"], "21.8": ["ca7fvJu6UE"], "21.9": ["ca7fvJu6UE"], "21.10": ["ca7fvJu6UE"], "21.11": ["ca7fvJu6UE"],
 "21.12": ["8QY4JAOqi3"], "21.13": ["8QY4JAOqi3"], "21.14": ["8QY4JAOqi3"], "21.15": ["+nB4BsK6hI", "N:A Galeazzi injury is suspected"], "21.16": ["niGTczLfA2"],
 "21.19": ["1YM/q2mX2i"], "21.20": ["N:The ulna is approached"], "21.21": ["N:Bone grafting at primary ORIF"], "21.22": ["N:Radial malunion with over"],
 "21.23": ["N:Nonunion after compression plating"], "21.24": ["N:Bone grafting at primary ORIF"], "21.25": ["N:Radial malunion with over"],
 "21.27": ["TJVdy/WaDO"], "21.28": ["TJVdy/WaDO"], "21.29": ["TJVdy/WaDO"], "21.30": ["URz1+H2EXB"], "21.31": ["KJQGDKDG/O"], "21.32": ["KJQGDKDG/O"],
 "21.33": ["KJQGDKDG/O"], "21.34": ["URz1+H2EXB"], "T21": ["TJVdy/WaDO"],
}
# fragment-specific card: the figure that shows its fact first
_ORDER = {"+orGRTwH+1": ["15.62", "15.58", "15.41", "15.43", "15.61"]}
# Green's 21.3 is already in the collection (Greens_ch021_fig21.3.png): keep it under its file name
K["GR21.3"] = ("a", f"Green's Figure 21.3. " + _CAPS["21.3"] + '<br><img src="Greens_ch021_fig21.3.png" style="width: 450px;">', "Greens_ch021_fig21.3.png", [TG21])
_A3 = {}
for _g, _ns in _ORDER.items(): _A3[_g] = [_gk(n) for n in _ns]
for _n, _ts in _F3.items():
    _key = "GRT21" if _n == "T21" else _gk(_n)
    for _t in _ts:
        if _t.startswith("N:"): _place(_new(_t[2:]), _key)
        else: _A3.setdefault(_t, []); _A3[_t] = list(dict.fromkeys(_A3[_t] + [_key]))
_used3 = set(k for v in _A3.values() for k in v) | set(k for c in NEW for k in _P3KEYS if K[k][2] in "\x1f".join(str(v) for v in c.values()))
_unused3 = [k for k in _P3KEYS + ["GR21.3"] if k not in _used3]
assert not _unused3, ("pass 3 K entries placed on no card", _unused3)
figrun.apply(88, NEW, UPD, K, _A3, strict=False)
# Needs.Figure comes off where the figure that shows the fact is now on the note
for _pre in ["A teardrop angle under", "The central band is the most important", "The Henry approach", "The Thompson approach"]:
    _c = _new(_pre); _c["tags"] = [x for x in _c["tags"] if x != NF]

FIGSCOPE += ["greens 15", "greens 21"]
TBLSCOPE += ["greens 15", "greens 21"]
_CASE = "a single case's radiographs and fixation, a result only; the fracture pattern and technique are shown on the placed figures"
FIGSKIP.update({
 "greens8:15:15.45": "preoperative CT and radiograph comparison of one case; the AP distance sign is shown by Figure 15.10",
 "greens8:15:15.48": _CASE, "greens8:15:15.50": _CASE, "greens8:15:15.52": _CASE, "greens8:15:15.63": _CASE,
 "greens8:15:15.54": "arthroscopically assisted reduction and pinning technique; no card tests arthroscopic reduction",
 "greens8:21:21.6": "intraoperative photograph of a transected posterior interosseous nerve after elbow surgery; a single case, the nerve's course is on Figures 21.3 to 21.5",
 "greens8:21:21.18": "radiographs of one contaminated crush injury treated with external and limited internal fixation; a result only",
 "greens8:21:21.26": "step-cut osteotomy of the ulna; a technique no card tests",
})
TBLSKIP.update({"greens8:15:tbl15.1": "list of historical contributions to distal radius fracture treatment (authors and years); no classification or threshold"})
NOTES += [
 "Pass 3: Green's 15 and 21 figures placed or omitted; 4 new cards (AP distance, Soong criteria, separate carpal tunnel release incision, posterior interosseous nerve 5 to 6 cm from the radiocapitellar joint). Green's Table 21.1 (Hastings and Graham heterotopic ossification classification) placed on the synostosis card; Table 15.1 omitted.",
 "Green's 14 moved to ch 94's scope (Kim): figures 14.1, 14.10, 14.17, 14.18, 14.19, 14.26, 14.27 placed on ch 88 cards; the rest (TFCC tears, DRUJ reconstruction, ulnar impaction, Darrach, Sauve-Kapandji, ECU) waits for a ch 94 run.",
 "Needs.Figure removed from wJfQ0uNFJs (teardrop angle, Green's 15.9), URz1+H2EXB (central band, Green's 21.2), ca7fvJu6UE and 8QY4JAOqi3 (Henry and Thompson approaches, Green's 15.72, 21.8 to 21.14).",
 "Green's 15 gives the Soong grade 2 cut-off both as within 2 mm (Figure 15.38) and within 3 mm (text) of the volar rim; the card tests only the criteria's name and reference line.",
]
