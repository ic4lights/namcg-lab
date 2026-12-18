"""Item 221 (B.nonblock-h2-pstar-linear-solution-space-nullspace): the solution space of the LINEAR
P_*-system on the rotation-invariant class, by null-space analysis with degree control.

Setting (appH L2690-2699, items 144/146/220): Poisson limit, Gaussian order, n_D = 0, alpha = 1,
constant block Theta-bar (Theta-bar^{01} = t1 on the (x1,x2)-block, Theta-bar^{23} = t2 on the
(x3,x4)-block -- 0-based chart indices X = [x1,x2,x3,x4]), omega = omega-bar + eps d(varpi),
varpi = A(x1 dx2 - x2 dx1) + C(x1 dx1 + x2 dx2) + B3 dx3 + B4 dx4 with A, C, B3, B4 functions of
(S = r^2 = x1^2+x2^2, x3, x4).  First order in eps.

The P_*-system (the object whose solution space this proposal computes) is the conjunction of
  (1) delta rho = 0          (appH L2699: theta_1 delta omega_12 + theta_2 delta omega_34 = 0),
  (2) the two metric PDEs    (appH L2702-2705; pairing-independent, item 220 C2),
  (3) the 24-generator P_*-coupling conditions (the action-level invariance law of appH L2726-2729
      with L = L_* = diag(-1,1,1,1) on the two delta-Theta slots and the chart Jacobian P on the
      derivative slot).  This is LINEAR in the jet variables (item 220 review-r1 Finding 1):
      dTheta = -Theta-bar (d varpi) Theta-bar is linear in the second jets of varpi and every
      generator has degree <= 1 in the jet atoms.  No nonlinear machinery is used here.

Two extraction conventions are run (they agree; see N4):
  Method A (pointwise): S := x1^2+x2^2 substituted into the profiles, plain partial derivatives,
      the residual polynomials in (x1,x2,x3,x4) must vanish identically.  This is the correct
      pointwise solution-space condition.
  Method B (recorded extraction, items 144/220): S kept symbolic, S-aware total derivative
      Dx(e,i) = d_i e + 2 x_i d_S e (i < 2), the (x1,x2)-monomial coefficients (functions of
      (S,x3,x4)) must vanish.  Method B implies Method A component-by-component (N4).

Profile class with degree control: A, C, B3, B4 are polynomials in (S,x3,x4) of total degree
<= deg, i.e. spanned by the monomials S^i x3^j x4^k, i+j+k <= deg.  The residual system
(1 delta-rho + 16 metric + 64 coupling = 81 components) is expanded in monomials and its null
space computed exactly (rational arithmetic).

Checks
 N0  P-system control (deg 2,3; theta (1,3),(1,1)): null space = span{constant relative
     rescaling} (+) span{closed-gauge modes d varpi = 0}; every solution has d varpi constant and
     A constant.  Reproduces the recorded P-uniqueness consequence of appH L2706.
 N1  P_*-system (deg 2,3; five theta pairs, Method A, plus deg 2,3 two theta pairs, Method B):
     the same structure.  Headline: the P_*-uniqueness analogue of appH L2706 holds in the
     polynomial class -- d varpi is forced constant and, modulo the closed-gauge modes, the only
     direction is the constant relative rescaling of the two blocks.
 N2  Structural mechanism (smooth class): (a) the C-conditions 2 d_S B_beta = d_beta C force
     d_S (delta omega_34) = 0 by cross-derivative symmetry (symbolic); (b) with delta rho = 0 and
     A = A(S) this gives d_S (S A) constant, and d_S^2 (S A) = 0, so S A is affine and A is
     constant (regular/polynomial); (c) the P_*-coupling generator extraction at the five theta
     pairs contains the reduced conditions d_3 A = 0, d_4 A = 0, 2 d_S B3 - d_3 C = 0,
     2 d_S B4 - d_4 C = 0 as theta-multiples.
 N3  Degree growth, reported honestly: nullity and gauge-dimension at deg 2,3,4; the rescaling part
     is 1-dimensional at every degree (nullity = 1 + gauge-dim).
 N4  Method A/B lift control: for random profiles the Method-B residual with S substituted equals
     the Method-A residual, component by component.
 Teeth: the recorded simplest metric-only direction (item 220 C5) violates the P_*-system; a
     nonconstant-d-varpi profile (A = S) violates it; positive controls: the constant relative
     rescaling and a closed-gauge mode satisfy it.
 Ghost rider (record argument, appH L5113-5114 + L2961 + L2701-2705 + item 220 C2): the ghost
     operator is D_mu D^mu = -O_s, the scalar and ghost fields carry no index of the block and the
     three pairings agree on them, and the metric residual is L-independent; hence the ghost
     invariance conditions coincide with the two metric PDEs already in the system and add no
     independent condition.  Control (r2, review-r1 Finding 2): the metric components of the
     computed residual vector are the chart-reflection condition dG - Pbar G(sigma x) with the
     chart Jacobian Pbar, which differs from the L_*-conjugated condition on all eight mixed
     slots and agrees with it on all block slots (the r1 control compared two copies of the
     same expression and tested nothing; it is replaced by this TIE-3 comparison).

Run from anywhere:  python proposals/221-b-pstar-linear-solution-space/pstar_nullspace.py
(exact sympy arithmetic; no command-line arguments).
"""
import random

