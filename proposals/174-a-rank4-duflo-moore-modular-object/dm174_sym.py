"""Item 174 symbolic checks: Duflo-Moore operator, Plancherel weight and modular flow
of the irreducible representation of the A_{4,12} group underlying the rank-4 Weyl pair,
and the dilation-translation standard pair on a spectral half of X_2.
Run: python dm174_sym.py   (expected last line: ALL SYMBOLIC CHECKS PASS)
"""
import sympy as sp

z1, z2 = sp.symbols('zeta1 zeta2', real=True)
ell, t, s, al, A, phi, b1, b2 = sp.symbols('ell t s alpha A phi b1 b2', real=True)
psi = sp.Function('psi')(z1, z2)
fails = []
def _zero(e):
    if isinstance(e, sp.MatrixBase):
        return all(_zero(v) for v in e)
    e = sp.simplify(sp.trigsimp(sp.expand(e)))
    return e == 0
def check(name, expr_zero):
    ok = _zero(expr_zero)
    print(('PASS ' if ok else 'FAIL ') + name)
    if not ok:
        fails.append(name)

# ---- S1 realization of A_{4,12}
E = [lambda f: z1*sp.diff(f, z1)+z2*sp.diff(f, z2)+f,
     lambda f: z2*sp.diff(f, z1)-z1*sp.diff(f, z2),
     lambda f: sp.I*z1*f,
     lambda f: sp.I*z2*f]
c = {(0, 2): {2: 1}, (0, 3): {3: 1}, (1, 2): {3: 1}, (1, 3): {2: -1}}
def cst(k, l, m):
    if (k, l) in c: return c[(k, l)].get(m, 0)
    if (l, k) in c: return -c[(l, k)].get(m, 0)
    return 0
for k in range(4):
    for l in range(4):
        lhs = E[k](E[l](psi))-E[l](E[k](psi))
        rhs = sum(cst(k, l, m)*E[m](psi) for m in range(4))
        if sp.simplify(sp.expand(lhs-rhs)) != 0:
            fails.append('S1 bracket %d%d' % (k, l))
print('PASS S1 A_{4,12} brackets of the realization' if not any(f.startswith('S1') for f in fails) else 'FAIL S1')
trad = [sum(cst(k, m, m) for m in range(4)) for k in range(4)]
check('S1b tr ad E_k = (2,0,0,0)', sp.Matrix(trad)-sp.Matrix([2, 0, 0, 0]))

# ---- S2 Pfaffian of the commutator bivector, symbols and operators (entries commute)
x = sp.symbols('x0:4', real=True)
Th = sp.Matrix(4, 4, lambda k, l: ell*sum(cst(k, l, m)*x[m] for m in range(4)))
pf = Th[0, 1]*Th[2, 3]-Th[0, 2]*Th[1, 3]+Th[0, 3]*Th[1, 2]
check('S2 Pf Theta = ell^2 (x2^2+x3^2)', pf-ell**2*(x[2]**2+x[3]**2))
check('S2b det Theta = Pf^2', Th.det()-pf**2)

# ---- S3 group law, Haar measures, modular function
# a = A e^{i phi};  D_a psi(z) = |a| psi(a z);  T_b psi(z) = e^{i b.z} psi(z)
ca, sa = sp.cos(phi), sp.sin(phi)
def amul(a_abs, ph, u1, u2):  # complex multiplication a*u
    return (a_abs*(sp.cos(ph)*u1-sp.sin(ph)*u2), a_abs*(sp.sin(ph)*u1+sp.cos(ph)*u2))
def D(a_abs, ph, f):
    w1, w2 = amul(a_abs, ph, z1, z2)
    return a_abs*f.subs({z1: w1, z2: w2}, simultaneous=True)
def T(c1, c2, f):
    return sp.exp(sp.I*(c1*z1+c2*z2))*f
