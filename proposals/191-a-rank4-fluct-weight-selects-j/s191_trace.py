# -*- coding: utf-8 -*-
"""s191_trace.py -- item 191 r1 verification, part 2: the definability obstruction.

Recorded input (chapters/appH-microscopic-proofs.tex, live):
  L1502-1506  "The Hilbert--Schmidt trace on the fluctuations factorizes,
               Tr_HS(Y(A x 1)Y*) = Tr(A) dim K, and dim K = infinity, so the trace
               of the transferred charge diverges."
  L1393, L1450, L1472, L1521, L1546, L1569, L1592, L1603  every closer of the
               rank-4 chain records "a regulated trace" among the things not treated.

This checks, on a finite-dimensional model of the recorded tensor structure, that
  (T1) the trace of a transferred operator A x 1 is Tr(A) dim K exactly;
  (T2) it grows linearly in dim K, so no finite value survives the limit dim K -> oo
       at fixed Tr(A) != 0;
and that each assertion has REAL TEETH:
  (K1) a genuinely mixed operator (not of the form A x 1) gives a different trace,
       so (T1) is not an identity of the model but of the recorded form;
  (K2) a non-unitary transfer changes the trace, so (T1) uses the unitarity of Y;
  (K3) Tr(A) = 0 makes (T2) fail, so the divergence is not an artifact of the norm.

Usage:  python s191_trace.py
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
    global CONTROLS
    CONTROLS += 1
    if predicate(perturbed):
        FAIL.append('CONTROL VACUOUS: %s' % label)
        print('  FAIL  control vacuous: %s' % label)
    else:
        print('  fired control %s' % label)


def control_holds(label, predicate, perturbed):
    """Teeth in the opposite direction: the predicate must be TRUE on the input."""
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
    return Q @ np.diag(np.sign(np.diag(R)))


def main():
    rng = np.random.default_rng(20261211)
    print('s191_trace: factorization and divergence of the transferred trace')

    m = 3
    print('[T1] Tr(Y(A x 1)Y*) = Tr(A) dim K, for a range of dim K')
    A = (rng.normal(size=(m, m)) + 1j * rng.normal(size=(m, m)))
    A = A + A.conj().T
    trA = float(np.real(np.trace(A)))
    for n in (1, 2, 3, 5, 8, 13):
        Y = rand_unitary(rng, m * n)          # any unitary transfer
        B = np.kron(A, np.eye(n))             # A x 1 on H (x) K
        got = float(np.real(np.trace(Y @ B @ Y.conj().T)))
        ok('T1 n=%-2d  Tr = %.6f  ==  Tr(A)*dimK = %.6f' % (n, got, trA * n),
           abs(got - trA * n) < 1e-8 * max(1.0, abs(trA * n)))

    print('[T2] linear growth in dim K: no finite limit at Tr(A) != 0')
    vals = []
    for n in (1, 2, 4, 8, 16, 32):
        Y = rand_unitary(rng, m * n)
        B = np.kron(A, np.eye(n))
        vals.append(float(np.real(np.trace(Y @ B @ Y.conj().T))))
    ratios = [vals[i + 1] / vals[i] for i in range(len(vals) - 1)]
    ok('T2 ratio Tr(2n)/Tr(n) tends to 2 (linear, no finite limit)',
       all(abs(r - 2.0) < 1e-9 for r in ratios))
    ok('T2 the trace is unbounded along the sequence',
       abs(vals[-1]) > 30.0 * abs(vals[0]))

    print('[K] controls with real teeth')
    # K1: a genuinely mixed operator is not of the form A x 1 and breaks (T1).
    n = 4
    Y = rand_unitary(rng, m * n)
    Bmix = np.kron(A, np.eye(n)) + 0.3 * np.kron(np.eye(m), rand_unitary(rng, n))
    got_mix = float(np.real(np.trace(Y @ Bmix @ Y.conj().T)))
    ok('K1 mixed operator trace != Tr(A)*dimK (form is load-bearing)',
       abs(got_mix - trA * n) > 1e-6)
    control_holds('K1 control (the pure form DOES satisfy T1)',
            lambda p: abs(float(np.real(np.trace(p[0] @ np.kron(p[1], np.eye(p[2]))
                                                   @ p[0].conj().T))) - trA * p[2]) < 1e-8,
            (Y, A, n))
    # K2: a non-unitary transfer changes the trace.
    S = np.diag(np.linspace(1.0, 2.0, m * n))
    got_nonunitary = float(np.real(np.trace(S @ np.kron(A, np.eye(n)) @ S.conj().T)))
    ok('K2 non-unitary transfer breaks T1 (unitarity of Y is load-bearing)',
       abs(got_nonunitary - trA * n) > 1e-6)
    # K3: Tr(A) = 0 makes the divergence fail, so it is not a norm artifact.
    # NOTE: one unitary per similarity; calling rand_unitary twice would give two
    # different unitaries and Y B Y* would not be a similarity transform.
    def tr_transfer(Y, B):
        return float(np.real(np.trace(Y @ B @ Y.conj().T)))

    A0 = (rng.normal(size=(m, m)) + 1j * rng.normal(size=(m, m)))
    A0 = A0 + A0.conj().T
    A0 = A0 - np.trace(A0) / m * np.eye(m)     # traceless
    k3 = all(abs(tr_transfer(rand_unitary(rng, m * nn),
                             np.kron(A0, np.eye(nn)))) < 1e-8
             for nn in (1, 3, 7))
    ok('K3 traceless A gives Tr = 0 at every dim K (divergence needs Tr(A) != 0)', k3)
    Y9 = rand_unitary(rng, m * 9)
    control_holds('K3 control (a non-traceless A does satisfy T1, so K3 is not vacuous)',
            lambda p: abs(tr_transfer(p[0], np.kron(p[1], np.eye(9)))
                          - float(np.real(np.trace(p[1]))) * 9) < 1e-8,
            (Y9, A))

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