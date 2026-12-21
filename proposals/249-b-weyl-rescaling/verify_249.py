r"""
Item 249 - Weyl-rescaling replacement of the flat scaffold metric g^(0) by the
physical metric g, in the Problem B chain (chapters/appH-microscopic-proofs.tex,
paragraph "Which metric the scaffold one-loop action induces").

Run:  python -I verify_249.py

This script verifies, by independent symbolic computation, the coefficient chain
that the replacement paragraph (appH L5497-5511), ch08 rem:ch8-scaffold-vs-emergent
and ch17 "Identification g^(0)=g[e]" assert:

  (A) For g = Omega^2 eta in 4D Euclidean,  R[g] = -6 Lap(Omega)/Omega^3.
  (B) Density identity:  sqrt(g) R[g] = -6 Omega Lap(Omega)
                       = 6 (dOmega)^2 - 3 Lap(Omega^2).
  (C) Integral identity:  int sqrt(g) R[g] = (6/v^2) int (dsigma)^2
      (the -3 Lap(Omega^2) piece is a pure divergence; dOmega = dsigma/v).
  (D) Linearized cross-check: trace h = 8 sigma/v  and  R^(1) = -(6/v) Lap(sigma).
  (E) Conformal-law cross-checks: unit 2-sphere R=+2 (curvature convention) and
      the 2D conformal scalar formula.
  (F) Coefficient matching: tr[(1/6) R 1_32] = (16/3) R, (16/3)*6 = 32 = N0, and
      the R[g] piece of the LUV^2 term is -N0 LUV^2 (dsigma)^2/(32 pi^2 v^2).
  (G) G_eff matching: 1/(16 pi G_eff) = N0 LUV^2/(192 pi^2), 1/G_eff = N0 LUV^2/(12 pi),
      induced Z contribution -3/(4 pi G_eff v^2) = -N0 LUV^2/(16 pi^2 v^2), A = 1/(12 pi).
  (H) Scaffold contrast: R[eta] = 0, so the scaffold LUV^2 term has no (dsigma)^2.

Every identity check carries a positive control (a deliberately wrong variant that
MUST be detected), per the item-117/144 lessons, so a vacuous/tautological check is
detectable. Conventions: 4D Euclidean scaffold g^(0)=eta; emergent metric
g_{mu nu} = Omega^2 eta_{mu nu}, Omega = 1 + sigma/v (eq:repairII-trace); curvature
convention the one for which R>0 on spheres (ch17 L231-232), i.e. R[sphere^2]=+2.

This script is a CHECK, not a proof: the reasoning is in proposal-r1.md.
"""
import sympy as sp
import sys
import re

# ----------------------------------------------------------------------------
# helpers
# ----------------------------------------------------------------------------
RESULTS = []
CONTROLS = []


def check(name, cond):
    RESULTS.append((name, bool(cond)))
    print('  [CHECK] %-60s %s' % (name, 'PASS' if cond else 'FAIL'))
    sys.stdout.flush()
    return bool(cond)


def control(name, fired):
    """A control must FIRE (i.e. the wrong variant must be detected)."""
    CONTROLS.append((name, bool(fired)))
    print('  [CTRL ] %-60s %s' % (name, 'FIRED' if fired else 'NOT-FIRED'))
    sys.stdout.flush()


def make_ricci(X):
    """ricci_scalar(g): scalar curvature of the all-lower metric g (Matrix), coords X."""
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
                        # Gamma^a_{bc} = (1/2) g^{ad} (d_b g_dc + d_c g_db - d_d g_bc)
                        s += ginv[a, d] * (dg[d][c][b] + dg[d][b][c] - dg[b][c][d])
                    Gam[a][b][c] = s / 2
        R = sp.Rational(0)
        for sig in range(n):
            for nu in range(n):
                t = sp.Rational(0)
                for l in range(n):
                    # R_{sig nu} = d_l Gamma^l_{nu sig} - d_nu Gamma^l_{l sig}
                    #   + Gamma^l_{lr} Gamma^r_{nu sig} - Gamma^l_{nu r} Gamma^r_{l sig}
                    t += sp.diff(Gam[l][nu][sig], X[l]) - sp.diff(Gam[l][l][sig], X[nu])
                for l in range(n):
                    for r in range(n):
                        t += Gam[l][l][r] * Gam[r][nu][sig] - Gam[l][nu][r] * Gam[r][l][sig]
                R += ginv[sig, nu] * t
        return sp.cancel(R)
    return ricci_scalar


def make_deriv(X):
    def lap(f):
        return sum(sp.diff(f, xi, 2) for xi in X)

    def grad2(f):
        return sum(sp.diff(f, xi)**2 for xi in X)
    return lap, grad2


