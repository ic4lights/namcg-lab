"""Proposal 287 r1, Q1: the quadratic fluctuation density of the Yang-Mills term of eq:Smatrix in the Poisson limit.
With {f,g} = Theta^{mn} d_m f d_n g, X^a = x^a + eps A^a (matrix chart), the density rho eta_ac eta_bd F^ab F^cd,
F^ab = {X^a, X^b}, rho = |Pf omega| (trace -> integral with weight rho).  Checks, for symbolic Theta(x), A^a(x):
  (1) the eps^2 coefficient contains no derivative of Theta (so no derivative of omega, G or rho),
  (2) every A in it is differentiated (bilinear in dA), i.e. no term A^2 x (background) and no A dA term;
  (3) tooth: the eps^2 coefficient of the equation-of-motion operator (Euler-Lagrange of the density, with rho
      held as a function of Theta) does contain first derivatives of Theta (the composite connection of the vector
      operator), so check (1) is not vacuous.
Usage: python q1_action_287.py
"""
import itertools
import sympy as sp

x = sp.symbols('x0:4'); eps = sp.symbols('eps')
th = {}
Th = sp.zeros(4)
for m, n in itertools.combinations(range(4), 2):
    f = sp.Function(f'T{m}{n}')(*x); Th[m, n] = f; Th[n, m] = -f
A = [sp.Function(f'A{a}')(*x) for a in range(4)]
pb = lambda f, g: sum(Th[m, n] * sp.diff(f, x[m]) * sp.diff(g, x[n]) for m in range(4) for n in range(4))
X = [x[a] + eps * A[a] for a in range(4)]
F = sp.Matrix(4, 4, lambda a, b: pb(X[a], X[b]))
rho = sp.Symbol('rho')            # algebraic in Theta; held symbolic (undifferentiated weight)
L = rho * sum(F[a, b] ** 2 for a in range(4) for b in range(4))
L2 = sp.expand(L).coeff(eps, 2)
derivs_T = [d for d in L2.atoms(sp.Derivative) if d.expr.func.__name__.startswith('T')]
undiff_A = sp.expand(L2.subs({sp.Derivative(A[a], x[m]): sp.Symbol(f'dA{a}{m}') for a in range(4) for m in range(4)}))
has_bare_A = any(undiff_A.has(A[a]) for a in range(4))
print(f'(1) derivatives of Theta in the eps^2 density: {len(derivs_T)} (expect 0)')
print(f'(2) undifferentiated A in the eps^2 density: {has_bare_A} (expect False)')
# (3) tooth: Euler-Lagrange operator of the quadratic density for component A0 contains d Theta
dA = {(a, m): sp.Symbol(f'dA{a}{m}') for a in range(4) for m in range(4)}
Lq = undiff_A
EL = -sum(sp.diff(sp.diff(Lq, dA[(0, m)]).subs({dA[k]: sp.diff(A[k[0]], x[k[1]]) for k in dA}), x[m]) for m in range(4))
derivs_T_EL = [d for d in sp.expand(EL).atoms(sp.Derivative) if d.expr.func.__name__.startswith('T')]
print(f'(3) TOOTH: derivatives of Theta in the Euler-Lagrange operator: {len(derivs_T_EL)} (expect > 0)')
