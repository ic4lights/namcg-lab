# Proposal 275-b-dirac-ext-domain-variation, round 1

## Result

**Positive, derivation-grade, at first order about the frozen model.** For the Dirac sectors with antiperiodic gluing, take the frozen model of item 274: the flat Dirac field on the n-sheeted cover of R^4 branched over a plane Σ. Add first-order nonconstant data: frame/metric, weight and connection, smooth on the base, with bounded derivatives and supported near a bounded part of Σ. Then:

1. **Straightening (exact).** An explicit unitary U_ε does two things. It applies a spinor rotation to the frame adapted to Σ for G. It applies a y-dependent linear map u = (1 + s(y))u' of the normal planes, where s is the symmetric trace-free part of the normal block at Σ, together with the half-density factor.
   - It carries K_ε to K_0 + εV̂ + O(ε²).
   - In V̂, every normal-derivative coefficient vanishes at Σ, except in λK_N and φγ¹γ²K_N. Both of these annihilate the critical singular function.
   - The covariant less singular extension of item 274 is *defined and identified* as U_ε^{-1}D(K_0). It is choice-independent.
   - The removed term γ^i s_ij ∂_j = [Z, K_0], with Z = −(su)·∇, is exactly the term that C9 (item 274) showed to be domain-breaking.
2. **Existence (relaxes H_ext near the constant block).** These steps are elementary:
   - ‖K_0 w‖² = ‖K_N w‖² + ‖∂_y w‖²;
   - Lichnerowicz on the minimal domain;
   - the singular part is finite-dimensional per tangential momentum, of order r^{-|a|}.

   Together they give the edge estimate ‖χ r ∇_u w‖ ≤ C(‖K_0 w‖ + ‖w‖). So V̂ is K_0-bounded. The boundary form, of order r^{1−2|a|}, vanishes. Kato–Rellich then shows that the straightened operator is skew-adjoint on D(K_0) for data of small amplitude and small first derivatives. This holds at finite small amplitude, not only at first order.
3. **Domain-variation first-variation formula (exact on the fixed form domain).**
   dT_n/dε = 2s Tr_rel(V̂ K_0 e^{-sO_0}) = 2s Tr_rel(δK K_0 e^{-sO_0}) − 2s Tr_rel([Z, K_0] K_0 e^{-sO_0}).
   - The second term is the domain variation.
   - For the shear, both right-hand terms are integrals of r^{-2|a|-2} densities. These are not absolutely integrable and vanish only after the angular integration. The left side converges absolutely.
4. **Coefficient of s^{-1}.** dT_n/dε = (n²−1)/(6n) · δA_G(Σ)/(4πs) + O(1) for data smooth on the base, which includes the transition-matrix reading. The s^{-1/2} term vanishes by the point-reflection parity.
   - For Lipschitz principal coefficients with bounded order-zero terms (the doubled data with L = 1 − 2N̂N̂ᵀ), the remainder is O(s^{-1/2}).
   - The following do **not** enter the s^{-1} coefficient:
     - the trace-free normal-plane shear;
     - the normal conformal and rotation parts;
     - the mixed components;
     - the bending of Σ in G;
     - the weight and the connection.

**Answer to the dispatched question:** yes. With the domain-variation term included (equivalently, after straightening), a first-order trace-free normal-plane shear leaves the L_UV² (s^{-1}) area coefficient at the flat-cone Dirac value. So does more general first-order nonconstant data: the coefficient changes only through δA_G.

What this discharges, and what it does not:
- **Discharged:** the item-273 (6,2) premise at first order about the *frozen (planar)* model, without H_loc and with H_ext derived.
- **Not discharged:** the item-273 premise for its *balls*, where ∂D is curved at the constant block. That case needs the extension and the front-face structure of one fixed operator: flat G, closed curved ∂D, Dirac with the covariant extension. Under those, the formula of point 3 and the contraction of point 4 would transfer, as items 260/261 did for scalars.

Problem B remains OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL.

## Target and status