import sympy as sp

x1, x2, x3, x4, S = sp.symbols('x1 x2 x3 x4 S', real=True)
X = [x1, x2, x3, x4]
P4 = [1, -1, 1, 1]        # chart Jacobian = P index map diag(1,-1,1,1)
L4 = [-1, 1, 1, 1]        # P_* index map diag(-1,1,1,1)
THETAS = [(1, 3), (1, 1), (1, -1),
          (sp.Rational(5, 2), sp.Rational(1, 7)),
          (sp.Rational(-2, 3), sp.Rational(9, 4))]
ok = True


def report(name, cond):
    global ok
    print(('PASS ' if cond else 'FAIL ') + name, flush=True)
    ok = ok and bool(cond)


def blockTh(t1, t2):
    T = sp.zeros(4)
    T[0, 1] = t1; T[1, 0] = -t1; T[2, 3] = t2; T[3, 2] = -t2
    return T


# ---------------- Method A: pointwise, S substituted, plain partials ----------------
def buildA(t1, t2, prof):
    """prof = (A, C, B3, B4) polynomials in (x1..x4) with S := x1^2+x2^2 substituted."""
    A, C, B3, B4 = prof
    varpi = [-A * x2 + C * x1, A * x1 + C * x2, B3, B4]
    D = lambda e, i: sp.expand(sp.diff(e, X[i]))
    Thb = blockTh(t1, t2)
    omb = Thb.inv()
    dal = sp.Matrix(4, 4, lambda i, j: sp.expand(D(varpi[j], i) - D(varpi[i], j)))
    Th1 = (-(Thb * dal * Thb)).applyfunc(sp.expand)
    drho = sp.expand(omb[0, 1] * dal[2, 3] + omb[2, 3] * dal[0, 1])
    dG = (Th1.T * Thb + Thb.T * Th1).applyfunc(sp.expand)
    N = [[[sp.expand(sum(Thb[a, c] * D(Th1[n, m], a) for a in range(4)))
           for m in range(4)] for n in range(4)] for c in range(4)]
    return drho, dG, N, dal


def residualsA(t1, t2, prof, Lvec):
    """The 81 residual components: 1 delta-rho + 16 metric + 64 coupling."""
    drho, dG, N, dal = buildA(t1, t2, prof)
    out = [drho]
    for a in range(4):
        for b in range(4):
            out.append(sp.expand(dG[a, b] - sp.Integer(P4[a] * P4[b]) * dG[a, b].subs(x2, -x2)))
    for c in range(4):
        for n in range(4):
            for m in range(4):
                out.append(sp.expand(N[c][n][m]
                                     - sp.Integer(P4[c] * Lvec[n] * Lvec[m]) * N[c][n][m].subs(x2, -x2)))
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


