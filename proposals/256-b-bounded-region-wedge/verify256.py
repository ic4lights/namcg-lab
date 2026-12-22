"""Item 256 verification: bounded regions (small balls) in a reflection slice, first order about the
constant block, delta-rho = 0 class.  Run:  python verify256.py [A|B|C|D|E|all]
All checks exact (sympy rational) unless stated.  Each PASS line is an invariant; FAIL aborts.
"""
import sys, itertools, random
import sympy as sp
from sympy.combinatorics import Permutation

X = sp.symbols('x1:5', real=True)
th1, th2 = sp.symbols('theta1 theta2', nonzero=True, real=True)

def ok(cond, msg):
    if not cond:
        print('FAIL', msg); sys.exit(1)
    print('PASS', msg)

def background(t1, t2):
    t1, t2 = sp.sympify(t1), sp.sympify(t2)
    wb = sp.zeros(4, 4)
    wb[0, 1], wb[1, 0] = -1/t1, 1/t1
    wb[2, 3], wb[3, 2] = -1/t2, 1/t2
    Tb = wb.inv()
    Gb = (Tb*Tb.T).inv()
    return wb, Tb, Gb

def fields_from_varpi(vp, t1, t2):
    """vp: list of 4 expressions (components of varpi). Returns dict of derived first-order objects."""
    wb, Tb, Gb = background(t1, t2)
    Gi = Gb.inv()
    F = sp.Matrix(4, 4, lambda a, b: sp.diff(vp[b], X[a]) - sp.diff(vp[a], X[b]))
    h = -(F*wb + wb*F)
    tau = sum(Tb[d, e]*F[d, e] for d in range(4) for e in range(4))
    J = [sum(Gi[c, d]*sp.diff(F[b, c], X[d]) for c in range(4) for d in range(4)) for b in range(4)]
    K = sp.Matrix(4, 4, lambda a, b: sp.diff(J[b], X[a]))
    return dict(wb=wb, Tb=Tb, Gb=Gb, Gi=Gi, F=F, h=h, tau=tau, J=J, K=K)

def ricci_lin(h, Gi):
    """Linearised Ricci about a constant metric with inverse Gi (coordinates X)."""
    n = 4
    hu = Gi*h  # h^a_b
    tr = sum(Gi[a, b]*h[a, b] for a in range(n) for b in range(n))
    def box(f):
        return sum(Gi[c, d]*sp.diff(f, X[c], X[d]) for c in range(n) for d in range(n))
    R = sp.zeros(n, n)
    for a in range(n):
        for b in range(n):
            t1_ = sum(sp.diff(hu[c, b], X[c], X[a]) for c in range(n))
            t2_ = sum(sp.diff(hu[c, a], X[c], X[b]) for c in range(n))
            R[a, b] = sp.Rational(1, 2)*(t1_ + t2_ - box(h[a, b]) - sp.diff(tr, X[a], X[b]))
    return R

def scalar3_lin(h, g3inv, idx):
    """Linearised scalar curvature of the induced metric on the slice spanned by coordinates idx."""
    R = 0
    for i, j, k, l in itertools.product(range(3), repeat=4):
        R += g3inv[i, k]*g3inv[j, l]*sp.diff(h[idx[k], idx[l]], X[idx[i]], X[idx[j]])
        R -= g3inv[i, j]*g3inv[k, l]*sp.diff(h[idx[k], idx[l]], X[idx[i]], X[idx[j]])
    return R