- **Problem B, ledger sec:status-B:** `Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL.` Not re-quoted from a fresh read this round. The appH ledger file is unchanged since item 274 (PRE pinned 9338f06b…), whose review verified it verbatim.
- **ch17:** Problem B is "CRITICAL PATH; OPEN".
- **Critical-path set:** A, B, C, D1, E, F, G-derived, N (per CLAUDE.md and items 273/274 reviews). No discrepancy found.
- **Target edges:** frontier chain 3, `B.dirac-ext.heat-kernel-structure-and-domain-variation-first-variation` (rank 8), bundled with `B.dirac-ext.first-order-trace-free-normal-plane-shear-frozen-cone` (rank 9). They share one derivation: the shear is the case of point 1 where V̂ = 0.
- **Original target:** the item-273 qualifier "For n_D>0 this also takes the local expansion … to hold for the Dirac sectors … which is not derived here". This is relaxed here at first order about the frozen model.
- **Dependencies:**
  - item 274 (frozen model, C1–C3, C9);
  - the fermion replica gluing paragraph (twists, less singular extension, a² + 1/6 per block);
  - item 260 (scalar first variation, structure analogue);
  - item 261 (scalar remainder, MV import, not used here).
- **Outcome class:** PROGRAMME-CONDITIONAL. It uses ass:dictionary, ass:emergent-op and ass:lorentzian as item 274 does. Within that class the sub-lemma is DERIVED.

## Source reading

Digest + targeted reads (`make_digest.py --check`: DIGEST CURRENT).

**PRE re-hashed live:** appH `9338f06baeb6d5819aa03a6d4628c3eaa7c6d6e5`, 1,549,001 B. Matches the dispatch.

**Read in full:**
- item-274 paragraph (payload_src_r2.tex = appH L3857–3968);
- proposal-274 r2 and review-274 r2;
- item-273 paragraph (L3768–3856);
- items 260/261 paragraphs (L3126–3285);
- the fermionic-content paragraph (L4463);
- the fermion replica gluing paragraph (L4468);
- the "Dirac fields on the replica built from the matrix algebra" paragraph (L4728–4760);
- the locality paragraph opening (L2806–2830);
- ledger blocks ## 257, 259, 260, 261. Blocks ## 273 and ## 274 were seen through their proposals and reviews.

**Not read:** the ch17 passages this round. They are unchanged since item 274, whose gatekeeper verified them; the status lines are cited from that verification. No full scan: no 3(a) scan is owed (ordinal 189), and 3(c) is not triggered (one inserted conditional paragraph, no definition, assumption, scope or status edit).

**Resume note:** this round was interrupted by a rate limit. On resume, all four on-disk files were re-read and both scripts re-run. Outputs were regenerated and are pasted below.

## Research and reasoning

**Setting.** K_ε is the first-order operator with square −O_f. It is assumed skew-symmetric for a smooth positive density, as presupposed by "the less singular self-adjoint extension of the first-order operator γ^μD_μ" (fermion replica gluing paragraph). Data are as in the Result.
- Representation: γ¹ = σ₁⊗1, γ² = σ₂⊗1, γ³ = σ₃⊗τ₁, γ⁴ = σ₃⊗τ₂.
- Twist decomposition (C1 of item 274): T_n = Σ_k (Tr_{a_k} − Tr_0), with |a_k| < ½.
- In the twist-a block (a > 0) the critical singular function is Φ = (0, (u¹ − iu²)^{-a}) ⊗ ξ, with K_N Φ = 0 (C2a).

**Step 1: harmful versus harmless terms (C3, C5).**
- *Harmful:* a constant normal block M acting on Φ gives γ^i M_ij ∂_j Φ of order r^{-a-1}, which is not L² in 2D, if M has a symmetric trace-free part (C3a, C3d).
- *Harmless:* the conformal part λ and the rotation part φJ annihilate Φ (C3b, C3c). Explicitly, the rotation part is φγ¹γ²K_N.
- *Mixed:* a tangential frame vector with a normal component, γ^μ c ∂_{u^i}, is harmful on Φ (C5b). The adapted spinor rotation exp(εcγ¹γ³/2) replaces it at first order by cγ¹∂_3, a tangential derivative, which is harmless (C5a).
- A normal frame vector with a tangential component, γ^i c ∂_μ, is harmless.

