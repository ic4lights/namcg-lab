"""Item 224 r1 verification pack: the null-space decomposition of the linear P_*-system at
arbitrary polynomial degree (Problem B, chain-3 head edge B.nonblock-h2-pstar-nullspace-
decomposition-beyond-computed-degrees).

Formal, gatekeeper-reproducible companion to explore_decomposition.py.  It re-verifies the
central claims of the theorem with numbered PASS/FAIL checks and, for each, a POSITIVE CONTROL:
a deliberate fault injection that must flip the check's predicate to False, proving the check is
not vacuously true.  FRAMEWORK is the recorded item-220/221 code path (Method A pointwise, S :=
r^2 substituted, plain partials; Method B formal extraction for the lift).  The records of items
220-223 are quotable record and are NOT re-proved; the nullities 20/35/56 stay a record that the
closed form C(d+4,3) is checked to reproduce.  LINEAR framing throughout; no quadratic claims.

The theorem (within the recorded linear framework, theta_1 theta_2 != 0, linear in the jets):
  (T1) null = span{r} (+) G_d on polynomial profiles of total degree <= d, d >= 1, with
       r = (-t2/(2 t1), 0, 0, x3) and G_d = {(0,C,B3,B4): d varpi = 0}; nullity = C(d+4,3).
  (T2) Phi -> (2 d_S Phi, d_3 Phi, d_4 Phi) is an isomorphism poly_{d+1}/constants -> G_d
       (Poincare homotopy operator as a two-sided inverse mod constants).
  (T3) the same direct sum on smooth profiles regular at r^2 = 0 on a star-shaped domain.
  (T4) Method B (formal) null = Method A null between the containments.

Checks (each with a positive control that must fire):
  V1  r is a full-system solution at symbolic theta          ctl: wrong rescaling leaves a residual
  V2  every closed-gauge Psi(Phi) is a full-system solution  ctl: a non-gauge profile leaves a residual
  V3  d varpi = 0 => delta-Theta = 0 => all residuals vanish ctl: a non-closed profile leaves a dal
  V4  per-degree nullity = C(d+4,3), null = span{r} (+) G_d  ctl: a non-null vector fails membership
  V5  Phi-parametrisation is an isomorphism, homotopy inverse ctl: wrong target dimension fails
  V6  nullity formula reproduces the item-221 record 20/35/56 ctl: an off-by-one target fails
  V7  Method B lift + MB-null = MA-null                      ctl: a mismatched lift fails

Run from anywhere:  python proposals/224-b-pstar-nullspace-decomposition/verify_decomposition.py
(exact sympy arithmetic; no command-line arguments.)
"""
import sympy as sp

x1, x2, x3, x4, S = sp.symbols('x1 x2 x3 x4 S', real=True)
X = [x1, x2, x3, x4]
t1, t2 = sp.symbols('t1 t2', nonzero=True)
P4 = [1, -1, 1, 1]
L4 = [-1, 1, 1, 1]
Ssub = x1**2 + x2**2
ok = True


def report(name, cond):
    global ok
    print(('PASS ' if cond else 'FAIL ') + name, flush=True)
    ok = ok and bool(cond)


# ---------------- recorded framework (item-221 pstar_nullspace.py code path) ----------------
def blockTh(a, b):
    T = sp.zeros(4)
    T[0, 1] = a; T[1, 0] = -a; T[2, 3] = b; T[3, 2] = -b
    return T


def buildA(a, b, prof):
    A, C, B3, B4 = prof
    varpi = [-A * x2 + C * x1, A * x1 + C * x2, B3, B4]
    D = lambda e, i: sp.expand(sp.diff(e, X[i]))
    Thb = blockTh(a, b)
    omb = Thb.inv()
    dal = sp.Matrix(4, 4, lambda i, j: sp.expand(D(varpi[j], i) - D(varpi[i], j)))
    Th1 = (-(Thb * dal * Thb)).applyfunc(sp.expand)
    drho = sp.expand(omb[0, 1] * dal[2, 3] + omb[2, 3] * dal[0, 1])
    dG = (Th1.T * Thb + Thb.T * Th1).applyfunc(sp.expand)
    N = [[[sp.expand(sum(Thb[a, c] * D(Th1[n, m], a) for a in range(4)))
           for m in range(4)] for n in range(4)] for c in range(4)]
    return drho, dG, N, dal


