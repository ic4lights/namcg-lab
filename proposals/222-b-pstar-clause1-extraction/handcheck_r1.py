"""Item 222 hand-derivation aid: the (x1,x2)-constant-coefficient extraction for residual (3,0,1) and
(3,1,0), printed step by step, independent of verify_clause1.py's FORCING table.  Method B (r^2 kept
formal as S; Dx(e,i) = d_i e + 2 x_i d_S e for i<2).  The point of the (x1,x2)-monomial-coefficient
extraction is that, with S formal, the terms x1^2 d_S A and x2^2 d_S A are NOT constant in (x1,x2), so
the (x1,x2)-constant coefficient of delta-Theta_{01} = 2 t1^2 (x1^2 d_S A + x2^2 d_S A + A) is 2 t1^2 A,
and the forcing multiple of d_3 A is read off the constant part alone.

Run from the repository root:
    python proposals/222-b-pstar-clause1-extraction/handcheck_r1.py
Expected: the four printed constant coefficients and the two 'True' lines.
"""
import sympy as sp
x1, x2, x3, x4, S = sp.symbols('x1 x2 x3 x4 S', real=True)
X = [x1, x2, x3, x4]
t1, t2 = sp.symbols('t1 t2', nonzero=True)
P4 = [1, -1, 1, 1]; L4 = [-1, 1, 1, 1]


def blockTh(a, b):
    T = sp.zeros(4); T[0, 1] = a; T[1, 0] = -a; T[2, 3] = b; T[3, 2] = -b; return T


def Dx(e, i):
    out = sp.diff(e, X[i])
    if i < 2:
        out += 2 * X[i] * sp.diff(e, S)
    return sp.expand(out)


A = sp.Function('A')(S, x3, x4); C = sp.Function('C')(S, x3, x4)
B3 = sp.Function('B3')(S, x3, x4); B4 = sp.Function('B4')(S, x3, x4)
varpi = [-A * x2 + C * x1, A * x1 + C * x2, B3, B4]
Thb = blockTh(t1, t2)
dal = sp.Matrix(4, 4, lambda i, j: sp.expand(Dx(varpi[j], i) - Dx(varpi[i], j)))
Th1 = (- (Thb * dal * Thb)).applyfunc(sp.expand)
cc = lambda e: dict(sp.Poly(e, x1, x2).terms()).get((0, 0), 0)

d01 = sp.expand(dal[0, 1])
print('dal[0,1] =', d01)
print('  (x1,x2)-const coeff of dal[0,1]:', cc(d01))
dth01 = sp.expand(Th1[0, 1])
print('Th1[0,1] =', sp.factor(dth01))
print('  (x1,x2)-const coeff of Th1[0,1]:', sp.factor(cc(dth01)))
N301 = sp.expand(sum(Thb[a, 3] * Dx(Th1[0, 1], a) for a in range(4)))
print('N^3_{01} =', sp.factor(N301))
print('  (x1,x2)-const coeff of N^3_{01}:', sp.factor(cc(N301)))
resid = sp.expand(N301 - sp.Integer(P4[3] * L4[0] * L4[1]) * N301.subs(x2, -x2))
print('residual(3,0,1) =', sp.factor(resid))
cr = cc(resid)
print('  (x1,x2)-const coeff of residual(3,0,1):', sp.factor(cr))
print('  equals 4 t1^2 t2 * d_3 A ?', sp.expand(cr - 4 * t1**2 * t2 * sp.diff(A, x3)) == 0)
N310 = sp.expand(sum(Thb[a, 3] * Dx(Th1[1, 0], a) for a in range(4)))
resid310 = sp.expand(N310 - sp.Integer(P4[3] * L4[1] * L4[0]) * N310.subs(x2, -x2))
cr310 = cc(resid310)
print('residual(3,1,0) const coeff:', sp.factor(cr310),
      ' equals -4 t1^2 t2 d_3 A ?', sp.expand(cr310 + 4 * t1**2 * t2 * sp.diff(A, x3)) == 0)