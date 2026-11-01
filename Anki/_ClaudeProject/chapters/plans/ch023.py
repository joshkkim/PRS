import sys, os, re; sys.path.insert(0, os.path.expanduser("~/mnt/Anki/_ClaudeProject/scripts")); import upd, figrun
# Grabb 23 - Cleft Lip and Palate: Embryology and Genetics. Update run 2026-11-01 (v16).
# Scope (Kim, 2026-11-01): Grabb 23, Janis 24, Neligan V3-18, plus the embryology and genetics parts of the ch 22 books
# (Michigan 25, 26, Janis 29, 30, Review of PRS 7, PRS Essentials 10), cross-tagged; their figures are already closed by ch 22.
SOURCES = ["Grabb ch23 (full, incl. chapter questions)", "Janis ch24 Head and Neck Embryology (full)", "Neligan V3 ch18 Embryology of the craniofacial complex (full)",
           "Michigan ch25 and ch26 (overview, epidemiology, genetics, embryology, Robin sections)", "Janis ch29 and ch30 (epidemiology, embryology, genetics, syndromes)",
           "Review of PRS ch7 (embryology, epidemiology, syndromes)", "PRS Essentials ch10 (anatomy, demographics, genetics)",
           "ISE decks: Cleft lip and palate, Craniofacial, Head and neck anatomy, Head and neck congenital (embryology and genetics items)", "Hoppe in-service review (cleft lip/palate lines)"]
G = " [Grabb Ch. 23]"; G22 = " [Grabb Ch. 22]"; J = " [Janis Ch. 24]"; J29 = " [Janis Ch. 29]"; J30 = " [Janis Ch. 30]"; N = " [Neligan V3 Ch. 18]"
M25 = " [Michigan Ch. 25]"; M26 = " [Michigan Ch. 26]"; R = " [Review of PRS Ch. 7]"; P = " [PRS Essentials Ch. 10]"; I = " [ASPS in-service rationale]"; H = " [Hoppe in-service review]"
GT22 = "!!PSU::Resources::Grabbs.Smith::Part.III::(022)_Cleft_Lip_and_Palate_Treatment"
GT23 = "!!PSU::Resources::Grabbs.Smith::Part.III::(023)_Cleft_Embryology_and_Genetics"
J24T = upd.tag("janis", 24); J29T = upd.tag("janis", 29); J30T = upd.tag("janis", 30); M25T = upd.tag("michigan", 25); M26T = upd.tag("michigan", 26)
RT = "!!PSU::Resources::Review.of.PRS::(007)_Clefts_and_Orthognathic_Surgery"; PT = "!!PSU::Resources::PRS.Essentials::(010)_Cleft_Lip_Palate"
NT18 = "!!PSU::Resources::Neligan::Volume.III::(018)_Craniofacial_Embryology"; NT20 = "!!PSU::Resources::Neligan::Volume.III::(020)_Bilateral_Cleft_Lip"
NT28 = "!!PSU::Resources::Neligan::Volume.III::(028)_Robin_Sequence"
BRC = "!!PSU::Board.Recall::Cleft"; BRE = "!!PSU::Board.Recall::Embryology"; GEN = "!!PSU::Generated.Figure::Cleft"; NR = "!!PSU::Needs.Review::Cleft"
XT = dict(j=J24T, m=M25T)
XJ30 = {"j": J30T}; XJ29 = {"j": J29T}; XM26 = {"m": M26T}
def j(*parts): return "<br>".join(p for p in parts if p)
def _f(cap, file, w=450): return f'{cap}<br><img src="{file}" style="width: {w}px;">'

# ---------- tables and figures already in the collection (copied verbatim from the notes that carry them)
_con = upd.ro()
def _field(guid, ix): return _con.execute("select flds from notes where guid=?", (guid,)).fetchone()[0].split("\x1f")[ix]
def _cut(s, start, end): i = s.index(start); k = s.index(end, i) + len(end); return s[i:k]
T231 = _cut(_field("JTcmN5kLyQ", 5), "<b>Table 23.1.", "</table>") + "<br>Modified from original table on: https://epomedicine.com/medical-students/embryology-branchial-apparatus-made-easy."
T232 = _cut(_field("olY/ABBYp8", 5), "<b>Table 23.2.", "</table>")
T291 = _cut(_field("K@M`>d,PQ(", 6), "<b>Table 29.1.", "</table>")
_con.close()
GF = {1: _f("Figure 23.1. Neural crest cell development during gastrulation and neurulation.", "GrabbSmith9_ch023_fig23.1.png", 600),
      2: _f("Figure 23.2. Development of the vertebrate face is facilitated by the fusion of the facial prominences: Frontonasal prominence (FNP), bilateral maxillary prominences (MXP), and bilateral mandibular prominences (MNP). The FNP contributes to the forehead, middle of the nose, philtrum, and primary palate as well as the lateral nasal prominences (LNP), which form the nasal alae. The MXP contribute to the sides of the face, the lip, and the secondary palate. The MNP give rise to the lower jaw.", "GrabbSmith9_ch023_fig23.2.png", 400),
      3: _f("Figure 23.3. A. Development of the human face at 6, 8, and 10 weeks: Frontonasal prominence including the medial nasal prominence (MNP) and lateral nasal prominence (LNP) (green), maxillary prominence (blue), and mandibular prominence (yellow).", "GrabbSmith9_ch023_fig23.3.png", 450),
      4: _f("Figure 23.4. Fate of pharyngeal arch cartilage.", "GrabbSmith9_ch023_fig23.4.png", 350),
      5: _f("Figure 23.5. Formation of the primary and secondary palate in a human embryo at 6, 8, and 10 weeks: The primary palate forms from the intermaxillary segment, while the secondary palate develops as palatal shelves from the maxillary prominence that elevate and fuse at the midline, facilitated by the downward displacement of the tongue, thus separating the oral and nasal cavities.", "GrabbSmith9_ch023_fig23.5.png", 400),
      6: _f("Figure 23.6. Clinical classification of cleft lip and Veau classification of cleft palate. Veau I cleft of the soft palate. Veau II cleft of soft and hard palates. Veau III unilateral cleft palate. Veau IV bilateral cleft palate.", "GrabbSmith9_ch023_fig23.6.png", 500)}
J291 = _f("Figure 29.1. A, 5-week embryo. B, 6-week embryo. The frontonasal and medial nasal prominences fuse to form the intermaxillary segment. Failure of these structures to fuse results in cleft lip deformity.", "Janis_ch029_fig29.1.png", 500)
RF71 = _f("Review of PRS Figure 7.1. Prominences of vertebrate face. Frontonasal prominence (FNP), which contributes to forehead, middle of the nose, philtrum, and primary palate; maxillary prominence (MXP), which contributes to sides of the face, lip, and secondary palate; lateral nasal prominence (LNP), which forms sides of the nose; and mandibular prominence (MNP), which produces the lower jaw.", "ReviewPRS_ch007_fig7.1.png", 400)
NF2015 = _f("Neligan V3 Figure 20.15. (A) Female infant with bilateral complete cleft lip/alveolus (van der Woude syndrome). (B) Intact secondary palate. (C) Markings for synchronous repair at age 6 months. (D) Following premaxillary set-back, alveolar gingivoperiosteoplasties and nasolabial repair. Lower labial sinuses excised in second stage.", "Neligan_V3_chV3-20_fig20.15.png", 500)
ROBIN = _f("Diagram (generated from Grabb Ch. 23). Robin sequence: micrognathia, glossoptosis, and airway obstruction.", "Gen_ch022_robin_sequence.png", 400)
MF251 = _f("Figure 25-1. The spectrum of cleft lip—A: microform unilateral cleft lip; B: incomplete unilateral cleft lip; C: complete unilateral cleft lip; D: incomplete bilateral cleft lip; and E: complete bilateral cleft lip with “flyaway” premaxilla; F: right complete cleft and left incomplete cleft lip.", "Michigan_ch025_fig25.1.png", 500)
NET52 = _f("Netter Plate 52. Paranasal Sinuses: Changes with Age.", "Netter_plate52.png", 500)

