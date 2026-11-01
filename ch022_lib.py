# ch 22 update run 2 (2026-10-24): figure and table library. Exec'd by ch022_r2.py.
# Every caption is the book's caption, shortened by cutting. Every table was typed from the rendered page image.
TB = '<table border="1" cellpadding="3" style="border-collapse:collapse;">'
def _row(cells, th=False):
    tg = "th" if th else "td"
    return "<tr>" + "".join(f"<{tg}>{c}</{tg}>" for c in cells) + "</tr>"
def _tbl(cap, head, rows, foot=""):
    return f"<b>{cap}</b><br>" + TB + _row(head, True) + "".join(_row(r) for r in rows) + "</table>" + (f"<br>{foot}" if foot else "")

TG23 = "!!PSU::Resources::Grabbs.Smith::Part.III::(023)_Cleft_Lip_and_Palate_Embryology_and_Genetics"
GENT = "!!PSU::Generated.Figure::Cleft"

# ---------------------------------------------------------------- tables
GT221 = _tbl("Table 22.1. Timeline of treatment for cleft lip and palate.", ["Age", "Treatment", "Cleft Team Member"], [
    ["Prenatal", "Prenatal imaging, diagnosis, and counseling", "Multidisciplinary"],
    ["Newborn", "Medical evaluation, feeding assessment, newborn hearing evaluation, family counseling and treatment planning, genetic counseling", "Multidisciplinary"],
    ["0-3 mo", "Presurgical orthopedics", "Orthodontist, plastic surgeon"],
    ["3-6 mo (or following completion of presurgical orthopedics)", "Primary nasolabial repair ± gingivoperiosteoplasty", "Plastic surgeon"],
    ["9-12 mo (delayed if airway or medical concerns)", "Primary cleft palate repair and placement of myringotomy tubes", "Plastic surgeon, otolaryngologist"],
    ["12-36 mo", "Speech evaluation and therapy", "Speech pathologist"],
    ["3-5 y", "Treatment of velopharyngeal insufficiency", "Speech pathologist, plastic surgeon, otolaryngologist"],
    ["7-10 y (mixed dentition)", "Alveolar cleft bone grafting ± palatal expansion<br>Treatment of secondary nasolabial deformities", "Orthodontist, oral surgeon, plastic surgeon"],
    ["Adolescence", "Definitive or presurgical orthodontics", "Orthodontist"],
    ["Skeletal maturity (around 16 y for female, 18+ years for male)", "Le Fort I advancement ± mandibular orthognathic surgery<br>Definitive open rhinoplasty", "Oral surgeon, plastic surgeon"]])

HT231 = _tbl("Table 23.1. Derivatives of the pharyngeal apparatus.", ["", "Pharyngeal Groove Ectoderm", "Pharyngeal Arch", "Mesoderm", "Neural Crest", "Nerve"], [
    ["1st", "External auditory meatus epithelial lining", "<b>Mandibular arch</b>", "Muscles of mastication, mylohyoid, anterior belly of digastric, Tensor tympani/Tensor palatini<br><b>Hillocks of His:</b><br>1 (Tragus), 2 (helical crus), and 3 (helix)", "<b>Meckel’s cartilage:</b><br>Malleus except manubrium, Stapes except long process and lenticular process, Anterior malleal ligament, sphenomandibular ligament, mandible, and maxilla", "Trigeminal"],
    ["2nd", "Obliterated", "<b>Hyoid Arch</b>", "Muscles of facial expression, Stapedius, Stylohyoid, Posterior belly of digastric<br><b>Hillocks of His:</b><br>4 (antihelix crus), 5 (scapha), 6 (lobule)", "<b>Reichert’s cartilage:</b><br>Manubrium of malleus, long process and lenticular process of the incus, Stapes (except vestibular part of footplate), Styloid process, Stylohyoid ligament, lesser cornu and upper half of hyoid", "Facial"],
    ["3rd", "Obliterated", "", "Stylopharyngeus, Superior and middle constrictors of pharynx", "Greater horn and lower body of hyoid", "Glossopharyngeal"],
    ["4th", "Obliterated", "", "Muscles of soft palate (except tensor veli palatini), muscles of the pharynx (except stylopharyngeus)<br>Cricothyroid, inferior pharyngeal constrictor (cricopharyngeus),<br>Laryngeal Cartilages (thyroid and cuneiform)", "None", "Vagus (superior laryngeal)"],
    ["5th", "Absent", "Absent", "N/A", "N/A", "N/A"],
    ["6th", "Absent", "", "Laryngeal cartilages (cricoid, arytenoid, corniculate), intrinsic muscles of larynx (except cricothyroid), upper muscles of esophagus", "None", "Vagus (Recurrent laryngeal)"]],
    "Modified from original table on: https://epomedicine.com/medical-students/embryology-branchial-apparatus-made-easy.")

