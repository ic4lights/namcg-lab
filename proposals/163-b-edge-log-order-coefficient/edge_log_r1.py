# edge_log_r1.py -- proposal 163 round 1, math verification part 1 (of 2).
#
# Sections:
#  S0  recorded definitions: N_tot = N_s + 2 - 4 n_D, kappa_X = 1 - n_D/2.
#  S1  the free Gauss-law edge integral with the charge fixed on all sheets and
#      spread over the angle 2 pi n: Z(n) = n^{N_Sigma/2} Z(1) exactly, entropy
#      ln Z(1) - N_Sigma/2 (the recorded formula); teeth for the two other
#      spread hypotheses (fixed per sheet: no shift; flux fixed per sheet:
#      opposite sign).
#  S2  first-order rigidity: a Laplace-type Sigma-supported deformation
#      eps*K1 of the edge kernel K/n enters ln Z(n) - n ln Z(1) only at order
#      eps^2, as eps^2 (n^2-n) tr((K^-1 K1)^2)/4; the entropy shift is
#      -eps^2 tr((K^-1 K1)^2)/4; a kernel rescaling K -> e^t K shifts the
#      entropy by -(N_Sigma/2) t (the recorded multiple of N_Sigma); a
#      deformation that is itself spread with n does contribute at O(eps).
#  S3  the recorded logarithmic contact: its entropy reading
#      -tr E * A_G(Sigma)/(24 pi) per Laplace sector, its identity with the
#      recorded cone constant C(n,a) = B_2(a)/(2n) - n/12 at a = 0, and the
#      connection-sector content: vector weight, independent of n_D.
#  S4  content teeth: no fixed flavour weight equals 2 kappa_X for all n_D;
#      no constant (alpha, beta) with alpha + 2 beta = kappa_X/3 for all n_D;
#      at N_s = 6, 2 kappa_X = N_tot/4 (a recorded-comparator cross-check).
#
# Run from the repository root:
#   python -I proposals/163-b-edge-log-order-coefficient/edge_log_r1.py
# Expected: "S0..S4 done: PASS=.. FAIL=0 FIRED=7 DEAD=0" then "EDGELOG1 PASS".
#
# Symbolic output is a check, not a proof.
import sys

import sympy as sp

PASS = FAIL = FIRED = DEAD = 0


def ck(name, cond):
    global PASS, FAIL
    if cond:
        PASS += 1
        print('PASS %s' % name)
    else:
        FAIL += 1
        print('FAIL %s' % name)


def ctl(name, probe):
    # probe() returns True when a mutated (wrong) claim is detected as wrong,
    # i.e. when the control FIRES.
    global FIRED, DEAD
    if probe():
        FIRED += 1
        print('FIRED %s' % name)
    else:
        DEAD += 1
        print('DEAD-CONTROL %s' % name)


print('symbolic output is a check, not a proof')
print('== S0 recorded content definitions ==')
Ns, nD = sp.symbols('N_s n_D', integer=True, nonnegative=True)
Ntot = Ns + 2 - 4*nD
kapX = 1 - nD/2
ck('S0.kappa(2)==0', kapX.subs(nD, 2) == 0)
ck('S0.kappa(0)==1', kapX.subs(nD, 0) == 1)
ck('S0.2kap+nD==2', sp.simplify(2*kapX + nD - 2) == 0)
ck('S0.Ntot(6,2)==0', Ntot.subs({Ns: 6, nD: 2}) == 0)
ck('S0.kappa-independent-of-Ns', sp.diff(2*kapX, Ns) == 0)
ck('S0.Ntot-has-Ns-dependence', sp.diff(Ntot, Ns) == 1)

print('== S1 free edge integral: charge spread over the angle 2 pi n ==')
n = sp.symbols('n', positive=True)
k1v, k2v = sp.symbols('k1 k2', positive=True)
x, y = sp.symbols('x y', real=True)


def Zfree(m):
    # flat Lebesgue measure on the edge modes; quadratic form K/n with
    # K = diag(k1, k2, 1, ...); the integral is (2 pi n)^{m/2} det(K)^{-1/2}.
    Ks = ([k1v, k2v] + [sp.Integer(1)]*max(m - 2, 0))[:m]
    Xs = ([x, y] + [sp.Symbol('z%d' % i, real=True) for i in range(max(m - 2, 0))])[:m]
    ex = sp.exp(-sum(k*xx**2 for k, xx in zip(Ks, Xs))/(2*n))
    r = ex
    for xx in Xs:
        r = sp.integrate(r, (xx, -sp.oo, sp.oo))
    return sp.simplify(r)


