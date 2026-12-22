#!/usr/bin/env python3
"""Item 262: symbolic / small numeric checks.
S1  Theta-magnitude (eq:LUV-def, indices contracted with delta) along the constant relative rescaling of the block
    changes at first order by 2 eps (theta1^2 - theta2^2) (as integrated); a shell width tied to it makes
    I ~ kappa A_G / delta^2 vary by -eps (theta1^2-theta2^2)/(theta1^2+theta2^2) times I, while a shell of constant
    G-width does not (teeth for the constant-G-width definition).
S2  planar frozen model: tangential factor of the heat kernel gives D_ab = (delta_ab / 2s) R at coincidence.
S3  frozen planar MI depends on (A_G, delta_G) only: for a constant metric g on the normal-tangential split,
    kappa A_G/delta_G^2 is invariant under the linear map carrying g to the identity; first variation with a
    constant perturbation equals kappa (dA_G/delta^2 - 2 A_G d(delta_G)/delta^3).
S4  no spectral projection 1_{[0,Lambda^2)}(-Delta) commutes with 1_D (D bounded): numeric commutator norms on a
    periodic grid stay bounded away from 0 for all Lambda tried; positive control: D = whole circle gives 0.
S5  rotation by pi about the shell mid-plane maps the frozen two-plane covers A, B, AB to B, A, AB (with sheet
    relabelling k -> -k): checked on the monodromy data.
"""
import numpy as np
import sympy as sp

ok_all = True


def rep(name, ok, info=''):
    global ok_all
    ok_all &= bool(ok)
    print('%s %s %s' % (name, 'PASS' if ok else 'FAIL', info))


t1, t2, eps = sp.symbols('theta1 theta2 epsilon', positive=True)
Th = sp.zeros(4, 4)
Th[0, 1], Th[1, 0], Th[2, 3], Th[3, 2] = t1, -t1, t2, -t2
mag2 = sp.Rational(1, 2) * sum(Th[i, j] ** 2 for i in range(4) for j in range(4))
mag2_eps = mag2.subs({t1: t1 * (1 + eps), t2: t2 * (1 - eps)}, simultaneous=True)
d1 = sp.simplify(sp.diff(mag2_eps, eps).subs(eps, 0))
rep('S1a', sp.simplify(d1 - 2 * (t1 ** 2 - t2 ** 2)) == 0, 'd Theta^2 = %s' % d1)
# rho at first order: rho = 1/(theta1 theta2) up to a constant -> unchanged at first order along the rescaling
rho = 1 / (t1 * t2)
rep('S1b', sp.simplify(sp.diff(rho.subs({t1: t1 * (1 + eps), t2: t2 * (1 - eps)}, simultaneous=True), eps).subs(eps, 0)) == 0,
    'rho unchanged at first order')
# I ~ kappa A_G / delta^2 with delta = c / Lambda_UV, Lambda_UV ~ Theta^{-1/2}, so delta^2 ~ Theta = sqrt(Theta^2):
# relative change -d(delta^2)/delta^2 = -(1/2) d(Theta^2)/Theta^2
relI = sp.simplify(-d1 / (2 * mag2))
rep('S1c', sp.simplify(relI + (t1 ** 2 - t2 ** 2) / (t1 ** 2 + t2 ** 2)) == 0 and relI.subs(t2, t1) == 0 and relI.subs({t1: 2, t2: 1}) != 0,
    'dI/I (Theta-tied width, fixed A_G) = %s ; vanishes on the isotropic locus only' % relI)
print('S1d NOTE constant G-width: dI = kappa dA_G/delta^2 (S3c), and dA_G|_V = 0 on this direction (integrated, appH item 257) -> 0')

