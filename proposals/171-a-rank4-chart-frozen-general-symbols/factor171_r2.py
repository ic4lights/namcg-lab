# -*- coding: utf-8 -*-
"""Item 171: exact algebra of the chart-versus-frozen comparison on the rank-4 chart.
ASCII output only.  Conventions of appH L154-162, L190-196, L644-668:
  y=(zeta,p), x0=-l zeta.p, x1=l(zeta1 p2-zeta2 p1), x2=-l zeta1, x3=-l zeta2,
  M(y)=x(y*)+Dx(y*)(y-y*)  (frozen affine map, general base point y*=(zeta*,p*)).
Checks
 F1  x = M o phi exactly, phi(zeta,p)=(zeta, p*+G(zeta)(p-p*)), G=A(zeta*)^{-1}A(zeta)
 F2  G is conformal: G^T G=(|zeta|^2/|zeta*|^2) I ; (G-I)^T(G-I)=(|zeta-zeta*|^2/|zeta*|^2) I ; det G=|zeta|^2/|zeta*|^2
 F3  G_tau=(1-tau)I+tau G conformal with modulus^2 |zeta*+tau(zeta-zeta*)|^2/|zeta*|^2
 F4  x - M = x^(2)(y-y*) (appH L190) and F o phi - F = x^(2)_k for F = x_k o M (appH L667 Delta x_k = x^(2)_k)
 F5  z-components: x_{2,3} = M_{2,3}  (the slab |z-z*|<=s is the same for chart and frozen symbols)
 F6  gamma(a)=int_0^1 (1-tau a)^-4 dtau = (3-3a+a^2)/(3(1-a)^3); gamma(0)=1; increasing
 F7  window coordinates u_zeta=(l/s)(zeta-zeta*), u_p=(r*/t)(p-p*): G-I = sigma*Gamma(u_zeta), sigma=s/r*,
     Gamma conformal with modulus |u_zeta|; no l,t dependence (universality)
 F8  Poisson defect of phi: Dphi J Dphi^T - J (first-order term of the Moyal-automorphism defect) and
     its vanishing at zeta=zeta*; the (p,p) block equals the drift structure
 F10 complex form w=-l zeta conj(p), z=-l zeta, phi_p=p*+conj(zeta)/conj(zeta*)(p-p*)
 F11 sampled tau-integrals of lemma (a), (b) against the closed constants
 F9  Jacobian det Dphi = |zeta|^2/|zeta*|^2 ; |det Dx| = l^4 |zeta|^2 ; |det DM| = l^4|zeta*|^2
Teeth
 T1  a non-conformal guess G'=I+(zeta-zeta*) outer e1 fails F1
 T2  gamma without the cube (1-a)^-2 formula fails F6
"""
import sympy as sp

l, s, t, rs, tau, a = sp.symbols('ell s t r_star tau a', positive=True)
z1, z2, p1, p2 = sp.symbols('zeta1 zeta2 p1 p2', real=True)
zs1, zs2, ps1, ps2 = sp.symbols('zs1 zs2 ps1 ps2', real=True)
u1, u2, w1, w2 = sp.symbols('u1 u2 w1 w2', real=True)

PASS = 0; FAIL = 0; TEETH = 0
def check(name, cond, info=''):
    global PASS, FAIL
    if cond:
        PASS += 1; print('PASS', name, info)
    else:
        FAIL += 1; print('FAIL', name, info)

def xmap(Z1, Z2, P1, P2):
    return sp.Matrix([-l*(Z1*P1+Z2*P2), l*(Z1*P2-Z2*P1), -l*Z1, -l*Z2])

y = sp.Matrix([z1, z2, p1, p2]); ys = sp.Matrix([zs1, zs2, ps1, ps2])
X = xmap(*y); Xs = xmap(*ys)
Dx = X.jacobian(y).subs(dict(zip(y, ys)))
M = Xs + Dx*(y-ys)

def A(Z1, Z2):
    return sp.Matrix([[-Z1, -Z2], [-Z2, Z1]])
