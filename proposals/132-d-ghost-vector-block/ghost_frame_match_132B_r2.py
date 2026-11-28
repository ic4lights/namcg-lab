# -*- coding: utf-8 -*-
# Script 132B-r2: geometric realization test of the class-derived ghost
# D-block against the manuscript-pinned operator
#   M xi = g^{ab} nabla_a nabla_b xi + R^mu_nu xi^nu     (appH sec:status-D;
#   supplied infrared input; R = +2 unit-sphere calibration fixes the
#   overall sign together with the variation direction g_t = g + t L_xi g,
#   review-125 finding 1; both Q - M and Q + M tested).
#
# ROUND-2 CONVENTION PIN (F2 / F4-epsilon). The printed class relation
# (appH L1616-1636) is read with STANDARD Einstein summation: the raised
# pair of the array R_ab{}^{cd} is the eta-eta raise of the lowered frame
# components, storage mode 'std' below:
#   R_ab{}^{cd} = sR * eta^cc eta^dd RR(a,b,c,d),  RR = all-lowered frame
#   Riemann, derivative pair FIRST (eq:riemann; B0 pins RR(0,1,0,1) =
#   +1/r^2 on S^2).
# Expectation (replaces the r1 header line flagged in J7): the class-
# standard re-entry of the S-branch into the D component of
# [D^a,[D_a,D_b]] equals sR * (mixed Ric) on every frame; at the L1630
# identification sign (array = -(eq:riemann) components, J3) it is
# -Ric_b{}^e f^b. The r1 lowered-label storage is retained only as the
# named diagnostic U_xa = sum_b R_bxba (mode 'low'), related to the
# weighted Ricci trace by the F1 identity U = W + 2*sum_{eta_bb=-1}
# (sign +2, tested directly for ALL (x,a) on all four frames in B1r2).
# Hypothesis class under test (unchanged from r1):
#  (H1) class data read OFF a tetrad + Levi-Civita connection:
#       D_a = e_a (bare frame derivations) or e_a + t_a id with
#       t_a = 1/2 T_ab^b of the class (the Hermiticity term of appH
#       L1622), F = 0 initially,
#       T(a,b,c) = sT * C(a,b,c) lowered by eta (C = anholonomy of e),
#       class curvature array = sR * RR (or pair-swapped), S-derivations
#       via [S_cd, D_a] = eta_ad D_c - eta_ac D_d;
#  (H2) vector fluctuation lives in A.D with bare frame amplitudes.
# Test: coefficient identity in f^a(x) = A_a + K x (+ 1/2 Q x x in quad
# mode). Frames: S^2, FLRW with A(t) a genuine function (Ric != 0),
# Schwarzschild, Kasner (Ric = 0). Both global signs tested: defect(Q - M)
# and defect(Q + M). Conventions: eq:christoffel / eq:riemann as printed
# in ch02; signature (-,+,+,+). Exit 0 + "SUMMARY 132B-r2: n/n PASS" iff
# all convention and structural checks pass; match/no-match of M is
# reported as REC data.
import sys
import sympy as sp

PASS, FAIL = [], []


def chk(name, ok, extra=""):
    (PASS if ok else FAIL).append(name)
    print(("PASS " if ok else "FAIL ") + name
          + (("  " + extra) if extra else ""))


def rec(name, msg):
    print("REC " + name + ": " + msg)


def fired(name, fn):
    """Positive control: fn injects a fault into the guard under test and
    returns True iff the guard rejects the fault (memory rule)."""
    try:
        ok = bool(fn())
    except AssertionError:
        chk("CONTROL-ERROR:" + name, False,
            "control itself raised unexpectedly")
        return False
    if ok:
        print("GUARD-FIRED " + name)
        return True
    chk("CONTROL-DEAD:" + name, False,
        "guard did not react to the injected fault")
    return False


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
    Gm = {}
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
    Rlow = {}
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
        Ng = []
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


