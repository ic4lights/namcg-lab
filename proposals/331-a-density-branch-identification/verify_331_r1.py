# verify_331_r1.py
# Item 331 -- density branch identification (the branch question).
#
# Symbolic verification of the two candidate density objects for the 327
# sub-lemma's density factor W, and of the square-root pairing convention
# M_e = sqrt(density) that fixes the numerical factor.
#
#   (D-1) graph-restriction density:    w = sqrt(1 + |grad eta|^2),
#          eta = -eps (theta0 b)_2  (dressed-slice graph height over Pi={y2=0}).
#   (D-2) relabelling-Jacobian density:  det(DT_eps),  DT_eps = I + eps D(theta0 b).
#
# Corpus anchors (appH-microscopic-proofs.tex, LF line numbers):
#   slice / graph height      : L3568-3571  (J'_2 zero set, height -eps (theta0 b)_2)
#   one-particle space record : L3596-3597  ("graph restriction ... with the induced density")
#   relabelling-Jacobian rec  : L3653-3658  (div(theta0 b) = (1/2) theta0 F, orbit invariant)
#   centre hypotheses         : L3662-3669  (one-particle data = graph restriction + induced density)
#
# Checks C1..C7 are the mathematical content. P1..P3 are injected-error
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
    print('[%s] %-62s got=%-5s expected=%-5s%s' % (
        tag, name, got, expected, ('  | ' + detail) if detail else ''))

# ---------------- C1, C2 : (D-2) relabelling-Jacobian density ----------------
zeta = sp.Matrix([sum(theta0[a, c] * b[c] for c in range(4)) for a in range(4)])
DT = sp.eye(4) + eps * sp.Matrix([[zeta[i].diff(coords[j]) for j in range(4)]
                                  for i in range(4)])
detDT = sp.simplify(DT.det())
div_zeta = sp.simplify(sum(zeta[a].diff(coords[a]) for a in range(4)))

check('C1  div(theta0 b) = (1/2) theta0 F  [exact identity]',
      sp.simplify(div_zeta - sp.Rational(1, 2) * theta0F) == 0)

detDT_lin = sp.expand(sp.series(detDT, eps, 0, 2).removeO())
c_D2 = sp.simplify(sp.diff(detDT_lin, eps).subs(eps, 0))
check('C2  first-order coeff of det(DT_eps) = (1/2) theta0 F',
      sp.simplify(c_D2 - sp.Rational(1, 2) * theta0F) == 0, detail='coeff=%s' % c_D2)

# ---------------- C3, C4 : (D-1) graph-restriction density ----------------
eta = -eps * zeta[1]             # graph height = -eps (theta0 b)_2
grad_eta = sp.Matrix([eta.diff(y1), eta.diff(y3), eta.diff(y4)])
w2 = sp.expand(1 + grad_eta.dot(grad_eta))
check('C3  w^2 = 1 + eps^2 |grad (theta0 b)_2|^2 ; coeff of eps^1 is 0',
      sp.simplify(w2.coeff(eps, 1)) == 0, detail='w^2=%s' % w2)

# eta is exactly linear in eps => w^2 even in eps => w = sqrt(w^2) even in eps
# => every odd-order coefficient of w vanishes. Verify on the model form.
s = sp.symbols('s', positive=True)   # s stands for |grad (theta0 b)_2|^2
w_model = sp.sqrt(1 + s * eps**2)
check('C4a d/deps sqrt(1+s eps^2)|_0 = 0  (w first-order coeff 0)',
      sp.simplify(sp.diff(w_model, eps).subs(eps, 0)) == 0)
check('C4b d2/deps2 sqrt(1+s eps^2)|_0 = s  (w second-order coeff s/2)',
      sp.simplify(sp.diff(w_model, eps, 2).subs(eps, 0)) == s)

# ---------------- C5 : square-root pairing convention M_e = sqrt(density) -----
# (D-1): W = d/deps|_0 sqrt(w) = 0 (C4a).  (D-2): det DT = 1 + (1/2)theta0F eps.
cD2 = sp.Rational(1, 2) * theta0F
W_D2 = sp.simplify(sp.diff(sp.sqrt(1 + cD2 * eps), eps).subs(eps, 0))
check('C5  (D-2) W = d/deps|_0 sqrt(1+(1/2)theta0F eps) = (1/4) theta0 F',
      sp.simplify(W_D2 - sp.Rational(1, 4) * theta0F) == 0, detail='W=%s' % W_D2)

# ---------------- C6 : orbit behaviour ----------------
lam = sp.Function('lam')(*coords)
dlam = sp.Matrix([lam.diff(c) for c in coords])
t0dl = sp.Matrix([sum(theta0[a, c] * dlam[c] for c in range(4)) for a in range(4)])
check('C6a div(theta0 d lambda) = 0  (D-2 orbit invariant)',
      sp.simplify(sum(t0dl[a].diff(coords[a]) for a in range(4))) == 0)
check('C6b (theta0 d lambda)_2 not identically 0  (D-1 orbit dependent)',
      sp.simplify(t0dl[1]) != 0, detail='(theta0 dlam)_2=%s' % sp.simplify(t0dl[1]))

# ---------------- C7 : branch separation ----------------
# the two branches carry different first-order cut-side factors: 0 vs (1/2)theta0F
check('C7  branch separation: (D-1) first coeff 0 != (D-2) first coeff (1/2)theta0 F',
      sp.simplify(c_D2 - 0) != 0)

# ---------------- positive controls (must FIRE) ----------------
# Each injects a deliberate error. A vacuous detector (always-true) would
# report agreement and thus MISMATCH against expected=False; a working
# detector reports False and matches.
check('P1  perturbed (D-2) coeff (+1) is detected',
      sp.simplify((c_D2 + 1) - sp.Rational(1, 2) * theta0F) == 0, expected=False)
check('P2  perturbed (D-1) coeff (set to (1/2)theta0F) is detected',
      sp.simplify(w2.coeff(eps, 1) - sp.Rational(1, 2) * theta0F) == 0, expected=False)
check('P3  wrong square-root factor (1/2 instead of 1/4) is detected',
      sp.simplify(W_D2 - sp.Rational(1, 2) * theta0F) == 0, expected=False)

# ---------------- summary ----------------
n_mm = sum(1 for _, g, e in results if g != e)
print('\nTOTAL: %d checks, %d mismatches vs expected' % (len(results), n_mm))
print('VERDICT:', 'ALL CHECKS MATCH EXPECTED' if n_mm == 0 else 'MISMATCH PRESENT')
sys.exit(0 if n_mm == 0 else 1)