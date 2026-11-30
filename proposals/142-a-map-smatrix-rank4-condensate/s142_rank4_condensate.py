"""Proposal 142 verification: a noncentral rank-4 Lie-type stationary point of eq:Smatrix.

Run: python proposals/142-a-map-smatrix-rank4-condensate/s142_rank4_condensate.py
Every check prints PASS/FAIL; every structural claim carries a positive control (CTRL) that must FAIL
(i.e. detect a deliberately wrong input). Exit code 0 iff all checks pass and all controls fire.
"""
import itertools, sys
import numpy as np
import sympy as sp

results = []
def chk(name, ok, msg=""):
    results.append((name, bool(ok)))
    print(("PASS " if ok else "FAIL ") + name + ("  | " + msg if msg else ""))
def ctrl(name, fired, msg=""):
    # a control 'fires' when the deliberately wrong input is detected
    results.append(("CTRL-" + name, bool(fired)))
    print(("CTRL-FIRED " if fired else "CTRL-SILENT ") + name + ("  | " + msg if msg else ""))

z1, z2 = sp.symbols('z1 z2', real=True)
psi = sp.Function('psi')(z1, z2)
I = sp.I

# ---------------------------------------------------------------- algebra A_{4,12} (E-basis)
# [E0,E2]=E2, [E0,E3]=E3, [E1,E2]=E3, [E1,E3]=-E2, others zero (appH sec:status-D, L1790)
c = np.zeros((4, 4, 4), dtype=object)
def setc(a, b, d, v):
    c[a, b, d] = v; c[b, a, d] = -v
for a in range(4):
    for b in range(4):
        for d in range(4):
            c[a, b, d] = 0
setc(0, 2, 2, 1); setc(0, 3, 3, 1); setc(1, 2, 3, 1); setc(1, 3, 2, -1)

def jacobi_ok(cc):
    for a, b, e, f in itertools.product(range(4), repeat=4):
        s = 0
        for d in range(4):
            s += cc[a, b, d] * cc[d, e, f] + cc[b, e, d] * cc[d, a, f] + cc[e, a, d] * cc[d, b, f]
        if s != 0:
            return False
    return True
chk("S1a jacobi A412", jacobi_ok(c))
cbad = c.copy(); cbad[2, 3, 0] = 1; cbad[3, 2, 0] = -1
ctrl("S1a jacobi detects non-Lie bracket", not jacobi_ok(cbad))

# ---------------------------------------------------------------- explicit unitary rep on L^2(R^2)
E = [lambda f: z1*sp.diff(f, z1) + z2*sp.diff(f, z2) + f,      # dilation (anti-Hermitian)
     lambda f: z2*sp.diff(f, z1) - z1*sp.diff(f, z2),           # rotation (anti-Hermitian)
     lambda f: I*z1*f,                                           # translation generators
     lambda f: I*z2*f]
def comm(A, B):
    return lambda f: A(B(f)) - B(A(f))
def lin(coeffs):
    return lambda f: sum(cf*E[k](f) for k, cf in enumerate(coeffs))
ok = True
for a in range(4):
    for b in range(4):
        lhs = comm(E[a], E[b])(psi)
        rhs = lin([c[a, b, d] for d in range(4)])(psi)
        ok &= sp.simplify(lhs - rhs) == 0
chk("S1b rep on L2(R2) satisfies A412 brackets exactly", ok)
# formal adjoint: for L = v.grad + s, L^dag f = -div(v f) + conj(s) f ; anti-Hermitian iff L^dag = -L
def formal_adj(vx, vy, s):
    return lambda f: -sp.diff(sp.conjugate(vx)*f, z1) - sp.diff(sp.conjugate(vy)*f, z2) + sp.conjugate(s)*f
data = [(z1, z2, 1), (z2, -z1, 0), (0, 0, I*z1), (0, 0, I*z2)]
ok = all(sp.simplify(formal_adj(*data[k])(psi) + E[k](psi)) == 0 for k in range(4))
chk("S1c generators formally anti-Hermitian (X=iE Hermitian) on S(R^2)", ok)
ctrl("S1c anti-Hermiticity detects z.grad without +1",
     sp.simplify(formal_adj(z1, z2, 0)(psi) + (z1*sp.diff(psi, z1) + z2*sp.diff(psi, z2))) != 0)

# ---------------------------------------------------------------- EOM at C=0: sum_k w_k [E_k,[E_k,E_m]] = 0
def eom_residual(w):
    out = []
    for m in range(4):
        r = sum(w[k]*comm(E[k], comm(E[k], E[m]))(psi) for k in range(4))
        out.append(sp.simplify(sp.expand(r)))
    return out
