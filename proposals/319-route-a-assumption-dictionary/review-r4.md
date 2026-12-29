VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: RESEARCHER-DECISION | PROGRESS: improving | OPEN: 0/0

OPEN is blocking/major per the standing contract: 0 blocking, 0 major. **2 minor findings remain open** (F4, F5). F4 is the item the originator flagged and asked me to adjudicate; F5 is a defect in **my own round-3 snippet R1**, applied verbatim by the originator as required. Neither touches mathematics.

## Verdict

Round 4 applies R1/R2/R3 verbatim and correctly, adds no new mathematics, and leaves the central negation textually unchanged and re-verified; two minor locator defects remain, each closable by a mechanical substitution needing no new physics.

## Source reading

**Digest + targeted reads. No full scan claimed.** The digest was not read and `make_digest.py --check` was not relied on (vacuous on this dirty tree). The package is `STRUCTURAL` and touches a scope statement, so rule 3(c) applies; I used the accepted substitute. The protocol-3(a) literal full scan remains **UNDISCHARGED**, re-pinned to ordinal 230. No unreadable files.

Read in full: `proposal-r4.md`, `review-r3.md`, `register_r4_hashes.txt`, `check_319.py`, `MILESTONE.md` (re-read for STEP 8), and both register versions by diff. Targeted reads: `chapters/appH-microscopic-proofs.tex` L12-26, L7694-7707, L7772-7801, L7810-7873, plus a `\paragraph`/blank-line boundary map over L7800-7890.

**Anchor re-pin (STEP 6), direct.** appH sha256 `5be30a0035bd9fbe4273b8cfdeb64edf296c691954a805bcd52b66d70e221a2a`, 1,797,401 bytes, CRLF 10792, bare LF 0, no BOM - **exactly the item-229 POST pin**. Modified vs HEAD is the expected pre-existing integration state; package 319 did not touch it.

## Claim under review

Package 319 is a `STRUCTURAL - author only` record of a bounded negation for Problem A route (a): under (H1) exact unital product preservation, (H2) product-level consumption with the unit in the class, (H3a)/(H3b) remainder type and (H4) `Pf Theta != 0`, obstruction legs (i)-(iv) force `A = 0`, so the printed left action `eq:Dmu-Phi` is not reproducible in the class; plus an O1-O5 decomposition of the route-(a) Missing step (appH L3516-3523) and a separate kinetic-sign datum (section 5).

Current ledger status, quoted verbatim from appH L15-24 (read directly; line 16 independently checked):

```
Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label.
Completion: PROGRAMME CONDITIONAL. The target is the Problem~A item
of Section~\ref{sec:ch17-done}: Assumption~\ref{ass:dictionary}
derived, or the chains of the other critical-path problems re-derived
without invoking it. Neither is achieved; ... A scope-limited Presentation-B model may retain
Assumption~\ref{ass:dictionary} and claims no derivation from the
matrix model.
```

**Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL**, scope qualifier retained verbatim. The package quotes it correctly (L131-135) and recommends **None** (L834-839). No emergent-to-fundamental drift: "fundamental" occurs only at L23 ("no option below makes them fundamental") and the quoted ch03 clause at L620 ("This definition adds no fundamental metric").

## Checks performed

**Reproduction pack first.** `python -I check_319.py` in the proposal folder: **45 PASS, TOTAL FAILURES: 0, EXIT=0**, stderr empty, stdout byte-identical to `check_319_r4_output.txt` (`24d7b8ce...`, 3757 bytes), which is byte-identical to the r1/r2/r3 output files. No DEAD control: pin, 25 label, 4 anchor and 10 phrase checks all fired positive. The script is read-only over `chapters/` and holds no mathematics.

**Shared tooling.** `python scripts/payload_kit.py selftest` -> `SELFTEST PASS (23 positive controls fired)`, EXIT=0. `payload_kit cert`, `citecheck.py` and the margin build check are genuinely N/A - I verified rather than accepted this: no `payload_*.tex`, no generator, no spliced file, no `.tex` in the folder; `bib/namcg.bib` unmodified and absent from git status; no manuscript edit proposed (L675). `apply_319r4.py` was not run (it writes; read-only rule) and outputs are reproducible from the hashes below.

**Audit trail (STEP 2), hashes recomputed directly**, all matching `register_r4_hashes.txt`: `proposal-r1.md` `ee88ca46...`/36204, `proposal-r2.md` `3d61b06f...`/59463, `proposal-r3.md` `5e1d3f1b...`/72016 (all byte-identical to their reviewed states); register pre-r4 `06e68d5a...`/9786 and post `3be7226c...`/10597; `core-register-319.pre-r3.md` `f8c4d7fa...`/8826 still pinned; `review-r3.md` `cd8903c9...`/17203; `check_319.py` `fe2c912e...`/4676.

