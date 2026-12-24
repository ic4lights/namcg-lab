"""Item 279 r1 verification (sympy, exact).  Run from the repo root:
    python proposals/279-corr-P2-1-P3-1/verify_279.py
Part P3: the toy commutator of appH 'A finite-N matrix toy for the class relations'.
Part P2: the two extensions of a twisted Dirac block (values quoted in appH L3861/L4048/L4778).
Every claim has a tooth: a mutated input that must make the check FAIL."""
import sympy as sp

th, ph, psi = sp.symbols('theta phi psi', real=True)
f = sp.Function('f')(th, ph, psi)
g = sp.Function('g')(th, ph, psi)
X = (th, ph, psi)

def vf(c):                      # vector field from components in (d_theta, d_phi, d_psi); xi = d_psi
    return lambda h: sum(ci * sp.diff(h, x) for ci, x in zip(c, X))

def br(A, B):                   # commutator components of two vector fields given by component lists
    return [sp.simplify(sum(A[j] * sp.diff(B[i], X[j]) - B[j] * sp.diff(A[i], X[j]) for j in range(3)))
            for i in range(3)]

ok = True
def check(name, cond):
    global ok
    print(('PASS ' if cond else 'FAIL ') + name)
    ok = ok and bool(cond)

# toy data: e1 = d_theta, e2 = csc d_phi, omega^{12} = -cos dphi -> omega_1 = 0, omega_2 = -cot
om2 = -sp.cos(th) / sp.sin(th)
D1 = [1, 0, 0]
D2 = [0, 1 / sp.sin(th), -om2]          # D_a = e_a - omega_a xi
XI = [0, 0, 1]
C = br(D1, D2)
target = [sp.simplify(-sp.cot(th) * D2[i] - XI[i]) for i in range(3)]
check('P3.1 [D1,D2] = -cot D2 - xi exactly', all(sp.simplify(C[i] - target[i]) == 0 for i in range(3)))
check('P3.2 xi-component of [D1,D2] is -csc^2', sp.simplify(C[2] + 1 / sp.sin(th)**2) == 0)
check('P3.3 split -csc^2 = -cot^2 (from -cot D2) + (-1) (from -xi)',
      sp.simplify(-sp.cot(th) * D2[2] - 1 + 1 / sp.sin(th)**2) == 0)
# the commutator of two vector fields is a derivation (first order): Leibniz defect vanishes
Cv = vf(C)
lei = sp.simplify(Cv(f * g) - f * Cv(g) - g * Cv(f))
check('P3.4 [D1,D2] obeys Leibniz (is first order) -> old sentence false as written', lei == 0)
# xi = S_12 is a derivation (first order), not an operator of order zero
xiv = vf(XI)
check('P3.5 xi = S_12 is a first-order derivation (Leibniz defect 0)', sp.simplify(xiv(f * g) - f * xiv(g) - g * xiv(f)) == 0)
# TOOTH for P3.4/P3.5: a multiplication operator F (order zero) has nonzero Leibniz defect
Fm = sp.Function('F')(th, ph, psi)
check('P3.T1 tooth: order-zero multiplication fails Leibniz', sp.simplify(Fm * f * g - f * (Fm * g) - g * (Fm * f)) != 0)
# pointwise independence of D1, D2, xi: the remainder -xi is not in the C^infty-span of the D_a
M = sp.Matrix([D1, D2, XI])
check('P3.6 det(D1,D2,xi) != 0 (frame of TZ), so -xi not in span of D_a', sp.simplify(M.det()) != 0)
a, b = sp.symbols('a b')
sol = sp.solve([sp.Eq(C[i], a * D1[i] + b * D2[i]) for i in range(3)], [a, b], dict=True)
check('P3.7 [D1,D2] = a D1 + b D2 has no solution', sol == [])
# TOOTH: flat connection on the same frame (omega_2 = 0): commutator IS in the span (curvature slot absent)
D2f = [0, 1 / sp.sin(th), 0]
Cf = br(D1, D2f)
solf = sp.solve([sp.Eq(Cf[i], a * D1[i] + b * D2f[i]) for i in range(3)], [a, b], dict=True)
check('P3.T2 tooth: with omega=0 the commutator lies in the span (a=0, b=-cot)',
      solf != [] and sp.simplify(solf[0][b] + sp.cot(th)) == 0)
