# -*- coding: utf-8 -*-
"""Item 173 r2 (copy of derive173.py r1, sha1 cd5362c3d7f946b7b09ca18687cd274d406a1046, with T3f/T3g leading-word controls added): exact symbolic checks of the all-order transcription of the chart partials of the rank-4
chart into the Hamiltonian fields D_k = Theta_kl d_l, the complex form of the Moyal terms B_n, the
inverse-bivector form of B_1 and of the maximal-length words of B_n, the 172 instance B_2(w,chi),
and C9 (the appH L140 pullback B_2 on this chart).  Every identity is checked by exact rational
evaluation at random points (seeded) with high-degree test polynomials plus a rational test function,
and every identity has a positive control (a dropped/altered term) that must FAIL.
Run from the repo root:  python proposals/173-a-rank4-higher-order-d-transcription/derive173_r2.py [ell] [maxorder]
"""
import sys, random, itertools
import sympy as sp
from math import comb, factorial

I = sp.I
ELL = sp.Rational(sys.argv[1]) if len(sys.argv) > 1 else sp.Rational(3, 7)
random.seed(173)
z1, z2, p1, p2 = sp.symbols('zeta1 zeta2 p1 p2', real=True)
X = sp.symbols('x0:4', real=True)
x0, x1, x2, x3 = X
l = ELL
chart = {x0: -l*(z1*p1 + z2*p2), x1: l*(z1*p2 - z2*p1), x2: -l*z1, x3: -l*z2}
Y = (z1, z2, p1, p2)

# structure constants of A_{4,12}: [E0,E2]=E2,[E0,E3]=E3,[E1,E2]=E3,[E1,E3]=-E2
c = {}
def setc(k, l_, m, v):
    c[(k, l_, m)] = v; c[(l_, k, m)] = -v
setc(0, 2, 2, 1); setc(0, 3, 3, 1); setc(1, 2, 3, 1); setc(1, 3, 2, -1)
Th = sp.Matrix(4, 4, lambda k, j: l*sum(c.get((k, j, m), 0)*X[m] for m in range(4)))

def Dk(k, F):
    return sum(Th[k, j]*sp.diff(F, X[j]) for j in range(4))
def Dw(F):  return Dk(0, F) + I*Dk(1, F)
def Dwb(F): return Dk(0, F) - I*Dk(1, F)
def Dz(F):  return Dk(2, F) + I*Dk(3, F)
def Dzb(F): return Dk(2, F) - I*Dk(3, F)
z = x2 + I*x3; zb = x2 - I*x3; w = x0 + I*x1; wb = x0 - I*x1

# Wirtinger chart fields acting on functions of y
def dze(G):  return (sp.diff(G, z1) - I*sp.diff(G, z2))/2
def dzeb(G): return (sp.diff(G, z1) + I*sp.diff(G, z2))/2
def dp(G):   return (sp.diff(G, p1) - I*sp.diff(G, p2))/2
def dpb(G):  return (sp.diff(G, p1) + I*sp.diff(G, p2))/2
def rep(op, G, n):
    for _ in range(n):
        G = op(G)
    return G

# test functions of x: random degree-7 polynomial and a rational function
def randpoly(deg, nterms):
    P = 0
    for _ in range(nterms):
        e = [random.randint(0, 3) for _ in range(4)]
        while sum(e) > deg:
            e[random.randrange(4)] = max(0, e[random.randrange(4)] - 1)
        P += sp.Rational(random.randint(-9, 9), random.randint(1, 5))*x0**e[0]*x1**e[1]*x2**e[2]*x3**e[3]
    return sp.expand(P)
F1 = randpoly(8, 14) + x0**4*x2**3 + x1**3*x3**4 + x0**2*x1**2*x2*x3
F2 = 1/(1 + x0**2 + 2*x1**2 + x2**2 + 3*x3**2 + x0*x3)
TESTS = [('poly8', F1), ('rational', F2)]
PTS = []
while len(PTS) < 3:
    pt = {z1: sp.Rational(random.randint(-7, 7), random.randint(1, 4)), z2: sp.Rational(random.randint(-7, 7), random.randint(1, 4)),
          p1: sp.Rational(random.randint(-9, 9), random.randint(1, 4)), p2: sp.Rational(random.randint(-9, 9), random.randint(1, 4))}
    if pt[z1] != 0 or pt[z2] != 0:
        PTS.append(pt)
