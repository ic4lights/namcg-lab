# patch2_verify_r1.py -- second correction pass on verify_165_r1.py (audit trail).
# 1. Header invariant V7 -> V10.
# 2. V4 chk name: the check is the METRIC-class determinant identity, not Poisson;
#    rename to say so (path Poisson status is measured in V9: Poisson only at constant
#    Q; non-Poisson at t != 0 for Q' != 0).
# 3. V5 chk name "density is exactly t-invariant at Sigma" -> "first t-variation of
#    the density vanishes at Sigma" (exact invariance is FALSE beyond first order;
#    measured; recorded as a check in V10).
# 4. V3: the Presentation A connection-sector identity is NOT asserted zero on this
#    hypothesis class (with tr E_v = 4 E_s + tr B B and the scalar identity it reduces
#    to the fibre identity X = -tr B B, which V2 measures false on radial nonconstant
#    jets; probe_165_v3.py). Replace the false zero_id with a printed factored residual
#    plus an explicit nonzero chk (recorded observation, not a claimed theorem).
# 5. Append V8 (box-perp identity), V9 (path Poisson status), V10 (F-const: first-order
#    stationarity vs NOT exact t-invariance), each with teeth, before the CONTROLS line.
# Run: python -I proposals/165-b-nonblock-h2-nonconstant-bg/patch2_verify_r1.py
import io
import os
import py_compile

TAIL_NEW = '''# ------------------------------------------------------------------ V8 box-perp identity
def boxP(g, phi, sqG):  # (1,2)-block (perp) part of the G-d'Alembertian
    gi = g.inv()
    s = sp.Integer(0)
    for mu in (0, 1):
        for nu in (0, 1):
            s += sp.diff(sqG * gi[mu, nu] * sp.diff(phi, XS[nu]), XS[mu])
    return sp.simplify(s / sqG)


boxPs = sp.simplify(boxP(G, sp.log(F * B), (F * B) ** 2).subs({x1: 0, x2: 0}))
zero_id("V8 (box_G ln rho)_(1,2)|Sigma = 4 F'(0)/F(0)^3",
        boxPs - 4 * dFs.subs(u, 0) / Fs.subs(u, 0) ** 3, sp.Symbol("s8"))
Q0 = sp.simplify(Q.subs({x1: 0, x2: 0}))
zero_id("V8 headline J1s = 8 Q b^2 (box_G ln rho)_(1,2)|Sigma",
        J1s - 8 * Q0 * B ** 2 * boxPs, sp.Symbol("s8b"))
boxPp = sp.simplify(boxP(metric(Fp, Bp), sp.log(Fp * Bp), (Fp * Bp) ** 2).subs({x1: 0, x2: 0}))
zero_id("V8 profile (box_G ln rho)_(1,2)|Sigma = 1 = 4 Fp'(0)/Fp(0)^3", boxPp - 1, sp.Symbol("s8p"))
print("V8 done PASS=%d FAIL=%d" % (PASS, FAIL))

# ------------------------------------------------------------------ V9 path Poisson status
def nijc(th_, a, b_, c_):  # single Schouten component [Theta,Theta]_{abc}
    N = sp.Integer(0)
    for p_, q_, r_ in ((a, b_, c_), (b_, c_, a), (c_, a, b_)):
        for m in range(4):
            N += th_[p_, m] * sp.diff(th_[q_, r_], XS[m])
    return sp.simplify(N)


qq = sp.Symbol("q")
wqc, thqc = blocks(F * (1 + t * qq), B * (1 - t * qq))
chk("V9 constant-Q path is Poisson for all t (all SN triples zero, general F, B)",
    nij(thqc) == 0)
ctrl("V9 const-Q Poisson test bites (nonconstant Q breaks the same test at first order)",
     sp.simplify(sp.diff(nijc(blocks(F * (1 + t * Q), B * (1 - t * Q))[1], 0, 2, 3), t).subs(t, 0)) != 0)
wpp, thpp = blocks(Fp * (1 + t * Qp), Bp * (1 - t * Qp))
n9 = sp.simplify(sp.diff(nijc(thpp, 0, 2, 3), t).subs(t, 0))
zero_id("V9 profile first-order Schouten N_134 = 2 x2 Qp'(0)/(Bp Fp^2) (probe P1 form)",
        n9 - 2 * x2 * sp.Rational(1, 7) / (Bp * Fp ** 2), sp.Symbol("s9"))
chk("V9 profile N_134 nonzero for Qp' != 0 (path leaves the Poisson locus at t != 0)", n9 != 0)
wgt, thgt = blocks(F * (1 + t * Q), B * (1 - t * Q))
n9g = sp.simplify(sp.diff(nijc(thgt, 0, 2, 3), t).subs(t, 0))
chk("V9 general-symbolic first-order Schouten structurally nonzero (Q' general)",
    sp.simplify(n9g) != 0)
print("V9 done PASS=%d FAIL=%d" % (PASS, FAIL))

# ------------------------------------------------------------------ V10 F-const, not exact invariance
Fc2 = sp.Symbol("Fc2", positive=True)
btp = Bp * (1 - t * Qp)
EV10, _ = trEv(Fc2 * (1 + t * Qp), btp)
dJ10 = sp.simplify(sp.diff(sp.simplify(btp ** 2 * EV10).subs({x1: 0, x2: 0}), t))
zero_id("V10 F constant: d/dt of the Sigma density vanishes at t = 0 (first-order stationarity)",
        dJ10.subs(t, 0))
_v10 = [abs(complex(dJ10.subs({t: tt, x3: sp.Rational(4, 5), x4: sp.Rational(17, 10),
                               Fc2: 2}).evalf())) for tt in (sp.Rational(3, 10), sp.Rational(7, 10))]
chk("V10 F constant: d/dt NOT zero at t = 0.3, 0.7 (density NOT exactly t-invariant; P2)",
    min(_v10) > 1e-9)
EV10q, _ = trEv(Fc2 * (1 + t * qq), Bp * (1 - t * qq))
dJ10q = sp.simplify(sp.diff(sp.simplify((Bp * (1 - t * qq)) ** 2 * EV10q).subs({x1: 0, x2: 0}), t))
_v10q = [abs(complex(dJ10q.subs({t: tt, x3: sp.Rational(4, 5), x4: sp.Rational(17, 10),
                                 Fc2: 2, qq: sp.Rational(3, 10)}).evalf()))
         for tt in (sp.Rational(3, 10), sp.Rational(7, 10))]
ctrl("V10 tooth: constant-Q F-const path has zero d/dt samples (Q-prime load-bearing)",
     max(_v10q) < 1e-9)
print("V10 done PASS=%d FAIL=%d" % (PASS, FAIL))

print("CONTROLS fired=%d dead=%d" % (FIRED, DEAD))'''

