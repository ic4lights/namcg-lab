"""Item 148 r1, check E: n-dependence of a Gaussian edge sector, the holonomy contact, and the comparator table.
Run from the repo root:
    python proposals/148-b-h8-relational-edge-sector/edge_bookkeeping_r1.py
E1  Edge integral with the central flux q fixed on all sheets and spread over the angle 2 pi n:
    Z(n) = int d^N q exp(-q.K.q/(2n)) = det(2 pi n K^-1)^(1/2).  W(n) = ln Z(n) - n ln Z(1) is analytic at n=1,
    and S = (1 - n d_n) W |_{n=1} = ln Z(1) - N/2 (exact, sympy; random positive K, N = 1..6).
E2  Measure: K -> cK shifts S by -(N/2) ln c, i.e. by a multiple of the number of edge modes (exact).
E3  Holonomy contact: R(n) = C(n,a) - n C(1,0) with C(n,a) = B2(a)/(2n) - n/12, a = alpha|1-n|.  The one-sided
    derivatives at n=1 differ by alpha (non-analytic); per component c = -R'(1), so the doublet J = +-1 gets
    -alpha on n<1 and +alpha on n>1 (the -alpha_v sigma of the integrated text).
E4  Comparator table, exact fractions, N_s = 0..12, n_D = 0..4, alpha = 1, edge multiplicity m:
      c_A = (N_s+2)/6 + n_D/3 (fixed state, antiperiodic Dirac);  N_tot = N_s + 2 - 4 n_D;  kappa_X = 1 - n_D/2;
      c_T = N_tot/6 - 4 kappa_X;  c_T^ext = N_tot/6 - 2 kappa_X;  c_W(r) = N_tot/6 + kappa_X r.
    With m = 1: c_A - m - c_T = 3 - n_D;  c_A - m - c_T^ext = 1;  c_A - m - c_W(r) = n_D - 1 - kappa_X r.
CTRL-E1 a field-type weight (exp(-n q.K.q/2), the per-sheet Shannon form) gives the opposite n-dependent sign.
CTRL-E3 at alpha = 0 the one-sided derivatives agree (the non-analyticity test has teeth).
CTRL-E4 no multiplicity m independent of n_D zeroes the on-class gap at two different n_D; m = 2 zeroes the
        dressed gap for all content (the modulus-2 contact of the integrated text).
"""
import random
from fractions import Fraction as Fr
import sympy as sp

random.seed(1480)
ok = True


def report(name, cond):
    global ok
    print('%-70s %s' % (name, 'PASS' if cond else 'FAIL'))
    ok = ok and bool(cond)


n, c = sp.symbols('n c', positive=True)
# ---- E1, E2
for N in range(1, 7):
    M = sp.Matrix(N, N, lambda i, j: sp.Rational(random.randint(-3, 3), random.randint(1, 3)))
    K = M * M.T + sp.eye(N)
    lnZ = lambda nn, KK: sp.Rational(1, 2) * sp.log(sp.det(2 * sp.pi * nn * KK.inv()))
    W = lnZ(n, K) - n * lnZ(1, K)
    S = sp.simplify((W - n * sp.diff(W, n)).subs(n, 1))
    report('E1 N=%d  S = lnZ(1) - N/2' % N, sp.simplify(S - (lnZ(1, K) - sp.Rational(N, 2))) == 0)
    report('E1 N=%d  W analytic at n=1 (W is ln of a power of n)' % N,
           sp.simplify(sp.diff(W, n, 2) + sp.Rational(N, 2) / n ** 2) == 0)
    Wc = lnZ(n, c * K) - n * lnZ(1, c * K)
    Sc = sp.simplify((Wc - n * sp.diff(Wc, n)).subs(n, 1))
    report('E2 N=%d  K -> cK shifts S by -(N/2) ln c' % N, sp.simplify(sp.expand_log(Sc - S + sp.Rational(N, 2) * sp.log(c), force=True)) == 0)
    # CTRL-E1: per-sheet field weight exp(-n qKq/2): n-dependent part has the opposite sign
    Wf = sp.Rational(1, 2) * sp.log(sp.det(2 * sp.pi / n * K.inv())) - n * lnZ(1, K)
    Sf = sp.simplify((Wf - n * sp.diff(Wf, n)).subs(n, 1))
    fired = sp.simplify(Sf - (lnZ(1, K) + sp.Rational(N, 2))) == 0
    print('CTRL-%s E1 N=%d field-type weight gives lnZ(1) + N/2' % ('FIRED' if fired else 'DEAD', N))
    ok = ok and fired

