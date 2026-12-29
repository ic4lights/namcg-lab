> **Provenance note (orchestrator, 2026-12-28).** The task output file for this review was empty (a known failure mode in this environment) and the agent's JSONL transcript carried no assistant text, so this file is a transcription of the gatekeeper's reply as delivered to the orchestrator through the task-notification channel, not an extraction from the raw transcript. HTML entities from the delivery channel have been converted back to their literal characters. Round 3 of package 316.

VERDICT: ACCEPT | MILESTONE: none | FLAGS: none | PROGRESS: improving | OPEN: 0/0

## Verdict

Both round-2 blocking findings are genuinely closed — the B1 referent is now a topic phrase matching exactly 1 of 296 headings with a working uniqueness control, and the B2 re-anchor to L3089 is zero-collateral, confirmed by a resolver I wrote from scratch rather than by the pack's own — the r3 payload's mathematics re-derives independently at off-default parameters, its wording does not overstate scope, and its anchor, byte accounting and compile certificate all verify.

## Source reading

**Digest + targeted reads.** Not a full scan.

- `python scripts/make_digest.py --check` prints `DIGEST CURRENT`; head `1e9535e1b8cada86ef98f6ec256423b58c3ff261`, tree-hash `c6f602b27b902a71`, chapters-hash `a83804257609710d`, `files: 30`, `dirty-chapters: no`. No unreadable files.
- The digest's appH file-hash `95739b4894a7` matches my own byte measurement of the live file: `chapters/appH-microscopic-proofs.tex` = 1,788,675 B, sha256 `95739b4894a77917ce6d6801e3b4afec0a6b314d44a96efc3f9014a81f028ff2`, CRLF 10,714, bare LF 0, bare CR 0, 10,715 lines, 296 `\paragraph{` openings, 12 `\section`. Unchanged by my runs; `git status --porcelain -- chapters/ bib/` is empty at HEAD `1e9535e`.
- This also resolves the "superseded wrong pin" noted earlier in the package: `bffa15351cd70cd655228fd6c3235da0253a1972` is the **SHA-1** of the same bytes, not a different file. Hash-algorithm confusion, not tampering.
- Targeted reads in full: appH L1–40 (Problem A ledger label), L2759–L2766, L2883–L2931 (the referent block), L3046–L3090 (the block before the anchor and the anchor block), section-boundary map of the whole appendix; `chapters/ch17-agenda.tex` L680–L734; `reports/ledger.md` blocks 209–213 and the block index; `proposals/316-.../proposal-r3.md`, `review-r2.md`, `review-r1.md`, `proposal-r1.md` (normalization and E1 passages), `payload_316r3.tex`, `payload_316r3_src.tex`, `build_316r3.py`, `cert_316r3.py`, `ords_316.py`, and the stored outputs.
- **Full-scan status.** Protocol 3(a) is nominally due here (last full scan at ledger ordinal 222; this would be 227). It was **not** completed and I do not claim it. What I did instead: a mechanical 30-file corpus sweep (terminology census, contradiction scan for every substantive claim the payload makes), a full structural analysis of the appH insertion region (all `\paragraph`/`\section` openings L2700–L3150 mapped, all 296 headings classified), and full reads of every passage the payload names or relies on. Trigger 3(c) does **not** apply: the payload adds no definition, assumption, scope statement or status passage, and introduces no `\label`, `\ref`, `\eqref` or `\cite`. Trigger 3(b) does not apply (no milestone). I recommend the 3(a) scan be discharged at the next gatekeeper item or at integration, and that this review not be recorded as having discharged it.

## Claim under review

Package 316, round 3. The payload is one `\paragraph` block, 2,300 B, recording a first-order quasi-free (Gaussian) lift at `b_2=0`:

1. **E1** — with `\mathcal O_\epsilon=O_\epsilon\oplus O_\epsilon`, `M_\epsilon=O_\epsilon^{\mathrm T}\Delta_\Pi O_\epsilon` and `C_0` the constant-block vacuum covariance, `\mathcal O_\epsilon^{\mathrm T}C_0\mathcal O_\epsilon=\mathrm{diag}(M_\epsilon^{-1/2},M_\epsilon^{1/2})`.
2. **E2** — relative to the `\pm\mathrm i` eigenspace splitting of that vacuum's complex structure, the creation block is `\beta_\epsilon^{\mathrm{cr}}=\tfrac12(O_\epsilon-\Delta_\Pi^{1/2}O_\epsilon\Delta_\Pi^{-1/2})`, vanishing when `O_\epsilon=1` or when `[O_\epsilon,\Delta_\Pi]=0`.
3. **E2b** — at every finite matrix size the mean of the number operator of `\omega_0` in `\omega_0\circ\alpha_\epsilon` equals `\mathrm{Tr}(\Delta_\Pi^{1/2}(\beta_\epsilon^{\mathrm{cr}})^{\mathrm T}\Delta_\Pi^{-1/2}\beta_\epsilon^{\mathrm{cr}})`, and is finite there.
4. **Lattice facts** — for `\Xi=[T_\kappa,1_R]` with `\kappa` on pairs at separation `b` crossing `\partial R`, the sum behaves as `\epsilon^2` to leading order on the computed range; over `n\le256` (d=1), `n\le12` (d=2), `n\le8` (d=3) it increases under refinement at fixed box in all three dimensions; in d=2,3 the separation stays at one lattice site so the physical separation decreases with the box; in d=1 it stays within half a lattice spacing of `b`.

Round 3 is a revision round. Its four changes from r2 are exactly the dispositions of review-r2's findings: **B1** (wrong ordinal referent) replaced by a topic referent, **B2** (18 collateral casualties at the old anchor) resolved by re-anchoring to L3089, **M1** (the "Hilbert–Schmidt norm in the one-particle metric of `\omega_0`" gloss) deleted, **m1** ("quadratic in `\epsilon`") softened to "behaves as `\epsilon^2` to leading order", **m2** (duplicated closing clause) removed. **m3** left unchanged. The mathematics is asserted unchanged from r2.

**Original target.** `Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL.` — quoted verbatim from the problem-ledger appendix, `chapters/appH-microscopic-proofs.tex` L16–L17, with its scope qualifier intact: *"The target is the Problem~A item of Section~\ref{sec:ch17-done}: Assumption~\ref{ass:dictionary} derived, or the chains of the other critical-path problems re-derived without invoking it. Neither is achieved; the general matrix-to-modular map, a sub-problem of the second for the chains that use the algebra of Definition~\ref{def:rhoD}, remains unproved."* Chapter 17 item 1 (`chapters/ch17-agenda.tex` L721–723) reads: *"Problem~A: Assumption~\ref{ass:dictionary} is derived, or the chains of the other items are re-derived without invoking it. Renaming the same map does not meet this item."* Status: **OPEN. Priority: CRITICAL PATH.**

Insertion point confirmed inside Problem A's section, which runs L12–L3469 (Problem B opens at L3470), so the "not closure" scoping is unambiguous.

## Checks performed

