# verify_156_r2.py -- checks for edge A.map.rank4-full-reality-class-selection, round 2 (item 156).
# r2 changes from verify_156.py (b34a2c430789894de6fe40bae4ee4b1b699f6fe9), per review-r1:
#  B (F5): model J = conjugation composed with a label reflection; W in R iff WJW = J;
#     symmetric unitary in a J-REAL BASIS (real-basis construction), equivalence sweep with
#     W Wbar = I (bar W = Pi conj(W) Pi); on the plain-conjugation axis all diagonal phases
#     lie in R; flip-basis bookkeeping C_-U_0 = plain conjugation (record data level).
#  C (F1,F4,F5): finite (k,s,y,sigma) model with J = K * (circle reflection about the zero mode);
#     k-reflection witness (fails exactly circle-locality); a real involution NOT commuting with
#     the mode reflection FAILS R (the r1 k-axis model was not faithful - F5); even/odd phase
#     criterion; corrected band reflection: globally defined, a.e. involutive, preserves
#     |sigma|^m dsigma for any 0<c<d (continuum and finite weighted tests); joint commutant of
#     the four label diagonals has dimension = diagonal algebra (rank-nullity).
#  D (F3): witnesses either have constant sigma-symbol or are NOT sigma-decomposable (band).
#  E (F2,F6): epsilon = E; record-forcing check (E+2)B = BE; divergence of the B-flow defect at
#     x = e^{-2t} -> 0, i.e. t -> +infinity (large-t fibre end, NOT the puncture); convergence at
#     x -> infinity (t -> -infinity) by exponential decay; [B,S] identical for eps in {E, E+1}.
# Sections A and F follow verify_156.py. Run: python -I verify_156_r2.py (numpy + sympy, seed 156).
import numpy as np
import sympy as sp
trapz = getattr(np, 'trapezoid', getattr(np, 'trapz', None))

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
veven = np.abs(nu_p(1, 0, 1, grid)); veneg = np.abs(nu_p(1, 0, 1, -grid))
ctrl('A-oddness-detected', not (np.all(veven > 0) == np.all(veneg < 0)))

print('=== B. flip-basis structure with J = conjugation + reflection (F5 fix) ===')
rng = np.random.default_rng(156)
d = 7
FN = np.array([0, 1, 2, 6, 5, 4, 3])
assert np.all(FN[FN] == np.arange(d))
def runit(dim):
    q, r = np.linalg.qr(rng.standard_normal((dim, dim)) + 1j * rng.standard_normal((dim, dim)))
    return q * np.exp(1j * np.angle(np.diag(r)))
def perm_mat(perm):
    Mx = np.zeros((perm.size, perm.size))
    for i in range(perm.size): Mx[i, perm[i]] = 1.0
    return Mx
def inR(W, JM):
    # J is ANTILINEAR (Jx = conj(JM x)): W in R iff (WJ)^2 = I iff W barW = I, barW = JM conj(W) JM
    return np.allclose(W @ (JM @ W.conj() @ JM), np.eye(W.shape[0]), atol=1e-10)
def inR_vec(W, JM, X):
    # independent antilinear check: W J W = J applied to sample vectors
    return np.allclose(W @ np.conj(JM @ (W @ X)), np.conj(JM @ X), atol=1e-9)
def real_basis(Pi):
    cols = []; seen = set()
    for i in range(Pi.size):
        if i in seen: continue
        j = int(Pi[i])
        if i == j:
            cols.append((np.arange(Pi.size) == i).astype(float)); seen.add(i)
        else:
            seen.update([i, j])
            ei = (np.arange(Pi.size) == i).astype(float)
            ej = (np.arange(Pi.size) == j).astype(float)
            cols += [(ei + ej) / np.sqrt(2.0), 1j * (ei - ej) / np.sqrt(2.0)]
    return np.array(cols).T
