# -*- coding: ascii -*-
# Item 152 r1, check 3: the companion gauges G = (E + n + 1)(box01)^n.
# (a) formal skew-symmetry against the constant measure holds exactly for
#     lambda = n + 1 and fails for lambda = n (teeth), n = 1, 2;
# (b) the fibre equation of (E + n + 1)(box01)^n, transported to (t,y), has
#     explicit solution exp(-(n+1-i sigma)t - nu e^{-2nt}/(2 n 4^n s^n)) F(y)
#     with nu = mu (-1)^{n+1}: verified for n = 1,2,3,4 and for symbolic n;
#     for Re mu = 0 its fibre norm is 2 e^{-2nt}|F|^2, divergent at t -> -oo
#     for every n >= 1: deficiency (0,0) for the whole family.
# Re-run (repo root):  python -I proposals/152-a-exact-closedness/check_152_family_r1.py
import sympy as sp

FIRED = 0
def ctrl(name, ok):
    global FIRED
    if ok:
        FIRED += 1
        print('CTRL-FIRED %s' % name)
    else:
        print('CTRL-DEAD %s' % name)
        raise SystemExit('positive control did not fire: ' + name)

u, v, tau, t, y, s, sigma, mu, b, T, nn = sp.symbols('u v tau t y s sigma mu b T n', real=True)
F = sp.Function('F')
I = sp.I
xn0, xn1, xn2, xn3 = sp.symbols('x0 x1 x2 x3', real=True)

# ---- (a) skew-symmetry condition lambda = n + 1 -------------------------------
def Bn(h, n):
    return sp.diff(h, u, n, v, n)           # (box01/4)^n up to factor 4^n (irrelevant for skewness)
def Eop(h):
    return u*sp.diff(h, u) + v*sp.diff(h, v) + sp.diff(h, tau)
def skew_int(n, lval):
    G = sp.exp(-u**2 - v**2 - tau**2)
    P = u**2*v + v*tau + u + u*v*tau
    Q = u*v**2 + tau**2 + v + u**2*tau
    def Ah(h):
        return Eop(Bn(h, n)) + lval*Bn(h, n)
    ex = sp.expand(Ah(P*G)*Q*G + P*G*Ah(Q*G))
    return sp.simplify(sp.integrate(sp.integrate(sp.integrate(ex, (u, -sp.oo, sp.oo)), (v, -sp.oo, sp.oo)), (tau, -sp.oo, sp.oo)))

for n in (1, 2):
    Iok = skew_int(n, n + 1)
    if Iok != 0:
        raise SystemExit('skew fails at n=%d lambda=%d: %r' % (n, n+1, Iok))
    print('PASS skewfam: lambda = n+1 = %d gives zero defect for n = %d' % (n+1, n))
    Ibad = skew_int(n, n)
    if Ibad == 0:
        raise SystemExit('teeth: lambda = n defect vanished at n=%d' % n)
    ctrl('skewfam-lambda-n', Ibad != 0)

# ---- (b) fibre transport for general n ---------------------------------------
# (4 s e^{2t})^n (d_t + n + 1 - i sigma) psi = nu psi,  nu = mu (-1)^{n+1}
for n in (1, 2, 3, 4):
    nu = mu*(-1)**(n+1)
    psi = sp.exp(-(n + 1 - I*sigma)*t - nu/(2*n*4**n*s**n)*sp.exp(-2*n*t))*F(y)
    res = sp.simplify((4*s*sp.exp(2*t))**n*(sp.diff(psi, t) + (n + 1 - I*sigma)*psi) - nu*psi)
    if res != 0:
        raise SystemExit('family ODE fails at n=%d' % n)
    m2 = sp.simplify(sp.re(-nu.subs(mu, I*b)/(2*n*4**n*s**n)*sp.exp(-2*n*t))*2)
    if m2 != 0:
        raise SystemExit('family modulus fails at n=%d' % n)
    div = sp.limit(sp.integrate(2*sp.exp(-2*n*t), (t, -T, 0)), T, sp.oo)
    if div != sp.oo:
        raise SystemExit('family divergence fails at n=%d' % n)
    print('PASS family n=%d: ODE exact, |exp| = 1 for Re mu = 0, norm diverges at t -> -oo' % n)
psiS = sp.exp(-(nn + 1 - I*sigma)*t - mu*(-1)**(nn+1)/(2*nn*4**nn*s**nn)*sp.exp(-2*nn*t))*F(y)
resS = sp.simplify((4*s*sp.exp(2*t))**nn*(sp.diff(psiS, t) + (nn + 1 - I*sigma)*psiS) - mu*(-1)**(nn+1)*psiS)
if resS != 0:
    raise SystemExit('symbolic-n residual nonzero: %r' % resS)
print('PASS family-nu: residual vanishes for symbolic n (pattern proved, not sampled)')
ctrl('family-exp', sp.simplify((4*s*sp.exp(2*t))**nn*(sp.diff(psiS, t) + (nn + 2 - I*sigma)*psiS) - mu*(-1)**(nn+1)*psiS) != 0)

print('FIRED=%d' % FIRED)
print('ALL CHECKS PASS')
