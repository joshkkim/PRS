# ---- additive source sentences on existing notes (no Text change; Extra only gains discrepancy lines)
def _add(guid, why=None, tags=(), **adds):
    d = UPD.setdefault(guid, {}); a = d.setdefault("add", {})
    for k, v in adds.items(): a[k] = (a[k] + "<br>" if a.get(k) else "") + v
    tg = list(tags)
    if "j" in adds: tg.append(TJ)
    if "m" in adds: tg.append(TM)
    if "[PRS Essentials" in adds.get("a", ""): tg.append(TPE)
    if "[Review of PRS" in adds.get("a", ""): tg.append(TRP)
    if tg: d["tags_add"] = list(dict.fromkeys(d.get("tags_add", []) + tg))
    if why: d["why"] = (d["why"] + " | " if d.get("why") else "") + why
_add("nx@aY=dQ:U", a="Sutures alone are insufficient for the repair of midline incisional hernias with level one evidence in a randomized clinical trial of a 42% hernia rate for sutures as opposed to 24% for spanning mesh for hernias up to 6 cm in width at 3 years. In the same study, additional follow-up at 10 years documented a 63% recurrence rate for sutures, while bridging mesh failed 32% for those patients." + NL)
_add("mEH7DXrl30", x="[GRABB: defer when BMI over 40 kg/m2; JANIS: recurrence risk prohibitive at BMI 42 or more]",
     j="Obesity: Risk of recurrence increases 10% for every unit increase in BMI. Risk of recurrence becomes prohibitive with BMI of 42 or more" + JJ,
     a="Body mass index should be 42 or less, and preferably less than 40." + OT("P5-07"),
     why="Extra: discrepancy line only (Grabb 40, Janis 42); stem keeps Grabb's value")
_add("4Lv2glDee5", j="Poor nutrition: Preoperative serum albumin levels under 2.0 leads to 10-fold increase in infection. Low serum albumin is the most powerful predictor of 30-day postoperative mortality (cut-off is 3.25 g/dL)" + JJ)
_add("AvNiEoh2Oh", j="Iatrogenic: Failure of laparotomy incisions (in absence of other risk factors, incidence of primary failure rates of laparotomy incisions is 11%)" + JJ,
     a="Between 11% and 23% of laparotomy closures develop an incisional hernia and up to 40% hernia rates are documented in high-risk individuals such as the morbidly obese or abdominal aortic aneurysm patients." + NL)
_add("vMBgyFVhuc", x="[GRABB: usually 5 cm; JANIS: at least 3 to 5 cm]",
     j="Regardless of mesh position, need at least 3 to 5 cm of overlap between material and fascia" + JJ,
     m="Hernias over 3 cm may be amenable to laparoscopic versus open repair with mesh. Allow additional 3 cm of overlap of mesh and posterior rectus sheath." + MM,
     why="Extra: discrepancy line only (Grabb 5 cm, Janis 3 to 5 cm)")
_add("zChvrzEtwl", x="[JANIS: 2 cm per side; REVIEW OF PRS: 2 to 3 cm]",
     j="Advancement for each hemi-abdomen (add 2 cm per side if separation of rectus abdominis muscle from posterior rectus sheath is also performed)" + JJ,
     a="The posterior rectus sheath can also be incised internally (preferably at a site distant from the location of the anterior release) to allow for an extra 2 to 3 cm of advancement" + RP,
     why="Extra: discrepancy line only (in-service 1 to 2 cm on the stem, Janis 2 cm, Review of PRS 2 to 3 cm); same order of magnitude, no review flag")
