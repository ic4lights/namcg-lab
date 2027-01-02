VERDICT: ACCEPT | MILESTONE: M3 | FLAGS: PRIOR-CLAIM-ERROR, AUTHOR-DECISION | PROGRESS: improving | OPEN: 0/0

## Verdict

ACCEPT. Round 3 applies exactly the two prose corrections I supplied in round 2, applies them
minimally, changes nothing else, and leaves the accepted payload byte-identical; proposal-r3 is
therefore a reviewed artefact and the package is integrable as specified.

## Source reading

Digest + targeted reads. I did not run `make_digest.py`; this pass needs no chapter-wide scan
because the artefact under review is a proposal file and the only manuscript-side question is
whether the working tree still holds the PRE pins, which I measured directly. Files read or
measured this round: `proposals/353-composite-metric-definition-coherence/review-r2.md`
(24603 B, sha1 `9865b73e21ae71f427142bfa07014ec91d4a87af` - matches the value in my tasking),
`proposal-r3.md` (113110 B, sha1 `06050a7e4ba05796ab44c9eeff8b5a908609aecc` - matches),
`proposal-r2.md` (113071 B, sha1 `56edd2194a44018efb31bb52e87e6805fc3d389b` - matches),
`proposal-r1.md`, `review-r1.md`, `census_353_r2.py`, `audit_353_r2.py`,
`check_353_r3_audit_delta.py`, `out-r2-census.txt`, `out-r2-cert.txt`, the five
`*.spliced.tex` POST files, `MILESTONE.md`, `scripts/payload_kit.py`, and the live
`chapters/ch01`, `ch02`, `ch03`, `ch04`, `figs/fig02-derivation-spine.tex`,
`frontmatter/notation.tex`, `namcg-book7.tex`. No file was unreadable.

## Claim under review

Not a mathematics claim. Proposal 353 is a statement-level coherence correction: eleven in-place
edits that stop four merged passages (ch01, ch02, ch03 and the notation table, plus the fig02
node) from attributing to Chapter 4 a vierbein definition that ch04 itself disowns at
`chapters/ch04-vierbein-emergence.tex` L51 and L131. Round 3 changes only the proposal's own
prose: N1 (a mis-pointed citation) and N2 (a literally false uniqueness claim about ch04).

**Status: not a critical-path problem.** Problems A and C keep the statuses quoted in the
problem-ledger appendix; this package derives nothing and closes nothing. The Repair I obstruction
is *relied on*, not re-derived, and the proposal discloses that reliance rather than hiding it.

## Checks performed

**r2 to r3 diff (direct).** `difflib` over the line arrays: 1514 lines in both files, exactly
**two** replace operations, at L551 and L1498, no insertions, no deletions. Byte delta +39,
which decomposes as +7 at L551 and +32 at L1498. Both changed lines lie outside the payload span
(L586-L806), so the payload cannot have moved.

**N1 (direct, character-exact).** My supplied block is `review-r2.md` L116-L118. All three lines
match `proposal-r3.md` L1496-L1498 **exactly**, including the three-space continuation indent.
The old text at r2 L1498 named `review-r1.md` L58, L67, L69 and L71; I re-read those four lines
and confirm they are the F1/F2/F3/F4 finding *headers*, not the per-file figures. The corrected
range is right on the merits, not merely on form: `review-r1.md` L60-L63 are the four per-file
prose bullets, L122-L125 are the corrected-snippet table rows, and `census_353_r2.py` L80/L85/L90/L95
record exactly those pairings as their `src` strings. I also performed the check the sentence now
asks for: `out-r2-census.txt` section (5) prints `disagreements: 0`, and its right-hand column
agrees with the figures at the cited lines. One scope note, not a defect: the fifth row
(`eq:naive-vierbein`, total 2) has no per-file breakdown in review-r1, and its total is carried at
`review-r1.md` L58, outside the L60-L63 range; `census_353_r2.py` L102 handles it through
`REVIEW_TOTALS_ONLY`. The sentence is about section (5)'s per-file column and the four-row range is
what it compares, so the citation is accurate for what it claims.

