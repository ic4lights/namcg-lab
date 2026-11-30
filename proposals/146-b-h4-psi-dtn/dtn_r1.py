"""Item 146 r1 (B.nonblock-h4-psi-dtn): first-order Dirichlet-to-Neumann (DtN) data of the two half-spaces.
Run from the repo root:  python proposals/146-b-h4-psi-dtn/dtn_r1.py      (sympy, exact arithmetic; ~1-3 min)

Setting (that of the 144 paragraph): Poisson limit, Gaussian order, Euclidean section, alpha=1, constant block
Theta-bar (Theta^12=t1, Theta^34=t2), omega = omega-bar + eps d(varpi), varpi rotation invariant
(A, C, B_beta functions of (r^2, x3, x4)), first order in eps.  Slice x2 = 0, lower half H- = {x2<0},
upper half H+ = {x2>0}.  Fibre reflection P = diag(1,-1,1,1) on the matrix index.
Lagrangian densities (rho-bar dropped, it is constant when drho = 0):
  scalar      L_s = 1/2 G^{ab} d_a phi d_b phi
  connection  L_v = 1/2 G^{ab} d_a a^m d_b a^m + (c/2) a^n N^b_{nm} d_b a^m,  N^b_{nm} = Theta^{ab} d_a Theta^{nm}
(the coupling {Theta^{nm}, .} of the connection operator; c is kept as a parameter, c = -2 and c = 1 are run).
Half-space on-shell action Q_H(f,g) (Gaussian wavefunctional Psi_H(f) = exp(-Q_H(f))).  At first order, with the
boundary data fixed, delta Q_H(f,g) = int_H deltaL(u_f, u_g), u the eps=0 decaying solutions (stationarity).
With u = exp(i k.y + tau K(k) x2), y = (x1,x3,x4), tau = +1 on H-, -1 on H+, K(k)^2 = k1^2 + (t2/t1)^2 (k3^2+k4^2),
polynomial coefficients give an exact normal form  delta Q(f,g) = int dk  fhat(k)_m  sum_beta C_beta^{mn}(k) (d^beta ghat_n)(-k)
(overall (2 pi)^3 dropped).  Two such forms are equal for all data iff all C_beta agree.
Criteria compared:  OS:    Q_+(f,g) = Q_-(Pf,Pg)   (Psi_+ = Psi_- o P, the bra of the 144 reflection P);
                    plain: Q_+(f,g) = Q_-(f,g).
Checks:
 D0  zeroth order: Q_+ = Q_- o P (both criteria), normalisation K t1^2/2.
 D1  machinery teeth (pure gauge): deltaL = G^{ab} d_a a . (d_b M) a with M antisymmetric.  Prediction:
     Q_eps(f) = Q_0(e^{eps M} f), so delta Q = 0 if M = 0 on the slice, and = i (t1^2/2) M1 dK/dk_j (beta = 0, no
     beta = e_j term) if M|slice = M1 y_j.  Both halves.
 D2  scalar sector, 144 directions: metric-only P-directions give D_s = 0 at every point; teeth: a direction that
     violates the metric P-conditions gives D_s != 0.
 D3  connection sector: full-P direction (constant relative rescaling) gives D_v = 0; the simplest metric-only
     direction (A = a x3, C = (t1/t2) a x4, B4 = -(t1/t2) a x3^2; d(varpi) linear) gives D_OS != 0 but D_plain = 0;
     random degree-3 metric-only directions (nonconstant area density on Sigma) give D_OS != 0 and D_plain != 0,
     both c.
 D4  structure of D_v: odd part of the connection one-form A_a = (c/2) Gbar_{ab} N^b and its first-order curvature.
     Simplest direction: joint-P odd part constant (pure gauge, M linear), D_OS equals the predicted slice-gauge form
     of D1 for M|slice (M nonzero on Sigma); its chart-only odd part is pure gauge with M = x2 A_2, zero on the slice.  Degree-3 directions: the curvature of
     both odd parts is nonzero, so no local fibre rotation relates the two half-spaces.
 D5  reflection identity: Q_+[dO](f,g) = Q_-[P dO P](Pf,Pg) (direct H+ computation vs reflected H- computation).
"""
import sympy as sp, sys, itertools, random
from math import comb

