# verify_332_r1.py
# Item 332 -- the reading question: which ambient density does the
# graph-restriction pairing consume?
#
# This pack supports the derivation of reading (S) from the matrix theory:
# the matrix theory fixes the ambient pairing on label space to be the flat
# Lebesgue pairing up to the trace constant, so the density induced on the
# dressed slice is the flat-measure-induced metric density (D-1), not the
# relabelling-Jacobian density (D-2).
#
# Corpus anchors (appH-microscopic-proofs.tex, LF line numbers, live at BASE
# 2de51a3; re-verified against current bytes before submission):
#   Weyl pairing / trace density   : L130-131  (Tr W(f)W(g) = (2pi)^-2|Pf Th|^-1 int fg)
#   Weyl isometry (momenta)        : L3589-3591 (isometry up to (2pi)^-2|Pf theta0|^-1;
#                                                constant-block symplectic form transports)
#   graph height / slice           : L3568-3571 (height -eps (theta0 b)_2 over Pi={y2=0})
#   induced density -> graph restriction : L3596-3597, L3664 (one-particle space)
#   relabelling Jacobian -> cut transport : L3586, L3653-3658 (div(theta0 b) = (1/2) theta0 F)
#   flat-density integration by parts   : L3671 ("against the flat density")
#   sigma preserved by orthogonal O_eps  : L2905
#   symmetric map changes sigma at 1st order : L2908
#
# Checks V1..V6 are the mathematical content. PC1..PC4 are injected-error
# positive controls that must FIRE (each is written so a vacuous detector
# would wrongly report agreement; expected=False, so a working detector
# matches). Exit code 0 iff every check matches its expected outcome.
import sympy as sp
import sys

# ---------------- setup ----------------
y1, y2, y3, y4 = sp.symbols('y1 y2 y3 y4')
coords = [y1, y2, y3, y4]
theta0 = sp.zeros(4, 4)          # constant Darboux bivector, (1,2),(3,4) pairing
theta0[0, 1] = 1; theta0[1, 0] = -1
theta0[2, 3] = 1; theta0[3, 2] = -1
A = [sp.Function('A%d' % i)(*coords) for i in range(4)]
G = sp.Function('G')(*coords)
dG = sp.Matrix([G.diff(c) for c in coords])
b = sp.Matrix(A) - dG            # first-order profile b = A - dG
eps = sp.symbols('eps', positive=True)

# curvature F_ab = d_a A_b - d_b A_a ;  theta0 F = theta0^{ab} F_{ab}
Fab = sp.zeros(4, 4)
for a in range(4):
    for c in range(4):
        Fab[a, c] = A[c].diff(coords[a]) - A[a].diff(coords[c])
theta0F = sp.simplify(sum(theta0[a, c] * Fab[a, c] for a in range(4) for c in range(4)))

results = []
def check(name, cond, expected=True, detail=""):
    got = bool(cond)
    results.append((name, got, expected))
    tag = 'OK' if got == expected else 'MISMATCH'
    print('[%s] %-64s got=%-5s expected=%-5s%s' % (
        tag, name, got, expected, ('  | ' + detail) if detail else ''))

# ============================================================
# V1. Induced metric density of the graph (matrix determinant lemma).
# The dressed slice is a graph over Pi={y2=0} of height eta; the flat ambient
# measure induces on the graph the metric density w = sqrt(det(I + grad eta grad eta^T))
# = sqrt(1 + |grad eta|^2). Verify det(I_n + v v^T) = 1 + |v|^2 for a general
# symbolic v in R^3 (the slice is 3-dimensional).
# ============================================================
g1, g2, g3 = sp.symbols('g1 g2 g3')
gv = sp.Matrix([g1, g2, g3])
I3 = sp.eye(3)
induced = sp.simplify((I3 + gv * gv.T).det() - (1 + gv.dot(gv)))
check('V1  det(I_3 + grad eta grad eta^T) - (1 + |grad eta|^2) = 0  (induced metric density)',
      induced == 0, detail='det(I+vv^T)=1+v.v => w=sqrt(1+|grad eta|^2)')

