# Proposal 270-b-matrix-subsystem-stationarity, round 2

## Result

Round 2 addresses review-r1 (ACCEPT WITH REQUIRED REVISIONS | M2 | RESEARCHER-DECISION | first | OPEN 0/2). The package's claims are unchanged in substance from r1. Only the payload's final sentence goes, and the record's account of the mechanism is corrected.

**Established or derived within the class (unchanged from r1, re-verified by the gatekeeper):**
1. **Lemma W.** For geodesic balls of a smooth 3-metric and any smooth weight c: ∫_{∂B_ℓ} c dA = 4πℓ²c(p) + ℓ⁴[(2π/3)Δc − (2π/9)cR](p) + O(ℓ⁶). The fixed-volume first variation, with c unchanged to second order at p, is −(2π/15)ℓ⁴c(p)δR_Π + (2π/3)ℓ⁴(δΔ)c + O(ℓ⁶).
2. **Lemma R (order ℓ²).** On item 265's admissible directions, δω(p) fills ker ∂Pf. So an isotropic coefficient that is a function of the value of ω passes order ℓ² iff it is a function of ρ. Following review F6, this is exact about the constant block (see R2) and checked numerically about nonconstant backgrounds.
3. **Reduction.** Take c = c₀e^{F(ln ρ)}, with balls and volume taken in e^{2ψ(ln ρ)}G. Then fixed-volume stationarity at ℓ⁴ is equivalent to δR_Π(p) ∈ span{L₁, L₂}, with L₁ = (δΔ_Π)ln ρ(p) and L₂ = δ(G_Π^{ij})V_iV_j(p).
4. **Bounded obstruction (numerical, on exact two-jets).** The relative distance of δR_Π(p) from that span is 0.244 to 0.708 at the 18 tested backgrounds. The ρ-part is not in the span either. **No such coefficient** (that is, c nowhere zero; F3), with any ρ-conformal ball prescription, supplies item 266's compensator.

**Corrected mechanism (F1/F2; record only, not in the payload).** On the admissible space, δR_Π(p) is a linear function of the **first jet** of the direction. It is in fact a linear function of the first jet of the induced-metric change δh_Π at p. That jet has rank 13 on the admissible space (12 at seed 8, s = ½, where the nullity is 101). L₁ and L₂ are first-jet functionals of δh_Π of the same kind.

So the obstruction is a **codimension fact**: δR_Π is one linear form in a roughly 13-dimensional space of first-jet forms, and it does not lie in the particular 2-dimensional subspace spanned by L₁ and L₂. It is not missing second-derivative content. The r1 sentence claiming otherwise is deleted from the payload (corrected snippet applied verbatim). I re-verified the first-jet membership independently in `crho_aniso.py`: the residual of δR_Π against the 1-jet of δh_Π is ≤ 6.2e-14 at all 18 backgrounds. This agrees with the gatekeeper's `jetdep.py`.

**Exploratory, record only, not a claim of this package.** For the RESEARCHER-DECISION I ran avenue (1): orientation-dependent pointwise edge densities c(ω, N), with N the edge binormal.
- **New lemma W_aniso, exact in sympy.** For a traceless symmetric 2-tensor field T̊ on Π, with N the unit normal of the geodesic sphere,
  ∫_{∂B_ℓ} T̊(N,N) dA = (4π/15)ℓ⁴[∇^i∇^jT̊_ij − (1/3)Ric^{ij}T̊_ij](p) + O(ℓ⁶).
  There is no ℓ² term, so the order-ℓ² condition and the fixed-volume coupling are automatic.
- **Span test with 50 extra columns.** The columns are the l = 2 harmonics T̊ ∈ {EE, BB, EB, EC, BC} (C = E × B), with coefficient functions of the (ω, u) invariants (ρ, κ, σ) Taylor-expanded to second order. The residual of δR_Π drops from 0.244-0.708 to **0.0102-0.162**, but never to numerical zero. The positive control is ≤ 1.8e-14.
- **Joint fit across gradient scales.** The coefficients are common across s, because the backgrounds share ω(p). The residual is 0.0120-0.163.
- **Constant block.** The anisotropic columns do **not** vanish there (column norms 1.3-35).
- **Reading.** No pointwise edge density, of any orientation dependence, supplies the compensator at the tested backgrounds. Higher harmonics (l ≥ 3) do not enter at ℓ⁴ (argument in R6, not scripted).

This exploratory result informs the decision (Decisions Taken, D5). It is not in the payload, whose "not covered" list stays neutral.

Problem B remains OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. Nothing is closed.

## Target and status

- **Problem.** Problem B, appH `sec:status-B` (L2199-2234). Live appH sha1 85ed18dc29cb0a38d499d0f9831d4d2f8344acca, 1,524,996 B, re-hashed this round and equal to the PRE pin.
- **Ledger label (verbatim).** "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. The first-law identity is established, but the stationarity condition for the tensor block is not derived."
- **ch17 (L121-138).** "CRITICAL PATH; OPEN." Closure requires fixed-volume variations of the tensor (non-conformal) block derived from the microscopic action, a specified map g⁽⁰⁾ ↦ g, and no already-existing metric.
- **Critical-path set** (re-derived from ch17 and the ledger, as in review-r1): A, B, C, D1, E, F, G-derived, N.
- **Original target.** Derive δS_D = 0 for the allowed fixed-volume variations from the microscopic dynamics, establish the area contribution and its relation to the emergent metric, and do so without presupposing that metric.
- **Dependencies.**
  - ass:EE (ch06:71), def:rhoD, def:allowed.
  - Problem A: the nonconstant-Θ subsystem, which is author-parked.
  - Problem F: the value of c.
  - Problem E: the Lorentzian sign.
