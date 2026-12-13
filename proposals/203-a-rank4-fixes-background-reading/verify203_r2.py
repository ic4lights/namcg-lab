# -*- coding: utf-8 -*-
"""Verification for proposal 203 r2 (r1 checks A-H unchanged, plus I): the reading of 'fix the background' (appH L1354).

Checks (each with teeth that re-run the same check on wrong data and must FAIL):
 A  conjugation of the realization X_k = i ell E_k (appH L146-150) by multiplication
    by exp(i Lambda): shifts ell*(zeta.grad Lambda) on X_0, ell*(z2 d1 - z1 d2)Lambda on X_1,
    0 on X_2, X_3; for U_{alpha,n} (appH L164-166): U X_0 U^-1 = X_0 + ell alpha,
    U X_1 U^-1 = X_1 - ell n; flow alpha = 2t gives X_0 + 2 ell t (appH L1126).
 B  reading (F): T(X)_k = U X_k U^-1 + c_k with c = ell(-alpha, n, 0, 0) fixes every X_k
    exactly; the flow element is (R=1, U=h_P^{it}, c_0 = -2 ell t).
    teeth: c = 0 (strict reading (S)) and sign-flipped c leave residuals.
 C  (S) strict reading with R = 1: multiplication unitaries fixing all X_k are constants.
 D  bracket preservation with R = 1 forces sum_m c_kl^m c_m = 0 -> c_2 = c_3 = 0 (L1356).
 E  group law of the R = 1 stabilizer elements; c additive.
 F  fluctuation action: T(B + a) - T(B) = U a U*, and S_2 covariance with scalar c
    (finite random matrices, the D of appH L1332); teeth: non-scalar c breaks it.
 G  antiunitary with R = 1 reverses the bracket sign (L1356).
 H  rotation element for all w_k equal: e^{theta E_1}, labels 2,3 rotated, c = 0.
 I  (r2 sentence 18, finite stand-in) a map T(X+a) = X + L a with L real-linear (here
    transposition) fixes the background X, at which the bracket relations hold trivially,
    yet sends a bracket-satisfying configuration Y = g X g* != X to one violating them: the
    bracket condition constrains a background-fixing T only through configurations other
    than X. Stand-in algebra su(2) (X_k = sigma_k/2); illustrative, not A_{4,12}.
"""
import itertools
import random
import sys

import numpy as np
import sympy as sp

FAIL = []


def check(name, ok):
    print('%-62s %s' % (name, 'OK' if ok else 'FAIL'))
    if not ok:
        FAIL.append(name)


def teeth(name, ok_on_wrong):
    # a tooth passes when the same check FAILS on deliberately wrong data
    print('%-62s %s' % ('TOOTH ' + name, 'FIRED' if not ok_on_wrong else 'DEAD'))
    if ok_on_wrong:
        FAIL.append('TOOTH ' + name)


z1, z2, ell, al, t, th = sp.symbols('zeta1 zeta2 ell alpha t theta', real=True)
n = sp.Symbol('n', integer=True)
f = sp.Function('f')(z1, z2)
Lam = sp.Function('Lambda')(z1, z2)
I = sp.I


def X(k, g):
    """X_k = i ell E_k on a function g(z1, z2) (appH L146-150)."""
    if k == 0:
        return I * ell * (z1 * sp.diff(g, z1) + z2 * sp.diff(g, z2) + g)
    if k == 1:
        return I * ell * (z2 * sp.diff(g, z1) - z1 * sp.diff(g, z2))
    if k == 2:
        return I * ell * (I * z1) * g
    return I * ell * (I * z2) * g


def conj(L, k, g):
    """(e^{iL} X_k e^{-iL}) g."""
    return sp.exp(I * L) * X(k, sp.exp(-I * L) * g)


# ---- A: general multiplication conjugation
shiftA = [sp.simplify(sp.expand(conj(Lam, k, f) - X(k, f))) for k in range(4)]
expA = [ell * (z1 * sp.diff(Lam, z1) + z2 * sp.diff(Lam, z2)) * f,
        ell * (z2 * sp.diff(Lam, z1) - z1 * sp.diff(Lam, z2)) * f, 0, 0]
check('A1 e^{iL} X_k e^{-iL} - X_k = shifts (general Lambda)',
      all(sp.simplify(s - e) == 0 for s, e in zip(shiftA, expA)))
