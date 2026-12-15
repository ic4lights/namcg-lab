VERDICT: ACCEPT | MILESTONE: none | FLAGS: none | PROGRESS: first | OPEN: 0/0

## Verdict
I accept the package. I re-derived every step of the conditional reduction (S)+(G)+(K) ⇒ T = T_c + κ, with κ positively homogeneous in (Tr a, c), its converse, the removal of κ by truncation, and the smoothness no-go. All of them hold. The payload is correctly scoped: it closes nothing in Problem A, leaves the Missing step untouched, and keeps (S) and (G) as inputs. The pack reproduces byte-exact. Two minor wording points are recorded below as optional; neither is required.

## Source reading
Digest + targeted reads. I re-hashed PRE live before and after all runs: `chapters/appH-microscopic-proofs.tex` sha1 fb8ad0be812e1ab782558cd6ccf23f9e1a6cb355, 1,282,333 B. HEAD is 8a505a4. In `chapters/`, only appH is dirty (items 211 and 212). This is expected under the 2026-10-15 directive. Following 3(d) as written, I read the affected passages directly.

Read in full:
- appH L12-21 (Problem A ledger label);
- appH L144-162 (rank-4 point and realization: X_2 = iℓE_2 = −ℓζ_1, X_3 = −ℓζ_2);
- appH L1840-2118: items 204-212, covering D_0, configurations, ΔS, U_0, the affine gauge-covariant reduction, S_2/S_3/S_4, the automorphism and σ_I paragraphs, κ (item 210), the uses audit (item 212), and the Missing step;
- ch17 L640-735;
- proposals/206-*/review-r2.md (avenue 3 "likely a reformulation of (A)");
- proposals/210-*/review-r2.md (scope and avenues);
- proposals/212-*/review-r2.md (avenues);
- reports/ledger.md ## 212 and the ordinal lines.

I also grepped all `chapters/*.tex` for "affinity propert", "scaling property", `F_0` and `\mathsf n`. There are no uses of the affinity property outside the 206-212 sub-chain, no prior "scaling property", and the only other `F_0` is the scalar at L168, so nothing clashes.

Ordinal 137 is not a 3(a) item; the next scan is at 138. 3(c) does not apply: the insertion is a new conditional paragraph and edits no definition, assumption, scope statement or status passage. No file was unreadable. This is not a full scan.

## Claim under review
- **Claim.** In the item-206/210/212 setting (w not split, C = 0, no matter term), T is not assumed affine. It satisfies:
  - (S) T∘δ_t = δ_t∘T for all t > 0;
  - (G) configuration-level gauge covariance with W = UVU*, where U is unitary or antiunitary and UD_0 = D_0;
  - (K) ΔS is preserved.

  Then T = T_c + κ, with T_c in the class and κ(Y) = σ(Tr a, c) − Rc, where σ is positively homogeneous of degree one. The converse holds. Truncation compatibility gives κ = 0. On classes modulo shifts the recorded uses survive with (S) in place of (A). The no-go: Ad exp(s[Y_2,Y_3]) shows that smoothness cannot replace (S).
- **Original target.** Derive Assumption `ass:dictionary`. The Missing step (appH L2111-2118) asks for an error-controlled identification of the K_0-generated inclusion with H_D, or with U_ent[I(A:B)].
- **Problem A, verbatim (appH L15-20):** "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL. The general matrix-to-modular map remains unproved. A scope-limited Presentation-B model may retain Assumption~\ref{ass:dictionary} and claims no derivation from the matrix model."
- **ch17 L704-706:** "Assumption~\ref{ass:dictionary} is derived, or the chains of the other items are re-derived without invoking it."
- No other critical-path problem is affected. ch17 L674-676 gates B and F on A.

## Checks performed
These are direct re-derivations by hand unless stated otherwise.

- **C1 (translation identity), verified.**
  - VYV* = X + γ_V + VfV*, because c is scalar.
  - Applying (G) at δ_{1/t}Y gives n(γ_V + VfV*/t) = γ'_W + W n(f) W*/t, using (S).
  - Multiplying by t with (S) gives n(tγ_V + VfV*) = tγ'_W + W n(f) W*.
  - The map f ↦ g = sγ_V + VfV* is a bijection of the fluctuations; its inverse is V*(g − sγ_V)V, which stays in the fluctuation space. Hence n(g + rγ_V) = n(g) + rγ'_W for every real r = t − s.
  - Setting r = −t gives n(VfV*) = W n(f) W*.
  - n(0) = 0 follows from (S) at f = 0. No continuity enters.
