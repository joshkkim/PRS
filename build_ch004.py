#!/usr/bin/env python3
# Builds Cards/ch004_Principles_of_Flap_Design_and_Application.txt
# Grabb and Smith 9th ed. Chapter 4 - Principles of Flap Design and Application
# Cross-referenced: Janis ch4/ch5, Michigan ch4/ch5, Review of PRS ch26,
# PRS Essentials ch6, ASPS in-service syllabi 2018-2024, PubMed-verified landmarks.

import base64, secrets, os, sys

# ---------------------------------------------------------------- tags
GR  = "!!PSU::Resources::Grabbs.Smith::Part.I::(004)_Principles_of_Flap_Design_and_Application"
GR7 = "!!PSU::Resources::Grabbs.Smith::Part.I::(007)_Principles_of_Flap_Reconstruction"
JA4 = "!!PSU::Resources::Janis::Part.I::(004)_Basics_of_Flaps"
JA5 = "!!PSU::Resources::Janis::Part.I::(005)_Perforator_Flaps"
MI4 = "!!PSU::Resources::Michigan.Manuel::(004)_Flaps"
MI5 = "!!PSU::Resources::Michigan.Manuel::(005)_Perforator_Flaps"
RP  = "!!PSU::Resources::Review.of.PRS::Part.V::(026)_Grafts_Flaps_and_Microsurgery"
PE  = "!!PSU::Resources::PRS.Essentials::(006)_Grafts_and_Flaps"
BR  = "!!PSU::Board.Recall::Flaps"
LM  = "!!PSU::Landmark.Studies::Flaps"
NR  = "!!PSU::Needs.Review::Flaps"

# ---------------------------------------------------------------- figures
def img(name, w=450):
    return '<img src="%s" style="width: %dpx;">' % (name, w)

F = {}
def fig(cap, name, w=450):
    return "%s<br>%s" % (cap, img(name, w))

# Grabb figures (col 9)
G_F1  = fig("Figure 4.1. Early design and reconstruction of the nose using the Indian method, and inset of the forehead flap.", "GrabbSmith9_ch04_fig4.1.png")
G_F2  = fig("Figure 4.2. Dermal plexus blood supply.", "GrabbSmith9_ch04_fig4.2.png")
G_F3  = fig("Figure 4.3. Nasal reconstruction with an axially based nasolabial flap.", "GrabbSmith9_ch04_fig4.3.png")
G_F4  = fig("Figure 4.4. Representation of the angiosome and perforasome concept; all of this skin is supplied by one angiosome and each color is one perforasome.", "GrabbSmith9_ch04_fig4.4.png")
G_F5  = fig("Figure 4.5. Perforator types: purple, direct cutaneous; blue, musculocutaneous; green, septocutaneous.", "GrabbSmith9_ch04_fig4.5.png")
G_F6  = fig("Figure 4.6. Mathes and Nahai classification of muscle vasculature.", "GrabbSmith9_ch04_fig4.6.png", 500)
G_F7  = fig("Figure 4.7. A reverse radial forearm flap based on retrograde flow across the palmar arch.", "GrabbSmith9_ch04_fig4.7.png")
G_F8  = fig("Figure 4.8. A supercharged and turbocharged flap. Green, supercharging from an external blood supply; blue, turbocharging by connecting an inherent blood supply.", "GrabbSmith9_ch04_fig4.8.png")
G_F9  = fig("Figure 4.9. An islandized thoracodorsal artery perforator flap for axillary reconstruction.", "GrabbSmith9_ch04_fig4.9.png")
G_F10 = fig("Figure 4.10. Sixteenth-century depiction of a tubed flap from the arm to the nose.", "GrabbSmith9_ch04_fig4.10.png")
G_F11 = fig("Figure 4.11. Computed tomographic angiography for deep inferior epigastric perforator planning.", "GrabbSmith9_ch04_fig4.11.png")
G_F12 = fig("Figure 4.12. Indocyanine green angiography for flap evaluation.", "GrabbSmith9_ch04_fig4.12.png")

# Janis figures (col 10)
J_F1  = fig("Figure 4.1. Cutaneous circulation.", "Janis_ch04_fig4.1.png", 500)
J_F2  = fig("Figure 4.2. The angiosomes of the source arteries of the body.", "Janis_ch04_fig4.2.png", 400)
J_F3  = fig("Figure 4.3. The six distinctive deep fascia perforators of Nakajima.", "Janis_ch04_fig4.3.png")
J_F4  = fig("Figure 4.4. The deep fascial perforators of Nakajima simplified into direct and indirect perforators.", "Janis_ch04_fig4.4.png")
J_F5  = fig("Figure 4.5. Direct and indirect perforator vessels with regard to their surgical importance.", "Janis_ch04_fig4.5.png")
J_F6  = fig("Figure 4.6. Three types of venous flaps.", "Janis_ch04_fig4.6.png")
J_F7  = fig("Figure 4.7. Patterns of vascular anatomy in the Mathes and Nahai muscle classification.", "Janis_ch04_fig4.7.png", 500)
J_F8  = fig("Figure 4.8. Compound flaps classified by solitary or combined vascularity.", "Janis_ch04_fig4.8.png")
J_F9  = fig("Figure 4.9. Rectangular advancement flap; Burow triangles allow increased advancement and eliminate dog-ears.", "Janis_ch04_fig4.9.png")
J_F10 = fig("Figure 4.10. V-Y advancement flap.", "Janis_ch04_fig4.10.png")
J_F11 = fig("Figure 4.11. Rotation flap, showing the pivot point, back-cut, and Burow triangle.", "Janis_ch04_fig4.11.png")
J_F12 = fig("Figure 4.12. The effective length of a flap becomes shorter the farther the flap is rotated.", "Janis_ch04_fig4.12.png")
J_F13 = fig("Figure 4.13. Bilobed flap.", "Janis_ch04_fig4.13.png")
J_F14 = fig("Figure 4.14. Z-plasty.", "Janis_ch04_fig4.14.png")
J_F15 = fig("Figure 4.15. Double opposing semicircular flaps.", "Janis_ch04_fig4.15.png")
J_F16 = fig("Figure 4.16. Rhomboid (Limberg) flap.", "Janis_ch04_fig4.16.png")
J_F17 = fig("Figure 4.17. Neurovascular island flap (Littler), a type of interpolation flap.", "Janis_ch04_fig4.17.png")
J_F18 = fig("Figure 4.18. A new reconstructive ladder.", "Janis_ch04_fig4.18.png")
J_F51 = fig("Figure 5.1. Common perforator flap of myocutaneous type, and the harvested perforator flap.", "Janis_ch05_fig5.1.png", 500)
J_F52 = fig("Figure 5.2. Basic types of direct and indirect perforator vessels.", "Janis_ch05_fig5.2.png")
J_F53 = fig("Figure 5.3. The classic six distinct types of deep fascia perforators originally described by Nakajima.", "Janis_ch05_fig5.3.png")
J_F54 = fig("Figure 5.4. The angiosomes of the source arteries of the body.", "Janis_ch05_fig5.4.png", 400)
J_F55 = fig("Figure 5.5. Perforasome concept; each perforator supplies its own vascular territory.", "Janis_ch05_fig5.5.png", 500)
J_F56 = fig("Figure 5.6. Zones of high perforator density, or hot spots.", "Janis_ch05_fig5.6.png", 300)
J_F57 = fig("Figure 5.7. Standardized muscle perforator nomenclature under the Canadian system, using the tensor fascia lata.", "Janis_ch05_fig5.7.png", 500)
J_F510 = fig("Figure 5.10. Propeller flap concept and propeller flap.", "Janis_ch05_fig5.10.png")
J_F511 = fig("Figure 5.11. Keystone flap.", "Janis_ch05_fig5.11.png", 500)

# Michigan figures (col 8)
M_F1   = fig("Figure 4-1. Random pattern skin flap.", "Michigan_ch04_fig4-1.png")
M_F2   = fig("Figure 4-2. Reconstructive ladder.", "Michigan_ch04_fig4-2.png", 300)
M_F3A  = fig("Figure 4-3. A, single-pedicled advancement flap with Burow triangles; B, V-Y advancement flap; C, rotation advancement flap.", "Michigan_ch04_fig4-3ABC.png", 400)
M_F3D  = fig("Figure 4-3. D, rhomboid flap.", "Michigan_ch04_fig4-3D.png")
M_F4A  = fig("Figure 4-4. A, the standard Z-plasty.", "Michigan_ch04_fig4-4A.png", 300)
M_F4B  = fig("Figure 4-4. B, percent length gained with the Z-plasty.", "Michigan_ch04_fig4-4B.png")
M_F4C  = fig("Figure 4-4. C, multiple Z-plasties.", "Michigan_ch04_fig4-4C.png", 400)
M_F5   = fig("Figure 4-5. Mathes and Nahai classification of fasciocutaneous flaps.", "Michigan_ch04_fig4-5.png")
M_F6   = fig("Figure 4-6. Mathes and Nahai classification of musculocutaneous flaps.", "Michigan_ch04_fig4-6.png", 500)

# ---------------------------------------------------------------- tables
T = '<table border="1" cellpadding="3" style="border-collapse:collapse;">'

TBL_Z = ('<b>Table 4.1. Theoretical gain in length of the central limb with various Z-plasty angles.</b><br>'
    + T + '<tr><th>Angle of each lateral limb (degrees)</th><th>Theoretical gain in central limb length (%)</th></tr>'
    '<tr><td>30</td><td>25</td></tr><tr><td>45</td><td>50</td></tr><tr><td>60</td><td>75</td></tr>'
    '<tr><td>75</td><td>100</td></tr><tr><td>90</td><td>120</td></tr></table>')

TBL_ZM = ('<b>Table 4-1. Z-plasty angles and theoretical gain in length of the central limb.</b><br>'
    + T + '<tr><th>Angle of Z-plasty limbs (degrees)</th><th>Gain in length (%)</th></tr>'
    '<tr><td>30</td><td>25</td></tr><tr><td>45</td><td>50</td></tr><tr><td>60</td><td>75</td></tr>'
    '<tr><td>75</td><td>100</td></tr><tr><td>90</td><td>120</td></tr></table>')

TBL_MN_M = ('<b>Table. Mathes and Nahai classification of muscle vascular anatomy, with Michigan examples.</b><br>'
    + T + '<tr><th>Type</th><th>Vascular pattern</th><th>Examples</th></tr>'
    '<tr><td>I</td><td>Single vascular pedicle</td><td>Gastrocnemius, tensor fascia lata</td></tr>'
    '<tr><td>II</td><td>One dominant pedicle plus one or more minor pedicles; cannot survive on minor pedicles alone; most common type</td><td>Soleus, gracilis, rectus femoris, biceps femoris</td></tr>'
    '<tr><td>III</td><td>Two dominant pedicles; survives on either alone</td><td>Rectus abdominis, gluteus maximus</td></tr>'
    '<tr><td>IV</td><td>Segmental pedicles; least reliable</td><td>Sartorius, tibialis anterior</td></tr>'
    '<tr><td>V</td><td>One dominant pedicle plus secondary segmental pedicles; survives on segmental pedicles alone</td><td>Latissimus dorsi, pectoralis major</td></tr></table>')

TBL_MN_FC = ('<b>Table. Mathes and Nahai classification of fasciocutaneous flaps, with Michigan examples.</b><br>'
    + T + '<tr><th>Type</th><th>Perforator</th><th>Examples</th></tr>'
    '<tr><td>A</td><td>Direct cutaneous perforator; pedicle courses beneath the deep fascia to the skin</td><td>Temporoparietal fascia flap, groin flap</td></tr>'
    '<tr><td>B</td><td>Septocutaneous perforator; pedicle travels within the intermuscular septum</td><td>Radial forearm flap</td></tr>'
    '<tr><td>C</td><td>Musculocutaneous perforator; pedicle traverses muscle to reach fascia and skin</td><td>Anterolateral thigh flap</td></tr></table>')

TBL_MOVE = ('<b>Table 4.1. Classification of flaps by movement type.</b><br>'
    + T + '<tr><th>Flap movement</th><th>Subtypes</th></tr>'
    '<tr><td>Rotation</td><td>Rotation</td></tr>'
    '<tr><td>Advancement</td><td>V-to-Y, keystone, bipedicled</td></tr>'
    '<tr><td>Transposition</td><td>Z-plasty, rhomboid, bilobed</td></tr></table>')

TBL_LADDER = ('<b>Table. The new reconstructive ladder, simplest to most complex.</b><br>'
    + T + '<tr><th>Rung</th><th>Option</th></tr>'
    '<tr><td>1</td><td>Healing by secondary intention</td></tr><tr><td>2</td><td>Primary closure</td></tr>'
    '<tr><td>3</td><td>Negative pressure wound therapy</td></tr><tr><td>4</td><td>Skin grafts</td></tr>'
    '<tr><td>5</td><td>Dermal matrices</td></tr><tr><td>6</td><td>Tissue expansion</td></tr>'
    '<tr><td>7</td><td>Local flaps</td></tr><tr><td>8</td><td>Distant flaps</td></tr>'
    '<tr><td>9</td><td>Free tissue transfer</td></tr></table>')

TBL_LADDER_M = ('<b>Table. Michigan reconstructive ladder, simplest to most complex.</b><br>'
    + T + '<tr><th>Rung</th><th>Option</th></tr>'
    '<tr><td>1</td><td>Healing by secondary intention</td></tr><tr><td>2</td><td>Primary closure</td></tr>'
    '<tr><td>3</td><td>Skin graft</td></tr><tr><td>4</td><td>Local flap</td></tr>'
    '<tr><td>5</td><td>Regional flap</td></tr><tr><td>6</td><td>Distant flap</td></tr>'
    '<tr><td>7</td><td>Free flap</td></tr></table>')

TBL_LWR = ('<b>Table. Reported random-pattern length-to-width limits by source.</b><br>'
    + T + '<tr><th>Source</th><th>Ratio</th></tr>'
    '<tr><td>Grabb (historical tenet)</td><td>Length not greater than 1.5 times the width</td></tr>'
    '<tr><td>Grabb (3:1 rule)</td><td>No longer than 3 times the width of the flap base</td></tr>'
    '<tr><td>Janis, PRS Essentials</td><td>3:1</td></tr>'
    '<tr><td>Michigan</td><td>About 2:1 in the lower extremity, up to 4:1 in the head and neck</td></tr>'
    '<tr><td>ASPS in-service (bipedicled)</td><td>2:1</td></tr></table>')

TBL_FC_WH = ('<b>Table 4-2. Workhorse fasciocutaneous flaps.</b><br>'
    + T + '<tr><th>Flap</th><th>Class</th><th>Pedicle</th><th>Maximum size (cm)</th><th>Sensory nerve</th></tr>'
    '<tr><td>Anterolateral thigh</td><td>C</td><td>Lateral circumflex femoral, descending branch</td><td>18 x 25</td><td>Lateral femoral cutaneous</td></tr>'
    '<tr><td>Groin</td><td>A</td><td>Superficial circumflex iliac</td><td>25 x 10</td><td>Lateral cutaneous of T12</td></tr>'
    '<tr><td>Lateral arm</td><td>B</td><td>Posterior radial collateral</td><td>15 x 8</td><td>Posterior brachial cutaneous</td></tr>'
    '<tr><td>Posterior interosseous</td><td>B</td><td>Posterior interosseous</td><td>18 x 8</td><td>Medial and dorsal antebrachial cutaneous</td></tr>'
    '<tr><td>Radial forearm</td><td>B</td><td>Radial</td><td>10 x 40</td><td>Medial and lateral antebrachial cutaneous</td></tr>'
    '<tr><td>Reverse sural</td><td>A</td><td>Median superficial sural via peroneal perforators</td><td>8 x 12</td><td>Sural</td></tr>'
    '<tr><td>Scapular / parascapular</td><td>B</td><td>Circumflex scapular</td><td>20 x 7</td><td>Intercostals 3-5</td></tr>'
    '<tr><td>Temporoparietal fascia</td><td>A</td><td>Superficial temporal</td><td>12 x 9</td><td>Auriculotemporal</td></tr></table>')

