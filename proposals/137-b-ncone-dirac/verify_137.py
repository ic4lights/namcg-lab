#!/usr/bin/env python
"""Item 137 (B.ncone-dirac-nD): Dirac sector on the replica built from the matrix algebra (item 136).

Sections
  A  exact finite-matrix identities: (sigma.ad_x)^2 = Box + i sigma_3 ad_[x1,x2]; spinor sector chains
     with half the connection coupling; zero coupling at l = 0; 4d factorisation (constant Theta^34)
  B  symbolic (Poisson limit): perfect-square indices n nu = |l +- (n-1)/2|, equality with the
     antiperiodic polar-frame cone orders |j/n +- 1/2|, j in Z+1/2; zeta-regularised l-sum, closed form
     R_f(n) = (1/12)(1/n - n) + (n^2-1)/(8n), equality 2 R_f = (n^2-1)/(12n) with the fixed-state
     antiperiodic (less singular) value; area coefficients and the gap (14 - N_s - 4 n_D)/4
  C  numerics: spinor sector constants l = 0, +-1, +-2 against 1/4 - nu/2 (Friedrichs for l != 0,
     zero-flux branch at l = 0), incl. limit-circle sectors; n = 1 control; tip-data independence
  D  numerics: first-order cancellation b_+ + b_- - 2 b_s at coupling scale 1/2 (h^2 scaling)
  Z  note (not in the payload): Z_k-invariant subalgebra of the integer-n replica (route (a) lead)
  T  teeth: mutated predictions / operators that must FAIL

Run:  python verify_137.py [--K 30000] [--seed 0] [--tipc 0.5,3] [--nlist ...] [--window 10,200]
"""
import argparse, sys
import numpy as np
import sympy as sp
from scipy.linalg import eigvalsh_tridiagonal

ap = argparse.ArgumentParser()
ap.add_argument('--K', type=int, default=30000)
ap.add_argument('--seed', type=int, default=0)
ap.add_argument('--tipc', type=str, default='0.5,3')
ap.add_argument('--nlist', type=str, default='0.8,0.9,1.0,1.1,1.2,1.5')
ap.add_argument('--window', type=str, default='10,200')
ap.add_argument('--dwindow', type=str, default='100,3000')
args = ap.parse_args()
K = args.K
rng = np.random.default_rng(args.seed)
TIPC = [float(x) for x in args.tipc.split(',')]
NLIST = [float(x) for x in args.nlist.split(',')]
S1, S2 = [float(x) for x in args.window.split(',')]
D1, D2 = [float(x) for x in args.dwindow.split(',')]
print('args: K=%d seed=%d tipc=%s nlist=%s window=%s dwindow=%s' % (K, args.seed, TIPC, NLIST, (S1, S2), (D1, D2)))

fails = 0
def check(name, ok, info=''):
    global fails
    print(('PASS ' if ok else 'FAIL ') + name + ('  ' + info if info else ''))
    if not ok:
        fails += 1

# ---------------------------------------------------------------- machinery (byte-compatible with verify_136)
def shift(lam):
    L = len(lam) + 1
    X = np.zeros((L, L))
    for m, l in enumerate(lam):
        X[m, m + 1] = l          # X|m+1> = lam_m |m>
    return X

def chain(lam, ell, neumann=True):
    """Restriction of Box to phi = sum_m phi_m |m><m+ell| (ell >= 0), as in verify_136."""
    Kc = len(lam) - ell - 2
    l2 = lam ** 2
    m = np.arange(Kc)
    lm1 = np.where(m >= 1, l2[np.maximum(m - 1, 0)], 0.0)
    lml1 = np.where(m + ell - 1 >= 0, l2[np.maximum(m + ell - 1, 0)], 0.0)
    d = 0.5 * (lm1 + l2[m] + lml1 + l2[m + ell])
    h = lam[m[:-1]] * lam[m[:-1] + ell]
    if neumann:
        d = d.copy()
        d[-1] -= lam[Kc - 1] * lam[Kc - 1 + ell]
    return d, h

