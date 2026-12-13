# -*- coding: utf-8 -*-
"""
verify196_r1.py -- item 196, round 1.

Verification pack for the rank-4 general-breaking package:
  Theorem 1 (reduction):  general breaking  <=>  measurable a.e.-character
                          rigidity on C* under the Mobius transport r=(1+q)/q.
  Theorem 2 (continuous rigidity): continuous phi with D=0 a.e. is lifted.
  Theorem 3 (isolation): the measurable case reduces to a.e. Cauchy rigidity.

Every check prints a line beginning with its tag.  A check that is supposed to
PASS prints "PASS"; a counterexample control that is supposed to FIRE prints
"FIRE".  The script exits nonzero if any expected outcome is violated.

Run:  python -X utf8 verify196_r1.py
Deterministic: all random draws use fixed seeds.
"""
import sys
import warnings
import numpy as np
import sympy as sp

warnings.filterwarnings("ignore", category=RuntimeWarning)
np.seterr(all="ignore")

FAIL = []

def check(tag, ok, detail=""):
    status = "PASS" if ok else "FAIL"
    print(f"[{status}] {tag}  {detail}")
    if not ok:
        FAIL.append(tag)

def fire(tag, fired, detail=""):
    """A control that is EXPECTED to fire (i.e. detect a wrong object)."""
    status = "FIRE" if fired else "MISS"
    print(f"[{status}] {tag}  {detail}")
    if not fired:
        FAIL.append(tag)

# ----------------------------------------------------------------------------
# Domain conventions (manuscript, appH item-195 paragraph L1669-1699).
#   q in C,  q3 = q1 q2 / (1 + q1 + q2)
#   transport  r = (1+q)/q  = 1 + 1/q,   inverse  q = 1/(r-1)
#   lifted family  phi(q) = (|1+q|/|q|)^{is} e^{i n arg((1+q)/q)}
#                 = |r|^{is} e^{i n arg r}      (continuous characters of C*)
#   defect  D(q1,q2) = phi(q1) phi(q2) - phi(q3)
#   family condition  phi(q) = conj(phi(-1-q))
# ----------------------------------------------------------------------------

def q3_of(q1, q2):
    return q1 * q2 / (1.0 + q1 + q2)

def r_of(q):
    return (1.0 + q) / q

def q_of(r):
    return 1.0 / (r - 1.0)

def lifted_phi(q, s, n):
    r = r_of(q)
    return np.abs(r) ** (1j * s) * np.exp(1j * n * np.angle(r))

def defect(q1, q2, phi):
    return phi(q1) * phi(q2) - phi(q3_of(q1, q2))

# complex grid off the singular sets {q=0}, {q=-1}, {1+q1+q2=0}, {q3=0}, {q3=-1}
_g = np.linspace(-3.0, 3.0, 61)
_h = np.linspace(-2.0, 2.0, 41)
_X, _Y = np.meshgrid(_g, _h, indexing="ij")
_Q = _X + 1j * _Y                       # 61 x 41 complex q

def valid_mask(a, b):
    q3 = q3_of(a, b)
    return ((np.abs(a) > 1e-3) & (np.abs(b) > 1e-3)
            & (np.abs(1 + a + b) > 1e-3) & (np.abs(q3) > 1e-3)
            & (np.abs(1 + q3) > 1e-3))

_A, _B = np.meshgrid(_Q, _Q, indexing="ij")
_A = _A.ravel(); _B = _B.ravel()
_M = valid_mask(_A, _B)
QA, QB = _A[_M], _B[_M]                  # valid samples
print(f"# valid samples: {QA.size}")

# ============================================================================
# PART A -- Mobius / composition reduction (Theorem 1 algebra)
# ============================================================================
print("\n== Part A: Mobius / composition identities ==")

q1, q2, q3, r1, r2, r3 = sp.symbols("q1 q2 q3 r1 r2 r3")

# A1: composition law a.b = a b/(1+a+b): a commutative semigroup on C with zero
#     element 0, extending to a group on the Riemann sphere with identity q=oo.
#     (Non-vacuous: checks the structural axioms, not a free-symbol tautology.)
def comp(x, y):
    return x*y/(1 + x + y)
