VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: none | PROGRESS: first | OPEN: 0/1

## Verdict
The core result holds and I re-derived it independently. Its three parts are: the angular-quantisation modular flow for radial F with any b, without BW or HL; the f-independence of A_G(Σ) with c_A = N_tot/6; and the first-order rotation-average reduction. The payload compiles cleanly. One payload sentence silently reuses the 139 Weyl-symbol wedge, which contradicts the proposal's own F3 answer. Two "as in" clauses read backwards against integrated text. All three need small wording fixes before integration.

## Source reading
Digest + targeted reads; no full scan (ordinal 67, not a scan trigger). `make_digest --check` prints DIGEST CURRENT with `dirty-chapters: yes`, which is expected from the uncommitted 139/140 integrations. I re-hashed the PRE pins live and both match: appH `eb0d2f84…` (932248 B) and bib `d9b11fc1…` (40285 B).

Read in full from the working tree:
- appH L155-319: the B ledger label, missing step, "Which first law", replica insertion identity, replica cone coefficient, normalisation, gauge-parameter, fermion and smooth-first-order-cone paragraphs.
- appH L505-618: the Schwinger-Dyson (ii) paragraph, the measure-Jacobian paragraph, the 136/137/139 paragraphs and the anchor paragraph.
- ch17 L115-137 and L645-740.
- ass:dictionary (ch03 L345-362) and ass:emergent-op (ch08 L284-293).
- Adversary report chain 3 (F1-F7).
- Kabat-Strassler PDF pp. 1-5 and Sewell's INSPIRE record.

No unreadable files.

## Claim under review
The claim is a Poisson-limit, Gaussian-order result for the block class Θ¹² = 1/f(x¹,x²), Θ³⁴ = 1/b(x³,x⁴):
1. For radial f = F(r²), the half-plane state has ρ_D ∝ e^{-2πK}, with K the rotation (boost) generator. This gives the fixed-state replica without Poincaré or conformal invariance.
2. A_G(Σ) = ∫b² is independent of f, so S_D|_{Λ²} = N_tot Λ² A_G/(48π) and c_A = N_tot/6 for every F and b.
3. For f = F + εh with h even in x², ∂_ε S_n[h] = ∂_ε S_n[h₀] (h₀ is the rotation average of h).

Original target, Problem B, verbatim from the ledger: "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. The first-law identity is established, but the stationarity condition for the tensor block is not derived." In ch17: "*CRITICAL PATH; OPEN.*"

## Checks performed

**Reproduction pack.** Every run reproduced the saved outputs:
- `sym_block_r1.py`: 14/14 PASS, ALL PASS. The saved `.out` omits the diagnostic S1 line the script prints; this is trivial.
- `lattice_angular_r1.py` (default), `sweep` and `lattice_d12_r1.py`: outputs byte-identical to the saved `.out` files.
- `payload_kit.py selftest`: PASS (19 controls).
- Generator with the PRE pins: output identical. INS `79623fca…` (7050 B); POST appH `f7c0565a…` (939298 = PRE + INS); POST bib `b46df27c…` (40942 B); SLICE-CHECK OK.
- `cert` (my own run, out of repo): rc = [0,0,0,0], 0 undefined/multiply-defined, Overfull 0 (max 0.000pt), both probes = 1, diff-check control FIRED, CERT PASS.

**Independent re-derivation.**
- **Operator.** With {x¹,u} = f⁻¹∂₂u, I get ρ□ = −b∂ᵢ(f⁻¹∂ᵢ) − f∂_β(b⁻¹∂_β). The principal symbol is f⁻²k⊥² + b⁻²k∥², so G = f²δ⊥ + b²δ∥ and √G = ρ². This agrees with L286 at b = 1. The induced metric on Σ is b²δ, so A_G is independent of f.
- **Rotation invariance, all three sectors.**
  - For radial g, {g,u} = (2g′/F)(x¹∂₂ − x²∂₁)u, so {Θ¹²,·} commutes with L_θ.
  - {Θ³⁴,·} acts only in (x³,x⁴).
  - In the connection operator, each index pair (μ,ν) carries ±{Θ¹²,·} or ±{Θ³⁴,·} with a constant internal matrix, so the operator commutes with rotation of the argument alone. It is also SO(2)-invariant under internal rotation, and at integer n the two gluings coincide (L310).
  - The ghosts carry □.
