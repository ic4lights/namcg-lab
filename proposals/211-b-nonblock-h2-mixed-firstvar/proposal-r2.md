# Proposal 211-b-nonblock-h2-mixed-firstvar, round 2

## Changes from r1

The review (review-r1.md) gave ACCEPT WITH REQUIRED REVISIONS with one required finding and two optional ones. All three are applied. Nothing else in the payload changed: the physics, the formulas, the anchor, the placement, the closer and the labels are as in r1. The exact r1 -> r2 diff is `payload_r1_r2.diff`, produced by `edit211_r2.py`, a byte-level edit that writes TeX with `@` for the backslash and converts via `bytes([92])`.

| Finding | Severity | Edit | Where verified |
|---|---|---|---|
| 1. The fixed-area witness was ambiguous ("the terms that restore δρ=0") | minor, required | Applied the review's Corrected snippet verbatim: "by adding to `\(\varpi_2\)` the term that vanishes at `\(x^1=0\)` and restores `\(\delta\rho=0\)` has" | `verify211_r2.py` V9; `make211_r2.py` guard (old wording absent, with a CTRL) and content pin `x1-vanishing-term` |
| 2. A new 0.22 pt overfull box (below threshold) | informational, optional | The weighted-datum display is split into a two-line `aligned`, with the break before the `-N_tot (d_4 ∂_3b - d_3 ∂_4b)/(2F(0)^2)` term. The terms are unchanged. | `cert211_r2.py`: Overfull total 0 (r1: 1 at 0.220 pt); the item-210 baseline of 0 is restored |
| 3. curl d = Δ_⊥δω₃₄ on Σ | minor, optional | Added three sentences after "The middle term integrates to ...": closedness component (i,3,4) gives ∂_iδω₃₄ = ∂₃δω_{i4} - ∂₄δω_{i3}, so ∂₃d₄ - ∂₄d₃ = Δ_⊥δω₃₄ on Σ. The second integral in the integrated display therefore equals -∫_Σ b Δ_⊥δω₃₄, a transverse second derivative of δω₃₄, whereas δa records only the value of δω₃₄ on Σ. | `verify211_r2.py` V10, including a non-closed CTRL; content pins `curl-d` and `curl-d-integral`; cert probe |

**Finding 1, uniqueness check (hand).**
- The base one-form is ϖ = ½r²(1+x³)dx⁴. It gives δω₃₄ = ∂₃ϖ₄ = ½r², which vanishes on Σ, so δa = 0 on Σ. It also gives δω₁₂ = 0, δω₁₄ = x¹(1+x³) and δω₂₄ = x²(1+x³).
- Adding h to ϖ₂ changes only δω₁₂ = ∂₁h and δω₂γ = -∂_γh.
- δρ = 0 reads bδω₁₂ + Fδω₃₄ = 0, which here is b∂₁h = -½Fr².
- This fixes ∂₁h. The general solution is h + g(x²,x³,x⁴). Requiring the term to vanish on {x¹=0} forces g = 0, so the term is unique: h = -(2b)⁻¹∫₀^{x¹} F(s²+(x²)²)(s²+(x²)²) ds, the review's formula.
- h = O(x¹), so ∂₂∂_γh = 0 on Σ. Hence d₃ = ∂₂δω₂₃ = -∂₂∂₃h = 0 and d₄ = ∂₁δω₁₄ + ∂₂δω₂₄ = 2(1+x³) on Σ.
- At the origin, δa = 0 and tang = 0, so D[E_s] = -(d₄∂₃b)/(2F(0)²) = -∂₃b/F(0)².
- The alternative g = c x²x⁴ shifts δω₂₄ by -c x², hence d₄ by -c. This gives D[E_s] = -∂₃b/F(0)² + c∂₃b/(2F(0)²), which is 0 at c = 2. This is exactly the review's counterexample.

