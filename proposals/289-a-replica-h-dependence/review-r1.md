VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: none | PROGRESS: first | OPEN: 0/0

## Verdict
The mathematics is correct: the reduction, the tuple identities, the relabelling, the numerical example and the dressed-cut statement all check out, and the reproduction pack reproduces byte for byte. One sentence needs fixing. It links the |θ0|/ℓ² suppression to "the higher-derivative corrections in Θ of Equation eq:dictionary", but eq:dictionary states no order for those corrections. The order should instead be anchored to a passage that actually computes it (Remark rem:ch3-moyal-check), so the text does not rest the result on the dictionary assumption.

## Source reading
Digest + targeted reads. `make_digest.py --check` printed DIGEST CURRENT. The tree is dirty only from accepted, uncommitted integrations; I did not use the digest for anchors and re-hashed appH directly (3552ebc1… / 1624534 B). Passages read in full:
- appH sec:status-A ledger label (L12-20);
- appH L2186-2425: the items 196, 198, 200 and 202 paragraphs and the Missing step;
- appH Jordan-cut paragraph, slice and area term (L3165-3215);
- ch03 eq:LUV-def (L117-125), ass:dictionary and eq:dictionary (L334-366), rem:ch3-moyal-check (L370-405), and L538-552 and L598-612;
- ch06 ass:EE (L71-82), sec:ch6-modular with def:rhoD (L120-170), def:allowed (L330-360);
- ch17 L675-720;
- the avenue and scope sections of reviews 284-r2, 286-r2 and 288-r2.

The payload adds one appH paragraph. Its 𝓜_f and 𝒥_f notation is explicitly local to that paragraph. It changes no definition, assumption, scope or status passage, so no full scan is triggered. There were no unreadable files.

## Claim under review
The claim is about first order about a Darboux tuple x, with the Euclidean kernel Q_X built from X alone (background gauge term about X, weights w, ξ=1):
- (i) The h-dependence of any datum F that is invariant under joint transport equals the response of a fixed cut to X ↦ X_χ, with χ = G_h − G_h'.
- (ii) J^{Y_h} − J^{Y_h'} = ε𝒥_s and J'_h − J'_h' = ε(𝒥−𝓜)_s, with s = θ0∂χ. These hold for any selection.
- (iii) The undressed cut is relabelled by 1+εs. Under B's area-term hypotheses plus edge-only dependence, the L_UV² term changes at first order (explicit example).
- (iv) For the dressed cut, h enters only through ε dF[(𝒥−𝓜)_s], which carries two more derivatives.

Original target: the sub-edge left open by items 198, 200 and 202, "whether replica traces or entropies of the cut depend on h".

Problem A (appH L16-17, verbatim): "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL. The general matrix-to-modular map remains unproved." The ch17 criterion (L712-714) is "Assumption~\ref{ass:dictionary} is derived, or the chains of the other items are re-derived without invoking it." The critical path at the current scope is A, B, C, D1, E, F, G-derived and N. No discrepancy found.

## Checks performed
**1. Reduction (re-derived).**
- Ĝ_h = −i k·KÂ/(kKk), so χ̂ = −i u·Â with u exactly as in item 198 (appH L2282).
- Y_h' = e^{−iεχ} Y_h e^{iεχ} to first order.
- With W = e^{−iεχ} and joint invariance: F(Q_X, Ad_W J Ad_W*) = F(Q_{W*XW}, J), and W*XW = e^{iεχ}Xe^{−iεχ}. Sign and normalisation are correct.
- Exactness holds under joint unitary covariance; first order enters only through W. Covariance of Q_X is exact because the kernel is built from X alone (finite-N A1 to 1e-14).

**2. Tuples (re-derived).**
- J^{Y_h} = 𝒥_{x+εθ0∂G_h} follows by linearity of 𝒥 in the symbol, which gives the raw difference ε𝒥_s.
- ad_G is a derivation of ⋆, so [ad_G, 𝒥_f] = 𝒥_{[G,f]⋆}.
- J'_h = Ad_U 𝓜_{σ_h} Ad_U*, with σ_h = x + εθ0(A − ∂G_h). Then 𝓜_{σ_h} + iε𝒥_{[G,x]⋆} = 𝓜_{x+εθ0A} + ε(𝒥−𝓜)_{θ0∂G_h}.
- (𝒥−𝓜)_f keeps the even Moyal terms; the n=2 term is −⅛θθ∂∂f∂∂, exact for deg ≤ 3. Signs agree with appH L2252 and L2292.

**3. Undressed cut.**
- J^{Y_h'} = (1−εs)(J^{Y_h}) − ε(𝒥−𝓜)_s, and 1_R∘(1−εs) = 1_{(1+εs)R}. The region is displaced by +εs, so A(h') − A(h) = ε δ_s A.
- First variation of a small 2-sphere in a flat 3-slice of ℝ⁴: ∫(tr_slice M − nᵀMn) = 4πr²·(2/3)tr_slice M = (8π/3)r² tr_slice M. The mean-curvature vector lies in the slice, so the normal (time) component of s drops out. Since div s = 0, tr_slice = −∂_t s^t. Confirmed.
- Example value, independent adaptive quadrature of the reduced 3D integral (my own script in the scratchpad): ∂₁s¹(0) = −0.018868 and area coefficient 0.15807. The pack's FFT gives −0.018874. This agrees to 3e-4 relative (the residual is plausibly the periodic-box tail of χ, which is not tested by C4's resolution-only convergence). The payload's four-digit −0.01887 is safe.
- Off-default teeth (my script):
  - c = (0, 0.8, 0, 0), h' = diag(1,3,1,1) gives +0.0828;
  - c₀ = 0.2 gives −0.01815;
  - h' → 5h' leaves the value unchanged (P_{cK'} = P_{K'});
  - c = 0 gives exactly 0.
