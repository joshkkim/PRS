import sys, os; sys.path.insert(0, os.path.expanduser("~/mnt/Anki/_ClaudeProject/scripts")); import upd
SOURCES = ["Grabb ch35", "ISE Maxillofacial and Mandible deck (2010-2024)", "Hoppe in-service review: Maxillofacial, Mandible"]
G = " [Grabb Ch. 35]"; I = " [ASPS in-service rationale]"; H = " [Hoppe in-service review]"
XT = {}
BR = "!!PSU::Board.Recall::Facial.Trauma"
def fig(n, cap, w=520): return f'Figure {n}. {cap}<br><img src="GrabbSmith9_ch35_fig{n}.png" style="width: {w}px;">'
F12 = fig("35.12", "Angle fractures can be treated with a Champy miniplate (A) or an inferior border plate fixed bicortically (B). Comminuted fractures should be treated with a large plate with locking screws.")
F10 = fig("35.10", "General approach toward fracture fixation.")
FN = "The five branches of the facial nerve (cranial nerve VII—temporal/frontal, zygomatic, buccal, marginal mandibular, and cervical) should be tested individually. This is done by asking the patient to raise their eyebrows (temporal/frontal), squeeze their eyes shut (zygomatic), puff out their cheeks (buccal), smile (buccal, marginal mandibular), and pout (marginal mandibular, cervical)."+G

NEW = [
# ---------------- evaluation and skull
dict(t="An earlier sign of traumatic optic neuropathy than an afferent pupillary defect is {{c1::red color desaturation}}.",
     g="Afferent pupillary defect should be tested. This is unfortunately a late finding for optic nerve injury. Red color desaturation is an earlier finding for traumatic optic neuropathy and is easily tested."+G, tags=[BR]),
dict(t="A Marcus Gunn pupil is a relative {{c1::afferent}} pupillary defect from a lesion of the {{c2::optic nerve}} or severe retinal disease.", x="detected with the swinging flashlight test",
     a="A Marcus Gunn pupil is a relative afferent pupillary defect caused by a lesion of the optic nerve (between the retina and the optic chiasm) or severe retinal disease. It is observed during the swinging-flashlight test."+I, tags=[BR]),
dict(t="Blood in the anterior chamber of the eye after facial trauma is a {{c1::hyphema}} and requires emergent ophthalmology consultation.",
     a="Hyphema is marked by presence of blood in the anterior chamber and is an emergent concern. It can lead to permanent damage to the vision."+I, tags=[BR]),
dict(t="Suspected facial fracture is imaged with a noncontrast thin-cut maxillofacial CT with cuts of {{c1::1 mm}} or less.",
     g="If a facial fracture is suspected on clinical examination, a noncontrast, thin cut (1 mm or less) maxillofacial computed tomography (CT) should be obtained."+G),
dict(t="A growing skull fracture in a child results from an underlying {{c1::dural}} tear, which prevents the fracture from healing.",
     g="Children with orbital roof fractures should be monitored due to possible growing skull fractures. Dural pulsations in this area can prevent bone healing and result in a clinically significant defect as the child grows."+G,
     a="Growing skull fractures occur in children. If a child sustains a fracture that appears linear but has an underlying dural injury, then the fracture may fail to heal. As the skull continues to grow, so does the cranial defect."+I, tags=[BR]),
dict(t="Facial palsy after temporal bone fracture is explored if there is no improvement by {{c1::3 months}}.", x="corticosteroids reduce edema-related compression",
     g="Treatment with corticosteroids can help decrease edema-related compression. If nerve function worsens, or no improvement is seen at 3 months post injury, intervention to explore followed by decompression and/or repair of the nerve should be performed."+G),
dict(t="The most common complication of temporal bone fracture is {{c1::cerebrospinal fluid leak}}, followed by facial nerve injury.",
     a="Cerebrospinal fluid leak is the most common complication of a temporal bone injury. The majority of these will resolve spontaneously within a week. Facial nerve injury is the second most common injury."+I),
dict(t="Pulsatile proptosis, chemosis, and an orbital bruit after skull base fracture indicate a {{c1::carotid-cavernous fistula}}.",
     a="This case described represents the classic presentation of a posttraumatic carotid-cavernous fistula (CCF). Symptoms include pulsatile proptosis, ocular and orbital erythema, chemosis, diplopia, headaches, and visual loss."+I, tags=[BR]),
dict(t="Nasotracheal intubation is contraindicated in the presence of a {{c1::skull base}} fracture.",
     a="Of the options listed, base of skull fracture is the only contraindication to nasal intubation. In these patients, there is a risk of the nasotracheal tube passing through the cribriform plate into the frontal lobes of the brain."+I, tags=[BR]),
dict(t="After securing the airway, the first step for massive oronasal hemorrhage in facial trauma is {{c1::nasal packing}}.", x="then maxillomandibular fixation, then angiographic embolization",
     a="After establishing an airway, the best first step to controlling massive oronasal hemorrhage is nasal packing. Emergent transcatheter arterial embolization, when available, is highly effective in identifying and controlling oronasal hemorrhage when packing has failed to do so."+I, tags=[BR]),
dict(t="Cervical spine injury accompanies about {{c1::5%}} of mandible fractures.", x="reported range 4.4% to 10%",
     a="An isolated mandible fracture had a 5.1% relationship with a cervical spine injury."+I+"<br>CSI with mandible fractures have been reported in 4.4 to 10% of cases."+I, tags=[BR]),
# ---------------- frontal sinus, nose, orbit, midface
dict(t="The most common cause of failed closed reduction of a nasal fracture is an unrecognized {{c1::septal fracture}}.",
     a="One of the most important causes of failure of closed reduction to address the nasal fracture is simultaneous nasoseptal fracture. Murray, et al. found 30 to 40% residual nasal deformity after closed reduction."+I, tags=[BR]),
dict(t="The bone that forms most of the orbital floor is the {{c1::maxilla}}.",
     a="Most isolated orbital fractures involve the orbital floor, a majority of which is made up of the maxillary bone. The maxillary bone is quite thin behind the infraorbital rim, and is perforated by the infraorbital nerve passing in a canal below it."+I, tags=[BR]),
dict(t="A medial orbital wall fracture through the lamina papyracea can entrap the {{c1::medial rectus}}, restricting lateral gaze.",
     a="The lamina papyracea of the ethmoid bone contributes to the medial orbital wall. Fractures of the medial wall may result in medial rectus entrapment and restriction with lateral gaze."+I),
dict(t="An isolated medial orbital wall fracture is approached through a {{c1::transcaruncular}} incision.", x="dissection passes between the medial orbital septum and Horner muscle",
     a="The CT scan shows an isolated medial wall fracture with entrapment of the medial rectus muscle. The transcaruncular approach can be used for isolated medial wall surgery or combined with a retroseptal transconjunctival approach to the orbital floor."+I+"<br>The appropriate plane of dissection is between the medial orbital septum and Horner muscle to expose the periosteum immediately posterior to the posterior lacrimal crest."+I),
dict(t="A pediatric orbital floor fracture with muscle entrapment should be repaired within {{c1::24 hours}}.",
     a="Unlike adult fractures, significant delays for surgery in children, especially more than 7 days after injury, is associated with varying degrees of diplopia. Many consider this pathology an emergency and should be treated within 24 hours."+I, tags=[BR]),
dict(t="Enophthalmos appears when bony orbital volume increases by more than {{c1::5%}}.",
     a="If the anatomical volume of the bony orbit is increased as a result of fracture displacement following trauma or inadequate restoration of the normal anatomy, patients may develop enophthalmos. This may be seen with an increase in volume in excess of 5%."+I, tags=[BR]),
dict(t="Transconjunctival approaches to the orbit carry a risk of {{c1::entropion}}, whereas transcutaneous approaches risk ectropion.",
     g="Transcutaneous approaches to the orbit have a higher risk of ectropion compared with transconjunctival approaches. Among the subciliary, subtarsal, and infraorbital approaches, subciliary has the highest risk for ectropion. Transconjunctival approaches have the risk of developing entropion."+G),
dict(t="The most reliable landmark for reduction of a zygomaticomaxillary complex fracture is the {{c1::lateral orbital wall}}.", x="the zygomaticosphenoid suture",
     a="When surgically reducing a zygomaticomaxillary complex (ZMC) fracture (tripod fracture), the surgeon uses multiple landmarks to confirm adequate reduction. The lateral orbital sidewall is the most reliable landmark as it is a three-dimensional landmark (junction of frontal bone, sphenoid, and zygoma)."+I, tags=[BR]),
dict(t="Epiphora follows repair of naso-orbito-ethmoid fractures in at least {{c1::50%}} of patients, and about half of it resolves.",
     a="Postoperative epiphora can be very common and is present in at least 50% of patients who have undergone open reduction and internal fixation (ORIF) of an NOE fracture. After 3 to 6 months approximately half of this epiphora resolves."+I),
dict(t="For medial canthopexy, transnasal wires are placed {{c1::posterior and superior}} to the posterior lacrimal crest.", x="overcorrection is essentially impossible",
     a="Overcorrection with this procedure is essentially impossible, and every effort should be made to prevent relapse and recurrent telecanthus. To this end, the transnasal wires containing the medial canthus should be placed through drill holes positioned posterior and superior to the lacrimal fossa."+I, tags=[BR]),
dict(t="Malocclusion from a maxillary fracture that has healed for 8 weeks requires a {{c1::Le Fort I osteotomy}}, not fixation alone.",
     a="Because the patient is 8 weeks out from the injury, the fracture lines are immobile and a Le Fort I osteotomy and maxillomandibular fixation would be required to correct the malocclusion."+I),
# ---------------- mandible
dict(t="The mandibular fracture site with the highest complication rate is the {{c1::angle}}.",
     g="Fractures at this site due to the unique anatomy and load mechanics have the highest incidence of complications."+G+"<br>"+F12, tags=[BR]),
dict(t="A simple mandibular angle fracture is fixed with a single miniplate along the {{c1::external oblique ridge}}, the Champy technique.", x="one plate has fewer complications than two",
     g="Fixation of a simple fracture through the mandibular angle can be achieved with a miniplate across the oblique ridge (Champy plate), leaving the inferior border to be stabilized from the natural compressive forces of the musculature acting on the region."+G+"<br>"+F12,
     a="In multiple studies, the use of a single plate along either the oblique ridge or the lateral cortex demonstrates the lowest incidence of complications for this type of fracture. Specifically, placement of two mini-plates has been associated with an increased risk for postoperative complication."+I, tags=[BR]),
dict(t="A third molar in the line of an angle fracture is extracted if it is {{c1::fractured}} or prevents reduction.",
     g="Extraction of the third molar should be considered if it prevents adequate reduction or is fractured."+G),
dict(t="The external approach to the mandibular angle through a Risdon incision risks the {{c1::marginal mandibular}} nerve.", x="incision 2 cm below the mandibular border, dissection deep to the investing fascia",
     g="External approaches such as a Risdon incision can provide better exposure and access but at the trade-off of an external scar and increased risk for injury of the marginal mandibular branch of the facial nerve."+G,
     a="The submandibular approach to facial fractures involves incising the skin 2 cm below the mandibular border, dividing the platysma and dissecting deep to the investing fascia, just above the submandibular gland."+I),
dict(t="Posterior to the facial vessels, the marginal mandibular nerve runs within {{c1::1 cm below}} the mandibular border.", x="anterior to the facial vessels it runs above the border",
     a="In several cadaveric studies, the nerve consistently coursed within 1 cm below the mandibular border posterior to the facial vessels, and above the mandibular border anterior to the facial vessels."+I, tags=[BR]),
dict(t="The least common mandibular fracture site is the {{c1::ramus}}.", g="Ramus fracture is the most uncommon of the mandibular fractures."+G),
dict(t="Bilateral subcondylar fractures produce an {{c1::anterior open bite}}.", x="loss of posterior mandibular height with premature molar contact",
     g="Displaced condylar fracture results in loss of posterior mandibular height. When this occurs bilaterally, it results in premature contact of the molars bilaterally and an open bite."+G,
     a="Anterior open bite, also known as apertognathia, is vertical separation of the maxillary and mandibular anterior teeth. It is caused by premature contact of the posterior molars, most commonly following bilateral subcondylar mandible fracture."+I, tags=[BR]),
dict(t="A unilateral subcondylar fracture produces premature contact on the fractured side and an open bite on the {{c1::contralateral}} side.", x="chin deviates toward the fractured side on opening",
     g="Unilateral displaced condylar fractures result in premature contact of teeth on the affected side only resulting in a contralateral open bite."+G,
     a="A displaced right subcondylar fracture usually presents with a left open bite."+I, tags=[BR]),
dict(t="In a subcondylar fracture the condylar segment is pulled anteromedially by the {{c1::lateral pterygoid}} muscle.",
     a="Anteromedial displacement of the condylar segment out of the glenoid fossa occurs secondary to pull from the lateral pterygoid muscle, which normally functions in anterior translation of the condyle across the articular eminence of the temporal bone during wide mouth opening."+I, tags=[BR]),
dict(t="Intracapsular condylar head fractures are treated closed with a {{c1::short}} course of maxillomandibular fixation and early motion.", x="prevents ankylosis",
     g="Fractures of the condyle head involving the joint surface is treated with a much shorter course of MMF, with early motion to encourage remodeling of the condyle within the joint and prevent ankylosis."+G,
     a="Open reduction and internal fixation of isolated intracapsular fractures of the mandible condyles is not recommended—the fragments are too small to provide reliable hardware fixation."+I, tags=[BR]),
dict(t="Open treatment of condylar fractures is favored when they are {{c1::bilateral}}, severely displaced, or occlusion cannot be restored closed.",
     g="Open treatment should, however, be more strongly considered in bilateral condylar fractures, in severely displaced fractures such as translocation to the middle cranial fossa, or in case of inability to achieve appropriate occlusion via the closed approach."+G),
dict(t="The best surgical access to a subcondylar fracture is the {{c1::retromandibular}} approach.",
     g="Condylar neck or subcondylar fractures may warrant open treatment, which can be performed via an external incision with retromandibular or preauricular approach."+G,
     a="Retromandibular incision provides best access to subcondylar fracture."+H),
dict(t="Pediatric condylar fractures are treated {{c1::closed}} because the condyle is a mandibular growth center.",
     a="Condylar fractures in children can predispose to facial growth disturbance and temporomandibular joint dysfunction. Open reduction and plating of the mandible is generally avoided in this age group to avoid injury to tooth buds."+I+"<br>The mandible growth centers are located in the condyle and posterior aspect of the ascending ramus of the mandible."+I, tags=[BR]),
dict(t="The most common pediatric mandibular fracture site is the {{c1::condyle}}.", a="Most common pediatric fracture is condyle, then angle, then body, then ramus."+H, tags=[BR]),
dict(t="An atrophic edentulous mandible fracture is treated with {{c1::load-bearing}} fixation using a reconstruction plate.", x="dentures or a Gunning splint are used if maxillomandibular fixation is needed",
     g="Edentulous patients particularly in the geriatric population provide a unique challenge. Owing to the poor quality of bone and risk of nonunion, rigid fixation with reconstructive plates is recommended. Due to the absence of teeth, splints such as a gunning splint should be fashioned or the patient’s dentures used."+G,
     a="In load-bearing osteosynthesis, the plate (or external fixator) assumes all the forces of mandibular function at the fracture site. Common clinical indications include comminuted fractures."+I, tags=[BR]),
dict(t="Severely comminuted mandible fractures from gunshot wounds are stabilized with {{c1::external fixation}} to avoid devascularizing fragments.",
     g="In these cases, external fixation spanning the injured segment of bone should be considered to avoid the risk of further devascularization of the bony segments."+G,
     a="In severely comminuted fractures of the mandible, the viability of the bony fragments depends on the blood supply from the periosteum and periosteal vessels. Significant periosteal stripping during an open repair would place these patients at risk for necrosis and bony resorption."+I),
dict(t="The most common complication after mandibular fracture repair is {{c1::infection}}.", x="rigid fixation is maintained while the infection is drained",
     a="Postoperative infections are the most common complication after mandibular fracture repair, with an incidence ranging from 0.4 to 32%. It is important that rigid internal fixation be maintained until the bone fracture segments have ossified."+I, tags=[BR]),
dict(t="A pathologic mandible fracture from osteoradionecrosis is treated with {{c1::resection and free fibula}} reconstruction.", x="most often follows tooth extraction",
     a="The most common cause of pathologic fracture after radiation therapy in the mandible is tooth extraction, usually the third molar, and a subsequent angle injury. With a large, multi-decade experience in the use of osseous free flaps, especially the fibular flap, these cases are now routinely managed by resection of the affected bone and immediate reconstruction."+I, tags=[BR]),
dict(t="Asymptomatic exposed bone from bisphosphonate-related osteonecrosis of the jaw is managed with {{c1::antiseptic mouth rinses}} and oral hygiene.",
     a="This patient has osteonecrosis of the jaw secondary to bisphosphonate medication. The appropriate next step in management is to begin antiseptic mouth rinses in addition to stressing good dental hygiene."+I),
# ---------------- panfacial
dict(t="In panfacial fractures, when oral and nasal intubation are not viable, the airway options are tracheostomy or {{c1::submental}} intubation.",
     g="Appropriate airway management at the time of surgery can be challenging as both oral and nasal intubations are often not viable options. A tracheostomy or submental intubation should be considered."+G+"<br>"+F10),
dict(t="Untreated panfacial fractures heal with a face that is {{c1::wide}} and underprojected.",
     g="Strong consideration to restore facial width and projection should be kept as important in operative goals. Untreated panfacial fractures tend to heal with a wide, underprojected facial appearance."+G+"<br>"+F10),
# ---------------- soft tissue
dict(t="Facial nerve branches lacerated {{c1::medial}} to the midpupillary line are not repaired because of distal arborization.", x="some sources use the lateral canthus as the landmark",
     g="Facial nerve injuries medial to the midpupillary line are unlikely to be successfully repaired primarily, due to arborization of the nerve branches into the mimetic muscles. Nerve injuries lateral to the midpupillary line can be identified, and outcome can be optimized with proper nerve coaptation."+G, tags=[BR]),
dict(t="Distal ends of a transected facial nerve can be stimulated for only {{c1::72 hours}} after injury.",
     g="A 72-hour window is available for primary nerve coaptation from the time of injury, as after this time period, the transected nerve endings can no longer be stimulated to elicit any movements, making it difficult to identify the injured nerve."+G, tags=[BR]),
dict(t="A cheek laceration with buccal branch weakness requires cannulation of the {{c1::Stensen duct}} to exclude duct injury.", x="papilla lies opposite the maxillary second molar",
     g="Midfacial lacerations that breach the SMAS and are associated with facial nerve injuries warrant cannulation and injection of the Stensen duct to rule out any parotid duct injury."+G,
     a="A small amount of methylene blue dye injected via an intravenous catheter, introduced through the ductal papilla in the mouth opposite the maxillary second molar, may be effective in identifying lacerations."+I, tags=[BR]),
dict(t="A lacerated parotid duct is repaired microsurgically over a {{c1::stent}}.",
     g="If the parotid duct is injured, it should be stented with Silastic tubing or pediatric feeding catheter, depending on age of the patient, and repaired using microsurgical techniques."+G,
     a="Whenever possible, it is best to repair lacerations primarily using fine suture (eg, 8-0 nylon) over a stent. If the duct cannot be repaired because of extensive damage, ligation of the duct can be considered."+I, tags=[BR]),
dict(t="A posttraumatic sialocele is first managed {{c1::conservatively}} with aspiration, pressure dressing, and antisialagogues.", x="aspirate amylase over 1000 U/L confirms saliva",
     a="At this time, the accepted initial treatment of sialocele and cutaneous fistula is conservative management. This includes pressure dressings, repeated aspirations, limited intake by mouth, and the use of antisialagogues to decrease salivary flow. Most studies have shown that most sialoceles and fistulas will resolve within 2 to 3 weeks with this approach."+I, tags=[BR]),
dict(t="A lacerated lacrimal canaliculus is repaired over a silicone stent left in place for {{c1::3 to 6 months}}.",
     a="If canalicular interruption is suspected and identified, the proximal and distal stumps of the canaliculus are joined by placing a silicone stent and leaving this in place for 3 to 6 months to allow for healing."+I,
     g="Suspected canalicular injuries need to be repaired in the operating room setting, with cannulation and microsurgical repair around a stent using the operating microscope."+G, tags=[BR]),
dict(t="An auricular hematoma is evacuated and bolstered to prevent {{c1::cauliflower ear}}.",
     g="Any fluid collection or hematoma needs to be evacuated timely and managed with a bolster dressing to prevent cartilage resorption and secondary cauliflower ear deformity."+G),
dict(t="Scalp defects up to {{c1::5 cm}} in diameter can usually be closed with local tissue rearrangement in a single stage.",
     g="Defects up to 5 cm in diameter can typically be closed utilizing local tissue rearrangement strategies alone as a single stage."+G),
dict(t="Scalp avulsion involving more than {{c1::50%}} of the scalp is managed with microvascular replantation whenever possible.",
     g="Scalp degloving injuries involving greater than 50% of the scalp should be managed with microvascular replantation whenever possible. If not possible, coverage with free flaps is the mainstay of reconstruction to cover a large area of denuded bone."+G, tags=[BR]),
dict(t="Lower lip tissue loss of up to {{c1::50%}} can be closed primarily without major deformity.", x="[GRABB: 50% or less]",
     g="Lower lip tissue loss involving 50% of the lip or less can be repaired primarily without major deformities."+G),
dict(t="In lip laceration repair, the {{c1::vermilion border}} is marked before local anesthetic is infiltrated.",
     g="Any local infiltration should be performed after the landmarks, especially the vermilion border, are marked and tattooed. Repair should be in layers, including the orbicularis oris muscle to prevent whistle deformity."+G),
dict(t="Secondary facial nerve reconstruction after trauma is delayed {{c1::3 to 6 months}} until the soft tissues have stabilized.",
     g="In the setting of trauma, secondary reconstructive operations should be delayed until soft tissue injuries have stabilized with adequate and reliable coverage over the injury; this is usually 3 to 6 months after the original injury."+G),
dict(t="A tooth fracture that is sensitive to cold with a yellow base has exposed {{c1::dentin}}.",
     a="This patient has a fracture of the tooth crown that extends through the dental enamel into the deeper parts of the tooth. This is evidenced by the sensitivity to touch and cold. The yellow color to the base of the fracture indicates exposed dentin, which resides just under the hard outer enamel layer of the tooth."+I),
]

