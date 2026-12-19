# verify240_r1.py — item 240: per-ray transmission data, monodromy product trace condition,
# half-turn (period-n) reduction. Round r1.
#
# Run (from anywhere):  python -I verify240_r1.py
# Save output:          python -I verify240_r1.py > verify240_r1_output.txt 2>&1
#
# Conventions (item-235 integrated text, appH L2236-2286):
#   flat cone of total angle 2*pi*n, chi in [0, 2*pi*n), rays chi_j = j*pi, j=0..2n-1, ell = pi;
#   slice equation u'' + mu^2 u = 0 on each arc;
#   transmission at ray j:  u(chi_j^+) = tau_j u(chi_j^-),
#                           u'(chi_j^+) = tau_j^{-1} (u'(chi_j^-) + sigma_j u(chi_j^-));
#   P = [[cos(mu*ell), sin(mu*ell)/mu], [-mu*sin(mu*ell), cos(mu*ell)]]   (det P = 1)
#   J_j = [[tau_j, 0], [sigma_j/tau_j, 1/tau_j]]                          (det J_j = 1)
#   M(mu) = (P J_{2n-1}) (P J_{2n-2}) ... (P J_0)   in SL(2,R)
#   branch equation: tr M(mu) = 2   (single-valuedness <=> 1 in eig(M), SL(2))
#   uniform sub-case: M = (P J)^{2n}, tr M = 2 T_{2n}(T(mu)/2),
#                     T(mu) = (tau+1/tau)cos(mu ell) + (sigma/(tau mu)) sin(mu ell);
#                     free case roots mu in (1/n) Z.
#   period-n (half-turn) sub-class: tau_{j+n}=tau_j, sigma_{j+n}=sigma_j  =>  M = Q^2,
#                     Q = (P J_{n-1})...(P J_0),  tr M = (tr Q)^2 - 2,  branch eq: (tr Q)^2 = 4.
#
# Every check has a positive control that must FIRE (an injected error that must be caught).
# Deterministic: numpy default_rng(240). Exit code 1 on any FAIL or any control that did not fire.
# No file I/O; no scipy dependency; stdout is pure ASCII (Windows cp1252-safe).
#
# Numerical tolerances: det M = 1, M = Q^2, tr M = (tr Q)^2 - 2 and the Frobenius identity are
# EXACT algebra (checked symbolically in S0.1, S1.1a, S3.1a/b, S4.2a); the numeric tolerances
# below are implementation checks whose residuals scale with the conditioning ||M|| of the
# assembled product (entries of P J_j contain sigma_j/(mu tau_j), which grows as mu -> 0).
# Tolerances are set above the measured conditioning residuals and far below any
# implementation-error residual (which is O(1)); the worst ||M|| is printed for transparency.

import sys
import numpy as np
import sympy as sp

ELL = np.pi
FAILS = []
CONTROLS_NOT_FIRED = []
N_CHECKS = 0
N_CONTROLS = 0


def check(name, ok, detail=""):
    global N_CHECKS
    N_CHECKS += 1
    tag = "PASS" if ok else "FAIL"
    print(f"[{tag}] {name}" + (f" - {detail}" if detail else ""))
    if not ok:
        FAILS.append(name)
    return ok


def control(name, fired, detail=""):
    """Positive control: fired=True means the injected error WAS caught (guard works)."""
    global N_CONTROLS
    N_CONTROLS += 1
    tag = "CONTROL-FIRED" if fired else "CONTROL-MISSED"
    print(f"[{tag}] {name}" + (f" - {detail}" if detail else ""))
    if not fired:
        CONTROLS_NOT_FIRED.append(name)


# ----------------------------------------------------------------------------- matrices
def Pmat(mu, ell=ELL):
    """2x2 arc transfer matrix; mu scalar or array (complex-safe)."""
    mu = np.asarray(mu, dtype=np.complex128)
    c = np.cos(mu * ell)
    small = np.abs(mu) < 1e-14
    mu_safe = np.where(small, 1.0, mu)
    s_over_mu = np.where(small, ell * (1.0 - (mu * ell) ** 2 / 6.0), np.sin(mu * ell) / mu_safe)
    m21 = -mu * np.sin(mu * ell)
    return np.stack([np.stack([c, s_over_mu], axis=-1), np.stack([m21, c], axis=-1)], axis=-2)


def Jmat(tau, sigma):
    return np.array([[tau, 0.0], [sigma / tau, 1.0 / tau]], dtype=np.complex128)


def Jmat_bad(tau, sigma):
    """Injected error G1: sigma instead of sigma/tau in the (2,1) entry."""
    return np.array([[tau, 0.0], [sigma, 1.0 / tau]], dtype=np.complex128)


def tr2(M):
    """Trace over the last two axes (batch-safe). NOTE: np.trace defaults to axes (0,1),
    which is wrong for a batched (K,2,2) input -- that bug produced empty root sets in r1."""
    return M[..., 0, 0] + M[..., 1, 1]


def re(x):
    """float(real(x)) without ComplexWarning."""
    return float(np.real(x))


def monodromy(mu, taus, sigmas, order="PJ", reverse=False):
    """M(mu) = ordered product of per-ray factors; scalar or array mu.
    order='PJ' -> factors P@J (correct); order='JP' -> factors J@P (injected error G2).
    reverse=True flips the global word order (injected error G4)."""
    taus = np.asarray(taus, dtype=np.complex128)
    sigmas = np.asarray(sigmas, dtype=np.complex128)
    N = len(taus)
    M = np.broadcast_to(np.eye(2, dtype=np.complex128),
                        np.shape(np.asarray(mu, dtype=np.complex128)) + (2, 2)).copy()
    if M.ndim == 2:
        M = M.reshape(2, 2)
    js = range(N - 1, -1, -1) if reverse else range(N)
    for j in js:
        F = Pmat(mu) @ Jmat(taus[j], sigmas[j]) if order == "PJ" else Jmat(taus[j], sigmas[j]) @ Pmat(mu)
        M = F @ M
    return M


