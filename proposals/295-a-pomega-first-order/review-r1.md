VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: RESEARCHER-DECISION | PROGRESS: first | OPEN: 0/2

## Verdict
The first-order mathematics in (i)–(iv) checks out for the four-coordinate tuple: the cancellation, the closed-form kernel κ, the absence of a gap, the operator-norm obstruction, the gauge/curvature split and the |b|² Poisson expansion. Two major problems remain, both in (v). First, (v) carries the result over to the three-coordinate slice tuple of Problem B without saying so, and for that tuple the argument fails for some Fourier modes. Second, (v) states the first-order split of the replica data without conditions, although the slice, momenta and state they need are not constructed.

## Source reading
- Digest + targeted reads. `make_digest.py --check` printed DIGEST CURRENT. The appH file was re-hashed and matches the pin, c851444e…/1656708. The working tree is clean in `chapters/`.
- No full scan. The 3(a) cadence scan ran at 207 and the next is due at 212. The payload adds one conditional appH paragraph and changes no definition, assumption, scope statement or status passage, so 3(c) is not triggered.
- Read in full:
  - appH L2599–2653 ("A cut without a selected tuple") and A's Missing step, L2655–2682;
  - the Problem A ledger label, L13–20;
  - ch06 L122–170 (`sec:ch6-modular`, the P_ω definition, `def:rhoD`);
  - ch03 L116–122 (`eq:LUV-def`);
  - appH L3399–3470 (the Jordan cut and its area term);
  - appH L5374–5418 (B's replica on the matrix chart, shared proper-time limit, contact term);
  - the Scope sections of reviews 293-r2 and 294-r2;
  - `reports/sme-scout-20261227-0915.md` in full;
  - the proposal, the payload source, `verify_295.py` and `make_payload_r1.py`.
- No unreadable files.

## Claim under review
- **The claim.** About the constant block, at first order in ε, for one real Fourier mode:
  - ω(J^X) = M_ω + εB with B a pure ±b shift;
  - there is no gap at ½;
  - P_ω has a derivative κ on almost every line y₀+ℤb, but none in operator norm;
  - in gauge directions the derivative depends on R alone;
  - in curvature directions ω enters the weak form only at relative order |b|²;
  - the replica data do not depend on ω at the constant block (exact), and at first order they depend on R alone only under H_S and H_T, for |b|L_UV ≪ 1 (conditional).
- **Original target.** Problem A: route (a), derive `ass:dictionary`; or route (b), re-derive the other critical-path chains without it. Route (b) includes the sub-problem of the nonconstant-background algebra.
- Problem A ledger, verbatim: `Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL.`
- The edges here are D4 steps 1 and 1b ("P_ω at first order"; "ω-dependence of replica data"), from review 293-r2's "Not established" list.

## Checks performed
**Re-derivations (done directly)**

- **(i) The operator.**
  - J^X = M_{x+εθ₀A} + ε(J−M)_{θ₀A} = M_x + εJ_{θ₀A}, exact.
  - D_ω[M_g] multiplies by e^{iqy}ζ·∂ω, which cancels the −(ζ·∂ω) term of the appH plane-wave formula.
  - Doing the Duhamel integral with J_gφ = ½e^{iqy}(φ(y+b)+φ(y−b)) gives ½∫₀¹ζ·∂ω(y+ub)du = I₊.
  - For the real mode, the ½ from the cosine combines with the −q term (I'_± = I_∓, b → −b) to give B = cos(q·y)(I₊S_b + I₋S_{−b}).
  - I₋(y) = I₊(y−b) holds, and cos(q·(y−b)) = cos(q·y) because q·b = ½qθ₀q = 0. B is symmetric.
- **No gap.** The spectrum of M_ω is the closure of ran ω, an interval with ½ in its interior (R ≠ ∅, ω → 0 at infinity). The spectrum moves by at most the norm of the perturbation, so any gap at ½ has width at most 2ε‖B‖ + O(ε²). Confirmed.
- **κ.** The divided difference (1_R(y) − 1_R(y+b))/(ω(y) − ω(y+b)), times c(y) = ½cos⟨ζ·∂ω⟩_y, with ω(y) − ω(y+b) = −⟨b·∂ω⟩_y, gives κ = −½ s cos ⟨ζ·∂ω⟩/⟨b·∂ω⟩. Sign and factor confirmed. The lines that meet {ω=½} form a countable union of translates of that set, so they are null when it is.
- **Operator-norm obstruction.**
  - On the 2×2 crossing block, d → 0 with εc fixed gives a mixing angle → π/4, so ‖P_ε−P₀‖ ≥ 1/√2 − o(1), on a set of positive measure.
  - In the gauge direction c ∝ d, so the change is O(ε).
  - The two-level integral is ∫sin²θ·t dt with θ ≈ ε/t, which gives ε²ln(1/ε). Confirmed.
- **Gauge identification.** I derived i ad_G φ = g₀cos(q·y)(φ(y+b) − φ(y−b)), and the symbol of e^{iεG}xe^{−iεG} as x + εθ₀∂G (appH (ii) convention), so ζ = 2g₀b and λ = 2g₀. The kernel −(λ/2)s cos matches. Confirmed.
- **(iv) Poisson expansion.**
  - Under y = z − b/2, the symmetric sum φ̄(z−b/2)ψ(z+b/2) + φ̄(z+b/2)ψ(z−b/2) has no O(b) term.
  - The segment averages are midpoint values up to O(b²).
  - Terms odd in the distance δ from ∂R cancel over the layer of width |b·n|; the centre shift is O(b²).
  - The leading term is −∫cos(ζ·n)φ̄ψ dσ for either sign of b·n, and it equals d/dε of ⟨φ, 1_{R_ε}ψ⟩.
  - Confirmed at expansion level. The remainder is non-uniform near tangency, and the payload says so ("compact supports on which b·n does not vanish"; the closer excludes a uniform remainder and the tangency points).
- **(v) Replica data.**
  - Exact ω-independence at the constant block is confirmed: the J commute, so P_ω = 1_R(J).
  - The first-order conditional statement is explicitly conditional on H_S and H_T, and the regime |b|L_UV ≪ 1 is stated. Dimensions: L_UV ~ Θ^{−1/2} and |b| ~ Θ|q|, so |b|L_UV ~ |q|Θ^{1/2}. Consistent.
  - "Neither a contact term nor a change of the proper-time limit" is justified: ω enters no operator, no endomorphism E = E₀ + QR_G, and no per-operator limit (L5378–5398).
  - The trailing "only by" overclaims (F3).

**Scripts**

- **`verify_295.py` at defaults:** 31 checks pass, and the output is byte-identical to `verify_295.out`. All 10 file hashes in the pack match.
- **Off-default runs (scratch).**
  - **GK1** (ellipse 3×2, b̂ at angle 1.1, ζ = (−0.5, 0.6), bump at 2.2, aniso κ = 0.9): the shipped T6 **FAILS**, with slope 1.17. The cause is the harness, not the mathematics: 162 of 401 lines are dropped because `brentq`'s bracket contains two roots. With nearest-exit-root bracketing I get F−F₀ slopes of 1.99 (all three ω), ω-difference slopes of 1.97 and 1.97, and an endpoint tooth slope of 0.96.
  - **GK3** (disc r = 2.5, b̂ = e₂, bump at 1.2, κ = 0.9): F−F₀ slopes 1.98, difference slopes 1.97 and 2.00, tooth 0.95.
  - **GK2** (bump overlapping a tangency point): F−F₀ slope 0.69. This is outside the claimed class, and the harness also omits the s = −1 layer. It tells us nothing either way, and it is consistent with the payload excluding tangency.
- **Mechanical checks.**
  - `payload_kit.py selftest`: SELFTEST PASS (23 controls).
  - `make_payload_r1.py`: output identical to `make_payload_r1.out`.
  - Independent POST: PRE c851444e…/1656708; full anchor count 1; canonical splice gives **a67ef382da8d6440f3d92368a8c02efd58122e3f / 1666623**, which matches the pack.
  - The payload is CRLF only, has no BOM, is ASCII, and ends `A.\r\n\r\n`.
  - Cert re-run: rc = [0,0,0,0]; undefined 0; multiply defined 0; Overfull 0 (> 2pt: 0); 670 pages; probe 2; control FIRED; **CERT PASS**.
- **Not run:** `lattice_entropy_295.py`. Its numbers are not in the payload (grep for lattice/grid/converg and for the numbers returns nothing).

**Other checks**

- Labels `sec:status-B`, `eq:LUV-def` and `ass:emergent-op` exist. No new labels, no citations.
- Literature: none imported. The scout's records are not relied on.
- Emergence is preserved: nothing makes the metric fundamental.
- No status tokens. The scoped closer is "close nothing in Problem~A". Longest inline math is 76 bytes.

## Findings
1. **Major.**
   - **Location:** payload opening sentence ("ω and R regarded as a function and a set on ℝ⁴ through the coordinates of the tuple J"); (ii); (iii); and (v), "for the tuple of the slice coordinates … the cut enters as the Jordan cut 1_{R_ε}(J)".
   - **Finding:** (i)–(iv) are proved for the four J_μ, but (v) applies them to B's slice tuple (J₁, J₃, J₄) without saying so.
   - **Reason:**
     - For an m = 3 tuple, the line diagonal ω(y₀+jb) tends to 0 only if b_J, the component of b along the tuple coordinates, is nonzero.
     - The "gauge" condition becomes ζ_J ∥ b_J, which is weaker than F = 0. So "ζ not ∥ b, so F ≠ 0, ⇒ ω-dependence" in (iii) is false for that tuple.
     - Counterexample at the constant block Θ¹² = θ₁: a mode with q ∝ e₁ gives b ∝ e₂ (Euclidean time) and b_J = 0. Then ω is constant on every line, κ ≡ 0, and yet B ≈ cos(q·y)(ζ_J·∂ω) on smooth vectors moves the cut through an O(ε) shell. The derivative on lines then does not give the first-order change.
   - **Required action (RESEARCHER-DECISION):**
     - Option (a): fix (i)–(iv) to the four J_μ and state that the first-order part of (v) does not treat the slice-tuple cut. This loses the anchor to B's area term.
     - Option (b), **recommended for the B/infrared chain**: state and verify the extension to the slice tuple with ζ, b replaced by ζ_J, b_J in the ω-arguments, under the hypothesis b_J ≠ 0. Record modes with b_J = 0 as untreated. Add a T8 check for the m = 3 tuple, with a b_J = 0 counterexample as a tooth.
2. **Major (rule 3/6 tiering).**
   - **Location:** (v), sentence 2, "At first order their change is the sum of …".
   - **Finding:** This sentence is unconditional, but first-order replica data need the slice, momenta and state on nonconstant backgrounds. ch06 L160–162 and the payload's own closer say these are not constructed. Differentiability in ε of the replica data is also not shown.
   - **Required action:** make the sentence conditional (snippet S2).
3. **Minor.**
   - **Location:** (v), last sentence, "kept out of the L_UV² term only by the smallness of |b|L_UV".
   - **Finding:** "only" implies that ω does enter when |b|L_UV ≳ 1, which is not established. The lattice hint is excluded, correctly.
   - **Required action:** snippet S3.
4. **Minor.**
   - **Location:** opening class.
   - **Finding:** q ≠ 0 is not stated. With q = 0, b = 0, B is a pure multiplication, and the line argument and κ are undefined. θ₀ is nondegenerate in the Darboux class, so for the four J_μ, q ≠ 0 implies b ≠ 0.
   - **Required action:** snippet S1.
5. **Minor (reproduction pack).**
   - **Location:** `verify_295.py`, `form()`.
   - **Finding:** the root-finding `brentq` call silently drops lines whose bracket contains two roots, and only the s = +1 layer is integrated. T6 fails at GK1 even though the claim holds there.
   - **Required action:** choose the exit root nearest the bump, add the s = −1 layer or assert that its weight is negligible, and assert the count of dropped lines. Re-run at GK1: ellipse 3×2, b̂ angle 1.1, ζ = (−0.5, 0.6), q = 0.3·ê⊥, bump at 2.2, width 0.35, `kap` = 0.9.
6. **Minor (wording).**
   - **Location:** closer, "with the form of (iv)".
   - **Finding:** (iv) is the pairing of the derivative on lines. The payload does not show that it equals d/dε⟨φ, P_εψ⟩.
   - **Required action:** snippet S4.

## Scope of what is established
- **Exact:**
  - J^X = M_x + εJ_{θ₀A};
  - B is a pure ±b shift with no multiplication part;
  - no gap at ½, and any gap opened at first order has width at most 2ε‖B‖ + O(ε²);
  - P_ω is analytic on almost every line, with closed-form derivative κ;
  - there is no operator-norm derivative when c ≠ 0 at the ends of chords parallel to b; in gauge directions the change is O(ε);
  - in gauge directions κ is the Ad_U derivative and depends on R alone;
  - in curvature directions κ uses ω only near ∂R;
  - replica data at the constant block do not depend on ω.

  All of this is for the four J_μ, one mode, q ≠ 0.
- **Expansion level, not uniform** (supports away from tangency): ⟨φ, Ṗψ⟩ = (the derivative for R_ε) + O(|b|²), with ω entering at O(|b|²). Checked independently at two off-default geometries.
- **Model:** the ε²ln(1/ε) two-level estimate.
- **Conditional** (H_S, H_T, B's area-term hypotheses, |b|L_UV ≪ 1, and after F2 the existence of first-order replica data): ω-independence at first order of the L_UV² term. This is PROGRAMME-CONDITIONAL.
- **Still open.** Problem A stays OPEN / CRITICAL PATH for the matrix-derived label / PROGRAMME CONDITIONAL. Nothing is DERIVED. Not a breakthrough. No label change.
- **Open avenues, ranked:**
  1. The slice-tuple extension with b_J ≠ 0, and the b_J = 0 (time-directed b) modes, where the cut moves through a shell (F1). This links directly to B's Jordan cut.
  2. Derive H_S in B's proper-time replica on the constant block.
  3. H_T: the tangency-point contribution, O(|b|²) or O(|b| ln|b|).
  4. The next edge, `A.P-omega-slice-momenta-state-on-range`, using κ and (iv).
  5. The regime |b|L_UV ≳ 1 with a converged regulator; O1-b map.

  Second order and several modes in norm topology are bottom priority.

## Recommended disposition
Revise. Resolve F1 (choose (a) or (b)) and F2 to F6. Then re-run the generator, the POST and the cert. Hashes will change.

## Corrected snippet
These are mechanical and need no new physics. Under option (b), F1 needs researcher text that is not supplied here.

S1 (F4; under option (a) it also fixes the tuple). Replace:
```
Keep the notation and the first-order class of the preceding paragraph, with \(\omega\) and \(R\) regarded as a function and a set on \(\mathbb R^4\) through the coordinates of the tuple \(J\), with \(\int(1+\lvert k\rvert^2)\lvert\widetilde\omega(k)\rvert\,\mathrm d^mk<\infty\), and with one real Fourier component \(A_\alpha=a_\alpha\cos(q\cdot y)\), \(a\) constant.
```
with
```
Keep the notation and the first-order class of the preceding paragraph and take the four \(J_\mu\), with \(\int(1+\lvert k\rvert^2)\lvert\widetilde\omega(k)\rvert\,\mathrm d^4k<\infty\), and with one real Fourier component \(A_\alpha=a_\alpha\cos(q\cdot y)\), \(a\) constant and \(q\neq0\).
```

S2 (F2). Replace:
```
At first order their change is the sum of
```
with
```
At first order the slice, the momenta and the state are not constructed here; if the replica data are defined and differentiable in \(\epsilon\), their change is the sum of
```

S3 (F3). Replace:
```
and it is kept out of the \(\LUV^2\) term only by the smallness of \(\lvert b\rvert\LUV\).
```
with
```
and in the argument above it is kept out of the \(\LUV^2\) term by the smallness of \(\lvert b\rvert\LUV\).
```

S4 (F6). Replace:
```
exists on almost every line, with the form of (iv), and not in operator norm,
```
with
```
exists on almost every line, with the pairing of (iv) on smooth vectors, and not in operator norm,
```

Key paths:
- `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\295-a-pomega-first-order\proposal-r1.md`
- `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\295-a-pomega-first-order\verify_295.py`
- Off-default check scripts: `C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\gk295\fixform.py` and `C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\gk295\diag.py`