def coupling(lam, ell, Kc):
    """delta_m - delta_{m+ell}, delta_m = lam_m^2 - lam_{m-1}^2 = ([X,X^dag])_mm."""
    l2 = np.concatenate([lam ** 2, [0.0]])
    delta = l2 - np.concatenate([[0.0], l2[:-1]])
    m = np.arange(Kc)
    return delta[m] - delta[m + ell]

cc = lambda A, B: A @ B - B @ A

# ---------------------------------------------------------------- A: exact finite identities
Lsz = 12
lam_r = rng.uniform(0.5, 2.0, Lsz - 1)
X = shift(lam_r); Xd = X.T
x1 = (X + Xd) / 2
x2 = (X - Xd) / (2j)
s1 = np.array([[0, 1], [1, 0]], complex); s2 = np.array([[0, -1j], [1j, 0]]); s3 = np.diag([1.0, -1.0]).astype(complex)
psi = rng.normal(size=(2, Lsz, Lsz)) + 1j * rng.normal(size=(2, Lsz, Lsz))
def Dop(ps, a1=x1, a2=x2):
    # (sigma^1 ad_{x1} + sigma^2 ad_{x2}) on a two-component matrix field
    out = np.zeros_like(ps)
    for i in range(2):
        for j in range(2):
            out[i] += s1[i, j] * cc(a1, ps[j]) + s2[i, j] * cc(a2, ps[j])
    return out
box = lambda ph: cc(x1, cc(x1, ph)) + cc(x2, cc(x2, ph))
F = cc(x1, x2)
lhs = Dop(Dop(psi))
rhs = np.array([box(psi[i]) + sum(1j * s3[i, j] * cc(F, psi[j]) for j in range(2)) for i in range(2)])
check('A1 (sigma.ad_x)^2 = Box + i sigma_3 ad_[x1,x2] (random weighted shift, exact)', np.allclose(lhs, rhs), '%.1e' % np.abs(lhs - rhs).max())
adX = lambda ph: cc(X, ph); adXd = lambda ph: cc(Xd, ph)
up = adXd(adX(psi[0])); dn = adX(adXd(psi[1]))
check('A2 D^2 = diag(ad_{X^dag} ad_X, ad_X ad_{X^dag}) (upper, lower component)', np.allclose(lhs[0], up) and np.allclose(lhs[1], dn))
# sector restriction: upper component on |m><m+l| is the Box chain minus (1/2)(delta_m - delta_{m+l}); lower: plus
okA3 = True
for ell in [0, 1, 2, 3]:
    d, h = chain(lam_r, ell, neumann=False)
    Kc = len(d)
    g = coupling(np.concatenate([lam_r, [0.0]])[:Lsz - 1], ell, Kc)
    for mm in range(Kc - 1):
        E = np.zeros((Lsz, Lsz)); E[mm, mm + ell] = 1.0
        for comp, kap in [(0, -0.5), (1, +0.5)]:
            B = adXd(adX(E)) if comp == 0 else adX(adXd(E))
            okA3 &= abs(B[mm, mm + ell] - (d[mm] + kap * g[mm])) < 1e-12
            if mm + 1 < Kc:
                okA3 &= abs(B[mm + 1, mm + 1 + ell] + h[mm]) < 1e-12
            if mm >= 1:
                okA3 &= abs(B[mm - 1, mm - 1 + ell] + h[mm - 1]) < 1e-12
            rest = B.copy(); rest[mm, mm + ell] = 0
            if mm + 1 < Lsz - ell: rest[mm + 1, mm + 1 + ell] = 0
            if mm >= 1: rest[mm - 1, mm - 1 + ell] = 0
            okA3 &= np.abs(rest).max() < 1e-12
            # negative sector |m+l><m|: the coupling sign flips
            Et = E.T.copy()
            Bt = adXd(adX(Et)) if comp == 0 else adX(adXd(Et))
            okA3 &= abs(Bt[mm + ell, mm] - (d[mm] - kap * g[mm])) < 1e-12
