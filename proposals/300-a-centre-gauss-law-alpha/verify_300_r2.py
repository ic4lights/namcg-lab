#!/usr/bin/env python3
"""Package 300 verification (round 2): Gauss-law covariance of the first-order CCR automorphism alpha_eps of item 212 (ii),
its centre, and the state/cut split with a centre.  Run from the repository root:

    python proposals/300-a-centre-gauss-law-alpha/verify_300.py            > .../verify_300.out
    python proposals/300-a-centre-gauss-law-alpha/verify_300.py --offdef   > .../verify_300_offdef.out

Conventions (appH items 209-212): y=(y1,y2,y3,y4), Theta^{12}=th1, Theta^{34}=th2, x^2 Euclidean time,
slice Pi={y2=0} with coordinates yS=(y1,y3,y4); background A_al = a_al cos(q.y), q1=0 (b2=0),
b = theta0 q/2, zeta = theta0 a; Xi_u = M_u S_b - S_{-b} M_u.
Linearised matrix gauge transformation of the fluctuation in A-variables:  dA = +(d lam + eps a Xi_s lam),
s = sin(q.y), i.e. dA = +D_eps lam with D_eps = d + eps a Xi_s on Pi (r2: sign fixed, pinned by A8 against
appH L850/L891, L2352, L2704 and L6174).  Symbolic and numerical outputs are checks, not proofs.
"""
import sys
import numpy as np
import sympy as sp
from scipy.linalg import expm, null_space, orth

OFFDEF = '--offdef' in sys.argv
FAILS = []


def check(name, ok, detail=''):
    print('%s %s %s' % ('PASS' if ok else 'FAIL', name, detail))
    if not ok:
        FAILS.append(name)


def ctrl(name, fired):
    print('CTRL-%s %s' % ('FIRED' if fired else 'DEAD', name))
    if not fired:
        FAILS.append('CTRL ' + name)


print('=== package 300 verify, %s parameter set ===' % ('OFF-DEFAULT' if OFFDEF else 'default'))

# ------------------------------------------------------------------------------------------------ A. symbolic
y1, y2, y3, y4 = sp.symbols('y1 y2 y3 y4', real=True)
Y = sp.Matrix([y1, y2, y3, y4])
t = sp.symbols('t12 t13 t14 t23 t24 t34', real=True)
TH = sp.Matrix([[0, t[0], t[1], t[2]], [-t[0], 0, t[3], t[4]], [-t[1], -t[3], 0, t[5]], [-t[2], -t[4], -t[5], 0]])
q = sp.Matrix(sp.symbols('q1:5', real=True))
k = sp.Matrix(sp.symbols('k1:5', real=True))
bvec = TH * q / 2


def star_exp(p, kk):
    """e^{ip.y} * e^{ik.y} for the Moyal product of Theta: phase exp(-(i/2) p.Theta.k)."""
    return sp.exp(sp.I * (p + kk).dot(Y)) * sp.exp(-sp.I * (p.T * TH * kk)[0] / 2)


# Plane-wave calculus: a function sum_K C_K e^{iK.y} is a dict {K (tuple of sympy exprs): C_K}.
def pw(K, C=1):
    return {tuple(sp.simplify(x) for x in K): sp.sympify(C)}


def add(*fs):
    out = {}
    for f in fs:
        for K, C in f.items():
            out[K] = out.get(K, 0) + C
    return out


def scal(a, f):
    return {K: a * C for K, C in f.items()}


def star(f, g):
    """Moyal product of plane-wave sums: e^{iP}*e^{iK} = e^{-(i/2) P.Theta.K} e^{i(P+K)}."""
    out = {}
    for P, C in f.items():
        for K, D in g.items():
            ph = sp.exp(-sp.I * (sp.Matrix(P).T * TH * sp.Matrix(K))[0] / 2)
            L_ = tuple(sp.simplify(a + b) for a, b in zip(P, K))
            out[L_] = out.get(L_, 0) + C * D * ph
    return out


def shift(f, c):
    """f(y + c)."""
    return {K: C * sp.exp(sp.I * sp.Matrix(K).dot(c)) for K, C in f.items()}


def mult(u, f):
    out = {}
    for P, C in u.items():
        for K, D in f.items():
            L_ = tuple(sp.simplify(a + b) for a, b in zip(P, K))
            out[L_] = out.get(L_, 0) + C * D
    return out


def Xi_pw(u, f, c):
    """Xi_u f = u f(y+c) - S_{-c}(u f)."""
    return add(mult(u, shift(f, c)), scal(-1, shift(mult(u, f), -c)))


