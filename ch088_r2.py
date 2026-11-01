# =====================================================================================================
# CH 88 UPDATE RUN 2 (Card Instructions v15, sections U, 6.1, 7.0, 7.5), 2026-10-22. Executed at the end of ch088.py.
# Kim's decisions 2026-10-22: the user's collection copy (Oct 20) is current for ch 88; scope = Grabb 88, Janis 75, Michigan 39,
# Green's 14, 15, 21, Op Tech P6-23 and the Netter forearm plates; from Green's 20, Neligan V6-8 and Review of PRS 19 only the
# distal radius and forearm material goes on ch 88 cards (Neligan V6-8 moves to ch 87's scope). Built in passes.
# PASS 1 (this block): gap-fill cards from Grabb 88, Janis 75, Michigan 39, the in-service decks and Hoppe; figures and tables of
# Grabb 88, Janis 75, Michigan 39 and Netter plates 429, 430, 439, 441, 460; every chapter note ends with an image.
# =====================================================================================================
import re as _re, json as _json, importlib, figrun
SOURCES += ["2026-10-22 update run 2, pass 1: Grabb ch 88 (re-read in full), Janis ch 75 (re-read in full), Michigan ch 39 section V, Review of PRS ch 19 (distal radius passages), "
            "ISE decks Wrist, Hand fractures and dislocations, Hand tendon and tendon transfer, Hand nerves, Local anesthetic (isegap), Hoppe in-service review (Wrist, Hand Fractures); "
            "figures and tables read from the pages of Grabb 88, Janis 75, Michigan 39 and Netter 7e plates 429, 430, 439, 441, 460"]
TJ75 = upd.tag("janis", 75); TM39 = upd.tag("michigan", 39); TM48 = upd.tag("michigan", 48); TG53 = upd.tag("greens", 53)

# ---------------------------------------------------------------- the Oct 6 cards are rebuilt from the working copy (later runs may have added to them)
_gmo = _json.load(open(os.path.expanduser("~/mnt/Anki/_ClaudeProject/chapters/plans/ch088_guids.json")))
_con = upd.ro(); _WC = {g: (f.split("\x1f"), t.split()) for g, f, t in _con.execute("select guid, flds, tags from notes where mid=?", (upd.MID,))}; _con.close()
for _c in NEW:
    _gg = _gmo.get(upd.norm(_c["t"]))
    assert _gg in _WC, ("Oct 6 card not in the working copy", _c["t"][:60])
    _F, _T = _WC[_gg]
    assert upd.norm(_F[0]) == upd.norm(_c["t"]), ("text differs in the working copy", _gg)
    for _kk, _ix in upd.FIDX.items():
        if _kk != "t": _c[_kk] = _F[_ix]
    _c["tags"] = list(dict.fromkeys(_c.get("tags", []) + _T))
    for _kk in [k for k, v in list(_c.items()) if v == ""]: del _c[_kk]

# ---------------------------------------------------------------- carry-over for the three notes the Oct 6 plan updated (later runs added to them)
_st = _json.load(open(os.path.expanduser("~/mnt/Anki/_ClaudeProject/work/state_ch088.json")))
# read the user's copy, not the working copy: the three notes were identical in both when this run started (checked 2026-10-22), and the
# working copy holds this plan's own earlier builds, which the carry-over must not take in again
import sqlite3 as _sq
_con = _sq.connect(f"file:{upd.BASE}?mode=ro&immutable=1", uri=True); _cur = {g: (f, t) for g, f, t in _con.execute("select guid, flds, tags from notes where guid in (%s)" % ",".join("?" * len(_st)), list(_st))}; _con.close()
CARRIED = {}
RESTORED = {}
for _g, (_f, _t) in _st.items():
    _F = _f.split("\x1f"); _d = UPD.setdefault(_g, {}); _a = _d.setdefault("add", {})
    _W = _cur[_g][0].split("\x1f")
    # an Oct 6 addition that a later chapter's rebuild dropped from the note is restored, appended after what that chapter added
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
        if _k in _lost and upd.strip(_lost[_k])[:60] in upd.strip(_extra): del _lost[_k]   # restored by an earlier build of this plan
        _a[_k] = (_a[_k] + "<br>" if _a.get(_k) else "") + _extra; CARRIED.setdefault(_g, []).append(_k)
    for _k, _v in _lost.items(): _a[_k] = (_a[_k] + "<br>" if _a.get(_k) else "") + _v
    _tt = set(_t.split()) | set(_d.get("tags_add", []))
    _more = [x for x in _cur[_g][1].split() if x not in _tt]
    if _more: _d["tags_add"] = list(dict.fromkeys(_d.get("tags_add", []) + _more)); CARRIED.setdefault(_g, []).append("tags")

# ---------------------------------------------------------------- figure and table library
K = {}
def _fig(cap, file, w=450): return f'{cap}<br><img src="{file}" style="width: {w}px;">'
def _k(key, col, cap, file, w=450, tags=()): K[key] = (col, _fig(cap, file, w), file, list(tags))
def _t(key, col, html, ident, tags=()): K[key] = (col, html, ident, list(tags))
# Grabb 88 (all already in the collection)
for _n, _F in enumerate([F1, F2, F3, F4, F5, F6, F7, F8, F9, F10, F11, F12, F13, F14, F15], 1):
    K[f"G{_n}"] = ("g", _F, f"GrabbSmith9_ch88_fig88.{_n}.png", [])
