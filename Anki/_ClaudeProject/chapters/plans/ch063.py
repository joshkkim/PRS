import sys, os; sys.path.insert(0, os.path.expanduser("~/mnt/Anki/_ClaudeProject/scripts")); import upd
SOURCES = ["Grabb ch63", "ISE Breast reduction deck (2010-2024)", "Hoppe in-service review: Breast Reduction"]
G = " [Grabb Ch. 63]"; I = " [ASPS in-service rationale]"; H = " [Hoppe in-service review]"
XT = {}
BR = "!!PSU::Board.Recall::Breast.Reduction"
def fig(n, cap, w=420): return f'Figure {n}. {cap}<br><img src="GrabbSmith9_ch63_fig{n}.png" style="width: {w}px;">'
F2 = fig("63.2", "Preoperative markings for an inferior pedicle technique with a keyhole pattern skin resection.", 380)
F13 = fig("63.13", "Potential complications following breast reduction.", 520)
FOOT = "The breast footprint is defined by the upper breast border (level of the indentation between the preaxillary fold and the breast), the medial breast border fixed over the sternum, the inferior breast border fixed at the IMF, and the lateral breast border generally ending at the anterior axillary line."+G
VASC = "The primary blood supply arises from the internal mammary artery traveling deep in the chest, which then perforates the breast parenchyma to supply the skin and NAC. The internal mammary artery perforators run with venae comitantes; however, a majority of the breast venous system is superficial, traveling superomedially."+G
NERV = "The sensory innervation of the mammary region originates in the superficial cervical plexus and intercostal nerves. The innervation of the NAC is derived directly from the anterolateral and anteromedial fourth intercostal nerves, although the third through sixth intercostal nerves can also contribute to its sensitivity."+G

