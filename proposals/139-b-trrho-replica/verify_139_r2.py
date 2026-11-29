#!/usr/bin/env python
"""Item 139 r2 (B.ncone-trrho-replica; B10 relabelled per review-r1 M2): which Z_n-invariant coordinate matrix the Renyi trace selects.

Sections
  A  exact finite-matrix identities: rotation covariance, residue-class blocks, twist L = ad-J charge,
     moment-map selection, common-offset tooth (n^2 copies), EOM residual on the tip only,
     exact on-shell solutions are n coincident copies, F5 / 136 comparison
  B  symbolic: Weyl-symbol Box, twist sums, flat-cone constant, entropy normalisation,
     orbifold value, area coefficients
  C  numerics: Laguerre positive control, rank-one tip identity, Krein spectral shift vs chain,
     tip-data independence of twisted sectors, l = -1 sectors, diagonal blocks
  T  teeth: resonance and bound-state couplings, connection doublet, irregular branch, 136 tip term

Run:  python verify_139.py [--K 30000] [--seed 0] [--tipc 0.5,1.3333333,1.7] [--alist 0.3333333,0.5,0.6666667]
"""
import argparse
import numpy as np
import sympy as sp
from scipy.linalg import eigvalsh_tridiagonal, expm
from scipy.integrate import quad
from scipy.special import gamma

ap = argparse.ArgumentParser()
ap.add_argument('--K', type=int, default=20000)
ap.add_argument('--seed', type=int, default=0)
ap.add_argument('--tipc', type=str, default='0.5,1.3333333333333333,1.7')
ap.add_argument('--alist', type=str, default='0.3333333333333333,0.5,0.6666666666666666')
ap.add_argument('--times', type=str, default='300,1000,3000')
args = ap.parse_args()
K = args.K
rng = np.random.default_rng(args.seed)
TIPC = [float(x) for x in args.tipc.split(',')]
ALIST = [float(x) for x in args.alist.split(',')]
TS = [float(x) for x in args.times.split(',')]

fails = 0
def check(name, ok, info=''):
    global fails
    print(('PASS ' if ok else 'FAIL ') + name + ('  ' + info if info else ''))
    if not ok:
        fails += 1

# ------------------------------------------------------------------ A: exact finite identities
def wconfig(n, Mc, c, offsets=None, theta=0.5):
    """Coordinate matrix lowering m by n: w|m+n> = mu_m |m>, mu_m^2 = 2 theta (p + c_r), m = n p + r."""
    W = np.zeros((Mc, Mc))
    for m in range(Mc - n):
        p, r = divmod(m, n)
        cr = c + (r / n if offsets is None else offsets[r])
        W[m, m + n] = np.sqrt(2 * theta * (p + cr))
    return W

def boxsup(W):
    """Superoperator of Box = (1/2)([w,[w^dag,.]] + [w^dag,[w,.]]) on Mc x Mc matrices (row-major vec)."""
    Mc = W.shape[0]
    I = np.eye(Mc)
    Wd = W.conj().T
    ad = lambda A: np.kron(A, I) - np.kron(I, A.T)
    return 0.5 * (ad(W) @ ad(Wd) + ad(Wd) @ ad(W))

