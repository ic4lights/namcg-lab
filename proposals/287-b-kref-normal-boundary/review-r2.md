VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: none | PROGRESS: improving | OPEN: 0/0

## Verdict
Snippets A–D and the Q1 wording went in verbatim (modulo whitespace) and nothing else changed. M1 and m1–m3 are closed. The mechanics and the cert reproduce exactly. One minor revision is still needed: the scope sentence names "joint rotations", but the Pf < 0 conclusion uses a reflection. As written, the sentence claims the result for the larger SO(4)-covariant class, where it has not been shown.

## Source reading
Digest + targeted reads. Live appH is 3aa45e0ba8ae645d9308567a0eee02d87d2afe94 / 1607401, which matches the dispatch pin. PRE is unchanged since r1, so the targeted reads of review-r1 still stand.

Read in full this round:
- `review-r1.md` (sha1 f88babab…, which matches the generator's pin);
- `proposal-r2.md`;
- `payload_src_r1.tex` and `payload_src_r2.tex`;
- the `make_payload_r2.out` output.

No full scan. No definition, assumption, scope or status passage of the manuscript changes, and the next 3(a) scan falls at ordinal 202 (this is ordinal 201). No file was unreadable.

## Claim under review
The claim is unchanged from r1 and is a bounded obstruction. Take normal-dependent boundary densities ∮Y(u,m,u,m)dA_G that are pointwise in ω, quadratic in u∧m, and jointly O(4)-covariant. Under constant-block stationarity they reduce to c → c + κ(ρ)/3, which is the item-270 class.

The target is the "further first-order contribution" required by the ℓ²_UV-defect paragraph, inside Problem B's Missing step.

Problem B, verbatim: "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL." No change is proposed.

## Checks performed
1. **Diff r1 → r2.**
   - A word-level diff shows changes only at Q1 ("\(G\)" → "the background") and at snippets B, C, A and D.
   - My own script took the four Replace/with pairs from the pinned review-r1, normalized whitespace, and applied them plus Q1 to r1. Each original occurs exactly once, and the result equals r2: **True**.
   - The scope paragraph is unchanged.
2. **Q1 wording.** "Their variations with respect to the background" refers to all three presentations:
   - the matrix chart, with coefficients algebraic in Θ;
   - the scalar density, in ρ and G;
   - the Maxwell–axion form.

   Varying any algebraic background coefficient inside a first-derivative bilinear gives no ∂∂φ² term. The wording is **exact**, and stricter than "with respect to G". The later "with respect to \(G\)" in the χ-presentation sentence is correct there.
3. **M1 and m1–m3 re-verified in context.**
   - **A.** H3 is now an explicit "Let the density be covariant…". The stabiliser classification that follows is correctly conditional. **Closed.**
   - **B.** H1 is now posited ("Let such a term … be … whose part of that order is …"), and the following "its term of order ℓ²" parses. **Closed.**
   - **C.** I re-derived it.
     - u = G⁻¹k/|k|, so Ric_Y(u,u) = Ric♯(k,k)/G⁻¹(k,k).
     - At fixed k, stationarity gives δRic♯ G⁻¹ = Ric♯ δG⁻¹.
     - G⁻¹(k,k) is positive definite in 4 variables, so it is irreducible.
     - δG ≢ 0 and δG ∦ G, so G⁻¹ ∤ δG⁻¹.
     - Hence G⁻¹ | Ric♯(k,k), and Ric_Y = κG. **Closed.**
   - **D.** The entries are rational, and the rank condition is lower semicontinuous and Zariski-open on Pf > 0. The open set is non-empty (exact samples) and the restricted rank is ≤ 12 everywhere (review-r1, check 6). Continuity then gives f± = 0 on Pf > 0.
     - Pf < 0 follows by a joint det −1 element R: Pf → −Pf, ρ, G and the Yang–Mills term are covariant, and self-dual ↔ anti-self-dual, so f±(ω) = f∓(Rω).
     - This is valid under O(4) covariance, which snippet A now states. **Closed.**
4. **Scope sentence (special instruction 2).** See finding m4. "Joint rotations" appears once in the payload (source line 69) and never in live appH.
5. **Mechanics.**
   - `payload_kit.py selftest`: SELFTEST PASS (23 controls).
   - `make_payload_r2.py`: rc 0. The output is byte-identical to `make_payload_r2.out`, and every CTRL-FIRED line is present, including `snippet-verbatim`, `nothing-else-changed` and `long-inline` at max_inline = 92.
   - **My own POST.** The anchor `\paragraph{Replica insertion identity (conditional; not closure).}` occurs once, at PRE L4925, preceded by `\r\n\r\n`.
     - INS = CRLF(src) + `\r\n`, which is 70e6fd071322c9d72473c8eb1154c440e68f6db9 / 7727.
     - POST = 7105b9afb2784b8f45b0f96a962d27a682a05927 / 1615128.
     - There is no triple CRLF at the joins, the source is ASCII-only, and the longest source line is 138 (the `\paragraph` title).
     - All of this matches the pack. The on-disk artefacts hash identically after regeneration.
   - **Cert.** Scratch directory: `C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\gk287r2cert`.
     - rc [0,0,0,0]; 0 undefined and 0 multiply-defined references;
     - **Overfull hbox total 0, max 0.000pt**;
     - 655 pages, 4595234 bytes;
     - probes 1/4/1; diff-check control FIRED; CERT PASS. This matches `cert-r2.log`.
6. **Margin (special instruction 3).** The 92-byte inline in snippet C is acceptable. The binding test is the Overfull scan, which reports 0. The kit limit was raised for this payload only, and the long-inline control still fires at the new limit. The formula has natural break points at `=` and `\,`. Margin discipline holds.
7. **Labels and citations.** Only eq:Smatrix and ass:EE are used, and both exist. There are no new labels or citations. There is no process language, and there is one closer.

## Findings
- **m4 (minor; payload scope paragraph, source line 68–69).**
  - Finding: the sentence reads "…densities that are pointwise in the value of \(\omega\), quadratic in \(u\wedge m\) and covariant under the joint rotations, with the order counting…".
  - Reason: "rotations" ordinarily means SO(4), and the phrase is not defined elsewhere in the payload. Snippet A's hypothesis is the full O(4), and the Pf < 0 conclusion in snippet D uses a determinant −1 reflection. So the scope sentence states the result for SO(4)-covariant densities. That class is larger than what was proved: on Pf < 0, nothing is shown for densities that are SO(4)- but not O(4)-covariant.
  - The sentence is therefore not accurate as it stands. This is a scope precision fix, not a mathematical error.
  - Required action: apply snippet E, re-wrap that paragraph only, and regenerate INS, POST and the cert.
- **Earlier findings:** M1, m1, m2 and m3 are all closed. The optional cubic-term exclusion is still optional and does not block, since "the Yang--Mills term" carries it.

## Scope of what is established
This is unchanged from review-r1.

**Established**
- The quadratic Yang–Mills fluctuation density in the matrix chart is first-derivative and algebraic in ω.
- The χ-rescaling gives only an isotropic t ∝ G.
- A change of presentation adds nothing to dS_D.
- The stabiliser classification {scalar, γ°-Ricci, W₊, W₋}.
- The two universal constraint relations.

**Derived within the class (H1, H2, H3 = joint O(4), H5, H6)**
- Ric_Y = κ(ρ)G.
- f± = 0 on Pf > 0, by Zariski-openness and continuity.
- f± = 0 on Pf < 0, by reflection.

**Classification:** PROGRAMME-CONDITIONAL bounded obstruction. Nothing is DERIVED. **Problem B remains OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL.** No label change.

**Open avenues, ranked:**
1. Covariance-breaking regulator or cut data (relaxes H3). Because of m4, a density covariant only under SO(4) on Pf < 0 also falls under this heading; it is A-gated.
2. Covariance-changing state families. Settle the overlap with the 271 class first.
3. Gauss-law edge and contact terms. F-coupled.
4. Non-pointwise UV/IR terms (relaxes H1).
5. Extrinsic-curvature terms of the ABCH type.
6. Harmonics with l ≥ 4 (relaxes H2).

The proposal's C13 "carries over to A" remark is now correctly tiered as conditional on H1, H2, H5 and H6, not as a result about A. It stays out of the payload.

## Recommended disposition
Revise in r3: apply snippet E only (whitespace-insensitive, exactly once), re-wrap paragraph 4 only, then regenerate INS, POST and the cert. No re-derivation is needed. I expect to give ACCEPT if the r3 diff against r2 is exactly snippet E and the cert passes with 0 Overfull boxes. Integrator instructions and ledger wording will be issued at that ACCEPT.

## Corrected snippet
No new physics. It aligns the scope sentence with the hypothesis that snippet A already states.

**E.** Replace
`covariant under the joint rotations,`
with
`covariant under the joint transformations of \(\mathrm O(4)\),`

Files:
- `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\287-b-kref-normal-boundary\proposal-r2.md`
- `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\287-b-kref-normal-boundary\payload_src_r2.tex`
- `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\287-b-kref-normal-boundary\make_payload_r2.py`
