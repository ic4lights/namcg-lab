r"""Item 149 (round 1), script 1: operator-level Egorov structure on the rank-4
A_{4,12} stationary point. Run from the repository root:

    python -I proposals/149-a-rank4-statelevel-egorov-bridge/s149_egorov_core.py

All checks symbolic (sympy). The E_k realizations, x_k symbols, brackets, flows
and Weyl pairs are the integrated appH data (items 142/143/145), re-instantiated
here. Every CTRL check must FIRE (a control that does not fire is a dead check).

C1   [E_k,E_l] = c_{kl}^m E_m for E0=z.grad+1, E1=z2 d1 - z1 d2, E2=i z1, E3=i z2
C1b  brackets close on fresh tests (no anomalies)
C1c  [X_k,X_l] = i l c_{kl}^m X_m on fresh tests (operator-linear Theta)
C2   Weyl signs: W(z1 p1) = z1(-i d1) - i/2 (one pair); W(z.p) = -i(z.grad+1)
C2c  X_k = W(x_k) for the integrated quadratic symbols x_k
C3   d^3 x_k = 0 (degree <= 2 in (z,p)); the Moyal commutator [x_k,g]_* equals
     i{x_k,g} for every polynomial g of degree <= 4, all k (direct sum of the
     pairing-operator series to order 6); mechanism = n>=3 terms carry d^3 x_k = 0
C3-CTRL  cubic symbol z1^3 vs p1^3: [ , ]_* != i{ , } (control fires)
C4   {x_k, f o x} = (D_k f) o x, D_k = Theta_kl(x) d_l, all monomials deg<=5, all k
C4-CTRL  perturbed Theta breaks it (control fires)
C5   explicit D_k forms; [M_k,M_l] = c_{kl}^m M_m (Lie algebra of linear fields);
     tr M_0 = 2l (non-unimodular), tr M_1 = tr M_2 = tr M_3 = 0
C5-CTRL  perturbing M_0 breaks the bracket check (control fires)
C5c  div(rho D_k) = 0 with rho = 1/(l^2 r^2); Omega kept: D_0 r^2 = 2 l r^2
C5d  closed-form flows: dilation (k=0), rotation (k=1), shears (k=2,3); group law;
     d/dt|0 f o Phi = D_k f;  Egorov sign d/dt|0 f o Phi_{k,-t} = -D_k f
C6   Moyal step on symbols of the form b = f o x: X_k(W(b)psi) - W(b)(X_k psi)
     = i W((D_k f) o x) psi for all 35 monomials deg f <= 3, all k (induction step
     for every order m of the iterated commutator; Weyl operator via full
     symmetrization, p-degree <= 3)
C6-CTRL dropping the symmetrization constant term breaks it (control fires)
C7   exact Egorov ODE: d/dt W(f o Phi_{k,-t}, psi)
     = i( X_k W(f o Phi_{k,-t}) psi - W(...)(X_k psi) ) symbolically in t
C7-CTRL frozen bivector Theta(x*): the same difference is nonzero (control fires;
     only the exact-Theta dictionary has zero remainder)
C8   U = exp(i(alpha ln|z| + n theta)): U^dag p U = p + grad Lambda; U p U^dag =
     p - grad Lambda; U^dag X_0 U = X_0 - l a, U^dag X_1 U = X_1 + l n
C8b  pair-level exactness: [X_k, U W(f o x) U^dag] psi = i U W((D_k f) o x) U^dag psi
     for all monomials deg f <= 2, all k (the (alpha,n)-shear drops through the
     bracket because the shifts are scalars in U^dag X_k U)
C8d  shear mechanism: U W(f o x) U^dag = W(f o y), y = x + (l a, -l n, 0, 0), for
     deg f <= 2 (symbol-level; p-degree <= 2); Theta(s) = 0 for s in span(e0,e1)
     (c^m = 0 for m in {0,1}) so the pair bracket keeps the same Theta
C8-CTRL cubic U-phase breaks the shear (control fires)
C9   iteration spot check [X_k, W(D_k^{m-1}f o x)] = i W(D_k^m f o x), m=1..3,
     all k, four deg-3 monomials; the full deg<=3 iteration follows from C6
     because D_k lowers the x-degree by one and the class deg<=3 is preserved
C5l  Phi_k(t, x + (v0,v1,0,0)) = Phi_k(t,x) + (v0,v1,0,0) (flows commute with
     the (x0,x1)-translations used by the Weyl pairs)
"""
import sys, itertools
import sympy as sp