**Step 2: straightening (C4).** For constant s, x = (1 + εs)x' pulls K_ε = γ^i(1 + εs)_ij ∂_j back to K_0 exactly, at all orders (C4a). At first order δK = [Z, K_0] with Z = −(su)·∇ (C4b), and Z moves Φ out of the less singular span (C4c, which re-derives C9).

For y-dependent s(y), the y-derivative of (1 + s(y))u produces coefficients of order |u| times ∂_u. The rotation's y-derivative and the half-density produce bounded order-zero terms. The deviations of the frame from its values at u = 0 are O(|u|). Hence V̂ has three kinds of term:
- tangential derivatives with bounded coefficients;
- λ(y)K_N and φ(y)γ¹γ²K_N;
- O(|u|)·∂_u, and bounded order-zero terms.

**Choice-independence.** Different adapted choices differ by:
- rotations of the normal plane and of the tangent plane, which commute with γ¹γ² (C8b) or are tangential;
- maps equal to the identity at u = 0, which change singular functions by O(r^{1−|a|}) ∈ D_min.

**Step 3: edge estimate and existence.**
1. Write K_0 = K_N + K_T with {K_N, K_T} = 0 (C1c). The tangential γ^μ keep the less singular span, because they preserve the profile and commute with γ¹γ² (C2b, C6c). Hence ‖K_0 w‖² = ‖K_N w‖² + ‖K_T w‖², with ‖K_T w‖ = ‖∂_y w‖.
2. On C_c^∞(R² \ 0), twisted, K_N² = Δ (C1b), and integration by parts gives ‖∇w‖ = ‖K_N w‖. This passes to D_min by closure.
3. D(K_N) = D_min ⊕ span{χΦ_j}, which is finite-dimensional. The projection is graph-continuous. Also r∇(χΦ) ∈ L², since r·r^{-a-1} = r^{-a}.
4. These give ‖χ r ∇_u w‖ ≤ C(‖K_N w‖ + ‖w‖) in 2D. Fourier transforming in y gives the 4D estimate with the same constant (D(K_p) = D(K_N) for K_p = K_N + iγ^μ p_μ, and ‖K_N w_p‖ ≤ ‖K_p w_p‖).
5. Away from the tip the estimate is the flat ‖∇w‖ = ‖K_N w‖. So V̂ is K_0-bounded, with bound C × (data norms).
6. **Skew-symmetry on D(K_0).** V̂ is the derivative of operators that are skew on smooth functions supported away from Σ. Every element of D(K_0) is at worst O(r^{-|a|}) at Σ, so for bounded first-order coefficients the flux through |u| = r is O(r^{1−2|a|}) → 0.
7. Kato–Rellich, applied to i×(skew), gives the claim.

This is a self-contained elementary proof, not an import. Its finer points (graph-continuity of the singular coefficient, Fourier direct integral) are standard functional analysis. I classify it as derived, with those standard steps sketched.

**Step 4: first variation.** The form domain D(K_0) is fixed, and ‖K_ε w‖² is a holomorphic family of type (B) in ε. Duhamel in the form sense gives d/dε Tr e^{-sO_ε} = s Tr({K_0, V̂} e^{-sO_0}) = 2s Tr(V̂ K_0 e^{-sO_0}). The cyclicity is under the trace, which is localised by the compactly supported coefficients. Its Hilbert–Schmidt justification uses the local integrability of the r^{-2|a|-2} diagonal densities against |u|.
- Each twist's first variation is finite separately (compact support). The relative variation is their difference.
- Because the coefficients are multiplication operators, the frozen model is translation-invariant along Σ, and it is dilation-covariant, the result is an exact sum of ∫c(y,u) s^{-p} d̂(u/√s), with p = 3 for two-derivative terms and p = 5/2 for one-derivative terms.
- The relative densities d̂ were evaluated from Bessel mode sums (verify_densities.py). They behave as follows:
  - h ~ r^{-2|a|}, ∂h ~ r^{-2|a|-1}, ∂²h ~ r^{-2|a|-2} (N3);
  - Δh = ∂_s h ~ r^{-2|a|} (N2, N3): the leading singular term is harmonic;
  - they decay as e^{-2z} = e^{-r²/s} (N4, mpmath, 40 digits);
  - analytically, the Schläfli representation I_ν = (1/π)∫₀^π e^{z cos θ} cos νθ dθ − (sin νπ/π)∫₀^∞ e^{-z cosh t − νt} dt sends the first part to the free density, mode-summed, and the relative remainder is bounded by e^{-2z};
  - the needed moments are finite (N5);
  - tooth: the unweighted ∂² density is not integrable (N5 tooth).

