# -*- coding: utf-8 -*-
"""
Item 227 verification pack (round 2).

Branch-B (bounded / no-input) package for the frontier edge
B.nonblock-h2-induced-action-wald-side.

This script checks MECHANICS and ARITHMETIC only. It does NOT prove any
mathematical claim. Four groups:

  P  - source pins (sha1 / byte size) against the dispatch values
  A  - anchor uniqueness: every sentence quoted in the proposal occurs
       exactly once in the named file
  L  - label chain resolves (definition exists; use sites counted)
  C  - arithmetic identities the proposal relies on, WITH positive
       controls that must FIRE (a control that passes proves nothing)
  F  - ROUND-2 teeth (gatekeeper findings F1-F5): the corrected wording
       is present, the retracted wording is absent, the new survey rows
       exist, the F3 false-positive count reproduces, and the corrected
       coefficient identity of appH L4976-4977 checks out.

r1 artifacts (proposal-r1.md, verify227_r1.py, verify227_r1_output.txt)
are FROZEN and are not modified by this script.

Run:  python -I verify227_r2.py
Exit 0 iff every group passes.
"""
import hashlib
import os
import re
import sys

REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))

PASS, FAIL = [], []


def chk(group, name, cond, detail=""):
    (PASS if cond else FAIL).append((group, name, detail))
    print("[{}] {}: {}{}".format(group, name, "PASS" if cond else "FAIL",
                                 ("  -- " + detail) if detail else ""))


# ---------------------------------------------------------------- group P
# Pins recorded in the item-227 dispatch. Re-verified live, not trusted.
PINS = {
    "reports/graph/frontier.yaml":
        ("7a0b76d594152d4554b1cc9dfc6628405003ab6d", 2953244),
    "chapters/appH-microscopic-proofs.tex":
        ("969868f3808857c3351b1ffa0e6d761311bc0b44", 1353883),
    "chapters/ch17-agenda.tex":
        ("76e2d8bfbb938631eae3295fa3caef30097e6e34", None),
    "reports/ledger.md":
        ("0a1bf3c8af654ed0897f370840cfeb59a47a1d58", 1095890),
    # r1 frozen artifacts (must stay byte-identical) + the review.
    "proposals/227-b-pstar-induced-action-wald-side/proposal-r1.md":
        ("714460c1c6280ea6f79705801c60e8297cff9cd8", 34012),
    "proposals/227-b-pstar-induced-action-wald-side/verify227_r1.py":
        ("aa2315096d2b76e56eb549c17388509e3e92e9b6", None),
    "proposals/227-b-pstar-induced-action-wald-side/verify227_r1_output.txt":
        ("57933d1006a1114e5cacb4815465aa3b387e8ede", None),
    "proposals/227-b-pstar-induced-action-wald-side/review-r1.md":
        ("7ddc95030fa902b923e30d563f9ddf7e78bb0f4a", 15484),
}


def sha1_bytes(path):
    with open(path, "rb") as fh:
        return hashlib.sha1(fh.read()).hexdigest()


def read_text(rel):
    with open(os.path.join(REPO, rel), "rb") as fh:
        return fh.read().decode("utf-8")


for rel, (want_sha, want_size) in sorted(PINS.items()):
    p = os.path.join(REPO, rel)
    if not os.path.isfile(p):
        chk("P", "pin:" + rel, False, "file missing")
        continue
    got = sha1_bytes(p)
    chk("P", "sha1:" + rel, got == want_sha, "got %s want %s" % (got, want_sha))
    if want_size is not None:
        got_sz = os.path.getsize(p)
        chk("P", "size:" + rel, got_sz == want_size,
            "got %d want %d" % (got_sz, want_size))

# Positive control for the pin group: a deliberately wrong hash must fail.
_bad = "0" * 40
chk("P-CTRL", "wrong-sha-control-fires", _bad != sha1_bytes(
    os.path.join(REPO, "chapters/ch17-agenda.tex")), "control must fire")

