VERDICT: ACCEPT | MILESTONE: none | FLAGS: PRIOR-CLAIM-ERROR | PROGRESS: improving | OPEN: 0/0

## Verdict

Round 2 is correct and I retract round-1 Finding 1 outright: my r1 claim `⟨V⟩_G = 0` was false, the researcher's `⟨V⟩_G = A Σ_x tr(C_u K_x)` is right, and every other r1 finding is verifiably fixed with the payload introducing no overclaim and no margin breach.

## Source reading

Digest + targeted reads. `scripts/make_digest.py --check` printed `DIGEST STALE (head changed)`: digest head `3032a42` vs HEAD `ab065f8`, `dirty-chapters: yes`, and the digest's appH entry (`08b5c2d29045`) does not match the current file. Per the author directive I applied 3(d) directly rather than relying on the digest: I read `chapters/appH-microscopic-proofs.tex` L15-17 (Problem A ledger label), L3157, L3201-3204, L3219, L3248, L3289, L3405 (anchor), L7939-7952 (`\mathbb D_c`), `chapters/ch17-agenda.tex` L711-752 (`sec:ch17-done`), and `reports/ledger.md` L9833. I did **not** perform a full scan and do not claim one. No file was unreadable.

Contradiction grep across `chapters/*.tex` for four-leg / irreducible / `⟨V⟩_G` claims came back clean: only appH L3248 and L3289 mention "the four-leg term of \(V\)", both as explicitly **not treated**; `grep -rn "langle V\\rangle" chapters/*.tex` is empty. So no merged manuscript claim is contradicted by this insertion.

## Claim under review

`V = A Σ_x W(x)²` with `W(x) = Σ_{y,z} B_x(y,z) u(y) v(z)` at the constant block, first order in the coupling. The package establishes the Wick class decomposition

`⟨VO⟩_G = D_c + ⟨V⟩_G⟨O⟩_G`, with `D_c := ⟨VO⟩_G − ⟨V⟩_G⟨O⟩_G`,

the closed form `⟨V⟩_G = A Σ_x tr(C_u K_x)` with `K_x = B_x C_v B_xᵀ`, the six-two-subset form of the connected class, and the mixed-channel four-term display. It claims none of: a sign, a positivity, a strict time-zero restriction, a connection-exchange identity, or closure of Problem A.

Original target: Problem A, tree four-leg reflected form at `g²`. Verbatim from the problem-ledger appendix (`chapters/appH-microscopic-proofs.tex` L15-17): `Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL.`

## Checks performed

**Adjudication of r1 Finding 1 (independent re-derivation, my own engine).** I wrote a from-scratch enumerator, `proposals/315-a-tree-four-leg-reflected-form/gk/gkclean.py`, that imports none of the researcher's code: it lists all 105 perfect matchings of the 8 legs of (V monomial, O monomial), carries the vertex tensor on axes `(y,z,y2,z2)`, handles `C_uv ≠ 0` automatically, and classifies each matching connected/disconnected by whether any vertex–external edge appears. Results across four parameter sets (`nu=nv=3, nx=2/3`; `4,4,2`; `5,4,3`; plus six further shapes `3,3,2`×2 seeds, `4,3,2`, `3,4,2`, `6,2,3`, `2,6,3`):

- `⟨V⟩_G = A Σ_x tr(C_u K_x)`: rel err 0.0 to 2.3e-16.
- disconnected class `= ⟨V⟩_G⟨O⟩_G`: rel ~1e-16, both u and mixed channels.
- connected class `= 2A Σ_x Σ_{six two-subsets} (C_u f_i)ᵀ K_x (C_u f_j) C_u(f_k,f_l)`: rel ~1e-15/1e-16.
- mixed-channel four-term display: rel ~1e-14/1e-16; `⟨O⟩_G = C_u(f_1,f_2)C_v(g_1,g_2)` exact.
- three-partition reading **fails** at rel 0.175–1.001 → six is correct.
- teeth: `Cuv_scale=0.05` breaks the closed forms (V rel 6.8e-3, conn rel 7.5) while the decomposition stays exact; `Cuv_scale=0.3` breaks further; `C_v → 3C_v` gives exactly ratio 3.000000; of the three vertex self-pairings exactly one survives.
- sign behaviour: `tr(C_u B C_v Bᵀ) > 0` strictly for PD covariances + real B (3000 draws, min 7.9e-09, zero negatives) and strictly negative for purely imaginary (Moyal-like) B — so "not zero" is safe in magnitude but the sign flips with the reality convention of `B`, which is exactly why the payload correctly refuses to claim one. A degenerate-kernel probe (rank-1 `B`, 4000 draws) produced no exact zero either, so the trace vanishing is not a live risk under the stated hypotheses.

