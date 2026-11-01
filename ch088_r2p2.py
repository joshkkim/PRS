# =====================================================================================================
# CH 88 RUN 2, PASS 2 (2026-10-22): Operative Techniques P6-23 (read in full; figures), the distal radius figures of Neligan V6-8
# (that chapter now belongs to ch 87's scope), Green's 20 Monteggia figures, Review of PRS 19 distal radius passage (no DR figures).
# Executed at the end of ch088_r2.py.
# =====================================================================================================
SOURCES += ["2026-10-22 pass 2: Operative Techniques P6-23 Distal Radius Fractures (read in full, figures from the pages), Neligan V6 ch 8 figures 8.3, 8.13, 8.22 to 8.25, "
            "Green's ch 20 figures 20.4, 20.12, 20.13, Review of PRS ch 19 (distal radius passage, read from the page image)"]
TOT = "!!PSU::Resources::Operative.Technique::Volume.III::Part.06::(023)_Distal_Radius_Fractures"
TG20 = upd.tag("greens", 20); TRV19 = upd.tag("review", 19)
def _addf(c, k, text):
    if upd.strip(text)[:60] in upd.strip(c.get(k, "")): return
    c[k] = (c[k] + "<br>" if c.get(k) else "") + text
def _tag(c, *tg): c["tags"] = list(dict.fromkeys(c.get("tags", []) + list(tg)))
def _new(prefix):
    h = [c for c in NEW if upd.render(c["t"]).startswith(prefix)]; assert len(h) == 1, (prefix, len(h)); return h[0]

# ---------------------------------------------------------------- figure library, pass 2
_OF = "OpTech_chP6-23_fig"
for _key, _f, _cap, _w in [
  ("OT1", "1", "Operative Techniques Figure 1. The distal radius.", 400),
  ("OT3", "3", "Operative Techniques Figure 3. Tendons and muscles of the dorsal forearm and hand (A) and the distal volar forearm and wrist (B).", 500),
  ("OT4", "4", "Operative Techniques Figure 4. Dorsal (A) and cross-sectional (B) views of the six extensor compartments of the wrist. C. Anatomy of dorsal wrist capsule.", 500),
  ("OT5", "5", "Operative Techniques Figure 5. Dinner fork deformity.", 400),
  ("OT6", "6", "Operative Techniques Figure 6. A. Distal radius radial length and radial angulation. B. Distal radius volar tilt.", 450),
  ("OT7", "7", "Operative Techniques Figure 7. Eponyms and nicknames for distal radius fractures.", 500),
  ("OT8", "8", "Operative Techniques Figure 8. A. General setup for closed reduction of a distal radius fracture. B. Reduction maneuver for dorsal displaced distal radius fractures. First, the wrist joint is placed in traction. Then, the physician's thumb is used to push the distal fragment volarly into alignment.", 450),
  ("OTT2", "T2", "Operative Techniques Tech Fig 2. The Kapandji intrafocal technique. A. A K-wire is placed dorsally into the fracture site. B. The distal fragment is levered volarly with the K-wire to achieve reduction. C,D. AP and lateral fluoroscopic intraoperative views showing placement of the pins. E. K-wire pins in place.", 450),
  ("OTT3", "T3", "Operative Techniques Tech Fig 3. A. Fluoroscopy shows fracture reduction with K-wire pins in place. B. Pins in place through small wrist incisions.", 450),
  ("OTT4", "T4", "Operative Techniques Tech Fig 4. A. External fixator pin placement. B. Final placement of external fixator. C. Postoperative radiograph. D. Testing DRUJ instability.", 500),
  ("OTT5", "T5", "Operative Techniques Tech Fig 5. A. Skin incision with FCR exposed. B. The PQ is exposed. C. The PQ is cut radially and distally in an L shape. D. The distal radius is exposed.", 500),
  ("OTT6", "T6", "Operative Techniques Tech Fig 6. A. Volar plate placement. B,C. Intraoperative fluoroscopic images confirm appropriate plate placement.", 450),
  ("OTT7", "T7", "Operative Techniques Tech Fig 7. A. The PQ is reattached, covering most of the plate. B. Skin closure.", 500),
  ("OTT9", "T9", "Operative Techniques Tech Fig 9. Planned incision on wrist.", 400),
  ("OTT10", "T10", "Operative Techniques Tech Fig 10. A. In situ plate placement. B-D. AP, lateral, and close-up lateral fluoroscopic views, respectively, showing final plate placement.", 450),
  ("OTT12", "T12", "Operative Techniques Tech Fig 12. A,B. PA and lateral radiographs showing comminuted intra-articular distal radius fracture.", 400),
  ("OTT13", "T13", "Operative Techniques Tech Fig 13. A. Planned incisions. B. Incision over index finger metacarpal.", 500),
  ("OTT14", "T14", "Operative Techniques Tech Fig 14. A. Dorsal plate placement. Intraoperative fluoroscopic images showing fixation at the second metacarpal (B) and at the radial shaft (C).", 450)]:
    _k(_key, "a", _cap, _OF + _f + ".png", _w, [TOT])
