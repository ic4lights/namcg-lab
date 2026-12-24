"""Item 268 r2, F3 record check: the Ward residual (lambda+k)E - lambda m^2 T, k = c/(16 pi G),
under three readings. Algebra only; the geometry (k) is from deltaA_norm_check.py."""
import sympy as sp
lam, c, G, m2, E, T = sp.symbols('lambda c G m2 E T')
k = c / (16 * sp.pi * G)
res = (lam + k) * E - lam * m2 * T
# (a) on-shell: E = m2 T. Residual = k m2 T for every lambda (incl. lambda = 0, lambda = 2/c).
on = sp.simplify(res.subs(E, m2 * T))
print('on-shell residual:', on, '| lambda-free:', not on.has(lam))
assert sp.simplify(on - k * m2 * T) == 0
# teeth: off-shell residual depends on lambda
assert sp.diff(res, lam) != 0
print('CTRL-FIRED off-shell residual depends on lambda')
# (b) Ward condition replacing FP, lambda = 2/c: E = m2_eff T
sol = sp.solve(sp.Eq(res.subs(lam, 2 / c), 0), E)[0]
meff = sp.simplify(sol / T)
print('renormalised mass^2 (lambda=2/c):', meff)
assert sp.simplify(meff - m2 / (1 + c**2 / (32 * sp.pi * G))) == 0
# (c) with eq:Top-norm lambda = -k: residual = k m2 T (same as on-shell)
assert sp.simplify(res.subs(lam, -k) - k * m2 * T) == 0
print('Top-norm residual = k m2 T')
# pointwise step: symmetric X with X_ab u^a u^b = 0 for all u in an open (timelike) set vanishes
X = sp.Matrix(4, 4, lambda i, j: sp.Symbol('X%d%d' % (min(i, j), max(i, j))))
us = [(1, 0, 0, 0), (1, sp.Rational(1, 2), 0, 0), (1, 0, sp.Rational(1, 2), 0), (1, 0, 0, sp.Rational(1, 2)),
      (1, -sp.Rational(1, 2), 0, 0), (1, 0, -sp.Rational(1, 2), 0), (1, 0, 0, -sp.Rational(1, 2)),
      (1, sp.Rational(1, 3), sp.Rational(1, 3), 0), (1, sp.Rational(1, 3), 0, sp.Rational(1, 3)),
      (1, 0, sp.Rational(1, 3), sp.Rational(1, 3))]
eqs = [(sp.Matrix([u]) * X * sp.Matrix(u))[0] for u in us]
s = sp.solve(eqs, list(X.free_symbols), dict=True)[0]
print('timelike u^a u^b X_ab = 0 (10 vectors) forces X = 0:', all(v == 0 for v in s.values()) and len(s) == 10)
assert len(s) == 10 and all(v == 0 for v in s.values())
s9 = sp.solve(eqs[:9], list(X.free_symbols), dict=True)[0]
print('CTRL-%s 9 vectors leave a free component' % ('FIRED' if len(s9) < 10 or any(v != 0 for v in s9.values()) else 'DEAD'))
print('ALL PASS')
