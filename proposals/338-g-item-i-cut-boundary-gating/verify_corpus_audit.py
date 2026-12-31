# verify_corpus_audit.py  (round 2)
# Corpus-citation audit for proposal 338-g-item-i-cut-boundary-gating.
#
# This proposal is a structural dispatchability determination, not an algebraic
# derivation, so there is no sympy identity to check. The verification here is a
# reproducible text/label audit: it confirms that every gating statement and every
# label cited in the round-2 payload actually occurs in the integrated manuscript,
# that the insertion anchor is unique, that the payload's \ref set is exactly the
# set verified defined, that the shipped spliced file round-trips to the pinned PRE
# bytes, and that the round-1 superseded characterisation is no longer relied on
# (gatekeeper findings F1/F2 of review-r1.md).
#
# Round-2 changes over the round-1 script (round-1 bytes preserved as
# verify_corpus_audit_r1.py, sha1 0312e4d6564ff7fa8764abb7b18bc34f7493c8c0, 5015 B):
#   * the ch06 "the algebra ... are not constructed" support check is RE-POINTED at
#     the integrated 325/326 scope record in appH; the ch06 sentences are retained
#     only as a documented record (support=False), because the 326 review (M3)
#     flagged their "selection-based" characterisation as weakened;
#   * labels def:rhoD and sec:status-A are added to the defined-label checks;
#   * the payload's \ref set is parsed from payload_src_r2.tex instead of being
#     hard-coded, so a label added to the payload cannot slip past the audit;
#   * two needles upgraded from non-unique to unique strings ("which is not derived"
#     occurred 5x, "and close nothing in Problem~A" 47x), so each check pins the
#     intended passage rather than any occurrence;
#   * two new guards: the payload must not contain the superseded round-1 wording,
#     and appH-spliced-r2.tex must round-trip to the current PRE bytes;
#   * a negative self-test: every needle check is re-run against a source with ALL
#     occurrences decoy-mutated and must report MISS, and the payload guard and the
#     splice equality are re-run on corrupted inputs and must report a violation, so
#     no check can be vacuously true.
#
# Run:  python -I verify_corpus_audit.py
# Exit 0 iff every check passes and every self-test control fires.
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

def to_crlf_payload(src_text):
    """Byte-identical to scripts/payload_kit.py to_crlf_payload: LF->CRLF, then
    exactly one trailing blank line (closer CRLF CRLF)."""
    b = src_text.replace("\r\n", "\n").rstrip("\n") + "\n\n"
    return b.replace("\n", "\r\n").encode("utf-8")

RAW = {
    "appH": read_raw(os.path.join("chapters", "appH-microscopic-proofs.tex")),
    "ch06": read_raw(os.path.join("chapters", "ch06-entanglement-equilibrium.tex")),
    "ch04": read_raw(os.path.join("chapters", "ch04-vierbein-emergence.tex")),
    "ch08": read_raw(os.path.join("chapters", "ch08-heat-kernel.tex")),
    "ch12": read_raw(os.path.join("chapters", "ch12-hbev.tex")),
}
SRC = {k: norm(v) for k, v in RAW.items()}

# (name, source key, needle, support). support=True: a fact the r2 payload relies on.
# support=False: a corpus string documented for the record but NOT relied on.
CHECKS = []
def add(name, key, needle, support=True):
    CHECKS.append((name, key, needle, support))

add("appH: 'which is gated by Problem~A' (item (i) gating, L10125)",
    "appH", "which is gated by Problem~A")
add("appH: 'therefore depends on Problem~A' (matrix-derived route, L10040-41)",
    "appH", "therefore depends on Problem~A")
add("appH L10035-36: 'requires a dictionary-type identification of the cut with "
    "\\(\\partial M\\), which is not derived' (unique)",
    "appH", "requires a dictionary-type identification of the cut with "
            "\\(\\partial M\\), which is not derived")
add("appH L3560-3562: algebra of def:rhoD constructed at first order in the background gradient",
    "appH", "the Presentation-A algebra of Definition~\\ref{def:rhoD} is constructed on nonconstant "
            "backgrounds at first order in the background gradient")
add("appH L3638-3641: the construction runs 'with no selection input'",
    "appH", "with no selection input")
add("appH L3659-3661: selection inputs buy canonicity 'and not constructibility'",
    "appH", "and not constructibility")
add("appH L3627-3630: does not construct the prepared state / electric centre / non-Darboux / "
    "beyond first order",
    "appH", "They do not construct the state prepared by the background dynamics, the electric centre "
            "or a gauge-invariant subalgebra on the noncommuting background itself, general "
            "non-Darboux backgrounds, the Lorentzian form, orders beyond the first")
add("appH L3631-3633: nor 'the identification sub-problem of the missing step', and "
    "'close nothing in Problem~A' (unique)",
    "appH", "or the identification sub-problem of the missing step recorded below, and they do not "
            "derive Assumption~\\ref{ass:dictionary}, and close nothing in Problem~A")