def make_ad(F, sT, sR, swap, tflag=0, storage='std'):
    """storage='std': class array = sR * eta^cc eta^dd RR (printed raised
    pair, F2 pin); storage='low': class array components = sR * RR (the r1
    lowered-label diagnostic reproducing U_xa = sum_b R_bxba).
    tflag (r2 repair, J15/F4-delta): D_a = e_a + t_a id; the commutator
    [e_c+t_c, e_e+t_e] = [e_c,e_e] + (e_c(t_e)-e_e(t_c)) id contributes
    ONLY the identity component (script 132A-r2, A3); the r1 spurious
    delta-type D-coefficient terms are removed."""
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

    # t_a = 1/2 T_ab^b: the Hermiticity term of appH L1622 in (H1) data.
    def tt(e):
        tot = sp.Integer(0)
        for b in range(n):
            tot += Tv(e, b, b) / eta[b]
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
        if storage == 'std':
            val = val * eta[c] * eta[d]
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
                    # D_a = e_a + t_a id: [t_e, f] = 0; curvature/S term
                    # unchanged; the t-part of [D_e, D_c] is
                    # C^g_{ec} t_g + e_e(t_c) - e_c(t_e) times id ONLY
                    # (132A-r2 A3; no delta-type D-coefficient terms).
                    for g in range(n):
                        if Tv(e, c, g) != 0:
                            addterms(out, {('D', g): -Tv(e, c, g) * v})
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


def defect(F, sT, sR, swap, quad=True, tflag=0, storage='std'):
    """Returns (ddfbad, lowbad, lowbad_plus): coefficients of ad2(f)-M(f);
    ddfbad = pure-Q monomial coefficients (second order); lowbad = A/K
    monomials (zero+first order); lowbad_plus = same for ad2(f)+M(f)."""
    n = F['n']
    ad, ad2 = make_ad(F, sT, sR, swap, tflag, storage)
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
                xd = xdeg(co, F['xs'])
                sinkm.append((a, mono, co, xd))
    return ddfbad, lowbad, lowbad_plus


def symcheck(F, sT, sR, swap, tflag=0, storage='std'):
    """Principal-symbol test: f^a = g_a exp(i k.x); compare ad2(f) and
    M(f) after dividing by the exponential; all k-degree >= 2
    coefficients of the difference must vanish."""
    n = F['n']
    ad, ad2 = make_ad(F, sT, sR, swap, tflag, storage)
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


def lowpair(F, sT, sR, swap, tflag=0, storage='std'):
    d, low, lowp = defect(F, sT, sR, swap, quad=True, tflag=tflag,
                          storage=storage)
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
# Typed anholonomy records (F3: the script frames are anholonomic, so the
# class torsion T = sT * C is nonzero; the sT=0 probe isolates curvature
# content, the sR=0 probe isolates torsion content; the defect terms are
# typed by which probe retains them).
for ftag, F in (("S2", S2), ("FRW", FW), ("SCH", SCH), ("KAS", KAS)):
    nc = sum(1 for kk in F['Can'] if sp.simplify(F['Can'][kk]) != 0)
    rec("B0.anholonomy.%s" % ftag,
        "Can nonzero components=%d (frame is %s)"
        % (nc, "anholonomic" if nc else "holonomic"))


# ---------------- B1r2: re-entry under both readings, ALL (x,a) ----------
def reentry(F, sR, swap, storage='std'):
    """D-component of sum_b eta^bb [D_b,[D_b,D_x]] restricted to the
    curvature-loop (S-branch) channel, constant input amplitude; returns
    matrix REP[x][a] (row x = input D_x, col a = output D_a)."""
    n = F['n']
    ad, _ = make_ad(F, 0, sR, swap, 0, storage)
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


FRAMES = (("S2", S2), ("FRW", FW), ("SCH", SCH), ("KAS", KAS))
psym = all(
    sp.simplify(F['RR'](a, b, c, d) - F['RR'](c, d, a, b)) == 0
    for _, F in FRAMES for a in range(F['n']) for b in range(F['n'])
    for c in range(F['n']) for d in range(F['n']))
