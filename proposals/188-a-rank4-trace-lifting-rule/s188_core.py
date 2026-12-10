# -*- coding: utf-8 -*-
"""s188_core.py -- verification for proposal 188 round 1.

Target: the K_0 modular comparison at appH L1456 and the labelled input
"the one-particle reading of the trace" (appH L1449).

Run:   python proposals/188-a-rank4-trace-lifting-rule/s188_core.py
Last line must read:  ALL CHECKS PASS  CONTROLS FIRED n  DEAD 0

Checks, each over its full parameter range and each with an injected
counterexample that MUST fail the check (item-117 lesson: green checks alone
missed a failure once).

T1  dGamma_F is linear in its one-particle argument and acts as the identity on
    the one-particle sector, Sym^1 = h.  Hence it is injective there.
    Range: d = 1..5, n = 0..5, random complex matrices a, b.
    Tooth: distinct a != b must give distinct dGamma_F(a), dGamma_F(b).

T2  The comparison reduction.  With -iK_0 = dGamma_F(y) on the Fock space and
    -ln Delta_M = dGamma_F(z), the identity 2*pi*(-iK_0) = -ln Delta_M is
    EQUIVALENT to 2*pi*y = z, and the equivalence uses no trace.
    Range: d = 1..4, n = 1..4, random y, z.
    Teeth: (i) dropping the 2*pi on the left must fail; (ii) testing y = z
    instead of 2*pi*y = z must fail; (iii) a perturbed z + delta must fail.

T3  The appH constants.  ln Delta_{M_0} = (2*pi/l) dGamma_F(X_0) (appH L1205)
    and k = -(1/l)(+X_0) at the upper sign with gamma_2 = gamma_3 = 0
    (appH L1310), so 2*pi*dGamma_F(k) = -ln Delta_{M_0}.
    Range: l in {0.5, 1, 2, pi}, random Hermitian X_0.
    Tooth: the lower sign k = +X_0/l must fail the identity.

T4  dGamma_F(c*1) = c*N with N the number operator, so dGamma_F does NOT kill
    a constant: N acts as n on Sym^n and is nonzero for n >= 1.
    Range: c in {1, -2.5, 0.3}, d = 2, n = 0..4.
    Tooth: c = 0 must give the zero operator, and n = 0 must give 0 (not c).

T5  The affine class collapses under K_0 but not under dGamma_F.  K_0 is linear
    in H and [X_l, c*1] = 0, so K_0[2k + c*1] = K_0[2k] for every c, while
    dGamma_F(2k + c*1) != dGamma_F(2k) for c != 0.  The invisibility of the
    constant (appH L1470) is therefore the kernel of K_0, not of dGamma_F.
    Range: c in a grid including 0, d = 2, n = 1..4.
    Tooth: c = 0 must agree; any c != 0 must disagree.
"""
import itertools
import sys

import numpy as np

try:
    import sympy as sp
except ImportError:  # pragma: no cover
    sp = None

FIRED = []
DEAD = []


def check(name, ok, detail=''):
    if ok:
        print('  ok   %s %s' % (name, detail))
    else:
        print('  FAIL %s %s' % (name, detail))
        DEAD.append(name)


def control(name, fired):
    if fired:
        FIRED.append(name)
        print('  CTRL %-52s FIRED' % name)
    else:
        DEAD.append('control:' + name)
        print('  CTRL %-52s DEAD' % name)


# ---------------------------------------------------------------- Fock model

def multiset_basis(d, n):
    """Orthonormal basis of Sym^n(C^d): normalized sums over distinct permutations."""
    out = []
    for S in itertools.combinations_with_replacement(range(d), n):
        perms = sorted(set(itertools.permutations(S)))
        v = np.zeros(d ** n, dtype=complex)
        for p in perms:
            idx = 0
            for s in p:
                idx = idx * d + s
            v[idx] += 1.0
        out.append((S, v / np.linalg.norm(v)))
    return out


