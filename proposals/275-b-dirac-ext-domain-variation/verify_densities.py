r"""Item 275 - frozen-model densities of the twisted 2D Dirac block with the less singular extension.

Setting: normal plane R^2 with twist a, |a| < 1/2, a != 0; O_N = -K_N^2 acts as the Laplacian on each of the two
components of a 2D Dirac block, with Bessel order |m+a| in every angular mode m, except the critical mode of the
less singular extension (lower component, m = 0, for a > 0; upper component, m = 0, for a < 0), which has order -|a|.
Proper time s = 1/2 so that z = r^2/(2s) = r^2; the 2D heat kernel on the diagonal is
    h(r) = (1/4 pi s) sum_m e^{-z} I_{nu_m}(z),
and derivatives act on the first argument of e^{-(r^2+r'^2)/4s} I_nu(r r'/2s) e^{i mu (theta-theta')}, mu = m + a.
"Relative" = twist a minus twist 0 (orders |m|), per component, summed over the two components.

Checks:
 N1  int h_rel d^2x = a^2 per 2D block for a in {0.1, 0.25, 1/3, 0.45, -0.2, -0.4} (quadrature) and
     sum_k 2 a_k^2 = (n^2-1)/(6n) exactly (k/n twists, n = 2..12) = C_N per Dirac field
 N2  heat equation on the diagonal: (Laplacian on the first argument) h = d_s h, mode by mode, at 4 radii
 N3  tip exponents (log-log slope for z in [1e-16, 1e-14]): h_rel ~ r^{-2|a|}, d_r h_rel ~ r^{-2|a|-1},
     d_r^2 h_rel ~ r^{-2|a|-2} (NOT integrable alone: tooth), Laplacian h_rel ~ r^{-2|a|} (integrable): the
     leading singular term is harmonic (exponent read from d_s h, equal to the Laplacian by N2, which avoids the
     1/z cancellation of the polar form at z ~ 1e-16)
 N4  Gaussian decay: |d| e^{2z} sqrt(z) bounded for z in {4,...,20} (mpmath, 40 digits) for h, d_r h, d_r^2 h,
     (mu/r)^2 h, Laplacian h (relative)
 N5  moments: int (1 + |xi|^k) |d| d^2xi finite for the pairs used in the text (k <= 2 for h and Laplacian h,
     k in {1,2} for second derivatives, k in {0,1} for first derivatives), with a tail bound from N4
 T1  componentwise-regular domain (no reversed order): int h_rel = a^2 - |a| (the parity-dependent value)
 T2  integrability is not automatic: reversing also the order of the mode m = 1 gives h_rel ~ r^{-2(1+|a|)}
Run:  python proposals/275-b-dirac-ext-domain-variation/verify_densities.py
"""
from fractions import Fraction
import math
import numpy as np
import mpmath as mp
from scipy import integrate, special

fails = []


def ok(name, cond):
    print(('PASS ' if cond else 'FAIL ') + name)
    if not cond:
        fails.append(name)


def orders(a, comp, reversed_on='critical'):
    """list of (nu, mu) for one component; comp 0 = upper, 1 = lower."""
    M = 120
    out = []
    for m in range(-M, M + 1):
        mu = m + a
        nu = abs(mu)
        crit = (m == 0) and ((a > 0 and comp == 1) or (a < 0 and comp == 0))
        if reversed_on == 'critical' and crit:
            nu = -abs(a)
        if reversed_on == 'm1' and crit:
            nu = -abs(a)
        if reversed_on == 'm1' and m == 1 and comp == 1:
            nu = -abs(mu)
        out.append((nu, mu))
    return out


def _terms(kind, z, r, mu, I0, Ip, Ipp):
    if kind == 'h':
        return I0
    if kind == 'dr':
        return r * (Ip - I0)
    if kind == 'drr':
        return -I0 + z * (I0 - 2 * Ip + Ipp)
    if kind == 'thth':
        return (mu ** 2 / z) * I0
    if kind == 'lap':  # d_r^2 + (1/r) d_r + (1/r^2) d_theta^2 on the first argument
        return (-I0 + z * (I0 - 2 * Ip + Ipp)) + (Ip - I0) - (mu ** 2 / z) * I0
    if kind == 'ds':  # (2 pi) * d/ds h at s = 1/2, h = (1/4 pi s) e^{-z} I_nu(z), z = r^2/2s
        return -2 * I0 - 2 * z * (Ip - I0)
    raise ValueError(kind)


