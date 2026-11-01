#!/usr/bin/env python3
# Builds the 15-column TSV for Grabb and Smith 9th ed. Chapter 3 - Management of Scars.
# Every fact traces to text extracted in ch003_work/. No memory-sourced claims.
import base64, secrets, io, os, re, sys

OUT = "/sessions/eager-gifted-hypatia/mnt/Anki/Cards/ch003_Management_of_Scars.txt"

def guid():
    return base64.b64encode(secrets.token_bytes(8)).decode('ascii')[:10]

# ---------------------------------------------------------------- tags
G3   = "!!PSU::Resources::Grabbs.Smith::Part.I::(003)_Management_of_Scars"
G2   = "!!PSU::Resources::Grabbs.Smith::Part.I::(002)_Basic_Science_of_Wound_Healing"
G21  = "!!PSU::Resources::Grabbs.Smith::Part.II::(021)_Lasers_in_Plastic_Surgery"
J18  = "!!PSU::Resources::Janis::Part.II::(018)_Scars_and_Scar_Management"
J1   = "!!PSU::Resources::Janis::Part.I::(001)_Wound_Healing"
J11  = "!!PSU::Resources::Janis::Part.II::(011)_Lasers_in_Plastic_Surgery"
M1   = "!!PSU::Resources::Michigan.Manuel::(001)_Tissue_Injury_and_Repair"
M11  = "!!PSU::Resources::Michigan.Manuel::(011)_Lasers_in_Plastic_Surgery"
RP21 = "!!PSU::Resources::Review.of.PRS::(021)_Wound_Healing_and_Tissue_Expansion"
BR   = "!!PSU::Board.Recall::Scars"
LM   = "!!PSU::Landmark.Studies::Scars"
NR   = "!!PSU::Needs.Review::Scars"

# ---------------------------------------------------------------- figures
FIG31 = ('Figure 3.1. Keloid scarring of the ear after ear piercing (A) and massive keloid '
         'scarring of the ear (B).<br><img src="GrabbSmith9_ch03_fig3.1.png" style="width: 450px;">')
FIG32 = ('Figure 3.2. Chest keloid due to acne scarring (A) and recurrence of the keloid after '
         'excision alone (B).<br><img src="GrabbSmith9_ch03_fig3.2.png" style="width: 450px;">')
FIG217 = ('Figure 21.7. Preoperative (A) and 6 months postoperative (B) images of a flank burn scar '
          'treated with combination fractionated CO2 laser and pulsed dye laser.'
          '<br><img src="GrabbSmith9_ch21_fig21.7.png" style="width: 450px;">')

# ---------------------------------------------------------------- tables
TB = '<table border="1" cellpadding="3" style="border-collapse:collapse;">'

TBL_VSS = ('<b>Table 18.1. Vancouver Scar Scale.</b><br>' + TB +
    '<tr><th>Parameter</th><th>Characteristic</th><th>Score</th></tr>'
    '<tr><td rowspan="4">Vascularity</td><td>Normal</td><td>0</td></tr>'
    '<tr><td>Pink</td><td>1</td></tr><tr><td>Red</td><td>2</td></tr><tr><td>Purple</td><td>3</td></tr>'
    '<tr><td rowspan="3">Pigmentation</td><td>Normal</td><td>0</td></tr>'
    '<tr><td>Hypopigmentation</td><td>1</td></tr><tr><td>Hyperpigmentation</td><td>2</td></tr>'
    '<tr><td rowspan="5">Pliability</td><td>Normal</td><td>0</td></tr><tr><td>Supple</td><td>1</td></tr>'
    '<tr><td>Yielding</td><td>2</td></tr><tr><td>Firm</td><td>3</td></tr>'
    '<tr><td>Ropes / contracture</td><td>4-5</td></tr>'
    '<tr><td rowspan="4">Height</td><td>Flat</td><td>0</td></tr><tr><td>&lt;2 mm</td><td>1</td></tr>'
    '<tr><td>2-5 mm</td><td>2</td></tr><tr><td>&gt;5 mm</td><td>3</td></tr>'
    '<tr><td colspan="2"><b>Maximum total score</b></td><td><b>13</b></td></tr></table>')

TBL_KELOID_TX = ('<b>Table 1.3. Keloid treatments and reported recurrence rates.</b><br>' + TB +
    '<tr><th>Treatment</th><th>Mechanism</th><th>Recurrence rate</th></tr>'
    '<tr><td>Silicone sheeting</td><td>Hydration, increased temperature</td><td>Most effective as a preventive method</td></tr>'
    '<tr><td>Corticosteroids</td><td>Reduce collagen synthesis and inflammatory mediators</td><td>9-50%</td></tr>'
    '<tr><td>Interferon</td><td>Reduce fibroblast production of glycosaminoglycans, increase collagenase</td><td>54%</td></tr>'
    '<tr><td>5-Fluorouracil</td><td>Inhibits fibroblast proliferation</td><td>19%</td></tr>'
    '<tr><td>Cryotherapy</td><td>Modifies collagen synthesis and fibroblast differentiation</td><td>50-80% obtain volume reduction</td></tr>'
    '<tr><td>Excision</td><td>Removal of abnormal tissue</td><td>50-100%</td></tr>'
    '<tr><td>Radiation</td><td>Inhibition of angiogenesis and fibroblasts</td><td>2-33%</td></tr></table>')

TBL_COMPARE = ('<b>Table 21.3. Diagnostic criteria distinguishing hypertrophic scars from keloids.</b><br>' + TB +
    '<tr><th></th><th>Hypertrophic scar</th><th>Keloid</th></tr>'
    '<tr><td>Borders</td><td>Remain within the boundaries of the wound</td><td>Grow beyond the wound borders</td></tr>'
    '<tr><td>Size</td><td>Rarely more than 1 cm thick or wide</td><td>Variable; growth may be widespread, vertical, or both</td></tr>'
    '<tr><td>Contracture</td><td>Form scar contractures</td><td>No contractures</td></tr>'
    '<tr><td>Symptoms</td><td>Less pruritic and painful</td><td>Pruritic and painful</td></tr>'
    '<tr><td>Trigger</td><td>Occur after injury only</td><td>Spontaneous appearance without skin injury possible</td></tr>'
    '<tr><td>Time course</td><td>Arise within 4 weeks, grow intensely for several months, then often regress within 1 year</td>'
    '<td>Appear several months after the initial scar, then proliferate indefinitely</td></tr>'
    '<tr><td>Site</td><td>Points of excessive tensile force: across joints, sternum, neck, palm, soles</td>'
    '<td>Chest, shoulders, trunk, back of neck, earlobes; rarely palms or soles</td></tr>'
    '<tr><td>Regression</td><td>Regress spontaneously</td><td>Do not regress spontaneously</td></tr>'
    '<tr><td>Collagen</td><td>Fine, thin fibers oriented parallel to the epidermis</td>'
    '<td>Large, thick, closely packed fibrils</td></tr>'
    '<tr><td>Fibroblasts</td><td>Nodules with increased fibroblast density</td>'
    '<td>Increased density at enlarging borders, acellular center</td></tr>'
    '<tr><td>Myofibroblasts</td><td>Alpha-smooth-muscle-actin-expressing myofibroblasts typical</td>'
    '<td>Lack alpha-smooth-muscle-actin-expressing myofibroblasts</td></tr></table>')

TBL_COLLAGEN = ('<b>Table 1. Type I to type III collagen ratio by tissue.</b><br>' + TB +
    '<tr><th>Tissue</th><th>Type I:type III ratio</th></tr>'
    '<tr><td>Normal scar</td><td>3.5:1</td></tr>'
    '<tr><td>Hypertrophic scar</td><td>2:1</td></tr>'
    '<tr><td>Keloid</td><td>18:1</td></tr></table>')

TBL_KELOID_RECUR = ('<b>Table 18.3. Keloid recurrence by treatment strategy.</b><br>' + TB +
    '<tr><th>Strategy</th><th>Recurrence rate</th></tr>'
    '<tr><td>Surgical excision alone</td><td>50-80%</td></tr>'
    '<tr><td>Excision plus steroid injection</td><td>40-50%</td></tr>'
    '<tr><td>Excision plus postoperative radiation therapy</td><td>10-30%</td></tr></table>')

rows = []
def card(text, extra="", mich="", grabb="", janis="", netter="", addl="", tags=""):
    rows.append([guid(), "!Plastic Surgery", "!Plastic Surgery", text, extra,
                 "", "", mich, grabb, janis, netter, addl, "", "", tags])

C = lambda *t: " ".join(t)

# ================================================================ 1. DEFINITIONS AND SPECTRUM
card("Excess scarring presents along a spectrum from {{c1::hypertrophic scarring}}, confined to the scar boundaries, to {{c2::keloids}}, which extend beyond the original wound.",
     "Grabb: a keloid in some cases essentially behaves like a benign skin tumor.",
     grabb="The clinical presentation of excess scarring is along a spectrum from hypertrophic scarring, where excess scarring is confined to the boundaries of the scar, to keloids, where the scarring extends beyond the original wound, in some cases essentially behaving like a benign skin tumor. [Grabb Ch. 3]<br>" + FIG31,
     tags=C(G3, J18))

card("Grabb describes a keloid as in some cases essentially behaving like a {{c1::benign skin tumor}}.",
     grabb="Keloids, where the scarring extends beyond the original wound, in some cases essentially behaving like a benign skin tumor. [Grabb Ch. 3]<br>" + FIG31,
     tags=C(G3))

card("Postsurgical hypertrophic scarring has been estimated to occur at rates as high as {{c1::40% to 70%}}, with even higher rates after {{c2::burn}} wounds.",
     "[Board recall] The in-service answer for the maximum quoted postsurgical hypertrophic scarring rate is 70%.",
     grabb="Postsurgical hypertrophic scarring has been estimated to happen at rates as high as 40% to 70%, with even higher rates described following burn wounds. [Grabb Ch. 3]",
     tags=C(G3, BR))

card("Excessive scar formation occurs when the mechanisms for {{c1::halting the repair process}} once the wound is fully healed are disrupted.",
     grabb="If mechanisms for halting the repair process once the wound is fully healed are disrupted, excessive scar formation can occur. [Grabb Ch. 3]",
     tags=C(G3))

card("Currently only the {{c1::early gestation fetus}} can heal skin wounds without scar formation.",
     grabb="Although the goal of scarless wound healing has been and continues to be sought after by researchers, currently only the early gestation fetus can heal skin wounds without scar formation. [Grabb Ch. 3]",
     tags=C(G3))