PASS, FAIL = [], []
def check(name, cond):
    ok = bool(cond)
    (PASS if ok else FAIL).append(name)
    print(('PASS ' if ok else 'FAIL ') + name)

z1, z2, p1, p2, l, t, s = sp.symbols('z1 z2 p1 p2 ell t sigma', real=True)
a, n = sp.symbols('alpha n', real=True)
psi = sp.Function('psi')(z1, z2)
VS = [z1, z2, p1, p2]
PS = [p1, p2]

def Eact(k, f):
    if k == 0: return sp.expand(z1*sp.diff(f, z1) + z2*sp.diff(f, z2) + f)
    if k == 1: return sp.expand(z2*sp.diff(f, z1) - z1*sp.diff(f, z2))
    if k == 2: return sp.expand(sp.I*z1*f)
    return sp.expand(sp.I*z2*f)
def Xact(k, f):
    return sp.simplify(sp.I*l*Eact(k, f))

# ---- C1: structure constants from function values ---------------------
tests = [sp.Integer(1), z1, z2, z1**2, z1*z2, z2**2, sp.exp(-(z1**2+z2**2)), z1**3]
pts = [(0.31, -0.77), (-0.44, 0.23), (0.9, 0.11), (0.2, 0.5)]
def solve_c(k, m):
    rows, rhs = [], []
    for mo in tests:
        for (pa, pb) in pts:
            fv = complex(mo.subs({z1: pa, z2: pb}).evalf())
            if abs(fv) < 1e-9: continue
            rows.append([complex(Eact(q, mo).subs({z1: pa, z2: pb}).evalf())
                         for q in range(4)])
            d = sp.simplify(Eact(k, Eact(m, mo)) - Eact(m, Eact(k, mo)))
            rhs.append(complex(d.subs({z1: pa, z2: pb}).evalf()))
    M = sp.Matrix(rows)
    b = sp.Matrix(rhs)
    sol = (M.T * M).solve(M.T * b)
    out = []
    for c in sol:
        cc = complex(c.evalf())
        out.append(sp.Rational(int(round(cc.real * 8)), 8))
    return out
exp_c = {(0,1):[0,0,0,0],(0,2):[0,0,1,0],(0,3):[0,0,0,1],
         (1,2):[0,0,0,1],(1,3):[0,0,-1,0],(2,3):[0,0,0,0]}
cC = {(k, m, p): 0 for k in range(4) for m in range(4) for p in range(4)}
ok1 = True
for (k, m), ev in exp_c.items():
    got = solve_c(k, m)
    if [sp.simplify(g) for g in got] != ev:
        ok1 = False
        print('  C1 mismatch (%d,%d): got %s expected %s' % (k, m, got, ev))
    else:
        for p in range(4):
            cC[k, m, p] = ev[p]; cC[m, k, p] = -ev[p]
check('C1 structure constants c_{kl}^m solved from E-values', ok1)
fresh = [z1**2*sp.exp(-z2**2), z1*z2**3, sp.cos(z1)*sp.sin(z2), z1**4]
ok1b = True
for k in range(4):
    for m in range(4):
        if k >= m: continue
        for f in fresh:
            lhs = sp.simplify(Eact(k, Eact(m, f)) - Eact(m, Eact(k, f)))
            rhs = sp.expand(sum(cC[k, m, p]*Eact(p, f) for p in range(4)))
            if sp.simplify(lhs - rhs) != 0:
                ok1b = False
check('C1b brackets close on fresh tests (no anomalies)', ok1b)
ok = True
for k in range(4):
    for m in range(4):
        if k >= m: continue
        for f in fresh:
            lhs = sp.simplify(Xact(k, Xact(m, f)) - Xact(m, Xact(k, f)))
            rhs = sp.expand(sum(sp.I*l*cC[k, m, p]*Xact(p, f) for p in range(4)))
            if sp.simplify(lhs - rhs) != 0:
                ok = False; print('  C1c fail', k, m)
