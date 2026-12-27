VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: none | PROGRESS: first | OPEN: 0/1

## Verdict
The mathematics holds: the second-variation identity, the cancellation criterion, the covariance classification, the route (b) order counting and the Lorentzian non-integrability argument all check out. One sentence in (i) is false as written for w = η and for negative multiples of w, and it contradicts (iv) of the same paragraph. It needs a one-clause fix before acceptance.

## Source reading
Digest + targeted reads. `make_digest.py --check` printed DIGEST CURRENT. The tree is dirty only from integration 199, and the appH pin matched: sha1 `4229cd7b8fd9b746a8eed2227b22d63335d5c71e`, 1600277 B. No full scan was needed (one appended paragraph, no change to a definition, assumption, scope or status; next scan due at 202), and none is claimed.

Read in full:
- appH L1300-1399: S_2, D, gauge directions, the background gauge term, the ghost operator, the symmetry class, and the L1389 second variation.
- appH L2186-2305: Darboux paragraph, weights paragraph, start of the Missing step.
- appH L12-20: the Problem A ledger label.
- ch03-matrix-action.tex L139-200: eq:Smatrix and def:matrix-coords-ext.
- ch04 L320-340: ass:lorentzian.
- ch17 L705-716: the completion criterion.
- `proposals/284-a-selection-gauge-slice/review-r2.md`: scope and avenues.
- `reports/sme-scout-20261226-1600.md`: the A-1 to A-4 constraints.

## Claim under review
**Claim.**
- (i) The quadratic operator of eq:Smatrix (C = 0, no matter) carries the contraction form w. A background gauge term (1/2ξg²)‖G_h‖² about a Darboux tuple cancels its middle term iff h = ±√ξ w.
- (ii) A configuration-independent h gives a selection covariant under the identity component of O(w) iff h ∝ δ (respectively η). The covariant θ₀-built form θ₀ᵀθ₀ is left as a gap.
- (iii) The action alone carries no selection at the order where S_h selects.
- (iv) For h ∝ η there is no first-order critical Darboux tuple in the HS class for generic A.

**Original target.** Problem A: Assumption~\ref{ass:dictionary} derived (ch17 L714). Ledger, verbatim: "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL."

## Checks performed
**Direct re-derivations**
- **S_2 and the middle term.** I re-derived that the middle term is Σ_k w_k Tr(a_k(−[X_k, G_w])) = Tr(G_w²) = −‖G_w‖², since G_w is anti-Hermitian. My own finite-matrix check (N = 7) covered w = η, w = δ and an off-default w = (2, −0.5, 1.3, 0.7). In each case the t² coefficient equals S_2 and the middle term equals −‖G‖² to machine precision.
- **Third term of D.** It vanishes on Darboux tuples because the commutators are central.
- **Outer and Laplacian weights.** These equal w directly from the action. The ghost weights equal w only for the L1334 gauge choice; in general they are h (see m2).
- **(i) "only if".** For Hermitian a, â(−k) = conj â(k). Localising at ±k₀ gives equal rank-1 forms, v_h v_hᵀ = ξ v_w v_wᵀ with v = hθ₀k, which gives hθ₀k = ±√ξ wθ₀k. Since θ₀ is onto, w⁻¹h is scalar, so h = cw with c² = ξ. The Ad_U reduction is valid. Random generic (non-block) θ₀ gives ratio spread 1e−14 for h = 3w and O(1) otherwise, for both w. The coefficient ξ and the sign are correct, and "Laplacian on each component" follows.
- **(ii) Covariance.** S_h[RY;RX] = S_{RᵀhR}[Y;X] holds. Covariance reduces, via L2284 in the right direction ("only if K′ ∝ K"), to RᵀhR = c(R)h. The determinant gives c⁴ = 1, and continuity on the identity component (or positivity) gives c = 1 (m1). The invariant forms are δ and η, since both representations are absolutely irreducible.
- **Stabilisers at off-default θ.** (0.7, 3) → stab 2, forms 2. (2.5, 2.5) → 4, 1. (1.3, −1.3) → 4, 1. (1, 1.0001) → 2, 2. θ₀ᵀθ₀ = diag(θ₁², θ₁², θ₂², θ₂²) is a multiple of δ only when |θ₁| = |θ₂|. It is recorded as a gap and not excluded, as required.
- **(iii) Order counting.** U*(X−Y)U = ε(θ₀A + g) + ε²r + O(ε³), with g a gauge direction in ker S_2^x (D is symmetric and D g = 0 at the stationary x). So S_2^x = ε²S_2^x(θ₀A) + O(ε³). Consistency check: S(X) − S(Y) = S_2^Y + S_3^Y + S_4^Y exactly, because S_1^Y = 0. That sum is G-independent, consistent with the G-dependence entering only at ε³. The hypothesis class is functionals of S on tuples and of S_2^Y(X−Y), at order ε². The conclusion concerns invariance under linearised fluctuation gauge transformations, not simultaneous conjugation; S_2^Y is conjugation-invariant yet depends on G at ε³.
- **(iv) Lorentzian.** Fourier: −(kKk)Ĝ = i kKÂ, so (∂G)^ = k(kKÂ)/(kKk) off the cone. The gradient 2Kk ≠ 0 at k ≠ 0, so locally kKk is a coordinate s and the integrand is ~ s⁻². That is non-integrable transversally in any dimension, including 4D. The null cone of a signature-(1,3) form spans ℝ⁴, so it is not contained in {(Kk)₀ = 0}. An L² ∂G would satisfy the equation a.e. as functions, which gives the contradiction. My Monte Carlo (seed 777, generic non-block θ₀, K eigenvalues (−0.31, 0.29, 10.06, 10.70)) gives ratios 1.47, 1.59, 1.75, 1.85, tending to 2, i.e. 1/d growth. The Euclidean control gives 1.017, 1.005, 1.001, 1.000.