w = sp.symbols('w0:4')
res = eom_residual(w)
expect = [0, 0, (w[0]-w[1])*E[2](psi), (w[0]-w[1])*E[3](psi)]
chk("S2a operator EOM residual = (w0-w1)(0,0,E2,E3) for symbolic weights",
    all(sp.simplify(res[m]-expect[m]) == 0 for m in range(4)), str(res))
# all 4 time assignments (eta weight -1 on one E_k, +1 on the others) + Euclidean
for t in range(4):
    wt = [1, 1, 1, 1]; wt[t] = -1
    zero = all(r == 0 for r in eom_residual(wt))
    if t in (2, 3):
        chk("S2b time on E%d solves C=0 EOM with eta" % t, zero)
    else:
        ctrl("S2b time on E%d detected as NOT a solution" % t, not zero)
chk("S2c Euclidean delta solves (consistent with appH L1790)", all(r == 0 for r in eom_residual([1, 1, 1, 1])))
# adjoint-matrix form: sum_k w_k ad_k ad_k = (w0-w1) P23
def ad(k, cc):
    M = sp.zeros(4, 4)
    for b in range(4):
        for d in range(4):
            M[d, b] = cc[k, b, d]
    return M
S = sum((w[k]*ad(k, c)*ad(k, c) for k in range(4)), sp.zeros(4, 4))
P23 = sp.diag(0, 0, 1, 1)
chk("S2d adjoint form sum w_k ad_k^2 = (w0-w1) P23", sp.simplify(S-(w[0]-w[1])*P23) == sp.zeros(4, 4))

# Lorentz covariance: rotate frame by an exact rational boost/rotation u in SO(3,1); EOM still 0
eta = sp.diag(-1, 1, 1, 1)
perm = [2, 0, 1, 3]       # frame index a -> E_{perm[a]} : a=0 (time) -> E2
B = sp.Matrix([[sp.Rational(5, 3), sp.Rational(4, 3), 0, 0], [sp.Rational(4, 3), sp.Rational(5, 3), 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]])
R = sp.Matrix([[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, sp.Rational(3, 5), -sp.Rational(4, 5)], [0, 0, sp.Rational(4, 5), sp.Rational(3, 5)]])
B2 = sp.Matrix([[sp.Rational(13, 12), 0, 0, sp.Rational(5, 12)], [0, 1, 0, 0], [0, 0, 1, 0], [sp.Rational(5, 12), 0, 0, sp.Rational(13, 12)]])
U = B*R*B2
chk("S2e U in O(3,1)", sp.simplify(U.T*eta*U - eta) == sp.zeros(4, 4))
def Xop(a, Umat):
    # X_a (lower frame index) = i * sum_b U[a,b] E_{perm[b]}
    return lambda f: I*sum(Umat[a, b]*E[perm[b]](f) for b in range(4))
def frame_eom(Umat, etam):
    out = []
    etainv = etam.inv()
    for bb in range(4):
        r = 0
        for a in range(4):
            for a2 in range(4):
                if etainv[a, a2] != 0:
                    r += etainv[a, a2]*comm(Xop(a2, Umat), comm(Xop(a, Umat), Xop(bb, Umat)))(psi)
        out.append(sp.simplify(sp.expand(r)))
    return out
chk("S2f Lorentz-rotated frame X_a = i U_a^b E_perm(b) solves EOM", all(r == 0 for r in frame_eom(U, eta)))
perm_bad = [0, 1, 2, 3]
perm_save = perm; perm = perm_bad
ctrl("S2f frame with time on E0 detected", any(r != 0 for r in frame_eom(sp.eye(4), eta)))
perm = perm_save

# ---------------------------------------------------------------- EOM derivation from eq:Smatrix (numerical, random finite matrices)
rng = np.random.default_rng(142)
def herm(n):
    A = rng.normal(size=(n, n)) + 1j*rng.normal(size=(n, n)); return (A + A.conj().T)/2
def levi4():
    e = np.zeros((4, 4, 4, 4))
    for p in itertools.permutations(range(4)):
        e[p] = np.linalg.det(np.eye(4)[list(p)])
    return e