r = sp.sqrt(z1**2 + z2**2)
Lan = al * sp.log(r) + n * sp.atan2(z2, z1)
shiftU = [sp.simplify(sp.expand(conj(Lan, k, f) - X(k, f))) for k in range(4)]
check('A2 U_{a,n} X_0 U^-1 = X_0 + ell alpha', sp.simplify(shiftU[0] - ell * al * f) == 0)
check('A3 U_{a,n} X_1 U^-1 = X_1 - ell n', sp.simplify(shiftU[1] + ell * n * f) == 0)
check('A4 U_{a,n} commutes with X_2, X_3', shiftU[2] == 0 and shiftU[3] == 0)
# consistency with the printed inverse form (appH L166): U^-1 X_0 U = X_0 - ell alpha
inv0 = sp.simplify(sp.expand(conj(-Lan, 0, f) - X(0, f)))
inv1 = sp.simplify(sp.expand(conj(-Lan, 1, f) - X(1, f)))
check('A5 printed form U^-1 X_0 U = X_0 - ell a, U^-1 X_1 U = X_1 + ell n',
      sp.simplify(inv0 + ell * al * f) == 0 and sp.simplify(inv1 - ell * n * f) == 0)
flow0 = sp.simplify(shiftU[0].subs({al: 2 * t, n: 0}))
check('A6 flow (alpha=2t, n=0): Ad h^{it} X_0 = X_0 + 2 ell t (L1126)',
      sp.simplify(flow0 - 2 * ell * t * f) == 0)
teeth('A6 on wrong data (claimed shift -2 ell t)', sp.simplify(flow0 + 2 * ell * t * f) == 0)
# h_P = C^{-2} = (2 pi ell)^{-2}(X_2^2 + X_3^2) = |zeta|^2/(4 pi^2) (appH L1108, L1113)
hP = (ell**2 * (z1**2 + z2**2)) / (2 * sp.pi * ell)**2
hit = sp.exp(I * t * sp.log(hP))
check('A7 h_P^{it} = (2pi)^{-2it} U_{2t,0} (L1124)',
      sp.simplify(sp.expand_log(sp.log(hit) - (-2 * I * t * sp.log(2 * sp.pi)
                                               + I * 2 * t * sp.log(r)), force=True)) == 0)


# ---- B: reading (F) - the transformation, its constant shift included, fixes the background
def T_res(alpha, nn, c):
    """residual T(X)_k - X_k for T = (1, U_{alpha,nn}, c), as multiples of f."""
    L = alpha * sp.log(r) + nn * sp.atan2(z2, z1)
    return [sp.simplify((sp.expand(conj(L, k, f) + c[k] * f) - X(k, f)) / f) for k in range(4)]


cF = [-ell * al, ell * n, 0, 0]
check('B1 (1, U_{a,n}, c=ell(-a,n,0,0)) fixes every X_k exactly',
      all(v == 0 for v in T_res(al, n, cF)))
cflow = [-2 * ell * t, 0, 0, 0]
check('B2 flow element (1, h^{it}, c_0=-2 ell t) fixes the background',
      all(v == 0 for v in T_res(2 * t, 0, cflow)))
resS = T_res(2 * t, 0, [0, 0, 0, 0])
check('B3 strict reading c=0: flow leaves residual 2 ell t on X_0 only',
      sp.simplify(resS[0] - 2 * ell * t) == 0 and resS[1:] == [0, 0, 0])
teeth('B2 with sign-flipped c_0=+2 ell t', all(v == 0 for v in T_res(2 * t, 0, [2 * ell * t, 0, 0, 0])))
teeth('B2 with c=0 (strict reading S)', all(v == 0 for v in T_res(2 * t, 0, [0, 0, 0, 0])))
teeth('B1 with c_1 sign flipped', all(v == 0 for v in T_res(al, n, [-ell * al, -ell * n, 0, 0])))
# numeric sweep of B1 over the parameter range (alpha real, n integer, ell > 0)
pts = [(sp.Rational(3, 7), sp.Rational(-5, 3)), (sp.Rational(-2, 1), sp.Rational(1, 9))]
ok = True
for a_v, l_v, n_v in itertools.product([-5, -1.5, 0, 0.25, 3.0], [0.3, 1, 2.7], range(-4, 5)):
    res = [v.subs({al: a_v, ell: l_v, n: n_v}) for v in T_res(al, n, cF)]
    ok &= all(abs(complex(sp.N(v.subs({z1: p, z2: q})))) < 1e-12 for v in res for p, q in pts)
check('B4 sweep alpha in [-5,3], ell in {0.3,1,2.7}, n in -4..4', ok)

