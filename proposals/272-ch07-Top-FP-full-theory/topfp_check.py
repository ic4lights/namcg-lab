"""Item 272 verification pack (run from the repo root):

    python proposals/272-ch07-Top-FP-full-theory/topfp_check.py [seed]

Checks, each with a positive control (CTRL-FIRED) where a control is meaningful:
 C1  Euler-Lagrange expression of the full Fierz-Pauli action, delta S / delta h^{mu nu}, evaluated at a
     traceless h = T, equals E[T] - m^2 T (component-wise, polynomial fields; symmetric-field factor 2 handled).
 C2  Background-metric reading of eq:T-def: the covariantised full FP Lagrangian density sqrt(-g) L(g,T,nabla T),
     with T_{mu nu} held fixed, is homogeneous of degree 2 in T at every order in the metric perturbation;
     hence the first-order (in T) metric stress about T = 0 vanishes. Control: adding a linear source term
     sqrt(-g) J g^{mu nu} T_{mu nu} produces a degree-1 piece.
 C3  Reading through h = cT: -2 dS/dg^{mu nu} with g^{mu nu} = eta - h + O(h^2) equals +2 dS/dh^{mu nu}
     = (2/c)(E - m^2 T)  (lambda = 2/c), and with G1[cT] = -(c/2) E[T] (Fourier symbol check),
     massless FP action = (1/64 pi G_T) int h E h with G_T = c^2/32 pi.
 C4  F8: G1 = 8 pi G_A T^op with T^op = -G1/(8 pi G_T) (eq:T-def sign) requires G_T = -G_A;
     with the source sign T^op = +G1/(8 pi G_T) it requires G_T = G_A. lambda = -2/c <-> source sign.
 C5  Superpotential: every parity-even Sigma_{rho mu nu} linear in dT (constant coeffs, traceless T),
     antisymmetric in (rho,mu) with symmetric divergence has divergence a * E[T]  (Fourier).
     Control: dropping the symmetric-divergence condition leaves a non-E piece.
 C6  The superpotential term is not an edge term for the diamond's conformal Killing field: xi vanishes on
     the edge (edge term of xi.Sigma is zero) but int_ball xi^0 E_00 != 0 for a sample traceless T.
"""
import random
import sys
import itertools as it
import sympy as sp

seed = int(sys.argv[1]) if len(sys.argv) > 1 else 272
random.seed(seed)
print('seed', seed)
X = sp.symbols('t x y z')
eta = sp.diag(-1, 1, 1, 1)
m2, c = sp.symbols('m2 c', nonzero=True)
R = lambda: sp.Rational(random.randint(-9, 9), random.randint(1, 5))
FAILS = []


def report(name, ok):
    print(('PASS ' if ok else 'FAIL ') + name)
    if not ok:
        FAILS.append(name)


def ctrl(name, fired):
    print(('CTRL-FIRED ' if fired else 'CTRL-DEAD ') + name)
    if not fired:
        FAILS.append('ctrl:' + name)


def randpoly(deg=3):
    mons = [m for d in range(deg + 1) for m in it.combinations_with_replacement(X, d)]
    return sum(R() * sp.Mul(*m) for m in random.sample(mons, 6))


def rand_sym(traceless=True):
    M = sp.zeros(4, 4)
    for a in range(4):
        for b in range(a, 4):
            M[a, b] = M[b, a] = randpoly()
    if traceless:  # eta^{ab} M_ab = -M00 + M11 + M22 + M33 = 0
        M[0, 0] = M[1, 1] + M[2, 2] + M[3, 3]
    return M


d = lambda f, a: sp.diff(f, X[a])
up = lambda M: eta * M * eta  # raise both indices with eta (eta^-1 = eta)


def Eop(T):
    Tu = up(T)
    divT = [sum(eta[r, r] * d(T[r, n], r) for r in range(4)) for n in range(4)]  # d^rho T_{rho n}
    ddT = sum(d(d(Tu[r, s], r), s) for r in range(4) for s in range(4))
    box = lambda f: sum(eta[a, a] * d(d(f, a), a) for a in range(4))
    return sp.Matrix(4, 4, lambda a, b: box(T[a, b]) - d(divT[b], a) - d(divT[a], b) + eta[a, b] * ddT)


# ---------------- C1: EL of full FP at traceless h
hs = {(a, b): sp.Function('h%d%d' % (a, b))(*X) for a in range(4) for b in range(a, 4)}
H = sp.Matrix(4, 4, lambda a, b: hs[(min(a, b), max(a, b))])
Hu = up(H)
trh = sum(eta[a, a] * H[a, a] for a in range(4))
Lfp = 0
for r in range(4):
    for a in range(4):
        for b in range(4):
            Lfp += -sp.Rational(1, 2) * eta[r, r] * d(H[a, b], r) * d(Hu[a, b], r)
