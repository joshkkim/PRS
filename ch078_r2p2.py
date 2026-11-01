# =====================================================================================================
# CH 78 UPDATE RUN 2, PASS 2 (2026-10-23): Neligan V6 ch 1 (anatomy and biomechanics), ch 2 (examination of the upper
# extremity) and ch 3 (diagnostic imaging of the hand and wrist), read in full from the PDF (column-ordered extraction,
# work/n61c.txt, n62c.txt, n63c.txt). Exec'd at the end of ch078.py after ch078_r2.py.
# Every Neligan figure of the three chapters was cropped from the page region (Neligan figures are tiled) and checked on
# contact sheets; captions are the book's captions cut, never rewritten (ch078_ncap.json). Tables typed from the page.
# =====================================================================================================
SOURCES += ["2026-10-23 update run 2, pass 2: Neligan V6 ch 1, 2 and 3 read in full; every figure of the three chapters and "
            "Tables 2.1 to 2.3 and 3.1 to 3.5 read from the pages"]
NL1 = " [Neligan V6 Ch. 1]"; NL2 = " [Neligan V6 Ch. 2]"; NL3 = " [Neligan V6 Ch. 3]"
_NC = _json.load(open(f"{P}/ch078_ncap.json"))
_WIDE = {"1.3", "1.5", "1.9", "1.10", "1.14", "1.17", "1.18", "1.19", "1.20", "1.23", "1.24", "1.26", "1.28", "1.29", "1.30", "1.31",
         "1.36", "1.40", "1.41", "1.44", "1.46", "1.47", "1.48", "1.49", "1.50", "1.52", "3.20", "3.23"}
for _n, _c in _NC.items():
    _v = _n.split(".")[0]
    _k("N" + _n.replace(".", "_"), "a", f"Neligan V6 Figure {_n}. {_c}", f"Neligan_V6_chV6-{_v}_fig{_n}.png", 550 if _n in _WIDE else 450)
_k("GSENS", "a", "Generated figure: sensory tests and their main receptors (from Neligan V6 Table 2.2 and ch 2 text).", "Gen_ch078_sensory_receptors.png", 520, [GENT])
_k("GSW", "a", "Generated figure: Semmes-Weinstein monofilament scale (from Neligan V6 Table 2.3).", "Gen_ch078_semmes_weinstein.png", 520, [GENT])

# ---------------------------------------------------------------- Neligan tables, typed from the page images
def _ntbl(cap, head, rows, foot=""):
    return f"<b>{cap}</b><br>" + TB + _row(head, True) + "".join(_row(r) for r in rows) + "</table>" + (f"<br>{foot}" if foot else "")
def _ul(items): return "<br>".join("• " + x for x in items)
NT21 = _ntbl("Neligan V6 Table 2.1. Medical Research Council scale.", ["Grade", "Physical examination findings"], [
    ["0", "No contraction"], ["1", "Flicker or trace contraction"], ["2", "Active movement with gravity eliminated"],
    ["3", "Active movement against gravity"], ["4", "Active movement against gravity and resistance"], ["5", "Normal power"]],
    "(Reproduced with permission from: Seddon HJ. Peripheral Nerve Injuries. Medical Research Council Special Report Series, 282. London: HMSO; 1954.)")
NT22 = _ntbl("Neligan V6 Table 2.2. Specific sensory testing and main receptors.", ["Test", "Perception", "Main receptor", "Type of adaptation", "Evaluation of innervation"], [
    ["Static 2PD", "Tactile", "Merkel cell", "Slowly", "Density"], ["Moving 2PD", "Tactile", "Meissner corpuscle", "Quickly", "Density"],
    ["Tune fork (250 cps)", "Vibration", "Pacinian corpuscle", "Quickly", "Threshold"], ["Tune fork (30 cps)", "Vibration", "Meissner corpuscle", "Quickly", "Threshold"],
    ["S–W test", "Pressure", "Merkel cell", "Slowly", "Threshold"]],
    "cps, Cycles per second. (Reproduced with permission from Bell-Krotosoki J, Tomancik E. The repeatability of testing with Semmes–Weinstein monofilaments. J Hand Surg. 1987;12 A:155–161.)")
NT23 = _ntbl("Neligan V6 Table 2.3. Semmes–Weinstein test.", ["Evaluator size", "Pressure force (g)", "Color", "Interpretation"], [
    ["1.65–2.83", "0.008–0.07", "Green", "Normal"], ["3.32–3.61", "0.16–0.4", "Blue", "Normal"], ["3.84–4.31", "0.6–2", "Purple", "Diminished light touch sensation"],
    ["4.56–4.93", "4–8", "Red", "Diminished protective sensation"], ["5.07–6.45", "10–180", "Red", "Loss of protective sensation"], ["6.65", "300", "Red", "Deep pressure sensation only"]],
    "(Reproduced with permission from: Bell-Krotosoki J, Tomancik E. The repeatability of testing with Semmes–Weinstein monofilaments. J Hand Surg. 1987; 12 A:155–161.)")
NT31 = _ntbl("Neligan V6 Table 3.1. Appearance of ossification centers and fusion of epiphyses in children.", ["", "Females", "Males"], [
    ["Appearance of capitate and hamate", "3 months", "3 months"], ["Appearance of distal radius ossification center", "10 months", "1 year 3 months"],
    ["Appearance of phalanges and metacarpal ossification center", "10 months to 2 years", "14 months to 3 years"],
    ["Fusion of phalangeal and metacarpal epiphyses", "13–15 years", "14–16 years"], ["Fusion of distal radius and ulna epiphyses", "15–17 years", "17–19 years"]])
NT32 = _ntbl("Neligan V6 Table 3.2. Advantages and disadvantages of ultrasound.", ["Advantages", "Disadvantages"], [[
    _ul(["No ionizing radiation", "Allows real-time and dynamic assessment by operator", "Not affected by metallic implants", "Able to guide procedures", "Relatively cheap to acquire and operate"]),
    _ul(["Very limited field of view", "Limited penetration", "Highly operator-dependent", "Limited usefulness for assessment of soft-tissue masses"])]])
NT33 = _ntbl("Neligan V6 Table 3.3. Advantages and disadvantages of computed tomography (CT).", ["Advantages", "Disadvantages"], [[
    _ul(["Quick scanning with modern machines", "Capacity to image in any anatomic plane (multiplanar imaging) and three-dimensional reconstruction",
         "Excellent for assessing complex or poorly visualized fractures in the hand and wrist", "CT angiography can be performed at the same sitting to assess the vascular tree"]),
    _ul(["Inferior to magnetic resonance imaging for imaging of soft tissue", "Requires expose to ionizing radiation", "Prone to artifacts from patient movement and implants"])]])
NT34 = _ntbl("Neligan V6 Table 3.4. Advantages and disadvantages of magnetic resonance imaging (MRI).", ["Advantages", "Disadvantages"], [[
    _ul(["Capacity to image in any anatomic plane (multiplanar imaging)", "High soft-tissue contrast with indication of tissue composition", "No ionizing radiation",
         "Acquisition of three-dimensional volume data using gradient echo sequences", "Non-invasive imaging of blood vessels and other structures without the use of contrast (e.g., MR arthrography)"]),
    _ul(["The high cost of equipment", "Image artifacts from motion and ferromagnetic objects", "Inferior to computed tomography for imaging of cortical bone",
         "Contraindicated in patients with cardiac pacemakers, aneurysm clips, metallic foreign body, claustrophobia"])]])
NT35 = _ntbl("Neligan V6 Table 3.5. Signal intensities of tissues on T1- and T2-weighted magnetic resonance images.", ["Tissue", "Signal T1-weighted image", "Signal T2-weighted image"], [
    ["Fluid (free water)", "Low", "High"], ["Fluid (proteinaceous)", "Intermediate", "High"], ["Fat", "High", "High"], ["Muscle", "Intermediate", "Intermediate"],
    ["Cartilage", "Intermediate", "High"], ["Cortical bone", "Low", "Low"], ["Bone marrow (yellow)", "High", "Intermediate"], ["Bone marrow (red)", "Low", "Intermediate"]])
for _key, _h, _num in (("NT21", NT21, "2.1"), ("NT22", NT22, "2.2"), ("NT23", NT23, "2.3"), ("NT31", NT31, "3.1"), ("NT32", NT32, "3.2"),
                       ("NT33", NT33, "3.3"), ("NT34", NT34, "3.4"), ("NT35", NT35, "3.5")):
    _t(_key, "a", _h, f"<b>Neligan V6 Table {_num}.")

# ---------------------------------------------------------------- Neligan passages
N_LT = ("Triquetrolunate ballottement test and the lunotriquetral shuck test. Purpose: To evaluate the stability of the lunotriquetral ligament. "
        "Maneuver: The examiner places his or her thumb dorsally over the triquetrum and the index finger palmarly over the pisiform bone to keep the triquetrum–pisiform unit between the thumb and index finger. "
        "The examiner then places his or her opposite thumb on the dorsum of the lunate and pushes it palmarly down. If there is triquetrolunate ligament incompetence, the examiner will feel palmar movement of the lunate and the patient will complain of pain in the wrist (Fig. 2.6)." + NL2 +
        "<br>The lunotriquetral shuck test is similar to the triquetrolunate ballottement test. The examiner’s opposite thumb pushes the palmar side of the pisiform dorsally to load the pisotriquetral joint. In lunotriquetral ligament incompetence, the triquetrum–pisiform unit is moved dorsally and the patient will complain of pain in the lunotriquetral joint (Fig. 2.7)." + NL2)
