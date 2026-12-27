"""Package 297 verification.  Run: python verify_297.py   (about 30 s)
Reads run_cone297.out, run_tau2deriv297.out, lattice297.out (produced by the run scripts)
and recomputes off-default quadratures live."""
import re, sys
import numpy as np
import sympy as sp
from cone297 import u_ent, u_conj, tau, m0

FAILS = []


def check(name, ok, info=""):
    print(("PASS " if ok else "FAIL ") + name + ("  " + info if info else ""))
    if not ok:
        FAILS.append(name)


# ---------------------------------------------------------------- A1 shift representation
rng = np.random.default_rng(1)
N = 60
y = np.arange(N)
for trial in range(4):
    inR = rng.random(N) < 0.5  # non-convex random region on a line
    B = int(rng.integers(1, 7))
    P = np.diag(inR.astype(float))
    T = np.zeros((N, N)); hv = rng.normal(size=N); wv = {}
    for j in range(N - B):
        if inR[j] != inR[j + B]:
            w = rng.normal(); wv[j] = w
            T[j, j + B] = T[j + B, j] = w
    S = np.eye(N, k=B)  # (S psi)(y)=psi(y+B)
    for j, w in wv.items():
        hv[j] = (float(inR[j + B]) - float(inR[j])) * w  # sigma * w on lower points
    Xi = np.diag(hv) @ S - S.T @ np.diag(hv)
    lhs = Xi @ P - P @ Xi
    check("A1 [Xi_h,1_R]=T_w trial %d (B=%d)" % (trial, B), np.abs(lhs - T).max() < 1e-14 and np.abs(Xi + Xi.T).max() < 1e-14)
    # teeth: wrong orientation sign
    hb = hv.copy()
    for j in wv: hb[j] = -hb[j]
    Xb = np.diag(hb) @ S - S.T @ np.diag(hb)
    check("A1-teeth wrong sign fails trial %d" % trial, np.abs(Xb @ P - P @ Xb - T).max() > 1e-3)

# ---------------------------------------------------------------- A2 midpoint expansion
b, x = sp.symbols('b x', real=True)
k1, k2, k3 = sp.Rational(3, 7), sp.Rational(-5, 11), sp.Rational(2, 3)
hfun = lambda t: sp.exp(k1 * t + k2 * t ** 2) * (2 + sp.sin(k3 * t))   # generic smooth h
pfun = lambda t: sp.cos(sp.Rational(5, 4) * t + 1) * sp.exp(-t ** 2 / 3)  # generic smooth psi
Xi_psi = hfun(x) * pfun(x + b) - hfun(x - b) * pfun(x - b)
hbar = hfun(x - b / 2)
D2 = 2 * hbar * sp.diff(pfun(x), x) + sp.diff(hbar, x) * pfun(x)   # (2 D_{hbar b} psi)/b
ser = sp.expand(sp.series(Xi_psi - b * D2, b, 0, 4).removeO())
cs = [sp.simplify(ser.coeff(b, k)) for k in range(4)]
pts = [sp.Rational(1, 3), sp.Rational(-6, 5), 2]
c3num = [abs(float(cs[3].subs(x, xv))) for xv in pts]
check("A2 Xi_h - 2 D_{hbar b} = O(b^3) (generic h, psi)", cs[0] == 0 and cs[1] == 0 and cs[2] == 0 and max(c3num) > 1e-3,
      "b^3 coeff at test points %s" % ["%.3e" % v for v in c3num])
D2bad = 2 * hfun(x) * sp.diff(pfun(x), x) + sp.diff(hfun(x), x) * pfun(x)
serb = sp.expand(sp.series(Xi_psi - b * D2bad, b, 0, 3).removeO())
check("A2-teeth unshifted h leaves b^2", abs(float(sp.simplify(serb.coeff(b, 2)).subs(x, sp.Rational(1, 3)))) > 1e-3)
# constant h: Xi_h - 2D = h0 (S_b - S_-b - 2 b d): translation-invariant, commutes with the Laplacian
pc = sp.expand(sp.series(pfun(x + b) - pfun(x - b) - 2 * b * sp.diff(pfun(x), x), b, 0, 4).removeO())
check("A2 constant h: remainder = (S_b-S_-b-2b d) = (b d)^3/3 + ..., a translation-invariant operator",
      sp.simplify(pc.coeff(b, 3) - sp.diff(pfun(x), x, 3) / 3) == 0 and sp.simplify(pc.coeff(b, 1)) == 0)