# ---------- new figures and tables of this run (cropped 2026-11-01, checked on contact sheets work/sh23a-d.jpg)
JF = {"24.1": _f("Figure 24.1. A, Lateral view of pharyngeal arches. B, Cartilaginous and bony structures.", "Janis_ch024_fig24.1.png", 500),
      "24.2": _f("Figure 24.2. Migratory pattern of ectomesenchyme to form the facial processes.", "Janis_ch024_fig24.2.png", 250),
      "24.3": _f("Figure 24.3. Embryonic development of the human face. A, Week 5. B, Week 6. C, Week 7.", "Janis_ch024_fig24.3.png", 450)}
NCAP = {"18.1": "(A,B) Expression pattern of Sonic hedgehog (SHH, yellow), WNT (red) and BMP (green) signaling during the process of neurulation. (C) SHH expression (yellow) in the medial neural plate with Pax6 expression (orange) in the dumbbell-shaped area. (D) Subdivision of Pax6 expression into two bilateral domains through expression of SHH. (E) Wild-type chick embryo. (F) Chick embryo exhibiting cyclopia. (G) Wild-type mouse embryo at embryonic day 15.5. (H) Mouse embryo exhibiting cyclopia with proboscis as a result of loss of SHH in the neural plate which has led to persistence of a single Pax6 anterior midline.",
        "18.2": "Neural crest migration in mouse embryo. (A) Specification of neural crest cells at embryonic day 7. (B) Neural crest cells begin to migrate at embryonic day 8. (C) Coronal section and (D) wholemount sample showing the migrated neural crest cells at embryonic day 9. Mes, mesencephalon; f, frontal prominence; 1, first pharyngeal arch; 2, second pharyngeal arch.",
        "18.3": "Differentiation of the cranial neural crest.",
        "18.4": "(A) Migration pattern of neural crest from rhombomeres to corresponding branchial arches. (B) Scanning electron image of pharyngeal arches. (C) The outgrowth of the pharyngeal clefts and pouches (Roman numerals). The arches (1, 2, 3, 4) are composed of a core of neural crest (purple) and mesoderm (orange) surrounded by both surface ectoderm (blue) and pharyngeal endoderm (green).",
        "18.5": "Prominences of the vertebrate face. Frontonasal prominence (yellow) contributes to the forehead, middle of the nose, philtrum, and primary palate; maxillary prominence (blue) contributes to the sides of the face and lip and the secondary palate; lateral nasal prominence (green) forms the sides of the nose; and the mandibular prominence (red) produces the lower jaw.",
        "18.6": "Facial clefts associated with interrupted fusion between facial prominences. (A,A′) Cleft lip. (B,B′) Oblique facial cleft. (C,C′) Alar cleft. (D,D′) Transverse facial cleft.",
        "18.7": "Schematic diagram and coronal sections through a developing murine face demonstrating development of secondary palate. PS, palatal shelf (blue); T, tongue (red).",
        "18.8": "Cranial sutures.", "18.9": "Proliferation–differentiation balance at suture sites."}
NW = {"18.1": 500, "18.2": 400, "18.3": 500, "18.4": 500, "18.5": 450, "18.6": 450, "18.7": 400, "18.8": 450, "18.9": 450}
def NF(n): return _f(f"Neligan V3 Figure {n}. {NCAP[n]}", f"Neligan_V3_chV3-18_fig{n}.png", NW[n])
JT241 = ('<b>Table 24.1. Pharyngeal Arch Derivatives.</b><br><table border="1" cellpadding="3" style="border-collapse:collapse;">'
         '<tr><th>Arch</th><th>Nerve</th><th>Artery</th><th>Bone</th><th>Muscle</th></tr>'
         '<tr><td>I</td><td>CN V</td><td>Maxillary</td><td>Greater wing of sphenoid, incus, malleus, maxilla, zygomatic, temporal (squamous), mandible</td><td>Muscles of mastication, anterior digastric, mylohyoid, tensor tympani, tensor veli palatini</td></tr>'
         '<tr><td>II</td><td>CN VII</td><td>Stapedial (corticotympanic)</td><td>Stapes, styloid process, stylohyoid ligament, lesser horn and upper body of hyoid</td><td>Muscles of facial expression, posterior digastric, stylohyoid, stapedius</td></tr>'
         '<tr><td>III</td><td>CN IX</td><td>Common carotid, proximal internal carotid</td><td>Greater horns and lower body of hyoid</td><td>Stylopharyngeus</td></tr>'
         '<tr><td>IV/VI</td><td>CN X</td><td>Aortic arch, right subclavian, origin of pulmonary arteries, ductus arteriosus</td><td>Laryngeal cartilages</td><td>Pharyngeal constrictors, levator veli palatini, palatoglossus, striated upper esophageal muscles, laryngeal muscles</td></tr></table>')
NT181 = ('<b>Neligan V3 Table 18.1. Derivatives of the pharyngeal arches.</b><br><table border="1" cellpadding="3" style="border-collapse:collapse;">'
         '<tr><th>Arch</th><th>Skeletal element</th><th>Musculature</th><th>Nerve</th><th>Artery</th></tr>'
         '<tr><td>1st (mandibular and maxillary)</td><td>Incus, malleus, zygomatic, squamous. Part of the temporal, mandible and maxilla</td><td>Muscles of mastication</td><td>Trigeminal</td><td>Maxillary artery</td></tr>'
         '<tr><td>2nd (hyoid)</td><td>Stapes, styloid process of temporal bone, stylohyoid ligament. Lesser horn and body of hyoid bone</td><td>Muscles of facial expression</td><td>Facial</td><td>Stapedial artery</td></tr>'
         '<tr><td>3rd</td><td>Greater horns and lower body of hyoid</td><td>Muscles of the stylopharyngeus (throat)</td><td>Glossopharyngeal</td><td>Common carotid/internal carotid</td></tr>'
         '<tr><td>4th and 6th</td><td>Cartilages of the larynx</td><td>Muscles of pharynx constriction, muscles of phonation, palatoglossus (tongue), muscles of upper esophagus</td><td>Vagus</td><td>Arch of aorta, right subclavian artery, original sprouts of pulmonary artery, ductus arteriosus, roots of pulmonary arteries</td></tr></table>'
         '<br>Modified from Moody SA, ed. Principles of Developmental Genetics. Burlington, MA: Academic Press; 2007, Ch. 30, Table 1.')

