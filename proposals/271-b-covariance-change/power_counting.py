"""Proposal 271 - Lemma S illustration (power counting of covariance changes; numerical, not a proof).
Free massless scalar on an L x L Dirichlet lattice (2+1 dimensions), region = ellipse with semi-axes R and R/2,
R/a = NR sites, box side 3R,
lattice spacing a = 1/NR in units R = 1; pure vacuum Gamma = (1/2) diag(K^-1/2, K^1/2) (r = (phi, pi)).
(S-UV) change of the short-distance structure: x-bond stiffness (1+d), i.e. a traceless anisotropy of the metric
       seen by the field, which changes the metric perimeter of the ellipse at first order (it would not for a disc,
       by the C4 symmetry; an overall rescaling K -> lam K leaves S_D unchanged). First-order dS_D/dd grows like
       NR = R*Lambda (the area-law order; in 2+1 the area-law term is order Lambda; in 3+1 the analogue is Lambda^2).
(S-IR) Hadamard-type excitation: exact point transformation phi -> exp(-eps B) phi, pi -> exp(eps B^T) pi with
       B = a^2 F G^T, i.e. the continuum generator int int pi(x) F(x) G(y) phi(y) for fixed smooth F, G (Gaussians
       straddling the edge). It is time-reversal odd: a time-reversal-even generator (phi(F)^2) gives dS_D = 0 at
       first order on the real vacuum (recorded as a control). First-order dS_D/deps converges as NR grows (no
       power of Lambda). Exponents fitted on NR in {6, 8, 10, 12, 14}."""
import sys
import numpy as np

def say(*a):
    print(*a); sys.stdout.flush()

def lattice(NR, d=0.0):
    L = 3*NR + 1; n = L*L
    K = np.zeros((n, n))
    def ix(i, j): return i*L + j
    for i in range(L):
        for j in range(L):
            K[ix(i, j), ix(i, j)] += 2*(1 + d) + 2   # Dirichlet walls outside the box
            if i + 1 < L: K[ix(i, j), ix(i + 1, j)] -= (1 + d); K[ix(i + 1, j), ix(i, j)] -= (1 + d)
            if j + 1 < L: K[ix(i, j), ix(i, j + 1)] -= 1; K[ix(i, j + 1), ix(i, j)] -= 1
    c = (L - 1)/2
    xs = np.array([[(i - c)/NR, (j - c)/NR] for i in range(L) for j in range(L)])
    reg = np.where(np.hypot(xs[:, 0], 2*xs[:, 1]) < 1.0 + 1e-9)[0]
    return K, xs, reg

def vac(K):
    w2, U = np.linalg.eigh(K); w = np.sqrt(w2)
    return U @ np.diag(1/(2*w)) @ U.T, U @ np.diag(w/2) @ U.T

def SD(X, P, XP, reg):
    # Gamma_D blocks: X = <phi phi>, P = <pi pi>, XP = sym <phi pi>; nu = sqrt(eig of Gamma J ...) via full 2k matrix
    k = len(reg)
    G = np.block([[X[np.ix_(reg, reg)], XP[np.ix_(reg, reg)]], [XP[np.ix_(reg, reg)].T, P[np.ix_(reg, reg)]]])
    Jk = np.block([[np.zeros((k, k)), np.eye(k)], [-np.eye(k), np.zeros((k, k))]])
    nu = np.sort(np.abs(np.linalg.eigvals(1j*Jk @ G)))[::2]
    nu = np.maximum(nu.real, 0.5)
    t = nu - 0.5
    return float(np.sum((nu + .5)*np.log(nu + .5) - np.where(t > 1e-14, t*np.log(np.maximum(t, 1e-300)), 0.0)))

rows = []
for NR in (6, 8, 10, 12, 14):
    a = 1.0/NR
    K0, xs, reg = lattice(NR)
    # S-UV
    dd = 1e-4
    vals = []
    for d in (dd, -dd):
        K, _, _ = lattice(NR, d); X, P = vac(K); vals.append(SD(X, P, np.zeros_like(X), reg))
    dUV = (vals[0] - vals[1])/(2*dd)
    # S-IR: exact point transformation S = diag(E, E^-T), E = exp(-eps B), B = a^2 F G^T (rank one)
    X, P = vac(K0)
    F = np.exp(-((xs[:, 0] - 0.8)**2 + (xs[:, 1] - 0.05)**2)/(2*0.25**2))
    Gf = np.exp(-((xs[:, 0] - 1.1)**2 + (xs[:, 1] + 0.1)**2)/(2*0.3**2))
    B = a**2*np.outer(F, Gf); beta = a**2*float(Gf @ F)
    ee = 1e-3
    out = []
    for e in (ee, -ee):
        E = np.eye(len(F)) + (np.exp(-e*beta) - 1)/beta*B
        Einv = np.eye(len(F)) + (np.exp(e*beta) - 1)/beta*B
        Xp = E @ X @ E.T; Pp = Einv.T @ P @ Einv
        out.append(SD(Xp, Pp, np.zeros_like(X), reg))
    if NR == 6:
        # control: time-reversal-even squeeze phi(F)^2 (pi -> pi - e a^3 F F^T phi): first-order dS_D = 0
        M = a**3*np.outer(F, F); cs = []
        for e in (ee, -ee):
            cs.append(SD(X, P + e*e*M @ X @ M, -e*X @ M, reg))
        say("CONTROL T-even squeeze at NR=6: first-order dS_D = %.1e (expect 0)" % ((cs[0] - cs[1])/(2*ee)))
        assert abs((cs[0] - cs[1])/(2*ee)) < 1e-6
    dIR = (out[0] - out[1])/(2*ee)
    rows.append((NR, dUV, dIR))
    say("NR=%2d (sites in D = %4d): dS/dd (UV, stiffness) = % .6e   dS/deps (IR squeeze) = % .6e" % (NR, len(reg), dUV, dIR))
NRs = np.array([r[0] for r in rows], float)
pUV = np.polyfit(np.log(NRs), np.log(np.abs([r[1] for r in rows])), 1)[0]
pIR = np.polyfit(np.log(NRs[-3:]), np.log(np.abs([r[2] for r in rows][-3:])), 1)[0]
say("fitted exponent of |dS_UV| in R*Lambda = %.3f (area-law order in 2+1: expect ~1)" % pUV)
say("fitted exponent of |dS_IR| in R*Lambda (last three) = %.3f (Hadamard excitation: expect ~0)" % pIR)
assert 0.8 < pUV < 1.2 and abs(pIR) < 0.25
say("S-UV / S-IR scaling separation: PASS")