I = sp.I
x1, x2, x3, x4 = X = sp.symbols('x1 x2 x3 x4', real=True)
q1, q3, q4 = QV = sp.symbols('q1 q3 q4', real=True)
YIDX = [0, 2, 3]          # y = (x1, x3, x4); normal coordinate x2 (index 1)
P4 = [1, -1, 1, 1]
ok = True


def report(name, cond):
    global ok
    print(('PASS ' if cond else 'FAIL ') + name, flush=True)
    ok = ok and bool(cond)


def blockTh(t1, t2):
    T = sp.zeros(4)
    T[0, 1] = t1; T[1, 0] = -t1; T[2, 3] = t2; T[3, 2] = -t2
    return T


def first_order(t1, t2, varpi):
    Thb = blockTh(t1, t2); omb = Thb.inv()
    dal = sp.Matrix(4, 4, lambda i, j: sp.expand(sp.diff(varpi[j], X[i]) - sp.diff(varpi[i], X[j])))
    Th1 = (-(Thb * dal * Thb)).applyfunc(sp.expand)
    drho = sp.expand(omb[0, 1] * dal[2, 3] + omb[2, 3] * dal[0, 1])
    dG = (Th1.T * Thb + Thb.T * Th1).applyfunc(sp.expand)
    N = [[[sp.expand(sum(Thb[a, cc] * sp.diff(Th1[n, m], X[a]) for a in range(4))) for m in range(4)]
          for n in range(4)] for cc in range(4)]          # N[c][n][m] = Theta^{ac} d_a dTheta^{nm}
    return Thb, dal, Th1, drho, dG, N


def varpi_from(A, C, B3, B4):
    return [-A * x2 + C * x1, A * x1 + C * x2, B3, B4]


def Kfun(v, r2):
    return sp.sqrt(v[0] ** 2 + r2 * (v[1] ** 2 + v[2] ** 2))


def dvec(kv, Kv, tau):
    # derivative factors for d/dx1, d/dx2, d/dx3, d/dx4 on exp(i k.y + tau K x2)
    return [I * kv[0], tau * Kv, I * kv[1], I * kv[2]]


def normal_form(Cmat, Dmat, nf, t1, t2, kpt, tau):
    """Cmat[a][b][m][n] (coefficient of d_a a^m d_b a^n), Dmat[b][m][n] (coefficient of a^m d_b a^n), polynomials in x.
    Returns dict {(beta, m, n): exact number} for the half-space tau (+1: H-, -1: H+) at k = kpt."""
    r2 = (sp.nsimplify(t2) / sp.nsimplify(t1)) ** 2
    kv = [sp.nsimplify(c) for c in kpt]
    Kk = sp.nsimplify(sp.sqrt(kv[0] ** 2 + r2 * (kv[1] ** 2 + kv[2] ** 2)))
    Kq = Kfun(QV, r2)
    dk = dvec(kv, Kk, tau); dq = dvec(QV, Kq, tau)
    lam = Kk + Kq
    out = {}
    for m in range(nf):
        for n in range(nf):
            expr = 0
            for a in range(4):
                for b in range(4):
                    if Cmat[a][b][m][n] != 0:
                        expr += sp.Rational(1, 2) * Cmat[a][b][m][n] * dk[a] * dq[b]
                    if Cmat[a][b][n][m] != 0:
                        expr += sp.Rational(1, 2) * Cmat[a][b][n][m] * dq[a] * dk[b]
            for b in range(4):
                if Dmat is not None:
                    if Dmat[b][m][n] != 0:
                        expr += sp.Rational(1, 2) * Dmat[b][m][n] * dq[b]
                    if Dmat[b][n][m] != 0:
                        expr += sp.Rational(1, 2) * Dmat[b][n][m] * dk[b]
            expr = sp.expand(expr)
            if expr == 0:
                continue
            poly = sp.Poly(expr, *X)
            for mono, cf in poly.terms():
                al = (mono[0], mono[2], mono[3]); ms = mono[1]
                Jm = (sp.factorial(ms) / lam ** (ms + 1)) * ((-1) ** ms if tau == 1 else 1)
                base = cf * Jm
                for be in itertools.product(*[range(a_ + 1) for a_ in al]):
                    bin_ = comb(al[0], be[0]) * comb(al[1], be[1]) * comb(al[2], be[2])
                    der = base
                    for j in range(3):
                        if al[j] - be[j] > 0:
                            der = sp.diff(der, QV[j], al[j] - be[j])
                    val = bin_ * I ** sum(al) * der.subs({QV[0]: -kv[0], QV[1]: -kv[1], QV[2]: -kv[2]})
                    key = (be, m, n)
                    out[key] = sp.nsimplify(sp.expand(out.get(key, 0) + val))
    return {k_: v for k_, v in out.items() if sp.simplify(v) != 0}


