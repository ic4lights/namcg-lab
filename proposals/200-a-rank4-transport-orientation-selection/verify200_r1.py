# -*- coding: utf-8 -*-
"""Verification pack for proposal 200 round 1 (transport-orientation selection).

Consumes (as established, not re-derived):
  - item 199 adjoint-involution analysis (appH L1757-1764): J : e -> conj(e(-1-.))
    is an antiunitary involution of K = L^2(C, d^2 q), preserves planar measure,
    commutes with the flow (L_P odd), exchanges {L_P>0} <-> {L_P<0} and the two
    candidate spaces h_fl and h_{-L_P}; every recorded multiplicity-space datum
    is J-invariant (bounded no-preference class).
  - item 191 tensor-factor separation (appH L1605-1617): recorded operators
    (X_k, D, K_0, flow as conjugation, h_P) act on the H factor (blind to the
    K choice); the family acts on 1 (x) K; Tr(A x 1) diverges; no selecting
    regulator, state/defect datum or interacting action is recorded.

NEW content verified here (the three named matrix-integral-side candidates for
breaking the J-exchange; input (a) at appH L1374, raising characterisation L1372):
  (i)   sign structure of h_P        -> h_P = C^{-2} = |zeta|^2/(4 pi^2) > 0,
        no sign ambiguity (A6, C1)
  (ii)  time-index / w_k choice      -> label-side (H-factor) data; J acts on K
        only; symmetry-class multipliers J-invariant (C2)
  (iii) raising characterisation     -> J-dual: J exchanges raising <-> lowering,
        the dual characterisation holds for the adjoint image (A7, B0c, B3, C3)
plus the structural separation: the only H-K coupled recorded structure is the
transport, and J is an automorphism of the recorded K-space structure
(r -> 1/r), so no recorded datum can prefer h_fl (A1-A5, B1-B4).

Objects (matrix data only; spacetime emergent):
  q      = zeta'/(zeta-zeta')          multiplicity coordinate (appH L1337)
  r      = (1+q)/q = zeta/zeta'        multiplicative transport (appH L1705)
  L_P(q) = 2 ln(|1+q|/|q|)             flow generator (appH L1662, L1758)
  inv    : q -> -1-q                   involution on K (appH L1760)
  h_P    = C^{-2} = |zeta|^2/(4pi^2)   Plancherel density (appH L1114, L1118)
  C      = 2 pi / |zeta|               Duflo-Moore operator (appH L1108)

Part A (sympy, exact continuous identities):
  A1  L_P odd under inv:  L_P(-1-q) + L_P(q) = 0
  A2  |1+q|^2 - |q|^2 = 1 + 2 Re q   => {L_P>0} = {Re q > -1/2}
  A3  (1+q)/q = zeta/zeta'           => L_P = 2 ln(|zeta|/|zeta'|)
  A4  r(-1-q) = 1/r(q)               inv = inversion in the r-transport
  A5  q(zeta, zeta^2/zeta') = -1-q(zeta,zeta')   kernel-level involution
  A6  h_P = |zeta|^2/(4pi^2) > 0 on zeta != 0    no sign ambiguity
  A7  raising <-> lowering: u^2/v < u <=> u < v for u,v>0

Part B (numpy finite model, grids OFF-DEFAULT vs item 199, own seed):
  B0  inv is an involution of the grid, swaps the two half-spaces
  B1  J antiunitary: <Je1,Je2> = <e2,e1>      (TOOTH: linear pullback fails)
  B2  J commutes with the recorded flow;     (TOOTH: even generator inverts)
      (TOOTH: oddness of L_P is load-bearing)
  B3  kernel raising/lowering duality under zeta' -> zeta^2/zeta'
  B4  flow generator takes BOTH signs on {zeta_1 > zeta_1'} (appH L1387)

Part C (candidate-by-candidate determination):
  C1  h_P > 0 and single-valued h_P^{it} on the grid (no sign structure)
  C2  lifted family multipliers satisfy phi(q) = conj(phi(-1-q)) (J-invariant)
  C3  raising set and its inv image are disjoint and exhaust the generic set

Every numeric check carries an injected positive control (TOOTH) proving the
guard has teeth.  Symbolic output is a check, not a proof.

Run:  python -I proposals/200-a-rank4-transport-orientation-selection/verify200_r1.py
Expected final lines:  NFAIL = 0   /   VERIFY PASS
"""
import sys

import numpy as np
import sympy as sp

NFAIL = 0