N_DRUJ = ("The deep dorsal ligament becomes taut when the forearm is supinated and the deep palmar ligament is taut when the forearm is pronated. The deep layers of the palmar and dorsal ligaments thus restrict dorsal and palmar shift of the ulnar head, respectively." + NL2 +
          "<br>The patient’s forearm is fully pronated and the examiner places his or her thumb on the palmar aspect of the ulnar head and pushes dorsally upward. If abnormal dorsal movement of the distal ulna is felt with the thumb, insufficiency of the deep layer of the palmar distal radioulnar ligament (palmar portion of the triangular ligament of the TFCC) is present. "
          "Next, the patient’s forearm is fully supinated and the examiner places his or her thumb on the dorsum of the distal ulna and pushes palmarly down. If abnormal palmar movement of the distal ulna compared with that of the opposite wrist is felt with the thumb, insufficiency of the deep layer of the dorsal distal radioulnar ligament (dorsal portion of the triangular ligament of the TFCC) is present (Fig. 2.8)." + NL2 +
          "<br>Clinical tip: Dorsal instability of the ulna is assessed with the forearm fully pronated and palmar instability of the ulna is assessed with the forearm fully supinated." + NL2)
N_FOV = ("The ulnar fovea sign. Purpose: To evaluate TFCC avulsion at the ulnar fovea and/or ulnotriquetral ligament tear. The ulnar fovea sign is positive if the patient complains of exquisite pain and tenderness when the examiner presses the soft-tissue space surrounded by the ulnar styloid process, flexor carpi ulnaris tendon, volar surface of the ulnar head, and the pisiform with the thumb tip. This tenderness must be replicable when this procedure is repeated (Fig. 2.10)." + NL2)
N_UCA = ("Ulnocarpal abutment test. Purpose: To evaluate TFCC injuries and ulnar impaction syndrome. The patient’s wrist is fully deviated ulnarly and the forearm is pronated and supinated. A patient with a TFCC injury or ulnar impaction syndrome may complain of ulnar wrist pain and a click or pop may be felt when the examiner’s thumb is placed on the ulnocarpal joint (Fig. 2.9)." + NL2)
N_PIS = ("Pisiform gliding test. Purpose: To evaluate arthritis in the pisotriquetral joint. Maneuver: The examiner palpates the pisiform and pushes it down against the triquetrum and applies shear force between the two bones. If there is arthritis in the pisotriquetral joint, the patient will feel pain in the joint during this maneuver (Fig. 2.11)." + NL2)
N_ECU = ("The ECU synergy test is a provocative test, indicating ECU tendinitis, which is often hard to distinguish from TFCC injuries." + NL2 +
         "<br>Maneuver: The patient’s forearm is held fully supinated. The examiner asks the patient to abduct all fingers and applies a counterforce to the index and small fingers sufficient to prevent abduction of the index and small fingers. A patient with ECU tendinitis will experience pain in the sixth extensor compartment (Fig. 2.12)." + NL2)
N_LUMB = ("Lumbrical-plus test. The lumbrical muscle connects the flexor digitorum profundus tendon and the radial lateral band of each extensor tendon. The PIP and DIP joints are apt to be extended when a patient with lumbrical muscle tightness intends to flex a finger. The finger flexion is thus blocked (paradoxical movement of the finger) (Fig. 2.3). This movement is often seen in the situation of FDP tendon repair using a tendon graft, which is longer than the appropriate length." + NL2)
N_INT = ("Intrinsic tightness test (Bunnell). Maneuver: The PIP joint is more easily flexed when the MCP joint is flexed than when it is extended (0° extended position) if tightness of the interosseous muscles is present (Fig. 2.2). The test can be performed using radial and ulnar deviation of the finger to distinguish between tightness of the radial and ulnar lateral bands." + NL2)
N_EXT = "Extrinsic tightness test: The PIP joint is more easily flexed when the MCP joint is kept extended than when it is flexed, signifying that tightness of the extrinsic muscles is present." + NL2
N_SENS = ("The 2PD test evaluates the tactile sensation of the skin and assesses density of the perception receptors in the skin. Stimuli generated by the static 2PD test are mainly sensed by Merkel cells (slow-adapting mechanoreceptors), while the main receptors of stimuli generated by the moving 2PD test are Meissner corpuscles (quick-adapting receptors)." + NL2 +
          "<br>The normal distance is 3 mm for the moving 2PD test and 6 mm for the static 2PD test of the fingertips. The Semmes–Weinstein test evaluates the pressure perception of the skin of the fingers and assesses the threshold of the perception receptors in the skin." + NL2 +
          "<br>The vibrotactile test also assesses the threshold of the perception receptors and is performed using two types of tuning forks with 30 cycles per second (cps) and 250 cps. Main receptors of stimuli generated by the tuning forks with 250 cps are Pacinian corpuscles, while those by the forks with 30 cps are Meissner corpuscles." + NL2)
N_SW = ("Semmes–Weinstein monofilament test. Purpose: To evaluate the pressure perception threshold of the skin. Stimuli generated by this test are mainly sensed by Merkel cells (slow-adapting mechanoreceptors). If the patient senses the pressure applied by the filament, other filaments of decreasing diameter are used until the patient no longer senses the pressure. The size of the smallest-diameter filament that can be sensed by the patient is recorded (Table 2.3)." + NL2 +
        "<br>Clinical tip: Patients have to recognize the bending pressure produced by the filaments." + NL2)
N_MOB = ("Moberg’s pick-up test. Purpose: To generally evaluate the motor and sensory function of the hand. This test is applied to patients with median nerve injuries or injuries of both the ulnar and median nerves. Maneuver: Small items such as a button, a key, and a paperclip are placed on a cloth mat. The patient is asked to pick up each item and put it into a small box as quickly as possible with their eyes open and again with their eyes closed. The times required to finish these tasks are measured (Fig. 2.16)." + NL2)
N_PHA = ("Phalen’s test. Maneuver: With the elbow in neutral position, the patient’s wrist is held in maximum palmar flexion for up to 2 min. This increases pressure on the carpal tunnel and provokes paresthesia in the area innervated by the median nerve in patients with carpal tunnel syndrome (Fig. 2.13). Maximum extension of the wrist also increases pressure on the carpal tunnel. This is called the reverse Phalen’s test." + NL2)
N_COL = ("Clinical tip: The straight portions of the bilateral collateral ligaments of the finger MCP joints tighten when the joint is in the flexed position, whereas those of the PIP joints tighten when the joints are in an extended position. The lateral instability of the MCP joints is assessed with the joint in full flexion, and the PIP joints should be checked with joint in the neutral position." + NL2 +
         "<br>It is useful to measure the opening angle of the affected joint under stress using X-rays and to compare the opening angle of the affected joint with that of the corresponding healthy joint of the opposite hand (Fig. 2.5)." + NL2)
N_CAM = ("Lateral activity in the metacarpophalangeal joints is limited by the rein-like collateral ligaments. These ligaments are loose and redundant when the metacarpophalangeal joints are in extension, allowing maximal medial and lateral deviation. As the metacarpophalangeal joint is flexed, the cam effect of the eccentrically placed ligaments and the epicondylar bowing of the collateral ligaments result in tightening and strict limitation of lateral mobility (Fig. 1.15)." + NL1 +
         "<br>The fingers that have been fixed in extension during a period of healing have had the stage set for collateral ligament shrinkage and locking of the metacarpophalangeal joints in hyperextension." + NL1)
N_ELB = ("To assess collateral ligament integrity, the elbow should be flexed by about 15°. This position relaxes the anterior capsule and unlocks the olecranon from the fossa." + NL2 +
         "<br>Varus instability of the elbow is therefore assessed with the humerus in full internal rotation and varus stress is applied to the slightly flexed joint. By contrast, valgus instability of the elbow is evaluated with the humerus in full external rotation while valgus stress is applied to the joint in slight flexion (Fig. 2.21)." + NL2)
N_MCL = ("The medial collateral ligament complex consists of three portions: the anterior bundle, the posterior bundle, and the transverse ligament. The transverse ligament is not considered functional. The posterior bundle is clinically insignificant with regard to the stability of the elbow joint. Contracture of the posterior bundle generates extension contracture of the elbow joint. The anterior bundle functions as the prime stabilizer of the elbow joint against valgus stress (Fig. 2.20)." + NL2)
N_PLRI = ("Insufficiency (loosening, rupture or laceration) of the lateral ulnar collateral ligament causes posterolateral instability of the elbow joint. Posterolateral rotatory instability (PLRI) is evaluated using the pivot shift test maneuver." + NL2 +
          "<br>The pivot shift test: The patient is placed in a supine position with the shoulder and elbow flexed at 90°. The examiner grasps the patient’s forearm in a fully supinated position and extends the elbow slowly, applying valgus and axial compressions to the joint. If the patient has lateral collateral ligament insufficiency, these maneuvers cause rotatory subluxation in the ulnohumeral joint. As the elbow joint approaches extension, the radial head is suddenly dislocated anteriorly. The prominence of the radial head disappears and a skin dimple appears. The dislocated radial head is repositioned by flexion of the elbow (Fig. 2.22)." + NL2)
