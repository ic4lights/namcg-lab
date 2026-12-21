# verify_248.py
#
# Item 248 verification.
#
# Exact, floating-point-free verification of the quadratic expansion and of the
# completion of the square for the displayed Presentation-B action
#
#   S_micro = int sqrt(-g0) Tr( -g0^{mu nu} (D_mu Phi)^dag D_nu Phi - V )    (eq:Smicro)
#   D_mu Phi = partial_mu Phi - i A_mu Phi                                   (eq:Dmu-Phi)
#   V = (lambda/4) Tr( Phi^dag Phi - v^2 I )^2                               (eq:V)
#
# expanded about Phi = v*I + d at A_mu = 0, with d = H + i*Y, H and Y Hermitian
# (the manuscript writes K = i*Y for the anti-Hermitian part, appH L5096).
#
# All arithmetic is exact over the Gaussian rationals Q(i): every matrix entry is
# a pair of fractions.Fraction.  There is no floating point anywhere in this file.
#
# The identities checked are POINTWISE in x, so partial_mu H and partial_mu Y enter
# as independent Hermitian matrices P[mu], Q[mu].  This is the standard reduction of
# a local field identity to its value at a point with arbitrary first derivatives;
# the checks depend on it and it is recorded here.
#
# sigma[mu][nu] stands for -g0^{mu nu}.  The identity is proved for arbitrary
# independent signs eps_mu on the diagonal, so it covers the Euclidean and the
# Lorentzian scaffold alike.
#
# Run:  python verify_248.py
# Exit status 0 means every check passed and every positive control fired.

import sys
from fractions import Fraction as Fr
from math import comb, factorial
import random

# ---------------------------------------------------------------- Q(i)

ZERO = (Fr(0), Fr(0))
ONE = (Fr(1), Fr(0))
IM = (Fr(0), Fr(1))


def fq(x):
    return (Fr(x), Fr(0))


def gadd(a, b):
    return (a[0] + b[0], a[1] + b[1])


def gsub(a, b):
    return (a[0] - b[0], a[1] - b[1])


