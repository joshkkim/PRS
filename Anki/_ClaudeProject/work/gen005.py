# Generated diagrams for the ch005 figure rerun (Card Instructions 7, tier 3).
# Every label is copied from the source sentences on the card named in each block; nothing is added from memory.
import os, textwrap
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
OUT = os.path.expanduser("~/mnt/Anki/Cards/media_updates/")
EDGE = "#333333"
def wrap(s, n): return "\n".join("\n".join(textwrap.wrap(p, n)) if p else "" for p in s.split("\n"))
def box(ax, x, y, w, h, fc, txt, fs=12, bold=False, n=34):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.3,rounding_size=1.0", fc=fc, ec=EDGE, lw=1.1))
    ax.text(x + w / 2, y + h / 2, wrap(txt, n), ha="center", va="center", fontsize=fs, weight="bold" if bold else "normal", linespacing=1.25)
def arrow(ax, x0, y0, x1, y1): ax.annotate("", xy=(x1, y1), xytext=(x0, y0), arrowprops=dict(arrowstyle="-|>", lw=1.6, color=EDGE))
def chain(fname, title, steps, footer, colors=None, w=100, n=36):
    # vertical flow of boxes
    k = len(steps); H = 12 + k * 14
    fig, ax = plt.subplots(figsize=(8, H * 0.1), dpi=150); ax.set_xlim(0, w); ax.set_ylim(0, H); ax.axis("off")
    ax.text(w / 2, H - 3, title, ha="center", fontsize=15, weight="bold")
    y = H - 17
    for i, s in enumerate(steps):
        c = (colors or ["#dbe9f6"] * k)[i]
        box(ax, 15, y, 70, 9.5, c, s, 12, i == 0, n)
        if i < k - 1: arrow(ax, 50, y - 0.4, 50, y - 3.8)
        y -= 14
    ax.text(w / 2, 0.8, footer, ha="center", fontsize=8.5, color="#555")
    fig.savefig(OUT + fname, bbox_inches="tight", facecolor="white"); plt.close(fig)

# 1. s0i0w9qFiY - ASPS in-service rationale sentence on the card
chain("Gen_ch005_papaverine_mechanism.png", "Papaverine",
      ["Papaverine", "Phosphodiesterase inhibitor", "Increase in cyclic adenosine monophosphate (AMP) levels", "Smooth muscle relaxation in the vessels"],
      "Generated from the ASPS in-service rationale on the card")
# 2. P3LCJV7MG5 - ASPS in-service rationale
chain("Gen_ch005_sle_hypercoagulability.png", "Systemic lupus erythematosus (SLE)",
      ["Systemic lupus erythematosus (SLE)", "Antibodies against platelet membrane phospholipids", "Increasing adhesion and aggregation of platelets", "State of hypercoagulability"],
      "Generated from the ASPS in-service rationale on the card", ["#e8e1f3", "#e8e1f3", "#fde2c8", "#f6d5d5"])
# 3. QkgDlcwXCp - Grabb Ch. 5
chain("Gen_ch005_rtpa_salvage.png", "rt-PA in flap salvage",
      ["2.5-mg dose of rt-PA", "Injected into the arterial side of the flap circulation", "Flow not restored", "Dose can be repeated after 15 minutes"],
      "Generated from Grabb Ch. 5", ["#dbe9f6", "#dbe9f6", "#f6d5d5", "#dbe9f6"])
# 4. +Rt7ebIA8O - Grabb Ch. 5
chain("Gen_ch005_fogarty_thrombectomy.png", "Direct mechanical thrombectomy",
      ["Direct mechanical thrombectomy", "3-F Fogarty unicameral balloon", "At the proximal pedicle stump adjacent to the anastomosis"],
      "Generated from Grabb Ch. 5")
# 5. bYrmMMhEw5 - Grabb Ch. 5
chain("Gen_ch005_restrictive_transfusion.png", "Restrictive transfusion strategy",
      ["Restrictive transfusion strategy", "Hg level under 7 g/dL or clinically symptomatic", "Reduces associated morbidity and hospital costs"],
      "Generated from Grabb Ch. 5 (\"Hg\" as printed)")

