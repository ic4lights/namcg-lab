# -*- coding: utf-8 -*-
"""Item 217: exact symbolic checks for the Dirac sectors (spinor lifts of P, R_pi, I; Clifford grading; I-parity).

Conventions (appH, paragraph on fermionic content): Dirac kernel rho * gamma^mu D_mu with D_mu = Theta^{mu nu} d_nu
(Poisson limit of gamma^mu [X_mu, .]), Yukawa couplings dropped; O_f = -(gamma^mu D_mu)^2.  Euclidean Hermitian
gamma^1..4, gamma5 = gamma^1 gamma^2 gamma^3 gamma^4.  An orthogonal L of the chart and the matrix index has spinor
lifts S with S^-1 gamma^mu S = sigma L^mu_a gamma^a (sigma = +-1); with psibar -> psibar sigma S^-1 the kernel map is
K -> sigma S^-1 K S, and the coefficient fields transform as (g.kappa)^nu(x) = sigma S kappa^b(L^-1 x) S^-1 L^nu_b.

Checks:
 A  Clifford relations, gamma5^2 = 1, gamma5 anticommutes with gamma^mu.
 B  lift solution spaces: for P, R_pi, I, a generic rotation R(alpha) and P R_pi, each sigma = +-1 has a
    one-dimensional solution space; the two solutions differ by gamma5 (S_+ S_-^-1 proportional to gamma5).
 C  lift (in)dependence: on the 8 Clifford-odd basis elements the kernel maps of the two lifts agree; on the 8 even
    ones they differ by a sign (teeth: a mass term is lift-dependent); Ad_{S_+} = Ad_{S_-} on Clifford-even elements;
    a phase lambda in (lambda S, sigma lambda^-1 S^-1) drops out.
 D  antilinear lifts: B with B gamma^mu* B^-1 = gamma^mu (dim 1, B B* = -1, quaternionic) fixes the 16 real Clifford
    products; B' = B gamma5 gives (-1)^rank; so antilinear lifts act on real-coefficient elements as linear lifts.
    Teeth: i gamma^{12} is not fixed.
 E  radial block background Theta^12 = 1/F(r^2), Theta^34 = 1/b(x3,x4) (general Functions): the kernel fields
    kappa^nu = rho gamma^mu Theta^{mu nu} and the O_f fields (second-order K^{ab} 1, first-order
    B^b = gamma^mu gamma^nu Theta^{mu a} d_a Theta^{nu b}) are invariant under P (both lifts), R_pi and a generic
    rotation of the (x1,x2) plane; the O_f fields commute with gamma5 (Clifford-even); the kernel fields anticommute
    (Clifford-odd).  I maps the class to itself (b -> b(-x3,-x4)).  Teeth: b with an x2-dependence breaks P.
 F  formal anti-self-adjointness: d_nu(rho Theta^{mu nu}) = 0 for every closed omega (rho = Pf omega), checked on a
    general closed cubic-potential omega about a constant omega-bar and on the radial block background; teeth: a
    non-closed omega fails.
 G  I-parity: for a general Theta field (not background), O_f[Theta o (-1)] fields equal the gamma5-transformed
    fields at -x with sign (-1)^dim: K even, B odd, kernel symbol even; Ad_gamma5 trivial on the O_f fields.
    Teeth: a mass term m(x) 1 or a Yukawa-type gamma5 phi(x) in the kernel (dimension 1) has I-parity +1.
 H  ten-dimensional chirality: Gamma^mu = gamma^mu x 1_8, Gamma^{4+i} = gamma5 x rho^i; the lifts of a single
    reflection anticommute with Gamma11 (exchange chiralities), the lift of P paired with a transverse reflection
    commutes with Gamma11 and has the form (gamma^2 gamma5) x rho^1, whose kernel map on gamma^mu x 1_8 equals that
    of the four-dimensional lift.
Run: python proposals/217-b-dirac-sectors-6-2/sym217.py
"""
import itertools, sys
import numpy as np
import sympy as sp

PASS, FAIL = [], []
import time
T0 = time.time()


def tick(msg):
    print('  [%s %.0f s]' % (msg, time.time() - T0), flush=True)


def check(name, cond, extra=''):
    (PASS if cond else FAIL).append(name)
    print(('PASS ' if cond else 'FAIL ') + name + (('  ' + extra) if extra else ''))


