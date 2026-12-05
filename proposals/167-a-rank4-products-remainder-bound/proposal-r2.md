# Proposal 167-a-rank4-products-remainder-bound, round 2

Diff round against review-r1 (verdict: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none |
PROGRESS: first | OPEN: 1/1). The mathematics of r1 was re-derived EXACT by the gatekeeper and is
unchanged; this round regenerates the certified payload text with the corrected relative
N-ratio sentence, adds a text-pinning guard with positive control CTRL-S5, and corrects the
suppression-term dimension. The r2 bytes replace the r1 bytes as the integration candidate;
r1 artifacts are kept byte-frozen for audit.

## Result

The payload sentence carrying the spurious `1/t^2` (review-r1 finding 1) is replaced, verbatim,
by the gatekeeper's Corrected snippet; the regenerated r2 payload is
INS `966011194940e6bb3f8935614aaa46badf62b664` / 4,018 B (CRLF-only, ASCII), spliced into
`chapters/appH-microscopic-proofs.tex` at the same unique anchor (live byte 83,336, line 644,
blank-line preceded) giving POST `75492d2df57f50283819a254824396b7111a352e` / 1,043,174 B =
PRE 1,039,156 + 4,018 against the re-verified live PRE
`db4ea3286cc37f0630ecaad74741e53521058c73`. A new generator guard pins the corrected ratio
substring and the absence of `(2r_*^2t^2)`, and its positive control CTRL-S5 (injecting the
`1/t^2` variant) FIRES. The r2 spliced bytes compile CLEAN out of repo (CERT PASS, 0 undefined,
0 multiply defined, 0 Overfull >2pt, probe count 1). The verifier pack is byte-identical to the
r1 pack the gatekeeper re-ran and reproduces its official line
`MOY167 PASS=43 FAIL=0 TEETH_FIRED=15` (r2 record `run167_capped5.log`, rc=0, 118.9 s). Nothing
is closed: Problem A remains OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL and the payload states
it closes nothing.

## Target and status

Problem A (`app:status` ledger, live bytes L10-20; re-read this round): "Status: OPEN. Priority:
CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL." Edge
A.map.rank4-products-remainder-bound on the A_{4,12} stationary background: exact chart-vs-frozen
products remainder identity, closed model-window HS norms, derived bound with nonnegative gap
density, exact relative defects. Dependencies unchanged (ass:dictionary matching requirement;
model window, not coordinate window). Classification of the package: PROGRAMME CONDITIONAL
derivation-grade data for the products-remainder edge — the same scope the gatekeeper's "Scope of
what is established" records; no label change is proposed.

## Source reading

digest + targeted reads (digest CURRENT at dispatch; tree permanently dirty, so PRE was
re-hashed live before generating — it still reads `db4ea3286cc37f0630ecaad74741e53521058c73` /
1,039,156 B). Read in full this round: `review-r1.md` (all 37 lines, incl. the Corrected
snippet), `proposal-r1.md`, `payload_src_r1.tex`, `make_payload_r1.py`, `pins167_r1.py`,
`verify167_remainder.py`, `FOLDER-DIGEST.md`, all run logs; targeted appH L10-20 and L640-677.

## Findings disposition

1. **BLOCKING — false certified ratio sentence.** Addressed by regeneration, not by editing r1
   bytes. `payload_src_r2.tex` (supersession-by-copy from `payload_src_r1.tex`, then asserted
   byte surgery, exactly 1 site) replaces L61-63 with the gatekeeper's Corrected snippet
   VERBATIM — diff confirmed 3-for-3 lines:
   - removed: `relative ratio \(s^2(4t^2+Q_W^2+\ell^2)/(2r_*^2t^2)\): ... suppresses it below`
     `\(2s^2/r_*^2 + O(\ell^2/r_*^2 + s^4/r_*^4)\).`
   - inserted: `relative ratio \(s^2(4t^2+Q_W^2+\ell^2)/(2r_*^2)\): at \(t=s\) this equals`
     `\(2s^4/r_*^2 + O(\ell^2s^2/r_*^2 + s^6/r_*^4)\), suppressed when \(s\ll r_*\).`
   The preceding clause "while the \(N\)-part of the bound gives the" and the continuation
   "For general \(y_*\) the same bound holds ..." are kept unchanged. The corrected ratio is a
   derivation-verified fact: ratio = ‖N₀‖²K/‖a₀‖² = s²(4t²+Q_W²+ℓ²)/(2r_*²), exact at t=s
   2s⁴/r_*² + ℓ²s²/(2r_*²) + s⁶/(2r_*⁴) (established; both norms and the split were re-derived
   independently by the gatekeeper). New INS/POST sha1s above; old INS 7279a020.../4,061 and
   POST 2912cc74.../1,043,217 are NOT integrable and are pinned only as audit objects.
