# verify_348_r1.py  -- proposal 348 round 1
# "The resolvent series of the state kernel in the affine dressing class:
#  exact reduction, positivity and a convergence criterion"
#
# Run:   python -I proposals/348-a-state-clause-resolvent-convergence/verify_348_r1.py
# Exit 0 iff every check passes.  Every group carries injected positive
# controls that must FIRE; a control that does not fire is itself a failure.
#
# CLASS (stated once, used throughout): AFFINE DRESSING on the Euclidean
# section.  a^mu affine in the chart coordinate y, equivalently X^mu =
# y^mu + eps*a^mu affine, equivalently Da := (da^l/dy^mu) constant.  Weights
# w = diag(w_0..w_3) positive, xi = 1, symbols in the Weyl calculus of the
# constant block, one-particle space L^2(R^4, dy), plane waves e^{ik.y}.
# Constant F = dA FOLLOWS from the class; the converse FAILS (a constant F
# admits the pure-gauge representative A + grad(phi) with phi quartic, which
# makes a cubic and non-affine while leaving F = 0), so the class is stated
# in terms of a, not of F.  Check C1d witnesses this with an explicit example.
#
# Corpus lines consumed (appH sha1 79bc5d0cf2ea6bca1fd31d72d9a06948a73df4f3,
# 1866556 B, 11682 CRLF; verified by group D):
#   L4174-4178  P_X a_k = sum_l w_l([X_l,[X_l,a_k]] - 2[c^{lk},a_l]),
#               c^{lk} = [X_l,X_k] - i theta_0^{lk} 1
#   L4184-4188  c^{lk} = i eps (z^{lk}-z^{kl}) + eps^2 [a^l,a^k]_star,
#               z^{lk} = (theta_0 da^k)^l
#   L4189-4194  sandwich z^{lk}-z^{kl} = (theta_0^T F theta_0)^{lk}
#   L4196-4206  P_X = P_0 + eps P_1 + eps^2 P_2 with the recorded P_1, P_2
#   L4211-4214  ad_{y^l} e^{ik.y} = p_l e^{ik.y}, p = -theta_0 k,
#               L(k) = sum_l p_l^2 = k^T K_w k, K_w = theta_0^T w theta_0
#   L4215-4225  Q_X = sum eps^n Q_n, Q_0 = P_0^{-1} = L^{-1},
#               Q_n = -Q_0(P_1 Q_{n-1} + P_2 Q_{n-2}), Q_1, Q_2 recorded
#   L2290       ad-truncation recorded for symbols of degree at most 2
#   L2307       shift formulas e^{ia.y} star f = e^{ia.y} f(y+theta_0 a/2),
#               f star e^{ia.y} = e^{ia.y} f(y-theta_0 a/2)
#   L2318       witness convention theta_0^{01} = theta_0^{23} = 1
#   L2336-2340  w = diag(w_0..w_3), eta on Lorentzian, delta Euclidean,
#               positive definite on the Euclidean section
#
# Conventions fixed here and used consistently:
#   theta_0 is a 4x4 antisymmetric matrix, (theta_0)^{mu nu}; the pack's
#   th[a][b] is theta_0^{ab}.  (theta_0 k)_a = sum_b th[a][b] k_b = (th@k)_a.
#   Da[l][mu] = d a^l / d y^mu  (Jacobian of the dressing).
#   B(eps) = (1 + eps Da) theta_0,  M(eps) = B^T W B = theta_0^T(1+eps Da)^T
#            W (1+eps Da) theta_0,  Pi_X(k) = k^T M(eps) k.
#   M(eps) = K_w + eps M_1 + eps^2 M_2 with
#            M_1 = theta_0^T(Da^T W + W Da)theta_0,
#            M_2 = theta_0^T Da^T W Da theta_0 = (Da theta_0)^T W (Da theta_0).
#   S_i = max_{|nu|=1} |pi_i(nu)| = spectral radius of M_i (M_i symmetric).
#   star products computed from the RAW Moyal series
#      f star g = sum_n (i/2)^n/n! th^{a1 b1}...th^{an bn}
#                (d_a1...d_an f)(d_b1...d_bn g),
#   never from a pre-assumed shortcut; the group-A identities are what license
#   the closed forms used later.
#
# Evidence classes of the checks:
#   EXACT  - symbolic/rational identity, no tolerance (groups A, B1-B5, C1-C3,
#            D1-D3, W3 singularity).
#   NUM    - numerical witness with stated tolerance and grid (B7, B8, C4).
#            Witnesses only; the load-bearing claims are the EXACT ones.

import hashlib
import os
import sys
import time
from itertools import product as iproduct

import numpy as np
import sympy as sp

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
I = sp.I
FAILS = []
N = [0]
T0 = time.time()


def ok(name, cond, detail=""):
    N[0] += 1
    if cond:
        print("  [PASS] %s" % name)
    else:
        print("  [FAIL] %s   %s" % (name, detail))
        FAILS.append(name)


def ctrl(name, fired, detail=""):
    """Injected positive control: `fired` must be True, else this is a failure."""
    N[0] += 1
    if fired:
        print("  [CTRL FIRED] %s" % name)
    else:
        print("  [CTRL VACUOUS] %s   %s" % (name, detail))
        FAILS.append("CTRL:" + name)


def hdr(t):
    print("")
    print("== %s ==   [%.1fs]" % (t, time.time() - T0))
    sys.stdout.flush()


# ---------------------------------------------------------------- helpers
Y = [sp.Symbol("y%d" % i) for i in range(4)]
K = [sp.Symbol("k%d" % i) for i in range(4)]
EPS = sp.Symbol("eps")


def sym_th0():
    """Generic antisymmetric symbolic theta_0 (6 independent symbols)."""
    th = sp.zeros(4, 4)
    for a in range(4):
        for b in range(a + 1, 4):
            s = sp.Symbol("th%d%d" % (a, b))
            th[a, b] = s
            th[b, a] = -s
    return th


def std_th0():
    """Corpus witness theta_0^{01} = theta_0^{23} = 1 (appH L2318)."""
    th = sp.zeros(4, 4)
    th[0, 1] = 1
    th[1, 0] = -1
    th[2, 3] = 1
    th[3, 2] = -1
    return th


def alt_th0():
    """Second symplectic witness theta^{02} = theta^{13} = 1."""
    th = sp.zeros(4, 4)
    th[0, 2] = 1
    th[2, 0] = -1
    th[1, 3] = 1
    th[3, 1] = -1
    return th


def plane(k, y=None):
    y = y or Y
    return sp.exp(I * sum(kk * yy for kk, yy in zip(k, y)))


def shift_sub(v, sign):
    """Substitute y -> y + sign*v (v a length-4 list of expressions)."""
    return {Y[i]: Y[i] + sign * v[i] for i in range(4)}


def moyal(f, g, th, nmax):
    """Raw Moyal star product, truncated series, explicit index contraction."""
    s = sp.Integer(0)
    for n in range(nmax + 1):
        coef = (I / 2) ** n / sp.factorial(n)
        for al in iproduct(range(4), repeat=n):
            for be in iproduct(range(4), repeat=n):
                c = sp.Integer(1)
                for i in range(n):
                    c *= th[al[i], be[i]]
                if c == 0:
                    continue
                df = sp.diff(f, *(Y[j] for j in al)) if n else f
                dg = sp.diff(g, *(Y[j] for j in be)) if n else g
                if df == 0 or dg == 0:
                    continue
                s += coef * c * df * dg
    return sp.expand(s)


def tv(M):
    """Column vector -> sympy Matrix (n,1)."""
    return sp.Matrix(list(M))


def vec(exprs):
    return sp.Matrix(list(exprs))


def aff_sym(coeffs):
    """Generic affine function sum_i coeffs[i]*y^i + coeffs[4]."""
    return coeffs[4] + sum(coeffs[i] * Y[i] for i in range(4))


def mcoeff(M, n):
    """Element-wise eps^ coefficient of a matrix of eps-polynomials."""
    return sp.Matrix(M.rows, M.cols,
                     lambda i, j: sp.expand(M[i, j]).coeff(EPS, n))


def matz(M):
    """True iff every entry of M simplifies to zero (robust vs structural ==;
    note Matrix == 0 is always False in sympy -- scalar comparison)."""
    return all(sp.simplify(M[i, j]) == 0
               for i in range(M.rows) for j in range(M.cols))


def rat_mat(vals):
    return sp.Matrix(vals)

# ==========================================================================
# GROUP A -- Moyal/Weyl identities from the raw series (EXACT, generic)
# ==========================================================================
hdr("A  Moyal identities (generic symbolic theta_0, k; raw terminating series)")

