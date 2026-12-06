# -*- coding: utf-8 -*-
"""Item 170: exact Darboux-frame / invariant-field relations on the rank-4 chart,
Moyal plane-wave phase and parity for general symbols.  ASCII output only.

Reuses the gatekeeper-verified item-169 machinery (moy169r2.py, read-only import).
Checks:
  F1  H_k := {x_k o chart, .} pushes forward to D_k = Theta_kl d_l  (on coordinates)
  F2  d/dp_i = -(1/ell) H_{i+1}  exactly (constant coefficients)
  F3  d/dzeta_i = sum_k z_ik H_k, z rational; pushed-forward coefficients printed
  F4  [d_a, H_k] has constant coefficients in the d_b basis (affine flows)
  F5  plane waves: M_n(e^{ia.y}, e^{ib.y}) = (1/n!)(-i sigma(a,b)/2)^n e^{i(a+b).y}, n=1..4
  F6  parity M_n(G,F) = (-1)^n M_n(F,G) on non-polynomial test symbols, n=1..4
  F7  Delta_zeta = |zeta|^-2 [ (zeta.d_zeta)^2 + Ang^2 ] (polar form used in the text)
Teeth: T1 a sign-flipped F2 fails; T2 parity with (+1)^n fails at n=1; T3 a wrong
phase sign (+i sigma/2) fails F5.
"""
import os, sys, hashlib, itertools
sys.dont_write_bytecode = True  # never write into the item-169 folder
import sympy as sp
HERE = os.path.dirname(os.path.abspath(__file__))
M169 = os.path.join(HERE, '..', '169-rank4-product-defect-bound', 'r2')
sys.path.insert(0, M169)
import moy169r2 as M  # noqa: E402

sha = hashlib.sha1(open(os.path.join(M169, 'moy169r2.py'), 'rb').read()).hexdigest()
print('moy169r2.py sha1', sha)

ell = M.ell
z1, z2, p1, p2 = M.z1, M.z2, M.p1, M.p2
Y = M.Z
XC = M.XCH
PASS = FAIL = TEETH = 0


def ok(name, cond):
    global PASS, FAIL
    if cond:
        PASS += 1
        print('PASS', name)
    else:
        FAIL += 1
        print('FAIL', name)


def tooth(name, cond_should_be_false):
    global TEETH
    if not cond_should_be_false:
        TEETH += 1
        print('TOOTH-FIRED', name)
    else:
        print('TOOTH-SILENT', name)


def H(k, F):
    return sp.expand(M.pb(XC[k], F))


def Hvec(k):
    return sp.Matrix([H(k, Y[a]) for a in range(4)])  # components in d_y basis

# F1
TH = M.theta_matrix()
f1 = True
for k in range(4):
    for l in range(4):
        lhs = M.pushforward(H(k, XC[l]))
        f1 &= sp.simplify(lhs - TH[k, l]) == 0
ok('F1 H_k x_l = Theta_kl(x) (H_k pushes forward to D_k)', f1)

# F2
Hc = [Hvec(k) for k in range(4)]
e = lambda a: sp.Matrix([1 if b == a else 0 for b in range(4)])
ok('F2 d/dp1 = -(1/ell) H_2', sp.simplify(e(2) + Hc[2] / ell) == sp.zeros(4, 1))
ok('F2 d/dp2 = -(1/ell) H_3', sp.simplify(e(3) + Hc[3] / ell) == sp.zeros(4, 1))
tooth('T1 sign-flipped F2', sp.simplify(e(2) - Hc[2] / ell) == sp.zeros(4, 1))

# F3
Hm = sp.Matrix.hstack(*Hc)          # columns = H_k components
coef = sp.simplify(Hm.inv())        # d_a = sum_k coef[k,a] H_k
for i in range(2):
    zi = [sp.factor(M.pushforward(coef[k, i])) for k in range(4)]
    print('Z_%d = sum_k c_k D_k with c =' % (i + 1), zi)
    recon = sum((coef[k, i] * Hc[k] for k in range(4)), sp.zeros(4, 1))
    ok('F3 d/dzeta%d reconstructed from H_k' % (i + 1), sp.simplify(recon - e(i)) == sp.zeros(4, 1))
for i in range(2, 4):
    print('P_%d coefficients' % (i - 1), [sp.factor(M.pushforward(coef[k, i])) for k in range(4)])

# F4: [d_a, H_k] = d_a(H_k components) . d  -> constant coefficients
f4 = True
for a in range(4):
    for k in range(4):
        cc = [sp.diff(Hc[k][b], Y[a]) for b in range(4)]
        f4 &= all(sp.diff(c, v) == 0 for c in cc for v in Y)
ok('F4 [d_a, H_k] constant-coefficient (H_k affine-linear fields)', f4)

# F5 plane waves
a = sp.symbols('a1:5', real=True)
b = sp.symbols('b1:5', real=True)
EA = sp.exp(sp.I * sum(a[j] * Y[j] for j in range(4)))
EB = sp.exp(sp.I * sum(b[j] * Y[j] for j in range(4)))
sig = a[0] * b[2] + a[1] * b[3] - a[2] * b[0] - a[3] * b[1]
orders = M.moyal_orders(EA, EB, 4)
f5 = True
f5bad = True
for n in range(1, 5):
    target = (-sp.I * sig / 2) ** n / sp.factorial(n) * EA * EB
    f5 &= sp.simplify(orders[n] - target) == 0
    bad = (sp.I * sig / 2) ** n / sp.factorial(n) * EA * EB
    f5bad &= sp.simplify(orders[n] - bad) == 0
ok('F5 plane-wave Moyal terms (1/n!)(-i sigma/2)^n, n=1..4', f5)
tooth('T3 wrong phase sign +i sigma/2', f5bad)

