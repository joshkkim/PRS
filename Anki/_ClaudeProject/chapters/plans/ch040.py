import sys, os; sys.path.insert(0, os.path.expanduser("~/mnt/Anki/_ClaudeProject/scripts")); import upd
# Grabb 40 - Reconstruction of Acquired Lip and Cheek Deformities. Update run 2026-10-31 (v16). Pass 1: Grabb, Janis 42 and 44, Michigan 21, Netter 31.
SOURCES = ["Grabb ch40 (full, incl. chapter questions)", "Janis ch44 Lip Reconstruction", "Janis ch42 Cheek Reconstruction", "Michigan ch21 Lip and Cheek Reconstruction",
           "ISE Facial and lip recon deck (lip and cheek items; facial palsy items belong to other chapters)", "ISE Lip and Chin Reconstruction deck (lecture slides, no questions)",
           "Hoppe in-service review (lip and cheek lines)", "Netter plate 31"]
G = " [Grabb Ch. 40]"; J4 = " [Janis Ch. 44]"; J2 = " [Janis Ch. 42]"; M = " [Michigan Ch. 21]"; I = " [ASPS in-service rationale]"; H = " [Hoppe in-service review]"
GT = "!!PSU::Resources::Grabbs.Smith::Part.IV::(040)_Lip_and_Cheek_Reconstruction"
J44T = upd.tag("janis", 44); J42T = upd.tag("janis", 42); M21T = upd.tag("michigan", 21)
XT = dict(j=J44T, m=M21T)
XJ2 = {"j": J42T}
NL = "!!PSU::Resources::Neligan::Volume.III::(011)_Lip_Reconstruction"
NC = "!!PSU::Resources::Neligan::Volume.III::(010)_Local_Facial_Flaps"
BR = "!!PSU::Board.Recall::Lip.and.Cheek.Reconstruction"

def _f(cap, file, w=450): return f'{cap}<br><img src="{file}" style="width: {w}px;">'
GC = {1: "Topographic anatomy of the lips. Medial aesthetic subunit of the upper lip is depicted by the shaded red area, and the lateral aesthetic subunits are depicted by shaded blue areas.",
      2: "Muscles of facial expression.", 3: "Reconstruction of left upper lip cutaneous defect with V-Y advancement flap.",
      4: "Vermilion reconstruction. A. Reconstruction of a partial-thickness upper lip defect using a unipedicle vermilion lip switch flap. The pedicle is divided 10 to 14 days later at a second-stage procedure. B. Laterally based vermilion musculomucosal advancement flap supplied by labial artery.",
      5: "Wedge excisions of the lower lip using shield (A) and W-plasty designs (B).", 6: "Full-thickness defect involving central upper lip reconstructed with an Abbe flap.",
      7: "The Estlander flap rotates upper lip tissue to the lower but results in blunting of the commissure and loss of the normal taper of the vermilion.",
      8: "Z-plasty modification of the Gillies fan flap technique.", 9: "The Karapandzic technique.", 10: "Webster modification of the Bernard-Burow technique.",
      11: "Rhomboid flap for reconstruction of a left temple defect.", 12: "Inferiorly based cervicofacial advancement flaps for reconstruction of a lateral cheek defect."}
def GF(n): return _f(f"Figure 40.{n}. {GC[n]}", f"GrabbSmith9_ch040_fig40.{n}.png")
JC = {"42.1": "Subunits of the cheek. (1, medial or infraorbital unit; 2, zygomatic unit; 3, buccomandibular unit; 4, lateral or preauricular unit)", "42.2": "Rhomboid flap.",
      "42.3": "Ideally, rhomboid flaps are designed to take tissue from areas with laxity or excess and that allow the incisions to lie in the relaxed skin tension lines.",
      "42.4": "Bilobed flap.", "42.5": "Cervicofacial flap.", "42.6": "Anteriorly/inferomedially based cervicofacial flap with extension onto neck.",
      "42.7": "Pectoralis major salvage flap with two skin paddles, one for the intraoral defect and one for the cutaneous defect.",
      "44.1": "External anatomy of the lips.", "44.2": "Aesthetic subunits of the face and lips.", "44.3": "Internal anatomy of the lips.",
      "44.4": "Axial myovermilion advancement flap. A, The flap is elevated deep to the labial artery. B and C, Forward advancement of the flap allows primary closure of the defect.",
      "44.5": "Myomucosal V-Y advancement flap. A, Focal lower lip vermilion deficiency. B, V design of the myomucosal advancement flap. C, Local volume increase following V-Y advancement flap.",
      "44.6": "Vermilion lip switch flap. A, Left upper and lower lip volume deficiency. B, A right upper lip random vermilion pedicle flap is elevated. C, The pedicle is divided at 14 days. D, The flap adds volume to the left lower lip vermilion, and the donor site is closed primarily.",
      "44.7": "Vermilion reconstruction by advancement of buccal mucosa.", "44.8": "A, Algorithm for upper lip reconstruction. B, Algorithm for lower lip reconstruction.",
      "44.9": "Wedge excision of lesions. A, W-shaped excision. B, V-shaped excision of the lower lip. C, V-shaped excision of an upper lip lesion, tapered into the nasolabial fold. D, Shield excision. E, Double-barrel excision. F, Single-barrel excision.",
      "44.10": "Abbe flap. A, Example of a rectangular design of a lip switch flap that fills an upper lip defect. The continuity of the labial artery is maintained in the pivoting portion of the flap. D, The pedicle is divided and inset at 14-21 days.",
      "44.11": "Combination of perialar crescentic excision and central Abbe flap. A, Flap elevation and perialar crescentic excisions. B and C, The flap pedicle is divided and inset at about 14 days.",
      "44.12": "Estlander flap for upper lip reconstruction. A, The lower lip flap is designed to be no more than half the size of the upper lip defect. B, The flap is rotated about the vermilion, which harbors its blood supply from the contralateral labial artery. C, Three-layer closure of the inset flap and donor site.",
      "44.13": "Estlander flap for lower lip reconstruction. A, The flap is designed to be one-third to one half the size of the defect. The commissure must be involved. B, A full-thickness upper lateral lip flap is rotated into the lower lip defect. Blood supply to the flap is at the pivot point from the contralateral upper labial artery.",
      "44.14": "Upper lip Karapandzic flap with Burow's triangles.",
      "44.15": "Lower lip Karapandzic flap. A, The width of the circumoral incision must be equal to the height of the defect at all points of the flap. B, The labial arteries and buccal nerve branches are identified and preserved bilaterally. C, Three-layer closure following medial advancement of the flaps.",
      "44.16": "Modified Bernard-Burow procedure. Burow's triangles are resected more laterally along the nasolabial fold and only involve the resection of skin and some subcutaneous tissue. B, Medial advancement of the lower cheek flaps is followed by three-layer closure at the midline and vermilion reconstruction with buccal mucosa.",
      "44.17": "Total lip reconstruction with a free radial forearm fasciocutaneous flap and a palmaris longus tendon graft to the modiolus."}
def JF(n): ch = n.split(".")[0]; return _f(f"Figure {n}. {JC[n]}", f"Janis_ch0{ch}_fig{n}.png")
MC = {1: "External lip anatomy.", 2: "Reconstructive algorithm for full-thickness lip defects.",
      3: "Abbe flap. A: An upper lip defect is being prepared. B: The Abbe flap has been rotated into the defect. The flap is perfused by the labial vessels. C: After two or three weeks the flap is divided and inset.",
      4: "A: Estlander flap. B: Reverse Estlander flap.",
      5: "Karapandzic flap. The flap elements are incised and elevated (left). Small Burow's triangles may be excised to facilitate rotation. The blood vessels and facial nerve branches are preserved (inset). The flaps are rotated into position and closed (right).",
      6: "Bilateral modified Bernard-Burrow's technique.", 7: "Mustardé cervicofacial flap."}
def MF(n): return _f(f"Figure 21-{n}. {MC[n]}", f"Michigan_ch021_fig21.{n}.png")
NET = _f("Netter Plate 31. Muscles of facial expression: lateral view.", "Netter_plate31.png", 500)
T441 = ('<b>Table 44.1. Origins, Insertions, and Actions of Muscles of the Lips.</b><br><table border="1" cellpadding="3" style="border-collapse:collapse;">'
        '<tr><th>Muscle</th><th>Origin</th><th>Insertion</th><th>Innervation</th><th>Action</th></tr>'
        '<tr><td>Buccinator</td><td>Alveolar process of maxilla and mandible, and along pterygomandibular raphe</td><td>Orbicularis oris</td><td>Buccal branch</td><td>Compresses cheeks</td></tr>'
        '<tr><td>Depressor anguli oris</td><td>Lateral aspect of mental tubercle of mandible</td><td>Modiolus</td><td>Mandibular branch</td><td>Lowers angle of mouth</td></tr>'
        '<tr><td>Depressor labii inferioris</td><td>Between mandibular symphysis and mental foramen, along oblique line of mandible</td><td>Skin of lower lip</td><td>Mandibular branch</td><td>Draws lip downward and laterally</td></tr>'
        '<tr><td>Levator anguli oris</td><td>Maxilla, inferior to infraorbital foramen</td><td>Modiolus</td><td>Buccal branch</td><td>Elevates angle of mouth</td></tr>'
        '<tr><td>Levator labii superioris</td><td>Maxilla, medial half of infraorbital margin</td><td>Modiolus and orbicularis oris of upper lip</td><td>Buccal branch</td><td>Elevates upper lip</td></tr>'
        '<tr><td>Levator labii superioris alaeque nasi</td><td>Frontal process of maxilla</td><td>Upper lip orbicularis oris, nasal cartilages</td><td>Buccal branch</td><td>Elevates upper lip, flares nostrils</td></tr>'
        '<tr><td>Mentalis</td><td>Incisive fossa of mandible</td><td>Skin of chin</td><td>Mandibular branch</td><td>Elevates and protrudes lower lip</td></tr>'
        '<tr><td>Orbicularis oris</td><td>Alveolar border of maxilla, mandible</td><td>Circumferentially around mouth, interdigitates with other muscles</td><td>Buccal branch</td><td>Sphincter of lips, assists in lip protrusion</td></tr>'
        '<tr><td>Platysma</td><td>Skin over deltopectoral region</td><td>Mandible and skin of lower face, including lip</td><td>Cervical branches</td><td>Lowers lower lip</td></tr>'
        '<tr><td>Risorius</td><td>Parotid fascia</td><td>Modiolus</td><td>Buccal branch</td><td>Draws angle of mouth laterally</td></tr>'
        '<tr><td>Zygomaticus major</td><td>Zygoma, anterior to temporal-zygomatic suture</td><td>Modiolus</td><td>Buccal branch</td><td>Draws angle of mouth superolaterally</td></tr>'
        '<tr><td>Zygomaticus minor</td><td>Zygoma, posterior to zygomaticomaxillary suture</td><td>Skin of upper lip</td><td>Buccal branch</td><td>Elevates upper lip</td></tr></table>')
def j(*parts): return "<br>".join(parts)

# ---------- source sentences reused on several cards
S_WR = "The white roll is a myocutaneous ridge formed by fibers of the orbicularis oris muscle that lies just outside the boundary of the vermilion." + G
S_SUB = "The lower lip is a single aesthetic unit that extends to the melolabial folds laterally and the labiomental crease inferiorly." + G
S_ABBE_EST = "There are two types of lip switch flaps: the Abbe flap, which is used to reconstruct the central upper lip, and the Estlander flap, which is used to reconstruct the commissure." + G
S_WIDTH = "In general, the width of the flap should be about half of the width of the defect, which will reduce both lips by about the same amount. The height of the flap should be the same as the height of the defect." + G
S_KAR = "The Karapandzic flap is a rotation-advancement flap along the nasolabial fold that preserves the neurovascular supply unlike the Gillies fan flap and has the advantages of allowing for a functional and sensate reconstruction." + G
S_CF_ANCHOR = "Anchoring of the flap to the periosteum of the zygoma with permanent sutures is essential to minimize risk of postoperative ectropion regardless of which lower eyelid incision is used." + G
I_CF67 = "Anchoring of the flap to the zygoma is recommended to reduce tension on the lower eyelid that could lead to ectropion." + I

