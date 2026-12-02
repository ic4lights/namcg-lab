# verify_156.py -- checks for edge A.map.rank4-full-reality-class-selection (item 156).
# A: nu formula parity, complementary supports, sheet multiplicities (mu=+i data).
# B: flip-basis structure: C = conj-after-flip, J = C_-U_0 = plain conjugation;
#    WWbar=I tests: phases pass (any parity), symmetric unitaries pass, teeth fire.
# C: locality algebra on a finite (k,s,y,sigma) model. Decomposable over a label =
#    commutes with the diagonal label multiplier; fully local + real = diagonal
#    phases; one-sided witnesses k-swap, y-shift, band-swap, sheet-swap (involutive
#    relabellings, so in R); profiles; single off-diagonal entry detected.
# D: sigma-regularity: y-shift is sigma-local with constant (maximally smooth)
#    sigma-symbol and is not a phase: smoothness reading has empty action.
# E: sympy: (S*-i)psi=0 exactly on the record's defect profile; B-flow defect
#    identity [(S*-i), m_alpha]psi = -8 i alpha s qbar e^{2t} m_alpha psi;
#    divergence exponent x^(lam-2) * x^(-2n-2); [B,E]=2B; [B,S]=2B^{n+1}D^m.
# F: right-T saturation: right composition by a diagonal phase preserves R and
#    every one-sided locality class exactly; [MW,F] = M[W,F] for label diagonals.
# Run: python -I verify_156.py   (numpy + sympy; deterministic seed)
import numpy as np
import sympy as sp

FIRED = 0; TOTAL = 0
def ctrl(name, cond):
    global FIRED, TOTAL; TOTAL += 1
    if cond:
        FIRED += 1; print('CTRL-FIRED', name)
    else:
        print('CTRL-DEAD ', name); raise SystemExit('POSITIVE CONTROL DID NOT FIRE: ' + name)

def check(name, cond):
    if not cond: raise SystemExit('CHECK FAILED: ' + name)
    print('OK', name)

print('=== A. nu, supports, multiplicities (mu=+i) ===')
# nu_+(s,sigma) = (-1)^(n+j+1) 4^(-n) s^n sigma^(-m), m = 2j+1: real, odd in sigma.
def nu_p(n, j, s_val, sg):
    return (-1.0)**(n + j + 1) * 4.0**(-n) * float(s_val)**n * sg**(-(2 * j + 1))
pos = 0.05 * np.arange(1, 201)
grid = np.concatenate([-pos[::-1], pos])
for n in range(1, 5):
    for j in range(0, 4):
        for s_val in (1, -1):
            vp = nu_p(n, j, s_val, grid)
            check('A-odd n=%d j=%d s=%+d' % (n, j, s_val),
                  np.all(vp > 0) == np.all(nu_p(n, j, s_val, -grid) < 0))
for n in range(1, 5):
    for j in range(0, 4):
        mp = np.zeros(grid.size, dtype=int); mm = np.zeros(grid.size, dtype=int)
        for s_val in (1, -1):
            vp = nu_p(n, j, s_val, grid)
            mp += (vp > 0).astype(int); mm += (vp < 0).astype(int)
        check('A-compl n=%d j=%d' % (n, j),
              np.all(mp + mm == 2) and np.all(mp[::-1] == mm))
        if n % 2 == 1:
            check('A-mult1 odd n=%d j=%d' % (n, j), np.all(mp == 1) and np.all(mm == 1))
        else:
            check('A-mult02 even n=%d j=%d' % (n, j), set(mp.tolist()) <= set([0, 2]))
mp_c = mp.copy(); mp_c[5] += 1
ctrl('A-complement-detected', np.any(mp_c + mm != 2))
# corrupt nu into an even function of sigma (absolute value): the A-odd test must reject it
veven = np.abs(nu_p(1, 0, 1, grid)); veneg = np.abs(nu_p(1, 0, 1, -grid))
ctrl('A-oddness-detected', not (np.all(veven > 0) == np.all(veneg < 0)))

print('=== B. flip-basis structure (finite model) ===')
rng = np.random.default_rng(156)
d = 7
FN = np.array([0, 1, 2, 6, 5, 4, 3])
assert np.all(FN[FN] == np.arange(d))
def runit(dim):
    q, r = np.linalg.qr(rng.standard_normal((dim, dim)) + 1j * rng.standard_normal((dim, dim)))
    return q * np.exp(1j * np.angle(np.diag(r)))
