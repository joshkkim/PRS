# Tables for the ch 110 figure rerun, PASS 3 (2026-10-28), typed from the page images and checked cell by cell. En dashes written as hyphens.
from ch110_tables import _TB, _tbl, B
def _row(cells, th=False):
    t = "th" if th else "td"
    return "<tr>" + "".join(f"<{t}>{c}</{t}>" if not isinstance(c, tuple) else f'<{t} colspan="{c[1]}">{c[0]}</{t}>' for c in cells) + "</tr>"

# ---------------- Flaps and Reconstructive Surgery 2e, ch 22 (p383, p384)
TF223 = ("<b>Flaps Table 22.3. Mangled Extremity Severity Score (MESS).</b><br>" + _TB
  + _row(["Variable", "Points"], th=True)
  + _row([("<b>Skeletal/soft tissue injury</b>", 2)])
  + _row(["Low energy (stab; simple fracture; civilian GSW)", "1"])
  + _row(["Medium energy (open or multiple fracture, dislocation)", "2"])
  + _row(["High energy (close-range shotgun or military GSW, crush injury)", "3"])
  + _row(["Very high energy (above criteria + gross contamination, soft tissue avulsion)", "4"])
  + _row([("<b>Limb ischemia</b>", 2)])
  + _row(["Pulse reduced or absent but normal perfusion", "1*"])
  + _row(["Pulseless, paresthesias, diminished capillary refill", "2*"])
  + _row(["Cool, paralyzed, insensate, numb", "3*"])
  + _row([("<b>Shock</b>", 2)])
  + _row(["Systolic BP always &gt;90 mmHg", "0"])
  + _row(["Transient hypotension", "1"])
  + _row(["Persistent hypotension", "2"])
  + _row([("<b>Age</b>", 2)])
  + _row(["&lt;30", "0"]) + _row(["30-50", "1"]) + _row(["&gt;50", "2"])
  + "</table><br>*Score doubled for ischemia time &gt;6 h.<br>GSW, gunshot wound; BP, blood pressure.<br>"
  + "<i>(Reproduced from McNamara MG, Heckman JD, Corley FG. Severe open fractures of the lower extremity: a retrospective evaluation of the Mangled Extremity Severity Score (MESS). J Orthop Trauma 1994; 8[2]:81-7.)</i>")

TF224 = _tbl("Flaps Table 22.4. The Nerve Injury/Ischemia/Soft Tissue/Skeletal Injury/Shock/Age (NISSSA) scoring system.",
  ["Type of injury", "Degree of injury", "Points", "Description"], [
  ["Nerve Injury (N)", "Sensate", "0", "No major nerve injury"],
  ["", "Dorsal", "1", "Deep or superficial peroneal nerve, femoral nerve injury"],
  ["", "Plantar partial", "2", "Tibial nerve injury<sup>a</sup>"],
  ["", "Plantar complete", "3", "Sciatic nerve injury<sup>a</sup>"],
  ["Ischemia (I)", "None", "0", "Good to fair pulses, no ischemia"],
  ["", "Mild", "1<sup>b</sup>", "Reduced pulses, prolonged capillary refill, Doppler pulses present"],
  ["", "Moderate", "2<sup>b</sup>", "No pulses, prolonged capillary refill, Doppler pulses present"],
  ["", "Severe", "3<sup>b</sup>", "Pulseless, cool, ischemic, no Doppler pulses"],
  ["Soft tissue/ contamination (S)", "Low", "0", "Minimal to no soft tissue contusion, no contamination (Gustilo type 1)"],
  ["", "Medium", "1", "Moderate soft tissue injury, low-velocity gunshot wound, moderate contamination, minimal crush (Gustilo type II)"],
  ["", "High", "2", "Moderate crush, degloving, high-velocity gunshot wound, moderate soft tissue injury, may require soft tissue flap, considerable contamination"],
  ["", "Severe", "3", "Massive crush, farm injury, severe degloving, severe contamination, requires soft tissue flap (Gustilo type IIIB)"],
  ["Skeletal", "Low energy", "0", "Spiral fracture, oblique fracture, no or minimal displacement"],
  ["", "Medium energy", "1", "Transverse fracture, minimal comminution, small-caliber gunshot wound"],
  ["", "High energy", "2", "Moderate displacement, moderate comminution, high-velocity gunshot wound, butterfly fragments"],
  ["Shock (S)", "Normotensive", "0", "Blood pressure normal, always &gt;90 mmHg systolic"],
  ["", "Transient hypotension", "1", "Transient hypotension in field or emergency center"],
  ["", "Persistent hypotension", "2", "Persistent hypotension despite fluids"],
  ["Age (A)", "Young", "0", "&lt;30 years"],
  ["", "Middle", "1", "30-50 years"],
  ["", "Old", "2", "&gt;50 years"]],
  foot="Total score = (N + I + S + S + S + A).<br><sup>a</sup>Nerve injury as assessed primarily in the emergency room. <sup>b</sup>Score doubles with ischemia &gt;6 h.")

