# probe_350_symbol.py -- PROTOTYPE ONLY.  Tests the central hypothesis before
# the full pack is written:
#
#   H1  the e-frame symbol of P_X on the degree<=2 dressing class is
#       sigma_{P_X}(y,k) = k^T M_eps(y) k  +  i * R(y,k),
#       with M_eps(y) = theta_0^T (1+eps Da(y))^T W (1+eps Da(y)) theta_0
#       and R a real-coefficient polynomial of degree <= 1 in k and <= 1 in y,
#       vanishing identically on the affine subclass.
#
# Run: python -I probe_350_symbol.py
import sympy as sp

I = sp.I
Y = [sp.Symbol("y%d" % i) for i in range(4)]
K = [sp.Symbol("k%d" % i) for i in range(4)]
yv = sp.Matrix(Y)
kv = sp.Matrix(K)
eps = sp.Symbol("eps")


def std_th0():
    th = sp.zeros(4, 4)
    th[0, 1] = 1
    th[1, 0] = -1
    th[2, 3] = 1
    th[3, 2] = -1
    return th


THR = std_th0()
Wq = [sp.Rational(1, 2), 1, sp.Rational(3, 2), 2]
Wm = sp.diag(*Wq)


def moyal(f, g, th, nmax):
    s = sp.Integer(0)
    for n in range(nmax + 1):
        coef = (I / 2) ** n / sp.factorial(n)
        for al in __import__("itertools").product(range(4), repeat=n):
            for be in __import__("itertools").product(range(4), repeat=n):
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


def star_comm(f, g, nm):
    return sp.expand(moyal(f, g, THR, nm) - moyal(g, f, THR, nm))


def pdeg(f, vs):
    f = sp.expand(f)
    if f == 0:
        return -1
    return sp.Poly(f, *vs).total_degree()


def diff_coeffs(P, nm=2):
    s = sp.expand(P(sp.Integer(1), nm))
    r = [sp.expand(P(Y[b], nm) - Y[b] * s) for b in range(4)]
    q = sp.Matrix(4, 4, lambda b, n: sp.Rational(1, 2) * sp.expand(
        P(Y[b] * Y[n], nm) - Y[b] * P(Y[n], nm)
        - Y[n] * P(Y[b], nm) + Y[b] * Y[n] * s))
    return [[q[b, n] for n in range(4)] for b in range(4)], r, s


def eframe_symbol(q, r, s):
    out = s
    for b in range(4):
        out = out + I * r[b] * kv[b]
    for b in range(4):
        for n in range(4):
            out = out - q[b][n] * kv[b] * kv[n]
    return sp.expand(out)


def p0_action(f, nm=2):
    out = sp.Integer(0)
    for l in range(4):
        out += Wq[l] * star_comm(Y[l], star_comm(Y[l], f, nm), nm)
    return sp.expand(out)


def p1_action(f, aq, sandq, nm=2):
    out = sp.Integer(0)
    for l in range(4):
        out += Wq[l] * (star_comm(Y[l], star_comm(aq[l], f, nm), 1)
                        + star_comm(aq[l], star_comm(Y[l], f, 1), nm))
        out += -2 * I * Wq[l] * star_comm(sandq[l, 3], f, nm)
    return sp.expand(out)


def p2_action(f, aq, AA, nm=2):
    out = sp.Integer(0)
    for l in range(4):
        out += Wq[l] * star_comm(aq[l], star_comm(aq[l], f, nm), nm)
        out -= 2 * Wq[l] * star_comm(AA[l, 3], f, nm)
    return sp.expand(out)


def sandwich(aq):
    Aq = -THR * aq_matrix(aq)
    Fq = sp.Matrix(4, 4, lambda m, n: sp.diff(Aq[n], Y[m]) - sp.diff(Aq[m], Y[n]))
    return sp.expand(THR.T * Fq * THR)


def aq_matrix(aq):
    return sp.Matrix(4, 1, lambda l, _: aq[l])


def run(aq, tag):
    Aq = -THR * aq_matrix(aq)
    Fq = sp.Matrix(4, 4, lambda m, n: sp.diff(Aq[n], Y[m]) - sp.diff(Aq[m], Y[n]))
    sandq = sp.expand(THR.T * Fq * THR)
    AA = sp.Matrix(4, 4, lambda l, k: star_comm(aq[l], aq[k], 2))
    Da = sp.Matrix(4, 4, lambda l, m: sp.diff(aq[l], Y[m]))

    PX = lambda f, nm=2: sp.expand(
        p0_action(f, nm) + eps * p1_action(f, aq, sandq, nm)
        + eps ** 2 * p2_action(f, aq, AA, nm))
    q, r, s = diff_coeffs(PX)
    sig = eframe_symbol(q, r, s)

    Mep = sp.expand(THR.T * (sp.eye(4) + eps * Da).T * Wm
                    * (sp.eye(4) + eps * Da) * THR)
    Pi = sp.expand((kv.T * Mep * kv)[0])

    D = sp.expand(sig - Pi)
    Q = sp.expand(-I * D)          # D/i = -i D
    print("==", tag)
    print("   deg_y sig =", pdeg(sig, Y), " deg_k sig =", pdeg(sig, K))
    print("   D has I? ", D.has(I), "   Q has I?", Q.has(I))
    print("   deg_y Q =", pdeg(Q, Y), " deg_k Q =", pdeg(Q, K))
    print("   D == 0 ?", sp.simplify(D) == 0)
    return sig, Pi, D, Q


# ---- witness 1: affine dressing (Da constant) -> D must vanish exactly
aq_aff = sp.Matrix([2 * Y[0] + 4 * Y[1] + Y[2],
                    -Y[0] + 3 * Y[2] + 2 * Y[3],
                    1 + Y[1] - Y[3],
                    Y[0] + Y[1] + Y[2]])
run(aq_aff, "affine (control)")

# ---- witness 2: general quadratic dressing
aq_quad = sp.Matrix([sp.Rational(1, 2) * (2 * Y[0] ** 2 + sp.Rational(1, 2) * Y[1] ** 2
                                          + sp.Rational(1, 3) * Y[0] * Y[1]),
                     Y[0] * Y[2] - sp.Rational(1, 4) * Y[3] ** 2,
                     sp.Rational(1, 3) * Y[1] * Y[3] + Y[2] ** 2,
                     -sp.Rational(1, 2) * Y[0] * Y[3] + sp.Rational(1, 5) * Y[2] * Y[3]])
run(aq_quad, "quadratic")