NEW = [
# ---------------- evaluation
dict(t="The prevalence of macromastia in adult women is as high as {{c1::5%}}.", g="The prevalence of macromastia in the adult female population can be as high as 5% and as such remains one of the most common procedures performed by plastic surgeons."+G),
dict(t="Breast hypertrophy results from abnormal end-organ responsiveness to {{c1::estrogen}}, with normal hormone levels and receptor numbers.",
     a="Abnormal end-organ responsiveness to estrogen is the predominant factor leading to breast hypertrophy. It has been demonstrated that normal levels of estrogen, progesterone, and prolactin exist in patients with breast hypertrophy. These patients also have a normal number of estrogen receptors."+I, tags=[BR]),
dict(t="In breast development, estrogen drives {{c1::ductal}} proliferation and progesterone drives {{c2::glandular}} proliferation.",
     a="In general, estrogen causes ductal proliferation, while progesterone causes glandular proliferations. Progesterone is similarly responsible for periductal stromal development."+I, tags=[BR]),
dict(t="The shoulder girdle muscle that hypertrophies in macromastia is the {{c1::trapezius}}.",
     a="It is the unique function of the trapezius to square the shoulders that makes it most vulnerable in mammary hypertrophy; because of the extra work this requires, it often becomes hypertrophic."+I),
dict(t="Before breast reduction, a screening mammogram is obtained in women aged {{c1::40}} years and older.", x="35 and older with a family or personal history of breast cancer",
     g="Patients may need an updated mammogram based on routine screening recommendations starting at 40 years old, although women with a strong family history may undergo earlier mammograms."+G,
     a="All women aged 35 years and older with positive family history or personal history of breast cancer should have a screening mammogram before surgery; if there is no family history, women aged 40 years and older should have a screening mammogram before surgery."+I, tags=[BR]),
dict(t="Weight should be stable for {{c1::6 months}} before breast reduction.", g="History of recent weight loss (generally recommend weight stability for 6 months)."+G),
dict(t="The first imaging study for a palpable breast mass in a woman under 30 is {{c1::ultrasound}}, and at 40 or older it is {{c2::diagnostic mammography}}.",
     a="Diagnostic mammography is the initial imaging modality of choice for a clinically detected palpable breast mass in a woman aged 40 years or older. For a woman under the age of 30 years, breast ultrasonography would be the first choice. For a woman aged 30 to 39 years, either modality would be acceptable for initial evaluation."+I),
dict(t="Atypical ductal hyperplasia found on core needle biopsy requires {{c1::excisional biopsy}} before breast reduction.", x="atypia carries a three- to five-fold increase in breast cancer risk",
     a="National Comprehensive Cancer Network (NCCN) protocol recommends excisional biopsy following detection of the following high risk lesions: papillomas with atypia, atypical ductal hyperplasia (ADH), atypical lobular hyperplasia (ALH), and ductal carcinoma in situ (DCIS)."+I+"<br>There is an approximately three-fold to five-fold increase in the risk for breast cancer in patients who have had biopsy-proven atypia."+I),
# ---------------- markings and technique
dict(t="The most common breast reduction technique in the United States is the {{c1::inferior}} pedicle with {{c2::Wise-pattern}} skin excision.",
     g="Most performed in the United States is a technique involving the inferior pedicle with Wise-pattern skin excision for large, pendulous breasts."+G+"<br>"+F2, tags=[BR]),
dict(t="In breast reduction markings, the new nipple lies {{c1::21 to 24}} cm from the sternal notch.", x="10 to 12 cm from the upper breast border",
     g="The SN-N measurements should be between 21 and 24 cm or 10 and 12 cm from the UBB. It is advised to err on the side of a lower NAC, avoiding a high placement as this is challenging to correct and bothersome to patients with areolar visibility in clothing."+G+"<br>"+F2),
dict(t="A nipple-areolar complex placed too {{c1::high}} is the marking error that is hardest to correct after breast reduction.",
     g="It is advised to err on the side of a lower NAC, avoiding a high placement as this is challenging to correct and bothersome to patients with areolar visibility in clothing."+G, tags=[BR]),
dict(t="The vertical limbs of the Wise pattern are marked {{c1::8 to 9}} cm long from the proposed nipple position.",
     g="Vertical limbs are marked extending inferiorly from the NAC approximately 8 to 9 cm from the proposed nipple position."+G+"<br>"+F2),
dict(t="In a vertical-pattern reduction the new nipple is marked slightly {{c1::lower}}, because closing the limbs raises it.",
     g="The closure of the splayed vertical limbs will raise the NAC higher than marked and the vertical skin pattern will increase the N-IMF; therefore, mark the new NAC slightly lower than anticipated."+G),
dict(t="In a vertical-pattern reduction the limbs meet {{c1::1 to 3}} cm above the inframammary fold.",
     g="Vertical limbs converge and meet at the bottom of the breast at a point ranging from 1 to 3 cm above the IMF, depending on breast size, and this will be where the skin incision ends."+G),
dict(t="The periareolar round-block breast reduction was described by {{c1::Benelli}} in 1990.",
     g="A periareolar technique described by Benelli in 1990 includes a central mound pedicle with the theoretical benefit of a less conspicuous scar."+G),
dict(t="The base of an inferior or superomedial reduction pedicle typically measures {{c1::8 to 10}} cm.",
     g="The width typically measures 8 to 10 cm (or can follow a 3:1 ratio of length vs width of the pedicle), biasing the center point of the pedicle to the medial half of the breast to preserve the aesthetic goal of medial fullness."+G),
dict(t="During inset, a superomedial pedicle rotates about {{c1::90}} degrees.", g="This correlates to a base approximately 8 to 10 cm in diameter. Note that the NAC will eventually rotate approximately 90°."+G),
dict(t="A superomedial pedicle with vertical skin resection suits patients with good skin elasticity and {{c1::small to medium}} breasts.",
     g="This option is ideal for patients with good skin elasticity, medium- to small-sized breasts, and a moderate N-IMF distance; the vertical component obviates the need for the horizontal excision of an inverted T."+G),
dict(t="About {{c1::60%}} of breast blood flow comes from the internal mammary artery.", x="second and third anterior perforators are dominant",
     a="Almost 60% of the blood flow to the breast is from the internal mammary artery. The second and third anterior perforating branches are most dominant. In a superomedial pedicle both the second and third descending branches are captured in the pedicle."+I, tags=[BR]),
dict(t="The lateral cutaneous branch of the fourth intercostal nerve runs deep on the {{c1::pectoral fascia}} before turning anteriorly to the nipple.",
     a="Innervation from the lateral cutaneous branches runs deep within the pectoral fascia before sharply turning in an anterior direction to innervate the nipple from its deep aspect."+I, tags=[BR]),
dict(t="Injecting a dilute epinephrine wetting solution in breast reduction reduces {{c1::blood loss}} without changing hematoma rates.",
     a="Injection of a dilute epinephrine wetting agent can significantly reduce blood loss. No change in operative time, risk for infection, hematoma or postoperative bleeding, or drainage outputs has been shown."+I),
# ---------------- complications
dict(t="The most common complication of breast reduction is {{c1::delayed wound healing}}.", x="21.6% in the BRAVO study, overall complication rate 43%",
     a="In the 2005 prospective, multicenter trial of 179 patients by Cunningham, Gear, Kerrigan and Collins, reduction mammaplasty had an overall complication rate of 43%. The most common complication was delayed wound healing (21.6%), followed by spitting sutures (9.2%), hematoma (3.7%), nipple necrosis (3.6%)."+I,
     g="Wound healing problems are a common complication after reduction mammoplasty, most likely occurring at the trifurcation point. This can be as high as 22%, although most literature suggests 10%."+G+"<br>"+F13, tags=[BR]),
dict(t="The variable most strongly tied to complications after breast reduction is {{c1::resection weight}}.", x="resection weight does not predict symptom relief",
     a="Analysis associated resection weight as the sole variable for increased risk of complications and with absolute number of complications (greater than 847 g). Each 10-fold increase in resection weight increased the risk of complication 4.8 times and increased the risk of delayed healing 11.6 times."+I+"<br>Although insurance companies often use resection weight as a criterion for coverage, resection weight is not necessarily associated with relief of symptoms."+I, tags=[BR]),
dict(t="The seroma rate after breast reduction is under {{c1::2%}}.", g="The rate of seroma remains low, <2%."+G),
dict(t="Nipple-areolar sensation decreases in about {{c1::19%}} of breasts after reduction.", x="unchanged in 74%, increased in 7.3%",
     g="In a large series by Payton et al., NAC sensation was decreased in 19% of breasts, unchanged in 74%, and increased in 7.3%."+G),
dict(t="Nipple ischemia recognized during inset in a breast reduction is first managed by {{c1::releasing the sutures}} and reassessing the pedicle.", x="a clearly nonviable nipple is converted to a free nipple graft",
     a="If nipple ischemia is noted at the time of surgery during inset, stitches should be released and vascularity reevaluated."+I,
     g="If recognized intraoperatively, perfusion may be improved with repositioning of the pedicle or greater removal of the tissue to place less compression on the pedicle. If the NAC is clearly not viable, it should be removed and secured as a free nipple graft."+G, tags=[BR]),
dict(t="A hard, nontender breast lump 6 weeks after reduction mammaplasty is most likely {{c1::fat necrosis}}.", x="evaluated with mammography and ultrasound",
     a="A patient presenting with a hard, nontender lump 6 weeks after reduction mammaplasty is most likely to have fat necrosis. This is usually the result of vascular compromise to areas of the parenchyma associated with hemorrhagic necrosis."+I, tags=[BR]),
dict(t="On mammography, fat necrosis shows {{c1::coarse dystrophic}} calcifications, whereas malignancy shows linear branching or pleomorphic calcifications.", x="oil cysts are round eggshell, fibroadenomas popcorn-like",
     a="Malignant: casting (linear and branching) or pleomorphic (granular). Benign: popcorn-like (fibroadenoma), large rod-like (secretory), round eggshell (oil cysts), dystrophic/coarse (fat necrosis)."+H, tags=[BR]),
dict(t="Milky discharge from both breasts after breast surgery is {{c1::galactorrhea}}, which is treated with bromocriptine.", x="from stimulated prolactin secretion",
     a="The postoperative finding of milky discharge from both breasts suggests galactorrhea, a rare but known complication after breast surgery. The etiology of galactorrhea can be multifactorial, with stimulation of prolactin secretion as the pathophysiologic basis of the symptoms. Treatment with bromocryptine is usually undertaken."+I),
dict(t="In a secondary breast reduction with the nipple already well positioned, tissue is removed by {{c1::wedge excision}} without creating a new pedicle.",
     g="If the NAC is in the appropriate position, a vertical or horizontal wedge can be excised without new creation of a pedicle. If NAC transposition is required, an inferior pedicle is the most reliable option."+G),
# ---------------- cancer
dict(t="Occult breast cancer is found in about {{c1::1%}} or fewer of reduction mammaplasty specimens.", x="reported range 0.06% to 5.45%, higher in symmetry reductions after contralateral cancer",
     a="The histologic finding is consistent with a diagnosis of ductal carcinoma in situ (DCIS). The incidence of occult breast cancer in reduction mammaplasty specimens most closely approximates 1%."+I+"<br>Incidentally discovering occult breast cancer was much higher in women undergoing symmetry procedures (5.5 vs. 0.4%) versus those undergoing reduction mammaplasty for symptomatic macromastia."+I, tags=[BR]),
dict(t="Breast reduction lowers the subsequent risk of breast cancer by about {{c1::30%}}.", x="prophylactic mastectomy lowers it by as much as 90%",
     a="The breast cancer rates in patients undergoing reduction mammaplasty have consistently been decreased by about 30%. This differs from prophylactic mastectomy, which lowers the rate by as much as 90%."+I, tags=[BR]),
dict(t="Ductal carcinoma in situ requires an excision margin of at least {{c1::2 mm}}.", x="then adjuvant radiation, or completion mastectomy",
     a="Ductal carcinoma in situ (DCIS) requires excision with margin greater than or equal to 2 mm for adequate extirpation. Because this patient has adequate margins with the breast reduction specimen, she would only require adjuvant radiation therapy unless she elects to have completion mastectomy."+I),
# ---------------- adolescent
dict(t="Reduction for juvenile breast hypertrophy is performed after breast size has been stable for about {{c1::1 year}}.",
     a="When bilateral enlargement that is grossly out of proportion occurs at menarche, it is termed juvenile hypertrophy. After the enlargement has stabilized for approximately 1 year, the treatment is surgical."+I+"<br>Reduction mammoplasty indicated in juvenile hypertrophy if stable for 12 months."+H, tags=[BR]),
dict(t="The histology of juvenile breast hypertrophy shows a predominance of {{c1::stromal}} tissue.",
     a="The patient is presenting with juvenile (virginal) hypertrophy of the breast. In this patient, the growth of the breast is due to the hypertrophy of the stromal component of the breast tissue. The histology of the breast will demonstrate a predominance of stromal tissue."+I),
dict(t="The most common breast neoplasm in adolescent girls is the {{c1::fibroadenoma}}.", x="giant fibroadenomas exceed 5 cm and are enucleated",
     a="This patient has a fibroadenoma, the most common breast neoplasm in adolescent females. Giant fibroadenoma are typically solitary, firm, nontender, and present as a rapid asymmetric breast enlargement. These lesions are larger than 5 cm. These lesions are typically treated with enucleation using breast reduction techniques for optimal symmetry with the contralateral breast."+I, tags=[BR]),
dict(t="Accessory breast tissue arises from failure of the embryonic {{c1::ectodermal ridge}} to involute along the milk line.",
     a="Accessory breast tissue, or polymastia, results from incomplete involution of the ectodermal ridge outside the main mammary buds. Accessory breast tissue typically occurs along the embryonic milk line and often enlarges during periods of hormonal stimulation, such as puberty."+I),
]

