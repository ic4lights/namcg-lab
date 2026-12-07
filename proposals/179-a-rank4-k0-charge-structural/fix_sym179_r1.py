# one-off: appends checks A19, B10, B11, C7 to euler179_sym.py before the final verdict line; run once
import os
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'euler179_sym.py')
s = open(p, encoding='utf-8').read()
tail = "print('ALL PASS' if OK else 'SOME CHECK FAILED')"
assert s.count(tail) == 1 and 'A19' not in s
add = r'''
# ---------------------------------------------------------------- Part D: signs used in the payload
g2, g3 = sp.symbols('gamma2 gamma3', real=True)
wv = sp.Matrix([0, 0, g2, g3])
Em = sp.simplify((-ad(wv)).exp()); Ep = sp.simplify((ad(wv)).exp())
check('A19 E0 + w = Ad(exp(-w))E0 and -E0 + w = -Ad(exp(w))E0, w = g2 E2 + g3 E3 (so g = (-+(g2 + i g3), 1))',
      sp.simplify(Em * e(0) - (e(0) + wv)).is_zero_matrix and sp.simplify(-(Ep * e(0)) - (-e(0) + wv)).is_zero_matrix)
for sgn in (1, -1):
    y = lambda f: sgn * E[0](f) + g2 * E[2](f) + g3 * E[3](f)
    Xs = lambda f: sgn * X[0](f) + g2 * X[2](f) + g3 * X[3](f)
    c1 = sp.simplify(-2 * sp.pi * sp.I * y(psi) - (-(2 * sp.pi / ell) * Xs(psi))) == 0
    c2 = sp.simplify(-sp.I * y(psi) - (-(1 / ell) * Xs(psi))) == 0
    check('B10 sign %+d: -ln Delta = -2 pi i y = -(2pi/l)(+-X0 + g2 X2 + g3 X3) and k = -i y = -(1/l)(...)' % sgn, c1 and c2)
# Weyl quantization of zeta.p on L^2(R^2): (zeta.p + p.zeta)/2 = -i(zeta.grad + 1) = -X0/ell
weyl = sp.Rational(1, 2) * (-sp.I * (z1 * sp.diff(psi, z1) + z2 * sp.diff(psi, z2))
                            - sp.I * (sp.diff(z1 * psi, z1) + sp.diff(z2 * psi, z2)))
check('B11 Weyl(zeta.p) = -X0/ell, so k = -X0/ell (upper sign, gamma = 0) is the Weyl quantization of zeta.p',
      sp.simplify(weyl - (-X[0](psi) / ell)) == 0)
# group law (b,a)(b',a') = (b + conj(a) b', a a'); inverse and inversion invariance of O = {|b| < min(1,|a|)}
def mul(g, h_):
    return (g[0] + np.conj(g[1]) * h_[0], g[1] * h_[1])
def inv(g):
    return (-g[0] / np.conj(g[1]), 1 / g[1])
okinv = True; okO = True; nO = 0
for _ in range(5000):
    a_ = np.exp(rng.uniform(-5, 5)) * np.exp(1j * rng.uniform(0, 2 * np.pi))
    b_ = rng.uniform(0, 1) * min(1, abs(a_)) * np.exp(1j * rng.uniform(0, 2 * np.pi))
    g = (b_, a_); gi = inv(g); u_ = mul(g, gi)
    okinv = okinv and abs(u_[0]) < 1e-9 and abs(u_[1] - 1) < 1e-9
    nO += 1
    okO = okO and abs(gi[0]) < min(1, abs(gi[1])) * (1 + 1e-12)
    # factorization (b,a) = (0,a)(b/conj(a),1)
    f_ = mul((0, a_), (b_ / np.conj(a_), 1))
    okinv = okinv and abs(f_[0] - b_) < 1e-9 and abs(f_[1] - a_) < 1e-9
check('C7 inverse (b,a)^-1 = (-b/conj a, 1/a), factorization (b,a) = (0,a)(b/conj a,1), and O inversion-invariant (%d samples)' % nO,
      okinv and okO)
# off-default teeth: a point with |b| < |a| but |b| > 1 is in {|b|<|a|} and its inverse is not
g = (1.5, 3.0); gi = inv(g)
check('C8 negative control: g = (1.5, 3) has |b|<|a| but g^-1 violates |b|<|a| (why min(1,|a|) is used)',
      abs(g[0]) < abs(g[1]) and not abs(gi[0]) < abs(gi[1]))
'''
s = s.replace(tail, add + '\n' + tail)
open(p, 'w', encoding='utf-8', newline='\n').write(s)
print('appended')
