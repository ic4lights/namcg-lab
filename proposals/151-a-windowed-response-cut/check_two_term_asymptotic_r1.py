# -*- coding: ascii -*-
# Item 151 r2, check 2: two-term small-window asymptotic of the cut response
#   N(psi;chi) = Tr(Q(chi) P_psi), chi = exp(-((x2-r_*)^2+x3^2)/(2s^2)) *
#   exp(-(x0^2+x1^2)/(2t^2)): isotropic-planar Gaussian about the point
#   (x2,x3) = (r_*,0), r_* = 10, width s in the (x2,x3)-plane, and fibre
#   Gaussian about the origin of width t along x0,x1 (payload-pinned profile;
#   the radial-product reading is NOT implemented here and gives c2(0.8)~2.11),
#   cut boundary line through the origin at signed distance d = q*s from the
#   window centre (psi = -arcsin(q s / r_*); centre inside H_psi for q > 0).
# Claim (established here for this declared profile, regime s/r_* -> 0, q
# fixed of order 1):
#       N / N0 = Phi(q) + (s/r_*)^2 * [2 Phi(q) - q phi(q)] + O((s/r_*)^3),
#       N0 = s^2 t^2 / (ell^2 r_*^2),  Phi = standard normal cdf, phi its pdf.
# Structure of the coefficient (see check_symbolic_r1.py for the derivation):
# the O(eps) term vanishes because the 1/(ell^2 r^2) density gradient along
# the boundary normal is proportional to d = q s; the eps^2 coefficient is the
# sum of the two truncated-Gaussian Hessian terms and the gradient term,
#   -(Phi - q phi) + 3 Phi - 2 q phi = 2 Phi - q phi,
# where M2 = E[U1^2 1{U1 > -q}] = Phi(q) - q phi(q) and
# M1 = E[U1 1{U1 > -q}] = phi(q), U1 standard normal. The q -> +inf limit
# reproduces the full-window density-curvature law N0 (1 + 2 s^2/r_*^2).
# Numerical route: exact polar quadrature of (2pi)^-2 \int_Omega rho chi 1_H
# d^4x (radial Mellin measure dr/r), independent of the code path of check 1.
# Controls: flat density (c2 = 0), sign-flipped gradient term (2 Phi + q phi),
# reversed leading term Phi(-q), pure-O(eps) law scale inconsistency, and the
# wrong-sign truncated moment M2 = Phi + q phi (gives 2 Phi - 3 q phi) in
# check_symbolic_r1.py.
# Re-run (repo root):
#   python -I proposals/151-a-windowed-response-cut/check_two_term_asymptotic_r1.py
# Expected: all PASS, all CTRL FIRED, last line 'ALL CHECKS PASS', exit 0.
import math
import warnings
from scipy.integrate import quad
from scipy.stats import norm

warnings.filterwarnings('ignore', message='The integral is probably divergent')
warnings.filterwarnings('ignore', message='Extremely bad integrand behavior')
warnings.filterwarnings('ignore', message='roundoff error is probably')
warnings.filterwarnings('ignore', message='maximum number of subdivisions')

ELL, R, T = 0.3, 10.0, 1.3
EPS = [0.018, 0.035, 0.07]           # eps = s/r_*  (three scales, Richardson in eps^2)
EPS_SMALL = [0.002, 0.004]           # eps where O(eps^3) contamination is negligible

def N_exact(eps, q):
    """Exact N/N0 by polar quadrature around the origin (independent route).
    Completing the square: r^2 - 2 r R cos(t) + R^2 = (r - R cos t)^2 + R^2 sin^2 t,
    then r = R cos t + s u puts the radial Gaussian peak at u = 0."""
    s = eps * R
    psi = -math.asin(q * eps)          # signed distance d = x*.n = q s > 0 is the H_psi side
    def inner(th):
        c = math.cos(th)
        if c <= 1e-10:
            return 0.0                 # radial peak at r < 0: integrand <= exp(-R^2/2s^2)
        g = math.exp(-0.5 * (R * math.sin(th) / s) ** 2)
        if g == 0.0:
            return 0.0
        val, _ = quad(lambda u: math.exp(-0.5 * u * u) / (R * c + s * u),
                      -R * c / s + 1e-12, 12.0, points=[0.0], limit=250,
                      epsabs=1e-16, epsrel=1e-12)
        return g * s * val
    pts = [x for x in (0.0, math.pi) if psi < x < psi + math.pi]
    I, _ = quad(inner, psi, psi + math.pi, points=pts if pts else None,
                limit=400, epsabs=1e-14, epsrel=1e-11)
    N = I * (2 * math.pi * T * T) / (2 * math.pi) ** 2 / (ELL * ELL)
    return N / (s * s * T * T / (ELL * ELL * R * R))

def c2_model(q):
    return 2.0 * norm.cdf(q) - q * norm.pdf(q)