# ---------- source sentences used on several cards
S_NC_G = "The molecular interactions between neuroectoderm and epidermal domains along an interface at the crest of the neural fold form the NCC population (Figure 23.1)." + G
S_ARCH_G = "Derivatives of the mesoderm are endothelial cells of the arch arteries and musculature, while the NCCs give rise to skeletal and connective tissues." + G
S_NERVE_I = "The first branchial arch is associated with the trigeminal nerve (V), second branchial arch with the facial nerve (VII), third branchial arch with the glossopharyngeal (IX), fourth branchial arch with the superior laryngeal (X), and sixth branchial arch with the recurrent laryngeal (X)." + I
S_ARCH_J = "Pharyngeal arches form from migrating neural crest cells and surrounding pharyngeal endoderm and mesoderm (Fig. 24.1)." + J
S_MUSC_I = ("The first pharyngeal arch gives rise to the muscles of mastication, anterior belly of the digastric, mylohyoid, tensor tympani, and tensor veli palatini muscles as well as the trigeminal nerve (V). "
            "The third pharyngeal arch gives rise to the stylopharyngeus muscle as well as the glossopharyngeal nerve (IX). The fourth pharyngeal arch gives rise to the cricothyroid muscle and all intrinsic muscles of the soft palate except the tensor veli palatini, as well as the superior laryngeal nerve (X). "
            "The sixth pharyngeal arch gives rise to the intrinsic muscles of the larynx except the cricothyroid muscle as well as the recurrent laryngeal nerve (X)." + I)
S_BONE_I = ("The styloid process is derived from the second branchial arch, along with the stapedial and hyoid arteries, the facial (VII) nerve, the muscles of facial expression, the stapes, the lesser horn of the hyoid bone, and the crypts of the palatine tonsils. "
            "The maxillary artery is derived from the first branchial arch, along with the trigeminal (V) nerve, the muscles of mastication, anterior belly of the digastric muscle, tensor tympani, tensor veli palatini, mylohyoid, mandible, incus and malleus, maxilla, vomer, zygoma, and temporal bone." + I)
S_POUCH_N = ("Pharyngeal cleft 1 gives rise to the auditory tube and middle ear, and part of the tympanic membrane. Pharyngeal cleft 2 contributes to part of the middle ear and the palatine tonsil, and pharyngeal cleft 3 gives rise to the inferior parathyroid glands and cells in the thymus. "
             "The fourth pharyngeal cleft contributes to the superior parathyroid glands and to the thymus." + N)
S_POUCH_J = "Pouch I: Internal auditory canal. Pouch II: Palatine tonsil. Pouch III: Inferior parathyroid and thymus. Pouch IV: Superior parathyroid (pouch IV migrates above pouch III)." + J
S_POUCH_I = ("The first pharyngeal pouch develops into the auditory tube and middle ear cavity. The second pouch becomes the palatine tonsils' crypts, while the third pouch forms parathyroid glands and thymus. "
             "The fourth pouch differentiates into parathyroid glands and parafollicular cells of the thyroid gland." + I)
S_GROOVE2_J = ("These anomalies are often detected in the second decade of life and are palpable at the anterior border of the sternocleidomastoid (SCM). Anomalies from groove II (between arches II and III) are the most common, running under the middle/lower SCM, "
               "over the glossopharyngeal nerve (arch III), and toward the tonsillar fossa between the external and internal carotid arteries." + J)
S_FACE_J = "The face develops from five prominences: Frontonasal (one), maxillary (two), and mandibular (two)." + J
S_MAX_J = "Maxillary prominences: These migrate medially to form the secondary palate, lateral maxilla, and lateral lip. The junction with the lateral nasal prominences forms the nasolacrimal groove and nasolacrimal duct system. Failure of fusion produces an oblique facial cleft (Tessier number 3)." + J
S_MAXNEL = "Exuberant neural crest proliferation ultimately results in the maxillary prominences contributing to the upper cheek, the lateral upper lip, maxilla, and posterior part of the roof of the mouth, e.g., the secondary palate (Fig. 18.5)." + N
S_MANDNEL = "Ultimately, the mandibular prominence forms the lower cheek, the lower lip, the lower jaw including the floor of the mouth and the submental area, as well as part of the middle ear, and the anterior two thirds of the tongue (Fig. 18.5)." + N
S_LNP_G = "The lateral nasal prominences fuse with the maxillary processes to form the lateral nose (eg, the nasal alae or the nasolacrimal duct) and cheek region. The upper lip forms as the maxillary prominences fuse medially with the medial nasal prominences." + G
S_CLEFTS_N = ("When the frontonasal and maxillary prominences fail to fuse the result is cleft lip (Fig. 18.6). When the lateral nasal and maxillary prominences fail to fuse the result is an oblique facial cleft (Fig. 18.6). "
              "The maxillary and mandibular prominences must fuse and in the absence of this event the result is a transverse facial cleft (Fig. 18.6)." + N)
S_TGF_G = ("Regarding palatal shelf fusion, TGFβ activity is a pivotal factor for midline epithelial seam (MES) disintegration as it induces p21, a cyclin-dependent kinase inhibitor, leading to apoptosis which is a prerequisite for shelf fusion. "
           "Therefore, abrogation of TGF-ß signaling leads to unchecked proliferation of MES cells that fail to die, resulting in cleft palate." + G)
S_PAL_N = ("In general, the earlier in development the process of growth and rotation is disrupted, the more severe (complete) is the palatal cleft. Alternatively, the maxillary prominences may grow to their final size but if the removal of the medial edge epithelium (a relatively late event) is disrupted then the cleft may be incomplete and/or limited to the soft tissue." + N)
S_RS_G = "Although not a requisite condition, it is thought that the misplaced tongue may hinder the palatal shelves from fusion, resulting in a U-shaped, isolated cleft of the palate, commonly associated with RS." + G
S_VWS_G = ("Van der Woude syndrome (VWS) and its phenotypical counterpart popliteal pterygium syndrome (PPS) are caused by autosomal dominant mutations in the interferon regulatory factor 6 (IRF6) gene. Through allelic heterogeneity, VWS and PPS share the same phenotypical features (CL/P or CPO, paramedian lip pits of the lower lip, hypodontia) "
           "with the addition of popliteal pterygium, syngnathia, syndactyly toe/nail abnormalities, and genito-urinary malformations in PPS." + G)
S_SYN_J30 = "Stickler syndrome: 25% of syndromic CP. Autosomal dominant. Mutation in gene for type 2 collagen. RS, ocular malformations, hearing loss, and arthropathies. Velocardiofacial (Shprintzen’s) syndrome: 15% of syndromic CP." + J30
S_INC_M25 = "Incidence of CL with or without CP: Caucasian ancestry: 1:1,000 live births. Asian ancestry: 1:500 live births. African ancestry: 1:2,000 live births." + M25