I2, Z2 = sp.eye(2), sp.zeros(2)
sx, sy, sz = sp.Matrix([[0, 1], [1, 0]]), sp.Matrix([[0, -sp.I], [sp.I, 0]]), sp.Matrix([[1, 0], [0, -1]])


def blk(a, b, c, d):
    return sp.Matrix(sp.BlockMatrix([[a, b], [c, d]]))


G = [blk(Z2, -sp.I * s, sp.I * s, Z2) for s in (sx, sy, sz)] + [blk(Z2, I2, I2, Z2)]
g5 = G[0] * G[1] * G[2] * G[3]
E4 = sp.eye(4)

# ---------------- A
ok = all((G[m] * G[n] + G[n] * G[m]).equals(2 * (1 if m == n else 0) * E4) for m in range(4) for n in range(4))
ok = ok and all(G[m].H.equals(G[m]) for m in range(4))
check('A1 Euclidean Clifford relations, Hermitian gammas', ok)
check('A2 gamma5^2 = 1, gamma5 Hermitian, anticommutes with every gamma^mu',
      (g5 * g5).equals(E4) and g5.H.equals(g5) and all((g5 * G[m] + G[m] * g5).is_zero_matrix for m in range(4)))

basis = []  # 16 Clifford products with their rank
for r in range(5):
    for idx in itertools.combinations(range(4), r):
        M = E4
        for k in idx:
            M = M * G[k]
        basis.append((idx, r, M))


print('[section B start %.0f s]' % (time.time() - T0), flush=True)
# ---------------- B
def lifts(L, sigma):
    s = sp.symbols('s0:16')
    S = sp.Matrix(4, 4, s)
    eqs = []
    for mu in range(4):
        rhs = sp.zeros(4)
        for a in range(4):
            rhs += L[mu, a] * G[a]
        eqs += list(G[mu] * S - sigma * S * rhs)
    sol = sp.linsolve(eqs, s)
    (vec,) = list(sol)
    free = sorted(set().union(*[sp.sympify(v).free_symbols for v in vec]) & set(s), key=str)
    return S.subs(dict(zip(s, vec))), free, s


ca, sa = sp.Rational(3, 5), sp.Rational(4, 5)
Ls = {
    'P': sp.diag(1, -1, 1, 1),
    'R_pi': sp.diag(-1, -1, 1, 1),
    'I': sp.diag(-1, -1, -1, -1),
    'R(alpha)': sp.Matrix([[ca, -sa, 0, 0], [sa, ca, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]]),
    'P1': sp.diag(-1, 1, 1, 1),
}
LIFT = {}
for name, L in Ls.items():
    sols = {}
    for sigma in (1, -1):
        S, free, s = lifts(L, sigma)
        assert len(free) == 1, (name, sigma, free)
        S1 = S.subs(free[0], 1)
        S1 = S1.subs({x: 0 for x in s})
        sols[sigma] = sp.simplify(S1)
    ratio = sp.simplify(sols[1] * sols[-1].inv())
    k = sp.simplify(ratio[0, 0] / g5[0, 0])
    check('B %s: sigma=+1 and sigma=-1 lift spaces one-dimensional, S_+ S_-^-1 = c gamma5' % name,
          sp.simplify(ratio - k * g5).is_zero_matrix and k != 0, 'c = %s' % k)
    LIFT[name] = sols
def prop(Aa, Bb):
    nz = [(i, j) for i in range(4) for j in range(4) if Bb[i, j] != 0]
    i, j = nz[0]
    c = sp.simplify(Aa[i, j] / Bb[i, j])
    return c != 0 and sp.simplify(Aa - c * Bb).is_zero_matrix


check('B-P explicit: sigma=-1 lift proportional to gamma^2, sigma=+1 proportional to gamma5 gamma^2',
      prop(LIFT['P'][-1], G[1]) and prop(LIFT['P'][1], g5 * G[1]))
check('B-P1 explicit: lifts of the matrix-index reflection X_1 -> -X_1 are gamma^1 (sigma=-1) and gamma5 gamma^1 (sigma=+1)',
      prop(LIFT['P1'][-1], G[0]) and prop(LIFT['P1'][1], g5 * G[0]))
check('B-R explicit: sigma=+1 lift of R_pi proportional to gamma^1 gamma^2', prop(LIFT['R_pi'][1], G[0] * G[1]))
check('B-I explicit: sigma=+1 lift of I proportional to gamma5', prop(LIFT['I'][1], g5))


