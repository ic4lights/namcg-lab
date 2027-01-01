# proto_349.py -- scratch prototype for proposal 349 r1.
# Checks, before committing to the full pack:
#   (1) the Moyal commutator truncation for quadratic a  (n>=2 cancels)
#   (2) P_1 as a differential operator: coefficient degrees q,r,s
#   (3) the standard symbol sigma_{P_1} and its y-gradient
#   (4) Lemma A: P phi_t = t D_v phi + (P phi)_t   (exact, symbolic)
#   (5) P_2 coefficient degrees
#   (6) affine control: q constant, sigma y-independent
# Run: python -I proto_349.py
import sys, time
from itertools import product as iproduct
import sympy as sp

T0 = time.time()
I = sp.I
Y = [sp.Symbol("y%d" % i) for i in range(4)]
K = [sp.Symbol("k%d" % i) for i in range(4)]


def std_th0():
    th = sp.zeros(4, 4)
    th[0, 1] = 1
    th[1, 0] = -1
    th[2, 3] = 1
    th[3, 2] = -1
    return th


def moyal(f, g, th, nmax):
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


thr = std_th0()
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
yv = sp.Matrix(Y)
aq = sp.Matrix([sp.Rational(1, 2) * (yv.T * Cls[i] * yv)[0] for i in range(4)])
th_inv = -thr
Aq = th_inv * aq
Fq = sp.Matrix(4, 4, lambda m, n: sp.diff(Aq[n], Y[m]) - sp.diff(Aq[m], Y[n]))
sandq = sp.expand(thr.T * Fq * thr)
Wq = [sp.Rational(1, 2), 1, sp.Rational(3, 2), 2]
print("built witness  [%.1fs]" % (time.time() - T0))

# ---- (1) commutator truncation -------------------------------------------
phi = sp.exp(-sp.Rational(1, 2) * sum(t * t for t in Y))  # not polynomial; use monomial
phi = Y[0] ** 2 * Y[1] + Y[2] * Y[3] + Y[0]
res_quad = []
for l in range(4):
    g = moyal(aq[l], phi, thr, 3) - moyal(phi, aq[l], thr, 3)
    closed = sp.I * sum(thr[m, n] * sp.diff(aq[l], Y[m]) * sp.diff(phi, Y[n])
                        for m in range(4) for n in range(4))
    res_quad.append(sp.simplify(g - closed))
print("(1) [a^l,phi]_star = i th da dphi  residuals (nmax=3, quadratic a):",
      [r == 0 for r in res_quad])
# cubic control: n=3 survives
phi_c = Y[0] ** 3
res_cub = []
for l in range(4):
    g = moyal(aq[l], phi_c, thr, 3) - moyal(phi_c, aq[l], thr, 3)
    closed = sp.I * sum(thr[m, n] * sp.diff(aq[l], Y[m]) * sp.diff(phi_c, Y[n])
                        for m in range(4) for n in range(4))
    res_cub.append(sp.simplify(g - closed))
print("(1c) cubic-a control (a quadratic, phi cubic): nonzero residuals?",
      [r != 0 for r in res_cub], " (expect the n=3 term: check)")
# proper cubic control: a itself cubic
acub = [Y[0] ** 3, Y[1] ** 3, Y[2] ** 3, Y[3] ** 3]
res_c3 = []
for l in range(4):
    g = moyal(acub[l], phi_c, thr, 3) - moyal(phi_c, acub[l], thr, 3)
    closed = sp.I * sum(thr[m, n] * sp.diff(acub[l], Y[m]) * sp.diff(phi_c, Y[n])
                        for m in range(4) for n in range(4))
    res_c3.append(sp.simplify(g - closed))
print("(1d) cubic-a control: commutator closed form FAILS (n=3 survives)?",
      [r != 0 for r in res_c3])
# [y^l,phi]_star exact
res_y = []
for l in range(4):
    g = moyal(Y[l], phi, thr, 3) - moyal(phi, Y[l], thr, 3)
    closed = sp.I * sum(thr[l, n] * sp.diff(phi, Y[n]) for n in range(4))
    res_y.append(sp.simplify(g - closed))
print("(1e) [y^l,phi]_star = i th^{ln} d_n phi exact:", [r == 0 for r in res_y])

# ---- (2)(3) P_1 coefficients ---------------------------------------------
def p1_action(aS, sandM, f, nmax):
    parts = []
    for l in range(4):
        inner_a = moyal(aS[l], f, thr, nmax) - moyal(f, aS[l], thr, nmax)
        t1 = moyal(Y[l], inner_a, thr, 1) - moyal(inner_a, Y[l], thr, 1)
        inner_y = moyal(Y[l], f, thr, 1) - moyal(f, Y[l], thr, 1)
        t2 = moyal(aS[l], inner_y, thr, nmax) - moyal(inner_y, aS[l], thr, nmax)
        t3 = -2 * I * Wq[l] * (moyal(sandM[l, 3], f, thr, nmax)
                               - moyal(f, sandM[l, 3], thr, nmax))
        parts.append(Wq[l] * (t1 + t2) + t3)
    return sp.expand(sum(parts))