HT232 = _tbl("Table 23.2. Genes associated with syndromic cleft lip and palate.", ["Syndrome", "Gene", "Locus", "Genotype MIM Number", "Clinical Phenotype<sup>a</sup>", "Phenotype MIM Number", "Animal Model<sup>b</sup>"], [
    ["Apert syndrome", "FGFR2", "10q26.13", "176,943", "CLP, craniosynostosis, midfacial hypoplasia, hypertelorism, syndactyly, dental problems, vision and hearing issues, cognitive impairment", "101,200", "Mouse, zebrafis"],
    ["CHARGE syndrome", "CHD7", "8q12.12", "608,892", "CLP, colomba (cleft of the eye), heart defect, atresia choanae, developmental delay, intellectual disability, genital abnormalities, ear anomalies", "214,800", "Mouse, zebrafis"],
    ["DiGeorge syndrome", "TBX1", "22q11.21", "602,054", "CLP, congenital heart defects, immunodeficiency, hypocalcemia, facial dysmorphism, developmental delay, intellectual disability", "188,400", "Mouse, zebrafis"],
    ["Ectrodactyly-Ectodermal Dysplasia syndrome", "TP63", "3q28", "603,273", "CLP, ectrodactyly, ectodermal dysplasia, micro- or anophthalmia, hearing loss, genitourinary malformations", "604,292", "Mouse, zebrafis"],
    ["Frontonasal dysplasia syndrome", "ALX1", "12q21.31", "601,527", "Midline facial cleft, hypertelorism, broad nasal tip, frontonasal encephalocele", "613,456", "Mouse, zebrafis"],
    ["Gorlin syndrome", "PTCH1", "9q22.32", "601,309", "CLP, basal cell carcinoma, odontogenic keratocysts, palmar and plantar pits, skeletal abnormalities, macrocephaly, calcification of the falx cerebri, medulloblastoma, eye abnormalities", "109,400", "Mouse, zebrafis"],
    ["Kalmann syndrome", "FGFR1", "8p11.23", "136,350", "CLP, hypogonadotropic hypogonadism, hypo- or anosmia, cryptorchidism, primary amenorrhea, genitourinary malformation, skeletal anomalies", "147,950", "Mouse, zebrafis"],
    ["Pätau syndrome", "Trisomy 13", "/", "/", "CLP, microcephaly, micrognathia, eye abnormalities, polydactyly, congenital heart defects, brain malformations, genitourinary malformations, intellectual disabilities", "/", ""],
    ["Edwards syndrome", "Trisomy 18", "/", "/", "CLP, growth retardation, microcephaly, micrognathia, ear abnormalities, hand abnormalities, rocker-bottom feet, congenital heart defect, developmental delay, intellectual disability", "/", "Mouse, zebrafis"],
    ["Stickler syndrome", "COL2A1<br>COL11A1", "12q13.11<br>1p21.1", "120,140<br>120,280", "CLP, ocular abnormalities, hearing loss, midfacial hypoplasia, skeletal abnormalities", "108,300<br>604,841", "Mouse, zebrafis"],
    ["Treacher Collins syndrome", "TCOF1<br>POLR1D<br>POLR1C<br>POLR1B", "5q32-q33.1<br>13q12.2<br>6p21.1<br>2q14.1", "606,847<br>613,715<br>610,060<br>602,000", "CLP, malar hypoplasia, micrognathia, down-slanting palpebral fissure, eye and ear abnormalities", "154,500<br>613,717<br>248,390<br>618,939", "Mouse, zebrafis"],
    ["Van der Woude syndrome", "IRF6", "1q32.2", "607,199", "CLP, lip pits, dental abnormalities", "119,300", ""]],
    "<sup>a</sup> Most important features of the respective phenotype are listed. For more information, please visit www.omim.org.<br><sup>b</sup> Here, we focused on mouse and zebrafish genetic models for the respective conditions. For information on other animal models, please visit http://v1.marrvel.org.")

