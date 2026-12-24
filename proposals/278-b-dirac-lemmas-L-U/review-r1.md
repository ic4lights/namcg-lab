VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: RESEARCHER-DECISION | PROGRESS: first | OPEN: 0/1

## Verdict
This verdict is provisional until the ordinal-192 full scan is done. Lemma L, (U1), (U2) and the explicit R3 remainder check out. (U3), the bound on the second-order remainder of the first variation, is not established by the stated factorisation. The payload also says "No insertion then acts on the range of another" for the second-order terms, and that is false. So the "written out" wording must be limited to what is actually proved, unless a valid (U3) argument is supplied.

## Source reading
- **Mode:** digest plus targeted reads. This is the math/repro pass only. The ordinal-192 literal 3(a) full scan (manifest `scratch/gk278/manifest-sha1.txt`, 31 entries) will be done in five separate passes and is not claimed here.
- **Digest:** `make_digest.py --check` printed DIGEST CURRENT. That is not evidence of freshness on this dirty tree, so I re-hashed the live appH: `c2bc9e9f45bbe4480d0aa74c5e59d8960c5b0ca5`, 1,567,674 B. This matches the PRE pin.
- **Read in full:**
  - appH L2200–2236 (ledger label and Missing step);
  - item 275, L3969–4062 (key parts);
  - item 277, L4063–4168, and the anchor at L4169;
  - the scalar G₀ = 0 passage at L3030–3060, checked for consistency;
  - ch17 L121–135.
- **Also read:** proposals/277 review-r1 and review-r2 (the relevant findings and avenues) and the R4 section of reports/sme-scout-20261223-0930.md.
- No files were unreadable.

## Claim under review
- **Claim:** Lemmas L and U of item 277 are written out with explicit constants, uniform in τ, the cut-off, s ≤ s₀, δ/√s and |a| ≤ ½. This gives:
  - T_n = (n²−1)/(6n)·A_G/(4πs) + O(nκ²A_G) + O(n√s) + O(1) + O(s⁻¹e^{−δ²/Cs});
  - the R4 remainders;
  - no s⁻¹ ln s term;
  - the 1/(1−2|a|) growth placed outside Lemma U.

  The manuscript change is two in-line replacements in the item-277 paragraph plus one new paragraph.
- **Original target (Problem B):** derive δS_D = 0 from the microscopic dynamics, together with the area term. This package is a sub-lemma of the item-277 → item-273 supply chain.
- **Current ledger label, verbatim:** `Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL.` ch17 reads "CRITICAL PATH; OPEN." No discrepancy. The package proposes no label change.

## Checks performed
**Reproduction pack (direct)**
- normal_model, fps_tail, klp_teeth and constants_cells were all re-run. Each output is byte-identical to the saved `*_out.txt` after CR normalisation, and each prints ALL PASS.
- make_payload_r1.py was re-run. Its output is identical to the saved output, with 27 CTRL-FIRED lines in total (the 23 kit controls plus the own guards) and `POST recomputed by slicing: OK`.
- `payload_kit.py selftest`: SELFTEST PASS, 23 controls.
- **Independent POST:** my own script applied the two replacements and spliced the payload before the anchor. Each old span and the anchor occur exactly once. Result: `b205f734c5a4603f3259b54cd26bc0c78122e87b`, 1,576,223 B, with Δ = 15 + 33 + 8,501. The payload is ASCII, has 103 CRLF and no bare LF, and ends in a blank line, so the blank line before the anchor is kept. "sketched" occurs 0 times after the edit.
- **Out-of-repo certificate:** CERT PASS. rc = [0,0,0,0]; 0 undefined or multiply-defined references; 0 Overfull hbox; 641 pages; all 4 probes hit; the diff-check control FIRED.

**Off-default checks (my own script, scratchpad)**
I ran a ∈ {0.003, 0.01, 0.04, 0.25, 0.4999} over z ∈ [1e-8, 30]:
- max S = 1.000000000000;
- max z^aE_a/(2^a/Γ(1−a)) ≤ 0.99999998;
- E_a = (2/π) sin(πa) e^{−z}K_a(z) is confirmed to 1e-12;
- c_E = 1.0039569 at a = 0.06699;
- the moments k = 0, 1, 2 of E_a are bounded as a → ½ (for example 0.4999, 0.282, 0.250), while Γ(½−a)/2 = 4999.7 at a = 0.4999.

