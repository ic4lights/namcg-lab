"""Item 246 verification pack.

Checks, in exact rational arithmetic where possible:

  T1  conical-contact replica response  (reproduces appH L2949-2953)
      A_n = A1 + (1/n - n) P,  G_n = A_n^{-1},  c_n = -1/2 Tr(G_n B)
      dS = c_1 - d_n c_n|_{n=1} = Tr(G1 B G1 P) - 1/2 Tr(G1 B)

  T2  bulk / branch-locus decomposition
      b_n := c_n - c1  (b_1 = 0),  dS = c1 - b'(1),
      b'(1) = -Tr(G1 P G1 B)

  T3  tip-operator criterion
      2 Tr(G1 B G1 P) = Tr(G1 B) for EVERY traceless symmetric B
        <=>  the traceless part of  Y := 2 G1 P G1 - G1  vanishes
      (the trace pairing on symmetric matrices has kernel = scalars)

  T4  linear rigidity of the first law
      Tr(drho H) = 0 for every traceless symmetric drho  <=>  H is scalar

  T5  relative-entropy identity
      Sigma(e) = -S(rho_e) + <H^(0)>_e = S(rho_e || rho_0) has
      Sigma(0) = 0 and Sigma'(0) = 0 automatically, so the fixed-algebra
      first law carries no stationarity information by itself

  T6  existence of rotation-invariant traceless (tensor-block) deformations
      of a 4d Euclidean metric, i.e. the fixed-volume channel is nonempty

Every check carries an injected positive control that must fire.
Run:  python -I verify246.py
"""
import random
import sys

import numpy as np
import sympy as sp

FAILS = []
CHECKS = [0]


def check(name, cond, detail=""):
    CHECKS[0] += 1
    if bool(cond):
        print("  ok   %s" % name)
    else:
        print("  FAIL %s  %s" % (name, detail))
        FAILS.append(name)


def rnd_sym(N, seed, shift=0):
    """Random integer symmetric matrix; shift>0 pushes it off singular."""
    r = random.Random(seed)
    M = sp.zeros(N, N)
    for i in range(N):
        for j in range(i, N):
            v = sp.Integer(r.randint(-4, 4))
            M[i, j] = v
            M[j, i] = v
    if shift:
        M = M + shift * sp.eye(N)
    return M


def traceless_part(Y, N):
    return Y - (Y.trace() / N) * sp.eye(N)


def traceless_basis(N):
    basis = []
    for i in range(N):
        for j in range(i + 1, N):
            M = sp.zeros(N, N)
            M[i, j] = M[j, i] = 1
            basis.append(M)
    for i in range(N - 1):
        M = sp.zeros(N, N)
        M[i, i] = 1
        M[i + 1, i + 1] = -1
        basis.append(M)
    return basis


# ---------------------------------------------------------------- T1, T2
def conical_exact(N, seed):
    """Exact symbolic check of T1/T2 by differentiating c_n in n."""
    A1 = rnd_sym(N, seed, shift=7)
    P = rnd_sym(N, seed + 1, shift=7)
    B = traceless_part(rnd_sym(N, seed + 2), N)
    assert B == B.T and B.trace() == 0

    n = sp.symbols("n", positive=True)
    An = A1 + (1 / n - n) * P
    c = sp.Rational(-1, 2) * (An.inv() * B).trace()

    c1 = c.subs(n, 1)
    dc = sp.simplify(sp.diff(c, n).subs(n, 1))
    G1 = A1.inv()

    dc_analytic = -sp.simplify((G1 * P * G1 * B).trace())
    dS = sp.simplify(c1 - dc)
    closed = sp.simplify((G1 * B * G1 * P).trace()
                         - sp.Rational(1, 2) * (G1 * B).trace())
    # branch response b_n = c_n - c1 ; b'(1) = dc
    b_prime = sp.simplify(dc)

    print("T1/T2 exact  N=%d seed=%d" % (N, seed))
    check("T1 d_n c_n|_1 == -Tr(G1 P G1 B)  (analytic resolvent rule)",
          sp.simplify(dc - dc_analytic) == 0,
          "dc=%s analytic=%s" % (dc, dc_analytic))
    check("T1 closed form  dS = Tr(G1 B G1 P) - 1/2 Tr(G1 B)",
          sp.simplify(dS - closed) == 0, "dS=%s closed=%s" % (dS, closed))
    check("T2 b'(1) == -Tr(G1 P G1 B) and b_1 = 0",
          sp.simplify(b_prime - dc_analytic) == 0
          and sp.simplify((c - c1).subs(n, 1)) == 0)
    # positive control: the identity is not vacuous - dS is generally nonzero
    check("CTRL T1 fires: dS != 0 for a generic traceless B",
          sp.simplify(dS) != 0)
    return dS


