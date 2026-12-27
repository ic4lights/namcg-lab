"""Proposal 287 r1: normal-dependent boundary densities W(N,N) of improvement form about constant blocks.

Setting (appH, paragraph on the L_UV^2 defect and its preceding paragraph): Poisson limit, Euclidean section eta = 1,
four matrix coordinates, omega closed and nondegenerate, G = omega omega^T, rho = Pf omega > 0, tree-level equation
J^nu = rho^{-1} d_mu(rho G^{mu nu}) = 0, slice Pi = {x^1 = 0} (0-based), p = 0, directions = first-order delta omega
whose two-jet at p is closed, has delta rho = 0 to second order and delta J = 0 to first order at p.

Parts
  A  Lemma W_aniso, independent re-derivation: for a G-traceless symmetric field E on a 3-manifold,
     oint_{dB_l} E(N,N) dA = (4 pi/15) l^4 [nabla^i nabla^j E_ij - (1/3) Ric^ij E_ij](p) + O(l^5), no l^2, l^3 terms.
  B  Classification: algebraic curvature tensors at omega0 invariant under the stabiliser of omega0 in SO(4):
     dimension 4 (S^2(Lambda^2) invariants 5, minus the volume form); Weyl-type (G-Ricci-free) invariants: dimension 2,
     spanned by the Weyl parts W+ and W- of omega+ (x) omega+ and omega- (x) omega-.
  C  Order l^2 lemma: Ric_Y(n,n) must be stationary on ker dPf for every n; checks (i) ker dPf contains delta omega with
     delta G not proportional to G (so Ric_Y = kappa G by unique factorisation), (ii) the joint linear system for
     Y = a I + b (gamma° o G) forces b = 0 and da, db in span(dPf).
  D  Order l^4 at the constant block: the functional delta X[E_W](p), E_W(m,m) = W(n^m, n^m), for
     W = f+ W+ + f- W-, with f+- arbitrary smooth functions of the value of omega (general class: unknowns
     f+-, df+- in R^6) and the covariant class f+-(rho, kappa).  Nullspace over the admissible two-jets.
     Positive control: the column delta R_Pi(p) (zero on admissible jets) must be found null.
     Tooth: without delta J = 0 the control column delta R_Pi(p) is not zero.
Usage: python verify_287.py [seed | b:t1:t2 ...]   (default: seeds 3 11 29 47, rotated blocks r:1:2, r:1:11/10, r:1:100, aligned block b:1:2 (adapted normal))
"""
import sys, random, itertools, time
from fractions import Fraction as Fr
import sympy as sp

T0 = time.time()

# ---------------------------------------------------------------- dual numbers (exact first derivatives)
class D:
    __slots__ = ('a', 'b')
    def __init__(s, a, b=0):
        s.a = Fr(a); s.b = Fr(b)
    def __add__(s, o):
        o = o if isinstance(o, D) else D(o); return D(s.a + o.a, s.b + o.b)
    __radd__ = __add__
    def __sub__(s, o):
        o = o if isinstance(o, D) else D(o); return D(s.a - o.a, s.b - o.b)
    def __rsub__(s, o):
        return D(o) - s
    def __neg__(s):
        return D(-s.a, -s.b)
    def __mul__(s, o):
        o = o if isinstance(o, D) else D(o); return D(s.a * o.a, s.a * o.b + s.b * o.a)
    __rmul__ = __mul__
    def __truediv__(s, o):
        o = o if isinstance(o, D) else D(o)
        return D(s.a / o.a, (s.b * o.a - s.a * o.b) / (o.a * o.a))

R4 = range(4)
PAIRS = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
S = (0, 2, 3)          # slice coordinates; normal coordinate index 1


def perm_sign(p):
    s, p = 1, list(p)
    for i in range(len(p)):
        while p[i] != i:
            j = p[i]; p[i], p[j] = p[j], p[i]; s = -s
    return s


EPS = {}
for p in itertools.permutations(range(4)):
    EPS[p] = perm_sign(p)


def eps(a, b, c, d):
    return EPS.get((a, b, c, d), 0)


def matinv(M):
    n = len(M)
    A = [[M[i][j] for j in range(n)] + [D(1 if i == j else 0) for j in range(n)] for i in range(n)]
    for c in range(n):
        piv = next(r for r in range(c, n) if A[r][c].a != 0)
        A[c], A[piv] = A[piv], A[c]
        pv = A[c][c]
        A[c] = [x / pv for x in A[c]]
        for r in range(n):
            if r != c and (A[r][c].a != 0 or A[r][c].b != 0):
                f = A[r][c]
                A[r] = [A[r][k] - f * A[c][k] for k in range(2 * n)]
    return [row[n:] for row in A]


def pf(w):
    return w[0][1] * w[2][3] - w[0][2] * w[1][3] + w[0][3] * w[1][2]


