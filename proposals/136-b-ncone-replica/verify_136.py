#!/usr/bin/env python
"""Item 136 (B.ncone-replica): replica built from the matrix algebra, algebra-regulated tip.

Sections
  A  exact finite-matrix identities for the weighted-shift (generalized oscillator) configuration
  B  symbolic: Bessel reduction, branch selected by zero flux, first-order area coefficients
  C  numerics: s-wave tip constant of the matrix chain, tip-data independence, analyticity in n
  D  numerics: l = 1, 2 scalar sectors (Friedrichs values), positive control n = 1 (Laguerre)
  E  numerics: connection doublet (coupling 2 ad_[x1,x2]), first-order cancellation, coupling scan
  T  teeth: tip potential (breaks Tr(Box phi)=0) and mutated predictions must FAIL as expected

Run:  python verify_136.py [--K 60000] [--seed 0] [--tipc 0.5,1,3] [--quick]
"""
import argparse, sys
import numpy as np
import sympy as sp
from scipy.linalg import eigvalsh_tridiagonal

ap = argparse.ArgumentParser()
ap.add_argument('--K', type=int, default=30000)
ap.add_argument('--seed', type=int, default=0)
ap.add_argument('--tipc', type=str, default='0.5,1,3')
ap.add_argument('--nlist', type=str, default='0.8,0.9,0.95,1.05,1.1,1.2,1.5')
ap.add_argument('--window', type=str, default='10,200')
ap.add_argument('--dwindow', type=str, default='100,3000')
args = ap.parse_args()
K = args.K
rng = np.random.default_rng(args.seed)
TIPC = [float(x) for x in args.tipc.split(',')]
NLIST = [float(x) for x in args.nlist.split(',')]
S1, S2 = [float(x) for x in args.window.split(',')]
D1, D2 = [float(x) for x in args.dwindow.split(',')]

fails = 0
def check(name, ok, info=''):
    global fails
    print(('PASS ' if ok else 'FAIL ') + name + ('  ' + info if info else ''))
    if not ok:
        fails += 1

# ---------------------------------------------------------------- A: exact finite identities
def shift(lam):
    L = len(lam) + 1
    X = np.zeros((L, L))
    for m, l in enumerate(lam):
        X[m, m + 1] = l          # X|m+1> = lam_m |m>
    return X

def box(X, phi):
    Xd = X.T
    c = lambda A, B: A @ B - B @ A
    return 0.5 * (c(X, c(Xd, phi)) + c(Xd, c(X, phi)))

def chain(lam, ell, neumann=True):
    """Restriction of Box to the sector phi = sum_m phi_m |m><m+ell| (ell >= 0)."""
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
    """Eigenvalues of 2 ad_[x1,x2] on |m><m+ell| for the doublet a1 +- i a2: +-(delta_m - delta_{m+ell})."""
    l2 = np.concatenate([lam ** 2, [0.0]])
    delta = l2 - np.concatenate([[0.0], l2[:-1]])     # delta_m = lam_m^2 - lam_{m-1}^2 = ([X,X^dag])_mm
    m = np.arange(Kc)
    return delta[m] - delta[m + ell]