UPD = {
 "wmA$:W!RCS": dict(add=dict(g=FN)), "iR8*6Rh[*U": dict(add=dict(g=FN)), "v{:}C;(hBE": dict(add=dict(g=FN)), "ATvUYeoGf%": dict(add=dict(g=FN)), "FB<BHl:<WK": dict(add=dict(g=FN)),
 "k`z~lQI&Xk": dict(add=dict(g="Periorbital ecchymosis, commonly referred to as “raccoon eyes,” can be seen with frontal bone, orbital, as well as other midface fractures."+G)),
 "ij1jtACbj4": dict(add=dict(g="Battle sign, a crescent-shaped bruise overlying the mastoid, can indicate a skull base fracture."+G)),
 "b/r<bGdvae": dict(add=dict(g="Sublingual ecchymosis on intraoral examination can be seen with mandibular fractures."+G)),
 "t_QLZLyqLN": dict(add=dict(g="Dural tears with CSF leak present as clear rhinorrhea or otorrhea."+G)),
 "MU6_7o#*k^": dict(add=dict(g="The halo sign, where the fluid forms a lighter ring surrounding a darker center, can indicate the presence of CSF leak. Definitive evaluation can be done by testing for beta-2 transferrin in the fluid."+G)),
 "rj>iT]v~H": dict(add=dict(g="Facial nerve injury must also be ruled out due to its course through the temporal bone."+G)),
 "Mx4M@E6]rF": dict(add=dict(g="Paying attention to existing wear facets on teeth can help to differentiate malocclusion from injury or any preexisting malocclusion."+G), sub=dict(t=("Quering", "Querying")), why="spelling: Quering"),
 "O7Ij`TGt<X": dict(set=dict(t="An isolated posterior table frontal sinus fracture without nasofrontal duct obstruction requires treatment only with an ongoing {{c1::cerebrospinal fluid leak}}."),
                    add=dict(g="Isolated posterior table fracture without nasofrontal duct obstruction requires treatment in setting of ongoing CSF leak."+G),
                    why="the card answered 'operatively' without qualification; Grabb 9e states treatment is required only in the setting of ongoing CSF leak (or displacement over one table width, carded separately)"),
 "xsNOx3v?HE": dict(add=dict(a="Cranialization involves removal of the posterior table (not repair), closure of the dura, sinonasal tract, and obliteration of the sinus mucosa."+I), sub=dict(t=("muscosa", "mucosa")), why="spelling: muscosa", tags_add=[BR]),
 "CqEa|e<YK?": dict(add=dict(a="Bilateral subcondylar fractures lead to anterior open bite."+H), tags_add=[BR]),
 "mnp|0,)C~y": dict(tags_add=[BR]),
}
DUP_OK = ["The most common complication after mandibular fracture repair is infection."]
NOTES = [
 "Text change: O7Ij`TGt<X (isolated posterior table frontal sinus fracture) rewritten; the old answer 'operatively' was unqualified and conflicted with Grabb 9e.",
 "Text fix: Mx4M@E6]rF spelling Quering to Querying.",
 "141 of 144 existing notes already carried images; new figures added only for the mandibular angle and panfacial sequencing.",
 "Janis ch34 to 36 and Michigan ch28 were not mined in this run.",
]

# =====================================================================================================================
# Update run and figure rerun 2026-10-13 (Card Instructions v15): new cards from every resource, the full figure and
# table mandate over the whole scope (Grabb 35, Janis 34-36, Michigan 28, Neligan V3 ch1 and ch22, Review of PRS 5,
# Operative Techniques P2-48 to P2-76, P3-02, P3-14, P8-71, Ellis ch1-14, Netter plates of the face). Earlier NEW and UPD
# entries above are untouched.
# =====================================================================================================================
import json as _json, figrun
sys.path.insert(0, upd.PLANS)
from k035 import K as _K
from tbl035 import TBL as _TBL
SOURCES += ["Update and figure rerun 2026-10-13: Grabb ch35, Janis ch34 to 36, Michigan ch28, Neligan V3 ch1 and ch22, Review of PRS ch5 read for new cards",
            "ASPS in-service rationales (maxillofacial and other sets) re-mined; Operative Techniques P2-48 to P2-76, P3-02, P3-14, P8-71 and Ellis Surgical Approaches ch1 to ch14 captions and tables",
            "Netter plates 9, 10, 11, 13, 24, 25, 42, 45, 50, 52, 54, 55, 57, 61, 73, 94, 95, 97, 98, 134"]
J34 = " [Janis Ch. 34]"; J35 = " [Janis Ch. 35]"; J36 = " [Janis Ch. 36]"; MI = " [Michigan Ch. 28]"; RP = " [Review of PRS Ch. 5]"
N1 = " [Neligan V3 Ch. 1]"; N22 = " [Neligan V3 Ch. 22]"
def OT(c): return f" [Operative Techniques Ch. {c}]"
def EL(c): return f" [Ellis Ch. {c}]"
TJ34 = upd.tag("janis", 34); TJ35 = upd.tag("janis", 35); TJ36 = upd.tag("janis", 36); TMI = upd.tag("michigan", 28); TRP = upd.tag("review", 5)
NF = "!!PSU::Needs.Figure::Facial.Trauma"

# ---- figure and table library: key -> (field, html, identity, cross-tags the figure brings)
K = {}
for _k, (_f, _h, _i, _t) in list(_K.items()) + list(_TBL.items()):
    _tg = list(_t)
    if _k.startswith("JA") or _k == "TJ34": _tg.append(TJ34)
    elif _k.startswith("JB") or _k in ("TJ35A", "TJ35B"): _tg.append(TJ35)
    elif _k.startswith("JC"): _tg.append(TJ36)
    elif _k[0] == "M" or _k == "TM2": _tg.append(TMI)
    elif _k[0] == "R" and _k[1:].isdigit(): _tg.append(TRP)
    K[_k] = (_f, _h, _i, _tg)

# ---- new cards: each carries its source sentence, then its figures and tables, most relevant first
def _card(t, keys=(), tags=(), **f):
    c = dict(t=t, **f); tg = list(tags)
    for k in keys:
        col, htm, ident, kt = K[k]
        c[col] = (c[col] + "<br>" if c.get(col) else "") + htm; tg += kt
    j = c.get("j", "")
    if J34 in j: tg.append(TJ34)
    if J35 in j: tg.append(TJ35)
    if J36 in j: tg.append(TJ36)
    if c.get("m"): tg.append(TMI)
    if RP in c.get("a", ""): tg.append(TRP)
    if I in c.get("a", "") or H in c.get("a", ""): tg.append(BR)
    c["tags"] = list(dict.fromkeys(tg)); NEW.append(c)

# evaluation and associated injuries
_card("The Wisconsin criteria predicting facial fracture are bony step-off, periorbital swelling, GCS under {{c1::14}}, {{c2::malocclusion}}, and tooth absence.", ["TG1", "TJ35B", "N1"],
      x="sensitivity 98.2%<br>step-off includes instability, swelling includes contusion",
      a="Any of the following five physical examination criteria – the Wisconsin criteria – were predictive of facial fracture: bony step-off or instability, periorbital swelling or contusion, Glasgow Coma Scale score less than 14, malocclusion, or tooth absence (sensitivity, 98.2%)." + I)
