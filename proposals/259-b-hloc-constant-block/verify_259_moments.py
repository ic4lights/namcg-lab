"""Item 259 - cone moments, kink functional, closed forms (exact formulas checked numerically).

Model: flat cone C_n of total angle 2 pi n (real n > 1/2; integer n = the n-sheeted cover of the plane),
Friedrichs Laplacian, heat kernel K_n, plane kernel K_0 = 1/(4 pi s).  Relative diagonal (Sommerfeld form)
   K_n - K_0 = -(1/(4 pi^2 n s)) int_0^inf exp(-z (1+cosh t)) h_n(t,0) dt ,  z = r^2/(2s),
   h_n(t,psi) = 1/2 [ sin((pi+psi)/n)/(cosh(t/n)-cos((pi+psi)/n)) + (psi -> -psi) ]   (off-diagonal: psi = chi-chi').
Moments at s = 1:  m_p(n) = int_{C_n} r^p (K_n - K_0) dA
   = -(Gamma(1+p/2)/(4 pi)) int_0^inf h_n(t,0) cosh(t/2)^(-2-p) dt.
Checks:
  A  m_0(n) = (1/12)(1/n - n)                      (flat-cone coefficient), n in a range incl. non-integer
  B  Sommerfeld diagonal == Bessel series (1/(4 pi n)) e^{-z} sum_l I_{|l|/n}(z) - 1/(4 pi)
  C  closed forms n=2: m_1 = -1/(6 sqrt pi), m_{-1} = -1/(2 sqrt pi)
  D  gradient tensor T^{ij} = [d_i d'_j (K_n - K_0)]_{x'=x} = P delta + Q (xx/r^2 - delta/2):
       Sommerfeld T_rr, T_chichi == Bessel series; int r (T_rr+T_cc) = (m_{-1}-m_1)/2 ;
       q := int r (T_rr - T_cc) dA = (3/2) m_1   (isospectrality under x -> x + eps y|y|/2 yhat)
  E  n-derivatives at n = 1: m_p'(1) = -(Gamma(1+p/2)/4) int_0^inf cosh^{-4-p}:
       m_0'(1) = -1/6, m_1'(1) = -3 pi^{3/2}/128, m_{-1}'(1) = -pi^{3/2}/16
  F  4D kink functional (Gaussian normal gauge, frozen at a point of dD) in geometric data and its
     entropy coefficient (sympy), small-ball reduction.
  CTRL: wrong claims must FAIL (q = m_1; m_0 with cos(pi/n) sign flipped; T from wrong derivative).
Run: python verify_259_moments.py [--nlist 0.6,0.75,1.25,1.5,2,2.5,3,4,5,7]
"""
import sys, argparse
import numpy as np
from scipy.integrate import quad
from scipy.special import gamma, ive, iv
import sympy as sp

ap = argparse.ArgumentParser(); ap.add_argument('--nlist', default='0.6,0.75,1.25,1.5,2,2.5,3,4,5,7')
args = ap.parse_args(); NL = [float(v) for v in args.nlist.split(',')]
res = {}
TMAX = 150.0   # integrands are below 1e-30 beyond t = 150 for n <= 7
import warnings; warnings.filterwarnings('ignore')

def h(t, n, psi=0.0, sgn=1.0):
    a = (np.pi + psi)/n; b = (np.pi - psi)/n
    ch = np.cosh(t/n)
    return 0.5*(np.sin(a)/(ch - sgn*np.cos(a)) + np.sin(b)/(ch - sgn*np.cos(b)))

def m(p, n, sgn=1.0):
    f = lambda t: h(t, n, 0.0, sgn)*np.cosh(t/2)**(-2-p)
    return -(gamma(1+p/2)/(4*np.pi))*quad(f, 0, TMAX, limit=500, epsabs=1e-13, epsrel=1e-12)[0]

# A
errA = max(abs(m(0, n) - (1/12)*(1/n - n)) for n in NL)
print(f"A  max_n |m_0(n) - (1/12)(1/n-n)| over n={NL}: {errA:.2e}"); res['A'] = errA < 1e-9

# B  diagonal vs Bessel series (s = 1)
def Krel_somm(r, n):
    z = r*r/2
    f = lambda t: np.exp(-z*(1+np.cosh(t)))*h(t, n)
    return -(1/(4*np.pi**2*n))*quad(f, 0, TMAX, limit=500, epsabs=1e-15)[0]
def Krel_bessel(r, n, L=3000):
    z = r*r/2; l = np.arange(-L, L+1)
    return (1/(4*np.pi*n))*np.sum(ive(np.abs(l)/n, z)) - 1/(4*np.pi)