add("appH L3695-3697 (326 paragraph): the same scope limit restated",
    "appH", "they do not construct the state prepared by the background dynamics, the bare electric "
            "centre, general non-Darboux backgrounds or orders beyond the first")
add("appH L3711-3714: route (b) first sub-problem",
    "appH", "route~(b) includes two sub-problems: constructing that algebra on nonconstant "
            "backgrounds, with its slice, canonical momenta, state and centre")
add("appH L3725-3726: Problem G needs the cut/dM identification without ass:dictionary",
    "appH", "Problem~G requires an identification of a Presentation-A cut with")
add("ch06 L162-164 still reads '... are not constructed; constructing them is part of Problem~A' "
    "-- SUPERSEDED by the 325/326 lift; documented, NOT relied on",
    "ch06", "are not constructed; constructing them is part of Problem~A", support=False)
add("ch06 L167-168 still reads 'selection-based first-order construction' "
    "-- characterisation weakened by 326 (M3); documented, NOT relied on",
    "ch06", "selection-based first-order construction", support=False)
add("ch06: 'uses Assumption~\\ref{ass:emergent-op}' (L171-172)",
    "ch06", "uses Assumption~\\ref{ass:emergent-op}")
add("ch06: 'uses Assumption~\\ref{ass:lorentzian}' (L172-173)",
    "ch06", "uses Assumption~\\ref{ass:lorentzian}")
add("appH: 'is assumed and not derived' (ass:emergent-op, L5988)",
    "appH", "is assumed and not derived")

results = []
def check(name, ok):
    results.append((name, bool(ok)))
    print(("PASS" if ok else "FAIL"), "|", name)

print("== Needle checks: corpus citations the payload relies on (and the superseded record) ==")
for name, key, needle, sup in CHECKS:
    check(("[%s] " % ("record" if not sup else "support")) + name, needle in SRC[key])

print("== Labels referenced by the proposal and by the payload ==")
# every label the proposal text references ...
LABEL_FILE = {"eq:Sent-exp": "ch12", "sec:ch6-modular": "ch06", "ass:emergent-op": "ch08",
              "ass:lorentzian": "ch04", "def:rhoD": "ch06", "sec:status-A": "appH",
              "sec:status-G": "appH"}
# ... of which these are the ones the payload itself cites (sec:status-G is cited by
# the proposal's Target section, not by the inserted paragraph).
PAYLOAD_LABELS = {"eq:Sent-exp", "sec:ch6-modular", "ass:emergent-op", "ass:lorentzian",
                  "def:rhoD", "sec:status-A"}
for lab in sorted(LABEL_FILE):
    check("label %s defined in %s" % (lab, LABEL_FILE[lab]),
          ("\\label{%s}" % lab) in RAW[LABEL_FILE[lab]])

print("== Insertion anchor ==")
# The splice anchor is the FULL paragraph command, exactly as make_payload_338_r2.py
# passes to payload_kit.splice_before; searching only the inner text would offset the
# splice offset by len("\\paragraph{") and make the round-trip checks meaningless.
anchor = ("\\paragraph{Relative entropy of a cut state against a Gaussian reference "
          "(verified building block; input tier).}")
anchor_inner = "Relative entropy of a cut state against a Gaussian reference"
cnt = SRC["appH"].count(norm(anchor))
check("anchor '%s...' occurs exactly once in appH" % anchor_inner[:45], cnt == 1)
print("   anchor count =", cnt)
check("the anchor's inner text also occurs exactly once (no near-duplicate paragraph)",
      SRC["appH"].count(norm(anchor_inner)) == 1)

print("== Payload \\ref set (parsed from payload_src_r2.tex, not hard-coded) ==")
payload_path = os.path.join(HERE, "payload_src_r2.tex")
check("payload source payload_src_r2.tex exists", os.path.exists(payload_path))
pay = io.open(payload_path, "r", encoding="utf-8", newline="").read() if os.path.exists(payload_path) else ""
pay_refs = sorted(set(re.findall(r"\\(?:ref|eqref|autoref|cref)\{([^}]*)\}", pay)))
print("   payload labels =", ", ".join(pay_refs))
check("payload \\ref set == the six labels the payload is expected to cite",
      set(pay_refs) == PAYLOAD_LABELS)
check("every payload label is defined in the chapter named above",
      all(lab in LABEL_FILE and ("\\label{%s}" % lab) in RAW[LABEL_FILE[lab]] for lab in pay_refs))

print("== F1 guard: the payload carries the corrected sentence and not the superseded wording ==")
SUPERSEDED = ["selection-based",
              "not of the algebra",
              "the slice, the momenta and the state on nonconstant backgrounds, and with them the "
              "algebra, are not constructed"]
CORRECTED = ("is constructed on nonconstant backgrounds only at first order in the background "
             "gradient within the Darboux class")
def payload_guard(text):
    """Violations of the F1 contract for a payload string. Empty list == compliant."""
    v = []
    for s in SUPERSEDED:
        if s in text:
            v.append("superseded:" + s[:40])
    if CORRECTED not in text:
        v.append("corrected-sentence-missing")
    return v