th = sym_th0()
kc = [sp.Rational(1, 3), sp.Rational(-2, 5), sp.Rational(1, 7), sp.Rational(3, 2)]
pw = plane(kc)
vk = list(th * vec(kc))                      # (theta_0 k)_mu, row convention

# generic affine g with rational coefficients
gc = [sp.Rational(1, 2), sp.Rational(-3, 4), sp.Rational(5, 6), sp.Rational(-1, 3), sp.Rational(2, 7)]
gaff = aff_sym(gc)
grad_g = [sp.Rational(x) for x in gc[:4]]

# A1: first-slot shift  g star e^{ik.y} = e^{ik.y} g(y - theta_0 k / 2)
ser1 = moyal(gaff, pw, th, 2)
# careful: evaluate g at shifted argument, then multiply by the plane wave
g_at = gaff.subs({Y[i]: Y[i] - vk[i] / 2 for i in range(4)})
rhs1 = plane(kc) * g_at
resA1 = sp.simplify(ser1 - sp.expand(rhs1))
ok("A1  g star e^{ik.y} = e^{ik.y} g(y - th0 k/2), generic affine g", resA1 == 0,
   "residual %s" % resA1)

# A2: second-slot shift  e^{ik.y} star g = e^{ik.y} g(y + theta_0 k / 2)
ser2 = moyal(pw, gaff, th, 2)
g_at2 = gaff.subs({Y[i]: Y[i] + vk[i] / 2 for i in range(4)})
resA2 = sp.simplify(ser2 - sp.expand(plane(kc) * g_at2))
ok("A2  e^{ik.y} star g = e^{ik.y} g(y + th0 k/2), generic affine g", resA2 == 0,
   "residual %s" % resA2)

# A3: affine commutator  [g, e^{ik.y}]_star = -e^{ik.y} (theta_0 k).grad g
lhsA3 = sp.expand(ser1 - ser2)
rhsA3 = -plane(kc) * sum(grad_g[i] * vk[i] for i in range(4))
resA3 = sp.simplify(lhsA3 - rhsA3)
ok("A3  [g, e^{ik.y}]_star = -e^{ik.y} (th0 k).grad g, generic affine g", resA3 == 0,
   "residual %s" % resA3)
# truncation structure: series terms n>=2 vanish identically for affine g
mm0 = moyal(gaff, pw, th, 0)
mm1 = moyal(gaff, pw, th, 1)
mm2 = moyal(gaff, pw, th, 2)
mm3 = moyal(gaff, pw, th, 3)
term2 = sp.simplify(mm2 - mm1)
term3 = sp.simplify(mm3 - mm2)
ok("A3t Moyal terms n=2,3 of g star e^{ik.y} vanish for affine g",
   term2 == 0 and term3 == 0,
   "n=2 term %s ; n=3 term %s" % (term2, term3))

# A4: constants are central: [c, phi]_star = 0 for constant c, cubic phi
cst = sp.Rational(5, 3)
phi3 = (sp.Rational(1, 2) * Y[0] ** 3 + Y[1] ** 2 * Y[2] - Y[3] ** 2
        + sp.Rational(2, 3) * Y[0] * Y[1] * Y[3] + Y[2] - sp.Rational(1, 4))
resA4 = sp.simplify(moyal(cst, phi3, th, 3) - moyal(phi3, cst, th, 3))
ok("A4  [constant, cubic]_star = 0 (constants central in the Moyal algebra)",
   resA4 == 0, "residual %s" % resA4)
# corpus c-term with constant sandwich vanishes: -2i sum_l w_l [sand^{lk}, phi_l]_star
wgen = [sp.Symbol("w%d" % i, positive=True) for i in range(4)]
sand = sp.Rational(3, 7)   # constant sandwich entry (theta_0^T F theta_0)^{lk} = const in class
termA4 = sum(-2 * I * wgen[l] * (moyal(sand, phi3, th, 3) - moyal(phi3, sand, th, 3))
             for l in range(4))
ok("A4c recorded c-term of P_1 vanishes for constant sandwich (affine class)",
   sp.simplify(termA4) == 0, "residual %s" % sp.simplify(termA4))

# A5: [a^l, a^k]_star = i theta_0^{mu nu} da^l_mu da^k_nu for affine a
al_c = [sp.Rational(1, 2), sp.Rational(-1, 3), sp.Rational(2, 5), sp.Rational(-3, 2), sp.Rational(1, 4)]
ak_c = [sp.Rational(-2, 3), sp.Rational(1, 5), sp.Rational(3, 4), sp.Rational(1, 2), sp.Rational(-1, 7)]
al = aff_sym(al_c)
ak = aff_sym(ak_c)
resA5 = sp.simplify(moyal(al, ak, th, 2) - moyal(ak, al, th, 2)
                    - I * sum(th[a, b] * al_c[a] * ak_c[b] for a in range(4) for b in range(4)))
ok("A5  [a^l,a^k]_star = i th0^{mn} da^l_m da^k_n, generic affine a", resA5 == 0,
   "residual %s" % resA5)
# and it is CONSTANT (the payload's vanishing middle term needs this)
resA5c = sp.simplify(sp.diff(moyal(al, ak, th, 2) - moyal(ak, al, th, 2), Y[0]))
ok("A5c [a^l,a^k]_star constant for affine a (d/dy^0 = 0)", resA5c == 0,
   "derivative %s" % resA5c)

# A6: sandwich identity z^{lk} - z^{kl} = (theta_0^T F theta_0)^{lk}, generic affine A
# a^k = theta_0^{k alpha} A_alpha  =>  in matrix form a = theta_0 @ A with A affine
Gam = sp.Matrix([[sp.Symbol("G%d%d" % (a, b)) for b in range(4)] for a in range(4)])
A0 = [sp.Symbol("A0_%d" % i) for i in range(4)]
Avec = vec(A0) + Gam * vec(Y)                 # A_alpha(y) = A0_alpha + Gamma_{alpha beta} y^beta
aVec = th * Avec                              # a^l = theta_0^{l alpha} A_alpha
# z^{lk} = (theta_0 da^k)^l :  z^{lk} = sum_m th[l][m] * d a^k / d y^m
# Corpus convention (appH L4187, L4191-4193): z^{lk} = (theta_0 partial a^k)^l,
#   i.e. z^{lk} = sum_m theta_0^{l m} (partial_m a^k), theta_0 in the FIRST slot
#   acting on the gradient column; and (theta_0^T F theta_0)^{lk} = theta_0^{m l}
#   F_{mn} theta_0^{n k} with the corpus F = dA, F_{mn} = d_m A_n - d_n A_m.
#   With a = theta_0 A the identity holds coefficientwise for GENERIC constant
#   antisymmetric theta_0: the LHS coefficient of Gamma[alpha,m] is
#   theta_0^{l m} theta_0^{k alpha} - theta_0^{k m} theta_0^{l alpha}, and the
#   RHS expands via theta_0^{m l} = -theta_0^{l m}, F = Gamma^T - Gamma to the
#   same expression.  CTRL-A6 (second slot) and CTRL-A6b (wrong F sign) pin both
#   conventions; the std witness theta_0^{01}=theta_0^{23}=1 alone cannot see
#   the difference, which lives in products such as th03*th12.
thT = th.T
Z = []
for l in range(4):
    row = []
    for k in range(4):
        dadk = sp.Matrix([[sp.diff(aVec[k], Y[m]) for m in range(4)]]).T  # column
        row.append(sp.simplify((th * dadk)[l]))
    Z.append(row)
Z = sp.Matrix(Z)
# Corpus F = dA:  F_{mu nu} = partial_mu A_nu - partial_nu A_mu
#   = Gamma[nu, mu] - Gamma[mu, nu],  i.e. F = Gam^T - Gam in this encoding.
F = Gam.T - Gam
sand6 = thT * F * th          # (theta_0^T F theta_0)^{lk}
resA6 = sp.simplify(Z - Z.T - sand6)
ok("A6  sandwich z^{lk}-z^{kl} = (theta_0^T F theta_0)^{lk}, generic affine A",
   matz(resA6), "residual entry (0,1): %s" % resA6[0, 1])
# both sides constant for affine A (2-point equality, exact rational Gamma)
Gam_r = sp.Matrix([[sp.Rational(1, 2), sp.Rational(-1, 3), 0, sp.Rational(1, 4)],
                   [0, sp.Rational(1, 5), sp.Rational(-2, 3), 0],
                   [sp.Rational(1, 6), 0, sp.Rational(-1, 2), sp.Rational(2, 3)],
                   [0, sp.Rational(3, 4), 0, sp.Rational(1, 7)]])
