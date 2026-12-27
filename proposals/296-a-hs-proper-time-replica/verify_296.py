#!/usr/bin/env python3
"""Package 296 r1 verification.  Run from the repository root:
    python proposals/296-a-hs-proper-time-replica/verify_296.py            (defaults)
    python proposals/296-a-hs-proper-time-replica/verify_296.py --offdef   (off-default parameter set)

Checks (checks, not proofs):
 S1  symbolic: 3+1 equal-time correlators of the massless scalar used in the first-law computation.
 S2  symbolic: the unregularised (Bisognano-Wichmann) first-law response of the half-space to a straddling
     cut change with weight w(tau): dS/area = (b.n)^2/(pi|b|^4) * int_0^1 w(tau)(1-2 tau) dtau (3+1),
     and dS = int_0^1 w (1-2tau) dtau (1+1); moment int (1-2t)(1/2-t) = 1/6.
 S3  exact parity map: s(-y-b) = s(y) for a half-space, cos(q.(-y-b)) = cos(q.y) when q.b = 0, so the
     involution y -> -y-b maps the straddling layer to itself with tau -> 1-tau (grid check + tooth).
 L1  lattice 1+1 harmonic chain (pure ground state, reflection-symmetric): straddling kernel k_j is exactly
     antisymmetric k_j = -k_{b-1-j} (entropy and Renyi-2); linearity of the response; BW shape (b-2j-1)/b^2.
 L2  teeth: thermal state (no purity) and a reflection-breaking mass profile give non-antisymmetric kernels.
 H1  hybrid 3+1 (lattice normal direction, continuum transverse momentum): per-area kernel vs the BW value
     (b_n-2j-1)/(pi|b|^4) for b normal and for b with a tangential part (factor b_n^2/|b|^4 shape).
 M1  mechanism tooth: a model frozen kernel L^3 g(La,Lc) paired over the layer; antisymmetric g gives 0 for every
     |b|L, symmetric/generic g gives an O(L^3) term, i.e. a term exceeding the area variation by L*ell.
"""
import sys
import numpy as np
import sympy as sp
from scipy.linalg import eigh, expm
from scipy.special import j0

OFF = '--offdef' in sys.argv
np.set_printoptions(linewidth=140)
FAILS = []
NCHK = [0]


def check(name, ok, info=''):
    NCHK[0] += 1
    print(('PASS ' if ok else 'FAIL ') + name + ('  ' + info if info else ''))
    if not ok:
        FAILS.append(name)


# ---------------------------------------------------------------- S1, S2: symbolic first law
x, y, z, r, bn, bpar, u, tau = sp.symbols('x y z r b_n b_par u tau', real=True)
R3 = sp.sqrt(x**2 + y**2 + z**2)
Gam = 1 / (4 * sp.pi**2 * R3**2)                       # <phi phi>, 3+1 massless, equal time
lap = sum(sp.diff(Gam, v, 2) for v in (x, y, z))
pipi = sp.simplify(-lap)                                # <pi pi> = -Lap Gamma (|k|/2 = k^2/(2|k|))
check('S1 <pi pi> = -1/(2 pi^2 r^4)', sp.simplify(pipi + 1 / (2 * sp.pi**2 * R3**4)) == 0)
# <d_i phi(y) d'_i phi(y')> = -Lap Gamma(y-y') ; equal to <pi pi>
check('S1 <grad phi . grad phi\'> = <pi pi>', sp.simplify(-lap - pipi) == 0)
# grad_y Gamma(y-y') at y-y' = -b : equals b/(2 pi^2 |b|^4)
bx, by_, bz = sp.symbols('b_x b_y b_z', real=True)
gradG = [sp.diff(Gam, v).subs({x: -bx, y: -by_, z: -bz}) for v in (x, y, z)]
B4 = (bx**2 + by_**2 + bz**2)**2
check('S1 grad Gamma(-b) = b/(2 pi^2 |b|^4)',
      all(sp.simplify(g - c / (2 * sp.pi**2 * B4)) == 0 for g, c in zip(gradG, (bx, by_, bz))))