# ---------------------------------------------------------------- Part A: exact identities, generic varpi
def partA():
    vp = [sp.Function('w%d' % (a+1))(*X) for a in range(4)]
    d = fields_from_varpi(vp, th1, th2)
    wb, Tb, Gb, Gi, F, h, tau, J, K = (d[k] for k in ['wb', 'Tb', 'Gb', 'Gi', 'F', 'h', 'tau', 'J', 'K'])
    ok(Tb[0, 1] == th1 and Tb[2, 3] == th2, 'A0 background Theta^{12}=theta1, Theta^{34}=theta2')
    ok(sp.simplify(Gb - sp.diag(th1**-2, th1**-2, th2**-2, th2**-2)) == sp.zeros(4, 4), 'A0 Gbar = diag(th1^-2,th1^-2,th2^-2,th2^-2)')
    eps = sp.Symbol('eps')
    # (I1) dG from G^{-1} = Theta Theta^T, Theta = (wbar + eps F)^{-1}, first order
    Th1 = -Tb*F*Tb
    dGinv = Tb*Th1.T + Th1*Tb.T
    dG = -Gb*dGinv*Gb
    ok(sp.simplify(dG - h) == sp.zeros(4, 4), 'I1 dG = -(F wbar + wbar F) for G^{-1}=Theta Theta^T (generic varpi)')
    # rho = 1/Pf(Theta); first-order change
    def pf(M):
        return M[0, 1]*M[2, 3] - M[0, 2]*M[1, 3] + M[0, 3]*M[1, 2]
    Tfull = Tb + eps*Th1
    rho = 1/pf(Tfull)
    drho = sp.diff(rho, eps).subs(eps, 0)
    rhob = rho.subs(eps, 0)
    ok(sp.simplify(rhob - 1/(th1*th2)) == 0, 'I1 rhobar = 1/(theta1 theta2)')
    ok(sp.simplify(tau + 2*drho/rhob) == 0, 'I1 tau := Thetabar^{de}F_{de} = -2 drho/rhobar')
    trh = sum(Gi[a, b]*h[a, b] for a in range(4) for b in range(4))
    ok(sp.simplify(trh - 4*drho/rhob) == 0, 'I1 Gbar-trace of dG = 4 drho/rhobar (sqrt G = rho^2)')
    ok(sp.simplify(sp.sqrt(Gb.det()) - rhob**2) == 0, 'I1 sqrt det Gbar = rhobar^2')
    ok(sp.simplify(drho + (th1*F[0, 1] + th2*F[2, 3])/(th1*th2)) == 0, 'I1 drho = -(theta1 F12 + theta2 F34)/(theta1 theta2)')
    # (I2) Ricci identity
    Ric = ricci_lin(h, Gi)
    pred = sp.Matrix(4, 4, lambda a, b: sp.Rational(1, 2)*sp.diff(tau, X[a], X[b])) \
        + sp.Rational(1, 2)*(K.T*wb - wb*K)
    ok(all(sp.expand(Ric[a, b] - pred[a, b]) == 0 for a in range(4) for b in range(4)),
       'I2 Ric1 = (1/2) dd tau + (1/2)(K^T wbar - wbar K), K_ab = d_a J_b (generic varpi, symbolic theta)')
    # (I3) scalar curvature and slice curvature
    def box(f):
        return sum(Gi[c, dd]*sp.diff(f, X[c], X[dd]) for c in range(4) for dd in range(4))
    R4 = sum(Gi[a, b]*Ric[a, b] for a in range(4) for b in range(4))
    ok(sp.expand(R4 - box(tau)) == 0, 'I3 R1 = box tau = -2 box(drho/rhobar)')
    ok(sp.expand(sum(Tb[a, b]*K[a, b] for a in range(4) for b in range(4)) + box(tau)/2) == 0,
       'I3 Thetabar^{ab} d_a J_b = -(1/2) box tau (vanishes identically on drho = 0)')
    ok(sp.expand(sum(Gi[a, b]*K[a, b] for a in range(4) for b in range(4))) == 0, 'I3 Gbar^{ab} d_a J_b = 0 (current conserved)')
    # slice x2 = const: coordinates (x1,x3,x4)
    idx = [0, 2, 3]
    g3inv = sp.diag(th1**2, th2**2, th2**2)
    R3 = scalar3_lin(h, g3inv, idx)
    predR3 = box(tau) - th1**2*sp.diff(tau, X[1], 2) + 2*th1*sp.diff(J[1], X[0])
    ok(sp.expand(R3 - predR3) == 0, 'I3 R3(slice x2=const) = box tau - th1^2 d2^2 tau + 2 th1 d1 J2 (direct 3d computation)')
    # Gauss check: R3 = R - 2 Ric(n,n), n = th1 d_2
    ok(sp.expand(R3 - (R4 - 2*th1**2*Ric[1, 1])) == 0, 'I3 linearised Gauss: R3 = R1 - 2 Ric1(n,n), n = theta1 d_2')
    # other reflection slices: x1 = const (normal th1 d1), x3 = const (normal th2 d3), x4 = const
    for nidx, (keep, tt) in {0: ([1, 2, 3], th1), 2: ([0, 1, 3], th2), 3: ([0, 1, 2], th2)}.items():
        g3i = sp.diag(*[Gi[k, k] for k in keep])
        R3b = scalar3_lin(h, g3i, keep)
        ok(sp.expand(R3b - (R4 - 2*tt**2*Ric[nidx, nidx])) == 0,
           'I3 linearised Gauss on slice x%d = const' % (nidx+1))
    # explicit per-slice formula: R3_n = -2 Ric(n,n) on tau=0 -> = 2 n^a wbar_ac d_c (n.J)
    for nidx, tt in [(0, th1), (1, th1), (2, th2), (3, th2)]:
        n = [0]*4; n[nidx] = tt
        expr = 2*sum(n[a]*wb[a, c]*sp.diff(sum(n[b]*J[b] for b in range(4)), X[c]) for a in range(4) for c in range(4))
        lhs = -2*tt**2*(Ric[nidx, nidx] - sp.Rational(1, 2)*sp.diff(tau, X[nidx], 2))
        ok(sp.expand(lhs - expr) == 0, 'I3 -2 Ric(n,n)|_{tau-part removed} = 2 n^a wbar_ac d_c (n.J), n ~ e%d' % (nidx+1))
    # surface elements in the slice: area change density (orthonormal-normalised) for planes spanned by coordinate pairs
    def area_density(i, j):
        return sp.Rational(1, 2)*(Gi[i, i]*h[i, i] + Gi[j, j]*h[j, j])
    ok(sp.expand(area_density(0, 2) - th1*th2*drho) == 0,
       'I5 plane element spanned by d1,d3: first-order relative area change = theta1 theta2 drho (zero on drho=0, whatever F13)')
    ok(sp.expand(F[0, 2]) != 0, 'I5 tooth: the flux F13 through that element is not constrained (generic varpi)')
    ok(sp.expand(area_density(2, 3) - (-2*th2*F[2, 3])) == 0, 'I5 plane element spanned by d3,d4 (Sigma): relative area change = -2 theta2 F34 = -(2/theta2) F34 per coordinate area x theta2^2')
    # (I4) linearised Yang-Mills equation: E^mu = Theta^{nu c} d_c dTheta^{nu mu} (Poisson limit of [X_nu,[X^nu,X^mu]])
    dTh = -Tb*F*Tb
    E = [sum(Tb[nu, c]*sp.diff(dTh[nu, mu], X[c]) for nu in range(4) for c in range(4)) for mu in range(4)]
    predE = [sum(J[b]*Tb[b, mu] for b in range(4)) for mu in range(4)]
    ok(all(sp.expand(E[m] - predE[m]) == 0 for m in range(4)), 'I4 linearised YM eom E^mu = J_b Thetabar^{b mu} (so E=0 <=> J=0)')
    # R3 in terms of E^1 on tau = 0: E^1 = J_2 Thetabar^{21} = -th1 J_2  -> R3 = -2 d1 E^1
    ok(sp.expand(E[0] + th1*J[1]) == 0, 'I4 E^1 = -theta1 J_2, hence on drho=0: R3(x2 slice) = -2 d_1 E^1')
    ok(sp.expand(predR3 - (box(tau) - th1**2*sp.diff(tau, X[1], 2) - 2*sp.diff(E[0], X[0]))) == 0, 'I4 R3(x2 slice) = box tau - th1^2 d2^2 tau - 2 d_1 E^1 (exact, off-shell)')
    # Noether identity: d_mu E^mu = -(1/2)... vanishes on tau=0
    divE = sum(sp.diff(E[m], X[m]) for m in range(4))
    ok(sp.expand(divE - box(tau)/2) == 0, 'I4 d_mu E^mu = (1/2) box tau (identity; zero on drho=0)')
    return d

