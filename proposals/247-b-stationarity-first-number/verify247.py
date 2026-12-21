# -*- coding: utf-8 -*-
"""
Item 247 verification script (proposal 247-b-stationarity-first-number, round 1).

All checks are exact rational / symbolic identities in sympy.  Notation:

  Theta       4x4 real antisymmetric bivector, block class Theta^{12}=theta_1, Theta^{34}=theta_2
  K           K^{mu nu} = eta_{ab} Theta^{a mu} Theta^{b nu}          (appH L5759, eta = delta)
  G           G = K^{-1}                                              (appH L5759)
  rho         rho = 1/|Pf Theta|                                      (appH L5759)
  omega       omega = Theta^{-1}
  eps         bookkeeping parameter; appH L3159 is a FIRST ORDER statement, so every
              profile below carries one eps and the checks read the eps^1 coefficient
  t           r^2 = (x^1)^2 + (x^2)^2
  a,b,c       profiles of the counted ansatz of appH L2278-2282
  A,B_3,B_4   profiles of the rotation-invariant varpi ansatz of appH L3153

Checks
  C1  Poisson-limit dictionary: K, G, rho, sqrt(det G) = rho^2, area density (Theta^{34})^{-2}.
  C2  Fixed-volume identity  Tr(G^{-1} delta G) = 4 delta(ln rho), for a GENERAL antisymmetric
      delta(Theta), through the chain G = (Theta^T eta Theta)^{-1}.
  C3  appH L3159: delta rho = 0 <=> theta_1 delta omega_12 + theta_2 delta omega_34 = 0, at first
      order on the rotation-invariant ansatz, via delta ln rho = -1/2 Tr(omega delta Theta).
  C4  The microscopic constant relative rescaling profile r = (-theta_2/(2 theta_1), 0, 0, x^3)
      of appH L3225 has delta rho = 0 at first order and induced delta G proportional to
      diag(1, 1, -theta_1^2/theta_2^2, -theta_1^2/theta_2^2).
  C5  Counted ansatz: ordinary trace 2a + t b + 2c vanishes under c = -a - (t/2) b (item-246
      claim reproduced); the G-trace, i.e. the fixed-G-volume-density condition, is
      theta_1^2 (2a + t b) + 2 theta_2^2 c = 0; the two conditions differ by
      (theta_1^2 - theta_2^2)(2a + t b) on the constrained family.
  C6  Transversality 2 (a + t b)' + b = 0 has general solution a = -t B - Int(B/2) + C, b = B.
  C7  The fixed-volume constant mode is (C, 0, -(theta_1^2/theta_2^2) C) and that, not (C,0,-C),
      is the relative-rescaling direction, for every theta_1 theta_2 != 0.
  C8  Conditional lemma (hypothesis NOT supplied by the manuscript): if the replica deformation
      representing a metric variation is B = -A_1 (delta G) A_1, the relation forced by
      G_n = A_n^{-1}, then Tr(G_1 B) = -Tr(G^{-1} delta G), so delta rho = 0 is exactly
      Tr(G_1 B) = 0 and the response reduces to Tr(G_1 B G_1 P).
  C9  Dependency check on the item-246 criterion: Y = 2 G_1 P G_1 - G_1 = lambda I on
      P = (1/2) A_1 (I + lambda A_1).

Every check carries an injected positive control: the same code path is run on a deliberately
perturbed input that MUST fail, so a vacuous check cannot pass silently.  C8c uses the
deterministic off-slice probe delta G = A_1, for which Tr(A_1 delta G) = Tr(A_1^2) != 0.

Run:  python -I verify247.py
Exit status 0 iff every check and every positive control behaves as asserted.
"""

import random
import sys
import sympy as sp

x1, x2, x3, x4, t = sp.symbols('x1 x2 x3 x4 t', real=True)
th1, th2 = sp.symbols('theta1 theta2', nonzero=True)
Cst, C0, eps = sp.symbols('C C0 epsilon', real=True)
lam = sp.symbols('lambda', real=True)

RESULTS = []


def record(name, ok, detail=''):
    RESULTS.append((name, bool(ok), detail))
    print(('PASS ' if ok else 'FAIL ') + name + (('  | ' + detail) if detail else ''))


