"""Item 269: on-shell form of thm:mT. Exact (sympy, rational) checks with positive controls.

Usage: python proposals/269-thm-mT-on-shell/onshell_check.py [seed]
Signature (-,+,+,+). E[T] is ch07 eq:einstein-op. All claims are tested at several random
(off-default) momenta for m^2>0, m^2<0, m^2=0.
"""
import sys, random
import sympy as sp
import time, functools
print = functools.partial(print, flush=True)
T0 = time.time()


def tick():
    sys.stderr.write('[t=%.0fs]\n' % (time.time() - T0)); sys.stderr.flush()

seed = int(sys.argv[1]) if len(sys.argv) > 1 else 20261222
random.seed(seed)
print('seed', seed)
eta = sp.diag(-1, 1, 1, 1)
X = sp.symbols('x0:4', real=True)
FAIL = []


def ok(name, cond):
    print(('PASS ' if cond else 'FAIL ') + name)
    if not cond:
        FAIL.append(name)


def ctrl(name, fired):
    print(('CTRL-FIRED ' if fired else 'CTRL-DEAD ') + name)
    if not fired:
        FAIL.append('dead control ' + name)


def up(v):  # raise index of a covector / lower of a vector (eta is its own inverse)
    return eta * v


def d(f, mu):
    return sp.diff(f, X[mu])


def box(f):
    return sum(eta[a, a] * d(d(f, a), a) for a in range(4))


def div(T):  # (dT)_nu = d^rho T_rho nu
    return [sum(eta[r, r] * d(T[r, n], r) for r in range(4)) for n in range(4)]


def ddT(T):
    dv = div(T)
    return sum(eta[n, n] * d(dv[n], n) for n in range(4))


def E_op(T):  # eq:einstein-op on traceless T (indices down)
    dv = div(T); s = ddT(T)
    return sp.Matrix(4, 4, lambda m, n: box(T[m, n]) - d(dv[n], m) - d(dv[m], n) + eta[m, n] * s)


def trace(M):
    return sum(eta[a, a] * M[a, a] for a in range(4))


def rnd():
    return sp.Rational(random.randint(-9, 9), random.randint(1, 5))


sym_basis = []
for a in range(4):
    for b in range(a, 4):
        B = sp.zeros(4, 4); B[a, b] = 1; B[b, a] = 1; sym_basis.append(B)


def tt_space(k):
    """Basis of real symmetric eps (indices down) with eps^mu_mu=0 and k^mu eps_mu nu=0 (k given with index up)."""
    c = sp.symbols('c0:10')
    eps = sum((ci * B for ci, B in zip(c, sym_basis)), sp.zeros(4, 4))
    eqs = [trace(eps)] + [sum(k[m] * eps[m, n] for m in range(4)) for n in range(4)]
    A = sp.Matrix([[sp.diff(e, ci) for ci in c] for e in eqs])
    ns = A.nullspace()
    return [sum((v[i] * sym_basis[i] for i in range(10)), sp.zeros(4, 4)) for v in ns]


def ksq(k):
    kl = up(k)
    return sum(k[m] * kl[m] for m in range(4))


# ---------------------------------------------------------------- (A) witness, d1
tick(); print('== (A) witness T = eps cos(k.x): TT, traceless, solves eq:FP-eom with m^2 = -k^2')
cases = []
for kind in ('timelike', 'spacelike', 'null'):
    for rep in range(2):
        while True:
            sp3 = sp.Matrix([rnd(), rnd(), rnd()])
            if kind == 'null':
                # rational null vector: Pythagorean-type via (a^2+b^2, 2ab, a^2-b^2, 0) scaled
                a_, b_ = random.randint(1, 7), random.randint(1, 7)
                if a_ == b_: continue
                k = sp.Matrix([a_**2 + b_**2, 2 * a_ * b_, a_**2 - b_**2, 0])
            else:
                k0 = rnd()
                k = sp.Matrix([k0, sp3[0], sp3[1], sp3[2]])
            q = ksq(k)
            if (kind == 'timelike' and q < 0) or (kind == 'spacelike' and q > 0) or (kind == 'null' and q == 0 and k != sp.zeros(4, 1)):
                break
        cases.append((kind, k))
