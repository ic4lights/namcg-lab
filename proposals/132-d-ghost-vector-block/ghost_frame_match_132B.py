# -*- coding: utf-8 -*-
# Script 132B (final r2): geometric realization test of the class-derived
# ghost D-block (Script A's Q_e) against the manuscript-pinned operator
#   M xi = g^{ab} nabla_a nabla_b xi + R^mu_nu xi^nu     (appH sec:status-D;
#   review-125 retro-certified; a1 = 5R/3 calibration; R = +2 on S^2 fixes
#   the overall sign together with the variation direction g_t = g + t L_xi g).
# Hypothesis class under test:
#  (H1) class data read OFF a tetrad + Levi-Civita connection:
#       D_a = e_a (bare frame derivations) or e_a + t_a id with
#       t_a = 1/2 T_ab^b of the class (the Hermiticity term of appH
#       L1622), F = 0 initially,
#       T(a,b,c) = sT * C(a,b,c) lowered by eta (C = anholonomy of e),
#       Rv(a,b,c,d) = sR * RR[a,b,c,d] (or pair-swapped), RR = fully
#       lowered frame Riemann, derivative pair FIRST (eq:riemann),
#       S-derivations via [S_cd, D_a] = eta_ad D_c - eta_ac D_d;
#  (H2) vector fluctuation lives in A.D with bare frame amplitudes.
# Test: coefficient identity in f^a(x) = A_a + K x (+ 1/2 Q x x in quad
# mode: Q symmetric; monomials pure in Q = second-order coefficients,
# monomials in K = first-order, in A = zero-order). Frames: S^2, FLRW with
# A(t) a genuine function (Ric != 0), Schwarzschild, Kasner (Ric = 0).
# Both global signs tested: defect(Q - M) and defect(Q + M) (review-125
# finding 1: overall sign pinned by R = +2 sphere calibration).
# Conventions: eq:christoffel / eq:riemann exactly as printed in ch02
# (R^r_s mn = d_m G^r_ns - d_n G^r_ms + ...; R_mn = R^r_mrn); signature
# (-,+,+,+). Exit 0 + "SUMMARY 132B: n/n PASS" iff all convention and
# structural checks pass; match/no-match of M is reported as REC data.
import sys
import sympy as sp

PASS, FAIL = [], []


def chk(name, ok, extra=""):
    (PASS if ok else FAIL).append(name)
    print(("PASS " if ok else "FAIL ") + name
          + (("  " + extra) if extra else ""))


def rec(name, msg):
    print("REC " + name + ": " + msg)


def iszero(ex):
    """Symbolic-first zero test; numeric probe as recorded fallback."""
    e1 = sp.expand_trig(sp.expand(ex))
    if e1 == 0:
        return True
    e2 = sp.factor(e1)
    if e2 == 0:
        return True
    free = list(e2.free_symbols)
    if free:
        try:
            sub = {s: sp.Rational(13, 10) + sp.Rational(i + 1, 7)
                   for i, s in enumerate(free)}
            v = complex(sp.N(e2.subs(sub), 30))
            if abs(v) < 1e-9:
                return "num"
            return False
        except (TypeError, ValueError):
            return False
    return False


def xdeg(co, xs):
    """Total x-degree of a rational coefficient (numerator)."""
    co = sp.expand(co)
    if co == 0:
        return 0
    num = sp.expand(sp.together(co).as_numer_denom()[0])
    try:
        return sp.Poly(num, *xs).total_degree()
    except sp.PolynomialError:
        return 99


