VERDICT: ACCEPT | MILESTONE: none | FLAGS: none | PROGRESS: first | OPEN: 0/0

## Verdict
I re-derived all five steps by hand and found them valid. Together they show that (A), (G_σ) and (S) imply item 206's input (G), with σ = Ad U exactly. The witness Z correctly marks the scope boundary. The payload claims nothing beyond what is proved, and the mechanics all pass: the pins, the independently recomputed POST, the compile certificate (547 pp, 0 overfull boxes, 0 undefined references) and the closer count going from 25 to 26.

## Source reading
Digest plus targeted reads. This was not a full scan.
- **Digest:** `make_digest.py --check` printed DIGEST CURRENT. HEAD is f7fe8a9, and `chapters/` is clean against HEAD.
- **PRE pin:** re-hashed live as `123cd0ceb5acdb54196e6827c73e818386d58520` (1,238,980 B).
- **Read in full:**
  - appH L1-30, which includes the Problem A ledger label;
  - appH L1780-1944, which covers items 201 (tail) through 206, the Missing step and the head of Problem B;
  - ch17-agenda L640-690;
  - review-206-r2 L60-120;
  - the ledger blocks ## 204, ## 205 and ## 206, plus the ## 207 ordinal line.
- **Ordinal:** 206 was integrated at ordinal 130 and 207 at 131. Item 208 is ordinal 132, so the 3(a) scan is not due; it falls at 133, as the ledger records.
- **3(c):** not triggered. The change is a pure insertion of one conditional paragraph. It edits no definition, assumption, scope statement or status passage.
- No files were unreadable.

## Claim under review
**Claim.** Inside item 206's setting (H = L²(ℝ²), D₀ = C_c^∞(ℝ²∖{0}), the gauge group U₀, configurations X + a + c), assume:
- (A) T is affine: T(X + f) = X + Lf;
- (G_σ) there is a group automorphism σ of U₀ with L(VfV*) = σ(V) L(f) σ(V)*;
- (S) T preserves ΔS.

Then there is a unitary or antiunitary U with U D₀ = D₀ and σ = Ad U. So (G) holds, and item 206 then gives R ∈ O(w) and T = T_c + κ with T_c in the class.

**Original target.** This is an Open-avenues item from review-206-r2 (implementability of σ as Ad U). It is a sub-lemma under the Problem A Missing step (appH L1929-1936).

**Ledger label, verbatim (appH L15-16):** "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL."

**Chapter 17, verbatim (L676-681):** "Problems~A and~E are not placed in this sequence ... either may be attacked at any point. A derivation of B or F that still invokes Assumption~\ref{ass:dictionary} is DERIVED only after Problem~A is." I found no discrepancy between the agenda and the ledger.

## Checks performed
**Independent re-derivation (by hand; the scripts were not relied on):**

1. **Rank-one reflections are characterised inside the group.**
   - An involution V in U₀ has the form 1 − 2P, with P = (1 − V)/2 a projection of finite rank and range in D₀.
   - **k = 1.** Every element of C(R_v) multiplies v by a phase and preserves v^⊥. Commutators therefore fix v.
   - Take g central in C(R_v) and in the commutator subgroup. Then g fixes v and commutes with every R_w, w ∈ D₀ ∩ v^⊥, because those R_w lie in C(R_v).
   - So every vector of the infinite-dimensional space D₀ ∩ v^⊥ is an eigenvector of g, and g is a scalar μ there. Since g − 1 has finite rank, μ = 1. As D₀ = ℂv ⊕ (D₀ ∩ v^⊥), density gives g = 1.
   - **k ≥ 2.** The element ωP + 1 − P is in U₀, central in C(J) and not 1.
   - ω·1_k has determinant 1. It is the telescoping product of diag(c_j, c_j⁻¹) on adjacent pairs, with c_j = ω^j and c_k = 1.
   - I recomputed the commutator identity diag(c,1) S diag(c,1)⁻¹ S⁻¹ = diag(c, c⁻¹). Each factor acts inside ran P, so it lies in C(J).
   - The property is defined purely in group terms, so σ and σ⁻¹ both preserve it. Hence φ is a bijection of the lines of D₀.
   - For distinct lines, P_u and P_v commute exactly when the lines are orthogonal, and injectivity keeps distinct lines distinct. So orthogonality is preserved in both directions.
   - σ(V) R_φ(u) σ(V)⁻¹ = R_φ(Vu) gives σ(V)φ(u) = φ(Vu) as lines.
