"""Item 211 symbolic proof-check: general radial block background (F = F0 + F1 r^2, b a general 2-jet) and a
GENERAL cubic one-form varpi (all 140 coefficients symbolic) with delta rho = 0 solved through x-degree 2.
Since the data at the origin use only the x-degree <= 2 jet of d(varpi), this checks formulas (X) and (E) for every
closed fixed-volume first-order direction at a point of Sigma, exactly.  Runtime about 150 s."""
import sys, time
import sympy as sp
sys.path.insert(0, __import__('os').path.dirname(__file__))
import jet211 as jt

T0 = time.time()
X = sp.symbols('x1 x2 x3 x4')
x1, x2, x3, x4 = X
BG = sp.symbols('F0 F1 b0 b3 b4 b33 b34 b44', positive=True)
F0, F1, b0, b3, b4, b33, b34, b44 = BG
r2 = x1**2 + x2**2
Fexpr = F0 + F1 * r2
bexpr = b0 + b3 * x3 + b4 * x4 + b33 * x3**2 / 2 + b34 * x3 * x4 + b44 * x4**2 / 2

monos = [m for m in sp.itermonomials(X, 3)]
monos = sorted(monos, key=sp.default_sort_key)
coef = {}
varpi = []
for mu in range(4):
    e = 0
    for m in monos:
        s = sp.Symbol('c%d_%s' % (mu, str(m).replace('*', '').replace('**', '')))
        coef[(mu, m)] = s
        e += s * m
    varpi.append(e)
# impose delta rho = 0 through x-degree 2: solve for the coefficients of x1*m (|m| <= 2) in varpi_2
dw34 = sp.diff(varpi[3], x3) - sp.diff(varpi[2], x4)
dw12 = sp.diff(varpi[1], x1) - sp.diff(varpi[0], x2)
# delta Pf = omega_bar_12 dw34 + omega_bar_34 dw12 = -(F dw34 + b dw12)
drho = sp.expand(-(Fexpr * dw34 + bexpr * dw12))
eqs = sp.Poly(drho, *X)
eqlist = [c for mono, c in eqs.terms() if sum(mono) <= 2]
unk = [coef[(1, m)] for m in monos if sp.Poly(m, *X).degree(x1) >= 1 and sp.Poly(m, *X).total_degree() <= 3]
sol = sp.solve(eqlist, unk, dict=True)
assert len(sol) == 1
sol = sol[0]
print('solved %d delta-rho equations for %d unknowns' % (len(eqlist), len(sol)))
varpi = [sp.expand(v.subs(sol)) for v in varpi]
free = sorted({s for v in varpi for s in v.free_symbols} - set(X) - set(BG), key=str)
params = list(BG) + free
J = jt.Jets(params)
f, bb, omb = jt.background(J, Fexpr, bexpr)
dom = jt.d_of_oneform(J, varpi)
om, Th, G, Gi, rho = jt.fields(J, omb, dom)
# delta rho jet vanishes through degree 2
assert all(m[4] == 0 for m in rho.monoms()), 'delta rho != 0'
print('delta rho = 0 through x-degree 2 (exact); t=%.1fs' % (time.time() - T0))
s0, s1 = jt.sigma_density(J, G)
Es = jt.E_scalar(J, G, Gi, rho)
Xe = jt.Xeta(J, Th)
BB = jt.trBB(J, Th, G)
print('fields done t=%.1fs' % (time.time() - T0))
DE = jt.Dof(J, s0, s1, Es)
DX = jt.Dof(J, s0, s1, Xe)
DB = jt.Dof(J, s0, s1, BB)
print('s0 =', s0, ' delta a =', s1)
print('D[E_s] =', DE)
print('D[X]   =', DX)
print('D[trBB]=', DB)
# predictions
K = J.K
def jx(i, j, mono):
    return K.to_sympy(J.jet_x(dom[i][j], mono, 0))
w34 = jx(2, 3, (0, 0, 0, 0)); w34_3 = jx(2, 3, (0, 0, 1, 0)); w34_4 = jx(2, 3, (0, 0, 0, 1))
da_pred = -2 * b0 * w34
# d_beta(delta a / b^2) = d_beta(-2 w34 / b)
g3 = -2 * (w34_3 / b0 - w34 * b3 / b0**2)
g4 = -2 * (w34_4 / b0 - w34 * b4 / b0**2)
tang = (b3 * g3 + b4 * g4) / b0
dvec = [jx(0, 2, (1, 0, 0, 0)) + jx(1, 2, (0, 1, 0, 0)), jx(0, 3, (1, 0, 0, 0)) + jx(1, 3, (0, 1, 0, 0))]
Jt = dvec[1] * b3 - dvec[0] * b4
Epred = -4 * F1 / F0**3 * da_pred + tang / 4 - Jt / (2 * F0**2)
res = [sp.simplify(s1 - da_pred) == 0, sp.simplify(DX - 2 * tang) == 0, sp.simplify(DB + DX) == 0,
       sp.simplify(DE - Epred) == 0]
print('delta a = -2 b0 dw34:', res[0])
print('(X) D[X] = 2 dlnb.d(delta a/b^2):', res[1], '| D[trBB] = -D[X]:', res[2])
print('(E) D[E_s] = -4F1F0^-3 delta a + tang/4 - Jt/(2F0^2):', res[3])
ctl = [sp.simplify(DE - (Epred + tang / 4)) != 0, sp.simplify(DE - (Epred + Jt)) != 0,
       sp.simplify(DX - 2 * tang * (1 + F1)) != 0]
print('controls (perturbed tang coefficient, perturbed Jt coefficient, F1-dependent X) rejected:', ctl)
ok = all(res) and all(ctl)
print('VERIFY211-SYM', 'PASS' if ok else 'FAIL', 'elapsed %.1fs' % (time.time() - T0))
sys.exit(0 if ok else 1)
