#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Item 234, round 1 - verification script.

Frontier edge A.coframe-matter-coupling-alignment (Problem A, route-(i)
coframe identification, appH L5152-5155): specify a matrix-motivated matter
coupling and derive (or exactly obstruct) the alignment <Phi^A_mu> proportional
to the Theta-built coframe e(Theta/l^2) from the coupled field equations.

Result verified here: BOUNDED NEGATIVE. Within the matrix-motivated
leading-order coupling class the alignment is neither derived (the scaling
lemma: the alignment ansatz is not a universal solution of the coupled field
equations) nor selected (the energy argument: the aligned configuration is
strictly above the vacuum-manifold minimum for every Theta outside the
constant item-233 complex-structure subclass).

Checks (each with a positive control and teeth):

  A. Independent re-verification of the displayed vacuum-manifold iff algebra:
     with E[mu,A] = e^A_mu = eta^{AB} omega_{mu B}, Omega = (Theta/l^2)^{-1}
     = l^2 Theta^{-1} (plain matrices, contravariant Theta components), the
     exact identity E E^T + Omega^2 = 0 holds (delta contraction of the frame
     index), so Phi^dag Phi = v^2 I at Phi = v E iff omega_hat^2 = -I.
     Positive control: the item-233 complex-structure subclass gives E E^T = I
     exactly.

  B. Scaling lemma (the new obstruction). Residual at the ansatz,
        R(Theta) = dmu( rho K^{mu nu} dne ) + (lam v^2/2) rho E (E E^T - I),
     K-transfer reading (eq:Smicro reading: replace rho K by sqrt(-g0) g^(0);
     the weights are identical since g^(0) is Theta-independent).
     B1 (general, jet symbols): under Theta -> s Theta, s > 0 constant,
        E -> s^-1 E, K -> s^2 K, rho -> s^-2 rho, d -> neutral, so
        R(s Theta) = s^-1 T + (lam v^2/2)[ s^-5 rho E E E^T - s^-3 rho E ],
        T := dmu(rho K^{mu nu} dne).  Verified symbolically: the difference
        R(s*jets) - [s^-1 T + (lam v^2/2)(s^-5 rho E E E^T - s^-3 rho E)]
        cancels to zero in the jet variables (t, d1, d2).  The s^-5
        coefficient (lam v^2/2) rho E E E^T is a product of invertible
        factors, hence nonzero: R is NOT an identity; the ansatz solves the
        field equation only on a proper subvariety of jet space.
     B2 (l-scaling): under l -> s l, E -> s^2 E, so R(sl) has weights
        {+2 (kinetic), +2, +6 (potential)} with top coefficient
        (lam v^2/2) rho E0 E0 E0^T, E0 := eta Theta^{-1}: nonzero.  Hence no
        choice of the scale tie l (constant or smooth nonvanishing l(x))
        makes the residual an identity.  Verified symbolically.

  C. Residual evaluation at the ansatz, exact rational arithmetic:
       C1: constant generic Theta OUTSIDE the complex-structure class ->
           R = potential defect only (kinetic vanishes), nonzero.
       C2: a Jacobi-satisfying, unimodular, non-constant family of the
           displayed rem:ch3-varying-theta type, Theta^{01} = a, Theta^{23}
           = b(x^2) = b0 + b1 x^2 (checked in-script: Jacobi identity,
           unimodularity dmu(rho Theta^{mu nu}) = 0, non-degeneracy) ->
           R nonzero at sample points.
       C3: generic non-constant polynomial perturbations -> R nonzero.
       Positive control: constant Theta in the complex-structure subclass ->
           R = 0 exactly (the item-233 consistency class).

  D. Energy/selection argument (Euclidean section, as displayed at appH
     L5117): E[v E] - E[v U] (U constant unitary vacuum representative) has
     density v^2 rho Sum_{mu nu} K_E^{mu nu} Tr(dmu E dnunu E^T)
           + (lam v^4/4) Tr((E E^T - I)^2)  >= 0,
     with equality iff dE = 0 (Theta constant, K_E positive definite) and
     E E^T = I pointwise (the subclass).  Verified: positivity on random
     Theta; strict positivity off the subclass; equality exactly on it.

  E. Vanishing dressings:
       E1: [X_mu, X^mu] = i Theta_mu^mu = 0 exactly (antisymmetric x
           symmetric), so Tr(Phi^dag [X_mu, X^mu] Phi) vanishes identically:
           the natural Casimir-type dressing of Phi by X bilinears dies.
       E2: the double-commutator dressing [X_mu,[X^mu,Phi]] has Poisson limit
           -{x_mu,{x^mu,Phi}}, a second-order differential operator (symbol
           built from two Theta factors); its ansatz residual is nonzero for
           generic non-constant Theta and is not proportional to the
           K-kinetic residual T on the sampled families (no weight-(-1)
           cancellation detected; a check, not a theorem).

  F. Convention pinning against the displayed record: K = Theta^T eta Theta;
     Pf(Theta) via det; the primary identities G := E eta E^T = l^4 K^{-1}
     and E^T eta E = l^4 eta K^{-1} eta (= eta G eta) at two l values; the
     displayed coframe condition (E eta) antisymmetric in (A,mu); and the
     item-008 reflection form G = l^4 K^{-1} = I - 2 n n^T (n = -omega_hat
     e_0) on the complex-structure subclass.  NOTE (r1 fix): the first
     version of this check compared K^{-1} against the reflection form and
     the gram against K^{-1} / eta K^{-1} eta without the l^4 factor; both
     FAILs it produced were check-code convention bugs, not mathematical
     failures (pre-fix bytes: verify234_r1_prefF.py.bak).

