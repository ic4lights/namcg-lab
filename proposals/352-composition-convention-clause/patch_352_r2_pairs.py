"""Patch proposal-r2.md so that every citation-shaped fragment carries a
paired quote and every line carries at most one citation.

Why: scripts/verify_pairs.py counts, per line, the citation-SHAPED fragments
(SHAPED_RE = a backticked path immediately followed by L<digits>) against the
number of PAIR_RE matches.  PAIR_RE's quote capture is `\"(.*)$`, greedy to end
of line, so a line carrying two citations parses exactly ONE pair; the second
is silently never checked.  A line whose location reference has no quote at all
is reported as unparsed.  Round 1 gave TOTAL OK 33 / RESULT CLEAN / no unparsed
line; round 2's first draft gave OK 24 with 10 unparsed lines.  This script
fixes them four ways:
  (a) one citation per line where citations were merely crowded;
  (b) a paired quote added where a location reference had none;
  (c) a named back-reference in prose where the same passage is already cited
      with a quote elsewhere in the document, so no citation is duplicated;
  (d) headings stripped of the citation shape, with the anchor made
      machine-checkable by a paired citation on the first replaced line.
It also splits the build_check threshold line, which parsed but left its second
citation (L102) inside the greedy capture and therefore never checked.

Self-verifying: after patching it re-runs the checker's own two regexes over
the result and asserts shaped == parsed on every line, and asserts the same
predicate FIRES on the pre-patch text, so a fix that merely moves the crowding
cannot pass.

Idempotent: each replacement applies when its OLD string occurs exactly once;
when OLD occurs 0 times and NEW occurs exactly once the replacement is already
in place and is reported as APPLIED-SKIPPED, not as a failure.  Any other
count is a hard failure and nothing is written.
"""
import hashlib
import io
import os
import sys

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")

HERE = os.path.dirname(os.path.abspath(__file__))
TARGET = os.path.join(HERE, "proposal-r2.md")

raw = open(TARGET, "rb").read()
print("PRE  %d B  sha1 %s" % (len(raw), hashlib.sha1(raw).hexdigest()))
text = raw.decode("utf-8")
assert "\r\n" not in text, "expected LF (matches proposal-r1.md and review-r1.md)"

# The ch05 line opens with U+201C and closes with U+201D.  Built from code
# points so this source stays ASCII and no escaping layer can eat them.
LQ, RQ = chr(0x201C), chr(0x201D)

R = []

# ---------------------------------------------------------------- 1. Source reading
R.append((
    "source-reading 3(a) paragraph: 3 citations crowded on one line",
    '''**Protocol 3(a) full-scan debt: UNDISHARGED, and nothing in this package assumes otherwise.** `reports/ledger.md` L11379 - "Protocol 3(a) literal full-scan debt remains pinned at ordinal 238 and UNDISCHARGED; the next boundary is 248, so ordinal 247 is NOT a boundary and one more integration reaches it." The gatekeeper's own statement of the condition is `proposals/352-composition-convention-clause/review-r1.md` L201 - "Two sequencing conditions before integration." and, on the review itself, "my review is not a full scan and is not a waiver." I re-verified the quoted ledger line at its current location rather than taking it on report; the counters line has since moved and now reads `reports/ledger.md` L11422 - "Counters: accepted=17, UNCHANGED."''',
    '''**Protocol 3(a) full-scan debt: UNDISHARGED, and nothing in this package assumes otherwise.**

`reports/ledger.md` L11379 - "Protocol 3(a) literal full-scan debt remains pinned at ordinal 238 and UNDISCHARGED; the next boundary is 248, so ordinal 247 is NOT a boundary and one more integration reaches it."

`proposals/352-composition-convention-clause/review-r1.md` L19 - "My ACCEPT below is a verdict on the mathematics of this package and is not a waiver, and it is not a full scan."

I re-verified the quoted ledger line at its current location rather than taking it on report. The counters line has since moved and now reads:

`reports/ledger.md` L11422 - "Counters: accepted=17, UNCHANGED."''',
))

