#!/usr/bin/env python3
"""Item 135 (Problem B, edge B.jacobian): verification pack.

Checks
  A  finite-dimensional non-Gaussian replica family: change-of-variables families
     (dilation, non-unimodular nonlinear map, n-dependent map) leave every Z_n and S_D
     invariant while <I_n> = <d ln j> != 0; a generic deformation obeys
     dS_D = c_1 - d_n c_n|_{n=1}, independent of whether it is presented as an action
     insertion or as a measure Jacobian.  Mutation teeth included.
  B  Gaussian conical-contact class (the integrated 065 class): explicit Lyapunov
     decomposition of the block deformation into change of variables + constant, and
     recovery of dS_D = Tr(G1 B G1 P) - Tr(G1 B)/2.
  C  converse (1D, explicit): a centred deformation is a change-of-variables direction
     with finite weighted energy; an uncentred one is not (positive control).
  D  regulated Jacobian of a fibre rotation: tr(B_x K_xx) = 0 for every formally
     self-adjoint real operator (any weight rho), nonzero for a non-self-adjoint one.
  E  scalar Weyl factor of the fluctuation measure: the per-sector factor of the Lambda^2
     (and Lambda^4) coefficient is derived from the proper-time integral
     (1/2) int_{smin} ds/s Tr e^{-sO} + sigma Tr e^{-smin O}; the c_A, c_T table and the
     area-tensor gap are then built from those derived coefficients (r2; mutation teeth
     on the Jacobian rule).
  F  finite-N bearing: a central commutator is traceless hence zero; su(2)+u(1)
     bivector has rank 2 at generic points.
Run: python proposals/135-b-jacobian/verify_135.py [gq=0.25] [ng=801] [seed=135]
"""
import sys
import numpy as np
import sympy as sp
from scipy.linalg import expm, solve_continuous_lyapunov

np.set_printoptions(precision=6)
FAIL = []


def check(name, cond, detail=""):
    print(("PASS " if cond else "FAIL ") + name + ("  " + detail if detail else ""))
    if not cond:
        FAIL.append(name)


# ---------------------------------------------------------------- A
ARGS = dict(a.split("=") for a in sys.argv[1:])
L, NG = 7.0, int(ARGS.get("ng", 801))
g1 = np.linspace(-L, L, NG)
X1, X2 = np.meshgrid(g1, g1, indexing="ij")
dA = (g1[1] - g1[0]) ** 2
A1 = np.array([[1.3, 0.4], [0.4, 0.9]])
GQ = float(ARGS.get("gq", 0.25))  # quartic coupling


def S_base(x1, x2, n):
    quad = 0.5 * (A1[0, 0] * x1**2 + 2 * A1[0, 1] * x1 * x2 + A1[1, 1] * x2**2)
    p = x1**2 + 0.3 * x1**4 + 0.2 * x1 * x2  # conical-locus contact datum
    return quad + GQ * (x1**4 + x2**4) + (1.0 / n - n) * p


def dS_base(x1, x2, n):
    d1 = A1[0, 0] * x1 + A1[0, 1] * x2 + 4 * GQ * x1**3 + (1.0 / n - n) * (2 * x1 + 1.2 * x1**3 + 0.2 * x2)
    d2 = A1[1, 1] * x2 + A1[0, 1] * x1 + 4 * GQ * x2**3 + (1.0 / n - n) * (0.2 * x1)
    return d1, d2


def lnZ(logw):
    m = logw.max()
    return m + np.log(np.exp(logw - m).sum() * dA)


def expect(logw, f):
    m = logw.max()
    wt = np.exp(logw - m)
    return (wt * f).sum() / wt.sum()


