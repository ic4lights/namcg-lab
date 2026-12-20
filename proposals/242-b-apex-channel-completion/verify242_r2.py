r"""Item 242 round r2 -- verification of the CORRECTED apex energy dichotomy.

This pack exists because review-r1.md MAJOR 1 showed the r1 payload stated the
branch-selection test in the kinetic-only Liouville form
K[u] = int |u'|^2 dr, which is FALSE at mu = 1/2 (there the "singular" branch
u = r^{1/2-mu} = r^0 = 1 has K = 0 exactly) and INCOMPLETE at mu = 0 (there the
regular branch u = r^{1/2} has K = (1/4)ln(1/eps) -> infinity, so kinetic energy
alone cannot select).  The selection is clean only in the form the manuscript
records at appH L2271-2273 -- the trial-family form, equivalently the cone form

    G[R] = int_0^1 ( |R'|^2 r + mu^2 R^2 / r ) dr ,     R = r^{+-mu},  R = log r,

which is the same statement in radial variables as
F[g] = int_{-inf}^0 (|g'|^2 + mu^2 |g|^2) dx,  x = log r,  u = r^{1/2} g.

Analytic values (derived by hand, checked numerically below):
    regular  R = r^{ mu} :  G = mu                       for mu > 0,  G = 0 at mu=0
    singular R = r^{-mu} :  G = mu (eps^{-2mu} - 1)      -> infinity for every mu in (0,1)
    log      R = log r   :  G = ln(1/eps)                -> infinity  (the mu=0 case)
The kinetic-only test K[u] = (1/2 +- mu)^2 int r^{2mu-1} or r^{-2mu-1} dr is the
wrong test: it gives 0 at mu=1/2 for the singular branch and infinity at mu=0
for the regular branch.

Coverage: mu in {0, 0.05, 0.1, 0.2, 0.3, 0.4, 0.49, 0.5, 0.51, 0.6, 0.7, 0.8,
0.9, 0.99} -- the FULL range 0 <= mu < 1 INCLUDING 1/2, which the r1 V8 grid
(0.2, 0.4, 0.6, 0.8, 0.99) skipped.

Integration is on a log-graded grid in x = log r, which makes the power-law
integrand e^{2 mu x} (regular) and e^{-2 mu x} (singular) trapezoid-exact to
exponential order; the analytic values are compared, not just thresholds.

Run:  python -I verify242_r2.py
Exit 0 iff every check passes and every positive control fires.
"""
import numpy as np

np.seterr(all='ignore')
RESULTS, CONTROLS = [], []
MUS = [0.0, 0.05, 0.1, 0.2, 0.3, 0.4, 0.49, 0.5, 0.51, 0.6, 0.7, 0.8, 0.9, 0.99]
EPS = 1e-10
NX = 400001


def check(name, ok, detail=''):
    RESULTS.append((name, bool(ok), detail))
    print(f'CHECK   {name:60s} {"ok" if ok else "FAIL"}  {detail}')


def control(name, fired, detail=''):
    CONTROLS.append((name, bool(fired), detail))
    print(f'CONTROL {name:60s} {"fired" if fired else "NOT FIRED (vacuous!)"}  {detail}')


def xgrid(eps=EPS, nx=NX):
    return np.linspace(np.log(eps), 0.0, nx)


def cone_form(x, mu, branch):
    """G = int (|R'|^2 r + mu^2 R^2/r) dr on r in [eps,1], in x = log r.

    Integrand * dr becomes e^{2 mu x} (regular, mu>0), e^{-2 mu x} (singular)
    or e^{0} times the log-branch factor, all multiplied by the Jacobian.
    Returns the trapezoid value on the graded grid.
    """
    if branch == 'regular':
        # R = r^mu ; |R'|^2 r dr = mu^2 r^{2mu-1} dr = mu^2 e^{2mu x} dx
        # mu^2 R^2/r dr        = mu^2 e^{2mu x} dx
        integ = 2.0 * mu * mu * np.exp(2.0 * mu * x)
    elif branch == 'singular':
        # R = r^-mu ; both terms give mu^2 e^{-2mu x} dx
        integ = 2.0 * mu * mu * np.exp(-2.0 * mu * x)
    elif branch == 'log':
        # mu = 0, R = log r = x ; |R'|^2 r dr = (1/r) dr = dx ; mu^2 term = 0
        integ = np.ones_like(x)
    else:
        raise ValueError(branch)
    return float(np.trapezoid(integ, x))


