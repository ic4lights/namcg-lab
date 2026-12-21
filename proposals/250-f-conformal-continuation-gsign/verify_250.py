r"""
Item 250 - Lorentzian continuation of the induced curvature term and the
sign of G_eff in the item-249 conformal-sector class.

Run:  python -I verify_250.py     (from this folder; requires sympy)

What is verified (the reasoning is in proposal-r1.md; this script is a CHECK,
not a proof):

  (A) Euclidean baseline (re-run of the item-249 chain this package inherits):
      for g = Omega^2 delta in d=4,  R = -6 Lap(Omega)/Omega^3;
      sqrt(g) R = -6 Omega Lap(Omega) = 6 (dOmega)^2 - 3 Lap(Omega^2);
      int sqrt(g) R = (6/v^2) int (dsigma)^2 up to a pure divergence.
  (E) Curvature-convention anchor: unit 2-sphere R = +2 (R>0 on spheres,
      ch17 L231-232).  The Ricci routine below is the one from verify_249.py,
      which the item-249 gatekeeper re-derived independently (review-r2.md
      "Checks performed").
  (L) Lorentzian identities, signature (-,+,+,+), g = Omega^2 eta_L,
      eta_L = diag(-1,1,1,1), Box_L = -dt^2 + grad^2:
        R_L = -6 Box_L Omega / Omega^3;
        sqrt|g_L| = Omega^4;   sqrt|g_L| R_L = -6 Omega Box_L Omega
                              = 6 (d_L Omega)^2 - 3 Box_L(Omega^2);
        de Sitter in conformal coordinates: Omega = -1/(H t) gives R = +12 H^2.
  (K) Term-by-term Wick continuation from the defining correspondence
      exp(i S_L) = exp(-S_E), i.e. S_L|_cont = i S_E, with the substitution
      rules t = -i tau, dt = -i dtau, d/dt -> i d/dtau, d^4x -> -i d^4x_E:
        - the microscopic kinetic term -N (d sigma)^2_L (Lemma lem:msigma,
          established, ch17 L173-174) continues to +i N int (d sigma)^2_E
          = i S_E,k with no free sign (this FIXES the correspondence);
        - the curvature term then forces C_R^L = -C_R^E for the coefficient
          of int sqrt{|g|} R;
        - one global rule handles both terms simultaneously (no per-term
          sign freedom).
  (S) Sign chain in the class: the Euclidean induced coefficient of the
      preceding paragraph (appH L5497-5511) is C_R^E = -N0 LUV^2/(192 pi^2);
      the Lorentzian matching C_R^L = 1/(16 pi G_eff) (eq:W-EH, ch08 L210-213)
      then gives
        G_eff = 12 pi/(N0 LUV^2),   G_eff > 0  <=>  N0 > 0,
      and Z_ind = -3/(4 pi G_eff v^2) = -N0 LUV^2/(16 pi^2 v^2) < 0 in BOTH
      signatures (the conformal-factor verdict is signature-independent),
      with the full Z = 2N + Z_ind of eq:Z-sigma (ch17 L245-253) unchanged.

Positive controls (each wrong variant MUST be detected; see CTRL lines):
  A1-ctrl   wrong Omega power (Om^2 instead of Om^3);
  E2-ctrl   wrong 2D conformal formula coefficient;
  L1-ctrl   Euclidean Laplacian on the Lorentzian right-hand side;
  L1b-ctrl  wrong coefficient (-3 instead of -6);
  L5-ctrl   dropped total derivative (sqrt|g|R vs 6(d_L Omega)^2 alone);
  K1-ctrl   flipped correspondence exp(i S_L) = exp(+S_E) fails on the
            microscopic kinetic term (the rule is pinned, not chosen);
  K2-ctrl   the same flip on the curvature term gives C_R^L = +C_R^E
            (a different answer, so the derivation is not vacuous);
  S4-ctrl   N0 < 0 gives G_eff < 0 (the sign of G_eff follows N0; it is
            not automatic);
  S5-ctrl   the no-flip rule C_R^L = +C_R^E would give G_eff < 0 (the sign
            follows the correspondence rule).

Conventions: curvature as in item 249 (R>0 on spheres; unit 2-sphere R=+2,
re-checked in Part E below); signature (-,+,+,+); Omega = 1 + sigma/v
(eq:repairII-trace, ch17 L199-207); N0 = 32 (appH L5492-5495).
"""
import sympy as sp
import sys

