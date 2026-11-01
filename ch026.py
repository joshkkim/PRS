import sys, os; sys.path.insert(0, os.path.expanduser("~/mnt/Anki/_ClaudeProject/scripts")); import upd
SOURCES = ["Grabb ch26", "ISE Craniofacial deck (2010-2024), craniosynostosis and plagiocephaly items", "Hoppe in-service review: Craniofacial"]
G = " [Grabb Ch. 26]"; I = " [ASPS in-service rationale]"; H = " [Hoppe in-service review]"
XT = {}
BR = "!!PSU::Board.Recall::Craniosynostosis"
def fig(n, cap, w=560): return f'Figure {n}. {cap}<br><img src="GrabbSmith9_ch26_fig{n}.png" style="width: {w}px;">'
F2 = fig("26.2", "Illustration of Virchow law in the different single-suture craniosynostoses.", 600)
F16 = fig("26.16", "Clinical appearance of left unilateral coronal craniosynostosis.", 520)
F24 = fig("26.24", "Assessment of deformational head flattening using cephalic index, cranial vault asymmetry, and cranial vault asymmetry index.", 600)

NEW = [
# ---------------- general
dict(t="About {{c1::85%}} of total cranial growth is achieved by 3 years of age.",
     g="Cranial growth starts at week 3 of embryonic gestation and continues postnatally, with 85% of total growth achieved by 3 years of age."+G),
dict(t="The cranial vault forms by {{c1::intramembranous}} ossification and the cranial base by {{c2::endochondral}} ossification.",
     g="Intramembranous ossification leads to the direct formation of cranial vault without a cartilaginous intermediate (Table 26.1). Cranial base: endochondral, 8-12 gestational wk."+G),
dict(t="About {{c1::85%}} of single-suture craniosynostosis is nonsyndromic, whereas about 75% of multisuture cases are syndromic.",
     g="Most patients (~85%) with single-suture craniosynostosis generally have no identifiable associated syndrome. Per contra, most patients (~75%) with two or more fused sutures have an associated syndromic diagnosis."+G),
dict(t="Secondary craniosynostosis occurs in nearly {{c1::50%}} of patients after ventriculoperitoneal shunting.", x="also seen with rickets and sickle cell disease",
     g="Patients with rickets have an incidence of craniosynostosis ranging from 12% to 46%. In sickle cell disease, craniosynostosis has a prevalence of nearly 20%, primarily affecting the sagittal suture. Secondary suture fusion has also been found in nearly 50% of patients who undergo ventriculoperitoneal shunt."+G,
     a="Ventriculoperitoneal (VP) shunts may induce a secondary craniosynostosis if over-shunting occurs."+I),
dict(t="Elevated intracranial pressure occurs in about {{c1::42%}} of multisuture and up to {{c2::13%}} of single-suture craniosynostosis.",
     g="Marchac and Renier measured the ICP in 121 patients with craniosynostosis with an epidural sensor. They detected increased ICP in 42% and up to 13% of patients with multiple-suture and single-suture involvement, respectively."+G, tags=[BR]),
dict(t="The standard for diagnosing craniosynostosis is {{c1::physical examination}}, with CT used for confirmation and planning.",
     g="Physical examination remains the standard for diagnosing craniosynostosis. Head CT and three-dimensional CT are considered the best modalities for visualizing cranial sutures, diagnosing craniosynostosis, surgical planning, and growth assessment."+G),
dict(t="Intracranial pressure above {{c1::20}} mm Hg on direct monitoring is an absolute indication for cranial expansion.",
     g="Significant elevations (>20 mm Hg) are an absolute indication of intracranial expansion. Nevertheless, interpreting the significance of borderline pressure elevations (15-20 mm Hg) has been more problematic."+G),
dict(t="Papilledema has {{c1::98%}} specificity for elevated intracranial pressure but limited sensitivity in children under 8 years.",
     g="In fundoscopy, papilledema is a key finding. When present, it has a 98% specificity for ICP. However, it has limited sensitivity in children under 8 years of age."+G),
dict(t="Endocortical scalloping of the skull from chronically raised intracranial pressure is called a {{c1::copper beaten}} skull.", x="a late finding",
     g="This latter finding has been termed the “copper beaten” skull and can be visualized on both conventional radiography and CT. It is a late finding caused by pressure remodeling of the inner table of the skull by the brain."+G),
# ---------------- treatment
dict(t="Endoscopic suturectomy with helmet therapy is best performed before {{c1::3 to 4}} months of age because it relies on rapid brain growth.", x="[GRABB: usually under 3 months; ISE: 2 to 4 months]",
     g="Endoscopic suturectomy with postoperative helmet therapy relies on rapid brain expansion to correct the cranial shape, and consequently, this technique is best limited to young infants (usually <3 months of age). The orthotic is worn for 4 to 6 months."+G,
     a="ES + HT is most effective when performed under 4 months of age because the correction depends solely on cranial expansion, while spring-mediated distraction is typically done in older infants (4 to 8 months of age)."+I, tags=[BR]),
dict(t="Spring-mediated cranial distraction does not depend on brain growth and is effective up to about {{c1::8}} months of age.", x="a second minor procedure removes the springs",
     g="In contrast, spring-mediated distraction does not depend on brain growth and has a wider window of effectiveness (eg, up to 8 months). A second minor procedure is required to remove the spring."+G,
     a="Rather, two to three stainless steel springs are placed between the now separated parietal bones that are widened over time as the springs expand. These springs need to be removed around 4 months later in a short second operation."+I),
dict(t="The only viable option for craniosynostosis in infants older than 6 months is {{c1::open cranial vault remodeling}}.",
     g="Open cranial remodeling techniques remain the standard in most craniofacial centers worldwide and are the only viable option for infants over 6 months of age."+G, tags=[BR]),
dict(t="Calvarial defects are unlikely to ossify spontaneously in infants older than {{c1::6 to 7}} months.", x="covered with particulate bone graft",
     g="While these defects may ossify completely in young infants, large defects or defects created in infants older than 6 to 7 months are unlikely to do so. We routinely harvest and place particulate bone over these areas to ensure that these defects ossify."+G),
dict(t="The craniosynostosis most amenable to endoscopic suturectomy is {{c1::sagittal}} synostosis.",
     a="Sagittal synostosis most amenable to endoscopic suturectomy."+H+"<br>Patients with sagittal synostosis may undergo an endoscopic correction that entails a synostectomy of the fused suture and additional bone, microfracturing of the parietal bones, and postoperative orthotic use. The ideal time frame is between 2 to 4 months of age."+I, tags=[BR]),
dict(t="Venous air embolism during cranial vault surgery is monitored with {{c1::precordial Doppler}} and end-tidal carbon dioxide.",
     g="Air embolus has been documented in children undergoing cranial procedures and may occur in any operative position, including supine. The placement of precordial Doppler monitors and end-tidal CO2 monitors to ascertain the entrainment of air into the venous system is recommended."+G),
dict(t="Blood loss in open cranial vault remodeling is greatest during completion of the {{c1::osteotomies}}.",
     g="Blood loss occurs continuously during open cranial vault procedures but is most substantial during the completion of the osteotomies. Bleeding is the direct or indirect cause of most complications."+G),
# ---------------- sagittal
dict(t="Sagittal synostosis accounts for {{c1::40% to 55%}} of craniosynostosis and has a male to female ratio of {{c2::4:1}}.",
     g="The sagittal suture is the most likely to fuse prematurely and comprises 40% to 55% of all forms of craniosynostosis. The male to female incidence ratio is 4:1."+G+"<br>"+F2, tags=[BR]),
dict(t="Familial sagittal synostosis is most commonly associated with mutations in {{c1::SMAD6}}.",
     g="Isolated sagittal synostosis is rarely associated with a syndrome or genetic mutation. However, familial examples have been most commonly associated with SMAD6 mutations, BMP upregulation, and, in less proportion, mutations in TWIST1, TCF12, ERF, and MSX2."+G),
dict(t="In sagittal synostosis, the frontal bossing {{c1::corrects naturally}} with growth and does not need to be set back.",
     g="Frontal bossing has been shown to correct naturally with growth and, thus, does not require setback or manipulation."+G),
# ---------------- metopic
dict(t="A fused metopic suture on CT is abnormal only when accompanied by {{c1::trigonocephaly}}, since the suture normally closes in infancy.", x="an isolated metopic ridge is observed",
     g="Unlike other cranial sutures, radiographic evidence of a fused metopic suture in infancy or early childhood is not per se abnormal. Instead, the phenotype (ie, the extent of the forehead and superior orbital narrowing) defines whether a radiographically closed metopic suture is considered craniosynostosis."+G,
     a="This patient has a metopic ridge and would not be correctly classified as having the phenotype associated with pathologic metopic closure—trigonocephaly. Consequently, observation is the only correct answer."+I, tags=[BR]),
dict(t="Metopic synostosis is associated with the orbital finding of {{c1::hypotelorism}}.", x="with upslanting palpebral fissures and strabismus",
     g="Patients often have hypotelorism, strabismus, and up-slanting palpebral fissures (sometimes referred to as the trigonocephalic “sequence”)."+G+"<br>"+F2,
     a="Trigonocephaly may be associated with hypotelorism, also with abnormalities of corpus callosum."+H, tags=[BR]),
dict(t="About {{c1::28%}} of patients with metopic craniosynostosis have an associated syndrome or chromosomal abnormality.",
     g="Similarly, 28% of patients with metopic craniosynostosis have an associated syndrome or chromosomal deletion/transposition."+G),
dict(t="The standard open operation for trigonocephaly is {{c1::fronto-orbital advancement}}.",
     g="Most craniofacial centers manage trigonocephaly with open fronto-orbital advancement. With the patient in the supine position, the frontal bones and orbital bandeau are removed. The V-shaped bandeau is expanded."+G),
# ---------------- unicoronal
dict(t="In unilateral coronal synostosis the nasal root deviates {{c1::toward}} the fused side and the chin deviates {{c2::away}} from it.",
     g="Specific findings are shortening of the ipsilateral palpebral fissure, superior and posterior displacement of the upper orbital rim and eyebrow, anterior displacement of the malar eminence, and deviation of the nasal root toward the flat frontal bone. The chin point deviates to the contralateral side."+G+"<br>"+F16, tags=[BR]),
dict(t="About {{c1::25%}} of unilateral coronal synostosis has a molecular diagnosis, most commonly {{c2::Muenke}} syndrome.", x="FGFR3 Pro250Arg",
     g="Twenty-five percent of patients have an associated molecular/syndromic diagnosis, the most common being FGFR3 Pro250Arg (Muenke syndrome), followed by FGFR2, TWIST (Saethre-Chotzen syndrome), and EFNB1 (craniofrontonasal malformation)."+G, tags=[BR]),
dict(t="Unilateral coronal synostosis causes strabismus with ocular torticollis in nearly {{c1::80%}} of patients.", x="head tilt to the contralateral side",
     g="Patients with unilateral coronal synostosis have an elevation of the lesser sphenoid wing (harlequin deformity), resulting in strabismus and ocular torticollis (head tilt to the contralateral side) in nearly 80% of affected patients. In addition, the contralateral orbital roof is depressed, and 55% of patients have astigmatism."+G,
     a="Coronal synostosis may be associated with ipsilateral superior oblique paresis."+H),
dict(t="Early endoscopic treatment of unicoronal synostosis yields {{c1::better}} ophthalmologic outcomes than later fronto-orbital advancement.",
     g="Several studies confirm a lower incidence of ocular torticollis and astigmatism in patients undergoing early endoscopic suturectomy compared with those who had a later fronto-orbital advancement."+G),
# ---------------- lambdoid and deformational
dict(t="The least common single-suture craniosynostosis is {{c1::lambdoid}} synostosis.", x="1% to 5%",
     g="Lambdoid synostosis is the least common form of craniosynostosis (1%-5%) and is characterized by occipital flattening, mastoid bossing, and posterior/inferior displacement of the ear on the side of the fusion."+G+"<br>"+F2,
     a="Lambdoidal synostosis is the least common premature fusion of a suture (2 to 3% of all synostosis cases)."+I),
dict(t="Lambdoid synostosis is distinguished from positional plagiocephaly by ipsilateral {{c1::mastoid bossing}}.", x="with contralateral frontal protuberance and a trapezoid head shape",
     a="Positional plagiocephaly can have ipsilateral forehead protuberance and anterior displacement of the ipsilateral ear. Lambdoid synostosis, on the other hand, is associated with ipsilateral mastoid bossing and protuberance of the contralateral forehead."+I,
     g="Lambdoid synostosis is the least common form of craniosynostosis (1%-5%) and is characterized by occipital flattening, mastoid bossing, and posterior/inferior displacement of the ear on the side of the fusion."+G, tags=[BR]),
dict(t="In deformational plagiocephaly the ipsilateral ear and forehead are displaced {{c1::anteriorly}}, giving a parallelogram head shape.",
     g="The facial asymmetry is often characterized by an anterior (sagittal) shift of the ipsilateral forehead, ear, and cheek. The resultant cranial shape has been described as a “parallelogram”."+G,
     a="This child demonstrates the classic presentation of deformation plagiocephaly with his posterior occiput flattening and compensatory ipsilateral forehead bossing with anterior shifting of his ear on the same side."+I, tags=[BR]),
dict(t="The most common risk factor for deformational plagiocephaly is {{c1::congenital muscular torticollis}}.", x="shortening of the sternocleidomastoid",
     g="All of these risk factors unilaterally impair the infant’s head mobility early in life and are also associated with the development of CMT, which is the most common risk factor for deformational flattening."+G,
     a="Congenital muscular torticollis occurs as a result of sternocleidomastoid shortening, presenting as head tilt and limited range of motion with neck rotation."+I, tags=[BR]),
dict(t="The Back to Sleep campaign began in {{c1::1992}} and was followed by a rise in deformational plagiocephaly.",
     g="In 1992, the American Academy of Pediatrics initiated the “Back to Sleep Campaign” to reduce the incidence of sudden infant death syndrome. One of the unforeseen consequences of the campaign was a rise in deformational cranial flattening and asymmetry."+G),
dict(t="Deformational flattening rarely progresses after {{c1::4}} months of age, when infants gain head control.",
     g="By age 4 to 5 months, most infants will have developed head control, becoming more mobile and avoiding further flattening of the head. Thus, it is rare to see a progression of flattening after 4 months of age (in a term child)."+G),
dict(t="The cephalic index is maximum cranial {{c1::width}} divided by maximum cranial {{c2::length}}.", x="0.9 or above is elevated",
     g="CI is defined as the maximum cranial width divided by the maximum cranial length. Measurements at or above 0.9 are considered elevated and beyond the normal range."+G+"<br>"+F24),
dict(t="A cranial vault asymmetry of {{c1::9}} mm or greater is outside the normal range.", x="difference between the long and short obliques",
     g="CVA is the difference between the long and short obliques in millimeters. A CVA of 9 mm or greater is regarded as outside the normal range."+G+"<br>"+F24),
dict(t="The first-line treatment of deformational plagiocephaly with torticollis in a young infant is {{c1::repositioning and physical therapy}}.",
     g="Traditional recommendations for infants include physical therapy to address cervical muscular contracture and repositioning. Repositioning is only possible in young and immobile infants (less than 4 months of age)."+G,
     a="His head tilt and decreased motion are consistent with torticollis. Initial treatment is stretching and occupational therapy to restore usage and balance of his neck muscles."+I, tags=[BR]),
dict(t="Helmet therapy for deformational plagiocephaly improves {{c1::head shape}} but has no proven functional or developmental benefit.",
     g="There are no convincing studies to demonstrate that helmet therapy improves long-term psychosocial or functional results, either dental or medical, compared with observation alone. Numerous studies support the assertion that helmets improve head asymmetry (CVA) and flattening faster and more decisively than observation alone."+G),
dict(t="Helmet orthosis is indicated for moderate deformational flattening in infants older than {{c1::4}} months.", x="severe deformity at any age",
     g="However, the use of a cranial helmet orthosis is often indicated in patients over 4 months of age with moderate deformities and in severe deformities at any age; helmet therapy can be used after 18 months of age, but treatment is slow and less effective overall."+G),
# ---------------- syndromic genetics from in-service
dict(t="Apert syndrome is caused by mutation of {{c1::FGFR2}} and features bicoronal synostosis with complex {{c2::syndactyly}} of hands and feet.",
     a="Apert syndrome is unique for having bilateral symmetric complex syndactylies involving nearly all digits, of both the hands and feet."+I+"<br>Apert syndrome results from FGFR2 mutations Ser252Trp or Pro253Arg and results in multisuture craniosynostosis."+I, tags=[BR]),
dict(t="Crouzon syndrome is caused by mutation of {{c1::FGFR2}} and has {{c2::normal}} hands and feet.", x="bicoronal synostosis, exorbitism, midface hypoplasia",
     a="Crouzon syndrome is an autosomal dominant disorder associated with an FGFR2 gene mutation. The patient with this syndrome typically has hydrocephalus, elevated intracranial pressure, Chiari I malformation, bicoronal synostosis and brachycephaly, exorbitism, mid-face hypoplasia, anterior open bite, and normal extremities."+I, tags=[BR]),
dict(t="Pfeiffer syndrome features craniosynostosis with broad {{c1::thumbs and great toes}}.", x="FGFR1 or FGFR2",
     a="Pfeiffer syndrome usually has broad thumbs and toes."+I+"<br>Pfeiffer syndrome (characterized by brachycephaly, mild syndactyly, and broad toes and thumbs) is associated with mutations of both FGFR1 and FGFR2."+I, tags=[BR]),
dict(t="Saethre-Chotzen syndrome is caused by mutation of {{c1::TWIST1}} and is distinguished by eyelid {{c2::ptosis}} and a low frontal hairline.",
     a="Saethre-Chotzen syndrome is an autosomal dominant disorder associated with TWIST1 gene mutation. It causes an asymmetrical brachycephaly, bicoronal or unicoronal synostosis, low frontal hairline, ptosis of the eyelids, and a prominent crus of helix."+I,
     g="Patients with Saethre-Chotzen syndrome (TWIST mutation) demonstrate upper eyelid ptosis."+G, tags=[BR]),
dict(t="Carpenter syndrome is autosomal {{c1::recessive}}, caused by {{c2::RAB23}}, with craniosynostosis and preaxial polydactyly.",
     a="This child has Carpenter syndrome. This syndrome is caused by a mutation in the RAB23 gene, which is located on chromosome 6. Carpenter syndrome is inherited in an autosomal recessive manner. In addition to synostosis, symbrachydactyly and preaxial polydactyly are found in patients with Carpenter syndrome."+I),
dict(t="{{c1::Exorbitism}} is globe protrusion from decreased bony orbital volume, as in Apert and Crouzon syndromes.", x="exophthalmos is protrusion from increased orbital soft tissue",
     a="Exorbitism describes bulging of the globe due to decreased volume of the bony orbit, whereas exophthalmos describes protrusion of the globe due to increased orbital soft-tissue contents."+I),
dict(t="Crouzon syndrome with both raised intracranial pressure and sleep apnea is best treated with a {{c1::monobloc}} frontofacial advancement.",
     a="Crouzon-related obstructive sleep apnea and increased intracranial pressure are best treated with frontofacial advancement without adjustment of the orbital width, which is best achieved using the monobloc osteotomy. Le Fort III osteotomy will treat obstructive sleep apnea but will minimally affect increased intracranial pressure."+I),
]