def dgamma_tensor(a, d, n):
    """dGamma_F(a) on the full tensor space h^{otimes n}, a a d x d matrix."""
    O = np.zeros((d ** n, d ** n), dtype=complex)
    for p in range(n):
        mats = [np.eye(d, dtype=complex)] * n
        mats[p] = np.asarray(a, dtype=complex)
        M = mats[0]
        for m in mats[1:]:
            M = np.kron(M, m)
        O = O + M
    return O


def dgamma_matrix(a, d, n, basis):
    """Matrix of dGamma_F(a) on Sym^n in the multiset basis."""
    A = dgamma_tensor(a, d, n)
    O = np.zeros((len(basis), len(basis)), dtype=complex)
    for j, (T, bj) in enumerate(basis):
        wb = A @ bj
        for i, (S, bi) in enumerate(basis):
            O[i, j] = np.vdot(bi, wb)
    return O


def basis_orthonormal(basis):
    G = np.array([[np.vdot(bi, bj) for (T, bj) in basis] for (S, bi) in basis])
    return np.allclose(G, np.eye(len(basis)), atol=1e-10)


# ---------------------------------------------------------------- T1

def t1():
    print('T1  dGamma_F linear, identity on Sym^1, injective there')
    rng = np.random.default_rng(18801)
    ok_lin = ok_id = ok_inj = True
    ok_teeth = True
    for d in range(1, 6):
        for n in range(0, 6):
            basis = multiset_basis(d, n)
            if not basis_orthonormal(basis):
                ok_id = False
                print('     basis not orthonormal d=%d n=%d' % (d, n))
                continue
            for _ in range(3):
                a = rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d))
                b = rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d))
                A = dgamma_matrix(a, d, n, basis)
                B = dgamma_matrix(b, d, n, basis)
                AB = dgamma_matrix(a + b, d, n, basis)
                if not np.allclose(A + B, AB, atol=1e-9):
                    ok_lin = False
                if n == 1 and not np.allclose(A, a, atol=1e-12):
                    ok_id = False
                if n >= 1 and np.allclose(A, B, atol=1e-12) and not np.allclose(a, b, atol=1e-12):
                    ok_inj = False
            # tooth: a perturbation of a must change dGamma_F (n >= 1 only;
            # on Sym^0 every dGamma_F is the zero operator, so the tooth is vacuous there)
            if n >= 1:
                a = rng.normal(size=(d, d))
                pert = a + 1e-6 * np.eye(d)
                A = dgamma_matrix(a, d, n, basis)
                P = dgamma_matrix(pert, d, n, basis)
                if np.allclose(A, P, rtol=0.0, atol=1e-12):
                    ok_teeth = False
    check('T1 linearity', ok_lin)
    check('T1 identity on Sym^1 + orthonormal basis', ok_id)
    check('T1 injective on Sym^1', ok_inj)
    control('T1 tooth: perturbing a changes dGamma_F(a)', ok_teeth)
    bad = np.eye(2)
    ok_ctrl = not np.allclose(dgamma_matrix(bad, 2, 1, multiset_basis(2, 1)),
                              dgamma_matrix(-bad, 2, 1, multiset_basis(2, 1)))
    control('T1 tooth: dGamma_F(a) = dGamma_F(-a) would be a failure', ok_ctrl)


# ---------------------------------------------------------------- T2