# 6. lB9ahXDhxe - Michigan Ch. 6 and Janis Ch. 8
fig, ax = plt.subplots(figsize=(10, 5.6), dpi=150); W, H = 100, 56; ax.set_xlim(0, W); ax.set_ylim(0, H); ax.axis("off")
ax.text(50, 53, "Dextran", ha="center", fontsize=15, weight="bold")
box(ax, 2, 22, 44, 24, "#dbe9f6", "Actions (Michigan)\n\nvolume expander\ninhibits platelet aggregation\nmodifies fibrin", 12, False, 40)
box(ax, 54, 22, 44, 24, "#f6d5d5", "Adverse effects\n\nflash pulmonary edema (Michigan)\nacute renal failure (Michigan)\nanaphylaxis (Janis)\nnephrotoxicity (Janis)", 12, False, 40)
ax.text(50, 2, "Generated from Michigan Ch. 6 and Janis Ch. 8", ha="center", fontsize=8.5, color="#555")
fig.savefig(OUT + "Gen_ch005_dextran.png", bbox_inches="tight", facecolor="white"); plt.close(fig)

# 7. CQwYKOcuka - ASPS in-service rationale and Grabb Ch. 5
fig, ax = plt.subplots(figsize=(11, 4.6), dpi=150); ax.set_xlim(-2, 30); ax.set_ylim(-4, 10); ax.axis("off")
ax.text(14, 9.3, "Timing of microvascular thrombosis", ha="center", fontsize=15, weight="bold")
ax.plot([0, 26], [3, 3], color=EDGE, lw=2); ax.annotate("", xy=(27, 3), xytext=(25.5, 3), arrowprops=dict(arrowstyle="-|>", lw=2, color=EDGE))
for t, lab in [(0, "Completion of\nthe anastomosis"), (12, "12 hours"), (24, "24 hours")]:
    ax.plot([t, t], [2.4, 3.6], color=EDGE, lw=2); ax.text(t, 1.6, lab, ha="center", va="top", fontsize=11)
ax.add_patch(FancyBboxPatch((0.2, 4.2), 11.6, 2.6, boxstyle="round,pad=0.2", fc="#fde2c8", ec=EDGE))
ax.text(6, 5.5, "Head and neck reconstruction:\nthrombosis most likely within 12 hours", ha="center", va="center", fontsize=10.5)
ax.add_patch(FancyBboxPatch((12.2, 4.2), 11.6, 2.6, boxstyle="round,pad=0.2", fc="#f6d5d5", ec=EDGE))
ax.text(18, 5.5, "Nearly 90% of all thromboses\noccur within 24 hours", ha="center", va="center", fontsize=10.5)
ax.text(14, -2.4, "Most commonly, thromboses occur as a result of technical issues", ha="center", fontsize=11, style="italic")
ax.text(14, -3.8, "Generated from the ASPS in-service rationale and Grabb Ch. 5 on the card", ha="center", fontsize=8.5, color="#555")
fig.savefig(OUT + "Gen_ch005_thrombosis_timing.png", bbox_inches="tight", facecolor="white"); plt.close(fig)

# 8. vnU8I?Z:b; - ASPS in-service rationale (Bui et al.)
fig, ax = plt.subplots(figsize=(8, 5.4), dpi=150)
labs = ["Arterial thrombosis", "Venous thrombosis", "Hematoma"]; vals = [40, 71, 90]
b = ax.bar(labs, vals, color=["#c0392b", "#2c6fbb", "#7f8c8d"], width=0.6)
for r, v in zip(b, vals): ax.text(r.get_x() + r.get_width() / 2, v + 2, f"{v}%", ha="center", fontsize=13, weight="bold")
ax.set_ylim(0, 105); ax.set_ylabel("Salvage rate", fontsize=12); ax.set_title("Flap salvage rates (Bui et al.)", fontsize=15, weight="bold")
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.tick_params(labelsize=11)
fig.text(0.5, -0.02, "Generated from the ASPS in-service rationale on the card", ha="center", fontsize=8.5, color="#555")
fig.savefig(OUT + "Gen_ch005_salvage_rates.png", bbox_inches="tight", facecolor="white"); plt.close(fig)

# 9. RZ49VJj6By - ASPS in-service rationale
fig, ax = plt.subplots(figsize=(10, 4.8), dpi=150); W, H = 100, 48; ax.set_xlim(0, W); ax.set_ylim(0, H); ax.axis("off")
ax.text(50, 45, "tPA as an adjunct to microanastomotic revision", ha="center", fontsize=15, weight="bold")
box(ax, 2, 14, 44, 22, "#dbe9f6", "Subsequent fat necrosis\n\ndecreased rate", 13, False, 40)
box(ax, 54, 14, 44, 22, "#eeeeee", "Flap salvage rates\n\nno effect", 13, False, 40)
ax.text(50, 2, "Generated from the ASPS in-service rationale on the card", ha="center", fontsize=8.5, color="#555")
fig.savefig(OUT + "Gen_ch005_tpa_revision.png", bbox_inches="tight", facecolor="white"); plt.close(fig)
print("done")