check('C1c [X_k,X_l] = i l c_{kl}^m X_m (operator-linear Theta)', ok)

# ---- C2: Weyl quantization signs ---------------------------------------
symW = sp.Rational(1,2)*(z1*(-sp.I)*sp.diff(psi, z1) + (-sp.I)*sp.diff(z1*psi, z1))
check('C2 W(z1 p1) = z1(-i d1) - i/2 (one pair: symmetrization constant)',
      sp.simplify(symW - (z1*(-sp.I)*sp.diff(psi, z1) - sp.I/2*psi)) == 0)
sym2 = symW + sp.Rational(1,2)*(z2*(-sp.I)*sp.diff(psi, z2)
                                + (-sp.I)*sp.diff(z2*psi, z2))
check('C2b W(z.p) = -i(z.grad+1) in 2d (two pairs: +1)',
      sp.simplify(sym2 - (-sp.I)*(z1*sp.diff(psi, z1) + z2*sp.diff(psi, z2)
                                 + psi)) == 0)
x = [-l*(z1*p1 + z2*p2), l*(z1*p2 - z2*p1), -l*z1, -l*z2]
check('C2c X_k = W(x_k): x0', sp.simplify(-l*sym2 - Xact(0, psi)) == 0)
check('C2c X_k = W(x_k): x1, x2, x3',
      sp.simplify(l*(z1*(-sp.I)*sp.diff(psi, z2) - z2*(-sp.I)*sp.diff(psi, z1))
                  - Xact(1, psi)) == 0
      and sp.simplify(-l*z1*psi - Xact(2, psi)) == 0
      and sp.simplify(-l*z2*psi - Xact(3, psi)) == 0)

# ---- C3: Moyal truncation for degree<=2 symbols -------------------------
# x_k has degree <= 2 in (z,p): all third derivatives vanish; the n=2 term of the
# Moyal commutator is symmetric and cancels; n>=3 contain d^3 x_k = 0. Direct
# check of [x_k, g]_* = i{x_k,g} for polynomials g of total degree <= 4.
zp = {z1: sp.Symbol('Z1'), z2: sp.Symbol('Z2'),
      p1: sp.Symbol('P1'), p2: sp.Symbol('P2')}
def star(f, g, N=6):
    G = sp.expand(g.subs({v: zp[v] for v in VS}))
    h = sp.expand(f*G)
    total = h
    term = h
    for j in range(1, N+1):
        D = sp.Integer(0)
        for (zi, pi) in ((z1, p1), (z2, p2)):
            D += sp.diff(term, zi, zp[pi]) - sp.diff(term, pi, zp[zi])
        term = sp.expand((sp.I/2)*D/j)
        total = total + term
        if term == 0:
            break
    return total.subs({zp[v]: v for v in VS})
def moyal_comm(f, g, N=6):
    return sp.expand(star(f, g, N) - star(g, f, N))
def Poisson(f, g):
    return (sp.diff(f, z1)*sp.diff(g, p1) - sp.diff(f, p1)*sp.diff(g, z1)
            + sp.diff(f, z2)*sp.diff(g, p2) - sp.diff(f, p2)*sp.diff(g, z2))
ok = True
for k in range(4):
    for aa in itertools.product(range(5), repeat=4):
        if sum(aa) > 4: continue
        g = sp.Mul(*[VS[i]**aa[i] for i in range(4)])
        if sp.simplify(moyal_comm(x[k], g) - sp.I*Poisson(x[k], g)) != 0:
            ok = False; print('  C3 fail k=%d g=%s' % (k, g))
check('C3 [x_k,g]_Moyal = i{x_k,g} for all g, deg g <= 4 (degree<=2 truncation)',
      ok)
check('C3b all third derivatives of each x_k vanish',
      all(sp.simplify(sp.diff(f, *[v for v, c in zip(VS, aa) for _ in range(c)]))
          == 0 for f in x for aa in itertools.product(range(4), repeat=4)
          if sum(aa) == 3))
