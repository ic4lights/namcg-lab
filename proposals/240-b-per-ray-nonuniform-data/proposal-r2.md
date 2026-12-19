# Proposal 240-b-per-ray-nonuniform-data, round r2

Round r2 of edge `B.nonblock-h2-per-ray-nonuniform-data` (Problem B), addressing gatekeeper
review-r1 (`review-r1.md`, sha1 `e1cb17742377ce6d251f30d846ca4c7eebe82661` / 29,468 B;
VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: RESEARCHER-DECISION |
PROGRESS: first | OPEN: 0/3). Obligations R0-R6 of the review's "Recommended disposition".

**Pin discrepancy recorded (dispatch vs disk).** The r2 dispatch quoted the review as
"sha1 e1cb17742377ce6d46ca4c7eebe82661" — 32 hex characters (a sha1 is 40) and not a prefix
of the actual hash. The file was identified by size (29,468 B, matching) and content; the
actual review-r1.md pin is `e1cb17742377ce6d251f30d846ca4c7eebe82661` / 29,468 B. Recorded
here and in JOURNAL.md r2 item 0. No other pin mismatched.

## Result

r2 is **wording-only and certification-only**. All three required corrections are adopted
(Major 1 as the review-sanctioned clarifying variant; Majors 2-3 as the review's corrected
sentences, verbatim modulo line wrapping), Minors 3-4 are adopted (same payload regions),
Minors 1-2 are fixed in the verification script (comments only; re-run output byte-identical),
Minor 5 and Observation 2 are corrected in this record (proposal-r1.md is byte-frozen).

The corrected payload is re-emitted under the DIRECTED item-239 lineage convention
(`scratch/payload240_r2_canonical.tex`, sha1 `9e60554611f343c91b3d51ba8162cab6d98d0eb6` /
5,052 B / 73 CRLF pairs, trailing blank line embedded inside the file) and re-certified
end to end:

- payload_kit hygiene guards CLEAN on the final bytes; **all 24 positive controls FIRED**;
  `payload_kit.py selftest` PASS (23 controls);
- minimal-document margin scan re-confirmed: **zero Overfull \hbox** (and zero Underfull),
  both passes EXIT=0;
- splice accounting (kit + independent recompute): **POST prediction sha1
  `b6bc2d8609eecbc1cd56d53b46c5e6b822e862c8` / 1,372,301 B / 7,017 CRLF pairs**
  (= 1,367,249 + 5,052 exactly; +73 lines / 0 deletions); prefix and suffix byte-identical;
  Problem B label lines L2202-2205 byte-identical; item-239 payload block verbatim exactly
  once; anchor count==1 (PRE L2402 -> POST L2475);
- out-of-repo compile certificate **PASS**: rc [0,0,0,0], 0 undefined citations/references,
  0 multiply defined, 0 Overfull \hbox (max 0.000pt, baseline-equal), 581 pages, all three
  content probes x1 (including the corrected Finding-3 text), throwaway `git diff --check`
  rc=0 with the trailing-space control FIRED.

The mathematics is unchanged from r1 (review found C1-C6 fully sound); r2 introduces **no new
claims**. Problem B stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL; no DERIVED claim; no
closure by scope; spacetime remains emergent.

## Revision record (every finding -> disposition -> exact edit)

### Majors (required, R0)

**Major 1 / Finding 1** — payload block 1 asserted the uniform monodromy was `\(M=(JP)^{2n}\)`;
the traversal-ordered product is `\(M=(PJ)^{2n}\)` (the two are conjugate, not equal).
**Disposition: ADOPTED as the CLARIFYING VARIANT** (review-sanctioned option; the dispatch
allowed either the minimal fix or the variant, with the disposition recorded). The variant is
chosen over the minimal fix because it also records the conjugacy to the classification's
convention (appH L2252-2254: `T(\mu)=\operatorname{tr}(JP)`), which is exactly the point on
which r1 erred, and it contains the minimal fix's correction verbatim. The conjugacy
`M_JP = P^{-1} M_PJ P` is an established identity, independently verified by the r1 script
(S6.G2a, residual 1.11e-16). Payload edit A below.

**Major 2 / Finding 2** — the r1 sentence "Reversing the traversal reverses the word and
changes \(\operatorname{tr}M\) in general" conflates the formal word reversal (trace-sensitive,
S6.G4, |dtr| = 2.14) with the physical traversal reversal `M -> M^{-1}` (trace-preserving in
SL(2)). **Disposition: ADOPTED — the review's corrected sentence verbatim** (only the line
wrapping differs):

> Reversing the order of the factors changes \(\operatorname{tr}M\) in general, while
> interchanging the two factors of each product is the conjugation \(M\mapsto P^{-1}MP\),
> which leaves the spectrum unchanged.

Payload edit A below.

**Major 3 / Finding 3** — "the \(2n\) rays fall in pairs over the two sides of the slice" is
wrong and ambiguous under the cover convention. **Disposition: ADOPTED — the review's
corrected sentence verbatim** (only the line wrapping differs):

> angular projection is \(\chi\bmod 2\pi\): the \(2n\) rays fall over the two halves of the
> slice in the transverse chart, \(n\) rays over each (even \(j\) over \(x^1>0\), odd \(j\)
> over \(x^1<0\)), and the deck transformations are the sheet shifts
> \(\chi\mapsto\chi+2\pi k\).

