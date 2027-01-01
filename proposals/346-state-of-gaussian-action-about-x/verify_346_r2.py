# verify_346_r1.py  --  proposal 346-state-of-gaussian-action-about-x, round 1
#
# Target: the state of the Gaussian action about the dressed coordinates X of the
# constant-theta0 Darboux class -- the kernel Q_X -- the STATE clause of
# route-(b) sub-problem 1 of Problem A (avenue 1 of the five ranked avenues in
# the 345 gatekeeper review; frontier edge A.beyond-first-order-algebra-all-orders,
# chain 4, rank_post345 1).
#
# INDEPENDENT machine check of the formal state data of the Gaussian action about
# X, in the Weyl symbol calculus of the constant block x (the calculus of the
# corpus kernel record L2451 / L2577-2584), for the class: Euclidean section,
# constant nondegenerate theta_0, diagonal weights w (w=delta for the explicit
# data), gauge term about X with weights w and xi=1 (the record's convention),
# fluctuations phi represented as symbols, and the dressed coordinates
#     X^mu = x^mu + eps*theta_0^{mu alpha} A_alpha ,   sigma^l = y^l + eps a^l ,
#     a^l = theta_0^{l alpha} A_alpha  (A_alpha a polynomial 1-form).
#
# Checks (each with a positive control that must FIRE):
#   T0  star-product self-test: [y^mu,f]_* = i (theta_0 d f)^mu exactly (corpus
#       L3713); [y^l,y^k]_* = i theta_0^{lk}; [f,g]_* antisymmetric and O(theta).
#   T1  exact reduction (R1): the gauge-fixed Gaussian operator about X, built from
#       the corpus S_2 record (L1359-1363, middle term explicit) plus the gauge-term
#       Hessian (G^*G a)_k = [X_k, sum_l w_l[X_l,a_l]], equals the reduced operator
#         P_X a_k = sum_l w_l ([X_l,[X_l,a_k]] - 2 [[X_l,X_k],a_l]) ;
#       the cancelling sign is identified and the wrong sign must fail; the trace
#       cyclicity mechanism Tr([X_k,a_k][X_l,a_l]) = -Tr(a_k[X_k,[X_l,a_l]]) is
#       verified on random Hermitian matrices, with a wrong-sign control.
#   T2  eps-polynomial structure (R2): P_X = P_0 + eps P_1 + eps^2 P_2 EXACTLY
#       (P_3+ = 0); the commutator-defect decomposition
#         c^{lk} = [sigma^l,sigma^k]_* - i theta_0^{lk}
#               = i eps (z^{lk}-z^{kl}) + eps^2 [a^l,a^k]_* ,  z^{lk}=(theta_0 d a^k)^l ;
#       the sandwich identity z^{lk}-z^{kl} = (theta_0^T F theta_0)^{lk}, F = dA
#       (the field-strength potential of the O(eps) operator); the explicit P_1 and
#       P_2 formulas.  Teeth: wrong orientation / dropped potential must fail.
#   T3  plane-wave data + state recursion (R3): ad_{y^l} e^{ik.y} = p_l e^{ik.y},
#       p = -theta_0 k (corpus L2580-2584); P_0 e^{ik.y} = L(k) e^{ik.y},
#       L(k) = sum_l p_l^2 = k^T K_w k, K_w = theta_0^T theta_0; and the state
#       recursion Q_n = -Q_0(P_1 Q_{n-1} + P_2 Q_{n-2}), Q_0 = P_0^{-1}, makes
#       every eps^n coefficient (n=0..4) of P_X Q_X - 1 vanish (concrete matrices).
#   T4  covariance (R4): P_{UXU^*}(U phi U^*) = U (P_X phi) U^* for random Hermitian
#       X_k and random orthogonal U (finite matrices, exact, NO Darboux assumption);
#       an un-conjugated c must fail.
#   T5  gauge-variation / off-shell identity (R5): for the corpus operator D of S_2
#       and the gauge direction (T_X u)_l = [X_l,u],
#         (D T_X u)_k = sum_l w_l ([X_l,[c^{lk},u]] - [c^{lk},[X_l,u]]),
#       c^{lk} = [X_l,X_k] (central part drops), on random Hermitian matrices
#       (fully general, pure Jacobi); the off-shell tooth: c^{lk} vanishes at eps=0
#       (Darboux tuple) and is O(eps) nonzero for a dressed X with F != 0.
#
# Conventions pinned by the corpus (chapters/appH-microscopic-proofs.tex, live pin
# sha1 3254a1a4e25bb9b0fe9a03922bc2403126744d1b / 1,854,298 B / 11,468 CRLF):
#   L1359-1363  S_2 = (1/2g_YM^2) sum_k w_k Tr(a_k (Da)_k),
#               (Da)_k = sum_l w_l([X_l,[X_l,a_k]] - [X_k,[X_l,a_l]] - 2[[X_l,X_k],a_l])
#   L1366       the background gauge term (1/2g^2)||sum_l w_l[X_l,a_l]||^2_HS removes
#               the middle term of D  (record; the sign convention is the record's)
#   L2341       gauge-term cancellation iff h = +-sqrt(xi) w
#   L2451       kernel Q_X of the Gaussian action about X with the gauge term about X,
#               weights w, xi=1;  Q_{UXU^*} = Ad_U Q_X Ad_U^*
#   L2577-2584  G_Y(a) = sum_mu[Y^mu,a^mu]; plane wave e^{ik.y}: ad^x_mu = mult by
#               p_mu = -(theta_0 k)_mu;  D_x = L Pi,  L=|p|^2,  Pi=1-pp^T/|p|^2
#   L2488       K_w = theta_0^T w theta_0,  (theta_0^T w theta_0)^{ab}=theta_0^{ma}w_{mn}theta_0^{nb}
#   L3713       [x^mu,G]_* = i (theta_0 dG)^mu
#   L4152-4164  Missing-step block; route-(b) sub-problem 1 state clause
#
# The overall action sign / kinetic-sign datum (L4185) is the corpus record's and is
# NOT rederived here.  No existence, convergence, positivity or self-adjointness
# claim is made for Q_X or P_X (the 345 formal caveat carries over): all identities
# are formal power-series / operator identities on the polynomial symbol class.
#
# Run from the repository root (isolated mode; sympy only, no repo imports):
#   python -u -I proposals/346-state-of-gaussian-action-about-x/verify_346_r1.py
# Expected: every line PASS, "ALL CHECKS PASS", exit code 0.  (The -u flag streams output;
# the random dressing profiles are capped at degree 2 -- the identities checked are exact
# polynomial identities, independent of degree, and degree 3 makes the D=4 nested
# commutators too slow for the re-run budget.)

