# ==========================================================================
# GROUP N -- round-2 additions.  Three things the round-1 pack did not carry:
#   N0  the corpus record at appH L4199-4201 is LABEL-INDEXED, which is the
#       basis of round-2 MAJOR 1 (the scalar reduction is a hypothesis of this
#       pack, not a record of the corpus).
#   N1  the vanishing-integral step behind MINOR 5, EXACT, together with the
#       integrability exponent and the reason P_0^{-1} alone needs the
#       zero-mode hypothesis while P_0^{-1}P_1 does not.
#   N4  the affine-subclass control for Q_vv that MINOR 6 asked for, which is
#       review check 11 re-derived here rather than quoted.
# Every group carries injected positive controls that must FIRE.
# ==========================================================================
hdr("N  round 2: the label-indexed record, the vanishing integrals, Q_vv affine")

# --- N0 ---------------------------------------------------------------------
# MAJOR 1.  appH L4199-4201 records (P_1 phi)_k with the sandwich term
# -2i sum_l w_l [(theta_0^T F theta_0)^{lk}, phi_l]_star, in which the
# sandwich carries the label k and the field carries the label l.  The index
# therefore does NOT drop out of the recorded operator, and any reduction to a
# single scalar field is an extra hypothesis.  This check pins that the corpus
# really is label-indexed, so that the round-2 payload wording ("the reduction
# of the label-indexed operators recorded above") is accurate in both halves.
APP = open(os.path.join(ROOT, "chapters", "appH-microscopic-proofs.tex"), "rb").read()
ok("N0a appH L4199-4201 records P_1 LABEL-INDEXED: the string (P_1\\phi)_k= is "
   "present and the sandwich term couples phi_l to the label k through "
   "(theta_0^T F theta_0)^{lk}, so the label does not drop out of the recorded "
   "operator",
   bool(APP.count(b"(P_1\\phi)_k=\\sum_lw_l\\bigl([y^l,[a^l,\\phi_k]]_\\star") >= 1
        and APP.count(b"-2\\mathrm i\\sum_lw_l\\,[(\\theta_0^{T}F\\theta_0)^{lk},\\phi_l]_\\star,") >= 1))
ctrl("N0-CTRL N0a has teeth: an UNLABELED form (P_1\\phi)= without the _k "
     "subscript does not occur in appH, so the search is not matching a "
     "generic prefix",
     bool(APP.count(b"(P_1\\phi)=\\sum_lw_l") == 0))
ctrl("N0-CTRL N0a discriminates the sandwich: the label pair (lk) is present "
     "while the diagonal-only form (ll) is not",
     bool(APP.count(b"[(\\theta_0^{T}F\\theta_0)^{lk},\\phi_l]_\\star") >= 1
          and APP.count(b"[(\\theta_0^{T}F\\theta_0)^{ll},\\phi_l]_\\star") == 0))

# --- N1a --------------------------------------------------------------------
# EXACT.  Write P phi = sum_bn q_bn d_b d_n phi + sum_b r_b d_b phi + s phi.
# Two integrations by parts against a Schwartz phi (all boundary terms vanish)
# give
#     int P phi dy = int [ sum_bn d_b d_n q_bn - sum_b d_b r_b + s ] phi dy,
# so int P phi dy = 0 for EVERY Schwartz phi exactly when the bracket is the
# zero polynomial.  That is strictly stronger than the review's check-10 route,
# which concluded from deg q_1 <= 1, deg r_1 = 0, s_1 = 0 AND int phi = 0 by
# S_0: here the bracket vanishes identically, so S_0 is not needed for this
# step.  The stronger form is what the round-2 payload's L^2 clause rests on,
# and it is the form that survives if the zero-mode hypothesis is ever relaxed.
def div_bracket(q, r, s):
    """sum_bn d_b d_n q_bn - sum_b d_b r_b + s, expanded."""
    out = sp.expand(s)
    for b in range(4):
        out = out - sp.expand(sp.diff(r[b], Y[b]))
    for b in range(4):
        for n in range(4):
            out = out + sp.expand(sp.diff(q[b][n], Y[b], Y[n]))
    return sp.expand(out)


