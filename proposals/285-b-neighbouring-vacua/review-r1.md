VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: none | PROGRESS: first | OPEN: 0/2

## Verdict
The mathematics checks out: the Gaussian first law, the derivation of the Herzog-Nishioka term and the bounded B-β statements are all correct. Two wording fixes are still required. First, the flat-space free-scalar result is moved into `eq:HD-boost` and the matrix-defined G without saying the link is only by form. Second, the c_ent = c_T remark asserts more than the argument supports and is not tiered.

## Source reading
Digest + targeted reads. This is not a full-scan item: no definition, assumption, scope or status changes, and the next 3(a) scan is due at ordinal 202.

Digest status: my `make_digest.py --check` printed `DIGEST STALE (head changed)`. The working tree now has no uncommitted changes under `chapters/` or `bib/` (HEAD ac7fd36), and the live pins match after re-hashing: appH 0c35d10d…/1594128, bib 2773ecfe…/45195. So the staleness only reflects the new commit, not a content change.

Read in full:
- appH L2311–2347 (B ledger label and Missing step);
- appH L3740–3976:
  - the "Entropy" defect passage;
  - the "three terms" paragraph, including the "Classical configurations" guard L3805–3816;
  - the item-270 configuration-dependent coefficients paragraph;
  - the item-273 Adler–Zee paragraph;
- appH L4792–4816 ("Which first law is established" and the anchor);
- appH L4900–4928 (replica prescriptions and contact terms, Herzog-Nishioka bookkeeping);
- ch06 L60–90 and L165–260 (`ass:EE`, `eq:HD-boost`, `eq:first-law`);
- appB L130–150;
- ch17 L115–147;
- ledger ## 270, 271, 195–198;
- `reports/sme-scout-20261226-1600.md`, B-α and B-β.

No unreadable files.

## Claim under review
The package adds one appH paragraph containing four things:
- **(i) Lemma G:** dS_D = ½Tr(h dΓ) for faithful Gaussian families on a finite-mode algebra, independent of the mean.
- **(ii) Linearity:** a split h = h₁ + h₂ adds nothing to dS_D. So the boundary terms of Herzog-Nishioka and Arias-Blanco-Casini-Huerta do not contradict the first candidate, live L3799–3803: "the reduced states of these vacua contain no further term of order \(\LUV^2\)".
- **(iii) Herzog-Nishioka term for the flat half-space free scalar:** H = 2π∫x T^ξ₀₀ + 2πξ∮φ².
- **(iv) B-β bounded statement:** a constant isotropic b₂ gives c → c + b₂; a b₂ that depends on the value of ω falls in the item-270 class.

It also adds one bib entry.

Original target (appH Missing step): derive δS_D = 0 at fixed volume for allowed variations of the tensor block from the microscopic dynamics, with the area term tied to the emergent metric.

Problem B, verbatim from the problem-ledger appendix: "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. The first-law identity is established, but the stationarity condition for the tensor block is not derived." ch17 agrees ("CRITICAL PATH; OPEN"); no discrepancy.

## Checks performed
**Reproduction pack**
- `verify_285.py` (defaults): `ALL 285 CHECKS PASSED`, output identical to `verify_285.out` (CR-normalised diff).
- Off-default run (`C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\v285_off.py`): seed 9137, m ∈ {0.07, 0.2, 0.55, 2.0}, bump width 2.7, d ∈ {1, 5, 11}. All checks pass:
  - V1 max rel 3.7e-07; teeth 1.00, 1.55e-02, 2.00;
  - V2 families with |dS| > 1e-4 at rel 3.5e-05.
- `payload_kit.py selftest`: `SELFTEST PASS (23 positive controls fired)`.
- `make_payload_r1.py`: output identical to `make_payload_r1.out`. CLEAN, all controls FIRED (backslash-survival, status-vocabulary), PRE/INS/POST as in the pack.