import sys
import random
from itertools import product
from sympy import (S, I, Rational, exp, simplify, expand, diff, factorial, symbols,
                   Matrix, zeros, eye)

RNG_SEED = 20261231

RESULTS = []
N = [0]


def check(name, ok):
    N[0] += 1
    RESULTS.append((name, bool(ok)))
    print(("PASS " if ok else "FAIL ") + name)
    return bool(ok)


def tooth(name, fired):
    """Positive control: the mutated/wrong variant must be caught (fired == True)."""
    N[0] += 1
    RESULTS.append((name + " [tooth]", bool(fired)))
    print(("PASS " if fired else "FAIL ") + name + " [tooth]")
    return bool(fired)


# ---------------------------------------------------------------- star calculus

def make_star(theta, D, y):
    """Moyal star product f*g = sum_n (i/2)^n/n! theta^{a1b1}..(d_{a1..an}f)(d_{b1..bn}g).

    The series terminates for polynomial f or g (derivatives of a polynomial of
    degree d vanish for n > d); plane-wave x polynomial is also finite.  Plane-wave
    x plane-wave is NOT used (infinite series).
    """
    def star(f, g, nmax=16):
        result = f * g
        for n in range(1, nmax):
            term = S.Zero
            for idx in product(range(D), repeat=2 * n):
                t = S.One
                for j in range(0, 2 * n, 2):
                    t *= theta[idx[j], idx[j + 1]]
                if t == 0:
                    continue
                df = f
                for a in idx[0::2]:
                    df = diff(df, y[a])
                if df == 0:
                    continue
                dg = g
                for b in idx[1::2]:
                    dg = diff(dg, y[b])
                if dg == 0:
                    continue
                term += t * df * dg
            if term == 0:
                break
            result = expand(result + (I / 2) ** n / factorial(n) * term)
        return expand(result)
    return star


def comm(star, f, g):
    return expand(star(f, g) - star(g, f))


# ---------------------------------------------------------------- witnesses

def witness(D, theta_pairs, name):
    theta = zeros(D, D)
    for (a, b) in theta_pairs:
        theta[a, b] = 1
        theta[b, a] = -1
    y = symbols("y0:%d" % D)
    return dict(name=name, D=D, theta=theta, y=y, star=make_star(theta, D, y))


WITNESSES = [
    witness(2, [(0, 1)], "2D-default-th01"),
    witness(4, [(0, 1), (2, 3)], "4D-default-th01-th23"),
    witness(4, [(0, 3), (1, 2)], "4D-offpairing-th03-th12"),
]