**Reproduction pack and payload mechanics**
- `verify_286.py` (sha1 f79ba33a…) gives 44/44 PASS, and the V3, V4 and V7 outputs match the pack exactly.
- `payload_kit selftest` prints SELFTEST PASS (23 controls).
- `make_payload_r1.py` (sha1 54e3e9f6…) reports guards CLEAN, all controls fired, backslash-survival CLEAN. Its PRE, INS and POST match the pack.
- My independent splice confirms the anchor occurs once, preceded by the weights closer and `\r\n\r\n`.
  - INS: `2b777ab5…` / 7003 B, CRLF = 43, no bare LF or CR, ASCII, ends `\r\n\r\n`.
  - POST = pre[:i] + INS + pre[i:] = `ca2a83dfc3ba74e49f844bd915118c1f1c08f31c` / 1607280, identical to the spliced file.
  - The md block equals `payload_src_r1.tex`.
- The cert I re-ran gave rc = [0,0,0,0], 0 undefined, 0 multiply defined, Overfull 0 (max 0.000pt), 653 pages, diff --check control FIRED, CERT PASS. The right margin is clean.

**Other checks**
- No process language. The closer is scoped ("close nothing in Problem~A"). w is presented as the form contracting matrix indices, consistent with def:matrix-coords-ext, and not as a background metric. Emergence is preserved.
- No new citations.

## Findings
**M1. Severity: major (required). Location: (i), last sentence.**
- **Finding.** The sentence reads "…for some ξ>0 are the multiples of w; by the scale invariance of the preceding paragraph they select one tuple."
- **Why it is wrong.**
  - Scale invariance (L2267) holds only for c > 0 and positive-definite h (L2210).
  - On the Euclidean section, negative multiples are not admissible.
  - For w = η, multiples of η select no tuple, as (iv) itself proves.
  - As written, the sentence is false for a case the same paragraph treats.
- **Required action.** Replace it with the corrected snippet below.

**m1. Severity: minor (recommended). Location: (ii), "The determinant makes the factor 1".**
- **Finding.** The determinant alone gives c⁴ = 1, i.e. c = ±1.
- **Required action.** Write "The determinant and the connectedness of the identity component make the factor \(1\)".

**m2. Severity: minor (optional). Location: (i), first sentence.**
- **Finding.** "Its ghost operator carry the weights w" holds for the background gauge term of the L1334 paragraph. In general the ghost operator carries the weights h of the gauge function. The reference to "S_2 of the paragraph on quadratic fluctuations" makes the reading defensible, so no change is required.