def dens(a, z, kind, ext='critical', prec=None):
    """per-2D-block density (sum of the two components), s = 1/2, r = sqrt(z), relative to a = 0."""
    def one(av, ex):
        if prec is None:
            r = math.sqrt(z)
            tot = 0.0
            for comp in (0, 1):
                om = np.array(orders(av, comp, ex))
                nu, mu = om[:, 0], om[:, 1]
                I0 = special.ive(nu, z); Ip = 0.5 * (special.ive(nu - 1, z) + special.ive(nu + 1, z))
                Ipp = 0.25 * (special.ive(nu - 2, z) + 2 * I0 + special.ive(nu + 2, z))
                tot += float(np.sum(_terms(kind, z, r, mu, I0, Ip, Ipp)))
            return tot
        r = mp.sqrt(z); e = mp.exp(-z); tot = mp.mpf(0)
        for comp in (0, 1):
            for nu, mu in orders(av, comp, ex):
                if abs(nu) > 70:
                    continue
                nu = mp.mpf(nu); mu = mp.mpf(mu)
                I0 = mp.besseli(nu, z) * e
                Ip = 0.5 * (mp.besseli(nu - 1, z) + mp.besseli(nu + 1, z)) * e
                Ipp = 0.25 * (mp.besseli(nu - 2, z) + 2 * mp.besseli(nu, z) + mp.besseli(nu + 2, z)) * e
                tot += _terms(kind, z, r, mu, I0, Ip, Ipp)
        return tot
    val = one(a, ext) - one(0.0, 'none')
    pref = 1 / (2 * math.pi) if prec is None else 1 / (2 * mp.pi)
    return pref * val


# ---------------- N1: relative constant per block
N1dev = []
for a in (0.1, 0.25, 1 / 3, 0.45, -0.2, -0.4):
    f = lambda z: dens(a, z, 'h') * math.pi  # d^2x = pi dz
    g = lambda t: f(t ** (1 / (1 - abs(a)))) * (1 / (1 - abs(a))) * t ** (abs(a) / (1 - abs(a)))  # z = t^{1/(1-|a|)}
    p1, _ = integrate.quad(g, 0, 1, limit=400)
    p2, _ = integrate.quad(f, 1, 30, limit=400)
    val = p1 + p2
    N1dev.append(abs(val - a * a))
    ok('N1 a=%+.4f: int h_rel d^2x = %.12f vs a^2 = %.12f (dev %.1e)' % (a, val, a * a, abs(val - a * a)), abs(val - a * a) < 1e-9)
print('N1 max deviation over the six twists: %.1e (< 1e-9)' % max(N1dev))
for n in range(2, 13):
    ks = [Fraction(2 * j - (n - 1), 2) for j in range(n)]
    tot = sum(2 * (k / n) ** 2 for k in ks)
    assert all(abs(k / n) < Fraction(1, 2) for k in ks)
    ok('N1 n=%d: sum_k 2 a_k^2 = %s = (n^2-1)/(6n)' % (n, tot), tot == Fraction(n * n - 1, 6 * n))

# ---------------- N2: heat equation on the diagonal (consistency of the mode formulas)
for a in (0.3, -0.15):
    for z in (0.05, 0.7, 2.0, 6.0):
        L = dens(a, z, 'lap'); D = dens(a, z, 'ds')
        ok('N2 a=%+.2f z=%.2f: Laplacian h_rel = d_s h_rel  (%.3e vs %.3e)' % (a, z, L, D), abs(L - D) < 1e-9 * (1 + abs(D)))

# ---------------- N3: tip exponents (in r: density ~ r^p, z = r^2  => slope in z is p/2)
def slope(a, kind, ext='critical'):
    z1, z2 = 1e-16, 1e-14
    d1, d2 = abs(dens(a, z1, kind, ext)), abs(dens(a, z2, kind, ext))
    return 2 * (math.log(d2) - math.log(d1)) / (math.log(z2) - math.log(z1))

