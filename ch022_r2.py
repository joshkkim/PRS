# =====================================================================================================
# CH 22 UPDATE RUN 2 (Card Instructions v15, sections U, 6.1, 7.0, 7.5), 2026-10-24. Executed at the end of ch022.py.
# Kim's decisions 2026-10-23: the user's collection copy (Oct 23 01:16) is current; full scope, built in passes; Grabb ch 23
# (Cleft Lip and Palate: Embryology and Genetics, no card set of its own) is folded into the ch 22 scope.
# Baseline: work/state_ch022.json was reset to the user's copy of the 11 notes the Oct 4 plan updated (the Oct 4 state is kept as
# work/state_ch022_2026-10-04.json); the 62 Oct 4 NEW cards are rebuilt from the user's copy.
# PASS 1 (this file): gap-fill cards from Grabb 22 and 23, Janis 29 to 31, Michigan 25 and 26, Review of PRS 7, PRS Essentials 10,
# the in-service cleft deck and Hoppe; every figure and table of those chapters placed or omitted.
# =====================================================================================================
import re as _re, json as _json, sqlite3 as _sq, figrun
P = os.path.expanduser("~/mnt/Anki/_ClaudeProject/chapters/plans")
SOURCES += ["2026-10-24 update run 2, pass 1: Grabb ch 22 and 23 (read in full), Janis ch 29, 30, 31 (read in full), Michigan ch 25 and 26 (read in full), "
            "Review of PRS ch 7 (read in full), PRS Essentials ch 10, ISE Cleft lip and palate deck (isegap, all open items read), Hoppe in-service review (Cleft lip/palate); "
            "figures and tables read from the pages"]
TJ29 = upd.tag("janis", 29); TJ30 = upd.tag("janis", 30); TJ31 = upd.tag("janis", 31)
TM25 = upd.tag("michigan", 25); TM26 = upd.tag("michigan", 26); TR7 = upd.tag("review", 7); TP10 = upd.tag("prs", 10)
XT = {}
G2 = " [Grabb Ch. 22]"; G3 = " [Grabb Ch. 23]"; J9 = " [Janis Ch. 29]"; J0 = " [Janis Ch. 30]"; J1 = " [Janis Ch. 31]"
M5 = " [Michigan Ch. 25]"; M6 = " [Michigan Ch. 26]"; R7 = " [Review of PRS Ch. 7]"; P0 = " [PRS Essentials Ch. 10]"
NF = "!!PSU::Needs.Figure::Cleft"; NR = "!!PSU::Needs.Review::Cleft"

# ---------------------------------------------------------------- the Oct 4 NEW cards are rebuilt from the user's copy
_gmo = _json.load(open(f"{P}/ch022_guids.json"))
_con = _sq.connect(f"file:{upd.BASE}?mode=ro&immutable=1", uri=True)
OCT4 = {}
for _c in NEW:
    _gg = _gmo[upd.norm(_c["t"])]; OCT4[_gg] = _c
    _f, _tg = _con.execute("select flds, tags from notes where guid=?", (_gg,)).fetchone(); _F = _f.split("\x1f")
    assert upd.norm(_F[0]) == upd.norm(_c["t"]), _gg
    for _kk, _ix in upd.FIDX.items():
        if _kk != "t": _c[_kk] = _F[_ix]
    _c["tags"] = list(dict.fromkeys(_c.get("tags", []) + _tg.split()))
    for _kk in [k for k, v in list(_c.items()) if v == ""]: del _c[_kk]
_con.close()
UPD = {}   # the Oct 4 UPD additions are in the reset baseline
# a raw "<3 mm" in the Oct 4 Grabb field breaks HTML stripping once a figure follows it: escape it (renders the same)
OCT4["vjF1Ruz35/"]["g"] = OCT4["vjF1Ruz35/"]["g"].replace("with <3 mm", "with &lt;3 mm")

exec(compile(open(f"{P}/ch022_lib.py").read(), "ch022_lib.py", "exec"))

def N(t, figs=(), xt=None, tags=(), **fields):
    "new card: source fields (lists are joined with <br>), then the figures and tables of `figs` appended to their columns"
    d = dict(t=t); d["tags"] = list(tags)
    for k, v in fields.items(): d[k] = "<br>".join(v) if isinstance(v, (list, tuple)) else v
    for key in figs:
        col, htm, ident, tg = K[key]
        d[col] = (d[col] + "<br>" if d.get(col) else "") + htm
        d["tags"] = list(dict.fromkeys(d["tags"] + tg))
    if xt: d["xt"] = xt
    return d
XJ9 = dict(j=TJ29); XJ0 = dict(j=TJ30); XJ1 = dict(j=TJ31); XM5 = dict(m=TM25); XM6 = dict(m=TM26)
def X(*ds):
    o = {}
    for d in ds: o.update(d)
    return o

# ---------------------------------------------------------------- source passages used on several cards
RS_G = "In RS, a micrognathic mandible causes the base of the tongue to fall back, also termed “glossoptosis,” and obstructs the retropharyngeal space, also termed “airway obstruction.” Altogether, the triad of RS consists of micrognathia, glossoptosis, and airway obstruction. Although not a requisite condition, it is thought that the misplaced tongue may hinder the palatal shelves from fusion, resulting in a U-shaped, isolated cleft of the palate, commonly associated with RS." + G3
J30_TVP = "All muscles of the velum are innervated by the pharyngeal plexus (CN IX, CN X, and contributions from CN XI), except for the TVP, which is supplied by CN V" + J0
R7_TVP = "All muscles of the velopharynx are innervated by the pharyngeal plexus (cranial nerves IX, X, and XI) except the tensor veli palatini, which is innervated by the mandibular branch of the trigeminal nerve (cranial nerve V3)" + R7
J30_SEC = "Migration and fusion of the lateral palatal processes of the maxillary prominence form the secondary palate during weeks 5–12 of gestation" + J0
J30_8WK = "At 8 weeks of gestation the lateral palatal processes are vertical and then rotate into horizontal positions, fusing from anterior to posterior as the tongue takes an inferoposterior position within the oral cavity" + J0
J31_ALG = "Consider palate re-repair, either straight-line or Furlow, for small velopharyngeal gaps (>70–90% closure). Technique choice for large velopharyngeal gaps is based on closure type: Pharyngoplasty for coronal closure, pharyngeal flap for noncoronal" + J1
I = " [ASPS in-service rationale]"; H = " [Hoppe in-service review]"; BR = "!!PSU::Board.Recall::Cleft"