- **Angular quantisation.** I checked this against the Kabat-Strassler PDF:
  - p. 3: the cut integral is read as ⟨φ′|e^{-2πH_R}|φ″⟩ via angular quantisation.
  - p. 4: "No assumptions are made … except that it must be local and must possess Poincaré invariance in the x−t plane … requires that the field be in its vacuum state".
  - The step itself uses only rotation invariance of the action and measure. The payload explicitly replaces "the Poincaré invariance and the vacuum assumed there", which is an accurate attribution.
- **Lorentzian section.** I confirmed L_θ → −i(x¹∂_t + t∂₁). The Noether energy density (b = 1) is ½[Fπ² + F⁻¹φ₁² + F|∂∥φ|²] with π = φ_t/F, which matches the proposal. In the wedge only F on (0,∞) is needed, so F does not have to be analytic.
- **Cone.** On the cover, G has proper distance u ≈ F(0)r and circumference 2πn·u, so it is a regular cone of angle 2πn. ln F(r²) pulled back has a bounded Laplacian because it depends only on r². The endomorphisms are bounded, Q = 0 (L270), and the flat-cone term (L262/266) gives N_tot Λ² A_G/(48π), where N_tot = N_s + 4 − 2. Then (1/8π)·c = N_tot/(48π), so c = N_tot/6.
- **Lemma 2.** R̃_α is an isometry of the n-cover that commutes with the projection, and the reference Gaussian measure (radial F, rotation-invariant cutoff) is R̃_α-invariant. ⟨I_n⟩ = ∫⟨O(y)⟩_n (π*h)(y) is therefore a rotation-invariant linear functional; the derivative terms of h from the coupling transform covariantly. By linearity and continuity it depends on h only through h₀. This holds for every integer n, and for S_D via the stated continuation. Tr(ρ δ ln ρ) = 0 is correct.

**Lattice at off-default values and finer spacing (gatekeeper runs).**
- Default T1/T2 at N = 160, 240, 320:
  - T1 (n = 1): 7.31e-3 → 3.30e-3 → 1.87e-3 (ratios 2.22, 1.77; a² predicts 2.25, 1.78).
  - T2 (n = 1): 3.23e-3 → 1.47e-3 → 8.33e-4 (ratios 2.20, 1.76).
- My own geometric test: bumps on the x² (Euclidean-time) axis, symmetrised, against bumps on the x¹ axis. They have the same h₀ and differ only in m = 2, 6, … harmonics. Normalised by |m₀|:
  - k = 0.7, d = 0.6, w = 0.5, F-amp = 0.3 at N = 40, 80, 160, 240: 8.19e-2 → 2.40e-2 → 6.37e-3 → 2.87e-3 (ratios 3.41, 3.77, 2.22; a² predicts 4, 4, 2.25).
  - k = 1.5, d = 1.0, w = 0.7, F-amp = −0.3: ratios 3.67 and 3.88.
  - The π-symmetry control is ≤ 2e-11 throughout.

  The a² convergence claim holds. It holds for every Rényi index 1-3 and also for bumps straddling the entangling slice. The 0.9% and 0.35% figures match T1 max 8.48e-3 and T2 max 3.46e-3 at N = 160.

**Citations.** `citecheck`: KabatStrassler1994 VERIFIED (doi, arXiv); Sewell1982 VERIFIED (doi). I checked the Kabat-Strassler content myself (above). For Sewell, the INSPIRE abstract supports the description "Hawking-Unruh KMS for fields restricted to horizon-bounded regions; a BW analogue". The full text was not read, so "the Killing-horizon theorem" attribution is **not independently verified** beyond the abstract. The payload states that Sewell's hypotheses are not verified here, which is the correct hedge.

**Hygiene.**
- Anchor occurs exactly once, preceded by `CONDITIONAL.\r\n\r\n`.
- INS is ASCII and CRLF, with no bare LF/CR; it ends `PROGRAMME CONDITIONAL.\r\n\r\n`.
- No process language. No new labels. All three refs resolve (cert).
- No DERIVED or status wording.
- The closer is a single scoped sentence, in the existing house style of the B section.

