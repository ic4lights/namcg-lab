# Item 140 r1: checks that the attributed statements match what the cited results give.
# Run: python proposals/140-appH-citation-package/verify_140.py
import itertools, math, sys
sys.stdout.reconfigure(line_buffering=True)
import numpy as np
import sympy as sp

ok_all = True
def check(name, cond):
    global ok_all
    print(('PASS ' if cond else 'FAIL ') + name)
    ok_all = ok_all and bool(cond)

# ---------- Part A: Kuriki-Numata attribution (s1) ----------
# A1. Real case, Theorem 1 of KN specialised to 1x1: E[w^n] for w ~ chi2_nu(delta) is the sum over
# partial matchings (dashed edges) of 2n vertices with solid edges (2i-1,2i); every component is a
# cycle (weight nu) or a chain (weight delta). Enumerate and compare with eq. (20) and the MGF.
nu, de, t = sp.symbols('nu delta t')
def kn_real_moment(n):
    V = list(range(2*n)); solid = {v: v ^ 1 for v in V}
    total = 0
    def matchings(rem):
        if not rem: yield []; return
        a = rem[0]; rest = rem[1:]
        for m in matchings(rest): yield m          # a single
        for i, b in enumerate(rest):
            for m in matchings(rest[:i] + rest[i+1:]): yield [(a, b)] + m
    for M in matchings(V):
        dash = {}
        for a, b in M: dash[a] = b; dash[b] = a
        seen = set(); cyc = ch = 0
        for v in V:
            if v in seen: continue
            comp = []; stack = [v]
            while stack:
                x = stack.pop()
                if x in seen: continue
                seen.add(x); comp.append(x); stack.append(solid[x])
                if x in dash: stack.append(dash[x])
            if all(x in dash for x in comp): cyc += 1
            else: ch += 1
        total += nu**cyc * de**ch
    return sp.expand(total)
mgf = (1 - 2*t)**(-nu/2) * sp.exp(de*t/(1 - 2*t))
ser = sp.series(mgf, t, 0, 5).removeO()
for n in range(1, 5):
    eq20 = sum(sp.binomial(n, m) * sp.prod([nu + 2*(n - i) for i in range(1, m+1)]) * de**(n - m) for m in range(n+1))
    mg = sp.expand(sp.factorial(n) * ser.coeff(t, n))
    check(f'A1 KN real graph sum = eq.(20) = MGF moment, n={n}', sp.expand(kn_real_moment(n) - eq20) == 0 and sp.expand(eq20 - mg) == 0)

# A2. Connected components give cumulants kappa_k = 2^(k-1)(k-1)!(nu + k delta) of chi2_nu(delta).
lmgf = sp.series(sp.log(mgf), t, 0, 6).removeO()
for k in range(1, 6):
    kap = sp.expand(sp.factorial(k) * lmgf.coeff(t, k))
    check(f'A2 cumulant chi2_nu(delta) k={k}', sp.simplify(kap - 2**(k-1)*sp.factorial(k-1)*(nu + k*de)) == 0)

# A3. Slot law of the manuscript: kernel (1-theta t)^(-1) exp(c theta t/(1-theta t)) is the MGF of
# (theta/2) chi2_2(2c); its cumulants are (k-1)! theta^k (1 + k c), as printed (kappa_k with theta=s^2 g_i).
th, c = sp.symbols('theta c', positive=True)
kern = (1 - th*t)**(-1) * sp.exp(c*th*t/(1 - th*t))
scaled = mgf.subs({nu: 2, de: 2*c}).subs(t, th*t/2)
check('A3 kernel = MGF of (theta/2) chi2_2(2c)', sp.simplify(kern - scaled) == 0)
lk = sp.series(sp.log(kern), t, 0, 6).removeO()
for k in range(1, 6):
    check(f'A3 kernel cumulant k={k} = (k-1)! theta^k (1+kc)', sp.simplify(sp.factorial(k)*lk.coeff(t, k) - sp.factorial(k-1)*th**k*(1 + k*c)) == 0)
# A3 teeth: the one-degree-of-freedom real reading (theta chi2_1) gives different cumulants.
lk1 = sp.series(sp.log((1 - 2*th*t)**sp.Rational(-1, 2)), t, 0, 3).removeO()
check('A3 teeth: chi2_1 reading rejected', sp.simplify(sp.factorial(2)*lk1.coeff(t, 2) - th**2) != 0)