- **C2 (trace zero and span), verified.**
  - *Trace zero.* Write K = V − 1. Since K and K* have ranges in E, K = PKP and V commutes with P. On (1−P) the operator γ_V vanishes. Pγ_VP is a unitary conjugate of PXP minus PXP, which is defined because X_kE ⊂ D_0. So the trace is zero, and the range lies in E + XE ⊂ D_0.
  - *Span.* I checked each step by hand:
    - (V1) holds exactly.
    - Ad(U_0)-invariance follows from Vγ_{V'}V* = γ_{VV'} − γ_V.
    - i[P,s] = (Ad_{π/2}s − s) − ½(Ad_π s − s).
    - For v ⊥ w, −[P_w,[P_v,X]] = P_wXP_v + P_vXP_w, and P_wP_v = 0.
    - Phase rotation, together with transitivity of U_0 on orthonormal pairs in D_0 (a unitary on span{v,w,v0,w0}), gives every β in the complex span.
    - *Properness fails.* Suppose ⟨w,Zv⟩ = 0 for all orthonormal v, w. Since D_0 ∩ v^⊥ ⊇ {w − ⟨v,w⟩v} is dense in v^⊥, every v is an eigenvector of Z, so Z is a scalar. That contradicts the independence of 1, X_0..X_3 on D_0, which appH also records at L2037; V11 checks it in sympy.
    - Then P_a − P_b = |w0⟩⟨v0| + |v0⟩⟨w0|, and trace-zero finite-rank Hermitians are combinations Σ_{i≥2} λ_i(P_{u_i} − P_{u_1}).
  - *N = 2 case.* In the finite analogue the span has dimension rank_mod1·(N²−1), which is 3·3 at N = 2. This is a property of the finite toy model only. The payload states the claim on infinite-dimensional D_0 with X_k independent modulo 1, which is the right setting.
  - *Gatekeeper check.* At N = 7 with generic X, the span has dimension 192 = 4·48.
- **C3 (decomposition), verified.**
  - Additivity on F_0^4 comes from iterating C1. Real-linearity follows directly from n(rγ_V) = rγ'_W.
  - Since W ∈ U_0, n(F_0^4) ⊂ F_0^4. So the scalar part vanishes even without the exchange; the payload's use of the exchange is redundant but harmless.
  - *Commutant.* F commutes with P_a, with P_b and with all rank-one phases on {a,b}^⊥ ∩ D_0, so F = αP_a + βP_b. The exchange forces β = −α. The argument is unchanged for antiunitary U.
  - *Residual.* I redid the ρ = Rx computation. σ does not depend on u0, by exchange through a third orthogonal vector.
  - T_c(Y) = X + RUaU* + Rc, so κ = σ − Rc.
  - Item 206's paragraph (L1897-1923) applies to T_c, which is affine, covariant and preserves ΔS since κ is scalar.
  - *Converse.* For a class element, RUXU* = X − C with C scalar, so RUγ_VU* = γ'_W and T_c is configuration-covariant. Together with Tr γ_V = 0 this gives (G) for T_c + κ. (S) holds by homogeneity of σ, and (K) holds because κ is scalar.
- **C4 (the witness), verified.** The map Y_0 ↦ Y_0 + |Tr a_2| corresponds to σ_0 = c_0 + |x_2| with R = 1 and U = 1. It is homogeneous and not additive. Gatekeeper check: the translation identity holds to about 1e-15 at r ∈ {−2.3, 0.4, 5}.
  - *Is this (A) in disguise?* Not as a hypothesis. (S) is strictly weaker, and the derivation of additivity from configuration-level (G) through the span lemma is genuine new content.
  - *Caveat.* The extra generality lives only in the shift sector. Modulo shifts, (S)+(G)+(K) and (A)+(G)+(K) have identical conclusions. The gain is a weaker hypothesis, not a stronger conclusion. Both remain inputs.
- **C5 (recorded uses), verified conditionally on item 212's audit.**
  - T∘T' = T_cT'_c + (Rκ' + κ∘T'), so the class part is multiplicative at the element level, not only on classes.
  - The payload's statement is restricted to "statements … that concern only these classes", which is correct. It covers only implemented U; the automorphism and σ_I variants of items 208-209 are excluded in the scope sentence.
- **C6 (truncation), verified.**
  - n(cQ_j) = Rc·UQ_jU* + jσ(c,0) gives σ(·,0) ≡ 0.
  - Then n(Q_jfQ_j) = RUQ_j(a+c)Q_jU* converges strongly to RUaU* + Rc, which gives σ(x,c) = Rc. This holds for nonlinear σ.