def a_profiles(w, seed_shift=0):
    """A list of dressing profiles a^l = theta^{l alpha} A_alpha (A_alpha polynomial)."""
    D, theta, y = w["D"], w["theta"], w["y"]
    rng = random.Random(RNG_SEED + seed_shift)
    sets = []
    if D == 2:
        sets.append([Rational(1, 2) * y[0] + Rational(1, 3), y[1] - Rational(1, 4)])
        sets.append([y[0] ** 2 + y[1], Rational(1, 3) * y[0] * y[1] + y[0]])
        sets.append([y[0] * y[1] + y[0] ** 2, y[1] ** 2 - Rational(1, 2) * y[0]])
    else:
        sets.append([Rational(1, 2) * y[0], y[1] + Rational(1, 3) * y[2],
                     Rational(1, 5) * y[3], y[0] * y[1]])
        sets.append([y[0] * y[1], y[2] ** 2 + y[0], y[3] - y[1] ** 2,
                     Rational(1, 2) * y[0] * y[2] + y[3]])
        sets.append([y[0] ** 2 + y[2] * y[3], y[1] * y[2] - y[0],
                     Rational(1, 3) * y[3] ** 2, y[1] + y[0] * y[3]])
    # random rational profiles, degree <= 2
    for _ in range(2):
        A = []
        for alpha in range(D):
            poly = S.Zero
            for deg in range(0, 3):
                for idx in product(range(D), repeat=deg):
                    m = S.One
                    for a_i in idx:
                        m *= y[a_i]
                    poly += Rational(rng.randint(-3, 3), rng.randint(1, 4)) * m
            A.append(expand(poly))
        sets.append(A)
    profs = []
    for A in sets:
        a = [expand(sum(theta[l, alpha] * A[alpha] for alpha in range(D))) for l in range(D)]
        profs.append((A, a))
    return profs


def F_of_A(A, y, D):
    """F_{mu nu} = d_mu A_nu - d_nu A_mu (returned as a Matrix for [mu,nu] indexing)."""
    return Matrix(D, D, lambda mu, nu: diff(A[nu], y[mu]) - diff(A[mu], y[nu]))


# =============================================================== T0

def run_T0():
    print("\n== T0 star-product self-test ==")
    for w in WITNESSES:
        D, theta, y, star = w["D"], w["theta"], w["y"], w["star"]
        nm = w["name"]
        f = sum(Rational(1, 2) * y[i] * y[(i + 1) % D] for i in range(D)) + y[0]
        for mu in range(D):
            lhs = comm(star, y[mu], f)
            rhs = I * sum(theta[mu, b] * diff(f, y[b]) for b in range(D))
            check("%s: T0 [y^%d,f]_* = i(theta_0 df)^%d" % (nm, mu, mu),
                  simplify(lhs - rhs) == 0)
        for l in range(D):
            for k in range(l + 1, D):
                check("%s: T0 [y^%d,y^%d]_* = i theta_0^{%d%d}" % (nm, l, k, l, k),
                      simplify(comm(star, y[l], y[k]) - I * theta[l, k]) == 0)
        # tooth: wrong sign of the Poisson identity must fail
        bad = simplify(comm(star, y[0], f) + I * sum(theta[0, b] * diff(f, y[b]) for b in range(D)))
        tooth("%s: T0 wrong-sign [y,f] control" % nm, bad != 0)
        g = y[0] ** 2 + Rational(1, 3) * y[min(1, D - 1)]
        check("%s: T0 [f,g]_* antisymmetric" % nm,
              simplify(comm(star, f, g) + comm(star, g, f)) == 0)
        star0 = make_star(zeros(D, D), D, y)
        check("%s: T0 [f,g]_* = O(theta) (vanishes at theta=0)" % nm,
              simplify(comm(star0, f, g)) == 0)


# =============================================================== T1

def P_corpus(w, X, a, wl):
    """(D a)_k from the corpus S_2 record (middle term explicit)."""
    D, star = w["D"], w["star"]
    out = []
    for k in range(D):
        s = S.Zero
        for l in range(D):
            t1 = wl[l] * comm(star, X[l], comm(star, X[l], a[k]))
            t2 = -wl[l] * comm(star, X[k], comm(star, X[l], a[l]))
            t3 = -2 * wl[l] * comm(star, comm(star, X[l], X[k]), a[l])
            s += t1 + t2 + t3
        out.append(expand(s))
    return out