def family_logw(kind, n, eps):
    """log of the replica weight w_{n,eps} on the grid."""
    if kind == "dilation":
        s = np.exp(eps)
        return 2 * eps - S_base(s * X1, s * X2, n)
    if kind == "nonlin":  # phi(x) = (x1 + eps (tanh x1 + x2^2/2), x2), det = 1 + eps sech^2 x1
        y1 = X1 + eps * (np.tanh(X1) + 0.5 * X2**2)
        return np.log(1 + eps / np.cosh(X1) ** 2) - S_base(y1, X2, n)
    if kind == "nonlin_n":  # same map with n-dependent strength
        e = eps * (1 + 2.0 * (n - 1))
        y1 = X1 + e * (np.tanh(X1) + 0.5 * X2**2)
        return np.log(1 + e / np.cosh(X1) ** 2) - S_base(y1, X2, n)
    if kind == "generic_action":
        return -S_base(X1, X2, n) - eps * Q
    if kind == "generic_jacobian":  # the same deformation written as a measure factor j = e^{-eps q}
        return np.log(np.exp(-eps * Q)) - S_base(X1, X2, n)
    if kind == "generic_plus_redef":
        y1 = X1 + eps * (np.tanh(X1) + 0.5 * X2**2)
        return np.log(1 + eps / np.cosh(X1) ** 2) - S_base(y1, X2, n) - eps * Q
    if kind == "nonlin_nojac":  # mutation: map applied to the action only, Jacobian dropped
        y1 = X1 + eps * (np.tanh(X1) + 0.5 * X2**2)
        return -S_base(y1, X2, n)
    raise ValueError(kind)


Q = X1**2 * X2**2 - 0.5 * X1**2 + 0.3 * X2  # generic (non-redefinition) deformation


def S_D(kind, eps, hn=1e-3):
    lz = lambda n: lnZ(family_logw(kind, n, eps))
    d_n = (lz(1 + hn) - lz(1 - hn)) / (2 * hn)
    return -(d_n - lz(1.0))  # S = (1 - n d_n)(lnZ_n - n lnZ_1)|_{n=1}


def dSD_fd(kind, he=1e-3):
    return (S_D(kind, he) - S_D(kind, -he)) / (2 * he)


def c_n(kind, n, he=1e-4):
    return (lnZ(family_logw(kind, n, he)) - lnZ(family_logw(kind, n, -he))) / (2 * he)


def dSD_from_c(kind, hn=1e-3):
    return c_n(kind, 1.0) - (c_n(kind, 1 + hn) - c_n(kind, 1 - hn)) / (2 * hn)


print("== A: finite-dimensional non-Gaussian replica family")
# normalisation sanity: lnZ invariant under the exact redefinitions
for kind in ("dilation", "nonlin", "nonlin_n"):
    for n in (0.95, 1.0, 1.05):
        d = lnZ(family_logw(kind, n, 0.05)) - lnZ(family_logw(kind, n, 0.0))
        check(f"A.Zinv {kind} n={n}", abs(d) < 1e-7, f"dlnZ={d:.2e}")
    v = dSD_fd(kind)
    check(f"A.dSD=0 {kind}", abs(v) < 1e-5, f"dS_D={v:.2e}")
# insertion vs Jacobian at eps=0 for the non-unimodular map: <I_n> = <d ln j> != 0
for n in (0.97, 1.0, 1.03):
    lw = family_logw("nonlin", n, 0.0)
    d1, _ = dS_base(X1, X2, n)
    I = d1 * (np.tanh(X1) + 0.5 * X2**2)
    J = 1 / np.cosh(X1) ** 2
    eI, eJ = expect(lw, I), expect(lw, J)
    check(f"A.<I>=<dlnj> nonlin n={n}", abs(eI - eJ) < 1e-7 and eJ > 0.1, f"<I>={eI:.6f} <dlnj>={eJ:.6f}")
    # dilation: virial <x.grad S> = M = 2
    d1, d2 = dS_base(X1, X2, n)
    vir = expect(lw, X1 * d1 + X2 * d2)
    check(f"A.virial n={n}", abs(vir - 2) < 1e-7, f"<x.dS>={vir:.8f}")
# generic deformation: formula and presentation independence
ref = dSD_fd("generic_action")
fc = dSD_from_c("generic_action")
check("A.generic formula dS_D=c1-d_n c_n", abs(ref - fc) < 1e-5, f"fd={ref:.6f} formula={fc:.6f}")
check("A.generic nonzero (>100x quadrature error)", abs(ref) > 1e-3, f"dS_D={ref:.6f}")
v2 = dSD_fd("generic_jacobian")
check("A.presentation action=jacobian", abs(v2 - ref) < 1e-8, f"{v2:.8f} vs {ref:.8f}")
v3 = dSD_fd("generic_plus_redef")
check("A.generic+redefinition unchanged", abs(v3 - ref) < 1e-5, f"{v3:.6f} vs {ref:.6f}")
# mutation teeth
m1 = dSD_fd("nonlin_nojac")
check("A.TEETH dropping Jacobian is detected", abs(m1) > 1e-3, f"dS_D(no-jac)={m1:.6f}")
wrong = c_n("generic_action", 1.0) + (c_n("generic_action", 1.001) - c_n("generic_action", 0.999)) / 0.002
check("A.TEETH wrong-sign formula detected", abs(wrong - ref) > 1e-2, f"wrong={wrong:.6f}")

