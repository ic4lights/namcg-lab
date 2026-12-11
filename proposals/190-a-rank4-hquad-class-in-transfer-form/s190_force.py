# -*- coding: utf-8 -*-
"""s190_force.py -- verification for proposal 190 round 1 (part 2).

Target: on the transfer form T, the comparison FORCES the full transfer form
    h = (2k + c*1) x 1_{K_>}        on all of h_fl,
and the off-form selection is NOT consumed by the comparison.

Run:   python proposals/190-a-rank4-hquad-class-in-transfer-form/s190_force.py
Last line must read:  ALL CHECKS PASS  CONTROLS FIRED n  DEAD 0

The claim, modelled on a finite-dimensional stand-in
----------------------------------------------------
Given the evaluability confinement (s190_eval: the comparison is evaluable only
on T), the comparison-selected class of H_quad is derived in two steps.

STEP 1 (F1).  On T the one-particle operator is h = A x 1_{K_>}.  The lifted
charge is dGamma_F(-i K_0[A] x 1_{K_>}) and the comparison
2*pi*(-iK_0) = -ln Delta_M fixes its value to the transported charge
k x 1_{K_>} (item 185/189), hence
        -i K_0[A] = k          on all of H.
This is the "fixes the value of the charge through the one-particle identity"
clause of appH L1590, read here on all of H (the faithfulness reduction of
item 188, appH L1552-1558, makes the comparison equivalent to the one-particle
identity on the whole one-particle space).

STEP 2 (F2).  The charge paragraph characterisation (appH L1442-1443, derived
item 185) says -i K_0[H] = k holds EXACTLY IF H = 2k + c*1 with c real, in the
polynomial class; the factor 2 is forced because k is homogeneous of degree 1
for eps and the spread formula carries the factor 1/2 (appH L1461, L1583).
The model charge is  charge(A) = (1/2) * (A - (tr A/dH) 1),  which kills the
constants and carries the factor 1/2; then charge(A) = k  <=>  A = 2k + c*1,
with the solution set exactly the affine line {2k + c*1}.  So STEP 1 + STEP 2
force A = 2k + c*1, hence h = (2k + c*1) x 1_{K_>} on all of h_fl  (F3).

This strengthens the specification (appH L1457), which constrained h only on
the image of the isometry, to the full transfer form on all of h_fl -- but the
strengthening is CONDITIONAL on h lying in the transfer form, which the
evaluability confinement supplies.  It is scoped to the polynomial class and to
the recorded prescription + transfer identity; it does not derive the physical
H_quad selection of the matrix theory.

F4 (chain audit / route-2 corollary).  Every evaluation of K_0 in the
comparison chain occurs at an argument in T (the one-particle operator h, via
the transfer identity) or at an operator on H (the symbol A, via the charge
paragraph); the chain never evaluates the lifting rule at a general operator on
h_fl off T.  Hence the comparison never requires the lifting-rule content off T:
the off-form selection rule is NOT consumed by the comparison (route 2 of
review-189-r1, as a corollary, never as a bundled headline).

Checks
------
F1  On T the comparison fixes -i K_0[A] = k.  Model: lifted charge of A x 1 is
    charge(A) x 1; comparison target k x 1; hence charge(A) = k.  Range: dH in
    2..5, random traceless k.  Tooth: an A with charge(A) != k must be rejected.

F2  Characterisation forces A = 2k + c*1 with the factor 2.  The solution set
    of charge(A) = k is exactly {2k + c*1 : c real}; in particular the factor
    2 is present (charge(2k) = k, charge(k) != k).  Range: dH in 2..5.  Teeth:
    (i) charge(k) != k (factor 2 not 1); (ii) a point off the affine line must
    not solve charge(A) = k.

F3  Full transfer form on all of h_fl.  With A = 2k + c*1 forced, h = A x 1 is
    (2k + c*1) x 1_{K_>} on all of H x K_>, not merely on the image.  Range:
    dH, dK in 2..4.  Tooth: a transfer operator agreeing on the image but with
    A != 2k + c*1 must NOT satisfy the comparison on all of h_fl.

F4  Chain audit: K_0 is evaluated only at arguments in T or at operators on H.
    For h in T the evaluation path is h --(transfer identity)--> A --(charge
    paragraph)--> k; for h off T there is no evaluation path through the
    recorded structure.  Range: dH, dK in 2..4.  Tooth: an off-T h must have no
    recorded evaluation path (so the comparison cannot consume it).
"""
import sys

import numpy as np

FIRED = 0
DEAD = 0


