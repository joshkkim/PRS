# Generated diagrams for the ch080 figure rerun (Card Instructions 7, tier 3).
# Every label is copied from the source sentences cited in each footer; nothing is added from memory.
import os, textwrap
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
OUT = os.path.expanduser("~/mnt/Anki/Cards/media_updates/")
EDGE = "#333333"

def wrap(s, n):
    return "\n".join("\n".join(textwrap.wrap(p, n)) if p else "" for p in s.split("\n"))

def box(ax, x, y, w, h, fc, txt, fs=11, bold=False, n=40, ha="center"):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.3,rounding_size=1.0", fc=fc, ec=EDGE, lw=1.1))
    tx = x + w / 2 if ha == "center" else x + 1.2
    ax.text(tx, y + h / 2, wrap(txt, n), ha=ha, va="center", fontsize=fs, weight="bold" if bold else "normal", linespacing=1.25)

def columns(fname, title, subtitle, cols, rows, footer, colw_chars=30, rowh=None, figh=None):
    """cols: [(header, color)], rows: [(row label, [cell per column])]"""
    nc = len(cols); W = 100; lab = 15; gap = 1.2
    cw = (W - lab - gap * nc) / nc
    rowh = rowh or [10] * len(rows)
    H = 16 + sum(rowh) + gap * len(rows) + 6
    fig, ax = plt.subplots(figsize=(12, figh or H * 0.105), dpi=150); ax.set_xlim(-1, W + 1); ax.set_ylim(0, H); ax.axis("off")
    ax.text(W / 2, H - 2.5, title, ha="center", fontsize=16, weight="bold")
    if subtitle: ax.text(W / 2, H - 6, subtitle, ha="center", fontsize=10.5, style="italic", color="#333")
    y = H - 16
    for i, (h, c) in enumerate(cols):
        box(ax, lab + gap + i * (cw + gap), y, cw, 7.5, c, h, 11.5, True, int(colw_chars * 0.85))
    for (rl, cells), rh in zip(rows, rowh):
        y -= rh + gap
        box(ax, 0.5, y, lab - 0.5, rh, "#eeeeee", rl, 10.5, True, 14)
        for i, cell in enumerate(cells):
            box(ax, lab + gap + i * (cw + gap), y, cw, rh, "#ffffff", cell, 10, False, colw_chars)
    ax.text(W / 2, 0.6, footer, ha="center", fontsize=8.5, color="#555")
    fig.savefig(OUT + fname, bbox_inches="tight", facecolor="white"); plt.close(fig)

# ---------- 1. Onychomycosis (Grabb Ch. 80 text p2688; Janis Ch. 95 p1363)
fig, ax = plt.subplots(figsize=(12, 9.6), dpi=150); W, H = 100, 80; ax.set_xlim(0, W); ax.set_ylim(0, H); ax.axis("off")
ax.text(50, 77.5, "Onychomycosis (tinea unguium)", ha="center", fontsize=16, weight="bold")
box(ax, 1, 63, 47.5, 10, "#e8e1f3", "Trichophyton rubrum\nmost common isolate, cultured in 45% to 71% of cases", 11, False, 48)
box(ax, 51.5, 63, 47.5, 10, "#e8e1f3", "Candida albicans\nimportant isolate in diabetic, immunosuppressed, and vascular disease patients", 11, False, 48)
steps = [("#dbe9f6", "Mild to moderate:\ntopical treatment",
          "Side-effect profile more favorable than oral antifungals, so often first-line\nCiclopirox nail lacquer 8%: better than no treatment, but cure rate only 29% to 36% after 48 weeks"),
         ("#fde2c8", "Severe:\noral antifungals preferred",
          "Terbinafine: first-line agent (RR 6.0 vs placebo)\nAzoles: slightly less effective than terbinafine (RR 0.82)\nGriseofulvin: efficacy similar to azoles, more adverse events (RR 2.41): third-line agent"),
         ("#f6d5d5", "Recalcitrant:\nnail plate avulsion",
          "With or without antifungal therapy; not well supported by evidence\nDecreases fungal load and facilitates penetrance of topical medication\nLow risk, in the office under local anesthesia\nRemoval of a thickened nail plate can reduce the duration of oral therapy by 50% (Janis)")]
y = 44
for i, (c, head, body) in enumerate(steps):
    yy = y - i * 20
    box(ax, 1, yy, 22, 15, c, head, 11.5, True, 22)
    box(ax, 25, yy, 74, 15, "#ffffff", body, 10.5, False, 84, ha="left")
    if i < 2: ax.annotate("", xy=(12, yy - 4.4), xytext=(12, yy - 0.6), arrowprops=dict(arrowstyle="-|>", lw=1.6))