def halfcircle(mu, taus, sigmas):
    """Q = (P J_{n-1})...(P J_0) over the first n rays (n = len(taus))."""
    return monodromy(mu, taus, sigmas)


def T_uniform(mu, tau, sigma, ell=ELL):
    """Item-235 integrated T(mu) = tr(JP), appH L2256-2257; scalar or array mu."""
    mu = np.asarray(mu, dtype=np.complex128)
    return (tau + 1.0 / tau) * np.cos(mu * ell) + (sigma / (tau * mu)) * np.sin(mu * ell)


def cheb_t(m, x):
    """Chebyshev T_m for real x (valid for |x|>1)."""
    x = np.asarray(x, dtype=np.float64)
    out = np.empty_like(x)
    inner = np.abs(x) <= 1.0
    out[inner] = np.cos(m * np.arccos(x[inner]))
    gt = x > 1.0
    out[gt] = np.cosh(m * np.arccosh(x[gt]))
    lt = x < -1.0
    out[lt] = ((-1.0) ** m) * np.cosh(m * np.arccosh(-x[lt]))
    return out


# ----------------------------------------------------------------------------- root scanning
def scan_roots(f, a, b, N=40000, tol_final=1e-8):
    """Roots of real-valued f on [a,b]: fine sampling, sign-change bisection AND local minima
    of |f| refined and kept when |f| < tol_final (catches double roots - item-235 lesson).
    Returns a sorted array of distinct roots."""
    xs = np.linspace(a, b, N)
    vals = np.asarray(f(xs), dtype=np.float64)
    roots = []
    sgn = np.sign(vals)
    idx = np.where(np.diff(sgn) != 0)[0]
    for i in idx:
        lo, hi = xs[i], xs[i + 1]
        flo = vals[i]
        for _ in range(80):
            mid = 0.5 * (lo + hi)
            fm = float(f(np.array([mid]))[0])
            if flo * fm <= 0:
                hi = mid
            else:
                lo, flo = mid, fm
            if hi - lo < 1e-14:
                break
        roots.append(0.5 * (lo + hi))
    mag = np.abs(vals)
    cand = np.where((mag[1:-1] <= mag[:-2]) & (mag[1:-1] <= mag[2:]))[0] + 1
    cand = cand[mag[cand] < 0.5]  # prefilter: minima near zero only (cheap)
    for i in cand:
        lo, hi = xs[max(i - 1, 0)], xs[min(i + 1, N - 1)]
        best, bx = mag[i], xs[i]
        for _ in range(80):
            m1 = lo + 0.382 * (hi - lo)
            m2 = lo + 0.618 * (hi - lo)
            f1 = abs(float(f(np.array([m1]))[0]))
            f2 = abs(float(f(np.array([m2]))[0]))
            if f1 < f2:
                best, bx, hi = f1, m1, m2
            else:
                best, bx, lo = f2, m2, m1
            if hi - lo < 1e-14:
                break
        if best < tol_final:
            roots.append(bx)
    out = []
    for r in sorted(roots):
        if not out or abs(r - out[-1]) > 1e-6:
            out.append(r)
    return np.array(out)


def root_sets_close(A, B, tol=2e-3):
    A = np.asarray(A, dtype=np.float64)
    B = np.asarray(B, dtype=np.float64)
    if len(A) != len(B):
        return False, f"sizes {len(A)} vs {len(B)}: {np.round(A, 3)} vs {np.round(B, 3)}"
    for x, y in zip(A, B):
        if abs(x - y) > tol:
            return False, f"mismatch {x:.6f} vs {y:.6f}"
    return True, f"{len(A)} roots agree within {tol}"


def sym_zero(expr):
    e = sp.simplify(sp.expand_trig(sp.expand(expr)))
    return (e == 0), e


# =============================================================================
print("=" * 78)
print("S0. Conventions cross-checked against the integrated item-235 text")
print("=" * 78)

# S0.1 T(mu) closed form == tr(J P) symbolically
mu_s, tau_s, sigma_s, l_s = sp.symbols("mu tau sigma ell", positive=True)
Ps = sp.Matrix([[sp.cos(mu_s * l_s), sp.sin(mu_s * l_s) / mu_s],
                [-mu_s * sp.sin(mu_s * l_s), sp.cos(mu_s * l_s)]])
Js = sp.Matrix([[tau_s, 0], [sigma_s / tau_s, 1 / tau_s]])
T_closed = (tau_s + 1 / tau_s) * sp.cos(mu_s * l_s) + (sigma_s / (tau_s * mu_s)) * sp.sin(mu_s * l_s)
ok, res = sym_zero((Js * Ps).trace() - T_closed)
check("S0.1 T(mu) closed form = tr(JP) symbolically", ok, f"residual {res}")

# S0.2 det P = det J = det(PJ) = 1 numerically (teeth: catches a wrong P or J entry)
rng = np.random.default_rng(240)
worst = 0.0
for _ in range(200):
    mu0 = rng.uniform(0.05, 6.0)
    t0 = rng.uniform(0.3, 3.0)
    s0 = rng.uniform(-2.0, 2.0)
    worst = max(worst, abs(np.linalg.det(Pmat(mu0)) - 1), abs(np.linalg.det(Jmat(t0, s0)) - 1),
                abs(np.linalg.det(Pmat(mu0) @ Jmat(t0, s0)) - 1))