TBL_MC_WH = ('<b>Table 4-3. Workhorse musculocutaneous flaps.</b><br>'
    + T + '<tr><th>Flap</th><th>Class</th><th>Dominant pedicle</th><th>Regional artery</th><th>Maximum size (cm)</th></tr>'
    '<tr><td>Gastrocnemius</td><td>I</td><td>Medial and lateral sural</td><td>Popliteal</td><td>20 x 8</td></tr>'
    '<tr><td>Gracilis</td><td>II</td><td>Medial femoral circumflex, ascending branch</td><td>Profunda femoris</td><td>6 x 24</td></tr>'
    '<tr><td>Gluteus maximus</td><td>III</td><td>Superior and inferior gluteal</td><td>Internal iliac</td><td>24 x 24</td></tr>'
    '<tr><td>Latissimus dorsi</td><td>V</td><td>Thoracodorsal</td><td>Subscapular</td><td>25 x 35</td></tr>'
    '<tr><td>Pectoralis major</td><td>V</td><td>Thoracoacromial</td><td>Subclavian</td><td>15 x 23</td></tr>'
    '<tr><td>Rectus abdominis</td><td>III</td><td>Superior and inferior epigastric</td><td>Internal mammary, external iliac</td><td>25 x 6</td></tr>'
    '<tr><td>Soleus</td><td>II</td><td>Proximal branches of posterior tibial and peroneal</td><td>-</td><td>8 x 28</td></tr>'
    '<tr><td>Trapezius</td><td>II</td><td>Transverse cervical</td><td>Thyrocervical trunk (80%) or subclavian (20%)</td><td>20 x 8</td></tr></table>')

TBL_PERF_PROS = ('<b>Box 4.1. Advantages and disadvantages of perforator flaps.</b><br>'
    + T + '<tr><th>Advantages</th><th>Disadvantages</th></tr>'
    '<tr><td>Numerous potential donor sites<br>Can incorporate muscle, fat, and bone<br>Preserve muscle function<br>Minimal donor site morbidity<br>Reduced recovery time and pain medication requirement<br>Versatile size and thickness</td>'
    '<td>Tedious pedicle dissection<br>Variation in perforator anatomy and size<br>Increased risk of fat necrosis compared with myocutaneous flaps</td></tr></table>')

TBL_FC_PROS = ('<b>Box 4.3. Advantages and disadvantages of fascial and fasciocutaneous flaps.</b><br>'
    + T + '<tr><th>Advantages</th><th>Disadvantages</th></tr>'
    '<tr><td>Preservation of muscle<br>Thin and pliable<br>Amenable to tissue expansion<br>Can incorporate sensory nerves</td>'
    '<td>Donor site morbidity (may require skin graft)<br>Less resistant to infection than muscle flaps</td></tr></table>')

TBL_SKIN_MUSCLE = ('<b>Table 4.2. Differences in blood flow regulation for skin and muscle.</b><br>'
    + T + '<tr><th>Factor</th><th>Skin</th><th>Muscle</th></tr>'
    '<tr><td>Sympathetic vasoconstriction</td><td>Most important</td><td>Less important</td></tr>'
    '<tr><td>Epinephrine</td><td>Vasoconstriction</td><td>Vasodilation</td></tr>'
    '<tr><td>Metabolic autoregulation</td><td>Important</td><td>Most important</td></tr>'
    '<tr><td>Temperature</td><td>Important</td><td>Not important</td></tr>'
    '<tr><td>Myogenic tone</td><td>Less important</td><td>More important</td></tr></table>')

TBL_BONE = ('<b>Table. Commonly transferred vascularized bone flaps and their pedicles.</b><br>'
    + T + '<tr><th>Bone</th><th>Pedicle</th></tr>'
    '<tr><td>Fibula</td><td>Peroneal artery</td></tr>'
    '<tr><td>Iliac crest</td><td>Deep circumflex iliac artery</td></tr>'
    '<tr><td>Scapula</td><td>Circumflex scapular (transverse branch) or thoracodorsal artery</td></tr>'
    '<tr><td>Radius</td><td>Radial artery</td></tr>'
    '<tr><td>Great toe / second toe</td><td>First dorsal metatarsal artery</td></tr></table>')

TBL_FUNC = ('<b>Table. Common functional muscle transfers and their motor nerves.</b><br>'
    + T + '<tr><th>Muscle</th><th>Motor nerve</th></tr>'
    '<tr><td>Gracilis</td><td>Obturator nerve</td></tr><tr><td>Latissimus dorsi</td><td>Thoracodorsal nerve</td></tr>'
    '<tr><td>Serratus anterior</td><td>Long thoracic nerve</td></tr>'
    '<tr><td>Pectoralis minor</td><td>Medial and lateral pectoral nerves</td></tr></table>')

TBL_SENS = ('<b>Table. Common sensory flaps and their sensory nerves.</b><br>'
    + T + '<tr><th>Flap</th><th>Sensory nerve</th></tr>'
    '<tr><td>Lateral arm flap</td><td>Posterior brachial cutaneous nerve</td></tr>'
    '<tr><td>Radial forearm flap</td><td>Medial and/or lateral antebrachial cutaneous nerve</td></tr>'
    '<tr><td>Dorsalis pedis flap</td><td>Deep and/or superficial peroneal nerve</td></tr></table>')

TBL_STAGED = ('<b>Table. Interval between the first and second stage of staged flap manipulations.</b><br>'
    + T + '<tr><th>Technique</th><th>Interval (Michigan)</th></tr>'
    '<tr><td>Flap delay</td><td>About 2 weeks</td></tr>'
    '<tr><td>Crane principle</td><td>10 to 21 days</td></tr>'
    '<tr><td>Prefabrication</td><td>About 6 to 8 weeks</td></tr>'
    '<tr><td>Prelamination</td><td>About 2 to 4 weeks (blood supply not altered)</td></tr></table>')

TBL_MOVEMENT_MI = ('<b>Table. Michigan classification of flaps.</b><br>'
    + T + '<tr><th>Axis</th><th>Categories</th></tr>'
    '<tr><td>Blood supply</td><td>Random pattern, axial, perforator, reverse flow</td></tr>'
    '<tr><td>Location</td><td>Local, regional, distant</td></tr>'
    '<tr><td>Method of transfer</td><td>Advancement, transposition, rotation, interpolation, jumping, free</td></tr>'
    '<tr><td>Tissue composition</td><td>Cutaneous, fascia/fasciocutaneous, muscle/musculocutaneous, osseous/osteocutaneous/osteomusculocutaneous, omental</td></tr></table>')

# ---------------------------------------------------------------- card store
CARDS = []
def C(text, extra="", mich="", grabb="", janis="", netter="", addl="", tags=()):
    CARDS.append(dict(text=text, extra=extra, mich=mich, grabb=grabb, janis=janis,
                      netter=netter, addl=addl, tags=list(tags)))

def cite(s, book, ch):
    return "%s<br>[%s Ch. %s]" % (s, book, ch) if s else ""

def G(s):  return s + "<br>[Grabb Ch. 4]"
def JA(s, ch=4): return s + "<br>[Janis Ch. %d]" % ch
def MM(s, ch=4): return s + "<br>[Michigan Ch. %d]" % ch

BASE = (GR,)

# =====================================================================
# SECTION 1 - HISTORY  (Grabb ch4)
# =====================================================================
C("At their most basic essence, flaps are a body of tissue with {{c1::their own blood supply}} that can be raised and moved.",
  grabb=G("Flaps are a body of tissue with its own blood supply that can be raised and moved."),
  janis=JA("A flap is a unit of tissue that maintains its own blood supply while being transferred from a donor site to a recipient site."),
  mich=MM("Flap: segment of tissue that is transferred with its own blood supply, in contrast to a graft, which is revascularized from the recipient bed."),
  tags=BASE+(JA4, MI4))

C("{{c1::Sushruta}} documented the first plastic surgery and the first flap around {{c2::800 bc}} in his treatise <i>Sushruta Samhita</i>.",
  extra="Sushruta is known as the Father of Plastic Surgery.<br>He wrote half a millennium before Hippocrates was born.",
  grabb=G(G_F1), tags=BASE+(LM,))

C("Sushruta is known as the {{c1::Father of Plastic Surgery}}.",
  grabb=G("Sushruta has become known as the Father of Plastic Surgery."), tags=BASE)

C("Sushruta described cutting a pattern to match the defect using a {{c1::creeper leaf}} to plan the size of the transferred tissue.",
  grabb=G("Sushruta described cutting a pattern to match the defect using a creeper leaf and using the pattern to plan the size of the transferred tissue."),
  tags=BASE)

C("The {{c1::Indian}} method of nasal reconstruction uses a pedicled flap; Sushruta's original description used a {{c2::cheek}} flap.",
  extra="The Indian method had morphed to the use of forehead skin by the early ad.",
  grabb=G(G_F1), tags=BASE)

C("The Indian method of nasal reconstruction reached Europe by the {{c1::18th}} century.",
  grabb=G("The Indian method had made its way to Europe by the 18th century."), tags=BASE)

C("Early flaps were designed with the tenet that flap length could not be greater than {{c1::1.5}} times the width.",
  extra="[GRABB: historical tenet 1.5x width; Grabb also states the 3:1 rule for random flaps]<br>[MICHIGAN: about 2:1 in the lower extremity, up to 4:1 in the head and neck]<br>[JANIS: 3:1]",
  grabb=G("Large flaps went on to either partial or complete flap necrosis and flaps were designed with the tenet that the length could not be greater than 1.5x the width.<br>" + TBL_LWR),
  tags=BASE+(NR, BR))

C("{{c1::Milton}} demonstrated on porcine skin flaps that known blood vessels can support long narrow skin flaps.",
  extra="This overturned the fixed length-to-width ratio doctrine.",
  grabb=G("In the 1960s and 1970s, the work of Milton on porcine skin flaps demonstrated that known blood vessels can support long narrow skin flaps."),
  addl='Landmark: Milton SH. Pedicled skin-flaps: the fallacy of the length-width ratio. Br J Surg. 1970;57(7):502-508. <a href="https://doi.org/10.1002/bjs.1800570705">doi</a> (PMID 4913490)',
  tags=BASE+(LM,))

C("{{c1::McGregor}} described both the {{c2::forehead}} flap and the {{c2::groin}} flap.",
  grabb=G("Milton's work was supported by the work of McGregor, who described both the forehead flap and the groin flap."),
  addl='Landmark: McGregor IA, Jackson IT. The groin flap. Br J Plast Surg. 1972;25(1):3-16. <a href="https://doi.org/10.1016/s0007-1226(72)80003-1">doi</a> (PMID 4550433)',
  tags=BASE+(LM,))

C("Development of the {{c1::operative microscope}} in the {{c2::1960s}} made free muscle and skin/muscle flaps a flexible solution for most reconstructive problems.",
  grabb=G("This was reinforced with the development of the operative microscope in the 1960s, and free muscle and skin/muscle flaps seemed to offer a flexible solution for most reconstructive problems."),
  tags=BASE)

C("Surgeons moved from muscle flaps to perforator flaps because of donor {{c1::muscle deficit}} and unsightly {{c2::muscle bulk}} at the recipient site.",
  grabb=G("The morbidity of muscle deficit in the donor site as well as unsightly muscle bulk at the recipient site led innovative surgeons to opt for perforator flaps."),
  tags=BASE)

C("Perforator flaps leave the donor muscle intact with preserved {{c1::innervation}} and {{c1::vascular supply}}.",
  grabb=G("This made it possible to leave the muscle intact in the donor site with preserved innervation and vascular supply."),
  janis=JA(TBL_PERF_PROS), tags=BASE+(JA4,))

C("Flaps are named and classified by flap {{c1::content}}, {{c1::blood supply}}, method of {{c1::transfer}}, and {{c1::manipulation}}.",
  grabb=G("Flaps are named and classified by a few core characteristics that also guide flap design and selection: flap content, blood supply, method of transfer/movement of the flap, and manipulation."),
  janis=JA("Most flaps can be classified according to three principles: vascularity, tissue composition, and method of movement."),
  mich=MM(TBL_MOVEMENT_MI), tags=BASE+(JA4, MI4))

# =====================================================================
# SECTION 2 - FLAP CONTENT  (Grabb ch4)
# =====================================================================
C("The plastic surgeon's mantra for flap selection is to {{c1::replace like with like}}.",
  grabb=G("The plastic surgeon's mantra is to replace like with like."),
  addl="PRS Essentials frames this as the primary defect (recipient site) consideration. [Review of PRS Ch. 26]",
  tags=BASE+(PE,))

C("The first step toward flap selection is evaluating {{c1::what is missing in the defect}} - skin, functional muscle, bone, cartilage, or fascia.",
  grabb=G("The first step toward flap selection is an evaluation of what is missing in the defect (skin, functional muscle, bone, cartilage, fascia)."),
  tags=BASE)

C("Flaps containing only skin and subcutaneous tissue are termed {{c1::cutaneous}} flaps.",
  grabb=G("Some of the simplest flaps contain only skin and the subcutaneous tissue, which are termed cutaneous flaps."), tags=BASE)

C("Selection of cutaneous flaps considers skin {{c1::quality}}, {{c1::thickness}}, and {{c1::hair-bearing status}} to match surrounding skin.",
  grabb=G("Selection of cutaneous flaps generally considers skin quality, thickness, and hair-bearing status to match the surrounding skin."), tags=BASE)

C("Including fascia in a flap improves vascularity by incorporating the {{c1::prefascial}} and {{c1::subfascial}} plexus.",
  grabb=G("The inclusion of fascia improves the vascularity of the flap through inclusion of the prefascial and subfascial plexus."),
  janis=JA(J_F1), tags=BASE+(JA4,))

C("{{c1::Fascial}} or {{c1::adipofascial}} flaps are raised without overlying skin and can be skin grafted and contoured to complex topography.",
  grabb=G("Fascial flaps or adipofascial flaps can be raised without the overlying skin and offer thin flaps that can be skin grafted and are easily contoured to even complicated anatomical topography."),
  tags=BASE)

C("The {{c1::temporoparietal fascia}} flap for ear reconstruction is pliable and thin enough to display the nuanced topography of an ear.",
  extra="Michigan classifies the temporoparietal fascia flap as Mathes and Nahai fasciocutaneous type A on the superficial temporal pedicle.",
  grabb=G("A temporoparietal fascia flap for ear reconstruction is a good example of this concept."),
  mich=MM(TBL_FC_WH), tags=BASE+(MI4,))

C("{{c1::Dynamic}} muscle flaps provide volitional movement where muscle or nerve has been sacrificed.",
  extra="temporalis: transferred regionally for dynamic smile reconstruction<br>innervated free gracilis: harvested with its branch of the obturator nerve",
  grabb=G("Dynamic muscle flaps can also be harvested to provide volitional movement to an area where muscle or nerve has been sacrificed."),
  mich=MM(TBL_FUNC), tags=BASE+(MI4,))

C("The {{c1::temporalis}} muscle can be transferred regionally to provide dynamic smile reconstruction.",
  grabb=G("Temporalis muscle can be transferred regionally to provide dynamic smile reconstruction."), tags=BASE)

C("Innervated free {{c1::gracilis}} muscle flaps are harvested with their branch of the {{c2::obturator}} nerve for dynamic reconstruction.",
  grabb=G("Innervated free gracilis muscle flaps can be harvested with their branch of the obturator nerve to provide dynamic muscle all over the body including smile or forearm reconstruction."),
  mich=MM(TBL_FUNC), tags=BASE+(MI4,))

C("Flaps containing bone are known as {{c1::osseous}} flaps; with a skin paddle they are {{c2::osteocutaneous}} flaps.",
  extra="osteomyocutaneous flap: contains bone, muscle, and skin",
  grabb=G("Flaps containing bone may be needed to provide structural support. These are known as osseous flaps. When additional soft tissue is needed, osteocutaneous flaps, which include a skin paddle, or osteomyocutaneous flaps, which contain skin and muscle, can be harvested."),
  mich=MM(TBL_BONE), janis=JA(TBL_BONE), tags=BASE+(MI4, JA4))

C("{{c1::Fibula}} flaps based on the {{c2::peroneal}} artery are a common source of vascularized bone for head and neck bony reconstruction.",
  grabb=G("Fibula flaps based on the peroneal artery are a common source of vascularized bone for head and neck bony reconstruction as well as numerous other sites around the body."),
  mich=MM(TBL_BONE), tags=BASE+(MI4,))

C("Flaps carrying lymphatic nodes and vessels are known as {{c1::vascularized lymph node transfers}} and treat lymphedema.",
  extra="Omental flaps are a source of vascularized lymph node transfer.",
  grabb=G("Flaps that carry lymphatic nodes and vessels have been designed to help treat regions where lymphatics have been disrupted. These are known as vascularized lymph node transfers and can be effective in treating lymphedema."),
  tags=BASE)

C("{{c1::Omental}} flaps are a source of vascularized lymph node transfer.",
  grabb=G("Omental flaps are a source of vascularized lymph node transfer."),
  janis=JA("The omentum, colon, and jejunum can be transferred as visceral flaps based on their dominant pedicles or vascular arcades."),
  tags=BASE+(JA4,))