Avec_r = vec(A0).subs({A0[i]: sp.Rational(i + 1, 3) for i in range(4)}) + Gam_r * vec(Y)
# use std_th0 for the rational witness to keep arithmetic exact and legible
th_r = std_th0()
aVec_r = th_r * (vec(A0).subs({A0[i]: sp.Rational(i + 1, 3) for i in range(4)}) + Gam_r * vec(Y))
pts = [sp.zeros(4, 1), vec([sp.Rational(1, 2), sp.Rational(-1, 3), sp.Rational(2, 5), sp.Rational(-1, 7)])]
const_ok = True
for l in range(4):
    for k in range(4):
        zz = (th_r * sp.Matrix([[sp.diff(aVec_r[k], Y[m]) for m in range(4)]]).T)[l]
        vals = [zz.subs({Y[i]: p[i] for i in range(4)}) for p in pts]
        if sp.simplify(vals[0] - vals[1]) != 0:
            const_ok = False
ok("A6c sandwich (and hence the eps-part of c^{lk}) CONSTANT for affine A", const_ok)

# A7: ad-truncation for affine X_l:  [X_l, psi]_star = i theta_0^{mn} d_m X_l d_n psi,
# generic cubic psi (recorded at appH L2290 for degree <= 2; affine is the degree-1 case)
psi3 = (Y[0] ** 3 * sp.Rational(1, 3) - Y[1] ** 2 * Y[2] + Y[0] * Y[3] ** 2
        + sp.Rational(1, 2) * Y[1] * Y[2] * Y[3] - Y[0] ** 2 + Y[2])
Xl = Y[1] + sp.Rational(2, 5) * (Y[0] + sp.Rational(1, 2) * Y[3])   # affine X_l
resA7 = sp.simplify(moyal(Xl, psi3, th, 3) - moyal(psi3, Xl, th, 3)
                    - I * sum(th[a, b] * sp.diff(Xl, Y[a]) * sp.diff(psi3, Y[b])
                              for a in range(4) for b in range(4)))
ok("A7  [X_l, psi]_star = i th0^{mn} d_m X_l d_n psi, affine X_l, cubic psi", resA7 == 0,
   "residual %s" % sp.simplify(resA7))
# recorded plane-wave datum follows: ad_{y^l} e^{ik.y} = p_l e^{ik.y}, p = -theta_0 k
resD = sp.simplify(moyal(Y[1], pw, th, 1) - moyal(pw, Y[1], th, 1)
                   - (-vk[1]) * pw)
ok("A7p recorded datum ad_{y^l} e^{ik.y} = p_l e^{ik.y}, p = -th0 k (appH L4212)",
   resD == 0, "residual %s" % sp.simplify(resD))

# ---- positive controls for group A (must FIRE) ----
# CTRL-A1: wrong shift sign in the first slot fails for generic affine g
rhs1_bad = plane(kc) * gaff.subs({Y[i]: Y[i] + vk[i] / 2 for i in range(4)})
ctrl("A1 wrong-shift-sign control fires", sp.simplify(ser1 - sp.expand(rhs1_bad)) != 0)
# CTRL-A2: wrong shift sign in the second slot fails
rhs2_bad = plane(kc) * gaff.subs({Y[i]: Y[i] - vk[i] / 2 for i in range(4)})
ctrl("A2 wrong-shift-sign control fires", sp.simplify(ser2 - sp.expand(rhs2_bad)) != 0)
# CTRL-A3: wrong sign of p fails
ctrl("A3 wrong-p-sign control fires", sp.simplify(lhsA3 - plane(kc) * sum(grad_g[i] * vk[i] for i in range(4))) != 0)
# CTRL-A4: non-constant g is NOT central (A4 is not vacuous)
quad = Y[0] ** 2 + sp.Rational(1, 3) * Y[1] * Y[2]
ctrl("A4 constant-centrality control fires (quadratic g not central)",
     sp.simplify(moyal(quad, pw, th, 2) - moyal(pw, quad, th, 2)) != 0)
# CTRL-A5: affine scope is load-bearing: for CUBIC a the identity [a,a]_star = i th0 da da FAILS
ac3 = aff_sym(al_c) + sp.Rational(1, 4) * (Y[0] ** 2 * Y[1] - Y[2] * Y[3] ** 2)
bc3 = aff_sym(al_c) + sp.Rational(1, 3) * (Y[0] * Y[2] ** 2 - Y[1] ** 3 + Y[3] ** 2 * Y[0])
# cubic-cubic: the n=3 Moyal term of the commutator is nonzero (it is
# 2*(i/2)^3/3! * theta-theta-theta d^3 ac3 d^3 bc3; the n=2 term cancels by
# relabelling for ANY pair), so the affine identity must fail.  With an
# affine second argument the n=3 term vanishes identically and the control
# would be vacuous.
res5bad = sp.simplify(moyal(ac3, bc3, th, 3) - moyal(bc3, ac3, th, 3)
                      - I * sum(th[a, b] * sp.diff(ac3, Y[a]) * sp.diff(bc3, Y[b])
                                for a in range(4) for b in range(4)))
ctrl("A5 affine-scope control fires (cubic-cubic [.,.]_star breaks i th0 da db)",
     res5bad != 0)
# CTRL-A6: the slot convention is pinned: building z^{lk} with theta_0 in the
# SECOND slot, z^{lk} = sum_m theta_0^{m l} d_m a^k, breaks the identity
# for generic Gamma (the two sides then differ by 2*(theta_0^T F theta_0)^{lk}).
Zbad = sp.Matrix(4, 4, lambda l, k: sp.simplify(
    (thT * sp.Matrix([[sp.diff(aVec[k], Y[m]) for m in range(4)]]).T)[l]))
ctrl("A6 second-slot control fires", sp.simplify(Zbad - Zbad.T - sand6) != 0)
# CTRL-A6b: the sign of F is pinned: F = Gam - Gam^T (negative of dA) breaks it
sand6bad = thT * (Gam - Gam.T) * th
ctrl("A6 F-sign control fires", sp.simplify(Z - Z.T - sand6bad) != 0)

# ==========================================================================
# GROUP B -- constant-coefficient reduction, positivity, recursion, criterion
# ==========================================================================
hdr("B1  reduction: Pi_X(k) = k^T M(eps) k vs the recorded P_0/P_1/P_2 data (EXACT)")

# generic symbolic data
Da = sp.Matrix([[sp.Symbol("Da%d%d" % (a, b)) for b in range(4)] for a in range(4)])
Wd = sp.diag(*[sp.Symbol("w%d" % i, positive=True) for i in range(4)])
thg = sym_th0()

Bm = (sp.eye(4) + EPS * Da) * thg                 # B(eps) = (1+eps Da) theta_0
Mm = sp.expand(Bm.T * Wd * Bm)                    # M(eps) = B^T W B
M0 = mcoeff(Mm, 0)
M1 = mcoeff(Mm, 1)
M2 = mcoeff(Mm, 2)

# recorded-plane-wave side, encoded from appH L4196-4225 via the group-A rules:
#   p = -theta_0 k ;  ad_{y^l} -> p_l ;  ad_{a^l} -> u_l = -(Da theta_0 k)_l (A3/A7)
#   P_0 action: sum_l w_l p_l^2
#   P_1 action: sum_l w_l (p_l u_l + u_l p_l) = 2 sum_l w_l p_l u_l   (c-term vanishes: A4c)
#   P_2 action: sum_l w_l u_l^2                                        (2nd term vanishes: A5c+A4c)
kg = vec(K)
p_m = -(thg * kg)                                  # p = -theta_0 k
u_m = -(Da * thg * kg)                             # u = -Da theta_0 k
Wm = sp.diag(*[sp.Symbol("w%d" % i, positive=True) for i in range(4)])
corpus_P0_mat = sp.expand(p_m.T * Wm * p_m)        # quadratic form in k
corpus_P1_mat = sp.expand(2 * (p_m.T * Wm * u_m))
corpus_P2_mat = sp.expand(u_m.T * Wm * u_m)
# each corpus side is a quadratic form k^T (matrix) k; extract the matrices
def qform_mat(expr, kvars):
    """Extract the symmetric coefficient matrix of a quadratic form in kvars."""
    n = len(kvars)
    Mat = sp.zeros(n, n)
    for a in range(n):
        for b in range(n):
            d2 = sp.diff(expr, kvars[a], kvars[b]) / 2
            Mat[a, b] = sp.expand(d2)
    return Mat