_NF = "Neligan_V6_chV6-8_fig"
for _key, _f, _cap, _w in [
  ("NE3", "8.3", "Neligan V6 Figure 8.3. Examples of common distal radius fracture eponyms: (A) Colles fracture, (B) Smith fracture, (C) dorsal Barton fracture, (D) volar Barton fracture, and (E) Chauffeur fracture.", 450),
  ("NE13", "8.13", "Neligan V6 Figure 8.13. (A) Radial height measured as the distance between two lines, the first line perpendicular to the longitudinal axis of the radius and intersecting the distal surface of the ulnar head, and the second line that passes through the distal tip of the radial styloid. (B) Radial inclination represented by the angle between the line perpendicular to the longitudinal axis of the radius and a second line connecting the ulnar aspect of the distal radius and the tip of the radial styloid. (C) Volar tilt is the angle between the line perpendicular to the longitudinal axis of the radius and a line along the distal articular surface of the radius.", 500),
  ("NE22", "8.22", "Neligan V6 Figure 8.22. (A) A complex distal radius fracture that has been (B) reduced using a volar locking plate. Note the displacement of the ulnar styloid fracture, which does not need to be fixated because the distal radioulnar joint is stable with manual testing.", 450),
  ("NE23", "8.23", "Neligan V6 Figure 8.23. Fluoroscopic 30° offset lateral view, showing that each of the distal screws is outside the radiocarpal joint.", 350),
  ("NE24", "8.24", "Neligan V6 Figure 8.24. (A,B) X-rays of a 75-year-old woman with a very distal, comminuted, displaced distal radius fracture. (C) Fixation required a volar plate to buttress the fragments, and a bridge plate to further offload and stabilize, due to the very distal nature of the fracture. (D,E) X-rays after removal of the temporary bridge plate, showing the healed fracture.", 450),
  ("NE25", "8.25", "Neligan V6 Figure 8.25. Options for ulnar styloid fixation include (A) K-wires, with or without a tension band, and (B) ulnar hook plate, which works well for larger styloid or ulnar head fractures.", 450)]:
    _k(_key, "a", _cap, _NF + _f + ".png", _w)
_k("GR204", "a", "Green's Figure 20.4. Illustration of a spectrum of posterior Monteggia injuries. Type A: injury at the ulnohumeral joint with fractures of the olecranon and coronoid; type B: injury at the most common location, the proximal ulnar metaphysis; type C: injury at the diaphyseal level; type D: complex fractures that involve multiple levels.", "Greens_ch020_fig20.4.png", 400, [TG20])
_k("GR2012", "a", "Green's Figure 20.12. Anterior (Bado I) Monteggia fracture. A, The anterior Monteggia fracture (fracture of the ulnar diaphysis with anterior dislocation of the proximal radioulnar joint) is uncommon in adult patients. B, Persistent subluxation of the proximal radioulnar (and radiocapitellar) joints nearly always reflects residual malalignment of the ulna. C, Revision of the ulnar fixation achieved better alignment of the forearm.", "Greens_ch020_fig20.12.png", 350, [TG20])
_k("GR2013", "a", "Green's Figure 20.13. Metaphyseal posterior Monteggia fracture. A, Fractures at the level of the metaphysis often feature a triangular or quadrangular anterior fragment. B, Contoured dorsal plate fixation can provide adequate stability to bridge this comminuted area and prevent recurrent apex posterior deformity.", "Greens_ch020_fig20.13.png", 350, [TG20])
_P2KEYS = [k for k in K if k.startswith(("OT", "NE", "GR20"))]

