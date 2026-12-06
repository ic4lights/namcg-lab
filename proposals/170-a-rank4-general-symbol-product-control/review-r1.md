VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: none | PROGRESS: first | OPEN: 0/0

## Verdict
The math holds. I re-derived the all-order Hilbert–Schmidt remainder bound, the frame identities, the model-window rescaling, the commutator constant and the C8 Weyl-pair argument, and checked them on separate code. The reproduction pack, splice and compile certificate all reproduce. Three small wording fixes are still required: one Fourier-convention gap, one undefined term, and one sentence that overstates what the bound shows.

## Source reading
I used the digest plus targeted reads; no full scan was done. `make_digest --check` printed `DIGEST CURRENT`, with `dirty-chapters: no` and HEAD `cdfaecd`. Because a CURRENT digest is weak evidence on this tree, I re-hashed the working-tree file `chapters/appH-microscopic-proofs.tex` myself: sha1 `8aae9bd8a8320d2906c250e60242f121a6db621a`, 1,049,262 B, matching the PRE pin.

Read in full:
- appH L10–31 (ledger label and K_0 lemma head);
- appH L138–218: the L140 selection paragraph, chart-blindness, scalarity, stationary point L146–162, Weyl pairs L164–174, trace L176–188, local constant-Θ form L190–208, per-order vanishing L210–218;
- appH L640–851: products remainder, frozen model, coordinate-window values, Missing step;
- ch17 L372–392;
- item 169 `review-r3.md` in full, and the parts of `proposal-r3.md` this package relies on;
- precedent closers at appH L2606–2702.

A full scan is not due. The cadence scan was discharged at ordinal 93 (next due 98), and the payload is a new conditional paragraph that changes no definition, assumption, scope or status passage. Its closing sentence only restates existing labels. No file was unreadable.

