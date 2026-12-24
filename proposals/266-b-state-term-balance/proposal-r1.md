# Proposal 266-b-state-term-balance, round 1

## Result

**Positive part (derived within the item-265 class).**

- **CHM moment lemma.** On a geodesic ball of radius ℓ in any smooth 3-metric, with ζ = (ℓ²−r²)/(2ℓ):
  ∫_D ζ X dV = (4π/15) ℓ⁴ X(p) + O(ℓ⁶).
- **First-law form of the defect.** By this lemma, the item-265 defect is exactly a first-law ("modular-energy") integral:
  δ(c A_G(∂D))|_V = 2π ∫_D ζ δ[(c/2π) 𝔖_nn] dV + O(ℓ⁶).
  - The integrand (c/2π)𝔖 is conserved where 𝔍 = 0.
  - ζ is ξ^t of the flat-diamond conformal Killing vector on the maximal slice, with κ = 1.
- **Consequence for ass:EE.** The defect is therefore the term with ξ in eq:first-law (ch06), with (c/2π)𝔖 in the place of the stress. In the first-law form eq:first-law-zero, ass:EE at this order requires a **state term with exactly minus this moment** for every p and n.
  - The requirement is now fully specified: weight, normalisation (c/2π) and conservation.
  - On directions with δ𝔖_nn(p) = 0, no term is needed.
- **GR reading of the structure.** Reading the defect as the first-law integral of a stress (c/2π)𝔖 is the GR first law with 1/(4G) := c, because Ein = 𝔖 on the shell.

**Three candidate compensators fail (bounded obstruction, three new hypothesis classes):**

- **(i) The fluctuation vacuum of the background (the one-loop vacuum family).**
  - Given the local expansion for every background and ball, the ΛUV² part of S_D *is* c·A_G(∂D) as a function of (background, ball).
  - The fixed-algebra first-law term δ⟨H_D^(0)⟩ (appH L2236-2250) is part of c·δA_G, not an additional term.
  - So relaxing H7 inside this family is vacuous.
- **(ii) Classical (coherent) configurations: the tree density, or ρ and torsion as a classical Maxwell–axion configuration.**
  - The entropy of a Gaussian state depends only on its covariance, so shifting the mean leaves S_D unchanged for every region and to all orders.
  - Meanwhile a local quadratic energy changes at first order about a nonzero mean.
  - So no first-order entropy is supplied. A compensator needs a change of covariance.
- **(iii) The tree density's metric stress.**
  - It is exact: −(2/ρ)(η_μν − ¼ G_μν G^{αβ}η_αβ).
  - It is traceless and has no derivatives.
  - At constant blocks it varies along constant δρ = 0 directions, where the area change vanishes. So it cannot be the compensator.

**What this means for the target.** Relaxations 2 and 3 of review-265-r2 do not yield a compensator in these classes. The missing ingredient must be a **change of fluctuation covariance (an entangled, non-coherent excitation) that is not the vacuum of the varied background** and has CHM moment −(c/2π)δ𝔖_nn. The alternative is to modify the background equation (H4; the induced ΛUV² terms, F-gated).

Problem B remains **OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL**. Nothing is closed.

## Target and status

- **Problem B.** appH L2202-2205, verbatim: "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. The first-law identity is established, but the stationarity condition for the tensor block is not derived."
- **Original target (Missing step, appH L2225-2234).** Derive δS_D = 0 for the allowed fixed-volume variations from the microscopic dynamics. Establish the area contribution and its relation to the emergent metric.
- **Exact criterion (appH L2236-2262).** δS_D = 0 ⟺ δ⟨H_D^(0)⟩ = 0, conditional on ass:EE and on H_D^(0) being non-scalar.
- **ch17 L708-711 (B as a lemma).** ass:EE is no longer an assumption; fixed-volume variations include the non-conformal tensor block; and the derivation does not invoke ass:dictionary.
  - The current full-GR criterion list (ch17 L700-712) includes A and B among the critical-path items.