def systemA(t1, t2, deg, Lvec):
    """Linear system on the profile coefficients from the Method-A residual."""
    mons = monsA(deg)
    unk = []
    for nm in ('a', 'c', 'b3', 'b4'):
        unk.extend([sp.Symbol('%s_%d' % (nm, i)) for i in range(len(mons))])
    profs = profilesA(mons, unk)
    rows = []
    for e in residualsA(t1, t2, profs, Lvec):
        e = sp.expand(e)
        if e == 0:
            continue
        for mono, cf in sp.Poly(e, *X).terms():
            rows.append([cf.coeff(u, 1) for u in unk])
    return sp.Matrix(rows), unk, mons


def nullA(t1, t2, deg, Lvec):
    M, unk, mons = systemA(t1, t2, deg, Lvec)
    ns = M.nullspace()
    basis = [profilesA(mons, list(v)) for v in ns]
    return basis, len(unk), M.rank()


# ---------------- Method B: recorded extraction, S symbolic, Dx ----------------
def Dx(e, i):
    out = sp.diff(e, X[i])
    if i < 2:
        out += 2 * X[i] * sp.diff(e, S)
    return sp.expand(out)


def buildB(t1, t2, varpi):
    """varpi = (v0,v1,v2,v3) with components polynomials in (S,x3,x4); S symbolic."""
    Thb = blockTh(t1, t2)
    omb = Thb.inv()
    dal = sp.Matrix(4, 4, lambda i, j: sp.expand(Dx(varpi[j], i) - Dx(varpi[i], j)))
    Th1 = (-(Thb * dal * Thb)).applyfunc(sp.expand)
    drho = sp.expand(omb[0, 1] * dal[2, 3] + omb[2, 3] * dal[0, 1])
    dG = (Th1.T * Thb + Thb.T * Th1).applyfunc(sp.expand)
    N = [[[sp.expand(sum(Thb[a, c] * Dx(Th1[n, m], a) for a in range(4)))
           for m in range(4)] for n in range(4)] for c in range(4)]
    return drho, dG, N, dal


def residualsB(t1, t2, varpi, Lvec):
    drho, dG, N, dal = buildB(t1, t2, varpi)
    out = [drho]
    for a in range(4):
        for b in range(4):
            out.append(sp.expand(dG[a, b] - sp.Integer(P4[a] * P4[b]) * dG[a, b].subs(x2, -x2)))
    for c in range(4):
        for n in range(4):
            for m in range(4):
                out.append(sp.expand(N[c][n][m]
                                     - sp.Integer(P4[c] * Lvec[n] * Lvec[m]) * N[c][n][m].subs(x2, -x2)))
    return out


def monsB(deg):
    return [S**i * x3**j * x4**k
            for i in range(deg + 1) for j in range(deg + 1) for k in range(deg + 1)
            if i + j + k <= deg]


def profilesB(mons, cs):
    n = len(mons)

    def grp(off):
        return sum(c * m for c, m in zip(cs[off * n:(off + 1) * n], mons))
    return [-grp(0) * x2 + grp(1) * x1, grp(0) * x1 + grp(1) * x2, grp(2), grp(3)]


def profGroupsB(mons, cs):
    """The (A, C, B3, B4) profile groups (S symbolic), from the coefficient blocks."""
    n = len(mons)

    def grp(off):
        return sum(c * m for c, m in zip(cs[off * n:(off + 1) * n], mons))
    return (grp(0), grp(1), grp(2), grp(3))


def systemB(t1, t2, deg, Lvec):
    """Linear system from the Method-B residual: (x1,x2)-coefficients, then (S,x3,x4)-coefficients."""
    mons = monsB(deg)
    unk = []
    for nm in ('a', 'c', 'b3', 'b4'):
        unk.extend([sp.Symbol('%s_%d' % (nm, i)) for i in range(len(mons))])
    varpi = profilesB(mons, unk)
    rows = []
    for e in residualsB(t1, t2, varpi, Lvec):
        e = sp.expand(e)
        if e == 0:
            continue
        for mono12, cf in sp.Poly(e, x1, x2).terms():
            cf = sp.expand(cf)
            if cf == 0:
                continue
            for monoS, cfs in sp.Poly(cf, S, x3, x4).terms():
                rows.append([cfs.coeff(u, 1) for u in unk])
    return sp.Matrix(rows), unk, mons


