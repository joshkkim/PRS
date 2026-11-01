import sys, os; sys.path.insert(0, os.path.expanduser("~/mnt/Anki/_ClaudeProject/scripts")); import upd
SOURCES = ["Grabb ch1", "Janis ch3 Sutures and Needles", "Michigan ch2 Surgical Techniques and Wound Management"]
G = " [Grabb Ch. 1]"; J = " [Janis Ch. 3]"; M = " [Michigan Ch. 2]"
XT = dict(j=upd.tag("janis", 3), m=upd.tag("michigan", 2))
def fig(n, cap, w=450): return f'Figure {n}. {cap}<br><img src="GrabbSmith9_ch01_fig{n}.png" style="width: {w}px;">'
F11 = fig("1.1", "Reconstructive ladder demonstrating the concept of planning from simple to complex.", 300)
F13 = fig("1.3", "Relaxed skin tension lines.")
F14 = fig("1.4", "Hide incisions along the junction of esthetic subunits.")
F15 = fig("1.5", "Types of skin closure. A, simple interrupted. B, vertical mattress. C, horizontal mattress. D, running subcuticular. E, half-buried horizontal mattress. F, simple running. G, staples. H, skin tape.", 500)
T31 = ('<b>Table 3.1. Qualities of absorbable sutures.</b><br><table border="1" cellpadding="3" style="border-collapse:collapse;"><tr><th>Suture</th><th>Time to 50% strength</th><th>Configuration</th><th>Reactivity</th></tr>'
       '<tr><td>Fast gut</td><td>5-7 days</td><td>Monofilament</td><td>High</td></tr><tr><td>Plain gut</td><td>7-10 days</td><td>Monofilament</td><td>High</td></tr><tr><td>Chromic gut</td><td>10-14 days</td><td>Monofilament</td><td>High</td></tr>'
       '<tr><td>Poliglecaprone 25 (Monocryl)</td><td>7-10 days</td><td>Monofilament</td><td>Low</td></tr><tr><td>Vicryl Rapide</td><td>5 days</td><td>Braided</td><td>Low</td></tr><tr><td>Vicryl, Polysorb</td><td>2-3 weeks</td><td>Braided</td><td>Low</td></tr>'
       '<tr><td>Polyglyconate (Maxon)</td><td>4 weeks</td><td>Monofilament</td><td>Low</td></tr><tr><td>Polydioxanone (PDS II)</td><td>4 weeks</td><td>Monofilament</td><td>Low</td></tr></table>' + J)
T32 = ('<b>Table 3.2. Qualities of nonabsorbable sutures.</b><br><table border="1" cellpadding="3" style="border-collapse:collapse;"><tr><th>Suture</th><th>Tensile strength</th><th>Configuration</th><th>Reactivity</th></tr>'
       '<tr><td>Silk</td><td>Lost in 1 year</td><td>Braided</td><td>High</td></tr><tr><td>Nylon, monofilament</td><td>81% at 1 year, 72% at 2 years</td><td>Monofilament</td><td>Low</td></tr>'
       '<tr><td>Polypropylene (Prolene)</td><td>Indefinite</td><td>Monofilament</td><td>Low</td></tr><tr><td>Polyester (Mersilene, Ethibond)</td><td>Indefinite</td><td>Braided</td><td>Moderate</td></tr><tr><td>Surgical steel</td><td>Indefinite</td><td>Monofilament or braided</td><td>Low</td></tr></table>' + J)
TWC = ('<b>Table. Classification of surgical wounds (from chapter prose).</b><br><table border="1" cellpadding="3" style="border-collapse:collapse;"><tr><th>Class</th><th>Definition</th><th>Infection risk</th></tr>'
       '<tr><td>I Clean</td><td>Nontraumatic, no entry into respiratory, GI, or GU tracts, no break in sterile technique</td><td>under 2%</td></tr><tr><td>II Clean-contaminated</td><td>Minor breaks in technique, entry into GU, GI, or respiratory tracts without significant spillage</td><td>under 10%</td></tr>'
       '<tr><td>III Contaminated</td><td>Traumatic, gross spillage from GI or GU systems, grossly infected tissue or fluid</td><td>about 20%</td></tr><tr><td>IV Dirty</td><td>Traumatic dirty wound, devitalized tissue, fecal matter, foreign bodies, perforated viscus</td><td>40%</td></tr></table>' + M)
BR = "!!PSU::Board.Recall::Fundamentals"