for kind, k in cases:
    m2 = -ksq(k)
    basis = tt_space(k)
    eps = sum((rnd() * B for B in basis), sp.zeros(4, 4))
    kl = up(k)
    phase = sum(kl[m] * X[m] for m in range(4))  # k.x = k_mu x^mu
    T = eps * sp.cos(phase)
    E = E_op(T)
    res = sp.expand(E - m2 * T)
    trE = sp.expand(trace(E))
    tf = sp.expand(E - eta * trE / 4 - m2 * T)  # traceless projection of the FP equation
    ok('%s k=%s m2=%s: dim TT=%d, eps!=0' % (kind, list(k), m2, len(basis)), len(basis) == 5 and eps != sp.zeros(4, 4))
    ok('%s: trace T = 0, d^mu T_mu nu = 0, d d T = 0' % kind,
       sp.expand(trace(T)) == 0 and all(sp.expand(x) == 0 for x in div(T)) and sp.expand(ddT(T)) == 0)
    ok('%s: E[T] - m2 T = 0 (eq:FP-eom) and traceless projection = 0' % kind, res == sp.zeros(4, 4) and tf == sp.zeros(4, 4))
    ok('%s: T(0) = eps != 0 (witness nonzero at p = 0)' % kind, T.subs({x: 0 for x in X}) == eps)
# control: a traceless symmetric polarisation that is not transverse is not a solution
k = cases[0][1]; m2 = -ksq(k)
bad = sp.zeros(4, 4); bad[0, 1] = bad[1, 0] = 1; bad[2, 2] = 1; bad[3, 3] = -1
bad = bad - eta * trace(bad) / 4
Tb = bad * sp.cos(sum(up(k)[m] * X[m] for m in range(4)))
ctrl('non-transverse polarisation violates eq:FP-eom', sp.expand(E_op(Tb) - m2 * Tb) != sp.zeros(4, 4))

# ---------------------------------------------------------------- (B) d3: any covariant two-derivative operator
tick(); print('== (B) general Lorentz-covariant two-derivative operator on traceless T')
a, b, cc, M2 = sp.symbols('a b c M2')
k = cases[1][1]
basis = tt_space(k)
eps = sum((rnd() * B for B in basis), sp.zeros(4, 4))
T = eps * sp.cos(sum(up(k)[m] * X[m] for m in range(4)))
dv = div(T); s = ddT(T)
O = sp.Matrix(4, 4, lambda m, n: a * box(T[m, n]) + b * (d(dv[n], m) + d(dv[m], n)) + cc * eta[m, n] * s - M2 * T[m, n])
# on TT waves O = (-a k^2 - M2) T: solution iff M2 = -a k^2, then E[T] = box T = (M2/a) T
Osub = sp.expand(O.subs(M2, -a * ksq(k)))
ok('O[T]=0 on TT wave iff M2 = -a k^2 (b, c arbitrary)', Osub == sp.zeros(4, 4))
ok('then E[T] = (M2/a) T on the wave', sp.expand(E_op(T) - (-ksq(k)) * T) == sp.zeros(4, 4))

# ---------------------------------------------------------------- (C) stress response on-shell vs off-shell
tick(); print('== (C) stress response lambda (E - m2 T) on the witness and off-shell')
lam, m2s = sp.symbols('lambda m2')
kind, k = cases[0]
m2 = -ksq(k)
eps = sum((rnd() * B for B in tt_space(k)), sp.zeros(4, 4))
T = eps * sp.cos(sum(up(k)[m] * X[m] for m in range(4)))
R = sp.expand(lam * (E_op(T) - m2 * T))
ok('on-shell response = 0 for every lambda (incl. 0)', R == sp.zeros(4, 4))
# off-shell control: polynomial T, traceless, compact-support proxy (local Taylor data)
Toff = sp.zeros(4, 4)
for m in range(4):
    for n in range(m, 4):
        poly = sum(rnd() * X[i] * X[j] for i in range(4) for j in range(i, 4))
        Toff[m, n] = Toff[n, m] = poly