_t("GT1", "g", T1, "<b>Table 88.1."); _t("GT2", "g", T2, "<b>Table 88.2."); _t("GT4", "g", T4, "<b>Table 88.4.")
T3 = ('<b>Table 88.3. AO/OTA classification for diaphyseal forearm fractures (2R2/2U2).</b><br>' + TB +
      '<tr><td>Type A—Simple</td><td>Spiral (A1)<br>Oblique (A2)<br>Transverse (A3)</td></tr>'
      '<tr><td>Type B—Wedge</td><td>Intact wedge (B2)<br>Fragmentary wedge (B3)</td></tr>'
      '<tr><td>Type C—Multifragmentary</td><td>Intact segmental (C2)<br>Fragmentary segmental (C3)</td></tr></table>')
_t("GT3", "g", T3, "<b>Table 88.3.")
# other Grabb chapters, already in the collection
_k("G784", "g", "Figure 78.4. The triangular fibrocartilage complex, an arrangement of seven soft-tissue structures of the ulnar wrist.", "GrabbSmith9_ch78_fig78.4.png")
_k("G9410", "g", "Figure 94.10. Palmer classification of TFCC injury.", "GrabbSmith9_ch094_fig94.10.png")
_k("G945", "g", "Figure 94.5. Wrist radiographs in static scapholunate instability. A. Signet ring sign from flexed scaphoid and Terry-Thomas sign from widening of scapholunate (SL) interval. B. Lateral image showing flexion of the scaphoid relative to the lunate with increased SL angle.", "GrabbSmith9_ch094_fig94.5.png")
# Janis 75
K["J1"] = ("j", J1, "Janis_ch75_fig75.1.png", [TJ75])
_JF = "Janis_ch075_fig"
_k("J2", "j", "Figure 75.2. Intra-articular anatomy of distal radius and ulna.", _JF + "75.2.png", 500, [TJ75])
_k("J3", "j", "Figure 75.3. Types of fractures.", _JF + "75.3.png", 500, [TJ75])
_k("J4", "j", "Figure 75.4. Mayo classification.", _JF + "75.4.png", 500, [TJ75])
_k("J5", "j", "Figure 75.5. Frykman classification.", _JF + "75.5.png", 500, [TJ75])
_k("J6", "j", "Figure 75.6. Treatment algorithm for distal radius fracture.", _JF + "75.6.png", 450, [TJ75])
_t("JT1", "j", TFJ, "<b>Table 75.1.", [TJ75])
T752 = ('<b>Table 75.2. Simplified clinical classification and management plan for distal radius fractures.</b><br>' + TB +
        '<tr><td>Good</td><td>Extra-articular</td><td>Noncomminuted</td><td>CR and cast; CRPP; ORIF</td></tr>'
        '<tr><td>Bad</td><td>Intra-articular</td><td>2–4 part; little comminution; reducible</td><td>ORIF; usually volar</td></tr>'
        '<tr><td>Ugly</td><td>Intra-articular</td><td>Multiple fragments; comminuted; displaced with loss of height</td><td>ORIF; volar/dorsal or both; usually requires bone graft or substitute</td></tr></table>'
        '<br>CR, closed reduction; CRPP, closed reduction and percutaneous pinning; ORIF, open reduction and internal fixation.')
_t("JT2", "j", T752, "<b>Table 75.2.", [TJ75])
# Michigan 39 (and 48.1, already in the collection)
_MF = "Michigan_ch039_fig"
_k("M1", "m", "Figure 39-1. Bones of the hand and wrist.", _MF + "39.1.png", 500, [TM39])
_k("M2", "m", "Figure 39-2. The Salter-Harris classification of pediatric physeal fractures. As the injury goes up in type, there is greater injury to the physis and greater chance of growth disturbance.", _MF + "39.2.png", 400, [TM39])
_k("M5", "m", "Figure 39-5. Measurement of normal uninjured radiographic landmarks of the distal radius. A: Radial length. B: Palmar tilt. C: Radial angulation.", _MF + "39.5.png", 500, [TM39])
K["M6"] = ("m", M6, "Michigan_ch39_fig39-6.png", [TM39])
_k("M7", "m", "Figure 39-7. Various types of distal radius fractures and their eponyms.", _MF + "39.7.png", 450, [TM39])
_k("M48", "m", "Figure 48-1. Cross-sectional anatomy of the forearm compartments.", "Michigan_ch048_fig48.1.png", 450, [TM48])
# Green's 53.1, already in the collection
_k("GR531", "a", "Green's Figure 53.1. A, Hand of a patient with complex regional pain syndrome (CRPS) showing swelling and autonomic dysfunction. B, Hand and forearm of a patient with CRPS showing trophic changes and arthrofibrosis.", "Greens_ch053_fig53.1.png", 450, [TG53])
# Green's 15.15 (Green's 15 joins FIGSCOPE in pass 3; placed now on the Fernandez cards, which have no other figure)
_k("GR1515", "a", "Green's Figure 15.15. The Fernandez classification of distal radius fractures.", "Greens_ch015_fig15.15.png", 500, [upd.tag("greens", 15)])
# Netter 7e
for _p, _cap in [(429, "Bones of forearm"), (430, "Individual muscles of forearm: rotators of radius"), (439, "Attachments of muscles of forearm: anterior view"),
                 (441, "Forearm: serial cross sections, anterior view"), (460, "Extensor tendons at wrist"),
                 (444, "Ligaments of wrist"), (446, "Bones of wrist and hand"), (447, "Wrist and hand: radiographs"), (452, "Flexor tendons, arteries, and nerves at wrist"),
                 (459, "Nerves and arteries of dorsal hand and wrist"), (466, "Median nerve")]:
    _k(f"N{_p}", "n", f"Netter Plate {_p}. {_cap}.", f"Netter_plate{_p}.png", 500)

# ---------------------------------------------------------------- new cards (pass 1)
def _place(c, key):
    col, htm, ident, tg = K[key]
    f = c.get(col, "")
    if ident in f: return
    m = _re.search(r"\s*(\[[^\]]+\]|\[ASPS in-service rationale\])\s*$", f)
    if f and m and col in "mgj": c[col] = f[:m.start()] + "<br>" + htm + "<br>" + m.group().strip()
    else: c[col] = (f + "<br>" if f else "") + htm
    c["tags"] = list(dict.fromkeys(c.get("tags", []) + tg))
