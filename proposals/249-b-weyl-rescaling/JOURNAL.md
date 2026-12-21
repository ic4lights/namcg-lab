# JOURNAL — item 249, `proposals/249-b-weyl-rescaling/`

Round 1. Date 2026-12-21. Researcher agent, autonomous mode.

## 1. File pins (sha1 / bytes / CRLF lines, taken before any write)

| file | sha1 | bytes | CRLF lines |
|---|---|---|---|
| `chapters/appH-microscopic-proofs.tex` | `13063fed2770c2fb4d1c0144194d463a05bfb258` | 1,400,946 | 7,310 |
| `chapters/ch17-agenda.tex` | `76e2d8bfbb938631eae3295fa3caef30097e6e34` | 39,763 | 793 |
| `chapters/ch08-heat-kernel.tex` | `0bfbb4c6cd8b14865e1a71ff91ec45b8787274cc` | 17,305 | 412 |

`HEAD = 58e69ae4f285c76cad1f686570e0390ab66ec3b4` (branch `local/gpu`). The
working tree is dirty (`M chapters/appH-microscopic-proofs.tex`,
`M reports/ledger.md`, untracked `proposals/248-.../review-r1.md` and
`proposals/249-b-weyl-rescaling/`), so `make_digest --check` was **not** relied
on; every anchor was re-pinned by sha1 above before use. `appH` matched the
item-248 POST hash exactly (`13063fed…`, 1,400,946 B), so no other chain had
integrated into it between item 248 and this task.

Reading was done with the Read tool / `io.open(..., newline='')`; no file in
`chapters/` was written.

## 2. Chronology

1. Read `scratch/digest.md` for navigation (freshness not relied on; dirty tree).
2. Re-read the target passages and pinned them: appH L5452–5566 (the
   "Which metric the scaffold one-loop action induces" paragraph, the replacement
   paragraph, the scaffold `(∂σ)²` paragraph); appH L2199–2243 (Problem B ledger);
   ch17 L120–149 (B/C criteria), L660–714 (attack order, `ass:dictionary` caveat,
   "finished" criterion), L185–259 (`lem:psi-sigma`, `eq:repairII-trace`,
   identification paragraph, `eq:Z-sigma`); ch08 L255–324 (`ass:emergent-op`,
   `rem:ch8-scaffold-vs-emergent`); ch03 L344–371 (`ass:dictionary` + heat-kernel
   contingency).
3. Ran `scripts/label_index.py ass:dictionary` to confirm the definition site and
   use sites; confirmed the conformal relation comes from the vierbein/Repair II
   construction (conditional on `ass:nondeg`), while the heat-kernel framework is
   contingent on `ass:dictionary` (ch03 L366–370).
4. Read item-248 `JOURNAL.md` §6 (avenue ranking) and `proposal-r1.md` L244 (C11);
   read `reports/sme-scout-20261220-2316.md` header + ranked routes (a different B
   edge; not followed).
5. Performed the Weyl-rescaling computation by hand (Steps 1–7 of the proposal),
   deriving the conformal identity, density/integral identities, coefficient
   chain, `G_eff`/`Z` matching, and the scaffold contrast.
6. Built `verify_249.py`. Iterated through the defects in §4 to 21 checks / 8
   controls, all pass, exit 0.
7. Ran the mandated cross-check against the live text: the integrated statements
   (appH L5497–5511, ch08 remark, ch17 identification) are accurate; the
   computation verifies them term by term. Decided no manuscript change (D4).
8. Wrote `proposal-r1.md` and this journal.

## 3. Decisions taken

See `proposal-r1.md` "Decisions Taken" (D1–D6). Summary: target = item-248 avenue
1; classify as conditional derivation + bounded scoping (not closure); refute the
strong reading of C11; no manuscript change; flag appH L5497 as an ambiguity
observation only; record the `ass:dictionary` contingency in the hypothesis class.

## 4. Defects found and fixed