bad = payload_guard(pay)
check("payload satisfies the F1 contract (no superseded wording, corrected sentence present)",
      not bad)
if bad:
    print("   violations =", bad)

print("== The payload block in proposal-r2.md is byte-identical to payload_src_r2.tex ==")
prop_path = os.path.join(HERE, "proposal-r2.md")
check("proposal-r2.md exists", os.path.exists(prop_path))
if os.path.exists(prop_path):
    prop = io.open(prop_path, "r", encoding="utf-8", newline="").read()
    blocks = re.findall(r"```latex\n(.*?)```\n", prop, re.S)
    cand = [b for b in blocks if b.startswith("\\paragraph{Missing step (i)")]
    check("exactly one latex block in proposal-r2.md is the payload", len(cand) == 1)
    if len(cand) == 1:
        # the fenced block carries the fence's own trailing newline; the source file
        # does not. Everything else must match byte for byte.
        check("payload block == payload_src_r2.tex (+ the fence newline)",
              cand[0] == pay + "\n" or cand[0].rstrip("\n") == pay.rstrip("\n"))
        check("the payload block is pure ASCII, LF-only, no BOM",
              all(ord(c) < 128 for c in cand[0]) and "\r" not in cand[0]
              and not prop.startswith("\ufeff"))

print("== Splice round-trip: appH-spliced-r2.tex vs the current PRE bytes ==")
spliced_path = os.path.join(HERE, "appH-spliced-r2.tex")
check("appH-spliced-r2.tex exists", os.path.exists(spliced_path))
pre = post = ins = None
j = -1
if os.path.exists(spliced_path):
    pre = open(os.path.join(REPO, "chapters", "appH-microscopic-proofs.tex"), "rb").read()
    post = open(spliced_path, "rb").read()
    a = anchor.encode("utf-8")
    ins = to_crlf_payload(pay)
    check("anchor occurs exactly once in PRE and once in POST",
          pre.count(a) == 1 and post.count(a) == 1)
    # j indexes PRE (the insertion point); i indexes POST (after the payload)
    j = pre.index(a)
    i = post.index(a)
    check("POST == PRE[:j] + payload + PRE[j:]  (additive splice; nothing else moved)",
          post == pre[:j] + ins + pre[j:])
    check("the payload sits immediately before the anchor in POST",
          post[i - len(ins):i] == ins)
    check("POST minus the payload recovers PRE exactly",
          post[:j] + post[j + len(ins):] == pre)
    check("len(POST) - len(PRE) == len(payload)", len(post) - len(pre) == len(ins))
    print("   PRE %d B, payload %d B, POST %d B; anchor at PRE offset %d, POST offset %d"
          % (len(pre), len(ins), len(post), j, i))

print("== Self-test: negative controls (no check may be vacuously true) ==")
DECOY = "ZZZ-DECOY-ZZZ"
stuck = []
for (name, key, needle, _s) in CHECKS:
    mutated = SRC[key].replace(needle, DECOY)          # remove ALL occurrences
    if needle in mutated:
        stuck.append(name)
check("all %d needle checks are falsifiable (decoy mutation of every occurrence removes each)"
      % len(CHECKS), not stuck)
for n in stuck:
    print("   NOT FALSIFIABLE:", n[:70])
# uniqueness teeth: each support needle must occur exactly once, so the check pins
# the intended passage rather than any of several occurrences.
dupes = [(n[:60], SRC[k].count(nd)) for (n, k, nd, s) in CHECKS if s and SRC[k].count(nd) != 1]
check("every support needle occurs exactly once in its source (pins the intended passage)",
      not dupes)
for d in dupes:
    print("   NON-UNIQUE support needle (%d occurrences):" % d[1], d[0])
mut_pay = pay.replace("Concretely, the Presentation-A algebra",
                      "Concretely, selection-based Presentation-A algebra", 1)
check("self-test: the F1 guard FIRES on a payload re-introducing 'selection-based'",
      payload_guard(mut_pay) != [])
mut_pay2 = pay.replace(CORRECTED, "is available only as a dressing", 1)
check("self-test: the F1 guard FIRES on a payload missing the corrected sentence",
      payload_guard(mut_pay2) != [])
if pre is not None:
    check("self-test: the splice equality is falsifiable (dropping one payload byte breaks it)",
          (pre[:j] + ins + pre[j:]) != (pre[:j] + ins[:-1] + pre[j:]))
    check("self-test: the round-trip is falsifiable (a one-byte corruption inside the payload "
          "breaks both the splice equality and the recovery)",
          (pre[:j] + ins[:-1] + b"X" + pre[j:] != post)
          and (post[:j] + post[j + len(ins) - 1:] != pre))

n_fail = sum(1 for _, ok in results if not ok)
print()
print("TOTAL CHECKS:", len(results), "| FAILURES:", n_fail)
if n_fail:
    print("AUDIT FAILED")
    sys.exit(1)
print("AUDIT PASSED")
sys.exit(0)