def diff_forms(Fp, Fm, nf, os_flip):
    keys = set(Fp) | set(Fm)
    res = {}
    for key in keys:
        be, m, n = key
        s = (P4[m] * P4[n]) if (os_flip and nf == 4) else 1
        d = sp.simplify(Fp.get(key, 0) - s * Fm.get(key, 0))
        if d != 0:
            res[key] = d
    return res


def scalar_L(dG):
    C = [[[[sp.Rational(1, 2) * dG[a, b]]] for b in range(4)] for a in range(4)]
    return C


def conn_L(dG, N, c):
    C = [[[[sp.Rational(1, 2) * dG[a, b] * (1 if m == n else 0) for n in range(4)] for m in range(4)]
          for b in range(4)] for a in range(4)]
    D = [[[sp.Rational(c, 1) / 2 * N[b][m][n] for n in range(4)] for m in range(4)] for b in range(4)]
    return C, D


def zeroC(nf):
    return [[[[0] * nf for _ in range(nf)] for _ in range(4)] for _ in range(4)]


KPTS = {(1, 3): [(4, 1, 0), (7, 2, 2)], (1, 1): [(1, 2, 2), (2, 3, 6)],
        (sp.Rational(5, 2), sp.Rational(1, 7)): [(3, 70, 0), (3, 42, 56)]}

# ---------------- D0: zeroth order ----------------
for (t1, t2), pts in KPTS.items():
    Gb = (blockTh(t1, t2).T * blockTh(t1, t2))
    C0 = [[[[sp.Rational(1, 2) * Gb[a, b] * (1 if m == n else 0) for n in range(4)] for m in range(4)]
           for b in range(4)] for a in range(4)]
    for kp in pts:
        Fm = normal_form(C0, None, 4, t1, t2, kp, 1); Fp = normal_form(C0, None, 4, t1, t2, kp, -1)
        r2 = (sp.nsimplify(t2) / sp.nsimplify(t1)) ** 2
        Kk = sp.sqrt(sp.nsimplify(kp[0]) ** 2 + r2 * (kp[1] ** 2 + kp[2] ** 2))
        norm = all(sp.simplify(Fm.get(((0, 0, 0), m, m), 0) - sp.nsimplify(t1) ** 2 * Kk / 2) == 0 for m in range(4))
        report('D0 (t1,t2)=(%s,%s) k=%s zeroth order Q_+ = Q_- o P = Q_- and diag K t1^2/2'
               % (t1, t2, kp), not diff_forms(Fp, Fm, 4, True) and not diff_forms(Fp, Fm, 4, False) and norm
               and len(Fm) == 4)

# ---------------- D1: pure-gauge teeth ----------------
t1, t2 = 1, 3
Gb = blockTh(t1, t2).T * blockTh(t1, t2)
s_ = x2
Jm12 = sp.zeros(4); Jm12[0, 1] = 1; Jm12[1, 0] = -1
Jm13 = sp.zeros(4); Jm13[0, 2] = 1; Jm13[2, 0] = -1
Jm34 = sp.zeros(4); Jm34[2, 3] = 1; Jm34[3, 2] = -1


def gauge_L(M):
    # deltaL = Gbar^{ab} d_a a^m (d_b M_{mn}) a^n  ->  D[b'][p][q] coefficient of a^p d_b' a^q
    D = [[[0] * 4 for _ in range(4)] for _ in range(4)]
    for a in range(4):
        for b in range(4):
            if Gb[a, b] == 0:
                continue
            for m in range(4):
                for n in range(4):
                    dM = sp.diff(M[m, n], X[b])
                    if dM != 0:
                        D[a][n][m] += Gb[a, b] * dM          # a^n d_a a^m
    return D