# ---------------------------------------------------------------- new cards from Operative Techniques P6-23
NEW3 = [
C("Proximal external fixator pins enter the radial shaft between the {{c1::ECRL}} and {{c1::ECRB}} tendons.",
  a="The proximal pins are placed in the radial shaft, approximately 10 cm or one hand's breadth proximal to the radial styloid. This is the location of the abductor pollicis longus (APL) and extensor pollicis brevis (EPB) muscles as they traverse the radial shaft. When the proximal pins are placed between the ECRL and ECRB tendons into the radial shaft, the ECRL tendon acts as a protective barrier between the superficial radial nerve and the pins." + OT,
  x="about 10 cm proximal to the radial styloid<br>ECRL shields the superficial radial nerve", tags=[TOT], k=["OTT4", "OT3", "N460"]),
C("DRUJ instability is defined as over {{c1::8 mm}} of dorsal-palmar translation of the ulna relative to the radius.",
  a="DRUJ instability is defined as more than 8 mm of ulnar translation relative to the radius in the dorsal-palmar direction. Radial deviation should stabilize the DRUJ unless there is a disruption of the triangular fibrocartilaginous complex (TFCC)." + OT,
  x="radial deviation stabilizes the DRUJ unless the TFCC is torn", tags=[TOT], k=["OTT4", "G784", "J2"]),
C("The most common infection after distal radius fixation is {{c1::pin-track}} infection from external fixation.",
  a="Pin-track or superficial infections associated with external fixation are the most common type of postoperative infection following distal radius fixation, with an overall incidence of 25%. Staphylococcus aureus is the most commonly isolated microbe. Nearly all reported infections resolve with oral antibiotics, with or without pin removal. Internal fixation of distal radius fractures, whether volar or dorsal, has lower infection rates, only up to 3%." + OT,
  x="25%<br>Staphylococcus aureus<br>internal fixation: up to 3%", tags=[TOT], k=["OTT4", "G8"]),
C("Superficial radial nerve injury follows {{c1::4-13%}} of percutaneous pinning and external fixation of the distal radius.",
  a="Superficial radial nerve (SRN) injury is most common with percutaneous pinning and external fixation, with an incidence of 4% to 13%. Using small skin incisions to facilitate direct visualization and preservation of the nerve branches during pin placement reduces this risk." + OT,
  x="small incisions to see and protect the branches", tags=[TOT], k=["OTT3", "N459"]),
C("Loss of reduction after distal radius fixation is most common with {{c1::percutaneous pinning}}.",
  a="Loss of reduction can occur following all forms of distal radius fixation and is most commonly seen with percutaneous pinning, followed by external fixation and subsequently internal plating. In particular, lunate facet fractures are prone to loss of reduction." + OT,
  x="then external fixation, then internal plating<br>lunate facet fractures are prone to it", tags=[TOT], k=["OTT2", "G7"]),
C("Nonunion after distal radius fixation occurs in under {{c1::1%}} of cases.",
  a="Nonunion after distal radius fixation is rare, with an incidence of less than 1%. If nonunion is experienced, revision is indicated with plate fixation and autogenous bone grafting." + OT,
  m="Nonunion: Uncommon unless overdistracted in external fixator; Tx with ORIF and bone grafting." + MK,
  x="revision: plate fixation and autogenous bone graft<br>risk: overdistraction in an external fixator", tags=[TOT], k=["G8", "OTT6"]),
C("About {{c1::65%}} of intra-articular distal radius fractures develop radiographic radiocarpal arthritis.",
  a="Approximately 65% of patients with intra-articular distal radius fractures go on to develop radiographic evidence of radiocarpal arthritis, regardless of treatment modality. Radiographic evidence of radiocarpal arthritis does not seem to correlate with patient symptoms or functional impairment, however, and functional outcomes seem to be no different from population norms." + OT,
  x="does not correlate with symptoms or function", tags=[TOT], k=["G3", "OT6"]),
C("EPL rupture after volar plating is typically caused by {{c1::drill bit penetration or prominent dorsal screw tips}}.",
  a="EPL rupture is, however, a well-documented complication of volar plating, with an incidence of 2% to 9%. It is typically caused by drill bit penetration or prominent dorsal screw tips." + OT,
  x="incidence 2-9%", tags=[TOT], k=["N460", "OTT6", "OT4"]),
]
NEW += NEW3

# ---------------------------------------------------------------- Operative Techniques sources and discrepancies on this run's pass 1 cards and the Oct 6 cards
def _ot(prefix, text, x=None, keys=(), tags=()):
    c = _new(prefix); _addf(c, "a", text + OT); _tag(c, TOT, *tags)
    if x and x not in c.get("x", ""): c["x"] = (c["x"] + "<br>" if c.get("x") else "") + x
    for key in keys: _place(c, key)