card("The etiologies of scarring listed by Janis are surgery, {{c1::trauma}}, {{c1::burn}}, and {{c1::autoimmune disease}}.",
     janis="Etiology: Surgery. Trauma. Burn. Autoimmune disease. [Janis Ch. 18]",
     tags=C(G3, J18))

# ================================================================ 2. HYPERTROPHIC SCAR vs KELOID - HISTOLOGY / BEHAVIOR
card("Hypertrophic scars are common on the {{c1::knees}}, {{c1::ankles}}, and areas of {{c2::high tension}}.",
     janis="Hypertrophic scar: common on knees, ankles, areas of high tension. Well-organized collagen fibers, with myofibroblasts. [Janis Ch. 18]",
     tags=C(G3, J18))

card("Keloids are common on the {{c1::chest}}, {{c1::earlobes}}, and {{c1::upper arms}}.",
     "Review of PRS adds shoulders, trunk, and back of the neck; keloids rarely occur on the palms or soles.<br>" + TBL_COMPARE,
     janis="Keloid: common in chest, earlobes, upper arms. Disorganized, hypocellular, thick collagen fibers; no myofibroblasts. [Janis Ch. 18]",
     tags=C(G3, J18, RP21))

card("Hypertrophic scars have {{c1::well-organized}} collagen fibers, whereas keloids have {{c2::disorganized}}, hypocellular, thick collagen fibers.",
     janis="Hypertrophic scar: well-organized collagen fibers, with myofibroblasts. Keloid: disorganized, hypocellular, thick collagen fibers; no myofibroblasts. [Janis Ch. 18]",
     mich="Hypertrophic scar: cigar-shaped nodules of blood vessels, fibroblasts, and collagen fibers arranged parallel to the epidermis. Keloid: thick and large collagen fibers haphazardly packed closely together. [Michigan Ch. 1]",
     tags=C(G3, J18, M1))

card("Under standard light microscopy, hypertrophic scar and keloid are {{c1::indistinguishable}}.",
     "The distinction is made clinically, by whether the scar crosses the original wound border.<br>[Board recall] Both are raised, erythematous, and often pruritic.",
     mich="Histologic characteristics (under standard light microscopy, hypertrophic scar and keloid are indistinguishable). [Michigan Ch. 1]",
     tags=C(G3, M1, BR))

card("Normal skin collagen has a {{c1::basket-like woven}} pattern, whereas hypertrophic scar collagen is arranged {{c2::parallel}} to the epidermis along tension lines.",
     mich="Cigar-shaped nodules of blood vessels, fibroblasts, and collagen fibers that are arranged parallel to epidermis and oriented along tension lines (normal skin: the basket-like woven pattern of collagen fibers). [Michigan Ch. 1]",
     tags=C(G3, M1))

card("Michigan describes the histologic hallmark of hypertrophic scar as {{c1::cigar-shaped nodules}} of blood vessels, fibroblasts, and collagen fibers.",
     mich="Cigar-shaped nodules of blood vessels, fibroblasts, and collagen fibers that are arranged parallel to epidermis and oriented along tension lines. [Michigan Ch. 1]",
     tags=C(G3, M1))

card("The type I to type III collagen ratio is {{c1::3.5:1}} in normal scar, {{c2::2:1}} in hypertrophic scar, and {{c3::18:1}} in keloid.",
     "[GRABB: not stated; MICHIGAN: normal scar 3.5:1, hypertrophic scar 2:1, keloid 18:1; Hoppe in-service review: normal skin 4:1, scar 2:1]<br>"
     "[VERIFY: sources conflict on the direction of the keloid collagen shift. Michigan and two in-service rationales state keloids have relatively MORE type I collagen; one in-service rationale (Wound healing slide 85) states keloids have EXCESS type III collagen with a decreased I:III ratio. Michigan's numbers are used here.]<br>" + TBL_COLLAGEN,
     mich="Hypertrophic scar: lower ratio of type I:type III collagen (2:1). (Type I:type III collagen ratio is 3.5:1 in normal scars.) Keloid: much higher ratio of type I:type III collagen (18:1). [Michigan Ch. 1]<br>" + TBL_COLLAGEN,
     tags=C(G3, M1, NR, BR))

card("Hypertrophic scars contain {{c1::alpha-smooth muscle actin}}-producing myofibroblasts, which are {{c2::not}} present in keloids.",
     "This is the single most reliable histologic discriminator cited across Michigan, Janis, and Review of PRS.",
     mich="Presence of alpha-smooth muscle actin producing myofibroblasts (not present in keloids). [Michigan Ch. 1]",
     tags=C(G3, M1, BR))

card("Keloids show {{c1::increased}} fibroblast proliferation and {{c2::decreased}} density of blood vessels compared with hypertrophic scars.",
     "[Board recall] Increased fibroblast DENSITY occurs in both and cannot be used to differentiate them; it is the proliferation RATE that is higher in keloids.",
     mich="Increased fibroblast proliferation. Absence of myofibroblasts and decreased density of blood vessels in comparison to hypertrophic scars. [Michigan Ch. 1]",
     tags=C(G3, M1, BR))

card("Keloids show {{c1::decreased}} expression of matrix metalloproteinases (MMPs), which normally degrade extracellular matrix.",
     mich="Decreased expression of MMPs (that degrade ECM). [Michigan Ch. 1]",
     tags=C(G3, M1))

card("Keloids contain {{c1::increased}} levels of adenosine triphosphate (ATP).",
     mich="Increased levels of adenosine triphosphate within keloid. [Michigan Ch. 1]",
     tags=C(G3, M1))

card("Both hypertrophic scars and keloids show higher collagen synthesis driven by upregulated fibrogenic cytokines: {{c1::TGF-beta}} isoforms, {{c1::PDGF}}, and {{c1::IGF-1}}.",
     mich="Upregulated fibrogenic cytokines (TGF-beta isoforms, PDGF, and insulin-like growth factor 1 [IGF-1]) lead to higher levels of collagen synthesis. [Michigan Ch. 1]",
     tags=C(G3, M1))

card("Keloid fibroblasts have an {{c1::increased number of receptors}} for fibrogenic cytokines, further raising collagen synthesis above that of hypertrophic scars.",
     mich="Higher level of collagen synthesis compared with hypertrophic scars due to upregulated fibrogenic cytokines and increased number of receptors for these cytokines within keloidal fibroblasts. [Michigan Ch. 1]",
     tags=C(G3, M1))

card("The word keloid derives from the Greek {{c1::chele}}, meaning crab's claw.",
     janis="Derived from Greek chele, or crab's claw. [Janis Ch. 1]",
     tags=C(G3, J1))

card("Keloids are only seen in {{c1::humans}} and are rare in {{c2::newborns}} and the {{c2::elderly}}.",
     janis="Only seen in humans; rare in newborns or elderly. [Janis Ch. 1]",
     tags=C(G3, J1))

card("Keloids are {{c1::less}} common than hypertrophic scars and may occur with {{c2::deep}} injuries.",
     janis="May occur with deep injuries (less common than HTS). [Janis Ch. 1]",
     tags=C(G3, J1))

card("Keloid growth increases during {{c1::puberty}} and {{c1::pregnancy}}, and keloids soften and flatten in {{c2::postmenopausal}} women.",
     "Michigan: age at peak incidence is just after puberty.",
     mich="Hormones (keloids worsen during puberty and pregnancy; postmenopausal women experience softening and flattening of keloids). [Michigan Ch. 1]",
     janis="Genetic and endocrine influences (increased growth in puberty and pregnancy). [Janis Ch. 1]",
     tags=C(G3, M1, J1))

card("The major etiologic factors for keloid formation are {{c1::darker skin tone}} and {{c1::genetic predisposition}}.",
     mich="Etiology, major factors: darker skin tone; genetic predisposition. [Michigan Ch. 1]",
     tags=C(G3, M1))

card("The major etiologic factors for hypertrophic scar are the {{c1::amount and depth of trauma}}, {{c1::inflammation or infection}}, and a wound open longer than {{c2::21 days}}.",
     "All three are most commonly encountered with burns.",
     mich="Major factors: amount and depth of trauma (most commonly with burns); inflammation, infection; prolonged open wound (>21 days, most commonly with burns). [Michigan Ch. 1]",
     tags=C(G3, M1))

card("Contributing factors for hypertrophic scarring are areas of {{c1::tension}} and {{c1::darker skin tone}}.",
     mich="Contributing factors: areas of tension; darker skin tone. [Michigan Ch. 1]",
     tags=C(G3, M1))

# --- natural history
card("A hypertrophic scar becomes apparent about {{c1::6 to 8 weeks}} after injury and worsens over {{c2::6 months}}.",
     mich="Natural history: becomes apparent at ~6 to 8 weeks after injury; worsens over 6 months. [Michigan Ch. 1]",
     tags=C(G3, M1, BR))

card("A hypertrophic scar may take {{c1::1 to 2 years}} to mature, becoming less red, less tender, and less pruritic.",
     mich="May take 1 to 2 years to mature (scar will become less red, less tender, and less pruritic). [Michigan Ch. 1]",
     tags=C(G3, M1))

card("A hypertrophic scar {{c1::may}} regress somewhat without any intervention, whereas a keloid evolves {{c2::without}} significant regression or a quiescent phase.",
     "[Board recall] Initial management of a hypertrophic scar is observation to about 6 months because regression is likely.",
     mich="Hypertrophic scar: may regress somewhat without any intervention at all. Keloid natural history: evolves over time without a significant regression or quiescent phase. [Michigan Ch. 1]",
     tags=C(G3, M1, BR))

card("Hypertrophic scars recur {{c1::earlier}} in the postoperative period than keloids, which recur {{c2::late}}, sometimes after several years.",
     "In-service stem: recurrence after resection, growth beyond the original border, late recurrence after several years, and continued growth without regression all support a keloid rather than a hypertrophic scar.",
     addl="Source: ASPS in-service self-assessment rationale, Wound healing item (recurrent chest keloid).",
     tags=C(G3, BR))

card("Keloids may appear {{c1::spontaneously}} without skin injury, whereas hypertrophic scars occur only after {{c2::injury}}.",
     TBL_COMPARE,
     tags=C(G3, RP21))

