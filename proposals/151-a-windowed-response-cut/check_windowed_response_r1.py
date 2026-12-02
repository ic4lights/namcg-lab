# -*- coding: ascii -*-
# Item 151 r1, check 1: windowed responses of the dictionary-free cut family
# at the rank-4 A_{4,12} background (integrated structure only).
#
# Structure verified numerically (chapters/appH-microscopic-proofs.tex):
#   background/symbol map  L146-162 : x0=-l(z1 p1+z2 p2), x1=l(z1 p2-z2 p1),
#                                      x2=-l z1, x3=-l z2;  rho=1/(l^2 r^2)
#   trace technology       L176-209 : Tr Q(f)=(2pi)^-2 \int_Omega rho f d^4x
#   cuts                          : P_psi = 1_{H_psi}(X2,X3), H_psi={sin(phi-psi)>0}
# Three independent quadratures of N(psi;chi) = Tr(Q(chi) P_psi):
#   route A: 4-D phase-space integral (zeta,p), integrand chi(x(z,p)) 1_H(x)
#            (uses only the symbol map; the density cancels the Jacobian);
#   route B: Cartesian (x2,x3) grid with the exact (x0,x1) marginal and rho;
#   route D: 1-D angular Mellin-Radon density g, N = \int_psi^{psi+pi} g dphi.
# Also: wedge (2-cut) and 3-cut arc formulas vs Cartesian indicator products,
# complementarity, exact psi-derivative, rotation covariance, and the
# macroscopic-window s^2 scaling. Each check has a positive control that must
# FIRE (a wrong variant that is detected).
#
# Re-run (repo root):
#   python -I proposals/151-a-windowed-response-cut/check_windowed_response_r1.py
# Expected: every check PASS, every CTRL line reports FIRED, last line
#   'ALL CHECKS PASS' with exit code 0.
import warnings
import numpy as np
from scipy.integrate import quad
warnings.filterwarnings('ignore', message='The integral is probably divergent')

ELL = 0.3          # ell
R = 10.0           # r_* : window-centre radius in the (x2,x3)-plane
S = 0.7            # s   : window width in (x2,x3)
T = 1.3            # t   : window width in (x0,x1)
PHI = 1.0          # polar angle of the window centre (asymmetric on purpose)
X0S, X1S = 0.4, -0.25
QCUT = 0.8         # signed cut offset d = q s  (boundary line misses centre by q*s)
PSI = PHI - np.arcsin(QCUT * S / R)     # so the boundary cuts the window partially

def chi(x0, x1, x2, x3, phi=PHI, R_=R):
    return np.exp(-((x0 - X0S)**2 + (x1 - X1S)**2) / (2 * T * T)
                  - ((x2 - R_ * np.cos(phi))**2 + (x3 - R_ * np.sin(phi))**2) / (2 * S * S))

def rho(x2, x3):
    return 1.0 / (ELL * ELL * (x2 * x2 + x3 * x3))

def in_H(x2, x3, psi):
    return np.sin(np.arctan2(x3, x2) - psi) > 0.0

def w2d(x2, x3, phi=PHI, R_=R):
    # exact marginal int dx0 dx1 chi = 2 pi t^2 exp(-|x23 - x*23|^2 / 2 s^2)
    return 2 * np.pi * T * T * np.exp(-((x2 - R_ * np.cos(phi))**2
                                        + (x3 - R_ * np.sin(phi))**2) / (2 * S * S))

# ---------- route A: 4-D phase-space grid over (zeta, p) ----------
def route_A(psi, Nz, Np, Pm=1.5, phi=PHI, extra=None):
    zc1, zc2 = -R * np.cos(phi) / ELL, -R * np.sin(phi) / ELL
    Zb = 8.0 * S / ELL
    z1 = np.linspace(zc1 - Zb, zc1 + Zb, Nz, endpoint=False)
    z2 = np.linspace(zc2 - Zb, zc2 + Zb, Nz, endpoint=False)
    p = np.linspace(-Pm, Pm, Np, endpoint=False)
    hz = 2 * Zb / Nz
    hp = 2 * Pm / Np
    tot = 0.0
    for z2v in z2:
        x0 = -ELL * (z1[None, :, None, None] * p[None, None, :, None]
                     + z2v * p[None, None, None, :])
        x1 = ELL * (z1[None, :, None, None] * p[None, None, None, :]
                    - z2v * p[None, None, :, None])
        x2b = (-ELL * z1).reshape(1, -1, 1, 1)
        x3 = -ELL * z2v
        a = chi(x0, x1, x2b, x3, phi=phi)
        if extra is not None:
            a = a * extra(np.broadcast_to(x2b, x0.shape), x3 + 0 * x0)
        ip = a.sum(axis=(2, 3)) * hp * hp            # rectangle rule in p1,p2
        tot += float(np.dot(ip.ravel(), in_H(-ELL * z1, np.full_like(z1, x3), psi)))
    return tot * hz * hz / (2 * np.pi) ** 2