def is_zero(f):
    return all(sp.simplify(sp.expand(sp.powsimp(sp.expand(C.rewrite(sp.exp))))) == 0 for C in f.values())


qt, kt = tuple(q), tuple(k)
mq = tuple(-x for x in q)
COS = add(pw(qt, sp.Rational(1, 2)), pw(mq, sp.Rational(1, 2)))
SIN = add(pw(qt, 1 / (2 * sp.I)), pw(mq, -1 / (2 * sp.I)))
F = pw(kt)
ok1 = is_zero(add(star(pw(qt), F), scal(-1, mult(pw(qt), shift(F, bvec))))) and \
    is_zero(add(star(F, pw(qt)), scal(-1, mult(pw(qt), shift(F, -bvec)))))
check('A1 e^{iqy}*f = e^{iqy} f(y+b), f*e^{iqy} = e^{iqy} f(y-b), b = Theta q/2 (general antisymmetric Theta)', ok1)
check('A1b q.b = 0 for every antisymmetric Theta', sp.simplify(q.dot(bvec)) == 0)
adc = scal(sp.I, add(star(COS, F), scal(-1, star(F, COS))))
ads = scal(sp.I, add(star(SIN, F), scal(-1, star(F, SIN))))
check('A2 i ad_{cos(q.y)} = -Xi_{sin(q.y)} on plane waves (exact, general Theta)', is_zero(add(adc, Xi_pw(SIN, F, bvec))))
check('A3 i ad_{sin(q.y)} = +Xi_{cos(q.y)} on plane waves (exact, general Theta)',
      is_zero(add(ads, scal(-1, Xi_pw(COS, F, bvec)))))
cvec = sp.Matrix(sp.symbols('c1:5', real=True))
ctrl('A2 teeth: a shift other than Theta q/2 breaks the identity', not is_zero(add(adc, Xi_pw(SIN, F, cvec))))

# slice-level symbols: b2 = 0 (q1 = 0), coordinates yS on Pi, generic functions
lam = sp.Function('lam')
hf = sp.Function('h')
s1, s3, s4 = sp.symbols('s1 s3 s4', real=True)      # slice coordinates y1, y3, y4
X3 = sp.Matrix([s1, s3, s4])
bs = sp.Matrix(sp.symbols('bS1 bS3 bS4', real=True))
qs = sp.Matrix(sp.symbols('qS1 qS3 qS4', real=True))
aS = sp.Matrix(sp.symbols('aS1 aS3 aS4', real=True))
cc = sp.symbols('c', real=True)
L = lambda v: lam(*v)
H = lambda v: hf(*v)
cs = lambda v: sp.cos(qs.dot(v))
ss = lambda v: sp.sin(qs.dot(v))


def XiS(u, f):
    return u(X3) * f(X3 + bs) - u(X3 - bs) * f(X3 - bs)


qb0 = {bs[0]: -(qs[1] * bs[1] + qs[2] * bs[2]) / qs[0]}      # impose qS.bS = 0
# A4 [d_nu, Xi_u] = Xi_{d_nu u}
ok = True
for i in range(3):
    lhs = sp.diff(XiS(H, L), X3[i]) - XiS(H, lambda v: sp.diff(L(X3), X3[i]).subs(dict(zip(X3, v))))
    rhs = XiS(lambda v: sp.diff(H(X3), X3[i]).subs(dict(zip(X3, v))), L)
    ok &= sp.simplify(sp.expand(lhs - rhs)) == 0
check('A4 [d_nu, Xi_u] = Xi_{d_nu u} (generic u, lambda)', ok)


def dL(i):
    return lambda v: sp.diff(L(X3), X3[i]).subs(dict(zip(X3, v)), simultaneous=True)


# A5 pure gauge on the slice, plane-wave lambda (complete): Xi_{c cos} d_nu lam = d_nu(Xi_{c cos} lam) + c q_nu Xi_sin lam
#    needs qS.bS = 0; with the 4D conventions qS.bS = q.b = 0 automatically when q1 = 0 (A7a)
TH3 = sp.Matrix([[0, sp.Symbol('u1'), sp.Symbol('u2')], [-sp.Symbol('u1'), 0, sp.Symbol('u3')],
                 [-sp.Symbol('u2'), -sp.Symbol('u3'), 0]])
kS3 = tuple(sp.symbols('kS1 kS3 kS4', real=True))
qS3 = tuple(qs)
bS3 = TH3 * qs / 2                                   # any antisymmetric slice form: qS.bS = 0
mqS3 = tuple(-x for x in qS3)
COS3 = add(pw(qS3, sp.Rational(1, 2)), pw(mqS3, sp.Rational(1, 2)))
SIN3 = add(pw(qS3, 1 / (2 * sp.I)), pw(mqS3, -1 / (2 * sp.I)))
LAM = pw(kS3)