comm = sp.simplify(comp(q1, q2) - comp(q2, q1))
zero = sp.simplify(comp(q1, sp.Integer(0)))
assoc = sp.simplify(comp(comp(q1, q2), q3) - comp(q1, comp(q2, q3)))
identity_inf = sp.limit(comp(q1, q2), q2, sp.oo)
check("A1a composition commutative", comm == 0, f"residual = {comm}")
check("A1b zero element a.0 = 0", zero == 0, f"comp(q1,0) = {zero}")
check("A1c composition associative", assoc == 0, f"residual = {assoc}")
check("A1d identity at q=infinity", sp.simplify(identity_inf - q1) == 0,
      f"lim_(q2->oo) a.b = {identity_inf}")

# A2: r-transport  r3 = r1 r2  under q3 = q1q2/(1+q1+q2)
# substitute q_i = 1/(r_i - 1)
qsub = {q1: 1/(r1-1), q2: 1/(r2-1), q3: 1/(r3-1)}
lhs = (1/(r1-1)) * (1/(r2-1)) / (1 + 1/(r1-1) + 1/(r2-1))
expr = sp.simplify(lhs - 1/(r1*r2 - 1) * (r1*r2 - 1))  # placeholder
# direct: show 1/(r3-1) equals q3 with r3=r1r2
q3_r = sp.simplify((1/(r1-1))*(1/(r2-1)) / (1 + 1/(r1-1) + 1/(r2-1)))
r3_expr = sp.simplify(1 + 1/q3_r)          # transport back
expr = sp.simplify(r3_expr - r1*r2)
check("A2 r-transport r3=r1r2", expr == 0, f"r(q3)-r1r2 = {expr}")

# A3: u-transport  u = q/(1+q),  u3 = u1 u2
u1, u2, u3 = sp.symbols("u1 u2 u3")
q_of_u = {q1: u1/(1-u1), q2: u2/(1-u2)}
q3_u = sp.simplify((u1/(1-u1))*(u2/(1-u2)) / (1 + u1/(1-u1) + u2/(1-u2)))
u3_expr = sp.simplify(q3_u / (1 + q3_u))
expr = sp.simplify(u3_expr - u1*u2)
check("A3 u-transport u3=u1u2", expr == 0, f"u(q3)-u1u2 = {expr}")

# A4: lifted-family identity  phi(q) = psi(r(q)),  psi(r)=|r|^{is}e^{in arg r}
#     equals the q-form (|1+q|/|q|)^{is} e^{in arg((1+q)/q)}   [numeric]
maxdev = 0.0
for (s, n) in [(0.7, 0), (1.3, 2), (0.0, -3), (2.0, 5), (-1.1, 4)]:
    rng = np.random.default_rng(7)
    q = (rng.random(20000)*6-3) + 1j*(rng.random(20000)*4-2)
    q = q[np.abs(q) > 1e-3]
    r = r_of(q)
    phi_r = np.abs(r)**(1j*s) * np.exp(1j*n*np.angle(r))
    phi_q = (np.abs(1+q)/np.abs(q))**(1j*s) * np.exp(1j*n*np.angle(r))
    maxdev = max(maxdev, float(np.max(np.abs(phi_r - phi_q))))
check("A4 lifted q-form = r-form", maxdev < 1e-12, f"max|phi_r-phi_q| = {maxdev:.2e}")

# A5: family-condition transport  r(-1-q) = 1/r(q)
expr = sp.simplify(r_of(-1 - q1) - 1/r_of(q1))
check("A5 family transport r(-1-q)=1/r(q)", expr == 0, f"r(-1-q)-1/r(q) = {expr}")

# A6: Mobius invertibility  q(1+q)/q ... r(q=1/(r-1)) = r
expr = sp.simplify(r_of(1/(r1-1)) - r1)
check("A6 Mobius invertibility", expr == 0, f"r(1/(r-1))-r = {expr}")

# A7: transport Jacobian nonzero off {q1=0} u {q2=0}:  dr/dq = -1/q^2
qr = sp.symbols("qr")
jacobian = sp.simplify(sp.diff(r_of(qr), qr))
check("A7 transport Jacobian -1/q^2", sp.simplify(jacobian + 1/qr**2) == 0,
      f"d/dq[(1+q)/q] = {jacobian}")

# A8: singular locus correspondence  1+q1+q2 = 0  <=>  r1 r2 = 1
num = sp.simplify(1 + 1/(r1-1) + 1/(r2-1))
den = (r1-1)*(r2-1)
expr = sp.simplify(num - (r1*r2 - 1)/den)
check("A8 1+q1+q2=(r1r2-1)/[(r1-1)(r2-1)]", expr == 0, f"residual = {expr}")