**r3 -> r4 diff.** `diff -u` plus a whitespace-insensitive token diff (10546 -> 11953 tokens, 76 non-equal opcodes). Every opcode is R1/R2/R3, bookkeeping, or one of the two re-wraps. **No new mathematics, assumption or derivation step.** The central negation is confirmed unchanged two ways: all three fenced blocks (Result 3 quote, hypothesis class, Conclusion) are **byte-identical** r3 vs r4, and the token diff has a single equal run covering the whole of section 3 - hypothesis class, legs (i)-(v), Conclusion, "What is NOT excluded", ranked relaxations.

**STEP 3 finding 1 (R1) closed; new cite verified against the current tree.** appH L7698-7701 is the covariant-completion scope statement, so `appH L7700` is not a shift site now; the old cite is gone from the body. L7775 opens the eta-contracted-candidate paragraph and L7799 closes it (blanks at L7774/L7800): **`L7775-7799` exact**. The tangent-index shift sentence runs mid-L7778 to mid-L7782: **`L7778-7782` exact**. 302's historical cite is correctly framed as accurate against the pre-integration tree. R1 present verbatim (count 1, section 4).

**STEP 3 finding 2 (R2) closed.** R2 present verbatim (count 2: live note L334-336 plus its change-map quote L30). The bare phrase survives only at L30 as the quoted *before* text. Its own pointer is correct - the disambiguation sits at L434-437, inside `### 3.` (L347-499). The sentence is true under this package's numbering: leg (iii) is the rank-4 nondegenerate locus and leg (v) is "(rank-4 background only)".

**STEP 3 finding 3 (R3) closed.** L76 and L101-102 both correct: the Per-class applicability note is at L318-345 under `### 2. Obligation ledger` (L308); legs and relaxations are in section 3. Register row 3 and Flags block corrected.

**Full internal-pointer audit (my own check).** I enumerated all 30 `section N` sites in `proposal-r4.md` and both in the register against the actual headers (L296 `### 1.`, L308 `### 2.`, L347 `### 3.`, L500 `### 4.`, L550 `### 5.`, L564 `### 6.`, L573 `### 7.`). All are correct except **L272**. The originator's flag was exhaustive for its class.

**STEP 5 regressions.** r1 F1-F4 and m1-m5, r2 M1 and m2-m6 all still closed, with direct evidence at L366/376/390/599 (F1/F2), L95/273/278/602/476 (F3), L117/121/282/289/989 (F4), L96-97/273/602 (m1), L66/71/303/588 and untouched L80 (m2), L508-509 (m3), L66 (m4), L864-868 (m5), register header note (m6), L383/L431 and L88-92 (M1). The r3->r4 diff touches none of them. No manuscript edit, no payload, no label change; retirement/redaction list empty.

**Not verified / not required.** No external fetch was needed: no citation beyond manuscript-internal labels and two records already integrated (Kontsevich at appH L170; the A_{4,12} reference at appH L178). I did not run the writing helper scripts.

## Findings

**F4. minor. `proposal-r4.md` L272**, register-delta row 3, Class column - the item the originator flagged (recorded at L764-769 and L956-960). *Adjudication: the flag was correct; the item needs correction.* The Per-class applicability note is at L318-345, inside `### 2.`, yet Result 1 (L76), Result 2 (L101-102), the O5 ledger row (L316, "see 'Per-class applicability' below") and the corrected register row 3 all point to section 2. Leaving "section 3" makes the proposal contradict itself and the register it summarises. The originator was right not to invent text outside a supplied snippet. *Action: S1.*

**F5. minor. The R1 follow-on-routes locator under-covers, and L240 asserts a false tree boundary.** This originates in **my own r3 snippet R1**; the originator applied it verbatim as required, so it does not count against its conduct or PROGRESS.

(a) *Live cite, L535*: "with the follow-on routes at L7816-7840". I mapped the block directly this round: the `\paragraph{Integrable frames and indefinite gauge kinetic terms (conditional; not closure).}` header is L7816-7817; L7818-7821 announces "**Two** further routes"; route 1 is **L7823-7840**; route 2 is **L7842-7852**; a closing statement under the same heading is **L7854-7867**; blank L7868; next `\paragraph` L7869. The block is **L7816-7867**, so `L7816-7840` contains only the header, the announcement and the *first* route. Since R1 names the routes in the plural, the locator omits half its referent - and the omitted route (an indefinite Killing-form quadratic kinetic term for a non-compact tangent group, signature (3,3)) is substantive for assessing option alpha.

