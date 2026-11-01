import sys, os; sys.path.insert(0, os.path.expanduser("~/mnt/Anki/_ClaudeProject/scripts")); import upd
SOURCES = ["Grabb ch105", "ISE Rheumatoid hand deck (2010-2024)", "Hoppe in-service review: Rheumatoid Hand"]
G = " [Grabb Ch. 105]"; I = " [ASPS in-service rationale]"; H = " [Hoppe in-service review]"
XT = {}
RH = "!!PSU::Board.Recall::Rheumatoid.Hand"
def fig(n, cap, w=420): return f'Figure {n}. {cap}<br><img src="GrabbSmith9_ch105_fig{n}.png" style="width: {w}px;">'
F1 = fig("105.1", "A. In rheumatoid arthritis, there is progressive collapse of the upper extremity with joint deviation secondary to attenuation of supporting ligaments. B. Radial deviation and dorsal translocation of the ulna contribute to ulnar deviation at the metacarpophalangeal joints due to attenuation of the radial sagittal band.", 460)
F3 = fig("105.3", "Posteroanterior radiographs for selected wrist salvage procedures. A. Darrach procedure (ulnar head excision). B. Suavé-Kapandji procedure (distal radioulnar fusion). C. Total wrist arthroplasty. D. Total wrist arthrodesis.", 360)
F5 = fig("105.5", "Swan neck deformity is a disturbance of joint balancing that may result from changes at any of the joints of the finger.", 480)
F6 = fig("105.6", "A. Normal extensor tendon position and mechanism. B. Boutonnière deformity results from attenuation or rupture of the central slip of the extensor tendon at the proximal interphalangeal joint. This causes flexion of the PIP joint. This tightening leads to distal interphalangeal joint hyperextension.", 380)