NEW = [
# ================= NEURAL CREST
dict(t="Neural crest cells are {{c1::ectodermal}} in origin and form at the border of the neural folds.",
     g=j(S_NC_G, GF[1]), j=j("Neural crest cells are uniquely ectodermal in origin but pluripotent." + J, JF["24.2"]),
     a=j("During neurulation, a population of neural crest cells emerges from the dorsal region of the folding neural tube, specifically from a region called the neural folds; this neural fold defines the boundary between neural and non-neural ectoderm (Fig. 18.1)." + N,
         NF("18.3"), NF("18.2"), NF("18.1"))),
dict(t="The combined craniofacial and cardiac defects of 22q11.2 deletion syndrome reflect disrupted {{c1::neural crest}} development.",
     g=j("A number of congenital malformations originate from aberrant neural crest development, which include Waardenburg syndrome, velocardiofacial syndrome/DiGeorge syndrome, Hirschsprung disease, congenital heart conditions, and craniofacial anomalies." + G, GF[1]),
     a=j("The neural crest contributes significantly to the craniofacial region, and also to the conotruncal endocardial cushions that are responsible for dividing the outflow tract of the heart into separate pulmonary and aortic components. Therefore, defects in neural crest cell development will frequently result in malformations of both the craniofacial area and cardiac septum." + I,
         "Seemingly disparate syndromes including Treacher Collins, 22q11.2 deletion, Hirschsprung disease, neuroblastoma, neurocutaneous melanocytosis, and neurofibromatosis are all recognized as neurocristopathies." + N, NF("18.4"), NF("18.3")),
     x="neurocristopathies: Treacher Collins, 22q11.2 deletion, Hirschsprung disease", tags=[BRE]),
dict(t="The 22q11.2 deletion syndrome is caused by haploinsufficiency of {{c1::TBX1}}.",
     g=T232, a=j("The 22q11.2 deletion syndrome is caused by haploinsufficiency of the TBX1 gene." + N, NF("18.4"))),
dict(t="Treacher Collins syndrome is autosomal dominant and caused by mutation of {{c1::TCOF1}}.",
     g=T232, a=j("Autosomal dominant mutations in the TCOF1 gene that encodes Treacle interrupt neural crest cell formation and proliferation, leading to hypoplastic features of Treacher Collins patients." + N,
                 "Mutations in TCOF1 are associated with Treacher Collins syndrome; these patients may have cleft palate, but they do not have lip pits." + I, NF("18.4")),
     x="Treacle: nucleolar phosphoprotein encoded by TCOF1", tags=[BRE]),
dict(t="CHARGE syndrome is caused by mutation of {{c1::CHD7}}.",
     g=j(T232, GF[6]), a="CHARGE syndrome is believed to be caused by a microdeletion or mutation in the CHD7 (chromodomain helicase DNA-binding protein 7) gene. Cleft lip and/or palate is found in up to 20% of patients with CHARGE syndrome. It is the second most common syndrome associated with cleft lip and palate, following van der Woude syndrome." + I,
     x="cleft lip or palate in up to 20%<br>second most common syndrome with cleft lip and palate, after van der Woude", tags=[BRC]),
dict(t="Loss of midline {{c1::sonic hedgehog}} signaling causes holoprosencephaly, which in its severe form presents with cyclopia.",
     j="Teratogens affecting the Sonic hedgehog pathway include retinoids, alcohol, and certain drugs that influence cholesterol synthesis and transport." + J,
     a=j("When SHH signaling is lost or blocked, such as happens in congenital cases of holoprosencephaly (HPE), PAX6 expression persists in the medial domain. Consequently, the single PAX6-positive eye field is not subdivided, and the affected fetus exhibits cyclopia (Fig. 18.1). In milder forms of HPE the affected individual can exhibit hypotelorism; in a microform of HPE, patients may only exhibit a single central incisor." + N, NF("18.1")),
     x="milder forms: hypotelorism<br>microform: single central incisor"),
# ================= PHARYNGEAL ARCHES
dict(t="In the pharyngeal arches, mesoderm forms the {{c1::musculature}} and neural crest forms the {{c2::skeletal and connective tissues}}.",
     g=j(S_ARCH_G, GF[4], T231), j=j(S_ARCH_J, JF["24.1"]), a=NF("18.4")),
dict(t="The first pharyngeal arch nerve is the {{c1::trigeminal}}, and the second arch nerve is the {{c2::facial}}.",
     g=j(T231, GF[4]), j=j(JT241, JF["24.1"]), a=j(S_NERVE_I, NT181, NF("18.4")), tags=[BRE]),
dict(t="The fourth pharyngeal arch is supplied by the {{c1::superior laryngeal}} nerve, and the sixth by the {{c2::recurrent laryngeal}} nerve.",
     g=T231, j=j(JT241, JF["24.1"]), a=j(S_NERVE_I, NT181, NF("18.4")), tags=[BRE]),
dict(t="The third pharyngeal arch forms the {{c1::stylopharyngeus}} muscle and is supplied by the {{c2::glossopharyngeal}} nerve.",
     x="[GRABB: stylopharyngeus, superior and middle constrictors; JANIS: stylopharyngeus]",
     g=T231, j=j(JT241, JF["24.1"]), a=j(S_MUSC_I, NT181, NF("18.4")), tags=[BRE]),
dict(t="The muscles of mastication, anterior digastric, mylohyoid, tensor tympani, and tensor veli palatini derive from the {{c1::first}} pharyngeal arch.",
     g=j(T231, GF[4]), j=j(JT241, JF["24.1"]), a=j(S_MUSC_I, NT181), tags=[BRE]),
dict(t="The muscles of facial expression, posterior digastric, stylohyoid, and stapedius derive from the {{c1::second}} pharyngeal arch.",
     g=j(T231, GF[4]), j=j(JT241, JF["24.1"]),
     a=j("The second pharyngeal arch gives rise to the muscles of facial expression, posterior belly of the digastric muscle, and the stapedius muscle. These muscles are innervated by the facial nerve (VII), which also arises from this arch." + I, NT181), tags=[BRE]),
dict(t="The malleus and incus derive from the {{c1::first}} pharyngeal arch, and the stapes from the {{c2::second}}.",
     x="[GRABB: malleus except manubrium from the first arch, manubrium of malleus and long process of incus from the second; JANIS: incus and malleus from the first]",
     g=j(T231, GF[4]), j=j(JT241, JF["24.1"]), a=j(S_BONE_I, NT181), tags=[BRE]),
dict(t="The lesser horn of the hyoid derives from the {{c1::second}} pharyngeal arch, and the greater horn from the {{c2::third}}.",
     g=j(T231, GF[4]), j=j(JT241, JF["24.1"]), a=j(S_BONE_I, NT181), tags=[BRE]),
dict(t="The maxilla, zygoma, and mandible derive from the {{c1::first}} pharyngeal arch.",
     g=j("The first pharyngeal arch gives rise to the maxillary prominence, mandibular prominence, and Meckel’s cartilage." + G, GF[4], T231), j=j(JT241, JF["24.1"]),
     a=j("The first branchial arch contributes to the formation of the mandible, the tragus, and the anterior helix." + I, NT181), tags=[BRE]),
dict(t="The first pharyngeal arch artery becomes the {{c1::maxillary}} artery, and the second arch artery the {{c2::stapedial}} artery.",
     j=j(JT241, JF["24.1"]), a=j(S_BONE_I, NT181)),
dict(t="The fifth pharyngeal arch {{c1::regresses}} and forms no structures in humans.",
     g=j("However, arch 5 appears as a short-lived rudiment and promptly regresses, resulting in five pharyngeal arches corresponding to numbers 1, 2, 3, 4, and 6 (Table 23.1)." + G, T231, GF[4]),
     a=j("The fifth pharyngeal arch does not give rise to structures in humans." + I, NF("18.4"))),
dict(t="The cricothyroid derives from the {{c1::fourth}} pharyngeal arch, and the other intrinsic laryngeal muscles from the {{c2::sixth}}.",
     g=j(T231, GF[4]), j=j(JT241, JF["24.1"]), a=j(S_MUSC_I, NT181)),
# ================= POUCHES, GROOVES, BRANCHIAL ANOMALIES, EAR
dict(t="The third pharyngeal pouch forms the {{c1::inferior parathyroid}} glands and thymus, and the fourth pouch the {{c2::superior parathyroid}} glands.",
     x="pouch IV migrates above pouch III", j=S_POUCH_J, a=j(S_POUCH_N, S_POUCH_I, NF("18.4")), tags=[BRE]),
dict(t="The first pharyngeal pouch forms the {{c1::auditory tube and middle ear}}, and the second pouch the {{c2::palatine tonsil}}.",
     x="[NELIGAN: auditory tube and middle ear; JANIS: internal auditory canal]", j=S_POUCH_J, a=j(S_POUCH_I, S_POUCH_N, NF("18.4")), tags=[BRE]),
dict(t="The first pharyngeal groove becomes the {{c1::external auditory canal}}.",
     g=T231, j=j("Groove I: Becomes the external auditory canal. The mesoderm becomes the tympanic membrane." + J, JF["24.1"]),
     a=j("The first branchial cleft gives rise to the external auditory canal." + I, NF("18.4")), tags=[BRE]),
dict(t="Branchial cleft anomalies most often arise from the {{c1::second}} cleft and present at the anterior border of the sternocleidomastoid.",
     x="95% of branchial anomalies", j=j(S_GROOVE2_J, JF["24.1"]),
     a=j("The second branchial arch, also known as the hyoid arch, accounts for 95% of all branchial arch anomalies." + I, NF("18.4")), tags=[BRE]),
dict(t="Excision of a second branchial cleft fistula places the {{c1::hypoglossal}} nerve at risk.",
     x="tract passes between the internal and external carotid arteries to the tonsillar fossa", j=j(S_GROOVE2_J, JF["24.1"]),
     a=j("Usually, the fistula will follow the carotid sheath upwards before crossing the hypoglossal (XII) nerve and passing between the internal and external carotid arteries to reach the tonsillar fossa. As a result, the hypoglossal nerve is at risk during surgery." + I, NF("18.4")), tags=[BRE]),
dict(t="The tragus arises from {{c1::first}} arch hillocks, and the antihelix and lobule from {{c2::second}} arch hillocks.",
     x="[GRABB: helical crus and helix from the first arch, scapha from the second; JANIS: root and superior helix from the first, antitragus from the second]",
     g=T231, j=j("Arch I forms three anterior hillocks (tragus, root of helix, and superior helix). Arch II forms three posterior hillocks (antitragus, antihelix, and lobule). Groove I lies between these arches and forms the external auditory canal." + J, JF["24.1"]),
     a="The first branchial arch contributes to the formation of the tragus and anterior helix. The second branchial arch contributes to the formation of the majority of the external ear – the antitragus, remainder of the helix, antihelix, and crura all arise from the second branchial arch." + I, tags=[BRE]),
# ================= FACE
dict(t="The face develops from the frontonasal prominence and the paired {{c1::maxillary}} and {{c1::mandibular}} prominences.",
     g=j("As the first pharyngeal arch develops, migrating cranial NCCs also combine with mesodermal and ectodermal cells to establish facial primordia, which initially appear as five separate prominences surrounding the primitive mouth, termed stomodeum (Figure 23.2)." + G, GF[2], GF[3]),
     j=j(S_FACE_J, JF["24.3"]), a=j(NF("18.5"), RF71)),
dict(t="The maxillary prominences form the {{c1::lateral upper lip}}, lateral maxilla, and secondary palate.",
     g=j(S_LNP_G, GF[2]), j=j(S_MAX_J, JF["24.3"]), a=j(S_MAXNEL, NF("18.5"))),
dict(t="The mandibular prominences form the mandible, {{c1::lower lip}}, and lower face.",
     g=GF[2], j=j("Mandibular prominences form the mandible, lower lip, and lower face." + J, JF["24.3"]), a=j(S_MANDNEL, NF("18.5"))),
dict(t="The anterior two-thirds of the tongue arise from the {{c1::first}} pharyngeal arch, and the posterior third from the {{c2::third and fourth}} arches.",
     x="anterior two-thirds: lingual nerve sensation, chorda tympani taste<br>posterior third: CN IX and X<br>tongue muscles: occipital myotomes, CN XII, except palatoglossus, CN X",
     j=j("Anterior two-thirds originates from pharyngeal arch I, and sensation is innervated by the lingual nerve (CN V3). Taste is innervated by the chorda tympani (CN VII). Posterior third originates from arches III and IV (these overtake arch II), and taste and sensation are innervated by CN IX and X. Muscles arise largely from occipital myotomes (CN XII) except for the palatoglossus (CN X)." + J, JF["24.1"]),
     a=j(S_MANDNEL, NF("18.4"))),
dict(t="The merged medial nasal prominences form the {{c1::intermaxillary segment}}, which gives rise to the primary palate.",
     g=j("Because of the rapid growth of the maxillary prominences, the paired medial nasal prominences merge and create the intermaxillary segment. During the fifth week of embryogenesis, the intermaxillary segment gives rise to the primary palate, the future philtrum, incisors, and part of the hard palate located anterior to the incisive foramen." + G, GF[5], GF[3]),
     j=j("The median palatine process forms by the fusion of the bilateral medial nasal prominences." + J30, J291), xt=dict(XJ30, **XM26),
     m="Median palatine process forms from fusion of bilateral median nasal prominences and becomes premaxilla." + M26, tags=[J29T]),
dict(t="The {{c1::nasolacrimal duct}} forms at the junction of the lateral nasal and maxillary prominences.",
     g=j(S_LNP_G, GF[2]), j=j(S_MAX_J, JF["24.3"]), a=NF("18.5")),
dict(t="Failure of fusion of the lateral nasal and maxillary prominences causes an {{c1::oblique facial}} cleft.",
     x="Tessier 3", g=GF[2], j=j(S_MAX_J, JF["24.3"]),
     a=j(S_CLEFTS_N, NF("18.6"), "An oblique facial cleft results from failure of fusion of the lateral nasal prominence and the maxillary prominence." + I), tags=[BRC]),
dict(t="Failure of fusion of the maxillary and mandibular prominences causes a {{c1::transverse facial cleft}}.",
     x="macrostomia<br>Tessier 7", g=GF[2], j=j("A cleft at the lateral oral commissure results from failure of fusion of maxillary and mandibular prominences (Tessier number 7)." + J, JF["24.3"]),
     a=j(S_CLEFTS_N, NF("18.6"), "The patient described has a transverse facial cleft, or macrostomia, resulting from incomplete merging of the mandibular and maxillary prominences of the first pharyngeal arch." + I), tags=[BRC]),
dict(t="Failure of the medial nasal prominences to fuse with each other causes a {{c1::median cleft lip}}.",
     x="Tessier 0", g=GF[2], j=j("Median cleft lips are rare and result from failure of medial nasal prominences to fuse (Tessier number 0)." + J, JF["24.3"]),
     a=j("Median cleft lip results from failed fusion of the medial nasal prominence during embryologic development." + I, NF("18.5")), tags=[BRC]),
# ================= PALATE
dict(t="Palatal shelf fusion requires {{c1::TGF-beta}}-induced apoptosis of the midline epithelial seam.",
     x="loss of TGF-beta signaling: seam cells fail to die, cleft palate", g=j(S_TGF_G, GF[5]), a=NF("18.7")),
dict(t="Early disruption of palatal shelf growth gives a {{c1::complete}} cleft, whereas late failure of epithelial removal gives an {{c2::incomplete}} cleft.",
     g=GF[5], a=j(S_PAL_N, NF("18.7"))),
dict(t="In Robin sequence, the posteriorly displaced tongue is thought to block {{c1::palatal shelf fusion}}.",
     g=j(S_RS_G, GF[5]), m="Lateral palatine processes unable to fuse due to glossoptosis (posterior displacement of tongue) causing CP." + M26, xt=XM26,
     a=j("The underdeveloped (micrognathia) or retropositioned (retrognathia) mandible limits space for the growing tongue and forces it to assume a posterior/elevated position in the oropharynx (glossoptosis). This leads to delayed elevation/fusion of the palatal shelves (cleft palate) and respiratory distress." + I, ROBIN, NF("18.7")),
     tags=[BRC, GEN, NT18, NT28]),
dict(t="About {{c1::40%}} of Robin sequence cases are syndromic.",
     g="About 40% of RS cases are syndromic while the majority of 60% RS cases are isolated or nonsyndromic." + G, a=ROBIN, tags=[GEN, NT18, NT28]),
# ================= GENETICS AND SYNDROMES
dict(t="Loeys-Dietz syndrome, from TGF-beta pathway variants, features cleft palate and a {{c1::bifid uvula}}.",
     g=j("Remarkably, GWAS efforts have delineated variants in the TGF-β pathway, ie, TGFβ2, TGFβ3, SMAD3, TGFβR1, and TGFβR2, causing autosomal-dominant Loeys-Dietz syndrome which is characterized by cleft palate and a bifid uvula." + G, GF[6])),
dict(t="Isolated cleft palate is {{c1::less::more/less}} likely than cleft lip and palate to be detected on prenatal ultrasound.",
     x="ultrasound detection rate 0% to 70%",
     g=j("The detection rates for ultrasound CL/P or CPO detection range from 0% to 70%, while infants with CPO are less likely to be detected than those with CL/P, rendering a questionable accuracy and reliability of this test method." + G, GF[6])),
dict(t="The lower lip pits of van der Woude syndrome are {{c1::accessory salivary glands}}.",
     m=j("Van der Woude’s syndrome: Is the most common syndrome associated with CL. Autosomal dominant, with variable penetrance. Associated with lip pits (accessory salivary glands)." + M25, MF251),
     g=j(S_VWS_G, T232), a=NF2015, tags=[NT18, NT20]),
dict(t="Besides lip pits, van der Woude syndrome is associated with {{c1::hypodontia}}.",
     x="hypodontia in up to 86%", g=j(S_VWS_G, T232),
     a=j("The mutation for van der Woude syndrome has been mapped to the interferon regulatory factor 6 (IRF6) gene in chromosome 1. The inheritance is autosomal dominant with variable penetrance. Other associated findings include hypodontia (as high as 86%), high arched palate, lip pits, syngnathia, and ankyloglossia." + I, NF2015),
     tags=[BRC, NT18, NT20]),
dict(t="The most common syndrome associated with cleft lip with or without palate is {{c1::van der Woude}} syndrome.",
     m=j("Van der Woude’s syndrome: Is the most common syndrome associated with CL." + M25, MF251), g=j(S_VWS_G, T232),
     a=j("van der Woude syndrome: The most common syndrome associated with cleft lip with or without palate. Autosomal dominant inheritance of mutation in the IRF6 gene." + R,
         "Van der Woude’s syndrome, most common syndrome associated with CL." + P, NF2015), tags=[RT, PT, NT18, NT20]),
dict(t="The most common syndrome associated with isolated cleft palate is {{c1::22q11.2 deletion}} syndrome.",
     x="[MICHIGAN: 22q11.2 deletion most common; JANIS: Stickler 25%, velocardiofacial 15% of syndromic cleft palate]",
     m="CP is often syndromic. DiGeorge syndrome (Shprintzen): Most common. Cardiac defects. Chromosome 22q deletion. Stickler syndrome: Autosomal dominant. Mutation in type 2 collagen." + M26,
     j=S_SYN_J30, xt=dict(XJ30, **XM26), g=j(T232, GF[6]),
     a="CP alone is often syndromic: DiGeorge syndrome (most common) and Stickler syndrome." + P, tags=[PT, NR]),
dict(t="Stickler syndrome causes cleft palate with {{c1::ocular abnormalities}}, {{c1::hearing loss}}, and {{c1::arthropathy}}.",
     x="myopia", j=S_SYN_J30, xt=XJ30, g=T232,
     a=j("Associated with Stickler syndrome (autosomal dominant inheritance, myopia, and joint problems), craniofacial microsomia, and Treacher Collins syndrome." + R, ROBIN), tags=[RT, GEN, NT18, NT28]),
dict(t="Nonsyndromic isolated cleft palate likely follows a {{c1::recessive}} model, whereas cleft lip and palate is {{c2::polygenic}}.",
     m="Genetics: CP: Autosomal recessive with contributing genes. CLP: Polygenic, usually sporadic." + M26, xt=dict(XJ30, **XM26),
     j="Nonsyndromic CP: Mode of inheritance likely to be a recessive single-gene model, several interacting loci, or both. Nonsyndromic CL/P: Combination of multiple interacting major genes and multifactorial inheritance." + J30,
     g=j("Because nonsyndromic orofacial cleft is a complex congenital condition subject to non-Mendelian genetics, it is possible that different CL, CPO, and CL/P phenotypes are subject to different genetic and epigenetic interactions." + G, GF[6])),
dict(t="Maternal {{c1::folic acid}} supplementation protects against cleft lip and palate.",
     j="Folic acid deficiency (OR, 4.36); supplementation is a protective factor." + J30, xt=dict(XJ30, **XM26), m="Environment: Folate and B6 may be protective." + M26,
     g=j("The risk of NS-CL/P is likely to be increased by environmental, unmodifiable risk factors, eg, race/ethnicity, sex, family history of clefts, and modifiable risk factors, eg, maternal exposure to smoke, alcohol, diet, viral infections, environmental or medication teratogens, and an older parental age." + G, GF[6])),
dict(t="Maternal {{c1::smoking}} during the first trimester increases the risk of cleft lip and palate.",
     x="[JANIS: tobacco OR 1.48; MICHIGAN: smoking inconclusive for cleft palate]",
     j="Smoking during the first trimester increases the risk of CL/P." + J29, xt=XJ29, m=j("Risk factors: Maternal smoking." + M25, MF251),
     g=j("The risk of NS-CL/P is likely to be increased by environmental, unmodifiable risk factors, eg, race/ethnicity, sex, family history of clefts, and modifiable risk factors, eg, maternal exposure to smoke, alcohol, diet, viral infections, environmental or medication teratogens, and an older parental age." + G, GF[6])),
dict(t="Sibling recurrence risk is higher after a {{c1::bilateral::unilateral/bilateral}} cleft lip and palate than after a unilateral cleft lip.",
     x="unilateral cleft lip: 2.5%<br>bilateral cleft lip and palate: 5.7%",
     j=j("Risk of CL/P in siblings increases with severity of deformity (bilateral greater than unilateral). Child with unilateral CL: Risk of CL/P for next child is 2.5%. Child with bilateral CL and CP: Risk of CL/P for next child is 5.7%." + J30), xt=XJ30, g=GF[6], tags=[J29T]),
dict(t="Cleft lip with or without palate occurs in about 1 in {{c1::1000}} white births and 1 in {{c2::500}} Asian births.",
     x="African ancestry: 1 in 2000<br>[MICHIGAN: Asian 1:500; JANIS: Asian and Native American about 1:450]",
     m=j(S_INC_M25, MF251), j="High: Asian and Native American, approximately 1:450. Intermediate: Caucasian, approximately 1:1000. Low: African American, approximately 0.5:1000." + J29, xt=XJ29,
     a=j("Incidence of CL alone/CLP: 1:1000 in Caucasians. 1:500 in Asians. 1:2000 in those with African ancestry." + P),
     g=j("Orofacial clefts have a distinct geographic and ethnic variation of prevalence, ranging from 3.4 to 22.9 per 10,000 births." + G, GF[6]), tags=[PT]),
dict(t="The frontal sinus begins to develop at {{c1::2 to 6 years}} after birth.",
     x="maxillary: 3 months gestation<br>ethmoid: 5 months gestation<br>sphenoid: 5 months after birth",
     j="Diverticula of lateral nasal walls extend into bones to form sinuses (maxillary at 3 months’ gestation, ethmoid at 5 months’ gestation, sphenoid 5 months postnatally, frontal 2–6 years postnatally)." + J, n=NET52),
]
DUP_OK = ["Treacher Collins syndrome is autosomal dominant and caused by mutation of TCOF1.",
          "The malleus and incus derive from the first pharyngeal arch, and the stapes from the second.",
          "The cricothyroid derives from the fourth pharyngeal arch, and the other intrinsic laryngeal muscles from the sixth."]