(b) *False statement, L240*: "L7816 opens 'Integrable frames and indefinite gauge kinetic terms' and **the paragraph ends at L7840**" - false; the block runs to L7867. The recorded read range (L236) was L7816-7840, so this could not have been established and should not have been asserted. The Source-reading record must be trustworthy. *Action: S2-S8.* The other four `L7816-7840` occurrences (L29 x2, L236, L770) record a genuinely read range, so they are kept but annotated with the r4 extension, so no two locations state different ranges for the same passage.

**Non-finding, no action required.** L839's "no label change is proposed anywhere in this package or in round 2" is an r2 wording residue, but it is *true* (weaker than "any round"). I flag false or misleading statements, not under-stated true ones - which is why F4/F5 are findings and this is not.

No blocking findings. No earlier finding reopened.

## Scope of what is established

- **DERIVED, bounded, within the exact hypothesis class (unchanged, re-verified textually identical).** Under (H1), (H2), (H4), legs (i)-(iv) force `A = 0`, so `eq:Dmu-Phi` is not reproducible in the class. Leg (v) additionally needs the background isotropy `Theta(v)^T Theta(v) = l^2 r^2 I`, which `Pf Theta != 0` does not imply, and holds only at the rank-4 background; the no-semiclassical-suppression statement is scoped there and is NOT available on the rank-2 fuzzy-sphere subclass.
- **(H3c) is a corpus-absence clause, not a theorem**; the two conclusion types are separately stated and not interchangeable.
- **CORPUS-ABSENCE only** for O1-O5: the ledger records what the corpus does and does not supply; it is not a derivation. O5 is obstructed/unformulable in both supplied classes on different bases, expressly not one uniform theorem. The O3 verdict is an absence claim over the corpus at the pinned tree state, not a proof that no dynamical continuum limit exists.
- **CONDITIONAL / datum**: the kinetic-sign clause (section 5) is a datum inside the real quadratic transfer class; A-303-1 does not authorise the orientation flip.
- **OPEN**: Problem A remains OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL with its scope qualifier intact. Nothing is integrated and no label changes. Route (a) is bounded *within the class only*; nothing outside (H1)-(H4) is excluded.
- **Avenues that could still favour the route-(a) derivation, ranked** (unchanged, since the mathematics is unchanged): (1) weaken (H1) from exact unital product preservation to preservation up to a controlled remainder - the hypothesis the legs actually consume and the one 302's (H)/(W)/(C)/(Err) partials touch; most promising, since it attacks the gating hypothesis rather than the corpus; (2) enlarge the field content so a Presentation-A carrier of `Phi^I{}_A` with a left action exists (alpha / R1) - the only route that *supplies* O5 rather than obstructing it, and the existing gated frontier edge `A.route-a.core-ebar-Thetabar-coupling-via-Phi`, now that A-302-1/A-302-2 are ruled; (3) re-read the connection in the adjoint sense and accept the representation datum (beta / R2); (4) drop (H4) and work on the degenerate locus, where leg (ii) survives but the suppression identity does not. Option gamma is not a relaxation: it is the already-adopted A-302-1 R0.
- **Not established**: that route (a) is dead; that the route-structure gap is a demonstrated inconsistency; that the O3 verdict is an impossibility proof; that the negation reaches any class outside (H1)-(H4).

## Recommended disposition

**Revise (two mechanical locator corrections), then the package is ready for the author.** The mathematics needs no further work and the r3 finding stands. Apply S1-S8 verbatim; none adds physics, an assumption or a derivation step, and each is ASCII with unchanged character length wherever re-wrap is not needed (markdown, so no right-margin or build obligation).

Both findings are recording-accuracy fixes in a non-manuscript decision-grade record, so they return to the researcher under `RESEARCHER-DECISION`, not the author. Independently, a `STRUCTURAL - author only` package stops for the author before integration, and the author merges.

**Loop-management note for the orchestrator (not a mathematical finding).** `MILESTONE.md` sets `MAX_ROUNDS` to 4 revision rounds without `ACCEPT`, extendable by up to 4 more only while `PROGRESS` is `improving`. This is round 4 and PROGRESS is `improving`, so an extension is available with a recorded reason; alternatively both edits fold into the author hand-off with my `ACCEPT` conditional on them. I am **not** waiving either finding.