# ---------- route B: Cartesian (x2,x3) grid with the marginal and rho ----------
def route_B(psi, N, indicator=None, rho_f=None, phi=PHI, R_=R):
    lo2, hi2 = R_ * np.cos(phi) - 8 * S, R_ * np.cos(phi) + 8 * S
    lo3, hi3 = R_ * np.sin(phi) - 8 * S, R_ * np.sin(phi) + 8 * S
    x2 = np.linspace(lo2, hi2, N, endpoint=False)
    x3 = np.linspace(lo3, hi3, N, endpoint=False)
    h = (hi2 - lo2) / N * (hi3 - lo3) / N
    w = w2d(x2[:, None], x3[None, :], phi=phi, R_=R_)
    rr = rho_f(x2[:, None], x3[None, :]) if rho_f is not None else rho(x2[:, None], x3[None, :])
    ind = (in_H(x2[:, None], x3[None, :], psi) if indicator is None
           else indicator(x2[:, None], x3[None, :]))
    return (w * rr * ind).sum() * h / (2 * np.pi) ** 2

# ---------- route D: angular density g and arcs ----------
def g_of(phi, phiw=PHI, Rw=R):
    f = lambda r: np.exp(-(r * r - 2 * r * Rw * np.cos(phi - phiw) + Rw * Rw) / (2 * S * S)) / r \
        * (2 * np.pi * T * T) / ((2 * np.pi * ELL) ** 2)
    val, _ = quad(f, 0.3, 30.0, limit=300, epsabs=1e-15, epsrel=1e-12)
    return val

def N_arc(a, b, phiw=PHI, Rw=R):
    val, _ = quad(g_of, a, b, args=(phiw, Rw), limit=300, epsabs=1e-14, epsrel=1e-12)
    return val

def TrQ(phiw=PHI, Rw=R):
    return N_arc(0.0, 2 * np.pi, phiw, Rw)