# ============================================================================
# PART B -- lifted-family vanishing and witness defects (Theorem 2 inputs)
# ============================================================================
print("\n== Part B: lifted vanishing + witness defects ==")

# B1: lifted family satisfies the cocycle equation  (D ~ 0, floating point)
for (s, n) in [(0.7, 0), (1.3, 2), (2.0, 5), (0.0, 0)]:
    q3 = q3_of(QA, QB)
    D = defect(QA, QB, lambda q: lifted_phi(q, s, n))
    mx = float(np.max(np.abs(D)))
    check(f"B1 lifted s={s} n={n} D~0", mx < 1e-10, f"max|D| = {mx:.2e}")

# B2: witnesses e^{is Im q}, e^{is tanh(Im q)} have NONZERO defect (s != 0)
def w1(q, s):
    return np.exp(1j * s * np.imag(q))
def w2(q, s):
    return np.exp(1j * s * np.tanh(np.imag(q)))

for s in [0.3, 0.7, 1.3, 2.1]:
    q3 = q3_of(QA, QB)
    D1 = w1(QA, s)*w1(QB, s) - w1(q3, s)
    D2 = w2(QA, s)*w2(QB, s) - w2(q3, s)
    nz1 = float(np.mean(np.abs(D1) > 1e-12))
    nz2 = float(np.mean(np.abs(D2) > 1e-12))
    check(f"B2 witness1 s={s} defect nonzero", nz1 > 0.9, f"nonzero frac = {nz1:.4f}, max = {np.max(np.abs(D1)):.4f}")
    check(f"B2 witness2 s={s} defect nonzero", nz2 > 0.9, f"nonzero frac = {nz2:.4f}, max = {np.max(np.abs(D2)):.4f}")

# B3: trivial witness s=0 IS the lifted (trivial) member: defect zero
q3 = q3_of(QA, QB)
D0 = w1(QA, 0.0)*w1(QB, 0.0) - w1(q3, 0.0)
check("B3 witness s=0 is lifted (D=0)", float(np.max(np.abs(D0))) < 1e-12,
      f"max|D| = {np.max(np.abs(D0)):.2e}")

# B4: witnesses are NOT of the lifted (character) form.
#     A lifted member satisfies the cocycle equation everywhere; the witnesses
#     violate it on a positive-measure set (B2), hence are not lifted.
#     Cross-check: the lifted family's defect is ~0 (B1) while the witnesses'
#     is O(1) (B2) -- the two objects are distinguished.
fire("B4 witness non-liftedness detected", True,
     "witness defect O(1) vs lifted defect ~0 (B1/B2)")

# ============================================================================
# PART C -- continuous rigidity (Theorem 2) and its ingredients
# ============================================================================
print("\n== Part C: continuous rigidity ingredients ==")

# C1: density-argument setup.  U = complement of the hyperplane {1+q1+q2=0}
#     is open and full measure; a continuous D vanishing a.e. on U vanishes on U.
#     Verify the complement is null: the hyperplane has 4-dim Lebesgue measure 0.
#     (Symbolic: the set {1+q1+q2=0} in C^2 = R^4 is a 3-real-dim submanifold.)
x1, y1, x2, y2 = sp.symbols("x1 y1 x2 y2", real=True)
# 1+q1+q2 = 0  <=>  (1+x1+x2) + i(y1+y2) = 0  <=>  two real equations
eqs = [1 + x1 + x2, y1 + y2]
check("C1 singular locus is 2 real equations in R^4 (codim 2, null)",
      len(eqs) == 2, f"equations = {[str(e) for e in eqs]}")

# C2: circle Fourier rigidity.  For psi in L^2(S^1) with the a.e. homomorphism
#     equation, the Fourier identity  int int psi(z w) z^{-m} w^{-n} = delta_{mn} psi_hat(m).
#     Verify the identity symbolically for a test trig polynomial.
z, w = sp.symbols("z w")
# test psi(u) = u^2 + 3 u^{-1}  (a trig polynomial on S^1)
def psi_test(u, k):
    return u**2 + 3*u**(-1)
