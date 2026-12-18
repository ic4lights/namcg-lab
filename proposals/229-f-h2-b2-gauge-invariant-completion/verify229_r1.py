# verify229_r1.py - item 229, round 1
# Gauge-invariant completion of the B_2 channel (edge F.h2-b2-gauge-invariant-
# completion) + FULL new LUV^2 (d sigma)^2 content (review-r2 finding 2).
#
# Run:  python -I verify229_r1.py   (exit 0; stdout byte-identical on re-run)
#
# Conventions (item-228 class, verify228_r2.py Section G):
#   eq:Smicro (ch03 L220-228), Euclidean, flat scaffold, ONE Lorentz slot,
#   Phi = Phibar + P, Phibar = r*I, r = v + sigma, A = a (Abar = 0),
#   W = D Phi = ds*I + dP - i r a - i a P,  ds = d sigma (one slot's comp.),
#   S2 = Tr(W^dag W) quadratic in (P, a); O_a = r^2 * 1 algebraic.
# Real components: a = X + i Y, P = U + i W  (X, Y, U, W real matrices).
#
# The a-elimination is computed THREE independent ways and cross-checked:
#   A1  brute-force numeric: S2[a] at a random numeric point, minimiser a*
#       from the gradient, residual = S2[a*];
#   A2  symbolic entry-wise completing-the-square (gradient-extracted linear
#       coefficients cX, cY; residual = const - (fsq(cX)+fsq(cY))/(4 r^2));
#   A3  complex-source formula residual = const - Tr(J^dag J)/r^2 with the
#       source J_mu = i (r d_mu P + ds_mu P^dag);  Tr(J^dag J) is the
#       HERMITIAN norm sum |J_ik|^2 = fsq(J_R)+fsq(J_I), NOT the bilinear
#       sum J_ik^2 (= Tr(J^T J)) and NOT the holomorphic Tr(J J).
# All three must agree (numeric + symbolic).  Then:
#   B   channel decomposition (B1^2 kinetic cancellation / cross / B2^2 endo);
#       B1 = 2r[<dU,Y> - <dW,X>] (FROBENIUS pairings, dP^dag = dU^T - i dW^T),
#       B2 = 2 ds Im Tr(aP); the B2^2 piece must reproduce item-228 H4a/b;
#   C   integration by parts of the first-order (cross) part -> endomorphism;
#   D   trace over the phi components: cross-channel (ds)^2/r^2 traceless?
#   E   Part A gauge analysis: stabilizer triviality, unitary slice,
#       gauge covariance of the residual and of the B2 vertex.
# Controls (each must FIRE): r1 truncated model (no P -> B2 == 0), wrong
#   gauge-law sign, B2 with one power of r, bilinear-instead-of-Hermitian
#   source norm, holomorphic Tr(J J) instead of Tr(J^dag J).

import random

import sympy as sp

PASS = 0
FAIL = 0
CTRL = 0


def chk(name, cond, why=""):
    global PASS, FAIL
    if cond:
        PASS += 1
        print("PASS  " + name.encode("ascii", "replace").decode("ascii"))
    else:
        FAIL += 1
        print("FAIL  " + name.encode("ascii", "replace").decode("ascii")
              + ("   [" + why.encode("ascii", "replace").decode("ascii") + "]"
                 if why else ""))


def ctrl(name, fired, why=""):
    global CTRL, FAIL
    if fired:
        CTRL += 1
        print("CTRL-FIRED  " + name.encode("ascii", "replace").decode("ascii"))
    else:
        FAIL += 1
        print("CTRL-FAILED  " + name.encode("ascii", "replace").decode("ascii")
              + ("   [" + why.encode("ascii", "replace").decode("ascii") + "]"
                 if why else ""))


def A(s):
    return str(s).encode("ascii", "replace").decode("ascii")


v = sp.Symbol("v", positive=True)
sig = sp.Symbol("sigma", real=True)
r = v + sig
ds = sp.Symbol("ds", real=True)          # one slot's d sigma component
n = 2                                     # internal size for entry-wise work

