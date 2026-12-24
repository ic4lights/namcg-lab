# Proposal 278-b-dirac-lemmas-L-U, round 3

## Result

**Round 3 (review-r2 finding 1, P2-3).** The only change from r2 is that the review-r2 "Corrected snippet" is
applied verbatim to the payload source. In the new paragraph, the two lines
"… The first variation at \(\tau=0\) and the remainder of second order are therefore …" are replaced by
"… For \(T_n\) the derivative in \(\tau\) at \(\tau=0\) and the remainder of second order in \(\tau\) are therefore …".
This removes the naming clash with the closer, where "the first variation" means the ε-variation dT_n/dε of item 277.
The mathematics, the claim, the two item-277 in-line replacements, the anchor and every other byte of the payload are
unchanged from r2. The r2 text follows. Its statements about rounds 1–2 are kept as the record of those rounds.

Round 2 takes **option (B)** of review-r1 finding 1. The review's option-(B) snippets are applied verbatim: the
generator extracts each one from `review-r1.md` (sha1 pinned) and asserts byte equality, with drift controls.
Findings 2–4 are applied verbatim. Finding 5 is answered below in the proposal text.

What is established, given the named inputs (ALT, Löwner, the diamagnetic inequality for the Friedrichs-AB part, and
H_geo for non-spherical Σ). This is unchanged from r1 and confirmed in the review's "Scope of what is established":
- the constants C1–C7;
- Lemma L (L1, L2, L-a, L-b);
- (U1) and (U2), uniform in a, τ, s ≤ s₀ and δ/√s;
- R3 with the explicit remainder O(nκ²A_G) + O(n√s) + O(1) + E_loc;
- R4 with remainder **O(s^{-1/2})**, both for base-smooth and for doubled data;
- no s⁻¹ ln s term in T_n;
- (SI) for the less-singular extension;
- 1/(1−2|a|) does not appear in Lemma U.

What is **not** established: (U3), the bound on the second-order-in-W remainder of the first variation. Without it
there is no O(1) remainder in R4 for base-smooth data. The item-277 paragraph now records this one item as
"sketched, not written out", and the new paragraph's closer names it.

The coefficient of s⁻¹ that item 273 consumes is unaffected. R3 uses only (U1) and (U2), and R4's s⁻¹ coefficient
survives an O(s^{-1/2}) remainder.

I attempted option (A) within this round and stopped. The bounded attempt located the missing ingredient exactly:
- The matched-telescoping and resolvent-borrowing argument of §A below handles every first-order term. It also
  handles the one second-order type the review found valid, Δ²F₂ in the middle slot.
- It fails on precisely the five types the review enumerates. Each of them has a stretch between consecutive heat
  factors that carries three insertions.
- Each of those five types is closed by one statement: the domain lemma (DL) for χW below. I could not prove (DL)
  this round.
- So (DL) is avenue 1 for the next package.

## Target and status

- **Problem:** B (Dirac sector δS_D = 0 and area term). Ledger label, verbatim and unchanged:
  `Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL.`
- **ch17:** "CRITICAL PATH; OPEN". No discrepancy; the review re-checked this.
- **Original target:** derive δS_D = 0 from the microscopic dynamics, together with the area term.
- **This package:** a sub-lemma of the item-277 → item-273 supply chain. It writes out the trace-norm estimates
  that items 277's R3 and R4 rest on.
- **Classification:** DERIVED within the PROGRAMME-CONDITIONAL class of item 277 (`ass:dictionary`,
  `ass:emergent-op`, `ass:lorentzian`). The stationarity step is not touched.
- **Dependencies:** item 277 (setting, R1–R4), item 275 (edge estimate, straightening), item 273 (consumer).

## Source reading

Digest plus targeted reads.
- r3: live appH re-hashed `c2bc9e9f45bbe4480d0aa74c5e59d8960c5b0ca5`, 1,567,674 B (= PRE). `review-r2.md` read in
  full from disk, sha1 `e1624e87d3dffc1c477ee7909f150302c5ca26a3`, 13,040 B. The r3 generator extracts both
  fences of its "Corrected snippet" from this file.
- I re-hashed the live appH: `c2bc9e9f45bbe4480d0aa74c5e59d8960c5b0ca5`, 1,567,674 B. This equals the PRE pin.
- `review-r1.md` was read from disk after the orchestrator's note: sha1 `0cb0ae671b97ad7848789eeab6d7a388b79dbfc6`,
  15,184 B. All snippets are extracted from this file.
- r1 sources were read for the r1 package (appH L2200–2236, L3969–4168; ch17 L121–135). In r2 the generator
  re-checked the item-277 paragraph spans and the anchor, each exactly once.
- No definition, assumption, scope statement or status passage changes, so no full scan is required of the
  researcher. The review notes that the gatekeeper's ordinal-192 full scan is pending.
- No file was unreadable.

## Research and reasoning

r1 §§0–8 carry over unchanged, except where this section corrects them: §2 (L-b) threshold, §3 Step 4 (U3) and the
Step 4 write-out, §4 R4(c) and its result line, and §4 "∂_τh_τ bounded". The r1 scripts and outputs are unchanged
and were re-run byte-identically by the gatekeeper.

### A. Option (A) attempt: what the bounded argument handles and where it stops

**Matched telescoping.** Write F = X·Y·Z with X = Z = P = e^{-λ²/4} and Y = F₂ = −iλe^{-λ²/2}. Telescope with
τ-factors on the left and 0-factors on the right:

  F(A_τ) − F(A_0) = (X_τ−X_0)Y_0Z_0 + X_τ(Y_τ−Y_0)Z_0 + X_τY_τ(Z_τ−Z_0).

In each difference, (D1) produces U_τ(t−σ)·iτχW·U_0(σ), with U_τ(r) := e^{irA_τ}. Here:
- U_τ stands next to τ-factors, and it commutes with every function of A_τ;
- U_0 stands next to 0-factors, and it commutes with every function of A_0.

So no bridging between A_τ and A_0 is needed. This removes the bridging step of r1 Step 4. It is the "order in which
bridging and localisation are applied" that finding 5 asks for: none is needed.