n0, Mc0 = 3, 18
W = wconfig(n0, Mc0, 1.0)
J = np.diag(np.arange(Mc0) / n0)
al = 0.7
lhs = expm(1j * al * J) @ W @ expm(-1j * al * J)
check('A1 rotation covariance e^{i a J} w e^{-i a J} = e^{-i a} w with J = N/n (n=3)', np.allclose(lhs, np.exp(-1j * al) * W))
B = boxsup(W)
cls = np.arange(Mc0) % n0
blk = np.add.outer(cls * n0, cls).ravel()           # block label (r,s) of |m><m'|
off = blk[:, None] != blk[None, :]
check('A2 Box preserves every residue-class block (r,s)', np.abs(B[off]).max() < 1e-12)
# twist: on |p>_r<p+l|_s the diagonal equals 2P + L - 1 with P = p + c_r and L = l + c_s - c_r = ad-J charge
okA3 = True
mm = np.arange(Mc0)
for i in range(Mc0):
    for j in range(Mc0):
        pi, r = divmod(i, n0); qj, s = divmod(j, n0)
        if pi < 1 or qj < 1 or i >= Mc0 - n0 or j >= Mc0 - n0:
            continue
        L = (qj - pi) + (s - r) / n0
        P = pi + 1.0 + r / n0
        val = B[i * Mc0 + j, i * Mc0 + j]
        okA3 &= abs(val - (2 * P + L - 1)) < 1e-12
        okA3 &= abs((J[j, j] - J[i, i]) - L) < 1e-12