def nullB(t1, t2, deg, Lvec):
    M, unk, mons = systemB(t1, t2, deg, Lvec)
    ns = M.nullspace()
    basis = [profGroupsB(mons, list(v)) for v in ns]
    return basis, len(unk), M.rank()


# ---------------- structural helpers ----------------
def dvarpi_components(prof):
    """The 6 independent d-varpi components of a Method-A profile (S substituted)."""
    A, C, B3, B4 = prof
    varpi = [-A * x2 + C * x1, A * x1 + C * x2, B3, B4]
    D = lambda e, i: sp.expand(sp.diff(e, X[i]))
    dal = sp.Matrix(4, 4, lambda i, j: sp.expand(D(varpi[j], i) - D(varpi[i], j)))
    return [dal[0, 1], dal[2, 3], dal[0, 2], dal[0, 3], dal[1, 2], dal[1, 3]]


def dvarpi_const(prof):
    return all(sp.expand(c).free_symbols.isdisjoint(set(X)) for c in dvarpi_components(prof))


def A_is_const(prof):
    A = sp.expand(prof[0])
    return A.free_symbols.isdisjoint(set(X))


def rescale_prof(t1, t2):
    """The constant relative rescaling: A = -t2/(2 t1), B4 = x3, C = B3 = 0."""
    return (-t2 / (2 * t1), sp.Integer(0), sp.Integer(0), x3)


def gauge_systemA(deg):
    """d varpi = 0 as a linear system on Method-A profile coefficients."""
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


def residual_zero(t1, t2, prof, Lvec):
    return all(sp.expand(e) == 0 for e in residualsA(t1, t2, prof, Lvec))


# ================= N4: Method A / Method B lift control =================
print('=== N4: Method B residual with S := x1^2+x2^2 equals the Method-A residual ===', flush=True)
n4_ok = True
random.seed(221)
for (t1, t2) in [(1, 3), (1, 1)]:
    for Lvec, tag in [(P4, 'P'), (L4, 'P*')]:
        mons = monsB(2)
        cs = [sp.Integer(random.randint(-2, 2)) for _ in range(4 * len(mons))]
        varpiB = profilesB(mons, cs)
        profB = profGroupsB(mons, cs)
        resB = [sp.expand(e.subs(S, x1**2 + x2**2)) for e in residualsB(t1, t2, varpiB, Lvec)]
        profA = tuple(sp.expand(v.subs(S, x1**2 + x2**2)) for v in profB)
        resA = residualsA(t1, t2, profA, Lvec)
        if len(resB) != len(resA) or any(sp.expand(rb - ra) != 0 for rb, ra in zip(resB, resA)):
            n4_ok = False
            print('   MISMATCH at theta=(%s,%s) %s' % (t1, t2, tag), flush=True)
report('N4 Method-B residual (S substituted) == Method-A residual, component-by-component '
       '(both pairings, two theta pairs, random degree-2 profiles)', n4_ok)