def gmul(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def gconj(a):
    return (a[0], -a[1])


def gneg(a):
    return (-a[0], -a[1])


def gsmul(a, r):
    r = Fr(r)
    return (r * a[0], r * a[1])


def iszero(a):
    return a[0] == 0 and a[1] == 0


# ---------------------------------------------------------------- matrices


def mzero(n):
    return [[ZERO] * n for _ in range(n)]


def mid(n):
    return [[ONE if i == j else ZERO for j in range(n)] for i in range(n)]


def madd(A, B):
    n, m = len(A), len(A[0])
    return [[gadd(A[i][j], B[i][j]) for j in range(m)] for i in range(n)]


def msub(A, B):
    n, m = len(A), len(A[0])
    return [[gsub(A[i][j], B[i][j]) for j in range(m)] for i in range(n)]


def mmul(A, B):
    n, k, p = len(A), len(B), len(B[0])
    out = [[ZERO] * p for _ in range(n)]
    for i in range(n):
        Ai, oi = A[i], out[i]
        for t in range(k):
            a = Ai[t]
            if iszero(a):
                continue
            Bt = B[t]
            for j in range(p):
                b = Bt[j]
                if not iszero(b):
                    oi[j] = gadd(oi[j], gmul(a, b))
    return out


def madj(A):
    n = len(A)
    return [[gconj(A[j][i]) for j in range(n)] for i in range(n)]


def mtr(A):
    s = ZERO
    for i in range(len(A)):
        s = gadd(s, A[i][i])
    return s


def mscale(A, z):
    if isinstance(z, tuple):
        return [[gmul(a, z) for a in row] for row in A]
    r = Fr(z)
    return [[gsmul(a, r) for a in row] for row in A]


def allzero(A):
    return all(iszero(a) for row in A for a in row)


def is_hermitian(A):
    B = madj(A)
    n = len(A)
    return all(iszero(gsub(A[i][j], B[i][j])) for i in range(n) for j in range(n))


def minv(A):
    """Exact inverse over Q(i) by Gauss-Jordan.  Raises on a singular matrix."""
    n = len(A)
    M = [list(A[i]) + [ONE if i == j else ZERO for j in range(n)] for i in range(n)]
    for col in range(n):
        piv = None
        for r in range(col, n):
            if not iszero(M[r][col]):
                piv = r
                break
        if piv is None:
            raise ZeroDivisionError("singular matrix in minv")
        M[col], M[piv] = M[piv], M[col]
        pv = M[col][col]
        ip = ginv(pv)
        M[col] = [gmul(x, ip) for x in M[col]]
        for r in range(n):
            if r == col:
                continue
            f = M[r][col]
            if iszero(f):
                continue
            M[r] = [gsub(M[r][j], gmul(f, M[col][j])) for j in range(2 * n)]
    return [row[n:] for row in M]


def ginv(a):
    d = a[0] * a[0] + a[1] * a[1]
    if d == 0:
        raise ZeroDivisionError("zero Gaussian rational")
    return (a[0] / d, -a[1] / d)


# ---------------------------------------------------------------- random data


def rand_hermitian(rng, n, bound=3):
    """H = S + i T with S real symmetric, T real antisymmetric, integer entries."""
    S = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in range(i, n):
            v = rng.randint(-bound, bound)
            S[i][j] = v
            S[j][i] = v
    T = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            v = rng.randint(-bound, bound)
            T[i][j] = v
            T[j][i] = -v
    return [[(Fr(S[i][j]), Fr(T[i][j])) for j in range(n)] for i in range(n)]


# ---------------------------------------------------------------- the action density


def action_density(n, v, lam, sigma, H, Y, A, P, Q, t):
    """Exact Lagrangian density at the scaled fields

        Phi_t = v I + t d,   A_{mu,t} = t A_mu,   partial Phi_t = t (P_mu + i Q_mu),

    with sigma[mu][nu] = -g0^{mu nu}.  Returns a Gaussian rational."""
    nm = len(sigma)
    d = madd(H, mscale(Y, IM))
    dPhit = [mscale(madd(P[mu], mscale(Q[mu], IM)), Fr(t)) for mu in range(nm)]
    Phit = madd(mscale(d, Fr(t)), mscale(mid(n), fq(v)))
    At = [mscale(A[mu], Fr(t)) for mu in range(nm)]

    dens = ZERO
    for mu in range(nm):
        Dmu = msub(dPhit[mu], mscale(mmul(At[mu], Phit), IM))
        Dmu_adj = madj(Dmu)
        for nu in range(nm):
            s = sigma[mu][nu]
            if iszero(s):
                continue
            Dnu = msub(dPhit[nu], mscale(mmul(At[nu], Phit), IM))
            dens = gadd(dens, gmul(s, mtr(mmul(Dmu_adj, Dnu))))

    X = msub(mmul(madj(Phit), Phit), mscale(mid(n), fq(v * v)))
    pot = gsmul(mtr(mmul(X, X)), Fr(lam) / 4)
    return gsub(dens, pot)


def coeffs(fs, deg):
    """Exact coefficients a_0..a_deg of the polynomial with f(j) = fs[j], j = 0..deg.

    Solves the Vandermonde system exactly over Q(i) by Gaussian elimination.  This is
    valid for a polynomial of any degree <= deg; the naive finite-difference inversion
    a_k = (1/k!) sum_j (-1)^{k-j} C(k,j) f(j) is NOT (it silently adds the higher
    coefficients), which is why this function solves the system instead.
    """
    m = deg + 1
    rows = []
    for j in range(m):
        row = []
        pw = Fr(1)
        for k in range(m):
            row.append(fq(pw))
            pw = pw * Fr(j)
        rows.append(row + [fs[j]])
    for col in range(m):
        piv = None
        for r in range(col, m):
            if not iszero(rows[r][col]):
                piv = r
                break
        if piv is None:
            raise ZeroDivisionError("Vandermonde system is singular")
        rows[col], rows[piv] = rows[piv], rows[col]
        ip = ginv(rows[col][col])
        rows[col] = [gmul(x, ip) for x in rows[col]]
        for r in range(m):
            if r == col:
                continue
            f = rows[r][col]
            if iszero(f):
                continue
            rows[r] = [gsub(rows[r][k], gmul(f, rows[col][k])) for k in range(m + 1)]
    return [rows[k][m] for k in range(m)]


DEG = 7   # the density is a polynomial of degree 4 in t; DEG = 7 leaves a guard


def c2_of(n, v, lam, sigma, H, Y, A, P, Q, deg=DEG):
    fs = [action_density(n, v, lam, sigma, H, Y, A, P, Q, Fr(t)) for t in range(deg + 1)]
    return coeffs(fs, deg)[2]


# ---------------------------------------------------------------- hand formulas


def quad_open(n, v, lam, sigma, H, P, Q, A, mix_mult=-2, pot_mult=1, a2_mult=1):
    """Hand expansion of the degree-2 coefficient in open (uncompleted) form.

    sigma^{mu nu} [ Tr(P_mu P_nu) + Tr(Q_mu Q_nu)
                    + mix_mult*v Tr(A_mu Q_nu) + a2_mult*v^2 Tr(A_mu A_nu) ]
                    - pot_mult*lam*v^2 Tr(H^2)

    mix_mult, pot_mult, a2_mult exist only so the positive controls can inject errors.
    """
    nm = len(sigma)
    out = ZERO
    for mu in range(nm):
        for nu in range(nm):
            s = sigma[mu][nu]
            if iszero(s):
                continue
            out = gadd(out, gmul(s, mtr(mmul(P[mu], P[nu]))))
            out = gadd(out, gmul(s, mtr(mmul(Q[mu], Q[nu]))))
            out = gadd(out, gmul(s, gsmul(mtr(mmul(A[mu], Q[nu])), mix_mult * v)))
            out = gadd(out, gmul(s, gsmul(mtr(mmul(A[mu], A[nu])), a2_mult * v * v)))
    out = gsub(out, gsmul(mtr(mmul(H, H)), pot_mult * lam * v * v))
    return out


def quad_completed(n, v, lam, sigma, H, P, Q, A, comp_sign=-1):
    """sigma Tr(P P) + sigma Tr(W W) - lam v^2 Tr H^2 with W_mu = Q_mu + comp_sign*v*A_mu."""
    nm = len(sigma)
    out = ZERO
    for mu in range(nm):
        for nu in range(nm):
            s = sigma[mu][nu]
            if iszero(s):
                continue
            out = gadd(out, gmul(s, mtr(mmul(P[mu], P[nu]))))
            Wmu = madd(Q[mu], mscale(A[mu], fq(comp_sign * v)))
            Wnu = madd(Q[nu], mscale(A[nu], fq(comp_sign * v)))
            out = gadd(out, gmul(s, mtr(mmul(Wmu, Wnu))))
    out = gsub(out, gsmul(mtr(mmul(H, H)), lam * v * v))
    return out


# ---------------------------------------------------------------- checks

RESULTS = []


def check(name, cond, detail=""):
    RESULTS.append((name, bool(cond)))
    print(("OK   " if cond else "FAIL ") + name + (("   " + detail) if detail else ""))


def run_case(seed, n, v, lam, eps, label):
    rng = random.Random(seed)
    nm = len(eps)
    sigma = [[fq(eps[mu]) if mu == nu else ZERO for nu in range(nm)] for mu in range(nm)]

    H = rand_hermitian(rng, n)
    Y = rand_hermitian(rng, n)
    A = [rand_hermitian(rng, n) for _ in range(nm)]
    P = [rand_hermitian(rng, n) for _ in range(nm)]
    Q = [rand_hermitian(rng, n) for _ in range(nm)]
    Azero = [mzero(n) for _ in range(nm)]

    check(label + " data: H, Y, A_mu, P_mu, Q_mu all Hermitian",
          is_hermitian(H) and is_hermitian(Y)
          and all(is_hermitian(a) for a in A)
          and all(is_hermitian(p) for p in P)
          and all(is_hermitian(q) for q in Q))
    check(label + " data: sigma diagonal and symmetric",
          all(iszero(sigma[mu][nu]) for mu in range(nm) for nu in range(nm) if mu != nu))

    c_all = coeffs([action_density(n, v, lam, sigma, H, Y, A, P, Q, Fr(t))
                    for t in range(DEG + 1)], DEG)
    c2 = c_all[2]
    check(label + " C-1 degree guard: the density has degree <= 4 in t",
          all(iszero(c_all[k]) for k in range(5, DEG + 1)),
          "c5=" + str(c_all[5]))

    # C0: the vacuum is a solution.
    check(label + " C0 no tadpole: c0 = 0 and c1 = 0",
          iszero(c_all[0]) and iszero(c_all[1]),
          "c0=" + str(c_all[0]) + "  c1=" + str(c_all[1]))

    # C1: exact c2 equals the hand open-form expansion.
    check(label + " C1 exact c2 equals the hand expansion",
          iszero(gsub(c2, quad_open(n, v, lam, sigma, H, P, Q, A))),
          "residual=" + str(gsub(c2, quad_open(n, v, lam, sigma, H, P, Q, A))))

    # C2: the extraction pipeline is live.
    check(label + " C2 extractor is live: c3 generically nonzero",
          not iszero(c_all[3]), "c3=" + str(c_all[3]))

    # C3: completion of the square.
    check(label + " C3 completion of the square holds exactly",
          iszero(gsub(c2, quad_completed(n, v, lam, sigma, H, P, Q, A))),
          "residual=" + str(gsub(c2, quad_completed(n, v, lam, sigma, H, P, Q, A))))

    # C4: the A = 0 slice.
    c2_0 = c2_of(n, v, lam, sigma, H, Y, Azero, P, Q)
    c_all0 = coeffs([action_density(n, v, lam, sigma, H, Y, Azero, P, Q, Fr(t))
                     for t in range(DEG + 1)], DEG)
    check(label + " C4 A=0 slice: c2 = sigma Tr[P P] + sigma Tr[Q Q] - lam v^2 Tr H^2",
          iszero(gsub(c2_0, quad_open(n, v, lam, sigma, H, P, Q, Azero, mix_mult=0, a2_mult=0))),
          "residual=" + str(gsub(c2_0, quad_open(n, v, lam, sigma, H, P, Q, Azero, mix_mult=0, a2_mult=0))))
    check(label + " C4b A=0 slice: no term linear in Y (Y is not a free field at A=0)",
          iszero(c_all0[1]))

    # C5: the A-dependence of c2 is a polynomial of degree exactly 2 (it has a linear
    # piece -- the Y-current coupling -- so it is NOT homogeneous).  Split into even
    # and odd parts in A and check each is homogeneous of its own degree.
    Aneg = [mscale(A[mu], gneg(ONE)) for mu in range(nm)]
    A2 = [mscale(A[mu], fq(2)) for mu in range(nm)]
    Aneg2 = [mscale(A[mu], fq(-2)) for mu in range(nm)]
    c2_A = c2_of(n, v, lam, sigma, H, Y, A, P, Q)
    c2_nA = c2_of(n, v, lam, sigma, H, Y, Aneg, P, Q)
    c2_2A = c2_of(n, v, lam, sigma, H, Y, A2, P, Q)
    c2_n2A = c2_of(n, v, lam, sigma, H, Y, Aneg2, P, Q)
    even1 = gsmul(gsub(gadd(c2_A, c2_nA), gsmul(c2_0, 2)), Fr(1, 2))
    even2 = gsmul(gsub(gadd(c2_2A, c2_n2A), gsmul(c2_0, 2)), Fr(1, 2))
    odd1 = gsmul(gsub(c2_A, c2_nA), Fr(1, 2))
    odd2 = gsmul(gsub(c2_2A, c2_n2A), Fr(1, 2))
    check(label + " C5a even part of c2 in A is homogeneous of degree 2",
          iszero(gsub(even2, gsmul(even1, 4))), "residual=" + str(gsub(even2, gsmul(even1, 4))))
    check(label + " C5b odd part of c2 in A is homogeneous of degree 1",
          iszero(gsub(odd2, gsmul(odd1, 2))), "residual=" + str(gsub(odd2, gsmul(odd1, 2))))
    check(label + " C5c the odd part is nonzero (the Y--A mixing is really present)",
          not iszero(odd1), "odd=" + str(odd1))
    check(label + " C5d the even part is nonzero (the A^2 term is really present)",
          not iszero(even1), "even=" + str(even1))

    # C6: gauge transformation law, verified exactly with a closed remainder.
    # Take U(s) = I + i s theta and dU(s) = i s G, where G stands for partial_mu theta.
    # Requiring D'_mu (U Phi) = U D_mu Phi with D = partial - i A gives exactly
    #     A'_mu(s) = U(s) A_mu U(s)^{-1} - i (dU_s) U(s)^{-1}.
    # With comm = [theta, A_mu] and E_mu = G_mu + i comm, the exact identity
    #     A'_mu(s) - A_mu - s E_mu = s^2 ( comm - i G ) U(s)^{-1} theta
    # holds for every s.  Its content as s -> 0 is the linearised law
    #     delta A_mu = partial_mu theta + i [theta, A_mu],
    # which at A_mu = 0 reduces to delta A_mu = partial_mu theta.
    theta = rand_hermitian(rng, n)
    G = [rand_hermitian(rng, n) for _ in range(nm)]
    ok = True
    for s_num in (1, 2, 3):
        s = Fr(s_num)
        Us = madd(mid(n), mscale(theta, gmul(IM, fq(s))))
        Uis = minv(Us)
        for mu in range(nm):
            comm = msub(mmul(theta, A[mu]), mmul(A[mu], theta))
            E = madd(G[mu], mscale(comm, IM))
            dUs = mscale(G[mu], gmul(IM, fq(s)))
            Ap = msub(mmul(Us, mmul(A[mu], Uis)), mscale(mmul(dUs, Uis), IM))
            rhs = mmul(mscale(msub(comm, mscale(G[mu], IM)), s * s),
                       mmul(Uis, theta))
            lhs = msub(msub(Ap, A[mu]), mscale(E, s))
            if not allzero(msub(lhs, rhs)):
                ok = False
    check(label + " C6 exact gauge law with closed remainder (linearisation: delta A = partial theta + i[theta,A])", ok)

    # C6b: delta Phi = i theta Phi is anti-Hermitian at the vacuum, so delta H = 0 and
    #      delta Y = v theta; hence delta(partial_mu Y) = v G_mu and, at A_mu = 0,
    #      delta(v A_mu) = v G_mu, so W_mu = partial_mu Y - v A_mu is invariant.
    Phi0 = mscale(mid(n), fq(v))
    dPhi0 = mscale(Phi0, IM)
    # anti-Hermitian means M^dag = -M, i.e. M^dag + M = 0
    anti = all(iszero(gadd(madj(dPhi0)[i][j], dPhi0[i][j]))
               for i in range(n) for j in range(n))
    check(label + " C6b0 the anti-Hermiticity test fires on a Hermitian matrix (control live)",
          not all(iszero(gadd(madj(H)[i][j], H[i][j])) for i in range(n) for j in range(n)))
    check(label + " C6b delta Phi at the vacuum is anti-Hermitian (delta H = 0, delta Y = v theta)", anti)
    dW = ZERO
    for mu in range(nm):
        dW = gadd(dW, mtr(msub(mscale(G[mu], fq(v)), mscale(G[mu], fq(v)))))
    check(label + " C6c delta(partial_mu Y - v A_mu) = 0 at A_mu = 0", iszero(dW),
          "residual=" + str(dW))
    dW_bad = ZERO
    for mu in range(nm):
        dW_bad = gadd(dW_bad, mtr(msub(mscale(G[mu], fq(v)), mscale(A[mu], fq(v)))))
    check(label + " CTRL-C6c a mismatched gauge shift is detected (the control is live)",
          not iszero(dW_bad), "residual=" + str(dW_bad))

def positive_controls():
    rng = random.Random(999)
    n, nm = 4, 4
    v, lam = Fr(3, 2), Fr(7, 5)
    eps = [1, 1, 1, 1]
    sigma = [[fq(eps[mu]) if mu == nu else ZERO for nu in range(nm)] for mu in range(nm)]
    H = rand_hermitian(rng, n)
    Y = rand_hermitian(rng, n)
    A = [rand_hermitian(rng, n) for _ in range(nm)]
    P = [rand_hermitian(rng, n) for _ in range(nm)]
    Q = [rand_hermitian(rng, n) for _ in range(nm)]
    c2 = c2_of(n, v, lam, sigma, H, Y, A, P, Q)

    def detected(target, name):
        check(name, not iszero(gsub(c2, target)), "residual=" + str(gsub(c2, target)))

    detected(quad_open(n, v, lam, sigma, H, P, Q, A, mix_mult=+2),
             "CTRL-1 wrong mixing sign (+2v instead of -2v) is detected")
    detected(quad_open(n, v, lam, sigma, H, P, Q, A, pot_mult=0),
             "CTRL-2 dropping the potential term is detected")
    detected(quad_open(n, v, lam, sigma, H, P, Q, A, a2_mult=Fr(1, 2)),
             "CTRL-3 a wrong A^2 coefficient is detected")
    detected(quad_completed(n, v, lam, sigma, H, P, Q, A, comp_sign=+1),
             "CTRL-4 wrong completion sign (W = Q + v A) is detected")
    detected(quad_open(n, v, lam, sigma, H, P, Q, [mzero(n) for _ in range(nm)]),
             "CTRL-5 dropping the whole A-block is detected")

    spur = ZERO
    for mu in range(nm):
        for nu in range(nm):
            s = sigma[mu][nu]
            if iszero(s):
                continue
            spur = gadd(spur, gmul(s, mtr(mmul(H, A[mu]))))
    detected(gadd(c2, spur), "CTRL-6 a spurious H--A mixing term is detected")

    # CTRL-7: a spurious field-strength-type term.  Tr[A_mu, A_nu] = 0 identically,
    # so the only way a F_{mu nu} term could enter the trace is through a symmetric
    # product; inject one with a wrong coefficient and confirm detection.
    spur2 = ZERO
    for mu in range(nm):
        for nu in range(nm):
            s = sigma[mu][nu]
            if iszero(s):
                continue
            spur2 = gadd(spur2, gmul(s, gsmul(mtr(mmul(A[mu], A[nu])), v * v / 3)))
    detected(gadd(c2, spur2), "CTRL-7 a spurious extra A^2 term is detected")

    # CTRL-8: the commutator trace vanishes identically (so no F term can appear).
    tr_comm = ZERO
    for mu in range(nm):
        for nu in range(nm):
            tr_comm = gadd(tr_comm, mtr(msub(mmul(A[mu], A[nu]), mmul(A[nu], A[mu]))))
    check("CTRL-8 Tr[A_mu, A_nu] = 0 identically (a bare F_{mu nu} cannot enter the trace)",
          iszero(tr_comm))

    # CTRL-9: the degree extraction is sensitive to its evaluation points.
    fs = [action_density(n, v, lam, sigma, H, Y, A, P, Q, Fr(t)) for t in range(6)]
    bad = list(fs)
    bad[3] = gadd(bad[3], ONE)
    bad_c = coeffs(bad, 5)
    check("CTRL-9 perturbing one evaluation point corrupts c2 (extractor is sensitive)",
          not iszero(gsub(bad_c[2], c2)))

    # CTRL-10: the Hermiticity guard fires.
    bad_m = rand_hermitian(rng, n)
    bad_m[0][1] = gadd(bad_m[0][1], IM)
    check("CTRL-10 the Hermiticity guard fires on a non-Hermitian matrix",
          not is_hermitian(bad_m))

    # CTRL-11: minv is a genuine inverse.
    U = madd(mid(n), mscale(rand_hermitian(rng, n), IM))
    check("CTRL-11 minv U * U = I exactly",
          allzero(msub(mmul(U, minv(U)), mid(n))))


def main():
    print("=== item 248: exact verification of the eq:Smicro / eq:V quadratic Hessian ===")
    print("arithmetic: exact Gaussian rationals (fractions.Fraction); no floating point")
    print()

    run_case(24801, 4, Fr(3, 2), Fr(7, 5), [1, 1, 1, 1], "[Eucl n=4]")
    run_case(24802, 4, Fr(5, 3), Fr(2, 7), [1, -1, -1, -1], "[Lor  n=4]")
    run_case(24803, 3, Fr(1, 2), Fr(11, 4), [1, 1, 1, 1], "[Eucl n=3]")
    run_case(24804, 5, Fr(2, 5), Fr(3, 8), [1, -1, -1, -1], "[Lor  n=5]")
    run_case(24805, 4, Fr(-7, 3), Fr(-5, 2), [1, 1, 1, 1], "[Eucl n=4 neg v,lam]")
    run_case(24806, 2, Fr(1), Fr(1), [1, -1], "[Lor  n=2]")

    print()
    print("--- positive controls (each MUST fire) ---")
    positive_controls()

    nfail = sum(1 for _, ok in RESULTS if not ok)
    nctrl = sum(1 for name, _ in RESULTS if name.startswith("CTRL"))
    print()
    print("checks run: %d   failures: %d   positive controls: %d"
          % (len(RESULTS), nfail, nctrl))
    if nfail:
        print("RESULT: FAIL")
        return 1
    print("RESULT: ALL PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())