cP0 = qform_mat(corpus_P0_mat[0], K)
cP1 = qform_mat(corpus_P1_mat[0], K)
cP2 = qform_mat(corpus_P2_mat[0], K)
ok("B1a eps^0: recorded P_0 multiplier matrix = theta_0^T W theta_0",
   matz(cP0 - M0),
   "residual (0,1): %s" % sp.simplify((cP0 - M0)[0, 1]))
ok("B1b eps^1: recorded P_1 multiplier matrix = theta_0^T(Da^T W + W Da)theta_0",
   matz(cP1 - M1),
   "residual (0,1): %s" % sp.simplify((cP1 - M1)[0, 1]))
ok("B1c eps^2: recorded P_2 multiplier matrix = theta_0^T Da^T W Da theta_0",
   matz(cP2 - M2),
   "residual (0,1): %s" % sp.simplify((cP2 - M2)[0, 1]))
# M(eps) = K_w + eps M_1 + eps^2 M_2 with the closed forms
M1cf = sp.expand(thg.T * (Da.T * Wd + Wd * Da) * thg)
M2cf = sp.expand(thg.T * Da.T * Wd * Da * thg)
ok("B1d M(eps) = K_w + eps M_1 + eps^2 M_2, M_i the closed forms",
   matz(M1 - M1cf) and matz(M2 - M2cf))
# K_w positive definite as a polynomial: det(theta_0) != 0 for generic antisym th0
det_th = sp.factor(sp.det(thg))
ok("B1e det(theta_0) is a nonzero polynomial for generic antisym theta_0",
   det_th != 0 and sp.simplify(det_th) != 0, "det = %s" % det_th)

hdr("B2  positivity structure (EXACT identities + rational witnesses)")
xs = vec([sp.Symbol("x%d" % i) for i in range(4)])
Bg = sp.Matrix([[sp.Symbol("B%d%d" % (a, b)) for b in range(4)] for a in range(4)])
Wg = sp.diag(*[sp.Symbol("v%d" % i, positive=True) for i in range(4)])
Mg = Bg.T * Wg * Bg
cong = sp.expand((xs.T * Mg * xs)[0] - ((Bg * xs).T * Wg * (Bg * xs))[0])
ok("B2a congruence x^T M x = (Bx)^T W (Bx), generic B, W > 0", cong == 0,
   "residual %s" % cong)
ok("B2b M symmetric for symmetric W", matz(Mg - Mg.T))

# rational witness sweep: M(eps) positive definite iff det(1+eps Da) != 0
def to_float(Mx):
    if isinstance(Mx, np.ndarray):
        return Mx.astype(float)
    return np.array(Mx.evalf(), dtype=float)

def eigenvalues(Mx):
    return np.linalg.eigvalsh((to_float(Mx) + to_float(Mx).T) / 2)

rng = np.random.default_rng(348)
pool = [0.0, 0.1, -0.1, 0.5, -0.5, 2.0, -2.0, 1.0, -1.0]
Wsets = [("I", np.eye(4)),
         ("diag1234", np.diag([1.0, 2.0, 3.0, 4.0])),
         ("diag05-4", np.diag([0.5, 1.0, 2.0, 4.0]))]
ths = [("std", to_float(std_th0())), ("2std", 2.0 * to_float(std_th0())),
       ("alt", to_float(alt_th0()))]
S4 = np.zeros((4, 4))
for i in range(4):
    S4[i, (i + 1) % 4] = 1.0
Da_sets = [("0.2S4", 0.2 * S4), ("0.7S4", 0.7 * S4), ("1.3S4", 1.3 * S4)]
for r in range(3):
    Da_sets.append(("rand%d" % r, np.array([[pool[int(rng.integers(len(pool)))]
                                             for _ in range(4)] for _ in range(4)])))
eps_test = [0.3, 0.7, 1.0]
n_wit = 0
pos_fail = []
kw_fail = []
for wn, Wf in Wsets:
    for tn, thf in ths:
        Kw = thf.T @ Wf @ thf
        ev = eigenvalues(Kw)
        if ev[0] <= 0:
            kw_fail.append((wn, tn, ev[0]))
        for dn, Daf in Da_sets:
            for ep in eps_test:
                Bf = (np.eye(4) + ep * Daf) @ thf
                Mf = Bf.T @ Wf @ Bf
                d = np.linalg.det(np.eye(4) + ep * Daf)
                evM = eigenvalues(Mf)
                n_wit += 1
                if (evM[0] > 1e-12) != (abs(d) > 1e-9):
                    pos_fail.append((wn, tn, dn, ep, evM[0], d))
ok("B2c K_w = theta_0^T W theta_0 positive definite on the whole witness grid",
   not kw_fail, "failures: %r" % kw_fail[:3])
ok("B2d M(eps) positive definite iff det(1+eps Da) != 0 on %d witnesses" % n_wit,
   not pos_fail, "failures: %r" % pos_fail[:3])
# singular rational witness: Da = -diag(1,0,0,0), eps = 1: det = 0, Pi_X(e_1) = 0
thr = std_th0()
Dar = sp.diag(-1, 0, 0, 0)
Wr = sp.eye(4)
Br = (sp.eye(4) + Dar) * thr
Mr = sp.expand(Br.T * Wr * Br)
e1 = sp.Matrix([0, 1, 0, 0])
det1 = sp.det(sp.eye(4) + Dar)
pi_e1 = sp.simplify((e1.T * Mr * e1)[0])
ok("B2e singular witness: det(1+eps Da) = 1-eps vanishes at eps=1 and "
   "Pi_X(e_1;1) = 0 exactly", det1.subs(EPS, 1) == 0 and pi_e1 == 0,
   "det(1)=%s pi(e_1)=%s" % (det1.subs(EPS, 1), pi_e1))

hdr("B3  multiplier positivity bound (NUM on witness grid)")
nu_grid = rng.standard_normal((4000, 4))
nu_grid /= np.linalg.norm(nu_grid, axis=1, keepdims=True)
worst = None
for wn, Wf in Wsets:
    for tn, thf in ths:
        for dn, Daf in Da_sets:
            for ep in eps_test:
                Bf = (np.eye(4) + ep * Daf) @ thf
                Mf = (Bf.T @ Wf @ Bf + (Bf.T @ Wf @ Bf).T) / 2
                evM = eigenvalues(Mf)
                if evM[0] <= 0:
                    continue
                vals = np.einsum("ij,jk,ik->i", nu_grid, Mf, nu_grid)
                if worst is None or vals.min() < worst:
                    worst = vals.min()
ok("B3  Pi_X(nu) >= lambda_min(M(eps)) > 0 on the sphere grid (min ratio %.4f)" % worst,
   worst > 1e-6, "min %.3e" % worst)

hdr("B4  recorded recursion = exact Taylor coefficients of 1/Pi_X (EXACT)")
Ls, p1s, p2s = sp.symbols("L pi1 pi2")
q = {0: 1 / Ls}
for n in range(1, 7):
    q[n] = sp.simplify(-(p1s * q.get(n - 1, 0) + p2s * q.get(n - 2, 0)) / Ls)
taylor = sp.series(1 / (Ls + EPS * p1s + EPS ** 2 * p2s), EPS, 0, 7).removeO()
tc = [sp.simplify(taylor.coeff(EPS, n)) for n in range(7)]
ok("B4a recursion q_n = [eps^n] 1/(L+eps pi1+eps^2 pi2), n=0..6, formal symbols",
   all(sp.simplify(q[n] - tc[n]) == 0 for n in range(7)),
   "mismatch at n=%d" % next((n for n in range(7) if sp.simplify(q[n] - tc[n]) != 0), -1))
ok("B4b P_X * sum_{n<=6} eps^n q_n = 1 + O(eps^7) as formal series",
   sp.simplify(sp.expand((Ls + EPS * p1s + EPS ** 2 * p2s)
                         * sum(EPS ** n * q[n] for n in range(7)) - 1).coeff(EPS, 6)) == 0
   and all(sp.simplify(sp.expand((Ls + EPS * p1s + EPS ** 2 * p2s)
                                 * sum(EPS ** m * q[m] for m in range(7)) - 1).coeff(EPS, n)) == 0
           for n in range(7)),
   "low-order residual nonzero")