| # | defect | how caught | fix |
|---|---|---|---|
| 1 | **Christoffel index bug**: the first Ricci routine used `Γ^a_{bc}` with the `∂_b g_{dc}` and `∂_c g_{db}` terms cancelling by symmetry, silently reducing to `(1/2)g^{λσ}∂_μ g_{σν}` and dropping `−(1/2)g^{λσ}∂_σ g_{μν}` | the unit 2-sphere test returned `R=0` instead of `R=2`, and non-harmonic σ cases failed; a numeric probe (residual 4.86, 9.55 at random points) proved a genuine mismatch, not a `cancel` limitation | corrected to `Γ^a_{bc}=(1/2)g^{ad}(∂_b g_{dc}+∂_c g_{db}−∂_d g_{bc})`; all known-case tests then passed |
| 2 | **harmonic-σ false positive**: the earlier "concrete pass" used `σ=x₁²+2x₂x₃−x₄²`, which is harmonic (`Δσ=0`), so it could not distinguish a correct from a buggy Ricci | re-tested with non-harmonic σ (`x₁²+x₂²`, `x₁³`, `r²`) alongside harmonic ones | A2 now spans harmonic **and** non-harmonic σ |
| 3 | **masked timeout**: a background run piped as `timeout 290 python \| tee \| tail` reported exit 0 with empty output — the pipeline's exit code was `tail`'s; python was killed at 290 s with buffered output lost | empty output on a "completed" job | ran in the foreground with `; echo EXIT=$?` capturing python's own exit code; used concrete coefficients and `sp.cancel` (not per-component `sp.simplify`) for speed (~10 s) |
| 4 | inline multi-line python in a Bash call → JSON parse error | tool error | wrote diagnostics as `.py` script files |
| 5 | `dict(vals, **pv)` `TypeError` (symbol keys are not strings) | traceback | single combined substitution dict |

Positive controls (8) were added so a silent pass is impossible; each injects a
known-wrong variant (wrong Ω power, wrong coefficient, dropped divergence, wrong
`v` power, the `4σ/v` trace slip, wrong `(d−1)(d−2)` factor, wrong `N₀`, a sign
flip) and must fire. This is the item-117 vacuous-guard lesson applied.

## 5. Results on disk

| file | content |
|---|---|
| `verify_249.py` | sympy verifier, 21 checks, 8 positive controls, corrected Christoffel |
| `verify_249_output.txt` | 3,172 bytes, exit 0, `21 PASS / 0 FAIL`, `8 fired / 0 NOT-FIRED`, `ALL CHECKS PASS; ALL CONTROLS FIRE` |
| `proposal-r1.md` | the package |
| `JOURNAL.md` | this file |

Intermediate scripts (`diag_249.py`, `diag_sym_249.py`, `verify_249_fast.py`) were
deleted after the canonical verifier passed; only the two files above plus this
journal and the proposal remain.

Reproduction: `cd proposals/249-b-weyl-rescaling && python -I verify_249.py >
verify_249_output.txt 2>&1; echo EXIT=$?` → `EXIT=0`, the three SUMMARY/CONTROLS/
ALL-CHECKS lines above.

## 6. Remaining work

1. Gatekeeper review of `proposal-r1.md`.
2. No integration step: no manuscript change is proposed (D4). If the
   gatekeeper/integrator judge the appH L5497 wording (O1) or the explicit
   `ass:dictionary` contingency (O2) worth a minimal clarification, that is a
   separate small package, not part of this one.
3. Ranked open avenues for Problem B (derivation-first), after this package:
   - **1. Fixed-volume tensor-block stationarity `δS_D=0` from the microscopic
     action** — the primary B missing step, not addressed here; it is the next
     positive-aimed target once the conformal-sector map is in hand.
   - **2. Full `g^(0)↦g` map beyond the conformal sector** (the tensor block),
     completing B criterion clause (ii).
   - **3. Discharge `ass:emergent-op` (Problem F)** — upstream of B's DERIVED
     status.
   - **(bottom, per the 2026-11-20 directive)** extending the conformal-sector
     computation to wider truncations whose only plausible outcome is the same
     bounded no-go; not proposed while (1)–(3) are open.

Round 2. Date 2026-12-21. Researcher agent, autonomous mode.

## 7. Round 2 — revision against `review-r1.md`