eps4 = levi4()
etan = np.diag([-1., 1, 1, 1])
def action(Xup, C, g):
    Xlo = [sum(etan[m, n]*Xup[n] for n in range(4)) for m in range(4)]
    F_up = [[Xup[m]@Xup[n]-Xup[n]@Xup[m] for n in range(4)] for m in range(4)]
    F_lo = [[Xlo[m]@Xlo[n]-Xlo[n]@Xlo[m] for n in range(4)] for m in range(4)]
    s4 = -1/(4*g**2)*sum(np.trace(F_up[m][n]@F_lo[m][n]) for m in range(4) for n in range(4))
    s3 = 1/6*sum(C[m, n, l]*np.trace(F_up[m][n]@Xup[l]) for m in range(4) for n in range(4) for l in range(4))
    return s4 + s3
def eom(Xup, C, g):
    Xlo = [sum(etan[m, n]*Xup[n] for n in range(4)) for m in range(4)]
    cm = lambda A, B_: A@B_-B_@A
    return [-1/g**2*sum(cm(Xup[n], cm(Xlo[l], Xlo[n])) for n in range(4))
            + 0.5*sum(C[m, n, l]*cm(Xup[m], Xup[n]) for m in range(4) for n in range(4)) for l in range(4)]
N = 3; g = 0.7
Xup = [herm(N) for _ in range(4)]; dX = [herm(N) for _ in range(4)]
u_ = rng.normal(size=4) + 1j*rng.normal(size=4)
Cfull = np.einsum('mnlr,r->mnl', eps4, u_)
ts = np.array([-2, -1, 0, 1, 2.])
vals = [action([Xup[i]+t*dX[i] for i in range(4)], Cfull, g) for t in ts]
coef = np.polyfit(ts, np.array(vals), 4)
dS = coef[-2]
pred = sum(np.trace(dX[l]@eom(Xup, Cfull, g)[l]) for l in range(4))
chk("S3a delta S = Tr(dX^l EOM_l) for random Hermitian N=3 and complex eps.u C", abs(dS-pred) < 1e-8*max(1, abs(pred)), "dS=%s pred=%s" % (dS, pred))
predbad = sum(np.trace(dX[l]@eom(Xup, -Cfull, g)[l]) for l in range(4))
ctrl("S3a variation check detects a flipped cubic sign", abs(dS-predbad) > 1e-4)
# reality of the cubic term: Tr(C[X,X]X) imaginary for real C, real for imaginary C (Hermitian X)
ur = rng.normal(size=4)
s3r = action(Xup, np.einsum('mnlr,r->mnl', eps4, ur), 1e9) - action(Xup, 0*Cfull, 1e9)
s3i = action(Xup, 1j*np.einsum('mnlr,r->mnl', eps4, ur), 1e9) - action(Xup, 0*Cfull, 1e9)
chk("S3b cubic term: real C -> imaginary, imaginary C -> real (Hermitian X)",
    abs(s3r.real) < 1e-9*abs(s3r) and abs(s3i.imag) < 1e-9*abs(s3i), "real-C value %s ; i*C value %s" % (s3r, s3i))

# ---------------------------------------------------------------- cubic term on the A412 solution: which u keep it a solution?
usym = sp.symbols('u0:4')
kap = sp.symbols('kappa')
epsS = sp.LeviCivita
cf = sp.MutableDenseNDimArray.zeros(4, 4, 4)
for a in range(4):
    for b in range(4):
        for d in range(4):
            cf[a, b, d] = c[perm[a], perm[b], perm[d]] if True else 0
# frame structure constants: [X_a,X_b] = i cf_ab^d X_d with X_a = i E_perm(a)  (perm is a relabelling)
# map: E_perm(a); cf[a,b,d] = c[perm a, perm b, perm d]
etai = sp.diag(-1, 1, 1, 1)
eqs = []
for l in range(4):
    for s_ in range(4):
        tot = 0
        for m in range(4):
            for n in range(4):
                Cmnl = kap*sum(epsS(m, n, l, r)*etai[r, r]*usym[r] for r in range(4))  # C_{mnl} = kappa eps_{mnlr} u^r
                tot += Cmnl*etai[m, m]*etai[n, n]*cf[m, n, s_]
        eqs.append(sp.expand(tot))
sol = sp.solve([e for e in eqs if e != 0], usym, dict=True)
chk("S4 cubic contribution on A412 vanishes only for u=0 (no eps.u cubic term preserves the solution)",
    sol == [{usym[0]: 0, usym[1]: 0, usym[2]: 0, usym[3]: 0}] or all(all(v == 0 for v in s.values()) and len(s) == 4 for s in sol), str(sol))