2. **MAJOR — no generator guard pinned the ratio text.** `make_payload_r2.py` adds, after the
   kit guards and CTRL-S1..S4, a ratio-text pin: `CORRECT_RATIO = rb'relative ratio \(s^2(4t^2+Q_W^2+\ell^2)/(2r_*^2)\)'`
   must be present in the CRLF payload (it lives on one source line, so CRLF conversion cannot
   break it) and `BAD_RATIO = b'(2r_*^2t^2)'` must be absent — hard `AssertionError` otherwise —
   plus **CTRL-S5**: the payload with `CORRECT_RATIO` replaced by the stale
   `STALE_RATIO` variant must fail the pin; the run prints
   `FIRE CTRL-S5 ratio-text pin detects injected 1/t^2 variant` (`make_r2.log`).
   `pins167_r2.py` independently re-pins the text on the written artifacts (payload AND spliced
   file: corrected substring count 1, stale substring absent) — `PIN RATIO corrected=1
   stale_absent=True -> OK`.
3. **MINOR — s⁵/r_*⁴ dimension error in the r1 proposal Erratum replacement.** The r2 payload
   carries `s^6/r_*^4` (via the verbatim snippet), which is dimensionally L² like the
   summands and matches the exact residual ℓ²s²/(2r_*²)+s⁶/(2r_*⁴) at t=s. The r1 proposal
   Erratum text keeps its historical `s^5/r_*^4` (round records are not rewritten); it is
   superseded by this round's payload text and this disposition.

## Claim classification

Corrected ratio sentence: established identity + conditional regime statement (model window,
stationary background, recorded weight — same hypotheses the paragraph already states). All r1
mathematical claims unchanged (see proposal-r1.md classification, gatekeeper-endorsed). This
round adds no new mathematics; the guard/pin additions are mechanics, not claims.

## Proposed changes

One file: `chapters/appH-microscopic-proofs.tex`, one insertion before the unique anchor
`\paragraph{Products of the frozen local model at the stationary point.} Fix \(y_*=(\zeta_*,p_*)\) with`
(line 644, count 1, blank-line preceded — re-confirmed this round at byte 83,336). The inserted
block is `payload-r2.tex` (4,018 B) as quoted in proposal-r1.md "Proposed changes" WITH the
single 3-line ratio replacement above applied; everything else in the block is byte-identical
to r1, including the closing line "These are exact identities and closed window bounds ... not
an identification of the ... " and `\ref{ass:dictionary}` (label verified, ch03:346). Nothing
else in the manuscript is touched; no status/priority/completion token; no stale passages are
created (the false r1 sentence was never integrated, so nothing outside the proposal folder
contains it). Right margin: CERT reports 0 Overfull >2pt on the r2 spliced bytes.

## Verification scripts and reproduction pack

