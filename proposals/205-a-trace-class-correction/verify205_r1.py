#!/usr/bin/env python3
"""Item 205 r1: mathematics behind the trace-class correction of the item-201 paragraph (appH L1780-1785).

Checks (each PASS/FAIL; checks, not proofs):
  A  L_P = 2 ln(|1+q|/|q|) ~ 2 Re(1/q) at infinity (signed; |L_P| ~ 2|Re(1/q)|), odd under q -> -1-q.
  B  integrability: |L_P|^p over annuli [R,2R] scales like R^(2-p): p=1 grows (not L^1), p=3,5 decay (L^1);
     local disks around q=0 (and q=-1 by the involution) give convergent integrals of |L_P|^3, |L_P|^5.
  C  non-integrable: flow multipliers (|.|=1), resolvents (L_P-z)^-1 (z non-real, -> -1/z at infinity),
     indicator of K_> = {Re q > -1/2} (infinite area): annulus integrals grow like R^2.
  D  NOT trace class: no nonzero multiplication operator on L^2(C, d^2q) is compact. Witness: normalized
     indicators e_n of disjoint disks inside {|L_P^3| > eps} are orthonormal, tend weakly to 0, and
     ||M e_n|| >= eps, so M is not compact. Teeth: on an atomic space (l^2) multiplication by a summable
     sequence IS trace class - the obstruction is the non-atomic measure, not the decay.
  E  mass symmetry used at L1782: int_{L>0} L^3 d^2q = - int_{L<0} L^3 d^2q (pushforward symmetric).
"""
import numpy as np
import sympy as sp
from scipy import integrate

RES = []
def check(name, ok, info=''):
    RES.append(bool(ok)); print('%s %s  %s' % ('PASS' if ok else 'FAIL', name, info))

L = lambda x, y: np.log(((1 + x)**2 + y**2) / (x**2 + y**2))   # 2 ln(|1+q|/|q|)

# --- A ---
x, y = sp.symbols('x y', real=True)
Ls = sp.log(((1 + x)**2 + y**2) / (x**2 + y**2))
Ar = ((1 + x)**2 + y**2) / (x**2 + y**2)
check('A.odd', sp.simplify(Ar.subs({x: -1 - x, y: -y}, simultaneous=True) * Ar) == 1, 'arg(-1-q)*arg(q)=1 so L(-1-q) = -L(q)')
t, th = sp.symbols('t theta', positive=True)       # q = e^{i th}/t, t -> 0 is |q| -> infinity
Lt = Ls.subs({x: sp.cos(th) / t, y: sp.sin(th) / t}, simultaneous=True)
lead = sp.simplify(sp.series(Lt, t, 0, 2).removeO())
check('A.asymptotic', sp.simplify(lead - 2 * t * sp.cos(th)) == 0, 'L_P = 2 t cos(th) + O(t^2) = 2Re(1/q)+O(|q|^-2)')
check('A.sign-changes', np.sign(L(50.0, 0.0)) != np.sign(L(-50.0, 0.0)),
      'L(50)=%.4f, L(-50)=%.4f: 2Re(1/q) takes both signs, so |L_P|~2Re(1/q) is mis-signed' % (L(50., 0), L(-50., 0)))

# --- B ---
TH = np.linspace(0, 2 * np.pi, 4001)
def annulus(fun, R, n=4001):
    r = np.linspace(R, 2 * R, n)
    Rg, Tg = np.meshgrid(r, TH, indexing='ij')
    v = fun(Rg * np.cos(Tg), Rg * np.sin(Tg)) * Rg
    return np.trapezoid(np.trapezoid(v, TH, axis=1), r)
for p, grow in [(1, True), (3, False), (5, False)]:
    a = [annulus(lambda u, w: np.abs(L(u, w))**p, R) for R in (10., 20., 40., 80.)]
    ratios = [a[i + 1] / a[i] for i in range(3)]
    expect = 2.0**(2 - p)
    ok = all(abs(rr - expect) / expect < 0.05 for rr in ratios)
    check('B.annulus-|L|^%d' % p, ok and ((ratios[0] > 1) == grow),
          'ratios %s, expected %.3f (%s)' % (['%.4f' % rr for rr in ratios], expect, 'diverges' if grow else 'converges'))
def disk0(p, rho, R0=0.25, n=6001):
    s = np.linspace(np.log(rho), np.log(R0), n); r = np.exp(s)
    Rg, Tg = np.meshgrid(r, TH, indexing='ij')
    v = np.abs(L(Rg * np.cos(Tg), Rg * np.sin(Tg)))**p * Rg * Rg   # r dr = r^2 ds
    return np.trapezoid(np.trapezoid(v, TH, axis=1), s)
for p in (3, 5):
    d = [disk0(p, rho) for rho in (1e-3, 1e-6, 1e-12)]
    check('B.disk0-|L|^%d' % p, abs(d[2] - d[1]) < 1e-6 * d[2] and abs(d[1] - d[0]) < 1e-2 * d[2],
          'int over rho<|q|<1/4: %s (converges as rho->0)' % ['%.6f' % v for v in d])
