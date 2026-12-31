# verify_331_r2_signorbit.py
# Item 331, round 2 -- supplementary checks for the two record-accuracy qualifiers
# applied in proposal-r2.md. NO NEW PHYSICS: every check below supports a qualifier
# that the 330 record already carries as a standing caveat.
#
#   M1 (sign convention). (D-2)'s first-order coefficient is +- (1/2) theta_0 F, the
#   sign being a convention: the forward map det(DT_eps) gives +, the pullback
#   det(DT_eps)^{-1} -- the convention the corpus cut transport realises (appH
#   L3582-3586, R_eps = {y : y + eps theta_0 b(y) in R}, boundary term carrying the
#   minus sign) -- gives -. After the square-root pairing M_e = sqrt(density) this is
#   W = +- (1/4) theta_0 F.
#
#   M2 ("generally" orbit-dependent). (D-1)'s O(eps^2) coefficient
#   (1/2)|grad (theta_0 b)_2|^2  is GENERALLY orbit-dependent -- a non-invariance
#   statement, not universal movement: the special shift lambda = y_2 leaves it fixed,
#   a generic shift moves it (330 record N1 corrected form).
#
# Notation is inherited from verify_331_r1.py: coordinates y1..y4 (index 0..3),
# "( _ )_2" is index 1, theta_0 carries the (0,1),(2,3) pairing, b = A - dG,
# Pi = {y2 = 0}, grad is over the base directions (y1, y3, y4).
#
# The orbit shift is G -> G + lambda, so b -> b - d lambda and the flow field is
# zeta' = theta_0 (b - d lambda) = zeta - theta_0 d lambda. (It is NOT
# theta_0 (A - d lambda): the gauge function G is kept under the shift.)
#
# Checks Q1..Q6 are the content. PC1..PC4 are injected-error positive controls that
# must FIRE: each is written so a vacuous always-true detector would wrongly report
# agreement, hence expected=False and a working detector matches.
# Exit code 0 iff every check matches its expected outcome.
# Run as:  python -I verify_331_r2_signorbit.py     (sympy; completes in seconds)
import sympy as sp
import sys

y1, y2, y3, y4 = sp.symbols('y1 y2 y3 y4')
coords = [y1, y2, y3, y4]
theta0 = sp.zeros(4, 4)          # constant Darboux bivector, (1,2),(3,4) pairing
theta0[0, 1] = 1; theta0[1, 0] = -1
theta0[2, 3] = 1; theta0[3, 2] = -1
eps = sp.symbols('eps', positive=True)

results = []
def check(name, cond, expected=True, detail=""):
    got = bool(cond)
    results.append((name, got, expected))
    tag = 'OK' if got == expected else 'MISMATCH'
    print('[%s] %-70s got=%-5s expected=%-5s%s' % (
        tag, name, got, expected, ('  | ' + detail) if detail else ''), flush=True)

# ---------------- setup: profile, flow field, curvature ----------------
A = [sp.Function('A%d' % i)(*coords) for i in range(4)]
G = sp.Function('G')(*coords)
dG = sp.Matrix([G.diff(c) for c in coords])
b = sp.Matrix(A) - dG                       # first-order profile b = A - dG
FAB = sp.zeros(4, 4)
for a in range(4):
    for c in range(4):
        FAB[a, c] = A[c].diff(coords[a]) - A[a].diff(coords[c])
theta0F = sp.expand(sum(theta0[a, c] * FAB[a, c]
                        for a in range(4) for c in range(4)))

zeta0 = sp.Matrix([sp.expand(sum(theta0[a, c] * b[c] for c in range(4)))
                   for a in range(4)])      # unshifted flow field theta_0 b

def shifted(dlam):
    """Flow field after the orbit shift G -> G + lambda: zeta - theta_0 d lambda."""
    t0dl = sp.Matrix([sp.expand(sum(theta0[a, c] * dlam[c] for c in range(4)))
                      for a in range(4)])
    return sp.Matrix([sp.expand(zeta0[a] - t0dl[a]) for a in range(4)])

# ---------------- Q1, Q2: forward and pullback Jacobian densities ----------------
# generic symbolic 4x4 M, so the lemma is checked independently of the profile
M = sp.Matrix(4, 4, lambda i, j: sp.Symbol('m%d%d' % (i, j)))
trM = sum(M[i, i] for i in range(4))
det_fwd = sp.expand((sp.eye(4) + eps * M).det())
c_fwd = sp.expand(det_fwd.coeff(eps, 1))
check('Q1  forward: d/deps det(I+eps M)|_0 = tr M  (generic 4x4)',
      sp.expand(c_fwd - trM) == 0, detail='coeff=%s' % c_fwd)

c_pull = sp.expand(sp.series(1 / det_fwd, eps, 0, 2).removeO().coeff(eps, 1))
check('Q2  pullback: d/deps det(I+eps M)^{-1}|_0 = -tr M  (generic 4x4)',
      sp.expand(c_pull + trM) == 0, detail='coeff=%s' % c_pull)