cub = moyal_comm(z1**3, p1**3) - sp.I*Poisson(z1**3, p1**3)
check('C3-CTRL cubic [z1^3,p1^3]_* != i{,} (fires)', sp.simplify(cub) != 0)

# ---- C4: bracket identity with x-coordinate vector fields ---------------
xs = sp.symbols('x0 x1 x2 x3', real=True)
def Theta_x(k, i):
    return sum(l*cC[k, i, p]*xs[p] for p in range(4))
subx = {xs[0]: x[0], xs[1]: x[1], xs[2]: x[2], xs[3]: x[3]}
ok = True
for k in range(4):
    for aa in itertools.product(range(6), repeat=4):
        if sum(aa) > 5: continue
        f = sp.Mul(*[xs[i]**aa[i] for i in range(4)])
        lhs = sp.expand(Poisson(x[k], f.subs(subx)))
        rhs = sp.expand(sum(Theta_x(k, i)*sp.diff(f, xs[i])
                            for i in range(4))).subs(subx)
        if sp.simplify(lhs - rhs) != 0:
            ok = False; print('  C4 fail k=%d a=%s' % (k, aa))
check('C4 {x_k,f o x} = (D_k f) o x, deg<=5, all k', ok)
bad = False
for k in range(4):
    for aa in [(2,1,0,0), (0,0,3,1), (1,0,2,0)]:
        f = sp.Mul(*[xs[i]**aa[i] for i in range(4)])
        lhs = sp.expand(Poisson(x[k], f.subs(subx)))
        rhs = 0
        for i in range(4):
            th = Theta_x(k, i)
            if (k, i) == (0, 2): th = th + xs[2]**2
            rhs += th*sp.diff(f, xs[i])
        if sp.simplify(lhs - sp.expand(rhs).subs(subx)) != 0:
            bad = True
check('C4-CTRL perturbed Theta breaks identity (fires)', bad)

# ---- C5: linear fields, Lie algebra of fields, Liouville, Omega ----------
V = [[sp.expand(Theta_x(k, i)) for i in range(4)] for k in range(4)]
expV = [[0, 0, l*xs[2], l*xs[3]],
        [0, 0, l*xs[3], -l*xs[2]],
        [-l*xs[2], -l*xs[3], 0, 0],
        [-l*xs[3], l*xs[2], 0, 0]]
check('C5 explicit D_k forms match payload',
      all(sp.simplify(V[k][i] - expV[k][i]) == 0 for k in range(4) for i in range(4)))
M = {k: sp.Matrix(4, 4, lambda i, j: sp.simplify(sp.diff(expV[k][i], xs[j])))
     for k in range(4)}
def bracket_check(Md, k, m):
    # vector-field closure [D_k,D_l] = l c_{kl}^m D_m, linear fields: M = Jacobian
    # of the field vector => (M_l M_k - M_k M_l) = l * sum_p cC[k,m,p] M_p
    want = l*sum((cC[k, m, p]*Md[p] for p in range(4)), sp.zeros(4))
    return sp.simplify(Md[m]*Md[k] - Md[k]*Md[m] - want)
ok = True
for k in range(4):
    for m in range(4):
        if k >= m: continue
        if bracket_check(M, k, m) != sp.zeros(4):
            ok = False; print('  C5 Lie fail', k, m)
check('C5b [D_k,D_l] = l c_{kl}^m D_m (Hamiltonian fields close as A_4,12)', ok)
trM = [sp.simplify(M[k].trace()) for k in range(4)]
check('C5b2 tr M_0 = 2 l (non-unimodular); tr M_1,2,3 = 0',
      trM[0] == 2*l and trM[1] == 0 and trM[2] == 0 and trM[3] == 0)
Mp = dict(M); Mp[0] = M[0] + sp.Matrix([[0, 0, 1, 0]]*4)
check('C5-CTRL perturbing M_0 breaks bracket check (fires)',
      bracket_check(Mp, 0, 2) != sp.zeros(4))
r2 = xs[2]**2 + xs[3]**2
def liouville_ok(rr):
    return all(sp.simplify(sum(sp.diff(rr*expV[k][i], xs[i]) for i in range(4))) == 0
               for k in range(4))
