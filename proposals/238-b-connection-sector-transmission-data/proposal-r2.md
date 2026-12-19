# Proposal 238-b-connection-sector-transmission-data, round 2

Revision round (K=2) for the gatekeeper review of proposal-r1.md. This round ships:
(1) the Finding-1 correction record (documentation miscount: the pack has NINE F-section
positive controls, not eight), (2) the decision record for the two optional findings
(not applied, not bundled), and (3) the deferred full payload certification (canonical
bytes, payload_kit guards, out-of-repo compile certificate, PRE/POST splice accounting).
No mathematics changes; the payload fence of record is byte-verbatim the proposal-r1.md
fence.

Gatekeeper review-r1 verdict (verbatim, review-r1.md line 1):

> VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: none | PROGRESS: first | OPEN: 1/0

## Result

The single blocking finding (Finding 1, documentation-only) is corrected by record: the
r1 pack contains nine F-section positive controls (F1, F2, F2b, F3, F3b, F4, F5, F6, F7;
verify238_r1_output.txt lines 45-53), the section arithmetic requiring F=9 is
11+3+11+4+3+9+3 = 44 = TOTAL, and the four miscounted locations in proposal-r1.md plus
the journal miscount are recorded here with exact before/after quotes (the r2 record is
operative; proposal-r1.md keeps the miscount as pinned history, item-237 precedent). The
deferred certification is complete and passes: canonical payload 3,752 B / sha1
3f1449dd1a174c4ccdd5f838e9f1225f8af0f7bc, guards CLEAN with all 24 positive controls
FIRED, escape_survival {}, and the out-of-repo compile certificate CERT PASS (rc
[0,0,0,0]; 0 undefined citations/references/multiply-defined; Overfull \hbox total 0,
>2pt 0, max 0.000pt, equal to the recorded baseline; 579 pages; both PDF probes x1).
Problem B is unchanged: OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. Nothing is
integrated this round.

## Target and status

Problem B (problem-ledger appendix, chapters/appH-microscopic-proofs.tex): OPEN /
CRITICAL PATH / PROGRAMME CONDITIONAL — unchanged this round; no status, priority or
completion label is proposed or changed. The accepted r1 result stands: the recorded
structure conditionally determines the connection-sector transmission data as
(tau,sigma)=(lambda,0) per eigencomponent of the pairing index map (full jump
L(x)1, determinant one, Wronskian conserved), with the free cone lattice
mu^2=(k/n)^2 for every component because 2n is even, under the recorded hypothesis class
(one-loop/Gaussian order, OS reconstruction condition as explicit input, radial block
class, fibre-inert operator structure, flat-cone model, even ray count). The original
target — deriving Problem B's missing input (2) from the matrix theory without retaining
a premise the target requires — remains open, and the ch17 gating on Problem A is
unchanged. PROGRAMME-CONDITIONAL.

Status derivation: the critical-path set at the current full-GR / matrix-derived scope
(A, B, C, D1, E, F, G-derived, N per the Chapter 17 criterion) was derived at r1 from
ch17-agenda.tex and the problem-ledger appendix; all source pins are re-verified live
this round (ch17-agenda.tex 76e2d8bf.../39,763 B; appH 87c3c02c.../1,361,047 B;
frontier.yaml df852c90.../3,502,752 B; ledger.md d7711549.../1,167,119 B — all MATCH),
so the r1 derivation stands without re-reading: no manuscript file changed since r1.

## Source reading