chk("B0.pair-sym-RR-all-frames", psym,
    "lowered frame Riemann pair-symmetric on all four frames "
    "(Levi-Civita): swap=1 storage degenerate at the re-entry level")


def arr(F, key):
    n, eta = F['n'], F['eta']
    U, W, Ng = {}, {}, {}
    for x in range(n):
        for a in range(n):
            U[(x, a)] = sp.expand_trig(sp.expand(
                sum(F['RR'](b, x, b, a) for b in range(n))))
            W[(x, a)] = sp.expand_trig(sp.expand(
                sum(eta[b] * F['RR'](b, x, b, a) for b in range(n))))
            Ng[(x, a)] = sp.expand_trig(sp.expand(
                sum(F['RR'](b, x, b, a) for b in range(n)
                    if eta[b] == -1)))
    return U, W, Ng


# Empirical rule pinning on FRW (Ric != 0, Lorentzian): std re-entry at
# (sR=+1, swap=0) vs candidate mixed-Ricci targets.
FWn = FW['n']
REPp = reentry(FW, 1, 0, 'std')
CAND = {
    'sR*eta^aa*RicL': lambda F, x, a: F['RicL'][(x, a)] * F['eta'][a],
    '-sR*eta^aa*RicL': lambda F, x, a: -F['RicL'][(x, a)] * F['eta'][a],
    'sR*eta^xx*RicL': lambda F, x, a: F['RicL'][(x, a)] * F['eta'][x],
    '-sR*eta^xx*RicL': lambda F, x, a: -F['RicL'][(x, a)] * F['eta'][x],
}
hit = []
for cname, cf in CAND.items():
    if all(iszero(sp.simplify(REPp[x][a] - cf(FW, x, a))) in (True, "num")
           for x in range(FWn) for a in range(FWn)):
        hit.append(cname)
STRUCT = 'sR*eta^aa*RicL'
chk("B1r2.std-rule-is-structural-on-FRW", STRUCT in hit,
    "matching candidates: %s; all four package frames have diagonal "
    "Ricci, so the eta^aa and eta^xx placements coincide numerically "
    "here; the identification structure R_ab{}^{ae} = Ric_b{}^e (upper "
    "output slot e) fixes the eta^aa placement (appH L1626-1630)"
    % str(hit))
RULE = STRUCT
rec("B1r2.std-rule", RULE)
okrule = True
for ftag, F in FRAMES:
    for sR in (1, -1):
        for swap in (0, 1):
            REP = reentry(F, sR, swap, 'std')
            cf = CAND[RULE]
            for x in range(F['n']):
                for a in range(F['n']):
                    tgt = sp.simplify(sR * cf(F, x, a))
                    if iszero(sp.simplify(REP[x][a] - tgt)) not in (
                            True, "num"):
                        okrule = False
                        rec("B1r2.rule.fail", "%s sR=%d sw=%d (%d,%d): %s "
                            "vs %s" % (ftag, sR, swap, x, a, REP[x][a],
                                       tgt))
chk("B1r2.std-reentry-is-mixed-Ricci-all-frames-all-xa", okrule,
    "class-standard (std-storage) S re-entry = sR * (mixed Ricci) for all "
    "frames, signs, swaps and ALL (x,a): consistent with appH L1626-1630 "
    "identification (at sR=-1, -Ric_b{}^e) and non-vacuous on Ricci-flat "
    "SCH/KAS where it vanishes exactly as Ric does")

# Diagnostic half (F4-alpha): the lowered-label (r1) storage reproduces the
# unweighted trace U_xa = sum_b R_bxba; the corrected F1 identity
# U = W + 2*sum_{eta_bb=-1} is tested DIRECTLY for ALL (x,a) per frame.
CANDW = {'RicL': lambda F, x, a: F['RicL'][(x, a)],
         '-RicL': lambda F, x, a: -F['RicL'][(x, a)]}