JT291 = _tbl("Table 29.1. Risk of familial recurrence in cleft lip with or without cleft palate.", ["Risk of Familial Recurrence", "Percent"], [
    ["One affected parent", "3-5"], ["One affected child", "4"], ["Two affected children", "9"], ["Affected parent and affected child", "17"],
    ["Monozygotic twins", "40-50"], ["Dizygotic twins", "5"], ["Affected niece or nephew", "1"], ["Affected cousin", "0.5"]])

JT292 = _tbl("Table 29.2. Cleft lip repair.", ["Procedure", "Age"], [
    ["Presurgical orthopedics", "1 week-3 months"], ["Cleft lip repair", "3-6 months"],
    ["Tympanostomy tubes", "Coordinated with lip or palate repair or as needed based on ENT assessment"],
    ["Palatoplasty", "9-18 months"], ["Speech evaluation", "3-4 years"], ["Velopharyngeal insufficiency workup and surgery", "4-6 years"],
    ["Tip rhinoplasty", "6-9 years"], ["Phase I orthodontics", "6-9 years"], ["Alveolar bone grafting", "6-9 years"],
    ["Nasal reconstruction", "12-18 years"], ["Phase II orthodontics", "14-18 years"],
    ["Orthognathic surgery", "Completion of mandibular growth (14-18 years)"], ["Final touchup surgery", "Early adulthood"]])

JT293 = _tbl("Table 29.3. Comparison of modified Manchester and Millard repairs for bilateral cleft lips.", ["", "Modified Manchester", "Millard"], [
    ["Central vermilion", "Reconstructed from prolabium", "Reconstructed from lateral lip elements"],
    ["Lateral prolabium", "Discarded", "Banked as forked flaps"],
    ["Orbicularis", "Not reconstructed", "Reconstructed in repair"]])

RT71 = _tbl("Review of PRS Table 7.1. Incidence of cleft lip/palate in differing ethnic groups.", ["Ethnicity", "Incidence per 1000 Births"], [
    ["Amerindian", "3.6"], ["Japanese", "2.1"], ["Chinese", "1.7"], ["White", "1.0"], ["African-American", "0.3"]])

RT72 = _tbl("Review of PRS Table 7.2. Surgical protocol.", ["Age", "Procedure"], [
    ["3 months", "Primary cleft lip and nose"], ["8 months", "Two-flap palatoplasty"], ["5 years (35%)", "Secondary minor lip-nose"],
    ["7-9 years (100%)", "Cancellous iliac bone graft to alveolar cleft"], ["7 years (full growth)", "Distraction osteogenesis &gt; 12 mm, occlusal class III"],
    ["Full growth (25%-30%)", "Orthognathic surgery"], ["12-18 years", "Rhinoplasty; other secondary soft tissue"]])

PT1 = _tbl("PRS Essentials Table 1. Risk of CL +/- P, or CP.", ["", "Affected Relatives", "Predicted Outcomes"], [
    ["<i><b>CL +/- P</b></i>", "", ""], ["", "One sibling", "= 4%"], ["", "One Parent", "= 4%"], ["", "Sibling and a Parent", "= 16%"],
    ["<i><b>CP</b></i>", "", ""], ["", "One sibling", "= 2-4%"], ["", "One Parent", "= 2-4%"], ["", "Sibling and a Parent", "= 15%"]],
    "Note if congenital lip pits are present, inheritance is autosomal dominant with variable penetrance (Van der Woude’s Syndrome)")

# ---------------------------------------------------------------- figures
K = {}
def _fig(cap, file, w=450): return f'{cap}<br><img src="{file}" style="width: {w}px;">'
def _k(key, col, cap, file, w=450, tags=()): K[key] = (col, _fig(cap, file, w), file, list(tags))
def _t(key, col, html, ident, tags=()): K[key] = (col, html, ident, list(tags))