def geom(w):
    """G, G^{-1}, rho for eta = 1."""
    G = [[sum((w[m][a] * w[n][a] for a in R4), D(0)) for n in R4] for m in R4]
    return G, matinv(G), pf(w)


def hodge(w, Gi, rho):
    # (*w)_{mn} = 1/2 sqrt(G) eps_{mnrs} G^{ra} G^{sb} w_ab, sqrt(G) = rho
    wu = [[sum((Gi[r][a] * Gi[s][b] * w[a][b] for a in R4 for b in R4), D(0)) for s in R4] for r in R4]
    return [[rho * sum((D(eps(m, n, r, s)) * wu[r][s] for r in R4 for s in R4), D(0)) * Fr(1, 2)
             for n in R4] for m in R4]


def kn(h, g):
    """Kulkarni-Nomizu (h o g)_{m a n b} = h_mn g_ab + h_ab g_mn - h_mb g_an - h_an g_mb."""
    return {(m, a, n, b): h[m][n] * g[a][b] + h[a][b] * g[m][n] - h[m][b] * g[a][n] - h[a][n] * g[m][b]
            for m in R4 for a in R4 for n in R4 for b in R4}


def weyl_part(Y, G, Gi):
    """Remove total antisymmetric part, then traces: C = A - 1/2 Ric° o G - R/24 G o G."""
    A = {}
    for idx in itertools.product(R4, repeat=4):
        tot = D(0)
        for p in itertools.permutations(range(4)):
            sg = EPS[p]
            tot = tot + sg * Y[tuple(idx[q] for q in p)]
        A[idx] = Y[idx] - tot * Fr(1, 24)
    Ric = [[sum((Gi[m][n] * A[(m, a, n, b)] for m in R4 for n in R4), D(0)) for b in R4] for a in R4]
    Rs = sum((Gi[a][b] * Ric[a][b] for a in R4 for b in R4), D(0))
    Ro = [[Ric[a][b] - Rs * G[a][b] * Fr(1, 4) for b in R4] for a in R4]
    K1 = kn(Ro, G); K2 = kn(G, G)
    return {k: A[k] - K1[k] * Fr(1, 2) - K2[k] * Rs * Fr(1, 24) for k in A}


def tensor_from_w(w):
    G, Gi, rho = geom(w)
    sw = hodge(w, Gi, rho)
    wp = [[(w[m][n] + sw[m][n]) * Fr(1, 2) for n in R4] for m in R4]
    wm = [[(w[m][n] - sw[m][n]) * Fr(1, 2) for n in R4] for m in R4]
    Yp = {(m, a, n, b): wp[m][a] * wp[n][b] for m in R4 for a in R4 for n in R4 for b in R4}
    Ym = {(m, a, n, b): wm[m][a] * wm[n][b] for m in R4 for a in R4 for n in R4 for b in R4}
    return G, Gi, rho, weyl_part(Yp, G, Gi), weyl_part(Ym, G, Gi)


def electric(W, Gi):
    """E_ij = W(n, e_i, n, e_j) on the slice, n^m n^n = G^{m1} G^{n1} / G^{11}."""
    nn = [[Gi[m][1] * Gi[n][1] / Gi[1][1] for n in R4] for m in R4]
    return [[sum((nn[m][n] * W[(m, S[i], n, S[j])] for m in R4 for n in R4), D(0)) for j in range(3)]
            for i in range(3)]


def kappa_of(w):
    G, Gi, rho = geom(w)
    M = [[sum((Gi[m][a] * w[a][n] for a in R4), D(0)) for n in R4] for m in R4]
    return sum((M[m][a] * M[a][m] for m in R4 for a in R4), D(0))


def wmat(w0, A=None, t=0):
    w = [[D(w0[m][n]) for n in R4] for m in R4]
    if A is not None:
        m, n = PAIRS[A]
        w[m][n] = D(w0[m][n], t); w[n][m] = D(w0[n][m], -t)
    return w


def random_omega(rng):
    while True:
        w = [[Fr(0)] * 4 for _ in R4]
        for (m, n) in PAIRS:
            v = Fr(rng.randint(-7, 7), rng.randint(1, 4))
            w[m][n] = v; w[n][m] = -v
        P = w[0][1] * w[2][3] - w[0][2] * w[1][3] + w[0][3] * w[1][2]
        if P > 0:
            return w

# ---------------------------------------------------------------- polynomial jets of delta omega = dA, A cubic
MON3 = [e for d in range(4) for e in itertools.product(range(4), repeat=4) if sum(e) == d]
MON3 = sorted(set(MON3), key=lambda e: (sum(e), e))
NPAR = 4 * len(MON3)
PIDX = {(mu, e): mu * len(MON3) + k for mu in R4 for k, e in enumerate(MON3)}


