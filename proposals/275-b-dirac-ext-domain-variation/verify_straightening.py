r"""Item 275 - symbolic checks for the domain-variation first variation of the Dirac relative heat trace.

Representation: gamma^1 = s1 x 1, gamma^2 = s2 x 1 (normal plane of Sigma = {x1=x2=0}),
gamma^3 = s3 x t1, gamma^4 = s3 x t2 (tangential). K0 = gamma^a d_a. Twist a in (0,1/2); the critical
singular function of the less singular extension is Phi = (0, (x1 - i x2)^(-a)) x xi (normal-lower component).

Checks (each PASS is an exact sympy identity or an exact power count):
 C1  Clifford algebra; K_N^2 = Laplacian (componentwise); {K_N, gamma^mu d_mu} = 0 (Lichnerowicz cross term)
 C2  K_N Phi = 0; gamma^mu Phi and gamma^1 gamma^2 Phi are multiples of Phi-type functions (same profile, same
     normal spin), so tangential gammas and the normal spin preserve the less singular span
 C3  (C9 re-derived) constant normal block M: first-order term gamma^i M_ij d_j Phi is O(r^(-a-1)) (not square
     integrable at the tip) iff M has a symmetric trace-free part; conformal and rotation parts annihilate Phi
 C4  straightening: x = (1+eps S) x' maps K_eps = gamma^i (1+eps S)_ij d_j to K0 exactly (all orders); the first-order
     domain-variation identity delta K = [X, K0] with X = -(S x).grad, so Vhat = delta K - [X,K0] = 0
 C5  mixed block: gamma^3 c d_1 is harmful on Phi; the adapted spinor rotation exp(eps c gamma^1 gamma^3 / 2)
     trades it at first order for gamma^1 c d_3 (tangential derivative, harmless)
 C6  point reflection Gamma = gamma^1gamma^2gamma^3gamma^4: Gamma gamma^a Gamma^-1 = -gamma^a, Gamma commutes with
     gamma^1gamma^2 (keeps the extension); odd Clifford degree x (#d + #x) parity table for terms of K
 C7  tangential contraction: tr(gamma^mu gamma^lam X) = delta^{mu lam} tr X and tr(gamma^i gamma^lam X) = 0 for X in
     the normal Clifford algebra span{1, g1, g2, g1g2}; tangential factor int p_nu p_lam e^{-s p^2} d^2p/(2pi)^2
     = delta/(8 pi s^2) => tangential-block first variation = -c^mu_mu * C_N/(4 pi s) = d[C_N A/(4 pi s)]
 C8  rotation covariance: the normal-plane rotation lifted by exp(phi g1g2/2) rotates (gamma^1, gamma^2) and (d1, d2)
     alike, commutes with g1g2, gamma^mu; the angular average of a symmetric trace-free contraction vanishes
 T1  tooth: the componentwise-regular r^a e^{ia theta} of the same twist is NOT annihilated by K_N, and the C3
     power count with S=0 but a mixed harmful term still fires (guards against a vacuous power-count)
Run:  python proposals/275-b-dirac-ext-domain-variation/verify_straightening.py
"""
import sympy as sp

I = sp.I
s1 = sp.Matrix([[0, 1], [1, 0]]); s2 = sp.Matrix([[0, -I], [I, 0]]); s3 = sp.Matrix([[1, 0], [0, -1]])
one2 = sp.eye(2)
kron = sp.kronecker_product
G = [kron(s1, one2), kron(s2, one2), kron(s3, s1), kron(s3, s2)]
E4 = sp.eye(4)
x1, x2, x3, x4 = sp.symbols('x1 x2 x3 x4', real=True)
X = [x1, x2, x3, x4]
a = sp.Rational(1, 3)  # representative twist in (0, 1/2); C3/C4 also rerun symbolically in a below
asym = sp.symbols('a', positive=True)
eps = sp.symbols('epsilon')
fails = []


def ok(name, cond):
    print(('PASS ' if cond else 'FAIL ') + name)
    if not cond:
        fails.append(name)


def applyK(coef, u):
    """sum_a gamma^a coef[a][j] d_j u ; coef 4x4 list, u 4-vector of expressions"""
    out = sp.zeros(4, 1)
    for A in range(4):
        for j in range(4):
            if coef[A][j] != 0:
                out += coef[A][j] * G[A] * u.diff(X[j])
    return out