# ---------- updates to existing notes (additive unless a 'why' is given)
UPD = {
 "NSKhbxRoF9": dict(add=dict(
        x="[GRABB: primary palate week 5, secondary palate from week 6; JANIS: lip weeks 4 to 7, secondary palate weeks 5 to 12; MICHIGAN: lip weeks 4 to 6]<br>IN-SERVICE: lip fusion weeks 6 to 8",
        g="During the fifth week of embryogenesis, the intermaxillary segment gives rise to the primary palate, the future philtrum, incisors, and part of the hard palate located anterior to the incisive foramen. The secondary palate starts forming from the sixth week of embryogenesis, as two swellings arise from the oral side of the maxillary prominences, termed palatal shelves." + G,
        m="Critical developmental period: 4 to 6 weeks." + M25, j="Lip formation occurs during weeks 4–7 of gestation." + J29,
        a="During weeks 6 to 8 of gestation, fusion of the medial nasal prominences with each other and with the maxillary processes forms the upper lip and primary palate." + I), tags_add=[M25T, NR]),
 "olY/ABBYp8": dict(add=dict(
        x="[GRABB: 35% of cleft lip and palate, 45% of isolated cleft palate; JANIS: 13.8% and 41.8%]",
        g="Approximately 35% of CL/P cases and even 45% of CPO cases are considered syndromic." + G,
        m="CLP is syndromic in <15% of cases." + M25, j="Syndromic clefts. Incidence: CL/P: 13.8%. CP: 41.8%." + J30), tags_add=[M25T, J30T]),
 "dY{5);5M_|": dict(add=dict(
        x="[JANIS: 1%; REVIEW OF PRS: 1%]<br>[VERIFY: 10% is from the table in Extra only, no source read states it]",
        j="Normal parents, two children with CP: Risk for next child is 1%." + J30, a="Unaffected parents with two affected children: recurrence risk of 1%." + R), tags_add=[RT, NR]),
 "N{u!CTo`3[": dict(add=dict(x="IN-SERVICE: female to male 3:2", j="Male/female CL/P: 2:1. Male/female CPO: 1:2." + J30,
        a=j("CLP has a higher incidence (1 in 700, versus 1 in 1500), higher male predominance (M:F 2:1, versus F:M 3:2), incidence varies by ethnicity (Asian:Caucasian:African 4:2:1, versus no ethnicity difference), and less syndromic association (15% versus 50%)." + I, "Incidence/Demographics of CP alone: 0.5:1000 without ethnic variation. 1:2 males:females." + P)), tags_add=[PT, BRC]),
 "fkEKmL2k2E": dict(add=dict(j="CPO: 0.5:1000 births, equal in all races." + J30, m="CP: 0.5 in 1,000. Involves the secondary palate only (posterior to incisive foramen). No ethnic variation in incidence." + M26), tags_add=[J30T, M26T]),
 "Ra7XVxZkmV": dict(add=dict(j="Velocardiofacial (Shprintzen’s) syndrome: Autosomal dominant with variable expression. 22q11 “CATCH 22” chromosomal deletion (diagnose with fluorescence in situ hybridization [FISH]). Cardiovascular abnormalities, abnormal facies, developmental delay." + J30,
        a="Children with congenital heart defects and hypernasality should be worked up for 22q11.2 deletion syndrome." + I), tags_add=[J30T]),
 "VK/88Thkz4": dict(add=dict(j="Van der Woude syndrome: 19% of syndromic CL/P and CP. Autosomal dominant with 70–100% penetrance. CL/P or CP and lower lip pits." + J30,
        a="The gene IRF6, which has a causal association with van der Woude syndrome, is also linked strongly to the isolated form of clefting." + I), tags_add=[J30T]),
 "nI0aPkgBPl": dict(add=dict(a="IRF6 mutations that result in loss-of-function have been reported in both syndromic Van der Woude syndrome as well as nonsyndromic orofacial clefting; Van der Woude syndrome can include popliteal pterygium." + I), tags_add=[BRC]),
 "npn4KcOW51": dict(add=dict(j="Unilateral cleft lips result from failure of fusion of medial nasal prominence and maxillary prominence." + J,
        m="CL is caused by failure of union between medial nasal process and maxillary prominence." + M25, a=S_CLEFTS_N), tags_add=[J24T, M25T]),
 "8flpXSriUz": dict(add=dict(j="The medial nasal prominence forms the primary palate, midmaxilla, midlip, philtrum, central nose, and septum." + J), tags_add=[J24T]),
 "EKRdvQlCsn": dict(add=dict(j="Frontonasal prominence: Pulled ventrally and caudally, forming the forehead, nasal dorsum, and medial and lateral nasal prominences." + J), tags_add=[J24T]),
 "H70Av4Hde+": dict(add=dict(j="The lateral nasal prominence forms the nasal alae." + J), tags_add=[J24T]),
 "OyO3tMTRmG": dict(add=dict(a="The secondary palate forms from the fusion of the palatal shelves, which originate from the bilateral maxillary prominences." + N)),
 "UoD6rvOcc0": dict(add=dict(a="The palatal shelves containing these developing bony elements must undergo a series of movements to position of the shelves appropriately, namely: the shelves initially extend vertically on either side of the tongue then subsequently rotate to a horizontal plane dorsal to the tongue, and fuse (Fig. 18.7)." + N)),
 "l2t:#)#XVR": dict(add=dict(j="Primary palate (5–6 weeks): Medial nasal prominences come together to form the primary palate, midmaxilla, and septum. Incisive foramen: Lies between the primary and secondary palates." + J), tags_add=[J24T]),
 "wK[@QCXJjt": dict(add=dict(j="Secondary palate (9–12 weeks): Lateral palatine shelves initially hang vertically but assume a horizontal position as tongue drops with mandibular growth. Incisive foramen: Lies between the primary and secondary palates." + J), tags_add=[J24T]),
 "JTcmN5kLyQ": dict(add=dict(j="Neural crest cells are uniquely ectodermal in origin but pluripotent. Migrate along cleavage planes, differentiating into connective, muscular, nervous, endocrine, and pigmentary tissues." + J,
        a="In the head region neural crest cells give rise to neural, odontogenic, and skeletogenic tissues, as well as melanocytes, some intrinsic eye muscles, pericytes that encase blood vessels in the head, and adipocytes (Fig. 18.3)." + N), tags_add=[J24T]),
 "ZMZk2lsRy+": dict(add=dict(j="Viscerocranium: Bones of facial skeleton. Forms primarily via intramembranous ossification of pharyngeal arch I, except for Meckel’s cartilage (which forms the malleus and the mandibular condyles)." + J), tags_add=[J24T]),
 # ch 26 notes that take the suture figures of Neligan V3-18
 "ioiCsM1Efd": dict(add=dict(a="The majority of the cranial vault forms through the process of intramembranous ossification, where mesenchymal cells condense and directly differentiate into osteoblasts without forming a cartilaginous intermediate. Skeletal elements that comprise the basicranium form through endochondral ossification, where a cartilaginous template or anlage is first established and then is gradually replaced with a bony matrix through the process of vascular invasion." + N,
        j="Membranous neurocranium: Forms via intramembranous ossification of neural crest origin. Cartilaginous neurocranium (e.g., basicranium): Forms via endochondral ossification of mesodermal origin." + J), tags_add=[J24T, NT18]),
 "w-)w$dHu!*": dict(add=dict(a="Craniosynostoses, on the other hand, arise when cells in the suture region prematurely differentiate into osteoblasts and inadvertently fuse the cranial bones to one another." + N), tags_add=[NT18]),
}

