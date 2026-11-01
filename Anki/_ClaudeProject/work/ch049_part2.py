# ---- assignment: every chapter note, most relevant figure or table first
_RAD = ["G491", "N22_11", "N22_7", "N4_3"]
_BBL = ["G614", "G6111", "GT611"]
_ASC = ["N42_23", "N20_3"]
_WET = ["GT751", "O32_T1", "J1071", "N22_1"]
_ZONES = ["N4_1", "F7_7"]
_POST = ["NT162", "N4_16"]
_PALF = ["F7_1", "F7_2", "F7_3", "F7_4", "F7_5", "F7_6"]
_PERI = ["O38_T8", "O38_T9", "O38_T7", "O36_3", "O36_T1", "O36_T2", "O36_6", "O38_2", "O38_1", "O38_T10", "O38_4", "O38_5", "O38_6", "O36_7", "N13_14"]
_BRAVA = ["N4_8", "N22_15", "F7_14", "N4_17", "F7_11"]
_FAC_ART = ["N13_14", "O71_3"]
ASSIGN = {
 # definition, general outcome, retention
 "f1Wio2wshn": ["O32_T2", "N4_1", "GT491"], "5JC8sruI/e": ["N4_7", "N4_4", "N4_1"], "KpJPPWgt0l": ["N4_1", "GT491"],
 "DkgEctjn/4": ["N4_5", "N20_3", "GT491"], "zgA0hSp2he": ["N4_7", "N4_4"], "QDfv+bGnTg": ["N4_1", "N4_7", "GT492"],
 "m2Ka8SXEv9": ["N4_7", "N4_1", "GT492"], "HccC8XHxqH": ["N4_18", "N4_7", "G491"], "1yhGalm+b8": ["N4_7", "N4_4", "N4_18"],
 "iDfCueVOfj": ["N4_7", "N4_4", "F7_7"], "0jZHi18bkd": ["N4_13", "O38_T6", "N4_6"],
 # history and landmark papers
 "YOWu03tk0+": ["G491"], "tCVHE33mkN": ["J1071", "O38_T1"], "KIgWJvwNA2": ["J1071", "N22_1"], "OUnirW896G": ["J1075", "N22_5", "O38_T2"],
 "kjDWYSce7P": ["GT751", "O32_T1", "J1071"], "YhlFDK5MlQ": ["N4_5", "F7_6", "N20_3"], "lXmjxlZgbM": ["G491", "N22_11", "N42_23"],
 "pqiGU6CzQE": ["F7_9", "N22_5", "N4_11"], "RjK8tSkYtS": ["N4_6", "N22_2", "N4_11"],
 # graft components, adipose biology
 "zS4aMHBUxb": ["N4_1", "N4_4"], "MQ7vnMJe4A": ["N4_12", "N42_23", "N20_3"], "Ns1HKNO4Pt": ["N4_1", "N4_12"],
 "rbBtXP96Zw": ["N42_23", "N22_5", "N4_11"], "JijmYMQciz": ["N252_1", "N42_23"], "m4xQRV5DdH": ["N42_23", "N20_3"],
 "blEY/EWSXR": ["N252_1"], "NGXLygOAro": ["N252_1"], "LL7HGiAkw1": ["N252_1"],
 # adipose-derived stem cells and additives
 "IJK+HBwiSl": _ASC, "OE5HYAs7sm": _ASC, "2KhHgXNsdO": ["N42_23", "N20_3", "F7_6"], "VZ13d/ev2s": _ASC, "c/QpmT4Btq": _ASC,
 "PkMqQIQNZK": ["N42_23", "N22_5", "N4_12"], "Gx7i06u1HD": ["N42_23", "N22_5", "N4_12"], "noCKeou+vy": ["N20_3", "N42_23"],
 "zfgByaxrc8": _ASC, "yCO4/realn": _ASC, "rIEoJmaVMu": ["N20_3", "N42_23"], "Myz5cskVQN": _ASC,
 "ZcTtOKUFHd": ["N42_23", "N4_6"], "sE3DFgHMu6": ["N42_23", "N4_6"], "v5W5TKL0SL": ["N42_23", "N4_6"], "/q/kGzqvAN": ["N42_23", "N4_6"],
 "DG2TfqK6LN": ["N4_6", "N42_23"], "XfJS8QGmLc": ["N4_10", "F7_8", "N22_1"], "poAJoZwpZq": ["N4_10", "N4_1"],
 # indications
 "Y9B14WyzJr": ["GT491", "N16_1", "N16_5", "G491", "N42_1"], "c8gAsV1M7K": ["GT491", "F7_5", "F7_6", "N22_11"],
 "2vZ+BkE7/L": ["GT491", "N27_2"], "Wls9vN0u/e": ["N16_5", "GT491"], "MSAQuTFujI": ["N42_2", "N42_1", "F7_3", "F7_4", "O57_T1"],
 "jWRW8qbpC/": ["G491", "G733", "N22_11", "F7_11", "F7_12", "GT491"], "PVPRj98nXR": ["N16_1", "N16_2", "N16_6", "N22_7", "GT491"],
 "btYW/ytxOz": ["GT491", "N27_2"], "gCeHVwOWVE": ["N16_1", "N16_4"], "fshr/wVb1L": ["N16_4", "N16_1"],
 # patient selection
 "iNs3WHRGH8": ["N4_10", "O38_3"], "hEjeIYV/E1": ["O38_3", "N4_10"], "Vp3UhlgfLs": ["N4_10", "O38_3"], "dH5NBdK+O+": ["N4_1", "N4_7"],
 # anesthesia and donor site
 "z+WjDZEzUj": ["O38_3", "N4_10"], "s4kdnkuOhW": ["O38_3", "J1071", "N4_10"], "bBbBs8kgN6": ["N4_10", "O38_3", "J1071"],
 "/dr7DwolnW": ["O38_3", "J1071"], "xOneBMgse8": ["O38_3", "N42_23"], "xXRkar5fCT": ["G751", "J1073", "N252_2"],
 # wetting solutions
 "bnMwphSa/D": _WET, "ybJ5sZMvyr": _WET, "tixUvpQeJY": _WET, "6yr9AJW/yX": _WET, "hAwom+XrzG": _WET,
 "3V9vyCSqqv": _WET, "hZj6KnqAF7": _WET, "u8OIGZUZf6": ["O32_T1", "GT751"], "UIa9W1xk0t": _WET,
 "ZySrO0e0sJ": ["O32_T1", "GT751"], "u3iq7TV20j": _WET,
 # harvest
 "kfPutshwgO": ["O38_T1", "J1075", "O32_T1"], "Lh5CNGOVmQ": ["O38_T1", "F7_8"], "U9VOPwfoaj": ["O38_T1", "F7_8"], "DSPH99wx5W": ["O38_T1", "F7_8"],
 "a2JcA1wds3": ["O38_T1", "F7_8", "N4_10"], "Dsc0k3kzXy": ["J1075", "O38_T1", "O15_T1"], "IGiS/BQ+su": ["O15_T1", "O38_T1"],
 "E9w3bwiuEC": ["O32_T1", "O15_T1"], "vZsnvldp4A": ["N22_1", "N4_10", "F7_8"], "YsbQ5ZrY/v": ["F7_8", "N4_10"],
 "oxmdz83Z4F": ["N4_10", "F7_8", "N22_1"], "q42WklsCpe": ["O38_T3", "N22_5"], "IXJSc5sX7L": ["N22_1", "O32_T1"],
 "L8vszm7NGX": ["N22_1", "O38_T1"], "w+wX+l/8Vx": ["O38_T1", "F7_8"],
 # donor site complications
 "zIQAXa7Sm/": ["J1073", "G751", "N252_2"], "LUiDNZWh+n": ["J1073", "G751", "N252_1", "O32_T1", "GT492"], "SVnWo14xR+": ["GT492", "J1073", "O32_T1"],
 # processing
 "0CH8Oze56P": ["O38_T3", "O15_T2", "N22_5"], "InnJ68fRPy": ["N22_1", "N22_2", "N22_5", "N22_6", "N26_19"], "FWNkrRr2s3": ["N26_19", "N22_1", "N22_5"],
 "/RODWF7nF6": ["N22_5", "O38_T2", "O15_T2"], "tvNhUdD6Vz": ["O38_T3", "O15_T2", "N22_5"], "LkMPssoJIp": ["O38_T3", "N4_12"],
 "Z+Aj4mHiNP": ["N22_5", "O38_T2"], "iO2wuJnxd6": ["O38_T5", "O15_T2", "N22_3"], "TdKA5Vr4up": ["N22_6", "N22_2"], "/QrhWq9Ce1": ["N22_6"],
 "jHhkVUwgi+": ["N4_12", "N4_11", "N26_19"], "MfzTo54rEc": ["N22_1", "N4_12"], "XspoDBEpQt": ["N22_2", "N22_1"], "YxAco/+3Kb": ["N22_1"],
 "mlIGarbS/W": ["N22_3", "O38_T5"], "QtPU7sHM9d": ["N22_3"], "4jgB5jtQYA": ["N22_3"], "fl9eHr2TVX": ["N22_3"],
 "IIsO+Wk/pH": ["N4_11", "N22_6"], "ZWv4LxuRPB": ["N16_4", "N4_11"],
 # recipient site preparation and external expansion
 "IahANckvRq": ["N4_8", "N4_3"], "rVJy874txr": ["N4_8", "F7_6", "N4_5"], "Po37HvKjSO": ["F7_6", "N4_5", "F7_1"],
 "AczKoSwV6h": _BRAVA, "Lt1lJE71E2": ["N4_8", "N4_3"], "CA8yNddctq": ["N4_8", "N22_15"], "wML3ZEty8j": _BRAVA,
 # engraftment
 "2f4eE6tPiu": _ZONES, "4KBhtNbmjG": _ZONES, "G0TTG5bqrq": _ZONES, "MWqfzxiGOI": _ZONES, "8j9h+G/2uF": _ZONES,
 "mBJ4SmwlJC": ["N4_1", "N4_2", "F7_7"], "FbSEerUhos": ["N4_1", "N4_2"], "NcusY9nWyj": ["N4_1", "N4_4"], "PnVqjoUr36": ["N4_1"],
 "sW2fdgQZtx": ["F7_7", "N4_1", "N4_13"], "O3dMJLt3WW": ["N4_13", "N4_2", "N4_4"], "A5CtgxUj+j": ["N4_3", "N4_7", "F7_7"],
 "ldYAvulOMK": ["N4_2", "N4_13"], "wjHqA4DfCW": ["N4_1", "N4_4", "F7_7"], "bQUR3FahAx": ["N4_2", "N4_1", "O32_T2"],
 "MFdYaAsEDP": ["N4_2", "O38_T6"], "9XCbDwaEpi": ["N4_13", "O32_T2", "N4_14"],
 # injection technique
 "pzPXB8fnSk": ["J1075", "O15_T3", "NT161"], "0Bvl3G8Apy": ["J1075", "NT161"], "ZNIb7JO1Zm": ["J1075", "NT161"], "f/i977QKBq": ["J1075", "NT161"],
 "6v1M6h47pM": ["NT161", "J1075"], "mnqsNk7KJv": ["O32_T2", "N4_13"], "xa28Ul2pMg": ["N22_4", "N4_13"], "Q2u2SH9bQP": ["O32_T2", "N4_2"],
 "01qkLzLxYF": ["O15_T3", "J1075", "NT161"], "ARkoDYv9zV": ["N4_13", "N22_4", "O15_T3"], "sbtchZO2qk": ["N4_13", "N22_4"],
 "VA/MEnVxNy": ["N4_3", "N4_13"], "HUT1hF55kX": ["N22_1", "N22_4", "N22_3"], "OB/Tj3Eg37": ["N22_3", "N22_4", "F7_8"],
 "oiljgeBc5o": ["O32_T2", "N4_3"],
 # face
 "FXp2VbKz9Y": ["N16_4", "NT161"], "8toX+IaPbn": ["N16_1", "N16_2"], "Q/+pm4nebl": ["N16_3", "N16_2"],
 "lCa4a5Ji9/": ["N99_1", "O15_T4", "O15_1", "GT491"], "Oh6g1QFjcQ": ["N99_1", "O15_T4", "O15_1"], "63qOFxz7zF": ["N99_1", "O15_1"],
 "jJ0nBoIl1x": ["N16_4"], "u1iN8dTMrz": _PERI, "n2MtjztKZ/": ["O36_7"], "hxqI9VG4dQ": ["O15_T5", "O15_1", "O15_T4", "N99_1"],
 "qsY5I+95gE": ["N16_6", "N27_2"], "5CAomZFMp5": ["N16_6", "N27_2"], "2527A4TTpZ": ["N16_6", "N27_2"], "mYOQdkjOuc": ["N16_6", "N27_2"],
 "jghoLcvDiQ": ["N219_5"], "pGOBoHwnIr": ["N22_4"],
 # breast
 "IzZEPPveFu": ["N4_14", "N4_17", "N4_18", "N4_15", "F7_15"], "sTc/9MEdxH": ["N4_17", "N4_18", "N4_15", "F7_15"],
 "I9zaLYYw9V": ["O33_T5", "N4_9"], "jWMTh0/PdG": ["O33_T5", "N22_11"],
 "u3pKhzODQl": ["N22_12", "N22_13", "N22_14", "N4_9", "N4_19"], "+U2CbvqdlS": ["N22_12", "N4_9"],
 # irradiated tissue
 "xsYtTwkXop": ["G491", "N22_11"], "1hxYFDyIQn": _RAD, "ip4cMindc3": ["G491", "N22_11", "N22_7", "N22_9", "N22_10"],
 "8mXSYwDk0z": _RAD, "PidqoMyW6o": ["N22_7", "N22_8", "N22_9", "N22_10", "G491"], "A94wVB4LPD": ["N4_3", "G491"],
 # scar release, PALF, Dupuytren
 "SCxTpTklgB": ["F7_6", "N4_5", "F7_5"], "Ub2+6pcaAy": _PALF, "g3TIg4lTgQ": ["F7_3", "F7_4", "O57_T1"], "5FcwKQ5fw+": ["F7_6", "N4_5", "O32_T2"],
 # recipient complications
 "f1UDvzCgJO": ["GT492", "N9_21", "N4_1"], "TY1gjcf4s0": ["GT492", "N4_1", "N9_21"], "h/KqGAEIUM": ["N9_21", "GT492"],
 "D50EDBbjO4": ["N9_21", "N4_17"], "LGEa7QcGjW": ["N9_21", "N22_11", "N22_12"], "SWIGH0gqpR": ["N9_21", "N22_11", "N22_12"],
 "RpT1/u3bU2": ["N9_21", "GT492"], "FgHGvJKbCp": ["GT492", "N4_7"], "6hHvu6eIqH": ["N9_21", "N4_18"], "EyPKyahZCf": ["N9_21"],
 "ZjLuziM1Gk": ["N9_21", "N4_17"],
 "/vtx39ZoJL": ["N13_14", "O71_3", "GT492", "GT611"], "eZPbYNo0t7": ["O71_3", "G614", "N13_14"], "j+Z4ZHT1Mp": _FAC_ART,
 "oDuWplOKfn": ["N13_14", "O15_T3", "J1075"], "lGm9nwU7xl": ["GT492", "O71_3"],
 # postoperative care
 "rIdztKi24a": _POST, "INdlJjCc4O": _POST, "fcxQ+3mpo/": _POST, "58aUsh5u4P": ["NT162", "N16_4"], "+rSoATxRi8": _POST,
 "wfEMN6ej4f": ["N22_9", "N22_10", "N16_4"],
 # gluteal fat grafting and fat embolism
 "tKzRuZaOVJ": _BBL, "oEdEp15XrC": ["G6111", "G614", "GT611"], "P00LAHSyhj": ["G614", "GT611"], "+/9PUTAsqg": _BBL,
 "36zpcMgB99": ["GT611", "G6111", "G614"], "PJ+/xBSSji": ["GT611", "G614"], "7rxxODJENw": ["G614", "GT611"],
 "jxnfF9/d2e": ["G614", "GT611"], "hWOF4L0nBz": ["G614"], "YZ5DbrpdXj": ["G614", "GT611"],
 "kXGi/W/J0c": ["G6111", "GT611", "G614"], "jSR7QUuRxs": ["G614", "G6111"],
 # coding
 "SN/6ejV9hV": ["O32_T1", "O32_T2"],
 # eyelid anatomy figures of the newly scoped Operative Techniques P1-36, placed on the eyelid cards of other chapters
 "TassECxeJ5": ["O36_1", "O36_4"], "H0:xnY3y+P": ["O36_5", "O36_1"], "E-Yy*XCC4=": ["O36_2"], "jCvv]LU8BD": ["O36_2"],
}
figrun.apply(49, NEW, UPD, K, ASSIGN)
FIGSCOPE = ["grabb 49", "janis 107", "michigan 9", "neligan V1-22", "neligan V2-16", "neligan V5-4", "optech P1-15", "optech P4-32", "optech P4-33",
            "optech P1-36", "optech P1-38", "flaps 7"]
