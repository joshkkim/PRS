
# ======================= v15 update run, pass 1 (2026-10-13): every resource, figures and tables, text corrections =======================
import json as _json, figrun, re as _re
SOURCES += ["Update run 2026-10-13 (v15), pass 1: Grabb ch80, Janis ch95, Michigan ch48 and ch52, Neligan V6 ch15, Green's ch2 and ch52, Review of PRS ch22 and Operative Techniques P6-04 read in full",
            "Netter plates 451 and 453; ASPS in-service Hand deck rationale for the gouty tophus card",
            "Green's ch3 (chronic and atypical infections: mycobacterial, fungal, viral, Hansen disease) is pass 2"]
G = " [Grabb Ch. 80]"; JJ = " [Janis Ch. 95]"; M48 = " [Michigan Ch. 48]"; M52 = " [Michigan Ch. 52]"; NL = " [Neligan V6 Ch. 15]"
GR2 = " [Green's Ch. 2]"; GR52 = " [Green's Ch. 52]"; RP = " [Review of PRS Ch. 22]"; OT = " [Operative Techniques Ch. P6-04]"
TJ = upd.tag("janis", 95); TM48 = upd.tag("michigan", 48); TM52 = upd.tag("michigan", 52)
TG2 = upd.tag("greens", 2); TG52 = upd.tag("greens", 52); TRP = upd.tag("review", 22)
NR = "!!PSU::Needs.Review::Hand"; NFIG = "!!PSU::Needs.Figure::Hand"
_TB = '<table border="1" cellpadding="3" style="border-collapse:collapse;">'
def _row(cells, th=False):
    t = "th" if th else "td"
    return "<tr>" + "".join(f"<{t}>{c}</{t}>" for c in cells) + "</tr>"
def _tbl(cap, head, rows, foot=""):
    return f"<b>{cap}</b><br>" + _TB + _row(head, True) + "".join(_row(r) for r in rows) + "</table>" + (f"<br>{foot}" if foot else "")
def _fig(cap, file, w=450): return f'{cap}<br><img src="{file}" style="width: {w}px;">'
B = "<br>"

# ---------------------------------------------------------------- tables (typed from the page images, cell for cell)
C = "[…]"
T801 = _tbl("Table 80.1. Clinical Features of Infections Within the Subfascial Hand Compartments.",
 ["Compartment", "Boundaries", "Clinical Manifestations", "Treatment Considerations"], [
 ["Thenar", "Deep: adductor pollicis fascia<br>Superficial: index finger tendon sheath and volar fascia<br>Radial: adductor insertion onto thumb proximal phalanx<br>Ulnar: vertical midvolar septum",
  "Pain exacerbated by opposition or thumb flexion<br>Thenar swelling<br>Abduction posturing of the thumb metacarpal<br>Flexion posturing of the thumb interphalangeal joint",
  f"Advanced infections may requi{C} volar an{C} dorsal incisions"],
 ["Midpalmar space", "Deep: interosseous fascia of the 2nd and 3rd lumbrical and middle and ring finger metacarpals<br>Superficial: middle finger, ring finger, and small finger tendon sheaths<br>Radial: vertical midpalmar septum<br>Ulnar: hypothenar septum",
  "Loss of palmar concavity between the thenar and hypothenar eminences<br>Pain with passive or active movement of the middle, ring, and small fingers<br>May present with robust dorsal swelling that distracts from the palmar process<br>Rigid, flexion posturing of the index &gt; middle &gt; ring &gt; small finger",
  f"Transverse incisions{C} the dist{C} palmar crease<br>Longitudinal incision overlying th{C} distal palma{C} third we{C} space"],
 ["Hypothenar", "Deep: hypothenar muscle fascia and periosteum of small finger metacarpal<br>Superficial: fascia of superficial hypothenar muscles<br>Radial: hypothenar septum<br>Ulnar: hypothenar muscle/fascia",
  "Painful swelling of the hypothenar region<br>Tend to be more localized infections", f"Avoid injury{C} neurovascul{C} bundle"],
 ["Dorsal subaponeurotic space", "Superficial: extensor tendons and fascia<br>Deep: metacarpals and interosseous fascia",
  "Profound dorsal hand swelling<br>Difficult to distinguish from subcutaneous abscess", f"Incisions ove{C} the 2n{C} metacarpal and 4th we{C} space{C} single longitudinal incision"],
 ["Parona space", "Deep: pronator quadratus fascia<br>Superficial: flexor tendons", "Pain with active or passive finger flexion<br>Acute carpal tunnel syndrome",
  f"Plan incision{C} to avo{C} exposure{C} the media{C} nerve an{C} flexor tendons, whenever possible<br>“Horseshoe abscess” concomitant involvement of radial an{C} ulnar bursa"],
 ], foot="[…] marks text cut off at the edge of the printed page")
T802 = _tbl("Table 80.2. Laboratory Risk Indicator for Necrotizing Fasciitis (LRINEC) Score.", ["Criteria", "Value", "Points"], [
 ["C-reactive protein", "&lt;150 mg/dL", "0"], ["≥150 mg/dL", "4", ""],
 ["White blood cell count", "&lt;15 mm<sup>−3</sup>", "0"], ["", "15-25 mm<sup>−3</sup>", "1"], ["", "&gt;25 mm<sup>−3</sup>", "2"],
 ["Hemoglobin", "&gt;13.5 g/dL", "0"], ["", "11-13.5 g/dL", "1"], ["", "&lt;11 g/dL", "2"],
 ["Serum sodium", "≥135 mEq/L", "0"], ["", "&lt;35 mEq/L", "2"],
 ["Serum creatinine", "≥1.6 mg/dL", "0"], ["", "&gt;1.6 mg/dL", "2"],
 ["Blood glucose", "≤180 mg/dL", "0"], ["", "&gt;180 mg/dL", "1"]], foot="typed as printed, including the misplaced CRP row")
TN151 = _tbl("Neligan V6 Table 15.1. Antibiotic recommendations for common organisms.", ["Organism", "Antibiotic", "Additional information"], [
 ["Methicillin-sensitive <i>Staphylococcus aureus</i>", "Cephalexin, amoxicillin-clavulanate (orally)", ""],
 ["Methicillin-resistant <i>Staphylococcus aureus</i>", "Trimethoprim/sulfamethoxazole (orally), linezolid (orally or IV). If sulfa allergy: clindamycin or doxycycline<br>Vancomycin (IV), daptomycin (IV)<br>Quinupristin/dalfopristin (IV)<br>Tigecycline (IV)<br>Ceftaroline (IV)",
  "Linezolid: expensive, avoid in endocarditis or meningitis, weekly complete blood cell monitoring<br>Daptomycin: weekly creatinine phosphokinase monitoring"],
 ["Vancomycin-resistant enterococci", "Daptomycin, linezolid (orally or IV), tigecycline (IV), quinupristin/dalfopristin (IV)", ""],
 ["Gram negative", "Piperacillin/tazobactam<br>Ceftriaxone<br>Ertapenem<br>Quinolones/ciprofloxacin", ""],
 ["<i>Pseudomonas</i>", "Piperacillin/tazobactam<br>Cefepime<br>Meropenem", ""],
 ["Anaerobic infections", "Ampicillin/sulbactam, piperacillin/tazobactam, ertapenem, meropenem<br>Metronidazole<br>Clindamycin<br>Tigecycline", ""],
 ["<i>Vibrio vulnificus</i>", "Ceftriaxone and doxycycline<br>Imipenem and doxycycline", ""],
 ["<i>Nocardia</i>", "Trimethoprim/sulfamethoxazole. If sulfa allergy: imipenem, ceftriaxone, amikacin", "6 months of treatment in immune-suppressed patients"],
 ["<i>Sporothrix schenckii</i>", "Itraconazole<br>Fluconazole and voriconazole", ""],
 ["<i>Mycobacterium marinum</i>", "Clarithromycin/azithromycin<br>Trimethoprim/sulfamethoxazole minocycline<br>Ethambutol", ""],
 ["<i>Aeromonas hydrophilia</i>", "Ciprofloxacin<br>Imipenem<br>Trimethoprim/sulfamethoxazole", ""],
 ["Cutaneous anthrax", "Ciprofloxacin<br>Doxycycline", "Treatment for 60 days to treat any remaining spores"],
 ["Tularemia", "Gentamicin and doxycycline", ""]],
 foot="Reproduced with permission from Osterman M, Draeger R, Stern P. Acute hand infections. J Hand Surg. 2014;39:1628–35.")
TRP221 = _tbl("Review of PRS Table 22.1. General Recommendations for Hand Infections.", ["Infection", "Likely Organism(s)", "Initial Antibiotic Therapy<sup>a</sup>", "Surgical Therapy"], [
 ["Cellulitis", "<i>Staphylococcus</i> or <i>Streptococcus</i>", "Cephalexin. Use clindamycin or trimethoprim-sulfamethoxazole (Bactrim) for suspected MRSA", "Only indicated for associated abscess"],
 ["Abscess", "<i>Staphylococcus</i>", "Vancomycin. Add piperacillin-tazobactam (Zosyn) for diabetic/immunocompromised patients", "Immediate drainage (no closure), soaks, and motion 1 day after surgery"],
 ["Flexor tenosynovitis", "<i>Staphylococcus</i>, anaerobes, polymicrobial", "Ampicillin-sulbactam (Unasyn). Replace Unasyn with Zosyn for diabetic/immunocompromised patients and add vancomycin if suspect possible MRSA", "Consider 12- to 24-hour observation for early signs; otherwise, drainage of flexor sheath (no closure), soaks, and motion 1 day after surgery"],
 ["Septic arthritis", "<i>Staphylococcus</i>", "Vancomycin. Add ceftriaxone if suspect <i>Neisseria gonorhoeae</i>", "Immediate drainage (no closure), soaks, and motion 1 day after surgery"],
 ["Animal bite", "<i>Pasteurella multocida</i> is classic, but <i>Staph, Strep,</i> and anaerobes are common", "Unasyn or oral (PO) equivalent. If penicillin allergic, consider fluoroquinolone and clindamycin", "Clean thoroughly in ER and observe closely for signs of deep infection. Cat teeth inoculate the deep tissues, so consider incising the puncture site to facilitate drainage. Dog teeth tear local tissues; wound will usually drain spontaneously"],
 ["Human bite", "<i>Eikenella corrodens</i> is classic, but <i>Staph, Strep,</i> and anaerobes are common", "Unasyn or PO equivalent. If penicillin allergic, consider fluoroquinolone and clindamycin", "Clean thoroughly in ER and observe closely for signs of a deep infection (e.g., abscess, FTS, etc.). “Fight bites” require immediate drainage, even in the absence of overt infection"],
 ["Necrotizing fasciitis", "<i>Streptococcus</i> or polymicrobial", "Vancomycin <i>and</i> clindamycin <i>and</i> piperacillin-tazobactam (Zosyn)", "Emergent radical debridement(s), hemodynamic monitoring, possible amputation"],
 ["Gas gangrene", "<i>Clostridium perfringens, Streptococcus pyogenes, Staphylococcus aureus, Vibrio vulnificus,</i> polymicrobial", "Vancomycin <i>and</i> clindamycin <i>and</i> piperacillin-tazobactam (Zosyn). Consider high-dose penicillin.", "Emergent radical debridement(s), hemodynamic monitoring, possible amputation"]],
 foot="<i>FTS</i>, flexor tenosynovitis; <i>MRSA</i>, methicillin-resistant <i>Staphylococcus aureus</i>.<br><sup>a</sup>Antibiotic coverage should be adjusted once cultures are back to decrease the creation of antibiotic-resistant organisms and to minimize drug side effects to the patient.<br>(Reprinted from Cameron JL, Cameron AM, eds. <i>Current Surgical Therapy</i>. 11th ed. Saunders; 2014:724–732.)")