# =====================================================================
# SECTION 3 - BLOOD SUPPLY  (Grabb ch4 + cross-refs)
# =====================================================================
C("Sir Harold Gillies said plastic surgery is a constant battle between {{c1::blood supply}} and {{c1::beauty}}.",
  grabb=G("The great Sir Harold Gillies once said, plastic surgery is a constant battle between blood supply and beauty."),
  tags=BASE)

C("Grabb calls the random-flap limit of three times the base width the {{c1::3:1 rule}}.",
  extra="[GRABB and JANIS and PRS ESSENTIALS: 3:1]<br>[GRABB historical tenet: 1.5 times the width]<br>[MICHIGAN: about 2:1 in the lower extremity, up to 4:1 in the head and neck]",
  grabb=G("Traditionally these flaps have been designed to be no longer than three times the width of the base of the flap, or the so-called 3:1 rule.<br>" + TBL_LWR),
  mich=MM(M_F1), tags=BASE+(MI4, NR))

C("Michigan limits random pattern flap length to about {{c1::2:1}} in the lower extremity and up to {{c2::4:1}} in the head and neck.",
  extra="Ischemia is expected when the recommended ratio is exceeded without flap delay.<br>[JANIS and GRABB: 3:1 regardless of site]",
  mich=MM("Size limited to length-to-width ratio ~2:1 in lower extremity and up to 4:1 in head and neck. Ischemia expected when the recommended length-to-width ratio dimensions are exceeded without flap delay.<br>" + M_F1),
  tags=BASE+(MI4, NR, BR))

C("Most, but not all, small local cutaneous flaps are based on {{c1::random}} blood supply.",
  mich=MM("Most (but not all) small local cutaneous flaps based on random blood supply.<br>" + M_F1),
  addl="Random pattern flaps are designed based on the size of the flap base rather than a named vessel. All free flaps are axial. [Review of PRS Ch. 26]",
  tags=BASE+(MI4, RP, PE))

C("A {{c1::peninsular}} flap has skin and vessel intact in the pedicle, whereas an {{c2::island}} flap has vessels intact but no skin over the pedicle.",
  grabb=G(G_F3),
  addl="Peninsular - skin and vessel intact in pedicle. Island - vessels intact, but no skin over pedicle. [PRS Essentials Ch. 6]",
  tags=BASE+(PE,))

C("The size of an axial flap is limited only by the vessel's {{c1::angiosome}}.",
  grabb=G("The size of an axial flap is limited only by the vessel's angiosome, which is the territory of tissue that is supplied by a vessel." + "<br>" + G_F4),
  janis=JA(J_F2), tags=BASE+(JA4,))

C("Taylor and Palmer proposed approximately {{c1::40}} angiosomes in the body.",
  extra="A single source vessel may supply multiple angiosomes.",
  janis=JA("In 1987, Taylor and Palmer proposed 40 angiosomes linked to one another by either true anastomotic arteries of similar caliber or reduced-caliber choke anastomotic vessels.<br>" + J_F2),
  addl='Landmark: Taylor GI, Palmer JH. The vascular territories (angiosomes) of the body: experimental study and clinical applications. Br J Plast Surg. 1987;40(2):113-141. <a href="https://doi.org/10.1016/0007-1226(87)90185-8">doi</a> (PMID 3567445)',
  tags=BASE+(JA4, LM))

C("A single source vessel may supply {{c1::multiple}} angiosomes.",
  janis=JA("A single source vessel may supply multiple angiosomes."),
  mich=MM("The majority of flaps cover more than two angiosomes."), tags=BASE+(JA4, MI4))

C("A {{c1::perforasome}} is the territory of tissue supported by a single {{c2::perforator}}.",
  extra="Multiple perforasomes compose the angiosome of a source vessel.",
  grabb=G("The maximum flap size based on a perforator becomes a perforasome, which is the territory of tissue supported by that perforator.<br>" + G_F4),
  janis=JA(J_F55, 5), addl='Landmark: Saint-Cyr M, Wong C, Schaverien M, Mojallal A, Rohrich RJ. The perforasome theory: vascular anatomy and clinical implications. Plast Reconstr Surg. 2009;124(5):1529-1544. <a href="https://doi.org/10.1097/PRS.0b013e3181b98a6c">doi</a> (PMID 20009839)',
  tags=BASE+(JA5, LM))

C("More than {{c1::350}} clinically relevant individual perforators have been identified, each supplying its own perforasome.",
  janis=JA("More than 350 clinically relevant, individual perforators have been identified, arising from varying source vessels; each supplies its own three-dimensional vascular territory (perforasome).", 5),
  tags=BASE+(JA5,))

C("Each perforasome is connected to adjacent perforasomes by {{c1::linking}} vessels, which are analogous to {{c2::choke}} vessels.",
  janis=JA("Each perforasome is connected to adjacent ones by linking vessels that are analogous to choke vessels, as described by Taylor.<br>" + J_F55, 5),
  tags=BASE+(JA5,))

C("In essence, multiple {{c1::perforasomes}} compose the {{c2::angiosome}} of a source vessel.",
  janis=JA("In essence, multiple perforasomes compose the angiosome of a source vessel.", 5),
  grabb=G(G_F4), tags=BASE+(JA5,))

C("Zones of high perforator density on the body are called {{c1::hot spots}}; areas of lower perforator distribution are {{c2::cold spots}}.",
  extra="Designing a flap over a hot spot maximizes incorporation of perforators and their linking vessels.",
  janis=JA(J_F56, 5), tags=BASE+(JA5,))

C("Bringing fascia with a flap inherently increases blood supply, as discovered by {{c1::Ponten}} in {{c2::1981}}.",
  grabb=G("Bringing fascia with a flap inherently increases the blood supply, as was discovered by Ponten in 1981."),
  addl='Landmark: Ponten B. The fasciocutaneous flap: its use in soft tissue defects of the lower leg. Br J Plast Surg. 1981;34(2):215-220. <a href="https://doi.org/10.1016/s0007-1226(81)80097-5">doi</a> (PMID 7236984)',
  tags=BASE+(LM,))

C("Fasciocutaneous flaps were first classified by {{c1::Cormack and Lamberty}} based on the pattern of vascularization from the {{c2::perforators}}.",
  grabb=G("These flaps were initially classified by Cormack and Lamberty in 1984 based on the pattern of vascularization from the perforators."),
  addl='Landmark: Cormack GC, Lamberty BG. A classification of fascio-cutaneous flaps according to their patterns of vascularisation. Br J Plast Surg. 1984;37(1):80-87. <a href="https://doi.org/10.1016/0007-1226(84)90049-3">doi</a> (PMID 6692066)',
  tags=BASE+(LM,))

C("{{c1::Nakajima}} grouped fasciocutaneous flaps by the {{c2::path}} and {{c2::tissue}} the perforator traveled through to reach the skin.",
  grabb=G("In 1986, Nakajima grouped them based on the path and tissue that the perforator traveled to reach the skin."),
  janis=JA(J_F3), addl='Landmark: Nakajima H, Fujino T, Adachi S. A new concept of vascular supply to the skin and classification of skin flaps according to their vascularization. Ann Plast Surg. 1986;16(1):1-19. <a href="https://doi.org/10.1097/00000637-198601000-00001">doi</a> (PMID 3273007)',
  tags=BASE+(JA4, LM))

C("Modern discussion simplifies perforators into {{c1::direct cutaneous}}, {{c1::septocutaneous}}, and {{c1::musculocutaneous}} types.",
  grabb=G("In modern discussion, these groups are generally simplified into direct cutaneous perforators, septocutaneous perforators, and musculocutaneous perforators.<br>" + G_F5),
  mich=MM(TBL_MN_FC), tags=BASE+(MI4, MI5))

C("Indirect perforators may traverse intermediary {{c1::nerve}}, {{c1::vein}}, {{c1::bone/periosteum}}, {{c1::tendon}}, or {{c1::gland}} besides muscle.",
  janis=JA("An indirect perforator passes through an intermediary structure before crossing the deep fascia en route to the skin: muscle (most common), or nerve, vein, bone/periosteum, tendon, or gland.", 5),
  tags=BASE+(JA5,))

C("The {{c1::musculocutaneous}} (indirect) type is the most common perforator supplying perforator flaps.",
  janis=JA("Indirect musculocutaneous/myocutaneous type perforators travel through muscle and are the most common.", 5),
  mich=MM("Indirect perforators first pass through an intermediary structure before ultimately reaching the subdermal plexus, for example a muscle or musculocutaneous perforator.", 5),
  tags=BASE+(JA5, MI5))

C("Mathes and Nahai formulated the accepted classification of muscle flaps based on {{c1::type of vascular supply}} in {{c2::1981}}.",
  grabb=G("In 1981, Mathes and Nahai formulated what is now the accepted classification of muscle flaps based on the type of vascular supply.<br>" + G_F6),
  janis=JA(J_F7), mich=MM(M_F6),
  addl='Landmark: Mathes SJ, Nahai F. Classification of the vascular anatomy of muscles: experimental and clinical correlation. Plast Reconstr Surg. 1981;67(2):177-187. <a href="https://doi.org/10.1097/00006534-198167020-00007">doi</a> (PMID 7465666)',
  tags=BASE+(JA4, MI4, LM))

C("Muscle flaps are classified by the type of vessel supplying them and whether that vessel can support the {{c1::entirety of the muscle flap}}.",
  grabb=G("They are classified by not only the type of blood vessel supplying them but also whether the vessel can support the entirety of the muscle flap.<br>" + G_F6),
  tags=BASE)

C("Mathes and Nahai type {{c1::II}} is the most common type of muscle in the body.",
  extra="A type II muscle cannot survive on its minor pedicles alone.",
  mich=MM("Type II: single dominant pedicle and one or more minor pedicles; flap cannot survive on minor pedicles alone; most common type of muscle in the body.<br>" + TBL_MN_M),
  tags=BASE+(MI4, BR))

C("Mathes and Nahai type {{c1::III}} muscle flaps can survive on {{c2::either pedicle alone}}.",
  mich=MM("Type III: two dominant pedicles; flap can survive on either pedicle alone, for example rectus abdominis and gluteus maximus.<br>" + TBL_MN_M),
  tags=BASE+(MI4,))

C("In a Mathes and Nahai type IV muscle, each segmental pedicle supplies only {{c1::a portion of the flap}}.",
  extra="Type IV has the most limited arc of rotation and is the least reliable for transfer - for example, the sartorius.",
  mich=MM("Type IV: segmental pedicles; multiple pedicles enter along the course of the muscle, each supplies a portion of the flap; least reliable type.<br>" + TBL_MN_M),
  janis=JA("Muscle flaps with a segmental vascular pattern (type IV) have the most limited arc of rotation and are the least reliable for transfer, for example the sartorius muscle."),
  tags=BASE+(MI4, JA4, BR))

C("Mathes and Nahai type {{c1::V}} muscle flaps can survive on their {{c2::segmental pedicles}} alone.",
  extra="This is what distinguishes type V from type II, whose minor pedicles cannot support the flap alone.",
  mich=MM("Type V: one dominant pedicle and secondary segmental pedicles; flap can survive on the segmental pedicles alone, for example latissimus dorsi and pectoralis major.<br>" + TBL_MN_M),
  tags=BASE+(MI4, BR))

C("The difference between a Mathes and Nahai type {{c1::II}} and type {{c1::V}} muscle is whether the flap can survive on the {{c2::secondary pedicles}} alone.",
  extra="Type II secondary pedicle cannot support the flap alone; type V segmental pedicles can.",
  mich=MM("Question you will be asked: what is the difference between a type II and type V flap? A type II flap has a secondary pedicle that cannot support the flap alone; a type V flap can be transferred on the secondary pedicles, which are segmental."),
  tags=BASE+(MI4, BR))

C("Michigan examples of Mathes and Nahai type {{c1::I}} muscles are the {{c2::gastrocnemius}} and {{c2::tensor fascia lata}}.",
  mich=MM(TBL_MN_M), janis=JA(J_F7), tags=BASE+(MI4, JA4))

C("Michigan examples of Mathes and Nahai type {{c1::II}} muscles are the {{c2::soleus}}, {{c2::gracilis}}, {{c2::rectus femoris}}, and {{c2::biceps femoris}}.",
  extra="[CONFLICT: Grabb Figure 4.6 appears to label rectus femoris as the type 1 example, whereas Michigan classifies rectus femoris as type II and labels tensor fascia lata as type I. Do not rely on the Grabb figure label; use the Michigan text.]",
  mich=MM(TBL_MN_M), grabb=G(G_F6), tags=BASE+(MI4, NR))

C("Michigan examples of Mathes and Nahai type {{c1::III}} muscles are the {{c2::rectus abdominis}} and {{c2::gluteus maximus}}.",
  mich=MM(TBL_MN_M), tags=BASE+(MI4,))

C("Michigan examples of Mathes and Nahai type {{c1::IV}} muscles are the {{c2::sartorius}} and {{c2::tibialis anterior}}.",
  mich=MM(TBL_MN_M), tags=BASE+(MI4,))

C("Michigan examples of Mathes and Nahai type {{c1::V}} muscles are the {{c2::latissimus dorsi}} and {{c2::pectoralis major}}.",
  mich=MM(TBL_MN_M), tags=BASE+(MI4,))

C("Review of PRS lists type {{c1::IV}} vascular pattern muscles as including {{c2::sartorius}}, {{c2::tibialis anterior}}, and the {{c2::external oblique}}.",
  addl="Other type IV muscles listed: extensor digitorum longus, extensor hallucis longus, flexor digitorum longus, flexor hallucis longus. [Review of PRS Ch. 26]",
  tags=BASE+(RP,))

C("Review of PRS lists type {{c1::V}} vascular pattern structures as the {{c2::fibula}}, {{c2::internal oblique}}, {{c2::latissimus dorsi}}, and {{c2::pectoralis major}}.",
  addl="[Review of PRS Ch. 26]", tags=BASE+(RP,))

C("Michigan examples of Mathes and Nahai fasciocutaneous type {{c1::A}} are the {{c2::temporoparietal fascia}} and {{c2::groin}} flaps.",
  mich=MM(TBL_MN_FC + "<br>" + M_F5), tags=BASE+(MI4,))

C("The Michigan example of Mathes and Nahai fasciocutaneous type {{c1::B}} is the {{c2::radial forearm}} flap.",
  mich=MM(TBL_MN_FC + "<br>" + M_F5), tags=BASE+(MI4,))

C("The Michigan example of Mathes and Nahai fasciocutaneous type {{c1::C}} is the {{c2::anterolateral thigh}} flap.",
  mich=MM(TBL_MN_FC + "<br>" + M_F5), tags=BASE+(MI4,))

C("Mathes and Nahai fasciocutaneous type {{c1::A}} and {{c1::B}} pedicles are relatively constant in location, whereas type {{c2::C}} pedicles are more variable.",
  mich=MM("Type A and B pedicles are relatively constant in location; type C pedicles have more variability in location."),
  tags=BASE+(MI4,))

C("A fasciocutaneous flap pedicle can be lengthened by {{c1::tracing perforators back to the source vessel}}.",
  mich=MM("Pedicle can be lengthened by tracing perforators back to source vessel."),
  janis=JA("Pedicle length can be increased by dissecting the perforator back to its origin.", 5),
  tags=BASE+(MI4, MI5, JA5))

C("{{c1::Fascia-only}} flaps are advantageous because the donor site can be closed primarily.",
  mich=MM("Fascia-only flaps advantageous because donor site can be closed primarily; fasciocutaneous flaps may or may not require skin graft to close the donor site."),
  janis=JA(TBL_FC_PROS), tags=BASE+(MI4, JA4))

C("Fascial flaps are indicated when secondary procedures are anticipated beneath the flap because they are {{c1::easier to elevate at reoperation}}.",
  mich=MM("Cases where secondary procedures anticipated under flap; fascial flaps easier to elevate during reoperative procedures. They also provide a better gliding surface for coverage of exposed tendons."),
  tags=BASE+(MI4,))

C("Muscle flaps are indicated when a {{c1::bulkier}} reconstruction is needed, to eradicate {{c2::dead space}}, or to restore motor function.",
  mich=MM("Muscle flaps are useful when a bulkier reconstruction is needed, for eradication of dead space, when tissue with robust blood supply is needed because of risk of infection or poor perfusion, and for restoration of motor function."),
  tags=BASE+(MI4,))

