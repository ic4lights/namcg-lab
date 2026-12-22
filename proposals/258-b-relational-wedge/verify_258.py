"""Item 258 verification pack: Jordan spectral cut of the coordinate matrices.
A  superoperator identities for arbitrary matrices (L_A phi = A phi, R_A phi = phi A, J=(L+R)/2, ad=L-R)
B  Moyal-plane symbol calculus: J_x = multiplication by x (exact), ad_x = i theta d_p; quadratic g: Jordan != mult
C  slice structure: J_1 + c ad_1 on the k_2 fibre is x^1 - c theta1 k_2 ; time-zero fields have midpoint kernels
D  in-in / edge-inclusive blocks of 1_I(X^1) contain time-zero kernels only as stated (discrete midpoint test)
E  planar space-space blocks: per-mode shift theta|k|/2 is a vacuum-preserving symplectic map (ring lattice) + teeth
Usage: python verify_258.py [--seed 1] [--dim 5] [--theta 0.7]
"""
import argparse, itertools, numpy as np, sympy as sp
ap = argparse.ArgumentParser(); ap.add_argument('--seed', type=int, default=1)
ap.add_argument('--dim', type=int, default=5); ap.add_argument('--theta', type=float, default=0.7)
a = ap.parse_args(); rng = np.random.default_rng(a.seed); fails = []
def chk(name, ok, info=''):
    print(('PASS ' if ok else 'FAIL ') + name + ('  ' + info if info else ''));  (None if ok else fails.append(name))

# ---------------- A: superoperator identities (row-major vec: vec(A phi B) = (A kron B^T) vec(phi))
n = a.dim; I = np.eye(n)
def herm(): M = rng.normal(size=(n, n)) + 1j*rng.normal(size=(n, n)); return (M + M.conj().T)/2
X = [herm() for _ in range(4)]
Lo = lambda A: np.kron(A, I); Ro = lambda A: np.kron(I, A.T)
J = [(Lo(A) + Ro(A))/2 for A in X]; ad = [Lo(A) - Ro(A) for A in X]
com = lambda P, Q: P @ Q - Q @ P
err1 = err2 = err3 = err4 = 0.0
for i, j in itertools.permutations(range(4), 2):
    C = com(X[i], X[j])
    err1 = max(err1, np.abs(com(J[i], J[j]) - 0.25*(Lo(C) - Ro(C))).max())
    err2 = max(err2, np.abs(com(J[i], ad[j]) - 0.5*(Lo(C) + Ro(C))).max())
    err3 = max(err3, np.abs(com(ad[i], ad[j]) - (Lo(C) - Ro(C))).max())
for i in range(4):
    err4 = max(err4, np.abs(Lo(X[i]) - (J[i] + 0.5*ad[i])).max() + np.abs(Ro(X[i]) - (J[i] - 0.5*ad[i])).max())
chk('A1 [J_a,J_b] = 1/4 ad_[Xa,Xb]', err1 < 1e-12, 'maxerr=%.1e' % err1)
chk('A2 [J_a,ad_b] = 1/2 (L+R)_[Xa,Xb]', err2 < 1e-12, 'maxerr=%.1e' % err2)
chk('A3 [ad_a,ad_b] = ad_[Xa,Xb]', err3 < 1e-12, 'maxerr=%.1e' % err3)
chk('A4 L = J + ad/2, R = J - ad/2', err4 < 1e-12, 'maxerr=%.1e' % err4)
tooth = np.abs(com(J[0], J[1])).max()
chk('A-CTRL generic (noncentral) commutator: Jordan operators do NOT commute', tooth > 1e-3, '|[J0,J1]|=%.3f' % tooth)

# ---------------- B: Moyal plane, [x,p] = i th (x <-> X^3, p <-> X^4)
x, p, th = sp.symbols('x p theta', real=True)
def star(f, g, order=12):
    out = 0
    for m in range(order + 1):
        term = 0
        for k in range(m + 1):
            term += sp.binomial(m, k)*(-1)**k*sp.diff(f, x, m - k, p, k)*sp.diff(g, x, k, p, m - k)
        out += (sp.I*th/2)**m/sp.factorial(m)*term
    return sp.expand(out)