check('C5c div(rho D_k)=0 with rho = 1/(l^2 r^2) (trace density invariant)',
      liouville_ok(1/(l**2*r2)))
check('C5c-CTRL rho = 1/(l^2 r^4) breaks Liouville (fires)',
      not liouville_ok(1/(l**2*r2**2)))
ok = True
for k in range(4):
    d = sp.expand(sum(expV[k][i]*sp.diff(r2, xs[i]) for i in range(4)))
    want = 2*l*r2 if k == 0 else 0
    if sp.simplify(d - want) != 0: ok = False
check('C5d Omega={r^2>0} kept: D_0 r^2 = 2 l r^2; D_{1,2,3} r^2 = 0', ok)

# ---- C5e: closed-form flows + Egorov sign --------------------------------
xv = sp.Matrix(xs)
Phi = {k: sp.simplify((M[k]*t).exp()*xv) for k in range(4)}
check('C5e Phi_0 = coadjoint dilation: (x2,x3) -> e^{l t}(x2,x3)',
      sp.simplify(Phi[0][2] - sp.exp(l*t)*xs[2]) == 0
      and sp.simplify(Phi[0][3] - sp.exp(l*t)*xs[3]) == 0
      and sp.simplify(Phi[0][0] - xs[0]) == 0 and sp.simplify(Phi[0][1] - xs[1]) == 0)
ct, stf = sp.cos(l*t), sp.sin(l*t)
check('C5f Phi_1 = rotation of (x2,x3) by l t',
      sp.simplify(Phi[1][2] - (ct*xs[2] + stf*xs[3])) == 0
      and sp.simplify(Phi[1][3] - (-stf*xs[2] + ct*xs[3])) == 0
      and sp.simplify(Phi[1][0] - xs[0]) == 0 and sp.simplify(Phi[1][1] - xs[1]) == 0)
check('C5g Phi_2, Phi_3 = shears fixing (x2,x3)',
      sp.simplify(Phi[2][0] - (xs[0] - l*t*xs[2])) == 0
      and sp.simplify(Phi[2][1] - (xs[1] - l*t*xs[3])) == 0
      and sp.simplify(Phi[2][2] - xs[2]) == 0 and sp.simplify(Phi[2][3] - xs[3]) == 0
      and sp.simplify(Phi[3][0] - (xs[0] - l*t*xs[3])) == 0
      and sp.simplify(Phi[3][1] - (xs[1] + l*t*xs[2])) == 0
      and sp.simplify(Phi[3][2] - xs[2]) == 0 and sp.simplify(Phi[3][3] - xs[3]) == 0)
check('C5h group law exp((t+s)M) = exp(tM)exp(sM), all k (complete flows)',
      all(sp.simplify((M[k]*(t+s)).exp() - (M[k]*t).exp()*(M[k]*s).exp())
          == sp.zeros(4) for k in range(4)))
ok = True
for k in range(4):
    for aa in [(1,0,0,0), (0,0,1,1), (2,0,0,0), (0,1,2,1)]:
        f = sp.Mul(*[xs[i]**aa[i] for i in range(4)])
        lhs = sp.simplify(sp.diff(f.subs({xs[i]: Phi[k][i] for i in range(4)}, simultaneous=True), t)
                          ).subs({t: 0})
        rhs = sp.expand(sum(Theta_x(k, i)*sp.diff(f, xs[i]) for i in range(4)))
        if sp.simplify(lhs - rhs) != 0:
            ok = False; print('  C5i fail', k, aa)
check('C5i d/dt|0 f o Phi_k = D_k f', ok)
ok = True
for k in range(4):
    for f in [xs[0]**2*xs[2] + xs[1]*xs[3], xs[2]*xs[3], xs[0]*xs[1]]:
        g = sp.simplify(f.subs({xs[i]: Phi[k][i] for i in range(4)}, simultaneous=True))
        lhs = sp.simplify(sp.diff(g.subs({t: -t}), t)).subs({t: 0})
        rhs = -sp.expand(sum(Theta_x(k, i)*sp.diff(f, xs[i]) for i in range(4)))
        if sp.simplify(lhs - rhs) != 0:
            ok = False