NEW = [
# ---------------- diagnosis and medical management
dict(t="Rheumatoid arthritis affects about 1% of the population, and {{c1::70%}} of patients have a hand or wrist complaint.",
     g="RA is estimated to impact approximately 1% of the population; among them, 70% present with some hand or wrist complaint."+G,
     a="Over 70% of rheumatoid patients report hand and wrist dysfunction."+I),
dict(t="When rheumatoid factor is negative but rheumatoid arthritis is still suspected, the next test is {{c1::anti-cyclic citrullinated peptide}} antibodies.",
     g="Among the subset of rheumatoid factor–negative patients where the diagnosis is still suspected, patients should be assessed for the presence of anti– cyclic citrullinated peptide antibodies on enzyme-linked immunosorbent assays."+G),
dict(t="The hallmark of rheumatoid arthritis, seen early in the disease, is {{c1::synovial proliferation}}.",
     a="Synovial proliferation is the hallmark of rheumatoid arthritis and is often seen early in the course of the disease. There is a progression to synovial pannus formation, periarticular bone demineralization, cartilage destruction, and subchondral osseous erosions."+I),
dict(t="In rheumatoid arthritis, NSAIDs {{c1::do not}} halt joint destruction, whereas {{c2::DMARDs}} slow radiographic progression.",
     g="NSAIDs do not halt the progression of joint destruction. DMARDs are designed to slow the radiographic and clinical progression."+G),
dict(t="Nonbiologic DMARDs such as {{c1::methotrexate}} and hydroxychloroquine can be continued through the perioperative period.",
     g="Nonbiologics include methotrexate and hydroxychloroquine. Broadly speaking, nonbiologics can be continued during the perioperative period."+G, tags=[RH]),
dict(t="Before elective surgery, etanercept is withheld {{c1::2 weeks}} and infliximab {{c2::6 weeks}}.", x="adalimumab 3 weeks",
     g="Tumor Necrosis Factor Alpha Inhibitors: Etanercept, preoperative withhold 2 wk. Adalimumab, 3 wk. Infliximab, 6 wk. (Table 105.1)"+G),
dict(t="Before rheumatoid hand surgery, patients should be on maximal medical therapy for at least {{c1::3 to 6 months}}.",
     g="Prior to considering surgery, each patient should be nutritionally optimized, maintained on their maximal medical therapy for at least 3 to 6 months, and demonstrate commitment to working with occupational therapy."+G),
dict(t="When several levels are involved, rheumatoid reconstruction proceeds from {{c1::proximal to distal}}, addressing the wrist before the digits.",
     g="When multiple areas are impacted and patients are considering surgery, start with the most proximal affected areas (wrist), and proceed distally (digits)."+G,
     a="Reconstruction of the rheumatoid hand must proceed from proximal to distal joints. If there is significant deformity of the wrist that is not addressed, the patient may get recurrent ulnar deviation of the fingers after arthroplasty."+I, tags=[RH]),
# ---------------- wrist
dict(t="The joint most commonly affected in the rheumatoid upper extremity is the {{c1::wrist}}.",
     a="The wrist is the most commonly affected joint in the upper extremity in RA."+I, tags=[RH]),
dict(t="The rheumatoid Z-shaped wrist and hand combines carpal {{c1::supination}}, metacarpal {{c2::radial}} deviation and {{c3::ulnar}} drift of the fingers.",
     g="In addition to carpal supination, metacarpal radial deviation and ulnar drift of the fingers produces the typical “Z-shaped” wrist and hand."+G+"<br>"+F1, tags=[RH]),
dict(t="The Darrach procedure treats rheumatoid distal radioulnar joint arthritis by {{c1::resecting the distal ulna}}.",
     g="The Darrach procedure is the classical treatment for DRUJ arthritis among RA patients, described as early as 1913. This procedure resects the distal ulna and stabilizes the proximal segment to avoid radius impingement."+G+"<br>"+F3,
     a="Darrach procedure, or distal ulna resection, is a well-established procedure to treat distal radioulnar joint (DRUJ) arthritis and distal ulnar instability such as in caput ulnae syndrome."+I, tags=[RH]),
dict(t="The Darrach procedure is contraindicated when radiographs show {{c1::ulnar carpal translocation}}.",
     g="Prior to considering this procedure, radiographs must be evaluated for evidence of ulnar carpal translocation; if this is present, Darrach procedure should not be performed. In the patient with ulnar carpal translocation, removal of the distal ulna will worsen ulnar carpal support."+G, tags=[RH]),
dict(t="Distal radioulnar joint arthritis with ulnar carpal translocation is treated with the {{c1::Sauvé-Kapandji}} procedure or a shelf arthroplasty.",
     g="For patients with evidence of ulnar carpal translocation, the Suavé-Kapandji or shelf arthroplasty procedures are recommended."+G+"<br>"+F3),
dict(t="The Sauvé-Kapandji procedure fuses the distal radioulnar joint and creates a {{c1::pseudarthrosis}} through a proximal ulnar osteotomy.", x="retained distal ulna supports the carpus",
     g="The Suavé-Kapandji procedure creates a pseudoarthrosis of the DRUJ with concomitant ulnar osteotomy to facilitate forearm rotatory function. Maintenance of the distal ulna provides appropriate support of the entire carpus."+G+"<br>"+F3),
dict(t="After distal ulna excision, the unstable ulnar stump is stabilized with {{c1::extensor carpi ulnaris}} tenodesis.",
     g="With the potential for ulnar instability and impingement onto the radius, adjunctive procedures should be performed following distal ulnar excision, including extensor carpi ulnaris (ECU) tenodesis."+G),
dict(t="Radiolunate arthrodesis suits rheumatoid radiocarpal arthritis without ulnar translocation or {{c1::midcarpal}} arthritis.", x="motion is preserved through the midcarpal joint",
     g="Partial wrist fusions stabilize the carpus while preserving some wrist motion through the midcarpal joint. Radiolunate, radioscapholunate, and radiolunotriquetral arthrodesis can be considered in the patients with radiographic evidence of arthritic changes of the radiocarpal joints, without ulnar translocation or evidence of midcarpal arthritis."+G),
dict(t="A young, high-demand rheumatoid patient with pancarpal wrist arthritis is treated with total wrist {{c1::fusion}}.", x="arthroplasty is for older low-demand patients",
     g="TWF is frequently chosen among younger, high-demand patients. TWA is contraindicated in young and active patients and is less commonly performed than TWF. TWA is frequently performed in older RA patients with low demand."+G+"<br>"+F3, tags=[RH]),
dict(t="Radiolucent lines of {{c1::1 to 2 mm}} around a total wrist arthroplasty implant do not indicate a problem.",
     g="Radiolucent lines 1 to 2 mm around the implant can occur and do not indicate a problem."+G),
# ---------------- extensor tendons
dict(t="Dorsal wrist tenosynovectomy is indicated in rheumatoid arthritis when synovitis has not responded to treatment for at least {{c1::6 months}}.",
     g="Tenosynovectomy is indicated in RA patients with symptomatic dorsal wrist synovium that is not responsive to treatment for at least 6 months."+G),
dict(t="In rheumatoid arthritis, extensor tendons rupture sequentially from {{c1::ulnar to radial}} at the distal radioulnar joint.", x="Vaughan-Jackson syndrome",
     g="In 1948, Vaughan-Jackson noted spontaneous rupture of the extensor tendons from the most ulnar to radial at the level of the DRUJ."+G,
     a="The tendons involved most commonly are the extensor tendons on the ulnar aspect of the hand. Once the ulnar extensors rupture, the progression will advance radially to the remaining extensors."+I, tags=[RH]),
dict(t="{{c1::Caput ulnae}} describes a dorsally prominent ulnar head causing attrition of the extensor digitorum and extensor digiti minimi tendons.",
     g="Caput ulnae describes a situation where the seemingly dorsally subluxed ulna leads to attrition of the extensor digitorum and extensor digiti minimi tendons."+G, tags=[RH]),
dict(t="Attritional extensor rupture over a prominent ulnar head is treated with tendon transfer plus {{c1::resection of the ulnar head}}.", x="otherwise attrition rupture recurs",
     g="In addition to the tendon transfer, it is also necessary to remove the bony prominence; otherwise, attrition rupture will likely recur."+G,
     a="This can result in attritional ruptures of the extensor digiti minimi and ulnar-sided extensor digitorum communis tendons; treatment is resection of the ulnar head and tendon transfer to restore extensor function."+I+"<br>Darrach procedure (ulna rsxn) useful for ruptured ulnar extensor tendons to decrease prominence of ulna"+H, tags=[RH]),
dict(t="Isolated rupture of the extensor digiti minimi produces an extensor lag of about {{c1::30 to 40 degrees}} at the small finger MCP joint.",
     g="With extensor digiti quinti rupture alone, an approximate 30° to 40° extensor lag at the MCP is expected."+G),
dict(t="Rupture of the small and ring finger extensor tendons is reconstructed with transfer of the {{c1::extensor indicis proprius}}.",
     g="For small and ring finger EDC ruptures, the EIP can be transferred to restore both EDC to ring and small fingers."+G, tags=[RH]),
dict(t="When all extensor digitorum communis tendons have ruptured, extension is reconstructed with the middle and ring finger {{c1::flexor digitorum superficialis}} tendons.", x="passed through the interosseous membrane",
     g="When all the EDC tendons have ruptured, this is typically reconstructed with transfer of middle and ring finger flexor digitorum superficialis (FDS) tendons. The FDS is transected at the distal palm and retrieved from volar to dorsal via the interosseous membrane."+G),
dict(t="The first-line transfer for rheumatoid extensor pollicis longus rupture is {{c1::extensor indicis proprius}} to extensor pollicis longus.",
     g="For patients who do not have a need for EIP transfer to extensor digitorum communis (EDC), EIP is suitable for EPL reconstruction."+G,
     a="Extensor pollicis longus rupture is the second most common rupture found in rheumatoid disease of the hand"+I, tags=[RH]),
dict(t="The extensor pollicis longus ruptures where it bends around {{c1::Lister tubercle}}, a watershed zone of tendon perfusion.",
     a="Although spontaneous ruptures with no other known pathology occur, the most common etiologies for rupture center around mechanical or vascular changes in the EPL within the third extensor compartment as the tendon bends around Lister's tubercle. This appears to be related in part to the proximity of the tendon to an injury (in distal radius fractures) and to the \"watershed\" zone of perfusion of the EPL at Lister tubercle."+I),
dict(t="In the fourth compartment, the extensor indicis proprius is identified by its {{c1::distal muscle belly}}.", x="at the index MCP it lies ulnar to the communis tendon",
     g="The tendon is harvested at the index finger MCP, found along the ulnar side of the EDC tendon. The EIP is distinguished from the other tendons in the fourth compartment by its distal muscle belly."+G),
dict(t="In rheumatoid arthritis, tendon {{c1::transfer}} is preferred over primary repair or grafting of a ruptured tendon.", x="muscle fibrosis, diseased tendon ends, graft adhesions",
     g="Because the ruptured tendon itself is impacted by synovitis and inflammation and the tendon graft is prone to adhesions, tendon transfers are the preferred method of restoring extensor function."+G),
dict(t="Loss of finger and thumb extension with preserved wrist extension in radial deviation in a rheumatoid patient suggests {{c1::posterior interosseous nerve}} palsy.", x="synovitis at the radiocapitellar joint, tenodesis effect intact",
     a="This patient demonstrates posterior interosseus nerve (PIN) syndrome. She has loss of active thumb and finger extension while maintaining active wrist extension with radial deviation. Proliferative synovitis secondary to rheumatoid arthritis of the radiocapitellar joint or within the radial tunnel is traditionally the culprit at the proximal forearm."+I+"<br>Inability to extend digits with maintenance of tenodesis effect -> compression of PIN at arcade of Frohse"+H, tags=[RH]),
# ---------------- flexor tendons
dict(t="The most commonly ruptured flexor tendon in rheumatoid arthritis is the {{c1::flexor pollicis longus}}.",
     g="The flexor pollicis longus (FPL) tendon is the most ruptured tendon, related to the “Mannerfelt lesion,” which describes a bony spur of the scaphoid or as the tendon crosses the scaphotrapezial joint."+G,
     a="FPL ruptures are the most common flexor tendon ruptures in patients with rheumatoid arthritis."+I, tags=[RH]),
dict(t="The {{c1::Mannerfelt}} lesion is attritional flexor pollicis longus rupture over a volar {{c2::scaphoid}} osteophyte.",
     g="The FPL tendon is the most ruptured flexor tendon, related to the “Mannerfelt lesion,” which describes a bony spur of the scaphoid or as the tendon crosses the scaphotrapezial joint. Loss of function is manifested with inability to flex at the thumb IP."+G,
     a="This patient has an atretic flexor pollicis longus (FPL) tendon rupture due to a scaphoid osteophyte. This is termed a Mannerfelt lesion."+I, tags=[RH]),
dict(t="Treatment of a Mannerfelt lesion includes carpal tunnel exploration with {{c1::resection of the osteophyte}} to prevent further ruptures.", x="next at risk is the index profundus",
     a="Treatment should include exploration of the carpal tunnel with resection of the underlying osteophyte to avoid additional attritional tendon ruptures. Due to the fraying of the tendon caused by the osteophyte, primary repair of the FPL tendon is not typically feasible."+I,
     g="Reconstruction of this rupture requires concurrent treatment of the bone spur. FDP to the index finger is also at risk of attritional rupture given its deep and radial location."+G),
dict(t="The most commonly performed reconstruction for rheumatoid flexor pollicis longus rupture is transfer of the {{c1::ring finger superficialis}} tendon.",
     g="Ring finger FDS to FPL transfer is the most performed reconstruction for FPL rupture, but BR to FPL is also suitable."+G),
dict(t="Rheumatoid trigger finger is treated surgically with flexor {{c1::tenosynovectomy}}, preserving the {{c2::A1 pulley}}.", x="releasing it risks volar MCP subluxation and ulnar drift",
     g="Traditional teaching holds that an important distinction between trigger finger in RA patients and non-RA patients is the A1 pulley should be maintained in RA patients to minimize the risk of volar MCP subluxation."+G,
     a="However, in the case of a rheumatoid patient, the A1 pulley is often the only remaining structure preventing ulnar drift of the tendons and joints. As a result, the A1 pulley should never be divided in a rheumatoid patient. The most appropriate surgical treatment is flexor tenosynovectomy and removal of intratendinous nodules."+I, tags=[RH]),
dict(t="If tenosynovectomy fails to relieve rheumatoid triggering, the next step is excision of a slip of the {{c1::flexor digitorum superficialis}}.",
     a="The most appropriate surgical treatment is flexor tenosynovectomy and removal of intratendinous nodules. If this is unsuccessful, removal of a slip of the superficialis tendon is appropriate."+I),
dict(t="Isolated rheumatoid flexor digitorum profundus rupture is treated with {{c1::DIP joint arthrodesis}}.",
     g="DIP joint flexion: FDP rupture. First-line: DIP joint arthrodesis. Rescue: Tenodesis of DIP joint. (Table 105.2)"+G),
# ---------------- MCP and PIP joints
dict(t="Painful rheumatoid finger MCP arthritis is treated with {{c1::silicone arthroplasty}}, and arthrodesis is never done at this joint.",
     g="Preservation of MCP motion is desired and therefore arthrodesis is never done at this joint. Silicone arthroplasty is the preferred treatment and performed under a regional block or general anesthesia."+G,
     a="Silicone arthroplasty great for MCPJ, relieve pain and preserve ROM"+H, tags=[RH]),
dict(t="After silicone MCP arthroplasty the arc of motion is not increased long term but shifts to a more {{c1::extended}} position.", x="pain and function scores improve",
     a="The improvement in range of motion returns is not maintained at long-term follow-up, although the arc of motion of the MCP joint is in a more extended position (23 to 59 degrees) than compared with preoperative (57 to 87 degrees) reports, according to one large series."+I, tags=[RH]),
dict(t="During silicone MCP arthroplasty, the collateral ligament preserved on each digit is the {{c1::radial}} collateral ligament.",
     g="The metacarpal head is freed from the collateral ligaments, with reservation of the radial collateral ligament of each digit."+G),
dict(t="The rheumatoid thumb MCP joint is treated with {{c1::fusion}} because the joint must be stable and tolerate pinch pressure.",
     g="Because of the necessary stability and need to tolerate pressure, fusion of the thumb MCP is recommended treatment."+G),
dict(t="For rheumatoid PIP arthritis, {{c1::arthrodesis}} is preferred over silicone arthroplasty because the collateral ligaments are unstable.",
     g="Treatment options include arthrodesis and arthroplasty; however, because of the inherent instability of the joints in RA patients, arthrodesis is the optimal option. The silicone implant requires stable collateral ligament support that is lacking in RA patients."+G),
dict(t="PIP joint implant arthroplasty reliably relieves pain but does not improve {{c1::range of motion}}.", x="silicone implant survival about 90% at 10 years",
     a="Several prospective and retrospective studies have shown that proximal interphalangeal (PIP) joint implant arthroplasty provides significant pain relief with no marked change in preoperative range of motion."+I+"<br>Long-term outcome studies show 90% implant survival at 10 years, high patient satisfaction, and a low revision rate despite a relatively high incidence of implant fracture or deformity over time."+I, tags=[RH]),
dict(t="Rheumatoid ulnar drift at the MCP joint results from attenuation of the {{c1::radial sagittal bands}}.",
     g="Synovial proliferation and attenuation of the radial sagittal bands leads to digital ulnar drift at the MCP joint."+G+"<br>"+F1),
dict(t="Rheumatoid ulnar drift without joint destruction is corrected with a {{c1::crossed intrinsic transfer}}.", x="ulnar intrinsic tendon moved to the adjacent finger",
     g="In the absence of joint destruction, crossed intrinsic transfer is performed using the transverse incision across the MCPs. The common intrinsic tendon along the ulnar side of each digit is identified, transected, and transferred to the adjacent extensor tendon to treat the ulnar drift of the middle, ring, and small fingers."+G),
# ---------------- swan neck
dict(t="Boutonnière deformity arises from derangement at the {{c1::PIP joint}} only, whereas swan neck deformity can arise at any of the three finger joints.",
     g="In short, boutonnière deformity is attributed to derangement to the PIP joint only, whereas swan neck deformity is caused by tendon imbalances at all three joints."+G+"<br>"+F5, tags=[RH]),
dict(t="Swan neck deformity is PIP {{c1::hyperextension}} with DIP {{c2::flexion}}.", x="functionally limiting because a composite fist cannot be made",
     g="Swan neck deformity presents with flexion at the DIP joint and hyperextension at the PIP joint. Traditionally, swan neck deformities are considered functionally limiting because patients are unable to make a composite fist related to hyperextension of the PIP joint."+G+"<br>"+F5),
dict(t="Intrinsic tightness is assessed with the {{c1::Bunnell}} test, comparing PIP motion with the MCP joint flexed and extended.",
     g="The Finochietto-Bunnell test is performed to determine the presence or absence of intrinsic tightness by assessing motion of the PIP with the MCP in flexion and extension."+G),
dict(t="Nalebuff type I swan neck deformity has a fully flexible PIP joint and is treated with {{c1::figure-of-eight splinting}}.",
     g="Type I: Full PIP joint flexibility without intrinsic tightness. Flexible deformities that are detected early can be managed with oval-8 splinting to prevent chronic PIP hyperextension."+G,
     a="Type I: Flexible PIP joint deformity, regardless of MCP joint position. Type I swan-neck deformities generally respond to figure-of-eight splinting."+I, tags=[RH]),
dict(t="Nalebuff type II swan neck deformity has PIP flexion limited by {{c1::intrinsic tightness}} and is treated with intrinsic release.",
     g="Type II: PIP joint flexibility with intrinsic tightness. When an intrinsic contracture is identified, an intrinsic release can be performed to improve PIP motion relative to MCP flexion and extension."+G,
     a="Type II: Limited PIP joint flexion with the MCP extended because of intrinsic tightness"+I, tags=[RH]),
dict(t="Nalebuff type III swan neck deformity has limited PIP motion in all MCP positions with a {{c1::preserved}} joint on radiographs.", x="lateral bands fixed dorsally",
     g="Type III: Limited PIP motion, with preserved PIP joint on radiographs"+G,
     a="Type III: Limited PIP joint flexion in all MCP joint positions because of a fixed dorsal position of the lateral bands"+I),
dict(t="Nalebuff type IV swan neck deformity is a stiff PIP joint with {{c1::articular destruction}}.", x="salvage by arthrodesis or arthroplasty",
     g="Type IV: Stiff PIP with articular destruction"+G,
     a="Type IV: PIP joint destruction – arthrodesis or implant arthroplasty"+H),
dict(t="The most performed procedure to restrain PIP hyperextension in a flexible swan neck deformity is {{c1::superficialis tenodesis}}.", x="goal about 20 degrees of PIP flexion",
     g="FDS tenodesis is the most performed procedure to prevent hyperextension of the PIP joint and maintain the flexion moment. The radial slip of FDS is identified in the palm and a distally based slip of FDS is harvested and suture anchored to the metacarpal neck achieving a goal of approximately 20° of PIP flexion."+G),
# ---------------- boutonniere
dict(t="Rheumatoid boutonnière deformity begins with PIP synovitis that attenuates the {{c1::central slip}}, and the lateral bands then sublux {{c2::volarly}}.", x="PIP flexion with DIP hyperextension",
     g="Boutonnière deformities occur following synovitis and inflammatory changes at the central slip resulting in attenuation, possible disinsertion of the central slip, and weakened extension at the PIP joint. Additionally, the synovitis stretches the conjoint lateral bands and displaces them lateral and volar to the PIP, which leads to a flexion moment at the PIP joint."+G+"<br>"+F6,
     a="The causative event of boutonniere deformity in rheumatoid arthritis is synovitis and synovial pannus formation within the PIP joint. This causes the joint capsule to distend, resulting in attenuation of the central slip."+I, tags=[RH]),
dict(t="Unlike swan neck deformity, boutonnière deformity does not limit {{c1::grip strength}} or PIP flexion, and surgical results are unpredictable.",
     g="Outcomes after these procedures are unpredictable and often disappointing and this must be conveyed to the patient as best as possible. It is important to emphasize that this deformity does not limit grip strength or PIP joint flexion."+G),
dict(t="An acute flexible boutonnière deformity is splinted with the PIP joint in extension and the DIP joint {{c1::free}}.",
     g="Patients with acute deformity and normal PIP joint can be managed with PIP joint splinting in extension, while leaving the DIP joint free. Maintaining a free DIP joint promotes flexion and maintains good position of the lateral bands relative the DIP."+G),
dict(t="A flexible boutonnière deformity with a tight oblique retinacular ligament is treated with {{c1::lateral band tenotomy}}.", x="cut proximal to the ligament insertion, mallet deformity may follow",
     g="If PIP extension produces worsening of the DIP extension or inability to flex the DIP, this suggests tightness of the oblique retinacular ligament (ORL), and the treatment of choice is lateral band tenotomy. Mallet deformity may develop following this procedure and patients should be aware and willing to accept this complication."+G),
dict(t="A fixed, symptomatic rheumatoid boutonnière deformity is treated with PIP {{c1::arthrodesis}}.",
     g="Fixed boutonnière deformities are typically managed with PIP arthrodesis if symptomatic and treatment is desired."+G),
# ---------------- thumb
dict(t="The most common rheumatoid thumb deformity is the {{c1::boutonnière}} deformity, which originates at the {{c2::MCP}} joint.", x="swan neck is second and begins at the carpometacarpal joint",
     g="Boutonnière deformities of the thumb are the most common and this is related to synovitis at the MCP with attenuation of the EPL and EPB tendons."+G,
     a="Boutonnière deformity is the most common deformity in rheumatoid arthritis thumbs. Swan-neck deformity is the second most common deformity. The pathophysiology begins with metacarpophalangeal (MCP) joint synovitis which stretches the dorsal joint structures."+I, tags=[RH]),
dict(t="In the rheumatoid boutonnière thumb, the extensor pollicis brevis insertion attenuates and the extensor pollicis longus subluxes {{c1::ulnar and volar}}.",
     g="The EPL tendon subluxes ulnar and volar exerting a flexion force at the joint. The deformity is worsened with thumb pinch and becomes fixed with time."+G,
     a="The pathology originates at the metacarpophalangeal (MCP) joint, at which synovitis results in dorsal hood disruption and attenuation of the extensor pollicis brevis with loss of MCP joint extension and volar subluxation of the proximal phalanx. This is accompanied by secondary subluxation of the extensor pollicis longus (EPL) tendon ulnarly."+I),
dict(t="A fixed rheumatoid boutonnière thumb with joint destruction is treated with MCP {{c1::arthrodesis}}.", x="passively correctable: synovectomy and extensor pollicis longus rerouting",
     g="When the joint is preserved, soft-tissue procedures can be performed including transection, rerouting, and suture anchor of the EPL to the dorsal capsule at the MCP to strengthen the extension force at that joint."+G,
     a="If the deformity is able to be reduced passively with adequate joint stability and absent radiographic evidence of joint destruction, then reconstruction is achieved by synovectomy and insertion of the EPL tendon into the base of the proximal phalanx. If the contractures are fixed, then MCP arthrodesis is indicated for treatment of symptomatic deformity."+I, tags=[RH]),
dict(t="The Nalebuff classification of rheumatoid thumb deformity has {{c1::six}} types, with type 1 the boutonnière and type 3 the swan neck.", x="type 4 gamekeeper, type 6 arthritis mutilans",
     g="There are six types of deformities in the Nalebuff classification: 1. Boutonnière deformity 2. Boutonnière deformity with the addition of CMC changes 3. Swan neck deformity with CMC subluxation; the MCP is extended and the IP is flexed 4. “Gamekeepers” thumb with radial deviation at the MCP related to attenuation of the ulnar collateral ligament 5. Hyperextended MCP with unstable volar plate; no involvement of IP 6. Arthritis mutilans"+G),
dict(t="Carpal tunnel syndrome in rheumatoid arthritis results from flexor {{c1::tenosynovitis}}, so release may be extended to include tenosynovectomy.",
     g="RA patients are susceptible to carpal tunnel syndrome related to tenosynovitis of the flexor tendons and infiltration of synovium in the nerve itself. Preoperative discussion should include the potential for extended carpal tunnel release if flexor tenosynovectomy is to be performed."+G),
]

