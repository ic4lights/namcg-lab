# -*- coding: utf-8 -*-
"""Verification for proposal 218 (Problem B): which pairing gives the conjugate of the half-space state.

Sections
  A  orientation lemma: (anti)linear (anti)automorphisms of a nondegenerate 4d Weyl algebra induce det M = +1
     on the generators (Pf identity); 2d control allows a single reflection; P2 is neither symplectic nor
     anti-symplectic for the block; Poisson-limit radial block version.
  B  gradient lemma: N(x) maps every gradient to a gradient iff N = c 1 with c constant.
  C  gauge-covariance lemma on the radial block class: L = Theta P2 Theta(P2 x)^{-1} = P1; images of the gauge
     generator under P (R_pi Theta) and under the chart alone (Theta P2, not antisymmetric); pure gauge -> pure gauge
     for L = +-P1 only; general constant Theta: L orthogonal iff P2 is an isometry of G (control).
  D  emergent reading: with A_nu = a^mu omega_{mu nu}, P_* is the pullback of one-forms; P is the pullback composed
     with the rotation by pi of (A_1, A_2); field strengths map to field strengths only under +-P_*.
  E  constant block, momentum space: Maxwell part invariant under P_* and not under P or the chart alone; the
     alpha=1 sum (Maxwell + gauge fixing) invariant under all three.
  F  Dirac reflected two-point form at constant block: PSD for Gamma_n = gamma_mu Theta^{mu 2}/|dx^2|_G (a lift of
     P_*), indefinite for gamma_5 Gamma_n, non-Hermitian for the lifts gamma^2, gamma_5 gamma^2 of P; both signs of
     theta_1.
  G  connection: reflected two-point form of the field strengths PSD under P_*, negative semidefinite under -P_*,
     not PSD without the reflection signs; component form at alpha=1 indefinite under P_* (a^1 negative).
Run: python proposals/218-b-halfspace-conjugation/sym218.py      (expected last line: SYM218 PASS <n>/<n>)
"""
import random, sys
import sympy as sp
import numpy as np

sys.dont_write_bytecode = True
RES = []
def check(name, ok):
    RES.append((name, bool(ok)))
    print(('PASS ' if ok else 'FAIL ') + name)

def pf4(M):
    return M[0, 1]*M[2, 3] - M[0, 2]*M[1, 3] + M[0, 3]*M[1, 2]

# ---------------- A: orientation lemma ----------------
Ms = sp.Matrix(4, 4, sp.symbols('m0:16'))
t = sp.symbols('t0:6')
Th = sp.Matrix([[0, t[0], t[1], t[2]], [-t[0], 0, t[3], t[4]], [-t[1], -t[3], 0, t[5]], [-t[2], -t[4], -t[5], 0]])
check('A1 Pf(M Th M^T) = det(M) Pf(Th) for general 4x4 M, Th', sp.expand(pf4(Ms*Th*Ms.T) - Ms.det()*pf4(Th)) == 0)
check('A2 Pf(-Th) = Pf(Th) in 4d, so M Th M^T = +-Th forces det M = 1', sp.expand(pf4(-Th) - pf4(Th)) == 0)
a2 = sp.symbols('a2')
Th2 = sp.Matrix([[0, a2], [-a2, 0]]); R2 = sp.diag(1, -1)
check('A3 control 2d: diag(1,-1) is anti-symplectic with det -1 (single reflection allowed in 2d)',
      sp.simplify(R2*Th2*R2.T + Th2) == sp.zeros(2) and R2.det() == -1)
th1, th2 = sp.symbols('theta1 theta2', nonzero=True)
Tb = sp.Matrix([[0, th1, 0, 0], [-th1, 0, 0, 0], [0, 0, 0, th2], [0, 0, -th2, 0]])
P1, P2 = sp.diag(-1, 1, 1, 1), sp.diag(1, -1, 1, 1)
check('A4 block: P2 Tb P2^T is neither Tb nor -Tb', (P2*Tb*P2.T - Tb) != sp.zeros(4) and (P2*Tb*P2.T + Tb) != sp.zeros(4))
rng = np.random.default_rng(218)
from scipy.linalg import expm
okA5 = True
for _ in range(20):
    tv = rng.normal(size=2); Tn = np.array([[0, tv[0], 0, 0], [-tv[0], 0, 0, 0], [0, 0, 0, tv[1]], [0, 0, -tv[1], 0]])
    S = rng.normal(size=(4, 4)); S = S + S.T
    M = expm(Tn @ S)
    T = np.diag([1, -1, 1, -1])
    okA5 &= np.allclose(M @ Tn @ M.T, Tn, atol=1e-8) and abs(np.linalg.det(M) - 1) < 1e-8
    Ma = M @ T
    okA5 &= np.allclose(Ma @ Tn @ Ma.T, -Tn, atol=1e-8) and abs(np.linalg.det(Ma) - 1) < 1e-8
