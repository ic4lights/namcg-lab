# -*- coding: utf-8 -*-
r"""Item 179: Euler elements of A_{4,12} and the regularity hypothesis for the rank-4 standard subspace.

Run from anywhere:  python proposals/179-a-rank4-k0-charge-structural/euler179_sym.py
Every check prints PASS/FAIL; every classifier is run on positive controls (must say Euler) and negative
controls (must say not Euler); the regularity (b) check has a negative control that must fail.
Basis order (E0,E1,E2,E3); brackets [E0,E2]=E2, [E0,E3]=E3, [E1,E2]=E3, [E1,E3]=-E2 (appH, rank-4 paragraph).
"""
import itertools, random
import sympy as sp
import numpy as np

OK = True
def check(name, cond):
    global OK
    print(('PASS ' if cond else 'FAIL ') + name)
    OK = OK and bool(cond)

# ---------------------------------------------------------------- Part A: the Lie algebra
n = 4
C = {}  # C[(i,j)] = vector of [E_i,E_j]
def e(k):
    v = sp.zeros(n, 1); v[k] = 1; return v
for i in range(n):
    for j in range(n):
        C[(i, j)] = sp.zeros(n, 1)
def setb(i, j, v):
    C[(i, j)] = v; C[(j, i)] = -v
setb(0, 2, e(2)); setb(0, 3, e(3)); setb(1, 2, e(3)); setb(1, 3, -e(2))
def br(x, y):
    out = sp.zeros(n, 1)
    for i in range(n):
        for j in range(n):
            out += x[i] * y[j] * C[(i, j)]
    return sp.simplify(out)
def ad(x):
    return sp.Matrix.hstack(*[br(x, e(k)) for k in range(n)])
# Jacobi
jac = all(sp.simplify(br(e(i), br(e(j), e(k))) + br(e(j), br(e(k), e(i))) + br(e(k), br(e(i), e(j)))) == sp.zeros(n, 1)
          for i in range(n) for j in range(n) for k in range(n))
check('A1 Jacobi identity for the A_{4,12} brackets', jac)
a, b, c, d, lam = sp.symbols('a b c d lambda', real=True)
h = sp.Matrix([a, b, c, d])
adh = ad(h)
cp = sp.factor((lam * sp.eye(n) - adh).det())
print('   ad h =', adh.tolist())
print('   charpoly(ad h) =', cp)
check('A2 charpoly(ad h) = lambda^2 ((lambda-a)^2 + b^2)', sp.expand(cp - lam**2 * ((lam - a)**2 + b**2)) == 0)
# derived algebra = span(E2,E3)
der = sp.Matrix.hstack(*[br(e(i), e(j)) for i in range(n) for j in range(n)])
check('A3 [g,g] = span(E2,E3) (rank 2, rows 0,1 zero)', der.rank() == 2 and der[0, :].is_zero_matrix and der[1, :].is_zero_matrix)

def is_euler(hv):
    """Exact test: ad h nonzero, diagonalizable over R, eigenvalues in {-1,0,1}."""
    A = ad(sp.Matrix(hv))
    if A.is_zero_matrix:
        return False
    ev = A.eigenvals()
    if any((not sp.sympify(k).is_real) for k in ev):
        return False
    if any(sp.nsimplify(k) not in (-1, 0, 1) for k in ev):
        return False
    # diagonalizable iff minimal polynomial has simple roots: prod over distinct eigenvalues of (A - k) = 0
    P = sp.eye(n)
    for k in ev:
        P = P * (A - k * sp.eye(n))
    return P.is_zero_matrix

# positive controls (must be Euler) and negative controls (must not)
R = [sp.Rational(p, q) for p, q in ((0, 1), (1, 1), (-3, 7), (5, 2), (-11, 3))]
pos = [(s, 0, cc, dd) for s in (1, -1) for cc in R for dd in R]
neg = ([(2, 0, 0, 0), (sp.Rational(1, 2), 0, 1, 0), (-3, 0, 0, 1), (1, sp.Rational(3, 10), 0, 0),
        (0, 1, 0, 0), (-1, -2, 5, 1), (0, 0, 1, 0), (0, 0, sp.Rational(2, 3), -5), (0, 0, 0, 0),
        (sp.Rational(1, 2) * 2, 1, 0, 0)])
