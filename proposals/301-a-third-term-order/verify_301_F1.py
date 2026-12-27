#!/usr/bin/env python3
"""Package 301 r2, check S8 (review 301-r1 finding F1).  Run from the repository root:
    python proposals/301-a-third-term-order/verify_301_F1.py            (default set)
    python proposals/301-a-third-term-order/verify_301_F1.py --offdef   (off-default set)
Statement: Y_0 = 2 s a b^T is a multiplication, so it lies in the class of item 214 (iii); the 214 (iii) test function
(lambda supported in a ball B of diameter below 2|b|) evaluated on B - b has Y_0 d lambda = 0 but Y d lambda != 0,
where Y v = s a (b . A_b v), A_b v(y) = int_{-1}^{1} v(y+tb) dt.  Hence (1-eps Y_0)(1+eps Y) d lambda - d lambda
= eps (Y-Y_0) d lambda is O(eps), not O(eps |b|^3), at that scale.
Precision: d lambda vanishes on (B-b) minus B.  That set contains a neighbourhood of the centre c-b of B-b whenever
diam B < 2|b|, and is all of B-b when diam B < |b|.  For |b| < diam B < 2|b| the sets B-b and B overlap and d lambda
is not zero on all of B-b (checked below as R2).
Y d lambda is computed by quadrature of the segment average (not by the FTC shortcut), and compared with
s a (lambda(y+b) - lambda(y-b)).  Teeth: diameter above 2|b| gives Y_0 d lambda != 0 at c-b; a smooth lambda at scale
L >> |b| gives |(Y-Y_0) d lambda| / |Y_0 d lambda| ~ |b|^2/L^2 (the O(|b|^3) regime), so the order-1 ratio at
scale < 2|b| is a property of the scale, not of the code."""
import sys
import numpy as np
from scipy.integrate import quad

OFF = '--offdef' in sys.argv
ok = True


def check(name, cond, info=''):
    global ok
    ok &= bool(cond)
    print('%-66s %s %s' % (name, 'PASS' if cond else 'FAIL', info))


rng = np.random.default_rng(3018 if not OFF else 93018)
# theta0 in the constant-block form (blocks x^1x^2 and x^3x^4), q with q_1 = 0 (so b_2 = 0), b = theta0 q / 2
t1, t2 = rng.uniform(0.5, 1.5, 2)
th = np.array([[0, t1, 0, 0], [-t1, 0, 0, 0], [0, 0, 0, t2], [0, 0, -t2, 0]])
q = rng.uniform(-1, 1, 4); q[0] = 0.0
a = rng.uniform(-1, 1, 4)
b0 = th @ q / 2
check('S8 setup q.b = 0, b_2 = 0', abs(q @ b0) < 1e-14 and abs(b0[1]) < 1e-14, '(|b| = %.4f)' % np.linalg.norm(b0))


def bump(c, rho):
    def lam(y):
        u = 1 - np.sum((y - c) ** 2) / rho ** 2
        return u ** 3 if u > 0 else 0.0

    def grad(y):
        u = 1 - np.sum((y - c) ** 2) / rho ** 2
        return 3 * u ** 2 * (-2 * (y - c) / rho ** 2) if u > 0 else np.zeros(4)
    return lam, grad


def Y_dlam(y, b, lam, grad, c, rho):
    """Y d lambda (y) = s(y) a (b . int_{-1}^{1} d lambda(y+tb) dt), segment average by quadrature."""
    s = np.sin(q @ y)
    # breakpoints where the segment enters/leaves the support sphere
    A = b @ b; B = 2 * b @ (y - c); C = (y - c) @ (y - c) - rho ** 2
    pts = []
    disc = B * B - 4 * A * C
    if disc > 0:
        pts = [x for x in ((-B - np.sqrt(disc)) / (2 * A), (-B + np.sqrt(disc)) / (2 * A)) if -1 < x < 1]
    val = quad(lambda tt: b @ grad(y + tt * b), -1, 1, points=pts or None, epsabs=1e-13, epsrel=1e-12, limit=200)[0]
    return s * a * val, s * a * (lam(y + b) - lam(y - b))


def Y0_dlam(y, b, grad):
    return 2 * np.sin(q @ y) * a * (b @ grad(y))