ax.text(50, 0.3, "Generated from Grabb Ch. 80 (onychomycosis section) and Janis Ch. 95; RR as printed in Grabb", ha="center", fontsize=8.5, color="#555")
fig.savefig(OUT + "Gen_ch080_onychomycosis.png", bbox_inches="tight", facecolor="white"); plt.close(fig)

# ---------- 2. Chloronychia (Grabb Ch. 80 p2687-2688)
fig, ax = plt.subplots(figsize=(12, 7.4), dpi=150); W, H = 100, 62; ax.set_xlim(0, W); ax.set_ylim(0, H); ax.axis("off")
ax.text(50, 59.5, "Chloronychia (green nail syndrome)", ha="center", fontsize=16, weight="bold")
ax.text(50, 55.5, "Triad", ha="center", fontsize=12, weight="bold")
for i, t in enumerate(["Proximal paronychia", "Distal onycholysis", "Green discoloration of the nail plate\n(within, not deep to, the nail plate)"]):
    box(ax, 1 + i * 33, 44, 31, 9, "#d9efd9", t, 11.5, i < 2, 32)
box(ax, 1, 27, 47.5, 13, "#dbe9f6", "Cause: most often Pseudomonas\npigments: pyocyanin, pyoverdine, pyorubin", 11.5, False, 46)
box(ax, 51.5, 27, 47.5, 13, "#fff3c4", "Risk factors: frequent wet conditions, immunosuppression, underlying nail conditions such as onychomycosis", 11, False, 46)
box(ax, 1, 6, 98, 17, "#f6d5d5", "Treatment: remove the causative organism with topical or systemic anti-pseudomonal antibiotics, with or without nail plate avulsion\nSodium hypochlorite 2% solution can remove the pseudomonal green stain", 11.5, False, 95)
ax.text(50, 1.2, "Generated from Grabb Ch. 80 (chloronychia section)", ha="center", fontsize=8.5, color="#555")
fig.savefig(OUT + "Gen_ch080_chloronychia.png", bbox_inches="tight", facecolor="white"); plt.close(fig)

# ---------- 3. Poxvirus infections of the hand (Grabb Ch. 80 p2694)
columns("Gen_ch080_poxviruses.png", "Poxvirus infections of the hand", "Poxviruses are double-stranded, enveloped, DNA viruses",
        [("Molluscum contagiosum", "#e8e1f3"), ("Orf", "#d9efd9"), ("Milker nodule", "#fde2c8")],
        [("Source", ["Most common human pox virus infection; 2- to 5-year-olds or adolescents",
                     "Sheep and goats, by direct contact with infected animals or meat products; butchers, farmers, veterinarians",
                     "Contact with infected cows"]),
         ("Lesion", ["Solitary or multiple linearly arranged dome-shaped, waxy, umbilicated papules, 2 to 8 mm",
                     "Maculopapular lesion within 1 week of contact, then a nodule with an overlying bulla; then edematous, tender, bleeds easily",
                     "Red-purple erosive or crusted 0.5- to 2-cm nodules"]),
         ("Course", ["Self-limited in immunocompetent adults, resolves without intervention in 6 to 12 months",
                     "Self-limited in healthy individuals; heals with a scar within 6 to 8 weeks",
                     "Resolves spontaneously within 4 to 6 weeks"])],
        "Generated from Grabb Ch. 80 (viral infections section)", rowh=[13, 15, 11])

# ---------- 4. Endemic fungi (Grabb Ch. 80 p2698)
columns("Gen_ch080_endemic_fungi.png", "Blastomycosis, histoplasmosis and coccidioidomycosis of the hand", "",
        [("Blastomyces dermatitidis", "#fde2c8"), ("Histoplasma capsulatum", "#dbe9f6"), ("Coccidioides immitis and Coccidioides posadasii", "#fff3c4")],
        [("Endemic", ["Vicinity of the Mississippi River, Ohio River, and Great Lakes of the United States",
                      "Mississippi and Ohio River valleys; bat guano (spelunkers), bird cages (ornithophiles)",
                      "Southwestern United States and northern Mexico"]),
         ("Presentation", ["Cutaneous blastomycosis in immunocompromised individuals: verrucous or ulcerative lesion, heaped up edges, central crusting",
                           "Most often subclinical pulmonary disease; cutaneous lesions rare, unlike blastomycosis, but may cause severe hand soft tissue damage",
                           "Pulmonary from spore inhalation, asymptomatic in 60%; primary cutaneous disease by direct inoculation: chancriform lesion, 1- to 3-week incubation"]),
         ("Diagnosis", ["Wet preparation, PAS, or silver stain: broad-based budding yeast about the same size as erythrocytes",
                        "Biopsy: macrophages filled with yeast forms smaller than erythrocytes; urine and serum antigen sensitive and specific",
                        "Not described in the chapter"]),
         ("Treatment", ["Itraconazole or amphotericin B",
                        "Mild: itraconazole or ketoconazole\nSevere: amphotericin B",
                        "Fluconazole or itraconazole"])],
        "Generated from Grabb Ch. 80 (fungal infections section); PAS, periodic acid-Schiff", rowh=[11, 16, 13, 9])