def dpoly(poly, k):
    out = {}
    for e, vec in poly.items():
        if e[k] == 0:
            continue
        e2 = list(e); e2[k] -= 1; e2 = tuple(e2); c = e[k]
        tgt = out.setdefault(e2, {})
        for p, v in vec.items():
            tgt[p] = tgt.get(p, 0) + c * v
    return out


def addp(P, Q, c=1):
    out = {e: dict(v) for e, v in P.items()}
    for e, vec in Q.items():
        tgt = out.setdefault(e, {})
        for p, v in vec.items():
            tgt[p] = tgt.get(p, 0) + c * v
    return out


def scalep(P, c):
    return {e: {p: c * v for p, v in vec.items()} for e, vec in P.items()}


Apoly = [{e: {PIDX[(mu, e)]: Fr(1)} for e in MON3} for mu in R4]
DW = [addp(dpoly(Apoly[n], m), dpoly(Apoly[m], n), -1) for (m, n) in PAIRS]   # delta omega_{mn} = d_m A_n - d_n A_m


def lin(polys, coeffs):
    out = {}
    for P, c in zip(polys, coeffs):
        if c != 0:
            out = addp(out, P, c)
    return out


def deriv0(P, idxs):
    """d_{idxs} P at 0 as a param-vector dict."""
    e = [0] * 4
    for k in idxs:
        e[k] += 1
    fac = 1
    for v in e:
        for q in range(2, v + 1):
            fac *= q
    vec = P.get(tuple(e), {})
    return {p: fac * v for p, v in vec.items()}


def vadd(*terms):
    out = {}
    for c, v in terms:
        for p, x in v.items():
            out[p] = out.get(p, 0) + c * x
    return out


def coeff_rows(P, maxdeg):
    rows = []
    for e, vec in P.items():
        if sum(e) <= maxdeg and any(x != 0 for x in vec.values()):
            rows.append(vec)
    return rows


def to_matrix(rows):
    return sp.Matrix([[sp.Rational(r.get(p, 0).numerator, r.get(p, 0).denominator) if p in r else 0
                       for p in range(NPAR)] for r in rows])

# ---------------------------------------------------------------- part A: lemma W_aniso (independent)
def part_A(seed, tooth=False):
    rng = random.Random(1000 + seed)
    q = lambda: sp.Rational(rng.randint(-9, 9), rng.randint(1, 5))
    x = sp.symbols('x0:3'); r = sp.symbols('r', positive=True); th = sp.symbols('t0:3')
    Ric = sp.Matrix(3, 3, lambda i, j: 0)
    for i in range(3):
        for j in range(i, 3):
            Ric[i, j] = Ric[j, i] = q()
    Rs = Ric.trace()
    d = lambda i, j: 1 if i == j else 0
    Rm = lambda i, j, k, l: (d(i, k) * Ric[j, l] + d(j, l) * Ric[i, k] - d(i, l) * Ric[j, k] - d(j, k) * Ric[i, l]
                            - Rs / 2 * (d(i, k) * d(j, l) - d(i, l) * d(j, k)))
    A = sp.Matrix(3, 3, lambda i, j: sp.Rational(1, 3) * sum(Rm(i, k, j, l) * x[k] * x[l]
                                                           for k in range(3) for l in range(3)))
    g = sp.eye(3) - A; gi = sp.eye(3) + A
    T = sp.Matrix(3, 3, lambda i, j: 0)
    for i in range(3):
        for j in range(i, 3):
            T[i, j] = T[j, i] = q() + sum(q() * x[k] for k in range(3)) + sum(
                q() * x[k] * x[l] for k in range(3) for l in range(k, 3))
    trT = sum(gi[i, j] * T[i, j] for i in range(3) for j in range(3))
    E = (T - g * trT / 3).applyfunc(sp.expand)
    sub = {x[k]: r * th[k] for k in range(3)}
    nu = sp.Matrix(th)
    As = A.subs(sub)
    u = sp.expand((nu.T * As * nu)[0])
    dA = sp.expand((1 - As.trace() / 2) * (1 + u / 2))
    Nr = (sp.eye(3) + As) * nu
    EN = sp.expand(sum(E.subs(sub)[i, j] * Nr[i] * Nr[j] for i in range(3) for j in range(3)) * (1 - u))
    integ = sp.expand(r**2 * dA * EN)
    def trunc(e, n):
        P = sp.Poly(e, r)
        return {k[0]: c for k, c in P.terms() if k[0] <= n}
    cs = trunc(integ, 4)
    def sph(expr):
        P = sp.Poly(sp.expand(expr), *th); tot = 0
        for (a, b, c), co in P.terms():
            if a % 2 or b % 2 or c % 2:
                continue
            tot += co * 2 * sp.gamma(sp.Rational(a + 1, 2)) * sp.gamma(sp.Rational(b + 1, 2)) * \
                sp.gamma(sp.Rational(c + 1, 2)) / sp.gamma(sp.Rational(a + b + c + 3, 2))
        return sp.nsimplify(sp.simplify(tot))
    lhs = {n: sph(cs.get(n, 0)) for n in (2, 3, 4)}
    Gam = [[[sum(gi[a, l] * (sp.diff(g[l, b], x[c]) + sp.diff(g[l, c], x[b]) - sp.diff(g[b, c], x[l])) / 2
                 for l in range(3)) for c in range(3)] for b in range(3)] for a in range(3)]
    DE = [[[sp.diff(E[i, j], x[b]) - sum(Gam[k][b][i] * E[k, j] + Gam[k][b][j] * E[i, k] for k in range(3))
            for j in range(3)] for i in range(3)] for b in range(3)]
    z = {xx: 0 for xx in x}
    DDE = 0
    for a in range(3):
        for b in range(3):
            e = sp.diff(DE[b][a][b], x[a]) - sum(Gam[k][a][b] * DE[k][a][b] + Gam[k][a][a] * DE[b][k][b]
                                                 + Gam[k][a][b] * DE[b][a][k] for k in range(3))
            DDE += e.subs(z)
    RicE = sum(Ric[i, j] * E.subs(z)[i, j] for i in range(3) for j in range(3))
    kc = sp.Rational(1, 6) if tooth else sp.Rational(1, 3)
    rhs = sp.Rational(4, 15) * sp.pi * (DDE - kc * RicE)
    return lhs[2], lhs[3], sp.simplify(lhs[4] - rhs)