print('[section C start %.0f s]' % (time.time() - T0), flush=True)
# ---------------- C
def isz(M):
    return all(abs(sp.N(e, 60)) < sp.Float('1e-45') for e in M)


def kmap(S, sigma, X):
    return sp.simplify(sigma * S.inv() * X * S)


allC = True
for name, sols in LIFT.items():
    Sp_, Sm_ = sols[1], sols[-1]
    odd_same = all(isz(kmap(Sp_, 1, M) - kmap(Sm_, -1, M)) for idx, r, M in basis if r % 2 == 1)
    even_flip = all(isz(kmap(Sp_, 1, M) + kmap(Sm_, -1, M)) for idx, r, M in basis if r % 2 == 0)
    ad_even = all(sp.simplify(Sp_.inv() * M * Sp_ - Sm_.inv() * M * Sm_).is_zero_matrix
                  for idx, r, M in basis if r % 2 == 0)
    lam = sp.Symbol('lam', nonzero=True)
    phase = all(sp.simplify((lam * Sp_).inv() * M * (lam * Sp_) - Sp_.inv() * M * Sp_).is_zero_matrix
                for idx, r, M in basis)
    check('C %s: kernel maps of the two lifts agree on the 8 odd elements' % name, odd_same)
    check('C %s: teeth - they differ by a sign on the 8 even elements (mass term lift-dependent)' % name, even_flip)
    check('C %s: Ad of the two lifts agree on the 8 even elements; phase drops out' % name, ad_even and phase)

print('[section D start %.0f s]' % (time.time() - T0), flush=True)
# ---------------- D
b = sp.symbols('b0:16')
Bm = sp.Matrix(4, 4, b)
eqs = []
for mu in range(4):
    eqs += list(Bm * G[mu].conjugate() - G[mu] * Bm)
(vec,) = list(sp.linsolve(eqs, b))
free = sorted(set().union(*[sp.sympify(v).free_symbols for v in vec]) & set(b), key=str)
B = Bm.subs(dict(zip(b, vec))).subs(free[0], 1).subs({x: 0 for x in b})
check('D1 antilinear structure B gamma^mu* B^-1 = gamma^mu: one-dimensional, B B* = c 1 with c < 0 (quaternionic)',
      len(free) == 1 and (B * B.conjugate()).equals((B * B.conjugate())[0, 0] * E4) and (B * B.conjugate())[0, 0] < 0,
      'B B* = %s' % (B * B.conjugate())[0, 0])
fix = all(sp.simplify(B * M.conjugate() * B.inv() - M).is_zero_matrix for idx, r, M in basis)
check('D2 B X* B^-1 = X for all 16 real Clifford products', fix)
Bp = B * g5
sgn = all(sp.simplify(Bp * M.conjugate() * Bp.inv() - (-1) ** r * M).is_zero_matrix for idx, r, M in basis)
check('D3 B\' = B gamma5 gives (-1)^rank on the 16 real products', sgn)
X12 = sp.I * G[0] * G[1]
check('D4 teeth: i gamma^1 gamma^2 is not fixed by B (complex coefficients)', not sp.simplify(B * X12.conjugate() * B.inv() - X12).is_zero_matrix)

print('[section E start %.0f s]' % (time.time() - T0), flush=True)
# ---------------- E
x1, x2, x3, x4 = X = sp.symbols('x1:5', real=True)
F, bf = sp.Function('F'), sp.Function('b')
r2 = x1 ** 2 + x2 ** 2


def Zs(M):
    return M.applyfunc(lambda e: sp.cancel(sp.expand(e)))


def theta_from_omega(om):
    return sp.simplify(om.inv())


def fields(Th, rho, simp=lambda e: sp.cancel(sp.expand(e))):
    kap = [(rho * sum((G[m] * Th[m, nu] for m in range(4)), sp.zeros(4))).applyfunc(simp) for nu in range(4)]
    K = (Th.T * Th).applyfunc(simp)
    Bf = []
    for bb in range(4):
        acc = sp.zeros(4)
        for m in range(4):
            for n in range(4):
                c = simp(sum(Th[m, a] * sp.diff(Th[n, bb], X[a]) for a in range(4)))
                if c != 0:
                    acc += G[m] * G[n] * c
        Bf.append(acc.applyfunc(sp.expand))
    return kap, K, Bf