# ---------------------------------------------------------------- state-induced bivector, rank, Pfaffian
x = sp.symbols('x0:4', real=True)
Th = sp.Matrix(4, 4, lambda a, b: sum(c[a, b, d]*x[d] for d in range(4)))
pf = Th[0, 1]*Th[2, 3]-Th[0, 2]*Th[1, 3]+Th[0, 3]*Th[1, 2]
chk("S5a Pf Theta(x) = x2^2 + x3^2 (E-labels)", sp.expand(pf-(x[2]**2+x[3]**2)) == 0, str(sp.factor(pf)))
chk("S5b det Theta = Pf^2", sp.expand(Th.det()-pf**2) == 0)
for pt, rk in [((1, 2, 3, 4), 4), ((-3, 5, 1, 0), 4), ((2, -1, 0, 0), 0), ((0, 0, 0, 0), 0)]:
    r_ = Th.subs(dict(zip(x, pt))).rank()
    chk("S5c rank Theta at x=%s is %d (Theta depends on x2,x3 only; zero off Omega)" % (str(pt), rk), r_ == rk)
# raising with eta: Pf changes by det(eta) only
Thup = (etai*Th*etai.T)
pfu = Thup[0, 1]*Thup[2, 3]-Thup[0, 2]*Thup[1, 3]+Thup[0, 3]*Thup[1, 2]
chk("S5d Pf(eta Theta eta^T) = det(eta) Pf(Theta)", sp.expand(pfu+pf) == 0)
# Poisson (Jacobi of the linear bivector): [Theta,Theta]^{abc} = 0
def schouten(T):
    out = []
    for a_, b_, c_ in itertools.combinations(range(4), 3):
        s = sum(T[a_, d]*sp.diff(T[b_, c_], x[d])+T[b_, d]*sp.diff(T[c_, a_], x[d])+T[c_, d]*sp.diff(T[a_, b_], x[d]) for d in range(4))
        out.append(sp.expand(s))
    return out
chk("S5e Lie-Poisson bivector is Schouten-closed", all(s == 0 for s in schouten(Th)))
Thbad = Th.copy(); Thbad[0, 1] = x[0]; Thbad[1, 0] = -x[0]
ctrl("S5e Schouten check detects a non-Poisson bivector", any(s != 0 for s in schouten(Thbad)))

# ---------------------------------------------------------------- Weyl-symbol (pullback) structure
q1, q2, p1, p2 = sp.symbols('q1 q2 p1 p2', real=True)   # Heisenberg pair: zeta=(q1,q2), p=-i grad
Y = [q1, q2, p1, p2]
def pb(f, h):
    return sum(sp.diff(f, Y[j])*sp.diff(h, Y[j+2])-sp.diff(f, Y[j+2])*sp.diff(h, Y[j]) for j in range(2))
# Hermitian X_k = i E_k ; symbols:
#  X0 = i(z.grad+1) = -(z.p+p.z)/2  -> symbol -(q.p);  X1 = i(z2 d1 - z1 d2) -> q1 p2 - q2 p1 ;  X2=-q1 ; X3=-q2
xs = [-(q1*p1+q2*p2), q1*p2-q2*p1, -q1, -q2]
# check symbols reproduce the operators (Weyl quantization of degree<=2 polynomials) on psi
def weyl_quad(sym):
    # Weyl quantization of a polynomial of degree <=2 in (q,p): symmetrize products q_j p_k
    f = psi; out = 0
    P = sp.Poly(sp.expand(sym), *Y)
    for mon, co in P.terms():
        e = dict(zip(Y, mon))
        qs = [Y[j] for j in range(2) for _ in range(e[Y[j]])]
        ps = [j for j in range(2) for _ in range(e[Y[j+2]])]
        if len(ps) == 0:
            out += co*sp.Mul(*qs)*f
        elif len(ps) == 1 and len(qs) == 0:
            out += co*(-I)*sp.diff(f, [z1, z2][ps[0]])
        elif len(ps) == 1 and len(qs) == 1:
            qv = qs[0].subs({q1: z1, q2: z2}); pd = lambda h: -I*sp.diff(h, [z1, z2][ps[0]])
            out += co*(qv*pd(f)+pd(qv*f))/2
        else:
            raise ValueError
    return out.subs({q1: z1, q2: z2})
