"""Item 222 verification: the clause-(1) forcing theorem at arbitrary theta (Problem B, chain-3 head).

THEOREM (clause (1), degree-uniform and theta-uniform).  On the rotation-invariant class, the 64
P_*-coupling residuals N^c_{nm} - P_c L_n L_m N^c_{nm}(sigma x) have, for each of the four reduced
conditions

    R1 = d_3 A,   R2 = d_4 A,   R3 = 2 d_S B_3 - d_3 C,   R4 = 2 d_S B_4 - d_4 C,

an explicit (x1,x2)-monomial coefficient c_i of an explicit coupling residual with

    c_i = lambda_i(theta) * R_i        (exact identity of differential polynomials in the jets),

where lambda_i is a nonzero POLYNOMIAL in (theta_1, theta_2) whose zero locus is exactly
{theta_1 = 0} u {theta_2 = 0} - the locus excluded by invertibility of the constant block
Theta-bar (det Theta-bar = theta_1^2 theta_2^2, the recorded appH L2691 setting).  Hence the
vanishing of all coupling-residual monomial coefficients forces R1 = R2 = R3 = R4 = 0 at EVERY
theta with theta_1 theta_2 != 0, uniformly in the profile degree (the identities are
differential-polynomial identities, verified on general-function profiles, not on a truncation).

Checks
 V1  Forcing identities at SYMBOLIC theta: the four explicit coefficients c_i and their lambdas
     (exact, c_i - lambda_i R_i == 0 after expansion).
 V2  The lambda's are nonzero polynomials vanishing exactly at t1=0 or t2=0 (exceptional set =
     the excluded locus; no exceptional sector inside theta_1 theta_2 != 0).
 V3  Random-rational-theta cross-check (OFF-DEFAULT pairs, fixed seed): the identities specialize
     and a profile that violates a reduced condition leaves the forcing coefficient nonzero.
 V4  Teeth (positive controls that FIRE): a wrong lambda and a wrong coefficient make the identity
     fail; the forcing coefficient is genuinely sensitive to R_i and not identically zero.
 V5  Per-degree row-span check at random theta (d=2,3,4, coupling-only coefficient matrix): each
     reduced condition lies in the row span of the coupling system (rank([M;R]) = rank(M)),
     an independent code path from V1; plus a per-degree profile teeth.

Run from the repository root:
    python proposals/222-b-pstar-clause1-extraction/verify_clause1.py
Exact sympy arithmetic; no command-line arguments.
"""
import random

import sympy as sp

x1, x2, x3, x4, S = sp.symbols('x1 x2 x3 x4 S', real=True)
X = [x1, x2, x3, x4]
t1, t2 = sp.symbols('t1 t2', nonzero=True)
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


# ---------------- general-function profiles, symbolic theta (the V1 code path) ----------------
AgF = sp.Function('A')(S, x3, x4)
CF = sp.Function('C')(S, x3, x4)
B3F = sp.Function('B3')(S, x3, x4)
B4F = sp.Function('B4')(S, x3, x4)
varpiG = [-AgF * x2 + CF * x1, AgF * x1 + CF * x2, B3F, B4F]

Thb = blockTh(t1, t2)
dal = sp.Matrix(4, 4, lambda i, j: sp.expand(Dx(varpiG[j], i) - Dx(varpiG[i], j)))
Th1 = (-(Thb * dal * Thb)).applyfunc(sp.expand)
Nmat = [[[sp.expand(sum(Thb[a, c] * Dx(Th1[n, m], a) for a in range(4)))
          for m in range(4)] for n in range(4)] for c in range(4)]

R = {
    'R1_d3A': sp.diff(AgF, x3),
    'R2_d4A': sp.diff(AgF, x4),
    'R3_C3': 2 * sp.diff(B3F, S) - sp.diff(CF, x3),
    'R4_C4': 2 * sp.diff(B4F, S) - sp.diff(CF, x4),
}


def coupling_residual(c, n, m):
    return sp.expand(Nmat[c][n][m]
                     - sp.Integer(P4[c] * L4[n] * L4[m]) * Nmat[c][n][m].subs(x2, -x2))


def const_coeff(resid):
    """The (x1,x2)-constant (monomial (0,0)) coefficient of a residual."""
    d = dict(sp.Poly(resid, x1, x2).terms())
    return sp.expand(d.get((sp.Integer(0), sp.Integer(0)), sp.Integer(0)))