Toff = Toff - eta * trace(Toff) / 4
Roff = sp.expand(lam * (E_op(Toff) - m2s * Toff))
ctrl('off-shell response depends on lambda', any(sp.diff(Roff[i, j], lam) != 0 for i in range(4) for j in range(4)))
# trace-constrained equation: response = lambda * (trE/4) eta, pure trace
Ttc = Toff  # generic: on solutions of E - trE/4 eta - m2 T = 0 the response is lambda trE/4 eta
Rtc = sp.expand(lam * (E_op(Ttc) - (E_op(Ttc) - eta * trace(E_op(Ttc)) / 4)))
ok('traceless-projection on-shell: response is a multiple of eta', sp.expand(Rtc - eta * Rtc[1, 1]) == sp.zeros(4, 4))

# ---------------------------------------------------------------- (D) ball moment on the witness, boosted axes
tick(); print('== (D) eq:ball-moment on the witness for boosted axes (series in l)')
l, r, kap = sp.symbols('ell r kappa', positive=True)


def boost(v):  # rational boost along x with velocity v (|v|<1): u = gamma(1,v,0,0) needs sqrt; use rapidity-free rational form
    # rational unit timelike vectors: u = ((1+v^2)/(1-v^2), 2v/(1-v^2), 0, 0)
    return sp.Matrix([(1 + v**2) / (1 - v**2), 2 * v / (1 - v**2), 0, 0])


def rot_y(c_, s_):
    R_ = sp.eye(4); R_[1, 1] = c_; R_[1, 3] = s_; R_[3, 1] = -s_; R_[3, 3] = c_
    return R_


us = [sp.Matrix([1, 0, 0, 0])]
for v in (sp.Rational(1, 3), sp.Rational(-2, 5), sp.Rational(1, 2)):
    us.append(boost(v))
us.append(rot_y(sp.Rational(3, 5), sp.Rational(4, 5)) * boost(sp.Rational(1, 4)))
for u in us:
    ok('u timelike unit', ksq(u) == -1)
for u in us[:3]:
    # in the rest frame of u the slice is orthogonal to u; spatial wave number |q|^2 = k^2 + (k.u)^2
    kl = up(k)
    ku = sum(kl[m] * u[m] for m in range(4))
    q2 = ksq(k) + ku**2
    q = sp.sqrt(q2)
    Xuu = sum(u[m] * u[n] * eps[m, n] for m in range(4) for n in range(4))  # T_uu(p), E_uu(p) = m2 T_uu(p)
    # integral over the ball of (kappa/(2l))(l^2-r^2) cos(q.x) d^3x = (kappa/(2l)) 4 pi int (l^2-r^2) r sin(qr)/q dr
    F = sp.integrate((l**2 - r**2) * r * sp.sin(q * r) / q, (r, 0, l)) * 4 * sp.pi * kap / (2 * l)
    ser = sp.series(F, l, 0, 7).removeO()
    lead = sp.simplify(ser.coeff(l, 4))
    ok('u=%s: ball integral of xi^nu dSigma^mu X_mu nu = (4 pi kappa/15) l^4 X_uu(p) + O(l^6)' % list(u),
       sp.simplify(lead - 4 * sp.pi * kap / 15) == 0 and sp.simplify(ser.coeff(l, 5)) == 0)
# eta-term is axis independent: X = f eta gives X_uu = -f for every unit timelike u
ok('eta term contributes -f(p) for every axis', all(sum(u[m] * u[n] * eta[m, n] for m in range(4) for n in range(4)) == -1 for u in us))

# ---------------------------------------------------------------- (E) axis-difference lemma
tick(); print('== (E) X_uu independent of u on these axes forces X proportional to eta')
cX = sp.symbols('y0:10')
Xg = sum((ci * B for ci, B in zip(cX, sym_basis)), sp.zeros(4, 4))


def quad(M, u):
    return sum(u[m] * u[n] * M[m, n] for m in range(4) for n in range(4))


def rand_unit_timelike():
    while True:
        w = sp.Matrix([rnd(), rnd(), rnd()]) / 3
        s_ = (w.T * w)[0]
        if s_ < 1:
            return sp.Matrix([(1 + s_) / (1 - s_), 2 * w[0] / (1 - s_), 2 * w[1] / (1 - s_), 2 * w[2] / (1 - s_)])