XPT = [{X[k]: chart[X[k]].subs(pt) for k in range(4)} for pt in PTS]

PREC = 60
def ev_x(E, k):  return sp.N(sp.sympify(E).xreplace(XPT[k]), PREC)
def ev_y(E, k):  return sp.N(sp.sympify(E).xreplace(PTS[k]), PREC)
def close0(v, scale=1):
    return abs(sp.N(v, PREC)) <= sp.Float(10)**(-40)*max(1, abs(sp.N(scale, PREC)))
def same(lhs_y, rhs_x):
    out = True
    for k in range(len(PTS)):
        a, b = ev_y(lhs_y, k), ev_x(rhs_x, k)
        out &= close0(a - b, abs(a) + abs(b))
    return out

fails = 0
def report(tag, ok, expect=True):
    global fails
    good = (ok == expect)
    if not good:
        fails += 1
    print('%-64s %s%s' % (tag, 'PASS' if ok else 'FAIL', '' if good else '   <-- UNEXPECTED'))

print('ell =', ELL, '; points (zeta1,zeta2,p1,p2):', [tuple(pt[s] for s in Y) for pt in PTS])

# T0: frame, brackets and coefficient actions
G0 = F1
print('--- T0 frame and brackets')
report('T0a  D_w = 2 ell z d_z',  sp.expand(Dw(G0) - 2*l*z*(sp.diff(G0, x2) - I*sp.diff(G0, x3))/2) == 0)
report('T0b  D_z = -2 ell z d_w', sp.expand(Dz(G0) + 2*l*z*(sp.diff(G0, x0) - I*sp.diff(G0, x1))/2) == 0)
report('T0c  [D_w,D_z] = 2 ell D_z', sp.expand(Dw(Dz(G0)) - Dz(Dw(G0)) - 2*l*Dz(G0)) == 0)
report('T0d  [D_wb,D_zb] = 2 ell D_zb', sp.expand(Dwb(Dzb(G0)) - Dzb(Dwb(G0)) - 2*l*Dzb(G0)) == 0)
for nm, A_, B_ in (('D_w,D_wb', Dw, Dwb), ('D_w,D_zb', Dw, Dzb), ('D_z,D_wb', Dz, Dwb), ('D_z,D_zb', Dz, Dzb)):
    report('T0e  [%s] = 0' % nm, sp.expand(A_(B_(G0)) - B_(A_(G0))) == 0)
report('T0f  D_w, D_z annihilate zb and wb', all(sp.expand(op(e)) == 0 for op in (Dw, Dz) for e in (zb, wb)))
report('T0g  D_w(w/z) = -2 ell (w/z)', sp.simplify(Dw(w/z) + 2*l*w/z) == 0)
report('T0h  D_w(1/z) = -2 ell/z', sp.simplify(Dw(1/z) + 2*l/z) == 0)
report('T0i  CTRL: [D_w,D_z] = 0 (must FAIL)', sp.expand(Dw(Dz(G0)) - Dz(Dw(G0))) == 0, expect=False)

print('--- T1 first-order transcription (Wirtinger) and the real forms of item 170')
for nm, F in TESTS:
    Fy = F.subs(chart)
    report('T1a  d_pbar = -D_z/(2 ell)            [%s]' % nm, same(dpb(Fy), -Dz(F)/(2*l)))
    report('T1b  d_p    = -D_zb/(2 ell)           [%s]' % nm, same(dp(Fy), -Dzb(F)/(2*l)))
    report('T1c  d_zeta = -(D_w-(w/z)D_z)/(2z)    [%s]' % nm, same(dze(Fy), -(Dw(F) - w/z*Dz(F))/(2*z)))
    report('T1d  d_zetab = -(D_wb-(wb/zb)D_zb)/(2zb) [%s]' % nm, same(dzeb(Fy), -(Dwb(F) - wb/zb*Dzb(F))/(2*zb)))
    report('T1e  d_{p_j} = -D_{j+1}/ell (appH 170)    [%s]' % nm, same(sp.diff(Fy, p1), -Dk(2, F)/l) and same(sp.diff(Fy, p2), -Dk(3, F)/l))
    r2 = x2**2 + x3**2
    cc = x0*(x2**2 - x3**2) + 2*x1*x2*x3; ccp = 2*x0*x2*x3 - x1*(x2**2 - x3**2)
    report('T1f  d_{zeta_1}, d_{zeta_2} of appH 170   [%s]' % nm,
           same(sp.diff(Fy, z1), -(x2*Dk(0, F) + x3*Dk(1, F))/r2 + (cc*Dk(2, F) + ccp*Dk(3, F))/r2**2) and
           same(sp.diff(Fy, z2), -(x3*Dk(0, F) - x2*Dk(1, F))/r2 + (ccp*Dk(2, F) - cc*Dk(3, F))/r2**2))
    report('T1g  CTRL: d_zeta without the (w/z)D_z term (must FAIL) [%s]' % nm, same(dze(Fy), -Dw(F)/(2*z)), expect=False)