NEW = [
# ================= LIP ANATOMY
dict(t="The white roll is a myocutaneous ridge formed by fibers of the {{c1::orbicularis oris}} just outside the vermilion border.",
     g=j(S_WR, GF(1)), j=j("White roll: Ridge formed by orbicularis oris" + J4, JF("44.1")), m=MF(1), tags=[NL]),
dict(t="The upper lip has a {{c1::medial philtral subunit and two lateral subunits}}, whereas the lower lip is a single aesthetic unit.",
     g=j(S_SUB + "<br>" + "Medial aesthetic subunit of the upper lip is depicted by the shaded red area, and the lateral aesthetic subunits are depicted by shaded blue areas." + G, GF(1)),
     j=j("Aesthetic units of the lips: Upper lip: Lateral, Medial/philtral. Lower lip (one unit)" + J4, JF("44.2")),
     m=j("The lips are divided into four subunits: Philtrum: Between the philtral columns. Lateral wings: Between each philtral column and nasolabial fold. Lower lip: The entire lower lip is a single subunit" + M, MF(1)), tags=[NL]),
dict(t="The normal intercommissural distance is {{c1::5 to 6 cm}}, with the commissures in line with the {{c2::medial limbus}}.",
     g=j("The normal length of the lips between commissures is approximately 5 to 6 cm, and the commissures typically are in line with the medial limbus with these landmarks determining one of the vertical aesthetic units of the face." + G, GF(1)),
     m=j("The normal intercommissural distance in an adult at rest is 5 to 6 cm. This width is approximately the distance between the medial limbi of the corneas." + M, MF(1)), tags=[NL]),
dict(t="The most important muscle for oral competence is the {{c1::orbicularis oris}}.",
     g=j("The orbicularis oris muscles provide the sphincter function of the lips and are the most important muscles for oral competence." + G, GF(2)),
     j=j("Reconstruction of orbicularis oris is important to maintain sphincteric activity of the lip." + J4, JF("44.3"), T441),
     m="Orbicularis oris muscles: The primary muscles for closure of the lips. Function as a sphincter for the oral cavity and also act to evert the lips." + M, n=NET, tags=[NL]),
dict(t="The orbicularis oris has no bony attachments and originates at the {{c1::modiolus}}.",
     g=j("They are arranged circularly around the mouth and have no bony attachments but rather originate at the modiolus, which is a complex network of perioral muscles that move the corners of the mouth." + G, GF(2)),
     j=j("Modiolus: Attachment site lateral to the commissure for multiple muscles" + J4, JF("44.3"), T441), n=NET, tags=[NL]),
dict(t="The principal elevator of the lower lip is the {{c1::mentalis}}.", x="also pushes food out of the gingivobuccal sulcus",
     g=j("The mentalis muscle plays an important role in elevating the lower lip and helping to push food out of the gingivobuccal sulcus." + G, GF(2)),
     m="The paired mentalis muscles a. Principle elevators of the lower lip. b. They arise from the lower border of the mandible and insert into the soft tissues of the chin below the level of the labiomental crease. c. Innervation is by the marginal mandibular branch of the facial nerve." + M,
     j=j(JF("44.3"), T441), n=NET, tags=[NL]),
dict(t="The lip depressors, the depressor anguli oris and depressor labii inferioris, are innervated by the {{c1::marginal mandibular}} nerve.",
     g=j("Muscles that depress the lip include the depressor anguli oris and the depressor labii inferioris, which are both innervated by the marginal mandibular nerve branch of the facial nerve." + G, GF(2)),
     m="Lip depressors a. Include the paired depressor anguli oris and depressor labii inferioris muscles. b. Innervation is by the marginal mandibular branch of the facial nerve." + M,
     j=j(JF("44.3"), T441), n=NET, tags=[NL]),
dict(t="The lip elevators are innervated by the {{c1::zygomatic and buccal}} branches of the facial nerve.", x="levator anguli oris, levator labii superioris, zygomaticus major and minor",
     g=j("There are several muscles that contribute to lip elevation including the levator anguli oris, levator labii superioris, zygomaticus major, and zygomaticus minor muscles." + G, GF(2)),
     m="Lip elevators a. Include the paired levator anguli oris, levator labii superioris, zygomaticus major, and zygomaticus minor muscles. b. Innervation is by the zygomatic and buccal branches of the facial nerve." + M,
     j=j(JF("44.3"), T441), n=NET, tags=[NL]),
dict(t="The platysma adds lateral lower lip depression in a full denture smile and is innervated by the {{c1::cervical}} branch of the facial nerve.",
     m="The paired platysma muscles also provide some lateral lower lip depression (e.g., during full denture smile) and are innervated by the cervical branch of the facial nerve." + M,
     j=j(T441, JF("44.3")), n=NET, g=GF(2), tags=[NL]),
dict(t="The labial arteries arise from the facial artery about {{c1::1.5 cm}} lateral to the oral commissure.",
     g=j("The labial arteries arise from the facial artery approximately 1.5 cm lateral to the oral commissure and typically run in the submucosal plane on the intraoral side of the lip." + G, GF(4)),
     j=j("Blood supply: Superior and inferior labial arteries (branches of facial artery)" + J4, JF("44.3")), tags=[NL]),
dict(t="The labial arteries typically run in the {{c1::submucosal}} plane on the intraoral side of the lip.",
     x="[GRABB: submucosal plane on the intraoral side; MICHIGAN: between orbicularis oris and mucosa within the vermilion; JANIS: deep to the orbicularis oris at about the red line]",
     g=j("The labial arteries arise from the facial artery approximately 1.5 cm lateral to the oral commissure and typically run in the submucosal plane on the intraoral side of the lip." + G, GF(4)),
     m="The labial artery usually lies between the orbicularis oris muscle and mucosa within the vermillion portion of the lip." + M,
     j=j("Superior and inferior labial arteries (branches of facial artery). Found deep to the orbicularis oris at approximately the level of the red line" + J4, JF("44.4")), tags=[NL]),
dict(t="Sensation of the upper lip is from the {{c1::infraorbital}} nerve and of the lower lip from the {{c2::mental}} nerve.",
     g=j("Sensory innervation is from the branches of the trigeminal nerve with the infraorbital (V2) nerve supplying the upper lip and the mental nerve (V3) supplying the lower lip." + G),
     j=j("Sensory innervation: Trigeminal nerve. Upper lip: Infraorbital nerve (V2). Lower lip: Mental nerve (V3)" + J4, JF("44.3")),
     m="Upper lip: The infraorbital nerve is the terminal branch of the maxillary division of the trigeminal nerve (V2). Lower lip: The mental nerve is the terminal branch of the mandibular division of the trigeminal nerve (V3)." + M, n=NET, tags=[NL]),
dict(t="Anesthesia of the superior philtrum may require injection at the columellar base because of supply from the {{c1::nasopalatine}} nerve.",
     g=j("Anesthesia of the superior aspect of the philtrum, which can be innervated by a branch of the nasopalatine nerve, may require direct injection at the base of the columella." + G, GF(1)), j=JF("44.3"), tags=[NL]),
dict(t="The central lower lip drains to the {{c1::submental}} nodes and may cross the midline.", x="lateral lower lip: ipsilateral submandibular nodes",
     j=j("Lower lip: Lateral thirds drain to ipsilateral submandibular nodes. Medial third drains to submental and submandibular nodes. It may cross midline" + J4, JF("44.3")),
     m="The upper lip and lower lateral lip segments drain into the submandibular nodes. The central lower lip drains into the submental nodes." + M,
     g="The lower lip also drains to the submandibular nodes via the submental nodes in the midline with more crossover on either side compared with the upper lip." + G + "<br>" + GF(1), tags=[NL]),
dict(t="The upper lip drains primarily to the ipsilateral {{c1::submandibular}} nodes.", x="occasionally preauricular, infraauricular parotid, or submental nodes",
     j=j("Upper lip: Primarily drains to ipsilateral submandibular nodes. Occasionally drains to ipsilateral preauricular, infraauricular parotid, or submental nodes" + J4, JF("44.3")),
     m="The upper lip and lower lateral lip segments drain into the submandibular nodes." + M, g=GF(1), tags=[NL]),
dict(t="Lip cancers posterior to the {{c1::wet-dry line}} behave like intraoral tumors, with a higher risk of metastasis.", x="anterior to it: behave like cutaneous tumors",
     m=j("Vermillion cancers (anterior to wet-dry line) behave like cutaneous tumors, but those posterior to this landmark behave like intraoral tumors (higher risk of metastasis)." + M, MF(1)),
     j=j("Red line: Wet-dry vermilion line" + J4, JF("44.1")), tags=[NL]),
dict(t="The recommended margin for lip squamous cell carcinoma is {{c1::7 to 10 mm}}, versus {{c2::2 to 4 mm}} for basal cell carcinoma.",
     m=j("A surgical margin of 7 to 10 mm is recommended for squamous cell carcinoma. For basal cell carcinoma, a surgical margin of 2 to 4 mm is recommended." + M, MF(1)), tags=[NL]),
# ================= DEFECT ANALYSIS, GOALS
dict(t="The most important consideration when analyzing a lip defect is the amount of remaining {{c1::vermilion}}.", x="functional muscle under the vermilion determines preserved sphincter function",
     g=j("The most important consideration when analyzing a lip defect is the amount of remaining lip vermilion. Functional muscle underlies the vermilion and determines how much sphincter function is preserved." + G, GF(1)),
     j=JF("44.8"), m=MF(2), tags=[NL]),
dict(t="Reducing the oral aperture to under {{c1::50%}} of the preoperative stoma produces significant dysfunction.",
     j=j("Oral aperture preservation: Reduction to &lt;50% of the preoperative stoma produces significant dysfunction" + J4, JF("44.8")), m=MF(2), tags=[NL]),
dict(t="In elderly patients, the oral stoma size after lip reconstruction must allow postoperative {{c1::denture}} placement.",
     m=j("In the elderly, why is it important to consider oral stoma size when planning the reconstruction? To ensure postoperative denture placement." + M, MF(2)),
     j=j("Patients with dentures require special consideration to maintain an adequate oral aperture." + J4, JF("44.8")), tags=[NL]),
# ================= SUPERFICIAL AND VERMILION
dict(t="Cutaneous defects of the philtrum heal best by {{c1::secondary intention}} if small or with a {{c2::full-thickness skin graft}} if larger.",
     g=j("In this area, healing by secondary intention for smaller defects or with a full-thickness skin graft for larger defects provides the optimal appearance." + G, GF(1), GF(3)),
     m="If the defect is confined to the philtrum, consider healing by secondary intention or full-thickness skin grafting." + M, j=JF("44.2"), tags=[NL]),
dict(t="Vermilion lesions are excised {{c1::perpendicular}} to the white roll to ensure its alignment.",
     g=j("Lesions at the vermilion border are typically excised perpendicularly to the white roll to ensure proper alignment." + G, GF(1)),
     m=j("Lesions of the vermillion are preferentially excised perpendicular to the white roll in order to facilitate alignment of this landmark." + M, MF(1)), j=JF("44.9"), tags=[NL]),
dict(t="Small defects limited to the vermilion are closed with horizontally designed musculomucosal {{c1::V-Y advancement}} flaps.",
     g=j("Small defects limited to the vermilion can be closed with horizontally designed musculomucosal V-Y advancement flaps." + G, GF(4)),
     m="Small defects can be treated with musculomucosal V–Y advancement flaps (generally horizontally oriented)." + M, j=j("V-Y advancement: Useful for a notch or vermilion defect" + J4, JF("44.5")), tags=[NL]),
dict(t="The axial myovermilion advancement flap is elevated {{c1::deep::superficial/deep}} to the labial artery.",
     j=j(JF("44.4"), "Subtotal vermilion deficiency (50%): Axial myovermilion advancement flap" + J4), g=GF(4), tags=[NL]),
dict(t="Vermilion reconstructed by buccal mucosal advancement has good color but is prone to becoming {{c1::dry and scaly}}.",
     x="inward contracture and thinning of the lower lip from mucosal retraction",
     j=j("Buccal mucosal advancement: Wet buccal mucosa replaces deficient vermilion. Resultant lip has good color. It is prone to become dry and scaly" + J4, JF("44.7")),
     g=j("Larger, partial-thickness vermilion defects can be reconstructed by undermining and advancing the adjacent buccal mucosa over the remnant orbicularis oris muscle. Disadvantages of this technique include inward contracture and thinning of the lower lip because of mucosal retraction." + G, GF(4)), tags=[NL]),
dict(t="After vermilionectomy, the retrolabial mucosal advancement flap is dissected between the orbicularis oris and the {{c1::accessory salivary glands}}.",
     x="the glands are included in the mucosal flap",
     m="Large defects (such as after vermillionectomy for precancerous lesions) involving the entire vermillion can be resurfaced with a retrolabial mucosal advancement flap and dissected to the sulcus at a level between the orbicularis oris muscle and the accessory salivary glands, which are included in the mucosal flap" + M,
     j=JF("44.7"), g=GF(4), tags=[NL]),
dict(t="The pedicle of a vermilion lip switch flap is divided at a second stage {{c1::10 to 14 days}} later.", x="[GRABB: 10 to 14 days; JANIS: 14 days]",
     g=j("The pedicle is divided 10 to 14 days later at a second-stage procedure." + G, GF(4)), j=j("The pedicle is divided at 14 days." + J4, JF("44.6")), tags=[NL]),
dict(t="The facial artery musculomucosal flap is an axial flap based superiorly or inferiorly on the {{c1::facial}} vessels.", x="rotated from intraorally to reconstruct vermilion defects",
     g=j("The facial artery musculomucosal (FAMM) flap is an axially based flap based superiorly or inferiorly on the facial vessels that can be rotated from intraorally to reconstruct vermilion defects." + G, GF(4)),
     j=JF("44.3"), tags=[NL]),
dict(t="Tongue flaps for the lip use the {{c1::lateral or ventral}} surface to avoid the rough papillae of the dorsum.",
     x="two-stage: pedicle division and inset<br>[GRABB: lateral or ventral surfaces; MICHIGAN: dorsal tongue for upper lip, volar tongue for lower lip]",
     g=j("Finally, tongue flaps can be used for lip reconstruction specially to provide significant bulk. They require a second stage for pedicle division and flap inset. The lateral or ventral surfaces should primarily be used to avoid the papillae on the dorsal surface, which has a rough texture." + G, GF(4)),
     m="Staged tongue flap: Dorsal tongue for upper lip and volar tongue for lower lip." + M, j=j("Tongue flap: Two-stage procedure. Transfers ventral tongue tissue to lip defect" + J4, JF("44.7")), tags=[NL]),
# ================= FULL THICKNESS: SMALL
dict(t="Full-thickness defects up to {{c1::one-third}} of the lower lip and {{c2::one-fourth}} of the upper lip can be closed directly as a wedge.",
     x="[GRABB: lower lip one-third, upper lip one-fourth; MICHIGAN: upper lip up to 25%, lower lip up to 40%]",
     g=j("Full-thickness defects occupying up to one-third of the width of the lower lip and up to one-fourth of the upper lip can be directly closed as a wedge. All lip closures should be performed in three layers including the mucosa, the orbicularis oris muscle, and the skin." + G, GF(5)),
     j=j("Primary closure: Indication: Less than one-third of lip absent" + J4, JF("44.9"), JF("44.8")), m=j(MF(2)),
     a="Small full-thickness defects of the lip (25–33%) as described in this case are best repaired with primary closure using a vertical excision of remaining lip structures to enable a tension-free closure." + I, tags=[NL, BR]),
dict(t="A {{c1::W-plasty}} wedge design keeps a lower lip scar above the labiomental crease.",
     g=j("In addition, larger defects can be closed using a W-plasty design to keep the scar above the labiomental crease (Figure 40.5)." + G, GF(5)),
     m="Shield or wedge excision: Preferred design around lip lesion for excision. Can be modified into a “W” on the lower lip to limit the length of closure and prevent disruption of the labiomental or nasolabial creases." + M,
     j=JF("44.9"), tags=[NL]),
dict(t="Bilateral labiomental crease excisions that allow primary closure of a lower lip defect slightly over one-third are the {{c1::Schuchardt}} procedure.",
     m=j("For defects slightly larger than one-third of the lower lip, bilateral labio-mental crease excisions (Schuchardt procedure) can provide enough laxity for primary closure." + M, MF(2)), g=GF(5), j=JF("44.9"), tags=[NL]),
# ================= INTERMEDIATE: LIP SWITCH
dict(t="The {{c1::Abbe}} flap reconstructs the central upper lip, and the {{c2::Estlander}} flap reconstructs the commissure.",
     x="[GRABB: Estlander for commissure defects; JANIS: lower lip defect with commissure involved, Karapandzic first choice, Estlander second]",
     g=j(S_ABBE_EST, GF(6), GF(7)), j=j(JF("44.8"), JF("44.10"), JF("44.13")), m=j(MF(3), MF(4)),
     a="The Estlander flap is a full-thickness, cross-lip transposition flap designed to reconstruct lateral defects of the lower lip (one to two thirds) requiring recreation of the oral commissure." + I, tags=[NL, BR]),
dict(t="A lip switch flap is designed about {{c1::half}} the width of the defect so that both lips are reduced equally.",
     g=j(S_WIDTH, GF(6)), j=j("Flap design: Half the width of the defect. Full thickness" + J4, JF("44.10"), JF("44.12")),
     m=j("The width of the flap should be about half of the defect (to allow for proportional reduction of both lips)." + M, MF(3)), tags=[NL]),
dict(t="The height of a lip switch flap should equal the {{c1::height of the defect}}.",
     g=j(S_WIDTH, GF(6)), m=j("The height of the flap should match that of the defect." + M, MF(3)), j=JF("44.10"), tags=[NL]),
dict(t="The maximum width of an Abbe flap is typically about {{c1::2 cm}}.",
     g=j("The Abbe flap is designed with the pedicle centered at the defect. Its maximum width is typically approximately 2 cm, although it is best to not include the philtral column when the upper lip is used to reconstruct the lower lip." + G, GF(6)),
     m=j("Abbe flap: A two-staged lip-switch procedure where a full-thickness flap of up to one-third of the donor lip can be used to reconstruct up to a two-third defect of the recipient lip." + M, MF(3)), j=JF("44.10"), tags=[NL]),
dict(t="The Abbe flap pedicle is divided after about {{c1::2 to 3 weeks}}, once flap viability has been tested.",
     g=j("The pedicle is divided after approximately 2 to 3 weeks, and the flap viability is tested before flap division." + G, GF(6)),
     j=j("Second-stage timing: 2–3 weeks. Test flap viability before flap take down" + J4, JF("44.10"), JF("44.11")),
     m=j("The flap is rotated 180° on its pedicle (labial artery) and remains for about 3 weeks, when the pedicle is divided." + M, MF(3)), tags=[NL]),
dict(t="A reverse Abbe flap for the lower lip must never take the {{c1::central upper lip}}, which holds the philtral columns and dimple.",
     g=j("Of note, the reverse Abbe flap based on the superior labial artery can be used for reconstructing lateral or midline lower lip defects. However, the central upper lip should never be used as the donor site given the irreplaceable anatomic landmarks of the philtral columns and dimple." + G, GF(1)),
     m=MF(3), j=JF("44.10"), tags=[NL]),
dict(t="In the upper lip, an Abbe flap is preferred to sliding reconstructions because it preserves the {{c1::Cupid's bow, oral commissure, and modiolus}}.",
     j=j("An Abbe flap is preferred to a sliding reconstruction (e.g., Karapandzic, Estlander, or Bernard-Burow) in the upper lip, because it can preserve the Cupid’s bow, oral commissure, and modiolus." + J4, JF("44.11"), JF("44.10")),
     g=j("The Abbe flap is particularly useful for reconstructing the philtral subunit of the upper lip without flattening the upper lip contour (Figure 40.6)." + G, GF(6)), m=MF(3), tags=[NL]),
dict(t="A cuff of labial mucosa is kept around the Abbe flap pedicle to allow {{c1::venous drainage}}.",
     m=j("Several millimeters of labial mucosa should be maintained around the pedicle to allow for venous drainage." + M, MF(3)),
     j=j("Leave a small cuff of muscle around the vascular pedicle" + J4, JF("44.10")), g=GF(6), tags=[NL]),
dict(t="Commissure blunting after an Estlander flap is corrected by secondary {{c1::commissuroplasty}} about {{c2::6 months}} later.",
     g=j("This can sometimes result in blunting and medialization of the commissure. Therefore, secondary commissuroplasty may be required to improve appearance and mouth opening after approximately 6 months following initial reconstruction." + G, GF(7)),
     m=j("What secondary procedure do Estlander flaps sometimes require? Commissuroplasty to correct rounded commissure." + M, MF(4)),
     j=j("Disadvantages: Distortion of oral animation. Modiolus altered. May require secondary commissuroplasty" + J4, JF("44.13")), tags=[NL]),
dict(t="The Estlander flap has a more tenuous blood supply than the Abbe flap because it relies on the {{c1::contralateral}} labial artery.",
     m=j("Blood supply more tenouous than the Abbe flap because it comes from contralateral labial artery." + M, MF(4)),
     j=j("Blood supply: Contralateral labial artery of opposite lip" + J4, JF("44.12"), JF("44.13")), g=GF(7), tags=[NL]),
# ================= INTERMEDIATE: CIRCUMORAL
dict(t="The Gillies fan flap causes microstomia and loss of oral competence from {{c1::denervation}} of the orbicularis oris.",
     g=j("Disadvantages of this technique include significant microstomia and loss of oral competence caused by denervation of the orbicularis oris muscle." + G, GF(8)), j=JF("44.8"), m=MF(5), tags=[NL]),
dict(t="The {{c1::Karapandzic}} flap is a circumoral rotation-advancement flap that preserves the neurovascular supply for a sensate, functional lip.",
     g=j(S_KAR, GF(9)), j=j("Karapandzic flap advantages: Single-stage procedure. Sensate. Muscular continuity. Oral sphincter competence. Preserves the philtrum and modiolus" + J4, JF("44.15"), JF("44.14")),
     m=j("A modification of the Gillies’ fan flap, this one-stage technique preserves motor and sensory function through meticulous dissection of the neurovascular pedicles and is ideal for large central defects of up to 80% of the lower lip" + M, MF(5)),
     a="Karapandzic flaps are appropriate for reconstruction of defects involving one to two thirds of the lower lip, such as the one in this patient. The Karapandzic technique involves performing circumoral incisions and mobilizing the orbicularis oris muscle, while preserving its innervations and vascular supply." + I, tags=[NL, BR]),
dict(t="A unilateral Karapandzic flap reconstructs defects up to {{c1::50%}} of lip width, and bilateral flaps up to {{c2::two-thirds}}.",
     x="[GRABB: bilateral up to two-thirds, 75% in the key points; MICHIGAN: up to 80% of the lower lip]",
     g=j("A unilateral Karapandzic flap can reconstruct defects up to 50% of the lip width, while bilateral defects can reconstruct defects involving up to two-thirds of the lip." + G, GF(9)),
     m=MF(5), j=JF("44.15"), tags=[NL]),
dict(t="The most common complication of the Karapandzic flap is {{c1::microstomia}}.",
     m=j("What is the most common complication of the Karapandzic flap? Microstomia." + M, MF(5)),
     g=j("As with the lip switch flaps, microstomia is inevitable in these patients as well as rounding of the commissure and displacement of the modiolus." + G, GF(9)),
     j=j("Disadvantages: Microstomia in large defects (greater than two-thirds of lip)" + J4, JF("44.15")), tags=[NL]),
dict(t="In a Karapandzic flap, the width of the circumoral incision equals the {{c1::height of the defect}} at all points.",
     j=j(JF("44.15")), g=j("The skin incisions are planned with the height of the flap equivalent to the height of the lip defect." + G, GF(9)), m=MF(5), tags=[NL]),
dict(t="In a Karapandzic flap the mucosal incision is {{c1::shorter::shorter/longer}} than the skin incision because mucosa is more pliable.",
     g=j("The mucosa is incised only as needed to allow for adequate mobility. The mucosal cut is typically shorter than the skin incision given the more pliable nature of the mucosal tissue, which allows for greater advancement." + G, GF(9)), m=MF(5), j=JF("44.15"), tags=[NL]),
dict(t="A 75% central upper lip defect is reconstructed with bilateral Karapandzic flaps and a central {{c1::Abbe}} flap for the philtrum.",
     a="The best choice for reconstruction is closure with bilateral Karapandzic flaps and a central Abbe flap for philtral reconstruction." + I + "<br>Although bilateral Karapandzic flaps alone may be useful for defects up to 80% of the width of the upper lip, they are not an ideal choice in the patient described because the philtrum would be lost, thereby resulting in a significant cosmetic deformity." + I,
     g=GF(9), j=j(JF("44.11"), JF("44.14")), m=MF(2), tags=[NL, BR]),
# ================= NEAR-TOTAL AND TOTAL
dict(t="The Bernard cheiloplasty advances cheek skin horizontally with removal of {{c1::Burow triangles}} laterally.",
     g=j("The original Bernard cheiloplasty described in 1853 featured horizontal advancement of cheek skin with removal of Burow triangles laterally." + G, GF(10)),
     m=j("Bilateral opposing cheek advancement: Many eponyms exist, but all are based on horizontal advancement of cheek skin with removal of Bürow triangles." + M, MF(6)), j=JF("44.16"), tags=[NL]),
dict(t="The Webster modification of the Bernard-Burow cheiloplasty places the triangular skin excisions along the {{c1::nasolabial folds}}.",
     g=j("The Webster modification added triangular skin excisions along the nasolabial folds." + G, GF(10)),
     m=j("Webster modification of Bernard–Burow for lower lip: Places triangular skin excisions adjacent and parallel to the bilateral nasolabial folds, resulting in scars that are within natural skin creases and avoids violating the aesthetic region of the chin" + M, MF(6)),
     j=JF("44.16"), tags=[NL]),
dict(t="In the Webster modification, the Burow triangles excise only {{c1::skin and subcutaneous tissue}} to preserve muscle innervation.",
     j=j("Webster modification: Excise skin and subcutaneous tissue only in Burow’s triangles. Preserves muscular innervation" + J4, JF("44.16")),
     m="Excisions involve skin and subcutaneous excisions only to protect neurovascular structures and preserve as much oral competence as possible." + M, g=GF(10), tags=[NL]),
dict(t="The Bernard-Burow cheiloplasty leaves an {{c1::insensate, nonfunctional}} lip with significant facial scarring and vermilion color mismatch.",
     g=j("Unfortunately, this flap results in significant facial scarring, vermilion color mismatch, and a nonfunctional, insensate lip." + G, GF(10)),
     j=j("Disadvantages: Little or no muscle function. Oral sphincter incompetence. Insensate. Microstomia" + J4, JF("44.16")), m=MF(6), tags=[NL]),
dict(t="A full-thickness total lower lip defect with uninjured surrounding tissue is reconstructed with bilateral {{c1::lip-cheek advancement}} flaps.",
     a="In lower lip defects with a defect size greater than two thirds of the lip, bilateral lip-cheek advancement flaps are required for reconstruction." + I,
     g=GF(10), m=MF(6), j=JF("44.8"), tags=[NL, BR]),
dict(t="Nasolabial flaps for large lip defects are based on perforators of the {{c1::angular}} artery.", x="need a skin graft for lining<br>contracture, poor oral competence",
     g=j("Long strip of skin along the nasolabial fold based on perforators of the angular artery can be rotated along the commissure for external resurfacing. Skin grafts are often required to line the inner surface." + G, GF(1)),
     m="Blood supply thought to be from perforators off angular artery off of facial artery" + M, j=JF("44.8"), tags=[NL]),
dict(t="A radial forearm flap for total lip reconstruction is designed about {{c1::half}} the defect width to create resting tension and minimize ptosis.",
     g=j("The width of the flap is designed to be about half of the defect width to create resting tension and minimize ptosis." + G), j=JF("44.17"), tags=[NL]),
dict(t="In total lip reconstruction, the palmaris longus sling is anchored to the {{c1::modiolus}} if intact, or to the {{c2::zygoma}}.",
     g="The palmaris longus tendon is harvested simultaneously and used as a sling under the radial forearm flap to provide some structural support for oral competence. The tendon is anchored to the modiolus if it is intact or to the zygoma using suture anchors." + G,
     j=j("Palmaris longus forms a sling to maintain lower lip height" + J4, JF("44.17")), tags=[NL]),
dict(t="Total lower lip loss in a previously irradiated patient is best reconstructed with a {{c1::radial forearm flap with palmaris longus}}.",
     g="The radial forearm flap with palmaris longus tendon is the correct answer choice as it provides enough tissue for total lower lip reconstruction. The palmaris longus tendon can help with restoring some oral competence." + G,
     j=j("Total lip reconstruction is most commonly performed with a radial forearm and palmaris longus composite free flap." + J4, JF("44.17")),
     m="Free tissue transfer (e.g., radial forearm with palmaris longus tendon for static support for oral competence)" + M, tags=[NL]),
dict(t="After total lower lip loss, a dynamic and competent lip needs an innervated {{c1::gracilis}} flap coapted to the {{c2::marginal mandibular}} nerve.",
     g="Innervating the gracilis muscle by coapting the motor branch of the gracilis muscle to the marginal mandibular branch of the facial nerve has demonstrated successful voluntary lower lip movement." + G,
     a="The functional gracilis flap is most likely to achieve this patient’s goals." + I + "<br>Only way to restore dynamic oral competence following complete lower lip loss is innervated gracilis" + H,
     j=JF("44.17"), tags=[NL, BR]),
dict(t="Patients with significant microstomia after lip reconstruction are referred to a {{c1::prosthodontist}} for an oral stretching appliance.",
     g=j("Patients with significant microstomia should be referred to a prosthodontist for fabrication of an oral appliance that helps to passively stretch the reconstructed lips." + G, GF(9)),
     m="Because it is often used for large lip defects, the Karapandzic flap may lead to blunting of the commissures and microstomia, which may require the use of lip-stretching appliances." + M, j=JF("44.15"), tags=[NL]),
# ================= CHEEK ANATOMY
dict(t="The cheek is divided into four subunits: the {{c1::zygomatic, medial, lateral, and buccal}} subunits.",
     x="[MICHIGAN: three subunits: suborbital, preauricular, buccomandibular]",
     g="As the largest aesthetic region of the face, it can be divided into four major subunits: the zygomatic, medial, lateral, and buccal subunits." + G,
     j=j("Can be divided into four units: Lateral/preauricular, zygomatic, medial/infraorbital, and buccomandibular" + J2, JF("42.1")), xt=XJ2,
     m="Several descriptions of subunits exist, but the most straightforward one divides the cheek into three subunits: Suborbital, Preauricular, Buccomandibular" + M, tags=[NC]),
dict(t="The {{c1::medial and buccal}} cheek subunits have thicker, more mobile skin than the lateral and zygomatic subunits.",
     g="The medial and buccal units feature thicker and more mobile skin compared with the skin of the lateral and zygomatic unit, which is relatively adherent to the underlying fascia and has limited laxity." + G,
     j=JF("42.1"), xt=XJ2, tags=[NC]),
dict(t="The SMAS is continuous superiorly with the {{c1::temporoparietal fascia}} and inferiorly with the {{c2::platysma}}.",
     m="The muscles of facial expression are connected by a contiguous fibrous sheet known as the superficial musculoaponeurotic system (SMAS) which lies just deep to the subcutaneous layer. Superiorly it is continuous with the temporoparietal fascia (also known as superficial temporal fascia) and inferiorly it is continuous with the platysma." + M,
     j=j("Subcutaneous musculoaponeurotic system (SMAS): Underlies the subcutaneous tissue and skin of the cheek to invest the facial muscles and is continuous with the temporoparietal fascia, galea, and platysma" + J2), n=NET, xt=XJ2, tags=[NC]),
dict(t="In the cheek, motor nerves run {{c1::deep::deep/superficial}} to the SMAS and sensory nerves run superficial to it.",
     j="Motor nerves run deep to the SMAS. Sensory nerves run superficial to the SMAS" + J2, n=NET, xt=XJ2, tags=[NC]),
dict(t="Distally in the cheek, facial nerve branches lie just deep to the {{c1::parotidomasseteric}} fascia.",
     g="The superficial facial muscles are innervated by the branches of the facial nerve, which is located deep to the superficial lobe of the parotid gland. More distally, the branches are found just deep to the parotidomasseteric fascia." + G,
     m="Motor function to the muscles of facial expression is imparted by the facial nerve (VII), which travels underneath the superficial lobe of the parotid gland. More anteriorly, the distal branches are found just deep to the parotid masseteric fascia." + M, n=NET, tags=[NC]),
dict(t="The zygomatic retaining ligaments, the {{c1::McGregor patch}}, anchor the skin overlying the zygoma.",
     g="The zygomatic ligaments (McGregor patch) anchor the skin overlying the zygoma posterior to the origin of the zygomaticus minor muscle." + G,
     m="The zygomatic ligament is found on the zygoma, just posterior and inferior to the malar eminence." + M, j=JF("42.1"), xt=XJ2, tags=[NC]),
dict(t="The mandibular retaining ligament creates the {{c1::labiomandibular}} crease.",
     g="Inferiorly, the mandibular retaining ligament creates attachments where the cheek joins the lower lip and results in the formation of a labiomandibular crease." + G,
     m="The mandibular ligament is found along the jaw line just posterior to the chin." + M, j=JF("42.1"), xt=XJ2, tags=[NC]),
dict(t="The cheek retaining ligaments resist advancement of cheek skin and may need {{c1::release}} to close cheek defects.",
     m="These ligaments resist advancement of cheek skin and may require release to allow for closure of cheek defects." + M, j=JF("42.1"), xt=XJ2, g=GF(12), tags=[NC]),
# ================= CHEEK OPTIONS
dict(t="Cheek defects heal by secondary intention better in {{c1::concave}} areas such as the temple and preauricular region.",
     g="In general, concave areas heal better than convex areas owing to shadows produced by adjacent tissue contours and the surrounding skin laxity." + G,
     m="Secondary healing leads to superior results in flat or concave areas (e.g., temple, preauricular) as opposed to convex areas (e.g., malar eminence)." + M,
     j=j("Secondary intention: Reserved for small, superficial defects on concave surface such as preauricular sulcus or perialar area" + J2, JF("42.1")), xt=XJ2, tags=[NC]),
dict(t="Cheek defects under {{c1::1 cm}} can be reliably closed primarily.",
     m="Primary closure: Small defects &lt;1 cm in size can be reliably closed primarily, especially with skin undermining." + M, j=JF("42.1"), xt=XJ2, tags=[NC]),
dict(t="Undermining up to {{c1::4 cm}} beyond a cheek defect reduces closure tension, and further undermining adds little.",
     m="In general, undermining up to 4 cm beyond the defect borders increases recruitment of surrounding tissue; further undermining does not contribute significantly to decreased wound closure tension." + M,
     j=j("Undermining up to 4 cm beyond defect can decrease tension on closure" + J2, JF("42.1")), xt=XJ2, tags=[NC]),
dict(t="Full-thickness grafts are preferred for the cheek because of less {{c1::secondary contraction}}, less contour deformity, and better color match.",
     g="Full-thickness skin grafts are preferred over split-thickness skin grafts because of less secondary contraction, less contour deformity, and better color match. Grafts are typically harvested from the supraclavicular or preauricular/postauricular region." + G,
     m="Full-thickness skin grafts will result in less secondary contraction and should be used whenever possible." + M,
     j=j("Full-thickness skin grafts provide better long-term results. Best donor sites are preauricular, postauricular, supraclavicular" + J2, JF("42.1")), xt=XJ2, tags=[NC]),
dict(t="Skin grafts on cheek defects deeper than {{c1::5 mm}} often show contour deformity.",
     j=j("Skin grafts used for defects with depth &gt;5 mm often exhibit contour deformity" + J2, JF("42.1")), xt=XJ2, tags=[NC]),
dict(t="Skin grafts on the cheek are most useful for patients at high risk of {{c1::local recurrence}} or with significant comorbidities.",
     g="They are most useful for patients who are at high risk for local recurrence or in patients with significant comorbidities that preclude them from a more complex reconstruction." + G,
     m="Skin grafts are considered in unhealthy patients who cannot tolerate more complex reconstructive surgical options and patients who require surveillance for recurrence of aggressive tumors" + M,
     j=j("Useful for patients with high risk of recurrence (who require surveillance before further reconstruction) or patients with significant medical comorbidities" + J2, JF("42.1")), xt=XJ2, tags=[NC]),
dict(t="The cheek V-Y advancement flap survives on {{c1::perforators}} in its subcutaneous pedicle, so its margins are undermined minimally.",
     g=j("The blood supply to the flap is through the perforators that enter deep to the subcutaneous tissue, and therefore the flap margins are undermined minimally. The final suture line is in a Y-shaped configuration." + G, GF(3)),
     m="Appropriate for defects of the medial cheek, alar base, and along the nasolabial fold, this flap survives on perforators within the subcutaneous pedicle." + M,
     j=j("V-Y flap is usually limited to smaller defects. Flap is dependent on subcutaneous perforators." + J2, JF("42.1")), xt=XJ2, tags=[NC]),
dict(t="Local cheek flaps are ideally {{c1::inferiorly}} based to minimize postoperative edema and trapdoor deformity.",
     j=j("Design is ideally inferiorly based to minimize postoperative edema (trap-door effect)" + J2, JF("42.5")), xt=XJ2, g=GF(12), tags=[NC]),
dict(t="Dog-ears in the cheek {{c1::do not settle}} and should be excised at the index operation.",
     j=j("Dog-ear deformities do not settle in cheek region and should be excised" + J2, JF("42.6")), xt=XJ2, g=GF(12), tags=[NC]),
dict(t="Vertical cheek incisions anterior to the {{c1::Z line}}, a line dropped from the lateral canthus, are very visible.",
     j=j("Avoid vertical incisions anterior to the Z line (line dropped down from lateral canthus), as these scars tend to be very visible" + J2, JF("42.1")), xt=XJ2, tags=[NC]),
dict(t="{{c1::Pincushioning}} is a problem with bilobed flaps of the cheek and sometimes requires secondary revision.",
     g=j("Pincushioning is a problem with bilobed flaps and sometimes require secondary revisions." + G, GF(11)),
     j=j("Bilobed flaps: Zitelli modification is recommended (45-degree pivotal arc between each lobe)" + J2, JF("42.4")),
     m="Pivotal arc of 90 to 110 degree is commonly used." + M, xt=XJ2, tags=[NC]),
dict(t="A rhomboid flap is designed so that its direction of maximum closure tension lies along the line of greatest {{c1::skin laxity}}.",
     g=j("In general, the flap is designed with the direction of maximum tension for closure in line with greatest skin laxity to avoid distortion of surrounding structures and to minimize pincushioning." + G, GF(11)),
     j=j("Ideally, rhomboid flaps are designed to take tissue from areas with laxity or excess and that allow the incisions to lie in the relaxed skin tension lines." + J2, JF("42.3"), JF("42.2")), xt=XJ2, tags=[NC]),
dict(t="Large medial cheek defects over {{c1::4 cm}} are reconstructed with a cervicofacial flap.",
     m=j("Large (&gt;4 cm) medial cheek defects that are inappropriate for other local tissue rearrangement options can be repaired with a cervicofacial flap." + M, MF(7)),
     j=j("Local flaps (larger defects, &gt;4 cm): Cervicofacial flap" + J2, JF("42.5"), JF("42.6")), xt=XJ2,
     g=j("The cervicofacial flap would provide the most stable closure while providing the best color and texture match." + G, GF(12)),
     a="Cervicofacial flaps can be used for moderate to large defects of the cheek with tension free repair (as shown in the photographs), which is vitally important to avoid eyelid-related complications, such as ectropion." + I, tags=[NC, BR]),
dict(t="To prevent ectropion, a cervicofacial flap is anchored to the periosteum of the {{c1::zygoma}} with permanent sutures.",
     x="[GRABB: periosteum of the zygoma; MICHIGAN: deep temporal fascia above the lateral canthus; JANIS: periosteum of the zygomatic arch and lateral orbital wall]",
     g=j(S_CF_ANCHOR, GF(12)), m=j("The flap should be anchored to the deep temporal fascia above the lateral canthus to reduce tension on the repair and to prevent ectropion." + M, MF(7)),
     j=j("To prevent ectropion, the lateral zygomaticotemporal incision should be above the level of the lateral canthus and the flap should be anchored to the periosteum of the zygomatic arch and lateral orbital wall." + J2, JF("42.5")), xt=XJ2,
     a=I_CF67, tags=[NC, BR]),
dict(t="The lateral incision of a cervicofacial flap is placed {{c1::above::above/below}} the level of the lateral canthus to support the lower lid.",
     g=j("If a subciliary incision is used, the incision is extended beyond the lateral canthus in a curvilinear fashion and the extension is designed slightly higher than the lateral palpebral fissure to provide additional support to the lower eyelid when the flap is transferred." + G, GF(12)),
     m=j("The incision is then taken beyond the lateral canthus and curves superiorly before extending inferiorly into the preauricular crease." + M, MF(7)),
     j=j("To prevent ectropion, the lateral zygomaticotemporal incision should be above the level of the lateral canthus and the flap should be anchored to the periosteum of the zygomatic arch and lateral orbital wall." + J2, JF("42.5")), xt=XJ2, tags=[NC]),
dict(t="A subciliary incision for a cheek rotation flap is less conspicuous than an infraorbital one but has more risk of {{c1::lower eyelid retraction}}.",
     g=j("A subciliary incision, compared with an infraorbital incision, results in a less conspicuous scar but carries greater risk for lower eyelid retraction." + G, GF(12)), m=MF(7), tags=[NC]),
dict(t="Before an upper cheek rotation flap, a {{c1::snap-back}} test evaluates lower eyelid tone.",
     g=j("Similar to evaluating patients for blepharoplasty, a snap-back test should be performed to evaluate lower eyelid tone prior to surgery." + G, GF(12)), m=MF(7), tags=[NC]),
dict(t="Lower eyelid deformity after large cheek flap reconstruction is prevented with {{c1::lateral canthopexy}}.",
     g=j("There should be low threshold to perform lateral canthopexy to prevent lower lid retraction in high-risk patients." + G, GF(12)),
     a="Deformity of lower eyelid following large flap reconstruction of cheek can be avoided with canthopexy" + H, m=MF(7), tags=[NC, BR]),
dict(t="An anteriorly based cervicofacial flap is supplied by the {{c1::facial and submental}} arteries.", x="posteriorly based: superficial temporal and preauricular vessels",
     j=j("Anteriorly/inferomedially based flap is supplied by facial and submental arteries. Posteriorly/inferolaterally based flap is supplied by STA and preauricular vessels" + J2, JF("42.6"), JF("42.5")), xt=XJ2, g=GF(12), tags=[NC]),
dict(t="When a cervicofacial flap extends onto the neck, subplatysmal dissection begins {{c1::3 to 4 cm}} below the mandibular border.",
     j=j("If an incision extends onto neck, deep plane or subplatysmal dissection starting approximately 3–4 cm below the mandibular border, where the platysma can safely be transected, is recommended" + J2, JF("42.6")), xt=XJ2, g=GF(12), tags=[NC]),
dict(t="A composite cheek rotation flap elevates the SMAS {{c1::superficial::superficial/deep}} to the zygomaticus major to protect the buccal branches.",
     x="indications: smokers, poor skin quality, tenuous blood supply",
     g=j("This flap is especially useful for smokers and patients with poor skin quality. Careful dissection is critical to avoid injury to the branches of the facial nerve. In particular, the SMAS is elevated superficial to the zygomaticus major muscle to avoid injury to the buccal branches." + G, GF(12)),
     j=JF("42.6"), xt=XJ2, n=NET, tags=[NC]),
dict(t="Anteriorly based cervicopectoral flaps are supplied by {{c1::internal mammary}} artery perforators.", x="raised deep to the platysma, including deltoid and pectoral fascia",
     g=j("Flaps can be based anteriorly on internal mammary perforators or posteriorly on superficial temporal, occipital, transverse cervical, or thoracoacromial vessels. Anteriorly based flaps are used for reconstruction of the posterior and inferior cheek." + G, GF(12)),
     j=j("Cervicopectoral flap: Supplied by IMA perforators" + J2, JF("42.6")), xt=XJ2, tags=[NC]),
dict(t="Cervicopectoral flaps are best for cheek defects below a line from the {{c1::tragus to the oral commissure}}.", x="defects well above this line risk skin necrosis",
     j=j("Best for lower lateral defects which lie inferior to a line drawn from the tragus to lateral oral commissure; flaps for defects located significantly above this line may experience skin necrosis" + J2, JF("42.6")), xt=XJ2, g=GF(12), tags=[NC]),
dict(t="Through-and-through cheek defects need lining and skin, from a folded flap or a {{c1::chimeric}} flap with two skin islands.",
     g="Through-and-through cheek defects require resurfacing of the intraoral lining as the external skin, which may require the flap to be folded or a chimeric flap design with two separate skin islands." + G,
     j=j("Two skin paddle free flaps, using one for lining and one for the external surface (Fig. 42.7)" + J2, JF("42.7")), xt=XJ2, tags=[NC]),
]
NEW = [c for c in NEW if not c.get("t_skip")]

