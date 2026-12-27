#!/usr/bin/env python3
"""Package 299 r2, tier G: location of the singular set of kappa (the f0 = 0 chord-midpoint lines).

Run from the repository root (writes nothing; capture stdout to verify_299_g.out):
    python proposals/299-a-tangency-HT/verify_299_g.py

On a transverse line (orthogonal to b) with v = U - 1/2, f0 = b_hat.dW at v = 0 vanishes iff u+ = u- = 1/2, i.e. iff
both endpoints z -+ b/2 lie on dR = {omega = 1/2}: z is the midpoint of a chord of dR parallel to b of length |b|.
Claims checked:
  G1  ellipse x^2/a^2 + y^2/c^2 < 1, b along x: the f0 = 0 point found from omega (Newton on u+ = u- = 1/2, with an
      anisotropic profile) lies at depth exactly c(1 - sqrt(1 - |b|^2/4a^2)) below the tangency point (0, c), i.e.
      c|b|^2/8a^2 + O(|b|^4).
  G2  oblique b on a rotated ellipse: normal depth = |b|^2/(8 rho) (1 + O(|b|^2)), rho the radius of curvature at T;
      the distance to the tangency point is that depth over n.p_hat (midpoints lie on the conjugate diameter).
  G3  3-D ellipsoid, b along x: the f0 = 0 set is a curve whose distance to the tangency curve is |b|^2 k_n/8 with k_n
      the normal curvature along b at the nearest point of T; max relative deviation -> 0 like |b|^2.
  G4  on the transverse line through the f0 = 0 point no pair crosses dR within a distance of order |b| of it.
  Teeth: T1 a tent (Lipschitz) boundary gives depth k|b|/2, slope 1 -> the O(|b|^2) check FAILS (must fire);
         T2 a wrong coefficient c|b|^2/4a^2 -> the coefficient check FAILS (must fire).
"""
import numpy as np
from scipy import optimize

NFAIL = [0]


def check(name, ok, info=''):
    print(('PASS ' if ok else 'FAIL ') + name + ('  ' + info if info else ''))
    if not ok:
        NFAIL[0] += 1


def tooth(name, fired, info=''):
    print(('CTRL-FIRED ' if fired else 'CTRL-DEAD ') + name + ('  ' + info if info else ''))
    if not fired:
        NFAIL[0] += 1


def slope(bs, ds):
    return np.polyfit(np.log(bs), np.log(ds), 1)[0]


def make_omega(A, sig=0.3, eta=0.35):
    """omega = 1/2 + 1/2 tanh((1 - Q) g / sig), g > 0 anisotropic: level set {omega = 1/2} = {Q = 1} exactly."""
    def om(X):
        X = np.asarray(X, float)
        Q = X @ A @ X
        g = 1.0 + eta * np.tanh(X[0] - 0.4 * X[-1])
        return 0.5 + 0.5 * np.tanh((1.0 - Q) * g / sig)
    return om


def f0_point(om, b, guess, fix=None):
    """Solve om(z + b/2) = om(z - b/2) = 1/2 for z (2-D), or with a constraint fix(z) = 0 in 3-D."""
    def F(z):
        r = [om(z + b / 2) - 0.5, om(z - b / 2) - 0.5]
        if fix is not None:
            r.append(fix(z))
        return r
    sol = optimize.root(F, guess, method='hybr', options={'xtol': 1e-15})
    assert np.max(np.abs(F(sol.x))) < 1e-13, (sol.message, F(sol.x))
    return sol.x