ok("B4c Q_1 = -Q_0 P_1 Q_0 and Q_2 = Q_0 P_1 Q_0 P_1 Q_0 - Q_0 P_2 Q_0 (recorded L4222-4225)",
   sp.simplify(q[1] - (-(1 / Ls) * p1s * (1 / Ls))) == 0
   and sp.simplify(q[2] - ((1 / Ls) * p1s * (1 / Ls) * p1s * (1 / Ls)
                           - (1 / Ls) * p2s * (1 / Ls))) == 0)

hdr("B5  recorded plane-wave data (EXACT)")
# L(k) = sum_l p_l^2 w_l = k^T K_w k, p = -theta_0 k, K_w = theta_0^T w theta_0
kw_g = thg.T * Wd * thg
Lk = sp.expand((kg.T * kw_g * kg)[0])
Lsum = sp.expand(sum(Wd[i, i] * p_m[i] ** 2 for i in range(4)))
ok("B5  sum_l w_l p_l^2 = k^T K_w k with p = -theta_0 k, K_w = theta_0^T w theta_0",
   sp.simplify(Lk - Lsum) == 0, "residual %s" % sp.simplify(Lk - Lsum))

hdr("B6/B7  convergence criterion: mechanism + witnesses W1 W2 W3")

def crit_mats(thf, Wf, Daf):
    """Exact-rational or float matrices M_1, M_2, K_w from the closed forms."""
    M1f = thf.T @ (Daf.T @ Wf + Wf @ Daf) @ thf
    M2f = (Daf @ thf).T @ Wf @ (Daf @ thf)
    Kf = thf.T @ Wf @ thf
    return M1f, M2f, Kf

def spec_rad(Mf):
    return float(np.max(np.abs(np.linalg.eigvalsh((Mf + Mf.T) / 2))))

def lmin(Mf):
    return float(np.linalg.eigvalsh((Mf + Mf.T) / 2)[0])

def grid_speadiff(Mf, grid):
    vals = np.einsum("ij,jk,ik->i", grid, Mf, grid)
    return float(np.max(np.abs(vals)))

# S_i = spectral radius of M_i equals max_{|nu|=1} |pi_i(nu)| (Rayleigh): check
# the identity numerically on a fine grid, with teeth (a wrong matrix fails it).
grid = rng.standard_normal((6000, 4))
grid /= np.linalg.norm(grid, axis=1, keepdims=True)
thf = to_float(std_th0())
Wf = np.eye(4)
sre_ok = True
for t in (0.2, 0.7, 1.3):
    M1f, M2f, _ = crit_mats(thf, Wf, t * S4)
    for Mf in (M1f, M2f):
        rho = spec_rad(Mf)
        gmax = grid_speadiff(Mf, grid)
        if not (gmax <= rho * (1 + 1e-12) and gmax >= 0.98 * rho):
            sre_ok = False
ok("B6a S_i = max_{|nu|=1}|pi_i(nu)| = spectral radius of M_i (grid check, 3 scales)", sre_ok)
# teeth: the Rayleigh pairing S_i <-> pi_i is not vacuous -- M_2's grid sup
# differs from M_1's spectral radius, so B6a's comparison can fail.
M1f_t, M2f_t, _ = crit_mats(thf, Wf, 0.2 * S4)
ctrl("B6b M_2 grid sup vs M_1 spectral radius differ (Rayleigh pairing has teeth)",
     abs(grid_speadiff(M2f_t, grid) - spec_rad(M1f_t)) > 1e-9)

def root_rate(thf, Wf, Daf, ep, grid, nmax=15):
    """Root-test diagnostic for the recorded recursion at the given eps:
    rho = eps * max over grid of |q_nmax|^(1/nmax), an estimate of eps/r*(nu)
    (r* = nearest root modulus).  The sup of successive RATIOS is NOT a
    diagnostic here: for complex root pairs q_n ~ R^-n cos(n theta + phi) and
    the ratio spikes where the cosine nearly vanishes even though the series
    converges geometrically; the n-th root smooths the oscillation because
    |cos|^(1/n) -> 1.  Returns (rho, max |eps^n q_n|)."""
    Kf = (thf.T @ Wf @ thf)
    Kf = (Kf + Kf.T) / 2
    M1f = (thf.T @ (Daf.T @ Wf + Wf @ Daf) @ thf)
    M1f = (M1f + M1f.T) / 2
    M2f = ((Daf @ thf).T @ Wf @ (Daf @ thf))
    M2f = (M2f + M2f.T) / 2
    L = np.einsum("ij,jk,ik->i", grid, Kf, grid)
    p1 = np.einsum("ij,jk,ik->i", grid, M1f, grid)
    p2 = np.einsum("ij,jk,ik->i", grid, M2f, grid)
    qs = [np.ones_like(L) / L]                      # q_0 = 1/L
    for n in range(1, nmax + 1):
        prev2 = qs[n - 2] if n >= 2 else 0.0
        qs.append(-(p1 * qs[n - 1] + p2 * prev2) / L)
    rho = float(ep * np.max(np.abs(qs[nmax]) ** (1.0 / nmax)))
    tmag = float(np.max(np.abs(ep ** nmax * qs[nmax])))
    return rho, tmag

def rstar_grid(thf, Wf, Daf, grid):
    """Grid estimate of the sharp radius: min over grid of min |root| of
    pi_2 eps^2 + pi_1 eps + L = 0.  Upper estimate of the true infimum;
    convergence is certified by the measured decay, not by this number."""
    Kf = (thf.T @ Wf @ thf); Kf = (Kf + Kf.T) / 2
    M1f = (thf.T @ (Daf.T @ Wf + Wf @ Daf) @ thf); M1f = (M1f + M1f.T) / 2
    M2f = ((Daf @ thf).T @ Wf @ (Daf @ thf)); M2f = (M2f + M2f.T) / 2
    L = np.einsum("ij,jk,ik->i", grid, Kf, grid)
    p1 = np.einsum("ij,jk,ik->i", grid, M1f, grid)
    p2 = np.einsum("ij,jk,ik->i", grid, M2f, grid)
    best = np.inf
    for i in range(len(grid)):
        if abs(p2[i]) < 1e-14:
            continue
        disc = p1[i] ** 2 - 4 * p2[i] * L[i]
        if disc >= 0:
            r1 = (-p1[i] + np.sqrt(disc)) / (2 * p2[i])
            r2 = (-p1[i] - np.sqrt(disc)) / (2 * p2[i])
            best = min(best, abs(r1), abs(r2))
        else:
            best = min(best, np.sqrt(L[i] / p2[i]))
    return float(best)

# ---- W1: criterion SATISFIED (t = 0.2, eps = 0.3, W = I, theta_std) ----
Daf1 = 0.2 * S4
M1f, M2f, Kf = crit_mats(thf, Wf, Daf1)
S1, S2, lm = spec_rad(M1f), spec_rad(M2f), lmin(Kf)
crit1 = 0.3 * S1 + 0.09 * S2
ok("W1a criterion eps*S_1 + eps^2*S_2 < lambda_min(K_w): %.4f < %.4f (S_1=%.3f S_2=%.3f)"
   % (crit1, lm, S1, S2), crit1 < lm)
ok("W1b analytic sharp radius of the shift family r* = 1/t = 5.0; grid estimate %.3f"
   % rstar_grid(thf, Wf, Daf1, grid[:2000]),
   abs(rstar_grid(thf, Wf, Daf1, grid[:2000]) - 5.0) < 0.05)
w1, tm1 = root_rate(thf, Wf, Daf1, 0.3, grid[:1500])
ok("W1c series converges: root-test rate eps*|q_15|^(1/15) sup %.4f < 1 "
   "(Neumann bound %.4f, asymptotic rate t*eps = %.2f, max term %.2e)"
   % (w1, crit1 / lm, 0.2 * 0.3, tm1), w1 < 1.0)

# ---- W2: criterion FAILS but the series still converges (sufficient, not necessary) ----
Daf2 = 0.7 * S4
M1f, M2f, Kf = crit_mats(thf, Wf, Daf2)
S1, S2, lm = spec_rad(M1f), spec_rad(M2f), lmin(Kf)
crit2 = 1.0 * S1 + 1.0 * S2
ok("W2a Neumann criterion FAILS at t=0.7, eps=1: %.4f >= %.4f" % (crit2, lm), crit2 >= lm)
r2 = rstar_grid(thf, Wf, Daf2, grid[:2000])
ok("W2b sharp radius grid estimate %.4f = 1/t = %.4f > eps = 1" % (r2, 1 / 0.7), r2 > 1.0)
w2, tm2 = root_rate(thf, Wf, Daf2, 1.0, grid[:1500])
ok("W2c series still converges: root-test rate eps*|q_15|^(1/15) sup %.4f < 1 "
   "(asymptotic rate t*eps = 0.70, max term %.2e)" % (w2, tm2), w2 < 1.0)