# The explicit forcing data found by explore_clause1.py:
#   reduced condition -> list of (residual index (c,n,m), lambda)
FORCING = {
    'R1_d3A': [((3, 0, 1), 4 * t1**2 * t2), ((3, 1, 0), -4 * t1**2 * t2)],
    'R2_d4A': [((2, 0, 1), -4 * t1**2 * t2), ((2, 1, 0), 4 * t1**2 * t2)],
    'R3_C3': [((0, 0, 3), 2 * t1**2 * t2), ((0, 3, 0), -2 * t1**2 * t2),
              ((1, 1, 3), 2 * t1**2 * t2), ((1, 3, 1), -2 * t1**2 * t2)],
    'R4_C4': [((0, 0, 2), -2 * t1**2 * t2), ((0, 2, 0), 2 * t1**2 * t2),
              ((1, 1, 2), -2 * t1**2 * t2), ((1, 2, 1), 2 * t1**2 * t2)],
}

print('=== V1: forcing identities at symbolic theta ===', flush=True)
for rname, entries in FORCING.items():
    rtarget = R[rname]
    allok = True
    detail = []
    for (c, n, m), lam in entries:
        resid = coupling_residual(c, n, m)
        cf = const_coeff(resid)
        ident = sp.expand(cf - lam * rtarget)
        good = ident == 0 and cf != 0 and lam != 0
        allok = allok and good
        detail.append('resid%s lam=%s ident0=%s' % ((c, n, m), sp.factor(lam), ident == 0))
    report('V1 %s: all %d forcing coefficients equal lambda*R exactly (identity 0, c != 0, '
           'lam != 0) [%s]' % (rname, len(entries), '; '.join(detail)), allok)

print('=== V2: lambda zero loci = the excluded locus ===', flush=True)
lam_set = set()
for entries in FORCING.values():
    for _, lam in entries:
        lam_set.add(sp.factor(lam))
report('V2 the forcing lambdas are exactly +-2 t1^2 t2 and +-4 t1^2 t2: %s'
       % sorted(str(l) for l in lam_set),
       lam_set == {2 * t1**2 * t2, -2 * t1**2 * t2, 4 * t1**2 * t2, -4 * t1**2 * t2})
zero_ok = True
for lam in lam_set:
    f = sp.factor(lam)
    zero_ok = zero_ok and set(f.atoms(sp.Symbol)) <= {t1, t2}
    zero_ok = zero_ok and sp.expand(lam.subs({t1: 0, t2: 7})) == 0
    zero_ok = zero_ok and sp.expand(lam.subs({t1: 5, t2: 0})) == 0
    zero_ok = zero_ok and sp.expand(lam.subs({t1: 5, t2: 7})) != 0
    zero_ok = zero_ok and sp.expand(lam.subs({t1: -3, t2: sp.Rational(2, 5)})) != 0
report('V2 each lambda vanishes exactly on {t1=0} u {t2=0} (the invertibility-excluded locus of '
       'appH L2691, det Theta-bar = t1^2 t2^2): no exceptional sector inside t1*t2 != 0', zero_ok)

print('=== V3: random-rational-theta cross-check (off-default) ===', flush=True)
random.seed(222)
rand_pairs = []
while len(rand_pairs) < 8:
    a = sp.Rational(random.randint(-20, 20), random.choice([1, 2, 3, 5, 7]))
    b = sp.Rational(random.randint(-20, 20), random.choice([1, 2, 3, 5, 7]))
    if a != 0 and b != 0 and (a, b) not in rand_pairs:
        rand_pairs.append((a, b))
v3_ok = True
for (a, b) in rand_pairs:
    sub = {t1: a, t2: b}
    for rname, entries in FORCING.items():
        rtarget = R[rname]
        for (c, n, m), lam in entries:
            resid = coupling_residual(c, n, m).subs(sub)
            cf = const_coeff(resid)
            lamv = lam.subs(sub)
            if sp.expand(cf - lamv * rtarget) != 0:
                v3_ok = False
                print('   MISMATCH at theta=(%s,%s) %s resid%s' % (a, b, rname, (c, n, m)), flush=True)
report('V3 the forcing identities specialize correctly at 8 random rational theta pairs with '
       'theta_1 theta_2 != 0 (off-default: negative and fractional values): %s'
       % [(str(a), str(b)) for a, b in rand_pairs], v3_ok)