def dpw(f, i):
    return {K: sp.I * K[i] * C for K, C in f.items()}


ok = True
for i in range(3):
    expr = add(Xi_pw(scal(cc, COS3), dpw(LAM, i), bS3), scal(-1, dpw(Xi_pw(scal(cc, COS3), LAM, bS3), i)),
               scal(-cc * qs[i], Xi_pw(SIN3, LAM, bS3)))
    ok &= is_zero(expr)
check('A5 Xi_{c cos(q.y)} intertwines d with d + eps c q Xi_sin (mu = Xi_{c cos} lam)', ok)
ok_t = True
for i in range(3):        # wrong amplitude: h = 2c cos(q.y) against the gauge mode a = c q
    expr = add(Xi_pw(scal(2 * cc, COS3), dpw(LAM, i), bS3), scal(-1, dpw(Xi_pw(scal(2 * cc, COS3), LAM, bS3), i)),
               scal(-cc * qs[i], Xi_pw(SIN3, LAM, bS3)))
    ok_t &= is_zero(expr)
ctrl('A5 teeth: h = 2c cos(q.y) against a = c q leaves a nonzero remainder (mu = Xi_h lam)', not ok_t)
print('    note: A5 is the commutator identity A4 with u = c cos(q.y); q.b = 0 enters through A2/A3, not A5')

# A6 layer identity: on B-b (y in R, y+b outside), curl of h d lam(.+b) - a s lam(.+b) equals
#     r_rho d_nu lam - r_nu d_rho lam - (q_rho a_nu - q_nu a_rho) cos lam, r = dh + a s
Vv = [H(X3) * sp.diff(L(X3 + bs), X3[i]) - aS[i] * ss(X3) * L(X3 + bs) for i in range(3)]
r = [sp.diff(H(X3), X3[i]) + aS[i] * ss(X3) for i in range(3)]
ok = True
for (rho, nu) in [(0, 1), (0, 2), (1, 2)]:
    curl = sp.diff(Vv[nu], X3[rho]) - sp.diff(Vv[rho], X3[nu])
    target = (r[rho] * sp.diff(L(X3 + bs), X3[nu]) - r[nu] * sp.diff(L(X3 + bs), X3[rho])
              - (qs[rho] * aS[nu] - qs[nu] * aS[rho]) * cs(X3) * L(X3 + bs))
    ok &= sp.simplify(sp.expand(curl - target)) == 0
check('A6 curl on the layer = r^d lam - (q^a) cos lam, r = dh + a sin(q.y)', ok)

# A7 mode algebra: q1=0; with qS=(q1,q3,q4) != 0 <=> (b3,b4) != 0; a_S = c q_S and zeta_J = 2c b_J  =>  a = c q
th1, th2 = sp.symbols('th1 th2', nonzero=True, real=True)
T0 = sp.Matrix([[0, th1, 0, 0], [-th1, 0, 0, 0], [0, 0, 0, th2], [0, 0, -th2, 0]])
a4 = sp.Matrix(sp.symbols('a1:5', real=True))
q4 = sp.Matrix([0, sp.Symbol('q2', real=True), sp.Symbol('q3', real=True), sp.Symbol('q4', real=True)])
b4 = T0 * q4 / 2
z4 = T0 * a4
J = [0, 2, 3]
S = [0, 2, 3]
check('A7a b2 = 0 when q1 = 0', sp.simplify(b4[1]) == 0)
check('A7b (b3,b4) = (th2 q4/2, -th2 q3/2): b_J has a component off e1 iff (q3,q4) != 0',
      sp.simplify(b4[2] - th2 * q4[3] / 2) == 0 and sp.simplify(b4[3] + th2 * q4[2] / 2) == 0)
eqs = [a4[i] - cc * q4[i] for i in S] + [z4[j] - 2 * cc * b4[j] for j in J]
sol = sp.solve(eqs, list(a4), dict=True)
check('A7c a_S = c q_S and zeta_J = 2c b_J force a = c q (F = 0)',
      len(sol) == 1 and all(sp.simplify(sol[0][a4[i]] - cc * q4[i]) == 0 for i in range(4)))