# first law with K_R = pi int |u| (pi^2 + (grad phi)^2), R = {u<0}, n = e_u, b.n = b_n > 0.
# phi_eps(y) = phi(y) + eps w(y) phi(y+b) on the layer -b_n<u<0 (w jumps to 0 at u=-b_n and u=0).
# d<pi^2> = 2 w <pi pi>(b); d<(grad phi)^2> = 2 w <grad.grad'>(b) + 2 (grad w).<grad phi(y) phi(y+b)>.
c0, c1, c2, c3 = sp.symbols('c0:4', real=True)
wt = c0 + c1 * tau + c2 * tau**2 + c3 * tau**3          # generic weight profile in tau = |u|/b_n
bb = sp.symbols('B', positive=True)                     # |b|
pp = -1 / (2 * sp.pi**2 * bb**4)
bulk = sp.pi * sp.integrate(((-u) * (4 * wt.subs(tau, -u / bn) * pp)), (u, -bn, 0))
# grad w = d_u w on the layer + jump terms: w(u) = W(u) 1_{(-b_n,0)}; d_u -> W' + W(-b_n) delta(u+b_n) - W(0) delta(u)
Wu = wt.subs(tau, -u / bn)
gradterm = sp.pi * (sp.integrate((-u) * 2 * sp.diff(Wu, u) * bn / (2 * sp.pi**2 * bb**4), (u, -bn, 0))
                    + bn * 2 * Wu.subs(u, -bn) * bn / (2 * sp.pi**2 * bb**4)       # |u| = b_n at u=-b_n
                    - 0)                                                         # |u| = 0 at u = 0
dS = sp.simplify(bulk + gradterm)
pred = bn**2 / (sp.pi * bb**4) * sp.integrate(wt * (1 - 2 * tau), (tau, 0, 1))
check('S2 3+1 BW first-law kernel (b.n)^2/(pi|b|^4) int w(1-2tau)', sp.simplify(dS - pred) == 0)
# 1+1: <pi pi> = <d phi d phi'> = -1/(2 pi r^2), d_y Gamma(y-y') at -b = 1/(2 pi b)
b1 = sp.symbols('b1', positive=True)
Wu1 = wt.subs(tau, -u / b1)
dS1 = sp.pi * (sp.integrate((-u) * 4 * Wu1 * (-1 / (2 * sp.pi * b1**2)), (u, -b1, 0))
               + sp.integrate((-u) * 2 * sp.diff(Wu1, u) / (2 * sp.pi * b1), (u, -b1, 0))
               + b1 * 2 * Wu1.subs(u, -b1) / (2 * sp.pi * b1))
check('S2 1+1 BW first-law kernel int w(1-2tau)',
      sp.simplify(dS1 - sp.integrate(wt * (1 - 2 * tau), (tau, 0, 1))) == 0)
check('S2 antisymmetric part only: w(tau)=w(1-tau) gives 0',
      sp.simplify(sp.integrate((wt + wt.subs(tau, 1 - tau)) * (1 - 2 * tau), (tau, 0, 1))) == 0)
mom = sp.integrate((1 - 2 * tau) * (sp.Rational(1, 2) - tau), (tau, 0, 1))
check('S2 moment int(1-2t)(1/2-t) = 1/6', mom == sp.Rational(1, 6))

# ---------------------------------------------------------------- S3: parity involution
rng = np.random.default_rng(7 if not OFF else 11)
for trial in range(3):
    n = rng.normal(size=3); n /= np.linalg.norm(n)
    bvec = rng.normal(size=3) * 0.3
    if bvec @ n < 0:
        bvec = -bvec
    qv = np.cross(bvec, rng.normal(size=3))             # q.b = 0
    Y = rng.normal(size=(20000, 3))
    inR = lambda P: (P @ n) < 0
    s = inR(Y).astype(int) - inR(Y + bvec).astype(int)
    sm = inR(-Y - bvec).astype(int) - inR(-Y).astype(int)
    cs = np.cos(Y @ qv); csm = np.cos((-Y - bvec) @ qv)
    check('S3 s(-y-b)=s(y), cos even under y->-y-b (trial %d)' % trial,
          np.array_equal(s, sm) and np.allclose(cs, csm, atol=1e-12))
# tooth: q.b != 0 breaks the cos identity
qbad = qv + 0.7 * bvec
check('S3 tooth: q.b != 0 breaks it', not np.allclose(np.cos(Y @ qbad), np.cos((-Y - bvec) @ qbad), atol=1e-6))


# ---------------------------------------------------------------- lattice tools
def chain_cov(N2, msq, beta=None):
    """Dirichlet harmonic chain of N2 sites, K = -Lap + diag(msq); ground (beta None) or thermal covariances."""
    K = np.diag(2.0 + msq) - np.diag(np.ones(N2 - 1), 1) - np.diag(np.ones(N2 - 1), -1)
    ev, V = eigh(K)
    om = np.sqrt(ev)
    f = np.ones_like(om) if beta is None else 1 / np.tanh(beta * om / 2)
    X = (V * (0.5 * f / om)) @ V.T
    P = (V * (0.5 * f * om)) @ V.T
    return X, P


