# apply_r2_edits.py - item 231 round 2: applies the review-r1 required
# revisions (F1, F2, F5, F3 record-keeping) to proposal-r2.md as exact
# once-only replacements. proposal-r1.md is NOT touched.
#
# Run:  python -I apply_r2_edits.py      (from the proposal folder)
# Every replacement asserts its anchor occurs EXACTLY ONCE before editing;
# the script is idempotent-refusing (a second run fails the count asserts).
import hashlib, sys

PATH = "proposal-r2.md"
raw = open(PATH, "rb").read()
print("PRE  sha1", hashlib.sha1(raw).hexdigest(), "bytes", len(raw))
b = raw.decode("utf-8")

NEW_SCRIPT_SHA1 = "f2b3ca0b0e40385b303efea415f1d6ab07d9e640"

edits = []

# ---------------------------------------------------------- E0: title + r2 header
edits.append((
r'''# Proposal 231-f-emergent-op-discharge, round 1

## Result
''',
r'''# Proposal 231-f-emergent-op-discharge, round 2

## Round 2 revisions (response to review-r1)

Word-only corrections per `review-r1.md` (ACCEPT WITH REQUIRED REVISIONS);
no new physics, no extra assumptions, no change to any claim or conclusion -
the Theorem and all four per-relaxation verdicts stand unchanged.
`proposal-r1.md` is preserved byte-unchanged for the gatekeeper's diff; this
file is that copy with the following edits, applying the review's
"Corrected snippet" text word-for-word with only math-notation markup
adapted to this document's conventions (`\(...\)`, backticks,
`\mathcal C_B`).

- **F1 (MAJOR) - applied at 2 locations** (the review names "Sec 5.3 /
  Prop 1 display, Result item 2"): the Sec 5.3 Prop 1 statement and Result
  item 2 now carry the corrected polynomial-form statement (every
  world-tensor structure in the symbol is a product of `g^{(0)}` (and
  `\delta`); equivalently the symbol is a polynomial in
  `g^{(0)\mu\nu}p_\mu p_\nu` with coefficients built from scaffold
  curvature invariants and grammar scalars; for the given second-order
  kinetic term the degree-2 part is `Z(x)g^{(0)\mu\nu}p_\mu
  p_\nu+O(p)`; operators generated at higher loop order contribute
  higher-degree parts of the same polynomial form; no world-tensor
  structure beyond products of `g^{(0)}` (and `\delta`) occurs at any
  derivative order). The overstated degree-2 display "at top derivative
  order" is gone from both locations.
- **F2 (MAJOR) - applied at 3 locations.** (a) "Proposed changes"
  rationale (a): the false containment/subset rationale ("linear
  composite-metric fluctuations under (C5)") replaced by the
  compatibility-by-definitional-boundary statement (the displayed
  scaffold/regulator/gauge-fixing/vacuum hypotheses specialise (C3)/(C6)/
  (C4); the fourth hypothesis - a composite-metric fluctuation that is a
  fixed linear function of the components of `\Phi` - is not a C_B clause,
  because it presupposes the identification-level definition of the
  composite metric, which lies outside the grammar (C7; verdict (iv));
  the displayed class is therefore C_B plus that identification plus a
  linearity restriction, not a literal subset; no contradiction arises:
  the displayed curvature claim is a statement about generated operators
  and is subsumed by the Theorem, and the identification is
  assumption-level in both settings). (b) Result item 3: "This
  generalizes the displayed no-go (...) to the full relaxation class"
  replaced by "This extends the displayed no-go's conclusion about
  generated operators beyond the hypotheses its displayed proof uses
  (...)" (snippet verbatim, plus the displayed-paragraph pointer appH
  L5077-5098 retained from the r1 sentence as a second citation in the
  same parenthesis - meaning-preserving). (c) Consistency extension
  beyond the two locations the review names: the "Special instructions"
  re-check bullet "**The containment claim**" repeated the corrected
  subset claim and is rewritten in the corrected compatibility framing;
  flagged for gatekeeper confirmation.
- **F5 (MINOR) - applied.** Sec 5.2 Lemma 1 statement: after "World
  indices are contracted pairwise only through `g^{(0)}` or `\delta`",
  added the density-construction clause (constructions from
  `\sqrt{-g^{(0)}}` and `\epsilon^{\mu\nu\rho\sigma}`, e.g. theta-type
  terms, are likewise grammar-clean scaffold data and carry no tie).
- **F3 (MINOR, script) - applied.** `verify231_r1.py`: the verbatim
  duplicate Check A block (prior-version lines 212-287; the second
  identical definition shadowed the first - dead code, output
  unaffected) removed, round-2 header note added, `__pycache__` residue
  deleted. Pre-dedup bytes preserved as `verify231_r1_prededup.py.bak`
  (sha1 `15b6dbbf...`); new script sha1 `f2b3ca0b...`. Fresh re-run:
  `ALL CHECKS PASS (47 pass / 0 fail)`, 13/13 controls FIRED, exit 0, and
  the captured output is byte-identical to the round-1 output (sha1
  `b51495a8...` unchanged) - mechanical confirmation that the removed
  block was dead code.
- **F4 - no action (per dispatch).** Orchestrator note about the scout
  report (Problems A/B conflation in `reports/sme-scout-20261215-1733.md`);
  not a defect of this package; `reports/` not edited.

No status/priority/completion label changes; none proposed. Disposition
remains RECORD-ONLY (no payload, no `chapters/` edit); sub-step (a)
remains consumed manuscript content, not re-proposed.

## Result
'''))