_add("Rm0UH/zAiJ", a="Abdominal compartment syndrome is defined as a sustained bladder pressure of 20 mmHg or greater with dysfunction of 1 or more organ systems OR a sustained bladder pressure of greater than 25 mmHg without organ dysfunction." + OT("P8-66"))
_add("IJ2i92Fch3", a="Biologic mesh is useful in cases of fascial defects, or inadequate fascia for direct supported closure (e.g., bridging defects) or in contaminated cases. The most likely complication from use of biologic mesh is abdominal bulge" + RP)
_add("5FV2cgjrsZ", a="The arcuate line, located 3 to 6 cm below the umbilicus, delineates the point below which the posterior rectus sheath is absent and is composed of the transversalis fascia and peritoneum." + OT("P5-08"))
_add("IzxaYSEYfb", a="Innervation is via subcostal nerves (from T12) and thoracoabdominal nerves from T7 to T11. These ventral primary rami branches travel between the internal oblique and transverse abdominal muscles. This is the target for the TAP (transverse abdominis plane) block that is used to anesthetize the abdominal wall in select procedures." + OT("P5-11"))
_add("bYrTPJlmff", g="Risk factors for kidney injury include higher baseline serum creatinine, diabetes mellitus, hypertension, American Society of Anesthesiologists score greater than 2, and longer operative time." + G)
_add("aDcoVTy6Hq", g="Several factors place patients undergoing abdominal wall reconstruction at high risk of venous thromboembolism: immobility, increased intra-abdominal pressure, and venous stasis." + G)
_add("VactkpINe5", g="Risk factors for chronic pain development include presence of preoperative pain, presence of pain at 1 month postoperatively, younger age, female sex, and recurrent hernia repair." + G)
_add("ay5HnP/Ta7", a="Omphalocele is the second most common abdominal wall defect. This is characterized by a large defect, greater than 4 cm, and is covered by a membrane of peritoneum. This can contain intestines, as well as liver, spleen, and gonads." + OT("P8-65"))
_add("15m3owOplX", a="Maternal serum and amniotic fluid demonstrates elevated alpha fetoprotein (AFP). Amniotic fluid demonstrates elevated acetylcholinesterase. There is a higher specificity of elevated AFP for gastroschisis compared to omphalocele." + OT("P8-65"))
_add("u3dGr8H2u8", a="Gastroschisis defects placed in a silo bag can typically be reduced over 24 to 72 hours." + OT("P8-65"))
_add("vDkfwoGrrC", a="Unlike gastroschisis, omphalocele has a high rate of associated anomalies, including chromosomal abnormalities and cardiac defects." + OT("P8-65"))
_add("OcILdA+qnN", a="Gastroschisis presents with a defect in the abdominal wall without a membrane covering the extruded intestines." + OT("P8-65"))