C("A {{c1::pedicled}} flap remains attached to its vascular supply; a {{c2::free}} flap has a transected blood supply reanastomosed near the recipient site.",
  grabb=G("A pedicled flap remains attached to its vascular supply. A free flap has a transected blood supply which is then anastomosed to a new blood supply near the recipient site."),
  mich=MM("Pedicled flap: remains attached to native vascular supply. Free flap: fully detached from vascular supply and reconnected to recipient vessels using microvascular technique."),
  tags=BASE+(MI4,))

C("The more {{c1::isolated}} the vascular pedicle is from surrounding soft tissue, the greater the flap's freedom of movement.",
  grabb=G("For flaps in general, the more isolated the vascular pedicle is from its surrounding soft tissue, the greater the freedom of movement of the flap."),
  tags=BASE)

C("For pedicled flap selection, it is crucial to accurately estimate the {{c1::reach}} of the flap before elevation.",
  grabb=G("For pedicled flap selection, it is crucial for the reconstructive surgeon to accurately estimate the reach of any given flap."),
  tags=BASE)

C("Free flaps remove the limitation of flap {{c1::reach}}, offering flexibility in movement and {{c2::donor site}} choice.",
  grabb=G("Provided there is a recipient vessel, free flaps offer great flexibility in not only movement but also donor site choice, as the surgeon is no longer limited by the reach of a flap."),
  tags=BASE)

C("Classically flaps are raised on {{c1::anterograde}} arterial flow, but some are based on {{c2::reverse or retrograde}} flow.",
  grabb=G(G_F7), mich=MM("Reverse flow flaps: dominant supply is divided, flap left to survive on intact distally based vessels that form connections to another blood supply system."),
  tags=BASE+(MI4,))

C("The reverse radial forearm flap is based on flow from the {{c1::ulnar}} artery across the {{c2::palmar arch}}, then retrograde up the {{c3::radial}} artery.",
  grabb=G(G_F7),
  addl="ASPS in-service: a pedicled radial forearm flap reaching the dorsum of the hand must be distally based on retrograde flow, not random or free. [Grabb Ch. 4 review question 1]",
  tags=BASE+(BR,))

C("Reverse-flow flaps succeed without a named venous drainage because the {{c1::venae comitantes}} are effectively {{c2::valveless}}, permitting retrograde flow.",
  extra="Janis attributes reverse flow to venae comitantes, bypass vessels, and valvular incompetence.",
  addl="ASPS in-service study guide: what is the probable explanation for the success of the reverse radial forearm and sural flaps despite the lack of a named venous drainage? A valveless system in the venae comitantes, which permits retrograde flow.",
  tags=BASE+(BR,))

# =====================================================================
# SECTION 4 - DELAY, SUPERCHARGING, COMPOUND FLAPS
# =====================================================================
C("The delay phenomenon applies a {{c1::sublethal}} amount of ischemia, which dilates the remaining blood supply and {{c2::preconditions}} the flap to ischemia.",
  grabb=G("The delay phenomenon occurs when a sublethal amount of ischemia is applied to the flap, typically through partial elevation and division of a portion of the blood supply, which then stimulates dilation of the remaining blood supply and preconditions the flap to ischemia."),
  addl="Delay is also known as ischemic preconditioning. [ASPS in-service 2020]",
  tags=BASE+(BR,))

C("Delay of a pedicled transverse rectus abdominis myocutaneous (TRAM) flap ligates the {{c1::superficial}} and {{c1::deep inferior epigastric}} arteries at a first stage.",
  extra="This forces the flap to survive on the superior epigastric vessels.",
  grabb=G("A well-studied example is the increased success in pedicled TRAM flaps when the superficial and deep inferior epigastric arteries are ligated at a preliminary stage, forcing the flap to survive on the superior epigastric vessels."),
  addl='Landmark: Codner MA, Bostwick J, Nahai F, Bried JT, Eaves FF. TRAM flap vascular delay for high-risk breast reconstruction. Plast Reconstr Surg. 1995;96(7):1615-1622. <a href="https://doi.org/10.1097/00006534-199512000-00015">doi</a> (PMID 7480281)',
  tags=BASE+(LM, BR))

C("Vascular delay causes {{c1::hyperplasia}} and {{c1::hypertrophy}} of the vessel walls during the first {{c2::48 to 72}} hours of ischemia.",
  addl="[ASPS in-service 2020 rationale] Reference: Ghali S, Butler PEM, Tepper OM, et al. Vascular delay revisited. Plast Reconstr Surg. 2007;119(6):1735-1744. (PMID 17440348)",
  tags=BASE+(BR, LM))

C("After delay, transected sympathetic nerves release {{c1::norepinephrine}}, causing vasoconstriction for up to {{c2::30}} hours and augmenting early ischemia.",
  addl="[ASPS in-service 2020 rationale]", tags=BASE+(BR,))

C("With delay, choke vessels reorient along the {{c1::long}} axis of the flap, enhancing blood supply to the distal regions most prone to necrosis.",
  addl="[ASPS in-service 2020 rationale]", tags=BASE+(BR,))

C("During late ischemia after delay, prostaglandin {{c1::E2}} (a vasodilator) increases while prostaglandin {{c2::F2}} and thromboxane (vasoconstrictors) decrease.",
  addl="[ASPS in-service 2020 rationale]", tags=BASE+(BR,))

C("Michigan states the interval between the delay procedure and the definitive procedure is usually {{c1::2 weeks}}.",
  extra="[MICHIGAN: usually 2 weeks]<br>[JANIS: most flaps can be divided safely at 10 days to 3 weeks; blood flow peaks after 1 week]<br>[ASPS in-service: optimal duration of delay is 7 days]",
  mich=MM("Time between delay and definitive procedure is usually 2 weeks.<br>" + TBL_STAGED),
  tags=BASE+(MI4, NR))

C("The single most important factor in the delay phenomenon is the {{c1::magnitude of the ischemia}}.",
  addl="ASPS in-service study guide: the single most important factor in the delay phenomenon, assuming ultimate flap viability, is the magnitude of the ischemia.",
  tags=BASE+(BR,))

C("An {{c1::effective}} delay technically divides all collateral circulation to the tissue except the {{c2::major nutrient artery}}.",
  extra="This usually requires peripheral incisions plus undermining.<br>Functionally, effective delay produces maximal ischemia without tissue necrosis.",
  addl="ASPS in-service study guide, flaps module.", tags=BASE+(BR,))

C("Balancing delay against ingrowth from the recipient bed, the in-service guide gives the optimal duration of flap delay as {{c1::7 days}}.",
  extra="[ASPS in-service: 7 days]<br>[MICHIGAN: about 2 weeks]<br>[JANIS: divide at 10 days to 3 weeks]",
  addl="ASPS in-service study guide, flaps module.", tags=BASE+(BR, NR))

C("Functionally significant vascular connections between a flap and its recipient bed are evident at day {{c1::7}}.",
  extra="Circulation stays greater than normal for 2 to 3 weeks while connections mature.",
  addl="ASPS in-service study guide, flaps module: marked decrease in circulation for about 12 hours, congestive edema at 24 hours, vessel reorientation at 3 days, increased circulation to day 7.",
  tags=BASE+(BR,))

C("Division of a flap pedicle at 3 weeks may be unsafe if the recipient bed is {{c1::ischemic or fibrotic}}, as in a chronic radiation wound.",
  addl="ASPS in-service study guide, flaps module.", tags=BASE+(BR,))

C("Turbocharging siphons flow from a vessel already {{c1::intrinsic}} to the flap territory, whereas supercharging uses an {{c2::unrelated}} source vessel.",
  grabb=G(G_F8),
  mich=MM("Supercharging: enhancing blood supply of a pedicled flap by performing microvascular anastomosis to a secondary pedicle of the flap."),
  addl='Reference: Jeong EC, Hwang SH, Eo SR. Vascular augmentation in renal transplantation: supercharging and turbocharging. Arch Plast Surg. 2017;44(3):238-242.',
  tags=BASE+(MI4,))

C("{{c1::Composite}} flaps are the most commonly used compound flaps.",
  extra="Examples: latissimus dorsi myocutaneous flap (muscle and skin); fibula osteocutaneous flap (bone and skin).",
  grabb=G("Composite flaps are the most commonly used compound flaps and consist of multiple tissue types supported by a singular vascular source."),
  janis=JA(J_F8), tags=BASE+(JA4,))

C("{{c1::Conjoined}} flaps are connected through a common physical boundary but are too large for one pedicle and keep {{c2::independent}} blood supplies.",
  extra="A large TRAM flap harvested on both deep inferior epigastric arteries is a conjoined flap.",
  grabb=G("Conjoined flaps are flaps that are connected through a common physical boundary but are too large to be maintained on a single vascular pedicle and thus maintain their independent blood supply."),
  mich=MM("Conjoined flap: has multiple territories, each with independent vascular supply, but territories remain connected."),
  tags=BASE+(MI4,))

C("With perforasome theory, any flap harvested on {{c1::multiple perforators}} could be considered a conjoined flap.",
  grabb=G("With the advent of the perforasome theory, any flap harvested on multiple perforators could be considered a conjoined flap."),
  tags=BASE)

C("{{c1::Chimeric}} flaps, also called {{c1::polyflaps}}, are multiple independent flaps traced to a single {{c2::source}} vessel.",
  extra="Michigan: chimeric territories are NOT connected except by the common source vessel; conjoined territories remain connected.",
  grabb=G("Chimeric flaps, also known as polyflaps, consist of multiple otherwise independent flaps that can be harvested by tracing their pedicles to a single source vessel."),
  mich=MM("Chimeric flap: has multiple territories, each with independent vascular supply (perforators or named branches), but territories are NOT connected except by connection to a common source vessel."),
  tags=BASE+(MI4,))

C("The most common source of chimeric flaps is the {{c1::subscapular}} vessel system, which feeds fascia, muscle, skin, and bone.",
  grabb=G("The most common source of chimeric flaps is the subscapular vessel system, as it feeds independent pedicles to fascia, muscle, skin, and bone."),
  tags=BASE)

C("Chimeric flaps usually come from the {{c1::subscapular}} or {{c1::circumflex femoral}} arterial systems.",
  grabb=G("Compound flaps like chimeric flaps have blood supply requirements and usually come from the subscapular or circumflex femoral arterial systems."),
  tags=BASE)

C("Conjoined flaps require a body of tissue supplied by {{c1::two}} major blood vessels.",
  grabb=G("Conjoined flaps require a body of tissue that is supplied by two major blood vessels."), tags=BASE)

# =====================================================================
# SECTION 5 - METHOD OF TRANSFER AND MOVEMENT
# =====================================================================
C("Flaps can come from {{c1::local}}, {{c1::regional}}, or {{c1::distant}} tissues.",
  grabb=G("In general, flaps can come from local, regional, or distant tissues.<br>" + TBL_MOVE),
  mich=MM("Local flap: shares a side with the defect. Regional flap: in the same region of the body but does not share a defect margin. Distant flap: located in a different part of the body."),
  addl="PRS Essentials: local movement is advancement, rotation, or transposition; regional movement is transposition or interpolation. [Review of PRS Ch. 26]",
  tags=BASE+(MI4, PE))

C("Grabb classifies flap movement into {{c1::rotation}}, {{c1::advancement}}, and {{c1::transposition}}.",
  extra="Advancement subtypes: V-to-Y, keystone, bipedicled.<br>Transposition subtypes: Z-plasty, rhomboid, bilobed.",
  grabb=G(TBL_MOVE), tags=BASE)

C("Michigan lists methods of flap transfer as advancement, transposition, rotation, {{c1::interpolation}}, {{c1::jumping}}, and free.",
  mich=MM(TBL_MOVEMENT_MI), tags=BASE+(MI4,))

C("Local flaps can be islandized on a small perforator, but islandized flaps are more commonly {{c1::regional}}.",
  grabb=G(G_F9), tags=BASE)

C("Distant tissue may be attached to a recipient site while still attached to its origin, healed, then detached in a second stage as a {{c1::tubed}} flap.",
  extra="Groin flaps to cover the hand remain a used example.",
  grabb=G(G_F10),
  janis=JA("Tubed flaps are pedicled flaps that can be walked to the recipient site in multiple stages from a distant location; the lateral edges are sutured together to create a tube, decreasing infection risk and raw surface exposed. These are rarely used."),
  tags=BASE+(JA4,))

C("Some of the earliest descriptions of nasal reconstruction by {{c1::Branca}} and {{c1::Tagliacozzi}} used a distant tubed {{c2::arm}} flap.",
  extra="Described in the 15th and 16th centuries.",
  grabb=G(G_F10), tags=BASE)

C("Advancement flaps are moved by sliding or stretching toward the defect in one direction and therefore require skin {{c1::laxity}}.",
  mich=MM(M_F3A), grabb=G(TBL_MOVE), tags=BASE+(MI4,))

C("{{c1::Burow}} triangles are made at the base of an advancement flap to correct the length discrepancy between the wound and flap margins.",
  mich=MM("Burow triangles made at base to facilitate advancement and closure, helping correct length discrepancy between skin surrounding the wound and the skin of the flap margin.<br>" + M_F3A),
  janis=JA(J_F9), tags=BASE+(MI4, JA4))

C("A {{c1::bipedicled}} advancement flap is made by an incision {{c2::parallel}} to the defect and is useful for {{c3::longitudinal}} extremity defects.",
  mich=MM("Bipedicle advancement flap: incision parallel to the defect, flap undermined and advanced, useful for longitudinal defects of extremities."),
  tags=BASE+(MI4,))

C("A bipedicled advancement flap maintains skin connections in two directions, allowing a {{c1::2:1}} length-to-width ratio.",
  extra="The donor defect is typically skin grafted to minimize opposing tension and allow greater advancement.",
  addl="[ASPS in-service 2022 rationale] The bipedicled advancement flap is a random pattern flap perfused from the dermal/subdermal plexus.",
  tags=BASE+(BR,))

C("When designing a double-pedicle advancement flap, always design and elevate the {{c1::first}} flap completely to verify the necessity of the second.",
  janis=JA("Double-pedicle advancement: always design and elevate the first flap completely to verify necessity of second flap before incising."),
  tags=BASE+(JA4,))

C("An {{c1::island}} advancement flap has a pedicle not connected with surrounding skin, supplied only by subcutaneous tissue or an artery and vein.",
  mich=MM("Island advancement flap: pedicle of island flap not connected with surrounding skin, supplied only by connection with subcutaneous tissue (or artery/vein)."),
  tags=BASE+(MI4,))

C("A {{c1::V-Y}} advancement flap is raised in a V shape, advanced to fill the defect, and closed in a {{c2::Y}}.",
  mich=MM(M_F3A), grabb=G(TBL_MOVE), janis=JA(J_F10), tags=BASE+(MI4, JA4))

C("For a V-Y advancement flap, the triangle of skin should be {{c1::two to three}} times the diameter of the primary defect in length.",
  extra="Its width should equal the greatest width of the primary defect.",
  janis=JA(J_F10), tags=BASE+(JA4,))

C("A V-Y flap is useful on the {{c1::face}} and {{c1::fingertips}} to fill defects, or in an advancement design to {{c2::release contracture}}.",
  mich=MM("V-Y advancement flap useful on face and fingertips to fill defects (island design) or to release contracture (advancement design). The flap may be modified to a Y-V variation."),
  tags=BASE+(MI4,))

C("{{c1::Pivotal}} flaps move around a fixed point at the base of the pedicle.",
  extra="Michigan subdivides pivotal flaps into rotation (curvilinear) and transposition (linear) flaps.",
  mich=MM("Pivotal flaps: moves around fixed point at base of pedicle. Rotation flap: pivotal flap with curvilinear configuration. Transposition flap: pivotal flap with linear configuration."),
  tags=BASE+(MI4,))

C("For a rotation flap, the height of the defect equals {{c1::one-half to one}} times the radius of the flap curvature.",
  mich=MM("Height of the defect = 1/2 to 1 times radius of flap curvature.<br>" + M_F3A),
  tags=BASE+(MI4,))

C("A rotation flap designed with an incision length about {{c1::4}} times the width of the defect typically does not require a Burow triangle.",
  mich=MM("Flap design with length of incision about 4 times width of the defect typically does not require Burow's triangle to equalize length."),
  tags=BASE+(MI4,))

C("A {{c1::back cut}} at the base of a rotation flap shifts the {{c2::pivot point}} to reduce tension of closure.",
  mich=MM("Back cut at base of flap shifts pivot point to reduce tension of closure.<br>" + M_F3A),
  janis=JA(J_F11), tags=BASE+(MI4, JA4))

C("On the face, a rotation flap should be based {{c1::inferiorly}} to facilitate lymphatic and venous drainage.",
  mich=MM("Flap should be inferiorly based on face to facilitate lymphatic and venous drainage."),
  tags=BASE+(MI4, BR))