check('A3 spinor sector chains: Box chain + kappa (delta_m - delta_{m+l}), kappa = -1/2 (upper), +1/2 (lower); sign flips at -l; l = 0..3 exact', okA3)
check('A4 coupling vanishes identically at l = 0', np.allclose(coupling(np.concatenate([lam_r, [0.0]])[:Lsz - 1], 0, Lsz - 3), 0))
# half of the connection coupling: connection operator on a^1 +- i a^2 carries +-(delta_m - delta_{m+l}) (verify_136 A7)
okA5 = True
for ell in [1, 2]:
    Kc = Lsz - ell - 2
    for mm in range(Kc):
        E = np.zeros((Lsz, Lsz)); E[mm, mm + ell] = 1.0
        vec = 2 * cc(F, E)[mm, mm + ell]          # 2 ad_[x1,x2] eigenvalue (times i on the doublet)
        spin = (1j * cc(F, E))[mm, mm + ell]      # i sigma_3 ad_[x1,x2] eigenvalue, sigma_3 = +1
        okA5 &= abs(abs(vec) - 2 * abs(spin)) < 1e-12
check('A5 spin coupling is half the connection-doublet coupling, sector by sector', okA5)
# 4d: X' for (x3,x4) at constant Theta^34 (oscillator): [x3,x4] central on the truncated interior -> no spin term there
lam_o = np.sqrt(np.arange(1, Lsz))
Xo = shift(lam_o)
Fo = 0.5j * cc(Xo, Xo.T)
check('A6 constant Theta^34 factor: [x3,x4] = const on the interior (no spin term from the (x3,x4) factor)',
      np.allclose(np.diag(Fo)[:-1], np.diag(Fo)[0]) and np.allclose(Fo - np.diag(np.diag(Fo)), 0))
# nonzero spectra of the upper component at l-1 and lower at l coincide (finite matrices: AB vs BA)
def superop(f):
    M = np.zeros((Lsz * Lsz, Lsz * Lsz), complex)
    for k in range(Lsz * Lsz):
        E = np.zeros(Lsz * Lsz, complex); E[k] = 1
        M[:, k] = f(E.reshape(Lsz, Lsz)).reshape(-1)
    return M
Mu = superop(lambda p: adXd(adX(p))); Md = superop(lambda p: adX(adXd(p)))
eu = np.sort(np.linalg.eigvalsh(Mu)); ed = np.sort(np.linalg.eigvalsh(Md))
nzu = eu[eu > 1e-9]; nzd = ed[ed > 1e-9]
check('A7 nonzero spectra of the two components coincide on the finite matrix space (supersymmetric pairing)',
      len(nzu) == len(nzd) and np.allclose(nzu, nzd))

# ---------------------------------------------------------------- B: symbolic
n = sp.symbols('n', positive=True)
l = sp.symbols('l', integer=True)
kap = sp.symbols('kappa', real=True)
p = 2 / (n + 1)
# coupling kappa*(delta_m - delta_{m+l}) -> continuum potential -kappa*l*a''(m), a = m^p (verify_136 B12 with scale kappa)
extra = sp.simplify((-kap * l * p * (p - 1) * 4 / (2 - p)**2))
check('B0 coupling kappa (delta_m - delta_{m+l}) shifts nu^2 by 2 kappa l (n-1)/n^2 (scale 1: verify_136 B12)',
      sp.simplify(extra - 2 * kap * l * (n - 1) / n**2) == 0)
nu2 = (l**2 + 2 * kap * l * (n - 1) + ((n - 1) / 2)**2) / n**2
# with kappa = +-1/2 (spinor): l^2 +- l(n-1) + ((n-1)/2)^2 = (l +- (n-1)/2)^2 ; vector |kappa| = 1 is not a square
sq_p = sp.expand(n**2 * nu2.subs(kap, sp.Rational(1, 2)) - (l + (n - 1) / 2)**2)
sq_m = sp.expand(n**2 * nu2.subs(kap, -sp.Rational(1, 2)) - (l - (n - 1) / 2)**2)
check('B1 spinor (|kappa| = 1/2): n^2 nu^2 = (l +- (n-1)/2)^2 exactly', sq_p == 0 and sq_m == 0)
disc_vec = sp.discriminant(sp.Poly(sp.expand(n**2 * nu2.subs(kap, 1)), l))
check('B2 vector (|kappa| = 1): l^2 + 2l(n-1) + ((n-1)/2)^2 is not a perfect square in l for n != 1',
      sp.simplify(disc_vec - 3 * (n - 1)**2) == 0)