**Milestone: none** (assessed fresh against a re-read `MILESTONE.md`). Trigger 1: nothing new is derived; legs (i)-(v) are integrated results (appH L670-674, L8168-8169) synthesised under an explicit hypothesis class. Trigger 2: the underlying no-gos are already integrated, so this is the routine "restatements with sharper scope" class and rules out nothing beyond its stated hypotheses. Trigger 3: no `PRIOR-CLAIM-ERROR` - the stale `appH L7700` cite lives in un-integrated proposal records (302's `proposal-r3.md` L383 / `review-r3.md` L118, and 319's own r1-r3 files), not in merged manuscript text, and 302's substance survives at the current tree with only its locator moved; the F5 range error likewise sits in an unmerged review artefact. Trigger 4: no label change. Trigger 5: no core change proposed, nothing integrated, no manuscript scope statement altered. The open item is the alpha/beta/gamma/delta choice, a `MILESTONE.md` **stop condition, not a trigger**.

**Flags: `RESEARCHER-DECISION`, unchanged.** No `LABEL-CHANGE-PROPOSED`, no `AUTHOR-DECISION`, no `BREAKTHROUGH` (a recording correction is not a verified advance), no `SME-CONSULT` (no literature question is load-bearing).

## Corrected snippet

No new physics, no new assumption, no new derivation step; every substitution is a locator correction or a status-of-the-record update. `proposal-r4.md` is pure ASCII (0 non-ASCII characters); all replacement text below is ASCII. Apply in file order.

**S1 (F4).** L272, replace
```
(proposal 319 negation; per-class basis in section 3) |
```
with
```
(proposal 319 negation; per-class basis in section 2) |
```
Same length; no re-wrap.

**S2 (F5a).** L535, replace
```
  follow-on routes at L7816-7840; 302 cites this as appH L7700, which was accurate against
```
with
```
  follow-on routes at L7816-7867; 302 cites this as appH L7700, which was accurate against
```
Same length; no re-wrap.

**S3 (F5).** L29, replace
```
with the follow-on routes at L7816-7840; 302 cites this as appH L7700, which was accurate against the pre-integration tree)"
```
with
```
with the follow-on routes at L7816-7867; 302 cites this as appH L7700, which was accurate against the pre-integration tree)" [range corrected at r4 from L7816-7840: the block opened at L7816 runs to L7867, its two follow-on routes being at L7823-7840 and L7842-7852]
```

**S4 (F5).** L29, replace
```
The line numbers inside R1 were re-verified this round by a targeted read of appH L7698-7701, L7775-7782, L7799 and L7816-7840. The matching
```
with
```
The line numbers inside R1 were re-verified this round by a targeted read of appH L7698-7701, L7775-7782, L7799 and L7816-7840, extended at the gatekeeper's r4 verification to L7816-7867. The matching
```

**S5 (F5).** Replace lines 236-240
```
  `chapters/appH-microscopic-proofs.tex` L7698-7701, L7775-7782, L7799 and L7816-7840
  (targeted read-only, to confirm the line numbers inside snippet R1 against the current tree:
  L7700 sits inside the covariant-completion scope statement; the eta-contracted-candidate
  paragraph opens at L7775 and the tangent-index shift sentence spans L7778-7782; L7816 opens
  "Integrable frames and indefinite gauge kinetic terms" and the paragraph ends at L7840).
```
with
```
  `chapters/appH-microscopic-proofs.tex` L7698-7701, L7775-7782, L7799 and L7816-7840, and
  the gatekeeper's r4 verification L7816-7867 (targeted read-only, to confirm the line
  numbers inside snippet R1 against the current tree: L7700 sits inside the covariant-
  completion scope statement; the eta-contracted-candidate paragraph opens at L7775 and the
  tangent-index shift sentence spans L7778-7782; L7816 opens "Integrable frames and
  indefinite gauge kinetic terms", that block runs to L7867, and its two follow-on routes
  are at L7823-7840 and L7842-7852).
```

**S6 (F5).** L757, replace
```
  shift-symmetry passage sits at appH L7775-7799 / L7816-7840. The r3 gatekeeper adjudicated
```
with
```
  shift-symmetry passage sits at appH L7775-7799 / L7816-7867. The r3 gatekeeper adjudicated
```
Same length; no re-wrap.

