VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: SME-CONSULT | PROGRESS: first | OPEN: 0/1

## Verdict
The core result holds and is correctly scoped as conditional. The orbifold branch is the one part claimed to hold without the local expansion, and it is attributed to a paper that neither the researcher nor I could read. The cited Part I may cover only the Laplacian on functions, not spinor lifts. That attribution has to be made self-contained or checked before I can accept. Two small wording fixes are also needed.

## Source reading
Digest + targeted reads; this is not a full scan.
- `make_digest.py --check` printed DIGEST CURRENT. On this dirty tree that proves nothing, so I re-hashed the live files:
  - `chapters/appH-microscopic-proofs.tex`: sha1 `163a735e3a604543311711d5e061d22176ccdb0b`, 1,538,056 B (matches the pin);
  - `bib/namcg.bib`: sha1 `2773ecfe179dcf7de3884ed17a9f6cba53962bec`, 45,195 B.
- The dirty tree comes from integrations 266–273, as expected.
- No 3(a) full scan is owed at ordinal 188 (next at 192).
- 3(c) does not apply. The payload is one new conditional paragraph. It changes no definition, Assumption environment, scope statement or status passage. H_ext, H_pair and H_J are stated inline as hypotheses of this paragraph only.
- Passages read in full, all in appH:
  - L2200–2235: sec:status-B, ledger label and Missing step;
  - L2705–2730 and L2766–2774: reflection planes;
  - L2806–2911: item 257;
  - L3126–3140, L3180–3230, L3270–3284: items 260–261 and the Mazzeo–Vertman/Friedrichs passages;
  - L3740–3859: item 273 (Adler–Zee) and the anchor;
  - L4305–4312, L4351–4361: replica cone coefficient, fermionic content, fermion replica gluing;
  - L4616–4638: Dirac fields on the matrix replica;
  - L4787–4813: locality on the replica cover, Gauss-law edge sector, Pairing;
  - L4968–5004: reflection-breaking directions; Dirac fields and the reflection of the slice (P versus P_*).
- Also read: ch17 L121–137 (Problem B) and L700–740 (completion criterion).

## Claim under review
- **Claim.** The item-257 statement extends to the Dirac sectors: the L_UV² term of S_D for bounded D is the flat-cone coefficient times A_G(∂D).
  - It holds under the item-257 local expansion (H_loc) plus a covariant less-singular extension (H_ext) and the frame-normal pairing, the transition matrix, or L_0 at first order (H_pair, plus H_J for L_0).
  - Under these, each Dirac field contributes (n²−1)/(6n)·A_G/4πs, so c_A = N_tot/6 + n_D, which is 2 at (6,2).
- **Supporting results:**
  - exact gluing, pairing and P-jump lemmas;
  - an orbifold branch at n = 1/N (odd N) that does not need H_loc;
  - a bounded obstruction: the less-singular domain is not preserved by non-conformal maps, so the items 259–261 fixed-domain route does not transfer.
- **Target.** The item-273 qualifier "For n_D>0 … which is not derived here" (L3820–3821); frontier edge B.dirac-extension-item257.
- Problem B, verbatim from sec:status-B: `Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL.` ch17: "CRITICAL PATH; OPEN." Current critical path (ch17 L703–733): A, B, C, D1, E, F, G-derived, N. No discrepancy between ch17 and the ledger for B.

## Checks performed
**Re-derived by hand (independently):**
1. **Central gluing.** −e^{2πinσ} with σ = ±½ equals −(−1)^n = (−1)^{n+1}·Id at integer n. The sign is central, so no frame along ∂D is needed, it exists for any closed ∂D, and it commutes with γ^a, the connection and E.
   - The shift T with T^n = (−1)^{n+1} has eigenphases a = (n+1+2m)/(2n). For each parity of n this is k/n with k = −(n−1)/2, …, (n−1)/2, so |a_k| < ½ and Σa_k² = (n²−1)/(12n).
   - Conjugation by ρ^{−1/2} removes −½∂lnρ, consistent with L2817–2827 and L4351.
2. **Pairing lemma.** On the geometric double, the mirror frame at Π is the G-reflection of E_a. Its frame components are E_a − 2G(E_a,n̂)n̂ = L_ab E_b with L = 1 − 2N̂N̂ᵀ and N̂_a = Θ^{aν}N_ν/|N|_G.
   - N̂ is a unit vector because Σ_a Θ^{aν}Θ^{aμ} = G^{νμ}.
   - Continuity holds exactly when this L is used, and it is unique because {E_a} is a basis.
   - Lifts: (N̂·γ)⁻¹γ^a(N̂·γ) = −L_ab γ^b, and γ5N̂·γ gives +.
   - Radial block: N̂ = ±e_1, so L = diag(−1,1,1,1) = P_*. This matches L4990, where P_* is P composed with R_π(12).