def P_reduced(w, X, a, wl):
    """Reduced gauge-fixed operator P_X a_k = sum_l w_l([X_l,[X_l,a_k]] - 2[[X_l,X_k],a_l])."""
    D, star = w["D"], w["star"]
    out = []
    for k in range(D):
        s = S.Zero
        for l in range(D):
            s += wl[l] * (comm(star, X[l], comm(star, X[l], a[k]))
                          - 2 * comm(star, comm(star, X[l], X[k]), a[l]))
        out.append(expand(s))
    return out


def gauge_hessian(w, X, a, wl):
    """(G^* G a)_k = [X_k, sum_l w_l [X_l, a_l]]  (removes the middle term)."""
    D, star = w["D"], w["star"]
    out = []
    for k in range(D):
        s = S.Zero
        for l in range(D):
            s += wl[l] * comm(star, X[l], a[l])
        out.append(expand(comm(star, X[k], s)))
    return out


def run_T1():
    print("\n== T1 exact reduction (R1) ==")
    for w in WITNESSES:
        D, theta, y, star = w["D"], w["theta"], w["y"], w["star"]
        nm = w["name"]
        wl = [S.One] * D
        X = [y[l] for l in range(D)]  # constant block (Darboux tuple): c = 0
        if D == 2:
            a = [y[0] ** 2 + Rational(1, 2), y[0] * y[1] - Rational(1, 3)]
        else:
            a = [y[0] * y[1], y[2] ** 2, y[3] - y[0], y[1] + Rational(1, 2)]
        Da = P_corpus(w, X, a, wl)
        Gh = gauge_hessian(w, X, a, wl)
        Red = P_reduced(w, X, a, wl)
        tot = [expand(Da[k] + Gh[k]) for k in range(D)]
        check("%s: T1 D + gauge-Hessian = reduced P_X (w=delta, constant block)" % nm,
              all(simplify(tot[k] - Red[k]) == 0 for k in range(D)))
        tot_bad = [expand(Da[k] - Gh[k]) for k in range(D)]
        tooth("%s: T1 wrong-sign gauge-Hessian control" % nm,
              any(simplify(tot_bad[k] - Red[k]) != 0 for k in range(D)))
        cpart = [comm(star, comm(star, X[l], X[k]), a[l])
                 for l in range(D) for k in range(D)]
        check("%s: T1 Darboux tuple c^{lk}=0 (central commutator drops)" % nm,
              all(simplify(c) == 0 for c in cpart))


def trace_cyclicity_mechanism():
    """Tr([X_k,a_k][X_l,a_l]) = -Tr(a_k[X_k,[X_l,a_l]]) on random Hermitian matrices."""
    print("\n== T1b trace cyclicity mechanism (random Hermitian matrices) ==")
    rng = random.Random(RNG_SEED)
    Nd, D = 3, 4
    ok = True
    for _ in range(8):
        Xs = [(lambda M: (M + M.T) / 2)(Matrix(Nd, Nd, lambda i, j: rng.randint(-3, 3)))
              for _ in range(D)]
        as_ = [(lambda M: (M + M.T) / 2)(Matrix(Nd, Nd, lambda i, j: rng.randint(-3, 3)))
               for _ in range(D)]
        for k in range(D):
            for l in range(D):
                cl = Xs[k] * as_[k] - as_[k] * Xs[k]
                cm = Xs[l] * as_[l] - as_[l] * Xs[l]
                mid = Xs[k] * cm - cm * Xs[k]
                if (cl * cm).trace() - (-(as_[k] * mid).trace()) != 0:
                    ok = False
    check("T1b Tr([X_k,a_k][X_l,a_l]) = -Tr(a_k[X_k,[X_l,a_l]]) (random Hermitian)", ok)
    # tooth: wrong sign must fail
    rng2 = random.Random(RNG_SEED + 1)
    bad_caught = False
    for _ in range(5):
        X = [(lambda M: (M + M.T) / 2)(Matrix(3, 3, lambda i, j: rng2.randint(-3, 3)))]
        a = [(lambda M: (M + M.T) / 2)(Matrix(3, 3, lambda i, j: rng2.randint(-3, 3)))]
        X0, a0 = X[0], a[0]
        cl = X0 * a0 - a0 * X0
        mid = X0 * cl - cl * X0
        lhs = (cl * cl).trace()
        rhs_wrong = (a0 * mid).trace()
        if lhs != rhs_wrong:
            bad_caught = True
    tooth("T1b wrong-sign cyclicity control", bad_caught)


# =============================================================== T2