**N2 (direct).** The applied L551 begins with my 278-character supplied block **verbatim**
(verified `startswith` on the whitespace-normalised block), and the remaining 226 characters are
byte-identical to the corresponding r2 tail. Reverting the one clause in my block reproduces r2
L551 exactly (`startswith` True), which pins the edit to the single intended clause. Inside the
line, `difflib` reports the only change as `a raised index` -> `an index being raised`
(+7 characters). Nothing else in the line moved.

**On the wrapping question, which you asked me to judge.** The researcher's reading is the right
one, and I would have applied it the same way. My instruction was "replace the clause"; the block
I wrote was that clause in context, wrapped over three lines for readability inside a fenced block.
The target is a single 504-character line in a file whose convention is one paragraph per line
(13 lines exceed 400 characters; the longest is 1085). Re-wrapping would have split one paragraph
into three and changed the file's line structure for a purely cosmetic reason, and would have
invalidated the line-number anchors this proposal uses elsewhere. Applying the clause and keeping
the line whole is the minimal correct application. My block's wrapping was presentational; treating
it as normative would have been my error, not the researcher's.

**Substance of the corrected N2 claim (direct, and it now holds).** The old wording asserted that
L252 is "the only mention of a raised index in the chapter", which is falsifiable in one grep:
ch04 carries 54 raised-index notation sites (`\Phi^{IA}`, `\Phi^{A}{}_\mu`, `e^I{}_A`, ...). The
corrected wording asserts the narrower and true thing - that L252 is the only mention of the
*operation* of raising. I tested it beyond the original keyword scan: over ch04, `rais` matches
only L252; `lower`, `convention`, `upper index`, `index-raising`, `lift` and `dual` match nothing.
I also read L184 ("The inverse metric and inverse frame are defined in the usual way") and L252-L253
in context to check that no other passage raises an index by another name; it does not. The
corrected sentence is now true as written and its conclusion is unchanged.

**N3 (round 2, disclosure).** Still a disclosure, unchanged, and I confirm it is correctly stated
in the pack: `proposal-r3.md` L1080-L1083 orders step 2b before step 3 "because
`audit_353_r2.py` pass (E) compares the proposal's table against this script's capture", and L295-L296
says the same. No action required, as recorded in round 2.

**Payload unchanged (direct, independently of the orchestrator).** I located the payload span by
scanning for the *pair* of headings whose span is the 9019-character one, after confirming your
warning is real: `proposal-r2.md` and `proposal-r3.md` each contain **four** occurrences of
`## Proposed changes` and **four** of `## Verification scripts` (the prose re-describes the check
at L28, L1217, L1488-L1489). A first-occurrence search yields a 25-character span, which is the
false result. The correct pair is L586 to L807 in r2 and r3, and L415 to L636 in r1. All three
spans are 9019 characters / 9029 bytes with sha1
`e46310460db3694cad03888d8a2ce327b934b21a`. The 10-byte difference from the character count is
six non-ASCII characters, all in the payload's math. The eleven edits E1, E2, E3a, E3b, E4-E10 are
all present in the span, exactly the set accepted in round 2.

**Reproduction pack - deliberately NOT re-run.** The payload span is byte-identical across r1, r2
and r3, and every pack step reads either the payload, the manuscript, or the shipped captures. A
pack result therefore cannot have changed between r2 and r3; re-running it would cost wall-clock
and add no information. I say this explicitly rather than leaving it implied. What I did run,
because it reads the *proposal prose* that did change:

- `python -I check_353_r3_audit_delta.py` - PASS, with its positive control firing (an injected
  known citation is matched by both regexes, so the 0-0 delta is not vacuous). Changed lines
  [551, 1498]; `CITE_RX` 142 -> 142, `SHORT_RX` 67 -> 67, neither matches a changed line, neither
  changed line is a table row.
