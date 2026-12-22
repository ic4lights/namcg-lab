"""Item 264: Euclidean lattice check that the cut of the full Gaussian measure is the transition-matrix reading,
that it is R-covariant at kernel level (with the transpose forced by the exchange of the half-spaces), and that
its first-order Hermitian part is the reduced state of the mean preparation (= reflection-even data).

Lattice (t, x), t in [-T, T], x in [0, L-1], Dirichlet beyond; slice Pi = {t = 0}; H_- = {t<0}, H_+ = {t>0}.
Action S = 1/2 sum_links w_l (phi_i - phi_j)^2 + 1/2 sum_i m2_i phi_i^2, w_l = 1 + e g_l, m2_i = m2 (1 + e h_i)
[+ optional FIXED external mass field m2_ext_i that is NOT transported by R: the counterexample class].
Kernel convention: K(x, x') = exp(-x A x/2 - x' C x'/2 + x B x'), x = boundary value on the H_- side (ket),
x' = boundary value on the H_+ side (bra).  R = rotation by pi about p = ((L-1)/2, 0): (t, x) -> (-t, L-1-x).
Checks:
  L1 the full cut (D sites doubled in the WHOLE lattice, everything else integrated) equals Tr_Dbar|Psi_-><Psi_+|
     (gluing of the two half-space integrals: locality of the action across Pi), finite e;
  L2 R covariance at kernel level, finite e:  A[Rc,RD] = U C U^T, C[Rc,RD] = U A U^T, B[Rc,RD] = U B^T U^T,
     and Z[Rc] = Z[c] for the uncut measure;
  L2t TEETH: (a) a fixed external field not transported by R breaks L2 at O(1); (b) the unitary form without
     transpose, B[Rc,RD] = U B U^T, fails for data without P symmetry; (c) the doubled reading of H_- is not
     covariant;
  L3 P-even data (t -> -t): A = C, B = B^T, i.e. the cut kernel is symmetric (a Hermitian operator);
  L4 first order: the swap-even part of d(A,B,C)/de equals d(A,B,C)/de of the reduced state of Q_m = (Q_- + Q_+)/2
     and of the reduced state of the reflection-even data c_even (scalar lattice: P acts trivially on slice fields);
  L5 the swap-odd part (the anti-Hermitian first-order part) is nonzero for generic data (teeth: tau is not
     Hermitian at first order), and replacing the first-order exponent by its swap-even part leaves
     d/de ln Tr tau^n (n = 2, 3) unchanged;
  L6 the doubled reading of H_- equals the full cut at the doubled configuration c_dbl (H_+ data replaced by the
     reflected H_- data), which differs from c on H_+.
Run: python proposals/264-b-vacuum-covariance/verify_264_lattice.py [--L 7] [--T 5] [--m2 0.3] [--seed 264] [--D 1,2,3]
"""
import argparse
import numpy as np

ap = argparse.ArgumentParser()
ap.add_argument("--L", type=int, default=7)
ap.add_argument("--T", type=int, default=5)
ap.add_argument("--m2", type=float, default=0.3)
ap.add_argument("--seed", type=int, default=264)
ap.add_argument("--D", type=str, default="1,2,3")
args = ap.parse_args()
L, T, m2 = args.L, args.T, args.m2
D = sorted(int(v) for v in args.D.split(","))
rng = np.random.default_rng(args.seed)
FAILS = []


def check(name, ok, info=""):
    print(("PASS " if ok else "FAIL ") + name + (" " + info if info else ""))
    if not ok:
        FAILS.append(name)


ts = list(range(-T, T + 1))
sites = [(t, x) for t in ts for x in range(L)]
links = []
for t in ts:
    for x in range(L):
        if x + 1 < L:
            links.append(((t, x), (t, x + 1)))
        if t + 1 <= T:
            links.append(((t, x), (t + 1, x)))


def key(a, b):
    return (a, b) if (a, b) in gset else (b, a)


gset = set(links)


def side(s):
    return -1 if s[0] < 0 else (1 if s[0] > 0 else 0)


def coeffs(e, g, h, hext=None):
    w = {l: 1 + e * g[l] for l in links}
    m = {s: m2 * (1 + e * h[s]) + (0.0 if hext is None else hext[s]) for s in sites}
    return w, m