br1 = div_bracket(q1, r1, s1)
br2 = div_bracket(q2, r2, s2)
ok("N1a int P_1 phi dy = 0 for EVERY Schwartz phi, not only for phi in S_0: the "
   "divergence bracket sum_bn d_b d_n q_1bn - sum_b d_b r_1b + s_1 is the zero "
   "POLYNOMIAL (residual %s), so the hypothesis int phi = 0 is not used.  "
   "Review check 10 reached the same conclusion through S_0; this is the "
   "stronger statement and it is recorded as the round-2 strengthening" % br1,
   bool(br1 == 0))
ok("N1a2 the same bracket vanishes for P_2 as well (residual %s, degree %s): "
   "int P_2 phi dy = 0 for every Schwartz phi.  RECORDED AS AN OBSERVATION "
   "ONLY -- the round-2 payload claims this for P_1 and D_v and is not widened "
   "here, because widening the declared class is a scope change" % (br2, pdeg(br2)),
   bool(br2 == 0))
q1t = [row[:] for row in q1]
q1t[0][0] = sp.expand(q1t[0][0] + Y[0] ** 2)
brt = div_bracket(q1t, r1, s1)
ctrl("N1a-CTRL N1a has teeth: raising q_1[0][0] to quadratic degree (adding "
     "y_0^2) makes the bracket the nonzero constant %s, so the vanishing is a "
     "consequence of the affine degree and not an identity of the extraction"
     % brt, bool(brt != 0 and pdeg(brt) == 0))
ctrl("N1a-CTRL the bracket extraction itself is faithful: applied to the round-1 "
     "coefficients it reproduces s_1 = 0 and the constant terms it must "
     "reproduce, i.e. div_bracket(q1,r1,s1) equals the hand-computed "
     "sum_bn d_b d_n q_1bn - sum_b d_b r_1b",
     bool(div_bracket(q1, r1, sp.Integer(0))
          == sp.expand(sum(sp.diff(q1[b][n], Y[b], Y[n])
                           for b in range(4) for n in range(4))
                       - sum(sp.diff(r1[b], Y[b]) for b in range(4)))))

# --- N1b --------------------------------------------------------------------
# D_v = sum_bn (d_v q_bn) d_b d_n + sum_b (d_v r_b) d_b has CONSTANT
# coefficients on the affine-coefficient class and NO zeroth-order term, so its
# divergence bracket vanishes for the same reason and int D_v phi dy = 0 for
# every Schwartz phi.
gq1N, gr1N = dv_coeffs(q1, r1, V)
brD = div_bracket(gq1N, gr1N, sp.Integer(0))
ok("N1b int D_v phi dy = 0 for every Schwartz phi: the divergence bracket of "
   "D_v is zero (residual %s), D_v having constant coefficients and no "
   "zeroth-order term.  Together with N1a this is the pair of vanishing "
   "integrals the round-2 payload states at the L^2 clause" % brD,
   bool(brD == 0))
ctrl("N1b-CTRL N1b has teeth: giving D_v a zeroth-order term of coefficient 1 "
     "makes the bracket %s, so the vanishing comes from the absence of that "
     "term and not from the extraction" % div_bracket(gq1N, gr1N, sp.Integer(1)),
     bool(div_bracket(gq1N, gr1N, sp.Integer(1)) != 0))
gq2N, gr2N = dv_coeffs(q2, r2, V)
degDv2 = sorted({pdeg(gq2N[b][n]) for b in range(4) for n in range(4)})
ok("N1b2 D_v^{(2)}, the operator D_v built from the coefficients of P_2, has "
   "coefficients of degree %s (affine, NOT constant) and zero divergence "
   "bracket; this is the definition the round-2 payload now states explicitly "
   "(MINOR 3) and it agrees with review check 7" % degDv2,
   bool(degDv2 == [1] and div_bracket(gq2N, gr2N, sp.Integer(0)) == 0))

# --- N1c --------------------------------------------------------------------
# Numerical witness at three independent grid resolutions.  The bare Gaussian
# is NOT in S_0 (its Fourier transform at the origin is (2pi)^2 != 0), so it
# discriminates the hypothesis: int phi dy is large while int P_1 phi dy and
# int D_v phi dy stay at the rectangle-rule level.
def grid_pair(fl, spacing, radius):
    """[(integral estimate, L1 mass)] for a grid of 2*radius/spacing points per
    axis over [-radius, radius) and for the same grid with its origin shifted by
    half a spacing along every axis.  The estimate is the direct Riemann sum,
    which for a decaying integrand equals the FFT zero mode.  The two ORIGIN
    SHIFTS are the independent routes: a cancellation fixed by the grid would
    move with the origin, a true zero would not.  An earlier draft compared the
    Riemann sum against the FFT zero mode of the SAME array; those are
    algebraically identical, so that control could not fail -- a vacuous control
    of the item-117 class.  `fl` is passed in so that a 32^4 expression is not
    recompiled once per origin."""
    out = []
    for off in (0.0, spacing / 2.0):
        ax = np.arange(-radius + off, radius, spacing, dtype=float)
        g = np.meshgrid(*([ax] * 4), indexing="ij")
        h = np.asarray(fl(*g), dtype=float)
        out.append((float(np.sum(h)) * spacing ** 4,
                    float(np.sum(np.abs(h))) * spacing ** 4))
    return out