Re-derived independently before adoption: rays sit at \(\chi_j=j\pi\), \(\ell=\pi\); the sheeted
projection is \(\phi=\chi\bmod 2\pi\); even \(j\) project to \(\phi=0\) (the \(x^1>0\) half of
the slice in the transverse chart, whose angle is measured from the \(x^1\) axis) and odd \(j\)
to \(\phi=\pi\) (the \(x^1<0\) half); \(n\) rays per half; the deck is \(\chi\mapsto\chi+2\pi k\).

### Minors (optional, R-flags RESEARCHER-DECISION; dispositions recorded)

**Minor 1** — `verify240_r1.py` L16 header comment "(J P)^{2n}". **FIXED** (R5-directed):
now "(P J)^{2n}". Comment-only, byte-length-neutral.

**Minor 2** — `verify240_r1.py` L99 `monodromy()` docstring labels the reversal control
"injected error G3"; the reversal control is S6.G4. **FIXED** (R5-directed): G3 -> G4.
L98 (`order='JP' -> factors J@P (injected error G2)`) was NOT flagged by the review and G2
remains the correct family label (the final encoding is the S6.G2a conjugacy check + the S6.G2b
entrywise control); left untouched (minimal change). Both fixes recorded in JOURNAL r2 item 1.

**Minor 3** — "The roots of the trace condition are the angular spectrum" conflates the roots
(\(\mu\)) with the angular spectrum (the set of \(\mu^2\), appH L2262, re-verified live).
**Disposition: ADOPTED.** Payload edit D below: "The roots \(\mu\) of the trace condition give
the angular spectrum and hence the spectral input to the heat-trace coefficients and the area
contribution of the localisation above".

**Minor 4** — "its additional factor being a rotation along \(\Sigma\)" is loose.
**Disposition: ADOPTED**, mirroring appH L3145 (re-verified live: "\(I\) is \(R_\pi\) composed
with the rotation by \(\pi\) of the \((x^3,x^4)\) plane"). Payload edit C below: "its additional
factor being the rotation by \(\pi\) of the \((x^3,x^4)\) plane".

**Minor 5** — r1 remaining-open-step item 5 said "Its exact hypothesis class is the uniform
\(\tau=1\) family", dropping \(\sigma<0\); the registered no-go class (appH L2274-2278,
no_gos_summary 56) is uniform \(\tau=1\) **AND** \(\sigma<0\). **Disposition: ADOPTED in this
record** (proposal-r1.md is byte-frozen): the corrected item 5 reads — "Its exact hypothesis
class is the uniform \(\tau=1\) family with \(\sigma<0\) (the registered class, appH
L2274-2278); the no-go is NOT re-attempted or extended here." See "Remaining open step" below.

### Observations (no package action required)

**Observation 1** (item-235 integrated wording "With \(P\) the transfer matrix across one ray
and \(J\) the jump", author-directed pre-existing): **no action**, per dispatch. (The payload's
own description "the arc transfer \(P\) of the classification" is the correct one and is
unchanged in r2.)

