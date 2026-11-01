# Generated diagrams for the 2026-10-25 close-out of the ch092, ch035 and ch087 figure reruns (Card Instructions 7, tier 3).
# Every label is copied from a source sentence that sits on the card carrying the diagram (cited in each footer). Nothing from memory.
import os, textwrap
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
OUT = os.path.expanduser("~/mnt/Anki/Cards/media_updates/")
EDGE = "#333333"
def wrap(s, n): return "\n".join("\n".join(textwrap.wrap(p, n)) if p else "" for p in s.split("\n"))
def box(ax, x, y, w, h, fc, txt, fs=11, bold=False, n=40, ha="center"):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.3,rounding_size=1.0", fc=fc, ec=EDGE, lw=1.1))
    tx = x + w / 2 if ha == "center" else x + 1.2
    ax.text(tx, y + h / 2, wrap(txt, n), ha=ha, va="center", fontsize=fs, weight="bold" if bold else "normal", linespacing=1.25)
def arrow(ax, x0, y0, x1, y1, lw=1.8): ax.annotate("", xy=(x1, y1), xytext=(x0, y0), arrowprops=dict(arrowstyle="-|>", lw=lw, color="#222"))
def canvas(w, h, W=100, H=60):
    fig, ax = plt.subplots(figsize=(w, h), dpi=150); ax.set_xlim(0, W); ax.set_ylim(0, H); ax.axis("off"); return fig, ax
def save(fig, name): fig.savefig(OUT + name, bbox_inches="tight", facecolor="white"); plt.close(fig)

# ---------- ch092 1. Athetoid movement (Grabb Ch. 92; Janis Ch. 82 - both on F07gmypq9T)
fig, ax = canvas(12, 5.6, H=50)
ax.text(50, 47.5, "Athetoid movement and tendon transfer", ha="center", fontsize=16, weight="bold")
box(ax, 1, 24, 30, 15, "#e8e1f3", "Athetoid movements of the upper extremities", 12, True, 26)
box(ax, 36, 24, 30, 15, "#fff3c4", "Forceful or uncontrolled movements can abruptly disrupt tendon transfers", 11, False, 28)
box(ax, 71, 24, 28, 15, "#f6d5d5", "High risk for failure", 12.5, True, 24)
arrow(ax, 31.6, 31.5, 35.4, 31.5); arrow(ax, 66.6, 31.5, 70.4, 31.5)
box(ax, 1, 5, 98, 12, "#ffffff", "Athetoid movement: involuntary movement that varies from spastic to flaccid\nTendon transfers typically too unpredictable to be useful (Janis)", 11, False, 100)
ax.text(50, 0.6, "Generated from Grabb Ch. 92 and Janis Ch. 82", ha="center", fontsize=8.5, color="#555")
save(fig, "Gen_ch092_athetoid_movement.png")

# ---------- ch092 2. Advanced age (Grabb Ch. 92; Janis Ch. 82 - both on PpdAe3dKou)
fig, ax = canvas(12, 5.0, H=44)
ax.text(50, 41.5, "Advanced age and tendon transfer", ha="center", fontsize=16, weight="bold")
box(ax, 1, 14, 26, 18, "#e8e1f3", "Advanced age", 13, True, 20)
box(ax, 34, 24, 34, 9, "#fff3c4", "Retraining is considered more difficult", 11.5, False, 34)
box(ax, 34, 11, 34, 9, "#fff3c4", "Outcomes may be less predictable", 11.5, False, 34)
box(ax, 75, 14, 24, 18, "#fde2c8", "Relative contraindication to tendon transfer", 12, True, 20)
arrow(ax, 27.6, 25, 33.4, 28.5); arrow(ax, 27.6, 21, 33.4, 15.5); arrow(ax, 68.6, 28.5, 74.4, 25); arrow(ax, 68.6, 15.5, 74.4, 21)
ax.text(50, 3.5, "Generated from Grabb Ch. 92 and Janis Ch. 82", ha="center", fontsize=8.5, color="#555")
save(fig, "Gen_ch092_advanced_age.png")

# ---------- ch092 3. Steindler tissue equilibrium (Green's Ch. 31 sentence added to HX4x60iiNI)
fig, ax = canvas(12, 6.4, H=56)
ax.text(50, 53.5, "Steindler's \"tissue equilibrium\"", ha="center", fontsize=16, weight="bold")
ax.text(50, 49, "No transfer should be done until the local tissues are in optimal condition", ha="center", fontsize=11, style="italic", color="#333")
for i, t in enumerate(["Soft tissue induration has resolved", "The wounds have matured", "The joints are supple", "The scars are as soft as they are likely to become"]):
    box(ax, 1 + i * 24.75, 30, 22.5, 12, "#d9efd9", t, 11, False, 20)
for i in range(4): arrow(ax, 12.25 + i * 24.75, 29.4, 50, 22.6, 1.2)
box(ax, 30, 13, 40, 9, "#dbe9f6", "Tendon transfer", 13, True, 30)
box(ax, 1, 1.5, 98, 7.5, "#f6d5d5", "Performing tendon transfers, or any elective operation, before tissue equilibrium has been reached is to invite disaster", 10.5, False, 110)
ax.text(50, -1.5, "Generated from Green's Ch. 31", ha="center", fontsize=8.5, color="#555")
save(fig, "Gen_ch092_tissue_equilibrium.png")

