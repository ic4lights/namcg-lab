"""Package 311 FEASIBILITY PROBE, part 2 (not a result).

C5: which fermion contents cancel the one-loop second variation about a background whose
commutators are central (here: commuting diagonal matrices, the finite-N stand-in; at a
central background ad Z-bar = 0 exactly as at commuting ones).
Claimed structure: second variation = (sum_i w_i d_i) * T1(u) + (sum_i w_i tr Sigma_i Sigma_i) * T2(u),
so it vanishes iff count and index both vanish. Count-balanced contents tested:
  D=3 (Dirac 2), D=4 (Dirac 4 = one Majorana), D=6 (Dirac 8), D=10 (Weyl 16), each with
  weight -1/4 on ln det(M^dag M + s); bosons: vector weight 1/2, ghost weight -1.
Index sum (analytic): 1 - s_spin/16 -> zero only for s_spin = 16 (D=10).
Also C6: count-UNbalanced control (D=10 with Dirac 32) must be nonzero.
"""
import numpy as np
from probe_311 import ops, lndet_h, ad, herm_rand

rng = np.random.default_rng(3110)

def cliff(D):
    sx = np.array([[0, 1], [1, 0]], complex); sy = np.array([[0, -1j], [1j, 0]]); sz = np.diag([1, -1]).astype(complex)
    I2 = np.eye(2)
    k = D // 2
    def kron(ms):
        out = np.array([[1]], complex)
        for m in ms: out = np.kron(out, m)
        return out
    G = []
    for j in range(k):
        G.append(kron([sz]*j + [sx] + [I2]*(k-1-j)))
        G.append(kron([sz]*j + [sy] + [I2]*(k-1-j)))
    if D % 2 == 1:
        G.append(kron([sz]*k))
    return G

def fermion_mats(D, mode):
    G = cliff(D)
    if mode == 'weyl':
        G11 = np.eye(G[0].shape[0], dtype=complex)
        for g in G: G11 = G11 @ g
        if not np.allclose(G11 @ G11, np.eye(len(G11))): G11 = 1j * G11
        w, V = np.linalg.eigh((G11 + G11.conj().T)/2)
        Pp, Pm = V[:, w > 0], V[:, w < 0]
        return [Pp.conj().T @ g @ Pm for g in G]
    return G

def gamma(Xs, s, fer):
    D, P2, HV = ops(Xs)
    out = 0.5*lndet_h(HV, s)[0] - lndet_h(P2, s)[0]
    if fer is not None:
        M = sum(np.kron(fer[a], D[a]) for a in range(len(Xs)))
        out += -0.25*lndet_h(M.conj().T @ M, s)[0]
    return out

def d2(X0, a, U, s, fer, h=2e-3):
    def G(t):
        Xs = [x.copy() for x in X0]; Xs[a] = Xs[a] + t*U; return gamma(Xs, s, fer)
    g0 = G(0); r1 = (G(h) - 2*g0 + G(-h))/h**2; r2 = (G(2*h) - 2*g0 + G(-2*h))/(4*h*h)
    return (4*r1 - r2)/3

if __name__ == '__main__':
    n = 4; s = 0.5
    for D, mode in ((3, 'dirac'), (4, 'dirac'), (6, 'dirac'), (10, 'weyl'), (10, 'dirac')):
        fer = fermion_mats(D, mode); sdim = fer[0].shape[0]
        count = 0.5*D - 1 - 0.25*sdim
        index = 1 - sdim/16
        X0 = [np.diag(rng.normal(size=n)).astype(complex) for _ in range(D)]
        # transverse-like direction: last index, background zero there
        X0[-1] = np.zeros((n, n), complex)
        U = herm_rand(n); U /= np.linalg.norm(U)
        vb = d2(X0, D-1, U, s, None); vf = d2(X0, D-1, U, s, fer)
        print(f"D={D:2d} {mode:5s} spin dim={sdim:2d}: count={count:+.2f} index(1-s/16)={index:+.4f}  bosonic d2={vb:+.4e}  full d2={vf:+.4e}")
