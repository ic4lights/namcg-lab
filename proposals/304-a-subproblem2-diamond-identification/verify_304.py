#!/usr/bin/env python3
"""Package 304 r1 verification: modular generator of the Jordan-cut half-space algebra at the constant block.

Run from the repository root:
    python proposals/304-a-subproblem2-diamond-identification/verify_304.py            (default set)
    python proposals/304-a-subproblem2-diamond-identification/verify_304.py --offdef   (off-default set)

Sections
  A  exact Moyal identities (Jordan action, adjoint action, quadratic bracket) + tooth (cubic h)
  B  inner criterion: the rotation/boost fixing the edge of a half-space of the slice is Theta-symplectic
     iff the normal is the coordinate paired with the time (x^1); sweep over normals, theta1, theta2,
     Euclidean and Lorentzian forms; general simple-rotation teeth
  C  K_0 selection: -iK_0[W(h)] = 1/2 W(x.dh) (recorded at constant Theta); H_quad = W(h2 + 2 h1) gives
     the edge-shifted generator Q_a up to a constant; Q_a itself does not (tooth)
  D  derivation defect of the star product: zero for the adapted rotation, nonzero for a non-adapted
     rotation and for the diamond conformal Killing flow with its weight (teeth)
  E  truncated Fock: (X1^2+X2^2)/(2 theta) = N + 1/2, Ad e^{i b Q} rotates (X1,X2); squeeze Q_L
  F  lattice Bisognano-Wichmann check of the half-line modular Hamiltonian (one transverse mode), with a
     thermal-state tooth
  G  Lorentzian reading: the slice x^2 = 0 is K-spacelike iff the eta-timelike matrix is X^1
"""
import sys, itertools
import numpy as np
import sympy as sp

OFFDEF = '--offdef' in sys.argv
FAIL = []


def check(name, ok, detail=''):
    print(('PASS ' if ok else 'FAIL ') + name + (('  ' + detail) if detail else ''))
    if not ok:
        FAIL.append(name)


# ---------------------------------------------------------------- A. Moyal identities
x = sp.symbols('x1:5', real=True)
y = sp.symbols('y1:5', real=True)
t1, t2, a = sp.symbols('theta1 theta2 a', positive=True)
TH = sp.Matrix([[0, t1, 0, 0], [-t1, 0, 0, 0], [0, 0, 0, t2], [0, 0, -t2, 0]])


def star(f, g, Th=TH, nmax=8):
    """Exact Moyal product of polynomials: sum_n (i/2)^n/n! (Th^{ab} d_xa d_yb)^n f(x)g(y) |_{y=x}."""
    F = f * g.subs(dict(zip(x, y)), simultaneous=True)
    out, term = 0, F
    for n in range(nmax + 1):
        out += (sp.I / 2) ** n / sp.factorial(n) * term
        term = sp.expand(sum(Th[i, j] * sp.diff(term, x[i], y[j]) for i in range(4) for j in range(4)
                             if Th[i, j] != 0))
        if term == 0:
            break
    return sp.expand(out.subs(dict(zip(y, x)), simultaneous=True))


def pb(h, f, Th=TH):
    return sp.expand(sum(Th[i, j] * sp.diff(h, x[i]) * sp.diff(f, x[j]) for i in range(4) for j in range(4)))


cs = sp.symbols('c0:70')
mons4 = [m for d in range(5) for m in itertools.combinations_with_replacement(x, d)]
fgen = sum(cs[k] * sp.Mul(*m) for k, m in enumerate(mons4[:70]))  # generic polynomial, degree <= 4
print('A: generic f has %d monomials (degree <= 4)' % len(mons4[:70]))
for mu in range(4):
    jor = sp.expand((star(x[mu], fgen) + star(fgen, x[mu])) / 2 - x[mu] * fgen)
    adj = sp.expand(star(x[mu], fgen) - star(fgen, x[mu]) - sp.I * sum(TH[mu, n] * sp.diff(fgen, x[n]) for n in range(4)))
    check('A1 Jordan action of x^%d is multiplication' % (mu + 1), jor == 0)
    check('A2 adjoint action of x^%d is i Theta d' % (mu + 1), adj == 0)