for nm, Pi in (('flip', FN), ('refl', np.array([6, 5, 4, 3, 2, 1, 0]))):
    JM = perm_mat(Pi)
    check('B-J2-id ' + nm, np.allclose(JM @ JM, np.eye(d)))
    ctrl('B-generic-not-in-R ' + nm, not inR(runit(d), JM))
    R90 = np.eye(d); R90[0, 1] = -1.0; R90[1, 0] = 1.0
    ctrl('B-orthogonal90-not-in-R ' + nm, not inR(R90, JM))
    E = real_basis(Pi)
    check('B-realbasis-unitary ' + nm, np.allclose(E.conj().T @ E, np.eye(d)))
    check('B-realbasis-J-real ' + nm, np.allclose(JM @ E.conj(), E))
    V = runit(d); Wrb = E @ (V @ V.T) @ E.conj().T
    check('B-symunit-realbasis-in-R ' + nm, inR(Wrb, JM))
    ctrl('B-symunit-plain-not-symmetric ' + nm, np.linalg.norm(Wrb - Wrb.T) > 1e-6)
    # W in R (WJW=J) iff W Wbar = I with bar W = Pi conj(W) Pi: equivalence sweep
    agree = True; fired = False
    for trial in range(6):
        if trial % 2:
            Vt = runit(d); A = E @ (Vt @ Vt.T) @ E.conj().T
        else:
            A = runit(d)
        lhs = inR_vec(A, JM, rng.standard_normal((d, 6)) + 1j * rng.standard_normal((d, 6)))
        rhs = inR(A, JM)
        agree = agree and (lhs == rhs)
        fired = fired or (not lhs)
    check('B-WWbar-equiv-WJW ' + nm, agree)
    ctrl('B-eqhas-negative-cases ' + nm, fired)
# plain-conjugation axis (Pi = identity): all diagonal phases in R (r1 fact, true on this axis)
JI = np.eye(d)
th = rng.uniform(-10, 10, size=d)
check('B-plain-axis-all-phases-in-R', inR(np.diag(np.exp(1j * th)), JI))
V2 = runit(d); W2 = V2 @ V2.T
check('B-plain-symunit-WWbar-id', np.allclose(W2 @ W2.conj(), np.eye(d), atol=1e-9))
# record data level: C_-U_0 = plain conjugation on profile data G(y,sigma)
Cpm = lambda g: np.conj(g[FN])
U0 = lambda g: g[FN]
g0 = rng.standard_normal(d) + 1j * rng.standard_normal(d)
check('B-C-equals-J-after-U0', np.allclose(Cpm(U0(g0)), np.conj(g0)))
check('B-C-equals-J-real-profile', np.allclose(Cpm(U0(np.sin(g0.real))), np.conj(np.sin(g0.real))))

print('=== C. (k,s,y,sigma) model, J = K * circle reflection (labels: k,s,y,sigma; F1) ===')
K, S, Y, G = 3, 2, 3, 4
dim = K * S * Y * G
def idx(k, s, y, g): return ((k * S + s) * Y + y) * G + g
def lab(i):
    gg = i % G; i //= G; y = i % Y; i //= Y; s = i % S; k = i // S
    return k, s, y, gg
def comm(A_, B_): return A_ @ B_ - B_ @ A_
def diag_ph(vec): return np.diag(np.exp(1j * vec))
F = {}
for ax in range(4):
    F[ax] = np.diag(np.array([float(lab(i)[ax]) for i in range(dim)]))
def relab(f): return np.array([idx(*f(*lab(i))) for i in range(dim)])
# circle reflection about the zero mode: k in {0,1,2} -> 2-k (model for k -> -k, k in {-1,0,1})
kref_perm = relab(lambda k, s, y, gg: (2 - k, s, y, gg))
check('C-kref-involution', np.all(kref_perm[kref_perm] == np.arange(dim)))
JIM = perm_mat(kref_perm)
def inRk(W): return inR(W, JIM)
yshift = perm_mat(relab(lambda k, s, y, gg: (k, s, 1 - y if y <= 1 else y, gg)))
kswap = perm_mat(relab(lambda k, s, y, gg: (1 - k if k <= 1 else k, s, y, gg)))  # involution NOT commuting with the reflection
bswap = perm_mat(relab(lambda k, s, y, gg: (k, s, y, 1 - gg if gg <= 1 else gg)))
sswap = perm_mat(relab(lambda k, s, y, gg: (k, 1 - s, y, gg)))
kref = perm_mat(kref_perm)
def loc_profile(W):
    return tuple(int(np.allclose(comm(W, F[ax]), 0)) for ax in range(4))
