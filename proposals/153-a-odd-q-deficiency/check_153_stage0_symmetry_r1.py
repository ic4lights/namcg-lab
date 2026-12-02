# Item 153 stage 0: skew-symmetry class of G_{n,j,lambda} = (eps+lambda)(d0^2-d1^2)^n (r d_r)^{2j+1}
# on L^2(Omega, rho d^4x), rho = l^-2 r^-2, via the chart (u,v,tau,phi) of the integrated item-152
# paragraph (rho d^4x = (2 l^2)^-1 du dv dtau dphi, constant measure up to a constant factor, so the
# rho-formal transpose equals the constant-measure formal transpose of the chart operator;
# E = u d_u + v d_v + d_tau, B = 4 d_u d_v, D = d_tau; m = 2j+1 odd is the odd-Q case).
# Results established here (all sympy identities on the chart side):
#   S2: G^t = (E + 2 - lambda)^{op} composed ..., verified by integration by parts with Gaussian
#       Schwartz test functions: (G_{n,m,lambda})^t h = (-1)^m D^m B^n ((lambda-2-E) h).
#   S3: skew defect G^t + G = 2 B^n D^m (E + 1 - n) for m ODD (lambda-independent, nonzero:
#       never skew-symmetric for any lambda);
#       G^t + G = 2 (lambda - n - 1) B^n D^m for m EVEN (skew-symmetric iff lambda = n+1;
#       reproduces the undressed item-152 control lambda = 2 at n=1, m=0);
#       symmetric defect G^t - G = 2 (n + 1 - lambda) B^n D^m for m ODD (symmetric iff lambda = n+1);
#       m EVEN is never symmetric. Hence lambda = n+1 is the unique self-transpose constant of the
#       family: skew at even m (item 152 class), symmetric at odd m (von Neumann class, stage 1).
# Every PASS below is a sympy identity. FIRED lines are injected wrong-input controls proving teeth.
import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
from sympy import *

u, v, tau, phi, x0, x1, x2, x3, ell = symbols('u v tau phi x0 x1 x2 x3 ell', real=True)
FIRED = 0
f = symbols('f', cls=Function)(u, v, tau)
g = symbols('g', cls=Function)(u, v, tau)
lbda = Symbol('lambda')

def apply_eps(h):   # E h
    return u*diff(h, u) + v*diff(h, v) + diff(h, tau)

def apply_D(h, m):  # D^m h = d_tau^m
    return diff(h, tau, m) if m else h

def apply_B(h, n):  # B^n h = (4 d_u d_v)^n h
    return diff(h, u, n, v, n) * 4**n if n else h

# --- S1. transport controls (reproduce item 152 exactly) ---
sub = {x0: (u+v)/2, x1: (u-v)/2, x2: exp(tau)*cos(phi), x3: exp(tau)*sin(phi)}
J = Matrix([[diff(sub[x], c) for c in (u, v, tau, phi)] for x in (x0, x1, x2, x3)])
detJ = simplify(J.det())
assert detJ == -exp(2*tau)/2, detJ
print("PASS det d(x)/d(u,v,tau,phi) = -exp(2*tau)/2")
dens = simplify(exp(-2*tau)/ell**2 * (-detJ) * 2)  # rho * |detJ| against the 1/(2 l^2) convention
assert dens == 1/ell**2, dens
print("PASS rho*|detJ| = 1/(2 ell^2): constant measure (up to the conventional 1/2)")

def pushforward(vec):
    # vector-field pushforward Y^{k'} = sum_k X^k d(chart^{k'})/d x_k, chart as functions of x
    chx = {u: x0 + x1, v: x0 - x1, tau: log(sqrt(x2**2 + x3**2)), phi: atan2(x3, x2)}
    out = {}
    for ch in (u, v, tau, phi):
        c = 0
        for (xc, Xc) in vec.items():
            c += Xc * diff(chx[ch], xc)
        c = simplify(c)
        if c != 0:
            out[ch] = c
    return out

inv = {x0: (u+v)/2, x1: (u-v)/2, x2: exp(tau)*cos(phi), x3: exp(tau)*sin(phi)}
pfin = lambda vec: {k: simplify(val.subs(inv)) for k, val in pushforward(vec).items()}
assert pfin({x0: x0, x1: x1, x2: x2, x3: x3}) == {u: u, v: v, tau: 1}
assert pfin({x2: x2, x3: x3}) == {tau: 1}
assert pfin({x0: x0, x1: x1}) == {u: u, v: v}
print("PASS eps -> E = u d_u + v d_v + d_tau; W = r d_r -> D = d_tau; eps -> (u d_u + v d_v) + D")