**`verify211.py`'s `fixed_volume` is exactly this term.** It adds x¹·(polynomial of degree ≤ 2) to ϖ₂, so the term vanishes at x¹=0. It solves δρ = 0 through x-degree 2, and `sp.solve` returns a unique solution. V9 checks, on all four backgrounds and in both background sets, that the added polynomial equals the x-degree ≤ 3 Taylor part of h, and that h solves b∂₁h = -½Fr² exactly with h|_{x¹=0} = 0. Degree 3 in ϖ is all that the origin data use.

**Finding 3, check (hand).** dδω = 0 in components (i,3,4) gives ∂_iδω₃₄ - ∂₃δω_{i4} + ∂₄δω_{i3} = 0. Apply ∂_i, sum over i = 1,2 and evaluate on Σ, where d_γ = Σ_i∂_iδω_{iγ}: this gives ∂₃d₄ - ∂₄d₃ = Δ_⊥δω₃₄. Substituting into the already-recorded identity ∫(d₄∂₃b - d₃∂₄b) = -∫ b(∂₃d₄ - ∂₄d₃) gives -∫ b Δ_⊥δω₃₄. The sentence refers to the second integral of the display, not to the d-term of the scalar channel with its coefficient -1/(2F(0)²), so no factor is asserted. F(0) is constant on Σ (F is radial), so the integrated d-term of D[E_s] is +(2F(0)²)⁻¹∫ bΔ_⊥δω₃₄; this is not stated in the text. Witness: curl d = Δ_⊥δω₃₄ = 2 for both c = 0 and c = 2 (V10), so the identity is insensitive to the Finding-1 ambiguity.

**Finding 2, check.** The r1 certificate reported one box at 0.220 pt. The r2 certificate reports 0 boxes, and the log scan added in `cert211_r2.py` lists none in the payload lines. The kit's `double-backslash-cmd` guard does not fire on the `\\` line break, because a CRLF follows it, not a letter.

## Result

Unchanged from r1 except for the two textual sharpenings above. On the radial block backgrounds of items 165 and 207 (Poisson limit, Gaussian order, one loop, α = 1, Euclidean section, Θ¹² = 1/F(r²), Θ³⁴ = 1/b(x³,x⁴), Σ = {x¹=x²=0}), along the exact Poisson family ω_t = ω̄ + t dϖ:

1. **κ_X channel.** D[X] = -D[tr BB] = 2∂ln b·∂(δa/b²) for every first-order δω. This depends on the direction only through δa.
2. **Scalar channel.** For closed δω with δρ = 0: D[E_s] = -4F′F⁻³δa + ¼∂ln b·∂(δa/b²) - (d₄∂₃b - d₃∂₄b)/(2F(0)²).
3. **Mixed components.** A nonconstant δa/b² needs mixed components. A rotation-invariant witness has D[X] = 4∂₃b/b.
4. **Weighted datum.** The tangential coefficient is (N_tot - 8κ_X)/4 = (N_s - 6)/4 at n_D = 0. κ_X enters the first-order datum.
5. **Integrated forms.**
   - The integrated κ_X datum is -κ_X∫R_Σδa.
   - The d-term integral is -∫ b curl d = -∫ bΔ_⊥δω₃₄ (new in r2): a transverse second derivative of δω₃₄, which δa does not determine.
   - The fixed-area witness, built with the unique x¹-vanishing term (corrected in r2), has δa = 0 and D[X] = 0 but D[E_s] = -∂₃b/F(0)².
6. **Constant b.** The 165/207 proportionality extends to every closed fixed-volume direction.

This is positive, derivation-grade conditional Σ-data. Nothing closes Problem B, and the item-207 class is neither widened nor contradicted.

## Target and status

As in r1, re-read live (appH sha1 b866cbb4…, re-hashed this round).
- Problem B `sec:status-B`. Label, verbatim: "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. The first-law identity is established, but the stationarity condition for the tensor block is not derived."
- Missing step: δS_D = 0 for fixed-volume tensor-block variations from the microscopic dynamics, with the area term and its relation to the emergent metric.
- ch17: B is fifth in the critical-path order. A derivation of B that invokes Assumption dictionary is DERIVED only after Problem A.
- The critical-path set, re-derived from ch17 and the ledger, is A, B, C, D1, E, F, G-derived and N. No discrepancy.
- Classification: PROGRAMME-CONDITIONAL.

