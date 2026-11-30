"""Item 144 r2 (B.nonblock-theta-deltarho0), symbolic checks (sympy, exact arithmetic).
Run from the repo root:  python proposals/144-b-nonblock-theta-deltarho0/sym_nonblock_r2.py [deg]   (default deg=3)
Setting: constant block Theta-bar (Theta^12=t1, Theta^34=t2), omega=Theta^{-1}, omega=omega-bar+eps*d(alpha),
alpha invariant under the rotation of (x1,x2): alpha=A*(x1dx2-x2dx1)+C*(x1dx1+x2dx2)+B3 dx3+B4 dx4,
coefficients functions of (S=r^2,x3,x4). P = reflection x2->-x2 acting on the chart and on the bivector index.
'Operator coefficients': first-order G^{ab}=Theta^{mu a}Theta^{mu b} (scalar/ghost operator, with drho=0) and the
coupling coefficients Theta^{ab} d_a Theta^{nu mu} of the connection operator.
V0 control: block class Theta^12=1/F(r^2), Theta^34=1/b(x3,x4) (any b) has P-invariant coefficients (exact).
V1 general functions: drho formula; P-conditions of metric and coupling; the lemma's conditions present.
V2 polynomial ansatz (degree deg) at five (t1,t2): full P + drho=0 => d(alpha) constant; teeth: metric-only,
    no-P, no-drho each admit nonconstant area density on Sigma; area density formula.
V3 at Sigma G^{-1} is block diagonal with parallel block (Theta^34)^2 I (finite eps, exact).
V4 metric-only P-symmetric drho=0 solutions at (t1,t2)=(1,3) and (5/2,1/7) have nonzero linearised Weyl tensor
   and are traceless (r2: second pair added, review-r1 finding 4; needs deg>=3).
V5 rotation covariance of the first-order bivector (exact rotation with cos=3/5), with teeth."""
import sympy as sp, sys
deg = int(sys.argv[1]) if len(sys.argv) > 1 else 3
x1, x2, x3, x4, S = sp.symbols('x1 x2 x3 x4 S', real=True)
X = [x1, x2, x3, x4]
ok = True


def report(name, cond):
    global ok
    print(('PASS ' if cond else 'FAIL ') + name)
    ok = ok and bool(cond)


P = sp.diag(1, -1, 1, 1)


def img(M, R):
    # pull-back image R^T M(R x) R; invariance M = img(M, R) is Theta(Rx) = R Theta(x) R^T
    sub = dict(zip(X, list(R * sp.Matrix(X))))
    return (R.T * M.subs(sub, simultaneous=True) * R).applyfunc(sp.expand)


def blockTh(t1, t2):
    T = sp.zeros(4)
    T[0, 1] = t1; T[1, 0] = -t1; T[2, 3] = t2; T[3, 2] = -t2
    return T


# ---------- V0: block class control (exact, non-perturbative) ----------
F = sp.Function('F'); b = sp.Function('b')(x3, x4)
T = sp.zeros(4); T[0, 1] = 1 / F(x1**2 + x2**2); T[1, 0] = -T[0, 1]; T[2, 3] = 1 / b; T[3, 2] = -1 / b


def coeffs_exact(T):
    G = (T.T * T).applyfunc(sp.simplify)
    Cp = [sp.simplify(sum(T[a, c] * sp.diff(T[n, m], X[a]) for a in range(4)))
          for n in range(4) for m in range(4) for c in range(4)]
    return list(G) + Cp


c0 = coeffs_exact(T); cP = coeffs_exact(img(T, P))
report('V0 block class (radial F, any b): scalar and coupling coefficients P-invariant',
       all(sp.simplify(u - v) == 0 for u, v in zip(c0, cP)))

# ---------- V1: general functions ----------
t1s, t2s = sp.symbols('t1 t2', nonzero=True)
A, B3, B4, C = [sp.Function(n)(S, x3, x4) for n in ('A', 'B3', 'B4', 'C')]


