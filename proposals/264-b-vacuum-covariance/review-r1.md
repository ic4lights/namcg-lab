VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: none | PROGRESS: first | OPEN: 0/1

## Verdict
The central mathematics holds up and I re-derived it independently. The cut of the full Gaussian measure gives item 263's τ_D. The kernel covariance τ_{RD}[Rc] = U τ_D[c]^T U^{-1} holds, with the transpose required, and so do Z[Rc] = Z[c] and the first-order decomposition τ_D = ρ_m + εa. One payload statement is wrong in the connection sector, and the payload does not say which inner product its "Hermitian part / genuine state" claims use. That is one major finding with a small fix, plus minor wording fixes.

## Source reading
Digest plus targeted reads; this was not a full scan. `make_digest.py --check` printed DIGEST CURRENT. The tree is dirty because items 252–263 are integrated but uncommitted. I read the working tree directly: appH sha1 f06410d5… (= PRE), bib 750790b3… (unchanged).

Read in full:
- `CLAUDE.md`, `MILESTONE.md`.
- appH: L2196–2236 (Problem B ledger label and missing step); L2700–2810 (small balls, including the cubic-term statement at L2728–2733); L2806–3125 (locality of the Λ_UV² term, with readings R1–R3 at L2810–2815; Jordan cut; relative heat trace, including L3104–3111); L3126–3135 (item 260 setting); L3380–3485 (item 263 and the anchor); L4585–4646 (reflection-breaking directions, R_π at L4595, Dirac/P_*, the "no reflection of the slice from the matrix algebra" statement at L4632, reflected forms at L4640, the OS input at L4642).
- ch03 eq:Smatrix (L140–160); ch06 ass:EE (L64–84); ch17 L696–712; `reports/ledger.md` ## 262–263.

3(a) does not apply (ordinal 179). 3(b) does not apply (no milestone). 3(c) is not triggered: this is a pure insertion, and no definition, assumption, scope or status passage changes. No file was unreadable.

## Claim under review
The package claims four things, all within item 263's class (constant block and first order about it, Gaussian order, one loop, bosonic sectors with n_D = 0, α = 1, Euclidean section, slice x² = 0, Jordan-cut region D):
1. The cut of the full Gaussian measure, normalised by Z, is τ_D. It needs no pairing and no choice of half-space. The one-side doubled readings are cuts at a different configuration, and building that configuration needs a reflection of the slice.
2. R is a symmetry of the measure, the Yang–Mills term, the gauge fixing and the ghosts, and of the cubic term iff C has no components with an odd number of indices in {1,2}. It follows that τ_{RD}[Rc] = U τ_D[c]^T U^{-1} = Θ_R τ_D[c]^† Θ_R^{-1} and Z[Rc] = Z[c].
3. τ_D = ρ_m + εa + O(ε²), with a anti-Hermitian and Tr(a f(ρ_0)) equal to item 263's imaginary part. The Hermitian part equals, as an operator, the reduced superposition, the mixture and (in the scalar sectors) the c_even state.
4. The identification of the ass:EE vacuum with the cut remains an input.

Original target: Problem B. Ledger label, quoted verbatim: "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. The first-law identity is established, but the stationarity condition for the tensor block is not derived."

Current critical-path set, re-read from ch17 L700ff: A, B, C, D1, E, F, G-derived, N. This agrees with `CLAUDE.md`; I found no discrepancy. ch17 item B: "Problem~B is a lemma: Assumption~\ref{ass:EE} is no longer an assumption, fixed-volume variations include the non-conformal tensor block, and the derivation does not invoke Assumption~\ref{ass:dictionary}."

## Checks performed

