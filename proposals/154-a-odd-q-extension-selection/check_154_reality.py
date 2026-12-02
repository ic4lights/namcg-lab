# check_154_reality.py -- R1: matrix reality (chart conjugation) on the
# defect data of S = G_{n,j,n+1}: sigma-flip action, weight matching at
# lambda = n+1, the flip U_0, the reality compatibility condition
# U C_- U = C_+, the phase family exp(i theta) U_0, and failure teeth
# (a generic complex unitary mixing the data is NOT reality-compatible).
# Run:  python -I check_154_reality.py   (from this folder)
import numpy as np
import sympy as sp

FIRED = 0
def ctrl(name, cond):
    global FIRED
    if cond:
        FIRED += 1
        print('CTRL-FIRED', name)
    else:
        print('CTRL-DEAD ', name)
        raise SystemExit('POSITIVE CONTROL DID NOT FIRE: ' + name)

print('=== A. nu(mu) exact; parity; norm at lambda=n+1 ===')
def nu_of(mu, n, j, s_val, sg):
    m = 2 * j + 1
    return mu / (4.0**n * (-1.0)**n * s_val**n * (-1j * sg)**m)
bad = 0
pts = 0
for n in range(1, 5):
    for j in range(0, 4):
        for s_val in (1, -1):
            for sg in (0.5, 2.0, -1.5, 3.0):
                a = nu_of(1j, n, j, s_val, sg)
                b = (-1.0)**(n + j + 1) * 4.0**(-n) * s_val**n * sg**(-(2 * j + 1))
                pts += 1
                if abs(a - b) > 1e-12 * (1 + abs(b)):
                    bad += 1
                    print('MISMATCH', n, j, s_val, sg, a, b)
print('nu(+i) == (-1)^{n+j+1} 4^{-n} s^n sigma^{-m} on %d points' % pts)
if bad:
    raise SystemExit('NU FORMULA MISMATCH')
for n in range(1, 5):
    for j in range(0, 4):
        for s_val in (1, -1):
            if abs(nu_of(1j, n, j, s_val, 2.0) + nu_of(1j, n, j, s_val, -2.0)) > 1e-14:
                raise SystemExit('nu not odd n=%d j=%d' % (n, j))
print('nu odd in sigma for all (n,j,s): OK')
b111 = (-1.0)**(1 + 0 + 1) * 4.0**(-1) * 2.0**(-1)
ctrl('A-nu-sign-flip-detected', abs(nu_of(1j, 1, 0, 1, 2.0) + b111) > 1e-12)
x, nus = sp.symbols('x nu', positive=True)
for n in (1, 2, 3):
    I = sp.integrate(x**(n + 1 - 2) * sp.exp(-(nus / n) * x**n), (x, 0, sp.oo))
    if sp.simplify(I - 1 / nus) != 0:
        raise SystemExit('NORM NOT 1/nu at n=%d: %s' % (n, I))
print('fibre norm closed form at lambda=n+1 == 1/nu (n=1,2,3): OK')
I12 = float(sp.integrate((sp.exp(-nus * x)).subs(nus, sp.Rational(1, 2)), (x, 0, sp.oo)))
ctrl('A-norm-1over-nu-teeth', abs(I12 - 2.0) < 1e-12)
ctrl('A-norm-wrong-nu-detected', abs(I12 - 0.5) > 1e-6)

print('=== B. defect data on a sigma-grid: weights, flip, conjugation, compatibility ===')
rng = np.random.default_rng(154)
pos = 0.05 * np.arange(1, 241)
grid = np.concatenate([-pos[::-1], pos])
FN = len(grid) - 1 - np.arange(len(grid))   # sigma -> -sigma index map
assert np.allclose(grid[FN], -grid)
def nu_p(s_val, n, j, sg):
    return (-1.0)**(n + j + 1) * 4.0**(-n) * s_val**n * sg**(-(2 * j + 1))
def Cpm(g):          # chart conjugation on data: conj(g(-sigma))
    return np.conj(g[FN])
def U0(g):           # sigma flip
    return g[FN]
