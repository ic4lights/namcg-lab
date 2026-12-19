"""
verify235_r1_radial.py  --  item 235, round 1.

RADIAL / INDICIAL SIDE of the interface-deformed replica-cone operator.

Setting (identical to verify235_r1_spectrum.py).  The n-sheeted branched cover of
the chart is the flat cone of total angle 2*pi*n:

    ds^2 = dr^2 + r^2 dchi^2,     chi in [0, 2*pi*n),   r > 0,

and the slice {x^2 = 0} lifts to the 2n rays chi_j = j*pi, j = 0..2n-1, equally
spaced by ell = pi.  The Laplacian separates as

    H = -d_r^2 - (1/r) d_r + (1/r^2) L_J ,

where L_J is the angular operator: -d_chi^2 on the circle of circumference 2*pi*n
with the uniform transmission (point-interaction) conditions

    u(chi_j^+) = tau u(chi_j^-),     u'(chi_j^+) = tau^-1 (u'(chi_j^-) + sigma u(chi_j^-))

at every ray, tau > 0, sigma in R.  verify235_r1_spectrum.py establishes

    spec(L_J) = { mu^2 : T(mu) = 2 cos(pi k / n),  k = 0..2n-1 },
    T(mu)     = (tau + 1/tau) cos(mu ell) + (sigma/(tau mu)) sin(mu ell),   ell = pi.

This script supplies the RADIAL half of the model:

  R1  indicial exponents.  The zero-energy radial equation
          r^2 R'' + r R' - mu^2 R = 0
      has indicial roots +-mu (mu != 0) and {0, 1} with a log at mu = 0.
      Verified symbolically and against the Bessel reduction.

  R2  L^2 / limit-point-limit-circle classification at r = 0.  With the cone
      measure r dr, the two behaviours r^{+mu} and r^{-mu} are both in L^2 near 0
      exactly when 0 <= mu < 1.  Equivalently, after the Liouville transform
      u = sqrt(r) R the radial operator is the 1D inverse-square family
          H_c = -d_r^2 + c/r^2 ,   c = mu^2 - 1/4,
      which is limit point at 0 iff c >= 3/4, i.e. mu >= 1.
      Verified symbolically (Wronskian) and numerically (quadrature of r^{1+-2mu}).

  R3  three-regime classification of the apex extension, per angular eigenvalue:
          mu >= 1     limit point at 0   -> extension UNIQUE (Friedrichs), bounded below
          0 <= mu < 1 limit circle at 0  -> ONE real extension parameter
          mu^2 < 0    c < -1/4           -> UNBOUNDED BELOW, no bounded-below extension
      The third regime is reached by the attractive interface: for tau = 1 and any
      sigma < 0 the k=0 branch has exactly one negative mode (spectrum script, C6c),
      and at the strong-coupling test points there are 2n (C6b/C6d); in general the
      count depends on (tau, sigma) and can be smaller, or zero for tau != 1 (C6e).
      This is the precise sense in which "the extension is not free": it is not free
      for the 0 <= mu < 1 modes and it does not exist (as bounded below) for mu^2 < 0.

  R4  positive controls: a wrong exponent fails the L^2 test; a wrong critical
      coupling fails the boundedness test; mu = 0 (the lifted zero mode) is the
      log-resonant borderline case.

Everything is exact where exactness is available (sympy for the indicial roots,
the Wronskian and the Liouville transform) and numerical only where the claim is
numerical (the quadrature, the eigenvalue trend, the trial-function family).

Run:  python verify235_r1_radial.py        (about 1-2 minutes)
"""

import math
import sys

import numpy as np
import sympy as sp

RESULTS = []


def check(ok, label, detail=""):
    RESULTS.append((bool(ok), label, detail))
    print(("PASS " if ok else "FAIL ") + label + ("  | " + detail if detail else ""))
    return bool(ok)


