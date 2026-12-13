VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: none | PROGRESS: first | OPEN: 0/1

## Verdict
I re-derived the mathematics independently and it holds. The package needs one wording revision before it can be accepted. The payload presents the "two channels" split as new and introduces a symbol `N_w` for a quantity the manuscript already defines. The split `Σ w_i tr E_i = N_tot E_s + κ_X tr BB` is already in the manuscript as `ā_1 = N_tot(R/6 − e) + κ_X X'`, with `N_tot = N_s + 2 − 4n_D`. Three smaller wording fixes are also needed.

## Source reading
I used the digest plus targeted reads of the working tree, not a full scan. The digest is dirty because accepted integrations are not yet committed, so I read the working-tree files directly.
- **Rule 3(c):** not triggered. My own splice confirms the payload only inserts text. It changes no definition, assumption, scope or status passage.
- **Rule 3(a):** not due (next at 133).
- **PRE file:** re-verified as sha1 `4ece007146c23cf94897b305ad01dff865b43d6b`, 1,232,462 B.
- **appH passages read:**
  - L1938–1974: B ledger and Missing step.
  - L2039–2058: replica cone coefficient, contact term, Weitzenböck and torsion dependence.
  - L2085–2089: fermionic content.
  - L2136–2171: content dependence, including the definitions of `N_tot`, `κ_X`, `e`, `X'` and `ā_1`.
  - L2192–2194.
  - L2479–2511: locality comparators, edge integral, item-165 paragraph, "Nearest published statements" paragraph.
  - L4648–4672: connection, ghost and `X` operator definitions.
- **Chapter 17:** L660–668 and L705–710.
- **Frontier:** L2656–2669.
- No files were unreadable.

## Claim under review
- **Claim.** On the item-165 class (Poisson limit, Gaussian order, one loop, α=1, block class, first order in t on Σ):
  - the endomorphism data split into an `E_s` channel and a `κ_X` channel;
  - `D[E_s] = −4F′(0)F(0)⁻³ δa` and `D[tr BB] = D[X] = 0`;
  - the spread between the recorded −16 and −4 coefficients is the fibre trace 4;
  - the data depend only on Q(0);
  - a mixture `a tr E_v + c E_s` cancels only if c = −4a, so κ_X never enters the first-order datum;
  - the replica-weighted datum is `−4N F′F⁻³ δa`, which is nonzero for every content at n_D = 0;
  - along the constant-Q path, `D[E_s] = ¼ D[R_G]`, with a Weitzenböck residue of `−2b²Q′(0)F(0)⁻²`.
- **Frontier edge.** `B.nonblock-h2-kx-sector-mixture` asks whether an admissible κ_X-weighted sector mixture can cancel the first-order datum.
- **Original target, Problem B.** Verbatim from the ledger: "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. The first-law identity is established, but the stationarity condition for the tensor block is not derived." Chapter 17 (L664–665) says: "derive the fixed-volume tensor-block stationarity from the microscopic action, not only for conformal variations."

## Checks performed
**Reproduction pack** (all run with `python -B`):
- `verify207_r1.py`: PASS=30, 15 controls fired, 0 dead. The summary invariants match the pack.
- `fd207_r1.py`: FD207 PASS, worst error 4.04e-28. Both coefficient controls (8 → 9 rejected) and the off-class control fired.
- `test_pins_r1.py`: TESTPINS207 PASS.
- `payload_kit selftest`: PASS (23 controls).
- `make207_r1.py`: MAKE207 PASS. PRE, INS and POST hashes as claimed; B closer count goes from 10 to 11; no bare LF.
- `cert207_r1.py post`: I ran it twice. Result: 545 pages, Overfull hbox total 0 (none above 2pt), 0 undefined or multiply defined references, `git diff --check` control fired, CERT PASS.
- Baseline: 543 pages, 0 overfull.
- **Page count, +2:** the insert is about 6.2 KB of dense text with 7 displays, roughly 1.5 printed pages. Reflow to the next page break accounts for the second page. I accept the +2.