# ---------------- Review of PRS ch 14 (p155)
TR141 = ("<b>Review of PRS Table 14.1. Classification of open fractures.</b><br>" + _TB
  + _row(["Wound Size", "Contamination", "Bone Injury", "Soft-Tissue Injury"], th=True)
  + _row(["1. 1 cm", "Clean", "Simple", "Minimal"])
  + _row(["2. &gt;1 cm", "Moderate", "Moderate, some comminution", "Moderate, some muscle crushing"])
  + _row([("3. The following injuries are automatically graded as type 3 injuries:<br>" + "<br>".join(B + s for s in ["Segmental fracture", "Severely contaminated wounds (e.g., farmyard injuries)", "Shotgun wounds", "High-velocity gunshot wounds"]), 4)])
  + _row(["3a. Usually &gt;10 cm", "High", "Usually severe", "Usually severe, but bone coverage possible"])
  + _row(["3b. Usually &gt;10 cm", "High", "Usually severe", "Bone coverage impossible, requires soft-tissue reconstruction"])
  + _row(["3c. Usually &gt;10 cm", "High", "Usually severe", "As 3b, with vascular injury requiring repair"])
  + "</table><br>(Reprinted from McGrath L, Royston S. Fractures of the tibial shaft (including acute compartment syndrome). <i>Surgery.</i> 2003;21[9]:231-235.)"
  + "<br>[VERIFY: type 1 wound size is printed as '1 cm'; Janis and Grabb give less than 1 cm]")
TR142 = _tbl("Review of PRS Table 14.2. Byrd classification of lower extremity fractures.", ["Type", "Energy", "Fracture", "Soft Tissue"], [
  ["I", "Low", "Spiral or oblique", "Clean wound, &lt;2 cm"],
  ["II", "Moderate", "Comminuted or displaced", "&gt;2 cm laceration, moderate muscle contusion"],
  ["III", "High", "Severely displaced and comminuted or bony defect", "Extensive skin loss and devitalized muscle"],
  ["IV", "Extreme", "Severely displaced and comminuted or bony defect", "Extensive skin loss and devitalized muscle with degloving, crush, and/or vascular injury"]])

# ---------------- PRS Essentials ch 16 (p131; the table is a raster image, checked by eye)
TP161 = _tbl("PRS Essentials Table 1. Gustilo classification of open fractures of the lower leg.", [], [
  ["Type I", "Open tibial fracture with a wound less than one centimeter"],
  ["Type II", "Open tibial fracture with a wound greater than one centimeter, without extensive soft tissue damage"],
  ["Type IIIA", "Open tibial fracture with adequate soft-tissue coverage despite extensive laceration or flaps, or high-energy injury accompanied by any size wound"],
  ["Type IIIB", "Open tibial fracture, extensive soft-tissue loss with periosteal stripping and bone exposure"],
  ["Type IIIC", "Open tibial fracture with arterial injury requiring repair"]])