TM521 = _tbl("Table 52-1. American College of Surgeons Envenomation Grading.", ["Envenomation type", "Limb findings", "Systemic findings", "Laboratory findings"], [
 ["Dry bite", "Bite only", "None", "Normal"], ["Mild", "Local reaction", "None", "Normal"],
 ["Moderate", "Local reaction extends outside the bite area", "Mild systemic changes", "Mild laboratory abnormality"],
 ["Severe", "Severe reaction outside the bite area involving the limb", "Severe systemic changes", "Significant laboratory abnormality"]])
TG21 = _tbl("Green's Table 2.1. Antibiotic Recommendations for Common Infections.", ["Infection Type", "Most Common Organism", "Other Considerations", "Initial Antibiotic Therapy"], [
 ["Cellulitis", "<i>Staphylococcus, Streptococcus</i>", "Antibiotic synergy for streptococcal infections with clindamycin", "First-generation cephalosporin or penicillin (for <i>Streptococcus</i> only)"],
 ["Abscess (e.g., paronychia, felon, deep space infections)", "<i>Staphylococcus aureus</i>", "Methicillin-resistant <i>S. aureus</i> (MRSA) is common now in the community; start therapy for MRSA empirically and change to nafcillin or first-generation cephalosporin if infection is methicillin sensitive",
  "<b>IV:</b> Vancomycin or clindamycin for inpatients<br>Linezolid or tigecycline if unable to tolerate vancomycin<br><b>Oral:</b> Trimethoprim/sulfamethoxazole (Bactrim), clindamycin, or doxycycline"],
 ["Flexor tenosynovitis", "<i>Staphylococcus, S. aureus,</i> anaerobes", "Polymicrobial infections have worse prognosis. Consider multimodal therapy as initial treatment until culture results are available, especially in immunocompromised patients",
  "<b>IV:</b> Ampicillin/sulbactam (Unasyn) plus cefoxitin (second-generation cephalosporin)<br><b>Oral:</b> Amoxicillin/clavulanate (Augmentin)<br>If penicillin allergic: Fluoroquinolone (ciprofloxacin or other) plus clindamycin"],
 ["Pyarthrosis", "<i>Staphylococcus</i>", "Requires parenteral therapy<br>MRSA is common now in the community; start therapy for MRSA empirically and change to nafcillin or first-generation cephalosporin if infection is methicillin sensitive<br>Consider coverage for <i>Neisseria gonorrhea</i> in sexually active patients",
  "<b>IV:</b> Vancomycin<br>Add ceftriaxone for <i>N. gonorrhea</i> coverage<br>Presumptive treatment for MRSA until cultures are available; then change to antibiotic appropriate to organism with the least side effect profile"],
 ["Human bite", "<i>Staphylococcus, Streptococcus, Eikenella corrodens,</i> anaerobes", "",
  "<b>IV:</b> Ampicillin/sulbactam (Unasyn) plus cefoxitin<br><b>Oral:</b> Amoxicillin/clavulanate (Augmentin)<br>If penicillin allergic: Fluoroquinolone (ciprofloxacin) plus clindamycin<br>Alternative: Third-generation cephalosporin plus anaerobic coverage with clindamycin or metronidazole<br><b>Note:</b> Quinolones not indicated in children"],
 ["Animal bites", "<i>Pasteurella multocida, Staphylococcus, Streptococcus</i>", "",
  "<b>IV:</b> Ampicillin/sulbactam (Unasyn) plus cefoxitin<br><b>Oral:</b> Amoxicillin/clavulanate (Augmentin)<br>If penicillin allergic: Fluoroquinolone plus clindamycin<br>Alternative: Third-generation cephalosporin plus anaerobic coverage with clindamycin or metronidazole<br><b>Note:</b> Quinolones not indicated in children"],
 ["Suspected CA-MRSA (community-acquired MRSA)", "", "Suspected based on clinical appearance and relative frequency of CA-MRSA seen in community", "<b>IV:</b> Vancomycin or clindamycin<br><b>Oral:</b> Trimethoprim/sulfamethoxazole (Bactrim), clindamycin"],
 ["Suspected HA-MRSA (hospital-acquired MRSA)", "", "", "<b>IV:</b> Vancomycin, linezolid, or daptomycin"],
 ["Necrotizing fasciitis", "<i>Streptococcus</i> or polymicrobial infection", "Treat both until organisms identified", "Broad-spectrum beta-lactam (piperacillin/tazobactam; imipenem) plus vancomycin (for MRSA) plus clindamycin (for synergy for <i>Streptococcus pyogenes</i>)"],
 ["Gas in soft tissues", "<i>Clostridium. perfringens</i> (gas gangrene), polymicrobial infections (anaerobic and facultative anaerobes)", "Intravenous drug abusers and diabetics more often have polymicrobial infections; often, gas in the soft tissues",
  "High-dose penicillin plus clindamycin<br>Broad-spectrum beta-lactam (piperacillin/tazobactam; imipenem) plus vancomycin (for MRSA) plus clindamycin (for synergy for <i>S. pyogenes</i>)"]])
TG22 = _tbl("Green's Table 2.2. Surgical Incisions for the Treatment of Felon.", ["Incision", "Advantages", "Disadvantages", "Comments and Technical Points"], [
 ["A: Fish-mouth incision (Fig. 2.10A)", "None", "Risks circulation leading to skin slough; unstable pulp; unsightly scar", "No place in treatment"],
 ["B: “J” or hockey-stick incision (Fig. 2.10B)", "Good for extensive or severe abscess", "Incision coming distally into the fingertip can cause painful scar", "Adequate debridement and release of septa can be performed without crossing the fingertip (see F)"],
 ["C: Through-and-through incision (Fig. 2.10C)", "Wide access to all involved septal compartments", "Additional wound; superfluous incision that can compromise circulation to the pulp", "Initially described with a “J” incision on the ulnar side with a longitudinal counterincision; extension across the fingertip is <i>not</i> necessary; two dorsolateral incisions"],
 ["D: Volar incision (transverse) (Fig. 2.10D)", "Most direct access to area of abscess; easy to perform; better maintains structural integrity of palmar pad", "Palmar scar; higher risk of digital nerve and vessel injury", "Incision 4–5 mm made at site of maximal fluctuance; sharp dissection through skin and dermis only, followed by blunt dissection through the pulp; elliptical excision of sinus tract and necrotic tissue (if present)"],
 ["E: Volar (longitudinal) incision (Fig. 2.10E)", "Same as above; lower risk of digital neurovascular injury", "Palmar scar", "Same as above; incision should not cross DIP flexion crease"],
 ["F: Unilateral longitudinal incision (Fig. 2.10F)", "", "", "Preferred placement on the ulnar side of the index, middle, and ring fingers and on the radial side of the thumb and small fingers"]])
TG23 = _tbl("Green's Table 2.3. Characteristics of Deep Palmar Space Infections.", ["Space", "Thenar Space (Fig. 2.14A and B)", "Midpalmar Space (Fig. 2.14A and C)", "Hypothenar Space (Fig. 2.14A)"], [
 ["<b>Characteristics</b>", "Most common of deep space infections; can often track dorsally into space between first dorsal interosseous muscle and adductor pollicis muscle; can be confused with dorsal subcutaneous abscess if dorsal extension of abscess cavity",
  "Rare infection", "Extremely rare; distinctly separate anatomic space; not in continuity with any of the flexor tendon sheaths"],
 ["<b>Boundaries</b>", "Dorsal:<br>Fascia of adductor pollicis, second volar metacarpal, and first volar interosseous fascia<br>Volar:<br>Tendon sheath of index finger and radial palmar fascia<br>Radial:<br>Confluence of adductor pollicis fascia and palmar fascia at base of thumb proximal phalanx<br>Ulnar:<br>Midpalmar oblique septum",
  "Dorsal:<br>Fascia overlying second and third volar interosseous muscles and periosteum of third, fourth, and fifth metacarpals<br>Volar:<br>Flexor sheaths of long, ring, and small fingers and palmar aponeurosis<br>Radial:<br>Midpalmar oblique septum<br>Ulnar:<br>Hypothenar septum",
  "Dorsal:<br>Periosteum of fifth metacarpal and fascia of deep hypothenar muscles<br>Volar:<br>Palmar fascia and fascia of superficial hypothenar muscles<br>Radial:<br>Hypothenar septum<br>Ulnar:<br>Fascia of hypothenar muscles"],
 ["<b>Proximal and distal boundaries</b>", "Distal:<br>Deep transverse fascia at level of MC head<br>Proximal:<br>Base of palm", "Distal:<br>Deep transverse fascia at level of MC head<br>Proximal:<br>Base of palm", "Distal:<br>Deep transverse fascia at level of MC head<br>Proximal:<br>Base of palm"],
 ["<b>Clinical findings</b>", "Swelling and exquisite tenderness of thenar eminence; thumb is abducted; pain with passive adduction",
  "Dorsal swelling predominates; loss of palmar concavity (becomes convex); flexed posture of fingers (long and ring); pain with passive extension of fingers, but less than with septic flexor tenosynovitis",
  "Localized tenderness and swelling of hypothenar eminence; no palmar swelling; no finger or flexor tendon sheath involvement"]])
TG24 = _tbl("Green's Table 2.4. Classification of Osteomyelitis.", ["", "", ""], [
 ["<b>Anatomic Site</b>", "", ""],
 ["Type 1", "Medullary osteomyelitis (endosteal infection)", "Associated with hematogenous osteomyelitis or intramedullary implant"],
 ["Type II", "Superficial osteomyelitis (periosteal and cortical involvement)", "Often, overlying soft tissue is deficient"],
 ["Type III", "Localized infection", "Both medullary and superficial bone involvement; full-thickness sequestrum"],
 ["Type IV", "Diffuse infection", "Instability present from injury, infection, or debridement"],
 ["<b>Physiologic Class (Host Characteristics)</b>", "", ""],
 ["A host", "Normal host with good immune system", ""],
 ["B host", "Local or systemic compromise", "<b>Local:</b> Scarring, radiation, sensory compromise, lymphedema, peripheral vascular disease<br><b>Systemic:</b> Diabetes mellitus, liver or renal disease, malnutrition, malignancy, smoking, autoimmune disease, bariatric surgery with vitamin and mineral deficiency"],
 ["C host", "Markedly compromised host", "Treatment of the disease is worse than the disease itself"]])