**Observation 2** (record pointer imprecision): r1 cited "L2297/L3130" for the deck-invariant
doubled coefficient fields. **FIXED in this record text only**, with the corrected pointers
re-verified live before writing: the "doubled data on every sheet" statement is appH **L3130**
(verified: "the integral on the \(n\)-sheeted cover with the doubled data on every sheet: the
coefficients on \(H_-\) and their image under \(P\) on \(H_+\)"); item-236's doubling statement
is **L2291-2293** (verified: "doubles the coefficient fields ... the doubled coefficients enter
as a bounded jumping potential"); **L2297 is the cyclic-monodromy sentence** (verified: "with
the cyclic monodromy as the sector condition"). No payload or manuscript change.

### R5 script re-run

`verify240_r1.py` (comments-only edits above) re-run with `python -I`: output BYTE-IDENTICAL
to the r1 run (deterministic `rng(240)`): "SUMMARY: 39 checks, 11 positive controls;
FAILS=0, CONTROLS-MISSED=0", "RESULT: ALL GREEN", EXIT=0. Old pins recorded before
supersession (JOURNAL r1 item 6 / r2 item 1): script `df2234906a0eb6cc89328099836bb0c81d2be4a7`
/ 33,327 B; output `2935508d4acfd699372b8bd3571b3ea5c07910fa` / 7,731 B. New pins: script
`b15654b142c3c4292cd3ab650a73037b7baa2788` / 33,327 B; output unchanged
`2935508d4acfd699372b8bd3571b3ea5c07910fa` / 7,731 B.

### The four payload edits (exact, r1 -> r2 canonical)

Raw-byte blocks as applied by `gen240_r2.py` (each old block asserted `count==1` in the pinned
r1 payload `f84555e1bf43cd2703436e0236a05d19b8b8c828` / 4,884 B):

**Edit A** (Major 1 clarifying variant + Major 2 exact; block-1, r1 L20-25 -> 7 lines):

old:
```
shift are the uniform ones. For uniform data \(M=(JP)^{2n}\) and
\(\operatorname{tr}M=2T_{2n}(T(\mu)/2)\), recovering the branch equation above, with the free
lattice \(\mu\in\tfrac1n\mathbb{Z}\) at \((\tau,\sigma)=(1,0)\). Reversing the traversal
reverses the word and changes \(\operatorname{tr}M\) in general, while interchanging the two
factors of each product is the conjugation \(M\mapsto P^{-1}MP\), which leaves the spectrum
unchanged. When the data have period \(n\), \(\tau_{j+n}=\tau_j\) and
```
new:
```
shift are the uniform ones. For uniform data \(M=(PJ)^{2n}\), conjugate to the
classification's \((JP)^{2n}\), and \(\operatorname{tr}M=2T_{2n}(T(\mu)/2)\), recovering
the branch equation above, with the free lattice \(\mu\in\tfrac1n\mathbb{Z}\) at
\((\tau,\sigma)=(1,0)\). Reversing the order of the factors changes
\(\operatorname{tr}M\) in general, while interchanging the two factors of each product is
the conjugation \(M\mapsto P^{-1}MP\), which leaves the spectrum unchanged. When the data
have period \(n\), \(\tau_{j+n}=\tau_j\) and
```

**Edit B** (Major 3 exact; block-2, r1 L48-49 -> 3 lines):

old:
```
angular projection is \(\chi\bmod 2\pi\): the \(2n\) rays fall in pairs over the two sides of
the slice, and the deck transformations are the sheet shifts \(\chi\mapsto\chi+2\pi k\). The
```
new:
```
angular projection is \(\chi\bmod 2\pi\): the \(2n\) rays fall over the two halves of the
slice in the transverse chart, \(n\) rays over each (even \(j\) over \(x^1>0\), odd \(j\) over
\(x^1<0\)), and the deck transformations are the sheet shifts \(\chi\mapsto\chi+2\pi k\). The
```

**Edit C** (Minor 4; block-2, r1 L53-55 -> 4 lines):

old:
```
additional factor being a rotation along \(\Sigma\). The data invariant under the \(k=0\) lift
are exactly the uniform data, so the uniformity of the classification is the equivariance
condition of the shift used in the reduction. When \(n\) is odd the half-turn
```
new:
```
additional factor being the rotation by \(\pi\) of the \((x^3,x^4)\) plane. The data
invariant under the \(k=0\) lift are exactly the uniform data, so the uniformity of the
classification is the equivariance condition of the shift used in the reduction. When
\(n\) is odd the half-turn
```

**Edit D** (Minor 3; block-2, r1 L62-63 -> 2 lines):

old:
```
not equivariant under the chosen lift. The roots of the trace condition are the angular
spectrum and hence the spectral input to the heat-trace coefficients and the area
```
new:
```
not equivariant under the chosen lift. The roots \(\mu\) of the trace condition give the
angular spectrum and hence the spectral input to the heat-trace coefficients and the area
```

All other payload bytes are unchanged from r1 (heading line 1, block boundaries, both scoped
status sentences, and the closer are byte-identical; verified by the generator's
gone/present assertions and the escape-survival diff).

## Target and status

- Problem: `B.nonblock-h2-per-ray-nonuniform-data` (Problem B), frontier edge dispatch.
- Current status (appH ledger label L2202-2205, byte-verified identical in PRE and POST):
  **Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL.** The first-law
  identity is established, but the stationarity condition for the tensor block is not derived.
- Original target: derive \(\delta S_D=0\) for the NAMCG doubling gluing from the microscopic
  dynamics with the area contribution related to the emergent metric; B reaches DERIVED only
  after Problem A (ch17 gating; order D1 -> C -> F -> N -> B -> G).
- Dependencies: items 235-239 integrated results (PROGRAMME-CONDITIONAL, consumed lineage);
  Problem A (modular identification of \(H_D\), author-parked) and the Problem F map gate B.
- r2 changes no status, no scope, no dependency; it corrects wording and re-certifies.

## Source reading

Digest + targeted reads (r1 was the same; the digest was current at r1 dispatch). r2 targeted
reads, in full or at the cited ranges:

- `review-r1.md` in full (29,468 B): verdict, checks C1-C8, Majors 1-3, Minors 1-5,
  Observations 1-2, Recommended disposition R0-R6, Corrected snippets, cleanup record.
- `scripts/payload_kit.py`: `read`, `to_crlf_payload`, `bib_keys`, `GuardConfig`, `guards`,
  `escape_survival`, `positive_controls`, `check_payload`, `splice_before`, `splice_report`,
  `compile_cert`, CLI, `selftest` (re-read of the API before use).
- `reports/ledger.md`: ## 235 (escape-tail false-positive class, L7696 — checked against every
  r2 payload line start before guard configuration; no payload-side workaround needed),
  ## 236 (canonical scratch payload convention), ## 237/238/239 (compile-certificate baselines:
  0 Overfull >2pt, max 0.000pt, 579 pages, rc [0,0,0,0], 0 undefined; item-239 selftest PASS).
- `chapters/appH-microscopic-proofs.tex` live regions (read-only): PRE pin re-verified
  (`681437c7bbeba54084fc1aef3b8ba6770a17d022` / 1,367,249 B / 6,944 CRLF pairs); anchor L2402
  (count==1, preceded by `\r\n\r\n`); label lines L2202-2205; paragraph map L2288-2402 (item
  236-239 payloads); item-239 block L2373-2401; L2252-2254 (`T(\mu)=\operatorname{tr}(JP)`);
  L2262 (angular spectrum = set of \(\mu^2\)); L3130 ("doubled data on every sheet"); L3145
  (rotation-by-\(\pi\) mirror); L2291-2293 and L2297 (Observation-2 corrected pointers).