RESULTS = []
CONTROLS = []


def check(name, cond):
    RESULTS.append((name, bool(cond)))
    print('  [CHECK] %-64s %s' % (name, 'PASS' if cond else 'FAIL'))
    sys.stdout.flush()
    return bool(cond)


def control(name, fired):
    """A control must FIRE (i.e. the wrong variant must be detected)."""
    CONTROLS.append((name, bool(fired)))
    print('  [CTRL ] %-64s %s' % (name, 'FIRED' if fired else 'NOT-FIRED'))
    sys.stdout.flush()


def make_ricci(X):
    """ricci_scalar(g): scalar curvature of the all-lower metric g (Matrix).
    Routine copied from proposals/249-b-weyl-rescaling/verify_249.py
    (gatekeeper-verified in item 249 review-r2); signature-independent."""
    n = len(X)

    def ricci_scalar(g):
        ginv = g.inv()
        dg = [[[sp.diff(g[a, b], X[c]) for c in range(n)] for b in range(n)] for a in range(n)]
        Gam = [[[sp.Rational(0)] * n for _ in range(n)] for _ in range(n)]
        for a in range(n):
            for b in range(n):
                for c in range(n):
                    s = sp.Rational(0)
                    for d in range(n):
                        s += ginv[a, d] * (dg[d][c][b] + dg[d][b][c] - dg[b][c][d])
                    Gam[a][b][c] = s / 2
        R = sp.Rational(0)
        for sig in range(n):
            for nu in range(n):
                t = sp.Rational(0)
                for l in range(n):
                    t += sp.diff(Gam[l][nu][sig], X[l]) - sp.diff(Gam[l][l][sig], X[nu])
                for l in range(n):
                    for r in range(n):
                        t += Gam[l][l][r] * Gam[r][nu][sig] - Gam[l][nu][r] * Gam[r][l][sig]
                R += ginv[sig, nu] * t
        return sp.cancel(R)
    return ricci_scalar


# ============================================================================
# Part A: Euclidean baseline (item-249 chain, re-run)
# ============================================================================
print('=== Part A: Euclidean baseline  g = Omega^2 delta,  R = -6 Lap(Omega)/Omega^3 ===')
x1, x2, x3, x4 = sp.symbols('x1 x2 x3 x4', real=True)
X4 = [x1, x2, x3, x4]
ric4 = make_ricci(X4)
v = sp.symbols('v', positive=True)
a, b = sp.symbols('a b', real=True)
sigma_sym = a * x1**2 + b * x1 * x2
Om_sym = 1 + sigma_sym / v
g_sym = sp.diag(Om_sym**2, Om_sym**2, Om_sym**2, Om_sym**2)
R_sym = ric4(g_sym)
lap4 = lambda f: sum(sp.diff(f, xi, 2) for xi in X4)
grad2_4 = lambda f: sum(sp.diff(f, xi)**2 for xi in X4)
resA = sp.cancel(R_sym - (-6 * lap4(Om_sym) / Om_sym**3))
check('A1 symbolic sigma=a x1^2+b x1x2: R == -6 Lap Om/Om^3', resA == 0)
resAbad = sp.cancel(R_sym - (-6 * lap4(Om_sym) / Om_sym**2))
control('A1-ctrl wrong Omega power (Om^2) detected', resAbad != 0)

print('=== Part B: Euclidean density/integral identities ===')
sqrtg_sym = Om_sym**4                      # det(Omega^2 delta) = Omega^8 in 4D
lhsB = sp.cancel(sqrtg_sym * R_sym)
midB = sp.cancel(-6 * Om_sym * lap4(Om_sym))
rhsB = sp.cancel(6 * grad2_4(Om_sym) - 3 * lap4(Om_sym**2))
check('B1 sqrt(g) R == -6 Omega Lap Om', sp.cancel(lhsB - midB) == 0)
check('B2 -6 Omega Lap Om == 6(dOm)^2 - 3 Lap(Om^2)', sp.cancel(midB - rhsB) == 0)
dOm_C = [sp.diff(Om_sym, xi) for xi in X4]
dsig_C = [sp.diff(sigma_sym, xi) for xi in X4]
lhsC = sp.cancel(6 * sum(d**2 for d in dOm_C))
rhsC = sp.cancel(6 * (1 / v**2) * sum(d**2 for d in dsig_C))
check('B3 6(dOmega)^2 == (6/v^2)(dsigma)^2 (integral identity, up to div)',
      sp.cancel(lhsC - rhsC) == 0)