# ---------------------------------------------------------------- figure and table library: key -> (field, html, identity, tags)
K = {}
def _k(key, col, cap, file, w=450, tags=()): K[key] = (col, _fig(cap, file, w), file, list(tags))
def _t(key, col, html, ident, tags=()): K[key] = (col, html, ident, list(tags))
_k("G801", "g", "Figure 80.1. Patient with pyogenic flexor tenosynovitis (A). An initially limited incision and drainage is performed (B). Because of infection severity, an extensile approach is required (C). A patient with less severe disease may undergo a more limited approach (D).", "GrabbSmith9_ch80_fig80.1.png")
for _n, _c in [("95.1", "Eponychial marsupialization for chronic paronychia. A, Lateral view showing the area of wedge-shaped excision. Undisturbed matrix is stippled. B, Dorsal view of the crescent-shaped area of excision extending to the margins of the nail folds on each side."),
               ("95.5", "Drainage of tendon sheath infections. A, Incision for intermittent through-and-through irrigation. B, Technique for closed tendon sheath irrigation."),
               ("95.6", "A-C, Fight bite mechanism."), ("95.7", "Biofilm.")]:
    _k("J" + _n.replace(".", "_"), "j", f"Figure {_n}. {_c}", f"Janis_ch095_fig{_n}.png", tags=[TJ])
_k("J95_2", "j", "Figure 95.2. Thenar deep space abscess.", "Janis_ch95_fig95.2.png", tags=[TJ])
_k("J95_3", "j", "Figure 95.3. Mid-palmar space abscess.", "Janis_ch95_fig95.3.png", tags=[TJ])
_k("J95_4", "j", "Figure 95.4. Radial and ulnar bursas communicating with Parona's space may cause a horseshoe abscess.", "Janis_ch95_fig95.4.png", tags=[TJ])
_k("M1", "m", "Figure 48-1. Cross-sectional anatomy of the forearm compartments.", "Michigan_ch048_fig48.1.png", tags=[TM48])
_k("M2", "m", "Figure 48-2. Fasciotomy of the forearm. A and B: One design for a volar incision for fasciotomy. The volar fasciotomy incision should be designed to permit decompression of the volar forearm muscles and the carpal tunnel, and it should be angled over the wrist crease to avoid formation of a constricting scar.", "Michigan_ch048_fig48.2.png", tags=[TM48])
_k("M3", "m", "Figure 48-3. Fasciotomy of the hand. Cross section through the mid-palm that demonstrates the pathways (arrows) that are used to release the dorsal interosseous, palmar interosseous, the adductor pollicis, thenar, carpal tunnel, and hypothenar compartments.", "Michigan_ch048_fig48.3.png", tags=[TM48])
_NLC = {1: "Acute paronychia involving the paronychium with inflammation extending towards the eponychial fold.",
 2: "Incisions for drainage of paronychia. (A) The nail plate and eponychial fold are elevated with a Freer elevator.",
 3: "Chronic paronychia involving the thumb. (A) Dorsal view showing thickened, indurated, and erythematous tissue proximal to the nail plate.",
 4: "Eponychial marsupialization for chronic paronychia. (A,B) A 3-mm-wide crescent-shaped excision of skin is performed to the depth of the germinal matrix. The germinal matrix is maintained and unharmed.",
 5: "Herpetic whitlow. Clinical signs include 1–3-mm grouped vesicles.",
 6: "Severe paronychia with felon. (A) Dorsal view of purulent paronychia with felon. (B) Volar view of midline incision. (C) Dorsal view of debrided finger with nail plate removed.",
 7: "Incisions for felon drainage. (A) Cross-section of the distal fingertip, showing inflammation and collection of fluid within the septa. (B) A unilateral midlateral incision allows access to the septa.",
 8: "Anatomy of the digital flexor tendon sheaths, radial and ulnar bursae.",
 9: "Incisions for approaching infections of the (A) volar and (B) dorsal hand.",
 10: "Pyogenic flexor tenosynovitis. (A) Clinical photo of index finger pyogenic flexor tenosynovitis caused by a dog bite.",
 11: "Deep spaces of the hand.",
 12: "Collar button abscess. (A) Volar view of hand with second interdigital webspace infection. (B) Dorsal view showing the index and long fingers held in abduction.",
 13: "Necrotizing fasciitis in a neutropenic patient with leukemia. (A) Subcutaneous emphysema present on forearm X-ray. (B,C) Volar and dorsal views of upper extremity showing classic signs of progressive erythema and bullae. (D–G) Multiple washouts were performed to gain control of infection.",
 14: "Septic arthritis caused by “fight bite”. (A) During clenched fist injury, the tendon and joint are usually penetrated. (B) A typical appearance of septic arthritis due to a “fight bite”.",
 15: "Septic arthritis of distal interphalangeal (DIP) joint. (A) Dorsal and (B) lateral view of infected mucous cyst after attempted drainage by the patient.",
 16: "(A) Chronic ulcerative wound in an IV drug abuser. (B,C) Forearm X-rays demonstrate underlying periosteal reaction of the ulna consistent with osteomyelitis.",
 17: "(A) Initial X-ray of 2-year-old child with nail bed injury. (B) X-ray 2 weeks after injury when patient presented with increased pain, erythema, and edema of finger.",
 18: "Pyogenic granuloma of finger after previous superficial trauma."}
for _i, _c in _NLC.items(): _k(f"L{_i}", "a", f"Neligan V6 Figure 15.{_i}. {_c}", f"Neligan_V6_chV6-15_fig15.{_i}.png")
_GRC = {1: "Characteristic appearance of MRSA infection with central skin necrosis and surrounding erythema.",
 2: "Subcutaneous gas in a patient presenting with dorsal hand swelling with a bite wound (clenched fist injury) after wound closure at an outside emergency department.",
 3: "A, Inflamed paronychium and eponychium shown with pus extending below the eponychial fold. B, Clinical appearance of a purulent paronychium with partial involvement of the eponychium.",
 4: "A, Elevation and removal of one-fourth of the nail to decompress the perionychium. B, Incision of the perionychial fold with the blade directed away from the nail bed and matrix.",
 5: "A, Elevation of the eponychial fold with a flat probe to expose the base of the nail. B, Placement of an incision to drain the paronychia and elevate the eponychial fold for excision of the proximal third of the nail.",
 6: "Eponychial marsupialization for chronic paronychia. A, Lateral view showing the area of wedge-shaped excision. B, Dorsal view of the crescent-shaped area of excision.",
 7: "Alternative technique of nail marsupialization for chronic paronychia: the Swiss roll technique.",
 8: "A, Cross section of the distal fingertip, showing the septated anatomy of the pad. B, Collection of pus within the finger pulp space. C, Incision for drainage of felon. D, The incision should include all of the involved septal compartments.",
 9: "Felon of the thumb presenting at more than 1 week from onset of symptoms. Delayed presentation led to amputation of the distal phalanx.",
 10: "Incisions for drainage of felons. A, Fish-mouth incision, which should not be used. B, Hockey-stick incision. C, Abbreviated hockey-stick incision with counterincision. D, Volar drainage. E, Alternative volar approach; the incision should not touch or cross the DIP joint flexion crease. F, Unilateral longitudinal approach, preferred for most felons.",
 11: "Late presentation of a septic flexor tenosynovitis with skin necrosis on the pulp of the distal phalanx.",
 12: "Incisions for drainage of tendon sheath infections. A, Open drainage incisions through the midaxial approach. B, Sheath irrigation with distal opening of the sheath and proximal syringe irrigation. C, Incisions for intermittent through-and-through irrigation. D, Closed tendon sheath irrigation.",
 13: "A, Cannulation of the flexor tendon sheath with a 5 Fr pediatric feeding tube can be difficult due to the flaccidity of the tube. B, Use of a 24-gauge wire as an obturator facilitates introduction of the feeding tube into the tendon sheath.",
 14: "Deep palmar spaces. A, Potential spaces of the midpalm. B, Thenar space abscess. C, Midpalmar space abscess.",
 15: "Incisions for drainage of the thenar space. A, Thenar crease approach. Motor recurrent branch of the median nerve is at risk in dissection. B, Dorsal transverse approach. Transverse incision is not favored as this can lead to a web space contracture. C, Dorsal longitudinal approach.",
 16: "Incisions for drainage of the midpalmar space. A, Transverse incision in the distal crease. B, Combined transverse and longitudinal approach. C, Curved longitudinal approach. D, Distal palmar approach through the lumbrical canal.",
 17: "Approach to the hypothenar space.",
 18: "Clinical appearance of a patient with a collar-button abscess of the second web space, showing the abducted position of the fingers. A, Volar. B, Dorsal.",
 19: "Incisions for web space abscesses (collar-button abscesses). A, Curved longitudinal incision. B, Volar zigzag approach. C, Volar transverse approach. D, Dorsal incision used in conjunction with any of the volar exposures.",
 20: "Lateral approach to the PIP joint. A, Skin incision. B, Arthrotomy is performed through the lateral ligamentous complex.",
 21: "Dorsal approach to the DIP joint. A, “H” incision. B, Reverse “Y” or Mercedes incision.",
 23: "A 73-year-old man with immunosuppression from an underlying hematologic malignancy presented with dorsal wounds over the PIP joints of the index, long, and ring fingers. Following serial irrigation and debridements, he had a deficient extensor mechanism over the PIP joint with a boutonnière deformity.",
 24: "Osteomyelitis of the middle finger as a complication of pyarthrosis of the DIP joint. A, Granulation tissue overlying the DIP joint. B, Radiograph shows characteristic metaphyseal rarefaction and osteopenia.",
 25: "Clenched fist injury of the MP joint. A, Mechanism of injury. B, Linear wound track with MP joint flexed. C, Position of injured structures in full extension.",
 26: "Clenched fist injury. A, Initial traumatic wound. B, Typical surgical extension of traumatic wound to allow adequate exposure and debridement of the injury. C, More extensively infected clenched fist injury requiring longer surgical exposure.",
 27: "Herpetic whitlow in an 18-month-old child. A, Isolated long finger involvement. B, Oral lesions.",
 28: "Characteristic appearance of necrotizing fasciitis.",
 29: "Fungal necrotizing fasciitis. Clinically, there is less swelling and erythema, but the tissue feels woody and indurated. There are superficial areas of black necrotic tissue. A, Black necrotic eschar. B, Indurated forearm without significant erythema or swelling.",
 30: "Spontaneous clostridial myonecrosis in a 54-year-old diagnosed with colorectal cancer 6 months prior to presentation with systemic sepsis.",
 31: "Cutaneous anthrax.", 32: "Tophaceous gout.",
 33: "Calcinosis clinically presents with acute onset of severe pain, associated with swelling and, often, redness around the site of calcium deposition.",
 34: "Pyogenic granuloma of the thumb.", 35: "Pyoderma gangrenosum of the hand in a patient with ulcerative colitis."}