**Step 5: s^{-1} contraction (exact).**
- *Tangential block:* tr(γ^μγ^λX) = δ^{μλ} tr X for X in the normal Clifford algebra (C7a), and ∫p_ν p_λ e^{-sp²} = δ/(8πs²) (C7c). This gives −c_μ^μ C_N/(4πs) = C_N δA_G/(4πs), because δ√h = −tr δe for the adapted tangential frame (C7d). The antisymmetric part drops.
- *Mixed:* these terms are odd in p, or tr(γ^iγ^λX) = 0 (C7b).
- *λK_N and φγ¹γ²K_N:* the density of K_N²e^{-sO_N} is ∂_s of the e^{-sO_N} density (N2). The relative normal traces of e^{-sO_N} and γ¹γ²e^{-sO_N} are dimensionless, hence s-independent, so these terms give 0.
- *Shear:* it is absorbed by U. In the angular-first sense the naive term vanishes as well, because the invariant SO(2) 2-tensors are α1 + βJ (C8a, C8c), and C8d is the tooth. But it is not absolutely convergent.
- *Normalisation:* C_N = Σ_k 2a_k² = (n²−1)/(6n) per Dirac field (N1, n = 2..12 exact). Per block, ∫h_rel = a² (N1, six twists, maximum deviation 6.6e-14). The componentwise-regular domain gives a² − |a| (T1).

**Step 6: s^{-1/2} and the remainder.** Under the point reflection (u, y − y0) → −(u, y − y0), lifted by Γ = γ¹γ²γ³γ⁴:
- Γγ^aΓ^{-1} = −γ^a (C6a), and Γ commutes with γ¹γ² (C6b), so it keeps the extension. It is central for the twist.
- Every term of K has odd Clifford degree (γ^a times ∂ or an even element). So the terms of the coefficients linear in u, and the order-zero terms at u = 0, are odd (C6d). Their frozen pairings vanish.
- The Taylor remainders are bounded by s|ξ|² (two-derivative terms) or √s|ξ| (order-zero terms) times finite moments. This gives O(1).
- For Lipschitz data the parity step fails, and only O(s^{-1/2}) holds.

**Literature.** None is cited in the payload. The Kato–Rellich theorem and Duhamel/holomorphic families of type (B) are textbook results, named and not cited. I did not read the edge-calculus literature on Dirac operators on incomplete edge spaces (for example the Albin–Gell-Redman work), and it is not cited. It is a possible lead for open avenue 1, not independently verified. Mazzeo–Vertman is not used.

**Comparison with the original target.** The item-273 premise needs the Dirac s^{-1} coefficient on nonconstant backgrounds at first order about the constant block, for small balls. This package gives it about the planar frozen model, which is the local model at every point of ∂D. The remaining gap is a single fixed operator at the constant block (curved closed ∂D). It is no longer about nonconstant data or the extension under shear.

## Claim classification