def run_T2():
    print("\n== T2 eps-polynomial structure (R2) ==")
    for w in WITNESSES:
        D, theta, y, star = w["D"], w["theta"], w["y"], w["star"]
        nm = w["name"]
        eps = symbols("epsilon")
        wl = [S.One] * D
        theta_inv = theta.inv()
        profs = a_profiles(w, seed_shift=0)
        for pi_, (A, a) in enumerate(profs):
            X = [y[l] + eps * a[l] for l in range(D)]
            if D == 2:
                phi = [y[0] + Rational(1, 2) * y[0] * y[1], y[1] ** 2 - Rational(1, 3)]
            else:
                phi = [y[0] * y[1], y[2] + y[0], y[3] ** 2 - Rational(1, 2), y[1] * y[3]]
            PX = P_reduced(w, X, phi, wl)
            P0 = [expand(PX[k].coeff(eps, 0)) for k in range(D)]
            P1 = [expand(PX[k].coeff(eps, 1)) for k in range(D)]
            P2 = [expand(PX[k].coeff(eps, 2)) for k in range(D)]
            P3plus = [expand(sum(PX[k].coeff(eps, n) * eps ** n for n in range(3, 8)))
                      for k in range(D)]
            check("%s: T2 P_X = P_0+eps P_1+eps^2 P_2 (profile %d, P_3+=0)" % (nm, pi_),
                  all(simplify(p) == 0 for p in P3plus))
            # c-decomposition
            ok_c = True
            for l in range(D):
                for k in range(l + 1, D):
                    c_lk = expand(comm(star, X[l], X[k]) - I * theta[l, k])
                    z_lk = sum(theta[l, b] * diff(a[k], y[b]) for b in range(D))
                    z_kl = sum(theta[k, b] * diff(a[l], y[b]) for b in range(D))
                    expected = I * eps * (z_lk - z_kl) + eps ** 2 * comm(star, a[l], a[k])
                    if simplify(c_lk - expected) != 0:
                        ok_c = False
            check("%s: T2 c^{lk} = i eps(z^{lk}-z^{kl}) + eps^2[a^l,a^k]_* (profile %d)"
                  % (nm, pi_), ok_c)
            # sandwich identity
            F = F_of_A(A, y, D)
            ok_sand = True
            for l in range(D):
                for k in range(D):
                    z_lk = sum(theta[l, b] * diff(a[k], y[b]) for b in range(D))
                    z_kl = sum(theta[k, b] * diff(a[l], y[b]) for b in range(D))
                    sand = sum(theta[mu, l] * F[mu, nu] * theta[nu, k]
                               for mu in range(D) for nu in range(D))
                    if simplify((z_lk - z_kl) - sand) != 0:
                        ok_sand = False
            check("%s: T2 sandwich z^{lk}-z^{kl} = (theta_0^T F theta_0)^{lk} (profile %d)"
                  % (nm, pi_), ok_sand)
            # tooth: the wrong orientation (theta_0 F^T theta_0 = -theta_0 F theta_0 by
            # antisymmetry of F) must be detectably different from the correct sandwich
            # whenever F != 0; for F = 0 the two coincide and there is nothing to tooth.
            F_nonzero_t = any(simplify(F[mu, nu]) != 0 for mu in range(D) for nu in range(D))
            if F_nonzero_t:
                caught = False
                for l in range(D):
                    for k in range(D):
                        sand = sum(theta[mu, l] * F[mu, nu] * theta[nu, k]
                                   for mu in range(D) for nu in range(D))
                        sandT = sum(theta[mu, l] * F[nu, mu] * theta[nu, k]
                                    for mu in range(D) for nu in range(D))
                        if simplify(sand - sandT) != 0:
                            caught = True
                tooth("%s: T2 wrong-sandwich-orientation control (profile %d)" % (nm, pi_), caught)
            # explicit P_1
            ok_P1 = True
            for k in range(D):
                manual = S.Zero
                for l in range(D):
                    manual += wl[l] * (comm(star, y[l], comm(star, a[l], phi[k]))
                                       + comm(star, a[l], comm(star, y[l], phi[k])))
                for l in range(D):
                    sand = sum(theta[mu, l] * F[mu, nu] * theta[nu, k]
                               for mu in range(D) for nu in range(D))
                    manual += wl[l] * (-2 * I) * comm(star, sand, phi[l])
                if simplify(P1[k] - manual) != 0:
                    ok_P1 = False
            check("%s: T2 explicit P_1 (cross term + field-strength potential) (profile %d)"
                  % (nm, pi_), ok_P1)
            # explicit P_2
            ok_P2 = True
            for k in range(D):
                manual = S.Zero
                for l in range(D):
                    manual += wl[l] * comm(star, a[l], comm(star, a[l], phi[k]))
                for l in range(D):
                    c2 = comm(star, a[l], a[k])
                    manual += wl[l] * (-2) * comm(star, c2, phi[l])
                if simplify(P2[k] - manual) != 0:
                    ok_P2 = False
            check("%s: T2 explicit P_2 (Laplacian-in-a + [a,a]_* potential) (profile %d)"
                  % (nm, pi_), ok_P2)
            # tooth: dropping the field-strength potential from P_1 must fail when F!=0
            F_nonzero = any(simplify(F[mu, nu]) != 0
                            for mu in range(D) for nu in range(D))
            pot_zero = True
            for k in range(D):
                manual = S.Zero
                for l in range(D):
                    manual += wl[l] * (comm(star, y[l], comm(star, a[l], phi[k]))
                                       + comm(star, a[l], comm(star, y[l], phi[k])))
                if simplify(P1[k] - manual) != 0:
                    pot_zero = False
            if F_nonzero:
                tooth("%s: T2 dropped-potential P_1 control (profile %d)" % (nm, pi_),
                      not pot_zero)


