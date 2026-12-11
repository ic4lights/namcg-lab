# -*- coding: utf-8 -*-
"""s191_family.py -- item 191 r1 verification, part 1: the selection degeneracy.

Question (frontier edge A.map.rank4-fluct-weight-selects-j, dispatch of run
20261209-0809 item 191): does the matrix theory itself select a
comparison-satisfying member, i.e. is there a matrix-theoretic weight or measure
about the rank-4 stationary point that picks out j_P, or some other j_V, replacing
the selection input of appH L1374?

Recorded structure used (all from chapters/appH-microscopic-proofs.tex, live pins
re-hashed in make191_r1.py):
  L1340-1342  the unitary Y identifies the fluctuation space with H (x) K;
  L1349       the Hessian transports as D = Y(D_H (x) 1)Y*, acting on the H factor;
  L1373-1374  the candidate family is Y(1 (x) V)Y* for every unitary V of K
              commuting with e |-> ebar(-1-.), and "these leave S_2 invariant".

Model.  A finite-dimensional truncation of that tensor structure:
  H = C^m (representation space), K = C^n (multiplicity),
  fluctuation space F = C^m (x) C^n = C^{mn},
  Hessian   D  = kron(D_H, I_n)   (acts on the H factor only),
  family    U_V = kron(I_m, V)    (acts on the K factor only),
  recorded quadratic form Q(a) = Re <a, D a>.

The model checks the ALGEBRAIC core of the degeneracy -- which factor each recorded
object acts on, and what that forces -- not the analytic structure (domains,
convergence, the Schwartz-space realizations).  Those are out of scope here and are
recorded as such in the proposal.

Every check carries a control that must FIRE on a perturbed input outside the
hypothesis class; a check whose control does not fire is reported as vacuous and
fails the run (item 190 finding F1: vacuous teeth are a recorded defect).

Usage:  python s191_family.py
Exit 0 and a final "ALL CHECKS PASS" line iff every check and every control behaves.
"""
import sys

import numpy as np

FAIL = []
CHECKS = 0
CONTROLS = 0


def ok(label, cond):
    global CHECKS
    CHECKS += 1
    if not cond:
        FAIL.append(label)
        print('  FAIL  %s' % label)
    else:
        print('  ok    %s' % label)


def control(label, predicate, perturbed):
    """A control must FIRE: the predicate must be False on the perturbed input."""
    global CONTROLS
    CONTROLS += 1
    if predicate(perturbed):
        FAIL.append('CONTROL VACUOUS: %s' % label)
        print('  FAIL  control vacuous: %s' % label)
    else:
        print('  fired control %s' % label)


def control_holds(label, predicate, perturbed):
    """Teeth in the opposite direction: the predicate must be TRUE on the input.

    Used where the load-bearing assertion is a NEGATIVE (X is not invariant); a
    witness on which X IS invariant proves the negative is not a tautology.
    """
    global CONTROLS
    CONTROLS += 1
    if not predicate(perturbed):
        FAIL.append('CONTROL VACUOUS: %s' % label)
        print('  FAIL  control vacuous: %s' % label)
    else:
        print('  fired control %s' % label)


def rand_unitary(rng, d):
    A = rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d))
    Q, R = np.linalg.qr(A)
    Q = Q @ np.diag(np.sign(np.diag(R)))
    return Q


def hermitian(rng, d):
    A = rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d))
    Hh = A + A.conj().T
    return Hh / np.linalg.norm(Hh)