hq = sp.symbols('h0:15')
mons2 = [m for d in range(3) for m in itertools.combinations_with_replacement(x, d)]
hgen = sum(hq[k] * sp.Mul(*m) for k, m in enumerate(mons2))
fsm = sum(cs[k] * sp.Mul(*m) for k, m in enumerate(mons4[:35]))
br = sp.expand(star(hgen, fsm) - star(fsm, hgen) - sp.I * pb(hgen, fsm))
check('A3 [W(h),W(f)] = i W({h,f}) exactly for general quadratic h', br == 0)
hcub = x[0] ** 3
brc = sp.expand(star(hcub, x[1] ** 3) - star(x[1] ** 3, hcub) - sp.I * pb(hcub, x[1] ** 3))
check('A3-tooth cubic h has a Moyal remainder', brc != 0, 'remainder = %s' % sp.factor(brc))

# ---------------------------------------------------------------- B. inner criterion (Lie algebra)
def is_symplectic_gen(M, Th):
    return np.allclose(M @ Th + Th @ M.T, 0, atol=1e-10)


def simple_gen(form, u, v):
    """Generator of the form-isometric flow in the plane span(u,v) fixing the form-orthogonal complement.
    form: metric on vectors (here the inverse of G or of K). M = u (g v)^T - v (g u)^T (rotation/boost)."""
    g = form
    return np.outer(u, g @ v) - np.outer(v, g @ u)


def num_TH(th1, th2):
    return np.array([[0, th1, 0, 0], [-th1, 0, 0, 0], [0, 0, 0, th2], [0, 0, -th2, 0]], float)


rng = np.random.default_rng(304 + (7 if OFFDEF else 0))
thetas = [(1.0, 1.0), (1.0, 2.5), (0.3, 1.7)] if not OFFDEF else [(2.0, 2.0), (0.05, 3.0), (4.0, 0.7)]
for th1, th2 in thetas:
    Th = num_TH(th1, th2)
    for signature in ('E', 'L'):
        eta = np.diag([1, 1, 1, 1.]) if signature == 'E' else np.diag([-1, 1, 1, 1.])  # eta on matrix index; X^1 timelike in 'L'
        Kten = Th.T @ eta @ Th           # K^{ab} = Theta^{mu a} eta_{mu nu} Theta^{nu b}
        g = np.linalg.inv(Kten)          # metric on chart vectors
        assert is_symplectic_gen(np.zeros((4, 4)), Th)
        e = np.eye(4)
        tdir = e[1]                      # chart time x^2
        # the slice x^2 = 0 is spanned by e1, e3, e4; normals nu in the slice, g-orthogonal to tdir
        ok_adapt, bad_other, n_other = True, True, 0
        normals = [e[0], e[2], e[3]] + [rng.normal(size=4) * np.array([1, 0, 1, 1]) for _ in range(20)]
        normals += [e[0] + 1e-3 * e[2], e[0] + 1e-3 * e[3]]
        for nv in normals:
            nv = nv / np.sqrt(abs(nv @ g @ nv))
            M = simple_gen(g, tdir, nv)
            # isometry check
            assert np.allclose(M.T @ g + g @ M, 0, atol=1e-10)
            adapted = np.allclose(nv[[2, 3]], 0)
            symp = is_symplectic_gen(M, Th)
            if adapted:
                ok_adapt &= symp
            else:
                n_other += 1
                bad_other &= (not symp)
        check('B1 [%s th=(%.2f,%.2f)] edge rotation/boost is Theta-symplectic for normal along x^1' % (signature, th1, th2), ok_adapt)
        check('B2 [%s th=(%.2f,%.2f)] not symplectic for every normal with x^3/x^4 part (%d normals, incl. 1e-3 tilts)'
              % (signature, th1, th2, n_other), bad_other)
        # dimension of so(g) cap sp(Theta) for the record
        basis = []
        for i in range(4):
            for j in range(4):
                E = np.zeros((4, 4)); E[i, j] = 1; basis.append(E)
        A = np.array([np.concatenate([(B.T @ g + g @ B).ravel(), (B @ Th + Th @ B.T).ravel()]) for B in basis]).T
        dim = 16 - np.linalg.matrix_rank(A, tol=1e-9)
        exp_dim = 2 if (signature == 'L' or not np.isclose(th1, th2)) else 4
        check('B3 [%s th=(%.2f,%.2f)] dim(so(form) cap sp(Theta)) = %d' % (signature, th1, th2, exp_dim), dim == exp_dim,
              'computed %d' % dim)