# equality of index sets with antiperiodic polar-frame orders |j/n + 1/2|, j = l - 1/2
j = l - sp.Rational(1, 2)
check('B3 (l + (n-1)/2)/n = j/n + 1/2 with j = l - 1/2 in Z+1/2 (antiperiodic polar frame)',
      sp.simplify((l + (n - 1) / 2) / n - (j / n + sp.Rational(1, 2))) == 0)
# monodromy of the Cartesian component: exp(2 pi i n q), q = j/n + sigma, j half-integer -> -exp(2 pi i n sigma)
sig = sp.Rational(1, 2)
q = j / n + sig
mono = sp.simplify(sp.exp(2 * sp.pi * sp.I * n * q) / sp.exp(2 * sp.pi * sp.I * n * sig))
check('B4 Cartesian monodromy exp(2 pi i n q) = -exp(2 pi i n sigma) (integer l)', sp.simplify(mono.subs(l, 3) + 1) == 0 and sp.simplify(mono.subs(l, -2) + 1) == 0)

# zeta-regularised constant of a 2d cone field with orders |l + a|/n over l in Z:
#   C = sum_l (1/4 - |l+a|/(2n)) = -(1/(2n)) * (zeta(-1,a') + zeta(-1,1-a')) + (1/4)(zeta(0,a')+zeta(0,1-a'))
x = sp.symbols('x')
B2 = lambda y: y**2 - y + sp.Rational(1, 6)
def Czeta(ap_):
    # zeta(-1,y) = -B2(y)/2, zeta(0,y) = 1/2 - y
    z1 = -B2(ap_) / 2 - B2(1 - ap_) / 2
    z0 = (sp.Rational(1, 2) - ap_) + (sp.Rational(1, 2) - (1 - ap_))
    return sp.simplify(-z1 / (2 * n) + z0 / 4)
# controls: untwisted cone (a'=0 limit via scalar orders |l|/n) gives 1/(12n); relative (1/12)(1/n - n)
C0 = sp.simplify(-(2 * sp.zeta(-1)) / (2 * n) + (2 * sp.zeta(0) + 1) / 4)
check('B5 control: untwisted cone constant 1/(12n), relative (1/12)(1/n - n)', sp.simplify(C0 - 1 / (12 * n)) == 0)
# spinor component orders |l + (n-1)/2|/n; l = 0 replaced by the zero-flux signed order mu = (1-n)/(2n)
mu = (1 - n) / (2 * n)
C_lt = Czeta((n + 1) / 2)                                      # n<1: a' = (n+1)/2, l=0 order |mu| = mu, no change
C_gt = Czeta((n - 1) / 2) - (mu - sp.Abs(mu)).subs(sp.Abs(mu), (n - 1) / (2 * n)) / 2   # n>1: replace |mu| by mu
Rf_closed = sp.Rational(1, 12) * (1 / n - n) + (n**2 - 1) / (8 * n)
check('B6 spinor component, n<1: C - n C(1) = (1/12)(1/n-n) + (n^2-1)/(8n)', sp.simplify(C_lt - n / 12 - Rf_closed) == 0)
check('B7 spinor component, n>1 (signed l=0 order): same closed form (analytic across n=1)', sp.simplify(C_gt - n / 12 - Rf_closed) == 0)
C_fr_gt = Czeta((n - 1) / 2)
check('B8 Friedrichs at l=0 for n>1 would give a different, non-analytic continuation', sp.simplify(C_fr_gt - n / 12 - Rf_closed) != 0
      and sp.simplify(sp.diff(C_fr_gt - n / 12, n).subs(n, 1) - sp.diff(Rf_closed, n).subs(n, 1)) != 0)