for _i, _c in _GRC.items(): _k(f"R{_i}", "a", f"Green's Figure 2.{_i}. {_c}", f"Greens_ch002_fig2.{_i}.png", tags=[TG2])
_GVC = {2: "A, Loxosceles, the brown recluse spider. B, The venom of this spider has a potent necrotic effect. Considerable necrosis occurred in the fifth finger of a woman after a brown spider bite.",
 4: "Edema and erythema are the early signs after the bite of a Viperidae snake. The edema is sometimes so pronounced that it causes compression and ischemia in hand structures.",
 5: "A, Hemorrhagic bullae and edema with necrosis are common complications of Viperidae bites. The ischemia and necrosis can be severe.",
 6: "The severe inflammation and necrosis in this patient was aggravated by secondary bacterial infection. There is risk for compartment syndrome.",
 8: "A, The Portuguese man o’ war (Physalia physalis) is a cnidarian that causes human injuries all around the world. B, Typical lesions caused by the Portuguese man o’ war. The superficial necrosis has linear aspect, like rosary beads.",
 10: "A, The lionfish is a venomous fish of the Scorpaenidae family. B, Note the edema and erythema caused by a puncture from the dorsal fin ray of a lionfish.",
 11: "Marine and freshwater catfish have three serrated stingers that can cause perforations, lacerations, and inflammatory phenomena in humans. It is not uncommon to find secondary infections and broken stingers in wounds.",
 13: "A, Laceration in a fisherman’s hand (at 30 days) caused by the sting of a marine stingray. Note the mild necrosis. B, A marine stingray (Rhinoptera bonasus) associated with envenomation in fishers."}
for _i, _c in _GVC.items(): _k(f"V{_i}", "a", f"Green's Figure 52.{_i}. {_c}", f"Greens_ch052_fig52.{_i}.png", tags=[TG52])
_k("P1", "a", "Review of PRS Figure 22.1. Deep spaces of the hand.", "ReviewPRS_ch022_fig22.1.png", tags=[TRP])
_k("P2", "a", "Review of PRS Figure 22.2. Hand incisions.", "ReviewPRS_ch022_fig22.2.png", tags=[TRP])
_k("P3", "a", "Review of PRS Figure 22.3. (A) Anatomy of a felon. (B and C) Options for felon incisions.", "ReviewPRS_ch022_fig22.3.png", tags=[TRP])
_O = "Operative Techniques "
_k("O1", "a", _O + "Figure 1. Flexor tendon sheaths of the hand. There is potential communication between the thumb and small finger sheaths with the radial and ulna bursae, respectively.", "OpTech_chP6-04_fig1.png")
_k("O2", "a", _O + "Figure 2. Thumb flexor tenosynovitis with extension into the space of Parona. Note swelling and erythema in radial volar forearm.", "OpTech_chP6-04_fig2.png")
_k("OT1", "a", _O + "Tech Fig 1. A. Incision markings for index finger tendon sheath exposure. B. Distal portal exposure of A5 pulley. The incision is dorsal to the neurovascular bundle and away from the contact surface of the distal pulp.", "OpTech_chP6-04_figT1.png")
_k("OT2", "a", _O + "Tech Fig 2. Irrigation of flexor tendon sheath with pediatric feeding tube.", "OpTech_chP6-04_figT2.png")
_k("OT3", "a", _O + "Tech Fig 3. A. Extensile exposure of flexor tendon sheath in setting of extensive purulence. B. Debridement of ruptured necrotic flexor digitorum profundus tendon.", "OpTech_chP6-04_figT3.png")
_k("OT4", "a", _O + "Tech Fig 4. Wound closure to cover the flexor tendons.", "OpTech_chP6-04_figT4.png")
_k("NT451", "n", "Netter Plate 451. Lumbrical Muscles and Bursae, Spaces, and Sheaths: Schema.", "Netter_plate451.png", 500)
_k("NT453", "n", "Netter Plate 453. Bursae, Spaces, and Tendon Sheaths of Hand.", "Netter_plate453.png", 500)
_t("TN151", "a", TN151, "Neligan V6 Table 15.1."); _t("TRP221", "a", TRP221, "Review of PRS Table 22.1.", [TRP]); _t("TM521", "m", TM521, "Table 52-1.", [TM52])
_t("TG21", "a", TG21, "Green's Table 2.1.", [TG2]); _t("TG22", "a", TG22, "Green's Table 2.2.", [TG2]); _t("TG23", "a", TG23, "Green's Table 2.3.", [TG2]); _t("TG24", "a", TG24, "Green's Table 2.4.", [TG2])

# ---------------------------------------------------------------- new cards
def _card(t, keys, src, x="", tags=()):
    """src: {field: html with source token}; keys: figure and table keys placed on the card, most relevant first."""
    c = dict(t=t, x=x, tags=[BR] + list(tags))
    for f, v in src.items(): c[f] = v
    for k in keys:
        col, htm, ident, tg = K[k]
        c[col] = (c[col] + B if c.get(col) else "") + htm
        c["tags"] = list(dict.fromkeys(c["tags"] + tg))
    for f, tg in (("j", TJ),):
        if c.get(f): c["tags"] = list(dict.fromkeys(c["tags"] + [tg]))
    return c
def _m(t, tg):   # Michigan source line plus its tag
    return t, tg