# ---------------------------------------------------------------- 2. MAJOR-1 (iii)
R.append((
    "MAJOR-1 (iii): 2 citations crowded on one line",
    '''(iii) *Presupposed convention.* "the standard rule" carries a definite article while the package's own Task 1 establishes that none exists: `proposals/352-composition-convention-clause/proposal-r1.md` L459 - "The corpus states no pseudodifferential composition convention anywhere". Recomputed this round over all 30 files: `Kohn` 0, `Nirenberg` 0, `Kohn-Nirenberg` 0, `anti-Weyl` 0, `standard symbol` 1, `the standard rule` 0 (check V4). Meanwhile the corpus does name a competing convention 300 lines earlier at `chapters/appH-microscopic-proofs.tex` L4164 - "\\(\\sigma^\\mu=y^\\mu+\\epsilon a^\\mu\\) in the Weyl calculus of the constant block". Under the Weyl rule the correction is exactly half, so a reader who takes "the standard rule" to mean the calculus the book names would compute a different number and find the display wrong by a factor of 2.''',
    '''(iii) *Presupposed convention.* "the standard rule" carries a definite article while the package's own Task 1 establishes that none exists:

`proposals/352-composition-convention-clause/proposal-r1.md` L459 - "The corpus states no pseudodifferential composition convention anywhere"

Recomputed this round over all 30 files: `Kohn` 0, `Nirenberg` 0, `Kohn-Nirenberg` 0, `anti-Weyl` 0, `standard symbol` 1, `the standard rule` 0 (check V4). Meanwhile the corpus does name a competing convention elsewhere in the same file:

`chapters/appH-microscopic-proofs.tex` L4164 - "\\(\\sigma^\\mu=y^\\mu+\\epsilon a^\\mu\\) in the Weyl calculus of the constant block"

Under the Weyl rule the correction is exactly half, so a reader who takes "the standard rule" to mean the calculus the book names would compute a different number and find the display wrong by a factor of 2.''',
))

# ---------------------------------------------------------------- 3. rule-free route
R.append((
    "rule-free route: bare location ref, passage already quoted above",
    '''read off the corpus's own definition of the symbol at `chapters/appH-microscopic-proofs.tex` L4465. It involves no product rule''',
    '''read off the corpus's own definition of the symbol, quoted above under Target and status. It involves no product rule''',
))

# ---------------------------------------------------------------- 4. what is not claimed
R.append((
    "MAJOR-2 close: 2 bare location refs, both passages already quoted above",
    '''It is not a statement about the Weyl calculus the corpus names at `chapters/appH-microscopic-proofs.tex` L4164, where the correction is half as large. And the load-bearing unboundedness in the surrounding argument is the concentration step at `chapters/appH-microscopic-proofs.tex` L4639, which this package does not touch.''',
    '''It is not a statement about the Weyl calculus the corpus names elsewhere in the same file, quoted above under MAJOR-1, where the correction is half as large. And the load-bearing unboundedness in the surrounding argument is the concentration step, quoted in the Result section, which this package does not touch.''',
))

# ---------------------------------------------------------------- 5. MINOR-2
R.append((
    "MINOR-2: 2 citations crowded on one line",
    '''`proposals/352-composition-convention-clause/review-r1.md` L165 - "a standard quantization: it is not KN, not Weyl, not anti-KN, and it is not associative in the" is the round-1 assertion, quoted at `proposals/352-composition-convention-clause/proposal-r1.md` L279. The gatekeeper's re-test found''',
    '''The round-1 assertion is quoted by the gatekeeper at:

`proposals/352-composition-convention-clause/review-r1.md` L165 - "a standard quantization: it is not KN, not Weyl, not anti-KN, and it is not associative in the"

and it sits in the round-1 proposal at:

`proposals/352-composition-convention-clause/proposal-r1.md` L279 - "a standard quantization: it is not KN, not Weyl, not anti-KN, and it is not associative in the"

The gatekeeper's re-test found''',
))