# ---------- existing notes: additive sources, figures and tables (no Text change)
UPD = {
 "ow&*L/O!lo": dict(add=dict(g=j("They are arranged circularly around the mouth and have no bony attachments but rather originate at the modiolus, which is a complex network of perioral muscles that move the corners of the mouth." + G, GF(2)),
                             j=j("Modiolus: Attachment site lateral to the commissure for multiple muscles" + J4, JF("44.3"), T441), n=NET), tags_add=[NL]),
 "Tsg9nTqgpb": dict(add=dict(g="Correct alignment of the white roll is critical in lip reconstruction as step-offs of even 1 mm at the vermilion border are noticeable at conversational distance." + G + "<br>" + GF(1),
                             j="A vermilion mismatch of &gt;1 mm during repair can be noticed readily at a conversational distance." + J4 + "<br>" + JF("44.1"),
                             m="The “white roll” is the junction of the vermillion and the lip skin; its continuity is critical during reconstruction because even a 1 mm step off is noticeable at conversational distance" + M + "<br>" + MF(1)), tags_add=[GT, NL]),
 "HW1H/G0IXz": dict(add=dict(m="Before infiltrating local anesthetic, use a fine-tipped pen and mark the superior and inferior edges of the white roll." + M + "<br>" + MF(1),
                             g="Prior to reconstruction, the anatomic borders of the uninvolved vermilion should be marked to facilitate precise repair." + G + "<br>" + GF(1)), tags_add=[GT, NL]),
 "dVV0zjYHPJ": dict(add=dict(g="Basal cell carcinoma is the most common malignancy in the upper lip, and squamous cell carcinoma is the most common in the lower lip." + G,
                             j="Overall, squamous cell carcinoma most common. Basal cell carcinoma most common on the upper lip" + J4 + "<br>" + JF("44.1")), tags_add=[GT, NL]),
 "bZ22qcJV3z": dict(add=dict(g="The philtral column is formed by decussations of the orbicularis oris muscle that cross the midline and insert directly into the overlying dermis." + G + "<br>" + GF(1),
                             m="Originate from the modiolus and decussate at the midline in the lower lip; in the upper lip the muscles cross the midline and insert into the opposite philtral column." + M + "<br>" + MF(1),
                             j="Philtral columns: Ridges formed by decussation of orbicularis oris" + J4 + "<br>" + JF("44.1")), tags_add=[GT, NL]),
 "Q8y*].Y(w!": dict(add=dict(g="There are two major components of the orbicularis oris muscle. The pars marginalis is limited to the area deep to the vermilion, and the pars peripheralis overlaps the pars marginalis at the vermilion and extends peripherally to the cutaneous portion of the lip." + G + "<br>" + GF(2),
                             j=JF("44.3"), n=NET), tags_add=[GT, NL]),
 "G4bMFtMgPP": dict(add=dict(g="Locations for local anesthetic injection include at the infraorbital foramen located 1 cm below the infraorbital rim in line with the pupil or at the mental foramen located at the depth of the gingivobuccal sulcus in line with the second premolar." + G,
                             m="The infraorbital nerve is the terminal branch of the maxillary division of the trigeminal nerve (V2) and exits the maxilla at the infraorbital foramen in line with the pupil and 1 cm inferior to the infraorbital rim" + M), tags_add=[GT]),
 "60chiaqWZ5": dict(add=dict(g="Locations for local anesthetic injection include at the infraorbital foramen located 1 cm below the infraorbital rim in line with the pupil or at the mental foramen located at the depth of the gingivobuccal sulcus in line with the second premolar." + G,
                             m="The mental nerve is the terminal branch of the mandibular division of the trigeminal nerve (V3) and exits the mandible at the mental foramen at the level of the second premolar." + M), tags_add=[GT]),
 "WJazmsiarZ": dict(add=dict(g="The submental flap based on the submental branch of the facial artery can be transferred as an island to reconstruct upper or lower lip defects. The submental artery arises deep to the submandibular gland and may be deep or superficial to the digastric muscle." + G,
                             j=JF("44.3")), tags_add=[GT, NL]),
 "0qM7NqeFq+": dict(add=dict(g="The excision is performed using a rhombus with 60° and 120° angles, and the donor flap bisects one of the 120° angles." + G + "<br>" + GF(11),
                             j="Defect is converted to rhomboid shape with 60- and 120-degree angles. Flap is designed to pivot across either 60-degree angle" + J2 + "<br>" + JF("42.2") + "<br>" + JF("42.3"),
                             m="The classic rhomboid flap requires conversion of the defect to a rhombus with 60 and 120 degree angles. The donor flap is drawn from one of the 120 degree angles." + M), tags_add=[GT, J42T, NC]),
 "2I/phQK7mb": dict(add=dict(j=JF("42.3") + "<br>" + JF("42.2"), g=GF(11)), tags_add=[GT, J42T, NC]),
 "EQjztzQ5CH": dict(add=dict(g="Flaps are typically designed at 45° angles with the scars placed along minimal tension lines and elevated in the subcutaneous plane." + G,
                             j="Zitelli modification is recommended (45-degree pivotal arc between each lobe)" + J2 + "<br>" + JF("42.4"),
                             m="A pivotal arc of 90 to 110 degree is commonly used." + M), tags_add=[GT, J42T, NC]),
 "CyOUPBAIDh": dict(add=dict(g="Bilobed flaps are an extension of the banner flap and are used when the defect created by the primary flap is too large to close primarily." + G,
                             j="Extension of banner flap but distributes wound tension between two lobes" + J2 + "<br>" + JF("42.4")), tags_add=[GT, J42T, NC]),
 "xjnRmsE1mn": dict(add=dict(m="After excision of aggressive tumors (e.g., melanoma), a simpler reconstruction such as healing by secondary intention, primary closure, or skin grafting may be preferred initially in order to allow for tumor surveillance." + M + "<br>" + MF(7),
                             g=GF(12)), tags_add=[GT, NC]),
}

