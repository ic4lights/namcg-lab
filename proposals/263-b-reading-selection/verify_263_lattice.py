"""Item 263: Euclidean lattice check of the reading-selection statements for a real Gaussian scalar.

Lattice (t, x), t in [-T, T], x in [0, L-1], Dirichlet beyond; slice Pi = {t = 0}; H_- = {t < 0}, H_+ = {t > 0}.
Action S = 1/2 sum_links w_l (phi_i - phi_j)^2 + 1/2 sum_i m2_i phi_i^2 with w_l = 1 + e*g_l, m2_i = m2*(1 + e*h_i).
Slice-slice links and slice mass terms are split half-half between the two half-spaces (reflection-symmetric split).
Psi_mp(phi) = int_{H_mp} e^{-S_mp} = exp(-phi Q_mp phi / 2).  Readings for a region D of the slice:
  R1(H_-): rho_- = Tr_Dbar |Psi_-><Psi_-| (doubling with t -> -t, trivial on the scalar at the slice)
  R1(H_+): rho_+ likewise;  R3: tau = Tr_Dbar |Psi_-><Psi_+| / <Psi_+|Psi_->  (the cut of the full measure)
Gaussian Renyi traces: kernel exp(-x A x/2 - x' C x'/2 + x B x'); Tr K^n / (Tr K)^n = prod_i (1-mu_i)^n/(1-mu_i^n),
mu_i the roots with |mu| < 1 of det(z^2 B - z (A+C) + B^T) = 0; S = sum_i [-ln(1-mu) - mu ln(mu)/(1-mu)].
Checks:
  G0 the mu-formula reproduces Tr K^n from the block-circulant determinant (n = 2, 3), Hermitian and transition cases;
  G1 first order: dS(tau) = mean(dS_-, dS_+) = dS(state of the reflection-even data c_+), every n;
  G2 the single-side odd part dS_- - dS_+ is nonzero for generic odd data;
  G3 R_pi covariance (t -> -t, x -> L-1-x): S_-[R c, R D] = S_+[c, D] at finite e (exact), S(tau) R-invariant;
  G4 hence any fixed-weight affine combination w S_- + (1-w) S_+ is R_pi-covariant at first order iff w = 1/2;
  G5 second order: S(tau) - mean = O(e^2) nonzero (pseudo quantity is not the mean beyond first order);
  G6 TEETH: two oscillators, Q_+ = Q_- with y -> -y: B = -beta^2/(2d) < 0, mu < 0, tau_D has negative eigenvalues
     and a non-real pseudo-entropy, at second order in beta.
Run: python proposals/263-b-reading-selection/verify_263_lattice.py [--L 7] [--T 5] [--m2 0.3] [--seed 263]
"""
import argparse
import numpy as np
from scipy.linalg import eig

ap = argparse.ArgumentParser()
ap.add_argument("--L", type=int, default=7)
ap.add_argument("--T", type=int, default=5)
ap.add_argument("--m2", type=float, default=0.3)
ap.add_argument("--seed", type=int, default=263)
args = ap.parse_args()
L, T, m2 = args.L, args.T, args.m2
rng = np.random.default_rng(args.seed)
FAILS = []


def check(name, ok, info=""):
    print(("PASS " if ok else "FAIL ") + name + (" " + info if info else ""))
    if not ok:
        FAILS.append(name)


ts = list(range(-T, T + 1))
idx = {(t, x): k for k, (t, x) in enumerate((t, x) for t in ts for x in range(L))}
links = []
for t in ts:
    for x in range(L):
        if x + 1 < L:
            links.append(((t, x), (t, x + 1)))
        if t + 1 <= T:
            links.append(((t, x), (t + 1, x)))


def site_side(s):
    return -1 if s[0] < 0 else (1 if s[0] > 0 else 0)


def half_action(side, g, h, e):
    """Quadratic form of S_side on (fields of H_side, slice fields)."""
    sites = [s for s in idx if site_side(s) in (side, 0)]
    loc = {s: k for k, s in enumerate(sites)}
    M = np.zeros((len(sites), len(sites)))
    for (a, b) in links:
        sa, sb = site_side(a), site_side(b)
        if {sa, sb} <= {side, 0}:
            fac = 0.5 if (sa == 0 and sb == 0) else 1.0
            w = fac * (1 + e * g[(a, b)])
            i, j = loc[a], loc[b]
            M[i, i] += w; M[j, j] += w; M[i, j] -= w; M[j, i] -= w
    for s in sites:
        fac = 0.5 if site_side(s) == 0 else 1.0
        M[loc[s], loc[s]] += fac * m2 * (1 + e * h[s]) + (1.0 if s[0] in (-T, T) else 0.0) * 0  # Dirichlet beyond
    bulk = [loc[s] for s in sites if site_side(s) != 0]
    sl = [loc[(0, x)] for x in range(L)]
    Mbb, Mbs, Mss = M[np.ix_(bulk, bulk)], M[np.ix_(bulk, sl)], M[np.ix_(sl, sl)]
    return Mss - Mbs.T @ np.linalg.solve(Mbb, Mbs)


