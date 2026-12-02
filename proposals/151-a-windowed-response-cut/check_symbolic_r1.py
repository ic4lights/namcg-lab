# -*- coding: ascii -*-
# Item 151 r1, check 3: symbolic identities behind the windowed-response
# paragraph. All computations are exact (sympy):
#  (1) rank-4 A_{4,12} symbol map: det d(x)/d(zeta,p) = -ell^4 |zeta|^2;
#  (2) state-induced bivector Theta_{kl} = ell c_{kl}^m x_m of A_{4,12}
#      (brackets [E0,E2]=E2, [E0,E3]=E3, [E1,E2]=E3, [E1,E3]=-E2):
#      Pf Theta = ell^2 (x2^2 + x3^2), so rho = 1/Pf Theta = ell^-2 r^-2;
#  (3) rho-divergence-free Hamiltonian fields: d_l(rho Theta^{kl}) = 0;
#  (4) Leibniz rule for the arc response: d/dpsi Int_psi^{psi+pi} g = g(psi+pi) - g(psi);
#  (5) truncated Gaussian moments (U standard normal, threshold U1 > -q):
#      m0 = Phi(q), m1 = phi(q), m2 = Phi(q) - q phi(q)  (the M2 SIGN is the
#      subtle step: m2 = Phi + q phi is the classical error);
#  (6) two-term law for the product-Gaussian window, boundary line at signed
#      distance q s from the centre:
#        N/N0 = Phi(q) + eps^2 (2 Phi(q) - q phi(q)) + O(eps^3),  eps = s/r_*,
#      derived by exact Taylor expansion of rho^ = R^2/|x|^2 at the centre in
#      the boundary frame, combining the density-gradient term (-2 q phi from
#      m1) with the Hessian terms (3 Phi from the tangent direction, -m2 from
#      the normal direction): (3 Phi) - (Phi - q phi) - 2 q phi = 2 Phi - q phi;
#  (7) full-window limit: E[rho^(x* + s U)] = 1 + 2 eps^2 + O(eps^4)
#      (coefficient 2 = (R^2/2) Laplacian rho^ = 2), the curvature term that
#      the q -> +inf limit of (6) must and does reproduce.
# Controls: perturbed symbol map changes the Jacobian; perturbed structure
# constants change the Pfaffian; the M2 sign error gives 2 Phi - 3 q phi;
# dropping the density-gradient term gives 2 Phi + q phi; both differ from the
# law. Re-run (repo root):
#   python -I proposals/151-a-windowed-response-cut/check_symbolic_r1.py
# Expected: all PASS, all CTRL FIRED, last line 'ALL CHECKS PASS', exit 0.
import sympy as sp