**Pack re-run.** `python scripts/payload_kit.py selftest` → `SELFTEST PASS (23 positive controls fired)`. `make_payload_r2.py` → `GENERATOR OK`, PRE `de01b9aa30a04c9910d97ea5278af3b7749d3a50`/1784406 B, INS `53e6f226d77e5a751f79245955e269060e68a03b`/4269 B/CRLF=33, POST `bffa15351cd70cd655228fd6c3235da0253a1972`/1788675 B — **all four match the expected pins**. 20 `CTRL-FIRED` lines including `no-Vmean-zero`, `no-bare-D`, `no-three-partitions`, `no-r1-cancellation-clause`, `no-exact-on-A`, `no-sign-claim`, `no-time-zero-claim`, `no-closure`. `verify_315_r2.py` → `ALL PASS (33/33)` at default and `ALL PASS (33/33)` with `--offdef`; `--mutate` → `MUTATIONS ALL CAUGHT (6/6)`, M5 being precisely "the review-r1 claim `⟨V⟩_G = 0`", caught at rel 4.697. `diag_315_r2.py` (a second, independent engine) → `⟨V⟩_G` rel 7.061e-16, disc rel 3.527e-15, `2A*S6` rel 1.433e-14, `2A*S3` rel 0.4404 (fails), `S6/S3 = 1.786856`.

**Independent splice.** Not via `payload_kit`: normalising `payload_src_r2.tex` from LF to CRLF and applying `replace(anchor, payload+anchor)` reproduced POST `bffa1535…`/1788675 B byte-for-byte; byte accounting `len(POST) − len(PRE) = 4269 = len(INS)`; prefix and suffix identical to PRE; 0 bare LF, 0 bare CR; payload not already present in PRE; refs `['ass:dictionary']`, cites `[]`.

**Anchor and status lines.** The two-line anchor `\paragraph{Missing step.}` preceded by its paragraph is unique (count 1); the single-line form occurs 8 times, so the integrator must splice on the two-line form. The 17 Status/Priority/Completion lines are **byte-identical** PRE vs POST. 0 new labels; the payload contains 0 `\label`.

**Right margin (own out-of-repo certificate, `gk/gk_cert.py`).** Scratch trees under `%TEMP%\gk315r2`, both built from the repo with appH replaced only in POST. PRE baseline 704 pages / 4896994 B: **0 Overfull \hbox, 0 above 2pt, max 0.000pt**. POST 706 pages / 4906126 B: **0 Overfull \hbox, 0 above 2pt, max 0.000pt**; 0 new boxes above 2pt versus baseline; 0 undefined-citation warnings, 0 multiply-defined, 0 "There were undefined references", 0 bibtex warnings. `pdftotext` probes: the paragraph renders at the intended anchor, immediately after the item-225 closer and before "Missing step."; the forbidden r1 strings are absent. (Three initial probe false alarms — `operatorname`, `which cancels`, `this paragraph does not close Problem~A` — all traced to a `~`-rendering artifact and to **pre-existing** entropy-section text at appH L6197/L6240; the payload contains zero occurrences.) Scratch trees removed; appH re-hashed to `de01b9aa…`/1784406 B; `git status` shows no manuscript change.

**Other r1 fixes.** Finding 2 ✓ (six pairings, engine-verified). Finding 4 ✓ — all 7 `D` occurrences in the payload are `D_c`, zero bare `D`; the `\mathbb D_c` near-miss is confirmed at appH L7939/7940/7944/7952 exactly as claimed; bare `D` is the resummed-propagator denominator at appH L3219, so the rename is well-motivated; no exact `D_c` exists anywhere in `chapters/`, `frontmatter/`, or root `.tex`. Finding 5 ✓ — "(exact)" dropped from the `A` sentence and replaced by a normalisation clause; remaining "(exact)" attach to identities that are exact. Finding 8 ✓ — `if False else` debris gone from `verify_315_r2.py`, retained only in the untouched r1 record. Findings 3/6/7 ✓ record-level: `reports/ledger.md` L9833 confirms avenue (3) is "connection-fluctuation quartic term (delta(-Box) != 0)", distinct from the connection exchange, and appH L3248/L3289 confirm the connection coupling is listed as not treated; "which this package locates but does not compute" is dropped.