**Resolvent borrowing.** Let R_σ := (1−K_σ)^{-1}, σ ∈ {0, τ}. R_σ commutes with U_σ(r) and with every heat factor
h(A_σ). An insertion M ∈ ℬ that is separated from a heat factor h(A_σ) only by unitaries U_σ can be written in either
of two ways:
- M·U_σ·h(A_σ) = [MR_σ]·U_σ·[(1−K_σ)h(A_σ)];
- h(A_σ)·U_σ·M = [h(A_σ)(1−K_σ)]·U_σ·[R_σM], where ‖R_σM‖ = ‖M^*R_σ^*‖, R_σ^* = (1+K_σ)^{-1} (K is skew), and M^* ∈ ℬ, so (B1) applies with K → −K.

The bracketed factors are bounded: ‖MR_σ‖ ≤ (2+vL)w_M by (B1), and ‖(1−K)h(A)‖ ≤ sup|1+iλ||h(λ)| at the fixed heat
times. Hence a stretch of factors between two consecutive heat factors (cyclically) can carry **at most two**
insertions: the leftmost borrows from the left heat factor and the rightmost from the right one.

**Enumeration (cyclic order B, X, Y, Z).** A varied slot loses its heat factor and contributes its insertion(s).
- First order (ΔX, ΔY, ΔZ): the stretches are [B, W], [W] and [W, B], so the argument passes. This is (U2).
- Second order:
  - ΔΔY gives the stretch X..Z [W, W]: **passes**.
  - ΔΔX gives [B, W, W]: **fails**.
  - ΔΔZ gives [W, W, B]: **fails**.
  - ΔXΔY gives [B, W_X, W_Y]: **fails**.
  - ΔYΔZ gives [W_Y, W_Z, B]: **fails**.
  - ΔXΔZ gives [W_Z, B, W_X]: **fails**.

  This is exactly the review's classification: only Δ²F₂ in the middle slot passes.
- Refining F into N > 3 heat slots does not help. The two slots next to B are τ-dependent, and a second-order term that
  varies one of them, or varies both, always puts three insertions in the stretch that contains B.

**What closes all five.** In a three-insertion stretch [M₁, M₂, M₃], let M₁ borrow R from the left and M₂ borrow R
from the right, through M₃. That needs M₃ to borrow R², with (1−K)M₃R² bounded, or the mirror statement for M₁. Every
failing stretch has χW at one end. So the single statement

  **(DL)** sup_{τ∈[0,1], σ∈{0,τ}} ‖(1−K_σ)·φ_QχW·R_σ²‖ ≤ C w_W(Q)·(polynomial in the cut-off constants),
  that is, χW maps Dom(K_σ²) into Dom(K_σ) with cell-local bounds,

closes all six second-order types and gives (U3) with the weight w_B w_W w_W. This is the domain lemma that review
finding 1 names.

**Why (DL) is not proved here.** It needs a description of Dom(K_σ²) for the less-singular extension: the second-order
singular asymptotics at u = 0, and their behaviour under the u-dependent coefficients of W. The tangential part of W
commutes with K_N on the product, and multiplication by a smooth function vanishing at u = 0 maps r^{-|a|}h into
r^{1−|a|}-type terms. Both are encouraging. But I have not checked the angular-channel structure of W's
normal-coefficient terms against the extension condition, or the τ-uniformity of Dom(K_τ²). Under the
bounded-effort rule I take option (B).

### B. Finding 5: one first-order term written out in full

This is the term T₂(Q) := Tr(φ_Q²·B·X_τ(Y_τ−Y_0)Z_0) for one copy (fixed twist), with B ∈ ℬ and p(λ) := e^{-λ²/8}, so
that X = Z = p².

1. **Duhamel.** By (D1), weakly on 𝒟 × 𝒟 and extended to L² in the second slot,

   Y_τ − Y_0 = (i/2π)∫Ŷ(t)∫_0^t U_τ(t−σ)(iτχW)U_0(σ) dσ dt.

   Here |Ŷ(t)| ≤ C(1+|t|)e^{-t²/2}, so ∫|Ŷ||t| < ∞.
