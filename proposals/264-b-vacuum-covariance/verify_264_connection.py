"""Item 264 r2 (finding F1): scalar-vs-connection check of the Hermiticity statement for the cut kernel tau_D.

Two-component Gaussian field phi(s) in R^2 on the lattice (t, x), t in [-T, T], x in [0, L-1], Dirichlet beyond;
slice Pi = {t = 0}.  Action S = 1/2 sum_links (phi_i - phi_j)^T W_l (phi_i - phi_j) + 1/2 sum_s phi_s^T M_s phi_s,
W_l, M_s random SPD 2x2 (generic component coupling).  Slice links / masses split half-half between the sides.
Kernel convention (as verify_264_lattice.py): tau(x, x') ~ exp(-x A x/2 - x' C x'/2 + x B x'),
x = slice values on the H_- side (ket), x' = on the H_+ side (bra).
  tau^T     has (A, B, C) -> (C, B^T, A);
  L tau L^-1 (field map phi -> L phi on every slice site, L an involution) has (A, B, C) -> (LAL, LBL, LCL).
Pairings act by (t, x) -> (-t, x) on the chart and by a constant 2x2 matrix Lam on the component index,
  data invariant iff W_{P l} = Lam W_l Lam, M_{P s} = Lam M_s Lam.
Checks:
  K0 two-component cut = glued half-space integrals: the full cut with D doubled (independent construction) agrees;
  K1 SCALAR-TYPE pairing (Lam = 1, reflection of the chart alone), coupled components: tau Hermitian (A = C, B = B^T);
  K2 CONNECTION-TYPE pairing (Lam = L = diag(1,-1), the analogue of P / P_* on one index): tau NOT Hermitian, but
     tau^T = L tau L^{-1} exactly (C = LAL, B^T = LBL), i.e. L tau is Hermitian (tau self-adjoint for the form <u, L v>);
  K3 generic data: neither Hermitian nor L-twisted (teeth for K1/K2);
  K4 first order about L-invariant data: the anti-Hermitian part a (swap-odd part of d tau) is NONZERO, so the r1
     sentence 'a vanishes for data invariant under the pairing' fails for L != 1; it vanishes (to fd accuracy) for Lam = 1;
  K5 R covariance in the two-component sector: R = rotation by pi, (t, x) -> (-t, L-1-x), Lam_R = diag(-1, 1) on the
     index; tau_{RD}[Rc] = U tau_D[c]^T U^{-1} with U = (site reversal) x Lam_R, and Z[Rc] = Z[c].
Run: python proposals/264-b-vacuum-covariance/verify_264_connection.py [--L 6] [--T 4] [--seed 264] [--D 1,2,4]
"""
import argparse
import numpy as np

ap = argparse.ArgumentParser()
ap.add_argument("--L", type=int, default=6)
ap.add_argument("--T", type=int, default=4)
ap.add_argument("--seed", type=int, default=264)
ap.add_argument("--D", type=str, default="1,2,4")
args = ap.parse_args()
Lx, T = args.L, args.T
D = sorted(int(v) for v in args.D.split(","))
rng = np.random.default_rng(args.seed)
FAILS = []


def check(name, ok, info=""):
    print(("PASS " if ok else "FAIL ") + name + (" " + info if info else ""))
    if not ok:
        FAILS.append(name)


ts = list(range(-T, T + 1))
sites = [(t, x) for t in ts for x in range(Lx)]
links = []
for t in ts:
    for x in range(Lx):
        if x + 1 < Lx:
            links.append(((t, x), (t, x + 1)))
        if t + 1 <= T:
            links.append(((t, x), (t + 1, x)))
lset = set(links)


def key(a, b):
    return (a, b) if (a, b) in lset else (b, a)


def side(s):
    return -1 if s[0] < 0 else (1 if s[0] > 0 else 0)


def spd():
    X = rng.normal(size=(2, 2))
    return X @ X.T + 0.3 * np.eye(2)


def blockidx(sl):
    return [2 * k + c for k in sl for c in (0, 1)]