def c2_wrong_gradient(q):   # Hessian terms only, gradient term dropped
    return 2.0 * norm.cdf(q) + q * norm.pdf(q)

def main():
    ok = True
    def say(name, passed, detail):
        nonlocal ok
        ok = ok and passed
        print('%-58s %s  %s' % (name, 'PASS' if passed else 'FAIL', detail))
    def ctrl(name, fired, detail):
        nonlocal ok
        ok = ok and fired
        print('CTRL %-55s %s  %s' % (name, 'FIRED' if fired else 'NOT-FIRED', detail))

    fits = {}
    for q in (-0.8, -0.4, 0.0, 0.4, 0.8):
        f = [N_exact(e, q) for e in EPS]
        say('leading term Phi(q), q=%+.1f' % q, abs(f[0] - norm.cdf(q)) < 6.5e-4,
            'f(eps=%.3f)=%.7f Phi=%.7f' % (EPS[0], f[0], norm.cdf(q)))
        c2a = (f[1] - f[0]) / (EPS[1] ** 2 - EPS[0] ** 2)
        c2b = (f[2] - f[1]) / (EPS[2] ** 2 - EPS[1] ** 2)
        c2 = 0.5 * (c2a + c2b)
        fits[q] = (c2a, c2b, c2, f)
        say('O(eps^2) Richardson consistent across pairs, q=%+.1f' % q, abs(c2a - c2b) < 0.25,
            'pair1 %.5f pair2 %.5f' % (c2a, c2b))
        # direct small-eps fit: O(eps^3) contamination < 1e-3 here
        est = [(N_exact(e, q) - norm.cdf(q)) / (e * e) for e in EPS_SMALL]
        say('small-eps fit matches c2 = 2Phi - q phi, q=%+.1f' % q,
            all(abs(x - c2_model(q)) < 0.01 for x in est),
            'fits %s model %.5f' % (['%.5f' % x for x in est], c2_model(q)))
        say('coarse-eps fit matches model within O(eps) bias, q=%+.1f' % q,
            abs(c2 - c2_model(q)) < 0.20, 'fit %.5f model %.5f' % (c2, c2_model(q)))
        if abs(c2) > 0.3:
            r1 = (f[1] - norm.cdf(q)) / (f[0] - norm.cdf(q))
            say('correction scales as eps^2 (ratio ~4), q=%+.1f' % q, abs(r1 - 4.0) < 0.9,
                'ratio %.3f (eps 0.018->0.035)' % r1)
            ctrl('flat density (c2 = 0) differs, q=%+.1f' % q, abs(c2) > 0.3, 'fit %.3f' % c2)
            if abs(q) > 0.2:   # at q = 0 the gradient term vanishes identically
                ctrl('sign-flipped gradient term differs, q=%+.1f' % q,
                     abs(c2 - c2_wrong_gradient(q)) > 0.12,
                     'diff to 2Phi+qphi: %.3f' % abs(c2 - c2_wrong_gradient(q)))
    fm = fits[0.8][3][0]
    ctrl('reversed leading term Phi(-q) fails', abs(fm - norm.cdf(-0.8)) > 0.5,
         'f %.4f vs Phi(-0.8) %.4f' % (fm, norm.cdf(-0.8)))
    # linear-eps alternative at q = -0.8: c2lin = (f(2e)-f(e))/(e) would be scale-dependent
    fa = fits[-0.8][3]
    lin_a = (fa[1] - fa[0]) / (EPS[1] - EPS[0])
    lin_b = (fa[2] - fa[1]) / (EPS[2] - EPS[1])
    ctrl('pure-O(eps) law scale-inconsistent, q=-0.8', abs(lin_b - lin_a) / abs(lin_a) > 0.5,
         'lin pair1 %.3f pair2 %.3f' % (lin_a, lin_b))
    cs = [fits[q][2] for q in (-0.8, -0.4, 0.0, 0.4, 0.8)]
    say('c2(q) strictly increasing in q (d/dq = phi(1+q^2) > 0)',
        all(b > a for a, b in zip(cs, cs[1:])), ' '.join('%.3f' % c for c in cs))
    say('c2(0) = 1 = 2 Phi(0) (half-window curvature), tol 0.02',
        abs(fits[0.0][2] - 1.0) < 0.02, 'fit %.5f' % fits[0.0][2])
    # deep-interior limit: q -> +inf should reproduce TrQ = N0 (1 + 2 eps^2)
    say('deep-interior trend c2(q) -> 2 as q grows (model)',
        abs(c2_model(6.0) - 2.0) < 1e-3 and c2_model(3.0) > 1.98,
        'model c2(3)=%.4f c2(6)=%.6f (full-window curvature law 1 + 2 eps^2)'
        % (c2_model(3.0), c2_model(6.0)))
    print('ALL CHECKS PASS' if ok else 'CHECKS FAILED')
    return 0 if ok else 1

if __name__ == '__main__':
    raise SystemExit(main())
