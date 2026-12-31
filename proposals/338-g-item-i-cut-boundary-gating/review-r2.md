VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: none | PROGRESS: improving | OPEN: 0/0

## Verdict

The round-1 corrections are applied correctly and the package is mathematically sound — the F1 sentence is now verbatim the corrected snippet and is grounded in the integrated 325/326 record, F2 and F3 are closed, and every mechanical claim reproduces under my own re-run — but the proposal's stale-passage claim (`proposal-r2.md` L268-269, "Stale passages elsewhere: none.") is incomplete at this insertion site: a second superseded record sits ~108 lines above the anchor, inside the same Problem G section, and the package never names it.

## Source reading

**Digest + targeted reads. No full scan performed.** Protocol 3(c) is not triggered: the payload is one additive structural-data paragraph that changes no definition, no assumption, no scope statement and no status passage (it closes with the existing scoped sentence "Problem~G remains open and PROGRAMME CONDITIONAL.", identical to the 336 and 337 integrations). 3(a) and 3(b) do not apply (no fifth integrated item, no milestone verdict). `python scripts/make_digest.py --check` printed `DIGEST CURRENT`; `dirty-chapters: yes` alone does not trigger a scan. No file was unreadable.

Read in full: `proposals/338-g-item-i-cut-boundary-gating/{proposal-r1.md, proposal-r2.md, review-r1.md, diff_r1_r2.txt, payload_src_r2.tex, make_payload_338_r2.py, verify_corpus_audit.py, verify_corpus_audit_r1.py, out-generate-r2.txt, out-cert-r2.txt, verify_corpus_audit_output_r2.txt}`. Read by range: `chapters/appH-microscopic-proofs.tex` L1-30 (Problem A ledger label), L3550-3759 (325 payload L3557-3634, 326 payload L3636-3700, Problem A Missing step L3702-3732, route-(a) supply verdicts L3734-3735), L5986-5989 (`ass:emergent-op`), L9930-10144 (Problem G ledger label L9985-9991, Bounded obstruction L10015-10040, missing steps L10089-10100, 336 L10105-10106, 337 L10108-10134, anchor L10136, relative-entropy paragraph L10137-10141); `chapters/ch06-entanglement-equilibrium.tex` L115-194; `chapters/ch17-agenda.tex` L488-517 and L700-774; `reports/ledger.md` records for items 325, 326, 336, 337; `reports/graph/frontier.yaml`; `proposals/326-a-darboux-lift-relaxation/proposal-r2.md` (stale-passages note).

## Claim under review

Round 2 is a correction round, not a new claim. Its three assertions:

1. **Determinations (carried from r1, unchanged).** Missing step (i) of Problem G — a derivation, not a retained dictionary, of the Presentation-A boundary-cut / ∂M identification under which the cut entropy becomes the local density `eq:Sent-exp` — is not derivable within the current core: it requires `ass:dictionary` discharged (Problem A), a discharge of `ass:emergent-op` (cut-region-to-maximal-slice identification, recorded in the corpus as "assumed and not derived, and its discharge is part of Problem~F"), a discharge of `ass:lorentzian` (time-slice reading), or a derived identification. The bounded determination is that the supplies are not available within-core.
2. **F1 correction (new in r2).** The payload's algebra-supply sentence now reads, verbatim: "the Presentation-A algebra of Definition~\ref{def:rhoD} is constructed on nonconstant backgrounds only at first order in the background gradient within the Darboux class, and that construction reaches neither the state prepared by the background dynamics, nor general non-Darboux backgrounds, nor orders beyond the first, nor the identification sub-problem of the missing step; constructing the algebra in general, with its slice, canonical momenta, state and centre, is the first sub-problem of Problem~A route~(b) and is not constructed."
3. **F2 correction (new in r2).** The claim classification splits the superseded ch06 characterisation into three separately tiered bullets rather than one.