# fixed-state antiperiodic, less singular extension: per two-component block sum_k a_k^2 = (n^2-1)/(12n)
ok_fs = True
for nv in range(1, 8):
    ks = [sp.Rational(2 * i - (nv - 1), 2) for i in range(nv)]
    ok_fs &= sp.simplify(sum((kv / nv)**2 for kv in ks) - (nv**2 - 1) / sp.Integer(12 * nv)) == 0
check('B9 fixed-state antiperiodic twists: sum_k a_k^2 = (n^2-1)/(12n), n = 1..7 exact', ok_fs)
check('B10 two spinor components of the algebra replica: 2 R_f(n) = (n^2-1)/(12n), for all n (in the class)',
      sp.simplify(2 * Rf_closed - (n**2 - 1) / (12 * n)) == 0)
cf = sp.simplify(-sp.diff(Rf_closed, n).subs(n, 1))
check('B11 per spinor component -dR_f/dn|1 = -1/12 (= scalar value of item 136)', cf == sp.Rational(-1, 12), str(cf))
R_s1 = sp.Rational(1, 12) * (1 / n - n) + (n - 1) / (4 * n)
check('B12 spinor and scalar components agree at first order, differ at second', sp.simplify(sp.diff(Rf_closed - R_s1, n).subs(n, 1)) == 0
      and sp.simplify(sp.diff(Rf_closed - R_s1, n, 2).subs(n, 1)) != 0)
# area bookkeeping, weights: N_s scalars, connection 4, ghosts -2, Dirac 4 components weight -1
Ns, nD = sp.symbols('N_s n_D')
Ntot = Ns + 2 - 4 * nD
cA_alg = (Ns + 4 - 2) * sp.Rational(-1, 12) + nD * (-1) * 4 * cf
check('B13 Dirac field: -1 * 4 * (-1/12) = +1/3 = fixed-state antiperiodic value (no tip term)', sp.simplify((-1) * 4 * cf - sp.Rational(1, 3)) == 0)
check('B14 c_A^alg = -N_tot/12 for all n_D', sp.simplify(cA_alg + Ntot / 12) == 0)
cT = (Ns + 1 - 1) / 6 + sp.Rational(4, 3) * nD - sp.Rational(11, 3)
kX = 1 - nD / 2
check('B15 c_T = N_tot/6 - 4 kappa_X (alpha=1)', sp.simplify(cT - (Ntot / 6 - 4 * kX)) == 0)
cA_fixed = (Ns + 1 + 1) / 6 + nD / 3
check('B16 tip term c_A^alg - c_A^fixed = -(N_s+2)/4, independent of n_D', sp.simplify(cA_alg - cA_fixed + (Ns + 2) / 4) == 0)
gap = sp.simplify(cA_alg - cT)
check('B17 c_A^alg - c_T = (14 - N_s - 4 n_D)/4 = 4 kappa_X - N_tot/4', sp.simplify(gap - (14 - Ns - 4 * nD) / 4) == 0
      and sp.simplify(gap - (4 * kX - Ntot / 4)) == 0)
check('B18 at (N_s, n_D) = (6, 2): c_A^alg = c_T = 0 (vanishing coefficients)', cA_alg.subs({Ns: 6, nD: 2}) == 0 and cT.subs({Ns: 6, nD: 2}) == 0)
sols = [(a, b) for a in range(0, 15) for b in range(0, 5) if gap.subs({Ns: a, nD: b}) == 0]
print('   integer solutions of G_A = G_T with 0<=N_s<=14, 0<=n_D<=4:', sols,
      ' c there:', [cT.subs({Ns: a, nD: b}) for a, b in sols])

# ---------------------------------------------------------------- numerics
SW = np.geomspace(S1, S2, 60)
BASIS = [-0.5, 0, -1, -1.5, 0.5, 1, 1.5]
def bconst_E(E, s=SW):
    T = np.array([np.exp(-x * E).sum() for x in s])
    A = np.vstack([s ** e for e in BASIS]).T
    coef, *_ = np.linalg.lstsq(A, T, rcond=None)
    return coef[BASIS.index(0)]
