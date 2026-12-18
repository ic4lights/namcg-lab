"""Item 232 round 1: verification for the locality-assumption L model package.

Check A  structural identities behind the reduction of L to an insertion trace
         A1  Gaussian variational formula -> proper time: Tr(O^-1 dO) = int_0^inf dt Tr(dO e^-tO)
         A2  power dictionary: int_smin^1 ds s^-1 * s^((d-2)/2) -> unbounded powers of smin
             (d=0: smin^-1 = Lambda^2; d=1: smin^-1/2 = Lambda; d=2: ln smin)
         A3  parity selection: graded expansion + I-covariance sign + homogeneity
             => Lambda_0 = Lambda_2 = 0 (symbolic linear algebra on generic coefficients)
Check B  cone-kernel model identities (model M, JOURNAL chunk 4):
         B1a n=1 flat kernel; B1b-i mode-wise radial semigroup (Weber);
         B1c diagonal psi-independence; B1d f_n limits; B1e small-z fractional terms
Check C  insertion traces on the model cover (grading law of appH L2979):
         C0 sector-aligned grid invariant under psi -> psi + pi/n;
         C1 I-odd alternating insertions vanish: T[s](eps_n b) = 0;
         C2 teeth: I-even data nonzero (= angular-mean trace), almost-odd
            data = 0.2 T_const;
         C3 graded expansion T(s) = A_delta/s + B_delta s^{delta/2} + O(s^{delta/2+1}),
            A_delta = n Gamma((delta+2)/2)/4 exact, B_delta = 2^{delta/2} J_delta,
            J_delta = int x^{delta+1}(f_n(x^2)-n)dx, residual -> -2^{delta/2+1}K_delta;
         C4 covariance: T[a o I] = T[a] (isometry); for a = eps_n b also
            a o I = -a pointwise and T[a o I] = -T[a], forcing T[a] = 0
            (trace-level covariance behind A3)
Run: OPENBLAS_NUM_THREADS=1 python proposals/232-b-locality-L-polyhomogeneous/verify232_r1.py
"""
import sys
import numpy as np
import sympy as sp

PASS, FAIL = [], []


def check(name, cond, extra=''):
    (PASS if cond else FAIL).append(name)
    print(('PASS ' if cond else 'FAIL ') + name + (('  ' + extra) if extra else ''))


# ---------------------------------------------------------------- Check A
def check_A():
    rng = np.random.default_rng(232)
    # A1: resolvent <-> proper time on random SPD matrices
    ok = True
    for _ in range(5):
        X = rng.normal(size=(6, 6))
        O = X.T @ X + 6 * np.eye(6)
        dO = rng.normal(size=(6, 6))
        dO = 0.5 * (dO + dO.T)
        lhs = np.trace(np.linalg.solve(O, dO))
        # int_0^inf dt Tr(dO e^-tO) via the eigenbasis of O: Tr = sum_k c_k e^-lam_k t, c_k = (V^T dO V)_kk
        # each mode integrated by adaptive Gauss-Kronrod (scipy.quad), independent of the matrix identity
        from scipy.integrate import quad
        lam, V = np.linalg.eigh(O)
        c = np.diag(V.T @ dO @ V)
        rhs = sum(ci * quad(lambda t: np.exp(-li * t), 0, np.inf, epsabs=1e-14, epsrel=1e-13, limit=200)[0]
                  for ci, li in zip(c, lam))
        if '-v' in sys.argv:
            print('   A1 draw: lhs %.12e rhs %.12e rel %.2e' % (lhs, rhs, abs(lhs - rhs) / max(abs(lhs), 1e-300)))
        ok = ok and abs(lhs - rhs) < 1e-9 * max(abs(lhs), 1.0)
    check('A1 Tr(O^-1 dO) = int_0^inf dt Tr(dO e^-tO) (random SPD, 5 draws)', ok)

    # A2: power dictionary (exact, sympy)
    d, smin = sp.symbols('d smin', positive=True)
    s = sp.symbols('s', positive=True)
    out = []
    for dv in (0, 1, 2):
        integrand = s ** sp.Rational(-1) * s ** sp.Rational(dv - 2, 2)
        expr = sp.integrate(integrand, (s, smin, 1))
        out.append((dv, sp.simplify(expr)))
    # d=0: int_smin^1 s^-2 ds = 1/smin - 1 -> unbounded part smin^-1 = Lambda_UV^2
    check('A2 d=0: int_smin^1 s^-2 ds = 1/smin - 1 (unbounded part smin^-1 = Lambda_UV^2)',
          sp.simplify(out[0][1] - (1 / smin - 1)) == 0, str(out[0][1]))
    # d=1: int_smin^1 s^-3/2 ds = 2/sqrt(smin) - 2 -> unbounded part +2 smin^-1/2 = +2 Lambda_UV
    check('A2 d=1: int_smin^1 s^-3/2 ds = 2/sqrt(smin) - 2 (unbounded part ~ Lambda_UV)',
          sp.simplify(out[1][1] - (2 / sp.sqrt(smin) - 2)) == 0, str(out[1][1]))
    # d=2: int s^-1 ds = -ln smin -> ln term
    check('A2 d=2: int_smin^1 s^-1 ds = -ln(smin) (log term)',
          sp.simplify(out[2][1] + sp.log(smin)) == 0, str(out[2][1]))

    # A3: parity selection on generic graded coefficients
    L0, L1, L2 = sp.symbols('Lambda_0 Lambda_1 Lambda_2')          # values at data
    L0i, L1i, L2i = sp.symbols('Lambda_0p Lambda_1p Lambda_2p')    # values at I*data
    # covariance: C[I data] = -C[data] at each power (s^-1, s^-1/2, ln s)
    eq_cov = [sp.Eq(L0i, -L0), sp.Eq(L1i, -L1), sp.Eq(L2i, -L2)]
    # homogeneity: Lambda_d[I data] = (-1)^d Lambda_d[data]
    eq_hom = [sp.Eq(L0i, L0), sp.Eq(L1i, -L1), sp.Eq(L2i, L2)]
    sol = sp.solve(eq_cov + eq_hom, [L0i, L1i, L2i, L0, L1, L2], dict=True)
    # generic solution: L0 = L2 = 0, L1 free (and I-data values equal)
    generic_ok = any(
        s_.get(L0, 0) == 0 and s_.get(L2, 0) == 0 and s_.get(L1, None) is None
        for s_ in sol) or all(
        sp.simplify(expr.subs({L1: 1})) == 0 for expr in
        [s_.get(L0, L0) for s_ in sol] + [s_.get(L2, L2) for s_ in sol])
    # direct: solve the 6x2 system for (L0, L2)
    solL = sp.solve([L0i - L0, L0i + L0, L2i - L2, L2i + L2], [L0i, L0, L2i, L2], dict=True)
    check('A3 parity selection: covariance + homogeneity force Lambda_0 = Lambda_2 = 0, Lambda_1 free',
          len(solL) == 1 and solL[0][L0] == 0 and solL[0][L2] == 0, str(solL))