sol_g = sp.solve([a4[i] - cc * q4[i] for i in S], [a4[0], a4[2], a4[3]], dict=True)
ctrl('A7c teeth: a_S = c q_S alone leaves a2 free (electric-only modes)', a4[1] not in sol_g[0])
# zeta_J of a = c q + a2' e2 : zeta_J - 2c b_J = a2' th1 e1
a2p = sp.Symbol('a2p', real=True)
z_el = T0 * (cc * q4 + a2p * sp.Matrix([0, 1, 0, 0]))
v = sp.Matrix([z_el[j] - 2 * cc * b4[j] for j in J])
check('A7d electric-only mode: zeta_J - 2c b_J = (th1 a2p, 0, 0)', sp.simplify(v - sp.Matrix([th1 * a2p, 0, 0])) == sp.zeros(3, 1))

# A8 sign of the linearised gauge action in the A-variables, pinned to the book's conventions:
#   Moyal bracket  [f,g]_* = i{f,g} + ...  with {f,g} = Theta^{mu nu} d_mu f d_nu g   (appH L850/L891)
#   map            delta a = {x,lam} = Theta d lam  |->  delta A = -d lam,  A_nu = a^mu omega_{mu nu}   (appH L6174)
#   background     X^mu = y^mu + eps Theta^{mu nu} A^bg_nu,  A^bg = a cos(q.y)   (symbol of X, appH L2704)
#   gauge action   delta a^mu = i[X^mu, lam]_*   (Faddeev--Popov convention, appH L2352)
# Claim: delta A_nu = +(d_nu lam + eps a_nu Xi_sin lam) for every nu (i.e. delta A = +D_eps lam), not -D_eps lam.
print('--- A8. sign of delta A against the book conventions (%s Theta) ---' % ('general' if OFFDEF else 'block'))
THg = TH if OFFDEF else T0
ps = sp.Matrix(sp.symbols('p1:5', real=True))
amp = sp.Matrix(sp.symbols('A1:5', real=True))
eps_ = sp.Symbol('eps', real=True)
lamK = tuple(k)
LAMpw = pw(lamK)
tt = sp.Symbol('tt', positive=True)


def star_TH(f, g, T):
    out = {}
    for P, C in f.items():
        for K, D in g.items():
            ph = sp.exp(-sp.I * (sp.Matrix(P).T * T * sp.Matrix(K))[0] / 2)
            L_ = tuple(sp.simplify(a_ + b_) for a_, b_ in zip(P, K))
            out[L_] = out.get(L_, 0) + C * D * ph
    return out


def comm_y(mu, T):
    """[y^mu, e^{iky}]_* from the Moyal phase: y^mu = -i d/dp_mu e^{ipy} at p = 0 (coefficient of e^{iky})."""
    def ph(sign):
        return sp.exp(-sp.I * sign * (ps.T * T * k)[0] / 2)
    e1 = -sp.I * sp.diff(ph(1) - ph(-1), ps[mu])     # y*f - f*y, the e^{i(p+k)y} prefactors cancel at p = 0
    return sp.simplify(e1.subs({p_: 0 for p_ in ps}))


# (0) convention pin of the Moyal bracket: coefficient of tt in [e^{ipy}, e^{iky}]_{*, tt Theta} is i{f,g}
c_br = sp.series(sp.exp(-sp.I * tt * (ps.T * THg * k)[0] / 2) - sp.exp(-sp.I * tt * (k.T * THg * ps)[0] / 2),
                 tt, 0, 2).removeO().coeff(tt)
pb = sum(THg[m_, n_] * (sp.I * ps[m_]) * (sp.I * k[n_]) for m_ in range(4) for n_ in range(4))
check('A8a Moyal phase exp(-(i/2)p.Theta.k) gives [f,g]_* = i{f,g} + ... (L850/L891)', sp.simplify(c_br - sp.I * pb) == 0)
c_flip = sp.series(sp.exp(sp.I * tt * (ps.T * THg * k)[0] / 2) - sp.exp(sp.I * tt * (k.T * THg * ps)[0] / 2),
                   tt, 0, 2).removeO().coeff(tt)
ctrl('A8a teeth: the opposite phase exp(+(i/2)p.Theta.k) gives -i{f,g}', sp.simplify(c_flip - sp.I * pb) != 0)
# (1) convention pin of the map: omega with Theta^{mu rho} omega_{mu nu} = -delta^rho_nu (L6174: Theta d lam |-> -d lam)
om = THg.inv()
check('A8b omega = Theta^{-1} realises L6174: (Theta d lam)^mu omega_{mu nu} = -d_nu lam',
      sp.simplify(THg.T * om + sp.eye(4)) == sp.zeros(4, 4))
ctrl('A8b teeth: omega = -Theta^{-1} realises Theta d lam |-> +d lam instead',
     sp.simplify(THg.T * (-om) + sp.eye(4)) != sp.zeros(4, 4))