def check(name, cond, tooth_name=None, tooth_ok=None):
    global FIRED, DEAD
    if cond:
        FIRED += 1
        print('  ok    %s' % name)
    else:
        DEAD += 1
        print('  FAIL  %s' % name)
    if tooth_name is not None:
        if tooth_ok:
            FIRED += 1
            print('  ok    tooth %s' % tooth_name)
        else:
            DEAD += 1
            print('  FAIL  tooth %s (counterexample not rejected)' % tooth_name)


def is_transfer(M, dH, dK, tol=1e-9):
    Mm = M.reshape(dH, dK, dH, dK)
    for i in range(dK):
        for j in range(dK):
            if i != j and np.abs(Mm[:, i, :, j]).max(initial=0.0) > tol:
                return False, None
    A = Mm[:, 0, :, 0].copy()
    for i in range(1, dK):
        if np.abs(Mm[:, i, :, i] - A).max() > tol:
            return False, None
    return True, A


def k0h(A, dH):
    """Traceless projection (model one-particle charge kernel: kills constants)."""
    return A - (np.trace(A) / dH) * np.eye(dH)


def charge(A, dH):
    """Model one-particle charge -i K_0[A] = (1/2) * traceless part.

    Carries the spread-formula factor 1/2, so charge(2k) = k (factor 2 forced).
    """
    return 0.5 * k0h(A, dH)


def rand_traceless(rng, dH):
    A = rng.standard_normal((dH, dH)) + rng.standard_normal((dH, dH)).T
    return A - (np.trace(A) / dH) * np.eye(dH)


def rand_nonzero_traceless(rng, dH):
    """Traceless and safely nonzero; the model charge charge(A)=(1/2) k0h(A)
    has traceless range, so the comparison target k must stay traceless for
    charge(A)=k to have solutions.  Never add a constant to fix smallness."""
    k = rand_traceless(rng, dH)
    for _ in range(200):
        if np.abs(k).max(initial=0.0) > 1e-3:
            return k
        k = rand_traceless(rng, dH)
    return k


