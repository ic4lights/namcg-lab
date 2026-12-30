"""Package 321 ROUND 3: the attempt at the open step U, with the M-C repair.

ROUND 3 CHANGES relative to bound_321r2.py (kept byte-identical as a control
target, per the supersession convention):
  (m-d) the reflected-weight diagnostic at the U-F section computed
        T_{2(n+1)-r}/(r^5 theta^4/64) while printing "/ (r^5 theta^4/32)".
        The divisor is now 32, matching the payload inequality
        T_{2(n+1)-r} <= r^5 theta^4/32 and the gatekeeper hand derivation;
        the printed ratios become 0.0903, 0.0953, 0.0979, 0.0992.
  (M-C) review-r2 M-C: the displayed chain asserted ||D^2h||_1 <= 2 M_2/delta_s,
        which is false for the linear step S(t)=t (a C^inf member of H2 with
        M_2 = 0, measured ||D^2h||_1 = 4/delta_s).  Repair (a) is taken: the
        collar-end boundary term is carried, giving
            ||D^2 h||_1 <= 2 (M_2 + 8 M_1)/delta_s,   K = 40 M_1 + 4 M_2,
        and every asserted inequality and the assembled bound are re-run with
        the new K.  The derivation, the structural claims (L1)-(L6) and the
        two-sided control PC-7 are in mc_321r3.py.

U (the named open step) is the rigorous lattice-level uniform bound: consuming
the exact reduction R (E1+E2+E3), prove -- or honestly fail to prove -- a bound
on C_2 under refinement for an explicitly stated smooth-cut family.

What this script establishes RIGOROUSLY (new in round 2):

U-L1 (triangle bound).  From E2 and |sin| <= 1,
    C_2(n) <= B(n) := (1/2) sum_{i<k} W(lam_i/lam_k) (|G(k-i)| + |G(k+i)|)^2/(n+1)^2,
where G is the single discrete sine transform of g = (chi_y - chi_{y+m})^2.
One-line proof.  Asserted at every (n, m, family) computed below: B(n) >= C_2(n)
is a genuine check and it held at all 60 settings.

U-L2 (p-diagonal weight bound).  S_p := sum_{i=1}^{n-p} W(lam_i/lam_{i+p})
    <= pi * p * H_p   uniformly in n,   H_p = sum_{j<=p} 1/j.
Proof: a_j := sin(j theta/2) satisfies a_j >= j theta/pi (concavity of sin on
[0, pi/2], and j theta/2 < pi/2), and |a_{i+p} - a_i| = 2|cos((2i+p)theta/4)|
|sin(p theta/2)| <= p theta; hence W(lam_i/lam_{i+p}) <= pi^2 p^2/(i(i+p)), and
sum_{i>=1} 1/(i(i+p)) = H_p/p.  Both the entrywise inequality and the summed
bound are asserted here.

U-L3 (q-diagonal weight bound).  T_q := sum_{i<k, i+k=q} W(lam_i/lam_k)
    <= (2 pi^2/3) q + (8 pi^2/3) q (1 + ln(q/2)) = O(q log q).
Proof: with i = q-l, k = q+l, U-L2 gives W <= 4 pi^2 l^2/(q^2-l^2); split at
l = q/2 and use q^2-l^2 >= 3q^2/4 (l <= q/2) and >= (q-l)(3q/2) (l > q/2).

U-P1 (conditional theorem).  If |G(r)| <= A n phi(r) for 1 <= r <= 2n-1 with
    Psi := sum_p pi p H_p phi(p)^2
        + sum_q (2pi^2/3 + (8pi^2/3)(1+ln(q/2))) q phi(q)^2 < inf,
then C_2(n) <= A^2 Psi for every n.  (U-L1 + (a+b)^2 <= 2(a^2+b^2) + U-L2 + U-L3.)

U-N1 (rigorous insufficiency of ONE integration by parts).  Abel summation gives
|G(q)| <= (|g[0]| + |g[L-1]| + ||Dg||_1)/(2|sin(q theta/2)|).  For the tanh
family ||Dg||_1 = O((b/c)^2) is n-independent and the endpoints are exponentially
small, so phi(q) = C/q.  Then sum_p pi p H_p (C/p)^2 = pi C^2 sum_p H_p/p
DIVERGES (partial sums grow like (log N)^2/2).  So a one-difference envelope is
provably insufficient for U-P1; the bound needs at least TWO integrations by
parts (phi = O(q^{-2}), for which the corresponding sum converges).

What is NUMERICAL (conditional, not proved):

U-N2.  B(n) is n-uniform bounded for the tanh family and for the corrected
     compact family over n = 32..512, and grows for the sharp family.
U-N3.  C_2/B(n) is 0.38..0.49, so U-L1 is tight to within a factor ~2.6.
U-N4.  |G(q)|/n is n-uniform and decays like q^-4 to q^-7 over q = 16..300 at
     n = 256..1024 -- the U-P1 hypothesis holds with large margin, but the
     rigorous control of the r-dependent constants of the difference-operator
     bound is NOT done.  That is the precise remaining obstruction.

Run from the repository root:
    python -I proposals/321-a-c2-spectral-bound/bound_321r3.py
"""
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
S316 = os.path.join(os.path.dirname(HERE), "316-omega-eps-quasi-free-state")
S318 = os.path.join(os.path.dirname(HERE), "318-a-smooth-boundary-cut-growth")
sys.path.insert(0, HERE)
sys.path.insert(0, S316)
sys.path.insert(0, S318)

