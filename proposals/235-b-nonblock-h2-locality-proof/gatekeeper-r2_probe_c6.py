"""gatekeeper-r2 independent probes for item 235 r2 (C6c/C6d/C6e/C6f + teeth).

Self-contained: my own T(i nu), my own bisection census, my own constrained P1
FEM (duplicated ray DOFs + elimination). Imports NOTHING from the pack except
for the final cross-print comparison constants. ell = pi.
"""
import math
import numpy as np
from scipy.linalg import eigh

def T_imag(nu, tau, sigma):
    return (tau + 1.0/tau)*math.cosh(nu*math.pi) + (sigma/(tau*nu))*math.sinh(nu*math.pi)

def T_real(mu, tau, sigma):
    if mu == 0.0:
        return (tau + 1.0/tau) + sigma*math.pi
    return (tau + 1.0/tau)*math.cos(mu*math.pi) + (sigma/(tau*mu))*math.sin(mu*math.pi)

def census(n, tau, sigma, nu_max=40.0, nsamp=400000):
    """Distinct nu>0 with T(i nu) = 2cos(pi k/n): sign changes + touching minima."""
    targets = sorted(set(round(2.0*math.cos(math.pi*k/n), 12) for k in range(2*n)))
    xs = np.linspace(1e-9, nu_max, nsamp)
    found = []
    def add(r):
        if not found or min(abs(r-x) for x in found) > 1e-6:
            found.append(r)
    for t in targets:
        T = (tau + 1.0/tau)*np.cosh(xs*math.pi) + (sigma/(tau*xs))*np.sinh(xs*math.pi)
        f = T - t
        fn = lambda x: T_imag(float(x), tau, sigma) - t
        sgn = np.sign(f)
        for i in np.where(np.diff(sgn) != 0)[0]:
            lo, hi = xs[i], xs[i+1]
            for _ in range(100):
                mid = 0.5*(lo+hi)
                if fn(lo)*fn(mid) <= 0: hi = mid
                else: lo = mid
            add(0.5*(lo+hi))
        a = np.abs(f)
        loc = np.where((a[1:-1] < a[:-2]) & (a[1:-1] <= a[2:]) & (a[1:-1] < 1e-9))[0]
        for i in loc:
            lo, hi = xs[i], xs[i+2]
            for _ in range(200):
                m1 = lo + 0.382*(hi-lo); m2 = lo + 0.618*(hi-lo)
                if abs(fn(m1)) < abs(fn(m2)): hi = m2
                else: lo = m1
            r = 0.5*(lo+hi)
            if abs(fn(r)) < 1e-8: add(r)
    return sorted(found), targets

