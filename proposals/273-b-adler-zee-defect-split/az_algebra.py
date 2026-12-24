"""Adler-Zee bookkeeping of the order-Lambda^2 induced density and of the item-266 defect (proposal 273).

Inputs (all quoted from appH, not derived here):
  [d1] induced Lambda^2 density, units c (scalar component = 1/6):  (N_tot/6) rho R[g_rho] + kappa_X rho^2 X,
       N_tot = N_s + 2 - 4 n_D, kappa_X = 1 - n_D/2  (paragraphs on the order Lambda^2 / local frame rotations).
  [d2] rho R[g_rho] = sqrt(G) (R_G + 3 Box ln rho - 3/2 |V|^2)   (paragraph on Moser variables; 4d conformal rule, rederived below).
  [d3] fixed-state replica area coefficient with antiperiodic Dirac gluing: c_A = N_tot/6 + n_D
       (paragraph on the order Lambda^2); with the Gauss-law edge sector (electric centre input): c_A - 1.
  [d4] alpha family (n_D = 0): connection density on J = 0 backgrounds ((3+alpha)/6) rho R[g_rho] + rho^2 X;
       recorded c_T(alpha) = (N_s+alpha-1)/6 - 11/3, c_A(alpha) = (N_s+alpha+1)/6 (gauge-parameter paragraph).
  [I2] proved in prove_scalar_identities.py:  X = -4 R + 6 |V|^2 - 10 Box ln rho - 2 d_nu J^nu.
Everything below is exact rational / polynomial algebra (sympy).
"""
import sympy as sp

Ns, nD, al = sp.symbols('N_s n_D alpha')
R, V2, box, divJ, VJ = sp.symbols('R V2 Box divJ VJ')   # per sqrt(G): R_G, |V|^2, Box ln rho, d.J ; VJ = V_nu J^nu

Ntot = Ns + 2 - 4 * nD
kX = 1 - nD / sp.Integer(2)

# [d2] check: 4d conformal rule.  g = e^{2 phi} G with phi = -(1/2) ln rho:
# R[g] = e^{-2phi}(R_G - 6 Box phi - 6 |d phi|^2) ; sqrt(g) = e^{4 phi} sqrt(G) = sqrt(G)/rho^2 = 1 (sqrt G = rho^2)
phi_box, phi_sq = -box / 2, V2 / 4
Rg_times_rho_over_sqrtG = sp.expand(sp.Symbol('rho') * sp.Symbol('rho') ** -1 * (R - 6 * phi_box - 6 * phi_sq))
assert sp.simplify(Rg_times_rho_over_sqrtG - (R + 3 * box - sp.Rational(3, 2) * V2)) == 0
print('[d2] rho R[g_rho] / sqrt(G) = R + 3 Box ln rho - 3/2 |V|^2   (4d conformal rule): OK')

rhoRg = R + 3 * box - sp.Rational(3, 2) * V2          # per sqrt(G)
X_I2 = -4 * R + 6 * V2 - 10 * box - 2 * divJ           # (I2)

dens = sp.expand(Ntot / 6 * rhoRg + kX * X_I2)
cR = dens.coeff(R)
cV2 = dens.coeff(V2)
cbox = dens.coeff(box)
cdJ = dens.coeff(divJ)
cT_ms = Ntot / 6 - 4 * kX
print('coefficient of R_G   :', sp.simplify(cR), '  == c_T (manuscript N_tot/6 - 4 kappa_X):', sp.simplify(cR - cT_ms) == 0)
print('coefficient of |V|^2 : b =', sp.simplify(cV2), '  == 6 kappa_X - N_tot/4:', sp.simplify(cV2 - (6 * kX - Ntot / 4)) == 0)
print('coefficient of Box ln rho (a divergence after sqrt G):', sp.simplify(cbox))
print('coefficient of d.J   :', sp.simplify(cdJ), ' -> rho^2 d.J = d(rho^2 J) - 2 rho^2 V.J : term', sp.simplify(-2 * cdJ), '* rho^2 V.J')
assert sp.simplify(cR - cT_ms) == 0
# divergence identity used: rho^2 d_nu J^nu = d_nu(rho^2 J^nu) - 2 rho^2 V_nu J^nu  (d rho^2 = 2 rho^2 V)
r = sp.Function('r')(sp.Symbol('x'))
Jf = sp.Function('J')(sp.Symbol('x'))
x = sp.Symbol('x')
lhs = r ** 2 * sp.diff(Jf, x)
rhs = sp.diff(r ** 2 * Jf, x) - 2 * r ** 2 * (sp.diff(r, x) / r) * Jf
assert sp.simplify(lhs - rhs) == 0
print('divergence identity rho^2 dJ = d(rho^2 J) - 2 rho^2 V.J : OK (one-variable symbolic check)')