- Tiering: (iii) is stated under B's area-term hypotheses plus edge-only dependence. Both appear in the payload.

**4. Dressed cut and the eq:dictionary identification.**
- The displacement cancels exactly at first order. The remainder is linear in ∂²s, so it is higher order in background derivatives whatever the UV weight of dF.
- Size: θ0²k²/ℓ², which equals |θ0|/ℓ² at k² ~ |θ0|⁻¹. That k is the cutoff L_UV ~ Θ^{−1/2} of eq:LUV-def, so the regime is the right one.
- This power count is legitimate and uses no dictionary premise. It matches the first correction Θ³∂³f∂³g of rem:ch3-moyal-check, which is of relative order Θ²k²/ℓ².
- However, eq:dictionary itself only says "plus higher-derivative corrections in Θ" and fixes no order. Attributing the order to it is therefore unsupported by its text and reads as leaning on the assumption. This is finding 1.
- The payload makes no claim that the remainder is negligible, and its closer says the data-level effect is not decided. The proposal-prose phrase "no selection principle is needed at this order" is not in the payload.

**5. B-gating.** (i) and (iv) use only kernel covariance, joint invariance and differentiability of F. No stationarity, ass:EE, proper-time limits or area formula enters. B enters only through (iii). The claim holds.

**6. Undecided items.** The closer states all of these as untreated:
- whether (𝒥−𝓜)_s changes the data;
- the kernel with gauge term about Y_h;
- the slice, momenta and restricted state on nonconstant backgrounds;
- Lorentzian data;
- orders beyond the first;
- the electric centre;
- identification with diamonds (ass:emergent-op);
- the dictionary;
- "close nothing in Problem~A".

**7. Reproduction.**
- `verify_289.py`: SUMMARY 0 failures, all 64 PASS. The key lines match the pack. Part A was read: teeth A3, A4b and A5 fire.
- Part E is a dimensional identity: k² = 1/θ is inserted by hand. It is not evidence about the data and is correctly labelled as an order estimate.
- `make_payload_r1.py`: all controls fired, backslash-survival CLEAN, PRE, INS and POST match the pack.
- `payload_kit selftest`: PASS (23 controls).

**8. Splice and certificate.**
- My own splice: PRE 3552ebc1bc3d6b6e88642783537b4ff11c4de7d0 / 1624534, anchor count 1. INS 7b735e1b… / 7306, ends CRLF CRLF, no bare LF, ASCII.
- My POST: 6b64faece744e4f2192e00b641e1d9cd12524989 / 1631840. This matches. The join after the item-202 closer is a single blank line.
- Cert: rc [0,0,0,0], 0 undefined or multiply-defined, Overfull 0 (max 0.000pt), probe 1, diff-check control FIRED, CERT PASS.

**9. Other checks.**
- Emergence: the metric used is G⁻¹ = ΘΘᵀ from the matrices, and nothing is made fundamental.
- No process language.
- One scoped closer; consecutive closers are not repeated.
- No citations or new labels.

## Findings
1. **Severity: minor (required).**
   - **Location:** payload (iv), sentence ending "the order of the higher-derivative corrections in \(\Theta\) of Equation~\eqref{eq:dictionary}."
   - **Finding:** It attributes an order to corrections that eq:dictionary leaves unspecified.
   - **Reason:** The power count is correct, but the only passage that actually computes that order is rem:ch3-moyal-check. Tying the suppression to the assumption's text invites a reading under rule 3 (closure by scope).
   - **Required action:** Apply the corrected snippet. Update `REFS` in the generator (eq:dictionary → rem:ch3-moyal-check, which is defined once, at ch03 L373), regenerate, re-cert and report the new INS and POST.
