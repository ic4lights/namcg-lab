r"""Item 183 symbolic checks, part 1: Theta^{-1}, orderings, Euler form, test (d), S_2 operator.
Run: python proposals/183-a-rank4-k0-noncentral-theta/s183_sym.py   (needs s183_lib.py alongside)
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from s183_lib import *  # noqa: F401,F403
import sympy as sp

# ---- 1. realization, Pfaffian, inverse, Duflo-Moore form, divergence identity
ok = all(zero(comm(X(a), X(b))(psi) - I*Th[a, b]*psi) for a in range(4) for b in range(4))
check('brackets [X_k,X_l] = i Theta^{kl} on generic psi', ok)
pf = sp.simplify(Th[0, 1]*Th[2, 3] - Th[0, 2]*Th[1, 3] + Th[0, 3]*Th[1, 2])
check('Pf Theta = l^4 |zeta|^2 = l^2 (x_2^2 + x_3^2)', zero(pf - l**4*(z1**2 + z2**2)))
check('T Theta = 1', sp.simplify(T*Th - sp.eye(4)) == sp.zeros(4, 4))
print('T entries (nonzero):', {(a, b): T[a, b] for a in range(4) for b in range(4) if T[a, b] != 0})
check('closed form Theta^{-1} = -Theta/Pf Theta (Theta^2 = -Pf Theta 1)',
      sp.simplify(T + Th/pf) == sp.zeros(4, 4) and sp.simplify(Th*Th + pf*sp.eye(4)) == sp.zeros(4, 4))
check('CTRL zdeg: degree of x0^2/r^2 is 0, of 1/r^2 is -2, of x0^2 is 2',
      zdeg((z1*p1 + z2*p2)**2/(z1**2 + z2**2)) == 0 and zdeg(1/(z1**2 + z2**2)) == -2 and zdeg((z1*p1 + z2*p2)**2) == 2)
check('T vanishes on the blocks {0,1}x{0,1} and {2,3}x{2,3}',
      all(T[a, b] == 0 for a in range(4) for b in range(4) if (a < 2) == (b < 2)))
check('|T_{mu nu}| = (C/(2 pi l^2)) |zeta_j|/|zeta|, C = 2 pi/|zeta| (Duflo-Moore)',
      all(any(zero((T[a, b]*l**2*r)**2 - u**2/r**2) for u in (z1, z2))
          for a in range(4) for b in range(4) if T[a, b] != 0))
ok = all(zero(sum(comm(X(mu), mul(T[mu, nu]))(psi) for mu in range(4)) + 2*I*l*T[0, nu]*psi) for nu in range(4))
check('sum_mu [X^mu, T_{mu nu}] = -2 i l T_{0 nu}  (tr ad E_0 = 2)', ok)

# ---- 2. Weyl converter controls
check('CTRL Weyl converter: zeta_1 p_1-hat -> zeta_1 p_1 + i/2',
      zero(weyl_symbol(lambda f: z1*(-I*sp.diff(f, z1))) - (z1*p1 + I/2)))
check('Weyl symbols of X_k are x_k (quadratic/linear in zeta, p)', all(zero(weyl_symbol(X(k)) - XS[k]) for k in range(4)))

# ---- 3. positive control: constant-Theta Heisenberg class
q1, q2 = sp.symbols('q1 q2', real=True)
Xc = [lambda f: q1*f, lambda f: q2*f, lambda f: -I*sp.diff(f, q1), lambda f: -I*sp.diff(f, q2)]
phi = sp.Function('phi')(q1, q2)
Thc = sp.zeros(4, 4); Thc[0, 2] = 1; Thc[2, 0] = -1; Thc[1, 3] = 1; Thc[3, 1] = -1
Tc = Thc.inv()
Hc = add(comp(Xc[0], Xc[0]), comp(Xc[2], Xc[2]), acomm_half(Xc[0], Xc[3]), Xc[1])
vals = [sp.expand(K0_word(Hc, w, Tm=Tc, Xf=lambda k: Xc[k])(phi)) for w in WORDS]
target_c = sp.expand(I*(comp(Xc[0], Xc[0])(phi) + comp(Xc[2], Xc[2])(phi) + acomm_half(Xc[0], Xc[3])(phi)) + I/2*Xc[1](phi))
check('CTRL constant Theta: six orderings coincide, = (i/2)W(eps h) = i h_2 + (i/2) h_1', all(zero(v - target_c) for v in vals))

# ---- 4. linear h
a = sp.symbols('a0:4', real=True)
Hlin = add(*[X(k) for k in range(4)], coeffs=list(a))
res = {w: sp.expand(K0_word(Hlin, w)(psi) - I/2*Hlin(psi)) for w in WORDS}
print('linear h: K_0^{word} - (i/2) h:', {k: sp.simplify(v/psi) for k, v in res.items()})
check('linear h: TCX, CTX, XTC, XCT give exactly (i/2) h', all(zero(res[k]) for k in ('TCX', 'CTX', 'XTC', 'XCT')))
check('linear h: TXC = (i/2)h - l a0, CXT = (i/2)h + l a0', zero(res['TXC'] + l*a[0]*psi) and zero(res['CXT'] - l*a[0]*psi))
check('CTRL linear h with a0 = 0: all six coincide', all(zero(v.subs(a[0], 0)) for v in res.values()))

# ---- 5. Q_2 and the coefficient class: reversal-symmetric pair averages vs K_0^W = (i/2) Q(eps h)
tests = {}
for i_ in range(4):
    for j_ in range(i_, 4):
        tests['{X%d,X%d}/2' % (i_, j_)] = acomm_half(X(i_), X(j_))
tests['g'] = mul(g)
tests['{g,X0}/2'] = acomm_half(mul(g), X(0))
tests['{g,X1}/2'] = acomm_half(mul(g), X(1))
nonzero = {}
deg_ok = True
for name, H in tests.items():
    hW = weyl_symbol(H)
    targ = sp.expand(I/2*eps(hW))
    for w in ('TXC', 'TCX', 'XTC'):
        dv = sp.simplify(weyl_symbol(K0_pair(H, w)) - targ)
        if dv != 0:
            nonzero[(name, w + '+' + REV[w])] = dv
        if not name.startswith('{g') and name != 'g':
            single = [sp.expand(weyl_symbol(K0_word(H, ww)) - targ) for ww in (w, REV[w])]
            for sdev in single:
                if sdev != 0 and hW != 0:
                    deg_ok &= zdeg(sdev) < zdeg(hW)
print('nonzero pair deviations from K_0^W:', nonzero)
check('principal symbol: on Q_2 every single word deviates from (i/2)Q(eps h) only in lower zeta-degree', deg_ok)
expect = {('{X0,X0}/2', 'TXC+CXT'): -I*l**2/2, ('{X0,X0}/2', 'TCX+XCT'): I*l**2/2, ('{X0,X0}/2', 'XTC+CTX'): I*l**2/2,
          ('{X1,X1}/2', 'TXC+CXT'): I*l**2/2, ('{X1,X1}/2', 'TCX+XCT'): -I*l**2/2, ('{X1,X1}/2', 'XTC+CTX'): -I*l**2/2}
check('pair deviations on Q_2 and {g, X0}, {g, X1}, g: nonzero only on X0^2, X1^2, equal to -+ (i/2) l^2',
      set(nonzero) == set(expect) and all(zero(nonzero[k] - v) for k, v in expect.items()))

# ---- 6. test (d) and the S_2 operator
gam2, gam3 = sp.symbols('gamma2 gamma3', real=True)
for sgn in (1, -1):
    kop = add(X(0), X(2), X(3), coeffs=[-sgn/l, -gam2/l, -gam3/l])
    H2k = add(X(0), X(2), X(3), coeffs=[-2*sgn/l, -2*gam2/l, -2*gam3/l])
    for w in ('TCX', 'XTC', 'TXC'):
        check('test(d) sign %+d pair %s+%s: -i K_0[2k] = k exactly' % (sgn, w, REV[w]),
              zero(-I*K0_pair(H2k, w)(psi) - kop(psi)))
for wv, lab in (((1, 1, -1, 1), 'time on E2'), ((1, 1, 1, -1), 'time on E3'), ((1, 1, 1, 1), 'all equal')):
    box = add(*[comp(X(k), X(k)) for k in range(4)], coeffs=list(wv))
    boxW = weyl_symbol(box)
    check('S_2 operator (%s): Weyl symbol of box_w is sum_l w_l x_l^2' % lab,
          zero(boxW - sp.expand(sum(wv[k]*XS[k]**2 for k in range(4)))))
    for w in ('TXC', 'TCX', 'XTC'):
        check('S_2 operator (%s), pair %s+%s: -i K_0[box_w] = box_w exactly' % (lab, w, REV[w]),
              zero(-I*K0_pair(box, w)(psi) - box(psi)))
    check('S_2 operator (%s): -i K_0[box_w] has zeta-degree 2, hence equals no k' % lab, zdeg(boxW) == 2)
# off-stationary control: w0 != w1 makes the pairs disagree (the x0^2 and x1^2 spreads no longer cancel)
box_bad = add(*[comp(X(k), X(k)) for k in range(4)], coeffs=[1, -1, 1, 1])
dd = sp.expand(K0_pair(box_bad, 'TXC')(psi) - K0_pair(box_bad, 'TCX')(psi))
check('CTRL w0 != w1: pairs A and B differ on box_w (by -2 i l^2)', zero(dd + 2*I*l**2*psi))

# ---- 7. negative control
check('NEG-CTRL T -> Theta breaks K_0[h] = (i/2) h on linear h',
      not zero(K0_word(Hlin, 'TCX', Tm=Th)(psi) - I/2*Hlin(psi)))
sys.exit(finish())
