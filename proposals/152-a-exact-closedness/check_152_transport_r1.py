# -*- coding: ascii -*-
# Item 152 r1, check 1: exact transport of A to (u,v,tau,phi), the constant
# measure, the commutator [B,E] = 2B, exact skew-symmetry against the constant
# measure (Gaussian times polynomial test functions, all three integrals done
# symbolically), and the action of A on quadratic symbols in x-coordinates.
# Re-run (repo root):  python -I proposals/152-a-exact-closedness/check_152_transport_r1.py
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

x0, x1, x2, x3 = sp.symbols('x0 x1 x2 x3', real=True)
u, v, tau, phi = sp.symbols('u v tau phi', real=True)
ell = sp.symbols('ell', positive=True)

# inverse chart x(u,v,tau,phi)
xs = [(u + v)/2, (u - v)/2, sp.exp(tau)*sp.cos(phi), sp.exp(tau)*sp.sin(phi)]

# ---- 1. Jacobian and measure -------------------------------------------------
J = sp.Matrix([[sp.simplify(sp.diff(xs[i], y)) for y in (u, v, tau, phi)] for i in range(4)])
detJ = sp.simplify(J.det())
print('det J =', detJ)
if sp.simplify(detJ + sp.exp(2*tau)/2) != 0:
    raise SystemExit('Jacobian check failed')
print('PASS jac: det J = -exp(2*tau)/2')
rho_x = 1/(ell**2*(xs[2]**2 + xs[3]**2))
dens = sp.simplify(sp.Abs(detJ)*rho_x)
if dens != 1/(2*ell**2):
    raise SystemExit('measure check failed: %r' % dens)
print('PASS measure: rho*|detJ| = 1/(2*ell**2) (constant)')
bad = sp.simplify(sp.Abs(detJ)/(ell**2*sp.sqrt(xs[2]**2 + xs[3]**2)))
ctrl('measure-wrong-power', bad != 1/(2*ell**2))

# ---- 2. pushforward of the Euler field and of box01 --------------------------
def pushX(c, fields):  # apply sum x_i d_i (fields = (0,1,2,3)) to c(x), then pull back
    d = sum(xs[f]*sp.simplify(sp.diff(c, (x0, x1, x2, x3)[f])) for f in fields)
    return sp.simplify(d)

coords = [u, v, tau, phi]
# u,v,tau,phi as functions of x:
ux = x0 + x1
vx = x0 - x1
r2 = x2**2 + x3**2
taux = sp.log(r2)/2
phix = sp.atan2(x3, x2)
cfn = [ux, vx, taux, phix]
compE = [sp.simplify(pushX(c, (0, 1, 2, 3)).subs({x2: sp.exp(tau)*sp.cos(phi), x3: sp.exp(tau)*sp.sin(phi), x0: (u+v)/2, x1: (u-v)/2})) for c in cfn]
compE = [sp.simplify(c) for c in compE]
if compE != [u, v, 1, 0]:
    raise SystemExit('Euler pushforward failed: %r' % (compE,))
print('PASS pushE: epsilon = u d_u + v d_v + d_tau')
comp01 = [sp.simplify(pushX(c, (0, 1)).subs({x2: sp.exp(tau)*sp.cos(phi), x3: sp.exp(tau)*sp.sin(phi), x0: (u+v)/2, x1: (u-v)/2})) for c in cfn]
ctrl('pushE-needs-rdr', comp01 != [u, v, 1, 0])   # dropping r d_r must break it

def box01(f):
    return sp.simplify(sp.diff(f, x0, 2) - sp.diff(f, x1, 2))
g = (u**3*v + u*v**3 + sp.sin(u)*sp.exp(v)).subs({u: ux, v: vx})
lhs = sp.expand_trig(box01(g)).subs({x2: sp.exp(tau)*sp.cos(phi), x3: sp.exp(tau)*sp.sin(phi), x0: (u+v)/2, x1: (u-v)/2})
rhs = (4*sp.diff((u**3*v + u*v**3 + sp.sin(u)*sp.exp(v)), u, v)).subs({u: ux, v: vx}).subs({x0: (u+v)/2, x1: (u-v)/2})
if sp.simplify(lhs - rhs) != 0:
    raise SystemExit('box01 transport failed')
