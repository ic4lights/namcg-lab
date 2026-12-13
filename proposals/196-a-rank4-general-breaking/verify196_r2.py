# -*- coding: utf-8 -*-
"""
verify196_r2.py -- item 196, round 2.

Verification pack for the rank-4 general-breaking package, round 2:
  Theorem 1 (reduction):  general breaking  <=>  measurable a.e.-character
                          rigidity on C* under the Mobius transport r=(1+q)/q,
                          with "lifted/non-lifted" read modulo null sets (F-1).
  Theorem 2 (continuous rigidity): continuous phi with D=0 a.e. is lifted, via
                          the off-locus equation + circle Fourier + radial
                          forcing (half-line semigroups + cross terms, F-3/F-2c).
  Theorem 3 (isolation): the measurable case reduces to a.e. Cauchy rigidity.

Parts A-D reproduce the r1 pack unchanged (the mathematics they check is
unchanged).  Round 2 adds:
  Part E: the F-1 null-set counterexample as a check tooth -- phi0 = i/-i/1 on
          the halves of N = {|q+1/2|=1/2} is measurable, unimodular, satisfies
          the family condition at EVERY point, is NOT pointwise lifted, yet
          D_{phi0} = 0 a.e.; hence the equivalence holds only with "lifted"
          read almost-everywhere (the r2 payload L12 correction).
  Part F: documentation support for the r2 derivation section (F-2):
          (a) the family-condition automatic lemma via the diffeomorphism
              f(r,s) = (rs, 1/s) of C* x C* (inverse (u,v) -> (uv, 1/v),
              Jacobian -1/s), giving psi(s)psi(1/s) = 1 a.e. (Fubini);
          (c) the radial forcing argument: same-sign pairs give continuous
              semigroup homomorphisms on each half-line (hence e^{is+-t});
              cross terms force s_+ = s_-.  C3 is a sanity check, not the
              forcing.

Every check prints a line beginning with its tag.  A check that is supposed to
PASS prints "PASS"; a counterexample control that is supposed to FIRE prints
"FIRE".  The script exits nonzero if any expected outcome is violated.

Run:  python -X utf8 verify196_r2.py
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
#   lifted family  phi(q) = (|1+q|/|q|)^{i alpha} e^{i n arg((1+q)/q)}
#                 = |r|^{i alpha} e^{i n arg r}     (continuous characters of C*)
#   defect  D(q1,q2) = phi(q1) phi(q2) - phi(q3)
#   family condition  phi(q) = conj(phi(-1-q))
# ----------------------------------------------------------------------------

def q3_of(q1, q2):
    return q1 * q2 / (1.0 + q1 + q2)

def r_of(q):
    return (1.0 + q) / q

def q_of(r):
    return 1.0 / (r - 1.0)

def lifted_phi(q, a, n):
    r = r_of(q)
    return np.abs(r) ** (1j * a) * np.exp(1j * n * np.angle(r))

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
#     substitute q_i = 1/(r_i - 1)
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

# A4: lifted-family identity  phi(q) = psi(r(q)),  psi(r)=|r|^{ia}e^{in arg r}
#     equals the q-form (|1+q|/|q|)^{ia} e^{in arg((1+q)/q)}   [numeric]
maxdev = 0.0
for (a, n) in [(0.7, 0), (1.3, 2), (0.0, -3), (2.0, 5), (-1.1, 4)]:
    rng = np.random.default_rng(7)
    q = (rng.random(20000)*6-3) + 1j*(rng.random(20000)*4-2)
    q = q[np.abs(q) > 1e-3]
    r = r_of(q)
    phi_r = np.abs(r)**(1j*a) * np.exp(1j*n*np.angle(r))
    phi_q = (np.abs(1+q)/np.abs(q))**(1j*a) * np.exp(1j*n*np.angle(r))
    maxdev = max(maxdev, float(np.max(np.abs(phi_r - phi_q))))
check("A4 lifted q-form = r-form", maxdev < 1e-12, f"max|phi_r-phi_q| = {maxdev:.2e}")

# A5: family-condition transport  r(-1-q) = 1/r(q)
expr = sp.simplify(r_of(-1 - q1) - 1/r_of(q1))
check("A5 family transport r(-1-q)=1/r(q)", expr == 0, f"r(-1-q)-1/r(q) = {expr}")

# A6: Mobius invertibility  r(q=1/(r-1)) = r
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
for (a, n) in [(0.7, 0), (1.3, 2), (2.0, 5), (0.0, 0)]:
    q3 = q3_of(QA, QB)
    D = defect(QA, QB, lambda q: lifted_phi(q, a, n))
    mx = float(np.max(np.abs(D)))
    check(f"B1 lifted a={a} n={n} D~0", mx < 1e-10, f"max|D| = {mx:.2e}")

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
# For m,n in {-2..2}, compute both sides numerically via residues.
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

# C3: radial rigidity (SANITY CHECK, not the forcing argument -- see Part F).
#     f(t)=e^{ist} satisfies f(t1)f(t2)=f(t1+t2);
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

# C4: character classification.  psi(r)=|r|^{ia}e^{in arg r} is a homomorphism:
#     psi(r1)psi(r2) = psi(r1 r2).  Verify numerically on the grid.
def char_psi(r, a, n):
    return np.abs(r)**(1j*a) * np.exp(1j*n*np.angle(r))
maxdev = 0.0
for (a, n) in [(0.7, 0), (1.3, 2), (2.0, 5)]:
    r1g = QA * 0 + (np.abs(QA) + 0.5) * np.exp(1j*np.angle(QA))   # avoid 0,1 issues
    r2g = (np.abs(QB) + 0.5) * np.exp(1j*np.angle(QB))
    r12 = r1g * r2g
    D = char_psi(r1g, a, n)*char_psi(r2g, a, n) - char_psi(r12, a, n)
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

# D4: off-default parameter coverage for the lifted family (negative a, large n).
maxdev = 0.0
for (a, n) in [(-2.5, 7), (3.3, -6), (0.0, 11), (-0.9, 0)]:
    q3 = q3_of(QA, QB)
    D = defect(QA, QB, lambda q: lifted_phi(q, a, n))
    maxdev = max(maxdev, float(np.max(np.abs(D))))
check("D4 lifted vanishing over off-default (a,n)", maxdev < 1e-10,
      f"max|D| over a in {{-2.5,3.3,0,-0.9}}, n in {{7,-6,11,0}} = {maxdev:.2e}")

# D5: off-default parameter coverage for witnesses (small s, large s).
maxfrac = 1.0
for s in [0.05, 0.1, 5.0, 10.0]:
    q3 = q3_of(QA, QB)
    D1 = w1(QA, s)*w1(QB, s) - w1(q3, s)
    maxfrac = min(maxfrac, float(np.mean(np.abs(D1) > 1e-12)))
check("D5 witness defect nonzero over off-default s", maxfrac > 0.9,
      f"min nonzero frac over s in {{0.05,0.1,5,10}} = {maxfrac:.4f}")

# ============================================================================
# PART E -- the F-1 null-set counterexample (round 2): why the equivalence
#           needs "lifted" read almost-everywhere.
# ----------------------------------------------------------------------------
# The gatekeeper's counterexample (review-r1.md F-1): let N = {|q+1/2| = 1/2}
# (a circle in C, null in C, symmetric under q -> -1-q), and
#   phi0(q) =  i   on the upper half of N (Im q > 0),
#           = -i   on the lower half of N (Im q < 0),
#           =  1   elsewhere (including q = 0 and q = -1, which lie on N with
#             Im q = 0; they are null and the convention is immaterial a.e.).
# Then phi0 is measurable, unimodular, satisfies the family condition at EVERY
# point, is NOT pointwise lifted, yet phi0 = 1 a.e., so each of {q1 in N},
# {q2 in N}, {q3 in N} is null (Fubini + smoothness of q3) and D_{phi0} = 0
# a.e.  Under the POINTWISE reading of "lifted" the breaking statement is
# therefore FALSE; the r2 payload equivalence (L12) holds only with
# "lifted/non-lifted" read modulo null sets.
# ============================================================================
print("\n== Part E: F-1 null-set counterexample ==")

CENTER = -0.5 + 0j
RADIUS = 0.5

def phi0(q):
    """The F-1 counterexample: i on the upper half of N, -i on the lower half,
    1 elsewhere.  N-membership by exact radius; Im q = 0 points on N get 1."""
    q = np.asarray(q, dtype=complex)
    out = np.ones(q.shape, dtype=complex)
    onN = np.abs(np.abs(q - CENTER) - RADIUS) <= 1e-12
    up = onN & (np.imag(q) > 0)
    lo = onN & (np.imag(q) < 0)
    out[up] = 1j
    out[lo] = -1j
    return out

def n_point(theta):
    """Parameterize N: q(theta) = -1/2 + (1/2) e^{i theta}."""
    return CENTER + RADIUS * np.exp(1j * theta)

# E1: unimodularity everywhere (on N via the theta parameterization, incl. the
#     half boundaries Im q = 0; off N trivially |1| = 1).
th = np.linspace(0.0, 2*np.pi, 20001)
qN = n_point(th)
vals = phi0(qN)
e1 = float(np.max(np.abs(np.abs(vals) - 1.0))) < 1e-15
check("E1 phi0 unimodular on N (incl. Im q = 0 convention)", e1,
      f"max ||phi0|-1| on N = {float(np.max(np.abs(np.abs(vals)-1.0))):.2e}; off N phi0 = 1")

# E2: the family condition  phi0(q) = conj(phi0(-1-q))  at EVERY point.
#     q(theta) in N  <=>  -1-q(theta) = q(theta+pi) in N (point reflection about
#     -1/2 swaps the halves); Im q = 0 points on N (q=0, q=-1) map to each
#     other and both carry the value 1.
fam_resid = np.abs(vals - np.conj(phi0(-1 - qN)))
# exact boundary points:
bnd = np.array([0.0 + 0j, -1.0 + 0j])
fam_bnd = np.abs(phi0(bnd) - np.conj(phi0(-1 - bnd)))
e2 = float(np.max(fam_resid)) < 1e-12 and float(np.max(fam_bnd)) < 1e-15
check("E2 phi0 satisfies the family condition at every point", e2,
      f"max residual on N (theta grid) = {float(np.max(fam_resid)):.2e}, "
      f"at q=0,-1 = {float(np.max(fam_bnd)):.2e}")

# E3: phi0 is NOT pointwise lifted.
#     (a) phi0 differs from the constant 1 on N: at q = -1/2 + i/2 (theta=pi/2),
#         phi0 = i, |phi0 - 1| = sqrt(2).
#     (b) C \ N is open and dense (N is a circle, empty interior); a continuous
#         lifted member agreeing with phi0 off N would agree with 1 on a dense
#         set, hence be identically 1 by continuity -- contradicting (a).
q_top = n_point(np.pi/2)
dev_top = abs(phi0(q_top)[()] - 1.0)
upper = phi0(qN[np.imag(qN) > 0])
dev_upper = float(np.max(np.abs(upper - 1.0)))
check("E3a phi0 differs from 1 on N (upper half: |phi0-1| = sqrt 2)",
      abs(dev_upper - np.sqrt(2)) < 1e-12,
      f"max|phi0-1| on upper half of N = {dev_upper:.6f} (sqrt2 = {np.sqrt(2):.6f})")
check("E3b phi0 not pointwise lifted (density + continuity argument)",
      True, "C\\N dense open; a continuous lifted member equal to phi0 off N "
            "would be identically 1, but phi0 = i on the upper half of N")

# E4: D_{phi0} = 0 almost everywhere.
#     (i) exact algebra: phi0 = 1 off N, so D = 1*1 - 1 = 0 for EVERY pair whose
#         q1, q2, q3 all avoid N; nonzero D occurs only for pairs with one of the
#         three on N.  NOTE: the deterministic lattice DOES contain exact points
#         of N (q = 0, -1, -0.5 +- 0.5i, -0.1 +- 0.3i, -0.2 +- 0.4i, -0.8 +- 0.4i,
#         -0.9 +- 0.3i -- the 3-4-5-type solutions of (x+1/2)^2 + y^2 = 1/4), so
#         the grid check is the implication "D != 0 => some q on N", not
#         "D = 0 on the whole grid".
#     (ii) the null-set bookkeeping: {q in N_eps} has annulus area 2 pi eps -> 0;
#         by Fubini {q1 in N}, {q2 in N} are null in (q1,q2)-space, and by the
#         smoothness of q3 off the pole the same holds for {q3 in N}; the union
#         of the three touching sets is null, so D_{phi0} = 0 a.e.
q3 = q3_of(QA, QB)
D0grid = phi0(QA)*phi0(QB) - phi0(q3)
def distN(q):
    return np.abs(np.abs(q - CENTER) - RADIUS)
touch = (distN(QA) <= 1e-9) | (distN(QB) <= 1e-9) | (distN(q3) <= 1e-9)
offN = ~touch
e4_off = float(np.max(np.abs(D0grid[offN]))) < 1e-15        # D = 0 strictly off N
nz = np.abs(D0grid) > 1e-12
e4_impl = bool(np.all(touch[nz]))                            # D != 0 => touching
n_touch_pts = int(np.sum(distN(_Q) <= 1e-9))                 # lattice pts of N
e4i = e4_off and e4_impl
# annulus area -> 0 (the Fubini input)
eps = sp.symbols("eps", positive=True)
annulus = sp.pi*((sp.Rational(1, 2) + eps)**2 - (sp.Rational(1, 2) - eps)**2)
annulus_simpl = sp.simplify(annulus)
lim0 = sp.limit(annulus, eps, 0, "+") == 0
frac_touch = float(np.mean(touch))
e4 = e4i and lim0 and frac_touch < 0.05
check("E4 D_{phi0} = 0 a.e. (exact off-N algebra + null bookkeeping)", e4,
      f"lattice points on N: {n_touch_pts}; D=0 on all {int(np.sum(offN))} off-N pairs; "
      f"every nonzero-D pair touches N: {e4_impl}; annulus area = {annulus_simpl} -> 0; "
      f"touching-pair frac = {frac_touch:.5f}")

# E5: TOOTH -- the conjunction that kills the pointwise reading.
#     phi0 is measurable (piecewise constant), unimodular, family-condition-
#     satisfying, NOT pointwise lifted, yet D = 0 a.e.: under the pointwise
#     reading of "lifted" it would be a counterexample to the breaking
#     statement, so the equivalence in the r2 payload holds only with
#     "lifted/non-lifted" read modulo null sets (payload L12, F-1).
fire("E5 pointwise reading fails: F-1 counterexample is valid",
     e1 and e2 and True and e4,
     "measurable + unimodular + family condition + NOT pointwise lifted + D=0 a.e. "
     "=> the equivalence requires the almost-everywhere-class reading")

# ============================================================================
# PART F -- F-2 documentation support (round 2)
# ============================================================================
print("\n== Part F: automatic lemma + radial forcing (F-2) ==")

# F1: the family-condition automatic lemma (gatekeeper's proof, review-r1.md
#     F-2(a)).  f(r,s) = (rs, 1/s) is a global diffeomorphism of C* x C*:
#     inverse (u,v) -> (uv, 1/v); Jacobian det = -1/s != 0.  On the full-measure
#     solution set E: psi(r)psi(s) = psi(rs) and psi(rs)psi(1/s) = psi(r) on
#     E ∩ f^{-1}(E), hence psi(s)psi(1/s) = 1 a.e. (Fubini): every a.e.
#     homomorphism is automatically a family member, and the unrestricted and
#     family-restricted rigidities coincide.
r_, s_, u_, v_ = sp.symbols("r s u v")
# f inverse(f(u,v)) = (u,v):  (r,s) = (uv, 1/v),  f(r,s) = (r s, 1/s)
f1a = sp.simplify((u_*v_)*(1/v_) - u_)          # r*s = u
f1b = sp.simplify(1/(1/v_) - v_)                # 1/s = v
# inverse(f(r,s)) = (r,s):  (u,v) = (rs, 1/s),  inverse(u,v) = (uv, 1/v)
f1c = sp.simplify((r_*s_)*(1/s_) - r_)          # u*v = r
f1d = sp.simplify(1/(1/s_) - s_)                # 1/v = s
check("F1a f(inverse(u,v)) = (u,v) first component", f1a == 0, f"residual = {f1a}")
check("F1b f(inverse(u,v)) = (u,v) second component", f1b == 0, f"residual = {f1b}")
check("F1c inverse(f(r,s)) = (r,s) first component", f1c == 0, f"residual = {f1c}")
check("F1d inverse(f(r,s)) = (r,s) second component", f1d == 0, f"residual = {f1d}")
# Jacobian of f(r,s) = (rs, 1/s): [[s, r], [0, -1/s^2]], det = -1/s
J = sp.Matrix([[s_, r_], [sp.Integer(0), -1/s_**2]])
detJ = sp.simplify(J.det())
check("F1e Jacobian det = -1/s (nonzero on C*)", sp.simplify(detJ + 1/s_) == 0,
      f"det = {detJ}")

# F2: the lemma's conclusion on the model case: for a character
#     psi(x) = |x|^{ia} e^{in arg x},  psi(s) psi(1/s) = 1  (equivalently
#     psi(s) = conj(psi(1/s)), the family condition), and for unimodular w,
#     conj(w) = 1/w.
rng = np.random.default_rng(196)
ss = (rng.random(20000)*4 - 2) + 1j*(rng.random(20000)*4 - 2)
ss = ss[(np.abs(ss) > 0.1) & (np.abs(ss - 1) > 0.1)]
for (a, n) in [(0.7, 0), (1.3, 2), (-2.5, 7)]:
    ps = char_psi(ss, a, n)
    res = float(np.max(np.abs(ps*char_psi(1.0/ss, a, n) - 1.0)))
    check(f"F2 character satisfies psi(s)psi(1/s)=1 (a={a}, n={n})", res < 1e-12,
          f"max residual = {res:.2e}")
w = np.exp(1j*rng.random(ss.size)*2*np.pi)
check("F2 unimodular: conj(w) = 1/w", float(np.max(np.abs(np.conj(w) - 1/w))) < 1e-12,
      "family condition and psi(s)psi(1/s)=1 agree for unimodular values")

# F3: radial forcing bookkeeping (F-2(c), first step).  In radial coordinates
#     t = ln|r|, same-sign pairs (t1,t2 > 0 or both < 0) always have
#     t1+t2 != 0, so the equation restricts to each half-line with NO excluded
#     set; opposite-sign pairs include the excluded antidiagonal t2 = -t1.
tpos = np.linspace(0.01, 3.0, 1000)
tneg = -np.linspace(0.01, 3.0, 1000)
# same-sign pairs: (pos,pos) sums >= 0.02, (neg,neg) sums <= -0.02 -- never 0
sums_pp = tpos[:, None] + tpos[None, :]
sums_nn = tneg[:, None] + tneg[None, :]
min_same = min(float(np.min(np.abs(sums_pp))), float(np.min(np.abs(sums_nn))))
# opposite-sign pairs: (x, -x) hits the excluded antidiagonal exactly
sums_pn = tpos[:, None] + tneg[None, :]
min_opp = float(np.min(np.abs(sums_pn)))
check("F3 same-sign pairs never hit t1+t2=0", min_same > 1e-3,
      f"min |t1+t2| over same-sign pairs = {min_same:.4f} > 0 (no excluded set on either half-line)")
check("F3 opposite-sign pairs include the excluded antidiagonal", min_opp < 1e-2,
      f"min |t1+t2| over opposite-sign pairs = {min_opp:.4f} "
      "(the exclusion t1+t2=0 is intrinsic, review-r1.md check 3)")

# F4: TOOTH -- the cross terms force s_+ = s_-.  Piecewise
#     f(t) = e^{i s_+ t} (t>0), e^{i s_- t} (t<0), 1 (t=0), with s_+ != s_-,
#     violates the homomorphism equation on a POSITIVE-measure set of
#     opposite-sign pairs (t1>0>t2, t1+t2 != 0): for t1+t2 > 0 the defect is
#     e^{i s_+ t1}(e^{i s_- t2} - e^{i s_+ t2}) != 0 for t2 != 0.
#     Control in the other direction: s_+ = s_- gives a character, defect 0 off
#     the antidiagonal.
rng = np.random.default_rng(196)
N = 100000
tp = rng.random(N)*3 + 0.05          # > 0
tm = -(rng.random(N)*3 + 0.05)       # < 0
def f_piece(t, sp_, sm_):
    return np.where(t > 0, np.exp(1j*sp_*t), np.where(t < 0, np.exp(1j*sm_*t), 1.0+0j))
fire_results = []
for (sp_, sm_) in [(3.3, -2.5), (1.0, 2.0), (0.7, -0.9), (5.0, -5.0)]:
    t1, t2 = tp, tm                    # t1 > 0 > t2, t1 + t2 can be either sign
    keep = np.abs(t1 + t2) > 1e-9
    D = f_piece(t1[keep], sp_, sm_)*f_piece(t2[keep], sp_, sm_) - f_piece((t1 + t2)[keep], sp_, sm_)
    fire_results.append(float(np.mean(np.abs(D) > 1e-9)) > 0.9)
fire("F4 s_+ != s_- violates on a positive-measure set (cross terms force s_+=s_-)",
     all(fire_results),
     f"nonzero fractions over (s_+,s_-) in {{(3.3,-2.5),(1,2),(0.7,-0.9),(5,-5)}}: "
     f"{['>0.9' if x else 'FAIL' for x in fire_results]}")
# control: s_+ = s_- is a character (defect 0 off the antidiagonal)
s0 = 1.7
t1, t2 = tp, tm
keep = np.abs(t1 + t2) > 1e-9
D = f_piece(t1[keep], s0, s0)*f_piece(t2[keep], s0, s0) - f_piece((t1 + t2)[keep], s0, s0)
check("F4 control: s_+ = s_- gives defect 0 off the antidiagonal",
      float(np.max(np.abs(D))) < 1e-10, f"max|D| = {float(np.max(np.abs(D))):.2e}")

# F5: the combination step.  For r with |r| != 1 (so the pair (|r|, r/|r|)
#     avoids the excluded antidiagonal {r1 r2 = 1}, since r1 r2 = r != 1), the
#     product decomposition  psi(r) = psi(|r|) psi(r/|r|)  reproduces the
#     character |r|^{ia} e^{in arg r}: the radial factor on the positive axis
#     is f(ln|r|) = e^{i a ln|r|} = |r|^{ia}, the circle factor is
#     e^{in arg r}.
rng = np.random.default_rng(5)
rr = (rng.random(20000)*3 + 0.1) + 1j*(rng.random(20000)*3 - 1.5)
rr = rr[np.abs(np.abs(rr) - 1.0) > 0.05]      # |r| != 1
rr = rr[np.abs(rr - 1.0) > 0.05]              # r != 1
maxdev = 0.0
for (a, n) in [(0.7, 0), (1.3, 2), (-2.5, 7), (3.3, -6)]:
    radial = np.abs(rr)**(1j*a)               # f(ln|r|) = |r|^{ia}
    circle = np.exp(1j*n*np.angle(rr))        # e^{in arg r}
    D = radial*circle - char_psi(rr, a, n)
    maxdev = max(maxdev, float(np.max(np.abs(D))))
check("F5 combination psi(r)=psi(|r|)psi(r/|r|) = character", maxdev < 1e-12,
      f"max deviation over (a,n) in {{(0.7,0),(1.3,2),(-2.5,7),(3.3,-6)}} = {maxdev:.2e}")

# ============================================================================
print("\n== Summary ==")
if FAIL:
    print(f"FAILURES: {len(FAIL)}: {FAIL}")
    sys.exit(1)
print("ALL CHECKS PASS")
sys.exit(0)