def must_fail(name, fn):
    """Positive control: fn() must raise or return a false value."""
    try:
        v = fn()
    except Exception:
        record('CTRL ' + name, True, 'control fired (exception)')
        return
    record('CTRL ' + name, not v, 'control fired (returned %r)' % (v,))


def block_Theta(t1, t2):
    T = sp.zeros(4, 4)
    T[0, 1] = t1
    T[1, 0] = -t1
    T[2, 3] = t2
    T[3, 2] = -t2
    return T


def Pf(T):
    return T[0, 1] * T[2, 3] - T[0, 2] * T[1, 3] + T[0, 3] * T[1, 2]


def K_of(T, eta):
    return T.T * eta * T


# ---------------------------------------------------------------- C1
def c1():
    eta = sp.eye(4)
    T = block_Theta(th1, th2)
    K = K_of(T, eta)
    G = K.inv()
    ok_K = sp.simplify(K - sp.diag(th1**2, th1**2, th2**2, th2**2)) == sp.zeros(4, 4)
    ok_G = sp.simplify(G - sp.diag(th1**-2, th1**-2, th2**-2, th2**-2)) == sp.zeros(4, 4)
    rho = 1 / sp.Abs(Pf(T))
    ok_rho = sp.simplify(sp.sqrt(sp.Abs(G.det())) - rho**2) == 0
    ok_area = (sp.simplify(K[2, 2] - th2**2) == 0 and sp.simplify(K[3, 3] - th2**2) == 0
               and sp.simplify(G[2, 2] - th2**-2) == 0)
    record('C1 Poisson-limit dictionary (K, G, rho, sqrt G = rho^2, area density)',
           ok_K and ok_G and ok_rho and ok_area,
           'K = diag(th1^2,th1^2,th2^2,th2^2); sqrt det G = (th1 th2)^-2 = rho^2')
    must_fail('C1 one-power drift in G',
              lambda: sp.simplify(G - sp.diag(th1**-3, th1**-2, th2**-2, th2**-2)) == sp.zeros(4, 4))


# ---------------------------------------------------------------- C2
def c2():
    eta = sp.eye(4)
    T = block_Theta(th1, th2)
    G = K_of(T, eta).inv()
    w = T.inv()
    dsym = sp.Matrix(4, 4, lambda i, j: sp.Symbol('d%d%d' % (i, j)))
    dT = dsym - dsym.T                       # general antisymmetric delta(Theta)
    dK = dT.T * eta * T + T.T * eta * dT     # delta(Theta^T eta Theta)
    dG = -G * dK * G
    lhs = sp.trace(G.inv() * dG)
    drho = -sp.Rational(1, 2) * sp.trace(w * dT)      # delta ln rho
    ok = sp.simplify(lhs - 4 * drho) == 0
    record('C2 fixed-volume identity Tr(G^{-1} delta G) = 4 delta ln rho (general delta Theta)', ok,
           'linear in the 6 independent components of delta Theta')
    must_fail('C2 ordinary trace in place of the G-trace',
              lambda: sp.simplify(sp.trace(dG) - 4 * drho) == 0)
    must_fail('C2 constant 4 replaced by 1',
              lambda: sp.simplify(lhs - drho) == 0)
    must_fail('C2 sign flip',
              lambda: sp.simplify(lhs + 4 * drho) == 0)


# ---------------------------------------------------------------- C3
def c3():
    A = sp.Function('A')(t, x3, x4)
    B3 = sp.Function('B3')(t, x3, x4)
    B4 = sp.Function('B4')(t, x3, x4)
    p12 = 2 * sp.diff(t**2 * A, t)                   # appH L3157, unit profile
    p34 = sp.diff(B4, x3) - sp.diff(B3, x4)          # appH L3157, unit profile
    w = sp.zeros(4, 4)
    w[0, 1] = -1 / th1 + eps * p12
    w[1, 0] = 1 / th1 - eps * p12
    w[2, 3] = -1 / th2 + eps * p34
    w[3, 2] = 1 / th2 - eps * p34
    T = w.inv()
    T0 = block_Theta(th1, th2)
    dT = T - T0
    drho = -sp.Rational(1, 2) * sp.trace(T0.inv() * dT)     # delta ln rho, exact in eps
    d1 = sp.simplify(sp.diff(drho, eps).subs(eps, 0))       # first order
    ok = sp.simplify(d1 + (th1 * p12 + th2 * p34)) == 0
    record('C3 delta rho = 0 <=> theta_1 delta omega_12 + theta_2 delta omega_34 = 0 (first order)',
           ok, 'd(delta ln rho)/d eps at eps=0 equals -(theta_1 p12 + theta_2 p34)')
    must_fail('C3 sign of the theta_2 term',
              lambda: sp.simplify(d1 + (th1 * p12 - th2 * p34)) == 0)
    must_fail('C3 missing factor theta_1',
              lambda: sp.simplify(d1 + (p12 + th2 * p34)) == 0)
    must_fail('C3 second order must not vanish',
              lambda: sp.simplify(sp.diff(drho, eps, 2).subs(eps, 0)) == 0)