- `proposals/240-b-per-ray-nonuniform-data/`: `proposal-r1.md` (remaining-open-step and
  special-instructions sections; byte-frozen, not edited), `JOURNAL.md` in full (appended once).
- `bib/namcg.bib` via `pk.bib_keys` (payload has 0 `\cite`; keys used only to arm the cite
  positive control).

Not re-read in r2 (unchanged, covered by r1 full reads and the review's independent
re-derivation): ch17 gating passages, frontier edge record, items 235-238 proposals/reviews.

## Research and reasoning

**Mathematics (unchanged from r1; review C1-C6 fully sound).** The r1 derivation established,
within the exact hypotheses (flat cone of total angle \(2\pi n\), scalar field without matrix
fibre, Wronskian-conserving ray-dependent jump family with \(\tau_j>0\), \(\sigma_j\) real,
rays \(\chi_j=j\pi\), \(\ell=\pi\)): C1 the per-ray monodromy trace condition
\(\operatorname{tr}M(\mu)=2\), \(M=(PJ_{2n-1})\cdots(PJ_0)\in SL(2,\mathbb{R})\), equivalent to
single-valuedness; C2 the uniform recovery of the integrated branch equation
\(\operatorname{tr}M=2T_{2n}(T(\mu)/2)\) and spectrum (free lattice \(\mu\in\tfrac1n\mathbb{Z}\));
C3 the conjugacy \(M_{JP}=P^{-1}M_{PJ}P\) and formal-word-reversal trace sensitivity
(physical reversal preserves \(\operatorname{tr}M\)); C4 the period-\(n\) reduction
\(M=Q^2\), \((\operatorname{tr}Q)^2=4\), the \(n=1\) recovery \(T=\pm2\) and the \(n=2\) closed
form; C5 the lift analysis within the cover convention (the symmetries do NOT impose
non-uniform data; the per-ray class is the non-equivariant class); C6 the consumed lineage
(items 235-239). All of this is verified by `verify240_r1.py` (39 checks, 11 controls, ALL
GREEN) and was independently re-derived by the gatekeeper. r2 does not touch it.

**r2 edit justifications (re-derived, not copied).**

- Edit A: in the uniform case every factor is \(PJ\), so the traversal product is
  \(M=(PJ)^{2n}\); the classification writes \(T(\mu)=\operatorname{tr}(JP)\) (appH L2254), and
  \(M_{JP}=P^{-1}M_{PJ}P\) (script S6.G2a, residual 1.11e-16) — the clarifying variant records
  exactly this relation. The corrected Finding-2 sentence separates the formal word reversal
  (changes \(\operatorname{tr}M\), S6.G4, |dtr| = 2.14) from per-factor interchange (conjugation
  by \(P\), spectrum-preserving). Both sentences now state C3 correctly.
- Edit B: parity assignment re-derived above (rays \(j\pi\) project to \(\phi\in\{0,\pi\}\);
  \(x^1>0\) is the \(\phi=0\) half of the slice in the transverse chart).
- Edit C: appH L3145 states \(I\) is \(R_\pi\) composed with the rotation by \(\pi\) of the
  \((x^3,x^4)\) plane; the payload now mirrors that phrase verbatim instead of the loose
  "rotation along \(\Sigma\)".
- Edit D: appH L2262: the spectrum is the set of \(\mu^2\) with \(T(\mu)=2\cos(\pi k/n)\); the
  roots of \(\operatorname{tr}M=2\) are the \(\mu\)'s, which "give" the angular spectrum. The
  T2 limitation is unchanged: the area-response coefficient is NOT computed, and no
  stationarity claim is made (item-239 localisation: the transmission data carry no data for
  \(H_D\), \(\delta\rho_D\)).

**R1 convention (directed).** Item-239 lineage: the trailing blank line is EMBEDDED INSIDE
`scratch/payload240_r2_canonical.tex` (file ends `\r\n\r\n`); the splice is a pure byte-string
insertion before the anchor; POST = PRE + len(payload file bytes). The r1 file-external
convention is NOT used. The byte count and POST are recomputed independently from the live PRE
(1,367,249 + 5,052 = 1,372,301); r1's 1,372,135 is not carried forward. The accountings differ
by construction and only the r2 numbers are operative: r1 inserted 4,884 B (payload ending in a
single CRLF) plus one external blank line (2 B) = 4,886 B (POST 1,372,135); r2 inserts
5,052 B with the trailing blank line internal. The 166 B difference
(1,372,301 - 1,372,135 = 5,052 - 4,886 = 166) is exactly the net size of the four edits.

**R2 guard configuration rationale.** The lineage near-identical-closer accommodation does not
apply: the r2 payload deliberately does NOT end with the standard closer
("Problem~B remains open and PROGRAMME CONDITIONAL."), per review-236 finding 4 and the r1
disposition. Instead: `closer` pinned to the exact tail bytes
`b"stationarity or to the missing step of Problem~B.\r\n\r\n"` (count==1, embedded blank line
included); `closer_token=b"add no closure to the"`; `token_counts` pinning both closer tokens
at 1 each (guard-style counts with the `(?![A-Za-z])` lookahead verified on the real bytes);
`extra_forbidden` registers the standard closer phrase as forbidden
(`std-closer-absent`). `cite_keys` set from `bib/namcg.bib` so the cite control is generated
(payload has 0 `\cite`, 0 `\ref`); `max_inline=90` with the smallmatrix inline body at exactly
90 B (guard is strict `>`, verified programmatically, not by hand); `escape_checks` on with
`allow_inline_split=False`; the ledger ## 235 escape-tail false-positive class checked against
every payload line start with the kit's own regex (clean; the "angular..." line starts are
regex-safe because the fragment "angle" is followed by the letter "a").