## Source reading

Digest + targeted reads, as in r1 (see proposal-r1.md); no full scan is required.
- This round re-hashed PRE (b866cbb4acd54416dc0033e81e6f5e2d98f4e978, 1,267,609 B).
- I re-read review-r1.md in full, payload_src_r1.tex, the r1 generator, pin test and certificate scripts, and the `payload_kit` guard and certificate code (escape guards, `compile_cert`).
- No new manuscript passage is relied on. The new sentence uses only closedness of δω and the d_γ and Σ notation defined in the payload itself.
- Unreadable files: none.

## Research and reasoning

The derivations of C1–C6 are as in proposal-r1.md, and the review re-derived them by hand. The two new statements in r2 are proved in "Changes from r1" above: the uniqueness of the x¹-vanishing term with its witness value, and curl d = Δ_⊥δω₃₄ on Σ.

The reading of Finding 3 is that the part of the scalar channel not fixed by δa is, after integration, a transverse second derivative of δω₃₄ at Σ weighted by b. Any cancellation mechanism for it, such as edge, extrinsic or holonomy terms (open avenue 1), must therefore involve the second normal jet of the area-type density. This is recorded only as a reading, and the text claims nothing about cancellation.

## Claim classification

| # | Claim | Class |
|---|---|---|
| C1 | (X) formula, every first-order δω | established, conditional on the item-165 class (unchanged) |
| C2 | (E) formula, closed fixed-volume δω | established, conditional (unchanged) |
| C3 | mixed components needed; witness D[X] = 4∂₃b/b | established (unchanged) |
| C4 | (N_s - 6)/4 coefficient at n_D = 0 | established algebra of the recorded split (unchanged) |
| C5 | integrated forms; fixed-area witness for the unique x¹-vanishing term, D[E_s] = -∂₃b/F(0)² | established (witness definition corrected in r2) |
| C5′ | ∂₃d₄ - ∂₄d₃ = Δ_⊥δω₃₄ on Σ for closed δω; integrated d-term = -∫ bΔ_⊥δω₃₄ | established (new in r2; exact identity; V10) |
| C6 | constant b extension | established, conditional (unchanged) |
| C7 | rotation invariance | established (unchanged) |
| - | entropy reading along P-breaking directions; stationarity; area term | NOT claimed; unresolved |

## Proposed changes

**File** `chapters/appH-microscopic-proofs.tex`. The change is insert-only, as in r1.
- **Anchor.** The unique two-line anchor at PRE L2707: `\paragraph{Nearest published statements and the reduced-action charge mechanism (conditional; not closure).}` followed by CRLF and `The nearest published analogues compute entanglement`. It occurs once (the heading alone also occurs once) and directly follows the item-207 paragraph and its CRLF blank line.
- **Kept text.** Nothing is replaced.
- **Closer.** The B closer count goes from 11 to 12. PROGRAMME CONDITIONAL appears only inside the closer.
- **No status changes.** 0 `Status:` and 0 CRITICAL tokens.
- **Labels and citations.** The payload references only `ass:dictionary`, `ass:emergent-op` and `ass:EE`, all defined. It adds no `\label` and no `\cite`.