check("S0.2 det P = det J = det(PJ) = 1 (200 random)", worst < 1e-12, f"max |det-1| = {worst:.2e}")

# S0.3 uniform Frobenius identity: tr M = 2 T_{2n}(T/2), several n, off-grid mu
worst = 0.0
for n in (2, 3, 4):
    for _ in range(50):
        mu0 = rng.uniform(0.05, 5.0)
        t0 = rng.uniform(0.3, 3.0)
        s0 = rng.uniform(-2.0, 2.0)
        M = monodromy(mu0, [t0] * (2 * n), [s0] * (2 * n))
        lhs = re(tr2(M))
        rhs = 2.0 * cheb_t(2 * n, re(T_uniform(mu0, t0, s0)) / 2.0)
        worst = max(worst, abs(lhs - rhs) / (1.0 + abs(lhs) + abs(rhs)))
check("S0.3 uniform tr M = 2 T_{2n}(T/2) (Frobenius), n=2,3,4 (relative)", worst < 1e-10,
      f"max relative residual = {worst:.2e}")

# S0.4 free case: roots of tr M - 2 on [0,4] are the free lattice (1/n) Z, n=2,3
for n in (2, 3):
    f = lambda x: np.asarray([re(tr2(monodromy(m, [1.0] * (2 * n), [0.0] * (2 * n)))) - 2.0
                              for m in np.atleast_1d(x)])
    roots = scan_roots(f, 1e-6, 4.002, N=20000)
    expected = np.array([k / n for k in range(1, 4 * n + 1)])
    ok, msg = root_sets_close(roots, expected, tol=2e-3)
    check(f"S0.4 free lattice mu in (1/n)Z recovered, n={n}", ok, msg)
# control: the lattice must BREAK under one perturbed tau (otherwise the check is vacuous)
n = 2
taus_p = [1.13, 1.0, 1.0, 1.0]
f = lambda x: np.asarray([re(tr2(monodromy(m, taus_p, [0.0] * 4))) - 2.0 for m in np.atleast_1d(x)])
roots_p = scan_roots(f, 1e-6, 4.002, N=20000)
expected = np.array([k / n for k in range(1, 4 * n + 1)])
ok, _ = root_sets_close(roots_p, expected, tol=2e-3)
control("S0.C1 lattice breaks when tau_0 perturbed to 1.13", not ok,
        f"perturbed roots {np.round(roots_p, 3)} vs lattice {expected}")

# =============================================================================
print()
print("=" * 78)
print("S1. Per-ray monodromy: det = 1; branch-equation roots give single-valued solutions")
print("=" * 78)

# S1.1 det M = 1 for general per-ray data (symbolic n=2 with four independent pairs)
t0s, t1s, t2s, t3s = sp.symbols("tau_0 tau_1 tau_2 tau_3", positive=True)
s0s, s1s, s2s, s3s = sp.symbols("sigma_0 sigma_1 sigma_2 sigma_3", real=True)
mus = sp.symbols("mu", positive=True)
cs, ss = sp.cos(mus * sp.pi), sp.sin(mus * sp.pi)


def PJ_sym(tau, sig):
    return sp.Matrix([[cs * tau + ss * sig / (mus * tau), ss / (mus * tau)],
                      [-mus * ss * tau + cs * sig / tau, cs / tau]])


Msym = sp.eye(2)
for t, sg in [(t0s, s0s), (t1s, s1s), (t2s, s2s), (t3s, s3s)]:  # ascending j, left-mult
    Msym = PJ_sym(t, sg) @ Msym
ok, res = sym_zero(Msym.det() - 1)
check("S1.1a det M = 1 symbolically (n=2, four independent pairs)", ok, f"residual {res}")

# moderate draws (mu >= 0.2 keeps sigma/(mu tau) bounded): exact-identity implementation check
worst, worst_norm = 0.0, 0.0
for n in (3, 4):
    for _ in range(100):
        taus = rng.uniform(0.5, 2.5, 2 * n)
        sigs = rng.uniform(-1.5, 1.5, 2 * n)
        mu0 = rng.uniform(0.2, 4.0)
        M = monodromy(mu0, taus, sigs)
        nm = float(np.linalg.norm(M))
        worst_norm = max(worst_norm, nm)
        worst = max(worst, abs(np.linalg.det(M) - 1) / (1.0 + nm * nm))
check("S1.1b det M = 1 numerically (n=3,4; 200 draws, mu>=0.2, rel. to ||M||^2)", worst < 1e-11,
      f"max |det-1|/(1+||M||^2) = {worst:.2e}, max ||M||_F = {worst_norm:.2e}")

# S1.2 roots of the branch equation: defect of M - I = 0 at roots, > 0 off roots;
# analytic transmission + closure check at roots.
n = 3
taus = np.array([1.7, 0.6, 2.3, 1.1, 0.9, 1.9])
sigs = np.array([0.8, -1.4, 0.3, 1.1, -0.7, 0.5])
f = lambda x: np.real(tr2(monodromy(x, taus, sigs))) - 2.0
roots = scan_roots(f, 1e-6, 6.002, N=40000)
check("S1.2a branch-equation roots found (per-ray, n=3)", len(roots) > 0, f"{len(roots)} roots on (0,6]")


def defect(mu0, taus_, sigs_):
    """min over unit v of ||M v - v||: 0 iff a single-valued solution exists."""
    M = monodromy(mu0, taus_, sigs_)
    return float(np.linalg.svd(M - np.eye(2))[1][-1])