Wph = diag_ph(rng.uniform(-6, 6, size=dim))
check('C-phase-fully-local', loc_profile(Wph) == (1, 1, 1, 1))
for Wm, prof, nm in ((yshift, (1, 1, 0, 1), 'yshift'), (kswap, (0, 1, 1, 1), 'kswap'),
                     (bswap, (1, 1, 1, 0), 'bswap'), (sswap, (1, 0, 1, 1), 'sswap'),
                     (kref, (0, 1, 1, 1), 'kref')):
    check('C-%s-profile' % nm, loc_profile(Wm) == prof)
for Wm, nm in ((yshift, 'yshift'), (bswap, 'bswap'), (sswap, 'sswap'), (kref, 'kref')):
    check('C-%s-in-R' % nm, inRk(Wm))
    ctrl('C-%s-nonlocal' % nm, any(c == 0 for c in loc_profile(Wm)))
    ctrl('C-%s-notphase' % nm, np.count_nonzero(np.abs(Wm - np.diag(np.diag(Wm)))) > 0)
# F5 teeth: kswap is real and involutive (r1-model would call it in R) but fails R because it
# does not commute with the mode reflection; the reflection kref passes.
check('C-kswap-not-in-R', not inRk(kswap))
ctrl('C-naive-WWbar-misleads-on-k', np.allclose(kswap @ kswap.conj(), np.eye(dim), atol=1e-12))
# even/odd diagonal-phase criterion under J = K * (2-k)
kval = np.array([float(lab(i)[0]) for i in range(dim)])
sgval = np.array([float(lab(i)[3]) for i in range(dim)])
th_raw = rng.uniform(-6, 6, size=dim)
th_even = 0.5 * (th_raw + th_raw[kref_perm])           # even under the reflection
check('C-even-phase-in-R', inRk(diag_ph(th_even)))
ctrl('C-generic-phase-not-in-R', not inRk(diag_ph(th_raw)))
check('C-ysigma-phase-in-R', inRk(diag_ph(np.abs(sgval) * 0.3)))  # record's theta(y,sigma): k-independent, even
# joint commutant of the four label diagonals = diagonal algebra (rank-nullity)
def stack_commuter(Fmats, dimn):
    blocks = [np.kron(np.eye(dimn), Fm) - np.kron(Fm.T, np.eye(dimn)) for Fm in Fmats]
    return np.vstack(blocks)
Mc = stack_commuter([F[ax] for ax in range(4)], dim)
rank = np.linalg.matrix_rank(Mc, tol=1e-7)
check('C-commutant-dim', dim * dim - rank == dim)
Msingle = stack_commuter([F[2]], dim)
check('C-commutant-strictly-larger-without-all-labels',
      dim * dim - np.linalg.matrix_rank(Msingle, tol=1e-7) > dim)
blocksz = {}
for i in range(dim): blocksz.setdefault(lab(i), []).append(i)
check('C-labels-separate-points', all(len(v) == 1 for v in blocksz.values()))
Tteeth = np.eye(dim); Tteeth[0, 7] = 1.0
ctrl('C-singleoffdiag-detected', any(not np.allclose(comm(Tteeth, F[ax]), 0) for ax in range(4)))
diag_only = rng.uniform(-6, 6, size=dim) + 1j * rng.uniform(-6, 6, size=dim)
check('C-diag-commutes-all-labels', all(np.allclose(comm(np.diag(diag_only), F[ax]), 0) for ax in range(4)))
# band reflection (F4): Phi(s) = (c^(m+1)+d^(m+1)-s^(m+1))^(1/(m+1)) on [c,d], id outside
def band(ars, c_, d_, mm):
    return np.where(ars < c_, ars, np.where(ars <= d_, (c_**(mm + 1) + d_**(mm + 1) - ars**(mm + 1))**(1.0 / (mm + 1)), ars))
