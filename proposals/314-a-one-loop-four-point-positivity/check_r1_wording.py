"""314 r2 (F1/R1): is the single-wave species-trace sentence accurate?

The r1 sentence and the reviewer's R1 replacement both attach the value 3/2 to "the unit generator of the
plane of Theta p and a".  What enters Gamma^(4) for a single real wave is the weighted species trace of the
product of the four legs' generator matrices, and every leg carries the SAME simple bivector
B = (Theta p) ^ a (Theta p lives in the first four coordinate blocks, a in the last six, so the two vectors
are orthogonal and B is simple).  This script checks, for the IKKT content (10,16):

  C1  sum_i w_i tr((Sigma_i^{ab})^4) = 3/2 for EVERY coordinate pair (a,b)   (the reviewer's formula)
  C1b the split: 2 from the vector, -1/2 from the spinor
  C2  sum_i w_i tr(B_i^4) = (3/2)|Theta p|^4 |a|^4 for a simple bivector B    (the object that enters)
  C3  B is simple: rank 2, B^2 = -|Theta p|^2|a|^2 P (P the projector of the plane), spinor square -1/4|.|^2 1
  C4  four legs sharing that generator: sum_i w_i tr(A_1 A_2 A_3 A_4) = (prod c_j)(3/2)|Theta p|^4|a|^4
  C5  leg-coefficient product for a real wave u = a cos(p.x+phi) is prod c_j = 1/16 > 0
  C6  control: for a NON-simple bivector the 3/2 rule fails (the simple-bivector property is essential)

Run:  python check_r1_wording.py       (needs numpy; imports gens.py from this folder)
"""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gens

pairs, spec, dim = gens.content(10, -0.5)
W = [w for w, _ in spec]
SM = [np.stack(x) for _, x in spec]
nsp = len(W)


def wtr(per_species):
    """sum_i w_i tr(per_species[i]); per_species[i] is the species-i matrix (any product of generators)."""
    return sum(w * np.trace(M) for w, M in zip(W, per_species))


def prod4(mats):
    """[A_i A_i A_i A_i for each species i] from one list of per-species matrices."""
    return [M @ M @ M @ M for M in mats]


def gvec(a, b):
    """per-species list of the generator matrix of the coordinate pair (a,b)."""
    k = pairs.index((a, b))
    return [S[k] for S in SM]


def bivector(w4, a6):
    """per-species list of B = sum_{mu,I} (Theta p)_mu a_I Sigma^{mu I}."""
    out = []
    for S in SM:
        M = np.zeros(S[0].shape, complex)
        for mu in range(4):
            for I in range(4, 10):
                M += w4[mu] * a6[I - 4] * S[pairs.index((mu, I))]
        out.append(M)
    return out


ok = True
def check(name, cond, info=''):
    global ok
    ok &= bool(cond)
    print(('PASS ' if cond else 'FAIL ') + name + (' | ' + info if info else ''))


# ---- C1: every coordinate pair, and the species split
vals = [wtr(prod4(gvec(a, b))).real for (a, b) in pairs]
dev1 = max(abs(v - 1.5) for v in vals)
check('C1 sum_i w_i tr((Sigma^{ab})^4) = 3/2 for all 45 coordinate pairs', dev1 < 1e-12,
      'max dev %.2e over %d pairs' % (dev1, len(pairs)))
k0 = pairs.index((0, 4))
vvec = (W[0] * np.trace(prod4([SM[0][k0]])[0])).real
vspin = (W[1] * np.trace(prod4([SM[1][k0]])[0])).real
check('C1b split: vector 2, spinor -1/2', abs(vvec - 2.0) < 1e-12 and abs(vspin + 0.5) < 1e-12,
      'vector %.6f, spinor %.6f' % (vvec, vspin))

# ---- chiral projector of the content (for the spinor-square check)
G = gens.gammas(10)
chi = np.eye(32)
for g in G:
    chi = chi @ g
chi = chi * (1j ** (-5))
wv, vv = np.linalg.eigh((chi + chi.conj().T) / 2)
PJ = vv[:, wv > 0]