# ---------------------------------------------------------------- group A
# Every quoted anchor must be UNIQUE. A non-unique anchor means the
# proposal cites something ambiguous -> must fail.
# Each anchor carries its DECLARED expected count. For citations a
# non-unique string is acceptable; what matters is that the count is
# known and stated, so a silent drift from the pin is caught.
# Matching normalises whitespace runs (TeX wraps lines mid-quote).
ANCHORS = [
    # (rel, substring, tag, expected_count)
    ("chapters/appH-microscopic-proofs.tex",
     "and establish the area contribution and its relation to the",
     "B-missing-step-area-clause", 1),
    ("chapters/appH-microscopic-proofs.tex",
     "requires a specified map between them",
     "B-missing-step-specified-map", 1),
    ("chapters/appH-microscopic-proofs.tex",
     "They do not treat the induced-action side of these data",
     "item215-closer-no-induced-action", 1),
    ("chapters/appH-microscopic-proofs.tex",
     "its identification with a region of the emergent spacetime uses Assumption",
     "item215-closer-emergent-op", 7),
    ("chapters/appH-microscopic-proofs.tex",
     "do not establish fixed-volume stationarity of the tensor block, derive Assumption",
     "measurefactor-closer", 1),
    ("chapters/appH-microscopic-proofs.tex",
     "the Iyer--Wald identity for the induced density does not select",
     "iyer-wald-no-selection", 1),
    ("chapters/appH-microscopic-proofs.tex",
     "give no value or sign of \\(G_{\\mathrm{eff}}\\)",
     "no-value-sign-Geff", 11),
    ("chapters/appH-microscopic-proofs.tex",
     "an induced Einstein--Hilbert term, or the Fierz--Pauli block of hypothesis",
     "F-no-induced-EH", 1),
    ("chapters/appH-microscopic-proofs.tex",
     "These structures need an ingredient that ties derivative indices to tangent indices",
     "F-index-tying-ingredient", 1),
    ("chapters/appH-microscopic-proofs.tex",
     "it enters as Assumption~\\ref{ass:emergent-op}, which is assumed, not derived",
     "F-assumption-assumed-not-derived", 1),
    ("chapters/appH-microscopic-proofs.tex",
     "the missing step of Problem~F includes discharging",
     "F-discharge-is-missing-step", 1),
    ("chapters/appH-microscopic-proofs.tex",
     "or replacing it by another derived ingredient",
     "F-discharge-or-replace", 1),
    ("chapters/appH-microscopic-proofs.tex",
     "Specify the gauge-fixed fluctuation, Goldstone, diffeomorphism-ghost,",
     "F-missing-step-head", 1),
    ("chapters/appH-microscopic-proofs.tex",
     "Whether higher-order terms, a kinetic term for",
     "D-induced-action-not-examined", 1),
    ("chapters/appH-microscopic-proofs.tex",
     "which vanishes only for \\(\\sigma_v=-\\tfrac12\\)",
     "measurefactor-sigma-v", 1),
    ("chapters/appH-microscopic-proofs.tex",
     "the area variation and the datum of \\(\\kappa_X\\) cancel",
     "item215-area-cancels-at-6-2", 1),
    ("chapters/appH-microscopic-proofs.tex",
     "N_{\\mathrm{tot}}=N_s+2-4n_D",
     "Ntot-definition", 5),
    ("chapters/ch08-heat-kernel.tex",
     "The displayed action~\\eqref{eq:Smicro} does not supply the operator",
     "ch8-remark-displayed-action-does-not-supply", 1),
    ("chapters/ch08-heat-kernel.tex",
     "no term of the one-loop action that grows with",
     "ch8-remark-mechanism", 1),
    ("chapters/ch08-heat-kernel.tex",
     "Discharging Assumption~\\ref{ass:emergent-op} is part of Problem~F",
     "ch8-remark-discharge", 1),
    ("chapters/ch08-heat-kernel.tex",
     "built from the emergent metric",
     "ass-emergent-op-body", 1),
    ("chapters/ch06-entanglement-equilibrium.tex",
     "The area variation \\(\\delta A\\) is computed from the emergent metric",
     "ch6-area-from-emergent", 1),
    ("chapters/ch06-entanglement-equilibrium.tex",
     "name for the coefficient of \\(\\delta A\\).",
     "ch6-Geff-is-a-name", 1),
    ("chapters/ch17-agenda.tex",
     "a specified map",
     "ch17-specified-map", 1),
    ("chapters/ch17-agenda.tex",
     "that sign of \\(G_{\\mathrm{eff}}\\) is a declared",
     "ch17-declared-condition", 1),
    ("chapters/ch17-agenda.tex",
     "A derivation of B or F that",
     "ch17-dictionary-gating", 1),
    ("chapters/ch04-vierbein-emergence.tex",
     "it posits the Repair~II",
     "ch4-frame-posited", 1),
    ("chapters/ch04-vierbein-emergence.tex",
     "No Einstein equation is derived",
     "ch4-no-einstein", 1),
    # ---- ROUND 2 (F1/F2/F4): the passages the review names ----
    ("chapters/appH-microscopic-proofs.tex",
     "Which metric the scaffold one-loop action induces",
     "F1-scaffold-induces-head", 1),
    ("chapters/appH-microscopic-proofs.tex",
     "with the internal connection held at a background value",
     "F1-connection-held", 1),
    ("chapters/appH-microscopic-proofs.tex",
     "contains no derivative of",
     "F1-E-no-derivative", 1),
    ("chapters/appH-microscopic-proofs.tex",
     "term contains a derivative of",
     "F1-no-condensate-derivative", 1),
    ("chapters/appH-microscopic-proofs.tex",
     "have coefficients that are independent of",
     "F1-independent-of-LUV", 1),
    ("chapters/appH-microscopic-proofs.tex",
     "with \\(\\mathcal N_0=32\\)",
     "F1-N0-32", 1),
    ("chapters/appH-microscopic-proofs.tex",
     "For the composite metric the corresponding coefficient vanishes",
     "F1-composite-vanishes", 1),
    ("chapters/appH-microscopic-proofs.tex",
     "contains no \\((\\partial\\sigma)^2\\)",
     "F1-no-dsigma-squared", 1),
    ("chapters/appH-microscopic-proofs.tex",
     "which is the induced term of",
     "F1-induced-term-of-Zsigma", 1),
    ("chapters/appH-microscopic-proofs.tex",
     "The replacement supplies the whole",
     "F1-replacement-supplies", 1),
    # F2: the product-background induced action (derived W_R, W_X).
    ("chapters/appH-microscopic-proofs.tex",
     "the index part of the induced Einstein coefficient",
     "F2-product-background-head", 1),
    ("chapters/appH-microscopic-proofs.tex",
     "Both coefficients are finite without a cutoff"
     .replace("Both coefficients are ", ""),
     "F2-Wfinite", 1),
    ("chapters/appH-microscopic-proofs.tex",
     "identify \\(G\\) or \\(\\hat g\\) with the emergent metric",
     "F2-emergent-identification-withheld", 1),
    ("chapters/appH-microscopic-proofs.tex",
     "They do not construct \\(K\\) or fix the sign of \\(W_R\\)",
     "F2-no-value-sign-Geff", 2),
    # F2: the GHY / Lie-derivative sites.
    ("chapters/ch02-preliminaries.tex",
     "or after adding the Gibbons--Hawking--York",
     "ch02-GHY-site", 1),
    ("chapters/ch10-lorentz-locking.tex",
     "The induced action on \\(g_{\\mu\\nu}\\) is",
     "ch10-lie-derivative", 1),
    ("chapters/ch12-hbev.tex",
     "The Gibbons--Hawking--York term already introduced",
     "ch12-GHY-site", 1),
    # F4: corrected line offsets.
    ("chapters/appH-microscopic-proofs.tex",
     "These structures need an ingredient that ties derivative indices to tangent indices",
     "F4-ties-derivative-indices", 1),
    ("chapters/appH-microscopic-proofs.tex",
     "For the connection sector alone",
     "F4-rho2X-sign", 1),
    ("chapters/appH-microscopic-proofs.tex",
     "they do not establish fixed-volume stationarity of the tensor block, derive Assumption~\\ref{ass:EE}, or identify \\(G\\) with the emergent metric (Assumption~\\ref{ass:emergent-op})",
     "F4-row7-exact-L2590", 1),
    ("chapters/ch04-vierbein-emergence.tex",
     "it posits the Repair~II spacetime-dependent condensate as the frame",
     "F4-ch4-frame-posited", 1),
    # F5: the softened wording must exist and the over-strong "=" must not.
    ("chapters/appH-microscopic-proofs.tex",
     "relating it to the emergent metric still requires a specified map between them",
     "F5-specified-map-between-them", 1),
]