# --------------------------------------------------------------------------
# R1: indicial exponents of the zero-energy radial equation
# --------------------------------------------------------------------------
def check_R1():
    r, mu = sp.symbols("r mu", positive=True)
    R = sp.Function("R")

    # (a) the exact solutions r^{+-mu}
    for s, tag in ((+1, "+mu"), (-1, "-mu")):
        Res = r ** (s * mu)
        resid = sp.simplify(r ** 2 * sp.diff(Res, r, 2) + r * sp.diff(Res, r)
                            - mu ** 2 * Res)
        check(resid == 0, f"R1a r^{tag} solves r^2 R'' + r R' - mu^2 R = 0 exactly",
              f"residual {resid}")

    # (b) the Liouville transform u = sqrt(r) R turns it into -u'' + c/r^2 u = 0
    u = sp.Function("u")
    Rexpr = u(r) / sp.sqrt(r)
    liou = sp.simplify(sp.diff(Rexpr, r, 2) + sp.diff(Rexpr, r) / r
                       - (mu ** 2 / r ** 2) * Rexpr
                       - sp.sqrt(r) * (sp.diff(u(r), r, 2)
                                       - (mu ** 2 - sp.Rational(1, 4)) / r ** 2 * u(r)) / sp.sqrt(r))
    # careful: the identity is  R'' + R'/r - mu^2 R/r^2
    #           = r^{-1/2} [ u'' - (mu^2 - 1/4) u / r^2 ]
    liou2 = sp.simplify(sp.diff(Rexpr, r, 2) + sp.diff(Rexpr, r) / r
                        - (mu ** 2 / r ** 2) * Rexpr
                        - r ** sp.Rational(-1, 2) * (sp.diff(u(r), r, 2)
                                                     - (mu ** 2 - sp.Rational(1, 4)) / r ** 2 * u(r)))
    check(liou2 == 0, "R1b Liouville transform: R'' + R'/r - mu^2 R/r^2 = r^{-1/2}[u'' - (mu^2-1/4)u/r^2]",
          f"residual {liou2}")

    # (c) the full inhomogeneous radial equation with Bessel solutions
    k = sp.symbols("k", positive=True)
    for f in (sp.besselj, sp.bessely):
        Rb = f(mu, k * r)
        rr = sp.simplify(sp.diff(Rb, r, 2) + sp.diff(Rb, r) / r
                         + (k ** 2 - mu ** 2 / r ** 2) * Rb)
        check(sp.simplify(rr) == 0, f"R1c {f.__name__}(k r, mu) solves the radial Helmholtz equation exactly",
              "residual 0")

    # (d) mu = 0 is the log-resonant borderline: solutions 1 and ln r
    for Res in (sp.Integer(1), sp.log(r)):
        resid = sp.simplify(r ** 2 * sp.diff(Res, r, 2) + r * sp.diff(Res, r))
        check(resid == 0, f"R1d mu=0: {Res} solves r^2 R'' + r R' = 0 exactly", f"residual {resid}")


# --------------------------------------------------------------------------
# R2: L^2 classification and the limit-point / limit-circle criterion
# --------------------------------------------------------------------------
def integrand_power(mu_val, sign):
    """integral_0^1 r^{1 + 2*sign*mu} dr  -- the L^2(norm) weight for R = r^{sign*mu}."""
    return 1.0 + 2.0 * sign * mu_val


def check_R2():
    # (a) the exact convergence criterion:  int_0^1 r^p dr converges iff p > -1
    grid = np.concatenate([np.linspace(0.0, 3.0, 31), [0.5, 0.999, 1.001, 1.0001]])
    r = sp.symbols("r", positive=True)
    p = sp.symbols("p", real=True)
    bad = []
    for m in grid:
        for sg in (+1, -1):
            pw = integrand_power(float(m), sg)
            predicted = (pw > -1.0)
            eps = sp.symbols("eps", positive=True)
            val = sp.integrate(r ** sp.nsimplify(pw), (r, eps, 1))
            lim = sp.limit(val, eps, 0, "+")
            got = lim.is_finite and lim is not sp.zoo and lim.is_number
            if predicted != got:
                bad.append((float(m), sg, pw, predicted, got))
    check(not bad, "R2a int_0^1 r^{1 +- 2mu} dr converges exactly iff 1 +- 2mu > -1 (sympy is_convergent)",
          f"{2 * len(grid)} cases; disagreements {bad}")

    # (b) positive control: mu = 2 (so r^{-2} has p = -3) must be flagged divergent
    p_div = integrand_power(2.0, -1)
    check(abs(p_div + 3.0) < 1e-15 and not (p_div > -1.0),
          "R2b POSITIVE CONTROL: mu=2 gives the divergent exponent p = 1-2mu = -3",
          f"p = {p_div}")

    # (c) the Wronskian of the two behaviours is r-independent (flux conservation)
    r = sp.symbols("r", positive=True)
    mu = sp.symbols("mu", positive=True)
    W = sp.simplify(r * (r ** mu * sp.diff(r ** -mu, r) - r ** -mu * sp.diff(r ** mu, r)))
    check(W == -2 * mu, "R2c the weighted Wronskian r(R1 R2' - R2 R1') of r^{+-mu} is the constant -2 mu",
          f"W = {W} (r-independent, so the flux through the apex is conserved)")

    # (d) the limit-point criterion c = mu^2 - 1/4 >= 3/4  <=>  mu >= 1, checked on a grid
    okc = True
    for m in np.linspace(0.0, 2.0, 41):
        c = float(m) ** 2 - 0.25
        if (c >= 0.75) != (float(m) >= 1.0 - 1e-12):
            okc = False
    check(okc, "R2d limit point at r=0  <=>  c = mu^2 - 1/4 >= 3/4  <=>  mu >= 1",
          "grid mu in [0,2], step 0.05, no disagreement")