- **Edge:** frontier rank 10, `B.stationarity-state-term-one-loop-balance-poisson-limit`. This is review-265-r2 relaxations 2 (H7) and 3.
- **Dependencies:**
  - item 265 (defect formula, appH L3561-3662);
  - item 257 (local expansion, L2806-2911);
  - ch06 eq:first-law, eq:first-law-zero, prop:ward, def:allowed;
  - F (coefficient c; L4059-4062 F-gate);
  - the induced-action paragraphs L4190-4205 (no ΛUV² one-loop terms at (N_s, n_D) = (6, 2)).
- **Classification of this package:** PROGRAMME-CONDITIONAL sub-lemma (first-law form) plus a bounded obstruction. It is not DERIVED closure.
- **Discrepancies:** none found between the ledger and ch17 for B.

## Source reading

Method: digest plus targeted reads. This is **not** a full scan.

- **Digest status.** The digest is compact and marked DIGEST CURRENT; on this dirty tree that is not proof of freshness. I re-hashed live:
  - appH `6f43d09160d8c32a2de68688978f2a1cd94162cc` (1,520,568 B);
  - bib `f41cd0c0461d0c7574b3d0dd38da216a6cd87629`.
- **Read in full (appH):**
  - L2202-2262: ledger label, Missing step, exact criterion;
  - L2806-2911: item 257;
  - L3561-3662: item 265;
  - L4047-4068: which first law;
  - L4169-4188: fixed-state vs smooth replica, LM dynamical metric;
  - L4190-4205: next order at (6,2), N_tot = κ_X = 0, weighted a_1 = 0 pointwise;
  - L4144 and L4350-4355: G_A = G_T, Iyer-Wald consequence.
- **Read in full (ch06):** L60-82 (ass:EE); L150-170 (eq:HD-boost); L213-275 (eq:first-law, eq:first-law-zero, def:allowed head); L360-410 (prop:ward).
- **Read in full (ch07):** L30-50.
- **Ledger, reviews and planning files:**
  - ledger ## 253, ## 256, ## 265, plus the 256/257 follow-up leads;
  - proposals/265 review-r2 in full, and review-r1 relaxation list;
  - frontier `recommended_next_target_post265`.
- **Not read in full:** reports/sme-scout-20261222-0443.md. I skipped it for budget; the edge carries no planner method, and no literature result is imported here.
- **label_index** was run for eq:first-law-zero, prop:ward and eq:first-law. I read the appH use sites L4052, L4144 and L4350-4354 and the ch06 use sites.
- No file was unreadable.

## Research and reasoning

### R1. CHM moment lemma and first-law form (exact; script `chm_moment.py`, M1/M3)

**The moment lemma.**
- Use Riemann normal coordinates at p in Π with the induced metric h. Geodesic balls are coordinate balls, and √h = 1 − Ric_ij x^i x^j/6 + O(x³).
- Expand X = X(p) + x·∇X + ½ x x ∇∇X. Then:
  - the linear term integrates to zero by parity;
  - the √h correction and the Hessian term are O(ℓ⁶);
  - ∫_0^ℓ 4π r² (ℓ²−r²)/(2ℓ) dr = 4πℓ⁴/15.
- So ∫_D ζ X dV = (4π/15) ℓ⁴ X(p) + O(ℓ⁶). Sympy confirms that the remainder starts at ℓ⁶.
- Tooth: the weight (ℓ²−r²)/ℓ gives 8π/15.

**The first-law form of the defect.**
- Item 265 gives δ(c A_G)|_V = c (4π/15) ℓ⁴ δ𝔖_nn(p) + O(ℓ⁶) on its directions.
- Apply the lemma with X = δ[(c/2π) 𝔖_nn]. The field n is the unit normal of Π_G, and 𝔖_nn is a smooth function on Π.
- Result: the displayed identity in the payload.

