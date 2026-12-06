# -*- coding: utf-8 -*-
"""Item 172 symbolic checks (exact, sympy). Run from the repo root:
    python proposals/172-a-rank4-localized-coordinate-symbols/sym172.py
Conventions (appH rank-4 paragraphs): y=(zeta1,zeta2,p1,p2), [zeta_j,p_j]=i, {f,g}=d_zeta f.d_p g - d_p f.d_zeta g,
Moyal B_n(f,g) = (1/n!)(i/2)^n Pi^n (f(x)g), Pi = sum_j (d_zeta_j (x) d_p_j - d_p_j (x) d_zeta_j).
Chart: x0=-l zeta.p, x1=l(zeta1 p2-zeta2 p1), x2=-l zeta1, x3=-l zeta2; Theta_kl=l c_kl^m x_m (A_{4,12})."""
import sympy as sp
from itertools import product
from math import factorial

z1, z2, p1, p2, l = sp.symbols('zeta1 zeta2 p1 p2 ell', real=True)
Z = (z1, z2); P = (p1, p2); Y = (z1, z2, p1, p2)
a1, a2, b1, b2 = sp.symbols('a1 a2 b1 b2', real=True)   # second copy of variables

def Bn(f, g, n):
    """order-n Moyal term via bidifferential expansion on two copies."""
    F = f.subs({z1: a1, z2: a2, p1: b1, p2: b2}, simultaneous=True)
    G = g
    # Pi acting: first slot vars (a,b), second slot (zeta,p)
    expr = F * G
    for _ in range(n):
        expr = (sum(sp.diff(expr, A_, Pz) - sp.diff(expr, B_, Zz)
                    for A_, B_, Zz, Pz in ((a1, b1, z1, p1), (a2, b2, z2, p2))))
    expr = expr / factorial(n) * (sp.I / 2) ** n
    return sp.expand(expr.subs({a1: z1, a2: z2, b1: p1, b2: p2}, simultaneous=True))

def PB(f, g):
    return sp.expand(sum(sp.diff(f, Z[j]) * sp.diff(g, P[j]) - sp.diff(f, P[j]) * sp.diff(g, Z[j]) for j in range(2)))

x = [-l * (z1 * p1 + z2 * p2), l * (z1 * p2 - z2 * p1), -l * z1, -l * z2]
# structure constants of A_{4,12}: [E0,E2]=E2,[E0,E3]=E3,[E1,E2]=E3,[E1,E3]=-E2
c = {}
def setc(k, l_, m, v):
    c[(k, l_, m)] = v; c[(l_, k, m)] = -v
setc(0, 2, 2, 1); setc(0, 3, 3, 1); setc(1, 2, 3, 1); setc(1, 3, 2, -1)
Theta = [[sp.expand(l * sum(c.get((k, q, m), 0) * x[m] for m in range(4))) for q in range(4)] for k in range(4)]
ok = all(sp.expand(PB(x[k], x[q]) - Theta[k][q]) == 0 for k in range(4) for q in range(4))
print('CHECK {x_k,x_l}=Theta_kl(x) (A_{4,12} Lie-Poisson, ell c x):', ok); assert ok

g = sp.Function('g')(z1, z2, p1, p2)
# (1) X_k Q(chi) = Q(x_k chi + (i/2) D_k chi + beta_k chi), beta_k = B_2(x_k, .); B_n(x_k,.)=0 for n>=3
d = lambda f, *v: sp.diff(f, *v)
beta = [-(l / 4) * (d(g, z1, p1) + d(g, z2, p2)), -(l / 4) * (d(g, z1, p2) - d(g, z2, p1)), 0, 0]
for k in range(4):
    b1_ = Bn(x[k], g, 1); b2_ = Bn(x[k], g, 2); b3_ = Bn(x[k], g, 3)
    assert sp.simplify(b1_ - sp.I / 2 * PB(x[k], g)) == 0
    assert sp.simplify(b2_ - beta[k]) == 0, k
    assert sp.simplify(b3_) == 0
    # symmetry: B_2(g,x_k)=B_2(x_k,g), B_1 antisymmetric
    assert sp.simplify(Bn(g, x[k], 2) - b2_) == 0 and sp.simplify(Bn(g, x[k], 1) + b1_) == 0
print('CHECK beta_0=-(l/4)(dz1dp1+dz2dp2), beta_1=-(l/4)(dz1dp2-dz2dp1), beta_2=beta_3=0; B_n(x_k,.)=0 n>=3: True')
# {x_k, g} = D_k g with D_k = Theta_kl d_l pushed to y: check on g = h(x) generic composite via chain rule
h = sp.Function('h')
xs = sp.symbols('X0:4')
hx = h(*x)
for k in range(4):
    lhs = PB(x[k], hx)
    rhs = sum(Theta[k][q] * sp.Subs(sp.diff(h(*xs), xs[q]), xs, x).doit() for q in range(4))
    assert sp.simplify(lhs - rhs) == 0