check('C5j d/dt|0 f o Phi_{k,-t} = -D_k f (Egorov sign)', ok)

# ---- C5l: flows commute with (x0,x1)-translations ---------------------------
v0, v1 = sp.symbols('v0 v1', real=True)
okl = True
for k in range(4):
    for i in range(4):
        lhs = sp.expand(Phi[k][i].subs({xs[0]: xs[0] + v0, xs[1]: xs[1] + v1},
                                       simultaneous=True))
        rhs = sp.expand(Phi[k][i] + [v0, v1, 0, 0][i])
        if sp.simplify(lhs - rhs) != 0:
            okl = False; print('  C5l fail k=%d i=%d' % (k, i))
check('C5l Phi_k(t, x + (v0,v1,0,0)) = Phi_k(t,x) + (v0,v1,0,0)', okl)

# ---- generic Weyl operator on symbols, p-degree <= 3 ---------------------
def papply(i, fz):
    # p_i-hat = -i d/d z_i on the Schwartz test function
    return -sp.I*sp.diff(fz, VS[i])
def _sym(ops, c, fz):
    """Sym(p_{i1}...p_{ik} c(z)) psi, ops tuple of 0/1, |ops| <= 3."""
    k = len(ops)
    if k == 0:
        return sp.expand(c*fz)
    tot = c*pmon(ops, fz)
    for m in range(k):
        tot = tot + papply(ops[m], _sym(ops[:m] + ops[m+1:], c, fz))
    return sp.expand(tot/(k + 1))
def pmon(ops, fz):
    r = fz
    for i in ops:
        r = papply(i, r)
    return r
def Wsym(bexpr, fz):
    poly = sp.Poly(sp.expand(bexpr), p1, p2, domain='EX')
    out = 0
    for mon, coeff in poly.terms():
        m1, m2 = mon
        if m1 + m2 > 3:
            raise RuntimeError('p-degree > 3: ' + str(mon))
        out = out + _sym(tuple([0]*m1 + [1]*m2), coeff, fz)
    return sp.expand(out)
# Wsym sanity against C2 cases
check('C5k Wsym matches C2: W(z1 p1 psi), W(z.p psi)',
      sp.simplify(Wsym(z1*p1, psi)
                  - (z1*(-sp.I)*sp.diff(psi, z1) - sp.I/2*psi)) == 0
      and sp.simplify(Wsym(z1*p1 + z2*p2, psi)
                      + sp.I*(z1*sp.diff(psi, z1) + z2*sp.diff(psi, z2) + psi)) == 0)

# ---- C6: exact commutator step for symbols b = f o x ---------------------
monos = [sp.Mul(*[xs[i] ** aa[i] for i in range(4)])
         for aa in itertools.product(range(4), repeat=4) if sum(aa) <= 3]
assert len(monos) == 35, 'C6 must span all monomials of deg <= 3'
ok = True
for k in range(4):
    for f in monos:
        b = sp.expand(f.subs(subx))
        Db = sp.expand(sum(Theta_x(k, i)*sp.diff(f, xs[i])
                           for i in range(4))).subs(subx)
        lhs = sp.simplify(Xact(k, Wsym(b, psi)) - Wsym(b, Xact(k, psi)))
        rhs = sp.simplify(sp.I*Wsym(Db, psi))
        if sp.simplify(lhs - rhs) != 0:
            ok = False; print('  C6 fail k=%d f=%s' % (k, f))
check('C6 [X_k, W(f o x)] = i W((D_k f) o x), ALL 35 monomials deg<=3, all k', ok)
k0 = 0
f6 = xs[2]
b6 = sp.expand(f6.subs(subx))
lhs6 = sp.simplify(Xact(k0, Wsym(b6, psi)) - Wsym(b6, Xact(k0, psi)))
wrong6 = sp.I*Wsym(sp.expand(b6), psi)   # drop the D_k, i.e. pretend remainder 0
check('C6-CTRL omitting the symmetrized remainder fails (fires)',
      sp.simplify(lhs6 - wrong6) != 0)

