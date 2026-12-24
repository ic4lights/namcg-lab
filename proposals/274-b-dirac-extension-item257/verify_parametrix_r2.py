r"""Proposal 274 r2: backing for the hedged leading-parametrix statement of the orbifold values (C8, review finding R1).
Checks, for the rotation R by theta = 2 pi k/N of the normal plane:
  P1  (1-R)^T(1-R) = 4 sin^2(theta/2) Id, det(1-R) = 4 sin^2(theta/2)                     (symbolic)
  P2  int_{R^2} exp(-|(1-R)y|^2/4s) d^2y/(4 pi s) = 1/det(1-R)                             (symbolic, s>0)
  P3  same integral by quadrature at off-default (theta, s)                                (numeric)
  P4  odd Gaussian moments vanish: int y_i exp(...) = 0, int y_i y_j y_l exp(...) = 0       (symbolic)
  P5  an R-invariant linear form on the plane vanishes for k != 0 mod N  (1-R^T invertible) (exact, N=3..41 odd)
  P6  tr M^k/(4 sin^2(pi k/N)) summed and averaged over k reproduces (n^2-1)/(12n) at n=1/N, N=3: -2/9 (exact)
  T1  tooth: theta = 0 gives det(1-R)=0 (no isolated fixed normal plane; the integral diverges)
  T2  tooth: a scalar lift M = Id gives a different image sum at N=3
Run from the repository root:  python proposals/274-b-dirac-extension-item257/verify_parametrix_r2.py
"""
import sympy as sp
from scipy import integrate
import numpy as np

ok_all = True
def check(name, ok):
    global ok_all
    ok_all &= bool(ok)
    print(('PASS ' if ok else 'FAIL ') + name)

th, s = sp.symbols('theta s', positive=True)
y1, y2 = sp.symbols('y1 y2', real=True)
R = sp.Matrix([[sp.cos(th), -sp.sin(th)], [sp.sin(th), sp.cos(th)]])
A = (sp.eye(2) - R)
Q = sp.simplify(A.T * A)
c = 4 * sp.sin(th / 2) ** 2
check('P1 (1-R)^T(1-R) = 4 sin^2(theta/2) Id and det(1-R) = 4 sin^2(theta/2)',
      sp.simplify(Q - c * sp.eye(2)) == sp.zeros(2) and sp.simplify(A.det() - c) == 0)

cc = sp.symbols('c', positive=True)
gauss = sp.exp(-cc * (y1 ** 2 + y2 ** 2) / (4 * s))
I0 = sp.integrate(gauss, (y1, -sp.oo, sp.oo), (y2, -sp.oo, sp.oo)) / (4 * sp.pi * s)
check('P2 Gaussian integral = 1/c = 1/det(1-R) (c = 4 sin^2(theta/2))', sp.simplify(I0 - 1 / cc) == 0)

okq = True
for (t, sv) in [(2 * np.pi / 3, 0.37), (2 * np.pi * 2 / 5, 1.9), (2 * np.pi / 7, 0.05)]:
    Rn = np.array([[np.cos(t), -np.sin(t)], [np.sin(t), np.cos(t)]])
    An = np.eye(2) - Rn
    f = lambda b, a: np.exp(-np.sum((An @ np.array([a, b])) ** 2) / (4 * sv)) / (4 * np.pi * sv)
    L = 40 * np.sqrt(sv)
    val, _ = integrate.dblquad(f, -L, L, -L, L, epsabs=1e-11)
    okq &= abs(val - 1 / np.linalg.det(An)) < 1e-7
    print('   theta=%.4f s=%.2f  quad %.10f  1/det %.10f' % (t, sv, val, 1 / np.linalg.det(An)))
check('P3 quadrature at off-default (theta, s) equals 1/det(1-R)', okq)

m1 = sp.integrate(y1 * gauss, (y1, -sp.oo, sp.oo), (y2, -sp.oo, sp.oo))
m3 = sp.integrate(y1 ** 2 * y2 * gauss, (y1, -sp.oo, sp.oo), (y2, -sp.oo, sp.oo))
check('P4 odd Gaussian moments vanish (y1, y1^2 y2)', sp.simplify(m1) == 0 and sp.simplify(m3) == 0)

okinv = True
for N in range(3, 42, 2):
    for k in range(1, N):
        Rk = sp.Matrix([[sp.cos(2 * sp.pi * k / N), -sp.sin(2 * sp.pi * k / N)],
                        [sp.sin(2 * sp.pi * k / N), sp.cos(2 * sp.pi * k / N)]])
        okinv &= abs(sp.N((sp.eye(2) - Rk.T).det(), 30)) > 1e-20
check('P5 odd N=3..41, k!=0: 1-R^T invertible, so an R-invariant linear form on the normal plane vanishes', okinv)

N = 3
sig = sp.Matrix([sp.Rational(1, 2), -sp.Rational(1, 2)])
trM = lambda k: sum((-1) ** k * sp.exp(2 * sp.pi * sp.I * sg * k / N) for sg in sig)   # M^k = (-1)^k e^{2 pi i sigma k/N}
img = sp.nsimplify(sp.simplify(sum(trM(k) / (4 * sp.sin(sp.pi * k / N) ** 2) for k in range(1, N)) / N))
n = sp.Rational(1, N)
check('P6 N=3: (1/N) sum_k tr M^k/(4 sin^2(pi k/N)) = -2/9 = (n^2-1)/(12n) at n=1/3', img == -sp.Rational(2, 9)
      and (n ** 2 - 1) / (12 * n) == -sp.Rational(2, 9))

check('T1 tooth: theta=0 gives det(1-R)=0', sp.simplify(A.det().subs(th, 0)) == 0)
img_s = sp.nsimplify(sp.simplify(sum(2 / (4 * sp.sin(sp.pi * k / N) ** 2) for k in range(1, N)) / N))
check('T2 tooth: scalar lift M=Id gives %s != -2/9' % img_s, img_s != -sp.Rational(2, 9))
print('ALL PASS' if ok_all else 'SOME FAIL')