check('A5 random symplectic exp(Th S) and anti-symplectic exp(Th S) diag(1,-1,1,-1): det = +1 (20 draws)', okA5)
x1, x2, x3, x4 = X = sp.symbols('x1:5', real=True)
F = sp.Function('F'); b = sp.Function('b')
r2 = x1**2 + x2**2
def Theta_rb(x):
    y1, y2, y3, y4 = x
    f = F(y1**2 + y2**2); bb = b(y3, y4)
    return sp.Matrix([[0, 1/f, 0, 0], [-1/f, 0, 0, 0], [0, 0, 0, 1/bb], [0, 0, -1/bb, 0]])
TH = Theta_rb(X); Px = (x1, -x2, x3, x4); THP = Theta_rb(Px)
img = P2*THP*P2.T
check('A6 radial block: chart reflection maps Theta (chart-chart) to Theta with Theta^12 reversed only (not +-Theta)',
      sp.simplify(img[0, 1] + TH[0, 1]) == 0 and sp.simplify(img[2, 3] - TH[2, 3]) == 0)

# ---------------- B: gradient lemma ----------------
n = sp.Matrix(4, 4, sp.symbols('n0:16'))
eqs = []
for k in range(4):
    for l in range(k, 4):
        H = sp.zeros(4); H[k, l] += 1; H[l, k] += 1
        NH = n*H
        eqs += list(NH - NH.T)
sol = sp.solve(eqs, list(n), dict=True)[0]
nsol = n.subs(sol)
free = sorted(nsol.free_symbols, key=str)
check('B1 pointwise: N H symmetric for all symmetric H  =>  N = c 1', len(free) == 1 and sp.simplify(nsol - free[0]*sp.eye(4)) == sp.zeros(4))
c = sp.Function('c')(*X)
mu = sp.Function('mu')(*X)
v = sp.Matrix([c*sp.diff(mu, xi) for xi in X])
curl = [sp.expand(sp.diff(v[j], X[i]) - sp.diff(v[i], X[j])) for i in range(4) for j in range(4)]
lin = []
for xk in X:
    lin += [sp.expand(e.subs(mu, xk).doit()) for e in curl]
dc = sp.symbols('dc0:4')
lin_s = [sp.expand(e.subs({sp.Derivative(c, X[q]): dc[q] for q in range(4)})) for e in lin]
sol2 = sp.solve([e for e in lin_s if e != 0], dc, dict=True)
check('B2 N = c(x) 1 maps every gradient to a closed form  =>  dc = 0 (c constant)', sol2 == [{dc[0]: 0, dc[1]: 0, dc[2]: 0, dc[3]: 0}])

# ---------------- C: gauge-covariance lemma ----------------
Lstar = sp.simplify(TH*P2*THP.inv())
check('C1 radial block: Theta(x) P2 Theta(P2 x)^{-1} = P1 = diag(-1,1,1,1) for general F, b', sp.simplify(Lstar - P1) == sp.zeros(4))
Rpi = sp.diag(-1, -1, 1, 1)
check('C2 P (L=P2): image L Theta(P2x) P2 of the gauge generator = R_pi Theta (Theta^12 reversed)', sp.simplify(P2*THP*P2 - Rpi*TH) == sp.zeros(4))
CA = sp.simplify(THP*P2)
check('C3 chart alone (L=1): image Theta P2 is not antisymmetric', sp.simplify(CA + CA.T) != sp.zeros(4))
lam = sp.Function('lam')
def grad(f):
    return sp.Matrix([sp.diff(f, xi) for xi in X])
def image_of_gauge(L):
    lamP = lam(*Px)
    a = TH*grad(lam(*X))
    aP = a.subs({x2: -x2}, simultaneous=True)
    return sp.simplify(L*aP), lamP