phS_N = (sum(Y[i] ** 2 for i in range(4)) - 4) * sp.exp(
    -sp.Rational(1, 2) * sum(Y[i] ** 2 for i in range(4)))
gB_N = sp.exp(-sp.Rational(1, 2) * sum(Y[i] ** 2 for i in range(4)))
# V is used EXACTLY as the rational vector.  Coercing it with sp.Integer
# truncates (sp.Integer(Rational(1,3)) == 0) and silently changes the
# translation direction; see the N4c-CTRL control, which reproduces that.
Vi_N = list(V)
gqN, grN = dv_coeffs(q1, r1, Vi_N)
P1phi_N = diff_apply(q1, r1, s1, phS_N)
Dvphi_N = dv_apply(gqN, grN, phS_N)
P1phiB_N = diff_apply(q1, r1, s1, gB_N)
DvphiB_N = dv_apply(gqN, grN, gB_N)
RADIUS = 8.0
GRIDZ = [(16, 1.0), (32, 0.5)]
CASES = ((P1phi_N, "p1"), (Dvphi_N, "dv"), (P1phiB_N, "p1b"), (DvphiB_N, "dvb"))
REL = {a: {} for _e, a in CASES}
ROUTE = {a: {} for _e, a in CASES}
PHIB = {}
for ng, st in GRIDZ:
    for ex, acc in CASES:
        (d0, m0), (d1, _m1) = grid_pair(sp.lambdify(Y, ex, "numpy"), st, RADIUS)
        REL[acc][st] = max(abs(d0), abs(d1)) / m0
        ROUTE[acc][st] = abs(d0 - d1) / m0
    (dB, mB), _ = grid_pair(sp.lambdify(Y, gB_N, "numpy"), st, RADIUS)
    PHIB[st] = abs(dB) / mB
WORST = {a: max(d.values()) for a, d in REL.items()}
WROUTE = max(max(d.values()) for d in ROUTE.values())
DMIN = min(PHIB.values())
print("  N1c: relative grid integral on [-%g,%g) at spacing %r ->"
      % (RADIUS, RADIUS, [s for _n, s in GRIDZ]))
for _n, st in GRIDZ:
    print("        st=%.1f  P_1 phi %.2e  D_v phi %.2e  P_1 phi (bare) %.2e"
          "  D_v phi (bare) %.2e  route %.2e  bare Gaussian %.2e"
          % (st, REL["p1"][st], REL["dv"][st], REL["p1b"][st], REL["dvb"][st],
             max(ROUTE["p1"][st], ROUTE["dv"][st], ROUTE["p1b"][st],
                 ROUTE["dvb"][st]), PHIB[st]))
# EVIDENCE CLASS.  NUM witness only.  The vanishing integrals are established
# EXACTLY by N1a and N1b (residual 0 on the divergence bracket) and the
# faithfulness of the (q, r, s) extraction EXACTLY by B3 and B4.  What this adds
# is a direct check that the two exact results concern the same operator as the
# one evaluated on a grid.  The threshold is the measured worst value times a
# stated factor of about 40, not a claim of exactness.
ok("N1c grid witness on [-%g,%g)^4 at spacings %r: the relative grid integral "
   "of P_1 phi and of D_v phi stays at or below %.1e / %.1e (bare Gaussian "
   "%.1e / %.1e), against %.1e for the bare Gaussian's own integral, which is "
   "its full L1 mass because the Gaussian is positive.  The bare Gaussian is "
   "NOT in S_0 -- its Fourier transform at the origin is (2pi)^2 -- so this "
   "discriminates the zero-mode hypothesis: the vanishing integrals of N1a/N1b "
   "are not a consequence of that hypothesis"
   % (RADIUS, RADIUS, [s for _n, s in GRIDZ], WORST["p1"], WORST["dv"],
      WORST["p1b"], WORST["dvb"], DMIN),
   bool(WORST["p1"] < 1e-4 and WORST["dv"] < 1e-4
        and WORST["p1b"] < 1e-4 and WORST["dvb"] < 1e-4 and DMIN > 1e-1))
