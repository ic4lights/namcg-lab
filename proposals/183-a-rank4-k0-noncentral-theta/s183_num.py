r"""Item 183 numeric cross-checks (no symbolic simplification): concrete test functions,
off-default ell, random points; domain of Theta^{-1}; Pfaffian zero set.
Run: python proposals/183-a-rank4-k0-noncentral-theta/s183_num.py
"""
import itertools, math, random, sys
import numpy as np
import sympy as sp
from scipy import integrate

z1, z2 = sp.symbols('z1 z2', real=True)
I = sp.I
random.seed(183)
NF = [0]; NP = [0]


def check(name, cond):
    (NP if cond else NF)[0] += 1
    print(('PASS ' if cond else 'FAIL ') + name)


def ops(l):
    X = [lambda f: I*l*(z1*sp.diff(f, z1) + z2*sp.diff(f, z2) + f),
         lambda f: I*l*(z2*sp.diff(f, z1) - z1*sp.diff(f, z2)),
         lambda f: -l*z1*f, lambda f: -l*z2*f]
    Th = sp.zeros(4, 4)
    x2, x3 = -l*z1, -l*z2
    Th[0, 2], Th[0, 3], Th[1, 2], Th[1, 3] = l*x2, l*x3, l*x3, -l*x2
    Th = Th - Th.T
    return X, Th, Th.inv()


def K0(H, word, X, T):
    def A(f):
        tot = 0
        for mu, nu in itertools.product(range(4), range(4)):
            if T[mu, nu] == 0:
                continue
            o = {'T': lambda u, mu=mu, nu=nu: T[mu, nu]*u, 'X': X[mu],
                 'C': lambda u, nu=nu: X[nu](H(u)) - H(X[nu](u))}
            u = f
            for s in reversed(word):
                u = o[s](u)
            tot += u
        return tot/2
    return A


def ev(expr, pts):
    fn = sp.lambdify((z1, z2), expr, 'numpy')
    return np.array([complex(fn(*p)) for p in pts])


pts = [(random.uniform(0.3, 2.0)*random.choice((1, -1)), random.uniform(0.3, 2.0)*random.choice((1, -1))) for _ in range(6)]
psi = (z1**2 + z2**2)*sp.exp(-(z1**2 + z2**2)/2 + z1/3 - z2/5)
gfun = z1/(z1**2 + z2**2)
for l in (sp.Rational(37, 100), sp.Rational(5, 2)):
    X, Th, T = ops(l)
    for sgn in (1, -1):
        g2, g3 = sp.Rational(random.randint(-9, 9), 7), sp.Rational(random.randint(-9, 9), 5)
        k = lambda f: -(sgn*X[0](f) + g2*X[2](f) + g3*X[3](f))/l
        H = lambda f: 2*k(f)
        kv = ev(k(psi), pts)
        for wd in ('TCX', 'XTC', 'TXC'):
            rv = tuple(reversed(wd))
            val = ev(-I*(K0(H, tuple(wd), X, T)(psi) + K0(H, rv, X, T)(psi))/2, pts)
            check('l=%s sign %+d pair %s: -iK_0[2k]psi = k psi (max err %.1e)' % (l, sgn, wd, np.max(np.abs(val - kv))),
                  np.max(np.abs(val - kv)) < 1e-9*(1 + np.max(np.abs(kv))))
    # single-word shift on linear h: TXC = (i/2)h - l a0
    a = [sp.Rational(random.randint(1, 9), 4) for _ in range(4)]
    H = lambda f: sum(a[i]*X[i](f) for i in range(4))
    d = ev(K0(H, ('T', 'X', 'C'), X, T)(psi) - I/2*H(psi) + l*a[0]*psi, pts)
    check('l=%s: K_0^{TXC}[h] = (i/2)h - l a0 on linear h (max err %.1e)' % (l, np.max(np.abs(d))), np.max(np.abs(d)) < 1e-9)
    # spread formula on (1/2){g, X0^2} with g = zeta_1/|zeta|^2
    H = lambda f: (gfun*X[0](X[0](f)) + X[0](X[0](gfun*f)))/2
    KA = lambda f: (K0(H, ('T', 'X', 'C'), X, T)(f) + K0(H, ('C', 'X', 'T'), X, T)(f))/2
    KB = lambda f: (K0(H, ('T', 'C', 'X'), X, T)(f) + K0(H, ('X', 'C', 'T'), X, T)(f))/2
    d = ev(KB(psi) - KA(psi) - I*l**2*gfun*psi, pts)
    check('l=%s: pair B - pair A = i l^2 g on (1/2){g,X0^2}, g=zeta_1/|zeta|^2 (max err %.1e)' % (l, np.max(np.abs(d))),
          np.max(np.abs(d)) < 1e-8)
    # negative control: the same difference is not zero
    d0 = ev(KB(psi) - KA(psi), pts)
    check('l=%s: NEG-CTRL pair B - pair A nonzero on (1/2){g,X0^2}' % l, np.max(np.abs(d0)) > 1e-3)
    # S_2 operator: -iK_0[box_w] = box_w for pair B, time on E2
    w = (1, 1, -1, 1)
    box = lambda f: sum(w[i]*X[i](X[i](f)) for i in range(4))
    d = ev((-I)*(K0(box, ('T', 'C', 'X'), X, T)(psi) + K0(box, ('X', 'C', 'T'), X, T)(psi))/2 - box(psi), pts)
    check('l=%s: -iK_0[box_w] psi = box_w psi (time on E2) (max err %.1e)' % (l, np.max(np.abs(d))), np.max(np.abs(d)) < 1e-8)

# domain of Theta^{-1}: entries ~ 1/(l^2|zeta|); psi/|zeta| in L^2 iff psi vanishes suitably at 0
for name, f in (('Gaussian, psi(0)!=0', lambda r: math.exp(-r*r)), ('|zeta|^2 Gaussian', lambda r: r*r*math.exp(-r*r))):
    vals = []
    for eps_ in (1e-2, 1e-4, 1e-6):
        v, _ = integrate.quad(lambda r: 2*math.pi*r*f(r)**2/r**2, eps_, 10, limit=200)
        vals.append(v)
    growth = vals[2] - vals[1]
    print('  %s: int_{eps<|z|<10} |psi|^2/|z|^2 for eps=1e-2,1e-4,1e-6:' % name, ['%.4f' % v for v in vals])
    if name.startswith('Gaussian'):
        check('domain: Gaussian with psi(0)!=0 is NOT in D(Theta^{-1}) (log growth 2pi ln 100 = %.3f, seen %.3f)'
              % (2*math.pi*math.log(100), growth), abs(growth - 2*math.pi*math.log(100)) < 1e-3)
    else:
        check('domain: |zeta|^2 Gaussian IS in D(Theta^{-1}) (converges)', abs(growth) < 1e-6)

# Pfaffian zero set {zeta=0}: joint spectral measure of (X2,X3) is psi -> |psi|^2 d^2 zeta, null at a point
print('SUMMARY: %d PASS, %d FAIL' % (NP[0], NF[0]))
print('ALL PASS' if NF[0] == 0 else 'SOME FAIL')
sys.exit(1 if NF[0] else 0)