UPD = {
 "x5Zs~sI%wD": dict(add=dict(g=F2, a="Virchow's law states that bone surrounding a prematurely fused suture only grows parallel to the suture, while growth perpendicular to the suture is restricted."+I), tags_add=[BR]),
 "nPG%^b.Nl[": dict(add=dict(g=F2)),
 "nTo#/6R:^m": dict(add=dict(g=F2)),
 "I}vz)csiaw": dict(add=dict(g=F16)),
 "~h9jG**eq": dict(add=dict(a="Harlequin deformity most common in coronal synostosis."+H), tags_add=[BR]),
 "w2T5NC4eI/": dict(add=dict(g="The metopic suture is the first cranial suture to fuse and the only one to fuse in childhood. It begins fusing as early as 3 months of age and is complete in nearly all patients by 9 months of age."+G)),
 "TSc+Pd6GFJ": dict(add=dict(g="The metopic suture is the first cranial suture to fuse and the only one to fuse in childhood. It begins fusing as early as 3 months of age and is complete in nearly all patients by 9 months of age."+G)),
 "9SHrD330wT": dict(add=dict(g="On the more severe end of the spectrum, premature closure of the metopic suture results in a “keel”-shaped deformity termed trigonocephaly."+G)),
 "D@L=ACNwu}": dict(sub=dict(t=("sping-mediated distration", "spring-mediated distraction")), why="spelling: sping-mediated distration"),
}
DUP_OK = []
NOTES = [
 "Text fix: D@L=ACNwu} spelling sping-mediated distration to spring-mediated distraction.",
 "Syndromic craniosynostosis genetics (Apert, Crouzon, Pfeiffer, Saethre-Chotzen, Carpenter, Muenke) were carded here from in-service rationales because the collection has no Grabb chapter 27 cards.",
 "Existing cards on bilateral lambdoid fusion (turricephaly) and combined sagittal and coronal fusion (oxycephaly) were not found verbatim in the Grabb 9e chapter text read for this run; left unchanged, worth a glance.",
 "Hoppe review lists anterior fontanelle closure at 24 months; existing hand card says 9 to 18 months. Left unchanged.",
 "Janis ch26 was not mined in this run.",
]