def transform(Lc, Lm, S, sigma, kap, K, Bf):
    """image under (chart map Lc, matrix-index map Lm with spinor lift S, sigma): kappa^nu has the matrix index inside
    gamma^mu and a chart index nu; K^{ab} chart-chart; B^b chart index b, Clifford part carries the matrix indices."""
    chk = [sp.simplify(S.inv() * G[m] * S - sigma * sum((Lm[m, a_] * G[a_] for a_ in range(4)), sp.zeros(4))).is_zero_matrix
           for m in range(4)]
    assert all(chk), 'S is not a lift of Lm with this sigma'
    sub = dict(zip(X, list(Lc.inv() * sp.Matrix(X))))
    kap2 = [Zs(sigma * sum((S * kap[bb].xreplace(sub) * S.inv() * Lc[nu, bb] for bb in range(4)), sp.zeros(4)))
            for nu in range(4)]
    K2 = Zs(Lc * K.xreplace(sub) * Lc.T)
    B2 = [Zs(sum((S * Bf[c].xreplace(sub) * S.inv() * Lc[bb, c] for c in range(4)), sp.zeros(4)))
          for bb in range(4)]
    return kap2, K2, B2


def same_parts(f1, f2):
    k1, K1, B1 = f1
    k2, K2, B2 = f2
    return (all(Zs(k1[i] - k2[i]).is_zero_matrix for i in range(4)),
            Zs(K1 - K2).is_zero_matrix and all(Zs(B1[i] - B2[i]).is_zero_matrix for i in range(4)))


def same(f1, f2):
    return all(same_parts(f1, f2))


def T2(Pi, rho):
    return [[[sp.simplify(rho * sum(Pi[l, sg] * sp.diff(Pi[m, n], X[l]) for l in range(4))) for n in range(4)]
             for m in range(4)] for sg in range(4)]


def T2_transform(Lc, Lm, t2):
    sub = dict(zip(X, list(Lc.inv() * sp.Matrix(X))))
    out = [[[0] * 4 for _ in range(4)] for _ in range(4)]
    for sg in range(4):
        for m in range(4):
            for n in range(4):
                out[sg][m][n] = sp.simplify(sp.expand(sum(Lc[sg, tau] * Lm[m, a_] * Lm[n, b_] * t2[tau][a_][b_].xreplace(sub)
                                                          for tau in range(4) for a_ in range(4) for b_ in range(4))))
    return out


Fr = F(r2)
bx = bf(x3, x4)
om = sp.Matrix([[0, -Fr, 0, 0], [Fr, 0, 0, 0], [0, 0, 0, -bx], [0, 0, bx, 0]])
Th = theta_from_omega(om)
rho = Fr * bx
fld = fields(Th, rho)
check('E0 radial block: kernel fields Clifford-odd, O_f fields Clifford-even',
      all((g5 * k + k * g5).is_zero_matrix for k in fld[0]) and all(sp.simplify(g5 * Bv - Bv * g5).is_zero_matrix for Bv in fld[2]))
P2, P1, Rpi, Ra, Iv = Ls['P'], Ls['P1'], Ls['R_pi'], Ls['R(alpha)'], Ls['I']
PAIRS = {'P* = (chart x2 -> -x2, matrix X_1 -> -X_1)': (P2, P1, 'P1'), 'R_pi': (Rpi, Rpi, 'R_pi'),
         'R(alpha)': (Ra, Ra, 'R(alpha)')}
for name, (Lc, Lm, key) in PAIRS.items():
    for sigma in (1, -1):
        check('E %s, lift sigma=%+d: radial block Dirac kernel and O_f fields invariant' % (name, sigma),
              same(transform(Lc, Lm, LIFT[key][sigma], sigma, *fld), fld))
for sigma in (1, -1):
    kap_ok, of_ok = same_parts(transform(P2, P2, LIFT['P'][sigma], sigma, *fld), fld)
    check('E recorded P = (chart and matrix index x2 -> -x2), lift sigma=%+d: Dirac kernel NOT invariant, O_f fields invariant'
          % sigma, (not kap_ok) and of_ok)
omrev = om.subs(Fr, -Fr)
fldrev = fields(theta_from_omega(omrev), Fr * bx)
check('E recorded P maps the Dirac kernel to that of the reversed orientation Theta^12 -> -Theta^12 (both lifts)',
      all(same_parts(transform(P2, P2, LIFT['P'][sg], sg, *fld), fldrev)[0] for sg in (1, -1)))