check('A4 positive controls: every (+-1,0,c,d) is Euler (%d cases)' % len(pos), all(is_euler(x) for x in pos))
check('A5 negative controls: none of %d non-(+-1,0,*,*) elements is Euler' % len(neg), not any(is_euler(x) for x in neg))
random.seed(179)
rnd = [tuple(sp.Rational(random.randint(-9, 9), random.randint(1, 5)) for _ in range(4)) for _ in range(60)]
rnd += [(random.choice((1, -1)), 0, sp.Rational(random.randint(-9, 9), 4), sp.Rational(random.randint(-9, 9), 3))
        for _ in range(20)]
agree = all(is_euler(x) == (x[1] == 0 and x[0] in (1, -1)) for x in rnd)
check('A6 random sweep (80 rational elements, off-default): Euler <=> (b=0 and a=+-1)', agree)
# minimal polynomial for a = +-1, b = 0 and generic c,d is lambda(lambda - a)
for s in (1, -1):
    A = ad(sp.Matrix([s, 0, c, d]))
    check('A7 ad(%+dE0 + cE2 + dE3) satisfies A(A-(%+d))=0 symbolically' % (s, s), sp.simplify(A * (A - s * sp.eye(n))).is_zero_matrix)
A = ad(sp.Matrix([0, 0, c, d]))
check('A8 ad(cE2+dE3) is nilpotent: (ad)^2 = 0, nonzero unless c=d=0', sp.simplify(A * A).is_zero_matrix and not A.is_zero_matrix)

# orbit of E0 under inner automorphisms: exp(ad w) E0 = E0 - w for w in [g,g]; E0 fixed by exp(ad E0), exp(ad E1)
p, q, s_, t_ = sp.symbols('p q s t', real=True)
w = sp.Matrix([0, 0, p, q])
Ew = sp.simplify((ad(w)).exp())
check('A9 exp(ad w) E0 = E0 - w for w = pE2 + qE3', sp.simplify(Ew * e(0) - (e(0) - w)).is_zero_matrix)
E0r = sp.simplify((s_ * ad(e(0))).exp() * e(0)); E1r = sp.simplify((t_ * ad(e(1))).exp() * e(0))
check('A10 exp(s ad E0) E0 = E0 and exp(t ad E1) E0 = E0', (E0r - e(0)).is_zero_matrix and sp.simplify(E1r - e(0)).is_zero_matrix)
# generic group element Ad(exp(w) exp(s E0) exp(t E1)) applied to E0
G = sp.simplify(Ew * (s_ * ad(e(0))).exp() * (t_ * ad(e(1))).exp())
img = sp.simplify(G * e(0))
check('A11 Ad(g)E0 has E0-coefficient 1 and E1-coefficient 0 for all g (orbit = E0 + [g,g])', img[0] == 1 and img[1] == 0)
# automorphism invariant: for any automorphism phi, ad(phi h) = phi ad(h) phi^-1 and phi preserves [g,g]; so the
# spectrum of ad h on [g,g] is an invariant. +E0 -> {1,1}, -E0 -> {-1,-1}.
r0 = ad(e(0))[2:, 2:]; r1 = ad(-e(0))[2:, 2:]
check('A12 spectrum of ad(+-E0) on [g,g]: {1,1} vs {-1,-1}, so +E0 and -E0 are not Aut(g)-conjugate',
      r0.eigenvals() == {1: 2} and r1.eigenvals() == {-1: 2})
# derivation algebra (manuscript: dimension 4, all inner)
Dm = sp.Matrix(4, 4, sp.symbols('D0:16'))
eqs = []
for i in range(n):
    for j in range(n):
        eqs += list(Dm * br(e(i), e(j)) - br(Dm * e(i), e(j)) - br(e(i), Dm * e(j)))