- `audit_353_r2.py` re-pointed at `proposal-r3.md` by loading the module and overriding `TARGET`
  (I did not edit the file): **rc=0, PASS**. 144/144 full citations verified against live bytes;
  101 shorthand tokens covered, 0 uncovered; 288 controls, 0 spurious passes; negative control OK;
  census agreement cell-by-cell; F1/F2/F3 corrections present and every round-1 wording occurrence
  framed.
- `python -I scripts/payload_kit.py selftest` - PASS, 23 positive controls fired.

**Integration state (direct).** All five targets still hold their PRE pins: ch01 17268 B / 398
CRLF, ch02 23859 B / 585, ch03 38966 B / 934, fig02 1226 B / 41, notation 1681 B / 35. ch04 is
untouched at 19928 B, sha1 `8900666d5e0f35f59fab493ae64da8e7884b6f11`. All five POST certificates
are present and match the payload table exactly (`57aa90e9...`, `f7e43854...`, `814c74e6...`,
`dfb8c2f2...`, `731c5cf8...`). `git status` shows `chapters/appH-microscopic-proofs.tex` modified
by another chain and **nothing** written under `chapters/`, `figs/` or `frontmatter/` by this
package: the integrator stopped, as it should have. I confirmed the M3-triggering text is still
live and uncorrected - ch02 L123-L124 still reads "It is the definition that Chapter~4 must earn",
ch03 L925-L926 still reads "Chapter~4 defines the emergent vierbein as the condensate gradient",
and `frontmatter/notation.tex` L18 still glosses `e^A_\mu` as
`\(\langle\partial_\mu\Phi^{IA}\rangle\)`.

**Compile certificate.** Not re-run. It is a function of the five spliced POST files, whose sha1s
I verified match the certificate's recorded values; `out-r2-cert.txt` reports rc=[0,0,0,0],
0 undefined references, 0 Overfull \hbox above 2pt (max 0.245pt), 734 pages, and all seven text
probes present. The right-margin question is settled by that scan and cannot have changed, since
the payload is byte-identical.

## Findings

**No blocking findings. No major findings. No new minor findings.**

**N1 (round 2, MINOR) - RESOLVED.** Applied exactly; see Checks performed. Required action: none.

**N2 (round 2, MINOR) - RESOLVED.** Applied exactly and minimally; the corrected claim is now
true and I verified it against a broader scan than the one that found the defect. Required
action: none.

**Round-1 F1, F2, F3, F4 - all still resolved in r3.** The payload is byte-identical to the round
I verified them against, and `audit_353_r2.py` pass (F) re-confirms on r3 that the three findings
are visibly corrected, that 8 required strings are present, and that all occurrences of the
round-1 wordings are framed as round-1 wording rather than asserted. F4 remains a disclosure.

**Nothing was reopened.** The researcher closed both outstanding items and introduced no new text
beyond them.

## Scope of what is established

- **Established, verified by me this round:** the r2-to-r3 diff is exactly two single-line prose
  changes; N1 and N2 are applied exactly and minimally and the applied text says what I intended;
  the corrected N2 claim is true under a scan wider than the one that found the original defect;
  the corrected N1 citation points at lines that really carry the cited figures; the payload span
  is byte-identical across r1/r2/r3 under the correct heading pair; the eleven edits are the set
  accepted in round 2; the five PRE pins and five POST certificates hold; ch04 is untouched; the
  audit passes on r3 with its controls firing; the integrator wrote nothing.
- **Conditional / not derived here:** nothing new. This package derives nothing. The Repair I
  obstruction is relied on and disclosed, not re-derived.
- **Still OPEN:** Problems A and C keep their ledger statuses. The promotion of the constant vacuum
  to a spacetime-dependent profile remains posited, not derived (ch04 L395-L397); a corrected
  Repair I frame remains unresolved (ch04 L148-L149).