**Why ζ is the right weight.** ζ coincides with ξ^t at t = 0 for ξ = [(ℓ²−t²−r²)∂_t − 2tr∂_r]/(2ℓ). Its surface gravity at r = ℓ is |∂_r ξ^t| = 1. So (2π/κ)∫ξ^ν dΣ^μ T_μν = 2π∫ζ T_00 dV on the flat maximal slice, which is the weight of eq:first-law and eq:HD-boost.

**Signs.** The sign relating the Euclidean T_nn to the Lorentzian T_00 goes through ass:lorentzian. It is deliberately *not* asserted.

**Balance algebra.** M3 checks c(4π/15)ℓ⁴(δEin − δ𝔖) = c δA|_V − 2π·(4π/15)ℓ⁴·(c/2π)δ𝔖.
- So a state term with moment −(c/2π)δ𝔖_nn balances the defect on the shell, because Ein = 𝔖.
- Equivalently, imposing eq:first-law-zero with T^op ≅ (c/2π)𝔖 is the linearised Einstein form.
- This *characterises* the required term. It does **not** produce it. Inserting T^op := (c/2π)𝔖 would be inserting the target, and the payload says explicitly that this identification is not made.

### R2. Candidate (i): the one-loop vacuum family (exact given the local expansion)

**Setting.** The family is: background ω, with the replica/reduced state of the Gaussian fluctuation vacuum on ω.

