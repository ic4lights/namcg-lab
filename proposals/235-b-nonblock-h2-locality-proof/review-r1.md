VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: none | PROGRESS: first | OPEN: 1/3

## Verdict

The branch-equation machinery, the τ=1/τ≠1 dichotomy, the radial form analysis and the reproduction pack are sound and independently re-derived, but the headline claim "σ<0 creates exactly 2n negative angular modes" is false outside the pack's strong-coupling test region (counterexamples from two independent code paths, including a τ≠1 case with zero negative modes), the payload's "stated above" pointer to the locality assumption points the wrong way, the zero-mode "lift" fails at isolated σ, and the radial script's R3a docstring retains the corrected-away eigenvalue-equivalence claim; the package must be revised (payload sentence rewritten, three script/docstring corrections) before integration.

## Source reading

Digest + targeted reads. No full scan was performed and none is claimed.

- Digest status at dispatch: head `2424c83e`, tree-hash `bb00f6f9d7c87c84`, chapters-hash `8da992195e9ec70f`, `dirty-chapters: no`, 30 files — matches the dispatch and the proposal. Per the known `make_digest --check` vacuity caveat on dirty trees, I re-hashed the anchor-critical pin directly: `chapters/appH-microscopic-proofs.tex` sha1 `969868f3808857c3351b1ffa0e6d761311bc0b44`, 1,353,883 B — pin HOLDS; `chapters/` is git-clean.
- Full-scan triggers checked and none fires: (a) ordinal 150 is next, full scan due at 153 per `C:\Users\redgi\Projects\namcg-lab@gpu\reports\ledger.md` (accepted counter 7, ordinals 143–149); (b) no milestone verdict (see below); (c) the proposal changes no definition, assumption, scope statement or status passage — it adds a new conditional paragraph and recommends no label change; (d) digest current, `dirty-chapters: no`.
- Targeted reads performed in full: `proposals/235-b-nonblock-h2-locality-proof/proposal-r1.md` (sha1 `45eb0949…`, 30,042 B), `JOURNAL.md`, `verify235_r1_spectrum.py` (sha1 `9f7e08b5…`, 19,959 B), `verify235_r1_radial.py` (sha1 `e0bb8314…`, 20,974 B), both recorded outputs; appH L2195–2339 (Problem B section start, ledger label, Missing step, anchor) and L2940–3018 (Assumption L passage, Dirac half, locality-assumption phrases); `chapters/ch17-agenda.tex` L121–137, L671–676, L688, L693–735; `reports/graph/frontier.yaml` edge `B.nonblock-h2-prove-locality-L-polyhomogeneous`; `reports/sme-scout-20261214-0446.md` L54; `reports/ledger.md`; `MILESTONE.md`; `proposals/232-b-locality-L-polyhomogeneous/proposal-r1.md` + `review-r1.md`; `bib/namcg.bib` (grep). No file was unreadable.

## Claim under review

The package claims, within the stated model class (flat cone of total angle 2πn, rays χ_j = jπ, ℓ = π, uniform transmission data u⁺ = τu⁻, u'⁺ = τ⁻¹(u'⁻ + σu⁻), τ > 0, σ ∈ ℝ):

1. The angular operator's spectrum is exactly the set {μ² : T(μ) = 2cos(πk/n)}, with T(μ) = (τ + 1/τ)cos(μℓ) + (σ/(τμ))sin(μℓ) (branch/sector reduction);
2. A τ=1 vs τ≠1 dichotomy (integer roots exist only at τ=1; multiplicity drop 2→1 at τ=1);
3. Off-lattice indicial exponents ±μ and the Liouville-transformed radial form on the half-line;
4. Headline: σ < 0 creates exactly 2n negative angular modes, so the radial form is unbounded below and attractive uniform data admit no bounded-below extension in this model.

