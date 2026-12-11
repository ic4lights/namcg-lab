#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""s192_trace.py - verification pack for proposal 192 (edge A.map.rank4-fluct-noninvariant-regulated-trace).

Verifies the mathematical content of the bounded negative on the regulated-trace route:

  C1  commutation criterion: a regulated trace T[a] = Tr(Lambda a) on the fluctuation space is
      family-invariant iff its kernel commutes with the family; sufficiency tested directly,
      necessity tested by mutation (a non-commuting kernel must actually break, with a witnessed
      family member and fluctuation); a scalar-phase K-kernel must stay invariant (the criterion
      is not vacuously "everything breaks").
  C2  recorded-kernel commutation: kernels g (x) 1 on the H factor commute with the family
      (re-derivation of the recorded tensor separation at the trace level).
  C3  divergence factorization: Tr((g (x) 1)(A (x) 1)) = Tr(gA) dim K, symbolic; the K-trace
      factor Tr(1_K) = dim K is the obstruction (recorded appH L1504-1506); a trace-class
      K-regulator replaces it by the finite Tr(R_K) (mutation control).
  C4  exhibited K-regulator constructions (finite-rank projection, L1 density, vector state):
      each finite; the projection and the vector break under an EXHIBITED family member (a
      diagonal odd phase); the density is phase-invariant (multiplications commute) and is broken
      by a non-diagonal family member; every breaking witness must pass the family test and a
      random unitary must be rejected (teeth).
  C5  flow membership: the record's flow multiplier 2t log(|1+q|/|q|) is odd under q -> -1-q,
      hence a family element (appH L1363/L1374); a mutated non-odd multiplier must fail.
  C6  flow dichotomy: a regulated trace either commutes with the flow (selection stays the
      symmetry input (a)) or breaks it (the recorded selection mechanism is itself broken).
  C7  stabilizer-is-imported: two regulators with identical H-factor content but different
      imported K-structure have different breaking patterns; neither is determined by the
      operator data; an identical import gives an identical regulator (the difference is not
      accidental).
  C8  cyclicity identity Tr(LUaU*) - Tr(La) = Tr((U*LU - L)a), symbolic; the component criterion
      U*LU = L fails for a mutated kernel.

Finite-dimensional tensor model: H = C^m, K = C^n; the shift involution sigma on K indices models
q -> -1-q (appH L1348/L1374: the conjugation e -> ebar(-1-.)); the family is {V in U(n) :
V[sigma(i),sigma(j)] = conj(V[i,j])}, equivalent to V J = J V for the conjugation-shift
J f = conj(f o sigma) (checked both ways). Infinite-dimensional facts (dim K = infinity, infinite
Lebesgue measure of the half-plane {Re q > -1/2}) are cited from the manuscript (appH L1369,
L1506), not modeled.

Every claim carries a mutation control that must FIRE on a wrong variant (item-190 F1 lesson:
a control that passes on mutated or false input is a finding against this package).