bpoly = 1 + x3 / 3 + x4 / 2 + x3 * x4 / 5 + x3 ** 3 / 7 + x4 ** 2 / 11
omq = om.subs(bx, bpoly)
fldq = fields(theta_from_omega(omq), Fr * bpoly)
tick('I-check start')
fI = transform(Iv, Iv, LIFT['I'][1], 1, *fldq)
bI = bpoly.xreplace({x3: -x3, x4: -x4})
fldI = fields(theta_from_omega(om.subs(bx, bI)), Fr * bI)
check('E I maps the radial block class to itself: I.fields[b] = fields[b(-x3,-x4)] (rational b with even and odd parts; general Theta in G)', same(fI, fldI))
omP = om.subs(bx, bx + x2 * x3)
fldP = fields(theta_from_omega(omP), Fr * (bx + x2 * x3))
check('E teeth: an x2-dependent block (b + x2 x3) is not P*-invariant',
      not same(transform(P2, P1, LIFT['P1'][1], 1, *fldP), fldP))
# uniqueness of the matrix-index map for the chart reflection (constant generic block)
th1, th2 = sp.symbols('theta1 theta2', positive=True)
ThC = sp.Matrix([[0, th1, 0, 0], [-th1, 0, 0, 0], [0, 0, 0, th2], [0, 0, -th2, 0]])
kC = [sum((G[m] * ThC[m, nu] for m in range(4)), sp.zeros(4)) for nu in range(4)]
dims = {}
for sigma in (1, -1):
    ss = sp.symbols('u0:16')
    S = sp.Matrix(4, 4, ss)
    eqs = []
    for nu in range(4):
        eqs += list(kC[nu] * S - sigma * S * sum((kC[bb] * P2[nu, bb] for bb in range(4)), sp.zeros(4)))
    (vec,) = list(sp.linsolve(eqs, ss))
    free = sorted(set().union(*[sp.sympify(v).free_symbols for v in vec]) & set(ss), key=str)
    Ssol = S.subs(dict(zip(ss, vec)))
    dims[sigma] = (len(free), Ssol.subs(free[0], 1).subs({q: 0 for q in ss}) if free else None)
check('E uniqueness: for the chart reflection x2 -> -x2 on a constant block, the spinor maps leaving the kernel invariant '
      'form one line per sigma, the lifts of X_1 -> -X_1 (not of X_2 -> -X_2)',
      dims[1][0] == 1 and dims[-1][0] == 1 and prop(dims[1][1], g5 * G[0]) and prop(dims[-1][1], G[0]))
# bosonic coefficient fields (rho, rho K, rho Pi d Pi) under P*, recorded P, rotations; chart-only reflection teeth
t2 = T2(Th, rho)
Kb = Zs(rho * Th.T * Th)
def bos_inv(Lc, Lm):
    sub = dict(zip(X, list(Lc.inv() * sp.Matrix(X))))
    okK = Zs(Lc * Kb.xreplace(sub) * Lc.T - Kb).is_zero_matrix
    t2p = T2_transform(Lc, Lm, t2)
    okT = all(sp.simplify(t2p[a_][b_][c_] - t2[a_][b_][c_]) == 0 for a_ in range(4) for b_ in range(4) for c_ in range(4))
    return okK and okT
check('E bosonic fields (rho K, rho Pi d Theta) invariant under P*, recorded P, R_pi and R(alpha)',
      bos_inv(P2, P1) and bos_inv(P2, P2) and bos_inv(Rpi, Rpi) and bos_inv(Ra, Ra))
check('E teeth: the chart-only reflection (matrix index untouched) does not preserve the bosonic coupling field',
      not bos_inv(P2, sp.eye(4)))


print('[section F start %.0f s]' % (time.time() - T0), flush=True)
# ---------------- F
def pf(om):
    return om[0, 1] * om[2, 3] - om[0, 2] * om[1, 3] + om[0, 3] * om[1, 2]


def div_rho_theta(om):
    Thv = om.inv()
    rhov = pf(om)
    return [sp.simplify(sum(sp.diff(rhov * Thv[m, n], X[n]) for n in range(4))) for m in range(4)]


cs = sp.symbols('c0:80')
it = iter(cs)
A = [sum(next(it) * mono for mono in [x1 ** 2, x2 ** 2, x3 ** 2, x4 ** 2, x1 * x2, x1 * x3, x1 * x4, x2 * x3, x2 * x4,
                                       x3 * x4, x1 ** 3, x2 ** 2 * x3, x3 * x4 * x1]) for _ in range(4)]