Lsz = 14
lam_r = rng.uniform(0.5, 2.0, Lsz - 1)
X = shift(lam_r)
x1 = (X + X.T) / 2
x2 = (X - X.T) / (2j)
# Box equals sum_a [x_a,[x_a,.]]
phi = rng.normal(size=(Lsz, Lsz)) + 1j * rng.normal(size=(Lsz, Lsz))
cc = lambda A, B: A @ B - B @ A
boxA = cc(x1, cc(x1, phi)) + cc(x2, cc(x2, phi))
check('A1 Box = sum_a ad_{x_a}^2 (random weighted shift)', np.allclose(boxA, box(X, phi)))
# Tr(Box phi) = 0 for every phi (commutators are traceless)
check('A2 Tr(Box phi) = 0', abs(np.trace(boxA)) < 1e-10, '%.1e' % abs(np.trace(boxA)))
# sector restriction formula, interior rows exact
okA3 = True
for ell in [0, 1, 2, 3]:
    d, h = chain(lam_r, ell, neumann=False)
    Kc = len(d)
    for mm in range(Kc - 1):
        E = np.zeros((Lsz, Lsz)); E[mm, mm + ell] = 1.0
        B = box(X, E)
        okA3 &= abs(B[mm, mm + ell] - d[mm]) < 1e-12
        if mm + 1 < Kc:
            okA3 &= abs(B[mm + 1, mm + 1 + ell] + h[mm]) < 1e-12
        if mm >= 1:
            okA3 &= abs(B[mm - 1, mm - 1 + ell] + h[mm - 1]) < 1e-12
        rest = B.copy(); rest[mm, mm + ell] = 0
        if mm + 1 < Lsz - ell: rest[mm + 1, mm + 1 + ell] = 0
        if mm >= 1: rest[mm - 1, mm - 1 + ell] = 0
        okA3 &= np.abs(rest).max() < 1e-12
check('A3 sector chain formula (d_m, h_m = lam_m lam_{m+l}) exact, l=0..3', okA3)
# truncated matrix: l=0 sector is the Neumann chain exactly (last row included)
d0, h0 = chain(np.concatenate([lam_r, [0.0]]), 0, neumann=False)
dN = np.array([box(X, np.diag(np.eye(Lsz)[k]))[k, k] for k in range(Lsz)])
check('A4 truncated X: l=0 block is the Neumann chain incl. last site', np.allclose(dN, np.concatenate([[lam_r[0]**2], lam_r[:-1]**2 + lam_r[1:]**2, [lam_r[-1]**2]])))
# [x1,x2] diagonal, commutes with diagonal phi; doublet eigenvalues
F = cc(x1, x2)
check('A5 [x1,x2] = (i/2)[X,X^dag] diagonal', np.allclose(F, 0.5j * cc(X, X.T)) and np.allclose(F, np.diag(np.diag(F))))
Dg = np.diag(rng.normal(size=Lsz))
check('A6 ad_[x1,x2] vanishes on the l=0 sector', np.allclose(cc(F, Dg), 0))
okA7 = True
for ell in [1, 2]:
    Kc = Lsz - ell - 2
    g = coupling(np.concatenate([lam_r, [0.0]])[:Lsz - 1], ell, Kc)
    for mm in range(Kc):
        E = np.zeros((Lsz, Lsz)); E[mm, mm + ell] = 1.0
        # O_ab A_b with A = (E, s i E)/.. : 2 ad_F acting on doublet; a_+ = a1 + i a2 eigenvector
        for sgn in [+1, -1]:
            A1, A2 = E, -1j * sgn * E          # a1 + i*sgn... chosen so that coupling diagonalises
            O1 = 2 * cc(cc(x1, x2), A2)
            O2 = 2 * cc(cc(x2, x1), A1)
            lamb = O1[mm, mm + ell] / A1[mm, mm + ell]
            okA7 &= np.allclose(O1, lamb * A1) and np.allclose(O2, lamb * A2)
            okA7 &= abs(abs(lamb) - abs(g[mm])) < 1e-12
check('A7 doublet coupling 2 ad_[xa,xb] diagonal: +-(delta_m - delta_{m+l})', okA7)

# ---------------------------------------------------------------- B: symbolic
n, m, t, p, ell_s = sp.symbols('n m t p ell', positive=True)
pp = 2 / (n + 1)
# Poisson limit: lam_m^2 = r^2, [X,X^dag] = 2 theta, theta = r^{1-n}  =>  d(r^2)/dm ~ (r^2)^{(1-n)/2}
okB1 = True
for nv in [sp.Rational(3, 2), sp.Rational(4, 5), sp.Rational(7, 3)]:
    sol = ((nv + 1) * m) ** (2 / (nv + 1))
    okB1 &= sp.simplify(sp.diff(sol, m) - 2 * sol ** ((1 - nv) / 2)) == 0