N_LUCL = "Lateral ulnar collateral ligament: The lateral ulnar collateral ligament originates from the lateral epicondyle, blends with the fibers of the annular ligament and terminates at the tubercle of the crest of the supinator. It functions as a primary stabilizer of the joint when a varus stress is applied." + NL2
N_HUT = ("The medial epicondyle, lateral epicondyle, and the tip of the olecranon are located along a straight line (Hüter’s line) when the elbow is extended and form an equilateral triangle (Hüter’s triangle) when the elbow is flexed (Fig. 2.18). This feature is helpful for identifying a deformity of the distal humerus and elbow joint caused by fracture, malunion, dislocation or growth disturbances." + NL2)
N_LOAD = ("According to a cadaveric study, 80% of an axial load applied to the wrist is transmitted to the radius and 20% is transmitted to the ulna. The axial force is distributed to the radiocapitellar and ulnohumeral joints in a 60 : 40 ratio, respectively. Some 20% of an axial force applied to the radius is therefore transferred to the ulna through the interosseous membrane (IOM). After resection of the radial head, 90% of an axial load applied to the forearm is transferred through the IOM." + NL2)
N_IOM = ("The IOM is divided into three portions. Each portion contains several fibers that connect the radius and the ulna (Fig. 2.17). Distal membranous portion: Dorsal oblique band (DOB): This band functions as a stabilizer of the DRUJ, in particular by restricting a palmar shift of the ulna in the supination position. "
         "Middle ligamentous portion: Central band (CB): This is the strongest fiber of the IOM and extends from the proximal radius to the distal ulna. When the radial head removed, the CB carries 71% of the overall mechanical stiffness of the forearm." + NL2)
N_TOS = ("TOS is usually classified into two groups: neurogenic and vascular. The neurogenic group is caused by compression or irritation of the brachial plexus trunks and comprises 90% of the TOS. The lower and combined types comprise 85–90% of all patients with TOS. Some 40–50% of TOS is associated with distal compression neuropathies, such as carpal tunnel, pronator teres, cubital tunnel, and radial tunnel syndromes." + NL2 +
         "<br>The vascular group is subtyped into the venous type and arterial type. The venous type comprises 70–80% of the vascular group of TOS. This type sometimes develops into thrombosis formation in the subclavian vein (Paget–Schroetter syndrome). The arterial type comprises only 20–30% of the vascular group." + NL2)
N_TOSA = ("The brachial plexus trunks and subclavian vessels are subject to compression or irritation in three spaces at the thoracic outlet region. The most important of these spaces is the interscalene space (triangle), which is also the most proximal. The second space is the costoclavicular space. The last space is the subpectoralis minor space beneath the coracoid process just deep to the pectoralis minor tendon (Fig. 2.24)." + NL2 +
          "<br>Compression of the subclavian vein does not occur in the interscalene space because it passes anterior to the anterior scalene muscle." + NL2)
N_ADS = "Adson test: The patient is asked to inhale deeply with the chin up and tilt the neck toward the involved arm holding the breath. If the radial artery pulsation disappears or is diminished, the test is positive. This test is considered sensitive to compression in the interscalenus space (Fig. 2.25)." + NL2
N_CCT = "The costoclavicular compression test: The patient is asked to inhale deeply and hold the breath. The examiner depresses the patient’s shoulder of the involved limb. This maneuver calls attention to compression in the costoclavicular space (Fig. 2.26)." + NL2
N_WRI = "Wright test: The examiner holds the patient’s arm in 90° abduction with the elbow 90° flexed, and rotates the arm externally. If the pulsation is diminished and the symptoms are provoked by this maneuver, the test is positive. Entrapment of the neurovascular bundle at the subpectoralis minor space or the costoclavicular space can make the test positive (Fig. 2.27)." + NL2
N_ROOS = ("Roos extended arm stress test: The patient is asked to hold both arms with the shoulders in 90°-abduction and 90°-external rotation position and open and close the hands repetitively. If the patient develops any fatigue, pain, numbness or tingling in the hand or arm within 3 min, the test is positive." + NL2 +
          "<br>These provocative tests should be performed on the bilateral upper limbs and the outcomes of the involved limb should be compared with those of the opposite one, because the tests can be positive in a normal person." + NL2)
N_ALL = ("Allen’s test: The examiner releases the pressure on the radial artery while keeping pressure on the ulnar artery. The time taken for blood to return to the hand and fingers is noted. A normal interval for this process is 2–5 seconds. The procedure is repeated for the ulnar artery." + NL2 +
         "<br>Digital Allen’s test: The time taken for blood to return to the finger is noted. A normal interval for this process is ≤3 seconds. If there is no circulatory connection between the palmar digital arteries, pedicled island flap harvest should be avoided." + NL2)
N_KAP = ("Kaplan’s cardinal line is drawn from the apex of the first webspace to the distal edge of the pisiform bone (see Fig. 1.1). Two longitudinal lines are drawn from the ulnar aspect of the middle finger and the ulnar aspect of the ring finger. The intersection of the cardinal line and the longitudinal line from the ulnar side of the middle finger corresponds to the motor branch of the median nerve. "
         "The intersection of the cardinal line and the longitudinal line from the ulnar side of the ring finger corresponds to the hook of the hamate. The motor branch of the ulnar nerve is found on the cardinal line, equidistant between the hamate and pisiform." + NL1)
N_FDP = ("Box 1.5 Independent and common flexor muscles: The flexor profundi to the third, fourth, and fifth fingers work from a common muscle belly. The independent function of the index profundus frees the index finger for use with the thumb to manipulate an object grasped by the vise-like ulnar unit. Independence of action is well developed in the superficialis muscles and the intrinsic muscles." + NL1)
N_VIN = ("The vincula brevia form the residual mesotenon at the sites of insertion of the profundus and superficialis tendons on the phalanges (Fig. 1.37). The vincula longa are the flexible, vessel-carrying bands to each tendon in the area where the complete mesotenon has disappeared (Fig. 1.38)." + NL1 +
         "<br>The longitudinal blood supply to a tendon comes from its musculotendinous junction and its insertion site into bone. The segmental blood supply derives from the mesotenon where a mesotenon exists and from the vincula within the digital sheaths. It is now clear that synovial fluid within the sheath supplies nutrition to the tendon much as synovial fluid in a joint supports cartilage." + NL1)
N_MUS = ("The force–length relationship of muscle (sometimes called the Blix curve) indicates that there is an optimal length of the fiber at which maximal force can be produced, and it drops at longer or shorter fiber lengths (Fig. 1.32). Thus, the length at which the muscle is placed in reconstructive surgeries or tendon transfers can greatly influence the force the muscle can produce postoperatively." + NL1 +
         "<br>The force–velocity relationship of muscle indicates that muscle force drops greatly from its isometric level when muscle fibers shorten rapidly during concentric contractions, and rises to a plateau almost double its isometric level when muscle fibers lengthen rapidly during eccentric contractions." + NL1)
N_MA = ("The moment arm of a tendon about an axis of rotation of a joint is defined as the shortest distance between the axis of rotation and the tendon as it crosses the joint (Fig. 1.34). The greater the moment arm, the greater the excursion of a tendon (and change in length of a muscle) that accompanies a given angle of rotation of the joint. Similarly, the moment of force (rotational action) of a tendon force about an axis of rotation increases with the magnitude of the moment arm of the tendon." + NL1)
N_CHR = ("The carpal height ratio (Fig. 3.16) gives a measure of the distance between the distal articular surface of the radius to the proximal articular surface of the third metacarpal base. A loss of this distance is seen in collapse of a carpal bone, for example Kienbock’s disease (avascular necrosis [AVN] of the lunate) or in malrotation of the carpal bones, for example in rheumatoid arthritis or scapholunate (SL) dissociation. A ratio is used instead of actual dimensions to correct for variability in carpal bone sizes." + NL3)
N_DYN = ("In milder forms of instability, application of loads and/or positioning of the wrist are necessary to bring out these dynamic changes in carpal relationships. The clenched-fist PA series of the wrist is one technique used to diagnose dynamic carpal instability (Fig. 3.24)." + NL3)
N_ABU = ("Ulnar abutment syndrome is a common cause of ulnar-sided wrist pain. The use of a clenched-fist pronated view of the wrist enhances the ulnar variance and may demonstrate the abutment (Fig. 3.25)." + NL3)
N_ABU2 = ("Ulnocarpal abutment: This is a degenerative condition related to excessive load-bearing across the ulnar side of the wrist. An ulna positive variance may be present. Radiography may be normal or may show subchondral cyst formation in the lunate and/or triquetrum. Stress films can demonstrate dynamic increase in ulnar length relative to the radius (pronated grip film of the wrist). "
          "MRI shows foci of low signal intensities in the lunate and triquetrum and occasionally in the ulnar head, reflecting chondromalacia. On FS STIR or FS T2-weighted sequences, these same areas show bright signal intensities from bone marrow edema or secondary to the presence of cyst formation (Fig. 3.40)." + NL3)