NEW += [
# ---------------------------------------------------------------- embryology (Grabb 23 folded in)
N("All facial bones and the frontal bone derive from {{c1::neural crest}} cells.", ["H1", "HT231"], tags=[TG23],
  g="Often referred to as the fourth germ layer, NCCs delaminate from the ventral and dorsal neural tubes during neurulation. Structures we commonly manipulate as plastic surgeons are derived from NCCs, which include facial soft tissue, cranial nerves, and all facial bones and frontal bone (Figure 23.1; Table 23.1)." + G3,
  x="neural crest: the fourth germ layer"),
N("The nasal alae derive from the {{c1::lateral nasal}} prominences.", ["H2", "H3", "R1", "J291"], tags=[BR, TG23],
  a="The forehead, the bridge of the nose, and the root of the nose come from the FNP. The nasal alae are derived from the LNP." + I,
  g="The lateral nasal prominences fuse with the maxillary processes to form the lateral nose (eg, the nasal alae or the nasolacrimal duct) and cheek region." + G3),
N("The forehead and the bridge and root of the nose derive from the {{c1::frontonasal}} process.", ["H2", "R1", "J291"], tags=[BR, TG23],
  a=["The forehead, the bridge of the nose, and the root of the nose come from the FNP." + I, "Frontonasal process – forehead, bridge of nose, root of nose" + H],
  g="The frontonasal process is a bilateral structure that develops from the anterior neural tube and gives rise to the forehead, the bridge of the nose, and the upper part of the nasal septum." + G3),
N("The secondary palate forms from palatal shelves of the {{c1::maxillary}} prominences.", ["H5", "H2", "P1"], xt=XJ0, tags=[TG23],
  g="The secondary palate starts forming from the sixth week of embryogenesis, as two swellings arise from the oral side of the maxillary prominences, termed palatal shelves." + G3,
  j=J30_SEC),
N("The palatal shelves elevate to a horizontal position above the tongue at about the {{c1::8th}} week of development.", ["H5"], xt=XJ0, tags=[TG23],
  g="At the 8th week of development, the head expands, and the tongue moves downward, enabling the bilateral palatal shelves to elevate to a horizontal position above the dorsum of the tongue and merge with each other at the midline." + G3,
  j=J30_8WK, x="the tongue moves downward"),
N("Fusion of the palatal shelves proceeds from {{c1::anterior to posterior::anterior to posterior/posterior to anterior}}.", ["H5", "P1"], xt=X(XJ0, XM6), tags=[TR7],
  m="Fusion starts at incisive foramen and moves posteriorly. When interrupted, CP results." + M6, j=J30_8WK,
  a="Fusion of the palate proceeds from anterior to posterior as the tongue drops and the lateral palatal shelves rotate from a vertical to horizontal orientation (approximately 7th to 8th weeks of gestation)" + R7),
N("The right lateral palatal process becomes horizontal before the left, increasing the risk of a {{c1::left}}-sided cleft.", ["H5"], xt=X(XJ0, XM6),
  j="The right lateral palatal process becomes horizontal before the left process, increasing the risk of a left-sided cleft" + J0,
  m="Right lateral palatal process becomes horizontal before left, which may explain higher incidence of left-sided clefts" + M6),
N("Palatal shelf fusion takes {{c1::1 week}} longer in females, which may explain the higher incidence of cleft palate in females.", ["H5"], xt=XM6,
  m="Fusion takes 1 week longer in females, which may explain increased incidence in females" + M6),
N("Cleft lip and palate is thought to result from failure of {{c1::mesodermal penetration}}, and isolated cleft palate from failure of {{c2::epithelial fusion}}.", ["H5", "H3"], xt=XJ0,
  j="Clefts of the lip and/or palate (CL/P) and isolated palatal clefts (CPO) are pathogenetically distinct. CL/P is thought to occur secondary to failure of mesodermal penetration. CPO is thought to occur secondary to failure of epithelial fusion" + J0),
N("Reichert's cartilage is the cartilage of the {{c1::second}} pharyngeal arch, and Meckel's cartilage that of the {{c2::first}}.", ["H4", "HT231"], tags=[TG23],
  g="The first pharyngeal arch gives rise to the maxillary prominence, mandibular prominence, and Meckel’s cartilage. Reichert’s cartilage is a derivative of the second pharyngeal arch and a temporary structure that serves as a scaffold for the formation of the middle ear bones." + G3),
N("The tensor veli palatini derives from the {{c1::first}} pharyngeal arch, and the other soft palate muscles from the {{c2::fourth}}.", ["H4", "HT231", "G4"], xt=XJ0, tags=[TG23],
  j=J30_TVP, x="first arch: trigeminal<br>fourth arch: vagus"),
# ---------------------------------------------------------------- palate anatomy
N("The only velar muscle not innervated by the pharyngeal plexus is the {{c1::tensor veli palatini}}, supplied by {{c2::CN V}}.", ["J301", "R3", "M262", "G4"], xt=XJ0, tags=[TR7],
  # (palatopharyngeus card below carries both the Michigan and the Janis tag)
  j=J30_TVP, a=R7_TVP, x="mandibular branch, V3"),
N("The palatopharyngeus is innervated by the cranial part of {{c1::CN XI}} through the pharyngeal branch of the vagus.", ["M262", "J301", "R18"], xt=X(XM6, XJ0), tags=[BR],
  a=["The palatopharyngeus muscle is supplied by the cranial part of accessory (XI) nerve through the pharyngeal branch of vagus (X) nerve via the pharyngeal plexus." + I,
     "Palatopharyngeus innervated by cranial part of CN XI through pharyngeal branch of X" + H],
  m="Palatopharyngeus (CN X) a. Originates from posterior pharynx, passes through posterior tonsillar pillar, and inserts on velum" + M6,
  j="Palatopharyngeus • Arises from superior pharyngeal constrictor muscle and thyroid cartilage, passes through posterior tonsillar pillar, and inserts into posterior border of hard palate, palatal aponeurosis, and LVP • Function: Depresses soft palate; elevates and constricts oropharynx (CN XI innervated)" + J0,
  x="[JANIS: CN XI; MICHIGAN: CN X]"),
N("The levator veli palatini forms a muscular sling in the intermediate {{c1::40%}} of velar length.", ["J301", "R3", "J311", "G4"], xt=XJ0, tags=[BR],
  j="Levator veli palatini (LVP) • Originates from petrous portion of temporal bone and eustachian tube, passes inferior to musculus uvulae, and joins opposite side LVP to form a muscular sling in the intermediate 40% of velar length" + J0,
  a="The levator veli palatini muscle, in the normal palate, rests horizontally (coronally) within the middle third of the velum (soft palate) and functions as the motor of the velum." + I,
  x="IN-SERVICE: middle third of the velum"),
N("The {{c1::musculus uvulae}} is the only intrinsic muscle of the soft palate.", ["J301", "M262", "G4"], xt=XJ0,
  j="Musculus uvulae (the only intrinsic muscle of the soft palate) • Function: Upward movement and shortening of the uvula; creates a “bulge” (levator eminence, velar knee) on the nasal side of the soft palate" + J0,
  x="creates the levator eminence on the nasal side"),
N("In cleft palate, the levator veli palatini inserts abnormally onto the {{c1::posterior hard palate}} instead of decussating in the midline.", ["G4", "R3", "J302", "G17"], xt=XM6, tags=[TR7, TP10],
  a=["The levator palatini abnormally inserts onto the hard palate instead of decussating in the midline." + R7,
     "Goal to separate oral and nasal cavities, lengthen palate, and reposition muscles in proper orientation (anomalous insertion of levator veli palatini (LVP) onto the posterior edge of the hard palate rather than decussating in midline)" + P0],
  m="Instead of decussating in midline, LVP muscles oriented anteroposteriorly, inserting onto posterior margin of hard palate" + M6),
N("A unipedicled palatal flap with a divided greater palatine pedicle survives on the {{c1::lesser palatine, ascending pharyngeal, and ascending palatine}} arteries.", ["J301", "M261"], xt=XJ0,
  j="If the greater palatine artery pedicle is accidentally divided when performing a unipedicled palatal flap repair, then the flap usually survives on the posterolateral supply from the lesser palatine, ascending pharyngeal, and ascending palatine arteries." + J0),
N("The {{c1::nasopalatine}} artery passes through the incisive foramen to supply the premaxilla.", ["M261", "J301"], xt=X(XJ0, XM6),
  j="Nasopalatine artery (from the maxillary artery, via the sphenopalatine artery) and nasopalatine nerve (CN V) communicate with the greater palatine artery and nerve at the incisive foramen to supply the premaxilla" + J0,
  m="Incisive foramen, through which passes a. Nasopalatine nerve b. Sphenopalatine artery" + M6, x="from the sphenopalatine artery"),
N("The anterior pedicle of a von Langenbeck bipedicled palatal flap is supplied by the {{c1::sphenopalatine}} artery.", ["G16", "M263", "J305", "R13"], xt=XM6,
  m="Von Langenbeck repair (Fig. 26-3) a. Bipedicle mucoperiosteal flaps i. Anterior pedicle: Blood supply via sphenopalatine a. ii. Posterior pedicle: Blood supply via greater palatine a." + M6,
  g="The anterior soft tissue attachment contributes additional blood supply to the greater palatine pedicle." + G2, x="posterior pedicle: greater palatine artery"),
N("The {{c1::superior pharyngeal constrictor}} moves the lateral pharyngeal wall medially.", ["J311", "M262"], xt=X(XJ0, XM6),
  j="Superior pharyngeal constrictor • Originates from the posterior pharyngeal raphe and courses downward and forward to insert into the pterygoid hamulus, lateral pterygoid plate, pterygomaxillary ligament, mandible, and floor of the mouth • Function: Mesial movement of the lateral pharyngeal wall" + J0,
  m="Superior pharyngeal constrictor (CN X) a. Broad muscle coarses anteriorly within the pharyngeal wall b. Insertion: Velum c. Function: Medial movement of lateral pharyngeal wall" + M6),
N("Passavant's ridge is an abnormal localized {{c1::anterior::anterior/posterior}} movement of the posterior pharyngeal wall during port closure.", ["J312", "J311"], xt=XJ1,
  j="Posterior pharyngeal wall may move anteriorly and lateral pharyngeal walls may move medially to achieve port closure ▶ Passavant’s ridge is abnormal localized anterior movement of posterior pharyngeal wall during port closure" + J1),
# ---------------------------------------------------------------- lip anatomy
N("The philtral dimple is depressed because {{c1::no muscle fibers}} insert directly into the dermis in the midline.", ["G1"], xt=X(XM5, XJ9),
  m="Philtral dimple is depressed centrally because no muscle fibers directly insert into the dermis in the midline" + M5,
  j="Philtral dimple: Concavity between columns created by relative paucity of muscle fibers" + J9),
N("Orbicularis fibers decussate in the midline and insert into the dermis of the {{c1::opposite::same/opposite}} philtral column.", ["G1"], xt=X(XM5, XJ9),
  j="Orbicularis oris: Fibers decussate in midline and insert into dermis of opposite philtral column" + J9,
  m="Fibers decussate in the midline and insert into the skin lateral to the opposite philtral groove forming the philtral columns" + M5),
N("In bilateral cleft lip, the prolabium contains {{c1::no orbicularis muscle}}.", ["R2", "M251", "G5"], xt=X(XM5, XJ9), tags=[TR7],
  a="Prolabium is void of any orbicularis muscle and is often protruded forward" + R7,
  m="Total absence of orbicularis muscle in prolabial segment results in the absence of philtral dimple/columns/white ridge and median tubercle" + M5,
  j="Prolabium has no Cupid’s bow, no philtrum or philtral columns, and no orbicularis" + J9),
N("A {{c1::Simonart}} band is a skin bridge across the nasal sill of an incomplete cleft lip and contains no muscle.", ["G5", "M251", "P2"], xt=X(XM5, XJ9), tags=[TR7],
  m="Simonart’s band: Skin bridge (contains no muscle) in nasal sill across incomplete cleft" + M5,
  j="Simonart’s band • Residual skin bridge spanning upper portion of cleft lip" + J9,
  a="Incomplete: nasal sill contains some soft-tissue elements (“Simonart’s band”)" + R7),
N("Orbicularis fibers do not usually cross an incomplete cleft lip unless the bridge is at least {{c1::one-third}} the height of the lip.", ["G2", "G5"], xt=X(XJ9, XM5),
  j="TIP: The muscle does not typically cross the cleft unless the bridge is at least one-third the height of the lip." + J9,
  m="Incomplete cleft: If cleft is less than two-thirds of lip height, some superficial orbicularis fibers may traverse superior lip across the cleft" + M5),
N("A shortened columella is the hallmark of the {{c1::bilateral::unilateral/bilateral}} cleft nasal deformity.", ["R2", "M251", "G15"], xt=XM5, tags=[TR7],
  m="Shortened columella (hallmark of cleft nasal deformity)" + M5,
  a="Bilateral cleft lip (Fig. 7.2) • Orbicularis oris abnormally inserts onto the ala bilaterally • Prolabium is void of any orbicularis muscle and is often protruded forward • Severe deficiency of columellar height • Wide alar bases" + R7),
N("In the unilateral cleft nasal deformity, the cleft-side inferior turbinate is {{c1::hypertrophic}}.", ["J292", "M252", "R6"], xt=XJ9,
  j="Cleft side inferior turbinate hypertrophic" + J9),
# ---------------------------------------------------------------- classification, genetics, epidemiology
N("In the Kernahan striped-Y classification, the {{c1::incisive foramen}} is the central point, drawn as a circle.", ["J303", "G7", "R4"], xt=XJ0,
  j="Figure 30.3 caption: The circle represents the incisive foramen." + J0,
  g="The Kernahan striped-Y classification is a visual tool for documenting the extent of clefting." + G2),
N("Concordance for cleft lip with or without cleft palate is {{c1::40-50%}} in monozygotic twins and {{c2::5%}} in dizygotic twins.", ["G5", "JT291"], xt=XJ9,
  j="A positive family history increases the likelihood of recurrence (Table 29.1)" + J9),
N("Fetal exposure to phenytoin increases the rate of cleft formation {{c1::10}}-fold.", ["G5"], xt=X(XJ9, XM5),
  j="Phenytoin increases rate of cleft formation by 10-fold" + J9,
  m="Fetal exposure to substances including phenytoin, EtOH, steroids, pheno- barbital, diazepam, and isotretinoin" + M5),
N("Stickler syndrome is autosomal dominant and caused by mutation of {{c1::type 2 collagen}}.", ["GENRS", "HT232"], xt=X(XJ0, XM6), tags=[TR7],
  j="Stickler syndrome: 25% of syndromic CP ▶ Autosomal dominant ▶ Mutation in gene for type 2 collagen ▶ RS, ocular malformations, hearing loss, and arthropathies" + J0,
  m="Stickler syndrome i. Autosomal dominant ii. Mutation in type 2 collagen" + M6,
  a="Associated with Stickler syndrome (autosomal dominant inheritance, myopia, and joint problems), craniofacial microsomia, and Treacher Collins syndrome" + R7,
  g=RS_G, x="COL2A1"),
N("Ectrodactyly-ectodermal dysplasia-clefting syndrome is caused by mutation of {{c1::TP63}}.", ["HT232", "G5"], tags=[TG23],
  g="A mutation in the TP63 gene is classically associated with the triad of ectodermal dysplasia, limb malformation, and orofacial clefts. A prototype of TP63- associated diseases is the autosomal-dominant inherited ectrodactyly-ectodermal dysplasia-cleft lip/palate syndrome, known as EEC-Syndrome." + G3),
N("Popliteal pterygium syndrome is caused by autosomal dominant mutations in {{c1::IRF6}}.", ["HT232", "G5"], tags=[TG23],
  g="Van der Woude syndrome (VWS) and its phenotypical counterpart popliteal pterygium syndrome (PPS) are caused by autosomal dominant mutations in the interferon regulatory factor 6 (IRF6) gene." + G3,
  x="same gene as van der Woude syndrome<br>adds popliteal pterygium, syngnathia, syndactyly, genitourinary malformations"),
N("The cleft palate of Robin sequence is typically wide and {{c1::U::U/V}}-shaped.", ["GENRS", "G4"], xt=X(XJ0, XM6), tags=[TR7, TG23],
  j="When present, the palatal cleft is typically very wide and U-shaped compared with the V-shaped cleft of the palate without RS" + J0,
  m="Primary retrognathia. Pierre Robin sequence 1. Wide, U-shaped clefts" + M6, g=RS_G,
  a="About 60%–90% have associated cleft palate, which is typically of the soft palate and is U shaped or wide" + R7),
# ---------------------------------------------------------------- early care, team, feeding
N("Infants with isolated cleft lip can usually feed by {{c1::breast or regular bottle}}.", ["G5"], xt=XJ9,
  j="Infants with isolated cleft lip can usually be fed by breast or regular bottle" + J9),
N("The minimum core of an ACPA-accredited cleft team is a surgeon, a speech-language pathologist, and an {{c1::orthodontist}}.", ["GENTEAM", "GT221"], tags=[BR],
  a="A cleft palate and craniofacial team accredited by the American Cleft Palate-Craniofacial Association (ACPA) must have, as a minimum core, health care providers from the speech-language pathology, surgery, and orthodontics specialties." + I),
N("The rule of tens for cleft lip repair is {{c1::10 weeks}} of age, {{c1::10 pounds}}, and a hemoglobin of {{c1::10}}.", ["M253", "G11"], xt=XM5, tags=[TR7, NR],
  m="“Rule of Tens” (historical criteria) for suitability for surgery a. 10 weeks old b. 10 pounds c. Hemoglobin10 mg/dL" + M5,
  a="Often performed at 3 months of age, following the “rule of 10s”: 10 weeks, 10 g hemoglobin, 10 kg" + R7,
  x="[MICHIGAN: 10 pounds, hemoglobin 10 mg/dL; REVIEW OF PRS: 10 kg, 10 g hemoglobin]<br>[VERIFY: weight criterion, 10 pounds vs 10 kg]"),
N("An asymmetric bilateral cleft lip is best repaired in {{c1::one stage}}.", ["G5", "M251"], tags=[BR],
  a="Asymmetrical bilateral cleft lip repair can be done in one stage or two stages, and the sequencing has been controversial. However, two recent studies show convincing evidence that even for asymmetrical bilateral cleft lip repairs, a one-stage repair leads to overall better symmetry and cleft lip repair outcomes." + I),
# ---------------------------------------------------------------- presurgical orthopedics
N("Presurgical molding works because circulating maternal {{c1::estrogen}} raises {{c2::hyaluronic acid}} and keeps neonatal cartilage plastic.", ["G8", "G9"], xt=X(XJ9, XM5),
  j="TIP: These techniques are effective because of cartilaginous plasticity from circulating maternal estrogen leading to increased levels of hyaluronic acid." + J9,
  m="Takes advantage of increased plasticity of neonatal cartilage i. First 2 to 3 months of life ii. High circulating maternal estrogen" + M5),
N("The principal goal of nasoalveolar molding is to reposition and approximate the {{c1::alveolar segments}} and reshape the {{c1::nasal cartilage}}.", ["G8", "JT292"], tags=[BR, TR7],
  a=["The primary goal of nasoalveolar molding (NAM) is to reposition and approximate the alveolar segments and reshape the nasal cartilage." + I,
     "Primary goal of NAM: reposition and approximate the palate alveolar segments and reshape the nasal cartilage" + R7],
  x="no effect on midface growth"),
N("Nasolabial adhesion converts a complete cleft lip into an {{c1::incomplete}} cleft.", ["G10"], xt=X(XM5, XJ9),
  m="Lip adhesion: Suturing cleft margins together a. Incisions should be made in region that will be discarded at subsequent operation (mark key landmarks) b. Goal: Turn a complete CL into an incomplete CL" + M5,
  g="Staging consists of a preliminary nasolabial adhesion, followed approximately 3 months later by formal lip repair (Figure 22.10)." + G2,
  j="Performed at 2–3 months of age under general anesthesia" + J9, x="formal lip repair about 3 months later"),
N("Gingivoperiosteoplasty is feasible only when the alveolar segments are within about {{c1::1 mm}} of each other.", ["G15", "G8"], xt=XM6,
  m="Gingivoperiosteoplasty 1. Rarely used 2. May be indicated at time of lip repair to close alveolar segments 3. Only feasible if greater and lesser segments are within ∼1 mm of each other" + M6,
  g="GPP can be done with limited dissection and minimal effect on growth when PSOI is employed to first narrow the alveolar gap." + G2),
N("Gingivoperiosteoplasty often {{c1::does not::does/does not}} obviate later alveolar bone grafting.", ["G15"], xt=XJ9,
  g="Despite some bone generation, GPP often does not obviate the need for further bone grafting later in childhood." + G2,
  j="Benefit • Decrease the need for secondary alveolar bone grafting ■ Drawback • Potential restriction of facial growth and malocclusion due to early closure of alveolar arch" + J9),
# ---------------------------------------------------------------- unilateral lip repair
N("The {{c1::Rose-Thompson}} effect is lengthening of the lip from curvilinear paring incisions around the cleft margin.", ["G11", "M255"],
  g="The first of these modern techniques, developed by Rose and Thompson, utilized curvilinear paring incisions around the cleft margin to lengthen the incision line, a principle now known as the “Rose-Thompson effect” (Figure 22.11A)." + G2),
N("In the Fisher repair, the inferior triangle equals the difference in lip heights minus {{c1::1 mm}} for the Rose-Thompson effect.", ["M255", "G14", "J294"], xt=XM5,
  m="The difference between “a” and “b” is made up with a triangle from the cleft lip element “c.” Because of the Rose–Thomson effect, 1 mm is subtracted from triangle “c.”" + M5,
  g="The design involves straight lines with a premeasured inferior triangular flap on the lateral segment that insets into a back-cut above the white roll to correct the vertical deficiency of the medial side." + G2),
N("{{c1::Noordhoff's point}} is the vanishing point of the white roll on the lateral cleft lip segment.", ["M254", "G14", "M255"], xt=XM5,
  m="Noordhoff’s point: Vanishing point of white roll on CL segment i. Most critical and difficult point to identify ii. Should correspond to region of thickest vermillion and robust white roll" + M5,
  x="most critical and difficult point to identify"),
N("The {{c1::Noordhoff}} flap, a triangle of dry vermilion from the lateral lip element, evens vermilion height and prevents whistle deformity.", ["G12", "J293"], xt=XJ9,
  j="Noordhoff flap is a triangular flap of dry vermilion taken from lateral lip element and rotated into incision along wet–dry junction of medial lip element to even heights of medial and lateral labial elements • Prevents notching and whistle deformity" + J9,
  g="Cutting also incorporated a laterally based triangular vermillion flap to correct the discrepancy of vermillion height on the cleft and noncleft sides, a technique first described by Noordhoff." + G2),
N("In the Millard repair, the {{c1::L}} flap of lateral lip mucosa lines the lateral nasal vestibule.", ["M254", "J293"], xt=X(XM5, XJ9), tags=[BR],
  a=["The L flap is a medially based flap of mucosa from the surface of the lateral lip element. It is used to line the lateral nasal vault between the internal mucosa and the more external hair-bearing skin." + I,
     "L-flap used for sagittal expansion of nasal sidewall" + H],
  m="*Nasal lining is repaired with L-flap from mucosal portion of lateral segment (“l” is for lining) a) This is required because the cleft ala is posteriorly displaced" + M5,
  j="L flap, for lateral, is a superiorly based flap of mucosa on lateral lip element • Used to line lateral nasal vestibule" + J9,
  x="[JANIS: superiorly based; IN-SERVICE: medially based]"),
N("In the Millard repair, the {{c1::M}} flap of medial lip mucosa lines the gingivobuccal sulcus.", ["M254", "J293"], xt=X(XM5, XJ9),
  j="M flap, for mucosa or medial, is a rectangular flap of mucosa off medial lip element • Used to line gingivobuccal sulcus following release of oral mucosa" + J9,
  m="Gingivolabial sulcus is augmented with M-flap from mucosal portion of medial segment (“m” is for mucosa)" + M5),
N("In the Millard repair, the {{c1::C}} flap is used to lengthen the columella or close the nasal sill.", ["M254", "J293", "G11"], xt=XM5, tags=[TR7],
  m="C-flap (“c” is for columella) a) Rotated to create the nasal sill, or b) Used to lengthen the columella (more common)" + M5,
  a="C flap is created on the noncleft side and used to lengthen the columella" + R7, g="The C-flap closes the nasal floor." + G2),
N("The most commonly used unilateral cleft lip repair in the United States is the {{c1::Millard rotation-advancement}} repair.", ["G11", "M254", "J293", "R7"], xt=X(XM5, XJ9), tags=[TP10],
  m="*Millard (Fig. 25-4) i. Most commonly used repair currently in the United States" + M5,
  j="Rotation-advancement • Introduced by Millard in 1955 • Rotates medial lip element downward and fills resulting defect with lateral lip • Places scar along the proposed philtral column • Most commonly used method of unilateral repair" + J9,
  a="Millard rotation-advancement repair is most commonly used unilateral CL repair in USA" + P0),
N("Mulliken's modification of the rotation-advancement repair replaces the back-cut with a {{c1::columellar releasing incision}}.", ["G13"],
  g="Mulliken’s modification of the rotation advancement repair incorporates yet another triangular flap in the white roll to further lengthen the rotation flap at Cupid’s bow. Instead of a back-cut, this technique utilizes a columellar releasing incision for retrograde positioning of the medial crura without narrowing the columella (Figure 22.13)." + G2,
  x="adds a triangular flap in the white roll<br>does not narrow the columella"),
N("The {{c1::Tajima}} reverse-U incision gives open access to suspend the cleft-side lower lateral cartilage.", ["J295", "G3"], xt=XJ9,
  g="Elevating sutures can also be placed under direct visualization through an open approach using the Tajima reverse-U incision, initially described in secondary cleft rhinoplasty, or a nostril rim incision." + G2,
  j="Tajima suture (Fig. 29.5) • Infracartilaginous inverted U incision made on cleft side • Suture placed through caudal cleft side lower lateral cartilage to contralateral upper lateral cartilage • Supports lower lateral cartilage" + J9),
N("The {{c1::McComb}} technique frees the lower lateral cartilage from the skin through the cleft margins and repositions it with percutaneous transfixion sutures.", ["J296", "G3"], xt=XJ9,
  g="McComb described separating the lower lateral cartilage from the skin envelope through the medial and lateral cleft margins and repositioning the cartilage using percutaneous transfixion sutures." + G2,
  j="McComb suture (Fig. 29.6) • Placed from the skin to the middle genu of the lower lateral cartilage on the cleft side and tied over a bolster" + J9),
N("In primary tip rhinoplasty, the cleft-side alar cartilage is slightly {{c1::overcorrected}} to anticipate relapse with growth.", ["G3", "J295", "J296"],
  g="Many surgeons additionally perform some variation of primary tip rhinoplasty to elevate the alar cartilage, and to even slightly overcorrect it, anticipating the tendency for relapse with time and growth." + G2),
N("Immediate feeding after cleft lip repair {{c1::does not::does/does not}} increase complications.", ["M253"], xt=XJ9,
  j="Immediate postoperative feeding may be allowed and does not increase complications" + J9,
  x="arm restraints generally unnecessary<br>silicone gel sheeting from 1 week for 6 to 8 weeks"),
# ---------------------------------------------------------------- bilateral lip repair
N("Millard banked the lateral prolabium as {{c1::forked flaps}} for later columellar lengthening.", ["J297", "JT293", "G15"], xt=XJ9,
  g="Millard advanced bilateral CL repair by discarding prolabial vermilion as well as using the lateral aspects of the prolabium as “forked flaps” to elongate the columella." + G2,
  j="Millard used banked forked flaps from prolabium for future columellar lengthening" + J9),
N("Prolabial vermilion is discarded in bilateral cleft lip repair because it lacks {{c1::minor salivary glands}} and becomes dry and chapped.", ["M256", "G15", "R9"], xt=XM5,
  m="Prolabial white roll and vermillion are discarded; the remaining prolabial mucosa is rolled inward to reconstruct the central gingivolabial sulcus i. Prolabial vermillion lacks minor salivary glands ii. Using this tissue results in dry, chapped, keratotic “patch”" + M5,
  g="If the primary repair preserved abnormal prolabial mucosa, the resultant median tubercle is thin and chapped." + G2),
N("The modified Manchester bilateral repair reconstructs the central vermilion from the {{c1::prolabium}}.", ["J297", "JT293"], xt=XJ9,
  j="Modified Manchester repair uses white roll and vermilion from prolabium for reconstruction of Cupid’s bow and tubercle" + J9,
  x="orbicularis not reconstructed"),
# ---------------------------------------------------------------- palate repair
N("In Robin sequence, palatoplasty may be done at a slightly {{c1::older::younger/older}} age to minimize postoperative airway compromise.", ["GENRS", "GT221"], xt=XM6, tags=[TG23],
  g=["In Robin sequence, palatoplasty should be approached cautiously and potentially at a slightly older age to minimize postoperative airway compromise." + G2, RS_G],
  m="Often delay CP repair for airway concerns until further mandibular growth" + M6),
N("In wide cleft palates, infracture of the {{c1::hamulus}} brings the lateral palatal elements toward the midline.", ["G16", "M264", "R3"], xt=XM6,
  m="Infracture of the hamulus can bring lateral elements toward midline" + M6,
  g="This creates island flaps that, along with infracturing the hamulus and wide lateral dissection, enable midline closure of the most extensive clefts." + G2),
N("In wide cleft palates, osteotomy {{c1::medial::medial/lateral}} to the greater palatine foramen gains pedicle length.", ["M261", "G16"], xt=X(XM6, XJ0),
  m="Osteotomize medial to greater palatine foramen for increased pedicle length" + M6,
  j="Wide cleft closure: Vomer flaps (Fig. 30.8), oral mucosa flap islandization with greater palatine foramen osteotomy, lateral nasal mucosa relaxing incisions, staged early soft palate with late hard palate closure" + J0),
N("A nasal mucosal defect during palatoplasty is best closed or reinforced with a {{c1::buccal fat pad}} flap.", ["R15", "G19"], xt=XM6, tags=[BR],
  a="Buccal fat pad flaps are a technically simple, quick option for closure of mucosal defects in palatal closure. Their use has not been associated with significant donor site morbidity, and they are able to reach across the transverse maxillary arch, even in wide clefts, which makes them useful in closure or reinforcement of mucosal defects in palatoplasty." + I,
  g="Buccal fat is used in various ways: filling relaxing incisions to avoid the consequences of scar formation on maxillary growth, as a vascularized interposition to fill dead space between oral and nasal mucosae at the junction of the hard and soft palates where fistula risk is highest, and incorporation into the lateral extents of Furlow Z- plasty closure to minimize tension." + G2,
  m="Buccal fat pad flaps 1. Small incision made posterior to maxillary tuberosity" + M6),
N("The lingual arteries of a tongue flap run laterally within the {{c1::ventral third}} of the tongue.", ["R16"], tags=[BR, TR7],
  a=["The paired lingual arteries run laterally, primarily within the ventral third of the tongue." + I, "Blood supply to tongue runs in ventral third" + H,
     "Tongue flap: based off lingual artery; often used as the last resort because tongue must be tethered for 2 to 3 weeks" + R7],
  x="tethered for 2 to 3 weeks"),
N("A palatal fistula, by definition, lies {{c1::posterior::anterior/posterior}} to the incisive foramen.", ["P1", "G4"], xt=XJ0,
  j="Palatal fistula: By definition must occur posterior to incisive foramen ▶ Incidence: 8.6%, most at hard–soft palate junction" + J0,
  x="incidence 8.6%<br>[JANIS: 8.6%; MICHIGAN: 5% to 50%]"),
N("Velopharyngeal insufficiency follows about {{c1::20%}} of palatoplasties.", ["J311", "G18"], xt=XM6,
  m="VPI 1. Incomplete closure of velum a. Air escape through nasopharynx b. Hypernasal speech 2. 20% incidence following palatoplasty" + M6),
N("Hyponasal speech with intelligible speech after a pharyngeal flap is evaluated first with {{c1::polysomnography}}.", ["R17", "J314"], xt=XM6, tags=[BR],
  a="In this scenario, the most likely reason for hyponasal speech is an exuberant posterior pharyngeal flap that is blocking too much of the velopharyngeal complex. The two reasons to treat this are for speech issues that prevent normal interaction and obstructive sleep apnea (OSA). Given that the patient has no problems with people understanding her speech, the most reasonable next step among the choices is polysomnography to evaluate for OSA." + I,
  m="Hyponasality: Less common than VPI; related to overaggressive closure of velo- pharynx" + M6),
N("Every child with a submucous cleft palate needs a {{c1::speech evaluation}}.", ["J303", "R3"], tags=[BR, TR7],
  a=["Speech eval for all submucous cleft palate" + H,
     "Requires speech evaluation to determine symptomatology • If asymptomatic, submucous cleft palate requires no treatment. In symptomatic patients (approximately 33% of cases), palatoplasty is required." + R7],
  x="palatoplasty only if symptomatic"),
N("Velopharyngeal insufficiency after tonsillectomy suggests an occult {{c1::submucous cleft palate}}.", ["R3", "J302"], tags=[BR],
  a="Velopharyngeal insufficiency (VPI) after tonsillectomy is a rare but known complication but can occur as frequently as 1:3000 to 1:10,000 tonsillectomies. Most of these complications occur in patients with either an occult or overt submucous cleft palate." + I),
N("An unrepaired alveolar cleft results in a {{c1::posterior crossbite}}.", ["R20"], xt=XJ0, tags=[BR],
  a="Unrepaired alveolar cleft will result in  posterior crossbite" + H, j="Malocclusion: Anterior underjet, posterior crossbite" + J0),
# ---------------------------------------------------------------- velopharyngeal dysfunction
N("The nasal sounds {{c1::m, n, and ng}} need no velopharyngeal closure, so a child who says mama well may still have severe VPD.", ["J312", "J311"], xt=XJ1, tags=[BR],
  j="TIP: In American English “m,” “n,” and “ing” are nasal sounds and can be made well with VPD—a child who can say “mama” well may have severe VPD." + J1,
  a="Velopharyngeal competence, the ability to completely close the velopharyngeal sphincter, is required for the normal production of all but the nasal consonants (in English: /m/, /n/, and /ng/)." + I),
N("Cleft resonance errors tend to need {{c1::surgery}}, whereas articulation errors are treated with {{c2::speech therapy}}.", ["J312"], xt=XJ1,
  j=["TIP: Resonance errors tend to need surgery." + J1, "TIP: Articulation errors tend to be treated with speech therapy." + J1]),
N("The most common compensatory articulation error in children with cleft palate is the {{c1::glottal stop}}.", ["J311"], xt=XM6, tags=[TR7],
  a="Glottal stop substitutions: Most common type of compensatory articulation errors seen in children with cleft palate or history of VPD, produced by adducting vocal folds together and abruptly releasing pressure beneath to create the sound of an oral pressure consonant." + R7,
  m="Patient develops maladaptive compensatory substitutions of abnormal for normal sounds in order to be understood, especially a. Pharyngeal fricatives b. Glottal stops" + M6),
N("Velopharyngeal {{c1::insufficiency}} is caused by a tissue deficit, and velopharyngeal {{c2::incompetence}} by a neuromuscular deficit.", ["J311", "J312"], xt=XJ1, tags=[TR7],
  j="Velopharyngeal incompetence: VPD caused by neuromuscular deﬁcit • Velopharyngeal insuﬃciency: VPD caused by tissue deﬁcit" + J1,
  a="VPI: inadequate closure of velopharyngeal port secondary to anatomic or structural defects (e.g., clefts, postsurgical cicatrix) 7. Velopharyngeal incompetence: inability to close velopharyngeal port secondary to neuromuscular or neurologic deficits" + R7),
N("Nasoendoscopy shows the velopharyngeal {{c1::closure pattern}}.", ["J312"], xt=XJ1, tags=[TR7],
  j=["TIP: Nasoendoscopy shows closure pattern." + J1, "Nasoendoscopy: Can be performed from 5 years of age" + J1, "TIP: Lateral ﬂuoroscopy can show the gap size as well as velar muscle position." + J1],
  a="Video nasal endoscopy: best initial tool for diagnosis of VPD" + R7,
  x="from about 5 years<br>lateral videofluoroscopy: gap size and velar muscle position"),
N("{{c1::Nasometry}} measures nasalance, the ratio of sound amplitude through the nasal and oral microphones.", ["J311"], xt=XJ1,
  j="Nasometry ▶ A device is worn consisting of a horizontal separator plate against the skin between the mouth and nose, which has a microphone on either side of the plate ▶ The ratio of sound amplitude through the nasal and oral microphones, the nasalance, is measured and compared to a standard dataset for each speech sound" + J1),
N("Tonsils and adenoids are removed {{c1::3 months}} before pharyngoplasty.", ["J313", "R18"], xt=XJ1,
  j="Tonsils and adenoids should be removed 3 months prior to pharyngoplasty to allow adequate ﬂap raising and inset" + J1),
N("The width of a pharyngeal flap is determined by the degree of {{c1::lateral pharyngeal wall}} motion.", ["R17", "J314"], tags=[BR],
  a=["The width of the flap is based on the degree of lateral pharyngeal wall motion." + I, "Good lateral pharyngeal wall motion – pharyngeal flap; width determined by amount of lateral motion" + H]),
N("Obstructive sleep apnea is more frequent after a {{c1::pharyngeal flap::pharyngeal flap/sphincter pharyngoplasty}} than after a sphincter pharyngoplasty.", ["R17", "R18"], xt=XJ1,
  j="Obstructive sleep apnea (OSA) • Pharyngeal ﬂap: 23% at 1 month and 21% at 12 months had elevated Obstructive Apnea Index • Pharyngoplasty: 15% at 1 month and 6.3% at 12 months had elevated Obstructive Apnea Index" + J1),
N("VPD with a small velopharyngeal gap is treated with {{c1::palate re-repair}}, straight-line or Furlow.", ["G18", "J304", "J312"], xt=XJ1, tags=[BR],
  j=J31_ALG,
  a="This particular patient has vaulting of the velum, indicative of anterior placement of the levator veli palatini muscles, and also appears to have good palatal elevation. Both of these make him a promising candidate for a conversion Furlow palatoplasty." + I,
  x="small gap: over 70-90% closure"),
N("VPD with a short but well-elevating palate is treated with palatal lengthening using {{c1::buccal myomucosal}} flaps.", ["G19", "R14"], xt=XJ1, tags=[BR],
  a="The patient described, who has great palate function but a short palate, is an ideal candidate for buccinator musculomucosal flaps rather than a pharyngoplasty, which may lead to obstructive sleep apnea." + I,
  j="For large gap and short but highly mobile palate consider palatal lengthening with buccal myomucosal ﬂaps" + J1,
  x="lengthens the velum by over 1.5 cm"),
N("Obstructive sleep apnea from cleft midface hypoplasia during {{c1::mixed dentition}} is treated first with CPAP.", ["R21"], tags=[BR, TR7],
  a=["The patient is in mixed dentition, and a Le Fort I level surgery would risk permanent injury to his unerupted adult teeth." + I,
     "CPAP is an appropriate first treatment when maxillary advancement surgery is contraindicated (e.g., during mixed dentition when orthognathic surgery could injure unerupted permanent teeth)" + R7],
  x="Le Fort I risks unerupted permanent teeth"),
# ---------------------------------------------------------------- alveolar, dental, orthognathic
N("The most common complication of iliac crest bone grafting for an alveolar cleft is donor-site {{c1::pain}}.", [], tags=[BR, TR7, NF],
  a=["The primary disadvantage of iliac crest bone grafting is postoperative pain in the donor site, as there is no donor site morbidity with demineralized bone matrix (DBM)." + I,
     "Most common complication following iliac crest bone grafting is pain" + R7]),
N("The most common complication of BMP-2 in alveolar cleft repair is severe prolonged {{c1::edema}}.", [], tags=[BR, NF],
  a="An analysis of 17 randomized controlled trials of BMP-2 showed that severe prolonged edema was the most common complication, in some cases requiring steroid treatment or reoperation or leading to wound dehiscence. The use of recombinant human bone morphogenetic protein-2 (rhBMP-2) in patients younger than 18 years of age remains off-label." + I,
  x="off-label under 18 years"),
N("After alveolar bone grafting, a missing lateral incisor is best replaced with an {{c1::osseointegrated implant}}.", [], tags=[BR, TR7, NF],
  a=["Alveolar bone grafting during the mixed dentition phase restores adequate bone support for subsequent placement of an endosseous titanium implant, to which a permanent crown may then be attached." + I,
     "Alveolar bone grafting during mixed dentition restores bone support for eventual placement of osseointegrated implant and permanent crown" + R7]),
N("The most common dental anomaly in cleft lip and palate is tooth {{c1::agenesis}}, and the second is {{c2::supernumerary teeth}}.", [], tags=[BR, TR7, NF],
  a=["Agenesis is the most prevalent anomaly found typically in greater than 50% of patients. The most commonly affected tooth is the permanent lateral incisor on the cleft side. Supernumerary teeth are the second most frequently occurring dental anomaly." + I,
     "Tooth agenesis • Most common dental anomaly in cleft patients (>50%) • Most commonly affects the permanent lateral incisor on the cleft side • Supranumery teeth • Second most common dental anomaly in cleft patients" + R7]),
N("Le Fort I advancement widens the {{c1::alar base}} and {{c2::increases::increases/decreases}} the nasolabial angle.", ["R21"], tags=[BR, TR7],
  a=["Additionally, as the bony platform of the caudal piriform region is advanced, the alar base widens, and the tip rotates cephalad, increasing the nasolabial angle." + I,
     "LeFort I osteotomy with advancement and lengthening results in the following changes to facial appearance: • Increased midface projection, increased upper lip vermillion fullness, decreased upper lip height, decreased depth of nasolabial folds, increased tooth show, alar base widening, and nasal tip rotation with increased nasolabial angle" + R7],
  x="also increased tooth show, decreased upper lip height"),
N("Cleft midface hypoplasia causes a class {{c1::III}} malocclusion, corrected by maxillary advancement rather than mandibular setback.", ["R20", "R21", "R22"], xt=XM6, tags=[BR, TR7],
  m="*Patients may require orthognathic surgery in adolescence (Le Fort I advancement; see Chapter 29) for midface hypoplasia and class III malocclusion" + M6,
  a=["Orofacial clefting and class III occlusion – maxillary advancement (DO if > 6-8mm)" + H,
     "Performing a mandibular setback is not appropriate because she has normal mandibular projection." + I]),
N("Distraction should be considered instead of Le Fort I advancement when the maxillary movement exceeds {{c1::1 cm}}.", ["R21", "RT72"], tags=[BR, TR7, NR],
  a=["Many advocate limiting movements to less than 1 cm to reduce risk of relapse, nonunion, and/or instability • In situations requiring movements greater than 1 cm, distraction should be considered" + R7,
     "Orofacial clefting and class III occlusion – maxillary advancement (DO if > 6-8mm)" + H],
  x="REVIEW OF PRS: over 1 cm<br>HOPPE: over 6 to 8 mm<br>REVIEW OF PRS TABLE 7.2: over 12 mm<br>[VERIFY: distraction threshold differs between sources]"),
N("Orthognathic surgery precedes definitive cleft rhinoplasty because Le Fort osteotomy advances the {{c1::anterior nasal spine}} and widens the alar bases.", ["R21", "R6", "GT221"],
  g="If orthognathic surgery is indicated, this should be completed first, because Le Fort osteotomy advances the anterior nasal spine and nasal tip and widens the alar bases." + G2),
N("Cleft lip and palate has a pathophysiology separate from {{c1::Tessier}} facial clefts.", ["R23"], xt=XM5, tags=[TR7],
  m="In addition, CLP has a separate pathophysiology from Tessier facial clefts (see Chapter 27)" + M5),
]