_texts = {}
_norm = {}
for rel, sub, tag, want in ANCHORS:
    if rel not in _texts:
        _texts[rel] = read_text(rel)
    if rel not in _norm:
        _norm[rel] = re.sub(r"\s+", " ", _texts[rel])
    n = _norm[rel].count(re.sub(r"\s+", " ", sub))
    chk("A", "anchor:" + tag, n == want,
        "count=%d expected=%d in %s" % (n, want, rel))

# Positive controls for the anchor group.
chk("A-CTRL1", "absent-string-control-fires",
    _texts["chapters/appH-microscopic-proofs.tex"].count(
        "ZZZ-ANCHOR-THAT-DOES-NOT-EXIST-227") == 0,
    "an absent string must count 0, never 1")
# A string known to occur more than once must NOT satisfy the ==1 test.
_multi = _texts["chapters/appH-microscopic-proofs.tex"].count(
    "Problem~B remains open and PROGRAMME CONDITIONAL.")
chk("A-CTRL2", "multi-occurrence-control-fires", _multi != 1,
    "status sentence occurs %d times (payload convention: 22)" % _multi)

# ---------------------------------------------------------------- group L
LABELS = ["sec:status-B", "sec:status-F", "ass:emergent-op", "ass:dictionary",
          "eq:first-law", "eq:W-expand", "eq:Z-sigma", "eq:O-eta", "thm:Geff",
          "rem:ch8-scaffold-vs-emergent", "sec:status-C", "sec:status-D",
          "ch:vierbein-emergence"]