for name, L, expect in (('P_* (L=P1)', P1, True), ('-P_* (L=-P1)', -P1, True), ('P (L=P2)', P2, False), ('chart alone (L=1)', sp.eye(4), False)):
    ap, lamP = image_of_gauge(L)
    w = sp.simplify(TH.inv()*ap)
    curlw = [sp.simplify(sp.diff(w[j], X[i]) - sp.diff(w[i], X[j])) for i in range(4) for j in range(i+1, 4)]
    closed = all(cc == 0 for cc in curlw)
    check('C4 pure gauge Theta d lam -> pure gauge under %s: %s' % (name, expect), closed == expect)
lam_c = sp.sin(x1*x2 + x3) + x2**3*x4 + sp.exp(x1 - x2**2*x3) + x2*x4**2
a_c = TH*grad(lam_c)
ap_c = P1*a_c.subs({x2: -x2}, simultaneous=True)
_d5 = ap_c - TH*grad(lam_c.subs({x2: -x2}, simultaneous=True))
check('C5 under P_* the image of Theta d lam is Theta d(lam o P2) exactly (explicit lam)', all(sp.simplify(sp.expand(e)) == 0 for e in _d5))
random.seed(218)
okC6 = 0; okC7 = 0
for _ in range(12):
    while True:
        e = [sp.Rational(random.randint(-9, 9), random.randint(1, 5)) for _ in range(6)]
        Tg = sp.Matrix([[0, e[0], e[1], e[2]], [-e[0], 0, e[3], e[4]], [-e[1], -e[3], 0, e[5]], [-e[2], -e[4], -e[5], 0]])
        if Tg.det() != 0:
            break
    L = Tg*P2*Tg.inv()
    Ginv = Tg.T*Tg
    orth = sp.simplify(L.T*L - sp.eye(4)) == sp.zeros(4)
    iso = sp.simplify(P2*Ginv*P2 - Ginv) == sp.zeros(4)
    okC6 += (orth == iso)
    okC7 += (sp.simplify(L*L - sp.eye(4)) == sp.zeros(4))
check('C6 general constant Theta: L = Theta P2 Theta^{-1} is orthogonal iff P2 is an isometry of G (12 draws)', okC6 == 12)
check('C7 general constant Theta: L is an involution (12 draws)', okC7 == 12)

# ---------------- D: emergent reading in A = a omega ----------------
om = sp.simplify(TH.inv())
avec = sp.Matrix([sp.Function('a%d' % i)(*X) for i in range(1, 5)])
def A_of(a):
    return sp.Matrix([sum(a[m]*om[m, nu] for m in range(4)) for nu in range(4)])
A = A_of(avec)
Apull = sp.Matrix([(P2*A.subs({x2: -x2}, simultaneous=True))[nu] for nu in range(4)])
def A_image(L):
    ap = L*avec.subs({x2: -x2}, simultaneous=True)
    return sp.simplify(A_of(ap))
check('D1 P_*: A -> pullback P2^* A', sp.simplify(A_image(P1) - Apull) == sp.zeros(4, 1))
Rpi12 = sp.diag(-1, -1, 1, 1)
check('D2 P: A -> R_pi^(12) P2^* A (pullback composed with (A_1,A_2) -> -(A_1,A_2))', sp.simplify(A_image(P2) - Rpi12*Apull) == sp.zeros(4, 1))
def Fof(Av):
    return sp.Matrix(4, 4, lambda i, j: sp.diff(Av[j], X[i]) - sp.diff(Av[i], X[j]))
Agauge = -grad(lam(*X))
def A_image_from_A(L, Av):
    # pairing acting on A through a = -Theta A (A = omega^T a, omega^T = -omega)
    aa = sp.simplify(-TH*Av)
    ap = L*aa.subs({x2: -x2}, simultaneous=True)
    return sp.simplify(A_of(ap))
check('D3 a = -Theta A inverts A = a omega', sp.simplify(A_of(-TH*Agauge) - Agauge) == sp.zeros(4, 1))
for name, L, expect in (('P_*', P1, True), ('P', P2, False), ('chart alone', sp.eye(4), False)):
    Fg = sp.simplify(Fof(A_image_from_A(L, Agauge)))
    check('D4 pure gauge A=-d lam has zero image field strength under %s: %s' % (name, expect), (Fg == sp.zeros(4)) == expect)
Fp = sp.simplify(Fof(A_image(P1)))
Fo = Fof(A).subs({x2: -x2}, simultaneous=True)
th_ = [1, -1, 1, 1]
check('D5 P_*: F -> theta_nu theta_lam F_{nu lam}(P2 x) (pullback of the two-form)',
      all(sp.simplify(Fp[i, j] - th_[i]*th_[j]*Fo[i, j]) == 0 for i in range(4) for j in range(4)))