Digest + targeted reads (r1 basis, unchanged): compact digest (sha1 e76743ef.../27,659
B, re-verified live this round) plus the r1 full reads of the Problem B ledger entry, the
Chapter 17 criterion and gating passage, the connection-sector passages, and the
item-235/236/237 payloads. This round additionally: review-r1.md read in full (26,294 B,
sha1 215e5034...); scratch/gatekeeper238-scan-journal.md (85,154 B) consulted at its
header/manifest and its Finding-1 verification entry (line 854: "prose miscount
confirmed") — the full scan journal is the gatekeeper's own record and was not re-read
end-to-end this round, which no r2 deliverable requires. No chapters/, bib/, reports/
file changed since r1 (pins above).

## Review disposition

Every finding of review-r1.md is addressed:

- **Finding 1 (blocking; documentation-only: eight -> nine F-section controls).**
  ADDRESSED — correction record below. proposal-r1.md is byte-immutable, so the
  correction is recorded here (the r2 record is operative) and the journal miscount is
  fixed in place (the one permitted journal edit, per the dispatch).
- **Finding 2 (minor, optional: the E2 tautological clause).** CONSIDERED, NOT APPLIED,
  NOT BUNDLED. The clause remains as accepted in r1; strengthening it would change the
  payload text of record, and the review states optional items "must not be bundled with
  anything else". It would need its own round.
- **Finding 3 (minor, optional: Wronskian-phrasing refinement).** CONSIDERED, NOT
  APPLIED, NOT BUNDLED. The dispatch directive is explicit: keep the payload fence
  EXACTLY as in proposal-r1.md. The suggested rewording ("whose per-component determinant
  is one, so the Wronskian is conserved component-wise") is noted for a future round if
  ever adopted; the r1 phrasing ("of determinant one, so the Wronskian is conserved") is
  mathematically correct as accepted.
- **Finding 4 (author-directed scan observation re appI/ch16 prose citations).** NOT
  AGAINST ITEM 238 — the review itself records it as an author-directed observation to
  route separately. No action here; routed to the orchestrator by this record.

## Finding-1 correction record

True count: the r1 pack contains NINE F-section positive controls (F1, F2, F2b, F3, F3b,
F4, F5, F6, F7 — verify238_r1_output.txt lines 45-53), and the proposal's own section
arithmetic requires F=9: 11+3+11+4+3+9+3 = 44 = TOTAL. The r1 prose miscounted "eight"
in four places (and the journal in one). Each "before" fragment below was re-verified
live this round to occur EXACTLY ONCE in the byte-immutable proposal-r1.md (sha1
68f5db8d108dee5a341a5c57ff06eddf30fe793c / 41,536 B, untouched; the file contains
exactly four "eight" occurrences, all four listed):

1. proposal-r1.md L380
   - before: `F: eight positive controls`
   - after:  `F: nine positive controls`
2. proposal-r1.md L404
   - before: ``eight `F-CTRL` PASS lines``
   - after:  ``nine `F-CTRL` PASS lines``
3. proposal-r1.md L412
   - before: `all eight built-in F-section controls fired`
   - after:  `all nine built-in F-section controls fired`
4. proposal-r1.md L539
   - before: `The eight F-section controls fired in the recorded run`
   - after:  `The nine F-section controls fired in the recorded run`

JOURNAL.md (the one editable artifact this round, per the dispatch): step 10 of the r1
entry.

- before: `All 8 built-in F-section controls`
- after:  `All nine built-in F-section controls`
- exactly-once byte replacement; no other r1-entry text changed by the fix; the r1 entry
  now contains zero occurrences of the miscount.

The r2 record is operative: wherever the count appears, the true number is nine.
proposal-r1.md keeps the miscount as pinned history (byte-immutable; item-237 precedent).
No claim, payload sentence or manuscript text ever mentioned control counts, so the
correction has zero mathematical impact (gatekeeper Finding 1, verified at r1).

JOURNAL.md hashes (audit trail; pre-edit copy kept at scratch/JOURNAL_238_r1_backup.md):

| state | sha1 | bytes |
|---|---|---|
| old (pre-fix, r1 state) | 2506913d9be1b08d7d40e03343ff431bb2062420 | 5,035 |
| intermediate (in-place fix only) | 68bacfb6a9b153f37c6d10aa915983da8214518a | 5,038 |
| final (fix + appended r2 entry) | 652b6513575e8594c203f5c19cd720b5b40acd8d | 8,889 |

The migration script scratch/fix_journal238.py is one-time: it pins the pre-edit hash and
refuses to run against an already-migrated journal.

## Full payload certification (deferred from r1, now shipped)

### Canonical bytes

scratch/payload238_r2_canonical.tex — built from the proposal-r1.md ```latex fence
VERBATIM (no substitutions, no re-wrap; 42 fence content lines), CRLF-normalized with the
wrapped-closer trailing (item-237 convention):

- bytes: 3,752
- backslashes: 67
- CRLF pairs: 43
- sha1: 3f1449dd1a174c4ccdd5f838e9f1225f8af0f7bc
- start: `\paragraph{` (guarded); no BOM; ASCII; no bare LF/CR; no double blank line; no
  trailing whitespace; inline \( \) balance 19/19 overall and on every line
- closer (payload tail, derived from the fence): `Problem~B remains open and PROGRAMME`
  + CRLF + `CONDITIONAL.` + CRLF + CRLF — the closing sentence wraps across two fence
  lines, so the closer spans both (the item-237 closer did not wrap)

Fence-to-canonical cross-check (scratch/emit238_payload.py): an independent rebuild from
the proposal-r1.md fence is byte-identical to the canonical file and to every pin above.
EMIT CROSS-CHECK PASS.

### payload_kit guards (scratch/guard238_r2.py)

GuardConfig on the actual CRLF bytes (wrapped-closer convention): closer = the
fence-derived tail above; closer_token = `Problem~B remains open` (occurs exactly once);
cite_keys=set() (pins "no citation"); token_counts = all 17 backslash command tokens of
the fence pinned at their exact counts (27 occurrences: \Sigma 2, \alpha 1, \ast 1,
\chi 1, \in 2, \lambda 2, \mathbb 2, \mu 4, \nu 2, \omega 1, \operatorname 1, \otimes 1,
\paragraph 1, \pi 1, \sigma 2, \tau 2, \tfrac 1), derived from the fence and
cross-checked against the build pins, so any backslash loss or count drift fires.

- escape_survival(fence source -> payload) = {} (item-144 backslash survival)
- payload guards: CLEAN
- all 24 positive controls FIRED: bom, bare-lf, bare-cr, control-byte, double-blank,
  trailing-ws, label:no-such-label-kit, display-balance, inline-balance, brace-balance,
  long-inline, non-ascii, start, closer, closer-count, closure-claim, process-language,
  cite:NoSuchKeyKit1999, new-label, escape-tail, inline-split, double-backslash-cmd,
  orphan-name, token-count:\Sigma

### Out-of-repo compile certificate (scratch/cert238_r2.py, item-108)

The canonical payload is spliced before the unique anchor in a pin-verified copy of
chapters/appH-microscopic-proofs.tex; the whole book is copied outside the repository;
pdflatex;bibtex;pdflatex;pdflatex runs there (payload_kit.compile_cert, fail_pt=2.0,
scratch dir outside the repo, trees removed after):

- sequence rc = [0, 0, 0, 0]
- undefined citations: 0; undefined references: 0; multiply defined: 0
- bibtex Warning--: 0
- Overfull \hbox: total 0, >2.0pt 0, max 0.000pt — equal to the recorded baseline
  (item-237 certificate: 0 / 0 / 0.000pt). Right-margin discipline (directive
  2026-11-26) satisfied: the payload adds no Overfull \hbox above 2pt.
- Output written: 579 pages, 4,119,736 bytes
- PDF probes (pdftotext, flattened): 'Transmission data of the connection sector' x1
  (paragraph title); 'the pairing selected for its reduced density matrix' x1 (body)
- throwaway repo (core.autocrlf=input): git diff --check rc=0, 0 lines; injected
  trailing-space control FIRED (rc=2)
- CERT PASS (exit 0)

### PRE/POST splice accounting

| quantity | value |
|---|---|
| PRE (chapters/appH-microscopic-proofs.tex, pin-verified live) | sha1 87c3c02c7abf7f31ee4487815af11f49de324f1a, 1,361,047 B |
| INS (canonical payload) | sha1 3f1449dd1a174c4ccdd5f838e9f1225f8af0f7bc, 3,752 B, CRLF=43 |
| POST (independent slice recomputation) | sha1 8285d3b6f8f38c724e173f53a05025b8dd726bee, 1,364,799 B |
| byte accounting | 1,361,047 + 3,752 = 1,364,799 (exact) |
| anchor PRE line -> POST line | 2330 -> 2373 |
| payload POST lines | 2330-2372 |

- Anchor re-verified live: `\paragraph{Which first law is established (conditional; not
  closure).}` occurs EXACTLY ONCE in PRE (L2330), preceded by a CRLF blank line
  (splice_before assert), and exactly once in POST.
- PRE is preserved byte-for-byte outside the insertion point:
  post[:i] + post[i+len(payload):] == pre (independent slice recomputation), so the
  item-235/236/237 payloads are kept verbatim; the item-237 canonical payload
  (scratch/payload237_r2_canonical.tex, 1,579 B, sha1 fd5d827f...) is additionally
  checked to occur exactly once in PRE and exactly once in POST.
- The payload is absent from PRE (splice_before assert); POST = PRE with the payload
  inserted immediately before the anchor, keeping the blank-line join.
- The POST bytes exist only inside the out-of-repo certificate run (scratch trees
  removed); the POST pin above is the certificate's spliced-copy pin, not a repository
  state. No manuscript file was touched.

### Explicit statements

- No citation is asserted: the payload adds no \cite (cite_keys=set(), guarded); no
  BibTeX entry is added or changed; citecheck is not applicable.
- No status, priority or completion label is proposed or changed: Problem B stays
  OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL (ch17 gating on Problem A unchanged).
- No closure by scope: the payload is a conditional identification that closes nothing;
  it ends "Problem~B remains open and PROGRAMME CONDITIONAL" with its non-treatment list.
- Spacetime remains emergent: nothing in the payload makes the metric fundamental.
- scripts/build_check.py and scripts/make_digest.py were NOT run (orchestrator-exclusive).
- No git write command was run (read-only only).

## Claim classification

No new mathematical claim is made this round. Classification of the round's outputs:

- The nine-control count and the 44-check arithmetic: established (pack output lines
  45-53 and section totals, re-verified by the byte-identical re-run).
- The correction record (Finding 1): established (fragment uniqueness re-verified live
  in the byte-immutable proposal-r1.md).
- Canonical bytes, guard results, certificate results: established (reproducible via the
  pack below; every number above is the recorded tool output, none copied without
  re-running this round).
- The r1 mathematics (accepted verdict): unchanged; its conditional/conditional-input
  classification from r1 stands (one-loop/Gaussian, OS reconstruction condition as
  explicit input, radial block class, fibre-inert structure, flat-cone model, even ray
  count; unresolved: finite-matrix continuum limit gated on Problem A and the payload's
  remaining non-treatment list).

## Proposed changes

Manuscript: NONE this round. The DRAFT payload fence of proposal-r1.md stands unchanged
as the text of record (byte-verbatim; the certificate certifies exactly those bytes).
Integration remains a separate step after the gatekeeper's r2 ACCEPT: insert-only at the
verified anchor (appH L2330, unique, CRLF), between the item-237 payload and the anchor
paragraph, by the integrator alone.

## Verification scripts (reproduction pack)

All commands run from the repository root. Expected invariant outputs are the pins below.

1. `python -I scratch/build238_payload.py`
   -> BUILD PASS; bytes 3752; backslashes 67; CRLF pairs 43; sha1
   3f1449dd1a174c4ccdd5f838e9f1225f8af0f7bc; writes
   scratch/payload238_r2_canonical.tex.
2. `python -I scratch/emit238_payload.py`
   -> EMIT CROSS-CHECK PASS; "rebuilt payload == canonical : True"; same pins.
3. `python -I scratch/guard238_r2.py`
   -> "escape_survival diffs (must be {}): {}"; "payload guards: CLEAN"; 24 CTRL-* FIRED
   lines; "GUARD PASS".
4. `python -I scratch/cert238_r2.py` (several minutes; the only step invoking pdflatex,
   out of repo)
   -> anchor PRE line 2330 -> POST line 2373; sequence rc=[0,0,0,0]; undefined
   citations/references/multiply-defined 0/0/0; Overfull total 0, >2.0pt 0, max 0.000pt;
   579 pages; probes x1 each; git diff --check rc=0 + control FIRED; PRE
   87c3c02c.../1,361,047 B; INS 3f1449dd.../3,752 B; POST 8285d3b6.../1,364,799 B;
   CERT PASS; exit 0.
5. Pack re-run: `python -I proposals\238-b-connection-sector-transmission-data\verify238_r1.py`
   -> exit 0; "TOTAL: 44 checks, 0 failures"; "ALL CHECKS PASS"; stdout byte-identical
   to the pinned verify238_r1_output.txt (sha1 f6b843be1ca5364efdc29b4a3a40878eb79307c1,
   5,628 B).

### r1 pack re-run confirmation

The r1 pack was re-run this round with stdout/stderr captured in memory (the immutable
output file untouched): exit 0; "TOTAL: 44 checks, 0 failures"; "ALL CHECKS PASS";
stdout byte-identical to verify238_r1_output.txt at the pinned hash. All four r1
artifacts remain byte-immutable (re-verified live this round):

- proposal-r1.md: sha1 68f5db8d108dee5a341a5c57ff06eddf30fe793c, 41,536 B
- review-r1.md: sha1 215e50346afd503a3f2e43b5dce4cf9f24f45b2c, 26,294 B
- verify238_r1.py: sha1 73bc9f3c90fb6cb09b141cc0476616abdeb0516a, 30,185 B
- verify238_r1_output.txt: sha1 f6b843be1ca5364efdc29b4a3a40878eb79307c1, 5,628 B

## Decisions Taken

- Finding-1 correction route: record the four before/after corrections in proposal-r2.md
  (r2 operative) instead of editing the byte-immutable proposal-r1.md, and fix the
  journal miscount in place (dispatch-sanctioned exception). Rejected alternatives:
  editing proposal-r1.md (violates byte-immutability); leaving the journal miscount
  (dispatch requires the fix). The journal r2 entry quotes the old fragment once as the
  correction record — that quotation is not a miscount.
- Optional Findings 2-3: not applied, not bundled; the payload fence of record stays
  byte-verbatim the r1 fence (dispatch directive; review: optional items must not be
  bundled). Rejected: applying the Wronskian rewording or the E2 strengthening in this
  round (would change the certified bytes and conflate a documentation round with a
  wording round).
- Closer derivation: the wrapped-closer tail is derived from the fence's own final two
  lines ("Problem~B remains open and PROGRAMME" + "CONDITIONAL."), matching the
  item-237 convention with this payload's actual wrap; closer_token = the once-occurring
  phrase "Problem~B remains open".
- token_counts: pinned all 17 command tokens (27 occurrences) derived from the fence,
  rather than the \tau/\sigma subset used for item-237, because this payload carries the
  full connection-sector mathematics and the dispatch requires pinning every backslash
  token. Delimiter tokens (\( \) \{ \}) are pinned instead by the inline/brace balance
  guards (19/19, 1/1) and by the fence-byte-identity cross-check, which is the strongest
  survival guard of all.
- Certificate probes: the paragraph title plus one body phrase present in the payload
  ('the pairing selected for its reduced density matrix'); both probed x1.

## Milestone assessment

None (routine). The gatekeeper's r1 verdict already records MILESTONE: none; this round
changes no mathematics, adds no milestone-triggering result, and ships the certification
the r1 round deferred. No MILESTONE.md trigger fires.

## Status-label recommendation

None. The critical-path list is unaffected: Problem B stays OPEN / CRITICAL PATH /
PROGRAMME CONDITIONAL (ch17 gating on Problem A). No label edit is proposed; the r1
derivation stands with all source pins re-verified live this round.

## Author decision needed

None.

## Remaining open step

Problem B's original target remains open. The conditional determination still consumes
the OS reconstruction condition and the ch17-gated chart language as recorded inputs, and
per the payload's own non-treatment list it does not treat the finite-matrix continuum
limit (gated on Problem~A), the non-radial backgrounds, per-ray or non-uniform data, the
matrix-fibre lift, the Dirac half of the locality assumption, edge modes of the gauge
sector at \(\Sigma\), the polyhomogeneous expansion, the heat-kernel deficit limits
beyond the recorded fibre-identity structure, and it does not establish fixed-volume
stationarity of the tensor block. Integration of the certified payload is the
orchestrator's next step, not part of this round: insert-only at the verified anchor
(appH L2330, unique, CRLF), between the item-237 payload and the anchor paragraph, after
the gatekeeper's r2 ACCEPT.

## Special instructions for the gatekeeper (r2)

- Scope of this round: documentation correction + certification. The r1 mathematics is
  accepted as-is; there are no new derivations to re-check beyond the r1 ones.
- The payload fence is byte-verbatim the proposal-r1.md fence (Findings 2-3 NOT
  applied); verify the canonical bytes against the fence, not against any reworded text.
- Reproduction pack order: build -> emit -> guard -> cert (cert takes several minutes;
  it is the only step that invokes pdflatex, out of repo). The r1 pack re-run must be
  byte-identical at sha1 f6b843be...; any drift means the environment changed, not the
  pack.
- JOURNAL.md was edited in place exactly once (the dispatch-sanctioned miscount fix)
  plus the appended r2 entry; proposal-r1.md and the other three r1 artifacts are
  untouched (hashes above). scratch/fix_journal238.py is one-time and pins the pre-edit
  journal hash.
- No manuscript text is asserted: nothing is integrated; the POST bytes exist only in
  the out-of-repo certificate run (POST pin 8285d3b6... is the certificate's spliced-copy
  pin, not a repository state).
- What must not be asserted: no citation support claim (none added), no closure (the
  payload closes nothing), no label change, no milestone.

No files outside the assigned proposals/238-b-connection-sector-transmission-data/
folder and scratch/ (git-ignored) were changed.