# ---------------------------------------------------------------- part B: stabiliser classification
def part_B(w0):
    W0 = sp.Matrix(4, 4, lambda i, j: sp.Rational(w0[i][j].numerator, w0[i][j].denominator))
    xs = sp.symbols('s0:6')
    X = sp.zeros(4)
    for k, (m, n) in enumerate(PAIRS):
        X[m, n] = xs[k]; X[n, m] = -xs[k]
    eqs = list((X * W0 - W0 * X))
    sol = sp.linsolve(eqs, xs)
    gens = []
    (tup,) = list(sol)
    free = sorted(set().union(*[sp.sympify(t).free_symbols for t in tup]), key=str)
    for f in free:
        gens.append(sp.Matrix(4, 4, lambda i, j: 0) + X.subs({xs[k]: sp.sympify(tup[k]).subs(
            {ff: (1 if ff == f else 0) for ff in free}) for k in range(6)}))
    # action on Lambda^2 basis e_{mn}
    def ad(Xm):
        M = sp.zeros(6)
        for c, (m, n) in enumerate(PAIRS):
            B = sp.zeros(4); B[m, n] = 1; B[n, m] = -1
            C = Xm * B + B * Xm.T
            for r_, (a, b) in enumerate(PAIRS):
                M[r_, c] = C[a, b]
        return M
    ys = sp.symbols('y0:21'); Y = sp.zeros(6); k = 0
    for i in range(6):
        for j in range(i, 6):
            Y[i, j] = Y[j, i] = ys[k]; k += 1
    eqs = []
    for Xm in gens:
        Mx = ad(Xm)
        eqs += list(Mx.T * Y + Y * Mx)
    Msys = sp.Matrix([[sp.diff(e, y) for y in ys] for e in eqs if e != 0])
    dim_inv = 21 - Msys.rank()
    return len(gens), dim_inv

# ---------------------------------------------------------------- per-background data
def background(w0):
    G, Gi, rho, Wp, Wm = tensor_from_w(wmat(w0))
    Ep = electric(Wp, Gi); Em = electric(Wm, Gi)
    dE = {'+': [], '-': []}; dG = []; dPf = []; dRG = []; dk = []
    for A in range(6):
        w = wmat(w0, A, 1)
        G1, Gi1, rho1, Wp1, Wm1 = tensor_from_w(w)
        dE['+'].append([[e.b for e in row] for row in electric(Wp1, Gi1)])
        dE['-'].append([[e.b for e in row] for row in electric(Wm1, Gi1)])
        dG.append([[G1[m][n].b for n in R4] for m in R4])
        dPf.append(rho1.b)
        dRG.append([[(rho1 * Gi1[m][n]).b for n in R4] for m in R4])
        dk.append(kappa_of(w).b)
    return dict(G=[[e.a for e in r] for r in G], Gi=[[e.a for e in r] for r in Gi], rho=rho.a,
                Ep=[[e.a for e in r] for r in Ep], Em=[[e.a for e in r] for r in Em],
                Wp=Wp, Wm=Wm, dE=dE, dG=dG, dPf=dPf, dRG=dRG, dk=dk)


def admissible(bg, with_J=True):
    rows = []
    Pfp = lin(DW, bg['dPf'])
    rows += coeff_rows(Pfp, 2)
    if with_J:
        for nu in R4:
            Q = {}
            for mu in R4:
                Qmn = lin(DW, [bg['dRG'][A][mu][nu] for A in range(6)])
                Q = addp(Q, dpoly(Qmn, mu))
            rows += coeff_rows(Q, 1)
    M = to_matrix(rows)
    return M.nullspace()