# ---------------------------------------------------------------- C4
def rescaling_direction():
    """(dg1, dg2): induced delta G of the microscopic constant relative rescaling, order eps."""
    A = -th2 / (2 * th1)
    th1e = 1 / (1 / th1 - eps * 2 * A)          # Theta^{12} of the perturbed omega
    th2e = 1 / (1 / th2 - eps * 1)              # Theta^{34}
    dth1 = sp.simplify(sp.diff(th1e, eps).subs(eps, 0))
    dth2 = sp.simplify(sp.diff(th2e, eps).subs(eps, 0))
    g1, g2 = th1**-2, th2**-2
    dg1 = sp.simplify(-2 * g1 * dth1 / th1)     # g_i = theta_i^{-2}, dg_i = -2 g_i dth_i/th_i
    dg2 = sp.simplify(-2 * g2 * dth2 / th2)
    return dg1, dg2, dth1, dth2


def c4():
    dg1, dg2, dth1, dth2 = rescaling_direction()
    A = -th2 / (2 * th1)
    ok_drho = sp.simplify(th1 * (2 * A) + th2 * 1) == 0            # appH L3159 condition
    ok_rescale = sp.simplify(dth1 / th1 + dth2 / th2) == 0         # equal and opposite
    ok_ratio = sp.simplify(dg2 / dg1 + th1**2 / th2**2) == 0
    ok_vals = (sp.simplify(dth1 / th1 + th2) == 0 and sp.simplify(dth2 / th2 - th2) == 0)
    record('C4 profile r: delta rho = 0, d(varpi) constant, delta G ~ (1,1,-th1^2/th2^2)',
           ok_drho and ok_rescale and ok_ratio and ok_vals,
           'd th1/th1 = -th2, d th2/th2 = +th2 (per unit eps), dg2/dg1 = -th1^2/th2^2')
    must_fail('C4 isotropic-only identification (C,0,-C)',
              lambda: sp.simplify(dg2 / dg1 + 1) == 0)
    return dg1, dg2


# ---------------------------------------------------------------- C5
def c5():
    p, q = sp.symbols('p q', nonnegative=True)      # p = (x^1)^2, q = (x^2)^2, t = p + q
    A_, B_, C_ = sp.symbols('a b c', cls=sp.Symbol)
    dG = sp.zeros(4, 4)
    dG[0, 0] = A_ + B_ * p
    dG[1, 1] = A_ + B_ * q
    dG[0, 1] = dG[1, 0] = B_ * sp.sqrt(p * q)
    dG[2, 2] = dG[3, 3] = C_
    ordinary_t = sp.expand(dG.trace()).subs({p: t - q})
    ok_ord_id = sp.simplify(ordinary_t.subs(C_, -A_ - t * B_ / 2)) == 0
    record('C5a counted ansatz: ordinary trace vanishes under c = -a - (t/2) b', ok_ord_id,
           'item-246 claim reproduced: 2a + t b + 2c = 0 identically in a, b')
    must_fail('C5a without the constraint',
              lambda: sp.simplify(ordinary_t.subs(C_, 0)) == 0)

    Kinv = sp.diag(th1**2, th1**2, th2**2, th2**2)          # G^{-1} = K
    gtrace = sp.expand(sp.trace(Kinv * dG)).subs({p: t - q})
    target = th1**2 * (2 * A_ + t * B_) + 2 * th2**2 * C_
    ok_gtrace = sp.simplify(gtrace - target) == 0
    record('C5b G-trace of the same ansatz = theta_1^2 (2a + t b) + 2 theta_2^2 c', ok_gtrace,
           'by C2 this is exactly the delta rho = 0 condition')
    diff = sp.simplify(gtrace - ordinary_t)
    diff_constr = sp.simplify(diff.subs(C_, -A_ - t * B_ / 2))
    ok_form = sp.simplify(diff_constr - (th1**2 - th2**2) * (2 * A_ + t * B_)) == 0
    record('C5c the two conditions differ by (theta_1^2 - theta_2^2)(2a + t b) on the family',
           ok_form, 'difference vanishes identically iff theta_1^2 = theta_2^2')
    sep = sp.simplify(diff_constr.subs({th1: 1, th2: 2}))
    record('C5d teeth: (theta_1,theta_2) = (1,2) separates them', sep != 0,
           'difference on the constrained family = %s' % sep)


