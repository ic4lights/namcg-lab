"""Item 148 r1, check L (answer to adversary B-1): order at which a regular potential / fibre connection enters
the relative heat trace on a cone.  Run from the repo root:
    python proposals/148-b-h8-relational-edge-sector/locality_cone_r1.py
Exact image sums on the orbifold cones C/Z_N (n = 1/N), N = 2..7; the 4D statement is this 2D constant times
A_Sigma/(4 pi s) for the product with Sigma (so 2D order s^0 = 4D order Lambda^2, 2D order s^1 = 4D log order).
L1  no perturbation: relative constant = (N^2-1)/(12N) = (1/12)(1/n-n) at n=1/N             (exact, sympy)
L2  smooth potential V0*exp(-r^2/L^2): first-order shift is O(s); its s^1 coefficient is -V0*(1/12)(1/n-n)
    (i.e. -tr E times the flat-cone factor), and the s^0 constant is unchanged             (exact series)
L3  so(2) doublet (charges +-e) in a uniform field b: the relative constant is (1/12)(1/n-n) + O(b^2 s^2);
    no O(s) term (no endomorphism; the terms linear in b cancel between the images k, N-k and between the
    two charges)                                                                            (exact series)
CTRL-1 potential concentrated at the tip (L^2 = c s, fixed integral lambda): s^0 constant shifts (contact)
CTRL-2 (N >= 3) one image k=1 of one charge has a nonzero O(s b) term (imaginary); it cancels only in the
       sums, so the O(s) check of L3 is not vacuous.  For N = 2 the k=1 image has sin(theta) = 0 and the
       control does not apply (skipped, reported as SKIP)
"""
import sympy as sp

s, V0, L, b, c, lam = sp.symbols('s V0 L b c lam', positive=True)
ok = True


def report(name, cond):
    global ok
    print('%-62s %s' % (name, 'PASS' if cond else 'FAIL'))
    ok = ok and bool(cond)


for N in range(2, 8):
    n = sp.Rational(1, N)
    flat = sp.Rational(1, 12) * (1 / n - n)
    sk = [sp.sin(sp.pi * k / N) ** 2 for k in range(1, N)]
    # L1: (1/N) sum_k int_plane d^2x (4 pi s)^-1 exp(-r^2 sin^2_k / s) = (1/N) sum_k 1/(4 sin^2_k)
    I0 = sp.nsimplify(sp.simplify(sum(sp.Rational(1, 4) / x for x in sk) / N))
    report('L1 N=%d relative constant = (1/12)(1/n-n)' % N, sp.simplify(I0 - flat) == 0)
    # L2: first order in V = V0 exp(-r^2/L^2): -s (1/N) sum_k 2 pi int r dr V (4 pi s)^-1 exp(-r^2 sin^2_k/s)
    dV = -s * sum(V0 / (4 * N * (x + s / L ** 2)) for x in sk)
    ser = sp.series(dV, s, 0, 3).removeO()
    c0 = sp.simplify(ser.coeff(s, 0))
    c1 = sp.simplify(ser.coeff(s, 1))
    report('L2 N=%d potential: no s^0 shift' % N, c0 == 0)
    report('L2 N=%d potential: s^1 coeff = -V0*(1/12)(1/n-n)' % N, sp.simplify(c1 + V0 * flat) == 0)
    # CTRL-1: concentrated potential, V0 = lam/(pi L^2), L^2 = c s  -> s-independent shift
    dV_tip = (dV.subs(V0, lam / (sp.pi * L ** 2))).subs(L, sp.sqrt(c * s))
    dV_tip = sp.simplify(dV_tip)
    fired = sp.simplify(sp.diff(dV_tip, s)) == 0 and sp.simplify(dV_tip) != 0
    print('CTRL-%s 1 N=%d tip-concentrated potential gives an s^0 (contact) shift' % ('FIRED' if fired else 'DEAD', N))
    ok = ok and fired
    # L3: Landau doublet. Image term (1/N) 2 pi int r dr K(x, R_k x), Mehler kernel; per charge sign e=+-1
    tot = 0
    single_k1 = None
    for k in range(1, N):
        th = 2 * sp.pi * k / N
        for e in (1, -1):
            be = e * b
            term = (1 / sp.Integer(N)) * 1 / (4 * (sp.cosh(be * s) * sp.sin(th / 2) ** 2
                                                 - sp.I / 2 * sp.sinh(be * s) * sp.sin(th)))
            tot += term / 2          # per component (average over the doublet)
            if k == 1 and e == 1:
                single_k1 = term
    ser3 = sp.series(tot, s, 0, 3).removeO()
    report('L3 N=%d doublet: s^0 = (1/12)(1/n-n)' % N, sp.simplify(ser3.coeff(s, 0) - flat) == 0)
    report('L3 N=%d doublet: no O(s) term' % N, sp.simplify(ser3.coeff(s, 1)) == 0)
    report('L3 N=%d doublet: O(s^2) term nonzero (b^2 enters there)' % N, sp.simplify(ser3.coeff(s, 2)) != 0)
    if N < 3:
        print('CTRL-SKIP 2 N=2 (sin(theta_1) = 0, control not applicable)')
        continue
    sk1 = sp.series(single_k1, s, 0, 2).removeO().coeff(s, 1)
    fired = sp.simplify(sk1) != 0
    print('CTRL-%s 2 N=%d single image k=1 has an O(s b) term' % ('FIRED' if fired else 'DEAD', N))
    ok = ok and fired

print('ALL PASS' if ok else 'SOME FAIL')