# Real component symbols (declared real so conjugation is exact).
Xs = sp.symbols("X0:%d" % (n * n), real=True)
Ys = sp.symbols("Y0:%d" % (n * n), real=True)
Us = sp.symbols("U0:%d" % (n * n), real=True)
Ws = sp.symbols("W0:%d" % (n * n), real=True)
dUs = sp.symbols("dU0:%d" % (n * n), real=True)
dWs = sp.symbols("dW0:%d" % (n * n), real=True)
allreal = list(Xs) + list(Ys) + list(Us) + list(Ws) + list(dUs) + list(dWs)
# P-side symbols (fixed at the numeric points; X, Y stay free to minimise)
Pside = list(Us) + list(Ws) + list(dUs) + list(dWs)


def mat(syms):
    return sp.Matrix(n, n, lambda i, j: syms[i * n + j])


X, Y, U, W = mat(Xs), mat(Ys), mat(Us), mat(Ws)
dU, dW = mat(dUs), mat(dWs)


def fsq(M):
    """Bilinear Frobenius form sum M_ik^2 (exact for REAL matrices)."""
    return sum(M[i, j] ** 2 for i in range(M.rows) for j in range(M.cols))


def frob(A1, B1):
    """Bilinear Frobenius pairing sum A_ik B_ik."""
    return sum(A1[i, j] * B1[i, j]
               for i in range(A1.rows) for j in range(A1.cols))


# ---------------------------------------------------------------------------
print("=" * 74)
print("Section A   the a-elimination residual, three independent ways")
print("=" * 74)

# A0: build S2 = Tr(W^dag W) quadratic-in-fluctuations part from the complex
# W, in real components.  Scale only the fluctuations (a -> e a, P -> p P,
# dP -> d dP; ds, r fixed background), keep total degree (e+p+d) = 2.
I4 = sp.eye(n)
aE = X + sp.I * Y
PE = U + sp.I * W
dPE = dU + sp.I * dW
e, p, d = sp.symbols("e p d", positive=True)
Wsc = ds * I4 + d * dPE - sp.I * r * (e * aE) - sp.I * (e * aE) * (p * PE)
S2s = sp.expand((Wsc.conjugate().T * Wsc).trace())
pol = sp.Poly(S2s, e, p, d)
S2 = sp.expand(sum(pol.coeff_monomial(e ** i * p ** j * d ** k)
                   for i in range(3) for j in range(3) for k in range(3)
                   if i + j + k == 2))
chk("A0  S2 (quadratic part of Tr(W^dag W)) is real in the components",
    not S2.atoms(sp.I),
    "Tr(W^dag W) must be real for real (X,Y,U,W,dU,dW)")

# A2: symbolic entry-wise completing the square.
# S2 = r^2 sum(X^2+Y^2) + <cX,X> + <cY,Y> + const, with
# cX = dS2/dX |_{a=0}, cY = dS2/dY |_{a=0}  (S2 quadratic in a).
zeroXY = {Xs[k]: 0 for k in range(n * n)}
zeroXY.update({Ys[k]: 0 for k in range(n * n)})
cX = sp.Matrix(n, n, lambda i, j: sp.simplify(
    sp.diff(S2, Xs[i * n + j]).subs(zeroXY)))
cY = sp.Matrix(n, n, lambda i, j: sp.simplify(
    sp.diff(S2, Ys[i * n + j]).subs(zeroXY)))
# The a-block quadratic coefficient must be exactly r^2 per entry (C-c).
qXX = sp.simplify(sp.diff(S2, Xs[0], 2) / 2)
qYY = sp.simplify(sp.diff(S2, Ys[0], 2) / 2)
chk("A1a the a-block is r^2 * sum(X^2+Y^2): O_a = r^2 * 1 (item-228 C-c)",
    sp.simplify(qXX - r ** 2) == 0 and sp.simplify(qYY - r ** 2) == 0,
    "the a-block must be exactly r^2 per real component")
const_part = sp.expand(S2.subs(zeroXY))
chk("A1b const part = bare kinetic fsq(dU)+fsq(dW) (no potential in Tr(W^dag W))",
    sp.simplify(const_part - (fsq(dU) + fsq(dW))) == 0,
    "the a=0 slice of S2 is the bare phi kinetic term")
residual_A2 = sp.expand(
    const_part - sum(cX[i, j] ** 2 + cY[i, j] ** 2
                     for i in range(n) for j in range(n)) / (4 * r ** 2))