card("Hypertrophic scars {{c1::form}} scar contractures, whereas keloids {{c2::do not}} form contractures.",
     "[GRABB: hypertrophic scarring over joints can lead to joint contractures; REVIEW OF PRS Table 21.3: keloids form no contractures]<br>" + TBL_COMPARE,
     tags=C(G3, RP21, BR))

card("Hypertrophic scars are rarely more than {{c1::1 cm}} in thickness or width.",
     TBL_COMPARE,
     tags=C(G3, RP21))

card("Widened scars result from wound tension {{c1::perpendicular}} to the wound and mobility during the {{c2::maturation}} phase.",
     janis="Widened scars: wide and depressed from wound tension perpendicular to wound and mobility during maturation phase. [Janis Ch. 1]",
     tags=C(G3, J1))

card("The back and the legs are especially prone to scar {{c1::widening}} over time.",
     mich="Scars typically widen over time. Some areas, such as the back or the legs, are especially prone to scar widening. [Michigan Ch. 1]",
     tags=C(G3, M1, BR))

# ================================================================ 3. FETAL WOUND HEALING
card("Fetal wounds in the first and second trimester heal by {{c1::regeneration}}, not scarring, and the new skin is histologically {{c2::identical}} to uninjured skin.",
     janis="During first and second trimester of gestation, fetal wounds heal by regeneration, not scarring. New skin is histologically identical to uninjured skin. [Janis Ch. 18]",
     tags=C(G3, J18))

card("Fetal wound healing is characterized by a high concentration of {{c1::TGF-beta3}} and low concentrations of {{c2::TGF-beta1 and TGF-beta2}}.",
     "Adult wound healing shows the reverse pattern.",
     janis="Fetal wound healing: minimal inflammation; high concentration of TGF-beta3; low concentration of TGF-beta1 and TGF-beta2. [Janis Ch. 18]",
     tags=C(G3, J18, BR))

card("{{c1::TGF-beta1}} and {{c1::TGF-beta2}} increase scar formation, whereas {{c2::TGF-beta3}} decreases scar formation.",
     janis="TGF-beta1 and TGF-beta2 increase scar formation, TGF-beta3 decreases scar formation. [Janis Ch. 18]",
     tags=C(G3, J18, BR))

card("High levels of {{c1::TGF-beta1}} are associated with pathologic and hypertrophic scarring.",
     grabb="High levels of TGF-beta1 are associated with pathologic and hypertrophic scarring. [Grabb Ch. 2]",
     tags=C(G3, G2))

card("Humans seem to lose their scarless healing ability at {{c1::24 weeks}} of gestation.",
     grabb="Humans seem to lose their scarless ability at 24 weeks of gestation. [Grabb Ch. 2]",
     tags=C(G3, G2, BR))

card("Besides the early gestation fetus, wounds also heal without scars in the {{c1::oral mucosa}} of mammals.",
     grabb="In the early gestation fetus and in the oral mucosa of mammals, wounds heal without scars. [Grabb Ch. 2]",
     tags=C(G3, G2))

card("Fetal healing shows a less robust {{c1::inflammatory}} reaction, higher fibroblast activity, and an absence of {{c2::myofibroblasts}}.",
     "The cytokines specifically named as less abundant are IL-6, IL-8, TGF-beta1, and TGF-beta2.",
     grabb="Fetal healing has a less robust inflammatory reaction (cell migration and cytokines such as IL-6, IL-8, TGF-beta1, and TGF-beta2), a higher fibroblast activity (higher ratio of type III to type I collagen and hyaluronic acid), and an absence of myofibroblasts. [Grabb Ch. 2]",
     janis="Potentially scarless healing in first two trimesters. Higher concentrations of type III collagen and hyaluronic acid, no inflammation, no angiogenesis, relative hypoxia. [Janis Ch. 1]",
     tags=C(G3, G2, J1))

card("Healed fetal skin is identical to uninjured tissue, including the skin {{c1::appendages}} such as hair follicles, sebaceous glands, and sweat glands.",
     grabb="Healed fetal skin is identical to uninjured tissue, including for skin appendages (eg, hair follicles, sebaceous glands, and sweat glands). [Grabb Ch. 2]",
     tags=C(G3, G2))

card("Adult scars {{c1::lack}} appendages, have impaired {{c2::reinnervation}} and sensation, and show a different pigmentation.",
     grabb="Scars lack appendages (eg, hair follicles, sebaceous or sweat glands), have impaired reinnervation and sensation, and show a different pigmentation. [Grabb Ch. 2]",
     tags=C(G3, G2))

card("A healing wound has {{c1::20%}} of its initial biomechanical strength at 3 weeks and {{c2::70% to 80%}} at 6 weeks or later.",
     "[GRABB Ch. 2: 20% at 3 weeks, 70-80% at 6 weeks or later; JANIS Ch. 1 key point: peak tensile strength at 42-60 days, 80% of original strength]",
     grabb="Wounds repair into a scar, which has 20% of initial biomechanical strength at 3 weeks and 70% to 80% at 6 weeks or later. [Grabb Ch. 2]",
     tags=C(G3, G2, BR))

card("Remodeling of {{c1::collagen}} defines scar thickness and firmness over time, whereas initial redness fades as surplus {{c2::capillaries}} decrease.",
     grabb="Remodeling of collagen defines scar thickness and firmness over time, whereas initial redness fades away as the surplus capillaries decrease. [Grabb Ch. 2]",
     tags=C(G3, G2))

# ================================================================ 4. SCAR ASSESSMENT SCALES
card("The {{c1::Vancouver Scar Scale}} is a clinician-only assessment of scar pigmentation, pliability, vascularity, and height.",
     janis="Vancouver Scar Scale (VSS): clinician's assessment of scar pigmentation, pliability, vascularity, and height. [Janis Ch. 18]<br>" + TBL_VSS,
     tags=C(G3, J18))

card("The four parameters scored by the Vancouver Scar Scale are {{c1::vascularity}}, {{c1::pigmentation}}, {{c1::pliability}}, and {{c1::height}}.",
     "The maximum total score is 13. Normal skin scores 0.",
     janis=TBL_VSS + "<br>Vancouver Scar Scale total score is 13. [Janis Ch. 18]",
     addl='Landmark: Sullivan T, Smith J, Kermode J, McIver E, Courtemanche DJ. Rating the burn scar. J Burn Care Rehabil. 1990;11(3):256-260. <a href="https://doi.org/10.1097/00004630-199005000-00014">doi</a> (PMID 2373734)',
     tags=C(G3, J18))

card("On the Vancouver Scar Scale, a scar height greater than {{c1::5 mm}} scores the maximum of {{c2::3}} points for height.",
     janis=TBL_VSS,
     tags=C(G3, J18))

card("The maximum possible Vancouver Scar Scale total score is {{c1::13}}.",
     janis=TBL_VSS,
     tags=C(G3, J18))

card("The {{c1::POSAS}} (Patient and Observer Scar Assessment Scale) adds the {{c2::patient's}} own rating of appearance, pliability, pruritus, and pain.",
     "This is the key advantage over the Vancouver Scar Scale, which is clinician-only.",
     janis="Patient and Observer Scar Assessment Scale (POSAS): clinician's assessment of scar appearance and pliability, as well as patient's assessment of scar appearance, pliability, pruritus, and pain. [Janis Ch. 18]",
     addl='Landmark: Draaijers LJ, Tempelman FR, Botman YA, et al. The patient and observer scar assessment scale: a reliable and feasible tool for scar evaluation. Plast Reconstr Surg. 2004;113(7):1960-1965. <a href="https://doi.org/10.1097/01.prs.0000122207.28773.56">doi</a> (PMID 15253184)',
     tags=C(G3, J18, LM))

card("Each POSAS item is scored on a {{c1::1 to 10}} scale, where 1 is like normal skin.",
     janis="POSAS scale scores: 1-10 (1 = like normal skin, 10 = worst scar imaginable). [Janis Ch. 18]",
     tags=C(G3, J18))

card("On POSAS, the {{c1::patient's}} overall opinion of a scar is driven mainly by {{c2::itching}} and thickness.",
     "This finding was described as important and novel in the original validation study.",
     addl='Landmark: Draaijers LJ, et al. Plast Reconstr Surg. 2004;113(7):1960-1965. <a href="https://doi.org/10.1097/01.prs.0000122207.28773.56">doi</a> (PMID 15253184)',
     tags=C(G3, J18, LM))

card("On POSAS, the {{c1::observer's}} overall opinion of a scar is driven by vascularization, thickness, pigmentation, and {{c2::relief}}.",
     addl='Landmark: Draaijers LJ, et al. Plast Reconstr Surg. 2004;113(7):1960-1965. <a href="https://doi.org/10.1097/01.prs.0000122207.28773.56">doi</a> (PMID 15253184)',
     tags=C(G3, J18, LM))

# ================================================================ 5. OPTIMIZING POSTSURGICAL SCARRING - CLINICAL AND SURGICAL
card("Patient factors that impact the likelihood of poor scarring include genetic factors, race, {{c1::age}}, {{c1::body mass index}}, and {{c2::location}} of the surgical wound.",
     grabb="There are a variety of patient factors that can impact the likelihood of poor scarring, including genetic factors, race, age, body mass index, and location of the surgical wound. [Grabb Ch. 3]",
     tags=C(G3))

card("Potentially modifiable systemic risk factors for hypertrophic scarring include {{c1::hypertension}}, inflammation, trauma, burns, bacterial colonization, and infection.",
     grabb="Additional systemic factors increasing the risk of hypertrophic scarring that may potentially be able to be modified include hypertension, inflammation, trauma, burns, bacterial colonization, and infection. [Grabb Ch. 3]",
     tags=C(G3, BR))

card("Factors that lead to a less conspicuous scar include {{c1::older}} age, {{c2::lighter}} colored skin, and a surgical incision rather than a traumatic laceration.",
     mich="Factors that lead to less conspicuous scars: older age; lighter colored skin; surgical incision as opposed to traumatic laceration. [Michigan Ch. 1]",
     tags=C(G3, M1))

card("Scars should be placed within {{c1::relaxed skin tension lines}} both to camouflage the scar and to reduce tension on the healing incision.",
     grabb="Placing scars within relaxed skin tension lines is also helpful, both to better camouflage scars and also to reduce tension on the healing incisions and hopefully lead to thinner scars. [Grabb Ch. 3]",
     mich="Placement of incision or laceration within (parallel to) relaxed skin tension line. [Michigan Ch. 1]",
     tags=C(G3, M1))