_ot("K-wires for percutaneous pinning", "In adults, K-wires are removed in the office at 5 to 6 weeks. In pediatric patients, K-wires can be removed as early as 4 weeks, depending on radiographic and clinical signs of healing.",
    "[GRABB: 6 weeks; OP TECH: 5 to 6 weeks in adults]", ["OTT2"])
_ot("Complex regional pain syndrome follows under", "Complex regional pain syndrome has been associated with distal radius fractures treated both operatively and nonoperatively, with rates ranging from 3% to 25%.",
    "[JANIS: under 3% at 12 weeks; OP TECH: 3-25%]", (), [NR])
_ot("Volar distal radius plates are generally", "Approximately 15%-20% of volar plates are eventually removed. Reasons for removal of hardware included tenosynovitis, tendon rupture, pain, and prominent or intra-articular hardware.",
    "15-20% eventually removed", ["OTT6"])
_ot("A dorsal spanning bridge plate is fixed distally", "The distal end of the plate should overlie the third or second metacarpal, no farther than the metacarpal neck. Plate removal can be electively scheduled at 8-12 wk after the initial surgery.",
    "removal after healing, 8 to 12 weeks", ["OTT14", "OTT13"])
_ot("The dorsal approach to the distal radius passes", "A 6- to 8-cm longitudinal incision on the dorsal wrist is made in line with the third metacarpal, just ulnar to Lister tubercle between the third and fourth extensor compartments. The third compartment is longitudinally incised, exposing the EPL tendon.",
    None, ["OTT9", "OT4"])
_ot("Deep distal dissection in the volar approach", "Avoid soft tissue stripping too far distally on the radius, as inadvertent release of the volar carpal ligaments will result in carpal instability.", None, ["OTT5"])
_ot("The volar approach to the distal radius uses", "The surgical interval is between the flexor carpi radialis (FCR) tendon and the radial artery and brachioradialis (BR) tendon.", None, ["OTT5", "OT3"])
_ot("A hematoma block for a distal radius fracture", "This can be done with the use of a \"hematoma block,\" in which local anesthetic such as 1% lidocaine is injected dorsally into the fracture site.", None, ["OT8"])
_ot("Finger-trap traction for closed reduction", "The patient's index and middle fingers are then placed in finger traps suspended from an IV pole, with the shoulder abducted 90 degrees and elbow flexed at 90 degrees. Weights are applied to the patient's elbow for traction (usually 5 to 15 lb), thereby distracting the fracture site.", None, ["OT8"])
_c = _new("Finger-trap traction for closed reduction"); _c["x"] = _c["x"].replace("MICHIGAN: 5 to 10 lb]", "MICHIGAN: 5 to 10 lb; OP TECH: 5 to 15 lb]")
_ot("A reduced distal radius fracture in a splint", "Typically, the patient can be switched to a short-arm cast at 2 to 3 weeks for the remainder of the healing period.", None, ["OT8"])
_c = _new("A reduced distal radius fracture in a splint"); _c["x"] = _c["x"].replace("MICHIGAN: 2 to 3 weeks]", "MICHIGAN: 2 to 3 weeks; OP TECH: 2 to 3 weeks]")
_ot("Flexor tendon rupture follows", "Flexor tendon injury is less common than extensor tendon injury following fixation of distal radius fractures and is mostly associated with volar plating. The FPL is the most frequently ruptured flexor tendon. Some surgeons advocate repair of the PQ as a protective layer between volar hardware and flexor tendons.", None, ["OTT7"])
_ot("The distal pins of a wrist-spanning external fixator", "The distal pins are placed in the second metacarpal.", None, ["OTT4"])
_ot("The three concave articular surfaces", "The distal radius has three concave articular surfaces: the scaphoid fossa, lunate fossa, and sigmoid notch.", None, ["OT1"])
# Oct 6 cards
_ot("A wrist-spanning external fixator for a distal radius fracture is removed", "The external fixator is removed in the office after 4 to 6 weeks once the fracture has healed on clinical and radiographic examination.",
    "[GRABB: about 8 weeks; OP TECH: 4 to 6 weeks]", ["OTT4"])