**R3 page-count accounting.** The recorded baseline is 579 pages (items 237-239 certificates,
tree including items 235-239 payloads, excluding item 240). The r2 certificate compiles the
tree WITH the 73-line r2 payload spliced in: 581 pages = 579 + 2, the expected growth of the
inserted payload. Overfull/undefined/rc all baseline-equal.

## Claim classification

- C1-C6 (r1, per the review's independent re-derivation): **established/conditional as
  classified in review-r1** (C1-C5 DERIVED model-internal; C6 PROGRAMME-CONDITIONAL consumed
  lineage). Unchanged by r2; the payload wording now states C2/C3/C5 correctly.
- Edit A conjugacy clause ("conjugate to the classification's \((JP)^{2n}\)"): **established
  identity** (\(M_{JP}=P^{-1}M_{PJ}P\); script S6.G2a, residual 1.11e-16).
- Edit A reversal sentence: **established** (formal reversal trace-sensitivity S6.G4;
  physical reversal trace-preservation in SL(2)).
- Edit B cover-parity sentence: **established within the model class and cover convention**
  (rays \(j\pi\), projection \(\chi\bmod 2\pi\); re-derived above; part of C5).
- Edit C mirror phrase: **established** (mirrors appH L3145, verified live).
- Edit D roots/spectrum phrasing: **established** (appH L2262, verified live).
- Minor 5 corrected no-go class ("uniform \(\tau=1\) AND \(\sigma<0\)"): **record-level,
  established** (appH L2274-2278; no_gos_summary 56).
- Observation 2 corrected pointers: **record-level, established** (verified live above).
- No conjecture, no phenomenological input, and no unresolved step is added or altered by r2.

## Proposed changes

**Manuscript (integrator's splice; nothing is edited here):**

- Insert `scratch/payload240_r2_canonical.tex` (sha1 `9e60554611f343c91b3d51ba8162cab6d98d0eb6`,
  5,052 B, CRLF, UTF-8 no BOM, ends `\r\n\r\n` — the trailing blank line is internal to the
  file) immediately before the unique anchor
  `\paragraph{Which first law is established (conditional; not closure).}`
  (appH PRE L2402, count==1, preceded by a blank line), using the kit's `splice_before`
  semantics.
- POST prediction (independently recomputed; the integrator must reproduce it byte-exactly or
  re-derive its accounting): sha1 `b6bc2d8609eecbc1cd56d53b46c5e6b822e862c8`, 1,372,301 B,
  7,017 CRLF pairs; anchor moves PRE L2402 -> POST L2475; payload occupies POST L2402-2474;
  +73 lines / 0 deletions; prefix and suffix byte-identical to PRE.
- A record copy of the spliced bytes is saved at
  `proposals/240-b-per-ray-nonuniform-data/appH-spliced-r2.tex` (same pin as the POST
  prediction; item-235/237 precedent).
- The r1 payload fence inside `proposal-r1.md` §Proposed changes is SUPERSEDED by this r2
  canonical payload (proposal-r1.md is byte-frozen and is not edited; `payload_240_r1.tex` is
  also not edited — it remains the pinned r1 record).
- No other file changes: no bib edits (payload has no `\cite`), no label changes, no ch17
  changes, no stale passages elsewhere in the manuscript (the r1 payload was never integrated,
  so no integrated text carries the corrected wording's antecedents).

## Verification scripts

All scripts and outputs live in `proposals/240-b-per-ray-nonuniform-data/` (plus the canonical
payload in `scratch/`). Reproduction pack — exact re-run commands (run from the repo root
unless stated) and the expected invariant output:

1. **Derivation pack re-run** (R5):
   `cd proposals/240-b-per-ray-nonuniform-data && python -I verify240_r1.py`
   Expected: `SUMMARY: 39 checks, 11 positive controls; FAILS=0, CONTROLS-MISSED=0`,
   `RESULT: ALL GREEN`, EXIT=0; saved output `verify240_r1_output.txt` sha1
   `2935508d4acfd699372b8bd3571b3ea5c07910fa` / 7,731 B (byte-identical to the r1 run;
   deterministic `rng(240)`). Script pin `b15654b142c3c4292cd3ab650a73037b7baa2788` / 33,327 B
   (superseded r1 pin `df2234906a0eb6cc89328099836bb0c81d2be4a7` / 33,327 B recorded in
   JOURNAL r2 item 1).
2. **Kit selftest** (R2):
   `python -I scripts/payload_kit.py selftest`
   Expected: `SELFTEST PASS (23 positive controls fired; splice/replace/bib invariants hold)`.
3. **Canonical payload generator** (R0/R1):
   `cd proposals/240-b-per-ray-nonuniform-data && python -I gen240_r2.py`
   (script `gen240_r2.py` sha1 `670cde475e0e09477968c31130cb04e55d87d1a0` / 9,202 B; output
   `gen240_r2_output.txt` sha1 `7c9550cbed71cb65631ad5503b0cd5267d1a53f2` / 1,203 B).
   Expected invariants: r1 pin assert passes; four edits each `count==1`;
   `CANONICAL: sha1 9e60554611f343c91b3d51ba8162cab6d98d0eb6, 5052 B, 73 CRLF pairs`;
   `false r1 texts gone (6/6); corrected texts present exactly once (5/5)`;
   `escape_survival(r1, canonical): {'\\pi': (10, 11), '\\mu': (11, 12), '\\Sigma': (2, 1)}`
   (exactly Edit C's `\Sigma`->`\pi` swap plus Edit D's added `\mu`; Edits A/B command-neutral);
   longest inline body 90 B vs max_inline 90 (strict `>`): PASS.
4. **Guards** (R2):
   `cd proposals/240-b-per-ray-nonuniform-data && python -I guards240_r2.py`
   (script `guards240_r2.py` sha1 `0310810bc9ac13f8d4be71421e2e2fb11f7856d3` / 2,001 B;
   output `guards240_r2_output.txt` sha1 `8e6ec0840a4e3498fe6e22900e84035a1244af4c` / 887 B).
   Expected: `payload guards: CLEAN`, then 24 lines `CTRL-<name> FIRED` (bom, bare-lf, bare-cr,
   control-byte, double-blank, trailing-ws, label:no-such-label-kit, display-balance,
   inline-balance, brace-balance, long-inline, non-ascii, start, closer, closer-count,
   closure-claim, process-language, cite:NoSuchKeyKit1999, new-label, escape-tail,
   inline-split, double-backslash-cmd, orphan-name, token-count:do not solve it for a specified
   gluing), and `check_payload: True`. A DEAD control raises AssertionError.
5. **Margin scan** (R0 re-confirmation): minimal document outside the repo at
   `C:/Users/redgi/AppData/Local/Temp/240_margin_scan_r2_1797641387` (reported for author
   cleanup; the temp payload copy is byte-identical to the canonical pin), document identical
   to r1's (book 7in x 10in, inner 0.9in, outer 0.45in, top/bottom 0.80in; lmodern, T1,
   microtype, amsmath/amssymb/amsthm/mathtools, `\setstretch{1.12}`,
   `\emergencystretch=2em`); two `pdflatex -interaction=nonstopmode -halt-on-error` passes.
   Expected: EXIT=0 both; `grep -c Overfull pass2.log` = 0; no `!` errors; no undefined
   control sequences; `Output written on scan240.pdf (2 pages, ...)`.
6. **Splice + accounting** (R1/R4):
   `cd proposals/240-b-per-ray-nonuniform-data && python -I splice240_r2.py`
   (script `splice240_r2.py` sha1 `d35ec0d66d8cb6fc2d52483e5d2d6023d5d2fd03` / 3,974 B;
   output `splice240_r2_output.txt` sha1 `92f77a0afcf601f5c1286eac78b90fc745c08f81` / 1,109 B).
   Expected (kit asserts + independent recompute, all in the output):
   ```
   PRE   sha1 681437c7bbeba54084fc1aef3b8ba6770a17d022  1367249 B  6944 CRLF pairs
   INS   sha1 9e60554611f343c91b3d51ba8162cab6d98d0eb6  5052 B  CRLF=73
   anchor: count==1, PRE line 2402, preceded by CRLF blank line
   POST  sha1 b6bc2d8609eecbc1cd56d53b46c5e6b822e862c8  1372301 B
   anchor: POST line 2475 (PRE 2402 + 73); payload occupies POST L2402-2474
   ```
   plus: `len(post) == 1367249 + 5052 == 1372301`; `post == pre[:i] + canon + pre[i:]`;
   prefix/suffix byte-identical; `post.count(anchor) == post.count(canon) == 1`;
   `post.count(CRLF) == 7017`; Problem B label lines L2202-2205 byte-identical (printed);
   item-239 block (PRE L2373-2401, 2,450 B) count==1 in PRE and POST, offset-identical.
7. **Compile certificate** (R3):
   `python -I scripts/payload_kit.py cert C:/Users/redgi/AppData/Local/Temp/240_cert_r2_1797641532 chapters/appH-microscopic-proofs.tex=proposals/240-b-per-ray-nonuniform-data/appH-spliced-r2.tex --probe "The per-ray transmission data and the monodromy trace condition" --probe "The equivariance classes of the ray data" --probe "fall over the two halves of the slice in the transverse chart"`
   (output `cert240_r2_output.txt` sha1 `010b32528477809a7e53ea80678088d75fa98868` / 857 B;
   elapsed 18 s; the kit removed its internal cert-src/cert-git trees). Expected verbatim:
   ```
   sequence: pdflatex; bibtex; pdflatex; pdflatex  rc=[0, 0, 0, 0]
   undefined citations: 0, undefined references: 0, multiply defined: 0, "There were undefined": 0
   bibtex Warning--: 0
   Overfull hbox: total 0, > 2.0pt 0, max 0.000pt
   Output written: 581 pages, 4131263 bytes
   probe 'The per-ray transmission data and the monodromy trace condition': 1
   probe 'The equivariance classes of the ray data': 1
   probe 'fall over the two halves of the slice in the transverse chart': 1
   throwaway repo (core.autocrlf=input): git diff --check rc=0, 0 lines
   control (trailing space injected): git diff --check rc=2 -> FIRED
   CERT PASS
   ```
   All three probe phrases were verified unique in `chapters/` before the run, so the expected
   count is exactly 1 each (the kit only requires >0; the x1 expectation is checked against the
   output lines above). The replacement file is `appH-spliced-r2.tex`
   (sha1 `b6bc2d8609eecbc1cd56d53b46c5e6b822e862c8` / 1,372,301 B == the POST prediction).

**Certification block (R1-R4, verbatim kit/script lines with pins).**

- PRE (re-verified live): `chapters/appH-microscopic-proofs.tex` sha1
  `681437c7bbeba54084fc1aef3b8ba6770a17d022` / 1,367,249 B / 6,944 CRLF pairs; anchor count==1
  at L2402, preceded by `\r\n\r\n`.
- INS: `scratch/payload240_r2_canonical.tex` sha1 `9e60554611f343c91b3d51ba8162cab6d98d0eb6` /
  5,052 B / 73 CRLF pairs (item-239 lineage convention; trailing blank line embedded).
- Guards: `payload guards: CLEAN`; 24/24 `CTRL-* FIRED` (list in item 4 above); selftest
  `SELFTEST PASS (23 positive controls fired; splice/replace/bib invariants hold)`.
- Splice: `POST sha1 b6bc2d8609eecbc1cd56d53b46c5e6b822e862c8  1372301 B`;
  `anchor PRE line 2402, POST line 2475`; `payload POST lines 2402-2474`.
- Cert: `CERT PASS` with the verbatim block in item 7 above; page-count accounting 581 =
  579 (recorded baseline, items 235-239 tree) + 2 (the 73-line payload).
- Margin scan: `240_margin_scan_r2_1797641387`: EXIT1=0 EXIT2=0, Overfull 0, Underfull 0,
  2 pages.

## Decisions Taken

Resolving the review's RESEARCHER-DECISION flags, favouring the NAMCG infrared derivation and
the full-GR (matrix-derived) derivation:

1. **Finding 1: clarifying variant adopted** over the minimal fix. Reason: the variant records
   the conjugacy `M_JP = P^{-1} M_PJ P` (appH L2252-2254 classification convention; script
   S6.G2a), which is the exact point on which r1 erred, so it prevents re-misreading at zero
   cost; it contains the minimal fix's correction verbatim. Rejected alternative: minimal fix
   alone (`(JP)^{2n}` -> `(PJ)^{2n}` with no conjugacy note) — correct but leaves the
   convention relation implicit.
2. **Minors 3-4 adopted** (same payload regions as the required edits; bundling is
   byte-cheap; both tighten terminology to verified appH statements, L2262 and L3145). Rejected
   alternative: leaving them (would preserve two known loose phrasings in the integrated text).
3. **Minor 5 adopted in this record** (proposal-r1.md byte-frozen; the corrected item 5
   restores "uniform \(\tau=1\) AND \(\sigma<0\)", matching appH L2274-2278 and
   no_gos_summary 56). This matters for the directive's "no-go bounded by its hypotheses"
   rule: the registered no-go class must not be stated narrower than registered.
4. **Observation 2 pointer fix in record text only**, with all three corrected pointers
   re-verified live before writing (L3130, L2291-2293, L2297). Rejected alternative: copying
   the review's pointers unchecked (rule 5: do not copy pointers from earlier documents
   without re-checking).
5. **Script L98 left untouched** (the review flagged L99 only; "injected error G2" remains the
   correct family label for the S6.G2a/G2b encoding). Minimal-change discipline.
6. **JOURNAL.md kept LF** (the file's current EOL; the append-only rule and the byte-prefix
   assert are satisfied; appended text ASCII-only per the ledger-ASCII-guard discipline).
7. **r2 canonical bytes follow the directed item-239 lineage convention**; POST recomputed
   independently; r1's POST figure not carried forward. Rejected alternative: r1
   file-external convention (explicitly de-directed).
8. **Temp directories reported, not deleted** (r1's deletion was denied by permissions; the
   r2 directories are listed in JOURNAL r2 item 8 for author cleanup):
   `%TEMP%\240_margin_scan_1797637475`, `%TEMP%\240_margin_scan_v2_1797637576`,
   `%TEMP%\240_margin_scan_v3_1797637739` (r1), `%TEMP%\240_margin_scan_r2_1797641387` (r2),
   `%TEMP%\240_cert_r2_1797641532` (r2 cert parent; the kit removed its internal trees).

## Milestone assessment

Routine. No MILESTONE.md trigger applies: r2 is wording-only and certification-only; no
critical-path step is derived; Problem B stays OPEN; the review recorded MILESTONE: none and
OPEN: 0/3. The r2 package closes the gatekeeper's required revisions and nothing else.

## Status-label recommendation

None. Problem B stays **OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL** (appH L2202-2205,
byte-verified identical in PRE and POST). The critical-path list is unchanged from r1 (derived
from the appH ledger label and ch17 gating at r1; r2 changes no manuscript scope). No label
edit is made in any LaTeX.

## Author decision needed

None. All RESEARCHER-DECISION flags from the dispatch are resolved in "Decisions Taken".
Observation 1 (item-235 integrated wording) is author-directed pre-existing; the review notes
it as a possible future wording fix to the item-235 paragraph — that remains with the author
and is not part of this package.

## Remaining open step

To close the original target of Problem B (derive \(\delta S_D=0\) from the microscopic
dynamics with the area contribution related to the emergent metric), still required — ranked
derivation-first per the author directive 2026-11-20 (r1 list, with item 5 CORRECTED per
Minor 5: the registered no-go class is uniform \(\tau=1\) **AND** \(\sigma<0\)):

1. Area-response computation on the per-ray / period-\(n\) class: the spectral input (roots
   of \(\operatorname{tr}M=2\); \(n=2\) closed form) is available, but the heat-trace
   coefficient of the per-ray stratum is not an explicit lattice sum and the first-order area
   response is not computed. Positive-aimed next package for clause T2.
2. Identification of which transmission data the NAMCG doubling gluing produces in
   non-equivariant directions (the 4D data-level action of \(R_\pi/I\) on the gluing), closing
   the class-scope clause at the theory level rather than the model level.
3. Root analysis beyond \(n=2\): structure of \(\operatorname{tr}Q=\pm2\) for general \(n\)
   (the scout caution on KLP/Vertman-type asymptotics applies; no claim made here).
4. Upstream gating: Problem A (modular identification of \(H_D\); wholly author-parked) and
   the Problem F map \(g^{(0)}\to\) emergent metric — these gate the DERIVED status of B
   regardless of items 1-3. (If a future package attacks the upstream gating, the r1/r2
   derivations here transfer as: the trace-condition data layer, the lift/class-scope analysis,
   and the verified conjugacy identities.)
5. On the record at the bottom (negative-aimed; not proposed as the next package while 1-3
   are open): the per-ray analogue of the \(\tau=1\) imaginary-\(\mu\) branch. The registered
   no-go (item-235) covers uniform data with \(\tau=1\) and \(\sigma<0\) (appH L2274-2278);
   per-ray data with \(\tau_j\neq1\) or \(\sigma_j>0\) lie outside that class and are
   unresolved. Its exact hypothesis class is the uniform \(\tau=1\) family **with
   \(\sigma<0\)** (corrected per Minor 5); the no-go is NOT re-attempted or extended here.

r2 closes none of these; it makes the payload that records the r1 derivation correct and
certified for integration.

## Special instructions for the gatekeeper

- **Scope limits.** r2 is wording-only and certification-only. The four payload edits must be
  checked against the review's "Corrected snippets" for VERBATIM wording (line wrapping
  differs by design; the words must not). The mathematics was accepted at r1 (C1-C6) and is
  untouched; re-derive only if an edit claims something new — none does (Edit A's conjugacy
  clause is the established S6.G2a identity; Edits B-D are verified restatements of appH
  L2262/L3145 and the cover convention).
