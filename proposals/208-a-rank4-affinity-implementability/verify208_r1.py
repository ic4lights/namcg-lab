# -*- coding: utf-8 -*-
"""Verification pack for proposal 208 round 1 (implementability of the gauge automorphism).

Finite-dimensional and symbolic checks of every algebraic step of the argument:
  V1  rank-one reflections are the involutions J with Z(C(J)) cap [C(J),C(J)] = 1:
      diag(c,1/c) = [diag(c,1), swap]; omega*1_k is a product of k-1 such commutators;
      commutators in U(1) x U(m) fix v (k = 1 branch).
  V2  rank-one projections commute iff parallel or orthogonal (symbolic + random).
  V3  commutant of {P_w : w perp u} and P_u is span(P_u, 1-P_u) (finite-rank -> r P_u).
  V4  Jordan/Peirce reconstruction of U from Theta = Ad U (unitary and antiunitary),
      with teeth: non-Jordan maps are detected.
  V5  Jordan identities: a b a = 2 a o (a o b) - a^2 o b (noncommutative sympy);
      Theta(a^2) = Theta(a)^2 for Ad U and antiunitary Ad U.
  V6  an operator that maps every line to itself is scalar (sigma = Ad U step).
  V7  the multiplicity endomorphism V -> V (x) 1_2: homomorphism, injective, no rank-one
      reflection in its image, a covariant L = 2^(-1/4) a (x) 1 preserves the quartic
      term with indefinite w, and the commutant step gives rank 2 (boundary witness).
  V8  the angular-doubling unitary Y: L^2(S^1) (x) C^2 -> L^2(S^1) (cross term vanishes,
      periodicity, inversion).
  V9  S_4 of a two-label non-commuting fluctuation is nonzero (some r_kl != 0).
Usage: python verify208_r1.py [seed] [n]   (defaults 2081, 6)
"""
import sys
import numpy as np
import sympy as sp

SEED = int(sys.argv[1]) if len(sys.argv) > 1 else 2081
N = int(sys.argv[2]) if len(sys.argv) > 2 else 6
rng = np.random.default_rng(SEED)
TOL = 1e-9
checks = []


def ok(name, cond):
    checks.append((name, bool(cond)))
    if not cond:
        print('FAIL', name)


def runitary(n):
    z = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
    q, r = np.linalg.qr(z)
    return q * (np.diag(r) / abs(np.diag(r)))


def rherm(n, rank=None):
    if rank is None:
        z = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
        return (z + z.conj().T) / 2
    a = np.zeros((n, n), complex)
    for _ in range(rank):
        v = rng.normal(size=n) + 1j * rng.normal(size=n)
        a += rng.normal() * np.outer(v, v.conj())
    return a


def proj(v):
    v = v / np.linalg.norm(v)
    return np.outer(v, v.conj())


def comm(a, b):
    return a @ b - b @ a


def gcomm(a, b):
    return a @ b @ np.linalg.inv(a) @ np.linalg.inv(b)


# ---------------- V1 reflection characterisation ----------------
for trial in range(5):
    c = np.exp(1j * rng.uniform(0, 2 * np.pi))
    A = np.diag([c, 1])
    S = np.array([[0, 1], [1, 0]], complex)
    ok('V1 diag(c,1/c) = [diag(c,1),swap] trial %d' % trial,
       np.allclose(gcomm(A, S), np.diag([c, 1 / c]), atol=TOL))
for k in range(2, 8):
    om = np.exp(2j * np.pi / k)
    d = [om] * k
    prod = np.eye(k, dtype=complex)
    cum = 1
    for j in range(k - 1):
        cum = cum * d[j]
        Aj = np.eye(k, dtype=complex); Aj[j, j] = cum
        Sj = np.eye(k, dtype=complex); Sj[[j, j + 1], [j, j + 1]] = 0; Sj[j, j + 1] = Sj[j + 1, j] = 1
        prod = prod @ gcomm(Aj, Sj)  # diag(.., cum, 1/cum, ..)
    ok('V1 omega 1_%d is a product of %d commutators' % (k, k - 1), np.allclose(prod, om * np.eye(k), atol=1e-9))
    ok('V1 omega 1_%d != 1 (nontrivial central element in [C,C])' % k, not np.allclose(om, 1))