divu = [sum(d(Hu[r, n], r) for r in range(4)) for n in range(4)]   # d_rho h^{rho n}
divd = [eta[n, n] * divu[n] for n in range(4)]                     # lower n
Lfp += sum(divu[n] * divd[n] for n in range(4))                    # d^rho h_{rho mu} d_sigma h^{sigma mu}
Lfp += -sum(divu[n] * d(trh, n) for n in range(4))                 # - d_mu h^{mu nu} d_nu h
Lfp += sp.Rational(1, 2) * sum(eta[r, r] * d(trh, r) ** 2 for r in range(4))
Lfp += -sp.Rational(1, 2) * m2 * (sum(H[a, b] * Hu[a, b] for a in range(4) for b in range(4)) - trh ** 2)


def EL(L, f):
    out = sp.diff(L, f)
    for r in range(4):
        out -= sp.diff(sp.diff(L, sp.Derivative(f, X[r])), X[r])
    return out


T = rand_sym(True)
sub = {hs[k]: T[k] for k in hs}
ELs = {}
for (a, b), f in hs.items():
    e = EL(Lfp, f)
    e = e.subs(sub).doit()
    ELs[(a, b)] = sp.expand(e / (1 if a == b else 2))   # dS/dh_{ab} for symmetric field
ELd = sp.Matrix(4, 4, lambda a, b: ELs[(min(a, b), max(a, b))])
# ELd is dS/dh_{ab} (lower-index field) = (dS/dh^{ab}) with indices lowered: X^{ab}; compare as X_{ab} = eta X^{..} eta
ELdown = up(ELd)  # lower both indices (eta self-inverse)
target = Eop(T) - m2 * T
report('C1 EL[full FP]|_{h=T traceless} = E[T] - m^2 T', all(sp.expand(ELdown[i, j] - target[i, j]) == 0
                                                          for i in range(4) for j in range(4)))
Tbad = T.copy(); Tbad[0, 0] += X[1] ** 2   # traceful control: trace terms no longer drop
subb = {hs[k]: Tbad[k] for k in hs}
diffb = sp.expand(up(sp.Matrix(4, 4, lambda a, b: (EL(Lfp, hs[(min(a, b), max(a, b))]).subs(subb).doit()
                                                    / (1 if a == b else 2))))[0, 0] - (Eop(Tbad) - m2 * Tbad)[0, 0])
ctrl('C1 traceful h breaks EL = E - m^2 h', diffb != 0)

# ---------------- C2: background reading, homogeneity in T of the covariantised density
eps, s, J = sp.symbols('epsilon s J')
k = sp.Matrix(4, 4, lambda a, b: 0)
for a in range(4):
    for b in range(a, 4):
        k[a, b] = k[b, a] = sum(R() * v for v in X) + R() * X[1] * X[3]
g = eta + eps * k
ginv = (eta - eps * eta * k * eta)   # to O(eps)
x0 = {X[0]: R(), X[1]: R(), X[2]: R(), X[3]: R()}
Tf = rand_sym(True) * s
Gam = [[[sum(ginv[a, l] * (d(g[l, b], cc) + d(g[l, cc], b) - d(g[b, cc], l)) for l in range(4)) / 2
         for cc in range(4)] for b in range(4)] for a in range(4)]
# nabla_r T_{ab}
nT = [[[d(Tf[a, b], r) - sum(Gam[l][r][a] * Tf[l, b] + Gam[l][r][b] * Tf[a, l] for l in range(4))
        for b in range(4)] for a in range(4)] for r in range(4)]
tr = sum(ginv[a, b] * Tf[a, b] for a in range(4) for b in range(4))
ntr = [sum(ginv[a, b] * nT[r][a][b] for a in range(4) for b in range(4)) for r in range(4)]   # nabla_r (g^{ab}T_ab)
divT = [sum(ginv[r, a] * nT[r][a][b] for r in range(4) for a in range(4)) for b in range(4)]  # nabla^a T_{ab}


def cut(e):  # keep through O(eps), evaluate at x0
    e = sp.expand(e.subs(x0))
    return e.coeff(eps, 0) + eps * e.coeff(eps, 1)


L2 = 0
nTx = [[[cut(nT[r][a][b]) for b in range(4)] for a in range(4)] for r in range(4)]
gix = ginv.applyfunc(cut)
divx = [cut(v) for v in divT]
ntrx = [cut(v) for v in ntr]
trx = cut(tr)
Tx = Tf.applyfunc(lambda e: e.subs(x0))
for r, r2, a, a2, b, b2 in it.product(range(4), repeat=6):
    if gix[r, r2] == 0 or gix[a, a2] == 0 or gix[b, b2] == 0:
        continue
    L2 += -sp.Rational(1, 2) * gix[r, r2] * gix[a, a2] * gix[b, b2] * nTx[r][a][b] * nTx[r2][a2][b2]