- **Discrepancies.** None new. The Euclidean/Lorentzian sign convention is inherited from items 265/266, as recorded in r1.
- **Classification.** PROGRAMME-CONDITIONAL: a derivation within the class plus a bounded obstruction. Not DERIVED for Problem B.

## Source reading

**Digest + targeted reads.**
- Re-read this round:
  - review-r1.md in full and proposal-r1.md in full;
  - appH L3660-3714 (item 266's paragraph and the anchor);
  - ledger blocks ## 266-268, for the open relaxations and routed items.
- The r1 targeted reads stand. They are listed in proposal-r1 §Source reading, and the gatekeeper's literal full scan at ordinal 182 plus delta reads covers the rest.
- appH was re-hashed: 85ed18dc…, equal to the PRE pin and to the gatekeeper's manifest value.
- No definition, assumption, scope or status passage changes, so 3(c) is not triggered. No literal full scan is claimed.
- No file was unreadable.

## Research and reasoning

R0-R3 of r1 stand, with the corrections below. Only the changed or new parts are given here.

### R2 (F6 adopted, record only). Lemma R is exact at the constant block

At a constant block, every constant δω with ∂Pf·δω = 0 is admissible exactly:
- it is closed;
- δρ ≡ 0;
- δ𝔍 ≡ 0, because the background has 𝔍 ≡ 0 and the variation is constant.

Every nondegenerate value of ω is a constant block, and the level sets of Pf have (3,3) signature and are connected. So "an isotropic pointwise coefficient passes order ℓ² iff it is a function of ρ" holds exactly. The numerical rank check (`rank_check.py`) confirms it about nonconstant backgrounds. As review F6 notes, the ℓ² selection largely restates the manuscript's constant-block observation (appH L2884-2892). It is a constraint, not progress on Problem A. The payload's "(checked at the backgrounds below)" stays accurate and is not changed.

### R3 (F4 corrected). The conformal reduction

R̃ = e^{−2φ}(R − 4Δφ − 2|dφ|²) and Δ̃w = e^{−2φ}(Δw + ⟨dφ, dw⟩), with φ = ψ = Ψ(ln ρ) and w = e^{W(ln ρ)}. On admissible directions F, Ψ, w and ln ρ are unchanged to second order at p. Using Δw = w[W′Δ ln ρ + (W″ + W′²)|V|²] and ⟨dψ, dw⟩ = wΨ′W′|V|²:

  δR̃ = e^{−2ψ}[δR_Π − 4Ψ′L₁ − (4Ψ″ + 2Ψ′²)L₂],
  (δΔ̃)w = e^{−2ψ} w [W′L₁ + (W″ + W′² + Ψ′W′)L₂].

r1 had dropped the overall factor w and the term W′². As review F4 notes, the slip is harmless: (a, b) are minimised over freely, and the payload states only "constants a and b fixed by the first two derivatives of F and ψ", which remains true.

### R4 (F1/F2 corrected). The mechanism is codimension, not missing second derivatives

The r1 statement "δR_Π contains ∂∂δω(p), the two functionals do not" is **withdrawn**. On the admissible space (δρ = 0 to second order, δ𝔍 = 0 to first order at p, 𝔍 = ∂𝔍 = 0 at p), the item-265 Ricci identity gives δRic(p) = δ[−∇∇ ln ρ + 𝔗](p). With δρ vanishing to second order, this is linear in δω(p) and ∂δω(p) only (review-r1, `jetdep.py`).

Numerically (`crho_aniso.py`, all 18 backgrounds):
- the residual of δR_Π against the 24 first-jet functionals of δh_Π (the values h_ij and ∂_a h_ij at p) is ≤ 6.2e-14;
- those functionals have numerical rank 13, or 12 at seed 8, s = ½;
- L₁ = −h^{ij}∇_i∇_j ln ρ − (∇_ih^{ij} − ½∇^jh)∂_j ln ρ and L₂ = −h^{ij}V_iV_j are first-jet functionals of h = δG|_Π by inspection.

So all three functionals lie in the same ~13-dimensional space. The obstruction is that δR_Π is not in the 2-dimensional subspace span{L₁, L₂}: a codimension statement. The size of the residual (0.24-0.71) measures how far δR_Π is from that plane inside the first-jet space.

### R4a (F5 disclosed and fixed). Rank of δω(p)

r1's `crho_span.py` reported the rank of δω(p) with `matrix_rank(tol = 1e-9 · max|entry|)`. At seed 21, s = 1 and at seed 8 this returned the sets {5, 6} and {4, 5}. This is a tolerance artefact:
- the sixth singular value reaches 3.5e-10 relative at seed 21, s = 1;
- at seed 8, s = ½ the fifth is 1.2e-11, where the constraint nullspace is ill-conditioned (nullity 101).

The definitive statement is `rank_check.py`'s: five singular values ≥ 0.14 relative, except the seed-8, s = ½ case, and the annihilator of the image equal to ∇Pf to 1 − |cos| ≤ 4.3e-9 at all 24 backgrounds.

The r2 script `crho_aniso.py` prints the normalised singular values of δω(p) (the SVD gap) instead of a thresholded rank. They reproduce `rank_check_out.txt`. The "rank(domega(p))" column of the r1 output files is superseded by `rank_check.py` and by these singular values. The span-test numbers are unaffected, because they do not use that column.

### R5 (F2 corrected). Hypotheses and forks, restated in first-jet terms

These hypotheses are unchanged from r1: (h1) isotropy; (h2) pointwise dependence on the value of ω; (h3) order Λ_UV²; (h4) ρ-conformal ball prescriptions; (h5) the local expansion on the background; (h6) the tested two-jets.

- **(h1) Orientation dependence — explored in r2 (exploratory, R6); negative at the tested backgrounds.**
  - Corrected rationale: an anisotropic density adds further first-jet functionals, and in general also second-jet ones, through δ[∇∇T̊ − Ric·T̊/3]. It can succeed only if those extra forms, together with L₁ and L₂, reach the δR_Π direction inside the first-jet space while their second-jet parts cancel.
  - The r1 rationale ("supplies the missing second-derivative content") is withdrawn.
- **(h2) Derivatives of ω in c — bottom (power counting, unchanged).** Λ⁰ times dimension-2 data gives ℓ²; Λ times dimension-1 data gives ℓ³, which is odd. Neither can produce a Λ²ℓ⁴ term at the same order.
- **(h4) Non-ρ-conformal prescriptions — re-assessed; no longer "bottom, same no-go expected".** The r1 reason, "they add first-derivative terms only", is void, because the target is itself first-jet. Two analytic remarks (record only, not scripted):
  - (i) *Weighted volume constraints* ∫_B ν dV. At order ℓ³ the constraint shifts the radius by δr = −(r/3)δν(p)/ν. That produces an order-ℓ² area term ∝ δν(p), so ν must be a function of ρ (Lemma R again). With ν(ρ), the ℓ⁴ terms add only (δΔ)ν and |V|²-type terms, which lie in span{L₁, L₂}. So the same no-go holds.
  - (ii) *Ball shapes from a non-conformal metric* G̃(ω, G). The ℓ² term of the G-area of a G̃-ball at fixed volume is an O(3)-invariant function of the anisotropy A = (G̃/G)° at p. Its first variation vanishes on all admissible directions iff the eigenvalues of G̃ relative to G are functions of ρ along them ("isospectral" anisotropy). Such prescriptions survive ℓ² and add new first-jet columns at ℓ⁴.
  - **But** the balls are then not geodesic balls of the emergent metric. That conflicts with ass:EE's diamonds of g unless the emergent metric is G̃. Since G^{μν} = Θ^{aμ}Θ^{aν}η_{ab} is fixed by the dictionary, that identification would be a core (dictionary) change: STRUCTURAL, not a researcher route.
- **(h3), (h5), (h6).** Unchanged from r1 (bottom).

### R6 (new, EXPLORATORY, record only). Avenue (1) computed: pointwise edge densities c(ω, N)

**Setting.** The edge ∂D ⊂ Π has binormal N = u ∧ n, with u the unit normal of Π and n the normal of ∂D in Π. A pointwise, orientation-dependent density is c(ω(x), N(x)). It is covariant because N is a unit bivector, which is boost-invariant in its plane. In terms of the slice data:
- E_i = ω(e_i, u);
- B is the slice dual of ω|_Π;
- C = E × B.

**Lemma W_aniso (exact; `aniso_lemma.py`).** In Riemann normal coordinates the unit normal of the geodesic sphere has components N^i = θ^i exactly (Gauss lemma). The sphere integral of T̊(N, N) then has:
- no ℓ² term (the angular mean of a traceless form vanishes);
- no ℓ³ term (odd);
- the ℓ⁴ term (4π/15)[∇^i∇^jT̊_ij − (1/3)Ric^{ij}T̊_ij](p), which is computed covariantly. The Christoffel corrections of RNC drop out of the fully symmetric θ⁴ moments.

The check uses the sphere area element sqrt(det g)|ν|_g and N^i = g^{ij}ν_j/|ν|_g, rather than assuming them, with g = δ − (1/3)R x x and a random polynomial T. Results at seeds 1, 2 and 7: the r², r³ and r⁴ residuals are 0. The tooth (Ricci coefficient 1/6 instead of 1/3) gives 1231π/1800.

**Higher harmonics (argument, not scripted).**
- The l ≥ 3 harmonics of c in n do not contribute at ℓ⁴. Every scalar linear in a symmetric g-traceless l ≥ 3 tensor and built with Ricci or second derivatives requires a trace of that tensor, which is zero up to the RNC correction g − δ = O(x²). Those corrections in turn give Ricci times a trace, which is also zero.
- Odd harmonics give order ℓ³ only, a separate leading-order condition, and nothing at ℓ⁴.
- So the l = 0 part (forced to c̄(ρ) by the ℓ² condition) and the l = 2 part exhaust the ℓ⁴ content of any pointwise c(ω, N).

**The l = 2 part.** It is a traceless symmetric tensor on Π built from (ω, u). The tensors EE, BB, EB, EC, BC and CC span all symmetric tensors when E, B and C form a frame. CC̊ reduces to the others with invariant coefficients. The invariants of (ω, u) under SO(4) number 9 − 6 = 3, taken as:
- ρ;
- κ = tr((G⁻¹ω)²);
- σ = |E|² − |B|².

Only the 2-jets of the coefficient functions enter at ℓ⁴. So the columns are δX[φT̊], with X[S] = ∇^i∇^jS_ij − (1/3)Ric^{ij}S_ij and φ ∈ {1, f, k, s, ff, fk, fs, kk, ks, ss}, where f = ln(ρ/ρ(p)), k = κ − κ(p) and s = σ − σ(p). With five tensors this gives 50 columns, plus L₁ and L₂.

**Machinery (`crho_aniso.py`).**
- It uses the same exact rational on-shell two-jets and the same admissible nullspace as r1, with the item-265 jets byte-identical.
- Point data are handled as dual numbers: (background, first-order) pairs of values, first and second derivatives at p.
- Internal checks, all ≤ 4.6e-13:
  - its own R_Π(p) and δR_Π(p) against `scalar_curv_slice`;
  - its own L₁, L₂ against `slice_quantities`;
  - ∇^i∇^j(f h_ij) against Δf.
- It reproduces r1's RES_full range 0.244-0.708 exactly.

**Results (`crho_aniso_out_{5,8,21}.txt`; 18 nonconstant backgrounds plus 6 constant blocks):**

| column set | residual of δR_Π (range over 18) | numerical rank |
|---|---|---|
| {L₁, L₂} (r1) | 0.244 – 0.708 | 2 |
| + EE, BB, EB with constant coefficients | 0.141 – 0.480 | 5 |
| + EE, BB, EB with λ(ρ) to 2nd order (9) | 0.0644 – 0.303 | 10 |
| + EE, BB, EB with λ(ρ, κ) to 2nd order (18) | 0.0190 – 0.212 | 11 – 14 |
| + all 5 tensors, λ(ρ, κ, σ) to 2nd order (52 columns) | **0.0102 – 0.162** | 15 – 16 |

Controls and the other outputs:
- **Positive control** (random member of the 52-column span): ≤ 1.8e-14.
- **Tooth inside the first jet** (random first-jet functional of δh_Π): 0.062-0.398.
- **Joint fit across s ∈ {0, 1/10, ½, 1}** at fixed (seed, iso), with common coefficients and s = 0 rows of target 0: 0.0120-0.163.
- **Constant block.** max|δR_Π| ≤ 2.3e-14. The constant-coefficient columns EE, BB and EB have norms 1.3-35 there, so they do not vanish.
- **Rank.** The 52 columns span only 15-16 dimensions, against the 13-dimensional first-jet space plus some second-jet directions.

**Reading (exploratory).**
- No pointwise orientation-dependent edge density supplies the compensator at the tested backgrounds. The residual is at least 1.0e-2 against a positive control of 1e-14 and constraint residuals of 1e-11.
- The anisotropic l = 2 densities move the fit much closer than isotropic ones (by one to two orders at seeds 8 and 21). They also perturb the constant-block stationarity, which the joint fit has to absorb.
- This is evidence about where the missing ingredient sits: it is **not a pointwise edge density of any orientation dependence at order Λ_UV²**.

**Scope of the exploratory claim.** It covers item 265's class with the two-jet qualifier, pointwise c(ω, N), order Λ_UV², G-geodesic balls at fixed G-volume and the 18 two-jets. The l ≥ 3 statement is an argument, not a script. Not checked by the gatekeeper; not part of this package's claims.

### Literature

Unchanged from r1. No citation enters the payload. The SME leads (Iyer–Wald Noether charge; Frenkel–Hartnoll) remain **not independently verified**. Note that the exploratory R6 covers any Noether-charge-type density that is pointwise in (ω, N) at order Λ², whatever its origin. This is a record-level remark, not a statement about the literature.

### Comparison with the original target

Nothing derives δS_D = 0. The package removes isotropic, pointwise, ρ-conformal configuration-dependent area coefficients as the compensator (payload). The exploratory R6 indicates that orientation-dependent pointwise densities also fail.

## Claim classification

| # | Claim | Class |
|---|---|---|
| C1 | Lemma W and its fixed-volume variation | established (exact, verified) |
| C2 | The 3D conformal identities; R3 formulas as corrected (F4) | established |
| C3 | Admissible δω(p) fill ker ∂Pf | established at the constant block (F6, exact); derived within the class about nonconstant backgrounds (24 backgrounds) |
| C4 | Lemma R | derived within the class |
| C5 | Reduction to δR_Π ∈ span{L₁, L₂} for every F and ψ | established |
| C6 | δR_Π ∉ span (0.24-0.71); the ρ-part ∉ span | derived within the class (numerical, exact two-jets) |
| C7 | No such coefficient (c nowhere zero) with a ρ-conformal prescription supplies the compensator | conditional (item 265 class H1-H8 plus the two-jet qualifier; local expansion; isotropy; order Λ²) |
| C8 | Corrected mechanism: δR_Π, L₁ and L₂ are first-jet functionals of δh_Π; the obstruction is codimension | derived within the class (numerical ≤ 6.2e-14 at 18 backgrounds; analytic via the item-265 identity) — record only |
| C9 | Lemma W_aniso | established (exact sympy, 3 seeds, tooth) — record only |
| C10 | l ≥ 3 harmonics do not enter at ℓ⁴ | conditional argument (not scripted) — record only |
| C11 | Pointwise c(ω, N) at l = 2 with 2-jet coefficients: residual 0.0102-0.162; joint 0.0120-0.163 | EXPLORATORY (derived within the class numerically, not gatekeeper-checked) — record only |
| C12 | The (h4)(i)/(ii) analytic remarks | conjecture-level remarks (not scripted) — record only |
| C13 | Motivation that a matrix subsystem's Λ² term has the form ∫c dA (m1, m2) | conjecture/mechanism (as in r1) |

## Proposed changes

### `chapters/appH-microscopic-proofs.tex` (only file)

- **Anchor** (unchanged; verified exactly once, at PRE L3715): `\paragraph{The interface-deformed cone operator (model classification; not closure).}`
- **Operation.** Insert the payload immediately before the anchor, after item 266's paragraph and its blank line: `pre.replace(anchor, payload + anchor, 1)`.
- **Nothing replaced.** No new label. The only `\ref` is `ass:EE`, defined once at ch06:71. No citation.
- **PRE.** sha1 85ed18dc29cb0a38d499d0f9831d4d2f8344acca, 1,524,996 B (re-hashed).
- **INS.** `payload_r2_crlf.tex`: sha1 a494d01bc01c607dabe2647a47e23e41bfaddf33, 4,256 B, 51 CRLF, 0 bare LF, 0 bare CR, ASCII, no BOM.
- **POST.** sha1 0e31d244d3f6b146b04c536db5eff78a0af3a3f9, 1,529,252 B. The payload occupies L3715-3765 and the anchor moves to L3766. POST was recomputed independently, without the kit (`post_check_r2.py`), and is identical. It must equal `appH-spliced-r2.tex`.
- **Stale passages elsewhere.** None, as in r1.

**r1 → r2 diff (payload source).** Every other line is byte-identical (asserted by the generator).

| r1 source lines | r2 source lines | change | finding |
|---|---|---|---|
| 42-43: "…Hence no coefficient that is a function of / \(\rho\), with balls of any metric…" | 42-43: "…Hence no such coefficient, / with balls of any metric…" | snippet from review-r1 §Corrected snippet, byte-equal (extracted from review-r1.md by the generator) | F3 |
| 44-45: "The two functionals contain the direction and its first derivatives at \(p\) only, whereas \(\delta R_\Pi(p)\) also / contains its second derivatives." | (deleted) | false mechanism sentence removed | F1 |
| — | — | INS d2a985fb… 4,433 B → a494d01b… 4,256 B; POST 8e54463e… 1,529,429 B → 0e31d244… 1,529,252 B | — |

```latex
\paragraph{Configuration-dependent area coefficients and the \(\LUV^2\) defect (derivation within the class; bounded obstruction; not closure).}
The preceding paragraph takes the coefficient \(c\) of \(A_G(\partial D)\) constant. A subsystem regulated by the
matrix algebra need not give a constant coefficient: the \(G\)-volume per matrix state, \((2\pi)^2\rho\), varies
about nonconstant backgrounds, and the paragraph on locality of the \(\LUV^2\) term records the form
\(\int_{\partial D}c\,\mathrm dA_G\) for proper-time limits that enter pointwise. Keep the setting, the balls and the
directions of the preceding two paragraphs, and let \(c\) be a smooth function of the value of \(\omega\) that does
not depend on the normal of \(\partial D\). For geodesic balls of a smooth three-metric and every smooth \(c\),
\[
  \int_{\partial D}c\,\mathrm dA=4\pi\ell^2c(p)
  +\ell^4\Bigl(\frac{2\pi}{3}\,\Delta c-\frac{2\pi}{9}\,c\,R\Bigr)(p)+O(\ell^6)
\]
(Riemann normal coordinates), so that at fixed volume, along a direction for which \(c\) is unchanged to second order
at \(p\),
\[
  \delta\int_{\partial D}c\,\mathrm dA_G\Big|_V
  =-\frac{2\pi}{15}\,\ell^4c(p)\,\delta R_\Pi(p)+\frac{2\pi}{3}\,\ell^4\,(\delta\Delta)c\,(p)+O(\ell^6),
\]
with \(\delta\Delta\) the first-order change of the Laplace--Beltrami operator of the metric induced on \(\Pi\).
If \(c\) changes at \(p\), the term \(4\pi\ell^2\delta c(p)\), of lower order in \(\ell\), is added.

\emph{Order \(\ell^2\).} On the directions of the preceding paragraph the values \(\delta\omega(p)\) fill the
five-dimensional tangent space at \(\omega(p)\) of the level set of \(\operatorname{Pf}\omega\) (checked at the
backgrounds below). The term of order \(\ell^2\) therefore vanishes on all these directions if and only if the
differential of \(c\) at \(\omega(p)\) is proportional to that of \(\rho\). Among coefficients that depend on the
value of \(\omega\) alone, only functions of \(\rho\) pass, as for the proper-time limits of the paragraph on
locality of the \(\LUV^2\) term.

\emph{Order \(\ell^4\).} Let \(c=c_0e^{F(\ln\rho)}\) with \(c_0\neq0\), and let the balls and their volume be taken
in a metric \(e^{2\psi(\ln\rho)}G\), which includes \(G\). With \(V=\mathrm d\ln\rho\), the formulas above and the
scalar curvature \(e^{-2\varphi}(R-4\Delta\varphi-2\lvert\mathrm d\varphi\rvert^2)\) of the three-metric
\(e^{2\varphi}h\) show that the fixed-volume first variation is a nonzero multiple of
\[
  \delta R_\Pi(p)-a\,(\delta\Delta)\ln\rho\,(p)-b\,\delta\bigl(G_\Pi^{ij}\bigr)V_iV_j(p)+O(\ell^2),
\]
with constants \(a\) and \(b\) fixed by the first two derivatives of \(F\) and \(\psi\) at \(\ln\rho(p)\).
Stationarity therefore requires \(\delta R_\Pi(p)\), as a linear function of the direction, to lie in the span of
the other two. At exact rational two-jets of \(\bar\omega\) with \(\mathfrak J=\partial\mathfrak J=0\) at \(p\) and the
slice \(x^2=0\) totally geodesic at \(p\), anisotropic and isotropic, at three gradient scales, on the whole space of
about one hundred directions computed in floating point, the relative distance of \(\delta R_\Pi(p)\) from that span
lies between \(0.24\) and \(0.71\), and the part of \(\delta R_\Pi(p)\) carried by \(\rho\) alone, \(-2\) times the
first-order change of \(-\nabla_n\nabla_n\ln\rho+\tfrac12\Box_G\ln\rho\), is not in the span either. At the
constant block both functionals vanish together with \(\delta R_\Pi(p)\). Hence no such coefficient,
with balls of any metric \(e^{2\psi(\ln\rho)}G\), supplies the term required by the preceding paragraph.

These statements are for the setting of the preceding two paragraphs, coefficients that are local functions of the
value of \(\omega\), the prescriptions stated and the two-jets tested. A coefficient that depends on the normal of
\(\partial D\), a Noether-charge density of the action at \(\partial D\), a change of the covariance of the state and
terms of other orders in \(\LUV\) are not covered. They do not compute a coefficient from the matrix algebra, do not
construct a bounded-region subsystem for nonconstant \(\Theta\), and do not derive Assumption~\ref{ass:EE}.
Problem~B remains open and PROGRAMME CONDITIONAL.
```

**Right margin.** The out-of-repo certificate reports 0 Overfull boxes (max 0.000 pt).

## Verification scripts

All files are in `proposals/270-b-matrix-subsystem-stationarity/`. r1 files are kept unchanged: hashes as in proposal-r1, re-hashed this round, and `payload_src_r1.tex` = abf00174…. Generators run from the repository root; the analysis scripts run from the proposal folder. Every run takes ≤ 10 min.

**New r2 files (sha1):**

| file | sha1 |
|---|---|
| make_payload_r2.py | 62db53566e89fe0c918e08b01fc62741fa094c40 |
| make_payload_r2_out.txt | 970c2dcbe8078decb3aaa07ac0a1a607dd1f32a6 |
| payload_src_r2.tex | 9c119bb4a46893f4e220ce2d3d121dfbbde9f5d1 |
| payload_r2_crlf.tex | a494d01bc01c607dabe2647a47e23e41bfaddf33 |
| appH-spliced-r2.tex | 0e31d244d3f6b146b04c536db5eff78a0af3a3f9 |
| post_check_r2.py | e4b106758a1b4fa39af68ad5e9698dbbda319754 |
| post_check_r2_out.txt | c87fb50c2b1caa65e94fead76bfdcc72ea5a265e |
| cert_r2_out.txt | 0e601591906b760359cd7aca9fe8f75d2680f778 |
| aniso_lemma.py (exploratory) | 941f2a2554e33e81429ac5d29de3bad2c8c8fa33 |
| aniso_lemma_out.txt | d2fd3b5cbabdd192e8cd66dadbd3b8245db9cd2a |
| crho_aniso.py (exploratory) | 874e3b42cf4b7ead93c055478f939246e68f8894 |
| crho_aniso_out_5.txt / _8 / _21 | ba7f23cf… / 763131e3… / 1427a00d… |

**Reproduction pack.**
1. `python proposals/270-b-matrix-subsystem-stationarity/make_payload_r2.py` (from the root). Expected:
   - `PRE 85ed18dc29cb0a38d499d0f9831d4d2f8344acca 1524996 anchor line 3715`
   - `SRC r1 abf00174… 4379 -> r2 9c119bb4a46893f4e220ce2d3d121dfbbde9f5d1 4204 ; snippet bytes 206 byte-equal to review-r1.md: True; lines 42-45 (r1) -> 42-43 (r2); all other lines identical`
   - `CTRL-FIRED snippet-drift`
   - `payload guards: CLEAN` and 23 kit `CTRL-FIRED` lines
   - `CTRL-FIRED html-entity (own guard)`, `CTRL-FIRED backslash-survival`, `CTRL-FIRED backslash-survival (\rho -> CR)`
   - `r1-only wording: ABSENT 3 phrases` and `CTRL-FIRED r1-only wording (r1 payload: 3/3)`
   - `quote-check: CLEAN 7 quotes; RES_full range 0.244 0.708 ; RES_dilaton min 0.0901 ; PC max 8.8e-16` and `CTRL-FIRED quote-check (0.42 injected)`
   - `INS a494d01bc01c607dabe2647a47e23e41bfaddf33 4256 B CRLF 51 bare LF 0 bare CR 0 ASCII True BOM False`
   - `POST 0e31d244d3f6b146b04c536db5eff78a0af3a3f9 1529252 B; anchor now line 3766 ; payload lines 3715 - 3765`
   - `POST independent sha1 0e31d244d3f6b146b04c536db5eff78a0af3a3f9 len 1529252`
2. `python proposals/270-b-matrix-subsystem-stationarity/post_check_r2.py` (from the root; no kit). Expected: payload sha1 a494d01b… equal True; POST 0e31d244… 1529252 equal to appH-spliced-r2.tex: True; anchor line 3766.
3. `python scripts/payload_kit.py cert <scratch-outside-repo> chapters/appH-microscopic-proofs.tex=proposals/270-b-matrix-subsystem-stationarity/appH-spliced-r2.tex --probe "Configuration-dependent area coefficients" --probe "PROGRAMME CONDITIONAL" --probe "Hence no such coefficient"`. Expected:
   - `rc=[0, 0, 0, 0]`
   - 0 undefined citations or references, 0 multiply defined, 0 bibtex warnings
   - `Overfull hbox: total 0, > 2.0pt 0, max 0.000pt`
   - 627 pages
   - probes 1 / 100 / 1
   - diff-check control FIRED
   - `CERT PASS`
   - the scratch trees were removed; appH re-hashed to 85ed18dc… afterwards.
4. r1 analysis scripts (unchanged; still back the payload numbers): `python ball_lemma.py 1 2 7`, `python rank_check.py 5 8 21`, `python crho_span.py 5|8|21`. The expected outputs are as in the proposal-r1 reproduction pack. The "rank(domega(p))" column of `crho_span` is superseded (R4a, F5).
5. Exploratory, record only:
   - `python aniso_lemma.py 1 2 7` → for each seed `r^2 coefficient = 0, r^3 coefficient = 0, r^4 residual = 0`, and `TOOTH … = 1231*pi/1800`.
   - `python crho_aniso.py 5`, `… 8`, `… 21` (about 3 min each). Invariants:
     - `r1{L1,L2}` residuals reproduce 0.244-0.708;
     - `+5T rho,kappa,sigma(50)` residuals lie in 0.0102-0.162 with rank 15-16;
     - `dR in 1jet(dh)` ≤ 6.2e-14 with rk1jet 13 (12 at seed 8, s = 0.50);
     - PC ≤ 1.8e-14 and TOOTH-1jet 0.062-0.398;
     - `JOINT … 5T` RES 0.0120-0.163;
     - CONTROL |dR|max ≤ 2.3e-14, with EE/BB/EB column norms ≥ 1.3;
     - `CHECKS max … ≤ 4.6e-13`;
     - singular values of δω(p) as in `rank_check_out.txt`.
   - Off-default: any other seeds. The expected invariant is residual(52 columns) ≫ PC at every nonconstant background.

## Decisions Taken

- **D1-D3 (r1).** Unchanged: the derivation-first route through configuration-dependent coefficients; the span test over the full admissible space; a payload included.
- **D4 (r1) is withdrawn.** It ranked the anisotropic density first because it "supplies the missing second-derivative content", which is false (F1/F2).
- **D5 (RESEARCHER-DECISION, review-r1). Next avenue: (2), the first-order covariance change of the state.** Avenue (1) is recorded as explored (exploratory negative), and avenue (3) is demoted.
  - **Reasons.**
    - (a) I ran avenue (1) within this round (R6). Every pointwise c(ω, N) has its ℓ⁴ content in the l = 2 family I tested, with 2-jets of the coefficient functions, and its residual stays ≥ 1.0e-2 at all 18 backgrounds and in the joint fits. So (1) at order Λ² is not a plausible positive route. Its non-pointwise extensions are excluded by power counting (h2).
    - (b) For avenue (3): weighted volume constraints reduce to ν(ρ) and give the same span (R5 (h4)(i)). Non-conformal ball shapes survive ℓ² only for isospectral anisotropy. More decisively, they abandon the geodesic balls of the dictionary metric G. ass:EE uses diamonds of the emergent metric, so making (3) consistent requires redefining the emergent metric: a dictionary change, which is STRUCTURAL and not a researcher route. Its positive outcome would not be a derivation within the core.
    - (c) Item 266 already shows the defect has exactly the ξ-term form of eq:first-law, with stress c𝔖/(2π), and that a balancing contribution "requires a change of the covariance". Avenue (2) is therefore the only remaining within-core route whose success would produce the missing step in the form the first law already has, a ζ-weighted ⟨T_nn⟩. That is derivation-grade output for B's missing step, the stationarity condition.
  - **Concrete next package (derivation-first).** In the one-loop Gaussian theory of item 266, about the nonconstant two-jets used here, characterise the first-order covariance changes δΓ at fixed background. Then test whether one of them gives 2π∫ζ δ⟨T_nn⟩ = −(4π/15)ℓ⁴ c δ𝔖_nn(p) on admissible directions. Two candidates:
    - the Gauss-law projection of the matrix state;
    - two-loop cubic/quartic vertices.
    The criterion is equality of linear functionals on the same admissible space. This reuses `crho_span.py` and `crho_aniso.py`, with the target column −2δ𝔖_nn already computed.
  - **Rejected alternatives.**
    - (1) as the next package: its pointwise class is exhausted by R6, as exploratory evidence.
    - (3): structural or ass:EE-incompatible, as above.
    - H4 (background equation at Λ²): kept at rank 2 below, because it is F-gated; what transfers is stated in Remaining open step.
- **D6 (F7, optional) — declined.** "between 0.24 and 0.71" stays. It is scoped in the payload to "the two-jets tested", and review-r1 states that nothing else in the payload should change. Off-default seeds reaching 0.83 are consistent with "at the two-jets tested".
- **D7 (F6, optional) — adopted in the record only (R2).** The payload's "(checked at the backgrounds below)" is accurate and stays.
- **D8 (F5).** Disclosed (R4a). `crho_aniso.py` prints SVD singular values instead of a thresholded rank. `crho_span.py` (r1, hash-pinned) is not edited, so its auditable bytes are preserved.

## Milestone assessment

The payload is the same claim as r1, which the gatekeeper assessed as **M2 (bounded no-go in a new class)**. Hypothesis class: item 265's H1-H8 with the two-jet qualifier; the local expansion; isotropic pointwise coefficients that depend only on the value of ω; order Λ²; ρ-conformal prescriptions; c nowhere zero.

The exploratory R6 would extend the class to orientation-dependent pointwise densities. That is not claimed in this package; if it is pursued, it needs its own round and review. Under the derivation-first rule, the extension is not proposed as a standalone package.

Not M1, M3, M4 or M5. No BREAKTHROUGH.

## Status-label recommendation

**Critical-path set:** A, B, C, D1, E, F, G-derived, N. **Problem B:** OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. **No label change.**

## Author decision needed

None. The (h4)(ii) observation is recorded for completeness: making non-conformal ball prescriptions consistent with ass:EE would require a dictionary change. It is not proposed and is not a default. It keeps spacetime emergent but is a core question, and I am not pursuing it.

## Remaining open step

**To close Problem B's original target.** One still needs three things:
- a first-order contribution to δS_D, derived from the matrix dynamics, that cancels c(4π/15)ℓ⁴δ𝔖_nn(p) for every p and n about nonconstant backgrounds, leaving a stationarity condition equivalent to the linearised (tree or corrected) equation;
- the area-term derivation for the emergent metric, with a specified map g⁽⁰⁾ ↦ g;
- the identification of the functional with ass:EE's S_D (Problem A for nonconstant Θ).

**Where the missing ingredient sits (corrected).**
- The defect δR_Π(p) = −2δ𝔖_nn(p) on shell is a first-jet functional of δh_Π, in a space of dimension about 13.
- Isotropic pointwise densities reach only span{L₁, L₂} (payload).
- Orientation-dependent pointwise densities reach a space of rank 15-16 that still misses it (exploratory R6).
- So the compensator is not a pointwise edge density at order Λ². It has to come from the state, or from a corrected background equation.

**Ranked open avenues, derivation-first:**
1. **Covariance change of the state (next package, D5).** Construct first-order covariance changes of the one-loop Gaussian state about the tested two-jets: the Gauss-law projection of the matrix state, or two-loop vertices. Test 2π∫ζδ⟨T_nn⟩ against −(4π/15)ℓ⁴cδ𝔖_nn as linear functionals on the admissible space. Consumes: the item-266 CHM moment lemma and the target column −2δ𝔖_nn from `crho_span.py`. Gate: none for the test. Identifying it with the matrix subsystem is Problem A.
2. **H4: the background equation at order Λ² (F-gated; SME R5).**
   - What transfers: the target functional is a first-jet functional of δh_Π.
   - So a corrected equation whose Λ² term is first-jet in the metric (Einstein-tensor-like, as in Sakharov-type induced terms) is the right type to absorb it.
   - The test is the same span test, with the corrected-equation column added once F fixes c.
3. **Replica selection at (6,2)** (F-coupled).
4. **Lorentzian sign** (E-gated).

Bottom (only the same no-go is plausible):
- 5. Non-pointwise edge densities (power counting, h2).
- 6. Weighted volume constraints (reduce to ν(ρ); R5 (h4)(i)).
- 7. Volume-law terms Λ³∫c₃(ρ).
- 8. Two-jet extension.

Recorded and not pursued: (h4)(ii) non-conformal ball shapes, which need a dictionary change (structural).

**What transfers to Problem A (upstream gate).** Unchanged from r1: by Lemma R, any isotropic regulator of a future nonconstant-Θ Jordan cut must depend on the background only through ρ. From R6 (exploratory): an orientation-dependent regulator, for example from matrix-basis cells, also cannot by itself supply the compensator at Λ².

## Special instructions for the gatekeeper

- **Payload.** Verify that lines 42-43 of `payload_src_r2.tex` are byte-equal to the review-r1 snippet. The generator extracts the snippet from review-r1.md and asserts this, with a drift control. Also verify that every other line equals r1. INS and POST are new: a494d01b… 4,256 B and 0e31d244… 1,529,252 B. Re-run `cert`.
- **Do not let the text assert:**
  - anything about orientation-dependent densities, Noether-charge densities or state terms beyond "not covered";
  - any mechanism sentence (none remains in the payload);
  - that the matrix-subsystem functional has been constructed.
- **Record-level claims to re-check, if desired:**
  - C8 (first-jet membership; this independently agrees with your `jetdep.py`);
  - C9 (`aniso_lemma.py`; try other seeds);
  - C11 (`crho_aniso.py`; exploratory, not part of the claims; off-default seeds welcome).
  - The l ≥ 3 argument (C10) is not scripted.
- **Decision D5.** I chose avenue (2) over your leaning toward (1) or (3), on the evidence of R6 and on the structural character of (3)(ii). Please assess whether the reasons are adequate.
- **Scan.** Digest + targeted reads. 3(c) is not triggered.