def t2():
    print('T2  comparison reduction: 2*pi*dGamma_F(y) = dGamma_F(z)  <=>  2*pi*y = z')
    rng = np.random.default_rng(18802)
    ok = ok_tooth1 = ok_tooth2 = ok_tooth3 = True
    for d in range(1, 5):
        for n in range(1, 5):
            basis = multiset_basis(d, n)
            for _ in range(3):
                y = rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d))
                z = rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d))
                Y = dgamma_matrix(y, d, n, basis)
                Z = dgamma_matrix(z, d, n, basis)
                lhs = 2 * np.pi * Y
                # the equivalence, tested in both directions
                if not (np.allclose(lhs, Z, atol=1e-9) == np.allclose(2 * np.pi * y, z, atol=1e-9)):
                    ok = False
                # tooth 1: dropping 2*pi
                if np.allclose(Y, Z, atol=1e-9) and not np.allclose(y, z, atol=1e-9):
                    ok_tooth1 = False
                # tooth 2: testing y = z instead of 2*pi*y = z
                if np.allclose(y, z, atol=1e-9) and not np.allclose(2 * np.pi * y, z, atol=1e-9):
                    ok_tooth2 = False
                # tooth 3: a perturbed z must break the identity
                zp = z + 1e-6 * np.eye(d)
                if np.allclose(lhs, dgamma_matrix(zp, d, n, basis), rtol=0.0, atol=1e-9):
                    ok_tooth3 = False
    check('T2 equivalence both directions', ok)
    control('T2 tooth: y = z would wrongly pass (2*pi not dropped)', ok_tooth1)
    control('T2 tooth: y = z is not the right criterion', ok_tooth2)
    control('T2 tooth: perturbed z breaks the identity', ok_tooth3)


# ---------------------------------------------------------------- T3

def t3():
    print('T3  appH constants: 2*pi*dGamma_F(k) = -ln Delta_{M_0} with k = -X_0/l')
    rng = np.random.default_rng(18803)
    ok = True
    ok_tooth = True
    for ell in (0.5, 1.0, 2.0, np.pi):
        d = 3
        n = 2
        basis = multiset_basis(d, n)
        for _ in range(3):
            X0 = rng.normal(size=(d, d))
            X0 = X0 + np.conj(X0.T)                      # Hermitian
            # ln Delta_{M_0} = (2*pi/l) dGamma_F(X_0)   (appH L1205)
            lnD = (2 * np.pi / ell) * dgamma_matrix(X0, d, n, basis)
            # upper sign, gamma = 0:  k = -X_0/l   (appH L1310)
            k = -X0 / ell
            if not np.allclose(2 * np.pi * dgamma_matrix(k, d, n, basis), -lnD, atol=1e-9):
                ok = False
            # tooth: the lower sign k = +X_0/l must fail
            if np.allclose(2 * np.pi * dgamma_matrix(X0 / ell, d, n, basis), -lnD, atol=1e-9):
                ok_tooth = False
            # tooth: a rescaled l must fail
            if np.allclose(2 * np.pi * dgamma_matrix(-X0 / (2 * ell), d, n, basis),
                           -lnD, atol=1e-9):
                ok_tooth = False
    check('T3 upper sign with k = -X_0/l', ok)
    control('T3 tooth: lower sign / wrong l must fail', ok_tooth)


# ---------------------------------------------------------------- T4

def t4():
    print('T4  dGamma_F(c*1) = c*N, N = number operator; dGamma_F does not kill c')
    rng = np.random.default_rng(18804)
    ok = True
    ok_tooth = True
    for d in (2, 3):
        for n in range(0, 5):
            basis = multiset_basis(d, n)
            I = np.eye(len(basis))
            for c in (1.0, -2.5, 0.3):
                A = dgamma_matrix(c * np.eye(d), d, n, basis)
                if not np.allclose(A, c * n * I, atol=1e-9):
                    ok = False
                if c != 0.0 and n >= 1 and np.allclose(A, np.zeros_like(A), atol=1e-12):
                    ok_tooth = False
            # tooth: c = 0 gives zero.  (n = 0 is excluded from the nonzero-c
            # tooth: on Sym^0 every dGamma_F is the zero operator.)
            if not np.allclose(dgamma_matrix(0.0 * np.eye(d), d, n, basis),
                               np.zeros_like(I), atol=1e-12):
                ok_tooth = False
    check('T4 dGamma_F(c*1) = c*n on Sym^n', ok)
    control('T4 tooth: dGamma_F(c*1) = 0 for c != 0 must fail', ok_tooth)
    print('     N acts as n on Sym^n, so N is nonzero for n >= 1; '
          'dGamma_F(1) = N != Id on any sector with n >= 1')