N_OSS = ("All carpal bones and epiphyses in the hand lack ossification in the newborn. The ossification centers then appear in a well-recognized sequence, as detailed in Table 3.1. The staggered ossification of the various carpal bones (Fig. 3.11) and the presence of the growth plate may confuse the examiner as to whether a fracture is present or not." + NL3)
N_SH = "Growth plate-related injuries are common in children. These injuries can be classified according to the system described by Salter and Harris (Fig. 3.12). The Salter–Harris type II fracture injury is the most common type of growth plate injury seen in the hand." + NL3
N_PA = "The three basic radiographs to evaluate the hand are: posteroanterior (PA), oblique, and true lateral views." + NL3 + "<br>For the hand radiograph, the beam is centered over the midshaft of the third metacarpal. For the wrist radiograph, it is centered over the capitate (Fig. 3.1)." + NL3
N_OBL = "The oblique view of the hand is useful to assess the metacarpals, as a true lateral view of the hand will lead to an overlapping of the second to fifth metacarpals. In the common boxer’s or fifth metacarpal neck fracture, this view allows an assessment of the amount of angulation of the fracture." + NL3
N_CMC = ("In a normal hand X-ray the second to fifth CMCJs should be clearly visible on the PA view (Fig. 3.6). The loss of these features in the second to fifth CMCJs is usually due to a fracture dislocation of one or more of the CMCJs. In subluxation of the fifth CMCJ, the base of the fifth metacarpal is usually offset ulnarly compared to the hamate (Fig. 3.7). "
         "The true lateral of the hand provides a useful way to assess the CMCJ for any signs of dislocation and oblique views may also be helpful; if the diagnosis is still uncertain, a CT scan of the hand including the CMCJs will confirm the diagnosis." + NL3)
N_BOX31 = ("Box 3.1 Special hand and thumb views. Brewerton view: Purpose: To obtain tangential views of the metacarpal heads – for evaluation of metacarpal head fractures and erosive changes in rheumatoid arthritis. Positioning: With the palm facing up, the MCPJs are flexed 65° with the posterior aspect of the fingers in contact with the cassette, and beam angled at 15° from the ulnar side of the hand." + NL3 +
           "<br>Betts/Gedda view: Purpose: To obtain a true lateral view of the TMCJ, and see the trapezium in profile. Positioning: Palm of the hand must be placed flat on the cassette with the hand and forearm pronated, with the beam is then directed 5–10° distal to proximal." + NL3 +
           "<br>Robert’s view: Purpose: To obtain a true AP view of the TMCJ. Positioning: The hand and forearm is hyperpronated such that the dorsum of the thumb lies on the cassette, with the beam angled 15° from the vertical." + NL3 +
           "<br>Betts view will allow all four articulations of the trapezium to be visible without overlap (Fig. 3.10)." + NL3)
N_OA = "Osteoarthritis commonly affects the interphalangeal joints and thumb CMCJs. It is often demonstrable on radiographs by narrowing of the joint space, subchondral sclerosis, osteophytes, and deformity (Fig. 3.8)." + NL3
N_DRUJX = ("A proper PA and lateral radiograph of the wrist is the first necessary imaging for the evaluation of a suspected distal radioulnar joint (DRUJ) instability. Radiographic findings associated with this injury include widening of the DRUJ, a fracture of the ulnar styloid base, or a displaced fracture from the ulnar fovea. On the lateral view, there is loss of the normal radioulnar overlap. "
           "A comparison radiograph of the contralateral normal wrist is helpful if the findings are unclear. The application of volar or dorsal-directed stress is also helpful in cases of suspected DRUJ instability (Fig. 3.19)." + NL3)
N_DRUJCT = ("CT is also helpful in suspected DRUJ instability. Bilateral axial cut CT scans of the wrists in the neutral, pronated, and supinated position provide critical information to allow better evaluation of these injuries (Fig. 3.33)." + NL3 +
            "<br>DRUJ instability and tendinopathies: CT is the preferred imaging modality for DRUJ instability and subluxation. MRI, however, allows visualization of the ligaments and the insertion of the TFCC into the fovea, which contributes to stability of the DRUJ." + NL3)
N_US = ("Beyond its accessibility and lack of radiation exposure, one additional advantage of ultrasound over other forms of advanced imaging, like CT scanning or MRI, is that it allows dynamic and real-time assessment." + NL3 +
        "<br>One major advantage of musculoskeletal ultrasound is the ability to do real-time and dynamic assessments. An area in the hand and wrist where this is particularly useful is in the assessment of tendons. For example, flexor tendon bowstringing due to pulley rupture can be dynamically demonstrated on ultrasound by the patient. Tendinopathies, partial and complete tendon tears, or lacerations can also be demonstrated (Fig. 3.30)." + NL3)
N_USG = ("In assessment of masses, ultrasound is most useful for differentiating ganglia from other solid masses in the wrist. As ganglions are the most common wrist and hand mass, the use of ultrasound is more informative than plain radiographs and sufficient imaging assessment, unless atypical features (heterogeneity, solid lesions) are found. In the latter case, MRI should be performed." + NL3 +
         "<br>Differentiation of different soft-tissue tumors of the hand and wrist, apart from ganglia, is also inadequate. However, with ganglion being the most common cause of tumors in the hand, ultrasound would be an ideal first-line investigation." + NL3)
N_USS = "The Stener lesion is an important surgical indication in the acute ulnar collateral ligament injury of the thumb metacarpophalangeal joint. Ultrasound has been shown to be excellent at differentiating Stener lesions from non-displaced UCL tears." + NL3
N_USC = ("Ultrasonography of the carpal tunnel may be helpful to assess compressive neuropathies. The median nerve is enlarged in carpal tunnel syndrome, with changes in the echogenicity of the nerve. The most consistent finding across the studies is the increase of the cross-sectional area of the median nerve at the level of the pisiform bone. "
         "Although nerve conduction studies have been shown to have greater diagnostic sensitivity than ultrasound, the high positive predictive value of ultrasound makes it suitable as a screening test." + NL3)
N_CT = ("CT is useful in evaluation of the hand and wrist for bony and joint injuries that are not well visualized or assessed using radiographs. Examples of these include scaphoid fractures, CMC joint injuries, and other articular fractures (Fig. 3.31)." + NL3 +
        "<br>Radiography can over- and underestimate the articular step-off in 30% of intra-articular fractures. CT scans of the wrist can improve assessment, which has an impact on clinical decision-making (Fig. 3.32)." + NL3)
N_CTS = ("In the management of scaphoid fractures, CT scan is useful in evaluating fracture union, as plain radiography has been shown to have poor interobserver agreement for assessing scaphoid union. CT scans along the long axis of the scaphoid improve the ability to evaluate the scaphoid for fractures, and assess for any displacement or humpback deformity." + NL3)
N_OCC = ("Occult scaphoid and carpal fractures: MRI is the most sensitive and specific imaging modality for occult scaphoid fractures, although its cost may be greater or equitable compared to the classic diagnostic algorithm. An area of a linear band of low signal intensity on T1-weighted sequences, coupled with an area of high signal intensity on FS T2-weighted sequences or STIR sequences, has the highest combined sensitivity and specificity." + NL3 +
         "<br>In one study, multidetector CT was shown to be as effective as MRI in the detection of such occult fractures." + NL3)
N_MRW = ("Free water has long T1 and T2 relaxation times. Hence it typically shows low signal intensity on T1-weighted images and high signal intensity on T2-weighted images. Water that is not free is usually bound to proteins which inhibit motion. This preferentially shortens the T1 relaxation time more than the T2 relaxation time, hence the T1 signal is usually of intermediate to high intensity. Examples of proteinaceous fluid include abscesses, synovial fluid, and purulent collections." + NL3)
N_GAN = ("Ganglia show low to intermediate signals on T1-weighted images and high signals on T2-weighted images. They may be uniloculated or multiloculated and contain proteinaceous synovial fluid. A ganglion shows no enhancement on administration of intravenous gadolinium; however, its capsule and septa will usually show enhancement. "
         "Ganglion cysts occurring in “classic” locations such as the dorsum of the wrist can usually be diagnosed clinically and do not require MRI. However, MRI is especially useful to locate occult ganglion cysts too small to palpate." + NL3)
N_GCT = ("Giant cell tumors of the tendon sheath (GCTTS): Synonymous with focal pigmented villonodular synovitis, these benign tumors of synovial origin typically occur in the digits over the volar aspect, and arise from the tendon sheath, joint capsule, fascia, or ligaments. They contain multinucleated giant cells and have intra- and extracellular hemosiderin deposition. "
         "On MRI, GCTTS appear as solid masses, hypointense on both T1- and T2-weighted images. The low signal is due to the paramagnetic effect of hemosiderin deposition. Uniform enhancement is seen following administration of intravenous gadolinium contrast (Fig. 3.35)." + NL3)
N_ENC = ("Enchondromas are the most common benign tumors of bone that are found in the hand. Problems associated with enchondromas are pathological fractures and the rare occurrence of malignant transformation. Radiography demonstrates a lytic expansile lesion with a clear zone of transition and speckled calcifications. On MRI, they appear as high-signal-intensity lobulated tumors on fat suppression (FS) STIR and T2-weighted sequences. They show low to intermediate signal intensity on T1-weighted sequences." + NL3 +
         "<br>Enchondromas are common benign bony tumors in the hand. They can result in pathological fractures, so an assessment of the bone for such pathology should be done, particularly if the trauma resulting in the injury is trivial (Fig. 3.4)." + NL3)
N_OST = "Osteomyelitis: MRI has the advantage of discriminating marrow abnormalities from joint and soft-tissue changes. Areas of marrow involvement will show low signal on T1-weighted sequence and high signal intensity on T2-weighted sequence." + NL3
N_TFC = ("The gold standard for evaluation of TFCC injuries is arthroscopy. MRI has been increasingly used for imaging the TFCC. With the advent of 3.0-T MRI machines, the sensitivity and specificity of MRI for detection of TFCC lesions exceed that of 1.5-T machines." + NL3 +
         "<br>Acute tears of the TFCC resulting in detachment from the fovea or detachment from its radial border can result in DRUJ instability." + NL3)