# ======================= FIGURE RERUN (2026-10-25, Card Instructions U.9): figures and tables only =======================
import re as _re, figrun
SOURCES += ["Figure rerun 2026-10-25: Grabb ch26 figures 26.1 to 26.27 and Table 26.1; Janis ch26 figures and Table 26.1; Michigan ch27 figures and Table 27-1; "
            "Review of PRS ch6 figures 6.1 to 6.9 and Tables 6.1 to 6.3; Neligan V3 ch25.1 to 25.4 figures and Tables 25.1.1 to 25.1.4 and 25.4.1; "
            "Operative Techniques P2-01 to P2-09 and P2-15 (all typed or cropped from the page images and looked at on contact sheets)"]
TJ26 = upd.tag("janis", 26); TM27 = upd.tag("michigan", 27); TR6 = upd.tag("review", 6)
NR = "!!PSU::Needs.Review::Craniosynostosis"
_TB = '<table border="1" cellpadding="3" style="border-collapse:collapse;">'
def _row(cells, th=False):
    return "<tr>" + "".join(c if c.startswith("<t") else (f"<th>{c}</th>" if th else f"<td>{c}</td>") for c in cells) + "</tr>"
def _tbl(cap, head, rows, foot=""):
    return f"<b>{cap}</b><br>" + _TB + (_row(head, True) if head else "") + "".join(_row(r) for r in rows) + "</table>" + (f"<br>{foot}" if foot else "")
def _fig(cap, file, w=450): return f'{cap}<br><img src="{file}" style="width: {w}px;">'
K = {}
def _k(key, col, cap, file, w=450, tags=()): K[key] = (col, _fig(cap, file, w), file, list(tags))
def _e(key, col, html, file, tags=()): K[key] = (col, html, file, list(tags))
def _t(key, col, html, ident, tags=()): K[key] = (col, html, ident, list(tags))

# ---- figures already in the collection (placed by the 2026-10-04 run), propagated by file name
_e("G2", "g", F2, "GrabbSmith9_ch26_fig26.2.png"); _e("G16", "g", F16, "GrabbSmith9_ch26_fig26.16.png"); _e("G24", "g", F24, "GrabbSmith9_ch26_fig26.24.png")

# ---- Grabb 9e chapter 26 (embedded images, contact sheet sheet26_grabb)
_GC = {
 "26.1": "CT images of a normal newborn cranium with widely patent sutures.",
 "26.3": "Classification and causes of craniosynostosis in a prospectively ascertained 13-year cohort.",
 "26.4": "Three-dimensional reconstruction of a patient at 8 years of age with complete sagittal suture fusion and normal cranial index of 83.4%.",
 "26.5": "Before (left) and after (right) three-dimensional CT reconstructions of a patient shunted at 11 months of age. Note the postshunt CT at 2 years of age demonstrating multiple suture craniosynostosis (bicoronal, sagittal, and lambdoid sutures).",
 "26.6": "Fundoscopy showing normal optic nerve (left) and papilledema (right).",
 "26.7": "Axial CT scan image (right) and intraoperative (left) appearance of endocortical scalloping.",
 "26.8": "A and B. Harvest of particulate graft from the endocortical surface of the frontal bones.",
 "26.9": "A. Three-dimensional CT reconstruction of a patient with sagittal craniosynostosis. B. Intraoperative markings, positioning, and technique for removal of the sagittal suture. C. Postoperative CT.",
 "26.10": "Anteroposterior and lateral views of a spring-medicated distraction for sagittal craniosynostosis.",
 "26.13": "Three-dimensional reconstruction showing the cuts and expansion for reconstruction of sagittal craniosynostosis.",
 "26.14": "Three-dimensional reconstruction of a patient with metopic craniosynostosis.",
 "26.15": "Patient with metopic craniosynostosis. A. Preoperative. B. Intraoperative exposure. C. Immediate postoperative.",
 "26.17": "Preoperative three-dimensional CT reconstructions of a patient with left unilateral coronal craniosynostosis. Top: Preoperative images showing left frontal retrusion and orbital-facial asymmetry. Bottom: One year following endoscopic suturectomy and helmet therapy.",
 "26.18": "Posterior view of a patient with right lambdoid craniosynostosis.",
 "26.19": "Patient with left unilateral lambdoid craniosynostosis. Frontal (left) and posterior (right) three-dimensional CT scan reconstructions.",
 "26.20": "Right posterior deformational plagiocephaly. Vertex (A) and posterior (B) views.",
 "26.21": "Patient with deformational brachycephaly.",
 "26.22": "Left-sided tangential flattening (deformational scaphocephaly).",
 "26.23": "How plagiocephaly develops. Head position preference, almost invariably caused by congenital muscular torticollis, causes decreased head growth in the area of contact with the sleep surface and increased growth in areas where there is no contact. Over time, this displacement of cranial volume leads to cranial flattening and asymmetry affecting the face, ears, and forehead.",
 "26.25": "Patient with deformational plagiocephaly (A) after correction with an alternative sleep surface (B).",
 "26.26": "Patient with cranial orthotic.",
 "26.27": "Teenager with untreated right deformational plagiocephaly. Top (left) and posterior (right) views. Note that the asymmetry is virtually impossible to visualize from a posterior view.",
}
for n, c in _GC.items(): _k("G" + n.split(".")[1], "g", f"Figure {n}. {c}", f"GrabbSmith9_ch026_fig{n}.png", 500 if n == "26.1" else 450)

# ---- Janis chapter 26 (cropped; 26.6 and 26.7 have captions but no image in the PDF)
_JC = {
 "26.1": ("Cranial sutures in the human fetus. Premature closure produces growth restriction perpendicular to the line of the suture and compensatory overgrowth parallel to it.", 450),
 "26.2": ("Skull shapes and affected sutures in craniosynostosis.", 450),
 "26.3": ("A 2-year-old boy with untreated Crouzon syndrome showing exorbitism, midface hypoplasia, pancraniosynostosis, and an anterior open bite.", 450),
 "26.4": ("A, A 4-week-old child with Apert syndrome. B, Complex syndactyly is characteristic of Apert syndrome.", 450),
 "26.5": ("Cloverleaf skull deformity in a patient with Pfeiffer syndrome.", 450),
 "26.8": ("Fronto-orbital advancement with or without midline graft for treatment of trigonocephaly. Technique involves transverse expansion of the supraorbital bar using an interpositional bone graft with resorbable fixation of the closing wedge osteotomy, calvarial bone placed posterior to the interposition bone graft, and inlay bone strut to orbital roof.", 450),
}
for n, (c, w) in _JC.items(): _k("J" + n.split(".")[1], "j", f"Figure {n}. {c}", f"Janis_ch026_fig{n}.png", w, [TJ26])

# ---- Michigan chapter 27
_k("M1", "m", "Figure 27-1. Major bones, fontanelles, and cranial sutures of the newborn skull as seen from (A) superior and (B) lateral views.", "Michigan_ch027_fig27.1.png", 500, [TM27])
_k("M2", "m", "Figure 27-2. Distinguishing features of deformational and synostotic plagiocephaly.", "Michigan_ch027_fig27.2.png", 500, [TM27])
_k("M3", "m", "Figure 27-3. A: Apert syndrome. B: Crouzon’s syndrome. C: Treacher–Collins syndrome. D: Goldenhar–Gorlin’s syndrome.", "Michigan_ch027_fig27.3.png", 400, [TM27])

# ---- Review of PRS chapter 6
_RC = {
 "6.1": "Normal sutures and fontanels. Posterior and lateral views of a three-dimensional computed tomography scan of a newborn. (A) Posterior view of the skull demonstrating the posterior fontanel (blue), and the sagittal and the paired lambdoid sutures (white lines). The sagittal suture contains an incidental wormian bone. (B) Right lateral view demonstrating the mastoidal fontanel posteriorly, the sphenoidal fontanel anteriorly, and at the vertex the anterior fontanel (blue), which is only partially seen. The right coronal, squamosal, and right lambdoid sutures are patent (white lines).",
 "6.2": "Fusing sutures. Three-dimensional computed tomography: (A) normal suture, (B) fusing suture that has lost its architecture, and (C) bone bridging of a fused suture.",
 "6.3": "Characteristic skull shape depending on sutural involvement in craniosynostosis.",
 "6.4": "Vertex views. (A) Right-sided deformational plagiocephaly exhibiting a parallelogram head shape. (B) Right-sided lambdoid craniosynostosis exhibiting a trapezoid-like head shape.",
 "6.5": "Apert syndrome. (A) Lateral view of a child with Apert syndrome. (B) Syndactyly of the hand.",
 "6.6": "Pfeiffer syndrome. (A) Lateral view. (B) Great toe anomalies.",
 "6.7": "Crouzon syndrome. Frontal view.",
}
for n, c in _RC.items(): _k("R" + n.split(".")[1], "a", f"Review of PRS Figure {n}. {c}", f"ReviewPRS_ch006_fig{n}.png", 300 if n == "6.7" else 450, [TR6])