# F6 parity on non-polynomial symbols
Fa = sp.exp(z1 / 3 + p2 / 2) * (z2 ** 2 + p1)
Ga = sp.sin(p1 + z2) * z1 * p2 ** 2 + sp.cos(z1 * p1)
o1 = M.moyal_orders(Fa, Ga, 4)
o2 = M.moyal_orders(Ga, Fa, 4)
f6 = all(sp.simplify(o2[n] - (-1) ** n * o1[n]) == 0 for n in range(5))
ok('F6 parity M_n(G,F)=(-1)^n M_n(F,G), n=0..4, non-polynomial', f6)
tooth('T2 parity with (+1)^n at n=1', sp.simplify(o2[1] - o1[1]) == 0)

# F7 polar form of Delta_zeta
Fg = sp.Function('F')(z1, z2, p1, p2)
R = lambda h: z1 * sp.diff(h, z1) + z2 * sp.diff(h, z2)
A = lambda h: z2 * sp.diff(h, z1) - z1 * sp.diff(h, z2)
lap = sp.diff(Fg, z1, 2) + sp.diff(Fg, z2, 2)
ok('F7 Delta_zeta = |zeta|^-2 (R^2 + Ang^2)', sp.simplify((R(R(Fg)) + A(A(Fg))) / (z1**2 + z2**2) - lap) == 0)

# F8 coefficient norms of the d/dzeta_i frame in the D_k basis, and the Wiener-bound integral
r2 = M.x2**2 + M.x3**2
w2 = M.x0**2 + M.x1**2
f8 = True
for i in range(2):
    cc = [sp.factor(M.pushforward(coef[k, i])) for k in range(4)]
    f8 &= sp.simplify(cc[0]**2 + cc[1]**2 - 1/r2) == 0
    f8 &= sp.simplify(cc[2]**2 + cc[3]**2 - w2/r2**2) == 0
c_ = M.x0*(M.x2**2 - M.x3**2) + 2*M.x1*M.x2*M.x3
cp_ = 2*M.x0*M.x2*M.x3 - M.x1*(M.x2**2 - M.x3**2)
z1c = [sp.factor(M.pushforward(coef[k, 0])) for k in range(4)]
z2c = [sp.factor(M.pushforward(coef[k, 1])) for k in range(4)]
f8 &= all(sp.simplify(u - v) == 0 for u, v in zip(z1c, [-M.x2/r2, -M.x3/r2, c_/r2**2, cp_/r2**2]))
f8 &= all(sp.simplify(u - v) == 0 for u, v in zip(z2c, [-M.x3/r2, M.x2/r2, cp_/r2**2, -c_/r2**2]))
ok('F8 printed frame (c, cprime) and coefficient norms 1/r, |w|/r^2', f8)
lam, rr = sp.symbols('lam rr', positive=True)
I2 = sp.integrate(2*sp.pi*rr*(1 + lam**2*rr**2)**-2, (rr, 0, sp.oo))
ok('F9 int_R2 (1+lam^2|u|^2)^-2 du = pi/lam^2', sp.simplify(I2 - sp.pi/lam**2) == 0)
const = sp.simplify((2*sp.pi)**-4 * (sp.pi/lam) * (2*sp.pi)**2 * (2*sp.pi))
ok('F10 Wiener-bound constant (2pi)^-4 (pi/(lam mu)) (2pi)^2 (2pi) = 1/(2 lam mu) [mu=1]', sp.simplify(const - 1/(2*lam)) == 0)
# F11 the C_3 example of the text and the model-window weight identity
fq, gq = M.x0**2, M.x0*M.x2
o = M.leaf_star_orders(fq, gq, 5)
C3 = sp.expand(-2*sp.I*o[3])
ok('F11 C_3(x0^2, x0 x2) = (3/2) ell^3 x2', sp.simplify(C3 - sp.Rational(3, 2)*ell**3*M.x2) == 0)
s_, t_, rs = sp.symbols('s t r_s', positive=True)
Nw = (2*sp.pi)**-2 * sp.pi*(s_/ell)**2 * sp.pi*(t_/rs)**2
eps = ell*rs/(s_*t_)
ok('F12 model-window weight = s^2t^2/(4 ell^2 r^2) and eps = (4 N)^(-1/2)', sp.simplify(Nw - s_**2*t_**2/(4*ell**2*rs**2)) == 0 and sp.simplify(eps - (4*Nw)**sp.Rational(-1, 2)) == 0)
# F13 commutators with the pair: [zeta_j, W(F)] = i W(d_pj F), [p_j, W(F)] = -i W(d_zj F)
f13 = True
for j in range(2):
    oz = M.moyal_orders(Y[j], Fa, 3); oz2 = M.moyal_orders(Fa, Y[j], 3)
    op = M.moyal_orders(Y[j+2], Fa, 3); op2 = M.moyal_orders(Fa, Y[j+2], 3)
    cz = sp.simplify(sum(oz) - sum(oz2) - sp.I*sp.diff(Fa, Y[j+2]))
    cpp = sp.simplify(sum(op) - sum(op2) + sp.I*sp.diff(Fa, Y[j]))
    f13 &= (cz == 0) and (cpp == 0)
ok('F13 [zeta_j,W(F)] = i W(d_p F), [p_j,W(F)] = -i W(d_zeta F) (non-polynomial F)', f13)

print('FRAME170 PASS=%d FAIL=%d TEETH_FIRED=%d' % (PASS, FAIL, TEETH))
print('ALL FRAME CHECKS PASS' if FAIL == 0 and TEETH == 3 and PASS == 15 else 'FRAME CHECKS INCOMPLETE')