TBLSCOPE = list(FIGSCOPE)
FIGUSED = {
 "optech3:P4-33:T1": "Neligan_V1_chV1-22_fig22.1.png",   # Operative Techniques reprints Neligan Fig 22.1 and 22.3 as Tech Fig 1
 "optech3:P4-33:T2": "Neligan_V1_chV1-22_fig22.4.png",   # reprint of Neligan Fig 22.4
 "optech3:P4-33:T3": "Neligan_V1_chV1-22_fig22.11.png",  # reprint of Neligan Fig 22.11
 "optech3:P4-33:T4": "Neligan_V1_chV1-22_fig22.12.png",  # reprint of Neligan Fig 22.12 (A–C) and 22.14 (D–F)
}
FIGSKIP = {
 "janis3:107:107.2": "caption only: the PDF has the caption of the 15 cm harvesting cannula and a blank space, no image to place",
 "janis3:107:107.4": "caption only: the PDF has the caption of the three centrifugation layers and a blank space, no image to place (the layers are shown by Operative Techniques P1-38 Tech Fig 3 and P1-15 Tech Fig 2)",
 "flaps2:7:7.13": "caption only: the PDF has the panel letters and caption of a RAFT breast case and no photographs",
 "optech3:P1-38:T4": "photograph of a syringe rack used to hold syringes during fat processing; equipment set-up, no finding, sign or step",
}
TBLUSED = {}
TBLSKIP = {
 "michigan2:9:tbl9.1": "laboratory recipe of adipogenic culture medium (FBS, insulin, dexamethasone, indomethacin, IBMX concentrations for mouse and human ASCs); no clinical threshold or decision",
}
NOTES += [
 "Figure rerun 2026-10-10 under Card Instructions v15, figures and tables only: no new cards, no Text or Extra change. Every one of the 223 chapter notes now carries at least one image.",
 "Scope: Grabb 49, Janis 107, Michigan 9, Neligan V1 22, V2 16, V5 4, Operative Techniques P1-15, P4-32, P4-33, Flaps 7 (as proposed in chapter_scopes.json), plus Operative Techniques P1-36 and P1-38 (periorbital fat grafting), added to the scope at the user's request this run. No Netter plates this run (user decision: fat grafting has no single region).",
 "Michigan 9 has no figures. Janis 107.2 and 107.4 and Flaps 7.13 have a caption and no image in the PDF. Flaps 7.11 and 7.12 are only partly present in the PDF (7.11 panels A–E, 7.12 panel E, the RAFT diagram); the captions on the cards are cut to the panels shown.",
 "Flaps Figure 7.10 (14G grafting cannula on a 3 mL syringe) is the same photograph as Neligan V5 Figure 4.14, which is placed; Flaps 7.10 is not in the figure index and is not placed a second time. Operative Techniques P4-33 Tech Figs 1 to 4 are reprints of Neligan V1 Figures 22.1, 22.3, 22.4, 22.11, 22.12 and 22.14 and are recorded in FIGUSED.",
 "Figures outside the scope placed because they show a card's fact: Grabb Fig 61.4 (gluteal vessels and danger triangle), Fig 61.11 (ultrasound of the deep subcutaneous plane), Table 61.1 (techniques to minimize fat embolism) on the gluteal fat grafting and embolism cards (user decision: place only what fits, keep Grabb 61, Neligan V2-35.3 and Janis 123 out of this scope); Grabb Fig 75.1 (zones of adherence, already in the collection) and Table 75.1 (wetting solution techniques); Grabb Fig 73.3 (Grolleau tuberous breast); Neligan V2 25.2.1, 25.2.2, 9.9.1, 13.14; V3 26.19, 27.2, 21.9.5; V5 9.21; V1 20.3; V6 42.1, 42.2, 42.23; Operative Techniques P6-57 Tech Fig 1 and P8-71 Fig 3. No Grabb 61, 73 or 75 chapter tag was added for these, so the notes stay out of those chapters' counts.",
 "The eyelid anatomy figures of the newly scoped Operative Techniques P1-36 (Figs 1, 2, 4, 5) have no fat grafting card; they are placed on the existing eyelid cards of the orbital fracture chapter: TassECxeJ5 (orbital septum scarring and ectropion), H0:xnY3y+P (ectropion), E-Yy*XCC4= and jCvv]LU8BD (lateral canthotomy). The collection has no card on the levator aponeurosis, arcus marginalis or lower lid laxity tests (a card gap for the blepharoplasty chapter, not filled here).",
 "Topic-level figures only (no textbook shows the fact itself, and none of these is in a §7.0 rule 4 category): the adipocyte receptor cards carry Neligan V2 Fig 25.2.1 (layers of subcutaneous fat); the ASC marker, secretion and additive cards carry Neligan V6 Fig 42.23 (ADSC isolation) and V1 Fig 20.3 (MSC differentiation, which shows PPAR-γ for adipogenesis); the history cards carry the figure of the technique they name; the CPT code card carries the Operative Techniques harvest and injection drawings; the calf augmentation card carries Neligan V1 Fig 22.4 (large-volume injection cannula); lipoid meningitis carries Table 49.2 and the facial arteries.",
 "Discrepancies recorded, not changed (a correction belongs to an update run): Grabb Table 75.1 gives wet 200-300 mL/area, superwet 1:1 and tumescent 2-3:1 with dry blood loss about 20-40%, which matches the in-service values already in the Extra of bnMwphSa/D and ybJ5sZMvyr and differs from the Grabb 49 text (wet 1:1, superwet 3:1); tixUvpQeJY states dry-technique blood loss up to 45% (in-service rationale) against the table's 20-40%. Neligan V1 Fig 22.5 gives 1200 g at 3000 rpm for 3 minutes for the Coleman centrifuge, against Grabb's 3000 rpm for 2 minutes, about 1286 g (/RODWF7nF6 already records the Grabb, Janis and Michigan values).",
 "Tables are typed from the page images and keep the book's characters, including en dashes, ° and comparison symbols (Grabb Table 61.1 '>4 mm', '>200 mL'; Table 75.1 '~20-40'). Printed oddities kept as printed: Grabb Table 49.1 'Treacher Collin syndrome'; Neligan V2 Table 16.2 'clearence'.",
 "The Table 49.1 already on Y9B14WyzJr and c8gAsV1M7K (from an earlier run) is abridged (row 3 shortened, 'Treacher Collins' for the book's 'Treacher Collin'); resource fields are only appended to in a rerun, so that copy is unchanged and the complete page version is placed on the other notes. The Table 49.2 already on f1UDvzCgJO and SVnWo14xR+ matches the page apart from header capitals and is left as it is.",
 "The figures of Neligan V1 22.7 to 22.10 (head and neck cancer reconstruction with fat after radiation) and the periorbital case photographs of Operative Techniques P1-38 Figs 4 to 6 and P1-36 Fig 7 are case results; they are placed on the irradiated-tissue and periorbital cards they illustrate rather than omitted.",
]