N_KIE = ("Kienbock’s disease: A negative ulnar variance has been shown to be associated with an increased risk of Kienbock’s disease. MRI is of value in detecting early disease, prognosticating, and for monitoring revascularization of the lunate following treatment. AVN of the lunate is suggested by low signal intensity on T1-weighted sequence as marrow is replaced by fibrous tissue." + NL3)
N_VAS = ("Digital subtraction angiography (DSA) is the gold standard for vascular imaging of the extremities. Improvements in CT angiography and magnetic resonance angiography (MRA) make them increasingly viable alternatives in vascular imaging of the upper extremity." + NL3 +
         "<br>MRA has the potential to depict pathologic change in vessels of up to 1 mm in diameter and can reliably show the superficial and deep palmar arches of the hand (Fig. 3.42). MRA is useful in patients with renal impairment where intravascular ionic contrast could cause further nephrotoxic damage, as well as in pediatric patients." + NL3)
N_UV = ("The ulnar variance provides a measure of the height difference between distal radius and ulnar articular surfaces. There are several ways to measure the ulnar variance. We prefer the technique of the perpendiculars (Fig. 3.17). It is easy to perform and has been shown to have higher intra- and interobserver reliability." + NL3)
N_IND = "Carpal indices (Fig. 3.23): Normal scapholunate angle 30–80°. Capitolunate angle: normal is ±15°. Radiolunate angle: dorsal tilt of >15° DISI." + NL3
N_DISI = ("In SL instability, this is typically seen as a dorsal intercalated segmental instability deformity (Fig. 3.22) with an increase in the SL angle, and dorsal tilt in the radiolunate angles (Fig. 3.23)." + NL3)