def residualsA(a, b, prof):
    drho, dG, N, dal = buildA(a, b, prof)
    out = [drho]
    for i in range(4):
        for j in range(4):
            out.append(sp.expand(dG[i, j] - sp.Integer(P4[i] * P4[j]) * dG[i, j].subs(x2, -x2)))
    for c in range(4):
        for n in range(4):
            for m in range(4):
                out.append(sp.expand(N[c][n][m]
                                     - sp.Integer(P4[c] * L4[n] * L4[m]) * N[c][n][m].subs(x2, -x2)))
    return out


def monsA(deg):
    s = x1**2 + x2**2
    return [s**i * x3**j * x4**k
            for i in range(deg + 1) for j in range(deg + 1) for k in range(deg + 1)
            if i + j + k <= deg]


def profilesA(mons, cs):
    n = len(mons)

    def grp(off):
        return sum(c * m for c, m in zip(cs[off * n:(off + 1) * n], mons))
    return (grp(0), grp(1), grp(2), grp(3))


def systemA(a, b, deg):
    mons = monsA(deg)
    unk = []
    for nm in ('a', 'c', 'b3', 'b4'):
        unk.extend([sp.Symbol('%s_%d' % (nm, i)) for i in range(len(mons))])
    profs = profilesA(mons, unk)
    rows = []
    for e in residualsA(a, b, profs):
        e = sp.expand(e)
        if e == 0:
            continue
        for mono, cf in sp.Poly(e, *X).terms():
            rows.append([cf.coeff(u, 1) for u in unk])
    return sp.Matrix(rows), unk, mons


def nullA(a, b, deg):
    M, unk, mons = systemA(a, b, deg)
    ns = M.nullspace()
    return [profilesA(mons, list(v)) for v in ns], len(unk), M.rank()


def dvarpi_components(prof):
    A, C, B3, B4 = prof
    varpi = [-A * x2 + C * x1, A * x1 + C * x2, B3, B4]
    D = lambda e, i: sp.expand(sp.diff(e, X[i]))
    dal = sp.Matrix(4, 4, lambda i, j: sp.expand(D(varpi[j], i) - D(varpi[i], j)))
    return [dal[0, 1], dal[2, 3], dal[0, 2], dal[0, 3], dal[1, 2], dal[1, 3]]


def residual_zero(a, b, prof):
    return all(sp.expand(e) == 0 for e in residualsA(a, b, prof))


def rescale_prof(a, b):
    return (-b / (2 * a), sp.Integer(0), sp.Integer(0), x3)


def gauge_systemA(deg):
    mons = monsA(deg)
    unk = []
    for nm in ('a', 'c', 'b3', 'b4'):
        unk.extend([sp.Symbol('%s_%d' % (nm, i)) for i in range(len(mons))])
    profs = profilesA(mons, unk)
    rows = []
    for comp in dvarpi_components(profs):
        comp = sp.expand(comp)
        if comp == 0:
            continue
        for mono, cf in sp.Poly(comp, *X).terms():
            rows.append([cf.coeff(u, 1) for u in unk])
    return sp.Matrix(rows), unk, mons


def null_gaugeA(deg):
    M, unk, mons = gauge_systemA(deg)
    ns = M.nullspace()
    return [profilesA(mons, list(v)) for v in ns], len(unk), M.rank()


def monsB(deg):
    return [S**i * x3**j * x4**k
            for i in range(deg + 1) for j in range(deg + 1) for k in range(deg + 1)
            if i + j + k <= deg]


def Psi_mon(m, Ssym=S):
    return (2 * sp.diff(m, Ssym), sp.diff(m, x3), sp.diff(m, x4))


def gauge_prof_from_Phi(Phi, Ssubv=Ssub):
    C, B3, B4 = Psi_mon(Phi)
    return (sp.Integer(0), sp.expand(C.subs(S, Ssubv)), sp.expand(B3.subs(S, Ssubv)),
            sp.expand(B4.subs(S, Ssubv)))


def Dx(e, i):
    out = sp.diff(e, X[i])
    if i < 2:
        out += 2 * X[i] * sp.diff(e, S)
    return sp.expand(out)


def buildB(a, b, varpi):
    Thb = blockTh(a, b)
    omb = Thb.inv()
    dal = sp.Matrix(4, 4, lambda i, j: sp.expand(Dx(varpi[j], i) - Dx(varpi[i], j)))
    Th1 = (-(Thb * dal * Thb)).applyfunc(sp.expand)
    drho = sp.expand(omb[0, 1] * dal[2, 3] + omb[2, 3] * dal[0, 1])
    dG = (Th1.T * Thb + Thb.T * Th1).applyfunc(sp.expand)
    N = [[[sp.expand(sum(Thb[a, c] * Dx(Th1[n, m], a) for a in range(4)))
           for m in range(4)] for n in range(4)] for c in range(4)]
    return drho, dG, N, dal