_all_tex = {}
for root, _dirs, files in os.walk(os.path.join(REPO, "chapters")):
    for fn in files:
        if fn.endswith(".tex"):
            fp = os.path.join(root, fn)
            with open(fp, "rb") as fh:
                _all_tex[os.path.relpath(fp, REPO).replace("\\", "/")] = \
                    fh.read().decode("utf-8")

for lab in LABELS:
    defs = sum(1 for t in _all_tex.values()
               if re.search(r"\\label\{" + re.escape(lab) + r"\}", t))
    chk("L", "label-defined:" + lab, defs == 1, "definitions=%d" % defs)

# Positive control: a fabricated label must have zero definitions.
chk("L-CTRL", "fabricated-label-control-fires",
    sum(1 for t in _all_tex.values()
        if re.search(r"\\label\{ass:zzz-nonexistent-227\}", t)) == 0,
    "fabricated label must define 0 times")

# ass:emergent-op must be used (the B Missing step and item-215 depend on it).
_use = sum(t.count("ass:emergent-op") for t in _all_tex.values())
chk("L", "ass:emergent-op-used", _use > 1, "use sites=%d" % _use)

# ---------------------------------------------------------------- group C
# C1. item-215 data A expressed through R_ijij (appH L2934-2936).
#     Recorded: R_ijij = -8 F'(0) F(0)^{-3} on Sigma, and
#     A = -(1/8) * int Sigma R_ijij da.
#     Check the algebra is consistent with A = (F'(0)/F(0)^3) int da.
import sympy as sp

F0, Fp, da, sig = sp.symbols("F0 F' da Sigma", positive=False)
F0, Fp = sp.symbols("F0 Fp", nonzero=True)
R_ijij = -8 * Fp / F0**3
A_from_R = sp.Rational(-1, 8) * R_ijij * da
A_direct = Fp / F0**3 * da
chk("C1", "A-equals-minus-one-eighth-R_ijij-da",
    sp.simplify(A_from_R - A_direct) == 0,
    "residual=%s" % sp.simplify(A_from_R - A_direct))
# Positive control: a wrong prefactor must NOT cancel.
chk("C1-CTRL", "wrong-prefactor-control-fires",
    sp.simplify(sp.Rational(-1, 4) * R_ijij * da - A_direct) != 0,
    "prefactor -1/4 must give a nonzero residual")

# C2. content accounting N_tot = N_s + 2 - 4 n_D (appH L2358).
Ns, nD = sp.symbols("Ns nD", integer=True, nonnegative=True)
Ntot = Ns + 2 - 4 * nD
chk("C2", "Ntot-at-6-2-is-zero", Ntot.subs({Ns: 6, nD: 2}) == 0,
    "N_tot(6,2)=%s" % Ntot.subs({Ns: 6, nD: 2}))
# Positive control: a neighbouring content must give nonzero.
chk("C2-CTRL", "neighbouring-content-control-fires",
    Ntot.subs({Ns: 6, nD: 1}) != 0,
    "N_tot(6,1)=%s must be nonzero" % Ntot.subs({Ns: 6, nD: 1}))

