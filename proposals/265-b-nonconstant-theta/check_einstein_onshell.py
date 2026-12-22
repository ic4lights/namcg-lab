"""On-shell Einstein form: Ein[G] = S with S = -nabla nabla ln rho + 1/2 G box ln rho + Tq - 1/2 G tr Tq (proposal 265).
Float check at random on-shell jets (J = dJ = 0 at p), plus a tooth (coefficient 1 instead of 1/2 on G box ln rho)."""
import numpy as np
from onshell2 import onshell
from fit_ricci2 import tensors

worst, tooth, tooth2, einmax = 0.0, [], [], []
for s in range(500, 512):
    g, _ = onshell(s)
    I, Q, _ = tensors(g)
    G, Gi, H, Ric = I['G'], I['Gi'], I['H'], I['Ric']
    Tq = 0.25 * Q['T1'] - 0.5 * Q['T2'] - 0.5 * Q['T4'] - Q['T5']
    box = np.trace(Gi @ H)
    R = np.trace(Gi @ Ric)
    Ein = Ric - 0.5 * G * R
    S = -H + 0.5 * G * box + Tq - 0.5 * G * np.trace(Gi @ Tq)
    S_bad = -H + 1.0 * G * box + Tq - 0.5 * G * np.trace(Gi @ Tq)
    einmax.append(np.abs(Ein).max())
    worst = max(worst, np.abs(Ein - S).max() / np.abs(Ein).max())
    tooth.append(np.abs(Ein - S_bad).max() / np.abs(Ein).max())
    S_bad2 = -H + 0.5 * G * box + Tq - 1.0 * G * np.trace(Gi @ Tq)
    tooth2.append(np.abs(Ein - S_bad2).max() / np.abs(Ein).max())
print(f'on-shell background Einstein tensor nonzero: min over jets of max|Ein| = {min(einmax):.3e}')
print(f'max rel |Ein - S| over 12 on-shell jets: {worst:.2e}')
print(f'TOOTH1 (coefficient 1 on G box ln rho): median rel residual {np.median(tooth):.2e}, max {max(tooth):.2e}')
print(f'TOOTH2 (coefficient 1 on G tr Tq): median rel residual {np.median(tooth2):.2e}, max {max(tooth2):.2e}')