hitW = [cw for cw, cf in CANDW.items()
        if all(iszero(sp.simplify(arr(FW, None)[1][(x, a)]
                                  - cf(FW, x, a))) in (True, "num")
               for x in range(FWn) for a in range(FWn))]
chk("B1r2.W-rule-on-FRW", hitW == ['RicL'], str(hitW))
RULEW = 'RicL' if hitW == ['RicL'] else None
okdiag = True
nonvac = {}
for ftag, F in FRAMES:
    n, eta = F['n'], F['eta']
    U, W, Ng = arr(F, None)
    REPl = reentry(F, 1, 0, 'low')
    for x in range(n):
        for a in range(n):
            # (1) low storage reproduces the unweighted diagnostic U
            if iszero(sp.simplify(REPl[x][a] - U[(x, a)])) not in (
                    True, "num"):
                okdiag = False
                rec("B1r2.lowU.fail", "%s(%d,%d): %s vs %s"
                    % (ftag, x, a, REPl[x][a], U[(x, a)]))
            # (2) corrected +2 identity, all (x,a)
            if iszero(sp.simplify(U[(x, a)] - (W[(x, a)]
                                               + 2 * Ng[(x, a)]))) not in (
                    True, "num"):
                okdiag = False
                rec("B1r2.F1plus2.fail", "%s(%d,%d)" % (ftag, x, a))
            # (3) weighted trace W = Ric_{xa} (eq:riemann Ric_mn =
            # R^r_mrn: sum of eta^bb over the first slot IS the Ricci
            # trace): bare +-RicL rule, pinned on FRW here.
            cf = CANDW[RULEW]
            if iszero(sp.simplify(W[(x, a)] - cf(F, x, a))) not in (
                    True, "num"):
                okdiag = False
                rec("B1r2.W-vs-Ricci.fail", "%s(%d,%d): %s vs %s"
                    % (ftag, x, a, W[(x, a)], cf(F, x, a)))
    nonvac[ftag] = (
        any(iszero(U[(x, a)] - W[(x, a)]) not in (True, "num")
            for x in range(n) for a in range(n)),
        any(iszero(U[(x, a)]) not in (True, "num")
            for x in range(n) for a in range(n)))
    rec("B1r2.nonvacuity.%s" % ftag,
        "U differs from W somewhere: %s ; U nonzero somewhere: %s"
        % (nonvac[ftag][0], nonvac[ftag][1]))
chk("B1r2.diagnostic-identity-all-xa", okdiag,
    "low storage = U (operator reproduction), F1 +2 identity and weighted "
    "trace = mixed Ricci, tested for ALL (x,a) on all four frames")
rec("B1r2.lorentz-contrast",
    "on SCH/KAS (Ric=0) the diagnostic U is nonzero while the "
    "class-standard re-entry vanishes exactly like Ric: the r1 'neither "
    "+Ric nor -Ric' evidence was an artifact of the unweighted lowered "
    "diagnostic, not of the printed class relation")


def _b1_control():
    # Inject the wrong (-2) identity: it must FAIL on a Lorentzian frame
    # component with a timelike contribution (FRW (1,1), J13 values).
    U, W, Ng = arr(FW, None)
    d = sp.simplify(U[(1, 1)] - (W[(1, 1)] - 2 * Ng[(1, 1)]))
    return iszero(d) not in (True, "num")


fired("B1r2.minus2-identity-rejected-control", _b1_control)

# ---------------- B2r2/B3r2: sweep under the pinned convention ---------
# F5 carries r1's structural core: (i) symbol agreement and (iii) the
# Q+/M non-match are convention-independent in structure; re-run here
# under storage='std' (the F2 pin) so every number in r2 is produced
# under ONE declared convention.
oksym = True
for ftag, F in FRAMES:
    for sT in (1, -1):
        for sR in (1, -1):
            for swap in (0, 1):
                bad = symcheck(F, sT, sR, swap, 0, 'std')
                if bad:
                    oksym = False
                    rec("B2r2.symbol-defect.%s" % ftag,
                        "sT=%+d sR=%+d swap=%d : %d nonzero k>=2 coeffs"
                        % (sT, sR, swap, len(bad)))