2. **Commutant step, rerun with σ.**
   - R_v P_u R_v = P_u for v ⊥ u and for v = u. So F commutes with every R_φ(v).
   - Because φ is a bijection that preserves orthogonality both ways, the lines φ(v) with v ⊥ u are exactly the lines orthogonal to φ(u).
   - Item 206's argument then gives F = r P_φ(u). Transitivity of U₀ makes r and s constant.
   - The finite-rank part of a constant shift commutes with every rank-one reflection, since φ is onto. So it vanishes.
   - **Nondegeneracy.** If every r_kl = 0, then T(Y) − X is scalar, so ΔS ∘ T = 0. But the t⁴ coefficient of ΔS(X + t(A, B, 0, 0)) is −(1/2g²) w₀w₁ Tr([A,B]²), which is nonzero.
   - **Jordan property.** On orthonormal spectral decompositions Θ maps to orthogonal projections. This gives Θ(a²) = Θ(a)² and preservation of the trace.
   - I re-expanded the identity aba = 2a∘(a∘b) − a²∘b by hand.
3. **Peirce construction of U.**
   - P_e∘N_x = N_x/2 and P_e N_x P_e = 0 imply Q M Q = M − (P_f M + M P_f) + P_f M P_f = 0. So M = |f⟩⟨y| + |y⟩⟨f| with y = Mf ⊥ f.
   - N_x² = |x⟩⟨x| + ‖x‖²P_e. Applying Θ and evaluating on f, using φ(x) ⊥ φ(e), gives ‖y‖ = ‖x‖ and Θ(|x⟩⟨x|) = |y⟩⟨y|.
   - From |y⟩⟨y'| + |y'⟩⟨y| = 0 I get y' = cy with Re c = 0. The norm then gives c = ±i.
   - **Sign constancy.** For C-independent x and x' it follows from injectivity of φ. For dependent pairs it goes through a third vector, which needs dim D₀ ∩ e^⊥ ≥ 2.
   - I checked the decomposition |z⟩⟨z| = |λ|²P_e + N_{λ̄x} + |x⟩⟨x| in both cases. In the linear case Uz = λf + Ux; in the antilinear case Uz = λ̄f + Ux.
   - Isometry follows from the trace. U is onto D₀ because φ is onto. U extends with U D₀ = D₀.
   - Every Θ_kl has the same values P_φ(u) on rank-one projections, so the finite-rank part is r_kl U a U* for every (k,l). This yields item 206's displayed form.
   - **σ = Ad U.** (UVU*)* σ(V) lies in U₀ (it is a unitary even when U is antiunitary) and preserves every line. It is therefore a scalar of finite-rank defect, hence 1.
4. **Is the hypothesis weaker than the conclusion?**
   - (G) implies (G_σ) with σ = Ad U, which is an automorphism because U D₀ = D₀.
   - (G_σ) names no operator on H, and the argument needs (A) and (S): Θ and the nondegeneracy step both come from L.
   - It is **not established** that (G_σ) is strictly weaker as a pure group statement. That would hold only if U₀ had an automorphism that is not Ad U. The proposal's prose remark about "arbitrary abstract characters on the circle subgroups" is unsupported (see Finding 2). The payload makes no such claim, and it explicitly disclaims the group-only theorem.