```latex
\paragraph{Mixed-component directions with \(\delta\rho=0\) about radial block backgrounds and the weight \(\kappa_X\) (conditional; not closure).}
Keep the Poisson limit, the Gaussian order, one loop, \(\alpha=1\), the Euclidean section, the radial block background \(\Theta^{12}=1/F(r^2)\), \(\Theta^{34}=1/b(x^3,x^4)\) with \(\Sigma=\{x^1=x^2=0\}\), and the notation \(\mathsf D\) of the preceding paragraph, but vary along \(\omega_t=\bar\omega+t\,\mathrm d\varpi\) with \(\varpi\) a smooth one-form, as in the paragraph on rotation-covariant directions with \(\delta\rho=0\). Then \(\Theta_t\) is a Poisson bivector for every \(t\), and no block-diagonal path is used. To first order \(\delta\rho=0\) if and only if \(b\,\delta\omega_{12}+F\,\delta\omega_{34}=0\), and the area density changes by \(\delta a=-2b\,\delta\omega_{34}\) on \(\Sigma\). Write \(d_\gamma=\sum_{i=1,2}\partial_i\delta\omega_{i\gamma}\) on \(\Sigma\), for \(\gamma=3,4\), and sum repeated indices \(\gamma\) with the flat metric \(\delta\).

\emph{The channel weighted by \(\kappa_X\).} At \(\Sigma\) the only nonzero first derivatives of \(\bar\Theta\) are \(\partial_\gamma\bar\Theta^{34}\), since \(F\) is radial, and \(\delta\Theta^{34}=b^{-2}\delta\omega_{34}\). Hence \(\sqrt{G_\Sigma}\,X=2\,\partial_\gamma\ln b\,\partial_\gamma\ln b\) on the background, and for every first-order variation \(\delta\omega\), closed or not and with or without \(\delta\rho=0\),
\[
  \mathsf D[X]=-\mathsf D[\operatorname{tr}(B_\sigma B^\sigma)]=2\,\partial_\gamma\ln b\;\partial_\gamma\bigl(\delta a/b^2\bigr).
\]
This datum is a function of \(\delta a\) alone. It vanishes on the paths of the two preceding paragraphs, where \(\delta a/b^2=-2Q(0)\) is constant on \(\Sigma\). With \(\delta\rho=0\), on \(\Sigma\) one has \(\delta\omega_{12}=F(0)\,\delta a/(2b^2)\), and closedness gives
\[
  \partial_\gamma\delta\omega_{12}=\partial_2\delta\omega_{1\gamma}-\partial_1\delta\omega_{2\gamma}.
\]
A nonconstant \(\delta a/b^2\) along \(\Sigma\) therefore needs mixed components. An example is
\[
  \varpi=A\,(x^1\mathrm dx^2-x^2\mathrm dx^1)+B_4\,\mathrm dx^4,\qquad
  A=\frac{x^3}{2r^2}\int_0^{r^2}\!F(s)\,\mathrm ds,\qquad \partial_3B_4=-b\,x^3 .
\]
For this direction \(\delta\rho=0\) holds exactly, \(\delta\omega_{i\gamma}\neq0\), \(d_\gamma=0\), and \(\mathsf D[X]=4\,\partial_3b/b\) on \(\Sigma\).

\emph{The scalar channel.} For closed \(\delta\omega\) with \(\delta\rho=0\),
\[
  \mathsf D[E_s]=-4F'(0)F(0)^{-3}\,\delta a+\tfrac14\,\partial_\gamma\ln b\;\partial_\gamma\bigl(\delta a/b^2\bigr)-\frac{d_4\,\partial_3b-d_3\,\partial_4b}{2F(0)^2}.
\]
The data \(d_\gamma\) are not fixed by \(\delta a\). The direction obtained from \(\varpi=\tfrac12r^2(1+x^3)\,\mathrm dx^4\) by adding to \(\varpi_2\) the term that vanishes at \(x^1=0\) and restores \(\delta\rho=0\) has \(\delta a=0\) on \(\Sigma\) and \(\mathsf D[X]=0\), but \(\mathsf D[E_s]=-\partial_3b/F(0)^2\) at the origin. For constant \(b\) both extra terms vanish. The proportionality \(\mathsf D[E_s]=-4F'(0)F(0)^{-3}\delta a\) of the preceding paragraph then holds for every closed direction with \(\delta\rho=0\), and \(\mathsf D[X]=0\).

\emph{Weighted datum.} With the split of the weighted sum recorded in the preceding paragraph,
\[
  \begin{aligned}
  \mathsf D\Bigl[\sum_iw_i\operatorname{tr}E_i\Bigr]={}&-4N_{\mathrm{tot}}\frac{F'(0)}{F(0)^3}\,\delta a+\frac{N_{\mathrm{tot}}-8\kappa_X}{4}\,\partial_\gamma\ln b\;\partial_\gamma\bigl(\delta a/b^2\bigr)\\
  &-N_{\mathrm{tot}}\,\frac{d_4\,\partial_3b-d_3\,\partial_4b}{2F(0)^2},
  \end{aligned}
\]
so \(\kappa_X\) enters the first-order datum along these directions, unlike along the path of the preceding paragraph. Since \(N_{\mathrm{tot}}-8\kappa_X=N_s-6\), the coefficient of the middle term at \(n_D=0\) is \((N_s-6)/4\), which vanishes only at \(N_s=6\). For \(\delta a\) and \(d_\gamma\) with compact support in \(\Sigma\), let \(R_\Sigma=-2b^{-2}\partial_\gamma\partial_\gamma\ln b\) be the scalar curvature of the induced metric \(b^2\delta\). Then
\[
  \int_\Sigma\mathsf D[X]\,\mathrm d^2x=\int_\Sigma R_\Sigma\,\delta a\,\mathrm d^2x,\qquad
  \int_\Sigma\bigl(d_4\,\partial_3b-d_3\,\partial_4b\bigr)\,\mathrm d^2x=-\int_\Sigma b\,\bigl(\partial_3d_4-\partial_4d_3\bigr)\,\mathrm d^2x .
\]
So the integrated datum of the channel weighted by \(\kappa_X\) is \(-\kappa_X\int_\Sigma R_\Sigma\,\delta a\,\mathrm d^2x\), a quantity of the metric \(G\) and the area variation alone. The middle term integrates to \(\tfrac18(N_s-6)\int_\Sigma R_\Sigma\,\delta a\,\mathrm d^2x\) at \(n_D=0\). Closedness of \(\delta\omega\) gives \(\partial_i\delta\omega_{34}=\partial_3\delta\omega_{i4}-\partial_4\delta\omega_{i3}\) for \(i=1,2\), so \(\partial_3d_4-\partial_4d_3=\Delta_\perp\delta\omega_{34}\) on \(\Sigma\), with \(\Delta_\perp=\partial_1^2+\partial_2^2\). The second integral in the last display therefore equals \(-\int_\Sigma b\,\Delta_\perp\delta\omega_{34}\,\mathrm d^2x\), a transverse second derivative of \(\delta\omega_{34}\), whereas \(\delta a\) records only the value of \(\delta\omega_{34}\) on \(\Sigma\). The data are invariant under the rotation about \(\Sigma\) of the chart and the matrix index together, so they depend on a direction only through its rotation average. The two displayed pointwise formulas were checked in exact symbolic arithmetic at a point of \(\Sigma\), for a general cubic \(\varpi\) with \(\delta\rho=0\) imposed and general jets of \(F\) and \(b\), and at sampled rational backgrounds. The checks also show that the formula for \(E_s\) fails without \(\delta\rho=0\) or closedness, and that both formulas fail on a non-radial background.

These statements are for the Poisson limit, the Gaussian order, one loop, \(\alpha=1\), radial block backgrounds, first order in \(t\) on \(\Sigma\), and the endomorphism part of the \(\Sigma\)-data. The statements about the replica weights are for \(n_D=0\), because for Dirac fields the coefficient with which \(\operatorname{tr}E_f\) enters depends on the gluing. For directions that break the reflection of the slice, the integral over the background is not established as the reduced density matrix of the connection sector, as in the paragraph on rotation-covariant directions with \(\delta\rho=0\) and the paragraph on Dirichlet-to-Neumann data about constant \(\bar\Theta\). These statements do not treat the other terms of the logarithmic coefficient, non-radial backgrounds, second order in \(t\), the Lorentzian section or the emergent metric. The wedge is a region of the chart of the Poisson limit, which uses Assumption~\ref{ass:dictionary}, and its identification with a region of the emergent spacetime uses Assumption~\ref{ass:emergent-op}. They say nothing about stationarity of \(S_D\) and do not derive Assumption~\ref{ass:EE}. Problem~B remains open and PROGRAMME CONDITIONAL.
```
(The block above is `payload_src_r2.tex`, LF, sha1 bf7dbbd9…, byte-identical. The file is authoritative.)