C("Rotation flaps are useful for {{c1::scalp}} defects and {{c1::sacral pressure sores}}.",
  mich=MM("Useful for scalp defects and sacral pressure sores, among other defects."),
  tags=BASE+(MI4,))

C("Undermining the base and pivot point of a rotation flap facilitates advancement and limits {{c1::standing cutaneous deformity}}.",
  mich=MM("Undermining base of flap and pivot point facilitates advancement and limits standing cutaneous deformity."),
  tags=BASE+(MI4,))

C("A transposition flap must be designed {{c1::longer}} than the defect to be covered, otherwise a {{c2::back-cut}} may be necessary.",
  janis=JA(J_F12), tags=BASE+(JA4,))

C("The donor site of a transposition flap can be closed by {{c1::skin graft}}, {{c1::direct suture}}, or a {{c1::secondary flap}}.",
  janis=JA("Donor site can be closed by skin graft, direct suture, or secondary flap, for example a bilobed flap.<br>" + J_F13),
  tags=BASE+(JA4,))

# ------------------------------------------------- Z-plasty
C("A Z-plasty transposes two adjacent {{c1::triangular}} flaps that are {{c2::reversed}} to lengthen a tight scar or break up a linear scar.",
  janis=JA(J_F14 + "<br>" + TBL_Z), mich=MM(M_F4A + "<br>" + TBL_ZM),
  addl="Z-plasty is useful for increasing length along a central limb. [Review of PRS Ch. 26]",
  tags=BASE+(JA4, MI4, RP))

C("The Z-plasty central segment is oriented {{c1::along the direction of the desired lengthening}}, for example in the same direction as the scar to be released.",
  mich=MM("Classic design: central segment with limbs oriented at 60 degrees (although can be 30 to 90 degrees); three lines are equal in length; central segment oriented along the direction of the desired lengthening.<br>" + M_F4A),
  tags=BASE+(MI4, BR))

C("Z-plasty limbs are classically oriented at {{c1::60}} degrees, although they can range from {{c2::30 to 90}} degrees.",
  mich=MM(TBL_ZM + "<br>" + M_F4B), janis=JA(TBL_Z), tags=BASE+(MI4, JA4))

C("Z-plasty increases tissue length {{c1::longitudinally}} at the expense of {{c2::width}}.",
  mich=MM("Moves lateral tissue inward from both directions in order to increase tissue length longitudinally at the expense of width."),
  tags=BASE+(MI4,))

C("Z-plasty is used to lengthen scar contractures, change scar {{c1::direction}}, break up a scar, and release {{c2::epicanthal folds}} or constricting bands.",
  mich=MM("Used to lengthen scar contractures, change scar direction, break up scar, release epicanthal folds or constricting bands."),
  tags=BASE+(MI4,))

C("The actual gain in central limb length after Z-plasty is only {{c1::55 to 84}}% of predicted and varies with local skin tension.",
  janis=JA("Gain in central limb length is estimated to be 55 to 84% of predicted and varies with local skin tension.<br>" + TBL_Z),
  addl='Landmark: Furnas DW, Fischer GW. The Z-plasty: biomechanics and mathematics. Br J Plast Surg. 1971;24(2):144-160. <a href="https://doi.org/10.1016/s0007-1226(71)80030-3">doi</a> (PMID 4932089)',
  tags=BASE+(JA4, LM, BR))

C("Multiple Z-plasties can be designed in series, but the geometry of {{c1::one large}} Z-plasty is more effective for achieving skin lengthening.",
  janis=JA("Multiple Z-plasties can be designed in series, but the geometry of one large Z-plasty is more effective for achieving skin lengthening."),
  mich=MM(M_F4C), tags=BASE+(JA4, MI4, BR))

C("Compared with W-plasty, the outcome unique to Z-plasty is {{c1::lengthening of the scar}}.",
  extra="W-plasty is useful for scars that cross the relaxed skin tension lines but requires removal of healthy surrounding tissue.",
  addl="[ASPS in-service 2019 rationale] Review of PRS: W-plasty requires undermining and removal of healthy surrounding tissue for closure. [Review of PRS Ch. 26]",
  tags=BASE+(BR, RP))

C("Maximal contracture release occurs when the {{c1::central limb}} of the Z-plasty is drawn along the line of maximal tension.",
  addl="[ASPS in-service 2020 rationale] The Z-plasty central limb is drawn parallel to the line of maximal tension and subsequent limbs are drawn from it.",
  tags=BASE+(BR,))

C("A {{c1::curvilinear}} modification of the Z-plasty using {{c2::double opposing semicircular}} flaps can close circular defects.",
  janis=JA(J_F15), tags=BASE+(JA4,))

# ------------------------------------------------- rhomboid / bilobed / note
C("In a {{c1::rhomboid (Limberg)}} flap, the longitudinal axis of the rhomboid excision parallels the line of {{c2::minimal skin tension}}.",
  janis=JA(J_F16), mich=MM(M_F3D),
  addl="Rhomboid flaps are a rotation flap based on a rhomboid skin design that allows the donor site to close primarily. [Review of PRS Ch. 26]",
  tags=BASE+(JA4, MI4, RP))

C("A rhomboid flap defect must have {{c1::60}}-degree and {{c2::120}}-degree angles.",
  extra="The technique can be expanded to create a double or triple rhomboid flap.",
  janis=JA(J_F16), mich=MM("Defect made into rhombic shape (equilateral parallelogram) with 60 and 120 degree angles.<br>" + M_F3D),
  tags=BASE+(JA4, MI4, BR))

C("For a rhomboid flap, {{c1::four}} flaps can be designed around the sides of the defect, choosing the one with best skin mobility and scar placement.",
  mich=MM("Four flaps can be designed around sides of the defect, flap design chosen with best skin mobility and scar placement.<br>" + M_F3D),
  tags=BASE+(MI4,))

C("The first side of a rhomboid flap is the {{c1::short diagonal}} of the rhombus extended at an equal length.",
  extra="The second side is a line parallel to and the same length as the nearest limb of the flap.",
  mich=MM("First side of flap is a short diagonal of rhombus extended at an equal length; second side of flap is a line parallel to and same length as nearest limb of flap.<br>" + M_F3D),
  tags=BASE+(MI4,))

C("The {{c1::Dufourmentel}} flap is a rhomboid variant that can be drawn with angles up to {{c2::90}} degrees.",
  janis=JA("Dufourmentel flap is similar to the rhomboid flap but can be drawn with angles up to 90 degrees."),
  mich=MM("Dufourmentel flap: variation of rhomboid flap used for rhomboid-like defects with angles other than the classic 60 and 120 degrees."),
  tags=BASE+(JA4, MI4))

C("The first side of a Dufourmentel flap is drawn at an angle {{c1::halfway}} between a line extending the short diagonal and a line extending the side of the defect.",
  mich=MM("First side of flap is same length of defect, drawn at angle halfway between a line extending from a short diagonal and a line extending from the side of the defect; second side is parallel to the long diagonal of the defect and the same length as the defect."),
  tags=BASE+(MI4,))

C("A {{c1::bilobed}} flap is used when donor site closure of a single lobe the size of the defect is not possible.",
  extra="The second lobe is smaller than the primary lobe and designed perpendicular to the axis of the first lobe.",
  janis=JA(J_F13),
  addl="A bilobed flap is a double transposition flap. [Review of PRS Ch. 26] PRS Essentials: bilobed flap for defects up to 1.5 cm. [PRS Essentials Ch. 6]",
  tags=BASE+(JA4, RP, PE))

C("In a bilobed flap, the two flaps are raised {{c1::45 to 50}} degrees apart, with total arc of movement limited to {{c2::90 to 100}} degrees.",
  mich=MM("Two flaps raised 45 to 50 degrees apart next to the defect; total arc of movement should be limited to 90 to 100 degrees."),
  tags=BASE+(MI4, BR))

C("A bilobed flap is useful for {{c1::nasal tip}} defects, where the second flap donor site on the {{c2::nasal dorsum}} has sufficient laxity for closure.",
  mich=MM("Useful for nasal defects where site of the defect (nasal tip) does not have laxity for primary closure, but donor site of second flap (nasal dorsum) has sufficient laxity for closure."),
  tags=BASE+(MI4, BR))

C("A triangular-shaped {{c1::note}} flap closes a small circular defect less than {{c2::2 cm}} across.",
  extra="The tangent is drawn 1.5 times the defect diameter, parallel to the relaxed skin tension lines; the second side is the same length as the defect at 50 to 60 degrees; the distal tip is trimmed.",
  mich=MM("Triangular-shaped note flap: closure of small (<2 cm) circular defect with triangular-shaped transposition flap."),
  tags=BASE+(MI4,))

C("An {{c1::interpolation}} flap is transposed across intervening tissue into a defect that is near but {{c2::not adjacent}} to the donor site.",
  extra="The pedicle must pass over or under the intervening tissue. Examples: deltopectoral (Bakamjian) flap; Littler neurovascular digital pulp island flap.",
  janis=JA(J_F17),
  mich=MM("Interpolation flap: skin paddle transposed into the nearby defect over or under a skin bridge; base of flap is not contiguous with the defect initially and is divided in a secondary procedure."),
  tags=BASE+(JA4, MI4))

C("An {{c1::island transposition}} flap is the single-stage version of the {{c2::interpolation}} flap.",
  mich=MM("Island transposition flap: single-stage version of interpolation flap, transferred by pivoting or advancement."),
  tags=BASE+(MI4,))

C("A {{c1::hinge}} flap is elevated in the subcutaneous plane on a pedicle at one border of the defect and turned over into the defect like a {{c2::book}}.",
  extra="Designs with skin are used in full-thickness defects requiring internal lining, as in nasal reconstruction; designs without skin need a graft or second flap.",
  mich=MM("Hinge flaps: flap elevated in subcutaneous plane; pedicle base is on one border of the defect; flap is turned over into the defect like a book."),
  tags=BASE+(MI4,))

C("{{c1::Direct}} distant flaps are used when the donor site can be approximated to the defect - for example the {{c2::thenar}}, {{c2::cross-leg}}, and {{c2::groin}} flaps.",
  janis=JA("Direct flaps can be used when the donor site can be approximated to the defect: thenar flap, cross-leg flap, groin flap."),
  tags=BASE+(JA4,))

# ------------------------------------------------- keystone and propeller
C("A {{c1::keystone}} flap is a perforator-based {{c2::advancement}} flap, better described as such than as a true island flap.",
  extra="A true island flap is isolated on a vascular leash, such as an anterolateral thigh or medial sural artery perforator flap.",
  janis=JA(J_F511, 5), grabb=G(TBL_MOVE), tags=BASE+(JA5,))

C("A keystone flap requires {{c1::minimal}} subcutaneous undermining, because wide undermining would compromise flap perfusion.",
  addl="[ASPS in-service 2023 rationale] Rhomboid, bilobed, propeller, and bipedicled flaps all require wide undermining.",
  tags=BASE+(BR,))

C("The standard keystone flap is marked with lines drawn {{c1::90}} degrees from the superior and inferior edges of a {{c2::lenticular}} defect.",
  extra="Closure of the donor site is essentially a double V to Y.",
  janis=JA(J_F511, 5), addl="[ASPS in-service 2023 rationale]", tags=BASE+(BR, JA5))

C("The keystone flap uses a {{c1::1:1}} ratio for the width of the defect to the width of the flap.",
  extra="The height of the keystone equals the short axis of the defect ellipse and is parallel to the maximal resulting tension vector.",
  addl="[ASPS in-service 2024 rationale] Reference: Behan FC. The keystone design perforator island flap in reconstructive surgery. ANZ J Surg. 2003;73(3):112-120. (PMID 12608972)",
  tags=BASE+(BR, LM))

C("The keystone flap is based on {{c1::randomly located}} fasciocutaneous and musculocutaneous perforators.",
  extra="Advancement of the central portion closes the wound directly, with the line of maximum tension at the flap midline; V-Y advancement at each end reduces tension.",
  addl="[ASPS in-service 2024 rationale]", tags=BASE+(BR,))

C("{{c1::Behan}} originally described four keystone flap types: direct closure, with or without grafting, double island, and rotation with advancement.",
  addl='Landmark: Behan FC. The keystone design perforator island flap in reconstructive surgery. ANZ J Surg. 2003;73(3):112-120. <a href="https://doi.org/10.1046/j.1445-2197.2003.02638.x">doi</a> (PMID 12608972)',
  tags=BASE+(LM, BR))

C("Sharp incision of the {{c1::deep fascia}} along the keystone flap margins mobilizes the flap without significant shear and tension.",
  addl="[ASPS in-service 2024 rationale]", tags=BASE+(BR,))

C("A propeller flap reaches its recipient site through {{c1::axial rotation}} of the perforator, usually {{c2::90 to 180}} degrees.",
  janis=JA(J_F510, 5), tags=BASE+(JA5,))

C("The term propeller flap was first used by {{c1::Hyakusoku}} in {{c2::1991}} for an adipocutaneous flap on a central subcutaneous pedicle rotated 90 degrees.",
  addl='Landmark: Hyakusoku H, Yamamoto T, Fumiiri M. The propeller flap method. Br J Plast Surg. 1991;44(1):53-54. <a href="https://doi.org/10.1016/0007-1226(91)90179-n">doi</a> (PMID 1993239)',
  tags=BASE+(LM, BR))

C("Propeller flaps do {{c1::not}} have a random blood supply and are not based on the {{c2::subdermal plexus}}.",
  extra="They are skin or fasciocutaneous flaps, not muscle flaps.",
  addl="[ASPS in-service 2024 rationale]", tags=BASE+(BR,))

C("Because perforators occur in predictable locations confirmable by {{c1::handheld Doppler}}, propeller flaps can be created as {{c2::freestyle}} flaps.",
  addl="[ASPS in-service 2024 rationale]", tags=BASE+(BR,))

# =====================================================================
# SECTION 6 - MANIPULATION
# =====================================================================
C("Tissue expansion induces both {{c1::mechanical}} and {{c1::biologic}} creep, increasing cellular proliferation and angiogenesis.",
  grabb=G("The stretch of expansion induces both mechanical and biologic creep, which increases cellular proliferation and angiogenesis."),
  tags=BASE)

C("With tissue expansion, the {{c1::dermis}} becomes thinned, the {{c2::epidermis}} thickens, and overall the skin is {{c3::thinner}}.",
  grabb=G("Dermis becomes thinned, epidermis thickens, and overall the skin is thinner."),
  tags=BASE)

C("The term prefabrication was first used in {{c1::1981}} by {{c2::Shen}} and refers to neovascularization of tissue by implantation of a {{c3::vascular pedicle}}.",
  grabb=G("Prefabrication as a term was first used in 1981 by Shen and specifically refers to neovascularization of a segment of a tissue through implantation of a vascular pedicle."),
  addl='Reference cited by Grabb: Yao ST. Microvascular transplantation of prefabricated free thigh flap. Plast Reconstr Surg. 1982;69(3):568. (PMID 7038734)',
  tags=BASE+(LM,))

C("Prelamination implants a device or other tissue type into a flap before transfer {{c1::without}} any manipulation of the blood supply.",
  extra="This is the key distinction from prefabrication, which introduces a new vascular pedicle.<br>Commonly used to implant cartilage grafts in a flap before head and neck reconstruction.",
  grabb=G("Prelamination describes implantation of a device or other tissue types in the flap prior to transfer without any manipulation of blood supply."),
  addl="A prelaminated flap is an axial flap modified with grafts such as mucosa, cartilage, or bone. [Review of PRS Ch. 26]",
  tags=BASE+(RP,))

C("In flap prefabrication, the transferred pedicle is wrapped in {{c1::Gore-Tex}} or {{c1::silicone}} sheet to prevent scarring around the pedicle.",
  mich=MM("Stage 1: transfer of a new vascular pedicle into an area of tissue that will be used to reconstruct the defect, with the pedicle wrapped in Gore-Tex or silicone sheet to prevent scarring around the pedicle."),
  tags=BASE+(MI4,))

C("A prefabricated flap can be raised on its new vasculature after approximately {{c1::6 to 8}} weeks.",
  extra="Janis states the new pedicle is buried and the flap elevated 6 weeks later.",
  mich=MM("Stage 2: the flap, based on new vasculature, can be raised after approximately 6 to 8 weeks.<br>" + TBL_STAGED),
  janis=JA("Prefabrication is another form of flap manipulation where a new dominant vascular pedicle is buried in the planned flap territory, and 6 weeks later the flap is elevated based on the new pedicle."),
  tags=BASE+(MI4, JA4, NR))

