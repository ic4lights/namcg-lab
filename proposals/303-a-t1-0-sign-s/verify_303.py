#!/usr/bin/env python3
"""Package 303 (T1(0)): overall sign s of the tree-level kinetic transfer of the plain eq:Smatrix
contraction on a constant Theta background, relative to eq:Smicro, signature (-,+,+,+).

Sections
  S  symbolic: commutator symbol, plain/dagger bilinears, K-tensor, gauge re-parametrisation (generic Theta)
  W  Weyl normalisation of the Gaussian test operators (trace and HS pairing, book's (2pi)^-2 |Pf|^-1)
  N  operator-level numerics on a truncated two-mode Fock space, several Theta classes, eta and delta,
     plain and dagger contractions, adjoint scalar and full gauge quadratic expansion
  H  energy: kinetic form s*K d f d f has a Hamiltonian bounded below in no frame for s=+1 (plain)
  G  guard teeth: each predicate returns both outcomes
Usage: python verify_303.py [--seed S] [--N n] [--b1 x] [--b2 y] [--g gYM]
Checks are checks, not proofs.
"""
import argparse, sys
import numpy as np
import scipy.linalg as sla
import scipy.sparse as sp
import sympy as smp

ap = argparse.ArgumentParser()
ap.add_argument('--seed', type=int, default=303)
ap.add_argument('--N', type=int, default=34)
ap.add_argument('--b1', type=float, default=0.9)
ap.add_argument('--b2', type=float, default=1.3)
ap.add_argument('--g', type=float, default=1.0)
args = ap.parse_args()
rng = np.random.default_rng(args.seed)
FAIL = []


def check(name, ok, info=''):
    print('%-58s %s %s' % (name, 'PASS' if ok else 'FAIL', info))
    if not ok:
        FAIL.append(name)


ETA = np.diag([-1.0, 1, 1, 1])
DEL = np.eye(4)

# ------------------------------------------------------------------ S: symbolic
x = smp.symbols('x0:4', real=True)
th = smp.symbols('t01 t02 t03 t12 t13 t23', real=True)
T = smp.zeros(4, 4)
for (i, j), s in zip([(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)], th):
    T[i, j], T[j, i] = s, -s
eta = smp.diag(-1, 1, 1, 1)
f = smp.Function('f')(*x)
df = smp.Matrix([smp.diff(f, xi) for xi in x])
# Moyal commutator with a linear symbol x^a is exact at first order: [x^a, f]_* = i Theta^{ab} d_b f
comm = [smp.I * sum(T[a, b] * df[b] for b in range(4)) for a in range(4)]
# check against the star product series for linear x^a (terms of order >= 2 vanish identically)
star_lin = [smp.I / 2 * sum(T[m, n] * smp.diff(x[a], x[m]) * smp.diff(f, x[n]) for m in range(4) for n in range(4))
            - smp.I / 2 * sum(T[m, n] * smp.diff(f, x[m]) * smp.diff(x[a], x[n]) for m in range(4) for n in range(4))
            for a in range(4)]
check('S1 [x^a,f]_* = i Theta^{ab} d_b f (exact, generic Theta)',
      all(smp.simplify(star_lin[a] - comm[a]) == 0 for a in range(4)))
K = T.T * eta * T          # K^{bc} = Theta^{ab} eta_{ad} Theta^{dc}, book's K with g -> eta
quadK = (df.T * K * df)[0]
plain = sum(eta[a, a] * comm[a] * comm[a] for a in range(4))           # eta_{ab}[x^a,f][x^b,f], f real
dagger = sum(eta[a, a] * smp.conjugate(comm[a]) * comm[a] for a in range(4))
check('S2 eta_ab [x^a,f][x^b,f] = -K^{bc} d_b f d_c f', smp.expand(plain + quadK) == 0)
check('S3 dagger contraction = +K^{bc} d_b f d_c f (opposite sign)',
      smp.expand(dagger.subs({smp.conjugate(d): d for d in df}) - quadK) == 0)
# S_phi = -(1/(2g^2)) eta Tr([X,phi][X,phi]) ; Tr W(a)W(b) = (2pi)^-2 rho int ab  =>  coefficient of rho K df df
gs = smp.symbols('g', positive=True)
coef = smp.simplify(-1 / (2 * gs**2) * (-1) / (2 * smp.pi)**2)
check('S4 S_phi = +rho K df df /(8 pi^2 g^2): coefficient positive', smp.simplify(coef - 1 / (8 * smp.pi**2 * gs**2)) == 0,
      str(coef))