def C(t, k=(), **f):
    d = dict(t=t, **f); d.setdefault("tags", [])
    for key in k: _place(d, key)
    return d
RP19 = " [Review of PRS Ch. 19]"
ISE62 = ("Spontaneous rupture of the extensor pollicis longus (EPL) tendon is reported to occur in approximately 0.3 to 5% of nondisplaced or minimally displaced distal radius fractures, "
         "but it can also occur without trauma or in patients with inflammatory conditions such as rheumatoid arthritis. This is thought to arise from a loss of vascularity and atrophic changes in the compartment, "
         "and, because the tendon substance is usually degenerated, primary repair of the tendon is usually not possible. Tendon transfer using the extensor indicis proprius is the standard of care. "
         "The EPL passes through the third extensor compartment." + I)
ISE152 = ("EPL tendon rupture occurs in 1% of fractures of the distal radius after closed reduction. The incidence of tendon rupture after closed treatment of distal radius fracture is actually greater than that of open treatment and plate fixation. "
          "Tendon ruptures may occur early, due to bone spurs, but they also may occur late, years after the fracture. This is believed to be due to an inflammatory synovitis in the area of the third dorsal compartment and a relative ischemia of the EPL tendon in this area. "
          "Ultrasound can help establish the diagnosis; the optimal treatment is tendon transfer from the EIP tendon." + I)