**My own POST computation (without the kit)**
- appH anchor count is 1, at PRE L4814, inside `\section{Problem B…}` (L2311–5577).
- appH POST e320532e46cce323eb11864dd3e5dce681c96ecb / 1599665. Matches.
- Payload 9bc80d93…/5537 B: 62 CRLF, 0 bare LF, 0 non-ASCII.
- bib POST 9990907df1522911e2f183348a5952bd762ed188 / 45613 (PRE + `\r\n` + entry). Matches.

**Cert** (out of repo)
- rc=[0,0,0,0]; 0 undefined, 0 multiply defined; bibtex 0.
- `Overfull hbox: total 0, > 2.0pt 0`; 651 pages; both probes = 1.
- diff-check control FIRED; `CERT PASS`.

**Independent re-derivations**
1. **Lemma G.** Single mode: ρ ∝ e^{−ε(x²+p²)/2} gives ν = ⟨n⟩ + ½ = ½coth(ε/2), so ε = 2arccoth(2ν). s′(ν) = ln((2ν+1)/(2ν−1)) = ε.
   - ⟨½(r−r̄₀)ᵀh(r−r̄₀)⟩ = ½Tr(hΓ) + ½dᵀhd. The antisymmetric iJ/2 part drops because h is symmetric. So the mean enters only at second order.
   - Γ = ½⟨{·,·}⟩ is the convention with vacuum ν = ½. It agrees with `ass:EE`'s fixed-algebra identity.
   - Independent numerical check without Williamson: h = 2iJ·arccoth(2iΓJ) as a matrix function (logm). Over n ≤ 7 the first law holds to 1.2e-07 relative.
2. **"Boundary terms only redistribute" (prompt item 2).** This is linearity of ½Tr(h dΓ) together with the hypothesis that the order-\(\LUV^2\) part of S_D is c A_G as a function of background and ball.
   - The hypothesis is stated in the manuscript, not read in. Live L3799: "If the local expansion holds for every background of the family and every ball, …", repeated in the closer L3827–3828 ("with, for the first candidate, the local expansion for every background of the family and every ball").
   - "L3766" in the proposal is pre-integration numbering.
   - Herzog-Nishioka's ξ-independent entropy is consistent with this.
3. **Herzog-Nishioka term.** T^ξ_μν ⊃ ξ(η_μν□ − ∂_μ∂_ν)φ² in signature (−,+,+,+).
   - Sign check: the massless trace is −(∂φ)² + 3ξ□φ² = (6ξ−1)(∂φ)² on shell, so the sign is right.
   - 00 component: ξ(−□ − ∂₀²)φ² = −ξ∇²φ².
   - 2π∫x T^can = 2π∫x T^ξ + 2πξ∫x∂ₓ²φ²; the transverse Laplacian integrates to zero.
   - ∫₀^∞ x g″ = [xg′]₀^∞ − [g]₀^∞ = g(0).
   - Result: H = 2π∫x T^ξ₀₀ + 2πξ∮φ². Correct. The discrete version (V4: Σ j Δ²g_j = g₀ − M g_{M−1} + (M−1)g_M, no weight outside D) is exact.
4. **B-β.** ∮b dA_G with constant ⟨b⟩ = b₂ is a constant-coefficient area term, which simply rescales the defect. This is already implied by live L3964–3967 ("Every area term with a constant coefficient contributes a multiple of the same change … a further area term cancels this remainder only by making the total area coefficient zero").
   - A b₂(ω-value) that does not depend on the normal is exactly the item-270 hypothesis (L3839–3840).
   - Neighbouring-vacuum families are "vacuum-map covariance changes" in the item-271 class; no new no-go is claimed.
   - Normal-dependent densities are correctly excluded; they are in the 270 closer's "not covered" list (L3884–3885).
   - Nothing re-attempts an in-class route.