# ---- C7: exact finite-time Egorov ODE -------------------------------------
# g(t) = f o Phi_{k,-t} is an x-space function; Wsym needs the (z,p) symbol,
# so substitute x = x(z,p) (subx) before quantizing; d/dt commutes with subs.
ok = True
for k in range(4):
    for f in [xs[0]*xs[2], xs[0]*xs[3], xs[1]*xs[2], xs[2]**2, xs[0]*xs[1]*xs[3], xs[1]]:
        g = sp.expand(f.subs({xs[i]: Phi[k][i].subs({t: -t}) for i in range(4)},
                              simultaneous=True))
        dg = sp.expand(sp.diff(g, t))
        gsym = sp.expand(g.subs(subx))
        dgsym = sp.expand(dg.subs(subx))
        Wg = Wsym(gsym, psi)
        lhs = Wsym(dgsym, psi)
        rhs = sp.I*(Xact(k, Wg) - Wsym(gsym, Xact(k, psi)))
        if sp.simplify(lhs - rhs) != 0:
            ok = False; print('  C7 fail k=%d f=%s' % (k, f))
check('C7 exact Egorov ODE: d/dt W(f o Phi_{k,-t}) = i[X_k, W(f o Phi_{k,-t})]', ok)
# frozen bivector: [X_k, W(f o x)] - i W(Theta(x*) . df o x) != 0 for a sample
# point: records that only the exact-Theta dictionary has zero remainder (the
# printed local s/r* bound measures this frozen-chart deviation). Sample f = x_0,
# k = 2: D_2 x_0 = Theta_20(x) = -l x_2, frozen value -l x_2*, differ generically.
fz = xs[0]
bzz = sp.expand(fz.subs(subx))
term_exact = sp.simplify(Xact(2, Wsym(bzz, psi)) - Wsym(bzz, Xact(2, psi)))
xs0 = [sp.Symbol('x0s', real=True), sp.Symbol('x1s', real=True),
       sp.Symbol('x2s', real=True), sp.Symbol('x3s', real=True)]
th_star = [sum(l*cC[2, i, p]*xs0[p] for p in range(4)) for i in range(4)]
frozen_sym = sp.expand(sum(th_star[i]*sp.diff(fz, xs[i]) for i in range(4)))
frozen_ops = sp.I*frozen_sym*psi
check('C7-CTRL frozen-bivector dictionary has nonzero remainder for f=x0 (fires)',
      sp.simplify(term_exact - frozen_ops) != 0)

# ---- C9: iteration spot check of the all-order step -------------------------
ok9 = True
for k in range(4):
    for f in [xs[0] ** 3, xs[0] * xs[1] * xs[3], xs[0] * xs[2] ** 2,
              xs[1] * xs[2] * xs[3]]:
        cur = f
        for m in range(1, 4):
            dcur = sp.expand(sum(Theta_x(k, i) * sp.diff(cur, xs[i])
                                 for i in range(4)))
            bc = sp.expand(cur.subs(subx))
            ad = sp.simplify(Xact(k, Wsym(bc, psi)) - Wsym(bc, Xact(k, psi)))
            expm = sp.I * Wsym(sp.expand(dcur.subs(subx)), psi)
            if sp.simplify(ad - expm) != 0:
                ok9 = False; print('  C9 fail k=%d f=%s m=%d' % (k, f, m))
            cur = dcur
            if cur == 0:
                break
check('C9 iteration spot: [X_k, W(D_k^{m-1}f o x)] = i W(D_k^m f o x), m=1..3, all k', ok9)

# ---- C8: Weyl pairs --------------------------------------------------------
Lam = a*sp.log(sp.sqrt(z1**2 + z2**2)) + n*sp.atan2(z2, z1)
gradL = [sp.simplify(sp.diff(Lam, v)) for v in (z1, z2)]
ok = True
for comp in (0, 1):
    zc = (z1, z2)[comp]
    lhs = sp.simplify(sp.exp(-sp.I*Lam)*(-sp.I)*sp.diff(sp.exp(sp.I*Lam)*psi, zc))
    rhs = (-sp.I)*sp.diff(psi, zc) + gradL[comp]*psi
    if sp.simplify(lhs - rhs) != 0:
        ok = False; print('  C8 shear fail comp', comp)