Dispatch: K=2 revision round. `review-r1.md` verdict: ACCEPT WITH REQUIRED
REVISIONS; FLAGS: RESEARCHER-DECISION; findings MAJOR-1 (Step 5 sign error,
`eq:W-EH` misquotation, overclaimed label), MINOR-1 (`a_2`→`a_1`), MINOR-2/O1
(no action). Read in full before writing: `review-r1.md`, `proposal-r1.md`,
this journal (§1–6). The deliverable is the new file `proposal-r2.md`;
`proposal-r1.md` was not edited.

### 7.1 Re-pin before use (all unchanged from §1)

`appH` `13063fed2770c2fb4d1c0144194d463a05bfb258` / 1,400,946 B; `ch17`
`76e2d8bfbb938631eae3295fa3caef30097e6e34` / 39,763 B; `ch08`
`0bfbb4c6cd8b14865e1a71ff91ec45b8787274cc` / 17,305 B; HEAD
`58e69ae4f285c76cad1f686570e0390ab66ec3b4`; tree dirty as in §1, so
`make_digest --check` was not relied on. After the round: the three chapter
files re-hash identical, and `git status` shows no change outside the two
proposal folders (248, 249).

### 7.2 Anchors re-verified this round (ranges re-read in full)

- appH L5452–5566 (scaffold paragraph: displayed `W_E^(1)` L5478–5486, `a_2`
  log term L5484/L5487–5488, `N₀=32` L5492–5493; replacement paragraph
  L5497–5511 with the `Z`-convention matching L5505–5509; `(∂σ)²` paragraph
  with the Euclidean `(1/2)Z` convention L5538); L2195–2244 (Problem B ledger
  entry L2202–2205; missing step L2225–2234).
- ch17 L118–150 (Problem B criterion; conformal-only sub-case L137);
  L185–264 (`lem:psi-sigma`; `eq:repairII-trace` L199–207; identification
  paragraph with the `G_eff>0` declaration L233–236 and the ghost sign
  L237–240; `eq:Z-sigma` L245–253); L658–715 (attack order; `ass:dictionary`
  caveat; finished criterion).
- ch08 L30–45 (`N₀` definition); L100–179 (`eq:a0a1` L114–120; `a_2`
  description L121–126; `eq:W-expand` L130–148; continuation deferral
  L151–153; `eq:universal-R` L166–174); L200–229 (Lorentzian `eq:W-EH`
  L209–213; no-value-or-sign caveat L214–216; `eq:Geff-structure` L222–228);
  L283–317 (`ass:emergent-op` L287–294; `rem:ch8-scaffold-vs-emergent`
  L296–315); L352–371 (exercise; "a_1Λ²" L363).
- ch03 L340–375 (`ass:dictionary` L345–364; heat-kernel contingency L366–370).
- item-248 `proposal-r1.md` L236–251 (C11 record, L244).

Every manuscript anchor quoted by the proposal, changed or unchanged, was
re-checked verbatim against the live tree; no remembered line numbers were
used. The round-1 navigation reads were not re-read (none is quoted by the
revised text): the `reports/ledger.md` item-248 block, item-248 `JOURNAL.md`
§6, `reports/sme-scout-20261220-2316.md`, the `label_index.py` run.

### 7.3 Decision taken (D7): Step 5 route (a), `Z` convention

The `review-r1.md` RESEARCHER-DECISION was resolved by the researcher,
favouring the NAMCG/GR derivation: **route (a)** — re-route the `G_eff`
identification through the `Z` convention, the integrated manuscript's own
route (appH L5505–5509; the ch17 identification paragraph), conditional on
the declared H7 (`G_eff>0`, ch17 L233–236). Reasons: (i) it is the
manuscript's own route and its arithmetic is verified by the pack's G4
identity; (ii) it needs no sign argument beyond the already-declared H7;
(iii) it removes both r1 Step-5 defects — the sign error (the Euclidean
`R[g]` coefficient is −Λ_UV²/(6π²), so a direct `R`-matching would return a
negative `1/(16πG_eff)`) and the `eq:W-EH` misquotation (the Lorentzian
matching "after continuation" supplies no physical value or sign until the
sector data, thresholds, counterterms and continuation are specified, ch08
L214–216; ch08 L151–153 defers the Wick sign). **Route (b) rejected**: direct
Euclidean `R`-matching with an explicit Wick-rotation sign flip reaches the
same value but re-introduces a continuation-sign argument the manuscript does
not make at the matching site and diverges from the integrated route. The
review's "corrected snippet" was treated as a suggestion only: its equations
and anchors were independently verified against the live tree; r2's wording
is the researcher's own, with two citations the snippet lacked (ch08 L151–153
deferral; `eq:Geff-structure`, ch08 L222–228).