def coeffs(P, nmax):
    s = P(sp.Integer(1), nmax)
    r = [P(Y[b], nmax) - Y[b] * s for b in range(4)]
    q = sp.Matrix(4, 4, lambda b, n: sp.Rational(1, 2) * (
        P(Y[b] * Y[n], nmax) - Y[b] * P(Y[n], nmax)
        - Y[n] * P(Y[b], nmax) + Y[b] * Y[n] * s))
    return q, r, s


t1 = time.time()
P1 = lambda f, nm: p1_action(aq, sandq, f, nm)
q1, r1, s1 = coeffs(P1, 2)
print("(2) P_1 coeffs built  [%.1fs]" % (time.time() - t1))
degq = [sp.Poly(q1[b, n], *Y).total_degree() for b in range(4) for n in range(4)]
degr = [sp.Poly(r1[b], *Y).total_degree() for b in range(4)]
degs = sp.Poly(s1, *Y).total_degree()
print("(2) deg q cap=%d  deg r cap=%d  deg s=%d" % (max(degq), max(degr), degs))
print("(2) q degrees:", degq)
print("(2) r:", [sp.expand(x) for x in r1])
print("(2) s:", sp.expand(s1))

# standard symbol
sig = sum(q1[b, n] * (I * K[b]) * (I * K[n]) for b in range(4) for n in range(4)) \
    + sum(r1[b] * (I * K[b]) for b in range(4)) + s1
sig = sp.expand(sig)
print("(3) deg_y sigma cap =", sp.Poly(sig, *Y).total_degree())
grad = [sp.simplify(sp.diff(sig, Y[mu])) for mu in range(4)]
print("(3) sigma y-gradient nonzero count:", sum(1 for g in grad if g != 0))

# cross-check against 348's envelope construction sig_sym at kc2
kc2 = [sp.Rational(1, 10), sp.Rational(2, 10), sp.Rational(3, 10), sp.Rational(4, 10)]
pw2 = sp.exp(I * sum(kc2[mu] * Y[mu] for mu in range(4)))
sig_parts = []
for l in range(4):
    inner_a = moyal(aq[l], pw2, thr, 2) - moyal(pw2, aq[l], thr, 2)
    t1_ = moyal(Y[l], inner_a, thr, 1) - moyal(inner_a, Y[l], thr, 1)
    inner_y = moyal(Y[l], pw2, thr, 1) - moyal(pw2, Y[l], thr, 1)
    t2_ = moyal(aq[l], inner_y, thr, 2) - moyal(inner_y, aq[l], thr, 2)
    t3_ = -2 * I * Wq[l] * (moyal(sandq[l, 3], pw2, thr, 2) - moyal(pw2, sandq[l, 3], thr, 2))
    sig_parts.append(Wq[l] * (t1_ + t2_) + t3_)
sig_q = sp.expand(sum(sig_parts))
pw2c = sp.exp(-I * sum(kc2[mu] * Y[mu] for mu in range(4)))
sig_sym = sp.expand(sp.simplify(sig_q * pw2c))
sig_at_kc2 = sig.subs({K[mu]: kc2[mu] for mu in range(4)})
print("(3x) coefficient-extraction symbol == 348 envelope symbol at kc2:",
      sp.simplify(sig_at_kc2 - sig_sym) == 0,
      " residual:", sp.simplify(sig_at_kc2 - sig_sym))

# ---- (4) Lemma A ----------------------------------------------------------
v = [sp.Rational(1, 3), sp.Rational(-1, 2), sp.Rational(2, 5), 1]
t = sp.Rational(3, 7)
Dv = sum(sp.diff(q1[b, n], Y[mu]) * v[mu] for mu in range(4) for b in range(4)
         for n in range(4))  # placeholder
# build D_v properly: D_v = sum_{bn} (v.grad q_bn) d_b d_n + sum_b (v.grad r_b) d_b
gvq = [[sp.expand(sum(sp.diff(q1[b, n], Y[mu]) * v[mu] for mu in range(4)))
        for n in range(4)] for b in range(4)]
gvr = [sp.expand(sum(sp.diff(r1[b], Y[mu]) * v[mu] for mu in range(4))) for b in range(4)]
print("(4) D_v is constant-coefficient? deg gvq:",
      max(sp.Poly(gvq[b][n], *Y).total_degree() for b in range(4) for n in range(4)),
      " deg gvr:", max(sp.Poly(gvr[b], *Y).total_degree() for b in range(4)))