# (2) delta a^mu = i[X^mu, lam]_* on lam = e^{iky}, first order in eps; coefficients of plane waves
Abg = [scal(amp[n_], add(pw(qt, sp.Rational(1, 2)), pw(mq, sp.Rational(1, 2)))) for n_ in range(4)]
def delta_A(Tstar):
    """delta A_nu from delta a^mu = i[X^mu, lam], X = y + eps THg A^bg, star product of Tstar, map omega."""
    da = []
    for mu in range(4):
        zero_order = {lamK: sp.I * comm_y(mu, Tstar)}
        first = {}
        for n_ in range(4):
            if THg[mu, n_] != 0:
                cm = add(star_TH(Abg[n_], LAMpw, Tstar), scal(-1, star_TH(LAMpw, Abg[n_], Tstar)))
                first = add(first, scal(sp.I * eps_ * THg[mu, n_], cm))
        da.append(add(zero_order, first))
    out = [{} for _ in range(4)]
    for nu in range(4):
        for mu in range(4):
            if om[mu, nu] != 0:
                out[nu] = add(out[nu], scal(om[mu, nu], da[mu]))
    return out


dA = delta_A(THg)
bT = THg * q / 2
SINq = add(pw(qt, 1 / (2 * sp.I)), pw(mq, -1 / (2 * sp.I)))
Dlam = [add({lamK: sp.I * k[nu]}, scal(eps_ * amp[nu], Xi_pw(SINq, LAMpw, bT)))
        for nu in range(4)]
plus = all(is_zero(add(dA[nu], scal(-1, Dlam[nu]))) for nu in range(4))
minus = all(is_zero(add(dA[nu], Dlam[nu])) for nu in range(4))
check('A8c delta A_nu = +(d_nu lam + eps a_nu Xi_sin lam) for all four nu: delta A = +D_eps lam', plus)
ctrl('A8c teeth: the relation delta A = -D_eps lam fails', not minus)
# tooth on the convention: with the opposite map (omega -> -omega) the sign flips, so A8c is decided by L6174
dA_flip = [scal(-1, f) for f in dA]
ctrl('A8c teeth: the opposite map convention gives -D_eps lam, not +D_eps lam',
     all(is_zero(add(dA_flip[nu], Dlam[nu])) for nu in range(4))
     and not all(is_zero(add(dA_flip[nu], scal(-1, Dlam[nu]))) for nu in range(4)))
# tooth on the bracket convention: the opposite Moyal phase ([f,g]_* = -i{f,g}) also flips the sign
dA_ph = delta_A(-THg)
ctrl('A8c teeth: the opposite Moyal phase gives -D_eps lam, so A8c is decided by L850/L891 as well',
     all(is_zero(add(dA_ph[nu], Dlam[nu])) for nu in range(4)))

# ------------------------------------------------------------------------------------------------ B. Fourier
print('--- B. componentwise intertwiners, Fourier sector k -> k+q on the slice ---')
rng = np.random.default_rng(300 + (7 if OFFDEF else 0))
th1v, th2v = (0.7, 1.9) if OFFDEF else (1.0, 0.5)


def mode(qv, av):
    """slice data: qS, aS, bS for q=(0,q2,q3,q4) and a=(a1..a4)."""
    T = np.array([[0, th1v, 0, 0], [-th1v, 0, 0, 0], [0, 0, 0, th2v], [0, 0, -th2v, 0]])
    b = T @ qv / 2
    assert abs(b[1]) < 1e-15
    return qv[S], av[S], b[S], T @ av


def sector_residual(qS, aS, bS, kS):
    """least-squares residual of  i X kS - i m (kS+qS) = aS sin(k.b)  over complex X, m (componentwise Xi)."""
    A = np.array([1j * kS, -1j * (kS + qS)]).T
    rhs = aS * np.sin(kS @ bS)
    sol, *_ = np.linalg.lstsq(A, rhs, rcond=None)
    return np.linalg.norm(A @ sol - rhs) / max(np.linalg.norm(rhs), 1e-300), np.linalg.norm(rhs)