DUP_OK = ["The most common complication of the Karapandzic flap is microstomia.", "The lip elevators are innervated by the zygomatic and buccal branches of the facial nerve."]
FIGSCOPE = ["grabb 40", "janis 42", "janis 44", "michigan 21", "netter 31"]
TBLSCOPE = ["grabb 40", "janis 42", "janis 44", "michigan 21"]
FIGSKIP = {}
FIGUSED = {}
TBLSKIP = {}
TBLUSED = {}
NOTES = [
 "Pass 1 of a multi-pass run (Grabb, Janis 42 and 44, Michigan 21, Netter 31). Operative Techniques P3-15 to P3-19 and P3-25 to P3-28 and Neligan V3-10 and V3-11 follow in later passes.",
 "Chapter 40 had one note (hand-written modiolus card); the chapter was essentially uncarded, so this pass writes a full essential card set.",
 "Janis Figure 42.1 (subunits of the cheek) is not in the figure index (caption extraction broke); it was cropped and placed all the same as Janis_ch042_fig42.1.png.",
 "Janis Figure 44.8 spans two pages (upper and lower lip algorithms); the two halves are joined side by side in Janis_ch044_fig44.8.png.",
 "Discrepancies recorded, not resolved: wedge closure limit (Grabb lower lip one-third, upper one-fourth; Michigan upper 25%, lower 40%); labial artery plane (Grabb submucosal intraoral side; Michigan between orbicularis and mucosa; Janis deep to orbicularis at the red line); cervicofacial anchoring (Grabb zygoma periosteum; Michigan deep temporal fascia; Janis zygomatic arch and lateral orbital wall periosteum); tongue flap surface (Grabb lateral or ventral; Michigan dorsal for upper lip); Karapandzic limits (Grabb two-thirds bilateral, 75% in its key points; Michigan 80% of lower lip); lip switch division (Grabb 10 to 14 days; Janis 14 days); cheek subunits (Grabb and Janis four, Michigan three); lower lip commissure defect (Grabb Estlander; Janis algorithm Karapandzic first, Estlander second).",
 "Janis Figure 44.17 labels the medial cutaneous nerve of the forearm, while Janis text names the lateral antebrachial cutaneous nerve for a sensate radial forearm lip flap; no card was written on the nerve.",
 "Janis states the Abbe flap is insensate; Michigan states motor and sensory function improves over the first year despite denervation. Not carded.",
 "Existing notes from other chapters that carry a lip or cheek fact were updated additively (sources, figures) and given the Grabb 040 tag rather than duplicated: Tsg9nTqgpb, HW1H/G0IXz (ch 35), dVV0zjYHPJ (ch 17), bZ22qcJV3z, Q8y*].Y(w! (ch 22), G4bMFtMgPP, 60chiaqWZ5 (ch 11), WJazmsiarZ, 0qM7NqeFq+, 2I/phQK7mb, EQjztzQ5CH, CyOUPBAIDh (ch 4 and 7), xjnRmsE1mn (ch 17).",
 "In-service items in the Facial and lip recon deck on facial palsy and reanimation belong to the facial paralysis chapter and were left for it.",
]