def entropies(X, P, A):
    M = X[np.ix_(A, A)] @ P[np.ix_(A, A)]
    nu = np.sqrt(np.clip(np.linalg.eigvals(M).real, 0.25, None))
    a, c = nu + 0.5, np.clip(nu - 0.5, 1e-300, None)
    S = np.sum(a * np.log(a) - np.where(nu - 0.5 > 1e-14, c * np.log(c), 0.0))
    S2 = np.sum(np.log(2 * nu))
    return S, S2


def kernel(X, P, A, pairs, weights=None, eps=1e-5):
    """d/deps of (S, S2) for the cut O_eps 1_A O_eps^T, O = exp(eps[Pdot, 1_A]), Pdot = sum w (e_i e_o^T + e_o e_i^T)."""
    N2 = X.shape[0]
    G = np.zeros((N2, N2))
    w = np.ones(len(pairs)) if weights is None else weights
    for (i, o), wk in zip(pairs, w):
        G[o, i] += wk; G[i, o] -= wk                     # [Pdot, 1_A] = Pdot 1_A - 1_A Pdot
    out = []
    for e in (eps, -eps):
        O = expm(e * G)
        out.append(entropies(O.T @ X @ O, O.T @ P @ O, A))
    return np.array([(out[0][k] - out[1][k]) / (2 * eps) for k in range(2)])


# ---------------------------------------------------------------- L1, L2: 1+1 chain
N = 260 if not OFF else 330
msq = (1e-3 if not OFF else 4e-3) ** 2
A = list(range(N))
X0, P0 = chain_cov(2 * N, np.full(2 * N, msq))
for b in ((4, 8) if not OFF else (5, 9)):
    ks = np.array([kernel(X0, P0, A, [(N - 1 - j, N - 1 - j + b)]) for j in range(b)])
    anti = np.max(np.abs(ks[:, 0] + ks[::-1, 0])) / np.max(np.abs(ks[:, 0]))
    anti2 = np.max(np.abs(ks[:, 1] + ks[::-1, 1])) / np.max(np.abs(ks[:, 1]))
    check('L1 b=%d entropy kernel antisymmetric k_j=-k_{b-1-j}' % b, anti < 1e-6, 'rel %.1e' % anti)
    check('L1 b=%d Renyi-2 kernel antisymmetric' % b, anti2 < 1e-6, 'rel %.1e' % anti2)
    bw = (b - 2 * np.arange(b) - 1) / b**2
    rel = np.max(np.abs(ks[:, 0] - bw)) / np.max(np.abs(bw))
    print('   b=%d  k_j      = %s' % (b, np.array2string(ks[:, 0], precision=5)))
    print('   b=%d  BW 1+1   = %s   max rel dev %.3f' % (b, np.array2string(bw, precision=5), rel))
    check('L1 b=%d BW 1+1 shape (b-2j-1)/b^2 within lattice error' % b, rel < 0.25, 'rel %.3f' % rel)
    # linearity: random weights on all slots at once = sum w_j k_j
    wv = rng.normal(size=b)
    tot = kernel(X0, P0, A, [(N - 1 - j, N - 1 - j + b) for j in range(b)], wv)[0]
    check('L1 b=%d linearity of the straddling response' % b, abs(tot - wv @ ks[:, 0]) < 1e-6 * max(1, abs(tot)),
          '%.3e vs %.3e' % (tot, wv @ ks[:, 0]))
    # symmetric weight (planar omega, constant ratio) -> 0 ; antisymmetric ratio part -> nonzero
    wsym = 1.0 + 0.3 * (np.arange(b) - (b - 1) / 2) ** 2
    scale = np.abs(wsym) @ np.abs(ks[:, 0])
    check('L1 b=%d tau-symmetric weight gives zero response' % b, abs(wsym @ ks[:, 0]) < 1e-5 * scale,
          '%.1e (scale %.1e)' % (wsym @ ks[:, 0], scale))
    wanti = 0.5 - (np.arange(b) + 0.5) / b
    check('L1 b=%d antisymmetric (omega-moment) weight gives nonzero response' % b, abs(wanti @ ks[:, 0]) > 1e-3,
          '%.3e (BW 1/6 per unit = %.3e)' % (wanti @ ks[:, 0], wanti @ bw))