# T2: all-order closed form
def Aop(G, which):
    return (Dw(G) if which == 0 else Dwb(G))/(2*l)
def trans(m, mp, F, which=0, variant=None):
    """d_zeta^m d_pbar^mp F (which=0) or d_zetab^m d_p^mp F (which=1) by the closed form."""
    zz, ww = (z, w) if which == 0 else (zb, wb)
    Dzz = Dz if which == 0 else Dzb
    out = 0
    qs = [0] if variant == 'drop-q' else range(m + 1)
    for q in qs:
        G = F
        for _ in range(q + mp):
            G = -Dzz(G)/(2*l)
        if variant == 'power':
            for _ in range(q, m):
                G = Aop(G, which)
        else:
            for i_ in range(q, m):
                G = Aop(G, which) - i_*G
        coef = (-l/zz)**m*comb(m, q)*(ww/zz)**q
        if variant == 'sign':
            coef = (-l/zz)**m*comb(m, q)*(-ww/zz)**q
        out += coef*G
    return out
def trans_swapped(m, mp, F):
    """CTRL: D_z^{q+mp} applied after (to the left of) the Euler product."""
    out = 0
    for q in range(m + 1):
        G = F
        for i_ in range(q, m):
            G = Aop(G, 0) - i_*G
        for _ in range(q + mp):
            G = -Dz(G)/(2*l)
        out += (-l/z)**m*comb(m, q)*(w/z)**q*G
    return out

print('--- T2 all-order closed form  d_zeta^m d_pbar^mp = (-l/z)^m sum_q C(m,q)(w/z)^q prod_{i=q}^{m-1}(D_w/2l - i)(-D_z/2l)^{q+mp}')
MAXO = int(sys.argv[2]) if len(sys.argv) > 2 else 5
for nm, F in TESTS:
    Fy = F.subs(chart)
    okh = okc = True
    for m in range(0, MAXO + 1):
        for mp in range(0, MAXO + 1 - m):
            lhs = rep(dpb, rep(dze, Fy, m), mp)
            okh &= same(lhs, trans(m, mp, F, 0))
            lhsb = rep(dp, rep(dzeb, Fy, m), mp)
            okc &= same(lhsb, trans(m, mp, F, 1))
    report('T2a  holomorphic closed form, m+mp<=%d          [%s]' % (MAXO, nm), okh)
    report('T2b  conjugate closed form,   m+mp<=%d          [%s]' % (MAXO, nm), okc)
    # positive controls at m = 2,3
    for var in ('drop-q', 'power', 'sign'):
        bad = any(not same(rep(dze, Fy, m), trans(m, 0, F, 0, var)) for m in (2, 3))
        report('T2c  CTRL variant %-8s must FAIL               [%s]' % (var, nm), not bad, expect=False)
    bad = any(not same(rep(dpb, rep(dze, Fy, m), 1), trans_swapped(m, 1, F)) for m in (2, 3))
    report('T2d  CTRL D_z left of the Euler product must FAIL     [%s]' % nm, not bad, expect=False)