card("Good sites for scar placement include natural {{c1::creases}} and transitions such as the edge of the {{c2::areola}} or the border of hair-bearing skin.",
     grabb="This includes thoughtful scar placement, including placing scars in natural creases and at sites of transitions such as the edge of the areola or at the border of hair-bearing skin. [Grabb Ch. 3]",
     tags=C(G3))

card("Careful reapproximation of the {{c1::subcutaneous}} and {{c1::fascial}} layers minimizes tension on the {{c2::dermis}} and allows better skin closure.",
     grabb="Careful reapproximation of the deeper aspects of surgical wounds such as the subcutaneous and fascial layers can help to minimize the tension on the dermis and allow for better skin closure. [Grabb Ch. 3]",
     tags=C(G3))

card("Wound edge {{c1::eversion}} results in flatter, finer scars than planar closure.",
     janis="Wound edge eversion results in flatter, finer scars than planar closure. [Janis Ch. 18]",
     mich="Optimal surgical technique (eg, atraumatic manipulation, skin edge eversion, and removal of suture in 5 to 7 days on face). [Michigan Ch. 1]",
     tags=C(G3, J18, M1, BR))

card("On the face, sutures should be removed in {{c1::5 to 7 days}} as part of optimal technique for an inconspicuous scar.",
     mich="Optimal surgical technique (eg, atraumatic manipulation, skin edge eversion, and removal of suture in 5 to 7 days on face). [Michigan Ch. 1]",
     tags=C(G3, M1))

card("A prophylactic {{c1::Z-plasty}} may be warranted in high-risk patients with incisions in high-tension areas such as across {{c2::joints}}.",
     grabb="Consideration for prophylactic Z-plasty in patients at higher risk with incisions in high-tension areas such as across joints may also be warranted in some clinical scenarios. [Grabb Ch. 3]",
     tags=C(G3))

card("Techniques that decrease {{c1::tension}} on the closure result in fewer hypertrophic scars.",
     janis="Techniques to decrease tension on the closure result in fewer hypertrophic scars. [Janis Ch. 18]",
     tags=C(G3, J18))

card("A visible scar is the normal endpoint for all {{c1::full-thickness}} skin injuries.",
     mich="Visible scar is the normal endpoint for all full-thickness skin injuries. [Michigan Ch. 1]",
     tags=C(G3, M1))

card("Before considering scar revision, at least {{c1::1 year}} should pass to allow complete scar remodeling.",
     mich="Prior to considering scar revision, at least 1 year should pass to allow for complete scar remodeling. [Michigan Ch. 1]",
     tags=C(G3, M1, BR))

# ================================================================ 6. POSTOPERATIVE MANAGEMENT - MASSAGE
card("The three mainstays of postoperative scar management named by Grabb are scar {{c1::massage}}, {{c1::silicone gel}}, and {{c1::compression/pressure dressings}}.",
     grabb="Active strategies for optimizing scarring are primarily related to postoperative dressings and scar management, with the mainstays of therapy typically described as scar massage, silicone gel, and compression/pressure dressings. [Grabb Ch. 3]",
     tags=C(G3, BR))

card("Scar massage is thought to work by increasing {{c1::blood flow}}, releasing tissue directly, and inducing {{c2::mechanotransduction}} that aids scar remodeling.",
     grabb="The basic concept being that applying mechanical forces to the skin may increase blood flow, release tissue directly, and induce mechanotransduction that can help with scar remodeling. [Grabb Ch. 3]",
     tags=C(G3))

card("Janis attributes the mechanism of scar massage to {{c1::cyclical pressure}} causing fibroblast {{c2::apoptosis}}.",
     janis="Scar massage mechanism: cyclical pressure causing fibroblast apoptosis. [Janis Ch. 18]",
     tags=C(G3, J18))

card("Clinical results of scar massage include reduced scar {{c1::tethering}}, better scar mobility, improved {{c2::pigmentation}}, and thinner scars.",
     grabb="The clinical results include reduced tethering of scars and better scar mobility/less tightness, improvement in pigmentation, and thinner scars. [Grabb Ch. 3]",
     tags=C(G3))

card("Physical scar massage improves pain, pigmentation, {{c1::pliability}}, thickness, surface area, and {{c1::pruritus}} compared with controls.",
     "Grabb notes concern for bias and heterogeneity across the studies, but the direction of benefit is consistent.",
     grabb="Physical scar massage has been shown consistently to lead to significantly improved outcomes compared to controls across scar parameters, including pain, pigmentation, pliability, thickness, surface area, and pruritus. [Grabb Ch. 3]",
     tags=C(G3))

card("Janis recommends aggressive patient-performed scar massage several times a day starting {{c1::2 weeks}} postoperatively.",
     janis="TIP: Aggressive scar massage several times a day by the patient starting 2 weeks postoperatively is very effective at improving scar pliability and appearance. [Janis Ch. 18]",
     tags=C(G3, J18))

# ================================================================ 7. SILICONE
card("The medical form of silicone used for scars is {{c1::polydimethylsiloxane}}.",
     janis="Medical form used for scars is polydimethylsiloxane. Can be a sheet or a gel. [Janis Ch. 18]",
     tags=C(G3, J18, BR))

card("Janis directs that silicone application start {{c1::1 to 2 weeks}} after surgery and continue for at least {{c2::3 months}}.",
     "[JANIS Ch. 18: start 1-2 weeks postop, continue at least 3 months; JANIS Ch. 1: start as soon as epithelialization is complete, continue at least 1 month; MICHIGAN: at least 12 hours/day for at least 3 months]",
     janis="Start application 1 to 2 weeks after surgery, and continue for at least 3 months. [Janis Ch. 18]",
     mich="Require application of at least 12 hours/day for at least 3 months to be effective. [Michigan Ch. 1]",
     tags=C(G3, J18, M1, NR))

card("Michigan states silicone sheeting requires application of at least {{c1::12 hours}} per day for at least {{c2::3 months}} to be effective.",
     mich="Silicone sheeting and topical silicone gel: require application of at least 12 hours/day for at least 3 months to be effective. [Michigan Ch. 1]",
     tags=C(G3, M1, BR))

card("Grabb attributes silicone's benefit to reduced {{c1::collagen production}} and growth factor regulation through {{c2::occlusion}} and hydration of the stratum corneum.",
     grabb="The primary mechanisms of action for silicone in improving scarring have been reported as reduction in collagen production and regulation of wound healing growth factors through the occlusion of the scar site and hydration of the stratum corneum. [Grabb Ch. 3]",
     tags=C(G3))

card("Janis lists three possible silicone mechanisms: scar {{c1::hydration}} and occlusion, scar {{c1::warming}} increasing collagenase, and a static {{c1::negative charge}} polarizing tissue.",
     janis="Possible mechanisms of action: scar hydration and occlusion leading to decreased fibroblast activity; scar warming leading to increased collagenase activity; application of a static negative charge leading to tissue polarization. [Janis Ch. 18]",
     tags=C(G3, J18))

card("Silicone {{c1::gel}} is more versatile for widespread application, while silicone {{c2::sheeting}} may add a mechanical benefit by offloading tension.",
     grabb="Silicone gel is typically used either in gel form or in sheets, with the gel thought to be more versatile with regard to more widespread application throughout the body, though there may be an additional mechanical benefit of the sheeting, particularly if tension can be offloaded during healing. [Grabb Ch. 3]",
     tags=C(G3))

card("Randomized data show silicone products improve scar {{c1::pigmentation}}, {{c1::height}}, and {{c1::pliability}}, with similar results for gel or sheets.",
     grabb="Randomized controlled trial data have also shown improved pigmentation, scar height, and pliability with routine use of silicone products in all patients following various surgical procedures, with similar improvements seen for silicone gel or sheets. [Grabb Ch. 3]",
     tags=C(G3))

card("Silicone is proven to {{c1::decrease}} the formation of hypertrophic scar after surgery and to {{c2::improve}} established hypertrophic scars.",
     janis="Proven to decrease the formation of hypertrophic scar after surgery. Proven to improve established hypertrophic scars. [Janis Ch. 18]",
     tags=C(G3, J18))

card("Among topical scar treatments, only {{c1::silicone}}, {{c1::sunscreen}}, and {{c1::pressure}} have evidence for effectiveness.",
     "Janis key point. The evidence for onion extract is weak; there is no evidence for vitamin E.",
     janis="Among topical treatments, only silicone, sunscreen, and pressure have evidence for effectiveness. The evidence for onion extract is weak. There is no evidence for vitamin E. [Janis Ch. 18]",
     tags=C(G3, J18, BR))

# ================================================================ 8. PRESSURE
card("Pressure therapy is thought to be most effective in the management of patients with {{c1::burn}} injuries.",
     grabb="Pressure therapy has been used to optimize scar outcomes and prevent hypertrophic scarring for many years and is thought to be highly effective, particularly in the management of patients with burn injuries. [Grabb Ch. 3]",
     tags=C(G3))

card("Pressure is applied {{c1::continuously}} once the wound is healed enough to tolerate compression and {{c2::shear}} forces.",
     grabb="Pressure is applied continuously once the wound is healed sufficiently to tolerate compression and shear forces and can be achieved through custom-fitted pressure garments or other types of compression bandages. [Grabb Ch. 3]",
     tags=C(G3))

card("Effective pressure therapy requires a compression of {{c1::24 to 30 mmHg}}.",
     "[Board recall] This exact number is a repeated in-service item.",
     mich="Compression of 24 to 30 mmHg to be effective. [Michigan Ch. 1]",
     tags=C(G3, M1, RP21, BR))

card("Pressure garments act by inducing local tissue {{c1::hypoxia}}, reducing fibroblast proliferation and {{c2::collagen synthesis}}.",
     mich="Pressure garments: induces local tissue hypoxia, reduces fibroblast proliferation and collagen synthesis. [Michigan Ch. 1]",
     tags=C(G3, M1, RP21, BR))

card("Grabb's hypothesized pressure mechanisms are realignment of {{c1::collagen fibers}}, reduction of collagen nodules, diminished fibrotic activity, and reduced {{c2::edema}}.",
     grabb="Some hypotheses include realignment of collagen fibers and reduction of collagen nodules, diminished fibrotic activity, and reduced edema, all of which can improve scar thickness and pigmentation as well as scar-related symptoms such as pain or pruritus. [Grabb Ch. 3]",
     tags=C(G3))