L2 += sum(gix[a, b] * divx[a] * divx[b] for a in range(4) for b in range(4))
L2 += -sum(gix[a, b] * divx[a] * ntrx[b] for a in range(4) for b in range(4))
L2 += sp.Rational(1, 2) * sum(gix[a, b] * ntrx[a] * ntrx[b] for a in range(4) for b in range(4))
L2 += -sp.Rational(1, 2) * m2 * (sum(gix[a, a2] * gix[b, b2] * Tx[a, b] * Tx[a2, b2]
                                     for a, a2, b, b2 in it.product(range(4), repeat=4)) - trx ** 2)
sqrtg = 1 + eps * sum(eta[a, a] * k[a, a] for a in range(4)).subs(x0) / 2
dens = sp.expand(sqrtg * L2)
first = sp.expand(dens.coeff(eps, 1))
P = sp.Poly(first, s)
report('C2 O(eps) metric response of covariantised FP is degree-2 homogeneous in T (no linear piece)',
       P.degree() == 2 and P.coeff_monomial(s) == 0 and P.coeff_monomial(1) == 0 and first != 0)
src = sp.expand(sqrtg * J * sum(gix[a, b] * Tx[a, b] for a in range(4) for b in range(4)))
Pc = sp.Poly(sp.expand((dens + src).coeff(eps, 1)), s)
ctrl('C2 linear source term gives a degree-1 metric response', Pc.coeff_monomial(s) != 0)

# ---------------- C3/C4: reading through h = cT; Fourier symbols
kv = sp.symbols('k0:4')
kl = [eta[a, a] * kv[a] for a in range(4)]   # k_mu
ksq = sum(kl[a] * kv[a] for a in range(4))
A = sp.Matrix(4, 4, lambda a, b: sp.Symbol('A%d%d' % (min(a, b), max(a, b))))
A = A.subs(A[0, 0], A[1, 1] + A[2, 2] + A[3, 3])  # traceless, lower indices
kA = [sum(kv[r] * A[r, n] for r in range(4)) for n in range(4)]   # k^rho A_{rho n}
kkA = sum(kv[r] * kA[r] for r in range(4))
# d -> i k: E symbol on A e^{ikx}:  -k^2 A + k_m kA_n + k_n kA_m - eta kkA
Esym = sp.Matrix(4, 4, lambda a, b: -ksq * A[a, b] + kl[a] * kA[b] + kl[b] * kA[a] - eta[a, b] * kkA)
# linearised Einstein tensor of h = c A e^{ikx} (traceful formula, trace = 0 here)
hS = c * A
khS = [sum(kv[r] * hS[r, n] for r in range(4)) for n in range(4)]
kkh = sum(kv[r] * khS[r] for r in range(4))
Ric = sp.Matrix(4, 4, lambda a, b: sp.Rational(1, 2) * (-kl[a] * khS[b] - kl[b] * khS[a] + ksq * hS[a, b]))
# R1_{ab} = 1/2(d_r d_a h^r_b + d_r d_b h^r_a - box h_ab - d_a d_b h); d->ik, trace h = 0
Rs = sum(eta[a, a] * Ric[a, a] for a in range(4))
G1 = Ric - sp.Rational(1, 2) * eta * Rs
report('C3 G1[cT] = -(c/2) E[T] (Fourier symbol)',
       all(sp.expand(G1[a, b] + c / 2 * Esym[a, b]) == 0 for a in range(4) for b in range(4)))
ctrl('C3 sign control +(c/2) fails', any(sp.expand(G1[a, b] - c / 2 * Esym[a, b]) != 0
                                         for a in range(4) for b in range(4)))
GT, GA, lam = sp.symbols('G_T G_A lambda')
# Massless FP = 1/2 int T E T = 1/(2c^2) int h E h ; EH^(2) = 1/(64 pi G) int h E h (traceless)
sol = sp.solve(sp.Eq(1 / (2 * c ** 2), 1 / (64 * sp.pi * GT)), GT)
report('C3 G_T = c^2/(32 pi)', sol == [c ** 2 / (32 * sp.pi)])
# eq:T-def through h: T^op = -2 dS/dg^{ab} = +2 dS/dh^{ab} = (2/c) dS/dT = (2/c)(E - m^2 T)
lam_Tdef = sp.Rational(2) / c
report('C3 lambda(eq:T-def via h=cT) = 2/c and (2/c) E[T] = -G1[h]/(8 pi G_T)',
       all(sp.simplify(lam_Tdef * Esym[a, b] + G1[a, b] / (8 * sp.pi * c ** 2 / (32 * sp.pi))) == 0
           for a in range(4) for b in range(4)))