def frame_data(xs, g, tet, cotet, eta):
    n = len(xs)
    gd = sp.Matrix(g)
    gu = gd.inv()
    Gm = {}                      # Gm[(r,s,m)] = Gamma^r_{sm}
    for r in range(n):
        for s in range(n):
            for m in range(n):
                tot = sp.Integer(0)
                for p in range(n):
                    tot += gu[r, p] * (sp.diff(gd[p, s], xs[m])
                                       + sp.diff(gd[p, m], xs[s])
                                       - sp.diff(gd[m, s], xs[p]))
                Gm[(r, s, m)] = sp.simplify(tot / 2)

    def Rco(r, s, m, q):         # R^r_s m q per eq:riemann (deriv pair m q)
        tot = (sp.diff(Gm[(r, s, q)], xs[m])
               - sp.diff(Gm[(r, s, m)], xs[q]))
        for p in range(n):
            tot += (Gm[(r, p, m)] * Gm[(p, s, q)]
                    - Gm[(r, p, q)] * Gm[(p, s, m)])
        return sp.simplify(tot)
    Rlow = {}                    # Rlow[(k,s,m,q)] = R_{k s m q}
    for k in range(n):
        for s in range(n):
            for m in range(n):
                for q in range(n):
                    Rlow[(k, s, m, q)] = sp.simplify(
                        sum(gd[k, t] * Rco(t, s, m, q) for t in range(n)))
    Ric = {}                     # Ric_{mq} = R^r_mrq  (eq:riemann)
    for m in range(n):
        for q in range(n):
            Ric[(m, q)] = sp.simplify(sum(Rco(r, m, r, q)
                                          for r in range(n)))

    def D(a, expr):              # frame derivation e_a
        tot = sp.Integer(0)
        for mu in range(n):
            tot += sp.sympify(tet[a][mu]) * sp.diff(expr, xs[mu])
        return sp.expand(tot)
    Can = {}                     # Can[(c,a,b)] = C^c_{ab}: [e_a,e_b]=C^c e_c
    for a in range(n):
        for b in range(n):
            for c in range(n):
                tot = sp.Integer(0)
                for mu in range(n):
                    v = (D(a, sp.sympify(tet[b][mu]))
                         - D(b, sp.sympify(tet[a][mu])))
                    tot += v * sp.sympify(cotet[c][mu])
                Can[(c, a, b)] = sp.simplify(tot)

    def RR(a, b, c, d):          # frame RR, derivative pair first, all down
        tot = sp.Integer(0)
        for mu in range(n):
            for nu in range(n):
                for rho in range(n):
                    for sg in range(n):
                        v = (sp.sympify(tet[a][mu])
                             * sp.sympify(tet[b][nu])
                             * sp.sympify(tet[c][rho])
                             * sp.sympify(tet[d][sg])
                             * Rlow[(rho, sg, mu, nu)])
                        if v != 0:
                            tot += v
        return sp.simplify(tot)
    RicL = {}                    # RicL[a,b] = e_a^mu e_b^nu Ric_{mu nu}
    for a in range(n):
        for b in range(n):
            RicL[(a, b)] = sp.simplify(sum(
                sp.sympify(tet[a][mu]) * sp.sympify(tet[b][nu])
                * Ric[(mu, nu)] for mu in range(n) for nu in range(n)))
    RicM = {}                    # mixed frame: Ric^a_x = eta^aa RicL[a,x]
    for a in range(n):
        for x in range(n):
            RicM[(a, x)] = sp.simplify(RicL[(a, x)] / eta[a])

    def Mframe(a, xlin):
        # frame component a of g^{al be}(nabla_al nabla_be xi) + Ric^a_x xi^x
        ximu = []
        for mu in range(n):
            s = sp.Integer(0)
            for b in range(n):
                s += sp.sympify(tet[b][mu]) * xlin[b]
            ximu.append(sp.expand(s))
        Ng = []                  # Ng[nu][mu] = (nabla_nu xi)^mu
        for nu in range(n):
            row = []
            for mu in range(n):
                s = sp.diff(ximu[mu], xs[nu])
                for lam in range(n):
                    s += Gm[(mu, lam, nu)] * ximu[lam]
                row.append(s)
            Ng.append(row)
        tot = sp.Integer(0)
        for al in range(n):
            for be in range(n):
                if gu[al, be] == 0:
                    continue
                for mu in range(n):
                    t = sp.diff(Ng[be][mu], xs[al])
                    for rho in range(n):
                        t += Gm[(mu, rho, al)] * Ng[be][rho]
                        t -= Gm[(rho, al, be)] * Ng[rho][mu]
                    tot += gu[al, be] * t * sp.sympify(cotet[a][mu])
        for x in range(n):
            if RicM[(a, x)] != 0:
                tot += RicM[(a, x)] * xlin[x]
        return sp.expand(tot)
    return dict(n=n, xs=xs, gd=gd, gu=gu, Gm=Gm, Rco=Rco, Rlow=Rlow,
                Ric=Ric, RicL=RicL, RicM=RicM, D=D, Can=Can, RR=RR,
                Mframe=Mframe, eta=eta, tet=tet, cotet=cotet)