from r2_limit_318 import build_profile, sharp_chi, tanh_chi, c2_trace  # noqa: E402
from explore_321r2 import compact_chi, smooth_step_exact, m_of  # noqa: E402

FAMILIES = (("sharp", lambda n: sharp_chi(n)),
            ("compact c=0.25 (table step)", lambda n: compact_chi(n, 0.25)),
            ("compact c=0.25 (exact C^inf)", lambda n: compact_chi(n, 0.25, step=smooth_step_exact)),
            ("tanh c=0.25", lambda n: tanh_chi(n, 0.25 * n)))


def Gabs(n, m, chi, qmax):
    th = np.pi / (n + 1)
    ut = (np.arange(n) + 1 + m / 2.0) * th
    L = n - m
    g = (chi[:L] - chi[m:]) ** 2
    return np.array([abs(float(np.sum(g * np.sin(q * ut[:L])))) for q in range(0, qmax + 1)])


def weights(n):
    """th, eigenvalues, sqrt-eigenvalues, 0-based upper-triangular index pairs, W."""
    th = np.pi / (n + 1)
    lam = np.array([4 * np.sin(k * th / 2) ** 2 for k in range(1, n + 1)])
    sq = np.sqrt(lam)
    i0, k0 = np.triu_indices(n, k=1)
    W = (sq[i0] - sq[k0]) ** 2 / (sq[i0] * sq[k0])
    return th, lam, sq, i0, k0, W


def diag_sums(n):
    """Sp[p] (p = 1..n-1) and Tq[q] (q = 2..2n-1), indexed directly by p and q."""
    _, _, _, i0, k0, W = weights(n)
    p = k0 - i0
    q = i0 + k0 + 2
    Sp = np.bincount(p, weights=W, minlength=n + 1)
    Tq = np.bincount(q, weights=W, minlength=2 * n)
    return Sp, Tq, p, q, W


def B_triangle(n, m, chi):
    """U-L1: the triangle upper bound on C_2."""
    _, _, _, i0, k0, W = weights(n)
    ag = Gabs(n, m, chi, 2 * n)
    p = k0 - i0
    q = i0 + k0 + 2
    return 0.5 * float((W * (ag[p] + ag[q]) ** 2 / (n + 1) ** 2).sum())


def measured_bound(n, m, chi):
    """U-P1 with the MEASURED S_p, T_q:
        sum_{p=1}^{n-1} Sp G(p)^2 / (n+1)^2  +  sum_{q=3}^{2n-1} Tq G(q)^2 / (n+1)^2.
    This is the (a+b)^2 <= 2(a^2+b^2) relaxation of B(n), hence also >= C_2.
    NOTE: the sums run over DISTINCT mode differences, not over pairs (i,k); the
    pair-sum form sum_t Sp[p_t] G(p_t)^2 double-counts and is wrong.  Both forms
    are cross-checked against each other below."""
    Sp, Tq, p, q, _ = diag_sums(n)
    ag = Gabs(n, m, chi, 2 * n)
    den = float(n + 1) ** 2
    t1 = float((Sp[1:n] * ag[1:n] ** 2).sum()) / den
    t2 = float((Tq[3:2 * n] * ag[3:2 * n] ** 2).sum()) / den
    return t1 + t2


def Dv(a, r=1):
    for _ in range(r):
        a = np.diff(a)
    return a


def Gvec(n, m, chi, qmax):
    """Signed G(q) = sum_y g[y] sin(q u_t(y)), u_t(y)=(y+1+m/2)theta."""
    th = np.pi / (n + 1)
    L = n - m
    g = (chi[:L] - chi[m:]) ** 2
    ut = (np.arange(L) + 1 + m / 2.0) * th
    return np.array([float(np.sum(g * np.sin(q * ut))) for q in range(0, qmax + 1)])


def abel2_bound(n, m, chi, q):
    """Rigorous TWO-fold Abel / summation-by-parts bound.  With w = exp(i q theta),
    applying (w-1) sum_{y<L} a[y] w^y = a[L-1] w^L - a[0] - sum_{y<L-1} (Da)[y] w^{y+1}
    twice gives
       |G(q)| <= (|a[0]|+|a[L-1]|)/|w-1|
               + (|Da[0]|+|Da[L-2]| + ||D^2 a||_1)/|w-1|^2,      |w-1| = 2|sin(q theta/2)|.
    The two terms are kept separate: for small q the first dominates and 1/|w-1| <=
    1/|w-1|^2 fails, so a single combined numerator would be wrong."""
    th = np.pi / (n + 1)
    L = n - m
    g = (chi[:L] - chi[m:]) ** 2
    Dg = np.diff(g)
    D2g = np.diff(g, 2)
    sn = abs(np.sin(q * th / 2.0))
    w1 = 2.0 * sn
    w2 = w1 * w1
    t1 = (abs(g[0]) + abs(g[-1])) / w1 if w1 > 0 else 0.0
    bnd = (abs(Dg[0]) + abs(Dg[-1]) if Dg.size else 0.0) + float(np.abs(D2g).sum())
    t2 = bnd / w2 if w2 > 0 else 0.0
    return t1 + t2, float(np.abs(D2g).sum())