# quartic -> scalar: the (I,J) sums with one transverse index on each commutator give the factor 2
Xs = smp.symbols('X0:4', commutative=False)
# K congruent to eta: inertia (1,3) for random numeric Theta (exact rational)
Tn = smp.Matrix([[0, 3, -1, 2], [-3, 0, 5, -2], [1, -5, 0, 7], [-2, 2, -7, 0]])
Kn = Tn.T * eta * Tn
ev = list(np.linalg.eigvalsh(np.array(Kn.tolist(), dtype=float)))
check('S5 K = Theta^T eta Theta has inertia (1 neg, 3 pos)', sum(e < 0 for e in ev) == 1 and sum(e > 0 for e in ev) == 3)
# gauge: a^k = Theta^{k nu} A_nu  =>  eta_kk a^k a^k = K^{nu mu} A_nu A_mu
A = smp.Matrix(smp.symbols('A0:4', real=True))
ak = T * A
check('S6 eta_kk a^k a^k = A^T K A (polarisation form becomes K)',
      smp.expand((ak.T * eta * ak)[0] - (A.T * (T.T * eta * T) * A)[0]) == 0)
# |det G_rho| = 1 with G_rho = (rho K)^{-1}, rho = 1/|Pf|
detK = smp.factor((T.T * eta * T).det())
pf = T[0, 1] * T[2, 3] - T[0, 2] * T[1, 3] + T[0, 3] * T[1, 2]
check('S7 det K = -Pf^4 so |det (rho K)^{-1}| = 1', smp.expand(detK + pf**4) == 0)

# ------------------------------------------------------------------ Fock machinery
N = args.N
a1 = sp.diags(np.sqrt(np.arange(1, N)), 1, format='csr')
I1 = sp.identity(N, format='csr')
q = (a1 + a1.T) / np.sqrt(2)
p = (a1 - a1.T) / (1j * np.sqrt(2))
xi = [sp.kron(q, I1, 'csr'), sp.kron(p, I1, 'csr'), sp.kron(I1, q, 'csr'), sp.kron(I1, p, 'csr')]
J = np.array([[0, 1, 0, 0], [-1, 0, 0, 0], [0, 0, 0, 1], [0, 0, -1, 0]], float)
nvec = np.arange(N) + 0.5


def thermal(b1, b2):
    return np.kron(np.diag(np.exp(-b1 * nvec)), np.diag(np.exp(-b2 * nvec))).astype(complex)


def symbol_data(b1, b2):
    t1, t2 = np.tanh(b1 / 2), np.tanh(b2 / 2)
    c = 1 / (np.cosh(b1 / 2) * np.cosh(b2 / 2))
    return c, np.diag([t1, t1, t2, t2])


# ------------------------------------------------------------------ W: Weyl normalisation
b1, b2 = args.b1, args.b2
phi = thermal(b1, b2)
c, Aq = symbol_data(b1, b2)
intF = c * np.pi**2 / np.sqrt(np.linalg.det(Aq))
intF2 = c**2 * np.pi**2 / np.sqrt(np.linalg.det(2 * Aq))
check('W1 Tr phi = (2pi)^-2 int F (|Pf J| = 1)', abs(np.trace(phi).real - intF / (2 * np.pi)**2) < 1e-9 * intF)
check('W2 Tr phi^2 = (2pi)^-2 int F^2 (HS pairing positive)', abs(np.trace(phi @ phi).real - intF2 / (2 * np.pi)**2) < 1e-9 * intF2)


def darboux(Th):
    """L with L J L^T = Th, for real antisymmetric nondegenerate Th."""
    Tq, Q = sla.schur(Th, output='real')
    # reorder 2x2 blocks: Tq is block diagonal with blocks [[0,a],[-a,0]]
    Lb = np.zeros((4, 4))
    for k in (0, 2):
        aa = Tq[k, k + 1]
        Lb[k, k] = np.sqrt(abs(aa))
        Lb[k + 1, k + 1] = np.sign(aa) * np.sqrt(abs(aa))
    L = Q @ Lb
    assert np.allclose(L @ J @ L.T, Th, atol=1e-10), 'darboux'
    return L


