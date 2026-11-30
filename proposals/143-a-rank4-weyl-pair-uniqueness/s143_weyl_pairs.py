"""Item 143: Weyl pairs of the A_{4,12} rank-4 stationary point (appH item-142 paragraph).
Run from repo root:  python proposals/143-a-rank4-weyl-pair-uniqueness/s143_weyl_pairs.py
sympy only. Every check prints PASS/FAIL; every positive control must print FIRED.
Conventions: {f,g} = d_z f . d_p g - d_p f . d_z g ; p = -i grad ; [W(f),W(g)] = i W({f,g}) for deg<=2.
Symbolic output is a check, not a proof; the proofs are in proposal-r1.md."""
import itertools, sys
import sympy as sp

z1, z2, p1, p2 = sp.symbols('z1 z2 p1 p2', real=True)
Z, P = (z1, z2), (p1, p2)
ell, al = sp.symbols('ell alpha', positive=True)
nn = sp.Symbol('n', integer=True)
g = sp.Function('g')(z1, z2)
NPASS = NFAIL = NCTRL = 0


def ok(name, cond):
    global NPASS, NFAIL
    if cond:
        NPASS += 1; print('PASS', name)
    else:
        NFAIL += 1; print('FAIL', name)


def fired(name, cond):
    global NCTRL, NFAIL
    if cond:
        NCTRL += 1; print('CTRL-%s FIRED' % name)
    else:
        NFAIL += 1; print('CTRL-%s SILENT (FAIL)' % name)


def Pop(f, j, k=1):
    for _ in range(k):
        f = -sp.I * sp.diff(f, Z[j])
    return f


def W(F, h):
    """Weyl quantization of a symbol polynomial in p with z-dependent coefficients, applied to h."""
    F = sp.expand(F)
    poly = sp.Poly(F, p1, p2)
    out = 0
    for (m, n_), a in poly.terms():
        s = 0
        for j in range(m + 1):
            for k in range(n_ + 1):
                inner = a * Pop(Pop(h, 0, m - j), 1, n_ - k)
                s += sp.binomial(m, j) * sp.binomial(n_, k) * Pop(Pop(inner, 0, j), 1, k)
        out += s / sp.Integer(2) ** (m + n_)
    return out


def conj(Lam, F, h):
    """e^{i Lam} W(F) e^{-i Lam} applied to h."""
    return sp.exp(sp.I * Lam) * W(F, sp.exp(-sp.I * Lam) * h)


def zero(e):
    return sp.simplify(sp.expand(e)) == 0


def pb(f, h):
    return sp.expand(sum(sp.diff(f, Z[i]) * sp.diff(h, P[i]) - sp.diff(f, P[i]) * sp.diff(h, Z[i]) for i in range(2)))


def tilde(Lam, F, cubic=True, sign=-1):
    """Predicted symbol of e^{iLam}W(F)e^{-iLam}: exp((1/24) d3Lam d_p^3) F, then p -> p + sign*grad Lam."""
    Ft = F
    if cubic:
        for i, j, k in itertools.product(range(2), repeat=3):
            Ft += sp.Rational(1, 24) * sp.diff(Lam, Z[i], Z[j], Z[k]) * sp.diff(F, P[i], P[j], P[k])
    gl = [sp.diff(Lam, z) for z in Z]
    return sp.expand(Ft.subs({p1: p1 + sign * gl[0], p2: p2 + sign * gl[1]}, simultaneous=True))


print('== P1 master conjugation formula, generic Lambda and coefficient a(z), symbols of degree <= 3 in p')
Lg = sp.Function('Lam')(z1, z2)
a = sp.Function('a')(z1, z2)
for F in [a * p1, a * p1 * p2, a * p2 ** 2, a * p1 ** 2 * p2, a * p1 ** 3, a * p1 * p2 ** 2]:
    ok('P1 conj formula exact for %s' % F, zero(conj(Lg, F, g) - W(tilde(Lg, F), g)))
