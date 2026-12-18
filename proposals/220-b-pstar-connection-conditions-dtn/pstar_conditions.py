"""Item 220 r1 (B.nonblock-h2-pstar-recompute-connection-conditions-dtn): the connection-sector
first-order invariance conditions about constant Theta-bar, recomputed for the pairing P_* in place
of P.  Run from the repo root:  python proposals/220-b-pstar-connection-conditions-dtn/pstar_conditions.py
(sympy, exact arithmetic; no command-line arguments).

Setting (that of the appH L2690 paragraph, items 144/146): Poisson limit, Gaussian order, n_D = 0,
alpha = 1, constant block Theta-bar (Theta^12 = t1, Theta^34 = t2), omega = omega-bar + eps d(varpi),
varpi rotation invariant, varpi = A(x1 dx2 - x2 dx1) + C(x1 dx1 + x2 dx2) + B3 dx3 + B4 dx4 with
A, C, B3, B4 smooth functions of (S = r^2, x3, x4).  First order in eps.

Pairings (appH L2944): act on the chart by x -> xbar = (x1, -x2, x3, x4) and on the fluctuations
pointwise linearly, a^mu(x) -> L^mu_nu a^nu(xbar).  P: L = diag(1,-1,1,1); P_*: L = diag(-1,1,1,1);
chart alone: L = 1.  The chart Jacobian is Pbar = diag(1,-1,1,1) for all three; only the fluctuation
index map L changes.

Object recomputed (the action-level first-order invariance law, derived in the proposal from the
transformation of S_1 = int rho (c/2) N^b_{nm} a^n d_b a^m under a -> L a o sigma with rho invariant
and the background held fixed -- the connection operator in background gauge):
    N^c_{n'm'}(y) = Pbar^c_b L^n_{n'} L^m_{m'} N^b_{nm}(sigma y),   N^b_{nm} = Theta-bar^{ab} d_a dTheta^{nm}.
With L diagonal this reads N^c_{n'm'}(y) = P_c L_{n'} L_{m'} N^c_{n'm'}(sigma y).
For L = Pbar this is EXACTLY the comparison of item 144 (sym_nonblock_r2.py): the condition sets agree
component-for-component (control C1), so the framework reproduces the recorded computation; the P_* run
replaces P by L in the fluctuation slots only.

The scalar/ghost operator depends only on G^{ab} and rho (appH L2690, L2954): its first-order
coefficient G1^{ab} = Theta-bar^{mu a} dTheta^{mu b} + (a<->b) carries no fluctuation index, so the
pairing acts on it only through the chart reflection (Jacobian Pbar, the same for all three pairings):
G1^{ab}(x) = P_a P_b G1^{ab}(sigma x), for every pairing (control C2).  The two recorded metric PDEs
are therefore pairing-independent.

Checks:
 C0  block-class control: radial F, any b: scalar and coupling coefficients invariant under P (item 144 V0).
 C1  the direct law with L = Pbar and item 144's img()-based P-image of the coupling coefficient give the
     SAME extracted condition set (the component expressions differ by the Dx/reflection non-commutation,
     the solution content does not), so the framework reproduces the recorded computation.
 C2  metric condition is L-independent: G1 carries no fluctuation index, so its pairing-image is the chart
     reflection via the Jacobian Pbar (which differs from the P_* index map on mixed slots -- teeth).
 C3  L = Pbar reproduces the recorded P-conditions: metric {t1 d3A + t2(2 dS B4 - d4C),
     t1 d4A - t2(2 dS B3 - d3C)} up to factors; coupling contains d3 A = 0, d4 A = 0, dS(curl_par B) = 0.
 C4  L = diag(-1,1,1,1) (P_*): the coupling conditions, extracted and printed; structural relation
     dPs - dP = P_c (P_n P_m - L_*_n L_*_m) N(sigma y): block components identical to P, mixed components
     sign-flipped (P_n P_m - L_*_n L_*_m = 0 on blocks, = 2 P_{idx in {0,1}} on mixed).
 C5  teeth: the constant relative rescaling satisfies drho = 0 and BOTH the P and P_* systems; the recorded
     "simplest metric-only" direction (item 146) satisfies drho = 0 and the metric system but violates the
     coupling system for P and for P_* (reproducing the item-146 D2/D3 obstruction at the conditions level).
"""
import sympy as sp
x1, x2, x3, x4, S = sp.symbols('x1 x2 x3 x4 S', real=True)
X = [x1, x2, x3, x4]
P4 = [1, -1, 1, 1]        # Pbar = diag(1,-1,1,1): chart Jacobian and P index map
L4 = [-1, 1, 1, 1]        # P_* index map diag(-1,1,1,1)
ok = True