b = 6 if not OFF else 7
Xt, Pt = chain_cov(2 * N, np.full(2 * N, msq), beta=(2.0 if not OFF else 5.0))
kt = np.array([kernel(Xt, Pt, A, [(N - 1 - j, N - 1 - j + b)])[0] for j in range(b)])
at = np.max(np.abs(kt + kt[::-1])) / np.max(np.abs(kt))
check('L2 tooth: thermal state (no purity) breaks antisymmetry', at > 1e-2, 'rel %.2e, sum %.3e' % (at, kt.sum()))
mprof = msq + (0.02 if not OFF else 0.05) * np.arange(2 * N) / (2 * N)
Xr, Pr = chain_cov(2 * N, mprof)
kr = np.array([kernel(Xr, Pr, A, [(N - 1 - j, N - 1 - j + b)])[0] for j in range(b)])
ar = np.max(np.abs(kr + kr[::-1])) / np.max(np.abs(kr))
check('L2 tooth: reflection-breaking mass profile breaks antisymmetry', ar > 1e-4, 'rel %.2e' % ar)

# ---------------------------------------------------------------- H1: hybrid 3+1 per-area kernel
Nh = 150 if not OFF else 180
Ah = list(range(Nh))
pg, pw = np.polynomial.legendre.leggauss(56 if not OFF else 64)
results = {}
for bn_ in ((4, 6) if not OFF else (5, 7)):
    pmax = 9.0 / bn_
    ps = 0.5 * pmax * (pg + 1); ws = 0.5 * pmax * pw
    kp = []
    for p in ps:
        Xh, Ph = chain_cov(2 * Nh, np.full(2 * Nh, (1e-3) ** 2 + p * p))
        kp.append([kernel(Xh, Ph, Ah, [(Nh - 1 - j, Nh - 1 - j + bn_)])[0] for j in range(bn_)])
    kp = np.array(kp)
    for bpar_ in (0.0, float(bn_)):
        Kj = np.array([np.sum(ws * ps * j0(ps * bpar_) * kp[:, j]) / (2 * np.pi) for j in range(bn_)])
        bwj = (bn_ - 2 * np.arange(bn_) - 1) / (np.pi * (bn_**2 + bpar_**2) ** 2)   # discrete slot form of S2
        anti = np.max(np.abs(Kj + Kj[::-1])) / np.max(np.abs(Kj))
        ratio = (Kj[0] - Kj[-1]) / (bwj[0] - bwj[-1])
        results[(bn_, bpar_)] = ratio
        print('   b_n=%d b_par=%.0f  K_j*pi|b|^4 = %s  (BW: b_n-2j-1)  end-ratio %.3f' %
              (bn_, bpar_, np.array2string(Kj * np.pi * (bn_**2 + bpar_**2) ** 2, precision=3), ratio))
        check('H1 b_n=%d b_par=%.0f per-area kernel antisymmetric' % (bn_, bpar_), anti < 1e-5, 'rel %.1e' % anti)
        check('H1 b_n=%d b_par=%.0f per-area kernel within 20%% of BW' % (bn_, bpar_), abs(ratio - 1) < 0.2,
              'ratio %.3f' % ratio)
k1, k2 = sorted({k[0] for k in results})
check('H1 lattice-to-BW ratio approaches 1 as b_n grows (b_par=0)',
      abs(results[(k2, 0.0)] - 1) < abs(results[(k1, 0.0)] - 1) + 0.02,
      '%.3f -> %.3f' % (results[(k1, 0.0)], results[(k2, 0.0)]))

# ---------------------------------------------------------------- M1: frozen-kernel mechanism
tt = np.linspace(0, 1, 4001)
for xv in ((0.05, 0.1, 0.2) if not OFF else (0.03, 0.3)):
    ga = (tt * xv - (1 - tt) * xv) * np.exp(-xv)        # antisymmetric g(a,c) = (a-c) e^{-(a+c)}
    gs = np.exp(-(tt * xv)) * np.exp(-((1 - tt) * xv)) - np.exp(-xv) + xv * tt * (1 - tt)   # generic, not antisym
    Ia, Is = np.trapezoid(ga, tt), np.trapezoid(gs, tt)
    check('M1 |b|L=%.2f antisymmetric frozen kernel pairs to 0' % xv, abs(Ia) < 1e-12, '%.1e' % Ia)
    check('M1 |b|L=%.2f generic frozen kernel pairs to nonzero (tooth)' % xv, abs(Is) > 1e-4, '%.2e' % Is)

print('ALL CHECKS PASS (%d)' % NCHK[0] if not FAILS else 'FAILURES: %s' % FAILS)
sys.exit(1 if FAILS else 0)