# ---- figures and tables for every existing note of the chapter, most relevant first
_ARC = ["O66F2", "O11F1", "RP5", "NT255", "G1"]; _MUS = ["NT253", "NT254", "G1", "O9F1"]; _NRV = ["G1", "NT260", "O7T3", "J3"]
_RISK = ["G3", "JB", "G4", "G8"]; _OPT = ["JB", "G3"]; _SSO = ["G4", "G3"]; _ETI = ["N4", "O9F2"]; _CLOSE = ["O9F3"]
_TAR = ["J3", "O7T3", "O8T4", "G10"]; _MP = ["G8"]; _ACS = ["OTB", "O66T3"]
ASSIGN = {
 # layers, sheath, arcuate line
 "IO%ofi0;Tk": _ARC, "nI)SnIFQ{E": _ARC, "hUGGV1nMHz": _ARC, "kDEMes6A/x": _ARC, "5FV2cgjrsZ": _ARC, "BXAFq/h0wR": _ARC, "Z0gcke+r56": ["O66F2", "RP5", "NT255", "G1"],
 "+vED8iu4gJ": ["G1", "O9F1", "O11F1", "NT254"], "OxWf+0qlem": ["NT253", "G1", "O9F1", "NT255"], "7B6nsPeKiu": ["NT252", "O11F1", "GPTS"],
 # muscles
 "BlswD7_F!D": _MUS, "6[/)rC7nt": _MUS, "umIqDT1DNY": _MUS, "V5GQZh9uBY": _MUS, "Bv8GS9hImL": _MUS, "y46ZzbeCpM": _MUS,
 # nerves
 "KLOui]xU@B": _NRV, "cH!k8?Z^,R": _NRV, "JtA+]MA9#S": _NRV, "Hv1MEFzOmX": _NRV, "Famyuolk7P": _NRV, "Rm4WfS22b/": ["NT260", "G1"], "IzxaYSEYfb": ["G1", "NT260", "O11F1"],
 # vessels and Huger zones
 "A;.dVfN1[%": ["NT258", "NT259", "M3", "G1"], "P6OS6:iu&*": ["NT256", "O66F2", "NT258", "G1"], "i}pmO^,~#:": ["NT258", "M3", "G1"], "r2aKF9IG5/": ["M3", "NT258", "NT256", "G1"],
 "y1KJJ/X7qo": ["M3", "NT258"], "srR7zfNBiO": ["G2", "J1"], "4u65w4Nwxe": ["G2", "J1"], "f6Y+llsGhd": ["J1", "M3", "G2"], "E5XW11WovT": ["J1", "M3", "G2"],
 # hernia, bulge, diastasis
 "Bex>><8&eD": ["N17"], "zpz~(CC,WG": ["N17", "G1"], "h^5vRZSiZb": ["O9F2", "O66F4"], "FQaK0rqEPa": ["O9F2", "N17"], "tuGEI[F,A6": ["N1", "NV2"], "cq)f|7xS=*": ["N1", "NV2"],
 # etiology, incarceration, laparotomy closure
 "JFW4fqBsAk": _ETI, "NI*Rv<k2ca": _ETI, "e&Q1d=E}1D": _ETI, "DdAG.7t9.Q": _ETI, "m<0nJ0QsL>": _ETI, "TRn5Yxpvv2": _ETI, "AvNiEoh2Oh": _ETI, "p%c.P$27;c": _ETI,
 "QzLjChXJR9": ["O9F2", "N4"], "j0[kS=M4p[": ["O9F2", "N4"], "k:UFV/juKO": ["O9F2", "N4"],
 "Or7c_X,9Nw": _CLOSE, "4EiVk2fa8F": _CLOSE, "nJhvTG5NSs": _CLOSE, "l._LABj}|2": ["G10", "G11"],
 # risk stratification, complications, optimization
 "VhAhigBhtn": ["G4", "JB"], "WyRZAZbiJx": ["G4", "N30", "JB"], "5/TTiJKhPk": _RISK, "nAuhas4pUE": _RISK, "s8Q=qens4i": _RISK, "I`}z.X|hnF": _RISK, "TuiIVWAGhk": ["G4", "JB", "G3"],
 "+DKfLksdcf": _OPT, "ZxeIX0UDjk": _OPT, "mEH7DXrl30": _OPT, "uOscNNf7UM": _OPT, "EGek4fzGD7": _OPT, "baOVGQx2Lo": _OPT, "DnLuDXu6nk": _OPT,
 "4Lv2glDee5": _SSO, "/PalfHUo/m": _SSO, "BlgGy0QHIw": _SSO, "JpUyTQ5rt2": _SSO, "sZMhb55OfF": _SSO, "Fu7w4OgYmf": _SSO,
 "aDcoVTy6Hq": ["GVT"], "VactkpINe5": ["GCP"], "bYrTPJlmff": ["GAK"], "xpB7MTodKM": ["GPR"], "TIoGXVyECw": _ACS, "Rm0UH/zAiJ": _ACS, "6o6lD+qhy/": ["O9F3", "N20", "N21"],
 # anterior components separation
 "kAmU2LPefp": ["G5", "M4", "O8T1", "O7T1"], "+wHwTmLzgg": ["G5", "O7T1", "O8T1", "M4"], "QXE1SEC323": ["G5", "M4", "O7T1"], "MOnTsW8m/O": ["N16", "G5", "G2", "O8T1"],
 "Pzfgfz0e5s": ["G6", "G7", "J2", "O8T3", "O9T2", "N9", "N10", "O8T2", "O7T2"], "ieBFyXpT4d": ["G5", "M4"], "zChvrzEtwl": ["RP6", "G5", "M4"], "fbr6b4TFWr": ["J3", "G5", "O8T4"],
 "HHB7KvaGmC": ["G5", "M4"], "ebXG/QoJ1P": ["O65F1", "G5"],
 # posterior components separation
 "Wi7p3ol1Fh": _TAR, "qYiwnpOdl2": ["J3", "O7T3", "O8T4"], "JbFaW8AGJQ": _TAR, "OIzZTO9gR3": _TAR, "r2yYQuKNGO": _TAR,
 # mesh position and fixation
 "nx@aY=dQ:U": ["G10", "J4", "G12"], "k$)[?Gc{Xp": ["G9", "G10"], "qu@{XXun8S": ["G9", "J4"], "LOYIYAdQ=;": ["G11", "J4"], "o2L/XHg@iQ": ["G10", "J4", "O9T4", "N6"],
 "N=6.lwAr$S": ["J4", "G9", "G10"], "eIUulW#Pw|": ["G9", "J4"], "XeCTV/RPI3": ["G9", "J4"], "ApaV1oqbI/": ["G10", "J4", "O9T4", "N6", "N7", "N8"], "rIBMbSNZdP": ["G11", "J4"],
 "Vo2vKaZXY3": ["J5"], "EMrfYUCyZp": ["G12", "J5", "O9F3"], "UWybFO8Tyr": ["G10", "J4"], "vMBgyFVhuc": ["J4", "G9", "G10"], "lkSqtVnQ1c": ["G9", "G10", "N8"], "J55WEr2LNY": ["G9"],
 "DzPGg30esI": ["G10", "J4"], "zVrk1bIMRr": ["G10", "G9", "J4"], "uUjnnU9/1t": ["G10", "O9T4", "J4"], "sDt4yInJkG": ["G12", "J5", "G8"], "YN6x40AwxN": ["G10", "G2"],
 # mesh types and properties
 "E0zHMG:I7o": _MP, "QqFw0=IX&r": _MP, "K`WS1>$^Qg": _MP, "KepzaJZbLu": _MP, "+Cv4J7n191": _MP, "LhK5nNtptI": _MP, "lz6Q0znYxI": _MP, "l8iiE4Gya+": _MP,
 "ZPGj6wzcWC": _MP, "R6kBgYrFOm": _MP, "UnU2VsFxXA": _MP, "CbgU+x49LF": _MP, "FTzKfItqCv": _MP, "IJ2i92Fch3": ["G8", "J5"],
 # skin, soft tissue, flaps, staging
 "iV+PUaDK8l": ["G2", "G6", "N16"], "EYsD7z10rY": ["G2", "N16"], "ANXaHzZVck": ["J120"], "aOgVX05lg3": ["GPTS"], "2EY2fIuzPc": ["GDR"], "bIU9FTyxP4": ["GNP"],
 "q+KXxDgV4L": ["N32", "O11F2", "O10F1", "O10T3", "FT3", "FT2", "FT1", "O11T5", "O11T3", "O11F3", "O11F4"], "j5|Cl4Cx&Z": ["FT1", "FT2", "FT3", "O11F2", "N34"],
 "BZWXiYRVxd": ["O66T2", "O66F3", "N11", "OTB"],
 # desmoid and congenital defects
 "SrE5CdzGHp": ["GD1"], "AyzNQ5abCO": ["GD2"], "s+/wBMGXIJ": ["GD3"], "WP7tzZJg9J": ["GD4"],
 "OcILdA+qnN": ["O65F1", "O65T1"], "ay5HnP/Ta7": ["O65F1", "NV3"], "vDkfwoGrrC": ["O65F1"], "15m3owOplX": ["O65F1"], "u3dGr8H2u8": ["O65T1", "O65F1"],
}
figrun.apply(109, NEW, UPD, K, ASSIGN)
# a generated diagram brings its tag; remove Needs.Figure where a figure is now placed
for _g in ASSIGN:
    pass