5. **The witness Z.**
   - Z sends the Fourier mode e^{inφ}⊗e₁ to e^{2inθ} and e^{inφ}⊗e₂ to e^{i(2n+1)θ}. This is a bijection of orthonormal bases, so Z is unitary, and the radial variable is untouched.
   - I checked by hand that the inverse formulas are 2π-periodic and smooth in (ρ, φ) with the radial support unchanged. So Z(D₀⊗ℂ²) = D₀.
   - σ₂(V) − 1 has rank 2·rank(V − 1). So σ₂ is not onto, because no R_v is in its image.
   - Under a ↦ 2^{-1/4} Z(a⊗1)Z*, each trace Tr(C_p C_q) is multiplied by 2 · 2^{-1} = 1. So S₄ is preserved for any w.
   - The witness is correctly limited to the group level and to S₄; S₂ and S₃ are disclaimed.

**Reproduction pack (re-run):**
- `verify208_r1.py` gives 85/85 PASS with the default parameters, with (7,9) and (31,3), and with my own off-default runs (5,4) and (99,11).
- `payload_kit.py selftest`: SELFTEST PASS, 23 positive controls fired.
- `make208_r1.py`: exit 0. Its output is byte-identical to the recorded file (after EOL normalisation), and all CTRL lines fired.
- `test_pins_r1.py`: ALL PINS VERIFIED.
- `cert208_r1.py`: CERT PASS, 547 pages, Overfull hbox total 0 (max 0.000pt), 0 undefined or multiply defined, the diff-check control FIRED, 5/5 negative-probe controls fired, closer count 26, scratch removed.
- The working tree was unchanged afterwards.

**Independent splice (my own script):**
- The two-line anchor occurs exactly once; the bare heading occurs 9 times. The preceding bytes are the item-206 closer followed by `\r\n\r\n`.
- INS is the CRLF form of SRC plus one trailing blank CRLF: 9,611 B, 58 CRLF.
- POST is `5beb9bdcf2bf702770f1c8e5c2b6580f761b236e`, 1,248,591 B. It matches the pack and `appH-spliced-r1.tex`.
- The prefix and suffix are identical to PRE, so the change is insert-only.
- SRC is LF-only, has no BOM, is ASCII-only and has no control bytes.
- Backslash survival: `\rho` 4, `\rangle` 13, `\theta` 5, `\varphi` 15, `\bar\lambda` 1, with no bare command names. The math delimiters balance: `\[`/`\]` 7/7 and `\(`/`\)` 193/193.

**Hygiene:**
- No `Status:`, `CRITICAL PATH`, `PROGRAMME CONDITIONAL`, `\label` or `\cite` in the payload.
- The only reference is `\ref{def:rhoD}`, which exists at ch06 L133.
- `\mathcal Z` is new to the Problem A section.
- There is no process language.
- The closer "...and close nothing in Problem~A." matches items 202-206, and the count goes from 25 to 26.

**Literature.** None is cited, and none is relied on. The scout leads were not checked by me and are correctly marked as not independently verified.

## Findings
1. **Minor (notation). Location:** payload, the Peirce step (`\mathcal Ux`, `\mathcal Ue`, `\mathcal Uz`) next to the group `\mathcal U_0`.
   - **Finding:** the same calligraphic letter names both the reconstructed map on D₀ and the gauge group.
   - **Reason:** the subscript keeps the two apart, but this is avoidable ambiguity within one paragraph.
   - **Required action:** none for acceptance. Optionally, the integrator or a later package could rename the map, for example to `U_{\mathcal D}`. That would need a new pinned pack, so I do not require it.