**Stale passages elsewhere:** none, as in r1.

## Verification scripts

All scripts are in `proposals/211-b-nonblock-h2-mixed-firstvar/` and are run from that folder; each run took less than 5 minutes. The r1 files are untouched, and their hashes match review-r1: ca9eaf6b, 4ac039dd, 0b9855e7, 35671c14, a74ca1ef, bebefc55.

| Script (sha1) | Purpose | Re-run | Expected invariant |
|---|---|---|---|
| `edit211_r2.py` (22b8a2f9) | byte-level r1 -> r2 edit (`@` -> `bytes([92])`); asserts each old string occurs once, control/non-ASCII bytes are 0, and per-command count deltas | `python edit211_r2.py` | `EDIT F1/F2/F3 applied`; `count rho r1 12 r2 12`, `bar 4 4`, `varpi 6 6`, `delta 44 53`; `payload_src_r2.tex sha1 bf7dbbd9…  6883 B` |
| `build_verify211_r2.py` (7e0824e0) | builds `verify211_r2.py` from `verify211.py` by byte surgery: env seed and alt backgrounds, V9, V10 | `python build_verify211_r2.py` | `verify211_r2.py written, sha1 0144e793…` |
| `verify211_r2.py` (0144e793) | V1–V8 as in r1, plus V9 (Finding 1: the `fixed_volume` term equals the Taylor part of the unique x¹-vanishing h; h exact; stated witness value; c·x²x⁴ teeth with c = 2 and 1/3) and V10 (Finding 3: curl d = Δ_⊥δω₃₄ on 4 random closed directions; non-closed CTRL; witness c = 0 and c = 2 both give 2) | default: `python verify211_r2.py`; off-default: `VERIFY_SEED=424242 VERIFY_ALTBG=1 python verify211_r2.py` | both: `CONTROLS fired=34 dead=0`, `VERIFY211 PASS (PASS=65 FAIL=0)`. Default witness values -1/2, 16/75, -343/20, 9/968; c = 2 gives 0 on every background. Off-default witness values 20/9, -50/729, 108/1183, -150/7 |
| `verify211_sym.py` (ca9eaf6b) | r1 general symbolic check of (X) and (E). The formulas are unchanged, so it is not re-run; the review re-ran it with PASS | `python verify211_sym.py` (~145–203 s) | `VERIFY211-SYM PASS` |
| `build_make211_r2.py` (094a69f7) | builds `make211_r2.py` from `make211_r1.py` (file names; 4 extra command counts; 4 extra content pins; Finding-1 guard with CTRL) | `python build_make211_r2.py` | `make211_r2.py sha1 558b02e1…` |
| `make211_r2.py` (558b02e1) | kit selftest; PRE pin; anchor; CRLF re-derivation; escape survival with CTRL; 28 command counts; `\rho` = 12; 18 content pins; Finding-1 wording-absent guard with CTRL; overclaim, label, anchor, blank-line and idempotence CTRLs; insert-only | `python make211_r2.py` | `PRE b866cbb4… 1267609`, `INS a5d79c32… 6924 B CRLF=40`, `POST e79fa4bb… 1274533 B`, `B closer 11 -> 12`, 22 `CTRL-FIRED` lines, `payload guards: CLEAN` |
| `test_pins_r2.py` (190cbd34) | PRE/SRC/INS/POST pins, insert-only, position, closer, mutation CTRLs | `python test_pins_r2.py` | `ALL PINS VERIFIED` |
| `cert211_r2.py` (b74e678b) | out-of-repo compile of POST (pdflatex; bibtex; pdflatex ×2), probes (now including the two new phrases), negative probes, diff --check with CTRL, and an overfull-box location scan | `python cert211_r2.py` | `rc=[0, 0, 0, 0]`; undefined/multiply 0; `Overfull hbox: total 0, > 2.0pt 0, max 0.000pt`; `555 pages`; the 10 new-text probes = 1; `CERT PASS`; `CERT211-R2 PASS` |