**Bib payload disposition.** The disposition (bib-insert-r1.bib via the generator, POST `b46df27c`) is correct. However, the "stale" `bib-insert-crlf-r1.bib` (`aa03d520`) is rewritten by the current generator on every run with the same hash. POST bib equals PRE + CRLF + that file exactly. It is not stale and not harmful (see N4).

## Findings

**N1. Severity major (named test F3).**
- Location: insert-r1.tex L2, "…one proper-time limit per operator, and the wedge of the preceding paragraph, but take".
- Finding: the preceding (139) paragraph's wedge is "the wedge algebra of fields smeared in the Weyl symbol" (L615). The proposal's own F3 answer says this is unavailable for nonconstant f and is not reused. The payload's last paragraph defines the wedge as a chart region. The opening sentence therefore silently imports the 139 definition, which is exactly the F3 hazard.
- Required action: delete the clause. The wedge is already defined in the same paragraph ("the wedge \(x^1>0\) of the slice \(x^2=0\)"). See the snippet below.

**N2. Severity minor (required).**
- Location: L20, "The cone is carried by the replica and not by \(\Theta\), as in the family \(f=\lvert z\rvert^{n-1}\), and \(\ln\rho\) carries no flux through \(\Sigma\), as in the smooth first-order cone".
- Finding: both "as in" clauses name the contrasting case. The second reads as if the smooth first-order cone also has no flux, but L316 says it "requires \(\ln\rho\) to carry the flux".
- Required action: reword (snippet below).

**N3. Severity minor (required).**
- Location: L16, "for constant \(F\) it is the Bisognano--Wichmann statement of the preceding paragraph".
- Finding: the 139 case has constant Θ³⁴ as well. With constant F and nonconstant b, the BW hypotheses (Poincaré covariance) fail.
- Required action: change to "for constant \(F\) and \(b\)".

**N4. Severity minor (record; no text change).**
- Location: proposal, "Note on files".
- Finding: `bib-insert-crlf-r1.bib` is described as an artifact of a failed run that "must NOT be used". It is in fact a live generator output, the CRLF form of bib-insert-r1.bib, and consistent with POST.
- Required action: the integrator applies POST bib `b46df27c` (regenerated) and treats neither loose `.bib` file as authoritative. Correct the note in r2.

**N5. Severity minor (optional).**
- Location: L12-16, the Lorentzian section and modular flow as the boost flow.
- Finding: this reading uses the retained Lorentzian signature (Assumption~\ref{ass:lorentzian}, Problem E). The Euclidean statements (ρ_D ∝ e^{-2πK}, the replica, c_A, Lemma 2) do not. The 139 paragraph has the same pattern, and nothing is overclaimed.
- Required action: optionally add "the Lorentzian section of Assumption~\ref{ass:lorentzian}" to the scope sentence. Not required.

**N6. Severity minor (record).** The saved `sym_block_r1.out` lacks the printed S1 diagnostic line. All 14 PASS lines match.

**Adversary tests.**
- **F1 — answered.** δK enters only at O(ε²). The output is the exact reference H_D^(0) for radial F plus the reduction lemma. This is distinct from L521-525 (postulated P) and from the fixed-algebra first law. No second-order claim is made.
- **F2 — answered.** Poisson limit; class f(x¹,x²), b(x³,x⁴), with S1 verified; the wedge is in the chart.
- **F3 — partly answered.** The proposal answers it, but the payload needs N1. The gating on A is respected: the payload names ass:dictionary and ass:emergent-op, makes no DERIVED claim, and ch17 L672-674 still gates DERIVED on A. No overlap with B.relational-wedge or G(i).
- **F4 — answered.** The proposal treats δf as both a state/dynamics change and a scaffold variation, and in the emergent reading as an algebra variation. The fixed-algebra first law is not used; the replica with one proper-time limit per operator is used. The non-quasi-equivalence remark is correctly kept out of the payload.
- **F5 — answered.** The L286 profile is excluded (F(0) > 0) and the L316 flux family is excluded. What the result adds: the fixed-state-replica premise in the radial class; the f-null direction of the Λ² term; and Lemma 2. c_A is reused, not re-derived.
- **F6 — answered.** Neither BW nor HL is the input. The class and its variations are non-conformal, and nothing about stationarity is claimed, so the ch17 conformal-only rule is not engaged. B stays OPEN.
- **F7 — confirmed.** Anchor drift only; the sentence is at ≈ ch17 L672-674 in the current tree.