NEW = [
dict(t="Urine cotinine tests take up to {{c1::10 days}} to result and are checked about 2 weeks before the surgical date.",
     g="Patients with a history of smoking should undergo urine cotinine screening before proceeding with surgery. Urine cotinine tests may take up to 10 days to result and, therefore, should be checked about 2 weeks before the surgical date."+G),
dict(t="A plantar wound without exposed tendon or bone is resurfaced with a {{c1::full-thickness}} skin graft.",
     x="more durable on the weight-bearing surface<br>secondary healing: more scarring and toe contracture",
     g="Plantar wounds without exposed tendons or bones can be resurfaced with a skin graft. In this location, a full-thickness skin graft is preferred because it is more durable on the weight-bearing surface of the foot."+G),
dict(t="Before elective surgery, albumin should ideally be over {{c1::3.8 g/dL}} and prealbumin over {{c2::20 mg/dL}}.",
     g="Ideally, albumin should be greater than 3.8 g/dL and prealbumin greater than 20 mg/dL before surgery. Low levels predict a poor prognosis for wound healing."+G),
dict(t="Sutures on the trunk can usually be removed in {{c1::7 to 10 days}}.",
     g="Sutures on the face can usually be removed in 3 to 5 days and sutures on the body in 7 to 10 days."+G, m="Prompt removal of sutures. Face: 5 to 7 days. Hand/foot: 10 to 14 days. Trunk/breast: 7 to 10 days."+M),
dict(t="Sutures on the hand and foot are removed at {{c1::10 to 14 days}}.",
     m="Prompt removal of sutures. Face: 5 to 7 days. Hand/foot: 10 to 14 days. Trunk/breast: 7 to 10 days."+M),
dict(t="Drains do not prevent {{c1::hematomas}}.", g="Meticulous hemostasis reduces complications, optimizes wound healing, and improves patient safety. Drains do not prevent hematomas."+G),
dict(t="Hemostasis must be achieved at the patient's {{c1::baseline blood pressure}} before closure.",
     g="Hemostasis must be achieved at the patient's baseline blood pressure. Communicate with the anesthesiologist to ensure the patient is normotensive."+G),
dict(t="Adding {{c1::bicarbonate}} to local anesthetic buffers it and reduces injection site pain.",
     g="Use local anesthesia liberally. Add bicarbonate to act as a buffer and reduce injection site pain."+G),
dict(t="Suturing fat strangulates the tissue and does not add {{c1::strength}} to a closure.",
     g="Close wounds in layers by placing sutures in the fascia or dermis. Avoid suturing fat as this strangulates the tissue and does not add strength."+G),
dict(t="Incisions are hidden at the junction of {{c1::esthetic subunits}}, where the eye expects a change in contour.",
     g="Hide incisions by placing them at the junction of esthetic subunits where the eye expects a change in contour (ie, at the junction of the cheek and the nose or along the nasolabial fold)."+G+"<br>"+F14),
dict(t="An infected sternotomy wound needs operative debridement with removal of all {{c1::sternal wires and plates}} before flap reconstruction.",
     x="antibiotics and dressing changes alone: insufficient<br>intraoperative cultures direct antibiotic therapy",
     g="The best course of action is wide operative debridement and irrigation with removal of all sternal wires and plates. Once the wound has been adequately debrided, which may require multiple surgeries, it can be reconstructed with well-vascularized autologous tissue."+G),
dict(t="Risk factors for sternal wound infection are diabetes, obesity, revision surgery, and {{c1::off-midline sternotomy}}.",
     g="Surgical site infections are known complications of median sternotomy. Risk factors include diabetes, obesity, revision surgery, and off midline sternotomy."+G),
dict(t="Tendon reconstruction for a boutonniere deformity is contraindicated when the PIP joint is not {{c1::supple}}.",
     x="therapy and splinting first to restore passive motion",
     g="Tendon reconstructions are contraindicated in cases where the joint is not supple. If the joint is not arthritic, therapy and splinting is needed to restore passive range of motion before surgery can be considered."+G),
# ---- sutures (Janis 3 / Michigan 2)
dict(t="Monocryl retains 50% of its strength at {{c1::7 to 10 days}}.", x="poliglecaprone 25<br>[JANIS: 7 to 10 days; MICHIGAN: 3 weeks]", j=T31, m="Polycaprone glycolide (Monocryl): time to 50% original strength 3 wk, completely absorbed in 3 mo."+M),
dict(t="Vicryl retains 50% of its strength at {{c1::2 to 3 weeks}}.", x="absorbed within 90 days", j=T31, m="Polyglycolic acid (Vicryl): absorbed within 90 d. Braided (synthetic). Time to 50% original strength 2-3 wk. Often used for dermal apposition."+M),
dict(t="PDS retains 50% of its strength at {{c1::4 weeks}}.", x="polydioxanone<br>completely absorbed in 6 months", j=T31, m="Polydioxanone (PDS): completely absorbed in 6 mo. Monofilament (synthetic). Time to 50% original strength 4 wk."+M),
dict(t="Chromic gut retains 50% of its strength at {{c1::10 to 14 days}}.", j=T31, m="Chromic gut: monofilament (natural), 14 d. Often used for palmar hand incisions and does not require removal."+M),
dict(t="Plain gut retains 50% of its strength at {{c1::7 to 10 days}}.", x="[JANIS: plain 7 to 10 days, fast 5 to 7 days; MICHIGAN: 5 to 7 days]", j=T31, m="Plain gut: enzyme mediated hydrolysis in 60 d. Monofilament (natural). Time to 50% original strength 5-7 d."+M),
dict(t="Vicryl Rapide retains 50% of its strength at {{c1::5 days}}.", j=T31),
dict(t="Gut sutures have {{c1::high::low/high}} tissue reactivity.", j=T31),
dict(t="Silk loses its tensile strength in about {{c1::1 year}}.", x="[JANIS: lost in 1 year; MICHIGAN: starts losing strength in 2 years]", j=T32, m="Silk: braided (natural). Starts losing strength in 2 y. Commonly used for vascular ligation, but can be a nidus for infection."+M),
dict(t="Monofilament nylon retains {{c1::81%}} of its tensile strength at 1 year.", x="72% at 2 years", j=T32, m="Nylon has a low coefficient of friction, is minimally reactive, and maintains tensile strength over 2 y."+M),
dict(t="The only natural sutures are {{c1::silk}} and {{c1::gut}}.", m="Synthetic versus natural: silk and gut are the only natural sutures available, the rest are synthetic."+M),
dict(t="Chromic gut is often used for {{c1::palmar hand}} incisions and does not require removal.", m="Chromic gut: often used for palmar hand incisions and does not require removal."+M),
dict(t="Braided polyester suture is commonly used for {{c1::tendon repairs}}.", x="Ethibond<br>minimal loss of strength even after 2 years", m="Braided polyester (Ethibond): minimal breakdown in strength, even after 2 y. Commonly used for tendon repairs."+M),
dict(t="Absorbable sutures that hold strength for {{c1::4 to 6 weeks}} are used for closures under short-term tension such as fascia.",
     j="Absorbable sutures that maintain strength for 4 to 6 weeks are used for closures under short-term tension (e.g., Vicryl or PDS to close fascia and subcutaneous tissue)."+J),
dict(t="{{c1::Reverse cutting}} needles have the sharp edge on the exterior of the curve and are preferable for skin closure.",
     j="Reverse cutting needles: sharp edge on the exterior of the curve; preferable for skin closure."+J),
dict(t="Conventional cutting needles have the sharp edge on the {{c1::interior}} of the curve, a weak point where suture can cut through skin.",
     j="Conventional cutting needles: sharp edge on the interior of the curve that creates a weak point on the tract where suture can cut through skin."+J),
dict(t="USP suture size is based on {{c1::breaking strength}}, not the width of the suture.",
     x="3-0 steel is thinner than 3-0 silk with the same breaking strength",
     j="Diameters are given in #-0 values based on USP breaking strength rating, not the width of the suture. Two different sutures with the same number can have different diameters."+J),
# ---- closure technique and wound classes (Michigan 2)
dict(t="A horizontal mattress suture causes {{c1::more::more/less}} tissue hypoxia than a vertical mattress.",
     m="Vertical/horizontal mattress suture: good for glabrous skin and wounds under tension. Horizontal mattress causes more hypoxia to tissues than vertical mattress."+M, g=F15),
dict(t="Simple interrupted skin sutures are placed {{c1::5 to 7 mm}} apart and {{c2::1 to 2 mm}} from the skin edge.",
     m="Place sutures 5 to 7 mm apart and 1 to 2 mm from the skin edges to allow for appropriate wound closure."+M, g=F15),
dict(t="A permanent subcuticular suture is left in place for {{c1::2 to 3 weeks}}.",
     m="Subcuticular: avoids marks on the external surface of the incision to result in a more favorable scar; left in place for 2 to 3 weeks if permanent suture is used."+M, g=F15),
dict(t="A clean surgical wound carries an infection risk under {{c1::2%}}.", x="class I", m=TWC),
dict(t="A clean-contaminated surgical wound carries an infection risk under {{c1::10%}}.", x="class II", m=TWC),
dict(t="A contaminated surgical wound carries an infection risk of about {{c1::20%}}.", x="class III", m=TWC),
dict(t="A dirty surgical wound carries an infection risk of {{c1::40%}}.", x="class IV", m=TWC),
dict(t="Entry into the GI, GU, or respiratory tract without significant spillage makes a surgical wound class {{c1::II}}.", x="clean-contaminated", m=TWC),
dict(t="Scalp incisions are {{c1::beveled}} to avoid disrupting hair follicles.",
     m="Hair-bearing skin: scalp incisions are typically beveled to allow for hair growth after incision has healed by avoiding disruption of the hair follicles."+M),
dict(t="Excisional and incisional biopsies on an extremity are oriented {{c1::longitudinally}}.",
     x="simplifies later resection and reconstruction, as for sarcoma",
     m="Excisional and incisional biopsies should always be oriented longitudinally in order to prevent later morbidity and complexity if additional resection and reconstruction is required (e.g., sarcoma)."+M),
dict(t="Antibiotic ointment is used for only {{c1::2 to 3 days}} because prolonged use causes a hypersensitivity rash that mimics cellulitis.",
     m="Antibiotic ointments (e.g., Bacitracin) should only be used for 2 to 3 days as patients can develop hypersensitivity and rash that may be mistaken for cellulitis/infection if used for prolonged periods of time."+M),
]
DUP_OK = []