for a in (0.2, 0.4, -0.3):
    A = abs(a)
    # Laplacian exponent taken from the cancellation-free form d_s h (equal to the Laplacian by N2)
    ph, pr, prr, pl = slope(a, 'h'), slope(a, 'dr'), slope(a, 'drr'), slope(a, 'ds')
    ok('N3 a=%+.1f: h_rel ~ r^%.4f (expect %.4f)' % (a, ph, -2 * A), abs(ph + 2 * A) < 2e-3)
    ok('N3 a=%+.1f: d_r h_rel ~ r^%.4f (expect %.4f)' % (a, pr, -2 * A - 1), abs(pr + 2 * A + 1) < 2e-3)
    ok('N3 a=%+.1f: d_r^2 h_rel ~ r^%.4f (expect %.4f; not integrable alone, tooth)' % (a, prr, -2 * A - 2), abs(prr + 2 * A + 2) < 2e-3)
    ok('N3 a=%+.1f: Laplacian h_rel ~ r^%.4f (expect %.4f: leading singular term harmonic)' % (a, pl, -2 * A), abs(pl + 2 * A) < 2e-3)
    ok('N3 a=%+.1f: integrability exponents: |x| d_r^2: %.3f > -2, d_r: %.3f > -2, h: %.3f > -2' % (a, prr + 1, pr, ph),
       prr + 1 > -2 and pr > -2 and ph > -2)

# ---------------- N4: Gaussian decay e^{-2z} (= e^{-r^2/s}) with mpmath
mp.mp.dps = 40
for a in (mp.mpf('0.3'), mp.mpf('-0.45')):
    for kind in ('h', 'dr', 'drr', 'thth', 'lap'):
        vals = []
        for z in (4, 8, 12, 16, 20):
            zz = mp.mpf(z)
            vals.append(abs(dens(a, zz, kind, prec=40)) * mp.exp(2 * zz) * mp.sqrt(zz))
        mx = max(vals)
        ok('N4 a=%+.2f %-4s: |d| e^{2z} sqrt(z) at z=4..20: %s (bounded by z^2)' % (float(a), kind, ' '.join('%.3g' % float(v) for v in vals)),
           all(v < 10 * (1 + zz ** 2) for v, zz in zip(vals, (4, 8, 12, 16, 20))) and mx > 0)

# ---------------- N5: moments (in xi = x/sqrt(s); |xi|^k ~ z^{k/2} up to a constant)
for a in (0.25, 0.45, -0.35):
    A = abs(a)
    for kind, ks in (('h', (0, 1, 2)), ('lap', (0, 1, 2)), ('dr', (0, 1)), ('drr', (1, 2)), ('thth', (1, 2))):
        for k in ks:
            f = lambda z: abs(dens(a, z, kind)) * z ** (k / 2) * math.pi
            # substitution near the tip to resolve the power singularity; tail beyond z = 14 bounded by N4
            g = lambda t: f(t ** 4) * 4 * t ** 3
            v1, e1 = integrate.quad(g, 0, 1, limit=500)
            v2, e2 = integrate.quad(f, 1, 14, limit=500)
            fin = math.isfinite(v1 + v2) and (e1 + e2) < 1e-4 * (1 + v1 + v2)
            ok('N5 a=%+.2f %-4s k=%d: int |xi|^k |d| = %.6g (finite)' % (a, kind, k, v1 + v2), fin)

# tooth for N5: the unweighted second derivative is not integrable (cut-off dependence ~ eps^{-2|a|})
a = 0.3
f = lambda z: abs(dens(a, z, 'drr')) * math.pi
c1 = integrate.quad(f, 1e-6, 1, limit=500)[0]; c2 = integrate.quad(f, 1e-8, 1, limit=500)[0]
ok('N5 tooth: int_{eps} |d_r^2 h_rel| grows as eps -> 0 (%.4g -> %.4g), so the O(|x|) weight is needed' % (c1, c2), c2 > 1.5 * c1)

# ---------------- T1: componentwise-regular domain
for a in (0.25, -0.4):
    f = lambda z: dens(a, z, 'h', ext='none') * math.pi
    g = lambda t: f(t ** 2) * 2 * t
    val = integrate.quad(g, 0, 1, limit=400)[0] + integrate.quad(f, 1, 30, limit=400)[0]
    ok('T1 a=%+.2f componentwise-regular: int h_rel = %.8f = a^2-|a| = %.8f (not a^2)' % (a, val, a * a - abs(a)),
       abs(val - (a * a - abs(a))) < 2e-7)

# ---------------- T2: integrability is not automatic: reversing the order of the m = 1 mode as well
ph = slope(0.3, 'h', ext='m1')
ok('T2 order reversed also in the mode m=1 (|mu|=1.3): h_rel ~ r^%.4f (expect -2.6 < -2: not integrable)' % ph, abs(ph + 2.6) < 2e-3)

print('ALL PASS' if not fails else 'FAILURES: %r' % fails)
