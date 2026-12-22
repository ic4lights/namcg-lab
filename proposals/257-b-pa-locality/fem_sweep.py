"""Item 257: off-default parameters for fem_cone.py.
  (a) n = 3: V1 - F1 -> 0 like O(s); prediction (1/12)(1/3-3) = -2/9 for the flat value.
  (b) kink strength: T1(kappa) - F0 is linear in kappa at first order
      (ratio kappa=1 / kappa=0.5 close to 2) and keeps the sqrt(s) scaling.
  (c) a second smooth asymmetric family (different rho, G) at n = 2.
Run: python fem_sweep.py   (about 1-2 minutes)
"""
import numpy as np
src = open(__file__.replace('fem_sweep.py', 'fem_cone.py'), encoding='utf-8').read()
ns = {}
exec(src[:src.index('svals = np.array')], ns)
C_of = ns['C_of']
I2 = np.eye(2)
sv = np.array([0.004, 0.016])
ok = True
G0 = np.array([[1.7, 0.6], [0.6, 0.8]]); r0 = 2.3
Gv = lambda x, y: G0 + np.array([[0.9*x - 0.4*y + 0.5*x*y, 0.3*x + 0.7*y], [0.3*x + 0.7*y, -0.5*x + 0.8*y + 0.6*x*x]])
rv = lambda x, y: r0*np.exp(0.8*x - 0.5*y + 0.6*x*y + 0.3*x*x)
# (a) n = 3
f1 = C_of(lambda x, y: r0*G0, lambda x, y: r0, sv, n=3)
v1 = C_of(lambda x, y: rv(x, y)*Gv(x, y), rv, sv, n=3)
d = v1 - f1
print("n=3 frozen C:", np.round(f1, 5), "(lattice-shifted; flat value -2/9 =", round(-2/9, 5), ")")
print("n=3 V1-F1:", np.round(d, 5), " /s:", np.round(d/sv, 3))
c = abs(d[0]) < 0.01 and abs(d[1]/d[0]) > 2.5; ok &= c
print(("PASS" if c else "FAIL"), "n=3 smooth asymmetric difference is O(s)")
# (b) kink linearity
f0 = C_of(lambda x, y: I2, lambda x, y: 1.0, sv)
t05 = C_of(lambda x, y: (1 + 0.5*abs(y))*I2, lambda x, y: 1.0, sv) - f0
t10 = C_of(lambda x, y: (1 + 1.0*abs(y))*I2, lambda x, y: 1.0, sv) - f0
print("kink kappa=0.5:", np.round(t05, 5), " kappa=1:", np.round(t10, 5), " ratio:", np.round(t10/t05, 3))
c = np.all(abs(t10/t05 - 2) < 0.15) and 1.5 < t10[1]/t10[0] < 2.6; ok &= c
print(("PASS" if c else "FAIL"), "kink term linear in kappa and ~ sqrt(s)")
# (c) second smooth family
G1 = np.array([[0.6, -0.2], [-0.2, 1.3]]); r1 = 0.7
Gw = lambda x, y: G1 + np.array([[0.4*y + 0.3*x*x, -0.5*x], [-0.5*x, 0.6*x - 0.2*y*y]])
rw = lambda x, y: r1*(1 + 0.7*x + 0.9*y*y + 0.4*x*y)
f = C_of(lambda x, y: r1*G1, lambda x, y: r1, sv)
w = C_of(lambda x, y: rw(x, y)*Gw(x, y), rw, sv)
d = w - f
print("family 2 W-frozen:", np.round(d, 5), " /s:", np.round(d/sv, 3))
c = abs(d[0]) < 0.01 and abs(d[1]/d[0]) > 2.5; ok &= c
print(("PASS" if c else "FAIL"), "family 2 smooth asymmetric difference is O(s)")
print("ALL", "PASS" if ok else "FAIL")