# ---------------------------------------------------------------- C6
def c6():
    u = sp.Function('u')(t)
    a_sol = -t * u - sp.Integral(u / 2, t) + C0
    b_sol = u
    res = sp.simplify(2 * sp.diff(a_sol + t * b_sol, t) + b_sol)
    record('C6 transversality 2(a+tb)\'+b = 0 solved by a = -tB - Int(B/2) + C, b = B', res == 0,
           'item-246 general solution reproduced (d/dt of the integral term is B/2)')
    must_fail('C6 wrong sign on the integral',
              lambda: sp.simplify(2 * sp.diff(-t * u + sp.Integral(u / 2, t) + b_sol, t) + b_sol) == 0)
    ok_cm = sp.simplify(2 * sp.diff(C0 + t * 0, t) + 0) == 0
    record('C6b constant mode (a,b) = (C,0) solves transversality', ok_cm)
    must_fail('C6b non-constant probe', lambda: sp.simplify(2 * sp.diff(t, t) + 0) == 0)


# ---------------------------------------------------------------- C7
def c7():
    csym = sp.Symbol('c')
    Cmode = sp.solve(th1**2 * (2 * Cst) + 2 * th2**2 * csym, csym)[0]
    ok = sp.simplify(Cmode + Cst * th1**2 / th2**2) == 0
    record('C7 fixed-volume constant mode is (C, 0, -(theta_1^2/theta_2^2) C)', ok,
           'reduces to (C,0,-C) exactly when theta_1^2 = theta_2^2')
    dg1, dg2 = c4()
    v_micro = sp.Matrix([dg1, dg2])                 # direction of the microscopic rescaling
    v_count = sp.Matrix([1, Cmode.subs(Cst, 1)])    # direction (1, -theta_1^2/th2^2) of the family
    v_wrong = sp.Matrix([1, sp.Integer(-1)])        # the item-246 constant mode (C, 0, -C)
    cross = sp.simplify(v_micro[0] * v_count[1] - v_micro[1] * v_count[0])
    record('C7b the two constant-mode directions are proportional for all (theta_1,theta_2)',
           cross == 0,
           'cross of (dg1,dg2) with (1,-theta_1^2/th2^2) = %s' % cross)
    cross2 = sp.simplify(v_micro[0] * v_wrong[1] - v_micro[1] * v_wrong[0])
    ok_tooth = sp.simplify(cross2.subs({th1: 1, th2: 2})) != 0
    record('C7c teeth: (C,0,-C) is not the rescaling direction at (theta_1,theta_2) = (1,2)',
           ok_tooth, 'cross = %s' % sp.simplify(cross2.subs({th1: 1, th2: 2})))
    must_fail('C7 isotropic collapse', lambda: cross2 == 0)