deg2 = a * p1 * p2 + a * p2 ** 2
ok('P1 degree<=2: cubic term absent (no 3rd-derivative contribution)', sp.expand(tilde(Lg, deg2) - tilde(Lg, deg2, cubic=False)) == 0)
fired('P1-dropcubic', not zero(conj(Lg, a * p1 ** 3, g) - W(tilde(Lg, a * p1 ** 3, cubic=False), g)))
fired('P1-wrongsign', not zero(conj(Lg, a * p1, g) - W(tilde(Lg, a * p1, sign=+1), g)))

print('== P2 the family U = e^{i Lambda}, Lambda = alpha ln|z| + n*theta')
th = sp.atan2(z2, z1)
Lam = al * sp.log(z1 ** 2 + z2 ** 2) / 2 + nn * th
x = [-ell * (z1 * p1 + z2 * p2), ell * (z1 * p2 - z2 * p1), -ell * z1, -ell * z2]
Xop = [lambda h: sp.I * ell * (z1 * sp.diff(h, z1) + z2 * sp.diff(h, z2) + h),
       lambda h: sp.I * ell * (z2 * sp.diff(h, z1) - z1 * sp.diff(h, z2)),
       lambda h: -ell * z1 * h, lambda h: -ell * z2 * h]
for k in range(4):
    ok('P2 W(x_%d) = X_%d (142 chart)' % (k, k), zero(W(x[k], g) - Xop[k](g)))
delta = [-ell * al, ell * nn, 0, 0]
for k in range(4):
    lhs = sp.exp(-sp.I * Lam) * Xop[k](sp.exp(sp.I * Lam) * g)   # U^{-1} X_k U
    ok('P2 U^-1 X_%d U = W(x_%d + delta_%d), delta=(-l a, l n,0,0)' % (k, k, k), zero(lhs - W(x[k] + delta[k], g)))
gl = [sp.diff(Lam, z) for z in Z]
shifted = [sp.simplify(xx.subs({p1: p1 - gl[0], p2: p2 - gl[1]}, simultaneous=True) - xx) for xx in x]
ok('P2 x(z, p - grad Lambda) = x - delta', all(sp.simplify(shifted[k] + delta[k]) == 0 for k in range(4)))
fired('P2-wrongdelta', not zero(sp.exp(-sp.I * Lam) * Xop[0](sp.exp(sp.I * Lam) * g) - W(x[0] + ell * al, g)))
# integer n required for single-valuedness of e^{i n theta} on a loop around z=0
fired('P2-halfinteger-n-not-single-valued (e^{i pi} != 1)', sp.simplify(sp.exp(sp.I * sp.Rational(1, 2) * 2 * sp.pi) - 1) != 0)

print('== P3 brackets of A_{4,12} for the symbols x and for x + delta')
ad = [(0, 2, ell * x[2]), (0, 3, ell * x[3]), (1, 2, ell * x[3]), (1, 3, -ell * x[2]), (0, 1, 0), (2, 3, 0)]
for q, nm in [(x, 'x'), ([x[k] + delta[k] for k in range(4)], 'x+delta')]:
    ok('P3 brackets {q_k,q_l} = l c_kl^m q_m for q=%s' % nm, all(sp.expand(pb(q[i], q[j]) - r) == 0 for i, j, r in ad))

print('== P4 classification with q2=-l z1, q3=-l z2: general quadratic q0,q1 in (z,p)')
V = [z1, z2, p1, p2]
mons = [sp.Integer(1)] + V + [V[i] * V[j] for i in range(4) for j in range(i, 4)]
A = sp.symbols('A0:15'); B = sp.symbols('B0:15')
q0 = sum(c * m for c, m in zip(A, mons)); q1 = sum(c * m for c, m in zip(B, mons))
q2, q3 = x[2], x[3]
eqs = []
for e in [pb(q0, q2) - ell * q2, pb(q0, q3) - ell * q3, pb(q1, q2) - ell * q3, pb(q1, q3) + ell * q2]:
    eqs += sp.Poly(e, *V).coeffs()