Original target: Problem B, the non-block H² locality proof for polyhomogeneous coefficients (frontier edge `B.nonblock-h2-prove-locality-L-polyhomogeneous`, chain-3 head). Verbatim current ledger status from `C:\Users\redgi\Projects\namcg-lab@gpu\chapters\appH-microscopic-proofs.tex` L2203–2204: `Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL.` Status: OPEN. Priority: CRITICAL PATH.

## Checks performed

Directly verified (re-runs and re-derivations, not trust in the researcher's characterisation):

- Reproduction pack re-run in the proposal folder: `verify235_r1_spectrum.py` 29/29 checks pass, `verify235_r1_radial.py` 41/41 checks pass, both exit 0; outputs byte-identical to the recorded `verify235_r1_spectrum_output.txt` (sha1 `5e651071…`, 3,721 B) and `verify235_r1_radial_output.txt` (sha1 `aea6dfbb…`, 6,942 B) after CRLF normalization. Persisted as `gatekeeper-r1_spectrum_rerun.txt` and `gatekeeper-r1_radial_rerun.txt` in the proposal folder.
- Shared tooling: `python scripts/payload_kit.py selftest` PASS (23 controls). Out-of-repo compile certificate for my canonical splice (anchor sentence + CRLF + payload CRLF): delta exactly 3,084 B; POST 1,356,967 B, sha1 `6ebfb12d1fc2058916c7a9e11d9979c12589ab43`; `CERT PASS` — pdflatex/bibtex rc=[0,0,0,0], 0 undefined references, 0 undefined citations, 0 Overfull \hbox above 2pt (max 0.000pt), 577 pages, kit probe found the payload, negative control fired, `git diff --check` clean. Persisted as `gatekeeper-r1_appH-spliced.tex` and `gatekeeper-r1_cert_output.txt`.
- Anchor audit: the insertion anchor sentence exists exactly once in the tree (count 1); the following heading at appH L2236 is unique; the "Assumption L" name in the payload has no `ass:` label anywhere (the proposal records this fact correctly; all `ass:` labels enumerated).
- Independent re-derivation of the central mathematics: Bloch/sector reduction (e^{iβ} eigenvalue of JP, tr(JP) = T(μ), e^{2inβ} = 1 ⇒ β = πk/n); P, J and det = 1; Frobenius/Cayley–Hamilton identity tr(A^m) = 2T_m(tr A/2) on SL(2); the monodromy double-root pitfall at n = 2 (T_4(T/2) − 1 = T²(T²−4)/8, no sign change at T = 0) confirming the branch-by-branch scan is the correct route; the τ=1 integer-root analysis (T(m) = ±2 always a target, sin(mχ) carrier vanishes at all rays, cos(mχ) fails for σ ≠ 0 ⇒ multiplicity 2→1 exact); τ≠1 ⇒ |τ + 1/τ| > 2 ⇒ no integer roots; the imaginary-axis continuation T(iν) = (τ+1/τ)cosh(νπ) + (σ/(τν))sinh(νπ) and the τ=1, k=0 branch equation tanh(νπ/2) = |σ|/(2ν) with exactly one root for every σ < 0 (monotone crossing); the radial Liouville map u = r^{1/2}g(log r) as an equivalence of quadratic forms with ‖u‖²_{L²(dr)} = ∫e^{2x}|g|²dx (not ∫|g|²dx); the trial-family computation Q[u] = ∫(|g'|² + (1/4−λ)|g|²)dx up to the total derivative (1/2)(g²)'; the bump-family bracket π²/(2W) − (λ−1/4)(3W/8); and the form identity ⟨Lu,u⟩ = Q[u] = ∫|u'|² + σΣ_j|u(χ_j)|² on the constraint set {u⁺ = τu⁻} for real τ (boundary terms cancel via u'⁺ū⁺ = (u'⁻+σu⁻)ū⁻).
- Off-default probes with teeth (item-117 lesson), persisted as `gatekeeper-r1_probe_negative_modes.py`, `gatekeeper-r1_probe2_fem_and_touch.py`, `gatekeeper-r1_probe3_tau_ne_1_fem.py`, `gatekeeper-r1_probe4_validate.py`, and `gatekeeper-r1_probe3_output.txt`: (i) imaginary-axis branch scan at off-pack (τ, n, σ) with touching-double-root detection (a naive sign-change scan undercounts, e.g. the pack case (2,1,−2) shows 3 sign changes vs 4 genuine roots); (ii) τ=1 FEM census using the pack's own `fem_delta_spectrum_eig` at off-pack σ; (iii) a fully independent constrained P1 FEM for τ≠1 (form Q discretized directly, duplicated ray DOFs, constraint b_j = τa_j by elimination matrix E, generalized eigenvalue solve) — matches the branch roots to 4.6e-5–4.2e-4 and reproduces the pack's τ=1 FEM; (iv) validation at zero-mode edge cases σ = −2/π and σ = −4/π (n = 2), FEM-confirmed genuine zero eigenvalues (within 1e-5); (v) teeth check: wrong-ℓ roots land at 0.445 vs 2.06e-05 for correct ℓ.
- Seven-bug episode audit (`JOURNAL.md` t2/t3): the six check-code episodes (C8a range, C8c separation, C9 vacuous, graded-mesh conditioning artifact, cancellation-free 1/r² elements, R4b/R2a/R3f/R4a fixes) were verified as corrections to check code only; the corrected checks have teeth in my re-runs. The Liouville episode was claim-level (eigenvalue equivalence → form equivalence only); I verified the proposal text and payload carry only the form-equivalence claim, but found the stronger claim surviving in the radial script's R3a docstring and check label (F4). The 8-entry `.bak` sha1 chain: all eight hashes match the recorded values (`ccb5fe23…`, `d6a19880…`, `930e50d4…`, `9e7f2269…`, `69f4b875…`, `0fe431a9…`, `f12ee57e…`, `2a04d16b…`).
- Payload audit: CRLF preserved, UTF-8 without BOM, backslash survival confirmed (item-144 lesson: macros intact in the spliced file, cert compiled with payload present, kit probe found it); right-margin scan clean (max overfull 0.000pt); no process language; no duplicate labels introduced; no repeated closing status lines.
- Scope/citation audit: ch17 citations match verbatim (Problem B CRITICAL PATH L121–137; gate L671–676; H/I/J optional L688; completion criterion A,B,C,D1,E,F,G-derived,N L693–735); frontier missing-inputs list matches the proposal's 4-row table exactly; item-232 record verified (Model M's 2n rays ψ = kπ/n are the same geometry under χ = nψ); `bib/namcg.bib` contains none of Mazzeo/Vertman/1103.0448/1301.7290/1105.5119/0101105 (grep count 0, as the proposal states); no new or changed BibTeX entry is proposed, so `citecheck.py` is not applicable. The scout quote was compared against `reports/sme-scout-20261214-0446.md` L54 verbatim (F7).
- Claim table: all 18 classification items audited against my re-derivations; item 7 (negative-mode count) must be reclassified (F1), item 11 needs the Hardy converse marked (F8), the rest are consistent.
- Milestone call: no trigger in `MILESTONE.md` fires (see Scope section); the researcher's "routine" assessment agrees, on my independent judgement.

Not independently verified: the four literature references (the proposal itself marks them "not independently verified beyond existence"; I did not fetch arXiv/DOI records — the mathematical facts attributed to them, e.g. the sharp 1D Hardy inequality and classical Sturm–Liouville/conical-operator theory, are standard analysis I can vouch for as mathematics, but the specific citations remain unverified); pack-internal FEM convergence claims beyond my independent reimplementation.

## Findings

**F1 — blocking.** Location: proposal Results claim 4; headline obstruction; claim-table item 7; frontier-table row 3; payload sentence "since σ<0 creates 2n negative angular modes, attractive uniform data admit no bounded-below extension in this model".
Finding: "σ < 0 creates exactly 2n negative angular modes" is false outside the pack's tested strong-coupling region.
Reason: Two independent code paths (my branch scan with touching-root detection; two independent FEM discretizations) give: (2,1,−0.01)→1; (2,1,−0.1)→1; (2,1,−0.5)→1; (2,1,−1)→3; (3,1,−0.3)→1; (5,1,−1)→7 (vs 2n=10); (2,1.7,−2)→3; (2,1.7,−0.5)→1; (3,1.5,−0.1)→1; and (2,1.7,−0.01)→0 with my FEM lowest eigenvalue 0.1563 > 0 (form bounded below). The count "exactly 2n" holds only at the pack's tested points ((2,1,−2)→4, (2,1,−6)→4, (3,1,−3)→6, (4,1,−2)→8, (3,1.7,−3)→6), i.e. in a strong-coupling regime the pack never delimited. What IS provable and verified: for τ=1 the k=0 branch equation T(iν)=2 is tanh(νπ/2)=|σ|/(2ν), which has exactly one root for every σ<0 (LHS increasing 0→1, RHS decreasing ∞→0), hence at least one negative angular mode, hence the radial form in that sector is unbounded below.
Required action: rewrite the claim, headline and payload sentence to the τ=1 statement above; reclassify claim-table item 7; state explicitly that for τ≠1 the number of negative modes depends on (τ,σ) and can be zero (witness (2,1.7,−0.01)); delimit any residual "2n" statement to the verified strong-coupling test points or delete it. Corrected LaTeX in the Corrected snippet section.

**F2 — major.** Location: payload sentence "the locality assumption stated above for coefficients that jump across the slice".
Finding: directional error — the assumption is stated BELOW the insertion point, not above.
Reason: the anchor sits in the Missing-step block at appH L2225–2234 (insertion ~L2235, before the heading at L2236); the locality-assumption passage ("this is a locality assumption analogous to the second hypothesis…") is at L2979, with the Dirac half at L2994 — roughly 744 lines below the insertion point.
Required action: change to "stated below in this section" (corrected snippet 2).

**F3 — major.** Location: payload/Results zero-mode sentence "and T(0)=2+σℓ lifts the zero mode".
Finding: false at isolated σ where T(0) equals a branch target.
Reason: at n=2, σ=−2/π gives T(0)=0 (a branch target, k=1) and σ=−4/π gives T(0)=−2 (target k=2); my FEM confirms genuine zero eigenvalues at both (within 1e-5 resolution). The lift fails exactly there.
Required action: add the exception clause (corrected snippet 3), restructured so the T(0)=2+σℓ formula stays under the τ=1 case where it was derived.

**F4 — major.** Location: `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\235-b-nonblock-h2-locality-proof\verify235_r1_radial.py`, R3a docstring and check label.
Finding: residue of the corrected-away claim-level bug: the docstring still reads "The substitution u(r) = r^{1/2} v(log r) is a unitary L²((0,∞), dr) → L²(R, dx) … Hence the bottom of the radial spectrum is EXACTLY mu^2", with regime-table entries "bottom mu^2 ≥ 1" / "bottom mu^2 < 0", and the R3a label says "unitary equivalence".
Reason: JOURNAL t3 bug-1 correctly downgraded this to a FORM equivalence (the map is unitary only between L²(dr) and the weighted space L²(e^{2x}dx); ‖u‖²_{L²(dr)} = ∫e^{2x}|g|²dx ≠ ∫|g|²dx), so it is not an eigenvalue-equivalence statement. The proposal text is clean, but the script text contradicts the corrected claim and would mislead any future re-run audit.
Required action: researcher rewords the R3a docstring, regime-table entries and check label to the form-equivalence statement (corrected snippet 4). I cannot edit the script (read-only constraint).

**F5 — minor.** Location: proposal ratio formula and script R3d–f (`math.exp(-2.0*X)*bracket/(3.0*W/8.0)`).
Finding: the Rayleigh-quotient ratio is written against ∫|g|²dx, but the radial L²(dr) norm of u = r^{1/2}g(log r) is ∫e^{2x}|g|²dx.
Reason: Jacobian of the Liouville map; the conclusion is unaffected because for a bump supported on [X, X+W] the weighted norm is bounded by e^{2(X+W)}‖g‖², so the ratio still tends to −∞ as X→−∞ iff bracket < 0.
Required action: correct the formula to e^{−2X}·bracket / ∫e^{2y}|g(y)|²dy in proposal and script (corrected snippet 5).

**F6 — minor.** Location: payload sentence "Wronskian conserved … so … symmetric … and … self-adjoint".
Finding: Wronskian conservation establishes symmetry of the form on the constraint set; it does not by itself establish self-adjointness (which needs the domain/extension argument).
Reason: claim-table item 1 correctly claims only symmetry; the payload overstates.
Required action: split or weaken the payload wording to "symmetric" (or supply the closed-form self-adjointness argument, which the model class makes available but the package does not currently write).

**F7 — minor.** Location: proposal Literature section quoting the scout.
Finding: the quoted "'both L_J's spectrum and the extension at r = 0 then explicit'" is a paraphrase, not a verbatim quote. The scout (`C:\Users\redgi\Projects\namcg-lab@gpu\reports\sme-scout-20261214-0446.md` L54) reads: "Here L_J is a Sturm–Liouville operator on S¹_α with a piecewise-constant coefficient jump at two antipodal points. Both L_J's spectrum and the extension at r = 0 are then explicit."
Reason: quotation marks imply verbatim text; also the scout's "two antipodal points" is a coarser geometry than the model's 2n rays χ_j = jπ — the refinement should be stated where the model class is named.
Required action: quote verbatim or mark as paraphrase; note the 2n-ray refinement.

**F8 — minor.** Location: claim-table item 11 and payload "exactly for λ > 1/4".
Finding: the forward direction (unbounded below for λ > 1/4) is proved by the bump family; the converse (bounded below for λ ≤ 1/4) is not proved in the package — R3g only checks the bump family, and the converse needs the sharp one-dimensional Hardy inequality.
Reason: the inequality is classical (sharp constant 1/4 on the half-line) and I vouch for the mathematics, but it is a cited external input, not a derived step of this package; "exactly" overstates the package's own evidence.
Required action: mark the converse direction as following from the sharp Hardy inequality (external classical input), or weaken "exactly" (corrected snippet 1 incorporates this).

**F9 — minor.** Location: proposal "Remaining open step 2" line references.
Finding: cites appH L2968–2972 for the inversion symmetries; the inversion I passage is at L2979.
Reason: line references drifted (the file is large and the citation was presumably taken from an earlier read); the referenced content exists, just ~7–11 lines later.
Required action: fix the line references (or cite by label/content, which is more robust).

**F10 — minor.** Location: proposal Results claim 3, "to 2.5e-4".
Finding: the recorded worst-case FEM-vs-branch-root mismatch in the pack is 2.817e-04, not 2.5e-4.
Reason: the proposal rounds down the worst case; my independent FEM agreement band is 4.6e-5–4.2e-4.
Required action: state 2.9e-4 (or the recorded 2.817e-04) as the worst case.

Hygiene notes (non-blocking): dead code in `verify235_r1_radial.py` — `fem_1d_inverse_square` (L214) and `radial_lowest_eigenvalue` (L255) are defined but never called; the proposal's payload byte count (3,039 B, LF, no trailing) differs from my measured convention (3,040 B with trailing CRLF conversion; canonical splice delta exactly 3,084 B including the anchor join) — record the convention used; both are cosmetic.

## Scope of what is established

Proved (within the stated model class, independently re-derived or machine-verified here):
- The sector/branch reduction spec(L_J) = {μ² : T(μ) = 2cos(πk/n)} with the stated T(μ); the Frobenius monodromy identity and its n=2 double-root pitfall (branch scan is the correct route);
- τ=1: integer roots always exist with multiplicity drop 2→1 (exact); τ≠1: no integer roots (exact, |τ+1/τ|>2);
- τ=1, any σ<0: the k=0 branch has exactly one negative angular root (tanh(νπ/2)=|σ|/(2ν), monotone crossing) ⇒ radial form unbounded below in that sector ⇒ no bounded-below extension for τ=1 attractive data;
- Liouville map as a form equivalence; bump-family unboundedness for λ>1/4; Q[u] = ∫|u'|² + σΣ|u_j|² on the constraint set.

False as stated (must not be integrated): "σ<0 creates exactly 2n negative angular modes" for all σ<0 (F1); "T(0)=2+σℓ lifts the zero mode" without the isolated-σ exception (F3); the R3a docstring's eigenvalue-equivalence residue (F4).

Conditional: the converse bounded-below direction for λ ≤ 1/4 (needs the sharp Hardy inequality as external classical input, F8); self-adjointness (only symmetry is established in-package, F6).

Open: the general negative-mode count as a function of (τ, σ, n) — including whether a clean strong-coupling asymptotic recovers "2n" — is NOT established; the 4D matrix-fibre lift of the obstruction is not addressed; Problem B remains **Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL.** Nothing here is DERIVED toward closure: this is a model-class-scoped obstruction plus partial exact analysis, in the same class as the accepted items 231/233/234 bounded results. The gating missing input (identification of the actual NAMCG gluing/transmission data) is untouched.

Milestone: no trigger in `MILESTONE.md` fires. No critical-path step is derived from the matrix theory without new unsupported inputs; no label change is proposed or warranted; the result does not materially change what the infrared/full-GR derivation can achieve (it scopes one model-class obstruction). Consistent with the class-bounded no-go precedent (items 231/233/234 did not fire trigger 2). The researcher's "routine" self-assessment is agreed on independent judgement.

Ranked open avenues (per the 2026-10-15 author directive; each correctly scoped, none penalised by this review):
1. **Identify the actual NAMCG gluing/transmission data (τ, σ) from the matrix derivation** — the frontier's missing input 2; gates everything else. If the NAMCG data has τ ≠ 1, the τ=1 obstruction does not apply directly and the negative-mode census becomes load-bearing. This is the researcher's own designated next package and the highest-value direction.
2. **Per-ray / non-uniform transmission data (τ_j, σ_j)**: the SL(2) reduction generalizes to a monodromy product with a trace condition, but the explicit root analysis does not carry over; a no-go or census here would constrain realistic gluing far more than the uniform model.
3. **Corrected negative-mode census**: a general count formula for the roots of T(iν) = 2cos(πk/n) in (τ, σ, n), especially the strong-coupling regime where "exactly 2n" was observed and the τ≠1 case where it fails.
4. **4D matrix-fibre lift**: whether the cone-model obstruction survives the lift to the full fibre operator — the model-class scoping is the package's main weakness and the lift is where it could become decisive.
5. **Polyhomogeneous expansion at the apex** (missing input 1): requires solving the radial side for general coefficient behaviour rather than the point-interaction model; upstream of it sits avenue 1.

## Recommended disposition

Revise before integration; the payload may NOT be integrated as-is. F1 requires rewriting the headline claim and the payload sentence; F2, F3, F6 are payload corrections; F4, F5 are script corrections the researcher must make (I am read-only w.r.t. the scripts). F7–F10 are wording corrections. The underlying mathematics that survives revision is solid, honestly produced, and the reproduction pack, certificate and .bak chain are all clean. If the round-2 corrections verify, the proposed integration ordinal is 150 (accepted counter 7; full scan due at 153).

## Corrected snippet

No new physics is needed for corrections 1–3 and 5; correction 1 explicitly marks the Hardy inequality as an external classical input (extra assumption stated).

1. (F1 + F8 — payload obstruction sentence; replaces "so the form is unbounded below exactly for \(\lambda>1/4\), that is \(\mu^2<0\); since \(\sigma<0\) creates \(2n\) negative angular modes, attractive uniform data admit no bounded-below extension in this model."):

```latex
so the form is unbounded below for \(\lambda>1/4\), that is \(\mu^2<0\) (for \(\lambda\le 1/4\) it is bounded below by the sharp one-dimensional Hardy inequality). For \(\tau=1\) and any \(\sigma<0\) the branch equation \(T(\mu)=2\) has exactly one root at \(\mu=\mathrm{i}\nu\) with \(\tanh(\nu\pi/2)=|\sigma|/(2\nu)\), so \(L_J\) has a negative angular eigenvalue, the radial form in that sector is unbounded below, and attractive uniform data with \(\tau=1\) admit no bounded-below extension in this model; for \(\tau\neq1\) the number of negative angular modes depends on \((\tau,\sigma)\) and can be zero.
```

2. (F2 — payload direction fix; optionally add "below" to the opening sentence as well):

```latex
the locality assumption for coefficients that jump across the slice, stated below in this section
```

3. (F3 — zero-mode sentence; restructure so the formula stays under the τ=1 case):

```latex
and \(T(0)=2+\sigma\ell\) lifts the zero mode except at the isolated values of \(\sigma\) where it equals a branch target
```

4. (F4 — script correction, researcher-applied; R3a docstring, regime-table entries and check label): delete "is a unitary … Hence the bottom of the radial spectrum is EXACTLY mu^2" and the "bottom mu^2" regime-table entries; replace with: "The substitution \(u(r)=r^{1/2}g(\log r)\) is unitary from \(L^2((0,\infty),dr)\) onto the weighted space \(L^2(\mathbb{R},e^{2x}dx)\) and transforms the radial quadratic form into \(\int(|g'|^2+(1/4-\lambda)|g|^2)\,dx\) up to a total derivative; it is an equivalence of forms, not of the eigenvalue problem. The bump family shows the transformed form is unbounded below for \(\lambda>1/4\)." Rename the R3a label from "unitary equivalence" to "form equivalence (Liouville map)".

5. (F5 — ratio formula, proposal text and script R3d–f):

```latex
\frac{Q[g]}{\|u\|^2} = e^{-2X}\,\frac{\pi^2/(2W)-(\lambda-1/4)(3W/8)}{\int e^{2y}|g(y)|^2\,dy} \;\longrightarrow\; -\infty \quad (X\to-\infty)
```

unchanged in conclusion: the ratio tends to −∞ iff the bracket is negative, since the weighted denominator is bounded by \(e^{2(X+W)}\|g\|^2\).

---

Persisted gatekeeper artifacts (all in `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\235-b-nonblock-h2-locality-proof\`): `gatekeeper-r1_spectrum_rerun.txt`, `gatekeeper-r1_radial_rerun.txt`, `gatekeeper-r1_cert_output.txt`, `gatekeeper-r1_probe_negative_modes.py`, `gatekeeper-r1_probe2_fem_and_touch.py`, `gatekeeper-r1_probe3_tau_ne_1_fem.py`, `gatekeeper-r1_probe4_validate.py`, `gatekeeper-r1_probe3_output.txt`, `gatekeeper-r1_appH-spliced.tex` (1,356,967 B, sha1 `6ebfb12d1fc2058916c7a9e11d9979c12589ab43`). My working copies of the probe scripts also remain under `C:\Users\redgi\Projects\namcg-lab@gpu\scratch\gk235\`. No manuscript, proposal, journal or verification-script file was modified; no git write command was run.