# ---------------------------------------------------------------- 6. MINOR-3
R.append((
    "MINOR-3: 2 bare location refs with no paired quotes",
    '''They are U+2014 at `chapters/appH-microscopic-proofs.tex` L11199, and U+201C and U+201D at `chapters/ch05-lorentz-decomposition.tex` L360 (check V1).''',
    '''The three are:

`chapters/appH-microscopic-proofs.tex` L11199 - "\\emph{Variational rigidity of the frame-averaged decoupling locus.}"

`chapters/ch05-lorentz-decomposition.tex` L360 - "%s2%s is only a metric-sector target."

The appH line carries U+2014; the ch05 line carries U+201C and U+201D. Check V1 prints all three with their code points.''' % (LQ, RQ),
))

# ---------------------------------------------------------------- 7. Site 1 heading + anchor
R.append((
    "Site 1: heading citation shape removed, anchor made machine-checkable",
    '''### Site 1 - replaces `chapters/appH-microscopic-proofs.tex` L4466-4469

**Anchor, quoted boundary.** The block to be replaced occurs exactly once in PRE and is bounded on the left by the tail of L4465 and on the right by the remainder of L4469.

Replaced (PRE L4466-4469, 256 B):''',
    '''### Site 1 - the block to be replaced

**Anchor, quoted boundary.** The block occurs exactly once in PRE. Its first line is:

`chapters/appH-microscopic-proofs.tex` L4466 - "exactly of degree one in \\(y\\), and the composition \\(P_0^{-1}P_1\\) has the"

and it is bounded on the left by the tail of the preceding line and on the right by the remainder of its last line.

Replaced (PRE lines 4466-4469, 256 B):''',
))

# ---------------------------------------------------------------- 8. Site 2 heading + anchor
R.append((
    "Site 2: heading citation shape removed, anchor made machine-checkable",
    '''### Site 2 - replaces `chapters/appH-microscopic-proofs.tex` L4642-4645

**Anchor, quoted boundary.** Bounded on the left by `chapters/appH-microscopic-proofs.tex` L4641 - "Third, the obstruction sits on the composition, not on \\(P_1\\) alone. The" and on the right by the remainder of L4645 " Hence \\(T_1=P_0^{-1}P_1\\) obeys". Both joins verified.

Replaced (PRE L4642-4645, 279 B):''',
    '''### Site 2 - the block to be replaced

**Anchor, quoted boundary.** Bounded on the left by:

`chapters/appH-microscopic-proofs.tex` L4641 - "Third, the obstruction sits on the composition, not on \\(P_1\\) alone. The"

and on the right by the remainder of the fourth replaced line, " Hence \\(T_1=P_0^{-1}P_1\\) obeys". Both joins verified. Its first line is:

`chapters/appH-microscopic-proofs.tex` L4642 - "symbol of \\(P_0^{-1}\\) is \\(1/L(k)\\), which is \\(y\\)-independent, so every term"

Replaced (PRE lines 4642-4645, 279 B):''',
))

# ---------------------------------------------------------------- 9. stale passages
R.append((
    "stale passages: 2 bare location refs, both passages already quoted above",
    '''`proposal-r1.md` L279 (the associativity assertion) and L791 (the `\\nabla` count of 102) are now superseded by this file.''',
    '''The associativity assertion and the `\\nabla` count of 102 in the round-1 proposal are now superseded by this file.''',
))

# ---------------------------------------------------------------- 10. threshold
R.append((
    "threshold: second citation (L102) was inside the greedy capture, never checked",
    '''`scripts/payload_kit.py`'s `compile_cert` counts Overfull boxes **strictly above** `fail_pt`, while `scripts/build_check.py` L83 - "OVERFULL_FAIL_PT = 2.0" and L102 - "w2 = [o for o in overfull if o[0] >= 2.0]" fails on boxes at or above 2.0 pt.''',
    '''`scripts/payload_kit.py`'s `compile_cert` counts Overfull boxes **strictly above** `fail_pt`, while the build checker uses a different predicate. Its threshold is set at:

`scripts/build_check.py` L83 - "OVERFULL_FAIL_PT = 2.0"

and the filter that fails the build is:

`scripts/build_check.py` L102 - "w2 = [o for o in overfull if o[0] >= 2.0]"

which fails on boxes at or above 2.0 pt.''',
))

