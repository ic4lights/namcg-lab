# -*- coding: ascii -*-
# Item 152 r1, check 2: the deficiency computation for A in Fourier variables.
# (a) (k,l) -> (t,y) chart: Jacobian and the exact identity k d_k + l d_l = d_t.
# (b) the adjoint equation A psi = mu psi fibered by the dual (sigma) of tau:
#     explicit solution of the first-order fiber equation, verified symbolically;
# (c) the L^2 mechanism: for Re mu = 0 (in particular mu = +-i) the modulus of
#     the mu-exponential is 1 and the t-integral of the fibre norm diverges at
#     t -> -oo, so the only L^2 solution is psi = 0: deficiency (0,0);
# (d) teeth: the killing uses the exact exponent -2t of the measure and the
#     exact coefficient mu/8: breaking either changes the verdict.
# Re-run (repo root):  python -I proposals/152-a-exact-closedness/check_152_deficiency_r1.py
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

t, y, s, sigma, mu, b, T = sp.symbols('t y s sigma mu b T', real=True)
k, l = sp.symbols('k l', positive=True)
F = sp.Function('F')
I = sp.I

# ---- (a) the (t,y) chart -----------------------------------------------------
s1, s2 = sp.symbols('s1 s2', nonzero=True)
kk = s1*sp.exp(t + y)
ll = s2*sp.exp(t - y)
Jm = sp.Matrix([[sp.diff(kk, t), sp.diff(kk, y)], [sp.diff(ll, t), sp.diff(ll, y)]])
dJ = sp.simplify(Jm.det())
if dJ != -2*s1*s2*sp.exp(2*t):
    raise SystemExit('Jacobian (t,y) failed: %r' % dJ)
print('PASS jac2: |d(k,l)/d(t,y)| = 2*exp(2*t)')
tt = sp.log(k*l)/2
yy = sp.log(k/l)/2
Mt = sp.simplify(k*sp.diff(tt, k) + l*sp.diff(tt, l))
My = sp.simplify(k*sp.diff(yy, k) + l*sp.diff(yy, l))
if (Mt, My) != (1, 0):
    raise SystemExit('M = d_t failed')
print('PASS transport: (k d_k + l d_l) t = 1, (k d_k + l d_l) y = 0  =>  M = d_t')
ctrl('transport-t', sp.simplify(k*sp.diff(tt, k) + l*sp.diff(tt, l) - 2) != 0)

# ---- (b) fibre equation and its solution -------------------------------------
# 4 s e^{2t} (d_t + 2 - i sigma) psi = mu psi
psi = sp.exp((-2 + I*sigma)*t - mu/(8*s)*sp.exp(-2*t))*F(y)
res = sp.simplify(4*s*sp.exp(2*t)*(sp.diff(psi, t) + (2 - I*sigma)*psi) - mu*psi)
if res != 0:
    raise SystemExit('fibre ODE residual nonzero: %r' % res)
print('PASS ode: psi = exp((-2+i sigma)t - (mu/8s) exp(-2t)) F(y) solves the fibre equation for all sigma, s = +-1')
psiC = sp.exp((-2 + I*sigma)*t - mu/(16*s)*sp.exp(-2*t))*F(y)
ctrl('ode-coeff', sp.simplify(4*s*sp.exp(2*t)*(sp.diff(psiC, t) + (2 - I*sigma)*psiC) - mu*psiC) != 0)

# ---- (c) modulus and L^2 killing ---------------------------------------------
mod2 = sp.simplify(sp.re((-mu/(8*s)*sp.exp(-2*t)).subs(mu, I*b))*2)
if sp.simplify(mod2) != 0:
    raise SystemExit('modulus check failed')
print('PASS mod: |exp(-(mu/8s)e^{-2t})| = 1 for Re mu = 0 (all sigma, all s)')
mod2r = sp.simplify(sp.re((-mu/(8*s)*sp.exp(-2*t)).subs(mu, 1))*2)
ctrl('mod-real-mu', mod2r != 0)
# fibre norm integrand for Re mu = 0:  |psi|^2 * 2 e^{2t} = 2 e^{-2t} |F(y)|^2
normint = sp.integrate(2*sp.exp(-2*t), (t, -T, 0))
lim = sp.limit(normint, T, sp.oo)
if lim != sp.oo:
    raise SystemExit('divergence check failed: %r' % lim)
print('PASS L2: int_{-T}^{0} 2 e^{-2t} dt -> oo, so F = 0 for any L^2 solution (deficiency (0,0))')
fin = sp.integrate(2*sp.exp(-2*t), (t, 0, sp.oo))
if fin != 1:
    raise SystemExit('finite-end check failed')
print('PASS L2b: the t -> +oo end is integrable; the killing is the t -> -oo end')
# teeth: with the wrong measure exponent the divergence disappears:
wrongint = sp.limit(sp.integrate(2*sp.exp(2*t)*sp.exp(-4*t)*sp.exp(4*t), (t, -T, 0)), T, sp.oo)
ctrl('killing-exponent', wrongint != sp.oo)

# sigma-independence: residual (b) held with symbolic sigma; in particular:
res0 = sp.simplify(res.subs(sigma, 0))
if res0 != 0:
    raise SystemExit('sigma=0 fibre failed')
print('PASS sigma0: the bad set sigma = 0 is covered (no division by sigma anywhere)')

print('FIRED=%d' % FIRED)
print('ALL CHECKS PASS')