# ---------------------------------------------------------------- Check B
# Model M: cross-section = flat cone C_n, metric dr^2 + n^2 r^2 dpsi^2, psi in [0, 2pi),
# uniformizing coordinate w = r e^{i psi} on the n-sheeted branched cover (covering map w -> w^n
# to the base normal plane). Angular momenta m in Z, radial Bessel order |m|/n (the record's
# "branch regular at m=0", appH L2330). Cone heat kernel (Gaussian Hankel transform of the
# Bessel-Fourier modes; normalization fixed by the n=1 flat-kernel check below):
#   K(s; (r,psi), (r',psi')) = (1/(2 pi n)) * (1/(2s)) * e^{-(r^2+r'^2)/(4s)}
#                              * sum_{|m|<=M} e^{i m (psi-psi')} I_{|m|/n}(r r'/(2s)).
# Diagonal: K(s;x,x) = f_n(r^2/(2s)) / (4 pi n s),  f_n(z) = e^{-z} sum_m I_{|m|/n}(z).
# f_1 == 1 exactly (addition theorem), f_n(inf) = n, f_n(0) = 1.

from scipy.special import iv


def cone_kernel(s, r, psi, rp, psip, n, M=None):
    r = np.asarray(r, dtype=float)
    rp = np.asarray(rp, dtype=float)
    psi = np.asarray(psi, dtype=float)
    psip = np.asarray(psip, dtype=float)
    z = r * rp / (2.0 * s)
    shape = np.broadcast_shapes(z.shape, (psi - psip).shape)
    z = np.broadcast_to(z, shape)
    dpsi = np.broadcast_to(psi - psip, shape)
    zmax = float(np.max(z)) if z.size else float(z)
    if M is None:
        M = int(np.ceil(n * zmax * 1.5 + 60.0 * np.sqrt(max(zmax, 1.0)) + 40.0))
    ms = np.arange(-M, M + 1)
    nu = np.abs(ms) / float(n)
    zf = z.ravel()
    rr2 = np.broadcast_to(r, shape).ravel() ** 2 + np.broadcast_to(rp, shape).ravel() ** 2
    pref = np.exp(-rr2 / (4.0 * s))
    vals = pref[None, :] * iv(nu[:, None], zf[None, :])
    phase = np.exp(1j * ms[:, None] * dpsi.ravel()[None, :])
    tot = np.sum(vals * phase, axis=0).real
    return tot.reshape(shape) / (2.0 * np.pi * n * 2.0 * s)