# ---- W3: both fail and the resolvent is SINGULAR (exact rational core) ----
thr3 = std_th0()
Dar3 = sp.diag(-1, 0, 0, 0)
Wr3 = sp.eye(4)
M1e = sp.expand(thr3.T * (Dar3.T * Wr3 + Wr3 * Dar3) * thr3)
M2e = sp.expand((Dar3 * thr3).T * Wr3 * (Dar3 * thr3))
Kwe = thr3.T * Wr3 * thr3
e1 = sp.Matrix([0, 1, 0, 0])
Le = sp.simplify((e1.T * Kwe * e1)[0])
p1e = sp.simplify((e1.T * M1e * e1)[0])
p2e = sp.simplify((e1.T * M2e * e1)[0])
ok("W3a exact data at k = e_1: L = 1, pi_1 = -2, pi_2 = 1",
   Le == 1 and p1e == -2 and p2e == 1, "got %s %s %s" % (Le, p1e, p2e))
d_eps = sp.expand(Le + EPS * p1e + EPS ** 2 * p2e)
ok("W3b Pi_X(e_1; eps) = (1-eps)^2 exactly: double root AT eps = 1",
   sp.simplify(d_eps - (1 - EPS) ** 2) == 0, "d = %s" % d_eps)
q3 = {0: sp.Integer(1)}
for n in range(1, 9):
    q3[n] = sp.simplify(-(p1e * q3[n - 1] + p2e * q3.get(n - 2, 0)) / Le)
ok("W3c recursion terms q_n(e_1) = n+1 (Taylor of 1/(1-eps)^2): the series DIVERGES at eps=1",
   all(q3[n] == n + 1 for n in range(9)), "q = %s" % [q3[n] for n in range(9)])
S1e, S2e = spec_rad(to_float(M1e)), spec_rad(to_float(M2e))
crit3 = S1e + S2e
ok("W3d Neumann criterion fails at the singular witness: S_1+S_2 = %.3f >= 1" % crit3,
   crit3 >= 1.0)
ok("W3e det(1+eps Da) = 1-eps vanishes at eps=1 (singular resolvent; cf. B2e)",
   sp.det(sp.eye(4) + EPS * Dar3).subs(EPS, 1) == 0)

# ---- CTRL-B: positive controls (must FIRE) ----
# wrong transpose layout: M_bad = theta_0^T (1+eps Da) W (1+eps Da)^T theta_0
# non-symmetric D: the eps^1 coefficient of M(eps) = B^T W B is layout-INVARIANT
# ((I+eD)^T = I+eD^T gives theta^T(D^T W + W D)theta in both layouts), so the
# layouts differ first at eps^2: theta^T D^T W D theta vs theta^T D W D^T theta.
Dqr = sp.Matrix([[0, 1, 0, 0], [0, 0, 2, 0], [0, 0, 0, 3], [4, 0, 0, 0]])
thqr = std_th0()
Wqr = sp.diag(sp.Rational(1, 2), 1, 2, sp.Rational(1, 4))
Mgood = sp.expand(((sp.eye(4) + EPS * Dqr) * thqr).T * Wqr * ((sp.eye(4) + EPS * Dqr) * thqr))
Mbad2 = sp.expand(thqr.T * (sp.eye(4) + EPS * Dqr) * Wqr * (sp.eye(4) + EPS * Dqr).T * thqr)
ctrl("B-CTRL wrong-transpose layout gives a different eps^2 coefficient",
     not matz(mcoeff(Mgood, 2) - mcoeff(Mbad2, 2)))
# wrong p sign breaks the recorded P_1 = M_1 identity (B1b has teeth against it)
M1r = mcoeff(Mgood, 1)
Kvec = vec(K)
p_good = -(thqr * Kvec)
p_bad = thqr * Kvec
u_common = -(Dqr * thqr * Kvec)
cP1_good = qform_mat(sp.expand((2 * (p_good.T * Wqr * u_common))[0]), K)
cP1_bad = qform_mat(sp.expand((2 * (p_bad.T * Wqr * u_common))[0]), K)
ok("B-CTRLp the good p sign reproduces M_1 (control precondition)",
   matz(cP1_good - M1r))
ctrl("B-CTRL wrong p sign breaks the P_1 = M_1 identity",
     not matz(cP1_bad - M1r))
# recursion vacuity: perturbing q_3 breaks the Taylor agreement
ctrl("B-CTRL recursion vacuity: q_3 + 1/7 breaks the Taylor agreement",
     sp.simplify(q[3] + sp.Rational(1, 7) - tc[3]) != 0)
# negative weight: positivity check must be able to fail
Wneg = sp.diag(-1, 1, 1, 1)
Kneg = sp.expand(thqr.T * Wneg * thqr)
ctrl("B-CTRL negative weight makes K_w indefinite (positivity check has teeth)",
     eigenvalues(Kneg)[0] < 0)
# criterion checker returns False on W3 (not vacuously True)
ctrl("B-CTRL criterion checker returns False on the W3 witness", crit3 >= 1.0)

# ==========================================================================
# GROUP C -- beyond the affine class: exact structural obstruction (EXACT)
#             + quantitative wave-packet witness (NUM)
# ==========================================================================
hdr("C1  c^{lk} is NONCONSTANT for quadratic dressing (exact rational, two points)")

# quadratic witness a^l = (1/2) y^T C^l y, C^l symmetric rational, generic
Cls = [sp.Matrix([[2, sp.Rational(1, 2), 0, 0],
                  [sp.Rational(1, 2), -1, 0, sp.Rational(1, 3)],
                  [0, 0, sp.Rational(3, 2), sp.Rational(-1, 4)],
                  [0, sp.Rational(1, 3), sp.Rational(-1, 4), 1]]),
       sp.Matrix([[1, 0, sp.Rational(1, 2), 0],
                  [0, sp.Rational(-1, 2), 0, sp.Rational(1, 4)],
                  [sp.Rational(1, 2), 0, 2, sp.Rational(-1, 3)],
                  [0, sp.Rational(1, 4), sp.Rational(-1, 3), sp.Rational(1, 2)]]),
       sp.Matrix([[-1, sp.Rational(1, 3), 0, sp.Rational(1, 2)],
                  [sp.Rational(1, 3), 2, sp.Rational(-1, 4), 0],
                  [0, sp.Rational(-1, 4), sp.Rational(1, 2), sp.Rational(1, 3)],
                  [sp.Rational(1, 2), 0, sp.Rational(1, 3), -2]]),
       sp.Matrix([[sp.Rational(1, 2), sp.Rational(-1, 4), 1, 0],
                  [sp.Rational(-1, 4), 1, sp.Rational(1, 3), sp.Rational(-1, 2)],
                  [1, sp.Rational(1, 3), -1, sp.Rational(1, 4)],
                  [0, sp.Rational(-1, 2), sp.Rational(1, 4), sp.Rational(3, 2)]])]
yvec = vec(Y)
aq = sp.Matrix([sp.Rational(1, 2) * (yvec.T * Cls[i] * yvec)[0] for i in range(4)])
thr_c = std_th0()
th_inv = -thr_c                       # theta_0^2 = -I for the std witness
Aq = th_inv * aq                      # A = theta_0^{-1} a  (a = theta_0 A)
# F = dA:  F_{mu nu} = d_mu A_nu - d_nu A_mu
Fq = sp.Matrix(4, 4, lambda m, n: sp.diff(Aq[n], Y[m]) - sp.diff(Aq[m], Y[n]))
sandq = sp.expand(thr_c.T * Fq * thr_c)          # (theta_0^T F theta_0)^{lk}, linear in y
# eps^2 part: [a^l,a^k]_star = i theta_0^{mn} da^l_m da^k_n (exact for quadratic a,
# the n=2 commutator term cancels by the relabelling argument; verified below)
aa_star = []
for l in range(4):
    row = []
    for k in range(4):
        row.append(sp.expand(moyal(aq[l], aq[k], thr_c, 2) - moyal(aq[k], aq[l], thr_c, 2)))
    aa_star.append(row)
aa_star = sp.Matrix(aa_star)
aa_form = sp.Matrix(4, 4, lambda l, k: sp.I * sum(
    thr_c[m, n] * sp.diff(aq[l], Y[m]) * sp.diff(aq[k], Y[n])
    for m in range(4) for n in range(4)))