| # | Claim | Class |
|---|---|---|
| E1 | Harmful/harmless classification of constant first-order terms on the critical singular function; shear and mixed blocks harmful; λ, φ, tangential harmless (C3, C5) | established (exact) |
| E2 | Straightening U_ε: K_ε → K_0 + εV̂ + O(ε²), normal-derivative coefficients vanish at Σ except λK_N, φγ¹γ²K_N; constant shear intertwined exactly; δK = [Z, K_0] (C4) | established (exact) |
| E3 | Covariant extension := U_ε^{-1}D(K_0) equals item 274's covariant edge condition pointwise; choice-independent | established (derivation) |
| E4 | Edge estimate ‖χ r∇_u w‖ ≤ C(‖K_0 w‖ + ‖w‖); V̂ K_0-bounded; boundary form vanishes; Kato–Rellich existence for small amplitude and small first derivatives | derived (elementary; standard functional-analytic steps sketched) |
| E5 | First-variation formula with domain term, on the fixed form domain | derived (Duhamel in form sense; HS/trace localisation sketched) |
| E6 | dT_n/dε = (n²−1)/(6n) δA_G/(4πs) + O(1) (data smooth on the base); O(s^{-1/2}) for Lipschitz principal coefficients | derived within the class (frozen model, first order, compactly supported data) |
| E7 | Shear, normal conformal/rotation, mixed, bending, weight and connection do not enter s^{-1} | derived (consequence of E6) |
| N  | Density exponents, Gaussian decay, finite moments, a² per block | numerical support of explicit analytic statements (Bessel series; not a proof by itself) |
| P1 | Supplies the item-273 n_D > 0 premise at first order about the frozen model | conditional (PROGRAMME-CONDITIONAL: ass:dictionary, ass:emergent-op, ass:lorentzian; H_pair for doubled readings) |
| U1 | Curved closed ∂D at the constant block (balls): extension + front-face structure for one fixed Dirac operator | unresolved (not claimed) |
| U2 | s^{-1/2} kink coefficient of doubled data; P or L_0 with jump; second order; s^0; edge modes; Moyal; matrix-state selection; ass:EE | unresolved (not claimed) |

## Proposed changes

**`chapters/appH-microscopic-proofs.tex` only.**
- **Placement.** Insert one new paragraph immediately before the single anchor (PRE line 3969; the count of 1 is asserted):

  ```
  \paragraph{The interface-deformed cone operator (model classification; not closure).}
  ```

  That puts it right after the item-274 paragraph. The generator asserts that the preceding paragraph is item 274: it checks for "The extension is therefore taken covariantly". No existing sentence is replaced or removed.
- **Payload:**
  - `payload_r1_crlf.tex`: 8,939 B, 94 CRLF, ASCII only, sha1 9ce8ad03c9d63219ec922260ce3e38f991e27edf;
  - LF source `payload_src_r1.tex`: sha1 cb32c55650b1f56ca54a63e3e408b0e8d9546978, 8,844 B.
- **First line:** `\paragraph{The Dirac relative heat trace at first order about the frozen model: covariant domain and first variation (derivation within the class; not closure).}`
- **Last line, a single closer:** `Problem~B remains open and PROGRAMME CONDITIONAL.`
- **Labels referenced:** ass:dictionary, ass:emergent-op, ass:lorentzian and ass:EE. All exist and are used identically by item 274. Kit label guard: CLEAN. No new labels, no cites, no bib change.
- **Stale passages elsewhere: none edited.** The item-273 qualifier "which is not derived here" stays true for the balls of that paragraph. The new paragraph states exactly which part (first order about the frozen model) is now supplied. Item 274's sentence "neither applies to O_f along directions that change the shape of the normal planes" stays true: it concerns the fixed-domain route, which the new paragraph replaces by straightening rather than contradicting.

The full payload text is in `payload_src_r1.tex`, which is the authoritative bytes.

## Verification scripts

- `verify_straightening.py` (sha1 4812abad3a9d…), output `verify_straightening_out.txt`: 29 PASS, ALL PASS. It checks:
  - C1a–c: Clifford relations, Lichnerowicz, anticommutation;
  - C2a–c: the singular function, the tangential γ, the normal spin;
  - C3a–d: harmfulness power counts;
  - C4a–c: exact straightening and δK = [Z, K_0];
  - C5a–b: the mixed block and the spinor rotation;
  - C6a–d: point-reflection parity;
  - C7a–d: the tangential contraction, giving C_N δA/(4πs);
  - C8a–d: rotation covariance and angular selection, with the trace-part tooth;
  - teeth T1a (the componentwise-regular profile is not a zero mode) and T1b (the power count is non-vacuous).