# ---- C: strict reading (S), R = 1, multiplication unitary: shifts must vanish
# from A1: zeta.grad Lambda = 0 and (z2 d1 - z1 d2) Lambda = 0; in polar, r d_r = 0, d_theta = 0
rr, tt = sp.symbols('r vartheta', positive=True)
g = sp.Function('g')
sol_r = sp.dsolve(sp.Eq(rr * sp.diff(g(rr), rr), 0))
check('C1 (S): r d_r Lambda = 0 and d_theta Lambda = 0 => Lambda const (no continuous U)',
      sol_r.rhs.free_symbols <= {sp.Symbol('C1')})
solF = sp.dsolve(sp.Eq(rr * sp.diff(g(rr), rr), al))
check('C2 (F): r d_r Lambda = alpha => Lambda = alpha ln r + const (one real parameter)',
      sp.simplify(solF.rhs - al * sp.log(rr)).free_symbols <= {sp.Symbol('C1')})

# ---- D: bracket preservation with R = 1 forces sum_m c_kl^m c_m = 0 (appH L1356)
SC = {(0, 2): {2: 1}, (0, 3): {3: 1}, (1, 2): {3: 1}, (1, 3): {2: -1}}


def c_constraints(sc):
    cs = sp.symbols('c0:4')
    eqs = []
    for k, l in itertools.permutations(range(4), 2):
        d = sc.get((k, l)) or {m: -v for m, v in sc.get((l, k), {}).items()}
        eqs.append(sum(v * cs[m] for m, v in d.items()))
    sol = sp.solve([e for e in eqs if e != 0], cs, dict=True)
    return cs, sol


cs, sol = c_constraints(SC)
check('D1 A_{4,12}: c_2 = c_3 = 0, c_0 and c_1 free',
      sol == [{cs[2]: 0, cs[3]: 0}])
cs0, sol0 = c_constraints({})
teeth('D1 on abelian algebra (wrong structure constants)', sol0 == [{cs0[2]: 0, cs0[3]: 0}])

# ---- E: group law of R = 1 stabilizer elements
a1, a2 = sp.symbols('a1 a2', real=True)
n1, n2 = sp.symbols('n1 n2', integer=True)
L1 = a1 * sp.log(r) + n1 * sp.atan2(z2, z1)
L2 = a2 * sp.log(r) + n2 * sp.atan2(z2, z1)
c1 = [-ell * a1, ell * n1, 0, 0]
c2 = [-ell * a2, ell * n2, 0, 0]
comp = [sp.simplify(sp.exp(I * L1) * (sp.exp(I * L2) * X(k, sp.exp(-I * L2) * sp.exp(-I * L1) * f)
                                      + c2[k] * sp.exp(-I * L1) * f) + c1[k] * f - X(k, f))
        for k in range(4)]
check('E1 T_{a1,n1} o T_{a2,n2} fixes the background; c additive',
      all(v == 0 for v in comp)
      and all(sp.simplify(x + y - z) == 0 for x, y, z in
              zip(c1, c2, [-ell * (a1 + a2), ell * (n1 + n2), 0, 0])))

# ---- F: fluctuation action and S_2 covariance (finite random matrices, D of appH L1332)
def comm(A, B):
    return A @ B - B @ A


def Dop(Bs, a, w):
    return [sum(w[l] * (comm(Bs[l], comm(Bs[l], a[k])) - comm(Bs[k], comm(Bs[l], a[l]))
                        - 2 * comm(comm(Bs[l], Bs[k]), a[l])) for l in range(4)) for k in range(4)]


def S2(Bs, a, w):
    Da = Dop(Bs, a, w)
    return 0.5 * sum(w[k] * np.trace(a[k] @ Da[k]) for k in range(4)).real


def herm(rng, N):
    M = rng.normal(size=(N, N)) + 1j * rng.normal(size=(N, N))
    return (M + M.conj().T) / 2


def unit(rng, N):
    Q, _ = np.linalg.qr(rng.normal(size=(N, N)) + 1j * rng.normal(size=(N, N)))
    return Q


okF, okT, toothF = True, True, True
for seed, N, w in itertools.product(range(6), [3, 5], [(-1, 1, 1, 1), (1, 1, -1, 1), (1, 1, 1, 1)]):
    rng = np.random.default_rng(seed)
    Bs = [herm(rng, N) for _ in range(4)]
    a = [herm(rng, N) for _ in range(4)]
    U = unit(rng, N)
    c = rng.normal(size=4)
    TB = [U @ Bs[k] @ U.conj().T + c[k] * np.eye(N) for k in range(4)]
    Ta = [U @ a[k] @ U.conj().T for k in range(4)]
    TBa = [U @ (Bs[k] + a[k]) @ U.conj().T + c[k] * np.eye(N) for k in range(4)]
    okT &= all(np.allclose(TBa[k] - TB[k], Ta[k]) for k in range(4))
    okF &= abs(S2(TB, Ta, w) - S2(Bs, a, w)) < 1e-8 * (1 + abs(S2(Bs, a, w)))
    C = [herm(rng, N) for _ in range(4)]          # non-scalar "shift": wrong data
    TBw = [U @ Bs[k] @ U.conj().T + C[k] for k in range(4)]
    toothF &= abs(S2(TBw, Ta, w) - S2(Bs, a, w)) < 1e-8 * (1 + abs(S2(Bs, a, w)))