# ---- Neligan V3 chapters 25.1 to 25.4 (page regions cropped; 25.1.14 is missing from the figure index and was found on p975)
_NC = {
 "25.1.2": "Virchow’s law of skull growth across sutures. Cranial sutures allow for expansion and growth at right angles to the suture. When fusion occurs, growth is restricted in a direction perpendicular to the fused suture and compensatory expansion occurs across the patent sutures.",
 "25.1.4": "Embryology of the craniofacial skeleton. Endochondral bone makes up most of the cranial base. Membranous bone forms the cranial vault.",
 "25.1.5": "Embryology of the craniofacial skeleton with contributions from neural crest cells (yellow) and paraxial mesoderm (blue).",
 "25.1.6": "Anatomy of the infant craniofacial skeleton.",
 "25.1.7": "Four sutural arches of the neonatal skull composed of major and minor sutures: sagittal, coronal, lambdoid and squamous. Sagittal (orange) arch includes the sagittal, metopic, frontonasal (Fn), and frontoethmoidal (Fe) sutures. Coronal (red) arch includes the coronal, frontosphenoidal (Fs), sphenoparietal (Spa), sphenosquamous (Ss), and sphenopetrosal (Spe) sutures.",
 "25.1.8": "Anatomy of the deep venous sinuses of the brain.",
 "25.1.10": "FGF signaling network. A typical FGFR gene encodes a tyrosine kinase (TK) receptor. This receptor has an extracellular ligand-binding site comprised of immunoglobulin-like domains (IgI, IgII, and IgIII), transmembrane region and divided intracellular tyrosine kinase domains, TK1 and TK2.",
 "25.1.11": "Cranial suture complex demonstrating the balance of pro-osteogenic and anti-osteogenic mediators to maintain patency.",
 "25.1.12": "Indicators of elevated ICP. CT scans show areas of mild bone thinning (A) and endocranial scalloping (B); more severe widespread thumbprinting (C) or copper-beaten skull with indentations of the endocranial surface (Lückenschädel skull) (D); small compressed tight ventricles with loss of fluid in the subarachnoid space (E); severe hydrocephalus (F); fundoscopic view showing active papilledema on the right with moderate disc elevation, indistinct margins and mild blurring of the blood vessels.",
 "25.1.13": "Venous anomalies are commonly seen in syndromic craniosynostosis. Hypoplasia of the transverse sinus may be unilateral (A), or bilateral (B); absence of right transverse sinus (C), presence of emissary veins (D) and jugular foramen stenosis (E).",
 "25.1.14": "3D CT scan showing an innocuous foramen in the midline of a 14-year-old boy with Crouzon syndrome (A). Axial views demonstrating large dilated subcutaneous veins (B). MR venogram shows an extensive subcutaneous network of veins emanating from a large emissary vein connected to the sagittal sinus (C). Disruption of these venous channels during surgery could be associated with acute intracranial hypertension and mortality.",
 "25.1.15": "An infant with sagittal synostosis. (A–C) Clinical images show forehead bossing with bitemporal narrowing, elongation of the head, and transverse narrowing with a prominent occiput and mid-vault saddling. (D–G) CT features the fused sagittal suture with scaphocephalic shape.",
 "25.1.16": "Metopic synostosis in an infant male. (A–F) Midline forehead ridging is associated with bitemporal narrowing and hypotelorism. The skull has a triangular shape. CT images demonstrate fusion of the metopic suture with trapezoidal configuration to the orbits and bony hypotelorism.",
 "25.1.17": "Physiologic ridging of the metopic suture in an infant with no associated features to suggest true metopic synostosis. This is usually a transient finding.",
 "25.1.18": "(A–G) Left unicoronal synostosis in an infant. The nasal bridge points to the side of the affected suture. The ipsilateral eye is larger and rounder. Forehead flattening and an ipsilateral temporal bulge are present. Compensatory bulging is seen on the contralateral forehead.",
 "25.1.19": "Harlequin-eye finding due to elevation of the sphenoid wing in the orbital roof. Normal (left), unicoronal (middle), and bicoronal (right).",
 "25.1.20": "Bilateral coronal synostosis is usually associated with a syndrome but can occur in an isolated manner. (A–C) Retrusion of the bony supraorbital rim behind the anterior projection of the globe is an indicator of bicoronal synostosis. (D–H) CT demonstrates turribrachycephaly with fused coronal sutures and foreshortened anterior cranial base.",
 "25.1.21": "(A–G) Lambdoid synostosis in an infant. Classically the appearance of a “wind-swept” head away from the site of the synostosis is an indicator. The head is trapezoidal in shape and there is a mastoid bulge next to the fused suture. Canting of the skull base on posterior view is a good way to distinguish from deformational plagiocephaly (B,E).",
 "25.1.22": "Differentiation of deformational plagiocephaly from lambdoid synostosis. The skull has a parallelogram shape with anterior positioning of the ear and forehead on the flattened side in deformational plagiocephaly with a flat skull base and equal ear position when viewed from behind. Lambdoid synostosis has a trapezoidal head shape and the ears may be at the same position when viewed from above. The skull base is canted down towards the side of the synostosed lambdoid suture and there is an associated mastoid bulge with bulging of the parietal region on the opposite side.",
 "25.1.23": "(A–F) A young boy with severe cranial vault asymmetry due to a combination of sagittal and left coronal multiple suture synostosis.",
 "25.1.24": "Fusion of the sagittal and lambdoid sutures is known as Mercedes-Benz synostosis. This child has a degree of anterior turricephaly, mild brachycephaly, decreased posterior skull height, and an occipital indentation just inferior to the lambda (A,B). (C–G) CT scans show fusion of the paired lambdoid and sagittal sutures (E).",
 "25.1.25": "(A,B) A newborn boy with tri-lobar Kleeblattschädel skull deformity due to multiple-suture synostosis characterized by frontal bossing and bilateral temporal bulges. This infant has Pfeiffer type II syndrome. (C–G) CT images show multiple-suture involvement with severe Lückenschädel skull pattern of cranial defects due to incipient increased ICP.",
 "25.1.26": "Fusion of the left frontosphenoidal suture in an infant (A,B). Ipsilateral forehead flattening and periorbital asymmetry is noted but often with minimal nasal deviation seen in true unicoronal synostosis. (C–G) CT images show substantial asymmetry.",
 "25.1.27": "(A–G) This infant girl presents with bicoronal synostosis and turribrachycephaly and was determined to have the p.P250R variant in FGFR3 using molecular DNA analysis confirming Muenke syndrome. Affected individuals may have uni- or bilateral coronal synostosis, sensorineural hearing loss, brachydactyly, thick straight hair, and developmental delay.",
 "25.1.28": "(A–H) Saethre–Chotzen syndrome in a young girl is characterized by the presence of ptosis, ear anomalies, and simple syndactyly (D) in the presence of craniosynostosis. This patient has bilateral coronal synostosis with turribrachycephaly. Characteristic anomaly of the ear in patients with Saethre–Chotzen syndrome is a prominent transverse crus (C).",
 "25.1.29": "(A–E) Apert syndrome with a biconcave shape with a small beak nose, exorbitism due to shallow orbits, downslanting palpebral fissures due to the high position of the medial canthal ligaments, and hypertelorism. Examination of the extremities shows a complex acrocephalosyndactyly of the hands and feet. CT demonstrates bicoronal synostosis (F,G) with a characteristic confluence of the anterior and posterior fontanelles extending down the frontal region (H).",
 "25.1.30": "Crouzon syndrome in a 3-year-old boy characterized by exorbitism and midface retrusion (A,B). Patients with Crouzon syndrome may undergo late-onset pansynostosis as demonstrated by the CT scans at age 1 month of age (C–E) and age 3 years (F,G). Scalloping of the endocranial surface is noted (H). This patient was noted to have papilledema and elevated ICP.",
 "25.1.31": "Pfeiffer syndrome can be phenotypically difficult to distinguish from Crouzon syndrome. This 3-year-old girl has exorbitism and midface retrusion (A,B) but anomalies of the thumbs (C) and great toes (D,E) consistent with Pfeiffer syndrome. CT scan shows pansynostosis and midface retrusion (F–I).",
 "25.1.32": "(A–E) Craniofrontonasal dysplasia in a 10-month-old girl with right coronal synostosis and hypertelorism. This is a rare X-linked craniosynostosis syndrome caused by loss-of-function mutations in EFNB1 with a variable phenotypic expression.",
 "25.2.1": "Spring-mediated cranioplasty. 3.5-month-old male presenting with characteristic scaphocephaly consistent with sagittal craniosynostosis (top). Through two ~4-cm incisions near bregma and lambda, the synostotic suture is removed, two (or three) cranial springs are placed, and the removed bone morselized and replaced across the suturectomy site.",
 "25.2.2": "Bifrontal orbital advancement and remodeling in severe trigonocephaly. 5-month-old male presenting with imaging confirmed metopic craniosynostosis with sutural ridging, upsloping superior orbital rims, orbital narrowing, and interorbital narrowing (panel 1). On bird’s eye view, he demonstrates severe trigonocephaly with hypotelorism (panel 2).",
 "25.2.3": "Anterior two-thirds bandeau elevation in unicoronal craniosynostosis. Preoperative examination and CT imaging of a female infant with left Harlequin deformity consistent with unicoronal craniosynostosis (panels 1 and 2).",
 "25.2.4": "Distraction osteogenesis in unilateral coronal craniosynostosis. 4-month-old female demonstrating classic physical exam and imaging findings consistent with right coronal craniosynostosis (panels 1 and 2). Skull radiograph obtained at the end of the activation phase illustrates a slightly overcorrected ipsilateral fronto-orbital segment with an anterior and inferior vector of distraction (panel 3).",
 "25.2.5": "Bifrontal orbital advancement and remodeling in bicoronal craniosynostosis. Preoperative evaluation of a female infant demonstrating brachyturricephaly and effacement of the nasofrontal angle consistent with bicoronal craniosynostosis (panels 1 and 2).",
 "25.2.6": "Switch cranioplasty for unilateral lambdoid craniosynostosis. Preoperative evaluation of a female infant with ULS demonstrates ipsilateral mastoid bossing, and skull base cant.",
 "25.3.1": "Representative CT scan reformats of patients with syndromic synostosis. (A) Crouzon syndrome, 18 months old, with multiple suture synostosis and early signs of midface hypoplasia. Although appearing normocephalic, the vertex bulging indicates pansynostosis and cephalocranial disproportion.",
 "25.3.2": "Clinical presentation of syndromic synostosis can vary from isolated bilateral coronal synostosis seen in Muenke craniosynostosis (A) to the pan-synostosis with severe cephalocranial disproportion seen in association with Pfeiffer syndrome (B).",
 "25.3.3": "CT scan with colorized airway cast of a patient with Apert syndrome prior to midface advancement. The primary level of obstruction was at the nasopharyngeal junction and was treated with a LF2ZR distraction.",
 "25.3.4": "Patients with severe presentation of syndromic synostosis such as in Apert and Pfeiffer syndromes can have enlarged venous drainage to compensate for cephalocranial disproportion. (A) Enlarged compensatory transcranial drainage visualized on CT angiogram in a patient with Pfeiffer syndrome. Care should be taken to preserve these vessels whenever possible during cranial surgery since they provide compensatory drainage for the brain.",
 "25.3.5": "Axial CT scan just above the level of the skull base in a patient with Pfeiffer syndrome prior to posterior vault expansion surgery. The severe cephalocranial disproportion has created “thumb printing” on the endocranial surface of the skull.",
 "25.3.6": "MRI scan of a patient with Crouzon syndrome and a Chiari malformation (arrow) before at age 5 months (A) and after at age 9 months (B) posterior cranial vault expansion. Note the resolution of the Chiari malformation after the increased posterior vault volume.",
 "25.3.7": "Posterior skull view of a 5-month-old patient with Apert syndrome before (A) and after (B) osteotomy for posterior vault distraction osteogenesis and placement of subperiosteal univector distraction devices.",
 "25.3.8": "Newborn with a severe Pfeiffer phenotype with early cephalocranial disproportion. If left untreated it will result in progressive loss of calvarial bone through compensatory over expansion of patent minor sutures, such as the squamosal and fronto-zygomatic, as well as pressure erosion and thinning of the neonatal bone from the growing brain.",
 "25.3.10": "(A) Intraoperative image and (B) postoperative CT scan of a Pfeiffer patient who underwent urgent strip craniectomy at 7 days old to treat severe cephalocranial disproportion. (C) The patient also had severe exophthalmos with scleral herniation due to the shallow orbits and increased intracranial pressure.",
 "25.3.11": "For syndromic patients with severe cephalocranial disproportion we prefer a posterior expansion for the first stage. This provides almost double the intracranial volume as a similar frontal expansion, and allows the definitive frontal surgery, whether fronto-orbital or monobloc, to be performed at a later age when the results are more stable.",
 "25.3.12": "Lateral head radiograph of a patient with Apert syndrome at the end of the activation phase of posterior cranial vault distraction expansion. The posterior osteotomy has been placed as low as possible, with the superior osteotomy at the vertex. The vector is parallel to Frankfort horizontal to maximize volume per millimeter of activation.",
 "25.3.14": "(A) CT scan image of a 15-year-old female patient with untreated Crouzon syndrome with brachycephaly, a vertex volcano sign of cephalo-cranial disproportion, and midface retrusion. (B) After a monobloc fronto-facial distraction advancement, the deformities have been corrected.",
 "25.3.15": "Skull base images of a patient with Crouzon syndrome at (left) 6 months old and (right) 4 years old. Delayed ossification of the anterior skull base creates an area of strong dural adhesion and invagination that can increase the risk of cerebrospinal fluid leak during the subfrontal dissection required for early monobloc prior to 3 years of age.",
 "25.3.21": "“Waterfall” sequences for staged craniofacial skeletal surgical management of syndromic synostosis leading to definitive orthognathic treatment.",
 "25.4.1": "BMP signaling pathway in craniosynostosis. BMP receptors are stimulated by BMP ligands, inducing phosphorylation of receptor-SMADs (R-SMAD). Phosphorylated R-SMADs are either shuttled into the nucleus by means of SMAD4 to act in conjunction with transcription factors to induce transcription of genes that promote osteoblast differentiation and bone formation, or sequestered by an inhibitory SMAD. The combination of increased expression of BMP2 and loss of signaling inhibitor SMAD6 is thought to underlie the pathogenesis of craniosynostosis in a fraction of cases.",
}
_NW = {"25.1.4": 500, "25.1.6": 500, "25.1.7": 500, "25.1.8": 500, "25.1.12": 500}
for n, c in _NC.items():
    v = n.rsplit(".", 1)[0]
    _k("N" + n[3:].replace(".", "_"), "a", f"Neligan V3 Figure {n}. {c}", f"Neligan_V3_chV3-{v}_fig{n}.png", _NW.get(n, 450))