assert simplify(apply_B(apply_eps(f), 1) - apply_eps(apply_B(f, 1)) - 2*apply_B(f, 1)) == 0
assert simplify(apply_eps(apply_B(f, 1)) + 2*apply_B(f, 1) - apply_B(apply_eps(f), 1)) == 0
print("PASS [B,E] = 2B and (E+2)B = BE (item-152 controls reproduced)")

# transpose control: E^t = -E - 2 on constant measure (div E = 2); injected control: -E-1 fails
obs = simplify((-apply_eps(g) - 2*g) - (-apply_eps(g) - 1*g))
assert obs != 0
FIRED += 1
print("FIRED control: rule E^t = -E-1 leaves nonzero residual", obs, "(the true rule E^t=-E-2 is used below and parts-tested)")

# --- S2. G and its formal transpose; integration-by-parts verification ---
def G_apply(h, n, m, lam):
    r = apply_D(h, m)
    r = apply_B(r, n)
    return apply_eps(r) + lam*r

def Gt_apply(h, n, m, lam):
    # (E+lam)^t h = -E h - 2 h + lam h ; (B^n)^t = B^n ; (D^m)^t = (-1)^m D^m
    r = -apply_eps(h) - 2*h + lam*h
    r = apply_B(r, n)
    return ((-1)**m)*apply_D(r, m)

# Independent verification of Gt_apply: formal-transpose identity int (T f) h = int f (T^t h)
# evaluated with h = gp*W, W = Gaussian (Schwartz); the weight sits on ONE side only, as the
# defining identity requires. Exact Gaussian moments: W kills boundary terms identically.
fp = u**3*v**2*tau**4 + u**2*v**3*tau**3 + u*v*tau**2 + u**3*v**3*tau**5 + u**2*v*tau**4 + u**3*v*tau**6
gp = u**2*v**2*tau**4 + u**3*v**2*tau + u*v**3*tau**3 + u*v*tau**2 + u**2*v**2*tau**7 + u**3*v**2*tau**6 + u**2*v**3*tau**5
W = exp(-u**2 - v**2 - tau**2)
def I3(e):
    return integrate(integrate(integrate(expand(e), (u, -oo, oo)), (v, -oo, oo)), (tau, -oo, oo))
def parts_gap(T, Tt):
    return simplify(I3(T(fp)*gp*W - fp*Tt(W*gp)))
for (n, m, lam) in [(1, 2, 2), (2, 4, 3), (1, 0, 2), (0, 3, 5), (1, 1, 2), (2, 2, 1), (2, 1, 3)]:
    assert G_apply(fp, n, m, lam) != 0 and Gt_apply(fp, n, m, lam) != 0
    g0 = parts_gap(lambda h: G_apply(h, n, m, lam), lambda h: Gt_apply(h, n, m, lam))
    assert g0 == 0, (n, m, lam, g0)
    # tooth (a): wrong drift E^t = -E-1
    wa = lambda h: ((-1)**m)*apply_D(apply_B(-(apply_eps(h)) - 1*h + lam*h, n), m)
    ga = parts_gap(lambda h: G_apply(h, n, m, lam), wa)
    assert ga != 0, (n, m, lam, ga)
    FIRED += 1
    print("FIRED control n=%d m=%d lam=%s: correct transpose gap=0, E^t=-E-1 gap=%s" % (n, m, lam, ga))
    # tooth (b): B^t = -B (only meaningful when n >= 1)
    if n >= 1:
        wc = lambda h: ((-1)**m)*apply_D((-1)*apply_B(-(apply_eps(h)) - 2*h + lam*h, n), m)
        gc = parts_gap(lambda h: G_apply(h, n, m, lam), wc)
        assert gc != 0, (n, m, lam, gc)
        FIRED += 1
        print("FIRED control n=%d m=%d lam=%s: B^t=-B gap=%s" % (n, m, lam, gc))
    # tooth (c): drop (-1)^m on D^m (meaningful only for odd m; vacuous by parity for even m)
    if m % 2 == 1:
        wd = lambda h: apply_D(apply_B(-(apply_eps(h)) - 2*h + lam*h, n), m)
        gd = parts_gap(lambda h: G_apply(h, n, m, lam), wd)
        assert gd != 0, (n, m, lam, gd)
        FIRED += 1
        print("FIRED control n=%d m=%d lam=%s: dropped (-1)^m on D^m gap=%s" % (n, m, lam, gd))