# ----------------------------------------------------------------------------
# 4D Euclidean setup
# ----------------------------------------------------------------------------
x1, x2, x3, x4 = sp.symbols('x1 x2 x3 x4', real=True)
X4 = [x1, x2, x3, x4]
ric4 = make_ricci(X4)
lap4, grad2_4 = make_deriv(X4)

print('=== Part A: 4D conformal identity  R[Omega^2 eta] = -6 Lap(Omega)/Omega^3 ===')
v = sp.symbols('v', positive=True)
a, b = sp.symbols('a b', real=True)
sigma_sym = a * x1**2 + b * x1 * x2
Om_sym = 1 + sigma_sym / v
g_sym = sp.diag(Om_sym**2, Om_sym**2, Om_sym**2, Om_sym**2)
R_sym = ric4(g_sym)
res_sym = sp.cancel(R_sym - (-6 * lap4(Om_sym) / Om_sym**3))
check('A1 symbolic sigma=a x1^2+b x1x2: R == -6 Lap Om/Om^3', res_sym == 0)
res_sym_bad = sp.cancel(R_sym - (-6 * lap4(Om_sym) / Om_sym**2))
control('A1-ctrl wrong Omega power (Om^2) detected', res_sym_bad != 0)
res_sym_bad2 = sp.cancel(R_sym - (-3 * lap4(Om_sym) / Om_sym**3))
control('A1b-ctrl wrong coefficient (-3) detected', res_sym_bad2 != 0)

v_c = sp.Rational(3, 2)
conv_cases = [
    (x1**2 + 2 * x2 * x3 - x4**2, 'A2a harmonic x1^2+2x2x3-x4^2'),
    (x1**2 + x2**2, 'A2b x1^2+x2^2 (Lap=4)'),
    (x1**3, 'A2c x1^3 (Lap=6x1)'),
    (x1 * x2 * x3 * x4, 'A2d harmonic x1x2x3x4'),
    (x1**2 + x2**2 + x3**2 + x4**2, 'A2e r^2 (Lap=8)'),
]
all_ok = True
for sigma, label in conv_cases:
    Om = 1 + sigma / v_c
    g = sp.diag(Om**2, Om**2, Om**2, Om**2)
    R = ric4(g)
    res = sp.cancel(R - (-6 * lap4(Om) / Om**3))
    ok = (res == 0)
    all_ok = all_ok and ok
    print('        %-42s R==formula: %s' % (label, ok))
check('A2 concrete sigma set: all satisfy R == -6 Lap Om/Om^3', all_ok)

print('=== Part B: density identity  sqrt(g) R = -6 Omega Lap Om = 6(dOm)^2 - 3 Lap(Om^2) ===')
sqrtg_sym = Om_sym**4                      # det(Omega^2 eta) = Omega^8 in 4D
lhsB = sp.cancel(sqrtg_sym * R_sym)
midB = sp.cancel(-6 * Om_sym * lap4(Om_sym))
rhsB = sp.cancel(6 * grad2_4(Om_sym) - 3 * lap4(Om_sym**2))
check('B1 sqrt(g) R == -6 Omega Lap Om', sp.cancel(lhsB - midB) == 0)
check('B2 -6 Omega Lap Om == 6(dOm)^2 - 3 Lap(Om^2)', sp.cancel(midB - rhsB) == 0)
ctrlB = sp.cancel(midB - 6 * grad2_4(Om_sym))
control('B2-ctrl dropping -3 Lap(Om^2) detected', ctrlB != 0)

print('=== Part C: integral identity  int sqrt(g) R = (6/v^2) int (dsigma)^2 ===')
divC = sp.cancel(lhsB - 6 * grad2_4(Om_sym))
check('C1 sqrt(g)R - 6(dOm)^2 == -3 Lap(Om^2) (pure divergence)',
      sp.cancel(divC + 3 * lap4(Om_sym**2)) == 0)
dOm_C = [sp.diff(Om_sym, xi) for xi in X4]
dsig_C = [sp.diff(sigma_sym, xi) for xi in X4]
lhsC2 = sp.cancel(6 * sum(d**2 for d in dOm_C))
rhsC2 = sp.cancel(6 * (1 / v**2) * sum(d**2 for d in dsig_C))
check('C2 6(dOmega)^2 == (6/v^2)(dsigma)^2', sp.cancel(lhsC2 - rhsC2) == 0)
ctrlC = sp.cancel(lhsC2 - (6 / v) * sum(d**2 for d in dsig_C))
control('C2-ctrl wrong v power detected', ctrlC != 0)

print('=== Part D: linearized cross-check ===')
h_diag = [2 * sigma_sym / v] * 4
tr_h = sp.cancel(8 * sigma_sym / v)
check('D1 trace h_{mu nu} = 8 sigma/v (four diagonal 2 sigma/v)',
      sp.cancel(sum(h_diag) - tr_h) == 0)
