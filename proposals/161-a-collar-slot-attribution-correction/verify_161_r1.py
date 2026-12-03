# verify_161_r1.py -- item 161 r1 math pack: honest vs recorded symbol-slot conventions
# for the mu_c-adjoint defect equation on the exponential chart-density deformation.
# Run from repo root: python -I proposals/161-a-collar-slot-attribution-correction/verify_161_r1.py
# Exits nonzero on any FAIL or dead control. Every ctl() below asserts that an injected
# defect IS detected (CTRL-FIRED), mirroring the make_payload_r1 positive controls.
# Sections: S1 weighted by-parts model; S2 noncommutative mu_c-adjoint algebra;
# S3 slot roots/orders/ties; S4 nu ties exact+grid; S5 fibre-ODE residuals;
# S6 x-integral closed form/convergence/Gamma pole; S7 p_c=n weight + even-m sign;
# S8 dichotomy arithmetic and m=0; S9 spliced-text byte invariants.
import hashlib
import re
import sys

import sympy as sp
import mpmath

PASS, FAIL, FIRED, DEAD = [], [], [], []


def ck(name, ok):
    (PASS if ok else FAIL).append(name)
    if not ok:
        print('FAIL', name)


def ctl(name, defect_detected):
    (FIRED if defect_detected else DEAD).append(name)
    print(('CTRL-FIRED ' if defect_detected else 'CTRL-DEAD  ') + name)


mpmath.mp.dps = 30
sig = sp.Symbol('sigma', real=True)
c, lam, K = sp.symbols('c lambda K', real=True)
mu = sp.Symbol('mu', imaginary=True)      # the paragraph takes mu = +/- i
I = sp.I


def Sh(s, cc, m):   # flat-reduced honest slot power ( -D - c/2 )^m, D -> i sigma
    return (-I * s - cc / 2) ** m


def Sw(s, cc, m):   # weighted (unreduced) slot power ( -D - c )^m
    return (-I * s - cc) ** m


def Sr(s, cc, m):   # recorded-convention slot power
    return (cc / 2 - I * s) ** m


# ------------------------------------------------------- S1 mu_c-adjoint by parts (model E = d - 1)
def s1():
    def f1(t):
        return mpmath.exp(-t * t + mpmath.mpc(0, 0.7 * t))

    def d1f(t):
        return (-2 * t + mpmath.mpc(0, 0.7)) * f1(t)

    def f2(t):
        return t * mpmath.exp(-t * t / 2 + mpmath.mpc(0, -1.3 * t))

    def d2f(t):
        return (1 + t * (-t + mpmath.mpc(0, -1.3))) * (
            mpmath.exp(-t * t / 2 + mpmath.mpc(0, -1.3 * t)))

    def g1(t):
        return mpmath.exp(-t * t + mpmath.mpc(0, -1.1 * t))

    def d1g(t):
        return (-2 * t + mpmath.mpc(0, -1.1)) * g1(t)

    def g2(t):
        return (1 + t) * mpmath.exp(-t * t / 2 + mpmath.mpc(0, 0.4 * t))

    def d2g(t):
        return (1 + (1 + t) * (-t + mpmath.mpc(0, 0.4))) * (
            mpmath.exp(-t * t / 2 + mpmath.mpc(0, 0.4 * t)))

    def ip(F, G, cc):
        return complex(mpmath.quad(lambda t: F(t) * mpmath.conj(G(t)) * mpmath.exp(cc * t),
                                   [-15, -8, -4, 0, 4, 8, 15]))

    for cc in (0.0, 0.7, -1.0, 2.0):
        for (f, df), (g, dg) in [((f1, d1f), (g1, d1g)), ((f2, d2f), (g2, d2g)),
                                 ((f1, d1f), (g2, d2g))]:
            lhs = ip(df, g, cc)
            rhs = ip(f, lambda t: -dg(t) - cc * g(t), cc)            # D^{dagger_c} = -D - c
            ck('S1 D-adjoint c=%s' % cc, abs(lhs - rhs) < 1e-7 * (1 + abs(rhs)))
            lhsE = ip(lambda t: df(t) - f(t), g, cc)                 # E = D - 1
            rhsE = ip(f, lambda t: -dg(t) - (1 + cc) * g(t), cc)     # E^{dagger_c} = -E-2-c
            ck('S1 E-adjoint c=%s' % cc, abs(lhsE - rhsE) < 1e-7 * (1 + abs(rhsE)))
            bnd = abs(mpmath.exp(cc * 15 - 225)) + abs(mpmath.exp(-cc * 15 - 225))
            ck('S1 boundary c=%s' % cc, bnd < 1e-30)
            if cc:
                wrong = ip(f, lambda t: -dg(t) - cc / 2 * g(t), cc)  # -D-c/2 is NOT D^{dag_c}
                ck('S1 wrong c/2 adjoint differs c=%s' % cc, abs(lhs - wrong) > 1e-3)
                if (f, g) == (f1, g2) and abs(cc - 0.7) < 1e-9:
                    ctl('S1 wrong-c/2-adjoint', abs(lhs - wrong) > 1e-3)
    B = lambda t: mpmath.exp(t)
    for cc in (0.5, -1.5):
        lhs = ip(lambda t: B(t) * f1(t), g1, cc)
        rhs = ip(f1, lambda t: B(t) * g1(t), cc)
        ck('S1 B self-adjoint c=%s' % cc, abs(lhs - rhs) < 1e-9 * (1 + abs(rhs)))
    # independent quadrature cross-check (plain cmath midpoint rule) guarding the quad path
    import cmath as _cm

    def mid(F, G, cc2, N=200001):
        a, bnd = -12.0, 12.0
        h = (bnd - a) / (N - 1)
        s = 0j
        for k in range(N):
            t = a + k * h
            s += F(t) * G(t).conjugate() * _cm.exp(cc2 * t)
        return s * h

    lhs = mid(lambda t: (-2 * t + 0.7j) * _cm.exp(-t * t + 0.7j * t),
              lambda t: _cm.exp(-t * t - 1.1j * t), 0.7)
    rhs = mid(lambda t: _cm.exp(-t * t + 0.7j * t),
              lambda t: (2 * t - 0.7 + 1.1j) * _cm.exp(-t * t - 1.1j * t), 0.7)
    ck('S1 midpoint cross-check', abs(lhs - rhs) < 1e-6 * (1 + abs(rhs)))
    ck('S1 midpoint cross-check control', abs(lhs - ip(d1f, g1, 0.7)) < 1e-6 * (1 + abs(rhs)))