_card("Elderly patients more often have nonoperative {{c1::maxillary}} and nasal bone fractures, while {{c2::mandible}} fractures are more common in younger patients.", ["N1", "TG1"],
      x="elderly: injury more often from falls, less often from fights",
      a="Elderly patients are more likely to sustain injury from falls than younger patients and are less likely to be in fights. Nonoperative maxillary fractures and nasal bone fractures are more common in elderly patients, and mandible fractures are more common in younger patients." + I)
_card("Hemorrhage from maxillofacial injury is {{c1::rarely}} the source of hypovolemic shock.", ["TN1", "N4", "TJ35A"],
      x="maxillofacial injuries: low priority in polytrauma, addressed in the ATLS tertiary survey",
      j="In general, maxillofacial injuries are a low priority in the management of polytrauma patients but are addressed in the Advance Trauma Life Support (ATLS) tertiary survey<br>• Significant hemorrhage can occur; however, it is rarely the source of hypovolemic shock" + J35)
_card("The most common source of life-threatening hemorrhage with facial fractures is the {{c1::internal maxillary}} artery.", ["NT57", "N4", "TN1"],
      x="posterior nasal and oropharyngeal packing after securing the airway<br>immediate fracture reduction<br>stable: angiography and selective embolization<br>unstable: external carotid ligation",
      j="Life-threatening hemorrhage<br>▶ Internal maxillary artery most common source associated with facial fractures<br>▶ Management<br>♦ Posterior nasal and oropharyngeal packing after securing airway<br>♦ Immediate reduction of fractures<br>♦ Consideration of angiography and selective embolization for stable patients or ligation of external carotid for hemodynamically unstable patients" + J35)
_card("Tracheotomy in facial trauma is indicated for failed intubation, prolonged ventilation, facial fractures with {{c1::basilar skull}} injury, and destroyed {{c2::nasal}} anatomy.", ["N3", "TN1"],
      j="Four indications for tracheotomy<br>1. Acute airway obstruction and failed endotracheal intubation<br>2. Expected prolonged mechanical ventilation<br>3. Multiple facial fractures associated with basilar skull injuries<br>4. Destruction of nasal anatomy associated with facial fractures" + J35)
_card("When associated with facial injury, the diagnosis of cervical spine injury is delayed in {{c1::10 to 25%}} of patients.", ["TJ35A", "TN1"], [NF],
      x="spinal precautions for every patient<br>1–4% of facial injuries have a cervical spine injury",
      j="Conversely, 1–4% of all facial injuries are associated with cervical spine injury<br>▶ Most important: Diagnosis of cervical spine injury is delayed in 10–25% of patients when associated with facial injury<br>CAUTION: Spinal precautions should be used with every patient." + J35)
_card("Anosmia after facial trauma most likely reflects injury to the {{c1::cribriform plate}} of the {{c2::ethmoid}} bone.", ["NT45", "NT11", "TJ35B"],
      x="cribriform plate injury may also tear the meninges, with CSF leak",
      a="The cribriform plate is the horizontal component of the ethmoid bone which supports the olfactory bulb and creates a passageway for the olfactory nerves. In addition to anosmia (loss of smell), injury to the cribriform plate may cause tearing of the meninges with cerebrospinal fluid leakage." + I)
_card("The most common concomitant injury in patients with panfacial fractures is {{c1::intracranial injury or hemorrhage}}.", ["TJ35A", "N37"],
      x="18%<br>next: abdominal organ injury 16%",
      j="Maxillofacial injuries may occur as isolated injuries or as part of polytrauma (Table 35.1)" + J35)
_card("{{c1::Longitudinal}} temporal bone fractures are most common, but facial nerve paresis occurs most often with the {{c2::transverse}} type.", ["NT134", "G1"],
      x="longitudinal: 70–80% of temporal bone fractures, facial nerve injury in 15%<br>transverse: hearing loss in 50%",
      j="Fracture patterns<br>• Longitudinal<br>▶ Accounts for 70–80% of temporal bone fractures<br>▶ Bilateral in 8–29% of patients<br>▶ Facial nerve injury in 15% of patients<br>• Transverse<br>▶ Hearing loss in 50% of patients<br>Complications<br>• Facial nerve paresis<br>▶ Paresis occurs in 10–50% of temporal bone fractures, most commonly with transverse type" + J35)
_card("Immediate facial paresis after a temporal bone fracture does not usually resolve and is an indication for {{c1::exploration}}.", ["NT134", "TO71A"],
      x="incomplete palsy: no surgery<br>delayed paresis: good prognosis, explore only with electrical evidence of degeneration",
      j="Management<br>♦ Surgery is not indicated for incomplete palsy<br>♦ Immediate paresis does not usually resolve and is an indication for exploration<br>♦ Delayed paresis generally has a good prognosis, and exploration is indicated when electrical evidence indicates nerve degeneration" + J35)
# frontal sinus
_card("The frontal bone requires the greatest force of any facial bone to fracture, withstanding {{c1::800 to 1600}} pounds.", ["JB1", "O48_1", "NT50"],
      x="[JANIS: 800–1600 lb; MICHIGAN: 800 to 2,200 lb]<br>2 to 3 times the force for the zygoma, maxilla, or mandible",
      j="The frontal bone requires the greatest force of any facial bone to fracture; it can withstand 800–1600 pounds of force" + J35,
      m="Forces of 800 to 2,200 lb are required for frontal sinus fractures, 2 to 3× greater than any other facial bone" + MI)
_card("The frontal sinus is absent at birth, begins developing at about age {{c1::2}}, and reaches adult size at about age {{c2::12}}.", ["O49_1", "NT52", "P4"],
      x="[JANIS: adult size at about 12 years; REVIEW OF PRS: fully developed at 15]<br>radiographically visible: about 8 years (Janis), near age 7 (Review of PRS)",
      j="The sinus is not present at birth; development begins at about the age of 2 years and reaches adult size at about the age of 12 years. The sinus is not identifiable radiographically until about the age of 8 years." + J35,
      a="Absent at birth • Begins to develop at age 2 • Appears on radiographs near age 7 • Fully developed at age 15" + RP)
_card("Serious infection after frontal sinus fracture is increased by over {{c1::48 hours}} to the operating room, {{c2::CSF catheter diversion}}, and soft-tissue infection.", ["R2", "JB2", "TM2"],
      a="Factors that do impact the risk for serious infection include: greater than 48 hours from injury to operating room intervention, use of CSF catheter diversion, and soft-tissue infection." + I)
_card("A frontal sinus CSF leak lasting over {{c1::4}} days gets a lumbar drain, and one lasting over {{c2::7 to 10}} days despite drainage gets craniotomy.", ["TM2", "R2", "N11", "JB2"],
      x="first: observation with head elevation over 30 degrees, bed rest, antibiotics<br>craniotomy: dural repair and obliteration or cranialization",
      a="Treatment options • Observation with head elevation > 30 degrees, bed rest, and antibiotics • If CSF leak lasts > 4 days, a lumbar drain can be placed • If CSF leak lasts > 7–10 days, despite lumbar drainage, proceed to craniotomy, dural repair, and treatment of frontal sinus injury (obliteration vs. cranialization)" + RP)
_card("For frontal sinus obliteration, {{c1::pericranium}} and {{c1::cancellous bone}} are preferred over free fat or muscle grafts.", ["O49_T1", "N14", "N12", "O48_T2", "JB3"],
      x="free fat and muscle grafts: high rates of necrosis and resorption",
      a="Pericranium and cancellous bone are preferred • Free fat and muscle grafts are associated with high rates of necrosis and resorption" + RP,
      j="Obliteration performed with fat grafts, pericranial flap, spontaneous osteogenesis, or bone grafts<br>▶ There is no consensus on which material is better; however, vascularized tissue is preferable" + J35)
_card("Frontal sinus ablation is appropriate only in extreme cases of acute {{c1::infection}} requiring open drainage and removal of infected bone.", ["R2", "JB2"],
      x="ablation (exenteration): anterior wall removed, skin collapses onto the posterior wall or dura",
      a="Ablation (or exenteration) involves removing the anterior frontal sinus wall and allowing the skin to collapse in on the posterior wall, if it is intact, or on the dura if the posterior wall requires removal as well (as it would in this scenario). Ablation is appropriate only in extreme cases of acute infection that require open drainage and removal of infected bone." + I)
_card("Obliterating the frontal sinus with {{c1::bone cement}} is not advisable because of infection.", ["JB3", "JB2", "N14"],
      j="TIP: It is not advisable to obliterate the sinus with bone cement because of complications from infection." + J35)
_card("{{c1::Methylene blue}} placed in the frontal sinus before burring helps ensure complete removal of the mucosa.", ["O48_T2", "N14"],
      j="TIP: Methylene blue can be placed in the sinus before burring to ensure complete removal of the mucosa." + J35)
# eye
_card("Only two ocular emergencies require treatment within minutes: {{c1::chemical burns}} and {{c2::central retinal artery occlusion}}.", ["N7", "NT94"],
      x="ocular injuries in up to 90% after orbital trauma",
      j="Ocular injuries are reported to be as high as 90% after orbital trauma. Only two ocular emergencies require treatment within minutes<br>1. Chemical burns<br>2. Central retinal artery occlusion" + J35)
_card("After a traumatic hyphema, 3 to 30% of patients rebleed at {{c1::3 to 5 days}}.", ["N7", "NT94"],
      x="prevention: head of bed up, bed rest, atropine drops<br>complications: corneal staining, anterior synechia, glaucoma",
      j="Hyphema<br>▶ Blood in the anterior chamber is most readily visible with a handheld light<br>▶ Document visual acuity and height of hyphema<br>▶ 3–30% of patients will re-bleed in 3–5 days, making prognosis worse<br>▶ Management focuses on prevention of re-bleed: Elevate head of bed, encourage bed rest, and give atropine drops to decrease iris movement" + J35)
_card("For a corneal abrasion, {{c1::steroids}} and {{c1::topical anesthetic}} are contraindicated.", ["N7", "NT94"],
      x="cornea reepithelializes in 1 day under a patch",
      j="Corneal abrasion<br>▶ Cornea reepithelializes in 1 day under a patch<br>▶ Use of steroids or topical anesthetic is contraindicated" + J35)
_card("Sympathetic ophthalmia is prevented by {{c1::enucleation}} of a severely traumatized sightless eye within {{c2::2 weeks}} of injury.", ["N7"],
      x="bilateral granulomatous uveitis<br>65% within 2 months, 80% within 3 months",
      j="Sympathetic ophthalmia<br>• Bilateral granulomatous inflammation of uvea that usually occurs as complication of penetrating trauma or intraocular surgery<br>• Prevention: Enucleation of severely traumatized, sightless eye within 2 weeks of injury" + J35)
# orbit
_card("Superior orbital fissure syndrome involves cranial nerves {{c1::III, IV, V1, and VI}}, and with optic nerve involvement it is {{c2::orbital apex}} syndrome.", ["M2", "P13", "NT97", "R3", "TG1", "NT98"],
      g="Displaced fractures of the orbit can cause impingement of the nerves running through the superior orbital fissure, most notably branches of the oculomotor nerve (CN III), trochlear nerve (CN IV), trigeminal nerve (CN V1), and abducens nerve (CN VI), resulting in the constellation of symptoms that is seen with superior orbital fissure syndrome. If the optic nerve is also affected, it is known as orbital apex syndrome." + G,
      m="III Oculomotor Superior orbital fissure<br>IV Trochlear Superior orbital fissure<br>Trigeminal: Ophthalmic division (V1) Superior orbital fissure<br>VI Abducens Superior orbital fissure" + MI)
_card("The optic foramen lies about {{c1::40 to 45 mm}} posterior to the infraorbital rim.", ["M2", "R3", "NT98", "N15", "O53_1"],
      x="[NELIGAN: 40–45 mm; MICHIGAN: about 4 cm]",
      a="The optic foramen is typically located 40–45 mm posterior to the infraorbital rim." + N1,
      m="Conical/pyramid shape: Optic nerve is ∼4 cm posterior to orbital rim" + MI)
_card("The thinnest region of the bony orbit is the {{c1::lamina papyracea}} of the ethmoid along the medial wall.", ["O56_1", "NT98", "M2", "E6_6", "O56_3"],
      x="seven orbital bones",
      j="The bony orbit consists of seven individual bones that vary significantly in thickness<br>The thinnest region is along the medial wall (lamina papyracea of the ethmoid bone)" + J35,
      m="Thinnest region is medial wall (lamina papyracea)" + MI)
_card("A difference in sagittal globe position of more than {{c1::2 mm}} is clinically significant enophthalmos and an absolute indication for floor repair.", ["O58_2", "O64_3", "G5", "N16"],
      x="other absolute indications: floor defect over 50%, inferior rectus entrapment",
      a="Discrepancy in sagittal position of the globes of >2 mm is clinically significant." + N1 + "<br>Absolute indication for orbital floor repair: floor defect > 50% of the floor, entrapment of inferior rectus muscle, enophthalmos > 2 mm" + RP)
_card("Orbital floor defects smaller than {{c1::1 cm}} need no surgery unless enophthalmos or diplopia persists at {{c2::2 weeks}}.", ["G5", "N16", "JB9"],
      x="large defects: treat regardless of symptoms",
      j="All patients should be observed during the 2 weeks after injury to assess development or resolution of symptoms (enophthalmos or diplopia) as edema resolves<br>TIP: In general, defects smaller than 1 cm do not require operative treatment unless enophthalmos or diplopia persists at 2 weeks.<br>Large defects should be treated regardless of symptoms because enophthalmos is likely to occur" + J35)
_card("Subciliary incisions carry the highest complication rate, with ectropion in up to {{c1::14%}}, while the {{c2::transconjunctival}} approach has the lowest.", ["JB9", "G4", "E2_13", "E3_1"],
      x="transconjunctival: 4.4% complications, entropion up to 1.5%<br>subciliary ectropion: most managed conservatively",
      j="Subciliary incisions associated with highest incidence of complications<br>• Ectropion in up to 14% of cases<br>• Most successfully managed with conservative therapy<br>Transconjuctival approach associated with lowest complication rate (4.4%)<br>• Most common complication is entropion in up to 1.5%" + J35)