3. **P jump.** For Π = {x² = 0}, N̂_2 = Θ^{22}/|N| = 0, so e_2 ⊥ N̂. Then (1−2e_2e_2ᵀ)(1−2N̂N̂ᵀ) is a rotation by π in span(e_2, N̂) on every background. Correct.
4. **L_0 first order.** L_0 L(ε) = 1 + 2ε(N̂_0δN̂ᵀ − δN̂N̂_0ᵀ), using L_0δN̂ = δN̂ and L_0N̂_0 = −N̂_0. This is a rotation by 2ε|δN̂| in span(N̂_0, δN̂), and δN̂ is tangent to Π. Correct.
5. **Parity argument.** The first-order generator lies in span{N̂_0∧v, N̂_0∧t_1, N̂_0∧t_2}.
   - R_π (which swaps the sides of Π; a global normal-plane rotation commutes with γ^{uv}) reverses the N̂_0∧v component.
   - Reflecting t_i reverses the N̂_0∧t_i component.
   - A general first-order X is not reversed by any single map. Reaching df(X) = 0 needs linearity of the derivative, i.e. Fréchet differentiability (H_J).
   - So "differentiable in the jump" is a genuine extra hypothesis. It is stated in the payload (L60–61) and in the scope sentence. One gap remains: the extension of a *jumped* frozen model is never specified (finding m1).
6. **Coefficient.**
   - Per block: (n²−1)/(12n) = −½·(1/12)(1/n−n) per component.
   - Per Dirac field: (n²−1)/(6n). (1−n∂_n) at n = 1 gives −1/3; weight −1 gives +1/3, i.e. 2Λ²A/48π, which is (Λ²A/8π)(1/3).
   - Excess over the periodic −2/3 is +1.
   - c_A = (N_tot+4n_D)/6 + n_D/3 = N_tot/6 + n_D, so c_A(6,2) = 2.
7. **Orbifold leading term.** |(1−R_θ)y|² = (2−2cosθ)|y|², so ∫e^{−…/4s}d²y/4πs = 1/(4sin²(θ/2)). Image sum checked by hand at N = 3:
   - k = 1 and k = 2 each give −1/3, so the sum over k is −2/3; dividing by N = 3 gives −2/9 = (1−9)/36.
   - M^N = (−1)^{N+1}, which is 1 only for odd N.
8. **Obstruction.** (σ_1∂_x + σ_2∂_y)(0,f) has upper entry 2∂_z f, so z̄^{−a} is annihilated. For (λx−iy)^{−a}: (∂_x − i∂_y) gives −a(λ−1)(λx−iy)^{−a−1}, i.e. coefficient a(1−λ) and degree −a−1. This is not L² at the tip for a > 0. Conformal maps preserve the function. The Friedrichs form domain (H¹-type) is invariant under linear maps, so the excluded route is specifically the fixed-domain/MV one. The frozen argument is unaffected. Correct.

**Scripts re-run:**
- `verify_dirac_ext.py` (sha1 ea9a753c…): ALL PASS, 30 checks, identical to the pack.
- `orbifold_lattice.py` (sha1 4d663ec5…): exact reproduction of the pack.
  - Intercepts 1.21e-3+1.16e-3i and 3.54e-4+4.28e-4i; remainder ratio 2.30.
  - Spike gives −0.0215(1+i) against the first-order −0.0239(1+i); ALL PASS.
- **Off-default lattice run (mine):**
  - M = diag(−1, i) and M = diag(i, −i), the latter with tr M = 0;
  - stronger data (w 0.5, a 1.0, E −0.7) at ℓ = 12 and 18;
  - flat values matched tr M/2 (−0.5+0.5i and 0);
  - intercepts ≤ 2.5e-3 at ℓ = 12 and ≤ 5.8e-4 at ℓ = 18;
  - remainder ratio at s = 3: 0.00703/0.00313 = 2.25, which is (18/12)².
- `make_payload_r1.py` (sha1 37ad93c2…): every guard CLEAN and every positive control FIRED; quote-check 19/19. Spliced file is byte-identical to the one shipped.
- `payload_kit.py selftest`: PASS, 23 controls.
- **PRE → POST recomputed independently:**
  - anchor occurs exactly once (PRE line 3857);
  - pre[:i] + payload + pre[i:] gives `83af61009ff99e84158e30d4dd3dbb8699d368fc`, 1,547,985 B;
  - INS `daa5a88d…`, 9,929 B, 100 CRLF, no bare LF, ASCII only;
  - bib POST = bib + CRLF + entry (290 B) gives `e134875d6763a715437e8ddef2952e465db67559`, 45,487 B.