UPD = {
 "kV@ovHe8^s": dict(set=dict(t="Vomiting patients have increased arterial and venous pressures, predisposing to {{c1::wound dehiscence}} and {{c1::bleeding}}."),
                    add=dict(g="Nausea should also be treated aggressively. Venous and arterial pressures are increased in a vomiting patient, which can predispose to wound dehiscence or a bleed."+G),
                    why="Card said pressures are lowered; Grabb states venous and arterial pressures are increased in a vomiting patient."),
 "IJA%$P~T5T": dict(set=dict(t="When injecting local anesthetic, a vasoconstrictor lengthens the {{c1::duration of effect}} and reduces {{c2::blood loss}}."),
                    add=dict(g="Add a vasoconstrictor (epinephrine) to lengthen the duration of effect and reduce blood loss."+G),
                    why="Typo and wording fix ('usage of vasoconstrictors lengths effect time'); same fact and same cloze indices."),
 "P&44b$o46t": dict(add=dict(g="Foreign bodies, biofilm, and infected or devitalized tissues must be removed prior to reconstructive surgery to promote healing."+G)),
 "A_yg6u=Bt=": dict(add=dict(g="Foreign bodies, biofilm, and infected or devitalized tissues must be removed prior to reconstructive surgery to promote healing."+G)),
 "d-q6ck%2*X": dict(add=dict(g="Inadequate debridement significantly increases the risk of reconstructive failure."+G)),
 "xpYj3r*T5e": dict(add=dict(g="Highly contaminated wounds often require multiple trips to the operating room for sharp debridement before they are ready for reconstructive surgery."+G)),
 "OZkSbt?&X.": dict(add=dict(g="Defects should be reconstructed with tissue of the same quality to optimize functional and esthetic outcomes. If no suitable donor site exists, innovative strategies are used to create tissue."+G)),
 "F[Sq#v!xOO": dict(add=dict(g="Tissue expansion is widely used to create additional local tissue through biological and mechanical creep."+G)),
 "jA6,6^/:7Q": dict(add=dict(g="Distraction osteogenesis is used to lengthen, mold, and shape bones in craniofacial and extremity surgery."+G)),
 "mGYIwn?*i7": dict(add=dict(g="Blood supply is critical for tissue viability and healing, and therefore, plastic surgeons are obsessed with vascularity."+G)),
 "Q)Z!+p5=o>": dict(add=dict(g="Appropriate analgesia decreases heart rate and blood pressure, which reduces the risk of hematoma formation."+G)),
 "dr*juq@;Sm": dict(add=dict(g="Insert the needle at 90° to the skin and inject local anesthetic subdermally. Fewer nerve fibers are irritated when the needle is perpendicular."+G)),
 "zPXbpKADP2": dict(add=dict(g="Higher rungs on the ladder correspond to more complex solutions. Apply the simplest option that meets the reconstructive needs."+G+"<br>"+F11)),
 "Szmke00QPB": dict(add=dict(g=F13)),
 "N0o5lNCef5": dict(add=dict(x="[GRABB: 3 to 5 days; MICHIGAN: 5 to 7 days]", g="Sutures on the face can usually be removed in 3 to 5 days and sutures on the body in 7 to 10 days."+G)),
}
NOTES = ["Suture basics from Janis ch3 were already well covered by hand-written cards; only strength-retention numbers, needle geometry and wound classes were added.",
         "Wound-management facts in Michigan ch2 (dressings, ABI, bite organisms, tetanus, bacterial counts) are deferred to the chapter 2 run."]