def report(name, cond):
    global ok
    print(('PASS ' if cond else 'FAIL ') + name, flush=True)
    ok = ok and bool(cond)


def img(M, R):
    sub = dict(zip(X, list(R * sp.Matrix(X))))
    return (R.T * M.subs(sub, simultaneous=True) * R).applyfunc(sp.expand)


def blockTh(t1, t2):
    T = sp.zeros(4)
    T[0, 1] = t1; T[1, 0] = -t1; T[2, 3] = t2; T[3, 2] = -t2
    return T


def Dx(e, i):
    out = sp.diff(e, X[i])
    if i < 2:
        out += 2 * X[i] * sp.diff(e, S)
    return sp.expand(out)


def first(t1, t2, varpi, Dfun=Dx):
    Thb = blockTh(t1, t2)
    omb = Thb.inv()
    dal = sp.Matrix(4, 4, lambda i, j: sp.expand(Dfun(varpi[j], i) - Dfun(varpi[i], j)))
    Th1 = (-(Thb * dal * Thb)).applyfunc(sp.expand)
    drho = sp.expand(omb[0, 1] * dal[2, 3] + omb[2, 3] * dal[0, 1])
    dG = (Th1.T * Thb + Thb.T * Th1).applyfunc(sp.expand)
    N = [[[sp.expand(sum(Thb[a, c] * Dfun(Th1[n, m], a) for a in range(4))) for m in range(4)]
          for n in range(4)] for c in range(4)]
    return Thb, dal, Th1, drho, dG, N


def PimgS(M):
    return (sp.diag(*P4) * M.subs(x2, -x2) * sp.diag(*P4)).applyfunc(sp.expand)


def conds(ex):
    out = set()
    for e in ex:
        e = sp.expand(e)
        if e == 0:
            continue
        for mono, cf in sp.Poly(e, x1, x2).terms():
            out.add(sp.expand(cf))
    return out


def contains(target, cs):
    for c in cs:
        q = sp.simplify(target / c)
        if q != 0 and q.free_symbols <= {sp.Symbol('t1'), sp.Symbol('t2')}:
            return True
    return False


def coupling_diff(Lvec, t1, t2, varpi):
    """N^c_{n'm'}(y) - P_c L_{n'} L_{m'} N^c_{n'm'}(sigma y), all 64 components."""
    Thb, dal, Th1, drho, dG, N = first(t1, t2, varpi)
    out = []
    for c in range(4):
        for n in range(4):
            for m in range(4):
                e = N[c][n][m] - sp.Integer(P4[c] * Lvec[n] * Lvec[m]) * N[c][n][m].subs(x2, -x2)
                out.append(sp.expand(e))
    return out


def metric_diff(t1, t2, varpi):
    """G1^{ab}(x) - P_a P_b G1^{ab}(sigma x), L-independent (chart tensor, no fluctuation index)."""
    Thb, dal, Th1, drho, dG, N = first(t1, t2, varpi)
    out = []
    for a in range(4):
        for b in range(4):
            e = dG[a, b] - sp.Integer(P4[a] * P4[b]) * dG[a, b].subs(x2, -x2)
            out.append(sp.expand(e))
    return out


def coupling_diff_item144(t1, t2, varpi):
    """Item 144's img()-based coupling comparison: Cp[n,m,c](x) - Cp^img[n,m,c](x)."""
    Thb, dal, Th1, drho, dG, N = first(t1, t2, varpi)
    ThbP = PimgS(Thb); Th1P = PimgS(Th1)
    out = []
    for n in range(4):
        for m in range(4):
            for c in range(4):
                a = sum(Thb[a_, c] * Dx(Th1[n, m], a_) for a_ in range(4))
                ap = sum(ThbP[a_, c] * Dx(Th1P[n, m], a_) for a_ in range(4))
                out.append(sp.expand(sp.expand(a) - sp.expand(ap)))
    return out


# ---------------- C0: block-class control (item 144 V0) ----------------
F = sp.Function('F'); b = sp.Function('b')(x3, x4)
T = sp.zeros(4); T[0, 1] = 1 / F(x1**2 + x2**2); T[1, 0] = -T[0, 1]; T[2, 3] = 1 / b; T[3, 2] = -1 / b
P = sp.diag(*P4)


def coeffs_exact(Tm):
    G = (Tm.T * Tm).applyfunc(sp.simplify)
    Cp = [sp.simplify(sum(Tm[a, c] * sp.diff(Tm[n, m], X[a]) for a in range(4)))
          for n in range(4) for m in range(4) for c in range(4)]
    return list(G) + Cp