# ---------------------------------------------------------------- additive updates to existing notes
def A(guid, **kw):
    if guid in OCT4:   # an Oct 4 card is a NEW row of this plan: add to the card itself
        c = OCT4[guid]
        c["tags"] = list(dict.fromkeys(c.get("tags", []) + kw.pop("tags_add", [])))
        for k, v in kw.items(): c[k] = (c[k] + "<br>" if c.get(k) else "") + v
        return
    d = UPD.setdefault(guid, {}); a = d.setdefault("add", {})
    if "tags_add" in kw: d["tags_add"] = list(dict.fromkeys(d.get("tags_add", []) + kw.pop("tags_add")))
    for k, v in kw.items(): a[k] = (a[k] + "<br>" if a.get(k) else "") + v

A("Mw&c(g3J<V", a="Studies using three-dimensional CT scanning have demonstrated five consistent findings in unilateral cleft lip nasal deformity: / The columellar base is deviated to the noncleft side / The cleft-side alar base is more posterior than the noncleft-side alar base / The noncleft-side alar base is farther from the midline than the cleft-side alar base / The cleft-side piriform margin is farther posterior than the noncleft-side piriform margin / The angle made by the medial and lateral crura would be more obtuse on the cleft side" + I,
  m="Subluxed lower lateral cartilage with alar base displaced cephalad and pos- teriorly" + M5, tags_add=[BR, TM25])