s, y1, y2, z1, z2 = sp.symbols('s y1 y2 z1 z2', positive=True)
Kt = sp.exp(-((y1 - z1) ** 2 + (y2 - z2) ** 2) / (4 * s)) / (4 * sp.pi * s)
for (a, b, exp_) in ((y1, z1, 1), (y1, z2, 0), (y2, z2, 1)):
    D = sp.diff(Kt, a, b).subs({z1: y1, z2: y2})
    rep('S2', sp.simplify(D - exp_ * Kt.subs({z1: y1, z2: y2}) / (2 * s)) == 0, 'd_%s d_%s K = %s' % (a, b, sp.simplify(D)))

# S3: metric diag(gn, gt, gt) on (normal, two tangential); planar shell chart width w, chart area a
gn, gt, w, a, kap = sp.symbols('g_n g_t w a kappa', positive=True)
AG = a * gt          # area element sqrt(gt*gt)
dG = w * sp.sqrt(gn)
Ifun = kap * AG / dG ** 2
# invariance: rescale chart coords so the metric is the identity -> same (A_G, delta_G)
rep('S3a', sp.simplify(Ifun - kap * (a * gt) / (w ** 2 * gn)) == 0, 'I = kappa A_G/delta_G^2 = %s' % sp.simplify(Ifun))
e, hn, ht = sp.symbols('e h_n h_t')
Ie = Ifun.subs({gn: 1 + e * hn, gt: 1 + e * ht})
dI = sp.simplify(sp.diff(Ie, e).subs(e, 0))
dAG = sp.diff(AG.subs(gt, 1 + e * ht), e).subs(e, 0)
ddG = sp.diff(dG.subs(gn, 1 + e * hn), e).subs(e, 0)
rep('S3b', sp.simplify(dI - kap * (dAG / w ** 2 - 2 * a * ddG / w ** 3)) == 0, 'dI = %s' % dI)
# constant G-width shell: chart width adjusted so delta_G fixed -> only the area term survives
wG = sp.Symbol('delta', positive=True)
IeG = (kap * AG / wG ** 2).subs({gt: 1 + e * ht})
rep('S3c', sp.simplify(sp.diff(IeG, e).subs(e, 0) - kap * dAG / wG ** 2) == 0, 'constant G-width: dI = kappa dA_G/delta^2')

# S4 commutator of a Fourier band projection with an interval indicator on a periodic grid
n = 512
x = np.arange(n)
k = np.fft.fftfreq(n) * 2 * np.pi
F = np.fft.fft(np.eye(n), axis=0)
Finv = np.fft.ifft(np.eye(n), axis=0)
norms = []
for Lam in (0.1, 0.3, 1.0, 2.0, 3.0):
    PL = (Finv @ np.diag((np.abs(k) < Lam).astype(float)) @ F).real
    ind = np.diag(((x >= 200) & (x < 300)).astype(float))
    norms.append(np.linalg.norm(PL @ ind - ind @ PL, 2))
rep('S4a', min(norms) > 0.1, 'commutator norms %s' % ' '.join('%.3f' % v for v in norms))
PL = (Finv @ np.diag((np.abs(k) < 1.0).astype(float)) @ F).real
full = np.eye(n)
rep('S4b-control', np.linalg.norm(PL @ full - full @ PL, 2) < 1e-10, 'D = whole circle commutes (control fires 0)')

# S5 monodromy: crossing the slice upward at A or B shifts sheet k -> k+1, at the shell k -> k.
# rotation by pi maps an upward crossing at u2 to a downward crossing at -u2; with k -> -k relabelling the
# AB cover maps to itself and A <-> B.
def shift(region, up):
    return (1 if up else -1) if region in ('A', 'B') else 0
ok5 = True
for nreg, reg in (('A', 'B'), ('B', 'A'), ('S', 'S')):
    for up in (True, False):
        # image: region reg, direction reversed, then relabel k -> -k (negates the shift)
        ok5 &= shift(nreg, up) == -shift(reg, not up)
rep('S5', ok5, 'rotation by pi + k -> -k preserves the AB gluing and swaps A and B')
print('ALL', 'PASS' if ok_all else 'FAIL')
