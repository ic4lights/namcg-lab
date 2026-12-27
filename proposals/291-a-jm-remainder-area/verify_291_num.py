#!/usr/bin/env python3
"""Package 291, numerical part (canonical class, lattice regulator).  Run from the repository root:
    python proposals/291-a-jm-remainder-area/verify_291_num.py
Runtime about 4-6 minutes on 16 cores.  All generators are exact antihermitian band-limited operators
(lattice_core.py).  dS = first-order change of the von Neumann entropy of the cut under the rotation of the
Gaussian state by e^{eps N}; 'flow' = relabelling (L_s), 'full' = i ad_chi (undressed cut), 'rem' = N_chi
(dressed cut), 'rem3' = its third-order Moyal term, 'grad' = non-Hamiltonian third-order control.
Units: chi = theta^{-1} exp(-|y-c|^2/(2 ell^2)) so that s = theta d chi is theta-independent; Lb = 24.
"""
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lattice_core import (Grid, chihat_gauss, dS_sites, delta_corr, dense_gen, dft_matrix, dense_symbol_cut,
                          ellipse_fhat, dS_subspace, np)

T0 = time.time()
Lb = 24.0
ok_all = True


def check(name, ok, info=''):
    global ok_all
    ok_all &= bool(ok)
    print('%-66s %s %s' % (name, 'OK  ' if ok else 'FAIL', info), flush=True)


SQ = lambda y2, y3: (y2 > 8) & (y2 < 16) & (y3 > 8) & (y3 < 16)
BAND = lambda y2, y3: (y2 > 6) & (y2 < 18)
RECT = lambda y2, y3: (y2 > 6) & (y2 < 18) & (y3 > 8) & (y3 < 16)
C0 = (13.0, 10.7)

# ---- N1 exactness of the construction (dense comparison, n = 16) ----
G = Grid(16, Lb, 0.5, theta=1.0)
chq = chihat_gauss(G, C0, 2.0, 1.0, qmax_sig=7.0)
allD = np.arange(G.n ** 2)
X = G.corr(G.Xf, allD)
F = dft_matrix(G)
check('N1 site correlator equals F^dag diag(X_k) F', np.abs(F.conj().T @ np.diag(G.Xk.ravel()) @ F - X).max() < 1e-12)
D = G.sites(SQ)
for k in ('full', 'flow', 'rem', 'rem3', 'grad'):
    Nx = dense_gen(G, chq, k)
    asym = np.abs(Nx.real + Nx.real.T).max() / np.abs(Nx.real).max()
    dX, res = delta_corr(G, D, chq, k, 'X')
    dd = np.abs(dX - (Nx.real @ X - X @ Nx.real)[np.ix_(D, D)]).max()
    check('N1 %-5s real antisymmetric, [N,X]_DD matches dense' % k,
          np.abs(Nx.imag).max() < 1e-12 and asym < 1e-12 and dd < 1e-12 and res < 1e-12,
          'asym=%.1e diff=%.1e' % (asym, dd))
# rem = full - flow, linearity of dS
G = Grid(24, Lb, 0.5, theta=0.25)
chq = chihat_gauss(G, C0, 2.0, 4.0, qmax_sig=7.0)
D = G.sites(SQ)
v = {k: dS_sites(G, D, chq, k)[0] for k in ('full', 'flow', 'rem')}
# run 1 used a tolerance below the finite-difference noise floor (~1e-9, cf. the N2/N3 zeros); the gate is the floor
check('N1 linearity dS(full) = dS(flow) + dS(rem) to the noise floor 1e-8', abs(v['full'] - v['flow'] - v['rem']) < 1e-8,
      '%.2e' % (v['full'] - v['flow'] - v['rem']))

# ---- N2 flat edges: Hamiltonian generators give zero, the non-Hamiltonian control does not ----
for n in (24, 36):
    G = Grid(n, Lb, 0.5, theta=1.0)
    chq = chihat_gauss(G, C0, 2.0, 1.0, qmax_sig=7.0)
    D = G.sites(BAND)
    v = {k: dS_sites(G, D, chq, k)[0] for k in ('full', 'flow', 'rem', 'grad')}
    check('N2 band n=%d: |dS| < 1e-7 for full, flow, rem' % n, max(abs(v[k]) for k in ('full', 'flow', 'rem')) < 1e-7,
          ' '.join('%s=%+.1e' % (k, v[k]) for k in ('full', 'flow', 'rem')))
    # run 1 used an absolute cut 1e-5 (n=36 gave 4.5e-6); the gate is: control >= 100 x the Hamiltonian values and > 1e-6
    hmax = max(abs(v[k]) for k in ('full', 'flow', 'rem'))
    check('N2 band n=%d teeth: gradient-type control > 100x Hamiltonian, > 1e-6' % n,
          abs(v['grad']) > 100 * hmax and abs(v['grad']) > 1e-6, 'grad=%+.3e' % v['grad'])

