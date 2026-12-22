"""Item 257 r2 (review-r1 F1): the double of a constant-metric half-space is isometric to (R^4, G)
by a piecewise-linear map fixing Pi = {x^2 = 0} pointwise; in the chart the doubled metric P G P
flips exactly the components with one index normal to Pi.  Tooth: the chart reflection P alone is
not a G-isometry for generic G (so the chart double is not (R^4,G) by a single linear map).
Run: python verify_double_r2.py
"""
import sympy as sp
g = sp.symbols('g11 g12 g13 g14 g22 g23 g24 g33 g34 g44')
G = sp.Matrix([[g[0], g[1], g[2], g[3]], [g[1], g[4], g[5], g[6]], [g[2], g[5], g[7], g[8]], [g[3], g[6], g[8], g[9]]])
P = sp.diag(1, -1, 1, 1)                       # chart reflection x^2 -> -x^2 (index 1 = x^2)
e2 = sp.Matrix([0, 1, 0, 0])
n = G.inv() * e2                               # G-normal vector of Pi
RG = sp.eye(4) - 2 * n * e2.T / (e2.T * n)[0]  # G-orthogonal reflection across Pi
M = RG * P
ok = []
d = sp.simplify(RG.T * G * RG - G); ok.append(('RG is a G-isometry', d == sp.zeros(4)))
d = sp.simplify(M.T * G * M - P * G * P); ok.append(('M^T G M = P G P (doubled metric on H_+)', d == sp.zeros(4)))
for v in (sp.Matrix([1, 0, 0, 0]), sp.Matrix([0, 0, 1, 0]), sp.Matrix([0, 0, 0, 1])):
    ok.append(('M fixes Pi basis vector', sp.simplify(M * v - v) == sp.zeros(4, 1)))
ok.append(('M maps H_+ to H_+ (x^2 component of M e2 = 1)', sp.simplify((M * e2)[1]) == 1))
flip = sp.simplify(P * G * P - G)
pattern = {(i, j) for i in range(4) for j in range(4) if flip[i, j] != 0}
ok.append(('P G P - G nonzero exactly on one-normal-index components',
           pattern == {(0, 1), (1, 0), (1, 2), (2, 1), (1, 3), (3, 1)}))
num = {gi: v for gi, v in zip(g, [2, sp.Rational(1, 3), 0, sp.Rational(1, 5), 3, sp.Rational(1, 7), 0, 1, 0, 2])}
ok.append(('TOOTH P alone not a G-isometry for generic G', (P.T * G * P - G).subs(num) != sp.zeros(4)))
for name, v in ok:
    print(('PASS ' if v else 'FAIL ') + name)
print('ALL ' + ('PASS' if all(v for _, v in ok) else 'FAIL'))