- **Must NOT be asserted:** that the payload is integrated (it is not; the integrator acts
  only on a gatekeeper ACCEPT); any area response computed for per-ray data; any stationarity
  progress; DERIVED status for B; any extension of the registered \(\tau=1,\sigma<0\) no-go
  (S5.1 remains record-consistency only).
- **Re-check specifically:**
  1. Edit A's clarifying variant against appH L2252-2254 (`T(\mu)=\operatorname{tr}(JP)`) and
     the conjugacy direction (\(M_{JP}=P^{-1}M_{PJ}P\), not the reverse);
  2. Edit B's parity assignment (even \(j\) over \(x^1>0\)) against rays \(\chi_j=j\pi\),
     \(\ell=\pi\), projection \(\chi\bmod 2\pi\), and the transverse-chart angle convention;
  3. Edit C's mirror phrase against appH L3145 verbatim;
  4. Edit D against appH L2262 (spectrum = set of \(\mu^2\));
  5. the guard configuration (two-closer accommodation: `closer` pinned to the exact tail
     bytes, `std-closer-absent` forbidden regex, `token_counts` pins; smallmatrix body 90 B
     vs `max_inline=90` under the strict `>`);
  6. the splice accounting against the live PRE (re-hash `681437c7...` before splicing; the
     POST prediction `b6bc2d86...`/1,372,301 B must be reproduced by slicing, not inherited);
  7. the 581-vs-579 page accounting (baseline tree excludes item 240) and the probe uniqueness
     (all three phrases verified absent from `chapters/` before the cert run).