# ============================================================
# V2. First-order expansion of the (D-1) graph-restriction density.
# eta = -eps (theta0 b)_2 is exactly linear in eps, so w^2 = 1 + eps^2 |grad (theta0 b)_2|^2
# is even in eps; every odd-order coefficient vanishes. First-order coeff of w is 0.
# ============================================================
zeta = sp.Matrix([sum(theta0[a, c] * b[c] for c in range(4)) for a in range(4)])
eta = -eps * zeta[1]                          # graph height = -eps (theta0 b)_2
grad_eta = sp.Matrix([eta.diff(y1), eta.diff(y3), eta.diff(y4)])   # gradient over Pi
w2 = sp.expand(1 + grad_eta.dot(grad_eta))
check('V2a coeff of eps^1 in w^2 = 1+|grad eta|^2 is 0',
      sp.simplify(w2.coeff(eps, 1)) == 0, detail='w^2=%s' % sp.simplify(w2))
s = sp.symbols('s', positive=True)            # s stands for |grad (theta0 b)_2|^2
w_model = sp.sqrt(1 + s * eps**2)
check('V2b d/deps sqrt(1+s eps^2)|_0 = 0  (w first-order coeff 0 => W_{D-1}=0)',
      sp.simplify(sp.diff(w_model, eps).subs(eps, 0)) == 0)
check('V2c d2/deps2 sqrt(1+s eps^2)|_0 = s  (w second-order coeff s/2)',
      sp.simplify(sp.diff(w_model, eps, 2).subs(eps, 0)) == s)

# ============================================================
# V3. The (D-2) relabelling-Jacobian density and the corpus divergence identity.
# det(DT_eps) = 1 + eps div(theta0 b) + O(eps^2); div(theta0 b) = (1/2) theta0 F.
# This is the density attached to the CUT TRANSPORT, a distinct record from the
# one-particle-space induced density.
# ============================================================
DT = sp.eye(4) + eps * sp.Matrix([[zeta[i].diff(coords[j]) for j in range(4)]
                                  for i in range(4)])
detDT = sp.simplify(DT.det())
div_zeta = sp.simplify(sum(zeta[a].diff(coords[a]) for a in range(4)))
check('V3a div(theta0 b) - (1/2) theta0 F = 0  (corpus identity, appH L3657)',
      sp.simplify(div_zeta - sp.Rational(1, 2) * theta0F) == 0)
detDT_lin = sp.expand(sp.series(detDT, eps, 0, 2).removeO())
c_D2 = sp.simplify(sp.diff(detDT_lin, eps).subs(eps, 0))
check('V3b first-order coeff of det(DT_eps) = (1/2) theta0 F  (forward)',
      sp.simplify(c_D2 - sp.Rational(1, 2) * theta0F) == 0, detail='coeff=%s' % c_D2)

# ============================================================
# V4. Symplectic-form consistency (appH L2905, L2908).
# On the one-particle phase space with sigma((f1,g1),(f2,g2)) = <f1,g2> - <g1,f2>,
# a symmetric multiplication map S = 1 + eps W changes sigma at first order,
# while the identity (W=0) and real orthogonal maps preserve it. The (D-1)
# density factor is the identity at first order; the (D-2) factor is a symmetric
# multiplication map with W != 0, hence changes sigma at first order.
# Finite-dimensional model: test functions sampled at n points, W diagonal.
# ============================================================
n = 3
W = sp.diag(*sp.symbols('w1 w2 w3'))          # symmetric multiplication operator
S = sp.eye(n) + eps * W
f1 = sp.Matrix(sp.symbols('f11 f12 f13'))
g1 = sp.Matrix(sp.symbols('g11 g12 g13'))
f2 = sp.Matrix(sp.symbols('f21 f22 f23'))
g2 = sp.Matrix(sp.symbols('g21 g22 g23'))
def sigma(X1, Y1, X2, Y2):
    return X1.dot(Y2) - Y1.dot(X2)
sig0 = sigma(f1, g1, f2, g2)
sigS = sigma(S * f1, S * g1, S * f2, S * g2)
dsig = sp.expand(sp.series(sigS, eps, 0, 2).removeO()) - sig0
# first-order change predicted: 2 (f1.W.g2 - g1.W.f2)
pred = 2 * (f1.dot(W * g2) - g1.dot(W * f2))
check('V4a symmetric map 1+eps W changes sigma at 1st order by 2(<f1,W g2>-<g1,W f2>)',
      sp.simplify(dsig.coeff(eps, 1) - pred) == 0, detail='change=%s' % sp.simplify(dsig.coeff(eps, 1)))