# ---------------------------------------------------------------- B
print("== B: Gaussian conical-contact class (065), Lyapunov decomposition")
rng = np.random.default_rng(int(ARGS.get("seed", 135)))
for dim in (2, 3, 5, 8):
    M = rng.normal(size=(dim, dim))
    A = M @ M.T + dim * np.eye(dim)
    P = rng.normal(size=(dim, dim)); P = P + P.T
    B = rng.normal(size=(dim, dim)); B = B + B.T
    G = np.linalg.inv(A)
    C = solve_continuous_lyapunov(A, B)  # A C + C A = B
    x = rng.normal(size=dim)
    Lu = np.trace(C) - x @ A @ C @ x
    target = 0.5 * np.trace(G @ B) - 0.5 * x @ B @ x
    check(f"B.L u identity dim={dim}", abs(Lu - target) < 1e-9, f"{Lu:.6e} vs {target:.6e}")
    cfun = lambda n: -0.5 * np.trace(np.linalg.inv(A + (1 / n - n) * P) @ B)
    h = 1e-5
    viaC = cfun(1.0) - (cfun(1 + h) - cfun(1 - h)) / (2 * h)
    closed = np.trace(G @ B @ G @ P) - 0.5 * np.trace(G @ B)

    def SD(e):
        lz = lambda n: -0.5 * np.linalg.slogdet(A + (1 / n - n) * P + e * B)[1]
        return -((lz(1 + 1e-5) - lz(1 - 1e-5)) / 2e-5 - lz(1.0))
    fd = (SD(1e-5) - SD(-1e-5)) / 2e-5
    check(f"B.065 closed form dim={dim}", abs(viaC - closed) < 1e-5 and abs(fd - closed) < 1e-4,
          f"c-route={viaC:.6f} closed={closed:.6f} fd={fd:.6f}")

# ---------------------------------------------------------------- C
print("== C: converse in one dimension (weighted Poisson equation)")
xs = np.linspace(-9, 9, 200001)
dx = xs[1] - xs[0]
lw = -0.5 * xs**2 - 0.2 * xs**4 + np.log(1 + 0.3 / np.cosh(xs) ** 2)
w = np.exp(lw)
w /= w.sum() * dx
for name, f, centred in (("x^4 centred", xs**4, True), ("x^2 x-shift centred", xs**2 + xs, True),
                         ("x^4 uncentred (control)", xs**4, False)):
    ff = f - (w * f).sum() * dx if centred else f.copy()
    flux = np.cumsum(w * ff) * dx  # (w u')(x) = int_{-inf}^x w f
    with np.errstate(all="ignore"):
        up = flux / w
    inner = np.abs(xs) < 4.0
    with np.errstate(all="ignore"):
        energy_in = (w * up**2)[inner].sum() * dx
    end_flux = flux[-1]
    if centred:
        check(f"C.{name} solvable", abs(end_flux) < 1e-8 and np.isfinite(energy_in), f"flux(+inf)={end_flux:.1e}")
    else:
        check(f"C.{name} not solvable", abs(end_flux) > 1e-2, f"flux(+inf)={end_flux:.3f} (u' ~ flux/w grows)")