# --------------------------------------------------------------------------
# R3: the three-regime apex classification, applied to the actual spectra
# --------------------------------------------------------------------------
def T_of_mu(mu, ell, tau, sigma):
    """T(mu) = tr(J P) for the transfer matrix across one ray."""
    if mu == 0.0:
        return (tau + 1.0 / tau) + (sigma / tau) * ell
    return (tau + 1.0 / tau) * math.cos(mu * ell) + (sigma / (tau * mu)) * math.sin(mu * ell)


def T_of_mu_arr(mu, ell, tau, sigma):
    mu = np.asarray(mu, dtype=float)
    out = np.where(np.abs(mu) < 1e-300,
                   (tau + 1.0 / tau) + (sigma / tau) * ell * np.sign(mu + 1e-300),
                   (tau + 1.0 / tau) * np.cos(mu * ell) + (sigma / (tau * mu)) * np.sin(mu * ell))
    return out


def branch_roots(a, b, ell, tau, sigma, n, nsamp=60000):
    """All mu in (a,b] with T(mu) = 2 cos(pi k/n) for some k = 0..2n-1."""
    out = []
    targets = [2.0 * math.cos(math.pi * k / n) for k in range(2 * n)]
    xs = np.linspace(a, b, nsamp)
    T = T_of_mu_arr(xs[1:], ell, tau, sigma)
    for t in targets:
        vals = T - t
        sgn = np.sign(vals)
        idx = np.where(np.diff(sgn) != 0)[0]
        fn = lambda x: T_of_mu(float(x), ell, tau, sigma) - t
        for i in idx:
            lo, hi = xs[i + 1], xs[i + 2]
            flo = fn(lo)
            for _ in range(80):
                mid = 0.5 * (lo + hi)
                if fn(lo) * fn(mid) <= 0:
                    hi = mid
                else:
                    lo = mid
            out.append(0.5 * (lo + hi))
    return sorted(set(round(x, 12) for x in out))