# ---------------------------------------------------------- E1: F1, Sec 5.3 statement
edits.append((
r'''**Statement.** For any \(S\in\mathcal C_B\), any background satisfying (C3)-
(C4), any redefinition satisfying (C5), and any order of the formal series
under (C6), the principal symbol of the 1PI two-point function of the
fluctuation is
\(\sigma_2(x,p)=Z(x)\,g^{(0)\mu\nu}p_\mu p_\nu+O(p)\), where \(Z\) is a scalar
function built from `Tr`/`\delta` structures and background data only. No
world-tensor structure beyond products of \(g^{(0)}\) (and \(\delta\)) occurs
at top derivative order.
''',
r'''**Statement.** For any \(S\in\mathcal C_B\), any background satisfying (C3)-
(C4), any redefinition satisfying (C5), and any order of the formal series
under (C6), every world-tensor structure in the symbol of the 1PI two-point
function of the fluctuation is a product of \(g^{(0)}\) (and \(\delta\)):
equivalently, the symbol is a polynomial in \(g^{(0)\mu\nu}p_\mu p_\nu\)
with coefficients built from scaffold curvature invariants and grammar
scalars (`Tr`/`\delta` structures and background data). For the given
second-order kinetic term, the degree-2 part of the symbol is
\(Z(x)\,g^{(0)\mu\nu}p_\mu p_\nu+O(p)\); operators generated at higher loop
order contribute higher-degree parts of the same polynomial form. No
world-tensor structure beyond products of \(g^{(0)}\) (and \(\delta\))
occurs at any derivative order.
'''))

# ---------------------------------------------------------- E2: F1, Result item 2
edits.append((
r'''   arbitrary field redefinitions with scaffold-built coefficients - the principal
   symbol of the `\Phi`-fluctuation 1PI two-point function is

   `\sigma_2(x,p) = Z(x)\,g^{(0)\mu\nu}p_\mu p_\nu + O(p),`

   with `Z` a scalar built only from `Tr`/`\delta` structures and background
   data ("conformally scaffold"). Tree level is exact rational algebra
''',
r'''   arbitrary field redefinitions with scaffold-built coefficients - every
   world-tensor structure in the symbol of the `\Phi`-fluctuation 1PI
   two-point function is a product of `g^{(0)}` (and `\delta`): the symbol
   is a polynomial in `g^{(0)\mu\nu}p_\mu p_\nu` with coefficients built
   from scaffold curvature invariants and grammar scalars, and for the
   given second-order kinetic term its degree-2 part is

   `\sigma_2(x,p) = Z(x)\,g^{(0)\mu\nu}p_\mu p_\nu + O(p),`

   with `Z` a scalar built only from `Tr`/`\delta` structures and background
   data ("conformally scaffold"); operators generated at higher loop order
   contribute higher-degree parts of the same polynomial form. Tree level
   is exact rational algebra
'''))

