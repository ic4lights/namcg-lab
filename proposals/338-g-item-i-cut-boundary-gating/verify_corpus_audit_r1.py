# verify_corpus_audit.py
# Corpus-citation audit for proposal 338-g-item-i-cut-boundary-gating.
#
# This proposal is a structural dispatchability determination, not an algebraic
# derivation, so there is no sympy identity to check. The verification here is a
# reproducible text/label audit: it confirms that every gating statement and every
# label cited in proposal-r1.md actually occurs in the integrated manuscript, and
# that the proposed insertion anchor is unique. A gatekeeper re-running this script
# can mechanically confirm the proposal does not cite a passage that is absent.
#
# Run:  python -I verify_corpus_audit.py
# Exit 0 iff every check passes.
import io, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, os.pardir, os.pardir))

def read_raw(rel):
    with io.open(os.path.join(REPO, rel), "r", encoding="utf-8") as f:
        return f.read()

def norm(s):
    # collapse every whitespace run (including newlines) to a single space so
    # that a passage split across source lines is still matched
    return re.sub(r"\s+", " ", s)

appH_raw = read_raw(os.path.join("chapters", "appH-microscopic-proofs.tex"))
ch06_raw = read_raw(os.path.join("chapters", "ch06-entanglement-equilibrium.tex"))
ch04_raw = read_raw(os.path.join("chapters", "ch04-vierbein-emergence.tex"))
ch08_raw = read_raw(os.path.join("chapters", "ch08-heat-kernel.tex"))
ch12_raw = read_raw(os.path.join("chapters", "ch12-hbev.tex"))

appH = norm(appH_raw)
ch06 = norm(ch06_raw)
ch04 = norm(ch04_raw)
ch08 = norm(ch08_raw)
ch12 = norm(ch12_raw)

results = []
def check(name, ok):
    results.append((name, bool(ok)))
    print(("PASS" if ok else "FAIL"), "|", name)

print("== Claim 1: missing step (i) is gated by Problem A ==")
check("appH: 'which is gated by Problem~A' (item (i) gating, L10125)",
      "which is gated by Problem~A" in appH)
check("appH: 'therefore depends on Problem~A' (matrix-derived route, L10040-41)",
      "therefore depends on Problem~A" in appH)

print("== Claim 2: the cut / dM identification is not derived ==")
check("appH: 'identification of the cut with' present (L10035-36)",
      "identification of the cut with" in appH)
check("appH: 'which is not derived' present (L10036)",
      "which is not derived" in appH)

print("== Claim 3: slice/momenta/state/algebra not constructed; part of Problem A ==")
check("ch06: 'are not constructed; constructing them is part of Problem~A' (L162-164)",
      "are not constructed; constructing them is part of Problem~A" in ch06)
check("ch06: 'not of the algebra' (only projections, not the algebra, L170)",
      "not of the algebra" in ch06)
check("ch06: 'Darboux tuple' (restricted first-order construction, L167)",
      "Darboux tuple" in ch06)

print("== Claim 4: cut-region id uses ass:emergent-op; time-slice uses ass:lorentzian ==")
check("ch06: 'uses Assumption~\\ref{ass:emergent-op}' (L171-172)",
      "uses Assumption~\\ref{ass:emergent-op}" in ch06)
check("ch06: 'uses Assumption~\\ref{ass:lorentzian}' (L172-173)",
      "uses Assumption~\\ref{ass:lorentzian}" in ch06)

print("== Claim 5: ass:emergent-op is assumed and not derived ==")
check("appH: 'is assumed and not derived' (ass:emergent-op, L5988)",
      "is assumed and not derived" in appH)

print("== Claim 6: labels referenced in the proposed paragraph exist ==")
check("label eq:Sent-exp defined in ch12", "\\label{eq:Sent-exp}" in ch12_raw)
check("label sec:ch6-modular defined in ch06", "\\label{sec:ch6-modular}" in ch06_raw)
check("label ass:emergent-op defined in ch08", "\\label{ass:emergent-op}" in ch08_raw)
check("label ass:lorentzian defined in ch04", "\\label{ass:lorentzian}" in ch04_raw)
check("label sec:status-A defined in appH", "\\label{sec:status-A}" in appH_raw)
check("label sec:status-G defined in appH", "\\label{sec:status-G}" in appH_raw)

print("== Claim 7: proposed insertion anchor is unique ==")
anchor = "Relative entropy of a cut state against a Gaussian reference"
cnt = appH.count(norm(anchor))
check("anchor '%s' occurs exactly once in appH" % anchor, cnt == 1)
print("   anchor count =", cnt)

print("== Claim 8: the proposed payload introduces no new \\ref to an undefined label ==")
# The payload cites exactly: eq:Sent-exp, sec:ch6-modular, ass:emergent-op,
# ass:lorentzian. All four are confirmed defined above; nothing else is cited.
payload_labels = ["eq:Sent-exp", "sec:ch6-modular", "ass:emergent-op", "ass:lorentzian"]
all_defined = (
    ("\\label{eq:Sent-exp}" in ch12_raw) and
    ("\\label{sec:ch6-modular}" in ch06_raw) and
    ("\\label{ass:emergent-op}" in ch08_raw) and
    ("\\label{ass:lorentzian}" in ch04_raw)
)
check("every label cited by the payload is defined somewhere in chapters/", all_defined)
print("   payload labels =", ", ".join(payload_labels))

n_fail = sum(1 for _, ok in results if not ok)
print()
print("TOTAL CHECKS:", len(results), "| FAILURES:", n_fail)
if n_fail:
    print("AUDIT FAILED")
    sys.exit(1)
print("AUDIT PASSED")
sys.exit(0)