_card("The subciliary incision lies within {{c1::2 to 3 mm}} of the lash line, and the mid-lid incision {{c2::5 to 8 mm}} below the lid margin.", ["E2_13", "JB9", "O74_T1", "O53_T1", "G4", "O64_4", "E2_14", "E2_15"],
      x="[NELIGAN: within 2–3 mm; ELLIS: about 2 mm below the eyelashes]<br>subciliary: most inconspicuous scar, most lower lid retraction<br>mid-lid: below the pretarsal orbicularis",
      a="The subcililary approach, which is typically placed within 2–3 mm of the lower eyelash line, tends to leave the most inconspicuous scar, but has the highest incidence of lower eyelid retraction (ectropion and scleral show). The mid-lid approach is accomplished using an incision placed 5–8 mm below the lid margin (below the level of the pretarsal orbicularis muscle)" + N1)
_card("The posterior ledge of an orbital floor fracture, often the orbital process of the {{c1::palatine}} bone, lies {{c2::35 to 38 mm}} behind the infraorbital rim.", ["O58_3", "O58_1", "O54_T2", "R3"],
      x="often the most difficult part to identify",
      a="The posterior ledge, which frequently involves the orbital process of the palatine bone (typically located 35–38 mm posterior to the infraorbital rim)" + N1)
_card("When elevating periorbita for orbital floor repair, the elevator should not dissect further than {{c1::35 mm}} from the orbital rim.", ["O58_T1", "O58_3"],
      x="elevate from normal bone toward the fracture",
      a="Elevation of the periorbita is performed from regions of normal bone toward the previous site of fracture. The elevator should not be used to dissect further than 35 mm from the orbital rim." + OT("P2-58"))
_card("Retrobulbar hemorrhage on CT without raised {{c1::intraocular pressure}} or {{c1::vision changes}} may be managed expectantly.", ["E3_5", "E3_7", "E3_6", "E3_8"],
      a="Retrobulbar hemorrhage identified on CT scan without increased intraocular pressure or vision changes may be managed expectantly." + N1)
_card("A posterior and inferior globe position leaves the upper eyelid unsupported, giving the impression of {{c1::ptosis}}.", ["O58_4", "O58_2"],
      a="When the globe is in a posterior and inferior position, the upper eyelid has no support, giving the impression of ptosis." + OT("P2-58"))
_card("The two theories of orbital blowout fracture are the {{c1::hydraulic}} theory and the {{c1::bone conduction}} theory.", ["JB8", "O54_1"],
      x="pure blowout: globe-to-wall<br>impure blowout: buckling",
      j="Fig. 35.8 Mechanism of injury from orbital blowout fractures. A, Hydraulic theory. B, Bone conduction theory." + J35)
_card("A frontal-temporal-orbital fracture that compresses the lateral orbital wall medially decreases orbital volume and causes {{c1::exophthalmos}}.", ["P14", "P13"],
      a="Coronal computed tomography scan demonstrating a right frontal–temporal–orbital fracture. The lateral orbital wall is compressed medially, decreasing orbital volume and resulting in exophthalmos." + N22)
_card("An orbital floor fracture with intact {{c1::periorbita}} preserves orbital volume, whereas disrupted periorbita allows orbital contents to herniate.", ["P5", "P11", "P12"],
      a="Sagittal section of the orbit. (A) Orbital floor fracture with preserved orbital volume secondary to intact periorbita. (B) In contrast, the herniation of orbital contents secondary to disrupted periorbita in association with a floor fracture." + N22)
_card("In {{c1::missing muscle}} syndrome, the entrapped rectus lies within the sinus, and it is an absolute indication for {{c2::urgent surgery}}.", ["P11", "P12", "O74_2", "TP2"],
      x="CT may show no fracture<br>often with the oculocardiac reflex: bradycardia, nausea, syncope",
      a="… so small that there is no CT evidence of a fracture, but the involved rectus muscle is not within the orbit, instead being found within the sinus, so-called “missing muscle syndrome”. This is often associated with the oculocardiac reflex (bradycardia, nausea, and syncope) and is an absolute indication for urgent surgical intervention." + N22)
_card("The transcaruncular approach passes through the medial conjunctiva between the orbital septum and {{c1::Horner's muscle}}.", ["O56_T1", "E3_19", "E3_21", "E3_22", "O56_2", "TO56A"],
      x="reaches the periosteum of the posterior lacrimal crest<br>access to the medial orbital wall",
      a="Transcaruncular approach allows access to the medial orbital wall • Approach is through the medial conjunctiva, between the orbital septum and Horner’s muscle, to the periosteum of the posterior lacrimal crest" + RP)
_card("Lower lid ectropion after orbital fracture repair that does not improve after {{c1::6 months}} is treated with lamellar release and replacement.", ["E2_28", "E2_18", "JB9"],
      x="acute: lid massage and lubricating drops<br>most common with cutaneous approaches such as subciliary",
      a="Ectropion: eversion of the lid • Most common with cutaneous lower lid approaches (e.g., subciliary) • Acute treatment: lid massage and lubricating eye drops • If there is no improvement after 6 months, consider operative repair techniques with lamellar release and replacement (e.g., scar release and skin grafting for anterior lamella cicatrix)" + RP)
_card("The majority of the orbital roof is formed by the {{c1::frontal}} bone.", ["O57_1", "O57_2", "O57_T1", "O57_T2", "NT98"],
      a="Submental view of orbital skeletal anatomy demonstrating that the majority of the roof is frontal bone." + OT("P2-57"))
# nose and NOE
_card("A septal hematoma is drained immediately, followed by {{c1::quilting sutures}} or packing and antibiotics.", ["NT45", "O60_T6", "E13_18", "TG1"],
      x="untreated: airway obstruction, infection, septal perforation, saddle nose",
      a="Septal hematoma is an emergency and should be drained immediately with postdrainage quilting sutures, packing, antibiotics, and follow-up • Untreated septal hematoma can result in nasal airway obstruction, infection, septal perforation, and loss of dorsal support or saddle nose deformity" + RP)
_card("Before closed nasal reduction, the elevator is measured externally from the alar rim to the {{c1::nasion}} to avoid injury to the {{c2::skull}}.", ["JB6", "O59_T2", "JB7", "O59_1"],
      j="Fig. 35.6 Before a closed reduction is performed, an elevator is placed along the nose externally to measure the distance from the alar rim to the nasion or medial canthus. This is the maximum distance the elevator should be placed within the nasal cavity to prevent injury to the skull bone." + J35)
_card("Post-traumatic nasal deformity is common after treatment and reported in up to {{c1::50%}} of patients.", ["JB5", "N19"],
      x="minimized by thorough external and internal nasal examination<br>septal fractures often missed",
      j="Post-traumatic deformity of the nose is common after treatment and reported in up to 50% of patients<br>• Can be minimized by accurate diagnosis and reduced during a thorough external and internal nasal examination<br>Septal fractures are frequently undiagnosed and untreated, resulting in late deformity" + J35)
_card("Numbness of the nasal tip after a nasal fracture reflects injury to the external branch of the {{c1::anterior ethmoidal}} nerve.", ["NT9", "NT42", "NT61"],
      x="emerges between the nasal bone and upper lateral cartilage",
      a="The external branch of the anterior ethmoidal nerve emerges between the nasal bone and the upper lateral nasal cartilage to supply sensation to the skin, the dorsum of the lower nose, and tip." + I)
_card("Nasal fractures in young patients tend to be {{c1::fracture-dislocations}} of a large bony segment, whereas older patients have {{c2::comminuted}} fractures.", ["N19", "JB5"],
      x="older patients: brittle bone",
      a="In young patients, a common pattern of injury is a fracture-dislocation involving a large bony segment. In contrast, older patients with brittle bone tend to have comminuted fractures." + N1,
      m="Young patients: fracture–dislocations of larger segments<br>Older patients develop comminuted patterns" + MI)
_card("In the open nasal approach, the marginal incision follows the {{c1::caudal border}} of the lower lateral cartilage.", ["E13_6", "E13_7", "E13_8", "O60_T5", "E14_7", "E13_15"],
      x="joined to a transcolumellar incision, stair-step or inverted-V",
      a="Incisions for an external approach. M, marginal incision; TC, transcolumellar incision. Note how the marginal incision follows the caudal border of the lower lateral cartilage." + EL(13))
_card("After nasal fracture reduction, internal {{c1::Doyle}} splints are secured to the caudal septum, with a thermoplast splint for external stabilization.", ["O60_T6", "E13_18", "E13_19", "O59_T3"],
      a="A. A thermoplast splint (Aquaplast) is placed for external stabilization. B. Internal (Doyle) splints are covered with antibiotic ointment and then secured to the caudal septum with absorbable sutures." + OT("P2-60"))
_card("{{c1::Telecanthus}} is an increased distance between the medial canthal tendons, whereas {{c2::hypertelorism}} is an increased distance between the orbits.", ["N22", "N23", "TP3", "O61_1"],
      a="When evaluating patients with NOE injuries, the clinician must distinguish between telecanthus and hypertelorism. Telecanthus refers to an increased distance between the MCLs; loss of MCL integrity may give the appearance of the globes being farther apart. In contrast, hypertelorism refers to an increased distance between the orbits themselves." + N1)
_card("Normal adult intercanthal distance is {{c1::30 to 34 mm}}.", ["TP3", "N22", "O61_5"],
      x="[MICHIGAN: 30 to 34 mm, and 32 mm elsewhere in the same chapter]<br>telecanthus may not be present acutely",
      m="Telecanthus (not always seen acutely): Normal intercanthal distance is 30 to 34 mm" + MI)
_card("The Jones I test places {{c1::fluorescein}} in the conjunctival sac and looks for dye at the {{c2::inferior nasal meatus}}.", ["JA4", "O55_1", "NT95"],
      x="dye present: patent system<br>dye absent: proceed to Jones II (saline flush, reflux of fluorescein)",
      a="Jones I: evaluates lacrimal flow under normal physiologic conditions • Fluorescein dye placed in the conjunctival sac and cotton-tipped applicator is placed into the inferior nasal meatus near the nasolacrimal ostium • Fluorescein present at inferior meatus: patent canalicular system (positive test) • Fluorescein not present at inferior meatus (negative test): move on to Jones II • Jones II: residual fluorescein is flushed from the conjunctival sac with clear saline to see if there is reflux of fluorescein" + RP)
_card("The nasolacrimal duct drains into the nose at the {{c1::inferior meatus}}.", ["JA4", "NT95", "O55_1"],
      x="lower system: lacrimal sac and duct<br>valve of Hasner",
      m="Drains into nose at inferior meatus" + MI)
_card("A laceration of the {{c1::medial third}} of the eyelid should raise suspicion of canalicular injury.", ["JA4", "NT95", "O55_1"],
      x="most commonly the lower eyelid<br>confirm by passing a lacrimal probe into the punctum",
      m="Laceration to medial third of eyelid ⇒ suspect canaliculus injury<br>a) Exploration: Place lacrimal probe in punctum and pass it into canaliculus, look for probe within the wound" + MI,
      j="Injury is associated with medial eyelid lacerations (most commonly lower eyelid)" + J34)
# zygoma
_card("A displaced ZMC fracture causes a {{c1::downslanting}} palpebral fissure because the lateral canthus attaches to the zygoma at {{c2::Whitnall}} tubercle.", ["O63_2", "N24", "O63_1"],
      x="lateral canthal attachment: about 10 mm below the frontozygomatic suture, a few millimeters behind the lateral orbital rim",
      m="Flattening of malar eminence with downslanting palpebral fissure: Lateral canthus attaches to zygoma via Whitnall tubercle" + MI)
_card("In the Gillies approach, the elevator passes beneath the {{c1::deep layer of the deep temporal fascia}}, superficial to the temporalis muscle.", ["JB11", "O62_T1", "E6_1", "E6_2"],
      x="protects the frontal branch<br>incision 2 fingerbreadths above and anterior to the helix",
      j="Fig. 35.11 A, The Gillies approach involves a 2-cm incision placed 2 fingerbreadths above the helix and 2 fingerbreadths anterior. A blunt elevator is placed beneath the deep layer of deep temporal fascia, superficial to the temporalis muscle allowing the tip of the elevator to pass behind the arch without risking injury to the frontal branch of the facial nerve." + J35)
_card("When plating the ZF suture, the first screw goes in the {{c1::zygoma}} so the gap can be closed by pulling the segment cephalad.", ["O63_T1", "O63_T3", "O63_T4", "O63_T5"],
      x="then the second screw in the frontal process",
      a="Poor technique, with screw first placed in the frontal bone. Preferred technique, in which the first screw is placed in the zygoma so that the gap in the ZF suture can be further reduced by pulling the plate and fractured segment in the cephalad direction before placing the second screw in the frontal process." + OT("P2-63"))
_card("In ZMC repair, a significant orbital floor defect is reconstructed {{c1::last}}, after all other plates are placed, followed by forced duction.", ["O63_T5", "O64_1", "G7"],
      a="If there is a significant orbital floor defect, the floor would be the last part of the reconstruction after all of the other plates have been placed. Following placement of the orbital floor plate, a forced duction of the globe would be performed" + OT("P2-63"))
_card("The outside-in technique for panfacial fractures repairs the {{c1::zygomatic arch}} first to correct facial width.", ["O73_2", "JB14", "G10"],
      a="The “outside-in” technique focuses on repairing the zygomatic arch first in order to correct facial width." + OT("P2-73"))
# maxilla and Le Fort
_card("Closed reduction and MMF alone are not appropriate for Le Fort fractures because they cause facial {{c1::lengthening}}.", ["JB13", "O65_T2", "JB12"],
      x="downward forces transmitted by the mandible<br>Le Fort fractures need open reduction and rigid fixation",
      j="Patients with LeFort-type fractures require open reduction and rigid fixation<br>Closed reduction and maxillomandibular fixation (MMF) are not appropriate because they lead to facial lengthening by downward forces transmitted by the mandible" + J35)
_card("Placing MMF without passive reduction of a Le Fort segment unseats the {{c1::condyles}}, causing malocclusion when MMF is released.", ["O65_T1", "O67_T2", "JB13"],
      x="mobilize first with Rowe disimpaction forceps",
      j="TIP: Placing the jaws into MMF without providing passive reduction of the maxillary segment unseats mandibular condyles from their fossa and results in malocclusion when MMF is released and condyles return to their natural position." + J35,
      a="If maxilla cannot passively be mobilized, placement of maxillomandibular fixation (MMF) can unseat the condyles such that when MMF is released, the condyles seat back into fossa, and a class III malocclusion occurs." + OT("P2-66"))
_card("An impacted Le Fort maxillary segment is mobilized with {{c1::Rowe disimpaction}} forceps.", ["O65_T1", "O67_T2"],
      x="exposure: maxillary circumvestibular incision, first molar to first molar",
      j="The maxillary segment is mobilized with Rowe disimpaction forceps or similar instruments" + J35)
_card("A Le Fort fracture causes an anterior open bite with class {{c1::III}} occlusion because the {{c2::pterygoid}} muscles pull the maxilla back and down.", ["N29", "O66_1", "JB13"],
      a="The attached pterygoid muscles exert a posterior and downward pull on the maxilla leading to an anterior open bite with class III occlusal relationship." + OT("P2-66"))
