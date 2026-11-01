import sys, os; sys.path.insert(0, os.path.expanduser("~/mnt/Anki/_ClaudeProject/scripts")); import upd
SOURCES = ["Gap-check of the existing 165-note set against the ISE Wound healing deck (2010-2024), scar items, and Hoppe in-service review: Wound Healing"]
I = " [ASPS in-service rationale]"; H = " [Hoppe in-service review]"
XT = {}
SC = "!!PSU::Board.Recall::Scars"

NEW = [
dict(t="Intralesional 5-fluorouracil has efficacy similar to triamcinolone for pathologic scars, with a lower risk of {{c1::hypopigmentation}}.",
     a="Injection of 5-fluorouracil demonstrates similar efficacy to intralesional corticosteroid therapy (triamcinolone) and has the advantage of a lower risk of hypopigmentation."+I, tags=[SC]),
dict(t="The topical scar treatment supported by level I evidence for hypertrophic scars is {{c1::silicone gel}}.", x="vitamin E, onion extract, fat injection and microneedling have weaker evidence",
     a="Silicone gel has demonstrated efficacy in improving hypertrophic scars in a number of studies and is supported by level I evidence. Vitamin E, fat injection, allium cepa extract and microneedling are supported by lesser quality studies in a recent comprehensive review of the literature."+I, tags=[SC]),
dict(t="Predictors of keloid relapse after excision and radiation include {{c1::male}} sex, age 29 or younger, size over 5 cm and high-tension sites.", x="also a delay beyond 24 hours before radiation",
     a="A retrospective study by Shen et al. of 834 keloids treated with 18 Gy in two fractions a week apart showed that intervals of 24 to 48 hours between surgery and radiotherapy (hazard ratio = 1.52, p less than 0.02) and of greater than 48 hours (hazard ratio = 1.77, p less than 0.02) showed an increased relapse rate compared with the interval of less than or equal to 24 hours. Other predictors of relapse included male gender, age less than or equal to 29 years old, keloids greater than 5 cm, keloids in high-tension areas, and keloids that required skin grafts for reconstruction."+I),
dict(t="Keloid collagen bundles are thicker and wavier than normal and contain hallmark {{c1::collagen nodules}}.", x="hypertrophic scar collagen is more parallel",
     a="Collagen fibers are wavier in keloids and more parallel in hypertrophic scars. The collagen bundles are thicker and wavier, and the keloids contain hallmark ?collagen nodules? at the microstructural level."+I, tags=[SC]),
dict(t="After keloid excision, recurrence is about {{c1::14%}} with adjuvant radiation and 15% with adjuvant intralesional steroid.", x="radiation costs more and has more potential complications",
     a="Recurrence rate after excision with radiation therapy was found to be 14%. The recurrence rate after excision with intralesional corticosteroids was 15.4%. Although radiation therapy had an overall reduced recurrence rate, it was associated with higher cost and more significant potential complications."+I),
]

UPD = {
 "6VwOSf34o9": dict(add=dict(a="The use of hypofractionated electron-beam radiation therapy has been shown to reduce the probability of keloid recurrence after excision."+I), tags_add=[SC]),
 "+7SKk72gXf": dict(add=dict(a="Most common long term complication of radiation for keloids is altered pigmentation followed by telangiectasias"+H), tags_add=[SC]),
 "LvGXtSqLSs": dict(add=dict(a="Hypertrophic scars generally arise during the first few weeks following the initial scar, grow rapidly, and then regress. On the other hand, keloid scars appear later following the initial scar, and then gradually proliferate, often indefinitely."+I), tags_add=[SC]),
 "sGttQPEn2h": dict(add=dict(a="Both keloid and hypertrophic scars demonstrate increased fibroblast density. Keloid scars demonstrate increased fibroblast proliferation rates compared with hypertrophic scars."+I), tags_add=[SC]),
 "S9OZDt6tui": dict(add=dict(a="The two technical factors that increase the likelihood of a \"good\" scar are placement of sutures that will not leave permanent suture marks and wound-edge eversion."+I)),
 "3JeaFnEHkU": dict(add=dict(a="Compression decreases blood flow to active scars, leading to decreased production of collagen fibers. This results in a balance of collagen synthesis and lysis that produces a flatter, softer, less vascularized scar."+I)),
 "igUrvNhdr5": dict(add=dict(a="Initially, the pressure applied is low (15 to 17 mmHg). Then, as the scar progresses in maturation, custom-made pressure garments that provide 24 to 28 mmHg of pressure may be fabricated for the patient."+I)),
}
DUP_OK = []
NOTES = [
 "Gap-check only: the chapter already had 165 notes from Grabb, Janis and Michigan. Every scar item in the in-service wound healing deck was checked against the collection; five facts were missing and were added, and seven existing notes received their in-service rationale.",
 "Grabb figures 3.1 and 3.2 are clinical photographs of keloids and were not added; 20 notes in this chapter already carry figures.",
]