# TOOTH: a wrong target (-cot D2 + xi) must fail
wrong = [sp.simplify(-sp.cot(th) * D2[i] + XI[i]) for i in range(3)]
check('P3.T3 tooth: sign-flipped target rejected', any(sp.simplify(C[i] - wrong[i]) != 0 for i in range(3)))
# curvature two-form d omega^{12} on (e1,e2): d(-cos dphi) = sin dtheta^dphi -> value on (e1, csc d_phi) = 1
check('P3.8 d omega^{12}(e1,e2) = +1, R_12^12 = -1 gives slot (1/2)R S = -xi',
      sp.simplify(sp.diff(-sp.cos(th), th) * 1 * (1 / sp.sin(th))) == 1)
# [lambda xi, D_a] = -(D_a lambda) xi for lambda on the base
lam = sp.Function('lam')(th, ph)
for nm, Da in (('D1', D1), ('D2', D2)):
    Cl = br([0, 0, lam], Da)
    Dl = sum(Da[i] * sp.diff(lam, X[i]) for i in range(3))
    check('P3.9 [lam xi,%s] = -(%s lam) xi' % (nm, nm), all(sp.simplify(Cl[i] - [0, 0, -Dl][i]) == 0 for i in range(3)))

# ---- observation O1 (not edited in this package): first class relation and torsion of the toy fields
check('O1.a [xi,D1] = 0 for the toy fields', all(sp.simplify(v) == 0 for v in br(XI, D1)))
# Euclidean class relation [S_12, D_1] = eta_12 D_1 - eta_11 D_2 = -D_2 would need a nonzero commutator
check('O1.b hence [S_12,D_1] = -D_2 fails for S_12 = +-xi', any(sp.simplify(v) != 0 for v in D2))
# canonical (equivariant) horizontal fields B_a = rotation(psi) applied to D_a
c, s = sp.cos(psi), sp.sin(psi)
B1 = [sp.simplify(c * D1[i] - s * D2[i]) for i in range(3)]
B2 = [sp.simplify(s * D1[i] + c * D2[i]) for i in range(3)]
x1 = br(XI, B1)
check('O1.c [xi,B1] = -B2, i.e. [S_12,B_1] = -B_2 with S_12 = xi',
      all(sp.simplify(x1[i] + B2[i]) == 0 for i in range(3)))
x2 = br(XI, B2)
check('O1.c2 [xi,B2] = B1, i.e. [S_12,B_2] = +B_1', all(sp.simplify(x2[i] - B1[i]) == 0 for i in range(3)))
# TOOTH: the opposite rotation sense leaves a horizontal (torsion-like) coefficient 2 cot
B1w = [sp.simplify(c * D1[i] + s * D2[i]) for i in range(3)]
B2w = [sp.simplify(-s * D1[i] + c * D2[i]) for i in range(3)]
cw = sp.simplify(sp.Matrix([B1w, B2w, XI]).T.LUsolve(sp.Matrix(br(B1w, B2w))))
check('O1.T tooth: opposite rotation sense gives nonzero horizontal coefficients', sp.simplify(cw[0]) != 0)
CB = br(B1, B2)
# decompose CB in the frame (B1, B2, xi)
MB = sp.Matrix([B1, B2, XI]).T
coef = sp.simplify(MB.LUsolve(sp.Matrix(CB)))
print('   [B1,B2] in frame (B1,B2,xi):', list(coef))
check('O1.d [B1,B2] = -xi exactly: zero torsion coefficient, curvature slot only',
      sp.simplify(coef[0]) == 0 and sp.simplify(coef[1]) == 0 and sp.simplify(coef[2] + 1) == 0)

# ---- Part P2: the two Dirac extensions differ (values quoted from appH; arithmetic re-checked)
n = sp.symbols('n', positive=True, integer=True)
def twists(N):
    return [sp.Rational(k, N) for k in [sp.Rational(2 * j - (N - 1), 2) for j in range(N)]]
for N in range(1, 9):
    ak = twists(N)
    s2 = sum(x**2 for x in ak); s1 = sum(abs(x) for x in ak)
    exp1 = sp.Rational(N, 4) if N % 2 == 0 else sp.Rational(N * N - 1, 4 * N)
    check('P2.1 n=%d: sum a_k^2 = (n^2-1)/(12n)' % N, s2 == sp.Rational(N * N - 1, 12 * N))
    check('P2.2 n=%d: componentwise-regular extra sum|a_k| = %s (parity formula)' % (N, exp1), s1 == exp1)
    if N > 1:
        check('P2.3 n=%d: the two domains give different traces (sum|a_k| != 0)' % N, s1 != 0)
# TOOTH: claim "Friedrichs = less singular" would need sum|a_k| = 0, false for n=2
check('P2.T1 tooth: equality of the extensions refuted at n=2', sum(abs(x) for x in twists(2)) == sp.Rational(1, 2))
print('ALL CHECKS PASS' if ok else 'SOME CHECK FAILED')
