"""Item 276: re-derive the kernel multiplier of the transported commutator of M_g, g(zeta)=zeta_1^2 (appH L1544).
Conventions (appH L1337, L1097): zeta=zeta_1+i zeta_2 complex, q=zeta'/(zeta-zeta'), u=zeta-zeta' (so zeta=(1+q)u,
zeta'=q u). Kernel of [M_g, A] is (g(zeta)-g(zeta'))A(zeta,zeta'); under Y the kernel psi(u)e(q)/|u| is multiplied by
m(u,q)=g((1+q)u)-g(qu)."""
import sympy as sp, random
u1, u2, q1, q2 = sp.symbols('u1 u2 q1 q2', real=True)
u = u1 + sp.I*u2; q = q1 + sp.I*q2
g = lambda z: sp.re(sp.expand(z))**2
m = sp.expand(g((1+q)*u) - g(q*u))
OLD = u1**2*(1+2*q1)
NEW = u1**2*(1+2*q1) - 2*q2*u1*u2
print('m(u,q) =', sp.factor(m))
print('m - NEW =', sp.simplify(m-NEW))                       # expect 0
print('m - OLD =', sp.factor(m-OLD))                         # expect -2*q1... = -2*q2*u1*u2
print('m - g(u) =', sp.factor(m - u1**2))                    # expect 2*u1*(q1*u1-q2*u2) = 2 u1 Re(qu): not identically 0
print('OLD exact iff q2*u1*u2==0:', sp.factor(m-OLD) == -2*q2*u1*u2)
# direct kernel check: zeta=(1+q)u, zeta'=q u, then zeta-zeta'=u and zeta'/(zeta-zeta')=q
zeta = sp.expand((1+q)*u); zetap = sp.expand(q*u)
print('zeta-zeta\' == u:', sp.simplify(zeta-zetap-u) == 0, '; zeta\'/(zeta-zeta\') == q:', sp.simplify(zetap/(zeta-zetap)-q) == 0)
print('g(zeta)-g(zeta\') == m:', sp.simplify(sp.re(zeta)**2 - sp.re(zetap)**2 - m) == 0)
# linear g (X_2, X_3 span): multiplier equals g(u) exactly
for name, gl in (('zeta_1', lambda z: sp.re(sp.expand(z))), ('zeta_2', lambda z: sp.im(sp.expand(z)))):
    print('linear', name, 'transports exactly:', sp.simplify(gl((1+q)*u)-gl(q*u)-gl(u)) == 0)
# numeric teeth: exact rationals; old equality fails, new holds
pt = {u1: sp.Rational(1), u2: sp.Rational(2), q1: sp.Rational(1,3), q2: sp.Rational(1,2)}
zv = complex(1+1/3+0.5j)*complex(1+2j); zpv = complex(1/3+0.5j)*complex(1+2j)
print('teeth point', pt, ': direct', sp.nsimplify(zv.real**2 - zpv.real**2), ' OLD', OLD.subs(pt), ' NEW', NEW.subs(pt), ' m', m.subs(pt))
assert m.subs(pt) == NEW.subs(pt) and m.subs(pt) != OLD.subs(pt)
assert abs(float(m.subs(pt)) - (zv.real**2 - zpv.real**2)) < 1e-12
random.seed(276); fails_old = 0; ok_new = 0
for _ in range(1000):
    a = [random.uniform(-3, 3) for _ in range(4)]
    Z = complex(1+a[2], a[3])*complex(a[0], a[1]); Zp = complex(a[2], a[3])*complex(a[0], a[1])
    d = Z.real**2 - Zp.real**2
    newv = a[0]**2*(1+2*a[2]) - 2*a[3]*a[0]*a[1]; oldv = a[0]**2*(1+2*a[2])
    ok_new += abs(d-newv) < 1e-9; fails_old += abs(d-oldv) > 1e-6
print('random 1000: NEW holds', ok_new, '/1000; OLD fails', fails_old, '/1000')
# special-case check: q2=0 -> OLD exact (the printed form is the q real case)
print('q2=0: m-OLD =', sp.simplify((m-OLD).subs(q2, 0)))
# conclusion: m is not a function of u alone (depends on q), so Y^{-1} ad_{M_g} Y != M_g (x) 1
print('dm/dq1 =', sp.factor(sp.diff(m, q1)), '; dm/dq2 =', sp.factor(sp.diff(m, q2)), '(nonzero => not M_g(x)1)')
print('ALL CHECKS PASS')