def Dx(e, i):
    out = sp.diff(e, X[i])
    if i < 2:
        out += 2 * X[i] * sp.diff(e, S)
    return sp.expand(out)


def setup(t1, t2, alpha, D):
    Thb = blockTh(t1, t2); omb = Thb.inv()
    dal = sp.Matrix(4, 4, lambda i, j: sp.expand(D(alpha[j], i) - D(alpha[i], j)))
    Th1 = (-(Thb * dal * Thb)).applyfunc(sp.expand)
    drho = sp.expand(omb[0, 1] * dal[2, 3] + omb[2, 3] * dal[0, 1])
    return Thb, dal, Th1, drho


def first(Tb, T1, D):
    G1 = (T1.T * Tb + Tb.T * T1).applyfunc(sp.expand)
    Cp = [sp.expand(sum(Tb[a, c] * D(T1[n, m], a) for a in range(4)))
          for n in range(4) for m in range(4) for c in range(4)]
    return list(G1), Cp


alphaF = [-A * x2 + C * x1, A * x1 + C * x2, B3, B4]
Thb, dal, Th1, drho = setup(t1s, t2s, alphaF, Dx)
report('V1 d(alpha)_12 = 2 d_S(S A), d(alpha)_34 = d3 B4 - d4 B3',
       sp.simplify(dal[0, 1] - 2 * (A + (x1**2 + x2**2) * sp.diff(A, S))) == 0
       and sp.simplify(dal[2, 3] - (sp.diff(B4, x3) - sp.diff(B3, x4))) == 0)
report('V1 drho = -(t1 d(omega)_12 + t2 d(omega)_34)/(t1 t2)',
       sp.simplify(drho + (t1s * dal[0, 1] + t2s * dal[2, 3]) / (t1s * t2s)) == 0)
report('V1 mixed d(alpha)_{i beta} = x^i (2 d_S B_beta - d_beta C) - (J x)^i d_beta A, (J x) = (-x2, x1)',
       all(sp.simplify(dal[i, 2 + k] - (X[i] * (2 * sp.diff([B3, B4][k], S) - sp.diff(C, X[2 + k]))
                                       - [-x2, x1][i] * sp.diff(A, X[2 + k]))) == 0
           for i in (0, 1) for k in (0, 1)))


def PimgS(M):
    return (P * M.subs(x2, -x2) * P).applyfunc(sp.expand)


g0, k0 = first(Thb, Th1, Dx); gP, kP = first(PimgS(Thb), PimgS(Th1), Dx)


def conds(ex):
    out = set()
    for e in ex:
        e = sp.expand(e)
        if e == 0:
            continue
        for mono, cf in sp.Poly(e, x1, x2).terms():
            out.add(sp.expand(cf))
    return out


cm = conds([u - v for u, v in zip(g0, gP)]); cc = conds([u - v for u, v in zip(k0, kP)])


def contains(target, cs):
    for c in cs:
        q = sp.simplify(target / c)
        if q != 0 and q.free_symbols <= {t1s, t2s}:
            return True
    return False


curlB = sp.diff(B4, x3) - sp.diff(B3, x4)
report('V1 coupling P-condition contains d3 A = 0', contains(sp.diff(A, x3), cc))
report('V1 coupling P-condition contains d4 A = 0', contains(sp.diff(A, x4), cc))
report('V1 coupling P-condition contains d_S(curl_par B) = 0', contains(sp.diff(curlB, S), cc))
mc1 = t1s * sp.diff(A, x3) + t2s * (2 * sp.diff(B4, S) - sp.diff(C, x4))
mc2 = t1s * sp.diff(A, x4) - t2s * (2 * sp.diff(B3, S) - sp.diff(C, x3))
report('V1 metric P-conditions are exactly {t1 d3A + t2(2 d_S B4 - d4 C), t1 d4A - t2(2 d_S B3 - d3 C)} up to factors',
       contains(mc1, cm) and contains(mc2, cm) and all(contains(c, {mc1}) or contains(c, {mc2}) for c in cm))