ok("C1a [a^l,a^k]_star = i th0^{mn} da^l_m da^k_n holds for the quadratic witness "
   "(n=2 commutator term cancels)",
   matz(aa_star - aa_form),
   "residual (0,1): %s" % sp.simplify((aa_star - aa_form)[0, 1]))

y0 = sp.zeros(4, 1)
y1 = vec([sp.Rational(1, 2), sp.Rational(-1, 3), sp.Rational(2, 5), sp.Rational(-1, 7)])


def at(exprs, pt):
    return [sp.simplify(e.subs({Y[i]: pt[i] for i in range(4)})) for e in exprs]


sand_flat = [sandq[l, k] for l in range(4) for k in range(4)]
aa_flat = [aa_star[l, k] for l in range(4) for k in range(4)]
s0, s1 = at(sand_flat, y0), at(sand_flat, y1)
a0, a1 = at(aa_flat, y0), at(aa_flat, y1)
nonconst_sand = sum(1 for j in range(16) if s0[j] != s1[j])
nonconst_aa = sum(1 for j in range(16) if a0[j] != a1[j])
ok("C1b sandwich (theta_0^T F theta_0)^{lk} nonconstant: %d/16 entries differ at "
   "two rational points" % nonconst_sand, nonconst_sand > 0)
ok("C1c [a^l,a^k]_star nonconstant: %d/16 entries differ at two rational points"
   % nonconst_aa, nonconst_aa > 0)
# affine control: the same two-point test returns ZERO difference
al_c2 = [sp.Rational(1, 3), sp.Rational(-2, 5), sp.Rational(1, 7), sp.Rational(3, 2), sp.Rational(-1, 4)]
ak_c2 = [sp.Rational(-1, 2), sp.Rational(2, 3), sp.Rational(-3, 4), sp.Rational(1, 5), sp.Rational(2, 7)]
alaff = aff_sym(al_c2)
akaff = aff_sym(ak_c2)
aAff = sp.Matrix([alaff, akaff,
                  aff_sym([sp.Rational(1, 6), 0, sp.Rational(1, 8), 0, sp.Rational(1, 9)]),
                  aff_sym([0, sp.Rational(-1, 6), 0, sp.Rational(1, 8), sp.Rational(1, 10)])])
AAff = -thr_c * aAff
FAff = sp.Matrix(4, 4, lambda m, n: sp.diff(AAff[n], Y[m]) - sp.diff(AAff[m], Y[n]))
sandAff = sp.expand(thr_c.T * FAff * thr_c)
aaAff = sp.Matrix([[sp.expand(moyal(aAff[l], aAff[k], thr_c, 2)
                              - moyal(aAff[k], aAff[l], thr_c, 2)) for k in range(4)]
                   for l in range(4)])
flatAff = [sandAff[l, k] for l in range(4) for k in range(4)] + \
          [aaAff[l, k] for l in range(4) for k in range(4)]
f0, f1 = at(flatAff, y0), at(flatAff, y1)
ctrl("C1d affine control: the two-point constancy test returns ZERO difference "
     "(nonconstancy above is not an artifact)",
     all(f0[j] == f1[j] for j in range(32)))
# class-boundary witness: constant F does NOT force a affine (pure-gauge cubic a)
phi_q = (Y[0] ** 4 + Y[1] ** 3 * Y[2] + sp.Rational(1, 3) * Y[2] ** 2 * Y[3] ** 2)
gradphi = vec([sp.diff(phi_q, Y[m]) for m in range(4)])
aPure = thr_c * gradphi                    # A = grad(phi): F = 0 exactly
Fpure = sp.Matrix(4, 4, lambda m, n: sp.diff(aPure[n], Y[m]) - sp.diff(aPure[m], Y[n]))
# careful: F = dA with A the gauge potential; here a = theta_0 grad phi plays the
# role of theta_0 A, so the pure-gauge statement is F_grad = 0:
Fgrad = sp.Matrix(4, 4, lambda m, n: sp.diff(gradphi[n], Y[m]) - sp.diff(gradphi[m], Y[n]))
ok("C1e class boundary: a pure-gauge cubic dressing has F = 0 (constant) but is "
   "NOT affine -- the class is stated in a, not in F",
   matz(Fgrad)
   and any(sp.Poly(aPure[l], Y[0], Y[1], Y[2], Y[3]).total_degree() > 1
           for l in range(4)),
   "Fgrad zero? %s" % matz(Fgrad))

hdr("C2  standard symbol of P_1 for quadratic dressing: degree 1 in y (EXACT)")
kc2 = [sp.Rational(1, 10), sp.Rational(2, 10), sp.Rational(3, 10), sp.Rational(4, 10)]
pw2 = plane(kc2)
Wq = [sp.Rational(1, 2), 1, sp.Rational(3, 2), 2]
# P_1 (appH L4199-4201) applied to e^{ik.y}, raw Moyal.  The corpus P_1 uses
# NESTED COMMUTATORS at both ad levels; the n>=2 Moyal terms of the inner
# [a^l,e] cancel in the commutator for quadratic a but must be included in the
# two products (they do not cancel inside [y^l,[a^l,e]]_star before the outer
# commutator is formed -- moyal(...,n) is the truncated PRODUCT, so the
# commutator is formed explicitly here).
sig_parts = []
for l in range(4):
    inner_a = moyal(aq[l], pw2, thr_c, 2) - moyal(pw2, aq[l], thr_c, 2)
    t1 = moyal(Y[l], inner_a, thr_c, 1) - moyal(inner_a, Y[l], thr_c, 1)
    inner_y = moyal(Y[l], pw2, thr_c, 1) - moyal(pw2, Y[l], thr_c, 1)
    t2 = moyal(aq[l], inner_y, thr_c, 2) - moyal(inner_y, aq[l], thr_c, 2)
    t3 = -2 * I * Wq[l] * (moyal(sandq[l, 3], pw2, thr_c, 2) - moyal(pw2, sandq[l, 3], thr_c, 2))
    sig_parts.append(Wq[l] * (t1 + t2) + t3)
sig_q = sp.expand(sum(sig_parts))          # = e^{ik.y} * sigma(y,k), envelope exact
# the degree-1 claim is about the STANDARD SYMBOL sigma = e^{-ik.y} P_1 e^{ik.y}
pw2c = sp.exp(-sp.I * sum(kc2[mu] * Y[mu] for mu in range(4)))
sig_sym = sp.expand(sp.simplify(sig_q * pw2c))
# linearity in y: sigma(y,k) = sigma(0,k) + sum_mu y^mu (sigma(e_mu,k)-sigma(0,k))
sig0 = sp.simplify(sig_sym.subs({Y[i]: 0 for i in range(4)}))
lin = sig0
degs = []
for mu in range(4):
    pt = sp.zeros(4, 1)
    pt[mu] = 1
    smu = sp.simplify(sig_sym.subs({Y[i]: pt[i] for i in range(4)}))
    lin = lin + Y[mu] * sp.simplify(smu - sig0)
    degs.append(sp.simplify(smu - sig0))
res_lin = sp.simplify(sig_sym - sp.expand(lin))
ydep = [d for d in degs if d != 0]
ok("C2a sigma_{P_1}(y,k) = e^{-ik.y}P_1e^{ik.y} is exactly affine-linear in y "
   "for the quadratic witness",
   res_lin == 0, "residual %s" % res_lin)
ok("C2b the y-dependence is nondegenerate (%d/4 directional derivatives nonzero)"
   % len(ydep), len(ydep) > 0)
# affine control: sigma is y-INDEPENDENT for affine dressing
sandA = sp.expand(thr_c.T * (sp.Matrix(
    4, 4, lambda m, n: sp.diff(AAff[n], Y[m]) - sp.diff(AAff[m], Y[n]))) * thr_c)
sig_aff_parts = []
for l in range(4):
    inner_a = moyal(aAff[l], pw2, thr_c, 1) - moyal(pw2, aAff[l], thr_c, 1)
    t1 = moyal(Y[l], inner_a, thr_c, 1) - moyal(inner_a, Y[l], thr_c, 1)
    inner_y = moyal(Y[l], pw2, thr_c, 1) - moyal(pw2, Y[l], thr_c, 1)
    t2 = moyal(aAff[l], inner_y, thr_c, 1) - moyal(inner_y, aAff[l], thr_c, 1)
    t3 = -2 * I * Wq[l] * (moyal(sandA[l, 3], pw2, thr_c, 1) - moyal(pw2, sandA[l, 3], thr_c, 1))
    sig_aff_parts.append(Wq[l] * (t1 + t2) + t3)