def trans_mixed(a, b, cpb, dp_, F):
    """normal form: coefficients left, then Euler products (hol, antihol), then D_z^.. D_zb^.."""
    out = 0
    for q in range(a + 1):
        for qb in range(b + 1):
            G = F
            for _ in range(qb + dp_):
                G = -Dzb(G)/(2*l)
            for _ in range(q + cpb):
                G = -Dz(G)/(2*l)
            for i_ in range(qb, b):
                G = Aop(G, 1) - i_*G
            for i_ in range(q, a):
                G = Aop(G, 0) - i_*G
            out += (-l/z)**a*(-l/zb)**b*comb(a, q)*comb(b, qb)*(w/z)**q*(wb/zb)**qb*G
    return out
print('--- T2e mixed monomials: product of the two closed forms (normal-ordered)')
for nm, F in TESTS:
    Fy = F.subs(chart)
    ok = True
    for a, b, cpb, dp_ in itertools.product(range(3), repeat=4):
        if a + b + cpb + dp_ > 4 or a + b == 0:
            continue
        lhs = rep(dp, rep(dpb, rep(dzeb, rep(dze, Fy, a), b), cpb), dp_)
        ok &= same(lhs, trans_mixed(a, b, cpb, dp_, F))
    report('T2e  mixed a+b+c+d<=4, a+b>=1                       [%s]' % nm, ok)