# ---- Operative Techniques P2 chapters (TECH FIG = Tech Fig; captions cut at a sentence end)
_O = "Operative Techniques "
_OC = {
 "P2-02:T1": "Tech Fig 1. A. Osteotomies for unicoronal synostosis correction using distraction osteogenesis. B. Radial orbital roof osteotomies and vertical perforating osteotomies. C. Unicoronal suturectomy. D. Frontal bone radial osteotomies.",
 "P2-02:T2": "Tech Fig 2. A. Osteotomies for metopic synostosis correction using distraction osteogenesis. Markings for the site of metopic suturectomy (B) and pterional window (C). D,E. Coronally oriented osteotomies and an interpositional bone graft are placed.",
 "P2-03:1": "Figure 1. Aerial view of infant’s skull showing calvarial bones (paired frontals, paired parietals, single occipital) and sutures (metopic, paired coronals, sagittal, paired lambdoids).",
 "P2-03:3": "Figure 3. Schematic of cranial width, cranial AP length, and cranial diagonals.",
 "P2-03:4": "Figure 4. Posterior skull anatomy showing cranial landmarks and underlying venous sinuses.",
 "P2-03:5": "Figure 5. Posterior coronal view of 3D CT scan of infant with right unilateral lambdoid craniosynostosis.",
 "P2-04:1": "Figure 1. CT scan images of a 4-month-old patient with pansynostosis and turribrachycephaly undergoing staged posterior and anterior cranial vault expansion. A. Prior to posterior vault distraction, the circumferential posterior osteotomy is bridged by paired parallel internal distraction devices. Note the preoperative posterior calvarial thumbprinting.",
 "P2-04:2": "Figure 2. A patient with Apert syndrome prior to posterior vault distraction. A. A circular defect (arrow) in the posterior calvarium was suggestive of anomalous transcranial venous drainage. B. The communication between scalp and transverse sinus was confirmed on sagittal view (arrow) and on MRI with contrast.",
 "P2-04:3": "Figure 3. A. The patient’s face and forehead are protected with foam padding to avoid any pressure on the globes. B. The neck is supported in a neutral position with the head level with the heart in order to minimize the risk of venous air embolism.",
 "P2-05:2": "Figure 2. Preoperative skull shape, in comparison with the goal of surgery (normalization of skull shape), as shown in purple. Goals are to widen at the posterior side, shorten in anteroposterior dimension, smooth the forehead, and make the occipital bone round.",
 "P2-05:T6": "Tech Fig 6. A. The new bandeau and remodeled forehead are placed back in the remodeled skull. B. Posteriorly, the new remodeled occipital bone has been shortened and widened and is fixed in place.",
 "P2-06:1": "Figure 1. A. Cranial sutures. B. Most common types of craniosynostosis and their associated shape change.",
 "P2-06:T1": "Tech Fig 1. A. S-shaped incision used for the open technique. B. Sagittal suture is exposed with minimal periosteal stripping. C. A 1-cm strip craniectomy removing the sagittal suture is performed.",
 "P2-06:T2": "Tech Fig 2. A,B. Springs are selected and placed in the calvarial defect.",
 "P2-06:T3": "Tech Fig 3. A. Local anesthetic is injected over the four footplates and previous incision for spring removal. B. Small incisions are made over the footplates. C,D The footplates are rotated out and the spring brought through the small individual incisions. E. The incisions are closed with absorbable sutures.",
 "P2-07:1": "Figure 1. Anatomy of normal skull bones and suture (left) and premature fusion of sagittal suture with resultant scaphocephaly (right).",
 "P2-07:2": "Figure 2. CT scan with 3D reconstruction of the head demonstrating premature fusion of the sagittal suture with scaphocephaly with expanded anteroposterior dimension, narrowed bitemporal distance, sagittal ridge, frontal bossing, and occipital bullet.",
 "P2-08:T1": "Tech Fig 1. Normal eyelids cannot be retracted behind the globe. This retraction is referred to as the Tessier sign.",
 "P2-08:T2": "Tech Fig 2. A. The method of monobloc frontofacial advancement without distraction that we have used over the years is modified from Henry Kawamoto’s simplification of the Tessier/Ortiz Monasterio technique.",
 "P2-08:T4": "Tech Fig 4. Monobloc frontofacial advancement (A) with facial bipartition (B) and fabrication of properly curved bandeau (C) from the posterior cranial vault. This procedure allows concomitant advancement of the face and forehead with hypertelorism correction.",
 "P2-09:1": "Figure 1. Significant exorbitism due to maxillary hypoplasia.",
 "P2-15:1": "Figure 1. Sutures and fontanelles of the skull. A. Met, metopic suture; L cor, left coronal suture; Sag, sagittal suture; L lamb, left lambdoid suture; A font, anterior fontanelle; P font, posterior fontanelle. B. S font, sphenoid fontanelle; M font, mastoid fontanelle.",
 "P2-15:T1": "Tech Fig 1. A. Sagittal craniosynostosis. The anatomic anterior incision (Ant) is designed dorsal to the anterior fontanelle, and the dorsal incision (Dor) is designed anterior to the posterior fontanelle. B. The incision for metopic craniosynostosis is designed dorsal to the hairline (H) and anterior to the fontanelle (F). C. The incision placement for coronal craniosynostosis is perpendicular to the affected suture and lateral to the anterior fontanelle.",
 "P2-15:T2": "Tech Fig 2. A. A craniotomy is developed to permit separation of the dura from the calvarium. B. The initial craniotomy is expanded to permit dural dissection and insertion of instruments. C. An endoscope with an irrigating sheath is inserted, followed by a suction dissector, to separate the dura from the overlying calvarium. D. Bone-cutting scissors are inserted under direct visualization and the fused suture is removed.",
}
for k_, c in _OC.items():
    ch_, f_ = k_.split(":")
    _k("O" + ch_[3:].lstrip("0") + "_" + f_, "a", _O + c, f"OpTech_ch{ch_}_fig{f_}.png", 450)

# ---- tables (typed from the page images, checked cell by cell and against the page text)
_t("TG", "g", _tbl("Table 26.1. Summary of the type of ossification and development of each calvaria bone.",
    ["Calvarial Bone", "Ossification Type", "Number of Bones", "Number of Ossification Centers", "Timing of Ossification"],
    [["Frontal", "Intramembranous", "Two", "One per bone", "8th gestational wk"],
     ["Parietal", "Intramembranous", "Two", "One per bone", "Starts at 8th gestational wk, continues throughout fetal life"],
     ['<td colspan="5">Temporal</td>'],
     ["• Squamosal", "Intermembranous", '<td rowspan="3">Two</td>', "One center", "8th gestational wk"],
     ["• Tympanic", "Intramembranous", "Four centers", "3rd gestational mo"],
     ["• Petrous", "Endochondral", "Multiple centers clustered in: • Opisthotic • Pro-otic • Pterotic • Epiotic", "16-17 gestational wk"],
     ['<td colspan="5">Occipital</td>'],
     ["• Interparietal (Upper squamous)", "Intermembranous", '<td rowspan="4">One</td>', "Two centers (one on each side)", "8th gestational wk"],
     ["• Lower squamous", "Endochondral", "Two centers", "7th gestational wk"],
     ["• Exoccipitals", "Endochondral", "Two centers", "8th gestational wk"],
     ["• Basilar", "Endochondral", "One center", "7th gestational wk"],
     ["Cranial base", "Endochondral", "", "", "8-12 gestational wk"]]), "Table 26.1. Summary of the type of ossification")