**Original target (Problem G, `chapters/appH-microscopic-proofs.tex` L9987-9991, verbatim):** "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL." **Dependent upstream problem (Problem A, L15-17, verbatim):** "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL." Chapter 17 `sec:ch17-done` (L700-774) confirms the critical-path set A, B, C, D1, E, F, G-derived, N, with "Problems~H, I, and J are optional within their stated scopes." No status, priority or completion label is changed, and none is recommended (`proposal-r2.md` L401-402: "None. ... No label edit is made or recommended.").

## Checks performed

**Reproduction pack (re-run by me, first, as required).** `python -I -B verify_corpus_audit.py` from the proposal folder → `TOTAL CHECKS: 45 | FAILURES: 0`, `AUDIT PASSED`, exit 0. Output is **line-for-line identical** to the shipped `verify_corpus_audit_output_r2.txt` (diff = 0 lines). The 45 checks decompose as 16 needle checks (14 `support`, 2 ch06 `record`-tier), 7 label-defined checks, 2 anchor checks, 4 payload-ref checks, 1 F1 guard, 4 proposal/payload byte-identity checks, 5 splice round-trip checks, 6 self-test negative controls.

**Shared tooling (author-approved 2026-11-29).** `python -I -B scripts/payload_kit.py selftest` → `SELFTEST PASS (23 positive controls fired; splice/replace/bib invariants hold)`. I re-ran `pk.check_payload` in memory (no write): `payload guards: CLEAN`, all 22 `CTRL-FIRED` lines reproduced, `payload ends with closer: True`, `closer_token count: 1`, `escape-survival diff: none`, and the injected `\partial`→CR+"artial" positive control `FIRED` (item-144 escape-eating guard has teeth). No DEAD control.

**Generator + splice (independently recomputed by my own code, not taken from the pack).** PRE = working-tree `chapters/appH-microscopic-proofs.tex`, sha1 `bec0a084a92cd1b5a61dc4af9dfb07407267faf8`, 1,825,906 B, 11,016 CRLF lines. INS from `payload_src_r2.tex` (LF, sha1 `e60d0f531194d36598ce3b834d9bc1a16f329596`, 1,563 B) → CRLF, sha1 `d3d886c38386192b0a765d304daecc9fb51451d4`, 1,568 B, CRLF=3. POST sha1 `359c2219411f38a47a99b99af3e929c70187b301`, 1,827,474 B. Anchor at PRE line 10136 → POST line 10139. POST byte accounting: 1,825,906 + 1,568 = 1,827,474 ✓. **My computed POST is byte-identical to the shipped `appH-spliced-r2.tex`.**

**Compile certificate (re-run by me out-of-repo, both probes).** `payload_kit.py cert` into a scratch tree outside the repo → `CERT PASS`, rc=[0,0,0,0], 0 undefined citations, 0 undefined references, 0 multiply defined, bibtex Warning-- 0, `Overfull hbox: total 1, > 2.0pt 0, max 0.245pt`, 716 pages / 4,974,693 bytes, both probes found (count 2 each), `git diff --check rc=0`, trailing-space control FIRED, scratch trees removed. Identical to the shipped `out-cert-r2.txt` and to the recorded baseline: **no new Overfull \hbox above 2pt**.

**F1, byte-exact.** The round-1 corrected snippet occurs verbatim inside the payload body (607 chars, exact match). None of the three superseded round-1 strings survive: `selection-based` (0 occurrences in the payload), `not of the algebra` (0), `the slice, the momenta and the state on nonconstant backgrounds, and with them the algebra, are not constructed` (0).

