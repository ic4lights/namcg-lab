"""Item 260 - frozen-model moments for the first-order (Duhamel / quadratic-form) variation of the relative heat
trace on the n-sheeted cover of R^4 branched along a surface, and the bookkeeping of its s^{-1} coefficient.

Frozen model at y in Sigma: cone C_n (angle 2 pi n, Friedrichs) x R^2 (tangent plane), Euclidean.
Relative diagonal densities per unit tangential area (relative = cover minus n x base):
   R(s;u)        = r_c(s;u)/(4 pi s)                      (r_c: 2D cone relative diagonal)
   D_ab(s;u)     = delta_ab/(2s) * r_c(s;u)/(4 pi s)      (tangential derivatives d_a d'_b of the heat kernel)
   D_mu nu(s;u)  = d_mu d'_nu (cone relative kernel)|diag /(4 pi s),  D_mu a = 0.
Claims checked here:
 (M0) int r_c d^2u = m_0(n) = (1/12)(1/n - n), independent of s.
 (M1) q_n := s * int D^{cone}_{mu mu} d^2u = 0 (sum over the two normal directions), for every n, every s.
      [identity: int sum_k e^{-s lam}|grad phi_k|^2 = sum lam e^{-s lam} = -d_s int r_c = 0]
 (M2) individual pieces D_rr and D_chichi/r^2 are separately nonzero (so M1 is a cancellation, not 0 = 0).
 (B)  sympy bookkeeping: delta T = -s int[(h^{ij} + w G^{ij}) D_ij + w d_s R + tr E R], h^{ij} = -g_ij, w = tr g / 2,
      gives the s^{-1} coefficient m_0 * (1/2 tr_par g)/(4 pi) for every symmetric g (normal block drops) iff q = 0;
      and the E term is -m_0 trE/(4 pi) at s^0 (the integrated display at the cover heat-trace sentence).
Controls: CTRL-Q (inject q != 0 -> area coefficient wrong, must FIRE); CTRL-M (use D_rr alone -> M1 fails, must FIRE).
Run: python verify_260_moments.py [--nlist 2,3,1.5,0.55,5 --slist 1,0.37]
"""
import argparse
import numpy as np
from scipy.special import ive
from scipy.integrate import quad
import sympy as sp

ap = argparse.ArgumentParser()
ap.add_argument('--nlist', default='2,3,1.5,0.55,5')
ap.add_argument('--slist', default='1,0.37')
o = ap.parse_args()
nlist = [float(x) for x in o.nlist.split(',')]
slist = [float(x) for x in o.slist.split(',')]


def dive(nu, z):
    return 0.5*(ive(nu-1, z) + ive(nu+1, z))


def d2ive(nu, z):
    return 0.25*(ive(nu-2, z) + 2*ive(nu, z) + ive(nu+2, z))


def dens(z, n, s):
    """relative densities at radius r with z = r^2/(2s); returns (R, Drr, Dchi) times (2 pi n) r dr/dz = 2 pi n s,
    i.e. integrands in z of the relative integrals over the cover minus n x base."""
    a = 1/(2*s)
    K = int(n*(3*np.sqrt(z)+40)) + 10
    k = np.arange(-K, K+1)
    nu = np.abs(k)/n
    I0 = ive(nu, z); I1 = dive(nu, z); I2 = d2ive(nu, z)
    pref_n = a/(2*np.pi*n)
    Rn = pref_n*I0.sum()
    Drr = pref_n*(a*z*I0 - 2*a*z*I1 + a*I1 + a*z*I2).sum()
    Dch = pref_n*((nu**2)*(a/z)*I0).sum()
    R1 = 1/(4*np.pi*s)
    Dflat_rr = 1/(4*np.pi*s)/(2*s)
    Dflat_ch = 1/(4*np.pi*s)/(2*s)
    w = 2*np.pi*n*s
    return w*(Rn - R1), w*(Drr - Dflat_rr), w*(Dch - Dflat_ch)