_ot("Operative thresholds for a distal radius fracture", "Indications for surgery include but are not limited to: Articular incongruity more than 1 to 2 mm. Radial shortening more than 5 mm. Dorsal tilt more than 10 to 20 degrees. Extensive comminution. Open fractures.", None, [])
_c = _new("Operative thresholds for a distal radius fracture")
_addf(_c, "a", "General indications for ORIF: displaced fractures, comminuted fractures, intra-articular fractures with displacement or &gt;2 mm of cortical step-off, radial shortening &gt;3 mm, and/or dorsal tilt &gt;10 degrees. Most commonly performed with volar locking plates." + RP19); _tag(_c, TRV19)
_ot("In Kapandji pinning", "We prefer the intrafocal Kapandji technique for percutaneous pinning of distal radius fractures, particularly if the bone is osteopenic and brittle. A K-wire is introduced dorsally into the fracture site as a lever to restore volar tilt.", None, ["OTT2"])
# EIP transfer note (other chapter): Review of PRS 19 and Operative Techniques
_a = UPD["VVm6jzm07c"]["add"]
for _s in ["Extensor pollicis longus (EPL) tendon rupture can occur after distal radius fracture. Secondary to attrition through disruption of tendon vascularity. Treated with extensor indicis proprius tendon transfer." + RP19,
           "It is believed that the EPL near the Lister tubercle has poor intrinsic vascularity, and when combined with nutritional interference from hematoma, delayed EPL rupture ensues. Should EPL rupture occur, reconstruction can be performed with tendon grafting or an EIP tendon transfer." + OT]:
    if upd.strip(_s)[:60] not in upd.strip(_a.get("a", "")): _a["a"] = _a["a"] + "<br>" + _s
UPD["VVm6jzm07c"]["tags_add"] = list(dict.fromkeys(UPD["VVm6jzm07c"].get("tags_add", []) + [TRV19, TOT]))

# ---------------------------------------------------------------- pass 2 figures on existing notes (after their earlier figures)
_A2 = {
 "N3tyXFDzDP": ["OT1"], "OXmyZfr/QG": ["OT1"], "IBzjvtiuu0": ["OT1"],
 "IGhb/3VzFw": ["OTT5", "OT3"], "hmiVJtgNhS": ["OTT5", "OT3"], "ca7fvJu6UE": ["OT3"], "8QY4JAOqi3": ["OT3"],
 "sMq3mRir5C": ["OT4"], "VVm6jzm07c": ["OT4"], "KZMPJPnjaX": ["OT4"], "ky09ntCDc5": ["OTT10", "OT4"], "MMTxquilh5": ["OTT10", "OT4"],
 "8u71ZyrQNU": ["OTT12", "NE24", "OTT14"], "3Su74IvqDx": ["OTT14", "OTT13"],
 "giJBRB3fkS": ["OT5", "OT7", "NE3"], "RaiDqLjm55": ["OT7", "NE3"], "4ozFQGCQGi": ["OT7", "NE3"], "C4R3pbpAwr": ["OT7", "NE3"], "oCxteAUSIZ": ["OT7"],
 "uaOZPuAsqt": ["OT7", "NE3"], "C9ZVGj1kvG": ["OT7", "NE3"],
 "+efx0M39Ot": ["NE13", "OT6"], "zSXdDrUSrq": ["NE13", "OT6"], "STHDx20G+C": ["NE13", "OT6"], "Cm0cUGc1o+": ["NE13"], "1vuifgDwpd": ["NE13"],
 "VwUuKkbP8z": ["OT8"], "QdBGTHn7pu": ["OT8"], "MFrwjxo4R2": ["OTT2"], "AQH2eCTvCk": ["OTT2"],
 "7n41nveLGa": ["OTT3", "OTT4"], "nbh3qn3wda": ["OTT4"], "czc87pzCqX": ["OTT4"], "1E7h/6C2ZX": ["OTT4"], "ZMO+DglZoZ": ["OTT4"], "NYpUik+TtV": ["OTT4"],
 "LE9EpX5LFD": ["OTT6"], "efneSJsmo1": ["OTT6"], "NeRYPBgetq": ["OTT7"], "xg9uohK185": ["OTT7"],
 "BsJ8EU8ytE": ["NE22", "NE25"], "d2XKHQHftO": ["NE25"], "vNYj4zGS1C": ["NE23"],
 "0cCKWpf3y7": ["GR204", "GR2013"], "EPJP/1DGQv": ["GR204"], "g6akgvKibN": ["GR2012"], "5lSgLMXEOO": ["GR2012"], "BR13o9eDiB": ["GR2013"],
}
# new cards of pass 1 that the pass 2 figures show
for _pre, _keys in [("The radial column of the distal radius", ["OT1"]), ("Loss of radial inclination", ["NE13", "OT6"]), ("After reduction of a distal radius fracture, acceptable radial inclination", ["NE13", "OT6"]),
                    ("EPL rupture is more common after", ["OT4"]), ("Comminuted dorsal ulnar corner", ["OTT10"]), ("Locking plates gain stability", ["OTT6"]),
                    ("The bone most commonly fractured", ["OT5"])]:
    for _key in _keys: _place(_new(_pre), _key)