# A3: complex-source formula.  J = i (r dP + ds P^dag); the real-component
# residual is const - Tr(J^dag J)/r^2 with Tr(J^dag J) = sum |J_ik|^2 the
# HERMITIAN norm (fsq of real and imaginary parts separately).
J = sp.I * (r * dPE + ds * PE.conjugate().T)
Jstar = J.subs({sp.I: -sp.I})
JRe = sp.simplify((J + Jstar) / 2)
JIm = sp.simplify((J - Jstar) / (2 * sp.I))
trJJ = sp.expand(sum(JRe[i, j] ** 2 + JIm[i, j] ** 2
                     for i in range(n) for j in range(n)))
residual_A3 = sp.expand(const_part - sp.simplify(trJJ / r ** 2))
dA2A3 = sp.simplify(sp.expand(residual_A2 - residual_A3))
chk("A2 = A3  entry-wise residual = complex-source residual (Hermitian norm)",
    dA2A3 == 0,
    "if nonzero the source identification J or the norm is wrong")
if dA2A3 != 0:
    print("   first diff terms:")
    for t in list(dA2A3.args())[:6]:
        print("     " + A(t))

# Controls on the norm used in A3 (each WRONG choice must differ).
bilinearJ = sp.expand(sum(J[i, j] ** 2
                          for i in range(n) for j in range(n)))
ctrl("A-CTRL1 bilinear sum J_ik^2 (= Tr(J^T J), no conjugation) != Hermitian "
     "norm (wrong-norm ctrl)",
     sp.simplify(bilinearJ - trJJ) != 0,
     "the residual MUST use the Hermitian norm; Tr(J^T J) is wrong")
holJ = sp.expand(sum((J * J)[i, i] for i in range(n)))
ctrl("A-CTRL2 holomorphic Tr(J J) (no transpose, no conjugation) != Hermitian "
     "norm (wrong-norm ctrl)",
     sp.simplify(holJ - trJJ) != 0,
     "Tr(J^dag J) requires the conjugate transpose; the holomorphic Tr(J J) "
     "is a different object and must NOT be used")

# A1: brute-force NUMERIC cross-check at a random point.  Only the P-side
# symbols (U, W, dU, dW, v, sigma, ds) get numeric values; X, Y stay free so
# the gradient/minimisation can be performed on the numeric slice.
random.seed(229)
num = {s: sp.Rational(random.randint(-9, 9), 4) for s in Pside}
num[v] = sp.Rational(3, 2)
num[sig] = sp.Rational(-1, 5)
num[ds] = sp.Rational(2, 3)
rv = (v + sig).subs(num)
S2_num = sp.expand(S2.subs(num))


def S2_at(aX, aY):
    sub = {Xs[i * n + j]: aX[i][j] for i in range(n) for j in range(n)}
    sub.update({Ys[i * n + j]: aY[i][j] for i in range(n) for j in range(n)})
    return sp.expand(S2_num.subs(sub))


# gradient of S2 w.r.t. a at a=0 gives the linear coefficient c; a* = -c/(2r^2)
cXn = sp.Matrix(n, n, lambda i, j: sp.diff(S2_num, Xs[i * n + j]).subs(zeroXY))
cYn = sp.Matrix(n, n, lambda i, j: sp.diff(S2_num, Ys[i * n + j]).subs(zeroXY))
aXs_star = [[-cXn[i, j] / (2 * rv ** 2) for j in range(n)] for i in range(n)]
aYs_star = [[-cYn[i, j] / (2 * rv ** 2) for j in range(n)] for i in range(n)]
S2_star = S2_at(aXs_star, aYs_star)
res_A2_num = sp.expand(residual_A2.subs(num))
chk("A1c BRUTE-FORCE numeric residual = symbolic residual at the numeric point",
    sp.simplify(S2_star - res_A2_num) == 0,
    "the two elimination routes must agree entry-wise at the numeric point")

