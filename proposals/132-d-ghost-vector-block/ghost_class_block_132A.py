# -*- coding: utf-8 -*-
# Script 132A v3: exact algebraic identity for the background-gauge ghost
# operator [X^a,[X_a,.]] = -[D^a,[D_a,.]] on the first-order equivariant
# class of appH L1616-1636. Class relations AS PRINTED (L1619-1620):
#   [S_cd, D_a] = eta_ad D_c - eta_ac D_d
#   [D_a, D_b]  = -T_ab^c D_c + 1/2 R_ab^{cd} S_cd + F_ab
# Convention: the printed 1/2 R^{cd}S_cd is the FULL antisymmetric double
# sum, so in canonical pair storage (c<d) the S_cd coefficient is R_ab^{cd}
# with no 1/2. RconCompE(e) is the S re-entry D_e contraction the text
# prints as R_ab{}^{ae} f^b; Script B checks it against -Ric_b{}^e f^b on
# explicit frames.
# Expected D-block (hand-derived independently of ad() bookkeeping):
#   Q_e = eta^{ab}D_aD_bf^e - 2eta^{ab}T_ac^e D_bf^c + Rcon_e(f)
#       + eta^{ab}f^c T(b,c,x)T(a,x,e) - eta^{ab}f^x D_aT_ab^x.
# Checks:
#  A1  D-block of ad^2(fD) == Q_e.
#  A1s block-triangularity: no ddf in S/I blocks; S df coef = R.
#  A1c free-label [D^a,[D_a,D_b]] equals printed L1628 coeffs (all labels
#      lowered by eta; 1/2 R^{cd}S_cd read as the c<d pair sum).
#  A2  ad^2(q) = (eta^{ab}D_aD_bq) identity (scalar block, E=0).
#  A3  pS input: S-block ddp part diagonal eta^{ab}; D-block has no ddp.
#  A4  closure: only D, S, I components (module preservation).
#  A5  torsion-free reduction: Q_e(T=0) = eta DD f + Rcon f.
#  A6  D-block free of F,dF,dR,ddR; contains df and R.
#  C1  positive control: flipped sign of the Tdf term must fail.
#  C2  positive control: dropping the TT term must fail (generic T).
# Exit 0 + "SUMMARY 132A: n/n PASS".
import sys
import sympy as sp

ETA = (-1, 1, 1, 1)
PAIRS = [(i, j) for i in range(4) for j in range(4) if i < j]
S_ = sp.Symbol
ZI = sp.Integer(0)


def ed(i, j):
    return ZI if i != j else sp.Integer(ETA[i])


def eu(i, j):
    return sp.Integer(ETA[i]) if i == j else ZI


def antisym2(get):
    def g(a, b, *r):
        if a == b:
            return ZI
        if a > b:
            return -get(b, a, *r)
        return get(a, b, *r)
    return g


f = [S_("f%d" % c) for c in range(4)]
df = [[S_("df%d%d" % (a, c)) for c in range(4)] for a in range(4)]
ddf = [[[S_("ddf%d%d%d" % (b, a, c)) for c in range(4)]
        for a in range(4)] for b in range(4)]
q = S_("q")
dq = [S_("dq%d" % a) for a in range(4)]
ddq = [[S_("ddq%d%d" % (b, a)) for a in range(4)] for b in range(4)]
T0 = {(a, b, c): S_("T%d%d%d" % (a, b, c)) for (a, b) in PAIRS
      for c in range(4)}
Tv = antisym2(lambda a, b, c: T0[(a, b, c)])
dT0 = {(e, a, b, c): S_("dT%d%d%d%d" % (e, a, b, c)) for e in range(4)
       for (a, b) in PAIRS for c in range(4)}


def dTv(e, a, b, c):  # antisymmetric in (a,b)
    if a == b:
        return ZI
    if a > b:
        return -dT0[(e, b, a, c)]
    return dT0[(e, a, b, c)]