NEW += [
 _card("The radial and ulnar bursae communicate in up to {{c1::80%}} of individuals.", ["L8", "NT453", "O1"],
       dict(a="In up to 80% of individuals the radial and ulnar bursae communicate." + NL + B + "Communication between the radial and ulnar bursae occurs in 85% of specimens." + GR2),
       x="[CONFLICT: Neligan up to 80% of individuals; Green's 85% of specimens]", tags=[TG2]),
 _card("Hematogenous flexor tenosynovitis is rare and should raise suspicion of disseminated {{c1::gonococcal}} infection.", ["O1", "L10"],
       dict(j="Rarely caused by hematogenous spread (suspect gonococci)" + JJ,
            a="Hematogenous septic flexor tenosynovitis is rare. When this occurs, disseminated gonococcal infections should be considered." + GR2 + B + "Hematogenous disease can be caused by disseminated gonococcal infection." + OT), tags=[TG2]),
 _card("Monoarticular septic arthritis in an otherwise healthy young adult suggests {{c1::Neisseria gonorrhoeae}}.", ["L14"],
       dict(j="In adults, a single-joint arthritis in an otherwise healthy individual; suspect gonococci." + JJ,
            a="Infrequent but notable causes of monoarticular septic arthritis include Neisseria gonorrhoeae in the young adult and Haemophilus influenzae in children." + NL),
       x="children: Haemophilus influenzae"),
 _card("Septic boutonnière deformity is a complication of pyogenic arthritis of the {{c1::PIP}} joint.", ["R23", "R20"],
       dict(a="Septic boutonnière deformity is a complication of pyogenic arthritis of the PIP joint." + GR2), x="late boutonnière reconstruction once infection resolved and joint supple", tags=[TG2]),
 _card("Hand osteomyelitis most often involves the {{c1::distal phalanx}}.", ["R24", "L15"],
       dict(a="The distal phalanx is the most commonly involved bone." + GR2 + B + "It accounts for 6% of hand infections and 70% of osteomyelitis cases involve a single bone, most often the distal phalanx." + NL), tags=[TG2]),
 _card("Radiographic changes of osteomyelitis are not seen until {{c1::2 to 3 weeks}} after the onset of infection.", ["L17", "R24"],
       dict(a="Radiographic evidence of osteomyelitis occurs 2–3 weeks after the onset of infection." + NL + B + "Metaphyseal rarefaction, osteopenia, osteosclerosis, and periosteal reaction are not noted until 2 to 3 weeks after the onset of infection." + GR2),
       x="metaphyseal rarefaction, osteopenia, osteosclerosis, periosteal reaction", tags=[TG2]),
 _card("{{c1::Capnocytophaga canimorsus}} is a rare dog-bite pathogen with a fatality rate of 23% to 28%.", ["L10"],
       dict(a="Capnocytophaga canimorsus is a rare pathogen in dog bites. It is of particular interest because of the high fatality rate of 23% to 28% associated with this infection. A history of splenectomy, alcoholism, and chronic pulmonary disease is a noteworthy risk factor for C. canimorsus infections." + GR2),
       x="risk factors: splenectomy, alcoholism, chronic pulmonary disease", tags=[TG2]),
 _card("Pasteurella multocida is resistant to {{c1::cephalexin}} and {{c2::clindamycin}}.", ["L10", "TRP221"],
       dict(m="Pasteurella: Susceptible to penicillin, ampicillin, second- and third-generation cephalosporins, doxycycline, trimethoprim-sulfamethoxazole, fluoroquinolones, clarithromycin, and azithromycin, but resistant to cephalexin, dicloxacillin, erythromycin, and clindamycin." + M52,
            a="Pasteurella is resistant to cephalexin and cefazolin" + RP),
       x="also resistant: cefazolin, dicloxacillin, erythromycin<br>susceptible: penicillin, ampicillin, second- and third-generation cephalosporins, doxycycline, trimethoprim-sulfamethoxazole, fluoroquinolones", tags=[TM52, TRP]),
 _card("In necrotizing fasciitis, nonpitting {{c1::edema}} extends beyond the margins of the erythema, distinguishing it from cellulitis.", ["R28", "L13"],
       dict(m="Presence of edema beyond the extent of erythema" + M52, a="Nonpitting edema is present and extends beyond the margins of the erythema, distinguishing this entity from cellulitis." + GR2), tags=[TM52, TG2]),
 _card("Delaying operative debridement of a necrotizing soft tissue infection carries a {{c1::nine}} times greater risk of mortality.", ["R28"],
       dict(m="Immediate operative debridement. Delay associated with nine times greater risk of mortality" + M52), tags=[TM52]),
 _card("{{c1::Clostridium septicum}} is associated with spontaneous gas gangrene.", ["R30"],
       dict(a="Clostridium perfringens is the most common, particularly in traumatic causes of infection. Clostridium septicum infection has been associated with spontaneous gas gangrene." + GR2),
       x="case: colorectal cancer 6 months before presentation", tags=[TG2]),
 _card("Gout shows {{c1::negatively}} birefringent crystals, and pseudogout shows positively birefringent {{c2::calcium pyrophosphate}} crystals.", ["R32"],
       dict(a="Diagnosis can be aided by the presence of negatively birefringent crystals in joint fluid under polarized microscopy." + NL + B + "Pseudogout attacks result from crystallization of calcium pyrophosphate. This crystal is positively birefringent under polarized microscopy." + NL),
       x="crystals do not exclude a concomitant infection"),
 _card("A red nodule over a joint that yields milky white fluid with white granules at drainage is a {{c1::gouty tophus}}.", ["R32"],
       dict(a="This patient has gout and presents with a gouty tophus of the elbow. The red nodule over a joint with milky white fluid is diagnostic. The treatment of choice is an anti-inflammatory agent, and colchicine is the most common." + I),
       x="treatment: anti-inflammatory agent, most commonly colchicine"),
 _card("Pyogenic granuloma is first treated with topical {{c1::silver nitrate}}, with excision if it does not involute.", ["L18", "R34"],
       dict(a="Topical silver nitrate is the initial treatment. This can be repeated several times if needed. If the mass does not involute, surgical excision is expected to be curative. Under tourniquet control, a 1-mm border of skin is excised." + NL),
       x="excision: 1-mm border of skin under tourniquet", tags=[TG2]),
 _card("Cutaneous anthrax skin lesions are {{c1::not::are/are not}} debrided, because debridement risks spreading the infection.", ["R31", "TN151"],
       dict(a="Debridement of skin lesions is contraindicated because of the risk of spreading infection. Although 80% to 90% of lesions heal spontaneously, 10% to 20% of untreated cases may progress to malignant edema, septicemia, shock, renal failure, and death." + GR2),
       x="painless red macule, then papule, vesicle, and a brown or black eschar of 1 to 5 cm<br>80% to 90% heal spontaneously", tags=[TG2]),
 _card("{{c1::Panton-Valentine leukocidin}} is the community-acquired MRSA toxin associated with abscess formation and tissue necrosis.", ["R1"],
       dict(g="The Panton-Valentine leucocidin is a toxin associated with abscess formation in MRSA infections, which is the overall most common cause of surgical hand infections." + G,
            a="One of the distinguishing features in CA-MRSA is the frequent gene sequence encoding for Panton-Valentine leukocidin (PVL), a potent toxin that leads to the characteristic tissue necrosis commonly seen in the clinical setting." + GR2), tags=[TG2]),
 _card("In a clenched-fist injury, greater finger flexion at impact gives a more {{c1::proximal}} tendon and capsule injury.", ["R25", "J95_6", "L14"],
       dict(a="The position of the fingers at the time of impact affects the location of injury to the deeper structures. The more flexed position of the fingers at the time of penetration results in a more proximal injury to the tendon and joint capsule and a more distal injury to the metacarpal head." + GR2),
       x="and a more distal injury to the metacarpal head<br>the skin wound can mislead about the deeper injury", tags=[TG2]),
 _card("For human bites, first-generation cephalosporins alone are less effective because of resistant {{c1::anaerobes}} and {{c2::Eikenella corrodens}}.", ["J95_6", "R26"],
       dict(m="First-generation cephalosporins alone are not as effective due to resistant anaerobes and Eikenella corrodens." + M52), x="first line: amoxicillin-clavulanate orally or ampicillin-sulbactam IV", tags=[TM52]),
 _card("The main necrotizing fraction of brown recluse spider venom is {{c1::sphingomyelinase D}}.", ["V2"],
       dict(a="Brown recluse spider venom is a mix of proteins. The most important fraction is sphingomyelinase D, which causes skin necrosis, vasculitis, and hemolysis." + GR52,
            m="The spider’s venom is cytotoxic with protease, hyaluronidase, esterase, and sphingomyelinase components." + M52),
       x="causes skin necrosis, vasculitis, hemolysis", tags=[TG52, TM52]),
 _card("After a brown recluse bite, debridement, flaps, or skin grafts are delayed until after week {{c1::6 to 8}}, since necrosis stays active.", ["V2"],
       dict(a="The skin necrosis can be active for up to 2 to 8 weeks after the bite; extensive debridement or flaps or skin grafting (or both) should be delayed until after week 6 to 8 of the necrosis." + GR52,
            m="Surgical debridement with skin grafting is indicated if medical therapy fails and the lesion is well demarcated." + M52),
       x="surgery only after medical therapy fails and the lesion is well demarcated<br>graft failure about 15%", tags=[TG52, TM52]),
 _card("After a pit viper bite, fasciotomy is done only for clinical signs of {{c1::compartment syndrome}}.", ["V6", "V4", "M2", "TM521"],
       dict(m="Fasciotomy: Only for clinical signs and symptoms of compartment syndrome. Compartment syndrome and infection from extremity bites are extremely rare." + M52),
       x="debridement and suction of the bite site are not beneficial and can add necrosis", tags=[TM52]),
 _card("CroFab, the primary pit viper antivenin in the United States, is derived from {{c1::sheep}}.", ["V5", "V4"],
       dict(a="The primary antivenin used in the United States today is CroFab®, a sheep-derived antivenin that was approved for use by the U.S. Food and Drug Administration in October 2000. It consists of purified Fab immunoglobulin fragments obtained from sheep immunized with the venom of the western diamondback, eastern diamondback, and Mojave rattlesnakes and the cottonmouth or water moccasin." + GR52,
            m="Guidelines: Administration of 10 to 20 vials of antivenin after skin testing with horse serum for possible hypersensitivity reaction." + M52),
       x="given for severe envenomation: marked local swelling, systemic signs, clotting abnormality<br>[CONFLICT: Michigan; skin testing with horse serum before 10 to 20 vials of antivenin]", tags=[TG52, TM52]),
 _card("Stingray and other venomous fish stings are first immersed in tolerably hot water at {{c1::104°F}}, which denatures the venom proteins.", ["V13", "V10", "V11"],
       dict(a="Stingrays cause severe envenomation by puncturing the victim with their bony caudal stinger or stingers and introducing venom. The pain is intense, and necrosis tends to become established within 24 hours after injury. Initial management consists of submersion of the affected part in hot water (104°F), which denatures the proteins in the venom." + GR52),
       x="pain recurs if the part is removed from the water too soon", tags=[TG52]),
 _card("Jellyfish stings are bathed in {{c1::vinegar}}, and freshwater is avoided because it triggers more nematocysts.", ["V8"],
       dict(a="Jellyfish “burn” should be treated at the time of the incident with iced-saltwater compresses (avoid freshwater, which triggers more nematocysts by osmosis) and bathed with vinegar, hopefully to stabilize nematocyst firing." + GR52),
       x="iced saltwater compresses", tags=[TG52]),
 _card("High-pressure injection of water or air is managed with {{c1::observation}}.", ["M3", "M2"],
       dict(m="Water or air injections: Observation" + M48), x="other agents: decompress compartments, debride foreign material, repeat every 48 to 72 hours", tags=[TM48]),
 _card("A shooter's abscess has a high association with {{c1::compartment syndrome}}.", ["L16", "M1", "M2"],
       dict(j="High association with compartment syndrome: Prompt evaluation and surgical management is mandatory to rule out this catastrophic condition" + JJ)),
 _card("A volar felon incision should not cross the {{c1::DIP flexion crease}}.", ["R10", "TG22"],
       dict(a="Alternative volar approach. There is less risk to the digital nerves, but the incision should not touch or cross the DIP joint flexion crease." + GR2), tags=[TG2]),
 _card("Flexor tendon sheath irrigation should always proceed from {{c1::proximal to distal}}.", ["R12", "OT2", "J95_5"],
       dict(a="Irrigation should always proceed from proximal to distal." + NL + B + "Regardless, all include limited incisions at the proximal and distal ends of the tendon sheath and irrigation in a proximal to distal direction." + GR2), tags=[TG2]),
 _card("Septic arthritis classically gives a synovial glucose {{c1::40 mg/dL}} less than the fasting blood glucose.", ["L14"],
       dict(j="Classic diagnostic findings of septic arthritis—cell count = 50,000, > 75% PMNs, with a fluid glucose 40 mg/dL less than fasting blood glucose level" + JJ),
       x="cell count 50,000 with over 75% PMNs"),
 _card("The most common deep palmar space infection is the {{c1::thenar space}} infection.", ["R14", "J95_2", "TG23"],
       dict(a="Thenar space: Most common of deep space infections; can often track dorsally into space between first dorsal interosseous muscle and adductor pollicis muscle" + GR2),
       x="midpalmar: rare<br>hypothenar: extremely rare", tags=[TG2]),
 _card("A thenar space infection extending into the first webspace and dorsoradial hand is called a {{c1::dumbbell or pantaloon}} infection.", ["R14", "R15"],
       dict(a="Often in more severe cases, the infection extends into the first webspace and dorsoradial aspect of the hand. This extensive infection has been described as a dumbbell or pantaloon infection." + NL), tags=[TG2]),
 _card("Thenar space drainage avoids a dorsal transverse incision along the first webspace because of the risk of {{c1::web space contracture}}.", ["R15"],
       dict(a="Incision and drainage can be performed from either a dorsal or volar, or more commonly, a combined approach, but should avoid running parallel to the first webspace to avoid a first-webspace contracture." + NL + B + "We avoid a dorsal transverse incision owing to the risk of web space contracture." + GR2),
       x="thenar crease approach: recurrent motor branch of the median nerve at risk", tags=[TG2]),
 _card("Patients with herpetic whitlow are most contagious in the first {{c1::2 weeks}} of symptoms because of viral shedding.", ["L5"],
       dict(g="Patients are extremely contagious in the first 2 weeks of symptoms because of viral shedding." + G)),
 _card("In a child, herpetic whitlow arises by sucking a digit during herpetic {{c1::gingivostomatitis}}.", ["R27"],
       dict(a="In a child with herpetic gingivostomatitis, the thumb or finger can become inoculated by sucking." + GR2), tags=[TG2]),
 _card("In septic arthritis, articular destruction from proteolytic enzymes begins within the first {{c1::24 hours}}.", ["L14", "R20"],
       dict(a="Articular destruction from proteolytic enzymes and toxins that degrade glycosaminoglycans begins in the first 24 hours of infection. The principle of treatment for all septic joints is prompt surgical drainage." + GR2), tags=[TG2]),
 _card("Fungal necrotizing fasciitis has less swelling and erythema, but the tissue feels {{c1::woody and indurated}}.", ["R29"],
       dict(a="Fungal necrotizing fasciitis. Clinically, there is less swelling and erythema, but the tissue feels woody and indurated. There are superficial areas of black necrotic tissue." + GR2),
       x="black necrotic eschar", tags=[TG2]),
 _card("For paronychia in a nail biter, a penicillin with a beta-lactamase inhibitor better covers {{c1::Eikenella corrodens}}.", ["R3", "L1"],
       dict(a="Empirical therapy usually is a first-generation cephalosporin. For patients who are noted to be nail biters, a penicillin with a beta lactamase inhibitor may be a better antibacterial agent to cover E. corrodens." + GR2),
       x="usual empirical therapy: first-generation cephalosporin", tags=[TG2]),
]

# ---------------------------------------------------------------- correction of an earlier generated card (Oct 5), kept on its GUID
_BR_OLD = "A brown recluse spider bite is treated with debridement and {{c1::dapsone}}."
_BR_NEW = "A suspected brown recluse spider bite is treated with oral {{c1::dapsone}}, reserving surgery for failed medical therapy."
_gf = f"{upd.PLANS}/ch080_guids.json"; _gm = _json.load(open(_gf))
if upd.norm(_BR_NEW) not in _gm and upd.norm(_BR_OLD) in _gm:
    _gm[upd.norm(_BR_NEW)] = _gm.pop(upd.norm(_BR_OLD)); _json.dump(_gm, open(_gf, "w"), indent=0)