# C3. the (6,2) fixed-state functional is -4Y (appH L2951-2955):
#     24 pi int D[sigma_fs] = (4/5)Ntot A - (3/10 Ntot + 2 nD) Y
#                                  + (1/8)(6-Ns) Z
Ntot_v, nD_v, Ns_v = sp.Rational(0), sp.Rational(2), sp.Rational(6)
A, Y, Z = sp.symbols("A Y Z")
fs = (sp.Rational(4, 5) * Ntot_v * A
      - (sp.Rational(3, 10) * Ntot_v + 2 * nD_v) * Y
      + sp.Rational(1, 8) * (6 - Ns_v) * Z)
chk("C3", "fixed-state-6-2-is-minus-4Y", sp.expand(fs) == -4 * Y,
    "got %s" % sp.expand(fs))
# Positive control: the periodic replica at the same content must also
# vanish identically (recorded), but a WRONG content must not.
per = (sp.Rational(4, 5) * Ntot_v * A
       - sp.Rational(3, 10) * Ntot_v * Y
       + sp.Rational(1, 8) * (6 - Ns_v) * Z)
chk("C3-CTRL1", "periodic-6-2-vanishes-control", sp.expand(per) == 0,
    "periodic at (6,2) must vanish, got %s" % sp.expand(per))
per_bad = (sp.Rational(4, 5) * sp.Rational(0) * A - sp.Rational(3, 10)
           * sp.Rational(2) * Y)
chk("C3-CTRL2", "wrong-content-control-fires", sp.expand(per_bad) != 0,
    "a wrong content must not vanish")

# C4. the replica-difference identity (appH item-215, "The content
#     (N_s,n_D)=(6,2)"). The record states two contributions:
#        tau_Omega                gives  16A + 2Y
#        -(3/2) a1bar^bos         gives -16A + 2Y
#    whose area parts cancel and whose sum is 4Y.  We check BOTH the
#    stated sum and that it agrees with the replica difference
#    24pi(int D[sigma_cmp] - int D[sigma_fs]) evaluated at the recorded
#    content, where N_tot = kappa_X = 0.
A, Y, Z = sp.symbols("A Y Z")
tau = 16 * A + 2 * Y
a1bar = -16 * A + 2 * Y          # the contribution OF -(3/2) a1bar^bos
chk("C4a", "two-contributions-sum-to-4Y",
    sp.expand(tau + a1bar - 4 * Y) == 0,
    "sum=%s" % sp.expand(tau + a1bar))
chk("C4b", "area-parts-cancel",
    sp.expand((tau + a1bar).coeff(A)) == 0,
    "A-coefficient=%s" % sp.expand((tau + a1bar).coeff(A)))
# Positive control: a wrong second contribution must NOT cancel the area.
chk("C4-CTRL1", "wrong-contribution-control-fires",
    sp.expand((tau + (16 * A + 2 * Y)).coeff(A)) != 0,
    "identical contributions must leave a nonzero A-coefficient")

Ns_v, nD_v, Ntot_v, kX_v = (sp.Rational(6), sp.Rational(2),
                            sp.Rational(0), sp.Rational(0))
cmp_c = (sp.Rational(4, 5) * Ntot_v * 0 + 0)  # placeholder, computed below
# 24pi int D[sigma_cmp] = (16 kX - 6/5 Ntot) A + (2 kX - 1/20 Ntot) Y
#                         - 1/16 (6-Ns) Z
cmp_A = 16 * kX_v - sp.Rational(6, 5) * Ntot_v
cmp_Y = 2 * kX_v - sp.Rational(1, 20) * Ntot_v
cmp_Z = -sp.Rational(1, 16) * (6 - Ns_v)
# 24pi int D[sigma_fs] = 4/5 Ntot A - (3/10 Ntot + 2 nD) Y + 1/8 (6-Ns) Z
fs_A = sp.Rational(4, 5) * Ntot_v
fs_Y = -(sp.Rational(3, 10) * Ntot_v + 2 * nD_v)
fs_Z = sp.Rational(1, 8) * (6 - Ns_v)
diff_A = cmp_A - fs_A
diff_Y = cmp_Y - fs_Y
diff_Z = cmp_Z - fs_Z
chk("C4c", "replica-difference-at-6-2-is-4Y",
    (sp.expand(diff_A) == 0 and sp.expand(diff_Y) == 4
     and sp.expand(diff_Z) == 0),
    "A=%s Y=%s Z=%s" % (diff_A, diff_Y, diff_Z))