### 7.4 MINOR-1 (`a_2` → `a_1`): three sites

Applied at r1 L34 (Result), L217 (H2), L225 (H5). The review flagged L34 and
H5; the H2 site carried the identical slip and was fixed for consistency
(recorded in the r2 revision note). Convention verified against ch08
`eq:a0a1` L114–120 (`a_1 = tr_V((1/6)R−E)`; `a_2` multiplies `ln(Λ²/μ²)`,
description L121–126), exercise L363 ("a_1Λ²"), and appH L5484/L5487–5488
(`a_2` log term).

### 7.5 MINOR-2 / O1

No action, per the review (appH L5497 judged benign). D4 stands: no
manuscript change is proposed.

### 7.6 `verify_249.py`

Untouched (sha1 `1d03f6113fb804260e60b19b5abfed267b46d299`), per dispatch.
Re-run once: `cd proposals/249-b-weyl-rescaling && python -I verify_249.py >
_rerun_r2.txt 2>&1; echo EXIT=$?` → `EXIT=0`, output byte-identical to
`verify_249_output.txt`: SUMMARY 21 checks / 21 PASS / 0 FAIL; CONTROLS 8
fired / 0 NOT-FIRED; "ALL CHECKS PASS; ALL CONTROLS FIRE". The temporary
file `_rerun_r2.txt` was deleted. The script's docstring still points at
`proposal-r1.md`; left as is (the script is untouched per dispatch; r1 remains
on disk).

### 7.7 `proposal-r2.md`

New file, sha1 `78ef4dcbb0625ce702548b8c32cba35ec9d201e5`, 31448 B, LF, UTF-8, 0 CR.
Changes from r1 are exactly the exhaustive list in the r2 revision note:
title + revision note; Step 5 rewrite (route (a)); `a_1` at three sites;
Result and Claim-classification G-line qualifications; round-2 records
(Source-reading re-pin paragraph; Author-decision-needed pointer; D7 row;
Special-instructions audit-trail bullet). The diff was audited hunk by hunk
against r1: 108 changed lines total, only the listed hunks, everything else
byte-stable. Three internal-consistency fixes were applied after writing and
before submission: (i) the revision-note list completed with the
Special-instructions bullet; (ii) the Source-reading "every anchor
re-checked" claim scoped to manuscript anchors, with the not-re-read
navigation reads named; (iii) the audit-trail bullet self-reference removed.
The helper script `_fix_r2.py` was deleted after use.

### 7.8 Round-2 files on disk

| file | sha1 | bytes |
|---|---|---|
| `proposal-r2.md` | `78ef4dcbb0625ce702548b8c32cba35ec9d201e5` | 31448 |
| `proposal-r1.md` (unchanged) | `5964a8895b9148685fd7a99d661d218f2d3ea3d2` | 25231 |
| `verify_249.py` (unchanged) | `1d03f6113fb804260e60b19b5abfed267b46d299` | 10907 |
| `verify_249_output.txt` (unchanged) | `6173b82509a806ec97380ad36936f263db774623` | 3172 |

### 7.9 Remaining work (round 2)

1. Gatekeeper review of `proposal-r2.md` (receives the r1→r2 diff and
   `review-r1.md`).
2. Disposition per the review: ledger record only; no `chapters/` change; D4
   stands.
3. The §6 avenue ranking is unchanged (fixed-volume tensor-block stationarity
   first; the full `g^(0)↦g` map; discharging `ass:emergent-op`).