def bivector(E, B):
    Th = np.zeros((4, 4))
    Th[0, 1:] = E
    Th[1:, 0] = -np.asarray(E)
    Th[2, 3], Th[3, 1], Th[1, 2] = B
    Th[3, 2], Th[1, 3], Th[2, 1] = -np.asarray(B)
    return Th


def comm(Xs, M):
    return Xs @ M - (M.T @ Xs.T).T if False else Xs.dot(M) - (Xs.T.dot(M.T)).T


def tr_prod(A_, B_):
    return np.sum(A_ * B_.T)


def scalar_transfer(Th, contraction, dagger=False, b=(b1, b2), g=args.g):
    """Operator-level S_phi = -(1/(2g^2)) C_ab Tr([X^a,phi]^(dag) [X^b,phi]) ; returns (numeric, analytic)."""
    L = darboux(Th)
    X = [sum(L[m, a] * xi[a] for a in range(4)) for m in range(4)]
    ph = thermal(*b)
    Cm = [comm(X[m], ph) for m in range(4)]
    tot = 0
    for m in range(4):
        lft = Cm[m].conj().T if dagger else Cm[m]
        tot += contraction[m, m] * tr_prod(lft, Cm[m])
    num = (-1 / (2 * g**2) * tot)
    cc, Aq_ = symbol_data(*b)
    Li = np.linalg.inv(L)
    Bx = Li.T @ Aq_ @ Li
    rho = 1 / abs(np.linalg.det(L))
    Kc = Th.T @ contraction @ Th
    I = rho * cc**2 * np.pi**2 * np.trace(Kc @ Bx) / np.sqrt(np.linalg.det(2 * Bx))
    ana = (1 / (2 * g**2)) * I / (2 * np.pi)**2       # +(rho/(8 pi^2 g^2)) int K df df
    if dagger:
        ana = -ana
    return num, ana


def gauge_transfer(Th, contraction, betas, g=args.g):
    """Full quadratic part of -(1/4g^2) C C Tr([X+a,X+a][X+a,X+a]) plus background-gauge term."""
    L = darboux(Th)
    X = [sum(L[m, a] * xi[a] for a in range(4)) for m in range(4)]
    w = np.diag(contraction)
    av = [thermal(*bb) for bb in betas]
    q2 = 0
    for m in range(4):
        for n in range(4):
            F0 = (X[m].dot(X[n].toarray()) - X[n].dot(X[m].toarray()))
            F1 = comm(X[m], av[n]) - comm(X[n], av[m])
            F2 = av[m] @ av[n] - av[n] @ av[m]
            q2 += w[m] * w[n] * (tr_prod(F1, F1) + 2 * tr_prod(F0, F2))
    S2 = -1 / (4 * g**2) * q2
    G = sum(w[l] * comm(X[l], av[l]) for l in range(4))
    gf = (1 / (2 * g**2)) * np.sum(np.abs(G)**2)
    rho = 1 / abs(np.linalg.det(L))
    Kc = Th.T @ contraction @ Th
    Li = np.linalg.inv(L)
    ana = 0
    for k, bb in enumerate(betas):
        cc, Aq_ = symbol_data(*bb)
        Bx = Li.T @ Aq_ @ Li
        ana += w[k] * rho * cc**2 * np.pi**2 * np.trace(Kc @ Bx) / np.sqrt(np.linalg.det(2 * Bx))
    ana *= (1 / (2 * g**2)) / (2 * np.pi)**2
    return S2 + gf, ana, S2, gf


# Theta classes (non-degenerate): SD, ASD, generic, |E|=|B| misaligned, null-ratio-large, random seed
def rnd3():
    return rng.normal(size=3)


Eg, Bg = rnd3(), rnd3()
u = rnd3(); u /= np.linalg.norm(u)
v = np.cross(u, rnd3()); v /= np.linalg.norm(v)
classes = {
    'self-dual E=B': bivector(0.6 * u, 0.6 * u),
    'anti-self-dual E=-B': bivector(0.7 * u, -0.7 * u),
    'generic non-self-dual': bivector(0.5 * Eg, 0.8 * Bg),
    '|E|=|B| misaligned (null, not SD)': bivector(0.6 * (0.8 * u + 0.6 * v), 0.6 * u),
    'magnetic-dominated |B|>>|E|': bivector(0.15 * u + 0.05 * v, 1.2 * u),
    'electric-dominated |E|>>|B|': bivector(1.1 * u, 0.2 * u + 0.1 * v),
}
print('--- N: operator-level scalar transfer (Fock N=%d per mode, beta=(%.2f,%.2f), g=%.2f, seed=%d)'
      % (N, b1, b2, args.g, args.seed))