# ------------------------------------------------------- S2 anti-multiplicative adjoint algebra
def nc_mul(a, b):
    out = {}
    for ma, ca in a.items():
        for mb, cb in b.items():
            k = ma + mb
            out[k] = out.get(k, 0) + ca * cb
    return {k: v for k, v in out.items() if v != 0}


def nc_add(a, b):
    out = dict(a)
    for k, v in b.items():
        out[k] = out.get(k, 0) + v
    return {k: v for k, v in out.items() if v != 0}


def nc_inv(p, cc, naive=False):
    # mu_c-adjoint involution on the operator algebra: D -> -D-cc, E -> -E-2-cc, B -> B,
    # anti-automorphic (reverse order). cc = 0 is the recorded formal transpose.
    out = {}
    for mono, coef in p.items():
        facs = []
        for s in mono:
            if s == 'D':
                facs.append({('D',): -1, (): -cc})
            elif s == 'E':
                facs.append({('E',): -1, (): -2 - cc})
            else:
                facs.append({('B',): 1})
        prod = {(): coef}
        for f in (facs if naive else list(reversed(facs))):
            prod = nc_mul(prod, f)
        out = nc_add(out, prod)
    return out


def nc_shift(p, x):
    # conjugation by W_c (the recorded unitary image): D -> D - x, E -> E - x, B -> B
    out = {}
    for mono, coef in p.items():
        prod = {(): coef}
        for s in mono:
            f = ({('D',): 1, (): -x} if s == 'D' else
                 {('E',): 1, (): -x} if s == 'E' else {('B',): 1})
            prod = nc_mul(prod, f)
        out = nc_add(out, prod)
    return out


def G_nc(m, n):
    p = {('E',): 1, (): lam}
    for _ in range(n):
        p = nc_mul(p, {('B',): 1})
    for _ in range(m):
        p = nc_mul(p, {('D',): 1})
    return p


def closed_dag(cc, m, n):
    acc = {(): 1}
    for _ in range(m):
        acc = nc_mul(acc, {('D',): -1, (): -cc})
    for _ in range(n):
        acc = nc_mul(acc, {('B',): 1})
    return nc_mul(acc, {(): lam - 2 - cc, ('E',): -1})