C("A prelaminated flap is transferred after approximately {{c1::2 to 4}} weeks, a shorter interval than prefabrication because the {{c2::blood supply is not altered}}.",
  mich=MM("Stage 2: raise flap en bloc as composite flap and transfer to recipient site after approximately 2 to 4 weeks (shorter maturation time than prefabrication because vascular supply is not altered).<br>" + TBL_STAGED),
  tags=BASE+(MI4,))

C("{{c1::Venous congestion}} is a common complication of flap prefabrication and may be lessened with flap {{c2::delay}}.",
  mich=MM("Venous congestion is a common complication of prefabrication (may be lessened with flap delay). Flap delay helps to hasten neovascularization."),
  tags=BASE+(MI4,))

C("Janis states that prefabrication is {{c1::unreliable}} and rarely used.",
  extra="Michigan agrees it is rarely used because of the availability of many alternative flap options.",
  janis=JA("Prefabrication is unreliable and rarely used."), tags=BASE+(JA4,))

C("Prelamination is useful for {{c1::nasal}} reconstruction, where skin grafts and cartilage reconstruct lining and framework before transfer.",
  extra="Michigan: prelamination allows custom-made flaps for specialized 3D areas such as the central face and penis.",
  janis=JA("Prelamination is useful for nasal reconstruction where skin grafts and cartilage can be used to reconstruct lining and framework in the forehead or free radial forearm flap."),
  tags=BASE+(JA4, MI4))

C("The {{c1::crane principle}} uses a pedicled flap to lift, transport, and deposit {{c2::subcutaneous tissue}} onto a recipient bed.",
  extra="After 10 to 21 days new vessels grow in the recipient bed; the superficial one-half to three-fourths is then returned to the donor site and the residual tissue skin grafted.",
  mich=MM("Crane principle: pedicled flap used to lift, transport, and deposit subcutaneous tissue to recipient bed.<br>" + TBL_STAGED),
  tags=BASE+(MI4,))

# =====================================================================
# SECTION 7 - FLAP DESIGN, DEFECT EVALUATION, ADJUNCTS
# =====================================================================
C("Before reconstruction, evaluation of a defect must consider not only tissue type but also {{c1::quality}} - skin color, thickness, and hair-bearing status.",
  grabb=G("This should be a detailed, thoughtful analysis that considers not only type of tissue but also quality, for example, recognizing skin loss and also skin color, thickness, and hair-bearing status."),
  tags=BASE)

C("After determining tissue loss, the surgeon determines loss of {{c1::function}} - muscle sacrifice, tooth-bearing bone, or lymphatic drainage.",
  grabb=G("After determination of tissue loss should come the determination of the loss of function, which may include functional muscle sacrifice, loss of tooth-bearing segments of bone, or loss of lymphatic drainage."),
  tags=BASE)

C("If patient or flap risk factors are high, it is prudent to choose {{c1::simpler, shorter}} reconstructions.",
  extra="Patient factors affecting success include weight, diabetes, smoking status, and clotting disorders.",
  grabb=G("If risk factors to the patient or flap are high, it is prudent to go with simpler, shorter reconstructions."),
  tags=BASE)

C("For oncologic defects with concern for pathologic margins, the wound should be temporized with a {{c1::dressing}} or {{c1::allograft skin substitute}}.",
  grabb=G("For oncologic defects, if there is concern for pathologic margins, the wound should be temporized with dressing or allograft skin substitute. When margins are confirmed to be clear, final flap reconstruction can proceed."),
  addl="ASPS in-service: for a large lentigo maligna of the cheek, await permanent pathology before performing a cervicofacial rotation flap.",
  tags=BASE+(BR,))

C("If proximate recipient vessels of sufficient caliber are not identifiable, consider a {{c1::vein graft}} or {{c1::arteriovenous loop}} to reach a more distant vessel set.",
  grabb=G("If these are not identifiable, then consideration can be given to performing vein grafts or arteriovenous loop to reach a more distant vessel set."),
  tags=BASE)

C("{{c1::Local}} flaps typically have the best tissue quality match for skin {{c2::color}} and {{c2::thickness}} because of their proximity to the wound.",
  grabb=G("Given their proximity to the wound, local flaps typically have the best tissue quality match with regard to skin color and thickness."),
  tags=BASE)

C("For free flaps, the pedicle {{c1::caliber}} should match the recipient vessel as closely as possible and the {{c2::length}} must reach the defect from the anastomosis.",
  grabb=G("Consideration of free flaps should include the caliber and length of the pedicle, which should match the caliber of the recipient vessel as best as possible and allow for the flap to reach the defect from the site of anastomosis."),
  tags=BASE)

C("Donor site scars should be designed to sit within {{c1::resting skin tension lines}} and ideally be hidden within {{c2::clothing}} lines.",
  grabb=G("Most commonly, these defects are closed primarily, and scars should be designed to sit within resting skin tension lines. Hiding scars within clothing lines is also ideal."),
  tags=BASE)

C("When a muscle flap is required, muscles with {{c1::redundant function}} should be chosen if possible.",
  grabb=G("If a muscle flap is needed, functional loss from harvest of the flap should be discussed and considered; if possible, muscles with redundant function should be chosen."),
  tags=BASE)

C("Donor site selection should consider ease of intraoperative access; {{c1::positional changes}} should be avoided if possible.",
  grabb=G("Selection of the donor site should consider ease of access during surgery; positional changes should be avoided if possible."),
  tags=BASE)

C("For most perforator evaluations, an {{c1::8- to 10-MHz}} Doppler probe should be used.",
  extra="Lower frequencies have too much soft-tissue penetration and may capture deeper, irrelevant vessels.",
  grabb=G("For most perforator evaluations, an 8- to 10-MHz probe should be used. Lower frequencies have too much soft-tissue penetration and may be capturing deeper vessels that are not relevant."),
  tags=BASE+(BR,))

C("Computed tomographic angiography is popular for evaluating {{c1::deep inferior epigastric}} perforators, lower extremity perforators, and lower extremity {{c2::runoff}}.",
  grabb=G(G_F11),
  janis=JA("CT angiography is the best method for donor sites of perforator flaps with variable anatomy, for example the anterolateral thigh and deep inferior epigastric perforator flaps.", 5),
  tags=BASE+(JA5,))

C("Magnetic resonance angiography for perforator mapping has the benefit of {{c1::no radiation exposure}} but is limited by {{c2::cost}}.",
  janis=JA("Magnetic resonance angiography: benefit of no radiation exposure but cost limiting.", 5),
  tags=BASE+(JA5,))

C("{{c1::Thermal smartphone imaging}} detects perforator hot spots and tissue perfusion through temperature variation, without contrast or radiation.",
  janis=JA("Thermal smartphone imaging: infrared radiation that detects perforator hot spots and tissue perfusion via temperature variations, with no intravenous contrast or radiation exposure.", 5),
  addl='Reference: Pereira N, Valenzuela D, Mangelsdorff G, Kufeke M, Roa R. Detection of perforators for free flap planning using smartphone thermal imaging. Plast Reconstr Surg. 2018;141(3):787-792.',
  tags=BASE+(JA5,))

C("Three-dimensional models built from computed tomography and magnetic resonance images can be {{c1::3D printed}} or viewed in {{c2::virtual reality}}.",
  extra="These models also allow customized patient-specific surgical guides and implants.",
  grabb=G(G_F11), tags=BASE)

C("With indocyanine green angiography, selectively {{c1::clamping}} vessels lets the surgeon see in real time the area perfused by a chosen vessel.",
  grabb=G(G_F12), tags=BASE)

# =====================================================================
# SECTION 8 - TROUBLESHOOTING (Grabb)
# =====================================================================
C("Venous outflow problems outnumber arterial inflow problems because veins are {{c1::lower pressure}} and more susceptible to {{c2::kinking or compression}}.",
  grabb=G("Venous outflow problems are more common than arterial inflow. Veins are lower pressure systems and more susceptible to kinking or compression."),
  janis=JA("Venous insufficiency is the most common cause of flap failure."),
  tags=BASE+(JA4, BR))

C("A venously congested skin flap appears {{c1::darker}} than normal and bleeds brisk {{c2::dark}} blood when the epidermis is scratched.",
  grabb=G("A venously congested skin flap will appear darker than normal and will bleed brisk dark blood upon scratching the epidermis."),
  tags=BASE)

C("For free flaps, {{c1::arterial}} problems are almost always a result of issues with the {{c2::new anastomosis}}.",
  grabb=G("For free flaps, arterial issues are almost always a result of issues with the new anastomosis and should prompt examination of said anastomosis."),
  addl="ASPS in-service: a pale deep inferior epigastric perforator flap without capillary refill implies arterial inflow failure; the best next step is return to the operating room. [Grabb Ch. 4 review question 3]",
  tags=BASE+(BR,))

C("Arterial system problems in a flap are typically recognized {{c1::quickly}}, because lack of inflow of oxygenated blood rapidly becomes evident.",
  grabb=G("Arterial system problems are typically recognized quickly, as lack of inflow of oxygenated blood rapidly becomes evident."),
  tags=BASE)

C("A venously congested flap allowed to bleed will survive until {{c1::inosculation}} and {{c1::neovascularization}} of the flap occur.",
  grabb=G("Alternatively, the flap can be simply allowed to bleed until inosculation and neovascularization of the flap occur."),
  tags=BASE)

C("On clinical flap examination, normal findings are body temperature, {{c1::pink}} color, {{c2::bright-red}} pinpoint bleeding, and a soft flap with appreciable turgor.",
  mich=MM("Clinical evaluation is the gold standard method of flap assessment: temperature should be body temperature; color should be pink; capillary refill should be approximately 2 seconds; upon introduction of a fine-gauge needle, bright-red bleeding should be present; firmness should be soft, with some appreciable turgor."),
  tags=BASE+(MI4, BR))

C("Normal flap capillary refill on clinical examination is approximately {{c1::2}} seconds.",
  extra="Arterial insufficiency: slow refill >2 seconds. Venous insufficiency: brisk refill <2 seconds.",
  mich=MM("Capillary refill: should be approximately 2 seconds. Signs of arterial insufficiency include slow capillary refill >2 seconds; venous insufficiency shows brisk capillary refill <2 seconds."),
  tags=BASE+(MI4,))

C("Michigan lists {{c1::increased}} temperature as a sign of venous insufficiency and {{c2::cool}} temperature as a sign of arterial insufficiency.",
  mich=MM("Signs of arterial insufficiency: cool temperature. Signs of venous insufficiency: increased temperature."),
  tags=BASE+(MI4,))

C("Risk factors for flap vascular compromise include tight {{c1::dressings}} or splints, tight {{c1::sutures}}, and {{c1::hematoma}}.",
  extra="Also: patient position or motion putting pressure on the flap; kinking of flap or pedicle; cool ambient room temperature; poor surgical technique.",
  mich=MM("Risk factors for flap vascular compromise: tight dressings and/or splints, tight sutures, patient position or motion that puts pressure on flap, hematoma, kinking of flap or pedicle, cool ambient room temperature, poor surgical technique, systemic patient factors."),
  tags=BASE+(MI4,))

C("Systemic patient factors risking flap compromise include {{c1::vasoconstrictive agents}}, {{c1::hypovolemia}}, {{c1::anemia}}, and inadequate blood pressure.",
  extra="Vasoconstrictive agents include vasopressors, nicotine, and caffeine.",
  mich=MM("Systemic patient factors: use of vasoconstrictive pharmaceutical agents (vasopressors, nicotine, caffeine), hypovolemia, anemia, inadequate blood pressure."),
  tags=BASE+(MI4,))

C("Acute exposure of human skin vasculature to {{c1::nicotine}} amplifies norepinephrine-induced vasoconstriction and impairs endothelium-dependent vasorelaxation.",
  janis=JA("Caution: acute exposure of human skin vasculature to nicotine is associated with amplification of norepinephrine-induced skin vasoconstriction and impaired endothelium-dependent skin vasorelaxation."),
  tags=BASE+(JA4,))

# =====================================================================
# SECTION 9 - JANIS PHYSIOLOGY AND PHARMACOLOGY (uncovered facts)
# =====================================================================
C("Increased blood viscosity, defined as a hematocrit greater than {{c1::45}}%, decreases cutaneous blood flow.",
  janis=JA("Increased blood viscosity (hematocrit >45%) decreases flow."), tags=BASE+(JA4,))

C("{{c1::Cholinergic}} fibers cause vasodilation in skin through release of {{c2::bradykinin}}.",
  janis=JA("Cholinergic fibers: bradykinin release leads to vasodilation."), tags=BASE+(JA4,))

C("Humoral mediators of cutaneous {{c1::vasoconstriction}} include epinephrine, norepinephrine, serotonin, thromboxane A2, and prostaglandin F2-alpha.",
  janis=JA("Mediators of vasoconstriction: epinephrine, norepinephrine, serotonin, thromboxane A2, prostaglandin F2 alpha."),
  tags=BASE+(JA4,))

C("Humoral mediators of cutaneous {{c1::vasodilation}} include bradykinin, histamine, and prostaglandin E1.",
  janis=JA("Mediators of vasodilation: bradykinin, histamine, prostaglandin-E1."), tags=BASE+(JA4,))

C("Local metabolic factors acting as cutaneous vasodilators are {{c1::hypercapnia}}, {{c1::hypoxia}}, {{c1::acidosis}}, and {{c1::hyperkalemia}}.",
  janis=JA("Metabolic factors act primarily as vasodilators: hypercapnia, hypoxia, acidosis, hyperkalemia."),
  tags=BASE+(JA4,))

C("The {{c1::sympathetic}} nervous system is the most important factor regulating blood flow to skin, whereas {{c2::metabolic autoregulation}} dominates in muscle.",
  extra="Muscle has a higher metabolic demand than skin.",
  janis=JA(TBL_SKIN_MUSCLE), tags=BASE+(JA4, BR))

C("Epinephrine causes {{c1::vasoconstriction}} in skin but {{c2::vasodilation}} in muscle.",
  janis=JA(TBL_SKIN_MUSCLE), tags=BASE+(JA4,))

C("Elevating a skin flap causes a change from {{c1::aerobic}} to {{c1::anaerobic}} metabolism with increased {{c2::lactate}} production.",
  extra="Also: increased superoxide radicals and changes in blood viscosity and clotting.",
  janis=JA("Elevating a skin flap disrupts the equilibrium of homeostasis through loss of sympathetic innervation, ischemia, change from aerobic to anaerobic metabolism, increased lactate production, increased levels of superoxide radicals, and changes in blood viscosity and clotting."),
  tags=BASE+(JA4,))

C("The {{c1::no-reflow}} phenomenon is irreversible endothelial cell swelling with thrombus formation and stagnant flow at about {{c2::8}} hours or more.",
  extra="No-reflow underlies the warm ischemia time contraindication to replantation.",
  addl="ASPS in-service study guide, flaps module.", tags=BASE+(BR,))

C("Ischemia-induced reperfusion injury is best defined as the release of {{c1::free radicals}} from the byproducts of metabolism without sufficient oxygen.",
  addl="ASPS in-service study guide, flaps module.", tags=BASE+(BR,))

C("{{c1::Dextran}} decreases platelet adhesiveness, inhibits platelet aggregation, increases bleeding time, and decreases blood {{c2::viscosity}}.",
  extra="Originally designed as a volume expander.",
  janis=JA("Dextran: originally designed as a volume expander; effects include decreased platelet adhesiveness and procoagulant activity, inhibition of platelet aggregation, increased bleeding time, and decreased blood viscosity."),
  tags=BASE+(JA4,))

C("Routine dextran use in free tissue transfer is {{c1::discouraged}} because of significant systemic morbidity.",
  extra="Morbidity includes anaphylaxis, pulmonary edema, cardiac complications, adult respiratory distress syndrome, and renal failure.",
  janis=JA("Dextran is associated with significant systemic morbidity, including anaphylaxis, pulmonary edema, cardiac complications, adult respiratory distress syndrome, and renal failure; routine use in free tissue transfer is discouraged."),
  tags=BASE+(JA4,))

C("Heparin acts with {{c1::antithrombin III}} to inhibit thrombosis by inactivating factor {{c2::X}}.",
  janis=JA("Heparin acts in conjunction with antithrombin III to inhibit thrombosis by inactivation of factor X."),
  tags=BASE+(JA4,))

C("Heparin is more effective at preventing {{c1::venous}} than {{c1::arterial}} thrombosis.",
  janis=JA("Heparin is more effective at preventing venous thrombosis than arterial thrombosis."),
  tags=BASE+(JA4,))

