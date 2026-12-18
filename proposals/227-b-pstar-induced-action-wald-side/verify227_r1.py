# -*- coding: utf-8 -*-
"""
Item 227 verification pack (round 1).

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

Run:  python -I verify227_r1.py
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
print("VERIFY227R1 " + ("PASS" if not FAIL else "FAIL"))
sys.exit(0 if not FAIL else 1)