A("QQxuWcO/yP", j="Middle ear function: Incidence of otitis media in patients with cleft palate is 97%. Incidence of hearing loss is 50%." + J0, tags_add=[TJ30])
A("ym[F(|js$)", j="The presence of a cleft palate prevents the creation of adequate suction • Effective nipple is soft and has a cross-cut or several holes • Haberman nipple ▶ One-way valve separates nipple from bottle" + J9,
  m="May require Haberman bottle or cross-cut nipple to reduce the work of feeding, especially with CP" + M5, tags_add=[TJ29, TM25])
A("HntOpxAxec", a="The most likely cause of this child’s persistent hypernasality is hypotonia of the muscles involved in speech. Because this is neurogenic, it will be difficult to correct with surgery, so the best option becomes a palatal elevator used when talking to close off the nose posteriorly by pushing up the posterior soft palate." + I,
  j="Palatal lift: Used for with long, supple palate in patients with neuromotor dysfunction ▶ Velopharyngeal obturator: Used in patients with short, scarred palates" + J1, tags_add=[BR, TJ31])
A("MyiJ]p65yb", j="Internal carotid arteries can be abnormally medialized in 22q11. Magnetic resonance angiography (MRA) prior to pharyngoplasty or pharyngeal flap should be considered" + J1,
  a="Take care when dissecting the flap in patients with velocardiofacial syndrome because of risk for medialization of carotid vessels" + R7, tags_add=[TJ31, TR7])