# ---------------------------------------------------------------- Part B: balls in a flat 3d slice
Y = sp.symbols('y1:4', real=True)
ell = sp.Symbol('ell', positive=True)

def sphere_moment(p):
    if any(e % 2 for e in p):
        return 0
    return 2*sp.prod([sp.gamma(sp.Rational(e+1, 2)) for e in p])/sp.gamma(sp.Rational(sum(p)+3, 2))

def int_sphere(expr_u, deg_max):
    """Integral over unit S^2 of polynomial in u=(y1,y2,y3) symbols Y."""
    P = sp.Poly(sp.expand(expr_u), *Y)
    return sum(c*sphere_moment(m) for m, c in P.terms())

def ball_quantities(hfun):
    """hfun: 3x3 sympy Matrix polynomial in Y (perturbation of flat metric, orthonormal coords).
    Returns dict with dV_geo, dA_geo, dA_V (all polynomials in ell), first order."""
    r = sp.Symbol('r', positive=True); t = sp.Symbol('t', positive=True)
    u = sp.Matrix(Y)
    trh = sum(hfun[i, i] for i in range(3))
    sub_r = {Y[i]: r*Y[i] for i in range(3)}
    # volume integral of 1/2 tr h over coordinate ball: int_0^ell r^2 dr int_S2 (1/2 tr h)(r u)
    integrand_vol = sp.expand(sp.Rational(1, 2)*trh.subs(sub_r, simultaneous=True))
    Pv = sp.Poly(integrand_vol, *Y)
    volint = 0
    for m, c in Pv.terms():
        volint += sphere_moment(m)*sp.integrate(c*r**2, (r, 0, ell))
    # area integral of 1/2 (tr h - h(u,u)) on |y|=ell
    huu = (u.T*hfun*u)[0, 0]
    integrand_area = sp.expand(sp.Rational(1, 2)*(trh*1 - huu).subs({Y[i]: ell*Y[i] for i in range(3)}, simultaneous=True))
    # on the unit sphere, u.u = 1 ; tr h term has no u-factor, huu carries u u which at radius ell is ell u - fix:
    # huu above used u = Y (unit sphere variables) for the direction and Y->ell Y in h's argument only.
    huu_dir = sum(Y[i]*Y[j]*hfun[i, j].subs({Y[k]: ell*Y[k] for k in range(3)}, simultaneous=True) for i in range(3) for j in range(3))
    trh_s = trh.subs({Y[k]: ell*Y[k] for k in range(3)}, simultaneous=True)
    areaint = ell**2*int_sphere(sp.Rational(1, 2)*(trh_s - huu_dir), 0)
    # first-order geodesic-distance change at y = ell u: dr = (ell/2) int_0^1 h_ij(t ell u) u^i u^j dt
    hdir_t = sum(Y[i]*Y[j]*hfun[i, j].subs({Y[k]: t*ell*Y[k] for k in range(3)}, simultaneous=True) for i in range(3) for j in range(3))
    dr = sp.expand(ell/2*sp.integrate(sp.expand(hdir_t), (t, 0, 1)))
    flux_dr = ell**2*int_sphere(dr, 0)
    dV_geo = sp.expand(volint - flux_dr)
    dA_geo = sp.expand(areaint - (2/ell)*flux_dr)
    dA_V = sp.expand(areaint - (2/ell)*volint)
    return dict(dV_geo=dV_geo, dA_geo=dA_geo, dA_V=dA_V, dA_chart=sp.expand(areaint), dV_chart=sp.expand(volint))