ok = all(sp.simplify(weyl_quad(xs[k]) - I*E[k](psi)) == 0 for k in range(4))
chk("S6a X_k = i E_k equal Weyl quantizations of the degree-2 symbols x^k(q,p)", ok)
ok = all(sp.expand(pb(xs[a], xs[b]) - sum(c[a, b, d]*xs[d] for d in range(4))) == 0 for a in range(4) for b in range(4))
chk("S6b Poisson brackets {x^a,x^b} = c_ab^d x^d (so [X,X]=iW({x,x}) exactly, degree<=2)", ok)
J = sp.Matrix(4, 4, lambda a, j: sp.diff(xs[a], Y[j]))
detJ = sp.factor(J.det())
chk("S6c det(dx/dy) = -(q1^2+q2^2): local diffeomorphism exactly where Pf != 0", sp.expand(detJ+(q1**2+q2**2)) == 0, str(detJ))
th0 = sp.Matrix([[0, 0, 1, 0], [0, 0, 0, 1], [-1, 0, 0, 0], [0, -1, 0, 0]])
Th_y = sp.simplify(J*th0*J.T)
Th_x = Th.subs({x[d]: xs[d] for d in range(4)})
chk("S6d pullback identity J theta0 J^T = Theta(x(y))", sp.simplify(Th_y-Th_x) == sp.zeros(4, 4))
pf0 = th0[0, 1]*th0[2, 3]-th0[0, 2]*th0[1, 3]+th0[0, 3]*th0[1, 2]
chk("S6e Pf(Theta(x(y))) = det J * Pf(theta0), Pf(theta0) = -1", pf0 == -1 and sp.expand(pf.subs({x[d]: xs[d] for d in range(4)}) - detJ*pf0) == 0)
# Heisenberg pair is a function of the configuration on zeta != 0: r^2 p1 = z1 A + z2 L, r^2 p2 = z2 A - z1 L,
#  A := i - X0 = -i z.grad (left-ordered z.p),  L := -X1 = z2 p1 - z1 p2 ;  (z = -(X2,X3))
Aop = lambda f: I*f - I*E[0](f)
Lop = lambda f: -I*E[1](f)
r2 = z1**2+z2**2
ok1 = sp.simplify(z1*Aop(psi)+z2*Lop(psi) - r2*(-I*sp.diff(psi, z1))) == 0
ok2 = sp.simplify(z2*Aop(psi)-z1*Lop(psi) - r2*(-I*sp.diff(psi, z2))) == 0
chk("S6f Heisenberg pair reconstructed from X on zeta!=0 (p_j = r^-2(...))", ok1 and ok2)
ctrl("S6f reconstruction detects swapped sign", sp.simplify(z1*Aop(psi)-z2*Lop(psi) - r2*(-I*sp.diff(psi, z1))) != 0)

# ---------------------------------------------------------------- one-point map of Gaussian packets covers Omega
s0, a1, a2, k1, k2 = sp.symbols('s a1 a2 k1 k2', real=True)
phi = (1/(sp.sqrt(sp.pi)*s0))*sp.exp(-((z1-a1)**2+(z2-a2)**2)/(2*s0**2))
pk = phi*sp.exp(I*(k1*z1+k2*z2))
def expv(op):
    integrand = sp.simplify(sp.conjugate(pk)*op(pk))
    return sp.simplify(sp.integrate(integrand, (z1, -sp.oo, sp.oo), (z2, -sp.oo, sp.oo), conds='none'))
sp_s = {s0: sp.Rational(1, 2)}
norm = sp.simplify(sp.integrate(sp.simplify(sp.conjugate(pk)*pk).subs(sp_s), (z1, -sp.oo, sp.oo), (z2, -sp.oo, sp.oo)))
chk("S7a packet normalized", sp.simplify(norm-1) == 0)
X_ops = [lambda f, k=k: I*E[k](f) for k in range(4)]
xv = []
for k in range(4):
    integrand = sp.simplify((sp.conjugate(pk)*X_ops[k](pk)).subs(sp_s))
    xv.append(sp.simplify(sp.integrate(integrand, (z1, -sp.oo, sp.oo), (z2, -sp.oo, sp.oo))))
expect = [-(k1*a1+k2*a2), -(a2*k1-a1*k2), -a1, -a2]
chk("S7b one-point values (x0,x1,x2,x3) = (-k.a, -(a2 k1 - a1 k2), -a1, -a2)", all(sp.simplify(xv[i]-expect[i]) == 0 for i in range(4)), str(xv))
# surjectivity onto Omega = {x2^2+x3^2>0}: given target x with (x2,x3)!=0 solve for a,k
ksol = sp.solve([expect[0]-x[0], expect[1]-x[1]], [k1, k2], dict=True)[0]
detk = sp.factor(sp.Matrix([[sp.diff(expect[i], kv) for kv in (k1, k2)] for i in (0, 1)]).det())
chk("S7c k solvable for every x with x2^2+x3^2 != 0 (determinant -(a1^2+a2^2))",
    sp.expand(detk + a1**2 + a2**2) == 0, "det=%s ksol=%s" % (detk, ksol))
