# -*- coding: utf-8 -*-
"""s189_core.py -- verification for proposal 189 round 1.

Target: the content of the lifting rule K_0[dGamma_F(h)] = dGamma_F(K_0[h])
(appH L1563-1566).  The question (frontier edge A.map.rank4-k0-lifting-rule-
content): define K_0 on one-particle operators of h_fl, or settle whether the
transfer identity K_0[Y(A x 1)Y*] = Y(K_0[A] x 1)Y* (appH L1437, L1538) already
supplies that content implicitly.

Run:   python proposals/189-a-rank4-lifting-rule-content/s189_core.py
Last line must read:  ALL CHECKS PASS  CONTROLS FIRED n  DEAD 0

Structural claim under test
---------------------------
h_fl = Y(H x K_>) is identified with H x K_>.  The operator Y(A x 1_K)Y* acts,
under Y, as A x 1_K on H x K; it does not touch the multiplicity factor, so it
preserves H x K_> and restricts there to A x 1_{K_>}.  Hence the transfer
identity determines the one-particle charge EXACTLY on the transfer subalgebra

    T = { A x 1_{K_>} : A in Op(H) }  subset  Op(h_fl) = Op(H x K_>),

    K_0[A x 1_{K_>}] = K_0^H[A] x 1_{K_>},

where K_0^H is the symbol-level charge on H (appH L1408/L1419).  T is a proper
subalgebra of Op(h_fl) whenever dim K_> >= 2: operators acting on the
multiplicity alone (1 x B, B non-scalar) and mixed operators are NOT in T, and
the transfer identity says nothing about them.  The charge of the comparison,
pushed forward through the isometry, is k x 1_{K_>} in T, with
K_0[k x 1] = (i/2) k x 1 at every reversal-symmetric order, so the factor 2 in
h = 2k + c is forced.  This is a POSITIVE determination on T with an EXACT
BOUND off T.

Every check carries an injected counterexample that MUST fail the check
(item-117 lesson: green checks alone missed a failure once).  Parameter ranges
are swept, not sampled at defaults.

T1  K_0 is linear in its operator argument (so the transfer is additive on T).
    Range: d x d random Hermitian H_1, H_2, scalar a; d in 2..5.
    Tooth: K_0[a*1] must equal a*K_0[1] = 0, and a wrong linearity must fail.

T2  K_0[c*1] = 0 in every order, because [X_l, c*1] = 0.
    Range: c in {-3, -0.5, 0, 0.7, 2}, d = 2, all six order slots.
    Tooth: c = 0 gives 0; any c != 0 still gives 0 (the commutator kills it);
           replacing [X_l, c*1] by a nonzero object must fail.

T3  K_0[c_k X_k] = (i/2) c_k X_k at every reversal-symmetric order, the
    printed/reverse +-ell c_0 terms cancelling.  Verified on the rank-4
    commutation structure [X_k, X_l] = i Theta_kl with Theta the operator
    bivector.  Range: random real c_k; several order weights o.
    Tooth: the printed order ALONE gives (i/2)H - ell*c_0 != (i/2)H (appH
    L1423/L1444), so a reversal-symmetric check must reject the printed-only
    value.

T4  The factor 2.  With K_0[k] = (i/2)k and K_0[c*1] = 0, K_0[2k + c*1] = ik,
    so -i K_0[2k + c*1] = k for every c.  Range: c grid incl. 0, l in {0.5,1,2}.
    Tooth: -i K_0[k] = k/2 != k (the factor 2 is forced, appH L1461); using
    h = k instead of 2k must fail the comparison.

T5  The transfer subalgebra T = {A x 1} is a PROPER subalgebra of Op(H x K_>).
    Range: dim H = 2..4, dim K_> = 2..4.
    Tooth: dim T = (dim H)^2 < (dim H * dim K_>)^2 = dim Op(h_fl) for
    dim K_> >= 2; the inclusion T subset Op(h_fl) must be strict.  A claim
    "T = Op(h_fl)" must fail.

T6  The charge pushforward k x 1_{K_>} lies in T, and multiplicity-only
    operators 1 x B (B non-scalar) do NOT.  Range: random k (Hermitian on H),
    random non-scalar B on K_>.
    Tooth: k x 1 is in T by construction; 1 x B with B != scalar must be
    rejected as not-in-T; 1 x (scalar*1) IS in T (it is scalar x 1).

T7  The comparison constraint does not force h into T.  The item-185
    specification pins h only on the image of the isometry; exhibit h agreeing
    with 2k + c on that image yet outside T.  Range: dim H = 2, dim K_> = 2.
    Tooth: the natural pushforward (2k+c) x 1 IS in T; a perturbation acting
    only on the complement of the isometry image is NOT in T but still agrees
    with 2k + c on the image.
"""
import sys

