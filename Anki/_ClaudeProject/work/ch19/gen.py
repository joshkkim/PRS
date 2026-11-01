# Generated diagrams for ch 19 (Card Instructions section 7, tier 3). Every label is copied from the source passage named in the caption.
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
import os
OUT = os.path.expanduser("~/mnt/Anki/Cards/media_updates")
import textwrap
def box(ax, x, y, w, h, text, fc="#eef3fb", ec="#2b5797", fs=11, bold=False):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.02", fc=fc, ec=ec, lw=1.4))
    width = max(10, int(w * 92 / fs))
    t = "\n".join(textwrap.fill(p, width) for p in text.split("\n"))
    ax.text(x + w / 2, y + h / 2, t, ha="center", va="center", fontsize=fs, fontweight="bold" if bold else "normal")
def fig(w=10, h=6):
    f, ax = plt.subplots(figsize=(w, h), dpi=150); ax.set_xlim(0, 10); ax.set_ylim(0, 6); ax.axis("off"); return f, ax
def save(f, name): f.savefig(f"{OUT}/{name}.png", bbox_inches="tight", facecolor="white"); plt.close(f); print("saved", name)

# 1. Parkland (Grabb Ch. 19)
f, ax = fig()
ax.text(5, 5.75, "Burn resuscitation: the Parkland formula", ha="center", fontsize=15, fontweight="bold")
box(ax, 0.3, 4.45, 9.4, 0.85, "Resuscitate with fluids: adults with burns over 15% TBSA, children with burns exceeding 10% TBSA", fs=12)
box(ax, 0.3, 3.25, 9.4, 0.85, "Ringer lactate 4 mL/kg body weight/TBSA burn in the first 24 hours", fc="#fff4e0", ec="#c77700", fs=13, bold=True)
ax.annotate("", xy=(9.7, 2.55), xytext=(0.3, 2.55), arrowprops=dict(arrowstyle="->", lw=2))
for x, t in [(0.3, "0 h"), (3.43, "8 h"), (9.6, "24 h")]: ax.text(x, 2.2, t, ha="center", fontsize=11)
box(ax, 0.3, 1.25, 3.0, 0.8, "Half: first 8 hours", fc="#fde2e2", ec="#b22222", fs=12, bold=True)
box(ax, 3.5, 1.25, 6.2, 0.8, "Remaining half: next 16 hours", fc="#e2f2e2", ec="#2e7d32", fs=12, bold=True)
box(ax, 0.3, 0.05, 4.5, 0.95, "Colloids not administered for the first 12 to 24 hours", fs=11)
box(ax, 5.2, 0.05, 4.5, 0.95, "Aim for a urinary output of 0.5 to 1 mL/kg body weight/hour", fs=11)
save(f, "Gen_ch019_parkland")

# 2. CO and cyanide (Grabb Ch. 19)
f, ax = fig(10, 6)
ax.text(5, 5.75, "Carbon monoxide and cyanide after smoke inhalation", ha="center", fontsize=15, fontweight="bold")
box(ax, 0.2, 4.4, 4.6, 0.95, "CO binds to hemoglobin 240 times more strongly than oxygen", fs=12)
box(ax, 5.2, 4.4, 4.6, 0.95, "In CO poisoning, PaO2 remains normal", fs=12)
box(ax, 0.2, 3.0, 9.6, 0.95, "Standard pulse oximeters are of little use: use CO-oximetry (blood gas analyzer or pulse CO-oximeter)", fs=12)
box(ax, 0.2, 1.6, 4.6, 1.0, "Carboxyhemoglobin half-life\n250 min on normal air", fc="#fde2e2", ec="#b22222", fs=12)
box(ax, 5.2, 1.6, 4.6, 1.0, "Carboxyhemoglobin half-life\n40 min on 100% oxygen", fc="#e2f2e2", ec="#2e7d32", fs=12, bold=True)
box(ax, 0.2, 0.1, 9.6, 1.1, "Cyanide toxicity: consider with lactic acidosis nonresponsive to oxygen therapy\nTreated by hydroxocobalamin and sodium thiosulphate", fc="#fff4e0", ec="#c77700", fs=12)
save(f, "Gen_ch019_co_cyanide")

# 3. Hypermetabolism and nutrition (Grabb Ch. 19; Curreri from the in-service rationale)
f, ax = fig(10, 6.6); ax.set_ylim(0, 6.6)
ax.text(5, 6.35, "Burn hypermetabolism and nutrition", ha="center", fontsize=15, fontweight="bold")
box(ax, 0.2, 5.0, 9.6, 1.0, "Energy expenditure 2.5 to 3.5 times that of nonburn controls\nmay persist up to 3 years after the burns", fc="#fde2e2", ec="#b22222", fs=12, bold=True)
box(ax, 0.2, 3.65, 9.6, 1.0, "Early excision and closure: the most important method\n40% decrease in metabolic rate with total excision and cover within 3 days", fc="#e2f2e2", ec="#2e7d32", fs=12)
box(ax, 0.2, 2.3, 4.6, 1.0, "Propranolol: nonselective β-antagonist\ndecreases heart rate, cardiac work, resting energy expenditure", fs=10.5)
box(ax, 5.2, 2.3, 4.6, 1.0, "Oxandrolone 0.1 mg/kg every 12 hours\nmaintained lean body mass", fs=11)
box(ax, 0.2, 0.95, 4.6, 1.0, "Enteral nutrition recommended over parenteral", fc="#fff4e0", ec="#c77700", fs=11)
box(ax, 5.2, 0.95, 4.6, 1.0, "Protein intake around 2 g/kg body weight/day", fc="#fff4e0", ec="#c77700", fs=11)
box(ax, 0.2, 0.05, 9.6, 0.65, "Curreri formula: 25 kCal/kg/day + 40 kCal/%TBSA/day", fs=11)
save(f, "Gen_ch019_hypermetabolism")

# 4. Frostbite (in-service rationale; Grabb Ch. 19)
f, ax = fig(10, 5.2); ax.set_ylim(0, 5.2)
ax.text(5, 4.95, "Frostbite treatment", ha="center", fontsize=15, fontweight="bold")
box(ax, 0.2, 3.5, 9.6, 1.0, "Rapid rewarming: water bath at 104 to 108 °F (40 to 42 °C)  [in-service rationale]\nwater bath at 37°C to 39°C for 30 minutes  [Grabb]", fc="#fde2e2", ec="#b22222", fs=12)
box(ax, 0.2, 2.2, 4.6, 0.95, "Thrombolytics improve salvage if used within the first 24 hours after injury", fs=11)
box(ax, 5.2, 2.2, 4.6, 0.95, "Ibuprofen: antiprostaglandin activity", fs=12)
box(ax, 0.2, 0.9, 9.6, 0.95, "Early and aggressive debridement and amputation are avoided: delayed amputation for gangrene", fc="#e2f2e2", ec="#2e7d32", fs=12)
save(f, "Gen_ch019_frostbite")