sol = sp.linsolve(eqs, list(Dm))
(solv,) = sol
free = set().union(*[sp.sympify(x).free_symbols for x in solv])
inner = sp.Matrix.hstack(*[ad(e(k)).reshape(16, 1) for k in range(n)])
check('A13 Der(g) has dimension 4 and equals ad(g) (all derivations inner)', len(free) == 4 and inner.rank() == 4)
# outer automorphism sigma: E1 -> -E1, E3 -> -E3 (complex conjugation of aff(C)); it fixes E0
sig = sp.diag(1, -1, 1, -1)
hom = all((sig * br(e(i), e(j)) - br(sig * e(i), sig * e(j))).is_zero_matrix for i in range(n) for j in range(n))
check('A14 sigma = diag(1,-1,1,-1) is an automorphism fixing E0', hom)
# tau_h = exp(i pi ad E0) and its innerness: tau = Ad(exp(pi E1))
tau = sp.simplify((sp.I * sp.pi * ad(e(0))).exp())
check('A15 tau_{E0} = exp(i pi ad E0) = diag(1,1,-1,-1)', tau == sp.diag(1, 1, -1, -1))
homt = all((tau * br(e(i), e(j)) - br(tau * e(i), tau * e(j))).is_zero_matrix for i in range(n) for j in range(n))
check('A16 tau_{E0} is an involutive automorphism', homt and tau * tau == sp.eye(4))
check('A17 tau_{E0} = Ad(exp(pi E1)) is inner', sp.simplify((sp.pi * ad(e(1))).exp() - tau).is_zero_matrix)
# subalgebra g_- = span(E0,E2,E3): same classification
sub = [0, 2, 3]
def is_euler_sub(hv):
    A = ad(sp.Matrix(hv)).extract(sub, sub)
    if A.is_zero_matrix:
        return False
    ev = A.eigenvals()
    if any(sp.nsimplify(k) not in (-1, 0, 1) for k in ev):
        return False
    P = sp.eye(3)
    for k in ev:
        P = P * (A - k * sp.eye(3))
    return P.is_zero_matrix
subcases = [(x[0], 0, x[2], x[3]) for x in rnd]
check('A18 on g_- = span(E0,E2,E3): Euler <=> E0-coefficient = +-1 (80 cases)',
      all(is_euler_sub(x) == (x[0] in (1, -1)) for x in subcases))

# ---------------------------------------------------------------- Part B: operators on L^2(R^2)
z1, z2, ell, th, sv = sp.symbols('zeta1 zeta2 ell theta s', real=True)
ell = sp.Symbol('ell', positive=True)
u = sp.Function('u')(z1, z2); v = sp.Function('v')(z1, z2)
psi = u + sp.I * v
E = [lambda f: z1 * sp.diff(f, z1) + z2 * sp.diff(f, z2) + f,
     lambda f: z2 * sp.diff(f, z1) - z1 * sp.diff(f, z2),
     lambda f: sp.I * z1 * f,
     lambda f: sp.I * z2 * f]
X = [lambda f, k=k: sp.I * ell * E[k](f) for k in range(4)]
def comm(A_, B_, f):
    return sp.expand(A_(B_(f)) - B_(A_(f)))
brk = [(0, 2, 2, 1), (0, 3, 3, 1), (1, 2, 3, 1), (1, 3, 2, -1)]
okb = all(sp.simplify(comm(E[i], E[j], psi) - sg * E[k](psi)) == 0 for i, j, k, sg in brk)
okz = all(sp.simplify(comm(E[i], E[j], psi)) == 0 for i, j in ((0, 1), (2, 3)))
check('B1 the differential operators E_k satisfy the A_{4,12} brackets', okb and okz)
conj = lambda f: sp.conjugate(f)
signs = []
for k in range(4):
    lhs = sp.expand(conj(X[k](conj(psi))))
    if sp.simplify(lhs + X[k](psi)) == 0:
        signs.append(-1)
    elif sp.simplify(lhs - X[k](psi)) == 0:
        signs.append(+1)
    else:
        signs.append(0)