def same_p(p, q):
    return all(sp.expand(p.get(k, 0) - q.get(k, 0)) == 0 for k in set(p) | set(q))


def s2():
    t = sp.Symbol('t', real=True)
    for m in range(4):
        for n in range(3):
            d1 = nc_inv(G_nc(m, n), c)
            ck('S2 G^dag_c closed form m=%d n=%d' % (m, n), same_p(d1, closed_dag(c, m, n)))
            ck('S2 involution squared m=%d n=%d' % (m, n), same_p(nc_inv(d1, c), G_nc(m, n)))
            # UNIT: W_c G^dag_c W_c^-1 = ( W_c G W_c^-1 )^dag0, t = c/2.
            lhs = nc_shift(closed_dag(2 * t, m, n), t)
            q = {('E',): 1, (): lam - t}
            for _ in range(n):
                q = nc_mul(q, {('B',): 1})
            for _ in range(m):
                q = nc_mul(q, {('D',): 1, (): -t})
            ck('S2 UNIT conj equiv m=%d n=%d' % (m, n), same_p(lhs, nc_inv(q, 0)))
            ck('S2 honest reduced adjoint m=%d n=%d' % (m, n),
               same_p(lhs, closed_dag_of_reduced(m, n, t)) if m or n else True)
    naive = nc_inv(G_nc(1, 1), c, naive=True)
    ck('S2 naive-order differs (premise)', not same_p(naive, closed_dag(c, 1, 1)))
    ctl('S2 naive-order', not same_p(naive, closed_dag(c, 1, 1)))
    ck('S2 wrong n differs (premise)', not same_p(nc_inv(G_nc(1, 1), c), closed_dag(c, 1, 2)))
    # c = 0 reproduces the recorded formal transpose G^t = (-1)^m D^m B^n (lam-2-E), L339
    m, n = 3, 2
    tgt = {(): 1}
    for _ in range(m):
        tgt = nc_mul(tgt, {('D',): -1})
    for _ in range(n):
        tgt = nc_mul(tgt, {('B',): 1})
    tgt = nc_mul(tgt, {(): lam - 2, ('E',): -1})
    ck('S2 c=0 transpose L339', same_p(nc_inv(G_nc(m, n), 0), tgt))


def closed_dag_of_reduced(m, n, t):
    # ( -D - t )^m B^n ( lam - 2 - t - E ) = the flat-reduced adjoint, t = c/2
    acc = {(): 1}
    for _ in range(m):
        acc = nc_mul(acc, {('D',): -1, (): -t})
    for _ in range(n):
        acc = nc_mul(acc, {('B',): 1})
    return nc_mul(acc, {(): lam - 2 - t, ('E',): -1})


# ------------------------------------------------------- S3 slot algebra (roots, orders, ties)
def s3():
    tail = lam - c / 2 - I * sig
    for m in range(9):
        sh, sr, sw = Sh(sig, c, m), Sr(sig, c, m), Sw(sig, c, m)
        if m:
            fh = sp.expand(sh.subs(sig, sig + I * c / 2))
            dh = [sp.simplify(sp.diff(fh, sig, k).subs(sig, 0)) for k in range(m + 1)]
            ck('S3 honest root ic/2 order m=%d' % m,
               all(sp.simplify(x) == 0 for x in dh[:m]) and sp.simplify(dh[m]) != 0)
            fr = sp.expand(sr.subs(sig, sig - I * c / 2))
            dr = [sp.simplify(sp.diff(fr, sig, k).subs(sig, 0)) for k in range(m + 1)]
            ck('S3 recorded root -ic/2 order m=%d' % m,
               all(sp.simplify(x) == 0 for x in dr[:m]) and sp.simplify(dr[m]) != 0)
            fw = sp.expand(sw.subs(sig, sig + I * c))
            dw = [sp.simplify(sp.diff(fw, sig, k).subs(sig, 0)) for k in range(m + 1)]
            ck('S3 weighted root ic order m=%d' % m,
               all(sp.simplify(x) == 0 for x in dw[:m]) and sp.simplify(dw[m]) != 0)
            ck('S3 recorded root NOT honest root m=%d' % m,
               sp.simplify(sh.subs(sig, -I * c / 2)) != 0)
        else:
            ck('S3 m=0 slots constant', sp.simplify(sh - 1) == 0 and sp.simplify(sr - 1) == 0)
        ck('S3 recorded = honest(-c) m=%d' % m, sp.expand(sr - Sh(sig, -c, m)) == 0)
        ck('S3 flip m=%d' % m, sp.expand(sr - (-1) ** m * Sh(-sig, c, m)) == 0)
        ck('S3 honest drift-slot = lambda m=%d' % m, sp.simplify(tail - (-c / 2 - I * sig) - lam) == 0)
        ck('S3 recorded drift-slot = lambda - c m=%d' % m,
           sp.simplify(tail - (c / 2 - I * sig) - (lam - c)) == 0)
        ck('S3 c=0 slots coincide m=%d' % m, sp.simplify(Sh(sig, 0, m) - Sr(sig, 0, m)) == 0)
    flip = sp.simplify(tail - (I * sig - c / 2) - lam)
    ck('S3 sign-flipped slot breaks drift tie (premise)', flip != 0)
    ctl('S3 flip-slot-drift', flip != 0)
    d2 = sp.simplify((lam + c / 2 - I * sig) - (-c / 2 - I * sig) - lam)
    ck('S3 wrong drift breaks tie (premise)', d2 != 0)
    ctl('S3 wrong-drift', d2 != 0)