print('=== Part E: curvature-convention anchor (unit 2-sphere R = +2) ===')
y1, y2 = sp.symbols('y1 y2', real=True)
Y = [y1, y2]
ric2 = make_ricci(Y)
r2 = y1**2 + y2**2
Om2 = 2 / (1 + r2)
g2 = sp.diag(Om2**2, Om2**2)
R2 = ric2(g2)
check('E1 unit 2-sphere: R == +2 (R>0 on spheres convention)', sp.cancel(R2 - 2) == 0)
lap2 = lambda f: sum(sp.diff(f, xi, 2) for xi in Y)
grad2_2 = lambda f: sum(sp.diff(f, xi)**2 for xi in Y)
rhsE2 = -2 * lap2(Om2) / Om2**3 + 2 * grad2_2(Om2) / Om2**4
check('E2 2-sphere matches the 2D conformal formula', sp.cancel(R2 - rhsE2) == 0)
ctrlE2 = sp.cancel(R2 - (-2 * lap2(Om2) / Om2**3 + 3 * grad2_2(Om2) / Om2**4))
control('E2-ctrl wrong 2D formula coefficient detected', ctrlE2 != 0)

# ============================================================================
# Part L: Lorentzian identities, signature (-,+,+,+)
# ============================================================================
print('=== Part L: Lorentzian  g = Omega^2 eta_L,  R_L = -6 Box_L Omega/Omega^3 ===')
t, x, y, z = sp.symbols('t x y z', real=True)
XL = [t, x, y, z]
ric4L = make_ricci(XL)
boxL = lambda f: -sp.diff(f, t, 2) + sp.diff(f, x, 2) + sp.diff(f, y, 2) + sp.diff(f, z, 2)
gradL2 = lambda f: -sp.diff(f, t)**2 + sp.diff(f, x)**2 + sp.diff(f, y)**2 + sp.diff(f, z)**2

sigma_L = a * t**2 + b * t * x               # time-dependent generic sigma
Om_L = 1 + sigma_L / v
gL = sp.diag(-Om_L**2, Om_L**2, Om_L**2, Om_L**2)
RL = ric4L(gL)
resL = sp.cancel(RL - (-6 * boxL(Om_L) / Om_L**3))
check('L1 symbolic sigma=a t^2+b t x: R_L == -6 Box_L Om/Om^3', resL == 0)
resLbad = sp.cancel(RL - (-6 * lap4(Om_L) / Om_L**3))
control('L1-ctrl Euclidean Laplacian on the RHS detected', resLbad != 0)
resLbad2 = sp.cancel(RL - (-3 * boxL(Om_L) / Om_L**3))
control('L1b-ctrl wrong coefficient (-3) detected', resLbad2 != 0)

v_c = sp.Rational(3, 2)
H = sp.symbols('H', positive=True)
L_cases = [
    (-1 / (H * t), 'L2a de Sitter conformal Om=-1/(H t)', 12 * H**2),
    (1 + (t**2 - x**2 - y**2 - z**2) / v_c, 'L2b sigma=t^2-x^2-y^2-z^2', None),
    (1 + (t * x * y * z) / v_c, 'L2c sigma=t x y z', None),
    (1 + x**3 / v_c, 'L2d sigma=x^3 (t-independent)', None),
]
all_ok = True
for Om, label, direct in L_cases:
    g = sp.diag(-Om**2, Om**2, Om**2, Om**2)
    R = ric4L(g)
    ok_id = sp.cancel(R - (-6 * boxL(Om) / Om**3)) == 0
    ok_dir = True
    if direct is not None:
        ok_dir = sp.cancel(R - direct) == 0
    ok = ok_id and ok_dir
    all_ok = all_ok and ok
    extra = '' if direct is None else '  and R == %s' % direct
    print('        %-44s identity: %s%s: %s' % (label, ok_id, extra, ok))
check('L2 concrete Lorentzian set: identity (and de Sitter R=12H^2) hold', all_ok)