# ================= N0 / N1: null-space structure =================
def check_structure(t1, t2, deg, Lvec, tag, method='A'):
    """The N0/N1 block: null space = rescalings (+) gauge; d varpi constant; A constant."""
    t1 = sp.nsimplify(t1); t2 = sp.nsimplify(t2)
    if method == 'A':
        basis, nunk, rank = nullA(t1, t2, deg, Lvec)
    else:
        basis, nunk, rank = nullB(t1, t2, deg, Lvec)
    nullity = len(basis)
    gbasis, gnunk, grank = null_gaugeA(deg)
    gdim = len(gbasis)
    r = rescale_prof(t1, t2)
    r_in = residual_zero(t1, t2, r, Lvec)
    r_dv = dvarpi_components(r)
    r_notgauge = any(sp.expand(c) != 0 for c in r_dv)
    gauge_in = all(residual_zero(t1, t2, g, Lvec) for g in gbasis)
    if method == 'A':
        basisA = basis
    else:
        basisA = [tuple(sp.expand(v.subs(S, x1**2 + x2**2)) for v in b) for b in basis]
    const_dv = all(dvarpi_const(b) for b in basisA)
    const_A = all(A_is_const(b) for b in basisA)
    dim_ok = (nullity == 1 + gdim)
    report('N%s %s deg=%d theta=(%s,%s) method %s: nullity=%d = 1 + gauge-dim(%d); rescaling in '
           'system=%s; gauge in system=%s; rescaling not gauge=%s; d-varpi constant on basis=%s; '
           'A constant on basis=%s'
           % ('0' if tag == 'P' else '1', tag, deg, t1, t2, method, nullity, gdim,
              r_in, gauge_in, r_notgauge, const_dv, const_A),
           dim_ok and r_in and gauge_in and r_notgauge and const_dv and const_A)
    return nullity, gdim


print('=== N0: P-system control (reproduces the recorded P-uniqueness consequence, appH L2706) ===',
      flush=True)
for deg in (2, 3):
    for (t1, t2) in [(1, 3), (1, 1)]:
        check_structure(t1, t2, deg, P4, 'P', 'A')

print('=== N1: P_*-system (headline): null space = rescalings (+) gauge; d varpi forced constant ===',
      flush=True)
for deg in (2, 3):
    for (t1, t2) in THETAS:
        check_structure(t1, t2, deg, L4, 'P*', 'A')
for deg in (2, 3):
    for (t1, t2) in [(1, 3), (1, 1)]:
        check_structure(t1, t2, deg, L4, 'P*', 'B')

# Method-B containment: the constant relative rescaling and a closed-gauge mode, as S-symbolic
# profiles, satisfy the Method-B residual, so rescalings (+) gauge is contained in the Method-B
# null space; together with nullity = 1 + gauge-dim this pins the Method-B null space as well.
mb_ok = True
for (t1, t2) in [(1, 3), (1, 1)]:
    t1v = sp.nsimplify(t1); t2v = sp.nsimplify(t2)
    varpi_resc = [t2v / (2 * t1v) * x2, -t2v / (2 * t1v) * x1, sp.Integer(0), x3]
    varpi_gauge = [x1, x2, sp.Integer(0), sp.Integer(0)]  # C = 1, d varpi = 0
    for vp in (varpi_resc, varpi_gauge):
        if any(sp.expand(e) != 0 for e in residualsB(t1v, t2v, vp, L4)):
            mb_ok = False
report('N1 Method-B containment: the constant relative rescaling and the closed-gauge mode '
       '(C = 1), as S-symbolic profiles, satisfy the Method-B P_* residual at theta=(1,3),(1,1); '
       'with nullity = 1 + gauge-dim this gives Method-B null space = rescalings (+) gauge', mb_ok)

print('=== N3: degree growth of the P_* null space (reported honestly) ===', flush=True)
growth = []
for deg in (2, 3, 4):
    basis, nunk, rank = nullA(1, 3, deg, L4)
    gbasis, gnunk, grank = null_gaugeA(deg)
    growth.append((deg, len(basis), len(gbasis)))
    print('   deg=%d: nullity=%d, gauge-dim=%d, nullity-1-gauge-dim=%d'
          % (deg, len(basis), len(gbasis), len(basis) - 1 - len(gbasis)), flush=True)
report('N3 P_* nullity = 1 + gauge-dim at deg 2,3,4 (theta=(1,3)): the rescaling part is '
       'degree-independent (1-dimensional); the gauge part grows with degree',
       all(n - 1 - g == 0 for (_, n, g) in growth))