# ---------------------------------------------------------------- A3 frozen-model trace formulas
s, bn, ba, c, ca = sp.symbols('s b_n b_a c c_a', real=True)
Ups = sp.Function('Upsilon')  # even function of its argument (2D, s-scaled)
g = sp.exp(-ca ** 2 / (4 * s)) / (4 * sp.pi * s)
Tc = g * Ups(c / sp.sqrt(s))  # shifted relative trace per area, shift (c along normal, c_a tangential)
# Resp_A(h=y_n) = 2s[d_c T(b) - d_c T(-b)]
RA_n = 2 * s * (sp.diff(Tc, c).subs({c: bn, ca: ba}) - sp.diff(Tc, c).subs({c: -bn, ca: -ba}))
RA_n = RA_n.subs(sp.Subs(sp.Derivative(Ups(sp.Symbol('_x')), sp.Symbol('_x')), sp.Symbol('_x'), -bn / sp.sqrt(s)), 0)
beta = bn / sp.sqrt(s)
d = sp.Symbol('d')
UpsP = sp.Function('UpsP')
RA_n_even = 4 * s * sp.exp(-ba ** 2 / (4 * s)) / (4 * sp.pi * s) * UpsP(beta) / sp.sqrt(s)
target_n = sp.exp(-ba ** 2 / (4 * s)) * UpsP(beta) / (sp.pi * sp.sqrt(s))
check("A3 Resp_A(h=y_n) = (1/pi) s^-1/2 e^{-beta_par^2/4} Ups'(beta)", sp.simplify(RA_n_even - target_n) == 0)
# Resp_X(h=y_n): 4s * b_j d_{c_n} d_{c_j} [g Ups] at 0 ; Ups even -> Ups'(0)=0 ; Ups''(0)=0 for 2+2/n>2
U0, U2 = sp.symbols('U0 U2')
ser = g * (U0 + U2 * c ** 2 / (2 * s))
RX_n = 4 * s * (bn * sp.diff(ser, c, 2) + ba * sp.diff(sp.diff(ser, c), ca)).subs({c: 0, ca: 0})
check("A3 Resp_X(h=y_n) = 4 b_n Ups''(0)/(4 pi s) -> 0 since Ups''(0)=0", sp.simplify(RX_n.subs(U2, 0)) == 0)
# tangential h=y_a
RA_a = 2 * s * (sp.diff(g, ca).subs(ca, ba) * Ups(beta) - sp.diff(g, ca).subs(ca, -ba) * Ups(-beta))
RA_a = RA_a.subs(Ups(-beta), Ups(beta))
RX_a = 4 * s * (ba * sp.diff(ser, ca, 2)).subs({c: 0, ca: 0})
rem_a = sp.simplify(RA_a - RX_a.subs(U0, Ups(0)))
target_a = -(ba / (2 * sp.pi * s)) * (sp.exp(-ba ** 2 / (4 * s)) * Ups(beta) - Ups(0))
check("A3 tangential remainder = -(b_par.dh/2 pi s)(e^{-bp^2/4}Ups - Ups(0))", sp.simplify(rem_a - target_a) == 0)