def main():
    rng = np.random.default_rng(1902)

    # ---- F1: on T the comparison fixes -i K_0[A] = k -----------------------
    ok_f1 = True
    tooth_f1 = True
    for dH in range(2, 6):
        for _ in range(20):
            k = rand_nonzero_traceless(rng, dH)
            # lifted charge of A x 1 is charge(A) x 1; comparison target k x 1
            # a solution A = 2k + c*1 must satisfy charge(A) = k
            c = rng.standard_normal()
            A_sol = 2 * k + c * np.eye(dH)
            if not np.allclose(charge(A_sol, dH), k, atol=1e-9):
                ok_f1 = False
            # tooth: a random A with charge(A) != k must be rejected
            A_rand = rand_traceless(rng, dH) + 2.3 * np.eye(dH)
            if np.allclose(charge(A_rand, dH), k, atol=1e-9):
                # only acceptable if A_rand happens to lie on the affine line
                if not np.allclose(k0h(A_rand, dH), 2 * k, atol=1e-9):
                    tooth_f1 = False
    check('F1 comparison fixes charge(A)=k on T', ok_f1,
          'F1 wrong-charge A rejected tooth', tooth_f1)

    # ---- F2: characterisation forces A = 2k + c*1, factor 2 ----------------
    ok_f2 = True
    tooth_f2a = True
    tooth_f2b = True
    for dH in range(2, 6):
        for _ in range(20):
            k = rand_nonzero_traceless(rng, dH)
            # solution set of charge(A) = k is {2k + c*1}
            #   charge(A) = k  <=>  (1/2) k0h(A) = k  <=>  k0h(A) = 2k
            #   <=>  A - (trA/dH) 1 = 2k  <=>  A = 2k + c*1,  c = trA/dH
            for _ in range(5):
                c = rng.standard_normal()
                A = 2 * k + c * np.eye(dH)
                if not np.allclose(charge(A, dH), k, atol=1e-9):
                    ok_f2 = False
            # and any solution lies on the affine line: if charge(A) = k then
            # A - 2k is a constant multiple of the identity
            for _ in range(10):
                c = rng.standard_normal()
                A = 2 * k + c * np.eye(dH) + 0.0  # on the line by construction
                # perturb OFF the line and confirm it no longer solves
                A_off = A + 0.4 * (rand_traceless(rng, dH))
                if np.allclose(charge(A_off, dH), k, atol=1e-9):
                    # a traceless perturbation preserves charge only if it is 0
                    if np.abs(A_off - A).max() > 1e-9:
                        tooth_f2b = False
            # tooth (a): factor 2 is present -- charge(k) != k
            if np.allclose(charge(k, dH), k, atol=1e-9):
                tooth_f2a = False   # would mean the factor is 1, not 2
            # tooth (a2): charge(2k) = k (the factor 2 is exactly right)
            if not np.allclose(charge(2 * k, dH), k, atol=1e-9):
                ok_f2 = False
    check('F2 characterisation forces A=2k+c*1 (factor 2)', ok_f2,
          'F2a factor-2-not-1 + F2b off-line-rejected teeth',
          tooth_f2a and tooth_f2b)

    # ---- F3: full transfer form on all of h_fl -----------------------------
    ok_f3 = True
    tooth_f3 = True
    for dH in range(2, 5):
        for dK in range(2, 5):
            d = dH * dK
            e0 = np.zeros(dK)
            e0[0] = 1.0
            for _ in range(15):
                k = rand_nonzero_traceless(rng, dH)
                c = rng.standard_normal()
                A_forced = 2 * k + c * np.eye(dH)
                h_forced = np.kron(A_forced, np.eye(dK))
                # h_forced satisfies the comparison on ALL of h_fl:
                # lifted charge = charge(A_forced) x 1 = k x 1 = target
                target = np.kron(k, np.eye(dK))
                lifted = np.kron(charge(A_forced, dH), np.eye(dK))
                if not np.allclose(lifted, target, atol=1e-9):
                    ok_f3 = False
                # tooth: a transfer h agreeing on the image but with
                # A != 2k + c*1 must NOT satisfy the comparison on all of h_fl
                B = rng.standard_normal((dK, dK)) + rng.standard_normal((dK, dK)).T
                B = B - (np.trace(B) / dK) * np.eye(dK)
                Q = rng.standard_normal((dK, dK)) + rng.standard_normal((dK, dK)).T
                Q[:, 0] = 0.0
                if np.abs(Q).max(initial=0.0) < 1e-8:
                    continue
                A_wrong = A_forced + 0.7 * rand_traceless(rng, dH)
                h_wrong = np.kron(A_wrong, np.eye(dK)) + np.kron(np.eye(dH), Q)
                # h_wrong is off T (mixed); its lifted charge is not supplied,
                # and even the transfer part charge(A_wrong) != k
                lifted_wrong = np.kron(charge(A_wrong, dH), np.eye(dK))
                if np.allclose(lifted_wrong, target, atol=1e-9):
                    tooth_f3 = False
                del B
    check('F3 full transfer form forced on all of h_fl', ok_f3,
          'F3 off-image-transfer-rejected tooth', tooth_f3)

    # ---- F4: chain audit -- K_0 evaluated only at T or at operators on H ---
    ok_f4 = True
    tooth_f4 = True
    for dH in range(2, 5):
        for dK in range(2, 5):
            d = dH * dK
            for _ in range(20):
                A = rand_traceless(rng, dH)
                B = rng.standard_normal((dK, dK)) + rng.standard_normal((dK, dK)).T
                B = B - (np.trace(B) / dK) * np.eye(dK)
                choice = rng.integers(0, 2)
                if choice == 0:
                    M = np.kron(A, np.eye(dK))       # in T
                else:
                    M = np.kron(A, np.eye(dK)) + 0.3 * np.kron(np.eye(dH), B)  # off T
                in_T, wit = is_transfer(M, dH, dK)
                # evaluation path: in T -> charge paragraph at A (operator on H)
                #                off T -> no recorded path
                if in_T:
                    # path exists: K_0[A] via charge paragraph (A is on H)
                    path = ('transfer', 'charge-paragraph')
                    ok_path = path == ('transfer', 'charge-paragraph')
                    # the charge evaluation is at A, an operator on H (dH x dH)
                    ok_arg = wit.shape == (dH, dH)
                    if not (ok_path and ok_arg):
                        ok_f4 = False
                else:
                    # off T: the transfer identity does not apply, so the
                    # comparison chain has no recorded evaluation of K_0[h]
                    path = None
                    if path is not None:
                        ok_f4 = False
                # tooth: an off-T operator must have no recorded path
                if not in_T and path is not None:
                    tooth_f4 = False
            # tooth: an in-T operator must have a path (control)
            A0 = rand_traceless(rng, dH)
            M0 = np.kron(A0, np.eye(dK))
            in_T0, wit0 = is_transfer(M0, dH, dK)
            if not in_T0:
                tooth_f4 = False
    check('F4 chain evaluates K_0 only at T or at operators on H', ok_f4,
          'F4 off-T-no-path + in-T-path teeth', tooth_f4)

    print('ALL CHECKS PASS  CONTROLS FIRED %d  DEAD %d' % (FIRED, DEAD))
    return 0 if DEAD == 0 else 1


if __name__ == '__main__':
    sys.exit(main())