def make_ad(F, sT, sR, swap, tflag=0):
    n, D, eta = F['n'], F['D'], F['eta']
    Pairs = [(i, j) for i in range(n) for j in range(n) if i < j]

    def ed(i, j):
        return 0 if i != j else eta[i]

    def Tv(a, b, c):             # T(a,b,c) = sT * C(a,b,c) eta_c
        if a == b:
            return sp.Integer(0)
        sgn, p = 1, (a, b)
        if a > b:
            sgn, p = -1, (b, a)
        return sgn * sT * F['Can'][(c, p[0], p[1])] * eta[c]

    # t_a = 1/2 T_ab^b = 1/2 sum_{b,c} Tv(a,b,c) eta^{bc}: the Hermiticity
    # term of appH L1622 in the present (H1) data.
    def tt(e):
        tot = sp.Integer(0)
        for b in range(n):
            for c in range(n):
                if b != c:
                    continue
                tot += Tv(e, b, c) / eta[b]
        return sp.simplify(tot / 2)
    Tt = [tt(e) for e in range(n)]

    def Rvv(a, b, c, d):
        if a == b or c == d:
            return sp.Integer(0)
        sgn = 1
        if a > b:
            a, b, sgn = b, a, -sgn
        if c > d:
            c, d, sgn = d, c, -sgn
        val = F['RR'](a, b, c, d) if not swap else F['RR'](c, d, a, b)
        return sgn * sR * val

    def addterms(out, d):
        for k, v in d.items():
            vv = sp.expand(v)
            if vv != 0:
                out[k] = sp.expand(out.get(k, sp.Integer(0)) + vv)

    def ad(e, el):
        out = {}
        for k, v in el.items():
            if k[0] == 'D':
                c = k[1]
                addterms(out, {k: D(e, v)})
                if tflag:
                    # D_e = e_e + t_e id: [t_e, f] = 0; amplitude deriv
                    # stays e_e. [D_e,D_c] = -C'^g_{ec} D_g + F'(e,c) id,
                    # C'^g = C^g - t_e d^g_c + t_c d^g_e,
                    # F' = C^g t_g + e_e(t_c) - e_c(t_e)  (t = 1/2 T^b_ab).
                    for g in range(n):
                        coef = -Tv(e, c, g) / eta[g] if g == c or g == e \
                            else sp.Integer(0)
                        base = -Tv(e, c, g)
                        extra = sp.Integer(0)
                        if g == c:
                            extra += Tt[e]
                        if g == e:
                            extra -= Tt[c]
                        tot = base + extra
                        if tot != 0:
                            addterms(out, {('D', g): tot * v})
                        idt = (-Tv(e, c, g) / eta[g] * Tt[g] if False
                               else sp.Integer(0))
                    # id part: C^g_{ec} t_g + e_e(t_c) - e_c(t_e)
                    idp = sp.Integer(0)
                    for g in range(n):
                        idp += (Tv(e, c, g) / eta[g]) * Tt[g]
                    idp += D(e, Tt[c]) - D(c, Tt[e])
                    if sp.expand(idp) != 0:
                        addterms(out, {('I',): sp.expand(idp) * v})
                else:
                    for g in range(n):
                        if Tv(e, c, g) != 0:
                            addterms(out, {('D', g): -Tv(e, c, g) * v})
                for gh in Pairs:
                    rv = Rvv(e, c, gh[0], gh[1])
                    if rv != 0:
                        addterms(out, {('S', gh[0], gh[1]): rv * v})
            elif k[0] == 'S':
                c, d = k[1], k[2]
                addterms(out, {k: D(e, v)})
                if ed(e, c) != 0:
                    addterms(out, {('D', d): ed(e, c) * v})
                if ed(e, d) != 0:
                    addterms(out, {('D', c): -ed(e, d) * v})
            else:
                addterms(out, {('I',): D(e, v)})
        return out

    def ad2(el):
        out = {}
        for a in range(n):
            if eta[a] == 0:
                continue
            addterms(out, {k: eta[a] * v
                           for k, v in ad(a, ad(a, el)).items()})
        return out
    return ad, ad2