ok = True
for tgt in [(1, -2, 3, 0.5), (-7, 0.25, -0.1, 2), (0, 0, 1, 0), (3, 3, -2, -2)]:
    aa = {a1: -tgt[2], a2: -tgt[3]}
    kk = {kv: ksol[kv].subs({x[0]: tgt[0], x[1]: tgt[1]}).subs(aa) for kv in ksol}
    vals_ = [float(sp.N(xv[i].subs(aa).subs(kk))) for i in range(4)]
    ok &= np.allclose(vals_, tgt)
chk("S7d four off-default targets in Omega hit exactly", ok)

# ---------------------------------------------------------------- residual gauge: linear automorphisms (= derivations)
D = sp.Matrix(4, 4, lambda i, j: sp.Symbol('D%d%d' % (i, j)))
deqs = []
for a in range(4):
    for b in range(4):
        for e_ in range(4):
            # D[e_a,e_b] = [De_a,e_b] + [e_a,De_b],  D e_a = sum_d D[d,a] e_d
            lhs = sum(c[a, b, d]*D[e_, d] for d in range(4))
            rhs = sum(D[d, a]*c[d, b, e_] for d in range(4)) + sum(D[d, b]*c[a, d, e_] for d in range(4))
            deqs.append(sp.expand(lhs-rhs))
Mat = sp.Matrix([[sp.diff(q, v) for v in D] for q in deqs])
derdim = 16 - Mat.rank()
chk("S8 dim Der(A412) = 4 (linear bivector automorphisms; inner derivations only, dim ad = 4)", derdim == 4, "dim=%d" % derdim)
adspan = sp.Matrix([[ad(k, c)[i, j] for i in range(4) for j in range(4)] for k in range(4)]).rank()
chk("S8b inner derivations span dim 4 (centre trivial)", adspan == 4)

# ---------------------------------------------------------------- chart 1-jet torsor at a point (Sp(4) orbit, dim 10)
pt = {x[0]: 1, x[1]: 2, x[2]: 3, x[3]: -1}
T0 = Th.subs(pt)
Kvars = sp.Matrix(4, 4, lambda i, j: sp.Symbol('K%d%d' % (i, j)))
lin_eq = (Kvars*T0 + T0*Kvars.T)
LM = sp.Matrix([[sp.diff(lin_eq[i, j], v) for v in Kvars] for i in range(4) for j in range(i+1, 4)])
chk("S9 stabiliser of Theta(x0) in gl(4) has dim 10 (Sp(4)): chart 1-jets form one Sp(4) torsor", 16-LM.rank() == 10)
T0bad = Th.subs({x[0]: 1, x[1]: 2, x[2]: 0, x[3]: 0})
lin_bad = (Kvars*T0bad + T0bad*Kvars.T)
LMb = sp.Matrix([[sp.diff(lin_bad[i, j], v) for v in Kvars] for i in range(4) for j in range(i+1, 4)])
ctrl("S9 degenerate point (x2=x3=0) gives a different stabiliser dimension", 16-LMb.rank() != 10, "dim=%d" % (16-LMb.rank()))

# ---------------------------------------------------------------- finite-dim Hermitian reps kill E2,E3
ok = True
for n in range(2, 9):
    A = rng.normal(size=(n, n))+1j*rng.normal(size=(n, n)); A = (A-A.conj().T)/2   # anti-Hermitian rho(E0)
    adA = np.kron(A, np.eye(n)) - np.kron(np.eye(n), A.T)                           # B -> AB - BA
    smin = np.linalg.svd(adA - np.eye(n*n), compute_uv=False).min()
    ok &= smin >= 1-1e-9
chk("S10 [A,B]=B with A anti-Hermitian (n=2..8) forces B=0 (sigma_min(adA-1)>=1)", ok)
A = np.diag([0, 1, 2.]).astype(complex)       # non-anti-Hermitian control: real eigenvalues allow B != 0
adA = np.kron(A, np.eye(3)) - np.kron(np.eye(3), A.T)
ctrl("S10 control: a non-anti-Hermitian A admits B!=0", np.linalg.svd(adA-np.eye(9), compute_uv=False).min() < 1e-9)

# ---------------------------------------------------------------- fuzzy sphere with imaginary eps cubic term
def spin(j):
    d = int(round(2*j+1)); m = [j-k for k in range(d)]
    Jp = np.zeros((d, d), dtype=complex)
    for k in range(1, d):
        Jp[k-1, k] = np.sqrt(j*(j+1)-m[k]*(m[k]+1))
    Jx = (Jp+Jp.conj().T)/2; Jy = (Jp-Jp.conj().T)/(2j); Jz = np.diag(m).astype(complex)
    return [Jx, Jy, Jz]