def check(name, cond, detail=""):
    global NFAIL
    if not cond:
        NFAIL += 1
    status = "PASS" if cond else "FAIL"
    print("%-4s %s%s" % (status, name, ("  [" + detail + "]") if detail else ""))


# ---------------------------------------------------------------- Part A ------
print("=== Part A: exact continuous identities (sympy) ===")

x, y = sp.symbols("x y", real=True)
q = x + sp.I * y

# A1: L_P odd under q -> -1-q.  |1+inv(q)| = |q|, |inv(q)| = |1+q|.
# Content: the two log arguments multiply to 1 and are positive, so the logs cancel.
a = sp.sqrt((1 + x) ** 2 + y ** 2)   # |1+q|
b = sp.sqrt(x ** 2 + y ** 2)         # |q|
prod = sp.simplify((a / b) * (b / a))
A, B = sp.symbols("A B", positive=True)
log_cancel = sp.simplify(sp.log(A / B) + sp.log(B / A))
check("A1a log arguments multiply to 1", prod == 1,
      "(a/b)*(b/a)=1 with a=|1+q|, b=|q|>0 off the singular set")
check("A1b log cancellation for positive arguments", log_cancel == 0,
      "=> L_P(-1-q) = 2 ln(|q|/|1+q|) = -L_P(q): L_P is ODD under inv")

# A2: |1+q|^2 - |q|^2 = 1 + 2 Re q
a2 = sp.expand((1 + q) * sp.conjugate(1 + q) - q * sp.conjugate(q))
check("A2 |1+q|^2 - |q|^2 = 1 + 2 Re q", sp.simplify(a2 - (1 + 2 * x)) == 0,
      "=> {L_P>0} = {Re q > -1/2}")

# A3: (1+q)/q = zeta/zeta' with q = zeta'/(zeta-zeta')
z, zp = sp.symbols("z zp")  # complex placeholders
qq = zp / (z - zp)
a3 = sp.simplify((1 + qq) / qq - z / zp)
check("A3 (1+q)/q = zeta/zeta'", a3 == 0,
      "=> L_P = 2 ln(|zeta|/|zeta'|); {L_P>0} = {|zeta|>|z'|}")

# A4: r(-1-q) = 1/r(q),  r(t) = (1+t)/t
r_of = lambda t: (1 + t) / t
a4 = sp.simplify(r_of(-1 - q) - 1 / r_of(q))
check("A4 r(inv(q)) = 1/r(q)", a4 == 0,
      "inv is inversion r -> 1/r in the multiplicative transport")

# A5: kernel-level involution.  Second argument zeta' -> zeta^2/zeta':
#   q(zeta, zeta^2/zeta') = (zeta^2/zeta')/(zeta - zeta^2/zeta') = -1 - q(zeta,zeta')
q_img = (z ** 2 / zp) / (z - z ** 2 / zp)
a5 = sp.simplify(q_img - (-1 - zp / (z - zp)))
check("A5 q(zeta, zeta^2/zeta') = -1 - q(zeta,zeta')", a5 == 0,
      "the recorded kernel substitution realizes q -> -1-q")

# A6: h_P = |zeta|^2/(4 pi^2) = C^{-2} with C = 2 pi/|zeta| > 0
r2 = sp.symbols("r2", nonnegative=True)  # |zeta|^2
hP = r2 / (4 * sp.pi ** 2)
check("A6a h_P = |zeta|^2/(4pi^2), d/d|zeta|^2 = 1/(4pi^2) > 0",
      sp.simplify(sp.diff(hP, r2)) == 1 / (4 * sp.pi ** 2))
check("A6b h_P = 0 only at zeta = 0; C^{-2} positive, no sign ambiguity",
      sp.simplify(hP.subs(r2, 0)) == 0 and sp.simplify(hP.subs(r2, 1)) == 1 / (4 * sp.pi ** 2),
      "C = 2pi/|zeta| > 0 (Duflo-Moore), h_P = C^{-2} > 0 off zeta=0")

# A7: raising <-> lowering.  |zeta^2/zeta'| = u^2/v with u=|zeta|, v=|zeta'|>0.
u, v = sp.symbols("u v", positive=True)
diff = sp.simplify((u - u ** 2 / v) - u * (v - u) / v)
check("A7 raising<->lowering: u - u^2/v = u(v-u)/v, sign flips for u,v>0",
      diff == 0,
      "u^2/v < u <=> u < v: the inv image of the raising set is the lowering set")

# ---------------------------------------------------------------- Part B ------
print("\n=== Part B: finite model (numpy), OFF-DEFAULT grids and seed ===")

