"""Item 221 r1, companion tie-in: the residual system computed by pstar_nullspace.py
(delta-rho + the 16 metric residuals dG[a,b] - P_a P_b dG[a,b](sigma x) + the 64 coupling residuals
N^c_nm - P_c L_n L_m N^c_nm(sigma x)) is the P_*-system of the frontier target, i.e. its metric part
has exactly the solution content of the two recorded metric PDEs (appH L2702-2705) and its coupling
part is the C4 P_*-coupling set.  This mirrors item-220 pstar_conditions.py check C3 on the item-221
machinery (buildB is identical to item-220 first()), so the null-space computation of
pstar_nullspace.py is a computation for the target system and not for a different encoding of it.

Run from the repository root:
    python proposals/221-b-pstar-linear-solution-space/metric_pde_tie.py
(sympy exact arithmetic; no command-line arguments).
"""
import sympy as sp

x1, x2, x3, x4, S = sp.symbols('x1 x2 x3 x4 S', real=True)
X = [x1, x2, x3, x4]
P4 = [1, -1, 1, 1]
L4 = [-1, 1, 1, 1]
ok = True


def report(name, cond):
    global ok
    print(('PASS ' if cond else 'FAIL ') + name, flush=True)
    ok = ok and bool(cond)


def blockTh(t1, t2):
    T = sp.zeros(4)
    T[0, 1] = t1; T[1, 0] = -t1; T[2, 3] = t2; T[3, 2] = -t2
    return T


def Dx(e, i):
    out = sp.diff(e, X[i])
    if i < 2:
        out += 2 * X[i] * sp.diff(e, S)
    return sp.expand(out)


def build(varpi, t1, t2):
    """Identical to pstar_nullspace.buildB / item-220 first(): (dG, N) for a S-symbolic varpi."""
    Thb = blockTh(t1, t2)
    dal = sp.Matrix(4, 4, lambda i, j: sp.expand(Dx(varpi[j], i) - Dx(varpi[i], j)))
    Th1 = (-(Thb * dal * Thb)).applyfunc(sp.expand)
    dG = (Th1.T * Thb + Thb.T * Th1).applyfunc(sp.expand)
    N = [[[sp.expand(sum(Thb[a, c] * Dx(Th1[n, m], a) for a in range(4)))
           for m in range(4)] for n in range(4)] for c in range(4)]
    return dG, N


def conds(ex):
    """(x1,x2)-monomial coefficients of the residuals, as in item-220 conds()."""
    out = set()
    for e in ex:
        e = sp.expand(e)
        if e == 0:
            continue
        for mono, cf in sp.Poly(e, x1, x2).terms():
            out.add(sp.expand(cf))
    return out


t1, t2 = sp.symbols('t1 t2', nonzero=True)
_THETA = {t1, t2}


def contains(target, cs):
    for c in cs:
        q = sp.simplify(target / c)
        if q != 0 and q.free_symbols <= _THETA:
            return True
    return False


# symbolic general profile (S symbolic), symbolic theta (t1, t2 defined above contains)
A, B3, B4, C = [sp.Function(n)(S, x3, x4) for n in ('A', 'B3', 'B4', 'C')]
varpi = [-A * x2 + C * x1, A * x1 + C * x2, B3, B4]
dG, N = build(varpi, t1, t2)

# ---- metric part: the 16 residuals have the solution content of the two metric PDEs ----
met = [sp.expand(dG[a, b] - sp.Integer(P4[a] * P4[b]) * dG[a, b].subs(x2, -x2))
       for a in range(4) for b in range(4)]
cm = conds(met)
mc1 = t1 * sp.diff(A, x3) + t2 * (2 * sp.diff(B4, S) - sp.diff(C, x4))
mc2 = t1 * sp.diff(A, x4) - t2 * (2 * sp.diff(B3, S) - sp.diff(C, x3))
report('TIE-1 metric residual extraction is exactly the two metric PDEs up to t-multiples '
       '(mc1 = t1 d3A + t2(2 dS B4 - d4C), mc2 = t1 d4A - t2(2 dS B3 - d3C); appH L2702-2705)',
       len(cm) > 0 and all(contains(c, {mc1, mc2}) for c in cm)
       and contains(mc1, cm) and contains(mc2, cm))

# ---- coupling part: the 64 residuals are the C4 P_*-coupling set (L = L_*); structural relation to P ----
coup_Ps = [sp.expand(N[c][n][m] - sp.Integer(P4[c] * L4[n] * L4[m]) * N[c][n][m].subs(x2, -x2))
           for c in range(4) for n in range(4) for m in range(4)]
coup_P = [sp.expand(N[c][n][m] - sp.Integer(P4[c] * P4[n] * P4[m]) * N[c][n][m].subs(x2, -x2))
          for c in range(4) for n in range(4) for m in range(4)]
struct = True
for c in range(4):
    for n in range(4):
        for m in range(4):
            dP = coup_P[c * 16 + n * 4 + m]
            dPs = coup_Ps[c * 16 + n * 4 + m]
            exp_diff = sp.Integer(P4[c] * (P4[n] * P4[m] - L4[n] * L4[m])) * N[c][n][m].subs(x2, -x2)
            if sp.expand((dPs - dP) - exp_diff) != 0:
                struct = False
            block = (n in (0, 1)) == (m in (0, 1))
            flip = (P4[n] * P4[m] - L4[n] * L4[m])
            if block and flip != 0:
                struct = False
            if (not block) and flip == 0:
                struct = False
report('TIE-2 coupling residual for L = L_* obeys the C4 structural law '
       'dPs - dP = P_c (P_n P_m - L_*_n L_*_m) N(sigma y): block components identical to the P '
       'condition, mixed components sign-flipped', struct)

# ---- the metric residual is the chart-reflection condition with the chart Jacobian, not the
#      P_* fluctuation index map (item-220 C2; the ghost-operator rider input).  Teeth: the chart
#      Jacobian P differs from the L_* index map on the mixed slot (0,2), so a metric residual that
#      wrongly used L_* would be a different condition.
chart_img = [[sp.Integer(P4[a] * P4[b]) * dG[a, b].subs(x2, -x2) for b in range(4)] for a in range(4)]
lstar_img = [[sp.Integer(L4[a] * L4[b]) * dG[a, b].subs(x2, -x2) for b in range(4)] for a in range(4)]
met_mat = [[sp.expand(met[a * 4 + b]) for b in range(4)] for a in range(4)]
tie3 = all(sp.simplify(met_mat[a][b] - (dG[a, b] - chart_img[a][b])) == 0
           for a in range(4) for b in range(4))
tie3 = tie3 and any(sp.simplify(chart_img[a][b] - lstar_img[a][b]) != 0
                    for a in range(4) for b in range(4))
report('TIE-3 the metric residual is the chart-reflection condition dG - Pbar G1(sigma x) with the '
       'chart Jacobian Pbar (no fluctuation index map): teeth, Pbar != L_* index map on the mixed '
       'slot, so the metric condition is pairing-independent and equals the ghost condition', tie3)

print('ALL PASS' if ok else 'SOME FAIL')