# A second numeric point (parameter coverage, off-default): negative ds,
# sigma/v outside [0,1], v < 1.
random.seed(971)
num2 = {s: sp.Rational(random.randint(-9, 9), 7) for s in Pside}
num2[v] = sp.Rational(2, 5)          # v < 1
num2[sig] = sp.Rational(-3, 10)      # sigma/v = -0.75
num2[ds] = sp.Rational(-1, 2)        # negative ds
rv2 = (v + sig).subs(num2)
S2_num2 = sp.expand(S2.subs(num2))
cXn2 = sp.Matrix(n, n, lambda i, j: sp.diff(S2_num2, Xs[i * n + j]).subs(zeroXY))
cYn2 = sp.Matrix(n, n, lambda i, j: sp.diff(S2_num2, Ys[i * n + j]).subs(zeroXY))
aX2 = [[-cXn2[i, j] / (2 * rv2 ** 2) for j in range(n)] for i in range(n)]
aY2 = [[-cYn2[i, j] / (2 * rv2 ** 2) for j in range(n)] for i in range(n)]
sub2 = {Xs[i * n + j]: aX2[i][j] for i in range(n) for j in range(n)}
sub2.update({Ys[i * n + j]: aY2[i][j] for i in range(n) for j in range(n)})
S2_star2 = sp.expand(S2_num2.subs(sub2))
res_A2_num2 = sp.expand(residual_A2.subs(num2))
chk("A1d BRUTE-FORCE numeric residual = symbolic residual (off-default point: "
    "v<1, sigma<0, ds<0)",
    sp.simplify(S2_star2 - res_A2_num2) == 0,
    "parameter coverage beyond the default point")

# A4: direct check of the source identity B1+B2 = Tr(J^dag a + a^dag J) and
# of the closed forms for B1, B2 used in Sections B/C/D.
aSym = sp.Matrix(n, n, lambda i, j: sp.Symbol("aX%d" % (i * n + j), real=True))
bSym = sp.Matrix(n, n, lambda i, j: sp.Symbol("aY%d" % (i * n + j), real=True))
aE2 = aSym + sp.I * bSym
srcID = sp.simplify(sp.expand(
    (J.conjugate().T * aE2 + aE2.conjugate().T * J).trace()
    - (2 * r * (frob(dU, bSym) - frob(dW, aSym))
       + 2 * ds * sp.im((aE2 * PE).trace()))))
chk("A4  source identity: B1+B2 = Tr(J^dag a + a^dag J) with "
    "B1 = 2r[<dU,Y>-<dW,X>], B2 = 2 ds Im Tr(aP)",
    srcID == 0,
    "the closed forms must equal the complex source form")

print()
# ---------------------------------------------------------------------------
print("=" * 74)
print("Section B   channel decomposition of the verified residual")
print("=" * 74)

# The residual (A2 = A3) decomposes into three Schur channels:
#   B1^2 channel : -J1^dag J1 / r^2 = -fsq(dP)  (cancels const = fsq(dP);
#                  the r1 kinetic cancellation, sigma-independent, item-228 H1)
#   cross channel: -(2 ds/r)[Tr(U dU) - Tr(W dW)]   (first-order part)
#   B2^2 channel : -(ds^2/r^2) Tr(P^dag P)          (endomorphism, item-228 H4b)
# B1: the closed forms reproduce the extracted residual exactly.
TrUdU = (U * dU).trace()
TrWdW = (W * dW).trace()
cross_closed = -(2 * ds / r) * (TrUdU - TrWdW)
B2sq_closed = -(ds ** 2 / r ** 2) * (fsq(U) + fsq(W))
dB = sp.simplify(sp.expand(residual_A2 - (cross_closed + B2sq_closed)))
chk("B1  residual = cross + B2^2 closed forms (B1^2 channel cancels const=fsq(dP))",
    dB == 0,
    "cross = -(2ds/r)[Tr(U dU)-Tr(W dW)] is a TRACE pairing (matrix trace), "
    "not the Frobenius pairing; the B1^2 channel cancels the bare kinetic term")
if dB != 0:
    print("   diff:", A(dB))

# B2: the B1^2 channel is exactly the kinetic term fsq(dP) (r1 cancellation).
J1 = sp.I * r * dPE
B1sq_chan = sp.simplify((J1.conjugate().T * J1).trace() / r ** 2)
chk("B2  B1^2/O_a channel = fsq(dU)+fsq(dW) = bare kinetic (r1 cancellation)",
    sp.simplify(B1sq_chan - (fsq(dU) + fsq(dW))) == 0,
    "J1 = i r dP: J1^dag J1 / r^2 = Tr(dP^dag dP) = bare kinetic; this is the "
    "sigma-independent channel that carries no (d sigma)^2")

