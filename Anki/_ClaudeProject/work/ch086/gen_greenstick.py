import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Polygon
import numpy as np
fig, ax = plt.subplots(figsize=(8, 3.6), dpi=200)
ax.set_xlim(0, 10); ax.set_ylim(0, 4.5); ax.axis("off")
# bone shaft, slightly bowed: two halves angled a little at the fracture (plastic bending of the intact cortex)
bone = "#efe6cf"; edge = "#5a4a2a"
left = Polygon([[0.6,1.4],[5.0,1.15],[5.0,2.55],[0.6,2.6]], closed=True, fc=bone, ec=edge, lw=2)
right = Polygon([[5.0,1.15],[9.4,1.4],[9.4,2.6],[5.0,2.55]], closed=True, fc=bone, ec=edge, lw=2)
ax.add_patch(left); ax.add_patch(right)
ax.plot([5.0,5.0],[1.26,2.45], color=bone, lw=3.2)  # hide the seam between halves
# medullary canal
ax.add_patch(Polygon([[0.9,1.75],[5.0,1.55],[9.1,1.75],[9.1,2.25],[5.0,2.2],[0.9,2.25]], closed=True, fc="#f8f3e6", ec="none"))
# crack from the top cortex down about two thirds of the width
xs = [4.85,5.1,4.9,5.15,4.95,5.1]; ys = [2.56,2.3,2.05,1.85,1.65,1.5]
ax.plot(xs, ys, color="#b0302a", lw=3)
ax.add_patch(Polygon([[4.8,2.6],[5.2,2.6],[5.0,2.45]], closed=True, fc="white", ec="none"))
ax.annotate("Fracture through one cortex", xy=(5.0,2.45), xytext=(5.0,3.85), ha="center", fontsize=13, color="#b0302a",
            arrowprops=dict(arrowstyle="->", color="#b0302a", lw=1.8))
ax.annotate("Opposite cortex intact", xy=(5.0,1.17), xytext=(5.0,0.25), ha="center", fontsize=13, color="#1f4e79",
            arrowprops=dict(arrowstyle="->", color="#1f4e79", lw=1.8))
ax.text(0.6, 4.25, "Greenstick fracture: incomplete fracture involving only one cortex", fontsize=12.5, weight="bold", color="#222")
plt.tight_layout(); plt.savefig("Cards/media_updates/Gen_ch086_greenstick_fracture.png", facecolor="white"); print("ok")