R0 = {(a, b, c, d): S_("R%d%d%d%d" % (a, b, c, d)) for (a, b) in PAIRS
      for (c, d) in PAIRS}


def Rv(a, b, c, d):
    if a == b or c == d:
        return ZI
    s = 1
    if a > b:
        a, b = b, a
        s = -s
    if c > d:
        c, d = d, c
        s = -s
    return s * R0[(a, b, c, d)]


dR0 = {(e, a, b, c, d): S_("dR%d%d%d%d%d" % (e, a, b, c, d))
       for e in range(4) for (a, b) in PAIRS for (c, d) in PAIRS}


def dRv(e, a, b, c, d):
    if a == b or c == d:
        return ZI
    s = 1
    if a > b:
        a, b = b, a
        s = -s
    if c > d:
        c, d = d, c
        s = -s
    return s * dR0[(e, a, b, c, d)]


ddR0 = {(e1, e2, a, b, c, d): S_("ddR%d%d%d%d%d%d" % (e1, e2, a, b, c, d))
        for e1 in range(4) for e2 in range(4) for (a, b) in PAIRS
        for (c, d) in PAIRS}


def ddRv(e1, e2, a, b, c, d):
    if a == b or c == d:
        return ZI
    s = 1
    if a > b:
        a, b = b, a
        s = -s
    if c > d:
        c, d = d, c
        s = -s
    return s * ddR0[(e1, e2, a, b, c, d)]


F0 = {(a, b): S_("F%d%d" % (a, b)) for (a, b) in PAIRS}
Fv = antisym2(lambda a, b: F0[(a, b)])
dF0 = {(e, a, b): S_("dF%d%d%d" % (e, a, b)) for e in range(4)
       for (a, b) in PAIRS}


def dFv(e, a, b):  # antisymmetric in (a,b)
    if a == b:
        return ZI
    if a > b:
        return -dF0[(e, b, a)]
    return dF0[(e, a, b)]

p0 = {pp: S_("p%d%d" % pp) for pp in PAIRS}


def pv(c, d):
    if c == d:
        return ZI
    if c > d:
        return -p0[(d, c)]
    return p0[(c, d)]


dp0 = {(e, pp): S_("dp%d%d%d" % ((e,) + pp)) for e in range(4)
       for pp in PAIRS}


def dpv(e, c, d):
    if c == d:
        return ZI
    if c > d:
        return -dp0[(e, (d, c))]
    return dp0[(e, (c, d))]


ddp0 = {(e1, e2, pp): S_("ddp%d%d%d%d" % ((e1, e2) + pp))
        for e1 in range(4) for e2 in range(4) for pp in PAIRS}


def ddpv(e1, e2, c, d):
    if c == d:
        return ZI
    if c > d:
        return -ddp0[(e1, e2, (d, c))]
    return ddp0[(e1, e2, (c, d))]

RULES = {}


def rule(e, s, v):
    RULES[(e, s)] = sp.sympify(v)


for e in range(4):
    for c in range(4):
        rule(e, f[c], df[e][c])
        for a in range(4):
            rule(e, df[a][c], ddf[e][a][c])
    rule(e, q, dq[e])
    for a in range(4):
        rule(e, dq[a], ddq[e][a])
    for k, v in T0.items():
        rule(e, v, dTv(e, *k))
    for k, v in R0.items():
        rule(e, v, dRv(e, *k))
    for k, v in dR0.items():
        rule(e, v, ddRv(e, k[0], *k[1:]))
    for k, v in F0.items():
        rule(e, v, dFv(e, *k))
    for pp in PAIRS:
        rule(e, p0[pp], dpv(e, *pp))
        for e2 in range(4):
            rule(e, dp0[(e2, pp)], ddpv(e, e2, *pp))


def DD(e, expr):
    out = ZI
    for (ee, s), rr in RULES.items():
        if ee == e:
            d = sp.diff(expr, s)
            if not d.is_zero:
                out = out + d * rr
    return sp.expand(out)