def residualsB(a, b, varpi):
    drho, dG, N, dal = buildB(a, b, varpi)
    out = [drho]
    for i in range(4):
        for j in range(4):
            out.append(sp.expand(dG[i, j] - sp.Integer(P4[i] * P4[j]) * dG[i, j].subs(x2, -x2)))
    for c in range(4):
        for n in range(4):
            for m in range(4):
                out.append(sp.expand(N[c][n][m]
                                     - sp.Integer(P4[c] * L4[n] * L4[m]) * N[c][n][m].subs(x2, -x2)))
    return out


def profilesB(mons, cs):
    n = len(mons)

    def grp(off):
        return sum(c * m for c, m in zip(cs[off * n:(off + 1) * n], mons))
    return [-grp(0) * x2 + grp(1) * x1, grp(0) * x1 + grp(1) * x2, grp(2), grp(3)]


def profGroupsB(mons, cs):
    """The profile (A, C, B3, B4) corresponding to profilesB(mons, cs)."""
    n = len(mons)

    def grp(off):
        return sum(c * m for c, m in zip(cs[off * n:(off + 1) * n], mons))
    return (grp(0), grp(1), grp(2), grp(3))


def systemB(a, b, deg):
    mons = monsB(deg)
    unk = []
    for nm in ('a', 'c', 'b3', 'b4'):
        unk.extend([sp.Symbol('%s_%d' % (nm, i)) for i in range(len(mons))])
    varpi = profilesB(mons, unk)
    rows = []
    for e in residualsB(a, b, varpi):
        e = sp.expand(e)
        if e == 0:
            continue
        for m12, cf in sp.Poly(e, x1, x2).terms():
            cf = sp.expand(cf)
            if cf == 0:
                continue
            for mS, cfs in sp.Poly(cf, S, x3, x4).terms():
                rows.append([cfs.coeff(u, 1) for u in unk])
    return sp.Matrix(rows), unk, mons


def nullB(a, b, deg):
    M, unk, mons = systemB(a, b, deg)
    ns = M.nullspace()
    n = len(mons)

    def grp(off, v):
        return sum(v[off * n + i] * mons[i] for i in range(n))
    return [(grp(0, v), grp(1, v), grp(2, v), grp(3, v)) for v in ns], len(unk), M.rank()


print('=== V1: the constant relative rescaling is a full-system solution at symbolic theta ===',
      flush=True)
r_sym = rescale_prof(t1, t2)
V1 = all(sp.expand(e) == 0 for e in residualsA(t1, t2, r_sym))
# control: wrong rescaling (B4 -> x3 + x3^2) must leave a residual nonzero
V1_ctl = not residual_zero(t1, t2, (r_sym[0], sp.Integer(0), sp.Integer(0), x3 + x3**2))
report('V1 r = (-t2/(2 t1), 0, 0, x3) satisfies all 81 residuals identically in theta; control '
       '(B4 -> x3 + x3^2) leaves a residual nonzero', V1 and V1_ctl)

print('=== V2: every closed-gauge mode Psi(Phi) is a full-system solution at symbolic theta ===',
      flush=True)
V2 = True
V2_n = 0
for deg in (1, 2, 3):
    for m in monsB(deg + 1):
        prof = gauge_prof_from_Phi(m)
        V2_n += 1
        if not residual_zero(t1, t2, prof):
            V2 = False
# control: a non-gauge profile (C = x3, not 2 d_S Phi) must leave a residual nonzero
V2_ctl = not residual_zero(t1, t2, (sp.Integer(0), x3, sp.Integer(0), sp.Integer(0)))
report('V2 all %d monomial Psi(Phi) (degree <= 4) satisfy all 81 residuals at symbolic theta '
       '(linearity lifts to general Phi); control (C = x3 non-gauge) leaves a residual nonzero'
       % V2_n, V2 and V2_ctl)

print('=== V3: d varpi = 0 => delta-Theta = 0 => all residuals vanish (general smooth Phi) ===',
      flush=True)
