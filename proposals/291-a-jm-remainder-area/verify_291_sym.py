#!/usr/bin/env python3
"""Package 291, symbolic part.  Run from the repository root:
    python proposals/291-a-jm-remainder-area/verify_291_sym.py
Checks, on plane waves of the Weyl calculus of the constant block (exact for every Fourier mode):
 S1  i ad_chi, L_s and N_chi = i ad_chi - L_s act on e^{ikx} with chi = e^{iqx} by 2 sin(z/2), z, 2 sin(z/2) - z,
     z = q.theta.k; for chi of degree <= 2 the Bopp-shift form of N_chi vanishes identically, for degree 3 it does not.
 S2  antihermiticity of every generator: g(-q, k+q) = -g(q, k).
 S3  [N_chi, M_{x^mu}] = (J - M)_{s^mu}, s = theta d chi  (the dressed-cut difference of the 203 paragraph).
 S4  [i ad_chi, M_{x^mu}] = J_{s^mu} (undressed) and [L_s, M_{x^mu}] = M_{s^mu} (relabelling).
 S5  [N_chi, ad_l] = ad_{s^l} - ad^{(1)}_{s^l}: the rotated Gaussian operator differs from L by the odd Moyal
     remainder only; leading term of N_chi is -z^3/24.
 S6  planar-edge identity in 4D: sum_{a in Nrm} theta^{a alpha} d_a d_alpha has no normal-normal part, for random
     antisymmetric theta and random normal 2-planes, while the gradient-type control sum_{a in Nrm} d_a d_a does.
 S7  counterexample teeth: each identity is re-run with a perturbed ingredient and must fail.
"""
import random
import sympy as sp

ok_all = True


def report(name, ok):
    global ok_all
    ok_all &= bool(ok)
    print('%-58s %s' % (name, 'OK' if ok else 'FAIL'))


q2, q3, k2, k3, th, x2, x3 = sp.symbols('q2 q3 k2 k3 theta x2 x3', real=True)
q = sp.Matrix([q2, q3])
k = sp.Matrix([k2, k3])
Th = sp.Matrix([[0, th], [-th, 0]])               # theta^{23} = theta
z = (q.T * Th * k)[0]                              # q.theta.k
x = sp.Matrix([x2, x3])
E = lambda v: sp.exp(sp.I * (v.T * x)[0])

# Moyal product of plane waves: e^{ipx} * e^{ikx} = e^{-(i/2) p.theta.k} e^{i(p+k)x}
def star(p, kk):
    return sp.exp(-sp.I * (p.T * Th * kk)[0] / 2) * E(p + kk)


# S1: i ad_chi e^{ikx} with chi = e^{iqx}
iad = sp.I * (star(q, k) - star(k, q))
g_full = sp.simplify(sp.expand_complex(sp.simplify(iad / E(q + k))))
report('S1 i ad_chi -> 2 sin(z/2)', sp.simplify(sp.expand_complex(g_full - 2 * sp.sin(z / 2))) == 0)
# L_s e^{ikx} = s.grad e^{ikx}, s^a = theta^{ab} d_b chi
chi = E(q)
s = Th * sp.Matrix([sp.diff(chi, x2), sp.diff(chi, x3)])
phi = E(k)
Ls = (s.T * sp.Matrix([sp.diff(phi, x2), sp.diff(phi, x3)]))[0]
g_flow = sp.simplify(Ls / E(q + k))
report('S1 L_s -> z', sp.simplify(g_flow - z) == 0)
g_rem = 2 * sp.sin(z / 2) - z
w = sp.Symbol('w')
lead = sp.series(2 * sp.sin(w / 2) - w, w, 0, 5).removeO()
report('S1 N_chi kernel 2 sin(z/2) - z = -z^3/24 + O(z^5)', sp.simplify(lead + w ** 3 / 24) == 0)
# Bopp-shift form on polynomials: N phi(x) = i[chi(x - u) - chi(x + u) + 2 u.grad chi], u = theta k/2
u2, u3 = sp.symbols('u2 u3', real=True)
cs = sp.symbols('c0:10', real=True)
poly2 = cs[0] + cs[1] * x2 + cs[2] * x3 + cs[3] * x2 ** 2 + cs[4] * x2 * x3 + cs[5] * x3 ** 2
poly3 = poly2 + cs[6] * x2 ** 3 + cs[7] * x2 ** 2 * x3


def bopp(f):
    sh = lambda sgn: f.subs({x2: x2 + sgn * u2, x3: x3 + sgn * u3}, simultaneous=True)
    return sp.expand(sh(-1) - sh(1) + 2 * (u2 * sp.diff(f, x2) + u3 * sp.diff(f, x3)))


report('S1 N_chi = 0 for chi of degree <= 2 (s affine)', bopp(poly2) == 0)
report('S1 N_chi != 0 for chi of degree 3 (teeth)', bopp(poly3) != 0)

# S2 antihermiticity: g(-q, k+q) = -g(q, k)
zq = lambda qq, kk: (qq.T * Th * kk)[0]
for name, g in (('full', lambda Q, K: 2 * sp.sin(zq(Q, K) / 2)), ('flow', lambda Q, K: zq(Q, K)),
                ('rem', lambda Q, K: 2 * sp.sin(zq(Q, K) / 2) - zq(Q, K)), ('rem3', lambda Q, K: -zq(Q, K) ** 3 / 24)):
    report('S2 antihermitian: %s' % name, sp.simplify(g(-q, k + q) + g(q, k)) == 0)
# teeth: the unrotated (gradient-type) kernel is not antihermitian
gg = lambda Q, K: 2 * sp.sin(th * (Q.T * K)[0] / 2) - th * (Q.T * K)[0]
report('S2 teeth: gradient-type kernel NOT antihermitian', sp.simplify(gg(-q, k + q) + gg(q, k)) != 0)