A("mZjXssO5tO", a="If asymptomatic, submucous cleft palate requires no treatment. In symptomatic patients (approximately 33% of cases), palatoplasty is required. A common technique includes the Furlow double-opposing Z-plasty" + R7,
  x="REVIEW OF PRS: symptomatic in about 33%", tags_add=[TR7, BR])
A("7cOzWP2+2z", a="It is preferable to perform the bone graft after the deciduous teeth are gone, but before the tooth is fully erupted. An appropriate time to perform the bone graft is when the canine is crowning." + I,
  m="*Performed prior to eruption of permanent dentition (~7 years of age)" + M6, tags_add=[TM26])
A("J+SS1KQTkt", j="Following midface advancement (0–20% reported rates following LeFort I)" + J1,
  a="A Le Fort I procedure is needed in 25 to 40% of patients with cleft lip and palate, and velopharyngeal insufficiency (VPI) is often seen postoperatively." + I, tags_add=[BR, TJ31])
A("LsUY7SyFVe", a="With a “bow tie” pattern seen on the nasoendoscopy, the patient is an ideal candidate for sphincter pharyngoplasty, which will bring the lateral walls in more centrally, so the velum and pharynx can close off the velopharyngeal port." + I,
  j=J31_ALG, m="DSP i. Dynamic technique ii. *Superiorly based myomucosal flaps from posterior tonsillar pillar flaps (palatopharyngeus m.) iii. Crossed and overlapped (to variable degrees) in midline iv. Indicated with absent or minimal medial excursion of lateral walls v. Appears as a single port" + M6,
  tags_add=[TJ31, TM26])
