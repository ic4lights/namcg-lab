"""Item 224 ROUND 2 - E4 reconstruction (F1 correction).

The round-1 proposal recorded a bounded negative on a non-load-bearing supporting sub-claim:
  "on correctly-constructed reduced-set profiles the 16 metric residuals are generically NOT
   all zero (8 nonzero on random trials)."
That statement is FALSE as recorded.  The round-1 E4 code that produced the "8 nonzero" artifact
was deleted (replaced by a comment block); its cause is not identifiable, but the gatekeeper's
independent probe (scratch/gk224-scan/gk-e4probe-r1.py, GK-E4PROBE OK) shows the opposite: within
the recorded linear framework class the 16 metric residuals VANISH identically on every
reduced-set profile.  This script is the researcher's own corrected reconstruction of that probe
(F1 resolution option (a): restore the E4 probe as a new r2 script with corrected behavior and
cite this run).  It is corroborated by the gatekeeper's independent construction.

CORRECTED SUB-CLAIM (true, and a supporting lemma rather than a negative): on the reduced set
R1 = d_3 A = 0, R2 = d_4 A = 0, R3 = 2 d_s B_3 - d_3 C = 0, R4 = 2 d_s B_4 - d_4 C = 0, the four
mixed d varpi components vanish by the exact chain-rule identities
    dal[0,2] = x1 R3 + x2 R1,   dal[1,2] = x2 R3 - x1 R1,
    dal[0,3] = x1 R4 + x2 R2,   dal[1,3] = x2 R4 - x1 R2,
so d Theta = -Thb (d varpi) Thb is block diagonal and
    dG = diag(2 t1^3 w12, 2 t1^3 w12, 2 t2^3 w34, 2 t2^3 w34),
with every entry a function of (s, x3, x4) only (w12 = 2 d_s(s A), w34 = d_3 B_4 - d_4 B_3),
hence invariant under sigma (x2 -> -x2).  Since P_i^2 = 1 on the diagonal and the off-diagonals of
dG vanish, every metric residual dG_ij - P_i P_j dG_ij(sigma x) is zero.  The round-1 "8 nonzero"
trials were an artifact of the deleted code.

This is NON-LOAD-BEARING for the main theorem either way: the decomposition is verified directly by
the full 81-residual per-degree null space (explore_decomposition.py E5).  The correction matters
because a false sub-claim recorded as "established" would be invisible to the gatekeeper; the
corrected fact is a genuine supporting lemma for the metric part of the coupling -> reduced-conditions
chain.  Recorded in this proposal ONLY; NOT propagated to reports/ledger.md or frontier.yaml.

Framework: the recorded item-220/221 linear P_* framework (appH L2691-2699), Method-A pointwise
convention (S := x1^2+x2^2 substituted, plain partials).  Metric residual = dG_ij - P_i P_j dG_ij(sigma x),
P = diag(1,-1,1,1), sigma: x2 -> -x2, dG = dTh^T Thb + Thb^T dTh, dTh = -Thb (d varpi) Thb.

Run from anywhere:  python proposals/224-b-pstar-nullspace-decomposition/explore_decomposition_r2.py
(exact sympy arithmetic; no command-line arguments.)
"""
import random

import sympy as sp

x1, x2, x3, x4 = sp.symbols("x1 x2 x3 x4", real=True)
s = sp.symbols("s", real=True)            # formal s = r^2 for construction
X = [x1, x2, x3, x4]
Sto = x1**2 + x2**2                        # S substituted pointwise
t1, t2 = sp.symbols("t1 t2", nonzero=True)
P4 = [1, -1, 1, 1]                         # chart Jacobian = P index map diag(1,-1,1,1)
rng = random.Random(20261215)              # fixed seed: reproducible
ok = True


def report(name, cond):
    global ok
    print(("PASS " if cond else "FAIL ") + name, flush=True)
    ok = ok and bool(cond)


def blockTh(a, b):
    T = sp.zeros(4)
    T[0, 1] = a; T[1, 0] = -a; T[2, 3] = b; T[3, 2] = -b
    return T


def dals(prof):
    """dal of the pointwise profile (A,C,B3,B4) in (x1,x2,x3,x4), ordinary partials."""
    A, C, B3, B4 = prof
    varpi = [-A * x2 + C * x1, A * x1 + C * x2, B3, B4]
    D = lambda e, i: sp.expand(sp.diff(e, X[i]))
    return sp.Matrix(4, 4, lambda i, j: sp.expand(D(varpi[j], i) - D(varpi[i], j)))


def metric_res(prof, a, b):
    """The 16 metric residuals dG_ij - P_i P_j dG_ij(sigma x) at theta (a,b)."""
    dal = dals(prof)
    Thb = blockTh(a, b)
    Th1 = sp.expand(-(Thb * dal * Thb))
    dG = sp.expand((Th1.T * Thb + Thb.T * Th1))
    res = [sp.expand(sp.simplify(dG[i, j] - sp.Integer(P4[i] * P4[j]) * dG[i, j].subs(x2, -x2)))
           for i in range(4) for j in range(4)]
    return res, dG, dal