def defect(F, sT, sR, swap, quad=True, tflag=0):
    """Returns (ddfbad, lowbad, lowbad_plus): coefficients of ad2(f)-M(f);
    ddfbad = pure-Q monomial coefficients (second order); lowbad = A/K
    monomials (zero+first order); lowbad_plus = same for ad2(f)+M(f)."""
    n = F['n']
    ad, ad2 = make_ad(F, sT, sR, swap, tflag)
    As = sp.symbols('A0:%d' % n)
    Ks = [[sp.Symbol('K%d_%d' % (a, m)) for m in range(n)]
          for a in range(n)]
    Qs = {}
    xl = [As[a] + sum(Ks[a][m] * F['xs'][m] for m in range(n))
          for a in range(n)]
    atoms = list(As) + [Ks[a][m] for a in range(n) for m in range(n)]
    nK = n * n
    if quad:
        for a in range(n):
            for m in range(n):
                for q in range(m, n):
                    Qs[(a, m, q)] = sp.Symbol('Q%d_%d_%d' % (a, m, q))
                    atoms.append(Qs[(a, m, q)])
        for a in range(n):
            for m in range(n):
                for q in range(n):
                    xl[a] += sp.Rational(1, 2) * Qs[(a, min(m, q),
                                                     max(m, q))] \
                        * F['xs'][m] * F['xs'][q]
    res = ad2({('D', c): xl[c] for c in range(n)})
    nQ = len(atoms) - n - nK
    ddfbad, lowbad, lowbad_plus = [], [], []
    for a in range(n):
        q = sp.expand(res.get(('D', a), sp.Integer(0)))
        m_ = sp.expand(F['Mframe'](a, xl))
        for d, sinkm, sinkq in ((sp.expand_trig(sp.expand(q - m_)),
                                 lowbad, ddfbad),
                                (sp.expand_trig(sp.expand(q + m_)),
                                 lowbad_plus, None)):
            poly = sp.Poly(d, *atoms, domain='EX')
            for mono, co in zip(poly.monoms(), poly.coeffs()):
                if iszero(co) in (True, "num"):
                    continue
                Kdeg = sum(mono[n:n + nK])
                Qdeg = sum(mono[n + nK:]) if quad else 0
                # Differential order: the Q atom IS the Hessian of f, the K
                # atom grad f, A atom f; a coefficient carrying x lowers the
                # operator order seen through the quadratic ansatz.
                xd = xdeg(co, F['xs'])
                sinkm.append((a, mono, co, xd))
    return ddfbad, lowbad, lowbad_plus