A("H8vDuP1o75", j=J31_ALG, a="Posterior pharyngeal flap • Useful when there is good lateral wall motion and poor posterior wall motion" + R7, tags_add=[TJ31, TR7])
A("eP2hqx9/eZ", j="Philtral ﬂap is marked 3–4 mm wide between peaks of Cupid’s bow and 2 mm wide at columellar–labial junction" + J9,
  a="The length of philtral flap is typically set at 6 to 7 mm, with a width of 2 mm at columellar-labial junction, and 3.5 to 4 mm between Cupid’s bow peaks" + R7,
  x="[GRABB: 4 mm peak to peak; JANIS: 3 to 4 mm; REVIEW OF PRS: 3.5 to 4 mm]", tags_add=[TJ29, TR7])
A("2WTwR5Ucbl", a="Late palate repair (after age 18 months) is associated with worse speech outcomes, higher fistula rates, more hypernasality and VPI, and more likely to require additional speech surgery later in life" + R7, tags_add=[TR7])
A("K@M`>d,PQ(", x="[GRABB: 4%; JANIS: one affected parent 3-5%]")
A("EHHUVQaq,]", x="[GRABB: 17%; PRS ESSENTIALS: 16%]")
A("25C410TabX", j="CL/P has a variable racial distribution • High: Asian and Native American, approximately 1:450 • Intermediate: Caucasian, approximately 1:1000 • Low: African American, approximately 0.5:1000" + J9, tags_add=[TJ29])
A("gQW5PoKsIi", j="Dynamic sphincter (Orticochea/Jackson) pharyngoplasty: The posterior tonsillar pillars containing palatopharyngeus are used to create the pharyngoplasty, inset above C1. Palatopharyngeus contracts during speech and assists in closure of the velopharynx" + J1, tags_add=[TJ31])
for _g in ("GPHXqAzQfa", "2+b3X7YRGx", "l3+cxk9Yda"): A(_g, g=RS_G, tags_add=[TG23])
A("2+b3X7YRGx", m="Prone positioning to relieve glossoptosis and airway obstruction" + M6, tags_add=[TM26])
# Oct 4 cards whose figure comes from Neligan V3-21 in pass 2 (Abbe flap, whistle deformity, alveolar bone grafting, dentition)
for _g in ("NR3qodiqny", "rCKonbFwCy", "7cOzWP2+2z", "y2RhE+rDFJ", "DJSla0fgMa", "b8lr0wRJ7c"): A(_g, tags_add=[NF])
# Anki added the leech tag to this note in the user's copy on 2026-10-18; the working copy predates it: carry it over
A("eQmsSYB:bV", tags_add=["leech"])