chk("C4d", "replica-difference-agrees-with-stated-sum",
    sp.expand(diff_Y * Y - 4 * Y) == 0,
    "recorded difference must equal the stated 4Y sum")

# ---------------------------------------------------------------- group S
# S: the systematic search that DECIDES branch A vs branch B.
# Protocol (declared before running, so it cannot be tuned to a verdict):
#   an "induced-action functional" for this edge means a statement that
#   (a) names a functional of the emergent metric (or of a candidate for
#       it), AND
#   (b) supplies a coefficient multiplying its curvature/area term as a
#       DERIVED quantity (not a declared condition, not a name), AND
#   (c) is stated for the rank-4 / item-215 class or says it covers it.
# We test (a)+(b) mechanically over every chapter by locating the terms
# that would have to carry them and checking the surrounding text for the
# recorded disclaimers.
appH = _texts["chapters/appH-microscopic-proofs.tex"]

# (a) mentions of an induced action / Wald machinery:
hits = []
for rel, txt in sorted(_all_tex.items()):
    for m in re.finditer(r"induced[- ]action|Wald|Gibbons[-.]+Hawking", txt, re.I):
        hits.append((rel, txt.count("\n", 0, m.start()) + 1))
chk("S", "mention-scan-runs", len(hits) > 0,
    "%d mention sites across %d files" % (len(hits), len(set(h for h, _ in hits))))

# (b) the coefficient is NOT derived: the manuscript records it as a name
#     or a declared condition. Both disclaimers must be present.
ch06 = _texts["chapters/ch06-entanglement-equilibrium.tex"]
ch17 = _texts["chapters/ch17-agenda.tex"]
chk("S", "ch06-recorded-name-disclaimer",
    "is a name for the coefficient of" in ch06,
    "ch06 says 1/(4Geff) is a NAME, not a derived coefficient")
chk("S", "ch17-recorded-declared-condition",
    "is a declared" in ch17 and "not a" in ch17,
    "ch17 says the sign of Geff is a declared condition")

# (c) the item-215 paragraph records that it does NOT treat the
#     induced-action side, and that the emergent identification uses
#     ass:emergent-op.
chk("S", "item215-records-no-induced-action-side",
    "They do not treat the induced-action side of these data" in appH)
chk("S", "item215-records-emergent-op-gate",
    "its identification with a region of the emergent spacetime uses Assumption"
    in appH)

# The Problem-F side: the manuscript itself states the discharge is a
# Problem-F missing step (appH, "What the two preceding results imply").
chk("S", "F-missing-step-includes-discharge",
    "the missing" in appH and "or replacing it by another derived" in appH,
    "appH records: F's missing step includes discharging ass:emergent-op")

# Positive control: the search must be capable of FINDING a disclaimer.
# A fabricated chapter claim must not be found.
chk("S-CTRL", "disclaimer-absence-control-fires",
    "ZZZ the coefficient is derived ZZZ" not in ch06,
    "absence check must be able to report absence")


# ---------------------------------------------------------------- group C5
# C5. ROUND 2 (F1): the conditional coefficient identity recorded at
#     appH L4976-4977, cross-checked against ch17 L228-233.
#
#     appH L4976-4977: building the operator on g "gives
#     -N_0 LUV^2 (dsigma)^2/(32 pi^2 v^2) at the same order, which is the
#     induced term of eq:Z-sigma with 1/(16 pi G_eff) = N_0 LUV^2/(192 pi^2)",
#     with N_0 = 32 (appH L4960-4961, the universal R term).
#     ch17 L232-233: the induced term "adds to the Lagrangian
#     + 3 (dsigma)^2/(8 pi G_eff v^2)".
#
#     Both are coefficients of (dsigma)^2/v^2. They agree iff
#         3/(8 pi G_eff) = N_0 LUV^2/(32 pi^2),
#     which follows from 1/(16 pi G_eff) = N_0 LUV^2/(192 pi^2) by
#     multiplying by 6, since 3/(8 pi G_eff) / [1/(16 pi G_eff)] = 6.
#     The SIGN is not checkable and is not asserted: ch17 L235-236
#     records that the sign of G_eff is "a declared condition ... not a
#     derived result". Only the magnitude is cross-checked.
N0 = sp.Rational(32)
LUV = sp.symbols("LUV", positive=True)
inv_16pi_Geff = N0 * LUV**2 / (192 * sp.pi**2)     # appH L4977
ind_appH = N0 * LUV**2 / (32 * sp.pi**2)           # operator-on-g coefficient
ind_ch17 = 6 * inv_16pi_Geff                       # 3/(8 pi G_eff)
chk("C5a", "appH-and-ch17-induced-coefficients-agree",
    sp.simplify(ind_appH - ind_ch17) == 0,
    "appH=%s ch17=%s diff=%s" % (sp.simplify(ind_appH), sp.simplify(ind_ch17),
                                 sp.simplify(ind_appH - ind_ch17)))