_t("TJ", "j", _tbl("Table 26.1. Anatomic Features That Differentiate Synostotic and Deformational Frontal Plagiocephaly.",
    ["Anatomic Feature", "Synostotic", "Deformational"],
    [["Ipsilateral superior orbital rim", "Up", "Down"], ["Ipsilateral ear", "Posterior and inferior", "Anterior"], ["Nasal root", "Ipsilateral", "Midline"],
     ["Ipsilateral cheek", "Forward", "Backward"], ["Chin deviation", "Contralateral", "Ipsilateral"], ["Ipsilateral palpebral fissure", "Wide", "Narrow"],
     ["Anterior fontanel deviation", "Low contralateral", "High none"]]), "Table 26.1. Anatomic Features That Differentiate Synostotic", [TJ26])
_t("TM", "m", _tbl("Table 27-1. Sinus development.", ["Sinus", "Age of first appearance", "Development is completed"],
    [["Maxillary", "3 month gestation", "Childhood"], ["Sphenoid", "5 month gestation", "Childhood"], ["Ethmoid", "5 month gestation", "Puberty"],
     ["Frontal", "5 years old (only sinus to appear postnatally)", "Adolescence"]]), "Table 27-1. Sinus development.", [TM27])
_t("TN1", "a", _tbl("Neligan V3 Table 25.1.1. Normal timing of fusion of calvarial sutures/synchondroses.", ["Suture/synchondrosis", "Fusion begins", "Fusion complete"],
    [["Coronal", "1–25 yr", "43 yr"], ["Ethmoidofrontal", "Unknown", "Unknown"], ["Ethmoidosphenoidal", "2 yr", "15 yr"], ["Frontosphenoidal", "5 yr", "15 yr"],
     ["Lambdoid", "6–18 yr", "43 yr"], ["Metopic", "3 mo", "12 mo"], ["Occipitomastoid", "5 yr", "12–18 yr"], ['<td colspan="3">Occipital synchondroses</td>'],
     ["Anterior intraoccipital", "1–2 yr", "7–10 yr"], ["Mendosal", "1 mo", "4–6 yr"], ["Posterior intraoccipital", "1–2 yr", "4–7 yr"], ["Parietomastoid", "Unknown", "Unknown"],
     ["Parietosquamosal", "Unknown", "Adulthood"], ["Petro-occipital", "1 yr", "17 yr"], ["Sagittal", "8–25 yr", "41 yr"], ["Squamosal", "Unknown", "Adulthood"],
     ["Spheno-occipital", "8 yr", "18 yr"], ["Sphenoparietal", "Unknown", "Unknown"], ["Sphenopetrosal", "4 yr", "7–12 yr"], ["Sphenosquamosal", "4 yr", "7–12 yr"]]),
    "Neligan V3 Table 25.1.1.")
_t("TN2", "a", _tbl("Neligan V3 Table 25.1.2. Nomenclature of craniosynostosis.", ["Name", "Shape", "Etiologic factors", "Incidence"],
    [["Scaphocephaly", "Keel or boat-shaped", "Sagittal synostosis", "1 in 2500"], ["Dolichocephaly", "Long and narrow", "", ""],
     ["Trigonocephaly", "Triangular", "Metopic synostosis", "1 in 10,000"], ["", "", "", ""], ["Plagiocephaly", "Asymmetrical", "", ""],
     ["Anterior", "", "Unicoronal synostosis", "1 in 15,000"], ["Posterior", "", "Lambdoid synostosis", "1 in 30,000 to 1 in 100,000"],
     ["", "", "Deformational", "1 in 3 to 1 in 7"], ["Turricephaly", "Tower or tall", "Bilateral coronal", "1 in 10,000 to 1 in 100,000 (variable)"],
     ["Brachycephaly", "Short, broad", "", ""], ["Turribrachycephaly", "Tall and short/broad", "", ""],
     ["Oxycephaly", "Conical or pointed", "Bilateral coronal synostosis (delayed onset)", ""], ["Kleeblattschädel", "Cloverleaf", "Bicoronal and bilateral lambdoid", "Rare"]]),
    "Neligan V3 Table 25.1.2.")
_t("TN3", "a", _tbl("Neligan V3 Table 25.1.3. Comparison between deformational plagiocephaly and lambdoid synostosis (title as printed; the table compares syndromic craniosynostoses).",
    ["", "Muenke syndrome", "Saethre–Chotzen syndrome", "Crouzon syndrome", "Pfeiffer syndrome", "Apert syndrome", "Craniofrontonasal dysplasia"],
    [["<b>Gene mutation</b>", "<i>FGFR3</i> (Pro250Arg)", "<i>TWIST1</i>", "<i>FGFR2</i>", "<i>FGFR1</i><br><i>FGFR2</i>", "<i>FGFR2</i> (Ser252Trp or Pro253Arg)", "<i>EFNB1</i>"],
     ["<b>Inheritance</b>", "Autosomal dominant", "Autosomal dominant", "Autosomal dominant", "Autosomal dominant", "Autosomal dominant", "X-linked dominant"],
     ["<b>Incidence</b>", "1 in 10,000 to 1 in 30,000", "1 in 25,000 to 1 in 50,000", "1 in 65,000", "1 in 100,000", "1 in 70,000", "1 in 100,000 to 1 in 120,000"],
     ["<b>Skull morphology</b>", "Unicoronal or bicoronal synostosis", "Unicoronal or bicoronal synostosis, metopic synostosis", "Bicoronal synostosis, occasionally sagittal synostosis",
      "Bicoronal synostosis, Kleeblattschädel (cloverleaf) with type II", "Bicoronal synostosis, large confluent anterior fontanelle", "Unicoronal or bicoronal synostosis"],
     ["<b>Facial features</b>", "Mild exorbitism, strabismus, thick straight hair, mild midface retrusion", "Lid ptosis, low anterior hairline, midface hypoplasia, ear anomalies",
      "Hypertelorism, exorbitism, midface retrusion", "Hypertelorism, severe exorbitism, midface retrusion",
      "Hypertelorism, small beak nose, exorbitism due to downslanting palpebral fissures, narrow maxillary arch",
      "Hypertelorism (asymmetric with unicoronal synostosis), broad nasal root, bifid nasal tip, occasional cleft lip/palate, dry frizzy hair"],
     ["<b>Limb anomalies</b>", "Brachydactyly, symphalangism", "Radioulnar synostosis, brachydactyly, simple syndactyly, hallux valgus with bifid distal phalanx", "Usually none",
      "Broad thumbs and great toes, tarsal bone fusion, elbow ankylosis/synostosis, simple syndactyly",
      "Complex acrocephalosyndactyly involving hands and feet, tarsal fusions, radiohumeral fusion", "Syndactyly, clinodactyly, grooved or split nails"],
     ["<b>Neurocognitive impairment</b>", "Intellectual disability and/or developmental delay, autism, ADHD, low-frequency sensorineural hearing loss",
      "Neurodevelopment is usually normal, large genomic deletion may result in increased risk for intellectual challenges", "Intellect normal. Conductive hearing loss",
      "Intellect normal in type I. Intellectual impairment and neurodevelopmental delay in type II and III. Conductive hearing loss",
      "Severe intellectual disability with neurodevelopmental delay, conductive hearing loss",
      "Normal intellect in >50%, 10%–50% with developmental delay, mild learning difficulties, sensorineural hearing loss"]]),
    "Neligan V3 Table 25.1.3.")
_t("TN4", "a", _tbl("Neligan V3 Table 25.1.4. Differentiating features of common syndromic craniosynostosis (title as printed; the table compares deformational plagiocephaly and lambdoid synostosis).",
    ["", "Deformational plagiocephaly", "Lambdoid synostosis"],
    [["Age at onset", "Usually post-natal", "Present at birth"], ["Bird’s-eye view of head shape", "Parallelogram", "Trapezoidal"],
     ["Forehead on affected side", "Anteriorly positioned", "Symmetrical or retruded"], ["Ear position on affected side", "Anteriorly positioned", "Symmetrical or retruded"],
     ["Skull base view from behind", "Ears level", "Ears uneven (affected ear lower)"], ["Natural history", "Improvement*", "Progression during first year of life then stabilizes but never naturally improves"],
     ["Incidence", "Very common (1 in 5)", "Very rare (1 in 30,000 to 1 in 100,000)"]], "*Assuming no torticollis or neurodevelopmental issues."),
    "Neligan V3 Table 25.1.4.")
_t("TR1", "a", _tbl("Review of PRS Table 6.1. Cephalic Index Based on Maximal Cranial Length and Maximal Cranial Width.", ["CI", "Suggested Diagnosis"],
    [["&lt;71", "Hyperdolichocephalic"], ["71–76", "Dolichocephalic/scaphocephalic (as with sagittal)"], ["76–81", "Mesocephalic"],
     ["81–81.5", "Brachycephalic (as with bicoronal)"], ["&gt;85.5", "Hyperbrachycephalic"]],
    "CI, cephalic index; CI = Wd/L × 100, where Wd is the maximal cranial width and L the maximal cranial length."), "Review of PRS Table 6.1.", [TR6])
_t("TR2", "a", _tbl("Review of PRS Table 6.2. Skull Deformity in Craniosynostosis and Operative Techniques Used for Correction.",
    ["Fused Suture", "Skull Shape", "Hypoplastic Elements", "Compensatory Growth", "Operative Techniques"],
    [["Sagittal", "Scaphocephaly", "Biparietal, bitemporal", "AP lengthening, frontal bossing, occipital protrusion", "Strip craniectomy, cranial vault remodeling, spring-assisted cranioplasty"],
     ["Unicoronal", "Plagiocephaly", "Ipsilateral frontal flattening, orbital rim recession", "Contralateral frontal and temporal bulging, ipsilateral facial sutures (facial scoliosis)", "FOA"],
     ["Bicoronal", "Brachycephaly", "Occipital flattening, AP shortening", "Elevation in skull height", "FOA"],
     ["Lambdoid", "Plagiocephaly", "Ipsilateral parieto-occipital flattening", "Bulging of contralateral parieto-occipital bone", "Lambdoid strip craniectomy, biparietal occipital remodeling"],
     ["Metopic", "Trigonocephaly", "Hypotelorism, superior orbital rim recession, bitemporal narrowing", "Parietal flaring", "FOA"]],
    "AP, anterior-posterior; FOA, fronto-orbital advancement."), "Review of PRS Table 6.2.", [TR6])