check('B2 J X_k J = (-X0, -X1, +X2, +X3) for J = complex conjugation, i.e. J pi(exp x) J = pi(exp tau x)', signs == [-1, -1, 1, 1])
par = lambda f: f.subs({z1: -z1, z2: -z2}, simultaneous=True)
Cc = lambda f: par(conj(f))
okC = all(sp.simplify(Cc(E[k](Cc(psi))) - E[k](psi)) == 0 for k in range(4))
check('B3 the conjugation C = (complex conjugation)(parity) commutes with every E_k (pi is of real type)', okC)
# normalization of the modular data: ln Delta_L = 2 pi X0 / ell = 2 pi i E0 = 2 pi i dpi(E0)
check('B4 2 pi X0/ell = 2 pi i E0 (so Delta = e^{2 pi i dpi(E0)}, the Morinelli-Neeb convention with h = E0)',
      sp.simplify(2 * sp.pi * X[0](psi) / ell - 2 * sp.pi * sp.I * E[0](psi)) == 0)
# conjugation of E0 by translations: e^{i phi} E0 e^{-i phi} = E0 - (pE2 + qE3), phi = p z1 + q z2
phi = p * z1 + q * z2
lhs = sp.exp(sp.I * phi) * E[0](sp.exp(-sp.I * phi) * psi)
rhs = E[0](psi) - (p * E[2](psi) + q * E[3](psi))
check('B5 e^{pE2+qE3} E0 e^{-(pE2+qE3)} = E0 - pE2 - qE3 (operator form of A9; p=1,q=0 gives U_1 X0 U_1^* = X0 - X2)',
      sp.simplify(lhs - rhs) == 0)
# generator of pi(0,e^s): d/ds e^s psi(e^s z) at s=0 = E0 psi
dil = sp.exp(sv) * psi.subs({z1: sp.exp(sv) * z1, z2: sp.exp(sv) * z2}, simultaneous=True)
check('B6 d/ds [e^s psi(e^s zeta)] at s=0 = E0 psi', sp.simplify(sp.diff(dil, sv).subs(sv, 0).doit() - E[0](psi)) == 0)
# counterexamples to (a)-without-(b): conjugations commuting with dpi(x) for non-Euler x
par1 = lambda f: f.subs(z1, -z1)
J2 = lambda f: par1(conj(f))
check('B7 J2 = conj o (zeta1 -> -zeta1) commutes with E2 (non-Euler x = E2 admits a standard subspace with (a))',
      sp.simplify(J2(E[2](J2(psi))) - E[2](psi)) == 0)
check('B8 complex conjugation commutes with E1 and with c E0 for every real c (non-Euler x = E1, cE0 with c != +-1)',
      all(sp.simplify(conj(E[k](conj(psi))) - E[k](psi)) == 0 for k in (0, 1)))

# ---------------------------------------------------------------- Part C: regularity (b) for L
# action on the labels (varsigma, upsilon) of g_f: translation by b shifts varsigma by b1 + b2*upsilon,
# dilation e^s scales varsigma by e^s; pi(b,a) = pi(0,a) pi(b/conj(a), 1).
vs, up, b1, b2 = sp.symbols('varsigma upsilon b1 b2', real=True)
zeta1 = sp.Symbol('z', positive=True)
f = sp.Function('f')
trans = sp.exp(sp.I * (b1 * zeta1 + b2 * zeta1 * up))   # e^{i Re(conj(b) zeta)} with zeta2 = upsilon zeta1
check('B9 e^{i Re(conj b zeta)} e^{i vs zeta1} = e^{i (vs + b1 + b2 upsilon) zeta1} with zeta2 = upsilon zeta1, '
      'so the translation sends g_f to g_{f(. - b1 - b2 upsilon, upsilon)}',
      sp.simplify(sp.expand(trans * sp.exp(sp.I * vs * zeta1) - sp.exp(sp.I * (vs + b1 + b2 * up) * zeta1))) == 0)