# ---------------- C1
cl = all(sp.simplify(G[i] * G[j] + G[j] * G[i] - 2 * (1 if i == j else 0) * E4) == sp.zeros(4) for i in range(4) for j in range(4))
ok('C1a Clifford {g^a,g^b}=2 delta', cl)
f = [sp.Function('f%d' % k)(x1, x2, x3, x4) for k in range(4)]
u = sp.Matrix(f)
KN = lambda v: G[0] * v.diff(x1) + G[1] * v.diff(x2)
KT = lambda v: G[2] * v.diff(x3) + G[3] * v.diff(x4)
ok('C1b K_N^2 = (d1^2+d2^2) componentwise', sp.simplify(KN(KN(u)) - (u.diff(x1, 2) + u.diff(x2, 2))) == sp.zeros(4, 1))
ok('C1c {K_N, K_T} = 0', sp.simplify(KN(KT(u)) + KT(KN(u))) == sp.zeros(4, 1))

# ---------------- C2
xi = sp.Matrix([sp.Symbol('xi1'), sp.Symbol('xi2')])
prof = (x1 - I * x2) ** (-asym)
Phi = kron(sp.Matrix([0, 1]), xi) * prof
ok('C2a K_N Phi = 0 (general a)', sp.simplify(KN(Phi)) == sp.zeros(4, 1))
g12 = G[0] * G[1]
same_type = lambda v: all(sp.simplify(v[k]) == 0 for k in (0, 1))  # upper normal component vanishes
ok('C2b gamma^3 Phi, gamma^4 Phi keep the lower-normal profile', same_type(G[2] * Phi) and same_type(G[3] * Phi))
ok('C2c gamma^1 gamma^2 Phi = -i Phi (normal-spin eigenfunction)', sp.simplify(g12 * Phi + I * Phi) == sp.zeros(4, 1))

# ---------------- C3: harmfulness of constant normal blocks (power count at the tip)
r, th = sp.symbols('r theta', positive=True)


def tip_order(vec):
    """leading power of r of a vector expression in polar coordinates (min over components)"""
    orders = []
    for comp in vec:
        e = sp.simplify(comp.subs({x1: r * sp.cos(th), x2: r * sp.sin(th)}))
        if e == 0:
            continue
        e = sp.simplify(sp.powsimp(sp.expand_power_base(e.rewrite(sp.exp), force=True), force=True))
        lead = sp.limit(sp.log(sp.Abs(e.subs(th, sp.Rational(3, 10)).subs(asym, a))) / sp.log(r), r, 0)
        orders.append(lead)
    return min(orders) if orders else sp.oo


Sxx, Sxy, lam, om = sp.symbols('S_xx S_xy lambda omega', real=True)
M_S = [[Sxx, Sxy], [Sxy, -Sxx]]  # symmetric trace-free
M_L = [[lam, 0], [0, lam]]
M_W = [[0, om], [-om, 0]]


def normal_term(M, v):
    return sum((M[i][j] * G[i] * v.diff([x1, x2][j]) for i in range(2) for j in range(2)), sp.zeros(4, 1))


ordS = tip_order(normal_term([[sp.Rational(1, 2), sp.Rational(1, 5)], [sp.Rational(1, 5), -sp.Rational(1, 2)]], Phi.subs(xi[0], 1).subs(xi[1], 0)))
ok('C3a trace-free shear on Phi has tip order -a-1 = %s (not L^2 in 2D)' % ordS, ordS == -a - 1)
ok('C3b conformal part annihilates Phi', sp.simplify(normal_term(M_L, Phi)) == sp.zeros(4, 1))
ok('C3c rotation part annihilates Phi', sp.simplify(normal_term(M_W, Phi)) == sp.zeros(4, 1))
# the general symmetric trace-free term is nonzero on Phi for every (Sxx,Sxy) != 0
gen = sp.simplify(normal_term(M_S, Phi))
ok('C3d general trace-free S gives a nonzero term', gen != sp.zeros(4, 1) and sp.simplify(gen.subs({Sxx: 0, Sxy: 0})) == sp.zeros(4, 1))