NEW2 = [
# anatomy
C("The only tendon that inserts on the distal radius is the {{c1::brachioradialis}}.",
  g="The lateral surface of the distal radius consists of the styloid process. Its base is the attachment site of the brachioradialis tendon." + GK,
  j="The only tendon to insert onto the distal radius is the brachioradialis." + JK, k=["N439", "G1"]),
C("The radial column of the distal radius comprises the radial styloid and the {{c1::scaphoid fossa}}.",
  g="The radial or lateral column consists of the radial styloid and the scaphoid fossa. It supports the carpus and prevents its translation on the sagittal plane by functioning as a buttress radially and as an anchor for the radioscaphocapitate ligament, resisting carpal translation ulnarly." + GK,
  j="Radial (lateral) column: Includes the radial styloid and scaphoid facet of the radius. Restoration of this column reestablishes both length and alignment of the articular surface in the frontal and sagittal planes." + JK,
  x="radial buttress, anchor for the radioscaphocapitate ligament", k=["G1", "J2", "N429"]),
C("The three concave articular surfaces of the distal radius are the scaphoid fossa, the lunate fossa, and the {{c1::sigmoid notch}}.",
  m="Distal radius has three concave articular surfaces: Scaphoid fossa, lunate fossa, and sigmoid notch." + MK,
  j="Distally made up of the triangular scaphoid and circular lunate facets, separated by an articular ridge often involved in fracture pattern. Sigmoid notch ulnarly, articulating with the ulnar head." + JK,
  k=["J2", "M5", "G1", "N429"]),
# imaging
C("Loss of radial inclination after a distal radius fracture increases the load across the {{c1::lunate}}.",
  j="Loss of radial inclination will translate into increased load across the lunate." + JK, k=["J1", "G3", "M5"]),
C("Chronic loss of volar tilt after a distal radius fracture can lead to {{c1::ulnar midcarpal}} instability.",
  j="Volar tilt: Measured on lateral radiograph as the angle between the distal radial articular surface and a line drawn perpendicular to the shaft of the radius. Normal = 11 degrees (range: 2-20 degrees). Chronic cases can lead to ulnar midcarpal instability." + JK,
  k=["J1", "G3", "M5"]),
C("After reduction of a distal radius fracture, acceptable radial inclination is over {{c1::10 to 15 degrees}}.",
  j="With fracture reduction, acceptable inclination should be >10 to 15 degrees." + JK, k=["J1", "G3", "M5"]),
C("{{c1::Articular step-off}} is the most important determinant of outcome after a distal radius fracture.",
  j="Articular step-off: The most important determinant of outcome. An articular step-off as minimal as 1 mm can lead to pain and stiffness." + JK,
  g="Next, the articular surface of the distal radius is evaluated for possible intra-articular displacement known as articular step-off. Any step-off more than 2 mm is considered radiocarpal joint incongruency." + GK,
  x="1 mm can cause pain and stiffness", k=["G3", "GT1", "J1"]),
C("A {{c1::3 mm}} change in ulnar variance after a distal radius fracture can cause ulnar impaction syndrome.",
  j="Loss of radial height results from comminution and impaction of fracture fragments into the metaphysis. Ulnar variance changes of 3 mm can lead to acquired positive ulnar variance, ulnar impaction syndrome, and joint instability." + JK,
  x="acquired positive ulnar variance", k=["M6", "J1", "G3"]),
# epidemiology and associated injuries
C("The bone most commonly fractured in a fall on an outstretched hand is the {{c1::distal radius}}.",
  a="Distal radius fractures usually occur in adults older than 40 years and are more common in women than in men due to the higher incidence of osteoporosis in women. The most common mechanism is a fall on an outstretched hand. After distal radius fracture, the next most common fracture of the wrist is scaphoid, followed by triquetrum, trapezium, and lunate." + I
    + "<br>Most common bone fractured when fall on outstretched hand - distal radius, scaphoid, triquetrum, trapezium, lunate" + H,
  j="Fall onto outstretched hand (\"FOOSH\") from standing height is the most common mechanism." + JK,
  x="then scaphoid, triquetrum, trapezium, lunate", tags=[BR], k=["M1", "G6", "M7"]),
C("Carpal fractures accompany {{c1::7%}} of distal radius fractures, most often of the {{c2::scaphoid}}.",
  g="Carpal fractures can occur concurrently with distal radius fractures, with a reported incidence of 7%. Scaphoid fractures are the most common." + GK, k=["M1", "N446"]),
C("Scapholunate ligament injury is more common with {{c1::intra-articular::extra-articular/intra-articular}} distal radius fractures.",
  j="Scapholunate ligament: Most common; occurs in 6.7% of extra-articular fractures, although incidence is 21.5% with intra-articular fractures." + JK,
  m="Ligamentous injury: Can commonly injure carpal ligaments, such as scapholunate (SL) ligament." + MK,
  x="intra-articular 21.5%, extra-articular 6.7%", k=["G945", "N444"]),
C("TFCC injury with a distal radius fracture is most common when the ulnar styloid is fractured at its {{c1::base}}.",
  j="TFCC injury and DRU joint instability: Found in large percentage (40-85%) of unstable distal radius fractures. When an ulnar styloid fracture is present, the reported incidence is as high as 50%, most commonly with fractures at the base of the styloid." + JK,
  x="up to 50% when the ulnar styloid is fractured", k=["G784", "G9410", "J2"]),
C("Coronal plane {{c1::radial translation}} of the distal fragment indicates residual DRUJ instability after a distal radius fracture.",
  g="Coronal plane radial translation of the distal fragment has been recognized as an indicator of residual DRUJ instability. The instability is contributed to loss of tension of the surrounding soft tissues, especially the pronator quadratus (PQ) and interosseous membrane, which in turn results in inadequate articular compression of the ulnar head in the sigmoid notch. It has been demonstrated that reduction of the coronal shift plays a significant role in restoring the dorsal-volar DRUJ stability." + GK,
  x="loss of tension in the pronator quadratus and interosseous membrane", k=["J2", "G784", "G1"]),
C("Compartment syndrome complicates {{c1::1%}} of distal radius fractures.",
  j="Compartment syndrome: Rare, reported incidence of 1%." + JK,
  m="Compartment syndrome: &lt;1% of DRFs result in compartment syndrome, usually to high energy mechanism." + MK,
  x="[JANIS: 1%; MICHIGAN: under 1%]<br>usually a high-energy mechanism", k=["M48", "N441"]),
C("Complex regional pain syndrome follows under {{c1::3%}} of distal radius fractures at 12 weeks.",
  j="Chronic regional pain syndrome: Less common than previously thought (&lt;3% at 12 weeks)." + JK, k=["GR531"]),
C("EPL rupture is more common after {{c1::closed::closed/open}} treatment of a distal radius fracture than after plate fixation.",
  a=ISE152, j="Late attrition rupture of the extensor pollicis longus (EPL) can occur with this treatment." + JK,
  x="1% after closed reduction<br>synovitis and relative ischemia in the third dorsal compartment", tags=[BR], k=["N460", "G1"]),
# closed treatment
C("A hematoma block for a distal radius fracture is {{c1::10 mL of 1% lidocaine}} injected into the fracture from the {{c2::dorsal::dorsal/volar}} side.",
  g="For a hematoma block, a local anesthetic such as 1% lidocaine without epinephrine is injected into the fracture site dorsally." + GK,
  j="Anesthesia achieved with hematoma block by infiltrating 10 mL 1% lidocaine into the fracture plane." + JK,
  m="Perform hematoma block by injecting 10 cc of 1% lidocaine into fracture site from wrist dorsum; optional to give diazepam for muscle relaxation." + MK,
  x="without epinephrine<br>flashback of blood confirms the location", k=["G1"]),
C("Finger-trap traction for closed reduction of a distal radius fracture is placed on the {{c1::index and middle}} fingers.",
  g="A simple way to achieve fracture reduction is via finger traps. The patient's index and middle fingers are placed in the traps. Weights are applied to the patient's arm (5-15 lb) to induce muscle fatigue and fracture distraction and length gain via ligamentotaxis." + GK,
  j="Extremity is placed under traction to distract soft tissues and unlock fracture fragments. Consider the use of finger traps (5-10 pounds for 10-15 minutes)." + JK,
  m="Place the patient in \"finger traps\" and apply weight for traction (5 to 10 lb) to distract fracture; shoulder abducted 90 degrees and elbow flexed 90 degrees." + MK,
  x="[GRABB: 5 to 15 lb; JANIS: 5 to 10 lb for 10 to 15 minutes; MICHIGAN: 5 to 10 lb]<br>shoulder abducted 90 degrees, elbow flexed 90 degrees", k=["J6"]),
C("A reduced distal radius fracture in a splint is changed to a molded short-arm cast once swelling improves, usually at {{c1::2 weeks}}.",
  g="Once the swelling has improved, usually 2 weeks after the injury, then the patient can be transitioned to a molded short-arm cast as long as the fracture remains reduced. The cast can be maintained for an additional 4 weeks." + GK,
  m="Can be switched to a well-molded short-arm cast at 2 to 3 weeks." + MK,
  x="[GRABB: 2 weeks; MICHIGAN: 2 to 3 weeks]<br>cast 4 more weeks, then removable brace", k=["J6"]),
C("Only in elderly, inactive patients can a distal radius fracture be accepted with {{c1::20 degrees}} of dorsal angulation and {{c1::5 mm}} of shortening.",
  j="Only in elderly, inactive patients can 20 degrees dorsal angulation and 5 mm of shortening be accepted." + JK, k=["J6", "J1"]),
# operative treatment
C("K-wires for percutaneous pinning of a distal radius fracture typically stay in place for {{c1::6 weeks}}.",
  g="The patient is then placed in a splint for 2 weeks. At that time the patient is transitioned to a removable thermoplastic splint that allows for pin care and finger ROM. K-wires typically stay in place for 6 weeks." + GK,
  x="0.062 K-wires", k=["G7"]),
C("The distal pins of a wrist-spanning external fixator are placed in the {{c1::second metacarpal}}.",
  g="For a wrist spanning external fixator two pins are placed in the radial shaft proximally under direct visualization to prevent injury to the superficial radial nerve. The fixator is then secured to the proximal pins and used to guide the placement of the two distal pins in the second metacarpal." + GK,
  k=["G8"]),
C("A dorsal spanning bridge plate is fixed distally to the {{c1::second or third}} metacarpal.",
  g="Distal fixation can be achieved at the second or third metacarpal. The bridge plate is then stabilized with three screws in the distal end of the plate and three at the proximal end of the plate. Concerns regarding extensor tendon impingement or injury have been well established in the literature because of the subtendinous placement of these plates." + GK,
  x="three screws at each end<br>risk: extensor tendon impingement", k=["G9", "N460"]),
C("Volar distal radius plates are generally {{c1::left in place::removed/left in place}} unless complications arise.",
  g="Volar plates are not generally removed unless complications arise as compared with dorsally placed plates that are removed once bone healing has been achieved." + GK,
  x="dorsal plates: removed after healing", k=["G10"]),
C("Volar plating spares the blood supply to the {{c1::dorsal metaphyseal}} fragments of the distal radius.",
  g="Moreover, volar plating spares the vascular supply to the dorsal metaphyseal fragments of the distal radius and therefore does not compromise bone healing." + GK, k=["G10"]),
C("The volar approach to the distal radius uses the interval between the {{c1::FCR}} and the {{c1::radial artery}}.",
  j="Surgical approach: Access the deep volar compartment in the interval between the flexor carpi radialis and radial artery." + JK,
  m="Volar approach: incision along the radial aspect of flexor carpi radialis tendon sheath into antebrachial fascia, sweep flexor pollicis longus out of way, and cut hockey-stick incision in pronator quadratus to expose fracture." + MK,
  k=["G10", "N452"]),
C("Deep distal dissection in the volar approach can destabilize the radiocarpal joint by disrupting the {{c1::volar radiocarpal ligaments}}.",
  j="Limit deep distal dissection to avoid disruption of the volar radiocarpal ligaments, which can result in inadvertent destabilization of the radiocarpal joint." + JK, k=["N444", "G2"]),
C("One year after volar plate fixation, wrist motion and grip strength are {{c1::80-90%}} of the contralateral side.",
  g="In general, wrist ROM and grip strength at 1-year follow-up after volar plate fixation are 80% to 90% of those measured on the contralateral wrist." + GK, k=["G10"]),
C("Flexor tendon rupture follows {{c1::2-12%}} of distal radius fracture ORIF.",
  g="Flexor tendon rupture after distal radius fracture ORIF is noted in 2% to 12% of all cases. FPL tendon rupture is the most commonly encountered tendon injury with volar plating and is associated with plate placement distal to watershed line and excessive plate prominence." + GK,
  x="FPL most often", k=["G2", "N452"]),
C("Comminuted dorsal ulnar corner fragments of the distal radius can cause dorsal subluxation of the {{c1::lunate}}.",
  g="This technique is essential when there are comminuted ulnar dorsal corners that can cause dorsal subluxation of the lunate. Volar plating alone cannot support the dorsal comminuted fractures, and the surgeon should be liberal to add the dorsal plate to prevent this common complication." + GK,
  x="needs a dorsal plate: a volar plate alone cannot support it", k=["G1", "J3"]),
C("The dorsal approach to the distal radius passes through the floor of the {{c1::third}} extensor compartment.",
  m="Dorsal approach: Incision through floor of third extensor compartment, gives excellent intra-articular exposure." + MK, k=["N460", "G1"]),
C("Fragment-specific fixation of the distal radius has a high incidence of {{c1::radial sensory}} neuropathy.",
  j="Limited use because of high incidence of radial sensory neuropathy and lengthy time to apply traction plates." + JK, k=["G11", "N459"]),
C("Locking plates gain stability at the {{c1::screw-plate interface}}, so they do not need screw purchase in the far cortex.",
  j="Locking plate design: Achieves stability via transmission of axial forces to the screw-plate interface, sparing the need for screw purchase into the far cortex." + JK,
  x="useful when the far cortex is comminuted", k=["G10"]),
C("After distal radius fixation, DRUJ stability is tested intraoperatively with the {{c1::piano key}} test.",
  j="After fixation, stability of DRU joint should be assessed with the piano key test intraoperatively, which is performed as follows: The forearm is in neutral position while radioulnar joint undergoes dorsal-volar shucking. Diagnosis of a complete peripheral tear of the TFCC has a sensitivity of 0.59, specificity of 0.96, and positive predictive value of 0.91." + JK,
  x="forearm neutral, dorsal-volar shucking<br>complete peripheral TFCC tear: sensitivity 0.59, specificity 0.96", k=["G784", "J2"]),
C("The Mayo classification groups intra-articular distal radius fractures by involvement of the {{c1::scaphoid fossa, lunate fossa, or both}}.",
  j="Mayo: Classification is intuitive: It broadly groups fractures into extra-articular and intra-articular. From there, the groups follow classic anatomic fracture patterns through the radiocarpal joint involving either the scaphoid fossa, the lunate fossa, or both." + JK,
  x="type I extra-articular", k=["J4"]),
# forearm shaft
C("After closed reduction, isolated {{c1::ulnar::radial/ulnar}} shaft fractures can often be treated nonoperatively.",
  g="Following initial closed reduction, isolated ulnar shaft fractures can often be treated nonoperatively, whereas isolated radial shaft fractures and both bone forearm fractures must be treated with ORIF." + GK,
  x="isolated radial shaft and both bone fractures: ORIF", k=["G12", "GT3", "N429"]),
C("The ulna is approached subcutaneously between the {{c1::FCU}} and the {{c1::ECU}}.",
  g="Then a subcutaneous approach to the ulna between FCU and ECU is undertaken." + GK, k=["N441", "G12"]),
C("Multifragmentary forearm shaft fractures are treated with {{c1::bridge}} plating for relative stability and secondary bone healing.",
  g="Compression plating is used in transverse and short oblique fractures of the radius and ulna. Finally, in multifragmentary fractures bridge plating can be used for relative stability and secondary bone healing." + GK,
  x="transverse and short oblique: compression plating", k=["G12", "GT3"]),
C("Bone grafting at primary ORIF of forearm fractures is reserved for {{c1::segmental osseous defects}}.",
  g="Currently, bone grafting in the setting of primary ORIF of forearm fractures is typically reserved for those with segmental osseous defects." + GK, k=["G12"]),
C("Compartment syndrome occurs in up to {{c1::15%}} of diaphyseal forearm fractures.",
  g="Compartment syndrome may occur in up to 15% of cases of diaphyseal forearm fractures depending on the mechanism of injury. High-energy injuries, vascular injuries, coagulopathies, and multiple attempts at closed reduction are risk factors for developing compartment syndrome." + GK,
  x="risk factors: high energy, vascular injury, coagulopathy, repeated closed reduction", k=["M48", "N441"]),
C("Nonunion after compression plating of a simple forearm fracture occurs in under {{c1::5%}} of cases.",
  g="Incidence of nonunion depends on fracture pattern. In simple fracture patterns it is noted in less than 5% of the cases following appropriate compression plating. In extensively comminuted fractures, with poorly applied plate fixation or medullary nail fixation, nonunion rates can be as high as 12%." + GK,
  x="up to 12% with extensive comminution, poor plating, or medullary nailing", k=["G12", "GT3"]),
C("Radial malunion with over {{c1::20 degrees}} of angulation can limit forearm rotation.",
  g="Malunion of the radius with angulation more than 20° can lead to limited forearm rotation. Restoration of the radial bow correlates with functional outcomes." + GK, k=["N430", "N429", "G12"]),
# Monteggia and Galeazzi
C("Definitive closed treatment of Monteggia fractures is more common and successful in {{c1::children}}.",
  g="Definitive closed management of Monteggia fractures is more common and successful in children. In adult patients, closed reduction and immobilization in the setting of a Monteggia fracture are used as a temporizing measure until definitive fixation can be undertaken." + GK,
  x="adults: closed reduction only temporizes", k=["G14", "GT4"]),
C("A chronic Monteggia injury is reconstructed with ulnar {{c1::osteotomy}}, open reduction of the radial head, and possibly {{c2::annular ligament}} reconstruction.",
  g="Delayed or missed diagnosis of a Monteggia fracture leads to persistent radiocapitellar joint subluxation or dislocation. In chronic Monteggia injuries, complex reconstruction is required in the form of ulnar osteotomy with internal fixation to obtain anatomic alignment of the ulna, open reduction of the radial head, and possible annular ligament reconstruction." + GK,
  x="missed or delayed diagnosis", k=["G14", "G13"]),
C("Galeazzi fractures commonly result from a fall on an outstretched arm with the forearm in {{c1::pronation}}.",
  g="A Galeazzi fracture is a fracture of the distal to middle one-third of the radial shaft with an associated DRUJ injury. It commonly results from a fall on an outstretched arm with the forearm in pronation." + GK, k=["G15", "N430"]),
C("Over {{c1::50%}} of distal-third radial shaft fractures have an associated DRUJ injury.",
  g="The authors concluded that DRUJ instability is higher as the fracture moves from proximal to distal along the axis of the forearm, with more than 50% of radius fractures in the distal one-third being accompanied by DRUJ injury in their series." + GK,
  x="DRUJ instability rises as the fracture moves distally", k=["G15", "N429"]),
C("A Galeazzi injury is suspected with a distal-third radial shaft fracture and DRUJ {{c1::widening}} on the AP wrist radiograph.",
  g="A Galeazzi injury should be suspected in patients with distal one-third radial shaft fractures with widening of the radioulnar joint on AP wrist radiographs and subluxation of the radioulnar joint on lateral wrist radiographs. In their biomechanical cadaver study Moore et al hypothesized that radial shortening of more than 5 mm on PA radiographs of the wrist in the setting of a radial shaft fracture indicates DRUJ dislocation. However, in their study of 66 consecutive radial shaft fractures, Tornetta's group suggested that the ability to accurately diagnose Galeazzi injuries based on injury plain radiographs alone is limited and that the use of the 5 mm shortening cutoff would have overdiagnosed DRUJ injuries in their series." + GK,
  x="lateral view: DRUJ subluxation<br>radial shortening over 5 mm: proposed sign, overdiagnoses DRUJ injury", k=["G15"]),
]