- **Out-of-repo certificate:** CERT PASS.
  - rc [0,0,0,0]; 0 undefined, 0 multiply defined, 0 bibtex warnings;
  - Overfull total 0; 633 pages; both probes found;
  - diff-check clean, with its control fired.
  - Working tree unchanged afterwards.
- `citecheck.py` on Donnelly1976fixed: VERIFIED doi ok. That covers the record's existence and metadata only.

**Literature:**
- Donnelly 1976 (Math. Ann. 224, 161–170): the Springer page is paywalled and I could not read the content. **Not independently verified.**
- From recollection, which I have not verified: Part I treats the scalar Laplacian, and the bundle/elliptic-complex case is Part II (Donnelly–Patodi, Topology 1977). If that is right, the attribution of the factor tr M^k for a spinor lift to Part I is unsupported.
- MazzeoVertman2012 is used only for what L3186/L3225 already use it for.

**Consistency checks:**
- Item-273 qualifier (L3820–3821): still literally true, because the local expansion for Dirac is not derived. But the item-273 setting includes the P reading of item 257, for which the new paragraph shows an O(1) jump. That is finding m2.
- The L4787 Pairing subparagraph and L4990 are consistent with the payload and are generalised by it (C4).
- Labels ass:dictionary, ass:emergent-op, ass:lorentzian and ass:EE exist. No new labels.
- No process language. The single closer follows the section's established per-paragraph convention.
- Nothing claims closure, a derived ass:EE, derived stationarity, or a value of G_eff.

## Findings
1. **Major — orbifold branch, payload L79–82 (`\cite{Donnelly1976fixed}`).**
   - *Finding:* The only part claimed to hold without H_loc rests on a citation whose content nobody read. The attribution includes a spinor lift M and a fibre connection and endomorphism; Part I may cover the functions-only Laplacian.
   - *Reason:* Rule 6 and the review standard both forbid approving on literature that has not been verified. The mathematics itself is standard and I checked the Gaussian leading term. The problem is the provenance of the attribution.
   - *Required action:* either
     - (a) replace the citation with the self-contained parametrix statement in the snippet below and drop the bib append; or
     - (b) keep a citation only once the SME confirms a source that covers Laplace-type operators on bundles with a lift.
2. **Minor (m1) — payload L60–62.**
   - *Finding:* H_J is stated, but the extension of the frozen model *with a jump* is not defined. The claim that the lifts "keep the extension" needs that extension to be fixed by a γ^{uv}-type condition.
   - *Required action:* add the clause shown in the snippet below.
3. **Minor (m2) — after payload L54 (the c_A sentence).**
   - *Finding:* The new paragraph never says outright that it supplies the item-273 premise for n_D > 0 only for some readings, and not for the reflection P, which the item-273 setting inherits from item 257. The item-273 "not derived here" stays true. Without a link, a reader may take the premise to hold for every item-257 reading.
   - *Required action:* insert the one-sentence link given in the snippet below.
4. **Minor (m3) — payload L75–76.**
   - *Finding:* "fixes ∂D" must say "whose fixed set is ∂D". Otherwise other fixed components would contribute leading terms.
   - *Required action:* fixed in the snippet below. Optional: the paragraph does not show that the class is non-empty for *bounded* D; the radial-block/torus setting is the natural instance. No change is required, since the clause is conditional ("let the data be …").
5. **Note (no action) — payload L70–72.** The Mazzeo–Vertman *structure theorem* is used in the remainder paragraph (item 261); the first-variation paragraph (item 260) uses MV for existence. The wording blends the two but is not wrong.

## Scope of what is established
**Exact (proved here):**
- C1: the central integer-n gluing for any closed ∂D, and the twists.
- C2: the weight conjugation.
- C3: the frame-normal pairing lemma, which reduces to P_* on the radial block.
- C4: the rotation-by-π jump of P on {x² = 0} for every Θ.
- C5: the first-order jump of L_0.
- C9: non-invariance of the less-singular domain under non-conformal normal-plane maps. This is a bounded obstruction, and only to the fixed-domain / MV-Friedrichs route.

**Conditional, PROGRAMME-CONDITIONAL:**
- C6: the per-Dirac coefficient, c_A = N_tot/6 + n_D, and c_A(6,2) = 2. Conditional on H_loc (applied to O_f, including jump-locality), H_ext, H_pair (frame-normal pairing or transition matrix) and constant proper-time limits.
- C7: the first-order L_0 extension, additionally on H_J.

**Established modulo the citation fix:**
- C8: the s^{-1} coefficient of the quotient at n = 1/N, for odd N and g-invariant smooth data. This is a consistency datum. It does not cover integer n or even N.

**Not established:**
- H_loc and H_ext for O_f on any nonconstant background.
- The frozen model with P's jump.
- Odd-dimension (order L_UV) terms, log/finite terms, edge modes, Moyal corrections.
- Matrix-state selection of the replica, pairing and extension.
- ass:EE.