5. **Order counting.** In 4D, ⟨φ²⟩ ~ Λ² − (m²/16π²)ln(Λ²/m²) + …, so the mass derivative is O(ln Λ), lower order. This is standard (input-tier, labelled as such).
   - The 1+1 check (−0.08006 vs −1/4π, 0.6%) tests a log-divergent 2D quantity. It does not test the 4D \(\LUV^2\) counting; it is an illustration only.
6. **Contact counterpart.** The sign is consistent with live L4926: the Herzog-Nishioka term shifts the entropy by +2πξA⟨φ²⟩, opposite to the contact −2πξA⟨φ²⟩.

**Citations**
- `citecheck`: AriasBlancoCasiniHuerta2017 VERIFIED (doi ok; arxiv ok); HerzogNishioka2016 VERIFIED. It is already in the bib (L547) and cited at L4926, L4928, L4969.
- The issue number 6 is confirmed by Crossref (vol 95, issue 6, art. 065005), so the inferred value is correct.
- Crossref authors are "Raúl E. Arias, David D. Blanco". The bib form without initials is acceptable.
- arXiv abstracts checked:
  - Arias-Blanco-Casini-Huerta: "in d ≥ 3 the local terms … cannot be built solely from the stress tensor", with a free-scalar classification.
  - Herzog-Nishioka: a boundary term in the modular Hamiltonian, flat space, planar interface.
- Paper bodies: not independently verified.

**Line refs, labels and prose**
- `eq:first-law`, `eq:HD-boost` (ch06), `eq:Smatrix` (ch03) and `ass:EE` are each defined once.
- The three paragraph pointers resolve to existing titles; "replica prescriptions against published contact-term treatments" is at L4923.
- No new labels, no process language, one closer.

## Findings
**M1 (major). Location:** payload paragraph 2, "With \(T^{\xi}\) in the place of \(T^{\mathrm{op}}_{\mu\nu}\), the boundary term belongs to \(H_{\mathrm{area}}\) …", plus "a regulator tied to the metric" and "When the region follows the metric".
- **Finding:** a flat-space, external free-scalar result is placed in `eq:HD-boost`. That formula is written for condensate fluctuations on the emergent metric. The placement is stated as fact, and "the metric" is ambiguous between the external flat background and G.
- **Reason:** CLAUDE.md rules 3 and 6, and the emergence directive. Live L4926 already records that "the operators here have no independent \(\xi\)" and that such identifications are "by the form of the coefficient". The closer says the boundary terms of `eq:Smatrix` are not computed, but the body does not tier the placement.
- **Required action:** mark the `H_area` placement as by the form of the terms. Name the background metric of the comparison as the external flat one. Add that the operators of `eq:Smatrix` carry no independent ξ. See the snippet below.

**M2 (major). Location:** payload paragraph 3, final sentence: "What such a term changes is the coefficient of \(\delta A\) that is compared with the induced coefficient when the first law is written with the field-equation stress."
- **Finding:** it is unclear what "such a term" refers to: the counterfactual b₂ term, or the boundary term in general. The c_ent = c_T link is stated without a tier.
- **Reason:** what is supported is that, with the first law written using the field-equation stress, the boundary term moves part of c δA_G between the term with ξ^ν and the area term. That area coefficient is the one compared with c_T in the Adler–Zee paragraph. This is an identification by form, and the matrix operators do not supply it (prompt item 5). The claim is F-gated (D3).
- **Required action:** merge it into the preceding "only the division …" sentence with an explicit "by the form of the terms" and a pointer to the Adler–Zee paragraph, as in the snippet.

**m1 (minor). Location:** "the Bisognano--Wichmann theorem gives \(H_D^{(0)}\) as \(2\pi\) times the integral of \(x^1T^{\mathrm{can}}_{00}\)".
- **Finding:** Bisognano-Wichmann identifies the modular operator with the boost. The canonical one-sided density is the standard formal form, fixed by the ξ-independence of the algebra and the state. The theorem itself does not pick the density.
- **Required action:** reword as in the snippet, and also state that the transverse derivatives integrate to zero.