qv = np.array([0.0, 0.4, 1.3, -0.8]) if not OFFDEF else np.array([0.0, -1.1, 0.35, 2.2])
cases = {
    'pure gauge a=cq': 0.9 * qv,
    'electric-only a=cq+a2 e2': 0.9 * qv + np.array([0, 0.6, 0, 0]),
    'magnetic a1!=0': 0.9 * qv + np.array([0.5, 0, 0, 0]),
    'magnetic aS not || qS': np.array([0.0, 0.2, -0.7, 0.4]),
}
res = {}
for name, av in cases.items():
    qS, aS, bS, _ = mode(qv, av)
    rs = []
    for _ in range(400):
        kS = rng.normal(size=3) * 2.0
        rr, nr = sector_residual(qS, aS, bS, kS)
        if nr > 1e-3:
            rs.append(rr)
    res[name] = (min(rs), max(rs))
    print('    %-28s relative residual over 400 k: min %.3e max %.3e' % (name, min(rs), max(rs)))
check('B1 pure gauge: componentwise intertwiner exists in every sector', res['pure gauge a=cq'][1] < 1e-12)
check('B2 electric-only: the D-part intertwines componentwise (Gauss part only)', res['electric-only a=cq+a2 e2'][1] < 1e-12)
check('B3 magnetic a1!=0: no componentwise intertwiner (residual bounded below on generic k)',
      res['magnetic a1!=0'][0] > 1e-6)
check('B4 magnetic aS not || qS: no componentwise intertwiner', res['magnetic aS not || qS'][0] > 1e-6)
# explicit pure-gauge matrix elements X = m = i c sin(k.b)
qS, aS, bS, _ = mode(qv, 0.9 * qv)
kS = rng.normal(size=3)
Xv = 1j * 0.9 * np.sin(kS @ bS)
check('B5 pure gauge: X = m = i c sin(k.b) (the k->k+q element of Xi_{c cos}) solves the sector',
      np.linalg.norm(1j * Xv * kS - 1j * Xv * (kS + qS) - aS * np.sin(kS @ bS)) < 1e-14)
# qS = 0 : sin(qS.yS)=0 on Pi, so D_1 = 0 on the slice
qv0 = np.array([0.0, 1.0, 0.0, 0.0])
qS0, aS0, bS0, _ = mode(qv0, np.array([0.3, -0.2, 0.5, 0.1]))
check('B6 qS = 0: b = (th1 q2/2) e1 lies in Pi and D_1 = a Xi_{sin(0)} = 0 on Pi',
      np.allclose(qS0, 0) and abs(bS0[0] - th1v * 0.5) < 1e-15 and np.allclose(bS0[1:], 0))
# Coulomb intertwiner (component-mixing) on a truncated ladder k0 + j q, j=-Jm..Jm
Jm = 6
qS, aS, bS, _ = mode(qv, cases['magnetic aS not || qS'])
k0 = rng.normal(size=3)
ks = [k0 + j * qS for j in range(-Jm, Jm + 1)]
n = len(ks)
G = np.zeros((3 * n, n), complex)                 # gradient: lam_j -> i k_j lam_j
for j in range(n):
    G[3 * j:3 * j + 3, j] = 1j * ks[j]
XiS_m = np.zeros((n, n), complex)                 # Xi_s on the ladder: k -> k+q coeff sin(k.b), k -> k-q coeff -sin(k.b)
for j in range(n):
    sk = np.sin(ks[j] @ bS)
    if j + 1 < n:
        XiS_m[j + 1, j] += sk
    if j - 1 >= 0:
        XiS_m[j - 1, j] += -sk
Rvec = np.zeros((3 * n, n), complex)
for j in range(n):
    for i in range(n):
        Rvec[3 * i:3 * i + 3, j] = aS * XiS_m[i, j]
Delta = G.conj().T @ G
K = Rvec @ np.linalg.inv(Delta) @ G.conj().T
N0 = K - K.conj().T
lhs = N0 @ G - Rvec                               # must lie in range(G) column by column
Pg = G @ np.linalg.pinv(G)
resid = np.linalg.norm(lhs - Pg @ lhs) / np.linalg.norm(lhs)
check('B7 Coulomb intertwiner N0 = K - K^dag (K = [Xi_r] Delta^-1 d^dag) is anti-Hermitian and N0 d lam - Xi_r lam is a gradient',
      np.allclose(N0, -N0.conj().T) and resid < 1e-12, 'resid %.1e' % resid)
# teeth: K alone (not antisymmetrised by the Coulomb map) with an axial potential fails antisymmetry+gradient
Lax = np.zeros((n, 3 * n), complex)
for j in range(n):
    Lax[j, 3 * j + 1] = 1.0 / (1j * ks[j][1])      # lam = (d_3 lam)/(i k_3): an axial left inverse of d
Kax = Rvec @ Lax
Nax = Kax - Kax.conj().T
la = Nax @ G - Rvec
resid_ax = np.linalg.norm(la - Pg @ la) / np.linalg.norm(la)
ctrl('B7 teeth: axial left inverse instead of Coulomb leaves a non-gradient remainder', resid_ax > 1e-3)