def functionals(bg):
    h = [[bg['G'][S[i]][S[j]] for j in range(3)] for i in range(3)]
    hM = sp.Matrix(3, 3, lambda i, j: sp.Rational(h[i][j].numerator, h[i][j].denominator))
    hi_ = hM.inv(); hi = [[Fr(int(sp.fraction(hi_[i, j])[0]), int(sp.fraction(hi_[i, j])[1])) for j in range(3)]
                          for i in range(3)]
    d2w = [[[deriv0(DW[A], (S[k], S[l])) for l in range(3)] for k in range(3)] for A in range(6)]
    def comb(coefs, k, l):
        return vadd(*[(coefs[A], d2w[A][k][l]) for A in range(6) if coefs[A] != 0])
    d2h = [[[[comb([bg['dG'][A][S[i]][S[j]] for A in range(6)], k, l) for l in range(3)] for k in range(3)]
            for j in range(3)] for i in range(3)]
    R3 = range(3)
    # d_k deltaGamma^m_{li}
    def dGam(m, l, i, k):
        return vadd(*[(hi[m][q] * Fr(1, 2), vadd((1, d2h[q][i][k][l]), (1, d2h[q][l][k][i]), (-1, d2h[l][i][k][q])))
                      for q in R3])
    dGtab = {(m, l, i, k): dGam(m, l, i, k) for m in R3 for l in R3 for i in R3 for k in R3}
    # delta Ric_ab
    def dRic(a, b):
        terms = []
        for k in R3:
            for q in R3:
                terms.append((hi[k][q] * Fr(1, 2), d2h[q][b][k][a]))
                terms.append((hi[k][q] * Fr(1, 2), d2h[q][a][k][b]))
                terms.append((-hi[k][q] * Fr(1, 2), d2h[a][b][k][q]))
        for q in R3:
            for r_ in R3:
                terms.append((-hi[q][r_] * Fr(1, 2), d2h[q][r_][a][b]))
        return vadd(*terms)
    dRtab = {(a, b): dRic(a, b) for a in R3 for b in R3}
    dRPi = vadd(*([(hi[i][k] * hi[j][l], d2h[i][j][k][l]) for i in R3 for j in R3 for k in R3 for l in R3] +
                  [(-hi[i][j] * hi[k][l], d2h[i][j][k][l]) for i in R3 for j in R3 for k in R3 for l in R3]))
    # trace of delta Ric must equal delta R_Pi (internal check)
    trR = vadd(*[(hi[a][b], dRtab[(a, b)]) for a in R3 for b in R3])
    def FW(sign):
        Eb = bg['Ep'] if sign == '+' else bg['Em']
        dE = bg['dE'][sign]
        terms = []
        for i in R3:
            for j in R3:
                for k in R3:
                    for l in R3:
                        c = hi[i][k] * hi[j][l]
                        if c == 0:
                            continue
                        terms.append((c, comb([dE[A][i][j] for A in range(6)], k, l)))
                        for m in R3:
                            terms.append((-c * Eb[m][j], dGtab[(m, l, i, k)]))
                            terms.append((-c * Eb[i][m], dGtab[(m, l, j, k)]))
        for i in R3:
            for j in R3:
                for a in R3:
                    for b in R3:
                        c = hi[i][a] * hi[j][b] * Eb[i][j] * Fr(-1, 3)
                        if c != 0:
                            terms.append((c, dRtab[(a, b)]))
        return vadd(*terms)
    def Fg(sign, A):
        Eb = bg['Ep'] if sign == '+' else bg['Em']
        return vadd(*[(hi[i][k] * hi[j][l] * Eb[i][j], d2w[A][k][l]) for i in R3 for j in R3 for k in R3 for l in R3])
    cols = {'f+': FW('+'), 'f-': FW('-')}
    for sg in '+-':
        for A in range(6):
            cols[f'g{sg}{A}'] = Fg(sg, A)
        cols[f'k{sg}'] = vadd(*[(bg['dk'][A], cols[f'g{sg}{A}']) for A in range(6)])
    cols['dRPi'] = dRPi
    trE = {s: sum(hi[i][j] * (bg['Ep'] if s == '+' else bg['Em'])[i][j] for i in R3 for j in R3) for s in '+-'}
    dtrE = {s: [sum(hi[i][j] * bg['dE'][s][A][i][j] for i in R3 for j in R3)
                - sum(hi[i][a] * hi[b][j] * bg['dG'][A][S[a]][S[b]] * (bg['Ep'] if s == '+' else bg['Em'])[i][j]
                      for i in R3 for j in R3 for a in R3 for b in R3) for A in range(6)] for s in '+-'}
    return cols, hi, trE, dtrE, vadd((1, trR), (-1, dRPi))