_card("The most reliable radiographic indicator of a maxillary fracture is fluid in the {{c1::maxillary sinus}}.", ["O65_3", "N8"],
      a="Maxillofacial CT with 3D reconstruction is the standard for diagnosis and preoperative planning. Fluid in the maxillary sinus is the most reliable indicator of maxillary fractures." + OT("P2-66"))
_card("Primary bone grafting of maxillary buttresses is recommended for gaps over {{c1::5 mm}}.", ["O65_T2", "R1", "M3"],
      x="[MICHIGAN: over 0.5 cm, antral wall over 1.5 cm; REVIEW OF PRS: over 5 mm to 1 cm; NELIGAN: over 2 mm]",
      m="Primary bone grafting utilized in the acute setting. Bridge gaps >0.5 cm of maxillary buttresses, >1.5 cm of antral wall." + MI,
      a="Primary bone grafting of the buttresses in the setting of bone gaps > 5 mm to 1 cm is recommended" + RP + "<br>In clinical circumstances where anatomic repositioning results in significant bony gaps (>2 mm), autologous bone grafting should be strongly considered to reinforce the buttresses." + N1)
_card("The most common complication of Le Fort fracture repair is reduced facial {{c1::height}} and {{c1::projection}}.", ["JB13", "M4", "N29"],
      m="Most common complication of Le Fort is reduced facial height and projection" + MI)
_card("{{c1::Palatal}} ecchymosis associated with a Le Fort fracture is {{c2::Guerin}} sign.", ["N28", "JB13"],
      a="palatal ecchymoses may be associated with Le Fort fractures (Guerin’s sign)" + N1)
_card("Le Fort II fixation must stabilize the {{c1::nasofrontal junction}} and {{c1::infraorbital rims}}, while Le Fort III must stabilize the {{c2::ZF suture}}.", ["O66_T2", "O66_1", "O67_T1", "O67_T2", "M4"],
      m="Stabilize with mini-plates. Le Fort II must stabilize nasofrontal jx and infraorbital rims; Le Fort III must stabilize zygomaticofrontal suture." + MI)
# mandible
_card("The inferior alveolar nerve is closest to the buccal cortex at the {{c1::third molar}} and farthest at the {{c2::first molar}}.", ["M1", "NT24", "O69_1"],
      m="Nerve is closest to buccal cortex at third molar, farthest from buccal cortex at first molar" + MI)
_card("Assault most commonly causes {{c1::angle}} fractures of the mandible, whereas motor vehicle collisions most commonly cause {{c2::body}} fractures.", ["JC1", "N31", "R6"],
      x="ranking: angle, symphysis, body, condyle, coronoid, ramus<br>50% involve multiple sites",
      j="Ranking: Angle > symphysis > body > condyle > coronoid > ramus<br>Assault most commonly results in angle fractures<br>MVCs most commonly result in body fractures<br>50% of mandibular fracture cases involve multiple sites" + J36)
_card("For mandible fractures, CT is {{c1::100%}} sensitive versus {{c2::86%}} for Panorex.", ["N8", "O70_4", "O72_1"],
      j="Wilson et al found that CT scan was 100% sensitive in diagnosing mandibular fractures versus 86% sensitivity of Panorex" + J36)
_card("Preoperative antibiotics reduce mandible fracture infection to {{c1::6%}} from 50%, while postoperative antibiotics show {{c2::no added benefit}}.", ["JC1", "N31"],
      x="penicillin based, clindamycin if allergic<br>from presentation to fracture reduction",
      j="All patients with open mandibular fractures should receive penicillin-based antibiotics (clindamycin if allergic to penicillin) prophylactically, from presentation to fracture reduction (i.e., preoperatively from the time of presentation)<br>• This practice reduced the incidence of postoperative infection to 6% compared with 50% in patients not receiving prophylactic antibiotics<br>Use of postoperative antibiotics has not been shown to affect the incidence of postoperative infection in randomized controlled trials" + J36)
_card("A mandible fracture with teeth in the fracture line is {{c1::open}} because it communicates with the gingival sulcus and periodontal attachment.", ["R7", "NT73"],
      x="fractures through tooth roots: open, give prophylaxis",
      j="Fractures that contain teeth within the line of fracture are considered open because of the communication of the fracture with the gingival sulcus and periodontal attachment" + J36)
_card("Delaying mandible fracture treatment even beyond {{c1::72 hours}} has not been shown to increase infection.", ["JC1", "N31"],
      x="most mandible fractures are open fractures",
      j="While not inherently emergent, most mandibular fractures are open fractures and should be fixed as soon as possible for patient comfort and to expedite discharge<br>However, delaying treatment, even beyond 72 hours, has not shown to have increased infectious complications" + J36)
_card("A Class {{c1::II}} mandible fracture has teeth on only one side of the fracture line, and a Class {{c2::III}} has no teeth on either side.", ["R7", "R6", "N31"],
      x="Class I: teeth on both sides (symphysis, parasymphysis, body)<br>Class II: posterior body, angle",
      a="Class I fracture: fracture with teeth on either side of the fracture line (e.g., symphysis, parasymphysis, body) • Class II fracture: teeth present only on one side of the fracture line (e.g., posterior body, angle) • Class III fracture: no teeth on either side of the fracture line" + RP)
_card("When a coronoid fracture is treated, {{c1::2 weeks}} of MMF is usually enough.", ["O71_1", "O71_T2", "NT24"],
      m="Coronoid fractures-MMF for 2 weeks usually enough" + MI)
_card("Per Champy, {{c1::two}} miniplates are needed anterior to the {{c2::canine}}, but one suffices posterior to it.", ["JC5", "G11", "TG2"],
      x="anterior: control rotational forces of the genial and digastric muscles",
      a="Based on the muscular forces pulling on the mandible, Champy determined that, anterior to the canine tooth, two miniplates are needed to control the rotational forces of the genial and digastric muscles; posterior to the canine tooth, just one miniplate is required." + I)
_card("Adding a second plate to an isolated noncomminuted angle fracture {{c1::increases::increases/decreases}} soft tissue and infection complications.", ["G12", "JC3", "O69_T3", "JC4"],
      x="lowest complications: single noncompression miniplate<br>cause: more periosteal stripping and devascularization",
      a="Comparative studies and recent meta-analyses have demonstrated the lowest complication rates when treating isolated, noncomminuted mandibular angle fractures via open reduction and internal fixation with a single noncompression miniplate. The addition of a second plate results in increased soft tissue and infection complications, likely because of the increased need for periosteal stripping and devascularization of the fractured segments." + I)
_card("An atrophic mandible fracture has less than {{c1::15 mm}} of bone height at the fracture.", ["N2", "N36", "TG2"],
      j="Atrophic fractures are characterized by <15 mm of bone height at the fracture" + J36)
_card("Comminuted mandible fractures need at least {{c1::three}} screws in healthy bone on either side of the comminution.", ["N36", "O69_T2", "G12"],
      x="load-bearing reconstruction plate on the inferior border",
      j="It is ideal to have at least three screws in healthy bone on either side of the comminution with additional intervening screws capturing the comminuted segments" + J36)
_card("Children can usually have MMF removed after {{c1::2 to 3 weeks}}, compared with 4 to 6 weeks in adults.", ["P23", "P24", "O76_T5"],
      x="prolonged MMF compromises rehabilitation",
      j="The favorable healing potential of children usually allows removal of MMF after 2−3 weeks compared with 4−6 weeks in adults<br>• Prolonged MMF can significantly compromise rehabilitation" + J36)
_card("In mixed dentition, arch bar stability is compromised by the unfavorable {{c1::height of contour}} of primary teeth.", ["P23", "P24", "P26", "O76_T3", "O76_T4"],
      j="Stability of arch bars is compromised by unfavorable height of contour associated with primary teeth or missing teeth (mixed dentition stage)<br>• This can affect the quality of immobilization provided by MMF" + J36)
_card("Developing tooth buds in children require selective internal fixation with {{c1::monocortical}} screws and cautious use of miniplates.", ["P26", "P25", "O76_T6"],
      j="The presence of developing tooth buds requires selective use of internal fixation to prevent injury<br>• Monocortical screw can be placed and miniplates can be used cautiously" + J36)
_card("Pediatric condylar fractures need close follow-up because they can lead to {{c1::ankylosis}} and {{c1::growth disturbances}}.", ["P27", "P9", "P10", "TP1"],
      x="start rehabilitation as early as possible<br>mandible: 40% of pediatric facial fractures, 40–70% involve the condyle",
      j="Mandibular fractures account for 40% of pediatric facial fractures<br>• 40–70% of these fractures involve the condyle<br>Condylar fractures in the pediatric population must be followed very closely because they can lead to ankylosis and growth disturbances" + J36)
_card("Malocclusion after mandible fracture repair is almost always the result of a {{c1::technical error}}.", ["O72_1", "TG2"],
      x="do not force occlusion in a malreduced fracture<br>remove or revise the fixation",
      j="The most common complications of mandibular fracture treatment are:<br>Malocclusion<br>• Almost always the result of a technical error<br>• Important not to force occlusion in a malreduced fracture<br>• Fixation should be removed or revised" + J36)
_card("Infected mandibular hardware is removed if the fracture has {{c1::healed}}, or revised to a more solid construct if it has not.", ["O72_1", "O72_T1", "O72_T2", "O72_T3"],
      j="Hardware failure<br>• If fracture has not healed, the fixation should be revised with a more solid construct<br>• If fracture has healed, the hardware should be removed<br>Infection<br>• Infected hardware is treated the same as hardware failure" + J36)
_card("The Risdon incision is placed {{c1::2 cm}} below the mandibular border to protect the marginal mandibular nerve.", ["O72_T4", "O73_6", "O70_T3", "O71_T1", "E8_2"],
      x="divide platysma, dissect beneath the superficial layer of the deep cervical fascia",
      a="To avoid injury to the marginal mandibular nerve, the submandibular/Risdon approach requires an incision 2 cm below the mandibular border, division of the platysma, and dissection between the superficial layer of the deep cervical fascia and the submandibular gland" + RP)
_card("Incisors, canines, mandibular premolars, and maxillary {{c1::second}} premolars usually have {{c2::one}} root.", ["NT73"],
      a="Incisors, canines, mandibular premolars, and maxillary second premolars usually have one root." + I)
_card("With bilateral condyle fractures in a panfacial injury, at least {{c1::one}} condyle is reconstructed to set vertical height for the midface.", ["JB14", "G10", "N37", "O73_1"],
      x="mandible first, as the stable base for the midface",
      j="Anatomic reconstruction of the mandible should be performed initially to provide a stable base from which to reconstruct the midface<br>• If bilateral condyle fractures are present, at least one intact condyle should be reconstructed to provide appropriate vertical height relationships for the midface" + J35)
# soft tissue
_card("Forehead lacerations often heal without significant deformity even when oriented {{c1::against}} the relaxed skin tension lines.", ["E1_1", "OP871_4", "OP871_1", "OP871_T1", "OP302_T2"],
      j="TIP: Scars in the forehead often heal without a significant deformity even when lacerations are oriented in opposition to the relaxed skin tension lines." + J34)
_card("An eyelid margin laceration is repaired with an everting {{c1::vertical mattress}} suture at the {{c2::gray line}} to prevent notching.", ["OP871_T3", "NT94", "E2_28"],
      x="tails left long and tied away from the globe<br>removed in 5 to 7 days",
      m="Repair lid margin with vertical mattress at gray line using polyfilament (e.g., 6-0 Vicryl)<br>a) Eversion of closure prevents notching of lid margin" + MI,
      a="Laceration of the eyelid margin requires everting vertical mattress suture into the tarsus to realign lid margin and prevent notching of the eyelid." + OT("P8-71"))
_card("The parotid duct follows a line from the {{c1::tragus}} to the mid upper lip and opens opposite the maxillary {{c2::second molar}}.", ["JA5", "OP302_1", "NT54"],
      j="Parotid duct courses along a line drawn between the tragus and the midportion of the upper lip and empties into the oropharnyx opposite the second maxillary molar" + J34)
_card("Injecting the Stensen duct with {{c1::hydrogen peroxide}} tests for duct injury without contamination from milk or staining from methylene blue.", ["JA5", "N6", "OP871_T6"],
      g="Midfacial lacerations that breach the SMAS and are associated with facial nerve injuries warrant cannulation and injection of the Stensen duct to rule out any parotid duct injury. Injection with hydrogen peroxide is a good method without concern from further wound contamination due to nonsterile milk or wound staining due to methylene blue." + G)
_card("Proximal parotid duct lacerations that cannot be repaired without tension are {{c1::ligated}}, with eventual gland {{c2::atrophy}}.", ["JA5", "NT54"],
      j="Proximal parotid duct lacerations or severe injuries where the ducts cannot be identified or brought together without significant tension are ligated with eventual gland atrophy" + J34)
_card("A lacerated submandibular duct is {{c1::marsupialized}} to the floor of the mouth.", ["OP302_1"],
      x="injury to the submandibular gland itself: gland removal",
      j="Injury to the gland itself is indication for gland removal<br>Lacerations of the duct should be marsupialized to the floor of the mouth" + J34)
_card("Layered lip repair including the {{c1::orbicularis oris}} prevents a {{c2::whistle}} deformity.", ["E7_22", "OP871_T5", "E7_12"],
      g="Repair should be in layers, including the orbicularis oris muscle to prevent whistle deformity." + G)
_card("A vermilion border discrepancy greater than {{c1::1 mm}} is noticeable at conversational distance.", ["OP871_T5", "E7_22"],
      x="three-layer closure: skin, orbicularis oris, mucosa",
      j="Precisely align the vermilion border<br>▶ Greater than 1 mm of discrepancy is noticeable at conversational distance." + J34)
_card("In lip laceration repair, the first stitch is placed at the {{c1::white roll}}.", ["OP871_T5", "E7_22", "TO71B"],
      a="A demonstration of a lip laceration through the cutaneous-vermillion border. The first stitch for optimal reapproximation is at the level of the white roll." + OT("P8-71"))
_card("Out-of-proportion ear pain after repair suggests {{c1::chondritis}}, which usually requires admission for IV antibiotics.", ["OP871_T4", "G14"],
      x="cartilage has poor vascular perfusion",
      g="Chondritis, infection of the cartilage, most likely requires admission for intravenous antibiotics, as cartilage has poor vascular perfusion. In general, ear trauma is not associated with significant pain, particularly not after repair. Therefore, any severe, out-of-proportion pain warrants examination and low threshold to rule out chondritis." + G)
_card("A partially avulsed ear with capillary refill but no repairable vessels is repaired and allowed to {{c1::demarcate}}.", ["G14", "OP871_T4"],
      x="often a larger-than-expected portion survives",
      g="If no sizable named vessels could be identified in a partially avulsed ear, which still displayed capillary refill, it is worthwhile to repair the skin and allow the ear to demarcate (Figure 35.14). Frequently larger-than-expected portion of the ear could survive." + G)