def image_ok(pt, bb, s):
    """support point (vsig, ups) of f; group element (b, e^s) of G_-: returns new vsig > 0 ?"""
    vsig, ups = pt
    bp = bb / np.exp(s)                     # b / conj(a), a = e^s > 0
    return np.exp(s) * (vsig + bp.real + bp.imag * ups) > 0
rng = np.random.default_rng(179)
cnt = 0; good = True
for _ in range(20000):
    ups = rng.uniform(-50, 50); vsig = 1 + abs(ups) + rng.exponential(2.0)
    s = rng.uniform(-6, 6); a_ = np.exp(s)
    rad = rng.uniform(0, 1) * a_; ang = rng.uniform(0, 2 * np.pi)
    bb = rad * np.exp(1j * ang)                 # |b| < |a| : g in N
    # also require g^{-1} in N, i.e. |b| < 1
    if abs(bb) >= 1:
        continue
    cnt += 1
    good = good and image_ok((vsig, ups), bb, s)
check('C1 %d random g in N cap N^-1 (|b|<min(1,|a|), a in (e^-6,e^6)) map supports in {vsig>1+|ups|} into vsig>0' % cnt, good and cnt > 1000)
# negative control: support point outside the region K uses (small vsig, large |upsilon|)
check('C2 negative control: support (0.5, 10) leaves vsig>0 under b = -0.2 i (so a K without the cone fails)',
      not image_ok((0.5, 10.0), -0.2j, 0.0))
# rotations: on the full space, V_full is rotation invariant (Delta and J commute with rotations): check [E0,E1]=0
# and that complex conjugation commutes with the rotation generator E1 (B8) -> rotation preserves Fix(J Delta^{1/2}).
check('C3 [E0,E1] = 0 so rotations commute with Delta^{it}', br(e(0), e(1)).is_zero_matrix)

# symplectic pairing at one upsilon-slice: Im <g_{f1}, g_{f2}> = pi * int f1 d f2 (item 176), so g_h with h supported in
# varsigma<0 is symplectically orthogonal to L, and a straddling f' pairs nonzero with such an h: g_{f'} not in L.
def bump(x, c0, w0):
    y = (x - c0) / w0
    out = np.zeros_like(x)
    m = np.abs(y) < 1
    out[m] = np.exp(-1.0 / (1 - y[m] ** 2))
    return out
xs = np.linspace(-6, 6, 24001); dx = xs[1] - xs[0]
zs = np.linspace(1e-6, 60, 6001); dz = zs[1] - zs[0]
def ghat(fv):
    # i * int f(vs) e^{i vs z} dvs on the z grid
    return 1j * (np.exp(1j * np.outer(zs, xs)) @ fv) * dx
def inner(f1, f2):
    g1, g2 = ghat(f1), ghat(f2)
    return np.sum(zs * np.conj(g1) * g2) * dz
def sympl(f1, f2):
    return np.pi * np.sum(f1 * np.gradient(f2, dx)) * dx
fA = bump(xs, 1.5, 0.8); fB = bump(xs, 2.6, 0.9) - 0.4 * bump(xs, 1.8, 0.5)
val, ref = inner(fA, fB).imag, sympl(fA, fB)
print('   Im<g_fA,g_fB> = %.6f, pi int fA fB\' = %.6f' % (val, ref))
check('C4 Im<g_f1,g_f2> = pi int f1 d f2 at one slice (numerical, rel. err < 2e-3)', abs(val - ref) < 2e-3 * max(1, abs(ref)))
hneg = bump(xs, -1.0, 0.7)       # supported in varsigma < 0
check('C5 g_h with h supported in varsigma<0 is symplectically orthogonal to g_f, f supported in varsigma>0',
      abs(inner(fA, hneg).imag) < 2e-3)
fstr = bump(xs, -0.2, 0.9)       # straddles varsigma = 0 (image of a support point that left the half-line)
pr = inner(fstr, bump(xs, -0.9, 0.5)).imag
print('   Im<g_fstr, g_h> = %.6f (h supported in varsigma<0)' % pr)
check('C6 negative control: a straddling f pairs nonzero with an h supported in varsigma<0, so g_f is not in L', abs(pr) > 1e-2)