Z1 = Zfree(1)
ck('S1.Z1-is-sqrt-n', sp.simplify(Z1.subs(k1v, 1) - sp.sqrt(2*sp.pi*n)) == 0)
for m in (1, 2, 3):
    Zm = Zfree(m)
    Zm1 = Zm.subs(n, 1)
    ck('S1.Z(m=%d)==n^{m/2}Z(1)' % m, sp.simplify(Zm - n**(sp.Rational(m, 2))*Zm1) == 0)
    Srep = sp.simplify(-sp.diff(sp.log(Zm) - n*sp.log(Zm1), n).subs(n, 1))
    ck('S1.S(m=%d)==lnZ1-m/2' % m, sp.simplify(Srep - (sp.log(Zm1) - sp.Rational(m, 2))) == 0)
    for nv in (sp.Rational(1, 2), 2, sp.Rational(5, 3), 3):
        ck('S1.num(m=%d,n=%s)' % (m, nv),
           sp.simplify(Zm.subs(n, nv) - nv**(sp.Rational(m, 2))*Zm1) == 0)
    # exponent exactly m/2: d/dt log Z(1+t) = (m/2)/(1+t) for all t > -1
    t = sp.symbols('t')
    g = sp.diff(sp.log(Zm.subs(n, 1 + t)), t) - sp.Rational(m, 2)/(1 + t)
    ck('S1.exponent-exactly-m/2(m=%d)' % m, sp.simplify(g) == 0)
# teeth: the two other spread hypotheses give different shifts
Zps = Zfree(2).subs(n, 1)**n  # charge fixed per sheet: Z(n) = Z(1)^n
Sps = sp.simplify(-sp.diff(sp.log(Zps) - n*sp.log(Zps.subs(n, 1)), n).subs(n, 1))
ck('S1.teeth-fixed-per-sheet-no-shift', Sps == 0)
Zfl = sp.simplify(sp.integrate(sp.exp(-n*(x**2 + y**2)/2)/(2*sp.pi), (x, -sp.oo, sp.oo),
                               (y, -sp.oo, sp.oo)))  # flux fixed per sheet: n^{-1}
ck('S1.teeth-flux-per-sheet-mexp', sp.simplify(Zfl - n**(-1)) == 0)
Sfl = sp.simplify(-sp.diff(sp.log(Zfl) - n*sp.log(Zfl.subs(n, 1)), n).subs(n, 1))
ck('S1.teeth-flux-per-sheet-opposite-sign', sp.simplify(Sfl - 1) == 0)
ctl('S1.C-shift-regimes-differ', lambda: sp.simplify(Sps - Sfl) != 0)
ctl('S1.C-exponent-not-m', lambda: sp.simplify(Zfree(1) - n*Zfree(1).subs(n, 1)) != 0)

print('== S2 first-order rigidity of the exponent and of the entropy shift ==')
aE, bE, cE, eps = sp.symbols('a b c eps', real=True)
Km = sp.diag(k1v, k2v)
K1m = sp.Matrix([[aE, bE], [bE, cE]])
T = (K1m*Km.inv()).trace()
Q = (K1m*Km.inv()*K1m*Km.inv()).trace()
A2 = Km/n + eps*K1m
Zdef = (2*sp.pi)/sp.sqrt(A2.det())
lR = sp.log(Zdef) - n*sp.log(Zdef.subs(n, 1))
serR = sp.expand(sp.simplify(sp.series(lR, eps, 0, 3).removeO()))
c1 = sp.simplify(serR.coeff(eps, 1))
ck('S2.lin-in-eps-vanishes-identically', c1 == 0)
ck('S2.quadratic-coefficient-(n2-n)Q/4',
   sp.simplify(serR.coeff(eps, 2) - (n**2 - n)*Q/4) == 0)
ck('S2.R-at-n1-is-0', sp.simplify(serR.subs(n, 1)) == 0)
c0 = sp.log(Zdef.subs({n: 1, eps: 0}))  # undeformed ln Z(1)
ck('S2.dRdn-at-1-is-1-c0+eps2Q/4',
   sp.simplify(sp.diff(serR, n).subs(n, 1) - (1 - c0 + eps**2*Q/4)) == 0)
Sdef = sp.simplify(-sp.diff(serR, n).subs(n, 1))
ck('S2.S==c0-1-eps2Q/4', sp.simplify(Sdef - (c0 - 1 - eps**2*Q/4)) == 0)
# kernel rescaling K -> e^t K: recorded "rescaling of its weight shifts this
# by a multiple of N_Sigma" (here m = 2: shift -t)
tv = sp.symbols('t', real=True)
Zt = (2*sp.pi)/sp.sqrt((sp.exp(tv)*Km/n).det())
St = sp.simplify(-sp.diff(sp.log(Zt) - n*sp.log(Zt.subs(n, 1)), n).subs(n, 1))
S0t = sp.simplify(-sp.diff(sp.log(Zt.subs(tv, 0)) - n*sp.log(Zt.subs({tv: 0, n: 1})), n).subs(n, 1))
ck('S2.rescale-shift==-t-with-m=2', sp.simplify(St - S0t + tv) == 0)
# tooth: a deformation that is itself spread with n contributes at O(eps)
A3 = Km/n + eps*n*K1m
Zd3 = (2*sp.pi)/sp.sqrt(A3.det())
lR3 = sp.log(Zd3) - n*sp.log(Zd3.subs(n, 1))
c13 = sp.simplify(sp.series(lR3, eps, 0, 2).removeO().coeff(eps, 1))
ck('S2.tooth-spread-deformation-not-rigid', sp.simplify(c13) != 0)
ck('S2.tooth-spread-deformation-form', sp.simplify(c13 + (n**2 - n)*T/2) == 0)
ctl('S2.C-rigidity-not-vacuous', lambda: sp.simplify(c13) != 0)
ctl('S2.C-Q-nonzero-at-values',
    lambda: sp.simplify(Q.subs({aE: 1, bE: 0, cE: 0, k1v: 1, k2v: 2})) != 0)