**Independent splice** (my own script, `scratch/gk207-r1/splice.py` plus an inline re-run):
- The proposal's LaTeX block is byte-identical to `payload_src_r1.tex` (6,168 B, LF only).
- INS = source with LF→CRLF plus one CRLF for the blank-line join: sha1 `993c298bc02de766c5ce90f7d89973e3a2df16d1`, 6,218 B, 49 CRLF.
- The two-line anchor and the heading alone each occur exactly once. The anchor is immediately preceded by the item-165 closer plus CRLF CRLF.
- POST: sha1 `b3644a02936281f291a0c3fc5f34def93d48c5f8`, 1,238,680 B. It equals the pack's spliced file, and the PRE prefix and suffix are preserved, so the change is insert-only.
- Backslash survival: `\beta`, `\rho`, `\tfrac`, `\Theta`, `\nabla`, `\Box`, `\neq`, `\kappa`, `\sigma`, `\Sigma`, `\mathsf`, `\delta`, `\gamma` and `\operatorname` all have equal counts in source and INS. No control characters, no non-ASCII, and 0 `\cite`, `\label` or `\ref`.

**Independent re-derivation**, by hand and with my own sympy script `scratch/gk207-r1/gk_check.py`. The script uses full polynomial profiles (F to u², Q to u², general quadratic b), no jet truncation, and evaluates at an off-centre point of Σ, (0, 0, 3/10, −1/5).
- **(1) Channel identities.**
  - Vector: `tr B^σ = 0`, so `tr E_v = 4E_s + tr BB`. This is already recorded at L2041.
  - Dirac: the gamma trace gives `tr ββ = (1/16)(−4)(2Σ B̃B̃) = −½ G Σ B̃B̃`, and `tr BB = −G Σ B̃B̃`. Hence `tr ββ = ½ tr BB`, consistent with the recorded −X/2 versus −X (L2085).
  - Weighted sum: `N_s E_s + (4E_s + trBB) − 2E_s − n_D(4E_s + ½trBB) = (N_s + 2 − 4n_D)E_s + (1 − n_D/2) trBB`. This is correct. It is, however, the recorded L2136/L2153 statement that every sector has `E = e·I + X + bb`, and that `ā_1 = N_tot(R/6 − e) + κ_X X'` with `X' = −tr(bb)` and `N_tot = N_s + 2 − 4n_D`. See finding M1.
- **(2) First-order data.**
  - Along the path, ln ρ_t = ln(Fb) + O(t²) and √G = ρ² are unchanged at first order.
  - At r = 0 the (1,2)-part of E_s is `−½ f_t⁻² Δ₁₂ ln F = −2F₁F₀⁻³(1 + tQ₀)⁻²`.
  - Every (3,4)-part, and X, sees only `b(1 − tQ₀)` on Σ. Since `Θ_{αν}` is η-lowered, `√G_Σ X` is invariant under that rescaling.
  - Result: `D[E_s] = 8Q₀b²F₁/F₀³ = −4F₁F₀⁻³ δa`. Sympy confirms `D[E_s]`, `D[X] = D[tr BB] = 0`, `tr BB = −X` at t = 0, `δa = −2Q₀b²`, and `D[E_s] = 0` when F₁ = 0.
  - **Hazard (task item 2): genuinely removed, not sidestepped, for these quantities.** The Σ-local first-order data of `E_s`, `X`, `tr E_v` and `tr E_f` contain no Q′(0), Q″ or F₂. So they equal the data of the constant-Q path, `f → F(1 + tQ₀)`, `b → b(1 − tQ₀)`. That path is a constant relative rescaling of the two blocks, ω stays closed, and it is Poisson for all t.
  - The removal does not extend to `D[R_G]`, the residue, or the off-Σ density. The payload qualifies both of the former with Q′(0) correctly. It also follows that the "nonconstant Q" generality of item 165 adds nothing on Σ; the payload says so.
- **(3) Mixtures.** `D[a tr E_v + c E_s] = (4a + c) D[E_s]`, so it cancels if and only if c = −4a when F′(0) ≠ 0. Confirmed.
- **(4) Replica weights.**
  - The weighted datum is `−4N_tot F′F⁻³ δa`. At n_D = 0, N_tot = N_s + 2 ≥ 2, so it never cancels there.
  - The area term at L2041 is ∝ Σ w tr I Λ² = N_tot Λ² at a common cutoff. So N_tot = 0 also removes the area term.
  - The Susskind–Uglum equality at L2041 is a Λ² statement, sector by sector, with zero contacts and no dependence on E. It therefore selects no mixture. The payload's reading is correct but should say why (finding m3).