# ---------------------------------------------------------------- new cards (pass 2)
NEW += [
# examination: intrinsic and extrinsic tightness, lumbrical plus
N("In intrinsic tightness, the PIP flexes more easily with the MCP joint {{c1::flexed::flexed/extended}} than with it extended.", ["N2_2", "N1_43"],
  x="extrinsic extensor tightness: the reverse", a=N_INT),
N("In extrinsic extensor tightness, the PIP flexes more easily with the MCP joint {{c1::extended::flexed/extended}} than with it flexed.", ["N1_43", "N2_2"],
  x="intrinsic tightness: the reverse", a=N_EXT + "<br>" + _NC["1.43"] + NL1),
N("In a {{c1::lumbrical-plus}} finger, attempted flexion paradoxically extends the IP joints, as after an FDP tendon graft that is {{c2::too long}}.", ["N2_3"], a=N_LUMB),
# examination: joint stability
N("Collateral ligament stability is tested with the finger MCP joint in full {{c1::flexion}} and the PIP joint in {{c2::neutral}}.", ["N2_4", "N2_5", "N1_15"],
  x="MCP collaterals tight in flexion; PIP collaterals tight in extension", a=N_COL),
N("The MCP collateral ligaments are lax in extension and tight in {{c1::flexion}} because of the {{c2::cam}} effect of the metacarpal head.", ["N1_15", "N2_4"],
  x="MCP immobilized in extension: collateral shrinkage, MCP extension contracture", a=N_CAM),
N("The lunotriquetral {{c1::ballottement}} and {{c1::shuck}} tests assess the stability of the {{c2::lunotriquetral}} ligament.", ["N2_6", "N2_7"], a=N_LT),
N("Dorsal instability of the ulnar head is tested with the forearm fully {{c1::pronated::pronated/supinated}}, when the deep palmar radioulnar ligament is taut.", ["N2_8"],
  x="palmar instability: tested in full supination (deep dorsal ligament taut)", a=N_DRUJ),
N("Reproducible tenderness between the ulnar styloid, FCU, ulnar head, and pisiform is the {{c1::ulnar fovea}} sign of foveal {{c2::TFCC}} disruption.", ["N2_10"],
  x="also ulnotriquetral ligament tear", a=N_FOV),
N("The ulnocarpal abutment test loads the wrist in full {{c1::ulnar deviation}} while the forearm is pronated and supinated.", ["N2_9", "N3_25"],
  x="pain or click: TFCC injury or ulnar impaction syndrome", a=N_UCA),
N("The {{c1::pisiform gliding}} test, shearing the pisiform against the triquetrum, detects {{c2::pisotriquetral}} arthritis.", ["N2_11"], a=N_PIS),
N("In the {{c1::ECU synergy}} test, resisted finger abduction with the forearm fully {{c2::supinated}} causes sixth compartment pain.", ["N2_12"],
  x="ECU tendinitis, often hard to tell from a TFCC injury", a=N_ECU),
# examination: sensibility
N("Static two-point discrimination mainly tests {{c1::Merkel cells}}, and moving two-point discrimination tests {{c2::Meissner corpuscles}}.", ["GSENS", "NT22"],
  x="normal: static 6 mm, moving 3 mm", a=N_SENS, tags=[GENT]),
N("The 250 cps tuning fork mainly tests {{c1::Pacinian}} corpuscles, and the 30 cps fork tests {{c2::Meissner}} corpuscles.", ["GSENS", "NT22"], a=N_SENS, tags=[GENT]),
N("Two-point discrimination measures receptor {{c1::density}}, whereas Semmes-Weinstein and vibration testing measure {{c2::threshold}}.", ["GSENS", "NT22"],
  x="2PD: best test after nerve laceration", a=N_SENS + "<br>The results of the 2PD test reflect the functions of multiple sensory receptors in the skin. This test is best for evaluation of nerve lacerations." + NL2, tags=[GENT]),
N("A Semmes-Weinstein monofilament of {{c1::5.07}} or greater marks loss of {{c2::protective}} sensation.", ["GSW", "NT23"],
  x="6.65: deep pressure only; 2.83 or less: normal", a=N_SW, tags=[GENT]),
N("The {{c1::Moberg pick-up}} test times picking up small objects with the eyes open and closed, after {{c2::median}} nerve injury.", ["N2_16"], a=N_MOB),
N("Median paresthesias provoked by maximal wrist extension form the {{c1::reverse Phalen}} test.", ["N2_13"], a=N_PHA),
N("A normal digital Allen test refills the finger in {{c1::3 seconds}} or less.", ["N1_46", "T20"],
  x="wrist Allen test: normal 2 to 5 seconds<br>no digital connection: avoid a pedicled island flap", a=N_ALL),
# forearm and elbow
N("About {{c1::80%}} of the axial load at the wrist passes to the radius, and the elbow shares it radiocapitellar to ulnohumeral {{c2::60:40}}.", ["N2_17", "N1_10"], a=N_LOAD),
N("After radial head resection, about {{c1::90%}} of the forearm axial load passes through the {{c2::interosseous membrane}}.", ["N2_17"],
  x="central band: 71% of forearm stiffness after radial head removal", a=N_LOAD + "<br>" + N_IOM),
N("The {{c1::dorsal oblique band}} of the interosseous membrane stabilizes the DRUJ, restricting palmar ulnar shift in supination.", ["N2_17"], a=N_IOM),
N("Elbow valgus instability is tested with the humerus in full {{c1::external::internal/external}} rotation and the elbow flexed about {{c2::15°}}.", ["N2_21"],
  x="varus: humerus in full internal rotation<br>15° of flexion relaxes the anterior capsule and unlocks the olecranon", a=N_ELB),
N("The {{c1::anterior bundle}} of the elbow medial collateral ligament is the prime stabilizer against valgus stress.", ["N2_20"],
  x="posterior bundle contracture: elbow extension contracture", a=N_MCL),
N("Insufficiency of the {{c1::lateral ulnar collateral}} ligament causes posterolateral rotatory instability, shown by the {{c2::pivot shift}} test.", ["N2_19", "N2_22"],
  a=N_PLRI + "<br>" + N_LUCL),
N("The elbow pivot shift test extends the elbow with the forearm fully {{c1::supinated}} under {{c2::valgus}} and axial load.", ["N2_22"],
  x="near extension the radial head dislocates and a skin dimple appears", a=N_PLRI),
N("The epicondyles and olecranon tip lie in a straight line in extension and form an {{c1::equilateral triangle}} in flexion, the {{c2::Hüter}} triangle.", ["N2_18"], a=N_HUT),
# thoracic outlet
N("{{c1::Neurogenic}} thoracic outlet syndrome makes up about {{c2::90%}} of cases.", ["N2_24"],
  x="vascular: venous 70 to 80%, arterial 20 to 30%", a=N_TOS),
N("The three thoracic outlet spaces are the {{c1::interscalene}}, {{c1::costoclavicular}}, and {{c1::subpectoralis minor}} spaces.", ["N2_24"],
  x="interscalene: most important and most proximal", a=N_TOSA),
N("Venous thoracic outlet syndrome with subclavian vein thrombosis is {{c1::Paget-Schroetter}} syndrome.", ["N2_24"],
  x="the subclavian vein passes anterior to the anterior scalene, so it is not compressed in the interscalene space", a=N_TOS + "<br>" + N_TOSA),
N("The {{c1::Adson}} test, deep inspiration with chin up and neck tilted toward the arm, is sensitive to {{c2::interscalene}} compression.", ["N2_25"],
  x="positive: radial pulse disappears or diminishes", a=N_ADS),
N("Holding a deep breath while the examiner depresses the shoulder is the {{c1::costoclavicular compression}} test.", ["N2_26"], a=N_CCT),
N("The {{c1::Wright}} test, arm abducted 90° and externally rotated, detects costoclavicular or {{c2::subpectoralis minor}} entrapment.", ["N2_27"], a=N_WRI),
N("The Roos extended arm stress test is positive if symptoms appear within {{c1::3 minutes}} of repeated hand opening and closing.", ["N2_24"],
  x="shoulders 90° abducted and 90° externally rotated<br>TOS tests can be positive in normal people: compare both sides", a=N_ROOS),
# anatomy and biomechanics
N("Kaplan cardinal line meets a line from the ulnar side of the middle finger at the {{c1::motor branch of the median nerve}}.", ["N1_1"],
  x="line from the ulnar side of the ring finger: hook of hamate", a=N_KAP),
N("The FDP to the {{c1::index}} finger has an independent muscle belly, while the long, ring, and small FDPs share a {{c2::common}} belly.", ["N1_37", "N1_31"],
  a=N_FDP + "<br>The profundus flexors are not as independent, since there is a common muscle for the long, ring, and little finger profundus tendons, and a variable degree of interconnection between these and the index finger profundus." + NL1),
N("The vincula {{c1::brevia}} lie at the flexor tendon insertions, and the vincula {{c2::longa}} are the flexible bands where the mesotenon has disappeared.", ["N1_38", "N1_37"], a=N_VIN),
N("Within the digital sheath, flexor tendons receive segmental vessels from the {{c1::vincula}} and nutrition from {{c2::synovial fluid}}.", ["N1_38"], a=N_VIN),
N("On the {{c1::Blix}} force-length curve, muscle force is maximal at an optimal fiber length and falls at longer or shorter lengths.", ["N1_32"],
  x="tension at which a transfer is set changes its postoperative force", a=N_MUS),
N("In fast eccentric contraction, muscle force rises to a plateau almost {{c1::double}} its isometric level.", ["N1_33"],
  x="fast concentric contraction: force falls well below isometric", a=N_MUS),
N("A tendon's moment arm is the shortest distance from the joint's {{c1::axis of rotation}} to the tendon.", ["N1_34"],
  x="larger moment arm: more excursion per degree and more moment of force", a=N_MA),
# radiographs
N("The PA wrist radiograph is centered over the {{c1::capitate}}, and the PA hand radiograph over the {{c2::third metacarpal}} midshaft.", ["N3_1"], a=N_PA),
N("The {{c1::oblique}} hand view separates the metacarpals and shows the angulation of a fifth metacarpal neck fracture.", ["N3_2"],
  x="true lateral: metacarpals overlap", a=N_OBL),
N("In fifth CMC joint subluxation, the fifth metacarpal base is offset {{c1::ulnarly}} from the hamate on the PA view.", ["N3_7", "N3_6"],
  x="normal PA: second to fifth CMC joints clearly seen; uncertain: CT", a=N_CMC),
N("The {{c1::Betts}} view, hand pronated flat with the beam 5-10° distal to proximal, shows the trapezium and TMC joint in profile.", ["N3_10"],
  x="Robert view: hyperpronated, thumb dorsum on the cassette, true AP of the TMC joint", a=N_BOX31),
N("The {{c1::Robert}} view, with the hand hyperpronated and the thumb dorsum on the cassette, is a true AP of the trapeziometacarpal joint.", ["N3_9"], a=N_BOX31),
N("Radiographic osteoarthritis shows joint-space narrowing, subchondral {{c1::sclerosis}}, {{c1::osteophytes}}, and deformity.", ["N3_8", "N3_9"],
  x="hand: interphalangeal joints and thumb CMC joint", a=N_OA),
N("Carpal height ratio, carpal height divided by {{c1::third metacarpal length}}, is normally {{c2::0.54}}.", ["N3_16"],
  x="± 0.03<br>reduced: Kienböck disease, SL dissociation, rheumatoid arthritis", a=N_CHR),
N("Ulnar variance is measured on a true {{c1::neutral}} PA view of the wrist, by the method of {{c2::perpendiculars}}.", ["N3_17", "N1_11"], a=N_UV),
N("A {{c1::clenched-fist}} PA view widens the scapholunate interval in dynamic SL instability.", ["N3_24"], a=N_DYN),
N("A {{c1::pronated}} clenched-fist view increases positive ulnar variance and may show ulnocarpal abutment.", ["N3_25", "N1_11"], a=N_ABU),
N("Ulnocarpal abutment may show subchondral cysts in the {{c1::lunate}} and/or triquetrum on radiographs, with edema on STIR MRI.", ["N3_40", "N1_11"],
  x="positive ulnar variance often present", a=N_ABU2),
N("{{c1::Negative}} ulnar variance is associated with an increased risk of Kienböck disease.", ["N3_41", "N3_17"],
  x="MRI: low T1 signal in the lunate as marrow is replaced by fibrous tissue", a=N_KIE),
N("On a true lateral wrist view, dorsal DRUJ subluxation shows loss of the normal {{c1::radioulnar overlap}}.", ["N3_19", "N3_13"],
  x="also: DRUJ widening, ulnar styloid base fracture, displaced foveal fracture", a=N_DRUJX),
N("Normal capitolunate angle is within {{c1::±15°}}, and a radiolunate dorsal tilt over {{c2::15°}} indicates DISI.", ["N3_23", "N3_22"], a=N_IND + "<br>" + N_DISI),
N("In carpal ossification, the {{c1::triquetrum}} follows the capitate and hamate and precedes the lunate.", ["N3_11", "NT31"],
  x="capitate and hamate: about 3 months", a=N_OSS + "<br>" + _NC["3.11"] + NL3),
N("The growth plate is {{c1::proximal}} in the phalanges and first metacarpal, but {{c2::distal}} in the other four metacarpals.", ["N3_11"], a=_NC["3.11"] + NL3),
N("{{c1::Salter-Harris type II}} is the most common growth plate injury in the hand.", ["N3_12"], a=N_SH),
# ultrasound, CT, MRI, angiography
N("Ultrasound's distinctive advantage over CT and MRI is {{c1::real-time dynamic}} assessment, such as of flexor tendon bowstringing.", ["N3_30", "NT32"],
  x="limits: small field of view, operator-dependent, poor for soft-tissue tumors other than ganglia", a=N_US),
N("Ultrasound is the ideal first-line imaging for a {{c1::ganglion}}, the most common hand and wrist mass.", ["N3_34", "NT32"],
  x="atypical features (heterogeneous or solid): MRI", a=N_USG),
N("Ultrasound reliably distinguishes a {{c1::Stener}} lesion from a nondisplaced thumb UCL tear.", ["N3_37"], a=N_USS),
N("In carpal tunnel syndrome, ultrasound shows an enlarged median nerve cross-sectional area at the level of the {{c1::pisiform}}.", ["N1_51"],
  x="nerve conduction studies are more sensitive; ultrasound has a high positive predictive value", a=N_USC),
N("{{c1::CT}} is the preferred imaging for DRUJ instability, with bilateral axial cuts in neutral, pronation, and supination.", ["N3_33", "NT33"],
  x="MRI shows the ligaments and the foveal TFCC insertion", a=N_DRUJCT),
N("Radiographs misjudge articular step-off in {{c1::30%}} of intra-articular distal radius fractures, so CT is added.", ["N3_32", "N3_31", "NT33"], a=N_CT),
N("For judging scaphoid fracture {{c1::union}}, CT is preferred because radiographs have poor interobserver agreement.", ["N3_20", "NT33"],
  x="CT along the long axis of the scaphoid: displacement, humpback deformity", a=N_CTS),
N("{{c1::MRI}} is the most sensitive and specific imaging for an occult scaphoid fracture.", ["N3_36", "NT34"],
  x="low T1 linear band with high STIR or FS T2 signal<br>one study: multidetector CT as effective", a=N_OCC),
N("Free water is {{c1::low}} on T1-weighted and {{c2::high}} on T2-weighted MRI.", ["N3_34", "NT35"],
  x="proteinaceous fluid: intermediate to high on T1", a=N_MRW),
N("On MRI, cortical bone is {{c1::low}} on both T1 and T2, while fat is {{c2::high}} on both.", ["NT35", "N3_35"],
  a="The relevant signals of different tissues on T1- and T2-weighted images are shown in Table 3.5." + NL3),
N("A ganglion is low to intermediate on T1 and {{c1::high}} on T2 MRI, and does {{c2::not}} enhance with gadolinium.", ["N3_34"],
  x="capsule and septa enhance; MRI finds occult ganglia too small to palpate", a=N_GAN),
N("Giant cell tumor of tendon sheath is hypointense on both T1 and T2 MRI because of {{c1::hemosiderin}}.", ["N3_35", "N3_3"],
  x="synonymous with focal pigmented villonodular synovitis; enhances uniformly with gadolinium", a=N_GCT),
N("The {{c1::enchondroma}} is the most common benign bone tumor of the hand.", ["N3_4"],
  x="problems: pathological fracture, rare malignant change<br>radiograph: lytic expansile lesion, speckled calcifications", a=N_ENC),
N("Osteomyelitis marrow is {{c1::low}} on T1-weighted and {{c2::high}} on T2-weighted MRI.", ["N3_5"], a=N_OST),
N("The gold standard for evaluating TFCC injury is {{c1::arthroscopy}}.", ["N3_39"],
  x="MRI: 3.0 T beats 1.5 T for TFCC lesions", a=N_TFC),
N("{{c1::Digital subtraction angiography}} remains the gold standard for upper extremity vascular imaging.", ["N3_42"],
  x="MRA: shows both palmar arches, no iodinated contrast (renal impairment, children)", a=N_VAS),
]