gx, gy = np.meshgrid(np.linspace(-4, 4, 1601), np.linspace(-4, 4, 1601))
mid = (np.hypot(gx, gy) > .25) & (np.hypot(gx + 1, gy) > .25)
check('B.middle-bounded', np.isfinite(np.abs(L(gx[mid], gy[mid])).max()),
      'max |L_P| on the middle region = %.3f (bounded, bounded region)' % np.abs(L(gx[mid], gy[mid])).max())

# --- C ---
z = 0.7 + 0.9j
for name, fun in [('flow-multiplier t=1.3', lambda u, w: np.abs(np.exp(1.3j * L(u, w)))),
                  ('resolvent z=0.7+0.9i', lambda u, w: np.abs(1 / (L(u, w) - z))),
                  ('indicator K_>', lambda u, w: (u > -0.5).astype(float))]:
    a = [annulus(fun, R) for R in (10., 20., 40.)]
    rat = [a[1] / a[0], a[2] / a[1]]
    check('C.not-L1 ' + name, all(abs(rr - 4) < 0.1 for rr in rat), 'annulus ratios %s ~ 4 (area growth)' % ['%.3f' % rr for rr in rat])

# --- D --- non-compactness witness for M = multiplication by L_P^3 (and teeth)
eps = 0.5
# disjoint disks centred on y=0 inside the strip 0.12 < x < 0.24, where |L_P| >= 2 ln(1.24/0.24) > 3
rad = lambda n: 0.04 * 2.0**(-n)
cx = lambda n: 0.2 - 0.08 * (1 - 2.0**(-n))          # centres in (0.12, 0.2]; gap 0.06*2^-n > radii sum 0.05*2^-n
def disk_stats(n, m=401):
    r0, c = rad(n), cx(n)
    u = np.linspace(-r0, r0, m); U, W = np.meshgrid(u, u); ins = U**2 + W**2 <= r0**2
    dA = (u[1] - u[0])**2; area = ins.sum() * dA
    e = ins / np.sqrt(area)                                 # normalized indicator
    Mn2 = np.sum((np.abs(L(c + U, W))**3 * e)**2) * dA       # ||M e_n||^2
    g = np.exp(-((c + U)**2 + W**2))                         # fixed test vector
    return np.sqrt(Mn2), abs(np.sum(g * e) * dA), np.abs(L(c + U[ins], W[ins])).min()
st = [disk_stats(n) for n in range(0, 12, 2)]
check('D.disjoint', all(abs(cx(a)-cx(b)) > rad(a)+rad(b) for a in range(0,12,2) for b in range(0,12,2) if a<b),
      'disks pairwise disjoint (orthonormal e_n)')
check('D.norm-bounded-below', all(s[0] >= eps for s in st), '||M e_n|| = %s >= eps=%.1f' % (['%.1f' % s[0] for s in st], eps))
check('D.weak-to-zero', st[-1][1] < 0.05 * st[0][1] and all(st[i+1][1] < st[i][1] for i in range(len(st)-1)),
      '|<g,e_n>| = %s -> 0' % ['%.2e' % s[1] for s in st])
# teeth: on the atomic space l^2(N) multiplication by a summable sequence is trace class (trace norm = l^1 norm)
a = np.array([(-1)**k / (k + 1)**3 for k in range(2000)])
check('D.teeth-atomic', abs(np.abs(np.linalg.svd(np.diag(a[:400]), compute_uv=False)).sum() - np.abs(a[:400]).sum()) < 1e-9,
      'diag(a) on l^2: trace norm = sum|a_k| finite; the obstruction on K is the non-atomic d^2q, not the decay')

# --- E --- mass symmetry for f = L^3 (the integrable odd function of L1782)
def half_mass(sign, Rmax=400.0, n=6001):
    s = np.linspace(np.log(1e-9), np.log(Rmax), n); r = np.exp(s)
    tot = 0.0
    for cen in (0.0, -1.0):   # polar charts about 0 and -1, cut at the bisector Re q = -1/2
        Rg, Tg = np.meshgrid(r, TH, indexing='ij'); X = cen + Rg * np.cos(Tg); Y = Rg * np.sin(Tg)
        own = (X > -0.5) if cen == 0.0 else (X < -0.5)
        Lv = L(X, Y); v = np.where(own & (sign * Lv > 0), Lv**3, 0.0) * Rg * Rg
        tot += np.trapezoid(np.trapezoid(v, TH, axis=1), s)
    return tot
mp, mm = half_mass(+1), half_mass(-1)
check('E.mass-symmetry', abs(mp + mm) < 1e-6 * abs(mp), 'm_> = %.6f, m_< = %.6f' % (mp, mm))
print('verify205_r1: %d PASS / %d FAIL  -> %s' % (sum(RES), len(RES) - sum(RES), 'VERIFY PASS' if all(RES) else 'VERIFY FAIL'))