# A4. Set-partition formula H_n = sum_pi prod kappa_|B| vs n! [t^n] kernel, two slots with shifts.
g1, g2, c1, c2, s2 = sp.Rational(3, 5), sp.Rational(7, 5), sp.Rational(1, 3), sp.Rational(2, 7), sp.Rational(1, 2)
K2 = sp.prod([(1 - s2*g*t)**(-1) * sp.exp(cc*s2*g*t/(1 - s2*g*t)) for g, cc in ((g1, c1), (g2, c2))])
ser2 = sp.series(K2, t, 0, 6).removeO()
kap = lambda k: sp.factorial(k-1) * s2**k * (g1**k*(1 + k*c1) + g2**k*(1 + k*c2))
def setparts(n):
    from sympy.utilities.iterables import multiset_partitions
    return multiset_partitions(list(range(n)))
for n in range(1, 6):
    Hn = sum(sp.prod([kap(len(B)) for B in P]) for P in setparts(n))
    check(f'A4 H_{n} set-partition = n![t^n]kernel', sp.simplify(Hn - sp.factorial(n)*ser2.coeff(t, n)) == 0)

# ---------- Part B: HCIZ and the exact D=3 diagonal law (s2, s3) ----------
# B1. int_{a,b>0} exp(-alpha a - beta b) min(a,b) = 1/(alpha beta (alpha+beta)).
a, b, al, be = sp.symbols('a b alpha beta', positive=True)
# split the quadrant into b>a (min=a) and a>b (min=b):
I1 = sp.integrate(sp.integrate(a*sp.exp(-al*a - be*b), (b, a, sp.oo)), (a, 0, sp.oo)) + \
     sp.integrate(sp.integrate(b*sp.exp(-al*a - be*b), (a, b, sp.oo)), (b, 0, sp.oo))
check('B1 Laplace kernel of min(a,b)', sp.simplify(I1 - 1/(al*be*(al + be))) == 0)
# The change of variables a=g1, b=g1+g2 has unit Jacobian and exponent -(t1-t2)a - t2 b:
t1, t2 = sp.symbols('t1 t2')
check('B1 exponent map', sp.expand((-(t1*a) - t2*(b - a)) - (-(t1 - t2)*a - t2*b)) == 0)
D3 = lambda x: (x[0]-x[1])*(x[0]-x[2])*(x[1]-x[2])
check('B1 1/(alpha beta(alpha+beta)) = 1/Delta(t1,t2,0)', sp.simplify(1/((t1-t2)*t2*t1) - 1/D3((t1, t2, 0))) == 0)
# B2. sum_w eps(w) exp(t.lambda_w) (t3=0) = det(exp(t_i lambda_j)); limit t->0 of det/Delta(t) = Delta(lambda)/2.
L = sp.symbols('l1 l2 l3'); T = (t1, t2, 0)
perms = list(itertools.permutations(range(3)))
sgn = lambda p: sp.Matrix(3, 3, lambda i, j: 1 if p[i] == j else 0).det()
S = sum(sgn(p)*sp.exp(t1*L[p[0]] + t2*L[p[1]]) for p in perms)
Dt = sp.Matrix(3, 3, lambda i, j: sp.exp(T[i]*L[j])).det()
check('B2 alternating sum = det', sp.simplify(S - Dt) == 0)
eps_ = sp.symbols('epsilon')
lim = sp.limit(sp.series((Dt/D3(T)).subs({t1: 3*eps_, t2: eps_}), eps_, 0, 1).removeO(), eps_, 0)
check('B2 total mass det/Delta(t) at t->0 equals Delta(lambda)/2', sp.simplify(lim - D3(L)/2) == 0)
# B3. Numerical: rho-hat with Z = Delta(lambda)/2 is a probability density whose Laplace transform is HCIZ.
from scipy import integrate
def kfun(x, y): return min(x, x + y) if (x > 0 and x + y > 0) else 0.0
def rho_hat(d1, d2, lam, Z):
    s = 0.0
    for p in perms:
        s += float(sgn(p)) * kfun(lam[p[0]] - d1, lam[p[1]] - d2)
    return s / Z
def hciz(tt, lam):
    tt = np.array([tt[0], tt[1], 0.0]); lam = np.array(lam)
    M = np.exp(np.outer(tt, lam))
    Dt_ = (tt[0]-tt[1])*(tt[0]-tt[2])*(tt[1]-tt[2]); Dl = (lam[0]-lam[1])*(lam[0]-lam[2])*(lam[1]-lam[2])
    return 2*np.linalg.det(M)/(Dt_*Dl)
