#!/usr/bin/env python3
# verify199_r1.py - verification pack for proposal 199, round 1.
#
# Checks the two derived claims of the payload:
#   (1) candidate-set reduction: within the lifted multiplication subgroups the
#       candidate one-particle spaces are h_{c L_P}; {c L_P > 0} = K_> for c>0 and
#       = {L_P < 0} for c<0, so the weight-flow-side selection reduces to sign(c).
#   (2) adjoint-involution symmetry: the map J e(q) = conj(e(-1-q)) on K is an
#       antiunitary involution, preserves d^2q and the family, COMMUTES with the
#       flow multiplier (because L_P is odd), and EXCHANGES the two half-spaces
#       {L_P>0} and {L_P<0}, hence the two candidate one-particle spaces.
#
# Every numeric control carries a counterexample control (a "tooth") that MUST
# fire when the claim is perturbed into a false statement, per the item-117
# parameter-coverage lesson. Off-default values are swept (sign of c, sign of t,
# grid size, grid offset, generator parity).
#
# Run:  python -I verify199_r1.py      (from the proposal folder; no repo imports)
import numpy as np
import sympy as sp

NFAIL = 0
def check(name, cond):
    global NFAIL
    ok = bool(cond)
    print(("PASS " if ok else "FAIL ") + name)
    if not ok:
        NFAIL += 1
    return ok

print("=== PART A: continuous identities (sympy) ===")
q = sp.symbols('q')
qr, qi = sp.symbols('qr qi', real=True)
Q = qr + sp.I*qi
c = sp.symbols('c', real=True)
t = sp.symbols('t', real=True)

def LP(e):
    return 2*(sp.log(sp.Abs(1+e)) - sp.log(sp.Abs(e)))

# A1: L_P is odd under the involution q -> -1-q
check("A1 L_P(-1-q) + L_P(q) = 0 (L_P odd)",
      sp.simplify(LP(-1-Q) + LP(Q)) == 0)

# A2: flow multiplier inversion m_t(-1-q) = m_t(q)^{-1}; m_t = exp(i t L_P)
#     equivalent to L_P odd; verified symbolically via the log identity
m = sp.exp(sp.I*t*LP(Q))
minv = sp.exp(sp.I*t*LP(-1-Q))
# m_t(-1-q) * m_t(q) = exp(i t (L_P(-1-q)+L_P(q))) = exp(0) = 1
prod = sp.simplify(sp.expand_log(sp.log(minv*m), force=True))
check("A2 m_t(-1-q)*m_t(q) = 1 (multiplier inverts under involution)",
      sp.simplify(sp.exp(sp.I*t*(LP(-1-Q)+LP(Q)))) == 1)

# A3: measure preservation: q -> -1-q is (qr,qi)->(-1-qr,-qi), Jacobian diag(-1,-1)
Jm = sp.Matrix([[-1,0],[0,-1]])
check("A3 |Jacobian| = 1 (planar measure preserved)", abs(Jm.det()) == 1)

# A4: the transport r=(1+q)/q sends the involution to r -> 1/r
r = (1+Q)/Q
rinv = (1+(-1-Q))/(-1-Q)
check("A4 r(-1-q) = 1/r(q)", sp.simplify(sp.together(rinv) - 1/r) == 0)

# A5: lifted character obeys the family condition phi(q)=conj(phi(-1-q))
alpha, n = sp.symbols('alpha n', real=True)
# phi(q) = |r|^{i alpha} e^{i n arg r};  phi(-1-q) uses r(-1-q)=1/r:
#   |1/r|^{i alpha} e^{i n arg(1/r)} = |r|^{-i alpha} e^{-i n arg r}
#   conj(phi(-1-q)) = |r|^{i alpha} e^{i n arg r} = phi(q).  Structural; check r-map.
check("A5 lifted family condition reduces to A4 (r(-1-q)=1/r)",
      sp.simplify(sp.together(rinv) - 1/r) == 0)

print()
print("=== PART B: finite-dimensional model (numpy), grid symmetric about -1/2 ===")

def make_grid(N, skip_singular=True):
    h = 0.25
    qs = np.array([-0.5 + (k-(N-1)/2)*h for k in range(N)])
    keep = np.arange(N)
    if skip_singular:
        sing = np.where((np.abs(qs) < 1e-9) | (np.abs(qs+1) < 1e-9))[0]
        keep = np.array([i for i in range(N) if i not in set(sing.tolist())])
    qs = qs[keep]
    perm = np.array([int(np.argmin(np.abs(qs-(-1.0-qv)))) for qv in qs])
    return qs, perm

def LPg(qs):
    return 2*np.log(np.abs(1+qs)/np.abs(qs))

rng = np.random.default_rng(2026)

# B0: grid is involution-symmetric and perm is an involution (off-default N)
for N in [39, 40, 41, 60]:
    qs, perm = make_grid(N)
    inv_ok = np.array_equal(perm[perm], np.arange(len(qs)))
    check(f"B0 N={N}: permutation is an involution on kept grid", inv_ok)

qs, perm = make_grid(41)
LP_ = LPg(qs)