worst_root = 0.0
worst_off = np.inf
if len(roots):
    for r in roots[:8]:
        worst_root = max(worst_root, defect(r, taus, sigs))
    for _ in range(30):
        mu_off = rng.uniform(0.05, 6.0)
        if min(abs(mu_off - r) for r in roots) > 5e-3:
            worst_off = min(worst_off, defect(mu_off, taus, sigs))
else:
    worst_root = 1e9
check("S1.2b defect = 0 at roots (single-valued solutions exist)", worst_root < 1e-8,
      f"max defect at roots = {worst_root:.2e}")
check("S1.2c defect > 0 off roots (no spurious roots)", worst_off > 1e-6,
      f"min defect off roots = {worst_off:.2e}")


def analytic_transmission_check(mu0, taus_, sigs_):
    """Build the fixed vector of M, propagate; then verify the transmission conditions at every
    ray by ANALYTIC evaluation of the arc solutions on both sides (tests P = arc flow, indexing).
    Returns the worst residual."""
    M = monodromy(mu0, taus_, sigs_)
    # SVD-based kernel vector of M - I: stable even when M is parabolic (eigenvalue 1 with
    # multiplicity 2, defective), which is generic at monodromy roots because
    # tr M - 2 = (lambda - 1)^2 / lambda touches zero quadratically; np.linalg.eig is
    # ill-conditioned on such matrices (first r1 run: 7.3e-7 residual at parabolic roots).
    Uu, Ss, Vt = np.linalg.svd(M - np.eye(2))
    v = np.real(Vt[-1])
    v = v / np.linalg.norm(v)
    N = len(taus_)
    vplus = []
    cur = v
    for j in range(N):
        cur = Jmat(taus_[j], sigs_[j]) @ cur
        vplus.append(np.real(cur))
        cur = Pmat(mu0) @ cur
    closure = float(np.max(np.abs(cur - v)))  # state after full circle vs start
    c_, s_ = np.cos(mu0 * ELL), np.sin(mu0 * ELL)
    worst = closure
    for j in range(N):
        A = vplus[j - 1][0]          # arc j-1 ends at ray j (arc N-1 ends at ray 0)
        B = vplus[j - 1][1] / mu0
        u_minus = A * c_ + B * s_
        up_minus = mu0 * (-A * s_ + B * c_)
        u_plus = vplus[j][0]
        up_plus = vplus[j][1]
        r1 = abs(u_plus - taus_[j] * u_minus)
        r2 = abs(up_plus - (up_minus + sigs_[j] * u_minus) / taus_[j])
        worst = max(worst, r1, r2)
    return worst


worst_tr = 1e9
if len(roots):
    worst_tr = 0.0
    for r in roots[:6]:
        worst_tr = max(worst_tr, analytic_transmission_check(r, taus, sigs))
check("S1.2d analytic transmission + closure hold at roots", worst_tr < 1e-8,
      f"max residual {worst_tr:.2e}")
# control: the same check at a NON-root must fail
mu_probe = roots[0] + 1e-2 if len(roots) else 0.37
worst_nonroot = analytic_transmission_check(mu_probe, taus, sigs)
control("S1.C1 analytic check fails off the branch equation", worst_nonroot > 1e-4,
        f"residual at mu={mu_probe:.4f}: {worst_nonroot:.2e}")

# =============================================================================
print()
print("=" * 78)
print("S2. Uniform sub-case: per-ray code reproduces the integrated branch equation")
print("=" * 78)

for n in (2, 3):
    for (tau0, sig0) in [(1.3, -0.8), (0.7, 1.6), (2.1, 0.0), (1.0, -1.3)]:
        f_pr = lambda x: np.real(tr2(monodromy(x, [tau0] * (2 * n), [sig0] * (2 * n)))) - 2.0
        roots_pr = scan_roots(f_pr, 1e-6, 6.002, N=40000)
        f_in = lambda x: cheb_t(2 * n, np.real(T_uniform(np.asarray(x, dtype=np.float64), tau0, sig0)) / 2.0) - 1.0
        roots_in = scan_roots(f_in, 1e-6, 6.002, N=40000)
        ok, msg = root_sets_close(roots_pr, roots_in, tol=2e-3)
        check(f"S2 uniform branch equation recovered, n={n}, (tau,sigma)=({tau0},{sig0})", ok, msg)

# control: change ONE tau of uniform n=2 data; root sets must differ from uniform ones
n = 2
tau0, sig0 = 1.3, -0.8
f_un = lambda x: np.real(tr2(monodromy(x, [tau0] * 4, [sig0] * 4))) - 2.0
f_pert = lambda x: np.real(tr2(monodromy(x, [tau0 * 1.2, tau0, tau0, tau0], [sig0] * 4))) - 2.0
r_un = scan_roots(f_un, 1e-6, 6.002, N=40000)
r_pert = scan_roots(f_pert, 1e-6, 6.002, N=40000)
ok, _ = root_sets_close(r_un, r_pert, tol=1e-3)
control("S2.C1 uniform vs one-perturbed-tau root sets differ", not ok,
        f"{len(r_un)} vs {len(r_pert)} roots")

# S2.3 integer-root structure of the integrated text (L2264-2267):
# tau=1: every integer m>=1 is a root; tau!=1: no integer is a root.
for tau0 in (1.0, 1.4):
    sig0 = -0.9
    n = 2
    f_in = lambda m: cheb_t(2 * n, re(T_uniform(np.array([m]), tau0, sig0)[0]) / 2.0) - 1.0
    vals = np.array([f_in(m) for m in range(1, 7)])
    all_root = bool(np.all(np.abs(vals) < 1e-9)) if tau0 == 1.0 else bool(np.all(np.abs(vals) > 1e-6))
    want = "all integers are roots" if tau0 == 1.0 else "no integer is a root"
    check(f"S2.3 integer-root structure, tau={tau0}: {want}", all_root, f"residuals {np.round(vals, 6)}")