# general simple rotations in the Euclidean theta1 = theta2 case (u(2)): a simple rotation is in sp iff its plane is
# Theta-invariant; with one leg on the time e2 this forces the other leg along e1 (checked above, here random planes)
Th = num_TH(1.0, 1.0); g = np.eye(4)
cnt_inv, cnt_ok = 0, 0
for _ in range(200):
    u, v = rng.normal(size=4), rng.normal(size=4)
    M = simple_gen(g, u, v)
    P = np.linalg.qr(np.stack([u, v], 1))[0]
    inv = np.allclose((np.eye(4) - P @ P.T) @ (Th @ P), 0, atol=1e-9)
    cnt_inv += inv
    cnt_ok += (is_symplectic_gen(M, Th) == inv)
check('B4 random simple rotations: symplectic iff plane Theta-invariant (200 planes)', cnt_ok == 200,
      'invariant planes found: %d' % cnt_inv)

# ---------------------------------------------------------------- C. K_0 selection
def mK0(h):  # -i K_0[W(h)] at constant Theta = (1/2) W(x . dh)  (recorded identity; recomputed below)
    return sp.expand(sum(x[m] * sp.diff(h, x[m]) for m in range(4)) / 2)


# recompute K_0 from the star product: K_0 = 1/2 (Theta^{-1})_{mu nu} x^mu * [x^nu, h]_*  (index pairing with Theta^{-1}Theta = 1)
THi = TH.inv()
for htest in [x[0] ** 2 + 3 * x[1] * x[2] - x[3] ** 2, x[0] ** 3 * x[2] + x[1], (x[0] - a) ** 2 + x[1] ** 2]:
    K0 = sp.expand(sum(THi[n, m] * star(x[m], star(x[n], htest) - star(htest, x[n])) for m in range(4) for n in range(4)) / 2)
    K0b = sp.expand(sum(THi[m, n] * star(x[m], star(x[n], htest) - star(htest, x[n])) for m in range(4) for n in range(4)) / 2)
    got = [sp.simplify(-sp.I * K - mK0(htest)) for K in (K0, K0b)]
    check('C0 -iK_0[W(h)] = 1/2 W(x.dh) for h=%s (one of the two index pairings)' % htest, 0 in got)
QE = ((x[0] - a) ** 2 + x[1] ** 2) / (2 * t1)
QL = ((x[0] - a) ** 2 - x[1] ** 2) / (2 * t1)
for nm, Qa in (('Euclidean', QE), ('Lorentzian', QL)):
    h0 = Qa.subs({x[0]: 0, x[1]: 0})
    h1 = sp.expand(sum(x[m] * sp.diff(Qa, x[m]).subs({x[0]: 0, x[1]: 0}) for m in range(2)))
    h2 = sp.expand(Qa - h0 - h1)
    Hsel = h2 + 2 * h1
    check('C1 [%s] -iK_0[W(h2+2h1)] = Q_a + const' % nm, sp.simplify(mK0(Hsel) - Qa + h0) == 0,
          'const = %s' % sp.simplify(-h0))
    check('C2-tooth [%s] -iK_0[Q_a] - Q_a is not constant for a != 0' % nm,
          sp.diff(sp.expand(mK0(Qa) - Qa), x[0]) != 0, 'difference = %s' % sp.factor(sp.expand(mK0(Qa) - Qa)))
    check('C3 [%s] a = 0: -iK_0[Q_0] = Q_0' % nm, sp.expand(mK0(Qa.subs(a, 0)) - Qa.subs(a, 0)) == 0)
