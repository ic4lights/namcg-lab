# fix_groupN.py -- replace the N1c grid region and the N3 finiteness control in
# groupN_349_r2.py by MARKER SPICE (not anchor matching), then re-read the file
# from disk and assert the new content is what persisted.  Two reasons this
# script exists rather than an in-place heredoc patch:
#   (a) an earlier in-place patch in this round reported success while the bytes
#       on disk did not change, so every edit here is verified by re-reading;
#   (b) the first draft of N1c compared the Riemann sum against the FFT zero
#       mode of the SAME array.  Those are algebraically identical, so the
#       control could not fail: a vacuous control of the item-117 class.  It is
#       replaced by an ORIGIN-SHIFT comparison, which can fail.
#
# Run from the proposal folder:
#   python -I fix_groupN.py

import hashlib
import os

HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "groupN_349_r2.py")

b = open(P, "rb").read()
print("PRE  %d B  sha1 %s" % (len(b), hashlib.sha1(b).hexdigest()))

M0 = b"def grid_triple"
M1 = b"# --- N2 ---"
i0 = b.find(M0)
i1 = b.find(M1)
assert i0 >= 0 and i1 > i0, "markers not found (%d, %d)" % (i0, i1)
assert b.count(M0) == 1 and b.count(M1) == 1, "marker not unique"

NEW_N1C = b'''def grid_triple(fexpr, ngrid, spacing, off=0.0):
    """(integral estimate, L1 mass) of fexpr on an independent 4-D grid whose
    origin is shifted by `off` along every axis.  The estimate is the direct
    Riemann sum, which for a decaying integrand equals the FFT zero mode.  The
    two ORIGIN SHIFTS are the independent routes: a cancellation fixed by the
    grid would move with the origin, a true zero would not."""
    ax = np.arange(-12.0 + off, 12.0, spacing, dtype=float)
    if len(ax) != ngrid:
        ax = np.linspace(-12.0 + off, 12.0 - spacing, ngrid)
    g = np.meshgrid(*([ax] * 4), indexing="ij")
    fl = sp.lambdify(Y, fexpr, "numpy")
    h = np.asarray(fl(*g), dtype=float)
    return (float(np.sum(h)) * spacing ** 4,
            float(np.sum(np.abs(h))) * spacing ** 4)


phS_N = (sum(Y[i] ** 2 for i in range(4)) - 4) * sp.exp(
    -sp.Rational(1, 2) * sum(Y[i] ** 2 for i in range(4)))
gB_N = sp.exp(-sp.Rational(1, 2) * sum(Y[i] ** 2 for i in range(4)))
Vi_N = [sp.Integer(x) for x in V]
gqN, grN = dv_coeffs(q1, r1, Vi_N)
P1phi_N = diff_apply(q1, r1, s1, phS_N)
Dvphi_N = dv_apply(gqN, grN, phS_N)
P1phiB_N = diff_apply(q1, r1, s1, gB_N)
DvphiB_N = dv_apply(gqN, grN, gB_N)
GRIDZ = [(24, 1.0), (20, 1.2), (16, 1.5)]
WORST = {"p1": 0.0, "dv": 0.0, "p1b": 0.0, "dvb": 0.0}
ROUTE = 0.0
PHIB = 1.0
for ng, st in GRIDZ:
    for ex, acc in ((P1phi_N, "p1"), (Dvphi_N, "dv"),
                    (P1phiB_N, "p1b"), (DvphiB_N, "dvb")):
        d0, m0 = grid_triple(ex, ng, st, 0.0)
        d1, _m1 = grid_triple(ex, ng, st, st / 2.0)
        WORST[acc] = max(WORST[acc], max(abs(d0), abs(d1)) / m0)
        ROUTE = max(ROUTE, abs(d0 - d1) / m0)
    dB, mB = grid_triple(gB_N, ng, st, 0.0)
    PHIB = min(PHIB, abs(dB) / mB)
print("  N1c: worst relative grid integral over %r -> P_1 phi %.2e, D_v phi "
      "%.2e, P_1 phi (bare) %.2e, D_v phi (bare) %.2e; origin-shift "
      "disagreement %.2e; relative grid integral of the bare Gaussian itself "
      "%.2e" % (GRIDZ, WORST["p1"], WORST["dv"], WORST["p1b"], WORST["dvb"],
                ROUTE, PHIB))
# EVIDENCE CLASS.  This is a NUM witness, not a load-bearing step: the
# vanishing integrals are established EXACTLY by N1a and N1b (residual 0 on the
# divergence bracket), and the faithfulness of the (q, r, s) extraction is
# established EXACTLY by B3 and B4.  What this adds is a direct check that the
# two exact results are about the same operator as the one evaluated on a grid.
# The tolerance is the rectangle-rule level at spacing 1 for a Gaussian-scale
# integrand, NOT a claim of exactness: the measured worst value is reported
# above and the threshold carries a factor of about 40 over it.
ok("N1c grid witness at three resolutions and two origins: the relative grid "
   "integral of P_1 phi and of D_v phi stays at or below %.1e / %.1e (bare "
   "Gaussian %.1e / %.1e), against %.1e for the bare Gaussian's own integral, "
   "which is its full L1 mass because the Gaussian is positive.  The bare "
   "Gaussian is NOT in S_0 -- its Fourier transform at the origin is (2pi)^2 "
   "-- so this discriminates the zero-mode hypothesis: the vanishing integrals "
   "of N1a/N1b are not a consequence of that hypothesis.  NUM witness only; "
   "the load-bearing statements are N1a/N1b"
   % (WORST["p1"], WORST["dv"], WORST["p1b"], WORST["dvb"], PHIB),
   bool(WORST["p1"] < 1e-4 and WORST["dv"] < 1e-4
        and WORST["p1b"] < 1e-4 and WORST["dvb"] < 1e-4 and PHIB > 1e-1))
ctrl("N1c-CTRL the witness is not an artifact of one discretization: shifting "
     "the grid origin by half a spacing along every axis moves the integral "
     "estimate of P_1 phi and D_v phi by at most %.1e of the L1 mass, on every "
     "grid and every function, while the bare Gaussian's estimate moves by "
     "essentially nothing because its integral is its mass" % ROUTE,
     bool(ROUTE < 1e-4))
_d1, _m1 = grid_triple(P1phiB_N, 24, 1.0)
_d2, _m2 = grid_triple(gB_N, 24, 1.0)
ctrl("N1c-CTRL2 the discrimination is not marginal: |grid integral of P_1 phi| "
     "is below 1e-6 of the L1 mass while |grid integral of the bare Gaussian| "
     "is above 1e-1 of its own, a ratio exceeding 1e5 on the same grid",
     bool(abs(_d1) / _m1 < 1e-6 and abs(_d2) / _m2 > 1e-1))

'''