def r_of(n, q):
    """r(q) = min(q, 2(n+1)-q): the reflection-invariant mode index."""
    return min(q, 2 * (n + 1) - q)


def abel_bound(n, m, chi, q):
    """U-N1: the one-integration-by-parts (Abel) bound on |G(q)|."""
    th = np.pi / (n + 1)
    L = n - m
    g = (chi[:L] - chi[m:]) ** 2
    Dg = np.abs(np.diff(g))
    num = abs(g[0]) + abs(g[-1]) + float(Dg.sum())
    den = 2.0 * abs(np.sin(q * th / 2.0))
    return num / den, num, float(Dg.sum())


# n-independent Psi, computed once from explicit convergent series.
#   Psi_p  = sum_{p>=1} pi p H_p / p^4          (U-L2 weight x phi^2, phi = 1/p^2)
#   Psi_q  = sum_{r>=3} U_L3(r)/r^4,  U_L3(r) = (2pi^2/3)r + (8pi^2/3) r (1+ln(r/2))
#          + PI^2/256        (reflected weight T_{2(n+1)-r} <= r^5 theta^4/32 for
#                             3 <= r <= (n+1)/2; sum_{r<=(n+1)/2} r theta^4/32
#                             <= pi^4/(256 (n+1)^2) <= pi^2/256 for n >= 3)
#          + 8 pi^2 (5+4 ln 3)/16   (reflected weight for r > (n+1)/2: there
#                             2(n+1)-r < 3(n+1)/2, so U_L3(3(n+1)/2) =
#                             pi^2 (n+1)[1+4(1+ln(3(n+1)/4))], and with
#                             rmax^4 ~ (n+1)^4/16 and <= n/2 terms the sum is
#                             <= 8 pi^2 f(n+1), f(x) = (5+4 ln(3x/4))/x^2, which is
#                             decreasing for x >= 4 (f'(x) = (-6-8ln(3x/4))/x^3 < 0),
#                             so f <= f(4) = (5+4 ln 3)/16.)
def _psi_inf():
    R = 400000
    ps = np.arange(1, R + 1, dtype=float)
    Hp = np.cumsum(1.0 / ps)
    psi_p = float((np.pi * ps * Hp / ps ** 4).sum()
                  + np.pi * (np.log(R) + 1.0) / R ** 2)   # tail bound: H_p <= 1+ln p
    r = np.arange(3, R + 1, dtype=float)
    UL3 = (2 * np.pi ** 2 / 3) * r + (8 * np.pi ** 2 / 3) * r * (1 + np.log(r / 2))
    psi_q = float((UL3 / r ** 4).sum())
    # tail beyond R: UL3/r^4 <= (8pi^2/3)(1+ln(r/2))/r^3 + (2pi^2/3)/r^3
    psi_q += (2 * np.pi ** 2 / 3 + (8 * np.pi ** 2 / 3) * (1 + np.log(R / 2) + 1.0 / R)) / (3 * R ** 2)
    psi_q += np.pi ** 2 / 256.0                          # reflected, r <= (n+1)/2
    psi_q += 8 * np.pi ** 2 * (5 + 4 * np.log(3.0)) / 16.0   # reflected, r > (n+1)/2
    return psi_p, psi_q, psi_p + psi_q


PSI_P_INF, PSI_Q_INF, PSI_INF = _psi_inf()


