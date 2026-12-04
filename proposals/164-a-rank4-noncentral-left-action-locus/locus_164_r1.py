# locus_164_r1.py -- item 164 round 1: symbolic and numeric verification of the
# rank-4 noncentral left-action incompatibility locus (proposals/164-...).
# The structure constants, the bivector Theta_{kl}=l*c_{kl}^m x_m, the chart,
# the trace density rho and the identity Theta(v)^T Theta(v)=l^2(v2^2+v3^2)I are
# taken from the live appH paragraph "A noncentral rank-4 stationary point of
# the matrix action" (appH sha1 610b8f2531e33742ccd661f98bb4c741e0fc44a5).
# Run from the repository root:
#   python -I proposals/164-a-rank4-noncentral-left-action-locus/locus_164_r1.py
# Expected: LOCUS PASS, exit 0. Controls print FIRED; a dead control is a FAIL.
import random
import sys
import sympy as sp

PASS = FAIL = FIRED = DEAD = 0


def vsum(terms, zero):
    t = zero
    for t_ in terms:
        t = t + t_
    return t


def ck(name, cond):
    global PASS, FAIL
    if cond:
        PASS += 1
        print('PASS %s' % name)
    else:
        FAIL += 1
        print('FAIL %s' % name)


def ctl(name, probe):
    global FIRED, DEAD
    if probe():
        FIRED += 1
        print('FIRED %s' % name)
    else:
        DEAD += 1
        print('DEAD-CONTROL %s' % name)


l = sp.symbols('ell', positive=True)
x2, x3 = sp.symbols('x2 x3', real=True)
r2 = x2 ** 2 + x3 ** 2

# structure constants c_{kl}^m from the four recorded brackets:
# [E0,E2]=E2, [E0,E3]=E3, [E1,E2]=E3, [E1,E3]=-E2; all others zero.
c = {(0, 2, 2): 1, (2, 0, 2): -1, (0, 3, 3): 1, (3, 0, 3): -1,
     (1, 2, 3): 1, (2, 1, 3): -1, (1, 3, 2): -1, (3, 1, 2): 1}
xv = sp.Matrix([0, 1, x2, x3])  # the Lie-Poisson point coordinates (0,1 are placeholders)
M = sp.Matrix(4, 4, lambda k, m: sp.simplify(l * sum(c.get((k, m, n), 0) * xv[n] for n in range(4))))


def Gmat(Mx):
    return sp.simplify(Mx.T * Mx)


# C1 antisymmetry, recorded entries, Pfaffian and determinant (appH L150, L158)
ck('C1.antisym', all(sp.simplify(M[a, b] + M[b, a]) == 0 for a in range(4) for b in range(4)))
Mrec = sp.Matrix([[0, 0, l * x2, l * x3],
                  [0, 0, l * x3, -l * x2],
                  [-l * x2, -l * x3, 0, 0],
                  [-l * x3, l * x2, 0, 0]])
ck('C1.entries match Theta=ell*c*x from the recorded brackets', sp.simplify(M - Mrec) == sp.zeros(4, 4))
Pf = sp.simplify(M[0, 1] * M[2, 3] - M[0, 2] * M[1, 3] + M[0, 3] * M[1, 2])
ck('C1.Pf=ell^2(x2^2+x3^2) (appH L150)', sp.simplify(Pf - l ** 2 * r2) == 0)
ck('C1.det=Pf^2', sp.simplify(M.det() - Pf ** 2) == 0)
Mbad = Mrec.applyfunc(lambda e: sp.simplify(e))
Mbad[1, 3] = l * x2  # corrupt the recorded Theta_13 = -ell x2 sign
ck('C1.detector: corrupted Theta_13 sign changes the Pfaffian',
   sp.simplify((Mbad[0, 1] * Mbad[2, 3] - Mbad[0, 2] * Mbad[1, 3] + Mbad[0, 3] * Mbad[1, 2] + l ** 2 * r2)) != 0)
ctl('C1.C.Pf-detector-alive', lambda: sp.simplify(
    (Mrec[0, 1] * Mrec[2, 3] - Mrec[0, 2] * Mrec[1, 3] + Mrec[0, 3] * Mrec[1, 2] - l ** 2 * r2)) == 0
    and sp.simplify((Mbad[0, 1] * Mbad[2, 3] - Mbad[0, 2] * Mbad[1, 3] + Mbad[0, 3] * Mbad[1, 2] - l ** 2 * r2)) != 0)