def quad2(f, lam):
    # rho-hat is piecewise linear with kinks on d1=lambda_j, d2=lambda_j, d1+d2=lambda_a+lambda_b;
    # pass every kink to quad as a breakpoint so adaptive Gauss-Kronrod converges to machine precision.
    lo, hi = min(lam), max(lam)
    sums = sorted(set(lam[x] + lam[y] for x in range(3) for y in range(3) if x != y))
    outer_pts = sorted(set(list(lam) + [c - l for c in sums for l in lam if lo < c - l < hi]))
    def inner(y):
        pts = sorted(set(list(lam) + [c - y for c in sums if lo < c - y < hi]))
        return integrate.quad(lambda x: f(x, y), lo, hi, points=pts, epsabs=1e-14, epsrel=1e-13, limit=400)[0]
    return integrate.quad(inner, lo, hi, points=outer_pts, epsabs=1e-13, epsrel=1e-12, limit=400)[0]
for lam in ((0.6, 0.3, 0.1), (0.7, 0.25, 0.05), (0.45, 0.35, 0.2)):
    Z = (lam[0]-lam[1])*(lam[0]-lam[2])*(lam[1]-lam[2])/2
    lo, hi = lam[2], lam[0]
    mass = quad2(lambda x, y: rho_hat(x, y, lam, Z), lam)
    check(f'B3 mass 1 at lambda={lam}: {mass:.12f}', abs(mass - 1) < 1e-8)
    for tt in ((1.3, -0.4), (-2.0, 0.7), (0.5, 2.5)):
        LT = quad2(lambda x, y: math.exp(tt[0]*x + tt[1]*y)*rho_hat(x, y, lam, Z), lam)
        h = hciz(tt, lam)
        check(f'B3 Laplace(rho-hat) = HCIZ at lambda={lam}, t={tt}: {LT:.12f} vs {h:.12f}', abs(LT - h) < 1e-8)
    grid = np.linspace(-1.0, 2.0, 121)
    out = max(abs(rho_hat(x, y, lam, Z)) for x in grid for y in grid if not (lo <= x <= hi and lo <= y <= hi))
    check(f'B3 support in box at lambda={lam}: max |rho-hat| outside = {out:.1e}', out < 1e-12)
lam = (0.6, 0.3, 0.1); Z = 3/200
LT = quad2(lambda x, y: math.exp(1.3*x - 0.4*y)*rho_hat(x, y, lam, Z), lam)
check('B3 teeth: HCIZ constant 1 rejected', abs(LT - hciz((1.3, -0.4), lam)/2) > 1e-3)
check('B3 printed Z values: 3/200 and 117/4000', abs((0.3*0.5*0.2)/2 - 3/200) < 1e-15 and abs((0.45*0.65*0.2)/2 - 117/4000) < 1e-15)
# B4. Independent Haar Monte Carlo of HCIZ itself (normalized Haar on U(3)), statistical check.
rng = np.random.default_rng(140)
def haar(n, m):
    Zc = (rng.standard_normal((m, n, n)) + 1j*rng.standard_normal((m, n, n)))/np.sqrt(2)
    Q, R = np.linalg.qr(Zc)
    dg = np.diagonal(R, axis1=1, axis2=2); ph = dg/np.abs(dg)
    return Q*ph[:, None, :]
U = haar(3, 400000); lam = np.array([0.6, 0.3, 0.1])
d = np.einsum('mij,j,mij->mi', U, lam, U.conj()).real
for tt in ((1.3, -0.4), (-2.0, 0.7)):
    vals = np.exp(tt[0]*d[:, 0] + tt[1]*d[:, 1]); est = vals.mean(); se = vals.std()/np.sqrt(len(vals))
    h = hciz(tt, lam)
    check(f'B4 Haar MC E exp(t.d) = HCIZ, t={tt}: {est:.6f} +- {se:.1e} vs {h:.6f}', abs(est - h) < 5*se)
check('B4 MC: E d_i = 1/3', np.allclose(d.mean(axis=0), 1/3, atol=2e-3))
print('ALL CHECKS PASS' if ok_all else 'SOME CHECK FAILED')
sys.exit(0 if ok_all else 1)
