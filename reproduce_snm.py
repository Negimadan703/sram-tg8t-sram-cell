#!/usr/bin/env python3
"""Reproduce the VTC plot and Hold SNM calculation from exported Cadence CSV data.

Input:  testing/data/tgate1.csv (DC sweep export: V(Q) -> V(QB), 0..1.8 V)
Output: docs/diagrams/vtc-curve.png, docs/diagrams/snm-butterfly.png
        Console prints VM and Hold SNM.
"""
import csv, os, math, bisect

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = os.path.dirname(os.path.abspath(__file__))
CSV = os.path.join(ROOT, "testing", "data", "tgate1.csv")
OUT = os.path.join(ROOT, "docs", "diagrams")
os.makedirs(OUT, exist_ok=True)

rows = list(csv.reader(open(CSV, encoding="utf-8-sig")))
d = [[float(v) for v in r] for r in rows[1:] if r]
# columns: /QB X, /QB Y, Q vs QB X (Vin), Q vs QB Y (Vout), QB vs Q X, QB vs Q Y
vin = [r[2] for r in d]
vout = [r[3] for r in d]

# Switching threshold VM (unity-gain crossing Vout = Vin)
VM = None
for i in range(1, len(vin)):
    f0 = vout[i - 1] - vin[i - 1]
    f1 = vout[i] - vin[i]
    if f0 * f1 <= 0:
        VM = vin[i - 1] + (0 - f0) * (vin[i] - vin[i - 1]) / (f1 - f0)
        break

# VTC plot
plt.figure(figsize=(6, 5))
plt.plot(vin, vout, "b-", linewidth=2, label="VTC: V(QB) vs V(Q)")
plt.plot([0, 1.8], [0, 1.8], "k--", linewidth=1, label="Vout = Vin")
if VM:
    plt.plot([VM], [VM], "ro", label=f"VM ≈ {VM:.3f} V")
plt.xlabel("Input V(Q) (V)")
plt.ylabel("Output V(QB) (V)")
plt.title("TG-SRAM Inverter DC VTC (from tgate1.csv)")
plt.grid(True, alpha=0.3)
plt.legend()
plt.xlim(0, 1.8); plt.ylim(0, 1.85)
plt.tight_layout()
plt.savefig(os.path.join(OUT, "vtc-curve.png"), dpi=180)
plt.close()

# Butterfly / Hold SNM via 45-degree rotation
A = [(r[2], r[3]) for r in d]
B = [(r[3], r[2]) for r in d]  # mirrored
rA = sorted((((x - y) / math.sqrt(2)), ((x + y) / math.sqrt(2))) for x, y in A)
us = [p[0] for p in rA]
vs = [p[1] for p in rA]

def v_of_u(u):
    if u < us[0] or u > us[-1]:
        return None
    i = bisect.bisect_left(us, u)
    if i == 0:
        return vs[0]
    t = (u - us[i - 1]) / (us[i] - us[i - 1] + 1e-18)
    return vs[i - 1] + t * (vs[i] - vs[i - 1])

best = 0.0
bu = 0.0
lo, hi = -us[-1], -us[0]
for k in range(4001):
    u = lo + (hi - lo) * k / 4000
    a = v_of_u(u); b = v_of_u(-u)
    if a is None or b is None:
        continue
    g = abs(a - b)
    if g > best:
        best = g; bu = u
snm = best / math.sqrt(2)  # volts

# draw square on the upper-left lobe
plt.figure(figsize=(6, 5.5))
plt.plot([p[0] for p in A], [p[1] for p in A], "b-", linewidth=2, label="VTC1 (Q -> QB)")
plt.plot([p[0] for p in B], [p[1] for p in B], "r-", linewidth=2, label="VTC2 (QB -> Q, mirrored)")
u0 = -abs(bu)
va, vb = v_of_u(u0), v_of_u(-u0)
if va is not None and vb is not None:
    top, bot = max(va, vb), min(va, vb)
    side = top - bot
    def unrot(u, vv): return ((u + vv) / math.sqrt(2), (vv - u) / math.sqrt(2))
    corners_r = [(u0, bot), (u0 + side, bot), (u0 + side, top), (u0, top), (u0, bot)]
    corners = [unrot(u, vv) for u, vv in corners_r]
    plt.plot([c[0] for c in corners], [c[1] for c in corners], "g-", linewidth=2,
             label=f"Max inscribed square (SNM={snm*1000:.1f} mV)")
plt.xlabel("V(Q) (V)")
plt.ylabel("V(QB) (V)")
plt.title("TG-SRAM Butterfly Curve & Hold SNM (45° rotation)")
plt.grid(True, alpha=0.3)
plt.legend(loc="lower left", fontsize=8)
plt.xlim(0, 1.85); plt.ylim(0, 1.85)
plt.gca().set_aspect("equal", adjustable="box")
plt.tight_layout()
plt.savefig(os.path.join(OUT, "snm-butterfly.png"), dpi=180)
plt.close()

print(f"VM (unity crossing) = {VM:.6f} V" if VM else "VM not found")
print(f"Hold SNM = {snm*1000:.2f} mV ({snm/1.8*100:.2f}% of 1.8 V)")
print("Wrote docs/diagrams/vtc-curve.png and docs/diagrams/snm-butterfly.png")
