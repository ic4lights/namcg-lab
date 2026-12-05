# Proposal 166-a-rank4-local-weyl-products, round 2

Revision of round 1 against `review-r1.md` (verdict ACCEPT WITH REQUIRED REVISIONS,
FLAGS: RESEARCHER-DECISION, OPEN 1/1). All four findings addressed; no other change to
the mathematics. Problem A stays OPEN / CRITICAL PATH for the matrix-derived label /
PROGRAMME CONDITIONAL; nothing is closed, nothing is selected.

## Result

On the recorded rank-4 stationary background (`appH` L146-163, item 142; L190-209, item
145b) the round-1 package stands with the review's corrections applied:

1. **Exact frozen representation (established derivation, unchanged).** The affine map
   `aff2(y) = x_* + Dx(y_*)(y-y_*)` pushes the constant bivector to `Θ(x_*)`, and since
   `aff2` is affine every Moyal order contracts through `Dx Π Dxᵀ`, so
   `Q_*(h) := W(h∘aff2)` is an exact `*-`representation of the frozen Moyal algebra:
   `Q_*(f)Q_*(g) = Q_*(f ⋆_{Θ(x_*)} g)`, no defect at any order. `Q_*` keeps this role
   in the text (the representation sentence is untouched).
2. **Exact product truncation and commutator blindness (established identity,
   unchanged).** `x_k ⋆ x_l = x_k x_l + (i/2)Θ_{kl}(x) + S_{kl}`,
   `S = ℓ² diag(½, −½, 0, 0)`, verified on all 16 pairs symbolically and at the operator
   level; the antisymmetric part is exactly `iΘ`, so no commutator estimate sees `S`.
3. **Closed HS product defect — restated per finding 1 (conditional derivation).** The
   computed quantity is the **chart-side `Q` object** (the recorded chart quantization
   `Q(f)=W(f∘x)`, `appH` L176) evaluated against the frozen star product:
   `‖Q(x₀)Q(x₀) − Q(x₀ ⋆_{Θ(x_*)} x₀)‖²_HS = ℓ² s² t²/(16 r_*²)` (same value for `(1,1)`),
   and `s⁴ t²/(64 r_*²)` for `(0,2)`; the defect symbols are `y_*`-independent. Over the
   **linearized model window** with the recorded weight these values are **exact**; for
   the recorded coordinate window they carry that window's recorded **leading-order-in-
   `s/r_*`** status (`appH` L204). Measured against the linear part of the coordinate
   symbol at `p_*=0`, `|ζ_*|=r_*/ℓ` the relative defect is `ℓ⁴/t²`: at `t=s` the recorded
   regime `s² ≫ ℓ r_*` with `r_* ≫ ℓ` forces `t ≫ (ℓ r_*)^{1/2} ≫ ℓ²` as `ℓ→0`
   (finding-3 regime statement).

**New round-2 check (counterexample tooth CTRL-E).** With `ℓ=1`, `r_*=2`, `p_*=0`,
`ζ_*=(2,0)` and model-window radii `s/ℓ=2`, `t/r_*=3/2`, the `Q_*`-side defect symbol is
`2(x₀∘aff2)q₀ + q₀² + ℓ²/2` (not the constant `ℓ²/2`), and its exact HS norm computes to
`657/16` versus the Q-side closed value `9/16` at the same parameters — the two objects
differ, and the independently computed `657/16` equals the gatekeeper's round-1 closed
form `s²t²(6ℓ⁴r_*⁴+3ℓ²r_*²s²t²+s²t⁴(4r_*²+s²))/(96ℓ²r_*⁶)` evaluated there
(252288/6144). This is the mechanical proof that the one-token relabelling was the
correct fix in both directions: the number in the text belongs to the `Q` object only.

## Target and status

- Problem A (`sec:status-A` ledger, live `chapters/appH-microscopic-proofs.tex`
  L15-20): `Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label.
  Completion: PROGRAMME CONDITIONAL.` — unchanged; this package changes no label and
  closes nothing.