# Grabb 22 (22.1, 22.6, 22.16, 22.18 are in the user's media under their 2026-10-04 names; 22.2, 22.3, 22.4 under the names of the pasted screenshots)
_G = {
 "G1": ("Figure 22.1. Surface anatomy of the lip. 1, columellar-labial junction; 2, philtral dimple; 3, philtral ridges; 4, high points of Cupid’s bow; 5, low point of Cupid’s bow; 6, white roll; 7, vermilion-cutaneous junction; 8, free margin; and 9, median tubercle.", "GrabbSmith9_ch22_fig22.1.png", 360),
 "G2": ("Figure 22.2. Orbicularis oris muscle anatomy in unilateral CL/P.", "Grabb.Smith.9th II copy-d392f6ac8316f81aa00fd262a521fa09d85be8e5.png", 381),
 "G3": ("Figure 22.3. Nasal cartilage anatomy in unilateral CL/P.", "Grabb.Smith.9th II copy-691c116f14ec974abed03c4889c64432aa57c421.png", 500),
 "G4": ("Figure 22.4. Palate anatomy. Left: Normal. Right: CP (Veau II).", "Grabb.Smith.9th II copy-fbfdba8f16075bd8c02ccc2a0970beabce8c7805.png", 500),
 "G5": ("Figure 22.5. CL spectrum. A. Unilateral complete, B. unilateral incomplete, C. unilateral minor form (disruption of free margin of lip with 3- to 5-mm elevation of Cupid’s bow peak), D. unilateral microform (disruption of free margin of lip with &lt;3 mm elevation of Cupid’s bow peak), E. unilateral mini-microform (notch of vermilion-cutaneous junction without elevation of Cupid’s bow peak), F. bilateral complete with protuberant premaxilla, G. bilateral complete, H. bilateral asymmetric (right complete, left incomplete), I. bilateral incomplete, J. bilateral asymmetric (right microform, left incomplete).", "GrabbSmith9_ch022_fig22.5.png", 550),
 "G6": ("Figure 22.6. Veau classification of cleft palate.", "GrabbSmith9_ch22_fig22.6.png", 600),
 "G7": ("Figure 22.7. Examples of cleft spectrum and respective Kernahan and LAHSHAL classification. A. Unilateral incomplete CL with notched alveolus and intact palate; B. bilateral complete CL with asymmetric cleft alveolus (right complete, left incomplete) and complete CP (Veau IV); C. cleft soft palate.", "GrabbSmith9_ch022_fig22.7.png", 500),
 "G8": ("Figure 22.8. Unilateral NAM.", "GrabbSmith9_ch022_fig22.8.png", 350),
 "G9": ("Figure 22.9. Latham-type appliance. A. Unilateral appliance. B. Intraoral view of appliance in situ as reflected by a mirror. C. Extraoral view of appliance with DynaCleft nasal elevator in place.", "GrabbSmith9_ch022_fig22.9.png", 550),
 "G10": ("Figure 22.10. Nasolabial adhesion. Left: Infant with right unilateral CL/P. Right: Following nasolabial adhesion.", "GrabbSmith9_ch022_fig22.10.png", 450),
 "G11": ("Figure 22.11. CL repairs. A. Rose-Thompson. B. LeMesurier. C. Randall-Tennison. D. Millard.", "GrabbSmith9_ch022_fig22.11.png", 600),
 "G12": ("Figure 22.12. Mohler repair. Above and center: Complete CL markings using Mohler-Cutting modification of rotation advancement repair following Latham-type PSIO and DynaCleft nasal elevator. Below: age 5 years.", "GrabbSmith9_ch022_fig22.12.png", 250),
 "G13": ("Figure 22.13. Mulliken repair. Above and center: Incomplete CL markings using Mulliken modification of rotation advancement repair. Below: age 6 years.", "GrabbSmith9_ch022_fig22.13.png", 250),
 "G14": ("Figure 22.14. Fisher repair. Top and center: Anatomic points and surgical markings. Bottom: Immediate postoperative result.", "GrabbSmith9_ch022_fig22.14.png", 300),
 "G15": ("Figure 22.15. Mulliken bilateral CL repair. A. Anthropometric landmarks and markings. B. Flanking flaps de-epithelialized and philtral flap elevated. C. Prolabial mucosa trimmed and inset for labial sulcus. D. Lateral flaps mobilized in supraperiosteal plane and orbicularis muscle dissected. E. Gingivoperiosteoplasty and closure of labial sulcus. F. Orbicularis repaired and secured to anterior nasal spine. G. Bilateral nostril rim incisions. H. Exposure of lower lateral cartilages and placement of suspension sutures. I. Final closure.", "GrabbSmith9_ch022_fig22.15.png", 550),
 "G16": ("Figure 22.16. Hard palate repair techniques. A. Von Langenbeck bipedicled palatoplasty. B. Veau-Wardill-Kilner V-Y pushback palatoplasty. C. Bardach two-flap palatoplasty.", "GrabbSmith9_ch22_fig22.16.png", 560),
 "G17": ("Figure 22.17. Intravelar veloplasty (IVVP). A. Two-flap palatoplasty with dissection and end-to-end repair of soft palate musculature. B. Oral closure, indicating position of the IVVP.", "GrabbSmith9_ch022_fig22.17.png", 550),
 "G18": ("Figure 22.18. Furlow double-opposing Z-plasty.", "GrabbSmith9_ch22_fig22.18.png", 600),
 "G19": ("Figure 22.19. Buccal myomucosal flaps. Left: Wide cleft with 20-mm gap at posterior hard palate. Center: Short soft palate; neither hemi-uvula reaches posterior pharynx. Right: After intravelar veloplasty, with right buccal myomucosal flap augmenting nasal lining and left flap interposed between oral mucosa of soft palate and mucoperiosteum of hard palate.", "GrabbSmith9_ch022_fig22.19.png", 600)}