def kernel_ABC(Qm, Qp, D):
    Y = [x for x in range(L) if x not in D]
    Sig = Qm[np.ix_(Y, Y)] + Qp[np.ix_(Y, Y)]
    A = Qm[np.ix_(D, D)] - Qm[np.ix_(D, Y)] @ np.linalg.solve(Sig, Qm[np.ix_(Y, D)])
    C = Qp[np.ix_(D, D)] - Qp[np.ix_(D, Y)] @ np.linalg.solve(Sig, Qp[np.ix_(Y, D)])
    B = Qm[np.ix_(D, Y)] @ np.linalg.solve(Sig, Qp[np.ix_(Y, D)])
    return A, B, C


def mus(A, B, C):
    m = A.shape[0]
    Z, I = np.zeros((m, m)), np.eye(m)
    LH = np.block([[Z, I], [-B.T, A + C]])
    RH = np.block([[I, Z], [Z, B]])
    w = eig(LH, RH, right=False)
    w = w[np.isfinite(w)]
    inside = w[np.abs(w) < 1 - 1e-12]
    out = list(inside) + [0.0] * (m - len(inside))
    return np.array(out[:m], dtype=complex)


def renyi_mu(mu, n):
    return np.prod((1 - mu) ** n / (1 - mu ** n))


def entropy_mu(mu):
    s = 0.0 + 0j
    for u in mu:
        if abs(u) < 1e-15:
            continue
        s += -np.log(1 - u) - u * np.log(u + 0j) / (1 - u)
    return s


def renyi_det(A, B, C, n):
    m = A.shape[0]
    W = np.zeros((n * m, n * m))
    for k in range(n):
        W[k*m:(k+1)*m, k*m:(k+1)*m] += A + C
        k1 = (k + 1) % n
        W[k*m:(k+1)*m, k1*m:(k1+1)*m] -= B
        W[k1*m:(k1+1)*m, k*m:(k+1)*m] -= B.T
    W1 = A + C - B - B.T
    return np.exp(-0.5 * np.linalg.slogdet(W)[1] + 0.5 * n * np.linalg.slogdet(W1)[1])


g_odd = {l: rng.normal() * (np.sign(l[0][0] + l[1][0])) for l in links}   # odd under t -> -t (vertical links: t+t')
g_even = {l: rng.normal() for l in links}
h_odd = {s: rng.normal() * np.sign(s[0]) for s in idx}


def sym(gd):  # reflection-even part of link data under t -> -t
    out = {}
    for (a, b) in links:
        ra, rb = (-a[0], a[1]), (-b[0], b[1])
        key = ((ra, rb) if (ra, rb) in gd else (rb, ra))
        out[(a, b)] = 0.5 * (gd[(a, b)] + gd[key])
    return out


g = {l: g_even[l] + 2.0 * g_odd[l] for l in links}
h = {s: h_odd[s] for s in idx}
hsym = {s: 0.5 * (h[s] + h[(-s[0], s[1])]) for s in idx}
gsym = sym(g)
D = [1, 2, 3]


def readings(e, gd=g, hd=h, Dr=D):
    Qm, Qp = half_action(-1, gd, hd, e), half_action(1, gd, hd, e)
    out = {}
    for name, (Q1, Q2) in {"-": (Qm, Qm), "+": (Qp, Qp), "tau": (Qm, Qp)}.items():
        out[name] = kernel_ABC(Q1, Q2, Dr)
    return out


# G0
r = readings(0.3)
worst = 0.0
for name in ("-", "tau"):
    A, B, C = r[name]
    mu = mus(A, B, C)
    for n in (2, 3):
        worst = max(worst, abs(renyi_mu(mu, n) - renyi_det(A, B, C, n)) / abs(renyi_det(A, B, C, n)))
check("G0 mu-root formula = block-circulant determinant (n=2,3; state and transition)", worst < 1e-9,
      f"(rel err {worst:.1e})")


def S_of(e, which, gd=g, hd=h, Dr=D):
    return entropy_mu(mus(*readings(e, gd, hd, Dr)[which]))


def lnR(e, which, n, gd=g, hd=h, Dr=D):
    return np.log(renyi_mu(mus(*readings(e, gd, hd, Dr)[which]), n))