def evalcol(col, basis):
    return [sum((sp.Rational(v.numerator, v.denominator) * b[p] for p, v in col.items()), sp.Integer(0))
            for b in basis]


def part_C(bg, rng):
    """order l^2: ker dPf at p; delta G not proportional to G; joint system forces b = 0."""
    dPf = bg['dPf']
    Mk = sp.Matrix([[sp.Rational(v.numerator, v.denominator) for v in dPf]])
    K = Mk.nullspace()
    G = sp.Matrix(4, 4, lambda i, j: sp.Rational(bg['G'][i][j].numerator, bg['G'][i][j].denominator))
    dGs = [sp.Matrix(4, 4, lambda i, j: sum(sp.Rational(bg['dG'][A][i][j].numerator, bg['dG'][A][i][j].denominator)
                                             * kv[A] for A in range(6))) for kv in K]
    notprop = [sp.Matrix.hstack(G.reshape(16, 1), dg.reshape(16, 1)).rank() == 2 for dg in dGs]
    # Phi(v) = gamma°(v,v)/G(v,v) with gamma = eta = 1: gamma° = 1 - (1/4) tr(G^{-1}) G
    Gi = G.inv()
    trGi = Gi.trace()
    t = sp.symbols('t')
    unknowns = sp.symbols('b a0:6 c0:6')
    b = unknowns[0]; al = unknowns[1:7]; be = unknowns[7:13]
    eqs = []
    for trial in range(8):
        v = sp.Matrix([sp.Rational(rng.randint(-5, 5), rng.randint(1, 3)) for _ in R4])
        if v.norm() == 0:
            continue
        for kv in K:
            dW = sp.zeros(4)
            for A, (m, n) in enumerate(PAIRS):
                dW[m, n] = kv[A]; dW[n, m] = -kv[A]
            W0 = sp.Matrix(4, 4, lambda i, j: sp.Rational(bg_w0[i][j].numerator, bg_w0[i][j].denominator))
            Wt = W0 + t * dW
            Gt = Wt * Wt.T
            Phi = ((v.T * v)[0] - sp.Rational(1, 4) * (Gt.inv().trace()) * (v.T * Gt * v)[0]) / (v.T * Gt * v)[0]
            Phi0 = Phi.subs(t, 0); dPhi = sp.diff(Phi, t).subs(t, 0)
            dw = [kv[A] for A in range(6)]
            eqs.append(3 * sum(al[A] * dw[A] for A in range(6)) + 2 * sum(be[A] * dw[A] for A in range(6)) * Phi0
                       + 2 * b * dPhi)
    Msys = sp.Matrix([[sp.diff(e, u) for u in unknowns] for e in eqs])
    ns = Msys.nullspace()
    b_forced_zero = all(vv[0] == 0 for vv in ns)
    return len(K), notprop, len(ns), b_forced_zero