def kinetic_only(x, mu, sgn):
    """K = int_eps^1 |u'|^2 dr for u = r^{1/2 + sgn*mu}: (1/2+sgn mu)^2 int r^{2 sgn mu -1} dr.

    In x = log r: dr/r = dx, and r^{2 sgn mu} = e^{2 sgn mu x}, so the integrand
    is (1/2+sgn mu)^2 e^{2 sgn mu x} dx.  This is the r1 (kinetic-only) test.
    """
    a = 0.5 + sgn * mu
    return float(np.trapezoid(a * a * np.exp(2.0 * sgn * mu * x), x))


print('=' * 92)
print('W1  cone form on the REGULAR branch R = r^mu  (analytic value mu; 0 at mu=0)')
print('=' * 92)
x = xgrid(nx=2000001)
worst = 0.0
print('     mu      G(eps=1e-10)        mu(1-eps^{2mu})        diff          G at eps=1e-300    mu')
lim = {}
for mu in MUS:
    G = cone_form(x, mu, 'regular')
    want = mu * (1.0 - EPS ** (2.0 * mu)) if mu > 0 else 0.0
    worst = max(worst, abs(G - want))
    G3 = cone_form(xgrid(eps=1e-300, nx=2000001), mu, 'regular')
    lim[mu] = abs(G3 - mu)
    print(f'    {mu:.2f}   {G:.12e}   {want:.12e}   {G-want:+.2e}   {G3:.12e}   {mu:.2f}')
check('W1 regular branch: G = mu(1-eps^{2mu}) exactly, and G -> mu as eps->0 (14 values incl. 0.5)',
      worst < 1e-9 and max(lim.values()) < 1e-7,
      f'max|diff| truncated = {worst:.2e}, limit = {max(lim.values()):.2e}')
control('W1-ctrl a wrong analytic value must break the match',
        abs(cone_form(x, 0.5, 'regular') - 0.75) > 1e-6,
        'mu=0.5 vs 0.75')
control('W1b-ctrl the untruncated value mu must not match the eps=1e-10 measurement',
        abs(cone_form(x, 0.05, 'regular') - 0.05) > 1e-6,
        f'G(0.05) = {cone_form(x,0.05,"regular"):.6f} vs untruncated 0.05')
# teeth: the r1 formulation's implied value for the regular branch is NOT mu
check('W1b kinetic-only regular branch diverges as mu->0 (the r1 gap)',
      kinetic_only(x, 1e-6, +1) > 1.0,
      f'K(mu=1e-6) = {kinetic_only(x, 1e-6, +1):.4f} vs analytic (1/4)ln(1/eps) = {0.25*np.log(1/EPS):.4f}')

print()
print('=' * 92)
print('W2  cone form on the SINGULAR branch R = r^-mu  (infinite for every mu in (0,1))')
print('=' * 92)
print('     mu        G(eps=1e-10)      analytic mu(eps^-2mu - 1)      rel')
worst = 0.0
ok = True
for mu in [m for m in MUS if m > 0]:
    G = cone_form(x, mu, 'singular')
    want = mu * (EPS ** (-2.0 * mu) - 1.0)
    rel = abs(G - want) / max(want, 1e-300)
    worst = max(worst, rel)
    ok &= rel < 1e-7
    print(f'    {mu:.2f}   {G:.6e}   {want:.6e}   {rel:.2e}')
div = {}
for mu in [0.05, 0.5, 0.99]:
    tr = [cone_form(xgrid(eps=e), mu, 'singular') for e in [1e-4, 1e-10, 1e-40]]
    div[mu] = all(tr[i] < tr[i + 1] for i in range(2))
    print(f'    divergence trend at mu={mu}: ' + '  '.join(f'{v:.4e}' for v in tr))