# ---------------------------------------------------------- E3: F2, Result item 3
edits.append((
r'''This generalizes the
   displayed no-go (appH L5077-5098, whose hypotheses are a flat scaffold,
   scaffold-rotation-preserving regulator/gauge fixing, a rotation-invariant
   vacuum and background, and composite-metric fluctuations that are "a fixed
   linear function of the components of `\Phi`", appH L5066-5069) to the full
   relaxation class, and gives verdicts on its four named relaxations
   (appH L5070-5075):''',
r'''This extends the
   displayed no-go's conclusion about generated operators beyond the
   hypotheses its displayed proof uses (flat scaffold, rotation-preserving
   regulator/gauge fixing, rotation-invariant vacuum, linear
   composite-metric fluctuation; appH L5066-5069; displayed paragraph appH
   L5077-5098): the grammar argument never uses flatness, rotation
   invariance, or linearity, and the displayed proof's
   composite-metric-fluctuation hypothesis is not inherited into
   `\mathcal C_B`, which does not define a composite metric at all. It
   gives verdicts on its four named relaxations (appH L5070-5075):'''))

# ---------------------------------------------------------- E4: F2, Proposed changes rationale
edits.append((
r'''Rationale: (a) every displayed passage consumed above stays correct - the
displayed no-go's class (flat scaffold, rotation-preserving regulator/gauge
fixing, rotation-invariant vacuum/background, linear composite-metric
fluctuation; appH L5066-5069) is a specialisation of `\mathcal C_B`
(flat scaffold under (C3), rotation-preserving regulator/gauge fixing under
(C6), rotation-invariant vacuum under (C4), linear composite-metric
fluctuations under (C5)), so the Theorem's curvature statement strictly
generalises the displayed L5089-5092 claim and no contradiction arises; the
''',
r'''Rationale: (a) every displayed passage consumed above stays correct - the
displayed no-go's hypotheses on the scaffold, regulator, gauge fixing and
vacuum (flat scaffold; rotation-preserving regulator/gauge fixing;
rotation-invariant vacuum and background) are specialisations of
`\mathcal C_B` clauses (C3), (C6), (C4); its fourth hypothesis - a
composite-metric fluctuation that is a fixed linear function of the
components of `\Phi` (appH L5066-5069) - is not a `\mathcal C_B` clause,
because it presupposes the identification-level definition of the composite
metric, which lies outside the grammar (C7; verdict (iv)). The displayed
class is therefore `\mathcal C_B` plus that identification plus a linearity
restriction, not a literal subset of `\mathcal C_B`. No contradiction arises:
the displayed curvature claim (appH L5089-5092) is a statement about
generated operators and is subsumed by the Theorem's curvature statement,
and the identification is assumption-level in both settings (Sec. 5.4
definitional boundary); the
'''))

# ---------------------------------------------------------- E5: F2, gatekeeper containment bullet
edits.append((
r'''- **The containment claim**: displayed no-go class is a specialisation of
  `\mathcal C_B` clause-by-clause (flat scaffold/(C3), rotation-preserving
  regulator and gauge fixing/(C6), rotation-invariant vacuum/(C4), linear
  composite-metric fluctuation/(C5)); and that the Theorem's curvature
  statement strictly generalises appH L5089-5092 rather than contradicting it.
''',
r'''- **The compatibility claim** (rewritten per review-r1 F2; the prior
  containment/subset wording is withdrawn): that the displayed no-go's
  scaffold, regulator, gauge-fixing and vacuum hypotheses are
  specialisations of `\mathcal C_B` clauses (C3), (C6), (C4), but its
  linear composite-metric-fluctuation hypothesis is not (it presupposes
  the identification-level composite metric, outside the grammar per C7
  and verdict (iv)); that the displayed class is `\mathcal C_B` plus that
  identification plus linearity, not a literal subset; and that the
  Theorem's curvature statement subsumes appH L5089-5092 (both concern
  generated operators; the identification is assumption-level in both
  settings, Sec. 5.4) rather than contradicting it.
'''))

# ---------------------------------------------------------- E6: F5, Lemma 1 clause
edits.append((
r'''scalar profile functions of (i)-(ii). World indices are contracted pairwise
only through \(g^{(0)}\) or \(\delta\); no term contains a coframe \(e^A_\mu\)
''',
r'''scalar profile functions of (i)-(ii). World indices are contracted pairwise
only through \(g^{(0)}\) or \(\delta\) (density constructions built from
\(\sqrt{-g^{(0)}}\) and the Levi-Civita tensor \(\epsilon^{\mu\nu\rho\sigma}\),
e.g. theta-type terms, are likewise grammar-clean scaffold data and carry no
tie); no term contains a coframe \(e^A_\mu\)
'''))