2. **Cell partition next to the insertion.** χW = Σ_{Q'} φ_{Q'}²χW = Σ_{Q'} [φ_{Q'}(χWφ_{Q'}) + φ_{Q'}[φ_{Q'}, χW]].
   The commutator is of order zero, supported in Q'⁺, with norm ≤ L·w_W(Q'). It is handled like the main term with
   one fewer resolvent, so only the main term is written.
3. **Factorisation of the integrand.** Using [U_τ, X_τ] = [U_τ, R_τ] = 0, [U_0, Z_0] = [U_0, R_0] = 0, and
   R_σ(1−K_σ) = 1 on 𝒟:

   J_{Q'}(t,σ) := φ_Q²B X_τU_τ(t−σ)φ_{Q'}·iτχWφ_{Q'}·U_0(σ)Z_0 = iτ·φ_Q·α₁·α₂·α₃·α₄·α₅,

   with
   - α₁ = φ_QBR_τ;
   - α₂ = (1−K_τ)p(A_τ)U_τ(t−σ)p(A_τ)φ_{Q'};
   - α₃ = χWφ_{Q'}R_0;
   - α₄ = (1−K_0)p(A_0)U_0(σ);
   - α₅ = p(A_0).

   Cyclicity moves the leading φ_Q to the end: Tr J_{Q'} = iτ·Tr(α₁α₂α₃α₄·p(A_0)φ_Q).
4. **Norms.**
   - ‖α₁‖ ≤ (2+vL)w_B(Q). Locality gives φ_QB = φ_QBφ̃_Q. Then apply (B1) with w = R_τv, ‖K_τR_τ‖ ≤ 1, ‖R_τ‖ ≤ 1 and
     ‖[K, φ̃]‖ ≤ vL.
   - ‖α₃‖ ≤ (2+vL)w_W(Q'⁺). Locality gives χWφ_{Q'} = φ̃_{Q'}χWφ_{Q'}. Apply (B1) on the enlarged cell to
     w = φ_{Q'}R_0v, with ‖Kφ_{Q'}R_0v‖ ≤ ‖φ_{Q'}KR_0v‖ + vL‖R_0v‖.
   - ‖α₄‖ ≤ c₁ := sup_λ (1+λ²)^{1/2}e^{-λ²/8}, since U_0 is unitary and |1+iλ| = (1+λ²)^{1/2}.
   - ‖p(A_0)φ_Q‖₂ ≤ s₃N₃(φ_Q), with s₃ := sup(1+λ²)^{3/2}e^{-λ²/8} and N₃(φ) := ‖(1+iA)^{-3}φ‖₂ ≤ (1+vL)²m_*³ by (C6),
     applied with K → −K, which the argument allows.
   - α₂ is the off-diagonal HS factor. Its symbol is h_r(λ) := (1+iλ)e^{-λ²/4}e^{irλ} with r = t−σ. By locality of B
     the left end is localised at Q⁺: write α₁ = φ_QBφ̃_QR_τ = φ_QBR_τφ̃_Q − φ_QBR_τc(dφ̃_Q)R_τ by (C6). In both pieces
     the factor to the left of h_r(A_τ)φ_{Q'} is a cut-off supported in Q⁺, with norm ≤ max(1, L), times a factor of
     norm ≤ (2+vL)w_B(Q). (In the second piece the trailing R_τ is absorbed into h_r, giving symbol e^{-λ²/4}e^{irλ}.)
     The finite-propagation tail bound, (L2) with Φ = 0 and the transform of h_r translated by r, then gives

       ‖φ̂_Q h_r(A_τ)φ_{Q'}‖₂ ≤ C(1+R)^{7}e^{-(R−|r|)_+²/c}N₃(φ_{Q'}),  with R := d(Q⁺, Q'⁺)/v.
5. **Assembly for one copy.**

     |T₂(Q)| ≤ (τ/2π) Σ_{Q'} ∫|Ŷ(t)| ∫_0^{|t|} |Tr J_{Q'}(t,σ)| dσ dt
            ≤ Cτ w_B(Q) Σ_{Q'} w_W(Q'⁺) ∫|Ŷ(t)||t|(1+R)^7 e^{-(R−|t|)_+²/c} dt
            ≤ C'τ w_B(Q) Σ_{Q'} w_W(Q'⁺) e^{-c' d(Q,Q')²}.

   For the last step, split |t| ≤ R/2, where the tail factor is ≤ e^{-R²/4c}, from |t| > R/2, where |Ŷ| ≤ e^{-R²/8}.
   Fubini and the exchange of Tr with the (t, σ) integral are justified by the uniform trace-norm bound and
   ∫|Ŷ||t| < ∞.
6. **Relative decay.** Tr_rel compares the a-copy with the 0-copy. There are two cases.
   - d(Q, Q') > d_Q/2: bound each copy separately by step 5. This gives e^{-c'd_Q²/4}.
   - d(Q, Q') ≤ d_Q/2: then Q' lies at distance ≥ d_Q/2 from Σ', and the whole chain lives in the gauge ball B_Q.
     Restrict to |t| ≤ d_Q/(16v); the rest is ≤ e^{-cd_Q²} through Ŷ. Then compare the a-copy with the
     G_Q-conjugated 0-copy one function factor at a time (telescoping over the factors). Use (L1) for a differing
     bounded factor and (L2) for a differing HS factor, with f_r = e^{irλ}λ^je^{-θλ²}, for which (L1) and (L2) hold
     with R replaced by R − |r|. The factors B, χW and the cut-offs are intertwined by G_Q (L-b), so each piece of the
     difference is ≤ C w_B(Q)w_W(Q'⁺)e^{-cd_Q²}.

   Since min(e^{-cd_Q²}, e^{-c'd(Q,Q')²}) ≤ e^{-c''(d_Q² + d(Q,Q')²)}, this term contributes to (U2) exactly the
   right-hand side recorded in the payload.

The other two first-order terms are mirror images. In (ΔX)Y_0Z_0, B borrows from Z_0 on its left (cyclically) and χW
borrows from Y_0 through U_0. In X_τY_τ(ΔZ), B borrows from X_τ through U_τ and χW borrows from Y_τ.

### C. Finding 5: the d_Q threshold in (L-b)

The cut-offs used are supported in the radius-(1 + j/2) enlargement, j ≤ 4, so within distance 3 of Q. Lemma L needs
dist(supp, ∁B_Q) ≥ vR_Q = d_Q/4 on the ball of radius d_Q/2. So d_Q/2 − 3 ≥ d_Q/4, which means **d_Q ≥ 12**, not
d_Q ≥ 4 as in r1. Cells with d_Q < 12 are finitely many per unit area. They are absorbed into C exactly like the
d_Q < 8 cells of Step 2, which become d_Q < 12. The constants change; the form of (U1)/(U2) does not.

### D. Finding 5: ∂_τh_τ is bounded (heat Duhamel)

Let h_τ := e^{-θA_τ²}, θ = ½. For y, w ∈ L², set u := e^{-(1−r)θA_τ²}y and v := e^{-rθA_0²}w, both in 𝒟 for
0 < r < 1. Then g(r) := ⟨e^{-(1−r)θA_τ²}y, e^{-rθA_0²}w⟩ satisfies

  g'(r) = θ[⟨A_τ²u, v⟩ − ⟨u, A_0²v⟩] = θ[⟨A_τu, (A_τ−A_0)v⟩ + ⟨(A_τ−A_0)u, A_0v⟩].

This uses only u, v ∈ 𝒟 and A_τ − A_0 = iτχW defined on 𝒟. Hence

  ⟨y, (h_0 − h_τ)w⟩ = θ∫_0^1 [⟨A_τu, iτχWv⟩ + ⟨iτχWu, A_0v⟩] dr.

The bounds are:
- ‖A_τe^{-(1−r)θA_τ²}‖ ≤ c((1−r)θ)^{-1/2};
- ‖χWe^{-rθA_0²}‖ ≤ ‖χWR_0‖·‖(1−K_0)e^{-rθA_0²}‖ ≤ C(1 + (rθ)^{-1/2});
- the second term is symmetric.

The integrand is O((1−r)^{-1/2}(1 + r^{-1/2}) + (1 + (1−r)^{-1/2})r^{-1/2}), which is integrable. So
‖h_τ − h_0‖ ≤ C_hτ. The same identity centred at any τ₀ gives the difference quotient. Its integrand converges strongly
as τ → τ₀, because the heat semigroups are norm-resolvent continuous in τ: ‖(K_τ − K_{τ₀})R_{τ₀}‖ ≤ C|τ−τ₀|. By
dominated convergence ∂_τh_τ exists weakly, and ‖∂_τh_τ‖ ≤ C_h.

This replaces r1's appeal to unitary Duhamel for boundedness. The pairing is singular in r at first order only, and
there it is integrable. The trace identity Tr(h∂h) = Tr(iχW·h h′(A)) still uses (D1) to evaluate, as in r1 §4. There
h∂h = h₁(h₁∂h), with h₁ = e^{-θA²/2} localised HS, so the product is trace class.

### E. R4 corrected (option B)

- (a) Product pairings: unchanged, O(s^{-1/2}) or O(1).
- (b) First order in W: unchanged, O(1) by (U2).
- (c) Second-order remainder: equals [the whole difference Tr_rel(V̂[F(A_1)−F(A_0)])] − (b). The whole difference is
  ≤ CΣw_V̂w_We^{-c(...)} ~ (A_G/s)ε = κA_G s^{-1/2} by (U2). So (c) = O(s^{-1/2}).
- **Result:** dT_n/dε = (n²−1)/(6n)·δA_G/(4πs) + O(s^{-1/2}) for base-smooth and for doubled data. The O(1) for
  base-smooth data is conditional on (U3), that is on (DL). The s⁻¹ coefficient is unaffected, and O(s^{-1/2}) also
  excludes s⁻¹ ln s.

## Claim classification

| # | Claim | Class |
|---|---|---|
| L1–L8 | constants C1–C7, Lemma L, local trace ideals (r1) | derived, given ALT / Löwner / diamagnetic (Friedrichs-AB part) / H_geo |
| L9′ | (U1), (U2), uniform in a, τ, s, δ/√s; one first-order term written out in full (§B) | derived given L1–L8 |
| L9″ | (U3) | **unresolved**: needs (DL) |
| L10 | R3: T_n = (n²−1)/(6n)·A_G/(4πs) + O(nκ²A_G) + O(n√s) + O(1) + E_loc | derived within the class |
| L11′ | R4 remainder O(s^{-1/2}) (base-smooth and doubled) | derived within the class |
| L11″ | R4 remainder O(1) for base-smooth data | conditional on (DL) |
| L12 | no s⁻¹ ln s in T_n; (SI) scale invariance; 1/(1−2\|a\|) outside Lemma U | derived (r1; unchanged) |
| L13 | ∂_τh_τ bounded (heat Duhamel, §D) | derived |
| L14 | (L-b) threshold d_Q ≥ 12 | derived (corrects r1) |
| L15 | the five failing second-order types are exactly those with a three-insertion stretch; (DL) closes all six | derived (combinatorial, §A) |
| L16 | (DL) itself | unresolved |
| — | Problem B stationarity, matrix selection of replica / pairing / extension | unresolved (untouched) |

## Proposed changes

File: `chapters/appH-microscopic-proofs.tex` only. Live PRE `c2bc9e9f45bbe4480d0aa74c5e59d8960c5b0ca5`, 1,567,674 B. No
label added, no `\ref`, no `\cite`, no bib change.

**Edit 1 (in-line, item-277 paragraph, PRE L4116).** OLD, exactly once:
```
phase; the trace-norm estimates, from finite propagation speed and the local trace ideals of the resolvent, are only
sketched here.
```
NEW: review F0, verbatim, with CRLF:
```latex
phase; the trace-norm estimates, from finite propagation speed and the local trace ideals of the resolvent, are
given in the next paragraph.
```

**Edit 2 (in-line, item-277 paragraph, PRE L4160).** OLD, exactly once:
```
constant proper-time limits; the
trace-norm estimates of the localisation and of the remainders of the Duhamel expansion are sketched, not written out.
```
NEW: review F1, verbatim, with CRLF:
```latex
constant proper-time limits; the
trace-norm estimates of the localisation and of the remainders of the Duhamel expansion are those of the next
paragraph, with the inputs stated there, except the bound of the remainder of second order in \(W\) of the first
variation for data smooth on the base, which is sketched, not written out.
```

**Edit 3 (insertion).** The new paragraph goes immediately before the single anchor
`\paragraph{The interface-deformed cone operator (model classification; not closure).}` (PRE L4169), after the blank
line that closes the item-277 paragraph. The text is `payload_src_r3.tex` (LF; CRLF payload `payload_r3_crlf.tex`,
8,860 B, 108 CRLF).
In r3 the source is `payload_src_r2.tex` with the review-r2 fence OLD (two lines, source L80–81) replaced by the
fence NEW, byte for byte. Nothing else differs (`diff payload_src_r2.tex payload_src_r3.tex` shows only L80–81).

It is r1's payload with these review-(B) edits:
- Insertions I0 → F2;
- second display `,` → `.`;
- I3 deleted;
- Remainders I4 → F3;
- ln s sentence I5 → F4 (OLD matched by the review's prefix and suffix around its ellipsis);
- closer I6 → I7 and I8 → I9.

There are also five whitespace-only line-break moves next to inserted snippets, to keep source lines ≤ 133
characters (space ↔ LF; no TeX difference). Every replacement text is byte-identical to the review.

```latex
\paragraph{The trace-norm estimates for the curved closed boundary (derivation within the class; not closure).}
The estimates used in the preceding paragraph are the following. In units with \(s=1\) the surface is
\(\Sigma/\sqrt s\), with curvature \(\varepsilon=\kappa\sqrt s\), area \(A_G/s\) and tube radius \(\delta/\sqrt s\); the
coefficients of \(W\) are at most \(\varepsilon\lvert u\rvert/(1-\kappa\delta)\) on the tangential derivatives and of order
\(s\lvert\nabla\mathfrak k\rvert\lvert u\rvert\) in order zero. Let \(K\) be \(K_{\mathrm{prod}}+\tau\chi W\),
\(0\le\tau\le1\), for a twist \(a\), \(\lvert a\rvert<\tfrac12\), or the extension of the preceding paragraph, and
\(A=\mathrm iK\).

\emph{Constants.} The principal symbol of \(K\) is \(\gamma\cdot(\xi_N,(1+\tau M)\xi_T)\), with
\(M=u^2\mathfrak k(1-u^2\mathfrak k)^{-1}\), and \(\lvert\gamma\cdot\eta\rvert=\lvert\eta\rvert\), so \(K\) propagates with
speed at most \(v=1/(1-\kappa\delta)\) in the product metric. With \(\alpha=\sqrt2\,\kappa\delta/(1-\kappa\delta)<1\) and
\(C_0\) the constant of the relative bound, \(\lVert(1-K_{\mathrm{prod}})w\rVert\le b\lVert(1-K)w\rVert\) with
\(b=(1+C_0)/(1-\alpha)\). Hence \(1-K^2\ge b^{-2}(1-K_{\mathrm{prod}}^2)\) as forms on the common domain, and
\((1-K^2)^{-1}\le b^2(1-K_{\mathrm{prod}}^2)^{-1}\).

\emph{Local trace ideals.} On a two-component block of the normal plane, with \(z=\lvert u\rvert^2/2t\), the diagonal of
\(e^{tK_N^2}\) is at most \((4\pi t)^{-1}(2+c_Ez^{-\lvert a\rvert})\). The regular Bessel orders give at most the free
value, by the diamagnetic inequality, and the reversed order adds
\(\tfrac2\pi\sin(\pi\lvert a\rvert)\,e^{-z}K_{\lvert a\rvert}(z)\le c_Ez^{-\lvert a\rvert}\), with
\(c_E=\max_{0\le x\le1/2}2^x/\Gamma(1-x)<1.005\). For \(\varphi\) supported in a cell of unit size, the inequality above,
the Araki--Lieb--Thirring inequality and the product heat kernel give
\[
  \lVert\varphi(1-K)^{-1}\rVert_6^6\le b^6\int\varphi^6(x)\,\frac12\int_0^\infty t^2e^{-t}
  \operatorname{tr}e^{tK_{\mathrm{prod}}^2}(x,x)\,\mathrm dt\,\mathrm dx=:m_*^6 .
\]
This is finite and uniform in \(\lvert a\rvert\le\tfrac12\), in \(\tau\) and in \(s\le s_0\), given a bound on the heat
kernel of \(\Sigma/\sqrt s\) that is uniform in \(s\); on a sphere of radius \(\rho\), \(4\pi t\,k_t\le3(1+t/\rho^2)\).
For the operator of the preceding paragraph the same holds with a factor from a quadratic partition of unity
\(\sum_i\zeta_i^2=1\), since \(\sum_i\lVert K\zeta_iw\rVert^2=\lVert Kw\rVert^2+\sum_i\lVert c(\mathrm d\zeta_i)w\rVert^2\),
and with the flat bound away from \(\Sigma\). Commuting cut-offs through the resolvent,
\([(1-K)^{-1},\varphi]=(1-K)^{-1}c(\mathrm d\varphi)(1-K)^{-1}\), gives
\(\lVert\varphi(1-K)^{-3}\rVert_2\le(1+vL)^2m_*^3\) for nested cut-offs with gradients at most \(L\).

\emph{Localisation.} Write \(f(A)=(2\pi)^{-1}\int\hat f(t)e^{\mathrm itA}\,\mathrm dt\) for
\(f(\lambda)=\lambda^je^{-\theta\lambda^2}\), \(j\le2\), \(\theta\le1\), and let \(f_R\) have \(\hat f\) cut off smoothly
at \(\lvert t\rvert=R\ge1\). Suppose \(K_1\) and \(K_2\) agree up to a local unitary \(\Phi\), a gauge phase or the map
of the Fermi tube, on the \(vR\)-neighbourhood of the supports of \(\varphi\) and \(\varphi'\). By finite propagation
speed the parts \(f_R\) then agree, and
\[
  \lVert\varphi[f(A_1)\Phi-\Phi f(A_2)]\varphi'\rVert_1
  \le2(1+vL)^4m_*^6\,C_{j,\theta}(1+R)^{12+j}e^{-R^2/16\theta},
\]
where \(\sup_\lambda(1+\lambda^2)^6\lvert f-f_R\rvert\le C_{j,\theta}(1+R)^{12+j}e^{-R^2/16\theta}\) follows from the
\(L^1\) norms of the derivatives of the cut transform up to order \(12\), and \(m_*\) is the larger of the two
constants. Summed over cells, this replaces the
operator of the preceding paragraph by the tube operator up to \(O(s^{-1}e^{-\delta^2/Cs})\). On a cell at distance
\(d\) from \(\Sigma\) it identifies the copy with holonomy with the copy without, through the gauge phase, up to
\(O(e^{-cd^2})\).

\emph{Insertions.} Let \(B\) be bounded relative to \(K\) on each cell \(Q\), with weight \(w_B(Q)\):
\[
  \lVert\varphi_QBw\rVert\le w_B(Q)\bigl(\lVert K\tilde\varphi_Qw\rVert+\lVert\tilde\varphi_Qw\rVert\bigr),
\]
where \(\tilde\varphi_Q=1\) near the support of \(\varphi_Q\). This covers the tangential terms of \(W\) and \(\hat V\), by the
Lichnerowicz bound; the normal terms whose coefficients vanish at \(u=0\), by the edge estimate; \(\lambda K_N\) and
\(\varphi\gamma^1\gamma^2K_N\); and the terms of order zero. Each trace is split over cells and factorised into two
Hilbert--Schmidt factors \(\varphi_Qe^{\theta K^2}\) and bounded factors. Each insertion is taken together with an
adjacent heat factor, on the left or, through its adjoint, on the right. A difference \(g(A_\tau)-g(A_0)\) is written as
\[
  \frac{\mathrm i}{2\pi}\int\hat g(t)\int_0^te^{\mathrm i(t-\sigma)A_\tau}(A_\tau-A_0)
  e^{\mathrm i\sigma A_0}\,\mathrm d\sigma\,\mathrm dt ,
\]
which holds weakly on the common domain. In each term of first order \(B\) and the insertion are each adjacent to a
heat factor, so no insertion acts on the range of another, and no time integral is singular.
With the gauge phases, and with \(F(\lambda)=-\mathrm i\lambda e^{-\lambda^2}\),
\[
  \lvert\operatorname{Tr}_{\mathrm{rel}}(BKe^{K^2})\rvert\le C\sum_Qw_B(Q)e^{-cd_Q^2},
\]
\[
  \lvert\operatorname{Tr}_{\mathrm{rel}}(B[F(A_\tau)-F(A_0)])\rvert
  \le C\tau\sum_{Q,Q'}w_B(Q)w_W(Q')e^{-c(d_Q^2+d(Q,Q')^2)}.
\]
Here \(C\) and \(c\) depend only on \(\kappa\delta\), \(C_0\), \(m_*\) and
the cut-offs, and not on \(a\), \(\tau\), \(s\le s_0\) or \(\delta/\sqrt s\).

\emph{Remainders.} The weights grow at most polynomially in \(d_Q\), and at most \(C(1+d)A_G/s\) cells lie at distance
between \(d\) and \(d+1\) from \(\Sigma\). The sums are therefore at most \(CA_G/s\) times
\(\sum_d(1+d)^pe^{-cd^2}\), which does not depend on \(\delta/\sqrt s\). For \(W\) the weights are of order
\(\varepsilon^2(1+d_Q)^2\) for the even part and \(\varepsilon(1+d_Q)\) for the odd part, whose first order vanishes by
the reflection \(u\mapsto-u\). For \(T_n\) the derivative in \(\tau\) at \(\tau=0\) and the remainder of second order in
\(\tau\) are therefore \(O(\kappa^2A_G)+O(\sqrt s)\), the \(O(1)\) of the preceding paragraph.
For \(\hat V\) the product pairings and the terms of first order in \(W\) are bounded in the same way, the
dimension-one data and the Taylor remainders of the coefficients carrying a factor \(\sqrt s\) or \(s\); the
remainder of second order in \(W\) places two insertions next to each other, and these estimates bound it only by
\(O(s^{-1/2})\).
These bounds exclude a term in \(s^{-1}\ln s\). Such a term would arise from a relative density decaying like the
inverse square of the distance from \(\Sigma\), cut off at the tube radius, which the Gaussian factor excludes, or from
a density not integrable at \(\Sigma\), which does not arise, since no density is integrated pointwise and the bounds
are uniform as \(\lvert a\rvert\to\tfrac12\). A density of order \(r^{-2\lvert a\rvert-1}\) with a coefficient that does not
vanish at \(\Sigma\), whose absolute integral grows like \(1/(1-2\lvert a\rvert)\), comes only from a normal derivative
not of Dirac form. Such a term is not bounded relative to \(K\) on the less singular domain and does not occur here.

\emph{Scale invariance.} The bounds use that the domain condition at each point of \(\Sigma\) is invariant under the
dilations of the normal plane. The less singular extension keeps the singular function \(r^{-\lvert a\rvert}\) and no
other, so the rescaled operators carry no length besides \(\varepsilon\) and \(\Sigma/\sqrt s\), and the relative trace
of the normal plane is exactly \(a^2\) for every \(s\). An extension that fixes a ratio of the coefficients of the two
singular solutions carries a length \(L\). Its relative trace of the normal plane is then a nonconstant function of
\(s/L^2\), with a term of order \((s/L^2)^{\lvert a\rvert}\), and the expansion above would contain powers
\(s^{-1+\lvert a_k\rvert}\) (checked from the phase shift of the critical channel).

These estimates are for the setting of the preceding paragraph. They take as inputs the Araki--Lieb--Thirring
inequality, the operator monotonicity of the inverse, the diamagnetic inequality and a heat-kernel bound on
\(\Sigma/\sqrt s\) uniform in \(s\), stated above for the sphere.
They do not bound the remainder of second order in \(W\) of the first variation by \(O(1)\), and do not treat nonconstant backgrounds
at finite amplitude, second order in the variation or the terms of order \(s^0\), and do not show that the matrix state
selects this replica, this pairing or this extension.
Problem~B remains open and PROGRAMME CONDITIONAL.
```

**What stays.** Everything else in the item-277 paragraph and in appH is unchanged. In POST (r3) the anchor is at L4279.

**Stale passages elsewhere.**
- After the edit, "sketched" occurs exactly once in appH, inside Edit 2. The generator checks this.
- For the integrator only (not edited by me), the ledger and frontier wording for item 277/278 should read, for example:
  "trace-norm estimates given (item 278; inputs ALT, Löwner, diamagnetic, H_geo), except the second-order-in-W
  remainder of the first variation (U3), which stays sketched. R4 remainder O(s^{-1/2})."
- It must keep "at first order about the constant block".

## Verification scripts

All are in `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\278-b-dirac-lemmas-L-U\`. Run them from the repository root,
each capped at 10 min.
- The r1 scripts (normal_model, fps_tail, klp_teeth, constants_cells) and their `*_out.txt` are unchanged.
- All r1 and r2 files are untouched. This includes make_payload_r2.py, independent_post_r2.py, payload_src_r2.tex,
  payload_r2_crlf.tex, appH-spliced-r2.tex and cert_r2_out.txt.
- New in r3:
  - make_payload_r3.py, payload_src_r3.tex, payload_r3_crlf.tex, appH-spliced-r3.tex;
  - independent_post_r3.py, cert_r3_out.txt;
  - assemble_proposal_r3.py with its input r3_sections.txt. It builds this file from proposal-r2.md (sha1 pinned) and
    asserts that the Edit-3 fence equals payload_src_r3.tex byte for byte.

| Command | Checks | Expected invariant output |
|---|---|---|
| `python proposals/278-b-dirac-lemmas-L-U/make_payload_r3.py` | review-r2 sha pin; extracts the 2 fences (OLD, NEW); OLD exactly once in payload_src_r2.tex (sha pinned); src3 = src2 with OLD→NEW and identical prefix/suffix; NEW byte-equal once; r2-only wording absent; drift controls; item-277 OLD1/OLD2 spans unchanged from r2 and once each; PRE pin; kit guards + 23 CTRL; own guards (html-entity; backslash survival \rVert/\frac/\Gamma/\tau/\rho-synthetic/NEW \(T_n/NEW2 \(W); "sketched" exactly once inside NEW2); quote-check 12; independent slicing POST | `review-r2.md sha1 e1624e87…: 2 fenced blocks (OLD 184 B, NEW 215 B, two lines each)`; `SRC3 bdcbdad41e19a9b43fce9e7f56f9b15c5e9fbcf4 8751 … delta +31 B`; `r2-only wording … absent from src3: OK`; `CTRL-FIRED review-r2 sha drift; CTRL-FIRED NEW-fence drift (NEW not byte-equal); CTRL-FIRED src2 drift (OLD not found); CTRL-FIRED r2-wording absent-control (revert reintroduces it)`; `payload guards: CLEAN` + 23 `CTRL-FIRED`; `POST recomputed by slicing: OK dc4dce85d140b6cbee2a3178dbc3cf8fd592332a 1576724` |
| `python proposals/278-b-dirac-lemmas-L-U/independent_post_r3.py` | no kit and no generator. It rebuilds src3 from src2 and the review-r2 fences using a split parser, re-extracts NEW1/NEW2 from review-r1, splices by slicing and compares the result with appH-spliced-r3.tex | `src3 8751 B, new1 141 B, new2 333 B, payload 8860 B`; `INDEPENDENT POST dc4dce85d140b6cbee2a3178dbc3cf8fd592332a 1576724 == appH-spliced-r3.tex` |
| `python scripts/payload_kit.py cert <scratch-outside-repo> chapters/appH-microscopic-proofs.tex=proposals/278-b-dirac-lemmas-L-U/appH-spliced-r3.tex --probe "are given in the next paragraph" --probe "which is sketched, not written out" --probe "these estimates bound it only by" --probe "stated above for the sphere" --probe "the remainder of second order in τ"` | out-of-repo compile | `rc=[0, 0, 0, 0]`; 0 undefined / 0 multiply defined; bibtex warnings 0; `Overfull hbox: total 0, > 2.0pt 0, max 0.000pt`; 641 pages; 5 probes = 1; diff --check control FIRED; `CERT PASS` |
| `python proposals/278-b-dirac-lemmas-L-U/assemble_proposal_r3.py` | r2 sha pin; once-only replacements; Edit-3 fence == payload_src_r3.tex | `proposal-r3.md … | Edit-3 fence == payload_src_r3.tex; r2 wording absent; NEW once` |

**Probe note.** The literal probe "For T_n the derivative in" cannot match:
- pdftotext interleaves inline math with the surrounding text. The rendered line reads
  "…by the reflection the remainder of second order in τ u ↦ −u. For are therefore OT(n…".
- A first certificate run with that probe compiled cleanly, with rc [0,0,0,0], 0 undefined, 0 Overfull and the other
  four probes at 1. It reported `CERT FAIL` only because that probe scored 0.
- I then inspected a kept copy of the PDF text. In it, "the remainder of second order in τ" occurs exactly once, and
  "The first variation at" occurs 0 times.
- So the recorded certificate uses "the remainder of second order in τ" as the probe for the new sentence. It
  appears only in NEW, since the closer has "in W".
- The kept scratch tree was deleted.

**Kit lines** (make_payload_r3_out.txt):
- `payload guards: CLEAN`, then `CTRL-FIRED` for bom, bare-lf, bare-cr, control-byte, double-blank, trailing-ws,
  label, display-balance, inline-balance, brace-balance, long-inline, non-ascii, start, closer, closer-count,
  closure-claim, process-language, cite, new-label, escape-tail, inline-split, double-backslash-cmd and orphan-name
  (23 in all).
- The splice_report line `PRE` is the intermediate after Edits 1–2, unchanged from r2:
  `4d484cfd386f29a5553b9b67c296fdec52b909c7`, 1,567,864 B.
- `INS f9ed76d47f4403f9271c79b87f9276eba485d9dd 8860 B CRLF=108`.
- `POST dc4dce85d140b6cbee2a3178dbc3cf8fd592332a 1576724 B`. The anchor moves from PRE L4171 to POST L4279. The
  payload occupies POST L4171–4278.
- `DELTA OLD1->NEW1 +9 B, OLD2->NEW2 +181 B, INS 8860 B`. Check: 1,567,674 + 9 + 181 + 8,860 = 1,576,724. Against r2,
  +31 B = 215 − 184, which is len(NEW) − len(OLD).

**Hashes (sha1).**

| File | sha1 |
|---|---|
| make_payload_r3.py | `1ff70071f3128489bde483c84d18e2717fd161ad` |
| independent_post_r3.py | `a2aef360777e8f050d6abd5438be6a9cec61ad01` |
| payload_src_r3.tex | `bdcbdad41e19a9b43fce9e7f56f9b15c5e9fbcf4` |
| payload_r3_crlf.tex | `f9ed76d47f4403f9271c79b87f9276eba485d9dd` |
| appH-spliced-r3.tex | `dc4dce85d140b6cbee2a3178dbc3cf8fd592332a` |
| review-r2.md | `e1624e87d3dffc1c477ee7909f150302c5ca26a3` |
| review-r1.md | `0cb0ae671b97ad7848789eeab6d7a388b79dbfc6` |
| payload_src_r2.tex | `d2ff7fc00579608425069b78089b3c36acd2bb27` (unchanged) |
| proposal-r2.md | `53949ffa5af9799cb04c85e4623ce21439b26f2f` (unchanged) |

**Development history (r3).** The first run of make_payload_r3.py stopped at its own backslash-count assertion,
which I had wrongly pinned at 10. NEW has 20 backslashes and OLD has 12; the difference of 8 comes from the added
\(T_n\), \(\tau\) and \(\tau\). I corrected the pin before the saved run. No pinned file was edited after its hash was
recorded.

## Decisions Taken

0. **r3, review-r2 finding 1 (minor, required).** I applied the corrected snippet verbatim, without even a
   whitespace re-break, since its lines are ≤ 133 characters. I changed nothing else.
   - The rejected alternative was renaming the closer's "first variation" instead. That would edit text the review
     did not ask to change, and item 277 uses that name for dT_n/dε.
   - Mathematical content of the fix: for T_n, the τ-remainder is Tr_rel(χW[F(A_τ) − F(A_0)]). It has one B and one
     insertion and is covered by (U2). τ multiplies W, so second order in τ is second order in W for T_n. The O(1)
     that is not bounded is the one for dT_n/dε, which is (U3) and needs V̂ plus two insertions.

1. **RESEARCHER-DECISION (finding 1, U3): option (B) taken, after a bounded attempt at (A).**
   - **Attempt (A), §A.**
     - With matched telescoping and resolvent borrowing, the argument handles every first-order term and the
       second-order type ΔΔY (Δ²F₂, middle slot).
     - It does not handle ΔΔX, ΔΔZ, ΔXΔY, ΔYΔZ or ΔXΔZ, which are exactly the review's five.
     - The single statement (DL) would handle all six. (DL) is not proved.
     - No argument is offered for the five types, and nothing is called "written out" for them.
   - **Reason for (B).** I could not produce a complete, checkable argument for all six types in this round. The
     orchestrator's bounded-effort rule then requires (B).
   - **Effect on the item-273 chain.** The s⁻¹ area coefficient that item 273 consumes is unaffected (R3 and R4 at
     O(s^{-1/2})). Only R4's O(1) for base-smooth data waits on (DL).
   - **Rejected.**
     - Claiming (U3) through "the same argument". This is false, as the review shows.
     - An N-slot refinement. It does not remove the three-insertion stretches next to B (§A).
2. **Verbatim snippets.** All option-(B) and finding-2–4 texts are byte-identical to `review-r1.md`, checked by the
   generator against the pinned review.
   - The only liberty taken is five whitespace-only line-break moves next to the inserted snippets (space ↔ LF), to
     avoid 170-character source lines.
   - The closer reads "…by \(O(1)\), and do not treat … , and do not show …". The repeated "and do not" is kept
     because the snippet is verbatim.
3. **"sketched" guard.** It was adjusted to option (B): exactly one occurrence in the file, inside Edit 2 of the
   item-277 paragraph, with positive controls for an extra and for a removed occurrence.
4. **Finding 5.** This is proposal text only, as the review allows. I answer it with:
   - a full first-order term (§B), which uses matched telescoping, so no bridging is needed;
   - the d_Q ≥ 12 correction (§C);
   - heat Duhamel for ∂_τh_τ (§D).

## Milestone assessment

Routine (proposed milestone code: **none**). The package writes out trace-norm sub-lemmas of an accepted sub-premise:
item 277 → item 273, at first order about the constant block. No critical-path step is derived.

## Status-label recommendation

Current critical-path set, from ch17 and the ledger: A, B, C, D1, E, F, G-derived and N.
- **Affected:** B, unchanged at `Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL.`
- **Recommendation:** no label change.

## Author decision needed

None.

## Remaining open step

For the item-277 chain, ranked derivation-first. These are the avenues of review-r2, adopted:
1. **The domain lemma (DL)** for the less-singular extension, uniform in τ, with cell-local bounds.
   - It closes (U3) for all six second-order types and restores R4's O(1) for base-smooth data.
   - It needs Dom(K_τ²) at u = 0, the angular-channel action of W's normal coefficients, and τ-uniformity.
   - This is the positive-aimed next package.
2. Finite-amplitude nonconstant backgrounds for the item-273 class. L and U transfer to K-bounded perturbations with
   the same domain.
3. c_{−1/2} for L = 1 − 2N̂N̂ᵀ.
4. H_geo for general Σ (low value).

For the original target, the Problem-B stationarity step δS_D = 0 from the microscopic dynamics is untouched. So is
matrix-state selection, which is gated by A.

**Routed list from review-r2.** These were recorded for the orchestrator. They are pre-existing, item 278 did not
cause them, and none blocks it.
- New at ordinal 192:
  - pass-1 N1: hard-coded "Chapter~5" at appH L2230 and L2301; use `Chapter~\ref{ch:lorentz-decomposition}`.
  - pass-1 N2: the appH section titles for A and B differ from the ch17 titles. This is naming only.
  - pass-2 P2-1: at appH L4246–4248, restrict "Friedrichs, not one extension among many" for the Dirac sectors to
    the rays, or note that the Dirac sectors take the less-singular extension at Σ.
  - pass-2 P2-2 (optional): a local qualifier at the item-277 display O(1).
  - pass-3 P3-1: appH L6512, "the commutator … is not itself first-order" is false read literally; apply the
    attestation's smallest correction.
  - pass-3 P3-2: blank-line cosmetics.
  - pass-4 P4-1: stale ordinal back-references at appH L8352–8362 after item 102. Increment each by one, or name
    the paragraph.
  - pass-4 P4-2: blank-line cosmetics, and three consecutive closers at L8159–8163.
  - pass-5 F5: ch18 L33–54 omits Problems E and N from "What has not been obtained".
- Carried:
  - pass-1 F1: the dΓ_F defect at L1514–1519 (author decision);
  - pass-1 F2, F3, F5, F6;
  - pass-3 F1, F2, F3, R-h;
  - pass-4 F1 (G, R7) and F2 (H, R7), both author-only; F3; R-h;
  - pass-5 F1–F4;
  - gk267 F4–F6;
  - C1, C3–C14.

## Special instructions for the gatekeeper

- r3 review scope: the review-r2 diff only. All 31 manifest hashes are unchanged in this round (live appH is
  c2bc9e9f… / 1,567,674 B, and I wrote nothing outside the proposal folder), so the ordinal-192 full scan stays
  valid.
- Re-run `make_payload_r3.py`, `independent_post_r3.py` and `assemble_proposal_r3.py`. Then:
  - check that `diff payload_src_r2.tex payload_src_r3.tex` shows only L80–81;
  - check that POST is `dc4dce85d140b6cbee2a3178dbc3cf8fd592332a`, 1,576,724 B.
- Certificate: the probe for the new sentence is "the remainder of second order in τ". The requested literal "For
  T_n the derivative in" cannot match pdftotext output (see the probe note).
- Integrator plan, unchanged from review-r2:
  - single file, appH;
  - OLD1→NEW1 and OLD2→NEW2, each span exactly once;
  - insert payload_r3_crlf.tex immediately before the single anchor
    `\paragraph{The interface-deformed cone operator (model classification; not closure).}`, keeping the
    blank-line join.
- Ledger and frontier wording must keep "at first order about the constant block" and must name (U3)/(DL) as the
  remaining sketched item.
- Must not be asserted:
  - (U3), or that (DL) holds;
  - R4's O(1) for base-smooth data;
  - anything about nonconstant backgrounds or the stationarity step.