# ---------------- E: constant block, Maxwell vs alpha=1 sum ----------------
p = sp.Matrix(sp.symbols('p1:5', real=True))
Gi = Tb.T*Tb
omb = Tb.inv()
def Kmax_A(pv):
    Gp = Gi*pv
    return sp.Rational(1, 2)*((pv.T*Gi*pv)[0]*Gi - Gp*Gp.T)
def Kgf_A(pv):
    Gp = Gi*pv
    return sp.Rational(1, 2)*Gp*Gp.T
def to_a(KA):
    return omb*KA*omb.T
Pp = P2*p
for name, L in (('P_*', P1), ('P', P2), ('chart alone', sp.eye(4))):
    KM = to_a(Kmax_A(p)); KMr = to_a(Kmax_A(Pp))
    KS = to_a(Kmax_A(p) + Kgf_A(p)); KSr = to_a(Kmax_A(Pp) + Kgf_A(Pp))
    invM = sp.simplify(L.T*KMr*L - KM) == sp.zeros(4)
    invS = sp.simplify(L.T*KSr*L - KS) == sp.zeros(4)
    check('E1 Maxwell part invariant under %s: %s' % (name, name == 'P_*'), invM == (name == 'P_*'))
    check('E2 alpha=1 sum (Maxwell + gauge fixing) invariant under %s: True' % name, invS)
check('E3 alpha=1 sum in a-variables is (1/2)|p|_G^2 times the identity of the index',
      sp.simplify(to_a(Kmax_A(p) + Kgf_A(p)) - sp.Rational(1, 2)*(p.T*Gi*p)[0]*sp.eye(4)) == sp.zeros(4))

# ---------------- F: Dirac reflected two-point form ----------------
I2 = sp.eye(2); Z2 = sp.zeros(2)
sx = sp.Matrix([[0, 1], [1, 0]]); sy = sp.Matrix([[0, -sp.I], [sp.I, 0]]); sz = sp.Matrix([[1, 0], [0, -1]])
def blk(a, bm, cm, d):
    return sp.Matrix(sp.BlockMatrix([[a, bm], [cm, d]]))
g = [blk(Z2, -sp.I*s, sp.I*s, Z2) for s in (sx, sy, sz)] + [blk(Z2, I2, I2, Z2)]
g5 = g[0]*g[1]*g[2]*g[3]
cliff = all(sp.simplify(g[i]*g[j] + g[j]*g[i] - 2*(1 if i == j else 0)*sp.eye(4)) == sp.zeros(4) for i in range(4) for j in range(4))
herm = all(gg.H == gg for gg in g) and g5.H == g5 and sp.simplify(g5*g5) == sp.eye(4)
check('F0 Euclidean Clifford algebra, Hermitian gammas, gamma5^2 = 1', cliff and herm)
q1, q3, q4 = sp.symbols('q1 q3 q4', real=True)
t1, t2 = sp.symbols('t1 t2', positive=True)
w = sp.symbols('omega', positive=True)
def dirac_M(Gam, s1):
    T1 = s1*t1
    Tq = sp.Matrix([[0, T1, 0, 0], [-T1, 0, 0, 0], [0, 0, 0, t2], [0, 0, -t2, 0]])
    p2 = sp.symbols('p2')
    pv = sp.Matrix([q1, p2, q3, q4])
    vv = Tq*pv
    num = -sp.I*sum((g[m]*vv[m] for m in range(4)), sp.zeros(4))
    den = T1**2*(p2 - sp.I*w)*(p2 + sp.I*w)
    res = sp.I*(num/(T1**2*(p2 + sp.I*w))).subs(p2, sp.I*w)
    Mm = sp.simplify(Gam*res)
    return Mm, T1
W2 = q1**2 + (t2/t1)**2*(q3**2 + q4**2)
def red(e):
    e = sp.together(sp.expand(e))
    nu_, de_ = sp.fraction(e)
    return sp.simplify(sp.rem(sp.expand(nu_), w**2 - W2, w)) == 0
def redM(Mx):
    return all(red(Mx[i, j]) for i in range(Mx.rows) for j in range(Mx.cols))
def omsub(e):
    return e