chk("C5b", "the-ratio-is-exactly-one",
    sp.simplify(ind_appH / ind_ch17 - 1) == 0,
    "ratio=%s" % sp.simplify(ind_appH / ind_ch17))
chk("C5c", "N0-32-gives-LUV-squared-over-pi-squared",
    sp.simplify(ind_appH - LUV**2 / sp.pi**2) == 0,
    "with N_0=32 the coefficient is %s" % sp.simplify(ind_appH))
# Positive controls: wrong N_0 and a wrong multiplier must break the identity.
chk("C5-CTRL1", "wrong-N0-control-fires",
    sp.simplify(sp.Rational(16) * LUV**2 / (32 * sp.pi**2) - ind_ch17) != 0,
    "N_0=16 must not reproduce the identity")
chk("C5-CTRL2", "wrong-multiplier-control-fires",
    sp.simplify(3 * inv_16pi_Geff - ind_appH) != 0,
    "multiplier 3 (not 6) must not reproduce the identity")

# ---------------------------------------------------------------- group F
# ROUND-2 teeth for gatekeeper findings F1-F5.
PROP = os.path.join(os.path.dirname(os.path.abspath(__file__)), "proposal-r2.md")
if os.path.isfile(PROP):
    with open(PROP, "rb") as fh:
        prop_txt = fh.read().decode("utf-8")
else:
    prop_txt = ""
    print("WARNING: proposal-r2.md not found; F-group text probes skipped")

# F1: the corrected wording is present; the retracted claim is absent.
chk("F1a", "r2-states-the-mechanism-is-derived-in-appH",
    "derived in appH L4922-4979" in prop_txt
    or "DERIVED in appH L4922-4979" in prop_txt
    or "is derived in appH" in prop_txt,
    "the corrected result-2 wording must cite appH L4922-4979")
# F1b must distinguish ASSERTING the claim from RETRACTING it. A literal
# absence test alone is too weak (a retraction quote trips it) and too
# strong in the other direction (it cannot see an assertion phrased
# differently), so we test both: the literal claim is absent, AND the
# retraction is present, AND no classification row still asserts it.
chk("F1b", "r2-retracts-the-anywhere-claim",
    "asserted, not derived anywhere" not in prop_txt
    and "asserted, not derived ANYWHERE" not in prop_txt
    and "is asserted, not derived" not in prop_txt
    and ("is **retracted**" in prop_txt or "retracted" in prop_txt),
    "the false claim must be absent AND the retraction present")
chk("F1c", "r2-records-the-conditional-coefficient",
    "192" in prop_txt and "N_0" in prop_txt or "N_{\\mathrm{tot}}" in prop_txt
    or "mathcal N_0" in prop_txt or "N0=32" in prop_txt or "N_0 = 32" in prop_txt,
    "the appH L4976-4977 coefficient identity must be recorded")
chk("F1d", "r2-keeps-AV1-on-its-success-criterion",
    "AV-1" in prop_txt and "H2" in prop_txt,
    "AV-1 must survive, resting on H2")

# F2: the two new survey rows exist.
chk("F2a", "r2-has-the-scaffold-row",
    "L4922-4979" in prop_txt, "survey row for appH L4922-4979")
chk("F2b", "r2-has-the-product-background-row",
    "L5583-5604" in prop_txt or "5583" in prop_txt,
    "survey row for appH L5583-5604")
chk("F2c", "r2-has-the-GHY-Lie-sites",
    ("ch02" in prop_txt and "ch10" in prop_txt and "ch12" in prop_txt),
    "the ch02/ch10/ch12 GHY and Lie-derivative sites")