def half_Q(sd, w, m):
    """Slice quadratic form Q_sd of the integral over H_sd (slice links and masses split half-half)."""
    ss = [s for s in sites if side(s) in (sd, 0)]
    loc = {s: k for k, s in enumerate(ss)}
    M = np.zeros((len(ss), len(ss)))
    for (a, b) in links:
        if side(a) in (sd, 0) and side(b) in (sd, 0):
            f = 0.5 if (side(a) == 0 and side(b) == 0) else 1.0
            i, j = loc[a], loc[b]
            M[i, i] += f * w[(a, b)]; M[j, j] += f * w[(a, b)]; M[i, j] -= f * w[(a, b)]; M[j, i] -= f * w[(a, b)]
    for s in ss:
        M[loc[s], loc[s]] += (0.5 if side(s) == 0 else 1.0) * m[s]
    bulk = [loc[s] for s in ss if side(s) != 0]
    sl = [loc[(0, x)] for x in range(L)]
    return M[np.ix_(sl, sl)] - M[np.ix_(sl, bulk)] @ np.linalg.solve(M[np.ix_(bulk, bulk)], M[np.ix_(bulk, sl)])


def kernel_ABC(Qm, Qp, Dr):
    Y = [x for x in range(L) if x not in Dr]
    Sig = Qm[np.ix_(Y, Y)] + Qp[np.ix_(Y, Y)]
    A = Qm[np.ix_(Dr, Dr)] - Qm[np.ix_(Dr, Y)] @ np.linalg.solve(Sig, Qm[np.ix_(Y, Dr)])
    C = Qp[np.ix_(Dr, Dr)] - Qp[np.ix_(Dr, Y)] @ np.linalg.solve(Sig, Qp[np.ix_(Y, Dr)])
    B = Qm[np.ix_(Dr, Y)] @ np.linalg.solve(Sig, Qp[np.ix_(Y, Dr)])
    return A, B, C


def full_cut(w, m, Dr):
    """Independent construction: the whole lattice with the slice sites of D doubled (lower copy attached to
    H_-, upper copy to H_+, slice links/masses split half-half), all other variables integrated."""
    var = []
    for s in sites:
        if s[0] == 0 and s[1] in Dr:
            var += [(s, "lo"), (s, "up")]
        else:
            var.append((s, ""))
    loc = {v: k for k, v in enumerate(var)}
    M = np.zeros((len(var), len(var)))

    def add(u, v, wt):
        i, j = loc[u], loc[v]
        M[i, i] += wt; M[j, j] += wt; M[i, j] -= wt; M[j, i] -= wt

    def copies(s, which):
        if s[0] == 0 and s[1] in Dr:
            return [(s, which)]
        return [(s, "")]

    for (a, b) in links:
        wt = w[(a, b)]
        if side(a) == 0 and side(b) == 0:
            for wh in ("lo", "up"):
                add(copies(a, wh)[0], copies(b, wh)[0], 0.5 * wt)
        else:
            wh = "lo" if min(a[0], b[0]) < 0 else "up"
            add(copies(a, wh)[0], copies(b, wh)[0], wt)
    for s in sites:
        if s[0] == 0 and s[1] in Dr:
            M[loc[(s, "lo")], loc[(s, "lo")]] += 0.5 * m[s]
            M[loc[(s, "up")], loc[(s, "up")]] += 0.5 * m[s]
        else:
            M[loc[(s, "")], loc[(s, "")]] += m[s]
    keep = [loc[((0, x), "lo")] for x in Dr] + [loc[((0, x), "up")] for x in Dr]
    rest = [k for k in range(len(var)) if k not in keep]
    Me = M[np.ix_(keep, keep)] - M[np.ix_(keep, rest)] @ np.linalg.solve(M[np.ix_(rest, rest)], M[np.ix_(rest, keep)])
    k = len(Dr)
    return Me[:k, :k], -Me[:k, k:], Me[k:, k:]


def full_logdet(w, m):
    loc = {s: k for k, s in enumerate(sites)}
    M = np.zeros((len(sites), len(sites)))
    for (a, b) in links:
        i, j = loc[a], loc[b]
        M[i, i] += w[(a, b)]; M[j, j] += w[(a, b)]; M[i, j] -= w[(a, b)]; M[j, i] -= w[(a, b)]
    for s in sites:
        M[loc[s], loc[s]] += m[s]
    return np.linalg.slogdet(M)[1]