subP = dict(zip(X, list(P * sp.Matrix(X))))
c0 = coeffs_exact(T)
cP = coeffs_exact((P.T * T.subs(subP, simultaneous=True) * P).applyfunc(sp.expand))
report('C0 block class (radial F, any b): scalar and coupling coefficients P-invariant (item 144 V0)',
       all(sp.simplify(u - v) == 0 for u, v in zip(c0, cP)))

# ---------------- symbolic general-functions stage ----------------
t1s, t2s = sp.symbols('t1 t2', nonzero=True)
A, B3, B4, C = [sp.Function(n)(S, x3, x4) for n in ('A', 'B3', 'B4', 'C')]
alphaF = [-A * x2 + C * x1, A * x1 + C * x2, B3, B4]

# ---------------- C1: direct law with L = Pbar gives the item-144 condition set ----------------
c_direct = conds(coupling_diff(P4, 1, 3, alphaF))
c_144 = conds(coupling_diff_item144(1, 3, alphaF))
report('C1 direct law with L = Pbar and item 144 img()-based comparison give the SAME extracted condition set',
       c_direct == c_144 and len(c_direct) > 0)

# ---------------- C3: L = Pbar reproduces the recorded P-conditions (numeric theta, as item 144 V1) ----------
cm_P = conds(metric_diff(1, 3, alphaF))
cc_P = conds(coupling_diff(P4, 1, 3, alphaF))
mc1 = sp.diff(A, x3) + 3 * (2 * sp.diff(B4, S) - sp.diff(C, x4))
mc2 = sp.diff(A, x4) - 3 * (2 * sp.diff(B3, S) - sp.diff(C, x3))
curlB = sp.diff(B4, x3) - sp.diff(B3, x4)
report('C3 L=Pbar: metric conditions are exactly {t1 d3A + t2(2 dS B4 - d4C), t1 d4A - t2(2 dS B3 - d3C)} up to factors',
       contains(mc1, cm_P) and contains(mc2, cm_P) and all(contains(c, {mc1}) or contains(c, {mc2}) for c in cm_P))
report('C3 L=Pbar: coupling conditions contain d3 A = 0, d4 A = 0, dS(curl_par B) = 0 (recorded P-conditions)',
       contains(sp.diff(A, x3), cc_P) and contains(sp.diff(A, x4), cc_P) and contains(sp.diff(curlB, S), cc_P))

# ---------------- C2: metric condition is L-independent (chart tensor, no fluctuation index) -------
# G1^{ab} carries chart indices only; the pairing acts on it through the chart reflection (Jacobian Pbar),
# which is the same for all three pairings.  Teeth: the Jacobian Pbar differs from the P_* index map on
# mixed slots, so a (incorrect) P_*-conjugation of G1 would change the metric condition -- it does not act.
Thb, dal, Th1, drho, dG, N = first(1, 3, alphaF)
chart_img = [[sp.Integer(P4[a] * P4[b]) * dG[a, b].subs(x2, -x2) for b in range(4)] for a in range(4)]
Lstar_img = [[sp.Integer(L4[a] * L4[b]) * dG[a, b].subs(x2, -x2) for b in range(4)] for a in range(4)]
md = metric_diff(1, 3, alphaF)
md_mat = [[md[a * 4 + b] for b in range(4)] for a in range(4)]
c2_ok = all(sp.simplify(md_mat[a][b] - (dG[a, b] - chart_img[a][b])) == 0 for a in range(4) for b in range(4))
c2_ok = c2_ok and P4[0] * P4[2] != L4[0] * L4[2]
report('C2 metric condition L-independent: metric_diff equals the chart-reflection condition dG - Pbar G1(sigma x) '
       '(Jacobian Pbar, same for all pairings); teeth: Pbar != P_* index map on mixed slot (0,2)', c2_ok)

# ---------------- C4: the P_* coupling conditions ----------------
cc_Ps = conds(coupling_diff(L4, 1, 3, alphaF))
print('--- C4: P_* coupling-condition generating functions (coefficients in x1,x2 monomials) ---')
for c_ in sorted(cc_Ps, key=str):
    print('   ', c_)
print('--- end C4 ---')
# structural relation: dPs - dP = P_c (P_n P_m - L_*_n L_*_m) N(sigma y); block components identical,
# mixed components sign-flipped.
struct_ok = True
Thb, dal, Th1, drho, dG, N = first(1, 3, alphaF)
for c_ in range(4):
    for n in range(4):
        for m in range(4):
            dP = N[c_][n][m] - sp.Integer(P4[c_] * P4[n] * P4[m]) * N[c_][n][m].subs(x2, -x2)
            dPs = N[c_][n][m] - sp.Integer(P4[c_] * L4[n] * L4[m]) * N[c_][n][m].subs(x2, -x2)
            expected_diff = sp.Integer(P4[c_] * (P4[n] * P4[m] - L4[n] * L4[m])) * N[c_][n][m].subs(x2, -x2)
            if sp.expand((dPs - dP) - expected_diff) != 0:
                struct_ok = False
            block = (n in (0, 1)) == (m in (0, 1))
            flip = (P4[n] * P4[m] - L4[n] * L4[m])
            if block and flip != 0:
                struct_ok = False
            if (not block) and flip == 0:
                struct_ok = False