check('V4b the first-order sigma change is nonzero for W != 0 (appH L2908)',
      sp.simplify(dsig.coeff(eps, 1)) != 0)
# W = 0 (identity) preserves sigma at first order
sig_id = sigma(f1, g1, f2, g2)                # S = I when W = 0
check('V4c identity density factor (W=0, the (D-1) branch at 1st order) preserves sigma',
      sp.simplify(sig_id - sig0) == 0)
# a real orthogonal map preserves sigma exactly: use a 2D rotation embedded in 3D
th = sp.symbols('th')
R = sp.eye(n)
R[0, 0] = sp.cos(th); R[0, 1] = sp.sin(th); R[1, 0] = -sp.sin(th); R[1, 1] = sp.cos(th)
check('V4d real orthogonal map preserves sigma exactly (appH L2905)',
      sp.simplify(sigma(R * f1, R * g1, R * f2, R * g2) - sig0) == 0)

# ============================================================
# V5. Square-root pairing convention M_e = sqrt(density) (330 proposal-r3 L431).
# (D-1): W = d/deps|_0 sqrt(w) = 0.  (D-2): forward W = (1/4) theta0 F,
# pullback W = -(1/4) theta0 F (sign a convention).
# ============================================================
W_D1 = sp.simplify(sp.diff(sp.sqrt(w_model), eps).subs(eps, 0))
check('V5a (D-1) W = d/deps|_0 sqrt(w) = 0', W_D1 == 0, detail='W=%s' % W_D1)
cD2 = sp.Rational(1, 2) * theta0F
W_D2_fwd = sp.simplify(sp.diff(sp.sqrt(1 + cD2 * eps), eps).subs(eps, 0))
W_D2_pb  = sp.simplify(sp.diff(sp.sqrt(1 - cD2 * eps), eps).subs(eps, 0))
check('V5b (D-2) forward W = (1/4) theta0 F',
      sp.simplify(W_D2_fwd - sp.Rational(1, 4) * theta0F) == 0, detail='W=%s' % W_D2_fwd)
check('V5c (D-2) pullback W = -(1/4) theta0 F (sign a convention)',
      sp.simplify(W_D2_pb + sp.Rational(1, 4) * theta0F) == 0, detail='W=%s' % W_D2_pb)
check('V5d branch separation is sign-independent: (D-1) W=0 != (D-2) W=+-1/4 theta0F',
      sp.simplify(W_D2_fwd) != 0 and sp.simplify(W_D2_pb) != 0)

# ============================================================
# Positive controls (must FIRE). Each injects a deliberate error. A vacuous
# detector (always-true) would report agreement and thus MISMATCH against
# expected=False; a working detector reports False and matches.
# ============================================================
check('PC1 perturbed induced density (det(I+vv^T) set to 1+2 v.v) is detected',
      sp.simplify((I3 + gv * gv.T).det() - (1 + 2 * gv.dot(gv))) == 0, expected=False)
check('PC2 perturbed (D-2) coeff (+1) is detected',
      sp.simplify((c_D2 + 1) - sp.Rational(1, 2) * theta0F) == 0, expected=False)
check('PC3 wrong square-root factor (1/2 instead of 1/4) is detected',
      sp.simplify(W_D2_fwd - sp.Rational(1, 2) * theta0F) == 0, expected=False)
check('PC4 vacuous sigma-change claim (sigma unchanged under W != 0) is detected',
      sp.simplify(dsig.coeff(eps, 1)) == 0, expected=False)

# ---------------- summary ----------------
n_mm = sum(1 for _, g, e in results if g != e)
print('\nTOTAL: %d checks, %d mismatches vs expected' % (len(results), n_mm))
print('VERDICT:', 'ALL CHECKS MATCH EXPECTED' if n_mm == 0 else 'MISMATCH PRESENT')
sys.exit(0 if n_mm == 0 else 1)