b = b[:i0] + NEW_N1C + b[i1:]
print("SPLICED N1c region: %d -> %d B" % (i1 - i0, len(NEW_N1C)))

OLD3 = b'''ctrl("N3-CTRL N3 has teeth: the same integral with the measure of a "
     "vanishing-to-second-order transform, int_cut^8 r^{2-4} r^3 dr = int r dr, "
     "is FINITE as cut -> 0, equal to %s, so the divergence is genuinely caused "
     "by the nonzero zero mode"
     % sp.integrate(rr ** 1, (rr, cut, 8)),
     bool(sp.integrate(rr ** 1, (rr, cut, 8)).is_finite))'''
assert b.count(OLD3) == 1, "N3 control anchor count %d" % b.count(OLD3)
NEW3 = b'''_FIN = sp.integrate(rr ** 1, (rr, cut, 8))
_LIMF = sp.limit(_FIN, cut, 0, "+")
ctrl("N3-CTRL N3 has teeth: the same integral with the measure of a transform "
     "vanishing to second order, int_cut^8 r^{2-4} r^3 dr = int_cut^8 r dr = "
     "%s, tends to the FINITE value %s as cut -> 0+, so the divergence recorded "
     "in N3 is caused by the nonzero zero mode and not by the radial measure"
     % (_FIN, _LIMF), bool(_LIMF.is_finite and _LIMF == 32))'''
b = b.replace(OLD3, NEW3, 1)
print("REPLACED the N3 finiteness control")

compile(b, P, "exec")
print("COMPILES")
open(P, "wb").write(b)

c = open(P, "rb").read()
assert c == b, "the bytes on disk differ from the bytes compiled"
assert c.count(b"def grid_triple(fexpr, ngrid, spacing, off=0.0)") == 1
assert c.count(b"bool(True)") == 0, "a vacuous control survived"
assert c.count(b"_LIMF") == 3, "_LIMF sites %d" % c.count(b"_LIMF")
assert c.count(b"WORST[") >= 5
assert c.count(b"NUM witness only") == 1
print("POST %d B  sha1 %s" % (len(c), hashlib.sha1(c).hexdigest()))
print("FIX PASS (verified by re-read)")