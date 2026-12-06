# -*- coding: utf-8 -*-
"""Item 176 symbolic checks (sympy).  Run from the repo root:
    python proposals/176-a-rank4-dm-second-quantization/dm176_sym.py
Operators of the rank-4 realization on functions psi(z1,z2) (zeta=(z1,z2)), ell>0:
    E0 = zeta.grad + 1, E2 = i z1, X_k = i ell E_k, so X0 = i ell (zeta.grad+1), X2 = -ell z1.
Checks (each with a positive control that must FAIL when the claim is perturbed):
 S1 [X0,X2] = i ell X2 and T(a) X0 T(a)^* = X0 - a X2, T(a)=exp(-i a X2/ell)=mult. by exp(i a z1)
 S2 log Delta_{T(a)L} - log Delta_L = 2 pi a P, P=-X2/ell  (log Delta_L = 2 pi X0/ell)
 S3 Borchers relation Delta^{it} T(a) Delta^{-it} = T(e^{-2 pi t} a) on psi; J T(a) J = T(-a); J_N J_M = T(2)
 S4 test-function side: E0 ~f = -~(x f'), (-i d/dz1|_w) ~g = ~(x g), hence ~(x^2 f') = i z1^{-1}(E0-1)E0 ~f
    (integrand identities; ~f(z1) = int f(x) e^{i x z1} dx), and d/dz1|_w = z1^{-1}(E0-1) on psi=u(z1,z2/z1)
 S5 interval generator: log Delta_(0,c) = 2 pi X0/ell - (2 pi/(c ell)) X2^{-1} X0 (X0 - i ell),
    checked as the operator that maps ~f to -2 pi i ~( x(1-x/c) f' )
 S6 sl(2,R): P=-X2/ell, D=X0/ell, C=X2^{-1}X0(X0-i ell)/ell; [D,P]=iP, [D,C]=-iC, [P,C]=2iD; C formally symmetric
"""
import sympy as sp

z1, z2, ell, a, t, x, c, s = sp.symbols('z1 z2 ell a t x c s', real=True)
I = sp.I
psi = sp.Function('psi')(z1, z2)

def E0(F): return z1*sp.diff(F, z1) + z2*sp.diff(F, z2) + F
def X0(F): return I*ell*E0(F)
def X2(F): return -ell*z1*F
def X2inv(F): return -F/(ell*z1)
def T(a_, F): return sp.exp(I*a_*z1)*F
def Dit(t_, F):   # Delta_L^{it} = exp(2 pi i t X0/ell) = exp(-2 pi t E0): psi -> e^{-2pi t} psi(e^{-2 pi t} zeta)
    lam = sp.exp(-2*sp.pi*t_)
    return lam*F.subs({z1: lam*z1, z2: lam*z2}, simultaneous=True)
def J(F): return sp.conjugate(F)
ok = True
def check(name, expr, ctrl):
    global ok
    e = sp.simplify(expr); cc = sp.simplify(ctrl)
    res = (e == 0) and (cc != 0)
    ok &= res
    print('%-58s %s   (control nonzero: %s)' % (name, 'PASS' if e == 0 else 'FAIL: %s' % e, cc != 0))

# S1
check('S1 [X0,X2] = i ell X2', X0(X2(psi)) - X2(X0(psi)) - I*ell*X2(psi),
      X0(X2(psi)) - X2(X0(psi)) + I*ell*X2(psi))
lhs = T(a, X0(T(-a, psi)))
check('S1 T(a) X0 T(a)^* = X0 - a X2', lhs - (X0(psi) - a*X2(psi)), lhs - (X0(psi) + a*X2(psi)))
# S2: log Delta_{T(a)L} = T(a) log Delta_L T(a)^*  (unitary covariance of modular data)
logDN = 2*sp.pi/ell*T(a, X0(T(-a, psi)))
logDM = 2*sp.pi/ell*X0(psi)
check('S2 log D_N - log D_M = 2 pi a P, P=-X2/ell', logDN - logDM - 2*sp.pi*a*(-X2(psi)/ell),
      logDN - logDM + 2*sp.pi*a*(-X2(psi)/ell))
# S3 Borchers relation with explicit actions
f0 = sp.Function('g')(z1, z2)
lhs = Dit(t, T(a, Dit(-t, f0)))
check('S3 Delta^{it} T(a) Delta^{-it} = T(e^{-2pi t} a)', lhs - T(sp.exp(-2*sp.pi*t)*a, f0),
      lhs - T(sp.exp(2*sp.pi*t)*a, f0))
# J on functions of real variables with the T factor: conj(e^{i a z1} g) = e^{-i a z1} conj(g)
check('S3 J T(a) J = T(-a)', J(T(a, J(f0))) - T(-a, f0), J(T(a, J(f0))) - T(a, f0))
# J_N = T(1) J T(1)^*;  J_N J_M = T(2)
JN = lambda F: T(1, J(T(-1, F)))
check('S3 J_N J_M = T(2)', JN(J(f0)) - T(2, f0), JN(J(f0)) - T(1, f0))
# S4 integrand identities for ~f(z1) = int f(x) e^{i x z1} dx (boundary terms vanish for compact support)
f = sp.Function('f')(x)
k = sp.exp(I*x*z1)
# E0 acting on ~f (a function of z1 only) is z1 d/dz1 + 1 under the integral: (1 + i x z1) e^{i x z1} f
lhs_int = (1 + I*x*z1)*k*f          # integrand of E0 ~f
rhs_int = -x*sp.diff(f, x)*k        # integrand of -~(x f')
check("S4 E0 ~f = -~(x f') (integrand mod total x-derivative)",
      lhs_int - rhs_int - sp.diff(x*f*k, x), lhs_int + rhs_int - sp.diff(x*f*k, x))