# S3-S4: commutators with M_{x^mu}.  In plane waves, x^mu e^{ikx} = -i d/dk_mu e^{ikx}, so
# [G, M_{x^mu}] e^{ikx} = -i (d g/d k_mu) e^{i(q+k)x}  for G with kernel g(q,k).
# J_f e^{ikx} = cos(z/2) e^{i(q+k)x} for f = e^{iqx};  M_f e^{ikx} = e^{i(q+k)x}.
sq_ = Th * sp.I * q                                # s = theta d chi = i theta q e^{iqx}
for mu, kmu in ((0, k2), (1, k3)):
    comm_rem = -sp.I * sp.diff(g_rem, kmu)
    target = sq_[mu] * (sp.cos(z / 2) - 1)       # (J - M)_{s^mu}
    report('S3 [N_chi, M_x^%d] = (J-M)_{s^%d}' % (mu + 2, mu + 2), sp.simplify(comm_rem - target) == 0)
    comm_full = -sp.I * sp.diff(2 * sp.sin(z / 2), kmu)
    report('S4 [i ad_chi, M_x^%d] = J_{s^%d}' % (mu + 2, mu + 2), sp.simplify(comm_full - sq_[mu] * sp.cos(z / 2)) == 0)
    comm_flow = -sp.I * sp.diff(z, kmu)
    report('S4 [L_s, M_x^%d] = M_{s^%d}' % (mu + 2, mu + 2), sp.simplify(comm_flow - sq_[mu]) == 0)
    # teeth: the full generator is not (J - M)
    report('S3 teeth: [i ad, M_x] != (J-M)_s', sp.simplify(comm_full - target) != 0)

# S5: ad_l e^{ikx} = [x^l, e^{ikx}]_* = -(theta k)^l e^{ikx};  [G, ad_l] kernel = ((theta q)^l) g(q,k)
#     ad_f e^{ikx} for f = e^{iqx}: -2i sin(z/2); ad^{(1)}_f: i theta^{ab} d_a f d_b -> -z (times e^{i(q+k)x})
thq = Th * q
for l in (0, 1):
    lhs = thq[l] * g_rem                                    # [N_chi, ad_l]
    s_l = sp.I * thq[l]                                     # s^l = i (theta q)^l e^{iqx}
    ad_s = s_l * (-2 * sp.I * sp.sin(z / 2))
    ad1_s = s_l * (-sp.I * z)
    report('S5 [N_chi, ad_%d] = ad_{s} - ad^(1)_{s}' % (l + 2), sp.simplify(lhs - (ad_s - ad1_s)) == 0)
    report('S5 teeth: [i ad_chi, ad_%d] != ad_s - ad^(1)_s' % (l + 2),
           sp.simplify(thq[l] * 2 * sp.sin(z / 2) - (ad_s - ad1_s)) != 0)
# direct check of the plane-wave form of ad_l
xl = [x2, x3]
for l in (0, 1):
    # [x^l, f]_* = i theta^{lb} d_b f exactly
    adl = sp.I * sum(Th[l, b] * sp.diff(phi, xl[b]) for b in range(2))
    report('S5 ad_%d e^{ikx} = -(theta k)^%d e^{ikx}' % (l + 2, l + 2), sp.simplify(adl / phi + (Th * k)[l]) == 0)

# S6: planar-edge identity in 4D. For a normal 2-plane with orthonormal basis n1, n2 and the projector Pn,
#     sum_{a,d} Pn_{ad} theta^{a alpha} d_d d_alpha = d^T (Pn theta) d; its normal-normal block
#     (n_i^T Pn theta n_j, symmetrised) vanishes; only normal-tangential terms remain (a tangential derivative).
random.seed(291)
x4 = sp.symbols('y0:4', real=True)
for trial in range(4):
    A = sp.Matrix(4, 4, lambda i, j: sp.Rational(random.randint(-9, 9), random.randint(1, 5)))
    T4 = A - A.T                                            # random antisymmetric theta
    v1 = sp.Matrix([sp.Rational(random.randint(-5, 5), 3) for _ in range(4)])
    v2 = sp.Matrix([sp.Rational(random.randint(-5, 5), 2) for _ in range(4)])
    B = sp.Matrix.hstack(v1, v2)
    Pn = B * (B.T * B).inv() * B.T                          # projector onto the normal plane
    Q4 = Pn * T4                                            # bilinear form of d_d d_alpha
    Qs = (Q4 + Q4.T) / 2
    NN = sp.simplify(B.T * Qs * B)                          # normal-normal block
    Pt = sp.eye(4) - Pn
    NT = sp.simplify(Pt * Qs * Pn)
    report('S6 trial %d: normal-normal block of Pn.theta is zero' % trial, NN == sp.zeros(2, 2))
    report('S6 trial %d: normal-tangential block nonzero (tangential derivative)' % trial, NT != sp.zeros(4, 4))
    # teeth: a gradient-type contraction (Pn.delta) has a nonzero normal-normal block
    report('S6 trial %d teeth: Pn.delta has NN block' % trial, sp.simplify(B.T * Pn * B) != sp.zeros(2, 2))
    # full contraction with delta: d_a (theta d)^a = 0 identically
    report('S6 trial %d: delta-contraction d.theta.d = 0' % trial, sp.simplify((T4 + T4.T) / 2) == sp.zeros(4, 4))

print('ALL SYMBOLIC CHECKS: %s' % ('PASS' if ok_all else 'FAIL'))
raise SystemExit(0 if ok_all else 1)