**Pins (r2):**
- PRE `b866cbb4acd54416dc0033e81e6f5e2d98f4e978` (1,267,609 B), unchanged.
- SRC `bf7dbbd9f913f2a8c367c23e888b5baf063ade10` (6,883 B, LF, 0 control bytes, 0 non-ASCII).
- INS `a5d79c32609166cb8aeae3159770fed03b43930f` (6,924 B, 40 CRLF, ends with CRLF CRLF).
- POST `e79fa4bbed6fdabc0f58a9c15d5349bc021d5146` (1,274,533 B = PRE + 6,924).
- Anchor at PRE L2707 / POST L2747; payload at POST L2707–2746.
- Diff `payload_r1_r2.diff` sha1 4738c68a.

**Backslash integrity.** The edit used no shell heredoc on TeX bytes and no Python escapes in TeX strings. Command counts from r1 to r2: `\rho` 12 -> 12, `\bar` 4 -> 4, `\varpi` 6 -> 6, `\delta` 44 -> 53 (+9, all from the Finding-1 and Finding-3 text, matched against the expected per-edit deltas). Control bytes are 0 before and after. The escape-survival CTRL fires.

**PDF closer note.** As in r1, PDF text extraction gives 11 against 12 in the source. "Problem B remains (any)" occurs 12 times and the own-closer regex matches once, so this is the hyphenation artifact the review confirmed.