# ---------------- Q3: the corpus transport realises the pullback sign ----------------
# R_eps = T_eps^{-1}(R),  T_eps(y) = y + eps*zeta(y), so
#   int_{R_eps} u dy = int_R (u o T_eps^{-1})(x) det(DT_eps^{-1})(x) dx,
# and the pullback density is det(DT_eps)^{-1} = 1 - eps div(zeta) + O(eps^2).
# The pointwise eps-derivative of the transformed integrand at eps=0 must be
# -div(u * zeta), whose integral is the corpus boundary term
# -int_{dR} (zeta.n) u d sigma (appH L3585).
# zeta is the flow field of a concrete theta_0-profile (A = (y2*y3, y1, 0, y4^2),
# G = 0; on it div zeta = 1 - y3 = (1/2) theta_0 F), and u = U is a GENERIC test
# function, so the identity is checked for arbitrary u. The equality is closed by
# simplify: expand leaves the Derivative(U(...)) terms unflattened.
Ac = sp.Matrix([y2 * y3, y1, sp.Integer(0), y4**2])
zeta_c = sp.Matrix([sp.expand(sum(theta0[a, c] * Ac[c] for c in range(4)))
                    for a in range(4)])
div_c = sp.expand(sum(zeta_c[a].diff(coords[a]) for a in range(4)))
U = sp.Function('U')(*coords)
Tinv = [coords[i] - eps * zeta_c[i] for i in range(4)]
expr = U.subs({coords[0]: Tinv[0], coords[1]: Tinv[1],
               coords[2]: Tinv[2], coords[3]: Tinv[3]}) * (1 - eps * div_c)
c_transport = sp.diff(expr, eps).subs(eps, 0)
target = -sum((U * zeta_c[a]).diff(coords[a]) for a in range(4))
check('Q3  transport: d/deps|_0 [(u o T_eps^{-1}) det(DT_eps)^{-1}] = -div(u zeta)',
      sp.simplify(c_transport - target) == 0,
      detail='div zeta=%s; reproduces the corpus minus sign at appH L3585' % div_c)

# ---------------- Q4: the two square-root signs ----------------
cD2 = sp.Rational(1, 2) * theta0F
W_fwd = sp.expand(sp.diff(sp.sqrt(1 + cD2 * eps), eps).subs(eps, 0))
W_pull = sp.expand(sp.diff(sp.sqrt(1 - cD2 * eps), eps).subs(eps, 0))
check('Q4a forward square root: W = +(1/4) theta_0 F',
      sp.expand(W_fwd - sp.Rational(1, 4) * theta0F) == 0, detail='W=%s' % W_fwd)
check('Q4b pullback square root: W = -(1/4) theta_0 F',
      sp.expand(W_pull + sp.Rational(1, 4) * theta0F) == 0, detail='W=%s' % W_pull)

# ---------------- Q5, Q6: (D-1) orbit behaviour, N1 corrected form ----------------
def coeff2(z):
    """O(eps^2) coefficient (1/2)|grad (theta_0 .)_2|^2 restricted to Pi = {y2 = 0}."""
    g = sp.Matrix([z[1].diff(c) for c in (y1, y3, y4)])
    return sp.expand(sp.Rational(1, 2) * g.dot(g))

z_special = shifted(sp.Matrix([0, 1, 0, 0]))     # d lambda for lambda = y_2
check('Q5  special shift lambda=y2: (theta_0 (b - d lambda))_2 = (theta_0 b)_2 (generic A, G)',
      sp.expand(z_special[1] - zeta0[1]) == 0)

# generic shift exhibited constructively on one concrete profile: A = (y3,0,0,0), G = 0
b0 = sp.Matrix([y3, 0, 0, 0])
dlam_generic = sp.Matrix([y3, 0, y1, 0])          # d lambda for lambda = y1*y3
z_a = sp.Matrix([sp.expand(sum(theta0[a, c] * b0[c] for c in range(4))) for a in range(4)])
z_b = sp.Matrix([sp.expand(sum(theta0[a, c] * (b0[c] - dlam_generic[c])
                               for c in range(4))) for a in range(4)])
ca, cb = coeff2(z_a), coeff2(z_b)
check('Q6  generic shift lambda=y1*y3 moves the O(eps^2) coefficient (exhibited)',
      sp.expand(ca - cb) != 0, detail='before=%s after=%s' % (ca, cb))

# ---------------- positive controls (must FIRE) ----------------
check('PC1 pullback coefficient asserted equal to the forward one',
      sp.expand(c_pull - c_fwd) == 0, expected=False)
check('PC2 special shift asserted to move (theta_0 (b - d lambda))_2',
      sp.expand(z_special[1] - zeta0[1]) != 0, expected=False)
check('PC3 generic shift asserted NOT to move the O(eps^2) coefficient',
      sp.expand(ca - cb) == 0, expected=False)
check('PC4 transport identity asserted with the opposite sign',
      sp.simplify(c_transport + target) == 0, expected=False)

# ---------------- summary ----------------
n_mm = sum(1 for _, g, e in results if g != e)
print('\nTOTAL: %d checks, %d mismatches vs expected' % (len(results), n_mm), flush=True)
print('VERDICT:', 'ALL CHECKS MATCH EXPECTED' if n_mm == 0 else 'MISMATCH PRESENT', flush=True)
sys.exit(0 if n_mm == 0 else 1)