**Corpus grounding of the corrected sentence (independent re-derivation of the dependency, not a re-run of the researcher's script).** appH L3561-3562: the Presentation-A algebra of `def:rhoD` *is* constructed on nonconstant backgrounds at first order in the background gradient within the Darboux class. L3627-3633: the scope list, ending "and they do not derive Assumption~\ref{ass:dictionary}, and close nothing in Problem~A". L3638-3641: "with no selection input". L3659-3661: selection inputs "buy canonicity ... and not constructibility". L3694-3698: restated scope. L3711-3714: route-(b) sub-problem 1 = constructing that algebra with its slice, canonical momenta, state and centre. L3725-3727: Problem G requires the cut/∂M identification without `ass:dictionary`. The corrected sentence is therefore an accurate compression of the integrated record; the gating conclusion (i) → Problem A follows from L3725-3727 plus the `ass:emergent-op` record at L5988-5989.

**F2.** `proposal-r2.md` L198-214 now carries three separately tiered bullets: the constructed lift ("established", appH L3557-3562, L3638-3641); its scope limits ("established", appH L3627-3633, restated L3694-3698); and the ch06 sentence as "established as a record of what ch06 says, NOT established as a current fact about the corpus". The ch06 text at L162-164 and L169-170 was read and does say what the bullet records.

**Propagation (the three places the researcher flagged).** Result item 1 (L57-64), Research Step 3 (L140-169), Remaining open step (L411-424) all read in full and re-checked against the corpus line references they cite. Step 3's quotation of appH L3627-3633 is verbatim. No new claim, no new assumption, no new equation.

**Labels and anchor.** All six labels cited by the payload (`ass:emergent-op`, `ass:lorentzian`, `def:rhoD`, `eq:Sent-exp`, `sec:ch6-modular`, `sec:status-A`) are defined exactly once (`eq:Sent-exp` ch12 L147; `sec:ch6-modular` ch06 L123; `ass:emergent-op` ch08 L288; `ass:lorentzian` ch04 L328; `def:rhoD` ch06 L176; `sec:status-A` appH L13). The payload introduces no `\label` and no `\cite`. The full anchor `\paragraph{Relative entropy of a cut state against a Gaussian reference (verified building block; input tier).}` occurs **exactly once** in the working tree, immediately after the 337 paragraph ending at L10134 — placement correct. Needle uniqueness re-confirmed: `is assumed and not derived`, `which is gated by Problem~A`, `therefore depends on Problem~A`, `not of the algebra`, `on nonconstant backgrounds it is not` each exactly once in appH; `selection-based` zero times in appH (it lives in ch06).

**Diff fidelity.** `diff_r1_r2.txt` is a faithful git diff of r1→r2. My `difflib` regeneration differs in exactly one rendering: `proposal-r1.md` ends **without** a trailing newline at the line "  `ass:lorentzian` is discharged, or that the G chain is closed.", so git must emit `-X` / `\ No newline at end of file` / `+X` (the old file's last line lacks `\n`, the new file has `X\n` plus following content), while `difflib` on `splitlines()` sees it as unchanged context. That accounts for the whole 339-vs-337 line difference; every content line matches.

**Citations.** No `\cite` in either round and no BibTeX change, so `citecheck.py` is not applicable. Nothing to verify externally.

**Not verified by me:** nothing material. The certificate's page count and overfull statistics are the kit's own measurements, which I reproduced.

## Findings

**F1-r2 — minor (required, documentation-only). Location:** `proposals/338-g-item-i-cut-boundary-gating/proposal-r2.md` L268-269, and the author/orchestrator handoff at L389-395.
**Finding.** The package claims "Stale passages elsewhere: none. The 337 insertion already records 'gated by Problem A'; this paragraph does not contradict it, it consolidates the dependency chain." It checks the 337 neighbour (L10108-10134) but not the other neighbour in the same section. `chapters/appH-microscopic-proofs.tex` **L10021-10028**, inside the same Problem G ledger section and ~108 lines *above* the anchor at L10136, carries the identical superseded characterisation that round-1 F1 removed from the payload:
- L10022-10023: "on nonconstant backgrounds it is not constructed" (unqualified; "it" = the algebra);
- L10027-10028: "Section~\ref{sec:status-A} records, under a selection taken as an input and for coordinate matrices within Hilbert--Schmidt distance of a Darboux tuple, a first-order construction of a commuting dressing of the Jordan operators and of its joint projections, **not of the algebra**".

Both are superseded by the integrated 325/326 lift (appH L3561-3562; L3638-3641 "with no selection input"). This is the *second* of the two stale records that 326's M3 finding named — 326's r2 recorded both under "Stale passages elsewhere (notes only; NO replacement proposed)" as "ch06 L165-170" and "appH L9959-9962" (now L10021-10028), with no manuscript edit to either. Greps of `proposal-r2.md` for `10021`, `10022`, `10027`, `10028`, `9959`, `9962`, `not of the algebra`, `Bounded obstruction` all return zero hits.
**Reason.** After integration the Problem G section will carry, 108 lines apart, the accurate payload statement and the superseded L10021-10028 statement, with nothing reconciling them; a reader or a later dispatch on Problem G can take L10028's "not of the algebra" as current. The round-1 F1 standard was "do not integrate a paragraph contradicting the 325/326 record"; here the payload is on the accurate side and the defect is inherited, so this is a bookkeeping omission rather than a mathematical error — but the proposal's own account of the insertion neighbourhood is incomplete, and its handoff names only ch06.
**Required action.** Amend L268-269 to name appH L10021-10028 as the second deferred stale record alongside ch06 L162-170, state that both were flagged by 326's M3 and deferred (a ch06/appH status-section edit triggers protocol 3(c)), and add it to the author bookkeeping handoff. **Proposal document only: no payload change, so the shipped certificate, splice hashes and 45-check audit remain valid and need no re-run.**

**F2-r2 — minor (non-gating, observational; carried unchanged from r1, not raised in round 1). Location:** `proposal-r2.md` L401-402.
**Finding.** The status recommendation normalises Problem A's priority to "CRITICAL PATH", dropping the ledger's qualifier. The appendix reads, verbatim, "Priority: CRITICAL PATH **for the matrix-derived label**" (appH L16-17).
**Reason.** Per the review protocol the scope qualifier must not be normalised away. Since the package recommends no label edit, there is no manuscript effect; I record it only so the verbatim qualifier is on the record.
**Required action.** None required. Noted for accuracy.

**Not findings.** (a) The pre-existing staleness of ch06 L162-170 and appH L10021-10028 is *not* a PRIOR-CLAIM-ERROR: the 325/326 paragraphs are correct, and 326 explicitly deferred both edits with a recorded rationale; round 1 handled the ch06 instance the same way ("Note for the author, not a finding against 338"). (b) F4's declination is legitimate — round 1 marked it "optional ... Not gating", the declination preserves byte-identity with the certified text, and the convention (one scoped closer) is satisfied. (c) The claim that item (i) gates missing steps (iii) and (iv) is sourced: appH L10125 and L10133 record (i)→(iii) directly, and the 337 ledger's ranked-avenues record states "(i) ... upstream gate for (iii), (iv) and the matrix-derived G route"; verified in round 1 and unchanged. (d) Bullet 3 of the claim classification cites L3557-3562 (325, which *does* take the selection as an input) alongside L3638-3641 (326, which removes it) for "with no selection input"; the combined record as it now stands in the corpus supports the sentence, and the payload itself does not mention selection. Not a finding.

## Scope of what is established

**DERIVED and established (corpus facts, verified by me against the appendix):** the first-order Darboux-class lift of 325/326 — the Presentation-A algebra of `def:rhoD`, its slice, cut, momenta, lifted state and centre, constructed on nonconstant backgrounds at first order in the background gradient, with no selection input; and its stated scope limits (not the state prepared by the background dynamics, not general non-Darboux backgrounds, not orders beyond the first, not the identification sub-problem, `ass:dictionary` not derived, "close nothing in Problem~A").

**Established as a bounded determination (this package's contribution):** missing step (i) of Problem G is not dispatchable within-core — the required supplies (`ass:dictionary` discharged, `ass:emergent-op` discharged, `ass:lorentzian` discharged, or a derived cut/∂M identification) are all outside the current core, and `ass:emergent-op`'s discharge is itself recorded as part of Problem~F. This is a *scope-limited* negative result. It holds only within the stated hypotheses: the Presentation-A dictionary route, the current core's supply list, and the (iii)/(iv) dependency chain as recorded at appH L10125/L10133 and in the 337 ledger.

**PROGRAMME-CONDITIONAL, still OPEN.** Problem G: "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL." Problem A: "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL." Nothing in this package moves either label, and per the no-closure rule the bounded determination does not close G or A.

**Still open, ranked (relaxations that could still favour the infrared / full-GR derivation).** 338 closes avenue (1) as *not dispatchable within-core*; it does not close it as a research direction. Ranking unchanged from round 1, re-verified against the current appendix:
1. **Most promising — advance Problem A route-(b) sub-problem 1 beyond the first-order Darboux class** (appH L3711-3714): a construction reaching the state prepared by the background dynamics and general non-Darboux backgrounds would simultaneously weaken the `ass:emergent-op` and `ass:lorentzian` dependencies and move the (i) gate. This is now the *only* route that improves (i) from inside the core, and 338's own analysis points at it.
2. **Author-held route (a)** — discharge `ass:dictionary` directly (Problem A's own completion condition, ch17 L743-746).
3. **Discharge `ass:emergent-op` / `ass:lorentzian`** without a full algebra construction (Problem F-side; would relax the gating hypotheses rather than the target).
4. **B, C, D1, N** — independent critical-path items whose closure does not depend on (i).

**Author bookkeeping (carried, not requested by 338):** the deferred 326-M3 stale-record edit has **two** sites — ch06 L162-170 *and* appH L10021-10028 — and the second is in the Problem G section that 338 inserts into. Whichever chain eventually fixes it should fix both in one protocol-3(c) pass.

## Recommended disposition

**Integrate as-is after the one documentation revision.** The payload text needs no change: it is byte-identical to the certified `payload_src_r2.tex`, its guards are CLEAN with 22 fired controls plus the escape-survival control, my independent splice reproduces POST `359c2219…` / 1,827,474 B exactly, and my own out-of-repo certificate returns CERT PASS with `> 2.0pt 0` overfull boxes. The integrator must nonetheless re-verify the PRE pin (`bec0a084a92cd1b5a61dc4af9dfb07407267faf8`, 1,825,906 B) and the anchor's uniqueness against the tree at integration time, since `chapters/appH-microscopic-proofs.tex` is currently dirty with the 337 insertion (uncommitted `@@ -10101,0 +10102,34 @@`, expected per the 2026-10-15 directive). If the integrator applies the F4 one-sentence closer edit, the payload bytes change and the certificate must be re-run.

## Corrected snippet

Proposal-document text only (no LaTeX, no new physics, no new assumption). Replace `proposal-r2.md` L268-269:

```
Stale passages elsewhere: none in the immediate neighbourhood of the anchor (the 337
insertion at appH L10108-10134 already records "gated by Problem~A"; this paragraph
consolidates that dependency chain and does not contradict it). Two deferred stale
records remain, both flagged by the 326 review (M3) and both left unedited because an
edit to either triggers a protocol 3(c) full scan: `chapters/ch06-entanglement-equilibrium.tex`
L162-170, and `chapters/appH-microscopic-proofs.tex` L10021-10028 -- the latter inside
this same Problem~G section, ~108 lines above the anchor, and carrying the same
superseded characterisation ("on nonconstant backgrounds it is not constructed"; "a
first-order construction ... not of the algebra") that the 325/326 lift supersedes.
Neither is touched by this package; both are recorded for the author.
```