# ------------------------------------------------------------------------------------------------ C. Poisson layer
print('--- C. cut compatibility on a strictly convex R at leading order in |b| ---')


def ellipsoid_normals(ax, m=4000):
    u = rng.normal(size=(m, 3))
    u /= np.linalg.norm(u, axis=1, keepdims=True)
    z = u * ax
    n = u / ax
    n /= np.linalg.norm(n, axis=1, keepdims=True)
    return z, n


ax = np.array([1.3, 0.8, 1.0]) if not OFFDEF else np.array([0.6, 1.7, 1.1])
z, nrm = ellipsoid_normals(ax)
for name, av in [('pure gauge', 0.9 * qv), ('electric-only', 0.9 * qv + np.array([0, 0.6, 0, 0])),
                 ('zeta_J = 2c\' b_J, c\' != c', None)]:
    qS, aS, bS, zeta = mode(qv, 0.9 * qv if av is None else av)
    c = 0.9
    vJ = zeta[J] - 2 * c * bS if av is not None else 2 * (1.4 - c) * bS
    bn = nrm @ bS
    out = bn > 0.3 * np.linalg.norm(bS)                     # outward part, away from tangency
    g = np.cos(z @ qS) * (nrm @ vJ) / bn
    spread = g[out].max() - g[out].min()
    print('    %-26s cos(q.z) v.n/(b.n) on the outward part: min %.4f max %.4f' % (name, g[out].min(), g[out].max()))
    if name == 'pure gauge':
        check('C1 pure gauge: v = zeta_J - 2c b_J = 0, the condition holds', spread < 1e-12)
    else:
        check('C2 %s: the function is not constant on the connected outward part' % name, spread > 1e-2)
        if name.startswith('zeta'):
            cq = np.cos(z[out] @ qS)
            ctrl('C2 %s teeth: cos(q.z) is not constant on the outward part' % name, cq.max() - cq.min() > 1e-2)
        else:
            ctrl('C2 %s teeth: v.n changes sign on the outward part' % name,
                 np.any((nrm[out] @ vJ) > 0) and np.any((nrm[out] @ vJ) < 0))

# ------------------------------------------------------------------------------------------------ D. finite toy
print('--- D. quasi-free entropy with a centre: state/cut split and the constraint term ---')


def sfun(nu):
    nu = np.maximum(nu, 0.5 + 1e-15)
    return np.sum((nu + 0.5) * np.log(nu + 0.5) - np.where(nu > 0.5 + 1e-14, (nu - 0.5) * np.log(nu - 0.5), 0.0))


def gauss_cov(Km):
    w, U = np.linalg.eigh(Km)
    return 0.5 * U @ np.diag(w ** -0.5) @ U.T, 0.5 * U @ np.diag(w ** 0.5) @ U.T


def entropy_with_centre(Km, O, P0, D):
    """Fields smeared in F = range(Phat) & range(D)^perp, momenta in range(Phat); centre Z = Phat range(D).
    Returns (classical, quantum) parts, classical = 1/2 log det(2 pi e Gamma_ZZ) in an L2-orthonormal basis of Z."""
    Gff, Gpp = gauss_cov(Km)
    U = O @ orth(P0)                                  # ONB of range(Phat)
    Nn = null_space(D.T @ U)
    F = U @ Nn                                        # ONB of F (= G' as a subspace)
    Zb = U @ orth(U.T @ D) if D.shape[1] else np.zeros((len(Km), 0))
    Gq = np.block([[F.T @ Gff @ F, np.zeros((F.shape[1], F.shape[1]))],
                   [np.zeros((F.shape[1], F.shape[1])), F.T @ Gpp @ F]])
    if Zb.shape[1]:
        GZZ = Zb.T @ Gpp @ Zb
        GQZ = np.vstack([np.zeros((F.shape[1], Zb.shape[1])), F.T @ Gpp @ Zb])
        Gc = Gq - GQZ @ np.linalg.solve(GZZ, GQZ.T)
        cl = 0.5 * np.log(np.linalg.det(2 * np.pi * np.e * GZZ))
    else:
        Gc, cl = Gq, 0.0
    p = F.shape[1]
    A = F.T @ F                                       # [phi(f_i), pi(g_j)] = i f_i.g_j with g = f
    Om = np.block([[np.zeros((p, p)), A], [-A.T, np.zeros((p, p))]])
    nu = np.abs(np.linalg.eigvals(np.linalg.solve(Om, Gc)))
    nu = np.sort(nu)[::2]
    return cl, sfun(nu)


