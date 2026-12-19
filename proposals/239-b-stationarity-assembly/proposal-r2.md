# Proposal 239-b-stationarity-assembly, round 2

Revision round (K=2) for the gatekeeper review of proposal-r1.md. This round ships:
(1) the Finding-1 adoption record (RESEARCHER-DECISION: the gatekeeper's exact sharpening
is adopted; the replacement fence plus a verified byte-diff against the r1 fence), (2) the
disposition of the two optional record findings (Findings 2-3, both adopted as proposal-record
corrections; the r1 text is byte-immutable, so the corrections are recorded here, the r2
record operative), and (3) the deferred full payload certification (canonical bytes,
payload_kit guards, out-of-repo compile certificate, PRE/POST splice accounting). No
mathematics changes; the localisation result of r1 stands unchanged.

Gatekeeper review-r1 verdict (verbatim, review-r1.md line 1, confirmed by direct read this
round):

> VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: RESEARCHER-DECISION | PROGRESS: first | OPEN: 0/0

## Result

The bounded localisation of r1 is unchanged and accepted: the recorded structure does not
derive the fixed-volume tensor-block stationarity; the item-235..238 transmission data feed
the area sector only; the stationarity localises to the modular/state side (Problem~A) and the
map to Problem~F. This round adds the certification layer the r1 round deferred (item-238
precedent) and one wording sharpening of the payload of record, adopted from the gatekeeper's
Finding 1: the map sentence now separates the two records it had compressed — the operator
assumption Assumption~\ref{ass:emergent-op} (assumed, not derived) from the scaffold→emergent
identification (the coframe ↔ \(\langle\Phi\rangle/v\) identification, separately "not derived",
appH L5289-5292) — and states explicitly that the area contribution is the recorded
scaffold-chart response whose emergent-metric reading requires that map. The sharpening adds
no new physics and no new assumption (the gatekeeper's own classification); it is recorded
content only, and it strengthens the emergent-spacetime discipline by naming exactly what a
downstream derivation must still supply.

Certification summary (all outputs recorded in the sections below): canonical payload
2,450 B / sha1 bf6ba5318e0facd2853c209c8368c952bbb4f8b0 / 34 backslashes / 29 CRLF pairs;
guards CLEAN with all positive controls FIRED; escape_survival {}; out-of-repo compile
certificate CERT PASS. Problem B is unchanged: OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL.
Nothing is integrated this round.

## Target and status

Problem B (problem-ledger appendix, chapters/appH-microscopic-proofs.tex): OPEN /
CRITICAL PATH / PROGRAMME CONDITIONAL — unchanged this round; no status, priority or
completion label is proposed or changed. The accepted r1 result stands: the recorded
structure (first-law identity + item-235..238 conditional transmission-data inputs) does not
derive the fixed-volume tensor-block stationarity; the family feeds only the area contribution
(recorded, conditional, one-loop class); the map is Assumption~\ref{ass:emergent-op}, assumed
not derived; the stationarity localises to Problem~A's modular identification. The original
target — deriving Problem B's missing step for the stated scope — remains open, and the ch17
gating on Problem A (ch17 L674-676) is unchanged. PROGRAMME-CONDITIONAL.

Status derivation: the critical-path set at the current full-GR / matrix-derived scope
(A, B, C, D1, E, F, G-derived, N per the Chapter 17 criterion) was derived at r1 from
ch17-agenda.tex and the problem-ledger appendix; all source pins are re-verified live this
round (appH 8285d3b6.../1,364,799 B; ch17 76e2d8bf.../39,763 B; ledger 1da1dd38.../
1,173,840 B; frontier 4629afc2.../3,561,304 B; digest a4abf20b.../27,753 B — all MATCH), so
the r1 derivation stands without re-reading.

## Source reading

Digest + targeted reads (r1 basis, unchanged). This round additionally: review-r1.md read in
full (16,998 B, sha1 92190acebc9c31da2573ef6c261f22ad549999a3, first line confirmed verbatim
against the dispatched verdict); the item-238 r2 precedent artifacts (proposal-r2.md,
scratch/build238_payload.py, emit238_payload.py, guard238_r2.py, cert238_r2.py,
payload238_r2_canonical.tex) read as the certification model; scripts/payload_kit.py API
read (GuardConfig, guards, escape_survival, positive_controls, check_payload, splice_before,
compile_cert). The Finding-1 and Finding-3 source passages were re-verified live: frontier
L3362 ("the item-227 dependency record (standing): discharging ass:emergent-op would deliver
the B area clause ... but NOT \(\delta S_D=0\) ...", quoted inside the item-231 edge); appH
L2445 ("independent of the connection and of the endomorphism" sits at the start of L2445,
the displayed flat-cone term being L2441-2444). No chapters/, bib/, reports/ file changed
since r1 (pins above).

## Review disposition

Every finding of review-r1.md is addressed:

- **Minor 1 (wording; RESEARCHER-DECISION: the map-sentence compression).** ADOPTED — see
  the Finding-1 adoption record below. The gatekeeper's exact sharpening is substituted for
  the r1 sentence; the replacement fence plus a verified byte-diff against the r1 fence are
  shipped. The RESEARCHER-DECISION and its reasoning are recorded in "Decisions Taken".
- **Minor 2 (attribution: item-231 vs item-227 dependency record).** ADOPTED as a
  proposal-record correction. The r1 proposal (Step 6 and claim-table row 9) attributed the
  standing record to "item-231 dependency record, frontier L3362"; the frontier line
  attributes it to "the item-227 dependency record (standing)", quoted inside the item-231
  edge (verified live at L3362 this round). Correct attribution (operative in this record):
  "the standing item-227 dependency record, quoted at frontier L3362 within the item-231
  edge". The quoted content is unchanged and was verified verbatim at r1. proposal-r1.md is
  byte-immutable, so the correction is recorded here (item-237/238 precedent: the r2 record
  is operative).
- **Minor 3 (citation range: off-by-one).** ADOPTED as a proposal-record correction. The r1
  proposal (Step 3) attributed "independent of the connection and of the endomorphism" to
  "appH L2440-2444"; the phrase sits at the start of L2445 (the displayed flat-cone term is
  L2441-2444; verified live this round). Correct citation (operative in this record): the
  phrase is at appH L2445, the displayed term L2441-2444. The content is unchanged.
- **Observation for r2 (near-identical closers; not a finding against the text).**
  ADDRESSED in the certification: the wrapped-closer GuardConfig accommodates the wrapping
  (this payload's closer wraps across two fence lines, item-238 pattern), the closer token
  is pinned to occur exactly once within the payload, and the splice accounting pins the
  blank-line join (R4 below).

## Finding-1 adoption record (RESEARCHER-DECISION)

**Decision: ADOPT.** The gatekeeper's exact sharpening is substituted for the r1 sentence.

Reasons (recorded in "Decisions Taken"): the sharpening is more precise (it separates the
operator assumption ass:emergent-op from the separately "not derived" coframe↔\(\langle\Phi\rangle/v\)
identification at appH L5289-5292); it makes explicit that the area contribution is the
recorded scaffold-chart response whose emergent-metric reading requires the map, which
strengthens the emergent-spacetime discipline and records exactly what a downstream derivation
must consume; it adds no new physics and no new assumption (the gatekeeper's classification);
and it favours the infrared / full-GR derivation route by preventing a downstream reader from
mistaking the area term for an emergent-metric result.

**The exact replacement.** The r1 fence sentence (verified to occur exactly once in the r1
fence body):

```text
The map from \(g^{(0)}\) to the emergent metric is Assumption~\ref{ass:emergent-op}, which is assumed and not derived.
```

is replaced by the gatekeeper's exact text, extracted VERBATIM from review-r1.md Finding 1
(provenance: the replacement string is read programmatically from review-r1.md by the build
and emit scripts, not retyped; asserted to occur exactly once in the review and the r1 body):

```text
The relation from \(g^{(0)}\) to the emergent metric is not supplied: the identification of the coframe with \(\langle\Phi\rangle/v\) is not derived, the operator assumption Assumption~\ref{ass:emergent-op} is assumed and not derived, and its discharge is part of Problem~F. The area contribution above is the recorded scaffold-chart response; its reading as the emergent-metric area term requires that map.
```

**Verified byte-diff against the r1 fence.** The r1 fence (24 content lines) and the r2 fence
(28 content lines) differ only in the replacement region: lines 1-15 of the fence are
byte-identical; the r1 lines 16-24 (the OLD sentence plus the re-wrapped continuation) are
replaced by the r2 lines 16-28. The text outside the OLD sentence is byte-identical (the
build asserts `new_text.replace(NEW, OLD) == r1_text`, i.e. the replacement is confined to
the OLD region and reverses exactly). The re-wrap is deterministic: title line verbatim, body
greedy-wrapped at width 94 with \( ... \) tokens unbreakable (the r1 body was verified to be
exactly this greedy wrap, so the convention is preserved). Line-level unified diff
(r1 fence → r2 fence), context 1:

```diff
@@ -15,10 +15,14 @@
 \(\operatorname{Tr}(\delta\rho_D H_D^{(0)})=0\) lives, and the identification of \(H_D\) with
-the matrix algebra is the missing step of Problem~A. The map from \(g^{(0)}\) to the emergent
-metric is Assumption~\ref{ass:emergent-op}, which is assumed and not derived. The stationarity
-is therefore not assembled from the transmission data: the assembly is localised to the
-modular identification of Problem~A and the map of Problem~F, and a derivation of the
-stationarity that invokes Assumption~\ref{ass:dictionary} is DERIVED only after Problem~A.
-These statements are for the Poisson limit, the Gaussian order, one loop, the fixed-state
-replica, the radial block class, the flat cone model and the even ray count. They do not
-derive the stationarity, the map or Assumption~\ref{ass:EE}, and they close nothing in
-Problem~B. Problem~B remains open and PROGRAMME CONDITIONAL.
+the matrix algebra is the missing step of Problem~A. The relation from \(g^{(0)}\) to the
+emergent metric is not supplied: the identification of the coframe with
+\(\langle\Phi\rangle/v\) is not derived, the operator assumption
+Assumption~\ref{ass:emergent-op} is assumed and not derived, and its discharge is part of
+Problem~F. The area contribution above is the recorded scaffold-chart response; its reading as
+the emergent-metric area term requires that map. The stationarity is therefore not assembled
+from the transmission data: the assembly is localised to the modular identification of
+Problem~A and the map of Problem~F, and a derivation of the stationarity that invokes
+Assumption~\ref{ass:dictionary} is DERIVED only after Problem~A. These statements are for the
+Poisson limit, the Gaussian order, one loop, the fixed-state replica, the radial block class,
+the flat cone model and the even ray count. They do not derive the stationarity, the map or
+Assumption~\ref{ass:EE}, and they close nothing in Problem~B. Problem~B remains open and
+PROGRAMME CONDITIONAL.
```

The r2 fence of record (the canonical bytes; 28 content lines):

```latex
\paragraph{The stationarity assembly and its localisation (bounded; not closure).}
Keep the setting of the paragraph on the transmission data of the connection sector and the
first-law identity above. The fixed-volume tensor-block stationarity \(\delta S_D=0\) of the
missing step decomposes into the stationarity itself, the area contribution, and the map from
the scaffold metric \(g^{(0)}\) to the emergent metric. The replica insertion identity above
converts the stationarity into an identity for the action insertion on the cover and records
that non-conformal tensor-block variations require a specified source deformation, the map and
the corresponding area variation, which the displayed microscopic action does not supply. The
identified transmission data of the preceding paragraphs are operator-domain data of the
one-loop operators on the cover: they determine the ray conditions, the angular spectrum and
the heat-trace coefficients, hence the area contribution, which is recorded at order
\(\LUV^2\) as the first-order area response of the replica entropy. They carry no data for the
modular Hamiltonian \(H_D=-\ln\rho_D\) or for the state variations \(\delta\rho_D\) of the
fixed-algebra identity, which is where the stationarity condition
\(\operatorname{Tr}(\delta\rho_D H_D^{(0)})=0\) lives, and the identification of \(H_D\) with
the matrix algebra is the missing step of Problem~A. The relation from \(g^{(0)}\) to the
emergent metric is not supplied: the identification of the coframe with
\(\langle\Phi\rangle/v\) is not derived, the operator assumption
Assumption~\ref{ass:emergent-op} is assumed and not derived, and its discharge is part of
Problem~F. The area contribution above is the recorded scaffold-chart response; its reading as
the emergent-metric area term requires that map. The stationarity is therefore not assembled
from the transmission data: the assembly is localised to the modular identification of
Problem~A and the map of Problem~F, and a derivation of the stationarity that invokes
Assumption~\ref{ass:dictionary} is DERIVED only after Problem~A. These statements are for the
Poisson limit, the Gaussian order, one loop, the fixed-state replica, the radial block class,
the flat cone model and the even ray count. They do not derive the stationarity, the map or
Assumption~\ref{ass:EE}, and they close nothing in Problem~B. Problem~B remains open and
PROGRAMME CONDITIONAL.
```

## Finding 2-3 correction record (proposal-record corrections)

proposal-r1.md is byte-immutable (sha1 440cfc7140a14ba07977502e81cb5fe82edcd810 / 32,625 B,
re-verified live). The corrections are recorded here; the r2 record is operative.

**Finding 2 (attribution).** Operative correction: wherever the r1 record cites "item-231
dependency record, frontier L3362", read "the standing item-227 dependency record, quoted at
frontier L3362 within the item-231 edge". The two affected r1 locations are Step 6 ("the
item-231 dependency record (frontier L3362) states that discharging it ...") and claim-table
row 9 ("item-231 dependency record, frontier L3362"). The quoted content ("would deliver the B
area clause and the induced-EH coefficient but NOT \(\delta S_D=0\) and NOT DERIVED status
for B") is verified verbatim at frontier L3362 this round and is unchanged. Zero mathematical
impact (the dependency record is cited, not derived).

**Finding 3 (citation range).** Operative correction: the phrase "independent of the
connection and of the endomorphism" is at appH L2445 (start of the line), not "L2440-2444";
the displayed flat-cone term is L2441-2444. The r1 Step 3 sentence "the flat-cone term, appH
L2440-2444, 'independent of the connection and of the endomorphism'" is corrected to "the
flat-cone term, appH L2441-2444, with the stated independence at L2445". Zero mathematical
impact (the citation range is a record pointer).

## Full payload certification (deferred from r1, now shipped)

### Canonical bytes

scratch/payload239_r2_canonical.tex — built from the Finding-1 replacement applied to the
proposal-r1.md fence of record (the replacement string extracted verbatim from review-r1.md),
greedy re-wrapped at the r1 convention (title line verbatim, body at width 94, \( ... \)
tokens unbreakable), CRLF-normalized with the wrapped-closer trailing (item-237/238
convention):

- bytes: 2,450
- backslashes: 34
- CRLF pairs: 29
- sha1: bf6ba5318e0facd2853c209c8368c952bbb4f8b0
- start: `\paragraph{` (guarded); no BOM; ASCII; no bare LF/CR; no double blank line; no
  trailing whitespace; inline \( \) balance 9/9 overall and on every line
- closer (payload tail, derived from the fence of record): `Problem~B remains open and`
  + CRLF + `PROGRAMME CONDITIONAL.` + CRLF + CRLF — the closing sentence WRAPS across two
  fence lines (the item-238 wrapped-closer pattern; the r1 fence's closer did not wrap, the
  replacement text shifted the wrap)
- fence content lines: 28 (r1: 24; +4 from the longer replacement text)

Fence-to-canonical cross-check (scratch/emit239_payload.py): the fence of record in
proposal-r2.md rebuilds byte-identically to the canonical file, AND an independent
reconstruction from the r1 fence + the review-r1.md sharpening (re-wrapped) reproduces the
fence of record and the canonical bytes exactly. EMIT CROSS-CHECK PASS.

### payload_kit guards (scratch/guard239_r2.py)

GuardConfig on the actual CRLF bytes (wrapped-closer convention): closer = the
fence-derived tail above; closer_token = `Problem~B remains open` (occurs exactly once within
the payload — the three near-identical closers of items 237/238/239 are across paragraphs in
the manuscript, and within this payload the token is unique); cite_keys=set() (pins "no
citation"); token_counts = all 10 backslash command tokens of the fence of record pinned at
their exact counts (16 occurrences: \delta 3, \rho 3, \ref 3, \LUV 1, \Phi 1, \langle 1,
\ln 1, \operatorname 1, \paragraph 1, \rangle 1), derived from the fence and cross-checked
against the build pins, so any backslash loss or count drift fires.

- escape_survival(fence source -> payload) = {} (item-144 backslash survival; the escape-tail
  guard is mindful of the item-144 false-positive class — the kit injects the \(<CR>ho
  corruption as its own positive control, which must fire)
- payload guards: CLEAN
- all 24 positive controls FIRED: bom, bare-lf, bare-cr, control-byte, double-blank,
  trailing-ws, label:no-such-label-kit, display-balance, inline-balance, brace-balance,
  long-inline, non-ascii, start, closer, closer-count, closure-claim, process-language,
  cite:NoSuchKeyKit1999, new-label, escape-tail, inline-split, double-backslash-cmd,
  orphan-name, token-count:\LUV

### Out-of-repo compile certificate (scratch/cert239_r2.py, item-108)

The canonical payload is spliced before the unique anchor in a pin-verified copy of
chapters/appH-microscopic-proofs.tex; the whole book is copied outside the repository;
pdflatex;bibtex;pdflatex;pdflatex runs there (payload_kit.compile_cert, fail_pt=2.0, scratch
dir outside the repo, trees removed after):

- sequence rc = [0, 0, 0, 0]
- undefined citations: 0; undefined references: 0; multiply defined: 0; bibtex Warning--: 0
- Overfull \hbox: total 0, >2.0pt 0, max 0.000pt — equal to the recorded baseline
  (item-237/238 certificates: 0 / 0 / 0.000pt). Right-margin discipline (directive
  2026-11-26) satisfied: the payload adds no Overfull \hbox above 2pt.
- Output written: 579 pages, 4,123,066 bytes
- PDF probes (pdftotext, flattened): 'The stationarity assembly and its localisation' x1
  (paragraph title); 'the recorded scaffold-chart response' x1 (body, new in r2)
- throwaway repo (core.autocrlf=input): git diff --check rc=0, 0 lines; injected
  trailing-space control FIRED (rc=2)
- CERT PASS (exit 0)

### PRE/POST splice accounting

| quantity | value |
|---|---|
| PRE (chapters/appH-microscopic-proofs.tex, pin-verified live) | sha1 8285d3b6f8f38c724e173f53a05025b8dd726bee, 1,364,799 B, 6,915 lines |
| INS (canonical payload) | sha1 bf6ba5318e0facd2853c209c8368c952bbb4f8b0, 2,450 B, CRLF=29 |
| POST (independent slice recomputation) | sha1 681437c7bbeba54084fc1aef3b8ba6770a17d022, 1,367,249 B |
| byte accounting | 1,364,799 + 2,450 = 1,367,249 (exact) |
| line accounting | 6,915 + 29 = 6,944 lines (+29 added, 0 deletions; payload POST lines 2373-2401) |

- Anchor re-verified live: `\paragraph{Which first law is established (conditional; not
  closure).}` occurs EXACTLY ONCE in PRE (L2373, byte offset 345278), preceded by a CRLF
  blank line (splice_before assert), and exactly once in POST.
- PRE is preserved byte-for-byte outside the insertion point:
  post[:i] + post[i+len(payload):] == pre (independent slice recomputation), so the
  item-235/236/237/238 payloads are kept verbatim; the item-238 canonical payload
  (scratch/payload238_r2_canonical.tex, 3,752 B, sha1 3f1449dd1a174c4ccdd5f838e9f1225f8af0f7bc)
  is additionally checked to occur exactly once in PRE and exactly once in POST.
- The payload is absent from PRE (splice_before assert); POST = PRE with the payload inserted
  immediately before the anchor, keeping the blank-line join (the payload ends with its own
  closer CRLF CRLF, so the anchor paragraph follows unchanged).
- The Problem B label lines (appH L2202-2205, "Status: OPEN. Priority: CRITICAL PATH.
  Completion: PROGRAMME CONDITIONAL. ...") are byte-identical in POST (the insertion point is
  after them; slice identity proves it).
- The POST bytes exist only inside the out-of-repo certificate run (scratch trees removed);
  the POST pin is the certificate's spliced-copy pin, not a repository state. No manuscript
  file was touched.

### Explicit statements

- No citation is asserted: the payload adds no \cite (cite_keys=set(), guarded); no BibTeX
  entry is added or changed; citecheck is not applicable.
- No status, priority or completion label is proposed or changed: Problem B stays
  OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL (ch17 gating on Problem A unchanged).
- No closure by scope: the payload is a bounded localisation that closes nothing; it ends
  "Problem~B remains open and PROGRAMME CONDITIONAL" with its non-treatment list.
- Spacetime remains emergent: nothing in the payload makes the metric fundamental; the
  Finding-1 sharpening strengthens this by naming the area term as the scaffold-chart response.
- scripts/build_check.py and scripts/make_digest.py were NOT run (orchestrator-exclusive).
- No git write command was run (read-only only).

## Claim classification

No new mathematical claim is made this round. Classification of the round's outputs:

- The Finding-1 adoption and its byte-diff: established (the replacement string is extracted
  verbatim from review-r1.md and asserted unique in both the review and the r1 body; the
  reversal identity `new_text.replace(NEW, OLD) == r1_text` proves confinement to the OLD
  region).
- The Finding 2-3 corrections: established (the frontier L3362 and appH L2445 passages
  re-verified live this round; both are record-pointer corrections with zero mathematical
  impact).
- Canonical bytes, guard results, certificate results: established (reproducible via the pack
  below; every number above is the recorded tool output, none copied without re-running this
  round).
- The r1 mathematics (accepted verdict): unchanged; its classification stands — the
  decomposition and first-law identity (established, recorded), the area response
  (PROGRAMME-CONDITIONAL, recorded, cited not re-derived), the localisation (conditional,
  structural witness, independently re-derived by the gatekeeper at r1).

## Proposed changes

Manuscript: the payload of record is the r2 fence above (Finding 1 adopted). Integration
remains a separate step after the gatekeeper's r2 ACCEPT: insert-only at the verified anchor
(appH L2373, unique, CRLF), between the item-238 payload and the anchor paragraph, by the
integrator alone. No other manuscript change.

## Verification scripts (reproduction pack)

All commands run from the repository root. Expected invariant outputs are the pins below.

1. `python -I scratch/build239_payload.py`
   -> BUILD PASS; r2 fence lines 28; bytes 2450; backslashes 34; CRLF pairs 29; sha1
   bf6ba5318e0facd2853c209c8368c952bbb4f8b0; tokens 16 occurrences / 10 distinct; writes
   scratch/payload239_r2_canonical.tex.
2. `python -I scratch/emit239_payload.py`
   -> EMIT CROSS-CHECK PASS; "rebuilt payload == canonical : True"; "independent
   reconstruction : True"; same pins.
3. `python -I scratch/guard239_r2.py`
   -> "escape_survival diffs (must be {}): {}"; "payload guards: CLEAN"; all CTRL-* FIRED
   lines; "GUARD PASS".
4. `python -I scratch/cert239_r2.py` (several minutes; the only step invoking pdflatex,
   out of repo)
   -> anchor PRE line 2373 -> POST line 2402; payload POST lines 2373-2401; Problem B label
   lines L2202-2205 byte-identical; item-238 payload exactly once in PRE and POST; sequence
   rc=[0,0,0,0]; undefined citations/references/multiply-defined 0/0/0; Overfull total 0,
   >2.0pt 0, max 0.000pt; 579 pages; probes x1 each; git diff --check rc=0 + control FIRED;
   PRE 8285d3b6.../1,364,799 B; INS bf6ba531.../2,450 B; POST 681437c7.../1,367,249 B;
   CERT PASS; exit 0.
5. `python -I scripts/payload_kit.py selftest`
   -> PASS, 23 controls.
6. Pack re-run: `python -I proposals\239-b-stationarity-assembly\verify239_r1.py`
   -> exit 0; "TOTAL: 22 checks, 0 failures"; "ALL CHECKS PASS"; stdout byte-identical to
   the pinned verify239_r1_output.txt (sha1 c12bad3f4cf3a8b70645b04160b4e7c7bcdf304e,
   1,426 B).
7. `python -I proposals\239-b-stationarity-assembly\verify239_r2.py`
   -> the r2 record checks (replacement provenance, byte-diff confinement, canonical pins,
   Finding 2-3 correction anchors); exit 0.

### r1 pack re-run confirmation

The r1 pack was re-run this round with stdout/stderr captured in memory (the immutable
output file untouched): exit 0; "TOTAL: 22 checks, 0 failures"; "ALL CHECKS PASS"; stdout
byte-identical to verify239_r1_output.txt at the pinned hash. All r1 artifacts remain
byte-immutable (re-verified live this round):

- proposal-r1.md: sha1 440cfc7140a14ba07977502e81cb5fe82edcd810, 32,625 B
- review-r1.md: sha1 92190acebc9c31da2573ef6c261f22ad549999a3, 16,998 B
- verify239_r1.py: sha1 eac7f20e893289fa568e25988934beb93e2f0de9, 10,967 B
- verify239_r1_output.txt: sha1 c12bad3f4cf3a8b70645b04160b4e7c7bcdf304e, 1,426 B
- JOURNAL.md: sha1 63a1825b30094179d3327adf20a6f8a10dbe703e, 3,230 B (pre-r2-entry; the
  r2 entry is appended this round, old hash recorded in the journal)

## Decisions Taken

- **Finding 1 (RESEARCHER-DECISION): ADOPT the gatekeeper's exact sharpening.** Reasons:
  (i) precision — it separates the two records the r1 sentence compressed (the operator
  assumption ass:emergent-op vs the separately "not derived" coframe↔\(\langle\Phi\rangle/v\)
  identification at appH L5289-5292); (ii) emergent-spacetime discipline — it names the area
  contribution as the recorded scaffold-chart response whose emergent-metric reading requires
  the map, so no downstream reader can mistake it for an emergent-metric result; (iii) it adds
  no new physics and no new assumption (the gatekeeper's classification; recorded content
  only); (iv) it favours the infrared / full-GR derivation route by recording exactly what a
  downstream derivation must still supply. Rejected alternative: keeping the r1 fence
  verbatim (the dispatch permits this, but the sharpening is strictly more accurate about the
  two records and the area term's status, and the gatekeeper supplied exact text, so adopting
  it loses nothing). The replacement string is extracted programmatically from review-r1.md
  (provenance, not retype).
- **Findings 2-3: ADOPT as proposal-record corrections** (r2 record operative; r1
  byte-immutable). Rejected alternatives: leaving the attributions (the corrections are
  verifiable against the live files and cost nothing); editing proposal-r1.md (violates
  byte-immutability).
- **Re-wrap convention:** title line verbatim, body greedy-wrapped at width 94 with
  \( ... \) tokens unbreakable — verified to reproduce the r1 body exactly, so the convention
  is the r1 convention, not a new one. Rejected alternative: in-place long lines (violates
  the lineage wrap convention and the per-line inline-balance guard would still hold, but the
  source would be inconsistent with items 235-238).
- **Closer derivation:** the wrapped-closer tail is derived from the fence of record's own
  final two lines ("Problem~B remains open and" + "PROGRAMME CONDITIONAL."), matching the
  item-238 wrapped-closer convention with this payload's actual wrap; closer_token = the
  once-occurring phrase "Problem~B remains open". Rejected: the item-237 single-line closer
  (this payload's closer wraps, so the item-237 closer bytes do not match).
- **token_counts:** pinned all 10 command tokens (16 occurrences) derived from the fence of
  record, cross-checked against the build pins. Rejected: a subset pin (the dispatch requires
  pinning every backslash token).
- **Certificate probes:** the paragraph title plus one body phrase present in the payload;
  both probed.
- **scratch/ location for the certification artifacts** (build/emit/guard/cert scripts and
  the canonical .tex): the coordinator dispatch names scratch/payload239_r2_canonical.tex
  explicitly and the guard hook's ALLOWED_ALWAYS set includes scratch/; the item-237/238
  precedent placed exactly these artifacts in scratch/. All other r2 artifacts (proposal-r2.md,
  verify239_r2.py, JOURNAL.md entry) are in the proposal folder.

## Milestone assessment

None (routine). The gatekeeper's r1 verdict records MILESTONE: none; this round changes no
mathematics (one wording sharpening of recorded content, adopted from the review), adds no
milestone-triggering result, and ships the certification the r1 round deferred. No MILESTONE.md
trigger fires.

## Status-label recommendation

None. The critical-path list is unaffected: Problem B stays OPEN / CRITICAL PATH /
PROGRAMME CONDITIONAL (ch17 gating on Problem A). No label edit is proposed; the r1
derivation stands with all source pins re-verified live this round.

## Author decision needed

None.

## Remaining open step

Problem B's original target remains open. The accepted r1 localisation stands: the assembly
from the transmission data does not reach the stationarity; the missing ingredient sits on the
modular/state side (Problem~A's modular identification, the upstream gate, author-parked on
the routable side) and the map side (Assumption~\ref{ass:emergent-op}, Problem~F). The
payload's non-treatment list (the item-238 open inputs: non-radial backgrounds; per-ray or
non-uniform data; the matrix-fibre lift; the Dirac half of the locality assumption; edge modes
of the gauge sector; the polyhomogeneous expansion; the finite-matrix continuum limit) is
unchanged, and per the r1 localisation none of these can decide the stationarity from the
transmission-data side. Integration of the certified payload is the orchestrator's next step,
not part of this round: insert-only at the verified anchor (appH L2373, unique, CRLF),
between the item-238 payload and the anchor paragraph, after the gatekeeper's r2 ACCEPT.

## Special instructions for the gatekeeper (r2)

- Scope of this round: certification + the Finding-1 wording adoption + two record
  corrections. The r1 mathematics is accepted as-is; there are no new derivations to re-check
  beyond the r1 ones.
- The payload fence of record is the r2 fence (Finding 1 ADOPTED): verify the canonical bytes
  against the proposal-r2.md fence AND against the independent reconstruction from the r1
  fence + the review-r1.md sharpening (the emit script does both); the byte-diff against the
  r1 fence is confined to the replacement region (the build asserts the reversal identity).
- The Finding 2-3 corrections are record-pointer corrections only (attribution and citation
  range); no mathematical content changes.
- Reproduction pack order: build -> emit -> guard -> selftest -> cert (cert takes several
  minutes; it is the only step that invokes pdflatex, out of repo). The r1 pack re-run must
  be byte-identical at sha1 c12bad3f...; any drift means the environment changed, not the
  pack.
- JOURNAL.md: the r2 entry is APPENDED (the r1 entry is untouched; the old hash is recorded
  in the r2 entry). proposal-r1.md, review-r1.md, verify239_r1.py and
  verify239_r1_output.txt are untouched (hashes above).
- No manuscript text is asserted: nothing is integrated; the POST bytes exist only in the
  out-of-repo certificate run (the POST pin is the certificate's spliced-copy pin, not a
  repository state).
- What must not be asserted: no citation support claim (none added), no closure (the payload
  closes nothing), no label change, no milestone, no DERIVED status for B (the ch17 gating is
  restated in the payload).