**m2 (minor). Location:** "a part of the form of the \(\xi\)-term of Equation~\eqref{eq:first-law}" and "between a \(\xi\)-term and an area term".
- **Finding:** notation clash. ξ here is the Killing vector ξ^ν, while the same paragraph uses ξ as the curvature coupling. Live L3793 writes "the term with \(\xi^\nu\)".
- **Required action:** use "the term with \(\xi^\nu\)" in both places.

**m3 (minor). Location:** "it would change the coefficient of the defect from \(c\) to \(c+b_2\), which vanishes only if \(c+b_2=0\)".
- **Finding:** tautological, and it restates L3964–3967 without pointing to it.
- **Required action:** reword as in the snippet.

**m4 (minor). Location:** "for regions other than half-spaces, in dimension three and higher".
- **Finding:** for balls in a CFT the modular Hamiltonian is built from the stress tensor, so "other than half-spaces" overstates the attribution. The abstract supports "general regions, d ≥ 3".
- **Required action:** write "for general regions in spacetime dimension three and higher".

**m5 (minor). Location:** payload closer.
- **Finding:** the c / b₂ statements also rely on the defect paragraph's setting (balls, Poisson limit, local expansion), but the closer names only finitely many modes and Bisognano-Wichmann.
- **Required action:** add the setting clause, as in the snippet.

**m6 (minor; record only). Location:** `verify_285.py`.
- **Finding:** the V4 docstring describes a lattice Bisognano-Wichmann split that the script does not implement. V3's first assertion is tautological (`dK_ref = 0.0` hard-coded; `S_of(G0)-S_of(G0)`). The claims involved are analytic and I re-derived them, so this is not blocking.
- **Required action:** fix the docstring in r2.

## Scope of what is established
**Exact or established**
- Lemma G for faithful finite-mode Gaussian families, independent of the mean. This is the ledger's fixed-algebra identity made explicit, not new as an identity.
- Linearity: a split of h never adds to dS_D.
- The flat half-space free-scalar identity H = 2π∫x T^ξ₀₀ + 2πξ∮φ², taking the canonical-density form of Bisognano-Wichmann.

**Conditional**
- The first candidate (L3799–3803) is consistent with the Herzog-Nishioka and Arias-Blanco-Casini-Huerta boundary terms, under its own stated local-expansion hypothesis. No PRIOR-CLAIM-ERROR and no M3.
- Isotropic boundary densities with constant or ω-value coefficients reduce to c → c + b₂ (already L3964–3967) or to the item-270 class. This is not a new no-go.

**By form only**
- The boundary term as the modular counterpart of the recorded contact.
- Its bearing on the area coefficient compared with c_T (F-gated, D3).

PROGRAMME-CONDITIONAL. Nothing is DERIVED. **Problem B remains OPEN.**

Significance: modest but legitimate. It answers the scout's possible-conflict flag honestly (no conflict) and records the modular-side term that the normal-dependent route needs.

**Open relaxations, ranked**
1. Boundary operators of K_ref for the fluctuations of `eq:Smatrix` on the matrix-defined G, especially second-derivative improvement terms t^{ij}∂_i∂_jφ² that give normal-dependent ∮t^{nn}φ². These are outside the isotropic 270 class; this aligns with 270 relaxation 3 and 271 relaxation 2. It is within the core and not A-gated as a computation.
2. Edge and contact boundary terms of the tensor and connection blocks (Kabat / Donnelly-Wall type) restated on G. These feed c_ent = c_T and are F-coupled.
3. Arias-Blanco-Casini-Huerta extrinsic-geometry local terms for the curved boundaries of small balls.
4. Interacting or non-Gaussian corrections to K_ref beyond the item-271 V2 loop ordering, and non-pointwise terms (271 relaxation 3).
5. Failure of the local expansion itself. This is the only way the first candidate could fail, and it is untested here.