## Claim under review
**The claim.** For f, g in C_c^∞(Ω) on the rank-4 chart, and every N ≥ 1:
- ‖Q(f)Q(g) − Σ_{n<N} Q(B_n)‖_HS ≤ 2^{−N} Σ_{|β|=N} (1/β!) ‖∂^β f‖_A ‖Q(∂^{β'} g)‖_HS, and the same with the factors exchanged.
- The chart partials are explicit D_k combinations, and a Wiener-type bound holds.
- On model windows the bound becomes K_N ε^N ‖Q(g)‖_HS, with ε = ℓr_*/(st) = (4𝒩)^{−1/2}.
- The commutator error is O(ε³), with constant 1/4.
- The bounds carry over to every Weyl pair through translated symbols.
- C8: on the degree-≤2 class every Weyl pair gives the same commutator symbol {f,g}+C_3. The pair dependence sits in a symmetric shift of order ℓ³ and degree ≤ 1, which matches L172/L174.

**Original target.** Problem A, Missing step (appH L844–851), together with the ch17 L390–392 requirement of "error at each order in Θ". The sub-target is C10 of item 169, with C8 bundled.

Problem ledger (appH L16–17), verbatim: "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL." ch17 L378 agrees: "OPEN; CRITICAL PATH for the matrix-derived label." No discrepancy.

## Checks performed
**Reproduction pack.** Every re-run matches its expected invariant:
- `payload_kit selftest`: `SELFTEST PASS (23 positive controls)`.
- `frame170.py`: `PASS=15 FAIL=0 TEETH_FIRED=3`.
- `c8pair170.py`: `PASS=5 FAIL=0 TEETH_FIRED=2`, including `Delta(x0,x0**2)=alpha*ell**3/2` and 96 C5 pairs.
- `remainder170.py`: `PASS=39 FAIL=0 TEETH_FIRED=2`, worst ratio 0.3975, slopes 0.999/1.994/2.998, Wiener ratio 0.7280. The output is byte-identical to the saved `.out` apart from wall time.
- `make170.py` re-run is deterministic: INS `3b337a6b…` (6568 B, 48 CRLF), POST `38a63345…` (1,055,830 B).

**Analytic re-derivation, done by hand. These steps are what the verdict rests on; the scripts below are checks.**
- Plane-wave phase: the bidifferential operator gives −iσ/2 with σ = a_ζ·b_p − a_p·b_ζ. The bracket comes out as [ζ,p] = i, which is correct.
- Twisted convolution: (2π)^{−4} ∫ F̂(ξ−b) Ĝ(b) e^{−iσ(ξ,b)/2} db.
- Taylor remainder: |e^{iφ} − Σ_{n<N}(iφ)^n/n!| ≤ |φ|^N/N!.
- Multinomial step: |σ|^N ≤ Σ (N!/β!) |a^β||b^{β'}|. The β' swap (∂_ζ^{β_p} ∂_p^{β_ζ}) is correct.
- Young (L¹∗L²) and Plancherel factor (2π)²; HS identity ‖W(H)‖_HS = (2π)^{−1}‖H‖_2. This matches appH L180, because ρ d⁴x = d⁴y.
- ‖W(H)‖_op ≤ ‖H‖_A.
- Wiener constant: (2π)^{−4} · (π/(λμ)) · (2π)³ = 1/(2λμ).
- Commutator: the kernel is −2i sin(σ/2), the remainder is ≤ |σ|³/24, and the multinomial factor 3! gives the constant 1/4 = 2·2^{−3}.
- Model window: ‖·‖_A is affine-invariant, and ‖·‖_2 picks up |det T|^{−1/2} on both sides. The derivative factors give T^β T^{β'} = ε^N for every β. So K_N = 2^{−N} Σ (1/β!) ‖∂^βΦ‖_A ‖∂^{β'}Ψ‖_2 / ‖Ψ‖_2, which agrees with the payload's verbal definition and does not depend on y_*.
- Support: s < r_* keeps ζ ≠ 0, so f, g lie in C_c^∞(Ω).
- Trace weight: (2π)^{−2} π(s/ℓ)² π(t/r_*)² = s²t²/(4ℓ²r_*²), which equals L206; ε = (4𝒩)^{−1/2}.
- The proof is written for R⁴ with 4-component multi-indices, so it is dimension-independent and not a 1-dof argument.

**C8 argument checked logically.** Q_{α,n}(f) = Q(f) and Q_{α,n}(g) = Q(g) by L170, since both are in the class. Then [Q_{α,n}f, Q_{α,n}g] = iQ({f,g}+C_3). Because {f,g}+C_3 has (x_0,x_1)-degree ≤ 2 (Θ is independent of x_0, x_1, and C_3 depends only on x_2, x_3), this equals iQ_{α,n}({f,g}+C_3). Injectivity of Q_{α,n} then fixes the commutator symbol. The inference correctly runs through {f,g}+C_3 lying in the L170 class, as item 169's review required.

For C5: Q_{α,n}(f ∗_{αn} g) = Q(f∗g), combined with L172, gives the shift +(1/12)ℓ³ Re[…](f∗g) on degree-≤3 products. That is a genuine cross-check against L172.

**My own scripts (separate code paths), in `C:\Users\redgi\Projects\namcg-lab@gpu\scratch\gk170\`:**
- `gk_frame.py`: inverts the 4×4 Hamiltonian-field matrix symbolically. All four ∂_{y_a} coefficient sets match the printed c, c′ frame, and c + ic′ = (x_0 − ix_1)(x_2 + ix_3)² holds. Its sign-flip tooth fires, and i[p_j, F] = ∂_{ζ_j}F holds for a non-polynomial F.
- `gk_rem2dof.py`: a genuine 2-dof test (the pack only tests 1 dof). It uses separable off-default profiles (shifted and modulated Gaussians, Hermite, sine), computes the product by direct twisted convolution and the M_n by spectral derivatives, and evaluates the remainder norm through Gram products. Over 16 cases (ε from 0.20 to 0.48, N = 1..4) the worst ratio is 0.1135, and 0.0906 for the exchanged form. The results are stable under grid refinement, and the "constant/20" tooth fires.
- `gk_c8.py`: my own chart Moyal product, exact pushforward through the inverse chart with a polynomial-division check, and my own translations. It reproduces C1–C5 on all 196 pairs: 24 ordered pairs have nonzero C_3, 45 pairs have a nonzero shift, and all 96 C5 pairs match L172. It reproduces C_3(x_0², x_0x_2) = (3/2)ℓ³x_2 and the shift αℓ³/2, and the no-back-translation tooth fires.
- `gk_splice.py`: the anchor occurs exactly once in PRE. My own `replace(anchor, INS+anchor)` reproduces POST `38a63345…` byte for byte; the delta equals the payload size and the blank-line join is correct. The payload is pure ASCII CRLF with no BOM and no control bytes. All 459 backslashes and 38 command names survive, and it contains no `\label`, `\ref` or `\cite`. The payload equals the proposal's LaTeX block plus one trailing blank line.

**Compile certificate**, re-run out of repo: `CERT PASS`. The four passes return rc 0, there are 0 undefined or multiply-defined references, `Overfull hbox: total 0, > 2.0pt 0`, 497 pages, both probes are found, and the diff-check control fires. No right-margin breach.

**Other checks.**
- No status label is changed.
- No process language.
- The cross-references ("the paragraph on the matrix trace", "on per-order vanishing", "on the products remainder", "on Weyl pairs", "on the rank-4 stationary point") all resolve to real paragraphs.
- Literature: none is cited, so `citecheck` does not apply. The lemma is the standard flat Weyl-calculus twisted-convolution estimate; the payload claims no novelty for it, and the SME leads are not independently verified (and not used).

**Not verified.** I did not test the commutator bound numerically; it is verified analytically only. I did not check C9.

## Findings
1. **Severity: minor (required).** Location: payload sentence defining ‖h‖_A. The (2π)^{−4} factor, the claim that ‖h‖_A bounds sup|h| and the operator norm, and the Wiener constant 1/(2λμ) are all correct only for the transform ∫H e^{−ia·y} d⁴y. The text never states that convention, yet it says "the constants are explicit at every order". **Action:** state the transform explicitly (corrected snippet below).

2. **Severity: minor (required).** Location: "The derivatives are those of the invariant fields" and "norms of invariant-field derivatives alone". "Invariant fields" is not a term the manuscript defines for D_k. The D_k are the Hamiltonian (coadjoint) fields of the x_k, not left- or right-invariant fields, so the word is inaccurate. **Action:** say "the fields D_k" (corrected snippet below).

3. **Severity: minor (required).** Location: "the error of the truncation at order N falls as the N-th power of the inverse square root of the number of states in the window". What is proved is an upper bound. The actual error can fall faster, for example when the order-N term vanishes. **Action:** write "the bound on the error … falls as …".

4. **Severity: minor (optional; no action needed for acceptance).**
   - The letter T (diag matrix) clashes with T(v) = y_* + v in the products-remainder paragraph (L649), and the truncation order N sits next to N_k (L645). Consider renaming.
   - Consider displaying K_N explicitly as 2^{−N} Σ_{|β|=N} (1/β!) ‖∂^βΦ‖_A ‖∂^{β'}Ψ‖_{L²} / ‖Ψ‖_{L²}.
   - The degree-≤2 identity Q(f)Q(g) = Q(Σ B_n) holds on the Schwartz space; saying so would be clearer.
   - The closing sentence drops "for the matrix-derived label" after CRITICAL PATH. Integrated precedent at appH L2647, L2676 and L2702 uses the same form, so this is not blocking.

No blocking or major findings. No earlier findings exist (round 1).

## Scope of what is established
**Proved (exact, matrix-derived chain, no new inputs):**
- The all-order HS truncation-remainder bound for the chart products of the pair (ζ,p), for f, g ∈ C_c^∞(Ω), with explicit constants and no smallness of ℓ.
- The first-order frame transcription of ∂_ζ and ∂_p into the fields D_k, and the operator-commutator forms.
- The Wiener bound.
- The uniform model-window form K_N ε^N, with ε = (4𝒩)^{−1/2}.
- The commutator error at third order with constant 1/4.
- Weyl-pair covariance through translated symbols.
- C8: positively resolved. On the degree-≤2 class the commutator symbol {f,g}+C_3 is the same for every Weyl pair, and the pair ambiguity recorded at L172–174 lies entirely in a symmetric shift of order ℓ³ and degree ≤ 1. The identities are exact on that class only.

**Classification.** A DERIVED sub-lemma within a PROGRAMME CONDITIONAL problem. It is the chart-product half of the ch17 "error at each order in Θ" requirement, on this background and for this Weyl pair.

**Not established:**
- the chart-vs-frozen comparison for general symbols (C11);
- C9;
- higher-order D-transcription constants on coordinate windows;
- the continuum limit;
- any selection of (α,n), the ordering datum or κ;
- fluctuations about the background;
- identification with H_D or U_ent.

Problem A stays OPEN / CRITICAL PATH for the matrix-derived label / PROGRAMME CONDITIONAL. This is not a milestone and not a breakthrough. Spacetime remains emergent.

**Next avenues, ranked (pointers, not originated here):**
1. C11. The telescoping identity at L662–666 involves a flat-chart Moyal product of Schwartz functions, so this lemma's hypotheses apply there directly.
2. Explicit higher-order D-transcription constants.
3. C9.
4. The continuum limit (no routable edge yet).
5. Selection of (α,n), the ordering and κ.

## Recommended disposition
Revise, then integrate. Apply the three wording replacements below, regenerate the payload, splice and certificate (expect new INS/POST hashes), and resubmit. No change to the mathematics is needed. The orchestrator should update the reports-side C8 record from "open" to "resolved positively (commutator symbol pair-invariant; ambiguity symmetric, order ℓ³, degree ≤ 1)".

## Corrected snippet
No new physics and no extra assumptions. Make exact replacements in `payload_src_r1.tex`:

1. `let \(\|h\|_A\) be \((2\pi)^{-4}\) times the \(L^1\) norm of the Fourier transform of \(h\circ x\),`
   →
   `let \(\|h\|_A\) be \((2\pi)^{-4}\) times the \(L^1\) norm of the Fourier transform \(a\mapsto\int h(x(y))\,\mathrm e^{-\mathrm ia\cdot y}\,\mathrm d^4y\) of \(h\circ x\),`
2. `The derivatives are those of the invariant fields:` → `The derivatives are combinations of the fields \(D_k\):`
   and
   `Hilbert--Schmidt norms of invariant-field derivatives alone.` → `Hilbert--Schmidt norms of derivatives along the fields \(D_k\) alone.`
3. `the error of the truncation at order \(N\) falls as` → `the bound on the error of the truncation at order \(N\) falls as`

Verification scripts and journal: `C:\Users\redgi\Projects\namcg-lab@gpu\scratch\gk170\JOURNAL.md`, `C:\Users\redgi\Projects\namcg-lab@gpu\scratch\gk170\gk_frame.py`, `C:\Users\redgi\Projects\namcg-lab@gpu\scratch\gk170\gk_rem2dof.py` (run with arguments `112 0.2`), `C:\Users\redgi\Projects\namcg-lab@gpu\scratch\gk170\gk_c8.py`, `C:\Users\redgi\Projects\namcg-lab@gpu\scratch\gk170\gk_splice.py`. Running `make170.py` regenerated the payload and spliced file in the proposal folder with identical hashes. Outside `scratch/gk170/` and the out-of-repo certificate directory, nothing else was written.