def reduced_conds(prof_s):
    """R1..R4 of an UNSUBSTITUTED profile in (s,x3,x4) (partial_s = derivative in s)."""
    A, C, B3, B4 = prof_s
    R1 = sp.expand(sp.diff(A, x3)); R2 = sp.expand(sp.diff(A, x4))
    R3 = sp.expand(2 * sp.diff(B3, s) - sp.diff(C, x3))
    R4 = sp.expand(2 * sp.diff(B4, s) - sp.diff(C, x4))
    return R1, R2, R3, R4


def substitute(prof_s):
    return tuple(sp.expand(p.subs(s, Sto)) for p in prof_s)


def monom3(deg):
    return [s**i * x3**j * x4**k for i in range(deg + 1) for j in range(deg + 1)
            for k in range(deg + 1) if i + j + k <= deg]


def rand_poly(mons, lo, hi):
    return sum(sp.Rational(rng.randint(lo, hi)) * m for m in mons)


def nonzero_count(res):
    return sum(1 for e in res if e != 0)


# ---------------- E4r-P1: random reduced-set trials ----------------
print("=== E4r-P1: reduced-set random trials (A(s) + Psi(Phi) + w0*x3 in B4, S substituted) ===",
      flush=True)
p1_all_zero = True
for trial in range(12):
    degA = rng.randint(1, 3)
    degP = rng.randint(2, 4)
    A_s = rand_poly([s**i for i in range(degA + 1)], -3, 3)
    Phi = rand_poly(monom3(degP), -3, 3)
    w0 = sp.Rational(rng.choice([-2, -1, 0, 1, 2, 5]))
    prof_s = (A_s, 2 * sp.diff(Phi, s), sp.diff(Phi, x3), sp.diff(Phi, x4) + w0 * x3)
    R = reduced_conds(prof_s)
    on_reduced = all(sp.simplify(r) == 0 for r in R)
    prof = substitute(prof_s)
    res_sym, dG_sym, dal_sym = metric_res(prof, t1, t2)
    nz_sym = nonzero_count(res_sym)
    tp = (sp.Rational(rng.randint(-4, 4) or 1), sp.Rational(rng.randint(1, 5)))
    res_rat, _, _ = metric_res(prof, tp[0], tp[1])
    nz_rat = nonzero_count(res_rat)
    mixed_zero = all(sp.simplify(dal_sym[i, j]) == 0
                     for i, j in ((0, 2), (1, 2), (0, 3), (1, 3)))
    good = on_reduced and nz_sym == 0 and nz_rat == 0 and mixed_zero
    p1_all_zero = p1_all_zero and good
    print("trial %2d: degA=%d degPhi=%d w0=%s theta_rat=%s R1..R4=0:%s mixed_dal=0:%s "
          "nonzero_metric sym=%d rat=%d"
          % (trial, degA, degP, w0, tp, on_reduced, mixed_zero, nz_sym, nz_rat), flush=True)
report("E4r-P1: all 12 random reduced-set trials have ALL 16 metric residuals zero "
       "(symbolic AND rational theta), and all four mixed d varpi components vanish", p1_all_zero)

# ---------------- E4r-P2: teeth - non-reduced profiles must give nonzero residuals ----------------
print("=== E4r-P2: teeth (non-reduced profiles) ===", flush=True)
profA_s = (sp.Integer(0), x3, sp.Integer(0), sp.Integer(0))       # C = x3 -> R3 = -1
RA = reduced_conds(profA_s)
nzA = nonzero_count(metric_res(substitute(profA_s), t1, t2)[0])
profB_s = (x3 * s, sp.Integer(0), sp.Integer(0), sp.Integer(0))   # A = x3*s -> R1 = s
RB = reduced_conds(profB_s)
nzB = nonzero_count(metric_res(substitute(profB_s), t1, t2)[0])
report("E4r-P2 teeth fire: C=x3 (R3=-1) gives %d nonzero metric residuals; A=x3*s (R1=s) gives %d"
       % (nzA, nzB), nzA > 0 and nzB > 0)

# ---------------- E4r-P3: the four mixed-dal identities on GENERIC profiles ----------------
print("=== E4r-P3: mixed-dal identities dal[0,2]=x1 R3+x2 R1 etc. on generic profiles ===",
      flush=True)