for _c in NEW:
    if _c["t"] == _BR_OLD:
        _c["t"] = _BR_NEW
        _c["x"] = "hemolysis and methemoglobinemia with G6PD deficiency<br>debridement or grafting delayed until after week 6 to 8"
        _c["a"] += B + "Dapsone (a leukocyte inhibitor) should be initiated orally if a brown recluse spider bite is suspected. Dapsone is continued until the skin lesion resolves." + M52 + B + "Surgical debridement with skin grafting is indicated if medical therapy fails and the lesion is well demarcated." + M52 + B + "The skin necrosis can be active for up to 2 to 8 weeks after the bite; extensive debridement or flaps or skin grafting (or both) should be delayed until after week 6 to 8 of the necrosis." + GR52
        _c["tags"] = _c.get("tags", []) + [TM52, TG52]

# ---------------------------------------------------------------- updates to existing notes (text and Extra fixes carry a why)
def _u(g, why=None, set=None, add=None, sub=None, tags_add=(), tags_rm=()):
    d = UPD.setdefault(g, {})
    if set: d.setdefault("set", {}).update(set)
    if add:
        a = d.setdefault("add", {})
        for k, v in add.items(): a[k] = (a[k] + B if a.get(k) else "") + v
    if sub: d.setdefault("sub", {}).update(sub)
    if tags_add: d["tags_add"] = list(dict.fromkeys(d.get("tags_add", []) + list(tags_add)))
    if tags_rm: d["tags_rm"] = list(dict.fromkeys(d.get("tags_rm", []) + list(tags_rm)))
    if why: d["why"] = (d["why"] + " | " if d.get("why") else "") + why
STY = "house style: "
# --- content corrections
_u("7bz38xJF2m", "Janis calls rice bodies 'highly suspicious' for mycobacterial infection, not pathognomonic; the stem overstated the source",
   set=dict(t="At exploration, {{c1::rice bodies}} are highly suspicious for mycobacterial tenosynovitis."))
_u("k0jjEBLjST", "Extra called clindamycin's toxin suppression 'the Eagle effect'; that term is not in any source for this chapter and does not name this mechanism, so it was removed",
   set=dict(t="Clindamycin is added in necrotizing soft-tissue infection partly to suppress {{c1::exotoxin}} production.", x="inhibits bacterial protein and toxin synthesis"),
   add=dict(m="Clindamycin is excellent for anaerobes and has toxin-binding properties" + M52), tags_add=[TM52])
_u("YC5yW63Pld", STY + "parenthetical and symbol removed; review flag added because the Grabb conclusion reads against its own figures",
   set=dict(t="For necrotizing infection, the LRINEC score is more useful for {{c1::ruling out}} than for confirming disease, with specificity 72% to 93% and sensitivity 36% to 77%.",
            x="[VERIFY: a low-sensitivity, high-specificity test usually rules in better than it rules out; the card follows the Grabb sentence]"),
   add=dict(g="For extremity necrotizing infections, the LRINEC score has a sensitivity of 36% to 77% and a specificity of 72% to 93%. Therefore, it is more useful ruling out necrotizing infections of the extremity than it might be at diagnosis confirmation." + G),
   tags_add=[NR])
_u("dLsEzjdaGD", "symbol in stem; the embedded table was the published Wong 2004 table typed from memory and is replaced by Grabb Table 80.2 typed from the page; VERIFY line now names the printed anomalies",
   set=dict(t="On the LRINEC score, a composite of {{c1::8 or more}} indicates a high likelihood of necrotizing infection warranting emergent debridement.",
            x="6 to 7: intermediate, consider CT or MRI or operation<br>5 or less: low, IV antibiotics and observation<br>[VERIFY: Grabb Table 80.2 as printed gives CRP in mg/dL, a sodium row of below 35 mEq/L, creatinine of 1.6 mg/dL or more as 0 points, and the 150 mg/dL CRP row shifted one column; check against Wong 2004 before relying on single thresholds]",
            g="Patients with a composite score of 8 or more have a high likelihood of necrotizing infection, and emergent operative debridement should be prioritized. Patients with a score of 6 to 7 have an intermediate likelihood and further diagnostics, such as CT or MRI, or emergent operative intervention can be considered. Patients with scores of 5 or less have a low likelihood of a necrotizing infection, and initial intravenous (IV) antibiotics and observation may be considered." + G + B + T802,
            a='<a href="https://doi.org/10.1097/01.ccm.0000129486.35458.7d">Wong CH, et al. Crit Care Med. 2004;32(7):1535-1541</a> (PMID 15241098)'))
_u("qlopGtV2r7", STY + "parenthetical removed; the paraphrased boundaries-only table is replaced by Grabb Table 80.1 typed from the page with all four columns; its right column is cut at the page edge, hence the review flag",
   set=dict(t="Subfascial, or deep space, infections account for about {{c1::5% to 15%}} of hand infections.",
            x="[VERIFY: Grabb Table 80.1 treatment column is cut off at the printed page edge; cut words are marked with […]]",
            g="About 5% to 15% of hand infections involve the subfascial spaces." + G + B + T801), tags_add=[NR])
_u("dNkytdQSpv", None, add=dict(x="[CONFLICT: Janis ring and small finger; Green's third and fourth metacarpal heads of the dominant hand]",
   j="The fight bite is most common over the ring and small-finger metacarpal head" + JJ,
   a="The most commonly involved areas are adjacent to the third and fourth metacarpal heads of the dominant hand." + GR2), tags_add=[TG2, TJ])
_u("Ne1/gG6WjH", None, add=dict(x="[CONFLICT: Michigan 6 hours; Green's surgical delay of more than 10 hours raised amputation rates]",
   a="Surgical delay of more than 10 hours was found to result in higher rates of amputation." + GR2), tags_add=[TG2])
_u("5j3JvaG9lh", None, add=dict(x="[CONFLICT: Michigan Ch. 52 gives 80% of cat bites becoming infected]", m="80% of cat bites become infected" + M52), tags_add=[TM52])
_u("wIxv/sdI2U", STY + "parenthetical removed, same content",
   set=dict(t="Aeromonas hydrophila hand infection is treated with surgery plus {{c1::ciprofloxacin, levofloxacin, or a third-generation or later cephalosporin}}."))
_u("qGLzIB7B1T", STY + "parenthetical moved to Extra",
   set=dict(t="The first-line antibiotic adjunct for Vibrio vulnificus hand infection is {{c1::levofloxacin}}.",
            x="alternatives: doxycycline with ceftazidime, ciprofloxacin, aminoglycosides, aminopenicillins"),
   add=dict(g="Levofloxacin is a typical first-line antibiotic adjunct to debridement. Alternatives include doxycycline with ceftazidime, ciprofloxacin, aminoglycosides, and aminopenicillins." + G))
for _c in NEW:   # earlier generated cards (Oct 5) are rebuilt from NEW: additions go on the dict, not in UPD
    if _c["t"].startswith("After a pit viper bite, antivenom is given only"):
        _c["m"] = "Antivenin is not recommended for dry bites (i.e., no clinical evidence of envenomation) or if envenomation appears to be mild." + M52
        _c["tags"] = _c.get("tags", []) + [TM52]
    if _c["t"].startswith("The antidote for anthracycline extravasation") or _c["t"].startswith("Black widow venom is a neurotoxin"):
        _c["tags"] = _c.get("tags", []) + [NFIG]
_u("aXFztOaPpg", STY + "abbreviation removed from the cloze; PVL line moved to its own new card",
   set=dict(t="Community-acquired {{c1::methicillin-resistant Staphylococcus aureus}} may now be the most common pathogen among all bacterial hand infections.", x="CA-MRSA: community-acquired MRSA"))