C("Thrombolytic agents stimulate conversion of {{c1::plasminogen}} to {{c1::plasmin}}, which cleaves {{c2::fibrin}} within a thrombus.",
  extra="First generation: streptokinase, urokinase.<br>Second generation: tissue plasminogen activator, acylated plasminogen-streptokinase activator complex.",
  janis=JA("Thrombolytic agents stimulate the conversion of plasminogen to plasmin, which acts to cleave fibrin within a thrombus."),
  tags=BASE+(JA4,))

C("Aspirin acetylates {{c1::cyclooxygenase}}, decreasing synthesis of the platelet vasoconstrictor {{c2::thromboxane A2}} and the vessel-wall vasodilator prostacyclin.",
  extra="At low doses the effect is selective, inhibiting only platelet cyclooxygenase and blocking thromboxane formation.",
  janis=JA("Aspirin acetylates the enzyme cyclooxygenase, thereby decreasing the synthesis of thromboxane A2, a potent vasoconstrictor in platelets, and prostacyclin, a potent vasodilator in vessel walls."),
  tags=BASE+(JA4,))

C("Janis states there is {{c1::no}} empirical evidence in the literature for using aspirin {{c2::postoperatively}} after free tissue transfer.",
  extra="Studies show increased early anastomotic patency but no difference from controls after 24 hours to 1 week.",
  janis=JA("There is no empirical evidence in the literature for using aspirin postoperatively."),
  tags=BASE+(JA4,))

C("{{c1::Topical nitroglycerin}} is a potent vasodilator with a greater effect on the {{c2::venous}} than the arterial circulation.",
  janis=JA("Topical nitroglycerin: potent vasodilator with a greater effect on venous circulation than arterial."),
  tags=BASE+(JA4,))

C("Topical {{c1::lidocaine}} and {{c1::pentobarbital}} effectively resolve mechanically induced {{c2::vasospasm}}.",
  janis=JA("Topical lidocaine and pentobarbital inhibit endothelium-dependent relaxation of the vascular smooth muscle and have demonstrated effective resolution of mechanically induced vasospasm."),
  tags=BASE+(JA4,))

C("Calcium-channel blockers increased flap survival in experimental models, but there is {{c1::no clinical evidence}} to support their use.",
  janis=JA("Calcium-channel blockers act on the vascular smooth muscles and increased flap survival in experimental models after topical and intravenous administration, but there is no clinical evidence to support use."),
  tags=BASE+(JA4,))

C("There is no evidence to support clinical use of {{c1::corticosteroids}} to enhance flap viability.",
  janis=JA("Steroids increased flap survival in some experimental models, but there is no evidence to support clinical use of corticosteroids to enhance flap viability."),
  tags=BASE+(JA4,))

C("Janis reports {{c1::Aeromonas hydrophila}} resistance to amoxicillin-clavulanate and to {{c2::all generations of cephalosporins}}.",
  extra="Fluoroquinolones are the preferred prophylaxis.<br>[JANIS: resistance to all cephalosporin generations reported]<br>[MICHIGAN: a quinolone or third-generation cephalosporin is acceptable]",
  janis=JA("Antibiotic prophylaxis recommended against Aeromonas hydrophila: fluoroquinolones. Resistance to amoxicillin/clavulanate and all generations of cephalosporins reported."),
  mich=MM("If congested, unwrap, release sutures and consider leech therapy; patient must be on a quinolone or third-generation cephalosporin against Aeromonas."),
  tags=BASE+(JA4, MI4, NR))

# ---- monitoring facts not already in the collection
C("The reported failure rate of free tissue transfer is less than {{c1::5}}%.",
  extra="The incidence of pedicle thrombosis is higher, because salvage after pedicle thrombosis ranges from 36 to 70%.",
  janis=JA("The failure rate of free tissue transfer is reported to be less than 5%. The salvage rate after pedicle thrombosis ranges from 36 to 70%."),
  tags=BASE+(JA4, BR))

C("{{c1::Fluorescein}} is reported to be more than {{c2::70}}% accurate as an indicator of the circulatory status of a flap.",
  janis=JA("Fluorescein is reported to be more than 70% accurate as an indicator of circulatory status of a flap."),
  tags=BASE+(JA4,))

C("Fluorescein is given as a bolus of {{c1::500 to 1,000 mg}} ({{c2::15 mg/kg}}) and read at {{c3::20 to 30}} minutes under a Wood lamp.",
  janis=JA("Fluorescein is usually given as a bolus injection of 500 to 1,000 mg (15 mg/kg). After waiting for 20 to 30 minutes, the extent of dye staining in tissues that are adequately perfused can be seen with a Wood's lamp."),
  tags=BASE+(JA4,))

C("Laser-assisted indocyanine green angiography has {{c1::90}}% sensitivity for predicting mastectomy flap necrosis.",
  janis=JA("Laser-assisted indocyanine green: 90% sensitivity for predicting mastectomy flap necrosis."),
  grabb=G(G_F12), tags=BASE+(JA4, BR))

C("Laser Doppler measures the {{c1::frequency shift of light}} and therefore has limited penetration of about {{c2::1.5 mm}}.",
  extra="Ultrasound Doppler uses reflected sound to pick up pulsatile vessels.",
  janis=JA("Laser Doppler measures the frequency shift of light and therefore has limited penetration (1.5 mm)."),
  tags=BASE+(JA4,))

C("Doppler probing reliability approaches {{c1::100}}% at {{c2::24 hours}} after flap transfer.",
  extra="Disadvantages: not quantitative, single-site information, sensitive to movement, limited accuracy below the necrosis threshold.",
  janis=JA("Advantages of Doppler probing: high reliability approaching 100% at 24 hours after flap transfer; continuous monitoring by a noninvasive technique."),
  tags=BASE+(JA4,))

C("For buried free tissue transfers, a differential thermometry temperature gradient exceeding {{c1::3}} degrees C is considered significant.",
  janis=JA("Differential thermometry is useful for monitoring vascular patency in buried free tissue transfers for which a temperature gradient exceeding 3 degrees C is considered significant."),
  tags=BASE+(JA4,))

C("{{c1::Transcutaneous oxygen tension}} is an accurate predictor of the effectiveness of {{c2::delay}} procedures.",
  janis=JA("Transcutaneous oxygen tension measures the partial pressure of oxygen and has been shown to be an accurate predictor of the effectiveness of delayed procedures."),
  tags=BASE+(JA4,))

C("{{c1::Photoplethysmography}} measures fluid volume by detecting variations in {{c2::infrared light absorption}} by the skin.",
  extra="Pulse oximetry has been inaccurate and disappointing for flap monitoring in clinical settings.",
  janis=JA("Photoplethysmography measures fluid volume by detecting variations in infrared light absorption by the skin. This method has been inaccurate and disappointing in clinical settings."),
  tags=BASE+(JA4,))

C("An {{c1::implantable}} Doppler is easy to interpret as an all-or-none phenomenon and is applicable to all flap types, especially {{c2::buried}} flaps.",
  extra="Drawbacks: probe or wire can dislodge; lower positive predictive value.",
  janis=JA("Implantable Doppler: easy to use and interpret (all-or-none phenomenon), informative during flap inset, applicable to all flap types especially buried; probe and/or wire can dislodge; lower positive predictive value."),
  tags=BASE+(JA4,))

C("To restore muscle function after transfer, the original {{c1::tension}} and {{c1::length-to-width ratio}} of the fibers must be recreated during inset.",
  janis=JA("To restore muscle function after transfer, the original tension and length/width ratio of the fibers need to be recreated during inset."),
  tags=BASE+(JA4,))

C("The muscles most often used for functional muscle transfer are the {{c1::gracilis}}, {{c1::latissimus dorsi}}, and {{c1::serratus}}.",
  janis=JA("The gracilis, latissimus dorsi, and serratus muscles are often used for functional muscle transfers."),
  mich=MM(TBL_FUNC), tags=BASE+(JA4, MI4))

C("The lateral arm flap carries the {{c1::posterior brachial cutaneous}} nerve for sensation.",
  mich=MM(TBL_SENS), tags=BASE+(MI4,))

C("The radial forearm flap carries the {{c1::medial}} and/or {{c1::lateral antebrachial cutaneous}} nerve for sensation.",
  mich=MM(TBL_SENS), tags=BASE+(MI4,))

C("The dorsalis pedis flap carries the {{c1::deep}} and/or {{c1::superficial peroneal}} nerve for sensation.",
  mich=MM(TBL_SENS), tags=BASE+(MI4,))

C("Serafin classified vascularized bone blood supply as {{c1::direct (endosteal)}} or {{c1::indirect (periosteal)}} circulation.",
  mich=MM("Vascularized bone flaps blood supply classification (Serafin): direct (endosteal) circulation; indirect (periosteal) circulation.<br>" + TBL_BONE),
  tags=BASE+(MI4,))

C("The great toe and second toe are both transferred on the {{c1::first dorsal metatarsal}} artery.",
  mich=MM(TBL_BONE), tags=BASE+(MI4,))

C("Vascularized bone flaps undergo {{c1::primary}} bony healing and withstand {{c2::radiation}} and implantation.",
  janis=JA("Advantages of vascularized bone flaps: can reconstruct large bony defects, undergo primary bony healing, withstand radiation and implantation, can be transferred as a composite with other tissue types.<br>" + TBL_BONE),
  tags=BASE+(JA4,))

# =====================================================================
# SECTION 10 - RECONSTRUCTIVE LADDER AND ELEVATOR
# =====================================================================
C("The {{c1::reconstructive ladder}} is a paradigm that organizes reconstructive solutions by {{c2::complexity}}, from simplest to most complex.",
  janis=JA(J_F18 + "<br>" + TBL_LADDER), mich=MM(M_F2 + "<br>" + TBL_LADDER_M),
  tags=BASE+(JA4, MI4))

C("Janis argues free tissue transfer is no longer a {{c1::last resort}}, and complex solutions often yield superior results to simpler options.",
  janis=JA("Free tissue transfer is no longer a last resort, and complex solutions often yield superior results to simpler options."),
  addl='Landmark: Janis JE, Kwon RK, Attinger CE. The new reconstructive ladder: modifications to the traditional model. Plast Reconstr Surg. 2011;127(Suppl 1):205S-212S. <a href="https://doi.org/10.1097/PRS.0b013e318201271c">doi</a> (PMID 21200292)',
  tags=BASE+(JA4, LM))

C("The {{c1::reconstructive elevator}} recognizes that the best solution is often not the simplest, requiring a {{c2::jump}} in the ladder.",
  extra="Michigan states this is how flap selection is typically done in reality.",
  mich=MM("Reconstructive elevator: often the best solution is not the simplest; the option chosen gives the patient the best aesthetic and functional result, often requiring a jump in the ladder."),
  tags=BASE+(MI4, BR))

C("Tissue expansion, prefabrication, and composite flaps let surgeons balance {{c1::donor site preservation}} against restoration of defect form and function.",
  janis=JA("Tissue expansion, prefabrication, and composite flaps enable surgeons to optimize the balance between donor site preservation and restoration of defect form and function."),
  tags=BASE+(JA4,))

C("Reconstructing wounds that are not life threatening is {{c1::secondary}} to treating any vital organ system dysfunction.",
  janis=JA("Reconstructing wounds that are not life threatening is secondary to treating any vital organ system dysfunction."),
  tags=BASE+(JA4,))


# =====================================================================
# SECTION 11 - PERFORATOR FLAP NOMENCLATURE AND ANATOMY (Janis ch5, Michigan ch5)
# =====================================================================
C("The perforator flap era began in {{c1::1989}}, when {{c2::Koshima and Soeda}} described an inferior epigastric artery skin flap without the rectus abdominis muscle.",
  extra="It was used for floor-of-mouth and groin defects.",
  mich=MM("Perforator flap era began in 1989 - Koshima and Soeda described an inferior epigastric artery skin flap without the rectus abdominis muscle for reconstruction of floor-of-mouth and groin defects.", 5),
  addl='Landmark: Koshima I, Soeda S. Inferior epigastric artery skin flaps without rectus abdominis muscle. Br J Plast Surg. 1989;42(6):645-648. <a href="https://doi.org/10.1016/0007-1226(89)90075-1">doi</a> (PMID 2605399)',
  tags=BASE+(MI5, LM, BR))

C("In Latin, {{c1::per}} means through and {{c1::forare}} means to pierce or bore - the root of the word perforator.",
  mich=MM("In Latin, per means through and forare means to pierce or bore.", 5), tags=BASE+(MI5,))

C("A perforator flap receives its blood supply from perforators originating from a named source vessel {{c1::below the deep fascia}}.",
  janis=JA(J_F51, 5),
  addl="A perforator flap is designed and elevated on a perforating vessel within a known vascular territory, with the perforator dissected down to a source pedicle of sufficient length and diameter. [Review of PRS Ch. 26]",
  tags=BASE+(JA5, RP))

C("Type {{c1::1}} musculocutaneous perforators pass almost directly from deep fascia to subdermal plexus {{c2::without branching}}.",
  mich=MM("Type 1 perforators pass almost directly from deep fascia to subdermal plexus without branching.", 5),
  tags=BASE+(MI5,))

C("Type {{c1::2}} musculocutaneous perforators branch in the {{c2::adipose tissue}} just before reaching the subdermal plexus.",
  extra="Examples: lateral circumflex femoral artery tensor fascia lata perforator; deep inferior epigastric artery perforator.",
  mich=MM("Type 2 perforators branch in the adipose tissue just before reaching the subdermal plexus, with branches then running parallel to the flap surface.", 5),
  tags=BASE+(MI5,))

C("Type {{c1::3}} musculocutaneous perforators follow the {{c2::deep fascia}} for an indeterminate distance before proceeding into subcutaneous tissue.",
  extra="Example: lateral circumflex femoral artery vastus lateralis (anterolateral thigh) perforator.",
  mich=MM("Type 3 perforators follow deep fascia for an indeterminate distance before eventually proceeding into subcutaneous tissues.", 5),
  tags=BASE+(MI5,))

C("A perforator flap need not be cutaneous; eliminating the cutaneous component creates an {{c1::adiposal}} or {{c1::adipofascial}} flap.",
  mich=MM("Not always a cutaneous flap - can eliminate the cutaneous component to create an adiposal or adipofascial flap.", 5),
  tags=BASE+(MI5,))

C("Some surgeons argue the {{c1::muscle}} perforator flap is the only true perforator flap, because it alone perforates defined tissue.",
  janis=JA("Some have argued that indirect perforators are the only true perforators because they actually perforate defined tissue, usually muscle.", 5),
  mich=MM("Some surgeons believe that the muscle perforator flap is the only true perforator flap because of the additional time and effort required to dissect the perforator out from between muscle fibers.", 5),
  tags=BASE+(JA5, MI5))

C("A deep inferior epigastric perforator flap can be converted to a muscle-sparing free {{c1::transverse rectus abdominis myocutaneous}} flap when necessary.",
  extra="The two share the same supplying vessels; the perforator flap simply dissects the intramuscular perforators free to preserve muscle function.",
  janis=JA("That is why a DIEP flap can be converted to a full, or muscle-sparing, free TRAM flap when necessary.", 5),
  tags=BASE+(JA5,))

C("The two most widely used perforator flap nomenclature systems are the {{c1::Gent consensus}} and the {{c1::Canadian}} systems.",
  extra="No universal nomenclature system exists; American, Korean, and other systems have also been proposed.",
  janis=JA("No universal nomenclature system exists. The Gent consensus and Canadian systems are most widely used.", 5),
  tags=BASE+(JA5,))

C("Under the {{c1::Gent}} consensus, a flap is named after the nutrient source vessel - for example the deep inferior epigastric perforator (DIEP) flap.",
  extra="When a source vessel supplies more than one flap, the name comes from the associated muscle or the anatomic region.",
  janis=JA("Gent consensus: flap named after the nutrient source vessel. When a source vessel can supply more than one flap, the name is based on either the associated muscle or the anatomic region.", 5),
  addl='Landmark: Blondeel PN, Van Landuyt KH, Monstrey SJ, et al. The "Gent" consensus on perforator flap terminology: preliminary definitions. Plast Reconstr Surg. 2003;112(5):1378-1383. <a href="https://doi.org/10.1097/01.PRS.0000081071.83805.B6">doi</a> (PMID 14504524)',
  tags=BASE+(JA5, LM))

C("The {{c1::Canadian}} system adds the word {{c2::artery}} to the source vessel name - for example the deep inferior epigastric artery perforator (DIEAP) flap.",
  janis=JA(J_F57, 5),
  mich=MM("Perforator flaps are described according to the main artery of origin. The suffix AP (artery perforator) signifies a true musculocutaneous perforator flap.", 5),
  tags=BASE+(JA5, MI5))