card("Pressure therapy requires {{c1::24-hour}} patient compliance.",
     janis="Pressure garments: used to reduce scar hypertrophy after burns. Also used to reduce keloid recurrence, mostly on earlobes. Requires 24-hour compliance by the patient. [Janis Ch. 18]",
     tags=C(G3, J18))

card("Pressure garments are used to reduce keloid recurrence mostly on the {{c1::earlobes}}.",
     janis="Also used to reduce keloid recurrence, mostly on earlobes. [Janis Ch. 18]",
     mich="Pressure devices (eg, pressure clip for earlobe). [Michigan Ch. 1]",
     tags=C(G3, J18, M1))

card("Review of PRS states pressure therapy for keloids requires ongoing treatment for {{c1::3 to 10 months}}, which may not be acceptable to patients.",
     "Review of PRS Ch. 21.",
     tags=C(G3, RP21))

# ================================================================ 9. OTHER TOPICALS
card("The active ingredient of onion extract scar gel is {{c1::quercetin}}.",
     janis="Onion extract (quercetin): main active ingredient in Mederma. [Janis Ch. 18]",
     tags=C(G3, J18, BR))

card("Onion extract inhibits fibroblast proliferation, inhibits {{c1::histamine}}, upregulates {{c2::matrix metalloproteinase-1}}, and improves collagen organization.",
     "Evidence on clinical effectiveness is mixed; Michigan reports no improvement in erythema, hypertrophy, or overall cosmetic appearance.",
     janis="Inhibits fibroblast proliferation, inhibits histamine, upregulates matrix metalloproteinase-1, improves collagen organization. Evidence on clinical effectiveness in hypertrophic scar prevention and scar improvement is mixed. [Janis Ch. 18]",
     mich="Topical onion extract (Mederma) has not shown improvement in scar erythema, hypertrophy, or overall cosmetic appearance. [Michigan Ch. 1]",
     tags=C(G3, J18, M1))

card("Vitamin E causes mild inhibition of {{c1::collagen synthesis}}, but most studies show {{c2::no efficacy}} in scar improvement.",
     "Janis Ch. 1 adds that topical vitamin E may cause contact dermatitis.",
     janis="Vitamin E: causes mild inhibition of collagen synthesis. Most studies show no efficacy in scar improvement. [Janis Ch. 18]",
     mich="Improvement with topical vitamin E is not supported - may cause contact dermatitis. [Michigan Ch. 1]",
     tags=C(G3, J18, M1, BR))

card("Ultraviolet exposure of {{c1::immature}} scars leads to {{c2::hyperpigmentation}}.",
     janis="Ultraviolet exposure of immature scars leads to hyperpigmentation. [Janis Ch. 18]",
     tags=C(G3, J18))

card("Janis advises sunscreen on a healing scar starting {{c1::2 to 3 weeks}} postoperatively and continuing for {{c2::18 months}}.",
     janis="Scar should be physically protected from the sun with clothing. Sunscreen should be used starting 2 to 3 weeks postoperatively for 18 months. [Janis Ch. 18]",
     tags=C(G3, J18, BR))

# ================================================================ 10. CORTICOSTEROIDS
card("Corticosteroids treat pathologic scars by decreasing {{c1::fibroblast proliferation}}, reducing {{c1::collagen synthesis}}, and suppressing {{c2::inflammatory markers}}.",
     grabb="Corticosteroids can be used to treat hypertrophic scarring and keloids by decreasing fibroblast proliferation, reducing collagen synthesis, and suppressing inflammatory markers. [Grabb Ch. 3]",
     tags=C(G3))

card("Janis states corticosteroids inactivate {{c1::TGF-beta1}}, leading to {{c2::collagenase}} activation.",
     janis="Corticosteroids: inactivate TGF-beta1, leading to collagenase activation. [Janis Ch. 18]",
     tags=C(G3, J18))

card("{{c1::Triamcinolone acetonide}} is the typical steroid for intralesional scar injection, at concentrations of {{c2::10 to 40 mg/mL}}.",
     grabb="Triamcinolone acetonide is the typical steroid used for injections at concentrations of 10 to 40 mg/mL. [Grabb Ch. 3]",
     tags=C(G3, BR))

card("Intralesional triamcinolone injections are usually given every {{c1::4 to 6 weeks}} and repeated serially over the course of up to {{c2::6 months}}.",
     grabb="With injections usually occurring every 4 to 6 weeks and repeated serially as needed over the course of up to 6 months. [Grabb Ch. 3]",
     tags=C(G3, BR))

card("Response to intralesional steroid is reported in {{c1::50% to 100%}} of patients at 1 year, with recurrence in {{c2::33% to 50%}} after 5 years.",
     grabb="Response to treatment has been reported in 50% to 100% of patients at 1 year, with recurrence in 33% to 50% of patients after 5 years. [Grabb Ch. 3]",
     tags=C(G3))

card("Side effects of intralesional steroid injection include {{c1::pigment changes}}, soft-tissue {{c1::atrophy}}, {{c1::necrosis}}, and {{c1::telangiectasias}}.",
     grabb="There are some potentially significant side effects from intralesional steroid injections including pigment changes, soft-tissue atrophy, necrosis, and telangiectasias that should be discussed comprehensively with patients prior to initiating injections. [Grabb Ch. 3]",
     mich="Potential risks include subcutaneous atrophy, telangiectasia, and pigment changes. [Michigan Ch. 1]",
     tags=C(G3, M1, BR))

card("Corticosteroid injection can lead to {{c1::depigmentation}} in dark-skinned patients.",
     janis="Corticosteroids: can lead to depigmentation in dark-skinned patients. [Janis Ch. 18]",
     tags=C(G3, J18))

card("Michigan directs that if silicone sheeting is unsuccessful for a hypertrophic scar, {{c1::corticosteroid injection}} may be used next.",
     mich="If silicone sheeting is unsuccessful, corticosteroid injections may be used. [Michigan Ch. 1]",
     tags=C(G3, M1))

# ================================================================ 11. OTHER INJECTABLES
card("{{c1::5-Fluorouracil}} treats pathologic scars by inhibiting {{c2::fibroblast proliferation}}.",
     "Adverse effects are skin ulceration and pain. Review of PRS notes 5-FU carries a lower risk of hypopigmentation than steroid.",
     janis="5-Fluorouracil: inhibits fibroblast proliferation. Effective in the treatment of hypertrophic scars and keloids. Can lead to skin ulceration and pain. [Janis Ch. 18]",
     tags=C(G3, J18, BR))

card("{{c1::Bleomycin}} treats pathologic scars by causing DNA damage that leads to fibroblast {{c2::apoptosis}}.",
     janis="Bleomycin: causes DNA damage, leading to fibroblast apoptosis. Excessively high doses can lead to skin and pulmonary fibrosis. [Janis Ch. 18]",
     tags=C(G3, J18))

card("Excessively high doses of intralesional bleomycin can lead to {{c1::skin}} and {{c1::pulmonary}} fibrosis.",
     janis="Excessively high doses can lead to skin and pulmonary fibrosis. [Janis Ch. 18]",
     tags=C(G3, J18))

card("Janis names {{c1::bleomycin}} as a good option for pathologic scars in dark-skinned patients at risk for {{c2::depigmentation}} with steroids.",
     janis="TIP: Bleomycin is a good option for hypertrophic scars and keloids in dark patients at risk for depigmentation with steroids. [Janis Ch. 18]",
     tags=C(G3, J18, BR))

card("Anti-TGF-beta1 antibodies and recombinant TGF-beta3 are effective in {{c1::animal}} models but have {{c2::not}} been shown effective in humans.",
     janis="Anti-TGF-beta1 antibodies: effective in animal models; not shown to be effective in humans. Human recombinant TGF-beta3: effective in animal models; not shown to be effective in humans. [Janis Ch. 18]",
     tags=C(G3, J18, BR))

card("{{c1::Interferon}} reduces fibroblast production of glycosaminoglycans and increases {{c2::collagenase}}, with a reported keloid recurrence rate of 54%.",
     janis=TBL_KELOID_TX + "<br>Interferon reduces fibroblast production of glycosaminoglycans and increases collagenase. [Janis Ch. 1]",
     tags=C(G3, J1))

card("{{c1::Cryotherapy}} modifies collagen synthesis and fibroblast differentiation; {{c2::50% to 80%}} of keloids obtain volume reduction.",
     janis=TBL_KELOID_TX,
     tags=C(G3, J1))

card("Fat grafts improve depressed scars volumetrically and also induce {{c1::neoangiogenesis}}, likely through {{c2::adipose-derived stem cells}}.",
     janis="Fat grafts have volumetric effect on depressed scars, but also induce neoangiogenesis, likely through adipose-derived stem cells (ADSCs). Fat grafts and ADSCs have been shown to improve scar pliability, including in radiated fields. [Janis Ch. 18]",
     tags=C(G3, J18))

card("In-service data show intralesional {{c1::5-fluorouracil}} plus triamcinolone is superior to triamcinolone alone for hypertrophic scars.",
     "The trial regimen was 4 mg triamcinolone and 45 mg 5-fluorouracil once weekly for 8 weeks, measured by POSAS.",
     addl="Source: ASPS in-service self-assessment rationale, Skin lesions item (hypertrophic scar injectables).",
     tags=C(G3, BR))

card("In a randomized trial, {{c1::verapamil}} was shown to be {{c2::inferior}} to intralesional triamcinolone for hypertrophic scars.",
     "Oral methotrexate has shown promise for preventing keloid recurrence after excision, but no definitive randomized data exist. Tamoxifen and diphenhydramine have mechanistic interest only.",
     addl="Source: ASPS in-service self-assessment rationale, Skin lesions item.",
     tags=C(G3, BR))

# ================================================================ 12. LASER
card("The laser chromophore targeted when treating scar {{c1::erythema}} is {{c2::oxyhemoglobin}}.",
     janis="SCARS. Target: oxyhemoglobin. [Janis Ch. 11]",
     tags=C(G3, J11, G21, BR))

card("Pulsed dye laser reduces the {{c1::erythematous}} appearance of hypertrophic scars and keloids.",
     grabb="Ablative fractional lasers (CO2 or Er:YAG) soften scars and reduce the degree of hypertrophy, while PDL can be used to reduce the erythematous appearance of hypertrophic scars and keloids. [Grabb Ch. 21]<br>" + FIG217,
     tags=C(G3, G21, BR))

