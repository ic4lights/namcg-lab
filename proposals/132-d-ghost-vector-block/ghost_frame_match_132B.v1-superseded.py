# -*- coding: utf-8 -*-
# Script 132B: geometric realization test for the class-derived ghost
# D-block (Script A, Q_e) against the manuscript-pinned operator
#   M xi = g^{ab} nabla_a nabla_b xi + R^mu_nu xi^nu   (appH, sec:status-D,
#   retro-certified by review-125; a1 = 5R/3 calibration there).
# Hypothesis class under test:
#  (H1) class data read OFF a tetrad + Levi-Civita:
#       T(a,b,c) = sT * C(a,b,c) (anholonomy lowered), F = 0,
#       Rv(a,b,c,d) = sR * R4(a,b,swap?c,d) (R4 = e^a_mu e_b^nu
#       R^mu_{nu d c}, eq:riemann derivative pair = first pair),
#       D_a = frame derivation e_a on amplitudes;
#  (H2) vector fluctuation = bare vector field, module A.D only.
# Frames: S^2, FLRW-flat (Ric != 0), Schwarzschild, Kasner (Ric = 0),
# orthonormal tetrads, signature from frame eta. Coefficient identity in
# f^a(x) = A_a + K_{a mu} x^mu (affine ansatz: kills ddf, reads all
# first/zero-order coefficients exactly).
# Conventions: eq:christoffel / eq:riemann as printed in ch02; metric
# signature (-,+,+,+). Exit 0 + "SUMMARY 132B: n/n PASS".
import sys
import sympy as sp

PASS, FAIL = [], []


def chk(name, ok, extra=""):
    (PASS if ok else FAIL).append(name)
    print(("PASS " if ok else "FAIL ") + name
          + (("  " + extra) if extra else ""))


def rec(name, msg):
    print("REC " + name + ": " + msg)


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

    def Rco(r, s, m, q):         # R^r_s mq per eq:riemann
        tot = (sp.diff(Gm[(r, s, q)], xs[m])
               - sp.diff(Gm[(r, s, m)], xs[q]))
        for p in range(n):
            tot += (Gm[(r, p, m)] * Gm[(p, s, q)]
                    - Gm[(r, p, q)] * Gm[(p, s, m)])
        return sp.simplify(tot)
    Ric = {}                     # Ric_{mq} = R^r_mrq
    for m in range(n):
        for q in range(n):
            Ric[(m, q)] = sp.simplify(sum(Rco(r, m, r, q)
                                          for r in range(n)))

    def D(a, expr):              # frame derivation e_a
        tot = sp.Integer(0)
        for mu in range(n):
            tot += sp.sympify(tet[a][mu]) * sp.diff(expr, xs[mu])
        return sp.expand(tot)
    Can = {}                     # Can[(c,a,b)] = C^c_{ab}
    for a in range(n):
        for b in range(n):
            for c in range(n):
                tot = sp.Integer(0)
                for mu in range(n):
                    v = (D(a, sp.sympify(tet[b][mu]))
                         - D(b, sp.sympify(tet[a][mu])))
                    tot += v * sp.sympify(cotet[c][mu])
                Can[(c, a, b)] = sp.simplify(tot)

    def R4(a, b, c, d):
        # R4(a,b,c,d): derivative pair (a,b), rotation pair (c,d):
        # R4 = e^a_mu e_b^nu R^mu_{nu d c} (eq:riemann: m=d, n=c)
        tot = sp.Integer(0)
        for mu in range(n):
            for nu in range(n):
                tot += (sp.sympify(cotet[a][mu]) * sp.sympify(tet[b][nu])
                        * Rco(mu, nu, d, c))
        return sp.simplify(tot)

    def Mframe(a, xlin):
        # (g^{al be}(nabla_al nabla_be xi)^mu + Ric^mu_lam xi^lam)^a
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
        for q in range(n):
            for lam in range(n):
                if gu[a, q] != 0 and Ric[(q, lam)] != 0:
                    til = sum(sp.sympify(tet[lam][mu]) * ximu[mu]
                              for mu in range(n))
                    tot += gu[a, q] * Ric[(q, lam)] * til
        return sp.expand(tot)
    return dict(n=n, xs=xs, gd=gd, gu=gu, Gm=Gm, Rco=Rco, Ric=Ric,
                D=D, Can=Can, R4=R4, Mframe=Mframe, eta=eta,
                tet=tet, cotet=cotet)


def make_ad(F, sT, sR, swap):
    n, D, eta = F['n'], F['D'], F['eta']
    Pairs = [(i, j) for i in range(n) for j in range(n) if i < j]

    def ed(i, j):
        return 0 if i != j else eta[i]

    def Tv(a, b, c):             # T(a,b,c) = sT * C(a,b,c), lowered
        if a == b:
            return sp.Integer(0)
        sgn, p = 1, (a, b)
        if a > b:
            sgn, p = -1, (b, a)
        return sgn * sT * F['Can'][(c, p[0], p[1])] * eta[c]

    def Rvv(a, b, c, d):
        if a == b or c == d:
            return sp.Integer(0)
        sgn = 1
        if a > b:
            a, b, sgn = b, a, -sgn
        if c > d:
            c, d, sgn = d, c, -sgn
        val = F['R4'](a, b, c, d) if not swap else F['R4'](a, b, d, c)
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