# C2 kernel of Theta^sharp: zero at every point of Omega (r>0); jumps at r=0 (not in Omega)
av = sp.Matrix(sp.symbols('a0 a1 a2 a3'))
sol = sp.solve(list(M * av), list(av), dict=True)
ck('C2.ker sharp = 0 generically on Omega', sol == [{v: 0 for v in av}])
ck('C2.nullspace empty at generic point', M.nullspace() == [])
M0 = M.subs({x2: 0, x3: 0})
ck('C2.C.tooth: at r=0 (outside Omega) kernel jumps to 4', M0.rank() == 0 and len(M0.nullspace()) == 4)
ctl('C2.C.kernel-detector-alive', lambda: sp.solve(list(M0 * av), list(av), dict=True) != [{v: 0 for v in av}])

# C3 recorded identity Theta(v)^T Theta(v) = l^2 (v2^2+v3^2) I (appH L196)
G = Gmat(M)
ck('C3.G = l^2 r^2 I (Euclidean matrix-label sum)', sp.simplify(G - l ** 2 * r2 * sp.eye(4)) == sp.zeros(4, 4))
rho = 1 / (l ** 2 * r2)
ck('C3.rho*G = I (density cancels the size factor exactly)', sp.simplify(rho * G - sp.eye(4)) == sp.zeros(4, 4))
Mnum17 = Mrec.subs({l: sp.Rational(17, 10), x2: sp.Rational(3, 7), x3: -sp.sqrt(5)})
Gnum17 = sp.simplify(Gmat(Mnum17))
ck('C3.G at off-default ell=1.7 and irrational point',
   sp.simplify(Gnum17 - (sp.Rational(17, 10)) ** 2 * (sp.Rational(3, 7) ** 2 + 5) * sp.eye(4)) == sp.zeros(4, 4))
ctl('C3.C.G-detector-alive-on-corrupted-bivector', lambda: Gmat(Mrec) == l ** 2 * r2 * sp.eye(4)
     and Gmat(Mbad) != l ** 2 * r2 * sp.eye(4))

# C4 chart Jacobian (appH L156-158): det = -ell^4|zeta|^2 = -Pf at the image
z1, z2, p1, p2 = sp.symbols('zeta1 zeta2 p1 p2', real=True)
xmap = sp.Matrix([-l * (z1 * p1 + z2 * p2), l * (z1 * p2 - z2 * p1), -l * z1, -l * z2])
J = xmap.jacobian(sp.Matrix([z1, z2, p1, p2]))
ck('C4.jacdet = -ell^4|zeta|^2 (appH L158)', sp.simplify(J.det() + l ** 4 * (z1 ** 2 + z2 ** 2)) == 0)
Pfimg = Pf.subs({x2: -l * z1, x3: -l * z2})
ck('C4.jacdet = -Pf at image (appH L158 second equality)', sp.simplify(J.det() + Pfimg) == 0)
ctl('C4.C.chart-scales-matter: jacdet without ell^4 fails',
    lambda: sp.simplify(xmap.subs({l: 1}).jacobian(sp.Matrix([z1, z2, p1, p2])).det() + (z1 ** 2 + z2 ** 2) * l ** 4) != 0)

# C5 defect cocycle for the A-linear left multiplier L(Phi)=C Phi on internal
# 2x2 matrices with scalar (commutative) x-coefficients: exact cocycle identity,
# unit value L(I)=C, and the derivation detector with counterexample teeth.
random.seed(164)
okcoc = okunit = oktooth = True
for trial in range(6):
    pt = {l: random.choice([1, 2, 5]) * sp.Rational(1, 10) + 1,
          x2: sp.Rational(random.randint(-9, 9), 4) or sp.Rational(1, 4),
          x3: sp.Rational(random.randint(-9, 9), 4) or sp.Rational(1, 3)}
    Mn = M.subs(pt)
    A = [sp.Matrix(2, 2, lambda i, j: random.randint(-3, 4)) for _ in range(4)]
    P1 = sp.Matrix(2, 2, lambda i, j: random.randint(-3, 4))
    P2 = sp.Matrix(2, 2, lambda i, j: random.randint(-3, 4))
    for k in range(4):
        Ck = vsum((Mn[k, m] * A[m] for m in range(4)), sp.zeros(2, 2))
        defect = sp.expand(Ck * (P1 * P2) - (Ck * P1) * P2 - P1 * (Ck * P2))
        if defect != sp.expand(-P1 * Ck * P2):
            okcoc = False
        if (Ck * sp.eye(2)) != Ck:
            okunit = False
        if Ck != sp.zeros(2, 2) and defect == sp.zeros(2, 2):
            oktooth = False