check('B1 lam_m^2 = ((n+1)m)^{2/(n+1)} solves d(lam^2)/dm = 2 (lam^2)^{(1-n)/2} (n = 3/2, 4/5, 7/3 exact)', okB1)
# continuum H = -d/dm m^p d/dm ; t = m^{(2-p)/2} * 2/(2-p): H = -(d_t^2 + q/t d_t), q = p/(2-p)
f = sp.Function('f')
q = p / (2 - p)
okB2 = True
for pv in [sp.Rational(1, 2), sp.Rational(4, 5), sp.Rational(6, 5), sp.Rational(3, 2)]:
    qv = pv / (2 - pv)
    mt = ((2 - pv) * t / 2) ** (2 / (2 - pv))
    dm_dt = sp.diff(mt, t)
    d_m = lambda expr: sp.diff(expr, t) / dm_dt
    Hphi = -d_m(mt ** pv * d_m(f(t)))
    target = -(sp.diff(f(t), t, 2) + qv / t * sp.diff(f(t), t))
    okB2 &= sp.simplify(Hphi - target) == 0
check('B2 -d_m m^p d_m = -(d_t^2 + (q/t) d_t), q = p/(2-p), t = (2/(2-p)) m^{(2-p)/2} (p = 1/2, 4/5, 6/5, 3/2 exact)', okB2)
# zero-mode solutions 1 and m^{1-p}; flux m^p phi' : zero only for phi = const
B_ = sp.symbols('B')
phi0 = 1 + B_ * m ** (1 - p)
flux = sp.simplify(m ** p * sp.diff(phi0, m))
check('B3 flux of A + B m^{1-p} is B(1-p): zero flux <=> B = 0 (phi ~ const)', sp.simplify(flux - B_ * (1 - p)) == 0)
# chi = t^{(q-1)/2} phi maps to Bessel with nu = |q-1|/2 ; branch phi=const <=> chi ~ t^mu, mu=(q-1)/2
mu = sp.simplify(((q - 1) / 2).subs(p, pp))
check('B4 mu = (q-1)/2 at p = 2/(n+1) equals (1-n)/(2n)', sp.simplify(mu - (1 - n) / (2 * n)) == 0)
check('B5 |mu| = |n-1|/(2n) = s-wave index of the Poisson-structure cone', sp.simplify(mu.subs(n, sp.Rational(3, 2)) + sp.Rational(1, 6)) == 0)
# first-order area coefficient per component: R(n) = (1/12)(1/n - n) - mu/2
R = sp.Rational(1, 12) * (1 / n - n) - mu / 2
c_alg = sp.simplify(-sp.diff(R, n).subs(n, 1))
check('B6 c per component = -dR/dn|1 = 1/6 - 1/4 = -1/12', c_alg == sp.Rational(-1, 12), str(c_alg))
R_fried_minus = sp.Rational(1, 12) * (1 / n - n) - (1 - n) / (4 * n)   # Friedrichs, n<1 side
R_fried_plus = sp.Rational(1, 12) * (1 / n - n) - (n - 1) / (4 * n)    # Friedrichs, n>1 side
check('B7 Friedrichs branch non-analytic: one-sided values -1/12 (n<1), 5/12 (n>1)',
      -sp.diff(R_fried_minus, n).subs(n, 1) == sp.Rational(-1, 12) and -sp.diff(R_fried_plus, n).subs(n, 1) == sp.Rational(5, 12))
# sector weights (bosonic, n_D=0): N_s scalars, connection 4 components, ghosts weight -2
Ns = sp.symbols('N_s')
cA_alg = Ns * c_alg + 4 * c_alg - 2 * c_alg
Ntot = Ns + 2
cT = Ntot / 6 - 4
check('B8 c_A^alg = -N_tot/12 (matches second column of the table)', sp.simplify(cA_alg + Ntot / 12) == 0)
check('B9 c_A^alg - c_T = (14 - N_s)/4 ; vanishes only at N_s = 14', sp.simplify(cA_alg - cT - (14 - Ns) / 4) == 0
      and sp.solve(sp.Eq(cA_alg, cT), Ns) == [14])