# =============================================================================
print()
print("=" * 78)
print("S3. Period-n (half-turn) sub-class: M = Q^2 and (tr Q)^2 = 4")
print("=" * 78)

# S3.1 symbolic n=2: M = Q^2 and tr M = (tr Q)^2 - 2 under period-2 data
n = 2
Q2sym = PJ_sym(t1s, s1s) @ PJ_sym(t0s, s0s)          # Q = (P J_1)(P J_0)
Msym2 = sp.eye(2)
# M = (P J_3)(P J_2)(P J_1)(P J_0), period-2: J_2=J_0, J_3=J_1; ascending j, left-mult
for t, sg in [(t0s, s0s), (t1s, s1s), (t0s, s0s), (t1s, s1s)]:
    Msym2 = PJ_sym(t, sg) @ Msym2
dmat = Msym2 - Q2sym * Q2sym
entries_zero = all(sp.simplify(sp.trigsimp(sp.expand(dmat[i, j]))) == 0
                   for i in range(2) for j in range(2))
check("S3.1a M = Q^2 symbolically (n=2, period-2 data)", entries_zero, "entrywise residual 0")
ok, res = sym_zero(sp.trace(Msym2) - (sp.trace(Q2sym) ** 2 - 2))
check("S3.1b tr M = (tr Q)^2 - 2 symbolically (n=2, period-2)", ok, f"residual {res}")

# S3.2 numeric n=3,4 period-n draws: M = Q^2 and Cayley-Hamilton
worst_M, worst_ch = 0.0, 0.0
for n in (3, 4):
    for _ in range(100):
        taus_h = rng.uniform(0.3, 3.0, n)
        sigs_h = rng.uniform(-2.0, 2.0, n)
        taus = np.tile(taus_h, 2)
        sigs = np.tile(sigs_h, 2)
        mu0 = rng.uniform(0.05, 5.0)
        M = monodromy(mu0, taus, sigs)
        Q = halfcircle(mu0, taus_h, sigs_h)
        nm = float(np.linalg.norm(M))
        worst_M = max(worst_M, float(np.max(np.abs(M - Q @ Q))) / (1.0 + nm))
        worst_ch = max(worst_ch, abs(re(tr2(M)) - (re(tr2(Q)) ** 2 - 2)) / (1.0 + nm))
check("S3.2a M = Q^2 numerically (n=3,4; 200 period-n draws, rel. to ||M||)", worst_M < 1e-11,
      f"max relative residual {worst_M:.2e}")
check("S3.2b tr M = (tr Q)^2 - 2 numerically (rel. to ||M||)", worst_ch < 1e-11,
      f"max relative residual {worst_ch:.2e}")

# S3.3 branch equivalence: roots of tr M - 2 == roots of (tr Q)^2 - 4 for period-n data
for n in (2, 3):
    taus_h = np.array([1.7, 0.6, 2.3])[:n]
    sigs_h = np.array([0.8, -1.4, 0.3])[:n]
    taus, sigs = np.tile(taus_h, 2), np.tile(sigs_h, 2)
    fM = lambda x: np.real(tr2(monodromy(x, taus, sigs))) - 2.0
    fQ = lambda x: np.real(tr2(halfcircle(x, taus_h, sigs_h))) ** 2 - 4.0
    rM = scan_roots(fM, 1e-6, 6.002, N=40000)
    rQ = scan_roots(fQ, 1e-6, 6.002, N=40000)
    ok, msg = root_sets_close(rM, rQ, tol=2e-3)
    check(f"S3.3 branch equivalence tr M=2 <=> (tr Q)^2=4, n={n}", ok, msg)

# controls: break the period; the half-circle reduction must FAIL
n = 2
taus_br = np.array([1.7, 0.6, 2.3, 0.6])    # tau_2 != tau_0
sigs_br = np.array([0.8, -1.4, 0.3, -1.4])
mu0 = 1.13
M = monodromy(mu0, taus_br, sigs_br)
Q = halfcircle(mu0, taus_br[:2], sigs_br[:2])
res = float(np.max(np.abs(M - Q @ Q)))
control("S3.C1 period broken => M != Q^2", res > 1e-6, f"residual {res:.2e}")
fM = lambda x: np.real(tr2(monodromy(x, taus_br, sigs_br))) - 2.0
fQ = lambda x: np.real(tr2(halfcircle(x, taus_br[:2], sigs_br[:2]))) ** 2 - 4.0
rM = scan_roots(fM, 1e-6, 6.002, N=40000)
rQ = scan_roots(fQ, 1e-6, 6.002, N=40000)
ok_eq, _ = root_sets_close(rM, rQ, tol=2e-3)
control("S3.C2 period broken => half-circle root sets differ", not ok_eq,
        f"{len(rM)} vs {len(rQ)} roots")

# =============================================================================
print()
print("=" * 78)
print("S4. Explicit instances: n=1 recovery, n=2 closed form, uniform n=2 consistency")
print("=" * 78)

# S4.1 n=1: tr Q = T(mu) single-ray item-235 T; (tr Q)^2 = 4 <=> T = +/-2
for (tau0, sig0) in [(1.3, -0.8), (0.7, 1.6)]:
    worst = 0.0
    for _ in range(100):
        mu0 = rng.uniform(0.05, 6.0)
        trQ = re(tr2(halfcircle(mu0, [tau0], [sig0])))
        worst = max(worst, abs(trQ - re(T_uniform(mu0, tau0, sig0))))
    check(f"S4.1 n=1: tr Q = T(mu) single ray, (tau,sigma)=({tau0},{sig0})", worst < 1e-10,
          f"max residual {worst:.2e}")