_card("Circumferential external auditory canal lacerations are {{c1::stented}} to prevent stenosis.", ["OP871_T4"],
      j="Circumferential external auditory canal lacerations<br>• Stent to prevent stenosis" + J34)
_card("Dog bites most commonly occur in {{c1::young children}} and often injure the face, head, and neck.", ["G15", "OP871_5", "G14", "TJ34"],
      x="dog bites: lacerations, avulsions, crush<br>cat bites: deep punctures",
      j="Dog bites typically cause lacerations, avulsions, and crush injuries, whereas cat bites usually cause deep puncture wounds. Dog bites most commonly occur in young children and often result in injury to the face, head, and neck." + J34)
_card("After a bite from a healthy dog, cat, or ferret, the animal is observed for {{c1::10 days}} and rabies prophylaxis is deferred.", ["G15", "OP871_5"],
      x="animal cannot be observed: contact public health",
      j="Rabies<br>• Healthy dogs, cats, or ferrets should be observed for 10 days. Defer prophylaxis unless the animal develops signs of rabies<br>• If the animal cannot be observed, contact local public health officials for recommendations specific to the area" + J34)
_card("In scalp laceration repair, {{c1::cautery}} is used with caution because it causes alopecia.", ["OP871_T2", "E6_1", "NT10"],
      x="staples may cause less alopecia than other closures",
      j="TIP: Staples may cause less alopecia on the scalp than other forms of closure. Cautery (especially near hair follicles) should be used with caution for similar reasons." + J34,
      m="Avoid cautery: Cicatricial alopecia" + MI)
# pediatric
_card("The cranial-to-facial proportion is {{c1::8:1}} in the infant, 4:1 by about 5 years, and {{c2::2:1}} in adulthood.", ["P1", "P2", "O74_1", "P15"],
      a="As a result, the cranial/facial proportion of the infant head is 8:1, but this decreases to 4:1 by roughly 5 years of age and 2:1 in adulthood" + N22)
_card("Classic Le Fort patterns are unusual in children because of small paranasal sinuses and {{c1::unerupted tooth buds}}.", ["P6", "P7", "P8", "P4"],
      a="Clinical symptoms and signs of these midfacial fractures are similar to adults; however, because of the small paranasal sinuses and unerupted tooth buds in children, midface fractures of the classical Le Fort patterns are unusual." + N22)
_card("Metallic hardware on the growing pediatric skull can migrate {{c1::transcranially}}.", ["P16", "P17", "P18", "P19"],
      a="Endocranial surface of a calvarial bone flap demonstrating transcranial migration of metallic hardware in a pediatric patient." + N22)
_card("Pediatric nasal fractures need reduction sooner, typically {{c1::3 to 7 days}} after injury, because children heal more quickly.", ["N19", "O59_T2"],
      a="Pediatric patients, given their ability to heal more quickly, need reduction sooner, typically 3–7 days after injury." + N22)
_card("In children, septoplasty is safe as long as the surgeon avoids the growth center at the {{c1::nasal spine of the maxilla}}.", ["NT45", "O60_1"],
      a="Another important caveat for pediatric patients is that a septoplasty can be safely performed as long as the surgeon avoids the growth center at the nasal spine of the maxilla." + N22)
_card("Normal interorbital distance from dacryon to dacryon is about {{c1::20 mm}} at age 2 and {{c2::35 mm}} in adults.", ["TP3", "P22", "O74_1"],
      x="newborn: 10–15 mm<br>12 years: 25 mm",
      a="Pediatric NOE fractures are treated as in adults, and intercanthal distance must be restored to age-specific norms (Table 22.3) by reduction of the medial orbital rims." + N22)

# ---- additive changes to existing notes (no Text change; Extra only gains discrepancy lines)
def _add(guid, why=None, tags=(), **adds):
    d = UPD.setdefault(guid, {}); a = d.setdefault("add", {})
    for k, v in adds.items(): a[k] = (a[k] + "<br>" if a.get(k) else "") + v
    tg = list(tags)
    j = adds.get("j", "")
    if J34 in j: tg.append(TJ34)
    if J35 in j: tg.append(TJ35)
    if J36 in j: tg.append(TJ36)
    if "m" in adds: tg.append(TMI)
    if RP in adds.get("a", ""): tg.append(TRP)
    if tg: d["tags_add"] = list(dict.fromkeys(d.get("tags_add", []) + tg))
    if why: d["why"] = (d["why"] + " | " if d.get("why") else "") + why
_add("12r3n8jJaJ", x="[GRABB: medial to the midpupillary line; MICHIGAN: medial to the lateral canthus]",
     m="Nerve injury—can use nerve stimulator up to 48 to 72 hours later<br>i. Considerable crossover between zygomatic and buccal CN VII branches<br>ii. Does not require repair if medial to lateral canthus" + MI,
     why="Extra: discrepancy line only (Grabb midpupillary line, Michigan lateral canthus)")
_add("ZADH3q/pMO", x="[MICHIGAN: 2 to 3 months; JANIS: 4 weeks; REVIEW OF PRS: 3–6 months]",
     m="Place silastic lacrimal stent; “Crawford tubes” (±suture repair of duct)<br>c) Stent remains in place for 2 to 3 months" + MI,
     j="Direct repair over lacrimal stent (e.g., Crawford tubes), maintained in place for 4 weeks" + J34,
     why="Extra: discrepancy line only (stent duration differs across Review of PRS, Michigan and Janis)")
_add("nk})<+O*k8", x="[GRABB: 60 to 100 minutes; IN-SERVICE: 90 minutes]",
     a="There is a narrow therapeutic interval of 90 minutes before permanent damage to vision may occur." + I,
     why="Extra: discrepancy line only (in-service rationale gives 90 minutes)")
_add("7HWuvCgaMp", x="[MICHIGAN: within 24 hours; NELIGAN: ideally within 8 hours]",
     a="Entrapped muscle requires urgent management (ideally within 8 hours of injury)." + N1,
     why="Extra: discrepancy line only (Neligan gives 8 hours)")
_add("IY2hluoru0",
     j="Absolute indications:<br>♦ Lateral, extracapsular displacement of the condyle<br>♦ Foreign body<br>♦ Condyle is displaced into the middle cranial fossa<br>♦ Open fracture with potential for fibrosis<br>♦ A normal, reproducible occlusion cannot be established" + J36,
     m="Open treatment warranted if: (1) Cannot reduce fracture and it precludes ranging the mandible, (2) a foreign body is present within the TMJ, (3) the condyle has displaced into the middle cranial fossa, and (4) bilateral condyle fractures with midface fractures to restore vertical height" + MI)
_add("+8eiqqME31", m="Intracapsular<br>a) Condylar fractures (head and upper neck)<br>b) Closed reduction and limited (2 weeks) MMF with early controlled mobilization; rarely ORIF" + MI)
_add("{c3LfqIS`", g="At the lateralmost aspects of the access incision, the surgeon must be aware of the inferior alveolar nerve exiting from the mental foramen, which lies below the second premolar, but in certain cases it can also be as mesial as the first premolar." + G)
_add("oA7Ebw+vIS", tags=[NF])
_add("n60(fOMiOS", m="Acutely before edema begins (uncommon) or after swelling resolves (3 to 5 days)<br>d. Closed reduction should be accomplished within 2 weeks of injury to avoid osteotomies" + MI)

# notes created as NEW by the earlier run of this plan take their additions on the NEW card itself
_gm = _json.load(open(f"{upd.PLANS}/ch035_guids.json")); _newg = {_gm[upd.norm(c["t"])]: c for c in NEW if upd.norm(c["t"]) in _gm}
for _g in [g for g in UPD if g in _newg]:
    _d = UPD.pop(_g); _c = _newg[_g]
    assert not _d.get("set") and not _d.get("sub"), _g
    for _k, _v in _d.get("add", {}).items(): _c[_k] = (_c[_k] + "<br>" if _c.get(_k) else "") + _v
    _c["tags"] = list(dict.fromkeys(_c.get("tags", []) + _d.get("tags_add", [])))

# surgical approaches (Ellis captions) and further cards that carry the approach figures
_card("Simple closure of the maxillary vestibular approach causes loss of nasal tip projection, {{c1::alar base widening}}, and inward rolling of the upper lip.", ["E7_2", "E7_10", "E7_12", "E7_1"],
      x="prevention: alar cinch suture and V–Y lip closure",
      a="Effects of the maxillary vestibular approach if simple closure is performed: the nasal tip loses projection, the alar bases widen, and the upper lip rolls inward." + EL(7))
_card("The maxillary vestibular degloving incision is made {{c1::3 to 5 mm}} above the mucogingival junction.", ["E7_5", "O73_3", "E7_1", "E7_3", "E7_9"],
      x="through mucosa, submucosa, facial muscles, and periosteum",
      a="Photograph showing location of incision, 3 to 5 mm superior to the mucogingival junction." + EL(7) + "<br>Anterior, intraoral, and posterior degloving incisions are made about 3 to 5 mm above the mucogingival junction and carried down through the mucosa, submucosa, facial muscles, and periosteum." + OT("P2-73"))
_card("The temporal branch crosses the zygomatic arch {{c1::8 to 35 mm}} anterior to the anterior concavity of the external auditory canal.", ["E6_4", "E6_3", "E6_5", "JA3", "O62_T1", "NT54"],
      x="courses on the deep surface of, or within, the temporoparietal fascia",
      a="Branches of the facial nerve. The distance from the anterior concavity of the external auditory canal to the crossing of the zygomatic arch by the temporal branch varies from 8 to 35 mm." + EL(6))
_card("The anterior and posterior ethmoidal foramina lie at the level of the {{c1::cribriform plate}}, not at the most superior part of the orbit.", ["E6_6", "O56_1", "NT98"],
      a="Medial orbital wall of the skull. Note the position of the anterior and posterior ethmoidal foramina. They are not located at the most superior portion of the orbit but at the level of the cribriform plate." + EL(6))
_card("Staying subperiosteal on the orbital floor strips the origin of the {{c1::inferior oblique}} muscle along with the periosteum.", ["E2_23", "E2_22", "E2_24"],
      x="the muscle should not be seen directly in the subperiosteal plane",
      a="Anatomic dissection showing the position of the inferior oblique muscle. It should not be directly visualized if one stays in the subperiosteal plane because its origin will be stripped from the orbital floor along with the periosteum." + EL(2))
_card("After lateral canthotomy the lower eyelid stays tight until the {{c1::inferior limb}} of the lateral canthal tendon is cut by cantholysis.", ["E3_6", "E3_8", "E3_5", "E3_7", "O55_T4"],
      a="Anatomic dissection showing result after initial canthotomy illustrated in Figure 3.5. Note that the inferior limb of the lateral canthal tendon is still attached to the lower tarsus, preventing mobilization." + EL(3) + "<br>Anatomic dissection showing result after inferior cantholysis illustrated in Figure 3.7. Note that the inferior limb of the lateral canthal tendon has been severed, allowing the lower eyelid great mobility." + EL(3))
_card("In the retromandibular transparotid approach, blunt dissection through the gland spreads the hemostat in the direction of the {{c1::facial nerve}} fibers.", ["E10_7", "E10_6", "O69_T5", "O70_5"],
      a="Illustration and photograph showing blunt dissection through the parotid gland, spreading the hemostat in the direction of the fibers of VII." + EL(10))
_card("Along the mandibular body, only the {{c1::periosteum}} separates the facial vessels from the bone.", ["E8_2", "O71_T1", "O72_T4"],
      a="Anatomic dissection of the mandibular body showing relation of facial vessels to bone. The only tissue between them is the periosteum." + EL(8))
_card("In the preauricular approach, dissection above the zygomatic arch is carried to the level of the {{c1::superficial layer of the temporalis fascia}}.", ["E12_8", "E12_9", "E12_7", "E12_21", "E12_22", "E12_23", "O73_5", "O70_T4", "E6_1"],
      x="below the arch: just anterior to the cartilage of the external auditory meatus",
      a="Illustration showing dissection superior to the zygomatic arch to the level of the superficial layer of the temporalis fascia using a periosteal elevator. The flap is dissected anteriorly at this depth." + EL(12))