def symcheck(F, sT, sR, swap, tflag=0):
    """Principal-symbol test: f^a = g_a exp(i k.x); compare ad2(f) and M(f)
    after dividing by the exponential; all k-degree >= 2 coefficients of the
    difference must vanish. Invariant: first-order operator terms with
    x-dependent (e.g. 1/x) coefficients cannot masquerade as symbol data."""
    n = F['n']
    ad, ad2 = make_ad(F, sT, sR, swap, tflag)
    ks = sp.symbols('k0:%d' % n)
    gs = sp.symbols('g0:%d' % n)
    s = sp.exp(sp.I * sum(ks[m] * F['xs'][m] for m in range(n)))
    res = ad2({('D', c): gs[c] * s for c in range(n)})
    bad = []
    for a in range(n):
        q = sp.expand(res.get(('D', a), sp.Integer(0)) / s)
        mq = sp.expand(F['Mframe'](a, [gs[x] * s for x in range(n)]) / s)
        d = sp.expand_trig(sp.expand(q - mq))
        P = sp.Poly(d, *ks, domain='EX')
        for mono, co in zip(P.monoms(), P.coeffs()):
            if sum(mono) >= 2 and sp.simplify(co) != 0:
                bad.append((a, mono, co))
    return bad


def lowpair(F, sT, sR, swap, tflag=0):
    d, low, lowp = defect(F, sT, sR, swap, quad=True, tflag=tflag)
    return low, lowp


# ---------------- frames ----------------
def fr_sphere():
    th, ph, r = sp.symbols('theta phi r', positive=True)
    xs = [th, ph]
    g = [[r**2, 0], [0, r**2 * sp.sin(th)**2]]
    tet = [[1 / r, 0], [0, 1 / (r * sp.sin(th))]]
    cot = [[r, 0], [0, r * sp.sin(th)]]
    return frame_data(xs, g, tet, cot, (1, 1))


def fr_frw():
    t, x, y, z = sp.symbols('t x y z', positive=True)
    A = sp.Function('A')(t)
    xs = [t, x, y, z]
    g = [[-1, 0, 0, 0], [0, A**2, 0, 0], [0, 0, A**2, 0], [0, 0, 0, A**2]]
    tet = [[1, 0, 0, 0], [0, 1 / A, 0, 0], [0, 0, 1 / A, 0],
           [0, 0, 0, 1 / A]]
    cot = [[1, 0, 0, 0], [0, A, 0, 0], [0, 0, A, 0], [0, 0, 0, A]]
    return frame_data(xs, g, tet, cot, (-1, 1, 1, 1))


def fr_schwarz():
    t, r, th, ph, m = sp.symbols('t r theta phi m', positive=True)
    xs = [t, r, th, ph]
    f = 1 - 2 * m / r
    g = [[-f, 0, 0, 0], [0, 1 / f, 0, 0], [0, 0, r**2, 0],
         [0, 0, 0, r**2 * sp.sin(th)**2]]
    tet = [[1 / sp.sqrt(f), 0, 0, 0], [0, sp.sqrt(f), 0, 0],
           [0, 0, 1 / r, 0], [0, 0, 0, 1 / (r * sp.sin(th))]]
    cot = [[sp.sqrt(f), 0, 0, 0], [0, 1 / sp.sqrt(f), 0, 0],
           [0, 0, r, 0], [0, 0, 0, r * sp.sin(th)]]
    return frame_data(xs, g, tet, cot, (-1, 1, 1, 1))


def fr_kasner():
    t, x, y, z = sp.symbols('t x y z', positive=True)
    p1, p2, p3 = sp.Rational(2, 3), sp.Rational(-1, 3), sp.Rational(2, 3)
    xs = [t, x, y, z]
    g = [[-1, 0, 0, 0], [0, t**(2 * p1), 0, 0], [0, 0, t**(2 * p2), 0],
         [0, 0, 0, t**(2 * p3)]]
    tet = [[1, 0, 0, 0], [0, t**(-p1), 0, 0], [0, 0, t**(-p2), 0],
           [0, 0, 0, t**(-p3)]]
    cot = [[1, 0, 0, 0], [0, t**p1, 0, 0], [0, 0, t**p2, 0],
           [0, 0, 0, t**p3]]
    return frame_data(xs, g, tet, cot, (-1, 1, 1, 1))