# ---------------------------------------------------------------- changes to the Oct 6 cards (rebuilt from NEW, so changed here, not through UPD)
_byt = {upd.render(c["t"])[:60]: c for c in NEW}
def _old(prefix):
    h = [c for k, c in _byt.items() if k.startswith(prefix)]; assert len(h) == 1, prefix; return h[0]
# XjpWOay9Kh (AO): the Oct 6 run composed a "Table. AO classification" from the Grabb sentence; it is not a book table (section 6.1), so it is removed. The Grabb sentence stays.
_ao = _old("In the AO classification of distal radius fractures")
if "<b>Table. AO classification" in _ao.get("g", ""):
    _ao["g"] = _ao["g"].replace("<br>" + TAO, "").replace(TAO + "<br>", "").replace(TAO, "")
    assert "Table. AO" not in _ao["g"]
for _c in NEW:
    for _kk in "mgjna":
        if _re.search(r"<(?=\d)", _c.get(_kk, "")): _c[_kk] = _re.sub(r"<(?=\d)", "&lt;", _c[_kk]); LT_FIXED = globals().setdefault("LT_FIXED", []) + [upd.render(_c["t"])[:50]]
NEW += NEW2

# ---------------------------------------------------------------- additive updates to other notes
UPD.setdefault("VVm6jzm07c", {}).setdefault("add", {})
_a = UPD["VVm6jzm07c"]["add"]
for _s in (ISE62, ISE152):
    if upd.strip(_s)[:60] not in upd.strip(_a.get("a", "")): _a["a"] = (_a["a"] + "<br>" if _a.get("a") else "") + _s