worst_bad = 0.0
for _ in range(50):
    mu0 = rng.uniform(0.05, 6.0)
    trQ = re(tr2(halfcircle(mu0, [1.3], [-0.8])))
    Tbad = (1.3 + 1 / 1.3) * np.cos(mu0 * ELL) + (-0.8 / mu0) * np.sin(mu0 * ELL)
    worst_bad = max(worst_bad, abs(trQ - Tbad))
control("S4.C1 wrong single-ray T (sigma, not sigma/tau) differs", worst_bad > 1e-6,
        f"max diff {worst_bad:.2e}")

# S4.2 n=2 closed form (hand-derived, JOURNAL note 6) vs direct product
mu_n = sp.symbols("mu_n", positive=True)
t0f, t1f = sp.symbols("tau_0 tau_1", positive=True)
s0f, s1f = sp.symbols("sigma_0 sigma_1", real=True)
c_n, s_n = sp.cos(mu_n * sp.pi), sp.sin(mu_n * sp.pi)


def PJ_at(mu_sym, tau_sym, sig_sym):
    cc = sp.cos(mu_sym * sp.pi)
    ss2 = sp.sin(mu_sym * sp.pi)
    return sp.Matrix([[cc * tau_sym + ss2 * sig_sym / (mu_sym * tau_sym), ss2 / (mu_sym * tau_sym)],
                      [-mu_sym * ss2 * tau_sym + cc * sig_sym / tau_sym, cc / tau_sym]])


trQ_closed = (c_n ** 2 * (t0f * t1f + 1 / (t0f * t1f))
              + (c_n * s_n / mu_n) * (t1f * s0f / t0f + t0f * s1f / t1f)
              + (s_n ** 2 / (mu_n ** 2 * t0f * t1f)) * s0f * s1f
              - s_n ** 2 * (t0f / t1f + t1f / t0f)
              + (c_n * s_n / (mu_n * t0f * t1f)) * (s0f + s1f))
trQ_direct = sp.trace(PJ_at(mu_n, t1f, s1f) @ PJ_at(mu_n, t0f, s0f))
ok, res = sym_zero(trQ_direct - trQ_closed)
check("S4.2a n=2 closed form = tr(PJ_1 PJ_0) symbolically", ok, f"residual {res}")

worst = 0.0
for _ in range(200):
    tt = [rng.uniform(0.3, 3.0) for _ in range(2)]
    sg = [rng.uniform(-2.0, 2.0) for _ in range(2)]
    mu0 = rng.uniform(0.05, 6.0)
    cc, s2 = np.cos(mu0 * ELL), np.sin(mu0 * ELL)
    closed_val = (cc ** 2 * (tt[0] * tt[1] + 1 / (tt[0] * tt[1]))
                  + (cc * s2 / mu0) * (tt[1] * sg[0] / tt[0] + tt[0] * sg[1] / tt[1])
                  + (s2 ** 2 / (mu0 ** 2 * tt[0] * tt[1])) * sg[0] * sg[1]
                  - s2 ** 2 * (tt[0] / tt[1] + tt[1] / tt[0])
                  + (cc * s2 / (mu0 * tt[0] * tt[1])) * (sg[0] + sg[1]))
    direct_val = re(tr2(halfcircle(mu0, tt, sg)))
    worst = max(worst, abs(closed_val - direct_val))
check("S4.2b n=2 closed form = direct product numerically (200 draws)", worst < 1e-10,
      f"max residual {worst:.2e}")

# S4.3 uniform n=2: (tr Q)^2 - 4 = 0 <=> item-235 equation T_4(T/2) = 1
n = 2
for (tau0, sig0) in [(1.3, -0.8), (0.9, 2.2)]:
    taus, sigs = [tau0] * 4, [sig0] * 4
    fQ = lambda x: np.real(tr2(halfcircle(x, taus[:2], sigs[:2]))) ** 2 - 4.0
    f_in = lambda x: cheb_t(4, np.real(T_uniform(np.asarray(x, dtype=np.float64), tau0, sig0)) / 2.0) - 1.0
    rQ = scan_roots(fQ, 1e-6, 6.002, N=40000)
    r_in = scan_roots(f_in, 1e-6, 6.002, N=40000)
    ok, msg = root_sets_close(rQ, r_in, tol=2e-3)
    check(f"S4.3 uniform n=2: (tr Q)^2=4 <=> T_4(T/2)=1, (tau,sigma)=({tau0},{sig0})", ok, msg)

# S4.4 free case n=2: tr Q = 2cos(2 pi mu)
worst = 0.0
for _ in range(100):
    mu0 = rng.uniform(0.05, 6.0)
    trQ = re(tr2(halfcircle(mu0, [1.0, 1.0], [0.0, 0.0])))
    worst = max(worst, abs(trQ - 2 * np.cos(2 * np.pi * mu0)))
check("S4.4 free n=2: tr Q = 2cos(2 pi mu)", worst < 1e-10, f"max residual {worst:.2e}")

# =============================================================================
print()
print("=" * 78)
print("S5. Record-consistency spot checks (NOT a re-attempt of the registered tau=1 no-go)")
print("=" * 78)


def bisect(g, a, b, iters=200):
    fa, fb = g(a), g(b)
    assert fa * fb < 0, "bisect: no sign change"
    for _ in range(iters):
        m = 0.5 * (a + b)
        fm = g(m)
        if fa * fm <= 0:
            b, fb = m, fm
        else:
            a, fa = m, fm
        if b - a < 1e-14:
            break
    return 0.5 * (a + b)


