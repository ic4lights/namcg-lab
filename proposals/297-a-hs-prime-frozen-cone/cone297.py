"""Shifted relative heat trace on the cone of angle 2*pi*n (package 297).

Normal plane of the frozen model: coordinates x=(t,y), t = x^2 (Euclidean time),
y = normal coordinate of dR in Pi, R = {y<0}; the cover is glued across the ray
{t=0, y<0}.  s = 1 throughout (dimensionless beta = |b_n|/sqrt(s)).

tau_n(beta) = int_{C_n} K_n(x+beta e_y, x) - n int K_1(beta e_y)   (2D, s=1)
            = (n/4pi) int d^2x e^{-(r-r')^2/4} [ (1/n) sum_m ive(|m|/n,z) cos(m psi/n)
                                                 - e^{-z(1-cos psi)} ],
z = r r'/2, psi = arg x - arg x', |psi| < pi (same-sheet horizontal shift).

u(beta) = d/dn tau_n(beta) at n=1, closed integrand (Carslaw derivative):
u(beta) = -(1/8pi) int d^2x z e^{-(r^2+r'^2)/4} J(z,psi),
J = 2[K1(z) - cos psi K0(z) - e^{-z} psi sin psi - sin^2 psi Rr(z,psi)],
Rr = int_0^inf (e^{-z cosh u}-e^{-z})/(cosh u + cos psi) du.
"""
import numpy as np
from scipy.special import ive, kve

GL_X, GL_W = np.polynomial.legendre.leggauss(16)


def panels_nodes(breaks):
    breaks = np.unique(np.asarray(breaks, float))
    xs, ws = [], []
    for a, b in zip(breaks[:-1], breaks[1:]):
        xs.append(0.5 * (b - a) * GL_X + 0.5 * (a + b))
        ws.append(0.5 * (b - a) * GL_W)
    return np.concatenate(xs), np.concatenate(ws)


def grid(beta, L=9.0, levels=12, sign=+1):
    """Tensor GL grid over t in [0,L], y in [-L-|beta|, L+|beta|], graded at the
    two singular points (0,0) and (0,-sign*beta) of the integrand."""
    sc = max(min(abs(beta), 1.0), 1e-3)
    pts = [0.0, -sign * beta]
    yb = [-L - abs(beta), L + abs(beta)] + list(np.linspace(-L - abs(beta), L + abs(beta), 25))
    for p in pts:
        yb.append(p)
        for k in range(1, levels + 1):
            yb += [p - sc * 2.0 ** (-k + 1), p + sc * 2.0 ** (-k + 1)]
    yb = [v for v in yb if -L - abs(beta) <= v <= L + abs(beta)]
    tb = [0.0, L] + list(np.linspace(0, L, 13)) + [sc * 2.0 ** (-k + 1) for k in range(1, levels + 1)]
    ty, wy = panels_nodes(yb)
    tt, wt = panels_nodes(tb)
    return tt, wt, ty, wy


def geom(t, y, beta, sign=+1):
    r = np.hypot(t, y)
    yp = y + sign * beta
    rp = np.hypot(t, yp)
    th = np.arctan2(t, y)
    thp = np.arctan2(t, yp)
    psi = th - thp
    return r, rp, psi


def renyi_integrand(n, t, y, beta, sign=+1, mmax=None):
    r, rp, psi = geom(t, y, beta, sign)
    z = 0.5 * r * rp
    zmax = float(np.max(z))
    if mmax is None:
        mmax = int(n * (2.0 * np.sqrt(2.0 * zmax + 1.0) + 40)) + 10
    acc = ive(0.0, z)
    for m in range(1, mmax + 1):
        acc = acc + 2.0 * ive(m / n, z) * np.cos(m * psi / n)
    br = acc / n - np.exp(-z * (1.0 - np.cos(psi)))
    return (n / (4 * np.pi)) * np.exp(-((r - rp) ** 2) / 4.0) * br


U_X, U_W = panels_nodes([0, 1e-4, 1e-3, 1e-2, 0.03, 0.1, 0.3, 0.6, 1, 1.5, 2, 3, 4, 6, 8, 12, 16, 24, 32, 48])


def entropy_integrand(t, y, beta, sign=+1):
    r, rp, psi = geom(t, y, beta, sign)
    z = 0.5 * r * rp
    c = np.cos(psi)
    zz = z[..., None]
    cc = c[..., None]
    uu = U_X
    num = np.exp(-zz * (np.cosh(uu) - 1.0)) - 1.0  # times e^{-z}
    Rr_scaled = np.sum(num / (np.cosh(uu) + cc) * U_W, axis=-1)  # Rr * e^{z}
    # J * e^{z}
    Js = 2.0 * (kve(1, z) - c * kve(0, z) - psi * np.sin(psi) - np.sin(psi) ** 2 * Rr_scaled)
    pref = np.exp(-((r + rp) ** 2) / 4.0)  # e^{-(r^2+r'^2)/4 - z}
    return -(1.0 / (8 * np.pi)) * z * pref * Js


def integrate(fun, beta, sign=+1, L=9.0, levels=12, chunk=40):
    tt, wt, ty, wy = grid(beta, L=L, levels=levels, sign=sign)
    tot = 0.0
    for i in range(0, len(tt), chunk):
        T, Y = np.meshgrid(tt[i:i + chunk], ty, indexing="ij")
        W = np.outer(wt[i:i + chunk], wy)
        tot += np.sum(fun(T, Y, beta, sign) * W)
    return 2.0 * tot  # t -> -t symmetry


def tau(n, beta, sign=+1, **kw):
    return integrate(lambda T, Y, b, s: renyi_integrand(n, T, Y, b, s), beta, sign, **kw)


def u_ent(beta, sign=+1, **kw):
    return integrate(entropy_integrand, beta, sign, **kw)


def m0(n):
    return (1.0 / 12.0) * (1.0 / n - n)


def u_conj(beta):
    return -(1.0 / 6.0) * (1.0 + beta ** 2 / 4.0) * np.exp(-beta ** 2 / 4.0)