def my_fem(n, tau, sigma, K):
    """Constrained P1 FEM, duplicated ray DOFs + elimination (my r1 probe3 method)."""
    L = 2.0*math.pi*n; Nel = 2*n*K; h = L/Nel; N = Nel; nd = N + 2*n
    def plus(i):  return N + (i//K) if i % K == 0 else i
    Kmat = np.zeros((nd, nd)); Mmat = np.zeros((nd, nd))
    ke = (1.0/h)*np.array([[1.0,-1.0],[-1.0,1.0]])
    me = (h/6.0)*np.array([[2.0,1.0],[1.0,2.0]])
    for e in range(Nel):
        i = e % N; j = (e+1) % N
        idx = [plus(i), j]
        for a in range(2):
            for b in range(2):
                Kmat[idx[a],idx[b]] += ke[a,b]; Mmat[idx[a],idx[b]] += me[a,b]
    for j in range(2*n):
        Kmat[j*K, j*K] += sigma          # sigma * |u(chi_j^-)|^2 (minus-side base DOF)
    E = np.zeros((nd, N))
    for i in range(N): E[i,i] = 1.0
    for j in range(2*n): E[N+j, j*K] = tau
    w = eigh(E.T@Kmat@E, E.T@Mmat@E, eigvals_only=True)
    return np.sign(w)*np.sqrt(np.abs(w))

def nneg(n, tau, sigma, K):
    w = my_fem(n, tau, sigma, K)
    return int(np.sum(w < -1e-9)), float(np.min(w)), w

print("=== P1 free-cone sanity of my FEM: (2, tau=1, sigma=0) ===")
cnt, lo, w = nneg(2, 1.0, 0.0, 400)
print("  lowest 8 signed mu:", np.round(np.sort(w)[:8], 5), "(expect 0, .5, .5, 1, 1, 1.5, 1.5, 2)")
print("  negatives:", cnt, "(expect 0)")

print("=== P2/P3 census + simplicity at (2,1,-2) ===")
roots, targets = census(2, 1.0, -2.0)
print("  distinct targets:", targets)
print("  distinct roots:", [round(r,6) for r in roots], "(expect ~3: 0.8822, 0.9962, 1.0715)")
nu0 = min(roots, key=lambda r: abs(r-0.9962))
f = lambda x: T_imag(x, 1.0, -2.0)
h = 1e-6
d1 = (f(nu0+h)-f(nu0-h))/(2*h)
print(f"  target-0 root nu={nu0:.6f}: |f(nu)|={abs(f(nu0)):.2e}; f'(nu)={d1:.4f} (|f'|>>0 => SIMPLE root, not a touch)")

print("=== P4 my FEM at (2,1,-2): mode count vs root count ===")
cnt, lo, w = nneg(2, 1.0, -2.0, 400)
neg = np.sort(w[w < -1e-9])
print("  negative eigenvalues:", np.round(neg, 5))
print("  count:", cnt, "(expect 4 = 3 distinct roots + 1 degeneracy); -0.9962 appears twice:",
      int(np.sum(np.abs(w + 0.9962) < 1e-3)) == 2)

print("=== P5 degeneracy mechanism: JP at mu=i*nu0, tau=1, sigma=-2 ===")
nu = nu0
c, s = math.cosh(nu*math.pi), math.sinh(nu*math.pi)
P = np.array([[c, s/(1j*nu)], [-(1j*nu)*s, c]], dtype=complex)   # mu = i nu
J = np.array([[1.0, 0.0], [-2.0, 1.0]])
JP = J @ P
tr = np.trace(JP); det = np.linalg.det(JP)
ev = np.linalg.eigvals(JP)
print(f"  tr(JP)={tr:.2e} (expect ~0), det={det:.2e} (expect ~1)")
print(f"  eigenvalues of JP: {np.round(ev, 6)} (expect +/- i, DISTINCT => diagonalizable)")
M4 = np.linalg.matrix_power(JP, 4)
print(f"  (JP)^4 = I? {np.allclose(M4, np.eye(2), atol=1e-8)}  ((JP)^2=-I => monodromy trivial at T=0)")

print("=== P6 C6c teeth ===")
def c6c_logic(sigma, equation="correct"):
    if equation == "correct":
        g = lambda nu: math.tanh(nu*math.pi/2) - abs(sigma)/(2*nu)
    else:  # wrong constant: perturbed equation
        g = lambda nu: math.tanh(nu*math.pi/2) - abs(sigma)/(2*nu) - 0.05
    nus = np.linspace(1e-6, 60.0, 20000)
    vals = np.array([g(x) for x in nus])
    nsign = int(np.sum(np.diff(np.sign(vals)) != 0))
    root = None
    for i in np.where(np.diff(np.sign(vals)) != 0)[0]:
        lo_, hi_ = nus[i], nus[i+1]
        for _ in range(100):
            mid = 0.5*(lo_+hi_)
            if g(lo_)*g(mid) <= 0: hi_ = mid
            else: lo_ = mid
        root = 0.5*(lo_+hi_)
    tres = abs(T_imag(root, 1.0, sigma) - 2.0) if root is not None else 9e9
    return nsign, root, tres
for sig in (-0.03, -0.01, -1.0):
    ns, r, t = c6c_logic(sig)
    print(f"  correct eq, sigma={sig}: sign changes={ns}, nu={r:.6f}, |T(i nu)-2|={t:.2e} -> pack guard (mono&nsign==1&tres<1e-9): {'PASS' if ns==1 and t<1e-9 else 'FAIL'}")
ns, r, t = c6c_logic(-0.03, equation="wrong")
print(f"  WRONG eq, sigma=-0.03: nu={r:.6f}, |T(i nu)-2|={t:.2e} -> guard fires (tres>=1e-9): {'FIRED' if t>=1e-9 else 'DEAD'}")
ns, r, t = c6c_logic(+0.5)
print(f"  sigma=+0.5: sign changes={ns} -> guard fires (nsign!=1): {'FIRED' if ns!=1 else 'DEAD'}")

print("=== P7 C6e witness + teeth (my independent FEM) ===")
cnt, lo, w = nneg(2, 1.7, -0.01, 400)
print(f"  (2,1.7,-0.01): negatives={cnt} (expect 0); lowest mu={lo:.4f} (expect ~0.1563 > 0; pack C6e + my r1 probe3 agree)")
cens, _ = census(2, 1.7, -0.01)
print(f"  my census: {len(cens)} roots (expect 0)")
cnt, lo, w = nneg(2, 1.0, -0.01, 400)
print(f"  TEETH (2,1.0,-0.01): negatives={cnt} (expect 1) -> C6e-style assertion 'cens==0 and lowest>0' would FAIL: {'FIRED' if cnt!=0 or lo<=0 else 'DEAD'}; lowest={lo:.4f} (my r1: -0.0565)")

print("=== P8 extra off-pack witnesses (my FEM) ===")
for (n_, t_, s_, expect, K) in [(2,1.0,-0.03,1,400), (2,1.0,-0.1,1,400), (2,1.0,-0.5,1,400),
                                 (2,1.0,-1.0,3,400), (3,1.0,-0.3,1,300), (2,1.0,-6.0,4,400),
                                 (3,1.0,-3.0,6,300), (4,1.0,-2.0,8,250), (5,1.0,-1.0,7,250),
                                 (2,1.7,-2.0,3,400), (3,1.5,-0.1,1,300)]:
    cnt, lo, w = nneg(n_, t_, s_, K)
    print(f"  (n={n_},tau={t_},sigma={s_}): negatives={cnt} (my r1/pack expect {expect}) {'OK' if cnt==expect else 'MISMATCH'}; lowest={lo:.4f}")

print("=== P9 zero-mode exceptions (claim-table item 6; NOT in the pack) ===")
for sig, t0 in [(-2.0/math.pi, 0.0), (-4.0/math.pi, -2.0)]:
    T0 = T_real(0.0, 1.0, sig)
    cnt, lo, w = nneg(2, 1.0, sig, 600)
    zeros = int(np.sum(np.abs(w) < 1e-3))
    print(f"  sigma={sig:.6f}: T(0)={T0:.6f} (target {t0}); FEM eigenvalues with |mu|<1e-3: {zeros}")
cnt, lo, w = nneg(2, 1.0, -0.5, 600)
print(f"  TEETH sigma=-0.5 (generic): eigenvalues with |mu|<1e-3: {int(np.sum(np.abs(w)<1e-3))} (expect 0; lowest {lo:.4f})")
print("DONE")