# ---------------------------------------------------------------- C8
def c8():
    """Conditional lemma: cyclicity + response reduction, exact rational arithmetic."""
    random.seed(247)
    ok_cyc = True
    ok_red = True
    ok_off = True
    n_slice = 0
    for trial in range(6):
        A1 = sp.zeros(4, 4)
        for i in range(4):
            A1[i, i] = sp.Rational(random.randint(1, 9), 2)
            for j in range(i + 1, 4):
                v = sp.Rational(random.randint(-9, 9), 2)
                A1[i, j] = A1[j, i] = v
        if A1.det() == 0:
            ok_cyc = ok_red = ok_off = False
            break
        dG = sp.zeros(4, 4)
        for i in range(4):
            for j in range(i, 4):
                v = sp.Rational(random.randint(-9, 9), 3)
                dG[i, j] = dG[j, i] = v
        tr0 = sp.trace(A1 * dG)
        dGf = dG - tr0 / sp.trace(A1 * A1) * A1       # projection onto Tr(A_1 delta G) = 0
        P = sp.zeros(4, 4)
        for i in range(4):
            for j in range(i, 4):
                v = sp.Rational(random.randint(-9, 9), 5)
                P[i, j] = P[j, i] = v
        G1 = A1.inv()
        for dGx, on_slice in ((dG, False), (dGf, True)):
            B = -A1 * dGx * A1
            lhs = sp.trace(G1 * B)
            if lhs != -sp.trace(A1 * dGx):
                ok_cyc = False
            core = sp.trace(G1 * B * G1 * P)
            resp = core - sp.Rational(1, 2) * lhs
            if on_slice:
                n_slice += 1
                if lhs != 0 or resp != core:
                    ok_red = False
            elif tr0 != 0 and resp == core:
                ok_off = False
        # deterministic off-slice probe: delta G = A_1 gives Tr(A_1 delta G) = Tr(A_1^2) != 0
        Bt = -A1 * A1 * A1
        lhst = sp.trace(G1 * Bt)
        coret = sp.trace(G1 * Bt * G1 * P)
        if lhst == 0 or coret - sp.Rational(1, 2) * lhst == coret:
            ok_off = False
    record('C8 Tr(G_1 B) = -Tr(G^{-1} delta G) under B = -A_1 deltaG A_1 (exact rational, 6 trials)',
           ok_cyc, 'cyclicity; with A_1 = G^{-1} the fixed-volume condition is Tr(G_1 B) = 0')
    record('C8b on the fixed-volume slice the response equals Tr(G_1 B G_1 P) (%d slice trials)'
           % n_slice, ok_red, 'the contact term -1/2 Tr(G_1 B) is the density term')
    record('C8c teeth: off the slice the two differ (random + deterministic probe)', ok_off,
           'off-slice resp - Tr(G_1 B G_1 P) = -1/2 Tr(G_1 B) != 0')

    al1, al2 = sp.symbols('alpha1 alpha2', nonzero=True)
    A1b = sp.diag(al1, al1, al2, al2)
    G1b = A1b.inv()
    dgb = sp.Matrix(4, 4, lambda i, j: sp.Symbol('g%d%d' % (i, j)))
    dgb = dgb + dgb.T
    Bb = -A1b * dgb * A1b
    ok_sym = sp.simplify(sp.trace(G1b * Bb) + sp.trace(A1b * dgb)) == 0
    record('C8d same cyclicity identity, symbolic block-diagonal A_1', ok_sym)
    must_fail('C8 sign flip', lambda: sp.simplify(sp.trace(G1b * Bb) - sp.trace(A1b * dgb)) == 0)


# ---------------------------------------------------------------- C9
def c9():
    n = 4
    A1 = sp.Matrix(n, n, lambda i, j: sp.Symbol('A%d%d' % (i, j)))
    Ai = A1.inv()
    Pfam = sp.Rational(1, 2) * A1 * (sp.eye(n) + lam * A1)
    Yfam = sp.simplify(2 * Ai * Pfam * Ai - Ai - lam * sp.eye(n))
    record('C9 Y = lambda I on P = (1/2) A_1 (I + lambda A_1)', Yfam == sp.zeros(n, n),
           'item-246 criterion reproduced for n = 4 in exact rational arithmetic')
    Pbad = sp.Rational(1, 2) * A1 * (sp.eye(n) + lam * A1**2)
    Ybad = sp.simplify(2 * Ai * Pbad * Ai - Ai - lam * sp.eye(n))
    record('C9b teeth: P = (1/2) A_1 (I + lambda A_1^2) does not give a scalar Y',
           Ybad != sp.zeros(n, n))


def main():
    c1(); c2(); c3(); c4(); c5(); c6(); c7(); c8(); c9()
    n_fail = sum(1 for _, ok, _ in RESULTS if not ok)
    n_ctrl = sum(1 for nm, _, _ in RESULTS if nm.startswith('CTRL'))
    print('')
    print('checks: %d   positive controls: %d   failures: %d' % (len(RESULTS), n_ctrl, n_fail))
    return 1 if n_fail else 0


if __name__ == '__main__':
    sys.exit(main())