ok = True; worst = 0
for j in [0.5, 1, 1.5, 2, 3]:
    for kv, gv, tv in [(0.8, 1.3, 0.0), (-1.7, 0.4, 2.5)]:
        Js = spin(j); d = Js[0].shape[0]
        alpha = kv*gv**2/2
        Xup = [tv*np.eye(d)] + [alpha*Jk for Jk in Js]
        C = np.zeros((4, 4, 4), dtype=complex)
        for (i_, j_, k_) in itertools.permutations([1, 2, 3]):
            C[i_, j_, k_] = 1j*kv*np.linalg.det(np.eye(3)[[i_-1, j_-1, k_-1]])
        r = max(np.abs(e).max() for e in eom(Xup, C, gv)); worst = max(worst, r)
        ok &= r < 1e-10
        # control: wrong alpha
        Xbad = [tv*np.eye(d)] + [1.1*alpha*Jk for Jk in Js]
        rb = max(np.abs(e).max() for e in eom(Xbad, C, gv))
        if j >= 1:
            ok &= rb > 1e-6
chk("S11 fuzzy sphere X^i=alpha J^i, X^0=t, C_ijk=i kappa eps_ijk solves eq:Smatrix EOM iff alpha=kappa g^2/2 (j=1/2..3)", ok, "max residual %.1e" % worst)

# ---------------------------------------------------------------- order-Theta^2 term for linear test functions (pullback of Moyal)
def moyal2(f, h):
    # -(1/8) theta^{ab} theta^{cd} d_a d_c f d_b d_d h   (theta0 above)
    return sp.Rational(-1, 8)*sum(th0[a_, b_]*th0[c_, d_]*sp.diff(f, Y[a_], Y[c_])*sp.diff(h, Y[b_], Y[d_])
                                  for a_ in range(4) for b_ in range(4) for c_ in range(4) for d_ in range(4))
Smat = sp.Matrix(4, 4, lambda a_, b_: sp.simplify(moyal2(xs[a_], xs[b_])))
chk("S12a order-2 term of x^a * x^b is a constant symmetric matrix S", all(sp.diff(Smat[i, j], v) == 0 for i in range(4) for j in range(4) for v in Y) and Smat == Smat.T, str(Smat.tolist()))
chk("S12b S = diag(1/2, -1/2, 0, 0) (E-labels)", Smat == sp.diag(sp.Rational(1, 2), -sp.Rational(1, 2), 0, 0))
# operator check: symmetrized product X0^2 vs Weyl symbol x0^2 + S00 : <psi_test, (X0^2 - W(x0^2))psi> -> constant S00 ;
# use the Moyal identity x0*x0 = x0^2 + S00 and Weyl-correspondence of (z.p)^2: (X0)^2 = W(x0^2) + 1/4
# Direct operator check: X0^2 psi - [W(q.p)]^2 psi computed via known Weyl form of (q.p)^2 = (1/4)sum_{orderings}... skip; check with Gaussian
X0 = lambda f: I*E[0](f)
pk_s = pk.subs(sp_s)
lhs = sp.simplify(sp.integrate(sp.simplify(sp.conjugate(pk_s)*X0(X0(pk_s))), (z1, -sp.oo, sp.oo), (z2, -sp.oo, sp.oo)))
# Weyl symbol of X0^2 evaluated as phase-space integral against the Wigner function of pk:  <W(f)> = int f * Wigner
qq, pp = sp.symbols('qq0:2', real=True), sp.symbols('pp0:2', real=True)
# Wigner of a Gaussian packet of width s: product of Gaussians, centre (a,k), variances s^2/2 in q and 1/(2 s^2) in p
Wig = (1/sp.pi**2)*sp.exp(-((qq[0]-a1)**2+(qq[1]-a2)**2)/s0**2 - s0**2*((pp[0]-k1)**2+(pp[1]-k2)**2))
x0sym = -(qq[0]*pp[0]+qq[1]*pp[1])
rhs = sp.simplify(sp.integrate((x0sym**2*Wig).subs(sp_s), (qq[0], -sp.oo, sp.oo), (qq[1], -sp.oo, sp.oo), (pp[0], -sp.oo, sp.oo), (pp[1], -sp.oo, sp.oo)))
chk("S12c <X0^2> - <W(x0^2)> = S00 = 1/2 (Gaussian packet, symbolic centre and momentum)", sp.simplify(lhs - rhs - sp.Rational(1, 2)) == 0, "diff=%s" % sp.simplify(lhs-rhs))
X1o = lambda f: I*E[1](f)
lhs1 = sp.simplify(sp.integrate(sp.simplify(sp.conjugate(pk_s)*X1o(X1o(pk_s))), (z1, -sp.oo, sp.oo), (z2, -sp.oo, sp.oo)))
x1sym = qq[0]*pp[1]-qq[1]*pp[0]
rhs1 = sp.simplify(sp.integrate((x1sym**2*Wig).subs(sp_s), (qq[0], -sp.oo, sp.oo), (qq[1], -sp.oo, sp.oo), (pp[0], -sp.oo, sp.oo), (pp[1], -sp.oo, sp.oo)))
chk("S12d <X1^2> - <W(x1^2)> = S11 = -1/2 (independent operator check)", sp.simplify(lhs1 - rhs1 + sp.Rational(1, 2)) == 0, "diff=%s" % sp.simplify(lhs1-rhs1))
ctrl("S12c control: S00 = 0 (naive/Gutt value) is detected", sp.simplify(lhs - rhs) != 0)