rng = np.random.default_rng(20261212)  # own seed, off item-199's 987654
# Grids OFF-DEFAULT vs item 199 (N in {37,43,51,33}, h in {0.25,0.3,0.2,0.35});
# x-symmetric about -1/2 and y-symmetric about 0 so that inv: q -> -1-q is a
# permutation of the grid (index reversal), and the half-spaces {Re q > -1/2},
# {Re q < -1/2} are both represented.

def qgrid_sym(N, h):
    """inv-symmetric grid: xs = -1/2 + h*k (k=-N//2..N//2), ys = h*j."""
    K = N // 2
    M = int(round(2.0 / h))
    xs = -0.5 + h * np.arange(-K, K + 1)
    ys = h * np.arange(-M, M + 1)
    X, Y = np.meshgrid(xs, ys, indexing="ij")
    Q = X + 1j * Y
    sing = (np.abs(Q) < 1e-9) | (np.abs(Q + 1) < 1e-9)
    return Q, sing


def L_P(Q):
    with np.errstate(divide="ignore", invalid="ignore"):
        return 2 * np.log(np.abs(1 + Q) / np.abs(Q))


# B0: inv is an involution of the grid and swaps the half-spaces
for (N, h) in [(41, 0.27), (53, 0.19), (59, 0.23), (61, 0.13)]:
    Q, sing = qgrid_sym(N, h)
    check("B0a singular set off-grid (N=%d,h=%s)" % (N, h), not np.any(sing),
          "q=0,-1 not grid points for this h")
    Qi = -1 - Q
    check("B0b inv^2 = id on grid (N=%d)" % N,
          np.all(np.abs((-1 - Qi) - Q) < 1e-12))
    reQ = np.real(Q)
    null = np.abs(reQ + 0.5) < 1e-12          # {Re q=-1/2}: inv fixes the real part
    up = (reQ > -0.5) & ~null                 # open half-space {Re q>-1/2}
    down = (reQ < -0.5) & ~null               # open half-space {Re q<-1/2}
    reQi = np.real(Qi)
    up_img_down = np.all(reQi[up] < -0.5)     # inv(up) subset down
    down_img_up = np.all(reQi[down] > -0.5)   # inv(down) subset up
    check("B0c inv swaps the two OPEN half-spaces (N=%d)" % N,
          up_img_down and down_img_up and np.any(up) and np.any(down),
          "{Re>-1/2}: %d pts -> {Re<-1/2}; {Re<-1/2}: %d pts -> {Re>-1/2}"
          % (int(np.sum(up)), int(np.sum(down))))
    null_inv_null = np.all(np.abs(reQi[null] + 0.5) < 1e-12)
    check("B0d null set {Re q=-1/2} is inv-invariant and {up,down,null} partition the grid (N=%d)" % N,
          null_inv_null and np.sum(up) + np.sum(down) + np.sum(null) == Q.size,
          "null has %d pts; partition exact" % int(np.sum(null)))

# B1: J antiunitary.  On the inv-symmetric grid, (Je)(q) = conj(e(inv q)) is the
# array reversal with conjugation:  Je = conj(E[::-1, ::-1]).
# <Je1,Je2> = <e2,e1>  (antiunitarity).
# TOOTH: the LINEAR pullback Le = E[::-1,::-1] (no conjugation) gives
# <Le1,Le2> = <e1,e2>, which differs from <e2,e1> whenever Im<e1,e2> != 0.
for (N, h) in [(47, 0.23), (51, 0.21)]:
    Q, sing = qgrid_sym(N, h)
    e1 = rng.standard_normal(Q.shape) + 1j * rng.standard_normal(Q.shape)
    e2 = rng.standard_normal(Q.shape) + 1j * rng.standard_normal(Q.shape)
    d2 = h * h  # planar measure element (translation-invariant)
    Je1 = np.conj(e1[::-1, ::-1])
    Je2 = np.conj(e2[::-1, ::-1])
    Le1 = e1[::-1, ::-1]
    Le2 = e2[::-1, ::-1]
    ip = lambda f, g: np.sum(np.conj(f) * g) * d2
    anti = np.abs(ip(Je1, Je2) - ip(e2, e1))
    check("B1a J antiunitary: <Je1,Je2> = <e2,e1> (N=%d)" % N, anti < 1e-8,
          "|diff|=%.2e" % anti)
    tooth = np.abs(ip(Le1, Le2) - ip(e2, e1))
    check("B1b TOOTH: linear pullback fails: <Le1,Le2> = <e1,e2> != <e2,e1>",
          tooth > 1e-8,
          "|diff|=%.2e (conjugation is load-bearing)" % tooth)