cA_fixed = Ntot / 6
kX = sp.symbols('kappa_X')
check('B10 tip term c_A^alg - c_A^fixed = -(N_s+2)/4 is kappa_X-free; equals -4 kappa_X(=1) only at N_s=14',
      sp.simplify(cA_alg - cA_fixed + Ntot / 4) == 0 and sp.solve(sp.Eq(-Ntot / 4, -4), Ns) == [14])
# doublet indices in the Poisson limit: nu^2 = (l^2 +- 2 l (n-1) + ((n-1)/2)^2)/n^2 ; first order cancels in +- sum
l = sp.symbols('l', positive=True)
gs = sp.symbols('g', real=True)
nup = sp.sqrt(l**2 + 2*gs*l*(n - 1) + ((n - 1) / 2)**2) / n
num = sp.sqrt(l**2 - 2*gs*l*(n - 1) + ((n - 1) / 2)**2) / n
nus = sp.sqrt(l**2 + ((n - 1) / 2)**2) / n
first = sp.simplify(sp.diff(nup + num - 2 * nus, n).subs(n, 1))
check('B11 doublet: d/dn (nu_+ + nu_- - 2 nu_scalar)|_{n=1} = 0 for every l>0 and every coupling scale g', first == 0)
# continuum potential for the doublet: +-(delta_m - delta_{m+l}) -> -+ l a''(m), a = m^p ; extra nu^2 = +-2l(n-1)/n^2
kap_g = -l * p * (p - 1)
extra = sp.simplify((kap_g * 4 / (2 - p)**2).subs(p, pp))
check('B12 coupling -l a\'\' maps to nu^2 shift 2 l (n-1)/n^2', sp.simplify(extra - 2 * l * (n - 1) / n**2) == 0)
kap_c = l**2 / (n + 1)**2
lhs = (((q - 1) / 2)**2 + 4 * kap_c / (2 - p)**2).subs(p, pp)
check('B13 centrifugal l^2/(n+1)^2 m^{p-2} gives nu^2 = (l^2+beta^2)/n^2', sp.simplify(lhs - (l**2 + ((n - 1) / 2)**2) / n**2) == 0)

# ---------------------------------------------------------------- numerics
SW = np.geomspace(S1, S2, 60)
BASIS = [-0.5, 0, -1, -1.5, 0.5, 1, 1.5]
def bconst(d, h, s=SW):
    E = eigvalsh_tridiagonal(d, h)
    T = np.array([np.exp(-x * E).sum() for x in s])
    A = np.vstack([s ** e for e in BASIS]).T
    coef, *_ = np.linalg.lstsq(A, T, rcond=None)
    return coef[BASIS.index(0)]

def lam_of(n, c, pert=None, Kn=K):
    pn = 2 / (n + 1)
    lam = (np.arange(Kn) + c) ** (pn / 2)
    if pert is not None:
        lam = lam.copy(); lam[:len(pert)] *= pert
    return lam

TOL = 1.5e-3
print('--- C: s-wave (l=0) tip constant at c=1, prediction 1/4 + (n-1)/(4n) [zero-flux branch]; Friedrichs 1/4 - |n-1|/(4n)')
print('    tip-data shift Db = b(tip data) - b(c=1), fitted on the difference of heat traces over s in [%g,%g]' % (D1, D2))
SD = np.geomspace(D1, D2, 60)
BD = [-0.5, 0, -1, -1.5, -2]
def dconst(E, E1, s=SD):
    D = np.array([np.exp(-x * E).sum() - np.exp(-x * E1).sum() for x in s])
    A = np.vstack([s ** e for e in BD]).T
    coef, *_ = np.linalg.lstsq(A, D, rcond=None)
    return coef[BD.index(0)]