detL = sp.simplify(gL.det())
check('L3 det(Om^2 eta_L) == -Om^8, so sqrt|g_L| == Omega^4 (Omega>0)',
      sp.cancel(detL + Om_L**8) == 0)
densL = sp.cancel(Om_L**4 * RL - (-6 * Om_L * boxL(Om_L)))
check('L4 sqrt|g_L| R_L == -6 Omega Box_L Omega', densL == 0)
divL = sp.cancel(-6 * Om_L * boxL(Om_L) - 6 * gradL2(Om_L))
check('L5 -6 Om Box_L Om == 6(d_L Om)^2 - 3 Box_L(Om^2) (total derivative)',
      sp.cancel(divL + 3 * boxL(Om_L**2)) == 0)
ctrlL4 = sp.cancel(-6 * Om_L * boxL(Om_L) - 6 * gradL2(Om_L))
control('L5-ctrl dropped total derivative detected', ctrlL4 != 0)

# ============================================================================
# Part K: term-by-term Wick continuation, e^{i S_L} = e^{-S_E}
# ============================================================================
print('=== Part K: continuation  S_L|_cont = i S_E  (substitutions t=-i tau, d/dt->i d/dtau, d^4x->-i d^4x_E) ===')
N = sp.symbols('N', positive=True)
CR_L, CR_E = sp.symbols('C_R^L C_R^E')
c6v2 = 6 / v**2
at, ax, ay, az = sp.symbols('a_t a_x a_y a_z')      # d sigma components (Lorentzian side)
atE = sp.symbols('a_tE')                             # d_tau sigma (continued)
EL = -at**2 + ax**2 + ay**2 + az**2                  # (d_L sigma)^2
dE2 = atE**2 + ax**2 + ay**2 + az**2                 # (d_E sigma)^2 after continuation
EL_cont = EL.subs(at, sp.I * atE)
check('K0 substitution (d_L sigma)^2 -> (d_E sigma)^2 under d/dt -> i d/dtau',
      sp.cancel(EL_cont - dE2) == 0)

# K1: microscopic kinetic term, Lemma lem:msigma: S_L,k = -N int (d_L sigma)^2.
# Continued: measure d^4x -> -i d^4x_E, so density = -N * (d_E sigma)^2 * (-i).
slk_cont = -N * EL_cont * (-sp.I)
sek = N * dE2                                       # S_E,k = +N int (d_E sigma)^2 (healthy, positive-definite)
check('K1 kinetic term: -N(d_L sigma)^2 continues to +i N int (d_E sigma)^2 = i S_E,k',
      sp.cancel(slk_cont - sp.I * sek) == 0)
check('K1b Z_E of the continued microscopic kinetic term == 2N (eq:Z-sigma convention)',
      sp.cancel(slk_cont / sp.I / (dE2 / 2) - 2 * N) == 0)
ctrlK1 = sp.cancel(slk_cont - (-sp.I) * sek)
control('K1-ctrl flipped correspondence e^{iS_L}=e^{+S_E} fails on kinetic term', ctrlK1 != 0)

# K2: curvature term.  S_L,R = C_R^L int sqrt|g_L| R_L = C_R^L (6/v^2) int (d_L sigma)^2
# (total derivative dropped, compact support).  Continued density: C_R^L (6/v^2)(d_E sigma)^2 (-i).
slr_cont = CR_L * c6v2 * EL_cont * (-sp.I)
ser_cont = sp.I * CR_E * c6v2 * dE2                 # i * S_E,R density, S_E,R = C_R^E (6/v^2) int (d_E sigma)^2
sol = sp.solve(sp.Eq(slr_cont, ser_cont), CR_L)
print('        K2 solved: C_R^L =', sol)
check('K2 curvature term forces C_R^L == -C_R^E', sol == [-CR_E])
# The flipped RULE (exp(i S_L) = exp(+S_E), i.e. S_L|_cont = -i S_E) with the
# SAME substitution rules forces the opposite relation; K1-ctrl shows that the
# same flip is inconsistent with the microscopic kinetic term, so the rule is
# pinned, not chosen.  The control must return the DIFFERENT solution.
sol2 = sp.solve(sp.Eq(slr_cont, -sp.I * CR_E * c6v2 * dE2), CR_L)
print('        K2-ctrl solved (flipped rule): C_R^L =', sol2)
control('K2-ctrl flipped rule gives C_R^L=+C_R^E (different answer)', sol2 == [CR_E])