print('CHECK {x_k, chi o x} = (Theta_kl d_l chi) o x for generic chi: True')
# S from beta: x_k * x_k
assert sp.simplify(Bn(x[0], x[0], 2) - l**2 / 2) == 0 and sp.simplify(Bn(x[1], x[1], 2) + l**2 / 2) == 0
print('CHECK beta_0 x_0 = l^2/2 = S_00, beta_1 x_1 = -l^2/2 = S_11: True')

# (2) matrix form: Q(d_zeta_j h)=i[p_j,Q(h)], Q(d_p_j h)=(i/l)[X_{j+1},Q(h)]; symbol of [A,.] for linear A is i{A,.}
comm = lambda A, f: sp.I * PB(A, f)            # exact for A of degree <= 2 (B_2 symmetric cancels)
for j in range(2):
    assert sp.simplify(sp.I * comm(P[j], g) - d(g, Z[j])) == 0
    assert sp.simplify(sp.I / l * comm(x[j + 2], g) - d(g, P[j])) == 0
Qb0 = sp.Rational(1, 4) * (comm(p1, comm(x[2], g)) + comm(p2, comm(x[3], g)))
Qb1 = sp.Rational(1, 4) * (comm(p1, comm(x[3], g)) - comm(p2, comm(x[2], g)))
assert sp.simplify(Qb0 - beta[0]) == 0 and sp.simplify(Qb1 - beta[1]) == 0
# order of the two commutators is irrelevant ([p_j, X_m] scalar)
assert sp.simplify(comm(x[2], comm(p1, g)) - comm(p1, comm(x[2], g))) == 0
print('CHECK Q(beta_0 h)=1/4 sum_j [p_j,[X_{j+1},Q(h)]], Q(beta_1 h)=1/4([p_1,[X_3,Q(h)]]-[p_2,[X_2,Q(h)]]): True')
# exact Moyal commutator of a quadratic symbol: B_2 symmetric, B_n=0 n>=3, so [A,.]_* = i{A,.}
for k in range(2):
    assert sp.simplify(sum(Bn(x[k], g, n) - Bn(g, x[k], n) for n in range(5)) - sp.I * PB(x[k], g)) == 0
print('CHECK [x_k, g]_* = i{x_k,g} exactly for k=0,1 (quadratic): True')

# (3) frozen: a_k affine at base point => a_k * g = a_k g + (i/2){a_k,g}
zs1, zs2, ps1, ps2 = sp.symbols('zs1 zs2 ps1 ps2', real=True)
ys = {z1: zs1, z2: zs2, p1: ps1, p2: ps2}
v = [z1 - zs1, z2 - zs2, p1 - ps1, p2 - ps2]
a = [sp.expand(xk.subs(ys, simultaneous=True) + sum(sp.diff(xk, Y[i]).subs(ys, simultaneous=True) * v[i] for i in range(4))) for xk in x]
x2nd = [sp.expand(x[k] - a[k]) for k in range(4)]
assert x2nd[2] == 0 and x2nd[3] == 0
assert sp.simplify(x2nd[0] + l * (v[0] * v[2] + v[1] * v[3])) == 0
for k in range(4):
    assert sp.simplify(Bn(a[k], g, 2)) == 0
    # constant bivector {a_k,a_l} = Theta_kl(x_*)
    for q in range(4):
        assert sp.simplify(PB(a[k], a[q]) - Theta[k][q].subs(ys, simultaneous=True)) == 0
print('CHECK a_k affine: B_2(a_k,.)=0, {a_k,a_l}=Theta_kl(x_*); x^(2)_2=x^(2)_3=0, x^(2)_0=-l v_z.v_p: True')

# (4) u-variables at the frame p_*=0, zeta_*=(r/l,0): v_z=(s/l)u_z, v_p=(t/r)u_p
r, s, t = sp.symbols('r_* s t', positive=True)
uz1, uz2, up1, up2 = sp.symbols('uz1 uz2 up1 up2', real=True)
fr = {zs1: r / l, zs2: 0, ps1: 0, ps2: 0}
sub_u = {z1: r / l + (s / l) * uz1, z2: (s / l) * uz2, p1: (t / r) * up1, p2: (t / r) * up2}
def U(f):
    return sp.expand(sp.simplify(f.subs(fr, simultaneous=True).subs(sub_u, simultaneous=True)))