**S7 (F4 + F5).** Replace lines 766-770
```
  "flagged rather than fixed" note is updated accordingly. One further stale pointer of
  the same class as finding 3 was found and is NOT corrected (no text invented): the
  register-delta table row 3 above still reads "(proposal 319 negation; per-class basis in
  section 3)" and should read "section 2"; it is flagged for the gatekeeper rather than
  edited, because it was not in a supplied snippet. The line numbers inside R1 were
```
with
```
  "flagged rather than fixed" note is updated accordingly. One further stale pointer of
  the same class as finding 3 was found and flagged rather than corrected at round 4 (no
  text invented): the register-delta table row 3 read "(proposal 319 negation; per-class
  basis in section 3)". The r4 gatekeeper confirmed that it needs correction, supplied the
  wording "per-class basis in section 2", and it is corrected in this round. The line
  numbers inside R1 were
```
Then, on the following line (770's remainder), replace
```
  re-verified by a targeted read of appH L7698-7701, L7775-7782, L7799 and L7816-7840.
```
with
```
  re-verified by a targeted read of appH L7698-7701, L7775-7782, L7799 and L7816-7840; the
  gatekeeper's r4 verification extended that last range to L7816-7867.
```

**S8 (F5).** Replace lines 953-960
```
- **Both items flagged rather than fixed at r3 are now fixed, and one new item is flagged
  rather than fixed.** The r3 gatekeeper adjudicated both r3 flags and supplied the
  corrections, so r3 item (a) (the 302 shift-symmetry line cite) is closed by snippet R1 and
  r3 item (b) (the residual leg-numbering ambiguity in the per-class applicability note) is
  closed by snippet R2, both verbatim. **Newly flagged, not fixed (no text invented):** the
  register-delta table row 3 above still reads "(proposal 319 negation; per-class basis in
  section 3)"; that is the same stale-pointer class as r3 finding 3, it was not in a supplied
  snippet, and it should read "section 2". The gatekeeper should confirm or supply wording.
```
with
```
- **Both items flagged rather than fixed at r3 are now fixed, and the one item flagged at
  r4 is fixed on the r4 gatekeeper's supplied wording.** The r3 gatekeeper adjudicated both
  r3 flags and supplied the corrections, so r3 item (a) (the 302 shift-symmetry line cite)
  is closed by snippet R1 and r3 item (b) (the residual leg-numbering ambiguity in the
  per-class applicability note) is closed by snippet R2, both verbatim. **Flagged at r4,
  fixed on the gatekeeper's wording:** the register-delta table row 3 read "(proposal 319
  negation; per-class basis in section 3)", the same stale-pointer class as r3 finding 3;
  the gatekeeper confirmed it and supplied "per-class basis in section 2", applied in this
  round. The gatekeeper's r4 verification also corrected the follow-on-routes locator in R1
  from L7816-7840 to L7816-7867: the block opened at L7816 runs to L7867, with its two
  follow-on routes at L7823-7840 and L7842-7852.
```

**S9 (F5).** L925, replace
```
  cites (appH L7775-7799, L7778-7782, L7816-7840) are the current-tree sites of the
```
with
```
  cites (appH L7775-7799, L7778-7782, L7816-7867) are the current-tree sites of the
```
Same length; no re-wrap.

After S1-S9, every locator in the package names a real current-tree site, no two locations state different ranges for the same passage, and the Source-reading record is accurate. No re-derivation is required on receipt, since the mathematics is untouched.

Relevant paths:
- `C:/Users/redgi/Projects/namcg-lab@gpu/proposals/319-route-a-assumption-dictionary/proposal-r4.md`
- `C:/Users/redgi/Projects/namcg-lab@gpu/proposals/319-route-a-assumption-dictionary/review-r3.md`
- `C:/Users/redgi/Projects/namcg-lab@gpu/proposals/319-route-a-assumption-dictionary/core-register-319.md`
- `C:/Users/redgi/Projects/namcg-lab@gpu/proposals/319-route-a-assumption-dictionary/core-register-319.pre-r4.md`
- `C:/Users/redgi/Projects/namcg-lab@gpu/proposals/319-route-a-assumption-dictionary/register_r4_hashes.txt`
- `C:/Users/redgi/Projects/namcg-lab@gpu/proposals/319-route-a-assumption-dictionary/check_319.py`
- `C:/Users/redgi/Projects/namcg-lab@gpu/proposals/319-route-a-assumption-dictionary/check_319_r4_output.txt`
- `C:/Users/redgi/Projects/namcg-lab@gpu/chapters/appH-microscopic-proofs.tex`
- `C:/Users/redgi/Projects/namcg-lab@gpu/MILESTONE.md`