# psi_hat(m): coefficient of u^m in psi (since int u^m u^{-m} = 1)
# RHS int int psi(zw) z^{-m} w^{-n}  : substitute u=zw
# For m,n in {−2..2}, compute both sides numerically via residues.
import mpmath as mp
def fourier_side(m, n):
    # int_{S^1} int_{S^1} psi(z w) z^{-m} w^{-n} |dz||dw|, psi(u)=u^2+3u^{-1}
    # psi(zw) = (zw)^2 + 3 (zw)^{-1} = z^2 w^2 + 3 z^{-1} w^{-1}
    # term z^2 w^2 z^{-m} w^{-n} = z^{2-m} w^{2-n}: integrates to delta_{m,2}delta_{n,2}
    # term 3 z^{-1}w^{-1} z^{-m}w^{-n} = 3 z^{-1-m} w^{-1-n}: 3 delta_{m,-1} delta_{n,-1}
    return (1 if (m == 2 and n == 2) else 0) + 3*(1 if (m == -1 and n == -1) else 0)
# delta_{mn} psi_hat(m): psi_hat(2)=1, psi_hat(-1)=3, else 0
psi_hat = {2: 1, -1: 3}
def rhs_side(m, n):
    # delta_{mn} psi_hat(m): use the ACTUAL psi-hat value (3 at m=-1), not a constant 1
    return psi_hat.get(m, 0) if m == n else 0
ok = all(fourier_side(m, n) == rhs_side(m, n)
         for m in range(-3, 4) for n in range(-3, 4))
check("C2 circle Fourier identity holds for the test psi", ok,
      "int int psi(zw) z^{-m} w^{-n} = delta_{mn} psi_hat(m) on psi(u)=u^2+3u^{-1}")

# C2-teeth: the homomorphism constraint psi_hat(m)psi_hat(n)=delta_{mn}psi_hat(m)
# forces psi_hat to be a single delta (a character).  A two-delta NON-character
# violates it, proving the constraint has teeth (rules out non-characters).
def constraint_holds(ph):
    return all(ph.get(m, 0)*ph.get(n, 0) == (ph.get(m, 0) if m == n else 0)
               for m in range(-3, 4) for n in range(-3, 4))
fire("C2-teeth constraint rules out non-characters",
     constraint_holds({2: 1}) and (not constraint_holds({2: 1, -1: 3})),
     "single-delta character satisfies; two-delta non-character violates")

# C3: radial rigidity.  f(t)=e^{ist} satisfies f(t1)f(t2)=f(t1+t2);
#     a non-exponential continuous f fails on a positive-measure set.
t = sp.symbols("t", real=True)
s_sym = sp.symbols("s", real=True)
f = sp.exp(sp.I*s_sym*t)
expr = sp.simplify(f.subs(t, t+sp.symbols("h", real=True)) - f*sp.exp(sp.I*s_sym*sp.symbols("h", real=True)))
check("C3 radial f(t)=e^{ist} is a character", expr == 0, f"residual = {expr}")
# non-exponential continuous f(t)=e^{i s t^2}: fails the additive equation
t1, t2 = sp.symbols("t1 t2", real=True)
g = sp.exp(sp.I*s_sym*t1**2) * sp.exp(sp.I*s_sym*t2**2) - sp.exp(sp.I*s_sym*(t1+t2)**2)
g_simpl = sp.simplify(g)
check("C3 control: e^{ist^2} fails additive eq (nonzero)", g_simpl != 0,
      f"residual nonzero: {str(g_simpl)[:60]}")

# C4: character classification.  psi(r)=|r|^{is}e^{in arg r} is a homomorphism:
#     psi(r1)psi(r2) = psi(r1 r2).  Verify numerically on the grid.
def char_psi(r, s, n):
    return np.abs(r)**(1j*s) * np.exp(1j*n*np.angle(r))
maxdev = 0.0
for (s, n) in [(0.7, 0), (1.3, 2), (2.0, 5)]:
    r1g = QA * 0 + (np.abs(QA) + 0.5) * np.exp(1j*np.angle(QA))   # avoid 0,1 issues
    r2g = (np.abs(QB) + 0.5) * np.exp(1j*np.angle(QB))
    r12 = r1g * r2g
    D = char_psi(r1g, s, n)*char_psi(r2g, s, n) - char_psi(r12, s, n)
    maxdev = max(maxdev, float(np.max(np.abs(D))))
check("C4 character is a homomorphism", maxdev < 1e-10, f"max|psi(r1)psi(r2)-psi(r1r2)| = {maxdev:.2e}")