ck('C5.cocycle L(P1P2)-L(P1)P2-P1L(P2) = -P1 C P2 (6 random Omega points x4 k)', okcoc)
ck('C5.unit action L(I)=C (left multiplier on the unit)', okunit)
ck('C5.tooth: nonzero C gives nonzero defect (non-derivation detected)', oktooth)
# positive control: the zero multiplier passes the same derivation detector
P1s = sp.Matrix(2, 2, lambda i, j: sp.symbols('p%d%d' % (i, j)))
P2s = sp.Matrix(2, 2, lambda i, j: sp.symbols('q%d%d' % (i, j)))
ctl('C5.C.derivation-detector-alive', lambda: sp.expand(sp.zeros(2, 2) * (P1s * P2s) - (sp.zeros(2, 2) * P1s) * P2s
                                                        - P1s * (sp.zeros(2, 2) * P2s)) == sp.zeros(2, 2)
     and sp.expand(P1s * Ck * P2s) != sp.zeros(2, 2))

# C6 kinetic part D_k = Theta_{kl} d_l IS a derivation (vector field): the
# contrast that localizes the failure in the connection term, not the kinetic one.
X = sp.Matrix(sp.symbols('X0 X1 X2 X3'))
f1 = X[2] ** 2 * X[1] + sp.sin(X[0]) + X[3]
f2 = X[1] * X[3] ** 2 + sp.cos(X[2])
allk = True
for k in range(4):
    Mk = [sp.simplify(M[k, m]).subs({x2: X[2], x3: X[3]}) for m in range(4)]
    Dk = sum(Mk[m] * sp.diff(f1 * f2, X[m]) for m in range(4))
    Df1 = sum(Mk[m] * sp.diff(f1, X[m]) for m in range(4))
    Df2 = sum(Mk[m] * sp.diff(f2, X[m]) for m in range(4))
    if sp.simplify(Dk - (Df1 * f2 + f1 * Df2)) != 0:
        allk = False
ck('C6.D_k derivation for all k (smooth nonpolynomial f1, f2)', allk)

# C7 rank-2 contrast: fuzzy-sphere-type (Kirillov-Kostant-Souriau) block in four
# coordinates, Theta_0mu = 0, Theta_ij = eps_ijk y_k: rank 2, kernel 2-dim.
y = sp.Matrix([x2, x3, sp.symbols('y3', real=True)])
eps = {(0, 1, 2): 1, (1, 2, 0): 1, (2, 0, 1): 1, (1, 0, 2): -1, (2, 1, 0): -1, (0, 2, 1): -1}
Mr2 = sp.zeros(4, 4)
for i in range(3):
    for j in range(3):
        for t in range(3):
            Mr2[i + 1, j + 1] += eps.get((i, j, t), 0) * y[t]
ck('C7.rank-2 model has rank 2 at generic orbit point', Mr2.rank() == 2)
ck('C7.kernel dimension 2', len(Mr2.nullspace()) == 2)
ck('C7.kernel contains d_0', sp.simplify(Mr2 * sp.Matrix([1, 0, 0, 0])) == sp.zeros(4, 1))
ck('C7.kernel contains the radial direction', sp.simplify(Mr2 * sp.Matrix([0, y[0], y[1], y[2]])) == sp.zeros(4, 1))
Crad = sp.simplify(Mr2 * sp.Matrix([0, y[0], y[1], y[2]]))
Cgen = sp.simplify(Mr2 * sp.Matrix([1, 2, 0, 0]))
ck('C7.kernel-valued A has zero defect (compat locus nonempty at rank 2)', Crad == sp.zeros(4, 1))
ck('C7.generic A has nonzero defect (locus is Theta-driven, not a formal artifact)', Cgen != sp.zeros(4, 1))
ctl('C7.C.rank-detector-alive', lambda: Mr2.rank() == 2 and sp.simplify(M) != sp.zeros(4, 4) and M.rank() == 4)