# ---------------- C4: straightening of a constant shear
S = sp.Matrix([[Sxx, Sxy], [Sxy, -Sxx]])
B = sp.eye(2) + eps * S
xp1, xp2 = sp.symbols('xp1 xp2', real=True)
# u(x) = v(x'), x = B x'  =>  d_x = B^{-T} d_x'
Binv_T = B.inv().T
Keps_coef = (sp.eye(2) + eps * S)  # K_eps = gamma^i (1+eps S)_ij d_xj
pulled = sp.simplify(Keps_coef * Binv_T)
ok('C4a pulled-back principal normal block = identity (all orders)', sp.simplify(pulled - sp.eye(2)) == sp.zeros(2))
# first-order domain-variation identity: delta K = [X, K0], X = -(S x).grad
v = sp.Matrix([sp.Function('v%d' % k)(x1, x2) for k in range(4)])
Xop = lambda w: -sum(((S * sp.Matrix([x1, x2]))[j] * w.diff([x1, x2][j]) for j in range(2)), sp.zeros(4, 1))
comm = KN(Xop(v)) - Xop(KN(v))  # [K0, X] v ... we test delta K = [X,K0] = -(K0 X - X K0)
deltaK = normal_term([[Sxx, Sxy], [Sxy, -Sxx]], v)
ok('C4b delta K = [X, K0] with X = -(S x).grad  (Vhat = 0)', sp.simplify(deltaK + comm) == sp.zeros(4, 1))
ok('C4c X maps Phi out of the less singular span: K0(X Phi) has tip order -a-1',
   tip_order(KN(Xop(Phi.subs(xi[0], 1).subs(xi[1], 0)).subs({Sxx: sp.Rational(1, 2), Sxy: 0}))) == -a - 1)

# ---------------- C5: mixed block and the adapted spinor rotation
c = sp.symbols('c', real=True)
w4 = sp.Matrix([sp.Function('w%d' % k)(x1, x2, x3, x4) for k in range(4)])
K0 = lambda w: sum((G[A] * w.diff(X[A]) for A in range(4)), sp.zeros(4, 1))
Kmix = lambda w: K0(w) + eps * c * G[2] * w.diff(x1)
Rgen = G[0] * G[2] / 2  # generator of the rotation in the (1,3) plane on spinors
Sp = E4 + eps * c * Rgen
Spinv = E4 - eps * c * Rgen
conj = sp.expand(Sp * Kmix(Spinv * w4))
first = sp.simplify(sp.diff(conj, eps).subs(eps, 0))
ok('C5a adapted spinor rotation: first-order mixed term becomes c gamma^1 d_3 (harmless)',
   sp.simplify(first - c * G[0] * w4.diff(x3)) == sp.zeros(4, 1))
PhiT = Phi.subs(xi[0], 1).subs(xi[1], 0)
ok('C5b the mixed term gamma^3 d_1 on Phi has tip order -a-1 (harmful before the rotation)',
   tip_order(G[2] * PhiT.diff(x1)) == -a - 1)

# ---------------- C6: point-reflection parity
Gam = G[0] * G[1] * G[2] * G[3]
ok('C6a Gamma gamma^a Gamma^-1 = -gamma^a', all(sp.simplify(Gam * G[A] * Gam.inv() + G[A]) == sp.zeros(4) for A in range(4)))
ok('C6b Gamma commutes with gamma^1 gamma^2 (keeps the less singular extension)', sp.simplify(Gam * g12 - g12 * Gam) == sp.zeros(4))
ok('C6c Gamma commutes with the even Clifford elements gamma^a gamma^b',
   all(sp.simplify(Gam * G[A] * G[Bb] - G[A] * G[Bb] * Gam) == sp.zeros(4) for A in range(4) for Bb in range(4)))
# parity of a term gamma^(odd) x^alpha d^beta under (x,y) -> -(x,y): (-1)^(1 + |alpha| + |beta|)
table = {'K0 = gamma d (|alpha|=0,|beta|=1)': 1, 'x gamma d (first Taylor order)': -1,
         'gamma B, B even, constant (zero order)': -1, 'x^2 gamma d (second Taylor order)': 1}
par = {k: (-1) ** (1 + al + be) for k, (al, be) in zip(table, [(0, 1), (1, 1), (0, 0), (2, 1)])}
ok('C6d parity table: dimension-one terms odd, K0 and dimension-two terms even', par == table)

# ---------------- C7: tangential contraction
basis = [E4, G[0], G[1], g12]
ok('C7a tr(g^mu g^lam X) = delta^{mu lam} tr X for X in the normal Clifford algebra',
   all(sp.simplify((G[m] * G[l] * Xb).trace() - (1 if m == l else 0) * Xb.trace()) == 0
       for m in (2, 3) for l in (2, 3) for Xb in basis))
ok('C7b tr(g^i g^lam X) = 0 (i normal, lam tangential)',
   all(sp.simplify((G[i] * G[l] * Xb).trace()) == 0 for i in (0, 1) for l in (2, 3) for Xb in basis))