# k = 1: centraliser U(1) x U(m); commutators fix v = e_0
m = N - 1
for trial in range(5):
    g1 = np.zeros((N, N), complex); g1[0, 0] = np.exp(1j * rng.uniform(0, 6)); g1[1:, 1:] = runitary(m)
    g2 = np.zeros((N, N), complex); g2[0, 0] = np.exp(1j * rng.uniform(0, 6)); g2[1:, 1:] = runitary(m)
    cm = gcomm(g1, g2)
    ok('V1 k=1 commutator fixes v trial %d' % trial, np.allclose(cm[:, 0], np.eye(N)[:, 0], atol=TOL)
       and np.allclose(cm[0, :], np.eye(N)[0, :], atol=TOL))
# involutions of U(n) are 1 - 2P
for trial in range(3):
    W = runitary(N); r = 1 + trial
    J = W @ np.diag([-1] * r + [1] * (N - r)) @ W.conj().T
    P = (np.eye(N) - J) / 2
    ok('V1 involution 1-2P: P projection rank %d' % r, np.allclose(P @ P, P, atol=TOL) and
       abs(np.trace(P).real - r) < 1e-9)

# ---------------- V2 commuting rank-one projections ----------------
u1, u2, v1, v2 = sp.symbols('u1 u2 v1 v2')
U_ = sp.Matrix([u1, u2]); Vv = sp.Matrix([v1, v2])
Pu = U_ * U_.T; Pv = Vv * Vv.T
C = sp.simplify(Pu * Pv - Pv * Pu)
expect = (U_.T * Vv)[0] * (U_ * Vv.T - Vv * U_.T)
ok('V2 [P_u,P_v] = <u,v>(|u><v| - |v><u|) (real symbolic, unnormalised)', sp.simplify(C - expect) == sp.zeros(2, 2))
for trial in range(5):
    u = rng.normal(size=N) + 1j * rng.normal(size=N); v = rng.normal(size=N) + 1j * rng.normal(size=N)
    ok('V2 generic pair does not commute %d' % trial, not np.allclose(comm(proj(u), proj(v)), 0, atol=1e-8))
    w = v - (np.vdot(u, v) / np.vdot(u, u)) * u
    ok('V2 orthogonal pair commutes %d' % trial, np.allclose(comm(proj(u), proj(w)), 0, atol=1e-9))
    ok('V2 parallel pair commutes %d' % trial, np.allclose(comm(proj(u), proj((2 - 1j) * u)), 0, atol=1e-9))
    # commuting reflections <-> commuting projections
    Ru = np.eye(N) - 2 * proj(u); Rw = np.eye(N) - 2 * proj(w)
    ok('V2 orthogonal reflections commute %d' % trial, np.allclose(comm(Ru, Rw), 0, atol=1e-9))

# ---------------- V3 commutant step ----------------
u = rng.normal(size=N) + 1j * rng.normal(size=N); u /= np.linalg.norm(u)
Qb = np.linalg.svd(np.eye(N) - proj(u))[0][:, :N - 1]
gens = [proj(u)]
for _ in range(3 * N):
    gens.append(proj(Qb @ (rng.normal(size=N - 1) + 1j * rng.normal(size=N - 1))))
rows = []
for G in gens:
    rows.append(np.kron(np.eye(N), G) - np.kron(G.T, np.eye(N)))  # vec(GF - FG)
Mbig = np.vstack(rows)
sv = np.linalg.svd(Mbig, compute_uv=False)
ok('V3 commutant of {P_u} u {P_w : w perp u} has dimension 2', int(np.sum(sv < 1e-8)) == 2)
F0 = 0.7 * proj(u) + 0.0 * (np.eye(N) - proj(u))
ok('V3 r P_u is in the commutant', all(np.allclose(comm(G, F0), 0, atol=1e-9) for G in gens))
F1 = proj(u) + 0.3 * proj(Qb[:, 0])
ok('V3 TEETH: P_u + 0.3 P_w is not in the commutant', not all(np.allclose(comm(G, F1), 0, atol=1e-8) for G in gens))