**Not verified / not run.** No literature was consulted (the payload contains 0 `\cite`), and `scripts/citecheck.py` was not run (no `.bib` touched). `scripts/build_check.py` was not run because it writes to the repository; my own out-of-repo certificate stands in for it.

## Findings

**Finding 1 (blocking) — RETRACTED, my round-1 error.** Location: `review-r1.md` Finding 1 and its corrected snippet. Finding: my r1 formula `⟨V⟩_G = A Σ_x Σ_{y,z} B_x(y,z) C_uv(y,z)` is **false**. Reason: it is **linear in the covariance** — one propagator — whereas `⟨V⟩_G = A Σ_x ⟨W(x)²⟩_G` is the expectation of a **quartic** field monomial (two `u`, two `v` legs) and must therefore be **quadratic** in propagators. That is structurally impossible, independent of any convention. The correct Wick computation with `C_uv = 0` has exactly one nonzero pairing of `u(y)v(z)u(y')v(z')`, namely `(u(y)u(y'))(v(z)v(z'))`, giving `Σ B(y,z)B(y',z') C_u(y,y')C_v(z,z') = tr(C_u B C_v Bᵀ) = tr(C_u K_x)`. Worse, my own r1 numerical evidence contradicted it: I measured "the extra class that does not cancel" as `D_B = −7.819316639970e+02` and found `A·(Σ_x tr(C_u K_x))·⟨O⟩_G` equal to it at rel err **0.0** — but `⟨V⟩_G = A Σ_x tr(C_u K_x)`, so that measurement **was** `⟨V⟩_G⟨O⟩_G`, precisely the product the subtraction removes. The class is not retained by the subtraction; it is removed by it. Required action: none on the manuscript (nothing from r1 was merged — appH is still at the PRE pin); `review-r1.md`'s Finding 1 and its corrected snippet are void and must not be cited or re-integrated by any later round.

**Finding 2 (minor, non-blocking).** Location: `payload_src_r2.tex` L17. Finding: "which is not zero" is stated flatly, while the proposal's own claims table scopes the same fact as "established as a statement about the closed form; **unresolved** whether it vanishes for the physical `C_u`, `B_x`". Reason: the payload never states nondegeneracy of `B_x` or positivity of the covariances. My probes (3000 PD draws strictly positive, rank-1 degenerate kernels, 4000 draws, no exact zero) show this is a precision nit rather than a false claim, and the proposal text is correctly scoped. Required action: optional one-clause tightening to "which does not vanish identically", which is exactly accurate under the stated hypotheses. Not blocking; the integrator may integrate as-is.

**Finding 3 (minor, non-blocking).** Location: `payload_src_r2.tex` L18. Finding: "a product of exactly two propagators of \(u\)" — each displayed term actually contains **three** `C_u` factors (`C_u f_i`, `C_u f_j`, `C_u(f_k,f_l)`). Reason: imprecise gloss on a correct load-bearing claim ("no irreducible four-leg term", engine-verified). Required action: optional rewording, e.g. "every surviving term carries a \(u\) propagator at each external leg and at the residual \(u\) pair". Not blocking. Note in fairness that I co-authored this phrasing in my own r1 corrected snippet, so this is my error too, not a new one.

No blocking or major findings remain.

## Scope of what is established

**Derived (established identities, exact under the stated hypotheses):** the class decomposition `⟨VO⟩_G = D_c + ⟨V⟩_G⟨O⟩_G`; the closed form `⟨V⟩_G = A Σ_x tr(C_u K_x)`; the six-two-subset form of the connected class and the failure of the three-partition reading; the mixed-channel four-term display and `⟨O⟩_G = C_u(f_1,f_2)C_v(g_1,g_2)`. All verified by two independent enumerations and by the researcher's pack at default and off-default parameters.

**Conditional:** the closed forms require `C_uv = 0` (component diagonality). This is not an assumption the package introduces — it is supported by `S_2` at appH L3157, which is component-diagonal — but the payload's identities are statements about that setting, and my teeth confirm they break once `C_uv ≠ 0` while the decomposition itself survives.