# C4: G1 = 8 pi G_A T^op
sT = sp.solve(sp.Eq(1, 8 * sp.pi * GA * (-1 / (8 * sp.pi * GT))), GT)
sS = sp.solve(sp.Eq(1, 8 * sp.pi * GA * (+1 / (8 * sp.pi * GT))), GT)
report('C4 eq:T-def sign: G_T = -G_A', sT == [-GA])
report('C4 source sign: G_T = +G_A', sS == [GA])
G_eff = sp.Symbol('G_eff', positive=True)
cp = sp.Symbol('cp', positive=True)
report('C4 lambda=-2/c meets eq:Top-norm iff c^2 = 32 pi G_eff',
       sp.solve(sp.Eq(-2 / cp, -cp / (16 * sp.pi * G_eff)), cp) == [4 * sp.sqrt(2) * sp.sqrt(sp.pi) * sp.sqrt(G_eff)])
ctrl('C4 lambda=+2/c never meets eq:Top-norm for real c',
     sp.solve(sp.Eq(2 / cp, -cp / (16 * sp.pi * G_eff)), cp) == [])

# ---------------- C5: superpotential classification (parity-even, constant coefficients)
cs = sp.symbols('s0:6')
basis = lambda r, m, n: [kl[r] * A[m, n], kl[m] * A[r, n], kl[n] * A[r, m],
                         eta[r, m] * kA[n], eta[r, n] * kA[m], eta[m, n] * kA[r]]
Sig = {(r, m, n): sum(ci * bi for ci, bi in zip(cs, basis(r, m, n))) for r, m, n in it.product(range(4), repeat=3)}
eqs = []
for r, m, n in it.product(range(4), repeat=3):
    eqs += sp.Poly(sp.expand(Sig[(r, m, n)] + Sig[(m, r, n)]), *kv, *A.free_symbols).coeffs()
asol = sp.solve(eqs, cs, dict=True)[0]
div = sp.Matrix(4, 4, lambda m, n: sp.expand(sum(kv[r] * Sig[(r, m, n)] for r in range(4)).subs(asol)))
symeqs = []
for m, n in it.product(range(4), repeat=2):
    symeqs += sp.Poly(sp.expand(div[m, n] - div[n, m]), *kv, *A.free_symbols).coeffs()
ssol = sp.solve(symeqs, list(div.free_symbols & set(cs)), dict=True)
divs = div.subs(ssol[0]) if ssol else div
Asyms = A.free_symbols


def is_const_multiple_of_E(D):
    ratio = sp.cancel(D[0, 1] / Esym[0, 1])
    if ratio.free_symbols & (set(kv) | Asyms):
        return False
    return all(sp.expand(D[m, n] - ratio * Esym[m, n]) == 0 for m in range(4) for n in range(4)) and ratio != 0


ok = len(sorted(divs.free_symbols & set(cs), key=str)) == 1 and is_const_multiple_of_E(divs)
print('   C5 divergence = (%s) * E' % sp.cancel(divs[0, 1] / Esym[0, 1]))
report('C5 symmetric divergence of antisymmetric Sigma is a*E[T] (one free constant)', ok)
ctrl('C5 without symmetric-divergence condition a non-E piece remains', not is_const_multiple_of_E(div))

# ---------------- C6: not an edge term for the CKV
ell, kap, r_ = sp.symbols('ell kappa r', positive=True)
xi0 = kap / (2 * ell) * (ell ** 2 - X[1] ** 2 - X[2] ** 2 - X[3] ** 2)   # t = 0
Ts = sp.zeros(4, 4); Ts[1, 3] = Ts[3, 1] = X[1] * X[3]                    # traceless sample h_xz = xz
E00 = sp.expand(Eop(Ts)[0, 0])
th, ph = sp.symbols('theta phi')
sph = {X[1]: r_ * sp.sin(th) * sp.cos(ph), X[2]: r_ * sp.sin(th) * sp.sin(ph), X[3]: r_ * sp.cos(th)}
integ = sp.integrate(sp.integrate(sp.integrate((xi0 * E00).subs(sph) * r_ ** 2 * sp.sin(th), (ph, 0, 2 * sp.pi)),
                                  (th, 0, sp.pi)), (r_, 0, ell))
report('C6 xi^0 = 0 on the edge r = ell', sp.simplify(xi0.subs(sph).subs(r_, ell)) == 0)
report('C6 int_ball xi^0 E_00 != 0 for a traceless sample (bulk, not edge)  value=%s' % sp.simplify(integ),
       sp.simplify(integ) != 0)

print('ALL PASS' if not FAILS else 'FAILURES: %r' % FAILS)
sys.exit(1 if FAILS else 0)