# --- house style (A4 parentheticals, semicolons, abbreviations in clozes, symbols; C1 Extra lines as fragments)
for _g, _s in [
 ("ORic94HpZ3", dict(t="Arthroscopic washout of the septic wrist gave {{c1::fewer operations and shorter stay}} than open treatment.", x="Sammer and Shin<br>retrospective, selection bias, superiority unproven")),
 ("K4jWytcoBv", dict(t="Mycobacterium marinum hand infection is treated with clarithromycin plus {{c1::ethambutol}} for {{c2::3 to 18 months}}.", x="alternatives to clarithromycin: minocycline, trimethoprim-sulfamethoxazole, rifampin<br>Lowenstein-Jensen culture up to 8 weeks<br>may mimic carpal tunnel syndrome")),
 ("94B8kbrP7F", dict(x="many MRSA strains susceptible to trimethoprim-sulfamethoxazole, clindamycin, doxycycline, rifampin, tetracycline, erythromycin")),
 ("Z0Tdv8mnez", dict(t="Hyperglycemia in diabetes impairs {{c1::polymorphonuclear cell}} function and favors bacterial proliferation.")),
 ("W5GGp7pMSJ", dict(x="Esmarch compression can spread infection through soft-tissue planes and predispose to bacteremia")),
 ("oqSTKehzDY", dict(t="On flexor surfaces, avoid longitudinal incisions across flexion creases and use {{c1::lazy-S or Bruner zigzag}} patterns.", x="linear incisions crossing flexion creases risk function-limiting scar contracture")),
 ("jn94mDGsnr", dict(t="When obtaining cultures for hand infection, send Gram stain plus {{c1::aerobic, anaerobic, acid-fast bacilli, and fungal}} cultures.")),
 ("8Rv2AtTAZV", dict(t="Paronychia most precisely describes inflammation of the {{c1::paronychium}}, the lateral nail fold.", x="eponychia: inflammation of the eponychium, the proximal fold")),
 ("VnY5Pt1x4I", dict(t="Occupations with prolonged water or irritant exposure that risk chronic paronychia: {{c1::dishwashers, housekeepers, swimmers, florists, bartenders, gardeners}}.")),
 ("VB0KUYIv+g", dict(t="Topical {{c1::steroids}} beat oral {{c2::antifungals}} for chronic paronychia, implicating contact dermatitis.", x="Tosti")),
 ("xL00qLoI6Q", dict(t="The most common cause of drug-related paronychia is {{c1::taxanes}}, at 35% prevalence.")),
 ("0ywgEnPDuC", dict(t="Chloronychia, or green nail syndrome, is a triad of proximal paronychia, distal onycholysis, and {{c1::green discoloration}} of the nail plate.", x="green pigment lies within the nail plate, not deep to it")),
 ("b+LirtDLEL", dict(t="Chloronychia, or green nail syndrome, is most commonly caused by {{c1::Pseudomonas}}, via pigments such as {{c2::pyocyanin, pyoverdine, pyorubin}}.", x="pyoverdine: siderophore that raises iron bioavailability for Pseudomonas virulence")),
 ("8JJ/lgDZVC", dict(t="Onychomycosis, or tinea unguium, is a dermatophyte infection most commonly caused by {{c1::Trichophyton rubrum}}.", x="Trichophyton rubrum secretes keratinase as a virulence factor")),
 ("+mzsqM0Amu", dict(t="Onychomycosis is diagnosed by nail clippings showing fungal elements in the nail plate on {{c1::periodic acid-Schiff}} staining.", x="PAS: periodic acid-Schiff<br>point of care: KOH prep of nail scrapings")),
 ("rSXz8MUvKw", dict(t="The first-line oral agent for severe onychomycosis is {{c1::terbinafine}}, slightly more effective than azoles.", x="more effective than placebo, relative risk 6.0")),
 ("Qsery3t4Ha", dict(t="Griseofulvin is a {{c1::third-line}} agent for onychomycosis because of more adverse events despite efficacy similar to azoles.")),
 ("m6QN4VruUW", dict(x="as a felon swells, the septa produce a compartment syndrome-like phenomenon with rapid fingertip necrosis")),
 ("kreUGbCfR8", dict(x="early felon without abscess: oral antibiotics with or without warm soaks")),
 ("QG5/XmU2iu", dict(t="A felon without a pointing abscess gets a {{c1::midaxial}} noncontact-side incision: ulnar for index to ring, radial for small and thumb.", x="noncontact border side spares the pinch surfaces")),
 ("21Oduvu3pe", dict(x="fusiform swelling was the fourth sign, added later to the original three")),
 ("KZCVu53hkH", dict(t="For any single Kanavel sign, sensitivity is high at {{c1::91% to 97%}} but specificity only {{c2::51% to 69%}}.", x="low negative predictive value: absent Kanavel signs do not rule out pyogenic flexor tenosynovitis")),
 ("zp0yh9iq3H", dict(x="WBC, ESR, and CRP each had 100% specificity and PPV but poor NPV<br>normal markers do not rule out pyogenic flexor tenosynovitis")),
 ("prnne1hCeY", dict(t="On contrast CT, a sheath-to-tendon diameter ratio of {{c1::1.3 or more}} plus two Kanavel signs gives over 96% PPV for pyogenic flexor tenosynovitis.")),
 ("GJoUGPSYHZ", dict(t="The most common bacterial isolate in pyogenic flexor tenosynovitis is {{c1::Staphylococcus aureus}}, at 43% to 64%.")),
 ("rE4e93raz4", dict(t="In Pang Group I flexor tenosynovitis, without purulence or ischemia, there were {{c1::no}} amputations and 80% return of total active motion.")),
 ("uLAC2WpNSQ", dict(t="In Pang Group III flexor tenosynovitis, with subcutaneous purulence and digital ischemia, the amputation rate was {{c1::59%}}.")),
 ("Q7ku3YoC85", dict(x="a thumb felon can spread along the radial bursa, across Parona space, into the ulnar bursa")),
 ("y9kATuwS2Q", dict(t="The radial bursa is continuous with the flexor sheath of the {{c1::thumb}}, and the ulnar bursa with that of the {{c2::small finger}}.")),
 ("wCFB0MNWyU", dict(x="V abduction of the adjacent digits distinguishes it from a simple subcutaneous abscess")),
 ("rbm8t2ea2I", dict(t="Herpetic whitlow is an acute hand infection caused by {{c1::herpes simplex virus 1 or 2}}.")),
 ("bBM642O4XA", dict(t="Herpetic whitlow classically shows clustered {{c1::vesicles}} on an erythematous base, like dewdrops on a rose petal.")),
 ("gW7XAgMDwJ", dict(x="incision risks viremia, dissemination, viral encephalitis, or death")),
 ("52FbbcALJG", dict(t="Verruca vulgaris, the common wart, is most frequently caused by {{c1::human papillomavirus}}, a nonenveloped double-stranded DNA virus.", x="HPV types 1, 2, 4, 27, 57")),
 ("DD1l7I67Pv", dict(t="Septic wrist arthritis has a {{c1::higher}} incidence of diabetes mellitus than noninfectious inflammatory arthritis, 54% versus 8%.")),
 ("KCXe1dR/11", dict(t="As a single blood test for septic arthritis, serum {{c1::procalcitonin}} at a cutoff of 0.4 ng/mL outperforms CRP or WBC count.")),
 ("d1P8YG+4pX", dict(x="amoxicillin-clavulanate: single agent covering oral and skin flora")),
 ("PxZtcZXUNP", dict(t="{{c1::75%}} of clenched-fist injuries involve tendon, capsule, or bone, so they are explored surgically.", x="Patzakis")),
 ("goJUMTiC+u", dict(t="Antibiotic coverage for a human bite must include {{c1::Eikenella corrodens}}, with amoxicillin-clavulanate or ampicillin-sulbactam first-line.")),
 ("wo0SqCqKxq", dict(x="cat bites: about 76% of infected bites<br>dog bites: most common overall")),
 ("HJ6Kr6vz+B", dict(x="LRINEC: Laboratory Risk Indicator for Necrotizing Fasciitis")),
 ("lJnOnSb/Yy", dict(t="Empiric necrotizing-infection therapy combines an MRSA agent, a broad gram-negative agent, and an {{c1::anti-anaerobe}}.", x="vancomycin, piperacillin-tazobactam, clindamycin")),
 ("54EZv95kR7", dict(t="In clostridial gas gangrene, the {{c1::alpha toxin}}, a lecithinase, causes myonecrosis, hemolysis, and myocardial depression.")),
 ("6j3eGrow0b", dict(t="The {{c1::Cierny-Mader}} classification of osteomyelitis combines an anatomic type I to IV with a physiologic host class A, B, or C.", x="A host: normal<br>B host: local or systemic compromise<br>C host: treatment worse than the disease")),
 ("V/ts+sJdCc", dict(x="symbiotic with the medicinal leech used for congested flaps")),
 ("XWV7c0ZzRY", dict(x="risk with shark or crab bites, stingray injury, scaling-knife cuts<br>worse in warm summer water<br>immunosuppression and liver disease increase severity")),
 ("5rAR6nW1xK", dict(x="can masquerade as carpal tunnel syndrome<br>often misdiagnosed as trigger digit and worsened by steroid injection")),
 ("s8LrBtiy3s", dict(t="The treatment of choice for sporotrichosis is {{c1::itraconazole}} for 3 to 6 months.", x="classic: potassium iodide")),
 ("cdjvTnlFNE", dict(x="classic exposures: bat guano in spelunkers, bird cages")),
 ("+zVEElgVq0", dict(t="Hansen disease, or leprosy, is caused by {{c1::Mycobacterium leprae}}.", x="tuberculoid form: single anesthetic macule, positive lepromin test")),
 ("elTXNr1uPi", dict(t="Bacterial biofilms secrete an {{c1::exopolysaccharide matrix}} that shields colonies from host defenses and antibiotics.", x="also called extracellular polymeric substance")),
 ("WMUlZssEac", dict(x="antibiotic cement beads give about 1,000 times higher local concentrations than systemic antibiotics")),
 ("PBaXUxZBoS", dict(t="{{c1::Pyoderma gangrenosum}} gives painful ulcers, associates with inflammatory bowel disease, and worsens with surgery by {{c2::pathergy}}.", x="diagnosis of exclusion<br>treated with immunosuppression, not debridement")),
 ("iVIcHN87Z3", dict(t="{{c1::Sweet syndrome}}, or acute febrile neutrophilic dermatosis, presents with fever, leukocytosis, and neutrophil-infiltrated erythematous plaques.")),
 ("TWy0upqxUt", dict(t="Focal {{c1::eosinophilic myositis}} can mimic a pyogenic hand infection, with eosinophils infiltrating muscle on biopsy and blood eosinophilia.")),
 ("nugTkPtxsP", dict(t="Crystalline arthropathies, {{c1::gout and pseudogout}}, can mimic septic arthritis, so joint aspirate is always sent for crystal analysis.")),
 ("EY0Tq2mAA7", dict(x="about 20% recur<br>purulent discharge: bacterial superinfection")),
 ("2WW98NyxU4", dict(x="mean age about 47<br>fusiform swelling in 97%")),
 ]:
    _u(_g, STY + "parentheticals, semicolons, abbreviations in clozes and symbols rewritten as plain clauses, Extra lines as fragments; content unchanged", set=_s)