lin = sp.solve(eqs, list(A) + list(B), dict=True)[0]
q0s, q1s = sp.expand(q0.subs(lin)), sp.expand(q1.subs(lin))
eqs2 = sp.Poly(pb(q0s, q1s), *V).coeffs()
sol2 = sp.solve(eqs2, [s for s in (A + B) if s in (q0s + q1s).free_symbols], dict=True)
ok('P4 {q0,q1}=0 gives a single linear solution branch', len(sol2) == 1)
q0f, q1f = sp.expand(q0s.subs(sol2[0])), sp.expand(q1s.subs(sol2[0]))
free = sorted((q0f + q1f).free_symbols - {z1, z2, p1, p2, ell}, key=str)
ok('P4 solution space dimension 7 (F: 6 coefficients, G_0: 1)', len(free) == 7)
ok('P4 p-dependence forced: q0 = x0 + F(z), q1 = x1 + G(z)',
   sp.expand(sp.diff(q0f - x[0], p1)) == 0 and sp.expand(sp.diff(q0f - x[0], p2)) == 0 and
   sp.expand(sp.diff(q1f - x[1], p1)) == 0 and sp.expand(sp.diff(q1f - x[1], p2)) == 0)
# gauge p -> p + grad chi, chi quadratic in z (stabilizer of the functions z1,z2 in ISp(4))
cs = sp.symbols('c1:6'); chi = cs[0] * z1 + cs[1] * z2 + cs[2] * z1 ** 2 + cs[3] * z1 * z2 + cs[4] * z2 ** 2
sub = {p1: p1 + sp.diff(chi, z1), p2: p2 + sp.diff(chi, z2)}
q0g, q1g = sp.expand(q0f.subs(sub, simultaneous=True)), sp.expand(q1f.subs(sub, simultaneous=True))
F_ = sp.expand(q0g - x[0]); G_ = sp.expand(q1g - x[1])
nonconst = [c for c in sp.Poly(F_, z1, z2).as_dict().items() if sum(c[0]) > 0]
solc = sp.solve([c[1] for c in nonconst], cs, dict=True)
ok('P4 gauge chi removes all nonconstant terms of F', len(solc) == 1)
G2 = sp.expand(G_.subs(solc[0]))
ok('P4 after gauge G is constant (normal form q = x + (F0, G0, 0, 0))', sp.Poly(G2, z1, z2).total_degree() <= 0)
F0 = sp.Poly(F_, z1, z2).as_dict().get((0, 0), 0); G0 = sp.Poly(G_, z1, z2).as_dict().get((0, 0), 0)
ok('P4 F0, G0 gauge-invariant (independent of chi)', not (sp.sympify(F0).free_symbols & set(cs)) and not (sp.sympify(G0).free_symbols & set(cs)))
fired('P4-gauge-nontrivial', sp.expand(F_.subs({c: 1 for c in cs}) - F_.subs({c: 0 for c in cs})) != 0)

print('== P5 rotation normal form: centralizer of Q1/l = a H1 - b H2 + spectrum of ad(C) on E_{-i}')
Hs = [(z1 ** 2 + p1 ** 2) / 2, (z2 ** 2 + p2 ** 2) / 2]
quad = [V[i] * V[j] for i in range(4) for j in range(i, 4)]
basis = V + quad   # constants have ad-eigenvalue 0 and never enter E_{-i}


def admat(Q):
    M = sp.zeros(len(basis), len(basis))
    for j, bfn in enumerate(basis):
        e = pb(Q, bfn)
        cd = sp.Poly(e, *V).as_dict() if e != 0 else {}
        for i, bb in enumerate(basis):
            M[i, j] = cd.get(sp.Poly(bb, *V).monoms()[0], 0)
    return M