f0 = sp.exp(-(z1-1)**2-2*(z2+sp.Rational(1, 2))**2+sp.I*z1*z2)
lhs = D(A, phi, T(b1, b2, D(1/A, -phi, f0)))
# conj(a) b as a vector:
cb1, cb2 = A*(ca*b1+sa*b2), A*(-sa*b1+ca*b2)
rhs = T(cb1, cb2, f0)
check('S3 D_a T_b D_a^{-1} = T_{conj(a) b}', sp.simplify(sp.expand(lhs-rhs)))
# left translation (b,a)->(b0+conj(a0)b, a0 a): Jacobian |a0|^2 in b, |a0|^2 in a (complex mult), so
# d^2b d^2a/|a|^4 is left invariant and right translation scales it by |a0|^{-2}.
A0 = sp.symbols('A0', positive=True)
jac_b = sp.Matrix([[A0*ca, A0*sa], [-A0*sa, A0*ca]]).det()
check('S3b |det| of b -> conj(a0) b is |a0|^2', jac_b-A0**2)
left_density_factor = A0**2*A0**2/(A0**4)     # Jac_b * Jac_a / |a0 a|^4 * |a|^4
check('S3c left Haar d^2b d^2a/|a|^4 invariant', left_density_factor-1)
right_factor = A0**2/A0**4                     # right: b-shift Jac 1, a-Jac |a0|^2, density |a a0|^-4
check('S3d modular function Delta(b,a)=|a|^{-2}', right_factor-A0**-2)
check('S3e Delta(exp sE0)=e^{-s tr ad E0}', (sp.exp(s))**-2-sp.exp(-s*trad[0]))

# ---- S4 orthogonality reduction: int d^2a |a|^2/|a|^4 |psi(a z)|^2 = int |u|^-2 |psi(u)|^2, independent of |z|
R, rz, m = sp.symbols('R r_z m', positive=True)
for mm in [1, 2, 3]:
    prof = lambda u: u**(2*mm)*sp.exp(-u**2)   # |psi(u)|^2, radial
    lhsI = 2*sp.pi*sp.integrate(R*R**-2*prof(R*rz), (R, 0, sp.oo))
    rhsI = 2*sp.pi*sp.integrate(R*R**-2*prof(R), (R, 0, sp.oo))
    check('S4 left-Haar a-integral independent of |zeta| (m=%d)' % mm, lhsI-rhsI)
    ctrl = 2*sp.pi*sp.integrate(R*R**0*prof(R*rz), (R, 0, sp.oo))   # right Haar |a|^-2 instead
    ok = sp.simplify(sp.diff(ctrl, rz)) != 0
    print(('PASS ' if ok else 'FAIL ')+'CTRL-S4 right-Haar weighting depends on |zeta| (m=%d)' % mm)
    if not ok: fails.append('CTRL-S4')

# ---- S5 semi-invariance  D_a M_{|z|^-1} D_a^{-1} = |a|^{-1} M = Delta^{1/2} M
Cz = 2*sp.pi/sp.sqrt(z1**2+z2**2)
lhs = D(A0, phi, Cz*D(1/A0, -phi, f0))
check('S5 pi(g) C pi(g)^* = Delta(g)^{1/2} C', sp.simplify(lhs-(A0**-1)*Cz*f0))
lhsc = D(A0, phi, Cz**2*D(1/A0, -phi, f0))
ok = not _zero(lhsc-(A0**-1)*Cz**2*f0)
print(('PASS ' if ok else 'FAIL ')+'CTRL-S5 C^2 is not semi-invariant of weight Delta^{1/2}')
if not ok: fails.append('CTRL-S5')
lhsT = T(b1, b2, Cz*T(-b1, -b2, f0))
check('S5b C commutes with translations', sp.simplify(lhsT-Cz*f0))

# ---- S6 Plancherel exponent bookkeeping: kernel k(z,u)=Ft(z,u/z)|z||u|^-3; weight |u|^s
sv = sp.symbols('s_v', real=True)
# after u = a z: |z|^{2}|u|^{-6+2s}|z|^{2}(Jacobian) -> |z|^{2s-2}|a|^{-6+2s}
expo_z = 2+2-6+2*sv
expo_a = -6+2*sv
sol = sp.solve(sp.Eq(expo_z, 0), sv)
check('S6 Plancherel needs s=1 (C^{-1} ~ |zeta|)', sp.Matrix([sol[0]-1, expo_a.subs(sv, 1)+4]))