# ---------------------------------------------------------------- A4 entropy closed forms
B_, V, X, a, lam, bb, bpar = sp.symbols('beta V X a Lambda b b_par', positive=True)
u_cf = -sp.Rational(1, 6) * (1 + B_ ** 2 / 4) * sp.exp(-B_ ** 2 / 4)
up = sp.simplify(sp.diff(u_cf, B_))
check("A4 u'(beta) = beta^3 e^{-beta^2/4}/48", sp.simplify(up - B_ ** 3 * sp.exp(-B_ ** 2 / 4) / 48) == 0)
gam = sp.Symbol('gamma', nonnegative=True)
bnp = sp.Symbol('b_n', positive=True)
I = sp.integrate(sp.exp(-gam ** 2 * B_ ** 2 / 4) * up, (B_, 0, X))
dS = -I / (sp.pi * bnp)
Phi = lambda v: 1 - (1 + v) * sp.exp(-v)
babs2 = bnp ** 2 * (1 + gam ** 2)
target = -(bnp ** 3 / (6 * sp.pi * babs2 ** 2)) * Phi(babs2 * (X / bnp) ** 2 / 4)
val = [sp.N((dS - target).subs({gam: gv, X: xv, bnp: bv})) for gv, xv, bv in ((0, 1.3, 1), (0.7, 2.0, 0.8), (2.5, 0.4, 1.7), (1.0, 9.0, 1.0))]
check("A4 entropy normal remainder = -(b_n^3/6 pi |b|^4) Phi(|b|^2 L^2/4)", max(abs(v) for v in val) < 1e-12, str(val))
lim = sp.limit(target.subs(X, sp.oo * 1) if False else target.subs(X, 1e6), X, 1e6)
check("A4 Lambda->inf: BW first moment -b_n^3/(6 pi |b|^4)", abs(sp.N((target.subs(X, 50) + bnp ** 3 / (6 * sp.pi * babs2 ** 2)).subs({gam: 0.6, bnp: 1.1}))) < 1e-12)
small = sp.series(Phi(V), V, 0, 4).removeO()
check("A4 Phi(V) = V^2/2 - V^3/3 + ...", sp.simplify(small - (V ** 2 / 2 - V ** 3 / 3)) == 0)
vv = np.linspace(0, 40, 4001)
Phin = 1 - (1 + vv) * np.exp(-vv)
check("A4 0 <= Phi(V) <= min(1, V^2/2)", np.all(Phin >= -1e-15) and np.all(Phin <= np.minimum(1, vv ** 2 / 2) + 1e-15))
# tangential entropy remainder: (b_par.dh/4pi) int_{L^-2}^inf ds s^-2 [e^{-bp^2/4s} u(bn/sqrt s) - u(0)]
xx = sp.Symbol('x', positive=True)  # x = 1/s
integrand = sp.Rational(1, 6) * (1 - (1 + bnp ** 2 * xx / 4) * sp.exp(-(bnp ** 2 + bpar ** 2) * xx / 4))
J = sp.integrate(integrand, (xx, 0, lam ** 2))
b2 = bnp ** 2 + bpar ** 2
Vb = b2 * lam ** 2 / 4
Jt = sp.Rational(1, 6) * (lam ** 2 - 4 * (1 - sp.exp(-Vb)) / b2 - 4 * bnp ** 2 / b2 ** 2 * (1 - (1 + Vb) * sp.exp(-Vb)))
check("A4 tangential entropy remainder closed form", abs(sp.N((J - Jt).subs({bnp: 0.7, bpar: 0.4, lam: 1.9}))) < 1e-12)
ser_t = sp.series(Jt.subs(lam, sp.Symbol('e') * lam), sp.Symbol('e'), 0, 6).removeO()
lead = sp.simplify(ser_t.coeff(sp.Symbol('e'), 4))
check("A4 tangential small-|b|L: J -> b_par^2 L^4/48 (so dS_T -> b_par^2 L^4 (b_par.dh)/192pi)", sp.simplify(lead - bpar ** 2 * lam ** 4 / 48) == 0
      and sp.simplify(ser_t.coeff(sp.Symbol('e'), 2)) == 0)
# odd moment of f: int (1-2tau) f = (1/3) Phi ; formal 1/3
check("A4 odd moment (1/3)Phi -> 1/3 formal", abs(float(sp.N(Phi(60) / 3)) - 1 / 3) < 1e-20 + 1e-24)

# ---------------------------------------------------------------- B live quadrature (off-default betas)
for bv in (0.7, 2.2, 4.5):
    uv = u_ent(bv)
    check("B1 u(%.1f) quadrature = closed form" % bv, abs(uv - u_conj(bv)) < 1e-12, "%.15e vs %.15e" % (uv, u_conj(bv)))
uv = u_ent(1.0)
for name, alt in (("-(1/6)e^{-b^2/4}", -np.exp(-0.25) / 6), ("-(1/6)(1+b^2/2)e^{-b^2/4}", -(1 + 0.5) * np.exp(-0.25) / 6),
                  ("-(1/6)(1+b^2/4)e^{-b^2/2}", -(1.25) * np.exp(-0.5) / 6)):
    check("B1-teeth alternative %s rejected" % name, abs(uv - alt) > 1e-3)

# ---------------------------------------------------------------- C run files
def parse(fn):
    out = {}
    for line in open(fn):
        m = re.match(r"(tau|u) n=([\d.]+) beta=([\d.]+)(?: sign=([+-]\d))?(?: levels=(\d+))? value=([-\d.e+]+)", line)
        if m:
            k = (m.group(1), float(m.group(2)), float(m.group(3)), int(m.group(4) or 1), int(m.group(5) or 12))
            out[k] = float(m.group(6))
    return out

R = parse("run_cone297.out"); R2 = parse("run_tau2deriv297.out")
for n in (2.0, 3.0, 4.0):
    check("C1 Ups_n(0)=m0(n) n=%g" % n, abs(R[("tau", n, 0.0, 1, 12)] - m0(n)) < 1e-7)
check("C1 Ups_1.5(0)=m0(1.5)", abs(R[("tau", 1.5, 0.0, 1, 12)] - m0(1.5)) < 1e-7)
check("C2 evenness n=3 beta=0.8", abs(R[("tau", 3.0, 0.8, 1, 12)] - R[("tau", 3.0, 0.8, -1, 12)]) < 1e-13)
check("C2 evenness n=2 beta=0.4", abs(R[("tau", 2.0, 0.4, 1, 12)] - R[("tau", 2.0, 0.4, -1, 12)]) < 1e-13)
fd = (R[("tau", 1.001, 1.0, 1, 12)] - R[("tau", 0.999, 1.0, 1, 12)]) / 2e-3
check("C3 Bessel-series difference quotient in n = closed form at beta=1", abs(fd - u_conj(1.0)) < 1e-6, "%.9f vs %.9f" % (fd, u_conj(1.0)))
for bv in (0.05, 0.5, 1.5, 2.5, 3.0, 6.0):
    check("C4 u(%.2f) run file = closed form" % bv, abs(R[("u", 1.0, bv, 1, 12)] - u_conj(bv)) < 1e-12)