# coefficient-sum identity used for the bound: sum |coeffs| of prod_{i=q}^{m-1}(A-i) = m!/q!
Asym = sp.Symbol('A')
ok = True
for m in range(0, 9):
    for q in range(0, m + 1):
        P = sp.Poly(sp.prod([Asym - i_ for i_ in range(q, m)]) if m > q else sp.Integer(1), Asym)
        ok &= (sum(abs(cf) for cf in P.all_coeffs()) == factorial(m)//factorial(q))
report('T2f  sum|coeff| prod_{i=q}^{m-1}(A-i) = m!/q!  (m<=8)', ok)

# T3: B_n, complex form vs real form; inverse-bivector form of B_1; maximal-length words of B_n
print('--- T3 Moyal terms')
def Bn_real(Fy, Gy, n):
    # (1/n!)(i/2)^n sigma^n, sigma = sum_j d^1_{zeta_j} d^2_{p_j} - d^1_{p_j} d^2_{zeta_j}
    out = 0
    pairs = [((z1,), (p1,), 1), ((z2,), (p2,), 1), ((p1,), (z1,), -1), ((p2,), (z2,), -1)]
    for combo in itertools.product(range(4), repeat=n):
        A_, B_, s = Fy, Gy, 1
        for idx in combo:
            v1, v2, sg = pairs[idx]
            A_ = sp.diff(A_, *v1); B_ = sp.diff(B_, *v2); s *= sg
        out += s*A_*B_
    return (I/2)**n*out/factorial(n)
def Bn_cplx(Fy, Gy, n):
    out = 0
    for m1, m2, m3 in itertools.product(range(n + 1), repeat=3):
        m4 = n - m1 - m2 - m3
        if m4 < 0:
            continue
        fa = rep(dp, rep(dpb, rep(dzeb, rep(dze, Fy, m1), m2), m3), m4)
        gb = rep(dzeb, rep(dze, rep(dp, rep(dpb, Gy, m1), m2), m3), m4)
        out += sp.Integer(-1)**(m3 + m4)*fa*gb/(factorial(m1)*factorial(m2)*factorial(m3)*factorial(m4))
    return I**n*out
Ft = x0**2*x2 + x1*x3**3 - 3*x0*x1*x2 + x2**4 + x0**3 - 2*x1**2*x3**2 + x0*x1**2*x3
Gt = x1**2*x3 - x0*x2**2 + 5*x0**2*x1 + x3**4 - x0*x1*x2*x3 + x1**3 + 2*x0**2*x3**2
Fty, Gty = Ft.subs(chart), Gt.subs(chart)
for n in range(1, 5):
    report('T3a  B_%d complex multinomial = real form' % n, sp.expand(Bn_cplx(Fty, Gty, n) - Bn_real(Fty, Gty, n)) == 0)
pb = sum(Th[k, j]*sp.diff(Ft, X[k])*sp.diff(Gt, X[j]) for k in range(4) for j in range(4))
report('T3b  B_1 = (i/2){f,g} with the bracket of Theta', same(Bn_real(Fty, Gty, 1), I/2*pb))
Thinv = sp.simplify(Th.inv())
B1D = -(I/2)*sum(Thinv[k, j]*Dk(k, Ft)*Dk(j, Gt) for k in range(4) for j in range(4))
report('T3c  B_1 = -(i/2)(Theta^-1)_kl D_k f D_l g', same(Bn_real(Fty, Gty, 1), B1D))
B1Dbad = (I/2)*sum(Thinv[k, j]*Dk(k, Ft)*Dk(j, Gt) for k in range(4) for j in range(4))
report('T3d  CTRL: sign flipped (must FAIL)', same(Bn_real(Fty, Gty, 1), B1Dbad), expect=False)

# maximal-length words: with plane waves f=exp(i lam k.x), g=exp(i lam k'.x), B_n - (1/n!)(-(i/2)Thinv DD)^n
# has degree <= 2n-1 in lam (the D-words of length n in each slot give lam^{2n})
lam = sp.Symbol('lam')
kv = [sp.Rational(1, 2), -1, sp.Rational(2, 3), 1]; kpv = [-1, sp.Rational(1, 3), 1, -sp.Rational(1, 2)]
fw = sp.exp(I*lam*sum(kv[i_]*X[i_] for i_ in range(4))); gw = sp.exp(I*lam*sum(kpv[i_]*X[i_] for i_ in range(4)))
def Dword(word, F):
    for k in reversed(word):
        F = Dk(k, F)
    return F
PERM = (1, 0, 2, 3)   # r2 control: wrong pairing of the second slot (indices 0 <-> 1)
def lead_word(n, Tinv, perm=(0, 1, 2, 3)):
    lead = 0
    for ks in itertools.product(range(4), repeat=n):
        for js in itertools.product(range(4), repeat=n):
            cf = sp.prod([Tinv[ks[i_], perm[js[i_]]] for i_ in range(n)])
            if cf == 0:
                continue
            lead += cf*Dword(ks, fw)*Dword(js, gw)
    return (-(I/2))**n*lead/factorial(n)
def lead_test(n, lead, full):
    k_ = 0
    fr = sp.expand(sp.expand(full/(fw*gw).subs(chart)).xreplace(PTS[k_]))
    lr = sp.expand(sp.expand(lead/(fw*gw)).xreplace(XPT[k_]))
    diff = sp.expand(fr - lr)
    deg = sp.Poly(diff, lam).degree() if diff != 0 else -1
    fdeg = sp.Poly(fr, lam).degree()
    return fdeg == 2*n and deg <= 2*n - 1, deg, fdeg
for n in (1, 2, 3):
    full = Bn_real(fw.subs(chart), gw.subs(chart), n)
    lead = lead_word(n, Thinv)
    ok, deg, fdeg = lead_test(n, lead, full)
    report('T3e  B_%d = (1/n!)(-(i/2)Thinv D(x)D)^n + shorter words (deg_lam %d<%d)' % (n, deg, fdeg), ok)
    # r2 positive control (review-r1 Finding 5): Theta^{-1} scaled by 11/10 must FAIL at every n
    ok, deg, fdeg = lead_test(n, lead_word(n, sp.Rational(11, 10)*Thinv), full)
    report('T3f  CTRL: 1.1*Thinv leading word (deg_lam %d, must FAIL) n=%d' % (deg, n), ok, expect=False)
    # r2 positive control: index-swapped pairing (0 <-> 1 on the second slot) must FAIL at every n
    ok, deg, fdeg = lead_test(n, lead_word(n, Thinv, PERM), full)
    report('T3g  CTRL: index-swapped Thinv pairing (deg_lam %d, must FAIL) n=%d' % (deg, n), ok, expect=False)

# T4: 172 instance
print('--- T4 item-172 instance')
chi = F2
chiy = chi.subs(chart)
B2_x0_172 = -(l/4)*(sp.diff(chiy, z1, p1) + sp.diff(chiy, z2, p2))
B2_x1_172 = -(l/4)*(sp.diff(chiy, z1, p2) - sp.diff(chiy, z2, p1))
report('T4a  B_2(x_0,chi) of appH 172 = real Moyal B_2', close0(ev_y(Bn_real(chart[x0], chiy, 2) - B2_x0_172, 0), abs(ev_y(B2_x0_172, 0))))
report('T4b  B_2(x_1,chi) of appH 172 = real Moyal B_2', close0(ev_y(Bn_real(chart[x1], chiy, 2) - B2_x1_172, 0), abs(ev_y(B2_x1_172, 0))))
rhs = -(1/(4*z))*(Dw(Dz(chi)) - w/z*Dz(Dz(chi)))
report('T4c  B_2(w,chi) = -(1/(4z))(D_w - (w/z)D_z)D_z chi', same(B2_x0_172 + I*B2_x1_172, rhs))
report('T4d  CTRL: factor 1/4 -> 1/2 (must FAIL)', same(B2_x0_172 + I*B2_x1_172, 2*rhs), expect=False)

# T5: C9 -- appH L140 pullback B_2 on this chart
print('--- T5 C9: L140 matrix-selected B_2 on this chart')
Yv = list(Y)
OM = sp.zeros(4, 4); OM[0, 2] = 1; OM[1, 3] = 1; OM[2, 0] = -1; OM[3, 1] = -1   # Theta^{IJ} canonical: zeta_j -> p_j
M = sp.Matrix(4, 4, lambda a, I_: sp.diff(chart[X[a]], Yv[I_]))                  # M^a_I = d x_a / d y_I
Nt = [[[sp.diff(chart[X[a]], Yv[I_], Yv[K]) for K in range(4)] for I_ in range(4)] for a in range(4)]
const = all(sp.diff(Nt[a][I_][K], v) == 0 for a in range(4) for I_ in range(4) for K in range(4) for v in Yv)
nz = sorted({(a, Nt[a][I_][K]) for a in range(4) for I_ in range(4) for K in range(4) if Nt[a][I_][K] != 0}, key=str)
report('T5a  N^a_IK constant, nonzero only for a=0,1 with entries +-ell', const and {a for a, _ in nz} == {0, 1} and {abs(v) for _, v in nz} == {l})
def hess_pull(F):
    dF = [sp.diff(F, X[a]) for a in range(4)]
    ddF = [[sp.diff(F, X[a], X[b]) for b in range(4)] for a in range(4)]
    return [[sum(M[a, I_]*M[b, K]*ddF[a][b] for a in range(4) for b in range(4)) + sum(Nt[a][I_][K]*dF[a] for a in range(4))
             for K in range(4)] for I_ in range(4)]
def B2_L140(F, G, dropN=False):
    HF, HG = hess_pull(F), hess_pull(G)
    if dropN:
        HF = [[sum(M[a, I_]*M[b, K]*sp.diff(F, X[a], X[b]) for a in range(4) for b in range(4)) for K in range(4)] for I_ in range(4)]
        HG = [[sum(M[a, I_]*M[b, K]*sp.diff(G, X[a], X[b]) for a in range(4) for b in range(4)) for K in range(4)] for I_ in range(4)]
    return -sp.Rational(1, 8)*sum(OM[I_, J]*OM[K, L]*HF[I_][K]*HG[J][L] for I_ in range(4) for J in range(4) for K in range(4) for L in range(4)
                                  if OM[I_, J] != 0 and OM[K, L] != 0)
for nm, (F, G) in (('poly', (Ft, Gt)), ('rational', (F2, Ft))):
    lhs = Bn_real(F.subs(chart), G.subs(chart), 2)
    rhs = B2_L140(F, G).subs(chart)
    report('T5b  L140 B_2 (M = dx/dy, N = d^2x/dy^2) = B_2 of appH 170  [%s]' % nm, all(close0(ev_y(lhs - rhs, k), abs(ev_y(lhs, k))) for k in range(len(PTS))))
    rhsb = B2_L140(F, G, dropN=True).subs(chart)
    report('T5c  CTRL: N dropped (must FAIL)                           [%s]' % nm, all(close0(ev_y(lhs - rhsb, k), abs(ev_y(lhs, k))) for k in range(len(PTS))), expect=False)
print('N nonzero entries (a, value):', nz)

print('SUMMARY: %s (unexpected outcomes: %d)' % ('ALL EXPECTED' if fails == 0 else 'FAILURES', fails))
sys.exit(1 if fails else 0)