# the flows: {Q_E, f} = (x1-a) d2 f - x2 d1 f (rotation about the edge), {Q_L, f} = (x1-a) d2 f + x2 d1 f (boost)
f = sp.Function('f')(*x)
rotE = sp.expand(pb(QE, f) - ((x[0] - a) * sp.diff(f, x[1]) - x[1] * sp.diff(f, x[0])))
rotL = sp.expand(pb(QL, f) - ((x[0] - a) * sp.diff(f, x[1]) + x[1] * sp.diff(f, x[0])))
check('C4 Hamiltonian field of Q_E is the rotation of (x1,x2) about the edge x1=a', rotE == 0)
check('C5 Hamiltonian field of Q_L is the (x1,x2) boost about the edge x1=a, x2=0', rotL == 0)
# K-isometry of the boost: K = diag(t1^2, -t1^2, t2^2, t2^2) (eta_11 = -1), metric K^{-1}
Vb = sp.Matrix([x[1], x[0] - a, 0, 0])
lin = sp.Matrix([[sp.diff(Vb[i], x[j]) for j in range(4)] for i in range(4)])
gL = sp.diag(1 / t1 ** 2, -1 / t1 ** 2, 1 / t2 ** 2, 1 / t2 ** 2)
check('C6 boost field is a Killing field of K^{-1}', sp.simplify(lin.T * gL + gL * lin) == sp.zeros(4))
gE = sp.diag(1 / t1 ** 2, 1 / t1 ** 2, 1 / t2 ** 2, 1 / t2 ** 2)
Vr = sp.Matrix([-x[1], x[0] - a, 0, 0]); linr = sp.Matrix([[sp.diff(Vr[i], x[j]) for j in range(4)] for i in range(4)])
check('C7 rotation field is a Killing field of G^{-1}', sp.simplify(linr.T * gE + gE * linr) == sp.zeros(4))

# C8 uniqueness among polynomial symbols (degree <= 4): 1/2 x.dh = Q_a + c forces h = h2 + 2 h1 + const
pc = sp.symbols('p0:70')
hg = sum(pc[k] * sp.Mul(*m) for k, m in enumerate(mons4[:70]))
cc = sp.symbols('cc')
eqs = sp.Poly(sp.expand(mK0(hg) - QE - cc), *x).coeffs()
sol = sp.solve(eqs, list(pc) + [cc], dict=True)
hs = sp.expand(hg.subs(sol[0]))
free = [p_ for p_ in pc if hs.has(p_)]
check('C8 polynomial solutions of -iK_0[W(h)] = Q_a + c: h = h2 + 2h1 + free constant only',
      len(sol) == 1 and free == [pc[0]] and sp.expand(hs - pc[0] - ((x[0] ** 2 + x[1] ** 2) / (2 * t1) - 2 * a * x[0] / t1)) == 0,
      'free parameters: %s' % free)

# ---------------------------------------------------------------- D. derivation defect of the star product
def Dop(V, w):
    return lambda F: sp.expand(sum(V[i] * sp.diff(F, x[i]) for i in range(4)) + w * F)


def defect(D, f1, f2):
    return sp.expand(D(star(f1, f2)) - star(D(f1), f2) - star(f1, D(f2)))


tf = [x[0] ** 2 * x[2], x[1] * x[3] ** 2 + x[2], x[0] * x[1] * x[3]]
D_ad = Dop([-x[1], x[0] - a, 0, 0], 0)
check('D1 adapted rotation is a derivation of the star product', all(defect(D_ad, p, q) == 0 for p in tf for q in tf))
# non-adapted: rotation in the (x2, x3) plane (normal along x^3), Killing for G^{-1} with weights
D_na = Dop([0, -x[2] * t1 / t2, x[1] * t2 / t1, 0], 0)
dna = defect(D_na, x[0] * x[1], x[3] * x[2])
check('D2-tooth rotation of the (x2,x3) plane is not a derivation', dna != 0, 'defect(x1x2,x3x4) = %s' % sp.factor(dna))
check('D2b linear test functions do not detect it (defect(x1,x4) = 0), so quadratic ones are needed',
      defect(D_na, x[0], x[3]) == 0)