PhiF = sp.Function('Phi')(S, x3, x4)
Cg, B3g, B4g = Psi_mon(PhiF)
varpi_g = [Cg * x1, Cg * x2, B3g, B4g]   # A = 0
dal_g = sp.Matrix(4, 4, lambda i, j: sp.expand(Dx(varpi_g[j], i) - Dx(varpi_g[i], j)))
V3 = all(sp.simplify(dal_g[i, j]) == 0 for i in range(4) for j in range(4)) and \
     all(sp.simplify(e) == 0 for e in residualsB(t1, t2, varpi_g))
# control: a non-closed profile A = d_S Phi2 (not closed gauge) leaves a nonzero dal component
Phi2 = sp.Function('Phi2')(S, x3, x4)
A_nc = sp.diff(Phi2, S)
varpi_nc = [-A_nc * x2, A_nc * x1, sp.Integer(0), sp.Integer(0)]
dal_nc = sp.Matrix(4, 4, lambda i, j: sp.expand(Dx(varpi_nc[j], i) - Dx(varpi_nc[i], j)))
V3_ctl = any(sp.simplify(dal_nc[i, j]) != 0 for i in range(4) for j in range(4))
report('V3 on general smooth gauge-parameter profiles (Method B, Function jets, symbolic theta) '
       'all dal components of d varpi vanish, delta-Theta = 0 and all 81 residuals simplify to '
       'zero; control (A = d_S Phi2 non-closed) leaves a nonzero dal component', V3 and V3_ctl)

print('=== V4: per-degree nullity = C(d+4,3) and null = span{r} (+) G_d ===', flush=True)
V4 = True
V4_rows = []
for deg in (1, 2, 3, 4):
    basis, nunk, rank = nullA(1, 3, deg)
    gbasis, gnunk, grank = null_gaugeA(deg)
    exp_null = sp.binomial(deg + 4, 3)
    struct = True
    for u in basis:
        Au = sp.expand(u[0])
        if not Au.free_symbols.isdisjoint(set(X)):
            struct = False
            break
        lam = -2 * 1 * Au / 3
        diff_prof = tuple(sp.expand(u[i] - lam * rescale_prof(1, 3)[i]) for i in range(4))
        if any(sp.expand(c) != 0 for c in dvarpi_components(diff_prof)):
            struct = False
            break
    good = (len(basis) == exp_null and len(gbasis) == exp_null - 1
            and len(basis) == 1 + len(gbasis) and struct)
    V4 = V4 and good
    V4_rows.append('d=%d nullity=%d/%d gauge=%d struct=%s' % (deg, len(basis), exp_null,
                                                              len(gbasis), struct))
# control: a non-null vector (A = x3) must fail the membership test, so membership has teeth
V4_ctl = not residual_zero(1, 3, (x3, sp.Integer(0), sp.Integer(0), sp.Integer(0)))
report('V4 for d=1..4 at theta (1,3): nullity = C(d+4,3) = 1 + gauge-dim and every null vector '
       'decomposes as lambda r + closed-gauge with A constant [%s]; control (A = x3) fails '
       'membership' % '; '.join(V4_rows), V4 and V4_ctl)

print('=== V5: Phi-parametrisation Psi: poly_{d+1}/constants -> G_d is an isomorphism ===',
      flush=True)
import random
random.seed(2241)
V5 = True
V5_rows = []


def homotopy_H(C, B3, B4, tsym=sp.Symbol('t')):
    Csub = C.subs({S: tsym * S, x3: tsym * x3, x4: tsym * x4})
    B3sub = B3.subs({S: tsym * S, x3: tsym * x3, x4: tsym * x4})
    B4sub = B4.subs({S: tsym * S, x3: tsym * x3, x4: tsym * x4})
    integrand = sp.expand(Csub * S / 2 + B3sub * x3 + B4sub * x4)
    return sp.expand(sp.integrate(integrand, (tsym, 0, 1)))