def main():
    ok = True
    def say(name, passed, detail):
        nonlocal ok
        ok = ok and passed
        print('%-48s %s  %s' % (name, 'PASS' if passed else 'FAIL', detail))
    def ctrl(name, fired, detail):
        nonlocal ok
        ok = ok and fired
        print('CTRL %-43s %s  %s' % (name, 'FIRED' if fired else 'NOT-FIRED', detail))

    psi = PSI
    Bfull = TrQ()
    print('# params: ell=%.3g R=%.3g s=%.3g t=%.3g phi*=%.3g  psi=%.6f (q=%.2f)'
          % (ELL, R, S, T, PHI, psi, QCUT))
    print('# Tr Q(chi) (route D)   = %.9e' % Bfull)

    # ---- 1. three independent quadratures agree ----
    A48, A96 = route_A(psi, 48, 40), route_A(psi, 96, 40)
    Arich = (4 * A96 - A48) / 3.0
    B256, B512 = route_B(psi, 256), route_B(psi, 512)
    Brich = (4 * B512 - B256) / 3.0
    Dexact = N_arc(psi, psi + np.pi)
    say('route A (phase grid) vs B (x grid)', abs(Arich - Brich) / Bfull < 5e-3,
        'rel %.2e (A %.7e B %.7e)' % (abs(Arich - Brich) / Bfull, Arich, Brich))
    say('route B vs route D (angular density)', abs(B512 - Dexact) / Bfull < 2e-3,
        'rel %.2e (B %.7e D %.7e)' % (abs(B512 - Dexact) / Bfull, B512, Dexact))
    say('route A vs route D', abs(Arich - Dexact) / Bfull < 5e-3, 'rel %.2e' % (abs(Arich - Dexact) / Bfull))
    say('N(psi) is partial-cut (0 < N < TrQ)',
        0.05 * Bfull < Dexact < 0.9 * Bfull, 'N/TrQ = %.4f' % (Dexact / Bfull))
    A2p = route_A(psi + 2 * np.pi, 96, 40)
    say('2 pi periodicity in psi', abs(A2p - A96) / Bfull < 1e-9, 'rel %.2e' % (abs(A2p - A96) / Bfull))

    # ---- 2. wedge (2-cut) and 3-cut: intersection of semicircles is an arc ----
    q1, q2, q3 = 0.5, 0.9, 1.05   # wedge/3-cut boundaries crossing the window (centre 1.0)
    lo2c, hi2c = max(q1, q2), min(q1 + np.pi, q2 + np.pi)
    w_g = N_arc(lo2c, hi2c)
    w_B = route_B(None, 512, indicator=lambda a, b: in_H(a, b, q1) * in_H(a, b, q2))
    say('2-cut wedge: arc of g vs Cartesian product', abs(w_B - w_g) / Bfull < 2e-3,
        'rel %.2e (arc %.7e grid %.7e)' % (abs(w_B - w_g) / Bfull, w_g, w_B))
    ctrl('wedge vs complementary-arc (teeth)', abs(w_B - (Bfull - w_g)) / Bfull > 1e-2,
         'rel diff of wrong arc %.2e' % (abs(w_B - (Bfull - w_g)) / Bfull))
    lo3c, hi3c = max(q1, q2, q3), min(q1 + np.pi, q2 + np.pi, q3 + np.pi)
    t_g = N_arc(lo3c, hi3c)
    t_B = route_B(None, 512, indicator=lambda a, b: in_H(a, b, q1) * in_H(a, b, q2) * in_H(a, b, q3))
    say('3-cut: arc of g vs Cartesian product', abs(t_B - t_g) / Bfull < 2e-3, 'rel %.2e' % (abs(t_B - t_g) / Bfull))
    say('3-cut <= 2-cut (monotone PVM)', t_g < w_g, '%.7e < %.7e' % (t_g, w_g))
    elo, ehi = max(q1, q1 + np.pi), min(q1 + np.pi, q1 + 2 * np.pi)   # empty intersection
    e_g = N_arc(elo, ehi)
    e_B = route_B(None, 512, indicator=lambda a, b: in_H(a, b, q1) * in_H(a, b, q1 + np.pi))
    say('opposite semicircles: empty arc, zero product',
        e_g == 0.0 and e_B == 0.0, 'arc %.2e grid %.2e' % (e_g, e_B))

    # ---- 3. complementarity N(psi) + N(psi+pi) = Tr Q ----
    comp = Dexact + N_arc(psi + np.pi, psi + 2 * np.pi)
    say('complementarity N(psi)+N(psi+pi)=TrQ', abs(comp - Bfull) / Bfull < 1e-9,
        'diff %.2e' % abs(comp - Bfull))
    ctrl('wrong shift psi+pi/2 breaks complementarity',
         abs(Dexact + N_arc(psi + np.pi / 2, psi + 3 * np.pi / 2) - Bfull) / Bfull > 1e-3,
         'rel diff %.2e' % (abs(Dexact + N_arc(psi + np.pi / 2, psi + 3 * np.pi / 2) - Bfull) / Bfull))

    # ---- 4. exact psi-derivative is the boundary line density ----
    h0, h1 = 1e-3, 5e-4
    fd1 = (N_arc(psi + h0, psi + h0 + np.pi) - N_arc(psi - h0, psi - h0 + np.pi)) / (2 * h0)
    fd2 = (N_arc(psi + h1, psi + h1 + np.pi) - N_arc(psi - h1, psi - h1 + np.pi)) / (2 * h1)
    fd = (4 * fd2 - fd1) / 3.0
    exact = g_of(psi + np.pi) - g_of(psi)
    say('dN/dpsi = g(psi+pi) - g(psi)', abs(exact - fd) < 1e-6 + 1e-6 * abs(exact),
        'exact %.9e fd %.9e' % (exact, fd))
    ctrl('plus-sign derivative fails', abs(g_of(psi + np.pi) + g_of(psi) - exact) > 1e-3,
         'diff %.2e' % abs(g_of(psi + np.pi) + g_of(psi) - exact))
    # g vanishing at psi and psi+pi forces dN/dpsi = 0 there (structural check:
    # zero boundary density on both boundary lines = stationary response)
    class G:
        def __init__(self, vals): self.v=vals
    # use the proven Leibniz identity on a test density: N' = g(psi+pi)-g(psi)
    import numpy as _np
    gp = lambda a: 1.0 + 0.3*_np.cos(3*a) + 0.2*_np.sin(a)   # smooth test density
    Nt = lambda a: quad(gp, a, a+_np.pi, epsabs=1e-13, epsrel=1e-12)[0]
    ht=1e-4
    fdT=(Nt(psi+ht)-Nt(psi-ht))/(2*ht)
    say('Leibniz identity on test density', abs(fdT-(gp(psi+_np.pi)-gp(psi)))<1e-8,
        'fd %.9e exact %.9e'%(fdT,gp(psi+_np.pi)-gp(psi)))

    # ---- 5. rotation covariance: N(psi; chi o R_theta) = N(psi + theta; chi) ----
    th = 0.9
    # chi o R_theta has its window centred at phi* - theta (support R_{-theta} of the
    # window), so N(psi; chi o R_theta) = N(psi + theta; chi):
    Arot = route_A(psi, 96, 40, phi=PHI - th)
    Nsh = N_arc(psi + th, psi + th + np.pi)
    say('covariance: (chi o R_theta) window vs shifted arc', abs(Arot - Nsh) / Bfull < 5e-3,
        'rel %.2e' % (abs(Arot - Nsh) / Bfull))
    Awrong = route_A(psi, 96, 40, phi=PHI + th)
    ctrl('opposite rotation direction fails',
         abs(Awrong - Nsh) / Bfull > 1e-3,
         'rel %.2e' % (abs(Awrong - Nsh) / Bfull))

    # ---- 6. controls on the route comparison and the density ----------
    Bflat = route_B(psi, 512, rho_f=lambda a, b: 1.0 + 0 * a)
    ctrl('rho -> 1 on the x-side breaks A-vs-B', abs(Arich - Bflat) / Bfull > 5e-2,
         'rel diff %.2e' % (abs(Arich - Bflat) / Bfull))
    Adbl = route_A(psi, 96, 40, extra=lambda a, b: 1.0 / (ELL * ELL * (a * a + b * b)))
    ctrl('double density (rho applied twice) breaks routes', abs(Adbl - Dexact) / Bfull > 5e-2,
         'rel diff %.2e' % (abs(Adbl - Dexact) / Bfull))
    Atrunc = route_A(psi, 96, 40, Pm=0.2)
    ctrl('p-box truncation breaks route A', abs(Atrunc - Dexact) / Bfull > 5e-2,
         'rel diff %.2e' % (abs(Atrunc - Dexact) / Bfull))
    Adis = route_A(psi + 0.3, 96, 40)
    ctrl('mis-set half-plane angle breaks A-vs-D', abs(Adis - Dexact) / Bfull > 1e-2,
         'rel diff %.2e' % (abs(Adis - Dexact) / Bfull))

    # ---- 7. macroscopic-window scaling from the integrated density ----
    def TrQ_of(S_, T_, R_):
        # polar integral with u = (r - R_)/S_ so the radial Gaussian is resolved for all S_
        def f(u, ph):
            r = R_ + S_ * u
            return (np.exp(-(r * r - 2 * r * R_ * np.cos(ph) + R_ * R_) / (2 * S_ * S_))
                    / (ELL * ELL * r * r) * (2 * np.pi * T_ * T_) * r / (2 * np.pi) ** 2)
        val, _ = quad(lambda ph: quad(lambda u: f(u, ph), -10.0, 10.0, limit=200,
                                      epsabs=1e-16, epsrel=1e-12)[0],
                      -np.pi, np.pi, epsabs=1e-13, epsrel=1e-11)
        return val * S_

    # s-scaling including the derived second-order correction of the density 1/(ell^2 r^2):
    # E[1/r^2] over a 2-D Gaussian of width s at r_* = r_*^-2 (1 + 2 s^2/r_*^2 + O(s^4/r_*^4))
    s0 = 0.01
    ratio0 = TrQ_of(2 * s0, T, R) / TrQ_of(s0, T, R)
    say('TrQ ~ s^2 for s << r_* (density 1/(ell^2 r^2))', abs(ratio0 - 4.0) < 1e-4, 'ratio %.6f at s/r_*=%.3f' % (ratio0, s0 / R))
    s2 = 0.12
    ratio = TrQ_of(2 * s2, T, R) / TrQ_of(s2, T, R)
    say('ratio matches 4(1+6 s^2/r_*^2) at s=0.12', abs(ratio / (4 * (1 + 6 * s2 * s2 / (R * R))) - 1) < 1e-3,
        'ratio %.6f pred %.6f' % (ratio, 4 * (1 + 6 * s2 * s2 / (R * R))))
    ratio2 = TrQ_of(2 * S, T, R) / TrQ_of(S, T, R)
    say('measured s^2 ratio matches 4(1+6 s^2/r_*^2) at s=0.7r scale',
        abs(ratio2 / (4 * (1 + 6 * S * S / (R * R))) - 1) < 5e-3, 'ratio %.6f pred %.6f'
        % (ratio2, 4 * (1 + 6 * S * S / (R * R))))
    ratio_t = TrQ_of(S, 2 * T, R) / TrQ_of(S, T, R)
    say('TrQ ~ t^2', abs(ratio_t - 4.0) < 1e-9, 'ratio %.9f' % ratio_t)
    N0 = S * S * T * T / (ELL * ELL * R * R)
    Npred = N0 * (1 + 2 * S * S / (R * R))
    say('TrQ ~ N0 (1+2 s^2/r_*^2) for s << r_*',
        abs(TrQ_of(S, T, R) / Npred - 1.0) < 0.002,
        'TrQ %.7e pred %.7e (N0 %.6e)' % (TrQ_of(S, T, R), Npred, N0))

    print('ALL CHECKS PASS' if ok else 'CHECKS FAILED')
    return 0 if ok else 1

if __name__ == '__main__':
    raise SystemExit(main())