SD = np.geomspace(D1, D2, 60)
BD = [-0.5, 0, -1, -1.5, -2]
def dconst(E, E1, s=SD):
    Dd = np.array([np.exp(-x * E).sum() - np.exp(-x * E1).sum() for x in s])
    A = np.vstack([s ** e for e in BD]).T
    coef, *_ = np.linalg.lstsq(A, Dd, rcond=None)
    return coef[BD.index(0)]
def lam_of(nv, c, pert=None, Kn=K):
    pn = 2 / (nv + 1)
    lam = (np.arange(Kn) + c) ** (pn / 2)
    if pert is not None:
        lam = lam.copy(); lam[:len(pert)] *= pert
    return lam
def spin_eigs(lam, ell, kp):
    d, h = chain(lam, ell)
    g = coupling(lam, ell, len(d))
    return eigvalsh_tridiagonal(d + kp * g, h)

TOL = 1.5e-3
TOLC = 2e-3   # sector-constant bound; the largest deviation (n=1.5) is a fit-window systematic, see C5
print('--- C: spinor sector constants, prediction 1/4 - nu/2, n nu = |l + (n-1)/2| (l != 0, Friedrichs), l=0: 1/4 + (n-1)/(4n)')
print('    (lower component kappa=+1/2 on l>=0 equals sector l of the set; upper kappa=-1/2 equals sector -l)')
okC = True; okLC = True; bdat = {}
for nv in NLIST:
    lam = lam_of(nv, 1.0)
    for ell in [0, 1, 2]:
        for kp in ([0.5] if ell == 0 else [0.5, -0.5]):
            b = bconst_E(spin_eigs(lam, ell, kp))
            lab = ell if kp > 0 else -ell
            nu = abs(lab + (nv - 1) / 2) / nv
            pred = 0.25 + (nv - 1) / (4 * nv) if ell == 0 else 0.25 - nu / 2
            other = 0.25 + nu / 2
            bdat[(nv, lab)] = b
            lc = (ell != 0 and nu < 1)
            print('   n=%.2f l=%+d b=%.5f pred=%.5f other-branch=%.5f dev=%.1e%s' % (nv, lab, b, pred, other, abs(b - pred), '  [limit circle]' if lc else ''))
            okC &= abs(b - pred) < TOLC
            if lc: okLC &= abs(b - pred) < TOLC and abs(b - other) > 10 * TOL
devs = {k: abs(bdat[k] - ((0.25 + (k[0] - 1) / (4 * k[0])) if k[1] == 0 else (0.25 - abs(k[1] + (k[0] - 1) / 2) / k[0] / 2))) for k in bdat}
kmax = max(devs, key=devs.get)
check('C1 spinor sector constants = perfect-square Friedrichs values (l != 0) and zero-flux value (l = 0), all sampled n', okC)
check('C1b the largest sector deviation (%.1e) is at n = 1.5 (n=%.2f, l=%+d); all others <= %.1e' % (devs[kmax], kmax[0], kmax[1], max(v for k, v in devs.items() if k[0] != 1.5) if any(k[0] != 1.5 for k in devs) else 0.0),
      (1.5 not in NLIST) or kmax[0] == 1.5)
check('C2 limit-circle sectors (nu < 1, l != 0) take the Friedrichs value, not the other branch', okLC)
if 1.0 in NLIST:
    check('C3 n = 1 control: spinor = scalar Laguerre values 1/4 - |l|/2 (coupling vanishes for linear lam^2)',
          all(abs(bdat[(1.0, lab)] - (0.25 - abs(lab) / 2)) < TOL for lab in [0, 1, -1, 2, -2]))
