"""Off-default coverage for the first-order small-ball curvature about nonconstant on-shell backgrounds (proposal 265).
Backgrounds: exact, on shell at p, slice x^1=0 with K(p)=0; anisotropic (random theta1,theta2) and isotropic (theta1=theta2);
gradient scales s in {1/10, 1/2, 1}; perturbations: 3 random null-space projections each (float).
Reports delta R_Pi, -2 delta Ein(n,n), their relative difference (Gauss, must be ~1e-12 or below) and |delta R_Pi|.
Constant-block control s=0 must give |delta R_Pi| ~ 1e-14."""
from fractions import Fraction as F
import random
import numpy as np
import variation2 as V2

def run():
    rows = []
    for seed in (5, 8, 21):
        for iso in (False, True):
            for s in (F(0), F(1, 10), F(1, 2), F(1)):
                if iso:
                    t = F(random.Random(seed).randint(2, 9), 4)
                    bg = V2.background_theta(seed, s, True, t, t)
                else:
                    bg = V2.background(seed, s, True)
                for k in range(3):
                    u = np.random.default_rng(100 * seed + k).normal(size=4 * len(V2.V.PMONS))
                    dR, m2E, cres, K = V2.first_variation(bg, u)
                    rel = abs(dR - m2E) / max(abs(dR), 1e-300)
                    rows.append((seed, iso, float(s), k, dR, m2E, rel, cres))
                    print(f'seed={seed} iso={iso} s={float(s):.2f} k={k}: dRpi={dR: .6e} -2dEin_nn={m2E: .6e} rel={rel:.1e} cres={cres:.1e}', flush=True)
    nz = [r for r in rows if r[2] > 0]
    print(f'SUMMARY nonconstant cases: {len(nz)}, min|dRpi| = {min(abs(r[4]) for r in nz):.3e}, max Gauss rel = {max(r[6] for r in nz):.1e}')
    z = [r for r in rows if r[2] == 0]
    print(f'SUMMARY constant-block controls: {len(z)}, max|dRpi| = {max(abs(r[4]) for r in z):.1e}')
    return rows


if __name__ == '__main__':
    run()
