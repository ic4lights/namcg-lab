# fix_groupN2.py -- repair two defects in groupN_349_r2.py found by running
# verify_349_r2.py, then re-read the file and assert the new bytes persisted.
#
# DEFECT 1 (root cause of all three failures).  group N built its translation
# vectors as [sp.Integer(x) for x in V] with V = (1/3, -1/2, 2/5, 1).  sympy
# TRUNCATES: sp.Integer(sp.Rational(1,3)) == 0, so the vector silently became
# (0, 0, 0, 1).  The exact results N1a/N1b are unaffected (the divergence
# bracket vanishes for every v), but the grid witness and the Q_vv counts were
# computed for the wrong direction: the quadratic-dressing count came out 14/16
# instead of the 16/16 that pack F1 and review check 7 record.  A silent
# coercion is exactly the failure class the _isbool guard was added for in
# round 1, and it was caught here by a FAIL, not by reading.
#
# DEFECT 2.  The N1c threshold 1e-4 was set before measurement.  Measured, the
# D_v residual is a rectangle-rule aliasing error that depends on SPACING, not
# on the domain: 2.5e-6 at spacing 1.0 and 2.9e-12 at spacing 0.5, while at
# spacing 1.5 it is 2.3e-2.  The grid set is therefore changed to two spacings
# on a common domain, the threshold is set from the measurement with a stated
# margin, and a monotone-trend control is added so that "discretization error"
# is itself checked rather than assumed.
#
# Run from the proposal folder:
#   python -I fix_groupN2.py

import hashlib
import os

HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "groupN_349_r2.py")

b = open(P, "rb").read()
print("PRE  %d B  sha1 %s" % (len(b), hashlib.sha1(b).hexdigest()))

# ---------------------------------------------------------------- N1c region
M0 = b"def grid_triple"
M1 = b"# --- N2 ---"
i0 = b.find(M0)
i1 = b.find(M1)
assert i0 >= 0 and i1 > i0 and b.count(M0) == 1 and b.count(M1) == 1

NEW_N1C = b'''def grid_pair(fl, spacing, radius):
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
     "integral stays at %.1e of its L1 mass on both.  The D_v residual is the "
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

'''
b = b[:i0] + NEW_N1C + b[i1:]
print("SPLICED the N1c region: %d -> %d B" % (i1 - i0, len(NEW_N1C)))

# ---------------------------------------------------------------- N4c block
OLD4 = b'''VvN = [sp.Integer(x) for x in V]
QA = d2_coeffs(q2a, VvN)
nzA = sum(1 for b in range(4) for n in range(4) if QA[b][n] != 0)
Q2 = d2_coeffs(q2, VvN)
nz2 = sum(1 for b in range(4) for n in range(4) if Q2[b][n] != 0)
degQ2 = sorted({pdeg(Q2[b][n]) for b in range(4) for n in range(4)})
ok("N4c Q_vv vanishes IDENTICALLY on the affine subclass: partial_v^2 q^{(2)} "
   "is zero on %d/16 entries, while on the quadratic dressing it is nonzero on "
   "%d/16 and of degree %s.  So the round-2 payload's fourth statement and the "
   "corpus's affine criterion statement do not conflict (MINOR 6)" % (nzA, nz2, degQ2),
   bool(nzA == 0 and nz2 == 16 and degQ2 == [0]))'''
assert b.count(OLD4) == 1, "N4c anchor count %d" % b.count(OLD4)
NEW4 = b'''VvN = list(V)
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
     % sp.Integer(V[0]), bool(sp.Integer(V[0]) == 0 and sp.Integer(V[1]) == 0))'''
b = b.replace(OLD4, NEW4, 1)
print("REPLACED the N4c block")

compile(b, P, "exec")
print("COMPILES")
open(P, "wb").write(b)

c = open(P, "rb").read()
assert c == b, "the bytes on disk differ from the bytes compiled"
for t, e in ((b"def grid_pair(fl, spacing, radius)", 1),
             (b"def grid_int", 0),
             (b"def grid_triple", 0),
             (b"Vi_N = list(V)", 1),
             (b"[sp.Integer(x) for x in V]", 1),
             (b"VvN = list(V)", 1),
             (b"bool(True)", 0),
             (b"GRIDZ = [(16, 1.0), (32, 0.5)]", 1),
             (b"RADIUS = 8.0", 1)):
    assert c.count(t) == e, "%r count %d expected %d" % (t, c.count(t), e)
print("POST %d B  sha1 %s" % (len(c), hashlib.sha1(c).hexdigest()))
print("FIX2 PASS (verified by re-read)")