def f_cone(z, n, M=None):
    z = np.asarray(z, dtype=float)
    zmax = float(np.max(z)) if z.size else 1.0
    if M is None:
        M = int(np.ceil(n * zmax * 1.2 + 60.0 * np.sqrt(zmax) + 40.0))
    ms = np.abs(np.arange(-M, M + 1))
    nu = ms / float(n)
    out = np.zeros(z.shape, dtype=float)
    flat_z = np.atleast_1d(z).ravel()
    flat_o = out.ravel()
    for i, zi in enumerate(flat_z):
        flat_o[i] = np.exp(-zi) * np.sum(iv(nu, zi))
    return out


def check_B():
    rng = np.random.default_rng(232)
    # B1a: n=1 reproduces the exact flat 2D Gaussian kernel in polar form
    ok = True
    for s in (0.05, 0.2):
        for _ in range(3):
            r, rp = rng.uniform(0.3, 2.0), rng.uniform(0.3, 2.0)
            dpsi = rng.uniform(-np.pi, np.pi)
            K = cone_kernel(s, r, 0.0, rp, dpsi, n=1, M=200)
            Kex = np.exp(-(r ** 2 + rp ** 2 - 2 * r * rp * np.cos(dpsi)) / (4 * s)) / (4 * np.pi * s)
            ok = ok and abs(K - Kex) < 1e-10 * Kex
    check('B1a n=1 cone kernel = exact flat 2D heat kernel (6 random pts x 2 s)', ok)

    # B1b-i: mode-wise radial semigroup composition. EXACT identity (Weber's
    # second exponential integral; derivation recorded in proposal-r1.md):
    # g_nu(s; x,y) = (1/2s) e^{-(x^2+y^2)/4s} I_nu(xy/2s) obeys
    # int_0^inf dz z g_nu(s; x,z) g_nu(t; z,y) = g_nu(s+t; x,y)  (exponents combine
    # to -(x^2+y^2)/4(s+t); Bessel argument to xy/2(s+t)). Cone orders nu=|m|/n.
    # The original fixed 4001-point trapezoid reached only ~8.5e-7 (grid
    # discretisation of a Gaussian of width ~2/sqrt(p2)); adaptive quad resolves
    # the exact identity to ~1e-13.
    rng2 = np.random.default_rng(233)
    from scipy.integrate import quad
    ok = True
    worst = 0.0
    for nu in (0.0, 0.5, 1.0, 1.5, 2.0):
        s, t = rng2.uniform(0.05, 0.5), rng2.uniform(0.05, 0.5)
        x, y = rng2.uniform(0.3, 1.5), rng2.uniform(0.3, 1.5)
        p2 = (s + t) / (4 * s * t)
        zmax = 12.0 / np.sqrt(p2)

        def f(z, nu=nu, s=s, t=t, x=x, y=y):
            return (np.exp(-(x ** 2 + z ** 2) / (4 * s)) * iv(nu, x * z / (2 * s)) / (2 * s)
                    * np.exp(-(z ** 2 + y ** 2) / (4 * t)) * iv(nu, z * y / (2 * t)) / (2 * t) * z)

        lhs, _ = quad(f, 0.0, zmax, epsabs=0.0, epsrel=1e-12, limit=300)
        st = s + t
        rhs = np.exp(-(x ** 2 + y ** 2) / (4 * st)) * iv(nu, x * y / (2 * st)) / (2 * st)
        rel = abs(lhs - rhs) / abs(rhs)
        worst = max(worst, rel)
        ok = ok and rel < 1e-9
    check('B1b-i mode-wise radial semigroup composition (nu in {0,1/2,1,3/2,2})', ok,
          'worst rel %.2e' % worst)

    # B1c: diagonal kernel is psi-independent and equals f_n/(4 pi n s)
    ok = True
    for n in (2, 3):
        for s in (0.08, 0.3):
            r = 0.7
            vals = [cone_kernel(s, r, p, r, p, n, M=400) for p in (0.0, 1.1, 2.5, 4.0)]
            fd = f_cone(np.array([r * r / (2 * s)]), n, M=400)[0] / (4 * np.pi * n * s)
            ok = ok and max(abs(v - vals[0]) for v in vals) < 1e-9 * abs(vals[0])
            ok = ok and abs(vals[0] - fd) < 1e-8 * abs(fd)
    check('B1c diagonal kernel psi-independent, = f_n(r^2/2s)/(4 pi n s)', ok)

    # B1d: f_1 == 1, f_n(inf) = n, f_n(0) = 1. The f_n(0) sample is z=1e-16,
    # not 1e-8: the model's own small-z structure (verified by B1e) has leading
    # fractional term 2(z/2)^{1/n}/Gamma(1+1/n), which is ~1.6e-8 at z=1e-16
    # for n=2 (next term ~ z^{2/n} = 1e-32, negligible), so the true limit is
    # resolved at the 1e-7 level; at z=1e-8 the term is ~1.6e-4 and a 1e-6
    # test would contradict B1e rather than test the limit.
    f1 = f_cone(np.array([1e-8]), 1)[0]
    f2 = f_cone(np.array([300.0]), 2)[0]
    f3 = f_cone(np.array([300.0]), 3)[0]
    f20 = f_cone(np.array([1e-16]), 2)[0]
    check('B1d f_1 = 1; f_2(300), f_3(300) -> n; f_2(0) = 1 (z=1e-16 sample)',
          abs(f1 - 1) < 1e-9 and abs(f2 - 2) < 5e-3 and abs(f3 - 3) < 5e-3 and abs(f20 - 1) < 1e-7,
          'f1=%.9f f2(300)=%.6f f3(300)=%.6f f2(1e-16)=%.3e' % (f1, f2, f3, f20))

    # B1e: small-z leading fractional term f_n(z) = 1 + 2(z/2)^{1/n}/Gamma(1+1/n) + O(z^{2/n})
    for n in (2, 3):
        z0 = 1e-4
        approx = 1 + 2 * (z0 / 2) ** (1.0 / n) / sp.gamma(1 + 1.0 / n)
        val = f_cone(np.array([z0]), n)[0]
        check('B1e small-z fractional structure, n=%d' % n,
              abs(val - approx) < 0.05 * abs(val - 1) + 2e-3,
              'val %.6f approx %.6f (z^{2/n} next term ~ %.1e)'
              % (val, approx, 2 * (z0 / 2) ** (2.0 / n) / sp.gamma(1 + 2.0 / n)))