def R3_flat(hfun, at):
    R = 0
    for i, j in itertools.product(range(3), repeat=2):
        R += sp.diff(hfun[i, j], Y[i], Y[j])
    trh = sum(hfun[i, i] for i in range(3))
    R -= sum(sp.diff(trh, Y[i], Y[i]) for i in range(3))
    return sp.expand(R.subs(dict(zip(Y, at)), simultaneous=True)), sp.expand(R)

def lap3(f):
    return sum(sp.diff(f, Y[i], 2) for i in range(3))

def generic_h(deg, seed=None, symbolic=True):
    mons = [m for m in itertools.product(range(deg+1), repeat=3) if sum(m) <= deg]
    H = sp.zeros(3, 3); syms = []
    for i in range(3):
        for j in range(i, 3):
            e = 0
            for m in mons:
                if symbolic:
                    c = sp.Symbol('c_%d%d_%d%d%d' % (i, j, *m)); syms.append(c)
                else:
                    c = sp.Rational(random.randint(-9, 9), random.randint(1, 5))
                e += c*Y[0]**m[0]*Y[1]**m[1]*Y[2]**m[2]
            H[i, j] = H[j, i] = e
    return H, syms

def partB():
    # generic symmetric h, polynomial of degree 4 with symbolic coefficients
    H, syms = generic_h(4, symbolic=True)
    q = ball_quantities(H)
    R0, Rfull = R3_flat(H, (0, 0, 0))
    LR0 = sp.expand(lap3(Rfull).subs({y: 0 for y in Y}))
    c4 = sp.expand(q['dA_V'].coeff(ell, 4)); c6 = sp.expand(q['dA_V'].coeff(ell, 6))
    ok(sp.expand(q['dA_V'].coeff(ell, 2)) == 0 and sp.expand(q['dA_V'].coeff(ell, 3)) == 0 and sp.expand(q['dA_V'].coeff(ell, 5)) == 0,
       'B1 dA|_V: no ell^2, ell^3, ell^5 terms (generic degree-4 h)')
    ok(sp.expand(c4 + sp.Rational(2, 15)*sp.pi*R0) == 0, 'B1 dA|_V ell^4 coefficient = -(2 pi/15) R3(p)')
    ok(sp.expand(c4 + sp.Rational(4, 18)*sp.pi*R0) != 0, 'B1 tooth: -(4pi/18) R3 (area-alone coefficient) is NOT the fixed-volume coefficient')
    # ell^6: proportional to Lap R3(p)
    coef = sp.Symbol('kappa6')
    sol = sp.solve(sp.Poly(sp.expand(c6 - coef*LR0), *syms).coeffs(), coef, dict=True)
    ok(len(sol) == 1, 'B2 dA|_V ell^6 coefficient = kappa6 * Lap R3(p), kappa6 = %s' % (sol[0][coef] if sol else None))
    k6 = sol[0][coef]
    ok(sp.expand(c6 - k6*LR0) == 0, 'B2 ell^6 identity holds for generic degree-4 h (kappa6=%s)' % k6)
    # geodesic ball area and volume separately
    ok(sp.expand(q['dA_geo'].coeff(ell, 4) + sp.Rational(2, 9)*sp.pi*R0) == 0, 'B3 geodesic ball dA = -(2 pi/9) ell^4 R3 + ... (i.e. 4 pi ell^2 (1 - R ell^2/18))')
    ok(sp.expand(q['dV_geo'].coeff(ell, 5) + sp.Rational(2, 45)*sp.pi*R0) == 0, 'B3 geodesic ball dV = -(2 pi/45) ell^5 R3 + ... (i.e. (4pi/3) ell^3 (1 - R ell^2/30))')
    ok(all(sp.expand(q['dA_geo'].coeff(ell, k)) == 0 for k in (2, 3, 5)) and all(sp.expand(q['dV_geo'].coeff(ell, k)) == 0 for k in (3, 4, 6)),
       'B3 geodesic-ball dA, dV contain no constant/linear-gauge terms (diffeo invariance)')
    for key, pw in (('dA_geo', 6), ('dV_geo', 7)):
        cc = sp.Symbol('kk')
        sl = sp.solve(sp.Poly(sp.expand(q[key].coeff(ell, pw) - cc*LR0), *syms).coeffs(), cc, dict=True)
        ok(len(sl) == 1 and sp.expand(q[key].coeff(ell, pw) - sl[0][cc]*LR0) == 0,
           'B3 geodesic ball %s: ell^%d coefficient = %s * Lap R3(p) (generic degree-4 h)' % (key, pw, sl[0][cc] if sl else None))
    # chart ball: dA - (2/ell) dV equals geodesic-ball combination (isoperimetric criticality)
    ok(sp.expand(q['dA_geo'] - (2/ell)*q['dV_geo'] - q['dA_V']) == 0, 'B4 dA|_V identical for chart (Gbar) balls and geodesic balls')
    ok(sp.expand(q['dA_chart'].coeff(ell, 2)) != 0, 'B4 tooth: chart-ball dA alone carries a gauge-dependent ell^2 term (fixed-volume combination needed)')
    # pure gauge h = L_xi delta : dA|_V = 0 identically
    xi = [sum(sp.Rational(random.randint(-5, 5), 3)*Y[0]**a*Y[1]**b*Y[2]**c for a in range(4) for b in range(4) for c in range(4) if a+b+c <= 4) for _ in range(3)]
    Hg = sp.Matrix(3, 3, lambda i, j: sp.diff(xi[i], Y[j]) + sp.diff(xi[j], Y[i]))
    qg = ball_quantities(Hg)
    ok(qg['dA_V'] == 0 and qg['dA_geo'] == 0 and qg['dV_geo'] == 0, 'B5 pure-gauge h = L_xi delta: dA|_V = dA_geo = dV_geo = 0 exactly (all ell)')
    return k6

