"""Proposal 266: metric (Hilbert) stress of the Poisson-limit tree density.
Tree density (appH, next-order paragraph): rho Theta^{mu nu} Theta^{mu nu} = rho G^{mu nu} eta_{mu nu}, eta = delta,
with G^{-1} = Theta Theta^T and sqrt(G) = rho^2, so the density is L(G) = (det G)^{1/4} G^{mu nu} eta_{mu nu}.
Claims: (T1) T_{mu nu} := -(2/sqrt G) dL/dG^{mu nu} = -2 rho^{-1} (eta_{mu nu} - 1/4 G_{mu nu} G^{ab} eta_ab)  (exact);
(T2) G^{mu nu} T_{mu nu} = 0 (traceless) and L is invariant under G -> c G;
(T3) at a constant anisotropic block, on a first-order direction delta omega(p) with delta Pf = 0, delta(T_{mu nu} n^mu n^nu) != 0
     (zero-derivative datum), whereas the order-l^4 area defect there vanishes (items 256/265): the tree stress cannot be the
     compensator.  Control: at the isotropic block T = 0 identically.  Tooth: exponent 1/2 in place of 1/4 breaks T2."""
import sympy as sp, random
random.seed(266)
def rsym(n=4):
    while True:
        M = sp.Matrix(n, n, lambda i, j: sp.Rational(random.randint(-3, 3), random.randint(1, 3)))
        G = M*M.T + sp.eye(n)
        if G.det() != 0: return G
eps = sp.Symbol('eps')
eta = sp.eye(4)
def Ldens(Gi, power=sp.Rational(1, 4)):  # as a function of the inverse metric G^{mu nu}
    return (1/Gi.det())**power*(Gi.multiply_elementwise(eta)).trace() if False else (1/Gi.det())**power*sum(Gi[i, j]*eta[i, j] for i in range(4) for j in range(4))
ok = True
for trial in range(3):
    G = rsym(); Gi = G.inv(); rho = G.det()**sp.Rational(1, 4)
    T = -2/rho*(eta - G*sum(Gi[a, b]*eta[a, b] for a in range(4) for b in range(4))/4)
    for (m, n) in [(0, 0), (0, 1), (2, 3), (1, 1)]:
        H = sp.zeros(4); H[m, n] = 1; H[n, m] = 1
        dL = sp.diff(Ldens(Gi + eps*H), eps).subs(eps, 0)
        pred = -sp.sqrt(G.det())/2*sum(T[i, j]*H[i, j] for i in range(4) for j in range(4))
        ok &= sp.simplify(dL - pred) == 0
    tr = sp.simplify(sum(Gi[i, j]*T[i, j] for i in range(4) for j in range(4)))
    ok &= tr == 0
    print(f'trial {trial}: Hilbert-stress formula matches finite variation; trace = {tr}')
print('T1+T2 PASS' if ok else 'T1/T2 FAIL')
c = sp.Symbol('c', positive=True)
G = rsym(); Gi = G.inv()
print('Weyl invariance L(cG)=L(G):', sp.simplify(Ldens(Gi/c) - Ldens(Gi)) == 0)
print('TOOTH exponent 1/2: Weyl invariance', sp.simplify(Ldens(Gi/c, sp.Rational(1, 2)) - Ldens(Gi, sp.Rational(1, 2))) == 0)
# T3: constant block omega = diag blocks theta1^{-1}, theta2^{-1}; G = omega^T omega
def block(t1, t2):
    w = sp.zeros(4); w[0, 1] = 1/t1; w[1, 0] = -1/t1; w[2, 3] = 1/t2; w[3, 2] = -1/t2; return w
def Tnn(w, nvec):
    G = w.T*w; Gi = G.inv(); rho = sp.sqrt(G.det())**sp.Rational(1, 2)
    T = -2/rho*(eta - G*sum(Gi[a, b]*eta[a, b] for a in range(4) for b in range(4))/4)
    n = sp.Matrix(nvec); n = n/sp.sqrt((n.T*G*n)[0])
    return (n.T*T*n)[0], rho
pf = lambda w: w[0, 1]*w[2, 3] - w[0, 2]*w[1, 3] + w[0, 3]*w[1, 2]
for (t1, t2, tag) in [(sp.Rational(3, 2), sp.Rational(1, 2), 'anisotropic'), (1, 1, 'isotropic')]:
    w0 = block(t1, t2)
    T0, _ = Tnn(w0, [1, 2, -1, 1])
    # (a) constant relative rescaling at fixed Pf: d omega_01 = 1, d omega_23 = -omega_23/omega_01
    da = sp.zeros(4); da[0, 1] = 1; da[1, 0] = -1; da[2, 3] = -w0[2, 3]/w0[0, 1]; da[3, 2] = -da[2, 3]
    # (b) random antisymmetric direction projected to delta Pf = 0
    rnd = random.Random(7); db = sp.zeros(4)
    for a in range(4):
        for b in range(a + 1, 4):
            v = sp.Rational(rnd.randint(-4, 4), 3); db[a, b] = v; db[b, a] = -v
    g = sp.diff(pf(w0 + eps*db), eps).subs(eps, 0); h = sp.diff(pf(w0 + eps*da), eps).subs(eps, 0)
    if h == 0:
        db[0, 1] -= g/(w0[2, 3]); db[1, 0] = -db[0, 1]
    else:
        db = db - (g/h)*da
    out = []
    for name, d in (('rescaling', da), ('random', db)):
        dpf = sp.simplify(sp.diff(pf(w0 + eps*d), eps).subs(eps, 0))
        for nv in ([1, 0, 0, 0], [1, 2, -1, 1]):
            dT = sp.nsimplify(sp.simplify(sp.diff(Tnn(w0 + eps*d, nv)[0], eps).subs(eps, 0)))
            out.append(f'{name} n={nv}: dPf={dpf} dT_nn={dT}')
    print(f'{tag} block (T_nn at n=(1,2,-1,1): {sp.simplify(T0)}):')
    for o in out: print('   ', o)