UPD = {
 "lHyTpr057Y": dict(add=dict(g="Extensor tendons are ruptured more frequently than flexor tendons. Attritional tendon rupture occurs over bony prominences including the ulnar head or scaphoid osteophytes."+G,
                             a="Most common tendons to rupture: EDC, EPL; FPL most common flexor to rupture"+H), tags_add=[RH]),
 "KtDlhLcJm7": dict(add=dict(g="For patients with an intact joint, soft-tissue reconstruction can be performed, but for patients with arthritic joints, fusion is the best option."+G)),
}
DUP_OK = []
NOTES = [
 "The user's ten existing notes under this tag are trigger finger and carpal tunnel hand notes without source text; they were left unchanged.",
 "Grabb prints 'Suavé-Kapandji'; card text uses the standard spelling Sauvé-Kapandji, source quotes are verbatim.",
 "Thumb MCP fusion angle: Grabb ch105 gives under 15 degrees in one paragraph and 20 to 30 of flexion in another, so no angle was carded.",
 "A1 pulley in rheumatoid trigger finger: in-service rationale says never divide; Grabb reports 71% of surveyed hand surgeons release it in selected patients. Card follows the shared teaching to preserve it.",
 "Hoppe lines on systemic sclerosis PIP contracture, juvenile arthritis and HLA-B27 arthritis were not carded: not confirmed in Grabb ch105 or a rationale read this run.",
 "Thumb carpometacarpal arthritis and Eaton staging belong to the osteoarthritis chapter and were not carded here. Janis and Michigan were not mined in this run.",
]