def addterms(out, d):
    for k, v in d.items():
        vv = sp.expand(v)
        if not vv.is_zero:
            out[k] = sp.expand(out.get(k, ZI) + vv)


def ad(e, el):
    out = {}
    for k, v in el.items():
        if k[0] == 'D':
            c = k[1]
            addterms(out, {k: DD(e, v)})
            for g in range(4):
                if Tv(e, c, g) != 0:
                    addterms(out, {('D', g): -Tv(e, c, g) * v})
            for gh in PAIRS:
                rv = Rv(e, c, gh[0], gh[1])
                if rv != 0:
                    addterms(out, {('S', gh[0], gh[1]): rv * v})
            if Fv(e, c) != 0:
                addterms(out, {('I',): Fv(e, c) * v})
        elif k[0] == 'S':
            c, d = k[1], k[2]
            addterms(out, {k: DD(e, v)})
            if ed(e, c) != 0:
                addterms(out, {('D', d): ed(e, c) * v})
            if ed(e, d) != 0:
                addterms(out, {('D', c): -ed(e, d) * v})
        else:
            addterms(out, {('I',): DD(e, v)})
    return out


def ad2(el):
    out = {}
    for a in range(4):
        for b in range(4):
            if eu(a, b) == 0:
                continue
            addterms(out, {k: eu(a, b) * v
                           for k, v in ad(a, ad(b, el)).items()})
    return out


PASS, FAIL = [], []


def chk(name, ok, extra=""):
    (PASS if ok else FAIL).append(name)
    print(("PASS " if ok else "FAIL ") + name
          + (("  " + extra) if extra else ""))


# ---- expected D-block, hand-derived --------------------------------
# S re-entry: inner ad(b,fD) S amp q^{cd} = f^x R(b,x,c,d); outer
# sum eta^{ab}[D_a, qS] D-part q(eta_ac D_d - eta_ad D_c):
def RconCompE(e, famp):
    out = ZI
    for a in range(4):
        for b in range(4):
            if eu(a, b) == 0:
                continue
            for (c, d) in PAIRS:
                qc = sum(famp[x] * Rv(b, x, c, d) for x in range(4))
                if qc == 0:
                    continue
                if d == e and ed(a, c) != 0:
                    out += eu(a, b) * ed(a, c) * qc
                if c == e and ed(a, d) != 0:
                    out += -eu(a, b) * ed(a, d) * qc
    return sp.expand(out)


def Qexp(e):
    out = ZI
    for a in range(4):  # 1. eta^{ab} D_aD_b f^e
        for b in range(4):
            if eu(a, b) != 0:
                out += eu(a, b) * ddf[a][b][e]
    for a in range(4):  # 2. -eta^{ab} T_ac^e D_b f^c
        for b in range(4):
            for c in range(4):
                if eu(a, b) != 0 and Tv(a, c, e) != 0:
                    out += -2 * eu(a, b) * Tv(a, c, e) * df[b][c]
    out += RconCompE(e, f)  # 3. S re-entry
    for a in range(4):  # 4. TT: eta^{ab} f^c T(b,c,x) T(a,x,e)
        for b in range(4):
            if eu(a, b) == 0:
                continue
            for c in range(4):
                for x in range(4):
                    if Tv(b, c, x) != 0 and Tv(a, x, e) != 0:
                        out += eu(a, b) * f[c] * Tv(b, c, x) * Tv(a, x, e)
    for a in range(4):  # 5. -eta^{ab} f^x D_a T_ab^x
        for b in range(4):
            for x in range(4):
                if eu(a, b) != 0 and dTv(a, b, x, e) != 0:
                    out += -eu(a, b) * f[x] * dTv(a, b, x, e)
    return sp.expand(out)


el_fD = {('D', c): f[c] for c in range(4)}
res = ad2(el_fD)

for e in range(4):
    r = sp.expand(res.get(('D', e), ZI) - Qexp(e))
    chk("A1.D%d" % e, r.is_zero, "" if r.is_zero else str(r))