Problem B stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. No label change.

**Open avenues ranked, for the infrared/full-GR route.** I agree with the proposal's ranking. Each item names the hypothesis it would relax:
1. A structure theorem plus a first-variation formula with a domain-variation term for the covariant less-singular edge condition. Relaxes H_ext and H_loc at first order and would discharge the item-273 n_D > 0 premise at (6,2).
2. The first-order trace-free normal-plane shear on the frozen Dirac cone (Bessel data). A small direct test of H_ext.
3. Matrix-state selection of pairing and extension (L4990/L5005). Relaxes H_pair; gated by A.
4. Integer n from the orbifold branch. Needs a continuation or uniqueness argument; low priority.
5. The frozen model with P's jump. Only quantifies an obstruction; bottom.

## Recommended disposition
Revise. Round 2 must apply the three snippets below:
- If option (a) is taken, drop the bib entry. If the SME supplies a verified source, re-run citecheck on it.
- Regenerate the payload; PRE pins are unchanged at appH `163a735e…` and bib `2773ecfe…`.
- Recompute INS and POST and re-run the certificate, to confirm no Overfull box over 2pt from the new display.

Integration is not authorised at r1.

## SME consultation request
1. Does Donnelly, Math. Ann. 224 (1976) 161–170 ("Spectrum and the fixed point sets of isometries. I") treat only the scalar Laplacian on functions? Or does it cover Laplace-type operators on vector bundles with a lift of the isometry, giving a leading coefficient tr(lift)/|det(1−dg|_N)|·(4πt)^{−dim F/2}∫_F?
2. If only functions: what is the standard verified reference for the bundle version? Candidates: Donnelly–Patodi, Topology 16 (1977); Berline–Getzler–Vergne, *Heat Kernels and Dirac Operators*, Ch. 6; Gilkey's invariance-theory text. Give the theorem number.
3. Does such a theorem give the leading term for the noncompact chart by localisation? (Expected yes; please confirm a citable statement.)

## Corrected snippet
No new physics is needed. The only added content is the standard leading term of the equivariant parametrix, which I verified above.

**(R1 + m3) Replace payload L75–81**, from `\emph{Orbifold values.}` through `surface.`, with:

```latex
\emph{Orbifold values.} For odd \(N\), let the data be invariant under an isometry \(g\) of order \(N\) whose fixed
set is \(\partial D\) and which rotates its normal planes by \(2\pi/N\), lifted to the spinors by
\(M=-e^{2\pi\mathrm i\sigma/N}\), so that \(M^N=1\). The heat trace of the quotient is the mean of
\(\operatorname{Tr}(g^ke^{-s\mathcal O_f})\) over \(k\), and on the flat model its relative part is the continuation
of the value of the cover to \(n=1/N\). For \(k\neq0\) the equivariant trace localises at \(\partial D\), and the
leading term of the heat kernel of the smooth operator, integrated over the normal planes with
\[
  \int_{\mathbb R^2}e^{-\lvert(1-R)y\rvert^2/4s}\,\frac{\mathrm d^2y}{4\pi s}=\frac1{\det(1-R)}
\]
for the rotation \(R\) by \(2\pi k/N\), gives \(\operatorname{tr}M^k/(4\sin^2(\pi k/N))\) times
\(A_G(\partial D)/4\pi s\); the connection, the endomorphism and the weight enter at relative order \(s\). This
leading term depends only on \(M\) and on the area element at the fixed surface.
```

Drop the `Donnelly1976fixed` bib append. Alternatively, restore a `\cite{…}` after "relative order \(s\)" only with an SME-verified bundle-level source.

**(m1) Payload L60–61.** Replace `Where the coefficient of \(s^{-1}\) of the frozen model with` / `a jump is differentiable in the jump,` with:

```latex
Where the coefficient of \(s^{-1}\) of the frozen model with
a jump, its extension fixed by the same condition on the spin of the normal plane, is differentiable in the jump,
```

**(m2) Payload L54.** After `\(2\) at \((N_s,n_D)=(6,2)\).` insert:

```latex
For \(n_D>0\) this is the value of the Dirac sectors that the preceding paragraph takes, here under the local
expansion and the stated extension and pairing; with the reflection \(P\) it is not established.
```

Relevant paths:
- C:\Users\redgi\Projects\namcg-lab@gpu\proposals\274-b-dirac-extension-item257\proposal-r1.md
- C:\Users\redgi\Projects\namcg-lab@gpu\proposals\274-b-dirac-extension-item257\payload_src_r1.tex
- C:\Users\redgi\Projects\namcg-lab@gpu\chapters\appH-microscopic-proofs.tex
- Off-default lattice script: C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\orb_off.py
- Its output: C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\orb_off.txt
