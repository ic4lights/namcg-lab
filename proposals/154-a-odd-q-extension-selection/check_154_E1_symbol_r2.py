# check_154_E1_symbol_r2.py -- round-2 version of check_154_E1_symbol.py (r1 file
# retained unmodified). Changes required by review-r1 finding 1:
#   * witnesses(): the on-line branch no longer pretends the flip always works;
#     at u = v = 0 it returns the xi_u*xi_v flip for ODD n only and None for
#     even n (the single exceptional point of the corrected statement);
#   * the off-line branch uses the corrected Q-witnesses: Q = u+v (momenta
#     (1,1)) or Q = u-v (momenta (1,-1)), sigma in {2Q, -Q/2};
#   * section B now samples the on-line point (0,0) for BOTH n parities, with a
#     dedicated even-n counterexample check (item-117 lesson: test the
#     exceptional parameter case, do not only test where the claim holds);
#   * the misleading r1 print "including the line u=v=0" is reworded.
# Sections A, C, D are the r1 checks unchanged (witnesses agree with r1 away
# from the line, so C is byte-identical in behaviour).
# Run:  python -I check_154_E1_symbol_r2.py   (from this folder)
import sympy as sp
import numpy as np

FIRED = 0
def ctrl(name, cond):
    global FIRED
    if cond:
        FIRED += 1
        print('CTRL-FIRED', name)
    else:
        print('CTRL-DEAD ', name)
        raise SystemExit('POSITIVE CONTROL DID NOT FIRE: ' + name)

u, v, tau = sp.symbols('u v tau', real=True)
xi_u, xi_v, si = sp.symbols('xi_u xi_v sigma', real=True)
t = sp.symbols('t', real=True)
X = sp.Matrix([u, v, tau])
XI = sp.Matrix([xi_u, xi_v, si])
PH = sp.I * t * (XI.T * X)[0]

def S_apply(f, n, m, lam=None):
    # S = (E + lam) o B^n o D^m ; B = 4 d_u d_v, D = d_tau, E = u d_u + v d_v + d_tau
    if lam is None:
        lam = n + 1
    g = f
    for _ in range(m):
        g = sp.diff(g, tau)
    for _ in range(n):
        g = sp.diff(sp.diff(4 * g, u), v)
    return u * sp.diff(g, u) + v * sp.diff(g, v) + sp.diff(g, tau) + lam * g