2. **Minor (proposal prose only, not manuscript). Location:** proposal-r1 §Result, "allows wild automorphisms, for example arbitrary abstract characters on the circle subgroups".
   - **Finding:** this is unsupported. The proof's Step 1 shows that σ maps these circle subgroups to rank-one circle subgroups, and no automorphism of U₀ other than Ad U has been exhibited. Central-character twists of U(n) fail in U₀ because of the finite-rank condition.
   - **Reason:** strict weakness of (G_σ) as a group statement is open. Its value is that it names no implementing operator.
   - **Required action:** none for the payload, which does not make the claim. Ledger and frontier records should not repeat it.
3. **Note (no action).** The item-206 closer (L1927), "They do not treat gauge-covariant maps whose automorphism of U_0 is not implemented ...", remains literally true of item 206. The new paragraph that follows it supersedes it in scope. Leaving item 206 unedited is the smallest accurate record.

## Scope of what is established
**Proved, as an exact derivation:**
- the group-theoretic characterisation of rank-one reflections in U₀;
- the line bijection φ, preserving orthogonality in both directions;
- the commutant form F = r P_φ(u);
- the nondegeneracy r ≠ 0, from S₄;
- the trace-preserving Jordan linear part, and the Peirce construction of U (unitary or antiunitary) with U D₀ = D₀;
- σ = Ad U, using the trivial centre;
- the witness Z: a unitary compatible with D₀, a one-to-one homomorphism σ₂ that is not onto, and a covariant L₂ that preserves S₄ and has rank-2 images.

**Conditional:** these hold given (A), (G_σ) with σ an automorphism, and (S). Through item 206 (non-split w) and item 204, they give T = T_c + κ. This is DERIVED as a sub-lemma. For Problem A it is PROGRAMME-CONDITIONAL.

**Hypothesis class of the result:** σ is bijective, σ(V) lies in U₀, L is affine and configuration-independent, the kinetic action has C = 0 and no matter term, the configurations are finite-rank plus scalar with range in D₀, and w is not of split signature.

**Still OPEN:** κ, (A), fullness, the item-202 open step, j_P, H_D, `ass:dictionary`, and Problem A. No label changes. This is not a breakthrough; it removes one supplied input.

**Open avenues (ranked, most promising first):**
1. **Injective endomorphisms that are not onto.** Decide whether S₂ and S₃, together with the irreducibility of X_k (appH L1833), exclude multiplicity-type covariance, starting from the witness Z / L₂. This is the direct extension of the result and is positive-aimed.
2. **The scalar sector κ.** It is now the only remainder between (A)+(G_σ)+(S) and the recorded form. Routes are a finite-rank-preservation requirement or a translation quotient.
3. **Affinity (A) from scaling or smoothness.** This is the hypothesis with the most leverage left in this chain.
4. **Projective covariance through unitaries W(V) outside U₀.** Relax "σ(V) ∈ U₀".
5. **A group-only implementability theorem.** That every automorphism of U₀ is Ad U would make (G_σ) independent of (S). It is literature-dependent (Dye/Kallman-type results for pre-Hilbert finitary groups) and would need SME verification first. It is not needed for the current target.
6. **Bottom:** non-affine T without a tying hypothesis. It is expected to reproduce the item-204 no-go.

## Recommended disposition
Integrate as-is at ordinal 132, inserted before the unique two-line Missing-step anchor (PRE L1929). The accepted bytes are:
- PRE `123cd0ceb5acdb54196e6827c73e818386d58520` (1,238,980 B);
- SRC `87e41bc70473ec8af26ba3493483b8d7e676ebf7` (9,552 B);
- INS `5474f1e78a5bfc64d3d647b49407e798b4853d41` (9,611 B, 58 CRLF, trailing blank CRLF);
- POST `5beb9bdcf2bf702770f1c8e5c2b6580f761b236e` (1,248,591 B).

The integrator should re-hash PRE before splicing. The 3(a) full scan is next due at ordinal 133.

## Corrected snippet
None needed.

The review journal is `C:/Users/redgi/Projects/namcg-lab@gpu/scratch/gk208/journal.md`; the certificate and generator outputs I re-ran are alongside it as `cert.out` and `make.out`.