# (-i d/dz1) e^{i x z1} = x e^{i x z1}
check('S4 (-i d/dz1) ~g = ~(x g)', -I*sp.diff(k, z1) - x*k, -I*sp.diff(k, z1) + x*k)
W = sp.Symbol('W', real=True)
for uu in (sp.exp(-z1**2)*W**3 + sp.sin(z1*W), z1**3*sp.cos(W) + sp.log(1 + z1**2*W**2)):
    F = uu.subs(W, z2/z1)
    dz1_w = sp.diff(uu, z1).subs(W, z2/z1)
    check('S4 d/dz1|_w = z1^{-1}(E0-1) on u(z1,z2/z1)', (E0(F) - F)/z1 - dz1_w, (E0(F) + F)/z1 - dz1_w)
# hence ~(x^2 f') = (-i d/dz1|_w) ~(x f') = (-i d/dz1|_w)(-E0 ~f) = i z1^{-1}(E0-1)E0 ~f  (operator identity)
G = sp.Function('G')(z1, z2)
op1 = -I*(E0(-E0(G)) - (-E0(G)))/z1
op2 = I*(E0(E0(G)) - E0(G))/z1
check('S4 (-i z1^{-1}(E0-1))(-E0) = i z1^{-1}(E0-1)E0', op1 - op2, op1 + op2)
# S5 interval (0,c): flow x -> phi^{-1}(e^{2 pi t} phi(x)), phi(x)=x/(c-x); generator 2 pi x(1-x/c) d/dx
phi = x/(c - x)
vf = sp.simplify(phi/sp.diff(phi, x))
check('S5 phi/phi\' = x(1-x/c)', vf - x*(1 - x/c), vf - x*(1 + x/c))
# Delta_K^{it} ~f = ~(f o psi_t) => i log Delta_K ~f = 2 pi ~(x(1-x/c) f') = 2 pi[-E0 - (1/c) i z1^{-1}(E0-1)E0] ~f
Gam = -E0(G) - (1/c)*I*(E0(E0(G)) - E0(G))/z1
logDK_from_flow = -2*sp.pi*I*Gam
logDK_matrix = 2*sp.pi/ell*X0(G) - 2*sp.pi/(c*ell)*X2inv(X0(X0(G)) - I*ell*X0(G))
check('S5 log D_(0,c) = 2pi X0/ell - 2pi/(c ell) X2^{-1}X0(X0-i ell)', logDK_from_flow - logDK_matrix,
      logDK_from_flow - (2*sp.pi/ell*X0(G) + 2*sp.pi/(c*ell)*X2inv(X0(X0(G)) - I*ell*X0(G))))
# c -> oo limit recovers log Delta_L
check('S5 c->oo limit gives log Delta_L = 2pi X0/ell', sp.limit(logDK_matrix, c, sp.oo) - 2*sp.pi/ell*X0(G),
      sp.limit(logDK_matrix, c, sp.oo) + 2*sp.pi/ell*X0(G))
# S6 sl(2,R)
P = lambda F: -X2(F)/ell
D = lambda F: X0(F)/ell
C = lambda F: X2inv(X0(X0(F)) - I*ell*X0(F))/ell
com = lambda A, B, F: A(B(F)) - B(A(F))
check('S6 [D,P] = i P', com(D, P, G) - I*P(G), com(D, P, G) + I*P(G))
check('S6 [D,C] = -i C', com(D, C, G) + I*C(G), com(D, C, G) - I*C(G))
check('S6 [P,C] = 2 i D', com(P, C, G) - 2*I*D(G), com(P, C, G) + 2*I*D(G))
# formal symmetry of C on L^2(R^2): X0, X2 symmetric => C^* = (X0+i ell)X0 X2^{-1}; compare with C
Cstar = lambda F: (X0(X0(X2inv(F))) + I*ell*X0(X2inv(F)))/ell
check('S6 C formally symmetric: (X0+i ell)X0X2^{-1} = X2^{-1}X0(X0-i ell)', Cstar(G) - C(G),
      Cstar(G) - X2inv(X0(X0(G)) + I*ell*X0(G))/ell)
# logDelta_(0,1) in sl(2) basis: log D_(0,c) = 2 pi (D - C/c)
check('S6 log D_(0,c) = 2pi(D - C/c)', logDK_matrix - 2*sp.pi*(D(G) - C(G)/c),
      logDK_matrix - 2*sp.pi*(D(G) + C(G)/c))
print('ALL SYMBOLIC CHECKS PASS' if ok else 'SOME CHECK FAILED')
