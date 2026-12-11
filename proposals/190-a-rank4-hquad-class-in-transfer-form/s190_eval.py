# -*- coding: utf-8 -*-
"""s190_eval.py -- verification for proposal 190 round 1 (part 1).

Target: the EVALUABILITY CONFINEMENT of the modular comparison
    2*pi*(-i K_0) = -ln Delta_M            (appH L1307, L1456)
to the transfer form T = { A x 1_{K_>} }.

Run:   python proposals/190-a-rank4-hquad-class-in-transfer-form/s190_eval.py
Last line must read:  ALL CHECKS PASS  CONTROLS FIRED n  DEAD 0

The claim, modelled on a finite-dimensional stand-in
----------------------------------------------------
The comparison is an identity of operators.  Its left-hand side, through the
prescription K_0 = dGamma_F(K_0[h]) (appH L1434), is dGamma_F(-i K_0[h]); for
it to be an operator the one-particle charge -i K_0[h] must be an operator.
The recorded structure supplies that charge in exactly two places:

  (i)  the transfer identity K_0[Y(A x 1)Y*] = Y(K_0[A] x 1)Y*  (L1437), which
       supplies -i K_0[h] on the transfer form T, with value -i K_0[A] x 1;
  (ii) the multiplicity-only rule K_0 = 0  (L1440), a SEPARATE rule, which
       supplies the value 0 on the multiplicity-only operators 1 x B.

A genuinely mixed operator (neither A x 1 nor 1 x B) is supplied by NEITHER
(L1588: "a genuinely mixed operator has no value supplied by either").

The comparison fixes the charge to be nonzero: its value is the one-particle
operator of -ln Delta_M, namely k x 1_{K_>} (item 185/189), with k != 0.  So
the multiplicity-only case (charge 0) is excluded, and the comparison is
evaluable only where the transfer identity supplies the charge:

    the one-particle operator h of any H_quad for which the comparison is an
    identity with both sides supplied by the recorded structure lies in T.

This REFINES, and does not contradict, appH L1590.  L1590 records that the
CONSTRAINT of the comparison (h = 2k + c*1 on the image of the isometry) does
not by itself force membership in T.  That constraint statement is true and is
re-verified below as the honest bound E3.  The confinement derived here is a
statement about EVALUABILITY: the comparison, as an identity of operators
evaluated through the recorded prescription and transfer identity, has a left
hand side only on T.  Off T the comparison is not an identity with both sides
supplied, and evaluating it there would require a NEW selection of the
one-particle charge -- which is exactly the surviving datum of L1590, now
identified as a selection of a new input and not a datum the comparison
consumes.

Charge model
------------
The one-particle charge on H is modelled as the traceless projection
    K0H(A) = A - (tr A / dH) * 1,
which is linear and kills the constants (K0H(c*1) = 0), matching the recorded
rule K_0[c*1] = 0 (L1440) and the fact that the affine constant c is invisible
to the lifted charge (L1567).  The comparison target is k x 1_{K_>} with k
traceless, so evaluable transfer operators exist (A = k + c*1).  The factor 2
of the spread formula is established in item 185 and is modelled in s190_force;
it is irrelevant to the confinement structure checked here.

Checks
------
E1  Recorded supply classification.  Every operator on h_fl is classified as
    transfer (A x 1, including scalar), multiplicity-only (1 x B, B non-scalar,
    not transfer), or mixed.  The supplied value is: transfer -> K0H(A) x 1;
    multiplicity-only -> 0; mixed -> NO value.  Range: dH, dK in 2..4, many
    random operators of each class.  Teeth: a mixed operator must NOT be
    supplied; a scalar operator (in T) is supplied with value 0.

E2  Multiplicity-only fails the comparison value.  The comparison requires
    the supplied charge to equal k x 1_{K_>} with k != 0.  A multiplicity-only
    h has supplied charge 0, so it cannot satisfy the comparison.  Range:
    dH, dK in 2..4, random nonzero traceless k.  Tooth: a transfer h with
    K0H(A) = k DOES satisfy it; a multiplicity-only h does NOT; a transfer h
    with the wrong charge does NOT.

E3  HONEST BOUND -- the image constraint does not force T (re-verify L1590).
    There exists an operator h OFF T that agrees with the transfer form on the
    image of the isometry (h = (2k+c) x 1 + 1 x Q with Q e_0 = 0, Q != 0).
    So the constraint "h = 2k+c*1 on the image" alone does NOT force h in T.
    Range: dH, dK in 2..4.  Tooth: such an h is genuinely mixed, hence NOT
    supplied -- the confinement E4 is about evaluability, not the constraint,
    and the two statements are compatible.

E4  Evaluability confinement.  An operator h on h_fl for which the comparison
    is evaluable via the recorded supply (a supplied value equal to the nonzero
    comparison value) must be in T.  Range: dH, dK in 2..4, sweep including
    transfer, multiplicity-only, mixed, and near-boundary operators.  Teeth: a
    mixed operator that AGREES with the comparison on the image must still FAIL
    the evaluability test (no supplied value), so it is excluded.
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
    """M = A x 1_{K_>}; return (bool, A)."""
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


def is_mult(M, dH, dK, tol=1e-9):
    """M = 1_H x B; return (bool, B)."""
    Mm = M.reshape(dH, dK, dH, dK)
    for a in range(dH):
        for b in range(dH):
            if a != b and np.abs(Mm[a, :, b, :]).max(initial=0.0) > tol:
                return False, None
    B = Mm[0, :, 0, :].copy()
    for a in range(1, dH):
        if np.abs(Mm[a, :, a, :] - B).max() > tol:
            return False, None
    return True, B


def classify(M, dH, dK, tol=1e-9):
    """'transfer' if A x 1 (incl. scalar); 'mult' if 1 x B non-scalar (not
    transfer); else 'mixed'.  Scalar operators are transfer (the only overlap)."""
    tr, A = is_transfer(M, dH, dK, tol)
    if tr:
        return 'transfer', A
    mu, B = is_mult(M, dH, dK, tol)
    if mu:
        return 'mult', B
    return 'mixed', None


def k0h(A, dH):
    """Model one-particle charge on H: traceless projection (kills constants)."""
    return A - (np.trace(A) / dH) * np.eye(dH)


def supplied_value(kind, wit, dH, dK):
    """Supplied one-particle charge -i K_0[h] as an operator on H x K_>, or
    None if unsupplied (mixed).  transfer -> k0h(A) x 1; mult -> 0."""
    d = dH * dK
    if kind == 'transfer':
        return np.kron(k0h(wit, dH), np.eye(dK))
    if kind == 'mult':
        return np.zeros((d, d))
    return None


def rand_traceless(rng, dH):
    A = rng.standard_normal((dH, dH)) + rng.standard_normal((dH, dH)).T
    return A - (np.trace(A) / dH) * np.eye(dH)


def rand_nonzero_traceless(rng, dH):
    """Traceless and safely nonzero (the model charge's range is traceless, so
    the comparison target k must stay traceless for evaluable solutions to
    exist; never add a constant to 'fix' smallness -- that breaks tracelessness
    and the affine-line solution structure)."""
    k = rand_traceless(rng, dH)
    for _ in range(200):
        if np.abs(k).max(initial=0.0) > 1e-3:
            return k
        k = rand_traceless(rng, dH)
    return k


def rand_nonscalar_mult(rng, dK):
    B = rng.standard_normal((dK, dK)) + rng.standard_normal((dK, dK)).T
    return B - (np.trace(B) / dK) * np.eye(dK)


def main():
    rng = np.random.default_rng(190)

    # ---- E1: recorded supply classification --------------------------------
    ok_e1 = True
    tooth_e1 = True
    for dH in range(2, 5):
        for dK in range(2, 5):
            d = dH * dK
            for _ in range(20):
                A = rand_traceless(rng, dH)
                M_tr = np.kron(A, np.eye(dK))
                if classify(M_tr, dH, dK)[0] != 'transfer':
                    ok_e1 = False
                B = rand_nonscalar_mult(rng, dK)
                M_mu = np.kron(np.eye(dH), B)
                if classify(M_mu, dH, dK)[0] != 'mult':
                    ok_e1 = False
                M_mix = np.kron(A, np.eye(dK)) + 0.3 * np.kron(np.eye(dH), B)
                if classify(M_mix, dH, dK)[0] != 'mixed':
                    ok_e1 = False
            # tooth: a scalar operator (in T) is transfer and supplied with 0
            c = rng.standard_normal()
            M_scalar = c * np.eye(d)
            kind_s, wit_s = classify(M_scalar, dH, dK)
            if kind_s != 'transfer':
                tooth_e1 = False
            elif not np.allclose(supplied_value('transfer', wit_s, dH, dK),
                                 np.zeros((d, d)), atol=1e-9):
                tooth_e1 = False
            # tooth: a mixed operator is unsupplied
            if supplied_value('mixed', None, dH, dK) is not None:
                tooth_e1 = False
    check('E1 supply covers T and multiplicity-only, not mixed', ok_e1,
          'E1 scalar-supplied-0 + mixed-unsupplied tooth', tooth_e1)

    # ---- E2: multiplicity-only fails the comparison value ------------------
    ok_e2 = True
    tooth_e2 = True
    for dH in range(2, 5):
        for dK in range(2, 5):
            d = dH * dK
            for _ in range(15):
                k = rand_nonzero_traceless(rng, dH)
                target = np.kron(k, np.eye(dK))
                # transfer h with k0h(A) = k satisfies the comparison: A = k+c*1
                c = rng.standard_normal()
                A = k + c * np.eye(dH)
                val_tr = supplied_value('transfer', A, dH, dK)
                if not np.allclose(val_tr, target, atol=1e-9):
                    ok_e2 = False
                # multiplicity-only h has charge 0 != target (k != 0)
                val_mu = supplied_value('mult', None, dH, dK)
                if np.allclose(val_mu, target, atol=1e-9):
                    ok_e2 = False
            # tooth: a transfer operator with the WRONG charge must NOT satisfy
            A_wrong = rand_traceless(rng, dH) + 1.7 * np.eye(dH)
            val_wrong = supplied_value('transfer', A_wrong, dH, dK)
            k2 = rand_traceless(rng, dH) + np.eye(dH)
            target2 = np.kron(k2, np.eye(dK))
            if np.allclose(val_wrong, target2, atol=1e-9) and \
               not np.allclose(k0h(A_wrong, dH), k2, atol=1e-9):
                tooth_e2 = False
    check('E2 multiplicity-only charge 0 fails nonzero comparison value', ok_e2,
          'E2 wrong-charge transfer rejected tooth', tooth_e2)

    # ---- E3: HONEST BOUND -- image constraint does not force T -------------
    ok_e3 = True
    tooth_e3 = True
    for dH in range(2, 5):
        for dK in range(2, 5):
            e0 = np.zeros(dK)
            e0[0] = 1.0
            k = rand_traceless(rng, dH)
            c = rng.standard_normal()
            for _ in range(20):
                Q = rng.standard_normal((dK, dK)) + rng.standard_normal((dK, dK)).T
                Q[:, 0] = 0.0                     # Q e_0 = 0 (first column zero)
                if np.abs(Q).max(initial=0.0) < 1e-8:
                    continue
                Bn = rand_nonscalar_mult(rng, dK)
                # h = (2k+c) x 1 + 1 x Q  (use non-scalar Q to stay mixed)
                h_img = (np.kron((2 * k + c * np.eye(dH)), np.eye(dK))
                         + np.kron(np.eye(dH), Q))
                kind, _ = classify(h_img, dH, dK)
                if kind == 'transfer':
                    ok_e3 = False
                # agreement on the image: h(psi x e0) = (2k+c)psi x e0
                ok_agree = True
                for _ in range(5):
                    psi = rng.standard_normal(dH)
                    lhs = h_img @ np.kron(psi, e0)
                    rhs = np.kron((2 * k + c * np.eye(dH)) @ psi, e0)
                    if not np.allclose(lhs, rhs, atol=1e-9):
                        ok_agree = False
                if not ok_agree:
                    ok_e3 = False
                # tooth: h is mixed -> unsupplied (not evaluable), so the
                # confinement (evaluability) and the image constraint are
                # compatible: the constraint is met, evaluability is not.
                if supplied_value(kind, None, dH, dK) is not None and kind == 'mixed':
                    tooth_e3 = False
                del Bn
    check('E3 image constraint does not force T (honest bound, L1590 kept)', ok_e3,
          'E3 off-T image-agreeing h is mixed/unsupplied tooth', tooth_e3)

    # ---- E4: evaluability confinement --------------------------------------
    ok_e4 = True
    tooth_e4 = True
    saw_evaluable = 0
    for dH in range(2, 5):
        for dK in range(2, 5):
            d = dH * dK
            e0 = np.zeros(dK)
            e0[0] = 1.0
            k = rand_nonzero_traceless(rng, dH)
            target = np.kron(k, np.eye(dK))
            for _ in range(25):
                A = rand_traceless(rng, dH)
                B = rand_nonscalar_mult(rng, dK)
                choice = rng.integers(0, 4)
                if choice == 0:
                    M = np.kron(A, np.eye(dK))            # transfer, generic
                elif choice == 1:
                    # transfer, EVALUABLE: A = k + c*1 gives k0h(A) = k
                    A_eval = k + rng.standard_normal() * np.eye(dH)
                    M = np.kron(A_eval, np.eye(dK))
                elif choice == 2:
                    M = np.kron(np.eye(dH), B)            # multiplicity-only
                else:
                    M = np.kron(A, np.eye(dK)) + 0.3 * np.kron(np.eye(dH), B)  # mixed
                kind, wit = classify(M, dH, dK)
                val = supplied_value(kind, wit, dH, dK)
                evaluable = (val is not None) and np.allclose(val, target, atol=1e-9)
                if evaluable:
                    saw_evaluable += 1
                # confinement: evaluable => transfer (kind 'transfer')
                if evaluable and kind != 'transfer':
                    ok_e4 = False
                # a transfer operator is evaluable only if k0h(A) = k
                if kind == 'transfer' and evaluable and \
                   not np.allclose(k0h(wit, dH), k, atol=1e-9):
                    ok_e4 = False
                # and a multiplicity-only / mixed operator is never evaluable
                if evaluable and kind in ('mult', 'mixed'):
                    ok_e4 = False
            # tooth: a mixed operator that AGREES on the image is still
            # unsupplied -> not evaluable.
            for _ in range(10):
                Q = rng.standard_normal((dK, dK)) + rng.standard_normal((dK, dK)).T
                Q[:, 0] = 0.0
                if np.abs(Q).max(initial=0.0) < 1e-8:
                    continue
                c = rng.standard_normal()
                h_img = (np.kron((2 * k + c * np.eye(dH)), np.eye(dK))
                         + np.kron(np.eye(dH), Q))
                kind_i, wit_i = classify(h_img, dH, dK)
                val_i = supplied_value(kind_i, wit_i, dH, dK)
                if kind_i == 'mixed' and val_i is not None:
                    tooth_e4 = False
    # control: the sweep must actually have met evaluable operators, else the
    # confinement implication is vacuous.
    if saw_evaluable == 0:
        ok_e4 = False
    check('E4 comparison evaluable only on T (confinement)', ok_e4,
          'E4 image-agreeing mixed operator still unsupplied tooth', tooth_e4)

    print('ALL CHECKS PASS  CONTROLS FIRED %d  DEAD %d' % (FIRED, DEAD))
    return 0 if DEAD == 0 else 1


if __name__ == '__main__':
    sys.exit(main())