# ---------------------------------------------------------------- Part C: converse (algebra)
def partC():
    u = sp.symbols('u1:5'); Jv = sp.symbols('J1:5')
    M = sp.Matrix(4, 4, lambda a, b: u[a]*Jv[b] + u[b]*Jv[a])
    for k in range(4):
        sub = {u[i]: (1 if i == k else sp.Symbol('v%d' % i)) for i in range(4)}
        sol = sp.solve([e.subs(sub) for e in M], Jv, dict=True)
        ok(sol == [{Jv[i]: 0 for i in range(4)}], 'C1 u(x)J + J(x)u = 0 with u_%d = 1 forces J = 0' % (k+1))
    # Fourier: sym(wbar k (x) J) = 0 for every k != 0  =>  J(k) = 0 ; wbar invertible so u = wbar k != 0
    wb, Tb, Gb = background(th1, th2)
    ok(sp.simplify(wb.det() - 1/(th1*th2)**2) == 0, 'C2 det wbar = 1/(theta1 theta2)^2 != 0, so u = wbar k != 0 for k != 0')
    # polynomial kernel of sym(wbar grad J) on drho=0, J = Gbar-divergence of F: degree <= 1 J only
    return True

# ---------------------------------------------------------------- Part D: cubic term
def partD():
    random.seed(7)
    import numpy as np
    rng = np.random.default_rng(3)
    Nm = 5
    Xs = []
    for _ in range(4):
        A = rng.normal(size=(Nm, Nm)) + 1j*rng.normal(size=(Nm, Nm)); Xs.append((A + A.conj().T)/2)
    C = rng.normal(size=(4, 4, 4))
    def cubic(Cc):
        s = 0
        for m, n, l in itertools.product(range(4), repeat=3):
            s += Cc[m, n, l]*np.trace((Xs[m]@Xs[n] - Xs[n]@Xs[m])@Xs[l])
        return s
    Cas = np.zeros_like(C)
    for p in itertools.permutations(range(3)):
        sign = Permutation(list(p)).signature()
        Cas += sign*np.transpose(C, p)/6
    ok(abs(cubic(C)) > 1e-3, 'D1 control: the cubic trace is nonzero for generic C, X (check is not vacuous)')
    Csym = (C + np.transpose(C, (1, 0, 2)))/2
    ok(abs(cubic(Csym)) < 1e-9, 'D1 control: a C symmetric in its first pair gives zero')
    ok(abs(cubic(C) - cubic(Cas)) < 1e-9*max(1, abs(cubic(C))), 'D1 Tr(C_{mnl}[X^m,X^n]X^l) depends only on the totally antisymmetric part of C (numeric, N=5)')
    # constant block: eom of cubic term ~ C_{mu nu lam} Theta^{mu nu}; totally antisym C = eps v
    v = sp.symbols('v1:5')
    wb, Tb, Gb = background(th1, th2)
    M = sp.Matrix(4, 4, lambda lam, s: sum(sp.LeviCivita(m, n, lam, s)*Tb[m, n] for m in range(4) for n in range(4)))
    ok(sp.simplify(M.det() - 16*th1**2*th2**2) == 0, 'D2 det(eps_{mnls} Thetabar^{mn}) = 16 theta1^2 theta2^2 != 0')
    ok(sp.solve(list(M*sp.Matrix(v)), v, dict=True) == [{vi: 0 for vi in v}], 'D2 constant block solves the tree eom of YM+cubic only if the antisymmetric C vanishes')
    return True