errB = max(abs(Krel_somm(r, n) - Krel_bessel(r, n)) for r in (0.3, 1.0, 2.0, 3.5) for n in (1.5, 2, 3, 4.5))
print(f"B  max |Sommerfeld - Bessel| diagonal: {errB:.2e}"); res['B'] = errB < 1e-10

# C
c1 = abs(m(1, 2) + 1/(6*np.sqrt(np.pi))); cm1 = abs(m(-1, 2) + 1/(2*np.sqrt(np.pi)))
print(f"C  n=2: m_1+1/(6 sqrt pi)={c1:.2e}, m_-1+1/(2 sqrt pi)={cm1:.2e}"); res['C'] = max(c1, cm1) < 1e-10

# D  gradient tensor
def hpp(t, n, eps=1e-4):
    return (h(t, n, eps) - 2*h(t, n, 0.0) + h(t, n, -eps))/eps**2
def T_somm(r, n):
    def frr(t):
        c = np.cosh(t); return (-c/2 + (r*r/4)*(1+c)**2)*np.exp(-r*r*(1+c)/2)*h(t, n)
    def fcc(t):
        c = np.cosh(t); return np.exp(-r*r*(1+c)/2)*hpp(t, n)
    Trr = -(1/(4*np.pi**2*n))*quad(frr, 0, TMAX, limit=500, epsabs=1e-15)[0]
    Tcc = (1/(4*np.pi**2*n*r*r))*quad(fcc, 0, TMAX, limit=500, epsabs=1e-15)[0]
    return Trr, Tcc
def T_bessel(r, n, L=3000):
    z = r*r/2; l = np.arange(-L, L+1); nu = np.abs(l)/n
    I = iv(nu, z); I1 = 0.5*(iv(nu-1, z) + iv(nu+1, z))
    I2 = I*(1 + nu**2/z**2) - I1/z
    pref = np.exp(-r*r/2)/(4*np.pi*n)
    Trr = pref*np.sum((r*r/4)*(I - 2*I1 + I2) + 0.5*I1) - 1/(8*np.pi)
    Tcc = pref*np.sum((l/n)**2*I)/r**2 - 1/(8*np.pi)
    return Trr, Tcc
errD1 = 0.0
for r in (0.5, 1.0, 2.0):
    for n in (1.5, 2, 3):
        a = T_somm(r, n); b = T_bessel(r, n); errD1 = max(errD1, abs(a[0]-b[0]), abs(a[1]-b[1]))
print(f"D1 max |Sommerfeld - Bessel| for T_rr, T_cc: {errD1:.2e}"); res['D1'] = errD1 < 1e-7
def moments_T(n):
    # int r (T_rr +- T_cc) dA = 2 pi n int r^2 T dr, done analytically in r
    def g(t, which):
        c = np.cosh(t); a = (1+c)/2
        I2 = np.sqrt(np.pi)/(4*a**1.5); I4 = 3*np.sqrt(np.pi)/(8*a**2.5); I0 = np.sqrt(np.pi)/(2*np.sqrt(a))
        rr = -(1/(4*np.pi**2*n))*h(t, n)*(-c/2*I2 + (1+c)**2/4*I4)
        cc = (1/(4*np.pi**2*n))*hpp(t, n)*I0
        return rr + which*cc
    Sp = 2*np.pi*n*quad(lambda t: g(t, +1), 0, TMAX, limit=500, epsabs=1e-14)[0]
    Sm = 2*np.pi*n*quad(lambda t: g(t, -1), 0, TMAX, limit=500, epsabs=1e-14)[0]
    return Sp, Sm
errP = errQ = 0.0; ctrlQ = []; allfinite = True
for n in NL:
    Sp, Sm = moments_T(n)
    allfinite &= bool(np.isfinite(Sp) and np.isfinite(Sm))
    errP = max(errP, abs(Sp - 0.5*(m(-1, n) - m(1, n))))
    errQ = max(errQ, abs(Sm - 1.5*m(1, n)))
    ctrlQ.append(abs(Sm - m(1, n)))
print('D0 all moments finite:', allfinite); res['D0'] = allfinite
print(f"D2 max |int r(T_rr+T_cc) - (m_-1 - m_1)/2| = {errP:.2e}"); res['D2'] = errP < 1e-6
print(f"D3 max |q - (3/2) m_1| = {errQ:.2e}  (diffeomorphism identity)"); res['D3'] = errQ < 1e-6
print(f"CTRL-Q  min |q - m_1| = {min(ctrlQ):.3e} (must be > 1e-3: FIRED if so)"); res['CTRL-Q'] = all(np.isfinite(ctrlQ)) and min(ctrlQ) > 1e-3
cA = [abs(m(0, n, sgn=-1.0) - (1/12)*(1/n - n)) for n in (1.5, 3, 4)]  # n=2 excluded: cos(pi/2)=0 makes the sign flip vacuous
ctrlA = min(cA) if all(np.isfinite(cA)) else -1.0
print(f"CTRL-A  wrong-sign kernel: min |m_0 - c(n)| = {ctrlA:.3e} (FIRED if > 1e-3)"); res['CTRL-A'] = ctrlA > 1e-3