coeffs = rng.integers(-3, 4, size=(7, 7))
f = sum(int(coeffs[i, j])*x**i*p**j for i in range(7) for j in range(7) if i + j <= 6)
chk('B0 star product associativity on polynomials (sanity)',
    sp.expand(star(star(x, p), f) - star(x, star(p, f))) == 0)
chk('B1 (x*f + f*x)/2 = x f exactly', sp.expand((star(x, f) + star(f, x))/2 - x*f) == 0)
chk('B2 x*f - f*x = i theta d_p f', sp.expand(star(x, f) - star(f, x) - sp.I*th*sp.diff(f, p)) == 0)
chk('B3 (p*f + f*p)/2 = p f exactly', sp.expand((star(p, f) + star(f, p))/2 - p*f) == 0)
g = x**2 + p**2
jg = sp.expand((star(g, f) + star(f, g))/2)
chk('B4 quadratic g=x^2+p^2: Jordan = g f - theta^2/4 Lap f',
    sp.expand(jg - (g*f - th**2/4*(sp.diff(f, x, 2) + sp.diff(f, p, 2)))) == 0)
chk('B-CTRL Jordan of the radial matrix is NOT a multiplication operator', sp.expand(jg - g*f) != 0)
# left action on a plane wave e^{i k p}: x*e = (x - th k/2) e  (left), e*x = (x + th k/2) e (right)
k = sp.symbols('k', real=True); e = sp.exp(sp.I*k*p)
left = sp.simplify((x*e + sp.I*th/2*sp.diff(e, p))/e); right = sp.simplify((x*e - sp.I*th/2*sp.diff(e, p))/e)
chk('B5 L_x = x - th k/2, R_x = x + th k/2 on e^{ikp}', sp.simplify(left - (x - th*k/2)) == 0 and sp.simplify(right - (x + th*k/2)) == 0)

# ---------------- C: time-zero fields (X^1 = q, X^2 = -i th1 d_q), kernel K(q',q'') from symbol phi(x1,x2)
q1, q2, y, t1, k2 = sp.symbols('q1 q2 y theta1 k2', real=True)
fx = sp.Function('f')
mid = (q1 + q2)/2; dif = q1 - q2
K0 = sp.integrate(fx(mid)*sp.DiracDelta(y)*sp.exp(sp.I*y*dif/t1), (y, -sp.oo, sp.oo))/(2*sp.pi*t1)
chk('C1 time-zero field f(x1)delta(x2): kernel f(midpoint)/(2 pi theta1)', sp.simplify(K0 - fx(mid)/(2*sp.pi*t1)) == 0)
K1 = sp.integrate(fx(mid)*sp.DiracDelta(y, 1)*sp.exp(sp.I*y*dif/t1), (y, -sp.oo, sp.oo))/(2*sp.pi*t1)
chk('C2 time-zero momentum f(x1)delta\'(x2): kernel ~ f(midpoint) (q\'-q\'\')', sp.simplify(K1*t1*2*sp.pi/fx(mid) + sp.I*dif/t1) == 0)
# J_1 + c ad_1 on the fibre e^{i k2 x2}: x1 + c*(i th1 d_2) -> x1 - c th1 k2
xx1, cc = sp.symbols('x1 c', real=True); e2 = sp.exp(sp.I*k2*sp.Symbol('x2', real=True))
val = sp.simplify((xx1*e2 + cc*sp.I*t1*sp.diff(e2, sp.Symbol('x2', real=True)))/e2)
chk('C3 J_1 + c ad_1 = x1 - c theta1 k2 on the k2 fibre (Jordan: c=0 only k2-independent)', sp.simplify(val - (xx1 - cc*t1*k2)) == 0)