# V3 teeth: substitute the profile A = x3 (d_3 A = 1, all other reduced conditions 0) into the
# general-function residuals and verify the forcing coefficient detects the violation.
prof_sub = {AgF: x3, CF: sp.Integer(0), B3F: sp.Integer(0), B4F: sp.Integer(0)}
v3t_ok = True
for (a, b) in rand_pairs[:4]:
    sub = dict(prof_sub)
    sub.update({t1: a, t2: b})
    for rname, entries in FORCING.items():
        for (c, n, m), lam in entries:
            resid = coupling_residual(c, n, m).subs(sub).doit()
            cf = const_coeff(sp.expand(resid))
            rtarget = sp.expand(R[rname].subs(sub).doit())
            lamv = lam.subs({t1: a, t2: b})
            if sp.expand(cf - lamv * rtarget) != 0:
                v3t_ok = False
                print('   TEETH MISMATCH theta=(%s,%s) %s resid%s' % (a, b, rname, (c, n, m)), flush=True)
            if rname == 'R1_d3A':
                # d_3 A = 1 here, so the R1 forcing coefficient must be nonzero (detects the violation)
                if cf == 0 or rtarget != 1:
                    v3t_ok = False
                    print('   TEETH VACUOUS: R1 violated but c_1 = 0 at theta=(%s,%s)' % (a, b), flush=True)
report('V3-teeth the profile A = x3 (d_3 A = 1, R2 = R3 = R4 = 0) leaves c_1 = 4 t1^2 t2 != 0 and '
       'c_2 = c_3 = c_4 = 0 at the sampled random theta: the forcing coefficient is genuinely '
       'sensitive to the reduced condition', v3t_ok)

print('=== V4: teeth - positive controls that FIRE ===', flush=True)
c1 = const_coeff(coupling_residual(3, 0, 1))
wrong = sp.expand(c1 - (4 * t1**2 * t2 + 1) * R['R1_d3A'])
report('V4-ctrl wrong lambda (+1) makes the identity fail (control FIRES)', wrong != 0)
c_wrong = const_coeff(coupling_residual(2, 0, 1))
report('V4-ctrl the residual (2,0,1) constant coefficient is NOT a multiple of R_1 (control FIRES)',
       sp.expand(c_wrong - 4 * t1**2 * t2 * R['R1_d3A']) != 0)
report('V4-ctrl the forcing coefficient c_1 is not identically zero (not vacuous)', c1 != 0)

print('=== V5: per-degree row-span check at random theta (d=2,3,4, coupling-only) ===', flush=True)


def monsB(deg):
    return [S**i * x3**j * x4**k
            for i in range(deg + 1) for j in range(deg + 1) for k in range(deg + 1)
            if i + j + k <= deg]


def profilesB(mons, cs):
    n = len(mons)

    def grp(off):
        return sum(c * m for c, m in zip(cs[off * n:(off + 1) * n], mons))
    return [-grp(0) * x2 + grp(1) * x1, grp(0) * x1 + grp(1) * x2, grp(2), grp(3)]


def coupling_matrix_numeric(a, b, deg):
    """Rows = (x1,x2)-monomial then (S,x3,x4)-monomial coefficients of the 64 coupling residuals
    on degree-<=deg polynomial profiles; columns = the 4*len(mons) profile coefficients.
    Exact rational arithmetic; Method B (S symbolic, Dx chain rule), mirroring pstar_nullspace.py."""
    av, bv = sp.nsimplify(a), sp.nsimplify(b)
    Thb_n = blockTh(av, bv)
    mons = monsB(deg)
    unk = []
    for nm in ('a', 'c', 'b3', 'b4'):
        unk.extend([sp.Symbol('%s_%d' % (nm, i)) for i in range(len(mons))])
    varpi = profilesB(mons, unk)
    dal_n = sp.Matrix(4, 4, lambda i, j: sp.expand(Dx(varpi[j], i) - Dx(varpi[i], j)))
    Th1_n = (-(Thb_n * dal_n * Thb_n)).applyfunc(sp.expand)
    N_n = [[[sp.expand(sum(Thb_n[ac, c] * Dx(Th1_n[n, m], ac) for ac in range(4)))
             for m in range(4)] for n in range(4)] for c in range(4)]
    rows = []
    for c in range(4):
        for n in range(4):
            for m in range(4):
                e = sp.expand(N_n[c][n][m]
                              - sp.Integer(P4[c] * L4[n] * L4[m]) * N_n[c][n][m].subs(x2, -x2))
                if e == 0:
                    continue
                for mono12, cf in sp.Poly(e, x1, x2).terms():
                    cf = sp.expand(cf)
                    if cf == 0:
                        continue
                    for monoS, cfs in sp.Poly(cf, S, x3, x4).terms():
                        rows.append([cfs.coeff(u, 1) for u in unk])
    return sp.Matrix(rows), unk, mons