report('V1 teeth: metric P-conditions alone do not contain d3 A = 0', not contains(sp.diff(A, x3), cm))

# ---------- V2: polynomial ansatz over parameter values ----------
s = x1**2 + x2**2
mons = [s**i * x3**j * x4**k for i in range(deg + 1) for j in range(deg + 1) for k in range(deg + 1) if i + j + k <= deg]


def poly(n):
    cs = sp.symbols(n + '0:%d' % len(mons))
    return sum(c * m for c, m in zip(cs, mons)), list(cs)


Ap, ca = poly('a'); B3p, cb3 = poly('b'); B4p, cb4 = poly('c'); Cq, cq = poly('d')
coeffs = ca + cb3 + cb4 + cq
alphaP = [-Ap * x2 + Cq * x1, Ap * x1 + Cq * x2, B3p, B4p]
Dp = lambda e, i: sp.expand(sp.diff(e, X[i]))


def lin(ex):
    out = []
    for e in ex:
        e = sp.expand(e)
        if e != 0:
            out += sp.Poly(e, *X).coeffs()
    return out


isconst = lambda e: all(sp.diff(sp.expand(e), v) == 0 for v in X)
saved = {}
for (t1, t2) in [(1, 3), (1, 1), (1, -1), (sp.Rational(5, 2), sp.Rational(1, 7)), (sp.Rational(-2, 3), sp.Rational(9, 4))]:
    t1 = sp.nsimplify(t1); t2 = sp.nsimplify(t2)
    Tb, da, T1, dr = setup(t1, t2, alphaP, Dp)
    g0, k0 = first(Tb, T1, Dp); gP, kP = first(img(Tb, P), img(T1, P), Dp)
    Gb = (Tb.T * Tb).inv(); G1 = -(Gb * (T1.T * Tb + Tb.T * T1) * Gb)
    dA = sp.expand((sp.sqrt(Gb[2:, 2:].det()) * sp.Rational(1, 2) * (Gb[2:, 2:].inv() * G1[2:, 2:]).trace()).subs({x1: 0, x2: 0}))
    tag = '(t1,t2)=(%s,%s)' % (t1, t2)
    full = sp.solve(lin([dr]) + lin([u - v for u, v in zip(g0 + k0, gP + kP)]), coeffs, dict=True)[0]
    report('V2 %s drho=0 and P on scalar+coupling => d(alpha) constant' % tag,
           all(isconst(e.subs(full)) for e in da))
    met = sp.solve(lin([dr]) + lin([u - v for u, v in zip(g0, gP)]), coeffs, dict=True)[0]
    report('V2 %s teeth metric-only: nonconstant area density on Sigma' % tag, not isconst(dA.subs(met)))
    noP = sp.solve(lin([dr]), coeffs, dict=True)[0]
    report('V2 %s teeth no-P: nonconstant area density' % tag, not isconst(dA.subs(noP)))
    noR = sp.solve(lin([u - v for u, v in zip(g0 + k0, gP + kP)]), coeffs, dict=True)[0]
    report('V2 %s teeth no-drho: P-symmetric directions with nonconstant area density' % tag, not isconst(dA.subs(noR)))
    report('V2 %s area density on Sigma = -2 d(omega)_34 / t2' % tag,
           sp.expand(dA - (-2 * da[2, 3] / t2).subs({x1: 0, x2: 0})) == 0)
    if (t1, t2) in ((1, 3), (sp.Rational(5, 2), sp.Rational(1, 7))):
        saved[(t1, t2)] = (Tb, T1, met)