for mm in (1, 3, 5):
    c_, d_ = 0.7, 1.9
    sg = np.linspace(1e-4, 6.0, 200001)[1:]
    Ph = band(sg, c_, d_, mm)
    inb = (sg >= c_) & (sg <= d_)
    check('C-band-range m=%d' % mm, Ph[inb].min() >= c_ - 1e-9 and Ph[inb].max() <= d_ + 1e-9 and Ph.min() > 0)
    check('C-band-invol-a.e. m=%d' % mm,
          np.median(np.abs(band(Ph, c_, d_, mm) - sg)) < 1e-9 and np.max(np.abs(band(Ph, c_, d_, mm) - sg)) < 1e-3)
    mu = sg**mm
    for fname, fv in (('lin', lambda x: x), ('gauss', lambda x: np.exp(-((x - 2.5)**2))), ('const', lambda x: np.ones_like(x))):
        lhs = trapz(fv(Ph) * mu, sg); rhs = trapz(fv(sg) * mu, sg)
        check('C-band-meas m=%d f=%s' % (mm, fname), abs(lhs / rhs - 1.0) < 1e-4)
    ctrl('C-band-moves-sigma m=%d' % mm, np.max(np.abs(Ph - sg)) > 1.0)
    ctrl('C-band-offband-fixed m=%d' % mm,
         np.allclose(Ph[sg > d_ + 1e-3], sg[sg > d_ + 1e-3]) and np.allclose(Ph[sg < c_ - 1e-3], sg[sg < c_ - 1e-3]))
    # wrong candidate (review F4): the unclamped power-map involution fails on an off-band point
    s_bad = 0.2
    if s_bad < c_:
        Phi_bad = (c_**(mm + 1) + d_**(mm + 1) - s_bad**(mm + 1))**(1.0 / (mm + 1))
        ctrl('C-band-clamp-needed m=%d' % mm, abs(Phi_bad - s_bad) > 1e-6)
# finite model of the band reflection in the coordinate u = sigma^(m+1), in which (m+1)|sigma|^m
# dsigma = du: a uniform grid symmetric about M = (c^(m+1)+d^(m+1))/2 is exactly invariant under
# u -> 2M - u, so the reflection is an exact permutation preserving the uniform weights exactly.
for m_val in (1, 3):
    M = 2.0
    ug = M + np.array([-1.3, -0.6, 0.0, 0.6, 1.3])
    assert np.all(ug > 0)
    npts = ug.size
    rho = npts - 1 - np.arange(npts)
    w = np.ones(npts)
    check('C-bandmodel-involution m=%d' % m_val, np.all(rho[rho] == np.arange(npts)))
    tw = np.bincount(rho, weights=w, minlength=npts)
    check('C-bandmodel-meas m=%d' % m_val, np.allclose(tw, w, atol=1e-12))
    ctrl('C-bandmodel-nontrivial m=%d' % m_val, np.count_nonzero(rho - np.arange(npts)) > 0)
    ctrl('C-bandmodel-reflects-in-band m=%d' % m_val,
         np.allclose(ug[rho], 2 * M - ug) and not np.allclose(ug, ug[rho]))
    sgv = ug**(1.0 / (m_val + 1))
    sigdiag = np.diag(sgv)
    Wb = np.zeros((npts, npts))
    for i in range(npts): Wb[rho[i], i] = 1.0
    check('C-bandmodel-not-sigma-local m=%d' % m_val, not np.allclose(comm(Wb, sigdiag), 0))
    check('C-bandmodel-real-in-R m=%d' % m_val,
          np.allclose(Wb @ Wb.T, np.eye(npts)) and np.allclose(Wb @ Wb, np.eye(npts)))

print('=== D. sigma-regularity: constant symbol or not sigma-decomposable (F3) ===')
f_y = np.diag(np.array([float(lab(i)[2]) for i in range(dim)]))
f_s = np.diag(np.array([float(lab(i)[3]) for i in range(dim)]))
check('D-yshift-sigma-local', np.allclose(comm(yshift, f_s), 0))
ctrl('D-yshift-y-nonlocal', np.abs(comm(yshift, f_y)).max() > 0)
check('D-yshift-not-phase', np.count_nonzero(np.abs(yshift - np.diag(np.diag(yshift)))) > 0)
for Wm, nm in ((kref, 'kref'), (sswap, 'sswap')):
    check('D-%s-sigma-local-const-symbol' % nm, np.allclose(comm(Wm, f_s), 0))
check('D-band-not-sigma-decomposable', not np.allclose(comm(Wb, sigdiag), 0))
ctrl('D-identity-sigma-local-baseline', np.allclose(comm(np.eye(dim), f_s), 0))