# ---------- ch092 4. Median-ulnar interconnections (Grabb Ch. 92; Michigan Ch. 38 - both on sMLCbLl5TI). Box schematic, not anatomy.
fig, ax = canvas(12, 6.6, H=58)
ax.text(50, 55.5, "Median and ulnar nerve connections", ha="center", fontsize=16, weight="bold")
for x, lab, c in [(14, "Median nerve", "#dbe9f6"), (70, "Ulnar nerve", "#fde2c8")]:
    box(ax, x, 44, 20, 7, c, lab, 12.5, True, 16)
    ax.plot([x + 10, x + 10], [43.3, 3], color="#888", lw=6, solid_capstyle="round", zorder=0)
box(ax, 1, 28, 11, 8, "#eeeeee", "Forearm", 11.5, True, 10)
box(ax, 1, 9, 11, 8, "#eeeeee", "Palm", 11.5, True, 10)
arrow(ax, 25, 33, 79, 33, 2.2)
box(ax, 36, 35.5, 32, 6, "#ffffff", "Martin-Gruber anastomosis", 11.5, True, 30)
ax.text(52, 29.5, "median nerve crosses over to contribute to the ulnar nerve", ha="center", fontsize=10)
arrow(ax, 79, 14, 25, 14, 2.2)
box(ax, 36, 16.5, 32, 6, "#ffffff", "Riche-Cannieu anastomosis", 11.5, True, 30)
ax.text(52, 10.5, "more distal: ulnar fibers contribute to the median nerve branches", ha="center", fontsize=10)
ax.text(50, 0.3, "Generated from Grabb Ch. 92 and Michigan Ch. 38; a schematic of the connections, not of their anatomic course", ha="center", fontsize=8.5, color="#555")
save(fig, "Gen_ch092_median_ulnar_connections.png")

def rangebar(ax, y, lo, hi, lab, c, xmax, dot=None, dotlab=None, sx=lambda v: v):
    X = lambda v: 22 + v / xmax * 74
    ax.add_patch(FancyBboxPatch((X(lo), y - 1.6), X(hi) - X(lo), 3.2, boxstyle="round,pad=0,rounding_size=0.8", fc=c, ec=EDGE, lw=1))
    ax.text(21, y, lab, ha="right", va="center", fontsize=10.5, weight="bold")
    ax.text(X(lo), y - 3.6, f"{lo:g}%", ha="center", fontsize=10); ax.text(X(hi), y - 3.6, f"{hi:g}%", ha="center", fontsize=10)
    if dot is not None:
        ax.plot([X(dot)], [y], "o", ms=11, mfc="#222", mec="white", mew=1.5, zorder=5)
        ax.text(X(dot), y + 3.2, dotlab, ha="center", fontsize=10.5, weight="bold")
def axis(ax, y, xmax, step):
    X = lambda v: 22 + v / xmax * 74
    ax.plot([X(0), X(xmax)], [y, y], color="#555", lw=1)
    for v in range(0, xmax + 1, step):
        ax.plot([X(v), X(v)], [y - 0.7, y + 0.7], color="#555", lw=1); ax.text(X(v), y - 3, f"{v}%", ha="center", fontsize=9, color="#555")

# ---------- ch035 1. Cervical spine injury with mandible fractures (ASPS in-service rationale on oA7Ebw+vIS)
fig, ax = canvas(12, 4.2, H=36)
ax.text(50, 33.5, "Cervical spine injury with mandible fractures", ha="center", fontsize=16, weight="bold")
rangebar(ax, 19, 4.4, 10, "Reported range", "#fde2c8", 12, dot=5.1, dotlab="Isolated mandible fracture: 5.1%")
axis(ax, 8, 12, 2)
ax.text(50, 0.8, "Generated from the ASPS in-service rationale", ha="center", fontsize=8.5, color="#555")
save(fig, "Gen_ch035_cspine_mandible_fracture.png")

# ---------- ch035 2. Cervical spine injury and facial injury (Janis Ch. 35 on CWwJO69GwB)
fig, ax = canvas(12, 5.6, H=48)
ax.text(50, 45.5, "Cervical spine injury and facial injury", ha="center", fontsize=16, weight="bold")
rangebar(ax, 33, 1, 4, "Facial injuries with\ncervical spine injury", "#dbe9f6", 30)
rangebar(ax, 21, 10, 25, "Cervical spine diagnosis\ndelayed", "#f6d5d5", 30)
axis(ax, 12, 30, 5)
box(ax, 10, 1.5, 80, 5.5, "#fff3c4", "Spinal precautions should be used with every patient", 11.5, True, 80)
ax.text(50, -1.6, "Generated from Janis Ch. 35", ha="center", fontsize=8.5, color="#555")
save(fig, "Gen_ch035_cspine_facial_injury.png")

# ---------- ch087 1. Antibiotic prophylaxis in clean hand surgery (ASPS in-service rationale on ROkNjnmUY8)
fig, ax = canvas(12, 5.0, H=44)
ax.text(50, 41.5, "Prophylactic antibiotics in clean hand surgery", ha="center", fontsize=16, weight="bold")
box(ax, 1, 20, 34, 13, "#dbe9f6", "Clean hand surgery cases lasting less than 2 hours", 12, True, 30)
box(ax, 44, 20, 55, 13, "#d9efd9", "Prophylactic antibiotics are not necessary\n(Level I evidence)", 12, True, 46)
arrow(ax, 35.6, 26.5, 43.4, 26.5)
box(ax, 1, 3, 98, 11, "#fff3c4", "Diabetes and surgical infection risk: there has been concern, but this has not been demonstrated in larger studies with multivariate analyses", 11, False, 100)
ax.text(50, -0.6, "Generated from the ASPS in-service rationale", ha="center", fontsize=8.5, color="#555")
save(fig, "Gen_ch087_antibiotic_prophylaxis.png")
print("ok")