def P_of(q, r, s, f):
    """apply the differential operator (q,r,s) to f."""
    out = s * f
    for b in range(4):
        out = out + r[b] * sp.diff(f, Y[b])
    for b in range(4):
        for n in range(4):
            out = out + q[b, n] * sp.diff(f, Y[b], Y[n])
    return sp.expand(out)


def Dv_of(gvq, gvr, f):
    out = sum(gvr[b] * sp.diff(f, Y[b]) for b in range(4))
    for b in range(4):
        for n in range(4):
            out = out + gvq[b][n] * sp.diff(f, Y[b], Y[n])
    return sp.expand(out)


for phi_t in [Y[0] ** 2, Y[1] * Y[3] + Y[2], sp.Integer(1)]:
    lhs = P_of(q1, r1, s1, phi_t.subs({Y[i]: Y[i] - t * v[i] for i in range(4)}))
    # P phi_t (y) = [P applied to phi(. - t v)](y)
    rhs = t * Dv_of(gvq, gvr, phi_t.subs({Y[i]: Y[i] for i in range(4)})) \
        + P_of(q1, r1, s1, phi_t).subs({Y[i]: Y[i] - t * v[i] for i in range(4)})
    print("(4) Lemma A residual for phi=%s : %s" % (
        phi_t, sp.simplify(sp.expand(lhs - rhs))))

# ---- (5) P_2 --------------------------------------------------------------
aa = sp.Matrix(4, 4, lambda l, k: sp.expand(
    moyal(aq[l], aq[k], thr, 2) - moyal(aq[k], aq[l], thr, 2)))
P2 = lambda f, nm: sp.expand(sum(
    Wq[l] * (moyal(aq[l], moyal(aq[l], f, thr, nm) - moyal(f, aq[l], thr, nm), thr, nm)
             - moyal(moyal(aq[l], f, thr, nm) - moyal(f, aq[l], thr, nm), aq[l], thr, nm))
    - 2 * Wq[l] * (moyal(aa[l, 3], f, thr, nm) - moyal(f, aa[l, 3], thr, nm))
    for l in range(4)))
t2 = time.time()
q2, r2, s2 = coeffs(P2, 2)
print("(5) P_2 coeffs built  [%.1fs]" % (time.time() - t2))
print("(5) deg q2 cap=%d deg r2 cap=%d deg s2=%d" % (
    max(sp.Poly(q2[b, n], *Y).total_degree() for b in range(4) for n in range(4)),
    max(sp.Poly(r2[b], *Y).total_degree() for b in range(4)),
    sp.Poly(s2, *Y).total_degree()))

# ---- (6) affine control ---------------------------------------------------
al = [sp.Rational(1, 3), sp.Rational(-2, 5), sp.Rational(1, 7), sp.Rational(3, 2), sp.Rational(-1, 4)]
ak = [sp.Rational(-1, 2), sp.Rational(2, 3), sp.Rational(-3, 4), sp.Rational(1, 5), sp.Rational(2, 7)]
aff = lambda c: c[4] + sum(c[i] * Y[i] for i in range(4))
aAff = sp.Matrix([aff(al), aff(ak), aff([sp.Rational(1, 6), 0, sp.Rational(1, 8), 0, sp.Rational(1, 9)]),
                  aff([0, sp.Rational(-1, 6), 0, sp.Rational(1, 8), sp.Rational(1, 10)])])
AAff = -thr * aAff
FAff = sp.Matrix(4, 4, lambda m, n: sp.diff(AAff[n], Y[m]) - sp.diff(AAff[m], Y[n]))
sandAff = sp.expand(thr.T * FAff * thr)
P1a = lambda f, nm: p1_action(aAff, sandAff, f, nm)
qa, ra, sa = coeffs(P1a, 1)
print("(6) affine: deg q cap=%d deg r cap=%d deg s=%d" % (
    max(sp.Poly(qa[b, n], *Y).total_degree() for b in range(4) for n in range(4)),
    max(sp.Poly(ra[b], *Y).total_degree() for b in range(4)),
    sp.Poly(sa, *Y).total_degree()))
sig_a = sp.expand(sum(qa[b, n] * (I * K[b]) * (I * K[n]) for b in range(4) for n in range(4))
                  + sum(ra[b] * (I * K[b]) for b in range(4)) + sa)
print("(6) affine: deg_y sigma cap =", sp.Poly(sig_a, *Y).total_degree(),
      " gradient zero?", all(sp.simplify(sp.diff(sig_a, Y[mu])) == 0 for mu in range(4)))

print("")
print("PROTO DONE  [%.1fs]" % (time.time() - T0))