# ---------------------------------------------------------------- Check C
# Insertion traces on the model cover (JOURNAL chunk 4, model M). The overall
# sign of ell is irrelevant here (vanishing, parity and scaling are sign-
# invariant). The grading law verified is the one stated at appH L2979: "I
# multiplies a jet of dimension delta by (-1)^delta and a monomial of dimension
# d by (-1)^d, and only odd d survive"; the doubled data eps c-- are I-odd
# (eps o I = -eps) and ell_n - n ell_1 inherits the oddness, so its even-d
# coefficients vanish (Lambda_0 = Lambda_2 = 0; A3 does this symbolically).
# Model level: I acts on the cross-section C_n as the rotation
# psi -> psi + pi/n (lift of the chart inversion; sector k -> k+1), the
# interface rays are psi = k pi/n (k = 0..2n-1), and the alternating profile
# eps_n satisfies eps_n(psi + pi/n) = -eps_n(psi). The insertion trace is
#   T[s](a) = int a(x) K(s;x,x) dmu(x),   dmu = n r dr dpsi,
#   K(s;x,x) = f_n(r^2/2s)/(4 pi n s)    (psi-independent: B1c).
# C1 vanishing: a = eps_n b with b I-invariant (period 2pi/n in psi) gives
#     T[s](a) = 0 for every s (angular mean cancels sector by sector:
#     B_{k+1} = B_k on the sector-aligned grid, even sector count).
# C2 teeth: I-even data and almost-odd data (odd leading mode cos(n psi)
#     plus an even offset) give T != 0 - the C1 vanishing is due to the
#     parity of the data, not to the quadrature.
# C3 graded expansion: monomial jets r^delta e^{-r^2} (m = 0, I-even) give
#     T(s) = A_delta s^-1 + B_delta s^{delta/2} + O(s^{delta/2+1}),
#     A_delta = n Gamma((delta+2)/2)/(8 pi)  (exact flat-region coefficient);
#     B_delta = (2^{delta/2}/(4 pi)) J_delta, J_delta = int_0^inf x^{delta+1}
#     (f_n(x^2) - n) dx  (cross-section integral of the monomial against the
#     cone defect; f_n(z) - n is machine-zero for z >= 30, probed in C3).
# C4 covariance: T[a o I] = T[a] (I isometry: the kernel depends on psi, psi'
#     only through psi - psi'), and for a = eps_n b also a o I = -a pointwise,
#     so T[a o I] = -T[a]; the two together force T[a] = 0 - the trace-level
#     covariance behind the A3 selection (in 4D, proposal-216-r2:
#     ell_n[eps (Ic)--; I bg] = -ell_n[eps c--; bg]; the model background is
#     I-invariant, so the identity reduces to the cross-section statement).


def eps_sector(psi, n):
    """eps_n: +1 on even sectors, -1 on odd; rays at psi = k pi/n, k=0..2n-1."""
    k = np.floor(np.asarray(psi, dtype=float) * n / np.pi).astype(np.int64) % (2 * n)
    return 1.0 - 2.0 * (k % 2)