# ---------- 5. Infection mimickers (Grabb Ch. 80 p2698-2699)
columns("Gen_ch080_infection_mimickers.png", "Mimickers of hand infection", "Distinguish infection from its mimickers: the treatments vary substantially",
        [("Pyoderma gangrenosum", "#f6d5d5"), ("Sweet syndrome\n(acute febrile neutrophilic dermatosis)", "#fde2c8"), ("Eosinophilic myositis", "#e8e1f3")],
        [("Presentation", ["Painful ulcerative skin lesions, rapid onset of malaise and arthralgias",
                           "Sudden-onset fever, leukocytosis, erythematous plaques or pustules infiltrated with neutrophils",
                           "Focal or diffuse; the focal form may present like a pyogenic infection of the hand"]),
         ("Clues", ["Inflammatory bowel disease (ulcerative colitis, Crohn disease), systemic lupus erythematosus; surgical manipulation may trigger worsening (pathergy)",
                    "Days after an upper respiratory or gastrointestinal infection or a vaccine; hematologic or visceral malignancy, inflammatory disease, pregnancy; elevated ESR or CRP",
                    "Muscle biopsy: mononuclear cells or eosinophils infiltrating muscle and supporting connective tissue; eosinophilia"]),
         ("Treatment", ["Diagnosis of exclusion; immunosuppression; avoid surgical manipulation",
                        "Systemic steroids or potassium iodide",
                        "High-dose steroids"])],
        "Generated from Grabb Ch. 80 (infection mimickers section)", rowh=[12, 17, 9])

# ---------- 6. Anthracycline extravasation (ASPS in-service rationale; Hoppe in-service review)
fig, ax = plt.subplots(figsize=(12, 6.6), dpi=150); W, H = 100, 54; ax.set_xlim(0, W); ax.set_ylim(0, H); ax.axis("off")
ax.text(50, 51.5, "Anthracycline (doxorubicin) extravasation", ha="center", fontsize=16, weight="bold")
box(ax, 1, 33, 47.5, 13, "#d9efd9", "Antidote: intravenous dexrazoxane\ngiven in the opposite arm", 12, True, 46)
box(ax, 51.5, 33, 47.5, 13, "#dbe9f6", "Also advocated: topical dimethyl sulfoxide (DMSO)", 12, False, 46)
box(ax, 1, 9, 47.5, 18, "#f6d5d5", "Cold compresses\nmay exacerbate the complication by venous constriction, which localizes the drug", 11.5, False, 46)
box(ax, 51.5, 9, 47.5, 18, "#f6d5d5", "Hot packs\nmay cause vasodilatation with further extravasation", 11.5, False, 46)
ax.text(50, 29.5, "Compresses in doxorubicin extravasation", ha="center", fontsize=11.5, weight="bold")
ax.text(50, 3.5, "Generated from the ASPS in-service rationale and the Hoppe in-service review", ha="center", fontsize=8.5, color="#555")
fig.savefig(OUT + "Gen_ch080_anthracycline_extravasation.png", bbox_inches="tight", facecolor="white"); plt.close(fig)

# ---------- 7. Spider bites (Review of PRS Ch. 22 p243)
columns("Gen_ch080_spider_bites.png", "Spider bites", "",
        [("Brown recluse spider", "#fde2c8"), ("Black widow spider", "#d0d0d0")],
        [("Venom", ["Dermonecrotic reaction: blistering, ischemia, ulceration at the bite site",
                    "Neurotoxin: severe muscle pain and cramping\nLate: abdominal pain, tremors, emesis, excessive salivation, shock"]),
         ("Treatment", ["Dapsone\nWatch for hematologic side effects",
                        "Calcium gluconate and benzodiazepines such as diazepam\nSpider antivenin can be used in immunocompromised patients"])],
        "Generated from Review of PRS Ch. 22 (spider bites)", colw_chars=44, rowh=[13, 12])
print("ok")