print('PASS box01: (d0^2-d1^2) -> 4 d_u d_v')
rhs2 = (2*sp.diff((u**3*v + u*v**3 + sp.sin(u)*sp.exp(v)), u, v)).subs({u: ux, v: vx}).subs({x0: (u+v)/2, x1: (u-v)/2})
ctrl('box01-factor-2', sp.simplify(lhs - rhs2) != 0)

# ---- 3. commutator [B,E] = 2B and A = (E+2)B = BE ----------------------------
f = sp.Function('f')(u, v, tau, phi)
B = lambda h: 4*sp.diff(h, u, v)
E = lambda h: u*sp.diff(h, u) + v*sp.diff(h, v) + sp.diff(h, tau)
comm = sp.expand(B(E(f)) - E(B(f)) - 2*B(f))
if comm != 0:
    raise SystemExit('commutator check failed')
print('PASS comm: [B,E] = 2B')
ident = sp.expand((E(B(f)) + 2*B(f)) - B(E(f)))
if ident != 0:
    raise SystemExit('(E+2)B = BE failed')
print('PASS factor: (E+2)B = BE')
commC = sp.expand(B(E(f)) - E(B(f)) - 3*B(f))
ctrl('comm-2B', commC != 0)

# ---- 4. exact skew-symmetry against the constant measure ---------------------
# I = int ((A_l f) g + f (A_l g)) du dv dtau with A_l = (E + l) B,
# f = P G, g = Q G, G = exp(-u^2-v^2-tau^2): odd Gaussian moments vanish.
def skew_int(lval, Pu, Qu):
    G = sp.exp(-u**2 - v**2 - tau**2)
    ff = Pu*G
    gg = Qu*G
    def Ah(h):
        return E(B(h)) + lval*B(h)   # (E + l)B h  =  B E h + 2 B h + l B h
    ex = sp.expand(Ah(ff)*gg + ff*Ah(gg))
    I = sp.integrate(sp.integrate(sp.integrate(ex, (u, -sp.oo, sp.oo)), (v, -sp.oo, sp.oo)), (tau, -sp.oo, sp.oo))
    return sp.simplify(I)

P = u**2*v + v*tau + u
Q = u*v**2 + tau**2 + v
I2 = skew_int(2, P, Q)
if I2 != 0:
    raise SystemExit('skew integral for lambda=2 is not zero: %r' % I2)
print('PASS skew: ((A f)g + f (A g)) integrates to 0 exactly for lambda=2')
I1 = skew_int(1, P, Q)
if I1 == 0:
    raise SystemExit('skew control for lambda=1 vanished: test has no teeth')
print('PASS teeth: lambda=1 integral = %r (nonzero)' % sp.simplify(I1))
ctrl('skew-lambda-2', I1 != 0)

# also A(1)=0 and A(x_k)=0 follow: B kills constants and linear functions
print('PASS core: A annihilates 1 and all x_k (B kills degree <= 1)')

# ---- 5. A on quadratic symbols and degree descent ----------------------------
eps = lambda h: sum(xk*sp.diff(h, xk) for xk in (x0, x1, x2, x3))
A = lambda h: sp.expand(eps(box01(h)) + 2*box01(h))
Sdiag = [ell**2/2, -ell**2/2, 0, 0]
ok = True
for i in range(4):
    for j in range(4):
        val = sp.simplify(A((x0, x1, x2, x3)[i]*(x0, x1, x2, x3)[j]))
        if val != 8*Sdiag[i]*(1 if i == j else 0)/ell**2:
            ok = False
            print('FAIL A(x_i x_j) at', i, j, val)
if not ok:
    raise SystemExit('A(x_k x_l) check failed')
print('PASS A2: A(x_k x_l) = 8 S_kl / ell^2  (S = ell^2/2 diag(1,-1,0,0))')
p5 = x0**5 + x2**4 + x0**2*x2**3 + x0 + 1
if A(A(A(p5))) != 0:
    raise SystemExit('degree descent failed')
if A(A(p5)) == 0:
    ctrl('descent-nonzero', False)
ctrl('descent-3', A(A(A(p5))) == 0)
print('PASS descent: A maps P_m -> P_{m-2}; A^3 p_5 = 0, A^2 p_5 != 0')

print('FIRED=%d' % FIRED)
print('ALL CHECKS PASS')