C("In the Canadian system, the suffix {{c1::-s}} is added when the flap is harvested on {{c2::septocutaneous}} vessels.",
  extra="Example: superficial femoral artery perforator, SFAP-s.",
  janis=JA(J_F57, 5), mich=MM('Suffix -s is added if the flap is harvested based on direct septal or fasciocutaneous vessels.', 5),
  tags=BASE+(JA5, MI5))

C("In the Canadian system, a {{c1::muscle abbreviation}} suffix distinguishes flaps from one source vessel - for example LCFAP-tfl for the tensor fascia lata.",
  janis=JA(J_F57, 5), tags=BASE+(JA5,))

C("For source arteries with numbered segmental origins, the Canadian system appends the {{c1::vessel number}} - for example PIAP-8.",
  extra="PIAP-8 is the eighth posterior intercostal artery perforator flap.",
  mich=MM("When flaps are based on source arteries that have numbered segmental origins, such as the posterior intercostal arteries, the corresponding vessel number is added after the flap abbreviation.", 5),
  tags=BASE+(MI5,))

C("Michigan lists the proposed advantages of perforator flaps as reduced donor site {{c1::morbidity}}, reduced postoperative {{c1::pain}}, and a {{c2::longer}} pedicle.",
  extra="Also: faster recovery and shorter hospital stay; easier to tailor or thin the flap.",
  mich=MM("Proposed advantages of perforator flaps: reduced donor site morbidity, reduced postoperative pain, faster recovery and shorter hospital stay, less difficult to tailor or thin the flap, longer pedicle than with the parent musculocutaneous flap.", 5),
  janis=JA(TBL_PERF_PROS), tags=BASE+(MI5, JA5, BR))

C("During perforator flap harvest, a subcutaneous or other large perforator {{c1::vein}} should be deliberately preserved for {{c2::supercharging}} venous outflow.",
  mich=MM("Should deliberately preserve a subcutaneous or other large perforator vein during the harvest for supercharging venous outflow in case there is venous congestion.", 5),
  janis=JA("Other large perforators or superficial veins (for example the superficial inferior epigastric vein in a DIEP flap) should be identified in case the need to supercharge outflow arises.", 5),
  tags=BASE+(MI5, JA5))

C("The recommended minimum external diameter for a perforator is {{c1::0.5 mm}}.",
  extra="A visible or palpable pulse is a strong indicator of a good perforator.",
  janis=JA("Quality - size: minimum external diameter of 0.5 mm is recommended. Pulse: a visible or palpable pulse is a strong indicator of a good perforator.", 5),
  tags=BASE+(JA5, BR))

C("For a deep inferior epigastric perforator flap, using fewer than {{c1::five}} perforators is linked to increased risk of {{c2::fat necrosis}}.",
  extra="Some argue perforator quality, not quantity, determines flap viability.",
  janis=JA("For DIEP flap, using fewer than five perforators is linked to increased risk of fat necrosis. Some argue that perforator quality, not quantity, determines flap viability.", 5),
  addl='Landmark: Baumann DP, Lin HY, Chevray PM. Perforator number predicts fat necrosis in a prospective analysis of breast reconstruction with free TRAM, DIEP, and SIEA flaps. Plast Reconstr Surg. 2010;125(5):1335-1341. <a href="https://doi.org/10.1097/PRS.0b013e3181d4fb4a">doi</a> (PMID 20440154)',
  tags=BASE+(JA5, LM, BR))

C("During perforator dissection, vessel spasm may be relieved with antispasmodics such as {{c1::lidocaine}} or {{c1::papaverine}}, or by {{c2::adventitial stripping}}.",
  janis=JA("Vessel spasms may be alleviated with antispasmodics (such as lidocaine or papaverine) or adventitial stripping.", 5),
  tags=BASE+(JA5,))

C("Perforators should be dissected close to the vessel in a {{c1::loose areolar}} plane, limiting twisting, stretching, and grasping.",
  janis=JA("General principles: obtain wide surgical exposure; maintain a bloodless operative field; be aware of scarring; limit vessel manipulation such as twisting, stretching, and grasping; dissect close to perforators in loose areolar plane.", 5),
  tags=BASE+(JA5,))

C("In theory, a perforator flap should survive the distance from one perforator to the {{c1::next adjacent}} perforator.",
  janis=JA("In theory, distance from one perforator to the next adjacent should survive.", 5),
  tags=BASE+(JA5,))

C("Perforator flap {{c1::inflow}} problems include inadequate perforator quality or quantity, vessel spasm, and twisting or compression of the perforator.",
  extra="Conversion to a full muscle flap may salvage the flap if the problem is noticed early in dissection.",
  janis=JA("Inflow problems: inadequate quality or quantity of perforators, vessel spasm, twisting, tension, pressure, or compression of perforators or source vessel, injury at dissection. Conversion to full muscle flap may salvage flap if problem noted early in dissection.", 5),
  tags=BASE+(JA5,))

C("Perforator flap {{c1::outflow}} problems include inadequate connections between the {{c2::superficial}} and {{c2::deep}} venous systems.",
  janis=JA("Outflow problems: twisting, tension, pressure, or compression of veins; inadequate connections between the superficial and deep venous systems; anomalous course of perforator veins; venae comitantes of smaller caliber.", 5),
  tags=BASE+(JA5,))

C("A {{c1::free-style}} local perforator flap is dissected only to the level of the {{c2::deep fascia}}, not to the source vessel.",
  janis=JA("Locoregional free-style flaps are typically dissected only down to the level of the deep fascia, and not to the source vessel.", 5),
  tags=BASE+(JA5,))

C("The workhorse perforator flaps remain the {{c1::deep inferior epigastric perforator (DIEP)}} and {{c1::anterolateral thigh (ALT)}} flaps.",
  janis=JA("Of the popular donor sites, the DIEP and anterolateral thigh flaps are still the workhorses of perforator flaps.", 5),
  tags=BASE+(JA5,))

C("The anterolateral thigh perforator flap can be raised up to {{c1::25 x 35}} cm.",
  extra="It can also be small, sensate, flow-through, or chimeric.",
  janis=JA("Advantages: small, large (up to 25 x 35 cm), sensate, flow-through, or chimeric flaps possible.", 5),
  tags=BASE+(JA5,))

C("For additional bulk, the {{c1::vastus lateralis}} can be included with an anterolateral thigh flap; for less bulk it can be converted to a {{c2::superthin}} flap.",
  janis=JA("For additional bulk when needed, the vastus lateralis can be included. When less bulk is needed, it can be converted to a superthin perforator flap by flap thinning techniques.", 5),
  tags=BASE+(JA5,))

C("The anterolateral thigh flap can be used as a {{c1::reverse}} flap for the lower thigh and knee.",
  janis=JA("Common uses, locoregional (pedicled) reconstruction: ipsilateral and contralateral groin, posterior trunk, ischium, lower abdomen, scrotum, perineum, pelvic exenteration, lower thigh and knee (reverse flap).", 5),
  tags=BASE+(JA5,))

C("The deep inferior epigastric artery perforator flap pedicle is {{c1::7.5 to 20.5}} cm long with a diameter of {{c2::3.3 plus or minus 0.4}} mm.",
  mich=MM("Pedicle length 7.5 to 20.5 cm, diameter 3.3 +/- 0.4 mm.", 5), tags=BASE+(MI5,))

C("The {{c1::lateral}} branch of the deep inferior epigastric artery is usually dominant, with a {{c2::shorter}} intramuscular course and more perforators.",
  mich=MM("Lateral branch gives rise to lateral row of perforators: usually dominant over medial branch, has shorter intramuscular course, gives off more perforators.", 5),
  tags=BASE+(MI5, BR))

C("Usually {{c1::5 plus or minus 2}} perforators are concentrated in the {{c2::periumbilical}} region, which is necessary if zone IV is used.",
  mich=MM("Usually 5 +/- 2 perforators can be found concentrated in periumbilical region, which is necessary if zone IV is used.", 5),
  tags=BASE+(MI5,))

C("The {{c1::superficial}} inferior epigastric venous system is responsible for most of the deep inferior epigastric perforator flap's venous drainage.",
  extra="The superficial inferior epigastric vein is larger than the deep inferior epigastric vein.",
  mich=MM("Superficial inferior epigastric venous system: responsible for most of the flap's venous drainage. The SIEV is larger than the DIEV.", 5),
  tags=BASE+(MI5, BR))

C("If the superficial inferior epigastric artery is of sufficient caliber, only zones {{c1::I}} and {{c1::II}} are reliably perfused.",
  extra="The SIEA flap has decreased donor site morbidity because the rectus sheath is not entered.",
  mich=MM("If SIEA is of sufficient caliber, dissection is carried down to origin at common femoral artery to harvest the SIEA flap: decreased donor site morbidity; only zones I and II are reliably perfused.", 5),
  tags=BASE+(MI5, BR))

C("In deep inferior epigastric perforator flap harvest, care is taken to preserve the segmental {{c1::intercostal nerves}}, which run medially and superficially to the pedicle.",
  mich=MM("Take care to preserve segmental intercostal nerves, which run medially and superficially to the pedicle.", 5),
  tags=BASE+(MI5,))

C("The internal mammary vessels are exposed through the {{c1::third}} interspace or by partial resection of the third {{c2::intercostal cartilage}}.",
  extra="Start lateral to avoid coming down onto the internal mammary artery; remove cartilage to the sternocostal articulation.",
  mich=MM("Can harvest internal mammary artery and vein through the third interspace or by partial resection of the third intercostal cartilage. Start lateral to avoid coming down into the IMA. Remove cartilage to the sternocostal articulation.", 5),
  tags=BASE+(MI5, BR))

C("In medial perforator-based deep inferior epigastric perforator flaps, zones are perfused in the order {{c1::I, II, III, IV}}.",
  extra="In lateral perforator-based flaps the order is I, III, II, IV.",
  addl="[ASPS in-service 2019 rationale] References: Holm C, et al. Perfusion zones of the DIEP flap revisited. Plast Reconstr Surg. 2006;117:37-43. Wong C, Saint-Cyr M, et al. Perforasomes of the DIEP flap. ",
  tags=BASE+(BR,))

# =====================================================================
# SECTION 12 - GRABB CHAPTER REVIEW QUESTIONS (board recall)
# =====================================================================
C("For a mandibular segmental defect from angle to contralateral parasymphysis with intraoral mucosal loss, the best option is a free {{c1::fibula osteocutaneous}} flap.",
  extra="A nonvascularized rib graft is inadequate for a bony defect of this size and provides no skin; a free iliac crest bone flap gives bone without skin; a free anterolateral thigh flap gives skin without bone.",
  grabb=G("Answer: a. The best option is a flap that contains both bone and skin. Free fibula osteocutaneous flap would provide both skin and good vascularized bone for reconstruction."),
  tags=BASE+(BR,))

C("A pale flap with {{c1::no capillary refill}} implies an {{c2::arterial}} inflow problem and warrants urgent return to the operating room.",
  extra="Leech therapy and suture release address venous congestion, not arterial problems.",
  grabb=G("Answer: c. A pale flap without capillary refill implies that there is an issue with the arterial inflow of the flap. The first item in the differential for arterial issues should be a problem with the new anastomosis and should prompt urgent return to the operating room."),
  tags=BASE+(BR,))

C("The myocutaneous principle holds that skin, fat, fascia, and muscle can be transferred on the {{c1::axial blood supply to that muscle alone}}.",
  extra="Defined and given clinical application by the Emory group in the early to mid 1970s - the myocutaneous revolution.",
  addl="ASPS in-service study guide, flaps module.", tags=BASE+(BR,))

C("Zone I of a pedicled transverse rectus abdominis myocutaneous flap is arguably random because superior-based perfusion crosses a set of {{c1::choke vessels}}.",
  extra="The counterargument is whether one set of choke vessels constitutes a random extension.",
  addl="ASPS in-service study guide, flaps module.", tags=BASE+(BR,))

C("The random portion of a groin flap lies beyond the watershed of the {{c1::superficial circumflex iliac}} artery, usually lateral to the {{c2::anterior superior iliac spine}}.",
  addl="ASPS in-service study guide, flaps module.", tags=BASE+(BR,))

C("Perforator flaps should be oriented with the long axis in the direction of the {{c1::linking vessels}}.",
  extra="Longitudinal on the extremities (lateral arm, anterolateral thigh) and perpendicular to the midline on the trunk (internal mammary artery perforator flap).",
  addl="ASPS in-service study guide, flaps module (perforasome theory principles).", tags=BASE+(BR,))

C("{{c1::Direct}} linking vessels communicate from one perforator to the next and lie in the {{c2::subcutaneous fat}} superficial to the fascia.",
  extra="Indirect linking vessels communicate by recurrent flow through the subdermal plexus.",
  addl="ASPS in-service study guide, flaps module (perforasome theory principles).", tags=BASE+(BR,))

C("Recruitment of an adjacent perforasome is explained by {{c1::hyperperfusion}}, which raises pressure and flow through the perforator into linking vessels.",
  extra="Hyperperfusion occurs when all other vessels except the direct perforating vessel are ligated.",
  addl="ASPS in-service study guide, flaps module.", tags=BASE+(BR,))

C("The principle governing safe flap dimensions is not a length-to-width ratio but the {{c1::vascular anatomy}} incorporated in the base.",
  extra="On the abdomen, if one or more perforators are in the flap base and the midline is not crossed, length can substantially exceed 2:1.",
  addl="ASPS in-service study guide, flaps module.", tags=BASE+(BR,))

C("Because flow varies with the {{c1::fourth}} power of radius, four perforators of half caliber deliver only about {{c2::1/16}} the inflow of two full-caliber perforators.",
  addl="ASPS in-service study guide, flaps module.", tags=BASE+(BR,))

C("A flap raised at a right angle to the long axis of a defect must be {{c1::longer}}, because length is consumed by rotation through a greater arc.",
  addl="ASPS in-service study guide, flaps module, flap design section.", tags=BASE+(BR,))

C("A Limberg flap commits by design to a single incision closed {{c1::perpendicular}} to the relaxed skin tension lines.",
  extra="A bilobed flap commits to three incisions closed at 45 degrees to the relaxed skin tension lines.",
  addl="ASPS in-service study guide, flaps module, flap design section.", tags=BASE+(BR,))

C("The ASPS 2024 in-service table gives a 90-degree Z-plasty a gain in length of {{c1::125}}%.",
  extra="[CONFLICT: ASPS 2024 in-service table states 125% for a 90-degree Z-plasty, while Janis Table 4.1 and Michigan Table 4-1 both state 120%. Verify against the current source before relying on either value.]",
  janis=JA(TBL_Z), mich=MM(TBL_ZM),
  addl="[ASPS in-service 2024 rationale, question 34]", tags=BASE+(BR, NR, JA4, MI4))

C("A 45-degree Z-plasty lengthens the total scar by {{c1::50}}%; each Z-plasty covering 5 cm of scar therefore adds {{c2::2.5}} cm.",
  addl="[ASPS in-service 2021 rationale]", janis=JA(TBL_Z), tags=BASE+(BR, JA4))

C("The Z-plasty was the first flap introduced using a {{c1::mathematical}} approach to correct a skin defect or scar.",
  addl="[ASPS in-service 2021 rationale]", tags=BASE+(BR,))

C("Random pattern flaps are generally classified by the primary {{c1::motion}} of the flap and lack a defined {{c2::named arterial}} vascular supply.",
  addl="[ASPS in-service 2021 rationale]", tags=BASE+(BR,))





# =====================================================================
# WRITER
# =====================================================================
HEADER = ("#separator:tab\n#html:true\n#guid column:1\n#notetype column:2\n"
          "#deck column:3\n#tags column:15\n")

def mkguid(used):
    while True:
        g = base64.b64encode(secrets.token_bytes(8)).decode('ascii')[:10]
        if g not in used:
            used.add(g); return g

def clean(s):
    return (s or "").replace("\t", " ").replace("\r", "").replace("\n", "")

def main(out_path, existing_guids=frozenset()):
    used = set(existing_guids)
    rows = []
    for c in CARDS:
        g = mkguid(used)
        tags = " ".join(dict.fromkeys(c["tags"]))
        row = [g, "!Plastic Surgery", "!Plastic Surgery",
               clean(c["text"]), clean(c["extra"]), "", "",
               clean(c["mich"]), clean(c["grabb"]), clean(c["janis"]),
               clean(c["netter"]), clean(c["addl"]), "", "", tags]
        assert len(row) == 15
        rows.append("\t".join(row))
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(HEADER)
        fh.write("\n".join(rows) + "\n")
    return len(rows)

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "ch004_new.txt"
    n = main(out)
    print("cards written:", n)