**Re-derived by hand**
- **(C1):** ‖γ·η‖ = |η|, and ‖1+τM‖ ≤ 1/(1−κδ).
- **(C2):** (1−α)‖(1−K_prod)w‖ ≤ (1+C₀)‖(1−K_τ)w‖. With ‖(1−K)w‖² = ⟨w,(1−K²)w⟩ for skew K, the form comparison and operator monotonicity of the inverse give (1−K_τ²)⁻¹ ≤ b²(1−K_prod²)⁻¹.
- **(C3):**
  - The diagonal 2S + E_a is exact. The less-singular critical pair (r^{−a}, r^{1−a}) reverses only I_a → I_{−a}.
  - The reflection-formula step holds, and z^aK_a is decreasing because (z^aK_a)′ = −z^aK_{1−a}.
- **Diamagnetic question (asked explicitly):** the inequality does **not** hold for the Dirac square with the less-singular extension (the diagonal reaches 15.6 times free). The proposal applies it only to the componentwise-regular (Friedrichs AB) part, which is legitimate: it follows from Kato domination on ℝ²∖{0}, and a point has zero capacity in 2D. The reversed order is bounded separately. The step-7 use off Σ is also legitimate. There the IMS cut-off puts ζw in the form domain of the Friedrichs operator on ℝ⁴∖Σ, which a codimension-2 set does not affect.
- **(C4):** the sphere bound 4πt k_t ≤ x + 3/2 + 3(x/2e)^{1/2} ≤ 3(1+x) holds.
- **(C5):** I checked ‖φR‖₆⁶ = Tr((φ(1−K²)⁻¹φ)³), the Weyl/min–max domination, ALT with r = 3, (1−K²)⁻³ = ½∫t²e^{−t}e^{tK²}dt, the r^{−2|a|} integral being bounded for |a| ≤ ½, and the IMS identity with cross term 2Re⟨Kw, c(d Σζ²/2)w⟩ = 0. θ = (1+v²L²)⁻¹ follows from q ≥ max(‖w‖², ‖w‖² + X − v²L²‖w‖²). The min–max transfer, including the non-injective case, is sound.
- **(C6):** [R,φ] = R c(dφ) R. I re-expanded φ₀R³ and got the same four terms. Hölder gives (1+vL)²m³.
- **(C7) / Lemma L:** I checked the uniqueness argument via the C₀ group, the S₂·B·S₂ tail with M = 6, and the e^{−R²/16θ} rate (the support of 1−ψ is |t| ≥ R/2). The exponent 2304 = 16·12² is right.
- **Weak Duhamel (D1):** the derivative needs e^{iσA₀}w ∈ Dom(A_τ) = 𝒟, which holds. The sign is correct, and so is the extension to w ∈ L² for y ∈ 𝒟.
- **§4 trace identity:** Tr(h∂h) = Tr(iχW h h′(A)) leads to 2Tr(χW K e^{K²}).
- **Assembly:** (U1) with W_even gives κ²A_G + κ|∇𝔨|A_G√s. (U2) gives (ε + s|∇𝔨|)²A_G/s = O(κ²A_G) + O(√s).
- **Adjacency audit of Step 4:** I enumerated every term of the F = P·F₂·P split.
  - **First order (U2):** every term passes. B gets P_τ through cyclicity with φ², and the insertion gets F₂ or P through bridging. Two localised HS factors need one more cell partition between heat factors plus finite propagation of the unitaries. That is not written, but I checked it goes through.
  - **Second order (U3):** this fails; see F1.
- **Scale invariance and counter-model:** the dimension of c₋/c₊ is L^{2a}. At small t the r^{−a} solution dominates, so the limit is a and the correction is ~(t/L²)^a. This matches the K1 output and the fitted 0.312.