def real_eig_possible(s1, s2):
    Q1 = s1 * Hs[0] + s2 * Hs[1]
    M1 = admat(Q1)
    Eneg = (M1 + sp.I * sp.eye(len(basis))).nullspace()
    cent = [sum(c * qq for c, qq in zip(v, quad)) for v in admat(Q1)[4:, 4:].nullspace()]
    if not Eneg or not cent:
        return False, len(Eneg), len(cent)
    ts = sp.symbols('t0:%d' % len(cent), real=True)
    C = sum(t * c for t, c in zip(ts, cent))
    Emat = sp.Matrix.hstack(*Eneg)
    R = (Emat.pinv() * admat(C) * Emat).applyfunc(sp.simplify)   # ad(C) restricted (E_{-i} is invariant)
    # real nonzero eigenvalue possible iff the restricted matrix is not anti-Hermitian for some real t
    nonimag = any(sp.simplify(sp.re(ev)) != 0 for ev in R.subs({t: sp.Rational(k + 2, 3) for k, t in enumerate(ts)}).eigenvals())
    antiherm = sp.simplify(R + R.H.subs({sp.conjugate(t): t for t in ts})) == sp.zeros(*R.shape)
    return (not antiherm) or nonimag, len(Eneg), len(cent)


results = {}
for s1, s2 in [(1, -1), (1, -2), (2, -1), (1, -3), (3, -2), (2, -5), (1, 1), (2, 1), (1, 0), (2, 0)]:
    rp, de, dc = real_eig_possible(s1, s2)
    results[(s1, s2)] = rp
    print('   (s1,s2)=(%d,%d): dim E_-i=%d, dim centralizer=%d, real eigenvalue possible=%s' % (s1, s2, de, dc, rp))
ok('P5 coprime opposite-sign (a,b)!=(1,1): no real eigenvalue on E_-i', not any(results[k] for k in [(1, -2), (2, -1), (1, -3), (3, -2), (2, -5)]))
ok('P5 same-sign (1,1),(2,1): no real eigenvalue (compact centralizer or empty E_-i)', not results[(1, 1)] and not results[(2, 1)])
fired('P5-(1,-1)-dilation-real', results[(1, -1)])
print('INFO P5 zero-frequency cases (1,0),(2,0) are excluded by the two-sided spectrum of X_1 (proof step R2), not by P5')
EL = (admat(Hs[0] - Hs[1]) + sp.I * sp.eye(len(basis))).nullspace()
ok('P5 for H1-H2 the -i eigenspace is purely linear (dim 2)', len(EL) == 2 and all(all(v[i] == 0 for i in range(4, len(basis))) for v in EL))

print('== P6 quantization maps Q_delta(f) = U W(f(x+delta)) U^-1 versus Q(f) = W(f(x)) on test polynomials')


def Qd(f, h):
    xs = sp.symbols('y0:4')
    Fd = f(*[x[k] + delta[k] for k in range(4)])
    return sp.exp(sp.I * Lam) * W(Fd, sp.exp(-sp.I * Lam) * h)


def Q(f, h):
    return W(f(*x), h)


def D3sym(f):
    """predicted Q_delta(f) - Q(f) symbol for cubic f: (1/24) d3Lam d_p^3 (f o x)."""
    F = sp.expand(f(*x)); out = 0
    for i, j, k in itertools.product(range(2), repeat=3):
        out += sp.Rational(1, 24) * sp.diff(Lam, Z[i], Z[j], Z[k]) * sp.diff(F, P[i], P[j], P[k])
    return sp.simplify(out)


tests2 = {'x0^2': lambda a0, a1, a2, a3: a0 ** 2, 'x0*x1': lambda a0, a1, a2, a3: a0 * a1,
          'x1^2*x2': lambda a0, a1, a2, a3: a1 ** 2 * a2, 'x0*x1*x3+x0^2*x2^2': lambda a0, a1, a2, a3: a0 * a1 * a3 + a0 ** 2 * a2 ** 2}