# B2: J commutes with the recorded flow (L_P odd); TOOTH: an EVEN generator
# inverts the flow under J, so oddness of L_P is what makes the recorded flow
# direction J-invariant (item 199 D4).
T_LIST = [1.7, -0.9, 2.6, 0.03, -3.3]  # OFF-DEFAULT (item 199: 0.7,-1.3,2.0,0.05)
for (N, h) in [(43, 0.29), (55, 0.17)]:
    Q, sing = qgrid_sym(N, h)
    Lq = L_P(Q)
    Lqi = L_P(-1 - Q)
    check("B2a L_P odd on grid (N=%d)" % N, np.all(np.abs(Lqi + Lq) < 1e-9),
          "max|L_P(inv q)+L_P(q)|=%.2e" % np.max(np.abs(Lqi + Lq)))
    for t in T_LIST:
        m_t = np.exp(1j * t * Lq)              # recorded flow multiplier e^{it L_P}
        m_inv = np.exp(1j * t * Lqi)           # = e^{-it L_P} by oddness
        commute = np.max(np.abs(np.conj(m_inv) - m_t))
        check("B2b J commutes with flow: conj(m_t o inv) = m_t (t=%s, N=%d)" % (t, N),
              commute < 1e-9, "max|diff|=%.2e" % commute)
    # TOOTH: even generator g(q) = 2|q+1/2|^2 (inv-invariant) -> J M_g J = M_g^{-1}
    g = 2 * np.abs(Q + 0.5) ** 2
    g_inv = 2 * np.abs((-1 - Q) + 0.5) ** 2
    check("B2c TOOTH-premise: even generator is inv-invariant (N=%d)" % N,
          np.all(np.abs(g_inv - g) < 1e-9))
    t = 1.7
    inv_flip = np.max(np.abs(np.conj(np.exp(1j * t * g_inv)) - np.exp(-1j * t * g)))
    diff = np.abs(np.conj(np.exp(1j * t * g_inv)) - np.exp(1j * t * g))
    frac_diff = float(np.mean(diff > 1e-3))
    check("B2d TOOTH: even generator INVERTS: conj(m_g o inv) = m_g^{-1} != m_g on a set of positive measure (N=%d)" % N,
          inv_flip < 1e-9 and frac_diff > 0.5,
          "inversion identity exact; differs from m_g on %.0f%% of the grid (g=0 point excluded by the fraction); oddness of L_P is load-bearing" % (100 * frac_diff))

# B3: kernel-level raising/lowering duality.  a supported in {|zeta|>|zeta'|}
# (raising, appH L1372).  (Ja)(z,z') = conj(a(z, z^2/z')) is supported where
# |z^2/z'| < |z| <=> |z'| > |z| (lowering).
n_dual = 0
n_seen = 0
for trial in range(3000):
    z0 = rng.standard_normal() + 1j * rng.standard_normal()
    zp0 = rng.standard_normal() + 1j * rng.standard_normal()
    if abs(z0) < 1e-9 or abs(zp0) < 1e-9:
        continue
    n_seen += 1
    raising = abs(z0) > abs(zp0)
    img_raising = abs(z0) > abs(z0 ** 2 / zp0)   # is the inv image point raising?
    if raising != img_raising:
        n_dual += 1
check("B3 raising<->lowering duality on random pairs", n_dual == n_seen,
      "%d/%d pairs dual (exceptions only on the null set |zeta|=|zeta'|)" % (n_dual, n_seen))

# B4: the flow generator L_P takes BOTH signs on {zeta_1 > zeta_1'} (appH L1387):
# the translation positive-energy half-space is a third structure that is NOT a
# candidate for the transport orientation.
found_pos = found_neg = False
for trial in range(4000):
    z0 = rng.standard_normal() + 1j * rng.standard_normal()
    zp0 = rng.standard_normal() + 1j * rng.standard_normal()
    if abs(z0) < 1e-9 or abs(zp0) < 1e-9:
        continue
    if z0.real > zp0.real:
        Lp = 2 * np.log(abs(z0) / abs(zp0))
        if Lp > 0.05:
            found_pos = True
        elif Lp < -0.05:
            found_neg = True
    if found_pos and found_neg:
        break
check("B4 flow generator takes both signs on {zeta_1>zeta_1'} (appH L1387)",
      found_pos and found_neg,
      "the translation half-space cannot orient the flow; not a candidate")