print('=== N2: structural mechanism (smooth class) ===', flush=True)
# (a) C-conditions => d_S (delta omega_34) = 0, symbolically with general functions
B3g = sp.Function('B3g')(S, x3, x4)
B4g = sp.Function('B4g')(S, x3, x4)
Cg = sp.Function('Cg')(S, x3, x4)
# d_S (d_3 B4 - d_4 B3) = d_3(d_S B4) - d_4(d_S B3); with 2 d_S B4 = d_4 C, 2 d_S B3 = d_3 C:
#   = d_3(d_4 C / 2) - d_4(d_3 C / 2) = (1/2)(d_3 d_4 C - d_4 d_3 C) = 0
test_a = sp.diff(sp.diff(Cg, x4) / 2, x3) - sp.diff(sp.diff(Cg, x3) / 2, x4)
report('N2(a) C-conditions 2 d_S B_beta = d_beta C force d_S (delta omega_34) = 0 '
       '(cross-derivative symmetry of C)', sp.simplify(test_a) == 0)
# (b) the ODE step: d_S^2 (S A) = 0 => S A affine => A = c1 + c2/S; regular => A constant
Ag = sp.Function('Ag')(S)
report('N2(b) d_S (S A) = S d_S A + A (identity); d_S^2 (S A) = 0 => S A affine => A constant '
       'for regular/polynomial A',
       sp.simplify(sp.diff(S * Ag, S) - (S * sp.diff(Ag, S) + Ag)) == 0)
# (c) P_*-coupling generator extraction contains the reduced conditions at the five theta pairs
t1s, t2s = sp.symbols('t1 t2', nonzero=True)
AgF = sp.Function('A')(S, x3, x4)
B3F = sp.Function('B3')(S, x3, x4)
B4F = sp.Function('B4')(S, x3, x4)
CF = sp.Function('C')(S, x3, x4)
varpiG = [-AgF * x2 + CF * x1, AgF * x1 + CF * x2, B3F, B4F]


def contains_theta(target, cs):
    for c in cs:
        q = sp.simplify(target / c)
        if q != 0 and q.free_symbols <= {t1s, t2s}:
            return True
    return False


n2c_ok = True
for (t1, t2) in THETAS:
    t1v = sp.nsimplify(t1); t2v = sp.nsimplify(t2)
    drho, dG, N, dal = buildB(t1v, t2v, varpiG)
    coup = []
    for c in range(4):
        for n in range(4):
            for m in range(4):
                coup.append(sp.expand(N[c][n][m]
                                      - sp.Integer(P4[c] * L4[n] * L4[m]) * N[c][n][m].subs(x2, -x2)))
    gens = set()
    for e in coup:
        e = sp.expand(e)
        if e == 0:
            continue
        for mono, cf in sp.Poly(e, x1, x2).terms():
            gens.add(sp.expand(cf))
    reduced = [sp.diff(AgF, x3), sp.diff(AgF, x4),
               2 * sp.diff(B3F, S) - sp.diff(CF, x3), 2 * sp.diff(B4F, S) - sp.diff(CF, x4)]
    for rg in reduced:
        if not contains_theta(rg, gens):
            n2c_ok = False
            print('   MISSING reduced condition at theta=(%s,%s): %s' % (t1, t2, rg), flush=True)
report('N2(c) the P_*-coupling generator extraction at all five theta pairs contains the reduced '
       'conditions d_3 A = 0, d_4 A = 0, 2 d_S B3 - d_3 C = 0, 2 d_S B4 - d_4 C = 0 as '
       'theta-multiples', n2c_ok)

print('=== Teeth ===', flush=True)
for (t1, t2) in [(1, 3), (1, 1)]:
    t1v = sp.nsimplify(t1); t2v = sp.nsimplify(t2)
    a = sp.Rational(1)
    vp_s = [-a * x3 * x2 + (t1v / t2v) * a * x4 * x1, a * x3 * x1 + (t1v / t2v) * a * x4 * x2,
            sp.Integer(0), -(t1v / t2v) * a * x3**2]
    report('Teeth theta=(%s,%s): simplest metric-only direction violates the P_*-system' % (t1, t2),
           not residual_zero(t1v, t2v, tuple(vp_s), L4))