# C8 HS collapse: sum_k C_k^dag C_k = l^2 r^2 sum_l A^l^dag A^l (tensorial,
# generic internal matrices), and rho cancels -> defect integrand free of ell, r.
Amm = [sp.Matrix(2, 2, lambda i, j: sp.symbols('B%d_%d%d' % (m, i, j))) for m in range(4)]
lhs = sp.zeros(2, 2)
for k in range(4):
    Ck = vsum((sp.simplify(M[k, m]) * Amm[m] for m in range(4)), sp.zeros(2, 2))
    lhs = lhs + Ck.adjoint() * Ck
rhs = sp.zeros(2, 2)
for m in range(4):
    rhs = rhs + l ** 2 * r2 * Amm[m].adjoint() * Amm[m]
ck('C8.tensorial collapse sum_k C_k^dag C_k = l^2 r^2 sum_l A^l^dag A^l', sp.simplify(lhs - rhs) == sp.zeros(2, 2))
ck('C8.rho cancels: rho*lhs = sum_l A^l^dag A^l (independent of ell and r)',
   sp.simplify(rho * lhs - vsum((Am.adjoint() * Am for Am in Amm), sp.zeros(2, 2))) == sp.zeros(2, 2))
ctl('C8.C.collapse-detector-alive-on-mixed-l', lambda: (
    vsum((sp.simplify(M[0, m]) * Amm[m] for m in range(4)), sp.zeros(2, 2)).adjoint()
    * vsum((sp.simplify(M[2, m]) * Amm[m] for m in range(4)), sp.zeros(2, 2))
    - l ** 2 * r2 * Amm[1].adjoint() * Amm[3]) != sp.zeros(2, 2))

# C9 central u(1) sector A^l = a^l I: commutator side zero, printed term nonzero
avec = sp.Matrix(sp.symbols('a0 a1 a2 a3', real=True))
printC = sp.simplify(M * avec)
ck('C9.u(1) printed term Theta*a nonzero generically on Omega', printC != sp.zeros(4, 1))
ck('C9.u(1) term vanishes iff a=0 (invertibility on Omega)',
   sp.solve(list(printC), list(avec), dict=True) == [{v: 0 for v in avec}])
Pf2 = sp.Matrix(2, 2, lambda i, j: sp.symbols('f%d%d' % (i, j)))
Acen = avec[0] * sp.eye(2)
ck('C9.central commutator side [A,Phi]=0 identically', sp.simplify(Acen * Pf2 - Pf2 * Acen) == sp.zeros(2, 2))

# C10 off-default numeric end-to-end: ell=0.3 at an irrational point; collapse exact
ptn = {l: sp.Rational(3, 10), x2: sp.sqrt(7) / 5, x3: -sp.Rational(11, 13)}
Mn = M.subs(ptn)
An = [sp.Matrix(2, 2, lambda i, j: random.randint(-4, 4)) for _ in range(4)]
lhsn = sp.zeros(2, 2)
for k in range(4):
    Ck = vsum((Mn[k, m] * An[m] for m in range(4)), sp.zeros(2, 2))
    lhsn = lhsn + Ck.adjoint() * Ck
r2n = ptn[x2] ** 2 + ptn[x3] ** 2
ck('C10.numeric collapse at ell=0.3 (exact, irrational point)',
   sp.simplify(lhsn - ptn[l] ** 2 * r2n * vsum((Am.adjoint() * Am for Am in An), sp.zeros(2, 2))) == sp.zeros(2, 2))
ck('C10.numeric rho-cancellation', sp.simplify(lhsn / (ptn[l] ** 2 * r2n) - vsum((Am.adjoint() * Am for Am in An), sp.zeros(2, 2))) == sp.zeros(2, 2))
ctl('C10.C.r=0-kernel-tooth', lambda: M.subs({x2: 0, x3: 0}) * avec == sp.zeros(4, 1) and len(M.subs({x2: 0, x3: 0}).nullspace()) == 4)

print('locus: PASS=%d FAIL=%d FIRED=%d DEAD=%d' % (PASS, FAIL, FIRED, DEAD))
ok = (FAIL == 0 and DEAD == 0 and FIRED >= 4)
print('LOCUS PASS' if ok else 'LOCUS FAIL')
sys.exit(0 if ok else 1)