def half_Q(sd, W, M):
    ss = [s for s in sites if side(s) in (sd, 0)]
    loc = {s: k for k, s in enumerate(ss)}
    Q = np.zeros((2 * len(ss), 2 * len(ss)))
    for (a, b) in links:
        if side(a) in (sd, 0) and side(b) in (sd, 0):
            f = 0.5 if (side(a) == 0 and side(b) == 0) else 1.0
            i, j = loc[a], loc[b]
            w = f * W[(a, b)]
            Q[2*i:2*i+2, 2*i:2*i+2] += w; Q[2*j:2*j+2, 2*j:2*j+2] += w
            Q[2*i:2*i+2, 2*j:2*j+2] -= w; Q[2*j:2*j+2, 2*i:2*i+2] -= w
    for s in ss:
        k = loc[s]
        Q[2*k:2*k+2, 2*k:2*k+2] += (0.5 if side(s) == 0 else 1.0) * M[s]
    bulk = blockidx([loc[s] for s in ss if side(s) != 0])
    sl = blockidx([loc[(0, x)] for x in range(Lx)])
    return Q[np.ix_(sl, sl)] - Q[np.ix_(sl, bulk)] @ np.linalg.solve(Q[np.ix_(bulk, bulk)], Q[np.ix_(bulk, sl)])


def kernel(Qm, Qp, Dr):
    Di = blockidx(Dr)
    Yi = blockidx([x for x in range(Lx) if x not in Dr])
    Sig = Qm[np.ix_(Yi, Yi)] + Qp[np.ix_(Yi, Yi)]
    A = Qm[np.ix_(Di, Di)] - Qm[np.ix_(Di, Yi)] @ np.linalg.solve(Sig, Qm[np.ix_(Yi, Di)])
    C = Qp[np.ix_(Di, Di)] - Qp[np.ix_(Di, Yi)] @ np.linalg.solve(Sig, Qp[np.ix_(Yi, Di)])
    B = Qm[np.ix_(Di, Yi)] @ np.linalg.solve(Sig, Qp[np.ix_(Yi, Di)])
    return A, B, C


def tau(W, M, Dr):
    return kernel(half_Q(-1, W, M), half_Q(1, W, M), Dr)


def full_cut(W, M, Dr):
    var = []
    for s in sites:
        if s[0] == 0 and s[1] in Dr:
            var += [(s, "lo"), (s, "up")]
        else:
            var.append((s, ""))
    loc = {v: k for k, v in enumerate(var)}
    Q = np.zeros((2 * len(var), 2 * len(var)))
    cp = lambda s, wh: (s, wh) if (s[0] == 0 and s[1] in Dr) else (s, "")

    def add(u, v, w):
        i, j = loc[u], loc[v]
        Q[2*i:2*i+2, 2*i:2*i+2] += w; Q[2*j:2*j+2, 2*j:2*j+2] += w
        Q[2*i:2*i+2, 2*j:2*j+2] -= w; Q[2*j:2*j+2, 2*i:2*i+2] -= w

    for (a, b) in links:
        if side(a) == 0 and side(b) == 0:
            for wh in ("lo", "up"):
                add(cp(a, wh), cp(b, wh), 0.5 * W[(a, b)])
        else:
            wh = "lo" if min(a[0], b[0]) < 0 else "up"
            add(cp(a, wh), cp(b, wh), W[(a, b)])
    for s in sites:
        if s[0] == 0 and s[1] in Dr:
            for wh in ("lo", "up"):
                k = loc[(s, wh)]
                Q[2*k:2*k+2, 2*k:2*k+2] += 0.5 * M[s]
        else:
            k = loc[(s, "")]
            Q[2*k:2*k+2, 2*k:2*k+2] += M[s]
    keep = blockidx([loc[((0, x), "lo")] for x in Dr]) + blockidx([loc[((0, x), "up")] for x in Dr])
    rest = [k for k in range(Q.shape[0]) if k not in keep]
    Me = Q[np.ix_(keep, keep)] - Q[np.ix_(keep, rest)] @ np.linalg.solve(Q[np.ix_(rest, rest)], Q[np.ix_(rest, keep)])
    k = 2 * len(Dr)
    return Me[:k, :k], -Me[:k, k:], Me[k:, k:]


def logZ(W, M):
    loc = {s: k for k, s in enumerate(sites)}
    Q = np.zeros((2 * len(sites), 2 * len(sites)))
    for (a, b) in links:
        i, j = loc[a], loc[b]
        w = W[(a, b)]
        Q[2*i:2*i+2, 2*i:2*i+2] += w; Q[2*j:2*j+2, 2*j:2*j+2] += w
        Q[2*i:2*i+2, 2*j:2*j+2] -= w; Q[2*j:2*j+2, 2*i:2*i+2] -= w
    for s in sites:
        k = loc[s]
        Q[2*k:2*k+2, 2*k:2*k+2] += M[s]
    return np.linalg.slogdet(Q)[1]


def mx(*pairs):
    return max(float(np.max(np.abs(a - b))) for a, b in pairs)


def herm_err(A, B, C):
    return mx((A, C), (B, B.T))