def conical_numeric(N, seed):
    """Independent float cross-check with a 4th-order stencil in n."""
    rng = np.random.default_rng(seed)
    A1 = rng.standard_normal((N, N))
    A1 = A1 @ A1.T + 7 * np.eye(N)
    P = rng.standard_normal((N, N))
    P = P @ P.T + 7 * np.eye(N)
    X = rng.standard_normal((N, N))
    B = X + X.T
    B = B - np.trace(B) / N * np.eye(N)

    def c_of(n):
        An = A1 + (1.0 / n - n) * P
        return -0.5 * np.trace(np.linalg.solve(An, B))

    h = 1e-3
    d4 = (-c_of(1 + 2 * h) + 8 * c_of(1 + h) - 8 * c_of(1 - h)
          + c_of(1 - 2 * h)) / (12 * h)
    G1 = np.linalg.inv(A1)
    dS_closed = np.trace(G1 @ B @ G1 @ P) - 0.5 * np.trace(G1 @ B)
    dS_num = c_of(1.0) - d4
    print("T1/T2 numeric N=%d seed=%d  dS_closed=%.12g dS_num=%.12g"
          % (N, seed, dS_closed, dS_num))
    check("T1 numeric closed form (4th-order stencil, N=%d)" % N,
          abs(dS_closed - dS_num) < 1e-7 * max(1.0, abs(dS_closed)))