**Argument.**
- Item 257 (extended as in 265's scope) gives S_D|_{ΛUV²} = c·A_G(∂D) for every regular background and every smooth bounded region.
- This is a *function of (ω, D)*. Its first-order change along any path (ω_ε, D_ε) is c·δA_G(∂D), at fixed volume, as 265 computed.
- The fixed-algebra first law δS_D = δ⟨H_D^(0)⟩ (L2236-2250; exact, relative-entropy argument) is the part of this change at fixed D. The change of D is the rest.

**Conclusion.**
- At order ΛUV² this family contains no term beyond c·δA_G.
- "Relaxing H7" by adding the first-law term double-counts.
- The other orders (ΛUV, log, finite) have different powers of ΛUV and cannot cancel an order-ΛUV² ℓ⁴ term at fixed ΛUV.

**Consistency with ch06.** In the vacuum family the matter term of eq:first-law at order ΛUV² is already contained in the area term, once its coefficient is named c. This agrees with the ch06 wording: allowed variations "do not inject an arbitrary excited-state entropy".

**Numerical check (G1, `gaussian_first_law.py`).** The first law dS = ½Tr(h dΓ) for a Hessian change was checked, with h from Williamson (J h = 2i arccoth(−2iΓJ)).
- Relative difference 1.5e-9.
- Tooth: doubling the kernel gives relative difference 1.0.
- A thermal β = 2 reference is used so that the state is faithful, because near-pure vacuum modes make h ill-conditioned. The identity holds for any faithful reference.

### R3. Candidate (ii): classical/coherent configurations (exact)

**Argument.**
- A Gaussian state is fixed by its mean and its covariance Γ, and S_D is a function of the symplectic spectrum of Γ_D alone.
- A shift of the mean at fixed Γ (a Weyl displacement) therefore leaves S_D unchanged, for every region and to all orders.
- About a reference with nonzero mean r̄, a local quadratic energy E_D changes *linearly* in the shift. G2: dE_D/ds = −2.342 at a coherent reference and 0 at the vacuum reference, while dS_D = 0 exactly in both.
- Tooth G3: a squeeze (a change of Γ) gives dS_D/dε = 0.147 ≠ 0.

**Meaning for NAMCG.** A first-order change of a nonconstant background, realised as a shift of the fluctuation mean about the unchanged background (Moser: ω → ω + dA is a shift of the gauge-field fluctuation), supplies **no** first-order entropy. Yet its classical stress changes at first order.

- This is exactly the 265 situation: the area changes by c(4π/15)ℓ⁴δ𝔖, and the classical content carries no entropy.
- So relaxation 3 in its "tree density / classical Maxwell–axion" reading fails.
- The same phenomenon occurs in semiclassical GR with a coherent matter background: first-order variations of a coherent amplitude change the area through δ⟨T⟩ (a cross term) but not the matter entanglement entropy. This is a structural remark only, not an imported result.

### R4. Candidate (iii): metric stress of the tree density (exact; `tree_stress.py`)

**The density.** By appH L4193, the Poisson-limit density of the first term of eq:Smatrix is ∝ ρ Θ^{μν}Θ^{μν} = ρ G^{μν} η_μν (with η = δ and G^{-1} = ΘΘ^T). Since √G = ρ², ρ = (det G)^{1/4}, so the density is L(G) = (det G)^{1/4} G^{μν} η_μν.

**Its stress.** Using δ(det G)^{1/4} = −¼ (det G)^{1/4} G_μν δG^{μν}:
T_μν = −(2/√G) ∂L/∂G^{μν} = −2ρ^{-1}(η_μν − ¼ G_μν G^{αβ}η_αβ).

**Checks.**
- T1: the formula matches a finite variation for 3 random rational G and 4 components each, exactly.
- T2: the stress is traceless. L is Weyl invariant; tooth: exponent ½ breaks it.
- T3, constant anisotropic block (θ₁, θ₂) = (3/2, 1/2), constant directions with δPf = 0: δT_nn = 45/8 and −26415/4232 (rescaling direction), and −5/2 and 21001/4232 (random direction).
- T3, isotropic block: δT_nn = 4, 12/7, −16/3, 12/7. Here T itself is 0.

**Why this excludes it.** Constant directions are linearised tree solutions with zero curvature change, so the area defect is 0 there (items 256 and 265). A compensator equal to this stress would therefore break the constant-block stationarity of items 256/257.

**Derivative count.** T^tree carries no derivatives of ω, while 𝔖 carries two. They cannot be proportional on the tested directions.

### R5. Explored forks (proposal-level only, not in the payload)

- **(F-a) Treated content (N_s, n_D) = (6, 2).**
  - L4197: the weighted a_1 vanishes pointwise, so there is no ΛUV² term in the one-loop action and no ΛUV² vacuum-polarisation stress.
  - L4173-4176: the fixed-state replica has c = 2; the first-order smooth replica has c^sm = 0.
  - *If* the local expansion and 265's defect extend to the Dirac sectors (not shown: item 257 is n_D = 0), then at this content and order:
    - fixed-volume stationarity on these balls holds iff c·δ𝔖_nn(p) = 0;
    - that is, on the smooth replica with no condition; on the fixed-state replica only on δ𝔖_nn = 0 directions.
  - So replica selection decides the ΛUV² question at (6, 2). This transfers to the open replica-selection item (L4173: "which replica the matrix state selects ... not derived").
- **(F-b) Pointwise proper-time limits Λ²(x) = Λ²(ρ) (cell count; item 257 lead 2).**
  - M2: ∫_{S_ℓ} f dA = f(p)A + (2π/3)ℓ⁴ Δ_Π f(p) + O(ℓ⁶).
  - On δρ = 0 directions with Π_G geodesic-swept (K(p) = 0), the extra defect is (2π/3)ℓ⁴ δ(□f − ∇_n∇_n f)(p), which is (5/2)× the area weight.
  - Every term carries ∂ρ̄ or ∂∂ρ̄ at p, so it cannot touch the torsion part of δ𝔖.
  - Not pursued to a numerical no-go (low value; F/N-gated limits).
- **(F-c) Sudden / unrelaxed state** (old covariance, new mean). This is R3 in disguise: the entanglement-defined geometry is then unchanged. Recorded only.

## Claim classification

| # | Claim | Class |
|---|---|---|
| C1 | CHM moment lemma, (4π/15)ℓ⁴X(p) + O(ℓ⁶), curved 3-metric | established derivation (+ sympy) |
| C2 | Defect = 2π∫ζ δ[(c/2π)𝔖_nn] + O(ℓ⁶); (c/2π)𝔖 conserved where 𝔍 = 0 | conditional, on item 265's conditions (local expansion, proper-time limits, assumptions, two-jet qualifier) |
| C3 | ass:EE in form eq:first-law-zero requires a state term with moment −(c/2π)δ𝔖_nn; none needed on δ𝔖_nn = 0 | conditional; Euclidean-Lorentzian sign not fixed |
| C4 | One-loop vacuum family: no further ΛUV² term; first-law term is part of cδA_G | conditional on the local expansion for every background and ball |
| C5 | Gaussian displacement leaves S_D invariant; local energy changes at first order about a nonzero mean | established (exact, plus numerics) |
| C6 | Tree-density metric stress −2ρ^{-1}(η − ¼G tr_G η): traceless, derivative-free, nonzero δ on constant δρ = 0 directions | established (exact) |
| C7 | (6,2) fork: stationarity iff c·δ𝔖_nn = 0; replica decides | conditional (Dirac extension not shown), proposal-only |
| C8 | T^op = (c/2π)𝔖 | NOT claimed (would be inserting the target) |

## Proposed changes

**File:** `chapters/appH-microscopic-proofs.tex`. This is a pure insertion; nothing is replaced and all existing text stays.

- **Anchor** (unique, count 1, PRE L3663): `\paragraph{The interface-deformed cone operator (model classification; not closure).}`
- The payload is inserted immediately before the anchor, i.e. directly after item 265's closing "Problem~B remains open and PROGRAMME CONDITIONAL." and its blank line.
- **Payload:** `payload_r1_crlf.tex` (the CRLF form of `payload_src_r1.tex`, LF source):

```latex
\paragraph{The \(\LUV^2\) defect about nonconstant backgrounds as a first-law term, and three terms that do not balance it (derivation within the class; bounded obstruction; not closure).}
Keep the setting, the small balls and the directions of the preceding paragraph, and write \(c\) for the
coefficient of \(A_G(\partial D)\) in the \(\LUV^2\) term. With \(r\) the geodesic distance from \(p\) in \(\Pi\) and
\(\zeta=(\ell^2-r^2)/(2\ell)\), the time component on the maximal slice of the conformal Killing vector of the flat
diamond of radius \(\ell\) normalised to \(\kappa=1\), every smooth function \(X\) on \(\Pi\) obeys
\[
  \int_D\zeta\,X\,\mathrm dV=\frac{4\pi}{15}\,\ell^4X(p)+O(\ell^6)
\]
for geodesic balls of a smooth three-metric (Riemann normal coordinates; the terms odd in \(r\) integrate to zero, and
the curvature of the volume element and the second derivatives of \(X\) enter at order \(\ell^6\)). The first-order
change of the \(\LUV^2\) term at fixed volume found there is therefore
\[
  \delta\bigl(c\,A_G(\partial D)\bigr)\big|_V
  =2\pi\int_D\zeta\,\delta\Bigl[\frac{c}{2\pi}\,\mathfrak S_{\mu\nu}n^\mu n^\nu\Bigr]\mathrm dV+O(\ell^6),
\]
an integral of the form of the term with \(\xi^\nu\) in Equation~\eqref{eq:first-law}, with \(c\,\mathfrak S/(2\pi)\),
which is conserved where \(\mathfrak J=0\), in the place of the stress tensor; the sign relating this Euclidean form
to that term is fixed by the Lorentzian reading and is not treated here. In the form~\eqref{eq:first-law-zero} of
Assumption~\ref{ass:EE}, stationarity on these balls at this order requires a term of the state whose first-order
change cancels this integral for every \(p\) and \(n\). On the directions with
\(\delta[\mathfrak S_{\mu\nu}n^\mu n^\nu](p)=0\) none is needed. Three candidates do not supply it.

\emph{The fluctuation vacuum of the background.} If the local expansion holds for every background of the family and
every ball, the \(\LUV^2\) part of \(S_D\) is \(c\,A_G(\partial D)\) as a function of the background and of the ball,
and its first-order change is \(c\,\delta A_G(\partial D)\). The first-law term
\(\delta\langle H_D^{(0)}\rangle\) of the fixed-algebra identity of the ledger is part of this change, not an addition
to it, so the reduced states of these vacua contain no further term of order \(\LUV^2\).

\emph{Classical configurations.} The entropy of a Gaussian state depends on its covariance alone. A shift of the mean
of the fluctuations at fixed covariance therefore leaves \(S_D\) unchanged for every region and to all orders in the
shift, whereas about a nonzero mean the expectation of a quadratic local energy changes at first order in it (checked
on a finite harmonic lattice). A term carried by \(\rho\) and the torsion as a classical configuration of the
fluctuations is therefore zero at first order; a balancing term requires a change of the covariance.

\emph{The tree density.} Since \(\sqrt G=\rho^2\), the density \(\rho\,G^{\mu\nu}\eta_{\mu\nu}\) of the first term of
Equation~\eqref{eq:Smatrix} is \((\det G)^{1/4}G^{\mu\nu}\eta_{\mu\nu}\), and its metric stress, defined as for
\(T^{\mathrm{op}}_{\mu\nu}\) in Proposition~\ref{prop:ward}, is
\[
  -\frac{2}{\sqrt G}\,\frac{\partial\bigl((\det G)^{1/4}G^{\alpha\beta}\eta_{\alpha\beta}\bigr)}{\partial G^{\mu\nu}}
  =-\frac{2}{\rho}\Bigl(\eta_{\mu\nu}-\tfrac14G_{\mu\nu}G^{\alpha\beta}\eta_{\alpha\beta}\Bigr),
\]
traceless and free of derivatives (exact). At a constant block it changes at first order along constant directions
with \(\delta\rho=0\), on which the area change vanishes (exact rational examples), so it is not the required term.

These statements are for the setting and hypotheses of the preceding paragraph, with, for the first candidate, the
local expansion for every background of the family and every ball. They do not compute an excited state or a change of
covariance with the required moment, do not identify \(T^{\mathrm{op}}_{\mu\nu}\) with \(c\,\mathfrak S/(2\pi)\), do
not treat terms of order \(\LUV^2\) in the one-loop action or the equation it modifies, and do not derive the
coefficient \(c\), whose value depends on Problem~F, or Assumption~\ref{ass:EE}.
Problem~B remains open and PROGRAMME CONDITIONAL.
```

- **Labels used** (each defined exactly once; checked by grep and by the kit's label guard): eq:first-law, eq:first-law-zero, ass:EE (ch06); eq:Smatrix (ch03); prop:ward (ch06). No new labels and no citations.
- **Stale passages elsewhere:** none. Item 265's sentence "Stationarity of δS_D on these directions requires the other terms of δS_D to supply minus that change at order ℓ⁴; no such term is computed here." stays true. The new paragraph sharpens it without contradiction, so no edit is needed.
- **3(c):** not triggered. This is a pure insertion; no definition, assumption, scope or status passage is edited, and no existing sentence changes tier.

## Verification scripts

All scripts are in `proposals/266-b-state-term-balance/`. Each run took under 2 minutes.

| Script | Checks | Expected invariant output |
|---|---|---|
| `chm_moment.py` → `chm_moment_out.txt` | M1 moment lemma; M2 weighted area; M3 balance algebra; teeth | `expected 4*pi*X0/15: True`; `lowest power of l: 6`; `TOOTH weight ... 8*pi*X0/15`; `equals (2pi/3) Lap f: True`; `M3 balance identity holds: True` |
| `tree_stress.py` → `tree_stress_out.txt` | T1 Hilbert stress vs finite variation; T2 traceless and Weyl-invariant, with exponent-½ tooth; T3 nonzero δT_nn on constant δPf = 0 directions | `T1+T2 PASS`; `trace = 0` ×3; `Weyl ... True`; `TOOTH exponent 1/2 ... False`; `rescaling n=[1, 0, 0, 0]: dPf=0 dT_nn=45/8` (aniso), `... dT_nn=4` (iso) |
| `gaussian_first_law.py` → `gaussian_first_law_out.txt` | G1 first law, with kernel-doubling tooth; G2 displacement neutrality and first-order energy change; G3 squeeze tooth | `rel diff = 1.5e-09`; `TOOTH ... rel diff = 1.0e+00`; `dS_D/ds = 0.0e+00` (both); `dE_D/ds = -2.342117e+00`; `dS_D/de = 1.472636e-01` |
| `make_payload_r1.py` → `make_payload_r1_out.txt` | PRE pin, kit guards + 22 CTRL-FIRED, own html-entity guard + control, backslash survival + control, quote-check (6 quotes) + control, splice, independent POST | see pack |
| kit `cert` → `cert_r1_out.txt` | out-of-repo compile | `CERT PASS` |

**Reproduction pack.** Run from the repository root.

```
python proposals/266-b-state-term-balance/chm_moment.py
python proposals/266-b-state-term-balance/tree_stress.py
python proposals/266-b-state-term-balance/gaussian_first_law.py
python proposals/266-b-state-term-balance/make_payload_r1.py
python scripts/payload_kit.py cert <scratch-outside-repo> chapters/appH-microscopic-proofs.tex=proposals/266-b-state-term-balance/appH-spliced-r1.tex --probe "three terms that do not balance it"
```

Expected pins:

- **PRE:** `6f43d09160d8c32a2de68688978f2a1cd94162cc`, 1,520,568 B; anchor line 3663.
- **Guards:** `payload guards: CLEAN`. All kit controls print CTRL-FIRED: bom, bare-lf, bare-cr, control-byte, double-blank, trailing-ws, label, display-balance, inline-balance, brace-balance, long-inline, non-ascii, start, closer, closer-count, closure-claim, process-language, new-label, escape-tail, inline-split, double-backslash-cmd, orphan-name.
- **Own guards:** `CTRL-FIRED html-entity (own guard)`; `backslash survival: OK 124 commands`; `CTRL-FIRED backslash-survival`; `quote-check: CLEAN 6 quotes`; `CTRL-FIRED quote-check (8pi/15 injected)`.
- **INS:** `63db5e4479404fa1fa672b34b2e1740571b03db9`, 4,290 B, 51 CRLF. The payload ends `CONDITIONAL.\r\n\r\n`.
- **POST:** `04a0ef2a28bc55611b080766d4ebd5024f08fcb8`, 1,524,858 B, equal to the independent slice recomputation. The payload occupies L3663-3713 and the anchor moves to L3714.
- **CERT:**
  - pdflatex/bibtex/pdflatex/pdflatex rc = [0, 0, 0, 0];
  - 0 undefined citations or references, 0 multiply defined, bibtex 0 warnings;
  - Overfull total 0 (max 0.000pt), 625 pages;
  - probe found 1;
  - diff-check control FIRED;
  - `CERT PASS`.

**Counterexample teeth and off-default coverage.**

- CHM weight (ℓ²−r²)/ℓ gives 8π/15.
- A missing ½ in the Hessian term gives 4π/3.
- Tree-density exponent ½ breaks Weyl invariance.
- Doubled modular kernel: relative error 1.
- Squeeze changes S.
- Both anisotropic and isotropic blocks are covered, with two directions and two normals each.
- 3 random metrics for T1.

**Off-default values for the gatekeeper to try:**

- other N, k and BETA in `gaussian_first_law.py` (e.g. N = 30, k = 5, BETA = 1);
- other (θ₁, θ₂) in `tree_stress.py`.

## Decisions Taken

- **D1 — no induced-action compensator.** Not using the one-loop induced ρR / κ_X terms as the compensator follows the orchestrator instruction: they are F-gated and vanish in the treated class. They are recorded only as the H4 route ("the equation it modifies").
- **D2 — characterise, do not posit.** I chose to *characterise* the required state term (C2/C3) rather than posit T^op = (c/2π)𝔖. Positing it would insert the target and import Jacobson's equilibrium as input.
- **D3 — test the three natural candidates.** These were the vacuum family, coherent configurations and the tree density. Fork (F-b), the cell-count cutoff, was only computed analytically, because it is F/N-gated and its likely outcome is a no-go in a new class (low priority under the 2026-11-20 directive).
- **D4 — keep the (6,2) fork out of the payload.** It needs the Dirac extension of the local expansion, which is not shown.
- **D5 — payload placement and size.** The payload goes immediately after item 265, using the default anchor. It is kept to a single paragraph block, with one status sentence.

## Milestone assessment

Routine. This is a conditional sub-lemma (first-law form) plus a bounded obstruction to two named relaxations. It is not a critical-path derivation and not a BREAKTHROUGH. If the gatekeeper judges the obstruction direction-changing, M2 could be argued; I do not claim it. Suggested code: **none**.

## Status-label recommendation

- Current critical-path set (ch17 L700-712 and the appH ledger): A, B, C, D1, E, F, G-derived and N.
- Affected label: Problem B only, which stays **OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL**.
- No change is proposed.

## Author decision needed

None.

## Remaining open step

Ranked derivation-first.

**Missing step:** derive δS_D = 0 on fixed-volume variations (appH L2225-2234). About nonconstant backgrounds at order ΛUV² this needs a term with CHM moment −(c/2π)δ𝔖_nn.

1. **Non-coherent fluctuation excitation tied to the background change (positive-aimed).** Construct, from the matrix measure, the first-order change of the fluctuation *covariance* that accompanies a background change but is *not* the vacuum of the varied background. For example: the item-264 full-measure cut evaluated about a nonconstant background, or the item-253 transported-tip cover in the Poisson limit. Then compute its CHM moment at order ΛUV².
   - Its success criterion is positive: moment = −(c/2π)δ𝔖_nn.
   - Transfer from this package: C2/C3 fix the target moment exactly; C5 excludes mean shifts.
   - Ungated on the cover side; A-touching on the Jordan-cut side.
2. **Replica selection at (6, 2) (positive-aimed, F-coupled).**
   - On the smooth replica c^sm = 0, so the ΛUV² defect vanishes identically. The area law and G_eff would then sit at the order where a scale enters (mass splitting, L4203; KK modes of Steinacker2023).
   - It first requires the Dirac extension of item 257's local expansion.
   - It transfers to the open replica/tip selection of L4173-4176.
3. **The background equation modified at order ΛUV² (H4).** This is F-gated: blocked by F.coeff; N_tot = κ_X = 0 in the treated class. It is the G_A = G_T comparison of L4144.
4. **Lorentzian sign of the first-law form** (ass:lorentzian; E-gated).
5. **Record only:**
   - cell-count pointwise limits (F-b; cannot reach the torsion part);
   - sudden state (F-c; this is R3);
   - two-jet extension (firms up the 265 obstruction only).

## Special instructions for the gatekeeper

- **Do not let the text assert any of the following:**
  - that T^op equals (c/2π)𝔖;
  - that a compensating state exists;
  - that the Euclidean sign matches eq:first-law;
  - any statement for Dirac sectors;
  - any value of c.
- **Re-derive these:**
  - the CHM lemma, including the ℓ⁶ remainder: parity kills the first moment; the volume-element and Hessian terms are ℓ²-suppressed;
  - the tree-density metric stress: (det G)^{1/4}, with the trace removed by the ¼;
  - the vacuum-family argument (C4): it rests on the local expansion holding as a function of (background, ball). Check that the wording keeps that conditional.
- **Check the ζ normalisation claim:** the CKV ξ^t at t = 0 is (ℓ²−r²)/(2ℓ), with κ = 1.
- **Check that "defined as for T^op in Proposition ref{prop:ward}"** is a fair description. The tree density is a background density, not a block's quadratic action; the text says "defined as for", not "is".
- **Hygiene:**
  - one closing status sentence;
  - no process language;
  - inline math ≤ 90 B;
  - the cert reports 0 Overfull above 2pt.