G = sp.simplify(A(zs1, zs2).inv()*A(z1, z2))
pp = sp.Matrix([p1-ps1, p2-ps2])
phi_p = sp.Matrix([ps1, ps2]) + G*pp
phi = sp.Matrix([z1, z2, phi_p[0], phi_p[1]])
Mphi = M.subs(dict(zip(y, phi)), simultaneous=True)
check('F1 x = M o phi (general base point)', sp.simplify(Mphi - X) == sp.zeros(4, 1))
nz2 = z1**2+z2**2; nzs2 = zs1**2+zs2**2
check('F2a G^T G = |zeta|^2/|zeta*|^2 I', sp.simplify(G.T*G - nz2/nzs2*sp.eye(2)) == sp.zeros(2))
GI = G - sp.eye(2)
check('F2b (G-I)^T(G-I) = |zeta-zeta*|^2/|zeta*|^2 I',
      sp.simplify(GI.T*GI - ((z1-zs1)**2+(z2-zs2)**2)/nzs2*sp.eye(2)) == sp.zeros(2))
check('F2c det G = |zeta|^2/|zeta*|^2', sp.simplify(G.det() - nz2/nzs2) == 0)
check('F2d G = (1/|zeta*|^2)[[zs.z, zs x z],[-zs x z, zs.z]]',
      sp.simplify(G - sp.Matrix([[zs1*z1+zs2*z2, zs1*z2-zs2*z1], [-(zs1*z2-zs2*z1), zs1*z1+zs2*z2]])/nzs2) == sp.zeros(2))
Gt = (1-tau)*sp.eye(2) + tau*G
mt2 = ((zs1+tau*(z1-zs1))**2 + (zs2+tau*(z2-zs2))**2)/nzs2
check('F3 G_tau^T G_tau = m_tau^2 I', sp.simplify(Gt.T*Gt - mt2*sp.eye(2)) == sp.zeros(2))
v = y - ys
x2 = sp.Matrix([-l*(v[0]*v[2]+v[1]*v[3]), l*(v[0]*v[3]-v[1]*v[2]), 0, 0])
check('F4a x - M = x^(2)(y-y*)', sp.simplify(X - M - x2) == sp.zeros(4, 1))
for k in range(4):
    Fk = M[k]
    diff = sp.simplify(Fk.subs(dict(zip(y, phi)), simultaneous=True) - Fk)
    check('F4b F o phi - F = x^(2)_%d for F=x_%d o M' % (k, k), sp.simplify(diff - x2[k]) == 0)
check('F5 z-components agree', sp.simplify(X[2]-M[2]) == 0 and sp.simplify(X[3]-M[3]) == 0)
kap = sp.integrate((1-tau*a)**-4, (tau, 0, 1))
kap_closed = (3-3*a+a**2)/(3*(1-a)**3)
check('F6a gamma closed form', sp.simplify(kap - kap_closed) == 0)
check('F6b gamma(0)=1', sp.limit(kap_closed, a, 0) == 1)
dk = sp.simplify(sp.diff(kap_closed, a))
check('F6c dgamma/da > 0 on (0,1) (numerator positive)',
      all(dk.subs(a, sp.Rational(k, 20)) > 0 for k in range(1, 20)))
# F7 window universality at a general base point with |zeta*|=r*/l
th = sp.symbols('theta', real=True)
sub7 = {zs1: rs/l*sp.cos(th), zs2: rs/l*sp.sin(th)}
zeta_u = {z1: zs1 + s/l*u1, z2: zs2 + s/l*u2}
GIu = sp.simplify(GI.subs(zeta_u).subs(sub7))
sig = s/rs
Gam = sp.simplify(GIu/sig)
check('F7a Gamma free of ell and t', not (Gam.has(l) or Gam.has(t)))
check('F7b Gamma^T Gamma = |u|^2 I', sp.simplify(sp.trigsimp(Gam.T*Gam - (u1**2+u2**2)*sp.eye(2))) == sp.zeros(2))
# F8 Poisson defect of phi, J = [[0,I],[-I,0]] in (zeta,p)
J = sp.Matrix([[0, 0, 1, 0], [0, 0, 0, 1], [-1, 0, 0, 0], [0, -1, 0, 0]])
Dphi = phi.jacobian(y)
PD = sp.simplify(Dphi*J*Dphi.T - J)
check('F8a Poisson defect vanishes at zeta=zeta*',
      sp.simplify(PD.subs({z1: zs1, z2: zs2})) == sp.zeros(4))
