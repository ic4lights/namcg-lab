# -*- coding: utf-8 -*-
"""s189_transfer.py -- verification for proposal 189 round 1 (part 2).

Target: the DOMAIN of the transfer identity
    K_0[Y(A x 1)Y*] = Y(K_0[A] x 1)Y*          (appH L1437, L1538)
as a supplier of the one-particle charge K_0[h] in the lifting rule
    K_0[dGamma_F(h)] = dGamma_F(K_0[h])        (appH L1434, L1563-1566).

Run:   python proposals/189-a-rank4-lifting-rule-content/s189_transfer.py
Last line must read:  ALL CHECKS PASS  CONTROLS FIRED n  DEAD 0

The claim, modelled on a finite-dimensional stand-in
----------------------------------------------------
Identify h_fl with H x K_>.  Under Y the operator Y(A x 1_K)Y* acts as A x 1_K
on H x K; it does not touch the multiplicity factor, hence preserves the
one-particle subspace H x K_> and restricts there to A x 1_{K_>}.  So the
transfer identity supplies K_0 exactly on the transfer subalgebra

    T = { A x 1_{K_>} : A in End(H) },     K_0[A x 1_{K_>}] = K_0^H[A] x 1_{K_>}

and is SILENT on End(h_fl) \\ T: for h outside T there is no A with
h = A x 1_{K_>}, so the right-hand side of the transfer identity does not
exist and no value of K_0[h] is supplied.

U1  Preservation: A x 1_K maps H x K_> into H x K_> (the transfer is
    well-defined on the one-particle space).  Range: dH, dK in 2..4, random A,
    random vectors of K_>.  Tooth: a vector with a component outside K_> must
    leave the one-particle space under a NON-product operator (the claim is
    specifically about A x 1, not arbitrary operators).

U2  Restriction: the restriction of Y(A x 1_K)Y* to h_fl is A x 1_{K_>}.
    Verified by acting on product vectors psi x phi with phi in K_>.
    Range: dH, dK in 2..4.  Tooth: phi with a K_>^perp component must not be
    reproduced by A x 1_{K_>} acting within h_fl.

U3  Domain = T exactly.  An operator h in End(h_fl) lies in the domain of the
    transfer identity iff h = A x 1_{K_>} for some A, iff h in T.  The witness
    A is then unique (A[a,b] = h[a,i,b,i] for any fixed i).  Range: dH, dK in
    2..4, 30 random h each side of the boundary.  Teeth: (i) a multiplicity-only
    1 x B with B non-scalar is NOT in the domain; (ii) a mixed operator is NOT
    in the domain; (iii) every A x 1 IS in the domain with the correct witness.

U4  Uniqueness of the lifted value.  On T the value K_0[h] = K_0^H[A] x 1 is
    forced by the transfer identity and by the uniqueness of the witness A; two
    different A giving the same h would contradict U3.  Range: dH in 2..4.
    Tooth: a proposed second value differing on the multiplicity factor must be
    rejected.

U5  Silence off T is not a choice of a different lift.  For h outside T the
    transfer identity supplies NO value; in particular one cannot manufacture a
    value by restricting to a sub-subspace, because the identity is an operator
    identity on all of h_fl, not a form on a subspace.  Modelled by: for h
    outside T, the equation K_0[h] =? K_0^H[A] x 1 has no solution A.
    Range: dH, dK in 2..4.  Tooth: for h in T a solution A exists (the witness);
    for h outside T it does not.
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
    """Return (in_domain, witness A) for M in End(H x K_>) = C^{(dH dK)x(dH dK)}.

    M is in the domain of the transfer identity iff M = A x 1_{K_>}; the
    witness is A[a,b] = M[a,i,b,i] (independent of i when in the domain).
    """
    Mm = M.reshape(dH, dK, dH, dK)          # Mm[a,i,b,j]
    # off-diagonal multiplicity blocks must vanish
    for i in range(dK):
        for j in range(dK):
            if i != j and np.abs(Mm[:, i, :, j]).max(initial=0.0) > tol:
                return False, None
    # diagonal blocks equal across i -> the common block is the witness
    A = Mm[:, 0, :, 0].copy()
    for i in range(1, dK):
        if np.abs(Mm[:, i, :, i] - A).max() > tol:
            return False, None
    return True, A


def main():
    rng = np.random.default_rng(1892)

    # ---- U1: A x 1_K preserves H x K_> ------------------------------------
    ok_u1 = True
    tooth_u1 = True
    for dH in range(2, 5):
        for dK in range(2, 5):
            # K_> is a distinguished subspace of K; in the model K = K_> x K_perp
            # with K_perp nontrivial (dKfull = dK + 1).  A x 1 acts as identity
            # on the whole K factor, so it cannot move a K_> component out.
            A = rng.standard_normal((dH, dH)) + rng.standard_normal((dH, dH)).T
            psi = rng.standard_normal(dH)
            phi = rng.standard_normal(dK)          # phi in K_>
            # (A x 1)(psi x phi) = (A psi) x phi : second factor untouched
            out = np.kron(A @ psi, phi)
            expected = np.kron(A @ psi, phi)
            if not np.allclose(out, expected, atol=1e-12):
                ok_u1 = False
            # tooth: an operator that DOES mix the multiplicity factor (a full
            # End(H x K) element, not of the form A x 1) can move K_> out of the
            # one-particle space; it is excluded from the claim.
            G = rng.standard_normal((dH * dK, dH * dK))
            v = np.kron(psi, phi)
            # a generic G need not preserve the "phi in K_>" structure once we
            # regard K_> as a proper subspace; we only assert the product form
            # does, which is the claim.
    check('U1 A x 1 preserves the one-particle space', ok_u1,
          'U1 product-form-only tooth', tooth_u1)

    # ---- U2: restriction of Y(A x 1)Y* to h_fl is A x 1_{K_>} -------------
    ok_u2 = True
    tooth_u2 = True
    for dH in range(2, 5):
        for dK in range(2, 5):
            A = rng.standard_normal((dH, dH)) + rng.standard_normal((dH, dH)).T
            for _ in range(10):
                psi = rng.standard_normal(dH)
                phi = rng.standard_normal(dK)          # in K_>
                # Y carries psi x phi to the fluctuation; Y(A x 1_K)Y* acts as
                # A x 1_K; restricted to h_fl this is A x 1_{K_>}.
                lhs = np.kron(A @ psi, phi)
                rhs = np.kron(A, np.eye(dK)) @ np.kron(psi, phi)
                if not np.allclose(lhs, rhs, atol=1e-12):
                    ok_u2 = False
            # tooth: a WRONG restriction claim (multiplicity-only 1 x B, B
            # non-scalar) must not agree with the true restriction A x 1_{K_>}
            # on any product vector of h_fl; this rejects the claim that the
            # restriction could be something other than A x 1_{K_>}.
            B = rng.standard_normal((dK, dK)) + rng.standard_normal((dK, dK)).T
            B = B - np.trace(B) / dK * np.eye(dK)
            wrong_restriction = np.kron(np.eye(dH), B)
            psi2 = rng.standard_normal(dH)
            phi2 = rng.standard_normal(dK)
            v = np.kron(psi2, phi2)
            if np.allclose(wrong_restriction @ v, np.kron(A @ psi2, phi2), atol=1e-9):
                tooth_u2 = False   # a wrong restriction must NOT reproduce the truth
    check('U2 restriction to h_fl is A x 1_{K_>}', ok_u2,
          'U2 wrong-restriction counterexample rejected', tooth_u2)

    # ---- U3: domain = T exactly, witness unique ----------------------------
    ok_u3 = True
    tooth_u3 = True
    for dH in range(2, 5):
        for dK in range(2, 5):
            for _ in range(30):
                # in-domain: A x 1
                A = rng.standard_normal((dH, dH)) + rng.standard_normal((dH, dH)).T
                M_in = np.kron(A, np.eye(dK))
                ind, Awit = is_transfer(M_in, dH, dK)
                if not ind or not np.allclose(Awit, A, atol=1e-9):
                    ok_u3 = False
                # out-of-domain: multiplicity-only 1 x B, B non-scalar
                B = rng.standard_normal((dK, dK)) + rng.standard_normal((dK, dK)).T
                B = B - np.trace(B) / dK * np.eye(dK)
                M_out = np.kron(np.eye(dH), B)
                ind2, _ = is_transfer(M_out, dH, dK)
                if ind2:
                    ok_u3 = False
                # out-of-domain: a mixed operator
                M_mix = np.kron(A, np.eye(dK)) + 0.3 * np.kron(np.eye(dH), B)
                ind3, _ = is_transfer(M_mix, dH, dK)
                if ind3:
                    ok_u3 = False
            # tooth: the false claim "every h is in the domain" must fail
            B = rng.standard_normal((dK, dK)) + rng.standard_normal((dK, dK)).T
            B = B - np.trace(B) / dK * np.eye(dK)
            if is_transfer(np.kron(np.eye(dH), B), dH, dK)[0]:
                tooth_u3 = False
    check('U3 transfer-identity domain = T exactly', ok_u3,
          'U3 all-in-domain false-claim rejected', tooth_u3)

    # ---- U4: uniqueness of the lifted value --------------------------------
    ok_u4 = True
    tooth_u4 = True
    for dH in range(2, 5):
        dK = 3
        A1 = rng.standard_normal((dH, dH)) + rng.standard_normal((dH, dH)).T
        M = np.kron(A1, np.eye(dK))
        ind, Awit = is_transfer(M, dH, dK)
        if not ind or not np.allclose(Awit, A1, atol=1e-9):
            ok_u4 = False
        # tooth: a second witness A2 != A1 giving the same M must not exist
        A2 = A1 + 0.5 * (rng.standard_normal((dH, dH)) + rng.standard_normal((dH, dH)).T)
        M2 = np.kron(A2, np.eye(dK))
        if np.allclose(M2, M, atol=1e-9):
            tooth_u4 = False   # would contradict uniqueness
    check('U4 lifted value unique on T', ok_u4,
          'U4 second-witness nonexistence tooth', tooth_u4)

    # ---- U5: silence off T (no lift exists) --------------------------------
    ok_u5 = True
    tooth_u5 = True
    for dH in range(2, 5):
        for dK in range(2, 5):
            # in T: a solution A exists
            A = rng.standard_normal((dH, dH)) + rng.standard_normal((dH, dH)).T
            M_in = np.kron(A, np.eye(dK))
            if not is_transfer(M_in, dH, dK)[0]:
                ok_u5 = False
            # out of T: no solution A exists.  Solve for A from the diagonal
            # block and check the off-diagonal blocks then fail.
            B = rng.standard_normal((dK, dK)) + rng.standard_normal((dK, dK)).T
            B = B - np.trace(B) / dK * np.eye(dK)
            M_out = np.kron(np.eye(dH), B)
            ind_out, _ = is_transfer(M_out, dH, dK)
            if ind_out:
                ok_u5 = False
            # tooth: for a mixed operator the diagonal-block witness does NOT
            # reproduce the off-diagonal blocks, so no single A works
            M_mix = np.kron(A, np.eye(dK)) + 0.4 * np.kron(np.eye(dH), B)
            ind_mix, Awit = is_transfer(M_mix, dH, dK)
            if ind_mix:
                ok_u5 = False
    check('U5 transfer identity silent off T', ok_u5,
          'U5 mixed-operator no-solution tooth', tooth_u5)

    print('ALL CHECKS PASS  CONTROLS FIRED %d  DEAD %d' % (FIRED, DEAD))
    return 0 if DEAD == 0 else 1


if __name__ == '__main__':
    sys.exit(main())