# ======================= figure rerun (U.9), pass 1 (2026-10-26): Grabb 105, Janis 98, Michigan 43 =======================
# Everything above this line is the 2026-10-04 update plan and is kept unchanged. Figures and tables only: no Text or Extra change.
import json as _json, figrun
SOURCES = SOURCES + ["Figure rerun pass 1: Grabb ch105 Figures 105.1 to 105.8 and Tables 105.1 to 105.3 (typed from the page images p3549-3561); Janis ch98 Figures 98.1 to 98.4; Michigan ch43 Figures 43-1 to 43-3 and Tables 43-1 to 43-3 (typed from the page images p498, p502); Neligan V6 ch19 Figures 19.1, 19.13, 19.60, 19.62, 19.71 to 19.73 and Green's Figure 55.4 brought forward for cards no core book illustrates"]
TJ98 = upd.tag("janis", 98); TM43 = upd.tag("michigan", 43); TGR55 = upd.tag("greens", 55)
# ---- later additions by other chapters to notes this plan rebuilds (read from the user's copy 2026-10-26, see ch105_carry.json)
_CARRY = _json.load(open(os.path.join(upd.PLANS, "ch105_carry.json")))
_GM = _json.load(open(os.path.join(upd.PLANS, "ch105_guids.json")))
for _c in NEW:
    _d = _CARRY["new"].get(_GM.get(upd.norm(_c["t"])))
    if not _d: continue
    for _k, _v in _d["add"].items(): _c[_k] = (_c[_k] + "<br>" if _c.get(_k) else "") + _v
    _c["tags"] = list(dict.fromkeys(_c.get("tags", []) + _d["tags"]))