for label, M, M1, j in [('M = x2 (J12 + x3 J13) + x2^2 J34 (M|slice = 0)', s_ * (Jm12 + x3 * Jm13) + s_ ** 2 * Jm34, None, None),
                        ('M = x3 J12 + x2 J13 + x2 x4 J34 (M|slice = x3 J12)', x3 * Jm12 + s_ * Jm13 + s_ * x4 * Jm34, Jm12, 1),
                        ('M = x1 J34 + x2 x1 J12 (M|slice = x1 J34)', x1 * Jm34 + s_ * x1 * Jm12, Jm34, 0)]:
    D = gauge_L(M)
    good = True
    for kp in KPTS[(1, 3)]:
        r2 = sp.Integer(9)
        kv = [sp.Integer(c) for c in kp]
        for tau in (1, -1):
            F = normal_form(zeroC(4), D, 4, t1, t2, kp, tau)
            if M1 is None:
                good = good and not F
            else:
                kk = sp.symbols('kk0:3')
                Ks = sp.sqrt(kk[0] ** 2 + r2 * (kk[1] ** 2 + kk[2] ** 2))
                dK = sp.diff(Ks, kk[j]).subs({kk[0]: kv[0], kk[1]: kv[1], kk[2]: kv[2]})
                pred = {((0, 0, 0), m, n): sp.nsimplify(I * sp.Rational(t1 ** 2, 2) * M1[m, n] * dK)
                        for m in range(4) for n in range(4) if M1[m, n] != 0}
                good = good and set(F) == set(pred) and all(sp.simplify(F[kq] - pred[kq]) == 0 for kq in pred)
    report('D1 pure gauge, %s: delta Q_+- equals the prediction Q_0(Mf,g)+Q_0(f,Mg) on both halves' % label, good)

# ---------------- direction families ----------------


def simplest(t1, t2, a=1):
    t1 = sp.nsimplify(t1); t2 = sp.nsimplify(t2)
    return varpi_from(a * x3, t1 / t2 * a * x4, 0, -t1 / t2 * a * x3 ** 2)


def deg3_metric_only(t1, t2, seed, deg=3):
    t1 = sp.nsimplify(t1); t2 = sp.nsimplify(t2)
    s = x1 ** 2 + x2 ** 2
    mons = [s ** i * x3 ** jj * x4 ** kk for i in range(deg + 1) for jj in range(deg + 1) for kk in range(deg + 1)
            if i + jj + kk <= deg]
    syms = []

    def poly(nm):
        cs = sp.symbols(nm + '0:%d' % len(mons)); syms.extend(cs)
        return sum(c * m for c, m in zip(cs, mons))
    A = poly('a'); B3 = poly('b'); B4 = poly('c'); C = poly('d')
    vp = varpi_from(A, C, B3, B4)
    Thb, dal, Th1, drho, dG, N = first_order(t1, t2, vp)
    P = sp.diag(1, -1, 1, 1)
    sub = {x2: -x2}
    dGP = (P * dG.subs(sub, simultaneous=True) * P).applyfunc(sp.expand)
    eqs = []
    for e in [drho] + [dG[i, j] - dGP[i, j] for i in range(4) for j in range(4)]:
        e = sp.expand(e)
        if e != 0:
            eqs += sp.Poly(e, *X).coeffs()
    sol = sp.solve(eqs, syms, dict=True)[0]
    free = sorted({c for v in vp for c in sp.expand(v.subs(sol)).free_symbols if c not in X}, key=str)
    rng = random.Random(seed)
    val = {c: sp.Rational(rng.randint(-9, 9), rng.randint(1, 5)) for c in free}
    vp = [sp.expand(v.subs(sol).subs(val)) for v in vp]
    vp = [sp.expand(v.subs({c: 0 for c in syms})) for v in vp]
    return vp