- **Pins to re-verify before ACCEPT:** canonical `9e60554611f343c91b3d51ba8162cab6d98d0eb6` /
  5,052 B; script `b15654b142c3c4292cd3ab650a73037b7baa2788` / 33,327 B; output
  `2935508d4acfd699372b8bd3571b3ea5c07910fa` / 7,731 B; spliced `b6bc2d8609eecbc1cd56d53b46c5e6b822e862c8`
  / 1,372,301 B; gen `670cde475e0e09477968c31130cb04e55d87d1a0` / 9,202 B; guards
  `0310810bc9ac13f8d4be71421e2e2fb11f7856d3` / 2,001 B; splice script
  `d35ec0d66d8cb6fc2d52483e5d2d6023d5d2fd03` / 3,974 B; cert output
  `010b32528477809a7e53ea80678088d75fa98868` / 857 B; JOURNAL (after r2 append)
  `4cb406b4d99008259133972434100d22fda4afff` / 24,611 B; backup
  `576ae7fcfc0fd1145c1c4310a29b9613fe65cf7a` / 12,566 B; frozen: proposal-r1.md
  `201e6b4273da8e9866fdea127396fdf741ce5a8c` / 32,920 B; payload_240_r1.tex
  `f84555e1bf43cd2703436e0236a05d19b8b8c828` / 4,884 B; review-r1.md
  `e1cb17742377ce6d251f30d846ca4c7eebe82661` / 29,468 B.