# ---------------------------------------------------------------- figures and tables for every chapter note (most relevant first)
TL = ["y@*`Xd~Jr[", "OIMKElHJkP", "N1`U{{L+7t", "J{[I<@mRsV", "F0_B#(P]my", "AmkI?[m8~j", "eQmsSYB:bV", "bd=jj8j%%6", "lGGzv@6]h~", "t(X[S8hWcM"]
ASSIGN = {g: ["JT292", "RT72"] for g in TL}
ASSIGN.update({
 "Q8y*].Y(w!": ["G1", "G2"], "lw~cqIb{o^": ["G2"], "Mw&c(g3J<V": ["G3", "J292", "M252", "R6"], "xJRXf!2qcs": ["G3", "J292", "M252", "R6"],
 "k8|MkllNd|": ["R2", "M251"], "M]&,6u:UO*": ["R2"], "GX`=dGFO]7": ["GT221"],
 ":Vd6ZP5Km": ["P1", "H5", "G4", "J303", "R4"], "l2t:#)#XVR": ["P1", "H5", "G7", "R4"], "wK[@QCXJjt": ["P1", "H5", "G7", "R4"],
 "LTH_~]t+))": ["G4", "J301", "M262", "R3", "J311"], "mm)dG~1/kT": ["G4", "J311", "J301", "M262", "R3"], "M99L$PT`M,": ["G4", "J301", "M262", "R3"],
 "fnZ,f#3C>{": ["M261", "J301"], "o9WQ]8sD.c": ["M261", "J301", "G4"], "Iev_oguZv{": ["G4", "J302", "P3"], "b!=Q3]>]#c": ["G4", "M261", "P3"],
 "qu4xRt0Yv-": ["G4", "R3", "J302"],
 "M3E4Ooq0FK": ["G6", "H6", "R5", "P3"], "qV^/}HyT;$": ["G6", "H6", "R5", "P3"], "KRx}{`)(#R": ["G6", "H6", "R5", "P3"], "i%=fnGTbkC": ["G6", "H6", "R5", "P3"],
 "fb]Jg#)$e^": ["G5"], "N{u!CTo`3[": ["H6"], "zj^md*eJ/7": ["G5", "M251", "P2"],
 "K@M`>d,PQ(": ["JT291", "PT1"], "b@6uj,kflG": ["JT291", "PT1"], "EHHUVQaq,]": ["JT291", "PT1"],
 "sl1|pXj]Q4": ["PT1"], "dY{5);5M_|": ["PT1"], "i(Gvr=k+$U": ["PT1"], "zOG3:ldw0>": ["PT1"],
 "ym[F(|js$)": ["G4"], "FqAf=V/hoa": ["J303"], "C3Z1?#W*@u": ["M261", "J301"], "MyiJ]p65yb": ["R17", "J314"],
 # Oct 4 cards
 "npn4KcOW51": ["J291", "H2", "H3", "R1"], "8flpXSriUz": ["H2", "H3", "R1", "J291"], "NSKhbxRoF9": ["H5", "H3", "J291"],
 "GPHXqAzQfa": ["GENRS"], "2+b3X7YRGx": ["GENRS"], "l3+cxk9Yda": ["GENRS", "HT232"],
 "olY/ABBYp8": ["HT232", "G5"], "3V+XHrwIxf": ["G5", "HT232"], "VK/88Thkz4": ["G5", "HT232"], "Ra7XVxZkmV": ["G4", "HT232"],
 "25C410TabX": ["G5", "RT71"], "fkEKmL2k2E": ["H6"], "KeOSoMDIp2": ["G5", "M251"], "uT0njEcROC": ["G7", "R4", "J303"], "vjF1Ruz35/": ["G5", "M251", "P2"],
 "z+jvS4Rt2k": ["G8", "JT292"], "IZ00aisESv": ["G8", "R2"], "/lfMes3IdQ": ["G9"], "4btmvswyfT": ["G10", "G8"], "90EWqxssI5": ["G15"],
 "PGaGgReK5l": ["G11", "GT221", "JT292", "RT72"], "H+TLfEwPKu": ["G11", "M254", "J293", "R7", "R8"], "a+z7Pv5hb6": ["G12"],
 "swrJRygYWn": ["G14", "J294", "M255"], "qQixTZdxWB": ["G11"], "MKMnskcr/r": ["G11", "M254", "J293"],
 "iYSztJ1xFs": ["G15", "M256", "R9", "JT293"], "eP2hqx9/eZ": ["G15", "R9", "R10", "J297", "M256"], "o6jyX6GFNc": ["G15", "R10"],
 "ExDKv5eScD": ["G5", "P3"], "NR3qodiqny": [], "rCKonbFwCy": [],
 "2WTwR5Ucbl": ["G16", "GT221", "JT292", "RT72"], "syPyifc71l": ["G16", "GT221"], "yvnuLHDn9/": ["G16", "J305", "M263", "R13"],
 "QsPZc1iVKU": ["G16", "J306"], "PjJ98lapLw": ["G16", "J307", "R12", "M263"], "WSbJtSUK/R": ["J308", "R11"],
 "iii6gUU5be": ["G17", "R12", "M263", "R3"], "L9iEtJ80EQ": ["G18", "J304", "M264", "R11"], "sy+aTyaMNo": ["P1"], "irp+4eaS4v": ["G18", "J304"],
 "uVzsvGbhHa": ["G19", "R14", "R15"], "QQxuWcO/yP": ["R3", "G4"], "P7JljpfOXY": ["R3"], "O9WdGiFZ/2": ["J301", "R3", "G4", "M262"],
 "mZjXssO5tO": ["J303"], "7cOzWP2+2z": ["GT221", "JT292", "RT72"], "y2RhE+rDFJ": [], "DJSla0fgMa": ["GT221"], "b8lr0wRJ7c": [],
 "kp9PfTTiOh": ["R21", "R20"], "J+SS1KQTkt": ["R21"], "Te0kr0mJL3": ["R19"], "hAx0Pu7jkj": ["J311"],
 "H8vDuP1o75": ["R17", "J314", "J312"], "LsUY7SyFVe": ["R18", "J313", "J312"], "gQW5PoKsIi": ["R18", "J313", "M262", "J301"],
 "374pNEyguE": ["R17", "J314"], "Gc7U7vBiII": ["R17", "R18"], "vTlL/o0t6I": ["G18", "J312"], "HntOpxAxec": ["J311"],
 # notes of the Oct 4 plan tagged elsewhere
 "gpOjBbyfpZ": ["M253"],
})
figrun.apply(22, NEW, UPD, K, ASSIGN, strict=False)