sig_aff = sp.expand(sum(sig_aff_parts))
sig_aff_sym = sp.expand(sp.simplify(sig_aff * pw2c))
y_aff_indep = all(sp.simplify(sp.diff(sig_aff_sym, Y[mu])) == 0 for mu in range(4))
ctrl("C2c affine control: sigma_{P_1} is y-independent for affine dressing "
     "(the degree-1 claim is not vacuous)", y_aff_indep)

hdr("C3  composition symbol: P_0^{-1}P_1 has symbol sigma_{P_1}/L, unbounded in y")
Lexpr = (vec(K).T * (std_th0().T * sp.diag(*Wq) * std_th0()) * vec(K))[0]
dL_dy = [sp.simplify(sp.diff(1 / Lexpr, Y[mu])) for mu in range(4)]
ok("C3a 1/L is y-independent: all Moyal correction terms of (1/L) star sigma vanish, "
   "so the composition symbol is the pointwise product sigma/L",
   all(d == 0 for d in dL_dy), "residuals %r" % dL_dy)
# unboundedness: sigma/L evaluated along y = n e_0 grows linearly (exact rational)
kfac = sp.simplify(sig_q.subs({Y[i]: 0 for i in range(4)})) / Lexpr
slope = []
for mu in range(4):
    pt = sp.zeros(4, 1)
    pt[mu] = 1
    slope.append(sp.simplify(sig_q.subs({Y[i]: pt[i] for i in range(4)}) / Lexpr - kfac))
grow = [s for s in slope if s != 0]
ok("C3b sigma_{P_1}/L has a nonzero y-gradient (unbounded polynomial in y at fixed "
   "k != 0): %d/4 directional slopes nonzero" % len(grow), len(grow) > 0)

hdr("C4  wave-packet witness: ||P_1 phi_n||/||phi_n|| grows for quadratic dressing (NUM)")
# phi_n(y) = exp(-|y - 2n e_0|^2/2) exp(i e_1 . y);  P_1 from the recorded
# formula (appH L4199-4201) via the RAW Moyal series (nmax=2 quadratic, 1 affine).
# The norm is a trapezoid on a local grid; the denominator is the exact pi.
# WITNESS only: the load-bearing claims are C1-C3 (exact).
kk0 = [0, 1, 0, 0]


def p1_on_packet(aS, sandM, center, nmax):
    chi = sp.exp(-sp.Rational(1, 2) * sum((Y[i] - center[i]) ** 2 for i in range(4))
                 + sp.I * sum(kk0[i] * Y[i] for i in range(4)))
    parts = []
    for l in range(4):
        inner_a = moyal(aS[l], chi, thr_c, nmax) - moyal(chi, aS[l], thr_c, nmax)
        t1 = moyal(Y[l], inner_a, thr_c, 1) - moyal(inner_a, Y[l], thr_c, 1)
        inner_y = moyal(Y[l], chi, thr_c, 1) - moyal(chi, Y[l], thr_c, 1)
        t2 = moyal(aS[l], inner_y, thr_c, nmax) - moyal(inner_y, aS[l], thr_c, nmax)
        t3 = -2 * I * Wq[l] * (moyal(sandM[l, 3], chi, thr_c, nmax)
                               - moyal(chi, sandM[l, 3], thr_c, nmax))
        parts.append(Wq[l] * (t1 + t2) + t3)
    return sp.expand(sum(parts))


def grid_norm(expr, center, step=0.5, half=6.0):
    g = np.arange(-half, half + 1e-9, step)
    G = np.meshgrid(g, g, g, g, indexing="ij")
    Xg = np.stack([m.ravel() for m in G], axis=1) + np.array(center, dtype=float)
    f = sp.lambdify(Y, expr, "numpy")
    vals = f(*[Xg[:, i] for i in range(4)])
    return float(np.sqrt(np.sum(np.abs(vals) ** 2) * step ** 4))


print("  (C4: building the symbolic packet actions ...)")
sys.stdout.flush()
P1q_list = [p1_on_packet(aq, sandq, [2 * n, 0, 0, 0], 2) for n in range(1, 6)]
P1a_list = [p1_on_packet(aAff, sandAff, [2 * n, 0, 0, 0], 1) for n in range(1, 6)]
print("  (C4: integrating ...)")
sys.stdout.flush()
ratios_q = [grid_norm(P1q_list[n - 1], [2 * n, 0, 0, 0]) / np.pi for n in range(1, 6)]
ratios_a = [grid_norm(P1a_list[n - 1], [2 * n, 0, 0, 0]) / np.pi for n in range(1, 6)]
print("  quadratic ratios  :", ["%.4f" % r for r in ratios_q])
print("  affine   ratios   :", ["%.4f" % r for r in ratios_a])
ok("C4a quadratic dressing: ||P_1 phi_n||/||phi_n|| grows (ratio[5]/ratio[1] = %.2f; "
   "pure linear through the origin gives 5, offset-linear gives less)"
   % (ratios_q[4] / ratios_q[0]),
   ratios_q[4] > 3.0 * ratios_q[0])
dev_a = max(abs(r - ratios_a[0]) for r in ratios_a) / ratios_a[0]
ctrl("C4b affine control: the ratio is n-independent (translation invariance of the "
     "constant-coefficient P_1), max deviation %.2e" % dev_a, dev_a < 0.01)
# grid-convergence diagnostic: step 0.5 vs 0.35 changes the ratio by < 2%
r_half = grid_norm(P1q_list[4], [10, 0, 0, 0], step=0.5) / np.pi
r_fin = grid_norm(P1q_list[4], [10, 0, 0, 0], step=0.35) / np.pi
ok("C4c quadrature converged: |ratio(0.35)-ratio(0.5)|/ratio = %.2e < 0.02"
   % (abs(r_fin - r_half) / r_half), abs(r_fin - r_half) / r_half < 0.02)

# ==========================================================================
# GROUP D -- corpus lineage: every cited string verified against live bytes
# ==========================================================================
hdr("D  corpus lineage (EXACT string searches on the live appH bytes)")
appH = open(os.path.join(ROOT, "chapters", "appH-microscopic-proofs.tex"), "rb").read()
sha = hashlib.sha1(appH).hexdigest()
ok("D0 appH sha1 pin 79bc5d0c...", sha == "79bc5d0cf2ea6bca1fd31d72d9a06948a73df4f3",
   "sha1 %s" % sha)
CITES = [
    (b"P_Xa_k=\\sum_lw_l\\bigl([X_l,[X_l,a_k]]-2\\,[c^{lk},a_l]\\bigr)", "L4175 P_X formula"),
    (b"c^{lk}=\\mathrm i\\epsilon\\,(z^{lk}-z^{kl})+\\epsilon^2[a^l,a^k]_\\star", "L4185 c^{lk}"),
    (b"z^{lk}-z^{kl}=(\\theta_0^{T}F\\theta_0)^{lk}", "L4191 sandwich"),
    (b"Q_n=-Q_0\\bigl(P_1Q_{n-1}+P_2Q_{n-2}\\bigr)", "L4219 state recursion"),
    (b"p=-\\theta_0k", "L4213 p = -theta_0 k"),
    (b"\\mathrm{ad}_{y^l}e^{\\mathrm i k\\cdot y}=p_l\\,e^{\\mathrm i k\\cdot y}", "L4212 plane-wave datum"),
    (b"e^{\\mathrm ia\\cdot y}\\star f=e^{\\mathrm ia\\cdot y}f(y+\\tfrac12\\theta_0a)", "L2307 shift formula"),
    (b"\\mathrm i\\theta_0^{\\alpha\\beta}\\partial_\\alpha\\sigma^\\mu\\,\\partial_\\beta f", "L2290 ad-truncation"),
    (b"\\theta_0^{01}=\\theta_0^{23}=1", "L2318 witness convention"),
]
for c, tag in CITES:
    ok("D1 cited string present once+ (%s)" % tag, appH.count(c) >= 1,
       "NOT FOUND: %r" % c[:50])
ctrl("D-CTRL a perturbed citation is NOT found (search has teeth)",
     appH.count(b"P_Xa_k=\\sum_lw_l\\bigl([X_l,[X_l,a_k]]-3\\,[c^{lk},a_l]\\bigr)") == 0)

# ==========================================================================
print("")
print("checks / controls run : %d" % N[0])
print("failures              : %d" % len(FAILS))
for f_ in FAILS:
    print("   FAILED: %s" % f_)
print("elapsed               : %.1fs" % (time.time() - T0))
if FAILS:
    print("RESULT                : FAIL")
    sys.exit(1)
print("RESULT                : ALL CHECKS AND CONTROLS PASS")
sys.exit(0)