# =============================================================== T3

def run_T3():
    print("\n== T3 plane-wave data + state recursion (R3) ==")
    for w in WITNESSES:
        D, theta, y, star = w["D"], w["theta"], w["y"], w["star"]
        nm = w["name"]
        k = symbols("k0:%d" % D)
        pw = exp(I * sum(k[i] * y[i] for i in range(D)))
        p = [-sum(theta[l, b] * k[b] for b in range(D)) for l in range(D)]
        ok_p = True
        for l in range(D):
            if simplify(comm(star, y[l], pw) - p[l] * pw) != 0:
                ok_p = False
        check("%s: T3 ad_{y^l} e^{ik.y} = p_l e^{ik.y}, p=-theta_0 k" % nm, ok_p)
        Kw = theta.T * theta
        Lk = sum(p[l] ** 2 for l in range(D))
        Kw_form = sum(k[a_] * Kw[a_, b_] * k[b_] for a_ in range(D) for b_ in range(D))
        check("%s: T3 L(k)=sum p_l^2 = k^T K_w k (K_w=theta_0^T theta_0)" % nm,
              simplify(Lk - Kw_form) == 0)
        P0_pw = sum(comm(star, y[l], comm(star, y[l], pw)) for l in range(D))
        check("%s: T3 P_0 e^{ik.y} = L(k) e^{ik.y}" % nm,
              simplify(P0_pw - Lk * pw) == 0)
        # tooth: wrong sign p=+theta_0 k in the commutator must fail
        # wrong-sign variant p_0 -> +S (S = (theta_0 k)_0); residual comm - S*pw = -2S*pw != 0
        bad = simplify(comm(star, y[0], pw) - sum(theta[0, b] * k[b] for b in range(D)) * pw)
        tooth("%s: T3 wrong-sign p control" % nm, bad != 0)

    print("\n== T3b state recursion eps-collection (concrete matrices) ==")
    rng = random.Random(RNG_SEED + 7)
    Nd = 3
    ok_mat = True
    for _ in range(5):
        def rmat(shift=0):
            return Matrix(Nd, Nd, lambda i, j: rng.randint(-5, 5))
        P0m = rmat() * rmat().T + eye(Nd) * 6  # symmetric positive-ish, invertible
        if P0m.det() == 0:
            P0m = P0m + eye(Nd) * 3
        P1m, P2m = rmat(), rmat()
        Q0m = P0m.inv()
        Qm = {0: Q0m}
        for n in range(1, 6):
            Qm[n] = -Q0m * (P1m * Qm[n - 1] + (P2m * Qm[n - 2] if n >= 2 else zeros(Nd, Nd)))
        for n in range(0, 5):
            coef = P0m * Qm[n]
            if n >= 1:
                coef = coef + P1m * Qm[n - 1]
            if n >= 2:
                coef = coef + P2m * Qm[n - 2]
            if n == 0:
                coef = coef - eye(Nd)
            if coef != zeros(Nd, Nd):
                ok_mat = False
    check("T3b state recursion P_X Q_X = 1 + O(eps^5) (concrete matrices)", ok_mat)
    # tooth: a recursion missing the P_2 Q_{n-2} term must fail at eps^2
    rng2 = random.Random(RNG_SEED + 8)
    P0m = Matrix(3, 3, lambda i, j: rng2.randint(-5, 5)) * Matrix(3, 3, lambda i, j: rng2.randint(-5, 5)).T + eye(3) * 6
    if P0m.det() == 0:
        P0m = P0m + eye(3) * 3
    P1m = Matrix(3, 3, lambda i, j: rng2.randint(-5, 5))
    P2m = Matrix(3, 3, lambda i, j: rng2.randint(-5, 5))
    Q0m = P0m.inv()
    Qb = {0: Q0m}
    for n in range(1, 4):
        Qb[n] = -Q0m * (P1m * Qb[n - 1])  # missing P_2 term
    coef2 = P0m * Qb[2] + P1m * Qb[1] + P2m * Qb[0]
    tooth("T3b recursion-without-P2-term control", coef2 != zeros(3, 3))