def violating(t1, t2):
    # rotation-invariant, drho = 0, violates the metric P-conditions: B4 = s x3 (2 d_S B4 = 2 x3), A = C = 0, B3 = 0
    # drho: d omega_34 = d3 B4 = s ; d omega_12 = 0 -> drho != 0 unless compensated: A with 2 d_S(S A) = -(t2/t1) s
    t1 = sp.nsimplify(t1); t2 = sp.nsimplify(t2)
    s = x1 ** 2 + x2 ** 2
    return varpi_from(-t2 / t1 * s / 4, 0, 0, s * x3)


def constant_rescale(t1, t2):
    t1 = sp.nsimplify(t1); t2 = sp.nsimplify(t2)
    # d omega_12 = 2 A0 = -t2 kappa/t1 , d omega_34 = kappa  (drho = 0), constant
    return varpi_from(-t2 / (2 * t1), 0, 0, x3)


def check_class(vp, t1, t2, name):
    Thb, dal, Th1, drho, dG, N = first_order(t1, t2, vp)
    return sp.expand(drho) == 0


# ---------------- D2 / D3 ----------------
results = {}
for (t1, t2), pts in KPTS.items():
    fams = [('constant rescaling (full P)', constant_rescale(t1, t2)),
            ('simplest metric-only', simplest(t1, t2)),
            ('deg-3 metric-only seed 1', deg3_metric_only(t1, t2, 1)),
            ('metric-P violating', violating(t1, t2))]
    for name, vp in fams:
        Thb, dal, Th1, drho, dG, N = first_order(t1, t2, vp)
        report('class (t1,t2)=(%s,%s) %s: drho = 0' % (t1, t2, name), sp.expand(drho) == 0)
        Cs = scalar_L(dG)
        Ds_all = []
        for kp in pts:
            Fm = normal_form(Cs, None, 1, t1, t2, kp, 1); Fp = normal_form(Cs, None, 1, t1, t2, kp, -1)
            Ds_all.append(diff_forms(Fp, Fm, 1, True))
        sc_zero = all(not d for d in Ds_all)
        for c in (-2, 1):
            Cv, Dv = conn_L(dG, N, c)
            Dos, Dpl = [], []
            for kp in pts:
                Fm = normal_form(Cv, Dv, 4, t1, t2, kp, 1); Fp = normal_form(Cv, Dv, 4, t1, t2, kp, -1)
                Dos.append(diff_forms(Fp, Fm, 4, True)); Dpl.append(diff_forms(Fp, Fm, 4, False))
            results[(t1, t2, name, c)] = (sc_zero, Dos, Dpl)
        sc0, Dos, Dpl = results[(t1, t2, name, -2)]
        _, Dos1, Dpl1 = results[(t1, t2, name, 1)]
        vz_os = all(not d for d in Dos + Dos1); vz_pl = all(not d for d in Dpl + Dpl1)
        tag = '(t1,t2)=(%s,%s) %s' % (t1, t2, name)
        if name.startswith('constant'):
            report('D3 %s: scalar D=0, connection D_OS=0 (c=-2,1)' % tag, sc0 and vz_os)
        elif name.startswith('metric-P'):
            report('D2 teeth %s: scalar D != 0' % tag, not sc0)
        elif name.startswith('simplest'):
            report('D2 %s: scalar D = 0 at every point' % tag, sc0)
            report('D3 %s: connection D_OS != 0 (c=-2,1) and D_plain = 0 (c=-2,1)' % tag,
                   all(bool(d) for d in Dos) and all(bool(d) for d in Dos1) and vz_pl)
        else:
            report('D2 %s: scalar D = 0 at every point' % tag, sc0)
            report('D3 %s: connection D_OS != 0 and D_plain != 0 for c=-2 and c=1' % tag,
                   all(bool(d) for d in Dos) and all(bool(d) for d in Dos1)
                   and all(bool(d) for d in Dpl) and all(bool(d) for d in Dpl1))
            Thb_, dal_, Th1_, drho_, dG_, N_ = first_order(t1, t2, vp)
            area = sp.expand((-2 * dal_[2, 3] / sp.nsimplify(t2)).subs({x1: 0, x2: 0}))
            report('D3 %s: area density -2 d(omega)_34/t2 on Sigma is nonconstant' % tag,
                   any(sp.diff(area, v) != 0 for v in (x3, x4)))
            ex = Dpl[0]
            k0 = sorted(ex, key=str)[0]
            print('   sample D_plain entry (beta, m, n) = %s : %s' % (str(k0), ex[k0]))
            ex = Dos[0]
            k0 = sorted(ex, key=str)[0]
            print('   sample D_OS entry (beta, m, n) = %s : %s' % (str(k0), ex[k0]))

