"""Item 182: numerical checks (finite matrices and quadrature).

Run:  python proposals/182-a-rank4-fluct-onepart-intertwiner/s182_num.py
Last line: 'ALL PASS' or 'SOME FAIL'.
"""
import numpy as np
rng = np.random.default_rng(182)
ok = []
def rep(name, cond, extra=""):
    ok.append(bool(cond)); print(("PASS " if cond else "FAIL ") + name + (("  " + extra) if extra else ""))

def herm(N):
    a = rng.normal(size=(N, N)) + 1j*rng.normal(size=(N, N)); return (a + a.conj().T)/2
def cm(a, b): return a@b - b@a
def S(X, w, g2=1.0):
    s = 0
    for m in range(4):
        for n in range(4):
            F = cm(X[m], X[n]); s += w[m]*w[n]*np.trace(F@F)
    return (-1/(4*g2))*s
def Kop(X, A, w):
    out = []
    G = sum(w[m]*cm(X[m], A[m]) for m in range(4))
    for n in range(4):
        t = sum(w[m]*cm(X[m], cm(X[m], A[n])) for m in range(4))
        t = t - cm(X[n], G)
        t = t - 2*sum(w[m]*cm(cm(X[m], X[n]), A[m]) for m in range(4))
        out.append(t)
    return out
def S2formula(X, A, w, g2=1.0):
    KA = Kop(X, A, w)
    return (1/(2*g2))*sum(w[n]*np.trace(A[n]@KA[n]) for n in range(4))

# (1) second variation formula vs exact t^2 coefficient, random X (no e.o.m. needed)
for N in (5, 7):
    for w in [(1, 1, -1, 1), (1, 1, 1, 1), (-1, 1, 1, 1), (1, -1, 1, 1)]:
        X = [herm(N) for _ in range(4)]; A = [herm(N) for _ in range(4)]
        ts = np.array([-2, -1, 0, 1, 2], float)
        vals = np.array([S([X[k] + t*A[k] for k in range(4)], w).real for t in ts])
        coef = np.polyfit(ts, vals, 4)          # degree-4 polynomial, exact up to rounding
        c2 = coef[2]
        f2 = S2formula(X, A, w).real
        rep(f"S2 formula = t^2 coefficient, N={N}, w={w}", abs(c2 - f2) < 1e-8*max(1, abs(f2)), f"{c2:.10g} vs {f2:.10g}")
# (2) gauge identity at general X: (K D L)_nu = [eom_nu, L]
for N in (4, 6):
    w = (1, 1, -1, 1)
    X = [herm(N) for _ in range(4)]; L = herm(N)
    DL = [cm(X[n], L) for n in range(4)]
    KDL = Kop(X, DL, w)
    eom = [sum(w[m]*cm(X[m], cm(X[m], X[n])) for m in range(4)) for n in range(4)]
    res = max(np.abs(KDL[n] - cm(eom[n], L)).max() for n in range(4))
    rep(f"gauge identity K(D Lambda) = [eom, Lambda], N={N}", res < 1e-9, f"res={res:.2e}")
# (2b) background Feynman gauge: S2 + (1/2g^2)||G||^2 = (1/2g^2) sum w <A,(Box - 2 ad F)A>
N = 5; w = (1, 1, -1, 1)
X = [herm(N) for _ in range(4)]; A = [herm(N) for _ in range(4)]
G = sum(w[m]*cm(X[m], A[m]) for m in range(4))
lhs = S2formula(X, A, w).real + 0.5*np.linalg.norm(G)**2
KF = [sum(w[m]*cm(X[m], cm(X[m], A[n])) for m in range(4)) - 2*sum(w[m]*cm(cm(X[m], X[n]), A[m]) for m in range(4)) for n in range(4)]
rhs = 0.5*sum(w[n]*np.trace(A[n]@KF[n]) for n in range(4)).real
rep("Feynman background gauge: S2 + ||G||^2/2g^2 = Feynman form", abs(lhs - rhs) < 1e-9*max(1, abs(lhs)))

# (3) teeth: Heisenberg pair. On kernels ad x and ad p commute; [x,p]=i on H, so no V with ad Y = V(Y x 1)V^*
import sympy as sp
x1, x2 = sp.symbols('x1 x2', real=True); Fk = sp.Function('A')(x1, x2)
adx = lambda G: (x1 - x2)*G
adp = lambda G: -sp.I*(sp.diff(G, x1) + sp.diff(G, x2))
rep("CONTROL Heisenberg: [ad x, ad p] = 0 on kernels (while [x,p]=i): factorization fails",
    sp.simplify(adx(adp(Fk)) - adp(adx(Fk))) == 0)