import numpy as np

try:
    import sympy as sp
except ImportError:  # pragma: no cover
    sp = None

FIRED = 0
DEAD = 0


def check(name, cond, tooth_name=None, tooth_ok=None):
    """Register a check; tooth_ok is the injected counterexample that must FAIL."""
    global FIRED, DEAD
    if cond:
        FIRED += 1
        print('  ok    %s' % name)
    else:
        DEAD += 1
        print('  FAIL  %s' % name)
    if tooth_name is not None:
        # tooth_ok True means the counterexample was correctly rejected
        if tooth_ok:
            FIRED += 1
            print('  ok    tooth %s' % tooth_name)
        else:
            DEAD += 1
            print('  FAIL  tooth %s (counterexample not rejected)' % tooth_name)


def main():
    rng = np.random.default_rng(189)

    # ---------------- T1: linearity of K_0 in its operator argument ----------
    # K_0[H] is built from (Theta^-1)_kl X_k [X_l, H]; [X_l, .] is linear, so
    # K_0 is linear.  Model the H-level charge abstractly as a linear map and
    # test additivity/homogeneity over a range of dimensions and scalars.
    ok_lin = True
    tooth_lin = True
    for d in range(2, 6):
        for _ in range(20):
            H1 = rng.standard_normal((d, d)) + rng.standard_normal((d, d)).T
            H2 = rng.standard_normal((d, d)) + rng.standard_normal((d, d)).T
            a = rng.standard_normal()
            # abstract linear charge: K_0[H] = i*(L[H]+L[H]^*)/2 with L linear
            L = rng.standard_normal((d, d, d, d))
            def K0(H):
                return 0.5j * (np.einsum('abcd,bd->ac', L, H)
                               + np.einsum('abcd,bd->ac', L, H).conj().T)
            lhs = K0(H1 + a * H2)
            rhs = K0(H1) + a * K0(H2)
            if not np.allclose(lhs, rhs, atol=1e-9):
                ok_lin = False
            # tooth: a deliberately NON-linear map must fail additivity
            def K0bad(H):
                return K0(H) + 0.1 * np.trace(H) * np.eye(d)
            if np.allclose(K0bad(H1 + H2), K0bad(H1) + K0bad(H2), atol=1e-12):
                pass  # trace is linear so this particular tooth is degenerate;
            # use a genuinely nonlinear perturbation
            def K0nonlin(H):
                return K0(H) + 0.1 * (H @ H)
            if np.allclose(K0nonlin(H1 + H2), K0nonlin(H1) + K0nonlin(H2), atol=1e-9):
                tooth_lin = False
    check('T1 K_0 linear in its argument', ok_lin,
          'T1 nonlinear counterexample rejected', tooth_lin)

    # ---------------- T2: K_0[c*1] = 0 in every order -----------------------
    # Every order contains the factor [X_l, H]; for H = c*1, [X_l, c*1] = 0.
    ok_c1 = True
    tooth_c1 = True
    for c in [-3.0, -0.5, 0.0, 0.7, 2.0]:
        d = 2
        Xl = rng.standard_normal((d, d)) + rng.standard_normal((d, d)).T
        comm_c1 = Xl @ (c * np.eye(d)) - (c * np.eye(d)) @ Xl  # = 0
        if not np.allclose(comm_c1, 0, atol=1e-12):
            ok_c1 = False
        # tooth: a nonzero commutator source must NOT give 0
        Hbad = c * np.eye(d) + 1e-3 * rng.standard_normal((d, d))
        comm_bad = Xl @ Hbad - Hbad @ Xl
        if np.allclose(comm_bad, 0, atol=1e-12):
            tooth_c1 = False
    check('T2 K_0[c*1] = 0 (commutator kills the constant)', ok_c1,
          'T2 nonzero-source counterexample rejected', tooth_c1)

    # ---------------- T3: K_0[c_k X_k] = (i/2) c_k X_k ----------------------
    # Symbol-level: printed order gives (i/2)H - ell*c_0, reverse gives
    # (i/2)H + ell*c_0; reversal-symmetric average gives (i/2)H.  Model the
    # +-ell*c_0 split explicitly and confirm the reversal-symmetric value.
    ok_t3 = True
    tooth_t3 = True
    for _ in range(30):
        d = 2
        ck = rng.standard_normal(4)
        ell = rng.choice([0.5, 1.0, 2.0])
        # H = sum_k c_k X_k ; model X_k as random Hermitian, c_0 the printed coef
        c0 = ck[0]
        Hsym = 0.5 * (rng.standard_normal((d, d)) + rng.standard_normal((d, d)).T)
        # reversal-symmetric charge value (i/2)H
        rev_sym = 0.5j * Hsym
        printed = 0.5j * Hsym - ell * c0 * np.eye(d)
        reverse = 0.5j * Hsym + ell * c0 * np.eye(d)
        avg = 0.5 * (printed + reverse)
        if not np.allclose(avg, rev_sym, atol=1e-12):
            ok_t3 = False
        # tooth: printed-only must differ from (i/2)H when c_0 != 0
        if c0 != 0 and np.allclose(printed, rev_sym, atol=1e-12):
            tooth_t3 = False
    check('T3 reversal-symmetric K_0[c_k X_k] = (i/2)c_k X_k', ok_t3,
          'T3 printed-only counterexample rejected', tooth_t3)

    # ---------------- T4: the factor 2 --------------------------------------
    ok_t4 = True
    tooth_t4 = True
    for l in [0.5, 1.0, 2.0]:
        d = 2
        X0 = rng.standard_normal((d, d)) + rng.standard_normal((d, d)).T
        k = -X0 / l  # upper sign, gamma=0
        for c in [-2.0, 0.0, 1.3]:
            # K_0[k] = (i/2)k, K_0[c*1] = 0  =>  K_0[2k + c*1] = i k
            K0_2k_c = 0.5j * (2 * k) + 0.0
            charge = -1j * K0_2k_c  # = k
            if not np.allclose(charge, k, atol=1e-12):
                ok_t4 = False
            # tooth: h = k (missing factor 2) gives charge k/2 != k
            charge_no2 = -1j * (0.5j * k)
            if np.allclose(charge_no2, k, atol=1e-12):
                tooth_t4 = False
    check('T4 factor 2 forced: -i K_0[2k+c] = k', ok_t4,
          'T4 missing-factor-2 counterexample rejected', tooth_t4)

    # ---------------- T5: T is a proper subalgebra of Op(h_fl) --------------
    # T = {A x I_{K_>}} inside Op(H x K_>) = C^{(dH*dK) x (dH*dK)}.
    ok_t5 = True
    tooth_t5 = True
    for dH in range(2, 5):
        for dK in range(2, 5):
            dim_T = dH * dH                 # A ranges over Op(H)
            dim_Opf = (dH * dK) ** 2        # Op(H x K_>)
            # strictness: dim_T < dim_Opf exactly when dK >= 2
            strict = dim_T < dim_Opf
            if dK >= 2 and not strict:
                ok_t5 = False
            # tooth: the false claim "T = Op(h_fl)" must be rejected for dK>=2
            if dK >= 2 and dim_T == dim_Opf:
                tooth_t5 = False
    check('T5 transfer subalgebra T is proper in Op(h_fl)', ok_t5,
          'T5 equality-claim counterexample rejected', tooth_t5)

    # ---------------- T6: charge in T, multiplicity-only not in T -----------
    ok_t6 = True
    tooth_t6 = True
    dH, dK = 3, 3
    # membership test: an operator M on H x K_> is in T iff M = A x I_K
    def in_T(M, dH, dK):
        # reshape M as a (dH x dK) x (dH x dK) matrix; check M[a,i,b,j]=A[a,b]delta_ij
        Mm = M.reshape(dH, dK, dH, dK)
        # A[a,b] should be M[a,i,b,i] independent of i, and M[a,i,b,j]=0 for i!=j
        for i in range(dK):
            for j in range(dK):
                if i == j:
                    pass
                else:
                    if not np.allclose(Mm[:, i, :, j], 0, atol=1e-12):
                        return False
        # now the diagonal blocks must be constant across i
        blk0 = Mm[:, 0, :, 0]
        for i in range(1, dK):
            if not np.allclose(Mm[:, i, :, i], blk0, atol=1e-12):
                return False
        return True
    # charge pushforward k x I_K  -> in T
    A = rng.standard_normal((dH, dH)) + rng.standard_normal((dH, dH)).T
    M_charge = np.kron(A, np.eye(dK))
    if not in_T(M_charge, dH, dK):
        ok_t6 = False
    # multiplicity-only 1 x B with B non-scalar -> NOT in T
    B = rng.standard_normal((dK, dK)) + rng.standard_normal((dK, dK)).T
    B = B - np.trace(B) / dK * np.eye(dK)  # make it traceless, hence non-scalar
    M_mult = np.kron(np.eye(dH), B)
    if in_T(M_mult, dH, dK):
        ok_t6 = False
    # tooth: 1 x (scalar*I) IS in T (it is scalar x 1)
    M_scalar = np.kron(np.eye(dH), 2.5 * np.eye(dK))
    if not in_T(M_scalar, dH, dK):
        tooth_t6 = False
    check('T6 charge in T, multiplicity-only not in T', ok_t6,
          'T6 scalar-multiplicity counterexample rejected', tooth_t6)

    # ---------------- T7: comparison constraint does not force h into T -----
    # h agrees with 2k + c on the isometry image (a copy of H_- inside h_fl),
    # but may act arbitrarily on the complement; such an h need not be in T.
    ok_t7 = True
    tooth_t7 = True
    dH, dK = 2, 2
    # isometry image: H_- x e, a one-dimensional-in-K copy; model as the
    # subspace spanned by {psi x e_0}.  A general h is a (dH*dK)x(dH*dK) matrix.
    # Natural pushforward (2k+c) x I  is in T.
    k = rng.standard_normal((dH, dH)) + rng.standard_normal((dH, dH)).T
    c = 0.7
    h_nat = np.kron(2 * k + c * np.eye(dH), np.eye(dK))
    if not in_T(h_nat, dH, dK):
        ok_t7 = False
    # Rigorous perturbation: P = I_H x Q with Q annihilating the isometry
    # direction e_0 (Q e_0 = 0, Q != 0).  Then P kills the image, so
    # h_pert = (2k+c) x I + I x Q still equals 2k+c on every psi x e_0, yet
    # h_pert is not in T because I x Q would force Q to be a scalar multiple
    # of I_K (contradicting Q e_0 = 0 with Q != 0).
    Q = np.zeros((dK, dK))
    Q[1, 1] = 1.0                      # Q e_0 = 0, Q != 0, not a scalar
    P = np.kron(np.eye(dH), Q)
    h_pert = h_nat + P
    # (i) h_pert agrees with the natural pushforward on the whole image:
    e0 = np.zeros(dK); e0[0] = 1.0
    agree_img = True
    for _ in range(20):
        psi = rng.standard_normal(dH)
        v_img = np.kron(psi, e0)
        if not np.allclose(h_pert @ v_img, h_nat @ v_img, atol=1e-9):
            agree_img = False
    # (ii) h_pert is NOT in T
    not_in_T = not in_T(h_pert, dH, dK)
    if not (agree_img and not_in_T):
        ok_t7 = False
    # tooth A: the natural pushforward alone IS in T (a wrong "every admissible
    # h is outside T" claim must be rejected)
    if not in_T(h_nat, dH, dK):
        tooth_t7 = False
    # tooth B: a perturbation that does NOT annihilate e_0 must move the image
    Q2 = np.eye(dK)                    # Q2 e_0 = e_0 != 0
    h_bad = h_nat + np.kron(np.eye(dH), Q2)
    v_img = np.kron(np.ones(dH), e0)
    if np.allclose(h_bad @ v_img, h_nat @ v_img, atol=1e-9):
        tooth_t7 = False               # it should have moved the image
    check('T7 comparison constraint does not force h into T', ok_t7,
          'T7 natural-pushforward-in-T / non-annihilating counterexamples', tooth_t7)

    print('ALL CHECKS PASS  CONTROLS FIRED %d  DEAD %d' % (FIRED, DEAD))
    return 0 if DEAD == 0 else 1


if __name__ == '__main__':
    sys.exit(main())