for _kk, (_c, _f, _w) in _G.items(): _k(_kk, "g", _c, _f, _w)

# Grabb 23 (cited [Grabb Ch. 23]; the note gets the Grabb 23 tag)
_H = {
 "H1": ("Figure 23.1. Neural crest cell development during gastrulation and neurulation.", "GrabbSmith9_ch023_fig23.1.png", 600),
 "H2": ("Figure 23.2. Development of the vertebrate face is facilitated by the fusion of the facial prominences: Frontonasal prominence (FNP), bilateral maxillary prominences (MXP), and bilateral mandibular prominences (MNP). The FNP contributes to the forehead, middle of the nose, philtrum, and primary palate as well as the lateral nasal prominences (LNP), which form the nasal alae. The MXP contribute to the sides of the face, the lip, and the secondary palate. The MNP give rise to the lower jaw.", "GrabbSmith9_ch023_fig23.2.png", 400),
 "H3": ("Figure 23.3. A. Development of the human face at 6, 8, and 10 weeks: Frontonasal prominence including the medial nasal prominence (MNP) and lateral nasal prominence (LNP) (green), maxillary prominence (blue), and mandibular prominence (yellow).", "GrabbSmith9_ch023_fig23.3.png", 450),
 "H4": ("Figure 23.4. Fate of pharyngeal arch cartilage.", "GrabbSmith9_ch023_fig23.4.png", 350),
 "H5": ("Figure 23.5. Formation of the primary and secondary palate in a human embryo at 6, 8, and 10 weeks: The primary palate forms from the intermaxillary segment, while the secondary palate develops as palatal shelves from the maxillary prominence that elevate and fuse at the midline, facilitated by the downward displacement of the tongue, thus separating the oral and nasal cavities.", "GrabbSmith9_ch023_fig23.5.png", 400),
 "H6": ("Figure 23.6. Clinical classification of cleft lip and Veau classification of cleft palate. Veau I cleft of the soft palate. Veau II cleft of soft and hard palates. Veau III unilateral cleft palate. Veau IV bilateral cleft palate.", "GrabbSmith9_ch023_fig23.6.png", 500)}
for _kk, (_c, _f, _w) in _H.items(): _k(_kk, "g", _c, _f, _w, [TG23])