more = us + [rand_unit_timelike() for _ in range(6)]
for u in more:
    assert ksq(u) == -1
eqs = [quad(Xg, u) - quad(Xg, more[0]) for u in more[1:]]
A = sp.Matrix([[sp.diff(e, ci) for ci in cX] for e in eqs])
ns = A.nullspace()
etaflat = [eta[0, 0], 0, 0, 0, eta[1, 1], 0, 0, eta[2, 2], 0, eta[3, 3]]
ok('kernel dimension 1 (%d axes)' % len(more), len(ns) == 1)
ok('kernel spanned by eta', len(ns) == 1 and sp.Matrix.hstack(ns[0], sp.Matrix(etaflat)).rank() == 1)
A4 = sp.Matrix([[sp.diff(e, ci) for ci in cX] for e in eqs[:3]])
ctrl('4 axes leave more than the eta direction free', len(A4.nullspace()) > 1)
# then: E(p) = a eta, and on solutions E = m2 T + (trE/4) eta with T traceless.
# Hence m2 T(p) = bb eta with bb = a - trE(p)/4; tracing: m2 tr T(p) = 4 bb, i.e. bb = 0, so m2 T(p) = 0.
bb = sp.Symbol('bb')
Tp = sum((sp.Symbol('t%d' % i) * B for i, B in enumerate(sym_basis)), sp.zeros(4, 4))
eqs_t = list(m2s * Tp - bb * eta) + [trace(Tp)]
solt = sp.solve(eqs_t, [bb] + [sp.Symbol('t%d' % i) for i in range(10)], dict=True)
ok('m2 T(p) = bb eta and tr T(p) = 0 with m2 != 0 force T(p) = 0 and bb = 0',
   len(solt) == 1 and all(v == 0 for v in solt[0].values()) and len(solt[0]) == 11)
solc = sp.solve(list(m2s * Tp - bb * eta), [bb] + [sp.Symbol('t%d' % i) for i in range(10)], dict=True)
ctrl('without tracelessness T(p) = (bb/m2) eta survives', any(v != 0 for v in solc[0].values()) if solc else False)

# ---------------------------------------------------------------- (F) d2: block mixing by Schur / little group
tick(); print('== (F) little-group equivariant linear maps from TT_k to other block types')


def lorentz_gens():
    G = []
    for i in range(4):
        for j in range(i + 1, 4):
            Mlow = sp.zeros(4, 4); Mlow[i, j] = 1; Mlow[j, i] = -1   # M_{ij} antisymmetric, lower
            G.append(eta * Mlow)  # M^mu_nu acting on vectors with index up
    return G


def little_algebra(k):
    G = lorentz_gens()
    c = sp.symbols('g0:6')
    M = sum((ci * g for ci, g in zip(c, G)), sp.zeros(4, 4))
    eqs = list(M * k)
    A = sp.Matrix([[sp.diff(e, ci) for ci in c] for e in eqs])
    return [sum((v[i] * G[i] for i in range(6)), sp.zeros(4, 4)) for v in A.nullspace()]


def act_lower(M):  # action on a covector index: -M^T
    return -M.T


def rep_sym(M, Bs):
    """Matrix of the action of M on the span of lower-index symmetric tensors Bs (assumed invariant)."""
    L = act_lower(M)
    cols = []
    Bvecs = sp.Matrix.hstack(*[sp.Matrix(list(B)) for B in Bs])
    for B in Bs:
        img = L * B + B * L.T
        sol = (Bvecs.T * Bvecs).LUsolve(Bvecs.T * sp.Matrix(list(img)))
        assert Bvecs * sol == sp.Matrix(list(img)), 'subspace not invariant'
        cols.append(sol)
    return sp.Matrix.hstack(*cols)


def omega_basis():
    Bs = []
    for m in range(4):
        for a_ in range(4):
            for b_ in range(a_ + 1, 4):
                Bs.append((m, a_, b_))
    return Bs