ctrl("N1c-CTRL the residual is discretization error and not a nonzero integral: "
     "halving the spacing from %.1f to %.1f reduces the D_v phi relative "
     "integral from %.1e to %.1e, a factor of %.0e, and the P_1 phi relative "
     "integral stays below %.1e on both grids, while the bare Gaussian's own "
     "integral stays at %.1e and %.1e of its L1 mass on the two grids.  The "
     "D_v residual is the "
     "one that moves, because D_v phi is a pure second derivative of a "
     "Gaussian-scale field and its rectangle-rule aliasing is the largest of "
     "the four; P_1 phi carries polynomial coefficients that suppress it"
     % (GRIDZ[0][1], GRIDZ[1][1], REL["dv"][GRIDZ[0][1]], REL["dv"][GRIDZ[1][1]],
        REL["dv"][GRIDZ[0][1]] / max(REL["dv"][GRIDZ[1][1]], 1e-300),
        max(REL["p1"][GRIDZ[0][1]], REL["p1"][GRIDZ[1][1]]),
        PHIB[GRIDZ[0][1]], PHIB[GRIDZ[1][1]]),
     bool(REL["dv"][GRIDZ[1][1]] < REL["dv"][GRIDZ[0][1]] / 1e3
          and max(REL["p1"][GRIDZ[0][1]], REL["p1"][GRIDZ[1][1]]) < 1e-10
          and PHIB[GRIDZ[0][1]] > 1e-1 and PHIB[GRIDZ[1][1]] > 1e-1))
ctrl("N1c-CTRL2 the witness is not an artifact of one discretization: shifting "
     "the grid origin by half a spacing along every axis moves every integral "
     "estimate by at most %.1e of the L1 mass, on every grid and every function"
     % WROUTE, bool(WROUTE < 1e-4))
(_d1, _m1), _ = grid_pair(sp.lambdify(Y, P1phiB_N, "numpy"), GRIDZ[1][1], RADIUS)
(_d2, _m2), _ = grid_pair(sp.lambdify(Y, gB_N, "numpy"), GRIDZ[1][1], RADIUS)
ctrl("N1c-CTRL3 the discrimination is not marginal: at the finest grid "
     "|integral of P_1 phi| is %.1e of the L1 mass while |integral of the bare "
     "Gaussian| is %.1e of its own, a ratio of about %.0e"
     % (abs(_d1) / _m1, abs(_d2) / _m2, (abs(_d2) / _m2) / max(abs(_d1) / _m1, 1e-300)),
     bool(abs(_d1) / _m1 < 1e-9 and abs(_d2) / _m2 > 1e-1))

# --- N2 ---------------------------------------------------------------------
# The integrability exponent.  With (P_1 phi)^ (k) = O(|k|^alpha), alpha >= 1
# (which N1a supplies, since the transform vanishes at the origin), and
# L(k) >= lambda_min(K_w)|k|^2, the integrand of ||P_0^{-1}P_1 phi||^2 behaves
# like |k|^{2alpha-4} and the radial measure contributes r^3 dr, so the
# question is the convergence of int_0 r^{2alpha-1} dr, finite iff alpha > 0.
# Review check 10 quoted the alpha = 1 case, |k|^2/(c|k|^2)^2 = |k|^{-2}; that
# arithmetic is correct and is the worst case the vanishing integral supplies.
# Stated for general alpha it covers every alpha >= 1.
rr = sp.Symbol("rrN", positive=True)
EXP = {}
for a in (sp.Rational(1, 2), 1, sp.Rational(3, 2), 2, 3):
    EXP[str(a)] = sp.integrate(rr ** (2 * a - 1), (rr, 0, 1))
ok("N2 the radial integrability exponent: int_0^1 r^{2alpha-1} dr = %s for "
   "alpha = 1/2, 1, 3/2, 2, 3, all finite, so 1/L applied to a transform "
   "vanishing at the origin to order alpha >= 1 is square integrable near k = 0 "
   "in four dimensions.  Review check 10's alpha = 1 value %s is reproduced"
   % ({k: str(v) for k, v in EXP.items()}, EXP["1"]),
   bool(all(v.is_finite for v in EXP.values()) and EXP["1"] == sp.Rational(1, 2)))