**Cross-file and citations**
- The O(1) of item 277 (L4121, L4132) is consistent with O(nκ²A_G) + O(n√s) + O(1) at fixed κ, A_G and n. No earlier statement becomes false through R3.
- The scalar passage (G₀ = 0 by scaling, L3051) is consistent with the SI mechanism.
- No citations or bib change. KLP/FMPS are not cited, and I did not verify them independently.

## Findings
1. **Severity: major. Location:** proposal §3 Step 4 and the "(U3) is the same argument" line; payload *Insertions* ("this is iterated at second order. No insertion then acts on the range of another", "with the analogue for two factors w_W"); payload *Remainders* ("The same holds for \hat V"); Edit 2.
   - **Finding:** the adjacency claim fails at second order. In the trace, B always sits between the two outer slots P. Five of the six types of second-order term leave an insertion, or B, with no heat factor next to it:
     - (Δ²P)F₂P gives B·U·χW₁·U·χW₂·U·F₂P, so χW₁ has no smoothing;
     - PF₂(Δ²P) has the mirror-image defect;
     - (ΔP)F₂(ΔP) leaves B with no smoothing on either side;
     - (ΔP)(ΔF₂)P and P(ΔF₂)(ΔP) put two insertions next to each other, separated only by unitaries.

     Only Δ²F₂ in the middle slot works. In the failing terms one insertion acts on the range of another, which needs exactly the domain-regularity lemma (χW: Dom(K²) → Dom(K)) that the proposal says it avoids.
   - **Reason:** (U3) is used only in R4(c), for the O(1) first-variation remainder with data smooth on the base. R3 uses only (U1) and (U2). With (U1) and (U2) alone, R4 gives O(s^{−1/2}): the whole difference is bounded by Σ w_V̂ w_W ~ (A_G/s)ε. This still leaves the coefficient of s^{−1}, which is what item 273 consumes, intact.
   - **Required action (RESEARCHER-DECISION):** choose one of two options.
     - (A) Supply and verify a factorisation for the second-order remainder in which B and each insertion have their own heat factor, or prove the domain lemma. This favours the item-273 chain, because it keeps O(1).
     - (B) Scope the claim, using the snippets below.
2. **Severity: minor. Location:** Edit 1, "are written out in the next paragraph".
   - **Finding:** the new paragraph records the estimates and their inputs. It does not write out the proofs.
   - **Required action:** say "are given in the next paragraph".
3. **Severity: minor. Location:** payload closer, "proved above for the sphere".
   - **Finding:** the payload states the sphere bound but does not prove it.
   - **Required action:** say "stated above for the sphere".
   - **H_geo decision:** naming it as an input in the closer is enough; no separate hypothesis environment is needed. For a fixed compact smooth Σ it follows from classical small-time and large-time heat-kernel facts, but it is not re-derived, so it stays an input.
4. **Severity: minor. Location:** payload sentence "A term in s^{-1}\ln s would need …".
   - **Finding:** it reads as a complete list of mechanisms, which is not proved. The exclusion follows from the O(1) bound itself.
   - **Required action:** reword it; see the snippet.
5. **Severity: minor (proposal text only).**
   - **Finding:** Step 2 and the (U2) part of Step 4 are at outline level for the cell bookkeeping. They need the extra partition between heat factors and the order in which bridging and localisation are applied. In (L-b), d_Q ≥ 4 should be d_Q ≥ 12 for the vR margin. The claim "∂_τh_τ bounded" needs heat Duhamel, not unitary Duhamel.
   - **Action:** write out one first-order term in full in r2. This does not block.

## Scope of what is established
- **Proved, given the named inputs (ALT, Löwner, diamagnetic for the Friedrichs AB part, and H_geo for non-spherical Σ):**
  - constants C1–C7;
  - Lemma L (L1, L2, L-a, L-b);
  - (U1) and (U2), uniform in a, τ, s ≤ s₀ and δ/√s;
  - R3 with explicit remainder O(nκ²A_G) + O(n√s) + O(1) + E_loc;
  - R4 with remainder O(s^{−1/2}), both for base-smooth and for doubled data;
  - no s⁻¹ ln s term in T_n;
  - (SI) for the less-singular extension;
  - 1/(1−2|a|) is not in Lemma U.