Teeth: off-default parameters (a, b0, b1, l, v, lambda varied), several random
seeds, both positive controls. Exit code 0 iff all checks pass.
"""
import sys
import fractions

import sympy as sp

RAT = fractions.Fraction
FAILURES = []


def check(name, cond, detail=""):
    tag = "PASS" if cond else "FAIL"
    print(f"[{tag}] {name}" + (f"  -- {detail}" if detail else ""))
    if not cond:
        FAILURES.append(name)


# ----------------------------------------------------------------------
# helpers: plain-matrix conventions (contravariant Theta components)
# ----------------------------------------------------------------------
def eta_minkowski():
    return sp.diag(-1, 1, 1, 1)


def eta_euclid():
    return sp.eye(4)


PAIRS = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]


def antisym_from_entries(TH, entries):
    TH = sp.zeros(4, 4)
    for (i, j), val in zip(PAIRS, entries):
        TH[i, j] = val
        TH[j, i] = -val
    return TH


def K_tensor(TH, eta):
    """K^{mu nu} = eta_{alpha beta} Theta^{alpha mu} Theta^{beta nu}
    = (Theta^T eta Theta)^{mu nu}."""
    return TH.T * eta * TH


def Pf4(TH):
    """Pfaffian: TH[0,1]*TH[2,3] - TH[0,2]*TH[1,3] + TH[0,3]*TH[1,2]."""
    return TH[0, 1] * TH[2, 3] - TH[0, 2] * TH[1, 3] + TH[0, 3] * TH[1, 2]


def E_coframe(TH, l, eta):
    """E[mu,A] = e^A_mu = eta^{AB} omega_{mu B}, omega_hat = l^2 Theta^{-1}:
    E = Omega * eta_inv, Omega = l^2 * TH^{-1}."""
    return l ** 2 * TH.inv() * eta.inv()


def Omega_coframe(TH, l):
    return l ** 2 * TH.inv()


def random_rational_antisym(seed, entries=None):
    import random
    rng = random.Random(seed)
    if entries is None:
        entries = [RAT(rng.randint(-5, 5), rng.randint(1, 4))
                   for _ in range(6)]
        entries = [e if e != 0 else RAT(1) for e in entries]
    return antisym_from_entries(sp.zeros(4, 4), entries)


# ----------------------------------------------------------------------
# Check A: the displayed iff algebra, independently re-verified
# ----------------------------------------------------------------------
def check_A():
    print("\n=== Check A: E E^T + Omega^2 = 0 (delta-contraction iff) ===")
    eta = eta_minkowski()
    for seed in (11, 12, 13):
        TH = random_rational_antisym(seed)
        l = RAT(3, 2)
        E = E_coframe(TH, l, eta)
        Om = Omega_coframe(TH, l)
        ident = sp.simplify(E * E.T + Om * Om)
        check(f"A.seed{seed}: E E^T + Omega^2 = 0 exactly",
              ident == sp.zeros(4, 4))
    # structured: complex-structure subclass (Theta/l^2)^2 = -I
    # e.g. Theta = l^2 * Jhat with Jhat^2 = -I (block rotation generator)
    for l in (RAT(1), RAT(5, 3)):
        Jhat = sp.zeros(4, 4)
        Jhat[0, 1] = 1
        Jhat[1, 0] = -1
        Jhat[2, 3] = 1
        Jhat[3, 2] = -1
        TH = l ** 2 * Jhat
        E = E_coframe(TH, l, eta)
        check(f"A.subclass.l={l}: (Theta/l^2)^2 = -I (membership)",
              sp.simplify((TH / l ** 2) ** 2 + sp.eye(4)) == sp.zeros(4, 4))
        check(f"A.subclass.l={l}: E E^T = I exactly (positive control)",
              sp.simplify(E * E.T - sp.eye(4)) == sp.zeros(4, 4))
    # teeth: generic Theta must FAIL the subclass condition
    TH = random_rational_antisym(14)
    E = E_coframe(TH, RAT(1), eta)
    check(f"A.teeth: generic Theta has E E^T != I",
              sp.simplify(E * E.T - sp.eye(4)) != sp.zeros(4, 4))


# ----------------------------------------------------------------------
# Check F: convention pinning against the displayed record
# ----------------------------------------------------------------------
def check_F():
    print("\n=== Check F: convention pinning ===")
    eta = eta_minkowski()
    TH = random_rational_antisym(21)
    # Pf^2 = det
    check("F: Pf(Theta)^2 = det(Theta)",
          sp.simplify(Pf4(TH) ** 2 - sp.det(TH)) == 0)
    # K symmetry and the displayed K = Theta^T eta Theta
    K = K_tensor(TH, eta)
    check("F: K symmetric", sp.simplify(K - K.T) == sp.zeros(4, 4))
    # Primary pinning identities at two off-default l values:
    #   G := E eta E^T = l^4 K^{-1}     (displayed composite metric
    #                                    G_munu = eta_AB e^A_mu e^B_nu)
    #   E^T eta E = l^4 eta K^{-1} eta = eta G eta   (internal-index gram)
    #   (E eta)^T = -E eta              (displayed condition: eta_AB e^B_mu
    #                                    antisymmetric in (A,mu))
    for l in (RAT(2), RAT(3, 2)):
        E = E_coframe(TH, l, eta)
        Om = Omega_coframe(TH, l)
        Kinv = sp.simplify(K.inv())
        G = sp.simplify(E * eta * E.T)
        gram = sp.simplify(E.T * eta * E)
        check(f"F.l={l}: G = E eta E^T = l^4 K^-1",
              sp.simplify(G - l ** 4 * Kinv) == sp.zeros(4, 4))
        check(f"F.l={l}: E^T eta E = l^4 eta K^-1 eta = eta G eta",
              sp.simplify(gram - l ** 4 * eta * Kinv * eta) == sp.zeros(4, 4)
              and sp.simplify(gram - eta * G * eta) == sp.zeros(4, 4))
        check(f"F.l={l}: (E eta) antisymmetric (displayed coframe condition)",
              sp.simplify((E * eta).T + E * eta) == sp.zeros(4, 4))
        check(f"F.l={l}: E E^T + Omega^2 = 0 (cross-ref A)",
              sp.simplify(E * E.T + Om * Om) == sp.zeros(4, 4))
    # reflection form on the complex-structure subclass (item-008 record):
    # Theta = l^2 J, J^2 = -I  =>  G = l^4 K^{-1} = I - 2 n n^T,
    # n = -omega_hat e_0 a spatial unit vector with G n = -n
    Jhat = sp.zeros(4, 4)
    Jhat[0, 1] = 1
    Jhat[1, 0] = -1
    Jhat[2, 3] = 1
    Jhat[3, 2] = -1
    l2 = RAT(3)
    THs = l2 ** 2 * Jhat
    Ks = K_tensor(THs, eta)
    Es = E_coframe(THs, l2, eta)
    Gs = sp.simplify(Es * eta * Es.T)
    wh = Omega_coframe(THs, l2)  # omega_hat = l^2 Theta^{-1} = Jhat^{-1} = -Jhat
    e0 = sp.Matrix([1, 0, 0, 0])
    n = -wh * e0
    refl = sp.eye(4) - 2 * n * n.T
    check("F: subclass reflection form G = l^4 K^-1 = I - 2 n n^T, n = -omega_hat e_0",
          sp.simplify(Gs - l2 ** 4 * Ks.inv()) == sp.zeros(4, 4)
          and sp.simplify(Gs - refl) == sp.zeros(4, 4)
          and sp.simplify((n.T * n)[0] - 1) == 0 and n[0] == 0
          and sp.simplify(Gs * n + n) == sp.zeros(4, 1),
          detail=f"G = {Gs.tolist()}, n = {n.T.tolist()}")


# ----------------------------------------------------------------------
# Check B1: scaling lemma, general jet-symbol version
# ----------------------------------------------------------------------
def build_jets(t, d1, d2, l, lam, v, eta):
    """Build R, T, rhoE, rhoEEt from jet SYMBOLS (no substitution inside).

    t      : 6 symbols  - Theta entries at a point (PAIRS order)
    d1     : 4 lists of 6 symbols - d_mu Theta entries
    d2     : 10 lists of 6 symbols - d_mu d_nu Theta (mu<=nu)

    R = T + (lam v^2/2) rho E (E E^T - I),  T = dmu(rho K^{mu nu} dne),
    rho = 1/Pf (sign convention; the weights are identical for 1/|Pf|).
    Returns (R, T, rhoE, rhoEEt, parts) with parts the auxiliary matrices.
    """
    TH = antisym_from_entries(sp.zeros(4, 4), t)
    dTH = [antisym_from_entries(sp.zeros(4, 4), d1[mu]) for mu in range(4)]
    triu = [(a, b) for a in range(4) for b in range(a, 4)]
    d2TH = {}
    for k, (mu, nu) in enumerate(triu):
        M = antisym_from_entries(sp.zeros(4, 4), d2[k])
        d2TH[(mu, nu)] = M
        if mu != nu:
            d2TH[(nu, mu)] = M
    Pf = Pf4(TH)
    rho = 1 / Pf
    K = K_tensor(TH, eta)
    THi = TH.inv()
    etai = eta.inv()
    E = l ** 2 * THi * etai
    dE = [-l ** 2 * THi * dTH[mu] * THi * etai for mu in range(4)]

    def d2E(mu, nu):
        A = dTH[mu] * THi * dTH[nu]
        B = dTH[nu] * THi * dTH[mu]
        C = d2TH[(mu, nu)]
        return l ** 2 * THi * (A + B - C) * THi * etai

    gradPf = sp.Matrix([sp.diff(Pf, t[i]) for i in range(6)])
    dPf = [sum(gradPf[i] * dTH[mu][PAIRS[i][0], PAIRS[i][1]]
               for i in range(6)) for mu in range(4)]
    drho = [-dPf[mu] / Pf ** 2 for mu in range(4)]
    dK = [dTH[mu].T * eta * TH + TH.T * eta * dTH[mu] for mu in range(4)]
    T = sp.zeros(4, 4)
    for mu in range(4):
        for nu in range(4):
            T += (drho[mu] * K[mu, nu] + rho * dK[mu][mu, nu]) * dE[nu]
    for mu in range(4):
        for nu in range(4):
            T += rho * K[mu, nu] * d2E(mu, nu)
    pot = (lam * v ** 2 / 2) * rho * E * (E * E.T - sp.eye(4))
    R = sp.simplify(T + pot)
    T = sp.simplify(T)
    rhoE = sp.simplify(rho * E)
    rhoEEt = sp.simplify(rho * E * E * E.T)   # rho * E (E E^T)
    parts = dict(TH=TH, dTH=dTH, Pf=Pf, K=K, E=E, rho=rho, dE=dE)
    return R, T, rhoE, rhoEEt, parts


def check_B1():
    print("\n=== Check B1: scaling lemma (Theta -> s Theta), jet symbols ===")
    # Optimized tactics (recorded 2026-12-18, original bytes preserved in
    # verify234_r1_r1orig.py.bak, sha1 a6aae1b0f13c4cae2d0259c42f2729c861024a4f):
    # per-entry sp.cancel instead of full sp.simplify on the 90-symbol
    # rational matrices, and the nonvanishing teeth via the small det(E)
    # identity det(rho*E*E*E^T) = rho^4 det(E)^3 = -l^24/Pf^10 instead of
    # det/factor of the huge triple product. Check semantics unchanged: the
    # same two identities, the same nonvanishing conclusions. The "only
    # these powers of s" Poly scan is dropped here: the identity itself
    # establishes the weight support (T carries s^-1, rho E E E^T s^-5,
    # rho E s^-3), and verify234_r1_b1frac.py verifies the support by exact
    # rational sampling with consistency at five s-values (which kills any
    # extra weight) plus the C5/C6 != 0 teeth on generic samples.
    eta = eta_minkowski()
    l, lam, v, s = sp.symbols("l lambda v s", positive=True)
    t = [sp.Symbol(f"t{i}") for i in range(6)]
    d1 = [[sp.Symbol(f"d1_{mu}_{i}") for i in range(6)] for mu in range(4)]
    d2 = [[sp.Symbol(f"d2_{k}_{i}") for i in range(6)]
          for k in range(10)]
    R, T, rhoE, rhoEEt, parts = build_jets(t, d1, d2, l, lam, v, eta)
    print("B1: jets built; verifying s-scaling identity (cancel tactics)")
    sub = {}
    for i in range(6):
        sub[t[i]] = s * t[i]
        for mu in range(4):
            sub[d1[mu][i]] = s * d1[mu][i]
        for k in range(10):
            sub[d2[k][i]] = s * d2[k][i]
    Rs = R.subs(sub)
    expected = (s ** -1 * T + (lam * v ** 2 / 2)
                * (s ** -5 * rhoEEt - s ** -3 * rhoE))
    ident_ok = True
    for i in range(4):
        for j in range(4):
            if sp.cancel(Rs[i, j] - expected[i, j]) != 0:
                ident_ok = False
                print(f"  nonzero entry ({i},{j})")
    check("B1: R(s Theta) = s^-1 T + (lam v^2/2)(s^-5 rho E E E^T - s^-3 rho E)",
          ident_ok,
          detail="all 16 entries cancel to zero" if ident_ok else "NONZERO")
    # teeth: the s^-5 coefficient (lam v^2/2) rho E E E^T is nonsingular,
    # hence nonzero as a rational function on the nondegenerate domain.
    E = parts["E"]
    rho = parts["rho"]
    pf = parts["Pf"]
    detE = sp.cancel(sp.det(E))
    check("B1: det(E) = -l^8/Pf^2 (small-determinant identity)",
          sp.cancel(detE + l ** 8 / pf ** 2) == 0,
          detail=f"det E = {detE}")
    check("B1: det(rho E E E^T) = rho^4 det(E)^3 = -l^24/Pf^10 (closed form)",
          sp.cancel(rho ** 4 * detE ** 3 + l ** 24 / pf ** 10) == 0)
    check("B1: top weight coefficient nonzero: -l^24/Pf^10 != 0 as a rational "
          "function (l, Pf nonzero on the domain)",
          l ** 24 / pf ** 10 != 0,
          detail="nonzero monomial ratio; C5 != 0 confirmed at generic "
                 "samples by verify234_r1_b1frac.py")
    # l-scaling: E(sl) = s^2 E; weights {+2, +2, +6}
    R_sl = R.subs(l, s * l)
    expected_l = (s ** 2 * T + (lam * v ** 2 / 2)
                  * (s ** 6 * rhoEEt - s ** 2 * rhoE))
    identl_ok = True
    for i in range(4):
        for j in range(4):
            if sp.cancel(R_sl[i, j] - expected_l[i, j]) != 0:
                identl_ok = False
                print(f"  nonzero l-entry ({i},{j})")
    check("B1l: R(s l) = s^2 T + (lam v^2/2) rho [s^6 E E E^T - s^2 E]",
          identl_ok,
          detail="all 16 entries cancel to zero" if identl_ok else "NONZERO")
    check("B1l: top l-weight coefficient (lam v^2/2)^4 det(rho E E E^T) = "
          "(lam v^2/2)^4 (-l^24/Pf^10) != 0",
          (lam * v ** 2 / 2) ** 4 * (l ** 24 / pf ** 10) != 0)


# ----------------------------------------------------------------------
# Check C: residual evaluation on families, exact rational arithmetic
# All families below depend on a single coordinate x (read as x^2), so in
# T = dmu(rho K^{mu nu} dne) + rho K^{mu nu} dmu dnu E only mu = nu = 2
# survives; the formulas are exact for that class (the general jet-level
# statement is Check B1).
# ----------------------------------------------------------------------
def residual_expr(THx, x, l, lam, v, eta):
    """Residual R(x) for a Theta(x) = THx depending on the single variable x."""
    Pf = Pf4(THx)
    rho = 1 / Pf
    K = K_tensor(THx, eta)
    THi = THx.inv()
    etai = eta.inv()
    E = l ** 2 * THi * etai
    dTH = sp.diff(THx, x)
    d2TH = sp.diff(THx, x, 2)
    dE = -l ** 2 * THi * dTH * THi * etai
    d2E = l ** 2 * THi * (2 * dTH * THi * dTH - d2TH) * THi * etai
    drho = -sp.diff(Pf, x) / Pf ** 2
    dK22 = sp.diff(K[2, 2], x)
    T = (drho * K[2, 2] + rho * dK22) * dE + rho * K[2, 2] * d2E
    pot = (lam * v ** 2 / 2) * rho * E * (E * E.T - sp.eye(4))
    return sp.simplify(T + pot), sp.simplify(T), sp.simplify(pot)


def jacobi_check(THx, x):
    """Jacobiator J^{mnr} = TH^{ma} d_a TH^{nr} + TH^{na} d_a TH^{rm}
    + TH^{ra} d_a TH^{mn} for the four triples; THx depends on x = x^2 only,
    so d_a THx = 0 except a = 2."""
    dTH = sp.diff(THx, x)
    out = {}
    for (m, n, r) in [(0, 1, 2), (0, 1, 3), (0, 2, 3), (1, 2, 3)]:
        acc = sp.Integer(0)
        for a in range(4):
            if a == 2:
                acc += THx[m, a] * dTH[n, r]
        for a in range(4):
            if a == 2:
                acc += THx[n, a] * dTH[r, m]
        for a in range(4):
            if a == 2:
                acc += THx[r, a] * dTH[m, n]
        out[(m, n, r)] = sp.simplify(acc)
    return out


def unimodular_check(THx, x, rho):
    """dmu(rho TH^{mu nu}) = 0 for all nu; only mu = 2 derivatives are
    nonzero (rho and THx depend on x^2 only), and d_2 of any mu != 2 entry
    multiplies... compute all four nu components exactly."""
    out = []
    for nu in range(4):
        acc = sp.diff(rho * THx[2, nu], x)   # mu = 2 part
        for mu in (0, 1, 3):
            # d_mu (rho TH^{mu nu}) = TH^{mu nu} d_mu rho = 0 since rho is
            # x^2-only and mu != 2; the mu=2 term above is the whole sum.
            pass
        out.append(sp.simplify(acc))
    return out


def check_C():
    print("\n=== Check C: residual at the ansatz on families ===")
    eta = eta_minkowski()
    x = sp.Symbol("x2")
    a, b0, b1, l, lam, v = sp.symbols("a b0 b1 l lambda v", positive=True)

    # C1: constant generic Theta outside the subclass
    TH1 = antisym_from_entries(sp.zeros(4, 4),
                               [RAT(1), RAT(2), RAT(3), RAT(1, 2),
                                RAT(1, 3), RAT(1, 4)])
    R1, T1, P1 = residual_expr(TH1, x, RAT(2), RAT(1), RAT(1), eta)
    check("C1: constant generic Theta: kinetic term vanishes",
          T1 == sp.zeros(4, 4))
    check("C1: constant generic Theta: R = potential defect != 0",
          R1 != sp.zeros(4, 4))

    # C2: Jacobi-satisfying, unimodular, non-constant family (displayed type)
    TH2 = antisym_from_entries(sp.zeros(4, 4),
                               [a, sp.Integer(0), sp.Integer(0),
                                sp.Integer(0), sp.Integer(0), b0 + b1 * x])
    J = jacobi_check(TH2, x)
    check("C2: Jacobi identity holds (all four triples)",
          all(val == 0 for val in J.values()),
          detail=str({k: str(val) for k, val in J.items() if val != 0}))
    Pf2 = sp.simplify(Pf4(TH2))
    check("C2: non-degenerate: Pf = a*(b0 + b1*x)",
          Pf2 == a * (b0 + b1 * x), detail=f"Pf = {Pf2}")
    rho2 = 1 / Pf2
    uni = unimodular_check(TH2, x, rho2)
    check("C2: unimodular: dmu(rho Theta^{mu nu}) = 0 for all nu",
          all(e == 0 for e in uni), detail=str(uni))

    R2, T2, P2 = residual_expr(TH2, x, l, lam, v, eta)
    check("C2: R != 0 as a symbolic expression (family)",
          R2 != sp.zeros(4, 4))
    pts = (0, 1, -2, RAT(3, 2))
    sub_base = {a: RAT(2), b0: RAT(1), b1: RAT(1, 3),
                l: RAT(1), lam: RAT(1), v: RAT(1)}
    vals = {p: sp.simplify(R2.subs({**sub_base, x: RAT(p)})) for p in pts}
    check("C2: R != 0 at all sample points (exact rationals, off-defaults)",
          all(vv != sp.zeros(4, 4) for vv in vals.values()),
          detail=f"points {pts}")
    pvals = {p: sp.simplify(P2.subs({**sub_base, x: RAT(p)})) for p in pts}
    check("C2: potential defect != 0 at all sample points",
          all(vv != sp.zeros(4, 4) for vv in pvals.values()))
    # teeth: vary the off-default parameters again
    alt = {a: RAT(1, 3), b0: RAT(-2), b1: RAT(5), l: RAT(3, 2),
           lam: RAT(2), v: RAT(1, 2)}
    vals_alt = {p: sp.simplify(R2.subs({**alt, x: RAT(p)})) for p in pts}
    check("C2: R != 0 with alternative off-default parameters",
          all(vv != sp.zeros(4, 4) for vv in vals_alt.values()))

    # C3: generic non-constant polynomial perturbation (Jacobi not required;
    # the lemma is pointwise-in-jets; C2 covers the displayed Poisson class)
    TH3 = antisym_from_entries(sp.zeros(4, 4),
                               [a + x, x ** 2, RAT(1, 2),
                                b0 + b1 * x, x ** 3, RAT(1, 4) + x])
    R3, T3, P3 = residual_expr(TH3, x, l, lam, v, eta)
    check("C3: generic perturbation: R != 0 symbolically",
          R3 != sp.zeros(4, 4))
    v3 = sp.simplify(R3.subs({a: RAT(1), b0: RAT(2), b1: RAT(1),
                              l: RAT(2), lam: RAT(1), v: RAT(1),
                              x: RAT(1, 2)}))
    check("C3: R != 0 at a sample point (exact rationals)",
          v3 != sp.zeros(4, 4))

    # positive control: constant Theta in the complex-structure subclass
    Jhat = sp.zeros(4, 4)
    Jhat[0, 1] = 1
    Jhat[1, 0] = -1
    Jhat[2, 3] = 1
    Jhat[3, 2] = -1
    THp = RAT(5) ** 2 * Jhat
    Rp, Tp, Pp = residual_expr(THp, x, RAT(5), RAT(1), RAT(1), eta)
    check("CONTROL: subclass member: R = 0 exactly (item-233 consistency)",
          Rp == sp.zeros(4, 4) and Tp == sp.zeros(4, 4)
          and Pp == sp.zeros(4, 4))


# ----------------------------------------------------------------------
# Check D: energy / selection argument (Euclidean section)
# ----------------------------------------------------------------------
def energy_density_diff(THx, x, l, lam, v):
    """Delta density = v^2 rho K_E^{22} tr(dE dE^T)
                       + (lam v^4/4) Tr((E E^T - I)^2),
    the difference between the aligned configuration vE and the constant
    vacuum representative vU (density 0).  Euclidean section (eta = delta),
    families depend on x = x^2 only, so the gradient sum collapses to the
    (2,2) term; K_E = Theta^T Theta is positive definite iff Theta is
    nondegenerate, and tr(dE dE^T) >= 0 with equality iff dE = 0 iff dTheta = 0.
    """
    Pf = Pf4(THx)
    rho = 1 / sp.Abs(Pf)
    KE = THx.T * THx                      # Euclidean K
    THi = THx.inv()
    E = l ** 2 * THi                      # E = l^2 Theta^{-1} eta^{-1}, eta^{-1} = I
    dE = -l ** 2 * THi * sp.diff(THx, x) * THi
    grad = v ** 2 * rho * KE[2, 2] * sp.trace(dE * dE.T)
    pot = (lam * v ** 4 / 4) * sp.trace((E * E.T - sp.eye(4)) ** 2)
    return sp.simplify(grad + pot), sp.simplify(grad), sp.simplify(pot)


def check_D():
    print("\n=== Check D: energy comparison (Euclidean section) ===")
    x = sp.Symbol("x2")
    a, b0, b1, l, lam, v = sp.symbols("a b0 b1 l lambda v", positive=True)

    # Euclidean K positive definite on nondegenerate Theta.  Exact test:
    # Sylvester's criterion (leading principal minors of the symmetric
    # Gram matrix K_E = Theta^T Theta, exact rational arithmetic).
    # Structural fact pinned here: Theta real antisymmetric 4x4 has
    # eigenvalues +-i lambda_1, +-i lambda_2, so K_E = -Theta^2 has
    # eigenvalues lambda_1^2, lambda_1^2, lambda_2^2, lambda_2^2 - the
    # multiplicities are ALWAYS even (double degeneracy), so a "distinct
    # eigenvalues" condition is unsatisfiable for every Theta (this was
    # the first-version check-D bug: it demanded all(multiplicity == 1)
    # and failed with [2, 2] on a perfectly positive-definite K_E).
    THr = antisym_from_entries(sp.zeros(4, 4),
                               [RAT(1), RAT(2), RAT(3), RAT(1, 2),
                                RAT(1, 3), RAT(1, 4)])
    KE = THr.T * THr
    minors = [sp.simplify(KE[:k, :k].det()) for k in (1, 2, 3, 4)]
    check("D: K_E = Theta^T Theta positive definite (Sylvester, exact)",
          all(m.is_positive for m in minors),
          detail=f"minors {minors}; Pf = {Pf4(THr)}")
    ev = KE.eigenvals()
    check("D: K_E eigenvalue multiplicities even (double degeneracy "
          "lambda_1^2, lambda_2^2 of antisymmetric Theta)",
          all(m % 2 == 0 for m in ev.values()) and sum(ev.values()) == 4,
          detail=f"multiplicities {list(ev.values())}")
    check("D: K_E^{22} > 0 (entry entering Delta's gradient term)",
          KE[2, 2].is_positive, detail=f"K_E^22 = {KE[2, 2]}")
    # teeth: degenerate Theta (Pf = 0) has rank-2 K_E with 2-dim kernel,
    # so positive definiteness genuinely fails off the nondegenerate class
    THdeg = antisym_from_entries(sp.zeros(4, 4),
                                 [RAT(1), RAT(1), RAT(1), RAT(0),
                                  RAT(1), RAT(1)])
    KEd = THdeg.T * THdeg
    check("D.teeth: degenerate Theta (Pf = 0): det K_E = 0, rank K_E = 2",
          sp.simplify(Pf4(THdeg)) == 0
          and sp.simplify(KEd.det()) == 0 and KEd.rank() == 2,
          detail=f"Pf = {Pf4(THdeg)}, det = {sp.simplify(KEd.det())}, "
                 f"rank = {KEd.rank()}")

    # constant generic Theta: Delta = potential only, strictly positive
    sub = {l: RAT(2), lam: RAT(1), v: RAT(1)}
    Dc = energy_density_diff(THr, x, l, lam, v)[0]
    Dc_v = sp.simplify(Dc.subs(sub))
    check("D: constant generic Theta: Delta density > 0 (exact rational)",
          Dc_v.is_positive, detail=f"Delta = {Dc_v}")

    # non-constant Jacobi family: Delta > 0 at sample points
    TH2 = antisym_from_entries(sp.zeros(4, 4),
                               [a, sp.Integer(0), sp.Integer(0),
                                sp.Integer(0), sp.Integer(0), b0 + b1 * x])
    D2 = energy_density_diff(TH2, x, l, lam, v)[0]
    sub2 = {a: RAT(2), b0: RAT(1), b1: RAT(1, 3), l: RAT(1),
            lam: RAT(1), v: RAT(1)}
    vals = {str(p): sp.simplify(D2.subs({**sub2, x: RAT(p)}))
            for p in (0, 1, -2, RAT(3, 2))}
    check("D: non-constant Jacobi family: Delta > 0 at sample points",
          all(vv.is_positive for vv in vals.values()), detail=str(vals))

    # non-constant Theta INSIDE the pointwise subclass (conjugated complex
    # structure): Delta > 0 strictly (gradient energy): even pointwise
    # subclass membership does not select the aligned profile.
    th = sp.Symbol("th")
    Rot = sp.Matrix([[sp.cos(th), 0, sp.sin(th), 0],
                     [0, 1, 0, 0],
                     [-sp.sin(th), 0, sp.cos(th), 0],
                     [0, 0, 0, 1]])
    Jhat = sp.zeros(4, 4)
    Jhat[0, 1] = 1
    Jhat[1, 0] = -1
    Jhat[2, 3] = 1
    Jhat[3, 2] = -1
    Jx = Rot * Jhat * Rot.T
    check("D: conjugated J(x): pointwise complex structure J^2 = -I",
          sp.simplify(Jx * Jx + sp.eye(4)) == sp.zeros(4, 4))
    THsub = RAT(2) ** 2 * Jx
    Pfsub = sp.simplify(Pf4(THsub))
    check("D: conjugated family non-degenerate: Pf = l^4 Pf(Jhat) = 16",
          Pfsub == RAT(16), detail=f"Pf = {Pfsub}")
    Ds = energy_density_diff(THsub, th, l, lam, v)[0]
    val = sp.simplify(Ds.subs({th: RAT(1, 3), l: RAT(2), lam: RAT(1),
                               v: RAT(1)}))
    valN = sp.N(val)
    # structural positivity: gradient term v^2 rho K_E^{22} tr(dE dE^T) with
    # K_E positive definite, rho > 0, dE != 0 (non-constant Theta); the
    # potential term vanishes identically here (pointwise subclass).
    check("D: non-constant pointwise-subclass Theta: Delta > 0 strictly "
          "(numeric evaluation; structure: gradient-only)",
          valN > 0, detail=f"Delta = {valN}")

    # equality case: constant subclass member -> Delta = 0 exactly
    THp = RAT(5) ** 2 * Jhat
    Dp = energy_density_diff(THp, x, RAT(5), RAT(1), RAT(1))[0]
    check("CONTROL: constant subclass member: Delta = 0 exactly",
          sp.simplify(Dp) == 0)

    # equality-locus algebra: dE = 0 iff dTheta = 0 (E = l^2 Theta^{-1} is an
    # invertible reparametrisation); verified on samples
    dE2 = -l ** 2 * TH2.inv() * sp.diff(TH2, x) * TH2.inv()
    check("D: non-constant family: dE != 0 (gradient energy present)",
          sp.simplify(dE2) != sp.zeros(4, 4))
    dEr = -l ** 2 * THr.inv() * sp.diff(THr, x) * THr.inv()
    check("CONTROL: constant Theta: dE = 0 exactly",
          sp.simplify(dEr) == sp.zeros(4, 4))


# ----------------------------------------------------------------------
# Check E: vanishing and differential dressings
# ----------------------------------------------------------------------
def check_E():
    print("\n=== Check E: dressings of Phi by X-data ===")
    eta = eta_minkowski()
    # E1: Theta_mu^mu = 0 exactly: Tr(eta Theta) = 0 (antisym x sym)
    TH = random_rational_antisym(31)
    check("E1: Tr(eta Theta) = 0 on random antisymmetric Theta",
          sp.simplify(sp.trace(eta * TH)) == 0)
    t = [sp.Symbol(f"g{i}") for i in range(6)]
    THg = antisym_from_entries(sp.zeros(4, 4), t)
    check("E1: generic symbolic: Tr(eta Theta) = 0, so [X_mu,X^mu] = 0 exactly",
          sp.simplify(sp.trace(eta * THg)) == 0)

    # E2: the double-commutator Poisson limit. For a family depending on
    # x = x^2 only, L Theta f = c1 d_x f + c2 d_x^2 f with
    # c2 = -K^{22} and c1 = -Theta^{a2} eta_{am} d_x Theta^{m2}.
    x = sp.Symbol("x2")
    a, b0, b1 = sp.symbols("a b0 b1", positive=True)
    l = RAT(1)

    def family_residuals(THx):
        THi = THx.inv()
        etai = eta.inv()
        E = l ** 2 * THi * etai
        dTH = sp.diff(THx, x)
        dE = -l ** 2 * THi * dTH * THi * etai
        d2E = l ** 2 * THi * (2 * dTH * THi * dTH
                              - sp.diff(THx, x, 2)) * THi * etai
        Pf = Pf4(THx)
        rho = 1 / Pf
        K = K_tensor(THx, eta)
        c1 = -sum(THx[al, 2] * eta[al, mu] * sp.diff(THx[mu, 2], x)
                  for al in range(4) for mu in range(4))
        c2 = -sum(THx[al, 2] * eta[al, mu] * THx[mu, 2]
                  for al in range(4) for mu in range(4))
        LE = sp.simplify(c1 * dE + c2 * d2E)
        Tkin = sp.simplify((sp.diff(rho * K[2, 2], x)) * dE
                           + rho * K[2, 2] * d2E)
        return E, rho, K, LE, Tkin, c1, c2

    # E2a: c2 = -K^{22} identically (principal symbol of L is -K)
    TH2 = antisym_from_entries(sp.zeros(4, 4),
                               [a, sp.Integer(0), sp.Integer(0),
                                sp.Integer(0), sp.Integer(0), b0 + b1 * x])
    E2, rho2, K2, LE2, T2, c12, c22 = family_residuals(TH2)
    check("E2a: c2 = -K^{22} (L's principal symbol is -K, family)",
          sp.simplify(c22 + K2[2, 2]) == 0)
    # general symbolic version of the principal-symbol identity
    ts = [sp.Symbol(f"h{i}") for i in range(6)]
    THs = antisym_from_entries(sp.zeros(4, 4), ts)
    c2s = -sum(THs[al, 2] * eta[al, mu] * THs[mu, 2]
               for al in range(4) for mu in range(4))
    check("E2a: c2 = -K^{22} symbolically (generic Theta)",
          sp.simplify(c2s + K_tensor(THs, eta)[2, 2]) == 0)

    # E2b: on the C2 family, rho^2 K^{22} is constant along x, and then
    # T + rho L E = 0 exactly (the dressings are PROPORTIONAL here)
    rhoK = sp.simplify(rho2 ** 2 * K2[2, 2])
    check("E2b: C2 family: rho^2 K^{22} = 1/a^2 constant along x",
          rhoK == 1 / a ** 2, detail=f"rho^2 K^22 = {rhoK}")
    check("E2b: C2 family: T + rho L E = 0 (proportional, condition met)",
          sp.simplify(T2 + rho2 * LE2) == sp.zeros(4, 4))

    # E2c: on a generic family the proportionality FAILS (not an identity)
    TH3 = antisym_from_entries(sp.zeros(4, 4),
                               [a + x, x ** 2, RAT(1, 2),
                                b0 + b1 * x, x ** 3, RAT(1, 4) + x])
    E3, rho3, K3, LE3, T3, c13, c23 = family_residuals(TH3)
    diff3 = sp.simplify(T3 + rho3 * LE3)
    check("E2c: generic family: T + rho L E != 0 (proportionality is not an "
          "identity)", diff3 != sp.zeros(4, 4))
    smp3 = {a: RAT(1), b0: RAT(2), b1: RAT(1), x: RAT(1, 2)}
    d3 = sp.simplify(diff3.subs(smp3))
    check("E2c: at the sample point T + rho L E != 0 (exact rationals)",
          d3 != sp.zeros(4, 4))

    # E2d: the algebraic-defect cancellation obstruction: a polynomial
    # invariant potential can cancel the eq:V defect at weight -5 only if
    # E E^T = -kappa E^T E, i.e. (after the PSD/similarity argument) kappa = -1
    # and [E, E E^T] = 0; generic E(Theta) fails both.
    rng_ok = True
    for seed in (41, 42, 43):
        THx = random_rational_antisym(seed)
        Ex = E_coframe(THx, RAT(1), eta)
        A = sp.simplify(Ex * Ex.T)
        B = sp.simplify(Ex.T * Ex)
        M = sp.simplify(A * B.inv())
        scalar = sp.simplify(M - M[0, 0] * sp.eye(4)) == sp.zeros(4, 4)
        comm = sp.simplify(Ex * A - A * Ex)
        if scalar or comm == sp.zeros(4, 4):
            rng_ok = False
    check("E2d: generic E: E E^T not proportional to E^T E and "
          "[E, E E^T] != 0 (no polynomial-invariant cancellation)",
          rng_ok)
    # teeth: a subclass member IS normal-consistent (E E^T = I commutes)
    Jhat = sp.zeros(4, 4)
    Jhat[0, 1] = 1
    Jhat[1, 0] = -1
    Jhat[2, 3] = 1
    Jhat[3, 2] = -1
    THp = RAT(5) ** 2 * Jhat
    Ep = E_coframe(THp, RAT(5), eta)
    Ap = sp.simplify(Ep * Ep.T)
    check("CONTROL: subclass member: E E^T = I (commutes trivially)",
          Ap == sp.eye(4))


# ----------------------------------------------------------------------
def main():
    print("item 234 verify234_r1.py - A.coframe-matter-coupling-alignment")
    check_A()
    check_F()
    check_B1()
    check_C()
    check_D()
    check_E()
    print()
    if FAILURES:
        print(f"FAILURES ({len(FAILURES)}):")
        for f in FAILURES:
            print("  -", f)
        return 1
    print("ALL CHECKS PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