# ---------------------------------------------------------------- figure and table assignment, most relevant first
_PAR = ["L1", "R3", "L2", "R4", "R5"]; _CPAR = ["L3", "R6", "L4", "J95_1"]; _FEL = ["R8", "L7", "R10", "P3", "L6"]
_FTS = ["L10", "O1", "L8", "R11"]; _IRR = ["G801", "OT2", "J95_5", "R12", "OT1"]; _SA = ["L14", "R20"]; _FB = ["J95_6", "R25", "R26", "L14", "R2"]
_NF = ["R28", "L13"]; _OST = ["R24", "L16", "L17"]; _BIO = ["J95_7"]; _HPI = ["M3", "M2"]; _HSV = ["L5", "R27"]
ASSIGN = {
 # paronychia
 "BoDgCL131J": _PAR, "0kgX1ykMhB": ["L1", "R3"], "tLLcbKRrlX": ["L1", "R3"], "8Rv2AtTAZV": ["R3", "L1"], "RGL7cmqS1G": ["L1", "R3"], "FSNfHURpeq": ["L1", "L3"],
 "gg1EIoSgeF": ["L1", "R3"], "tsu50/RG1m": ["L1"], "0Zawc/Kj2H": ["L2", "R4", "R5", "R3"], "RZfeux8Xau": ["L2", "R4"], "eU4nfy282R": ["L6", "L1"],
 "+bb5gzo5Uy": ["L3"], "VnY5Pt1x4I": ["L3"], "TbPh25WxQF": ["L3"], "VB0KUYIv+g": ["L3"], "Tx8XS/7AL8": ["L3"], "7WXuBKl6FP": ["L4", "R6", "J95_1"],
 "AzaKjtW8sY": ["R7"], "6vAzdC82Hc": ["R6", "L4", "J95_1"], "J7LV2GINQH": ["L3"], "xL00qLoI6Q": ["L3"],
 # felon
 "atEkZniogP": ["R8", "L6", "R9"], "n7+TXDnzWq": ["R8", "L6"], "m6QN4VruUW": ["R8", "L7", "P3"], "LgiQqGG1Ne": ["R8", "L6"], "kreUGbCfR8": ["L7", "R10", "R9"],
 "QG5/XmU2iu": ["R10", "L7", "P3", "TG22"], "tnk/MQJ3rQ": ["R10", "TG22"], "/hEatnNCmU": ["R8", "L7"],
 # flexor tenosynovitis
 "MAOWRDscqM": _FTS, "W7cgANwO11": _FTS, "2WW98NyxU4": ["L10"], "21Oduvu3pe": ["L10", "O2"], "eQJGEMMtMn": ["L10", "O2"], "KZCVu53hkH": ["L10"],
 "zp0yh9iq3H": ["L10"], "prnne1hCeY": ["L10", "L8"], "fdms/6PHkb": ["L10", "L8"], "GJoUGPSYHZ": ["L10", "TRP221"], "PO5dslJIut": ["L10"], "SZ5FW5qQCq": ["L10", "O2"],
 "9HqWZXrAwF": _IRR, "OZvH90g0d/": _IRR + ["OT4"], "GYhajo83fD": _IRR, "I0aTAqrkJJ": ["G801", "OT1", "J95_5", "R12", "R13", "OT2"],
 "+oFGSKUzY+": ["G801", "R11"], "3t5AOzNDSp": ["R11", "G801"], "LOSgYOFoCt": ["R11", "OT3"], "rE4e93raz4": ["R11", "G801"], "uLAC2WpNSQ": ["R11", "OT3"],
 # deep spaces
 "qlopGtV2r7": ["L11", "P1", "NT453", "R14"], "poIjpc0LOh": ["J95_2", "R14", "TG23", "NT451"], "5YRaOxbrFZ": ["J95_2", "R14", "R15"], "8/+hJZMm0k": ["J95_3", "R14", "R16", "TG23"],
 "q3KGldO7lT": ["R17", "L11", "TG23"], "ANyoQPiVhi": ["R17", "L11"], "CTE2TwNeZv": ["L11", "L9"], "h6qZF2ISIa": ["J95_4", "L8", "NT451"], "Q7ku3YoC85": ["J95_4", "O2", "L8"],
 "y9kATuwS2Q": ["L8", "O1", "J95_4", "NT453"], "wCFB0MNWyU": ["L12", "R18", "R19"], "e9cpZwylxU": ["L9", "P2"], "C+8lOvrLCM": ["J95_2", "R15"],
 "zi+EWLTrEJ": ["R14", "L11", "NT451"], "JOvPfzkw7T": ["R19", "L12"],
 # herpetic whitlow
 "EY0Tq2mAA7": _HSV, "rbm8t2ea2I": _HSV, "bBM642O4XA": _HSV, "gW7XAgMDwJ": _HSV, "O/8RML7/E6": _HSV, "9/IJ23Zq3k": _HSV, "Nzr5SyM3i8": _HSV,
 # septic arthritis
 "Ag5bajGQkT": _SA, "NNkbvgdrt+": ["L14", "J95_6", "R25"], "G8T1K9xJx9": ["L15", "R21"], "HfJeDrc2V6": _SA, "tvRgvLWQj4": ["L14"], "DD1l7I67Pv": ["L14"], "LiYk90HarK": ["L14"],
 "z9E7bnn1uF": ["L14"], "02JmWXOoPg": ["L14"], "KCXe1dR/11": ["L14"], "SXOmFLYPGx": ["L14"], "/PqFo2tIxE": _SA, "2cghgFBWni": ["L14"], "Lp8odBcXUJ": ["L14"], "ORic94HpZ3": ["L14"],
 "nf5MNlsaha": ["R20", "L14"], "9LYfMc48RR": ["R21", "R20"], "I9sCgIzSTa": ["L14"], "3XtHFJ79Qg": ["L14"], "TcKhPrNImA": ["L14", "TG21"],
 # fight bites and human bites
 "d1P8YG+4pX": _FB, "dNkytdQSpv": ["J95_6", "R25", "L14"], "98eVUehOGU": ["J95_6", "R25", "R2"], "PxZtcZXUNP": ["R25", "R26", "J95_6"], "goJUMTiC+u": ["J95_6", "TRP221", "TG21"],
 "3Vn7wYUGg5": ["J95_6", "TG21"],
 # animal bites
 "5j3JvaG9lh": ["L10"], "NgxL0/aILD": ["L10", "TRP221"], "wo0SqCqKxq": ["L10"], "Wq1ukeXtdl": ["L10"], "ObQzLf/sUh": ["L10", "TG21", "TRP221"], "xYGm4hVqS8": ["L10"],
 # necrotizing infection and gas gangrene
 "7QIdR2rVLn": _NF, "480BNWiTbQ": _NF, "89jiwVF0wo": _NF, "CO3SkifzsX": _NF, "nxT6xJ64Jy": _NF, "/mtkOA5lCI": _NF, "lJnOnSb/Yy": ["R28", "TRP221", "TG21"], "k0jjEBLjST": _NF,
 "dJyGcsFVBd": ["L13", "M2"], "HJ6Kr6vz+B": ["R28"], "dLsEzjdaGD": ["R28"], "YC5yW63Pld": ["R28"], "p8jv3j0ZEE": ["L13"],
 "VVccsw/PwJ": ["R30", "TG21"], "54EZv95kR7": ["R30"], "UmYgh3eL7O": ["R30"], "//9avvblbg": ["R29"], "ezdu45GaZF": ["R29"],
 # osteomyelitis
 "B6E2Plf5sx": ["R24", "L15"], "ngDdKfME8Q": _OST, "6j3eGrow0b": ["R24", "TG24"], "Ioxyy/sHCr": ["R24", "TG24"], "xFFJAIM6BQ": _OST,
 # organisms, principles, MRSA
 "nicD+dNYGm": ["R1"], "RncqZR2BGJ": ["R1"], "aXFztOaPpg": ["R1"], "94B8kbrP7F": ["R1", "TN151"], "0lvAy4JHVA": ["R1"], "jn94mDGsnr": ["R1"],
 "NxzJSSA31h": ["L9", "P2"], "qnFB3mrVM1": ["L9"], "a6p0gNb0xE": ["L9"], "W5GGp7pMSJ": ["L9"], "oqSTKehzDY": ["P2", "L9", "R12"], "AMuS5U1x3P": ["L9"], "Z0Tdv8mnez": ["L9"],
 "bMGVViVGbb": ["R11"], "VGOZjsO3aL": ["R11"],
 # aquatic organisms (tables now; images in pass 2 if Green's ch3 has them)
 "wIxv/sdI2U": ["TN151"], "qGLzIB7B1T": ["TN151"], "K4jWytcoBv": ["TN151"], "s8LrBtiy3s": ["TN151"],
 # biofilm, implants
 "elTXNr1uPi": _BIO, "WMUlZssEac": _BIO, "S01ACKcRhz": _BIO, "qEshfeRoso": _BIO,
 # IV drug use, injection injuries
 "6rOQBuda4j": ["L16", "M1"], "06X7W46NSg": ["L16"], "RZwyMza8UK": _HPI, "vej1QsQqII": _HPI, "D883N7jLa2": _HPI, "Ne1/gG6WjH": _HPI, "5dCJy7xZk2": _HPI,
 # mimics
 "PBaXUxZBoS": ["R35"], "nugTkPtxsP": ["R32", "R33"],
 # envenomation
 "Lt1Im5FIQX": ["V4", "V5", "TM521"], "Zjz5DIe4q2": ["V2"],
}
figrun.apply(80, NEW, UPD, K, ASSIGN, strict=False)
# notes that still have no in-scope figure: pass 2 (Green's ch3) or Needs.Figure
for _g in ["0ywgEnPDuC", "b+LirtDLEL", "GjoHk3j7b5", "TWy0upqxUt"]:
    _u(_g, tags_add=[NFIG])

FIGSCOPE = ["grabb 80", "janis 95", "michigan 48", "michigan 52", "neligan V6-15", "greens 2", "greens 52", "review_prs 22", "optech P6-04", "netter 451", "netter 453"]
FIGUSED = {"grabb9:80:80.1": "GrabbSmith9_ch80_fig80.1.png", "janis3:95:95.2": "Janis_ch95_fig95.2.png", "janis3:95:95.3": "Janis_ch95_fig95.3.png"}
FIGSKIP = {
 "greens8:2:2.22": "case-course photographs of one patient's thumb reconstruction after a bite infection, no sign, marking or step tested",
 "greens8:52:52.1": "photographs of a Megalopygidae caterpillar and a child's injury; caterpillar envenomation is not carded and not board-tested",
 "greens8:52:52.3": "species photographs of the South American rattlesnake and jararaca; the North American pit viper facts are carried by Figures 52.4 to 52.6",
 "greens8:52:52.7": "time-course photographs of one Bothrops bite treated with antivenom serum, a case course; necrosis after pit viper bites is shown by Figures 52.5 and 52.6",
 "greens8:52:52.9": "photographs of a black sea urchin and spines in skin; sea urchin injuries are not carded",
 "greens8:52:52.12": "case photographs and radiograph of one catfish laceration; venomous fish first aid is carried by Figures 52.10, 52.11 and 52.13",
 "greens8:52:52.14": "photographs of a moray eel and a bite laceration; moray eel bites are not carded",
}
TBLSCOPE = [s for s in FIGSCOPE if not s.startswith("netter")]
TBLSKIP = {}
TBLUSED = {"grabb9:80:tbl80.1": "qlopGtV2r7", "grabb9:80:tbl80.2": "dLsEzjdaGD"}
NOTES += [
 "v15 update run 2026-10-13, pass 1 of 2. Pass 2 is Green's ch3 (chronic and atypical infections) and closes the remaining mycobacterial, fungal, viral and aquatic notes.",
 "Earlier generated card Zjz5DIe4q2 (brown recluse) corrected on its own GUID: it said 'debridement and dapsone'; Michigan ch52 starts oral dapsone and reserves debridement and grafting for failed medical therapy, and Green's ch52 delays surgery until after week 6 to 8. The Hoppe line stays in the source field.",
 "CroFab: Green's ch52 says sheep-derived; the Hoppe line on Lt1Im5FIQX says 'equine antivenom' and Michigan ch52 advises skin testing with horse serum (older antivenin). Recorded on the new CroFab card as a conflict line; Lt1Im5FIQX text unchanged.",
 "Grabb Table 80.1 is cut off at the right page edge in the PDF; the treatment column is typed with […] where words are lost, and qlopGtV2r7 is flagged Needs.Review.",
 "Grabb Table 80.2 (LRINEC) is typed exactly as printed, including CRP in mg/dL, a sodium threshold of 35, creatinine 1.6 or more scoring 0, and the 150 mg/dL row shifted one column. The from-memory Wong 2004 table on dLsEzjdaGD was removed; the Wong citation is kept. Needs.Review stays.",
 "YC5yW63Pld flagged Needs.Review: Grabb concludes LRINEC is more useful for ruling out, but with sensitivity 36 to 77% and specificity 72 to 93% the usual reading is the opposite. Card keeps the Grabb sentence.",
 "Vibrio first-line: Grabb gives levofloxacin; Neligan Table 15.1 gives ceftriaxone with doxycycline or imipenem with doxycycline. Both on qGLzIB7B1T; card text follows Grabb.",
 "Needs.Figure (no figure in any scope book, generated diagram not useful): chloronychia x3 (0ywgEnPDuC, b+LirtDLEL, GjoHk3j7b5), anthracycline extravasation (sPAC0pJ9OJ), black widow (8wl5/aGmjO), eosinophilic myositis (TWy0upqxUt).",
 "Not carded: Green's case studies, nail-bed and pin-track infection rates, Mycobacterium marinum culture temperature (Janis and Michigan 31°C) waits for pass 2 so it can carry a Green's ch3 figure.",
]