check('F1 T(B + a) - T(B) = U a U*  (c drops out of the fluctuation action)', okT)
check('F2 S_2 at T(B) of U a U* = S_2 at B of a, scalar c (36 cases)', okF)
teeth('F2 with non-scalar shifts C_k', toothF)

# ---- G: antiunitary with R = 1 reverses the bracket sign
rng = np.random.default_rng(11)
A, B = herm(rng, 4), herm(rng, 4)
Cm = -1j * comm(A, B)                              # [A,B] = i C, C Hermitian
lhs = comm(A.conj(), B.conj())
check('G1 [KAK, KBK] = -i KCK for complex conjugation K', np.allclose(lhs, -1j * Cm.conj()))
teeth('G1 claimed +i (wrong sign)', np.allclose(lhs, 1j * Cm.conj()))

# ---- H: rotation element for all w_k equal (c = 0, labels 2,3 rotated)
cth, sth = sp.cos(th), sp.sin(th)


def Urot(h, ang):
    c_, s_ = sp.cos(ang), sp.sin(ang)
    return h.subs({z1: c_ * z1 + s_ * z2, z2: -s_ * z1 + c_ * z2}, simultaneous=True)


ff = sp.Function('f')
res = []
for k in range(4):
    inner = X(k, Urot(ff(z1, z2), -th))
    res.append(sp.simplify(sp.expand_trig(Urot(inner, th).doit())))
okH0 = all(sp.simplify(res[k] - X(k, ff(z1, z2))) == 0 for k in (0, 1))
rot2 = sp.simplify(res[2] - (cth * X(2, ff(z1, z2)) + sth * X(3, ff(z1, z2))))
rot3 = sp.simplify(res[3] - (-sth * X(2, ff(z1, z2)) + cth * X(3, ff(z1, z2))))
check('H1 rotation fixes X_0, X_1 and rotates (X_2, X_3); c = 0 needed', okH0 and rot2 == 0 and rot3 == 0)

# ---- I: sentence 18 of the r2 payload, finite su(2) stand-in ---------------
sig = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.array([[1, 0], [0, -1]], complex)]
XB = [m / 2 for m in sig]
EPS = {(0, 1): 2, (1, 2): 0, (2, 0): 1}


def bracket_residual(Z):
    return max(np.abs(Z[a] @ Z[b] - Z[b] @ Z[a] - 1j * Z[c]).max() for (a, b), c in EPS.items())


def T_of(Y, L):
    return [XB[k] + L(Y[k] - XB[k]) for k in range(3)]


transpose = lambda a: a.T
ident = lambda a: a
check('I1 T(X+a)=X+a^T fixes X; brackets hold at T(X)=X', bracket_residual(T_of(XB, transpose)) < 1e-12
      and all(np.allclose(T_of(XB, transpose)[k], XB[k]) for k in range(3)))
rng = np.random.default_rng(203)
worst = []
for _ in range(20):
    q = rng.normal(size=4); q /= np.linalg.norm(q)
    g = q[0] * np.eye(2) + 1j * (q[1] * sig[0] + q[2] * sig[1] + q[3] * sig[2])
    Y = [g @ x @ g.conj().T for x in XB]
    assert bracket_residual(Y) < 1e-12
    worst.append(bracket_residual(T_of(Y, transpose)))
check('I2 off the background T breaks the brackets (20 random g; min residual > 1e-3)', min(worst) > 1e-3)
idw = []
for _ in range(5):
    q = rng.normal(size=4); q /= np.linalg.norm(q)
    g = q[0] * np.eye(2) + 1j * (q[1] * sig[0] + q[2] * sig[1] + q[3] * sig[2])
    idw.append(bracket_residual(T_of([g @ x @ g.conj().T for x in XB], ident)))
teeth('I2 with L = identity (bracket-preserving)', min(idw) > 1e-3)

print('-' * 70)
print('FAILURES:', len(FAIL), FAIL)
print('VERIFY203-R2', 'PASS' if not FAIL else 'FAIL')
sys.exit(0 if not FAIL else 1)