**Not claimed and correctly disclaimed:** any sign, any positivity, any strict time-zero restriction, any connection-exchange identity, any closure. The scope sentences at L31-32 disclaim all five, and my grep found no overclaim anywhere in the payload.

**Still OPEN.** Problem A remains `Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL.` This package is a bounded Wick-algebra reduction at the constant block, first order, two scalar components. It does not derive Assumption~\ref{ass:dictionary} or any other Ch.17 critical-path step, so no status, priority or completion label is engaged, and none is proposed.

**Avenues that could still favour the derivation** (ranked, per the 2026-10-15 directive, none originated by me): (1) removing the `C_uv = 0` hypothesis, since my teeth show the closed forms are the fragile part of the package while the decomposition is robust — this is the hypothesis a within-core route could most plausibly relax; (2) lifting the constant-block restriction, which the package explicitly does not claim; (3) going beyond first order in the coupling. I name these only as scoping observations on what is and is not established here.

## Recommended disposition

**Integrate as-is.** The two minor notes are optional wording polish; neither blocks integration and neither requires new physics.

**Integrator instructions.**
1. Re-confirm the PRE pin immediately before splicing: `chapters/appH-microscopic-proofs.tex` must be `de01b9aa30a04c9910d97ea5278af3b7749d3a50` / 1784406 B / 10681 CRLF. If it has moved, re-anchor rather than splice.
2. Splice `payload_src_r2.tex` **before the unique two-line anchor** (its paragraph plus `\paragraph{Missing step.}`) at the current PRE L3405, via `payload_kit.splice_before`. Do **not** use the single-line `\paragraph{Missing step.}` form — it occurs 8 times.
3. Expected POST after splice: `bffa15351cd70cd655228fd6c3235da0253a1972` / 1788675 B. If POST differs, stop and report.
4. Re-run the out-of-repo compile certificate on the spliced file and confirm 0 Overfull \hbox above 2pt versus the recorded baseline.
5. Confirm the 17 Status/Priority/Completion lines are byte-identical and that no new `\label` appears.
6. Preserve CRLF; UTF-8 without BOM.

**Ledger wording for item 226** (the r1 wording must **not** be carried forward):

> Item 226 (315 r2, gatekeeper ACCEPT 2026-12-28): first-order four-leg Wick algebra at the constant block. Established: the class decomposition ⟨VO⟩_G = D_c + ⟨V⟩_G⟨O⟩_G; the closed form ⟨V⟩_G = A Σ_x tr(C_u K_x), K_x = B_x C_v B_xᵀ; the connected class as a sum over the six two-subsets {i,j}|{k,l}; and the mixed-channel four-term display. The disconnected class is ⟨V⟩_G⟨O⟩_G and is removed by the second term of D_c, not retained by it — round-1 Finding 1 (⟨V⟩_G = 0) was wrong and is retracted. Conditional on C_uv = 0 (component diagonality, supported by S_2 at appH L3157); the closed forms fail once C_uv ≠ 0 while the decomposition survives. No sign, positivity, strict time-zero, connection-exchange or closure claim is made. Problem A remains OPEN, CRITICAL PATH, PROGRAMME CONDITIONAL.

**What I could not do, stated plainly.** No full scan (digest STALE; head `3032a42` vs HEAD `ab065f8`; `dirty-chapters: yes`) — mitigated by direct reads of every affected passage plus a tree-wide contradiction grep, but I am not claiming a full scan. `scripts/build_check.py` not run (it writes to the repo); replaced by my own out-of-repo certificate. `scripts/citecheck.py` not run (no `.bib` touched, 0 `\cite` in the payload). No literature consulted, since the payload cites nothing. I have no Write tool, so I could not save a `review-journal-r2.md`; the scratch scripts I did create live at `proposals/315-a-tree-four-leg-reflected-form/gk/` (`gkclean.py`, `check_u.py`, `check_mixed.py`, `teeth.py`, `gk_cert.py`, `my-spliced.tex`) and are re-runnable. The repository was left unmodified: appH re-hashes to `de01b9aa…`/1784406 B and `git status` shows no manuscript change.

One correction to a premise in my task list: the round-2 contribution over round 1 is a *correction of a review error*, not a new derivation. That is why MILESTONE is `none` and why I flag `PRIOR-CLAIM-ERROR` — not as a milestone trigger (nothing was merged) but so the orchestrator knows that `review-r1.md` Finding 1 and its corrected snippet are void artifacts in the repository and must not be picked up by a later round.