# ---------------------------------------------------------------- D
print("== D: regulated Jacobian of fibre rotations")
for (Ls, fdim, s) in ((6, 4, 0.3), (9, 4, 1.1), (5, 3, 0.05)):
    N = Ls * fdim
    rho = rng.uniform(0.5, 2.0, size=Ls)
    Drho = np.kron(np.diag(rho), np.eye(fdim))
    H = rng.normal(size=(N, N)); H = H @ H.T
    Osa = np.linalg.solve(Drho, H)  # self-adjoint in L^2(rho) (x) R^fdim
    Hn = H + 0.7 * rng.normal(size=(N, N))  # non-self-adjoint mutation
    Ons = np.linalg.solve(Drho, Hn)
    for label, O, expect_zero in (("self-adjoint", Osa, True), ("non-self-adjoint (control)", Ons, False)):
        K = expm(-s * O)
        tot = 0.0
        weyl = 0.0
        for x in range(Ls):
            Bx = rng.normal(size=(fdim, fdim)); Bx = Bx - Bx.T
            Kxx = K[x * fdim:(x + 1) * fdim, x * fdim:(x + 1) * fdim]
            tot += np.trace(Bx @ Kxx)
            weyl += np.trace(Kxx)
        if expect_zero:
            check(f"D.rotation Jacobian zero L={Ls} s={s}", abs(tot) < 1e-10 and abs(weyl) > 1e-3,
                  f"tr(BK)={tot:.1e}, Weyl trace={weyl:.3f}")
        else:
            check(f"D.TEETH {label} L={Ls}", abs(tot) > 1e-6, f"tr(BK)={tot:.3e}")

# ---------------------------------------------------------------- E
# r2: the per-sector factor is DERIVED here from the proper-time integrals, and the gap is
# built from those derived coefficients (no hand-inserted (1+2 sigma)).
print("== E: scalar Weyl factor of the fluctuation measure (proper-time derivation)")
s_, Lam, T = sp.symbols("s Lambda T", positive=True)
sig, sv, ss, sg, Ns, kX = sp.symbols("sigma sigma_v sigma_s sigma_g N_s kappa_X")
A0, A1, A2 = sp.symbols("A0 A1 A2")


def heat_trace(a0, a1, a2):
    # Tr e^{-sO} up to the a2 order, in units of (4 pi)^-2 (4D)
    return s_**-2 * (a0 + s_ * a1 + s_**2 * a2)


def lnZ_total(a0, a1, a2, sigma, jac_rule="sigma*HT(smin)"):
    smin = Lam**-2
    HT = heat_trace(a0, a1, a2)
    eff = sp.Rational(1, 2) * sp.integrate(HT / s_, (s_, smin, T))      # (1/2) int_{smin}^{T} ds/s Tr e^{-sO}
    if jac_rule == "sigma*HT(smin)":
        jac = sigma * HT.subs(s_, smin)                                    # regulated ln j = sigma Tr e^{-smin O}
    elif jac_rule == "MUTANT 2sigma*a1":
        jac = 2 * sigma * a1 * Lam**2
    elif jac_rule == "MUTANT no-Jacobian":
        jac = 0
    return sp.expand(eff + jac)


def coeff(expr, power):
    return sp.expand(expr).coeff(Lam, power)


tot = lnZ_total(A0, A1, A2, sig)
c2_0 = coeff(lnZ_total(A0, A1, A2, 0), 2)
fac2 = sp.simplify(coeff(tot, 2) / c2_0)
fac4 = sp.simplify(coeff(tot, 4) / coeff(lnZ_total(A0, A1, A2, 0), 4))
check("E.Lambda^2 coefficient of (1/2)int ds/s Tr e^{-sO} = A1/2", sp.simplify(c2_0 - A1 / 2) == 0, f"{c2_0}")
check("E.derived Lambda^2 factor = 1+2sigma", sp.simplify(fac2 - (1 + 2 * sig)) == 0, f"factor={fac2}")
check("E.derived Lambda^4 factor = 1+4sigma (so 'at this order')", sp.simplify(fac4 - (1 + 4 * sig)) == 0, f"factor={fac4}")
check("E.factor independent of A0, A2 and of the IR limit T", not (fac2.free_symbols & {A0, A2, T}))

# sector data (appH table): bulk a1 weight -> c_A; flat-cone a1 weight -> c_T.  Both are s^{-1}-order
# pieces of the SAME heat trace of the sector, so each is pushed through lnZ_total separately.
table = {  # sector: (sigma, c_A^0, c_T^0)
    "scalar": (ss, Ns / 6, Ns / 6),
    "connection": (sv, sp.Rational(2, 3), sp.Rational(2, 3) - 4 * kX),
    "ghost": (sg, sp.Rational(-1, 3), sp.Rational(-1, 3)),
}