# ---- G1: ellipse, b along x --------------------------------------------------------------------------------------
for (a, c) in ((1.3, 0.8), (0.7, 1.1)):
    A = np.diag([1 / a ** 2, 1 / c ** 2])
    om = make_omega(A)
    bs = np.array([0.2, 0.1, 0.05, 0.025, 0.0125])
    depth, exact = [], []
    for bm in bs:
        b = np.array([bm, 0.0])
        z = f0_point(om, b, np.array([0.0, c * 0.99]))
        depth.append(np.hypot(z[0], z[1] - c))
        exact.append(c * (1 - np.sqrt(1 - bm ** 2 / (4 * a ** 2))))
    depth, exact = np.array(depth), np.array(exact)
    lead = c * bs ** 2 / (8 * a ** 2)
    err_exact = np.max(np.abs(depth / exact - 1))
    rel_lead = np.abs(depth / lead - 1)
    print('G1 a=%.2f c=%.2f depth/|b|^2 = %s ; c/8a^2 = %.6f' % (a, c, np.array2string(depth / bs ** 2, precision=6),
                                                                 c / (8 * a ** 2)))
    check('G1 ellipse a=%.2f c=%.2f f0=0 depth equals c(1-sqrt(1-|b|^2/4a^2))' % (a, c), err_exact < 1e-8,
          'max rel err %.1e' % err_exact)
    check('G1 ellipse a=%.2f c=%.2f depth = c|b|^2/8a^2 (1+O(|b|^2))' % (a, c),
          rel_lead[-1] < 1e-4 and slope(bs[2:], rel_lead[2:]) > 1.9,
          'rel dev %.2e at |b|=%.4f, dev slope %.3f, depth slope %.3f'
          % (rel_lead[-1], bs[-1], slope(bs[2:], rel_lead[2:]), slope(bs, depth)))
    # T2: a wrong coefficient must fail the same test
    wrong = np.abs(depth / (c * bs ** 2 / (4 * a ** 2)) - 1)
    tooth('T2 wrong coefficient c|b|^2/4a^2 (a=%.2f)' % a, not (wrong[-1] < 1e-4), 'rel dev %.3f' % wrong[-1])

# ---- G2: rotated ellipse, oblique b ------------------------------------------------------------------------------
th = 0.6
Rm = np.array([[np.cos(th), -np.sin(th)], [np.sin(th), np.cos(th)]])
A = Rm @ np.diag([1 / 1.4 ** 2, 1 / 0.75 ** 2]) @ Rm.T
om = make_omega(A, sig=0.22, eta=0.5)
bhat = np.array([np.cos(0.25), np.sin(0.25)])
# tangency points: Q(p) = 1 and p.A bhat = 0
m = A @ bhat
perp = np.array([-m[1], m[0]])
pT = perp / np.sqrt(perp @ A @ perp)
n_T = A @ pT / np.linalg.norm(A @ pT)
t_T = np.array([-n_T[1], n_T[0]])
k_T = (t_T @ A @ t_T) / np.linalg.norm(A @ pT)
check('G2 tangency point has b.n = 0', abs(bhat @ n_T) < 1e-13, 'b.n = %.1e' % (bhat @ n_T))
bs = np.array([0.16, 0.08, 0.04, 0.02, 0.01])
dist, ndep = [], []
for bm in bs:
    z = f0_point(om, bm * bhat, pT * 0.995)
    dist.append(np.linalg.norm(z - pT))
    ndep.append(n_T @ (pT - z))
dist, ndep = np.array(dist), np.array(ndep)
lead = bs ** 2 * k_T / 8
rel = np.abs(ndep / lead - 1)
# midpoints of chords parallel to b lie on the conjugate diameter through pT (a line through the centre), so the
# Euclidean distance to pT is the normal depth divided by n_T . pT/|pT|
cosang = n_T @ pT / np.linalg.norm(pT)
reld = np.abs(dist * cosang / lead - 1)
print('G2 normal depth/|b|^2 = %s ; k/8 = %.6f ; dist/|b|^2 = %s ; 1/cos = %.6f'
      % (np.array2string(ndep / bs ** 2, precision=6), k_T / 8, np.array2string(dist / bs ** 2, precision=6),
         1 / cosang))
check('G2 oblique b: normal depth = |b|^2/(8 rho) (1+O(|b|^2))', rel[-1] < 1e-4 and slope(bs[2:], rel[2:]) > 1.9,
      'rel dev %.2e, dev slope %.3f, depth slope %.3f' % (rel[-1], slope(bs[2:], rel[2:]), slope(bs, ndep)))
check('G2 oblique b: distance to the tangency point = depth/(n.p_hat) (1+O(|b|^2)), slope 2',
      reld[-1] < 1e-4 and abs(slope(bs, dist) - 2) < 0.01, 'rel dev %.2e, dist slope %.3f' % (reld[-1], slope(bs, dist)))