# ---- E3 holonomy contact
al = sp.symbols('alpha', nonnegative=True)
B2 = lambda a: a ** 2 - a + sp.Rational(1, 6)
C = lambda nn, a: B2(a) / (2 * nn) - nn / 12
for alpha in (sp.Rational(1), sp.Rational(1, 2), sp.Rational(3, 2)):
    Rl = C(n, alpha * (1 - n)) - n * C(1, 0)      # n < 1
    Rr = C(n, alpha * (n - 1)) - n * C(1, 0)      # n > 1
    dl = sp.diff(Rl, n).subs(n, 1)
    dr = sp.diff(Rr, n).subs(n, 1)
    report('E3 alpha=%s  per-component c: n<1 %s, n>1 %s; jump = alpha' % (alpha, -dl, -dr),
           sp.simplify((-dl) - (sp.Rational(1, 6) - alpha / 2)) == 0 and sp.simplify((-dr) - (sp.Rational(1, 6) + alpha / 2)) == 0)
    report('E3 alpha=%s  doublet shift of c: -alpha (n<1), +alpha (n>1)' % alpha,
           2 * (-dl - sp.Rational(1, 6)) == -alpha and 2 * (-dr - sp.Rational(1, 6)) == alpha)
dl0 = sp.diff(C(n, 0 * (1 - n)) - n * C(1, 0), n).subs(n, 1)
dr0 = sp.diff(C(n, 0 * (n - 1)) - n * C(1, 0), n).subs(n, 1)
jump1 = sp.diff(C(n, 1 - n) - C(n, n - 1), n).subs(n, 1)
fired = (dl0 == dr0) and (-dl0 == sp.Rational(1, 6)) and jump1 != 0
print('CTRL-%s E3 alpha=0: one-sided values agree (1/6 per component)' % ('FIRED' if fired else 'DEAD'))
ok = ok and fired

# ---- E4 comparator table
allok = True
for Ns in range(0, 13):
    for nD in range(0, 5):
        cA = Fr(Ns + 2, 6) + Fr(nD, 3)
        Ntot = Ns + 2 - 4 * nD
        kX = 1 - Fr(nD, 2)
        cT = Fr(Ntot, 6) - 4 * kX
        cTe = Fr(Ntot, 6) - 2 * kX
        if cA != Fr(Ntot, 6) + nD or cA - cT != 4 - nD or cA - cTe != 2:
            allok = False
        m = 1
        if cA - m - cT != 3 - nD or cA - m - cTe != 1:
            allok = False
        for r in (0, -1, -2, -4, Fr(1, 3)):
            cW = Fr(Ntot, 6) + kX * r
            if cA - m - cW != nD - 1 - kX * r:
                allok = False
        if nD == 0 and cA - m - (Fr(Ntot, 6) + kX * (-1)) != 0:
            allok = False
report('E4 table: gaps 3-n_D, 1, n_D-1-kappa_X r (N_s 0..12, n_D 0..4, 5 r)', allok)
# CTRL-E4
fired_a = not any(all((Fr(Ns + 2, 6) + Fr(nD, 3) - m) - (Fr(Ns + 2 - 4 * nD, 6) - 4 * (1 - Fr(nD, 2))) == 0
                      for nD in (0, 1)) for m in range(-6, 7) for Ns in range(0, 13))
fired_b = all((Fr(Ns + 2, 6) + Fr(nD, 3) - 2) - (Fr(Ns + 2 - 4 * nD, 6) - 2 * (1 - Fr(nD, 2))) == 0
              for Ns in range(0, 13) for nD in range(0, 5))
print('CTRL-%s E4 no n_D-independent m zeroes the on-class gap at n_D = 0 and 1' % ('FIRED' if fired_a else 'DEAD'))
print('CTRL-%s E4 m = 2 zeroes the dressed gap for every content' % ('FIRED' if fired_b else 'DEAD'))
ok = ok and fired_a and fired_b
print('ALL PASS' if ok else 'SOME FAIL')
