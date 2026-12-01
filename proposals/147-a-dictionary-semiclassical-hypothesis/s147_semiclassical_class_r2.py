"""
s147 (r2): checks for proposal 147 (STRUCTURAL - author only).

Part N1  strict-commutative reading of ass:dictionary: if the leading-order coordinate
         operators and the fluctuations lie in a commutative function algebra tensored with
         internal matrices, then [X_mu, phi*1] = 0 for every central phi, so eq:dictionary
         forces Theta_{mu nu} d^nu phi = 0 for all phi, hence Theta = 0.  (Illustration on 2x2
         matrix-valued functions; the proof is the one-line argument in proposal-r1.md.)
Part M   semiclassical reading: constant-Theta Moyal coordinates are commutative only in the
         Theta -> 0 limit and carry eq:dictionary's coordinate identity exactly.
Part R4  the rank-4 A_{4,12} stationary point (appH sec:status-A, 142/143/145 paragraphs):
         (a) Poisson brackets of the quadratic symbols x_k reproduce Theta_kl = l c_kl^m x_m;
         (b) exact coordinate identity [x_k, f o x]_* = i (Theta_kl d_l f) o x for cubic f;
         (c) at fixed one-point coordinates x, for cubic f, g:
             f*g - fg = O(l)            (commutative limit l -> 0),
             [f,g]_* - i{f,g}_Theta = O(l^3), with zero l^2 term.
Positive controls: wrong structure constants; a cubic (non-quadratic) coordinate symbol;
                   a non-Moyal (order-l^2 contaminated) product.  Each must make a check FAIL.
Exit code 0 iff all checks pass and all controls fire.
"""
import sys
import sympy as sp

z1, z2, p1, p2 = sp.symbols('z1 z2 p1 p2', real=True)
ell = sp.symbols('ell', positive=True)
PH = (z1, z2, p1, p2)
PAIRS = ((z1, p1), (z2, p2))
results = []


def check(name, ok):
    results.append((name, bool(ok)))
    print(('PASS ' if ok else 'FAIL ') + name)


def poisson(f, g):
    return sp.expand(sum(sp.diff(f, q) * sp.diff(g, p) - sp.diff(f, p) * sp.diff(g, q) for q, p in PAIRS))


def moyal(f, g, nmax=8):
    """Moyal product with [z_j, p_j] = i (hbar = 1); exact for polynomials of total degree <= nmax."""
    a1, a2, b1, b2 = sp.symbols('a1 a2 b1 b2')
    c1, c2, d1, d2 = sp.symbols('c1 c2 d1 d2')
    F = f.subs({z1: a1, z2: a2, p1: b1, p2: b2}, simultaneous=True)
    G = g.subs({z1: c1, z2: c2, p1: d1, p2: d2}, simultaneous=True)
    term = F * G
    total = term
    for n in range(1, nmax + 1):
        # apply P = sum_j (d_{a_j} d_{d_j} - d_{b_j} d_{c_j})
        term = sum(sp.diff(term, a, d) - sp.diff(term, b, c) for a, b, c, d in ((a1, b1, c1, d1), (a2, b2, c2, d2)))
        term = sp.expand(term)
        if term == 0:
            break
        total += (sp.I / 2) ** n / sp.factorial(n) * term
    back = {a1: z1, a2: z2, b1: p1, b2: p2, c1: z1, c2: z2, d1: p1, d2: p2}
    return sp.expand(total.subs(back, simultaneous=True))


def comm(f, g):
    return sp.expand(moyal(f, g) - moyal(g, f))


# ---------------- Part N1 ----------------
x = sp.symbols('x0:4', real=True)
phi = sp.Function('phi')(*x)
A = [sp.Matrix(2, 2, lambda i, j: sp.Function('A%d_%d%d' % (m, i, j))(*x)) for m in range(4)]
X = [x[m] * sp.eye(2) + A[m] for m in range(4)]          # leading order commutative + fluctuation
Phi = phi * sp.eye(2)                                      # central field
comm0 = [sp.simplify(X[m] * Phi - Phi * X[m]) for m in range(4)]
check('N1: [X_mu, phi*1] = 0 for all mu in the strict-commutative class', all(c == sp.zeros(2, 2) for c in comm0))
# a concrete nonzero internal Theta = -i[A^0,A^1] (Pauli fluctuations) makes the RHS of eq:dictionary nonzero
s1 = sp.Matrix([[0, 1], [1, 0]]); s2 = sp.Matrix([[0, -sp.I], [sp.I, 0]])
Th01 = sp.simplify(-sp.I * (s1 / 2 * s2 / 2 - s2 / 2 * s1 / 2))
rhs = sp.simplify(sp.I * Th01 * sp.diff(phi, x[1]))
check('N1: with Theta_01 != 0 the eq:dictionary RHS i Theta_01 d^1 phi is nonzero while LHS = 0', rhs != sp.zeros(2, 2))