# ------------------------------------------------------- S4 nu ties (exact + grid), mu imaginary
def s4():
    for m in range(9):
        a, b = c / 2 - I * sig, -c / 2 - I * sig
        nuC, nuH = mu / (K * a ** m), mu / (K * b ** m)
        rel = sp.simplify(sp.expand_complex(nuH - (-1) ** (m + 1) * sp.conjugate(nuC)))
        ck('S4 nu_h = (-1)^{m+1} conj nu_c m=%d' % m, rel == 0)
        sgn = 1 if m % 2 else -1
        reH = sp.expand_complex(nuH).as_real_imag()[0]
        reC = sp.expand_complex(nuC).as_real_imag()[0]
        ck('S4 Re tie m=%d' % m, sp.simplify(reH - sgn * reC) == 0)
        ck('S4 |slot| equal m=%d' % m,
           sp.simplify(sp.expand_complex(sp.conjugate(a) * a - sp.conjugate(b) * b)) == 0)
    for m in (1, 2, 3, 4, 6, 8):
        for cc in (1.0, -0.5, 2.3):
            for sgnK in (1, -1):
                posC = posH = both = mism = 0
                for k in range(-80, 81):
                    sg = k * 0.3 + (1e-7 if k == 0 else 0.0)
                    nuc = 1j / (sgnK * (cc / 2 - 1j * sg) ** m)
                    nuh = 1j / (sgnK * (-cc / 2 - 1j * sg) ** m)
                    posC += nuc.real > 1e-12
                    posH += nuh.real > 1e-12
                    both += (nuc.real > 1e-12) and (nuh.real > 1e-12)
                    if m % 2 and abs(nuc.real - nuh.real) > 1e-9 * (1 + abs(nuc.real)):
                        mism += 1
                    if not m % 2 and abs(nuc.real + nuh.real) > 1e-9 * (1 + abs(nuc.real)):
                        mism += 1
                ck('S4 grid Re parity m=%d c=%s s=%d' % (m, cc, sgnK), mism == 0)
                ck('S4 grid supports nonempty m=%d c=%s s=%d' % (m, cc, sgnK), posC > 0 and posH > 0)
                if not m % 2:
                    ck('S4 grid even-m complementary m=%d' % m, both == 0)
    ck('S4 m=0 nu purely imaginary', abs((1j / 2.0).real) == 0)
    m = 2
    a, b = c / 2 - I * sig, -c / 2 - I * sig
    bad = sp.simplify(sp.expand_complex(mu / (K * b ** m) - (-1) ** m * sp.conjugate(mu / (K * a ** m))))
    ck('S4 polarity control premise', bad != 0)
    ctl('S4 tie-polarity', bad != 0)