for a in (0, -1, sp.Rational(-1, 2)):
    dv_ = sp.integrate(rr ** (2 * a - 1), (rr, 0, 1))
    ctrl("N2-CTRL alpha = %s diverges (sympy %s), so the exponent test is not "
         "vacuous: it fails exactly when the transform does NOT vanish at the "
         "origin" % (a, dv_), bool(dv_ in (sp.oo, sp.zoo)) or dv_.has(sp.oo))

# --- N3 ---------------------------------------------------------------------
# Why the zero-mode hypothesis is still needed for P_0^{-1} ALONE, and why the
# round-2 payload's L^2 clause is correctly about P_1 phi and D_v phi rather
# than about phi.  If phi_hat(0) != 0 then |phi_hat|^2/L^2 ~ |k|^{-4} near the
# origin and int |k|^{-4} d^4k = int dr/r diverges logarithmically.
cut = sp.Symbol("cutN", positive=True)
LOGDIV = sp.integrate(rr ** -1, (rr, cut, 8))
ok("N3 P_0^{-1} alone does NOT map Schwartz functions into L^2 when "
   "phi_hat(0) != 0: the radial integral int_cut^8 r^{-4} r^3 dr = %s, which "
   "diverges as cut -> 0+.  This is why the declared class carries the "
   "zero-mode hypothesis for P_0^{-1}, and why the L^2 clause of the round-2 "
   "payload is stated for P_1 phi and D_v phi -- whose transforms DO vanish at "
   "the origin by N1a/N1b -- and not for phi" % LOGDIV,
   bool(sp.limit(LOGDIV, cut, 0, "+") == sp.oo))
_FIN = sp.integrate(rr ** 1, (rr, cut, 8))
_LIMF = sp.limit(_FIN, cut, 0, "+")
ctrl("N3-CTRL N3 has teeth: the same integral with the measure of a transform "
     "vanishing to second order, int_cut^8 r^{2-4} r^3 dr = int_cut^8 r dr = "
     "%s, tends to the FINITE value %s as cut -> 0+, so the divergence recorded "
     "in N3 is caused by the nonzero zero mode and not by the radial measure"
     % (_FIN, _LIMF), bool(_LIMF.is_finite and _LIMF == 32))

# --- N4 ---------------------------------------------------------------------
# MINOR 6 / review check 11, re-derived here rather than quoted.  On the
# affine subclass a^l = c^l_0 + sum_m c^l_m y_m, so d a is constant and
# [a^l, phi]_star = i theta^{mn} c^l_m d_n phi has constant coefficients.
# Hence [a^l,[a^l,·]]_star is constant-coefficient, and
# [a^l,a^k]_star = i theta^{mn} c^l_m c^k_n is a CONSTANT, so the second term
# of P_2 annihilates everything.  P_2 is therefore constant-coefficient,
# d_v^2 q^{(2)} = 0 and Q_vv vanishes identically, and D_v^{(2)} vanishes too.
AAaff_N = sp.Matrix(4, 4, lambda l, k: star_comm(aAff[l], aAff[k], 2))
resN = []
for l in range(4):
    for k in range(4):
        closed = I * sum(THR[m, n] * sp.diff(aAff[l], Y[m]) * sp.diff(aAff[k], Y[n])
                         for m in range(4) for n in range(4))
        resN.append(sp.simplify(AAaff_N[l, k] - closed))
degAA = sorted({pdeg(AAaff_N[l, k]) for l in range(4) for k in range(4)})
ok("N4a on the affine subclass [a^l,a^k]_star = i theta_0^{mn} c^l_m c^k_n on "
   "16/16 components (residuals %s) and is of degree %s, i.e. CONSTANT: the "
   "second term of the recorded P_2 therefore annihilates every field"
   % (set(resN), degAA),
   bool(all(r == 0 for r in resN) and all(d in (0, -1) for d in degAA)))
ctrl("N4a-CTRL N4a discriminates: for the QUADRATIC dressing the same "
     "commutator is NOT constant on every component (degrees %s), so the "
     "constancy is a property of the affine subclass and not of the extraction"
     % sorted({pdeg(AA[l, k]) for l in range(4) for k in range(4)}),
     bool(any(pdeg(AA[l, k]) > 0 for l in range(4) for k in range(4))))