card("Ablative fractional lasers ({{c1::CO2}} or {{c1::Er:YAG}}) soften scars and reduce the degree of {{c2::hypertrophy}}.",
     grabb="Specifically, ablative fractional lasers (CO2 or Er:YAG) soften scars and reduce the degree of hypertrophy. [Grabb Ch. 21]<br>" + FIG217,
     tags=C(G3, G21))

card("Laser treatment of scar causes coagulation {{c1::necrosis}} and decreases the number and proliferation of {{c2::fibroblasts}}.",
     janis="Effects: causes coagulation necrosis; decreases number and proliferation of fibroblasts; increases MMP-13 (collagenase-3) activity; decreases collagen III deposition. [Janis Ch. 11]",
     tags=C(G3, J11))

card("Laser treatment of scar increases {{c1::MMP-13}} (collagenase-3) activity and decreases {{c2::collagen III}} deposition.",
     janis="Increases MMP-13 (collagenase-3) activity; decreases collagen III deposition. [Janis Ch. 11]",
     tags=C(G3, J11))

card("The most likely mechanism of pulsed dye laser on scars is scar {{c1::hypoxia}} from destruction of small blood vessels, which decreases {{c2::fibroblast activity}}.",
     janis="Pulsed dye laser (PDL): most likely mechanism is scar hypoxia due to destruction of small blood vessels; scar hypoxia leads to decreased fibroblast activity. [Janis Ch. 18]",
     tags=C(G3, J18, BR))

card("Pulsed dye laser is effective for {{c1::established}} hypertrophic scars but shows {{c2::mixed}} results for preventing hypertrophic scars when used early after surgery.",
     janis="Studies on the use of PDL early after surgery have shown mixed results in the prevention of hypertrophic scars. PDL has been shown to be effective in the treatment of established hypertrophic scars. [Janis Ch. 18]",
     tags=C(G3, J18, BR))

card("Pulsed dye laser is most effective in hypertrophic scars that are less than {{c1::1 year}} old.",
     janis="Most effective in hypertrophic scars that are less than 1 year old. [Janis Ch. 18]",
     tags=C(G3, J18, BR))

card("CO2 and Er:YAG lasers thin hypertrophic scars through their {{c1::ablative}} properties and also induce collagen {{c2::remodeling}}.",
     janis="CO2 laser and Er:YAG laser: ablative properties of both lasers can be used to thin hypertrophic scars and improve their pliability. Also induce collagen remodeling. [Janis Ch. 18]",
     tags=C(G3, J18))

card("{{c1::Intense pulsed light}} is effective at treating scar {{c2::dyschromia}}.",
     janis="Intense pulsed light: effective at treating scar dyschromia. [Janis Ch. 18]",
     tags=C(G3, J18, BR))

card("For an erythematous, pruritic hypertrophic scar, the optimal laser combination is {{c1::595-nm pulsed dye}} plus fractional {{c2::10,600-nm CO2}}.",
     "In-service explanation: the PDL creates a hypoxic environment causing collagen heating, realignment, and decreased type III collagen deposition; the fractional CO2 laser increases elasticity and extensibility by ablating scar tissue and upregulating matrix metalloproteinases.",
     grabb="The use of the 595-nm and 10,600-nm fractional CO2 lasers serves as the cornerstones of laser treatment for hypertrophic scars. [Grabb Ch. 21]<br>" + FIG217,
     tags=C(G3, G21, BR))

card("The fractional CO2 laser benefit on hypertrophic scar extends {{c1::beyond}} the treated area and creates a collagen subtype profile similar to {{c2::nonwounded skin}}.",
     grabb="This benefit has been shown to extend beyond the area of treatment and create a collagen subtype profile similar to that of nonwounded skin. [Grabb Ch. 21]",
     tags=C(G3, G21))

card("The wavelength of the CO2 laser is {{c1::10,600 nm}} and its chromophore is {{c2::water}}.",
     janis="Fractional carbon dioxide (CO2) 10,600 nm (texture and thickness). Skin resurfacing target: water. [Janis Ch. 11]",
     tags=C(G3, J11, G21))

card("The pulsed dye laser wavelength used for scars is {{c1::585 or 595 nm}}, and its chromophore is {{c2::hemoglobin}}.",
     janis="Pulsed yellow dye 585 or 595 nm (color). [Janis Ch. 11]",
     tags=C(G3, J11, G21, BR))

card("The Er:YAG laser wavelength is {{c1::2,940 nm}}, used for scar {{c2::texture and thickness}}.",
     janis="Fractional Er:YAG 2,940 nm (texture and thickness). [Janis Ch. 11]",
     tags=C(G3, J11))

card("For burn scars, the {{c1::pulsed yellow dye}} laser is the most common choice for treating {{c2::color}}.",
     janis="Burn scars: pulsed yellow dye most common for color. [Janis Ch. 11]",
     tags=C(G3, J11))

card("Grabb notes laser treatment has been most consistently effective for {{c1::hypertrophic burn}} scars.",
     grabb="One of the clinical areas where laser treatment has been consistently effective is in the treatment of hypertrophic burn scars. [Grabb Ch. 3]",
     tags=C(G3))

card("Use of oral {{c1::isotretinoin}} within {{c2::12 months}} of a planned laser procedure is associated with significantly increased risk of scarring.",
     grabb="The use of the oral retinoid isotretinoin within 12 months of a planned laser procedure is associated with significantly increased risk of scarring. [Grabb Ch. 21]",
     tags=C(G3, G21, BR))

card("A prior history of {{c1::keloid}} scarring is a treatment-specific contraindication to laser therapy.",
     "Michigan lists keloids as an absolute contraindication to laser resurfacing, alongside scleroderma, systemic lupus erythematosus, and isotretinoin.",
     grabb="Other treatment-specific contraindications include active infection at the planned target site, bleeding conditions, or a prior history of keloid scarring. [Grabb Ch. 21]",
     mich="Absolute contraindications: keloids, scleroderma, systemic lupus erythematosus, and isotretinoin. [Michigan Ch. 11]",
     tags=C(G3, G21, M11, BR))

card("Grabb notes the laser studies in hypertrophic scars and keloids are limited by being relatively {{c1::small}} and statistically underpowered.",
     grabb="Overall some studies have demonstrated an improvement in scar parameters using lasers, though the studies are relatively small and limited from a statistical standpoint. [Grabb Ch. 3]",
     tags=C(G3))

# ================================================================ 13. RADIATION
card("Radiation treats keloids by targeting rapidly growing {{c1::fibroblasts}}, mesenchymal cells, and {{c2::inflammatory}} cells.",
     grabb="Radiation therapy is thought to be effective in treating keloids by targeting rapidly growing fibroblasts, mesenchymal cells, and inflammatory cells, thus reducing excessive wound healing. [Grabb Ch. 3]",
     tags=C(G3))

card("Radiation is recommended in the {{c1::adjuvant}} setting after excision because the immature postexcision wound is a better {{c2::radiosensitivity}} target.",
     grabb="The more immature wound healing state following surgical excision is a better target from a radiosensitivity perspective, which is why radiation therapy is typically recommended in the adjuvant setting following surgical excision rather than as a primary treatment modality. [Grabb Ch. 3]",
     tags=C(G3, BR))

card("Superficial radiation immediately after keloid resection reduces recurrence to rates as low as {{c1::12%}} in some series.",
     "[GRABB: as low as 12%; JANIS Ch. 18: excision plus radiation 10-30%; JANIS Ch. 1 table: radiation 2-33%; REVIEW OF PRS: external beam 12-27%; in-service meta-analysis: 14%]",
     grabb="Superficial radiation therapy immediately following resection significantly reduces the rate of recurrence down to rates as low as 12% in some series. [Grabb Ch. 3]<br>" + FIG32,
     tags=C(G3, NR, BR))

card("Grabb states adjuvant radiation for keloid is typically given as a {{c1::3-day}} course and is well tolerated with minimal adverse events.",
     "[GRABB: 3-day course; JANIS: three fractions starting on postoperative day 2, total dose 15-30 Gy; in-service: 10-15 Gy over 2-3 days, best within 1-3 days of surgery]",
     grabb="Radiation therapy is typically given in this setting as a 3-day course and is well-tolerated with minimal reported adverse events. [Grabb Ch. 3]",
     janis="Typical radiation protocol: three fractions starting on postoperative day 2, with total dose of 15 to 30 Gy. [Janis Ch. 18]",
     tags=C(G3, J18, NR, BR))

card("Janis gives the typical keloid radiation protocol as three fractions starting on postoperative day {{c1::2}}, with a total dose of {{c2::15 to 30 Gy}}.",
     janis="Typical radiation protocol: three fractions starting on postoperative day 2, with total dose of 15 to 30 Gy. [Janis Ch. 18]",
     tags=C(G3, J18, BR))

card("In-service rationale: radiation after keloid excision should be given as soon as possible, with better results within {{c1::1 to 3 days}} of surgery.",
     "Mechanism given: radiation is sensitive to endothelial vascular buds and decreases proliferation of new fibroblasts, so the early wound-healing phase is the target.",
     addl="Source: ASPS in-service self-assessment rationale, Skin lesions and Skin, fat, cartilage items (earlobe keloid radiation timing).",
     tags=C(G3, BR))

card("The most commonly administered adjuvant keloid radiation doses are {{c1::10 to 15 Gy}} over a period of {{c2::2 or 3 days}}.",
     addl="Source: ASPS in-service self-assessment rationale, Skin lesions item.",
     tags=C(G3, BR))

card("The most common long-term complications of keloid radiation are {{c1::pigmentation}} changes at 62% and {{c2::telangiectasias}} at 27%.",
     "Skin desquamation is an acute reaction occurring in 24% of patients. Secondary malignancies after keloid radiation are very rare - five reported cases.",
     addl="Source: ASPS in-service self-assessment rationale, Wound healing item (recurrent keloid radiation complications).",
     tags=C(G3, BR))

card("Earlobe keloid formation after piercing affects approximately {{c1::2.5%}} of the population.",
     grabb=FIG31 + "<br>[Grabb Ch. 3]",
     addl="Source: ASPS in-service self-assessment rationale, Wound healing and Skin lesions items.",
     tags=C(G3, BR))

# ================================================================ 14. SURGICAL MANAGEMENT
card("For hypertrophic scarring over joints causing contracture, release through {{c1::Z-plasty}} with or without flap or skin graft reconstruction is used.",
     "[Board recall] The in-service answer for a hypertrophic scar over a joint with significant contracture is scar release with Z-plasty, not conservative therapy.",
     grabb="For hypertrophic scarring over joints leading to joint contractures, release through Z-plasty with or without flap or skin graft reconstruction can be helpful. [Grabb Ch. 3]",
     tags=C(G3, BR))