check('C8 U^dag p U = p + grad Lambda (exact; U p U^dag = p - grad Lambda)', ok)
ok = True
for k in range(4):
    lhs = sp.simplify(sp.exp(-sp.I*Lam)*Xact(k, sp.exp(sp.I*Lam)*psi))
    want = Xact(k, psi) - (l*a*psi if k == 0 else -l*n*psi if k == 1 else 0)
    if sp.simplify(lhs - want) != 0:
        ok = False; print('  C8b fail k=', k)
check('C8b U^dag X_0 U = X_0 - l a; U^dag X_1 U = X_1 + l n; U^dag X_a U = X_a', ok)
# pair-level exactness: [X_k, U W(f o x) U^dag] psi = i U W((D_k f) o x) U^dag psi
ok = True
for k in range(4):
    for f in [xs[0], xs[2], xs[3], xs[0]*xs[2], xs[1]*xs[3], xs[2]**2, xs[0]**2]:
        b = sp.expand(f.subs(subx))
        Db = sp.expand(sum(Theta_x(k, i)*sp.diff(f, xs[i])
                           for i in range(4))).subs(subx)
        Udag = sp.exp(-sp.I*Lam)
        Wb_Udagpsi = Wsym(b, sp.simplify(Udag*psi))
        lhs = sp.simplify(Xact(k, sp.exp(sp.I*Lam)*Wb_Udagpsi)
                          - sp.exp(sp.I*Lam)*Wsym(b, sp.simplify(Udag*Xact(k, psi))))
        rhs = sp.simplify(sp.I*sp.exp(sp.I*Lam)*Wsym(Db, sp.simplify(Udag*psi)))
        if sp.simplify(lhs - rhs) != 0:
            ok = False; print('  C8c fail k=%d f=%s' % (k, f))
check('C8c [X_k, Q_{a,n}(f)] = i Q_{a,n}(D_k f) on f o x, deg f<=2, all k', ok)
# shear symbol mechanism + Theta(s)=0
shifts = [l*a, -l*n, 0, 0]
y = [xs[0] + shifts[0], xs[1] + shifts[1], xs[2], xs[3]]
ok = True
for f in [xs[0], xs[1], xs[2], xs[0]*xs[2], xs[1]*xs[3], xs[2]**2]:
    fy = sp.expand(f.subs({xs[i]: y[i] for i in range(4)}, simultaneous=True))
    lhs = sp.simplify(sp.exp(sp.I*Lam)*Wsym(sp.expand(f.subs(subx)),
                                            sp.simplify(sp.exp(-sp.I*Lam)*psi)))
    rhs = sp.simplify(Wsym(sp.expand(fy.subs(subx)), psi))
    if sp.simplify(lhs - rhs) != 0:
        ok = False; print('  C8d fail f=', f)
check('C8d U W(f o x) U^dag = W(f o y), y = x + (l a, -l n, 0, 0), deg f<=2', ok)
okS = True
for k in range(4):
    for i in range(4):
        sc = sp.expand(Theta_x(k, i).subs({xs[2]: 0, xs[3]: 0}))
        if sp.simplify(sc) != 0:
            okS = False
check('C8e Theta(s) = 0 for s in span(e0,e1) (c^m = 0 for m in {0,1})', okS)
Lam3 = Lam + z1**3
lin = sp.simplify(sp.exp(-sp.I*Lam)*Xact(0, sp.exp(sp.I*Lam)*psi)
                         - Xact(0, psi) + l*a*psi)
cub = sp.simplify(sp.exp(-sp.I*Lam3)*Xact(0, sp.exp(sp.I*Lam3)*psi)
                         - Xact(0, psi) + l*a*psi)
check('C8-CTRL cubic U-phase breaks the shear mechanism (fires)',
      sp.simplify(lin) == 0 and sp.simplify(cub) != 0)

print('PASS: %d, FAIL: %d' % (len(PASS), len(FAIL)))
print('ALL CHECKS PASSED' if not FAIL else 'FAILURES: ' + repr(FAIL))
sys.exit(0 if not FAIL else 1)