print('== S3 the logarithmic contact and its connection-sector content ==')
trE, AG = sp.symbols('trE A_G', real=True)
pi = sp.pi
# recorded term (paragraph on locality of the coupling at order LUV^2):
# -(1/12)(1/n-n) trE A_G/(4 pi), the coefficient of the logarithmic
# divergence in ln Z_n on the cover.
dlogZ = -(sp.Rational(1, 12))*(1/n - n)*trE*AG/(4*pi)
Slog = sp.simplify(-sp.diff(dlogZ, n).subs(n, 1))
ck('S3.Slog==-trE*AG/(24pi)', sp.simplify(Slog + trE*AG/(24*pi)) == 0)
aa = sp.symbols('a', real=True)
B2 = aa**2 - aa + sp.Rational(1, 6)
Cna = B2/(2*n) - n/12
ck('S3.C(n,0)==(1/12)(1/n-n)', sp.simplify(Cna.subs(aa, 0) - (1/12)*(1/n - n)) == 0)
C0 = sp.simplify(Cna.subs(aa, 0))
ck('S3.C(1)=0', C0.subs(n, 1) == 0)
ck('S3.Cp(1)==-1/6', sp.simplify(sp.diff(C0, n).subs(n, 1) + sp.Rational(1, 6)) == 0)
ck('S3.C(1/2)==1/8', C0.subs(n, sp.Rational(1, 2)) == sp.Rational(1, 8))
# connection sector: E_v contains -X from tr(B B) at vector weight w_v = 1.
# About constant Theta-bar: X is O(eps^2) (recorded), and the antisymmetric
# part is a divergence that vanishes (recorded).
mu, X1v, X2v, Rv = sp.symbols('mu X_1 X_2 R', real=True)
wv = sp.Integer(1)
trEv = wv*(Rv/6 - eps*mu*X1v - eps**2*mu*X2v)
ck('S3.conn-X1-term-carries-w_v', sp.simplify(trEv.coeff(eps, 1) + wv*mu*X1v) == 0)
ck('S3.conn-X-vanishes-at-first-order-about-const',
   sp.simplify(trEv.coeff(eps, 1).subs(X1v, 0)) == 0)
c2v = sp.simplify(trEv.coeff(eps, 2))
ck('S3.conn-second-order-carries-w_v', sp.simplify(c2v + mu*X2v) == 0)
ck('S3.conn-second-order-free-of-content-symbols',
   c2v.free_symbols.isdisjoint({nD, Ns}))
ck('S3.conn-supply-differs-from-2kappa-type',
   sp.simplify(c2v - 2*kapX*c2v) != 0)
ctl('S3.C-reading-sign-flip-detected', lambda: sp.simplify(Slog - trE*AG/(24*pi)) != 0)
ctl('S3.C-C-is-minus-(1/12)(1/n-n)', lambda: sp.simplify(-C0 - (1/sp.Integer(12))*(1/n - n)) != 0)

print('== S4 content teeth ==')
vals2 = [sp.simplify(2*kapX.subs(nD, d)) for d in (0, 1, 2)]
ck('S4.2kappa-values-2-1-0', vals2 == [2, 1, 0])
ck('S4.no-constant-equals-2kappa-for-all-nD',
   all(not all(sp.simplify(m - v) == 0 for v in vals2) for m in (1, 2, 4)))
betas = [sp.simplify(kapX.subs(nD, d)/3) for d in (0, 1, 2)]
ck('S4.kappaX-over-3-values', betas == [sp.Rational(1, 3), sp.Rational(1, 6), 0])
al, be = sp.symbols('alpha beta', real=True)
ck('S4.alpha-2beta-system-inconsistent',
   sp.solve([al + 2*be - betas[0], al + 2*be - betas[1]], [al, be], dict=True) == [])
ctl('S4.C-solver-not-vacuous',
    lambda: len(sp.solve([al + 2*be - 1, al - be], [al, be], dict=True)) == 1)
ck('S4.at-Ns6-2kappa-eq-Ntot/4', sp.simplify((2*kapX - Ntot/4).subs(Ns, 6)) == 0)

print('S0..S4 done: PASS=%d FAIL=%d FIRED=%d DEAD=%d' % (PASS, FAIL, FIRED, DEAD))
ok = (FAIL == 0 and DEAD == 0 and FIRED >= 7)
print('EDGELOG1 PASS' if ok else 'EDGELOG1 FAIL')
sys.exit(0 if ok else 1)