- **Not established:** (U3), and therefore R4's O(1) for base-smooth data. That remains at sketch tier.
- **Classification:** DERIVED within the PROGRAMME-CONDITIONAL class of item 277 (ass:dictionary, ass:emergent-op, ass:lorentzian). Problem B stays OPEN, CRITICAL PATH, PROGRAMME CONDITIONAL. This does not touch the stationarity step.
- **Avenues, ranked:**
  1. A valid (U3), which would restore O(1) in R4;
  2. finite-amplitude nonconstant backgrounds for the item-273 class, where L and U transfer to K-bounded perturbations;
  3. c_{−1/2} for L = 1 − 2N̂N̂ᵀ;
  4. H_geo for general Σ (low value).

## Recommended disposition
Revise (r2) using option (A) or (B). Then re-run the generator and the certificate: drop the "sketched removed" guard if option (B) keeps that word, and re-pin POST. The integrator's ledger and frontier wording must keep "at first order about the constant block" and must name the remaining (U3) caveat if option (B) is taken. The verdict is provisional pending the ordinal-192 full scan.

## Corrected snippet
Option (B). No new physics; no extra assumptions.

Edit 1, new text:
```
phase; the trace-norm estimates, from finite propagation speed and the local trace ideals of the resolvent, are
given in the next paragraph.
```
Edit 2, new text:
```
constant proper-time limits; the
trace-norm estimates of the localisation and of the remainders of the Duhamel expansion are those of the next
paragraph, with the inputs stated there, except the bound of the remainder of second order in \(W\) of the first
variation for data smooth on the base, which is sketched, not written out.
```
Payload *Insertions*: replace `which holds weakly on the common domain, and this is iterated at second order. No insertion then acts on the range of
another, and no time integral is singular.` with
```
which holds weakly on the common domain. In each term of first order \(B\) and the insertion are each adjacent to a
heat factor, so no insertion acts on the range of another, and no time integral is singular.
```
In the same part, end the second display with `.` instead of `,`, and delete `with the analogue for two factors \(w_W\).`

Payload *Remainders*: replace `The same
holds for \(\hat V\), where the dimension-one data and the Taylor remainders of the coefficients carry a factor
\(\sqrt s\) or \(s\).` with
```
For \(\hat V\) the product pairings and the terms of first order in \(W\) are bounded in the same way, the
dimension-one data and the Taylor remainders of the coefficients carrying a factor \(\sqrt s\) or \(s\); the
remainder of second order in \(W\) places two insertions next to each other, and these estimates bound it only by
\(O(s^{-1/2})\).
```
Replace `A term in \(s^{-1}\ln s\) would need … The first is
excluded by the Gaussian factor. The second does not arise, since no density is integrated pointwise and the bounds are
uniform as \(\lvert a\rvert\to\tfrac12\).` with
```
These bounds exclude a term in \(s^{-1}\ln s\). Such a term would arise from a relative density decaying like the
inverse square of the distance from \(\Sigma\), cut off at the tube radius, which the Gaussian factor excludes, or from
a density not integrable at \(\Sigma\), which does not arise, since no density is integrated pointwise and the bounds
are uniform as \(\lvert a\rvert\to\tfrac12\).
```
Closer: replace `proved above for the sphere` with `stated above for the sphere`, and change `They do not treat nonconstant backgrounds` to `They do not bound the remainder of second order in \(W\) of the first variation by \(O(1)\), and do not treat nonconstant backgrounds`.

After these edits the researcher must re-run the right-margin certificate.

Files: `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\278-b-dirac-lemmas-L-U\proposal-r1.md`, `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\278-b-dirac-lemmas-L-U\payload_src_r1.tex`, `C:\Users\redgi\Projects\namcg-lab@gpu\chapters\appH-microscopic-proofs.tex` (L4114–4168); my off-default check is `C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\gk278\offdef.py`.