# ---------------------------------------------------------------- additions to existing notes and to this run's earlier cards
_GM = _json.load(open(f"{P}/ch078_guids.json"))
_NEWBY = {}
for _c in NEW:
    _gg = _GM.get(upd.norm(_c["t"]))
    if _gg: _NEWBY[_gg] = _c
def AX(guid, **kw):
    "add fields to an earlier NEW card of this plan (pass 1 or Oct 5) or, for any other note, to UPD"
    if guid in _NEWBY:
        c = _NEWBY[guid]; c["tags"] = list(dict.fromkeys(c.get("tags", []) + kw.pop("tags_add", [])))
        for k, v in kw.items(): c[k] = (c[k] + "<br>" if c.get(k) else "") + v
    else:
        A(guid, **kw)
AX("9gYxpYjZRc", a=N_PHA, x="[JANIS: complete flexion for 1 minute; NELIGAN: maximum palmar flexion for up to 2 minutes]")
AX("PXHoeWppcW", a="Finkelstein test: The patient places the hand on a table with the thumb up. The examiner pushes down on the proximal phalanx of the thumb. A patient with de Quervain’s tendinitis will experience pain or discomfort in the first extensor compartment of the wrist." + NL2 +
   "<br>Eichoff test: The patient is asked to hold the thumb with the four flexed fingers of the affected hand. The hand is deviated ulnarly by the examiner." + NL2,
   x="[JANIS: Finkelstein = grasp the thumb and deviate the wrist ulnarly; NELIGAN: Finkelstein = push the thumb proximal phalanx down, and thumb-in-fist with ulnar deviation is the Eichhoff test]")
AX("tFkJqSQ83n", a=N_INT)
AX("HZKRGeGcfC", a="The normal distance is 3 mm for the moving 2PD test and 6 mm for the static 2PD test of the fingertips." + NL2, tags_add=[GENT])
AX("yAmH7dSAPB", a=N_KAP, x="[MICHIGAN: first web space to the hook of hamate; JANIS: first web space to the hook of hamate; NELIGAN: apex of the first web space to the distal edge of the pisiform, quoting Kaplan]")
AX("txrN/zXND3", a="When the fingers are held up, the point at which the long axes of the fingers converge corresponds with the position of the scaphoid tubercle. However, the long axis of a malrotated finger deviates from the position of the scaphoid." + NL2)
AX("/T2CxlmIqB", a="Commonest order of ossification: capitate, hamate, triquetrum, lunate, scaphoid, trapezium, trapezoid, and pisiform (Fig. 3.11)." + NL3,
   x="[NELIGAN: scaphoid before trapezium and trapezoid; HOPPE: scaphoid after trapezium and trapezoid]")
AX("FIzQN9Ctaj", a=N_IND, x="[GRABB: 30 to 60 degrees; JANIS: 30 to 60 degrees; NELIGAN: 30 to 80 degrees (Figure 3.23)]")
AX("z55uhEvp3A", a=N_IOM)
AX("5nvzvjnXrB", a="Muscle power is classed according to the Medical Research Council scale, which ranges from zero to five (0–5) (Table 2.1)." + NL2)
AX("8bnZVo8xIr", a="Muscle power is classed according to the Medical Research Council scale, which ranges from zero to five (0–5) (Table 2.1)." + NL2)
AX("Fhuebz8kha", a="Box 3.3 Scaphoid series: The scaphoid view of the wrist addresses the normal foreshortening of the scaphoid seen on the conventional posteroanterior (PA) wrist radiograph. The view is taken with the wrist ulnarly deviated and the X-ray tube angled 20–30°." + NL3,
   x="[NELIGAN: tube angled 20 to 30 degrees]")
AX("CnJkmk3beO", a=N_BOX31.split("<br>")[0])
AX("r8fa8I3XHe", a="Fractures of the hook of the hamate are uncommon but disabling. A carpal tunnel view is helpful to diagnose this injury (Fig. 3.21), although a CT scan can also provide the definitive diagnosis." + NL3)
AX("vNYj4zGS1C", a="Radiographs angled 22° lateral and 11° posteroanterior (Fig. 3.28) enable tangential X-ray exposure to the articular surface and facilitate this assessment after fixation. Detection of dorsal screw protrusion from a lateral X-ray has a sensitivity of only 56%." + NL3 +
   "<br>Dorsal horizon view: This view is done with the wrist hyperflexed and the X-ray beam aimed along the longitudinal axis of the radius." + NL3,
   x="[NELIGAN: lateral view angled 22 degrees]")
for _g, _s in (("+efx0M39Ot", "Radial height. Normal = 11–12mm, Range = 8–18mm"), ("zSXdDrUSrq", "Radial inclination. Normal = 22–23º, Range = 13–30º"), ("STHDx20G+C", "Volar tilt. Normal = 11–12º, Range = 0–28º")):
    AX(_g, a=f"Normal distal radius indices (Neligan V6 Figure 3.26): {_s}." + NL3)
AX("86A7JGURV/", a=N_UV)
AX("PZGms98Y5O", a="Gilula described three smooth arcs made by the articular surfaces of the proximal and distal carpal row bones in a normal wrist PA radiograph (Fig. 3.14). A loss of the normal contour usually indicates a disruption in the normal arrangement of these carpal bones. A common cause of this is a perilunate dislocation (Fig. 3.15)." + NL3)
AX("jaK6bJGLVn", a="Lunotriquetral (LT) dissociation is another cause of the loss of the normal Gilula’s lines. Care must be taken when interpreting these findings in an asymptomatic patient as radial or ulnar deviation of the wrist can introduce a break in the arcs." + NL3)
AX("9op8ZeFlZi", a="The anatomic snuffbox. The superficial branch of the radial nerve can be palpated by stroking along the extensor pollicis longus (Fig. 1.45)." + NL1)
AX("etd+HWWsoz", a="Measurement of pinch grip strengths includes the average of three grip strength trials on the affected and unaffected hands using a Jamar pinch gauge in two different postures. These include a lateral pinch grip measured between the thumb pulp and the radial aspect of the second digit, and a thumb–forefinger pinch grip measured between the tips of the thumb and forefinger (Fig. 2.1)." + NL2)
AX("IUh0BxmdkK", a=N_CMC)
AX("BuGKBYVEeu", a="Scapholunate interosseous ligament injury: This is the most common intrinsic wrist ligament injury. SL dissociation is the commonest cause of carpal instability. Features which support a tear of the SL ligament include widening of the SL interval, fluid signal traversing the SL or LT ligaments on the fat-suppressed fast spin echo (FSE) T1-weighted sequence, or STIR sequence (Fig. 3.38)." + NL3)
AX("NjCqBkwqhc", a="MRI is valuable in assessing for complete ligamentous disruption, a diagnosis that may be difficult to make in early or acute presentations (Fig. 3.37). Such imaging helps exclude a Stener lesion, where the adductor aponeurosis becomes interposed between the two ends of the ruptured ligament, preventing ligament healing." + NL3)
AX("3y2iSHscQp", a="Radiography is the cornerstone in diagnostic imaging of the hand and wrist. It should be the first imaging modality for the diagnosis of most hand and wrist disorders." + NL3)