chk("B2r2.symbol-agreement-all-frames-std", oksym,
    "principal symbol of the class-standard ghost agrees with the "
    "supplied M on all 4 frames x 8 sign/swap assignments (std storage)")

okswp = True
for ftag, F in FRAMES:
    mm = []
    for sT in (1, -1):
        for sR in (1, -1):
            for swap in (0, 1):
                d, low, lowp = defect(F, sT, sR, swap, quad=True,
                                      tflag=0, storage='std')
                if not low:
                    mm.append(("Q-M", sT, sR, swap))
                if not lowp:
                    mm.append(("Q+M", sT, sR, swap))
    if mm:
        okswp = False
    rec("B3r2.match-%s" % ftag, "NONE" if not mm else str(mm))
chk("B3r2.no-match-all-frames-std", okswp,
    "Q -/+ M never realised (A/K defect nonempty) on any of the four "
    "frames, all 8 assignments, std storage (bounded negative (iii))")
rec("B3r2.scope", "same 4x8 grid as r1's B3, re-run under storage='std'; "
    "structure of the negative is convention-independent (review F5)")

# ---------------- B4r2: defect statistics re-pinned under std ----------
# F3: r1's counts/coefficient were pair-convention outputs; re-pin under
# the F2 convention and type the surviving zero-order content by term.
def a0_coef(low):
    """Coefficients of the pure-A0 monomial (zeroth order, a=0 row)."""
    out = []
    for (a, mono, co, xd) in low:
        if a == 0 and mono[0] == 1 and \
                all(v == 0 for i, v in enumerate(mono) if i != 0):
            out.append(sp.simplify(co))
    return out

for ftag, F in (("S2", S2), ("FRW", FW)):
    for sR, tag in ((-1, "sR-1-L1630-id"), (1, "sR+1-r1-sign")):
        d, low, lowp = defect(F, -1, sR, 0, quad=True, tflag=0,
                              storage='std')
        rec("B4r2.counts.%s.%s" % (ftag, tag),
            "sT=-1 swap=0 std: n_def(Q-M)=%d n_def(Q+M)=%d "
            "(r1 lowered-storage pair: 15/18 on S2, 75/90 on FRW)"
            % (len(low), len(lowp)))

dM, lowM, lowpM = defect(FW, -1, -1, 0, quad=True, tflag=0, storage='std')
dP, lowP, lowpP = defect(FW, -1, 1, 0, quad=True, tflag=0, storage='std')
z1 = a0_coef(lowM)
z2 = a0_coef(lowP)
tt_ = sp.Symbol('t', positive=True)
AA = sp.Function('A')(tt_)
zexp = sp.simplify(-6 * sp.diff(AA, tt_, 2) / AA
                   - 3 * sp.diff(AA, tt_)**2 / AA**2)
rec("B4r2.FRW-zeroth-A0.sR-1", str(z1))
rec("B4r2.FRW-zeroth-A0.sR+1", str(z2))
chk("B4r2.FRW-zeroth-repin",
    len(z1) == 1 and sp.simplify(z1[0] - zexp) == 0 and len(z2) == 1
    and sp.simplify(z2[0] - zexp) != 0,
    "re-pinned L1630-sign zeroth-order A0 coefficient equals the r1 "
    "recorded -6A''/A - 3(A')^2/A^2 (J19) while the sR=+1 std reading "
    "differs: the recorded number is a convention output, now pinned")