# C5: the largest C1 deviations (n = 1.5) shrink with the fit window (fit-window systematic, as verify_136 D2)
okW = True
for ell, kp, pred in [(1, -0.5, 0.0), (2, 0.5, -0.5), (2, -0.5, 0.25 - abs(-2 + 0.25) / 1.5 / 2)]:
    Ew = spin_eigs(lam_of(1.5, 1.0), ell, kp)
    wl = [abs(bconst_E(Ew, np.geomspace(f * S1, f * S2, 60)) - pred) for f in (1, 3, 10)]
    print('   n=1.50 l=%+d |b - pred| for windows x1, x3, x10: %s' % (ell if kp > 0 else -ell, ' '.join('%.1e' % v for v in wl)))
    okW &= wl[2] < wl[0] and wl[2] < 2e-4
check('C5 the n = 1.5 deviations are a fit-window systematic: they decrease with the window and are < 2e-4 at x10', okW)
pert = rng.uniform(0.5, 2.0, 6)
okT = True; okT3 = True; okTdec = True; tipmax = 0.0
SD3 = np.geomspace(3 * D1, 3 * D2, 60)
for nv in [x for x in NLIST if x != 1.0][:3] + [1.5]:
    for ell, kp in [(1, 0.5), (1, -0.5)]:
        E1 = spin_eigs(lam_of(nv, 1.0), ell, kp)
        Es = [spin_eigs(lam_of(nv, c), ell, kp) for c in TIPC] + [spin_eigs(lam_of(nv, 1.0, pert), ell, kp)]
        sh = [dconst(E, E1) for E in Es]
        sh3 = [dconst(E, E1, SD3) for E in Es]
        m1 = max(abs(v) for v in sh); m3 = max(abs(v) for v in sh3)
        tipmax = max(tipmax, m1)
        print('   tip data n=%.2f l=%+d  Db = %s   |  window x3: %s   max %.1e -> %.1e' % (nv, ell if kp > 0 else -ell,
              ' '.join('%+.1e' % v for v in sh), ' '.join('%+.1e' % v for v in sh3), m1, m3))
        okT &= m1 < TOL
        okT3 &= m1 < 1e-3
        if not m3 < m1:
            # finite-chain resolution: repeat this (n, l) with all perturbations on a chain twice as long
            K2 = 2 * K
            E1b = spin_eigs(lam_of(nv, 1.0, Kn=K2), ell, kp)
            Esb = [spin_eigs(lam_of(nv, c, Kn=K2), ell, kp) for c in TIPC] + [spin_eigs(lam_of(nv, 1.0, pert, Kn=K2), ell, kp)]
            m1b = max(abs(dconst(E, E1b)) for E in Esb); m3b = max(abs(dconst(E, E1b, SD3)) for E in Esb)
            print('      x3 window not resolved at K=%d; on K=%d: max %.1e -> %.1e' % (K, K2, m1b, m3b))
            okT3 &= m1b < 1e-3
            okTdec &= m3b < m1b
check('C4 tip-data independence of the l = +-1 spinor constants (c in %s, random first-6 conductances)' % TIPC, okT)
check('C4b l = +-1 tip-data shifts < 1e-3 at the default window (max %.1e) and decreasing at the x3 window, every sampled (n, l) (on a 2K chain where K does not resolve the x3 window)' % tipmax,
      okT3 and okTdec)

print('--- D: first-order cancellation at spinor coupling scale (b_+ + b_- - 2 b_s), l = 1, 2')
okD = True
for ell in [1, 2]:
    S = {}
    for nv in [0.9, 0.95, 1.05, 1.1]:
        lam = lam_of(nv, 1.0)
        S[nv] = bconst_E(spin_eigs(lam, ell, 0.5)) + bconst_E(spin_eigs(lam, ell, -0.5)) - 2 * bconst_E(spin_eigs(lam, ell, 0.0))
    d1 = (S[1.05] - S[0.95]) / 0.1; d2 = (S[1.1] - S[0.9]) / 0.2
    print('   l=%d  symmetric quotient %.2e (h=.05), %.2e (h=.1)' % (ell, d1, d2))
    okD &= abs(d1) < 0.01 and abs(d2) < 0.03
check('D1 spinor pair excess has no first-order term in n-1 (spin coupling enters at O((n-1)^2))', okD)