**Independent re-derivations (by hand)**
- **Kernel relation.** With Ψ_∓[Rc](φ) = Ψ_±[c](U^{-1}φ), I get K_{RD}[Rc](φ'',φ') = K_D[c](U^{-1}φ', U^{-1}φ''), which is U K^T U^{-1}. The transpose comes from R exchanging H_- and H_+, as claimed.
- **Antiunitary form.** For real kernels, Θ X^† Θ^{-1} = U X^T U^{-1} with Θ = UK. The map X ↦ ΘX^†Θ^{-1} is a linear anti-automorphism and reduces to ρ ↦ UρU^{-1} on real Hermitian ρ.
- **Hermitian part.** Herm commutes with that map, because (ΘYΘ^{-1})^† = ΘY^†Θ^{-1}. So ρ_m is covariant. It is in fact exactly covariant, since Ψ̇_m[Rc] = Ψ̇_m[c]∘U^{-1}.
- **First-order decomposition.** Writing Ψ̇_∓ = m ± d/2 gives τ_1 = ρ̇_m + a, with a = ½Tr(|d⟩⟨0| − |0⟩⟨d|) − i Im⟨0|d⟩ρ_0. Then a^† = −a and Tr a = 0. Also Tr(a f) = i[Im⟨0|f⊗1|d⟩ − Im⟨0|d⟩Tr fρ_0], and for f = nρ_0^{n−1}/Tr ρ_0^n this is i Im⟨0|A_n|d⟩, which is item 263's imaginary part (L3415).
- **Action, gauge fixing, ghosts.**
  - Yang–Mills term: δ-contracted and Λ is orthogonal, so it is invariant.
  - Measure: the map is affine with an orthogonal linear part.
  - Cubic term: picks up (−1)^{#{1,2}}. For ε·v this vanishes iff v¹ = v² = 0, consistent with L2728–2733.
  - Gauge fixing: with ΛX̄ + b = VX̄V^†, I get G(V^†ΛaV) = V^†G(a)V, so Tr G² and the ghost operator are invariant.
  - V: the parity q ↦ 2p¹ − q in the (1,2) Schrödinger pair is an explicit unitary. Stone–von Neumann is not needed.
- **Slice reflection.** P, P_* and the chart reflection all have det M = −1 on the generators, so L4632 excludes them. The doubled data is c only for pairing-invariant data.

**Independent numerics** (my own script, `C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\gk264\indep.py`; different construction)
- Setup: a two-component field with random SPD 2×2 link and site matrices (generic component coupling), explicit doubled-copy Schur complements, R with Λ = −1. Three parameter sets: (L,T,D) = (7,3,{1,2,4}), (6,4,{2,3}), (5,2,{1}).
- Covariance with the transpose: error ≤ 8.9e-16. Without the transpose: error 0.72–0.96. log Z difference ≤ 5.7e-14.
- A non-transported datum breaks the relation: error 6e-4 to 3e-3.
- **New check (basis of F1).** For data invariant under a pairing acting on the index by L = diag(1,−1), the analogue of P or P_* on the connection components, the cut is not Hermitian: |A−C| = 0.29–1.13. It satisfies τ^T = LτL instead (error ≤ 9e-16). For data invariant under the chart reflection alone it is Hermitian (≤ 1.8e-15).

**Reproduction pack**
- `verify_264_lattice.py` at default plus the three pack runs and one extra off-default run (L 7, T 5, seed 123, D 1,2): all PASS. Default output is byte-identical to `verify_264_lattice.out`.
- `verify_264_lemma.py` at default, the two pack runs and an extra run (dD 3, dB 7, seed 2024): all PASS. Byte-identical to its `.out`.
- `verify_264_matrix.py` at default and seeds 9 and 31: all PASS. Byte-identical to its `.out`. The generic-C tooth is 1.863e+01 at the default seed.

**Generator**
- `gen_payload_264.py`: rc 0. 23 CTRL plus 13 XCTRL fired, including html-entity and backslash-survival. Quote-check clean.
- INS 0bb4d0895a7b5150131c2604b9d605d65ed75e1a / 6,985 B / 71 CRLF, no lone CR or LF, ASCII, no BOM.
- POST 7fee2c3697e45f1ca3053d69d24835d366089aba / 1,510,439 B. I recomputed this independently with a canonical anchor-prepend: equal.
- Anchor count 1, at PRE L3481. The preceding bytes are `L.\r\n\r\n`, so the blank-line join is preserved.
- The `proposal-r1.md` block equals `payload_src_r1.tex`.

**Certificate**
- `payload_kit.py selftest`: PASS.
- `cert`: rc = [0,0,0,0]; 0 undefined; 0 multiply defined; Overfull 0 (> 2pt: 0); 621 pages; probe 1; diff-check control FIRED; CERT PASS.
- Live appH unchanged at f06410d5…

**Labels and wording**
- eq:Smatrix (ch03:143), ass:EE (ch06:71) and ass:emergent-op (ch08:288) all resolve.
- No `\label`, no `\cite`, no Status/Priority/Completion text. One closing status sentence. No process language.

**Literature:** none added. The CRT / Bisognano–Wichmann orientation is not used in the payload and was not verified.

## Findings

**F1 — major (required).** Payload, *First-order state* ("while \(a\) vanishes for data invariant under the pairing") and the scope paragraph ("\(\tau_D\) is Hermitian when the data are invariant under the pairing, and it is then a density matrix…").
- **What is wrong.** The cut identifies the fields at Π identically. For data invariant under a pairing with a nontrivial index action L on the slice fields (P, or P_* on a¹ in the connection sector), Ψ_+ = Ψ_-∘L, not Ψ_-. Then d ≠ 0, a ≠ 0, and τ_D^T = Lτ_D L^{-1}, not τ_D^† = τ_D. My two-component lattice check confirms this. The lattice L3 check is scalar-only, so it does not test this case.
- **The underlying gap.** Every adjoint in the paragraph (Herm, a anti-Hermitian, "genuine state") is taken in the L² inner product of the field representation. In the connection sector that is the inner product of the chart reflection alone. By L4634–4638 and L4640, that reflection does not map gauge-invariant probes to gauge-invariant probes; P_* is the pairing selected under the L4642 input. So "needs no pairing" is true of the kernel and its replica data, which use traces only. The state interpretation of Herm(τ_D) still uses a conjugation. The proposal lists this as G1(iii), but the payload does not state it.
- **Required action.** Make the two replacements in the corrected snippet below, or equivalent text.

**F2 — minor (required).** Scope paragraph, "Beyond the Gaussian order the star product couples \(x^2\) to \(x^1\) through \(\Theta^{12}\)".
- At first order about the block, the Gaussian operator already contains star commutators with the first-order data. Those are nonlocal across Π unless the Moyal terms are dropped.
- The locality used for the cut is that of the local operators −∇² + E of items 259/260, i.e. the Poisson-limit data. The obstruction therefore starts at the Gaussian order, not beyond it.
- Replace the quoted sentence with: "Beyond the local form of the first-order data, that is with Moyal corrections at the Gaussian order or beyond it, the star product couples \(x^2\) to \(x^1\) through \(\Theta^{12}\)".

**F3 — minor (required).** *Covariance*, "preserves the cubic term if and only if the components of \(C_{\mu\nu\lambda}\) with an odd number of indices in \(\{1,2\}\) vanish".
- Only the totally antisymmetric part enters (L2729), so the "only if" fails for components that do not enter the action.
- Read "the components of the totally antisymmetric part of \(C_{\mu\nu\lambda}\) with …", and make the same change in the later "would break this" sentence.

**F4 — minor (required).** "These three coincide at first order and differ at second order." F3 of the lemma script shows a generic difference, not a universal one. Add "in general": "…and in general differ at second order."

**F5 — minor (optional).** Clarity of terms.
- "with the ghost factors invariant": say "with the ghost determinants on the chart and on the covers invariant". The ghosts enter the replica data through their invariant operator, not through a Grassmann kernel transpose.
- After the Θ_R relation, consider adding: "the image under \(R\) of a kernel \(X\) being \(\Theta_RX^\dagger\Theta_R^{-1}\)". This ties "therefore covariant" to item 263's definition at L3441, which is stated for states.

**Consistency with integrated text: no `PRIOR-CLAIM-ERROR`.**
- Item 263's sentence "Covariance is a condition on the assignment, not derived from Equation~\eqref{eq:Smatrix}" (L3469–3470) concerns the general selection and stays true.
- The new paragraph's first sentence records the update directly after it. Item 263 already stated F_τ[Rc,RD] = F_τ[c,D] and the covariance of the three states, so nothing there becomes false.
- L3475–3476 ("do not show that the vacuum … is one of the states above") stays true, because the identification is kept as an input.
- No edit to item 263 is needed.

**Significance.** This is a bounded sub-lemma. The genuinely new parts are the operator-level first-order identity and the explicit cubic-term, gauge-fixing and ghost invariance with the transposed kernel relation. "Covariance derived" mostly relocates item 263's condition into the more natural input "the vacuum is the full-measure cut". The payload states that honestly. It is not a breakthrough and not a milestone (not M1, M2, M3, M4 or M5).

## Scope of what is established
**Proved within the class (derived; PROGRAMME CONDITIONAL):**
- the full-measure cut equals τ_D (locality of the first-order local data);
- the kernel covariance with the transpose and Z[Rc] = Z[c], for all c at Gaussian order;
- R-invariance of the measure and the Yang–Mills term at every N, and of the cubic term under the stated parity condition;
- the exact first-order decomposition, with a anti-Hermitian and Tr(a f) equal to item 263's imaginary part;
- Herm(τ_D) at first order equals ρ_m, the reduced superposition, the mixture and (in the scalar sectors) the c_even state, all in the L² Schrödinger inner product.

**Inputs:** the ass:EE vacuum is the full-measure cut; in the connection sector, the choice of inner product (F1).

**Unresolved:** positivity beyond first order; Moyal corrections; Dirac fields; nonconstant backgrounds; the proper-time limits; fixed-volume stationarity.

Problem B remains OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. No label change.

**Ranked open relaxations** (these could still favour the IR / full-GR derivation):
1. **Second-order identification or positivity of Herm(τ_D) on small balls.** This feeds the relative-entropy criterion at L2236ff and is ungated.
2. **The connection-sector conjugation (from F1).** Find whether the measure cut, written in the one-form variables A_ν = a^μω_{μν}, identifies the fields across Π compatibly with P_*. The hypothesis to relax is "the identity identification of a^μ across Π". If it holds, the state reading of the cut and the L4642 selection would coincide.
3. **Transfer to radial block backgrounds and the wedge via R_π about Σ (L4595).** This needs the same measure, gauge-fixing and ghost invariance there, which I have not checked.
4. **A cut with Moyal corrections at the Gaussian order (F2), then beyond.** This touches Problem A.
5. **The Lorentzian in-vacuum.** This is gated on Problem E.
6. Classifying D-dependent rules with RD ≠ D. Lowest priority.

## Recommended disposition
Revise. Apply F1 (major) and F2–F4 (minor) in r2. Regenerate INS and POST, rerun the quote-check and the certificate, and report the new hashes. No change to item 263 text and no label change. Once r2 is accepted, the integrator inserts the payload immediately before the single anchor `\paragraph{The interface-deformed cone operator (model classification; not closure).}` using the canonical prepend, and verifies the r2 POST.

## Corrected snippet
No new physics. The only fact used is the change of variables already in the package, applied to a pairing with index action L.

For F1, first replacement (*First-order state*):
```latex
which vanishes on the Euclidean section, while \(a\) vanishes when \(\Psi_+=\Psi_-\), as in the scalar sectors
for data invariant under the reflection, and is not zero in general.
```
For F1, second replacement (replaces the scope-paragraph sentence that begins "\(\tau_D\) is Hermitian when the data are invariant under the pairing"):
```latex
Adjoints and reduced states here are those of the fields at \(\Pi\) with the \(L^2\) inner product of the field
representation; in the connection sector this is the inner product of the reflection of the chart alone, which by
the paragraph on the conjugate of the half-space state does not map gauge-invariant probes to gauge-invariant
probes. In the scalar sectors \(\tau_D\) is Hermitian for data invariant under the reflection. For data invariant
under a pairing that acts on the fields at \(\Pi\) by \(L\neq1\), such as \(P_\ast\), it obeys
\(\tau_D^{\mathrm T}=L\,\tau_D\,L^{-1}\), so it is Hermitian for the inner product twisted by \(L\), and it is
then a density matrix under the input of that paragraph. Otherwise \(\tau_D\) is not shown to be positive beyond
first order.
```
F2–F4: use the replacement wording given in the findings.

Relevant files:
- `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\264-b-vacuum-covariance\proposal-r1.md`
- `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\264-b-vacuum-covariance\payload_src_r1.tex`
- `C:\Users\redgi\Projects\namcg-lab@gpu\chapters\appH-microscopic-proofs.tex` (L3386–3481, L4629–4644)
- My independent check: `C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\gk264\indep.py`