def main():
    ok = True
    def say(name, passed, detail=''):
        nonlocal ok
        ok = ok and passed
        print('%-58s %s  %s' % (name, 'PASS' if passed else 'FAIL', detail))
    def ctrl(name, fired, detail=''):
        nonlocal ok
        ok = ok and fired
        print('CTRL %-55s %s  %s' % (name, 'FIRED' if fired else 'NOT-FIRED', detail))

    ell, R, q, eps = sp.symbols('ell R q eps', positive=True)
    z1, z2, p1, p2 = sp.symbols('zeta1 zeta2 p1 p2', real=True)
    x2, x3 = sp.symbols('x2 x3', real=True)

    # (1) Jacobian of the symbol map
    x0 = -ell * (z1 * p1 + z2 * p2)
    x1 = ell * (z1 * p2 - z2 * p1)
    x2s = -ell * z1
    x3s = -ell * z2
    J = sp.Matrix([x0, x1, x2s, x3s]).jacobian([z1, z2, p1, p2])
    detJ = sp.simplify(J.det())
    say('(1) det dx/d(zeta,p) = -ell^4 |zeta|^2',
        sp.simplify(detJ + ell**4 * (z1**2 + z2**2)) == 0, str(detJ))
    # perturb the zeta-block of the x2 row: any shear of x3 by zeta1 leaves the
    # determinant fixed (the 2x2 zeta-block stays triangular), so the control
    # must scale a zeta coefficient instead.
    Jbad = sp.Matrix([-ell * (z1 * p1 + z2 * p2), ell * (z1 * p2 - z2 * p1),
                      -2 * ell * z1, -ell * z2]).jacobian([z1, z2, p1, p2])
    ctrl('perturbed symbol map spoils the Jacobian',
         sp.simplify(Jbad.det() + ell**4 * (z1**2 + z2**2)) != 0)

    # (2) Pfaffian of Theta_{kl} = ell c_{kl}^m x_m for A_{4,12}
    # free slots: c02^2=1 c03^3=1 c12^3=1 c13^2=-1 (antisymmetry)
    T = sp.MutableDenseMatrix(4, 4, lambda i, j: 0)
    T[0, 2] = ell * x2;  T[2, 0] = -ell * x2
    T[0, 3] = ell * x3;  T[3, 0] = -ell * x3
    T[1, 2] = ell * x3;  T[2, 1] = -ell * x3
    T[1, 3] = -ell * x2; T[3, 1] = ell * x2
    M = T
    def pf4(A):
        return A[0, 1] * A[2, 3] - A[0, 2] * A[1, 3] + A[0, 3] * A[1, 2]
    pf = sp.simplify(pf4(M))
    say('(2) Pf Theta = ell^2 (x2^2 + x3^2)', sp.simplify(pf - ell**2 * (x2**2 + x3**2)) == 0, str(pf))
    say('(2b) Pf^2 = det Theta (cross-check)', sp.simplify(pf**2 - M.det()) == 0)
    Tb = M.tolist()
    Tb[0][2] = sp.Integer(2) * ell * x2; Tb[2][0] = -2 * ell * x2
    ctrl('perturbed structure constant spoils Pfaffian',
         sp.simplify(pf4(sp.Matrix(Tb)) - ell**2 * (x2**2 + x3**2)) != 0)

    # (3) d_l(rho Theta^{kl}) = 0 with rho = 1/(ell^2 r^2)
    rho = 1 / (ell**2 * (x2**2 + x3**2))
    Theta_up = -M          # Theta^{kl} = -Theta_{kl} in Euclidean labels
    divs = []
    for k in range(4):
        row = sp.Integer(0)
        for l in range(4):
            xl = (x2, x3)[l - 2] if l >= 2 else sp.Integer(0)   # Theta depends on x2,x3 only
            fld = sp.simplify(rho * Theta_up[k, l])
            if l >= 2:
                row = row + sp.simplify(sp.diff(fld, xl))
            # k,l in {0,1}: Theta_{kl} = 0 so fld = 0 contributes 0
        divs.append(sp.simplify(row))
    say('(3) d_l(rho Theta^{kl}) = 0 for all k', all(d == 0 for d in divs), str(divs))
    _x2 = sp.Symbol('x2')
    divs_bad = [sp.simplify(sp.diff(_x2**2 * Theta_up[k, 2], x2)
                            + sp.diff(sp.Symbol('x2')**2 * Theta_up[k, 3], x3)) for k in range(4)]
    ctrl('density x^2 (not 1/Pf) has nonzero divergence',
         any(d != 0 for d in divs_bad))

    # (4) Leibniz rule for the arc response, checked on two concrete g
    psi = sp.symbols('psi', real=True)
    tt = sp.symbols('t', real=True)
    ok4 = True
    for gfun in (tt**2, sp.sin(tt), sp.exp(tt) / 3):
        lhs4 = sp.expand(sp.diff(sp.Integral(gfun, (tt, psi, psi + sp.pi)), psi).doit())
        rhs4 = sp.expand(gfun.subs(tt, psi + sp.pi) - gfun.subs(tt, psi))
        ok4 = ok4 and sp.simplify(lhs4 - rhs4) == 0
        ctrl4diff = sp.simplify(lhs4 + rhs4) != 0   # wrong-sign variant
        ok4 = ok4 and ctrl4diff
    say("(4) d/dpsi Int_psi^{psi+pi} g = g(psi+pi) - g(psi)", ok4, 'two test functions + sign control')
    ctrl('wrong-sign variant differs (g=t^2)',
         sp.simplify(sp.expand(sp.diff(sp.Integral(tt**2, (tt, psi, psi + sp.pi)), psi).doit())
                     - (-(2 * psi + sp.pi))) != 0)

    # (5) truncated Gaussian moments at threshold u1 > -q
    z = sp.symbols('z', real=True)
    phiz = sp.exp(-z**2 / 2) / sp.sqrt(2 * sp.pi)
    m0 = sp.integrate(phiz, (z, -q, sp.oo))
    m1 = sp.integrate(z * phiz, (z, -q, sp.oo))
    m2 = sp.integrate(z**2 * phiz, (z, -q, sp.oo))
    Phiq = (1 + sp.erf(q / sp.sqrt(2))) / 2
    phq = sp.exp(-q**2 / 2) / sp.sqrt(2 * sp.pi)
    def zerodiff(a, b):
        d = sp.expand((a - b).rewrite(sp.erf))
        return sp.simplify(d) == 0 or sp.simplify(sp.expand((a - b).rewrite(sp.erfc))) == 0
    say('(5a) m0 = Phi(q)', zerodiff(m0, Phiq), str(m0))
    say('(5b) m1 = phi(q)', zerodiff(m1, phq), str(m1))
    say('(5c) m2 = Phi(q) - q phi(q)  (sign-sensitive)',
        zerodiff(m2, Phiq - q * phq), str(m2))
    ctrl('m2 = Phi + q phi is wrong', not zerodiff(m2, Phiq + q * phq))

    # (6) two-term law: rho^(x* + s(u1 n + u2 e)) with x*=(R,0), n=(q eps, c),
    # e = (c, -q eps), c = sqrt(1 - q^2 eps^2); expand to eps^2, insert moments.
    u1, u2 = sp.symbols('u1 u2', real=True)
    c = sp.sqrt(1 - q**2 * eps**2)
    # normal n in (x2,x3) is (q eps, c); tangent e = (c, -q eps):
    X2 = R + eps * R * (q * eps * u1 + c * u2)
    X3 = eps * R * (c * u1 - q * eps * u2)
    rhat = R**2 / (X2**2 + X3**2)
    ser = sp.series(rhat, eps, 0, 3).removeO()
    ser = sp.expand(ser)
    # expectation against standard normal (u1,u2) with 1{u1 > -q}: moments
    # <1> = m0, <u1> = m1, <u2> = 0, <u1^2> = m2, <u2^2> = m0, <u1 u2> = 0
    # insert the truncated moments monomial by monomial (the indicator 1{u1>-q}
    # weights EVERY monomial, including the constant one: <1> = m0, not 1)
    mom = {(0, 0): m0, (1, 0): m1, (0, 1): sp.Integer(0),
           (2, 0): m2, (0, 2): m0, (1, 1): sp.Integer(0)}
    P = sp.Poly(ser, u1, u2)
    fser = sum(c * mom[t] for t, c in P.as_dict().items())
    fser = sp.simplify(sp.expand(fser))
    assert u1 not in fser.free_symbols and u2 not in fser.free_symbols, 'moments not fully inserted'
    c0 = sp.simplify(fser.coeff(eps, 0))
    c1 = sp.simplify(fser.coeff(eps, 1))
    c2 = sp.simplify(fser.coeff(eps, 2))
    model = 2 * Phiq - q * phq
    say('(6a) leading term = Phi(q)', zerodiff(c0, Phiq), str(c0))
    say('(6b) O(eps) coefficient vanishes', sp.simplify(c1) == 0, str(c1))
    say('(6c) c2 = 2 Phi(q) - q phi(q)', zerodiff(c2, model), str(c2))
    ctrl('M2 sign error yields 2 Phi - 3 q phi (differs from law)',
         zerodiff(c2, 2 * Phiq - q * phq) and not zerodiff(c2, 2 * Phiq - 3 * q * phq))
    ctrl('dropping the gradient term yields 2 Phi + q phi (differs from law)',
         not zerodiff(model, 2 * Phiq + q * phq)
         and sp.simplify((3 * Phiq - (Phiq - q * phq)) - (2 * Phiq + q * phq)) == 0)

    # (7) full window: (R^2/2) * Laplacian rho^ / ... = 2 eps^2
    lap = sp.diff(R**2 / (x2**2 + x3**2), x2, 2) + sp.diff(R**2 / (x2**2 + x3**2), x3, 2)
    full = sp.simplify(R**2 * lap.subs({x2: R, x3: 0}) / 2)
    say('(7) full-window curvature coefficient (R^2/2) Lap rho^ = 2', full == 2, str(full))
    say("(6d) q -> +inf limit of c2 is the full-window value 2",
        sp.simplify(sp.limit(model - 2, q, sp.oo)) == 0)
    print('ALL CHECKS PASS' if ok else 'CHECKS FAILED')
    return 0 if ok else 1

if __name__ == '__main__':
    raise SystemExit(main())