# ---------------------------------------------------------------- 11. sequencing
R.append((
    "sequencing conditions: bare location ref with no paired quote",
    '''Carried forward verbatim in substance from `proposals/352-composition-convention-clause/review-r1.md` L201:''',
    '''Carried forward verbatim in substance from `proposals/352-composition-convention-clause/review-r1.md` L201 - "Two sequencing conditions before integration."''',
))

fails = []
n_applied = n_skipped = 0
for name, old, new in R:
    n_old = text.count(old)
    n_new = text.count(new)
    if n_old == 1 and n_new == 0:
        text = text.replace(old, new, 1)
        n_applied += 1
        print("  OK    %s" % name)
    elif n_old == 0 and n_new == 1:
        n_skipped += 1
        print("  APPLIED-SKIPPED  %s  (already in place)" % name)
    else:
        fails.append("%s: old=%d new=%d, expected (1,0) or (0,1)" % (name, n_old, n_new))
        print("  FAIL  %s  (old %d, new %d)" % (name, n_old, n_new))

print("  -- %d applied, %d already in place, %d replacement(s) defined"
      % (n_applied, n_skipped, len(R)))

# the edited text must differ from the original when anything was applied, or
# the run is vacuous; if nothing was applied the file must already be patched.
if n_applied and text == raw.decode("utf-8"):
    fails.append("text unchanged: the splice is a no-op")
    print("  FAIL  text unchanged")
else:
    print("  OK    text state consistent with %d applied / %d skipped"
          % (n_applied, n_skipped))

# ---- self-check with the checker's own regexes -------------------------------
# Imported from the shared tool so the predicate cannot drift from it.  The
# bytecode guard is mandatory: without it Python writes a .pyc into the
# repository's scripts/ directory, which is a write outside this proposal
# folder.  It is git-ignored, so git status stays clean either way, but the
# tree must not be touched.
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.normpath(os.path.join(HERE, "..", "..", "scripts")))
import verify_pairs as vp  # noqa: E402


def mismatches(t):
    out = []
    for n, line in enumerate(t.split("\n"), 1):
        s = len(vp.SHAPED_RE.findall(line))
        p = len(vp.PAIR_RE.findall(line))
        if s != p:
            out.append((n, s, p))
    return out


post_bad = mismatches(text)
if post_bad:
    fails.append("lines where shaped != parsed: %s" % post_bad[:12])
    print("  FAIL  shaped/parsed mismatch on %d line(s): %s"
          % (len(post_bad), post_bad[:6]))
else:
    tot = sum(len(vp.SHAPED_RE.findall(l)) for l in text.split("\n"))
    print("  OK    every line has shaped == parsed (%d citation-shaped fragments)" % tot)

# teeth: the predicate must be able to fire at all.  On the first run it fires
# on the PRE text; on a re-run PRE is already clean, so the control is instead
# that the predicate fires on a synthetic crowded line.
pre_bad = mismatches(raw.decode("utf-8"))
if pre_bad:
    print("  CTRL-FIRED  the predicate flags %d PRE line(s), so it has teeth"
          % len(pre_bad))
else:
    synth = '`a/b.tex` L1 - "one" and `c/d.tex` L2 - "two"'
    if mismatches(synth):
        print("  CTRL-FIRED  PRE already clean; the predicate fires on a "
              "synthetic two-citation line, so it has teeth")
    else:
        fails.append("control: the predicate cannot fire on crowded citations")
        print("  FAIL  control could not fire")

if fails:
    print("\nFAILURES: %d" % len(fails))
    for f in fails:
        print("  - " + f)
    sys.exit(1)

if n_applied == 0:
    print("\nno change written (all %d replacements already in place)" % n_skipped)
    print("VERDICT: ALL OK (idempotent re-run)")
    sys.exit(0)

out = text.encode("utf-8")
open(TARGET, "wb").write(out)
print("\nPOST %d B  sha1 %s  (delta %+d B)"
      % (len(out), hashlib.sha1(out).hexdigest(), len(out) - len(raw)))
print("VERDICT: ALL OK")