# =============================================================== T4

def run_T4():
    print("\n== T4 covariance (R4), random Hermitian X, random orthogonal U ==")
    rng = random.Random(RNG_SEED + 11)
    Nd, D = 3, 4
    wl = [S.One] * D

    def rherm():
        M = Matrix(Nd, Nd, lambda i, j: rng.randint(-4, 4))
        return (M + M.T) / 2

    def runitary():
        # product of rational Givens rotations (c^2+s^2=1 via 3-4-5): a concrete
        # rational orthogonal matrix, so U U^T = I holds in exact rational arithmetic
        # and the covariance residual is a concrete zero matrix (no on-manifold caveat).
        U = eye(Nd)
        planes = [(0, 1), (1, 2), (0, 2)]
        rng.shuffle(planes)
        for (i, j) in planes[:2]:
            c, s = Rational(3, 5), Rational(4, 5)
            if rng.random() < 0.5:
                c, s = s, c
            if rng.random() < 0.5:
                s = -s
            G = eye(Nd)
            G[i, i] = c; G[i, j] = s; G[j, i] = -s; G[j, j] = c
            U = U * G
        return U

    def P_apply(X, phi, wl):
        out = []
        for k in range(D):
            s = zeros(Nd, Nd)
            for l in range(D):
                c_lk = X[l] * X[k] - X[k] * X[l]
                s += wl[l] * (X[l] * (X[l] * phi[k] - phi[k] * X[l])
                              - 2 * (c_lk * phi[l] - phi[l] * c_lk))
            out.append(s)
        return out

    ok = True
    for _ in range(6):
        X = [rherm() for _ in range(D)]
        phi = [rherm() for _ in range(D)]
        U = runitary()
        Udag = U.T
        XP = [U * X[l] * Udag for l in range(D)]
        Uphi = [U * phi[k] * Udag for k in range(D)]
        lhs = P_apply(XP, Uphi, wl)
        rhs = [U * s * Udag for s in P_apply(X, phi, wl)]
        for k in range(D):
            if simplify(lhs[k] - rhs[k]) != zeros(Nd, Nd):
                ok = False
    check("T4 P_{UXU^*}(U phi U^*) = U(P_X phi)U^* (random Hermitian X, orthogonal U)", ok)
    # tooth: an un-conjugated c must be detectably wrong (differs for some trial/component)
    any_mismatch = False
    for _ in range(4):
        X = [rherm() for _ in range(D)]
        phi = [rherm() for _ in range(D)]
        U = runitary()
        Udag = U.T
        XP = [U * X[l] * Udag for l in range(D)]
        Uphi = [U * phi[k] * Udag for k in range(D)]
        for k in range(D):
            s_bad = zeros(Nd, Nd)
            for l in range(D):
                c_wrong = X[l] * X[k] - X[k] * X[l]  # NOT conjugated
                s_bad += XP[l] * (XP[l] * Uphi[k] - Uphi[k] * XP[l]) \
                    - 2 * (c_wrong * Uphi[l] - Uphi[l] * c_wrong)
            s_good = zeros(Nd, Nd)
            for l in range(D):
                c_lk = XP[l] * XP[k] - XP[k] * XP[l]
                s_good += XP[l] * (XP[l] * Uphi[k] - Uphi[k] * XP[l]) \
                    - 2 * (c_lk * Uphi[l] - Uphi[l] * c_lk)
            if simplify(s_bad - s_good) != zeros(Nd, Nd):
                any_mismatch = True
    tooth("T4 un-conjugated-c control", any_mismatch)


# =============================================================== T5