# ---- assignment by topic, most relevant first (rules matched on the rendered stem, first match wins; every chapter note is covered, asserted below)
FONT = ["M1", "R1", "O15_1", "N1_6", "G1", "J1", "O3_1", "O6_1"]
SHAPE = ["J2", "R3", "O6_1", "TN2", "TR2", "G2"]
RULES = [
 (r"Fontanelles are the membranous|anterior \(bregmatic\)|posterior \(lambdoid\) fontanelle|sphenoidal \(anterolateral\)|mastoid \(posterolateral\)", FONT),
 (r"anterior fontanelle lies|posterior fontanelle lies|fontanelle closes", FONT),
 (r"bulging.*anterior fontanelle", FONT + ["N1_12"]),
 (r"pterion is the confluence", ["N1_7", "N1_6", "M1", "R1"]),
 (r"pterion is the thinnest|pterion overlies", ["N1_6", "N1_7", "M1"]),
 (r"asterion is where", ["N1_7", "O3_4", "N1_6", "R1"]),
 (r"asterion overlies|asterion is the surface landmark", ["O3_4", "N1_8", "N1_7"]),
 (r"four major cranial sutures", ["N1_7", "M1", "J1", "G1", "O3_1", "N1_6"]),
 (r"four minor cranial sutures", ["N1_7", "N1_26", "M1", "G1"]),
 (r"suture fusion is defined as", ["R2", "N1_11", "G1"]),
 (r"remain biologically active", ["N1_11", "N1_2", "G1"]),
 (r"two purposes served by cranial sutures", ["G1", "N1_2", "M1"]),
 (r"patent till age", ["TN1", "G1"]),
 (r"Virchow", ["N1_2", "J1", "R3", "J2", "G2"]),
 (r"first to close|only major calvarial suture that physiologically fuses|physiologically fuses at|Metopic suture persistence", ["TN1", "N1_17", "G1", "M1"]),
 (r"fused metopic suture on CT is abnormal", ["N1_17", "N1_16", "TN1"]),
 (r"total cranial growth", ["G1", "N1_6"]),
 (r"intramembranous.*endochondral", ["TG", "N1_4", "N1_5", "G1"]),
 (r"single-suture craniosynostosis is nonsyndromic|occurs as an isolated finding|occurs with systemic anomalies|75\D*% of craniosynostosis occurs as an isolated", ["G3", "N1_2"]),
 (r"order of frequency", ["TN2", "G3", "R3"]),
 (r"prognostic variables", ["N1_23", "N1_24", "N1_25"]),
 (r"two primary consequences", ["N1_2", "N1_12", "G2"]),
 (r"Craniosynostosis is the premature fusion", ["G1", "N1_2", "R2", "J2"]),
 (r"standard for diagnosing", ["N1_15", "R2", "G14"]),
 (r"after ventriculoperitoneal shunting", ["G5", "G4"]),
 # shapes
 (r"^Fusion of the s ?ag+ital and coronal|^Oxycephaly describes", ["TN2", "N1_23"] + SHAPE),
 (r"^Fusion of the s ?ag+ital, coronal, lambdoid|Kleeblattschädel describes", ["N1_25", "J5", "TN2"] + SHAPE),
 (r"^Fusion of the b ?ilateral lambdoid|^Turricephaly describes", ["TN2"] + SHAPE),
 (r"^Fusion of the sagittal suture|^Scaphocephaly describes", ["O7_1", "N1_15", "O7_2", "G9"] + SHAPE),
 (r"^Fusion of the u ?nilateral coronal|^Anterior plagiocephaly describes", ["N1_18", "G16", "G17", "TJ"] + SHAPE),
 (r"^Fusion of the b ?i ?lateral coronal|^Brachycephaly describes", ["N1_20", "N2_5", "N1_27"] + SHAPE),
 (r"^Fusion of the m ?etopic|^Trigonocephaly describes|ridged forehead produces", ["N1_16", "G14", "N2_2"] + SHAPE),
 (r"^Fusion of the u ?nilateral lambdoid|^Posterior plagiocephaly describes", ["N1_21", "G18", "G19", "R4", "N1_22"] + SHAPE),
 # intracranial pressure
 (r"most definite and objective reason", ["N1_12", "G6", "G7"]),
 (r"increases geometrically", ["N1_12", "N1_23", "N1_24"]),
 (r"Another mechanism.*sleep apnea", ["N3_3", "N1_30"]),
 (r"sigmoid or jugular", ["N1_13", "N1_14", "N3_4", "O4_2", "N1_8", "O3_4"]),
 (r"Papilledema is a key|Papilledema has", ["G6", "N1_12"]),
 (r"Elevated intracranial pressure occurs in about", ["N1_12", "G6", "G7"]),
 (r"above 20 mm Hg", ["N3_11", "N3_7", "N3_12", "O4_1", "N1_12"]),
 (r"copper beaten", ["G7", "N1_12", "N3_5", "N1_25", "N1_30"]),
 (r"Hypertelorism is", ["N1_32", "N1_29", "O8_T4"]),
 # treatment
 (r"[Bb]lood loss|tranexamic", ["G13"]),
 (r"[Vv]enous air embolism", ["O4_3"]),
 (r"Operating earlier", ["N2_1", "G9", "G13"]),
 (r"repaired before", ["G9", "G10", "N2_1", "O15_T1", "O6_T1"]),
 (r"nine to 12 months", ["G13", "N2_2", "O5_2"]),
 (r"spontaneous ossification", ["G8", "N2_1"]),
 (r"relapse of the correction", ["N2_3", "G13"]),
 (r"Endoscopic suturectomy with helmet", ["G9", "O15_T1", "O15_T2", "G17"]),
 (r"Spring-mediated cranial distraction", ["G10", "N2_1", "O6_T1", "O6_T2", "O6_T3"]),
 (r"only viable option", ["G13", "O5_2", "O5_T6", "N2_2"]),
 (r"unlikely to ossify", ["G8"]),
 (r"most amenable to endoscopic", ["G9", "O15_T1", "O15_T2"]),
 # sagittal, metopic, coronal
 (r"Sagittal synostosis accounts", ["N1_15", "O7_2", "O7_1", "G9"]),
 (r"SMAD6", ["N4_1"]),
 (r"frontal bossing", ["N1_15", "O7_2", "G13"]),
 (r"hypotelorism", ["N1_16", "G14", "N2_2"]),
 (r"28\D*% of patients with metopic", ["N1_16", "G14"]),
 (r"standard open operation for trigonocephaly", ["J8", "N2_2", "G15", "O2_T2", "G14"]),
 (r"harlequin", ["N1_19", "N1_18", "N2_3"]),
 (r"nasal root deviates", ["TJ", "N1_18", "G16", "G17", "M2", "N1_26"]),
 (r"Muenke", ["N1_27", "TN3", "N3_2"]),
 (r"strabismus", ["N1_18", "G17"]),
 (r"Early endoscopic treatment of unicoronal", ["G17", "O2_T1", "N2_3", "N2_4"]),
 # lambdoid and deformational
 (r"least common single-suture", ["N1_21", "G18", "G19", "TN2"]),
 (r"mastoid bossing", ["N1_21", "N1_22", "TN4", "R4", "M2", "O3_5", "N2_6", "G18"]),
 (r"parallelogram", ["R4", "N1_22", "TN4", "G20", "M2", "G23"]),
 (r"most common risk factor for deformational", ["G23", "G20"]),
 (r"Back to Sleep", ["G20", "G23"]),
 (r"rarely progresses", ["G23", "G20"]),
 (r"cephalic index", ["G24", "O3_3", "TR1", "G21", "G22"]),
 (r"vault asymmetry", ["G24", "O3_3"]),
 (r"repositioning and physical therapy", ["G25", "G23"]),
 (r"no proven functional", ["G26", "G27"]),
 (r"Helmet orthosis is indicated", ["G26", "G20"]),
 # syndromic
 (r"Apert syndrome is caused", ["N1_29", "R5", "J4", "M3", "TN3", "N1_10"]),
 (r"Crouzon syndrome is caused", ["N1_30", "J3", "R7", "M3", "TN3", "N3_1", "N3_6", "N1_10"]),
 (r"Pfeiffer syndrome features", ["N1_31", "R6", "J5", "N1_25", "N3_8", "N3_2", "TN3"]),
 (r"Saethre", ["N1_28", "TN3"]),
 (r"Carpenter", ["N3_2"]),
 (r"Exorbitism", ["O8_T1", "O9_1", "J3", "N1_30", "N3_10", "N1_29"]),
 (r"monobloc", ["O8_T4", "O8_T2", "N3_14", "N3_15", "N3_21", "N3_11"]),
]
_con = upd.ro(); _chn = upd.chapter_notes(_con, 26)
ASSIGN = {}; _unmatched = []
for _g, _f, _t_ in _chn:
    _s = upd.render(_f.split("\x1f")[0])
    for _rx, _keys in RULES:
        if _re.search(_rx, _s): ASSIGN[_g] = list(dict.fromkeys(_keys)); break
    else: _unmatched.append((_g, _s))
assert not _unmatched, _unmatched
# notes that already carry Grabb Figures 26.1 and 26.2 under their pasted file names (46 notes): never a second copy of the same picture
_OLD1 = "Grabb.Smith.9th II copy-50c7a3f1ff5ae7d6c08282d1b6bf537d7496b9a9.png"; _OLD2 = "Grabb.Smith.9th II copy 2.png"
for _g, _f, _t_ in _chn:
    if _OLD1 in _f: ASSIGN[_g] = [k for k in ASSIGN[_g] if k != "G1"]
    if _OLD2 in _f: ASSIGN[_g] = [k for k in ASSIGN[_g] if k != "G2"]
# a note of chapter 35 that Michigan Table 27-1 bears on
ASSIGN["Iu9Y6FIP2f"] = ["TM"]
_unused = set(K) - {k for v in ASSIGN.values() for k in v}; assert not _unused, ("placed but not assigned", _unused)
figrun.apply(26, NEW, UPD, K, ASSIGN, strict=True)
for _g in ["L]Pa]uPU#Z", "f:)uL7ik2m", "x4Dfu-|%v="]:
    UPD.setdefault(_g, {}).setdefault("tags_add", []).append(NR)

FIGSCOPE = ["grabb 26", "janis 26", "michigan 27", "neligan V3-25.1", "neligan V3-25.2", "neligan V3-25.3", "neligan V3-25.4", "review_prs 6",
            "optech P2-01", "optech P2-02", "optech P2-03", "optech P2-04", "optech P2-05", "optech P2-06", "optech P2-07", "optech P2-08", "optech P2-09", "optech P2-15"]