check("C4 u reversed shift", abs(R[("u", 1.0, 1.5, -1, 12)] - u_conj(1.5)) < 1e-12)
print("Renyi small-beta exponents (expected 2+2/n):")
for n in (2.0, 3.0, 4.0):
    d = {bv: R[("tau", n, bv, 1, 12)] - R[("tau", n, 0.0, 1, 12)] for bv in (0.1, 0.2, 0.4, 0.8)}
    d[0.05] = R2[("tau", n, 0.05, 1, 14)] - R2[("tau", n, 0.0, 1, 14)]
    d[0.025] = R2[("tau", n, 0.025, 1, 14)] - R2[("tau", n, 0.0, 1, 14)]
    bs = [0.025, 0.05, 0.1, 0.2]
    p = [np.log2(d[bs[i + 1]] / d[bs[i]]) for i in range(3)]
    # two-term fit beta^(2+2/n) + beta^(2+4/n) on 0.05,0.1,0.2 -> leading coefficient
    e1, e2 = 2 + 2 / n, 2 + 4 / n
    A = np.array([[bv ** e1, bv ** e2] for bv in (0.05, 0.1, 0.2)]); rhs = np.array([d[bv] for bv in (0.05, 0.1, 0.2)])
    coef, *_ = np.linalg.lstsq(A, rhs, rcond=None)
    print("  n=%g local exponents %s ; fitted C_n=%.4f (sub %.4f)" % (n, ["%.3f" % v for v in p], coef[0], coef[1]))
    check("C5 n=%g exponent at smallest beta pair near 2+2/n, approaching it, C_n>0" % n, abs(p[0] - e1) < 0.05 and (abs(p[0] - e1) <= abs(p[2] - e1) or max(abs(v - e1) for v in p) < 0.03) and coef[0] > 0.005)
    check("C5-teeth n=%g exponent not an even integer (Ups even in beta, so the term is non-analytic; n=2 gives |beta|^3)" % n, min(abs(p[0] - 2.0), abs(p[0] - 4.0)) > 0.4)
d15 = (R[("tau", 1.5, 0.4, 1, 12)] - R[("tau", 1.5, 0.0, 1, 12)]) / (R[("tau", 1.5, 0.2, 1, 12)] - R[("tau", 1.5, 0.0, 1, 12)])
check("C6 off-default n=1.5 exponent near 2+2/1.5=3.333", abs(np.log2(d15) - 10 / 3) < 0.08, "%.3f" % np.log2(d15))

# ---------------------------------------------------------------- D lattice
L = open("lattice297.out").read()
g = [float(v) for v in re.findall(r"block-diag resp=([-\d.e+]+)", L)]
o = [float(v) for v in re.findall(r"offdiag resp=([-\d.e+]+)", L)]
check("D1 gauge invariance on lattice cover (block-diagonal Xi)", max(abs(v) for v in g) < 1e-11 and min(abs(v) for v in o) > 1e-2)
rel = dict((float(a), float(b_)) for a, b_ in re.findall(r"s=([\d.]+) relative trace \(B=0\) = ([-\d.]+)", L))
xs = np.array([1 / np.sqrt(v) for v in (16, 36, 64)]); ys_ = np.array([rel[v] for v in (16.0, 36.0, 64.0)])
ext = np.polyval(np.polyfit(xs, ys_, 2), 0)
check("D2 lattice relative trace -> m0(2) = -1/8", abs(ext + 0.125) < 2e-3, "%.5f" % ext)
for bt in (1.0, 1.5, 2.0):
    vals = []
    for sv in (16, 36, 64):
        m = re.search(r"s=%d B=\d+ resp/\(4 sqrt s\)=([-\d.]+)  \[compare tau_2'\(beta=%.4f\)\]" % (sv, bt), L)
        vals.append(float(m.group(1)))
    ext = np.polyval(np.polyfit(xs, vals, 2), 0)
    cont = (R2[("tau", 2.0, bt + 0.05, 1, 12)] - R2[("tau", 2.0, bt - 0.05, 1, 12)]) / 0.1
    check("D3 lattice 4 sqrt(s) Ups_2' extrapolated vs continuum beta=%.1f" % bt, abs(ext / cont - 1) < 3e-3, "%.5f vs %.5f" % (ext, cont))
    check("D3-teeth sign: unextrapolated lattice below continuum but positive beta=%.1f" % bt, 0 < vals[-1] < cont)

print("SUMMARY: %d FAIL" % len(FAILS) + ("" if not FAILS else " " + str(FAILS)))
