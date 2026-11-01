#!/usr/bin/env python3
"""Retag the 24 pre-existing flap-design notes from (002) to (004) and enrich
their source columns with Grabb ch4 / Janis ch4 / Michigan ch4 figures and tables.
Reuses each note's real GUID so the writer UPDATES in place, and carries every
existing field verbatim (including ankihub_id)."""

import sqlite3, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_ch004 import (G_F2, G_F5, G_F6, G_F7, G_F8, TBL_MOVE, TBL_Z, TBL_ZM,
                         J_F9, J_F10, J_F11, J_F12, J_F13, J_F14, J_F16,
                         M_F3A, M_F4A, M_F4B, M_F4C, M_F1,
                         GR, JA4, MI4, NR, BR, G, JA, MM, HEADER, clean)

COL = "/tmp/colcheck/collection.anki2"   # WAL-inclusive working copy; real write uses the live path
OLD_TAG = "!!PSU::Resources::Grabbs.Smith::Part.I::(002)_Principles_of_Flap_Design_and_Application"

# Notes outside the (002) set that this run also enriches (no retag; add material only).
# guid -> (grabb, janis, michigan, extra_append, extra_tags)
EXTRA_NOTES = {
 # Cormack and Lamberty fasciocutaneous types - add the in-service examples
 "ltC[j~es~l": ("", "", "", "Example given by the ASPS in-service study guide: sural flap.", (GR, BR)),
 "L&dpg)yI/Z": ("", "", "", "Example given by the ASPS in-service study guide: deep inferior epigastric perforator (DIEP) flap.", (GR, BR)),
 "cO/BO*n]r4": ("", "", "", "Example given by the ASPS in-service study guide: fibula, anterolateral thigh, radial forearm.<br>[CONFLICT: the card states type C has multiple septal perforators; the ASPS in-service study guide describes type C as multiple perforators along the course of the vessel. Verify against Cormack and Lamberty 1984 before relying on either wording.]", (GR, BR, NR)),
 "I2`|9y<@zE": ("", "", "", "Example given by the ASPS in-service study guide: fibula.", (GR, BR)),
}