p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "verify_165_r1.py")
s = io.open(p, encoding="utf-8", newline="\n").read()
assert "V10 done" not in s, "patch2 already applied"


def rep(a, b, n=1):
    global s
    assert s.count(a) == n, "anchor count %d for %r" % (s.count(a), a[:60])
    s = s.replace(a, b)


rep('# Invariants: lines "V1 done ... FAIL=0" .. "V7 done ... FAIL=0",',
    '# Invariants: lines "V1 done ... FAIL=0" .. "V10 done ... FAIL=0",')

rep('chk("V4 block class preserved (Poisson for all t)",',
    'chk("V4 block-diagonal metric class preserved for all t (det G(t) = rho(t)^4;'
    ' path Poisson status is measured in V9, NOT asserted here)",')

rep('zero_id("V5 F constant (b, Q general): density is exactly t-invariant at Sigma", Jfc)',
    'zero_id("V5 F constant (b, Q general): first t-variation of the density vanishes at Sigma'
    ' (NOT exact t-invariance; see V10)", Jfc)')

rep('''zero_id("V3 appH L3371 identity (tr I_4 = 4 divided out): rho^2(2/3 R_G - tr E_v) = (2/3) rho R[G/rho] + rho^2 X",
        sp.simplify(lhs - rhs))''',
    '''Dv3 = sp.simplify(lhs - rhs)
print("V3 Presentation A identity: recorded observation, NOT asserted zero on this class;")
print("V3 with tr E_v = 4 E_s + tr B B and the scalar identity reduces to the fibre")
print("V3 identity X = -tr B B, which V2 measures FALSE on radial nonconstant jets")
print("V3 (probe_165_v3.py). Factored residual lhs - rhs, general F, B:")
sp.pprint(sp.factor(Dv3))
chk("V3 identity residual nonzero on the general radial jet (recorded, not a claimed theorem)",
    Dv3 != 0)''')

rep('print("CONTROLS fired=%d dead=%d" % (FIRED, DEAD))', TAIL_NEW)

io.open(p, "w", encoding="utf-8", newline="\n").write(s)
py_compile.compile(p, doraise=True)
print("PATCH2 APPLIED, py_compile OK")