## Scope of what is established

**Proved (identities):**
- The block Poisson condition.
- ρ□, G, √G = ρ², and A_G(Σ) = ∫b², which is independent of f.
- Exact rotation invariance of the three bosonic sectors for radial F.
- The boost is Killing for G and preserves ρ.

**Conditional derivations** (Poisson limit, Gaussian order, usual path-integral assumptions, state defined by the half-plane integral, rotation-invariant cutoff, chart wedge using ass:dictionary, G identified with the emergent metric via ass:emergent-op, Λ² term with one proper-time limit per operator, n_D = 0, α = 1):
- ρ_D ∝ e^{-2πK} and the fixed-state replica for all radial F and any b.
- S_D|_{Λ²} = N_tot Λ² A_G/(48π) and c_A = N_tot/6 in that class.
- The f-direction is null at Λ² order. This is an identity of the class, not stationarity.
- Lemma 2 at first order in ε for h even in x², with the S_D statement depending on the continuation.

**Numerical check (not proof):** a² lattice convergence.

**Not established:** stationarity, ass:EE, G_T = G_A (the δρ = 0 modes lie outside the class), log/finite terms, O(ε²), Moyal, Dirac, edge modes, the matrix measure.

Classification: **PROGRAMME-CONDITIONAL**. Problem B stays **OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL**; DERIVED is gated on Problem A.

**Follow-up avenues, ranked:**
1. Λ⁰/log terms in the radial class. This is the first order at which δf is not null. It is a positive-aimed computation with known F.
2. Rotation-invariant non-block Θ classes containing δρ = 0 tensor directions. This is the direct route to the c_A − c_T gap. The relaxed hypothesis is block form, with rotation invariance about Σ kept.
3. Dirac fields in the radial class.
4. A dictionary-free, rotation-covariant cut from Problem A. If one exists, Lemmas 1-2 transfer.

O(ε²) relative-entropy work should be ranked last.

## Recommended disposition
Revise, then integrate. Apply N1-N3 to `payload_src_r1.tex`, re-run the generator, and record the new INS/POST hashes and a fresh CERT. The PRE pins are unchanged unless something else lands first. Correct the N4 note. No label change; the closer is unchanged.

## Corrected snippet
These are wording changes only; they add no new physics or assumptions.

L2:
```latex
Keep the Poisson limit, the Gaussian order, the bosonic sectors with \(n_D=0\), \(\alpha=1\) and the \(\LUV^2\) term with one proper-time limit per operator, but take
```
L16:
```latex
for constant \(F\) and \(b\) it is the Bisognano--Wichmann statement of the preceding paragraph.
```
L20:
```latex
The cone is carried by the replica, not by \(\Theta\) as in the family \(f=\lvert z\rvert^{n-1}\), and \(\ln\rho\) carries no flux through \(\Sigma\), unlike the smooth first-order cone, so the coefficient \(c_A^{\mathrm{sm}}\) and the tip term of the replica built from the matrix algebra do not arise.
```

Relevant files:
- C:\Users\redgi\Projects\namcg-lab@gpu\proposals\141-b-nonconstant-f-n1\proposal-r1.md
- C:\Users\redgi\Projects\namcg-lab@gpu\proposals\141-b-nonconstant-f-n1\insert-r1.tex
- C:\Users\redgi\Projects\namcg-lab@gpu\proposals\141-b-nonconstant-f-n1\make_payload_r1.py
- C:\Users\redgi\AppData\Local\Temp\claude\e183f96696156b12\85305feb-23dc-4881-b6d7-983e17b6e62d\scratchpad\chk\gk141.py (gatekeeper's independent axis-bump check)