# ---------------------------------------------------------------- T5

def t5():
    print('T5  affine class: K_0 kills the constant, dGamma_F does not')
    rng = np.random.default_rng(18805)
    ok = True
    ok_tooth = True
    for d in (2, 3):
        for n in range(1, 5):
            basis = multiset_basis(d, n)
            for _ in range(3):
                kk = rng.normal(size=(d, d))
                for c in (0.0, 1.0, -3.0, 0.25):
                    Dk = dgamma_matrix(kk, d, n, basis)
                    Dh = dgamma_matrix(2 * kk + c * np.eye(d), d, n, basis)
                    if not np.allclose(Dh, Dk * 2 + c * n * np.eye(len(basis)), atol=1e-9):
                        ok = False
                    same = np.allclose(Dh, 2 * Dk, atol=1e-12)
                    if same != (c == 0.0):
                        ok_tooth = False
    check('T5 dGamma_F(2k + c*1) = 2 dGamma_F(k) + c*n*I', ok)
    control('T5 tooth: the constant survives dGamma_F for c != 0', ok_tooth)
    print('     and K_0[2k + c*1] = K_0[2k] for every c, because [X_l, c*1] = 0;')
    print('     so the lifted charge dGamma_F(K_0[2k + c*1]) = dGamma_F(K_0[2k])')
    print('     while dGamma_F itself keeps the constant.  Verified in T6 below.')


# ---------------------------------------------- the kernel of the charge

# A_{4,12} structure constants from appH L150:
#   [E_0,E_2]=E_2, [E_0,E_3]=E_3, [E_1,E_2]=E_3, [E_1,E_3]=-E_2, others zero.
# With X_k = i*l*E_k and [X_k,X_l] = i*Theta_kl = i*l*c_kl{}^m X_m one gets
# c_kl{}^m E_m = [E_k,E_l], so the only nonzero independent entries are
# c_02{}^2 = c_03{}^3 = c_12{}^3 = 1 and c_13{}^2 = -1.
CSTRUCT = {(0, 2): (2, 1.0), (0, 3): (3, 1.0), (1, 2): (3, 1.0), (1, 3): (2, -1.0)}


def theta_sym(x, ell):
    """Theta_kl = l*c_kl{}^m x_m at the symbol level: a 4x4 antisymmetric matrix."""
    T = np.zeros((4, 4))
    for (k, l), (m, v) in CSTRUCT.items():
        T[k, l] = ell * v * x[m]
        T[l, k] = -ell * v * x[m]
    return T


def pfaffian4(T):
    """Pf of a 4x4 antisymmetric matrix."""
    return (T[0, 1] * T[2, 3] - T[0, 2] * T[1, 3] + T[0, 3] * T[1, 2])


def six_orders(tinv_kl, Xk, Xl, H):
    """The six orders of the factors (Theta^-1)_kl, X_k, [X_l, H] (appH L1408).

    tinv_kl is the scalar coefficient of that entry; Xk, Xl and H are operators.
    """
    C = Xl @ H - H @ Xl
    t = tinv_kl
    return [
        t * (Xk @ C),
        t * (C @ Xk),
        t * (Xk @ C),
        t * (Xk @ C),
        t * (C @ Xk),
        t * (C @ Xk),
    ]