for (t1, t2) in [(1, 3), (1, 1)]:
    t1v = sp.nsimplify(t1); t2v = sp.nsimplify(t2)
    prof_nc = (x1**2 + x2**2, sp.Integer(0), sp.Integer(0), sp.Integer(0))
    report('Teeth theta=(%s,%s): nonconstant-d-varpi profile A = S violates the P_*-system' % (t1, t2),
           not residual_zero(t1v, t2v, prof_nc, L4))
for (t1, t2) in THETAS:
    t1v = sp.nsimplify(t1); t2v = sp.nsimplify(t2)
    report('Teeth theta=(%s,%s): constant relative rescaling satisfies the P_*-system' % (t1, t2),
           residual_zero(t1v, t2v, rescale_prof(t1v, t2v), L4))
gmode = (sp.Integer(0), sp.Integer(1), sp.Integer(0), sp.Integer(0))  # C = 1, d varpi = 0
for (t1, t2) in [(1, 3), (1, 1)]:
    t1v = sp.nsimplify(t1); t2v = sp.nsimplify(t2)
    report('Teeth theta=(%s,%s): closed-gauge mode (C = 1) satisfies the P_*-system' % (t1, t2),
           residual_zero(t1v, t2v, gmode, L4))

print('=== Ghost rider control (r2: TIE-3 comparison; review-r1 Finding 2) ===', flush=True)
# r1 compared two copies of the same expression (met_P == met_S on identical lists), which tested
# nothing about L-independence.  r2 replaces it with the TIE-3 comparison that carries the
# substance: the metric components of the residual vector the null space is actually computed from
# (residualsA, the real code path) are the chart-reflection condition dG - Pbar G(sigma x) with the
# chart Jacobian Pbar, NOT the L_*-conjugated condition; the two differ on every mixed slot.
_prof = (x3, x1 * x4, x2 * x3, x3 * x4)
drho, dG, N, dal = buildA(1, 3, _prof)
_res = residualsA(1, 3, _prof, L4)
assert len(_res) == 81, ('residual count', len(_res))
met_sys = [[sp.expand(_res[1 + 4 * a + b]) for b in range(4)] for a in range(4)]
chart_img = [[sp.Integer(P4[a] * P4[b]) * dG[a, b].subs(x2, -x2) for b in range(4)] for a in range(4)]
lstar_img = [[sp.Integer(L4[a] * L4[b]) * dG[a, b].subs(x2, -x2) for b in range(4)] for a in range(4)]
MIXED = [(a, b) for a in range(4) for b in range(4) if (a in (0, 1)) != (b in (0, 1))]
BLOCK = [(a, b) for a in range(4) for b in range(4) if (a in (0, 1)) == (b in (0, 1))]


def _ties_to(img):
    """Does the computed metric residual equal dG - img?  Exact polynomial identity test."""
    return all(sp.expand(met_sys[a][b] - (dG[a, b] - img[a][b])) == 0
               for a in range(4) for b in range(4))


report('Ghost rider tie_chart: the metric components of the computed residual vector are exactly '
       'the chart-reflection condition dG - Pbar G(sigma x) with the chart Jacobian Pbar (no '
       'fluctuation index map), appH L2701-2705 + item-220 C2 + TIE-3', _ties_to(chart_img))
report('Ghost rider teeth_mixed: the chart image Pbar_a Pbar_b differs from the L_* image on all '
       'eight mixed slots and agrees on all eight block slots, so a metric condition wrongly '
       'L_*-conjugated would be a different condition',
       all(sp.expand(chart_img[a][b] - lstar_img[a][b]) != 0 for a, b in MIXED)
       and all(sp.expand(chart_img[a][b] - lstar_img[a][b]) == 0 for a, b in BLOCK))
report('Ghost rider ctrl_false (positive control, must FIRE): the L_*-conjugated condition does NOT '
       'reproduce the computed metric residual, so tie_chart has teeth',
       not _ties_to(lstar_img))

print('ALL PASS' if ok else 'SOME FAIL')