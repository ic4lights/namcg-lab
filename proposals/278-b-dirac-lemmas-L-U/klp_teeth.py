r"""Proposal 278 r1, scale invariance of the extension (run from repo root):
    python proposals/278-b-dirac-lemmas-L-U/klp_teeth.py
Upper component of the critical channel (Bessel order a, 0<a<1/2).  Domain condition f ~ c_+ r^a + c_- r^{-a}:
  homogeneous (dilation invariant): c_- = 0 (componentwise regular) or c_+ = 0 (less singular);
  mixed: c_-/c_+ = theta L^{2a} (a length L).  Generalised eigenfunction A J_a + B J_{-a}, B/A = beta(k) =
  theta (kL/2)^{2a} Gamma(1-a)/Gamma(1+a); phase shift relative to J_a:
  delta(k) = phi - arctan(((1-beta)/(1+beta)) tan phi), phi = a pi/2, so delta: 0 (k->0) -> a pi (k->inf).
Birman-Krein: Tr(e^{-tH_mixed} - e^{-tH_reg}) = (1/pi) int_0^inf delta'(k) e^{-tk^2} dk  (theta > 0: no bound state).
Checks: K1 t -> 0 limit equals a, the less-singular-minus-regular value (1/2) int E_a dz = a of normal_model.py.
        K2 homogeneous condition: s-independent (exactly a or 0);
        K2-tooth mixed condition: the relative trace depends on t/L^2 and a - Tr ~ c t^{a} (non-integer power).
"""
import numpy as np
from scipy import integrate, special as sp

ok = True
def check(name, cond, msg=''):
    global ok
    ok = ok and bool(cond)
    print(('PASS ' if cond else 'FAIL ') + name + (' ' + msg if msg else ''))

def tr_mixed(t, a, theta=1.0, L=1.0):
    phi = a * np.pi / 2
    def delta(k):
        beta = theta * (k * L / 2) ** (2 * a) * sp.gamma(1 - a) / sp.gamma(1 + a)
        return phi - np.arctan((1 - beta) / (1 + beta) * np.tan(phi))
    # integrate by parts: (1/pi) int delta' e^{-tk^2} = (1/pi) int delta(k) 2tk e^{-tk^2} dk   (delta(0)=0)
    g = lambda k: delta(k) * 2 * t * k * np.exp(-t * k * k)
    kmax = 40 / np.sqrt(t)
    pts = [0] + list(np.geomspace(1e-8, kmax, 40))
    return sum(integrate.quad(g, lo, hi, limit=200)[0] for lo, hi in zip(pts[:-1], pts[1:])) / np.pi

for a in (0.2, 1 / 3, 0.45):
    v = tr_mixed(1e-12, a)
    check('K1 a=%.3f mixed condition, t->0: Tr = %.6f -> a' % (a, v), abs(v - a) < 2e-2 * a + 1e-3)
    E = lambda z: float(sp.ive(-a, z) - sp.ive(a, z))
    hom = 0.5 * integrate.quad(E, 0, np.inf, limit=400)[0]
    check('K2 a=%.3f homogeneous less singular minus regular = %.8f = a, for every t (dilations)' % (a, hom),
          abs(hom - a) < 1e-7)
a = 1 / 3
ts = np.array([1e-6, 1e-4, 1e-2, 1, 1e2])
vals = np.array([tr_mixed(t, a) for t in ts])
print('    mixed (theta=1, L=1), a=1/3: t =', ' '.join('%.0e' % t for t in ts))
print('                                Tr =', ' '.join('%.5f' % v for v in vals))
check('K2-tooth mixed condition: relative trace varies with t (no scale invariance)', vals.max() - vals.min() > 0.2)
slope = np.polyfit(np.log(ts[:3]), np.log(a - vals[:3]), 1)[0]
check('K2-tooth a - Tr ~ t^{a} at small t: fitted exponent %.4f vs a = %.4f' % (slope, a), abs(slope - a) < 0.03)
print('ALL PASS' if ok else 'SOME FAIL')