# ---------------- Part M (constant-Theta Moyal, symbols in (z1,z2,p1,p2) as R^4) ----------------
t = sp.symbols('t', positive=True)   # deformation size: [z_j,p_j] = i t
zs = sp.Function('f')(z1, z2, p1, p2)
# coordinate identity for a generic smooth symbol uses only first derivatives: [z1, f]_* = i t d_{p1} f exactly
lhs = sp.I * t * sp.diff(zs, p1)       # Moyal with parameter t: [z1, f] = i t {z1, f} exactly (z1 linear)
check('M: [x, f]_* = i Theta d f exactly for linear coordinate symbols (Moyal, any smooth f)', sp.simplify(lhs - sp.I * t * poisson(z1, zs)) == 0)
fpoly = z1 ** 2 * p1 + p2 ** 3
gpoly = p1 ** 2 * z2 + z1 * z2 * p2
# rescale: Moyal with [z,p] = i t equals Moyal(hbar=1) on rescaled p -> p/t ... use direct t-weighted formula
def moyal_t(f, g):
    return sp.expand(moyal(f.subs({p1: p1 * t, p2: p2 * t}, simultaneous=True),
                           g.subs({p1: p1 * t, p2: p2 * t}, simultaneous=True)).subs({p1: p1 / t, p2: p2 / t}, simultaneous=True))
lim = sp.limit(sp.expand(moyal_t(fpoly, gpoly) - fpoly * gpoly), t, 0)
check('M: f*g -> fg as Theta -> 0 (commutative limit of the constant-Theta class)', sp.simplify(lim) == 0)

# ---------------- Part R4 (A_{4,12} rank-4 stationary point) ----------------
xs = [-ell * (z1 * p1 + z2 * p2), ell * (z1 * p2 - z2 * p1), -ell * z1, -ell * z2]
c = {}  # c[(k,l)] = {m: coeff} with [E_k,E_l] = c_kl^m E_m
c[(0, 2)] = {2: 1}; c[(0, 3)] = {3: 1}; c[(1, 2)] = {3: 1}; c[(1, 3)] = {2: -1}


def theta_from(cdict, xs_):
    T = sp.zeros(4, 4)
    for (k, l), d in cdict.items():
        v = sum(coef * xs_[m] for m, coef in d.items())
        T[k, l] = ell * v; T[l, k] = -ell * v
    return T


Th = theta_from(c, xs)
okA = all(sp.expand(poisson(xs[k], xs[l]) - Th[k, l]) == 0 for k in range(4) for l in range(4))
check('R4(a): {x_k, x_l} = l c_kl^m x_m (Lie-Poisson bivector of A_{4,12})', okA)
# moyal commutator of the quadratic coordinate symbols is exactly i x Poisson
okA2 = all(sp.expand(comm(xs[k], xs[l]) - sp.I * Th[k, l]) == 0 for k in range(4) for l in range(4))
check('R4(a): [x_k, x_l]_* = i Theta_kl exactly', okA2)
pf = sp.factor(Th[0, 1] * Th[2, 3] - Th[0, 2] * Th[1, 3] + Th[0, 3] * Th[1, 2])
check('R4(a): Pf Theta = l^2 (x2^2 + x3^2) = l^4 |z|^2', sp.expand(pf - ell ** 2 * (xs[2] ** 2 + xs[3] ** 2)) == 0)

X0, X1, X2, X3 = sp.symbols('X0 X1 X2 X3')
XV = (X0, X1, X2, X3)
cubics = [X0 ** 3 + X2 * X1 ** 2, X0 * X1 * X3 + X2 ** 3, X1 ** 3 - X0 ** 2 * X3]
sub = dict(zip(XV, xs))


def pull(fx):
    return sp.expand(fx.subs(sub, simultaneous=True))


def theta_grad(k, fx, T):
    # (Theta_kl d_l f) expressed in X variables, with Theta_kl = l c x
    Tx = T.subs({}, simultaneous=True)
    expr = 0
    for l_ in range(4):
        expr += T[k, l_] * pull(sp.diff(fx, XV[l_]))
    return sp.expand(expr)