## Recommended disposition
Revise (r2): apply M1, M2 and m1–m5, regenerate the payload, and issue a new cert. No new physics is needed. The bib entry can be integrated as is.

## Corrected snippet
No new assumptions. Each item is a verbatim replacement inside `payload_src_r1.tex`.

(a) m2, paragraph 1:
`a part of the form of the \(\xi\)-term of Equation~\eqref{eq:first-law}` → `a part of the form of the term with \(\xi^\nu\) of Equation~\eqref{eq:first-law}`

(b) m1, paragraph 2:
`the Bisognano--Wichmann theorem gives \(H_D^{(0)}\) as \(2\pi\) times the integral of \(x^1T^{\mathrm{can}}_{00}\), where the canonical tensor does not depend on the curvature coupling \(\xi\).` →
`the Bisognano--Wichmann theorem identifies \(H_D^{(0)}\) with \(2\pi\) times the boost generator, written in canonical form as the integral of \(x^1T^{\mathrm{can}}_{00}\); the coupling \(\xi R\phi^2\) vanishes on flat space, so neither the state nor the algebra, nor this canonical tensor, depends on \(\xi\).`

and `\(\int_0^\infty x\,\partial_x^2(\phi^2)\,\mathrm dx=\phi^2|_{x=0}\) for fields that decay, so` → `\(\int_0^\infty x\,\partial_x^2(\phi^2)\,\mathrm dx=\phi^2|_{x=0}\) for fields that decay, while the transverse derivatives integrate to zero, so`

(c) m4: `for regions other than half-spaces, in dimension three and higher,` → `for general regions in spacetime dimension three and higher,`

(d) M1: `With \(T^{\xi}\) in the place of \(T^{\mathrm{op}}_{\mu\nu}\), the boundary term belongs to \(H_{\mathrm{area}}\) in Equation~\eqref{eq:HD-boost}.` →
`Read by the form of the terms, with \(T^{\xi}\) in the place of \(T^{\mathrm{op}}_{\mu\nu}\), the boundary term belongs to \(H_{\mathrm{area}}\) in Equation~\eqref{eq:HD-boost}; the operators of Equation~\eqref{eq:Smatrix} carry no independent \(\xi\).`

`constant for a regulator tied to the metric` → `constant for a regulator tied to the background metric of this comparison`

`When the region follows the metric,` → `When the region varies with that background metric,`

(e) M2 + m2, paragraph 3: replace `and only the division of that change between a \(\xi\)-term and an area term depends on the choice of the stress.` with
`and only the division of that change between the term with \(\xi^\nu\) and the area term depends on the choice of the stress; with the stress of the field equation, that division fixes, by the form of the terms, the area coefficient compared with \(c_T\) in the paragraph on the Adler--Zee split of the induced coefficient.`

and delete the final sentence `What such a term changes is … with the field-equation stress.`

(f) m3: `it would change the coefficient of the defect from \(c\) to \(c+b_2\), which vanishes only if \(c+b_2=0\);` →
`it would change the coefficient of the defect from \(c\) to \(c+b_2\) and would cancel the defect only by making that total coefficient zero, as for the further area term of the paragraph on the Adler--Zee split;`

(g) m5, closer: `These statements are exact for finitely many modes and faithful Gaussian states, and they use` →
`These statements are exact for finitely many modes and faithful Gaussian states; those on \(c\) and \(b_2\) are for the setting and the local expansion of the paragraph on the \(\LUV^2\) defect as a first-law term; and they use`

Re-run the generator and the cert after the edits; long inline math must stay clear of the 2pt threshold.

Files:
- `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\285-b-neighbouring-vacua\proposal-r1.md`
- `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\285-b-neighbouring-vacua\verify_285.py`
- `C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\v285_off.py`
- `C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\indep.py`
- `C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\mypost.py`