scales = (1.0, 0.5, 0.25) if not OFF else (0.8, 0.31, 0.07)
fracs = (0.45, 0.9) if not OFF else (0.3, 0.97)   # diameter / (2|b|) = rho / |b|: below |b| and in (|b|, 2|b|)
c0 = rng.uniform(-1, 1, 4)
vals = []
for sc in scales:
    b = sc * b0; nb = np.linalg.norm(b)
    for fr in fracs:
        rho = fr * nb                      # diameter 2 rho < 2|b|
        lam, grad = bump(c0, rho)
        y0 = c0 - b                        # centre of B - b; |y0 - c| = |b| > rho, so y0 lies outside B
        Yq, Yftc = Y_dlam(y0, b, lam, grad, c0, rho)
        Y0v = Y0_dlam(y0, b, grad)
        s0 = np.sin(q @ y0)
        check('S8 |b|x%.2f diam/2|b|=%.2f: Y_0 d lam = 0 at centre of B-b' % (sc, fr), np.max(np.abs(Y0v)) == 0.0)
        check('S8 |b|x%.2f diam/2|b|=%.2f: Y d lam = s a lam(c) != 0 (quadrature)' % (sc, fr),
              np.max(np.abs(Yq - s0 * a)) < 1e-9 and np.max(np.abs(Yq - Yftc)) < 1e-9 and np.max(np.abs(Yq)) > 1e-3,
              '(|Y d lam| = %.6f)' % np.linalg.norm(Yq))
        vals.append(np.linalg.norm(Yq) / abs(s0))
        # sample (B-b) minus B: d lambda = 0 there; and on all of B-b when diam < |b|
        zs = c0 + rho * rng.uniform(-1, 1, (4000, 4)); zs = zs[np.sum((zs - c0) ** 2, 1) < rho ** 2]
        ys = zs - b
        outside = [yy for yy in ys if np.sum((yy - c0) ** 2) >= rho ** 2]
        g_out = max((np.max(np.abs(grad(yy))) for yy in outside), default=0.0)
        g_all = max(np.max(np.abs(grad(yy))) for yy in ys)
        check('S8 |b|x%.2f diam/2|b|=%.2f: d lam = 0 on (B-b) minus B (%d pts)' % (sc, fr, len(outside)),
              len(outside) > 0 and g_out == 0.0)
        if fr < 0.5:
            check('S8 |b|x%.2f diam < |b|: d lam = 0 on all of B-b' % sc, g_all == 0.0 and len(outside) == len(ys))
        else:
            check('S8 |b|x%.2f |b| < diam < 2|b|: R2 B-b meets B, d lam != 0 there' % sc, g_all > 0)
# not O(|b|^3): with lambda(c) normalised to 1, eps(Y - Y_0) d lam at c-b is s a, independent of |b|
check('S8 (Y-Y_0) d lam at c-b does not scale with |b| (lambda(c)=1)', max(vals) - min(vals) < 1e-9,
      '(|a| = %.6f, values %s)' % (np.linalg.norm(a), ', '.join('%.6f' % v for v in vals[:3])))
# tooth 1: diameter above 2|b| puts c-b inside B, Y_0 d lam != 0 there
b = b0; rho = (1.3 if not OFF else 1.7) * np.linalg.norm(b)
lam, grad = bump(c0, rho)
check('S8 tooth: diam > 2|b| gives Y_0 d lam != 0 at c-b', np.max(np.abs(Y0_dlam(c0 - b, b, grad))) > 1e-3)
# tooth 2: smooth lambda at scale L >> |b|: relative size of (Y-Y_0) d lam is O(|b|^2/L^2)
L = 3.0; yt = c0 + np.array([0.4, -0.3, 0.5, 0.2]) * L / 3
lam, grad = bump(c0, L)
rat = []
for sc in (0.04, 0.02):
    b = sc * b0
    Yq, _ = Y_dlam(yt, b, lam, grad, c0, L)
    Y0v = Y0_dlam(yt, b, grad)
    rat.append(np.linalg.norm(Yq - Y0v) / np.linalg.norm(Y0v))
check('S8 tooth: smooth scale L >> |b| gives relative (Y-Y_0) ~ |b|^2', rat[0] < 1e-3 and 3.5 < rat[0] / rat[1] < 4.5,
      '(%.3e, %.3e, ratio %.3f)' % (rat[0], rat[1], rat[0] / rat[1]))
print('ALL PASS' if ok else 'SOME FAIL')