2. **Severity: minor (ledger guidance, not payload).**
   - **Location:** proposal L318, "H1 is decided for the dressed cut".
   - **Finding:** That wording overstates the result. Only the operator-level entry of h is reduced; whether (𝒥−𝓜)_s changes the data is undecided.
   - **Required action:** Use the ledger wording below.
3. **Note (non-blocking).** The FFT check C4 tests grid resolution only, not box size. Independent quadrature confirms the four printed digits.

## Scope of what is established
- **Exact:**
  - kernel covariance;
  - the joint-transport reduction (first order only through W);
  - the derivation identity;
  - the (𝒥−𝓜) formula for degree ≤ 3.
- **First order, selection-independent:** the raw difference ε𝒥_s and the dressed difference ε(𝒥−𝓜)_s.
- **Conditional:**
  - The area dependence of the undressed cut holds under B's area-term hypotheses plus edge-only dependence. The explicit value ∂₁s¹ = −0.01887 is verified.
  - The dressed-cut statement is conditional on the kernel about X and on the differentiability of F, both inputs. It is PROGRAMME-CONDITIONAL.
- **Removed:** the B-gating of H1, for the dressed cut at leading derivative order and first order.
- **Open:**
  - the data-level effect of (𝒥−𝓜)_s;
  - the Y_h-gauge kernel;
  - a constructed F on nonconstant X;
  - O(ε²);
  - Lorentzian data;
  - the gauge-invariant subalgebra;
  - ass:emergent-op;
  - the dictionary.

Problem A remains OPEN, CRITICAL PATH, PROGRAMME CONDITIONAL. No label change.

Open avenues, ranked:
1. dF[(𝒥−𝓜)_s] for the L_UV² term. A boundary total derivative or a vanishing result would extend h-independence to the next order. This is positive-aimed.
2. The electric-centre / gauge-invariant region algebra. Via (i), this would remove h exactly.
3. A constructed slice and state for the dressed cut on nonconstant X. This feeds B's A-gated avenue.
4. The Y_h-gauge kernel.
5. O(ε²).
6. Lorentzian data (E-gated).

## Recommended disposition
Revise (finding 1 only), then integrate as ordinal 203. The r2 should change only the one sentence, the REFS set, the hashes and the certificate.

Ledger wording, for use after acceptance: "203 | 289-a-replica-h-dependence | appH sec:status-A, new paragraph before Problem A's Missing step: h-dependence of the replica data of the Darboux-tuple cut. Exact reduction to the fixed-cut gauge response (chi = G_h - G_h'); first-order, selection-independent tuple identities (raw eps J_s, dressed eps (J-M)_s, s = theta0 d chi); undressed cut = relabelling by 1+eps s, area term h-dependent under B's area-term hypotheses plus edge-only dependence (example d_1 s^1 = -0.01887); dressed cut: h enters only via eps dF[(J-M)_s], two more derivatives, |theta0|/l^2 at k ~ |theta0|^{-1/2}; whether that term changes the data is undecided; B-gating of H1 removed for the dressed cut at leading derivative order and first order; kernel about X and differentiability of F are inputs. PROGRAMME-CONDITIONAL; Problem A remains OPEN; no label change."

## Corrected snippet
No extra assumptions are needed.

Replace:
```
it is smaller than the displacement by a factor of order \(\lvert\theta_0\rvert/\ell^2\), the order of the higher-derivative corrections in \(\Theta\) of Equation~\eqref{eq:dictionary}.
```
with:
```
it is smaller than the displacement by a factor of order \(\lvert\theta_0\rvert/\ell^2\), the relative order of the first correction to the Moyal commutator of Remark~\ref{rem:ch3-moyal-check} at the same wave numbers.
```

Relevant files:
- C:/Users/redgi/Projects/namcg-lab@gpu/proposals/289-a-replica-h-dependence/payload_src_r1.tex (the old sentence occurs exactly once)
- C:/Users/redgi/Projects/namcg-lab@gpu/proposals/289-a-replica-h-dependence/make_payload_r1.py (L74 `REFS`)
- My independent check scripts: C:/Users/redgi/AppData/Local/Temp/claude/s/392331639496/scratchpad/chk289.py and C:/Users/redgi/AppData/Local/Temp/claude/s/392331639496/scratchpad/chk289b.py