# ---------------- D4: structure ----------------


def oddA(t1, t2, vp, c, joint=True):
    Thb, dal, Th1, drho, dG, N = first_order(t1, t2, vp)
    Gl = (Thb.T * Thb).inv()          # Gbar_{ab}
    Aform = [sp.Matrix(4, 4, lambda m, n: sp.expand(sp.Rational(c, 2) * sum(Gl[a, b] * N[b][m][n] for b in range(4))))
             for a in range(4)]
    P = sp.diag(1, -1, 1, 1)
    # joint P image of a fibre-valued one-form: A'_a(x) = P_aa P A_a(Px) P
    if joint:
        AP = [(P4[a] * (P * Aform[a].subs({x2: -x2}, simultaneous=True) * P)).applyfunc(sp.expand) for a in range(4)]
    else:   # reflection of the chart alone (fibre components identified across the slice)
        AP = [(P4[a] * Aform[a].subs({x2: -x2}, simultaneous=True)).applyfunc(sp.expand) for a in range(4)]
    Aodd = [((Aform[a] - AP[a]) / 2).applyfunc(sp.expand) for a in range(4)]
    F = [[(sp.diff(Aodd[b], X[a]) - sp.diff(Aodd[a], X[b])).applyfunc(sp.expand) for b in range(4)] for a in range(4)]
    return Aodd, F


for (t1, t2) in [(1, 3), (sp.Rational(5, 2), sp.Rational(1, 7))]:
    vp = simplest(t1, t2)
    Aodd, F = oddA(t1, t2, vp, -2)
    const = all(sp.diff(e, v) == 0 for A_ in Aodd for e in A_ for v in X)
    flat = all(e == 0 for row in F for Fm_ in row for e in Fm_)
    nonzero = any(e != 0 for A_ in Aodd for e in A_)
    report('D4 (t1,t2)=(%s,%s) simplest: A_odd constant, nonzero, flat' % (t1, t2), const and flat and nonzero)
    # gauge function M with dM = A_odd (linear), predicted D_OS from D1 for M|slice
    M = sp.zeros(4)
    for a in range(4):
        M += Aodd[a] * X[a]
    Mslice = M.subs(x2, 0)
    # check: Q_+ - Q_- o P = 2 x (pure-gauge form of -A_odd on H-)?  Direct: compare D_OS with gauge prediction built
    # from deltaL_gauge = Gbar d a.(dM) a with M -> -M on H- and +M on H+ (odd part), via the D1 machinery.
    Gb_ = blockTh(t1, t2).T * blockTh(t1, t2)

    def gL(Mx):
        D = [[[0] * 4 for _ in range(4)] for _ in range(4)]
        for a in range(4):
            for b in range(4):
                if Gb_[a, b] == 0:
                    continue
                for m in range(4):
                    for n in range(4):
                        dM = sp.diff(Mx[m, n], X[b])
                        if dM != 0:
                            D[a][n][m] += Gb_[a, b] * dM
        return D
    Thb, dal, Th1, drho, dG, N = first_order(t1, t2, vp)
    Cv, Dv = conn_L(dG, N, -2)
    agree = True
    for kp in KPTS[(t1, t2)]:
        Fm = normal_form(Cv, Dv, 4, t1, t2, kp, 1); Fp = normal_form(Cv, Dv, 4, t1, t2, kp, -1)
        Dos = diff_forms(Fp, Fm, 4, True)
        Gm = normal_form(zeroC(4), gL(M), 4, t1, t2, kp, 1)
        Gp = normal_form(zeroC(4), gL(M), 4, t1, t2, kp, -1)
        # D_OS = dQ_+[dO - P dO P] = 2 dQ_+[dO_odd]; the odd Lagrangian is (c/2) a N_odd da = gL(-M), so
        # D_OS = -2 Gp; consistency: P Gm P = dQ_+[gL(M')] with M' = -M, i.e. P Gm P = -Gp
        pred = {key: -2 * v for key, v in Gp.items()}
        cons = all(sp.simplify(P4[key[1]] * P4[key[2]] * Gm.get(key, 0) + Gp.get(key, 0)) == 0
                   for key in set(Gp) | set(Gm))
        agree = agree and cons and set(pred) == set(Dos) and all(sp.simplify(pred[kq] - Dos[kq]) == 0 for kq in pred)
    report('D4 (t1,t2)=(%s,%s) simplest: D_OS equals the slice-gauge form of M = A_odd.x (M|slice != 0: %s)'
           % (t1, t2, any(e != 0 for e in Mslice)), agree and any(e != 0 for e in Mslice))
    print('   M|slice =', [(m, n, Mslice[m, n]) for m in range(4) for n in range(m + 1, 4) if Mslice[m, n] != 0])
    print('   M|Sigma =', [(m, n, Mslice.subs(x1, 0)[m, n]) for m in range(4) for n in range(m + 1, 4)
                           if Mslice.subs(x1, 0)[m, n] != 0])