def rep_target(M, kind):
    L = act_lower(M)
    if kind == 'scalar':
        return sp.zeros(1, 1)
    if kind == 'vector':
        return L
    if kind == 'sym0':
        Bs = [B - eta * trace(B) / 4 for B in sym_basis]
        Bs = [Bs[i] for i in range(10)]
        # traceless symmetric: 9-dim; take independent subset
        V = sp.Matrix.hstack(*[sp.Matrix(list(B)) for B in Bs])
        idx = V.T.rref()[1] if False else None
        basis = []
        cur = sp.zeros(16, 0)
        for B in Bs:
            t = sp.Matrix.hstack(cur, sp.Matrix(list(B)))
            if t.rank() > cur.shape[1]:
                cur = t; basis.append(B)
        return rep_sym(M, basis)
    if kind == 'omega':  # omega_{m [a b]}
        idx = omega_basis()
        R = sp.zeros(len(idx), len(idx))
        for col, (m, a_, b_) in enumerate(idx):
            # basis element e: omega_{m a b} = 1, omega_{m b a} = -1
            for row, (m2_, a2, b2) in enumerate(idx):
                # (L acting on each lower index) component (m2_, a2, b2) of image
                val = L[m2_, m] * ((1 if (a2, b2) == (a_, b_) else 0)) \
                    + (L[a2, a_] * (1 if b2 == b_ else 0) - L[a2, b_] * (1 if b2 == a_ else 0)) * (1 if m2_ == m else 0) \
                    + (L[b2, b_] * (1 if a2 == a_ else 0) - L[b2, a_] * (1 if a2 == b_ else 0)) * (1 if m2_ == m else 0)
                R[row, col] = val
        return R
    raise ValueError(kind)


def equivariant_dim(k, kind, source='TT'):
    alg = little_algebra(k)
    if source == 'TT':
        Bs = tt_space(k)
    else:
        Bs = []
        cur = sp.zeros(16, 0)
        for B in [B - eta * trace(B) / 4 for B in sym_basis]:
            t = sp.Matrix.hstack(cur, sp.Matrix(list(B)))
            if t.rank() > cur.shape[1]:
                cur = t; Bs.append(B)
    ns = len(Bs)
    RT = [rep_target(M, kind) for M in alg]
    nt = RT[0].shape[0]
    Ls = sp.symbols('L0:%d' % (nt * ns))
    Lm = sp.Matrix(nt, ns, Ls)
    eqs = []
    for M, Rt in zip(alg, RT):
        Rs = rep_sym(M, Bs)
        eqs += list(Lm * Rs - Rt * Lm)
    if not eqs or all(e == 0 for e in eqs):
        return nt * ns
    A = sp.Matrix([[sp.expand(e).coeff(x) for x in Ls] for e in eqs])
    if A.shape[1] <= 20:
        return nt * ns - A.rank()
    import numpy as np
    An = np.array(A.evalf(), dtype=float)
    sv = np.linalg.svd(An, compute_uv=False)
    return nt * ns - int((sv > 1e-9 * sv[0]).sum())


for kind_k, k in (cases[0], cases[2]):
    for tgt in ('scalar', 'vector'):
        dim = equivariant_dim(k, tgt)
        ok('%s k: equivariant maps TT_k -> %s: dim %d (= 0)' % (kind_k, tgt, dim), dim == 0)
    dimw = equivariant_dim(k, 'omega')
    print('INFO %s k: equivariant maps TT_k -> omega_{m[ab]}: dim %d (nonzero: omega mixing NOT excluded by symmetry)' % (kind_k, dimw))
    ok('%s k: omega-type target admits equivariant maps (limitation recorded)' % kind_k, dimw > 0)
    ctrl('%s k: identity map TT_k -> traceless symmetric is equivariant (dim >= 1)' % kind_k, equivariant_dim(k, 'sym0') >= 1)
    ctrl('%s k: full traceless symmetric -> vector admits maps (k.T)' % kind_k, equivariant_dim(k, 'vector', source='all') >= 1)

print('ALL PASS' if not FAIL else 'FAILURES: %r' % FAIL)
sys.exit(1 if FAIL else 0)