# =====================================================================================================================
# PASS 2 (2026-10-31): Operative Techniques P3-15 to P3-19, P3-25 to P3-28 (P3-26 shared with ch 10; its figures were placed or omitted there)
SOURCES += ["Operative Techniques P3-15, P3-16, P3-17, P3-18, P3-19, P3-25, P3-27, P3-28 (figure captions, Pearls and Pitfalls)"]
import tagnames as _TN
def OTT(n): return _TN.rename(f"!!PSU::Resources::Operative.Technique::Volume.I::Part.03::({n:03d})_X")   # concise name from tagnames.SHORT
OTC = {"P3-15": 15, "P3-16": 16, "P3-17": 17, "P3-18": 18, "P3-19": 19, "P3-25": 25, "P3-27": 27, "P3-28": 28}
def OTK(c): return [OTT(OTC[c])]
def OT(c): return f" [Operative Techniques Ch. {c}]"
OCAP = {
 ("P3-15", "1"): "Fig 1. Cross-sectional anatomy of lower lip.",
 ("P3-15", "T1"): "Tech Fig 1. A. Operative markings. B. Advancement of Burow flap. C. Estlander flap elevation and transposition. D. Final flap inset. E. Division and inset of flap with commissure-plasty.",
 ("P3-16", "1"): "Fig 1. Facial nerve anatomy and distribution of perioral facial nerve branches to be preserved in Karapandzic flap.",
 ("P3-16", "2"): "Fig 2. Preoperative appearance and markings for unilateral Karapandzic flap.",
 ("P3-16", "T1"): "Tech Fig 1. A. Markings for bilateral Karapandzic flap. B. Bilateral flap incisions are made. C. Neurovascular bundles are preserved. D. Flaps are elevated on neurovascular pedicles, maintaining mucosa where possible. E. Flap transposition. F. Removal of the Burrow triangles offsets the discrepancy between the cheek and flap lengths.",
 ("P3-17", "1"): "Fig 1. Cross section of the lip showing inferior labial artery.",
 ("P3-17", "T1"): "Tech Fig 1. Markings for Abbe flap donor site.",
 ("P3-17", "T2"): "Tech Fig 2. A. The white rolls are marked with methylene blue at both the donor and recipient sites to facilitate approximation. B. The scar should be driven laterally at the mental crease.",
 ("P3-17", "T3"): "Tech Fig 3. The posterior vermilion and mucosa are kept intact around the inferior labial artery for rotation.",
 ("P3-17", "T4"): "Tech Fig 4. A. Rotation of the Abbe flap into the recipient site. The donor site has been temporarily closed. B. Final closure of both sites, showing the pedicle.",
 ("P3-18", "1"): "Fig 1. A. Musculature of the face. B. Motor and sensory innervation of the face. C. Blood supply and lymphatic drainage of the face. The nasolabial flap is a random pattern flap and does not need a perforating blood vessel to be found for viability of the flap.",
 ("P3-18", "T1"): "Tech Fig 1. A. The width of the flap (y) should not exceed 2.5 to 3.5 cm, depending on the age of the patient. B. If the height of the defect (y) exceeds 2.5 to 3.5 cm, or if the length of the defect (x) exceeds 7 cm, bilateral nasolabial flaps should be used to cover the defect adequately.",
 ("P3-19", "1"): "Fig 1. A. External anatomy of the lip. B. Musculature of the lip.",
 ("P3-19", "T1"): "Tech Fig 1. Skin graft closure of the donor site. Note the slightly more proximal location of the skin paddle to allow for increased length of palmaris distally.",
 ("P3-19", "T2"): "Tech Fig 2. A. Markings for resection and transverse neck incision for recipient vessel exposure. B. Schematic diagram demonstrating flap orientation for total lower lip reconstruction. C. Flap harvested demonstrating axis of fold along the palmaris longus tendon (yellow arrow). D. Appearance of the flap after mucosal inset and palmaris tensioning. E. Final inset and tensioning of flap.",
 ("P3-25", "1"): "Fig 1. Lateral-based and medial-based cheek flaps.",
 ("P3-25", "2"): "Fig 2. Arterial blood supply of the cheek.",
 ("P3-25", "3"): "Fig 3. The three reconstructive zones of the cheek. Red border between zones 1 and 2 marks a vertical line dropped from the midpupil. Zone 1, lateral cheek; zone 2, central cheek; zone 3, inferomedial cheek. Laterally (posteriorly) based cheek flaps work best for zone 3 defects. Medially (anteriorly) based flaps are best for zone 1 and 2 defects.",
 ("P3-25", "T1"): "Tech Fig 1. A. The defect is outlined, and the flap is marked. Note the incision along the nasolabial fold with, in this case, a posterior back cut. B. Flap elevation in the subcutaneous plane. Note that a deep plane can be used if there are concerns for flap ischemia.",
 ("P3-25", "T2"): "Tech Fig 2. A. Melanoma in situ with 0.2-mm deep lesion in center. The flap is elevated in the sub-SMAS plane with oblique spreading of scissors to avoid nerve injury.",
 ("P3-25", "T3"): "Tech Fig 3. Dog-ear excision in the inferomedial portion of the flap. Note angulation of the dog-ear to avoid narrowing of the flap base (arrow).",
 ("P3-27", "T1"): "Tech Fig 1. A. Evaluate the specimen and design the flap based on the postablative oral mucosa and/or skin defect measurements. B. Design skin paddle centered over the radial artery and cephalic vein.",
 ("P3-27", "T4"): "Tech Fig 4. A. Transfer flap to the defect and inset flap with an absorbable suture such as 2-0 Vicryl interrupted sutures for the intraoral lining. De-epithelialize folded portion of flap with a no. 10 blade.",
 ("P3-28", "1"): "Fig 1. Aesthetic subunits of the cheek: (1) suborbital; (2) preauricular; (3) buccomandibular.",
 ("P3-28", "T1"): "Tech Fig 1. A. Cheek defect after resection with negative margins. B. Full-thickness skin graft marked in the infraclavicular area. C. Full-thickness graft has been sutured in place and Frost sutures placed to support the lower eyelid. D. Bolster dressing sutured in place.",
 ("P3-28", "3"): "Fig 3. A. Split-thickness skin graft was used to treat a large cheek defect of an obese man with multiple medical comorbidities. B. 1 year postoperatively. C. Note shrinkage of graft with time and new biopsy site with dressing.",
 ("P3-28", "4"): "Fig 4. A,B. This cheek defect was allowed to fill in by granulation tissue over a 3-week period, and a full-thickness skin graft was harvested from the cervical area. C,D. Excellent contour and acceptable skin color match are seen postoperatively.",
 ("P3-28", "5"): "Fig 5. A,B. Large defect in the upper cheek and lower eyelid area. A full-thickness skin graft was harvested from the upper chest area and thinned minimally after allowing the area to granulate and fill in for 2.5 weeks. C,D. Excellent contour and lack of graft shrinkage are seen postoperatively.",
}
def OF(c, n): return _f(f"Operative Techniques {OCAP[(c, n)]}", f"OpTech_ch{c}_fig{n}.png")