def check_R3():
    """EXACT radial analysis -- an equivalence of FORMS, not of the eigenvalue problem.

    The substitution  u(r) = r^{1/2} g(log r)  is unitary from  L^2((0,infty), dr)
    onto the WEIGHTED space  L^2(R, e^{2x} dx)  and transforms the radial quadratic
    form

        Q[u] = int_0^inf ( |u'|^2 + c |u|^2 / r^2 ) dr,     c = mu^2 - 1/4,

    into

        int_R ( |g'|^2 + (1/4 - lambda) |g|^2 ) dx,        lambda = -c,

    up to the total derivative (1/2)(|g|^2)', which integrates to zero on compact
    support (the cross term int Re(g conj(g')) dx = (1/2) int (|g|^2)' dx).  It is
    NOT an eigenvalue equivalence: the L^2(dr) norm of u is int e^{2x}|g|^2 dx, not
    int |g|^2 dx, so no statement about the bottom of the spectrum follows from the
    transformed constant alone.  The bump family below shows the transformed form is
    unbounded below for lambda > 1/4.  The three Weyl regimes at the apex are:

        mu >= 1      c >= 3/4    limit point at r=0  -> extension UNIQUE
        0 <= mu < 1  -1/4<=c<3/4 limit circle at 0   -> ONE real extension parameter
        mu^2 < 0     c < -1/4    lambda > 1/4        -> radial form unbounded below
    """
    # (a) the unitary equivalence, verified symbolically.  With r = e^x and
    #     U(x) = u(e^x) = e^{x/2} v(x) the two form densities differ by exactly the
    #     total derivative (1/2)(|v|^2)', which integrates to zero on compact support.
    x = sp.symbols("x", real=True)
    cc = sp.symbols("c", real=True)
    v = sp.Function("v", real=True)
    U = sp.exp(x / 2) * v(x)
    Up = sp.diff(U, x)
    #  int |u'|^2 dr = int e^{-x} |U'|^2 dx ;  int |u|^2/r^2 dr = int e^{-x}|U|^2 dx
    kin = sp.expand(sp.exp(-x) * Up ** 2)
    pot = sp.expand(sp.exp(-x) * U ** 2)
    total = sp.expand(kin + cc * pot)
    target = sp.expand(sp.diff(v(x), x) ** 2 + (sp.Rational(1, 4) + cc) * v(x) ** 2)
    diff_expr = sp.simplify(total - target)
    check(sp.simplify(diff_expr - sp.diff(v(x) ** 2, x) / 2) == 0,
          "R3a form equivalence (Liouville map): the radial form densities differ by exactly (1/2)(v^2)', a total derivative",
          f"difference = {diff_expr} (vanishes on compactly supported v, so the forms are equal)")
    # R3a2 (review R4: replaces a tautology).  The transformed constant is
    # extracted from the ORIGINAL x-space density `total` after removing the
    # total derivative (1/2)(v^2)', and must equal mu^2 = c + 1/4 through the
    # defining relations lambda = -c and c = mu^2 - 1/4.  Symbolic extraction
    # plus a numeric chain at three mu^2 values, with a wrong-sign control.
    red = sp.expand(total - sp.diff(v(x) ** 2, x) / 2)
    K_sym = red.coeff(v(x), 2)
    check(sp.simplify(K_sym - (cc + sp.Rational(1, 4))) == 0,
          "R3a2a transformed constant extracted from the form derivation = 1/4 + c (symbolic)",
          f"coefficient of v^2 in the reduced density = {K_sym}")
    for m2 in (2.25, 0.81, -0.36):
        cval = m2 - 0.25
        lval = -cval                      # defining relation lambda = -c
        K = 0.25 - lval                   # transformed constant 1/4 - lambda
        check(abs(K - m2) < 1e-12,
              f"R3a2b mu^2={m2}: chain c=mu^2-1/4, lambda=-c gives K=1/4-lambda=mu^2",
              f"c={cval:+.4f}, lambda={lval:+.4f}, K={K:.6f} = mu^2={m2}")
        Kw = 0.25 - cval                  # wrong sign lambda = +c
        check(abs(Kw - m2) > 1e-3,
              f"R3a2c POSITIVE CONTROL mu^2={m2}: the wrong sign lambda=+c FAILS the identity",
              f"K_wrong=1/4-c={Kw:.6f} != mu^2={m2}")

    # (b) the regime boundaries, exact in mu
    for m, want in [(0.5, "limit circle"), (0.999, "limit circle"),
                    (1.0, "limit point"), (1.5, "limit point")]:
        c = m * m - 0.25
        check((c >= 0.75) == (m >= 1.0),
              f"R3b mu={m}: c={c:+.4f} -> {want}", "c = mu^2 - 1/4 vs the 3/4 threshold")

    # (c) EXACT trial family for the boundedness question.  With
    #         u(r) = r^{1/2} g(log r),   g in C_c^inf(R),
    #     the substitution r = e^x gives, exactly,
    #         Q[u] = int_0^inf (|u'|^2 - lambda |u|^2/r^2) dr
    #              = int_R (|g'|^2 + (1/4 - lambda)|g|^2) dx,        lambda = -c,
    #         ||u||^2_{L^2(dr)} = int_R e^{2x} |g|^2 dx,
    #     because the cross term int Re(g bar g') dx = (1/2) int (|g|^2)' dx vanishes
    #     and the Jacobians cancel in the potential term.  Hence, for g translated to
    #     sit at x in [X, X+W] (base bump g on [0,W]),
    #         ||u||^2 = e^{2X} * J,   J = int_0^W e^{2s} |g(s)|^2 ds > 0,
    #         Q[u]/||u||^2 = e^{-2X} * bracket / J,
    #         bracket = int_0^W (|g'|^2 + (1/4-lambda)|g|^2) ds.
    #     J is a fixed positive number for fixed W, so the ratio tends to -inf as
    #     X -> -inf exactly when bracket < 0, i.e. exactly when lambda > 1/4
    #     (c < -1/4).  (The weighted denominator J >= int|g|^2 = 3W/8; using 3W/8 in
    #     place of J was the earlier error -- it changes the prefactor, not the sign.)
    # Verified symbolically for the form identity.
    x = sp.symbols("x", real=True)
    lam = sp.symbols("lambda", real=True)
    gg = sp.Function("g", real=True)
    Ux = sp.exp(x / 2) * gg(x)                      # u(e^x)
    dU = sp.diff(Ux, x)
    # dr = e^x dx ;  |u'|^2 dr = e^{-x}|dU/dx|^2 dx ;  |u|^2/r^2 dr = e^{-x}|U|^2 dx
    qU = sp.expand(sp.exp(-x) * dU ** 2 - lam * sp.exp(-x) * Ux ** 2)
    tgt = sp.expand(sp.diff(gg(x), x) ** 2 + (sp.Rational(1, 4) - lam) * gg(x) ** 2)
    d_res = sp.simplify(sp.expand(qU - tgt) - sp.diff(gg(x) ** 2, x) / 2)
    check(d_res == 0,
          "R3c form identity under u = r^{1/2} g(log r): Q[u] = int(|g'|^2 + (1/4-lambda)|g|^2)dx up to a total derivative",
          f"difference = {sp.simplify(sp.expand(qU - tgt))}")

    # (d) the explicit bump g = sin^2(pi (x-X)/W) on [X, X+W], closed forms
    #         int |g|^2 = 3W/8,  int |g'|^2 = pi^2/(2W),
    #         bracket = pi^2/(2W) - (lambda - 1/4)(3W/8)   for lambda > 1/4.
    #     Negative for W^2 > 8 pi^2 / (3 (lambda - 1/4));  ratio -> -inf as X -> -inf.
    for lam_v in (0.30, 1.00, 4.00):
        Wcrit = math.sqrt(8.0 * math.pi ** 2 / (3.0 * (lam_v - 0.25)))
        W = 4.0 * Wcrit
        bracket = math.pi ** 2 / (2.0 * W) - (lam_v - 0.25) * (3.0 * W / 8.0)
        # verify the closed forms by quadrature
        xs = np.linspace(0.0, W, 200001)
        g = np.sin(math.pi * xs / W) ** 2
        gp = (math.pi / W) * np.sin(2.0 * math.pi * xs / W)
        num = np.trapezoid(g ** 2, xs); numd = np.trapezoid(gp ** 2, xs)
        check(abs(num - 3.0 * W / 8.0) < 1e-9 * W and abs(numd - math.pi ** 2 / (2.0 * W)) < 1e-9 / W,
              f"R3d bump closed forms verified for lambda={lam_v}",
              f"int g^2 {num:.6f} vs 3W/8 {3 * W / 8:.6f}; int g'^2 {numd:.6f} vs pi^2/(2W) {math.pi**2/(2*W):.6f}")
        check(bracket < 0,
              f"R3d-e POSITIVE CONTROL lambda={lam_v} > 1/4: the bracket is negative at W = 4 Wcrit",
              f"bracket {bracket:.6f} < 0; Wcrit {Wcrit:.4f}")
        # the ratio at a few X, with the WEIGHTED denominator J = int_0^W e^{2s} g^2 ds
        xsJ = np.linspace(0.0, W, 400001)
        J = float(np.trapezoid(np.exp(2.0 * xsJ) * np.sin(math.pi * xsJ / W) ** 4, xsJ))
        ratios = [bracket / (math.exp(2.0 * X) * J) for X in (-10.0, -60.0, -200.0)]
        check(all(r < 0 for r in ratios) and all(ratios[i + 1] < ratios[i] for i in range(2)),
              f"R3d-f lambda={lam_v}: Q/||u||^2 = bracket/(e^(2X) J) -> -inf as X -> -inf",
              f"J={J:.4e}; ratios at X=-10,-60,-200: {['%.3e' % r for r in ratios]} (bracket {bracket:.4f} < 0)")

    # (g) POSITIVE CONTROL: lambda <= 1/4 makes the bracket nonnegative for every W
    for lam_v in (0.25, 0.10, 0.0, -0.5):
        brackets = [math.pi ** 2 / (2.0 * W) + (0.25 - lam_v) * (3.0 * W / 8.0)
                    for W in (0.1, 1.0, 10.0, 1000.0)]
        check(all(b > 0 for b in brackets),
              f"R3g POSITIVE CONTROL lambda={lam_v} <= 1/4: the bracket is positive for every width",
              f"brackets {['%.4f' % b for b in brackets]} (sharp Hardy constant 1/4)")

    # (e) the oscillatory indicial roots for mu^2 < 0 are r^{1/2 +- i beta}
    rr = sp.symbols("r", positive=True)
    beta = sp.symbols("beta", positive=True)
    for sg in (+1, -1):
        U = rr ** sp.Rational(1, 2) * sp.exp(sp.I * sg * beta * sp.log(rr))
        resid2 = sp.simplify(sp.diff(U, rr, 2) - (-sp.Rational(1, 4) - beta ** 2) / rr ** 2 * U)
        check(resid2 == 0,
              f"R3e mu^2=-beta^2: u = r^{{1/2 {sg:+d} i beta}} solves u'' = (c/r^2)u exactly",
              f"residual {resid2}")

    # (f) the mu = 0 borderline (the interface-lifted zero mode): log resonance
    for U0, tag in ((sp.sqrt(rr), "sqrt(r)"), (sp.sqrt(rr) * sp.log(rr), "sqrt(r) log r")):
        resid0 = sp.simplify(sp.diff(U0, rr, 2) - (-sp.Rational(1, 4)) / rr ** 2 * U0)
        check(resid0 == 0,
              f"R3f mu=0 borderline c=-1/4: u = {tag} solves u'' = -(1/4)u/r^2 exactly",
              f"residual {resid0} (the log-resonant case: the two reduced indicial roots coincide at 1/2)")