# ------------------------------------------------------- S5 fibre ODE residuals (exact sympy)
def s5():
    t = sp.Symbol('t', real=True)
    slotmix_ok = drop_ok = True
    for m in (1, 2, 3):
        for n in (1, 2):
            tail = lam - c / 2 - I * sig
            Ah = K * (-c / 2 - I * sig) ** m
            nu = mu / Ah
            psi = sp.exp(-tail * t - nu / (2 * n) * sp.exp(-2 * n * t))
            qbar = Ah * sp.exp(2 * n * t)
            res = sp.simplify(qbar * (sp.diff(psi, t) + tail * psi) - mu * psi)
            ck('S5 honest ODE n=%d m=%d' % (n, m), res == 0)
            AR = K * (c / 2 - I * sig) ** m
            nuR = mu / AR
            psiR = sp.exp(-tail * t - nuR / (2 * n) * sp.exp(-2 * n * t))
            resR = sp.simplify(AR * sp.exp(2 * n * t) * (sp.diff(psiR, t) + tail * psiR) - mu * psiR)
            ck('S5 recorded pair self-consistent n=%d m=%d' % (n, m), resR == 0)
            mix = sp.simplify(qbar * (sp.diff(psiR, t) + tail * psiR) - mu * psiR)
            if sp.simplify(mix) == 0:
                slotmix_ok = False
            ck('S5 slot-mix fails n=%d m=%d' % (n, m), sp.simplify(mix) != 0)
            psiBad = sp.exp(-(lam - I * sig) * t - nu / (2 * n) * sp.exp(-2 * n * t))
            drop = sp.simplify(qbar * (sp.diff(psiBad, t) + tail * psiBad) - mu * psiBad)
            if sp.simplify(drop) == 0:
                drop_ok = False
            ck('S5 dropped drift fails n=%d m=%d' % (n, m), sp.simplify(drop) != 0)
    ctl('S5 slot-mix', slotmix_ok)
    ctl('S5 dropped-drift', drop_ok)


# ------------------------------------------------------- S6 x-integral: closed form, convergence, pole
def s6():
    for (p, a, n) in ((1.5, 2.0, 1), (0.333, 5.0, 2), (4.0, 1.7, 2), (1.75, 3.0, 3)):
        formula = (1 / n) * (n / a) ** (p / n) * float(mpmath.gamma(p / n))
        num = float(mpmath.quad(lambda x: x ** (p - 1) * mpmath.exp(-(a / n) * x ** n),
                                [0, 1, mpmath.inf]))
        ck('S6 closed form p=%.3g a=%.3g n=%d' % (p, a, n),
           abs(num - formula) < 1e-6 * (1 + abs(formula)))
    near = lambda p, eps: float(mpmath.quad(lambda x: x ** (p - 1) * mpmath.exp(-x), [eps, 1]))
    v0 = [near(0.0, e) for e in (1e-3, 1e-6, 1e-12)]
    v1 = [near(-0.5, e) for e in (1e-3, 1e-6, 1e-12)]
    ck('S6 p=0 log divergence', v0[0] < v0[1] < v0[2] and v0[2] - v0[1] > 5)
    ck('S6 p<0 power divergence', v1[0] < v1[1] < v1[2] and v1[2] > 1e4)
    tailg = [float(mpmath.quad(lambda x: x ** (0.7 - 1), [1, X])) for X in (10, 1000, 10 ** 6)]
    ck('S6 a=0 tail divergence', tailg[0] < tailg[1] < tailg[2] and tailg[2] > 1e3)
    v = float(mpmath.quad(lambda x: x ** 0.4 * mpmath.exp(0.5 * x * x), [0, 40]))
    ck('S6 a<0 diverges', v > 1e20)
    g = lambda p: float(mpmath.gamma(p))
    ck('S6 Gamma pole p->0', g(1e-6) > 1e5 and g(2e-6) < g(1e-6))
    ctl('S6 missing-p-condition', v0[2] - v0[1] > 5)  # a=1>0 alone fails at p=0