UPD["VVm6jzm07c"]["tags_add"] = list(dict.fromkeys(UPD["VVm6jzm07c"].get("tags_add", []) + [BR]))

# ---------------------------------------------------------------- figure assignment for every chapter note (most relevant first)
_A = {
 "OXmyZfr/QG": ["G1", "N429", "J2"], "htXdQJSVsS": ["G2", "J2"], "xg9uohK185": ["G2", "N452"], "N3tyXFDzDP": ["G1", "J2", "N429"], "azZ2rcZtiV": ["J2", "G784", "G1"],
 "42VxGvdJKH": ["J2", "M6", "G1"], "UZSAUWubSq": ["G3", "N447", "M5"], "+efx0M39Ot": ["G3", "GT1", "J1", "M5"], "zSXdDrUSrq": ["G3", "GT1", "J1", "M5"],
 "STHDx20G+C": ["G3", "GT1", "J1", "M5"], "86A7JGURV/": ["M6", "GT1", "J1", "G3"], "wJfQ0uNFJs": ["G3", "GT1"],
 "YHvF0lp9n7": ["G4", "JT1", "J5"], "prijygxon1": ["G4", "JT1", "J5"], "nIF2m+HEg7": ["GT2", "GR1515"], "LtrdR8JOxC": ["GT2", "GR1515"], "5R5thspDBw": ["G5"],
 "XjpWOay9Kh": ["J4", "JT2"], "giJBRB3fkS": ["G6", "M7", "J3"], "RaiDqLjm55": ["G6", "M7", "J3"], "4ozFQGCQGi": ["G6", "M7", "J3"], "C4R3pbpAwr": ["G6", "M7"],
 "oCxteAUSIZ": ["G6", "M7", "J3"], "uaOZPuAsqt": ["G6", "M7", "N446"],
 "bAAWBUypJG": ["N452", "N466"], "XeFQqYoftb": ["N452", "N466", "G10"], "sMq3mRir5C": ["N460", "G1"], "UED6rA6dA7": ["G6"], "BsJ8EU8ytE": ["G784", "J2", "J6"],
 "EG5ZHzjBXJ": ["J6", "G784"], "d2XKHQHftO": ["J6", "G784", "G9410"], "0Ebn+wQdbK": ["J2", "N430", "G784"], "58qIroehaQ": ["M48", "N441"], "4QWbO1YaYb": ["M48", "N441"],
 "VwUuKkbP8z": ["J6"], "9OoIYshih5": ["J6"], "mwAD8lx4z9": ["J6", "JT2", "GT1", "G3"], "qM50JztCvN": ["J1", "G3"], "MFrwjxo4R2": ["G7", "J6"],
 "7n41nveLGa": ["G8", "N459"], "1E7h/6C2ZX": ["G8"], "8u71ZyrQNU": ["G9", "N460"], "3Su74IvqDx": ["G9"], "IGhb/3VzFw": ["G10", "N452"], "hmiVJtgNhS": ["G10", "N439"],
 "efneSJsmo1": ["G10", "N460"], "NeRYPBgetq": ["G2", "N452"], "ky09ntCDc5": ["N460", "G1"], "+orGRTwH+1": ["G11", "G2"], "5vLNeYE2Lk": ["M6", "J1"],
 "URz1+H2EXB": ["N429", "N441"], "gIU2hmTtRJ": ["N429"], "KJQGDKDG/O": ["N429"], "uxWrsOsHMY": ["N429", "G14"], "6CzKWOlI8g": ["N429", "G12"],
 "ui+0rMJgsQ": ["GT3", "N429"], "av4IETeeQ8": ["G12", "GT3", "N429"], "TJVdy/WaDO": ["G12", "N441"], "ca7fvJu6UE": ["N441", "G12"], "8QY4JAOqi3": ["N441", "G12"],
 "lKSLzH2F5z": ["G12", "GT3"], "gomWacm9Bk": ["N429", "N430", "G12"], "hYlrW2wNAZ": ["G12"], "0Dl6nv3KSE": ["M48", "N441"],
 "xvXQgawDpb": ["G14", "GT4", "G13"], "g6akgvKibN": ["GT4", "G14"], "EPJP/1DGQv": ["GT4", "G13"], "FYq5BTYzT1": ["GT4", "G14", "G13"], "0cCKWpf3y7": ["G13"],
 "DFJZ5aGb/T": ["G14"], "BR13o9eDiB": ["G14"], "5lSgLMXEOO": ["G14"], "Sm1HbrP7E9": ["G14"],
 "+nB4BsK6hI": ["G15"], "U/msD1YHO9": ["G15", "N429"], "niGTczLfA2": ["G15"], "1YM/q2mX2i": ["G15", "N430"], "9rVrlf64K+": ["G15"], "Z4lAzyvTSX": ["G15"],
 "kQjgAblUyL": ["J6"], "s4LIEHhZkY": ["J6"], "ed2l3oQlcy": ["J6", "JT2"], "C9ZVGj1kvG": ["G6", "M7", "J3", "JT2"], "K4TF/qsL1O": ["J6", "G3"],
 "Cm0cUGc1o+": ["G3", "J1"], "63xQfEKgYP": ["G3"], "1vuifgDwpd": ["G3", "J1"], "c7Z8/69Mor": ["J6", "G3", "GT1"], "IBzjvtiuu0": ["G1", "J2"],
 "t5DewsGzWe": ["N444", "G1", "J2"], "/8MbPzUMnW": ["N444", "G1"], "1QdWWYVelK": ["G784", "G9410"], "AQH2eCTvCk": ["G7", "J6"], "nbh3qn3wda": ["G8", "J6"],
 "ZMO+DglZoZ": ["G8", "G3"], "czc87pzCqX": ["G8"], "NYpUik+TtV": ["G8"], "LE9EpX5LFD": ["G10"], "MMTxquilh5": ["N460", "G6"], "vNYj4zGS1C": ["N447", "G3"],
 "OKjP/8lE4o": ["N452", "G8"], "QdBGTHn7pu": ["J6"], "1NsS5Pnn29": ["G10"], "5Mp882nQfz": ["N452", "N466"], "i4n/HWjO0D": ["G3", "GT1"], "Quoc2wWAh6": ["M6", "J1"],
 # notes of other chapters that these figures show
 "bT,`74V`EU": ["M2"], "hY8`{c]kx@": ["M2"], "l_aXln<Me0": ["M2"], "rxK:*/.tZH": ["M2"], "jR(^;Zl+a6": ["M2"], "G``O}|~0?<": ["M2"], "t58G6yFyBe": ["M2"], "el3in6PI/K": ["M2"],
 "SQFTX/4sra": ["M1"], "LgR13a0nlg": ["M1"], "r0zS8ZCgmL": ["M1"], "VVm6jzm07c": ["N460"], "KZMPJPnjaX": ["N460"],
}
ASSIGN = dict(_A)
_used = set(k for v in ASSIGN.values() for k in v) | set(k for c in NEW2 for k in K if K[k][2] in "\x1f".join(str(v) for v in c.values()))
_unused = [k for k in K if k not in _used]
assert not _unused, ("K entries placed on no card", _unused)
figrun.apply(88, NEW, UPD, K, ASSIGN, strict=False)   # later passes add cards of their own; the build checks that every chapter note has an image
# Needs.Figure comes off a note once a figure that shows its fact is on it (section U.6 step 7)
for _c in NEW:
    if upd.render(_c["t"]).startswith("The forearm compartment with the highest pressure early"):
        _c["tags"] = [x for x in _c["tags"] if x != NF]