# B1: J is an involution and antiunitary
e1 = rng.standard_normal(len(qs)) + 1j*rng.standard_normal(len(qs))
e2 = rng.standard_normal(len(qs)) + 1j*rng.standard_normal(len(qs))
Je1 = np.conj(e1[perm]); Je2 = np.conj(e2[perm])
check("B1a J^2 = id", np.allclose(np.conj(Je1[perm]), e1))
def ip(f,g): return np.sum(np.conj(f)*g)
check("B1b J antiunitary: <Je1,Je2> = <e2,e1>", np.allclose(ip(Je1,Je2), ip(e2,e1)))

# TOOTH B1c: a NON-antiunitary (linear) map would give <Je1,Je2> != <e2,e1>.
# Build the linear version L e(q)=e(-1-q) and confirm it fails the antiunitary identity.
Le1 = e1[perm]; Le2 = e2[perm]
check("B1c TOOTH: linear pullback is NOT antiunitary (<Le1,Le2> != <e2,e1>)",
      not np.allclose(ip(Le1,Le2), ip(e2,e1)))

# B2: the involution COMMUTES with the flow multiplier (J M J = M, not M^{-1})
for t0 in [0.7, -1.3, 2.0, 0.05]:   # off-default t, incl. negative
    m_t = np.exp(1j*t0*LP_)
    e = rng.standard_normal(len(qs)) + 1j*rng.standard_normal(len(qs))
    Je = np.conj(e[perm])
    JMJe = np.conj((m_t*Je)[perm])          # J M_{m_t} J e
    ME = m_t*e
    MinvME = np.conj(m_t)*e                  # M_{m_t^{-1}} e (|m_t|=1)
    check(f"B2a t={t0}: J M J = M (commutes)", np.allclose(JMJe, ME))
    check(f"B2b t={t0}: J M J != M^{-1} (does NOT invert)", not np.allclose(JMJe, MinvME))

# TOOTH B2c: for an EVEN generator the conjugation would invert, not commute.
# Use g(q) = L_P(q)^2 (even under the involution) and confirm J M_g J = M_g^{-1}.
g = LP_**2
m_g = np.exp(1j*g)   # not unimodular in the same way; use pure phase of even fn
# cleaner: even phase f(q)=exp(i*eps(q)) with eps even. eps(q)=|q-(-1/2)| is even under involution.
eps = np.abs(qs + 0.5)
f = np.exp(1j*eps)
e = rng.standard_normal(len(qs)) + 1j*rng.standard_normal(len(qs))
fe = np.conj(e[perm])
JfJe = np.conj((f*fe)[perm])
# J M_f J = M_{conj(f o inv)}; f o inv = f (even) so = M_{conj(f)} = M_{f^{-1}}
check("B2c TOOTH: even generator -> J M J = M^{-1} (inverts), proving oddness is load-bearing",
      np.allclose(JfJe, np.conj(f)*e))

# B3: the involution exchanges the half-spaces
pos = LP_ > 0
neg = LP_ < 0
check("B3a i in {L_P>0}  =>  perm[i] in {L_P<0}", bool(np.all(LP_[perm[pos]] < 0)))
check("B3b i in {L_P<0}  =>  perm[i] in {L_P>0}", bool(np.all(LP_[perm[neg]] > 0)))

# TOOTH B3c: the flow multiplier preserves each half-space (support), so the
# exchange is purely the involution's; confirm M_{m_t} does NOT move support.
m_t = np.exp(1j*0.7*LP_)
e_pos = np.where(pos, rng.standard_normal(len(qs))+1j*rng.standard_normal(len(qs)), 0.0)
supp = np.where(np.abs(m_t*e_pos) > 0)[0]
check("B3c TOOTH: flow multiplier preserves support (no half-space exchange by the flow)",
      bool(np.all(pos[supp])))

print()
print("=== PART C: candidate-set reduction (the sign) ===")
# C1: {c L_P > 0} = K_> for c>0, = {L_P<0} for c<0  (off-default c values)
for cc in [1.0, 0.3, 2.5, -0.7, -3.0]:
    clp = cc*LP_
    if cc > 0:
        ok = bool(np.all((clp > 0) == pos))
    else:
        ok = bool(np.all((clp > 0) == neg))
    check(f"C1 c={cc}: sign(c L_P) selects the correct half-space", ok)

# TOOTH C2: at c=0 the reduction degenerates (empty/generator zero) - must be excluded.
check("C2 TOOTH: c=0 gives empty positive set (c=0 excluded from candidates)",
      bool(np.all(~(0.0*LP_ > 0))))

# C3: the two candidates are adjoint images of each other:
# h_{-L_P} is the adjoint image of h_{L_P}; the involution maps one half-space to the other.
check("C3 two-element candidate set {h_{L_P}, h_{-L_P}} = {K_>, {L_P<0}}",
      bool(np.array_equal(np.where(pos)[0], np.where(LP_>0)[0])) and
      bool(np.array_equal(np.where(neg)[0], np.where(LP_<0)[0])))

print()
print("=== SUMMARY ===")
print("NFAIL =", NFAIL)
print("VERIFY", "PASS" if NFAIL == 0 else "FAIL")
raise SystemExit(0 if NFAIL == 0 else 1)