# Janis 29 to 31
_J = {
 "J291": ("Figure 29.1. A, 5-week embryo. B, 6-week embryo. The frontonasal and medial nasal prominences fuse to form the intermaxillary segment. Failure of these structures to fuse results in cleft lip deformity.", "Janis_ch029_fig29.1.png", 500, TJ29),
 "J292": ("Figure 29.2. Unilateral cleft nasal deformity. A, Nasal tip deviated. B, Alar cartilage displaced caudally. C, Angle between medial and lateral crura more obtuse. D, Buckling in the lateral crura. E, Flattened alar facial angle. F, Widened nostril floor. G, Columella and anterior caudal septal border deviated.", "Janis_ch029_fig29.2.png", 350, TJ29),
 "J293": ("Figure 29.3. A, Preoperative markings for a unilateral rotation-advancement cleft lip repair. B, Postoperative repair after a unilateral rotation-advancement cleft lip repair.", "Janis_ch029_fig29.3.png", 450, TJ29),
 "J294": ("Figure 29.4. A, Preoperative markings for Fisher method of cleft lip repair. B, Postoperative repair after a Fisher cleft lip repair.", "Janis_ch029_fig29.4.png", 300, TJ29),
 "J295": ("Figure 29.5. Tajima suture.", "Janis_ch029_fig29.5.png", 350, TJ29),
 "J296": ("Figure 29.6. McComb suture.", "Janis_ch029_fig29.6.png", 350, TJ29),
 "J297": ("Figure 29.7. A, Preoperative markings for bilateral complete cleft lip repair. B, Postoperative repair after a bilateral complete cleft lip and nasal deformity.", "Janis_ch029_fig29.7.png", 450, TJ29),
 "J301": ("Figure 30.1. Anatomy of the normal palate.", "Janis_ch030_fig30.1.png", 500, TJ30),
 "J302": ("Figure 30.2. Anatomy of the cleft palate.", "Janis_ch030_fig30.2.png", 450, TJ30),
 "J303": ("Figure 30.3. Smith’s modification of the Kernahan striped-Y classification. Boxes are shaded to indicate the extent of the cleft. The circle represents the incisive foramen. All right-sided clefts are designated by numerals without prime and left-sided clefts are designated by numerals with prime.", "Janis_ch030_fig30.3.png", 350, TJ30),
 "J304": ("Figure 30.4. Furlow’s double opposing Z-plasty palatoplasty technique.", "Janis_ch030_fig30.4.png", 450, TJ30),
 "J305": ("Figure 30.5. Von Langenbeck palatoplasty.", "Janis_ch030_fig30.5.png", 400, TJ30),
 "J306": ("Figure 30.6. V-Y pushback palatoplasty (Veau-Wardill-Kilner).", "Janis_ch030_fig30.6.png", 400, TJ30),
 "J307": ("Figure 30.7. Two-flap palatoplasty.", "Janis_ch030_fig30.7.png", 400, TJ30),
 "J308": ("Figure 30.8. Bilateral, superiorly based vomer flaps.", "Janis_ch030_fig30.8.png", 450, TJ30),
 "J311": ("Figure 31.1. Sagittal view of the normal adult palate showing the relationships of the levator palatini, the uvula, and the palatoglossus and palatopharyngeus muscles within and beyond the palate.", "Janis_ch031_fig31.1.png", 450, TJ31),
 "J312": ("Figure 31.2. Bird’s-eye view of the velopharynx illustrating directional movements of the representative closure.", "Janis_ch031_fig31.2.png", 300, TJ31),
 "J313": ("Figure 31.3. Sphincter pharyngoplasty. A, A catheter is passed transnasally and attached to the uvula. B, Proposed incisions (dashed lines) are shown. C, Both tonsillar pillar flaps are elevated. D, Palatopharyngeal flaps are rotated through 90 degrees. They are ready for attachment to the posterior pharyngeal wall. E, Completed sphincter pharyngoplasty.", "Janis_ch031_fig31.3.png", 500, TJ31),
 "J314": ("Figure 31.4. Posterior pharyngeal flap.", "Janis_ch031_fig31.4.png", 500, TJ31)}
for _kk, (_c, _f, _w, _tg) in _J.items(): _k(_kk, "j", _c, _f, _w, [_tg])