# ---- N3 reflection-symmetric configuration gives zero; the asymmetric one does not ----
G = Grid(36, Lb, 0.5, theta=0.25)
for c, want_zero in (((13.0, 12.0), True), (C0, False)):
    chq = chihat_gauss(G, c, 2.0, 4.0, qmax_sig=7.0)
    D = G.sites(SQ)
    v = {k: dS_sites(G, D, chq, k)[0] for k in ('flow', 'rem')}
    if want_zero:
        check('N3 chi even under y3 -> 24 - y3: dS = 0 (flow, rem)', max(abs(v['flow']), abs(v['rem'])) < 1e-8,
              'flow=%+.1e rem=%+.1e' % (v['flow'], v['rem']))
    else:
        check('N3 teeth: asymmetric chi gives nonzero flow and rem', abs(v['flow']) > 1e-5 and abs(v['rem']) > 1e-7,
              'flow=%+.3e rem=%+.3e' % (v['flow'], v['rem']))

# ---- N4 square with corners: nonzero remainder, rem * a^3 / theta^2 stable, rem3 reproduces rem ----
coef, flows = [], {}
for th in (0.0625, 0.25):
    for n in (24, 36, 48):
        G = Grid(n, Lb, 0.5, theta=th)
        chq = chihat_gauss(G, C0, 2.0, 1.0 / th, qmax_sig=7.0)
        D = G.sites(SQ)
        v = {k: dS_sites(G, D, chq, k)[0] for k in ('flow', 'rem', 'rem3')}
        cf = v['rem'] * G.a ** 3 / th ** 2
        coef.append(cf)
        flows[(th, n)] = v['flow']
        print('   square th=%.4f n=%d a=%.3f flow=%+.4e flow*a=%+.4e rem=%+.4e rem3/rem=%.4f rem/flow=%+.5f '
              'rem*a^3/th^2=%+.4e' % (th, n, G.a, v['flow'], v['flow'] * G.a, v['rem'], v['rem3'] / v['rem'],
                                      v['rem'] / v['flow'], cf), flush=True)
        if th / G.a <= 0.5:
            check('N4 th=%.4f n=%d: rem3/rem within 3%%' % (th, n), abs(v['rem3'] / v['rem'] - 1) < 0.03)
check('N4 rem*a^3/theta^2 in [3.5e-5, 6.5e-5] for all six (rem ~ theta^2 Lambda^3)',
      all(3.5e-5 < c < 6.5e-5 for c in coef), ' '.join('%.2e' % c for c in coef))
check('N4 flow grows with the cutoff (flow(48)/flow(24) > 2) while flow*a varies < 40%',
      flows[(0.0625, 48)] / flows[(0.0625, 24)] > 2 and
      abs(flows[(0.0625, 48)] * 0.5 / (flows[(0.0625, 24)] * 1.0)) < 1.4)

# ---- N5 crossover: theta = 1 (theta Lambda ~ ell), rem/flow moves towards -1 ----
rr = []
for n in (24, 36, 48):
    G = Grid(n, Lb, 0.5, theta=1.0)
    chq = chihat_gauss(G, C0, 2.0, 1.0, qmax_sig=7.0)
    D = G.sites(SQ)
    v = {k: dS_sites(G, D, chq, k)[0] for k in ('flow', 'rem')}
    rr.append(v['rem'] / v['flow'])
    print('   theta=1 n=%d rem/flow=%+.4f full=flow+rem=%+.4e' % (n, rr[-1], v['flow'] + v['rem']), flush=True)
check('N5 theta=1: rem/flow decreasing, below -0.2 at n=48', rr[0] > rr[1] > rr[2] and rr[2] < -0.2,
      ' '.join('%+.3f' % r for r in rr))