print("PASS transpose rule G^t h = (-1)^m D^m B^n ((lambda-2-E)h) verified by parts on Schwartz data")

# --- S3. symmetry classes: skew defect G^t+G and symmetric defect G^t-G ---
def skewdef(h, n, m, lam):
    return expand(Gt_apply(h, n, m, lam) + G_apply(h, n, m, lam))

def symdef(h, n, m, lam):
    return expand(Gt_apply(h, n, m, lam) - G_apply(h, n, m, lam))

def pred_skew_odd(h, n, m):        # 2 B^n D^m (E + 1 - n)
    r = apply_eps(h) + (1-n)*h
    return expand(2*apply_D(apply_B(r, n), m))

def pred_skew_even(h, n, m, lam):  # 2 (lam - n - 1) B^n D^m
    return expand(2*(lam - n - 1)*apply_D(apply_B(h, n), m))

def pred_sym_odd(h, n, m, lam):    # 2 (n + 1 - lam) B^n D^m
    return expand(2*(n + 1 - lam)*apply_D(apply_B(h, n), m))

ODD = [(1, 1), (1, 3), (2, 1), (2, 5), (3, 1), (0, 1), (0, 3)]
EVEN = [(1, 0), (1, 2), (2, 0), (2, 4), (0, 2)]

for (n, m) in ODD:
    for L in (2, 3, Rational(1, 2), lbda):
        assert simplify(skewdef(f, n, m, L) - pred_skew_odd(f, n, m)) == 0, (n, m, L)
        assert simplify(symdef(f, n, m, L) - pred_sym_odd(f, n, m, L)) == 0, (n, m, L)
    print("PASS odd m=%d n=%d: G^t+G = 2B^nD^m(E+1-n) [never skew]; G^t-G = 2(n+1-lambda)B^nD^m" % (m, n))

for (n, m) in EVEN:
    assert simplify(skewdef(f, n, m, lbda) - pred_skew_even(f, n, m, lbda)) == 0
    assert skewdef(f, n, m, n+1) == 0                      # skew exactly at lambda = n+1
    assert simplify(symdef(f, n, m, lbda)) != 0            # never symmetric (E-term coefficient -2)
print("PASS even m: skew iff lambda = n+1; never symmetric (m=0: item-152 class reproduced)")

assert skewdef(f, 1, 0, 2) == 0
d1 = skewdef(f, 1, 0, 1)
assert d1 != 0
FIRED += 1
print("FIRED control: undressed n=1 m=0: lambda=2 defect = 0 (item-152 lambda=n+1 control); lambda=1 residual", d1)

# odd m: symmetric exactly at lambda = n+1, and never skew for any lambda
for (n, m) in ODD:
    assert symdef(f, n, m, n+1) == 0, (n, m)
ds = symdef(f, 1, 1, 3)
assert ds != 0
FIRED += 1
print("FIRED control: odd n=1 m=1 symmetric at lambda=2; lambda=3 symmetric residual", ds)
h0 = exp(-u**2 - v**2 - tau**2)
assert simplify(skewdef(h0, 1, 1, lbda)) != 0 and simplify(skewdef(h0, 1, 1, 0)) != 0
wrong = expand(2*apply_D(apply_B(apply_eps(f) - (1+1)*f, 1), 1))
assert simplify(skewdef(f, 1, 1, 5) - wrong) != 0
FIRED += 1
print("FIRED control: odd skew defect nonzero on a Gaussian (lambda-independent) and != 2B^nD^m(E-(n+1))")

# odd m never skew at lambda = n+1 either (dichotomy is in m, not in lambda):
assert simplify(skewdef(h0, 2, 1, 3)) != 0 and simplify(skewdef(h0, 0, 1, 1)) != 0
# even m never symmetric at lambda = n+1:
assert simplify(symdef(h0, 1, 0, 2)) != 0 and simplify(symdef(h0, 2, 2, 3)) != 0
print("PASS dichotomy: at lambda=n+1 even m is skew, odd m is symmetric; neither crosses over")
print("FIRED=%d ; ALL STAGE-0 CHECKS PASS" % FIRED)