# ---------------------------------------------------------------- Part E: explicit examples / teeth at several theta
def poly_basis(deg):
    return [X[0]**a*X[1]**b*X[2]**c*X[3]**d for a, b, c, d in itertools.product(range(deg+1), repeat=4) if a+b+c+d <= deg]

def solve_class(t1, t2, deg, onshell, seed):
    random.seed(seed)
    mons = poly_basis(deg)
    cs = [[sp.Symbol('a%d_%d' % (k, i)) for i in range(len(mons))] for k in range(4)]
    vp = [sum(c*m for c, m in zip(cs[k], mons)) for k in range(4)]
    d = fields_from_varpi(vp, t1, t2)
    eqs = sp.Poly(sp.expand(d['tau']), *X).coeffs()
    if onshell:
        for b in range(4):
            eqs += sp.Poly(sp.expand(d['J'][b]), *X).coeffs() if sp.expand(d['J'][b]) != 0 else []
    allc = [c for row in cs for c in row]
    A, _ = sp.linear_eq_to_matrix(eqs, allc)
    ns = A.nullspace()
    vec = sum((sp.Rational(random.randint(-6, 6), random.randint(1, 4))*v for v in ns), sp.zeros(len(allc), 1))
    sub = dict(zip(allc, vec))
    vpn = [sp.expand(e.subs(sub)) for e in vp]
    return vpn, len(ns)