# K3: one global rule for the full action (kinetic + curvature), no per-term freedom.
sl_tot = slk_cont + slr_cont.subs(CR_L, -CR_E)
se_tot = sp.I * (sek + CR_E * c6v2 * dE2)
check('K3 single rule S_L|_cont = i S_E holds for kinetic+curvature jointly',
      sp.cancel(sl_tot - se_tot) == 0)

# K4: operator continuation Box_L -> Delta_E.
att, axx, ayy, azz = sp.symbols('a_tt a_xx a_yy a_zz')   # second derivatives of sigma
attE = sp.symbols('a_tEe')
boxL_op = -att + axx + ayy + azz
deltaE_op = attE + axx + ayy + azz
boxL_cont = boxL_op.subs(att, -(attE))   # d_t^2 sigma -> (i)^2 d_tau^2 sigma = -d_tau^2 sigma
check('K4 Box_L -> Delta_E under the continuation', sp.cancel(boxL_cont - deltaE_op) == 0)

# ============================================================================
# Part S: sign chain in the class
# ============================================================================
print('=== Part S: G_eff = 12 pi/(N0 LUV^2),  G_eff > 0 <=> N0 > 0,  Z_ind < 0 in both signatures ===')
N0 = sp.symbols('N0', positive=True)
LUV = sp.symbols('LUV', positive=True)
CRE = -N0 * LUV**2 / (192 * sp.pi**2)
CRL = -CRE
check('S1 Euclidean induced coefficient C_R^E == -N0 LUV^2/(192 pi^2) '
      'matches appH L5507 (6/v^2)*C_R^E == -N0 LUV^2/(32 pi^2 v^2)',
      sp.cancel(CRE * c6v2 - (-N0 * LUV**2 / (32 * sp.pi**2 * v**2))) == 0)
check('S2 C_R^L == -C_R^E == +N0 LUV^2/(192 pi^2)',
      sp.cancel(CRL - N0 * LUV**2 / (192 * sp.pi**2)) == 0)
Geff = 1 / (16 * sp.pi * CRL)
check('S3 Lorentzian matching C_R^L == 1/(16 pi G_eff) gives G_eff == 12 pi/(N0 LUV^2)',
      sp.cancel(Geff - 12 * sp.pi / (N0 * LUV**2)) == 0)
check('S4a N0 > 0, LUV^2 > 0  =>  G_eff > 0', Geff.is_positive is True)
N0n = sp.symbols('N0n', negative=True)
Geffn = Geff.subs(N0, N0n)
check('S4b N0 < 0  =>  G_eff < 0 (sign follows the weighted sector trace)',
      Geffn.is_negative is True)
Geff32 = Geff.subs(N0, 32)
check('S4c N0 = 32 (appH L5492-5495): G_eff == 3 pi/(8 LUV^2) > 0',
      sp.cancel(Geff32 - 3 * sp.pi / (8 * LUV**2)) == 0 and Geff32.is_positive is True)
# thm:Geff (ch08 L192-202) keeps the IR scale: the universal a_1 piece carries
# (LUV^2 - mu^2).  Write LUV^2 = mu^2 + delta with delta > 0 (the proper-time
# window s in [LUV^-2, mu^-2], eq:s-limits) so the sign is decidable by sympy.
mu = sp.symbols('mu', positive=True)
delta = sp.symbols('delta', positive=True)
CRE_full = -N0 * (mu**2 + delta - mu**2) / (192 * sp.pi**2)
Geff_full = 1 / (16 * sp.pi * (-CRE_full))
check('S3b thm:Geff with mu retained (LUV^2 = mu^2 + delta, delta > 0): '
      'C_R^E == -N0 delta/(192 pi^2) and G_eff == 12 pi/(N0 delta) > 0',
      sp.cancel(CRE_full + N0 * delta / (192 * sp.pi**2)) == 0
      and sp.cancel(Geff_full - 12 * sp.pi / (N0 * delta)) == 0
      and Geff_full.is_positive is True)

Gnoflip = 1 / (16 * sp.pi * CRE)
check('S5a the no-flip rule C_R^L = +C_R^E gives G_eff == -12 pi/(N0 LUV^2)',
      sp.cancel(Gnoflip + 12 * sp.pi / (N0 * LUV**2)) == 0)