check('A3 interior diagonal of block (r,s) is 2P + L - 1 with L = l + (s-r)/n = ad-J charge of |m><m\'|', okA3)
# moment map: w w^dag = 2 theta (J + c) exactly for the selected offsets
WWd = W @ W.T
okA4 = np.allclose(np.diag(WWd)[:Mc0 - n0], 2 * 0.5 * (np.arange(Mc0 - n0) / n0 + 1.0))
check('A4 selected offsets c_r = c + r/n satisfy w w^dag = 2 theta (J + c) (moment map of the n=1 state)', okA4)
# tooth: common offset -> unitarily n coincident copies, Box spectrum has multiplicity n^2 of the n=1 spectrum
Wc = wconfig(n0, Mc0, 1.0, offsets=[0.0] * n0)
check('A5 tooth: common offsets violate the moment map', not np.allclose(np.diag(Wc @ Wc.T)[:Mc0 - n0], np.arange(Mc0 - n0) / n0 + 1.0))
E_c = np.sort(np.linalg.eigvalsh(boxsup(Wc)))
W1 = wconfig(1, Mc0 // n0, 1.0)
E_1 = np.sort(np.repeat(np.linalg.eigvalsh(boxsup(W1)), n0 * n0))
check('A6 tooth: common offsets give Box spectrum = n^2 copies of the n=1 spectrum (no twist)', np.allclose(E_c, E_1))
E_w = np.sort(np.linalg.eigvalsh(B))
check('A7 the selected configuration is not n^2 copies (twisted spectrum)', not np.allclose(E_w, E_1))
# EOM residual [w,[w,w^dag]] supported on the tip |m><m+n|, m < n
Rz = W @ (W @ W.T - W.T @ W) - (W @ W.T - W.T @ W) @ W
nz = np.argwhere(np.abs(Rz[:Mc0 - 2 * n0, :Mc0 - 2 * n0]) > 1e-12)
check('A8 [w,[w,w^dag]] vanishes outside the tip (rows m < n only), nonzero at the tip',
      len(nz) > 0 and nz[:, 0].max() < n0, str(sorted(set(nz[:, 0].tolist()))))
# exact on-shell rotation-covariant solutions: delta n-periodic -> mu^2_{np+r} = (p+1) mu_r^2
mu2 = sp.symbols('m0:%d' % n0, positive=True)
seq = {}
for m in range(4 * n0):
    p, r = divmod(m, n0)
    seq[m] = (p + 1) * mu2[r]
okA9 = all(sp.simplify((seq[m] - (seq[m - n0] if m >= n0 else 0)) - (seq[m + n0] - seq[m])) == 0 for m in range(3 * n0))
check('A9 on-shell (delta n-periodic) weights are mu^2_{np+r} = (p+1) mu_r^2: equal far-field theta forces equal offsets', okA9)
# F5 / 136: X^n gives n' = 1/n ; 136 X violates the moment map
nn, m_, c_ = sp.symbols('n m c', positive=True)
q136 = sp.Rational(2) / (nn + 1)
lam2_136 = ((nn + 1) * (m_ + c_)) ** q136
d2 = sp.diff(lam2_136, m_, 2)
check('A10 136 X: X X^dag = ((n+1)(N+c))^{2/(n+1)} is not affine in J = N/n for n != 1 (second derivative != 0)',
      sp.simplify(d2.subs({nn: 2, c_: 1, m_: 5})) != 0 and sp.simplify(d2.subs({nn: 1})) == 0)
lamX = ((2 + 1) * (np.arange(40) + 1.0)) ** (2.0 / 3)          # 136 replica, n = 2, c = 1
X = np.zeros((41, 41)); X[np.arange(40), np.arange(1, 41)] = np.sqrt(lamX)
RX = X @ (X @ X.T - X.T @ X) - (X @ X.T - X.T @ X) @ X
check('A12 136 replica X (n=2): [X,[X,X^dag]] nonzero at every |m><m+1| (off shell everywhere)', np.all(np.abs(np.diag(RX, 1)[:38]) > 1e-8))
qn = 2 * nn / (nn + 1)                 # weights of X^n on one class ~ p^{2n/(n+1)}
check('A11 F5 record: X^n as coordinate has cone angle n\' = (2-q)/q = 1/n', sp.simplify((2 - qn) / qn - 1 / nn) == 0)

# ------------------------------------------------------------------ B: symbolic
x1, x2, th = sp.symbols('x1 x2 theta', real=True)
f = x1**3 * x2**2 + 2 * x1 * x2**4 - x2**3
def star(F, G, order=6):
    # Moyal product for polynomials, [x1,x2] = i theta (exact at finite order)
    out = 0
    for k in range(order + 1):
        term = 0
        for j in range(k + 1):
            term += sp.binomial(k, j) * (-1)**j * sp.diff(F, x1, k - j, x2, j) * sp.diff(G, x1, j, x2, k - j)
        out += (sp.I * th / 2)**k / sp.factorial(k) * term
    return sp.expand(out)
com = lambda F, G: sp.expand(star(F, G) - star(G, F))
boxf = sp.expand(com(x1, com(x1, f)) + com(x2, com(x2, f)))
check('B1 Weyl symbols at constant Theta: sum_a [x_a,[x_a,f]] = -theta^2 (d1^2 + d2^2) f (exact, polynomial f)',
      sp.simplify(boxf + th**2 * (sp.diff(f, x1, 2) + sp.diff(f, x2, 2))) == 0)
a = sp.symbols('a', positive=True)
okB2 = all(abs(float(sp.zeta(-1, av) + sp.bernoulli(2, av) / 2)) < 1e-12 for av in [sp.Rational(1, 3), sp.Rational(1, 4), sp.Rational(5, 7)])
check('B2 Hurwitz zeta(-1,a) = -B_2(a)/2 (twist sum sum_l |l+a| = -B_2(a))', okB2)
tw = sp.Rational(1, 2) * (sp.bernoulli(2, a) - sp.bernoulli(2, 0))
check('B3 relative constant of one twisted field = (1/2)(B_2(a) - B_2(0)) = -a(1-a)/2', sp.simplify(tw + a * (1 - a) / 2) == 0)
k_, n_ = sp.symbols('k n', integer=True, positive=True)
col = sp.simplify(sp.summation((tw.subs(a, k_ / n_)), (k_, 0, n_ - 1)))
check('B4 one column, twists k/n: sum = (1/12)(1/n - n), the flat-cone constant, no tip term', sp.simplify(col - (1 / n_ - n_) / 12) == 0, str(col))
check('B5 flat cone sector form: sum_k (1/4 - |k|/(2n)) - n sum_l (1/4 - |l|/2) (zeta) = (1/12)(1/n - n)',
      sp.simplify(-(1 / (2 * n_)) * (-sp.Rational(1, 6)) + n_ / 2 * (-sp.Rational(1, 6)) - (1 / n_ - n_) / 12) == 0)
# column structure: for every s the twists (s-r)/n mod 1 exhaust k/n; tooth with offsets r/(n+1)
okB6 = all(sorted(((s - r) % nv) for r in range(nv)) == list(range(nv)) for nv in range(2, 8) for s in range(nv))
check('B6 each column s carries every twist k/n exactly once', okB6)
# coset lemma: offsets c_r (mod 1) whose n^2 differences give every twist k/n with multiplicity n form a coset of (1/n)Z
from itertools import combinations
okB6b = True
for nv in (2, 3, 4):
    grid = [sp.Rational(j, 2 * nv * 3) for j in range(2 * nv * 3)]      # candidate offsets on a finer grid than 1/n
    target = sorted([sp.Rational(k, nv) for k in range(nv)] * nv)
    for comb in combinations(grid[1:], nv - 1):
        cs_ = (sp.Integer(0),) + comb
        diffs = sorted(((cs_[s_] - cs_[r_]) % 1) for r_ in range(nv) for s_ in range(nv))
        is_coset = sorted(cs_) == [sp.Rational(k, nv) for k in range(nv)]
        okB6b &= (diffs == target) == is_coset
check('B6b coset lemma (brute force n=2,3,4 on a grid of step 1/(6n), c_0 = 0): twist multiset n x {k/n} iff offsets = c + (1/n)Z', okB6b)
bad = [sp.Rational(r, 4) for r in range(3)]           # n = 3 offsets r/(n+1)
colbad = sum(tw.subs(a, (bad[0] - bad[r]) % 1) for r in range(3))
check('B7 tooth: offsets r/(n+1) do not give the flat-cone constant at n=3', sp.simplify(colbad - (sp.Rational(1, 3) - 3) / 12) != 0)
Wn = sp.Function('W')
nsym = sp.symbols('n', positive=True)
lhsB8 = (nsym * Wn(nsym) - nsym * sp.diff(nsym * Wn(nsym), nsym)).subs(nsym, 1).doit()
rhsB8 = (Wn(nsym) - nsym * sp.diff(Wn(nsym), nsym)).subs(nsym, 1).doit()
check('B8 normalisation: (1 - n d_n)(n W_n)|_1 - (1 - n d_n) W_n|_1 = -W(1), zero since W(1) = 0',
      sp.simplify(lhsB8 - rhsB8 + Wn(1)) == 0, str(sp.simplify(lhsB8 - rhsB8)))
okB9 = True
for N in range(2, 9):
    orb = sp.nsimplify(sum(1 / (4 * sp.sin(sp.pi * kk / N)**2) for kk in range(1, N)) / N)
    okB9 &= sp.simplify(orb - sp.Rational(N * N - 1, 12 * N)) == 0
check('B9 orbifold: (1/N) sum_k 1/(4 sin^2(pi k/N)) = (N^2-1)/(12N) = (1/12)(1/n - n) at n = 1/N (N=2..8)', okB9)
R136 = (1 / nsym - nsym) / 12 + (nsym - 1) / (4 * nsym)
Nn = sp.symbols('N', positive=True)
tip136 = (nsym - 1) / (4 * nsym)
check('B10 the 136 tip term (n-1)/(4n) is (1-N)/4 at n = 1/N and is absent from the orbifold value (no claim on R(n) beyond its tip term)',
      sp.simplify(tip136.subs(nsym, 1 / Nn) - (1 - Nn) / 4) == 0 and sp.simplify((1 / nsym - nsym).subs(nsym, 1 / Nn) / 12 - (Nn**2 - 1) / (12 * Nn)) == 0)
Ns_, nD = sp.symbols('N_s n_D')
cfix = -sp.diff((1 / nsym - nsym) / 12, nsym).subs(nsym, 1)
cA_sel = (Ns_ + 4 - 2) * cfix + nD * sp.Rational(1, 3)
cT = (Ns_ + 1 - 1) / 6 + 4 * nD / 3 - sp.Rational(11, 3)
check('B11 selected replica: per component 1/6; c_A = (N_s+2)/6 + n_D/3, c_A - c_T = 4 - n_D', cfix == sp.Rational(1, 6) and sp.simplify(cA_sel - cT - (4 - nD)) == 0)
cA_136 = -(Ns_ + 2 - 4 * nD) / 12
check('B12 algebra replica (136/137): c_A - c_T = (14 - N_s - 4 n_D)/4; difference to the selected one = -(N_s+2)/4',
      sp.simplify(cA_136 - cT - (14 - Ns_ - 4 * nD) / 4) == 0 and sp.simplify(cA_136 - cA_sel + (Ns_ + 2) / 4) == 0)
m0a = sp.integrate(sp.Symbol('x', positive=True)**(a - 1) * sp.exp(-sp.Symbol('x', positive=True)), (sp.Symbol('x', positive=True), 0, sp.oo)) / sp.gamma(a + 1)
check('B13 Laguerre m-function at threshold m_0(0) = Gamma(a)/Gamma(a+1) = 1/a', sp.simplify(m0a - 1 / a) == 0)
check('B14 rank-one tip -a/2: 1 + v m_0(0) = 1/2 > 0 (no bound state, no resonance); -a: 0 (resonance); -3a/2: -1/2 (bound state)',
      [sp.simplify(1 + v * m0a) for v in (-a / 2, -a, -3 * a / 2)] == [sp.Rational(1, 2), 0, -sp.Rational(1, 2)])

# ------------------------------------------------------------------ C: numerics
P = np.arange(K + 10, dtype=float)
def chain2(m2r, m2s, ell, Kc, neumann=False):
    """Box on |p>_r <p+ell|_s (squared weights m2r, m2s; index -1 weight = 0)."""
    if ell < 0:
        return chain2(m2s, m2r, -ell, Kc, neumann)
    p = np.arange(Kc); q = p + ell
    g = lambda A, i: np.where(i >= 0, A[np.maximum(i, 0)], 0.0)
    d = 0.5 * (g(m2r, p - 1) + m2r[p] + g(m2s, q - 1) + m2s[q])
    h = np.sqrt(m2r[p[:-1]] * m2s[q[:-1]])
    if neumann:
        d = d.copy(); d[-1] -= np.sqrt(m2r[p[-1]] * m2s[q[-1]])
    return d, h
def lag(alpha, Kc, neumann=False):
    p = np.arange(Kc, dtype=float)
    d = 2 * p + alpha + 1.0; h = np.sqrt((p[:-1] + 1) * (p[:-1] + 1 + alpha))
    if neumann:
        d = d.copy(); d[-1] -= np.sqrt(Kc * (Kc + alpha))
    return d, h
def eig(dh): return eigvalsh_tridiagonal(*dh)
_lagcache = {}
def lag_eig(alpha, Kc):
    key = (round(alpha, 12), Kc)
    if key not in _lagcache:
        _lagcache[key] = eig(lag(alpha, Kc))
    return _lagcache[key]
def Dt(E, E0, ts=TS): return np.array([np.exp(-t * E).sum() - np.exp(-t * E0).sum() for t in ts])
SW = np.geomspace(10, 200, 60); BAS = [-0.5, 0, -1, -1.5, 0.5, 1, 1.5]
def bconst(E):
    T = np.array([np.exp(-x * E).sum() for x in SW])
    A = np.vstack([SW ** e for e in BAS]).T
    return np.linalg.lstsq(A, T, rcond=None)[0][1]

print('--- C1: Laguerre chain J_alpha (Neumann end) has the regular-branch constant 1/4 - alpha/2')
okC1 = True
for al_ in [0.0, 0.25] + ALIST + [0.75, 1.0, 1.5]:
    b = bconst(eig(lag(al_, K, True)))
    print('   alpha=%.4f b=%.5f pred=%.5f other=%.5f' % (al_, b, 0.25 - al_ / 2, 0.25 + al_ / 2))
    okC1 &= abs(b - (0.25 - al_ / 2)) < 1.5e-3
check('C1 Laguerre positive control (regular branch, all sampled alpha)', okC1)

print('--- C2/C3: twisted l=0 sector at c_r = 1 is J_alpha - (alpha/2) e0 e0^T; Krein shift vs chain')
def m0(lam, al_):
    wgt = lambda x: x ** al_ * np.exp(-x) / gamma(al_ + 1)
    X = max(60.0, 4 * lam)
    re = quad(wgt, 0, X, weight='cauchy', wvar=lam, limit=400)[0]
    return re + 1j * np.pi * wgt(lam)
def Dkrein(t, al_, v):
    xi = lambda lam: np.angle(1 + v * m0(lam, al_)) / np.pi
    return quad(lambda lam: -t * np.exp(-t * lam) * xi(lam), 0, 50.0 / t, limit=400, points=[1e-6 / t, 1 / t])[0] * -1 * -1
okC2 = True; okC3 = True; okC3b = True
for al_ in ALIST:
    d, h = chain2(P + 1.0, P + 1.0 + al_, 0, K)
    d0, h0 = lag(al_, K)
    okC2 &= np.abs(h - h0).max() < 1e-9 and abs(d[0] - d0[0] + al_ / 2) < 1e-12 and np.abs(d[1:] - d0[1:]).max() < 1e-9
    E = eig((d, h)); E0 = eig((d0, h0))
    Dn = Dt(E, E0, [10, 100, 1000])
    Dk = np.array([Dkrein(t, al_, -al_ / 2) for t in [10, 100, 1000]])
    print('   alpha=%.4f D_chain=%s D_Krein=%s alpha t^-alpha=%s' % (al_, np.round(Dn, 5), np.round(Dk, 5), np.round(al_ * np.array([10, 100, 1000.]) ** -al_, 5)))
    okC3 &= np.abs(Dn - Dk).max() < 2e-4
    okC3b &= Dn[2] < Dn[1] < Dn[0] and abs(Dn[2] / (al_ * 1000 ** -al_) - 1) < 0.15
check('C2 exact: twisted l=0 chain = Laguerre J_alpha minus (alpha/2) at the tip only', okC2)
check('C3 chain heat-trace difference equals the Krein spectral-shift integral (t = 10, 100, 1000)', okC3)
check('C3b difference decays to 0 as alpha t^{-alpha}: twisted sector takes the regular-branch constant', okC3b)

print('--- C4: tip-data independence (c_r, first six weights) of twisted l=0 and l=-1 sectors; diagonal blocks')
pert = rng.uniform(0.5, 2.0, 6)
def tail_ok(D, nu):
    """D(t) -> 0 with the power-law tail t^{-nu} of a regular-branch sector: |D| decreasing over TS and the
    ratio |D(t_last)/D(t_first)| within a factor 2 of (t_last/t_first)^{-nu} (or |D| < 1e-3 throughout)."""
    if np.abs(D).max() < 1e-3:
        return True
    r = abs(D[-1] / D[0]); rho = (TS[-1] / TS[0]) ** -nu
    return r < 1 and rho / 2 < r < 2 * rho
okC4 = True
for al_ in ALIST:
    E0 = lag_eig(al_, K); E1 = lag_eig(1 - al_, K)
    for cr in TIPC + [1.0]:
        Ea = eig(chain2(P + cr, P + cr + al_, 0, K))
        Eb = eig(chain2(P + cr, P + cr + al_, -1, K))
        Da = Dt(Ea, E0); Db = Dt(Eb, E1)
        okC4 &= tail_ok(Da, al_) and tail_ok(Db, 1 - al_)
        print('   alpha=%.4f c_r=%.4f  l=0: D=%s   l=-1 (index 1-alpha): D=%s' % (al_, cr, np.round(Da, 4), np.round(Db, 4)))
    m2r = P + 1.0; m2r = m2r.copy(); m2r[:6] *= pert
    Dp = Dt(eig(chain2(m2r, P + 1.0 + al_, 0, K)), E0)
    okC4 &= tail_ok(Dp, al_)
    print('   alpha=%.4f perturbed first six weights l=0: D=%s' % (al_, np.round(Dp, 4)))
check('C4 twisted sectors approach the regular-branch constants for all sampled tip data (power-law tails)', okC4)
E00 = lag_eig(0.0, K); okC5 = True
for cr in TIPC:
    Dd = Dt(eig(chain2(P + cr, P + cr, 0, K)), E00)
    okC5 &= abs(Dd[-1]) < 1e-2 and abs(Dd[-1]) < abs(Dd[0])
    print('   diagonal block l=0, c_r=%.4f: D=%s' % (cr, np.round(Dd, 4)))
check('C5 untwisted diagonal blocks (r,r): tip offset c_r does not change the l=0 constant at late times', okC5)
okC6 = True
for (al_, ell) in [(ALIST[0], 1), (ALIST[1], -2), (ALIST[2], 2), (ALIST[2], -3)]:
    Lv = abs(ell + al_)
    D6 = Dt(eig(chain2(P + 1.0, P + 1.0 + al_, ell, K)), lag_eig(Lv, K))
    print('   l=%d alpha=%.4f |L|=%.4f  D vs Laguerre J_|L| = %s' % (ell, al_, Lv, np.round(D6, 5)))
    okC6 &= np.abs(D6).max() < 1e-3
check('C6 twisted sectors with |L| > 1 (limit point) have the constant of J_|L|, i.e. 1/4 - |L|/2 by C1 (late-time difference < 1e-3)', okC6)

# ------------------------------------------------------------------ T: teeth
print('--- T: resonance / bound-state couplings at the tip, connection doublet')
okT1 = True; okT2 = True; okT3 = True
for al_ in ALIST:
    d0, h0 = lag(al_, K); E0 = lag_eig(al_, K)
    dr = d0.copy(); dr[0] -= al_; Er = eig((dr, h0))
    Dr = Dt(Er, E0)
    okT1 &= Dr[-1] > 0.5 * al_ and not tail_ok(Dr, al_)   # resonance: D -> alpha, not a decaying tail
    db = d0.copy(); db[0] -= 1.5 * al_; Eb = eig((db, h0))
    okT2 &= Eb.min() < -1e-3               # bound state below the continuum
    # connection doublet in the w-configuration: Box -+ alpha e0 at the tip of the l=0 twisted sector
    d, h = chain2(P + 1.0, P + 1.0 + al_, 0, K)
    dm = d.copy(); dm[0] -= al_; dp = d.copy(); dp[0] += al_
    okT3 &= eig((dm, h)).min() < -1e-3 and eig((dp, h)).min() > -1e-9
    print('   alpha=%.4f resonance D=%s (-> alpha) ; bound-state min eig %.4f ; doublet min eig %.4f / %.4f' %
          (al_, np.round(Dr, 4), Eb.min(), eig((dm, h)).min(), eig((dp, h)).min()))
check('T1 tooth: tip coefficient -alpha (zero-energy resonance) changes the constant (does not decay to 0)', okT1)
check('T2 tooth: tip coefficient -3alpha/2 gives a bound state', okT2)
check('T3 connection doublet a1 -+ i a2 in a twisted sector of the w-configuration has a bound state (one sign)', okT3)
al_ = ALIST[1]
b = bconst(eig(chain2(P + 1.0, P + 1.0 + al_, 0, K, True)))
check('T4 tooth: the irregular-branch prediction 1/4 + alpha/2 is rejected for the twisted l=0 sector', abs(b - (0.25 + al_ / 2)) > 0.1, 'b=%.4f' % b)
check('T5 tooth: the 136 tip term (n-1)/(4n) at n=2 is absent from the column sum (1/12)(1/n-n)',
      sp.simplify(col.subs(n_, 2) - ((sp.Rational(1, 2) - 2) / 12 + sp.Rational(1, 8))) != 0)

print('SUMMARY: %d failure(s)' % fails)