# ---- figures and tables for every note of the chapter, most relevant first
_FN = ["TO71A", "OP871_2", "NT54", "NT134", "JA3", "E6_3", "E6_4"]
_CSF = ["N11", "TM2", "R2", "G1"]
_FSA = ["R2", "JB2", "JB3", "TM2", "O51_3", "G2", "O48_1", "NT50", "TG1"]
_FSP = ["JB2", "R2", "TM2", "O48_3", "N12", "O48_T1"]
_NAS = ["N19", "JB5", "O60_1", "O59_1", "NT42", "NT45", "O60_2"]
_RBH = ["E3_5", "E3_6", "E3_7", "E3_8", "O55_T4", "TG1"]
_ENT = ["P11", "P12", "N16", "O74_2", "O54_2", "O75_3", "TP2", "O74_1"]
_ENO = ["O58_2", "O58_4", "G5", "O64_3", "N16", "O58_T2"]
_FLR = ["G5", "N16", "O54_3", "O54_1", "N17", "TO56B", "O53_T3"]
_APP = ["G4", "JB9", "O74_T1", "O64_4", "E2_13", "E2_14", "E2_15", "E2_18", "E2_21", "E2_22", "O53_T1", "O53_T2", "O74_T3", "N9"]
_TCJ = ["E3_1", "G4", "O54_T1", "E3_10", "O55_T2", "O55_T1", "O74_T2"]
_TCC = ["O56_T1", "E3_19", "E3_20", "E3_21", "E3_22", "O56_2", "TO56A", "O56_3"]
_IMP = ["TO56B", "N17", "N18", "P21", "O53_T3", "O55_T3", "O54_T2", "G5", "O56_T2"]
_FD = ["O54_2", "N7", "O63_T5"]
_ZMC = ["N24", "O63_1", "O75_2", "O62_1", "O64_1", "JB10", "G7", "NT13", "O64_2"]
_ARC = ["O63_3", "O62_1", "NT55", "JB11", "O62_T1"]
_ZFX = ["N25", "O63_T3", "O63_T1", "O63_T4", "O63_T5", "O64_1", "G7", "N27", "N26", "O64_4", "O58_1"]
_COR = ["O64_T1", "O75_T3", "O63_T5", "E6_1", "E6_2", "E6_4", "E6_5", "O50_T1", "O48_T1", "O49_T1", "O57_T2", "O60_T2", "O67_T1"]
_BUT = ["G6", "R1", "M3", "JB12", "N10", "O65_1", "R1"]
_NOE = ["G8", "JB4", "R4", "N20", "O61_5", "O61_6", "O61_1", "P22", "O61_4", "O75_4"]
_NOX = ["O61_T1", "N23", "O75_T2", "G8", "N9", "O60_T3", "O60_T4"]
_LF = ["G9", "JB13", "M4", "R5", "N28", "O75_1", "P6", "N29", "N30"]
_LF1 = ["O65_2", "O65_3", "G9", "JB13", "M4", "R5", "N28", "O75_1", "O65_T2", "O75_T1"]
_LF2 = ["O66_1", "O66_T2", "G9", "JB13", "M4", "R5", "N28", "O75_1", "O75_4"]
_LF3 = ["O67_1", "O67_T3", "O67_T1", "O67_T2", "G9", "JB13", "M4", "R5", "N28", "O75_1"]
_FAV = ["N34", "JC2", "JC4", "R6", "N31", "O69_2"]
_PAT = ["N33", "JC1", "N31", "R6"]
_MMF = ["O68_T1", "O68_T2", "OP314_T1", "O76_T1", "O76_T2", "O76_T3", "TN2", "P23", "O76_T4", "O76_T5"]
_LOAD = ["N36", "JC5", "JC4", "JC2", "G11", "G12", "O69_T2", "O69_T4"]
_SYM = ["G11", "E8_1", "E8_3", "O69_T1", "O76_T6", "N35", "E7_1", "N32", "O73_7"]
_EYE = ["N7", "NT97", "NT94"]
_LAC = ["JA4", "O55_1", "NT95", "OP871_T3"]
_PAR = ["JA5", "N6", "OP871_T6", "OP302_1", "NT54"]
_SCALP = ["OP871_T2", "E6_1", "NT10"]
_LIP = ["OP871_T5", "E7_22", "TO71B", "E7_12"]
ASSIGN = {
 # evaluation, signs, imaging, airway, bleeding
 "IX2{;%!$SR": _NOE, "k`z~lQI&Xk": ["N4", "TG1", "TJ35B"], "ij1jtACbj4": ["TG1", "G1", "TJ35B"], "jVV>.o)p_S": ["TG1", "G1", "TJ35B"],
 "b/r<bGdvae": ["N32", "TJ35B", "JC1", "TG1"], "t_QLZLyqLN": _CSF + ["TJ35B"], "MU6_7o#*k^": _CSF, "rj>iT]v~H": ["NT134", "TO71A", "G1"],
 "Mx4M@E6]rF": ["N6", "O68_1", "NT73"], "V6YWlF6HuK": ["N8", "O73_1", "O54_3", "N1"], "9CUCYdzYmR": ["G1", "TP2", "P8"],
 "WeWE3/Ao60": ["NT134", "TO71A", "G1"], "nLTHea53Cm": ["NT134", "G1", "N11"], "v9P18feLE/": ["P13", "NT97"], "sra742q9V0": ["N3", "TN1"],
 "fnksDcOxWk": ["N4", "NT57", "TN1", "TG1"], "oA7Ebw+vIS": ["TJ35A", "TN1"], "Y9LU1TCHYO": ["N3", "N37", "TN1"], "lDjvCcihYA": ["JB14", "O73_2", "N37", "G10", "TJ35A"],
 # facial nerve examination and injury
 "wmA$:W!RCS": _FN, "iR8*6Rh[*U": _FN, "v{:}C;(hBE": _FN, "ATvUYeoGf%": _FN, "FB<BHl:<WK": _FN,
 "12r3n8jJaJ": ["OP871_2", "NT54", "G15", "TO71A"], "DwRpNcpfft": ["OP871_T6", "NT54", "G15"], "JWytNJXaMx": ["G15", "OP871_2", "NT134"],
 # frontal sinus
 "IN=>T[(Aa?": _FSA, "IE+b86QVZE": ["JB3", "O51_3", "N13", "G2", "O51_2", "O51_T1", "O49_T2", "TM2"],
 "o>#mJRd9T^": ["N14", "JB3", "O49_T1", "O48_T2", "R2", "O52_1", "O51_1", "TM2"], "C?H1ET1%a)": ["O51_1", "O52_1", "O48_1", "O49_1", "NT50"],
 "O7Ij`TGt<X": _FSP, "o%1es!*)Ib": _FSP, "N5gd_KowCr": _FSP, "xsNOx3v?HE": ["O48_T2", "N12", "P20", "O48_T1", "JB2", "R2", "TM2"],
 "v;w/ex)L0": ["JB2", "R2", "TM2", "O48_T2", "O48_3"], "JS#LWci*hu": ["O52_2", "O52_1", "O51_1", "N14", "TM2"],
 # nose
 "Q-T#]pvQv~": _NAS, "fb9/fTYH?X": ["JB5", "N19", "O60_2"], "C$[/y+++d,": ["NT45", "N19", "JB5", "TG1"], "K(*SD+E[hU": ["N21", "O61_3", "NT45"],
 "lI_0j4Btlw": ["JB5", "N19", "O59_T2", "JB7", "O60_T1"], "BkMqb1Gs{Y": ["G13", "JA1", "JA2", "NT9", "O59_T1", "OP302_T1"], "n60(fOMiOS": ["JB5", "O59_T2"],
 "O-iX2EaCUQ": ["JB5", "O60_T5", "E13_6"], "b42YtqDDFz": ["JB7", "NT45", "N19", "O59_T2"],
 # orbit: retrobulbar hematoma, entrapment, enophthalmos, floor, emphysema
 "E-Yy*XCC4=": _RBH, "nk})<+O*k8": _RBH, "v,fp|/)j@1": _ENT, "l`;&U/NRQ!": _ENT, "HX)KJ~:x9Y": _ENT, "I4{e6U4|Zm": _ENT, "7HWuvCgaMp": _ENT,
 "K)c.IR8&Jq": _ENO, "L!P^Yb!WG-": _ENO, "rR*VX?n~Ty": _ENO, "w4kfY9usm0": _ENO,
 "CRu)-A@cgT": _FLR, "PM!Xgrbz9A": _FLR, "KBBe?4hOc/": _FLR, "lxzIH`]5xa": ["N16", "O54_3"], "Qg<j&PQ0(o": ["N16", "O54_3", "NT97"],
 "EiE5qbqCBj": ["NT98", "R3", "M2", "O53_1", "N15", "NT11", "O74_1"], "d2xam0L5xM": ["O56_3", "O56_1", "NT98", "E6_6"],
 "A1srExnme2": _EYE, "+xRpdGP/Ke": _EYE, "Uo4VbrVs91": ["N7", "NT94"],
 # orbital approaches and implants
 "h&0$#D#qcY": _APP, "Q[V@&knqSm": _APP, "w}R<N4~8N<": _APP, "mnp|0,)C~y": _APP, "t/uFT(-2ID": _APP, "e*B8`?k-04": _APP, "hJ00R3_Fa]": _APP,
 "H0:xnY3y+P": ["E2_28", "E2_18", "JB9", "NT94"], "Co0qO][~)c": _TCJ, "hjZ]h}&jL5": _TCJ, "G]@Zj=Jo4T": _TCJ, "9cdLLY5bM3": ["E3_1", "E3_10", "JB9", "G4"],
 "jCvv]LU8BD": ["O55_T4", "E3_5", "E3_7", "E3_6", "E3_8", "O74_T2"], "d+UA9b~?4u": _TCC, "X1joH51gVm": _TCC,
 "cQ]+{8LmF,": _IMP, "G:wU[gRDeL": _IMP, "z{W<5=2bsU": ["G5", "N18", "N17", "O54_T2", "O55_T3", "O53_T3"], "c3xUlxEo{Q": _FD, "uy!|0A[GOP": _FD,
 # zygoma
 "M}0s.#U;#a": _ZMC, "mH;rn5M=iV": _ZMC, "MT!%#wc_gF": _ZMC, "B>tWDFG.F]": _ARC, "l.aZz9cI^e": _ARC, "L#C6Z&9gQ]": _ARC + ["TJ35B"],
 "vHp=^dCJXv": ["JB10", "N26", "N27", "G7"], "t}X#vQ8QJL": ["JB10", "N27", "N26", "G7"], "La>}V(3upu": ["JB11", "O62_T1", "E6_2", "E6_1"], "lln;wY2EXA": ["JB11", "O62_T1", "E6_2", "E6_1"],
 "B/a`t*:15L": ["O62_T2", "O63_T2", "JB11"], "nw3K-@`fzw": ["O62_T2", "O63_T2", "JB11"], "yK$GK$1J>^": ["O62_T2", "O63_T2", "JB11"],
 "wL<?(dE4|+": _ZFX, "NobUY`}gf(": ["O63_T2", "N25", "O64_4", "G7"] + _ZFX, "ChW7]O}^&}": _ZFX, "JL*r&0z/G<": ["O63_T3", "O58_1", "N24"] + _ZFX, "01ZHzwbNxq": ["O63_T3", "N24", "O58_1"] + _ZFX,
 "L{lNh+fQ4e": _COR, "rMG&bd[Drp": _COR, "s=t4gKe3Wc": ["G7", "O63_T5", "O64_1", "O58_2"], "B2cuZTs$Ai": ["G7", "O63_T5", "O64_1", "O58_2"],
 # buttresses, NOE, Le Fort
 "NUi96N@puq": _BUT, "x(tug#j<Cm": _BUT, "b&c;V)Q|Ej": _NOE + ["TP3"], "ftg?&RYK|z": _NOE, "ujy&:MHiIc": _NOE, "n2Y`aO[4I`": _NOE, "B)9]:4uH:&": _NOE,
 "g~qVl<3x6u": _NOX + _COR[:2], "nuD;]Q3%rx": _NOX, "g{i~>Y+nBu": _NOX, "CPU}3Ur{`]": ["N23", "O61_T1", "G8", "JB4"], "qeI3GzCk9I": ["N23", "O61_T1", "G8", "TP3"],
 "qMHARf8Vpm": ["N23", "O61_T1", "G8", "TP3"], "FhEA/?%+z@": ["N23", "O61_2"], "E5cFzc@lrj": ["NT94", "O58_4"], "qeV6kpnoBo": ["JA4", "O55_1", "NT95", "O61_1"],
 "eQ64q:j$E3": _LF, "gw/-2;9k+8": _LF, "wA]}.Y`Eoz": _LF, "mx-_T=|R]H": _LF1, "C<_rH2-e,+": _LF1, "e~32kWoQf3": _LF1, "KM^h/~?&u*": _LF2, "B~=&2L-f*4": _LF2,
 "F,OrA#Sj{&": _LF3, "uH+=td;wIG": _LF3, "oLF!iYZq3J": _LF3, "vLjva755TU": ["N29", "O67_T2", "JB13"],
 # mandible
 "HQ$z&lI:**": _FAV, "F{aM;@xFd`": _FAV, "x:+BFYQ]H-": ["TG2", "O70_5", "O69_T5", "E10_6", "E10_7", "O70_2", "O73_4"], "t2u}6m&@nn": ["G11", "TG2", "E8_1", "N35", "O76_T6"],
 "O_CRDe$U|F": ["E8_3", "TG2", "G11"], "fvLrGD<U`5": ["O71_1", "O71_T2", "TG2"], "n5I}(Lc4@r": _PAT, "CqEa|e<YK?": _PAT, "u!{K7Ef)Nj": _PAT,
 "Ea=EI/nJoR": ["O68_1", "NT73", "TG2"], "v&!A_ZG4i%": ["R7", "NT73", "O72_T1"], "n_]nlt+>!Z": ["TG2", "JC1"],
 "G-~}3me+M9": _MMF, "v_ByR1Mz>1": _MMF, "DT5=OW%J&C": _MMF, "cWUKa@C0C5": _MMF + ["NT25"], "uMqV*Xs{<l": ["TG2", "G11", "G12", "N35", "N36"],
 "hh-G,c6QWI": _LOAD, "etaV,orI>t": _LOAD, "k43a$}`VGa": _LOAD, "AG?C7iwij2": _LOAD, "b![$BJm;n/": _LOAD, "O4VdL#{TrH": _LOAD, "Ca$yFPhkm3": _LOAD, "Oz5YT|iT+A": _LOAD,
 "h(G$Y7_7@T": ["JC5", "JC4", "JC3"] + _LOAD, "P,t]DO?#)j": _LOAD, "LDQPANIb!h": _LOAD + ["N2"],
 "D7K&01WFQr": _SYM, "{c3LfqIS`": ["E8_1", "G11", "NT24"] + _SYM, "d7+a]7H!.d": _SYM, "c-l<Qjx/dz": ["E8_3", "G11"], "hIXvP]TY2l": ["E8_3", "G11", "TG2"], "K8a`E9AxYk": ["G11", "O69_T2", "N35"],
 "cmO+U8dCx/": ["JC1", "G12", "JC3", "O69_T3", "TG2"], "Lo2xOj93oJ": ["JC3", "G12", "O69_T3", "JC5", "JC4", "TG2", "E8_4"], "Wq6zOIGXIE": ["G12", "R7", "O72_T1"],
 "6y3I5yAht0": ["O72_T4", "O73_6", "O70_T3", "O71_T1", "E8_2", "O69_T1", "O73_8", "TG2"], "VCzjp1L/L0": ["O71_T1", "O72_T4", "E8_2", "O73_6", "NT54"], "hMMZ0oXDow": ["JC1", "N31", "R6"],
 "nas1+MB1P7": ["P9", "O70_1", "N33", "P10"], "tzNRb7iMOR": ["O70_1", "P9", "O70_4"], "dd+Fqe+9iX": ["O69_2", "NT55", "O70_1"], "+8eiqqME31": ["P9", "P10", "O70_1", "NT25"],
 "IY2hluoru0": ["O70_T2", "O69_T5", "O70_1", "O70_6", "E11_6", "R6"], "gUrClxDzaF": ["O69_T5", "O70_5", "O70_T1", "O70_3", "E10_6", "E10_7", "E10_19", "O70_2", "E11_6", "E11_1", "O73_4"],
 "ASDiU+oqat": ["P9", "P10", "P27", "TP1"], "OylGfvV79e": ["P9", "P10", "P27"], "wdmiEtXoZd": ["N2", "N36", "TG2"], "YhYLb04pN0": ["O69_T6", "N38", "N5"],
 "ixqsHY6xyv": ["O72_1", "O72_T1", "O72_T3"], "2n/uInvabx": ["O72_T2", "O72_T3"], "dosiokri/2": ["NT24"], "q5mGwJ9zKt": ["NT73"],
 # soft tissue
 "rol/MEqlzv": _PAR, "+dmLRsJ6yn": _PAR, "0bjkNVwhSq": ["JA5", "NT54"], "ZADH3q/pMO": _LAC, "ZjLQeoTYmy": ["OP871_T4", "G14"],
 "nqsBqLK9l2": _SCALP, "GvbAXUb9YA": _SCALP, "G2GmZe+u/b": _LIP, "HW1H/G0IXz": _LIP,
 # notes of other chapters that a figure or table of this scope bears on
 "3c2oDM09cX": ["TJ34"], "MJmKuLKyMd": ["TJ34"], "N0o5lNCef5": ["TO71B", "OP871_T1", "OP302_T2"],
}
figrun.apply(35, NEW, UPD, K, ASSIGN)