# A1s: block-triangularity: no ddf atoms in S or I blocks of ad^2(fD);
# df[y][c] coefficient of S_gh = 2 sum_a eta^{ay} R(a,c,g,h) (S re-entry +
# outer derivative of the inner S amplitude)
for (eg, gg) in PAIRS:
    gotS = res.get(('S', eg, gg), ZI)
    nodd = not any(str(s).startswith('ddf') for s in gotS.atoms())
    okdf = True
    for y in range(4):
        for c in range(4):
            co = gotS.coeff(df[y][c])
            expc = ZI
            for a in range(4):
                if eu(a, y) != 0:
                    expc += 2 * eu(a, y) * Rv(a, c, eg, gg)
            if sp.expand(co - expc) != 0:
                okdf = False
    chk("A1s.triangular.dfcoef.%d%d" % (eg, gg), nodd and okdf)
gotI = res.get(('I',), ZI)
chk("A1s.I.nodd", not any(str(s).startswith('ddf')
                          for s in gotI.atoms()))

# A1c: free-label double commutator C_b = [D^a,[D_a,D_b]] (no amplitude,
# no b-contraction) equals the printed L1628 coefficients under the pinned
# reading: all labels lowered by eta; 1/2 R^{cd}S_cd = c<d pair sum;
# R_ab{}^{ae} f^b := pair re-entry sum_a eta^{aa} sum_{c<d} Rv(a,b,c,d) x
# (eta_ac delta_de - eta_ad delta_ce); D^a = eta^{aa} D_a (no sum).
def Db2(b):
    out = {}
    for a in range(4):
        A = eu(a, a)
        if A == 0:
            continue
        inner = ad(a, {('D', b): sp.Integer(1)})
        addterms(out, {k: A * v for k, v in ad(a, inner).items()})
    return out


def handD(e, b):
    out = ZI
    for a in range(4):
        A = eu(a, a)
        if A == 0:
            continue
        out += A * (-dTv(a, a, b, e))
        for g in range(4):
            if Tv(a, b, g) != 0 and Tv(a, g, e) != 0:
                out += A * Tv(a, b, g) * Tv(a, g, e)
        for (c, d) in PAIRS:
            rv = Rv(a, b, c, d)
            if rv == 0:
                continue
            if d == e and ed(a, c) != 0:
                out += A * ed(a, c) * rv
            if c == e and ed(a, d) != 0:
                out += -A * ed(a, d) * rv
    return sp.expand(out)


def handS(e, g, b):
    out = ZI
    for a in range(4):
        A = eu(a, a)
        if A == 0:
            continue
        out += A * dRv(a, a, b, e, g)
        for c in range(4):
            if Tv(a, b, c) != 0 and Rv(a, c, e, g) != 0:
                out += -A * Tv(a, b, c) * Rv(a, c, e, g)
    return sp.expand(out)


def handI(b):
    out = ZI
    for a in range(4):
        A = eu(a, a)
        if A == 0:
            continue
        out += A * dFv(a, a, b)
        for c in range(4):
            if Tv(a, b, c) != 0 and Fv(a, c) != 0:
                out += -A * Tv(a, b, c) * Fv(a, c)
    return sp.expand(out)


for b in range(4):
    cb = Db2(b)
    badD = [e for e in range(4)
            if not sp.expand(cb.get(('D', e), ZI) - handD(e, b)).is_zero]
    badS = [p for p in PAIRS
            if not sp.expand(cb.get(('S', p[0], p[1]), ZI)
                              - handS(p[0], p[1], b)).is_zero]
    okI = sp.expand(cb.get(('I',), ZI) - handI(b)).is_zero
    chk("A1c.freeb.%d" % b, not badD and not badS and okI,
        "" if (not badD and not badS and okI)
        else "D%s S%s I%d" % (badD, badS, okI))

# A2
resq = ad2({('I',): q})
sq = ZI
for a in range(4):
    for b in range(4):
        if eu(a, b) != 0:
            sq += eu(a, b) * ddq[a][b]