def toy(seed, m, p0, g, h, mode_, delta=0.0):
    r = np.random.default_rng(seed)
    Mx = r.normal(size=(m, m))
    Km = Mx @ Mx.T + m * np.eye(m) * 0.3
    K1 = r.normal(size=(m, m)); K1 = K1 + K1.T
    Xi = r.normal(size=(m, m)); Xi = Xi - Xi.T
    P0 = np.diag([1.0] * p0 + [0.0] * (m - p0))
    D0 = r.normal(size=(m, g))
    if mode_ == 'intertwined':
        Mg = r.normal(size=(g, g))
        D1 = Xi @ D0 - D0 @ Mg + delta * r.normal(size=(m, g))
    else:
        D1 = r.normal(size=(m, g))
    O = lambda e: expm(e * Xi)
    SA = lambda e: entropy_with_centre(Km + e * K1, O(e), P0, D0 + e * D1)
    SB = lambda e: entropy_with_centre(Km + e * K1, O(e), P0, O(e) @ D0)
    Sst = lambda e: entropy_with_centre(Km + e * K1, np.eye(m), P0, D0)
    Kp = lambda e: O(e).T @ Km @ O(e)                  # pulled-back state at fixed cut: covariance of K conjugated
    Scut = lambda e: entropy_with_centre(Kp(e), np.eye(m), P0, D0)
    d = lambda f: tuple((np.array(f(h)) - np.array(f(-h))) / (2 * h))
    dA, dB, dst, dcut = d(SA), d(SB), d(Sst), d(Scut)
    return np.array(dA), np.array(dB), np.array(dst), np.array(dcut)


sizes = [(12, 6, 3), (10, 5, 2), (14, 8, 3)] if not OFFDEF else [(16, 7, 4), (9, 6, 1), (13, 5, 4)]
hs = [1e-5] if not OFFDEF else [3e-6]
for (m, p0, g) in sizes:
    for seed in (1, 2):
        for h in hs:
            dA, dB, dst, dcut = toy(seed, m, p0, g, h, 'intertwined')
            split = abs(dB.sum() - (dst.sum() + dcut.sum()))
            third = dA - dB
            check('D1 m=%d p0=%d g=%d seed=%d: S_B obeys the two-term split (state + cut)' % (m, p0, g, seed),
                  split < 1e-6 * max(1, abs(dB.sum())), 'dS_B %.6f state %.6f cut %.6f' % (dB.sum(), dst.sum(), dcut.sum()))
            check('D2 m=%d p0=%d g=%d seed=%d: intertwined generators: constraint term vanishes' % (m, p0, g, seed),
                  np.all(np.abs(third) < 1e-6), 'classical %.2e quantum %.2e' % tuple(third))
            dA, dB, dst, dcut = toy(seed, m, p0, g, h, 'generic')
            third = dA - dB
            check('D3 m=%d p0=%d g=%d seed=%d: generic generators: constraint term nonzero' % (m, p0, g, seed),
                  np.abs(third).sum() > 1e-3, 'classical %.4f quantum %.4f' % tuple(third))
# teeth: perturbing an intertwined D1 by delta * random gives a constraint term linear in delta
vals = []
for dl in (1e-1, 1e-2, 1e-3):
    dA, dB, *_ = toy(5, 12, 6, 3, 1e-6, 'intertwined', delta=dl)
    vals.append(np.abs(dA - dB).sum())
ratio = (vals[0] / vals[1], vals[1] / vals[2])
check('D4 constraint term ~ delta (ratios over decades %.2f, %.2f)' % ratio, all(8 < x < 12 for x in ratio))
ctrl('D4 teeth: delta = 0.1 gives a nonzero constraint term', vals[0] > 1e-4)
# sanity: with no constraint the toy entropy equals the standard restricted-Gaussian entropy
r = np.random.default_rng(9)
Mx = r.normal(size=(8, 8)); Km = Mx @ Mx.T + 2 * np.eye(8)
Gff, Gpp = gauss_cov(Km)
ref = sfun(np.sqrt(np.linalg.eigvals(Gff[:4, :4] @ Gpp[:4, :4]).real))
cl, qu = entropy_with_centre(Km, np.eye(8), np.diag([1.0] * 4 + [0.0] * 4), np.zeros((8, 0)))
check('D5 sanity: no constraint -> standard entropy of the restricted Gaussian state', abs(qu - ref) < 1e-10 and cl == 0,
      '%.10f vs %.10f' % (qu, ref))

print('SUMMARY: %d FAIL' % len(FAILS))
if FAILS:
    print('FAILED: ' + '; '.join(FAILS))