for name, Th in classes.items():
    pf = Th[0, 1] * Th[2, 3] - Th[0, 2] * Th[1, 3] + Th[0, 3] * Th[1, 2]
    assert abs(pf) > 1e-3, name
    for lab, Cn in (('eta', ETA), ('delta', DEL)):
        num, ana = scalar_transfer(Th, Cn)
        rel = abs(num - ana) / abs(ana)
        check('N plain  %-5s %-34s' % (lab, name), rel < 1e-6 and abs(num.imag) < 1e-9 * abs(ana),
              'S=%+.6e ana=%+.6e rel=%.1e' % (num.real, ana, rel))
        numd, anad = scalar_transfer(Th, Cn, dagger=True)
        reld = abs(numd - anad) / abs(anad)
        check('N dagger %-5s %-34s' % (lab, name), reld < 1e-6 and np.sign(numd.real) == -np.sign(num.real),
              'S=%+.6e (opposite)' % numd.real)
    # Euclidean tooth: delta contraction, plain: S = +c int rho K_delta df df > 0 (K_delta pos. def.)
    numE, _ = scalar_transfer(Th, DEL)
    check('N Euclidean plain transfer positive (%s)' % name, numE.real > 0)

print('--- N: gauge sector, full quadratic expansion + background-gauge term')
for name in ('generic non-self-dual', 'self-dual E=B', '|E|=|B| misaligned (null, not SD)'):
    Th = classes[name]
    tot, ana, S2, gf = gauge_transfer(Th, ETA, [(b1, b2), (b2, b1), (b1 + 0.4, b2), (b1, b2 + 0.5)])
    rel = abs(tot - ana) / abs(ana)
    check('N gauge eta %-34s' % name, rel < 1e-6, 'S2+gf=%+.6e ana=%+.6e rel=%.1e' % (tot.real, ana, rel))

print('--- N: complex adjoint field Phi = phi1 + i phi2 from two transverse (eta=+1) directions')
for name in ('generic non-self-dual', '|E|=|B| misaligned (null, not SD)'):
    Th = classes[name]
    L = darboux(Th)
    X = [sum(L[m, a] * xi[a] for a in range(4)) for m in range(4)]
    p1, p2 = thermal(b1, b2), thermal(b2 + 0.3, b1)
    Ph = p1 + 1j * p2
    quart = 0
    dag = 0
    for m in range(4):
        c1, c2, cP = comm(X[m], p1), comm(X[m], p2), comm(X[m], Ph)
        quart += ETA[m, m] * (tr_prod(c1, c1) + tr_prod(c2, c2))
        dag += ETA[m, m] * tr_prod(cP.conj().T, cP)
    quart *= -1 / (2 * args.g**2)
    dag *= 1 / (2 * args.g**2)
    n1, a1_ = scalar_transfer(Th, ETA, b=(b1, b2))
    n2, a2_ = scalar_transfer(Th, ETA, b=(b2 + 0.3, b1))
    check('N complex pair: quartic = +(1/2g^2) eta Tr([X,Phi]^dag[X,Phi]) (%s)' % name[:12],
          abs(quart - dag) < 1e-9 * abs(quart) and abs(quart - (a1_ + a2_)) < 1e-6 * abs(quart),
          'S=%+.6e' % quart.real)

# ------------------------------------------------------------------ H: energy
print('--- H: Hamiltonian boundedness of L = s K^{ab} d_a f d_b f in random frames')


def bounded_below(Kf, s):
    a = s * Kf[0, 0]
    h = s * Kf[1:, 1:]
    return a > 0 and np.max(np.linalg.eigvalsh(h)) <= 1e-12


cnt = {+1: 0, -1: 0}
trials = 4000
for _ in range(trials):
    Th = bivector(rnd3(), rnd3())
    Kc = Th.T @ ETA @ Th
    P = rng.normal(size=(4, 4))          # rows: covectors dt, dy^i of a random frame
    Kf = P @ Kc @ P.T
    for s in (+1, -1):
        cnt[s] += bounded_below(Kf, s)