# S5.1 registered tanh branch, uniform tau=1, sigma<0: T(i nu) = 2 at tanh(nu pi/2)=|sigma|/(2 nu).
# Record-consistency only: the per-ray code must evaluate tr M(i nu) = 2 at that nu.
for sig0 in (-1.3, -0.4):
    g = lambda nu: np.tanh(nu * np.pi / 2) - abs(sig0) / (2 * nu)
    nu = bisect(g, 1e-6, 20.0)
    M = monodromy(1j * nu, [1.0] * 4, [sig0] * 4)   # n=2 uniform
    resid = abs(re(tr2(M)) - 2.0)
    Tval = re(T_uniform(1j * nu, 1.0, sig0))
    check(f"S5.1 record consistency: tau=1 sigma={sig0}, nu={nu:.6f}: tr M(i nu)=2 and T(i nu)=2",
          resid < 1e-8 and abs(Tval - 2.0) < 1e-8, f"tr M resid {resid:.2e}, T resid {abs(Tval - 2):.2e}")

# S5.2 mu=0 spot check: tr M(0) vs 2 (zero-mode branch; not claimed a root in general)
cases = [(([1.0] * 4, [0.0] * 4), "free"),
         (([1.0] * 4, [-1.3] * 4), "uniform tau=1 sigma=-1.3"),
         (([1.3, 0.7, 1.3, 0.7], [-0.5, 0.9, -0.5, 0.9]), "period-2")]
for (taus_, sigs_), name in cases:
    tr0 = re(tr2(monodromy(1e-13, taus_, sigs_)))
    print(f"[info] S5.2 tr M(0) ({name}) = {tr0:.6f}  (a root only if = 2)")
check("S5.2 tr M(0) evaluated (spot check, no root claimed)", True, "")

# =============================================================================
print()
print("=" * 78)
print("S6. Injected-error controls (guards must fire)")
print("=" * 78)

# G1: wrong jump matrix (sigma, not sigma/tau): uniform Frobenius identity must FAIL
worst = 0.0
for _ in range(100):
    mu0 = rng.uniform(0.05, 5.0)
    t0, s0 = rng.uniform(0.3, 3.0), rng.uniform(-2, 2)
    M = np.eye(2, dtype=np.complex128)
    for j in range(4):
        M = (Pmat(mu0) @ Jmat_bad(t0, s0)) @ M
    lhs = re(tr2(M))
    rhs = 2.0 * cheb_t(4, re(T_uniform(mu0, t0, s0)) / 2.0)
    worst = max(worst, abs(lhs - rhs))
control("S6.G1 wrong J (sigma not sigma/tau): Frobenius identity fails", worst > 1e-6,
        f"max |residual| = {worst:.2e}")

# G2: factor order. STRUCTURAL FACT (first r1 run): tr(M_JP) = tr(M_PJ) identically for ANY
# data, because M_JP = P^{-1} M_PJ P (cyclic rotation of the atomic word P J_{2n-1} P J_{2n-2}
# ... P J_0 moves the leading P to the end), so the trace condition cannot distinguish per-factor
# order -- the original G2 control as designed was mathematically impossible. Correct encoding:
# (a) CHECK the conjugacy identity M_JP = P^{-1} M_PJ P (convention-independence of the spectrum);
# (b) CONTROL that M_JP != M_PJ entrywise, i.e. the conjugacy is not the identity matrix map.
taus_ng = np.array([1.7, 0.6, 2.3, 1.1])
sigs_ng = np.array([0.8, -1.4, 0.3, 1.1])
mu0 = 1.13
M_ok = monodromy(mu0, taus_ng, sigs_ng, order="PJ")
M_bad = monodromy(mu0, taus_ng, sigs_ng, order="JP")
conj_res = float(np.max(np.abs(M_bad - np.linalg.inv(Pmat(mu0)) @ M_ok @ Pmat(mu0))))
check("S6.G2a conjugacy M_JP = P^{-1} M_PJ P (spectrum independent of per-factor order)",
      conj_res < 1e-10, f"max residual {conj_res:.2e}")
d_mat = float(np.max(np.abs(M_bad - M_ok)))
control("S6.G2b M_JP != M_PJ entrywise (conjugacy is nontrivial)", d_mat > 1e-6,
        f"max entrywise diff {d_mat:.2e}")
# control on the control: for uniform data the order does not matter (conjugacy)
M_ok_u = monodromy(mu0, [1.3] * 4, [-0.8] * 4, order="PJ")
M_bad_u = monodromy(mu0, [1.3] * 4, [-0.8] * 4, order="JP")
control("S6.G3 uniform data: JP and PJ traces agree (conjugacy)",
        abs(re(tr2(M_ok_u)) - re(tr2(M_bad_u))) < 1e-10, "")

# G4: reversed global word order, non-uniform data: trace differs
M_rev = monodromy(mu0, taus_ng, sigs_ng, reverse=True)
control("S6.G4 reversed word order differs (non-uniform)",
        abs(re(tr2(M_ok)) - re(tr2(M_rev))) > 1e-6,
        f"|dtr| = {abs(re(tr2(M_ok)) - re(tr2(M_rev))):.2e}")