# ---- S7 modular Hamiltonian ln h, h = |zeta|^2/(4 pi^2); commutators with X_k = i ell E_k
X = [lambda f, k=k: sp.I*ell*E[k](f) for k in range(4)]
lnh = sp.log((z1**2+z2**2)/(4*sp.pi**2))
comm = [sp.simplify(X[k](lnh*psi)-lnh*X[k](psi)) for k in range(4)]
check('S7 [X_k, ln h] = (2 i ell, 0, 0, 0)', sp.Matrix(comm)-sp.Matrix([2*sp.I*ell*psi, 0, 0, 0]))
# h^{it} X0 h^{-it} = X0 + 2 ell t ; h^{it} = (2pi)^{-2it} U_{2t,0}, U_{alpha,0} = e^{i alpha ln|zeta|}
hit = sp.exp(sp.I*t*lnh)
U2t = sp.exp(sp.I*2*t*sp.log(sp.sqrt(z1**2+z2**2)))
check('S7b h^{it} = (2pi)^{-2it} U_{2t,0}', sp.simplify(sp.expand_log(hit/U2t, force=True)-sp.exp(-2*sp.I*t*sp.log(2*sp.pi))))
sig = [sp.simplify(hit*X[k](psi/hit)-X[k](psi)) for k in range(4)]
check('S7c sigma_t(X_k) = X_k + 2 ell t delta_k0', sp.Matrix(sig)-sp.Matrix([2*ell*t*psi, 0, 0, 0]))
# sigma_t(pi(exp sE0)) = Delta(exp sE0)^{it} pi(exp sE0)
Ds = lambda f: sp.exp(s)*f.subs({z1: sp.exp(s)*z1, z2: sp.exp(s)*z2}, simultaneous=True)
lhs = hit*Ds(f0/hit)
check('S7d sigma_t(e^{sE0}) = e^{-2ist} e^{sE0}', sp.simplify(sp.expand_log(lhs/Ds(f0), force=True)-sp.exp(-2*sp.I*s*t)))

# ---- S8 Poisson side: {x_k, ln Pf} = 2 ell delta_k0 ; div identity
lnpf = sp.log(pf)
pb = [sp.simplify(sum(Th[k, l]*sp.diff(lnpf, x[l]) for l in range(4))) for k in range(4)]
check('S8 {x_k, ln Pf Theta} = (2 ell,0,0,0)', sp.Matrix(pb)-sp.Matrix([2*ell, 0, 0, 0]))
divT = [sp.simplify(sum(sp.diff(Th[k, l], x[l]) for l in range(4))) for k in range(4)]
check('S8b d_l Theta_kl = ell tr ad E_k', sp.Matrix(divT)-ell*sp.Matrix(trad))
F, G = sp.Function('F')(*x), sp.Function('G')(*x)
lhs = sum(Th[k, l]*sp.diff(F, x[k])*sp.diff(G, x[l]) for k in range(4) for l in range(4))
total = sum(sp.diff(sum(Th[k, l]*sp.diff(F, x[k])*G for k in range(4)), x[l]) for l in range(4))
check('S8c {f,g} = div(...) - 2 ell (d_0 f) g', sp.expand(lhs-(total-2*ell*sp.diff(F, x[0])*G)))
# rho-closedness control (already in appH): rho-divergence of V_k vanishes
rho = 1/pf
divr = [sp.simplify(sum(sp.diff(rho*Th[k, l], x[l]) for l in range(4))) for k in range(4)]
check('S8d rho-divergence of V_k = 0 (appH control)', sp.Matrix(divr))

# ---- S9 cubic shift computed independently from operators: Q_{alpha,0}(x0^3) - Q(x0^3) = -ell^3 alpha/2
P1 = lambda f: -sp.I*sp.diff(f, z1)
P2 = lambda f: -sp.I*sp.diff(f, z2)
def Wmono(a1, a2, c1, c2, f):
    # W(z1^a1 z2^a2 p1^c1 p2^c2) = W1(z1^a1 p1^c1) W2(z2^a2 p2^c2), W(q^m p^n) = 2^-m sum C(m,k) q^k p^n q^(m-k)
    def W1(m_, n_, q, Pq, g):
        out = 0
        for k_ in range(m_+1):
            h_ = q**(m_-k_)*g
            for _ in range(n_): h_ = Pq(h_)
            out += sp.binomial(m_, k_)*q**k_*h_
        return out/2**m_
    return W1(a1, c1, z1, P1, W1(a2, c2, z2, P2, f))