# ---------------------------------------------------------------- Neligan figures and tables on existing notes and earlier cards
ASSIGN2 = {
 # ch 1 anatomy
 "FXeyiSuLKs": ["N1_1"], "yAmH7dSAPB": ["N1_1"], "EnFzka4QRi": ["N1_2"], "y0t2BIyDKi": ["N1_2"], "jOTNHqj8DT": ["N1_3", "N1_4"],
 "8/+hJZMm0k": ["N1_5"], "poIjpc0LOh": ["N1_5"], "IguL4f/zrq": ["N1_6"], "JJWeZJ2llv": ["N1_7"], "WB3MFqcrKO": ["N1_7"],
 "bC5DjEOCi4": ["N1_9"], "o6GkG8OHiw": ["N1_9"], "nN8DamBWxC": ["N1_9", "N1_45"], "yXqBBTrycq": ["N1_10"], "atOGAlW8RQ": ["N1_10", "N1_24"],
 "EAKb0HcYR9": ["N1_24", "N1_10"], "86A7JGURV/": ["N3_17", "N1_11"], "PZGms98Y5O": ["N3_14", "N1_12"],
 "fv36ES0SmZ": ["N3_14", "N1_12"], "bUuKINq1mE": ["N3_14", "N1_12"], "jaK6bJGLVn": ["N3_15", "N3_14"], "730yV5hZrJ": ["N3_15"],
 "txrN/zXND3": ["N1_13"], "ybSmHdpVhp": ["N1_14", "N1_15"], "4MGA+ocRM/": ["N1_14"], "ExrhbA0NwZ": ["N1_14"], "OeNG6MjrDG": ["N1_15"],
 "lR3ZLpvbtE": ["N1_15"], "L29VWXvhRD": ["N1_16"], "o1uyOTo7Ab": ["N1_16"], "v6oXKPfEHP": ["N1_17"], "63McpAMKUH": ["N1_17", "N1_49"],
 "QO891mzzx8": ["N1_17"], "zBOArBONjw": ["N1_18"], "jSSa1KNhhf": ["N1_18", "N1_49"], "3lrHmwZA5b": ["N1_19", "N1_22"], "ZLr4XE6tfK": ["N1_19"],
 "l5mWTa69s2": ["N1_20", "N1_21"], "2FAC4VpzD0": ["N1_20"], "3nUjqoX9nU": ["N1_20"], "ESRCyNOaeq": ["N1_21"], "DrRTvopBBb": ["N1_21"],
 "eJXsIUysdv": ["N1_22"], "oYoOvT8ovL": ["N1_22"], "SKGLbOupL9": ["N1_22", "N1_20"], "Dy4ei0v8KM": ["N1_23"], "jisefOYQcS": ["N1_23", "N1_42"],
 "YucpG2vnZz": ["N1_23"], "gTgOe/lzqp": ["N1_23"], "RtEmYu63fX": ["N1_25"], "hCvwc/4d4V": ["N1_25"], "dy5Cc2sN62": ["N1_26"],
 "6hlwxlJBzm": ["N1_26", "N1_29"], "wWaLA6iAFu": ["N1_26"], "QPYEkRi4eB": ["N1_27", "N1_46"], "4HwCfP6kHs": ["N1_27"], "829/AC1pMg": ["N1_27", "N1_51"],
 "RK95gHyohZ": ["N1_28", "N1_50"], "0BB3m8fAeq": ["N1_29"], "wf3CevTa+G": ["N1_30", "N1_50"], "qIUmCoOKYY": ["N1_30"],
 "YexOeXN0Z9": ["N1_31"], "2Gj1ujVeKE": ["N1_31", "N1_37"], "rBULxLTAoa": ["N1_31", "N1_50"], "RIDfkeCoQS": ["N1_34", "N1_35"],
 "72XS5RAnR6": ["N1_35", "N1_36"], "dl34dTHlXY": ["N1_35"], "imCQ/QiwUV": ["N1_35"], "PFl+JextL4": ["N1_35"], "gacBAAejC6": ["N1_36"],
 "e2q/XjGtrb": ["N1_36", "N1_40"], "G90OXnIzA3": ["N1_39"], "o6bIFTtNUv": ["N1_39"], "rWdBxwpCKp": ["N1_39"], "UCmktuYhld": ["N1_40", "N1_42"],
 "mCNIyI2Mqu": ["N1_40", "N1_41"], "R6dL3jqNLN": ["N1_40"], "YW5pwFFzoA": ["N1_40", "N1_50"], "6nPuMrgCo+": ["N1_41"], "etd+HWWsoz": ["N1_41", "N2_1"],
 "iaRiBzf6RR": ["N1_42"], "tFkJqSQ83n": ["N2_2", "N1_43"], "ous8EVODa5": ["N1_44"], "YxBzVipxBE": ["N1_44"], "iBNlFUXGVQ": ["N1_44"],
 "UV5yqrATou": ["N1_45"], "o8M7nZO3BA": ["N1_45"], "9op8ZeFlZi": ["N1_45"], "mI97b3Jr5M": ["N1_46"], "KZdKAxmYN6": ["N1_46"], "1qZ0FrNy4A": ["N1_46"],
 "furQY3Ifni": ["N1_46"], "n0IGFsvcf9": ["N1_46"], "iYkyhTqIB7": ["N1_47"], "OHtARkAAEv": ["N1_47"], "ylecyv2r0+": ["N1_48"], "9QlOH8ar7I": ["N1_48", "N1_49"],
 "X0fbjggZsJ": ["N1_49"], "rimxWS/tGw": ["N1_49"], "HatKlzCMt7": ["N1_49"], "uG7NVIeeMk": ["N1_49"], "o+Kg1JmRJt": ["N1_49"], "pKPAxoyQbM": ["N1_50"],
 "ebqZ6TVkiv": ["N1_50"], "fD3poZbpKP": ["N1_50"], "NQS4BQY5kg": ["N1_50"], "mckt2Mtp30": ["N1_51"], "S75WE9ogw8": ["N1_51"], "25YJGBy8OD": ["N1_51"],
 "RfbDcLHs7d": ["N1_52"], "A17A1HR3fl": ["N1_52"], "eBIIh/uMeK": ["N1_52"], "fYEzfOsx/I": ["N1_52"], "OW2VJLyV9E": ["N1_52"], "uIAFBChFAB": ["N1_52", "N1_53"],
 "igIfEdYZmv": ["N1_53"], "tVTfYD21sI": ["N1_53"],
 # ch 2 examination
 "z55uhEvp3A": ["N2_17"], "TQAX7M1YCz": ["N2_17"], "URz1+H2EXB": ["N2_17"], "gIU2hmTtRJ": ["N2_17"], "9gYxpYjZRc": ["N2_13"],
 "9ZKxlSFsqJ": ["N2_14"], "qH4w8BN7Vh": ["N2_14"], "O9i8c4KDel": ["N2_14"], "gIVJXvqb5h": ["N2_15"], "HZKRGeGcfC": ["GSENS", "NT22"],
 "5nvzvjnXrB": ["NT21"], "8bnZVo8xIr": ["NT21"], "j-5X2nHRbA": ["N1_46"],
 # ch 3 imaging
 "DBPb42W941": ["N3_1", "N3_18", "N3_13"], "3y2iSHscQp": ["N3_1", "NT32", "NT33", "NT34", "NT35"], "jWkNGC8dmk": ["N3_2"], "dWi23eaMB4": ["N3_9"],
 "/T2CxlmIqB": ["N3_11", "NT31"], "T/pRL7eKvw": ["N3_11"], "bT,`74V`EU": ["N3_12"], "UZSAUWubSq": ["N3_18", "N3_19"], "IUh0BxmdkK": ["N3_7", "N3_6"],
 "Fhuebz8kha": ["N3_20"], "r8fa8I3XHe": ["N3_21"], "tgNcmjDArZ": ["N3_21"], "oH8h1EQxSd": ["N3_22", "N3_23"], "J8V81ChR7E": ["N3_22"],
 "FIzQN9Ctaj": ["N3_23"], "K4/EVWsTw4": ["N3_23"], "+efx0M39Ot": ["N3_26", "N3_27"], "zSXdDrUSrq": ["N3_26", "N3_27"], "STHDx20G+C": ["N3_26", "N3_27"],
 "vNYj4zGS1C": ["N3_28", "N3_29"], "BuGKBYVEeu": ["N3_38"], "K8gH7BZkHY": ["N3_38"], "NjCqBkwqhc": ["N3_37"], "BH+XnaWy6t": ["N3_39"],
}
figrun.apply(78, NEW, UPD, K, ASSIGN2, strict=False)

FIGSCOPE += ["neligan V6-1", "neligan V6-2", "neligan V6-3"]
TBLSCOPE += ["neligan V6-1", "neligan V6-2", "neligan V6-3"]
FIGSKIP.update({
 "neligan5_6:V6-1:1.8": "drawing of the adaptive arch converging on the long-finger MCP joint; no board-tested fact rests on it (the fingertips-to-scaphoid alignment card carries Figure 1.13)",
 "neligan5_6:V6-2:2.23": "photo of a standing trunk-flexion test for distal humerus malrotation; a niche measurement not tested on the in-service exam",
})
DUP_OK += [
 "In intrinsic tightness, the PIP flexes more easily with the MCP joint flexed than with it extended.",
 "In extrinsic extensor tightness, the PIP flexes more easily with the MCP joint extended than with it flexed.",
 "A clenched-fist PA view widens the scapholunate interval in dynamic SL instability.",
 "The gold standard for evaluating TFCC injury is arthroscopy.",
]
NOTES += [
 "2026-10-23 run 2 pass 2 (Neligan V6 ch 1 to 3). Discrepancies recorded in Extra: Phalen duration (Janis 1 minute, Neligan up to 2 minutes); Finkelstein maneuver (Janis: grasp the thumb and deviate ulnarly; Neligan: push the thumb proximal phalanx down, and calls thumb-in-fist with ulnar deviation the Eichhoff test); Kaplan cardinal line end point (Michigan, Janis: hook of hamate; Neligan quoting Kaplan: distal edge of the pisiform); carpal ossification order (Hoppe: trapezium, trapezoid, scaphoid; Neligan: scaphoid, trapezium, trapezoid); normal scapholunate angle (Grabb, Janis 30 to 60 degrees; Neligan Figure 3.23: 30 to 80 degrees); scaphoid view tube angle (existing card 20 degrees; Neligan 20 to 30); distal radius anatomic tilt lateral (existing card 23 degrees; Neligan 22).",
 "Neligan Figure 2.8 labels the pronation test 'palmar instability of the DRUJ' (it examines the deep palmar ligament), while the text and its clinical tip call the same maneuver the test for dorsal instability of the ulna. The card follows the text and clinical tip; the figure caption is kept as printed.",
 "Two generated figures (Gen_ch078_sensory_receptors.png from Neligan Table 2.2 and ch 2 text; Gen_ch078_semmes_weinstein.png from Table 2.3) carry the sensibility cards: Neligan has no figure of either. Tagged Generated.Figure.",
 "Neligan Table 3.5 (MRI signal intensities) is not in the table index (its caption shares a line with Table 3.4); typed and placed all the same.",
 "Neligan items not carded (left for their own chapters): scaphoid nonunion and proximal pole AVN on MRI, lipoma and hemangioma MRI, radiation safety (inverse square law, mini C-arm dose), radionuclide imaging, pediatric examination, distal humerus malrotation measurement, Martin-Gruber sensory/motor mismatch, Tinel advance of 1 mm/day (the existing card gives 1 to 3 mm/day).",
]