for s1 in (1, -1):
    Gn = s1*g[0]
    Mn, T1 = dirac_M(Gn, s1)
    hermn = sp.simplify(Mn - Mn.H) == sp.zeros(4)
    proj = redM(Mn*Mn - Mn/t1)
    tr = sp.simplify(Mn.trace())
    check('F1 sign(theta1)=%+d: Gamma_n = gamma_mu Theta^{mu2}/|dx^2|_G = %+d gamma^1; Gamma_n S Hermitian, (Gamma_n S)^2 = Gamma_n S/|theta1|, trace 2/|theta1| (PSD, rank 2)' % (s1, s1),
          hermn and proj and sp.simplify(tr - 2/t1) == 0)
    M5, _ = dirac_M(g5*Gn, s1)
    herm5 = sp.simplify(M5 - M5.H) == sp.zeros(4)
    tr5 = sp.simplify(M5.trace())
    sq5 = redM(M5*M5 - Mn/t1) and not redM(M5)
    check('F2 sign(theta1)=%+d: gamma5 Gamma_n S Hermitian, traceless and nonzero (indefinite); its square is Gamma_n S/|theta1|' % s1, herm5 and tr5 == 0 and sq5)
    for nm, Gm in (('gamma^2', g[1]), ('gamma5 gamma^2', g5*g[1])):
        Mx, _ = dirac_M(Gm, s1)
        check('F3 sign(theta1)=%+d: lift %s of P gives a non-Hermitian reflected form' % (s1, nm), sp.simplify(Mx - Mx.H) != sp.zeros(4))
okF4 = True
for _ in range(200):
    tt1 = rng.uniform(0.2, 3)*rng.choice([-1, 1]); tt2 = rng.uniform(0.2, 3)*rng.choice([-1, 1])
    k = rng.normal(size=3)
    om_ = np.sqrt(k[0]**2 + (tt2/tt1)**2*(k[1]**2 + k[2]**2))
    G = [np.array(gg.evalf(), dtype=complex) for gg in g]
    Tq = np.array([[0, tt1, 0, 0], [-tt1, 0, 0, 0], [0, 0, 0, tt2], [0, 0, -tt2, 0]])
    pv = np.array([k[0], 1j*om_, k[1], k[2]])
    vv = Tq @ pv
    Sres = (-1j*sum(G[m]*vv[m] for m in range(4)))*1j/(tt1**2*2j*om_)
    Gn_ = np.sign(tt1)*G[0]
    Mn_ = Gn_ @ Sres
    ev = np.linalg.eigvalsh((Mn_ + Mn_.conj().T)/2)
    okF4 &= np.allclose(Mn_, Mn_.conj().T, atol=1e-10) and ev.min() > -1e-10
    M2_ = G[1] @ Sres
    okF4 &= not np.allclose(M2_, M2_.conj().T, atol=1e-6)
check('F4 numeric, 200 draws of (theta1, theta2, k), both signs: Gamma_n PSD; gamma^2 non-Hermitian', okF4)
okF5 = True
for _ in range(200):
    tt1 = rng.uniform(0.2, 3)*rng.choice([-1, 1]); tt2 = rng.uniform(0.2, 3)*rng.choice([-1, 1])
    k = rng.normal(size=3)
    om_ = np.sqrt(k[0]**2 + (tt2/tt1)**2*(k[1]**2 + k[2]**2))
    G = [np.array(gg.evalf(), dtype=complex) for gg in g]
    Tq = np.array([[0, tt1, 0, 0], [-tt1, 0, 0, 0], [0, 0, 0, tt2], [0, 0, -tt2, 0]])
    vv = Tq @ np.array([k[0], 1j*om_, k[1], k[2]])
    Sres = (-1j*sum(G[m]*vv[m] for m in range(4)))*1j/(tt1**2*2j*om_)
    R = Sres @ (np.sign(tt1)*G[0])
    okF5 &= np.allclose(R, R.conj().T, atol=1e-10) and np.linalg.eigvalsh(R).min() > -1e-10
    R2 = Sres @ G[1]
    okF5 &= not np.allclose(R2, R2.conj().T, atol=1e-6)
check('F5 convention control: with the spinor map on the right (S Gamma) the same selection holds (200 draws)', okF5)