- **C7 (smoothness no-go), verified.**
  - [X_2,X_3] = 0 (V11b), so H(Y) = [X_2,a_3] + [a_2,X_3] + [a_2,a_3] is anti-Hermitian, finite-rank, with range in D_0. Hence e^{sH(Y)} ∈ U_0 for each Y; it is a configuration-dependent element of U_0, not a fixed one.
  - H(T_sY) = H(Y) gives the group law. H(X) = 0 means X is fixed. U = 1 covariance and ΔS preservation hold, the latter by the L1859 argument.
  - *Second-moment identity.* Let D = [Z,P_u] and v = Zu − m_1u. I computed ⟨u,D²Zu⟩ = −m_1(m_2 − m_1²), ⟨u,ZD²u⟩ = −m_1(m_2 − m_1²) and −2⟨u,DZDu⟩ = 2(m_3 − 2m_1m_2 + m_1³). The sum is 2(m_3 − 3m_1m_2 + 2m_1³), twice the third central moment.
  - With H_1 = −ℓD and X_2 = −ℓZ, this gives −2ℓ³μ_3. The sign and the ℓ³ factor are confirmed.
  - *Gatekeeper grid check* (ℓ = 1.37, asymmetric u): −0.0260192 on both sides. The finite-difference second derivative equals s²·⟨u,[H_1,[H_1,X_2]]u⟩, and the trace of T_s(X+tP_ue_3)_2 − X_2 is about 6e-14.
  - *Relation to item 204.* This is not item 204 re-entered as the headline. It is a secondary bounded no-go that extends item 204 from non-covariant φ(Y)P_u conjugations to fully U_0-covariant, real-analytic ones.
- **C9.** The conjecture appears in the payload only as a not-done clause ("exclude configuration-dependent conjugations by smoothness modulo the orbits"). It is not claimed.
- **Reproduction pack** (all re-run):
  - `verify213_r1.py` default: PASS, 0 failures. Every listed invariant matches, including 96/72, 1/21, −0.540641 and c = 0.
  - Off-default runs `2 5 0.9`, `3 1 0.2`, and my own `8 4242 -1.7` and `6 31 3.1`: all PASS.
  - My own `4 99 0.0`: 3 FAIL. These are the V7b/V9b/V9e teeth, which correctly fail to fire at s = 0 where T_s is the identity. This is consistent with the payload's "s ≠ 0" and shows the teeth are not vacuous.
  - `payload_kit.py selftest`: SELFTEST PASS (23 controls).
  - `make213_r1.py`: rc 0. Output is identical to the pinned file apart from its appended rc line.
  - `test_pins_r1.py`: ALL PINS VERIFIED.
  - `cert213_r1.py`: CERT213-R1 PASS. pdflatex/bibtex rc [0,0,0,0], 0 undefined references, 0 multiply defined, Overfull total 0 (>2pt: 0), 559 pp, closer count 30 in both source and PDF, 14 positive and 9 negative probes with controls fired, scratch build removed.
- **Independent POST** (my own script, `C:/Users/redgi/AppData/Local/Temp/claude/s/770595257545/scratchpad/gk/post.py`):
  - SRC 2af56723617d904b2702e8be6a649310cef161ae, 8,733 B, 43 LF lines, no CR.
  - INS 18f372639f51c391911583bc171f96ee6b0efdc0, 8,778 B, 44 CRLF, ending `.\r\n\r\n`.
  - The two-line anchor occurs once, at PRE L2111. The heading-only line occurs 9 times. The anchor is preceded by the item-212 closer and a blank line.
  - POST d10cee0251cc955ae38193bc305f00ff68dfe036, 1,291,111 B, identical to `appH-spliced-r1.tex`.
- **Byte hygiene** (bytes([92]) counts, in `.../gk/post2.py`): 550 backslashes in both SRC and INS, 0 control bytes, 0 non-ASCII, 0 bare CR or LF, 0 tabs. Braces balance; `\[`/`\]` 5/5; `\(`/`\)` 156/156. Closer count 29 → 30.
- **Status tokens and references.** No Status/OPEN/DERIVED/PROGRAMME/CRITICAL/Completion tokens, no `\label`, no `\cite`. The only `\ref` is `def:rhoD`, defined at ch06 L133.
- **Literature.** None is cited or needed. `citecheck` is not applicable.

## Findings
1. **Severity minor (optional, non-blocking).**
   - *Location:* payload L315-319, the T_s certificate sentence.
   - *Finding:* A nonzero ⟨u,·u⟩ alone does not exclude a scalar second derivative, which is what "affine modulo constant shifts" permits. The missing fact is that s²[H_1,[H_1,X_2]] has finite rank, so as a nonzero operator it is not a multiple of the identity.
   - *Reason:* The fact follows from what the paragraph already states (H(Y) is of finite rank; e^{sH} ∈ U_0), so the inference is valid. It is just one step implicit.
   - *Action:* None required. A later touch may add ", of finite rank," after "\(s^2[H_1,[H_1,X_2]]\)".