# ---------------------------------------------------------- E7: Verification scripts bullets
edits.append((
r'''- `verify231_r1.py` (sha1 `15b6dbbf36cd506a9f62aa7d56807fde4acb7cd7`) - the
  verification script, REVISED this round. The prior-run partial script
  (Check A only) had an inverted positive-control polarity: its
  `expect_fail` recorded PASS exactly when the real audit did NOT fire, so
  controls A-CTRL1..4 reported FAIL precisely when the audit correctly caught
  each injected wrong term. The revision replaces it with `expect_fire`
  (control PASSES iff the real check fires on the injected wrong object) and
  implements Checks B-E per the item plan. Original bytes preserved as
  `verify231_r1_partial_orig.py.bak` (sha1
  `654c576dc8e7bcc42d0f34beecf988019f4abaa9`).
- `verify231_r1_output.txt` (sha1 `b51495a8acb0fe928af17c26c742d4cdf1238cbf`)
  - the captured green run of the revised script.
''',
r'''- `verify231_r1.py` (sha1 `''' + NEW_SCRIPT_SHA1 + r'''`) - the
  verification script, DE-DUPLICATED this round (review F3): the verbatim
  duplicate of the Check A block (prior-version lines 212-287; the second
  identical definition shadowed the first - dead code, output unaffected)
  was removed and a round-2 header note added. Pre-dedup bytes preserved as
  `verify231_r1_prededup.py.bak` (sha1
  `15b6dbbf36cd506a9f62aa7d56807fde4acb7cd7`; supersession discipline). The
  round-1 revision had replaced the prior-run partial script (Check A only),
  which had an inverted positive-control polarity: its `expect_fail`
  recorded PASS exactly when the real audit did NOT fire, so controls
  A-CTRL1..4 reported FAIL precisely when the audit correctly caught each
  injected wrong term; the revision replaced it with `expect_fire` (control
  PASSES iff the real check fires on the injected wrong object) and
  implemented Checks B-E per the item plan. The partial script's original
  bytes are preserved as `verify231_r1_partial_orig.py.bak` (sha1
  `654c576dc8e7bcc42d0f34beecf988019f4abaa9`).
- `verify231_r1_output.txt` (sha1 `b51495a8acb0fe928af17c26c742d4cdf1238cbf`)
  - the captured green run, re-captured after the round-2 de-duplication.
  The fresh run's output is byte-identical to the round-1 run (same sha1):
  `ALL CHECKS PASS (47 pass / 0 fail)`, 13/13 controls FIRED, exit 0 -
  mechanical confirmation that the removed block was dead code.
'''))

# ---------------------------------------------------------- E8: gatekeeper script bullet
edits.append((
r'''- **The script's positive controls**: run `python -I verify231_r1.py` and
  confirm `ALL CHECKS PASS (47 pass / 0 fail)`, 13 `FIRED` controls, and the
  sha1 of the script matches `15b6dbbf...`. Note the prior partial run's
  controls had inverted polarity (recorded in the script header and
  "Verification scripts"); the revision is the one to test.
''',
r'''- **The script's positive controls**: run `python -I verify231_r1.py` and
  confirm `ALL CHECKS PASS (47 pass / 0 fail)`, 13 `FIRED` controls, and the
  sha1 of the script matches the round-2 de-duplicated value `f2b3ca0b...`
  recorded under "Verification scripts". The round-2 edit removed only the
  verbatim duplicate Check A block and the fresh output is byte-identical
  to the round-1 output, so the 47/0 and 13-FIRED invariants are
  unchanged. Note the prior partial run's controls had inverted polarity
  (recorded in the script header and "Verification scripts"); the
  de-duplicated revision is the one to test.
'''))

# ---------------------------------------------------------- E9: process note
edits.append((
r'''This round supersedes nothing: there is no prior review
in this folder, and the prior run left no manuscript-bound text.
''',
r'''This round responds to `review-r1.md`
(ACCEPT WITH REQUIRED REVISIONS, findings F1-F5): `proposal-r1.md` is
preserved byte-unchanged for the diff; the F1/F2/F5 corrections recorded
under "Round 2 revisions" supersede the flagged r1 text; no round of this
item left any manuscript-bound text (RECORD-ONLY throughout), and F4
requires no action here.
'''))