control('S4-ctrl "G_eff > 0 independent of the sign of N0" falsified: '
        'N0 < 0 gives G_eff < 0',
        Geffn.is_negative is True and Geffn.is_positive is not True)
control('S5-ctrl no-flip rule C_R^L=+C_R^E gives G_eff < 0 (the sign follows '
        'the correspondence rule)', Gnoflip.is_negative is True)
check('S5b reproduces the integrated identification appH L5509: '
      '1/(16 pi G_eff) == N0 LUV^2/(192 pi^2)',
      sp.cancel(1 / (16 * sp.pi * Geff) - N0 * LUV**2 / (192 * sp.pi**2)) == 0)
# The two conventions the manuscript DISPLAYS are the pair the rule forces:
# Euclidean  W_E supset -1/(16 pi G_eff) int sqrt(g) R_E   (appH L5295)
# Lorentzian W_L supset +1/(16 pi G_eff) int sqrt(-g) R_L  (eq:W-EH, ch08 L210)
check('S9 the two displayed conventions are the forced pair: C_R^E == '
      '-1/(16 pi G_eff) (appH L5295) and C_R^L == +1/(16 pi G_eff) (eq:W-EH)',
      sp.cancel(CRE + 1 / (16 * sp.pi * Geff)) == 0
      and sp.cancel(CRL - 1 / (16 * sp.pi * Geff)) == 0)

ZL = -12 * CRL / v**2                              # Lorentzian: term = -(1/2) Z_L (d_L sigma)^2
ZE = 12 * CRE / v**2                               # Euclidean: term = +(1/2) Z_E (d_E sigma)^2
check('S6a Z_ind is the same in both signatures: Z_L == Z_E', sp.cancel(ZL - ZE) == 0)
check('S6b Z_ind == -3/(4 pi G_eff v^2) (eq:Z-sigma)',
      sp.cancel(ZL - (-3 / (4 * sp.pi * Geff * v**2))) == 0)
check('S6c Z_ind == -N0 LUV^2/(16 pi^2 v^2) < 0 (conformal-factor sign)',
      sp.cancel(ZL - (-N0 * LUV**2 / (16 * sp.pi**2 * v**2))) == 0 and ZL.is_negative is True)
Ns = sp.symbols('N', positive=True)
MP2 = 1 / (8 * sp.pi * Geff)
check('S7 full Z of eq:Z-sigma: 2N - 3/(4 pi G_eff v^2) == 2N(1 - 3 M_P^2/(N v^2))',
      sp.cancel((2 * Ns + ZL) - 2 * Ns * (1 - 3 * MP2 / (Ns * v**2))) == 0)
check('S8 ch17 L233 cross-check: (1/(16 pi G_eff)) (6/v^2) == 3/(8 pi G_eff v^2)',
      sp.cancel(c6v2 / (16 * sp.pi * Geff) - 3 / (8 * sp.pi * Geff * v**2)) == 0)

# ----------------------------------------------------------------------------
# summary
# ----------------------------------------------------------------------------
print('')
print('Derived results printed for the record:')
print('  C_R^L = %s   (forced by S_L|_cont = i S_E)' % sol)
print('  G_eff = %s' % sp.simplify(Geff))
print('  Z_ind = %s' % sp.simplify(ZL))
n_pass = sum(1 for _, ok in RESULTS if ok)
n_fail = sum(1 for _, ok in RESULTS if not ok)
n_ctrl = sum(1 for _, fired in CONTROLS if fired)
n_ctrl_bad = sum(1 for _, fired in CONTROLS if not fired)
print('')
print('SUMMARY: %d checks, %d PASS, %d FAIL' % (len(RESULTS), n_pass, n_fail))
print('CONTROLS: %d fired, %d NOT-FIRED' % (n_ctrl, n_ctrl_bad))
if n_fail or n_ctrl_bad:
    print('VERIFICATION FAILED')
    for nm, ok in RESULTS:
        if not ok:
            print('  FAILED CHECK:', nm)
    for nm, fired in CONTROLS:
        if not fired:
            print('  NOT-FIRED CONTROL:', nm)
    sys.exit(1)
print('ALL CHECKS PASS; ALL CONTROLS FIRE')
sys.exit(0)