FIGSCOPE = ["grabb 109", "janis 62", "neligan V4-13", "flaps 18", "optech P5-07", "optech P5-08", "optech P5-09", "optech P5-10", "optech P5-11", "optech P8-65", "optech P8-66",
            "netter 252", "netter 253", "netter 254", "netter 255", "netter 256", "netter 258", "netter 259", "netter 260"]
FIGUSED = {"grabb9:109:109.1": "109.1.png", "grabb9:109:109.9": "109.9.png", "grabb9:109:109.10": "109.10.png", "grabb9:109:109.11": "109.11.png"}
FIGSKIP = {
 "neligan5_4:V4-13:13.2": "clinical photograph of an open abdominal wound after infected mesh removal, a case course with no sign, marking or step",
 "neligan5_4:V4-13:13.5": "intraoperative case photograph of midline excision and skin flap elevation, no sign, marking or step",
 "neligan5_4:V4-13:13.12": "postoperative result photograph after restoration of domain",
 "neligan5_4:V4-13:13.13": "preoperative case photograph of a wide incisional hernia; its measured finding is the CT of Figure 13.14, which is placed",
 "neligan5_4:V4-13:13.15": "one-year postoperative result photograph",
 "neligan5_4:V4-13:13.18": "one-year postoperative result photograph after posterior component release",
 "neligan5_4:V4-13:13.19": "case photograph of an explanted infected umbilical hernia mesh, no sign or step",
 "neligan5_4:V4-13:13.23": "six-month postoperative result photograph",
 "neligan5_4:V4-13:13.28": "preoperative and two-year postoperative result photographs",
 "optech3:P5-08:1": "case series photographs of one patient's abdominal wall reconstruction, result only",
 "optech3:P5-08:2": "case series photographs of one patient's hernia repair, result only",
 "optech3:P5-08:3": "case series photographs of pelvic reconstruction and donor-site management, result only",
 "optech3:P5-09:T1": "photograph of a midline laparotomy incision with division of the hernia sac, an approach with no sign or measurement",
 "optech3:P5-09:T5": "caption only: the image is absent from the PDF page (redundant soft tissue and pumpkin-teeth umbilicoplasty)",
 "optech3:P5-10:2": "clinical photographs of abdominal wall defects of various etiologies, no sign or step",
 "optech3:P5-10:3": "CT angiogram cross-section of the thigh with no measurement or sign",
 "optech3:P5-10:4": "preoperative and postoperative result photographs of two patients",
 "optech3:P5-11:T1": "intraoperative photograph of Allis clamps marking estimated ALT perforator sites, a harvest step with no anatomic label",
 "optech3:P5-11:T2": "intraoperative photograph of an extra septocutaneous perforator on the vastus lateralis, a variant seen in one case",
 "optech3:P8-66:1": "clinical photographs of four open-abdomen scenarios, no sign or step",
}
TBLSCOPE = [s for s in FIGSCOPE if not s.startswith("netter")]
TBLSKIP = {}
TBLUSED = {}
NOTES += [
 "Run 2026-10-08 under Card Instructions v15: update run (new cards from every resource) combined with the figure rerun, by the user's choice. Text and Extra of existing notes are unchanged except four logged discrepancy lines in Extra (mEH7DXrl30, vMBgyFVhuc, zChvrzEtwl; QXE1SEC323 from the earlier run).",
 "Operative Techniques P8-65 (Gastroschisis and Omphalocele) was in no chapter's scope; it is added to this chapter's scope in figures/chapter_scopes.json and all three of its figures are placed.",
 "Single figures from outside the scope are placed where they show a card's fact: Grabb Fig 1.2 (progressive tension sutures), Janis Fig 120.10 (fleur-de-lis), Review of PRS Figs 12.5 and 12.6, Neligan V2 Fig 28.15 (diastasis plication), Neligan V3 Fig 32.1 (pentalogy of Cantrell), Michigan Figs 49-3 and 49-4. Michigan ch49, Review of PRS ch12 and PRS Essentials ch13 remain in chapter 108's scope.",
 "Review of PRS Figure 12.6 gives unilateral advancement of 4, 8 and 3 cm plus 2 cm with posterior sheath release, which differs from Grabb's 5, 10 and 3 cm on QXE1SEC323; per section 7.0 rule 5 it is not placed on QXE1SEC323 or ieBFyXpT4d, only on zChvrzEtwl (the +2 cm release).",
 "ieBFyXpT4d (least advancement subxiphoid and subcostal, in-service and Review of PRS) and Grabb's numbers (3 cm suprapubic is the smallest) disagree on which region gains least; left as it is, since the in-service keyed answer is subcostal.",
 "Michigan ch49 calls gastroschisis a midline umbilical defect; the in-service rationale (OcILdA+qnN) and Operative Techniques P8-65 call it paraumbilical, more commonly right of midline. The new gastroschisis card follows Operative Techniques; Michigan's sentence was not used.",
 "Janis and PRS Essentials name the Huger zone II branch the superficial circumflex femoral artery; Michigan Figure 49-3 labels it the superficial circumflex iliac artery. The new zone II card clozes only the common femoral origin and leaves the branch name in Extra without the femoral or iliac qualifier.",
 "Janis Box 62.1 prints 'Diabeted mellitus'; it is typed as 'Diabetes mellitus' on the recreated table.",
 "Flaps Table 18.1 lists thigh-based pedicled flaps for epigastric defects; j5|Cl4Cx&Z says the upper abdomen is limited to local tissue and the latissimus. The table is attached and the card is unchanged.",
 "Twelve generated diagrams (tag Generated.Figure::Abdominal.Wall) carry cards no textbook figure fits: four desmoid cards, prerenal indices, AKI, VTE, chronic pain (two cards), drains, incisional NPWT, abdominal binder, and Laplace's law. Every label is copied from the card's own source sentence.",
 "No textbook figure shows a thinned rectus on CT (denervation card) or ACNES; those two cards carry Netter plate 260 and Figure 109.1 at topic level. A published CT figure would be tier 2 and cannot be downloaded from this shell.",
 "Optimization cards (BMI, tobacco, glucose, albumin, antibiotics, skin preparation) carry the VHWG and Kanters risk figures as the wider topic; no textbook has a figure of these thresholds.",
 "No cross-tag namespace exists for Neligan, Operative Techniques, Flaps or Netter, so their figures carry no cross-tag, as in the chapter 6 rerun.",
 "Operative Techniques figures are indexed one to two pages early; they were cropped from the pages where the images sit (for example P5-07 Tech Fig 1 on PDF page 3771).",
 "Flaps Figure 18.2 panel D has a corrupted strip at its lower edge in the PDF itself.",
]