- `verify_densities.py` (sha1 bec97deaa046…), output `verify_densities_out.txt`: 90 PASS, ALL PASS. It checks:
  - N1: a² per block for a ∈ {0.1, 0.25, 1/3, 0.45, −0.2, −0.4} (maximum deviation 6.6e-14), and C_N exact for n = 2..12;
  - N2: Δh = ∂_s h at 8 points;
  - N3: tip exponents for a ∈ {0.2, 0.4, −0.3};
  - N4: e^{-2z} decay at z = 4..20, at 40 digits;
  - N5: moments for 3 twists × 5 density types;
  - teeth N5 (unweighted ∂² not integrable), T1 (componentwise-regular gives a² − |a|) and T2 (reversing a second mode gives a non-integrable r^{-2.6}).
  - One scipy IntegrationWarning is printed for N5 near the tip at a = 0.45, k = 1, where the integrand is t^{-0.8}. The check's own error bound (< 1e-4 relative) passed.
- `make_payload_r1.py` (sha1 5a5a67e7071f…), output `make_payload_r1_out.txt`. It runs:
  - the PRE pin;
  - the preceding-paragraph and reference probes;
  - all 23 kit guards with CTRL-FIRED;
  - its own html-entity guard with a control;
  - backslash survival (199 commands) with \rho/\rvert → CR and \frac → form-feed controls;
  - a quote-check of 8 payload numbers and phrases against the outputs, with an altered-number control;
  - the splice and an independent POST by slicing.
- `cert_r1_out.txt` is the out-of-repo certificate.

**Reproduction pack** (from the repository root):
```
python proposals/275-b-dirac-ext-domain-variation/verify_straightening.py   -> 29 PASS, "ALL PASS"
python proposals/275-b-dirac-ext-domain-variation/verify_densities.py       -> 90 PASS, "ALL PASS"
   invariants: int h_rel = a^2 per block (dev <= 6.6e-14); sum_k 2a_k^2 = (n^2-1)/(6n) (n=12: 143/72);
               tip exponents -2|a|, -2|a|-1, -2|a|-2, Laplacian -2|a|; T1 a=0.25 -> -0.1875
python proposals/275-b-dirac-ext-domain-variation/make_payload_r1.py
python scripts/payload_kit.py cert <scratch-outside-repo> chapters/appH-microscopic-proofs.tex=proposals/275-b-dirac-ext-domain-variation/appH-spliced-r1.tex --probe "straightened operator" --probe "covariant less" --probe "first order about the frozen model"
```
Pasted lines:
```
PRE appH 9338f06baeb6d5819aa03a6d4628c3eaa7c6d6e5 1549001 anchor line 3969
preceding paragraph is the item-274 Dirac paragraph (covariant extension sentence present): OK
payload guards: CLEAN ; CTRL-FIRED x23 (bom ... orphan-name)
own guard html-entity: CLEAN; CTRL-FIRED html-entity
backslash survival: OK 199 commands; CTRL-FIRED backslash-survival (\rho or \rvert -> CR); CTRL-FIRED (\frac -> form feed)
quote-check: 8 quotes present and backed (N1 max deviation 6.6e-14 < 1e-9); CTRL-FIRED quote-check (altered 10^{-9} absent)
PRE   sha1 9338f06baeb6d5819aa03a6d4628c3eaa7c6d6e5  1549001 B
INS   sha1 9ce8ad03c9d63219ec922260ce3e38f991e27edf  8939 B  CRLF=94
POST  sha1 70babee6fd28fcf71c0a9a5c120b25894546cc88  1557940 B
anchor PRE line 3969, POST line 4063 ; payload POST lines 3969-4062
POST recomputed by slicing: OK 70babee6fd28fcf71c0a9a5c120b25894546cc88 1557940
--- cert_r1_out.txt
sequence: pdflatex; bibtex; pdflatex; pdflatex  rc=[0, 0, 0, 0]
undefined citations: 0, undefined references: 0, multiply defined: 0 ; bibtex Warning--: 0
Overfull hbox: total 0, > 2.0pt 0, max 0.000pt ; Output written: 635 pages
probe 'straightened operator': 2 ; 'covariant less': 1 ; 'first order about the frozen model': 3
git diff --check rc=0 ; control FIRED ; scratch trees removed: True ; CERT PASS
```