check('W2 singular branch: G = mu(eps^-2mu - 1) exactly, growing without bound as eps->0 '
      'for every mu in (0,1) including 1/2',
      ok and all(div.values()), f'max rel = {worst:.2e}')
G5 = cone_form(x, 0.5, 'singular')
check('W2b the mu=1/2 singular branch diverges (the r1 blind spot)', G5 > 1e9,
      f'G(0.5) = {G5:.6e}')
wrong5 = 0.5 * (EPS ** -0.5 - 1.0)
control('W2-ctrl a wrong growth law (exponent halved) must break the match',
        abs(G5 - wrong5) / G5 > 1e-3,
        f'correct {G5:.3e} vs halved-exponent {wrong5:.3e}')

print()
print('=' * 92)
print('W3  cone form on the LOG branch R = log r at mu=0  (infinite)')
print('=' * 92)
print('     eps         G(log branch)      ln(1/eps)         diff')
worst = 0.0
trend = []
for e in [1e-4, 1e-10, 1e-40, 1e-100]:
    xe = xgrid(eps=e)
    G = cone_form(xe, 0.0, 'log')
    want = np.log(1.0 / e)
    worst = max(worst, abs(G - want))
    trend.append(G)
    print(f'    {e:.0e}   {G:.12e}   {want:.12e}   {G-want:+.2e}')
check('W3 log branch: G = ln(1/eps) exactly, growing without bound as eps->0',
      worst < 1e-9 and all(trend[i] < trend[i + 1] for i in range(len(trend) - 1))
      and trend[-1] > 1e2,
      f'max|diff| = {worst:.2e}; G(1e-100) = {trend[-1]:.1f}')
Gl = cone_form(xgrid(eps=1e-100), 0.0, 'log')
control('W3-ctrl a factor-of-2 log-branch value must break the match',
        abs(Gl - 0.5 * np.log(1e100)) > 1e-6,
        f'measured {Gl:.4f} vs half {0.5*np.log(1e100):.4f}')

print()
print('=' * 92)
print('W4  TEETH: the kinetic-only test (the r1 formulation) is FALSE at mu=1/2')
print('=' * 92)
K5 = kinetic_only(x, 0.5, -1)
print(f'    kinetic-only K for u = r^(1/2-mu) = r^0 = 1 at mu=0.5 : {K5:.6e}')
check('W4 the r1 kinetic-only test gives EXACTLY 0 for the singular branch at mu=1/2',
      K5 < 1e-12, f'K = {K5:.2e}  (u is constant, so |u\'|^2 = 0 identically)')
check('W4b the corrected cone form nevertheless diverges there', G5 > 1e9, f'G = {G5:.6e}')
control('W4-ctrl the claim "corrected form finite at mu=1/2" must be refuted',
        cone_form(x, 0.5, 'singular') > 1e-6,
        f'corrected G(0.5) = {cone_form(x,0.5,"singular"):.3e} >> 0')
# the r1 pack's own V8 grid: show it does not contain 0.5
r1grid = [0.2, 0.4, 0.6, 0.8, 0.99]
control('W4-ctrl the r1 V8 grid omits 0.5 (which is why r1 passed)', 0.5 not in r1grid,
        f'r1 grid = {r1grid}')

print()
print('=' * 92)
print('W5  TEETH: the kinetic-only test cannot select at mu=0')
print('=' * 92)
print('     eps         K(regular, kinetic only)   (1/4)ln(1/eps)      G(corrected, mu=0)')
ktrend = []
worst = 0.0
for e in [1e-4, 1e-10, 1e-40, 1e-100]:
    xe = xgrid(eps=e)
    K = kinetic_only(xe, 1e-8, +1)
    G = cone_form(xe, 0.0, 'regular')
    want = 0.25 * np.log(1.0 / e)
    worst = max(worst, abs(K - want) / want)
    ktrend.append(K)
    print(f'    {e:.0e}   {K:.12e}   {want:.12e}   {G:.2e}')