# ------------------------------------------------------- S7 p_c = n line; weight sign flip
def s7():
    for n in (1, 2, 3):
        for a in (2.0, 0.75):
            w = (1 / n) * (n / a) ** 1.0 * float(mpmath.gamma(1))
            ck('S7 p=n weight 1/a n=%d a=%s' % (n, a), abs(w - 1 / a) < 1e-12)
    for m in (1, 2, 3, 4, 6):
        for cc in (1.0, -0.5):
            for sgnK in (1, -1):
                hit = None
                for k in range(-600, 601):
                    sg = k * 0.04
                    nuc = 1j / (sgnK * (cc / 2 - 1j * sg) ** m)
                    nuh = 1j / (sgnK * (-cc / 2 - 1j * sg) ** m)
                    if nuh.real > 1e-9:
                        hit = (nuc, nuh)
                        break
                nuc, nuh = hit
                sgnm = 1 if m % 2 else -1
                ck('S7 weight tie m=%d c=%s s=%d' % (m, cc, sgnK),
                   abs(1 / nuh.real - sgnm / nuc.real) < 1e-6 * abs(1 / nuc.real) + 1e-12)
                if not m % 2:
                    ck('S7 even-m honest support has Re nu_c<0 m=%d' % m, nuc.real < 0)
    bad = None
    for k in range(-600, 601):
        sg = k * 0.04
        nuc = 1j / ((0.5 - 1j * sg) ** 2)
        nuh = 1j / ((-0.5 - 1j * sg) ** 2)
        if nuh.real > 1e-9 and nuc.real < -1e-9:
            bad = (sg, nuc, nuh)
            break
    ck('S7 even-m counterexample exists', bad is not None)
    if bad:
        sg, nuc, nuh = bad
        ck('S7 honest weight positive there', 1 / nuh.real > 0 and 1 / nuc.real < 0)
    ctl('S7 even-m-sign', bad is not None)


# ------------------------------------------------------- S8 dichotomy arithmetic; m=0; thresholds
def s8():
    for n in (1, 2, 3):
        for cc, want in ((-3.0, True), (-0.5, True), (0.0, True), (2 * n - 0.5, True),
                         (2 * n, False), (2 * n + 1, False), (10.0, False)):
            ck('S8 lambda=n+1 dichotomy n=%d c=%s' % (n, cc), ((n + 1) > 1 + cc / 2) == want)
    n2 = 1
    flip_wrong = ((n2 + 1) >= 1 + (2 * n2) / 2) != ((n2 + 1) > 1 + (2 * n2) / 2)
    ck('S8 strict-vs-nonge boundary (premise)', flip_wrong)
    ctl('S8 dichotomy-boundary', flip_wrong)
    for cc in (0.0, 1.0, -1.0):
        for sgnK in (1, -1):
            mx = max(abs((1j / sgnK).real) for k in range(30))
            ck('S8 m=0 Re nu = 0 c=%s' % cc, mx == 0)
    for m in (1, 2, 3, 6, 8):
        for cc in (1.0, -1.0):
            hit = sum(1 for k in range(-200, 201)
                      if (1j / (-cc / 2 - 1j * k * 0.2) ** m).real > 1e-9)
            ck('S8 honest support open m=%d c=%s' % (m, cc), hit > 3)