- **(5) Curvature.**
  - Sympy confirms `D[R_G] = 8b²(F₀Q′(0) + 4F₁Q₀)F₀⁻³` exactly.
  - It also confirms `D[E_s] − D[R_G]/4 = −2b²Q′(0)/F₀²` at the off-centre point with general b.
  - Torsion silence follows from the same scaling argument: on Σ the torsion comes only from the b-block.
  - I did not re-run the Weitzenböck identity itself. It is a recorded identity (L2055), and the pack's V3 checks it.
- **(6) Hygiene.**
  - No process language; no imported results.
  - All four textual cross-reference targets exist once: L2039, L2085, L2090, L2500.
  - The closer uses the established B form; count goes from 10 to 11.
  - Placement directly after the item-165 paragraph is sensible, because "the preceding paragraph" must refer to item 165. The next paragraph is the closing literature paragraph of the B section, so nothing is split.
- **Literature.** There are no new citations. The not-verified SME items are correctly left unused.

## Findings
- **M1. Severity: major.**
  - *Location:* payload, block "Two channels", the definition of `N_w`, and every later `N_w`.
  - *Finding:* The weighted two-channel split and the content factor are already recorded:
    - the content-dependence paragraph (L2153) defines `N_tot = N_s + 2 − 4n_D`, `κ_X = 1 − ½n_D` and `ā_1 = Σ w_i tr(R/6 − E_i) = N_tot(R/6 − e) + κ_X X'`;
    - L2136 records `E = e·I + X + bb` in every sector, with `X' = −tr(bb)`.

    The payload introduces `N_w` for the same quantity. It then writes "N_w = N_tot = N_s + 2", which uses the n_D = 0 value from L2055, not the L2153 definition.
  - *Reason:* This adds a third symbol for one quantity next to two existing ones, and it presents recorded structure as new. That is inconsistent across sections and overstates novelty.
  - *Required action:* Drop `N_w` and use `N_{\mathrm{tot}}`, citing the content-dependence paragraph and stating that the split is recorded there (snippet below). Keep the Dirac identity `tr ββ = ½ tr BB` for all bivectors and the first-order data as the new content.
- **m1. Severity: minor.**
  - *Location:* "The value N_w = 0 occurs at (N_s, n_D) = (6,2), where also κ_X = 0."
  - *Finding:* `N_tot = 0` on the whole line N_s + 2 = 4n_D, for example (2,1) and (10,3). κ_X = 0 only at n_D = 2.
  - *Required action:* Use "for example" wording (snippet).
- **m2. Severity: minor.**
  - *Location:* "This is the Weitzenböck identity quoted in …"
  - *Finding:* The relation `D[E_s] = ¼D[R_G]` is a consequence of the identity together with torsion silence. It is not the identity itself.
  - *Required action:* Change to "This follows from the Weitzenb\"ock identity quoted in …".
- **m3. Severity: minor.**
  - *Location:* the Susskind–Uglum sentence ending "selects no other combination."
  - *Finding:* The recorded equality is at order `\LUV^2` and does not involve the endomorphisms. That, together with linearity, is why it selects nothing.
  - *Required action:* Say so (snippet).
- **Classification honesty (task item 6):** no finding. The scope sentence lists the class, restricts the replica-weight statements to n_D = 0, excludes stationarity, the other log-order terms, the conical delta, mixed directions and the emergent metric, and changes no label.

## Scope of what is established
**Proved, conditional on the item-165 class** (Poisson limit, Gaussian order, one loop, α=1, block class, first order in t on Σ, endomorphism part only):
- the Dirac identity `tr ββ = ½ tr BB` for every bivector;
- `D[E_s] = −4F′F⁻³ δa` and `D[X] = D[tr BB] = 0`, with dependence on Q only through Q(0), so the data coincide with those of the Poisson constant-rescaling path;
- the −16 versus −4 spread is exactly the fibre trace;
- the mixture theorem: κ_X is invisible to the first-order datum in this class;
- the replica-weighted datum is `−4N_tot F′F⁻³ δa`, nonzero for n_D = 0;
- along the constant-Q path, `D[E_s] = ¼D[R_G]`.

**Classification and status.** All of this is PROGRAMME-CONDITIONAL; nothing is DERIVED for B. Problem B stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. No label change.

**My judgement for routing (task item 6).** This is mostly a sharpening and widening of the item-165 negative result. It shows that no κ_X supply exists at first order in this class, and that the item-165 datum is the datum of a constant relative rescaling of the two blocks. The positive identification "datum = (N_tot/4)·D[√G_Σ R_G] on the Poisson members" is modest and depends on the path. It is not derivation-grade input for B's missing step, but it does honestly redirect the κ_X search.