check('W5 kinetic-only K matches (1/4)ln(1/eps) and diverges as eps->0 (r1 incomplete)',
      worst < 1e-5 and all(ktrend[i] < ktrend[i + 1] for i in range(len(ktrend) - 1))
      and ktrend[-1] > 5.0e1,
      f'max rel diff = {worst:.2e}; K(1e-100) = {ktrend[-1]:.2f}')
check('W5b the corrected form gives 0 for the regular branch at mu=0 (Hardy cancellation)',
      cone_form(x, 0.0, 'regular') < 1e-12, f'G = {cone_form(x,0.0,"regular"):.2e}')
check('W5c the corrected form excludes the log branch at mu=0',
      cone_form(xgrid(eps=1e-100), 0.0, 'log') > 1e2, 'log branch infinite')
control('W5-ctrl a nonzero regular-branch value at mu=0 would contradict Hardy cancellation',
        abs(cone_form(x, 0.0, 'regular') - 0.5) > 1e-6, 'true value 0, control value 0.5')

print()
print('=' * 92)
print('W6  the two recorded forms agree (trial-family F[g] == cone form G[R])')
print('=' * 92)
worst = 0.0
for mu in [m for m in MUS if m > 0]:
    # F[g] = int_{-inf}^0 (|g'|^2 + mu^2|g|^2) dx with g = e^{mu x}  ->  2 mu^2 e^{2mu x}
    F = float(np.trapezoid(2.0 * mu * mu * np.exp(2.0 * mu * x), x))
    G = cone_form(x, mu, 'regular')
    worst = max(worst, abs(F - G))
check('W6 F[g] == G[R] on the regular branch, 13 values of mu', worst < 1e-12,
      f'max|diff| = {worst:.2e}')
G3 = cone_form(x, 0.3, 'regular')
F3 = float(np.trapezoid(2.0 * 0.3 * 0.3 * np.exp(2.0 * 0.3 * x), x))
control('W6-ctrl a factor-of-2 error in one form must break the agreement',
        abs(F3 - 2.0 * G3) > 1e-6, f'F = {F3:.6f}, 2G = {2*G3:.6f}')

print()
print('=' * 92)
print('W7  payload byte guards (MAJOR 1 and MINOR 6)')
print('=' * 92)
import os
HERE = os.path.dirname(os.path.abspath(__file__))
pay = open(os.path.join(HERE, 'payload_242_r2_canonical.tex'), 'rb').read()
OLD_SENT = (rb"The kinetic energy \(\int_0^1|u'|^2\,\mathrm dr\) is finite for \(r^{1/2+\mu}\) "
            rb"and infinite for \(r^{1/2-\mu}\) when \(\mu>0\), and at \(\mu=0\) the second "
            rb"solution \(r^{1/2}\log r\) also has infinite energy.")
NEW_SNIP = open(os.path.join(HERE, 'snippet_242_r2.txt'), 'rb').read()
check('W7a the r1 kinetic-only sentence is gone', OLD_SENT not in pay)
check('W7b the corrected snippet is present byte-for-byte', NEW_SNIP in pay,
      f'{len(NEW_SNIP)} B')
check('W7c MINOR 6: no "derived ... two sectors at n=2"',
      b'and for the two sectors at \\(n=2\\)' not in pay)
check('W7d MINOR 6: "checked for the two sectors at" present',
      b'checked for the two sectors at \\(n=2\\)' in pay)
check('W7e the r1 regression guards still hold on the r2 payload',
      not any(t in pay for t in [rb'1/\\sqrt\\mu', rb'is the Friedrichs kernel',
                                 rb'criterion is proved in general']))
control('W7f-ctrl the old sentence must be findable in the r1 payload',
        OLD_SENT in open(os.path.join(HERE, 'payload_242_r1.tex'), 'rb').read())

print()
npass = sum(1 for _, o, _ in RESULTS if o)
nfire = sum(1 for _, f, _ in CONTROLS if f)
print(f'{npass}/{len(RESULTS)} checks passed;  {nfire}/{len(CONTROLS)} positive controls fired')
if npass == len(RESULTS) and nfire == len(CONTROLS):
    print('ALL CHECKS PASSED / ALL CONTROLS FIRED')
else:
    print('FAILURE')
    raise SystemExit(1)