def run_T5():
    print("\n== T5 gauge-variation / off-shell identity (R5) ==")
    rng = random.Random(RNG_SEED + 13)
    Nd, D = 3, 4
    wl = [S.One] * D

    def rherm():
        M = Matrix(Nd, Nd, lambda i, j: rng.randint(-4, 4))
        return (M + M.T) / 2

    def D_operator(X, a, wl):
        out = []
        for k in range(D):
            s = zeros(Nd, Nd)
            for l in range(D):
                c1 = X[l] * a[k] - a[k] * X[l]
                t1 = wl[l] * (X[l] * c1 - c1 * X[l])
                c2 = X[l] * a[l] - a[l] * X[l]
                t2 = -wl[l] * (X[k] * c2 - c2 * X[k])
                c_lk = X[l] * X[k] - X[k] * X[l]
                t3 = -2 * wl[l] * (c_lk * a[l] - a[l] * c_lk)
                s += t1 + t2 + t3
            out.append(s)
        return out

    ok = True
    for _ in range(6):
        X = [rherm() for _ in range(D)]
        u = rherm()
        a = [X[l] * u - u * X[l] for l in range(D)]
        Da = D_operator(X, a, wl)
        rhs = []
        for k in range(D):
            s = zeros(Nd, Nd)
            for l in range(D):
                c_lk = X[l] * X[k] - X[k] * X[l]
                t1 = X[l] * (c_lk * u - u * c_lk) - (c_lk * u - u * c_lk) * X[l]
                t2 = -(c_lk * (X[l] * u - u * X[l]) - (X[l] * u - u * X[l]) * c_lk)
                s += wl[l] * (t1 + t2)
            rhs.append(s)
        for k in range(D):
            if simplify(Da[k] - rhs[k]) != zeros(Nd, Nd):
                ok = False
    check("T5 (D T_X u)_k = sum_l w_l([X_l,[c^{lk},u]] - [c^{lk},[X_l,u]]) (random Hermitian)", ok)
    # tooth: a wrong term sign must be detectably wrong (differs for some trial/component)
    any_mismatch = False
    for _ in range(4):
        X = [rherm() for _ in range(D)]
        u = rherm()
        a = [X[l] * u - u * X[l] for l in range(D)]
        Da = D_operator(X, a, wl)
        for k in range(D):
            s_wrong = zeros(Nd, Nd)
            for l in range(D):
                c_lk = X[l] * X[k] - X[k] * X[l]
                t1 = X[l] * (c_lk * u - u * c_lk) - (c_lk * u - u * c_lk) * X[l]
                t2 = (c_lk * (X[l] * u - u * X[l]) - (X[l] * u - u * X[l]) * c_lk)  # wrong sign
                s_wrong += wl[l] * (t1 + t2)
            if simplify(Da[k] - s_wrong) != zeros(Nd, Nd):
                any_mismatch = True
    tooth("T5 wrong-term-sign control", any_mismatch)

    print("\n== T5b off-shell quantification (symbol level) ==")
    for w in WITNESSES:
        Ds, theta, y, star = w["D"], w["theta"], w["y"], w["star"]
        nm = w["name"]
        eps = symbols("epsilon")
        theta_inv = theta.inv()
        profs = a_profiles(w, seed_shift=5)
        for pi_, (A, a) in enumerate(profs):
            X = [y[l] + eps * a[l] for l in range(Ds)]
            ok_zero = True
            c_leading = []
            for l in range(Ds):
                for k in range(Ds):
                    c = expand(comm(star, X[l], X[k]) - I * theta[l, k])
                    if simplify(c.subs(eps, 0)) != 0:
                        ok_zero = False
                    c_leading.append(expand(c.coeff(eps, 1)))
            check("%s: T5b c^{lk}|_{eps=0} = 0 (Darboux tuple, profile %d)" % (nm, pi_), ok_zero)
            F = F_of_A(A, y, Ds)
            F_any = any(simplify(F[mu, nu]) != 0 for mu in range(Ds) for nu in range(Ds))
            c_nonzero = any(simplify(cl) != 0 for cl in c_leading)
            # biconditional consistency check (not a mutation control): the off-shell
            # defect c is O(eps) and nonzero exactly when the field strength F != 0.
            check("%s: T5b off-shell defect c=O(eps) nonzero iff F!=0 (profile %d)" % (nm, pi_),
                  (F_any and c_nonzero) or (not F_any and not c_nonzero))


# =============================================================== main

def main():
    print("verify_346_r1.py -- proposal 346 state of the Gaussian action about X")
    print("sympy", __import__("sympy").__version__)
    run_T0()
    run_T1()
    trace_cyclicity_mechanism()
    run_T2()
    run_T3()
    run_T4()
    run_T5()
    print("\n== summary ==")
    n_pass = sum(1 for _, ok in RESULTS if ok)
    n_fail = sum(1 for _, ok in RESULTS if not ok)
    print("checks: %d total, %d PASS, %d FAIL" % (N[0], n_pass, n_fail))
    for name, ok in RESULTS:
        if not ok:
            print("  FAILED: " + name)
    if n_fail == 0:
        print("ALL CHECKS PASS")
        return 0
    return 1


if __name__ == "__main__":
    sys.exit(main())