- **Avenues that could still favour the infrared / full-GR derivation** (ranked, per the
  2026-10-15 directive), unchanged from round 2 and not advanced by this package: (1) the Repair-I
  correction ch04 L148 says needs "additional background tensors or an independent coframe" - the
  upstream gating step for Problem C and the only route that would turn the abandoned prescription
  into a constructed frame; (2) discharging the posited spacetime-dependent profile in Repair II
  (ch04 L395-L397), which Problem A's dictionary consumes; (3) the bilocal composite-frame mechanism
  at `sec:status-C`. Within this package's exact hypotheses, the one relaxation that would change
  its conclusion is the Repair-I obstruction itself: a constructed Lorentz-equivariant linear
  contraction of `d\Omega` into `V \otimes V` would make "repair the typing" a live option. Nothing
  here or in ch04 L143-L146 supports one, and the proposal does not claim one.
- **Emergence:** preserved. Nothing in this package makes the metric or spacetime fundamental or
  non-emergent; ch04, which owns the core definition, is never opened for writing.

**Milestone M3, carried forward.** `MILESTONE.md` trigger 3 applies on the honest reading: the
three merged passages named above are still wrong and still live, and this package is the
correction. I verified trigger 4 and 5 do not apply - no status, priority or completion label is
added, removed or changed anywhere in the package, and no core definition or scope statement moves.
The round-1 counter-argument still stands and the author may judge the item routine, as covered by
"dimensional or sign corrections to non-load-bearing text"; M3 is reported because the trigger text
says so, not because I am claiming more than a statement-level coherence fix.

**On the integrator's write scope - technical facts only, restated.** Two of the five targets,
`frontmatter/notation.tex` and `figs/fig02-derivation-spine.tex`, are outside `chapters/`. Both
are genuinely in the compiled book (`namcg-book7.tex` carries `\include{frontmatter/notation}`;
`chapters/ch01-geometrogenesis.tex` L247 carries `\input{figs/fig02-derivation-spine.tex}`), both
corrections are correct and minimal, and `payload_kit.py` L360 copies and compiles `chapters`,
`bib`, `figs` and `frontmatter` into the out-of-repo certificate, so both are covered by it.
Front matter is additionally text-probe verified; fig02 is build-verified rather than text-probe
verified, for the pdftotext reason `cert_353_r1.py` records. **I am not resolving the scope
question and I do not bless or rebuke any reading of hard rule 4.** Whether the integrator may
write outside `chapters/` remains with the author, as recorded in round 2. The integrator was
right to stop, and stopping cost nothing: the tree is clean on all five targets and the package is
ready to integrate the moment that question is answered.

## Recommended disposition

**Integrate as specified.** The eleven edits are correct, minimal, pinned and compile-verified, and
the two prose corrections are now in place, so proposal-r3 is the artefact of record. No further
revision round is needed on this package. The only thing standing between this package and
integration is the author's answer on the write-scope question, which is not mine to resolve.

## Corrected snippet

None. Both round-2 corrections are applied; no new physics and no new assumption is introduced
anywhere in r3.

Relevant paths: `C:/Users/redgi/Projects/namcg-lab@gpu/proposals/353-composite-metric-definition-coherence/proposal-r3.md`,
`C:/Users/redgi/Projects/namcg-lab@gpu/proposals/353-composite-metric-definition-coherence/proposal-r2.md`,
`C:/Users/redgi/Projects/namcg-lab@gpu/proposals/353-composite-metric-definition-coherence/review-r2.md`,
`C:/Users/redgi/Projects/namcg-lab@gpu/proposals/353-composite-metric-definition-coherence/review-r1.md`,
`C:/Users/redgi/Projects/namcg-lab@gpu/proposals/353-composite-metric-definition-coherence/check_353_r3_audit_delta.py`,
`C:/Users/redgi/Projects/namcg-lab@gpu/chapters/ch04-vierbein-emergence.tex`,
`C:/Users/redgi/Projects/namcg-lab@gpu/frontmatter/notation.tex`,
`C:/Users/redgi/Projects/namcg-lab@gpu/figs/fig02-derivation-spine.tex`,
`C:/Users/redgi/Projects/namcg-lab@gpu/scripts/payload_kit.py`.