# ---------------- V4 Jordan/Peirce reconstruction ----------------
def reconstruct(Theta, n):
    e = np.eye(n)[:, 0]
    T = Theta(np.outer(e, e.conj()))
    w, vecs = np.linalg.eigh(T)
    f = vecs[:, -1]
    def Ux(x):  # x perp e
        Nx = np.outer(x, e.conj()) + np.outer(e, x.conj())
        return Theta(Nx) @ f
    x0 = np.eye(n)[:, 1]
    y = Ux(x0); yi = Ux(1j * x0)
    eps = 1 if np.allclose(yi, 1j * y, atol=1e-8) else (-1 if np.allclose(yi, -1j * y, atol=1e-8) else 0)
    cols = [f] + [Ux(np.eye(n)[:, j]) for j in range(1, n)]
    Ul = np.array(cols).T  # linear part on the basis
    def AdU(a):
        if eps == 1:
            return Ul @ a @ Ul.conj().T
        return Ul @ a.conj() @ Ul.conj().T
    return Ul, eps, AdU


for kind in ('unitary', 'antiunitary'):
    U0 = runitary(N)
    if kind == 'unitary':
        Th = lambda a, U0=U0: U0 @ a @ U0.conj().T
    else:
        Th = lambda a, U0=U0: U0 @ a.conj() @ U0.conj().T
    Ul, eps, AdU = reconstruct(Th, N)
    ok('V4 %s: epsilon detected (%d)' % (kind, eps), eps == (1 if kind == 'unitary' else -1))
    ok('V4 %s: reconstructed U is an isometry' % kind, np.allclose(Ul.conj().T @ Ul, np.eye(N), atol=1e-9))
    good = True
    for _ in range(10):
        a = rherm(N)
        good = good and np.allclose(Th(a), AdU(a), atol=1e-8)
    ok('V4 %s: Theta = Ad U on random Hermitian a' % kind, good)
    # epsilon constant on C-independent pairs
    e = np.eye(N)[:, 0]
    def Uxx(x):
        return Th(np.outer(x, e.conj()) + np.outer(e, x.conj())) @ Ul[:, 0]
    allc = True
    for _ in range(5):
        x = np.r_[0, rng.normal(size=N - 1) + 1j * rng.normal(size=N - 1)]
        allc = allc and np.allclose(Uxx(1j * x), eps * 1j * Uxx(x), atol=1e-8)
    ok('V4 %s: U(ix) = eps i U(x) for random x perp e' % kind, allc)
    # Theta(N_x) has Peirce form |f><y| + |y><f| with y perp f
    x = np.r_[0, rng.normal(size=N - 1) + 1j * rng.normal(size=N - 1)]
    M = Th(np.outer(x, e.conj()) + np.outer(e, x.conj()))
    f = Ul[:, 0]; Pf = np.outer(f, f.conj()); Q = np.eye(N) - Pf
    ok('V4 %s: Peirce: P_f M P_f = 0 and Q M Q = 0' % kind,
       np.allclose(Pf @ M @ Pf, 0, atol=1e-9) and np.allclose(Q @ M @ Q, 0, atol=1e-9))
    yv = M @ f
    ok('V4 %s: |y| = |x| and Theta(|x><x|) = |y><y|' % kind,
       abs(np.linalg.norm(yv) - np.linalg.norm(x)) < 1e-9 and np.allclose(Th(np.outer(x, x.conj())), np.outer(yv, yv.conj()), atol=1e-9))

# teeth: a non-Jordan map must not reconstruct
U0 = runitary(N)
Thb = lambda a: 0.5 * (a + U0 @ a @ U0.conj().T)
try:
    Ul, eps, AdU = reconstruct(Thb, N)
    a = rherm(N)
    fired = (eps == 0) or not np.allclose(Thb(a), AdU(a), atol=1e-6)