# E  derivatives at n = 1
def dm(p, hh=1e-4):
    return (m(p, 1+hh) - m(p, 1-hh))/(2*hh)
ex = {0: -1/6, 1: -3*np.pi**1.5/128, -1: -np.pi**1.5/16}
errE = max(abs(dm(p) - ex[p]) for p in ex)
for p in ex: print(f"E  m_{p}'(1): numeric {dm(p):.10f}  closed form {ex[p]:.10f}")
res['E'] = errE < 1e-6
print("E  integer values:", {n: (round(m(1, n), 8), round(m(-1, n), 8)) for n in (2, 3, 4)})

# F  4D kink functional in geometric data (sympy)
y = sp.symbols('y', real=True)
al, Byy, Bww, Btr, m1, mm1 = sp.symbols('alpha B_yy B_ww trB_t m1 mm1')
# per unit area of dD, times 4 pi s^{1/2}: dC = (m1/pi)(alpha - trB_t) - (mm1-m1)/(2pi)(Byy+Bww) - (q/(3pi))(Byy-Bww), q=3m1/2
F = (m1/sp.pi)*(al - Btr) - (mm1 - m1)/(2*sp.pi)*(Byy + Bww) - (sp.Rational(3, 2)*m1/(3*sp.pi))*(Byy - Bww)
# diffeomorphism x -> x + eps y|y|/2 yhat : alpha=1, Byy=-1, Bww=1, trB_t=2 -> must vanish
F_diff = sp.simplify(F.subs({al: 1, Byy: -1, Bww: 1, Btr: 2}))
print("F1 kink functional on the isospectral diffeomorphism:", F_diff); res['F1'] = (F_diff == 0)
# geometric data: doubled g_ij = delta + 2|y| k_ij (i,j tangent to Pi: w and two tangent a), g_yy = 1, rho = 1+kap_rho|y|
kww, ktt, krho = sp.symbols('k_ww trk_t kappa_rho')
# A = rho g^{-1}: kink of A^{yy} = kap_rho, A^{ww} = kap_rho - 2 k_ww, tangential trace kap_rho*2 - 2 trk_t ; a = rho
Fg = sp.expand(F.subs({al: krho, Byy: krho, Bww: krho - 2*kww, Btr: 2*krho - 2*ktt}))
ksig = sp.symbols('kappa_sigma')   # sigma = ln(rho/sqrt g): kappa_sigma = kappa_rho - (k_ww + trk_t)
Fs = sp.expand(Fg.subs(krho, ksig + kww + ktt))
print("F2 dC*4pi*s^{1/2} =", sp.collect(Fs, [ksig, ktt, kww]))
# entropy: S_Lambda = -C'(1) Lambda,  C(n) = (1/4pi) int Fs ; m1'(1), mm1'(1)
d1, dm1 = sp.Rational(-3, 128)*sp.pi**sp.Rational(3, 2), -sp.pi**sp.Rational(3, 2)/16
Sdens = sp.simplify(-(Fs.subs({m1: d1, mm1: dm1}))/(4*sp.pi))
print("F3 S_Lambda / Lambda per unit area of dD =", sp.collect(sp.expand(Sdens), [ksig, ktt, kww]))
# small ball radius l about p in Pi: int k_ww = (4 pi l^2/3) trk, int trk_t = (8 pi l^2/3) trk, int kappa = 4 pi l^2 kappa
trk, l = sp.symbols('trk ell', positive=True)
ball = sp.expand(4*sp.pi*l**2*Sdens.subs({ksig: ksig, ktt: sp.Rational(2, 3)*trk, kww: sp.Rational(1, 3)*trk}))
print("F4 small ball: S_Lambda/Lambda =", sp.collect(ball, [ksig, trk]), "+ O(l^4)")
res['F4'] = sp.simplify(ball.coeff(trk)) != 0 and sp.simplify(ball.coeff(ksig)) != 0
# check sum of n-derivative of m_0 gives AREA/(48 pi): -(1/2)c'(1)/(4pi)*... -> 1/(48 pi)
res['F5'] = abs(-(-1/6)/(4*np.pi)/2 - 1/(48*np.pi)) < 1e-15
print("F5 LUV^2 normalisation -(1/2) m_0'(1)/(4 pi) = 1/(48 pi):", res['F5'])

print()
for k, v in res.items(): print(("PASS " if v else "FAIL ") + k)
print("ALL", "PASS" if all(res.values()) else "FAIL")