for _g, _d in _CARRY["upd"].items():
    _u = UPD.setdefault(_g, {}); _a = _u.setdefault("add", {})
    for _k, _v in _d["add"].items(): _a[_k] = (_a[_k] + "<br>" if _a.get(_k) else "") + _v
    if _d["tags"]: _u["tags_add"] = list(dict.fromkeys(_u.get("tags_add", []) + _d["tags"]))

_TB = '<table border="1" cellpadding="3" style="border-collapse:collapse;">'
def _row(cells, th=False): return "<tr>" + "".join((f"<th>{c}</th>" if th else f"<td>{c}</td>") for c in cells) + "</tr>"
def _fig(cap, file, w=450): return f'{cap}<br><img src="{file}" style="width: {w}px;">'
K = {}
def _k(key, col, cap, file, w=450, tags=()): K[key] = (col, _fig(cap, file, w), file, list(tags))
def _e(key, col, html, file, tags=()): K[key] = (col, html, file, list(tags))
def _t(key, col, html, ident, tags=()): K[key] = (col, html, ident, list(tags))

# Grabb figures: 105.1, 105.3, 105.5, 105.6 are already in the collection (Oct 4); the rest extracted 2026-10-26 (sheet1)
_e("G1", "g", F1, "GrabbSmith9_ch105_fig105.1.png"); _e("G3", "g", F3, "GrabbSmith9_ch105_fig105.3.png")
_e("G5", "g", F5, "GrabbSmith9_ch105_fig105.5.png"); _e("G6", "g", F6, "GrabbSmith9_ch105_fig105.6.png")
_k("G2", "g", "Figure 105.2. Wrist and hand plain posteroanterior radiographs demonstrating severe hand and wrist deformities associated with chronic, poorly controlled rheumatoid arthritis.", "GrabbSmith9_ch105_fig105.2.png", 400)
_k("G4", "g", "Figure 105.4. A. A dorsal longitudinal incision is made and the tenosynovium is identified (red arrow). B. Following tenosynovectomy. C. The attenuated or ruptured tendons are reconstructed with graft or tendon transfer (red oval) and a curvilinear incision at the metacarpophalangeal for tenosynovectomy (red arrow).", "GrabbSmith9_ch105_fig105.4.png", 500)
_k("G7", "g", "Figure 105.7. A. Left ring finger flexible boutonnière with flexed resting posture of proximal interphalangeal (PIP) (red oval). B. Dorsal PIP exposure of the attenuated central slip (red arrow). C. Tenotomy (red arrow) and imbrication of the central slip (red oval). D. Postoperative appearance of the left ring finger at 2 weeks.", "GrabbSmith9_ch105_fig105.7.png", 500)
_k("G8", "g", "Figure 105.8. A. Right boutonnière thumb marked for fusion. B. Improved metacarpophalangeal flexion deformity and first web space. C and D. Intraoperative fluoroscopy confirming plate placement, bone-bone contact, and flexion angle of 20°.", "GrabbSmith9_ch105_fig105.8.png", 500)
# Janis ch98 (cropped from the page, sheet1 and sheet2)
_k("J1", "j", "Figure 98.1. Characteristic ulnar deviation of metacarpophalangeal joints. Joint destruction is severe, particularly at the MCP joints. This patient has had previous thumb MCP joint arthrodesis with the tension band technique.", "Janis_ch098_fig98.1.png", 300, [TJ98])
_k("J2", "j", "Figure 98.2. Characteristic swan neck and boutonniere deformities. A, Normal. B, Swan neck. C, Boutonniere deformity.", "Janis_ch098_fig98.2.png", 350, [TJ98])
_k("J3", "j", "Figure 98.3. Preoperative (left) and postoperative (right) PA wrist radiographs demonstrate resection of the ulnar head (Darrach’s procedure) in a patient with caput ulnae.", "Janis_ch098_fig98.3.png", 450, [TJ98])
_k("J4", "j", "Figure 98.4. Sauve-Kapandji procedure (left) and Darrach’s procedure (right). Both procedures can be used to treat DRUJ arthritis or caput ulnae. However, with the Darrach procedure, support for the ulnar side of the carpus is lost and may accelerate ulnar translocation that occurs in RA patients.", "Janis_ch098_fig98.4.png", 400, [TJ98])
# Michigan ch43 (vector and raster figures cropped from the page; captions read from the page image, sheet2 and sheet3)
_k("M1", "m", "Figure 43-1. Rheumatoid arthritis changes at the wrist. Volar and ulnar translation of the wrist with progressive supination occurs as the restraining ligaments are successively disrupted.", "Michigan_ch43_fig43-1.png", 400, [TM43])
_k("M2", "m", "Figure 43-2. Illustration of the characteristic configuration of the swan-neck deformity with synovitis of the flexor tendon sheath, flexion at the metacarpophalangeal joint, hyperextension at the proximal interphalangeal joint, and flexion at the distal interphalangeal joint.", "Michigan_ch43_fig43-2.png", 400, [TM43])
_k("M3", "m", "Figure 43-3. Characteristic configuration of rheumatoid boutonnière deformity with metacarpophalangeal joint hyperextension, proximal interphalangeal joint flexion, and distal interphalangeal joint hyperextension, with florid synovitis depicted over the proximal interphalangeal joint.", "Michigan_ch43_fig43-3.png", 400, [TM43])
# Neligan V6 ch19 and Green's ch55 figures brought forward for cards no core book illustrates (sheet4, sheet5)
def _n(n, cap, w=450): _k(f"N{n}", "a", f"Neligan V6 Figure 19.{n}. {cap}", f"Neligan_V6_chV6-19_fig19.{n}.png", w)
_n(1, "The erosive synovial pannus consists of hypertrophic synovium and inflammatory cells.", 450)
_n(13, "Large proliferative flexor tendon tenosynovitis.", 400)
_n(60, "(A,B) K-wire and stainless steel wire configuration for tension band arthrodesis of the PIP joint.", 400)
_n(62, "PA views of DIP joint arthrodesis with headless compression screws.", 350)
_n(71, "Tenosynovectomy is performed one tendon at a time, while protecting the median nerve.", 400)
_n(72, "The carpal tunnel is decompressed after tenosynovectomy.", 400)
_n(73, "(A–D) Mannerfelt lesion. The osteophyte on the volar aspect of the scaphoid is identified and removed. Next, a flap of volar capsule is elevated and rotated to cover the rough bony surface.", 450)
_k("R4", "a", "Green's Figure 55.4. Medical treatment pyramid in rheumatoid arthritis.", "Greens_ch055_fig55.4.png", 350, [TGR55])

# ---- tables, typed from the page images (work/k105/g3549-3561, m498, m502) and checked cell by cell
_GT1 = ("<b>Table 105.1. Perioperative rheumatoid arthritis medication management.</b><br>" + _TB
 + _row(["Medication", "Pharmacologic <i>t</i><sub>1/2</sub>", "Dosing Interval", "Preoperative Withhold", "Continue", "Special Considerations"], True)
 + _row(["Methotrexate", "3-15 h, dose dependent", "Weekly", "None", "Yes", "Monitor renal function"])
 + _row(["Leflunomide", "14 d", "Daily", "1 wk", "No", ""])
 + _row(["Hydroxychloroquine", "32-50 d", "Daily", "None", "Yes", "Monitor renal function"])
 + _row(["Azathioprine", "5 h", "Daily", "None", "Yes", "Monitor renal function"])
 + _row(["Sulfasalazine", "7-15 h dependent on acetylation rate", "Daily", "None", "Yes", "Monitor renal function"])
 + '<tr><td colspan="6"><b>Tumor Necrosis Factor Alpha Inhibitors</b></td></tr>'
 + _row(["Etanercept", "3-5.5 d", "Weekly", "2 wk", "No", ""])
 + _row(["Golimumab", "7-20 d", "Monthly", "6 wk", "No", ""])
 + _row(["Adalimumab", "10-20 d", "2 wk", "3 wk", "No", ""])
 + _row(["Infliximab", "7-12 d", "4-8 wk", "6 wk", "No", ""])
 + _row(["Certolizumab pegol", "14 d", "4 wk", "6 wk", "No", ""])
 + _row(["Tocilizumab", "SC: 5-13 d<br>IV: 11-13 d", "SC: 1-2 wk<br>IV: every 4 wk", "SC: 3 wk<br>IV: 4 wk", "No", "Signs of inflammation like temperature and CRP may be masked"])
 + _row(["Rituximab", "18-32 d", "16-24 wk", "None", "Yes", "Infection risk not related to interval between dose and surgery"])
 + _row(["Abatacept", "13-14 d", "SC: 1 wk<br>IV: 4 wk", "SC: 2 wk<br>IV: 4 wk", "No", ""])
 + "</table><br>CRP, C-reactive protein; IV, intravenous; SC, subcutaneous.<br>Reproduced from Goodman SM. Rheumatoid arthritis: perioperative management of biologics and DMARDs. Semin Arthritis Rheum. 2015;44:627-632, with permission from Elsevier.")