def p2_action_aff(f, nm=2):
    """Recorded P_2 (appH L4203-4206) on the affine dressing, scalar k = 3."""
    out = sp.Integer(0)
    for l in range(4):
        out += Wq[l] * star_comm(aAff[l], star_comm(aAff[l], f, nm), nm)
        out -= 2 * Wq[l] * star_comm(AAaff_N[l, 3], f, nm)
    return sp.expand(out)


q2a, r2a, s2a = diff_coeffs(p2_action_aff, 2)
degq2a = sorted({pdeg(q2a[b][n]) for b in range(4) for n in range(4)})
ok("N4b P_2 is CONSTANT-COEFFICIENT on the affine subclass: deg q^{(2)} = %s, "
   "deg r^{(2)} = %s, s^{(2)} = %s.  This is the clause the round-2 payload "
   "now states (MINOR 6), and it is what makes Q_vv and D_v^{(2)} vanish there"
   % (degq2a, sorted({pdeg(r2a[b]) for b in range(4)}), s2a),
   bool(all(d in (0, -1) for d in degq2a)
        and all(pdeg(r2a[b]) in (0, -1) for b in range(4))
        and pdeg(s2a) in (0, -1)))


def d2_coeffs(q, v):
    """partial_v^2 q_bn = v^T (Hess q_bn) v."""
    return [[sp.expand(sum(v[mu] * v[nu] * sp.diff(q[b][n], Y[mu], Y[nu])
                           for mu in range(4) for nu in range(4)))
             for n in range(4)] for b in range(4)]


VvN = list(V)
VvI = [sp.Integer(1), sp.Integer(1), sp.Integer(-1), sp.Integer(1)]
QA, QA2 = d2_coeffs(q2a, VvN), d2_coeffs(q2a, VvI)
Q2, Q22 = d2_coeffs(q2, VvN), d2_coeffs(q2, VvI)
nzA = sum(1 for b in range(4) for n in range(4) if QA[b][n] != 0)
nzA2 = sum(1 for b in range(4) for n in range(4) if QA2[b][n] != 0)
nz2 = sum(1 for b in range(4) for n in range(4) if Q2[b][n] != 0)
nz22 = sum(1 for b in range(4) for n in range(4) if Q22[b][n] != 0)
degQ2 = sorted({pdeg(Q2[b][n]) for b in range(4) for n in range(4)})
ok("N4c Q_vv vanishes IDENTICALLY on the affine subclass: partial_v^2 q^{(2)} "
   "is zero on 0/16 entries for BOTH translation vectors v = (1/3,-1/2,2/5,1) "
   "and v = (1,1,-1,1), while on the quadratic dressing it is nonzero on 16/16 "
   "and of degree %s for both, agreeing with pack F1 and with review check 7. "
   "So the round-2 payload's fourth statement and the corpus's affine criterion "
   "statement do not conflict (MINOR 6)" % degQ2,
   bool(nzA == 0 and nzA2 == 0 and nz2 == 16 and nz22 == 16 and degQ2 == [0]))
ctrl("N4c-CTRL the translation vector must be carried exactly: an earlier draft "
     "built it as [sp.Integer(x) for x in V], and sympy truncates a Rational to "
     "an Integer, sp.Integer(Rational(1,3)) = %s, so the vector silently became "
     "(0,0,0,1) and the quadratic count fell to 14/16.  The control reproduces "
     "the truncation and the pack uses the exact rational vector"
     % sp.Integer(V[0]), bool(sp.Integer(V[0]) == 0 and sp.Integer(V[1]) == 0))
gq2a, gr2a = dv_coeffs(q2a, r2a, V)
ok("N4d D_v^{(2)} vanishes identically on the affine subclass: both its "
   "coefficient families are zero on %d/16 and %d/4 entries"
   % (sum(1 for b in range(4) for n in range(4) if gq2a[b][n] != 0),
      sum(1 for b in range(4) if gr2a[b] != 0)),
   bool(all(gq2a[b][n] == 0 for b in range(4) for n in range(4))
        and all(gr2a[b] == 0 for b in range(4))))
ctrl("N4-CTRL N4c has teeth: the same partial_v^2 extraction applied to the "
     "quadratic dressing's q^{(2)} returns %d nonzero entries out of 16, so the "
     "affine zero is a property of the subclass" % nz2, bool(nz2 > 0))