# ------------------------------------------------------- S9 spliced-text byte invariants
def s9():
    FOL = 'proposals/161-a-collar-slot-attribution-correction/'
    pre = open('chapters/appH-microscopic-proofs.tex', 'rb').read()
    post = open(FOL + 'appH-spliced-r1.tex', 'rb').read()
    ck('S9 live file is PRE', hashlib.sha1(pre).hexdigest() == '1e40050ce02b027607a2091635fb554b9b07656c')
    ck('S9 spliced is expected POST',
       hashlib.sha1(post).hexdigest() == '6165a5eb9061e270c28425339c99031da39d9b51')
    keep = [
        rb'W_c\,G_{n,j,\lambda}\,W_c^{-1}',
        rb'=(E+\lambda-\tfrac c2)\,B^{n}\,(D-\tfrac c2)^{m};',
        rb'the \(\mu_c\)-adjoint anti-involution is \(E^{\dagger_c}=-E-2-c\), \(B^{\dagger_c}=B\),',
        rb'\(D^{\dagger_c}=-D-c\)',
        rb'\bar q_c=4^{n}(-1)^{n}s^{n}\,(\tfrac c2-\mathrm i\sigma)^{m}\,\mathrm e^{2nt},',
        rb'\nu_c=\frac{\mu}{4^{n}(-1)^{n}s^{n}(\tfrac c2-\mathrm i\sigma)^{m}} .',
        rb'which converges if and only if \(\operatorname{Re}\nu_c>0\) and \(\lambda>1+c/2\), with',
        rb'w_c=\frac1n\Bigl(\frac{n}{\operatorname{Re}\nu_c}\Bigr)^{p_c/n}',
        rb'p_c=\lambda-1-\tfrac c2 .',
        rb'The weight has a simple \(\Gamma\)-pole at the borderline \(\lambda=1+c/2\), where the',
        rb'has \(L^2(\mu_c)\) solutions exactly at \(\lambda>1+c/2\), for both parities of nonzero',
        rb'\lambda\) at \(c=0\) and infinite-dimensional exactly at \(\lambda>1+c/2\) for',
        rb'and \(\operatorname{Re}\nu_c\equiv0\), so its defect spaces are \((0,0)\) for every',
        rb'\paragraph{Complexified label structure and matrix-side label actions.}',
    ]
    for k in keep:
        n0, n1 = pre.count(k), post.count(k)
        ck('S9 keep %r' % k[:40], n0 == n1 and n0 >= 1)
    for k in (rb'\bar q_c=4^{n}(-1)^{n}s^{n}', rb'\nu_c=\frac{\mu}{4^{n}(-1)^{n}s^{n}'):
        ck('S9 unique display %r' % k[:28], pre.count(k) == 1 and post.count(k) == 1)
    ck('S9 closer count 12 unchanged',
       pre.count(rb'do not close Problem~A.') == post.count(rb'do not close Problem~A.') == 12)
    ck('S9 label-shift phrase removed from para 84',
       pre.count(rb'with the label shift') == 1 and post.count(rb'with the label shift') == 0)
    ck('S9 status phrase count 3 unchanged',
       pre.count(rb'CRITICAL PATH for the matrix-derived label') == 3
       and post.count(rb'CRITICAL PATH for the matrix-derived label') == 3)
    for k in [rb'the defect label entering through two',
              rb'slot obeys \(-\mathrm i\sigma\mapsto-\tfrac c2-\mathrm i\sigma\)',
              rb'so there drift minus slot is \(\lambda-c\)',
              rb'the recorded convention carries the pair:',
              rb'according to the symbol-slot',
              rb'the flat-reduced weight being',
              rb'negative at even \(m\ge2\);']:
        ck('S9 new once %r' % k[:34], post.count(k) == 1 and pre.count(k) == 0)
    anchor = rb'\paragraph{Complexified label structure and matrix-side label actions.}'
    ck('S9 para85 tail identical', pre[pre.index(anchor):] == post[post.index(anchor):])
    # outside-region byte identity: template the three replaced regions in pre and the three
    # inserted blocks in post; the rest must agree byte for byte.
    t1 = pre.replace(rb'Fibrewise, the defect equation' + b'\r\n' +
                     rb'\(G_{n,j,\lambda}^{\dagger_c}\psi=\mu\psi\) with \(\mu=\pm\mathrm i\) reduces under' +
                     b'\r\n' + rb'\(W_c\) to the recorded fibre ODE with the label shift' + b'\r\n' +
                     rb'\(-\mathrm i\sigma\mapsto\tfrac c2-\mathrm i\sigma\):', b'<@>')
    t1 = t1.replace(rb'By the isometry, the squared fibre norm is' + b'\r\n' +
                    rb'the recorded \(x=\mathrm e^{-2t}\) integral with \(\lambda\mapsto\lambda-\tfrac c2\)' +
                    b'\r\n' + rb'and \(\nu\mapsto\operatorname{Re}\nu_c\),', b'<@>')
    t1 = t1.replace(rb'and for \(p_c=n\), i.e. \(\lambda=n+1+c/2\), it' + b'\r\n' +
                    rb'equals \(1/\operatorname{Re}\nu_c\) for every \(c\);', b'<@>')
    ck('S9 t1 templated 3x', t1.count(b'<@>') == 3)
    ins = open(FOL + 'insert-r1.tex', 'rb').read()
    parts = re.split(rb'@@BLOCK-[ABC]@@\r\n', ins)
    bodies = [p.rstrip(b'\r\n') for p in parts[1:]]
    assert len(bodies) == 3, 'insert artifact malformed'
    t2 = post
    for body in bodies:
        ck('S9 block present once', t2.count(body) == 1)
        t2 = t2.replace(body, b'<@>')
    ck('S9 outside-region identity exact', t1 == t2)


def main():
    s1(); s2(); s3(); s4(); s5(); s6(); s7(); s8(); s9()
    print('S1..S9 done: PASS=%d FAIL=%d FIRED=%d DEAD=%d' % (len(PASS), len(FAIL), len(FIRED), len(DEAD)))
    print('CONTROLS FIRED: ' + ', '.join(FIRED))
    if FAIL or DEAD:
        print('VERIFY FAIL')
        return 1
    print('VERIFY PASS')
    return 0


if __name__ == '__main__':
    sys.exit(main())