def maxdiff(X, Y):
    return max(float(np.max(np.abs(a - b))) for a, b in zip(X, Y))


def transport(map_site, g, h):
    gT = {}
    for (a, b) in links:
        gT[key(map_site(a), map_site(b))] = g[(a, b)]
    return gT, {map_site(s): h[s] for s in sites}


Rsite = lambda s: (-s[0], L - 1 - s[1])
Psite = lambda s: (-s[0], s[1])

g = {l: rng.normal() for l in links}
h = {s: rng.normal() for s in sites}
hext = {s: 0.4 * rng.random() for s in sites}
gR, hR = transport(Rsite, g, h)
gP, hP = transport(Psite, g, h)
DR = sorted(L - 1 - x for x in D)
U = np.eye(len(D))[::-1]  # x in D (sorted) -> L-1-x in RD (sorted): order reversal
e0 = 0.4

# L1
w, m = coeffs(e0, g, h)
Qm, Qp = half_Q(-1, w, m), half_Q(1, w, m)
ABC_glue = kernel_ABC(Qm, Qp, D)
ABC_cut = full_cut(w, m, D)
err1 = maxdiff(ABC_glue, ABC_cut)
check("L1 full cut of the measure = Tr_Dbar |Psi_-><Psi_+| (finite e)", err1 < 1e-10, f"(max err {err1:.1e})")

# L2
wR, mR = coeffs(e0, gR, hR)
A, B, C = ABC_cut
AR, BR, CR = full_cut(wR, mR, DR)
err2 = maxdiff((AR, BR, CR), (U @ C @ U.T, U @ B.T @ U.T, U @ A @ U.T))
errZ = abs(full_logdet(wR, mR) - full_logdet(w, m))
check("L2 kernel covariance A'=UCU^T, B'=UB^TU^T, C'=UAU^T and Z[Rc]=Z[c] (finite e)", max(err2, errZ) < 1e-10,
      f"(kernel err {err2:.1e}, logdet err {errZ:.1e})")

# L2t teeth
w_x, m_x = coeffs(e0, g, h, hext)
wR_x, mR_x = coeffs(e0, gR, hR, hext)  # external field NOT transported
Ax, Bx, Cx = full_cut(w_x, m_x, D)
AxR, BxR, CxR = full_cut(wR_x, mR_x, DR)
t_a = maxdiff((AxR, BxR, CxR), (U @ Cx @ U.T, U @ Bx.T @ U.T, U @ Ax @ U.T))
t_b = float(np.max(np.abs(BR - U @ B @ U.T)))
QmR, QpR = half_Q(-1, wR, mR), half_Q(1, wR, mR)
dbl = kernel_ABC(Qm, Qm, D)
dblR = kernel_ABC(QmR, QmR, DR)
t_c = maxdiff(dblR, (U @ dbl[2] @ U.T, U @ dbl[1].T @ U.T, U @ dbl[0] @ U.T))
check("L2t TEETH (a) fixed non-transported field breaks covariance", t_a > 1e-3, f"(err {t_a:.3e})")
if len(D) > 1:
    check("L2t TEETH (b) unitary form without transpose fails (B not symmetric)", t_b > 1e-8, f"(err {t_b:.3e})")
else:
    print("N/A  L2t TEETH (b) |D| = 1: B is 1x1, the transpose is vacuous")
check("L2t TEETH (c) doubled reading of H_- is not covariant", t_c > 1e-3, f"(err {t_c:.3e})")

# L3 P-even data -> symmetric kernel
g_ev = {l: 0.5 * (g[l] + gP[l]) for l in links}
h_ev = {s: 0.5 * (h[s] + hP[s]) for s in sites}
we, me = coeffs(e0, g_ev, h_ev)
Ae, Be, Ce = full_cut(we, me, D)
err3 = max(float(np.max(np.abs(Ae - Ce))), float(np.max(np.abs(Be - Be.T))))
asym = max(float(np.max(np.abs(A - C))), float(np.max(np.abs(B - B.T))))
check("L3 P-even data: A = C, B = B^T (Hermitian cut); generic data not", err3 < 1e-10 and asym > 1e-3,
      f"(P-even err {err3:.1e}; generic asymmetry {asym:.3e})")