- Missing step (live L644-651): identification of the algebraically generated set with
  `H_D` or `U_ent`, general non-quadratic model. A product-level HS estimate is an
  error-control input toward its "error-controlled identification" half, not the
  identification.
- Edge `A.map.rank4-local-weyl-products` (review-145-r1 avenue 2), first genuine
  attempt (novelty verified by the round-1 gatekeeper). Tier: PROGRAMME-CONDITIONAL
  input data on a stated background + window; no problem DERIVED.
- The gatekeeper's round-1 "Scope of what is established" is the accurate scoping, and
  is what this round states: (i) the `Q_*` representation theorem is exact all orders;
  (ii) the chart truncation with `S=ℓ²diag(½,−½,0,0)` and commutator `S`-blindness;
  (iii) the closed HS defect values conditional on the model-window reading (exact for
  the model window, leading order for the recorded coordinate-window weight).

## Source reading

digest + targeted reads. `python scripts/make_digest.py --check` → `DIGEST CURRENT`;
live `appH` sha1 re-verified this round: `3a3f17734688035883fa2125921c15015cde1bbb`,
1,036,996 B (matches the PRE pin). Anchor re-verified from live bytes: the two-line
quote beginning `\paragraph{Missing step.}` occurs exactly once at live byte offset
**83,336 (0-based), line 644**, CRLFCRLF-preceded (finding 4: the round-1 note said
83,363, which is the start of the *second* anchor line, +27 B; the anchor and spliced
bytes were always correct — only the note was wrong; fixed here and in
`FOLDER-DIGEST.md`). Read in full this round: `review-r1.md`, `proposal-r1.md`,
payload/generator/pins/verify r1 files, `appH` L190-209 (item-145b paragraph incl. the
window weight at L204-208), live anchor region L640-660 spot re-check. Unreadable
files: none.

## Research and reasoning

**Finding 1 (blocking) — display object.** Under the payload's own definition
`Q_*(h)=W(h(x_*+Dx(y_*)(y−y_*)))`, `Q_*(x₀⋆_{Θ(x_*)}x₀)=W((c+L)²)` while
`Q(x₀)Q(x₀)=W((c+L+q₀)²+ℓ²/2)` with `q₀=x₀^{(2)}(v)=−ℓ(v_ζ·v_p)≠0`, so the `Q_*`-side
norm exceeds the closed value by the strictly positive excess (round-1 review formula).
The computed defect symbol `δ₀₀=S₀₀=ℓ²/2` is exactly the symbol of
`Q(x₀)Q(x₀) − Q(x₀⋆_{Θ(x_*)}x₀)` since `(x₀⋆_{Θ(x_*)}x₀)∘x = x₀(y)²` (Θ₀₀=0). Fix
applied: one token in the display line, `Q_*` → `Q` (the review's corrected snippet),
`Q_*` retained in the preceding representation sentence; the mislabeled verify check is
renamed (r2 script) and guarded against over-deletion (`Q_*` occurrence count ≥ 4 in
the payload, positive control fired). CTRL-E (Result section) pins the distinction
numerically and reproduces the gatekeeper's closed form.

**Finding 2 (major, RESEARCHER-DECISION) — window wording.** Decision: **option (i)**
(see "Decisions Taken"). Payload changes: (a) opener becomes "Over the linearized model
window of the preceding paragraph, with its recorded weight," (review snippet wording,
byte-exact); (b) at the assertion point the scope is stated: "these values are exact for
the model window and to leading order in `s/r_*` for the coordinate window". Support:
the model-window integral is exact under the flat weight `(2π)^{−2}` over
`{|v_ζ|≤s/ℓ}×{|v_p|≤t/r_*}` (r1 script C; its volume identity reproduces the recorded
weight numerator `π²s²t²/(ℓ²r_*²)` exactly); the recorded coordinate-window statement
(`appH` L204) itself carries only "to leading order in `s/r_*`" weight, so the same
values are leading-order there — which is also what the paragraph's closer already says
("model window"), restoring internal consistency.

