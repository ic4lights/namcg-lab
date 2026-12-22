"""Deterministic proof of the identity (I2-cov) over Q(theta1) (proposal 265).

Reduction: (i) every term is covariant under constant O(4) acting on chart and matrix index together (delta preserved),
so omega(p) may be taken in block form; (ii) the identity is invariant under omega -> c*omega, so theta2 = 1.
At p the residual Delta = Ric - RHS depends on omega0 = block(theta1, 1), j1 = d omega(p), j2 = dd omega(p), and is
L(j2) + Q(j1) with L linear and Q quadratic (each term carries exactly two derivatives).
Check: L(e_k) = 0 on the 80 degree-3 varpi monomials (j1 = 0); Q(e_i) = 0 and Q(e_i + e_j) = 0 on the 40 degree-2
varpi monomials (j2 = 0), all i <= j  ->  Q = 0 by polarization.  Arithmetic in the field Q(theta1), exact.
Teeth: the same check with the T1 weight 1/4 -> 1/3 must fail; with the omega-dJ weight -1 -> +1 must fail.
"""
import sys
import time
import sympy as sp
from sympy import QQ
import jet2
t = sp.Symbol('theta1', positive=True)
K = QQ.frac_field(t)
jet2.FIELD = K
from jet2 import Basis, Geo, closed_omega, conv
from onshell2 import MON2, MON3, coeffs_to_varpi
from identity_core import residual

B = Basis(2)
th1 = K.from_sympy(t)
w0 = [[conv(0)] * 4 for _ in range(4)]
w0[0][1] = -conv(1) / th1
w0[1][0] = conv(1) / th1
w0[2][3] = -conv(1)
w0[3][2] = conv(1)
n2, n3 = 4 * len(MON2), 4 * len(MON3)
Z = conv(0)


def geo(v2, v3):
    return Geo(closed_omega(B, w0, coeffs_to_varpi(v2, v3), exact=True))


def maxres(g, coeffs=None):
    r = residual(g) if coeffs is None else residual(g, coeffs)
    return [r[m][n] for m in range(4) for n in range(4) if r[m][n] != Z]


def unit(n, i):
    v = [Z] * n
    v[i] = conv(1)
    return v


if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else 'all'
    t0 = time.time()
    bad = 0
    if mode in ('all', 'L'):
        for k in range(n3):
            if maxres(geo([Z] * n2, unit(n3, k))):
                bad += 1
        print(f'L: {n3} linear directions checked, nonzero residuals: {bad}  ({time.time()-t0:.0f}s)')
    if mode in ('all', 'Q'):
        badq = 0
        cnt = 0
        i0 = int(sys.argv[2]) if len(sys.argv) > 2 else 0
        i1 = int(sys.argv[3]) if len(sys.argv) > 3 else n2
        for i in range(i0, i1):
            for j in range(i, n2):
                v = unit(n2, i)
                if j != i:
                    v[j] = conv(1)
                cnt += 1
                if maxres(geo(v, [Z] * n3)):
                    badq += 1
        print(f'Q (i in [{i0},{i1})): {cnt} quadratic polarization directions checked, nonzero residuals: {badq}  ({time.time()-t0:.0f}s)')
        bad += badq
    if mode in ('all', 'teeth'):
        v = unit(n2, 3); v[17] = conv(1)
        g = geo(v, [Z] * n3)
        r13 = maxres(g, (1, 3, -1, 2, -1, 2, -1, 1, 1, 1, -1, 1))
        v3 = unit(n3, 11)
        g2 = geo([Z] * n2, v3)
        rw = maxres(g2, (1, 4, -1, 2, -1, 2, -1, 1, 1, 1, 1, 1))
        print('TEETH T1 weight 1/3: nonzero entries', len(r13), '| omega-dJ weight +1: nonzero entries', len(rw))
        if r13:
            print('  sample residual (T1 1/3):', K.to_sympy(r13[0]))
    print('IDENTITY PROVED over Q(theta1)' if bad == 0 and mode == 'all' else f'bad={bad}')