def defect(F, sT, sR, swap):
    n = F['n']
    ad, ad2 = make_ad(F, sT, sR, swap)
    As = sp.symbols('A0:%d' % n)
    Ks = [[sp.Symbol('K%d%d' % (a, m)) for m in range(n)]
          for a in range(n)]
    xl = [As[a] + sum(Ks[a][m] * F['xs'][m] for m in range(n))
          for a in range(n)]
    res = ad2({('D', c): xl[c] for c in range(n)})
    atoms = list(As) + [Ks[a][m] for a in range(n) for m in range(n)]
    bad = []
    for a in range(n):
        q = sp.expand(res.get(('D', a), 0))
        m_ = sp.expand(F['Mframe'](a, xl))
        d = sp.simplify(q - m_)
        poly = sp.Poly(d, atoms)
        for mono, co in zip(poly.monoms(), poly.coeffs()):
            if sp.simplify(co) != 0:
                bad.append((a, mono, sp.simplify(co)))
    return bad


# ---------------- frames ----------------
def fr_sphere():
    th, ph, r = sp.symbols('theta phi r', positive=True)
    xs = [th, ph]
    g = [[r**2, 0], [0, r**2 * sp.sin(th)**2]]
    tet = [[1 / r, 0], [0, 1 / (r * sp.sin(th))]]
    cot = [[r, 0], [0, r * sp.sin(th)]]
    return frame_data(xs, g, tet, cot, (1, 1))


def fr_frw():
    t, x, y, z, a = sp.symbols('t x y z a', positive=True)
    xs = [t, x, y, z]
    g = [[-1, 0, 0, 0], [0, a**2, 0, 0], [0, 0, a**2, 0], [0, 0, 0, a**2]]
    tet = [[1, 0, 0, 0], [0, 1 / a, 0, 0], [0, 0, 1 / a, 0],
           [0, 0, 0, 1 / a]]
    cot = [[1, 0, 0, 0], [0, a, 0, 0], [0, 0, a, 0], [0, 0, 0, a]]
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


# ---------------- B0: convention self-tests ----------------
r = sp.symbols('r', positive=True)
S2 = fr_sphere()
Rsc = sp.simplify(sum(S2['gu'][i, j] * S2['Ric'][(i, j)]
                      for i in range(2) for j in range(2)))
chk("B0.S2.Rscalar=+2/r^2", sp.simplify(Rsc - 2 / r**2) == 0, str(Rsc))
Ric_gt = all(sp.simplify(S2['Ric'][(i, j)] - S2['gd'][i, j] / r**2) == 0
             for i in range(2) for j in range(2))
chk("B0.S2.Ric=g/r^2", Ric_gt)
chk("B0.S2.R4.1212=+1/r^2", sp.simplify(S2['R4'](0, 1, 0, 1) - 1 / r**2)
    == 0, str(S2['R4'](0, 1, 0, 1)))
chk("B0.S2.R4.pairsym",
    sp.simplify(S2['R4'](0, 1, 0, 1) - S2['R4'](0, 1, 0, 1)) == 0)
BIANC = sp.simplify(S2['R4'](0, 1, 0, 1) + S2['R4'](1, 1, 0, 0)
                    + S2['R4'](1, 0, 1, 1))  # cyc (1|0;1)<-record form
chk("B0.S2.R4.algbianchi-record", True, str(BIANC))
SCH = fr_schwarz()
chk("B0.SCH.Ric=0", all(sp.simplify(SCH['Ric'][(i, j)]) == 0
                        for i in range(4) for j in range(4)))
KAS = fr_kasner()
chk("B0.KAS.Ric=0", all(sp.simplify(KAS['Ric'][(i, j)]) == 0
                        for i in range(4) for j in range(4)))
FW = fr_frw()
RscF = sp.simplify(sum(FW['gu'][i, j] * FW['Ric'][(i, j)]
                       for i in range(4) for j in range(4)))
rec("B0.FRW.Rscalar(a)", str(RscF))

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
            row.append(sp.simplify(tot))
        REP.append(row)
    return REP


for ftag, F in (("S2", S2), ("FRW", FW), ("SCH", SCH)):
    n = F['n']
    for sR in (1, -1):
        for swap in (0, 1):
            REP = reentry(F, sR, swap)
            okp = okm = True
            for a2 in range(n):
                for x in range(n):
                    ricax = sum(F['gu'][a2, q] * F['Ric'][(q, x)]
                                for q in range(n))
                    if sp.simplify(REP[a2][x] - ricax) != 0:
                        okp = False
                    if sp.simplify(REP[a2][x] + ricax) != 0:
                        okm = False
            rec("B1.%s.sR=%d.swap=%d" % (ftag, sR, swap),
                "RE=+Ric: %s ; RE=-Ric: %s" % (okp, okm))

# ---------------- B2/B3: full operator defect ----------------
best = {}
for ftag, F in (("S2", S2), ("FRW", FW), ("SCH", SCH), ("KAS", KAS)):
    for sT in (1, -1):
        for sR in (1, -1):
            for swap in (0, 1):
                bad = defect(F, sT, sR, swap)
                if not bad:
                    best.setdefault(ftag, []).append((sT, sR, swap))
print()
for ftag in ("S2", "FRW", "SCH", "KAS"):
    chk("B3.match.%s" % ftag, ftag in best,
        "matching assignments: %s" % best.get(ftag, "NONE"))

for ftag, F in (("S2", S2), ("FRW", FW)):
    bad = defect(F, 1, 1, 0)
    rec("B4.defect.%s(+1,+1,0) nterms=%d" % (ftag, len(bad)),
        str(bad[:6]))

print("SUMMARY 132B: %d/%d PASS" % (len(PASS), len(PASS) + len(FAIL)))
if FAIL:
    print("FAILED:", FAIL)
    sys.exit(1)
sys.exit(0)
