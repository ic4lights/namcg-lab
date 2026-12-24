r"""Proposal 270 r3: exact (sympy) backing for the payload's order-l^2 sentence (review-r2 F8, option (a)).

Setting of appH item 265: Euclidean section, closed nondegenerate omega, rho = |Pf omega|, G = omega^T omega,
J^nu = rho^{-1} d_mu(rho G^{mu nu}).  About a constant block omega0 (constant, nondegenerate) a constant direction
domega is closed, leaves J identically 0 (no x-dependence), and has drho = sign(Pf) dPf(omega0).domega.
Claims checked exactly:
  E1  Euler identity  sum_I omega_I dPf/domega_I = 2 Pf  (symbolic)
  E2  sum_I (dPf/domega_I)^2 = sum_I omega_I^2  (symbolic), so dPf(omega0) != 0 for omega0 != 0
  E3  at random rational nondegenerate omega0: rank dPf = 1, dim ker dPf = 5 (exact), and the constant
      directions in ker dPf have drho = 0 and dJ = 0 identically (J computed symbolically for omega0+t*domega)
  E4  a linear form on Lambda^2 vanishing on ker dPf(omega0) is a multiple of dPf(omega0) (exact nullspace)
Teeth: E1 with factor 1 must fail; at omega0 = 0 the kernel is 6-dimensional; a direction outside ker dPf has
drho != 0.  Run:  python exact_tangent_r3.py [seeds...]"""
import sys, random
import sympy as sp

pairs = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
w = sp.symbols('w01 w02 w03 w12 w13 w23')
def mat(v):
    M = sp.zeros(4, 4)
    for (i, j), a in zip(pairs, v):
        M[i, j] = a; M[j, i] = -a
    return M
def pf(v):
    return v[0]*v[5] - v[1]*v[4] + v[2]*v[3]
P = pf(w)
assert sp.expand(P**2 - mat(w).det()) == 0
grad = [sp.diff(P, a) for a in w]
E1 = sp.expand(sum(a*g for a, g in zip(w, grad)) - 2*P)
E2 = sp.expand(sum(g**2 for g in grad) - sum(a**2 for a in w))
print('E1 Euler residual (sum w dPf/dw - 2Pf) =', E1)
print('E2 residual (|grad Pf|^2 - |w|^2) =', E2)
T1 = sp.expand(sum(a*g for a, g in zip(w, grad)) - P)
assert E1 == 0 and E2 == 0 and T1 != 0
print('TOOTH E1 with factor 1: residual =', T1, '(nonzero: FIRED)')

x = sp.symbols('x0:4'); t = sp.Symbol('t')
def current(W):
    """J^nu = rho^{-1} d_mu(rho G^{mu nu}) with G = W^T W, rho = |Pf W| (sign fixed by the base point)."""
    G = W.T*W; Ginv = G.inv(); r = pf([W[i, j] for i, j in pairs])
    return [sp.simplify(sum(sp.diff(r*Ginv[m, n], x[m]) for m in range(4))/r) for n in range(4)]

seeds = [int(s) for s in sys.argv[1:]] or [1, 2, 3, 5, 8, 21]
for sd in seeds:
    R = random.Random(sd)
    while True:
        w0 = [sp.Rational(R.randint(-9, 9), R.randint(1, 5)) for _ in range(6)]
        if pf(w0) != 0: break
    sub = dict(zip(w, w0))
    g0 = sp.Matrix([[g.subs(sub) for g in grad]])
    ker = g0.nullspace()
    # E4: forms vanishing on ker dPf: solve L.k = 0 for all k in ker
    K = sp.Matrix.hstack(*ker)
    ann = K.T.nullspace()
    prop = sp.Matrix.hstack(ann[0], g0.T).rank() if len(ann) == 1 else None
    # E3: constant directions in ker dPf; drho and J along omega0 + t*domega (all constant, so J = 0 exactly)
    sgn = sp.sign(pf(w0))
    drho = [sp.simplify(sgn*(g0*k)[0]) for k in ker]
    Jmax = 0
    for k in ker:
        Wt = mat([a + t*b for a, b in zip(w0, list(k))])
        J = current(Wt)
        Jmax = max(Jmax, max(abs(sp.simplify(j)) for j in J) if any(j != 0 for j in J) else 0)
    out = [k for k in [sp.Matrix(w0)]]
    drho_out = sp.simplify(sgn*(g0*out[0])[0])
    print('seed=%d Pf(omega0)=%s rank dPf=%d dim ker dPf=%d drho on ker=%s max|J| on ker=%s '
          'annihilator dim=%d rank[ann,dPf]=%s drho(omega0 direction)=%s'
          % (sd, pf(w0), g0.rank(), len(ker), sorted(set(drho)), Jmax, len(ann), prop, drho_out))
    assert g0.rank() == 1 and len(ker) == 5 and set(drho) == {0} and Jmax == 0 and len(ann) == 1 and prop == 1
    assert drho_out == 2*abs(pf(w0)) != 0
z = sp.zeros(1, 6)
print('TOOTH omega0=0: dim ker dPf =', len(z.nullspace()), '(6, not 5: FIRED)')
assert len(z.nullspace()) == 6
print('SUMMARY exact: about every nondegenerate constant block the constant directions with dPf.domega=0 are closed,'
      ' have drho=0 and J=0, and fill the 5-dimensional tangent space of the level set of Pf; a linear form vanishing'
      ' there is proportional to dPf (hence to drho)')