hstep = 1e-5
d = lambda f: (f(hstep) - f(-hstep)) / (2 * hstep)
dSm, dSp, dSt = d(lambda e: S_of(e, "-")), d(lambda e: S_of(e, "+")), d(lambda e: S_of(e, "tau"))
dSsym = d(lambda e: S_of(e, "-", gsym, hsym))
dSsym_p = d(lambda e: S_of(e, "+", gsym, hsym))
print(f"dS_- = {dSm.real:+.8f}  dS_+ = {dSp.real:+.8f}  dS(tau) = {dSt:.8f}  dS[c_+] = {dSsym.real:+.8f}")
errs = [abs(dSt - 0.5 * (dSm + dSp)), abs(dSsym - 0.5 * (dSm + dSp)), abs(dSsym_p - dSsym)]
for n in (2, 3, 4):
    a = d(lambda e: lnR(e, "tau", n)); b = d(lambda e: lnR(e, "-", n)); c = d(lambda e: lnR(e, "+", n))
    errs.append(abs(a - 0.5 * (b + c)))
check("G1 first order: R3 = mean = state of the reflection-even data, S and Renyi n=2,3,4", max(errs) < 1e-7,
      f"(max err {max(errs):.1e})")
check("G2 single-side odd part nonzero for generic odd data", abs(dSm - dSp) > 1e-3,
      f"(dS_- - dS_+ = {(dSm - dSp).real:+.6f})")

# G3 R_pi covariance at finite e
def Rsite(s):
    return (-s[0], L - 1 - s[1])
gR = {}
for (a, b) in links:
    ra, rb = Rsite(a), Rsite(b)
    key = (ra, rb) if (ra, rb) in g else (rb, ra)
    gR[key] = g[(a, b)]
hR = {Rsite(s): h[s] for s in idx}
DR = sorted(L - 1 - x for x in D)
e0 = 0.4
c1 = abs(S_of(e0, "-", gR, hR, DR) - S_of(e0, "+"))
c2 = abs(S_of(e0, "+", gR, hR, DR) - S_of(e0, "-"))
c3 = abs(S_of(e0, "tau", gR, hR, DR) - S_of(e0, "tau"))
check("G3 R_pi: S_-[Rc,RD] = S_+[c,D], S_+[Rc,RD] = S_-[c,D], S_tau invariant (finite e)", max(c1, c2, c3) < 1e-10,
      f"(errs {c1:.1e}, {c2:.1e}, {c3:.1e})")
# G4 affine combinations
dSmR = d(lambda e: S_of(e, "-", gR, hR, DR)); dSpR = d(lambda e: S_of(e, "+", gR, hR, DR))
ok = True
for w in (0.0, 0.25, 0.5, 0.75, 1.0):
    F, FR = w * dSm + (1 - w) * dSp, w * dSmR + (1 - w) * dSpR
    cov = abs(F - FR) < 1e-7
    ok &= (cov == (w == 0.5))
    print(f"   w={w:.2f}: F[c,D]={F.real:+.6f}  F[Rc,RD]={FR.real:+.6f}  covariant={cov}")
check("G4 fixed-weight combination covariant iff w = 1/2 (= R3 value)", ok)

# G5 second order
vals = [S_of(e, "tau") - 0.5 * (S_of(e, "-") + S_of(e, "+")) for e in (2e-3, 4e-3, 8e-3)]
r1, r2 = abs(vals[1] / vals[0]), abs(vals[2] / vals[1])
check("G5 second order: S(tau) - mean = O(e^2), nonzero", abs(vals[0]) > 1e-9 and 3.6 < r1 < 4.4 and 3.6 < r2 < 4.4,
      f"(ratios {r1:.3f}, {r2:.3f}; value at e=2e-3: {vals[0].real:+.3e}{vals[0].imag:+.1e}i)")
mu_t = mus(*readings(0.3)["tau"])
print(f"   mu(tau) at e=0.3: {np.round(mu_t, 6)}")

# G6 teeth: two oscillators
a_, d_, beta = 1.3, 0.9, 0.35
Qm = np.array([[a_, beta], [beta, d_]]); Qp = np.array([[a_, -beta], [-beta, d_]])
Sig = Qm[1, 1] + Qp[1, 1]
A = np.array([[Qm[0, 0] - Qm[0, 1] ** 2 / Sig]]); C = np.array([[Qp[0, 0] - Qp[0, 1] ** 2 / Sig]])
B = np.array([[Qm[0, 1] * Qp[1, 0] / Sig]])
mu = mus(A, B, C)
S6 = entropy_mu(mu)
check("G6 TEETH: B = -beta^2/(2d) < 0, mu < 0 (negative eigenvalues of tau_D), complex pseudo-entropy",
      abs(B[0, 0] + beta ** 2 / (2 * d_)) < 1e-14 and mu[0].real < 0 and abs(mu[0].imag) < 1e-14 and abs(S6.imag) > 1e-3,
      f"(B={B[0,0]:+.6f}, mu={mu[0].real:+.6f}, S={S6:.6f})")
print("ALL PASS" if not FAILS else f"FAILURES: {FAILS}")