_GT2 = ("<b>Table 105.2. Tendon transfers for attritional rupture.</b><br>" + _TB
 + _row(["Finger Impairment", "Diagnosis", "First-Line Transfer", "Rescue"], True)
 + _row(["Small extension", "Rupture of EDM/EDC to small", "End-to-side EDM and small finger EDC to EDC of ring", ""])
 + _row(["Small and ring extension", "Rupture of EDM and EDC to small and ring", "EIP transfer to EDC of ring and small", ""])
 + _row(["Small, ring, and middle extension", "Rupture of EDM and EDC to small, ring, and middle", "EIP transfer to EDM and EDC of ring and small<br>End-to-side of EDC to middle to EDC index", ""])
 + '<tr><td rowspan="2">Small, ring, middle, and index extension</td><td rowspan="2">Rupture of EDM, EIP, and EDC to all digits</td><td>FDS middle to EDC index and middle</td><td rowspan="2"></td></tr>'
 + "<tr><td>FDS ring to EDM, EDC of ring and small</td></tr>"
 + _row(["Thumb extension", "EPL rupture", "EIP to EPL", "ECRL to EPL<br>EDM to EPL"])
 + '<tr><td rowspan="2">Thumb, small, ring, middle, and index extension</td><td>EPL rupture</td><td>FDS middle to EPL and EDC index and middle</td><td rowspan="2"></td></tr>'
 + "<tr><td>Rupture of EDM, EIP, and EDC to all digits</td><td>FDS ring to EDM, EDC of ring and small</td></tr>"
 + _row(["Thumb flexion", "FPL rupture", "BR to FPL", "ECLR to FPL<br>FDS long to FPL<br>Thumb IP joint fusion"])
 + _row(["Independent PIP joint flexion", "FDS rupture", "PIP joint synovectomy to protect FDP<br>No transfer", ""])
 + _row(["DIP joint flexion", "FDP rupture", "DIP joint arthrodesis", "Tenodesis of DIP joint"])
 + _row(["Loss of PIP and DIP joint flexion", "FDP and FDS rupture", "Staged flexor tendon reconstruction", ""])
 + "</table><br>BR, brachioradialis; DIP, distal interphalangeal; ECRL, extensor carpi radialis longus; EDC, extensor digitorum communis; EDM, extensor digiti minimi; EIP, extensor indicis proprius; EPL, extensor pollicis longus; FDP, flexor digitorum profundus; FDS, flexor digitorum superficialis; IP, interphalangeal; PIP, proximal interphalangeal.")
_GT3 = ("<b>Table 105.3. Causes of swan neck deformity by joint location.</b><br>" + _TB
 + _row(["Metacarpophalangeal Joint", "Proximal Interphalangeal Joint", "Distal Interphalangeal Joint"], True)
 + _row(["<b>Dorsal</b>", "Skin tightness", "Rupture of terminal tendon"])
 + _row(["Attenuation of extensor hood attachments at P1 base", "Joint destruction", "Attenuation of the oblique retinacular or triangular ligaments"])
 + _row(["<b>Volar</b>", "Attenuation of volar plate", ""])
 + _row(["Attenuation of volar plate", "Attenuation of transverse retinacular ligament", ""])
 + _row(["Flexor tenosynovitis", "Dorsal translation of conjoint lateral band", ""])
 + _row(["Tendon adhesions", "Rupture of flexor digitorum superficialis", ""])
 + _row(["Intrinsic muscle contracture", "", ""])
 + _row(["Skin tightness", "", ""])
 + "</table>")
_MT1 = ("<b>Table 43-1. Criteria for rheumatoid arthritis diagnosis.</b><br>" + _TB
 + _row(["Criteria established by the American College of Rheumatology for diagnosing rheumatoid arthritis (RA)"], True)
 + "".join(_row([x]) for x in ["Morning stiffness lasting at least 1 h", "Arthritis of three or more joint areas", "Arthritis of hand joints including wrist, MCP, and PIP joints", "Symmetric arthritis of the same joint on both sides of the body", "Rheumatoid nodules", "Sero-positive RF", "Radiographic changes consistent with RA"])
 + "</table>")
_MT2 = ("<b>Table 43-2. General categories of surgical procedures for rheumatoid hand.</b><br>" + _TB
 + _row(["The five general categories of surgical procedures for the rheumatoid hand"], True)
 + "".join(_row([x]) for x in ["1. Synovectomy", "2. Tenosynovectomy", "3. Tendon reconstructive surgery", "4. Arthroplasty", "5. Arthrodesis"])
 + "</table>")
_MT3 = ("<b>Table 43-3. Treatment for different types of tendon ruptures.</b><br>" + _TB
 + _row(["Type of rupture", "Treatment"], True)
 + _row(["Ruptures—all", "Dorsal tenosynovectomy<br>Removal of bone spikes<br>Retincaular relocation to cover bone<br>Ulnar head resection as needed"])
 + _row(["Single rupture", "Primary repair<br>Intercalated graft<br>Adjacent suture"])
 + _row(["Double rupture—usually EDC (ring and small), EDQ", "As for single rupture, plus extensor indicis proprius (EIP) transfer"])
 + _row(["Triple rupture", "As for double rupture, plus FDS (middle) transfer<br>Wrist extensor transfer (wrist fusion)<br>EPL transfer (MP fusion)"])
 + _row(["Quadruple rupture", "As for triple rupture, plus an additional FDS"])
 + "</table>")
_t("GT1", "g", _GT1, "Table 105.1."); _t("GT2", "g", _GT2, "Table 105.2."); _t("GT3", "g", _GT3, "Table 105.3.")
_t("MT1", "m", _MT1, "Table 43-1.", [TM43]); _t("MT2", "m", _MT2, "Table 43-2.", [TM43]); _t("MT3", "m", _MT3, "Table 43-3.", [TM43])

# ---- assignment, most relevant first
A = {}
def _as(keys, guids):
    for g in guids: A.setdefault(g, []); A[g] += [k for k in keys if k not in A[g]]