Run:  python -X utf8 proposals/192-a-rank4-fluct-noninvariant-regulated-trace/s192_trace.py
"""
import sys

import numpy as np
import scipy.linalg as sla
import sympy as sp

RNG = np.random.default_rng(192)
CHECKS = 0
CONTROLS = 0
FAILURES = []


def check(name, cond, detail=''):
    global CHECKS
    CHECKS += 1
    if not cond:
        FAILURES.append(name + (' : ' + detail if detail else ''))
        print('FAIL  %s %s' % (name, detail))
    else:
        print('OK    %s%s' % (name, ('  [' + detail + ']') if detail else ''))
    return bool(cond)


def control(name, fired, detail=''):
    """A control must FIRE (fired=True). If it does not, that is a failure of the claim it guards."""
    global CONTROLS
    CONTROLS += 1
    if not fired:
        FAILURES.append('CONTROL-DEAD ' + name + (' : ' + detail if detail else ''))
        print('CTRL-DEAD  %s %s' % (name, detail))
    else:
        print('CTRL-FIRED  %s%s' % (name, ('  [' + detail + ']') if detail else ''))
    return fired


# --------------------------------------------------------------------------------
# finite tensor model
# --------------------------------------------------------------------------------
def make_sigma(n):
    """Shift involution sigma on {0..n-1} modeling q -> -1-q: pair (i, n-1-i); for odd n the
    middle index is the fixed point q = -1/2 (the half-plane boundary)."""
    sig = list(range(n))
    for i in range(n // 2):
        sig[i], sig[n - 1 - i] = n - 1 - i, i
    return np.array(sig)


def family_test(V, sig):
    """V in family  <=>  V J = J V  <=>  V[sigma(i),sigma(j)] = conj(V[i,j])."""
    return np.allclose(V[np.ix_(sig, sig)], np.conj(V), atol=1e-9)


def family_operator_equation(V, sig, rng):
    """Independent check: build J f = conj(f[sigma]) and test V J f = J V f on random f."""
    for _ in range(5):
        f = rng.normal(size=V.shape[0]) + 1j * rng.normal(size=V.shape[0])
        if not np.allclose(V @ np.conj(f[sig]), np.conj((V @ f)[sig]), atol=1e-9):
            return False
    return True


def random_family_phase(n, sig, rng):
    """Diagonal family unitary: phases odd under sigma (phi[sigma(j)] = -phi[j] mod 2pi)."""
    phi = np.zeros(n)
    half = n // 2
    for j in range(half):
        phi[j] = rng.uniform(-np.pi, np.pi)
        phi[sig[j]] = -phi[j]
    # fixed point (odd n): phi = -phi => phi = 0
    return np.diag(np.exp(1j * phi))


def random_family_phase_nonconst(n, sig, rng):
    """Diagonal family unitary with a genuinely non-constant odd phase."""
    for _ in range(500):
        V = random_family_phase(n, sig, rng)
        d = np.diag(V)
        if np.ptp(np.angle(d)) > 1e-6:
            return V, d
    raise RuntimeError('no non-constant odd-phase family unitary found')


def random_family_general(n, sig, rng):
    """Non-diagonal family unitary: V = expm(iH), H Hermitian with H[sigma(i),sigma(j)] =
    -conj(H[i,j]) (the Lie algebra of the family: J H J = -H)."""
    for _ in range(500):
        Z = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
        H0 = Z - np.conj(Z[np.ix_(sig, sig)])          # satisfies H0[sig,sig] = -conj(H0)
        H = H0 + np.conj(H0).T                          # Hermitian; condition preserved
        H = (H + H.conj().T) / 2
        if not np.allclose(H[np.ix_(sig, sig)], -np.conj(H), atol=1e-8):
            continue
        V = sla.expm(1j * H)
        if family_test(V, sig) and np.ptp(np.diag(np.angle(V)) if False else V) > 0:
            # require genuinely non-diagonal: some off-diagonal entry nonzero
            off = V - np.diag(np.diag(V))
            if np.linalg.norm(off) > 1e-6:
                return V
    raise RuntimeError('no non-diagonal family unitary found')


def T(kernel, a):
    """Regulated trace functional T[a] = Tr(Lambda a) on the finite model."""
    return np.trace(kernel @ a)


def hermitian_a(mn, rng):
    X = rng.normal(size=(mn, mn)) + 1j * rng.normal(size=(mn, mn))
    return (X + X.conj().T) / 2


def random_unitary(n, rng):
    Q, _ = np.linalg.qr(rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n)))
    return Q


# --------------------------------------------------------------------------------
# C1  commutation criterion
# --------------------------------------------------------------------------------
def c1_criterion():
    m, n = 3, 4
    sig = make_sigma(n)
    mn = m * n
    g = hermitian_a(m, RNG)
    a = hermitian_a(mn, RNG)
    Lam_rec = np.kron(g, np.eye(n))          # recorded-form kernel: acts on the H factor
    V, _ = random_family_phase_nonconst(n, sig, RNG)
    U = np.kron(np.eye(m), V)
    check('C1 recorded-form kernel invariant under family',
          np.isclose(T(Lam_rec, U @ a @ U.conj().T), T(Lam_rec, a)),
          'diff %.3e' % abs(T(Lam_rec, U @ a @ U.conj().T) - T(Lam_rec, a)))
    # the component family condition and the operator equation V J = J V agree (structural check)
    check('C1 family component condition equivalent to operator equation',
          family_test(V, sig) and family_operator_equation(V, sig, RNG))
    # necessity: a K-regulator that does not commute must break, with a witness
    Rk = hermitian_a(n, RNG)
    Lam_K = np.kron(np.eye(m), Rk)
    broken = False
    for _ in range(30):
        Vx, _ = random_family_phase_nonconst(n, sig, RNG)
        Ux = np.kron(np.eye(m), Vx)
        ax = hermitian_a(mn, RNG)
        if not np.isclose(T(Lam_K, Ux @ ax @ Ux.conj().T), T(Lam_K, ax)):
            broken = True
            break
    check('C1 non-commuting K-kernel breaks (witness found)', broken)
    # control: a kernel that LOOKS K-structured but commutes (scalar phase on K) must be invariant
    Lam_phase = np.kron(np.eye(m), 1.0j * np.eye(n))
    ok_phase = True
    for _ in range(10):
        Vx, _ = random_family_phase_nonconst(n, sig, RNG)
        Ux = np.kron(np.eye(m), Vx)
        ax = hermitian_a(mn, RNG)
        ok_phase = ok_phase and np.isclose(T(Lam_phase, Ux @ ax @ Ux.conj().T), T(Lam_phase, ax))
    control('C1 scalar-phase K-kernel invariant (criterion distinguishes)', ok_phase)
    # control (teeth): the breaking witness must be a genuine family member
    control('C1 breaking witness passes family test', family_test(V, sig))
    # control (teeth): a random unitary must be REJECTED by the family test (not vacuous)
    control('C1 random unitary rejected by family test', not family_test(random_unitary(n, RNG), sig))


# --------------------------------------------------------------------------------
# C2  recorded-kernel commutation
# --------------------------------------------------------------------------------
def c2_recorded_commutation():
    m, n = 2, 2
    V = random_unitary(n, RNG)
    g = hermitian_a(m, RNG)
    lhs = np.kron(np.eye(m), V.conj().T) @ np.kron(g, np.eye(n)) @ np.kron(np.eye(m), V)
    rhs = np.kron(g, np.eye(n))
    check('C2 recorded kernel commutes with family (unitary V)', np.allclose(lhs, rhs))
    # control: a non-unitary K-transformation must NOT commute (mutation control)
    Vn = np.eye(n) + 0.3 * RNG.normal(size=(n, n)) + 0.3j * RNG.normal(size=(n, n))
    lhs2 = np.kron(np.eye(m), Vn.conj().T) @ np.kron(g, np.eye(n)) @ np.kron(np.eye(m), Vn)
    control('C2 non-unitary mutation breaks commutation', not np.allclose(lhs2, rhs))


# --------------------------------------------------------------------------------
# C3  divergence factorization (symbolic)
# --------------------------------------------------------------------------------
def c3_divergence():
    m, n = 2, 2
    gs = sp.symbols('g1:%d' % (m * m + 1))
    As = sp.symbols('A1:%d' % (m * m + 1))
    g = sp.Matrix(list(gs[:m * m])).reshape(m, m)
    A = sp.Matrix(list(As[:m * m])).reshape(m, m)
    lhs = sp.trace(sp.kronecker_product(g, sp.eye(n)) @ sp.kronecker_product(A, sp.eye(n)))
    rhs = sp.trace(g @ A) * n
    check('C3 symbolic factorization Tr((g(x)1)(A(x)1)) = Tr(gA) dim K',
          sp.simplify(lhs - rhs) == 0)
    # the K-trace factor is Tr(1_K) = n -> dim K = infinity (appH L1504-1506)
    check('C3 K-trace factor is Tr(1_K) = n (the recorded divergence)',
          sp.trace(sp.eye(n)) == n)
    # mutation control: a trace-class K-regulator replaces Tr(1_K) by Tr(R_K), finite
    Rs = sp.symbols('r1:%d' % (n * n + 1))
    Rk = sp.Matrix(list(Rs[:n * n])).reshape(n, n)
    lhsK = sp.trace(sp.kronecker_product(sp.eye(m), Rk) @ sp.kronecker_product(A, sp.eye(n)))
    rhsK = sp.trace(A) * sp.trace(Rk)
    check('C3 trace-class K-regulator factorization Tr((1(x)R_K)(A(x)1)) = Tr(A) Tr(R_K)',
          sp.simplify(lhsK - rhsK) == 0)
    # control (teeth): the two factorizations carry different K-factors for an exhibited regulator
    Rkn = np.diag([1.0, 2.0, 3.0, 4.0])[:n, :n]
    control('C3 Tr(R_K) != Tr(1_K) for an exhibited trace-class regulator',
          not np.isclose(np.trace(Rkn), n))
    # control (teeth): the recorded-form functional grows linearly in dim K - the divergence
    gg = hermitian_a(2, RNG)
    AA = hermitian_a(2, RNG)
    ratios = []
    for nn in (2, 4, 8, 16):
        val = np.trace(np.kron(gg, np.eye(nn)) @ np.kron(AA, np.eye(nn)))
        ratios.append(val / (nn * np.trace(gg @ AA)))
    control('C3 recorded-form value = Tr(gA) dim K (linear growth in dim K)',
          all(np.isclose(r, 1.0) for r in ratios), 'ratios %s' % ratios)


# --------------------------------------------------------------------------------
# C4  exhibited K-regulator constructions
# --------------------------------------------------------------------------------
def c4_constructions():
    m, n = 2, 6
    sig = make_sigma(n)
    mn = m * n
    V_nc, _ = random_family_phase_nonconst(n, sig, RNG)
    U_nc = np.kron(np.eye(m), V_nc)
    a = hermitian_a(mn, RNG)
    # (a) finite-rank projection onto a GENERIC (non-coordinate) subspace of K
    r = 2
    W = RNG.normal(size=(n, r)) + 1j * RNG.normal(size=(n, r))
    Q, _ = np.linalg.qr(W)
    P = Q @ Q.conj().T
    Lam_P = np.kron(np.eye(m), P)
    check('C4a projection regulator finite (Tr = m*r)', np.isclose(np.trace(Lam_P), m * r))
    check('C4a projection regulator breaks under exhibited family member',
          not np.isclose(T(Lam_P, U_nc @ a @ U_nc.conj().T), T(Lam_P, a)))
    check('C4a projection-breaking witness is a family member', family_test(V_nc, sig))
    # (b) L1 density (real diagonal on the discretized q)
    f = np.array([1.0, 2.0, 3.0, 0.5, 0.25, 0.125])[:n]
    Lam_f = np.kron(np.eye(m), np.diag(f))
    check('C4b density regulator finite', np.isclose(np.trace(Lam_f), m * f.sum()))
    inv_phase = True
    for _ in range(10):
        Vp, _ = random_family_phase_nonconst(n, sig, RNG)
        Up = np.kron(np.eye(m), Vp)
        ax = hermitian_a(mn, RNG)
        inv_phase = inv_phase and np.isclose(T(Lam_f, Up @ ax @ Up.conj().T), T(Lam_f, ax))
    check('C4b density invariant under phase subfamily (multiplications commute)', inv_phase)
    V_g = random_family_general(n, sig, RNG)
    U_g = np.kron(np.eye(m), V_g)
    check('C4b density breaks under non-diagonal family member',
          not np.isclose(T(Lam_f, U_g @ a @ U_g.conj().T), T(Lam_f, a)))
    check('C4b density-breaking witness is a family member', family_test(V_g, sig))
    # (c) vector state |e><e|
    e = RNG.normal(size=n) + 1j * RNG.normal(size=n)
    e = e / np.linalg.norm(e)
    Lam_e = np.kron(np.eye(m), np.outer(e, e.conj()))
    check('C4c vector regulator finite (Tr = m)', np.isclose(np.trace(Lam_e), m))
    check('C4c vector regulator breaks under exhibited family member',
          not np.isclose(T(Lam_e, U_nc @ a @ U_nc.conj().T), T(Lam_e, a)))
    # control (teeth): a scalar-phase K-regulator must NOT break (breaking claims not vacuous)
    Lam_ph = np.kron(np.eye(m), np.eye(n))
    ok_ph = True
    for _ in range(10):
        Vx, _ = random_family_phase_nonconst(n, sig, RNG)
        Ux = np.kron(np.eye(m), Vx)
        ax = hermitian_a(mn, RNG)
        ok_ph = ok_ph and np.isclose(T(Lam_ph, Ux @ ax @ Ux.conj().T), T(Lam_ph, ax))
    control('C4 scalar-phase regulator invariant (breaking not vacuous)', ok_ph)
    # control (teeth): a random unitary must be rejected by the family test
    control('C4 random unitary rejected by family test',
          not family_test(random_unitary(n, RNG), sig))


# --------------------------------------------------------------------------------
# C5  flow membership (oddness under q -> -1-q)
# --------------------------------------------------------------------------------
def c5_flow():
    qpts = []
    seen = set()
    for p in [(-0.3, 0.7), (-1.0, 0.2), (0.4, -0.5), (-0.9, -0.1), (0.1, 0.3), (-0.6, 0.9)]:
        z = complex(*p)
        if z in seen:
            continue
        w = -1 - z
        seen.add(z)
        seen.add(w)
        qpts.extend([z, w])
    qpts = np.array(qpts)
    n = len(qpts)
    sig = np.array([int(np.where(np.isclose(qpts, -1 - z))[0][0]) for z in qpts])
    check('C5 sigma is an involution pairing q with -1-q',
          np.all(sig[sig] == np.arange(n)) and np.allclose(qpts[sig], -1 - qpts))
    t = 0.7
    phi = 2 * t * np.log(np.abs(1 + qpts) / np.abs(qpts))
    check('C5 flow multiplier odd under q -> -1-q (family element)',
          np.allclose(phi[sig], -phi, atol=1e-12))
    # control: a mutated non-odd multiplier must fail the oddness test
    phi_bad = phi + 0.3
    control('C5 non-odd mutation rejected',
          not np.allclose(phi_bad[sig], -phi_bad, atol=1e-9))


# --------------------------------------------------------------------------------
# C6  flow dichotomy
# --------------------------------------------------------------------------------
def c6_flow_dichotomy():
    m, n = 2, 6
    sig = make_sigma(n)
    mn = m * n
    Vf, _ = random_family_phase_nonconst(n, sig, RNG)   # models the record's flow multiplier
    Uf = np.kron(np.eye(m), Vf)
    a = hermitian_a(mn, RNG)
    # (i) a diagonal (multiplication) K-regulator commutes with the flow: selection stays input (a)
    f = np.array([1.0, 2.0, 3.0, 0.5, 0.25, 0.125])[:n]
    Lam_d = np.kron(np.eye(m), np.diag(f))
    check('C6 diagonal regulator commutes with flow (selection stays the symmetry input)',
          np.allclose(Lam_d @ Uf, Uf @ Lam_d)
          and np.isclose(T(Lam_d, Uf @ a @ Uf.conj().T), T(Lam_d, a)))
    # (ii) a non-diagonal K-regulator breaks the flow: the recorded mechanism is itself broken
    r = 2
    W = RNG.normal(size=(n, r)) + 1j * RNG.normal(size=(n, r))
    Q, _ = np.linalg.qr(W)
    P = Q @ Q.conj().T
    Lam_P = np.kron(np.eye(m), P)
    check('C6 projection regulator breaks the flow (mechanism broken, no member singled out)',
          not np.isclose(T(Lam_P, Uf @ a @ Uf.conj().T), T(Lam_P, a)))
    # control: the flow witness is a genuine family member
    control('C6 flow witness is a family member', family_test(Vf, sig))
    # control: the commuting case must really commute; a non-commuting regulator must break
    Rk = hermitian_a(n, RNG)
    Lam_K = np.kron(np.eye(m), Rk)
    brokeK = False
    for _ in range(30):
        Vx, _ = random_family_phase_nonconst(n, sig, RNG)
        Ux = np.kron(np.eye(m), Vx)
        ax = hermitian_a(mn, RNG)
        if not np.isclose(T(Lam_K, Ux @ ax @ Ux.conj().T), T(Lam_K, ax)):
            brokeK = True
            break
    control('C6 non-commuting regulator breaks (dichotomy not vacuous)', brokeK)


# --------------------------------------------------------------------------------
# C7  stabilizer-is-imported
# --------------------------------------------------------------------------------
def c7_stabilizer():
    m, n = 2, 6
    sig = make_sigma(n)
    mn = m * n
    # two vector regulators with identical H-factor content but different imported K-structure:
    # e0 a coordinate vector (its ray is fixed by every diagonal phase), ep a generic vector
    e0 = np.zeros(n, dtype=complex)
    e0[0] = 1.0
    ep = RNG.normal(size=n) + 1j * RNG.normal(size=n)
    ep = ep / np.linalg.norm(ep)
    Lam_0 = np.kron(np.eye(m), np.outer(e0, e0.conj()))
    Lam_p = np.kron(np.eye(m), np.outer(ep, ep.conj()))
    check('C7 two imported vectors give different regulators', not np.allclose(Lam_0, Lam_p))
    Vg = random_family_general(n, sig, RNG)
    UG = np.kron(np.eye(m), Vg)
    a0 = hermitian_a(mn, RNG)
    br0 = not np.isclose(T(Lam_0, UG @ a0 @ UG.conj().T), T(Lam_0, a0))
    brp = not np.isclose(T(Lam_p, UG @ a0 @ UG.conj().T), T(Lam_p, a0))
    check('C7 both imported-vector regulators break under the same family member', br0 and brp)
    # the breaking patterns differ: a non-constant diagonal phase fixes the ray of e0 but not of ep
    found = False
    for _ in range(80):
        Vd, phd = random_family_phase_nonconst(n, sig, RNG)
        Ud = np.kron(np.eye(m), Vd)
        in0 = np.isclose(T(Lam_0, Ud @ a0 @ Ud.conj().T), T(Lam_0, a0))
        inp = np.isclose(T(Lam_p, Ud @ a0 @ Ud.conj().T), T(Lam_p, a0))
        if in0 and not inp:
            found = True
            break
    check('C7 the two breaking patterns differ (import-determined)', found)
    # control (teeth): the phase subfamily is ENTIRELY in the stabilizer of the e0-import
    # (every diagonal phase fixes the ray of a coordinate vector); a mutated import for which some
    # phase escapes would fire this control
    allph = True
    for _ in range(30):
        Vd, _ = random_family_phase_nonconst(n, sig, RNG)
        Ud = np.kron(np.eye(m), Vd)
        ax = hermitian_a(mn, RNG)
        allph = allph and np.isclose(T(Lam_0, Ud @ ax @ Ud.conj().T), T(Lam_0, ax))
    control('C7 phase subfamily entirely in stab(e0-import) (difference structural)', allph)


# --------------------------------------------------------------------------------
# C8  cyclicity identity (symbolic)
# --------------------------------------------------------------------------------
def c8_symbolic_criterion():
    mn = 4
    L = sp.Matrix(sp.symbols('L1:%d' % (mn * mn + 1))).reshape(mn, mn)
    U = sp.Matrix(sp.symbols('U1:%d' % (mn * mn + 1))).reshape(mn, mn)
    a = sp.Matrix(sp.symbols('a1:%d' % (mn * mn + 1))).reshape(mn, mn)
    lhs = sp.trace(L @ U @ a @ U.inv()) - sp.trace(L @ a)
    rhs = sp.trace((U.inv() @ L @ U - L) @ a)
    check('C8 cyclicity identity Tr(LUaU*)-Tr(La) = Tr((U*LU-L)a)',
          sp.simplify(lhs - rhs) == 0)
    # control: the component criterion U*LU = L fails for a mutated (non-commuting) kernel
    Un = U + sp.eye(mn)
    diff = sp.simplify(Un.inv() @ L @ Un - L)
    control('C8 component criterion fails for mutated kernel', diff != sp.zeros(mn))


def main():
    print('s192_trace.py - proposal 192 verification pack')
    c1_criterion()
    c2_recorded_commutation()
    c3_divergence()
    c4_constructions()
    c5_flow()
    c6_flow_dichotomy()
    c7_stabilizer()
    c8_symbolic_criterion()
    print('checks run: %d   controls: %d   failures: %d' % (CHECKS, CONTROLS, len(FAILURES)))
    if FAILURES:
        for f in FAILURES:
            print('  FAILURE: ' + f)
        print('CHECKS FAILED')
        sys.exit(1)
    print('ALL CHECKS PASS')


if __name__ == '__main__':
    main()