**Reproduction pack, re-run in full (all exit 0).** `python scripts/payload_kit.py selftest` → `SELFTEST PASS (23 positive controls fired; splice/replace/bib invariants hold)`. `build_316r3.py` → `BUILD OK`, custom guards CLEAN, **18 custom positive controls fired / 0 dead**, all 8 structural controls S1–S8 FIRED with their mutated arguments (S7's control reports 6 covariance mentions when widened to L2600, proving the segment test has teeth), all 20 kit `CTRL-FIRED` lines. `cert_316r3.py` → `CERT PASS` / `CERT_RESULT PASS`. `ords_316.py` → exit 0. `verify_316.py` → 56 checks, 0 failures. `worst_316.py` → worst residual 1.258e-12 over all three identities. `epscale_316.py`, `norms_316.py`, `unheaded_316.py`, `scale_316.py`, `nums_316.py`, `explore_316.py`, `smooth_316.py`, `window_316.py`, `dep_316.py` → all exit 0. Stored outputs on disk match my re-runs (`build_316r3_output.txt` 3,427 B `dff7db71d6bcf52f`; `cert_316r3_output.txt` 1,324 B `3146e4816a056e85`; `ords_316_output.txt` 9,255 B `4933c8e0fa65095f`).

**Off-default parameters (the pack must have teeth).** Every numeric claim re-checked away from the defaults: `epscale_316.py` runs 6 `(d,n,m)` points including d=2 and d=3; `worst_316.py` sweeps to `(d=1 n=64 m=6)`, `(d=3 n=8 m=1)`, `\epsilon=0.3`; `norms_316.py` adds `(d=2 n=6 m=1 \epsilon=0.25)`; `verify_316.py` P6 covers d=1 n=16…256, d=2 n=6…12, d=3 n=5…8, each with a reversed-list monotonicity control that must fail.

**Independent re-derivation of the central equations.** I wrote my own checkers under `C:\Users\redgi\AppData\Local\Temp\gk316r3\`, importing nothing from the pack:

- `indep7.py` — Gaussian E1/E2/E2b with my own conditioned SPD generator and my own orthogonal group element, at 18 points `(N,\epsilon)\in\{4,6,9,13,17,25\}\times\{0.05,0.37,1.3\}`. Worst residuals: **E1 6.5e-14**, **E2b 2.5e-15** (relative), vanishing-at-`O=1` 1.9e-15, vanishing-at-`[O,\Delta]=0` 1.5e-15, orthogonality 8.9e-16, symplecticity of `\mathcal O_\epsilon` 8.9e-16. An earlier run of mine (`indep5.py`) produced spurious 1e14 "failures"; I traced this to my own SPD generator collapsing the spectrum when `A=A_0+A_0^T` had a near-zero mean eigenvalue, not to the claim — `indep6.py`/`indep7.py` corrected the generator and all 18 points are non-degenerate. Recorded here so the false alarm is not propagated.
- Algebraic re-derivation, independently of numerics: for real orthogonal `O`, `M^{1/2}=O^{\mathrm T}\Delta^{1/2}O` and `M^{-1/2}=O^{\mathrm T}\Delta^{-1/2}O` (square both, use uniqueness of the SPD root), giving E1 immediately. For E2, writing `z=f+\mathrm i\Delta^{-1/2}g` and decomposing `z'=\alpha z+\beta\bar z` forces `\alpha+\beta=O` and `\alpha-\beta=\Delta^{1/2}O\Delta^{-1/2}`, hence `\beta=\tfrac12(O-\Delta^{1/2}O\Delta^{-1/2})` exactly. E2b follows from `\mathrm{Tr}(\Delta^{1/2}\beta^{\mathrm T}\Delta^{-1/2}\beta)=\mathrm{Tr}(\Delta^{-1/4}\beta\Delta^{1/4}(\Delta^{-1/4}\beta\Delta^{1/4})^{\mathrm T})` by cyclicity — confirmed numerically to 1.5e-15 in `indep8.py`.
- `indep9.py` — the load-bearing structural identity, on my own lattices at `(d,n,m)=(1,12,2),(1,20,3),(2,6,1),(2,9,2),(3,4,1),(3,5,1)`: with `P` a sharp projection and `T` of crossing support, `\mathrm{PTP}=0` exactly, and `[\Xi,P]-(TP+PT)` and `[\Xi,P]-T` both have residual **exactly 0.0**. (Algebraically: `[\Xi,P]=TPP-2\mathrm{PTP}+P^2T=TP+\mathrm{PT}` when `\mathrm{PTP}=0` and `P^2=P`.)
- `indep1.py` — independent splice. Anchor matched uniquely at L3089 by both prefix and exact-line match, preceded by `\r\n\r\n`; `post == pre.replace(anchor, payload+anchor, 1)` True; delta exactly +2300; POST sha256 `a9fad86c12d1333284b09478d7d31b7edb715187f4d6d1e1d1da3e378d13b417`, 1,790,975 B.
- `indep2.py` — ordinal collateral resolver written from scratch, not importing `ords_316`. Independently reproduces **20 changed occurrences on 18 distinct lines** at the r2 anchor L2932 (positive control fires) and **0** at the r3 anchor L3089, with the same casualty list `[2933,2934,2956,2965,2969,2971,2977,2978,2984,2990,2993,2999,3005,3006,3033,3037,3063]` and the same PRE→POST target mapping. Also 0 digit-form ordinal paragraph references file-wide and 0 references inside the payload.
- `indep3.py` — referent uniqueness. The payload's phrase matches exactly **1** of 296 `\paragraph` headings (L2883); the short phrase "the slice" matches **7**, so the uniqueness test has teeth. `covarianc` occurs at L2715, L2761, L2766, L2909, L2913 in L2600–L3089 and **0 times in L2932–L3088**, so "the covariances asserted above" still resolves backwards past the insertion point, into the block the payload names.
- `indep8.py` — the half-lattice-spacing claim: 0 violations of `|m/n-0.1|\le 1/(2n)` over `n=16…256` in d=1; `m(n)=1` for every `n` in d=2 (4…12) and d=3 (4…8), confirming both the "one lattice site" and "physical separation decreases" statements.

**Escape-eating / CRLF discipline.** The command multiset of `payload_316r3_src.tex` (LF, 2,263 B) is identical to that of `payload_316r3.tex` (CRLF, 2,300 B); backslash count 137 in both. No `\rho`→CR class failure. Payload: CRLF 35, bare LF 0, bare CR 0, no BOM, UTF-8.

**Byte and line accounting.** PRE 1,788,675 B → POST 1,790,975 B, delta **+2300** exactly; 10,715 → 10,750 lines (+35); 296 → 297 paragraph blocks (+1); anchor PRE line 3089 → POST line 3124; payload occupies POST lines 3089–3123; the block it names opens at POST line 2883, unchanged from PRE. Cross-checked against the sha256 recorded in `build_316r3_output.txt` — MATCH.

**Compile certificate.** Out-of-repo copy, `pdflatex; bibtex; pdflatex; pdflatex`, `rc=[0,0,0,0]`. Undefined citations 0, undefined references 0, multiply defined 0, bibtex warnings 0. **Overfull \hbox: total 0, > 2.0pt 0, max 0.000pt** — right-margin discipline satisfied with no baseline comparison needed, since the total is zero. 706 pages, 4,907,297 bytes. All 4 text probes found exactly once in POST and absent from PRE. `git diff --check rc=0` with an injected trailing-space control that FIRED (rc=2). Scratch trees removed.

**Diff minimality.** `payload_316r3_src.tex` vs the r2 source differ in exactly the four claimed edit sites and nothing else.

**Payload hygiene.** `\label{`, `\ref{`, `\eqref{`, `\cite`, `\bibitem`, `Status:`, `Priority:`, `Completion:`, `PROGRAMME`, `DERIVED`, `closes nothing`, `close nothing`, `as proposed`, `the researcher`, `TODO`/`FIXME`/`XXX`: all **0**. `not closure`: 1 (heading). Longest source line 81 chars. No consecutive repeated closing status lines.

**Rule 7 (no unsourced numbers).** The only numerals in the payload are the range bounds 256/12/8 (matching `verify_316.py` P6's computed ranges), the `\tfrac12` in the definition of the creation block, and the subscripts `b_2`, `C_0`, `1_R`. All sourced. No unsourced numbers.

**Consistency with the current agenda and ledger.** Problem A's ledger label is unchanged (quoted above). `reports/ledger.md` last integrated block is `## 226 - 315-a-tree-four-leg-reflected-form`; package 316 is not yet in the ledger, consistent with it being under review. Block `## 212 - 298-a-pomega-slice-momenta-state` is the integration that created the referent block at L2883, so the payload's referent is a real, already-accepted block. No status, priority or completion label is touched anywhere in the payload.

**Terminology census over all 30 chapter files** (mechanical sweep): `one-particle metric` **0** — confirming the deleted M1 gloss referenced a term that does not exist in the manuscript, so its deletion was correct, not a loss; `one-particle` 84; `creation block` 0; `Shale`/`Stinespring` 0; `nonnegative Laplacian` **1** (appH L2766, matching the payload's gloss verbatim); `complex structure` 12; `eigenspace` 16; `implementab` **1** (appH L7243, "implementable by inner automorphisms of its irreducible Weyl", so the payload's heading term "implementability" is established manuscript vocabulary); `number operator` 3; `PROGRAMME CONDITIONAL` 104 / `PROGRAMME-CONDITIONAL` 0 (the payload contains neither).

## Findings

**F1 — Severity: minor. Location: payload L16, L22–23 vs appH L3069.**
Finding: the payload's `\beta_\epsilon^{\mathrm{cr}}` shares its base symbol with the manuscript's `\beta_\epsilon`, which occurs exactly once in the whole appendix, at appH L3069 — 20 lines before the insertion point and inside the same Problem A first-order chain — where it denotes a *state map*: "the third term equals the change of the state `\omega_0\circ\beta_\epsilon`, `\beta_\epsilon` the map above".
Reason: the two objects are different (a creation block on the `(f,g)` test-function space vs a symplectic map on gauge fields), the `{\mathrm{cr}}` superscript disambiguates, and the payload never writes the bare symbol, so no contradiction arises. The manuscript already reuses symbols across the appendix — `C_0` is the constant-block vacuum covariance at L2911 and a Seeley–DeWitt coefficient at L4322/L4461 — so reuse is within existing practice. What is new is that the collision is now *within* one section at 20 lines' distance.
Required action: **none.** Recorded so the integrator is not surprised during splicing and so a future reader of L3069 knows the superscript is load-bearing. Adding a disambiguation clause would grow the payload beyond the smallest accurate text, which CLAUDE.md forbids.

**F2 — Severity: minor, pre-existing and outside this package's scope. Location: appH L3069.**
Finding: L3069 introduces `\beta_\epsilon` as "the map above" without ever defining the symbol; it occurs exactly once in 10,715 lines.
Reason: this is a looseness in an already-integrated block (the L3046 block, items 214/215), not introduced by 316. It is surfaced because 316's insertion makes the vicinity more visible.
Required action: none from this package. Flagged for the author's awareness only; I do not propose a fix, since originating one would be research.

**F3 — Severity: minor, informational. Location: payload L3–5 vs appH L2766 and L2902–L2914.**
Finding: the referent block the payload names (L2883–L2931) contains **0** occurrences of `\Delta_\Pi` and **0** of "nonnegative". `\Delta_\Pi` is defined at L2766, in the block opening at L2759, not in the block the payload cites.
Reason: this is **not** a mis-attribution. The payload is self-contained: its "with `\Delta_\Pi` the nonnegative Laplacian of `\Pi`" clause supplies the definition, and that clause matches L2766's wording verbatim. I record it only so the integrator understands that the "keep the notation of item~(ii)" sentence and the gloss clause are doing separate jobs, and that deleting the gloss clause (as M1 did) would have broken this.
Required action: none.

**F4 — Severity: minor, informational — a correction to the review record, in the researcher's favour. Location: `review-r2.md`, B2 collateral table.**
Finding: review-r2's table printed the PRE referent of each casualty one `\paragraph` block late. It recorded, e.g., L2933 "the four preceding paragraphs" as having its referent open at L2759; the true PRE target is **L2683**. My independent resolver (`indep2.py`) reproduces the corrected values and the pack's own corrected table, including the PRE→POST mapping (L2933, N=4, L2683→L2759).
Reason: r2 counted the containing block inclusively; the appendix counts exclusively, so the target is `starts[b-N]`, not `starts[b-N+1]`. The researcher's correction in proposal-r3 is right. Two points matter for propagation: (i) r2's "required change" column (increment the numeral by one) **was** correct and remains correct; (ii) r2's operative conclusion — 18 numeral-qualified occurrences on 17 distinct lines break at the r2 anchor — is **unaffected** and is confirmed by my independent resolver. This is the second gatekeeper-side record error in this package (the first was r1's m6, which instructed the string that became blocking B1).
Required action: none on the manuscript. I am **not** raising `PRIOR-CLAIM-ERROR`: that flag is for a previously merged or accepted *claim* being wrong, and no manuscript text is affected — `review-r2.md` is a review record whose conclusion stands. The orchestrator should simply not propagate r2's referent column.

**F5 — Severity: minor, informational — verified discrepancy, correctly handled. Location: proposal-r3 vs `review-r2.md` m1 table.**
Finding: review-r2 recorded `S(\epsilon)/\epsilon^2 = 0.20613` at `\epsilon=0.60` for `d=1 n=10 m=1`; the current run gives `0.2061247`, max deviation `5.32e-6`.
Reason: I re-ran `epscale_316.py` and reproduce both the value `0.20612` and the deviation `5.32e-06` exactly. The other four entries (`0.21050 0.21041 0.21004 0.20942`) reproduce to the recorded precision. This is a last-digit rounding difference in the r2 record. The researcher reported it rather than silently editing it, which is the correct handling.
Required action: none.

**No blocking findings. No major findings.**

Two declinations I record explicitly rather than bury:
- The M1-optional norm identity (stating which Hilbert–Schmidt norm the trace *is*) was declined by the researcher. I concur. `norms_316.py` shows the trace equals `||\Delta^{-1/4}\beta\Delta^{1/4}||_F^2` to ratio 1.000000 while the plain `||\beta||_F^2` has ratio 0.2717 at the recorded point and 0.4747 at an off-default point; my own `indep8.py` reproduces the identity to 1.5e-15 and shows the plain Frobenius norm is a genuinely different number (ratios 1.9–3.6 across `N=5,8,14`). Adding the corrected identity would be new content, not a correction, and the deletion is already the smallest accurate record.
- The `scale_316.py` docstring fix and the decision to leave `verify_316.py`'s local use of "one-particle metric" unchanged are both correct. The latter is a *local* definition there (`G_0=C_0`), not an assertion of a Frobenius equality, and `chapters/` carries 0 occurrences of the phrase.

## Scope of what is established

**DERIVED exactly, within stated hypotheses** (each independently re-derived by me, not taken from the pack):
- E1, the covariance reduction, for any real orthogonal `O_\epsilon` and SPD `\Delta_\Pi`, under the pinned normalization `C_0=\mathrm{diag}(\Delta_\Pi^{-1/2},\Delta_\Pi^{1/2})`. That normalization is a declared convention, not a manuscript statement (`\Delta^{-1/2}` has 0 occurrences in `chapters/`); it is pinned by two internal checks that r1 recorded and r1's review verified — the symplectic eigenvalues of `\mathrm iSC_0` are all exactly 1, and `\langle N\rangle_{\omega_0}=0` in the mode quadrature basis — both present in `verify_316.py` and passing. The identity is also robust to a scalar rescaling of `C_0` only up to that same factor, so the convention declaration is load-bearing and correctly made.
- E2, the creation-block formula, as the anti-linear coefficient in the `\pm\mathrm i` eigenspace coordinates, and both vanishing cases.
- E2b, the mean-number identity, and its finiteness at every finite matrix size (a finite trace).
- The structural identity `[\Xi,1_R]=T_w` for `\Xi=[T_w,1_R]` with `1_R` a projection and `T_w` of crossing support, via `\mathrm{PTP}=0`.
- The four lattice facts, over the stated ranges only.

**PROGRAMME-CONDITIONAL, explicitly not established** (the payload's own closing sentence is accurate on every point):
- `\omega_\epsilon` as a state on a single Hilbert space in the continuum — **not constructed**.
- The continuum limit of the sum — **not taken**; the payload's own growth evidence points away from it.
- Implementability (Shale–Stinespring) — **not established**. The payload reduces the first-order lift to that question and stops; it does not answer it. Note this is precisely why the deleted M1 gloss had to go: the payload cannot currently say *which* norm the trace is a norm of without adding content.
- `b_2\neq0` — not treated. The support obstruction at L2916–2917 is exact and sharp within its class.
- Orders beyond the first in `\epsilon` — not treated.
- `Assumption~\ref{ass:dictionary}` — **not derived**.

**Problem A remains OPEN, CRITICAL PATH for the matrix-derived label, PROGRAMME CONDITIONAL.** No label change is proposed or implied. The package adds no definition, assumption, scope statement or status passage, keeps spacetime emergent, and introduces no citation, so no `citecheck.py` run was required and no literature claim needs checking.

**Ranking of relaxations that could still favour the infrared / full-GR derivation** (per the 2026-10-15 open-avenues directive; I am listing these, not originating them):

1. **Most promising — control the growth.** The package's own obstruction is that the Shale sum increases under refinement. A bound, or a cancellation mechanism in the conjugation structure `\Delta_\Pi^{1/2}(\beta^{\mathrm{cr}})^{\mathrm T}\Delta_\Pi^{-1/2}\beta^{\mathrm{cr}}`, that either yields convergence or recasts the divergence as absorbable, would convert this from an obstruction into a derivable input. This is the upstream gating step for the entire first-order Gaussian chain: ledger items 209–215 all inherit it, and `reports/ledger.md` records that a derivation of B or F invoking `ass:dictionary` is DERIVED only after Problem A (`ch17-agenda.tex` L692–693).
2. **`b_2\neq0`.** The largest single scope limitation. L2926 records that `\mathcal R_b` "needs a prescription that is not given here"; a relaxed class — distributions on the slice rather than supported on it, or the cover-lift prescription — would widen the whole chain rather than this edge alone.
3. **Beyond first order in `\epsilon`.** The measured cubic coefficient (`c_3=-0.005742` at `d=1 n=10 m=1`, fit residual `8.7e-5`) is a concrete handle on whether higher orders are controlled by the same structure. Untested.
4. **A stated regulator for the continuum limit.** Would be a genuine step, but only if it is a regulator and not a fit; the review method treats a matched or fitted coefficient as not a microscopic derivation.
5. **Least promising within this chain — sharpening the range bounds or the drift statistic.** The integrated text records these statistics as carrying no data for the target; under the derivation-first dispatch priority this is deprioritized however close it is.

## Recommended disposition

**Integrate as-is.** `payload_316r3.tex` (2,300 B, sha256 `aaf029a56e42d1d9cfe5097fc3ceea985bf3c5cbc01cdcf422893c2ab7384e7d`) spliced before appH L3089 yields POST sha256 `a9fad86c12d1333284b09478d7d31b7edb715187f4d6d1e1d1da3e378d13b417`, 1,790,975 B, which is compile-certified out-of-repo with 0 Overfull \hbox and 0 undefined references. Proposed integration ordinal **227**.

Three operational notes for the integrator, none of which changes the payload:
- Re-measure the live PRE from bytes rather than hard-coding; the pin I verified is appH `95739b4894a7…` / 1,788,675 B / 10,715 lines / anchor unique at L3089.
- Expect the `\beta_\epsilon` at L3069 to be nearby (F1). It is a different object; the `{\mathrm{cr}}` superscript is what separates them.
- Do not propagate the referent column of `review-r2.md`'s B2 table (F4); the corrected targets are L2683-based, as `ords_316.py` and my independent resolver both print.

The 3(a) full scan remains **undischarged** and should be routed to the next gatekeeper item or to integration.

## Corrected snippet

None required. The payload is accepted as written; no correction to any passage is needed, and I propose no replacement text.