except Exception:
    fired = True
ok('V4 TEETH: averaged (non-Jordan) map is detected', fired)
pp = proj(rng.normal(size=N) + 1j * rng.normal(size=N))
ok('V4 TEETH: averaged map: Theta(P)^2 != Theta(P)', not np.allclose(Thb(pp) @ Thb(pp), Thb(pp), atol=1e-6))

# ---------------- V5 Jordan identities ----------------
a_, b_ = sp.symbols('a b', commutative=False)
jo = lambda x, y: (x * y + y * x) / 2
expr = sp.expand(2 * jo(a_, jo(a_, b_)) - jo(a_ * a_, b_) - a_ * b_ * a_)
ok('V5 aba = 2 a o (a o b) - a^2 o b (noncommutative symbolic)', expr == 0)
for kind in ('unitary', 'antiunitary'):
    U0 = runitary(N)
    Th = (lambda a: U0 @ a @ U0.conj().T) if kind == 'unitary' else (lambda a: U0 @ a.conj() @ U0.conj().T)
    a = rherm(N); b = rherm(N)
    ok('V5 %s Theta(a^2) = Theta(a)^2' % kind, np.allclose(Th(a @ a), Th(a) @ Th(a), atol=1e-8))
    ok('V5 %s Tr(Theta a Theta b) = Tr(ab)' % kind, abs(np.trace(Th(a) @ Th(b)) - np.trace(a @ b)) < 1e-8)
# Jordan from projection preservation: spectral sum with orthogonal images
U0 = runitary(N)
a = rherm(N)
w, vecs = np.linalg.eigh(a)
Tha = sum(w[i] * proj(U0 @ vecs[:, i]) for i in range(N))
Tha2 = sum(w[i] ** 2 * proj(U0 @ vecs[:, i]) for i in range(N))
ok('V5 spectral: Theta(a)^2 = Theta(a^2) when images of orthogonal P are orthogonal', np.allclose(Tha @ Tha, Tha2, atol=1e-8))

# ---------------- V6 line-preserving operators are scalar ----------------
lam = np.exp(0.37j)
Wp = lam * np.eye(N)
okl = all(np.linalg.matrix_rank(np.c_[Wp @ v, v], tol=1e-9) == 1 for v in rng.normal(size=(10, N)) + 0j)
ok('V6 scalar maps every line to itself', okl)
Wd = np.diag(np.exp(1j * rng.uniform(0, 6, size=N)))
v = rng.normal(size=N) + 1j * rng.normal(size=N)
ok('V6 TEETH: a non-scalar diagonal unitary moves a generic line', np.linalg.matrix_rank(np.c_[Wd @ v, v], tol=1e-9) == 2)

# ---------------- V7 multiplicity endomorphism (boundary witness) ----------------
n = N
s2 = lambda V: np.kron(V, np.eye(2))
V1_, V2_ = runitary(n), runitary(n)
ok('V7 sigma_2 is a homomorphism', np.allclose(s2(V1_ @ V2_), s2(V1_) @ s2(V2_), atol=1e-9))
ok('V7 sigma_2 injective on a nontrivial element', not np.allclose(s2(V1_), np.eye(2 * n)))
ranks = [np.linalg.matrix_rank(s2(runitary(n)) - np.eye(2 * n), tol=1e-8) % 2 for _ in range(5)]
Rv = np.eye(n) - 2 * proj(rng.normal(size=n) + 0j)
ok('V7 sigma_2(V) - 1 has even rank (no rank-one reflection in the image)',
   all(r == 0 for r in ranks) and np.linalg.matrix_rank(s2(Rv) - np.eye(2 * n), tol=1e-8) == 2)
c4 = 2 ** (-0.25)
Lm = lambda a: c4 * np.kron(a, np.eye(2))
w = np.array([-1.0, 1, 1, 1])
def quartic(arr):
    tot = 0
    for l in range(4):
        for mm in range(4):
            cc = comm(arr[l], arr[mm])
            tot += w[l] * w[mm] * np.trace(cc @ cc).real
    return tot