# new cards from Operative Techniques (facts not in Grabb, Janis or Michigan)
NEW += [
dict(t="A unilateral nasolabial flap for the lower lip should not exceed {{c1::2.5 to 3.5 cm}} in width.", x="defect length over 7 cm: bilateral nasolabial flaps",
     a=j("The width of the flap (y) should not exceed 2.5 to 3.5 cm, depending on the age of the patient. If the height of the defect (y) exceeds 2.5 to 3.5 cm, or if the length of the defect (x) exceeds 7 cm, bilateral nasolabial flaps should be used to cover the defect adequately." + OT("P3-18"), OF("P3-18", "T1"), OF("P3-18", "1")),
     g=GF(1), tags=[NL] + OTK("P3-18")),
dict(t="Laterally based cervicofacial flaps survive better than medially based ones by preserving transverse branches of the {{c1::facial and superficial temporal}} arteries.",
     a=j("Laterally based cervicofacial skin flaps survive better than medially based flaps because the transverse branches of the facial and superficial temporal arteries are preserved." + OT("P3-25"), OF("P3-25", "2"), OF("P3-25", "1")),
     g=GF(12), tags=[NC] + OTK("P3-25")),
dict(t="Laterally based cheek flaps work best for zone {{c1::3}} defects, and medially based flaps for zone 1 and 2 defects.", x="zone 1: lateral cheek<br>zone 2: central cheek<br>zone 3: inferomedial cheek",
     a=j("Zone 1, lateral cheek; zone 2, central cheek; zone 3, inferomedial cheek. Laterally (posteriorly) based cheek flaps work best for zone 3 defects. Medially (anteriorly) based flaps are best for zone 1 and 2 defects." + OT("P3-25"), OF("P3-25", "3"), OF("P3-25", "1")), g=GF(12), tags=[NC] + OTK("P3-25")),
dict(t="Skin graft donor sites caudal to the {{c1::clavicles}} give a poor color match for facial defects.", x="face and neck donor sites match best",
     a=j("Skin graft donor sites from the face and neck will have the best color match. Donor sites caudal to the clavicles have poor match." + OT("P3-28"), OF("P3-28", "4"), OF("P3-28", "3")),
     g="Grafts are typically harvested from the supraclavicular or preauricular/postauricular region." + G, tags=[NC] + OTK("P3-28")),
dict(t="An Abbe flap that is ischemic on rotation is returned to its original position as a delay and rotated again in {{c1::10 to 14 days}}.",
     a=j("If flap shows signs of ischemia upon rotation, place flap back into original position and treat it as a delay. Attempt rotation again in 10–14 days." + OT("P3-17"), OF("P3-17", "T4")),
     g=GF(6), tags=[NL] + OTK("P3-17")),
]