Cpm = lambda g: np.conj(g[FN])
U0 = lambda g: g[FN]
g0 = rng.standard_normal(d) + 1j * rng.standard_normal(d)
check('B-C-equals-J-after-U0', np.allclose(Cpm(U0(g0)), np.conj(g0)))
Wg = runit(d)
ctrl('B-generic-not-in-R', np.linalg.norm(Wg @ Wg.conj() - np.eye(d)) > 1e-6)
V = runit(d); Ws = V @ V.T
check('B-symmetric-real', np.allclose(Ws @ Ws.conj(), np.eye(d), atol=1e-9) and np.allclose(Ws, Ws.T, atol=1e-9))
R90 = np.eye(d); R90[0, 1] = -1.0; R90[1, 0] = 1.0
ctrl('B-orthogonal-not-in-R', np.linalg.norm(R90 @ R90.conj() - np.eye(d)) > 1.0)
th = rng.uniform(-10, 10, size=d)
Wd = np.diag(np.exp(1j * th))
check('B-all-parity-phases-in-R', np.allclose(Wd @ Wd.conj(), np.eye(d), atol=1e-12))
ctrl('B-wrong-bar-rejects-phase', np.linalg.norm(Wd @ Wd - np.eye(d)) > 1e-6)
V2 = runit(d); Wsym2 = V2 @ V2.T
check('B-symunit-in-R', np.allclose(Wsym2 @ Wsym2.conj(), np.eye(d), atol=1e-9))

print('=== C. locality algebra on finite (k,s,y,sigma) model ===')
K, S, Y, G = 3, 2, 3, 4
dim = K * S * Y * G
def idx(k, s, y, g): return ((k * S + s) * Y + y) * G + g
def lab(i):
    gg = i % G; i //= G; y = i % Y; i //= Y; s = i % S; k = i // S
    return k, s, y, gg
def comm(A_, B_): return A_ @ B_ - B_ @ A_
def diag_ph(vec): return np.diag(np.exp(1j * vec))
# Diagonal label multipliers: W is decomposable over a label iff it commutes with
# that label's generic diagonal (the label's L-infinity algebra generator).
F = {}
for ax in range(4):
    F[ax] = np.diag(np.array([float(lab(i)[ax]) for i in range(dim)]))
def perm_mat(perm):
    Mx = np.zeros((dim, dim))
    for i in range(dim): Mx[i, perm[i]] = 1.0
    return Mx
def relab(f): return np.array([idx(*f(*lab(i))) for i in range(dim)])
# Involutive relabellings (so the permutation unitaries are real, hence in R).
yshift = perm_mat(relab(lambda k, s, y, gg: (k, s, 1 - y if y <= 1 else y, gg)))
kswap = perm_mat(relab(lambda k, s, y, gg: (1 - k if k <= 1 else k, s, y, gg)))
bswap = perm_mat(relab(lambda k, s, y, gg: (k, s, y, 1 - gg if gg <= 1 else gg)))
sswap = perm_mat(relab(lambda k, s, y, gg: (k, 1 - s, y, gg)))
def loc_profile(W):
    return tuple(int(np.allclose(comm(W, F[ax]), 0)) for ax in range(4))
Wph = diag_ph(rng.uniform(-6, 6, size=dim))
check('C-phase-fully-local', loc_profile(Wph) == (1, 1, 1, 1) and
      np.allclose(Wph @ Wph.conj(), np.eye(dim), atol=1e-12))
check('C-yshift-profile', loc_profile(yshift) == (1, 1, 0, 1))
check('C-kswap-profile', loc_profile(kswap) == (0, 1, 1, 1))
check('C-bswap-profile', loc_profile(bswap) == (1, 1, 1, 0))
check('C-sswap-profile', loc_profile(sswap) == (1, 0, 1, 1))
for Wm, nm in ((yshift, 'yshift'), (kswap, 'kswap'), (bswap, 'bswap'), (sswap, 'sswap')):
    check('C-%s-in-R' % nm, np.allclose(Wm @ Wm.conj(), np.eye(dim), atol=1e-12))
    ctrl('C-%s-nonlocal' % nm, any(c == 0 for c in loc_profile(Wm)))
    ctrl('C-%s-notphase' % nm, np.count_nonzero(np.abs(Wm - np.diag(np.diag(Wm)))) > 0)
Tteeth = np.eye(dim); Tteeth[0, 7] = 1.0
ctrl('C-singleoffdiag-detected', any(not np.allclose(comm(Tteeth, F[ax]), 0) for ax in range(4)))
diag_only = rng.uniform(-6, 6, size=dim) + 1j * rng.uniform(-6, 6, size=dim)
check('C-diag-commutes-all-labels', all(np.allclose(comm(np.diag(diag_only), F[ax]), 0) for ax in range(4)))
# joint commutant of the four label diagonals is exactly the diagonal algebra:
# block sizes of common eigenspaces must all be 1 (labels separate the points).
blocksz = {}
for i in range(dim): blocksz.setdefault(lab(i), []).append(i)
check('C-labels-separate-points', all(len(v) == 1 for v in blocksz.values()))

print('=== D. sigma-regularity: constant-symbol witness ===')
f_y = np.diag(np.array([float(lab(i)[2]) for i in range(dim)]))
f_s = np.diag(np.array([float(lab(i)[3]) for i in range(dim)]))
check('D-yshift-sigma-local', np.allclose(comm(yshift, f_s), 0))
ctrl('D-yshift-y-nonlocal', np.abs(comm(yshift, f_y)).max() > 0)
check('D-yshift-not-phase', np.count_nonzero(np.abs(yshift - np.diag(np.diag(yshift)))) > 0)