All under `proposals/167-a-rank4-products-remainder-bound/` (absolute:
`C:\Users\redgi\Projects\namcg-lab@gpu\proposals\167-a-rank4-products-remainder-bound\`).
Run all from the repo root. r2 commands and invariant outputs (logs kept):

1. `python -I proposals/167-a-rank4-products-remainder-bound/make_r2_edits.py` — asserted
   byte-surgery patch of the three copied r1 files (every replace count-checked); prints
   `ALL R2 EDITS OK, COMPILES`. Edits recorded for audit (`make_payload_r2.py`/`pins167_r2.py`
   compile-checked).
2. `python -I proposals/167-a-rank4-products-remainder-bound/make_payload_r2.py` (`make_r2.log`):
   `payload guards: CLEAN`, all kit CTRL-FIRED, CTRL-S1..S4 FIRE,
   `ok   ratio-text pin: corrected ratio present; stale (2r_*^2t^2) absent`,
   `FIRE CTRL-S5 ratio-text pin detects injected 1/t^2 variant`, anchor byte 83336 unique,
   `PRE sha1 db4ea3286cc37f0630ecaad74741e53521058c73 1039156 B`,
   `INS sha1 966011194940e6bb3f8935614aaa46badf62b664 4018 B CRLF=70`,
   `POST sha1 75492d2df57f50283819a254824396b7111a352e 1043174 B`, byte accounting OK.
3. `python -I proposals/167-a-rank4-products-remainder-bound/pins167_r2.py` (`pins_r2.log`),
   expect `PINS_EXIT=0` with `PIN PRE ... OK`, `PIN anchor count=1 byte=83336`,
   `PIN PAY sha1=9660111...`, `PIN POST sha1=75492d2... PRE+PAY accounting -> OK`,
   `PIN RATIO corrected=1 stale_absent=True -> OK`,
   `PIN R1-AUDIT payload-r1.tex 7279a020/4061 spliced 2912cc74/1043217 -> OK (kept for audit)`.
4. Verifier (unchanged bytes from the pack the gatekeeper re-ran):
   `python -I scripts/run_capped.py --timeout 300 -- python -u -I proposals/167-a-rank4-products-remainder-bound/verify167_remainder.py`
   (foreground, per the 2026-12-04 policy; `run167_capped5.log`): official r2 line
   **`MOY167 PASS=43 FAIL=0 TEETH_FIRED=15  (118.9 s)`**, `run_capped: rc=0 wall=119.9s`.
   No CAPPED. (r1 history: capped3 exposed the stale 1/t² expectation → erratum; capped4 was
   the r1 official 43/0/15 — gatekeeper reproduced at 117.2 s.)
5. `python -I scripts/payload_kit.py cert C:/Users/redgi/Projects/cert167-scratch chapters/appH-microscopic-proofs.tex=proposals/167-a-rank4-products-remainder-bound/appH-spliced-r2.tex --probe "Products remainder of the frozen comparison"`
   (`cert_r2.out`): file hash line `75492d2df...  (1043174 B)`, `rc=[0, 0, 0, 0]`,
   `undefined references: 0, multiply defined: 0`, `Overfull hbox: total 0, > 2.0pt 0`,
   `probe '...': 1`, control trailing-space FIRED, **`CERT PASS`**.

## Decisions Taken

- Used the gatekeeper's Corrected snippet verbatim rather than the exact three-term expansion:
  the snippet is what the review blessed, keeps the paragraph's rhythm, and the exact identity
  is recorded in the review and in §Findings disposition 1 above. Rejected re-deriving new text.
- Supersession-by-copy honored: r1 bytes never edited in place; `make_payload_r2.py` reads
  `payload_src_r2.tex` and writes `payload-r2.tex`/`appH-spliced-r2.tex`; `pins167_r2.py` pins
  both generations and FAILS if the r1 audit hashes move (item-148 lesson).
- Ratio pin placed on the contiguous one-line substring so CRLF conversion cannot split it;
  BAD_RATIO chosen as the unambiguous stale-token `(2r_*^2t^2)` (count 0 in r2 payload, POST
  and src; count 1 in r1 payload) — rejected pinning the whole two-line sentence (fragile to
  reflow).
- Verifier left byte-identical (dispatch: rerun unless changed): the mathematics and the
  erratum-corrected expectations already match the corrected payload text; changing it would
  have broken the gatekeeper-reproduced record for no gain.
- Stale background watcher b4xboztkc (r1 grep loop) left running per instruction not to restart
  or kill-then-restart; it is harmless read-only polling of a finished log. Disclosed.

## Milestone assessment

Routine (packaging round closing an ACCEPT-with-revisions): no MILESTONE.md trigger. The
derivation content is the gatekeeper-endorsed r1 result; this round makes the certified bytes
true and pins them.

## Status-label recommendation

Derived from live sources this round: critical-path set at full-GR scope is A, B, C, D1, E, F,
G-derived, N; Problem A reads "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived
label. Completion: PROGRAMME CONDITIONAL." **No label changes** — affected labels: none.

## Author decision needed

None.

## Remaining open step

To close the broader edge/target the package feeds, the still-open items are unchanged from
review-r1: promote the general-y_* bound from point-swept confirmation to the printed sup-norm
form; compare these norms in the exact coordinate window (edge 2); widen the symbol class
(edge 4); U_κ-vs-Y products (edge 3). Problem A's identification with H_D/U_ent and κ selection
remain OPEN. The r2 bytes, once integrated, supply the corrected products-remainder paragraph
as derivation-grade input; they close nothing.

## Special instructions for the gatekeeper

Integration candidate is the **r2** pair only: `payload-r2.tex` 966011194940e6bb3f8935614aaa46badf62b664/4,018 and
`appH-spliced-r2.tex` 75492d2df57f50283819a254824396b7111a352e/1,043,174 against live PRE
db4ea328.../1,039,156 (re-verify live; anchor unique at byte 83,336). r1 payload/spliced bytes
are NOT integrable and must stay byte-frozen (pins167_r2 audits them). Please re-check: (a) the
inserted L61-63 equals the review-r1 Corrected snippet verbatim plus the preserved "For general
\(y_*\) ..." continuation; (b) CTRL-S5 fires and the pin fails loudly on injection; (c) `cert_r2.out`
and `run167_capped5.log` reproduce; (d) no manuscript text outside the insertion differs from
the r1-spliced text the gatekeeper already validated (the two POST files differ by exactly the
43-byte sentence swap). Assert nothing beyond the r1 scope statement: model window only,
identification/derivation of Problem A not claimed, spacetime stays emergent.