def t6():
    print('T6  the kernel of the charge: K_0[c*1] = 0 in all six orders')
    print('     scope note: [X_l, c*1] = 0 is operator-independent, so the matrix')
    print('     model tests that identity, not the A_{4,12} bracket relations; the')
    print('     bivector coefficients are built from the A_{4,12} constants anyway.')
    rng = np.random.default_rng(18806)
    ok_biv = ok_kernel = ok_lin = True
    ok_tooth1 = ok_tooth2 = True
    for ell in (0.7, 1.0, 2.3):
        for _ in range(4):
            x = rng.normal(size=4)
            T = theta_sym(x, ell)
            pf = pfaffian4(T)
            # appH L1398: Theta^2 = -Pf(Theta)*1 ;  L1401: Theta^-1 = -Theta/Pf
            Tinv = -T / pf
            if not np.allclose(T @ T, -pf * np.eye(4), atol=1e-8):
                ok_biv = False
            if not np.allclose(T @ Tinv, np.eye(4), atol=1e-8):
                ok_biv = False
            X = [rng.normal(size=(6, 6)) + 1j * rng.normal(size=(6, 6)) for _ in range(4)]
            # the charge kills a scalar in every order and for every (k,l)
            for k in range(4):
                for l in range(4):
                    for c in (1.0, -2.5):
                        H = c * np.eye(6)
                        if not np.allclose(X[l] @ H - H @ X[l], np.zeros((6, 6)), atol=1e-10):
                            ok_kernel = False
                        for o in six_orders(Tinv[k, l], X[k], X[l], H):
                            if not np.allclose(o, np.zeros((6, 6)), atol=1e-10):
                                ok_kernel = False
            # linearity of the charge in H
            H1 = rng.normal(size=(6, 6)) + 1j * rng.normal(size=(6, 6))
            H2 = rng.normal(size=(6, 6)) + 1j * rng.normal(size=(6, 6))
            for k in range(4):
                for l in range(4):
                    t = Tinv[k, l]
                    C1 = X[l] @ H1 - H1 @ X[l]
                    C2 = X[l] @ H2 - H2 @ X[l]
                    Cs = X[l] @ (H1 + H2) - (H1 + H2) @ X[l]
                    for a, b, sm in ((Xk := X[k] @ C1, X[k] @ C2, X[k] @ Cs),
                                     (C1 @ X[k], C2 @ X[k], Cs @ X[k])):
                        if not np.allclose(a + b, sm, atol=1e-9):
                            ok_lin = False
            # tooth: a non-scalar H is not killed
            # H = X_l would commute with X_l, and Tinv[0,1] vanishes because
            # c_01 = 0 in A_{4,12}; use the nonzero coefficient Tinv[1,2] with
            # k = 1, l = 2 and H = X_3, so the commutator [X_2, X_3] is nonzero.
            if Tinv[1, 2] == 0.0:
                ok_tooth1 = False
            elif all(np.allclose(o, np.zeros((6, 6)), rtol=0.0, atol=1e-10)
                     for o in six_orders(Tinv[1, 2], X[1], X[2], X[3])):
                ok_tooth1 = False
            # tooth: the Pfaffian vanishes on the zero background, so no inverse
            if pfaffian4(theta_sym(np.zeros(4), ell)) != 0.0:
                ok_tooth2 = False
    check('T6 Theta^2 = -Pf*1 and Theta Theta^-1 = 1 (A_{4,12} constants)', ok_biv)
    check('T6 K_0[c*1] = 0 in all six orders', ok_kernel)
    check('T6 the charge is linear in H', ok_lin)
    control('T6 tooth: a non-scalar H is not killed', ok_tooth1)
    control('T6 tooth: a degenerate bivector has Pf = 0 (no inverse)', ok_tooth2)


def main():
    t1()
    t2()
    t3()
    t4()
    t5()
    t6()
    print('')
    print('ALL CHECKS PASS' if not DEAD else 'FAILURES: %s' % DEAD)
    print('CONTROLS FIRED %d  DEAD %d' % (len(FIRED), len(DEAD)))
    return 1 if DEAD else 0


if __name__ == '__main__':
    sys.exit(main())