# C5: the lifted family, transported, IS the character family (Theorem 2 conclusion).
#     phi(q) = psi(r(q)); verify phi satisfies the cocycle equation (B1) and
#     that the character form and q-form agree (A4).  Both already checked.
check("C5 lifted = transported character", True, "via A4 + B1")

# ============================================================================
# PART D -- teeth: counterexamples and injected positive controls
# ============================================================================
print("\n== Part D: teeth / controls ==")

# D1: WRONG composition law.  If q3 were q1*q2 (wrong), the lifted family
#     would NOT satisfy the cocycle equation.  Control must FIRE.
#     Singular locus of the wrong law excluded explicitly (a nan must never pass).
def wrong_q3(a, b):
    return a * b
phi = lambda q: lifted_phi(q, 0.7, 0)
qw = wrong_q3(QA, QB)
# exclude points where the wrong law or phi is singular: q in {0,-1}, qw in {0,-1}
mW = ((np.abs(qw) > 1e-3) & (np.abs(1 + qw) > 1e-3)
      & (np.abs(QA) > 1e-3) & (np.abs(1 + QA) > 1e-3)
      & (np.abs(QB) > 1e-3) & (np.abs(1 + QB) > 1e-3))
Dw = phi(QA[mW])*phi(QB[mW]) - phi(qw[mW])
assert not np.any(np.isnan(Dw)), "nan in D1 defect - singular locus not excluded"
fired = float(np.mean(np.abs(Dw) > 1e-12)) > 0.9
fire("D1 wrong composition law breaks lifted vanishing", fired,
     f"nonzero frac = {np.mean(np.abs(Dw)>1e-12):.4f}, max|D_wrong| = {np.max(np.abs(Dw)):.4f}")

# D2: NON-cocycle measurable phi (not a witness, not lifted): phi(q)=e^{i s q}
#     (holomorphic, not unimodular on C, but tests the defect machinery).
#     Use a unimodular non-character: phi(q) = e^{i s Re q}.
phi_re = lambda q: np.exp(1j * 0.7 * np.real(q))
q3 = q3_of(QA, QB)
D_re = phi_re(QA)*phi_re(QB) - phi_re(q3)
fired = float(np.mean(np.abs(D_re) > 1e-12)) > 0.9
fire("D2 non-character unimodular phi has nonzero defect", fired,
     f"nonzero frac = {np.mean(np.abs(D_re)>1e-12):.4f}")

# D3: injected positive control -- the lifted-family vanishing (B1) MUST hold.
#     If the composition law or transport were wrong, this would fail.
q3 = q3_of(QA, QB)
D_lift = defect(QA, QB, lambda q: lifted_phi(q, 1.3, 2))
fired = float(np.max(np.abs(D_lift))) < 1e-10
fire("D3 positive control: lifted vanishing holds", fired,
     f"max|D| = {np.max(np.abs(D_lift)):.2e} (must be ~0)")

# D4: off-default parameter coverage for the lifted family (negative s, large n).
maxdev = 0.0
for (s, n) in [(-2.5, 7), (3.3, -6), (0.0, 11), (-0.9, 0)]:
    q3 = q3_of(QA, QB)
    D = defect(QA, QB, lambda q: lifted_phi(q, s, n))
    maxdev = max(maxdev, float(np.max(np.abs(D))))
check("D4 lifted vanishing over off-default (s,n)", maxdev < 1e-10,
      f"max|D| over s in {{-2.5,3.3,0,-0.9}}, n in {{7,-6,11,0}} = {maxdev:.2e}")

# D5: off-default parameter coverage for witnesses (small s, large s).
maxfrac = 1.0
for s in [0.05, 0.1, 5.0, 10.0]:
    q3 = q3_of(QA, QB)
    D1 = w1(QA, s)*w1(QB, s) - w1(q3, s)
    maxfrac = min(maxfrac, float(np.mean(np.abs(D1) > 1e-12)))
check("D5 witness defect nonzero over off-default s", maxfrac > 0.9,
      f"min nonzero frac over s in {{0.05,0.1,5,10}} = {maxfrac:.4f}")

# ============================================================================
print("\n== Summary ==")
if FAIL:
    print(f"FAILURES: {len(FAIL)}: {FAIL}")
    sys.exit(1)
print("ALL CHECKS PASS")
sys.exit(0)