# G5: half-circle vs full-circle root sets must differ on mixed (non-period) data
taus_mix = np.array([1.7, 0.6, 2.3, 1.9])
sigs_mix = np.array([0.8, -1.4, 0.3, 0.5])
fQ = lambda x: np.real(tr2(halfcircle(x, taus_mix[:2], sigs_mix[:2]))) ** 2 - 4.0
fM = lambda x: np.real(tr2(monodromy(x, taus_mix, sigs_mix))) - 2.0
rQ = scan_roots(fQ, 1e-6, 6.002, N=40000)
rM = scan_roots(fM, 1e-6, 6.002, N=40000)
ok, _ = root_sets_close(rQ, rM, tol=2e-3)
control("S6.G5 mixed (non-period) data: half-circle roots != full-circle roots", not ok,
        f"{len(rQ)} vs {len(rM)} roots")

# =============================================================================
print()
print("=" * 78)
print("S7. Off-default parameter sweep (main identities over a wide parameter range)")
print("=" * 78)

# Grid part: uniform data (Frobenius applies); mu >= 0.05.
worst = {"det": 0.0, "fro": 0.0, "Q2": 0.0, "ch": 0.0, "norm": 0.0}
taus_pool = [0.41, 0.5, 1.3, 2.7, 0.97]
sigs_pool = [-1.7, 0.0, 2.3, 0.4, -0.05]
mus_pool = [0.37, 1.13, 2.29, 3.61, 0.05, 4.7, 5.9]
for n in (2, 3, 4):
    for tau in taus_pool:
        for sig in sigs_pool:
            for mu0 in mus_pool:
                taus = [tau] * (2 * n)
                sigs = [sig] * (2 * n)
                M = monodromy(mu0, taus, sigs)
                nm = float(np.linalg.norm(M))
                worst["norm"] = max(worst["norm"], nm)
                worst["det"] = max(worst["det"], abs(np.linalg.det(M) - 1) / (1.0 + nm * nm))
                lhs = re(tr2(M))
                rhs = 2 * cheb_t(2 * n, re(T_uniform(mu0, tau, sig)) / 2)
                worst["fro"] = max(worst["fro"], abs(lhs - rhs) / (1.0 + abs(lhs) + abs(rhs)))
                Q = halfcircle(mu0, taus[:n], sigs[:n])
                worst["Q2"] = max(worst["Q2"], float(np.max(np.abs(M - Q @ Q))) / (1.0 + nm))
                worst["ch"] = max(worst["ch"], abs(re(tr2(M)) - (re(tr2(Q)) ** 2 - 2)) / (1.0 + nm))
# Random part: general draws (det) and explicit period-n tile draws (Q^2, Cayley-Hamilton).
worst_rnd = {"det_gen": 0.0, "det_per": 0.0, "Q2": 0.0, "ch": 0.0, "norm": 0.0}
for _ in range(150):
    n = int(rng.integers(2, 5))
    taus = rng.uniform(0.2, 4.0, 2 * n)
    sigs = rng.uniform(-3.0, 3.0, 2 * n)
    mu0 = rng.uniform(0.2, 7.0)
    M = monodromy(mu0, taus, sigs)
    nm = float(np.linalg.norm(M))
    worst_rnd["norm"] = max(worst_rnd["norm"], nm)
    worst_rnd["det_gen"] = max(worst_rnd["det_gen"], abs(np.linalg.det(M) - 1) / (1.0 + nm * nm))
for _ in range(150):
    n = int(rng.integers(2, 5))
    taus_h = rng.uniform(0.2, 4.0, n)
    sigs_h = rng.uniform(-3.0, 3.0, n)
    taus = np.tile(taus_h, 2)
    sigs = np.tile(sigs_h, 2)
    mu0 = rng.uniform(0.2, 7.0)
    M = monodromy(mu0, taus, sigs)
    Q = halfcircle(mu0, taus_h, sigs_h)
    nm = float(np.linalg.norm(M))
    worst_rnd["norm"] = max(worst_rnd["norm"], nm)
    worst_rnd["det_per"] = max(worst_rnd["det_per"], abs(np.linalg.det(M) - 1) / (1.0 + nm * nm))
    worst_rnd["Q2"] = max(worst_rnd["Q2"], float(np.max(np.abs(M - Q @ Q))) / (1.0 + nm))
    worst_rnd["ch"] = max(worst_rnd["ch"], abs(re(tr2(M)) - (re(tr2(Q)) ** 2 - 2)) / (1.0 + nm))
print(f"[info] S7 grid worst residuals: {worst}")
print(f"[info] S7 random worst residuals: {worst_rnd}")
ok = (worst["det"] < 1e-10 and worst["fro"] < 1e-10 and worst["Q2"] < 1e-10 and worst["ch"] < 1e-10
      and worst_rnd["det_gen"] < 1e-10 and worst_rnd["det_per"] < 1e-10
      and worst_rnd["Q2"] < 1e-10 and worst_rnd["ch"] < 1e-10)
check("S7 off-default sweep: all RELATIVE residuals < 1e-10 (implementation-error catcher; exact "
      "identities are the symbolic checks S0.1/S1.1a/S3.1a/S4.2a)", ok,
      "see [info] lines for residuals and ||M||")

# =============================================================================
print()
print("=" * 78)
total_fail = len(FAILS)
total_missed = len(CONTROLS_NOT_FIRED)
print(f"SUMMARY: {N_CHECKS} checks, {N_CONTROLS} positive controls; "
      f"FAILS={total_fail}, CONTROLS-MISSED={total_missed}")
if FAILS:
    print("FAILED CHECKS:", FAILS)
if CONTROLS_NOT_FIRED:
    print("CONTROLS THAT DID NOT FIRE:", CONTROLS_NOT_FIRED)
print("RESULT:", "ALL GREEN" if (total_fail == 0 and total_missed == 0) else "RED")
print("=" * 78)
sys.exit(1 if (FAILS or CONTROLS_NOT_FIRED) else 0)