## Decisions Taken

- **Finding 1.** I applied the review's snippet verbatim rather than writing h explicitly into the text. The verbal definition is now unique (proof above) and short; an explicit integral would add a long display without adding content.
- **Finding 2.** Applied. It restores the item-210 baseline of 0 overfull boxes at the cost of one `aligned` environment. `aligned` is already used in appH (10 occurrences), so no new package or style is introduced.
- **Finding 3.** Applied, because it is correct (hand derivation and V10), minimal (three sentences, no display) and margin-safe (every inline math stays within the kit's 90-byte guard; cert total 0). It sharpens "δa does not determine" into a precise statement of what the free datum is, and that is the object avenue 1 must cancel. I chose the wording "the second integral in the last display" so that the statement carries no coefficient. A version phrased as "the integral of the last term of the scalar channel" would have needed the -1/(2F(0)²) factor, and I rejected it in drafting as a sign/factor hazard.

## Milestone assessment

Routine. This is the same assessment as the review's: derivation-grade conditional input and not a breakthrough.

## Status-label recommendation

Problem B stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. No change.

## Author decision needed

None.

## Remaining open step

As in r1. The original target still needs δS_D = 0 for fixed-volume tensor-block variations from the microscopic action, with the area term and the map to the emergent metric, plus Problem A for DERIVED status.

Ranked next work, derivation-first, as in the review:
1. **The complete first-order log-order Σ-functional along mixed directions.** It must test whether ∫ bΔ_⊥δω₃₄ cancels against edge or extrinsic terms; that is now a precise target.
2. **The connection-sector reduced density matrix along P-breaking directions on nonconstant b.**
3. **A P-preserving direction with D[X] ≠ 0.**
4. **Non-radial F.**
5. **Dirac weights**, which are gated on A / EE.
6. **Second order in t.**

## Special instructions for the gatekeeper

- **Snippet.** Compare the Finding-1 replacement with the review's Corrected snippet byte for byte. See `payload_r1_r2.diff`, hunk 1.
- **Hand checks.**
  - The `aligned` split (hunk 2) changes no term.
  - The Finding-3 sentences (hunk 3): their sign follows from the already-displayed integral identity, and they assert no coefficient.
- **Off-default runs.** Run `verify211_r2.py` with your own `VERIFY_SEED`, optionally with `VERIFY_ALTBG=1`.
- **Re-hash PRE** before relying on the anchor.
- **Do not let the text assert** any entropy reading, stationarity, or cancellation of the Δ_⊥ term.