# per-sector Adler-Zee table (alpha = 1), units c
print('\nPer-sector table (fixed-state replica, antiperiodic Dirac gluing, alpha = 1):')
print(' sector            weight   c_A (i)    c_T      Delta = c_T - c_A')
rows = {
    'scalar component': (1, sp.Rational(1, 6), sp.Rational(1, 6) * 1 + 0),
    'ghost (scalar op)': (-2, sp.Rational(1, 6), sp.Rational(1, 6)),
    'connection (4)': (1, sp.Rational(4, 6), sp.Rational(4, 6) - 4),
}
tot_cA = tot_cT = 0
for k, (w, cA, cT) in rows.items():
    print(f' {k:18s} {w:4d}    {str(w*cA):8s} {str(w*cT):8s} {str(w*(cT-cA))}')
# Dirac: N_tot carries -4 per Dirac (four components, weight -1, 1/6 each), kappa_X carries -1/2 per Dirac,
# antiperiodic gluing adds +1 per Dirac to c_A (paragraph on the spin term).
cA_D = -sp.Rational(4, 6) + 1
cT_D = -sp.Rational(4, 6) - 4 * (-sp.Rational(1, 2))
print(f' {"Dirac field":18s} {"":4s}    {str(cA_D):8s} {str(cT_D):8s} {str(cT_D-cA_D)}')
cA_tot = Ntot / 6 + nD
cT_tot = cT_ms
Delta = sp.simplify(cT_tot - cA_tot)
print('total: c_A =', sp.simplify(cA_tot), '; c_T =', sp.simplify(cT_tot), '; Delta =', Delta)
assert sp.simplify(Delta - (nD - 4)) == 0
assert sp.simplify(Ns * sp.Rational(1, 6) + (-2) * sp.Rational(1, 6) + sp.Rational(4, 6) + nD * cA_D - cA_tot) == 0
assert sp.simplify(Ns * sp.Rational(1, 6) + (-2) * sp.Rational(1, 6) + sp.Rational(4, 6) - 4 + nD * cT_D - cT_tot) == 0
print('sector sums reproduce c_A and c_T: OK ; Delta = n_D - 4 (manuscript c_A - c_T = 4 - n_D): OK')
print('with the Gauss-law edge sector (c_A -> c_A - 1): Delta_edge =', sp.simplify(Delta + 1))

# alpha family (n_D = 0)
cT_alpha = sp.expand(Ns / 6 - sp.Rational(2, 6) + (3 + al) / 6 - 4)          # from [d4] + (I2)
cT_alpha_ms = (Ns + al - 1) / 6 - sp.Rational(11, 3)
cA_alpha_ms = (Ns + al + 1) / 6
print('\nalpha family: c_T(alpha) from (I2) =', sp.simplify(cT_alpha), '; recorded fit', sp.simplify(cT_alpha_ms),
      '; equal:', sp.simplify(cT_alpha - cT_alpha_ms) == 0)
print('Delta(alpha) = c_T(alpha) - c_A(alpha) =', sp.simplify(cT_alpha - cA_alpha_ms))
assert sp.simplify(cT_alpha - cT_alpha_ms) == 0 and sp.simplify(cT_alpha - cA_alpha_ms + 4) == 0

# content lines and the defect split  D = c_A F = c_T F + (c_A - c_T) F
print('\nc_T = 0  <=>  N_s =', sp.solve(sp.Eq(cT_tot, 0), Ns)[0])
print(' content     c_A    c_T   Delta   -Delta/c_A (fraction of the defect that is -(ii)-(iii))')
for (s_, d_) in [(0, 0), (6, 0), (22, 0), (6, 2), (14, 1), (6, 1), (10, 0)]:
    cA_v = cA_tot.subs({Ns: s_, nD: d_})
    cT_v = cT_tot.subs({Ns: s_, nD: d_})
    fr = (-(cT_v - cA_v) / cA_v) if cA_v != 0 else 'n/a (c_A = 0)'
    print(f' ({s_:2d},{d_})     {str(cA_v):6s} {str(cT_v):6s} {str(cT_v-cA_v):6s} {fr}')
# Newton-constant form of the gap: 1/G = c Lambda^2 / (2 pi)
L = sp.Symbol('Lambda', positive=True)
gap = sp.simplify((cA_tot - cT_tot) * L ** 2 / (2 * sp.pi))
print('\n1/G_A - 1/G_T =', gap, ' ; at n_D = 0:', sp.simplify(gap.subs(nD, 0)), '(manuscript 2 Lambda_v^2/pi)')
assert sp.simplify(gap.subs(nD, 0) - 2 * L ** 2 / sp.pi) == 0
# negative control: a wrong curvature coupling of X (r = -2 instead of -4) misses the recorded c_T
dens_bad = sp.expand(Ntot / 6 * rhoRg + kX * (-2 * R + 2 * V2))
print('CONTROL r=-2 presentation gives coefficient of R', sp.simplify(dens_bad.coeff(R)), '!= c_T:',
      sp.simplify(dens_bad.coeff(R) - cT_ms) != 0)
print('ALL ASSERTIONS PASSED')