DX = ["CE3QrZErZ8", "L5Sfva4lcJ", "PMKm5LJIJW", "8yiU59HTZv"]
MEDS = ["R25QTBr6VO", "4a7ou/bL/5", "QeVsnisIvT"]
PLAN = ["VTVvHzDORj", "9P92/hEgug"]
DRUJ = ["gaeT0dGWHF", "2RoZsHey2e", "M+bU9bUwuN", "gpJicMVw9p", "ri59T3+Nza"]
RADIOC = ["hRAlEgQM/0", "62j04b2Fyu", "pmgurPybHu"]
EXT = ["72FceNeqGg", "M7YuT7JtmO", "GwCemIyBYZ", "gN8Znhmn1B", "TgNnMkOB+N", "bUIT7+XS5c", "23tsD9Gqoq", "AptdTHCVia", "q3LHW8rgP2", "oEO2FKqFVH", "7sOhL5LuB5", "AmfrIqcD2l"]
FPL = ["AXaS2cegIR", "U25lSXRWLS", "5j+5Hkg4KS", "nPSEL4WOhF"]
FLEXTS = ["JXKRTh7OAh", "P3iNrKFZKG", "k2MsNAJ/iP"]
MCP = ["9a4W2tRv2m", "aIK1geC7tW", "Bd4zRNuzLl", "KXv+G0gY+Q", "srSkrk8dcO"]
SWAN = ["kVCI5VLqMN", "L9CDYne4iy", "y3Kya65cvE", "MInBn19gTb", "75ubLNKTXS", "ldO44NDLPR", "tFkJqSQ83n"]
BOUT = ["wKMp/+kvSw", "eUkSSfC/1V", "ydcaGPMZIp", "BajgyUrkzp", "Iblfxh7qvB"]
THUMB = ["CIEi3x54Aa", "xpZEPvUKHC", "SPUZDI/tQB", "UmYBcXtiYF", "3x0MchrXaj"]
# diagnosis and disease
_as(["N1", "G2"], ["PMKm5LJIJW"])
_as(["G2", "MT1"], ["CE3QrZErZ8", "L5Sfva4lcJ"]); _as(["MT1"], ["PMKm5LJIJW"])
_as(["G2", "G1", "M1"], ["8yiU59HTZv"])
# medical management
_as(["R4", "GT1"], MEDS); _as(["GT1"], ["QeVsnisIvT"])
A["QeVsnisIvT"] = ["GT1", "R4"]; A["4a7ou/bL/5"] = ["GT1", "R4"]
# surgical planning
_as(["G2", "MT2"], ["VTVvHzDORj"]); _as(["G1", "M1", "G2", "MT2"], ["9P92/hEgug"])
# wrist and DRUJ
_as(["G1", "M1", "G2"], ["pX8LP1fJEX"])
_as(["J3", "G3", "J4"], ["gaeT0dGWHF"])
_as(["J4", "G3", "M1", "G1"], ["2RoZsHey2e"])
_as(["G3", "J4", "M1"], ["M+bU9bUwuN"]); _as(["G3", "J4"], ["gpJicMVw9p"])
_as(["J4", "J3", "G3"], ["ri59T3+Nza"])
_as(["G3", "M1", "G1"], ["hRAlEgQM/0"]); _as(["G3", "G2"], ["62j04b2Fyu"]); _as(["G3"], ["pmgurPybHu"])
# extensor tenosynovitis and rupture
_as(["G4", "MT2"], ["72FceNeqGg"])
_as(["J3", "G4", "GT2", "MT3"], ["GwCemIyBYZ", "gN8Znhmn1B"]); _as(["J4", "G3"], ["GwCemIyBYZ", "gN8Znhmn1B"])
_as(["G4", "GT2", "MT3"], ["M7YuT7JtmO", "TgNnMkOB+N", "bUIT7+XS5c", "23tsD9Gqoq", "AptdTHCVia", "q3LHW8rgP2", "oEO2FKqFVH", "7sOhL5LuB5"])
_as(["G4", "GT2", "MT3"], ["AmfrIqcD2l"])
# flexor tendons
_as(["N73", "GT2"], FPL); _as(["N13", "N71"], ["U25lSXRWLS", "5j+5Hkg4KS"])
_as(["N71", "N13", "N72"], ["JXKRTh7OAh", "P3iNrKFZKG"])
_as(["N72", "N71", "N13"], ["k2MsNAJ/iP"])
_as(["N62", "GT2"], ["pg41h73t7p"])
# MCP joint and ulnar drift
_as(["J1", "G1", "M1"], ["KXv+G0gY+Q", "srSkrk8dcO"])
_as(["J1", "G1"], ["9a4W2tRv2m", "aIK1geC7tW", "Bd4zRNuzLl"])
# PIP joint
_as(["N60", "J2"], ["PaAbvLwfww", "fB/lFVEoWh"])
# swan neck and boutonniere
_as(["G5", "J2", "M2", "GT3"], SWAN)
_as(["J2", "G5", "G6", "M2", "M3", "GT3"], ["kbAxPwObfA"])
_as(["G6", "M3", "J2"], BOUT); _as(["G7"], ["ydcaGPMZIp", "BajgyUrkzp", "wKMp/+kvSw", "eUkSSfC/1V", "Iblfxh7qvB"])
# thumb
_as(["G8"], ["SPUZDI/tQB", "CIEi3x54Aa", "xpZEPvUKHC", "UmYBcXtiYF"]); _as(["J1"], ["SPUZDI/tQB", "3x0MchrXaj"]); _as(["G8"], ["3x0MchrXaj"])
# hand-written trigger finger and carpal tunnel notes: images already on all ten; their figures come in later passes
for _g in [g for g, f, t in upd.chapter_notes(upd.ro(), 105) if g not in A]: A[_g] = []
figrun.apply(105, NEW, UPD, K, A, strict=True)

FIGSCOPE = ["grabb 105", "janis 98", "michigan 43", "neligan V6-19"]
TBLSCOPE = ["grabb 105", "janis 98", "michigan 43", "neligan V6-19"]
FIGSKIP = {}
FIGUSED = {}
TBLSKIP = {"grabb9:105:tbl105.1.4": "not a table: the in-text reference 'Table 105.1' followed by citation 4 on p3551, which the index read as a Table 105.1.4 caption"}
TBLUSED = {}
NOTES = NOTES + [
 "Figure rerun pass 1 (2026-10-26): Grabb 105, Janis 98 and Michigan 43 figures and tables placed. Michigan 43 has three rheumatoid figures (43-1 to 43-3) that the figure index does not list; they were cropped and placed. Michigan Figure 43-4 (Dupuytren) belongs to the Dupuytren chapter.",
 "Neligan V6 Figures 19.1, 19.13, 19.60, 19.62, 19.71, 19.72, 19.73 and Green's Figure 55.4 were placed in pass 1 so every chapter card has an image; their books are added to the scope in later passes.",
 "Grabb Figure 105.8 shows a thumb MCP fusion at 20 degrees of flexion, while the Grabb text gives a recommended fusion angle under 15 degrees. No card states the angle (see the Oct 4 note); recorded, not resolved.",
 "Grabb Table 105.2 prints 'ECLR to FPL' in the rescue column (presumably ECRL); typed as printed.",
 "Michigan Table 43-3 prints 'Retincaular relocation to cover bone'; typed as printed. Michigan table and caption text is not extractable from the PDF (shifted font encoding), so Tables 43-1 to 43-3 were checked by eye against 200 dpi page renders only.",
 "Later additions by the ch 92 run to U25lSXRWLS, tFkJqSQ83n, wKMp/+kvSw and lHyTpr057Y are carried into this rebuild from ch105_carry.json, so they are kept.",
]

# ======================= figure rerun pass 2 (2026-10-26): Neligan V6 ch19 Rheumatologic conditions of the hand and wrist =======================
SOURCES = SOURCES + ["Figure rerun pass 2: Neligan V6 ch19 Figures 19.1 to 19.83, Algorithm 19.2 and Table 19.1 (typed from the page image p609); captions from the PDF text in ch105_ncap.json"]
_NCAP = _json.load(open(os.path.join(upd.PLANS, "ch105_ncap.json"), encoding="utf-8"))
_NW = {12: 450, 20: 500, 21: 450, 29: 500, 30: 500, 50: 450, 56: 400, 63: 500, 66: 450, 67: 400, 68: 400, 80: 500, 81: 350}
for _n in range(1, 84):
    if f"N{_n}" not in K: _k(f"N{_n}", "a", f"Neligan V6 Figure 19.{_n}. {_NCAP[str(_n)]}", f"Neligan_V6_chV6-19_fig19.{_n}.png", _NW.get(_n, 400))