**m3. Severity: minor (optional). Location: closer, "exclude forms that depend on the configuration when |θ₁|≠|θ₂|".**
- **Finding.** At |θ₁| = |θ₂| only forms of θ₀ (and, at first order, smooth unitary-invariant configuration-dependent forms, whose A = 0 value is all that matters) are fixed. This is accurate at first order, so it is acceptable.

## Scope of what is established
**Exact or established:**
- The second-variation identity and the middle term −(1/2g²)‖G_w‖².
- The cancellation criterion h = ±√ξ w about Darboux tuples.
- The invariant-form and stabiliser classifications.
- Constancy of S on Darboux tuples with fixed θ₀.

**First or second order:**
- The covariance "iff" for configuration-independent h.
- The G-independence of S_2^Y(X−Y) at O(ε²).
- Lorentzian nonexistence of HS critical tuples for h ∝ η and A with kKÂ continuous and nonzero at a cone point.

**Conditional:** "h = δ on the Euclidean section" holds only given criterion (i) or (ii), the selection by S_h and the Euclidean section, all stated as inputs. Classification: PROGRAMME-CONDITIONAL sub-lemma. Problem A remains "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL." No label change.

**Bounded no-gos, within their exact hypotheses:**
- (iii) Selection functionals built from S on tuples and S_2^Y(X−Y), at the leading order O(ε²).
- (iv) h ∝ η, stationarity of S_h, the HS class, first order.

**Relaxations that remain open, ranked:**
1. A selection principle from the FP/measure structure of the Gaussian integral about X. This would derive the slice rather than adopt criterion (i).
2. Uniformity or continuity in θ₀ to exclude θ₀-dependent covariant forms at |θ₁|≠|θ₂|.
3. On the Lorentzian section: relax the HS class (a distributional ∂G with an iε or principal-value prescription on the cone), or continue the Euclidean cut in the index form. This is E-gated.
4. Use the O(ε³) G-dependence of S_2^Y, or S_3, beyond leading order. This is likely obstructed by cubic unboundedness, which is unexamined.
5. Existence and uniqueness beyond first order (Gribov; Moser/SW).

Not a breakthrough. No milestone.

## Recommended disposition
Revise (r2): apply M1 (required) and m1 (recommended), regenerate the payload, POST and cert, and restate the pack. No other change is needed. On ACCEPT of exactly that text, the integrator splices `payload_r2.crlf.tex` directly before the unique anchor `\paragraph{Missing step.}\r\nAn error-controlled identification of the algebraic inclusion generated`, in place of the r1 payload. The r1 bytes (INS 2b777ab5… / 7003, POST ca2a83df… / 1607280) are now superseded and must not be integrated.

Draft ledger wording (for the accepted r2): "200 (286-a-weight-free-selection): appH, after the weights paragraph. Conditional sub-lemma for Problem A. The quadratic operator of eq:Smatrix carries the contraction form w. A background gauge term cancels its middle term about a Darboux tuple iff h = ±√ξ w. A configuration-independent covariant h is λδ / λη. On the Euclidean section, at first order, h = δ given either criterion (inputs). Bounded no-gos: the action alone gives no selection at O(ε²); for h ∝ η there is no first-order HS critical tuple. θ₀-dependent forms with |θ₁|≠|θ₂| remain a gap. Problem A OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL, unchanged."

## Corrected snippet
No extra assumptions.

(i), replacing from "are the multiples of \(w\); by the scale invariance…" to the end of that sentence:
```latex
... on each component for some \(\xi>0\) are the nonzero multiples of \(w\); on the Euclidean section the positive ones are positive definite and, by the scale invariance of the preceding paragraph, select one tuple.
```
(ii), replacing "The determinant makes the factor \(1\)," with:
```latex
The determinant and the connectedness of the identity component make the factor \(1\),
```

Relevant files:
- C:\Users\redgi\Projects\namcg-lab@gpu\proposals\286-a-weight-free-selection\proposal-r1.md
- C:\Users\redgi\Projects\namcg-lab@gpu\proposals\286-a-weight-free-selection\payload_src_r1.tex
- C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\gk286.py (my independent checks)