chk("A2.scalar", sp.expand(resq.get(('I',), ZI) - sq).is_zero)
chk("A2.noDS", all(sp.expand(v).is_zero for k, v in resq.items()
                   if k[0] in ('D', 'S')))

# A3
elp = {('S', c, d): pv(c, d) for (c, d) in PAIRS}
resp = ad2(elp)
for (e, g) in PAIRS:
    got = sp.expand(resp.get(('S', e, g), ZI))
    expdiag = ZI
    for a in range(4):
        for b in range(4):
            if eu(a, b) != 0:
                expdiag += eu(a, b) * ddpv(a, b, e, g)
    rest = sp.expand(got - expdiag)
    hasddp = any(str(s).startswith('ddp') for s in rest.atoms())
    chk("A3.Sdiag.%d%d" % (e, g), not hasddp)
    print("A3.record S-loop %d%d: %s" % (e, g, rest))
for e in range(4):
    got = sp.expand(resp.get(('D', e), ZI))
    hasddp = any(str(s).startswith('ddp') for s in got.atoms())
    chk("A3.D.first-order.%d" % e, not hasddp)
    print("A3.record S->D D%d = %s" % (e, got))

# A4
for nm, r_ in (("fD", res), ("q", resq), ("pS", resp)):
    chk("A4.closure.%s" % nm, all(k[0] in ('D', 'S', 'I') for k in r_))

# A5 torsion-free
tsub = {**{v: 0 for v in T0.values()}, **{v: 0 for v in dT0.values()}}
for e in range(4):
    got = sp.expand(res.get(('D', e), ZI).subs(tsub))
    expc = ZI
    for a in range(4):
        for b in range(4):
            if eu(a, b) != 0:
                expc += eu(a, b) * ddf[a][b][e]
    expc += RconCompE(e, f).subs(tsub)
    r = sp.expand(got - expc)
    chk("A5.TF%d" % e, r.is_zero, "" if r.is_zero else str(r))

# A6
badF = []
for e in range(4):
    for s_ in res.get(('D', e), ZI).atoms():
        t = str(s_)
        if t.startswith('F') or t.startswith('dF') \
           or t.startswith('dR') or t.startswith('ddR'):
            badF.append((e, t))
chk("A6.noF-dR-in-Dblock", not badF, str(badF[:4]))
hasdf = any(str(s).startswith('df')
            for s in res.get(('D', 0), ZI).atoms())
hasR = any(str(s).startswith('R')
           for s in res.get(('D', 0), ZI).atoms())
chk("A6.df-and-R-present-in-Dblock", hasdf and hasR)

# C1: flipped sign of the Tdf term must fail
t1 = ZI
for a in range(4):
    for b in range(4):
        for c in range(4):
            if eu(a, b) != 0 and Tv(a, c, 0) != 0:
                t1 += -2 * eu(a, b) * Tv(a, c, 0) * df[b][c]
wrong = sp.expand(Qexp(0) - 2 * t1)
chk("C1.poscontrol.wrong-sign-fires",
    not sp.expand(res.get(('D', 0), ZI) - wrong).is_zero)

# C2: dropping the TT term must fail with generic T symbols
tt0 = ZI
for a in range(4):
    for b in range(4):
        if eu(a, b) == 0:
            continue
        for c in range(4):
            for x in range(4):
                if Tv(b, c, x) != 0 and Tv(a, x, 0) != 0:
                    tt0 += eu(a, b) * f[c] * Tv(b, c, x) * Tv(a, x, 0)
expC2 = sp.expand(Qexp(0) - tt0)
diffC2 = sp.expand(res.get(('D', 0), ZI) - expC2)
chk("C2.poscontrol.drop-TT-fires", not diffC2.is_zero)

print("SUMMARY 132A: %d/%d PASS" % (len(PASS), len(PASS) + len(FAIL)))
if FAIL:
    print("FAILED:", FAIL)
    sys.exit(1)
sys.exit(0)