for (t1, t2) in [(1, 3), (sp.Rational(5, 2), sp.Rational(1, 7))]:
    vp = simplest(t1, t2)
    Aoddc, Fc = oddA(t1, t2, vp, -2, joint=False)
    const = all(sp.diff(e, v) == 0 for A_ in Aoddc for e in A_ for v in X)
    normal_only = all(e == 0 for a in (0, 2, 3) for e in Aoddc[a]) and any(e != 0 for e in Aoddc[1])
    Mc = (Aoddc[1] * x2)
    report('D4 (t1,t2)=(%s,%s) simplest: chart-only odd part is constant and normal (A_2 only), pure gauge with '
           'M = x2 A_2, M|slice = 0: a slice-fixing fibre rotation (consistent with D_plain = 0)'
           % (t1, t2), const and normal_only and all(e == 0 for e in Mc.subs(x2, 0)))

for (t1, t2) in [(1, 3), (1, 1)]:
    for seed in (1, 2):
        vp = deg3_metric_only(t1, t2, seed)
        for joint in (True, False):
            Aodd, F = oddA(t1, t2, vp, -2, joint=joint)
            curved = any(e != 0 for row in F for Fm_ in row for e in Fm_)
            report('D4 (t1,t2)=(%s,%s) deg-3 seed %d, %s odd part: first-order curvature nonzero '
                   '(no local fibre rotation)' % (t1, t2, seed, 'joint-P' if joint else 'chart-only'), curved)

# ---------------- D5: reflection identity ----------------
t1, t2 = 1, 3
vp = deg3_metric_only(t1, t2, 2)
Thb, dal, Th1, drho, dG, N = first_order(t1, t2, vp)
Cv, Dv = conn_L(dG, N, -2)
P = sp.diag(1, -1, 1, 1)
# joint P image of the Lagrangian coefficients: C'^{ab}_{mn}(x) = P_a P_b P_m P_n C^{ab}_{mn}(Px), same for D
CP = [[[[sp.expand(P4[a] * P4[b] * P4[m] * P4[n] * sp.sympify(Cv[a][b][m][n]).subs(x2, -x2)) for n in range(4)]
         for m in range(4)] for b in range(4)] for a in range(4)]
DP = [[[sp.expand(P4[b] * P4[m] * P4[n] * sp.sympify(Dv[b][m][n]).subs(x2, -x2)) for n in range(4)] for m in range(4)]
      for b in range(4)]
good = True
for kp in KPTS[(1, 3)]:
    Fp = normal_form(Cv, Dv, 4, t1, t2, kp, -1)
    FmP = normal_form(CP, DP, 4, t1, t2, kp, 1)
    good = good and not diff_forms(Fp, FmP, 4, True)
report('D5 Q_+[dO](f,g) = Q_-[P dO P](Pf,Pg) (deg-3 seed 2)', good)

print('ALL PASS' if ok else 'SOME FAIL')