if __name__ == '__main__':
    seeds = []
    for a in sys.argv[1:]:
        if a.startswith('b:') or a.startswith('r:'):
            _, t1, t2 = a.split(':')
            seeds.append((Fr(t1), Fr(t2)) + (('rot',) if a[0] == 'r' else ()))
        else:
            seeds.append(int(a))
    seeds = seeds or [3, 11, 29, 47, (Fr(1), Fr(2), 'rot'), (Fr(1), Fr(11, 10), 'rot'), (Fr(1), Fr(100), 'rot'),
                      (Fr(1), Fr(2))]
    print('PART A  lemma W_aniso (independent re-derivation)')
    for s in [x for x in seeds if not isinstance(x, tuple)][:3]:
        a2, a3, res = part_A(s)
        print(f'  seed {s}: l^2 coeff = {a2}, l^3 coeff = {a3}, l^4 residual = {res}')
    a2, a3, res = part_A(3, tooth=True)
    print(f'  TOOTH (Ricci weight 1/6): l^4 residual = {res}  (must be nonzero)')
    for s in seeds:
        if isinstance(s, tuple):
            B = sp.zeros(4)
            B[0, 1], B[1, 0] = s[0], -s[0]
            B[2, 3], B[3, 2] = s[1], -s[1]
            if len(s) == 3:     # rotated block: seeded random Cayley rotation with rational entries
                rr = random.Random(5)
                Ac = sp.zeros(4)
                for i in range(4):
                    for j in range(i + 1, 4):
                        v = sp.Rational(rr.randint(-5, 5), rr.randint(1, 4)); Ac[i, j] = v; Ac[j, i] = -v
                Rc = (sp.eye(4) - Ac) * (sp.eye(4) + Ac).inv()
                assert Rc * Rc.T == sp.eye(4) and Rc.det() == 1
                B = Rc * B * Rc.T
            w0 = [[Fr(int(sp.fraction(B[i, j])[0]), int(sp.fraction(B[i, j])[1])) for j in R4] for i in R4]
            rng = random.Random(7)
        else:
            rng = random.Random(s)
            w0 = random_omega(rng)
        bg_w0 = w0
        print(f'--- background {s}: omega0 = {[str(w0[m][n]) for (m, n) in PAIRS]}  Pf = {pf(wmat(w0)).a}  [{time.time()-T0:.0f}s]')
        ng, dinv = part_B(w0)
        print(f'PART B  stabiliser dim = {ng}; invariant S^2(Lambda^2) dim = {dinv} '
              f'(algebraic curvature: {dinv - 1}, incl. scalar, gamma°-Ricci, W+, W-)')
        bg = background(w0)
        Gm = sp.Matrix(4, 4, lambda i, j: sp.Rational(bg['G'][i][j].numerator, bg['G'][i][j].denominator))
        Wm_ = sp.Matrix(4, 4, lambda i, j: sp.Rational(w0[i][j].numerator, w0[i][j].denominator))
        nvec = Gm.inv()[:, 1]; Mend = Gm.inv() * Wm_
        adapted = sp.Matrix.hstack(nvec, Mend * Mend * nvec).rank() == 1
        print(f'        slice normal adapted (in an invariant 2-plane of G^-1 omega0): {adapted}')
        # Weyl checks: traceless; W+ and W- independent and nonzero
        G = bg['G']; Gi = bg['Gi']
        trp = max(abs(sum((Gi[m][n] * bg['Wp'][(m, a, n, b)].a for m in R4 for n in R4))) for a in R4 for b in R4)
        trm = max(abs(sum((Gi[m][n] * bg['Wm'][(m, a, n, b)].a for m in R4 for n in R4))) for a in R4 for b in R4)
        vp = [bg['Wp'][k].a for k in sorted(bg['Wp'])]; vm = [bg['Wm'][k].a for k in sorted(bg['Wm'])]
        rk = sp.Matrix([vp, vm]).rank()
        print(f'        Weyl traces = {trp}, {trm}; rank(W+, W-) = {rk}')
        nK, notprop, nns, bzero = part_C(bg, random.Random(7 if isinstance(s, tuple) else s + 7))
        print(f'PART C  dim ker dPf = {nK}; delta G not prop. to G on ker basis: {notprop}; '
              f'joint l^2 system nullity = {nns} (expect 2: a, c along dPf), b forced 0: {bzero}')
        cols, hi, trE, dtrE, trcheck = functionals(bg)
        print(f'        E± h-traceless at p: {trE["+"]}, {trE["-"]}; first-order trace (should be 0): '
              f'{[str(x) for x in dtrE["+"]]} / {[str(x) for x in dtrE["-"]]}')
        basis = admissible(bg)
        import numpy as np
        Bf = np.array([[float(b[p]) for p in range(NPAR)] for b in basis])
        Jm = np.zeros((90, NPAR)); r_ = 0
        for A in range(6):
            for e in MON3:
                if sum(e) <= 2:
                    for p, v in DW[A].get(e, {}).items():
                        Jm[r_, p] = float(v)
                    r_ += 1
        svj = np.linalg.svd(Jm @ Bf.T, compute_uv=False); svj = svj / svj[0]
        jdim_f = int(np.sum(svj > 1e-10))
        print(f'PART D  admissible space: {len(basis)} potential parameters; the 69 pure-gauge directions A = d lambda '
              f'(lambda quartic, mod constants) are admissible and map to 0, so two-jets of delta omega: '
              f'{len(basis) - 69} (float rank {jdim_f})  [{time.time()-T0:.0f}s]')
        # universal relations among the 35 constraint rows: gauge identity Theta^{nu l} d_l (rho J^nu) = 0
        # (Poisson limit of sum_nu [X_nu, Box X^nu] = 0) on every closed two-jet, at linear order
        Th = sp.Matrix(4, 4, lambda i, j: sp.Rational(w0[i][j].numerator, w0[i][j].denominator)).inv()
        gid = {}
        for nu in R4:
            Q = {}
            for mu in R4:
                Q = addp(Q, dpoly(lin(DW, [bg['dRG'][A][mu][nu] for A in range(6)]), mu))
            for l in R4:
                c = Th[nu, l]
                if c != 0:
                    gid = addp(gid, dpoly(Q, l), Fr(int(sp.fraction(c)[0]), int(sp.fraction(c)[1])))
        gzero = all(all(v == 0 for v in vec.values()) for e, vec in gid.items() if sum(e) <= 0)
        # divergence identity: d_nu delta(rho J^nu) + (P P^T / rho^2)^{mu nu} d_mu d_nu delta rho = 0, P = rho Theta
        rho0 = sp.Rational(bg['rho'].numerator, bg['rho'].denominator)
        PP = (rho0 * Th) * (rho0 * Th).T / rho0**2
        div = {}
        for nu in R4:
            Q = {}
            for mu in R4:
                Q = addp(Q, dpoly(lin(DW, [bg['dRG'][A][mu][nu] for A in range(6)]), mu))
            div = addp(div, dpoly(Q, nu))
        Pfp = lin(DW, bg['dPf'])
        for mu in R4:
            for nu in R4:
                c = PP[mu, nu]
                if c != 0:
                    div = addp(div, dpoly(dpoly(Pfp, mu), nu), Fr(int(sp.fraction(c)[0]), int(sp.fraction(c)[1])))
        dzero = all(all(v == 0 for v in vec.values()) for e, vec in div.items() if sum(e) <= 0)
        print(f'        divergence identity d.delta(rho J) = -(P P^T/rho^2) dd delta rho on all two-jets: {dzero}')
        print(f'        constraint rank = {NPAR - len(basis)} of 35 rows; gauge identity Theta^(nu l) d_l delta(rho J^nu) '
              f'= 0 at p on all two-jets: {gzero}')
        bgi = dict(bg)
        bgi['Ep'] = [[bg['G'][S[i]][S[j]] for j in range(3)] for i in range(3)]
        bgi['dE'] = {'+': [[[bg['dG'][A][S[i]][S[j]] for j in range(3)] for i in range(3)] for A in range(6)],
                     '-': bg['dE']['-']}
        iso = functionals(bgi)[0]['f+']
        isoA = evalcol(iso, basis)
        isoT = evalcol(iso, admissible(bg, with_J=False))
        print(f'        POSITIVE CONTROL isotropic Y = G o G/2 (E = h, X = -R/3): on admissible '
              f'{"0" if all(c == 0 for c in isoA) else "NONZERO"} (must be 0); without delta J = 0 '
              f'{"NONZERO" if any(c != 0 for c in isoT) else "0"} (must be NONZERO)')
        ctrl = evalcol(cols['dRPi'], basis)
        tchk = evalcol(trcheck, basis)
        print(f'        control: delta R_Pi(p) on admissible = {"0" if all(c == 0 for c in ctrl) else "NONZERO"}; '
              f'tr(delta Ric) - delta R = {"0" if all(c == 0 for c in tchk) else "NONZERO"} (all param space: '
              f'{"0" if not any(v != 0 for v in trcheck.values()) else "NONZERO"})')
        gen = ['f+', 'f-'] + [f'g+{A}' for A in range(6)] + [f'g-{A}' for A in range(6)]
        cov = ['f+', 'f-', 'k+', 'k-']
        for name, keys in (('general', gen), ('covariant', cov)):
            for withctrl in (False, True):
                ks = keys + (['dRPi'] if withctrl else [])
                M = sp.Matrix([evalcol(cols[k], basis) for k in ks]).T
                ns = M.nullspace()
                # trivial nullvectors: g± along dPf
                desc = []
                for v in ns:
                    nz = {ks[i]: v[i] for i in range(len(ks)) if v[i] != 0}
                    desc.append(nz)
                fvals = [all(d.get('f+', 0) == 0 and d.get('f-', 0) == 0 and d.get('k+', 0) == 0
                             and d.get('k-', 0) == 0 for d in desc)]
                trivial = []
                for d in desc:
                    if any(k in d for k in ('f+', 'f-', 'k+', 'k-')):
                        trivial.append(False); continue
                    gp = [d.get(f'g+{A}', 0) for A in range(6)]; gm = [d.get(f'g-{A}', 0) for A in range(6)]
                    dP = [sp.Rational(x.numerator, x.denominator) for x in bg['dPf']]
                    ok = all(sp.Matrix([gx, dP]).rank() <= 1 for gx in (gp, gm))
                    trivial.append(ok or (('dRPi' in d) and not any(k.startswith('g') for k in d)))
                print(f'        {name:9s} {"+ctrl" if withctrl else "     "} unknowns={len(ks):2d} rank={M.rank():2d} '
                      f'nullity={len(ns)}; every null vector has f±=0 (and k±=0): {fvals[0]}; '
                      f'all null vectors trivial (g along dPf, or the control): {all(trivial)}')
        # tooth: drop delta J = 0
        basisJ = admissible(bg, with_J=False)
        ctrlJ = evalcol(cols['dRPi'], basisJ)
        print(f'        TOOTH without delta J = 0: dim = {len(basisJ)}, delta R_Pi(p) '
              f'{"NONZERO" if any(c != 0 for c in ctrlJ) else "0"} (must be NONZERO)')
        # magnitudes of the W columns (they are not zero on admissible jets)
        for k in ('f+', 'f-'):
            v = evalcol(cols[k], basis)
            print(f'        column {k}: number of nonzero entries on admissible basis = {sum(1 for x in v if x != 0)}')
    print(f'done [{time.time()-T0:.0f}s]')