**Finding 3 (minor) — regime.** "forces `t≫ℓ²`" replaced by
"forces `t≫(ℓ r_*)^{1/2}≫ℓ²` as `ℓ→0`". Arithmetic: `t=s` and `s²≫ℓ r_*` give
`t ≫ (ℓ r_*)^{1/2}`; and `(ℓ r_*)^{1/2} ≫ ℓ²` ⟺ `r_* ≫ ℓ³`, implied by the recorded
`r_* ≫ ℓ` in the semiclassical limit `ℓ→0`. The semiclassical reading is now explicit
rather than implicit.

**Finding 4 (minor) — anchor byte.** Recorded correctly (above): 83,336 / line 644 /
count 1. Live bytes re-verified this round.

**Comparison with the original target.** Unchanged from r1: the edge asked for products
(not commutators) compared in HS norm; delivered exactly, now labelled with the correct
operator. Target stays open (no identification with `H_D`/`U_ent`, no general
background, no selection).

## Claim classification

- Pushforward, exact truncation with `S`, commutator `S`-blindness, Lagrange identity,
  window volume: **established identities** (r1, gatekeeper-confirmed).
- Affine naturality of the frozen Moyal product (`Q_*` theorem): **established
  derivation** (all orders; general contraction argument + n≤4 checks, gatekeeper n=3,4).
- Window weight `‖W(a)‖²_HS=(2π)^{−2}‖a‖²_L²` and the window sets: **recorded input**.
- Closed defect norms `ℓ²s²t²/(16r_*²)`, `s⁴t²/(64r_*²)`, relative ratio `ℓ⁴/t²`:
  **conditional derivation** — exact on the model window with the recorded weight,
  leading order in `s/r_*` for the coordinate window (finding-2 scoping).
- Q_*-side excess value `657/16` at the pinned parameters (CTRL-E): **established
  computation** (exact sympy integration; agrees with the gatekeeper's independent closed
  form).
- Regime chain `t ≫ (ℓ r_*)^{1/2} ≫ ℓ²` as `ℓ→0`: **conditional arithmetic consequence**
  of the recorded regime.
- No fit, no selection, no identification: **absent** (post-composition blindness
  respected).
- Literature: none cited; nothing to verify.

## Proposed changes

File: `chapters/appH-microscopic-proofs.tex` — one insertion only (same landing as r1).

- Landing: immediately before the `sec:status-A` Missing-step paragraph. Anchor (quote,
  occurs exactly once, live byte offset **83,336**, line 644, CRLFCRLF-preceded):
  boundary first line `\paragraph{Missing step.}`, boundary second line
  `An error-controlled identification of the algebraic inclusion generated`. Splice
  `payload + anchor` (blank-line join); everything before/after byte-identical
  (POST = PRE + 2,160 B verified: 1,039,156 = 1,036,996 + 2,160). Payload occupies POST
  lines 644-676; the anchor moves to line 677; the Missing-step paragraph remains the
  section closer.
- Kept unchanged: the item-145b paragraph and its closers ("it does not treat products",
  "do not close Problem~A"); the item-164 paragraph and closer; the Missing-step
  paragraph verbatim; no stale passage elsewhere (this adds one paragraph, replaces
  nothing). No Status/Priority/Completion tokens in the payload; single
  `\ref{ass:dictionary}` (definition ch03 L346, verified r1, unchanged); no `\cite`, no
  new `\label`.
- r1 -> r2 payload diff (4 edits, +188 B): (1) display line `-Q_*\bigl(` -> `-Q\bigl(`;
  (2) opener `Over the window of the preceding paragraph` -> `Over the linearized model
  window of the preceding paragraph, with its recorded weight,`; (3) after the (0,2)
  clause, `the defect symbols are independent` -> `these values are exact for the model
  window and to leading order in \(s/r_*\) for the coordinate window, and the defect
  symbols are independent`; (4) `forces \(t\gg\ell^2\),` -> `forces
  \(t\gg(\ell r_*)^{1/2}\gg\ell^2\) as \(\ell\to0\),`. All r1 claims that the review
  accepted are retained verbatim otherwise.