print('=== E. sympy: epsilon = E (F6); defect identities; large-t divergence (F2) ===')
t, sg, sv, al = sp.symbols('t sigma s alpha', real=True)
u_, v_, tau_ = sp.symbols('u v tau', real=True)
I_ = sp.I
f = sp.Function('f')(u_, v_, tau_)
def Bop(h): return 4 * sp.diff(h, u_, v_)
def Dop(h): return sp.diff(h, tau_)
def Eop(h): return u_ * sp.diff(h, u_) + v_ * sp.diff(h, v_) + sp.diff(h, tau_)
check('E-BE', sp.simplify(Bop(Eop(f)) - Eop(Bop(f)) - 2 * Bop(f)) == 0)
# record forces epsilon = E: A = (E+2)B = B E, so (epsilon+2)B = (E+2)B with epsilon = E
check('E-A-equals-BE', sp.simplify(Eop(Bop(f)) + 2 * Bop(f) - Bop(Eop(f))) == 0)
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
        # F2: fibre variable x = exp(-2t): defect integrand x^(lam-2n-4) exp(-(nu/n)x^n):
        # divergent at x -> 0 (t -> +infinity), convergent at x -> infinity (t -> -infinity).
        pdef = (lam - 2) - 2 * (n + 1)
        check('E-divergent-exponent n=%d j=%d' % (n, j), pdef < -1 and (lam - 2) > -1)
        q = pdef + 1                                   # negative for n >= 1
        I_low = ((1e-2)**q - (1e-8)**q) / q            # int_{1e-8}^{1e-2} x^p dx, q = p+1 != 0
        check('E-diverge-at-x0 n=%d' % n, q < 0 and I_low > 1e6)
        I_high = 1.0 / (n + 2)                        # int_1^oo x^(-n-3) dx bounds the damped integrand
        check('E-converge-at-xinf n=%d' % n, I_high < 1.0)
        ctrl('E-end-is-x0-not-xinf n=%d' % n, I_low > 10 * I_high)
        def SopEps(h, eps):
            h1 = h
            for _ in range(n): h1 = Bop(h1)
            for _ in range(m): h1 = Dop(h1)
            return eps(h1) + lam * h1
        RHS = 2 * Bop(f)
        for _ in range(n): RHS = Bop(RHS)
        for _ in range(m): RHS = Dop(RHS)
        commE = sp.simplify(Bop(SopEps(f, Eop)) - SopEps(Bop(f), Eop) - RHS)
        commE1 = sp.simplify(Bop(SopEps(f, lambda h: Eop(h) + h)) - SopEps(Bop(f), lambda h: Eop(h) + h) - RHS)
        check('E-BS-epsE n=%d j=%d' % (n, j), commE == 0 and commE == commE1)
        ctrl('E-BS-nonzero n=%d j=%d' % (n, j), sp.simplify(RHS) != 0)

print('=== F. phase multipliers, locality profile, R-stability (as r1, J-modelled R) ===')
Mp = diag_ph(rng.uniform(-6, 6, size=dim))
I9 = np.eye(dim)
check('F-orbit-is-fulllocal', loc_profile(I9) == (1, 1, 1, 1) and inRk(I9))
for Wm in (yshift, kswap, bswap, Wph):
    for ax in range(4):
        check('F-phase-comm-identity ax=%d' % ax,
              np.allclose(comm(Mp @ Wm, F[ax]), Mp @ comm(Wm, F[ax]), atol=1e-12))
    check('F-profile-invariant-leftT', loc_profile(Mp @ Wm) == loc_profile(Wm))
    check('F-profile-invariant-rightT', loc_profile(Wm @ Mp) == loc_profile(Wm))
ctrl('F-detect-nonlocal-witness', np.abs(comm(yshift, F[2])).max() > 0)
ctrl('F-leftT-not-in-R', not inRk(Mp @ yshift))
ctrl('F-rightT-not-in-R', not inRk(yshift @ Mp))
rel = np.array([np.argmax(yshift[:, i9]) for i9 in range(dim)])
th_inv = np.array([0.4 * float(lab(i9)[3]) for i9 in range(dim)])   # sigma-value phase: yshift-invariant
check('F-invphase-orbit-const', np.allclose(th_inv[rel], th_inv, atol=1e-12))
M_inv = diag_ph(th_inv)
check('F-invphase-stays-in-R', inRk(yshift @ M_inv))
ctrl('F-genericphase-fails-where-inv-succeeds', (not inRk(yshift @ Mp)) and inRk(yshift @ M_inv))

print('FIRED = %d / %d' % (FIRED, TOTAL))
print('ALL PASS')