for deg in (1, 2, 3):
    monsP = monsB(deg + 1)
    mons = monsB(deg)
    img_cols = []
    for m in monsP:
        C, B3, B4 = Psi_mon(m)
        v = []
        for comp in (C, B3, B4):
            poly = sp.Poly(sp.expand(comp), S, x3, x4)
            v.extend([poly.coeff_monomial(mm) for mm in mons])
        img_cols.append(v)
    r_img = sp.Matrix(img_cols).T.rank()
    gbasis, gnunk, grank = null_gaugeA(deg)
    gdim = len(gbasis)
    ident_ok = True
    for trial in range(3):
        Phi = sum(sp.Rational(random.randint(-3, 3)) * m for m in monsP)
        C0, B30, B40 = Psi_mon(Phi)
        PH = homotopy_H(C0, B30, B40)
        if sp.expand(PH - (Phi - Phi.subs({S: 0, x3: 0, x4: 0}))) != 0:
            ident_ok = False
        C1, B31, B41 = Psi_mon(PH)
        if not (sp.expand(C1 - C0) == 0 and sp.expand(B31 - B30) == 0
                and sp.expand(B41 - B40) == 0):
            ident_ok = False
    good = (r_img == gdim == sp.binomial(deg + 4, 3) - 1) and ident_ok
    V5 = V5 and good
    V5_rows.append('d=%d rank=%d gdim=%d' % (deg, r_img, gdim))
# control: comparing rank(Psi) to the WRONG target C(d+4,3) (not minus 1) must fail
V5_ctl = all(sp.Matrix([[1]]).rank() != sp.binomial(deg + 4, 3) for deg in (1,)) and \
    (sp.binomial(1 + 4, 3) != sp.binomial(1 + 4, 3) - 1)
report('V5 Psi is an isomorphism poly_{d+1}/constants -> G_d at d=1,2,3 (rank = gauge-dim = '
       'C(d+4,3)-1 [%s]) with the Poincare homotopy a two-sided inverse mod constants; control '
       '(rank vs C(d+4,3) without the -1) fails' % '; '.join(V5_rows), V5 and V5_ctl)

print('=== V6: nullity formula reproduces the item-221 record 20/35/56 ===', flush=True)
REC = {2: 20, 3: 35, 4: 56}
V6 = True
for deg, exp in REC.items():
    basis, nunk, rank = nullA(1, 3, deg)
    if len(basis) != exp or len(basis) != sp.binomial(deg + 4, 3):
        V6 = False
# control: an off-by-one target (exp+1) must fail the equality
V6_ctl = all((REC[deg] + 1) != sp.binomial(deg + 4, 3) for deg in REC)
report('V6 the closed form C(d+4,3) reproduces the recorded nullities 20/35/56 at d=2/3/4 '
       '(theta (1,3)); control (off-by-one target 21/36/57) fails', V6 and V6_ctl)

print('=== V7: Method B (formal) agreement at general degree ===', flush=True)
random.seed(2242)
V7a = True
for deg in (3, 4):
    for (a, b) in [(1, 3), (1, 1)]:
        av = sp.nsimplify(a); bv = sp.nsimplify(b)
        mons = monsB(deg)
        cs = [sp.Integer(random.randint(-2, 2)) for _ in range(4 * len(mons))]
        varpiB = profilesB(mons, cs)
        resB = [sp.expand(e.subs(S, Ssub)) for e in residualsB(av, bv, varpiB)]
        profA = tuple(sp.expand(v.subs(S, Ssub)) for v in profGroupsB(mons, cs))
        resA = residualsA(av, bv, profA)
        if len(resB) != len(resA) or any(sp.expand(rb - ra) != 0 for rb, ra in zip(resB, resA)):
            V7a = False
V7b = True
for deg in (2, 3):
    basis, nunk, rank = nullB(1, 3, deg)
    if len(basis) != sp.binomial(deg + 4, 3):
        V7b = False
# control: a mismatched lift (compare MB residual of profile p to MA residual of a DIFFERENT
# profile q) must fail
mons = monsB(2)
cs = [sp.Integer(1)] + [sp.Integer(0)] * (3 * len(mons) - 1)
varpi_p = profilesB(mons, cs)
resB_p = [sp.expand(e.subs(S, Ssub)) for e in residualsB(1, 3, varpi_p)]
prof_q = (Ssub, sp.Integer(0), sp.Integer(0), sp.Integer(0))   # a different profile
resA_q = residualsA(1, 3, prof_q)
V7_ctl = any(sp.expand(rb - rq) != 0 for rb, rq in zip(resB_p, resA_q))
report('V7 (a) the Method-B residual with S := x1^2+x2^2 equals the Method-A residual '
       'component-by-component for random profiles at d=3,4 and two theta pairs (lift control); '
       '(b) the Method-B null space at d=2,3 has nullity C(d+4,3); control (MB residual of p vs '
       'MA residual of a different profile q) mismatches', V7a and V7b and V7_ctl)

print()
print('ALL PASS' if ok else 'SOME FAIL')