2. **Severity minor (optional).**
   - *Location:* payload L290, "these components span \(F_0^4\)".
   - *Finding:* What is proved and used is that the 4-tuples γ_V span F_0^4. Read literally, the sentence says the components do.
   - *Action:* None required. A cleaner form is "the \(\gamma_V\) span \(F_0^4\)".
3. **Severity minor (observation, not a defect).** The span lemma shows that Tr(VXV* − X) = 0 for every V ∈ U_0. This makes explicit the cancellation that the review-212 note called implicit in item 210 (L2056). It also confirms that review-212 avenue 4 is empty for U_0 itself.

There are no blocking or major findings, and no prior-claim error.

## Scope of what is established
- **Proved (exact, conditional on the inputs (S), (G) with implemented U, (K), in the w-not-split / C = 0 / no-matter setting):**
  - the translation identity and Ad-covariance of n, without continuity;
  - the trace-zero and span lemma, span_R{γ_V} = F_0^4;
  - T = T_c + κ with κ = σ(Tr a, c) − Rc, σ positively homogeneous, and the converse;
  - the strict weakening (S) ⊋ (A), witnessed by |Tr a_2|;
  - κ = 0 under truncation compatibility, including nonlinear σ.
- **Conditional on item 212's audit:** the recorded uses (j_P selection, h_fl, L_P, K_0 transfer, H_quad, lifting rule, modular comparison) hold with (S) in place of (A).
- **Bounded no-go, within its exact class:** covariant (U = 1), ΔS-preserving, real-analytic one-parameter groups fixing X need not be affine modulo shifts. The witnesses are configuration-dependent U_0-conjugations. This does not exclude smoothness modulo U_0 orbits.
- **Classification:** PROGRAMME-CONDITIONAL sub-lemma; not DERIVED for the target.
- **Still open:**
  - (S), (G) and truncation compatibility from the matrix model;
  - non-implemented and non-onto covariance under (S);
  - fullness of the class;
  - the j_P selection;
  - the L_P ↔ H_D identification (the Missing step);
  - `ass:dictionary`.
- **Labels:** Problem A remains OPEN / CRITICAL PATH for the matrix-derived label / PROGRAMME CONDITIONAL. No label change is proposed.
- **Value:** This is a genuine positive sub-lemma that weakens the one input every recorded use consumes. It answers review-206 avenue 3 with a strict weakening rather than a reformulation. It is routine, not a breakthrough.

## Open avenues (ranked)
1. **Derive (S) from coupling-uniformity of the background-field expansion.** The relation S_g[X + gf] = S_2 + gS_3 + g²S_4 suggests the route. This would remove the last sub-chain input for every recorded use, and Steps 1-7 consume it unchanged.
2. **Smoothness modulo U_0-orbit conjugations.** The differential of T_s at X differs from the identity by a gauge direction [H'(a), X]. Showing that C¹ covariant symmetries are Ad V(Y)∘(T_c + κ), and that the recorded uses are blind to such orbit-internal factors, would replace (S) by regularity.
3. **(S) with covariance through non-implemented automorphisms or σ_I homomorphisms, or antilinear I.** Step 1 needs only W = σ(V); the span lemma then constrains σ.
4. **Matter-term translation behaviour.** This is the only action ingredient that sees κ.
5. **(Tr) or norm continuity from finite-N regularization.** Only the literal recorded form needs it.
6. **A regulator on the shifts.** Expected to reproduce the existing no-go.

## Recommended disposition
Integrate as-is at ordinal 137: an insert-only splice of `payload_src_r1.tex`, CRLF-normalized plus one trailing blank CRLF, immediately before the unique two-line anchor `\paragraph{Missing step.}` / `An error-controlled identification of the algebraic inclusion generated` at PRE L2111. The integrator must re-hash PRE first. The next 3(a) full scan is due at ordinal 138.

| Pin | Value |
|---|---|
| PRE | fb8ad0be812e1ab782558cd6ccf23f9e1a6cb355, 1,282,333 B |
| SRC | 2af56723617d904b2702e8be6a649310cef161ae, 8,733 B, 43 LF lines |
| INS | 18f372639f51c391911583bc171f96ee6b0efdc0, 8,778 B, 44 CRLF |
| POST | d10cee0251cc955ae38193bc305f00ff68dfe036, 1,291,111 B; payload at POST L2111-2154, anchor at L2155 |
| Closer | "and close nothing in Problem~A." 29 → 30 |

## Corrected snippet
None required. The optional touches in Findings 1-2 need no new assumptions.

END OF REVIEW 213-r1