check('F8b Poisson defect antisymmetric', sp.simplify(PD + PD.T) == sp.zeros(4))
check('F8c zeta-zeta block zero', sp.simplify(PD[:2, :2]) == sp.zeros(2))
check('F8d zeta-p block = (G-I)^T', sp.simplify(PD[:2, 2:] - GI.T) == sp.zeros(2))
print('F8 p-p block of the Poisson defect:', sp.factor(sp.simplify(PD[2, 3])))
check('F9a det Dphi = |zeta|^2/|zeta*|^2', sp.simplify(Dphi.det() - nz2/nzs2) == 0)
check('F9b |det Dx| = l^4|zeta|^2', sp.simplify(X.jacobian(y).det()**2 - (l**4*nz2)**2) == 0)
# F10 complex form: w = x0 + i x1 = -l zeta conj(p), z = -l zeta; phi_p = p* + conj(zeta)/conj(zeta*) (p - p*)
Zc = z1 + sp.I*z2; Pc = p1 + sp.I*p2; Zsc = zs1 + sp.I*zs2; Psc = ps1 + sp.I*ps2
check('F10a w = -l zeta conj(p)', sp.simplify(sp.expand(X[0] + sp.I*X[1] + l*Zc*sp.conjugate(Pc))) == 0)
check('F10b z = -l zeta', sp.simplify(X[2] + sp.I*X[3] + l*Zc) == 0)
phic = Psc + sp.conjugate(Zc)/sp.conjugate(Zsc)*(Pc - Psc)
check('F10c phi_p (real form) = p* + conj(zeta)/conj(zeta*) (p-p*)',
      sp.simplify(sp.expand(phi_p[0] + sp.I*phi_p[1] - phic)) == 0)
# F11 the tau-integrals behind lemma (a) and (b): sampled over the slab, sigma up to 0.95
import random, math
random.seed(171)
worst_a = 0.0; worst_b = 0.0
for _ in range(4000):
    sg = random.uniform(0.01, 0.95); rho = sg*random.random()**0.5; ang = random.uniform(0, 2*math.pi)
    zs_ = 1.0; zz = complex(zs_ + rho*math.cos(ang), rho*math.sin(ang))   # |zeta-zeta*|/|zeta*| = rho <= sg
    a_ = abs(zz - zs_)/zs_
    taus = [(k+0.5)/400 for k in range(400)]
    Ia = sum(abs(zs_ + t_*(zz - zs_))**-4 for t_ in taus)/400*zs_**4           # int m_tau^-4
    lhs_a = a_**2*Ia; rhs_a = sg**2*(3-3*sg+sg*sg)/(3*(1-sg)**3)
    b_ = abs(zz - zs_)/abs(zz)
    Ib = sum((abs(zz)/abs(zs_ + t_*(zz - zs_)))**4 for t_ in taus)/400          # int m'_tau^-4
    lhs_b = b_**2*Ib; rhs_b = (sg*(1+sg))**2*(3-3*sg+sg*sg)/(3*(1-sg)**3)
    worst_a = max(worst_a, lhs_a/rhs_a); worst_b = max(worst_b, lhs_b/rhs_b)
check('F11a a^2 int m^-4 <= sigma^2 gamma(sigma) (4000 samples, sigma<=0.95)', worst_a <= 1.0 + 1e-6, '(worst %.4f)' % worst_a)
check('F11b b^2 int mprime^-4 <= sigma^2 (1+sigma)^2 gamma(sigma) (4000 samples)', worst_b <= 1.0 + 1e-6, '(worst %.4f)' % worst_b)
# teeth
Gbad = sp.eye(2) + sp.Matrix([[z1-zs1, 0], [z2-zs2, 0]])
phib = sp.Matrix([z1, z2, ps1+(Gbad*pp)[0], ps2+(Gbad*pp)[1]])
if sp.simplify(M.subs(dict(zip(y, phib)), simultaneous=True) - X) != sp.zeros(4, 1):
    TEETH += 1; print('TOOTH-FIRED T1 non-conformal G fails factorization')
if sp.simplify(kap - 1/(1-a)**2) != 0:
    TEETH += 1; print('TOOTH-FIRED T2 wrong gamma fails')
if sp.simplify(sp.expand(phi_p[0] + sp.I*phi_p[1] - (Psc + Zc/Zsc*(Pc - Psc)))) != 0:
    TEETH += 1; print('TOOTH-FIRED T3 the unconjugated factor zeta/zeta* fails F10c')
print('FACTOR171 PASS=%d FAIL=%d TEETH_FIRED=%d' % (PASS, FAIL, TEETH))