fl = [rherm(n) for _ in range(4)]
ok('V7 L = 2^(-1/4) a (x) 1 preserves the quartic term (w = (-1,1,1,1))',
   abs(quartic([Lm(x) for x in fl]) - quartic(fl)) < 1e-8 * max(1, abs(quartic(fl))))
Vg = runitary(n)
ok('V7 L is covariant under sigma_2', np.allclose(Lm(Vg @ fl[0] @ Vg.conj().T), s2(Vg) @ Lm(fl[0]) @ s2(Vg).conj().T, atol=1e-9))
Pu7 = proj(rng.normal(size=n) + 1j * rng.normal(size=n))
ok('V7 commutant step under sigma_2 gives rank 2, not rank 1', np.linalg.matrix_rank(Lm(Pu7), tol=1e-9) == 2)
ok('V7 TEETH: unscaled a (x) 1 does not preserve the quartic term',
   abs(quartic([np.kron(x, np.eye(2)) for x in fl]) - quartic(fl)) > 1e-6)

# ---------------- V8 angular doubling unitary ----------------
th, ph = sp.symbols('theta phi', real=True)
mm_, nn_ = sp.symbols('m n', integer=True)
# cross term: int_0^{2pi} e^{i theta} k(2 theta) dtheta = 0 for k = e^{i p phi}
p = sp.symbols('p', integer=True)
cross = sp.integrate(sp.exp(sp.I * th) * sp.exp(sp.I * p * 2 * th), (th, 0, 2 * sp.pi))
ok('V8 cross term vanishes for every Fourier mode p', sp.simplify(cross) == 0)
# numerical: Y^{-1} of f gives periodic g, h and reconstructs f
M8 = 2048
tt = np.linspace(0, 2 * np.pi, M8, endpoint=False)
fn = lambda t: np.exp(np.cos(t)) * (1 + 0.3j * np.sin(3 * t)) + np.exp(1j * t) * np.sin(2 * t) ** 2
g = lambda phi: 0.5 * (fn(phi / 2) + fn(phi / 2 + np.pi))
h = lambda phi: 0.5 * np.exp(-1j * phi / 2) * (fn(phi / 2) - fn(phi / 2 + np.pi))
ok('V8 g, h are 2pi-periodic', np.allclose(g(tt), g(tt + 2 * np.pi)) and np.allclose(h(tt), h(tt + 2 * np.pi)))
ok('V8 f(theta) = g(2 theta) + e^{i theta} h(2 theta)', np.allclose(fn(tt), g(2 * tt) + np.exp(1j * tt) * h(2 * tt)))
nf = np.mean(abs(fn(tt)) ** 2); ngh = np.mean(abs(g(tt)) ** 2) + np.mean(abs(h(tt)) ** 2)
ok('V8 norm preserved: |f|^2 = |g|^2 + |h|^2', abs(nf - ngh) < 1e-10)

# ---------------- V9 nondegeneracy from S_4 ----------------
A9, B9 = rherm(n), rherm(n)
c9 = comm(A9, B9)
ok('V9 Tr([A,B]^2) < 0 for non-commuting Hermitian A, B', np.trace(c9 @ c9).real < -1e-8)
fl9 = [A9, B9, np.zeros((n, n)), np.zeros((n, n))]
ok('V9 quartic of the two-label fluctuation is nonzero', abs(quartic(fl9)) > 1e-8)
ok('V9 TEETH: scalar-valued images have vanishing quartic',
   abs(quartic([np.trace(x).real * np.eye(n) for x in fl])) < 1e-12)

npass = sum(1 for _, c in checks if c)
print('seed %d n %d' % (SEED, N))
for name, c in checks:
    print(('PASS ' if c else 'FAIL ') + name)
print('VERIFY208-R1 %s (%d/%d checks)' % ('PASS' if npass == len(checks) else 'FAIL', npass, len(checks)))
sys.exit(0 if npass == len(checks) else 1)