ombar = sp.Matrix([[0, -2, 0, 0], [2, 0, 0, 0], [0, 0, 0, -3], [0, 0, 3, 0]])
t = sp.Symbol('t')
omg = ombar + t * sp.Matrix(4, 4, lambda m, n: sp.diff(A[n], X[m]) - sp.diff(A[m], X[n]))
# exact to first order in t (the setting of the paragraph): expand Pf*inv to O(t)
Thv = ombar.inv() - t * ombar.inv() * (omg - ombar) / t * ombar.inv()
rhov = pf(ombar) + t * sp.diff(pf(omg), t).subs(t, 0)
d1 = [sp.expand(sp.diff(sum(sp.diff(sp.expand(rhov * Thv[m, n]), X[n]) for n in range(4)), t).subs(t, 0)) for m in range(4)]
check('F1 d_nu(rho Theta^{mu nu}) = 0 at first order in t for a general closed direction (13 monomials x 4, symbolic)',
      all(v == 0 for v in d1))
dstar = []
Tn = sp.symbols('w0:6')
omc = sp.Matrix([[0, Tn[0], Tn[1], Tn[2]], [-Tn[0], 0, Tn[3], Tn[4]], [-Tn[1], -Tn[3], 0, Tn[5]], [-Tn[2], -Tn[4], -Tn[5], 0]])
star = sp.Matrix(4, 4, lambda m, n: sp.Rational(1, 2) * sum(sp.LeviCivita(m, n, p, q) * omc[p, q] for p in range(4) for q in range(4)))
check('F2 algebraic identity Pf(omega) omega^-1 = -(*omega) for a general antisymmetric omega (exact)',
      sp.simplify(pf(omc) * omc.inv() + star).is_zero_matrix)
check('F3 radial block background: d_nu(rho Theta^{mu nu}) = 0 (general F, b)', all(v == 0 for v in div_rho_theta(om)))
omn = ombar + t * sp.Matrix([[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, x1], [0, 0, -x1, 0]])
dn = [sp.expand(sp.diff(sum(sp.diff(sp.expand((pf(ombar) + t * sp.diff(pf(omn), t).subs(t, 0)) *
      (ombar.inv() - t * ombar.inv() * (omn - ombar) / t * ombar.inv())[m, n]), X[n]) for n in range(4)), t).subs(t, 0))
      for m in range(4)]
check('F4 teeth: a non-closed direction (omega_34 += t x1) gives a nonzero divergence', any(v != 0 for v in dn))

print('[section G start %.0f s]' % (time.time() - T0), flush=True)
# ---------------- G
monos = [sp.Integer(1)] + list(X) + [X[i] * X[j] for i in range(4) for j in range(i, 4)]
hc = sp.symbols('hc0:%d' % (6 * len(monos)))
hit = iter(hc)
th = [sum(next(hit) * mo for mo in monos) for _ in range(6)]
Tg = sp.Matrix([[0, th[0], th[1], th[2]], [-th[0], 0, th[3], th[4]], [-th[1], -th[3], 0, th[5]], [-th[2], -th[4], -th[5], 0]])
rc = sp.symbols('rc0:%d' % len(monos))
rg = sum(c * mo for c, mo in zip(rc, monos))
neg = {x: -x for x in X}
fg = fields(Tg, rg, sp.expand)
fgI = fields(Tg.xreplace(neg), rg.xreplace(neg), sp.expand)
kapI, KI, BI = fgI
E0 = lambda M: M.applyfunc(sp.expand).is_zero_matrix
okK = E0(KI - fg[1].xreplace(neg))
okB = all(E0(BI[i] + g5 * fg[2][i].xreplace(neg) * g5) for i in range(4))
okBad = all(E0(g5 * fg[2][i] * g5 - fg[2][i]) for i in range(4))
okk2 = all(E0(kapI[i] - fg[0][i].xreplace(neg)) and E0(-g5 * fg[0][i].xreplace(neg) * g5 - fg[0][i].xreplace(neg))
           for i in range(4))