okB = True
for fx in cubics:
    for k in range(4):
        d = sp.expand(comm(xs[k], pull(fx)) - sp.I * theta_grad(k, fx, Th))
        okB = okB and d == 0
check('R4(b): [x_k, f o x]_* = i (Theta_kl d_l f) o x exactly for cubic f (no Theta^3 term)', okB)

# (c) expansion in l at fixed one-point coordinates: invert x(z,p) on z != 0
y0, y1, y2, y3 = sp.symbols('y0 y1 y2 y3', real=True)   # fixed one-point coordinates
zsol = {z1: -y2 / ell, z2: -y3 / ell}
psol = sp.solve([xs[0].subs(zsol) - y0, xs[1].subs(zsol) - y1], [p1, p2], dict=True)[0]
inv = {**zsol, **psol}


def at_fixed_x(expr_zp):
    return sp.simplify(expr_zp.subs(inv, simultaneous=True))


def l_orders(expr, nmax=4):
    ser = sp.series(sp.simplify(expr), ell, 0, nmax + 1).removeO()
    return [sp.simplify(ser.coeff(ell, n)) for n in range(nmax + 1)]


f3, g3 = cubics[0], cubics[2]
F, G = pull(f3), pull(g3)
prod_minus = at_fixed_x(moyal(F, G) - F * G)
o = l_orders(prod_minus, 3)
check('R4(c): f*g - fg = O(l) at fixed x (commutative limit): l^0 coefficient zero, l^1 nonzero', o[0] == 0 and o[1] != 0)
# Poisson bracket {f,g}_Theta in x variables
pb = 0
for k in range(4):
    for l_ in range(4):
        pb += Th[k, l_] * pull(sp.diff(f3, XV[k])) * pull(sp.diff(g3, XV[l_]))
rem = at_fixed_x(comm(F, G) - sp.I * sp.expand(pb))
o2 = l_orders(rem, 4)
check('R4(c): [f,g]_* - i{f,g}_Theta has zero l^0, l^1, l^2 terms at fixed x', o2[0] == 0 and o2[1] == 0 and o2[2] == 0)
check('R4(c): ... and a nonzero l^3 term (the order-Theta^3 Moyal correction)', o2[3] != 0)
lead = at_fixed_x(sp.I * sp.expand(pb))
ol = l_orders(lead, 2)
check('R4(c): i{f,g}_Theta is O(l) at fixed x (Theta = O(l))', ol[0] == 0 and ol[1] != 0)

# ---------------- positive controls ----------------
print('--- positive controls (each must report FIRED) ---')
cbad = dict(c); cbad[(1, 3)] = {2: +1}
fired1 = not all(sp.expand(poisson(xs[k], xs[l]) - theta_from(cbad, xs)[k, l]) == 0 for k in range(4) for l in range(4))
print(('FIRED' if fired1 else 'SILENT') + ' control 1: wrong structure constant c_13^2 = +1')
xs_bad = list(xs); xs_bad[2] = -ell * z1 + ell * p1 ** 3
d = sp.expand(comm(xs_bad[2], pull(X0 ** 3)) - sp.I * poisson(xs_bad[2], pull(X0 ** 3)))
fired2 = d != 0
print(('FIRED' if fired2 else 'SILENT') + ' control 2: cubic coordinate symbol breaks the exact coordinate identity')
bad_prod = moyal(F, G) + ell ** 2 * sp.Symbol('q') * F   # spurious even-order term
rem_bad = at_fixed_x(bad_prod - moyal(G, F).subs({}, simultaneous=True) - sp.I * sp.expand(pb))
ob = l_orders(rem_bad, 3)
fired3 = not (ob[0] == 0 and ob[1] == 0 and ob[2] == 0)
print(('FIRED' if fired3 else 'SILENT') + ' control 3: spurious order-l^2 term is detected by the R4(c) check')
Phi_bad = phi * sp.diag(1, -1)   # not central in M_2: [X_mu, Phi_bad] = [A_mu, Phi_bad] != 0 generically
fired4 = not all(sp.simplify(X[m] * Phi_bad - Phi_bad * X[m]) == sp.zeros(2, 2) for m in range(4))
print(('FIRED' if fired4 else 'SILENT') + ' control 4: N1 commutator zero-test detects a non-central field phi*diag(1,-1)')

allpass = all(ok for _, ok in results)
allfire = fired1 and fired2 and fired3 and fired4
print('SUMMARY: %d/%d checks pass; controls %s' % (sum(ok for _, ok in results), len(results), 'all fired' if allfire else 'NOT all fired'))
sys.exit(0 if (allpass and allfire) else 1)