_k("NA2", "a", "Neligan V6 Algorithm 19.2. Algorithm for the diagnosis of the acutely inflamed wrist. GS, Gram stain; OR, operating room.", "Neligan_V6_chV6-19_alg19.2.png", 500)
_NT1 = ("<b>Neligan V6 Table 19.1. Characteristics of other rheumatologic conditions of the hand.</b><br>" + _TB
 + _row(["", "Serology", "Radiographs", "Examination"], True)
 + _row(["Psoriatic arthritis", "Negative", "Erosions<br>Resorption<br>Osteolysis<br>Periostitis<br>Ankylosis (PIP)<br>Juxta-articular bone formation<br>Pencil-in-cup (DIP)", "Psoriasis<br>Nail abnormalities<br>Dactylitis<br>PIP flexion contracture<br>Opera glass hand<br>Swan-neck deformity"])
 + _row(["SLE", "ANA<br>Anti-DNA<br>Antiphospholipid antibody<br>Leucopenia<br>Hemolytic anemia<br>Thrombocytopenia", "Preservation of joints<br>Secondary OA", "Deformity similar to that seen in RA<br>Malar rash<br>Discoid rash<br>Serositis<br>Other"])
 + _row(["Scleroderma", "ANA<br>Anti-centromere<br>Anti-topoisomerase I<br>Anti-RNA polymerase", "Tuft resorption<br>Secondary OA", "Cutaneous telangiectasia<br>Raynaud's<br>Cutaneous sclerosis Ischemic ulceration<br>Joint contracture due to skin contracture"])
 + _row(["Gout", "Hyperuricemia<br>Negatively birefringent crystals (synovial analysis)", "Sclerotic joint margins<br>Overhanging edges<br>Erosion from tophi (late)<br>Joint destruction (late)", "Red, hot, swollen joint<br>MTP of great toe involvement<br>Tophi"])
 + _row(["Pseudogout (CPPD)", "Negative", "Chondrocalcinosis of TFCC<br>Scapholunate widening<br>Scapholunate advanced collapse pattern arthritis", "Presentation may be similar to osteoarthritis<br>May be chronic inflammatory arthritis (mono-, oligo-, or polyarticular)<br>May present as acute pseudogout attack (red, hot, swollen joint)"])
 + "</table>")
_t("NT1", "a", _NT1, "Neligan V6 Table 19.1.")
A2 = {}
def _as2(keys, guids):
    for g in guids: A2.setdefault(g, []); A2[g] += [k for k in keys if k not in A2[g]]
# disease and wrist
_as2(["N2"], ["PMKm5LJIJW"]); _as2(["N3", "N4"], ["CE3QrZErZ8", "L5Sfva4lcJ"]); _as2(["N3", "N4", "N5"], ["8yiU59HTZv"])
_as2(["N16", "N8", "N5", "N6"], ["pX8LP1fJEX"]); _as2(["N16"], ["9P92/hEgug"])
_as2(["N31", "N26", "N27", "N28", "N29", "N30"], ["gaeT0dGWHF"])
_as2(["N6", "N7"], ["2RoZsHey2e", "M+bU9bUwuN"]); _as2(["N30", "N29", "N28"], ["ri59T3+Nza"])
_as2(["N32", "N33", "N34", "N7"], ["hRAlEgQM/0"])
_as2(["N37", "N35", "N36", "N38", "N39", "N40", "N41", "N42"], ["62j04b2Fyu"])
_as2(["N47", "N46", "N43", "N44", "N45"], ["pmgurPybHu"])
# extensor tenosynovitis and ruptures
_as2(["N10", "N23", "N24", "N25", "N43"], ["72FceNeqGg"])
_as2(["N11", "N76", "N80"], ["M7YuT7JtmO"]); _as2(["N8", "N9", "N11"], ["GwCemIyBYZ"]); _as2(["N8", "N11", "N28", "N31"], ["gN8Znhmn1B"])
_as2(["N78", "N76"], ["TgNnMkOB+N"]); _as2(["N79", "N77"], ["bUIT7+XS5c"]); _as2(["N81", "N80"], ["23tsD9Gqoq"])
_as2(["N78"], ["AptdTHCVia"]); _as2(["N78", "N79"], ["oEO2FKqFVH"]); _as2(["N77", "N79", "N80", "N81"], ["7sOhL5LuB5"]); _as2(["N11"], ["AmfrIqcD2l"])
# flexor side
_as2(["N12"], ["AXaS2cegIR", "U25lSXRWLS", "5j+5Hkg4KS", "nPSEL4WOhF"])
_as2(["N74", "N75"], ["JXKRTh7OAh", "P3iNrKFZKG"]); _as2(["N70"], ["k2MsNAJ/iP"])
# MCP and ulnar drift
_as2(["N17", "N14", "N16", "N15"], ["KXv+G0gY+Q"]); _as2(["N50", "N51", "N14"], ["srSkrk8dcO"])
_as2(["N54", "N15", "N52", "N53", "N55", "N56", "N57", "N58", "N59"], ["9a4W2tRv2m"]); _as2(["N54"], ["aIK1geC7tW"]); _as2(["N57", "N54"], ["Bd4zRNuzLl"])
# PIP, swan neck, boutonniere
_as2(["N48", "N49"], ["PaAbvLwfww"])
_as2(["N18", "N20"], ["kVCI5VLqMN"]); _as2(["N20", "N18"], ["L9CDYne4iy", "y3Kya65cvE"]); _as2(["N64", "N65", "N20"], ["MInBn19gTb"])
_as2(["N18", "N20", "N60"], ["75ubLNKTXS"]); _as2(["N63", "N20"], ["ldO44NDLPR"]); _as2(["N20", "N21"], ["kbAxPwObfA"])
_as2(["N21", "N19", "N48"], ["wKMp/+kvSw"]); _as2(["N19", "N21"], ["eUkSSfC/1V", "ydcaGPMZIp"]); _as2(["N21", "N66"], ["BajgyUrkzp"]); _as2(["N19", "N60"], ["Iblfxh7qvB"])
# thumb
_as2(["N22", "N67"], ["CIEi3x54Aa"]); _as2(["N67", "N22"], ["xpZEPvUKHC"]); _as2(["N22", "N67", "N61"], ["SPUZDI/tQB"])
_as2(["N67", "N68", "N22", "N69"], ["UmYBcXtiYF"]); _as2(["N61", "N22"], ["3x0MchrXaj"])
# hand-written carpal tunnel notes: the axial section shows the capitate floor and the trapezium wall
_as2(["N12"], ["r_ki#tdPI7", "H34|JF%x/C"])
# crystal arthropathy notes of the hand-infection chapter (no ch105 card covers gout or CPPD)
_as2(["N82", "NT1"], ["0mC56/pr2a", "igj6NwTSzc"]); _as2(["N83", "NT1"], ["z9E7bnn1uF"]); _as2(["NA2", "NT1", "N82", "N83"], ["nugTkPtxsP"])
figrun.apply(105, NEW, UPD, K, A2, strict=False)
NOTES = NOTES + [
 "Figure rerun pass 2 (2026-10-26): every Neligan V6 ch19 figure (19.1 to 19.83) and Table 19.1 is placed; none omitted. Algorithm 19.2 (acutely inflamed wrist, unnumbered in the figure index) placed on nugTkPtxsP.",
 "Neligan Figures 19.82 (gouty tophi), 19.83 (chondrocalcinosis), Algorithm 19.2 and Table 19.1 (psoriatic arthritis, SLE, scleroderma, gout, CPPD) sit on the crystal-arthropathy notes of the hand-infection chapter (0mC56/pr2a, igj6NwTSzc, z9E7bnn1uF, nugTkPtxsP): no ch105 card covers these conditions. Psoriatic arthritis, SLE and scleroderma of the hand have no cards at all; that is a gap for an update run.",
 "Neligan Figure 19.12 (axial section of the carpal tunnel) was added to the two hand-written carpal tunnel notes r_ki#tdPI7 and H34|JF%x/C. The eight hand-written trigger finger notes keep their existing image: no figure in this scope shows idiopathic trigger finger.",
]