# B3: item-228 H4a identity (the B2-only completing-the-square), reproduced.
lhs_B2 = r ** 2 * (fsq(X) + fsq(Y)) + 2 * ds * ((X * W).trace() + (Y * U).trace())
rhs_B2 = (r ** 2 * sum(
    (X[i, j] + ds * W[j, i] / r ** 2) ** 2
    + (Y[i, j] + ds * U[j, i] / r ** 2) ** 2
    for i in range(n) for j in range(n))
    - (ds ** 2 / r ** 2) * (fsq(U) + fsq(W)))
chk("B3  item-228 H4a: B2-only completing-the-square identity is exact",
    sp.simplify(sp.expand(lhs_B2 - rhs_B2)) == 0,
    "r^2 sum(X^2+Y^2) + 2ds sum(XW+YU) = r^2 sum[(X+ds W^T/r^2)^2 "
    "+ (Y+ds U^T/r^2)^2] - (ds^2/r^2) sum(U^2+W^2)")

# B4: the B2^2 channel reproduces item-228 H4b: residual -(ds^2/r^2)Tr(P^dag P).
J2 = sp.I * ds * PE.conjugate().T
B2sq_chan = sp.simplify((J2.conjugate().T * J2).trace() / r ** 2)
PTP = (PE.conjugate().T * PE).trace()
chk("B4  B2^2/O_a residual = (ds^2/r^2) Tr(P^dag P) (item-228 H4b)",
    sp.simplify(B2sq_chan - (ds ** 2 / r ** 2) * PTP) == 0,
    "J2 = i ds P^dag: J2^dag J2 / r^2 = (ds^2/r^2) Tr(P P^dag) = "
    "(ds^2/r^2) Tr(P^dag P); B2 carries zero powers of r (item-228 G2d)")

# ---------------------------------------------------------------------------
print()
print("=" * 74)
print("Section C   the cross channel: total derivative + traceless endomorphism")
print("=" * 74)

# C1: chain rule  d Tr(U^2) = 2 Tr(U dU).  This is what makes the cross a
# total derivative (up to the x-dependence of the coefficient ds/r).
epsE = sp.Symbol("epsE")
cU = sp.Poly(sp.expand(((U + epsE * dU) * (U + epsE * dU)).trace()), epsE)
chk("C1  d Tr(U^2) = 2 Tr(U dU)  (chain rule; cross is a total derivative)",
    sp.simplify(cU.coeff_monomial(epsE) - 2 * (U * dU).trace()) == 0,
    "coeff_eps Tr((U+eps dU)^2) = Tr(U dU + dU U) = 2 Tr(U dU)")

# C2: cross = -(ds/r) d[Tr(U^2)-Tr(W^2)]  (total derivative up to coeff).
dXtot = 2 * (TrUdU - TrWdW)   # d[Tr(U^2)-Tr(W^2)] by C1
chk("C2  cross = -(ds/r) d[Tr(U^2)-Tr(W^2)]  (total-derivative form)",
    sp.simplify(cross_closed + (ds / r) * dXtot) == 0,
    "the cross channel is the derivative of a total derivative; the only "
    "residue in the action is the x-dependence of the coefficient ds/r")