# Lorentzian K-diamond of radius R centred at 0: G-orthonormal coords y = x/scale, time y2 = x2/t1
R = sp.symbols('R', positive=True)
s = [t1, t1, t2, t2]
yv = [x[i] / s[i] for i in range(4)]
tt = yv[1]
r2 = yv[0] ** 2 + yv[2] ** 2 + yv[3] ** 2
# conformal Killing field of the diamond in y: V^t = (R^2 - t^2 - r^2)/(2R), V^i = -t y^i / R ; div_y V = -4 t / R
Vy = [-tt * yv[0] / R, (R ** 2 - tt ** 2 - r2) / (2 * R), -tt * yv[2] / R, -tt * yv[3] / R]
Vx = [s[i] * Vy[i] for i in range(4)]
divV = sp.simplify(sum(sp.diff(Vx[i], x[i]) for i in range(4)))
check('D3 diamond conformal Killing field has div = -4 t / R', sp.simplify(divV + 4 * tt / R) == 0)
wgt = divV / 4  # scalar weight 1 in four dimensions: generator V.d + (1/4) div V
D_dm = Dop(Vx, wgt)
d0 = sp.expand(defect(D_dm, x[0], x[2]))
check('D4-tooth diamond flow with its weight is not a derivation', d0 != 0, 'defect(x1,x3) = %s' % sp.factor(d0))
D_dm0 = Dop(Vx, 0)
d00 = sp.expand(defect(D_dm0, x[0] ** 2, x[1]))
check('D5-tooth diamond flow is not a derivation even without the weight', d00 != 0, 'defect = %s' % sp.factor(d00))

# D6 Euclidean continuation of the diamond flow: conformal Killing field of the Euclidean metric fixing the sphere
tE = yv[1]
VyE = [tE * yv[0] / R, (R ** 2 + tE ** 2 - r2) / (2 * R), tE * yv[2] / R, tE * yv[3] / R]  # i x continuation t = -i tau of V
yy = sp.symbols('u1:5', real=True)
VyEu = [v.subs({x[i]: s[i] * yy[i] for i in range(4)}, simultaneous=True) for v in VyE]
divu = sum(sp.diff(VyEu[i], yy[i]) for i in range(4))
ckv = all(sp.simplify(sp.diff(VyEu[i], yy[j]) + sp.diff(VyEu[j], yy[i]) - (divu / 2 if i == j else 0)) == 0
          for i in range(4) for j in range(4))
check('D6 Euclidean sphere-fixing field is a conformal Killing field of G^{-1} with div = 4 tau / R',
      ckv and sp.simplify(divu - 4 * yy[1] / R) == 0)
VxE = [s[i] * VyE[i] for i in range(4)]
DE = Dop(VxE, sp.simplify(sum(sp.diff(VxE[i], x[i]) for i in range(4))) / 4)
dE = sp.expand(defect(DE, x[0], x[2]))
check('D6-tooth Euclidean continued diamond flow is not a derivation', dE != 0, 'defect(x1,x3) = %s' % sp.factor(dE))

