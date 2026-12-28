"""worst_316.py - the tightest relative error of the three identities over a wide
point list, including the off-default epsilon and every lattice-refinement point used
in verify_316.py Part 6.  This is the source of the accuracy statement quoted in
proposal-r2 (review-r1 finding m7: "verified to 1e-13" was too strong).

Run from this directory:   python -I worst_316.py
Deps: numpy, scipy (as verify_316.py).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import numpy as np  # noqa: E402
import verify_316 as V  # noqa: E402

POINTS = [
    (1, 8, 2, 0.3), (1, 12, 3, 0.7), (1, 16, 3, 0.3), (1, 32, 3, 0.3),
    (1, 64, 6, 0.1), (1, 64, 6, 0.3), (1, 64, 6, 0.5), (1, 64, 6, 1.0),
    (2, 6, 1, 0.3), (2, 6, 1, 0.5), (2, 8, 1, 0.3), (2, 12, 1, 0.3),
    (3, 5, 1, 0.3), (3, 5, 1, 0.4), (3, 6, 1, 0.3), (3, 8, 1, 0.3),
]

worst = {"C_0 reduction": (0.0, None), "J_0 reduction": (0.0, None), "<N> = Shale": (0.0, None)}

for (d, n, m, eps) in POINTS:
    b = V.build(d, n, m, eps)
    N = b["N"]
    Z = np.zeros((N, N))
    Ceps = b["Om"].T @ b["C0"] @ b["Om"]
    Cdir = np.block([[b["Mm12"], Z], [Z, b["M12"]]])
    Je = np.block([[Z, b["M12"]], [-b["Mm12"], Z]])
    r1 = float(np.max(np.abs(Ceps - Cdir)) / np.max(np.abs(Cdir)))
    r2 = float(np.max(np.abs(b["Om"].T @ b["J0"] @ b["Om"] - Je)) / np.max(np.abs(Je)))
    Nm = V.mean_number(b, Ceps)
    Sh = V.shale(b, V.beta_of(b))
    r3 = float(abs(Nm - Sh) / max(1e-300, abs(Sh)))
    for k, r in zip(worst, (r1, r2, r3)):
        if r > worst[k][0]:
            worst[k] = (r, (d, n, m, eps))
    print("d=%d n=%3d m=%2d eps=%.1f  rel(C)=%.3e  rel(J)=%.3e  rel(<N>)=%.3e"
          % (d, n, m, eps, r1, r2, r3))

print()
allr = 0.0
for k, (r, pt) in worst.items():
    print("worst  %-14s rel = %.3e   at (d=%d n=%d m=%d eps=%.1f)" % (k, r, pt[0], pt[1], pt[2], pt[3]))
    allr = max(allr, r)
print("worst over all three identities: %.3e  ->  accurate to 1e-%d or better"
      % (allr, int(np.floor(-np.log10(allr)))))