check('G1 general quadratic Theta: K[Theta(-x)](x) = K[Theta](-x) (dimension 0, even)', okK)
check('G2 general quadratic Theta: B[Theta(-x)](x) = -gamma5 B[Theta](-x) gamma5 (dimension 1, odd)', okB)
check('G3 Ad_gamma5 is the identity on the O_f first-order field (Clifford-even)', okBad)
check('G4 kernel symbol: kappa[Theta(-x)](x) = kappa[Theta](-x) = (I.kappa)(x) with S_I = gamma5 (dimension 0, even)', okk2)
check('G0 nonvacuity: B field nonzero for the general Theta', not all(E0(Bv) for Bv in fg[2]))
m_ = sp.Function('m')(*X)
ph = sp.Function('phi')(*X)
for lab, Z0 in (('mass m(x) 1', m_ * E4), ('Yukawa-type gamma5 phi(x)', ph * g5)):
    IZ = sp.simplify(LIFT['I'][1] * Z0.xreplace(neg) * LIFT['I'][1].inv())
    check('G5 teeth: zeroth-order kernel term %s (dimension 1) has I-parity +1, not -1' % lab,
          sp.simplify(IZ - Z0.xreplace(neg)).is_zero_matrix and not sp.simplify(IZ + Z0.xreplace(neg)).is_zero_matrix)

print('[section H start %.0f s]' % (time.time() - T0), flush=True)
# ---------------- H (numpy, entries in {0, +-1, +-i})
gn = [np.array(Gm.evalf(), dtype=complex) for Gm in G]
g5n = gn[0] @ gn[1] @ gn[2] @ gn[3]
px, py, pz, p0 = (np.array(m, dtype=complex) for m in ([[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]], [[1, 0], [0, 1]]))
kr = lambda *ms: __import__('functools').reduce(np.kron, ms)
rho6 = [kr(px, p0, p0), kr(py, p0, p0), kr(pz, px, p0), kr(pz, py, p0), kr(pz, pz, px), kr(pz, pz, py)]
I8 = np.eye(8)
Gam = [np.kron(gn[m], I8) for m in range(4)] + [np.kron(g5n, r) for r in rho6]
okc = all(np.allclose(Gam[a] @ Gam[b] + Gam[b] @ Gam[a], 2 * (a == b) * np.eye(32)) for a in range(10) for b in range(10))
G11 = np.eye(32, dtype=complex)
for a in range(10):
    G11 = G11 @ Gam[a]
G11 = G11 * (1j if not np.allclose(G11 @ G11, np.eye(32)) else 1)
check('H1 ten-dimensional Euclidean Clifford relations; Gamma11 squares to 1 and anticommutes with every Gamma^A',
      okc and np.allclose(G11 @ G11, np.eye(32)) and all(np.allclose(G11 @ g + g @ G11, 0) for g in Gam))
single = [Gam[0], G11 @ Gam[0]]
check('H2 both lifts of the single reflection X^1 -> -X^1 anticommute with Gamma11 (exchange the chiralities)',
      all(np.allclose(S @ G11 + G11 @ S, 0) for S in single))
Spair = Gam[0] @ Gam[4]
ok_pair = np.allclose(Spair @ G11 - G11 @ Spair, 0)
Lp = np.diag([-1, 1, 1, 1, -1, 1, 1, 1, 1, 1]).astype(float)
Si = np.linalg.inv(Spair)
sig = None
for s in (1, -1):
    if all(np.allclose(Si @ Gam[a] @ Spair, s * sum(Lp[a, c] * Gam[c] for c in range(10))) for a in range(10)):
        sig = s
check('H3 the lift of X^1 -> -X^1 paired with X^5 -> -X^5 commutes with Gamma11 and is a lift (sigma found)', ok_pair and sig is not None,
      'sigma = %s' % sig)
check('H4 paired lift = (gamma^1 gamma5) x rho^1', np.allclose(Spair, np.kron(gn[0] @ g5n, rho6[0])))
S4 = gn[0] @ g5n
S4i = np.linalg.inv(S4)
s4 = [s for s in (1, -1) if all(np.allclose(S4i @ gn[a] @ S4, s * np.diag([-1, 1, 1, 1])[a, a] * gn[a]) for a in range(4))][0]
okk = all(np.allclose(sig * Si @ np.kron(gn[a], I8) @ Spair, np.kron(s4 * S4i @ gn[a] @ S4, I8)) for a in range(4))
check('H5 kernel map of the paired lift on gamma^mu x 1_8 equals the four-dimensional kernel map of gamma^1 gamma5', okk)

print('SYM217 %s %d/%d' % ('PASS' if not FAIL else 'FAIL', len(PASS), len(PASS) + len(FAIL)))
sys.exit(0 if not FAIL else 1)