def psi_grid(n, Ns):
    """Sector-aligned midpoint grid on [0, 2pi): spacing pi/(n Ns), Ns points
    per sector, no node on a ray; invariant under psi -> psi + pi/n mod 2pi,
    so the midpoint rule resolves the eps_n jumps at the rays exactly."""
    return (np.arange(2 * n * Ns) + 0.5) * (np.pi / (n * Ns))


def f_diag_safe(z, n):
    """f_n(z) without overflow for large z: f_n(z) = n to machine precision
    for z >= 30 (probe asserted in C3: |f_n - n| < 1e-14 at z = 30, 45, 64;
    measured decay: -2.5e-10 at z=10, 0 at z>=30 for n=2,3)."""
    z = float(z)
    return float(n) if z >= 30.0 else float(f_cone(np.array([z]), n)[0])


def insertion_trace(s, a, n, rmax=8.0, Npsi=300):
    """T[s](a) = int n r dr dpsi a(r,psi) f_n(r^2/2s)/(4 pi n s), with a(r,psi)
    a callable returning the psi-array. Adaptive radial quad (tip feature at
    scale sqrt(2s) resolved via points; rmax=8 cuts the e^{-r^2}-type tails at
    < e^{-64}); midpoint angular rule on psi_grid."""
    from scipy.integrate import quad
    psi = psi_grid(n, Npsi)
    dw = np.pi / (n * Npsi)
    pts = [p for p in (np.sqrt(2.0 * s) * k for k in (0.5, 1.0, 2.0, 4.0))
           if 0.0 < p < rmax]
    def rad(r):
        # broadcast: a may be psi-independent (scalar) - the angular
        # integral is sum over the grid * dw in both cases
        av = np.broadcast_to(np.asarray(a(r, psi), dtype=float), psi.shape)
        return (n * r * f_diag_safe(r * r / (2.0 * s), n)
                * av.sum() * dw / (4.0 * np.pi * n * s))
    val, _ = quad(rad, 0.0, rmax, points=pts, epsabs=1e-12, epsrel=1e-10, limit=400)
    return val