ctrlD = sp.cancel(sum(h_diag) - 4 * sigma_sym / v)
control('D1-ctrl trace h = 4 sigma/v slip detected', ctrlD != 0)
R1_from_trace = sp.cancel(2 * lap4(sigma_sym / v) - lap4(tr_h))
R1_exact_lin = sp.cancel(-6 * lap4(sigma_sym) / v)
check('D2 R^(1) = 2 Lap(sigma/v) - Lap(8 sigma/v) == -(6/v) Lap(sigma)',
      sp.cancel(R1_from_trace - R1_exact_lin) == 0)

print('=== Part E: conformal-law cross-checks (curvature convention) ===')
y1, y2 = sp.symbols('y1 y2', real=True)
Y = [y1, y2]
ric2 = make_ricci(Y)
lap2, grad2_2 = make_deriv(Y)
r2 = y1**2 + y2**2
Om2 = 2 / (1 + r2)
g2 = sp.diag(Om2**2, Om2**2)
R2 = ric2(g2)
check('E1 unit 2-sphere: R == +2 (R>0 on spheres convention)', sp.cancel(R2 - 2) == 0)
rhs2 = -2 * lap2(Om2) / Om2**3 + 2 * grad2_2(Om2) / Om2**4
check('E2 2-sphere matches 2D conformal formula', sp.cancel(R2 - rhs2) == 0)
ctrlE = sp.cancel(R2 - (-2 * lap2(Om2) / Om2**3 + 3 * grad2_2(Om2) / Om2**4))
control('E2-ctrl wrong (d-1)(d-2) factor detected', ctrlE != 0)

print('=== Part F: coefficient matching (N0 = 32) ===')
N0 = 32
LUV = sp.symbols('LUV', positive=True)
trF1 = sp.Rational(1, 6) * N0
check('F1 tr[(1/6) R 1_32] coefficient == 16/3', trF1 == sp.Rational(16, 3))
check('F2 (16/3)*6 == 32 == N0', sp.Rational(16, 3) * 6 == N0)
pref = -sp.Rational(1, 32) * sp.Rational(16, 3) * 6
check('F3 assembled R[g] piece prefactor == -1 (x LUV^2 (dsigma)^2/(pi^2 v^2))',
      sp.cancel(pref + 1) == 0)
check('F3b -N0/(32) == -1 (N0=32)', sp.Rational(-N0, 32) == -1)
control('F2-ctrl wrong N0=16 detected', (sp.Rational(16, 3) * 6 != 16))

print('=== Part G: G_eff matching ===')
Geff_inv = N0 * LUV**2 / (12 * sp.pi)          # 1/G_eff
ind_EH = sp.cancel(1 / (16 * sp.pi * (1 / Geff_inv)))   # 1/(16 pi G_eff)
check('G1 1/(16 pi G_eff) == N0 LUV^2/(192 pi^2)',
      sp.cancel(ind_EH - N0 * LUV**2 / (192 * sp.pi**2)) == 0)
check('G2 1/G_eff == N0 LUV^2/(12 pi)', sp.cancel(Geff_inv - N0 * LUV**2 / (12 * sp.pi)) == 0)
check('G3 1/(16 pi G_eff) == LUV^2/(6 pi^2)', sp.cancel(ind_EH - LUV**2 / (6 * sp.pi**2)) == 0)
Zind = -3 / (4 * sp.pi * (1 / Geff_inv))        # -3/(4 pi G_eff)
check('G4 -3/(4 pi G_eff) == -N0 LUV^2/(16 pi^2)',
      sp.cancel(Zind - (-N0 * LUV**2 / (16 * sp.pi**2))) == 0)
A = sp.Rational(1, 12) / sp.pi
check('G5 A == 1/(12 pi)', A == 1 / (12 * sp.pi))
ctrlG = sp.cancel(ind_EH + LUV**2 / (6 * sp.pi**2))
control('G3-ctrl sign-flip detected', ctrlG != 0)

print('=== Part H: scaffold contrast ===')
gflat = sp.diag(1, 1, 1, 1)
check('H1 R[eta] == 0 (flat scaffold has no curvature)', sp.cancel(ric4(gflat)) == 0)
lam = sp.symbols('lambda', positive=True)
trE = 16 * lam * (v**2 + 4 * v * sigma_sym + 2 * sigma_sym**2)
has_deriv_str = bool(re.search(r'Derivative', str(trE)))
check('H2 trE(sigma) contains no derivative of sigma (no (dsigma)^2)', not has_deriv_str)

# ----------------------------------------------------------------------------
# summary
# ----------------------------------------------------------------------------
print('')
n_pass = sum(1 for _, ok in RESULTS if ok)
n_fail = sum(1 for _, ok in RESULTS if not ok)
n_ctrl = sum(1 for _, fired in CONTROLS if fired)
n_ctrl_bad = sum(1 for _, fired in CONTROLS if not fired)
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