UPD = {
 "g:3xrSYGd=": dict(add=dict(g="The goals of reduction mammaplasty include (1) volume reduction for pain and symptomatic relief, (2) improvement in aesthetic breast shape, and (3) preservation of sensation to the nipple-areolar complex (NAC)."+G)),
 "iP9Jhv_;C": dict(add=dict(g="Breast development begins at 5 to 6 weeks as mammary ridges regress to form the primary breast bud."+G)),
 "AVs?+ny5:}": dict(add=dict(g=FOOT)), "z&3H>>&)9V": dict(add=dict(g=FOOT)), "M[%AqSVe44": dict(add=dict(g=FOOT)), "O+I8#uC&M!": dict(add=dict(g=FOOT)),
 "tz#FG!qIo,": dict(add=dict(g="The areola is a typically circular, pigmented region approximately 40 mm in diameter with irregularly distributed protrusions, named Morgagni tubercles."+G)),
 "n58OH#NIN7": dict(add=dict(g="The areola is a typically circular, pigmented region approximately 40 mm in diameter with irregularly distributed protrusions, named Morgagni tubercles."+G)),
 "Ovgq*L;gs}": dict(add=dict(g=VASC, a="Although the internal mammary artery, anterior intercostal arteries, lateral thoracic arteries, and thoracoacromial artery all supply the nipple-areola complex (NAC), the internal mammary artery provides the most consistent contribution."+I), tags_add=[BR]),
 "ik?,oU(</E": dict(add=dict(g=VASC)), "xUDxg6yMtQ": dict(add=dict(g=VASC)),
 "OYunJrs:i!": dict(add=dict(g=NERV)), "Ko*ATA{k/?": dict(add=dict(g=NERV)), "D}Y&&K|3D+": dict(add=dict(g=NERV)),
 "KG.}FYeHZV": dict(add=dict(g="A periareolar technique described by Benelli in 1990 includes a central mound pedicle with the theoretical benefit of a less conspicuous scar. This design can have the downside of flattening the breast mound."+G)),
 "m7|eeUcbig": dict(add=dict(g="A periareolar technique described by Benelli in 1990 includes a central mound pedicle with the theoretical benefit of a less conspicuous scar. This design can have the downside of flattening the breast mound."+G)),
 "C;558n*Z4|": dict(add=dict(g="The Pitanguy point is the location of the new NAC determined by the IMF transposed onto the anterior breast along the meridian line."+G)),
 "wQ#LBO*F/X": dict(add=dict(g="The Pitanguy point is the location of the new NAC determined by the IMF transposed onto the anterior breast along the meridian line."+G)),
 "I9NPAp>9k`": dict(add=dict(g="The width typically measures 8 to 10 cm (or can follow a 3:1 ratio of length vs width of the pedicle)."+G)),
 "I9Lpl#r>BI": dict(add=dict(a="Reduction mammaplasty with a superior pedicle that involves resection of the tissue at the base of the breast is associated with a higher risk of injury to the nerve branches that innervate the nipple-areolar complex. The superior pedicle resects both the medial and lateral innervations to the nipple."+I), tags_add=[BR]),
 "IN)`v#!WHV": dict(add=dict(a="The major blood supply from a superomedial pedicle to the nipple is the first through fourth perforators of the internal thoracic artery. The second perforating branch is considered the principal vessel."+I), tags_add=[BR]),
 "l!z<89#_rV": dict(add=dict(g="Free nipple grafting (FNG) may be indicated when the patient’s anatomy and pedicle length will not accommodate adequate NAC perfusion or if there is an extremely high volume of reduction."+G)),
 "fnK:Cjz:j{": dict(add=dict(g="Additionally FNG will be insensate and often hypopigmented in darker Fitzpatrick skin types."+G)),
 "c`m=SXsP%h": dict(add=dict(g="Additionally FNG will be insensate and often hypopigmented in darker Fitzpatrick skin types."+G)),
}
DUP_OK = []
NOTES = [
 "Grabb question 1 answer key letter (c, amputation and free nipple graft) disagrees with its own explanation (inferior pedicle with Wise pattern); no card was built on the key.",
 "Occult cancer incidence in reduction specimens: in-service rationales give about 1% and a range of 0.06% to 5.45%; Hoppe review gives 0.2%.",
 "Hand card AVs?+ny5:} (upper breast footprint border at the second rib or clavicle) differs from Grabb 9e wording (upper breast border at the preaxillary fold indentation); Grabb sentence added, text left unchanged.",
 "Janis ch54 and Michigan ch36 were not mined in this run.",
]