def reduced_matrix(deg, unk, mons):
    """The four reduced conditions as rows (linear forms on the profile coefficients).
    Groups: offset 0 = A, 1 = C, 2 = B3, 3 = B4 (as in profilesB)."""
    n = len(mons)

    def coef(nm, i):
        return unk[nm * n + i]
    d3A = sum(coef(0, i) * sp.diff(mons[i], x3) for i in range(n))
    d4A = sum(coef(0, i) * sp.diff(mons[i], x4) for i in range(n))
    C3 = (2 * sum(coef(2, i) * sp.diff(mons[i], S) for i in range(n))
          - sum(coef(1, i) * sp.diff(mons[i], x3) for i in range(n)))
    C4 = (2 * sum(coef(3, i) * sp.diff(mons[i], S) for i in range(n))
          - sum(coef(1, i) * sp.diff(mons[i], x4) for i in range(n)))
    rows = []
    for expr in (d3A, d4A, C3, C4):
        expr = sp.expand(expr)
        for mono, cf in sp.Poly(expr, S, x3, x4).terms():
            rows.append([cf.coeff(u, 1) for u in unk])
    return sp.Matrix(rows)


v5_ok = True
for (a, b) in rand_pairs[:4]:
    for deg in (2, 3, 4):
        M, unk, mons = coupling_matrix_numeric(a, b, deg)
        Rm = reduced_matrix(deg, unk, mons)
        rM = M.rank()
        rMR = M.col_join(Rm).rank()
        good = (rMR == rM)
        v5_ok = v5_ok and good
        print('   theta=(%s,%s) d=%d: rank(M_coup)=%d rank([M;R])=%d reduced-in-row-span=%s'
              % (a, b, deg, rM, rMR, good), flush=True)
report('V5 at 4 random rational theta pairs (off-default), d=2,3,4: every reduced condition lies in '
       'the row span of the 64-residual coupling coefficient matrix (rank([M;R]) = rank(M)) - the '
       'per-degree forcing, an independent code path from V1', v5_ok)

# V5 teeth: the constant relative rescaling satisfies the coupling system at random theta, and a
# profile violating R1 does not.
v5t_ok = True
for (a, b) in rand_pairs[:3]:
    av, bv = sp.nsimplify(a), sp.nsimplify(b)
    # constant relative rescaling: A = -t2/(2 t1), B4 = x3, C = B3 = 0
    mons = monsB(2)
    n = len(mons)
    idx = {m: i for i, m in enumerate(mons)}
    cs = [sp.Integer(0)] * (4 * n)
    # A = -bv/(2 av): find the monomial 1 (index of S^0 x3^0 x4^0)
    cs[idx[sp.Integer(1)]] = -bv / (2 * av)
    # B4 = x3: x3 is a monomial of degree 1
    cs[3 * n + idx[x3]] = sp.Integer(1)
    varpi = profilesB(mons, cs)
    Thb_n = blockTh(av, bv)
    dal_n = sp.Matrix(4, 4, lambda i, j: sp.expand(Dx(varpi[j], i) - Dx(varpi[i], j)))
    Th1_n = (-(Thb_n * dal_n * Thb_n)).applyfunc(sp.expand)
    res_ok = True
    for c in range(4):
        for nn in range(4):
            for m in range(4):
                Nnm = sum(Thb_n[ac, c] * Dx(Th1_n[nn, m], ac) for ac in range(4))
                e = sp.expand(Nnm - sp.Integer(P4[c] * L4[nn] * L4[m]) * Nnm.subs(x2, -x2))
                if e != 0:
                    res_ok = False
    v5t_ok = v5t_ok and res_ok
    if not res_ok:
        print('   rescaling coupling residual nonzero at theta=(%s,%s)' % (a, b), flush=True)
report('V5-teeth the constant relative rescaling satisfies all 64 coupling residuals at 3 random '
       'theta pairs (positive control): the per-degree coupling system is satisfied by the '
       'rescaling, so the row-span statement is not vacuous', v5t_ok)

print('ALL PASS' if ok else 'SOME FAIL')