# figure placement on pass-1 cards (matched by the start of the stem) and on updated notes
OPLACE = [
 ("The labial arteries typically run", [("P3-15", "1")]), ("The labial arteries arise", [("P3-17", "1")]),
 ("The Estlander flap has a more tenuous", [("P3-15", "1")]),
 ("The {{c1::Abbe}} flap reconstructs", [("P3-15", "T1"), ("P3-17", "T4")]), ("Commissure blunting after an Estlander", [("P3-15", "T1")]),
 ("The {{c1::Karapandzic}} flap is", [("P3-16", "T1"), ("P3-16", "1")]), ("A unilateral Karapandzic", [("P3-16", "2"), ("P3-16", "T1")]),
 ("The Gillies fan flap", [("P3-16", "1")]), ("In a Karapandzic flap, the width", [("P3-16", "T1")]), ("In a Karapandzic flap the mucosal", [("P3-16", "T1")]),
 ("The most common complication of the Karapandzic", [("P3-16", "T1")]),
 ("A cuff of labial mucosa", [("P3-17", "T3"), ("P3-17", "1")]), ("The maximum width of an Abbe", [("P3-17", "T1")]),
 ("A lip switch flap is designed", [("P3-17", "T1")]), ("The height of a lip switch", [("P3-17", "T2")]),
 ("The Abbe flap pedicle is divided", [("P3-17", "T4")]),
 ("Nasolabial flaps for large lip", [("P3-18", "1"), ("P3-18", "T1")]),
 ("The white roll is a", [("P3-19", "1")]), ("The most important muscle for oral", [("P3-19", "1")]),
 ("In total lip reconstruction, the palmaris", [("P3-19", "T2"), ("P3-19", "T1")]), ("A radial forearm flap for total lip", [("P3-19", "T2")]),
 ("Total lower lip loss in a previously", [("P3-19", "T2")]),
 ("Large medial cheek defects", [("P3-25", "1"), ("P3-25", "3")]), ("An anteriorly based cervicofacial", [("P3-25", "2")]),
 ("A composite cheek rotation flap", [("P3-25", "T1"), ("P3-25", "T2")]), ("Local cheek flaps are ideally", [("P3-25", "T1")]),
 ("Dog-ears in the cheek", [("P3-25", "T3")]),
 ("Through-and-through cheek defects", [("P3-27", "T4"), ("P3-27", "T1")]),
 ("The cheek is divided into four", [("P3-28", "1")]),
 ("Full-thickness grafts are preferred for the cheek", [("P3-28", "3"), ("P3-28", "5"), ("P3-28", "T1")]),
 ("Skin grafts on cheek defects deeper", [("P3-28", "5")]), ("Skin grafts on the cheek are most useful", [("P3-28", "T1"), ("P3-28", "3")]),
]
for pre, figs in OPLACE:
    hit = [c for c in NEW if c["t"].startswith(pre)]
    assert len(hit) == 1, (pre, len(hit))
    c = hit[0]
    for cc, n in figs:
        h = OF(cc, n)
        if h not in c.get("a", ""): c["a"] = (c["a"] + "<br>" if c.get("a") else "") + h
        c["tags"] = list(dict.fromkeys(c.get("tags", []) + OTK(cc)))
for g, figs in {"HW1H/G0IXz": [("P3-17", "T2")], "Tsg9nTqgpb": [("P3-17", "T2")]}.items():
    a = UPD[g].setdefault("add", {})
    for cc, n in figs:
        a["a"] = (a["a"] + "<br>" if a.get("a") else "") + OF(cc, n)
        UPD[g]["tags_add"] = list(dict.fromkeys(UPD[g].get("tags_add", []) + OTK(cc)))

FIGSCOPE += ["optech P3-15", "optech P3-16", "optech P3-17", "optech P3-18", "optech P3-19", "optech P3-25", "optech P3-26", "optech P3-27", "optech P3-28"]
TBLSCOPE += ["optech P3-15", "optech P3-16", "optech P3-17", "optech P3-18", "optech P3-19", "optech P3-25", "optech P3-26", "optech P3-27", "optech P3-28"]
FIGSKIP.update({
 "optech3:P3-15:2": "intraoperative photograph of a Mohs defect, no finding, sign or marking",
 "optech3:P3-15:T2": "single-patient case photographs of an Estlander flap after necrotizing infection; the technique is shown in Tech Fig 1",
 "optech3:P3-15:3": "postoperative result photographs after Estlander flap and commissureplasty",
 "optech3:P3-16:3": "postoperative result photographs after Karapandzic flap",
 "optech3:P3-17:2": "postoperative result photographs after Abbe flap, at rest and mouth open",
 "optech3:P3-25:4": "single-patient case photographs of a Schrudde cheek flap after melanoma excision, result series",
 "optech3:P3-25:5": "preoperative and postoperative case photographs of a cheek flap",
 "optech3:P3-27:1": "caption only: the PDF has no image for this figure (zones of the cheek and forearm vessels)",
 "optech3:P3-27:T2": "operative step of radial forearm harvest (skin and fascial incision), no board-relevant finding",
 "optech3:P3-27:T3": "operative step of subfascial radial forearm dissection, no board-relevant finding",
 "optech3:P3-28:2": "caption only: the PDF has no image for this figure (cheek vessels and nerves)",
})
NOTES += [
 "Pass 2: Operative Techniques figures placed or omitted; P3-26 (cheek tissue expansion) stays in ch 10's scope as well (Kim: cross-chapter sharing allowed) and its figures were already placed or omitted there. The Operative Techniques chapters have no numbered tables.",
 "Operative Techniques P3-27 Figure 1 and P3-28 Figure 2 have a caption but no image in the PDF; omitted with that reason.",
 "Operative Techniques Tech Fig 1 of P3-15 spans two pages (panels A and B on the page before C to E); the two parts are stacked in one file.",
 "Operative Techniques P3-15 Figure 1 and P3-17 Figure 1 are the same drawing in two chapters; each is placed on different cards so no card shows it twice.",
 "Discrepancy recorded, not resolved: Operative Techniques P3-18 calls the nasolabial flap a random pattern flap needing no named vessel; Grabb bases it on perforators of the angular artery and Michigan says its supply is thought to be angular artery perforators. The nasolabial card keeps Grabb's stem.",
 "Operative Techniques P3-17 says an Abbe flap is a poor option when lower lip resection exceeds about 30% because of microstomia, which conflicts with the Grabb, Janis and Michigan indications (up to two-thirds); not carded.",
]