def to_slice_orthonormal(h, t1, t2, p):
    """Slice x2 = p[1]; orthonormal coords y = ((x1-p1)/t1, (x3-p3)/t2, (x4-p4)/t2)."""
    idx = [0, 2, 3]; sc = [t1, t2, t2]
    sub = {X[0]: p[0] + t1*Y[0], X[1]: p[1], X[2]: p[2] + t2*Y[1], X[3]: p[3] + t2*Y[2]}
    H = sp.Matrix(3, 3, lambda i, j: sp.expand(sc[i]*sc[j]*h[idx[i], idx[j]].subs(sub, simultaneous=True)))
    return H

def lin_weyl_nonzero(h, Gi):
    # linearised Riemann R_abcd = 1/2(h_ad,bc + h_bc,ad - h_ac,bd - h_bd,ac); Weyl nonzero if Riemann nonzero while Ric=0
    for a, b, c, dd in itertools.product(range(4), repeat=4):
        Rm = sp.Rational(1, 2)*(sp.diff(h[a, dd], X[b], X[c]) + sp.diff(h[b, c], X[a], X[dd]) - sp.diff(h[a, c], X[b], X[dd]) - sp.diff(h[b, dd], X[a], X[c]))
        if sp.expand(Rm) != 0:
            return True
    return False