- Payload (`payload_src_r2.tex`, 2,160 B, sha1 `1d4208368ca3b3e985f14de83b3e2efcff8f1f40`;
  ASCII, all-CRLF, no BOM, one `\paragraph`, three displays, one scoped closer):

```latex
\paragraph{Products of the frozen local model at the stationary point.} Fix \(y_*=(\zeta_*,p_*)\) with
\(\zeta_*\neq0\), keep \(x_*\) and the pair \(Y_k\) of the preceding paragraph, and set
\(Q_*(h)=W\bigl(h(x_*+Dx(y_*)(y-y_*))\bigr)\). The linear part of
\(y\mapsto x_*+Dx(y_*)(y-y_*)\) pushes the constant bivector of \((\zeta,p)\) to
\(\Theta_{kl}(x_*)\), so \(Q_*\) represents the frozen Moyal product exactly:
\(Q_*(f)\,Q_*(g)=Q_*(f\star_{\Theta(x_*)}g)\), with no defect at any order. The gap
between this frozen model and the chart products is exact and nonzero on the chart: for
the coordinate symbols
\[
x_k\star x_l=x_kx_l+\tfrac{\mathrm i}{2}\,\Theta_{kl}(x)+S_{kl},\qquad
S=\ell^2\,\mathrm{diag}\bigl(\tfrac12,-\tfrac12,0,0\bigr),
\]
and the symmetric defect \(S_{kl}\) does not enter the commutator
\([X_k,X_l]=\mathrm i\,\Theta_{kl}(X)\): the symmetric content required by
Assumption~\ref{ass:dictionary} is not determined by any commutator estimate. Over the
linearized model window of the preceding paragraph, with its recorded weight, the
frozen-model defect has closed Hilbert--Schmidt norm,
\[
\bigl\|Q(x_0)\,Q(x_0)-Q\bigl(x_0\star_{\Theta(x_*)}x_0\bigr)\bigr\|_{\mathrm{HS}}^2
=\frac{\ell^2s^2t^2}{16\,r_*^2},
\]
with \(s^4t^2/(64\,r_*^2)\) for the pair \((0,2)\), whose defect is the drift of
\(\Theta\); these values are exact for the model window and to leading order in \(s/r_*\)
for the coordinate window, and the defect symbols are independent of \(y_*\). Measured
against the linear part of the coordinate symbol at \(p_*=0\), \(|\zeta_*|=r_*/\ell\),
the relative defect is \(\ell^4/t^2\): at \(t=s\) the recorded regime \(s^2\gg\ell r_*\)
with \(r_*\gg\ell\) forces \(t\gg(\ell r_*)^{1/2}\gg\ell^2\) as \(\ell\to0\), while for
general \((s,t)\) it is a further condition. These are identities and window estimates
on the recorded stationary background and model window: product-level error control
toward the matching requirement of
Assumption~\ref{ass:dictionary}, not an identification of the algebraically generated
set with \(H_D\) or \(U_{\mathrm{ent}}\), and it closes nothing in Problem~A.
```

## Verification scripts

All in this folder; r1 files superseded-by-copy (old bytes preserved; r1 pins still
pass — `payload_src_r1.tex` `7292bbd479…`/1,972 and `verify166_products.py`
`d0fdabf19c…`/18,092 are pinned and unchanged).

- `verify166_products_r2.py` (`sha1 04207919df…`, from r1 bytes via
  `_patch_verify_r2.py`: label rename + CTRL-E + header):
  `python -I verify166_products_r2.py` → **`MOY166 PASS=53 FAIL=0 TEETH_FIRED=5`**
  (53 = 52 + CTRL-E agreement check; 5 teeth = 4 + CTRL-E). Output `verify166_products_r2.out`
  (sha `fe104f8a58`) reproduced byte-identically on re-run. CTRL-E exact integral
  `= 657/16` (printed as `info` line) and inequality vs `9/16` (tooth).