# ---------------------------------------------------------- E10: Decisions Taken additions
edits.append((
r'''6. **Script revision discipline.** The partial prior-run script was preserved
   byte-exact as `verify231_r1_partial_orig.py.bak` before the in-place
   revision; both sha1 hashes are recorded above (supersession-bytes memory).
''',
r'''6. **Script revision discipline.** The partial prior-run script was preserved
   byte-exact as `verify231_r1_partial_orig.py.bak` before the in-place
   revision; both sha1 hashes are recorded above (supersession-bytes memory).
7. **Round-2 corrections spliced verbatim (F1/F2/F5).** Applied the
   gatekeeper's Corrected-snippet text word-for-word, adapting only
   math-notation markup to this document's conventions. Two documented,
   meaning-preserving extensions: (i) Result item 3 keeps the
   displayed-paragraph pointer appH L5077-5098 that the r1 sentence
   carried, as a second citation inside the same parenthesis; (ii) the
   Result-item-2 and "Special instructions" instances of the F1/F2 claims
   were corrected alongside the locations the review names, because
   leaving them would keep the overstated display and the false subset
   claim in the record. Rejected alternatives: editing only the named
   locations (leaves stale contradictory text in the same record) and
   re-phrasing freely (deviates from the accepted snippet).
8. **F3 executed as in-place de-duplication with supersession bytes.** The
   pre-dedup script was preserved as `verify231_r1_prededup.py.bak` before
   overwriting `verify231_r1.py`; both sha1 hashes are recorded under
   "Verification scripts". The fresh re-run's output is byte-identical to
   the round-1 output (sha1 `b51495a8...` unchanged), which is the
   mechanical proof that the duplicate block was dead code; the 47/0 and
   13-control invariants are unaffected. `__pycache__` residue deleted.
9. **F4: no action.** Per dispatch, the scout-report Problems-A/B
   conflation is an orchestrator note outside this package; `reports/` was
   not touched.
'''))

# ---------------------------------------------------------- E11: Milestone round-2 update
edits.append((
r'''would apply only if the covariant-completion structural option below were
pursued, which this package does not do.

## Status-label recommendation
''',
r'''would apply only if the covariant-completion structural option below were
pursued, which this package does not do.

**Round-2 update.** The gatekeeper resolved this candidate as NOT firing
(review-r1, "Milestone assessment"): the no-go's conclusion coincides with
the manuscript's own displayed observation and discharge clause, so the
new content is a class-precise formalisation plus per-relaxation routing
verdicts; the package is RECORD-ONLY (the manuscript record at appH
L5070-5075 is unchanged; nothing author-level moves); and the all-orders
step is machine-checked at tree level only. No milestone is claimed for
this round; the review notes trigger 2 would be revisited only if the
closure verdicts were later integrated into the manuscript or the
induction hardened into a full theorem with the F1 display corrected.

## Status-label recommendation
'''))

# ---------------------------------------------------------- apply
for k, (old, new) in enumerate(edits):
    n = b.count(old)
    assert n == 1, "edit %d: anchor count %d (expected 1); first 80 chars: %r" % (k, n, old[:80])
    b = b.replace(old, new)
    print("edit %d applied (anchor unique)" % k)

out = b.encode("utf-8")
open(PATH, "wb").write(out)
print("POST sha1", hashlib.sha1(out).hexdigest(), "bytes", len(out))

# ---------------------------------------------------------- post-assertions
gone = ["at top derivative order",
        "This generalizes the",
        "strictly generalises",
        "is a specialisation of",
        "REVISED this round",
        "the captured green run of the revised script",
        "This round supersedes nothing",
        "sha1 of the script matches `15b6dbbf...`",
        "- **The containment claim**",
        "linear composite-metric\nfluctuations under (C5)"]
present = ["round 2\n\n## Round 2 revisions",
           "occurs at any derivative order",
           "This extends the",
           "not a literal subset of",
           "carry no\ntie",
           "DE-DUPLICATED this round",
           NEW_SCRIPT_SHA1,
           "**Round-2 update.**",
           "byte-identical",
           "The compatibility claim"]
ok = True
for g in gone:
    if g in b:
        print("STALE STILL PRESENT:", repr(g[:60])); ok = False
for p in present:
    if p not in b:
        print("MISSING NEW TEXT:", repr(p[:60])); ok = False
print("POST-ASSERTIONS:", "PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)