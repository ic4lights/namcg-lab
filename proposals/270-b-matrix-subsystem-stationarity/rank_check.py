"""Proposal 270, Lemma R input: on the admissible directions (delta rho = 0 to 2nd order and delta J = 0 to
1st order at p), the map direction -> delta omega(p) has image equal to the 5-dim tangent of the level set
Pf(omega) = Pf(omega(p)). Prints the singular values of the image and the angle between the annihilator of the
image and grad Pf(omega(p)) (must be ~0). Usage: python rank_check.py [seeds...]"""
import sys
import random
from fractions import Fraction as F
import numpy as np
import variation as V
import variation2 as V2
from jet2 import Geo

PAIRS = [(a, c) for a in range(4) for c in range(a + 1, 4)]


def grad_pf(w):
    # Pf = w01 w23 - w02 w13 + w03 w12
    g = {(0, 1): w[2][3], (2, 3): w[0][1], (0, 2): -w[1][3], (1, 3): -w[0][2], (0, 3): w[1][2], (1, 2): w[0][3]}
    return np.array([float(g[p]) for p in PAIRS])


def run(seeds):
    worst = 0.0
    for seed in seeds:
        for iso in (False, True):
            for s in (F(0), F(1, 10), F(1, 2), F(1)):
                if iso:
                    t = F(random.Random(seed).randint(2, 9), 4)
                    bg = V2.background_theta(seed, s, True, t, t)
                else:
                    bg = V2.background(seed, s, True)
                npert = 4 * len(V.PMONS)
                zero = [0.0] * npert
                cons = lambda v: V.constraints(Geo(V.omega_jets(bg, v, V.PMONS)))
                b = np.array(cons(zero))
                A = np.array([np.array(cons([1.0 if i == k else 0.0 for i in range(npert)])) - b
                              for k in range(npert)]).T
                _, sv, Vt = np.linalg.svd(A)
                r = int((sv > 1e-9 * sv[0]).sum())
                N = Vt[r:].T
                W = np.array([[V.coef(V.omega_jets(bg, list(N[:, c]), V.PMONS)[a][d], (), 1) for (a, d) in PAIRS]
                              for c in range(N.shape[1])])
                u, sw, vt = np.linalg.svd(W)
                ann = vt[-1]
                gp = grad_pf(bg[0])  # omega(p) = w0 (varpi_bar has no linear part)
                ang = 1 - abs(ann @ gp) / np.linalg.norm(gp)
                worst = max(worst, ang)
                print(f'seed={seed} iso={iso} s={float(s):.2f} sv(domega(p))={np.array2string(sw / sw[0], precision=2)} '
                      f'1-|cos(annihilator, grad Pf)|={ang:.1e}', flush=True)
    print(f'SUMMARY max 1-|cos| = {worst:.1e} (annihilator of the image is grad Pf; image rank 5)')


if __name__ == '__main__':
    run([int(a) for a in sys.argv[1:]] or [5, 8, 21])
