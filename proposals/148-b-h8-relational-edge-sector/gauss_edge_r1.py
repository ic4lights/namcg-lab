"""Item 148 r1, check G: the linearised matrix gauge sector, its Gauss charge at Sigma and the frame map.
Run from the repo root:
    python proposals/148-b-h8-relational-edge-sector/gauss_edge_r1.py
Poisson limit, four matrix coordinates x^a (the chart), {f,g} = Theta^{mn} d_m f d_n g, omega = Theta^{-1}.
G1  for a closed omega (= omega_bar + dA, A a random polynomial one-form), rho = Pf(omega):
    d_n(rho Theta^{mn}) = 0 for every m (Liouville; exact rational arithmetic at random points)
G2  the linearised gauge transformation delta a^m = {x^m, lam} = Theta^{mn} d_n lam acts on A_n := omega_{nm} a^m
    as delta A = d lam (exact, symbolic)
G3  Gauss identity: rho V_m {x^m, lam} = d_n(rho lam Theta^{mn} V_m) - lam d_n(rho Theta^{mn} V_m) for every V
    (exact, symbolic), so the boundary term of the smeared generator is lam times rho Theta^{mn} V_m n_n on Sigma:
    one function lam|Sigma, one charge density
G4  constant Theta_bar: eta_ac eta_bd f^{ab} f^{cd} = G^{mu al} G^{nu be} F_{mu nu} F_{al be}, with
    f^{ab} = {x^a,a^b}-{x^b,a^a}, a = Theta_bar A, F = dA, G^{mu nu} = eta_ab Theta^{a mu} Theta^{b nu};
    and the cross term Theta_bar_{ab}{a^a,a^b} is a total derivative (exact, both signatures)
CTRL-G1 a non-closed omega breaks G1;  CTRL-G4 the identity map A = a (no frame) breaks G4.
"""
import random
import sympy as sp

random.seed(148)
X = sp.symbols('x1:5')
ok = True


def report(name, cond):
    global ok
    print('%-66s %s' % (name, 'PASS' if cond else 'FAIL'))
    ok = ok and bool(cond)


def rnd():
    return sp.Rational(random.randint(-5, 5), random.randint(1, 4))


def pf(w):
    return w[0, 1] * w[2, 3] - w[0, 2] * w[1, 3] + w[0, 3] * w[1, 2]


def liouville_residual(w, pts):
    Th = w.inv()
    rho = pf(w)
    res = []
    for m in range(4):
        expr = sum(sp.diff(rho * Th[m, nn], X[nn]) for nn in range(4))
        for pt in pts:
            res.append(sp.nsimplify(expr.subs(dict(zip(X, pt)))))
    return res


# ---- G1 Liouville
wbar = sp.Matrix([[0, 2, 0, 1], [-2, 0, 1, 0], [0, -1, 0, 3], [-1, 0, -3, 0]])
A = [sum(rnd() * X[i] * X[j] for i in range(4) for j in range(i, 4)) / 10 for _ in range(4)]
dA = sp.Matrix(4, 4, lambda m, nn: sp.diff(A[nn], X[m]) - sp.diff(A[m], X[nn]))
w = wbar + dA
pts = [tuple(sp.Rational(random.randint(-3, 3), 7) for _ in range(4)) for _ in range(3)]
res = liouville_residual(w, pts)
report('G1 Liouville d_n(rho Theta^{mn}) = 0 (closed omega, 12 checks)', all(r == 0 for r in res))
wbad = w.copy()
wbad[0, 1] += X[2] / 5
wbad[1, 0] -= X[2] / 5            # d(omega) != 0: x3 dx1^dx2 is not closed
resb = liouville_residual(wbad, pts)
fired = any(r != 0 for r in resb)
print('CTRL-%s G1 non-closed omega breaks Liouville' % ('FIRED' if fired else 'DEAD'))
ok = ok and fired

# ---- G2, G3 general Theta (symbolic functions)
Th = sp.Matrix(4, 4, lambda m, nn: 0)
for m in range(4):
    for nn in range(m + 1, 4):
        f = sp.Function('T%d%d' % (m, nn))(*X)
        Th[m, nn] = f
        Th[nn, m] = -f