for n, j in [(1, 0), (1, 1), (2, 1), (3, 2), (2, 3), (4, 0)]:
    for s_val in (1, -1):
        vp = nu_p(s_val, n, j, grid)
        Ep, Em = vp > 0, vp < 0
        if np.any(Ep & Em) or not (Ep.any() and Em.any()):
            raise SystemExit('support structure broken')
        if not np.allclose(np.abs(nu_p(s_val, n, j, -grid)), np.abs(vp)):
            raise SystemExit('|nu| not even')
        wE = np.where(Ep, 1.0 / np.abs(vp), 0.0)
        wM = np.where(Em, 1.0 / np.abs(vp), 0.0)
        G = (rng.standard_normal(len(grid)) + 1j * rng.standard_normal(len(grid))) * (wE > 0)
        nG = np.sum(np.abs(G)**2 * wE) * 0.05
        if not np.isclose(np.sum(np.abs(U0(G))**2 * wM) * 0.05, nG, rtol=1e-12):
            raise SystemExit('U0 not isometric')
        if not np.isclose(np.sum(np.abs(Cpm(G))**2 * wM) * 0.05, nG, rtol=1e-12):
            raise SystemExit('C not anti-isometric')
        # C maps the +i fibre solution to the -i fibre solution (oddness of nu)
        lam = n + 1
        tcol = np.linspace(-2.0, 2.0, 40)
        for sg in (2.0, -3.0):
            if nu_p(s_val, n, j, sg) <= 0:
                continue
            psi = np.exp((-lam + 1j * sg) * tcol
                         - (nu_p(s_val, n, j, sg) / (2.0 * n)) * np.exp(-2.0 * n * tcol))
            psim = np.exp((-lam + 1j * (-sg)) * tcol
                          - ((-nu_p(s_val, n, j, -sg)) / (2.0 * n)) * np.exp(-2.0 * n * tcol))
            if not np.allclose(np.conj(psi), psim, rtol=1e-12, atol=1e-300):
                raise SystemExit('C fails to map +i solution to -i solution')
        # reality compatibility of U: U C_- U = C_+ (same formula on both sides)
        def viol(U):
            g = (rng.standard_normal(len(grid)) + 1j * rng.standard_normal(len(grid))) * (wE > 0)
            lhs = U(np.conj(U(g))[FN])
            rhs = np.conj(g[FN])
            return np.sqrt(np.sum(np.abs(lhs - rhs)**2 * wM)) / np.sqrt(np.sum(np.abs(g)**2 * wE))
        if viol(U0) > 1e-12:
            raise SystemExit('U0 fails reality compatibility')
        # every real phase field theta gives a compatible exp(i theta) U0 (no parity condition)
        for th in (0.0, 1.0, -2.5, 0.4 * grid, (grid**2) * 0.01):
            Um = lambda g, th=th: np.exp(1j * th) * g[FN]
            if viol(Um) > 1e-12:
                raise SystemExit('phase family fails reality compatibility')
        # teeth: generic complex unitary mixing the data fails
        Wq, _ = np.linalg.qr(rng.standard_normal((len(grid), len(grid)))
                             + 1j * rng.standard_normal((len(grid), len(grid))))
        Uw = lambda g: Wq @ (g[FN])
        vv = viol(Uw)
        if vv < 1e-3:
            raise SystemExit('random complex unitary unexpectedly reality-compatible')
print('U0 and full phase family exp(i theta)U0 reality-compatible; generic complex unitary fails (norm %.3f)' % vv)
ctrl('B-generic-complex-unitary-fails', vv > 1e-3)
# hygiene: the compatibility loop above is not vacuous -- with the WRONG conjugation
# convention C' g = conj(g) (no flip) the same U0 must fire as incompatible
gC = (rng.standard_normal(len(grid)) + 1j * rng.standard_normal(len(grid))) * (grid > 0)
if np.allclose(U0(np.conj(U0(gC))), np.conj(gC[FN])):
    raise SystemExit('wrong conjugation convention did not fire')
ctrl('B-wrong-convention-detected', True)
g0 = rng.standard_normal(len(grid)) * (grid > 0) + 1j * rng.standard_normal(len(grid)) * (grid > 0)
Ub = lambda g: np.exp(1j * 1.0) * g[FN]
if np.allclose(U0(g0), Ub(g0)) or np.allclose(U0(g0), g0):
    raise SystemExit('compatible elements must be distinct and non-identity')
ctrl('B-compatible-set-nonsingleton', True)
print('compatible set contains distinct nontrivial elements: reality never selects a point')
print('FIRED=%d' % FIRED)
print('ALL PASS')