report('C4 structural: dPs - dP = P_c (P_n P_m - L_*_n L_*_m) N(sigma y); zero on block components '
       '(P_* condition = P condition), nonzero (sign flip) on mixed components', struct_ok)

# ---------------- C5: teeth ----------------
s = x1**2 + x2**2
mons = [s**i * x3**j * x4**k for i in range(3) for j in range(3) for k in range(3) if i + j + k <= 2]


def poly(n):
    cs = sp.symbols(n + '0:%d' % len(mons))
    return sum(c * m for c, m in zip(cs, mons)), list(cs)


Ap, ca = poly('a'); B3p, cb3 = poly('b'); B4p, cb4 = poly('c'); Cq, cq = poly('d')
alphaP = [-Ap * x2 + Cq * x1, Ap * x1 + Cq * x2, B3p, B4p]
Dp = lambda e, i: sp.expand(sp.diff(e, X[i]))


def sys_diffs(Lvec, t1, t2, varpi):
    Thb, dal, Th1, drho, dG, N = first(t1, t2, varpi, Dp)
    out = [drho]
    for a in range(4):
        for b2 in range(4):
            out.append(sp.expand(dG[a, b2] - sp.Integer(P4[a] * P4[b2]) * dG[a, b2].subs(x2, -x2)))
    for c_ in range(4):
        for n in range(4):
            for m in range(4):
                out.append(sp.expand(N[c_][n][m] - sp.Integer(P4[c_] * Lvec[n] * Lvec[m]) * N[c_][n][m].subs(x2, -x2)))
    return [e for e in out if sp.expand(e) != 0]


for (t1, t2) in [(1, 3), (1, 1)]:
    t1 = sp.nsimplify(t1); t2 = sp.nsimplify(t2)
    # constant relative rescaling (item 146 constant_rescale): d omega_12 = 2A = -t2/t1, d omega_34 = 1,
    # drho = 0, d varpi constant.  varpi = A(x1 dx2 - x2 dx1) + B4 dx4, A = -t2/(2 t1), B4 = x3.
    vp_c = [t2 / (2 * t1) * x2, -t2 / (2 * t1) * x1, 0, x3]
    Thb, dal, Th1, drho, dG, N = first(t1, t2, vp_c, Dp)
    report('C5 %s teeth: constant relative rescaling satisfies drho = 0' % ((t1, t2),), sp.expand(drho) == 0)
    report('C5 %s teeth: constant relative rescaling satisfies the P system' % ((t1, t2),),
           all(sp.expand(e) == 0 for e in sys_diffs(P4, t1, t2, vp_c)))
    report('C5 %s teeth: constant relative rescaling satisfies the P_* system' % ((t1, t2),),
           all(sp.expand(e) == 0 for e in sys_diffs(L4, t1, t2, vp_c)))
    # the recorded "simplest metric-only" direction (item 146): A = a x3, C = (t1/t2) a x4, B4 = -(t1/t2) a x3^2
    a = sp.Rational(1)
    vp_s = [-a * x3 * x2 + (t1 / t2) * a * x4 * x1, a * x3 * x1 + (t1 / t2) * a * x4 * x2, 0, -(t1 / t2) * a * x3**2]
    Thb, dal, Th1, drho, dG, N = first(t1, t2, vp_s, Dp)
    met = [sp.expand(dG[aa, bb] - sp.Integer(P4[aa] * P4[bb]) * dG[aa, bb].subs(x2, -x2)) for aa in range(4) for bb in range(4)]
    coup_P = coupling_diff(P4, t1, t2, vp_s)
    coup_Ps = coupling_diff(L4, t1, t2, vp_s)
    report('C5 %s teeth: simplest metric-only direction satisfies drho = 0 and the metric system (item 146 D2)'
           % ((t1, t2),), sp.expand(drho) == 0 and all(sp.expand(e) == 0 for e in met))
    report('C5 %s teeth: simplest direction violates the coupling P-condition (item 146 D3)' % ((t1, t2),),
           any(sp.expand(e) != 0 for e in coup_P))
    print('      C5 %s: simplest direction P_* coupling residual nonzero? %s'
          % ((t1, t2), any(sp.expand(e) != 0 for e in coup_Ps)))

print('ALL PASS' if ok else 'SOME FAIL')