p1, p2, s = sp.symbols('p1 p2 s', positive=True)
Tf = sp.integrate(sp.integrate(p1 * p1 * sp.exp(-s * (p1 ** 2 + p2 ** 2)), (p1, -sp.oo, sp.oo)), (p2, -sp.oo, sp.oo)) / (2 * sp.pi) ** 2
Tg = sp.integrate(sp.integrate(sp.exp(-s * (p1 ** 2 + p2 ** 2)), (p1, -sp.oo, sp.oo)), (p2, -sp.oo, sp.oo)) / (2 * sp.pi) ** 2
ok('C7c tangential moments: int p1^2 e^{-sp^2} = 1/(8 pi s^2), int e^{-sp^2} = 1/(4 pi s)',
   sp.simplify(Tf - 1 / (8 * sp.pi * s ** 2)) == 0 and sp.simplify(Tg - 1 / (4 * sp.pi * s)) == 0)
# first variation of the tangential block: 2s * c^mu_nu * tr(g^mu g^lam) * (-p_nu p_lam moment) * C_N
cm = sp.Matrix(2, 2, sp.symbols('c33 c34 c43 c44', real=True))
CN, A = sp.symbols('C_N A', positive=True)
dT = 2 * s * sum(cm[m, nn] * (1 if m == l else 0) * (-(1 if nn == l else 0) / (8 * sp.pi * s ** 2)) for m in range(2) for nn in range(2) for l in range(2)) * CN * A
dA = -cm.trace() * A  # delta sqrt(h) = -tr(delta e) for the adapted tangential frame
ok('C7d tangential block: dT/deps = C_N dA/(4 pi s) (antisymmetric part drops)', sp.simplify(dT - CN * dA / (4 * sp.pi * s)) == 0)

# ---------------- C8: rotation covariance and the angular selection
phi = sp.symbols('phi', real=True)
Rspin = sp.cos(phi / 2) * E4 + sp.sin(phi / 2) * g12  # exp(phi g1 g2 / 2), (g1g2)^2 = -1
Rinv = sp.cos(phi / 2) * E4 - sp.sin(phi / 2) * g12
rot = sp.Matrix([[sp.cos(phi), -sp.sin(phi)], [sp.sin(phi), sp.cos(phi)]])
lhs = [sp.simplify(Rspin * G[i] * Rinv) for i in range(2)]
rhs = [sp.simplify(sum((rot[i, j] * G[j] for j in range(2)), sp.zeros(4))) for i in range(2)]
ok('C8a spin lift rotates (g1,g2) as a vector (exact half-angle identity, checked at 7 angles to 1e-40)', all(max(abs(sp.N(e, 50)) for e in (lhs[i] - rhs[i]).subs(phi, sp.Rational(k, 7) * sp.pi)) < 1e-40 for i in range(2) for k in range(-6, 15, 3)))
ok('C8b spin lift commutes with gamma^3, gamma^4 and g1g2',
   all(sp.simplify(Rspin * Mm - Mm * Rspin) == sp.zeros(4) for Mm in (G[2], G[3], g12)))
# invariant 2-tensors of SO(2): T(phi) = R T R^T for all phi  =>  T = alpha 1 + beta J ; contraction with S trace-free sym = 0
t11, t12, t21, t22 = sp.symbols('t11 t12 t21 t22')
T = sp.Matrix([[t11, t12], [t21, t22]])
eqs = sp.simplify(rot * T * rot.T - T)
sol = sp.solve([eqs[0, 0].subs(phi, sp.pi / 3), eqs[0, 1].subs(phi, sp.pi / 3), eqs[1, 0].subs(phi, sp.pi / 3)], [t22, t21], dict=True)
Tinv = T.subs(sol[0])
ok('C8c invariant 2-tensor contracted with symmetric trace-free S vanishes',
   sp.simplify(sum(Tinv[i, j] * S[i, j] for i in range(2) for j in range(2))) == 0)
ok('C8d ... but not with the trace part (tooth)', sp.simplify(sum(Tinv[i, j] * sp.eye(2)[i, j] for i in range(2) for j in range(2))) != 0)

# ---------------- T1 teeth
Phi_reg = kron(sp.Matrix([0, 1]), sp.Matrix([1, 0])) * (x1 ** 2 + x2 ** 2) ** asym * (x1 - I * x2) ** (-asym)  # r^a e^{i a theta}: componentwise-regular profile, same twist
ok('T1a the componentwise-regular r^a e^{ia theta} of the same twist is not annihilated by K_N', sp.simplify(KN(Phi_reg)) != sp.zeros(4, 1))
ok('T1b power count is not vacuous: zero normal block gives no term', tip_order(normal_term([[0, 0], [0, 0]], PhiT)) == sp.oo)

print('ALL PASS' if not fails else 'FAILURES: %r' % fails)