card("Hypertrophic scars that do not cross joints but cause severe contracture can be managed with Z-plasty, or with complete {{c1::excision and closure}} if small and narrow.",
     grabb="Hypertrophic scars that do not cross joints but cause severe scar contracture can also be managed with Z-plasty and reconstruction depending on the size and extent of the scar, or potentially complete excision and closure in the cases of smaller and narrow scars. [Grabb Ch. 3]",
     tags=C(G3))

card("Surgical excision alone is often ineffective for keloids because it creates a {{c1::larger wound}} and can produce an even larger keloid.",
     grabb="However, surgical excision alone is often ineffective, as it results in a larger wound and can lead to an even larger keloid, with high rates of recurrence. [Grabb Ch. 3]<br>" + FIG32,
     tags=C(G3, BR))

card("Keloid recurrence is {{c1::50% to 80%}} after excision alone, {{c2::40% to 50%}} with added steroid, and {{c3::10% to 30%}} with postoperative radiation.",
     "[JANIS: 50-80% / 40-50% / 10-30%; REVIEW OF PRS: up to 80% alone, 15% with steroid, 12-27% with external beam; MICHIGAN: 50-80% overall; Hoppe review: 55-100% without adjuvant]<br>" + TBL_KELOID_RECUR,
     janis="Surgical excision alone has high recurrence rate (50-80%). Surgical excision with steroid injection has intermediate recurrence rate (40-50%). Surgical excision with postoperative radiation therapy has the lowest recurrence rate (10-30%). [Janis Ch. 18]<br>" + TBL_KELOID_RECUR,
     tags=C(G3, J18, NR, BR))

card("Michigan states keloid treatment requires {{c1::both}} nonoperative and operative interventions, and an extremely high recurrence rate of {{c2::50% to 80%}} persists.",
     mich="Treatment approach: nonoperative and operative interventions are required, and an extremely high rate of recurrence persists (50% to 80%). [Michigan Ch. 1]",
     tags=C(G3, M1))

card("Michigan's surgical principles for pathologic scar are {{c1::atraumatic}} technique, excision of {{c1::inflamed}} tissue, and avoidance of an inflammatory {{c2::nidus}}.",
     "Tension-free closure is the fourth principle.<br>Examples of a nidus given are trapped hair or unnecessary deep resorbable suture.",
     mich="Attention to atraumatic technique, excision of inflamed tissue, avoidance of nidus for inflammation (eg, trapped hair or unnecessary deep resorbable suture), and tension-free closure. [Michigan Ch. 1]",
     tags=C(G3, M1))

card("Michigan names fractional ablative {{c1::CO2}} laser as a helpful adjunct in the surgical management of hypertrophic scar.",
     mich="Fractional ablative CO2 laser can be helpful adjunct. [Michigan Ch. 1]",
     tags=C(G3, M1))

card("In a Z-plasty for scar contracture, the central limb is drawn {{c1::parallel}} to the long axis of the scar.",
     "After transposition the new central incision lies perpendicular to the original and within relaxed skin tension lines.",
     addl="Source: ASPS in-service self-assessment rationale, Flaps items (Z-plasty geometry).",
     tags=C(G3, BR))

card("For a Z-plasty, wider limb angles give {{c1::greater}} scar elongation at the expense of greater {{c2::transverse}} tension.",
     "To prevent undue tension, angles greater than 60 degrees should be avoided.",
     addl="Source: ASPS in-service self-assessment rationale, Flaps items.",
     tags=C(G3, BR))

card("Web-space deepening of the thumb is most commonly performed with a {{c1::four-flap}} Z-plasty.",
     addl="Source: ASPS in-service self-assessment rationale, Hand item (post-traumatic thumb reconstruction).",
     tags=C(G3, BR))

card("Wound {{c1::contraction}} is myofibroblast-driven reduction of wound size during secondary healing; a {{c2::contracture}} is a collagen band that impairs function.",
     "Michigan: contractures occur when bands of collagen are deposited at the site of hypertrophic scar formation, and are termed contractures when they impair functionality (hands) or range of motion (axillae, neck).",
     mich="Wound contraction is a part of secondary healing beginning a few days after injury as myofibroblasts contract and reduce the size of the wound to be epithelialized. Wound contractures occur when bands of collagen are deposited at the site of hypertrophic scar formation. [Michigan Ch. 1]",
     tags=C(G3, M1, BR))

# ================================================================ 15. COLLAGEN SYNTHESIS DISORDERS (Michigan, scar-relevant)
card("{{c1::Ehlers-Danlos}} syndrome is autosomal dominant, with joint laxity, thin friable skin, and extreme risk for {{c2::wound healing}} problems.",
     "Michigan advises these patients be discouraged from pursuing elective and aesthetic surgery. Hoppe review: dehiscence at 1-2 weeks, wide and thin scars.",
     mich="Ehlers-Danlos syndrome: autosomal dominant transmission. Significant joint laxity, thin and friable skin, and severe skin hyperlaxity. Extreme risk for wound healing problems (eg, recurrent ventral hernia). Should be discouraged from pursuing elective and aesthetic surgery. [Michigan Ch. 1]",
     tags=C(G3, M1, BR))

card("{{c1::Cutis laxa}} results from defective collagen synthesis producing hyperextensible skin, and is {{c2::not}} a contraindication to surgery.",
     "This contrast with Ehlers-Danlos is a repeated board point. Hoppe review: cutis laxa gives increased hernia risk but normal scarring and healing.",
     mich="Cutis laxa: defective collagen synthesis results in hyperextensible skin. Not a contraindication to surgery. [Michigan Ch. 1]",
     tags=C(G3, M1, BR))

card("{{c1::Nicotine}} in any form, including patches, significantly impairs wound healing through {{c2::vasoconstrictive}} effects.",
     mich="Nicotine in any form (smoking, patches) impairs wound healing significantly due to vasoconstrictive effects. [Michigan Ch. 1]",
     tags=C(G3, M1, BR))

card("A prior long-standing injury or scar is a local condition impairing healing, and carries the risk of {{c1::Marjolin ulcer}}.",
     grabb="Local conditions: cutaneous diseases, skin infection and biofilm presence, dysregulation of skin microbiome, mechanical tension, tissue ischemia, peripheral vascular disease, radiation, prolonged and excessive pressure, presence of a foreign body or debris, prior long-standing injury/scar (including risk for Marjolin ulcer). [Grabb Ch. 2]",
     tags=C(G3, G2, BR))

# ================================================================ 16. LANDMARK PAPERS
card("{{c1::Mustoe}} et al. (2002) published the International Clinical Recommendations on Scar Management.",
     "The panel concluded that silicone gel sheeting and intralesional corticosteroids are the only treatments with sufficient evidence for evidence-based recommendation.",
     addl='Landmark: Mustoe TA, Cooter RD, Gold MH, et al. International clinical recommendations on scar management. Plast Reconstr Surg. 2002;110(2):560-571. <a href="https://doi.org/10.1097/00006534-200208000-00031">doi</a> (PMID 12142678)',
     tags=C(G3, LM, BR))

card("The Mustoe international scar panel found sufficient evidence for only two treatments: {{c1::silicone gel sheeting}} and {{c1::intralesional corticosteroids}}.",
     addl='Landmark: Mustoe TA, et al. Plast Reconstr Surg. 2002;110(2):560-571. <a href="https://doi.org/10.1097/00006534-200208000-00031">doi</a> (PMID 12142678)',
     tags=C(G3, LM, BR))

card("{{c1::Ogawa}} (2022) published the most current algorithms for the treatment and prevention of hypertrophic scars and keloids.",
     "The algorithm: hypertrophic scar treatment depends on contracture severity, with surgery first if severe; keloid treatment depends on whether the keloid is small and single or large and multiple.",
     addl='Landmark: Ogawa R. The most current algorithms for the treatment and prevention of hypertrophic scars and keloids: a 2020 update. Plast Reconstr Surg. 2022;149(1):79e-94e. <a href="https://doi.org/10.1097/PRS.0000000000008667">doi</a> (PMID 34813576)',
     tags=C(G3, LM))

card("Ogawa groups pathologic scar risk factors as {{c1::local}} (wound tension), {{c1::systemic}} (hypertension), {{c1::genetic}}, and {{c1::lifestyle}} factors.",
     addl='Landmark: Ogawa R. Plast Reconstr Surg. 2022;149(1):79e-94e. <a href="https://doi.org/10.1097/PRS.0000000000008667">doi</a> (PMID 34813576)',
     tags=C(G3, LM))

card("{{c1::Longaker}} et al. (2014) reported the first level I evidence for postoperative scar reduction, using the {{c2::embrace}} device after abdominoplasty.",
     "The device works by mechanomodulation - offloading mechanical force on the healing incision.",
     addl='Landmark: Longaker MT, Rohrich RJ, Greenberg L, et al. A randomized controlled trial of the embrace advanced scar therapy device to reduce incisional scar formation. Plast Reconstr Surg. 2014;134(3):536-546. <a href="https://doi.org/10.1097/PRS.0000000000000417">doi</a> (PMID 24804638)',
     tags=C(G3, LM, BR))

card("{{c1::Shah}}, Foreman, and Ferguson (1995) showed that neutralizing TGF-beta1 and TGF-beta2, or adding {{c2::TGF-beta3}}, reduces scarring in rat wounds.",
     "This is the experimental basis for the fetal scarless healing TGF-beta isoform profile.",
     addl='Landmark: Shah M, Foreman DM, Ferguson MW. Neutralisation of TGF-beta 1 and TGF-beta 2 or exogenous addition of TGF-beta 3 to cutaneous rat wounds reduces scarring. J Cell Sci. 1995;108(Pt 3):985-1002. <a href="https://doi.org/10.1242/jcs.108.3.985">doi</a> (PMID 7542672)',
     tags=C(G3, LM, BR))

card("{{c1::Sullivan}} et al. (1990) described the Vancouver Scar Scale in a paper titled Rating the Burn Scar.",
     "Normal skin scores 0; increasing score is assigned to the greater pathologic condition.",
     janis=TBL_VSS,
     addl='Landmark: Sullivan T, Smith J, Kermode J, McIver E, Courtemanche DJ. Rating the burn scar. J Burn Care Rehabil. 1990;11(3):256-260. <a href="https://doi.org/10.1097/00004630-199005000-00014">doi</a> (PMID 2373734)',
     tags=C(G3, LM))