def gap_from(rule):
    cA = cT = 0
    for name, (sg_, ca0, ct0) in table.items():
        cA += 2 * coeff(lnZ_total(A0, ca0, A2, sg_, rule), 2)
        cT += 2 * coeff(lnZ_total(A0, ct0, A2, sg_, rule), 2)
    return sp.simplify(cA), sp.simplify(cT), sp.simplify(cA - cT)


cA, cT, gap = gap_from("sigma*HT(smin)")
check("E.sigma=0 reproduces the integrated table (c_A, c_T)",
      sp.simplify(cA.subs({ss: 0, sv: 0, sg: 0}) - (Ns / 6 + sp.Rational(1, 3))) == 0
      and sp.simplify(cT.subs({ss: 0, sv: 0, sg: 0}) - (Ns / 6 + sp.Rational(1, 3) - 4 * kX)) == 0)
check("E.gap (derived) = 4 kappa_X (1+2 sigma_v)", sp.simplify(gap - 4 * kX * (1 + 2 * sv)) == 0, f"gap={gap}")
check("E.gap independent of sigma_s, sigma_g, N_s", not (gap.free_symbols & {ss, sg, Ns}))
for vals in ({ss: 0, sv: 0, sg: 0, Ns: 6, kX: 1}, {ss: sp.Rational(1, 3), sv: sp.Rational(-1, 5), sg: 2, Ns: 11, kX: 1},
             {ss: -sp.Rational(1, 4), sv: sp.Rational(3, 2), sg: 0, Ns: 2, kX: sp.Rational(1, 2)}):
    gv = gap.subs(vals)
    check(f"E.off-default {dict((str(k), v) for k, v in vals.items())}", gv == 4 * vals[kX] * (1 + 2 * vals[sv]), f"gap={gv}")
# gap in 1/G units: 1/G = c Lambda^2/(2 pi)
Lv = sp.Symbol("Lambda_v", positive=True)
check("E.1/G_A-1/G_T = 2(1+2sigma_v)Lambda_v^2/pi at kappa_X=1",
      sp.simplify(gap.subs(kX, 1) * Lv**2 / (2 * sp.pi) - 2 * (1 + 2 * sv) * Lv**2 / sp.pi) == 0)
sol = sp.solve(sp.Eq(gap, 0), sv)
check("E.gap zero only at sigma_v=-1/2 (kappa_X != 0)", sol == [sp.Rational(-1, 2)], f"solutions={sol}")
cA_conn = 2 * coeff(lnZ_total(A0, sp.Rational(2, 3), A2, sv), 2)
check("E.at sigma_v=-1/2 the connection area term vanishes", cA_conn.subs(sv, sp.Rational(-1, 2)) == 0, f"{cA_conn}")
# teeth: mutate the Jacobian rule; the derived gap must change (this is what r1's E lacked)
for rule in ("MUTANT 2sigma*a1", "MUTANT no-Jacobian"):
    _, _, gbad = gap_from(rule)
    check(f"E.TEETH {rule} changes the derived gap", sp.simplify(gbad - 4 * kX * (1 + 2 * sv)) != 0, f"gap={gbad}")

# ---------------------------------------------------------------- F
print("== F: finite-N bearing")
for N in (2, 3, 5, 8):
    Xh = rng.normal(size=(N, N)) + 1j * rng.normal(size=(N, N)); Xh = Xh + Xh.conj().T
    Yh = rng.normal(size=(N, N)) + 1j * rng.normal(size=(N, N)); Yh = Yh + Yh.conj().T
    tr = np.trace(Xh @ Yh - Yh @ Xh)
    check(f"F.commutator traceless N={N}", abs(tr) < 1e-10, f"|tr|={abs(tr):.1e}")
eps3 = np.zeros((4, 4, 4))
for (i, j, k), sgn in (((0, 1, 2), 1), ((1, 2, 0), 1), ((2, 0, 1), 1), ((1, 0, 2), -1), ((2, 1, 0), -1), ((0, 2, 1), -1)):
    eps3[i, j, k] = sgn
ranks = set()
for _ in range(20):
    xg = rng.normal(size=4)
    Th = np.einsum("ijk,k->ij", eps3, xg)
    ranks.add(np.linalg.matrix_rank(Th, tol=1e-10))
check("F.su(2)+u(1) bivector rank 2", ranks == {2}, f"ranks={ranks}")

print()
print("SUMMARY: %d failures" % len(FAIL) if FAIL else "SUMMARY: ALL PASS")