# ---------------- D: midpoint kernels on a symmetric grid q_i=i, |i|<=Ng; f supported on |s|<=S0 (s=i+j)
Ng, S0 = 60, 20   # f lives on midpoints well inside; anti-diagonals reach the grid edge -> infinite-line proxy
def allowed_dim(inside):
    # unknowns f_s, s in [-S0,S0]; constraint: f_s = 0 if some (i,j), i+j=s, |i|,|j|<=Ng, violates 'inside'
    free = 0
    for s in range(-S0, S0 + 1):
        ok = all(inside(i, s - i) for i in range(-Ng, Ng + 1) if abs(s - i) <= Ng)
        free += ok
    return free
inin_half = allowed_dim(lambda i, j: i > 0 and j > 0)
edge_half = allowed_dim(lambda i, j: (i > 0 or j > 0))
inin_int = allowed_dim(lambda i, j: (0 < i < 10 and 0 < j < 10))
edge_int = allowed_dim(lambda i, j: (0 < i < 10) or (0 < j < 10))
jordan_half = sum(1 for s in range(-S0, S0 + 1) if s > 0)
chk('D1 in-in block of 1_{q>0}(X^1): no time-zero field', inin_half == 0, 'dim=%d' % inin_half)
chk('D2 edge-inclusive block of 1_{q>0}(X^1): exactly the midpoint>0 fields (= Jordan wedge)', edge_half == jordan_half, 'dim=%d vs %d' % (edge_half, jordan_half))
chk('D3 in-in block of a bounded interval: none', inin_int == 0, 'dim=%d' % inin_int)
chk('D4 edge-inclusive block of a bounded interval: none', edge_int == 0, 'dim=%d' % edge_int)
chk('D-CTRL trivial projector (I = whole line) keeps every midpoint field', allowed_dim(lambda i, j: True) == 2*S0 + 1)

# ---------------- E: ring lattice, per-mode shifted half-ring blocks (planar space-space cut)
Lr = 120
def ring_cov(m2):
    Kmat = np.diag(2 + m2) - np.roll(np.eye(Lr), 1, 0) - np.roll(np.eye(Lr), -1, 0)
    w, V = np.linalg.eigh(Kmat); return 0.5*(V*w**-0.5) @ V.T, 0.5*(V*w**0.5) @ V.T
def block_S(Xc, Pc, idx):
    nu = np.sqrt(np.clip(np.linalg.eigvals(Xc[np.ix_(idx, idx)] @ Pc[np.ix_(idx, idx)]).real, 0.25, None))
    nu = nu[nu > 0.5 + 1e-12]; return float(np.sum((nu + .5)*np.log(nu + .5) - (nu - .5)*np.log(nu - .5)))
kmodes = np.linspace(0.05, 1.2, 9)            # transverse momenta k_4 (lattice units)
thl = a.theta*10                               # theta in lattice units^2 -> shift th|k|/2 sites
tot0 = totS = totT0 = totTS = 0.0
for kk in kmodes:
    Xc, Pc = ring_cov(np.full(Lr, kk**2))
    sh = int(round(thl*abs(kk)/2))
    tot0 += block_S(Xc, Pc, list(range(0, Lr//2)))
    totS += block_S(Xc, Pc, [(i + sh) % Lr for i in range(0, Lr//2)])
    m2 = kk**2*(1 + 0.8*np.cos(2*np.pi*np.arange(Lr)/Lr))   # inhomogeneous control
    Xt, Pt = ring_cov(m2)
    totT0 += block_S(Xt, Pt, list(range(0, Lr//2)))
    totTS += block_S(Xt, Pt, [(i + sh) % Lr for i in range(0, Lr//2)])
chk('E1 translation-invariant state: per-mode shifted cut has the same entropy', abs(totS - tot0) < 1e-9, 'S0=%.10f Sshift=%.10f' % (tot0, totS))
chk('E-CTRL inhomogeneous state: the shift changes the entropy', abs(totTS - totT0) > 1e-3, 'diff=%.4f' % (totTS - totT0))
alpha = lambda k3, k4: a.theta/2*abs(k4)*k3
chk('E2 phase theta|k4|k3/2 odd under k->-k (real structure preserved)', all(abs(alpha(-u, -v) + alpha(u, v)) < 1e-15 for u, v in rng.normal(size=(5, 2))))
print('SUMMARY: %d failure(s)' % len(fails))