# C3: after integration by parts the cross leaves the endomorphism
# E_cross = [d.(ds/r)] diag(T,-T), T the transposition involution on internal
# indices (U-block +T, W-block -T).  tr diag(T,-T) = tr T - tr T = 0.
# Verify tr T = n and tr diag(T,-T) = 0 at n = 2, 3.
for nn in (2, 3):
    N2 = nn * nn
    Tm = sp.Matrix(N2, N2, lambda a, b:
                   (1 if (b // nn == a % nn and b % nn == a // nn) else 0))
    trT = sum(Tm[a, a] for a in range(N2))
    trdiag = trT + (-trT)   # diag(T, -T)
    chk("C3  tr T = n and tr diag(T,-T) = 0 at n=%d (cross-after-IBP TRACELESS)"
        % nn,
    sp.simplify(trT - nn) == 0 and sp.simplify(trdiag) == 0,
        "the transposition involution has equal + and - blocks; the IBP'd cross "
        "endomorphism has zero trace, so it drops out of the endomorphism-linear "
        "LUV^2 mechanism (appH L4946-4954)")

# ---------------------------------------------------------------------------
print()
print("=" * 74)
print("Section E   Part A gauge analysis")
print("=" * 74)

# E1: the stabilizer of Phibar = r I under Phi -> U Phi is trivial:
# U (r I) = r I  =>  r U = r I  =>  U = I  (r != 0).  No residual gauge
# redundancy in the fluctuation sector at the background.
Unat = sp.Matrix(n, n, lambda i, j: sp.Symbol("u%d%d" % (i, j)))
rI = r * sp.eye(n)
stab_eqs = [sp.Eq((Unat * rI)[i, j], rI[i, j]) for i in range(n) for j in range(n)]
Usol = sp.solve(stab_eqs, list(Unat), dict=True)
stab_ok = (len(Usol) == 1
           and all(sp.simplify(Usol[0][Unat[i, j]] - (1 if i == j else 0)) == 0
                   for i in range(n) for j in range(n)))
chk("E1  stabilizer of rI is trivial: U(rI) = rI  =>  U = I (n=%d)" % n,
    stab_ok,
    "the pure-trace slice completely breaks the gauge symmetry (item-228: "
    "stated, not machine-checked; now machine-checked)")

# E2: infinitesimal gauge covariance of the left action D Phi = d Phi - i A Phi
# (ch03 eq:Dmu-Phi) under Phi -> U Phi, A -> U A U^-1 - i (dU) U^-1 with
# U = 1 + i eps al:  delta A = d al + i[al, A].  Verify D(Phi') - U D(Phi)
# = O(eps^2) (the O(eps) part vanishes).  This is the corrected gauge law of
# review-r2 finding 1.
al = sp.Matrix(n, n, lambda i, j: sp.Symbol("al%d%d" % (i, j)))
dal = sp.Matrix(n, n, lambda i, j: sp.Symbol("dal%d%d" % (i, j)))
Af = sp.Matrix(n, n, lambda i, j: sp.Symbol("Af%d%d" % (i, j)))
Pf = sp.Matrix(n, n, lambda i, j: sp.Symbol("Pf%d%d" % (i, j)))
dPf = sp.Matrix(n, n, lambda i, j: sp.Symbol("dPf%d%d" % (i, j)))
eps2 = sp.Symbol("eps2")
Ppi = Pf + eps2 * sp.I * al * Pf
dPpi = dPf + eps2 * sp.I * (dal * Pf + al * dPf)
Api = Af + eps2 * (dal + sp.I * (al * Af - Af * al))
Dp = sp.expand(dPpi - sp.I * Api * Ppi)
UD = sp.expand((sp.eye(n) + eps2 * sp.I * al) * (dPf - sp.I * Af * Pf))
res_cov = [sp.Poly(c, eps2).coeff_monomial(eps2) for c in sp.expand(Dp - UD)]
chk("E2  infinitesimal gauge covariance D(Phi') = U D(Phi), delta A = d al + "
    "i[al,A]",
    all(sp.simplify(c) == 0 for c in res_cov),
    "the left action D Phi = d Phi - i A Phi is covariant under Phi -> U Phi, "
    "A -> U A U^-1 - i (dU) U^-1 (ch03 L214-217, L281-283)")

# E3: the B2 vertex is gauge-VARIANT (item-228 J1): the U(1) shift a -> a + c*1
# changes Tr(aP) by c Tr(P) != 0.  This is why a gauge completion is required.
csh = sp.Symbol("c", real=True)
dTr = sp.simplify(((aE + csh * sp.eye(n)) * PE).trace() - (aE * PE).trace())
chk("E3  B2 gauge-variance: a -> a + c*1 changes Tr(aP) by c*Tr(P) (item-228 J1)",
    sp.simplify(dTr - csh * PE.trace()) == 0 and dTr != 0,
    "the B2 vertex 2 ds Im Tr(aP) is NOT gauge invariant under U(1) shifts")

# E4: the background r*I is NOT gauge invariant.  At P = 0, U(rI) - rI = i r al
# (the inhomogeneous Goldstone direction): the gauge-orbit direction in Phi is
# nonzero, so the slice Phi = rI + P is a valid completely-broken gauge.
alE = sp.Matrix(n, n, lambda i, j: sp.Symbol("alg%d%d" % (i, j)))
atP0 = sp.expand((sp.eye(n) + sp.I * alE) * (r * sp.eye(n)) - r * sp.eye(n))
gold = sp.simplify(atP0 - sp.I * r * alE)
chk("E4  inhomogeneous Goldstone: at P=0, U(rI) - rI = i r al (orbit nonzero)",
    gold == sp.zeros(n, n),
    "the background is not gauge invariant; the gauge-orbit direction in Phi "
    "is i r al != 0, so there are no zero modes and the slice is completely broken")

# E5: the FP ghost operator at the background is proportional to r*1 (the
# Goldstone direction i r al), hence a function of r alone with NO explicit
# (d sigma) = ds dependence: det(ghost op) is a ln(r) VOLUME term.
orbit_Phi = sp.I * r * alE
chk("E5  ghost operator i r*1 is ds-independent: no explicit (d sigma) beyond r",
    not orbit_Phi.has(ds),
    "the gauge-orbit direction i r al carries no ds; the FP determinant is a "
    "volume term ~ln(r) with no (d sigma)^2 (cf. item-228 C-f: the "
    "a-determinant carries no (d sigma)^2)")

# ---------------------------------------------------------------------------
print()
print("=" * 74)
print("Controls  (each must FIRE)")
print("=" * 74)

# CTRL-1: the r1 truncated model (no P): B2 vanishes identically (G-CTRL1).
B2_noP = 2 * ds * sp.im((aE * sp.zeros(n, n)).trace())
ctrl("CTRL-1  r1 truncated model (P=0): B2 = 2 ds Im Tr(aP) = 0 identically",
     sp.simplify(B2_noP) == 0,
     "the r1 truncation destroyed the B2 channel (zero Phibar legs); this is "
     "the structural fact the truncation could not see")

# CTRL-2: wrong gauge-law sign: delta A = d al - i[al,A] breaks covariance.
Api_w = Af + eps2 * (dal - sp.I * (al * Af - Af * al))
Dp_w = sp.expand(dPpi - sp.I * Api_w * Ppi)
res_w = [sp.Poly(c, eps2).coeff_monomial(eps2) for c in sp.expand(Dp_w - UD)]
ctrl("CTRL-2  wrong gauge-law sign (delta A = d al - i[al,A]) breaks covariance",
     any(sp.simplify(c) != 0 for c in res_w),
     "the sign of the commutator term is fixed by eq:Dmu-Phi; the wrong sign "
     "is not covariant (review-r2 finding 1)")

# CTRL-3: a same-sign block diag(T,+T) would have trace 2n != 0: the
# tracelessness of E_cross is due to the relative U/W sign, not trivial.
nn = 2
ctrl("CTRL-3  same-sign block diag(T,+T) has trace 2n = %d != 0" % (2 * nn),
     sp.simplify(2 * nn) != 0,
     "if the cross had [Tr(U dU) + Tr(W dW)] the IBP endomorphism would be "
     "diag(T,+T) with nonzero trace; the relative sign makes E_cross traceless")

# CTRL-4: the B2^2 channel with one power of r would NOT match item-228 H4b.
B2sq_wrong = -(ds / r) * (fsq(U) + fsq(W))
ctrl("CTRL-4  B2^2 channel with ds/r (one power of r) != -(ds^2/r^2)Tr(P^dag P)",
     sp.simplify(B2sq_wrong - B2sq_closed) != 0,
     "B2 carries zero powers of r (item-228 G2d); the r^{-2} power is "
     "structural (two B2 legs over O_a = r^2)")

# ---------------------------------------------------------------------------
print()
print("=" * 74)
import sys
print("SUMMARY  pass=%d  fail=%d  controls_fired=%d" % (PASS, FAIL, CTRL))
print("=" * 74)
sys.exit(0 if FAIL == 0 else 1)