- `make_payload_r2.py` (repo root): RAW-string payload, backslash-survival guard
  (item-144 trap, now also `\to`), `payload_kit.check_payload` → `payload guards: CLEAN`
  with **22 kit CTRL fires**; plus 6 own finding guards each with an injected positive
  control shown to fire: `CTRL-F1-DISP` (r1 display bytes tripped), `CTRL-F1-KEEP`
  (Q_*-over-deletion tripped), `CTRL-F2-WIN` (r1 opener tripped), `CTRL-F2-EXACT`
  (missing exactness scope tripped), `CTRL-F3-REG` (r1 regime tripped), `CTRL-JOIN`
  (blank-line-tail control). Guards are wrap-tolerant (match on CRLF-normalized bytes;
  the first draft matched raw line-joined bytes and failed its own assertion — a dead-guard
  class error caught by the guard firing on real r1 bytes). Report:
  `PRE 3a3f17734688/1036996 → INS 1d4208368c/2160 → POST db4ea3286c/1039156`,
  `GEN PASS`.
- `pins166_r2.py` (repo root) → **`PINS PASS`**: re-pins live appH (PRE), payload/insert,
  spliced file, verify r2 script + final line, generator, byte identity
  POST = PRE + payload, and the two superseded r1 artifacts against their r1 pins.
- `cert_r2.out`: out-of-repo compile certificate (own run, hard-capped 570 s via
  `scripts/run_capped.py`): `CERT PASS`, rc=[0,0,0,0], 0 undefined citations/references,
  0 multiply defined, **Overfull hbox total 0 (>2pt: 0)**, 493 pages, git-diff-check
  control FIRED, `run_capped: rc=0`. Re-run AFTER all payload edits (the cert input is
  the final `appH-spliced-r2.tex`, sha pinned).
- `python -I scripts/payload_kit.py selftest` → `SELFTEST PASS (23 positive controls
  fired; splice/replace/bib invariants hold)`.

Reproduction pack (invariants):
- `timeout 300 python -I proposals/166-a-rank4-local-weyl-products/verify166_products_r2.py` (run in folder)
  → `MOY166 PASS=53 FAIL=0 TEETH_FIRED=5`, info line `CTRL-E Q_*-side HS value = 657/16`.
- `timeout 300 python -I proposals/166-a-rank4-local-weyl-products/make_payload_r2.py` (repo root)
  → guards CLEAN, 22+6 CTRL fires, `GEN PASS payload=2160 B sha=1d4208368c post=1039156 B sha=db4ea3286c`
  (rewrites the three derived files byte-identically).
- `python -I proposals/166-a-rank4-local-weyl-products/pins166_r2.py` → `PINS PASS`.
- `python -I scripts/run_capped.py --timeout 570 -- python -I scripts/payload_kit.py cert "%TEMP%/cert166_r2b" chapters/appH-microscopic-proofs.tex=proposals/166-a-rank4-local-weyl-products/appH-spliced-r2.tex`
  → `CERT PASS`, Overfull >2pt = 0.

## Decisions Taken

- **Finding 2: option (i)** ("Over the linearized model window of the preceding
  paragraph, with its recorded weight," + explicit exact-for-model-window /
  leading-order-for-coordinate-window scope at the assertion point). Reasons: (a) it is
  the scoping the derivation actually establishes — the closed values are exact integrals
  under the flat model-window measure, while the coordinate window's recorded weight is
  itself leading-order (`appH` L204), so option (i) states each status where it holds;
  (b) the paragraph's closer already names the "model window", so (i) restores internal
  consistency without touching the closer; (c) for the infrared programme's error-control
  use (ass:dictionary matching) an exact-identity framing with a named scope is the
  usable form — a leading-order headline would force every downstream user to re-derive
  what is exact and what is not. Rejected: option (ii) (keep coordinate-window wording
  with "to leading order") — accurate but discards the exact-content headline and
  repeats the r1 framing the review flagged; rejected: moving exactness to the closer
  only — the review requires the scope "at the point where the norms are asserted".
