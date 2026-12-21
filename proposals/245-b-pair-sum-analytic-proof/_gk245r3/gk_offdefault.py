# Gatekeeper off-default-parameter check for the M5 audit (explore245_d.py logic):
# x = 2 and 30 (outside the recorded 3..20 range), dps = 30 (outside default 40).
# Question: does the finite window N=2x+12 still avoid creating the "no algebraic tail" reading?
import mpmath as mp
mp.mp.dps = 30
def E(x): return mp.e ** x
def G(x, extra=0):
    ntop = 2 * x + 12 + extra
    f = lambda nu: E(-x) * mp.besseli(nu, x)
    return mp.quad(f, [0, mp.mpf('0.5'), x, ntop])
for xv in [mp.mpf(2), mp.mpf(30)]:
    N = 2 * xv + 12
    g0, g1, g2 = G(xv), G(xv, 24), G(xv, 48)
    d1, d2 = g1 - g0, g2 - g1
    alg = 1 / mp.sqrt(2 * mp.pi * xv)
    dg = abs(g0 - mp.mpf('0.5'))
    # true integral estimate g0 + d1 + d2 ; compare to algebraic scale
    true_est = g0 + d1 + d2
    print('x=%s N=%s' % (xv, N))
    print('  G(N)=%s  G-1/2=%s  (2 pi x)^-1/2=%s' % (mp.nstr(g0, 12), mp.nstr(g0 - mp.mpf('0.5'), 4), mp.nstr(alg, 4)))
    print('  dG[24]=%s  dG[48]=%s  tail/|G-1/2|=%s' % (mp.nstr(d1, 4), mp.nstr(d2, 4), mp.nstr(d1 / dg, 3) if dg != 0 else 'n/a'))
    print('  |true_est - 1/2| = %s   vs algebraic scale %s   ratio %s' % (
        mp.nstr(abs(true_est - mp.mpf('0.5')), 4), mp.nstr(alg, 4),
        mp.nstr(abs(true_est - mp.mpf('0.5')) / alg, 3)))
    print('  dG[24] / algebraic scale = %s' % mp.nstr(abs(d1) / alg, 3))