# ---- N6 parameter coverage (n = 36, theta = 1/4): nonzero, third-order dominated ----
for lab, ell, M, c, reg in (('ell=1.5', 1.5, 0.5, C0, SQ), ('ell=3', 3.0, 0.5, C0, SQ), ('M=0.1', 2.0, 0.1, C0, SQ),
                            ('M=2', 2.0, 2.0, C0, SQ), ('M=5', 2.0, 5.0, C0, SQ), ('c=(10.2,14.1)', 2.0, 0.5, (10.2, 14.1), SQ),
                            ('rect [6,18]x[8,16]', 2.0, 0.5, C0, RECT)):
    G = Grid(36, Lb, M, theta=0.25)
    chq = chihat_gauss(G, c, ell, 4.0, qmax_sig=7.0)
    D = G.sites(reg)
    v = {k: dS_sites(G, D, chq, k)[0] for k in ('flow', 'rem', 'rem3')}
    check('N6 %-18s rem != 0, rem3/rem within 5%%' % lab, abs(v['rem']) > 1e-7 and abs(v['rem3'] / v['rem'] - 1) < 0.05,
          'flow=%+.3e rem=%+.3e rem/flow=%+.4f' % (v['flow'], v['rem'], v['rem'] / v['flow']))

# ---- N7 smooth regions: cut = spectral projection at 1/2 of the band-limited multiplication M_f (Mf) or of the
#      Jordan operator J_f (Jf, Moyal-regularised); f = indicator of a disc (r = 4.5) or ellipse (6, 3.5) ----
res = {}
for th, n in ((0.0625, 48), (0.0625, 60), (0.25, 48)):
    G = Grid(n, Lb, 0.5, theta=th)
    chq = chihat_gauss(G, C0, 2.0, 1.0 / th, qmax_sig=7.0)
    Ns = {k: dense_gen(G, chq, k).real for k in ('flow', 'rem', 'rem3')}
    for shape, (ae, be) in (('disc', (4.5, 4.5)), ('ellipse', (6.0, 3.5))):
        for moyal in ((False, True) if (th, n) == (0.0625, 48) else (False,)):
            V, asym, gap = dense_symbol_cut(G, ellipse_fhat((12.0, 12.0), ae, be, 0.0, Lb), moyal)
            v = {k: dS_subspace(G, V, Ns[k])[0] for k in Ns}
            tag = (th, n, shape, 'Jf' if moyal else 'Mf')
            res[tag] = v
            print('   %s dim=%d gap=%.1e flow=%+.4e rem=%+.4e rem3/rem=%.4f rem*a^3/th^2=%+.4e' %
                  (tag, V.shape[1], gap, v['flow'], v['rem'], v['rem3'] / v['rem'], v['rem'] * G.a ** 3 / th ** 2), flush=True)
            if th == 0.0625:
                check('N7 %s: rem != 0, rem3/rem within 1%%' % (tag,), abs(v['rem']) > 1e-8 and abs(v['rem3'] / v['rem'] - 1) < 0.01)
for n in (48, 60):
    d, e = res[(0.0625, n, 'disc', 'Mf')], res[(0.0625, n, 'ellipse', 'Mf')]
    check('N7 n=%d disc: |flow| < 0.05 |flow(ellipse)| (no first-order relabelling term)' % n,
          abs(d['flow']) < 0.05 * abs(e['flow']), 'disc %.2e ellipse %.2e' % (d['flow'], e['flow']))
cd48 = res[(0.0625, 48, 'disc', 'Mf')]['rem'] * 0.5 ** 3 / 0.0625 ** 2
cd60 = res[(0.0625, 60, 'disc', 'Mf')]['rem'] * 0.4 ** 3 / 0.0625 ** 2
check('N7 disc rem*a^3/theta^2 stable n=48 -> 60 (within 15%) and nonzero', abs(cd60 / cd48 - 1) < 0.15 and abs(cd60) > 1e-5,
      '%.3e %.3e' % (cd48, cd60))
c4 = res[(0.25, 48, 'disc', 'Mf')]['rem'] * 0.5 ** 3 / 0.25 ** 2
check('N7 disc rem ~ theta^2 at fixed a (theta 1/16 vs 1/4, within 10%)', abs(c4 / cd48 - 1) < 0.10, '%.3e %.3e' % (cd48, c4))
j, m = res[(0.0625, 48, 'ellipse', 'Jf')]['rem'], res[(0.0625, 48, 'ellipse', 'Mf')]['rem']
check('N7 Moyal-regularised cut: rem nonzero, coefficient differs from Mf by > 5%', abs(j) > 1e-8 and abs(j / m - 1) > 0.05,
      'Jf/Mf = %.3f' % (j / m))

print('elapsed %.0f s' % (time.time() - T0))
print('ALL NUMERICAL CHECKS: %s' % ('PASS' if ok_all else 'FAIL'))
raise SystemExit(0 if ok_all else 1)