# L4 / L5 first order (central differences on exact finite-e kernels)
def tau_ABC(e, gd=g, hd=h):
    ww, mm = coeffs(e, gd, hd)
    return kernel_ABC(half_Q(-1, ww, mm), half_Q(1, ww, mm), D)


def mean_state_ABC(e):
    ww, mm = coeffs(e, g, h)
    Qmean = 0.5 * (half_Q(-1, ww, mm) + half_Q(1, ww, mm))
    return kernel_ABC(Qmean, Qmean, D)


def even_state_ABC(e):
    ww, mm = coeffs(e, g_ev, h_ev)
    Q = half_Q(-1, ww, mm)
    return kernel_ABC(Q, Q, D)


hs = 1e-5
dif = lambda f: tuple((p - q) / (2 * hs) for p, q in zip(f(hs), f(-hs)))
dA, dB, dC = dif(tau_ABC)
sw_even = (0.5 * (dA + dC), 0.5 * (dB + dB.T), 0.5 * (dA + dC))
sw_odd = (0.5 * (dA - dC), 0.5 * (dB - dB.T))
dm = dif(mean_state_ABC)
de = dif(even_state_ABC)
err4 = max(maxdiff(sw_even, dm), maxdiff(sw_even, de))
check("L4 first order: swap-even part of d tau = d(reduced state of Q_m) = d(state of c_even)", err4 < 1e-7,
      f"(max err {err4:.1e})")
odd_norm = max(float(np.max(np.abs(x))) for x in sw_odd)


def renyi_det(A_, B_, C_, n):
    k = A_.shape[0]
    W = np.zeros((n * k, n * k))
    for j in range(n):
        W[j*k:(j+1)*k, j*k:(j+1)*k] += A_ + C_
        j1 = (j + 1) % n
        W[j*k:(j+1)*k, j1*k:(j1+1)*k] -= B_
        W[j1*k:(j1+1)*k, j*k:(j+1)*k] -= B_.T
    W1 = A_ + C_ - B_ - B_.T
    return -0.5 * np.linalg.slogdet(W)[1] + 0.5 * n * np.linalg.slogdet(W1)[1]


A0, B0, C0 = tau_ABC(0.0)
errs5 = []
for n in (2, 3):
    f_full = lambda e: renyi_det(A0 + e * dA, B0 + e * dB, C0 + e * dC, n)
    f_even = lambda e: renyi_det(A0 + e * sw_even[0], B0 + e * sw_even[1], C0 + e * sw_even[2], n)
    d_full = (f_full(hs) - f_full(-hs)) / (2 * hs)
    d_even = (f_even(hs) - f_even(-hs)) / (2 * hs)
    errs5.append(abs(d_full - d_even))
    print(f"   n={n}: d ln Tr tau^n = {d_full:+.9f}, with swap-even exponent only = {d_even:+.9f}")
check("L5 anti-Hermitian first-order part nonzero, invisible in d ln Tr tau^n (n=2,3)",
      odd_norm > 1e-3 and max(errs5) < 1e-7, f"(odd part {odd_norm:.3e}; max err {max(errs5):.1e})")
check("L0 background symmetry: Q_-(0) = Q_+(0), tau(0) symmetric",
      maxdiff((A0, B0), (C0, B0.T)) < 1e-12)

# L6 doubled reading = full cut at the doubled configuration
g_dbl, h_dbl = {}, {}
for (a, b) in links:
    if min(a[0], b[0]) < 0 or (side(a) == 0 and side(b) == 0):
        g_dbl[(a, b)] = g[(a, b)]
for (a, b) in links:
    if (a, b) not in g_dbl:
        g_dbl[(a, b)] = g[key(Psite(a), Psite(b))]
for s in sites:
    h_dbl[s] = h[s] if s[0] <= 0 else h[Psite(s)]
wd, md = coeffs(e0, g_dbl, h_dbl)
err6 = maxdiff(dbl, full_cut(wd, md, D))
diffcfg = max(abs(g_dbl[l] - g[l]) for l in links if min(l[0][0], l[1][0]) >= 0 and not (side(l[0]) == 0 and side(l[1]) == 0))
check("L6 doubled reading of H_- = full cut at the doubled configuration, which differs from c on H_+",
      err6 < 1e-10 and diffcfg > 1e-3, f"(err {err6:.1e}; max |c_dbl - c| on H_+ {diffcfg:.3f})")
print("ALL PASS" if not FAILS else f"FAILURES: {FAILS}")