# G4: on the transverse line through the f0 = 0 point no pair crosses within |t| <= |b|
bm = 0.04
b = bm * bhat
z0 = f0_point(om, b, pT * 0.995)
nu = np.array([-bhat[1], bhat[0]])
ts = np.linspace(-bm, bm, 4001)
cross = []
for t in ts:
    z = z0 + t * nu
    up, um = om(z + b / 2), om(z - b / 2)
    cross.append((up - 0.5) * (um - 0.5) < 0)
check('G4 no crossing pair on the transverse line within |t| <= |b| of the f0 = 0 point', not any(cross),
      '%d of %d sampled midpoints cross' % (sum(cross), len(ts)))
# tooth for G4: the parallel line through the tangency point offset by |b| along b does carry crossing pairs
cross2 = []
for t in ts:
    z = z0 + bm * bhat + t * nu
    cross2.append((om(z + b / 2) - 0.5) * (om(z - b / 2) - 0.5) < 0)
tooth('T4 a line offset by |b| along b does cross (G4 test is not vacuous)', any(cross2),
      '%d of %d cross' % (sum(cross2), len(ts)))

# ---- G3: 3-D ellipsoid, b along x ---------------------------------------------------------------------------------
a3, c3, e3 = 1.2, 0.9, 0.7
A3 = np.diag([1 / a3 ** 2, 1 / c3 ** 2, 1 / e3 ** 2])
om3 = make_omega(A3, sig=0.25, eta=0.4)
phis = np.linspace(0, 2 * np.pi, 13)[:-1]
bs3 = np.array([0.1, 0.05, 0.025, 0.0125])
maxdev = []
for bm in bs3:
    b = np.array([bm, 0.0, 0.0])
    devs = []
    for ph in phis:
        d2 = np.array([0.0, np.cos(ph), np.sin(ph)])
        fix = (lambda z, d2=d2: z[1] * d2[2] - z[2] * d2[1])          # midpoint in the half-plane of angle ph
        g = np.array([0.0, c3 * np.cos(ph), e3 * np.sin(ph)])
        g = 0.99 * g / np.sqrt(g @ A3 @ g)
        z = f0_point(om3, b, g, fix=fix)
        # nearest point of T = {x = 0, Q = 1}
        def dT(s, z=z):
            p = np.array([0.0, c3 * np.cos(s), e3 * np.sin(s)])
            return np.linalg.norm(z - p)
        s0 = np.arctan2(z[2] / e3, z[1] / c3)
        res = optimize.minimize_scalar(dT, bracket=(s0 - 0.05, s0, s0 + 0.05), tol=1e-14)
        p = np.array([0.0, c3 * np.cos(res.x), e3 * np.sin(res.x)])
        kn = (1 / a3 ** 2) / np.linalg.norm(A3 @ p)
        devs.append(abs(res.fun / (bm ** 2 * kn / 8) - 1))
    maxdev.append(max(devs))
maxdev = np.array(maxdev)
print('G3 max_phi |dist/(|b|^2 k_n/8) - 1| = %s' % np.array2string(maxdev, precision=3))
check('G3 ellipsoid: f0=0 curve within |b|^2 k_n/8 (1+O(|b|^2)) of the tangency curve',
      maxdev[-1] < 1e-3 and slope(bs3, maxdev) > 1.8, 'dev slope %.3f' % slope(bs3, maxdev))

# ---- T1: tent (Lipschitz) boundary: depth of order |b|, the O(|b|^2) claim must fail -----------------------------
kt, ct = 0.6, 1.0
omt = (lambda X: 0.5 + 0.5 * np.tanh((ct - kt * np.sqrt(X[0] ** 2 + 1e-30) - X[1]) / 0.2))
bs = np.array([0.08, 0.04, 0.02, 0.01])
dt = []
for bm in bs:
    z = f0_point(omt, np.array([bm, 0.0]), np.array([0.0, ct * 0.95]))
    dt.append(ct - z[1])
dt = np.array(dt)
st = slope(bs, dt)
print('T1 tent depth/|b| = %s (k/2 = %.3f)' % (np.array2string(dt / bs, precision=6), kt / 2))
tooth('T1 tent boundary: depth slope %.3f, the O(|b|^2) test fails' % st, not (st > 1.9))

print('SUMMARY: %d FAIL' % NFAIL[0])
