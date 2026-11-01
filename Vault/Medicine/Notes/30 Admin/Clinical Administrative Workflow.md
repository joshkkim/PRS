---
type: admin
status: complete
created: 2026-07-07
updated: 2026-07-07
tags:
- Clinical
- Clinical/Administrative
---
> [!abstract] What this is
> A single reference for the day-to-day, non-operative administrative workflow of the service — organized along the patient's course from admission through the OR to rounding and discharge. Consolidates the former *Admitting Patients*, *Preoperative Preparation*, *Provider Team*, and *Rounding* pages.

## Contents
- [[#Provider Team]]
- [[#Admitting Patients]]
- [[#Preoperative Preparation]] — [[#Consents|Consents]] · [[#History & Physical (H&P)|H&P]] · [[#Pre-Induction Phase|Pre-Induction]] · [[#Case Request|Case Request]]
- [[#Rounding]]
- [[#Transfer to Floor]]
- [[#Post-op / Surgical Admin]]
- [[#Activity & Positioning Orders]]
- [[#Follow-Up Scheduling]]
- [[#Handoff & Sign-out]]
- [[#Discharge]]
- [[#Consults]]
- [[#OR Case Posting]]
- [[#Documentation]]

> [!info] How this page is sourced
> Content here is either **local service practice** (dictated from how this service actually runs) or **general standard** (regulatory or published practice that holds anywhere). General-standard blocks are labeled as such — do not read them as this institution's policy. Anything neither confirmed nor generally true is left as an explicit `[!todo]` rather than filled in.

---

## Provider Team
- **"Adding provider team"** to a note = adding the **full Plastic Surgery team**.

---

## Admitting Patients
- **Page the IM Hospitalist** to arrange admission.

---

## Preoperative Preparation

### Consents
Two **separate** consents are required: a **procedure consent** and a **blood products consent**.

- **Patient ID stickers** on both sides/pages of each form. If no stickers, hand-write full **patient name, DOB, and MRN**.
- A **nurse witness** must be present; each form is **signed, dated, and timed**.
- Consenting is done **immediately pre-op** — except **Humphries clinic** patients, who are consented in clinic.
- **Photograph front and back of both forms** and upload to the chart. Leave a **copy at the nurse station**.

##### Validity
- Procedure consent: **30 days**.
- Blood products consent: **[CONFIRM — validity period TBD, to be added later]**.

### History & Physical (H&P)
An H&P must be in the chart.

- **Established patients:** an **interval-change note** is acceptable.
- **Otherwise:** a full, **updated H&P** is required.

##### Timing — clinic patients returning to the OR
- **When a clinic patient is scheduled to return to the OR, write the H&P the day before surgery.**
- Writing it the day before — rather than in clinic weeks earlier, or the morning of — does two things: it keeps the H&P **inside its validity window** and current with any interval change, and it removes the H&P from the critical path on the morning of surgery, where a missing H&P is one of the few things that will hold a case at the door.
- The day-before H&P is also the natural moment to confirm the rest of the pre-op checklist is in place (consents, NPO instructions, antibiotics, imaging) while there is still a business day left to fix anything missing.

### Pre-Induction Phase
Verify before induction (keep tight — essentials only):

- Patient **name** and **MRN**
- **Procedure**
- **Allergies**
- **Antibiotics**
- **Foley** need — required if case **> 2 hrs**

> [!warning] Epic does not auto-update
> Patient locations must be manually verified ("**bird-dogged**").
>
> Patient may head to the OR once chart status is **"green" (ready)**; therefore this is the time to go.

### Case Request
> [!todo] Placeholder
> Case request workflow — content to follow.

---

## Rounding
- All rounding tasks are done in the **morning**, with the **full team**.
- **Photos are always taken.**

---

## Transfer to Floor
Initiate all floor transfers from the **Transfer tab**.

### Requirements
- **Medication reconciliation (Med Rec) must be completed** for every transfer.
- A **transfer order is required only when** there is a **bed change**, a **change in level of care**, or a **discharge**.

### Unit Placement
- **Preferred pediatric unit:** **CH5B**.
- **Adult patients:** enter **"not Wiser, not West"** in the **bed comments** (these units are not appropriate destinations for the service's adult patients). This distinction is **not required for pediatric patients**.

### Order Adjustments
- **Down-titrate monitoring frequency to floor status** — change orders currently set to **hourly (q1h)** to **every 4 hours (q4h)** as appropriate.
- **Review and broaden wound care orders.** Place **anticipatory wound care orders** so that floor/overnight staff are not prompted to place a consult for expected, benign findings. Examples:
  - **Skin graft site may seep — OK to reinforce dressing.**
  - **If wound VAC loses suction — OK to hook to wall suction.**

---

## Post-op / Surgical Admin
- **File the plan of care as a treatment plan note** — no cosign required.
- **Complete med rec with appropriate changes**, including wound dressing changes and surgical drain instructions.
- **Do this work under the Transfer tab — do not place transfer orders** unless a transfer order is independently indicated (bed change, level-of-care change, or discharge — see [[#Transfer to Floor]]).
- **May discontinue the NPO order** — a diet does not necessarily need to be entered.
- **Update the list.**

---

## Activity & Positioning Orders

> [!warning] Activity orders belong in the **nursing** order set, not the progress note
> An elevation or turning instruction written only in a progress note is invisible to the person who actually has to carry it out. **Place activity orders as nursing orders** so they appear on the nursing task list and are surfaced at every shift change.

### What counts as an activity order
- **Elevation** — extremity above the heart, on pillows or a foam wedge, and *what must not rest on the pedicle or flap*.
- **Positioning / turning** — turn schedules for pressure-injury prevention, off-loading a flap or graft, prone vs. supine restrictions, head-of-bed angle.
- **Activity restrictions** — bed rest, weight-bearing status, dangle protocols, out-of-bed-to-chair permissions, restraint requirements.

### Frequency — Q shift is the default
- **Order these Q shift by default.** A Q-shift order is what guarantees the instruction is **seen at handoff**, when the incoming nurse reviews the active task list. That visibility, more than the interval itself, is the point.
- **Order more frequently when the clinical need requires it** — as often as **Q2h**, for example a Q2h turning schedule for pressure-injury prevention or off-loading, or frequent repositioning of an elevated extremity.
- Match the interval to the physiology, then ask whether a nurse turning over at shift change would understand what to do from the order text alone. If not, rewrite it.

### Writing them well
- State the **action, the target, and the exception** in the order text — e.g., *"Elevate right lower extremity on two pillows above the level of the heart at all times; nothing circumferential over the dressing; OK to lower for flap checks only."*
- Pair with **anticipatory wound-care orders** (see [[#Order Adjustments]]) so expected findings do not generate an overnight consult.
- Re-review activity orders at every **transfer** — the level-of-care change is exactly where a q1h order should become q4h, or a bed-rest order should become dangle.

---

## Follow-Up Scheduling

- **Dr. Hoppe generally prefers 3-week follow-up for most cases.** Use 3 weeks as the default interval when arranging post-discharge or post-procedure follow-up under his service unless the case or the attending specifies otherwise.
- The 3-week interval is consistent with his documented **cleft palate discharge protocol** (`CFDCPALATOPLASTY`), which specifies follow-up in 3 weeks — see [[Cleft Palate Repair (Procedure)|Cleft Palate Repair]].
- **Confirm rather than assume for:** free flaps and other cases needing early flap surveillance, suture or splint removal that must happen sooner, staged reconstructions with a fixed inter-stage interval, and any case where another service's follow-up drives the timing.
- Place the follow-up order **before discharge**, and make sure the discharge paperwork names the interval explicitly rather than "call to schedule."

---

## Handoff & Sign-out

> [!todo] Local specifics not yet dictated
> **When** sign-out happens, **who** receives it, and **what format** this service uses have not been dictated. The content below is the general standard, not this service's confirmed practice.

Structured, standardized handoff is not optional courtesy — miscommunication at transitions is a leading cause of serious inpatient error, and the ACGME Common Program Requirements obligate programs to ensure and monitor an effective, structured handover process.

### I-PASS — the validated mnemonic

The multicenter I-PASS handoff bundle reduced medical errors by **23%** (24.5 → 18.8 per 100 admissions) and preventable adverse events by **30%** (4.7 → 3.3 per 100 admissions) across nine hospitals, **without lengthening handoff** (2.4 vs 2.5 min/patient) or reducing bedside time.[^ipass] Its single-center predecessor showed the same direction of effect (errors 33.8 → 18.3 per 100 admissions).[^ipassjama]

| Letter | Element | What it means in practice |
|---|---|---|
| **I** | **Illness severity** | One word up front: *stable · watcher · unstable*. Forces triage before detail. |
| **P** | **Patient summary** | Brief HPI, events of the day, ongoing assessment and plan. |
| **A** | **Action list** | To-dos with a **name attached and a time frame** — not "follow up labs." |
| **S** | **Situation awareness & contingency planning** | *If X happens, do Y.* The highest-value element overnight. |
| **S** | **Synthesis by receiver** | The **receiver reads back** the summary, to-dos, and contingencies. Non-negotiable — this is what converts a monologue into a handoff. |

### What a plastic surgery sign-out must carry

The generic mnemonic under-specifies this service. Add explicitly:

- **Flaps and replants** — what the flap is, where the pedicle runs, the **monitoring schedule and modality**, what a normal check looks like on *this* flap, the threshold for calling, and **who to call**. State the take-back plan.
- **Grafts** — bolster status, when it comes down, what seepage is expected vs. concerning.
- **Drains and wound VACs** — output trend and the pull threshold, what to do if a VAC alarms or loses seal (should already be an anticipatory order — see [[#Order Adjustments]]).
- **Splints, elevation, and weight-bearing** — what must not be removed or loosened overnight, and by whom.
- **Anticoagulation / antispasmodic protocols** and the plan if bleeding.
- **NPO status and the next-day OR plan** — who is posted, when, and what would cancel them.
- **Consults pending a decision** and who owns the callback.

> [!warning] The contingency line is the one that gets tested overnight
> A sign-out that lists problems but no *if-then* forces the covering resident to reconstruct your reasoning at 3 a.m. from a note. Write the trigger and the action: *"If flap turns dusky with brisk refill → loosen dressing, remove any circumferential wrap, page me directly, do not wait for morning."*

## Discharge
> [!todo] Placeholder
> Discharge orders, prescriptions, and the discharge summary workflow itself have not been dictated yet — content to follow.

What exists so far:
- Discharge instructions and follow-up orders are tracked as consult-admin close-out items — see [[#Consult admin]].
- Follow-up timing defaults (e.g., Dr. Hoppe's 3-week default) are covered under [[#Follow-Up Scheduling]].
- A **transfer order is required for discharge** — see [[#Transfer to Floor]].
- The **required content elements** of a discharge summary (a general regulatory standard, distinct from this service's workflow) are listed under [[#Discharge summary]].

## Consults

### Consult admin
Close-out steps once a consult has been seen and the plan is set:

1. **Discharge instructions** — write them as part of closing the consult, not as an afterthought at the door.
2. **Follow-up orders** — place them **before** the patient leaves; name the interval explicitly rather than "call to schedule" (see [[#Follow-Up Scheduling]]).
3. **Update the email** — the running service consult email/list. This is the step most often dropped, and it is what keeps the next person's list accurate.

> [!todo] Unconfirmed
> Expected **turnaround time** for a consult and this service's **documentation requirements** have not been dictated. Do not assume a standard here.

### Taking the consult
Every consult inherits the shared skeleton in [[cConsult]] — standard note headers, an **On the phone — need to know** block, and **Assessment & Plan**. The consult-specific triage questions live on the individual pages below, never re-pasted here.

The general shape is: **call → triage on the phone → gather data before walking over → see and examine → document → close out** (the three steps above). What differs between consults is only the phone questions and the initial orders.

### Consult response protocols
Index only — content lives on the linked pages:

| Consult | Page | Anchor point |
|---|---|---|
| IV infiltrate / extravasation | [[Extravasation Injury (Consult)\|IV Infiltrate]] | Line details, duration, circumferential dressings, compartment syndrome check |
| Cellulitis | [[Cellulitis (Pathology)\|Cellulitis]] | Blood cultures yes / bedside wound cultures no; CBC, CRP, ESR; imaging for collection |
| Extremity ischemia | [[Extremity Ischemia (Consult)\|Extremity Ischemia]] | Institution-dependent split between plastics and vascular |
| Facial trauma | [[Facial Trauma (Pathology)\|Facial Injuries]] | Ocular symptoms and entrapment; CT face with 3-D reconstruction |
| Facial laceration | [[Facial Laceration (Consult)\|Facial Laceration]] | Alveolar-ridge-only injury may be managed by oral surgery |
| Tongue laceration | [[Tongue Laceration (Consult)\|Tongue Laceration]] | Repair threshold; silk retraction for posterior lacerations |
| Lower extremity coverage | [[Lower Extremity Coverage (Consult)\|Lower Extremity Coverage Consult]] | Soft-tissue coverage assessment and timing |
| Intraoperative consult | [[Intraoperative Consult]] | Called while another team is operating |

## OR Case Posting

### OR scheduling

##### Booking a room
1. **Check the surgeon's schedule** — confirm the attending is actually available for the intended day and block.
2. **Check the OR schedule** — see what is already posted and where the gaps are.
3. **Find an available room.**
4. **Call the relevant OR desk** to secure that room for the procedure.

**To cancel a case:** call the **front desk**.

> [!todo] Unconfirmed — local
> The **required posting information** and **posting-timing deadlines** for this institution have not been dictated. The checklist below is the general data set a booking request asks for anywhere; confirm it against the local posting form before relying on it.

> [!note] General standard — confirm against the local form
> A case posting generally requires: patient identifiers · attending surgeon · **full procedure name with side and site** · estimated case length · anesthesia type · patient position · **implants, trays, and special instruments** · imaging or C-arm needs · microscope or loupes · tourniquet · frozen section or pathology needs · blood products · acuity/urgency class · isolation status · and any pre-op requirement that must be done before the patient can enter the room.

> [!warning] Laterality and site are the posting fields that cause wrong-site events
> Post the side and level explicitly, and make sure the posted procedure name matches the **consent** (see [[#Consents]]) and the **H&P** verbatim. A mismatch between posting, consent, and H&P is the classic reason a case is held at the door.

Related pre-op steps are covered under [[#Preoperative Preparation]]; the pre-induction checklist is under [[#Pre-Induction Phase]].

## Documentation

> [!todo] Local specifics not yet dictated
> This service's expectations for **dictation vs. templated op notes**, note turnaround, and cosign requirements have not been dictated. What follows is the general regulatory standard.

### Operative report
Federal Conditions of Participation require an operative report describing **techniques, findings, and tissues removed or altered**, written or dictated **immediately following surgery** and signed by the practitioner.[^cms] In practice the report is expected to contain:

- Patient name and hospital identifier
- **Date and times** of the surgery
- **Surgeon(s) and assistants** — everyone who performed a surgical task
- **Pre-operative and post-operative diagnosis**
- The **specific procedure(s) performed**, with laterality and site
- **Type of anesthesia** administered
- **Complications, if any** — explicitly, including "none"
- A description of **techniques, findings, and tissues removed or altered**
- **Signature and date**

> [!warning] If the full report will not be in the chart before the patient moves
> A **brief operative / immediate post-op note** must be entered in the record before the patient is transferred to the next level of care — surgeon, assistants, procedure, findings, specimens removed, estimated blood loss, and any prosthetic device or implant. The full report follows; the brief note is what prevents a documentation gap at handoff.

### Progress notes
- The **plan of care is filed as a treatment plan note** (no cosign) — see [[#Post-op / Surgical Admin]].
- Write the **exam findings that drive decisions** — flap color/refill/turgor, drain output, graft take, wound appearance — not a restatement of vitals the chart already holds.
- **Copy-forward is the main accuracy hazard.** A carried-forward flap check reads as a real observation and is indistinguishable from one in a chart review. Re-write the exam line each day.
- Corrections go in as **addenda**, never by editing the original text.

### Discharge summary
Accreditation standards require a discharge summary containing the **reason for hospitalization, significant findings, procedures and treatment provided, the patient's condition at discharge, patient and family instructions**, and the **attending physician's signature**. `[Unverified: cited to The Joint Commission Record of Care standard RC.02.04.01 — element list is standard; confirm current numbering]`

For this service specifically, the instructions block should carry: **dressing and wound care with change frequency**, **drain care and the pull criteria**, **activity, elevation, and weight-bearing restrictions**, **splint or bolster timeline**, **suture removal timing**, **which findings warrant a call vs. the ED**, and the **named follow-up interval**.

---

### Related
- [[cConsult]] — the shared consult skeleton
- [[Intraoperative Consult]]
- [[Cleft Palate Repair (Procedure)|Cleft Palate Repair]] — source of the `CFDCPALATOPLASTY` 3-week follow-up protocol

---

[^ipass]: Starmer AJ, Spector ND, Srivastava R, et al. **Changes in medical errors after implementation of a handoff program.** *N Engl J Med.* 2014;371(19):1803–1812. Multicenter (9 hospitals, 10,740 admissions) prospective intervention study; source of the 23% medical-error and 30% preventable-adverse-event reductions and the finding that handoff duration did not increase. PMID 25372088. [DOI](https://doi.org/10.1056/NEJMsa1405556)
[^ipassjama]: Starmer AJ, Sectish TC, Simon DW, et al. **Rates of medical errors and preventable adverse events among hospitalized children following implementation of a resident handoff bundle.** *JAMA.* 2013;310(21):2262–2270. Single-center predecessor study; errors fell 33.8 → 18.3 per 100 admissions, preventable adverse events 3.3 → 1.5. PMID 24302089. [DOI](https://doi.org/10.1001/jama.2013.281961)
[^cms]: Medicare Conditions of Participation for hospitals, surgical services — **42 CFR §482.51(b)(6)**: operative report describing techniques, findings, and tissues removed or altered, written or dictated immediately following surgery and signed by the practitioner. Supports the operative-report content list and the brief-op-note requirement.