ident_ok = True
for trial in range(6):
    degP = rng.randint(2, 3)
    A_s = rand_poly(monom3(degP), -2, 2)          # A depends on x3,x4 too -> non-reduced
    C_s = rand_poly(monom3(degP), -2, 2)
    B3_s = rand_poly(monom3(degP), -2, 2)
    B4_s = rand_poly(monom3(degP), -2, 2)
    R1, R2, R3, R4 = reduced_conds((A_s, C_s, B3_s, B4_s))
    dal = dals(substitute((A_s, C_s, B3_s, B4_s)))
    R1p, R2p, R3p, R4p = (sp.expand(r.subs(s, Sto)) for r in (R1, R2, R3, R4))
    id02 = sp.simplify(dal[0, 2] - (x1 * R3p + x2 * R1p))
    id12 = sp.simplify(dal[1, 2] - (x2 * R3p - x1 * R1p))
    id03 = sp.simplify(dal[0, 3] - (x1 * R4p + x2 * R2p))
    id13 = sp.simplify(dal[1, 3] - (x2 * R4p - x1 * R2p))
    good = id02 == 0 and id12 == 0 and id03 == 0 and id13 == 0
    ident_ok = ident_ok and good
    print("identity trial %d: dal02-(x1R3+x2R1)=%s dal12-(x2R3-x1R1)=%s "
          "dal03-(x1R4+x2R2)=%s dal13-(x2R4-x1R2)=%s"
          % (trial, id02 == 0, id12 == 0, id03 == 0, id13 == 0), flush=True)
report("E4r-P3: all four mixed-dal identities hold exactly on generic (non-reduced) profiles",
       ident_ok)

# ---------------- E4r-P4: dG structure on the reduced set ----------------
print("=== E4r-P4: dG = diag(2 t1^3 w12, 2 t1^3 w12, 2 t2^3 w34, 2 t2^3 w34) on reduced set ===",
      flush=True)
p4_ok = True
for trial in range(4):
    degA = rng.randint(1, 2); degP = rng.randint(2, 3)
    A_s = rand_poly([s**i for i in range(degA + 1)], -2, 2)
    Phi = rand_poly(monom3(degP), -2, 2)
    w0 = sp.Rational(rng.randint(-2, 2))
    prof_s = (A_s, 2 * sp.diff(Phi, s), sp.diff(Phi, x3), sp.diff(Phi, x4) + w0 * x3)
    res, dG, dal = metric_res(substitute(prof_s), t1, t2)
    w12 = 2 * sp.expand(sp.diff(s * A_s, s)).subs(s, Sto)
    w34 = sp.expand(sp.diff(sp.diff(Phi, x4) + w0 * x3, x3) - sp.diff(sp.diff(Phi, x3), x4))
    exp_dG = sp.diag(2 * t1**3 * w12, 2 * t1**3 * w12, 2 * t2**3 * w34, 2 * t2**3 * w34)
    good = sp.simplify(dG - exp_dG) == sp.zeros(4)
    p4_ok = p4_ok and good
    print("dG-structure trial %d: dG matches diag(2t1^3 w12, 2t1^3 w12, 2t2^3 w34, 2t2^3 w34): %s"
          % (trial, good), flush=True)
report("E4r-P4: dG structure on the reduced set matches the recorded diagonal form with "
       "sigma-invariant entries (functions of s,x3,x4 only)", p4_ok)

# ---------------- E4r-P5: the r-profile metric residuals (converse inclusion, metric part) ----------------
print("=== E4r-P5: r = (-t2/(2t1), 0, 0, x3): all 16 metric residuals zero (symbolic theta) ===",
      flush=True)
r_prof = (-t2 / (2 * t1), sp.Integer(0), sp.Integer(0), x3)
res_r, dG_r, dal_r = metric_res(r_prof, t1, t2)
nz_r = nonzero_count(res_r)
w12_r = sp.simplify(dal_r[0, 1] + t2 / t1)       # dal[0,1] should be -t2/t1
report("E4r-P5: r-profile has %d nonzero metric residuals (expect 0); dal[0,1] = -t2/t1: %s; "
       "dG = diag(-2 t1^2 t2, -2 t1^2 t2, 2 t2^3, 2 t2^3): %s"
       % (nz_r, w12_r == 0,
          sp.simplify(dG_r - sp.diag(-2 * t1**2 * t2, -2 * t1**2 * t2, 2 * t2**3, 2 * t2**3))
          == sp.zeros(4)), nz_r == 0 and w12_r == 0)

print()
print("E4r-SUMMARY: the 16 metric residuals VANISH identically on every reduced-set profile of the "
      "recorded framework class (all 12 random trials, symbolic and rational theta; teeth fire on "
      "non-reduced profiles).  The round-1 bounded negative '8 of 16 generically nonzero' is NOT "
      "reproduced by an independent construction of the same class; the corrected sub-claim is that "
      "the metric residuals ARE automatic on the reduced set (a supporting lemma, non-load-bearing "
      "for the theorem)."
      if ok else "E4r-SUMMARY: see FAIL lines above")
print("EXPLORE-R2 " + ("ALL PASS" if ok else "FAIL"))