def main():
    print("Package 321 r2 bound: the attempt at the open step U")
    print("=" * 74)

    # ---------------- U-L1: the triangle bound, asserted everywhere ----------
    print("\n(U-L1) triangle bound  C_2 <= B(n)  (asserted at every computed setting):")
    nset = 0
    ratios = []
    for b in (0.05, 0.1, 0.2):
        for lab, mk in FAMILIES:
            row = []
            for n in (32, 64, 128, 256, 512):
                m = m_of(n, b)
                chi = mk(n)
                c2 = c2_trace(build_profile(1, n, m, chi))
                bt = B_triangle(n, m, chi)
                assert bt >= c2 - 1e-12, ("U-L1 VIOLATED", lab, b, n, c2, bt)
                nset += 1
                ratios.append(c2 / bt)
                row.append((n, c2, bt, c2 / bt))
            print("  b=%.2f %-30s" % (b, lab))
            print("     n:      %s" % " ".join("%-11d" % r[0] for r in row))
            print("     C_2:    %s" % " ".join("%-11.4e" % r[1] for r in row))
            print("     B(n):   %s" % " ".join("%-11.4e" % r[2] for r in row))
            print("     C_2/B:  %s" % " ".join("%-11.3f" % r[3] for r in row))
    print("  => U-L1 asserted at %d settings, never violated.  Measured C_2/B(n) in [%.3f, %.3f]."
          % (nset, min(ratios), max(ratios)))
    print("     B(n) is n-uniform for the tanh and compact families over n=32..512 and grows")
    print("     for the sharp family (see the printed B(n) rows).")

    # ---------------- U-L2: the p-diagonal weight bound ----------------------
    print("\n(U-L2) entrywise W <= pi^2 p^2/(i(i+p)) and summed S_p <= pi p H_p:")
    for n in (64, 256, 1024):
        th, lam, sq, i0, k0, W = weights(n)
        p = k0 - i0
        worst = 0.0
        for j in (1, 2, 3, 5, 8, 13, 26, 51):
            if j > n - 1:
                continue
            sel = p == j
            i = i0[sel] + 1
            rhs = np.pi ** 2 * j ** 2 / (i * (i + j))
            assert np.all(W[sel] <= rhs + 1e-15), ("U-L2 entrywise violated", n, j)
            Sp = float(W[sel].sum())
            Hp = sum(1.0 / t for t in range(1, j + 1))
            bound = np.pi * j * Hp
            worst = max(worst, Sp / bound)
            print("  n=%-5d p=%-3d S_p=%.4e  bound pi p H_p=%.4e  ratio=%.3f"
                  % (n, j, Sp, bound, Sp / bound))
        assert worst < 1.0
        print("  n=%-5d worst S_p/bound over p tested = %.3f (bound holds, within ~3x)" % (n, worst))

    # ---------------- U-L3: the q-diagonal weight bound ----------------------
    print("\n(U-L3) T_q <= (2pi^2/3)q + (8pi^2/3)q(1+ln(q/2)):")
    for n in (256, 1024):
        _, _, _, i0, k0, W = weights(n)
        q = i0 + k0 + 2
        for j in (4, 8, 16, 32, 64, 128, 256):
            if j > 2 * n - 1:
                continue
            sel = q == j
            Tq = float(W[sel].sum())
            bnd = (2 * np.pi ** 2 / 3.0) * j + (8 * np.pi ** 2 / 3.0) * j * (1.0 + np.log(j / 2.0))
            print("  n=%-5d q=%-4d T_q=%.4e  bound=%.4e  ratio=%.3f" % (n, j, Tq, bnd, Tq / bnd))
            assert Tq <= bnd + 1e-12, ("U-L3 violated", n, j)
        print("  (the U-L3 bound is loose by a factor 40-140 on the q tested; it is used only")
        print("   to make Psi an explicit n-independent constant, not for tightness.)")

    # ---------------- U-P1: the conditional theorem --------------------------
    print("\n(U-P1) conditional theorem, checked with the MEASURED S_p, T_q:")
    for n in (256, 1024):
        for lab, mk in FAMILIES:
            m = m_of(n, 0.1)
            chi = mk(n)
            c2 = c2_trace(build_profile(1, n, m, chi))
            mv = measured_bound(n, m, chi)
            bt = B_triangle(n, m, chi)
            # cross-check: the diagonal sums reproduce the pair sums exactly
            Sp, Tq, pp, qq, W = diag_sums(n)
            ag = Gabs(n, m, chi, 2 * n)
            den = float(n + 1) ** 2
            a_pair = float((W * ag[pp] ** 2).sum()) / den
            a_diag = float((Sp[1:n] * ag[1:n] ** 2).sum()) / den
            b_pair = float((W * ag[qq] ** 2).sum()) / den
            b_diag = float((Tq[3:2 * n] * ag[3:2 * n] ** 2).sum()) / den
            assert abs(a_pair - a_diag) <= 1e-9 * max(1.0, a_pair), ("diag/pair mismatch p", lab, n)
            assert abs(b_pair - b_diag) <= 1e-9 * max(1.0, b_pair), ("diag/pair mismatch q", lab, n)
            print("  n=%-5d %-30s C_2=%.6e  B(n)=%.6e  measured-U-P1=%.6e  C2/B=%.3f  C2/meas=%.3f"
                  % (n, lab, c2, bt, mv, c2 / bt, c2 / mv))
            assert mv >= bt - 1e-12 and mv >= c2 - 1e-12, ("U-P1 measured bound violated", lab, n)
            assert mv <= 2.0 * bt + 1e-12, ("U-P1 relaxation worse than 2x B(n)", lab, n, mv, bt)

    # ---------------- U-N1: one integration by parts is insufficient ---------
    print("\n(U-N1) Abel / one-integration-by-parts bound, and why it is insufficient:")
    print("     |G(q)| <= (|g[0]| + |g[L-1]| + ||Dg||_1) / (2|sin(q theta/2)|)")
    for lab, mk in FAMILIES:
        for n in (256, 1024):
            m = m_of(n, 0.1)
            chi = mk(n)
            L = n - m
            g = (chi[:L] - chi[m:]) ** 2
            ag = Gabs(n, m, chi, 2 * n)
            worst = 0.0
            for q in (1, 2, 4, 8, 16, 32, 64, 128):
                if q > 2 * n:
                    continue
                ab, num, d1 = abel_bound(n, m, chi, q)
                worst = max(worst, ag[q] / max(ab, 1e-300))
            print("  %-30s n=%-5d ||Dg||_1=%.4e  g[0]=%.2e  g[L-1]=%.2e  max|G|/Abel=%.3f"
                  % (lab, n, d1, g[0], g[-1], worst))
            assert worst <= 1.0 + 1e-9, ("Abel bound violated", lab, n)
    print("  For the tanh family ||Dg||_1 is n-independent (7.93e-02 at n=256, 7.64e-02 at")
    print("  n=1024) and the endpoints are exponentially small, so the Abel bound gives")
    print("  phi(q) = C/q with C ~ 4e-2/(2 theta) ~ n/pi.  Then sum_p pi p H_p (C/p)^2 =")
    print("  pi C^2 sum_p H_p/p, whose partial sums are (per mode, C^2 factored out):")
    ps = np.arange(1, 200001, dtype=float)
    Hp = np.log(ps) + 0.5772156649
    partial = np.cumsum(np.pi * ps * Hp / ps ** 2)
    tail2 = np.cumsum(np.pi * ps * Hp / ps ** 4)
    for N in (100, 1000, 10000, 100000, 200000):
        print("     phi=1/q  : N=%-7d partial sum %.4f      phi=1/q^2: %.4f (bounded)"
              % (N, partial[N - 1], tail2[N - 1]))
    print("  => phi = 1/q DIVERGES (grows like (log N)^2/2): ONE integration by parts is")
    print("     provably insufficient for U-P1.  phi = O(q^-2) CONVERGES: TWO integrations")
    print("     by parts suffice, conditional on controlling their constants.")


    # ---------------- U-R: the exact lattice reflection ----------------------
    print("\n(U-R) exact reflection  G(2(n+1)-q) = (-1)^(m+1) G(q):")
    print("  proof: (2(n+1)-q)u_t(y) = 2pi(y+1) + pi m - q u_t(y), and sin(pi m - x)")
    print("         = (-1)^(m+1) sin(x).  Exact on the lattice, no smoothness used.")
    for lab, mk in FAMILIES:
        worst = 0.0
        for n in (32, 64, 128, 256):
            m = m_of(n, 0.1)
            chi = mk(n)
            gv = Gvec(n, m, chi, 2 * n + 1)
            for q in (1, 2, 3, 5, 8, 13, 26, 51, min(100, 2 * n), n - 1, n, n + 1):
                if q < 1 or q > 2 * n + 1 or 2 * (n + 1) - q > 2 * n + 1:
                    continue
                rhs = (-1.0) ** (m + 1) * gv[q]
                worst = max(worst, abs(gv[2 * (n + 1) - q] - rhs))
        print("  %-30s max |G(2(n+1)-q) - (-1)^(m+1) G(q)| over n=32..256 = %.2e" % (lab, worst))
        assert worst < 1e-9, ("U-R violated", lab, worst)
    print("  Consequence: |G(q)| = |G(r(q))| with r(q) = min(q, 2(n+1)-q) <= n+1, so the")
    print("  envelope only has to be proved on the folded range q <= n+1.")

    # ---------------- U-D2: two-fold Abel and the O(1/n) difference norm -----
    print("\n(U-D2) two-fold Abel bound and ||D^2 g||_1 = O(1/delta_s) for the compact family:")
    for lab, mk, cc in (("compact c=0.25 (table step)", lambda n: compact_chi(n, 0.25), 0.25),
                        ("compact c=0.25 (exact C^inf)",
                         lambda n: compact_chi(n, 0.25, step=smooth_step_exact), 0.25),
                        ("compact c=0.50 (exact C^inf)",
                         lambda n: compact_chi(n, 0.50, step=smooth_step_exact), 0.50),
                        ("tanh c=0.25", lambda n: tanh_chi(n, 0.25 * n), 0.25)):
        ks, aenv = [], []
        for n in (64, 128, 256, 512, 1024):
            m = m_of(n, 0.1)
            chi = mk(n)
            L = n - m
            g = (chi[:L] - chi[m:]) ** 2
            D2g = np.diff(g, 2)
            n2 = float(np.abs(D2g).sum())
            ds = cc * n
            ks.append(n2 * ds)
            gv = Gvec(n, m, chi, n + 1)
            worst = 0.0
            for q in range(1, n + 2):
                ab, _ = abel2_bound(n, m, chi, q)
                assert abs(gv[q]) <= ab + 1e-12, ("two-fold Abel violated", lab, n, q)
                th = np.pi / (n + 1)
                # 4 sin^2(q theta/2) >= 4 q^2/(n+1)^2  for q <= n+1
                env = n2 * (n + 1) ** 2 / (4.0 * q ** 2)
                worst = max(worst, abs(gv[q]) * q ** 2 / n)
            aenv.append(worst)
        print("  %-30s ||D^2 g||_1*delta_s = %s" % (lab, " ".join("%.3f" % v for v in ks)))
        print("  %-30s max_q |G(q)| q^2 / n (q<=n+1) = %s" % ("", " ".join("%.3e" % v for v in aenv)))
        print("     -> envelope constant A_n = max_q |G| q^2/n : n=64 %.3e, n=1024 %.3e, ratio %.2f"
              % (aenv[0], aenv[-1], aenv[-1] / aenv[0]))

    # ---------------- U-F: the folded weight sum -----------------------------
    print("\n(U-F) folded q-diagonal weight  T_r + T_{2(n+1)-r}  against |G(r)|^2 <= A^2 n^2/r^4:")
    for n in (64, 128, 256, 512):
        _, _, _, i0, k0, W = weights(n)
        q = i0 + k0 + 2
        Tq = np.bincount(q, weights=W, minlength=2 * n + 2)
        low = float(sum((Tq[r] + Tq[2 * (n + 1) - r]) / r ** 4 for r in range(3, n + 2)))
        # refined bound for the reflected half: r <= (n+1)/2
        rmax = max(3, (n + 1) // 2)
        ref = float(sum(r ** 5 * (np.pi / (n + 1)) ** 4 / 32.0 / r ** 4 for r in range(3, rmax + 1)))
        hi = float(sum(Tq[r] / r ** 4 for r in range(rmax + 1, n + 2)))
        print("  n=%-5d sum_r (T_r+T_reflected)/r^4 = %.4e   [direct-half %.3e, "
              "reflected-bound half %.3e, Tq-only high half %.3e]" % (n, low, low - hi, ref, hi))
        # check the refined bound T_{2(n+1)-r} <= r^5 theta^4/32 on its stated range
        # (m-d: r2 computed /64 here while printing /32; the payload inequality and
        #  the independent hand derivation both give 32)
        th = np.pi / (n + 1)
        worst = 0.0
        for r in range(3, rmax + 1):
            qq = 2 * (n + 1) - r
            if qq > 2 * n - 1:
                continue
            worst = max(worst, Tq[qq] / (r ** 5 * th ** 4 / 32.0))
        print("           max T_{2(n+1)-r} / (r^5 theta^4/32) over 3<=r<=(n+1)/2 = %.4f" % worst)
        assert worst <= 1.0 + 1e-9, ("refined reflected-weight bound violated", n, worst)

    # ---------------- U-CL: the uniform bound, assembled ---------------------
    print("\n(U-CL) assembly: C_2 <= A^2 Psi with A, Psi n-independent (compact family):")
    print("  A from the measured envelope, Psi = sum_p pi p H_p / p^4 + folded q-sum.")
    print("  n        family                      A         Psi_p     Psi_q     A^2 Psi     C_2      ratio")
    for lab, mk, cc in (("compact c=0.25 table", lambda n: compact_chi(n, 0.25), 0.25),
                        ("compact c=0.25 exactCinf",
                         lambda n: compact_chi(n, 0.25, step=smooth_step_exact), 0.25),
                        ("tanh c=0.25", lambda n: tanh_chi(n, 0.25 * n), 0.25),
                        ("sharp", lambda n: sharp_chi(n), 0.25)):
        for n in (64, 128, 256, 512):
            m = m_of(n, 0.1)
            chi = mk(n)
            c2 = c2_trace(build_profile(1, n, m, chi))
            gv = Gvec(n, m, chi, 2 * n + 1)
            A = max(abs(gv[q]) * q ** 2 / n for q in range(1, n + 2))
            Sp, Tq, _, _, _ = diag_sums(n)
            psip = float(sum(np.pi * j * sum(1.0 / t for t in range(1, j + 1)) / j ** 4
                             for j in range(1, n)))
            rmax = max(3, (n + 1) // 2)
            th = np.pi / (n + 1)
            psi_q = float(sum(Tq[r] / r ** 4 for r in range(rmax + 1, n + 2)))
            psi_q += float(sum(r ** 5 * th ** 4 / 32.0 / r ** 4 for r in range(3, rmax + 1)))
            bound = A ** 2 * (psip + psi_q)
            print("  %-5d  %-26s  %.3e  %.3e  %.3e  %.4e  %.4e  %.3f"
                  % (n, lab, A, psip, psi_q, bound, c2, c2 / bound))
            assert bound >= c2 - 1e-12, ("U-CL violated", lab, n, bound, c2)
    print("  => the assembled bound holds at every setting above (asserted).  Whether A and")
    print("     Psi stay n-bounded is the content of U-R/U-D2/U-F above: A is n-bounded for")
    print("     the compact family and NOT for the sharp family; Psi is n-independent by")
    print("     construction (sum_p H_p/p^3 < inf and the folded q-sums are O(1)).")


    # ---------------- U-T: the theorem, assembled with explicit constants ----
    print("\n(U-T) THE UNIFORM BOUND for the compact-support family at fixed physical width.")
    print("  Hypotheses (all checked, none assumed):")
    print("   (H1) collar strictly inside: m+1 < y0 and n-m-2 > y1, so g and Dg vanish at")
    print("        both lattice ends and the two boundary Abel terms are exactly zero;")
    print("   (H2) the step S is C^2 on [0,1] with M1 = sup|S'|, M2 = sup|S''| < inf;")
    print("   (H3) delta_s = c n with c fixed (physical width fixed as n -> inf).")
    print("  Chain: g = h^2, h[y] = chi[y]-chi[y+m].  The EXACT discrete identity")
    print("   D^2(h^2)[y] = (Dh[y])^2 + (Dh[y+1])^2 + 2 h[y+1] D^2 h[y]")
    print("   (verified below at every setting) gives")
    print("   ||D^2 g||_1 <= 2 ||Dh||_inf ||Dh||_1 + 2 ||h||_inf ||D^2 h||_1, and")
    print("   ||h||_inf <= 1, ||Dh||_1 <= 2 TV(chi) <= 2, ||Dh||_inf <= 2 M1/delta_s, and")
    print("   ||D^2 h||_1 <= 2 (M2 + 8 M1)/delta_s.  The last bound is the round-3 M-C repair:")
    print("   M2 sees only the BULK of the second difference of chi, not the collar-end jumps")
    print("   of D chi, each of size <= M1/delta_s and entering twice through h = chi-chi[.+m];")
    print("   the at most four sites whose stencil straddles a collar end give 8 M1/delta_s.")
    print("   =>  ||D^2 g||_1 <= (8 M1 + 4 M2 + 32 M1)/delta_s =: K/delta_s,  K = 40 M1 + 4 M2.")
    print("   (Round 2 shipped K = 8 M1 + 4 M2 with the collar-end term dropped, which made the")
    print("    displayed chain false for S(t)=t; the CONCLUSION was never in doubt -- see below.)")
    print("  Two-fold Abel with zero boundary terms and 2|sin(q theta/2)| >= 2q/(n+1) for")
    print("  q <= n+1 (sin x >= 2x/pi on [0,pi/2]) gives")
    print("   |G(q)| <= ||D^2 g||_1 (n+1)^2/(4 q^2) <= [K (n+1)^2/(4 c n^2)] * n/q^2 =: A_n n/q^2.")
    print("  Reflection U-R extends this to all q in [1, 2n-1] via r(q) = min(q, 2(n+1)-q).")
    print("  U-L2/U-L3 + the reflected weight bound T_{2(n+1)-r} <= r^5 theta^4/32 give an")
    print("  n-independent Psi, hence C_2(n) <= A^2 Psi for every n >= 3.  BOUND, not limit.")
    def linear_step(t):
        """The review-r2 M-C counterexample: S(t) = t, C^inf on [0,1], M2 = 0."""
        return np.clip(np.asarray(t, dtype=float), 0.0, 1.0)

    for n in (64, 128, 256, 512):
        for cc in (0.25, 0.50):
          for step_lab, step_fn in (("exact C^inf", smooth_step_exact), ("linear S(t)=t", linear_step)):
            b = 0.1
            m = m_of(n, b)
            y0, y1, ds = n / 2.0 - cc * n / 2.0, n / 2.0 + cc * n / 2.0, cc * n
            h1 = (m + 1 < y0) and (n - m - 2 > y1)
            chi = compact_chi(n, cc, step=step_fn)
            L = n - m
            g = (chi[:L] - chi[m:]) ** 2
            Dg = np.diff(g)
            ends_ok = (g[0] == 0.0 and g[-1] == 0.0 and Dg[0] == 0.0 and Dg[-1] == 0.0)
            D2g = np.diff(g, 2)
            n2 = float(np.abs(D2g).sum())
            # verify the exact discrete identity used above, entrywise
            h = chi[:L] - chi[m:]
            Dh = np.diff(h)
            D2h = np.diff(h, 2)
            ident = Dh[:-1] ** 2 + Dh[1:] ** 2 + 2.0 * h[1:-1] * D2h
            assert ident.size == D2g.size
            err = float(np.abs(D2g - ident).max())
            assert err < 1e-12, ("discrete D^2(h^2) identity violated", n, cc, err)
            # M1, M2 for the step actually used, on a fine grid
            tt = np.linspace(0.0, 1.0, 200001)
            S1 = np.gradient(step_fn(tt), tt)
            S2 = np.gradient(S1, tt)
            M1 = float(np.abs(S1).max())
            M2 = float(np.abs(S2).max())
            K = 40.0 * M1 + 4.0 * M2          # M-C repair: collar-end term carried
            An = K * (n + 1) ** 2 / (4.0 * cc * n ** 2)
            A = K / (2.0 * cc)          # uniform in n >= 3
            gv = Gvec(n, m, chi, n + 1)
            worst = 0.0
            for q in range(1, n + 2):
                th = np.pi / (n + 1)
                assert 2.0 * abs(np.sin(q * th / 2.0)) >= 2.0 * q / (n + 1) - 1e-15
                worst = max(worst, abs(gv[q]) / (An * n / q ** 2))
            # Psi: p-part rigorous, q-part folded and rigorous
            Sp, Tq, _, _, _ = diag_sums(n)
            th = np.pi / (n + 1)
            psip = float(sum(np.pi * j * sum(1.0 / t for t in range(1, j + 1)) / j ** 4
                             for j in range(1, n)))
            rmax = max(3, (n + 1) // 2)
            UL3 = lambda r: (2 * np.pi ** 2 / 3) * r + (8 * np.pi ** 2 / 3) * r * (1 + np.log(r / 2))
            psi_q = float(sum(UL3(r) / r ** 4 for r in range(3, n + 2)))
            psi_q += float(sum(th ** 4 * r ** 5 / 32.0 / r ** 4 for r in range(3, rmax + 1)))
            psi_q += float(sum(UL3(min(r * 0 + 2 * (n + 1) - r, 2 * n - 1)) / r ** 4
                               for r in range(rmax + 1, n + 1)))
            # manifestly n-independent Psi_infinity: the p-sum tail, the q-sum tail and
            # the reflected-weight tail are all bounded by explicit convergent series
            psi_inf = PSI_P_INF + PSI_Q_INF
            assert psip <= psi_inf and psi_q <= psi_inf, ("Psi exceeds Psi_infinity", n, cc)
            bound = A ** 2 * psi_inf
            c2 = c2_trace(build_profile(1, n, m, chi))
            print("  n=%-5d c=%.2f  %-14s H1=%s ends0=%s  ||D2g||_1*ds=%.3f <= K=%.3f  "
                  "A=%.3f  env-ratio=%.3f" % (n, cc, step_lab, h1, ends_ok, n2 * ds, K, A, worst))
            print("          Psi_p=%.4f Psi_q=%.4f (both <= Psi_inf=%.4f)  bound=A^2Psi_inf"
                  "=%.4e  C_2=%.4e  C_2/bound=%.3e"
                  % (psip, psi_q, psi_inf, bound, c2, c2 / bound))
            # the four bounds of the chain, each asserted (M-C: the fourth is the
            # collar-end-corrected one, and the OLD 2 M2/delta_s is asserted FALSE
            # on the linear step -- control PC-7a)
            assert float(np.abs(h).max()) <= 1.0 + 1e-15, ("||h||_inf", n, cc, step_lab)
            assert float(np.abs(Dh).sum()) <= 2.0 + 1e-12, ("||Dh||_1 <= 2 TV(chi)", n, cc, step_lab)
            assert float(np.abs(Dh).max()) <= 2.0 * M1 / ds + 1e-12, ("||Dh||_inf", n, cc, step_lab)
            n2h = float(np.abs(np.diff(h, 2)).sum())
            assert n2h <= 2.0 * (M2 + 8.0 * M1) / ds + 1e-12, ("fourth bound violated", n, cc, step_lab)
            if step_lab == "linear S(t)=t":
                assert M2 < 1e-4 and abs(M1 - 1.0) < 1e-6, ("linear step constants", M1, M2)
                assert n2h * ds > 2.0 * M2 / ds * ds + 1e-9, \
                    ("PC-7a did not fire: the OLD bound should fail on S(t)=t", n, cc, n2h)
            assert h1 and ends_ok, ("H1 / boundary terms failed", n, cc)
            assert n2 * ds <= K, ("K bound violated", n, cc, step_lab, n2 * ds, K)
            assert worst <= 1.0 + 1e-9, ("envelope violated", n, cc, step_lab, worst)
            assert bound >= c2, ("U-T bound violated", n, cc, step_lab, bound, c2)
    print("  Psi_inf = %.6f (Psi_p = %.6f, Psi_q = %.6f), n-independent by construction."
          % (PSI_INF, PSI_P_INF, PSI_Q_INF))
    print("  Smoothness is not an extra hypothesis: S is C^2 on the CLOSED interval [0,1],")
    print("  so M1 = max|S'| and M2 = max|S''| are finite by compactness.  The numerical K")
    print("  below instantiates them; the theorem needs only their finiteness.")
    print("  => all inequalities asserted at every setting, including the linear step")
    print("     S(t)=t that falsified the round-2 chain (PC-7a fires on the OLD bound and")
    print("     PC-7b passes on the collar-end-corrected one).  C_2 is UNIFORMLY BOUNDED")
    print("     in n for the WHOLE stated class: compact support, fixed physical width, a")
    print("     C^2 step, strictly interior collar.  This is a bound, NOT a convergence proof.")
    print("  Contrast (tanh global ramp): g[0], g[L-1] are n-independent and NONZERO (the ramp")
    print("     never reaches 0 or 1 exactly), so the first Abel term survives as O(n/q) and")
    print("     U-N1 shows the resulting phi = 1/q envelope makes Psi diverge.  The dichotomy")
    print("     is the vanishing of the lattice-end boundary data, not the smoothness class.")
    print("     CAVEAT: this is NOT a no-go for tanh.  tanh C_2 is empirically bounded (~1e-4,")
    print("     Q2 of investigate_321r2.py); only the ENVELOPE route through U-P1 fails there.")

    # ---------------- U-N4: the measured envelope ----------------------------
    print("\n(U-N4) measured envelope |G(q)|/n and its decay exponent, b=0.1:")
    for lab, mk in FAMILIES:
        for n in (256, 512, 1024):
            m = m_of(n, 0.1)
            chi = mk(n)
            ag = Gabs(n, m, chi, min(2 * n, 400))
            qs = np.arange(16, min(300, len(ag)))
            ys = np.log(np.maximum(ag[qs] / n, 1e-300))
            sl = float(np.polyfit(np.log(qs), ys, 1)[0])
            show = [q for q in (1, 2, 4, 8, 16, 32, 64, 128, 256) if q < len(ag)]
            print("  %-30s n=%-5d max|G|/n=%.3e  slope(q=16..300)=%+.2f" % (lab, n, ag.max() / n, sl))
            print("        |G(q)|/n: %s" % " ".join("q=%d:%.1e" % (q, ag[q] / n) for q in show))
    print("\n  U-N4 reading: the tanh and compact envelopes decay at q^-4 to q^-7, past the q^-2")
    print("  that U-P1 needs; the sharp envelope does not decay.  Rigorous control of the")
    print("  r-dependent constants of the difference-operator bound is NOT done -- that is U's")
    print("  remaining obstruction (proposal-r2.md, 'Remaining open step').")

    print("\nDone (U attempt: U-L1/U-L2/U-L3/U-P1 asserted; U-N1 divergence shown; U-N4 numerical).")
    return 0


if __name__ == "__main__":
    sys.exit(main())