for nm, f in tests2.items():
    ok('P6 Q_delta = Q exactly on %s (degree <= 2 in x0,x1)' % nm, zero(Qd(f, g) - Q(f, g)))
cub = {'x0^3': lambda a0, a1, a2, a3: a0 ** 3, 'x1^3': lambda a0, a1, a2, a3: a1 ** 3,
       'x0^2*x1': lambda a0, a1, a2, a3: a0 ** 2 * a1, 'x0*x1^2': lambda a0, a1, a2, a3: a0 * a1 ** 2}
vals = {}
for nm, f in cub.items():
    d = D3sym(f)
    vals[nm] = d
    ok('P6 Q_delta(%s) - Q(%s) = W(D3 symbol) exactly' % (nm, nm), zero(Qd(f, g) - Q(f, g) - d * g))
    print('   D3 symbol for %s = %s' % (nm, d))
ok('P6 Q_delta(x0^3) - Q(x0^3) = -l^3 alpha/2 (n-independent constant)', sp.simplify(vals['x0^3'] + ell ** 3 * al / 2) == 0)
y0, y1 = sp.symbols('y0 y1')
D3c = lambda fpoly: sp.expand(-ell ** 3 / 12 * sp.re(sp.expand(sum(sp.binomial(3, j) * (-sp.I) ** j * (al - sp.I * nn) * sp.diff(fpoly, y0, 3 - j, y1, j) for j in range(4)))))
cubp = {'x0^3': y0 ** 3, 'x1^3': y1 ** 3, 'x0^2*x1': y0 ** 2 * y1, 'x0*x1^2': y0 * y1 ** 2}
ok('P6 compact form D3 = -(l^3/12) Re[(alpha - i n)(d0 - i d1)^3] on all four cubics', all(sp.simplify(D3c(cubp[k]) - vals[k]) == 0 for k in cubp))
fired('P6-compactform-wrongsign', any(sp.simplify(D3c(cubp[k]).subs(nn, -nn) - vals[k]) != 0 for k in cubp))
fired('P6-cubic-differs', sp.simplify(vals['x0^3']) != 0)
for nm, d in vals.items():
    print('   simplified %s : %s' % (nm, sp.factor(sp.simplify(d))))

print('== P7 off-default numeric sweep: alpha in {-2.5,-1,0,0.7,3}, n in {-2,-1,0,1,3}, l in {0.3,1,2}')
gnum = sp.exp(-(z1 - sp.Rational(1, 2)) ** 2 - (z2 + sp.Rational(1, 3)) ** 2) * (1 + z1 * z2)
pt = {z1: sp.Rational(7, 10), z2: -sp.Rational(11, 10)}
bad = 0; cnt = 0
for av in [-2.5, -1, 0, 0.7, 3]:
    for nv in [-2, -1, 0, 1, 3]:
        for lv in [0.3, 1, 2]:
            sbs = {al: av, nn: nv, ell: lv}
            for nm, f in list(tests2.items())[:2]:
                e = (Qd(f, gnum) - Q(f, gnum)).subs(sbs).subs(pt)
                cnt += 1; bad += abs(complex(sp.N(e))) > 1e-9
            e = (Qd(cub['x0^3'], gnum) - Q(cub['x0^3'], gnum) + lv ** 3 * av / 2 * gnum).subs(sbs).subs(pt)
            cnt += 1; bad += abs(complex(sp.N(e))) > 1e-9
ok('P7 sweep: %d evaluations, %d mismatches' % (cnt, bad), bad == 0)
e = (Qd(cub['x0^3'], gnum) - Q(cub['x0^3'], gnum)).subs({al: 3, nn: 0, ell: 2}).subs(pt)
fired('P7-alpha3-nonzero', abs(complex(sp.N(e))) > 1e-6)

print('SUMMARY pass=%d fail=%d controls_fired=%d' % (NPASS, NFAIL, NCTRL))
sys.exit(1 if NFAIL else 0)