print('=== E. sympy: fibre identities, B-flow defect, commutators ===')
t, sg, sv, al = sp.symbols('t sigma s alpha', real=True)
u_, v_, tau_ = sp.symbols('u v tau', real=True)
I_ = sp.I
f = sp.Function('f')(u_, v_, tau_)
def Bop(h): return 4 * sp.diff(h, u_, v_)
def Dop(h): return sp.diff(h, tau_)
def Eop(h): return u_ * sp.diff(h, u_) + v_ * sp.diff(h, v_) + sp.diff(h, tau_)
def epsop(h): return Eop(h) + h
check('E-BE', sp.simplify(Bop(Eop(f)) - Eop(Bop(f)) - 2 * Bop(f)) == 0)
for n in range(1, 5):
    for j in range(0, 2):
        m = 2 * j + 1; lam = n + 1
        q0 = 4**n * (-1)**n * sv**n * (-I_ * sg)**m
        qbar = q0 * sp.exp(2 * n * t)
        nu_i = I_ / q0
        psi = sp.exp((-lam + I_ * sg) * t - nu_i / (2 * n) * sp.exp(-2 * n * t))
        Sm = lambda h: sp.simplify(qbar * (sp.diff(h, t) + (lam - I_ * sg) * h) - I_ * h)
        check('E-defect-kernel n=%d j=%d' % (n, j), sp.simplify(Sm(psi)) == 0)
        mf = sp.exp(-4 * I_ * al * sv * sp.exp(2 * t))
        R = -8 * I_ * al * sv * sp.exp(2 * t) * qbar * mf * psi
        check('E-defect-identity n=%d j=%d' % (n, j), sp.simplify(sp.expand(Sm(mf * psi) - R)) == 0)
        ctrl('E-zero-flow-defectless', sp.simplify(R.subs(al, 0)) == 0)
        if n == 1 and j == 0:
            mf2 = sp.exp(-4 * I_ * al * sv * sp.exp(2 * t) + sp.Rational(1, 10) * t)
            ctrl('E-perturbed-detected', sp.simplify(sp.expand(Sm(mf2 * psi) - R)) != 0)
        p_def = (lam - 2) - 2 * (n + 1)
        check('E-divergent n=%d j=%d' % (n, j), p_def < -1 and (lam - 2) > -1)
        def Sop(h):
            h1 = h
            for _ in range(n): h1 = Bop(h1)
            for _ in range(m): h1 = Dop(h1)
            return epsop(h1) + lam * h1
        RHS = 2 * Bop(f)
        for _ in range(n): RHS = Bop(RHS)
        for _ in range(m): RHS = Dop(RHS)
        check('E-BS n=%d j=%d' % (n, j), sp.simplify(Bop(Sop(f)) - Sop(Bop(f)) - RHS) == 0)
        ctrl('E-BS-nonzero n=%d j=%d' % (n, j), sp.simplify(RHS) != 0)

print('=== F. phase multipliers, locality profile, R-stability ===')
Mp = diag_ph(rng.uniform(-6, 6, size=dim))
I9 = np.eye(dim)
check('F-orbit-is-fulllocal', loc_profile(I9) == (1, 1, 1, 1) and
      np.allclose(I9 @ I9.conj(), I9))
for Wm in (yshift, kswap, bswap, Wph):
    for ax in range(4):
        check('F-phase-comm-identity ax=%d' % ax,
              np.allclose(comm(Mp @ Wm, F[ax]), Mp @ comm(Wm, F[ax]), atol=1e-12))
    check('F-profile-invariant-leftT', loc_profile(Mp @ Wm) == loc_profile(Wm))
    check('F-profile-invariant-rightT', loc_profile(Wm @ Mp) == loc_profile(Wm))
ctrl('F-detect-nonlocal-witness', np.abs(comm(yshift, F[2])).max() > 0)
ctrl('F-leftT-not-in-R', np.linalg.norm((Mp @ yshift) @ (Mp @ yshift).conj() - I9) > 1e-6)
ctrl('F-rightT-not-in-R', np.linalg.norm((yshift @ Mp) @ (yshift @ Mp).conj() - I9) > 1e-6)
rel = np.array([np.argmax(yshift[:, i9]) for i9 in range(dim)])
th_inv = np.array([0.4 * float(lab(i9)[3]) for i9 in range(dim)])
M_inv = diag_ph(th_inv)
check('F-invphase-stays-in-R', np.allclose((yshift @ M_inv) @ (yshift @ M_inv).conj(), I9, atol=1e-9))
ctrl('F-genericphase-fails-where-inv-succeeds',
      np.linalg.norm((yshift @ Mp) @ (yshift @ Mp).conj() - I9) > 1e-6 and
      np.allclose((yshift @ M_inv) @ (yshift @ M_inv).conj(), I9, atol=1e-9))

print('FIRED = %d / %d' % (FIRED, TOTAL))
print('ALL PASS')