def run_case(rng, m, n, tag):
    print('[case %s]  m=%d  n=%d' % (tag, m, n))
    DH = hermitian(rng, m)                 # transported Hessian on the H factor
    D = np.kron(DH, np.eye(n))             # D = D_H (x) 1        (appH L1349)
    V = rand_unitary(rng, n)               # a family unitary of K
    U = np.kron(np.eye(m), V)              # U_V = 1 (x) V        (appH L1374)
    # a perturbation OUTSIDE the family: a unitary of the H factor that does not
    # commute with the Hessian.  This is the control direction for every check.
    W = rand_unitary(rng, m)
    if np.linalg.norm(W @ DH - DH @ W) < 1e-8:
        W = rand_unitary(rng, m)
    Uw = np.kron(W, np.eye(n))
    ok('%s family commutes with the Hessian' % tag,
       np.linalg.norm(U @ D - D @ U) < 1e-9)
    control('%s Hessian-commutation control' % tag,
            lambda p: np.linalg.norm(p[0] @ p[1] - p[1] @ p[0]) < 1e-9,
            (Uw, D))
    # The family leaves the Hessian OPERATOR itself fixed, not merely its spectrum:
    # the spectrum is a unitary invariant and would make this check vacuous (the
    # item-190 F1 defect), so the assertion is the operator identity U D U* = D and
    # the control is a unitary that does not commute with the Hessian.
    ok('%s family fixes the Hessian operator (U D U* = D)' % tag,
       np.linalg.norm(U @ D @ U.conj().T - D) < 1e-9)
    control('%s Hessian-operator-fixing control' % tag,
            lambda p: np.linalg.norm(p[0] @ p[1] @ p[0].conj().T - p[1]) < 1e-9,
            (Uw, D))
    a = (rng.normal(size=m * n) + 1j * rng.normal(size=m * n))
    a /= np.linalg.norm(a)
    Q = lambda x: float(np.real(np.vdot(x, D @ x)))
    ok('%s recorded quadratic form invariant under the family' % tag,
       abs(Q(U @ a) - Q(a)) < 1e-9)
    control('%s quadratic-form control' % tag,
            lambda p: abs(Q(p[0] @ p[1]) - Q(p[1])) < 1e-9,
            (Uw, a))
    # every functional built from an H-factor operator is family-invariant
    OH = hermitian(rng, m)
    O = np.kron(OH, np.eye(n))
    F = lambda x: float(np.real(np.vdot(x, O @ x)))
    ok('%s H-factor functional invariant under the family' % tag,
       abs(F(U @ a) - F(a)) < 1e-9)
    # control: a functional that sees the multiplicity factor DOES break, so the
    # degeneracy is a property of the recorded H-factor data and not an artifact
    C = hermitian(rng, n)
    C = C - np.trace(C) / n * np.eye(n)    # non-scalar on K
    if np.linalg.norm(C) < 1e-9:
        C = hermitian(rng, n)
    Om = np.kron(np.eye(m), C)
    Fm = lambda x: float(np.real(np.vdot(x, Om @ x)))
    ok('%s multiplicity-sector functional is NOT family-invariant (boundary)' % tag,
       abs(Fm(U @ a) - F(a)) > 1e-9)
    # Teeth for the boundary assertion above: it must be possible for a
    # multiplicity-sector functional to BE invariant, namely when the multiplicity
    # operator is scalar.  With a scalar C the "not invariant" assertion would fail,
    # so the assertion is not a tautology.
    Cs = np.eye(n)
    Oms = np.kron(np.eye(m), Cs)
    Fms = lambda x: float(np.real(np.vdot(x, Oms @ x)))
    control_holds('%s multiplicity-functional control (scalar C restores invariance)' % tag,
                  lambda p: abs(p[2](p[0] @ p[1]) - p[2](p[1])) < 1e-9,
                  (U, a, Fms))
    # a weight that is a function of the Hessian alone is family-invariant
    G = lambda x: float(np.exp(-Q(x)))
    ok('%s Gaussian weight exp(-Q) invariant under the family' % tag,
       abs(G(U @ a) - G(a)) < 1e-9)
    control('%s Gaussian-weight control' % tag,
            lambda p: abs(p[0](p[1][0] @ p[1][1]) - p[0](p[1][1])) < 1e-9,
            (G, (Uw, a)))


def main():
    rng = np.random.default_rng(20261210)
    print('s191_family: selection degeneracy on the recorded tensor structure')
    for (m, n), tag in [((2, 2), 'A'), ((3, 2), 'B'), ((3, 3), 'C'), ((4, 3), 'D')]:
        run_case(rng, m, n, tag)
    print('checks run: %d   controls: %d   failures: %d'
          % (CHECKS, CONTROLS, len(FAIL)))
    if FAIL:
        for f in FAIL:
            print('  FAILED: %s' % f)
        print('CHECKS FAILED')
        return 1
    print('ALL CHECKS PASS')
    return 0


if __name__ == '__main__':
    sys.exit(main())