def partE():
    thetas = [(sp.Integer(1), sp.Integer(1)), (sp.Integer(1), sp.Integer(2)), (sp.Rational(2, 3), sp.Rational(5, 2)), (sp.Integer(3), sp.Rational(1, 7)), (sp.Integer(-1), sp.Integer(2))]
    pts = [(0, 0, 0, 0), (sp.Rational(1, 2), sp.Rational(-1, 3), 1, sp.Rational(2, 5))]
    for (t1, t2) in thetas:
        # off-shell drho = 0 example (degree 4 varpi -> degree-3 h)
        vp, dim = solve_class(t1, t2, 4, onshell=False, seed=11)
        d = fields_from_varpi(vp, t1, t2)
        ok(sp.expand(d['tau']) == 0, 'E1 theta=(%s,%s): off-shell example has drho = 0 identically (class dim %d)' % (t1, t2, dim))
        for p in pts:
            H = to_slice_orthonormal(d['h'], t1, t2, p)
            q = ball_quantities(H)
            pred = 2*t1*sp.diff(d['J'][1], X[0]).subs(dict(zip(X, p)), simultaneous=True)
            c4 = q['dA_V'].coeff(ell, 4)
            ok(sp.simplify(c4 + sp.Rational(2, 15)*sp.pi*pred) == 0,
               'E1 theta=(%s,%s) p=%s: dA|_V ell^4 coeff = -(2pi/15)*2 th1 d1 J2(p) = %s' % (t1, t2, p, sp.nsimplify(c4)))
        ok(any(sp.expand(2*t1*sp.diff(d['J'][1], X[0]).subs(dict(zip(X, p)))) != 0 for p in pts),
           'E1 tooth theta=(%s,%s): off-shell drho=0 direction with nonzero fixed-volume area change' % (t1, t2))
    for (t1, t2) in thetas[:3]:
        vp, dim = solve_class(t1, t2, 5, onshell=True, seed=5)
        d = fields_from_varpi(vp, t1, t2)
        ok(sp.expand(d['tau']) == 0 and all(sp.expand(j) == 0 for j in d['J']),
           'E2 theta=(%s,%s): on-shell (J=0) drho=0 polynomial class, dim %d' % (t1, t2, dim))
        Ric = ricci_lin(d['h'], d['Gi'])
        ok(all(sp.expand(e) == 0 for e in Ric), 'E2 linearised Ricci of G vanishes on this element')
        ok(lin_weyl_nonzero(d['h'], d['Gi']), 'E2 element has nonzero linearised Riemann (= Weyl): not pure gauge, not conformal')
        for p in pts:
            H = to_slice_orthonormal(d['h'], t1, t2, p)
            q = ball_quantities(H)
            ok(sp.expand(q['dA_V']) == 0 and sp.expand(q['dA_geo']) == 0 and sp.expand(q['dV_geo']) == 0,
               'E2 theta=(%s,%s) p=%s: dA|_V, dA_geo, dV_geo vanish identically in ell (exact polynomial, degree-4 h)' % (t1, t2, p))
            ok(sp.expand(q['dA_chart']) != 0, 'E2 tooth theta=(%s,%s) p=%s: the chart-ball area alone does change (gauge part)' % (t1, t2, p))
    # tooth: on-shell J=0 but drho != 0: R3 = box tau - 2 th1^2 d2^2 tau can be nonzero
    t1, t2 = sp.Integer(1), sp.Integer(2)
    mons = poly_basis(4)
    cs = [[sp.Symbol('b%d_%d' % (k, i)) for i in range(len(mons))] for k in range(4)]
    vp = [sum(c*m for c, m in zip(cs[k], mons)) for k in range(4)]
    d = fields_from_varpi(vp, t1, t2)
    eqs = []
    for b in range(4):
        eqs += sp.Poly(sp.expand(d['J'][b]), *X).coeffs()
    allc = [c for row in cs for c in row]
    A, _ = sp.linear_eq_to_matrix(eqs, allc)
    ns = A.nullspace()
    found = False
    for v in ns:
        sub = dict(zip(allc, v))
        tau = sp.expand(d['tau'].subs(sub))
        R3 = sp.expand((sum(d['Gi'][c, c]*sp.diff(tau, X[c], 2) for c in range(4)) - t1**2*sp.diff(tau, X[1], 2)))
        if R3 != 0:
            found = True; break
    ok(found, 'E3 tooth: J = 0 with drho != 0 admits R3 = box tau - th1^2 d2^2 tau != 0 (the drho = 0 hypothesis is needed)')
    return True

if __name__ == '__main__':
    which = sys.argv[1] if len(sys.argv) > 1 else 'all'
    if which in ('A', 'all'):
        print('== Part A'); partA()
    if which in ('B', 'all'):
        print('== Part B'); partB()
    if which in ('C', 'all'):
        print('== Part C'); partC()
    if which in ('D', 'all'):
        print('== Part D'); partD()
    if which in ('E', 'all'):
        print('== Part E'); partE()
    print('ALL REQUESTED PARTS PASS')