FIGSCOPE = ["grabb 22", "grabb 23", "janis 29", "janis 30", "janis 31", "michigan 25", "michigan 26", "review_prs 7", "prs_essentials 10"]
TBLSCOPE = list(FIGSCOPE)
FIGSKIP = {}
FIGUSED = {"grabb9:22:22.2": "Grabb.Smith.9th II copy-d392f6ac8316f81aa00fd262a521fa09d85be8e5.png",
           "grabb9:22:22.3": "Grabb.Smith.9th II copy-691c116f14ec974abed03c4889c64432aa57c421.png",
           "grabb9:22:22.4": "Grabb.Smith.9th II copy-fbfdba8f16075bd8c02ccc2a0970beabce8c7805.png"}
TBLSKIP = {"grabb9:23:tbl23.3": "catalogue of candidate genes for nonsyndromic cleft lip and palate with OMIM numbers and animal models; no threshold or classification (IRF6, the one gene a card tests, is carded from the text and Table 23.2)"}
TBLUSED = {}
NOTES += [
 "2026-10-24 run 2 pass 1. Baseline reset: work/state_ch022.json now holds the user's copy (Oct 23) of the 11 notes the Oct 4 plan updated; the Oct 4 state is kept as state_ch022_2026-10-04.json. The 62 Oct 4 NEW cards are rebuilt from the user's copy.",
 "Grabb ch 23 has no card set. Kim chose to fold it into this run: its figures and tables are in the scope, and embryology and genetics cards from it carry the Grabb 23 tag beside the ch 22 tag and cite [Grabb Ch. 23].",
 "Grabb Figures 22.2, 22.3 and 22.4 were already on the hand-written notes as pasted screenshots (Grabb.Smith.9th II copy-*.png); those files are reused (FIGUSED) and no second copy ships.",
 "The ten timeline notes already carry Kim's own recreation of Grabb Table 22.1 in Extra (content as the book; en dashes, '18+ y' for '18+ years', semicolons for line breaks). Left unchanged and the book table not added to them, so the table does not show twice; it is placed on the other timing cards.",
 "Review of PRS ch 7 is a combined chapter (clefts and orthognathic surgery). Its orthognathic and Tessier figures (7.19 to 7.23) were placed on the cleft orthognathic cards and on a Tessier distinction card; place them again on Grabb 29 and 30 cards when those chapters are carded.",
 "Grabb ch 32 (Management of Velopharyngeal Dysfunction) has no card set; VPD cards stay under ch 22 as in the Oct 4 run. A Grabb 32 run would add its figures and the Grabb text.",
 "Discrepancies recorded on cards: rule of tens weight (Michigan 10 pounds vs Review of PRS 10 kg), distraction threshold (Review 1 cm, Hoppe 6 to 8 mm, Review Table 7.2 12 mm), L flap base (Janis superiorly, in-service medially), philtral width at Cupid's bow (Grabb 4, Janis 3 to 4, Review 3.5 to 4 mm), palatopharyngeus nerve (in-service cranial XI via X, Michigan X), LVP sling (Janis intermediate 40%, in-service middle third), fistula rate (Janis 8.6%, Michigan 5 to 50%).",
 "Not carded (recorded only): syndromic share differs between Grabb ch 22 (15% of CL, up to 50% of CP) and Grabb ch 23 (35% of CL/P, 45% of CPO) and Janis (13.8% and 41.8%); Review of PRS says the septum deviates toward the cleft side (the posterior septum, which Grabb describes as convex toward the cleft); Review of PRS calls the 22q11 immune defect B-cell; Hoppe lists the levator as most important for eustachian tube function while Grabb gives the tensor.",
 "Janis prints Figure 31.3 as sphincter pharyngoplasty and 31.4 as posterior pharyngeal flap, but its text cites them the other way round; captions kept as printed (the drawings match the captions).",
 "Four ISE alveolar and dental cards are tagged Needs.Figure in pass 1; pass 2 (Neligan V3-21, alveolar bone grafting and dental) is to place a figure on them and remove the tag.",
 "Michigan prints the rule-of-tens hemoglobin as 10 mg/dL; quoted as printed.",
]