# ---------------------------------------------------------------- E. truncated Fock
nF = 160 if not OFFDEF else 260
th = 1.0 if not OFFDEF else 0.37
am = np.diag(np.sqrt(np.arange(1, nF)), 1)
X1 = np.sqrt(th / 2) * (am + am.T)
X2 = -1j * np.sqrt(th / 2) * (am - am.T)
blk = slice(0, nF // 3)
comm = X1 @ X2 - X2 @ X1
check('E1 [X1,X2] = i theta on the low block', np.allclose(comm[blk, blk], 1j * th * np.eye(nF)[blk, blk]))
Q = (X1 @ X1 + X2 @ X2) / (2 * th)
check('E2 (X1^2+X2^2)/(2 theta) = N + 1/2 on the low block', np.allclose(Q[blk, blk], np.diag(np.arange(nF) + 0.5)[blk, blk]))
beta = 0.731
U = np.diag(np.exp(1j * beta * (np.arange(nF) + 0.5)))
rot = U @ X1 @ U.conj().T
check('E3 Ad e^{i beta Q} X1 = cos(beta) X1 + sin(beta) X2 (low block)',
      np.allclose(rot[blk, blk], (np.cos(beta) * X1 + np.sin(beta) * X2)[blk, blk]))
check('E3-tooth the opposite sense cos(beta) X1 - sin(beta) X2 is rejected',
      not np.allclose(rot[blk, blk], (np.cos(beta) * X1 - np.sin(beta) * X2)[blk, blk]))
QL = (X1 @ X1 - X2 @ X2) / (2 * th)
check('E4 (X1^2-X2^2)/(2 theta) = (a^2 + a+^2)/2 (squeeze) on the low block',
      np.allclose(QL[blk, blk], ((am @ am + am.T @ am.T) / 2)[blk, blk]))
c1 = QL @ X1 - X1 @ QL; c2 = QL @ X2 - X2 @ QL
check('E5 [Q_L,X1] = i X2 and [Q_L,X2] = i X1 (boost of the pair)',
      np.allclose(c1[blk, blk], 1j * X2[blk, blk]) and np.allclose(c2[blk, blk], 1j * X1[blk, blk]))

# E6 background-fixing composition: Ad e^{i b Q_a} rotates (X1-a, X2); the index rotation and a translation undo it
aa = 0.37
Qa = ((X1 - aa * np.eye(nF)) @ (X1 - aa * np.eye(nF)) + X2 @ X2) / (2 * th)
wq, Vq = np.linalg.eigh(Qa)
Ua = (Vq * np.exp(1j * beta * wq)) @ Vq.conj().T
Y1 = Ua @ X1 @ Ua.conj().T; Y2 = Ua @ X2 @ Ua.conj().T
sb = slice(0, nF // 4)
I = np.eye(nF)
ok1 = np.allclose(Y1[sb, sb], (aa * I + np.cos(beta) * (X1 - aa * I) + np.sin(beta) * X2)[sb, sb], atol=1e-8)
ok2 = np.allclose(Y2[sb, sb], (np.cos(beta) * X2 - np.sin(beta) * (X1 - aa * I))[sb, sb], atol=1e-8)
check('E6 Ad e^{i b Q_a} rotates (X1 - a, X2) by b about the edge (low block)', ok1 and ok2)
Z1 = np.cos(beta) * (Y1 - aa * I) - np.sin(beta) * Y2 + aa * I
Z2 = np.sin(beta) * (Y1 - aa * I) + np.cos(beta) * Y2
check('E7 index rotation by -b plus translation restores the background (low block)',
      np.allclose(Z1[sb, sb], X1[sb, sb], atol=1e-8) and np.allclose(Z2[sb, sb], X2[sb, sb], atol=1e-8))
# E8 quartic term invariance under index rotation/boost of the pair (1,2), unitary conjugation and translation
def S4(Xs, form):
    tot = 0
    for m_ in range(len(Xs)):
        for n_ in range(len(Xs)):
            C = Xs[m_] @ Xs[n_] - Xs[n_] @ Xs[m_]
            tot += form[m_] * form[n_] * np.trace(C @ C)
    return tot
dm = 7
def rherm():
    A = rng.normal(size=(dm, dm)) + 1j * rng.normal(size=(dm, dm)); return (A + A.conj().T) / 2
Xs = [rherm() for _ in range(5)]
Hh = rherm(); wv, Vv = np.linalg.eigh(Hh); Uu = (Vv * np.exp(1j * wv)) @ Vv.conj().T
for nm, form, Rm in (('Euclidean', [1, 1, 1, 1, 1], np.array([[np.cos(0.4), -np.sin(0.4)], [np.sin(0.4), np.cos(0.4)]])),
                     ('Lorentzian', [-1, 1, 1, 1, 1], np.array([[np.cosh(0.4), np.sinh(0.4)], [np.sinh(0.4), np.cosh(0.4)]]))):
    Ys = [Uu @ X_ @ Uu.conj().T for X_ in Xs]
    Ys[0], Ys[1] = Rm[0, 0] * Ys[0] + Rm[0, 1] * Ys[1] + 0.3 * np.eye(dm), Rm[1, 0] * Ys[0] + Rm[1, 1] * Ys[1] - 0.2 * np.eye(dm)
    check('E8 [%s] quartic term invariant under index map of the pair (1,2), conjugation and translation' % nm,
          np.isclose(S4(Xs, form), S4(Ys, form)))
    Rbad = np.array([[np.cosh(0.4), np.sinh(0.4)], [np.sinh(0.4), np.cosh(0.4)]]) if nm == 'Euclidean' else \
        np.array([[np.cos(0.4), -np.sin(0.4)], [np.sin(0.4), np.cos(0.4)]])
    Ws = [Uu @ X_ @ Uu.conj().T for X_ in Xs]
    Ws[0], Ws[1] = Rbad[0, 0] * Ws[0] + Rbad[0, 1] * Ws[1], Rbad[1, 0] * Ws[0] + Rbad[1, 1] * Ws[1]
    check('E8-tooth [%s] the index map that does not preserve the form breaks the invariance' % nm,
          not np.isclose(S4(Xs, form), S4(Ws, form)))

# ---------------------------------------------------------------- F. lattice BW (one transverse mode)
# High precision is required: the diagonal N_jj ~ 2 pi x_j needs nu - 1/2 ~ exp(-2 pi x_j) to be resolved.
import mpmath as mp


def half_line_modular(L, m, dps, beta_th=None):
    """Harmonic chain of 2L sites (spacing 1), H = 1/2 sum pi^2 + 1/2 phi (D + m^2) phi, Dirichlet ends.
    Region: sites L..2L-1 (edge between L-1 and L, distance x_j = j + 1/2). Returns N_jj / (2 pi x_j), where
    H_mod = 1/2 (phi M phi + pi N pi) is the modular Hamiltonian of the restricted Gaussian state (Peschel)."""
    mp.mp.dps = dps
    n = 2 * L
    K = mp.matrix(n, n)
    for i in range(n):
        K[i, i] = 2 + mp.mpf(m) ** 2
        if i + 1 < n:
            K[i, i + 1] = K[i + 1, i] = -1
    w2, O = mp.eigsy(K)
    X = mp.matrix(L, L); P = mp.matrix(L, L)
    for k in range(n):
        w = mp.sqrt(w2[k])
        occ = mp.mpf(1) / 2 if beta_th is None else mp.coth(beta_th * w / 2) / 2
        for i in range(L):
            oi = O[L + i, k]
            for j in range(L):
                X[i, j] += oi * O[L + j, k] * occ / w
                P[i, j] += oi * O[L + j, k] * occ * w
    ev, V = mp.eigsy(X)
    Xh = V * mp.diag([mp.sqrt(e) for e in ev]) * V.T
    nu2, W = mp.eigsy(Xh * P * Xh)
    half = mp.mpf(1) / 2
    D = mp.diag([mp.log((mp.sqrt(q) + half) / (mp.sqrt(q) - half)) / mp.sqrt(q) for q in nu2])
    Nm = Xh * W * D * W.T * Xh
    return np.array([float(mp.re(Nm[j, j]) / (2 * mp.pi * (j + half))) for j in range(L)])


cfgF = [(40, 0.25, 160, 11)] if not OFFDEF else [(48, 0.2, 180, 13)]
for L, m, dps, jmax in cfgF:
    r = half_line_modular(L, m, dps)
    win = r[:jmax]
    check('F1 [L=%d m=%.2f dps=%d] vacuum: N_jj/(2 pi x_j) within 1%% of 1 for x_j = 0.5..%.1f'
          % (L, m, dps, jmax - 0.5), np.all(np.abs(win - 1) < 0.01), 'range %.5f..%.5f' % (win.min(), win.max()))
    rt = half_line_modular(L, m, dps, beta_th=mp.mpf(4))[:jmax]
    check('F2-tooth [L=%d m=%.2f] thermal state (beta=4): leaves the 1%% band' % (L, m),
          np.any(np.abs(rt - 1) > 0.01), 'range %.5f..%.5f' % (rt.min(), rt.max()))
    rlow = half_line_modular(L, m, 16)[:jmax]
    check('F3-tooth [L=%d m=%.2f] at 16 digits the far sites fail (precision is load-bearing)' % (L, m),
          np.any(np.abs(rlow - 1) > 0.01), 'range %.5f..%.5f' % (rlow.min(), rlow.max()))

# ---------------------------------------------------------------- G. Lorentzian slice
for th1, th2 in thetas:
    Th = num_TH(th1, th2)
    res = []
    for tidx in range(4):
        eta = np.eye(4); eta[tidx, tidx] = -1
        Kt = Th.T @ eta @ Th
        g = np.linalg.inv(Kt)
        # slice x^2 = 0 spanned by e1, e3, e4 is spacelike iff g restricted to it is positive definite
        S = np.array([[1, 0, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]], float)
        res.append(bool(np.all(np.linalg.eigvalsh(S @ g @ S.T) > 0)))
    check('G1 [th=(%.2f,%.2f)] slice x^2=0 is K-spacelike iff the eta-timelike matrix is X^1' % (th1, th2),
          res == [True, False, False, False], str(res))

print()
print('SUMMARY: %d failures' % len(FAIL) + ('' if not FAIL else ' ' + repr(FAIL)))
print('OFFDEF' if OFFDEF else 'DEFAULT', 'set')
sys.exit(1 if FAIL else 0)