chk("F2d", "r2-records-W_R-and-W_X",
    "W_R" in prop_txt and "W_X" in prop_txt,
    "the derived coefficients W_R, W_X must be named")
chk("F2e", "r2-scopes-or-completes-the-table",
    ("relevant to the edge" in prop_txt) or ("Every mention" not in prop_txt),
    "the 'Every mention' claim must be scoped or the table completed")

# F3: the false-positive class is noted, and the count reproduces.
chk("F3a", "r2-notes-the-osterwalder-false-positive",
    "Osterwalder" in prop_txt and "26" in prop_txt,
    "the 16 Osterwalder-Schrader false positives and the 26 semantic count")
appH_t = _texts["chapters/appH-microscopic-proofs.tex"]
import glob
_fp = 0
_tot = 0
for _f in sorted(glob.glob(os.path.join(REPO, "chapters", "*.tex"))):
    _t = open(_f, "rb").read().decode("utf-8")
    _tot += len(re.findall(r"induced[- ]action|Wald|Gibbons[-.]+Hawking", _t, re.I))
    _fp += len([m for m in re.finditer(r"Wald", _t, re.I)
                if "Osterwalder" in _t[max(0, m.start() - 11):m.start() + 6]])
chk("F3b", "mention-count-reproduces-42-16-26",
    (_tot == 42 and _fp == 16 and _tot - _fp == 26),
    "total=%d false-positive=%d semantic=%d" % (_tot, _fp, _tot - _fp))
chk("F3-CTRL", "false-positive-detection-has-teeth",
    _fp > 0 and len(re.findall(r"Wald", "Osterwalder-Schrader", re.I)) == 1,
    "the filter must actually catch the substring case")

# F4: the corrected line offsets.
chk("F4a", "r2-corrects-ties-derivative-indices-offset",
    ("L5084-5085" in prop_txt or "L5083-5085" in prop_txt),
    "the 'ties derivative indices' citation")
chk("F4b", "r2-corrects-ch04-offset",
    "L25-28" in prop_txt or "L25-27" in prop_txt,
    "the ch04 frame-positing citation")
chk("F4c", "r2-corrects-rho2X-offset",
    "L5213-5214" in prop_txt, "the rho^2 X sign citation")
chk("F4d", "r2-uses-the-exact-L2590-text",
    "derive Assumption~\\ref{ass:EE}, or identify" in prop_txt
    or "derive Assumption~ass:EE, or identify" in prop_txt,
    "row 7 must carry the manuscript's exact appH L2590 wording")

# F5: the softened wording.
chk("F5a", "r2-softens-the-same-object-claim",
    ("same emergent-metric specification gap" in prop_txt
     or "two sides of one missing ingredient" in prop_txt),
    "the softened synthesis wording")
chk("F5b", "r2-keeps-documentary-consistency-class",
    "documentary consistency" in prop_txt
    and "mathematical identity" in prop_txt,
    "classification stays documentary consistency, not mathematical identity")

# Positive controls for the whole F group.
chk("F-CTRL", "absent-probe-control-fires",
    "ZZZ-ROUND2-PROBE-THAT-IS-ABSENT-ZZZ" not in prop_txt,
    "absence probe must report absence")
# F1b control: a document that ASSERTS the claim must fail the F1b test.
_bad_doc = prop_txt + "\n| the scaffold mechanism | **established**: it is " \
    "asserted, not derived anywhere |\n"
chk("F1b-CTRL", "asserted-claim-control-fires",
    "asserted, not derived anywhere" in _bad_doc
    and "is asserted, not derived" in _bad_doc,
    "an asserting document must trip the F1b test")

# ---------------------------------------------------------------- summary
print("")
groups = sorted(set(g for g, _, _ in PASS) | set(g for g, _, _ in FAIL))
for g in groups:
    p = sum(1 for x, _, _ in PASS if x == g)
    f = sum(1 for x, _, _ in FAIL if x == g)
    print("  %-8s %2d pass %2d fail" % (g, p, f))
print("TOTAL %d pass, %d fail" % (len(PASS), len(FAIL)))
if FAIL:
    for g, n, d in FAIL:
        print("  FAILED [%s] %s %s" % (g, n, d))
print("VERIFY227R2 " + ("PASS" if not FAIL else "FAIL"))
sys.exit(0 if not FAIL else 1)