def Ltwist_err(A, B, C, Lb):
    return mx((C, Lb @ A @ Lb), (B.T, Lb @ B @ Lb))


Psite = lambda s: (-s[0], s[1])
Rsite = lambda s: (-s[0], Lx - 1 - s[1])
W0 = {l: spd() for l in links}
M0 = {s: spd() for s in sites}


def symmetrize(Lam):
    W = {l: 0.5 * (W0[l] + Lam @ W0[key(Psite(l[0]), Psite(l[1]))] @ Lam) for l in links}
    M = {s: 0.5 * (M0[s] + Lam @ M0[Psite(s)] @ Lam) for s in sites}
    return W, M


I2, Lc = np.eye(2), np.diag([1.0, -1.0])
LD = np.kron(np.eye(len(D)), Lc)

# K0
k_glue, k_cut = tau(W0, M0, D), full_cut(W0, M0, D)
e0 = mx(*zip(k_glue, k_cut))
check("K0 two-component full cut = glued half-space integrals", e0 < 1e-10, f"(max err {e0:.1e})")

# K1 scalar-type pairing (Lam = 1)
W1, M1 = symmetrize(I2)
h1 = herm_err(*tau(W1, M1, D))
check("K1 Lam=1 (reflection of the chart alone): tau Hermitian", h1 < 1e-10, f"(herm err {h1:.1e})")

# K2 connection-type pairing (Lam = L = diag(1,-1))
W2, M2 = symmetrize(Lc)
k2 = tau(W2, M2, D)
h2, t2 = herm_err(*k2), Ltwist_err(*k2, LD)
check("K2 Lam=L=diag(1,-1): tau NOT Hermitian, tau^T = L tau L^{-1}", h2 > 1e-3 and t2 < 1e-10,
      f"(non-Hermiticity {h2:.3e}; L-twist err {t2:.1e})")

# K3 generic teeth
k3 = tau(W0, M0, D)
h3, t3 = herm_err(*k3), Ltwist_err(*k3, LD)
check("K3 TEETH generic data: neither Hermitian nor L-twisted", h3 > 1e-3 and t3 > 1e-3,
      f"(non-Hermiticity {h3:.3e}; L-twist {t3:.3e})")

# K4 first order about the constant background, perturbation invariant under the pairing
Wb = {l: np.diag([1.0, 1.6]) for l in links}
Mb = {s: np.diag([0.3, 0.5]) for s in sites}  # background invariant under both Lam = 1 and Lam = L
hs = 1e-5


def odd_part(Lam):
    Wp, Mp = symmetrize(Lam)

    def f(e):
        return tau({l: Wb[l] + e * Wp[l] for l in links}, {s: Mb[s] + e * Mp[s] for s in sites}, D)
    dA, dB, dC = ((p - q) / (2 * hs) for p, q in zip(f(hs), f(-hs)))
    return max(float(np.max(np.abs(0.5 * (dA - dC)))), float(np.max(np.abs(0.5 * (dB - dB.T)))))


o_s, o_c = odd_part(I2), odd_part(Lc)
check("K4 first order: anti-Hermitian part a = 0 for Lam=1, a != 0 for Lam=L", o_s < 1e-8 and o_c > 1e-3,
      f"(|a| Lam=1 {o_s:.1e}; |a| Lam=L {o_c:.3e})")

# K5 R covariance in the two-component sector (index action Lam_R = diag(-1,1))
LamR = np.diag([-1.0, 1.0])
WR = {key(Rsite(l[0]), Rsite(l[1])): LamR @ W0[l] @ LamR for l in links}
MR = {Rsite(s): LamR @ M0[s] @ LamR for s in sites}
DR = sorted(Lx - 1 - x for x in D)
U = np.kron(np.eye(len(D))[::-1], LamR)
A, B, C = k_cut
AR, BR, CR = full_cut(WR, MR, DR)
e5 = mx((AR, U @ C @ U.T), (BR, U @ B.T @ U.T), (CR, U @ A @ U.T))
eZ = abs(logZ(WR, MR) - logZ(W0, M0))
e5n = mx((BR, U @ B @ U.T))
check("K5 two-component R covariance tau_{RD}[Rc] = U tau^T U^{-1}, Z[Rc] = Z[c]; no-transpose form fails",
      max(e5, eZ) < 1e-10 and e5n > 1e-3, f"(kernel err {e5:.1e}, logdet err {eZ:.1e}; no-transpose {e5n:.3e})")
print("ALL PASS" if not FAILS else f"FAILURES: {FAILS}")