pert = rng.uniform(0.5, 2.0, 6)
bC = {}
okC = True; okCtip = True
for nv in NLIST:
    d1, h1 = chain(lam_of(nv, 1.0), 0)
    E1 = eigvalsh_tridiagonal(d1, h1)
    b1 = bconst(d1, h1)
    shifts = []
    for c in [x for x in TIPC if x != 1.0]:
        shifts.append(dconst(eigvalsh_tridiagonal(*chain(lam_of(nv, c), 0)), E1))
    shifts.append(dconst(eigvalsh_tridiagonal(*chain(lam_of(nv, 1.0, pert), 0)), E1))
    pred = 0.25 + (nv - 1) / (4 * nv)
    fr = 0.25 - abs(nv - 1) / (4 * nv)
    bC[nv] = b1
    print('   n=%.3f  b(c=1)=%.5f  pred=%.5f  friedrichs=%.5f  dev=%.1e   Db=%s' % (nv, b1, pred, fr, abs(b1 - pred), ' '.join('%+.1e' % x for x in shifts)))
    okC &= abs(b1 - pred) < TOL
    okCtip &= max(abs(x) for x in shifts) < TOL
check('C1 s-wave constant = 1/4 + (n-1)/(4n) at all sampled n', okC)
check('C2 tip-data independence of the constant (c in %s, random first-6 conductances)' % [x for x in TIPC if x != 1.0], okCtip)
nn = [x for x in NLIST if x > 1]
okC3 = all(abs(bC[x] - (0.25 - abs(x - 1) / (4 * x))) > 5 * TOL for x in nn)
check('C3 n>1 values differ from the Friedrichs branch (branch is the zero-flux one)', okC3)
hstep = 0.05
bp = bconst(*chain(lam_of(1 + hstep, 1.0), 0)); bm = bconst(*chain(lam_of(1 - hstep, 1.0), 0))
slope = (bp - bm) / (2 * hstep)
check('C4 analytic at n=1: symmetric slope = 1/4 (contact Q=1/4)', abs(slope - (1/(4*(1+hstep)) + 1/(4*(1-hstep)))/2) < 0.03, 'slope=%.4f' % slope)

print('--- D: scalar l=1,2 sectors, prediction 1/4 - nu_l/2, nu_l = sqrt(l^2+((n-1)/2)^2)/n')
okD = True
for ell in [1, 2]:
    for nv in [1.0, 0.9, 1.1, 1.2, 1.5]:
        b = bconst(*chain(lam_of(nv, 1.0), ell))
        nu = np.sqrt(ell**2 + ((nv - 1) / 2)**2) / nv
        pred = 0.25 - nu / 2
        print('   l=%d n=%.2f b=%.5f pred=%.5f other-branch=%.5f' % (ell, nv, b, pred, 0.25 + nu / 2))
        okD &= abs(b - pred) < TOL
check('D1 scalar l=1,2 constants = Friedrichs values (incl. n=1 Laguerre control, n>1 limit-circle l=1)', okD)
# window convergence of the largest D1 deviation (l=1, n=1.5): fit over larger proper times
Ed = eigvalsh_tridiagonal(*chain(lam_of(1.5, 1.0), 1))
nu15 = np.sqrt(1 + 0.0625) / 1.5
wl = []
for (a_, b_) in [(S1, S2), (3 * S1, 3 * S2), (10 * S1, 10 * S2)]:
    sw = np.geomspace(a_, b_, 60)
    T = np.array([np.exp(-x * Ed).sum() for x in sw])
    A = np.vstack([sw ** e for e in BASIS]).T
    coef, *_ = np.linalg.lstsq(A, T, rcond=None)
    wl.append(abs(coef[BASIS.index(0)] - (0.25 - nu15 / 2)))
print('   l=1 n=1.5 |b - pred| for windows x1, x3, x10: %s' % ' '.join('%.1e' % x for x in wl))
check('D2 the l=1, n=1.5 deviation is a fit-window systematic: it decreases with the window and is < 2e-4 at x10', wl[2] < wl[0] and wl[2] < 2e-4)