_used2 = set(k for v in _A2.values() for k in v) | set(k for c in NEW for k in _P2KEYS if K[k][2] in "\x1f".join(str(v) for v in c.values()))
_unused2 = [k for k in _P2KEYS if k not in _used2]
assert not _unused2, ("pass 2 K entries placed on no card", _unused2)
figrun.apply(88, NEW, UPD, K, _A2, strict=False)
for _g in _A2:
    if _g not in ASSIGN: ASSIGN[_g] = []
    ASSIGN[_g] = list(dict.fromkeys(ASSIGN[_g] + _A2[_g]))
# Needs.Figure off once the figure that shows the fact is on the note
_c = _new("After volar plating, joint penetration by screws"); _c["tags"] = [x for x in _c["tags"] if x != NF]

FIGSCOPE += ["optech P6-23"]
TBLSCOPE += ["optech P6-23"]
FIGSKIP.update({
 "optech3:P6-23:2": "the PDF holds only the caption (volar and dorsal surface anatomy); there is no image to place",
 "optech3:P6-23:9": "photograph of the hand table set-up in the operating room; equipment and set-up only",
 "optech3:P6-23:T1": "photograph of a power drill inserting a K-wire; equipment only",
 "optech3:P6-23:T8": "postoperative radiographs after volar plating; a result only, no sign or step a card tests",
 "optech3:P6-23:T11": "postoperative radiographs after dorsal plating; a result only, no sign or step a card tests",
 "optech3:P6-23:T15": "postoperative radiographs of a bridge plate in place; a result only, no sign or step a card tests",
})
NOTES += [
 "Pass 2: 8 new cards from Operative Techniques P6-23 (proximal external fixator pin interval, DRUJ instability over 8 mm, pin-track infection, superficial radial nerve injury, loss of reduction by method, nonunion, radiographic arthritis, cause of EPL rupture after volar plating). Op Tech sentences and discrepancy lines added to related cards.",
 "Discrepancies recorded in Extra: external fixator removal (Grabb about 8 weeks, Op Tech 4 to 6 weeks); K-wire removal (Grabb 6 weeks, Op Tech 5 to 6 weeks); CRPS incidence (Janis under 3% at 12 weeks, Op Tech 3-25%: card tagged Needs.Review); finger-trap weight and cast timing (Op Tech added to the existing lines).",
 "Op Tech states bridge plate removal both at 2 to 6 months (Approach) and at 8 to 12 weeks (Postoperative Care and Pearls); the card quotes the 8 to 12 weeks passage.",
 "Neligan V6-8 moved to ch 87's scope in figures/chapter_scopes.json; its distal radius figures 8.3, 8.13, 8.22 to 8.25 are placed on ch 88 cards. 8.1 (incidence by age) was not placed. Green's 20 (proximal ulna) stays unassigned: 20.4, 20.12, 20.13 placed on the Monteggia cards. Review of PRS 19 has no distal radius figure; its distal radius passage was added to mwAD8lx4z9 and VVm6jzm07c.",
 "Removed Needs.Figure from vNYj4zGS1C: Neligan Figure 8.23 shows the offset lateral view.",
]

# ---- rebuild safety: the carry-over reads the working copy, which holds what earlier builds of this plan added; drop any line repeated in an add
for _g in ["VVm6jzm07c"]:   # only the note whose rationale lines this plan adds; other notes keep their own repeated lines (UTFzYddn2e has two Budapest categories)
    _pre = _st[_g][0].split("\x1f")
    for _k, _v in list(UPD.get(_g, {}).get("add", {}).items()):
        _seen = set(upd.strip(x)[:70] for x in _pre[upd.FIDX[_k]].split("<br>") if len(upd.strip(x)) > 40); _out = []
        for _seg in _v.split("<br>"):
            _key = upd.strip(_seg)[:70]
            if len(upd.strip(_seg)) > 40 and _key in _seen: continue
            _seen.add(_key); _out.append(_seg)
        UPD[_g]["add"][_k] = "<br>".join(_out)

# ---- pass 3
exec(compile(open(os.path.expanduser("~/mnt/Anki/_ClaudeProject/chapters/plans/ch088_r2p3.py")).read(), "ch088_r2p3.py", "exec"))