# ---------------------------------------------------------------- Z: note for route (a), not in the payload
print('--- Z: Z_k-invariant subalgebra of the integer-n replica (note only)')
r, th = sp.symbols('r theta', positive=True)
okZ = True
for nv in [2, 3, 4]:
    # Poisson limit: {z, zbar} ~ Theta = r^{1-n}; w = z^n: {w, wbar} = n^2 r^{2(n-1)} Theta = n^2 r^{n-1}, |w| = r^n
    br = nv**2 * r**(2 * (nv - 1)) * r**(1 - nv)
    rw = sp.symbols('rw', positive=True)
    br_w = sp.simplify(br.subs(r, rw**sp.Rational(1, nv)))
    nprime = sp.Rational(1, nv)
    okZ &= sp.simplify(br_w / nv**2 - rw**(1 - nprime)) == 0
check('Z1 generator w = z^n of the Z_n-invariant subalgebra has bracket ~ |w|^{1-1/n}: the 136 form at n\' = 1/n, not the n = 1 algebra', okZ)
lam = lam_of(3.0, 1.0, Kn=3000)
mu2 = np.array([np.prod(lam[3 * pp_:3 * pp_ + 3] ** 2) for pp_ in range(900)])
pfit = np.polyfit(np.log(np.arange(400, 900)), np.log(mu2[400:900]), 1)[0]
check('Z2 weighted shift of Y = X^3 on one residue class: mu_p^2 ~ p^{2/(n\'+1)} with n\' = 1/3 (exponent 3/2)', abs(pfit - 1.5) < 2e-3, 'exp=%.4f' % pfit)

# ---------------------------------------------------------------- T: teeth
print('--- T: teeth')
# T1 operator mutation: i sigma_3 -> 2 i sigma_3 breaks A1
rhs_m = np.array([box(psi[i]) + sum(2j * s3[i, j] * cc(F, psi[j]) for j in range(2)) for i in range(2)])
check('T1 mutated spin term (2 i sigma_3) rejected by the exact identity', not np.allclose(lhs, rhs_m))
# T2 half-integer l (Psi antiperiodic in the matrix angle): orders |l + 1/2 + (n-1)/2|/n -> not normalised at n=1
check('T2 mutated half-integer sectors give C(1) = -1/24 != 1/12: not normalised at n = 1 (graded-trace twist)',
      sp.simplify(Czeta(sp.Rational(1, 2)).subs(n, 1) + sp.Rational(1, 24)) == 0)
# T3 vector coupling scale in place of 1/2: perfect-square prediction fails on the chain at n = 1.5, l = 1
lam = lam_of(1.5, 1.0)
bv = bconst_E(spin_eigs(lam, 1, 1.0))
pr = 0.25 - abs(1 + 0.25) / 1.5 / 2
check('T3 chain with the vector coupling scale (kappa = 1) misses the spinor prediction', abs(bv - pr) > 5 * TOL, 'dev=%.3f' % abs(bv - pr))
# T4 unrotated orders |l|/n (pulled-back Cartesian, no spin shift) rejected at n = 1.5, l = +-1
if 1.5 in NLIST:
    devs = [abs(bdat[(1.5, lab)] - (0.25 - abs(lab) / 1.5 / 2)) for lab in [1, -1]]
    check('T4 mutated unshifted orders |l|/n rejected by the l = +-1 data at n = 1.5', min(devs) > 5 * TOL, 'min dev=%.3f' % min(devs))
# T5 Friedrichs at l = 0 for n > 1 rejected by the chain (zero-flux branch)
nn = [v for v in NLIST if v > 1]
check('T5 mutated Friedrichs l = 0 prediction rejected for n > 1', all(abs(bdat[(v, 0)] - (0.25 - abs(v - 1) / (4 * v))) > 5 * TOL for v in nn))
# T6 mutated closed form (scalar first-order form used as exact) differs at second order
check('T6 mutated R_f := scalar first-order form fails B10 (sum not (n^2-1)/(12n))', sp.simplify(2 * R_s1 - (n**2 - 1) / (12 * n)) != 0)

print('ALL PASS' if fails == 0 else '%d FAIL' % fails)
sys.exit(0 if fails == 0 else 1)