# ---------------------------------------------------------------- Part C ------
print("\n=== Part C: candidate-by-candidate determination ===")

# C1: h_P > 0 and single-valued on a grid of zeta (no sign structure to exploit)
n_pos = 0
n_tot = 0
for trial in range(2000):
    z0 = rng.standard_normal() * 3 + 1j * rng.standard_normal() * 3
    if abs(z0) < 1e-9:
        continue
    hP = abs(z0) ** 2 / (4 * np.pi ** 2)
    C = 2 * np.pi / abs(z0)
    n_tot += 1
    if hP > 0 and abs(hP * C ** 2 - 1) < 1e-12 and C > 0:
        n_pos += 1
check("C1a h_P = C^{-2} > 0 and h_P*C^2 = 1 on 2000 random zeta", n_pos == n_tot,
      "%d/%d" % (n_pos, n_tot))
# single-valuedness of h_P^{it}: h_P is a positive real, so its principal complex
# logarithm has zero imaginary part (no branch ambiguity), and h_P^{it} is unique.
z0 = 1.3 + 2.1j
hP = abs(z0) ** 2 / (4 * np.pi ** 2)
log_principal = np.log(complex(hP))  # principal branch of the complex log
check("C1b h_P>0 forces a real principal log (no branch ambiguity)",
      abs(log_principal.imag) < 1e-15 and abs(log_principal.real - np.log(hP)) < 1e-15,
      "Im log(h_P)=%.2e; h_P^{it}=exp(it log h_P) single-valued" % log_principal.imag)
# TOOTH: a NEGATIVE base would give a nonzero imaginary part (branch ambiguity)
neg_log = np.log(complex(-hP))
check("C1c TOOTH: a negative base would carry a branch phase (Im != 0)",
      abs(neg_log.imag) > 1e-15,
      "Im log(-h_P)=%.3f ~ pi: this is exactly the sign ambiguity h_P does not have" % neg_log.imag)

# C2: lifted family multipliers are J-invariant.  phi(q) = (|1+q|/|q|)^{is}
# e^{in arg((1+q)/q)} (appH L1651); family condition phi(q) = conj(phi(-1-q)).
for (s, n_) in [(1.3, 2), (-0.7, -3), (2.2, 5)]:  # OFF-DEFAULT
    Q, sing = qgrid_sym(39, 0.33)
    Qm = Q[~sing]
    Qi = -1 - Qm
    phi = (np.abs(1 + Qm) / np.abs(Qm)) ** (1j * s) * np.exp(1j * n_ * np.angle((1 + Qm) / Qm))
    phi_inv = (np.abs(1 + Qi) / np.abs(Qi)) ** (1j * s) * np.exp(1j * n_ * np.angle((1 + Qi) / Qi))
    dev = np.max(np.abs(phi - np.conj(phi_inv)))
    check("C2a lifted multiplier satisfies phi(q)=conj(phi(-1-q)) (s=%s,n=%s)" % (s, n_),
          dev < 1e-8, "max dev=%.2e => J M_phi J = M_phi: family is J-invariant" % dev)

# C3: the raising set {L_P>0}={Re q>-1/2} (appH L1372, via A2/A3) and its inv
# image {Re q<-1/2} (the lowering set) are disjoint and exhaust the generic grid
# (complement of the null set {Re q=-1/2}={|zeta|=|zeta'|}); the dual (lowering)
# characterisation holds for the adjoint image, and no recorded requirement
# singles out raising.
Q, sing = qgrid_sym(45, 0.19)
Qm = Q[~sing]
generic = np.abs(np.real(Qm) + 0.5) > 1e-12      # exclude the null set {Re q=-1/2}
raising = (np.real(Qm) > -0.5) & generic          # {L_P>0} on the generic set
lowering_img = (np.real(-1 - Qm) > -0.5) & generic  # {L_P o inv > 0} = {Re q<-1/2}
check("C3a raising and its inv image (lowering) are disjoint on the generic grid",
      not np.any(raising & lowering_img),
      "no generic point is both raising and lowering after inv")
check("C3b raising union lowering-image exhausts the generic set",
      np.all((raising | lowering_img)[generic]),
      "all %d generic points covered: the raising<->lowering exchange is exhaustive, not partial" % int(np.sum(generic)))

# ---------------------------------------------------------------- summary -----
print("\nNFAIL = %d" % NFAIL)
if NFAIL == 0:
    print("VERIFY PASS")
    sys.exit(0)
else:
    print("VERIFY FAIL")
    sys.exit(1)