FIGSCOPE = ["grabb 88", "janis 75", "michigan 39", "netter 429", "netter 430", "netter 439", "netter 441", "netter 460"]
TBLSCOPE = ["grabb 88", "janis 75", "michigan 39"]
FIGSKIP = {
 "janis3:75:75.7": "the PDF holds only the caption (external fixation device); there is no image to place",
 "janis3:75:75.8": "the PDF holds only the caption (volar plates in two patients); there is no image to place",
 "janis3:75:75.9": "the PDF holds only the caption (clinical assessment of the DRUJ); there is no image to place",
}
TBLSKIP = {}
NOTES += [
 "2026-10-22 run 2 pass 1: 47 new cards from Grabb 88, Janis 75, Michigan 39, the in-service decks and Hoppe; every chapter note now carries an image. Passes 2 and 3 (Op Tech P6-23, the distal radius figures of Neligan V6-8, Green's 20 Monteggia figures, Review of PRS 19, Green's 14, 15 and 21) follow.",
 "Removed from XjpWOay9Kh: the Oct 6 run's composed 'Table. AO classification of distal radius fractures' (built from the Grabb sentence, not a book table; section 6.1). The Grabb sentence stays.",
 "Skipped as already carded: EIP to EPL transfer after EPL rupture (VVm6jzm07c, which now carries the ISE rationales), TFCC as the DRUJ stabilizer (yXqBBTrycq), Monteggia PIN palsy beyond 3 months (Extra of Sm1HbrP7E9), 4.5 mm plates and refracture (Extra of lKSLzH2F5z), about 60% displacement in plaster (Michigan field of QdBGTHn7pu).",
 "In-service items left for their own chapters: forearm compartment syndrome, Volkmann contracture timing and nerve sensitivity (ISE Hand nerves s95, s97, s193: Grabb ch 102); scaphoid, perilunate and medial femoral condyle items of the Wrist deck (ch 87).",
 "Discrepancy recorded, not resolved: Janis lists the scapholunate ligament as the most common associated injury, while Orthobullets (on 1QdWWYVelK) ranks the TFCC first; the new card tests only that SL injury is more common with intra-articular fractures.",
 "Restored on UTFzYddn2e: the Oct 6 Extra line (later analyses: no benefit of vitamin C) and Orthobullets line, which the Oct 9 ch 9 rebuild of that note had dropped; appended after the ch 9 additions.",
 "Bado type III (FYq5BTYzT1) carries the Bado table and Monteggia figures; no textbook has a drawing of the Bado types, and a generated anatomy drawing is not allowed.",
 "Escaped a raw '<' before a number in the resource fields of the Oct 6 cards (it hid the [Grabb Ch. 88] token from the HTML strip on ui+0rMJgsQ); the rendered text is unchanged.",
 "Still tagged Needs.Figure until a figure that shows the fact is placed in a later pass: teardrop angle (wJfQ0uNFJs, Green's 15.9), central band (URz1+H2EXB, Green's 21.2), Henry and Thompson approaches (ca7fvJu6UE, 8QY4JAOqi3, Green's 15.72 and 21.13), 23 degree lateral view (vNYj4zGS1C).",
]

# ---- pass 2
exec(compile(open(os.path.expanduser("~/mnt/Anki/_ClaudeProject/chapters/plans/ch088_r2p2.py")).read(), "ch088_r2p2.py", "exec"))