# ---------- figures and tables onto existing notes (ASSIGN: most relevant first; every ch 23 note listed)
K = {"JF241": ("j", JF["24.1"], "Janis_ch024_fig24.1.png", [J24T]), "JF242": ("j", JF["24.2"], "Janis_ch024_fig24.2.png", [J24T]),
     "JF243": ("j", JF["24.3"], "Janis_ch024_fig24.3.png", [J24T]), "JT241": ("j", JT241, "Table 24.1. Pharyngeal Arch Derivatives.", [J24T]),
     "NT181": ("a", NT181, "Neligan V3 Table 18.1.", [NT18])}
for _n in NCAP: K["NF" + _n.replace(".", "")] = ("a", NF(_n), f"Neligan_V3_chV3-18_fig{_n}.png", [NT18])
PAL = ["NF187"]
ASSIGN = {
 ":Vd6ZP5Km": ["NF185"], "l2t:#)#XVR": ["NF185"], "wK[@QCXJjt": ["NF187"],
 "M3E4Ooq0FK": [], "qV^/}HyT;$": [], "KRx}{`)(#R": [], "i%=fnGTbkC": [], "N{u!CTo`3[": [],
 "npn4KcOW51": ["NF186", "JF243", "NF185"], "8flpXSriUz": ["JF243", "NF185"], "NSKhbxRoF9": ["JF243", "NF187"],
 "GPHXqAzQfa": [], "2+b3X7YRGx": [], "l3+cxk9Yda": [], "olY/ABBYp8": [], "3V+XHrwIxf": [], "VK/88Thkz4": [], "Ra7XVxZkmV": ["NF184"],
 "fkEKmL2k2E": [], "JTcmN5kLyQ": ["NF183", "NF182", "JF242", "NF181"], "H70Av4Hde+": ["JF243", "NF185"], "EKRdvQlCsn": ["JF243", "NF185"],
 "OyO3tMTRmG": ["NF187", "NF185", "JF243"], "UoD6rvOcc0": PAL, "+LN2LVfNI6": PAL, "+iD3Vd6Q4j": PAL, "y0+yIHl1un": PAL, "MeqgD5C7xj": ["NF187", "NF186"],
 "ZMZk2lsRy+": ["JF241", "JT241", "NT181", "NF184"], "1v//1LWZMb": ["JT241", "NT181", "JF241"], "MP+9Mp37bp": [], "CkCtuIm6/4": [], "nI0aPkgBPl": [],
 "xdl9lhnZ1t": ["NF187"], "kvbJwdl1LJ": [],
 "ioiCsM1Efd": ["NF188"], "w-)w$dHu!*": ["NF189", "NF188"],
}
figrun.apply(23, NEW, UPD, K, ASSIGN)
# these notes take Janis 30 text in an empty Janis field; the build would otherwise add the default Janis 24 cross-tag (XT)
for _g in ["olY/ABBYp8", "dY{5);5M_|", "N{u!CTo`3[", "fkEKmL2k2E", "Ra7XVxZkmV", "VK/88Thkz4"]:
    UPD[_g].setdefault("tags_rm", []).append(J24T); UPD[_g].setdefault("tags_add", []).append(J30T)