# =====================================================================================================================
# PASS 3 (2026-10-31): Neligan 5e V3-11 Lip reconstruction (full scope) and the lip, cheek and local-flap figures of V3-10
SOURCES += ["Neligan 5e V3-11 Lip reconstruction (figure captions)", "Neligan 5e V3-10 Local flaps for facial coverage (figure captions, Table 10.1)"]
NCAP = {
 "10.1": "(A) Aesthetic subunits of the face – note that the borders of the various subunits are determined by naturally occurring peaks and valleys of the face.",
 "10.3": "Primary vs. secondary defect. The movement of the cutaneous flap used to repair the primary defect (recipient site) results in a secondary defect (donor site).",
 "10.4": "Primary vs. secondary movement. A combination of primary movement (flap advancement or pivoting) and secondary movement (recipient site advancement) occurs when a local flap is used for wound repair.",
 "10.5": "Reduction of effective length in pivotal flaps. As a transposition flap pivots, the flap bunches around its pedicle base resulting in a standing cone deformity.",
 "10.6": "Rotation flap. Rotation flaps are pivotal flaps with a curvilinear configuration. They are designed immediately adjacent to a triangular defect.",
 "10.7": "Transposition flap. Transposition flaps are pivotal flaps with a linear axis. The base of the flap is contiguous with the defect.",
 "10.8": "Interpolated flap. The pedicle base of an interpolated flap is not contiguous with the defect and the pedicle travels over or under intervening tissue.",
 "10.9": "Advancement flap. Advancement flaps have a linear configuration and move by sliding into the recipient site.",
 "10.10": "V–Y flap. (A) The V-shaped flap is not stretched or pulled toward the defect. (B) Advancement is achieved instead by recoil or being pushed forward.",
 "10.11": "Y–V flap. (A,B) The V shaped flap is advanced/pulled towards a linear incision made at the depth of the V.",
 "10.15": "Rhomboid flap. (A) Melanoma in situ right temple. (B,C) Lesion excised. Limberg flap designed for repair of 2 × 2 cm defect. (D,E) Dufourmentel flap designed and transferred to defect.",
 "10.17": "Cervicofacial rotation flap. (A) Defect. (B) Design of cervicofacial flap. Note the inferior border is with the nasolabial fold and the superior border’s posterior extension curves up towards the temple to distribute tension away from the recipient site closure. (C) Inset. (D) Postoperative result.",
 "10.18": "Submental flap. (A) Morpheaform basal cell carcinoma defect delineated. (B) Upper lip subunit after frozen section clearance of margins. (C) Weck spear demonstrating pedicle. (D) Flap islanded prior to passing under subcutaneous tunnel up to defect. (E) Inset flap/early postoperative appearance. (F) Late postoperative result.",
 "10.23": "Karapandzic flap. Rotation advancement flap reconstruction of partial defect of lower lip. (A) Full-thickness defect of the lower lip. Bilateral Karapandzic flaps incised. (B) Demonstration of vessels preserved with “Karapandzic” technique of dissection.",
 "10.24": "Webster–Bernard–Burow flap. (A) Cutaneous defect of right lower lip subunit abutting the vermilion. (B) Burow’s triangles marked out to remove standing cones to facilitate advancement of jowl skin anteriorly. (C) Inset. Note that incisions strategically placed in nasolabial fold and just below the mandibular border. (D) Late postoperative appearance.",
 "11.1": "The aesthetic landmarks of the lips.", "11.2": "The perioral musculature, including the orbicularis oris, lip elevators, and lip depressors.",
 "11.3": "A small Z-plasty can be utilized to break up a linear scar crossing the vermilion border.",
 "11.4": "(A) Squamous cell carcinoma of the lower lip. (B) Reconstruction was performed with wedge excision with vermilionectomy and mucosal advancement. (C) While the aesthetic result is acceptable, mucosal retraction is noted.",
 "11.5": "(A) A patient with hemifacial microsomia and deficiency of vermilion is shown. (B) A superiorly based FAMM flap is drawn, (C) raised, and (D) inset. (E,F) The postoperative result shows greatly improved symmetry with animation and at rest.",
 "11.6": "(A) Partial-thickness defect of the right upper cutaneous lip with (B) crescentic superior incision extending into alar groove. (C) Immediate and (D) clinic postoperative photographs show minimal distortion of the nasal ala and upper lip.",
 "11.7": "(A) A partial-thickness defect of the left upper lip is shown. (B) Reconstruction was performed with a cheek advancement flap with incision extending into the alar groove. A wedge excision of the lip was performed to allow for advancement. (C) The final result yields a step-off of the vermilion border, which required revision, with (D) maintenance of appropriate oral aperture.",
 "11.9": "(A) A schematic of Webster’s crescentic perialar excision on the right and flap on the left supplemented with an Abbe flap is shown along with (B) the final closure. (C) A case of an extensive upper lip defect status post micrographic excision of basal cell carcinoma is shown. Reconstruction was performed with (D) bilateral upper lip advancement flaps with perialar wedge excisions and central Abbe flap for philtrum reconstruction.",
 "11.10": "(A) A patient status post micrographic excision of adnexal carcinoma of the left upper lip is shown, which resulted in a large full-thickness defect involving the commissure. (B) A lip cheek advancement flap was designed with an Estlander flap at the commissure. Commissuroplasty was performed, with (C) preoperative and (D) postoperative photographs shown.",
 "11.12": "(A) A full-thickness defect of 50% of the lower lip is shown. (B) A wedge excision and bilateral advancement was performed with (C) appropriate vermilion alignment and oral aperture maintained.",
 "11.13": "(A) A full-thickness defect of greater than 50% of the central lower lip is demonstrated after excision of malignancy. (B) Bilateral Karapandizic flaps are dissected and retracted. (C) Immediate postoperative photo. (D) The final outcome shows good healing and oral aperture, although (E) blunting of the lower lip contour is noted on profile view.",
 "11.14": "(A) A patient status post extensive sarcoma resection of the left face with subsequent reconstruction with free transverse rectus abdominis myocutaneous flap and subsequent radiation with a resultant left upper lip contracture and loss of hair growth is shown. (B) A pedicled submental flap was designed and (C) with hair-bearing skin to allow for (D) optimal aesthetic reconstruction.",
 "11.15": "(A) A large, ulcerated arteriovenous malformaion of the lower lip. (B) Reconstruction with a free radial forearm fasciocutaneous flap is planned. (C) The defect is shown, as well as planned bilateral facial artery musculomucosal (FAMM) flaps for vermilion reconstruction. (D) The FAMM flaps are folded over a palmaris longus sling, with (E) a rendering of the sling position shown.",
}
def NF(n): ch = n.split(".")[0]; return _f(f"Neligan V3 Figure {n}. {NCAP[n]}", f"Neligan_V3_chV3-{ch}_fig{n}.png")
NT101 = ('<b>Neligan V3 Table 10.1. Classification of local flaps by method of transfer.</b><br><table border="1" cellpadding="3" style="border-collapse:collapse;">'
         '<tr><th>Pivotal</th><th>Advancement</th></tr><tr><td>Rotation</td><td>Unipedicle</td></tr><tr><td>Transposition</td><td>Bipedicle</td></tr>'
         '<tr><td>Interpolated</td><td>V–Y and Y–V</td></tr><tr><td>Island</td><td>Island</td></tr></table>')
NPLACE = [
 ("The cheek is divided into four", ["10.1"]), ("The upper lip has a", ["11.1", "10.1"]), ("The white roll is a", ["11.1"]),
 ("The most important muscle for oral", ["11.2"]), ("The lip elevators are", ["11.2"]), ("The lip depressors", ["11.2"]), ("The principal elevator of the lower lip", ["11.2"]),
 ("A rhomboid flap is designed", ["10.15", "10.7", "NT101", "10.3", "10.4", "10.5"]), ("{{c1::Pincushioning}}", ["10.7", "NT101"]),
 ("Large medial cheek defects", ["10.17", "10.6"]), ("To prevent ectropion, a cervicofacial", ["10.17"]), ("The lateral incision of a cervicofacial", ["10.17"]),
 ("A composite cheek rotation flap", ["10.6"]), ("Nasolabial flaps for large lip", ["10.8"]),
 ("The Bernard cheiloplasty", ["10.9", "10.24"]), ("The Webster modification of the Bernard", ["10.24"]),
 ("The cheek V-Y advancement", ["10.10", "10.11", "NT101"]), ("Small defects limited to the vermilion", ["10.10"]),
 ("The {{c1::Karapandzic}} flap is", ["10.23"]), ("A unilateral Karapandzic", ["11.13", "10.23"]), ("The most common complication of the Karapandzic", ["11.13"]),
 ("Vermilion lesions are excised", ["11.3"]), ("After vermilionectomy", ["11.4"]), ("Vermilion reconstructed by buccal mucosal", ["11.4"]),
 ("The facial artery musculomucosal", ["11.5", "11.15"]), ("Cutaneous defects of the philtrum", ["11.6", "11.7"]),
 ("In the upper lip, an Abbe flap is preferred", ["11.9"]), ("A 75% central upper lip", ["11.9"]), ("Commissure blunting after an Estlander", ["11.10"]),
 ("Bilateral labiomental crease", ["11.12"]), ("Full-thickness defects up to", ["11.12"]),
 ("In total lip reconstruction, the palmaris", ["11.15"]), ("Total lower lip loss in a previously", ["11.15"]),
]
def _nh(k): return NT101 if k == "NT101" else NF(k)
def _ntag(k): return [NC] if (k == "NT101" or k.startswith("10.")) else [NL]
for pre, ks in NPLACE:
    hit = [c for c in NEW if c["t"].startswith(pre)]
    assert len(hit) == 1, (pre, len(hit))
    c = hit[0]
    for k in ks:
        h = _nh(k)
        if h not in c.get("a", ""): c["a"] = (c["a"] + "<br>" if c.get("a") else "") + h
        c["tags"] = list(dict.fromkeys(c.get("tags", []) + _ntag(k)))
for g, ks in {"WJazmsiarZ": ["10.18", "11.14"], "0qM7NqeFq+": ["10.15", "NT101"], "Tsg9nTqgpb": ["11.7"]}.items():
    a = UPD[g].setdefault("add", {})
    for k in ks:
        a["a"] = (a["a"] + "<br>" if a.get("a") else "") + _nh(k)
        UPD[g]["tags_add"] = list(dict.fromkeys(UPD[g].get("tags_add", []) + _ntag(k)))

FIGSCOPE += ["neligan V3-11"]
TBLSCOPE += ["neligan V3-11"]
FIGSKIP.update({
 "neligan5_3:V3-11:11.8": "case photographs of a lip replantation after dog bite (immediate and 4-month views), no sign, marking or step",
 "neligan5_3:V3-11:11.11": "result photographs of a healed partial-thickness lateral lower lip defect at rest and animation, no technique shown",
})
NOTES += [
 "Pass 3: Neligan V3-11 (Lip reconstruction) is closed: 13 figures placed, 2 omitted; it has no numbered tables. Figures were cropped from the page (Neligan figures are tiled) and every file of this run was downscaled to 1000 px wide so the package and test import fit the device's time and disk limits.",
 "Neligan V3-10 (Local flaps for facial coverage) is in chapter 40's figure home but is a general local-flap chapter: its lip, cheek and flap-principle figures (10.1, 10.3 to 10.11, 10.15, 10.17, 10.18, 10.23, 10.24) and Table 10.1 are placed on chapter 40 cards, but V3-10 is left out of this run's FIGSCOPE because 10.2, 10.12 to 10.14, 10.16, 10.19 to 10.22 and 10.25 (scalp, forehead, frontal branch, eyelid, nose, ear) belong on the cards of those chapters. They remain open in FIGURE_MANIFEST.md.",
]