print('--- E: connection doublet l=1,2: eigen-combinations Box +- coupling (coupling scale g)')
okE1 = True; okE2 = True
for ell in [1, 2]:
    res = {}
    for nv in [0.9, 0.95, 1.05, 1.1]:
        lam = lam_of(nv, 1.0)
        d, h = chain(lam, ell)
        g = coupling(lam, ell, len(d))
        bs = bconst(d, h)
        res[nv] = {gsc: (bconst(d + gsc * g, h), bconst(d - gsc * g, h), bs) for gsc in [1.0, 2.0]}
        bpl, bmi, _ = res[nv][1.0]
        nup_ = np.sqrt(ell**2 + 2*ell*(nv-1) + ((nv-1)/2)**2)/nv
        num_ = np.sqrt(ell**2 - 2*ell*(nv-1) + ((nv-1)/2)**2)/nv
        pr = sorted([0.25 - nup_/2, 0.25 - num_/2]); got = sorted([bpl, bmi])
        okE1 &= abs(pr[0]-got[0]) < TOL and abs(pr[1]-got[1]) < TOL
        print('   l=%d n=%.2f b+=%.5f b-=%.5f  Poisson-limit pred=%.5f,%.5f' % (ell, nv, bpl, bmi, pr[0], pr[1]))
    print('   l=%d g=0.0  doublet excess identically 0 (b+ = b- = b_s)' % ell)
    for gsc in [1.0, 2.0]:
        S = {nv: res[nv][gsc][0] + res[nv][gsc][1] - 2 * res[nv][gsc][2] for nv in res}
        d1 = (S[1.05] - S[0.95]) / 0.1
        d2 = (S[1.1] - S[0.9]) / 0.2
        print('   l=%d g=%.1f  symmetric quotient of (b+ + b- - 2b_s): %.2e (h=.05), %.2e (h=.1), ratio %.2f (h^2 scaling gives 4)' % (ell, gsc, d1, d2, d2 / d1 if d1 else float('nan')))
        okE2 &= abs(d1) < 0.01 and abs(d2) < 0.03 and 2.5 < d2 / d1 < 6.5
check('E1 doublet constants match Poisson-limit indices nu_+- (coupling scale 1)', okE1)
check('E2 doublet excess has no first-order term: quotient ~ h^2 for coupling scale 1, 2 (0 trivially)', okE2)

print('--- T: teeth')
# T1: tip potential v at site 0 (not a commutator; breaks Tr(Box phi)=0) moves n>1 s-wave toward Friedrichs
d, h = chain(lam_of(1.2, 1.0), 0)
dv = d.copy(); dv[0] += 5.0
bv = bconst(dv, h)
fr = 0.25 - 0.2 / (4 * 1.2)
print('   n=1.2 tip potential 5: b=%.5f (zero-flux %.5f, Friedrichs %.5f)' % (bv, 0.25 + 0.2/4.8, fr))
check('T1 a tip potential (non-commutator) changes the s-wave constant away from the zero-flux value', abs(bv - (0.25 + 0.2/4.8)) > 5 * TOL)
# T2: mutated prediction (Friedrichs everywhere) must fail C1 on n>1
mut = max(abs(np.mean(bC[x]) - (0.25 - abs(x - 1)/(4*x))) for x in nn)
check('T2 mutated (Friedrichs) prediction is rejected by the data (dev > 10 TOL)', mut > 10 * TOL, 'dev=%.3f' % mut)
# T3: mutated coupling sign convention irrelevant, but a mutated index (alpha=2(n-1)) must fail E1
lam = lam_of(1.1, 1.0); d, h = chain(lam, 1); g = coupling(lam, 1, len(d))
bpl = bconst(d + g, h)
wrong = 0.25 - np.sqrt(1 + 4*1*(0.1) + 0.0025)/1.1/2
check('T3 mutated doublet index (2x coupling) rejected', min(abs(bpl - wrong), abs(bpl - (0.25 - np.sqrt(1 - 0.4 + 0.0025)/2.2))) > 5 * TOL)

print('ALL PASS' if fails == 0 else '%d FAIL' % fails)
sys.exit(0 if fails == 0 else 1)