rng = np.random.default_rng(3142)
dev2 = dev4 = 0.0
c3_ok = True
for _ in range(20):
    w4, a6 = rng.normal(size=4), rng.normal(size=6)
    B = bivector(w4, a6)
    M = B[0]
    W10 = np.concatenate([w4, np.zeros(6)]); A10 = np.concatenate([np.zeros(4), a6])
    P = np.outer(W10, W10) / (W10 @ W10) + np.outer(A10, A10) / (A10 @ A10)
    gw = sum(w4[mu] * G[mu] for mu in range(4))
    ga = sum(a6[I - 4] * G[I] for I in range(4, 10))
    BS = PJ.conj().T @ (0.5 * gw @ ga) @ PJ
    c3_ok &= (np.linalg.matrix_rank(M, tol=1e-9) == 2
              and np.allclose(M @ M, -(w4 @ w4) * (a6 @ a6) * P, atol=1e-9)
              and np.allclose(BS @ BS, -0.25 * (w4 @ w4) * (a6 @ a6) * np.eye(16), atol=1e-9))
    pred = 1.5 * (w4 @ w4) ** 2 * (a6 @ a6) ** 2
    dev2 = max(dev2, abs(wtr(prod4(B)).real - pred))
    # four legs of a real wave: (+p, a e^{iphi}/2), (+p, ...), (-p, a e^{-iphi}/2), (-p, ...)
    ph = rng.uniform(0, 2 * np.pi)
    cs = np.array([np.exp(1j * ph) / 2, np.exp(1j * ph) / 2,
                   -np.exp(-1j * ph) / 2, -np.exp(-1j * ph) / 2])
    legs = [[c * M for M in B] for c in cs]
    got = wtr([legs[0][k] @ legs[1][k] @ legs[2][k] @ legs[3][k] for k in range(nsp)]).real
    dev4 = max(dev4, abs(got - np.prod(cs).real * pred))
check('C3 B simple: rank 2, B^2 = -|w|^2|a|^2 P_plane, spinor square -1/4 |w|^2|a|^2 1 (20 trials)', c3_ok)
check('C2 sum_i w_i tr(B_i^4) = (3/2)|Theta p|^4|a|^4 for simple B (20 trials)', dev2 < 1e-9,
      'max dev %.2e' % dev2)
c5 = 0.0
for _ in range(20):
    ph = rng.uniform(0, 2 * np.pi)
    cs = np.array([np.exp(1j * ph) / 2, np.exp(1j * ph) / 2,
                   -np.exp(-1j * ph) / 2, -np.exp(-1j * ph) / 2])
    c5 = max(c5, abs(np.prod(cs) - 1.0 / 16))
check('C5 leg-coefficient product of a real wave = 1/16 > 0 (20 trials, any phase, any sign of a)', c5 < 1e-14,
      'max dev %.2e' % c5)
check('C4 four legs sharing one generator: weighted trace = (prod c_j)(3/2)|Theta p|^4|a|^4 (20 trials)',
      dev4 < 1e-9, 'max dev %.2e' % dev4)

# ---- C6 control: a non-simple bivector breaks the 3/2 rule, so simplicity is essential
B1 = bivector(np.array([1.0, 0, 0, 0]), np.array([1.0, 0, 0, 0, 0, 0]))   # e_0 ^ e_4, unit simple
B2 = bivector(np.array([0, 1.0, 0, 0]), np.array([0, 0, 1.0, 0, 0, 0]))   # e_1 ^ e_6, unit simple
t1 = wtr(prod4(B1)).real
t2 = wtr(prod4(B2)).real
both = wtr(prod4([B1[k] + B2[k] for k in range(nsp)])).real
check('C6 control: non-simple bivector (e0^e4 + e1^e6) has weighted trace 0, not 3/2: simplicity is essential',
      abs(t1 - 1.5) < 1e-12 and abs(t2 - 1.5) < 1e-12 and abs(both - 1.5) > 1e-6,
      'simple pieces %.6f %.6f, non-simple sum %.6f' % (t1, t2, both))

print('ALL PASS' if ok else 'SOME FAIL')
sys.exit(0 if ok else 1)