TBLSCOPE = list(FIGSCOPE)
_IOP = "intraoperative photographs of a step with no anatomic label, sign or measurement tested on a card"
_CASE = "case photographs or scans of one patient's course; shows a result, no finding, sign, marking or step"
_POS = "operating-room positioning photograph; set-up, no finding, sign or step"
FIGSKIP = {
 "grabb9:26:26.11": "intraoperative photographs of supine exposure of the whole cranium; positioning and exposure, no sign or step tested",
 "grabb9:26:26.12": "preoperative and immediate postoperative vertex photographs of one sagittal case; result only (the scaphocephaly itself is shown by Figure 26.9 and Neligan 25.1.15)",
 "janis3:26:26.6": "caption only: the image is absent from the PDF page (weekly radiographs during distraction)",
 "janis3:26:26.7": "caption only: the image is absent from the PDF page (fronto-orbital advancement steps)",
 "michigan2:27:27.4": "Tessier classification of craniofacial clefts; no card in the collection covers Tessier clefts (a card gap, not placed)",
 "review_prs:6:6.8": "Pruzansky classification of the mandible in craniofacial microsomia; no card in the collection covers craniofacial microsomia (a card gap, not placed)",
 "review_prs:6:6.9": "Treacher Collins syndrome photograph and CT; no card in the collection covers Treacher Collins syndrome (a card gap, not placed)",
 "neligan5_3:V3-25.1:25.1.1": "historical woodcut from Vesalius (1543); no finding",
 "neligan5_3:V3-25.1:25.1.3": "palaeontological skull of the earliest known lambdoid synostosis (Middle Pleistocene); historical, no finding tested",
 "neligan5_3:V3-25.1:25.1.9": "protein-protein interaction network of candidate craniosynostosis genes; a research map, no single fact tested",
 "neligan5_3:V3-25.2:25.2.7": "virtual surgical planning of one delayed atypical coronal case; a planning method, no finding or classification",
 "neligan5_3:V3-25.2:25.2.8": "secondary contouring cranioplasty with bone cement after fronto-orbital advancement in one patient; no card on secondary contour deformity",
 "neligan5_3:V3-25.3:25.3.9": "staged treatment course of one Pfeiffer patient (surfing the bone pressure wave); " + _CASE,
 "neligan5_3:V3-25.3:25.3.13": "skull base CT of one Crouzon patient before and after fronto-orbital advancement; " + _CASE,
 "neligan5_3:V3-25.3:25.3.16": "Le Fort III midface distraction result; no card in the collection covers midface advancement in syndromic craniosynostosis (a card gap, not placed)",
 "neligan5_3:V3-25.3:25.3.17": "simulated en bloc versus segmental Le Fort III movement; no card covers midface advancement in syndromic craniosynostosis (a card gap, not placed)",
 "neligan5_3:V3-25.3:25.3.18": "drawing of Le Fort II distraction with zygoma repositioning; no card covers it (a card gap, not placed)",
 "neligan5_3:V3-25.3:25.3.19": "intraoral photographs after Le Fort III in Crouzon syndrome before orthognathic surgery; no card covers it (a card gap, not placed)",
 "neligan5_3:V3-25.3:25.3.20": "virtual plan of Le Fort I and bilateral sagittal split osteotomy for one patient; no card covers it",
 "neligan5_3:V3-25.4:25.4.2": "Jacobian brain-morphology mapping in sagittal synostosis; research imaging, no board fact",
 "neligan5_3:V3-25.4:25.4.3": "diffusion tensor imaging map in sagittal synostosis; research imaging, no board fact",
 "neligan5_3:V3-25.4:25.4.4": "functional connectivity map in sagittal synostosis; research imaging, no board fact",
 "neligan5_3:V3-25.4:25.4.5": "event-related potential waveforms; research neurophysiology, no board fact",
 "optech3:P2-01:T1": _IOP + " (scalp flap and subperiosteal dissection for fronto-orbital advancement)",
 "optech3:P2-01:T2": _IOP + " (bur hole placement)",
 "optech3:P2-01:T3": _IOP + " (supraorbital rim osteotomy sequence)",
 "optech3:P2-01:T4": "photographs of resorbable plates and their fixation; hardware, no finding",
 "optech3:P2-01:T5": "photograph of absorbable plate fixation; hardware detail, no finding",
 "optech3:P2-02:1": _CASE, "optech3:P2-02:3": _CASE, "optech3:P2-02:4": _CASE,
 "optech3:P2-02:T3": "postoperative CT of distractor orientation in one case; device detail",
 "optech3:P2-03:2": "caption only: the image is absent from the PDF page (deformational versus lambdoid posterior flattening)",
 "optech3:P2-03:6": _POS,
 "optech3:P2-03:T1": "posterior vault remodeling bone transposition; no card tests lambdoid or posterior vault surgical technique (a card gap, not placed)",
 "optech3:P2-03:T2": "posterior vault remodeling bone transposition; no card tests lambdoid or posterior vault surgical technique (a card gap, not placed)",
 "optech3:P2-03:T3": "occipital bandeau and neo-occiput; no card tests posterior vault remodeling technique (a card gap, not placed)",
 "optech3:P2-03:T4": "posterior vault osteotomy variants; no card tests posterior vault remodeling technique (a card gap, not placed)",
 "optech3:P2-04:T1": "single axial CT of a midline endocranial bone keel for osteotomy planning; planning detail",
 "optech3:P2-04:T2": "transparent CT of distraction device placement in one case; device detail",
 "optech3:P2-04:T3": "photograph of distractor extension arms; device detail",
 "optech3:P2-05:1": _CASE, "optech3:P2-05:3": _CASE,
 "optech3:P2-05:T1": _POS + " with zigzag incision marking",
 "optech3:P2-05:T2": _IOP + " (pericranial flap)",
 "optech3:P2-05:T3": _IOP + " (bandeau design)",
 "optech3:P2-05:T4": _IOP + " (bandeau bending)",
 "optech3:P2-05:T5": "temporoparietal bone flap step of total vault remodeling; no card tests this step",
 "optech3:P2-06:3": _POS + " (sphinx position)",
 "optech3:P2-06:4": "laser surface scanner used for postoperative shape monitoring; equipment",
 "optech3:P2-06:T4": _IOP + " (endoscope-assisted spring insertion variant)",
 "optech3:P2-06:T5": _IOP + " (spring fixation and head wrap)",
 "optech3:P2-07:3": _POS,
 "optech3:P2-07:T1": "osteotomy markings for transparietal distraction; no card tests distraction for sagittal synostosis (a card gap, not placed)",
 "optech3:P2-07:4": "dynamics of transparietal posterior vault distraction; no card tests this technique (a card gap, not placed)",
 "optech3:P2-07:5": "CT at full distraction in one case; result only",
 "optech3:P2-08:1": "historical drawings of Tessier's first Le Fort III; no card on Le Fort III",
 "optech3:P2-08:2": "historical drawings and skull models of Tessier's osteotomies",
 "optech3:P2-08:3": "historical case photographs of a monobloc result; result only",
 "optech3:P2-08:4": "historical case photographs of a monobloc result; result only",
 "optech3:P2-08:5": "historical long-term case photographs and cephalograms; result only",
 "optech3:P2-08:6": _CASE,
 "optech3:P2-08:7": "preoperative and postoperative photographs of one Apert patient after monobloc and bipartition; result only",
 "optech3:P2-08:T3": _IOP + " (bone work of a monobloc)",
 "optech3:P2-09:T1": _IOP + " (subperiosteal orbital dissection)",
 "optech3:P2-09:T2": "photographs of disimpaction forceps, septal osteotomy and distraction devices; instruments and devices",
 "optech3:P2-15:2": _POS + " (modified sphinx position)",
}
TBLSKIP = {
 "review_prs:6:tbl6.3": "associated anomalies in craniofacial microsomia; no card in the collection covers craniofacial microsomia (a card gap, not placed)",
 "neligan5_3:V3-25.4:tbl25.4.1": "list of neurocognitive test instruments; no classification, threshold or treatment rule",
}
NOTES += [
 "Figure rerun 2026-10-25 (U.9): Grabb, Janis, Michigan, Review of PRS, Neligan V3 25.1 to 25.4 and Operative Techniques P2-01 to P2-09 and P2-15 placed; no Text or Extra changed.",
 "Grabb Figures 26.1 and 26.2 already sit on 46 notes under pasted file names (Grabb.Smith.9th II copy…); those notes were not given a second copy.",
 "Neligan V3 prints the titles of Tables 25.1.3 and 25.1.4 swapped: 25.1.3 is titled 'Comparison between deformational plagiocephaly and lambdoid synostosis' but compares syndromic craniosynostoses, and 25.1.4 the reverse. Both are typed with the printed title and a note in parentheses.",
 "Neligan Figure 25.1.14 (emissary veins in Crouzon syndrome) is missing from the figure index; it was cropped from p975 and placed with 25.1.13.",
 "Needs.Review added to L]Pa]uPU#Z (bilateral lambdoid fusion gives turricephaly), f:)uL7ik2m (sagittal and coronal fusion gives oxycephaly) and x4Dfu-|%v= (sagittal, coronal and lambdoid fusion gives Kleeblattschädel): Neligan Table 25.1.2 gives turricephaly = bilateral coronal, oxycephaly = bilateral coronal synostosis (delayed onset), Kleeblattschädel = bicoronal and bilateral lambdoid; Janis gives oxycephaly from pansynostosis and Kleeblattschädel from synostosis of all sutures except squamosal. The cards' answers are not in the Grabb text read on 2026-10-04 either.",
 "Michigan Table 27-1 gives first appearance of the frontal sinus at 5 years old; Iu9Y6FIP2f (chapter 35) says development begins at about age 2 (Janis, Review of PRS). Table placed, card left unchanged.",
 "Review of PRS Table 6.1 prints the brachycephalic range as 81–81.5 and the next as >85.5 (a likely misprint for 81–85.5); typed as printed.",
 "Operative Techniques P2-03 gives normal cranial vault asymmetry as less than 4 mm and CVAI less than 3.5; IF3rbwu0Cp (Grabb) says 9 mm or greater is outside the normal range. Different thresholds (normal versus treatment range); left alone.",
 "Neligan Table 25.1.1 gives metopic fusion 3 to 12 months; TSc+Pd6GFJ says 3 to 9 months (Grabb). Left alone.",
 "FeMpWPOpfZ (Carpenter syndrome) has no figure of Carpenter syndrome in any book in scope; it carries Neligan Figure 25.3.2 (syndromic craniosynostosis spectrum) as a topic-level figure.",
 "Card gaps found by this rerun (figures omitted because no card exists): Tessier craniofacial clefts, Treacher Collins syndrome, craniofacial microsomia (Pruzansky classification), Le Fort III and segmental midface advancement for syndromic craniosynostosis, posterior vault remodeling and distraction technique for lambdoid and sagittal synostosis.",
]