**Bounded no-go, exact class.** The no-go covers real-linear mixtures of the recorded endomorphism insertions, at first order, on block-diagonal radial paths about block backgrounds, at Σ.

**Open avenues, ranked:**
1. Mixed-component, non-radial or x³-dependent directions (`B.nonblock-h2-mixed-firstvar`). The V5 teeth show `D[X] ≠ 0` there. This is the only place in reach where a κ_X-weighted Σ datum can be nonzero. It relaxes the "block-diagonal radial path" hypothesis.
2. The complete log-order Σ functional along the constant-Q path. This includes Σ curvature, bundle curvature, edge terms, and the conical-delta treatment of R_G in the torsion variables. Its aim would be a Wald/Jacobson–Myers-type functional of G times N_tot. It relaxes "endomorphism part only".
3. Dirac log-order weights for each recorded gluing. This relaxes n_D = 0. The choice of gluing itself is gated upstream on Problem A / Assumption EE.
4. Second order in t, where the Q′(0) non-Poisson direction and κ_X can mix. This relaxes "first order".

Do not dispatch further scans of mixtures or contents within this class. Results 3 and 4 settle them.

## Recommended disposition
Revise. Apply M1 and m1–m3 exactly as in the snippet, regenerate INS and POST, and re-run make, cert and test_pins. No new mathematics is required, and I expect a quick ACCEPT on round 2.

For reference, the bytes I verified in this round (not accepted, because the revisions change them):
- payload source: sha1 `52ecff1991050e0a3832ee143ea86b1a0d7ffcd7`
- INS: sha1 `993c298bc02de766c5ce90f7d89973e3a2df16d1`
- POST: sha1 `b3644a02936281f291a0c3fc5f34def93d48c5f8`

## Corrected snippet
No extra assumptions are needed.

(a) Replace from "With the weights of the paragraph on the replica cone coefficient" through "…at Poisson bivectors." with:
```latex
With the weights of the paragraph on the replica cone coefficient and of the paragraph on fermionic content (scalars \(1\), connection sector \(1\), ghosts \(-2\) with the endomorphism \(E_s\), Dirac fields \(-1\)),
\[
  \sum_iw_i\operatorname{tr}E_i=N_{\mathrm{tot}}E_s+\kappa_X\operatorname{tr}(B_\sigma B^\sigma),
\]
with \(N_{\mathrm{tot}}=N_s+2-4n_D\) and \(\kappa_X=1-\tfrac12n_D\) as in the paragraph on content dependence of the logarithmic comparison, where this split is recorded as \(\bar a_1=N_{\mathrm{tot}}(\tfrac R6-e)+\kappa_XX'\); \(\kappa_X\) is the coefficient of \(\rho^2X\), since \(\operatorname{tr}(B_\sigma B^\sigma)=-X\) at Poisson bivectors.
```
(b) Replace every remaining `N_w` with `N_{\mathrm{tot}}`. Change "For \(n_D=0\) one has \(N_w=N_{\mathrm{tot}}=N_s+2\geq2\)" to "For \(n_D=0\) one has \(N_{\mathrm{tot}}=N_s+2\geq2\)".

(c) Replace "The value \(N_w=0\) occurs at \((N_s,n_D)=(6,2)\), where also \(\kappa_X=0\)." with "The value \(N_{\mathrm{tot}}=0\) requires \(N_s+2=4n_D\), for example \((N_s,n_D)=(6,2)\), where also \(\kappa_X=0\)."

(d) Replace "This is the Weitzenb\"ock identity quoted in" with "This follows from the Weitzenb\"ock identity quoted in".

(e) Replace the last sentence of the Mixtures block with "The equality of the entropy and induced coefficients recorded in that paragraph holds for each sector separately at order \(\LUV^2\), with vanishing contact terms and no dependence on the endomorphisms, so it is linear in the weights and selects no combination."

Files:
- C:/Users/redgi/Projects/namcg-lab@gpu/proposals/207-b-nonblock-h2-kx-sector-mixture/proposal-r1.md
- C:/Users/redgi/Projects/namcg-lab@gpu/scratch/gk207-r1/gk_check.py
- C:/Users/redgi/Projects/namcg-lab@gpu/scratch/gk207-r1/splice.py
- C:/Users/redgi/Projects/namcg-lab@gpu/scratch/gk207-r1/journal.txt

END OF REVIEW 207-r1