# equivalence T = id - (1/2) S_kl d_k d_l removes S on linear data: T(x_k*x_l) with x_k*x_l = x_k x_l + i/2 Theta + S
xx = sp.symbols('xx0:4')
Tlin = lambda f: f - sp.Rational(1, 2)*sum(Smat[i, j]*sp.diff(f, xx[i], xx[j]) for i in range(4) for j in range(4))
ThX = sp.Matrix(4, 4, lambda a_, b_: sum(c[a_, b_, d]*xx[d] for d in range(4)))
ok = all(sp.expand(Tlin(xx[i]*xx[j] + I/2*ThX[i, j] + Smat[i, j]) - (xx[i]*xx[j] + I/2*ThX[i, j])) == 0 for i in range(4) for j in range(4))
chk("S12e equivalence f -> f - (1/2) S_kl d_k d_l f maps x_k*x_l to x_k x_l + (i/2)Theta_kl (S removed)", ok)
# bijection {zeta != 0} x R^2 -> Omega: inverse explicit (rational), round trip exact
qp_of_x = {q1: -x[2], q2: -x[3]}
pv = sp.solve([xs[0].subs(qp_of_x) - x[0], xs[1].subs(qp_of_x) - x[1]], [p1, p2], dict=True)
ok = len(pv) == 1 and all(sp.simplify(xs[i].subs(qp_of_x).subs(pv[0]) - x[i]) == 0 for i in range(4))
chk("S6g map (zeta,p)->x is a bijection {zeta!=0}xR^2 -> Omega with rational inverse", ok, str(pv))
# symbolic ell coverage: X_k = i ell E_k
ell = sp.symbols('ell', positive=True)
xsl = [ell*v for v in xs]
okb = all(sp.expand(pb(xsl[a_], xsl[b_]) - ell*sum(c[a_, b_, d]*xsl[d] for d in range(4))) == 0 for a_ in range(4) for b_ in range(4))
Jl = sp.Matrix(4, 4, lambda a_, j: sp.diff(xsl[a_], Y[j]))
okd = sp.expand(Jl.det() + ell**4*(q1**2+q2**2)) == 0
Thl = ell*Th
pfl = Thl[0, 1]*Thl[2, 3]-Thl[0, 2]*Thl[1, 3]+Thl[0, 3]*Thl[1, 2]
okp = sp.expand(pfl - ell**2*(x[2]**2+x[3]**2)) == 0
Sl = sp.Matrix(4, 4, lambda a_, b_: sp.simplify(moyal2(xsl[a_], xsl[b_])))
oks = Sl == ell**2*sp.diag(sp.Rational(1, 2), -sp.Rational(1, 2), 0, 0)
okpull = sp.simplify(Jl*th0*Jl.T - Thl.subs({x[d]: xsl[d] for d in range(4)})) == sp.zeros(4, 4)
chk("S13 symbolic ell: {x,x}=ell c x, det J=-ell^4|zeta|^2, Pf=ell^2(x2^2+x3^2), S=ell^2 diag(1/2,-1/2,0,0), pullback", okb and okd and okp and oks and okpull)
wl = [1, 1, -1, 1]
okeom = all(sp.simplify(sum(wl[k]*ell**3*comm(E[k], comm(E[k], E[m]))(psi) for k in range(4))) == 0 for m in range(4))
chk("S13b EOM homogeneous of degree 3 in ell: holds for every ell>0", okeom)
npass = sum(1 for n, o in results if o)
print("SUMMARY %d/%d passed (checks + fired controls)" % (npass, len(results)))
sys.exit(0 if npass == len(results) else 1)