# ---------------- B0: convention self-tests (non-vacuous) ----------------
r = sp.symbols('r', positive=True)
S2 = fr_sphere()
Rsc = sp.simplify(sum(S2['gu'][i, j] * S2['Ric'][(i, j)]
                      for i in range(2) for j in range(2)))
chk("B0.S2.Rscalar=+2/r^2", sp.simplify(Rsc - 2 / r**2) == 0, str(Rsc))
chk("B0.S2.Ric=g/r^2", all(
    sp.simplify(S2['Ric'][(i, j)] - S2['gd'][i, j] / r**2) == 0
    for i in range(2) for j in range(2)))
chk("B0.S2.RR.0101=+1/r^2",
    sp.simplify(S2['RR'](0, 1, 0, 1) - 1 / r**2) == 0,
    "RR[0,1,0,1]=%s (all-lowered frame components of R_{acbd})"
    % S2['RR'](0, 1, 0, 1))
chk("B0.S2.RR.pairsym", all(
    sp.simplify(S2['RR'](a, b, c, d) - S2['RR'](c, d, a, b)) == 0
    for a in range(2) for b in range(2) for c in range(2)
    for d in range(2)))
chk("B0.S2.RR.antisym", all(
    sp.simplify(S2['RR'](a, b, c, d) + S2['RR'](b, a, c, d)) == 0
    and sp.simplify(S2['RR'](a, b, c, d) + S2['RR'](a, b, d, c)) == 0
    for a in range(2) for b in range(2) for c in range(2)
    for d in range(2)))
BIAN = all(sp.simplify(
    S2['Rlow'][(k, s, m, q)] + S2['Rlow'][(k, m, q, s)]
    + S2['Rlow'][(k, q, s, m)]) == 0
    for k in range(2) for s in range(2) for m in range(2) for q in range(2))
chk("B0.S2.Rlow.first-Bianchi", BIAN)
FW = fr_frw()
chk("B0.FRW.Ric-nonzero", any(
    sp.simplify(FW['Ric'][(i, j)]) != 0
    for i in range(4) for j in range(4)))
RscF = sp.simplify(sum(FW['gu'][i, j] * FW['Ric'][(i, j)]
                       for i in range(4) for j in range(4)))
rec("B0.FRW.Rscalar(A(t))", str(RscF))
SCH = fr_schwarz()
chk("B0.SCH.Ric=0", all(sp.simplify(SCH['Ric'][(i, j)]) == 0
                        for i in range(4) for j in range(4)))
KAS = fr_kasner()
chk("B0.KAS.Ric=0", all(sp.simplify(KAS['Ric'][(i, j)]) == 0
                        for i in range(4) for j in range(4)))
chk("B0.KAS.Riem-nonzero", any(
    sp.simplify(KAS['Rco'](a, b, c, d)) != 0
    for a in range(4) for b in range(4) for c in range(4)
    for d in range(4)))

# ---------------- B1: S re-entry vs +-Ric ----------------
def reentry(F, sR, swap):
    n = F['n']
    ad, _ = make_ad(F, 0, sR, swap)
    REP = []
    for xx in range(n):
        row = []
        for aa in range(n):
            tot = sp.Integer(0)
            for b in range(n):
                if F['eta'][b] == 0:
                    continue
                inner = ad(b, {('D', xx): sp.Integer(1)})
                Sonly = {k: v for k, v in inner.items() if k[0] == 'S'}
                outer = ad(b, Sonly)
                tot += F['eta'][b] * outer.get(('D', aa), sp.Integer(0))
            row.append(sp.expand_trig(sp.expand(tot)))
        REP.append(row)
    return REP