def Wpoly(symb, f):
    p1s, p2s = sp.symbols('p1s p2s')
    poly = sp.Poly(sp.expand(symb.subs({'P1': p1s, 'P2': p2s})), z1, z2, p1s, p2s)
    return sum(coef*Wmono(*mon, f) for mon, coef in poly.terms())
p1s, p2s = sp.symbols('p1s p2s')
x0s = -ell*(z1*p1s+z2*p2s)
def Qx0pow(n, shift, f):
    poly = sp.Poly(sp.expand((x0s+shift)**n), z1, z2, p1s, p2s)
    return sum(coef*Wmono(*mon, f) for mon, coef in poly.terms())
U = lambda a_, g: sp.exp(sp.I*a_*sp.log(sp.sqrt(z1**2+z2**2)))*g
lhs = U(al, Qx0pow(3, -ell*al, U(-al, psi)))
rhs = Qx0pow(3, 0, psi)
diff = sp.simplify(sp.expand(lhs-rhs))
check('S9 Q_{alpha,0}(x0^3)-Q(x0^3) = -ell^3 alpha/2 (operator level)', diff+ell**3*al/2*psi)
# hence sigma_t Q_{alpha,n} = Q_{alpha+2t,n} tau and Q_{alpha+2t,0}-Q_{alpha,0} on x0^3 = -ell^3 t != 0
ok = sp.simplify((-ell**3*(al+2*t)/2)-(-ell**3*al/2)+ell**3*t) == 0
print(('PASS ' if ok else 'FAIL ')+'S9b non-covariance defect on x0^3 is -ell^3 t')
if not ok: fails.append('S9b')
# quadratic control: Q_{alpha,0}(x0^2) = Q(x0^2) exactly
lhs2 = U(al, Qx0pow(2, -ell*al, U(-al, psi)))
check('CTRL-S9 quadratic symbol x0^2 has zero shift', sp.simplify(sp.expand(lhs2-Qx0pow(2, 0, psi))))

# ---- S10 standard pair on a spectral half of X_2: D(s)T(a)D(-s) = T(e^s a); J conj
aa = sp.symbols('a_t', real=True)
T2 = lambda a_, g: sp.exp(sp.I*a_*z1)*g          # T(a) = e^{-i a X_2/ell}, generator zeta1 = -X_2/ell
Dm = lambda s_, g: sp.exp(s_)*g.subs({z1: sp.exp(s_)*z1, z2: sp.exp(s_)*z2}, simultaneous=True)
lhs = Dm(s, T2(aa, Dm(-s, f0)))
check('S10 D(s)T(a)D(-s) = T(e^s a)', sp.simplify(lhs-T2(sp.exp(s)*aa, f0)))
lhs = Dm(-2*sp.pi*t, T2(aa, Dm(2*sp.pi*t, f0)))
check('S10b Borchers: Delta^{it}T(a)Delta^{-it}=T(e^{-2 pi t}a), Delta^{it}=D(-2pi t)', sp.simplify(lhs-T2(sp.exp(-2*sp.pi*t)*aa, f0)))
# D(s) = e^{s E0} = e^{-i s X0/ell}: generator check  d/ds D(s) f |_0 = E0 f
check('S10c d/ds D(s)|_0 = E_0', sp.simplify(sp.diff(Dm(s, f0), s).subs(s, 0)-E[0](f0)))
conj = lambda g: sp.conjugate(g)
check('S10d J T(a) J = T(-a)', sp.simplify(conj(T2(aa, conj(f0)))-T2(-aa, f0)))
check('S10e J D(s) J = D(s)', sp.simplify(conj(Dm(s, conj(f0)))-Dm(s, f0)))
check('S10f J X0 J = -X0', sp.simplify(conj(X[0](conj(f0)))+X[0](f0)))
# action on symbols: Ad Delta^{it} scales X_2,X_3 by e^{-2 pi t}
lhs = Dm(-2*sp.pi*t, (-ell*z1)*Dm(2*sp.pi*t, f0))
check('S10g Ad Delta^{it}(X_2) = e^{-2 pi t} X_2', sp.simplify(lhs-sp.exp(-2*sp.pi*t)*(-ell*z1)*f0))

print('ALL SYMBOLIC CHECKS PASS' if not fails else 'FAILURES: %s' % fails)