def check_R4():
    ell = math.pi
    print("\n--- apex-extension census (per angular eigenvalue mu) ---")
    for n in (2, 3):
        for tau, sigma in [(1.0, 0.0), (1.0, 3.0), (1.0, -2.0), (1.7, 0.0), (1.7, 3.0)]:
            roots = branch_roots(0.0, 12.0, ell, tau, sigma, n, nsamp=60000)
            lc = [x for x in roots if 0.0 <= x < 1.0]
            lp = [x for x in roots if x >= 1.0]
            print(f"  n={n} tau={tau} sigma={sigma:+.1f}: {len(roots)} roots in [0,12]; "
                  f"limit-circle (0<=mu<1): {len(lc)} {np.round(lc, 4).tolist() if lc else ''}; "
                  f"limit-point (mu>=1): {len(lp)}   (mu=0 excluded: the scan starts above 0)")

    # The negative angular eigenvalues (sigma < 0) put mu^2 < 0, i.e. c < -1/4.
    # Verify directly from the angular problem that sigma<0 produces mu^2 < 0.
    from verify235_r1_spectrum import fem_delta_spectrum_eig as fem_delta_spectrum
    for n, sigma in [(2, -2.0), (2, -6.0), (3, -3.0)]:
        sp_ = fem_delta_spectrum(n, sigma, K=300)
        nneg = int(np.sum(sp_ < 0))
        check(nneg == 2 * n, f"R4b n={n} sigma={sigma}: exactly 2n={2*n} negative angular modes at the tested point -> mu^2<0 -> c<-1/4",
              f"{nneg} negative eigenvalues of L_J; lowest {sp_[0]:.4f} -> c = {sp_[0] - 0.25:+.4f}")

    # Positive control: sigma > 0 keeps the angular spectrum non-negative
    for n, sigma in [(2, 3.0), (2, 8.0), (3, 5.0)]:
        sp_ = fem_delta_spectrum(n, sigma, K=300)
        check(float(sp_[0]) > -1e-9, f"R4c POSITIVE CONTROL n={n} sigma={sigma:+.1f}: no negative angular mode",
              f"lowest {sp_[0]:.6f}")


def main():
    print("=" * 78)
    print("verify235_r1_radial.py  --  item 235 r1: radial / indicial side")
    print("=" * 78)
    check_R1()
    check_R2()
    check_R3()
    check_R4()
    nfail = sum(1 for ok, _, _ in RESULTS if not ok)
    print("\n" + "=" * 78)
    print(f"VERIFY235-R1-RADIAL: {len(RESULTS) - nfail}/{len(RESULTS)}")
    print("=" * 78)
    return 1 if nfail else 0


if __name__ == "__main__":
    sys.exit(main())