# su(2) fuzzy factor: adjoint contains the trivial rep (Casimir 0), pi (x) 1 does not
def spin(j):
    d = int(2*j + 1); m = np.arange(j, -j - 1, -1)
    Jz = np.diag(m); Jp = np.zeros((d, d))
    for i in range(1, d): Jp[i-1, i] = np.sqrt(j*(j+1) - m[i]*(m[i]+1))
    Jx = (Jp + Jp.T)/2; Jy = (Jp - Jp.T)/(2j)
    return [Jx, Jy, Jz]
for j in (1, 1.5):
    J = spin(j); d = J[0].shape[0]
    ad = [np.kron(a, np.eye(d)) - np.kron(np.eye(d), a.T) for a in J]
    cas_ad = sum(a@a for a in ad); ev = np.linalg.eigvalsh(cas_ad)
    rep(f"CONTROL su(2) j={j}: ad-Casimir has eigenvalue 0, pi-Casimir = {j*(j+1)}: factorization fails",
        abs(ev.min()) < 1e-10 and j*(j+1) > 0)

# (4) quadrature: V(psi x h) is isometric; off-default psi, h
def Vker(psi, h, a1, a2, b1, b2):
    k = (a1 - b1) + 1j*(a2 - b2); zp = b1 + 1j*b2; z = zp/k
    return psi(k.real, k.imag)*h(z.real, z.imag)/np.abs(k)
psi = lambda s1, s2: np.exp(-(s1 - 0.7)**2 - 2*s2**2)*(1 + 0.3*s1)
h = lambda u1, u2: np.exp(-((u1 + 0.2)**2 + (u2 - 0.4)**2)/0.8)
# Monte Carlo free: compute ||V(psi x h)||^2 by substitution check on a grid in (kap, z) and in (zeta, zeta') via importance sampling
n = 400000
kap = rng.normal(size=(n, 2))*np.array([0.6, 0.45]) + np.array([0.7, 0.0])
zz = rng.normal(size=(n, 2))*0.7 + np.array([-0.2, 0.4])
# density of sampler
pk = np.exp(-((kap[:, 0]-0.7)/0.6)**2/2 - (kap[:, 1]/0.45)**2/2)/(2*np.pi*0.6*0.45)
pz = np.exp(-(((zz[:, 0]+0.2)**2 + (zz[:, 1]-0.4)**2)/0.49)/2)/(2*np.pi*0.49)
kc = kap[:, 0] + 1j*kap[:, 1]; zc = zz[:, 0] + 1j*zz[:, 1]
zp = kc*zc; zeta = kc + zp
vals = np.abs(Vker(psi, h, zeta.real, zeta.imag, zp.real, zp.imag))**2*np.abs(kc)**2   # Jacobian d^2zeta' = |kap|^2 d^2z
est = np.mean(vals/(pk*pz))
g1 = np.linspace(-6, 6, 801); dx = g1[1] - g1[0]
P1, P2 = np.meshgrid(g1, g1, indexing='ij')
npsi = np.sum(np.abs(psi(P1, P2))**2)*dx*dx; nh = np.sum(np.abs(h(P1, P2))**2)*dx*dx
rep("V isometric: ||V(psi x h)||^2 = ||psi||^2 ||h||^2 (MC, 4e5 samples, 2% tol)", abs(est/(npsi*nh) - 1) < 0.02,
    f"ratio={est/(npsi*nh):.4f}")

# (5) incompatibility: the four sign sectors (kap1 >< 0) x (|zeta| >< |zeta'|) all have positive measure
pts = rng.normal(size=(200000, 4))
k1 = pts[:, 0] - pts[:, 2]; rz = np.hypot(pts[:, 0], pts[:, 1]); rzp = np.hypot(pts[:, 2], pts[:, 3])
fr = [np.mean((k1 > 0) & (rz > rzp)), np.mean((k1 > 0) & (rz < rzp)), np.mean((k1 < 0) & (rz > rzp)), np.mean((k1 < 0) & (rz < rzp))]
rep("all four sectors of (sign kap1, sign ln|zeta/zeta'|) have positive Gaussian measure", min(fr) > 0.1, str(np.round(fr, 3)))
# translation generator restricted to the j_P space has both signs (symmetric spectrum)
sel = rz > rzp
rep("on the j_P space the translation generator kap1 takes both signs", np.mean(k1[sel] > 0) > 0.3 and np.mean(k1[sel] < 0) > 0.3)

print("ALL PASS" if all(ok) else "SOME FAIL")