sig = s / r
au = [U(ak) for ak in a]
print('a_k in u:', au)
assert sp.simplify(au[0] + t * up1) == 0 and sp.simplify(au[1] - t * up2) == 0
assert sp.simplify(au[2] + r + s * uz1) == 0 and sp.simplify(au[3] + s * uz2) == 0
x20u = U(x2nd[0]); x21u = U(x2nd[1])
assert sp.simplify(x20u + sig * t * (uz1 * up1 + uz2 * up2)) == 0
assert sp.simplify(x21u - sig * t * (uz1 * up2 - uz2 * up1)) == 0
# r_00, r_02 via Moyal: r_kl = x_k*x_l - a_k*a_l
def star(f, g_, N=5):
    return sp.expand(sum(Bn(f, g_, n) for n in range(N)))
r00 = sp.expand(star(x[0], x[0]) - star(a[0], a[0]))
r02 = sp.expand(star(x[0], x[2]) - star(a[0], a[2]))
r00u = U(r00); r02u = U(r02)
r00_claim = 2 * sig * t**2 * up1 * (uz1 * up1 + uz2 * up2) + sig**2 * t**2 * (uz1 * up1 + uz2 * up2)**2 + l**2 / 2
r02_claim = x20u * au[2] + sp.I * l / 2 * (-s * uz1)
assert sp.simplify(r00u - r00_claim) == 0 and sp.simplify(r02u - r02_claim) == 0
print('CHECK r_00(u) = 2 sig t^2 u_p1 (u_z.u_p) + sig^2 t^2 (u_z.u_p)^2 + l^2/2: True')
print('CHECK r_02(u) = x^(2)_0 a_2 + (i l/2)(-s u_z1): True')

# (5) scaling: {f,g}_y = eps {f~,g~}_u, eps = l r/(s t)
F1 = sp.Function('F1'); G1 = sp.Function('G1')
uu = (uz1, uz2, up1, up2)
inv = {uz1: (z1 - r / l) * l / s, uz2: z2 * l / s, up1: p1 * r / t, up2: p2 * r / t}
fy = F1(*[inv[q] for q in uu]); gy = G1(*[inv[q] for q in uu])
lhs = PB(fy, gy)
uPB = lambda f, g_: sum(sp.diff(f, uu[j]) * sp.diff(g_, uu[j + 2]) - sp.diff(f, uu[j + 2]) * sp.diff(g_, uu[j]) for j in range(2))
rhs = (l * r / (s * t)) * uPB(F1(*uu), G1(*uu)).subs({q: inv[q] for q in uu}, simultaneous=True)
assert sp.simplify(lhs - rhs.doit()) == 0
print('CHECK {f,g}_y = eps {f,g}_u with eps = l r_*/(s t): True')

# (6) k=2 localized gap is pure localizer mismatch: x_2 o x = x_2 o M = a_2 exactly
assert sp.simplify(x[2] - a[2]) == 0 and sp.simplify(x[3] - a[3]) == 0
print('CHECK x_2, x_3 are affine on the chart (x_k = a_k), so Q(chi x_k)-Q_*(chi x_k) = 1/2{X_k, Q(chi)-Q_*(chi)} for k=2,3: True')

# (7) cross-term identity: for P=R+iI (R,I real) and real h, 2 Re(conj(P h) B_1(P,h)) = -{R,I} h^2 + divergence
R_, I_, hh = [sp.Function(nm)(*Y) for nm in ('R', 'I', 'H')]
Pc = R_ + sp.I * I_
B1 = sp.I / 2 * PB(Pc, hh)
B1c = -sp.I / 2 * (PB(R_, hh) - sp.I * PB(I_, hh))       # complex conjugate of B1 for real R, I, h
assert sp.expand(B1 - sp.I / 2 * (PB(R_, hh) + sp.I * PB(I_, hh))) == 0
lhs = sp.expand((R_ - sp.I * I_) * hh * B1 + (R_ + sp.I * I_) * hh * B1c)
# divergence form: {A,B} = sum_j d_zj(A d_pj B) - d_pj(A d_zj B) for any A,B
div = lambda A, B: sum(sp.diff(A * sp.diff(B, P[j]), Z[j]) - sp.diff(A * sp.diff(B, Z[j]), P[j]) for j in range(2))
target = -PB(R_, I_) * hh**2 + sp.Rational(1, 2) * (div(R_ * hh**2, I_) - div(I_ * hh**2, R_))
# exact identity check
diffexpr = sp.simplify(sp.expand(lhs - target))
print('CHECK 2Re<Ph,B_1(P,h)> integrand = -{R,I}h^2 + total divergence:', diffexpr == 0)
assert diffexpr == 0
# real P: B_odd purely imaginary, B_even real
Rr = sp.Function('Rr')(*Y)
for n in range(1, 5):
    e = Bn(Rr, hh, n)
    assert e != 0 and not sp.expand(e / sp.I**n).has(sp.I)
print('CHECK real P, real h: B_n(P,h) = i^n x real (even n real, odd n imaginary), n=1..4: True')
print('ALL SYMBOLIC CHECKS PASSED')