lam = sp.Function('lam')(*X)
om = Th.inv()
da = [sum(Th[m, nn] * sp.diff(lam, X[nn]) for nn in range(4)) for m in range(4)]
dAg = [sp.simplify(sum(om[nn, m] * da[m] for m in range(4)) - sp.diff(lam, X[nn])) for nn in range(4)]
report('G2 delta A_n = d_n lam for A = omega a (generic Theta)', all(e == 0 for e in dAg))
rho = sp.Function('rho')(*X)
V = [sp.Function('V%d' % m)(*X) for m in range(4)]
lhs = rho * sum(V[m] * Th[m, nn] * sp.diff(lam, X[nn]) for m in range(4) for nn in range(4))
rhs = sum(sp.diff(rho * lam * Th[m, nn] * V[m], X[nn]) - lam * sp.diff(rho * Th[m, nn] * V[m], X[nn])
          for m in range(4) for nn in range(4))
report('G3 Gauss identity (boundary term = lam * rho Theta^{mn} V_m n_n)', sp.expand(lhs - rhs) == 0)

# ---- G4 constant Theta_bar, both signatures
Afs = [sp.Function('A%d' % m)(*X) for m in range(4)]
F = sp.Matrix(4, 4, lambda m, nn: sp.diff(Afs[nn], X[m]) - sp.diff(Afs[m], X[nn]))
for sig, eta in (('Eucl', sp.diag(1, 1, 1, 1)), ('Lor', sp.diag(-1, 1, 1, 1))):
    for trial in range(2):
        Tb = sp.Matrix(4, 4, lambda m, nn: 0)
        for m in range(4):
            for nn in range(m + 1, 4):
                v = rnd() + (3 if (m, nn) in ((0, 1), (2, 3)) else 0)
                Tb[m, nn] = v
                Tb[nn, m] = -v
        a = [sum(Tb[m, nn] * Afs[nn] for nn in range(4)) for m in range(4)]

        def pb(f, g):
            return sum(Tb[m, nn] * sp.diff(f, X[m]) * sp.diff(g, X[nn]) for m in range(4) for nn in range(4))

        fab = sp.Matrix(4, 4, lambda i, j: pb(X[i], a[j]) - pb(X[j], a[i]))
        lhsq = sum(eta[i, k] * eta[j, l] * fab[i, j] * fab[k, l]
                   for i in range(4) for j in range(4) for k in range(4) for l in range(4))
        Ginv = Tb.T * eta * Tb
        rhsq = sum(Ginv[m, al] * Ginv[nn, be] * F[m, nn] * F[al, be]
                   for m in range(4) for nn in range(4) for al in range(4) for be in range(4))
        report('G4 %s trial %d: matrix quadratic form = Maxwell form of G' % (sig, trial),
               sp.expand(lhsq - rhsq) == 0)
        # cross term: Theta_bar_{ab}{a^a,a^b} is a divergence d_m(Tb^{mn} a^a d_n a^b) Theta_{ab}
        Tl = eta * Tb * eta
        cross = sum(Tl[i, j] * pb(a[i], a[j]) for i in range(4) for j in range(4))
        div = sum(sp.diff(sum(Tl[i, j] * Tb[m, nn] * a[i] * sp.diff(a[j], X[nn]) for i in range(4)
                              for j in range(4) for nn in range(4)), X[m]) for m in range(4))
        report('G4 %s trial %d: cross term is a total derivative' % (sig, trial), sp.expand(cross - div) == 0)
        if trial == 0:
            fab0 = sp.Matrix(4, 4, lambda i, j: pb(X[i], Afs[j]) - pb(X[j], Afs[i]))
            lbad = sum(eta[i, k] * eta[j, l] * fab0[i, j] * fab0[k, l]
                       for i in range(4) for j in range(4) for k in range(4) for l in range(4))
            fired = sp.expand(lbad - rhsq) != 0
            print('CTRL-%s G4 %s identity map A = a breaks the Maxwell form' % ('FIRED' if fired else 'DEAD', sig))
            ok = ok and fired

print('ALL PASS' if ok else 'SOME FAIL')