def check_C():
    rng = np.random.default_rng(232)
    # C0: the sector-aligned grid is invariant under the I-shift psi->psi+pi/n
    # (the vanishing mechanism requires the grid and eps_n to share the rays).
    align_ok = True
    for n in (2, 3):
        g = psi_grid(n, 200)
        align_ok = align_ok and np.allclose(np.sort((g + np.pi / n) % (2 * np.pi)),
                                            g, atol=1e-12)
    check('C0 sector-aligned psi grid invariant under psi -> psi + pi/n (n=2,3)',
          align_ok)

    # C1: vanishing for I-odd alternating data a = eps_n * b, b I-invariant
    # (Fourier modes m = 2kn only, so b(r, psi+pi/n) = b(r, psi)); then
    # a o I = -a and the angular mean cancels sector by sector: T[s](a) = 0
    # for every s. Three random b per n; scale = T[s](|a|) (same code path).
    ok1, worst1 = True, 0.0
    for n in (2, 3):
        for trial in range(3):
            cb = rng.normal(size=5)
            def b(r, psi, n=n, cb=cb):
                return (np.exp(-r * r) * (0.5 + 0.3 * r)
                        * (1.0 + cb[0] * np.cos(2 * n * psi)
                           + cb[1] * np.sin(2 * n * psi)
                           + cb[2] * np.cos(4 * n * psi)
                           + cb[3] * np.sin(6 * n * psi)
                           + cb[4] * r * np.cos(2 * n * psi)))
            a_odd = lambda r, psi, n=n, b=b: eps_sector(psi, n) * b(r, psi)
            a_abs = lambda r, psi, n=n, b=b: np.abs(b(r, psi))
            for s in (0.05, 0.3, 1.0):
                T = insertion_trace(s, a_odd, n)
                scale = insertion_trace(s, a_abs, n)
                rel = abs(T) / scale
                worst1 = max(worst1, rel)
                ok1 = ok1 and rel < 1e-9
    check('C1 I-odd alternating insertions vanish: T[s](eps_n b) = 0 '
          '(n=2,3; 3 random b each; s=0.05,0.3,1)', ok1,
          'worst |T|/T_|a| = %.2e' % worst1)

    # C2a teeth: I-even data (period 2pi/n in psi) give T != 0, and the
    # oscillating modes integrate to zero on the sector-aligned grid exactly,
    # so T[a_even] equals the mean-value trace T[e^{-r^2}(0.7+0.3r)] - the
    # nonzero value is the angular mean, not a quadrature artifact.
    ok2a, worst2a = True, 0.0
    for n in (2, 3):
        def a_even(r, psi, n=n):
            return (np.exp(-r * r) * (0.7 + 0.3 * r)
                    * (1.0 + 0.5 * np.cos(2 * n * psi) + 0.3 * np.sin(4 * n * psi)))
        def a_mean(r, psi):
            return np.exp(-r * r) * (0.7 + 0.3 * r)
        def a_const(r, psi):
            return np.exp(-r * r)
        for s in (0.05, 0.3, 1.0):
            Te = insertion_trace(s, a_even, n)
            Tm = insertion_trace(s, a_mean, n)
            Tc = insertion_trace(s, a_const, n)
            rel = abs(Te - Tm) / abs(Tm)
            worst2a = max(worst2a, rel)
            ok2a = ok2a and rel < 1e-10 and Te > 0.1 * Tc and Tc > 0
    check('C2a I-even insertions nonzero and equal their angular-mean trace '
          '(n=2,3; s=0.05,0.3,1)', ok2a, 'worst |Te-Tmean|/Tmean = %.2e' % worst2a)

    # C2b almost-odd tooth: a = e^{-r^2}(cos(n psi) + 0.2(1+cos(2n psi))) has
    # the I-odd leading mode plus an I-even offset, so it is NOT I-odd, and
    # int dpsi a = 0.4 pi e^{-r^2} = 0.2 int dpsi e^{-r^2} => T = 0.2 T_const;
    # the odd leading mode alone vanishes (C1 mechanism). Same leading
    # oscillation, opposite verdict: the vanishing needs exact I-oddness.
    ok2b, worst2b = True, 0.0
    for n in (2, 3):
        def a_tooth(r, psi, n=n):
            return np.exp(-r * r) * (np.cos(n * psi) + 0.2 * (1.0 + np.cos(2 * n * psi)))
        def a_odd_lead(r, psi, n=n):
            return np.exp(-r * r) * np.cos(n * psi)
        def a_const(r, psi):
            return np.exp(-r * r)
        for s in (0.05, 0.3, 1.0):
            Tt = insertion_trace(s, a_tooth, n)
            To = insertion_trace(s, a_odd_lead, n)
            Tc = insertion_trace(s, a_const, n)
            rel = abs(Tt - 0.2 * Tc) / abs(0.2 * Tc)
            worst2b = max(worst2b, rel, abs(To) / abs(Tc))
            ok2b = ok2b and rel < 1e-9 and abs(To) < 1e-9 * abs(Tc)
    check('C2b almost-odd tooth T = 0.2 T_const, odd leading mode alone = 0 '
          '(n=2,3; s=0.05,0.3,1)', ok2b, 'worst rel %.2e' % worst2b)

    # C3: graded expansion for the monomial jets a = r^delta e^{-r^2} (m = 0,
    # I-even), the delta-grading of appH L2979. Derivation (T = int a K dmu):
    #   T(s) = (1/(2s)) int_0^inf r^{delta+1} e^{-r^2} f_n(r^2/2s) dr
    #        = A_delta/s + 2^{delta/2} s^{delta/2}
    #          int_0^inf x^{delta+1} e^{-2 s x^2} (f_n(x^2) - n) dx,
    #   A_delta = n Gamma((delta+2)/2)/4  [exact: the f_n = n part uses
    #          int_0^inf r^{delta+1} e^{-r^2} dr = Gamma((delta+2)/2)/2],
    #   B_delta = 2^{delta/2} J_delta,  J_delta = int x^{delta+1}
    #          (f_n(x^2)-n) dx,  and  R(s) = T - A/s - B s^{delta/2}
    #          = -2^{delta/2+1} s^{delta/2+1} K_delta + O(s^{delta/2+2}),
    #          K_delta = int x^{delta+3} (f_n(x^2)-n) dx   [e^{-2sx^2} = 1-2sx^2].
    # f_n(z)-n is machine-zero for z >= 30 (asserted below), so J, K are
    # integrated over [0,8] (z <= 64, tail < 1e-14), and the direct T(s) is
    # split at r0 = sqrt(60 s): exact f_cone below, constant n above; the
    # r > 8 tail of e^{-r^2} is < e^{-64}.
    probe_ok = True
    for n in (2, 3):
        for z in (30.0, 45.0, 64.0):
            probe_ok = probe_ok and abs(f_cone(np.array([z]), n)[0] - n) < 1e-14
    check('C3a0 probe |f_n(z)-n| < 1e-14 at z = 30, 45, 64 (n=2,3): cone '
          'diagonal flat to machine precision off the tip', probe_ok)

    from scipy.integrate import quad as _quad

    def Jint(delta, n, pw):
        g = lambda x: x ** (delta + 1 + pw) * (f_diag_safe(x * x, n) - n)
        return _quad(g, 0.0, 8.0, points=[1.0, 2.0, 4.0, 5.5], epsabs=1e-14,
                     epsrel=1e-12, limit=300)[0]

    def c3_trace(s, delta, n):
        r0 = np.sqrt(60.0 * s)
        tip = _quad(lambda r: r ** (delta + 1) * np.exp(-r * r)
                    * f_cone(np.array([r * r / (2.0 * s)]), n)[0],
                    0.0, r0, epsabs=1e-14, epsrel=1e-12, limit=300)[0]
        flat = n * _quad(lambda r: r ** (delta + 1) * np.exp(-r * r),
                         r0, 8.0, epsabs=1e-14, epsrel=1e-12, limit=300)[0]
        return (tip + flat) / (2.0 * s)

    s_grid = (1e-2, 3e-3, 1e-3, 3e-4)
    okA, okB = True, True
    worstA, worstB = 0.0, 0.0
    for n in (2, 3):
        for delta in (0, 1, 2):
            A = n * float(sp.gamma((delta + 2) / 2.0)) / 4.0
            J = Jint(delta, n, 0)
            B = 2.0 ** (delta / 2.0) * J
            okB = okB and abs(B) > 1e-6          # the graded term is present
            Ts = {s: c3_trace(s, delta, n) for s in s_grid}
            for s in s_grid:
                worstA = max(worstA, abs(s * Ts[s] - A) / A)
            sm = s_grid[-1]
            okA = okA and abs(sm * Ts[sm] - A) / A < 1e-3
            qB = {s: (Ts[s] - A / s) / s ** (delta / 2.0) for s in s_grid}
            okB = okB and abs(qB[sm] - B) / abs(B) < 2e-2
            r1 = abs(qB[1e-3] - qB[sm])
            r2 = abs(qB[3e-3] - qB[1e-3])
            okB = okB and r1 < 0.5 * r2 + 1e-16   # O(s) correction, ratio ~2.9
            worstB = max(worstB, abs(qB[sm] - B) / abs(B))
            if '-v' in sys.argv:
                print('   C3 n=%d d=%d A=%.8e J=%.8e B=%.8e qB(3e-4)=%.8e'
                      % (n, delta, A, J, B, qB[sm]))
    check('C3a closed flat-region coefficient A_delta = n Gamma((delta+2)/2)/4: '
          's*T(s) -> A_delta (n=2,3; delta=0,1,2)', okA,
          'worst |sT-A|/A over grid = %.2e' % worstA)
    check('C3b graded coefficient B_delta = 2^{delta/2} J_delta with '
          'J_delta = int x^{delta+1}(f_n(x^2)-n)dx: (T-A/s)/s^{delta/2} -> B_delta, '
          'O(s) convergence (n=2,3; delta=0,1,2)', okB,
          'worst rel at s=3e-4 = %.2e' % worstB)

    # C3c: residual exponent. R(s) = T - A/s - B s^{delta/2} =
    # -2^{delta/2+1} s^{delta/2+1} K_delta + O(s^{delta/2+2}) with
    # K_delta = int x^{delta+3}(f_n(x^2)-n)dx, so q_R = R/s^{delta/2+1}
    # converges to a constant. Resolvable only where |R| >> the 1e-12
    # quadrature noise floor after the A/s cancellation: delta 0,1 at
    # s = 1e-3, 3e-4; delta 2 at the larger s = 1e-2, 3e-3 (there R ~ s^3
    # sits below the floor at 3e-4).
    okR, worstR = True, 0.0
    pairs = {0: (1e-3, 3e-4), 1: (1e-3, 3e-4), 2: (1e-2, 3e-3)}
    for n in (2, 3):
        for delta in (0, 1, 2):
            A = n * float(sp.gamma((delta + 2) / 2.0)) / 4.0
            B = 2.0 ** (delta / 2.0) * Jint(delta, n, 0)
            s1, s2 = pairs[delta]
            qR = {}
            K = Jint(delta, n, 2)
            for s in (s1, s2):
                T = c3_trace(s, delta, n)
                R = T - A / s - B * s ** (delta / 2.0)
                # resolvability: R at least 10x the 1e-12 quad noise
                # floor of T after the A/s cancellation
                okR = okR and abs(R) > 1e-11 * abs(T)
                qR[s] = R / s ** (delta / 2.0 + 1.0)
            rel = abs(qR[s1] - qR[s2]) / abs(qR[s2])
            # closed-form limit: qR -> -2^{delta/2+1} K_delta, O(s)-close
            relK = abs(qR[s2] + 2.0 ** (delta / 2.0 + 1.0) * K) / abs(qR[s2])
            okR = okR and relK < 5e-2
            worstR = max(worstR, rel)
            okR = okR and rel < 0.1
            if '-v' in sys.argv:
                print('   C3c n=%d d=%d qR(%.0e)=%.6e qR(%.0e)=%.6e rel %.2e'
                      ' -2^(d/2+1)K=%.6e relK %.2e'
                      % (n, delta, s1, qR[s1], s2, qR[s2], rel,
                         -2.0 ** (delta / 2.0 + 1.0) * K, relK))
    check('C3c residual exponent: R/s^{delta/2+1} -> -2^{delta/2+1}K_delta, '
          'K_delta = int x^{delta+3}(f_n(x^2)-n)dx, resolvable at the listed s '
          '(delta=0,1: 1e-3,3e-4; delta=2: 1e-2,3e-3; n=2,3)', okR,
          'worst |dqR|/|qR| = %.2e' % worstR)

    # C4a: isometry covariance. I is a rotation of the cross-section and the
    # kernel depends on (psi, psi') only through psi - psi', so
    # T[a o I] = T[a] for arbitrary data; verified for generic (not
    # symmetry-respecting) data, sector-aligned grid (C0) makes the shift a
    # relabeling of the angular nodes.
    ok4a, worst4a = True, 0.0
    for n in (2, 3):
        for trial in range(2):
            cg = rng.normal(size=3)
            def a_gen(r, psi, cg=cg):
                return (np.exp(-r * r) * (0.5 + r)
                        * (1.0 + cg[0] * np.cos(3 * psi + 0.7)
                           + cg[1] * np.sin(5 * psi) + cg[2] * np.cos(psi)))
            def a_genI(r, psi, n=n, cg=cg):
                return a_gen(r, psi + np.pi / n)
            for s in (0.05, 0.3):
                T1 = insertion_trace(s, a_gen, n)
                T2 = insertion_trace(s, a_genI, n)
                scale = insertion_trace(s, lambda r, psi, ag=a_gen: np.abs(ag(r, psi)), n)
                rel = abs(T2 - T1) / scale
                worst4a = max(worst4a, rel)
                ok4a = ok4a and rel < 1e-9
    check('C4a isometry covariance T[a o I] = T[a] for generic data '
          '(n=2,3; 2 random trials; s=0.05,0.3)', ok4a,
          'worst |T[a o I]-T[a]|/T_|a| = %.2e' % worst4a)

    # C4b: for a = eps_n b with b I-invariant, the trace-level covariance
    # identity behind the A3 parity selection (4D form, proposal-216-r2:
    # ell_n[eps (Ic)--; I bg] = -ell_n[eps c--; bg]; the model background is
    # I-invariant, so it reduces to the cross-section statement):
    # (1) a o I = -a pointwise (asserted at random points);
    # (2) T[a o I] = -T[a] by linearity;
    # (3) T[a o I] = T[a] by the C4a isometry.
    # (2)+(3) force T[a] = 0; all three are verified at one 1e-9 scale.
    ok4b, worst4b = True, 0.0
    for n in (2, 3):
        for trial in range(2):
            cb = rng.normal(size=4)
            def b_inv(r, psi, n=n, cb=cb):
                return (np.exp(-r * r) * (0.6 + 0.4 * r)
                        * (1.0 + cb[0] * np.cos(2 * n * psi)
                           + cb[1] * np.sin(4 * n * psi)
                           + cb[2] * (r + 0.5) * np.cos(6 * n * psi)
                           + cb[3] * r * r))
            def a_odd(r, psi, n=n, b_inv=b_inv):
                return eps_sector(psi, n) * b_inv(r, psi)
            def a_oddI(r, psi, n=n, b_inv=b_inv):
                return eps_sector(psi + np.pi / n, n) * b_inv(r, psi + np.pi / n)
            rr = rng.uniform(0.2, 3.0, size=7)
            pp = rng.uniform(0.0, 2.0 * np.pi, size=7)
            pw = bool(np.allclose(a_oddI(rr, pp), -a_odd(rr, pp), atol=1e-14))
            for s in (0.05, 0.3):
                T1 = insertion_trace(s, a_odd, n)
                T2 = insertion_trace(s, a_oddI, n)
                scale = insertion_trace(s, lambda r, psi, bi=b_inv: np.abs(bi(r, psi)), n)
                rel = max(abs(T1) / scale, abs(T2 + T1) / scale, abs(T2 - T1) / scale)
                worst4b = max(worst4b, rel)
                ok4b = ok4b and pw and rel < 1e-9
    check('C4b eps_n-odd data: a o I = -a pointwise, T[a o I] = -T[a] (linearity) '
          'and T[a o I] = T[a] (isometry) => T[a] = 0 (n=2,3; 2 trials; s=0.05,0.3)',
          ok4b, 'worst rel = %.2e' % worst4b)


if __name__ == '__main__':
    check_A()
    check_B()
    check_C()
    print('VERIFY232-R1 A+B+C: %d/%d' % (len(PASS), len(PASS) + len(FAIL)))