FIGSCOPE = ["grabb 23", "janis 24", "neligan V3-18", "michigan 25", "michigan 26", "janis 29", "janis 30", "review_prs 7", "prs_essentials 10"]
TBLSCOPE = list(FIGSCOPE)
FIGSKIP = {}
FIGUSED = {}
TBLSKIP = {}
TBLUSED = {}
NOTES = [
 "Scope (Kim, 2026-11-01): Grabb 23, Janis 24 (newly assigned to ch 23 in figures/chapter_scopes.json), Neligan V3-18, plus the embryology and genetics parts of Michigan 25, 26, Janis 29, 30, Review of PRS 7 and PRS Essentials 10. Those six chapters stay filed under ch 22; their figures and tables were already closed by the ch 22 run and are listed in FIGSCOPE so the build confirms it.",
 "Janis Figure 24.2 (migratory pattern of ectomesenchyme) is not in the figure index (its caption line breaks across the column); it was cropped and placed by name.",
 "Discrepancies recorded, not resolved: cleft lip timing (Hoppe weeks 5 to 6, Grabb primary palate week 5, Janis 4 to 7, Michigan 4 to 6, in-service rationale 6 to 8; NSKhbxRoF9 tagged Needs.Review); share of syndromic clefts (Grabb 35% and 45%, Janis 13.8% and 41.8%, Michigan under 15%, in-service 15% versus 50%); most common syndrome with isolated cleft palate (Michigan and PRS Essentials 22q11.2, Janis Stickler 25% versus velocardiofacial 15%; new card tagged Needs.Review); first pharyngeal pouch (Neligan and in-service auditory tube and middle ear, Janis internal auditory canal); ear hillocks (Grabb scapha, Janis antitragus); third arch muscles (Grabb adds superior and middle constrictors).",
 "dY{5);5M_| (cleft palate, two affected children, 10%): Janis 30 and Review of PRS both print 1%; the 10% comes only from the hand-made table in Extra. Text not changed; tagged Needs.Review with a VERIFY line.",
 "Similarity warnings accepted (DUP_OK): the TCOF1 card is worded like the IRF6 card VK/88Thkz4, and the ossicle and laryngeal-muscle cards like the tensor veli palatini card 1v//1LWZMb; each tests a different fact.",
 "Grabb Table 23.3 stays omitted (candidate-gene catalogue, decided by the ch 22 run).",
 "Not carded (other chapters or below the board-relevance bar): branchial cleft cyst histology, thyroglossal duct, Epstein pearls and nasopalatine duct cysts, craniofacial microsomia and mandibulofacial dysostosis (craniofacial chapters), PBX-WNT-P63-IRF6 signalling detail, functional genomics, Kallmann and Apert genes.",
]