card("{{c1::O'Brien}} and Jones (2013) authored the Cochrane review of silicone gel sheeting for preventing and treating hypertrophic and keloid scars.",
     "Conclusion: there is weak evidence of benefit for prevention in high-risk individuals; treatment trials showed improved scar thickness and colour but were of poor quality and highly susceptible to bias.",
     addl='Landmark: O\'Brien L, Jones DJ. Silicone gel sheeting for preventing and treating hypertrophic and keloid scars. Cochrane Database Syst Rev. 2013;2013(9):CD003826. <a href="https://doi.org/10.1002/14651858.CD003826.pub3">doi</a> (PMID 24030657)',
     tags=C(G3, LM))

card("The Cochrane silicone review found sheeting reduced hypertrophic scar incidence in scar-prone people with a risk ratio of {{c1::0.46}}.",
     "95% confidence interval 0.21 to 0.98. The authors judged these studies highly susceptible to bias.",
     addl='Landmark: O\'Brien L, Jones DJ. Cochrane Database Syst Rev. 2013;2013(9):CD003826. <a href="https://doi.org/10.1002/14651858.CD003826.pub3">doi</a> (PMID 24030657)',
     tags=C(G3, LM))

card("{{c1::Gauglitz}} et al. (2011) wrote the standard review of hypertrophic scarring and keloid pathomechanisms and treatment strategies.",
     "Cited by both Grabb Ch. 3 and Janis Ch. 18 as the pathophysiology reference.",
     addl='Landmark: Gauglitz GG, Korting HC, Pavicic T, Ruzicka T, Jeschke MG. Hypertrophic scarring and keloids: pathomechanisms and current and emerging treatment strategies. Mol Med. 2011;17(1-2):113-125. <a href="https://doi.org/10.2119/molmed.2009.00153">doi</a> (PMID 20927486)',
     tags=C(G3, LM))

card("{{c1::Gurtner}}, Werner, Barrandon, and Longaker (2008) published the Nature review Wound Repair and Regeneration.",
     "Grabb Ch. 3 reference 1 - the citation for the scarless wound healing goal.",
     addl='Landmark: Gurtner GC, Werner S, Barrandon Y, Longaker MT. Wound repair and regeneration. Nature. 2008;453(7193):314-321. <a href="https://doi.org/10.1038/nature07039">doi</a> (PMID 18480812)',
     tags=C(G3, LM))

card("{{c1::Wilhelmi}}, Blackwell, and Phillips (1999) published Langer's Lines: To Use or Not To Use.",
     "The paper underlies the Grabb recommendation to place scars within relaxed skin tension lines rather than Langer lines per se.",
     addl='Landmark: Wilhelmi BJ, Blackwell SJ, Phillips LG. Langer\'s lines: to use or not to use. Plast Reconstr Surg. 1999;104(1):208-214. <a href="https://doi.org/10.1097/00006534-199907000-00033">doi</a> (PMID 10597698)',
     tags=C(G3, LM))

card("{{c1::Manuskiatti}} and Fitzpatrick (2002) compared intralesional corticosteroid, 5-fluorouracil, and {{c2::585-nm pulsed dye laser}} for keloidal sternotomy scars.",
     addl='Landmark: Manuskiatti W, Fitzpatrick RE. Treatment response of keloidal and hypertrophic sternotomy scars. Arch Dermatol. 2002;138(9):1149-1155. <a href="https://doi.org/10.1001/archderm.138.9.1149">doi</a> (PMID 12224975)',
     tags=C(G3, LM))

card("{{c1::Hultman}} et al. (2013) published the prospective before-after cohort study assessing laser therapy on {{c2::hypertrophic burn}} scars.",
     addl='Landmark: Hultman CS, Edkins RE, Wu C, Calvert CT, Cairns BA. Prospective, before-after cohort study to assess the efficacy of laser therapy on hypertrophic burn scars. Ann Plast Surg. 2013;70(5):521-526. <a href="https://doi.org/10.1097/SAP.0b013e31827eac5e">doi</a> (PMID 23542846)',
     tags=C(G3, LM))

card("{{c1::Fearmonti}} et al. (2010) published the standard review of scar scales and scar measuring devices.",
     addl='Landmark: Fearmonti R, Bond J, Erdmann D, Levinson H. A review of scar scales and scar measuring devices. Eplasty. 2010;10:e43. (PMID 20596233)',
     tags=C(G3, LM))

card("{{c1::Limandjaja}} et al. (2021) published the practical guide for differentiating hypertrophic scars from keloids.",
     addl='Landmark: Limandjaja GC, Niessen FB, Scheper RJ, Gibbs S. Hypertrophic scars and keloids: overview of the evidence and practical guide for differentiating between these abnormal scars. Exp Dermatol. 2021;30(1):146-161. <a href="https://doi.org/10.1111/exd.14121">doi</a> (PMID 32479693)',
     tags=C(G3, LM))

# ================================================================ 17. BOARD RECALL - Hoppe review pearls
card("Prominent {{c1::scarring}} results in the greatest postoperative patient dissatisfaction.",
     addl="Source: Hoppe in-service review.",
     tags=C(G3, BR))

card("Partial-thickness burns of the neck should not be left open for more than {{c1::3 weeks}} to prevent {{c2::hypertrophic scarring}}.",
     addl="Source: Hoppe in-service review.",
     tags=C(G3, BR))

card("Micrograft survival is {{c1::85%}} in a scarred bed versus {{c2::95%}} in an unscarred bed.",
     addl="Source: Hoppe in-service review.",
     tags=C(G3, BR))

card("The most common reason for reoperation after brachioplasty is {{c1::scar revision}}.",
     "Hypertrophic scarring occurs in 40% of brachioplasty patients.",
     addl="Source: Hoppe in-service review.",
     tags=C(G3, BR))

card("Suturing the {{c1::axillary fascia}} to the dermal closure decreases the risk of scar widening in brachioplasty.",
     addl="Source: Hoppe in-service review.",
     tags=C(G3, BR))

card("Hypertrophic scarring occurs in {{c1::40%}} of brachioplasty patients.",
     addl="Source: Hoppe in-service review.",
     tags=C(G3, BR))

card("{{c1::Ice-pick}} scars are best treated with direct {{c2::excision}}.",
     addl="Source: Hoppe in-service review.",
     tags=C(G3, BR))

card("Beveling across {{c1::hair shafts}} allows production of hair through the scar.",
     addl="Source: Hoppe in-service review.",
     tags=C(G3, BR))

card("Postoperative ectropion after a skin incision is likely due to {{c1::orbital septum}} scarring.",
     addl="Source: Hoppe in-service review.",
     tags=C(G3, BR))

card("Pressure garments reduce {{c1::blood flow}} to scars, decreasing {{c2::collagen}} production.",
     addl="Source: Hoppe in-service review.",
     tags=C(G3, BR))

card("No scar revision should be performed for {{c1::12 months}} after cleft lip repair.",
     addl="Source: Hoppe in-service review.",
     tags=C(G3, BR))

card("Keloid collagen fibers are {{c1::wavier}} and more randomly oriented, whereas hypertrophic scar collagen is more {{c2::parallel}}.",
     "In-service: keloids contain hallmark collagen nodules at the microstructural level; keloid collagen bundles are thicker and wavier.",
     addl="Source: ASPS in-service self-assessment rationale, Wound healing item.",
     tags=C(G3, BR))

card("Increased fibroblast {{c1::density}} occurs in both hypertrophic scars and keloids and therefore cannot differentiate them.",
     "It is the fibroblast proliferation RATE that is higher in keloids. This distinction is a repeated in-service distractor.",
     addl="Source: ASPS in-service self-assessment rationale, Wound healing item.",
     tags=C(G3, BR))

# ================================================================ 18. CONCLUSIONS / DECISION RULES
card("Grabb's first-line management of hypertrophic scars and keloids without significant functional impairment is {{c1::conservative}} treatment alone.",
     grabb="Hypertrophic scars and keloids can frequently be managed with conservative treatment alone, particularly with scars that do not cause significant functional impairment like scar contracture. [Grabb Ch. 3]",
     tags=C(G3))

card("Compression combined with silicone gel sheeting is described as most effective for {{c1::early}} hypertrophic scars.",
     grabb="Compression of hypertrophic scars and keloids, either with a compression dressing alone or with silicone gel sheeting, which has the benefit of silicone gel in addition to the compression, has been described as an effective treatment option for decades, particularly for early hypertrophic scars. [Grabb Ch. 3]",
     tags=C(G3))

card("Complete surgical excision is the primary treatment for keloids unresponsive to {{c1::nonsurgical}} management.",
     "[Board recall] The in-service answer for a keloid unresponsive to several steroid injections is surgical excision PLUS radiotherapy, not excision alone.",
     grabb="For keloids, complete surgical excision is frequently described as primary treatment for keloids unresponsive to nonsurgical management. [Grabb Ch. 3]<br>" + FIG32,
     tags=C(G3, BR))

card("In-service rationale: postoperative radiation after keloid excision is typically initiated within {{c1::24 hours}} of surgery.",
     grabb="The most effective way to reduce recurrence following excision is to follow excision with postoperative radiation therapy, typically initiated within 24 hours of surgery. [Grabb Ch. 3]",
     tags=C(G3, BR))

card("Grabb's conclusion is that treating established pathologic scars requires {{c1::multimodality}} therapy combining noninvasive and invasive approaches.",
     grabb="If patients do develop hypertrophic scarring or keloids, multimodality therapy potentially involving a combination of noninvasive and invasive therapies can allow for successful treatment and significantly lower the chance of recurrence. [Grabb Ch. 3]",
     janis="Keloid scars require multimodal therapy. [Janis Ch. 1]",
     tags=C(G3, J1))

# ================================================================ WRITE
hdr = ("#separator:tab\n#html:true\n#guid column:1\n#notetype column:2\n"
       "#deck column:3\n#tags column:15\n")

with io.open(OUT, "w", encoding="utf-8", newline="\n") as fh:
    fh.write(hdr)
    for r in rows:
        assert len(r) == 15, len(r)
        clean = [str(c).replace("\t", " ").replace("\n", " ").replace("\r", " ") for c in r]
        fh.write("\t".join(clean) + "\n")

print("cards written:", len(rows))