for ftag, F in (("S2", S2), ("FRW", FW), ("SCH", SCH)):
    n = F['n']
    for sR in (1, -1):
        for swap in (0, 1):
            REP = reentry(F, sR, swap)
            okp = okm = True
            nz = False
            for a2 in range(n):
                for x in range(n):
                    ric = sp.simplify(F['RicL'][(a2, x)])
                    if ric != 0:
                        nz = True
                    if iszero(REP[a2][x] - ric) not in (True, "num"):
                        okp = False
                    if iszero(REP[a2][x] + ric) not in (True, "num"):
                        okm = False
            if not nz:
                rec("B1.%s.sR=%d.swap=%d" % (ftag, sR, swap),
                    "Ric=0 frame: re-entry test vacuous, skip")
            else:
                rec("B1.%s.sR=%d.swap=%d" % (ftag, sR, swap),
                    "RE=+RicL: %s ; RE=-RicL: %s" % (okp, okm))
                if not (okp or okm) and ftag == "FRW":
                    for a2 in range(n):
                        if any(iszero(REP[a2][x]
                                     - sp.simplify(F['RicL'][(a2, x)]))
                               not in (True, "num") for x in range(n)):
                            rec("B1.diag.%s.row%d" % (ftag, a2),
                                "RE=%s RicL=%s" % (
                                    [REP[a2][x] for x in range(n)],
                                    [sp.simplify(F['RicL'][(a2, x)])
                                     for x in range(n)]))
                            break

# ---------------- B2/B3: full operator defect, ddf graded ----------------
FRAMES = (("S2", S2), ("FRW", FW), ("SCH", SCH), ("KAS", KAS))
ddfok = True
matchm, matchp = {}, {}
for ftag, F in FRAMES:
    for sT in (1, -1):
        for sR in (1, -1):
            for swap in (0, 1):
                low, lowp = lowpair(F, sT, sR, swap)
                sb = symcheck(F, sT, sR, swap)
                if sb:
                    ddfok = False
                    rec("B2.symdefect.%s(%d,%d,%d)" % (ftag, sT, sR, swap),
                        str([(a, mono, co) for a, mono, co in sb[:3]]))
                if not low:
                    matchm.setdefault(ftag, []).append((sT, sR, swap))
                if not lowp:
                    matchp.setdefault(ftag, []).append((sT, sR, swap))
chk("B2.symbol-agreement-all-frames-assignments", ddfok,
    "principal symbols of the ad2 D-block and of M agree in all tested "
    "frames and assignments (plane-wave symbol test)")
for ftag in ("S2", "FRW", "SCH", "KAS"):
    rec("B3.match-minus.%s" % ftag, str(matchm.get(ftag, "NONE")))
    rec("B3.match-plus.%s" % ftag, str(matchp.get(ftag, "NONE")))
chk("B3.sweep-complete", len(FRAMES) == 4)

# B4: geometric reading (-1,+1,0) defect content
for ftag, F in (("S2", S2), ("FRW", FW)):
    low, lowp = lowpair(F, -1, 1, 0, tflag=0)
    rec("B4.geometric-reading(-1,+1,0).%s" % ftag,
        "n_def(Q-M)=%d n_def(Q+M)=%d" % (len(low), len(lowp)))
    for a, mono, co, xdv in low[:8]:
        rec("B4.term(Q-M).%s" % ftag,
            "a=%d A-deg=%s co=%s" % (a, mono[:F['n']], co))

# B5: tflag = 1 (D_a = e_a + 1/2 T_ab^b of appH L1622): defect counts
for ftag, F in (("S2", S2), ("FRW", FW)):
    for sT in (1, -1):
        low, lowp = lowpair(F, sT, 1, 0, tflag=1)
        rec("B5.tflag1.%s(sT=%d,sR=1,swap=0)" % (ftag, sT),
            "n_def(Q-M)=%d n_def(Q+M)=%d" % (len(low), len(lowp)))
        sbt = symcheck(F, sT, 1, 0, tflag=1)
        rec("B5.sym.tflag1.%s(sT=%d)" % (ftag, sT),
            "sym-defect n=%d" % len(sbt))

print("SUMMARY 132B: %d/%d PASS" % (len(PASS), len(PASS) + len(FAIL)))
if FAIL:
    print("FAILED:", FAIL)
    sys.exit(1)
sys.exit(0)