# --- F3 typed probes on FRW: what kind of terms survive at zeroth order?
# The frame is anholonomic (B0.anholonomy.FRW: Can nonzero), so even the
# sT=0 torsion-free reading of this frame keeps Gamma-dot and Gamma-Gamma
# curvature/anholonomy content; T = sT * C is NOT zero at sT=+-1.
d_curv, low_curv, _ = defect(FW, 0, 1, 0, quad=True, tflag=0, storage='std')
d_tors, low_tors, _ = defect(FW, 1, 0, 0, quad=True, tflag=0, storage='std')
rec("B4r2.FRW-typed.curvature-only",
    "sT=0 (torsion off, anholonomic curvature kept), sR=+1: "
    "n_def(Q-M)=%d ; a0 = %s" % (len(low_curv), str(a0_coef(low_curv))))
rec("B4r2.FRW-typed.torsion-only",
    "sR=0 (curvature array off), sT=+1: n_def(Q-M)=%d ; a0 = %s"
    % (len(low_tors), str(a0_coef(low_tors))))
chk("B4r2.FRW-typed-both-live",
    len(low_curv) > 0 and len(low_tors) > 0,
    "both typed sub-defects nonempty: the zero-order defect content is "
    "mixed curvature/anholonomy AND torsion-square type; the r1 blanket "
    "'torsion-square' label is withdrawn (F3)")

# ---------------- B5r2: repaired t_a model, full 8-assignment sweep ----
def tt_of(F, e, sT=1):
    """t_e = 1/2 T_ab{}^b of the sT-scaled torsion (make_ad's tt)."""
    eta = F['eta']
    tot = sp.Integer(0)
    for b in range(F['n']):
        if b == e:
            continue
        sgn, p = (1, (e, b)) if e < b else (-1, (b, e))
        tot += sgn * sT * F['Can'][(b, p[0], p[1])]
    return sp.simplify(tot / 2)

for _ft, _F in FRAMES:
    rec("B5r2.tnonvacuity." + _ft,
        "t_a(sT=1) = %s" % str([tt_of(_F, e) for e
                                in range(_F['n'])]))
oks5 = True
nz5 = True
for ftag, F in FRAMES:
    for sT in (1, -1):
        for sR in (1, -1):
            for swap in (0, 1):
                l0, lp0 = lowpair(F, sT, sR, swap, 0, 'std')
                l1, lp1 = lowpair(F, sT, sR, swap, 1, 'std')
                bad1 = symcheck(F, sT, sR, swap, 1, 'std')
                if bad1:
                    oks5 = False
                    rec("B5r2.symbol.fail",
                        "%s sT=%+d sR=%+d swap=%d: %d k>=2 coeffs"
                        % (ftag, sT, sR, swap, len(bad1)))
                if not (l0 and lp0 and l1 and lp1):
                    nz5 = False
                    rec("B5r2.vanish.%s.%+d%+d%d"
                        % (ftag, sT, sR, swap), "defect list empty")
                rec("B5r2.counts.%s.%+d%+d%d" % (ftag, sT, sR, swap),
                    "tflag=0: n(Q-M)=%d n(Q+M)=%d ; tflag=1: n(Q-M)=%d "
                    "n(Q+M)=%d" % (len(l0), len(lp0), len(l1), len(lp1)))
chk("B5r2.symbol-untouched-all-cells", oks5,
    "t_a-adjoined bracket keeps the principal symbol on all 32 cells "
    "(4 frames x 8 assignments; F4-gamma sweep widened to the full "
    "frame list, repaired model)")
chk("B5r2.defect-nonzero-all-cells", nz5,
    "Q-M and Q+M defects are nonzero on all 32 cells for tflag=0 and "
    "tflag=1: the bounded negative (iii) is stable under the repaired "
    "t_a adjacency on the full four-frame list, and the adjoining "
    "t_a sentence is scoped to this sweep (r1: 4 cells, two of eight, "
    "contaminated model)")

print("SUMMARY 132B-r2: %d/%d PASS"
      % (len(PASS), len(PASS) + len(FAIL)))
if FAIL:
    print("FAILED:", FAIL)
    sys.exit(1)
sys.exit(0)