# guid -> (grabb_col9, janis_col10, michigan_col8, extra_append, extra_tags)
ENRICH = {
 # ---- movement types
 "u|jLcvX1ZX": (G(TBL_MOVE),
                JA("Local flaps: adjacent tissue used to close defects that are large and require significant tension to close."),
                MM("Local flap: shares a side with the defect."), "", (MI4,)),
 "0G09!$y8{": (G(TBL_MOVE), JA(J_F9), MM(M_F3A), "", (MI4,)),
 "hAwIz#>Q^S": (G(TBL_MOVE), JA(J_F11), MM(M_F3A),
                "Michigan: the height of the defect equals one-half to one times the radius of flap curvature.", (MI4,)),
 "yN6`A6oAA~": ("", JA(J_F11), MM(M_F3A), "", (MI4,)),
 "Ex`H-a`+Ye": (G(TBL_MOVE), JA(J_F12), "", "", ()),
 "lI[m8*DIOP": ("", JA(J_F12), "", "", ()),
 "K.tHUhWu|A": ("", JA(J_F12 + "<br>" + J_F13), "",
                "The flap must therefore be designed longer than the defect, or a back-cut may be necessary.", ()),
 # ---- Z-plasty family
 "I8}<tD/T?^": (G(TBL_MOVE), JA(J_F14), MM(M_F4A), "", (MI4,)),
 "c:x/;T<iRL": ("", JA(J_F14), MM(M_F4A),
                "Michigan: the central segment is oriented along the direction of desired lengthening.", (MI4,)),
 "MGl3_,Ll~T": ("", JA(TBL_Z), MM(TBL_ZM + "<br>" + M_F4B), "", (MI4,)),
 "uy8u$ZYQrm": ("", JA(TBL_Z), MM(TBL_ZM + "<br>" + M_F4B), "", (MI4,)),
 "sU]:px=wo,": ("", JA(TBL_Z), MM(TBL_ZM + "<br>" + M_F4B), "", (MI4,)),
 "iD4a`p7He~": ("", JA(TBL_Z), MM(TBL_ZM), "", (MI4,)),
 "Ol~cN~Ip%?": ("", JA(TBL_Z), MM(TBL_ZM),
                "[CONFLICT: Janis Table 4.1 and Michigan Table 4-1 both give 120% for a 90-degree Z-plasty; the ASPS 2024 in-service rationale table gives 125%. Card retains the textbook value of 120%.]",
                (MI4, NR, BR)),
 "JSzad>DTw5": ("", JA(TBL_Z + "<br>" + J_F14), MM(M_F4C),
                "One large Z-plasty is more effective for skin lengthening than multiple Z-plasties in series.", (MI4,)),
 # ---- fascia / blood supply
 "l_G~|S^QYN": (G("Bringing fascia with a flap inherently increases the blood supply, as was discovered by Ponten in 1981.<br>" + G_F5),
                JA("Fasciocutaneous flaps are supplied by the fasciocutaneous plexus. Including the deep fascia is not necessary for flap survival, although some authors advocate its preservation to protect the suprafascial portion of the plexus."),
                "", "", ()),
 # ---- troubleshooting chain
 "n[g>{IE(eA": (G("One of the first actions that can be taken is to release some of the sutures to alleviate pressure."), "",
                MM("If congested, unwrap, release sutures and consider leech therapy."), "", (MI4,)),
 "H3+1_+!ev)": (G("If this is ineffective, it must be decided whether the problem can be fixed by urgently returning to the operating room."), "", "", "", ()),
 "nn+I,bOJ-X": (G("Flaps with large named vessels can be reopened and checked for pedicle kinking."), "", "", "", ()),
 "l?CJ!{Xk>t": (G("Free flaps can be checked for anastomotic issues. For free flaps, arterial issues are almost always a result of issues with the new anastomosis."), "", "", "", ()),
 "IW>uDOVbEY": (G("If all vessels and anastomoses are patent, the venous drainage of the remaining blood supply may be inadequate."),
                JA("Venous insufficiency is the most common cause of flap failure."), "", "", ()),
 "NFDXHWYvNy": (G("The flap can be venously supercharged by hooking up another vein to drain the flap. Alternatively, the flap can be simply allowed to bleed.<br>" + G_F8), "", "", "", ()),
 "tyJM[:%4Ww": (G("Deepithelialization and application of heparin-soaked dressings will promote continued bleeding."), "", "", "", ()),
 "n=|iOXO)|8": (G("The use of medicinal leeches or Hirudo medicinalis will also promote outflow of blood by interrupting the clotting cascade."), "", "", "", ()),
}

def main(out):
    con = sqlite3.connect("file:%s?mode=ro&immutable=1" % COL, uri=True)
    S = chr(31)
    rows, seen = [], set()
    for guid, flds, tags in con.execute("select guid,flds,tags from notes where mid=1743885539698"):
        is_retag = OLD_TAG in tags
        if not is_retag and guid not in EXTRA_NOTES:
            continue
        f = (flds.split(S) + [""] * 11)[:11]
        src = ENRICH if is_retag else EXTRA_NOTES
        gcol, jcol, mcol, extra_add, xtags = src.get(guid, ("", "", "", "", ()))
        # merge, never blanking existing content
        f[5] = f[5] or gcol          # Grabbs and Smith
        f[6] = f[6] or jcol          # Janis Essentials
        f[4] = f[4] or mcol          # Michigan Manual
        if extra_add:
            f[1] = (f[1] + "<br>" + extra_add) if f[1].strip() else extra_add
        tg = [t for t in tags.split() if t]
        tg = [GR if t == OLD_TAG else t for t in tg]
        for t in xtags:
            if t not in tg:
                tg.append(t)
        row = [guid, "!Plastic Surgery", "!Plastic Surgery",
               clean(f[0]), clean(f[1]), clean(f[2]), clean(f[3]),
               clean(f[4]), clean(f[5]), clean(f[6]), clean(f[7]),
               clean(f[8]), clean(f[9]), clean(f[10]),
               " ".join(dict.fromkeys(tg))]
        assert len(row) == 15
        rows.append("\t".join(row)); seen.add(guid)
    missing = (set(ENRICH) | set(EXTRA_NOTES)) - seen
    if missing:
        print("WARNING: enrich guids not found in collection:", missing)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(HEADER); fh.write("\n".join(rows) + "\n")
    return len(rows)

if __name__ == "__main__":
    print("update rows written:", main(sys.argv[1]))