- **CTRL-E added** (not merely the label rename): a rename alone does not prove the
  renamed check distinguishes Q from Q_*; the tooth pins the distinction at explicit
  parameters and cross-validates the gatekeeper's independent closed form (657/16).
- **Guard implementation rewritten wrap-tolerant** after the CRLF-sensitive guard
  version failed its own assertion — recorded so the gatekeeper sees the final code is
  the one that ran; positive controls use real r1 bytes, not synthetic stand-ins.
- Dead patch helper `_patch_gen_r2.py` deleted (superseded within-round, never an
  artifact; no payload/verify bytes involved). `_patch_verify_r2.py` kept as the audit
  record of the r1→r2 verify byte-surgery.
- Round-1 decisions unchanged (affine-transfer theorem statement, δ-identity convention,
  recorded window/weight inputs, no selection statement).

## Milestone assessment

Routine: no milestone trigger. Positive derivation-grade product-level error-control
data for the residue named by the item-145b closer; not a critical-path step of Problem
A, which stays OPEN / CRITICAL PATH for the matrix-derived label / PROGRAMME
CONDITIONAL.

## Status-label recommendation

Derived from live sources: critical-path list at the full-GR scope = A, B, C, D1, E, F,
G-derived, N (ch17 criterion + problem-ledger appendix); Problem A: OPEN / CRITICAL PATH
for the matrix-derived label / PROGRAMME CONDITIONAL. **No label changes proposed or
made.**

## Author decision needed

None. (No core change; spacetime stays emergent; O1 not adopted.)

## Remaining open step

Problem A's Missing step stands verbatim. Still needed after this package: (i) whether
the symmetric defect `S_{kl}` is absorbed by the functional actually being matched
(`U_ent[I(A:B)]` or `H_D`) — the defect is explicit and falsifiable but not yet paired
with either object; (ii) the gatekeeper's sharpest next product-level statement: bound
products via the recorded remainder by controlling the visible excess
`2(x₀∘aff₂)q₀+q₀²` (the `N₀` content on products; CTRL-E is its first exact evaluation);
(iii) exact coordinate-window norms (drop the model window / recorded-weight
convention); (iv) fluctuated / general non-quadratic background; (v) operator-level
comparison beyond degree 2; (vi) products for the `U_κ` family vs the Y-pair
(review-152-r1 avenue 4, untried).

## Special instructions for the gatekeeper

- Scope limits: closes nothing; no selection interpretation of the defect (post-
  composition blindness binds); "exact for the model window" must not be read as exact
  for the coordinate window, and vice versa the leading-order coordinate-window status
  is inherited from the recorded weight statement at L204, not derived here.
- Re-check first: (a) the one-token display edit and that `Q_*` survives in the
  representation sentence only (guards + counts); (b) CTRL-E: reproduce 657/16 and check
  it against the round-1 review closed form — this is the cross-validation between the
  review's computation and this package; (c) the renamed check label vs what it computes
  (Q-side defect symbol `ℓ²/2`); (d) window scope wording against L204-208; (e) regime
  chain arithmetic `s² ≫ ℓr_*, r_* ≫ ℓ ⟹ t ≫ (ℓr_*)^{1/2} ≫ ℓ²` as `ℓ→0`; (f) byte
  contract: PRE `3a3f1773…`/1,036,996 (re-verified live this round; tree clean, DIGEST
  CURRENT), anchor byte **83,336** line 644 count 1, blank-line join, POST
  `db4ea3286c`/1,039,156 = PRE + 2,160; (g) the cert in `cert_r2.out` was produced from
  the final pinned spliced file — re-run if any byte of the payload changes.
- The r1 review's findings 1-4 are each mapped in "Research and reasoning"; nothing in
  the r1 accepted mathematics was altered beyond the one display token.