## Decisions Taken

- **D1 (route).** I took the straightening route, transporting the covariant domain onto a fixed one, rather than a literal Hadamard-type boundary-variation formula. It makes the domain term explicit as −2s Tr([Z, K_0]K_0e^{-sO_0}), and it yields existence for free via Kato–Rellich.
  - Rejected: a fixed-domain formula. C9 excludes it.
  - Rejected: a Wronskian tip-term computation. It is equivalent but not absolutely convergent.
- **D2 (unperturbed operator).** I used the planar frozen model, which is explicit and translation- and dilation-invariant, rather than the curved closed ∂D at the constant block. The planar model makes every step derivation-grade without a structure-theorem import. The curved-∂D case is recorded as the single remaining gating input (open avenue 1), not glossed.
- **D3 (bundling).** Ranks 8 and 9 are bundled. The shear (rank 9) is the case V̂ = 0 of the rank-8 formula, so it shares the derivation.
- **D4 (doubled readings).** These are included only at the s^{-1} level (Lipschitz, O(s^{-1/2})). The Dirac kink coefficient is not computed. P and L_0 with a jump are excluded: their principal-symbol jump is not O(|u|).
- **D5 (notation).** I used 𝔰 for the shear, Z for the generator and φ for the normal rotation angle, to avoid clashes with ω (symplectic form), X (torsion invariant), S_D, ξ (first-law term) and ℓ (ball radius). I used (u, y) as in item 260.

## Milestone assessment

Proposed code: **none (routine)**.
- This is a derivation-grade sub-lemma that relaxes H_ext and H_loc for the Dirac sectors at first order about the frozen model.
- It does not derive a critical-path step from the matrix theory.
- It leaves the curved-∂D constant-block input, H_pair and ass:EE open.

Not M1, M2 or M3: no prior integrated sentence is falsified.

## Status-label recommendation

The critical-path set is A, B, C, D1, E, F, G-derived and N. Problem B is unchanged: OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. No label edit.

## Author decision needed

none

## Remaining open step

Ranked derivation-first:
1. **Constant-block Dirac structure for a curved closed ∂D.** Needed: existence of the covariant extension, plus a front-face structure of the relative densities (frozen value + O(√s), integrable against the bounds used here). It concerns one fixed operator (flat G). Route: localise the straightening and the edge estimate on a tube of width δ ≪ 1/κ, where the relative bound is ≲ κδ < 1, patch, and obtain Gaussian bounds. It is positive-aimed. It transfers this package's formula and contraction verbatim to item 273's balls at (6,2).
2. **Dirac kink coefficient** c_{-1/2} for doubled data with L = 1 − 2N̂N̂ᵀ. This is the analogue of item 259's functional, computed from the densities of verify_densities.py.
3. **Matrix-state selection of pairing and extension.** This relaxes H_pair and is gated by Problem A.
4. **Second order and the s^0 terms.**
5. **(Bottom) P or L_0 with a jump.** This only quantifies an obstruction for unused pairings.

## Special instructions for the gatekeeper

- **Re-derive E2 and E4 by hand.** In particular:
  - the edge-estimate chain (D_min Lichnerowicz, finite-dimensional singular part, Fourier uniformity in p);
  - that γ^μ preserves the less singular span (it commutes with γ¹γ²);
  - the boundary-form count r^{1−2|a|}.
- **Re-derive the s^{-1} contraction (C7d)** and the ∂_s argument for λK_N.
- **Run off-default values:** other twists in verify_densities.py (for example a = 0.49, where the moments are near the edge), and other angles and shears in verify_straightening.py.
- **Must not be asserted:**
  - the curved-∂D (balls) case;
  - H_loc in general;
  - the kink coefficient;
  - matrix-state selection;
  - ass:EE;
  - any G_eff value;
  - closure of B.
- **Check the wording.** The payload says "For n_D>0 they supply at first order about the frozen model the value that the paragraph on the Adler--Zee split takes". This must not read as discharging that paragraph's balls; the preceding sentence excludes them explicitly.

No files outside the assigned proposals/ folder were changed.