# ---------------- G: connection, field-strength reflected form ----------------
pairs = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
def fs_C(tt1, tt2, k):
    om_ = np.sqrt(k[0]**2 + (tt2/tt1)**2*(k[1]**2 + k[2]**2))
    pv = np.array([k[0], 1j*om_, k[1], k[2]])
    G = np.diag([tt1**-2, tt1**-2, tt2**-2, tt2**-2])
    C = np.zeros((6, 6), dtype=complex)
    for a_, (n_, l_) in enumerate(pairs):
        for b_, (k_, r_) in enumerate(pairs):
            num = pv[n_]*pv[k_]*G[l_, r_] - pv[n_]*pv[r_]*G[l_, k_] - pv[l_]*pv[k_]*G[n_, r_] + pv[l_]*pv[r_]*G[n_, k_]
            C[a_, b_] = num/(2*om_*tt1**2)
    return C
th_s = np.array([1, -1, 1, 1])
Dth = np.diag([th_s[n_]*th_s[l_] for (n_, l_) in pairs]).astype(float)
okG1 = okG2 = okG3 = True
for _ in range(200):
    tt1 = rng.uniform(0.2, 3)*rng.choice([-1, 1]); tt2 = rng.uniform(0.2, 3)*rng.choice([-1, 1]); k = rng.normal(size=3)
    C = fs_C(tt1, tt2, k)
    W = Dth @ C
    okG1 &= np.allclose(W, W.conj().T, atol=1e-10) and np.linalg.eigvalsh((W + W.conj().T)/2).min() > -1e-9
    Wm = -W
    okG2 &= np.linalg.eigvalsh((Wm + Wm.conj().T)/2).max() < 1e-9 and np.linalg.eigvalsh((Wm + Wm.conj().T)/2).min() < -1e-6
    W0 = C
    okG3 &= (not np.allclose(W0, W0.conj().T, atol=1e-8)) or np.linalg.eigvalsh((W0 + W0.conj().T)/2).min() < -1e-8
check('G1 field strengths, reflected form with P_* (pullback signs): Hermitian PSD (200 draws, both signs)', okG1)
check('G2 control: with -P_* the form is negative semidefinite and nonzero', okG2)
check('G3 control: without the reflection signs the form is not Hermitian PSD', okG3)
p_ex = [sp.Integer(3), sp.Integer(0), sp.Integer(2)]
def fs_C_exact(tt1, tt2, k):
    om_ = sp.sqrt(k[0]**2 + (tt2/tt1)**2*(k[1]**2 + k[2]**2))
    pv = [k[0], sp.I*om_, k[1], k[2]]
    G = sp.diag(tt1**-2, tt1**-2, tt2**-2, tt2**-2)
    C = sp.zeros(6)
    for a_, (n_, l_) in enumerate(pairs):
        for b_, (k_, r_) in enumerate(pairs):
            num = pv[n_]*pv[k_]*G[l_, r_] - pv[n_]*pv[r_]*G[l_, k_] - pv[l_]*pv[k_]*G[n_, r_] + pv[l_]*pv[r_]*G[n_, k_]
            C[a_, b_] = sp.nsimplify(num/(2*om_*tt1**2))
    return C, om_
Cx, omx = fs_C_exact(sp.Integer(1), sp.Integer(2), p_ex)
Wx = sp.diag(*[int(th_s[n_]*th_s[l_]) for (n_, l_) in pairs])*Cx
evx = Wx.eigenvals()
check('G4 exact at theta=(1,2), k=(3,0,2) (omega=%s): eigenvalues of the P_* form are >= 0: %s' % (omx, evx),
      omx == 5 and Wx == Wx.H and all(sp.re(e) >= 0 and sp.im(e) == 0 for e in evx))
okG5 = True
for _ in range(100):
    tt1 = rng.uniform(0.2, 3)*rng.choice([-1, 1]); tt2 = rng.uniform(0.2, 3)*rng.choice([-1, 1]); k = rng.normal(size=3)
    om_ = np.sqrt(k[0]**2 + (tt2/tt1)**2*(k[1]**2 + k[2]**2))
    comp = np.eye(4)/(2*om_*tt1**2)
    ev_star = np.diag(np.diag([-1, 1, 1, 1]) @ comp); ev_one = np.diag(comp); ev_P = np.diag(np.diag([1, -1, 1, 1]) @ comp)
    okG5 &= ev_star[0] < 0 and ev_star[1:].min() > 0 and ev_one.min() > 0 and ev_P[1] < 0
check('G5 components a^mu at alpha=1: reflected form indefinite under P_* (a^1 negative) and under P (a^2 negative), positive under the chart alone', okG5)

npass = sum(ok for _, ok in RES)
print('SYM218 %s %d/%d' % ('PASS' if npass == len(RES) else 'FAIL', npass, len(RES)))
sys.exit(0 if npass == len(RES) else 1)
