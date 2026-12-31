VERDICT: ACCEPT | MILESTONE: none | FLAGS: none | PROGRESS: improving | OPEN: 0/0

## Verdict

The single round-2 finding (F1-r2, minor, documentation-only) is applied exactly as prescribed — the corrected snippet is present verbatim, both deferred stale records are now named in both required locations, and the payload, splice and certificate inputs are provably byte-identical to round 2 — and I found no new defect.

## Source reading

**Digest + targeted reads. No full scan performed.** `python scripts/make_digest.py --check` printed `DIGEST CURRENT`, but with `dirty-chapters: yes` that check is vacuous by construction (`scripts/make_digest.py` L279-292 prints `DIGEST CURRENT` whenever chapters are dirty, regardless of content hash), so I did not rely on it: every passage below was read live from the working tree. Protocol 3(a)/3(b) do not apply (no fifth integrated item, no milestone verdict). 3(c) is not triggered: round 3 changes a proposal document only — no definition, assumption, scope statement or status passage, and no `chapters/` or `bib/` byte. No file was unreadable.

Read in full: `proposals/338-g-item-i-cut-boundary-gating/{proposal-r3.md, review-r2.md, diff_r2_r3.txt, out-cert-r2.txt}`, `apply_r3_corrections.py` (write-surface inspection), `proposals/326-a-darboux-lift-relaxation/{review-r2.md, proposal-r2.md L554-631}`. Read by range: `chapters/appH-microscopic-proofs.tex` L13-18 (Problem A ledger label), L9983-9996 (Problem G ledger label), L10010-10054 (bounded obstruction / stale record), L10104-10140 (336 tube paragraph, 337 paragraph, anchor, relative-entropy paragraph); `chapters/ch06-entanglement-equilibrium.tex` L155-182; `reports/ledger.md` tail and the 325/326/337 entries; `scripts/make_digest.py` L250-319.

## Claim under review

Round 3 is a correction round, not a new claim. Three assertions, all meta-documentary:

1. **F1-r2 applied verbatim.** The stale-passage claim (`proposal-r2.md` L268-269) is replaced by the round-2 review's "Corrected snippet", and the author/orchestrator handoff bullet is extended to name both deferred stale records.
2. **No payload, certificate, splice or audit change**, hence no re-run (per the finding's own waiver).
3. **F2-r2 recorded, not acted on** (non-gating, "None required. Noted for accuracy.").

**Original target (Problem G, `chapters/appH-microscopic-proofs.tex` L9987-9991, verbatim):** "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. Reduced-scope results: G-model and G-external support at most a scope-limited model; G remains OPEN and neither satisfies the matrix-derived criterion." **Upstream gating problem (Problem A, L15-18, verbatim):** "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL. The target is the Problem~A item of Section~\ref{sec:ch17-done}: Assumption~\ref{ass:dictionary} ...". Missing-step item (i) remains undelivered; the package delivers only the bounded determination that it is not dispatchable within-core. *Status: OPEN. Priority: CRITICAL PATH.*

## Checks performed

**Diff fidelity (task 1).** I regenerated the r2→r3 unified diff myself with `difflib` (n=3): 91 lines, **3 hunks, +63/-8**, identical to `diff_r2_r3.txt` line-for-line after right-strip. The hunks are exactly (i) title advanced to round 3 + the new revision note, (ii) the stale-passage claim replacement, (iii) the handoff-bullet extension. The researcher's stated "+63/-8, three hunks" is correct. Every added line is documentation; I read all 63.

**Correction applied (task 2).** The review's corrected snippet is 839 chars; it occurs **verbatim exactly once** in `proposal-r3.md` (L312-321) and **zero times** in `proposal-r2.md`. The old sentence "Stale passages elsewhere: none." survives in r3 only as a quotation inside the revision note describing what was replaced — not as a live claim. The handoff bullet (L499-506) now names both records. The note's own provenance facts check out: `proposal-r2.md` = 31,106 B / sha256_16 `869eefc3088f76b8` ✓; `review-r2.md` = 20,003 B / sha256_16 `c7d5c919439a28f5` ✓; the quoted verdict line matches `review-r2.md` L1 ✓.

**Payload unchanged (task 2).** `proposal-r3.md` contains two ```latex blocks; exactly one (1,564 chars) is byte-identical to `payload_src_r2.tex` plus the fence newline, and that block is identical to r2's. `proposal-r3.md` = 34,812 B, sha256_16 `2908edd8afd700cc`.

**Reproduction pack (re-run; read-only).** `python -I -B verify_corpus_audit.py` → `TOTAL CHECKS: 45 | FAILURES: 0`, `AUDIT PASSED`, exit 0, and the 59-line output is **identical line-for-line** to the captured `verify_corpus_audit_output_r2.txt`. I did **not** re-run the generator (`make_payload_338_r2.py` writes a file) or `payload_kit.py cert` (writes scratch trees, 716-page pdflatex), per the finding's waiver — but I verified independently that *every input to those two checks is byte-identical*, so their recorded outputs stand:
- PRE = working-tree `chapters/appH-microscopic-proofs.tex`, sha1 `bec0a084a92cd1b5a61dc4af9dfb07407267faf8`, 1,825,906 B, 11,015 CRLF lines — **unchanged since r2**; `git diff --stat -- chapters/` shows appH +34 / ch12 2 lines (the 336/337 integrations), i.e. 338 has touched no manuscript file.
- I reimplemented the kit's `to_crlf_payload` myself (`rstrip(b'\n') + b'\n\n'`, then LF→CRLF) rather than trusting it: INS = 1,568 B, CRLF=3, sha1 `d3d886c38386192b0a765d304daecc9fb51451d4` ✓.
- My own splice `PRE[:j] + INS + PRE[j:]` is **byte-identical** to the shipped `appH-spliced-r2.tex` (sha1 `359c2219411f38a47a99b99af3e929c70187b301`, 1,827,474 B); accounting 1,825,906 + 1,568 = 1,827,474 ✓; `POST − INS` recovers PRE exactly ✓; the anchor occurs once in PRE, is preceded by a blank CRLF line, and INS ends with CRLF CRLF ✓. `out-cert-r2.txt` records `CERT PASS` against exactly the POST hash I reproduced (`> 2.0pt 0`, max 0.245pt, 716 pages, both probes found 2, `git diff --check rc=0`, trailing-space control FIRED). No re-run was needed and none was performed.

**Source facts asserted by the new text (verified live, not taken from the review).**
- `chapters/appH-microscopic-proofs.tex` L10022-10023: "on nonconstant backgrounds it is not constructed" ✓; L10025-10028: "Section~\ref{sec:status-A} records, under a selection taken as an input and for coordinate matrices within Hilbert--Schmidt distance of a Darboux tuple, a first-order construction of a commuting dressing of the Jordan operators and of its joint projections, not of the algebra" ✓. The cited range L10021-10028 bounds exactly these two clauses.
- Anchor at L10136 (unique); 10136 − 10028 = 108, so "~108 lines above the anchor" ✓.
- The 337 insertion occupies L10108-10134 and does record the gating: L10125 "this dictionary is missing step~(i), which is gated by Problem~A" ✓ (the only other "gated upstream" is L10133, which is about item (iii)).
- `chapters/ch06-entanglement-equilibrium.tex` L162-164 ("The slice, the momenta and the state on such backgrounds, and with them the algebra, are not constructed") and L165-170 ("a different, selection-based first-order construction ... not of the algebra") ✓ — range L162-170 accurate.
- "both flagged by the 326 review (M3)": `proposals/326-a-darboux-lift-relaxation/review-r2.md` L95 records M3 as "stale-passages note omitted ch06 L165-170 and appH L9959-9962", resolved with both records added and **no manuscript edit**; `proposal-r2.md` L587-626 carries both verbatim under "Stale passages elsewhere (notes only; NO replacement proposed)" ✓.
- F2-r2's quoted qualifier: appH L16 reads verbatim "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label." ✓ (the review cites L16-17, covering the label block).
- `reports/ledger.md` (326 entry) records "the optional ch06 edit (L165-170) stays deferred to the sibling chain and WOULD trigger 3(c)" ✓ for the ch06 site.

**No new mathematics, assumptions, claims or labels (task 3).** The 63 added lines contain no equation, no `\ref`, no new hypothesis and no scope statement; "Status-label recommendation" is unchanged ("None. ... No label edit is made or recommended."), "Author decision needed" is unchanged ("None for label, scope or core."), and the note states explicitly that spacetime and the metric remain emergent and that no structural change is proposed. No `PRIOR-CLAIM-ERROR`: the pre-existing staleness of the two records is deferred bookkeeping recorded by 326 with a rationale, not a wrong merged claim. No BibTeX or `\cite` change, so `citecheck.py` is not applicable. Right margin: no manuscript byte changes, so the certified baseline (`> 2.0pt 0`) is unaffected.

**Not verified by me:** the compile certificate was not re-executed this round (inputs proven byte-identical; waiver per the finding). Nothing else.

## Findings

**None.** No blocking, major or required-minor finding. F1-r2 is closed by verbatim application of the prescribed snippet; F2-r2 was explicitly non-gating with "None required" and is correctly recorded in the r3 note without any label edit.

Three **non-gating observations** (no action required; I am not opening a revision round for them):

- *Observation 1 (completeness, trivial).* Research Step 3 (`proposal-r3.md` L207-213) and Claim-classification bullet 5 (L252-258) still discuss only the ch06 deferral. Neither makes a false statement — neither claims exhaustiveness, and the two places the finding named now carry both records — but a reader of Step 3 alone could infer ch06 was the only deferred site. Optional one-clause fix at the author's discretion.
- *Observation 2 (precision of the gatekeeper's own wording).* "an edit to either triggers a protocol 3(c) full scan" is documented for ch06 (ledger, 326 entry) but is an inference for appH L10021-10028, which sits in the Bounded-obstruction paragraph (structural data) rather than in a definition, assumption or status passage. Similarly, 326's own note records appH L9959-9962 (now L10021-10028) as "true as a record of what 325 took as inputs", so "superseded" is unambiguously right for the first quoted clause and strongest-but-defensible for "not of the algebra". Both phrasings are the round-2 review's own snippet, applied verbatim as required; deferring both edits to one pass is the conservative course either way.
- *Observation 3 (inventory).* The round-3 artifacts `apply_r3_corrections.py` and `diff_r2_r3.txt` are not listed in an inventory (the r2 note's list is explicitly labelled historical). No reproducibility loss: `diff_r2_r3.txt` regenerates exactly from `difflib`, and `apply_r3_corrections.py` writes only `proposal-r3.md` (verified by inspecting its write surface).

## Scope of what is established

**Unchanged by this round.** Round 3 adds no mathematics. What stands, as verified in rounds 1-2 and re-confirmed here at the byte level:

- **DERIVED / established (corpus facts):** the first-order Darboux-class lift of 325/326 — the Presentation-A algebra of `def:rhoD`, its slice, cut, momenta, lifted state and centre, constructed on nonconstant backgrounds at first order in the background gradient with no selection input — together with its stated scope limits (not the state prepared by the background dynamics, not general non-Darboux backgrounds, not orders beyond the first, not the identification sub-problem, `ass:dictionary` not derived, "close nothing in Problem~A").
- **Established as a bounded determination (338's contribution):** missing step (i) of Problem G is not dispatchable within-core. This is scope-limited and holds only within its stated hypotheses: the Presentation-A dictionary route, the current core's supply list, and the (iii)/(iv) dependency chain as recorded at appH L10125/L10133.
- **PROGRAMME-CONDITIONAL, still OPEN.** Problem G and Problem A labels untouched; per the no-closure rule the bounded determination closes neither.
- **Author bookkeeping (now correctly recorded twice in the package):** the deferred 326-M3 stale-record edit has two sites — ch06 L162-170 and appH L10021-10028 — the second inside the Problem G section 338 inserts into. Whichever chain fixes it should fix both in one protocol-3(c) pass.

**Still open, ranked (relaxations that could favour the infrared / full-GR derivation; unchanged from round 2):**
1. **Most promising — advance Problem A route-(b) sub-problem 1** (appH L3711-3714): a construction of the Presentation-A algebra beyond the first-order Darboux class, reaching the state prepared by the background dynamics and general non-Darboux backgrounds, would simultaneously weaken the `ass:emergent-op` and `ass:lorentzian` dependencies and move the (i) gate. Still the only route that improves (i) from inside the core.
2. **Author-held route (a)** — discharge `ass:dictionary` directly (Problem A's own completion condition).
3. **Discharge `ass:emergent-op` / `ass:lorentzian`** without a full algebra construction (Problem F-side): relaxes the gating hypotheses rather than the target.
4. **B, C, D1, N** — independent critical-path items whose closure does not depend on (i).

Within-core relaxations of 338's own no-go hypotheses, for the record: the determination depends on (a) the supply list being current, (b) `ass:emergent-op`'s discharge remaining part of Problem F, and (c) item (i) remaining the stated upstream gate; a supply that discharges any of (b)/(c) without the full algebra would reopen dispatchability inside the stated scope.

## Recommended disposition

**Integrate as-is.** The package is ready for the integrator with no further researcher revision. Integrator notes, unchanged from round 2:
- The payload is byte-identical to the certified `payload_src_r2.tex`; splice POST `359c2219411f38a47a99b99af3e929c70187b301` / 1,827,474 B reproduces from the current PRE `bec0a084a92cd1b5a61dc4af9dfb07407267faf8` / 1,825,906 B, which I re-verified this round. The PRE pin still holds, but re-verify it and the anchor's uniqueness against the tree at integration time (`chapters/appH-microscopic-proofs.tex` is dirty with the uncommitted 336/337 integrations, expected per the 2026-10-15 directive).
- The certificate covers exactly these bytes; if the integrator applies the optional F4 closer variation, the payload bytes change and the certificate must be re-run.
- `verify_corpus_audit.py` still pins the payload block against `proposal-r2.md` (not `proposal-r3.md`); I verified the r3 block independently, so this is a naming drift in the script, not a gap — worth re-pointing only if the audit is re-shipped in a later round.

## Corrected snippet

None required. No text of this package needs correction; the three observations above are optional and, where they touch wording, that wording originated in the round-2 gatekeeper snippet.