# adapted frames: P = M^{-T} with K = M^T eta M  ... K congruent to eta^{-1}; build P with P K P^T = eta
adapted_ok = 0
for _ in range(200):
    Th = bivector(rnd3(), rnd3())
    Kc = Th.T @ ETA @ Th
    wv, V = np.linalg.eigh(Kc)
    P = (V / np.sqrt(np.abs(wv))).T
    order = np.argsort(np.sign(wv))
    P = P[order]
    Kf = P @ Kc @ P.T
    adapted_ok += bounded_below(Kf, -1) and not bounded_below(Kf, +1)
check('H1 s=+1 (plain sign): bounded below in 0/%d random frames' % trials, cnt[+1] == 0, '(%d)' % cnt[+1])
check('H2 s=-1 (dagger sign): bounded below in some random frames', cnt[-1] > 0, '(%d/%d)' % (cnt[-1], trials))
check('H3 K-adapted frames: dagger bounded, plain not (200/200)', adapted_ok == 200, '(%d)' % adapted_ok)
# interlacing proof check: 3x3 principal block of K' has >= 2 positive eigenvalues
ok = True
for _ in range(2000):
    Th = bivector(rnd3(), rnd3())
    P = rng.normal(size=(4, 4))
    Kf = P @ (Th.T @ ETA @ Th) @ P.T
    ok &= np.sum(np.linalg.eigvalsh(Kf[1:, 1:]) > 0) >= 2
check('H4 interlacing: every 3x3 principal block has >= 2 positive eigenvalues', ok)

# ------------------------------------------------------------------ G: guard teeth
print('--- G: guard teeth')
check('G1 sign predicate returns both outcomes (plain vs dagger)',
      np.sign(scalar_transfer(classes['generic non-self-dual'], ETA)[0].real)
      != np.sign(scalar_transfer(classes['generic non-self-dual'], ETA, dagger=True)[0].real))
num_bad, ana_bad = scalar_transfer(classes['generic non-self-dual'], ETA)
check('G2 analytic comparator rejects a flipped prediction', abs(num_bad + ana_bad) / abs(ana_bad) > 1.0)
check('G3 bounded_below predicate fires on -eta (correct sign) and not on +eta',
      bounded_below(ETA, -1) and not bounded_below(ETA, +1))
# R1c comparison: G_rho = (rho K)^{-1}; transfer = +c sqrt|G| G^{ab} df df, eq:Smicro = -sqrt|g| g^{ab} df df
Th = classes['generic non-self-dual']
pf = Th[0, 1] * Th[2, 3] - Th[0, 2] * Th[1, 3] + Th[0, 3] * Th[1, 2]
rho = 1 / abs(pf)
Grho = np.linalg.inv(rho * Th.T @ ETA @ Th)
inert = (np.sum(np.linalg.eigvalsh(Grho) < 0), np.sum(np.linalg.eigvalsh(Grho) > 0))
check('G4 G_rho Lorentzian (1,3) and |det G_rho| = 1', inert == (1, 3) and abs(abs(np.linalg.det(Grho)) - 1) < 1e-9,
      str(inert))
# s from the operator-level number: transfer = lam * ( -int sqrt|G| G^{ab} df df ) at g0 = G_rho, so
# lam = S_num / (-I), I = int rho K df df (the eq:Smicro kinetic form at g0 = G_rho is -I for real f)
lams = []
for name, Thc in classes.items():
    num, ana = scalar_transfer(Thc, ETA)
    I = ana * (2 * args.g**2) * (2 * np.pi)**2
    lams.append((num.real / (-I)) * 8 * np.pi**2 * args.g**2)
check('G5 lam*8pi^2 g^2 = -1 for every Theta class', np.allclose(lams, -1, atol=1e-9),
      ' '.join('%+.12f' % l for l in lams))
s_val = int(np.sign(np.mean(lams)))
print('RESULT s (plain eq:Smatrix transfer vs eq:Smicro at g0 = G_rho) = %+d' % s_val)
check('G6 s = -1', s_val == -1)

print('ALL PASS' if not FAIL else 'FAILURES: %r' % FAIL)
sys.exit(0 if not FAIL else 1)