def integ(n, s, comp):
    p = n if n > 1 else 1.0
    f = lambda t: dens(t**p, n, s)[comp]*p*t**(p-1)
    tmax = 60.0**(1/p)
    val, err = quad(f, 0, tmax, limit=800, epsabs=1e-12, epsrel=1e-10)
    return val


ok = True
print('n      s      int r_c      m_0(n)       |diff|     s*int D_mumu   s*int D_rr    s*int D_chichi')
for n in nlist:
    m0 = (1/12)*(1/n - n)
    for s in slist:
        R = integ(n, s, 0); Drr = integ(n, s, 1); Dch = integ(n, s, 2)
        q = s*(Drr + Dch)
        print(f'{n:<6} {s:<6} {R:+.9f} {m0:+.9f} {abs(R-m0):.1e}   {q:+.2e}      {s*Drr:+.6f}     {s*Dch:+.6f}')
        if abs(R - m0) > 1e-6: ok = False; print('FAIL M0')
        if abs(q) > 1e-6: ok = False; print('FAIL M1')
        if abs(s*Drr) < 1e-3 and abs(n-1) > 0.1: ok = False; print('FAIL M2 (pieces vanish individually)')
        # CTRL-M: D_rr alone is not zero -> the M1 test has teeth
        if abs(s*Drr) > 1e-6:
            print(f'   CTRL-M FIRED (s*int D_rr = {s*Drr:+.6f} != 0)')
        else:
            ok = False; print('   CTRL-M DEAD')

# (B) sympy bookkeeping of the s^{-1} coefficient
s, m0, q, E = sp.symbols('s m0 q E')
g = sp.Matrix(4, 4, lambda i, j: sp.Symbol(f'g{min(i,j)}{max(i,j)}'))   # indices 0,1 normal; 2,3 tangential
h = -g
w = g.trace()/2
# integrated frozen densities (per unit tangential area), with int r_c = m0, s * int D_mu mu = q (isotropic in the
# normal plane by rotation symmetry of the cone: int D_mu nu = delta_mu nu q/(2 s) /(4 pi s)), int D_mu a = 0
intR = m0/(4*sp.pi*s)
intD = sp.zeros(4, 4)
for i in (0, 1): intD[i, i] = q/(2*s)/(4*sp.pi*s)
for i in (2, 3): intD[i, i] = m0/(2*s)/(4*sp.pi*s)
int_dsR = sp.diff(intR, s)
dT = -s*(sum((h[i, j] + w*(1 if i == j else 0))*intD[i, j] for i in range(4) for j in range(4)) + w*int_dsR + E*intR)
dT = sp.expand(dT)
trpar = g[2, 2] + g[3, 3]
target = m0*(trpar/2)/(4*sp.pi*s) - m0*E/(4*sp.pi)
res_q0 = sp.simplify(dT.subs(q, 0) - target)
print('\n(B) delta T(q=0) - [m0 (tr_par g/2)/(4 pi s) - m0 E/(4 pi)] =', res_q0)
if res_q0 != 0: ok = False; print('FAIL B')
coef_normal = [sp.simplify(sp.diff(dT.subs(q, 0), g[i, j])) for i in (0, 1) for j in (0, 1)]
print('    d(delta T)/d g_normal at q=0:', coef_normal)
if any(c != 0 for c in coef_normal): ok = False; print('FAIL B normal block')
coef_mixed = [sp.simplify(sp.diff(dT, g[i, j])) for i in (0, 1) for j in (2, 3)]
print('    d(delta T)/d g_mixed:', coef_mixed)
if any(c != 0 for c in coef_mixed): ok = False
# CTRL-Q: with q != 0 the area coefficient is wrong
res_q = sp.simplify(dT.subs(q, sp.Rational(1, 7)) - target)
if res_q != 0: print('    CTRL-Q FIRED (q=1/7 gives residual', sp.factor(res_q), ')')
else: ok = False; print('    CTRL-Q DEAD')
print('\nALL PASS' if ok else '\nSOME FAIL')