# Michigan 25, 26
_M = {
 "M251": ("Figure 25-1. The spectrum of cleft lip—A: microform unilateral cleft lip; B: incomplete unilateral cleft lip; C: complete unilateral cleft lip; D: incomplete bilateral cleft lip; and E: complete bilateral cleft lip with “flyaway” premaxilla; F: right complete cleft and left incomplete cleft lip.", "Michigan_ch025_fig25.1.png", 500, TM25),
 "M252": ("Figure 25-2. The cleft nasal deformity. The lower lateral cartilage on the cleft side is abnormally shaped and improperly positioned. Numbers 1 and 7, hypoplastic, flattened alar dome on the affected side; 2, lack of upper lateral cartilage overlap of lower lateral cartilage; 3, subluxed lower lateral cartilage with alar base displaced cephalad and posteriorly; 4, hypoplastic bony foundation (maxilla); 5, the caudal septum is pulled toward the noncleft side; and 6, flattening of the nasal bones.", "Michigan_ch025_fig25.2.png", 300, TM25),
 "M253": ("Figure 25-3. Example of surgical repairs of the unilateral and bilateral cleft lip deformities. A: Preoperative markings for the unilateral lip repair. B: Postoperative result for unilateral lip repair. C: Preoperative markings for the bilateral lip repair. D: Postoperative result for bilateral lip repair.", "Michigan_ch025_fig25.3.png", 450, TM25),
 "M254": ("Figure 25-4. Unilateral cleft lip deformity, with preoperative markings for (Millard) repair. (A, Advancement flap; R, Rotation flap)", "Michigan_ch025_fig25.4.png", 450, TM25),
 "M255": ("Figure 25-5. Unilateral cleft lip Fisher repair. The height of the greater lip segment is measured from white roll to the apex of philtral column “a.” The height of the lesser lip segment is similarly measured “b.” The difference between “a” and “b” is made up with a triangle from the cleft lip element “c.” Because of the Rose–Thomson effect, 1 mm is subtracted from triangle “c.”", "Michigan_ch025_fig25.5.png", 300, TM25),
 "M256": ("Figure 25-6. Bilateral cleft lip deformity, with preoperative markings.", "Michigan_ch025_fig25.6.png", 400, TM25),
 "M261": ("Figure 26-1. Anatomy of the hard palate. A: Normal palatal anatomy with all soft tissue removed. B: Palatal anatomy with anterior (hard) palate soft tissue removed. C: Palatal anatomy with soft tissue intact, depicting neurovascular supply to palatal muscles and to mucosa.", "Michigan_ch026_fig26.1.png", 450, TM26),
 "M262": ("Figure 26-2. Normal palate muscle anatomy. Views of the palatal muscles and their interaction with the pharyngeal constrictors as shown from (A) inferior and (B) posterior views.", "Michigan_ch026_fig26.2.png", 500, TM26),
 "M263": ("Figure 26-3. Von Langenbeck palatoplasty. A: Preoperative appearance of bilateral cleft palate, surgeons view. Incisions are planned along the cleft margins and in the vomerine mucosa (midline). Lateral relaxing incisions are also shown. The dotted lines anteriorly would be incised to convert this bipedicled technique to a unipedicled island flap (Bardach) repair. In the soft palate, a straight-line repair (IVV) is planned. B: Appearance of palate after closure of oral mucosa, muscle, and nasal mucosa.", "Michigan_ch026_fig26.3.png", 400, TM26),
 "M264": ("Figure 26-4. Furlow double-opposing Z-plasty. A: Preoperative appearance of unilateral cleft palate, surgeons view. The hamulus (white circle) has been marked bilaterally so as to design the Z-plasty incisions. Recall that the left Z-plasty flap is the oral myomucosal flap. B: Appearance of palate after closure of the nasal layer including the right-sided myomucosal flap. C: Final appearance of Furlow palatoplasty after closure of the second Z-plasty.", "Michigan_ch026_fig26.4.png", 300, TM26)}
for _kk, (_c, _f, _w, _tg) in _M.items(): _k(_kk, "m", _c, _f, _w, [_tg])