def p_claim(n, m):
    # claimed t^{2n+m+1} coeff: (-1)^{n+j+1} 4^n (u xi_u + v xi_v + sigma) sigma^m (xi_u xi_v)^n, m=2j+1
    return (-1)**(n + (m - 1)//2 + 1) * 4**n * (u * xi_u + v * xi_v + si) * si**m * (xi_u * xi_v)**n

print('=== A. top symbol extraction: S(e^{i t xi.x}) e^{-i t xi.x} = sum_k c_k t^k ===')
for n, m in [(1, 1), (1, 3), (2, 1), (2, 3), (3, 1)]:
    out = sp.Poly(sp.expand_complex(sp.expand(S_apply(sp.exp(PH), n, m) * sp.exp(-PH))), t)
    L = 2 * n + m + 1
    cL = sp.simplify(out.nth(L))
    ok = sp.simplify(cL - p_claim(n, m)) == 0
    print('n=%d m=%d L=%d  c_L == claim: %s   c_L real: %s' % (n, m, L, ok, cL.is_real))
    if not ok:
        raise SystemExit('TOP SYMBOL MISMATCH n=%d m=%d' % (n, m))
csub11 = sp.simplify(sp.Poly(sp.expand_complex(sp.expand(S_apply(sp.exp(PH), 1, 1) * sp.exp(-PH))), t).nth(4))
claim_wrong = p_claim(1, 1) * si          # injected error: sigma^{m+2}
ctrl('A-wrong-power-sigma-detected', sp.simplify(csub11 - claim_wrong) != 0)
claim_wrong2 = (p_claim(1, 1) / (u * xi_u + v * xi_v + si)) * (u * xi_u + v * xi_v - si)
ctrl('A-wrong-E-sign-detected', sp.simplify(csub11 - claim_wrong2) != 0)

print('=== B. corrected two-signedness with Q-witnesses; on-line case both parities ===')
Cn = lambda n, m: (-1)**(n + (m - 1)//2 + 1) * 4**n
def pnum(n, m, pt, xi):
    uu, vv = pt
    a, b, s = xi
    return Cn(n, m) * (uu * a + vv * b + s) * (s**m) * ((a * b)**n)

def witnesses(n, m, pt):
    """Corrected witnesses (review-r1 finding 1). Off the line u=v=0:
    Q = u+v (momenta (1,1)) if nonzero, else Q = u-v (momenta (1,-1));
    sigma = 2Q and -Q/2 make u xi_u + v xi_v + sigma in {3Q, Q/2} (one sign)
    while sigma^m flips (m odd). On the line: odd n flips via (xi_u xi_v)^n;
    even n has NO flip -> None (the single exceptional point)."""
    uu, vv = pt
    if abs(uu + vv) > 1e-9:
        Q, pair = uu + vv, (1.0, 1.0)
    elif abs(uu - vv) > 1e-9:
        Q, pair = uu - vv, (1.0, -1.0)
    elif n % 2 == 1:
        return ((1.0, 1.0, 1.0), (1.0, -1.0, 1.0))
    else:
        return None
    return (pair + (2.0 * Q,), pair + (-Q / 2.0,))

ok_pts = 0
for n, m in [(1, 1), (2, 1), (1, 3), (3, 3), (2, 5)]:
    for uu in [-2.0, -0.5, 0.5, 3.0]:
        for vv in [-1.5, 0.25, 1.0, 4.0, -uu]:
            wpair = witnesses(n, m, (uu, vv))
            pp, pm = pnum(n, m, (uu, vv), wpair[0]), pnum(n, m, (uu, vv), wpair[1])
            if pp * pm >= 0:
                raise SystemExit('witness sign failure n=%d m=%d pt=%s' % (n, m, (uu, vv)))
            if pp == 0 or pm == 0:
                raise SystemExit('witness degenerate n=%d m=%d pt=%s' % (n, m, (uu, vv)))
            ok_pts += 1
print('Q-witnesses opposite-sign and nonzero on %d off-line points '
      '(incl. the line u+v=0 through Q=u-v); the point (0,0) is checked separately' % ok_pts)
# on the line u=v=0: symbol = C sigma^{m+1} (xi_u xi_v)^n -- both signs for odd n
on_odd = 0
for n, m in [(1, 1), (1, 3), (3, 3)]:
    wpair = witnesses(n, m, (0.0, 0.0))
    pp, pm = pnum(n, m, (0.0, 0.0), wpair[0]), pnum(n, m, (0.0, 0.0), wpair[1])
    if not (pp * pm < 0 and pp != 0 and pm != 0):
        raise SystemExit('odd-n on-line flip failed n=%d m=%d' % (n, m))
    on_odd += 1
ctrl('B-on-line-odd-n-pair-flips', on_odd == 3)
# item-117 counterexample check: even n at (0,0) the symbol does NOT change
# sign on the sampled momenta, and witnesses() correctly refuses (returns None)
on_even = 0
for n, m in [(2, 1), (2, 5)]:
    if witnesses(n, m, (0.0, 0.0)) is not None:
        raise SystemExit('even-n on-line case must return None (no flip)')
    vals = [pnum(n, m, (0.0, 0.0), xi) for xi in
            [(1.0, 1.0, 1.0), (1.0, -1.0, 1.0), (1.0, 1.0, -2.0),
             (-1.0, 2.0, 3.0), (2.0, -3.0, -1.0)]]
    if any(x == 0.0 for x in vals) or not (all(x > 0 for x in vals) or all(x < 0 for x in vals)):
        raise SystemExit('even-n on-line single-sign check failed n=%d m=%d vals=%s' % (n, m, vals))
    on_even += 1
ctrl('B-on-line-even-n-single-sign', on_even == 2)
p0 = [pnum(1, 1, (0.0, 0.0), (1.0, 1.0, 1.0)), pnum(1, 1, (0.0, 0.0), (1.0, -1.0, 1.0))]
ctrl('B-on-line-flip-via-xixi', p0[0] * p0[1] < 0)
ctrl('B-off-line-family-nondegenerate', witnesses(1, 1, (0.7, 0.0))[0][2] > 0 and witnesses(1, 1, (0.7, 0.0))[1][2] < 0)
def pnum_pert(n, m, pt, xi):   # even-power perturbation sigma^m -> sigma^{m+1}
    uu, vv = pt
    a, b, s = xi
    return Cn(n, m) * (uu * a + vv * b + s) * (s**(m + 1)) * ((a * b)**n)
same = 0
for uu in [-2.0, -0.5, 0.5, 3.0]:
    for vv in [-1.5, 0.25, 1.0, 4.0]:
        wpair = witnesses(1, 1, (uu, vv))
        if wpair and pnum_pert(1, 1, (uu, vv), wpair[0]) * pnum_pert(1, 1, (uu, vv), wpair[1]) >= 0:
            same += 1
ctrl('B-even-perturbation-kills-two-signs', same >= 15)
# honesty: at n even on the line the two sigma-witnesses are degenerate
# (sigma^{m+1} even power) -- this is the exceptional point of the claim
pex = [pnum(2, 1, (0.0, 0.0), (1.0, 1.0, s)) for s in (-3.0, 3.0)]
ctrl('B-fixed-sigma-pair-degenerate-on-line', pex[0] * pex[1] > 0)

print('=== C. oscillatory form, C_c^infty bump, spectral derivatives ===')
# constant measure du dv dtau /(2 l^2), l=1; phi-independent bumps inside periodic box
def make_bump(N, span, c, r=0.9):
    xg = np.linspace(-span, span, N)
    U, V, T = np.meshgrid(xg, xg, xg, indexing='ij')
    R2 = (U - c[0])**2 + (V - c[1])**2 + (T - c[2])**2
    w = np.where(R2 < r * r, np.exp(-1.0 / np.maximum(r * r - R2, 1e-300)), 0.0)
    return xg, w

def form_num(xg, w, n, m, xi, delta, lam=None):
    N = len(xg)
    h = xg[1] - xg[0]
    if lam is None:
        lam = n + 1
    ikk = np.fft.fftfreq(N, d=h) * 2 * np.pi
    def dd(a, ax):
        A = np.fft.fftn(a)
        sh = [1, 1, 1]
        sh[ax] = N
        return np.fft.ifftn(A * (1j * ikk.reshape(sh)))
    f = np.exp(1j * (xi[0] * xg[:, None, None] + xi[1] * xg[None, :, None]
                     + xi[2] * xg[None, None, :]) / delta) * w
    gf = f
    for _ in range(m):
        gf = dd(gf, 2)
    for _ in range(n):
        gf = 4 * dd(dd(gf, 0), 1)
    Ef = xg[:, None, None] * dd(gf, 0) + xg[None, :, None] * dd(gf, 1) + dd(gf, 2) + lam * gf
    return float(np.real(np.sum(np.conj(f) * Ef) * h**3 / 2.0))

N = 128
xg, w = make_bump(N, 3.0, (0.7, 0.0, 0.0))
K = 3.0
Lp, Lm = witnesses(1, 1, (0.7, 0.0))
Lp = tuple(K * x for x in Lp)
Lm = tuple(K * x for x in Lm)
h = xg[1] - xg[0]
w2 = w**2
print('scaled witnesses (K=%g): xi+ = %s , xi- = %s' % (K, Lp, Lm))
for delta in [0.25, 0.15, 0.1]:
    fp = form_num(xg, w, 1, 1, Lp, delta)
    fm = form_num(xg, w, 1, 1, Lm, delta)
    predp = float(np.sum(w2 * pnum(1, 1, (0.7, 0.0), Lp)) * h**3 / 2.0) / delta**4
    predr = float(np.sum(w2 * pnum(1, 1, (0.7, 0.0), Lm)) * h**3 / 2.0) / delta**4
    print('delta=%.2f  form+ = %+.4e (lead %+.4e, ratio %.4f)   form- = %+.4e (ratio %.4f)'
          % (delta, fp, predp, fp / predp, fm, fm / predr))
    if not (fp > 0 and fm < 0):
        raise SystemExit('SIGN FLIP FAILED delta=%g' % delta)
    if abs(fp / predp - 1.0) > 0.05 or abs(fm / predr - 1.0) > 0.25:
        raise SystemExit('ASYMPTOTIC RATIO FAILED delta=%g' % delta)
growth = [form_num(xg, w, 1, 1, Lm, d) for d in (0.25, 0.15, 0.1)]
if not (growth[0] > growth[1] > growth[2]):
    raise SystemExit('GROWTH FAILED %s' % growth)
print('two-sided unboundedness: form- runs %s with |ratio->1|, growth delta^-4 confirmed' % growth)
ctrl('C-two-sided-growth', True)
# note: lam-shift is invisible in the real form (the lam part of S is B D, antisymmetric);
# the teeth of the ratio test are instead proved by rejecting a wrong sign of p.
predp15 = float(np.sum(w2 * pnum(1, 1, (0.7, 0.0), Lp)) * h**3 / 2.0) / 0.15**4
form15 = form_num(xg, w, 1, 1, Lp, 0.15)
ratio_wrong = form15 / (-predp15)
print('ratio-test teeth: correct-claim ratio %.4f, sign-flipped-claim ratio %.4f (rejects)'
      % (form15 / predp15, ratio_wrong))
ctrl('C-ratio-test-rejects-wrong-sign', abs(ratio_wrong - 1.0) > 0.5)
# lam-shift must preserve the form (antisymmetric lam part) and is caught by D instead
vl2 = form_num(xg, w, 1, 1, Lp, 0.15, lam=2)
vl3 = form_num(xg, w, 1, 1, Lp, 0.15, lam=3)
ctrl('C-lam-part-antisymmetric-keeps-form', abs(vl2 - vl3) < 1e-6 * abs(vl2))

print('=== D. exact symmetry <f,Sg> = <Sf,g> on core; lambda control ===')
def make_gauss(N, span, c):
    xg = np.linspace(-span, span, N)
    U, V, T = np.meshgrid(xg, xg, xg, indexing='ij')
    return xg, np.exp(-((U - c[0])**2 + (V - c[1])**2 + (T - c[2])**2))
xg2, wb = make_gauss(96, 5.5, (-0.6, 0.4, 0.3))
_, wc = make_gauss(96, 5.5, (0.6, -0.4, -0.3))
h2 = xg2[1] - xg2[0]
def apply_Sd(arr, n, m, lam=None):
    N = len(xg2)
    if lam is None:
        lam = n + 1
    ikk = np.fft.fftfreq(N, d=h2) * 2 * np.pi
    def dd(a, ax):
        A = np.fft.fftn(a)
        sh = [1, 1, 1]
        sh[ax] = N
        return np.fft.ifftn(A * (1j * ikk.reshape(sh)))
    gf = arr
    for _ in range(m):
        gf = dd(gf, 2)
    for _ in range(n):
        gf = 4 * dd(dd(gf, 0), 1)
    return xg2[:, None, None] * dd(gf, 0) + xg2[None, :, None] * dd(gf, 1) + dd(gf, 2) + lam * gf
lhs = float(np.sum(wb * apply_Sd(wc, 1, 1)) * h2**3 / 2)
rhs = float(np.sum(apply_Sd(wb, 1, 1) * wc) * h2**3 / 2)
print('<f,Sg> = %+.10e  <Sf,g> = %+.10e  diff %.2e' % (lhs, rhs, abs(lhs - rhs)))
if abs(lhs - rhs) > 1e-8:
    raise SystemExit('SYMMETRY CHECK FAILED')
self_ = float(np.sum(wb * apply_Sd(wb, 1, 1)) * h2**3 / 2)
print('<f,Sf> = %+.6e (real, form takes both signs across bumps: %s)' % (self_, 'see C'))
lhs3 = float(np.sum(wb * apply_Sd(wc, 1, 1, lam=3)) * h2**3 / 2)
rhs3 = float(np.sum(apply_Sd(wb, 1, 1, lam=3) * wc) * h2**3 / 2)
print('lambda=3 control: |<f,Sg>-<Sf,g>| = %.3e vs |value| %.3e' % (abs(lhs3 - rhs3), abs(lhs3)))
ctrl('D-lambda3-breaks-symmetry', abs(lhs3 - rhs3) > 1e-3 * abs(lhs3))
print('FIRED=%d' % FIRED)
print('ALL PASS')
