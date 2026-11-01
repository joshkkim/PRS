import sys, os; sys.path.insert(0, os.path.expanduser("~/mnt/Anki/_ClaudeProject/scripts")); import upd
SOURCES = ["Gap-check of the existing 179-note set against the ISE Soft tissue infection deck (2010-2024, 49 questions) and the Hoppe in-service review: Soft tissue infections"]
I = " [ASPS in-service rationale]"; H = " [Hoppe in-service review]"
XT = {}
BR = "!!PSU::Board.Recall::Hand"

NEW = [
dict(t="For an animal bite in a penicillin-allergic patient, coverage is {{c1::trimethoprim-sulfamethoxazole}} plus clindamycin or metronidazole.",
     x="alternative: a fluoroquinolone plus clindamycin or metronidazole",
     a="For the patient described with a penicillin or cephalosporin allergy, trimethoprim-sulfamethoxazole (TMP/SMX) and clindamycin or metronidazole, or a fluoroquinolone and clindamycin or metronidazole, are good antibiotic therapy combinations."+I+"<br>Animal bite w/ PCN allergy -> Bactrim and clinda/flagyl OR fluoroquinolone and clinda/flagyl"+H, tags=[BR]),
dict(t="Eikenella species are resistant to {{c1::clindamycin}}.",
     x="doxycycline and trimethoprim-sulfamethoxazole miss the anaerobes of a human bite",
     a="The most common pathogens in human bite wounds are S aureus, E corrodens, H influenzae, and beta lactamase-producing anaerobic bacteria. Eikenella species are resistant to clindamycin. Meanwhile, doxycycline and trimethoprim-sulfamethoxazole are not effective against anaerobes. Of the options mentioned, only amoxicillin-clavulanate has good activity."+I, tags=[BR]),
dict(t="Herpetic whitlow that lasts longer than {{c1::3 weeks}} suggests immunosuppression.",
     a="Herpes simplex virus (HSV) infection of the hand is clinically diagnosed when characteristic multiple vesicular lesions on an erythematous base are present. The infection generally resolves within 3 weeks. If symptoms last longer than 3 weeks, suggestion of immunosuppression or AIDS should be raised."+I, tags=[BR]),
dict(t="Infections of the long, ring, and small fingers drain to the {{c1::midpalmar}} space, and those of the index finger to the thenar space.",
     a="Thenar space - drains infections from index finger<br>Midpalmar space - flexor tendons, metacarpals, septum from 3rd metacarpal to FDP fascia, hypothenar eminence - drains infections from long/ring/small fingers"+H, tags=[BR]),
dict(t="A web space abscess is never incised through the {{c1::apex of the web}}, because this risks a web space contracture.",
     x="drained through proximal dorsal and volar incisions",
     a="The patient described has a web space (collar-button) abscess. Pus resides dorsal to and volar to the natatory fibers of the palmar fascia with a small connection between the two spaces passing through the natatory fibers. It is drained through proximal dorsal and volar incisions in the web space. One should not incise through the apex of the web space, as this may lead to a web space contracture."+I, tags=[BR]),
dict(t="Gonococcal joint infection is treated with a {{c1::third-generation cephalosporin}}.", a="Gonoccal infx -> 3rd gen cephalosporin"+H, tags=[BR]),
dict(t="Mucormycosis shows {{c1::right-angle, nonseptate}} branching hyphae on microscopy.",
     x="class Zygomycetes<br>Candida: septate, nonbranching",
     a="Given the patient's history of diabetes and necrotizing non-purulent infection after minimal trauma, he is likely to have mucormycosis, a life-threatening fungal infection caused by organisms from the class Zygomycetes. On microscopy, tissue samples from patients with mucormycosis demonstrate right-angle nonseptate branching hyphae."+I+"<br>Mucormycosis - zygomycetes; right angle, non-septate branching hyphae, requires amphotericin and surgical debridement (candida - septate, nonbranching)"+H, tags=[BR]),
dict(t="Rhinocerebral mucormycosis affects diabetic and immunocompromised patients and is treated with {{c1::amphotericin}} and surgical debridement.",
     x="spreads to the orbit and brain by bone erosion and vascular invasion",
     a="Rhinocerebral mucormycosis is a rare opportunistic infection of the nasal cavity and sinuses that can rapidly spread to the orbits and brain by erosion of bone and invasion of blood vessels. Mucormycosis is caused by saprophytic fungi, and usually affects individuals with diabetes mellitus and those who are immunocompromised."+I+"<br>Mucormycosis - zygomycetes; right angle, non-septate branching hyphae, requires amphotericin and surgical debridement"+H, tags=[BR]),
dict(t="A surgical site infection is one arising within {{c1::30 days}} of surgery, or within {{c2::1 year}} if a prosthetic implant was placed.",
     a="The CDC defines a surgical site infection as an infection that occurs at the incision site or within the organ or space operated on within 30 days after surgery or within 1 year if a prosthetic implant is placed."+I, tags=[BR]),
dict(t="Decolonization of methicillin-resistant Staphylococcus aureus uses nasal {{c1::mupirocin}} and a chlorhexidine body wash for 5 days.",
     a="The currently accepted decolonization protocol from the Infectious Diseases Society of America is a combination of topical nasal mupirocin ointment and a chlorhexidine body wash for 5 days."+I, tags=[BR]),
dict(t="The antidote for anthracycline extravasation is intravenous {{c1::dexrazoxane}}.",
     x="alternative: topical dimethyl sulfoxide<br>given in the opposite arm<br>cold compresses localize the drug, hot packs spread it",
     a="The most appropriate next step in management is to initiate intravenous dexrazoxane. Recent data support the use of this agent in extravasation of anthracyclines (e.g., doxorubicin) as an antidote.<br>Application of topical dimethyl sulfoxide has been advocated for the treatment of extravasation of anthracyclines and is supported by several studies. In the case of doxorubicin extravasation injury, cold compresses may exacerbate the complication by venous constriction, which localizes the drug, whereas hot packs may cause vasodilatation with further extravasation."+I+"<br>Doxorubicin extrav -> dexrazoxane in opposite arm as antidote OR DMSO topically"+H, tags=[BR]),
dict(t="After a pit viper bite, antivenom is given only for signs of {{c1::progressive venom injury}}.", x="tetanus toxoid for all", a="Pit viper bite -> tetanus toxoid, only administer equine antivenom if signs of progressive venom injury"+H, tags=[BR]),
dict(t="A brown recluse spider bite is treated with debridement and {{c1::dapsone}}.", x="monitor for hemolysis", a="Brown recluse -> debridement and dapsone (monitor for hemolysis)"+H, tags=[BR]),
dict(t="Black widow venom is a neurotoxin, and envenomation is treated with {{c1::calcium gluconate}}.", a="Black widow -> neurotoxin, administer CaGluconate"+H, tags=[BR]),
dict(t="Rabies prophylaxis places rabies immunoglobulin into the {{c1::wound margin}} and the vaccine into the deltoid.", a="Rabies mgt -> rabiesIG into wound margin, vaccine into deltoid"+H, tags=[BR]),
]
UPD = {
 "wCFB0MNWyU": dict(add=dict(a="Pus resides dorsal to and volar to the natatory fibers of the palmar fascia with a small connection between the two spaces passing through the natatory fibers. It is drained through proximal dorsal and volar incisions in the web space."+I), tags_add=[BR]),
 "LgiQqGG1Ne": dict(add=dict(a="Staphylococcus is still the most common organism in hand infections. The most common in felons is Staphylococcus aureus. Methicillin-resistant Staphylococcus aureus community-acquired (MRSA-CA) infections are now the most predominant strain in hand infections, comprising 60% of Staphylococcus aureus infections."+I), tags_add=[BR]),
 "Q7ku3YoC85": dict(add=dict(a="Infectious flexor tenosynovitis can spread from the tendon sheath of the fifth digit to the flexor tendon sheath of the thumb by way of the space of Parona: the potential space in the volar wrist, deep to the flexor tendons but superficial to the pronator quadratus muscle. This has been termed the horseshoe abscess of the upper extremity."+I), tags_add=[BR]),
 "NgxL0/aILD": dict(add=dict(a="Pasteurella multocida is a small, gram-negative coccobacillus that is frequently associated with infections caused by dog and/or cat bites."+I), tags_add=[BR]),
 "XWV7c0ZzRY": dict(add=dict(a="Vibrio vulnificus is a gram-negative bacillus, a cause of necrotizing fasciitis, and is commonly associated with warm saltwater environments (Florida). It also tends to present with hemorrhagic bullae."+I), tags_add=[BR]),
 "eQJGEMMtMn": dict(add=dict(a="Pain on passive extension most sensitive indicator of tenosynovitis"+H), tags_add=[BR]),
}
DUP_OK = []
NOTES = [
 "Gap-check only: the chapter already had 179 notes. Hand infection items in the 49-question in-service deck were already carded. The 15 new cards are the bite-management, extravasation, envenomation and general surgical infection items from that deck and the Hoppe review, filed here because the Soft tissue infection deck has no other chapter in your set.",
 "Not carded: Clostridium difficile treatment (the rationale recommends oral metronidazole first, which current guidelines no longer do), toxic shock, Stevens-Johnson syndrome, cervical necrotizing fasciitis, frostbite, open fracture antibiotics.",
 "Herpetic whitlow duration: the existing card EY0Tq2mAA7 says resolution in 3 to 4 weeks (Grabb); the in-service rationale says within 3 weeks. The new card tests only the 3-week threshold for suspecting immunosuppression.",
 "No figures added: Grabb ch 80 deep-space cards already carry what the chapter offers.",
]