# Review of PRS 7 and PRS Essentials 10 (col 12, book named first)
_R = {
 "R1": ("Prominences of vertebrate face. Frontonasal prominence (FNP), which contributes to forehead, middle of the nose, philtrum, and primary palate; maxillary prominence (MXP), which contributes to sides of the face, lip, and secondary palate; lateral nasal prominence (LNP), which forms sides of the nose; and mandibular prominence (MNP), which produces the lower jaw.", 400),
 "R2": ("Bilateral cleft nose deformity involves bilateral displacement and distortion of osseocartilaginous skeleton of the nose. Shortened columella plays a prominent role in bilateral deformity and must be lengthened in subsequent procedures.", 400),
 "R3": ("(A) Normal anatomy: levator veli palatini muscle can be seen forming a sling across soft palate; tensor veli palatini is shown coming around hamulus to fuse with levator. (B) Cleft palate: muscles are seen running more or less parallel with cleft margin.", 550),
 "R4": ("Kernahan’s classification of clefts allows for standardized reporting of severity of both cleft lip and palate.", 300),
 "R5": ("Veau classification system. (A) Veau I cleft of soft palate. (B) Veau II cleft of soft and hard palates. (C) Veau III unilateral cleft. (D) Veau IV bilateral cleft.", 450),
 "R6": ("The key aspects of cleft nose deformity involve abnormalities of osseocartilaginous skeleton.", 550),
 "R7": ("Preoperative markings.", 400), "R8": ("Preoperative incisions (dotted lines).", 400),
 "R9": ("Markings for synchronous repair of bilateral cleft lip and nasal deformity (white circles).", 400),
 "R10": ("Using cautery Colorado needle dissection in preperiosteal plane for additional exposure.", 400),
 "R11": ("Furlow double-opposing Z-plasty. (A) Oral flap design shown with posteriorly based flap on left side. (B) Left-sided oral flap is raised with levator muscle, the right-sided flap above muscle. Reverse pattern is planned for oral side. Vomer flap is shown closing nasal mucosa anteriorly. (C) Nasal flaps transposed and anterior oral mucosa closed. (D) Final appearance after transposition of oral flaps.", 450),
 "R12": ("Two-flap palatoplasty. (A) Incisions similar to von Langenbeck repair but they meet cleft margin just behind alveolar ridge. (B) Mucoperiosteal flaps developed on both sides with preservation of greater palatine vessels. (C) Levator veli palatini muscle is freed from posterior border of hard palate and sutured across midline. (D) Final closure.", 450),
 "R13": ("von Langenbeck repair. (A) Relaxing incisions made behind the alveolar ridge, creating bilateral bipedicle flaps for midline closure. Greater palatine vessels must be preserved. (B) Cleft margins incised in a manner to leave adequate nasal mucosa for complete closure. (C) Closure of nasal mucosa and muscle repair. (D) Final appearance.", 450),
 "R14": ("(A) Buccal mucosal flap. Kaplan advocated use of this flap to elongate nasal mucosa. (B) Flap transposed into nasal surface. In some situations, bilateral flaps can be used with second flap lining oral surface.", 550),
 "R15": ("Buccal tissue can be harvested via axial pattern flap based off facial artery. FAMM, facial artery myomucosal.", 500),
 "R16": ("The tongue offers another regional option for palatal fistula repair.", 250),
 "R17": ("Posterior pharyngeal flap.", 550), "R18": ("Sphincter pharyngoplasty.", 550),
 "R19": ("Cephalometric radiograph identifies skeletal landmarks used in determining lines and angles that reflect facial development.", 500),
 "R20": ("Angle’s classification may be used to describe the anterior-posterior relationship of maxillary and mandibular dental arches. In class III relationship, the mesial buccal cusp of upper first molar articulates between the first and second mandibular molar teeth; mandible is said to be prognathic (more anterior) when compared with maxilla.", 550),
 "R21": ("LeFort I osteotomies demonstrating maxillary advancement, impaction, setback, and multipiece LeFort.", 550),
 "R22": ("Mandibular sagittal split osteotomies demonstrating mandibular advancement (middle) and setback (bottom).", 250),
 "R23": ("Tessier classification of craniofacial clefts.", 350)}
for _kk, (_c, _w) in _R.items():
    _n = _kk[1:]
    _k(_kk, "a", f"Review of PRS Figure 7.{_n}. {_c}", f"ReviewPRS_ch007_fig7.{_n}.png", _w, [TR7])
_k("P1", "a", "PRS Essentials Figure 1. Basic anatomy of the palate.", "PRSEssentials_ch010_fig1.png", 400, [TP10])
_k("P2", "a", "PRS Essentials Figure 2. Classification of lip clefts.", "PRSEssentials_ch010_fig2.png", 450, [TP10])
_k("P3", "a", "PRS Essentials Figure 3. Classification of isolated cleft palates, and combination cleft lip and palates.", "PRSEssentials_ch010_fig3.png", 400, [TP10])

# generated diagrams
_k("GENRS", "a", "Diagram (generated from Grabb Ch. 23). Robin sequence: micrognathia, glossoptosis, and airway obstruction.", "Gen_ch022_robin_sequence.png", 400, [GENT, TG23])
_k("GENTEAM", "a", "Diagram (generated from ASPS in-service rationale). Minimum core and required access of an ACPA-accredited cleft team.", "Gen_ch022_acpa_team.png", 450, [GENT])

# tables as keys (identity = the caption text, which the index reads)
_t("GT221", "g", GT221, "<b>Table 22.1.")
_t("HT231", "g", HT231, "<b>Table 23.1.", [TG23])
_t("HT232", "g", HT232, "<b>Table 23.2.", [TG23])
_t("JT291", "j", JT291, "<b>Table 29.1.", [TJ29])
_t("JT292", "j", JT292, "<b>Table 29.2.", [TJ29])
_t("JT293", "j", JT293, "<b>Table 29.3.", [TJ29])
_t("RT71", "a", RT71, "Review of PRS Table 7.1.", [TR7])
_t("RT72", "a", RT72, "Review of PRS Table 7.2.", [TR7])
_t("PT1", "a", PT1, "PRS Essentials Table 1.", [TP10])