# ---------------------------------------------------------------- Part D: signs used in the payload
g2, g3 = sp.symbols('gamma2 gamma3', real=True)
wv = sp.Matrix([0, 0, g2, g3])
Em = sp.simplify((-ad(wv)).exp()); Ep = sp.simplify((ad(wv)).exp())
check('A19 E0 + w = Ad(exp(-w))E0 and -E0 + w = -Ad(exp(w))E0, w = g2 E2 + g3 E3 (so g = (-+(g2 + i g3), 1))',
      sp.simplify(Em * e(0) - (e(0) + wv)).is_zero_matrix and sp.simplify(-(Ep * e(0)) - (-e(0) + wv)).is_zero_matrix)
for sgn in (1, -1):
    y = lambda f: sgn * E[0](f) + g2 * E[2](f) + g3 * E[3](f)
    Xs = lambda f: sgn * X[0](f) + g2 * X[2](f) + g3 * X[3](f)
    c1 = sp.simplify(-2 * sp.pi * sp.I * y(psi) - (-(2 * sp.pi / ell) * Xs(psi))) == 0
    c2 = sp.simplify(-sp.I * y(psi) - (-(1 / ell) * Xs(psi))) == 0
    check('B10 sign %+d: -ln Delta = -2 pi i y = -(2pi/l)(+-X0 + g2 X2 + g3 X3) and k = -i y = -(1/l)(...)' % sgn, c1 and c2)
# Weyl quantization of zeta.p on L^2(R^2): (zeta.p + p.zeta)/2 = -i(zeta.grad + 1) = -X0/ell
weyl = sp.Rational(1, 2) * (-sp.I * (z1 * sp.diff(psi, z1) + z2 * sp.diff(psi, z2))
                            - sp.I * (sp.diff(z1 * psi, z1) + sp.diff(z2 * psi, z2)))
check('B11 Weyl(zeta.p) = -X0/ell, so k = -X0/ell (upper sign, gamma = 0) is the Weyl quantization of zeta.p',
      sp.simplify(weyl - (-X[0](psi) / ell)) == 0)
# group law (b,a)(b',a') = (b + conj(a) b', a a'); inverse and inversion invariance of O = {|b| < min(1,|a|)}
def mul(g, h_):
    return (g[0] + np.conj(g[1]) * h_[0], g[1] * h_[1])
def inv(g):
    return (-g[0] / np.conj(g[1]), 1 / g[1])
okinv = True; okO = True; nO = 0
for _ in range(5000):
    a_ = np.exp(rng.uniform(-5, 5)) * np.exp(1j * rng.uniform(0, 2 * np.pi))
    b_ = rng.uniform(0, 1) * min(1, abs(a_)) * np.exp(1j * rng.uniform(0, 2 * np.pi))
    g = (b_, a_); gi = inv(g); u_ = mul(g, gi)
    okinv = okinv and abs(u_[0]) < 1e-9 and abs(u_[1] - 1) < 1e-9
    nO += 1
    okO = okO and abs(gi[0]) < min(1, abs(gi[1])) * (1 + 1e-12)
    # factorization (b,a) = (0,a)(b/conj(a),1)
    f_ = mul((0, a_), (b_ / np.conj(a_), 1))
    okinv = okinv and abs(f_[0] - b_) < 1e-9 and abs(f_[1] - a_) < 1e-9
check('C7 inverse (b,a)^-1 = (-b/conj a, 1/a), factorization (b,a) = (0,a)(b/conj a,1), and O inversion-invariant (%d samples)' % nO,
      okinv and okO)
# off-default teeth: a point with |b| < |a| but |b| > 1 is in {|b|<|a|} and its inverse is not
g = (1.5, 3.0); gi = inv(g)
check('C8 negative control: g = (1.5, 3) has |b|<|a| but g^-1 violates |b|<|a| (why min(1,|a|) is used)',
      abs(g[0]) < abs(g[1]) and not abs(gi[0]) < abs(gi[1]))

print('ALL PASS' if OK else 'SOME CHECK FAILED')