# ---------- V3: exact block-diagonality on Sigma ----------
eps = sp.Rational(1, 10)
Tb = blockTh(1, 3); omb = Tb.inv()
alpha_ex = [-(1 + x3**2) * x2 + x4 * x1, (1 + x3**2) * x1 + x4 * x2, s * x4, x3 * x4 + s * x3]
dal_ex = sp.Matrix(4, 4, lambda i, j: sp.diff(alpha_ex[j], X[i]) - sp.diff(alpha_ex[i], X[j]))
Tex = (omb + eps * dal_ex).inv()
Gup = (Tex.T * Tex).subs({x1: 0, x2: 0})
T34 = Tex[2, 3].subs({x1: 0, x2: 0})
report('V3 on Sigma G^{-1} block diagonal, parallel block = (Theta^34)^2 I (finite eps)',
       all(sp.simplify(Gup[i, j]) == 0 for i in (0, 1) for j in (2, 3))
       and sp.simplify(Gup[2, 2] - T34**2) == 0 and sp.simplify(Gup[3, 3] - T34**2) == 0 and sp.simplify(Gup[2, 3]) == 0)

# ---------- V4: Weyl tensor of metric-only solutions at two pairs ----------
for key, (Tb, T1, met) in saved.items():
    Gb = (Tb.T * Tb).inv()
    h = (-(Gb * (T1.T * Tb + Tb.T * T1) * Gb)).applyfunc(lambda e: sp.expand(e.subs(met)))
    free = sorted({c for e in h for c in e.free_symbols if c not in X}, key=str)
    rng = {c: sp.Rational((7 * k) % 11 - 5, 3) for k, c in enumerate(free)}
    h = h.applyfunc(lambda e: sp.expand(e.subs(rng)))
    Gi = Gb.inv(); g = Gb


    def Riem(a, b_, c, d):
        return sp.Rational(1, 2) * (sp.diff(h[a, d], X[b_], X[c]) + sp.diff(h[b_, c], X[a], X[d])
                                    - sp.diff(h[b_, d], X[a], X[c]) - sp.diff(h[a, c], X[b_], X[d]))


    R = [[[[Riem(a, b_, c, d) for d in range(4)] for c in range(4)] for b_ in range(4)] for a in range(4)]
    Ric = sp.Matrix(4, 4, lambda a, c: sum(Gi[b_, d] * R[a][b_][c][d] for b_ in range(4) for d in range(4)))
    Rs = sum(Gi[a, c] * Ric[a, c] for a in range(4) for c in range(4))


    def Wt(a, b_, c, d):
        return (R[a][b_][c][d] - sp.Rational(1, 2) * (g[a, c] * Ric[b_, d] - g[a, d] * Ric[b_, c] - g[b_, c] * Ric[a, d] + g[b_, d] * Ric[a, c])
                + Rs / 6 * (g[a, c] * g[b_, d] - g[a, d] * g[b_, c]))


    pt = {x1: sp.Rational(1, 2), x2: sp.Rational(1, 3), x3: sp.Rational(2, 5), x4: sp.Rational(-1, 4)}
    Wn = [sp.nsimplify(Wt(a, b_, c, d).subs(pt)) for a in range(4) for b_ in range(4) for c in range(4) for d in range(4)]
    report('V4 %s metric-only P-symmetric drho=0 direction: linearised Weyl tensor nonzero' % (key,), any(w != 0 for w in Wn))
    report('V4 %s G-bar^{ab} h_ab = 0 (drho=0: traceless, not conformal)' % (key,),
           sp.simplify(sum(Gi[a, c] * h[a, c] for a in range(4) for c in range(4))) == 0)

# ---------- V5: rotation covariance ----------
cR, sR = sp.Rational(3, 5), sp.Rational(4, 5)
R4 = sp.Matrix([[cR, -sR, 0, 0], [sR, cR, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]])
Tb, da, T1, dr = setup(1, 3, alphaP, Dp)
report('V5 Theta1(Rx) = R Theta1(x) R^T for the general ansatz', all(sp.expand(e) == 0 for e in (img(T1, R4) - T1)))
Tbad = setup(1, 3, [0, 0, x1, 0], Dp)[2]
report('V5 teeth: non-invariant alpha = x1 dx3 breaks covariance', any(sp.expand(e) != 0 for e in (img(Tbad, R4) - Tbad)))
print('ALL PASS' if ok else 'SOME FAIL')