FIGSCOPE = ["grabb 35", "janis 34", "janis 35", "janis 36", "michigan 28", "neligan V3-1", "neligan V3-22", "review_prs 5"] + \
           [f"ellis {i}" for i in range(1, 15)] + \
           [f"optech P2-{i}" for i in range(48, 77)] + ["optech P3-02", "optech P3-14", "optech P8-71"] + \
           [f"netter {n}" for n in (9, 10, 11, 13, 24, 25, 42, 45, 50, 52, 54, 55, 57, 61, 73, 94, 95, 97, 98, 134)]
FIGUSED = {
 "grabb9:35:35.2": "Grabb.Smith.9th I copy-8e98d60bb75ce1f8a6fcccc20bb75c5958f15f7d.png",
 "grabb9:35:35.4": "Grabb.Smith.9th I copy-ba4d26af6f157784e37598e69c29b6c31478327a.png",
 "grabb9:35:35.5": "Grabb Smith 9th I copy.png",
 "grabb9:35:35.6": "Grabb Smith 9th I copy-c418a5de48f711ab4ab87ab009530b7c566e4d55.png",
 "grabb9:35:35.7": "Grabb Smith 9th I copy-b874de1f15e2c618a9b52f1bed057c080c35f9b1.png",
 "grabb9:35:35.8": "Grabb Smith 9th I copy-9dfb04e897c4647f0158d4b3a9d13c7ad7ddff05.png",
 "grabb9:35:35.9": "Grabb Smith 9th I copy-4319487f749aa1b7397ba34f8321198f78d51c56.png",
 "grabb9:35:35.11": "Grabb Smith 9th II copy.png",
 "grabb9:35:35.12": "Grabb Smith 9th II copy-6c147db4842fd542c878fda8dc1d55390f17a774.png",
}
_ST = "a surgical step with no anatomic label, sign or measurement"
FIGSKIP = {
 "grabb9:35:35.3": "photograph of instruments and medications for closed nasal reduction",
 "optech3:P2-48:2": "case photograph of a shotgun wound, no sign or step",
 "optech3:P2-48:4": "intermediate postoperative result photograph",
 "optech3:P2-49:2": "case CT and MRI images labeled only by window and sequence, no finding described",
 "optech3:P2-51:4": "endoscope and sheath equipment photograph",
 "optech3:P2-51:5": "operating room set-up (surgeon and screen position)",
 "optech3:P2-51:T2": "endoscopic view of a percutaneous screwdriver, instrument photograph",
 "optech3:P2-52:T1": "endoscopic sinus surgery step (uncinectomy) for frontal mucocele, otolaryngologic technique outside the facial trauma cards",
 "optech3:P2-52:T2": "endoscopic sinus surgery step (anterior bullectomy), otolaryngologic technique outside the facial trauma cards",
 "optech3:P2-52:T3": "frontal recess instruments (curettes and Kuhn forceps), instrument photograph",
 "optech3:P2-52:T4": "frontal sinus trephination incision sites for mucocele drainage, otolaryngologic technique outside the facial trauma cards",
 "optech3:P2-52:T5": "trephination osteotomy step with a diamond bur, " + _ST,
 "optech3:P2-54:4": "postoperative CT images after floor repair, result only",
 "optech3:P2-54:5": "six-month postoperative gaze photographs, result only",
 "optech3:P2-56:4": "intraoperative navigation equipment photograph",
 "optech3:P2-58:T3": "pseudotarsorrhaphy stitch for corneal protection, " + _ST,
 "optech3:P2-66:T1": "photograph of reduction instruments",
 "optech3:P2-73:9": "postoperative review images, result only",
 "optech3:P2-73:T1": "case photographs (preoperative, arch bars, closure) of one panfacial patient, result only",
 "optech3:P2-74:3": "operating room set-up and neck positioning photographs",
 "optech3:P2-75:5": "postoperative photographs, result only",
 "optech3:P3-14:1": "occlusion and periapical radiograph before mandibular resection for tumor, case images",
 "optech3:P3-14:2": "photograph of tools for MMF",
 "optech3:P3-14:3": "postoperative panorex after fibula reconstruction, result only",
 "optech3:P8-71:T7": "case photographs of a child's glass lacerations before and after repair, result only",
}
for _i, _r in {"2.11": "temporary tarsorrhaphy suture placement for corneal protection, " + _ST, "2.12": "tarsorrhaphy suture tying, " + _ST,
               "2.16": "scissor dissection through orbicularis over the lateral rim, " + _ST, "2.17": "dissection between orbicularis and septum; the plane is shown by the placed sagittal Figure 2.18",
               "2.19": "incision through the orbicularis bridge, " + _ST, "2.20": "sagittal view of the bridge incision; the level of dissection is shown by the placed Figure 2.18",
               "2.25": "photograph of the internal orbit after dissection, no label", "2.26": "periosteal closure, " + _ST, "2.27": "skin closure with running suture, " + _ST,
               "3.3": "local anesthetic injection photographs", "3.4": "corneal protector placement", "3.9": "scissors in the subconjunctival plane; the plane is shown by the placed Figure 3.10",
               "3.11": "traction suture through the cut conjunctiva, " + _ST, "3.12": "periorbita incision with retractors, " + _ST, "3.13": "alternative conjunctival incision with electrocautery, photographs of a step",
               "3.14": "subperiosteal dissection photographs of the floor, " + _ST, "3.15": "closure and inferior canthopexy photographs, " + _ST,
               "3.16": "photographs of the exposure obtained, no label", "3.23": "combined approach photographs of one patient, " + _ST, "3.24": "photographs of the inferior oblique being incised, " + _ST,
               "7.4": "local anesthetic injection", "7.6": "incision through mucosa to periosteum, " + _ST, "7.7": "subperiosteal dissection of the maxilla, " + _ST,
               "7.8": "submucosal dissection of the nasal floor, " + _ST, "7.11": "finger eversion of the lip while passing the cinch suture, " + _ST,
               "7.13": "result photographs of the V–Y closure", "7.14": "remainder of the vestibular closure, " + _ST, "7.19": "transfixion incision photographs, " + _ST,
               "10.11": "photograph of posterior ramus exposure through the parotid, " + _ST,
               "11.2": "photographs of the rhytidectomy incision; the approach is shown by the placed Figure 11.6", "11.3": "skin incision and subcutaneous dissection, " + _ST,
               "11.4": "skin undermining, " + _ST, "11.5": "extent of subcutaneous dissection, " + _ST, "11.7": "drain placement and closure, " + _ST,
               "12.6": "photographs of marking the preauricular crease, " + _ST, "12.10": "periosteal stripping over the arch, " + _ST, "12.11": "vertical incision to the TMJ capsule, " + _ST,
               "12.12": "photograph of the exposed TMJ capsule, no label", "12.13": "injection of the superior joint space, TMJ arthrotomy step outside facial fracture care",
               "12.14": "entry into the TMJ capsule, TMJ arthrotomy step", "12.15": "superior joint space photograph, TMJ arthrotomy step", "12.16": "incision of the lateral disk attachment, TMJ arthrotomy step",
               "12.17": "disk mobilization photograph, TMJ arthrotomy step", "12.18": "closure of the inferior joint space, TMJ arthrotomy step", "12.19": "closure of the superior joint space, TMJ arthrotomy step",
               "12.20": "subcuticular skin closure, " + _ST,
               "13.5": "vasoconstrictor injection photographs", "13.9": "transcolumellar incision with a no. 11 blade, " + _ST, "13.10": "dissection of columellar skin, " + _ST,
               "13.11": "photographs of a large columellar vein, no sign", "13.12": "dissection over the lower lateral cartilages, " + _ST, "13.13": "continued alar cartilage dissection, " + _ST,
               "13.14": "dorsal dissection, " + _ST, "13.16": "septal exposure, " + _ST, "13.17": "closure of the transcolumellar incision, " + _ST}.items():
    FIGSKIP[f"ellis3:{_i.split('.')[0]}:{_i}"] = _r
TBLSCOPE = [s for s in FIGSCOPE if not s.startswith("netter")]
TBLSKIP = {}
TBLUSED = {}
NOTES += [
 "Run 2026-10-13 under Card Instructions v15: update run with the full figure and table mandate in one run, by the user's choice. 117 new cards; Text of existing notes unchanged; Extra gained discrepancy lines only on nk})<+O*k8, 7HWuvCgaMp, 12r3n8jJaJ and ZADH3q/pMO.",
 "Ellis chapters 1 to 14 (including the open rhinoplasty chapters 13 and 14) stay in chapter 35's scope by the user's choice. Ellis 4, 5 and 9 have no indexed figures.",
 "Netter plates 9, 10, 11, 13, 24, 25, 42, 45, 50, 52, 54, 55, 57, 61, 73, 94, 95, 97, 98 and 134 were added to chapter 35's scope in figures/chapter_scopes.json.",
 "Every figure file of this run was downscaled to 800 px wide (cards display at 450 to 600 px) so the package and the test import fit the device's free disk space; the package is about 150 MB.",
 "Michigan Table 28-2 (frontal sinus algorithm) is a flowchart and Neligan V3 Table 1.2 (IMF methods) is a table of photographs; both are placed as images under section 6.1 rule 3. The other 13 tables are recreated as HTML and every cell's words were checked against the page text.",
 "Operative Techniques P2-56 Table 1 prints its title as 'Approaches to the Medial Orbital Wal' and a cell as 'ectropion/ectropion'; the title is typed as 'Wall' and the cell is kept as printed. P8-71 Table 2 prints 'Pediatric skin ... 6-0 or 6-0' and its rows are printed with misaligned sub-rows; each cell is copied with its lines in the printed order rather than re-assigned to sub-rows.",
 "Operative Techniques P2-70 Figure 6 shows a lateral posterior open bite on the side of a condylar fracture; Grabb and the existing card tzNRb7iMOR give the open bite on the contralateral side. Per section 7.0 rule 5 the figure is placed on IY2hluoru0 (open treatment), not on tzNRb7iMOR.",
 "Operative Techniques P8-71 Table 1 tests the buccal branch by upper lip elevation and the marginal mandibular by lower lip eversion; the existing Grabb-based exam cards (wmA$:W!RCS and siblings) use cheek puffing and smiling. The table is attached and the cards are unchanged.",
 "Janis states immediate facial paresis after temporal bone fracture is an indication for exploration; WeWE3/Ao60 says palsy is explored if there is no improvement by 3 months. Both are kept; the new Janis card names the immediate case.",
 "Janis Figure 36.1 gives fracture frequency by region that differs from the Janis text ranking (angle first); the new assault/MVC card follows the text.",
 "Frontal sinus development: Janis adult size about 12 years, Review of PRS fully developed at 15; force to fracture: Janis 800–1600 lb, Michigan 800 to 2,200 lb; primary bone grafting gap: Michigan over 0.5 cm, Review of PRS over 5 mm to 1 cm, Neligan over 2 mm. Each is written as a discrepancy line in Extra.",
 "oA7Ebw+vIS (cervical spine with mandible fractures) and the new Janis cervical spine card carry only the concomitant-injury and ATLS tables; no textbook figure shows the fact, so both are tagged Needs.Figure::Facial.Trauma.",
 "g{i~>Y+nBu already carried four old Grabb figures twice in the user's copy; nothing was removed.",
 "The pasted web images in Extra on several hand-written notes (paste-*.jpg) cannot be matched to index figures from here and are left as they are.",
 "The 2025 in-service rationale PDF is scanned; only clean OCR sentences were used, and none of the new cards depends on it.",
]

# ---------------- 2026-10-25 close-out: the two notes still without an image (cervical spine with facial fractures)
# Tier 1 searched (figidx.py find 'cervical spine|C-spine'): no textbook figure shows either number. Tier 2 cannot be downloaded from
# either shell; Kim chose generated diagrams for imageless notes (2026-10-25). Each diagram charts only the numbers on its card.
GENT = "!!PSU::Generated.Figure::Facial.Trauma"
def _fig(cap, file, w=450): return f'{cap}<br><img src="{file}" style="width: {w}px;">'
_CO = {"GCS1": ("a", _fig("Diagram (generated from the ASPS in-service rationale). Cervical spine injury with mandible fractures.", "Gen_ch035_cspine_mandible_fracture.png"), "Gen_ch035_cspine_mandible_fracture.png", [GENT]),
       "GCS2": ("j", _fig("Diagram (generated from Janis Ch. 35). Cervical spine injury and facial injury.", "Gen_ch035_cspine_facial_injury.png"), "Gen_ch035_cspine_facial_injury.png", [GENT])}
K.update(_CO)
_ASSIGN_CO = {"oA7Ebw+vIS": ["GCS1"], "CWwJO69GwB": ["GCS2"]}
figrun.apply(35, NEW, UPD, K, _ASSIGN_CO, strict=False)
import carry; carry.record_mine(35, K, _ASSIGN_CO)
_gm = _json.load(open(f"{upd.PLANS}/ch035_guids.json"))
for _c in NEW:
    if _gm.get(upd.norm(_c["t"])) in _ASSIGN_CO: _c["tags"] = [x for x in _c.get("tags", []) if x != NF]
for _g in _ASSIGN_CO:
    if _g in UPD: UPD[_g]["tags_rm"] = list(dict.fromkeys(UPD[_g].get("tags_rm", []) + [NF]))
NOTES += [
 "2026-10-25 close-out: generated diagrams (Generated.Figure::Facial.Trauma) on oA7Ebw+vIS (cervical spine injury in 4.4 to 10% of mandible fractures, 5.1% with an isolated mandible fracture; in-service rationale) and CWwJO69GwB (1-4% of facial injuries, diagnosis delayed in 10-25%, spinal precautions; Janis Ch. 35). Needs.Figure removed from both. Every chapter note now carries an image.",
 "Oq+mRY7Xhf (traumatic hyphema) was edited by Kim in Anki on 2026-10-16 ('3% to 30%'); this plan does not touch it, so the package does not carry it. The working collection still has the older wording.",
]
UPD.setdefault("Oq+mRY7Xhf", {})["sub"] = dict(t=("3 to 30%", "3% to 30%"))
UPD["Oq+mRY7Xhf"]["why"] = "Kim's own edit in Anki on 2026-10-16 ('3% to 30%'), copied so the working collection and any later package keep it"
NOTES[-1] = "Oq+mRY7Xhf (traumatic hyphema): Kim's 2026-10-16 Anki edit ('3% to 30%') is copied into the working collection by this plan, so no later package reverts it."
carry.apply(35, UPD)
