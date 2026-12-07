r"""N1 check: sign of T^ent under appF eq:appF-Tent vs ch11 eq:Tent-var.

Convention (ch02 eq:T-def): T_{mu nu} = -(2/sqrt(-g)) dS/dg^{mu nu}, S an action.
ch11 eq:Tent-var: S_ent[g] = -int dt U_ent[g]  (L = -U, potential energy U).
appF eq:appF-Tent (PRE): T = -(2/sqrt(-g)) dU_ent/dg^{mu nu}.

Test 1 (local control): U = int d^3x sqrt(-g) V with constant V, so that
int dt U = int d^4x sqrt(-g) V.  A static potential energy V must give T_00 = +V
(positive energy density for positive potential energy), as for any scalar potential.
Test 2 (general U[g]): both rules are linear in the functional, so T_appF = -T_ch11
identically, for every U[g] (including the non-local mutual-information U_ent).
Test 3 (time integral): with time discretised, d(sum_k dt U_k)/(dt dg_k) = dU_k/dg_k,
so the int dt is a 3d->4d density conversion, not a second discrepancy.
"""
import sympy as sp

# general symmetric inverse metric g^{mu nu}
ginv = sp.Matrix(4, 4, lambda i, j: sp.Symbol('gi%d%d' % (min(i, j), max(i, j))))
syms = sorted(ginv.free_symbols, key=lambda s: s.name)
g = ginv.inv()
detg = g.det()
V = sp.Symbol('V')
eta_inv = {sp.Symbol('gi%d%d' % (i, j)): (sp.Integer(-1) if i == j == 0 else (sp.Integer(1) if i == j else 0))
           for i in range(4) for j in range(i, 4)}
sqrtmg = sp.sqrt(-detg)


def dsym(expr, i, j):
    # derivative w.r.t. symmetric component g^{ij}; off-diagonal symbol appears twice -> factor 1/2
    s = sp.Symbol('gi%d%d' % (min(i, j), max(i, j)))
    d = sp.diff(expr, s)
    return d if i == j else d / 2


def T_from(action_density, i, j):
    return (-2 / sqrtmg * dsym(action_density, i, j)).subs(eta_inv)


S_ch11 = -sqrtmg * V          # density of S_ent = -int dt U = -int d^4x sqrt(-g) V
S_appF = +sqrtmg * V          # appF varies U itself: density of int dt U
T00_ch11 = sp.simplify(T_from(S_ch11, 0, 0))
T00_appF = sp.simplify(T_from(S_appF, 0, 0))
T11_ch11 = sp.simplify(T_from(S_ch11, 1, 1))
T01_ch11 = sp.simplify(T_from(S_ch11, 0, 1))
print('identity check d sqrt(-g)/d g^{mn} = -1/2 sqrt(-g) g_mn at eta:',
      all(sp.simplify((dsym(sqrtmg, i, j) + sp.Rational(1, 2) * sqrtmg * g[i, j]).subs(eta_inv)) == 0
          for i in range(4) for j in range(4)))
print('T00 (ch11 eq:Tent-var rule) =', T00_ch11)
print('T00 (appF PRE rule)         =', T00_appF)
print('T11 (ch11) =', T11_ch11, '; T01 (ch11) =', T01_ch11)
assert T00_ch11 == V and T00_appF == -V
print('TEST1 PASS: ch11 rule gives T00=+V (correct for potential energy); appF PRE rule gives T00=-V')

# Test 2: arbitrary functional of metric -> exact sign flip
F = sp.Function('F')(*syms)
d_ch11 = -2 / sqrtmg * sp.diff(-F, syms[0])
d_appF = -2 / sqrtmg * sp.diff(F, syms[0])
assert sp.simplify(d_ch11 + d_appF) == 0
print('TEST2 PASS: for arbitrary U[g], T_appF(PRE) + T_ch11 = 0 identically (opposite overall sign)')

# Test 3: discretised time integral
N = 5
dt = sp.Symbol('dt', positive=True)
gk = sp.symbols('g0:%d' % N)
Uf = sp.Function('U')
Sdisc = -sum(dt * Uf(gk[k]) for k in range(N))
k = 2
lhs = sp.diff(Sdisc, gk[k]) / dt          # 4d functional derivative of S at slice k
rhs = -sp.diff(Uf(gk[k]), gk[k])          # minus equal-time derivative of U_k
assert sp.simplify(lhs - rhs) == 0
print('TEST3 PASS: dS/(dt dg_k) = -dU_k/dg_k: the time integral only converts densities;')
print('            the residual discrepancy is the overall sign alone')
print('N1 VERDICT: appF PRE eq:appF-Tent = -(ch11 eq:Tent-var); sign error in appF')