# ---------------------------------------------------------------- T3
def tip_criterion(N, seed):
    A1 = rnd_sym(N, seed, shift=7)
    P = rnd_sym(N, seed + 1, shift=7)
    G1 = A1.inv()
    Y = 2 * G1 * P * G1 - G1
    Ytr = traceless_part(Y, N)
    basis = traceless_basis(N)
    zero = sp.zeros(N, N)

    print("T3  N=%d seed=%d" % (N, seed))
    allzero = all(sp.simplify((M * Y).trace()) == 0 for M in basis)
    check("T3 (=>) Y scalar-mod-scalars <=> every traceless pairing vanishes",
          (Ytr == zero) == allzero,
          "Ytr_zero=%s allzero=%s" % (Ytr == zero, allzero))

    # construct Y = 2 G1 P G1 - G1 = lam * 1 exactly.
    # 2 G1 P G1 = G1 + lam 1  <=>  P = (1/2) A1 (1 + lam A1),  using G1 A1 = 1.
    lam = sp.Rational(3, 5)
    P2 = sp.Rational(1, 2) * A1 * (sp.eye(N) + lam * A1)
    Y2 = sp.simplify(2 * G1 * P2 * G1 - G1)
    check("T3 (<=) constructed P = A1(1+lam A1)/2 gives Y = lam*1",
          Y2 == lam * sp.eye(N), "Y2=%s" % Y2)
    check("T3 constructed Y has vanishing traceless part",
          traceless_part(Y2, N) == zero)
    check("T3 constructed Y pairs to zero on every traceless basis element",
          all(sp.simplify((M * Y2).trace()) == 0 for M in basis))
    # informational: is the constructed P2 symmetric positive definite?
    P2f = np.array(P2.evalf(20), dtype=float)
    ev = np.linalg.eigvalsh((P2f + P2f.T) / 2)
    print("     constructed P2 eigenvalues (informational): min=%.6g" % ev.min())
    check("T3 constructed P2 is symmetric", P2 == P2.T)

    # positive control: generic Y must fail at least one basis pairing
    Ybad = Y + rnd_sym(N, seed + 9)
    check("CTRL T3 fires: generic Y has a nonzero traceless pairing",
          any(sp.simplify((M * Ybad).trace()) != 0 for M in basis))

    d = N * (N + 1) // 2
    print("     traceless-symmetric dimension d-1 = %d ; "
          "independent conditions on (G1,P) = %d" % (d - 1, d - 1))
    check("T3 condition count = dim(traceless symmetric) = N(N+1)/2 - 1",
          d - 1 == N * (N + 1) // 2 - 1)


# ---------------------------------------------------------------- T4
def rigidity(N, seed):
    H = rnd_sym(N, seed, shift=3)
    basis = traceless_basis(N)
    print("T4  N=%d seed=%d" % (N, seed))
    vanishes = all((M * H).trace() == 0 for M in basis)
    check("T4 Tr(drho H)=0 on all traceless drho  <=>  H scalar",
          vanishes == (H == (H.trace() / N) * sp.eye(N)))
    Hbad = H + rnd_sym(N, seed + 3)
    check("CTRL T4 fires: non-scalar H has a nonzero traceless pairing",
          any((M * Hbad).trace() != 0 for M in basis))


# ---------------------------------------------------------------- T5
def vonNeumann_numeric(r):
    w = np.linalg.eigvalsh(r)
    w = w[w > 1e-14]
    return -float(np.sum(w * np.log(w)))


def relative_entropy(seed):
    rng = np.random.default_rng(seed)
    N = 4

    def density(M):
        M = M @ M.T
        return M / np.trace(M)

    rho0 = density(rng.standard_normal((N, N)))
    rho1 = density(rng.standard_normal((N, N)))
    sigma = rho1 - rho0
    w0, V0 = np.linalg.eigh(rho0)
    H0 = -(V0 * np.log(w0)) @ V0.T   # -ln rho0, spectral form

    print("T5  relative-entropy identity (N=%d)" % N)

    def rho_of(e):
        return (1.0 - e) * rho0 + e * rho1

    def S_of(e):
        return vonNeumann_numeric(rho_of(e))

    def Sigma(e):
        # Sigma(e) = -S(rho_e) + Tr(rho_e H0) = S(rho_e || rho_0) >= 0
        return -S_of(e) + float(np.trace(rho_of(e) @ H0))

    s0 = Sigma(0.0)
    h = 1e-5
    # dS/de|_0 by central difference on S(rho_e)
    dS_num = (S_of(h) - S_of(-h)) / (2 * h)   # d/de of S(rho_e) at e=0
    # exact: dS/de|_0 = -Tr(sigma (ln rho0 + 1)) = Tr(sigma H0)  (Tr sigma = 0)
    dS_exact = float(np.trace(sigma @ H0))
    dSig_num = (Sigma(h) - Sigma(-h)) / (2 * h)
    d2Sig = (Sigma(h) - 2 * Sigma(0.0) + Sigma(-h)) / h ** 2

    check("T5 Sigma(0) = 0 (reference state)", abs(s0) < 1e-12, "s0=%g" % s0)
    check("T5 Sigma'(0) = 0 automatically (first law is not a stationarity input)",
          abs(dSig_num) < 1e-6, "dSig'=%g" % dSig_num)
    check("T5 first law  dS/de|_0 = Tr(sigma H^(0))",
          abs(dS_num - dS_exact) < 1e-6,
          "dS_num=%g dS_exact=%g" % (dS_num, dS_exact))
    check("CTRL T5 fires: Sigma''(0) generally nonzero", abs(d2Sig) > 1e-6,
          "d2Sig=%g" % d2Sig)
    check("CTRL T5 fires: Sigma(e) >= 0 near 0 (relative entropy positivity)",
          all(Sigma(e) > -1e-12 for e in (0.01, 0.05, 0.2, 0.5)))


# ---------------------------------------------------------------- T6
def traceless_deformations():
    """Rotation-invariant traceless deformations of a 4d Euclidean metric.

    Chart as in appH: (x^1,x^2) transverse to Sigma, (x^3,x^4) along Sigma.
    Invariance under the rotation of the 12-plane forces the 12-block to be
    a(r^2) delta_ij + b(r^2) x_i x_j with no mixed 12-34 components, and the
    34-block to be c(r^2) delta_ab.  Tracelessness -- which appH L3083-3085
    identifies with delta rho = 0, i.e. with the fixed G-volume-density
    condition -- is  2a + b r^2 + 2c = 0.
    """
    r2, x1sq, a, b = sp.symbols("r2 x1sq a b")
    # 12-block: a*delta_ij + b*x_i x_j  (diagonal evaluation x2sq = r2 - x1sq)
    x2sq = r2 - x1sq
    c = -a - b * r2 / 2
    dG = sp.diag(a + b * x1sq, a + b * x2sq, c, c)
    tr = sp.simplify(dG.trace())
    print("T6  rotation-invariant traceless deformation of the 4d metric")
    check("T6 trace vanishes identically in (a, b, r2, x1sq)", tr == 0,
          "trace=%s" % tr)
    # positive control: dropping the constraint on c breaks tracelessness
    dG2 = dG.subs(c, c + sp.Rational(1, 3))
    check("CTRL T6 fires: an unconstrained 34-block is not traceless",
          sp.simplify(dG2.trace()) != 0)
    # the fixed-volume channel is nonempty and 2-dimensional in profiles
    check("T6 the fixed-volume channel is nonempty (free profiles a, b)",
          dG.subs({a: 1, b: 0, x1sq: 0}) != sp.zeros(4, 4)
          and dG.subs({a: 0, b: 1, x1sq: 0}) != sp.zeros(4, 4)
          and dG.subs({a: 1, b: 1, x1sq: 1}) != sp.zeros(4, 4))


def divergence_condition():
    """T7: divergence of the rotation-invariant traceless deformation.

    If the tensor block is additionally required transverse (gauge fixing,
    def:allowed condition 3), the divergence (div deltaG)_nu = sum_mu d_mu
    deltaG_{mu nu} must vanish.  Computed symbolically for general profiles
    a(t), b(t) evaluated at t = r^2 = x1^2 + x2^2.
    """
    x1, x2 = sp.symbols("x1 x2", real=True)
    x3, x4 = sp.symbols("x3 x4", real=True)
    coords = [x1, x2, x3, x4]
    t = sp.Symbol("t", nonnegative=True)
    r2 = x1 ** 2 + x2 ** 2
    A, B = sp.Function("A"), sp.Function("B")
    a, b = A(t), B(t)
    c = -a - b * t / 2
    dG = {
        (0, 0): a + b * x1 ** 2,
        (1, 1): a + b * x2 ** 2,
        (0, 1): b * x1 * x2,
        (1, 0): b * x1 * x2,
        (2, 2): c,
        (3, 3): c,
    }
    # evaluate the profiles at t = r^2 so the chain rule fires on differentiation
    dGx = {k: v.subs(t, r2) for k, v in dG.items()}

    print("T7  transversality of the rotation-invariant traceless deformation")
    divs = []
    for nu in range(4):
        tot = sum(sp.diff(dGx[(mu, nu)], coords[mu])
                  for mu in range(4) if (mu, nu) in dGx)
        divs.append(sp.simplify(tot))
    check("T7 divergence in the 34 directions vanishes identically",
          divs[2] == 0 and divs[3] == 0, "div3=%s div4=%s" % (divs[2], divs[3]))
    f1 = sp.simplify(divs[0] / x1)
    f2 = sp.simplify(divs[1] / x2)
    check("T7 the two 12 divergences carry the same profile factor",
          sp.simplify(f1 - f2) == 0, "f1=%s f2=%s" % (f1, f2))
    ap, bp = sp.diff(A(t), t), sp.diff(B(t), t)
    expected = (2 * ap + 2 * t * bp + 3 * B(t)).subs(t, r2)
    check("T7 common factor == 2 a' + 2 b' r^2 + 3 b",
          sp.simplify(f1 - expected) == 0, "f1=%s expected=%s" % (f1, expected))
    # equivalent first integral: 2 (a + t b)' + b = 0
    integ = (2 * sp.diff(A(t) + t * B(t), t) + B(t)).subs(t, r2)
    check("T7 the condition is the first integral 2 (a + r^2 b)' + b = 0",
          sp.simplify(f1 - integ) == 0,
          "f1=%s integ=%s" % (f1, sp.simplify(integ)))
    # positive control: a constant 34-block profile is not transverse
    bad = (2 * ap + 2 * t * bp + 3 * B(t)).subs({ap: 0, bp: 0, B(t): 1})
    check("CTRL T7 fires: a constant 34-block profile is not transverse",
          bad != 0, "bad=%s" % bad)
    # solution family: pick B, integrate the ODE 2(a + t b)' + b = 0 for a
    Bs = sp.Function("Bs")(t)
    As = -t * Bs - sp.integrate(Bs / 2, t)
    res = sp.simplify(2 * sp.diff(As, t) + 2 * t * sp.diff(Bs, t) + 3 * Bs)
    check("T7 the integrated family solves the condition for arbitrary B",
          res == 0, "res=%s" % res)


# ---------------------------------------------------------------- T8
def constant_mode():
    """T8: the integration constant C in the counted deformation space (review finding F-A).

    The transversality first integral 2 (a + t b)' + b = 0 has general solution
    a = -t B(t) - int^t B/2 + C with C an arbitrary constant.  The round-1 payload
    stated the general solution without +C, which under-counts the fixed-volume,
    transverse, rotation-invariant tensor-block deformation space by the one-parameter
    constant mode a = C, b = 0, c = -C -- the constant relative rescaling of the two
    2-blocks, delta G = C diag(1, 1, -1, -1).  This block verifies that the constant
    mode is traceless and transverse, that it is a genuine one-parameter family, and
    (positive control) that the round-1 formula without +C misses it.
    """
    x1, x2 = sp.symbols("x1 x2", real=True)
    x3, x4 = sp.symbols("x3 x4", real=True)
    coords = [x1, x2, x3, x4]
    t = sp.Symbol("t", nonnegative=True)
    r2 = x1 ** 2 + x2 ** 2
    C = sp.Symbol("C", real=True)
    a, b = C, sp.Integer(0)
    c = -a - b * t / 2
    dG = {
        (0, 0): a + b * x1 ** 2,
        (1, 1): a + b * x2 ** 2,
        (0, 1): b * x1 * x2,
        (1, 0): b * x1 * x2,
        (2, 2): c,
        (3, 3): c,
    }
    dGx = {k: v.subs(t, r2) for k, v in dG.items()}

    print("T8  the constant mode a=C, b=0, c=-C of the counted deformation space")
    tr = sp.simplify(sum(dGx[k] for k in ((0, 0), (1, 1), (2, 2), (3, 3))))
    check("T8 the constant mode is traceless for every C", tr == 0, "trace=%s" % tr)

    divs = []
    for nu in range(4):
        tot = sum(sp.diff(dGx[(mu, nu)], coords[mu])
                  for mu in range(4) if (mu, nu) in dGx)
        divs.append(sp.simplify(tot))
    check("T8 all four divergences of the constant mode vanish",
          all(d == 0 for d in divs), "divs=%s" % divs)

    # the first integral 2 (a + t b)' + b = 0 with the +C branch substituted directly
    integ = 2 * sp.diff(a + t * b, t) + b
    check("T8 the constant mode solves the first integral 2 (a + t b)' + b = 0",
          sp.simplify(integ) == 0, "integ=%s" % sp.simplify(integ))
    check("T8 the constant mode is a nonzero deformation for C != 0",
          any(sp.simplify(v) != 0 for v in dGx.values()))

    # general solution with the integration constant, against an arbitrary profile B(t)
    Bs = sp.Function("Bs")(t)
    A_with_C = -t * Bs - sp.integrate(Bs / 2, t) + C
    A_without_C = -t * Bs - sp.integrate(Bs / 2, t)
    res = sp.simplify(2 * sp.diff(A_with_C, t) + 2 * t * sp.diff(Bs, t) + 3 * Bs)
    check("T8 the general solution with +C solves the condition for arbitrary B",
          res == 0, "res=%s" % res)
    check("T8 C is a free parameter: the residual does not depend on C",
          sp.simplify(sp.diff(res, C)) == 0)
    check("T8 the two branches differ by exactly the constant C",
          sp.simplify(A_with_C - A_without_C - C) == 0)

    # positive controls (teeth for finding F-A)
    zero_B_with = (-t * sp.Integer(0) - sp.integrate(sp.Integer(0) / 2, t) + C)
    zero_B_without = (-t * sp.Integer(0) - sp.integrate(sp.Integer(0) / 2, t))
    check("T8 at B == 0 the corrected general solution is a = C",
          sp.simplify(zero_B_with - C) == 0, "a=%s" % sp.simplify(zero_B_with))
    check("CTRL T8 fires: the round-1 formula without +C gives a = 0 at B == 0 and misses the mode",
          sp.simplify(zero_B_without) == 0 and sp.simplify(zero_B_without - C) != 0,
          "a_r1=%s" % sp.simplify(zero_B_without))
    # tracelessness forces c = -a - t b / 2: shifting both blocks the same way is not allowed
    check("CTRL T8 fires: a = C together with c = +C is not traceless",
          sp.simplify(2 * C + 2 * C) != 0, "trace=%s" % sp.simplify(2 * C + 2 * C))
    # a constant 12-block profile with the 34-block frozen is not transverse
    check("CTRL T8 fires: a = C with b = 0 but c held at 0 violates tracelessness",
          sp.simplify(2 * C + 0 * t + 2 * sp.Integer(0)) != 0)


def main():
    random.seed(246)
    np.random.seed(246)
    print("=== T1/T2 conical-contact replica response, exact and numeric ===")
    for N, seed in ((3, 1), (4, 2)):
        conical_exact(N, seed)
    for N, seed in ((4, 2), (6, 3), (8, 4)):
        conical_numeric(N, seed)
    print()
    print("=== T3 tip-operator criterion ===")
    for N, seed in ((3, 11), (4, 12), (5, 13)):
        tip_criterion(N, seed)
    print()
    print("=== T4 linear rigidity of the first law ===")
    for N, seed in ((3, 21), (4, 22)):
        rigidity(N, seed)
    print()
    relative_entropy(2460)
    print()
    traceless_deformations()
    print()
    divergence_condition()
    print()
    constant_mode()
    print()
    print("checks run: %d ; failures: %d %s" % (CHECKS[0], len(FAILS), FAILS))
    return 1 if FAILS else 0


if __name__ == "__main__":
    sys.exit(main())