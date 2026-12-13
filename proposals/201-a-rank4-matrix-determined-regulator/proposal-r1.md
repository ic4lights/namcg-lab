# Proposal 201-a-rank4-matrix-determined-regulator, round 1

Folder slug: kept the dispatched prefix and slug `201-a-rank4-matrix-determined-regulator` (no refinement needed; the slug names the sub-route exactly).

## Result

Within the recorded rank-4 corpus, **a matrix-determined regulated trace does not derive the selection datum** (input (a): the identification of the physical one-particle space with the positive spectral subspace of the recorded flow). The package establishes three things and then shows the route does not close:

1. **Generation theorem (T1).** The lifted family multipliers are the characters of `C^× ≅ R_{>0}×S^1` pulled back under the multiplicative coordinate `r=(1+q)/q`; being the full character set they separate the points of `C^×` and therefore generate the **full multiplication von Neumann algebra** of the multiplicity space `K = L^2(C, d^2q)`.
2. **Invariance criterion (T2).** Consequently a regulated trace `a ↦ Tr(Λa)` is invariant under the family conjugation by these multipliers **iff** its transported kernel `Y*ΛY` commutes with every multiplication, i.e. is an `H`-coupled multiplication (`B(H)⊗M_{L^∞}(K)`); breaking the family invariance requires a kernel genuinely **mixing** the two tensor factors, which no recorded operator supplies (the recorded operators act on the `H` factor alone — item 191).
3. **Classification + non-selection (T3/T4).** The multiplication operators of `K` singled out by the recorded data are the functions of the flow generator `L_P` from the spectral theorem. The **odd powers `L_P^{2k+1}` (k≥1) are trace class and odd under the adjoint involution**, so they are matrix-determined, trace-class, involution-breaking multiplication operators — the class is non-empty. **But they do not select a candidate:** their positivity on `{L_P>0}=K_>` is the *definition* of `h_fl`, not a derivation of it; they commute with the family (select no complex structure); their candidate masses are exactly symmetric (`m_> = -m_<` for every odd integrable `f`); and the pushforward of `d^2q` under `L_P` is **exactly symmetric** under `s↦-s` (T5), so the involution-breaking content of any function of `L_P` is the *odd part of the chosen function*, which the matrix theory does not single out.

The selection datum (input (a), appH L1374) **remains OPEN and undrived**. This is a bounded negative (fork (b)) with the conditional classification (fork (c)) that any *selecting* regulator can only be imported; the park-trigger nuance is recorded under "Decisions Taken" and "Special instructions for the gatekeeper".

## Target and status

- **Problem:** Problem A (rank-4), chain-4 HEAD edge `A.map.rank4-stabilizer-symmetry-derivation`. Selection datum / input (a) at appH L1374 ("so `j_P` is selected only by requiring a symmetry of the action that fixes the background"); residual datum at appH L1762 (identification of the physical one-particle space with the positive spectral subspace of the recorded flow).
- **Exact current status (verbatim, appH L16–17):** "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL." — **unchanged** by this package; the payload carries zero status tokens.
- **Original target:** derive the selection datum / input (a) from the matrix theory (no imported symmetry, no imported regulator).
- **Dependencies:** item 191 (tensor-factor separation), item 192 (regulated-trace negative + constraint (iii): the regulator must be matrix-determined, not imported), items 193/194/198 (lifted family, candidate-set reduction, all-orders invariance), item 199 (no functional of the recorded multiplicity-space data prefers one candidate; J-exchange analysis), item 200 (three named J-breaking candidates each fail; the selecting ingredient is localized outside the recorded corpus; the matrix-determined regulated trace named as the one remaining derivation-grade route).
- **Classification:** PROGRAMME-CONDITIONAL (unchanged). This package is a **bounded negative** on the matrix-determined-regulator sub-route; it does not close, conditionally close, or scope-close anything.

## Source reading

**Digest + targeted reads.** `scratch/digest.md` consulted for navigation; per the standing caveat `make_digest --check` is vacuous on this permanently-dirty tree, so every anchor-critical passage was re-verified live against the working tree. The PRE pin was re-verified byte-exact: `chapters/appH-microscopic-proofs.tex` sha1 `f6061222735fe7d132a8da515e4924ce91df325f`, 1,205,320 B, 6,115 CRLF, 0 bare LF, no BOM (matches the dispatch). Targeted reads (full ranges): appH L13–20 (Problem A ledger label + status), L1352–1380 (symmetry class, flow, `h_fl`/`K_>`, input (a) L1374, family L1374), L1480–1535 (two readings of the input list, the one-particle reading, the factorwise calculus), L1619–1635 (item-192 regulated-trace paragraph), L1640–1667 (lifted family L1649–1653, candidate spaces L1658–1667, `L_P` matrix data L1662), L1757–1776 (items 199, 200, the Missing-step anchor). `chapters/ch17-agenda.tex` L373–452 (Problem A/E criterion). `reports/graph/frontier.yaml` (chain-4 head edge, post124 block, no_gos_summary). `reports/ledger.md` ## 200. `reports/sme-scout-20261212-0052.md`. The item-192 proposal + review and the item-200 proposal + review (full). A grep of the digest and of `chapters/` for regulated-trace / heat-kernel / trace-anomaly / regulator material **outside** appH found no rank-4 multiplicity-space regulator record: `ch08-heat-kernel.tex` is the emergent-spacetime (Lichnerowicz) heat kernel; appH L2178 and L4708 are different conditional settings (replica cone coefficient, Θ-built heat kernel on the Poisson-limit leaf), neither bearing on the rank-4 fluctuation-space regulated trace. No unreadable files. Protocol 3(c) does not fire (the payload changes no definition, assumption, scope statement or status passage). I do **not** claim a full scan.

## Research and reasoning

### Setup (consumed, not re-derived)

Keep the recorded rank-4 background, the realization on `H = L^2(R^2, d^2ζ)`, the transport `Y : H⊗K → HS(H)` with `K = L^2(C, d^2q)`, `q = ζ'/(ζ-ζ')`, the half-space `K_> = {Re q > -1/2}`, the one-particle space `h_fl = Y(H⊗K_>)`, the flow `Ad h_P^{it}` with kernel multiplier `(|1+q|/|q|)^{2it} = e^{itL_P}` and generator `L_P = 2 ln(|1+q|/|q|)` (appH L1662: "matrix data"), the family `Y(1⊗V)Y*`, the adjoint involution `J : e ↦ conj(e(-1-·))` on `K` (appH L1760), and the regulated trace `a ↦ Tr(Λa)` (item 192, appH L1621). The two candidate one-particle spaces are `h_fl` and `h_{-L_P}` (appH L1759); `J` exchanges them (appH L1761). The residual datum is the identification of `h_fl` with the physical one-particle space (appH L1762).

### T1 — the family multipliers generate the full multiplication algebra

The lifted family (appH L1649–1653) is `φ(q) = (|1+q|/|q|)^{iα} e^{in arg((1+q)/q)}`, `α∈R, n∈Z`. Writing `r = (1+q)/q`, `φ = |r|^{iα}e^{in arg r}` — the characters of `C^× ≅ R_{>0}×S^1`. Each satisfies the family condition `φ(q) = conj(φ(-1-q))` (verified: under `q↦-1-q`, `|1+q|/|q| ↦ |q|/|1+q|` and `arg((1+q)/q) ↦ -arg((1+q)/q)`, so `φ(-1-q) = conj(φ(q))`; numeric deviation `1.0e-14`, check `H.family.lifted-character-conforms`). The characters of a locally compact abelian group separate its points and generate `L^∞` (Fourier completeness); the map `q↦r` is invertible off the null set `{0,-1}` (`q = 1/(r-1)`, check `H.family.separation`), so the lifted multipliers generate the full Borel σ-algebra of `C` mod null sets, hence the **full multiplication von Neumann algebra** `M_{L^∞}(K)`. (The multiplier `e^{is Im q}` is also family-conforming — check `H.family.e^{isImq}-conforms` — but is not needed; the lifted characters alone suffice.) *Classification: established (theorem).*

### T2 — the family-invariance criterion

A family member `U_V = Y(1⊗V)Y*` with `V = M_φ` a lifted multiplier acts on the kernel by `Λ ↦ (1⊗V)*Λ(1⊗V)` (cyclicity, item 192 C1). Invariance for all lifted multipliers `⇔ [Y*ΛY, 1⊗M_φ] = 0` for all `φ ⇔ Y*ΛY` commutes with `1⊗M_{L^∞}(K)` (by T1) `⇔ Y*ΛY ∈ (1⊗M_{L^∞}(K))' = B(H)⊗M_{L^∞}(K)` (tensor-product commutant; `M_{L^∞}` maximal abelian so its commutant is itself). Thus a regulated trace is family-invariant **iff** its kernel is an `H`-coupled multiplication; breaking the family requires a **mixed** kernel, which the recorded operators (all `H`-side, item 191) do not supply. Numeric tooth `T5`: a mixed (swap) kernel on `C^2` does not commute with a family multiplication (`||[V,swap]|| = 0.78 > 0`), while a diagonal (multiplication) kernel does (`0`). *Classification: established (theorem); the recorded-corpus exhaustiveness is bounded to the recorded operators.*

### T3 — the matrix-determined multiplication operators and the odd powers

The multiplication operators of `K` singled out by the recorded data are the functions `f(L_P)` from the spectral theorem (`L_P` is the recorded matrix-determined generator). Integrability (`w ∈ L^1(C, d^2q)` ⇔ `M_w` trace class): at infinity `L_P = 2 ln|1+1/q| ~ 2Re(1/q) = O(|q|^{-1})`, so `|L_P| ~ |q|^{-1}` and `∫|L_P| d^2q` diverges logarithmically (`L_P ∉ L^1`; annulus test: `∫|L_P|` over `[10,20]` = 80.0, over `[20,40]` = 160.0, growing), while `|L_P|^3 ~ |q|^{-3}` and `∫|L_P|^3 d^2q` converges (`L_P^3 ∈ L^1`; `[10,20]` = 1.07, `[20,40]` = 0.53, decaying). The log singularities at `q=0` (`L_P→+∞`) and `q=-1` (`L_P→-∞`) are integrable. Hence the **odd powers `L_P^{2k+1}`, k≥1, are trace class**, and they are **odd** under `J` (`L_P∘σ = -L_P`, `σ(q)=-1-q`; numeric `max|L_P^3(σq)+L_P^3(q)| = 4.3e-12`), so `J M_{L_P^{2k+1}} J = M_{-L_P^{2k+1}} ≠ M_{L_P^{2k+1}}`: they break the involution exchange as multiplication operators. The flow multipliers `e^{itL_P}` (`|w|=1`), the resolvents `(L_P-z)^{-1} → -1/z ≠ 0` at infinity, and the projection `M_{1_{K_>}}` (trace = area of the half-plane = ∞) are **not** trace class. *Classification: established (derivation + numeric verification).*

### T4 — the odd powers do not select a candidate

Four independent reasons, each verified:

1. **Definitional positivity.** `L_P^{2k+1} > 0` on `{L_P>0} = K_>`, but `K_> = {Re q > -1/2}` is *by definition* the positive set of the recorded generator and `h_fl = Y(H⊗K_>)` is *defined* from it (appH L1367, L1661). The positivity of the odd powers on `K_>` reflects this definition; it does not derive that `h_fl` is the *physical* one-particle space.
2. **Family-invariance.** The odd powers are multiplications, hence commute with the family (T2); they select no complex structure (item 192's selection is a family breaking).
3. **Symmetric candidate masses.** For every odd integrable `f`, the σ-substitution (`σ` preserves `d^2q`, `{L_P>0}↔{L_P<0}`, `f(L_P∘σ) = -f`) gives `m_> = ∫_{L_P>0}f(L_P)d^2q = -∫_{L_P<0}f(L_P)d^2q = -m_<` (numeric: `m_> = 12.67, m_< = -12.67`; tooth `T3`: an even `f` gives `m_> = m_<`, zero preference; tooth `T2`: a σ-non-invariant measure mutation breaks the antisymmetry, `m_> = 30.1, m_< = -7.3`). So no strict preference for one candidate arises; the total mass vanishes.
4. **Spectral symmetry (T5).** The pushforward `ν = (L_P)_* d^2q` is exactly symmetric: `ν(-B) = ν(B)`, because `L_P∘σ = -L_P` and `σ` preserves Lebesgue. Equivalently (Apollonius), the level set `{L_P ≥ s}` is the disk of center `1/(λ^2-1)`, radius `λ/(λ^2-1)`, `λ=e^{s/2}`, area `πe^s/(e^s-1)^2`, and the reflected level `{L_P ≤ -s}` has the **same** area (symbolic completion of the square, residual 0; numeric at `λ = 1.3, 1.7, 2.5, 4.0`, rel. err ≤ 7e-5; `ν([s,∞)) = ν((-∞,-s])` at `s = 0.4, 0.9, 1.6, 3.0`, rel. 0). Hence the involution-breaking content of any `f(L_P)` is `2∫_0^∞ f_odd dν` — entirely the **odd (imported) part** of `f`; the matrix theory's own spectral data carries no involution preference.

### T6 — the level-set / threshold route

The spectral projections `E(B) = M_{1_B∘L_P}` are trace class iff `ν(B) < ∞`. The canonical `B = (0,∞)` gives `ν = ∞` (infinite trace). A finite `B` requires a threshold; the level sets `{L_P ≥ s}` are Apollonius disks with `{L_P ≤ -s}` of equal area (T5), so **no threshold projection prefers one candidate without an imported threshold** — and importing `s>0` is circular (the support `{L_P≥s} ⊂ K_>` *is* the candidate preference). *Classification: established.*

### Fork determination (recorded before writing the package)

The dispatch's success criterion (fork (a)) is "a matrix-determined regulator **whose regulated trace positively selects the datum** → input (a) as a derivation". The sources support **fork (b)/(c)**, not (a):

- A matrix-determined involution-breaking trace-class regulator **does exist** (the odd powers `L_P^{2k+1}`) — so the class is non-empty and the negative is *not* a restatement of item 192 (which excluded only the three recorded structures: conjugation, `P_{K_>}`, `e`).
- But **no matrix-determined regulated trace derives input (a)**: the odd powers carry the preference as a definitional/imported choice (T4), are family-invariant, and have symmetric masses. Fork (a) fails.
- Hence **fork (b)**: no *selecting* matrix-determined regulated trace is constructible within the recorded corpus. And **fork (c)**: any regulator that actually selects can only be supplied as imported data (a density with a canonically-chosen odd part, a spectral threshold, a finite-rank projection, or a vector state) — item 192's conclusion, now with a structural proof (T1/T2) of why every multiplication regulator is family-invariant and T5 of why the involution-breaking is imported.

**Park-trigger nuance (flagged, not decided here).** The frontier's park trigger is stated as "if this package does not exhibit a matrix-determined regulator". This package *does* exhibit a matrix-determined involution-breaking trace-class regulator (the odd powers), but it does **not** exhibit a *derivation-grade* one (one whose regulated trace selects the datum). The literal trigger condition is therefore not met, while the derivation-grade goal (fork (a)) is not met. Whether this counts as "exhibiting a matrix-determined regulator" for the park trigger is a frontier judgment; my recommendation (under "Decisions Taken") is that the sub-route be treated as exhausted within the recorded corpus and the frontier consider parking, but this package does not force it.

### Comparison with the original target

The original target (derive input (a) from the matrix theory) is **not** achieved. The package localizes the obstruction precisely: the family-invariant kernels cannot break the family (T1/T2), and the involution-breaking operators of the multiplicity space carry the preference as an imported choice (T4/T5). This narrows, but does not close, the head edge: the selection datum remains OPEN.

### No-go hypotheses and ranked relaxations (author directive 2026-11-20)

The obstruction depends on: **H1** the recorded corpus (the recorded matrix data: `L_P`, the family, the involution, the planar measure, the `H`-side operators); **H2** the regulator being a multiplication operator (function of `L_P`) or a mixed kernel; **H3** selection requiring a *derived* (not imported) involution-breaking preference; **H4** the functional calculus of `L_P` being a free choice (no canonical odd integrable `f` singled out by the recorded data). Relaxations that could remove the obstruction, ranked derivation-first:

1. **`A.map.rank4-symmetry-class-fullness`** (the frontier's stated park routing): proving the stated symmetry class *is* the full symmetry group of the action would be a positive derivation-grade result on the head edge's dependency chain. *This is the recommended next target if the frontier parks.*
2. **Other field content / fermions / gauge choice / edge modes** (relax H1/H2): a sector beyond the recorded rank-4 bosonic matrix model could supply a new `K`-side structure. Not explored here; would require a new background/sector record.
3. **Interacting action / loop terms / higher-degree symbols** (relax H3): item 200 recorded the interacting action as a model input, and item 198 recorded all-orders invariance of the lifted family; a genuinely new dynamical ingredient is needed, which is a model input rather than a derivation from the recorded kinetic term.
4. **Other presentations of the regulator** (relax H2): a non-multiplication kernel, a vector state, or a finite-rank projection — but item 192 recorded that every such finite construction is imported, and T2 shows a mixed kernel is the only family-breaking option, which is not recorded.
5. **Literature mechanisms:** the latest SME scout (`reports/sme-scout-20261212-0052.md`) found **no** published instrument supplying a matrix-determined regulator; route 2 feeds the fullness edge, route 3 (GMA) is template-only and blocked by the recorded KMS obstruction (appH L1141–1142). Nothing to import.

Avenues whose only plausible outcome is the same no-go in a further named class are **not** proposed as the next package (author directive): within the recorded corpus, avenues 4 and the literal "more functions of `L_P`" are closed by T2/T5.

## Claim classification

| Claim | Class |
|---|---|
| T1: lifted multipliers = `C^×` characters; generate full `M_{L^∞}(K)` | **established** (theorem) |
| T2: family-invariance ⇔ `H`-coupled multiplication kernel; breaking needs a mixed kernel | **established** (theorem); exhaustiveness bounded to recorded operators |
| T3: odd powers `L_P^{2k+1}` (k≥1) trace class, `J`-breaking; flow/resolvent/`P_{K_>}` not trace class | **established** (derivation + numeric) |
| T4: odd powers do not select (definitional positivity, family-invariance, symmetric masses) | **established** (derivation + numeric) |
| T5: `ν = (L_P)_*d^2q` exactly `s`-symmetric; Apollonius level-set areas equal | **established** (theorem + numeric) |
| T6: no threshold projection prefers a candidate without an imported threshold | **established** |
| Fork (b)/(c): no matrix-determined regulated trace derives input (a) within the recorded corpus | **conditional** on H1–H4 (bounded to the recorded corpus) |
| "Any selecting regulator must be imported" | **conditional** (item 192 conclusion + T1/T2/T5) |
| Park routing to `symmetry-class-fullness` | **conjecture / frontier judgment** (not derived here) |

## Proposed changes

One insert-only paragraph, before the unique two-line Missing-step anchor. **No existing equation, status line, label or citation is changed; no passage is removed or replaced.**

- **File:** `chapters/appH-microscopic-proofs.tex`.
- **Anchor (quoted, occurs exactly once at PRE L1776):**
  ```
  \paragraph{Missing step.}
  An error-controlled identification of the algebraic inclusion generated
  ```
  The two-line form is the unique anchor; the single-line heading `\paragraph{Missing step.}` occurs 9 times in PRE (L1776, 1811, 2589 [inline text follows], 2622, 3902, 5223, 5444, 5592, 5787) and is **never** the anchor. The payload is inserted immediately before this anchor, i.e. immediately after the item-200 paragraph (which ends at PRE L1775), so the payload's "the paragraph on the regulated trace" correctly refers to item 192 (appH L1619) and the preceding paragraph is item 200.
- **Payload:** `payload_src_r1.tex` (LF source, 11 lines); CRLF insertion `INS` = 4,882 B. Full text in `payload_src_r1.tex`; it is reproduced here for the gatekeeper:

```latex
\paragraph{The matrix-determined multiplicity operators are invariant under the family conjugation by the lifted multipliers, and the odd powers of the flow generator break the involution exchange without selecting a candidate one-particle space.}
Keep the background with its signs \(w_k\), the realization on \(\mathcal H=L^2(\mathbb R^2,\mathrm d^2\zeta)\), the unitary \(\mathcal Y\), the multiplicity space \(\mathfrak K=L^2(\mathbb C,\mathrm d^2\mathsf q)\) with \(\mathsf q=\zeta'/(\zeta-\zeta')\), the half-space \(\mathfrak K_>=\{\operatorname{Re}\mathsf q>-\tfrac12\}\) and the one-particle space \(\mathfrak h_{\mathrm{fl}}=\mathcal Y(\mathcal H\otimes\mathfrak K_>)\), the flow \(\operatorname{Ad}h_{\mathrm P}^{\mathrm it}\) with kernel multiplier \((|1+\mathsf q|/|\mathsf q|)^{2\mathrm it}=\mathrm e^{\mathrm it\mathsf L_{\mathrm P}}\) and generator \(\mathsf L_{\mathrm P}=2\ln(|1+\mathsf q|/|\mathsf q|)\), the family \(\mathcal Y(1\otimes\mathsf V)\mathcal Y^*\), the adjoint involution \(\mathsf e\mapsto\bar{\mathsf e}(-1-\cdot)\), and the regulated trace \(\mathsf a\mapsto\operatorname{Tr}(\Lambda\mathsf a)\) of the paragraph on the regulated trace.
The lifted family multipliers are the characters of \(\mathbb C^\times\cong\mathbb R_{>0}\times S^1\) pulled back under the multiplicative coordinate \(\mathsf r=(1+\mathsf q)/\mathsf q\); they separate the points of \(\mathbb C^\times\) and therefore generate the full multiplication von Neumann algebra of \(\mathfrak K\).
A regulated trace is invariant under the family conjugation by these multipliers if and only if its transported kernel commutes with every multiplication, that is, is an \(\mathcal H\)-coupled multiplication; breaking this invariance requires a kernel mixing the two tensor factors, which no recorded operator supplies, the recorded operators acting on the \(\mathcal H\) factor alone.
The multiplication operators of \(\mathfrak K\) singled out by the recorded data are the functions of \(\mathsf L_{\mathrm P}\) supplied by the spectral theorem; the odd powers \(\mathsf L_{\mathrm P}^{2k+1}\) with \(k\ge1\) are trace class, because \(|\mathsf L_{\mathrm P}|\sim2\operatorname{Re}(1/\mathsf q)\) decays like \(|\mathsf q|^{-1}\) at infinity while the cube is integrable, and they are odd under the involution, so they break the exchange as multiplication operators.
They do not select a candidate.
Their positivity on \(\{\mathsf L_{\mathrm P}>0\}=\mathfrak K_>\) is the definition of \(\mathfrak h_{\mathrm{fl}}\), not a derivation of it; being multiplications they are invariant under the lifted-multiplier conjugation and hence select no complex structure; and for every odd integrable \(f\) the mass carried on \(\{\mathsf L_{\mathrm P}>0\}\) is the negative of the mass carried on \(\{\mathsf L_{\mathrm P}<0\}\), so no strict preference for one candidate arises; the pushforward of \(\mathrm d^2\mathsf q\) under \(\mathsf L_{\mathrm P}\) is exactly symmetric under \(\mathrm s\mapsto-\mathrm s\), so the involution-breaking content of any function of \(\mathsf L_{\mathrm P}\) is the odd part of the chosen function, which the matrix theory does not single out.
The flow multipliers, the resolvents and the projection onto \(\mathfrak K_>\) are not trace class; the level sets \(\{\mathsf L_{\mathrm P}\ge\mathrm s\}\) are Apollonius disks whose reflections \(\{\mathsf L_{\mathrm P}\le-\mathrm s\}\) have equal area, so no threshold projection prefers one candidate without an imported threshold.
A matrix-determined regulated trace on the rank-4 fluctuation space therefore does not derive the selection within the recorded corpus: the multiplication kernels are invariant under the lifted multipliers and select no member, and the involution-breaking operators of the multiplicity space carry the preference as an imported choice rather than deriving it.
These are an exact generation theorem for the family multipliers as the full multiplication algebra, an exact classification of the matrix-determined \(\mathfrak K\)-factor operators with their trace-class and involution behaviour, and exact symbolic and finite-grid verification of the oddness, the Apollonius symmetry, the mass symmetry and the family condition.
They do not derive the selection datum or the input \(\mathsf j_{\mathrm P}\), prove that no selecting ingredient exists beyond the recorded corpus, prove that the stated symmetry class is the full symmetry group of the action, resolve the reading of a background fixed when the flow shifts \(X_0\), treat an interacting action, symbols of higher degree or the full family beyond multiplication subgroups, identify \(-\mathrm iK_0\) or \(\mathrm d\Gamma_{\mathrm F}(k)\) with \(H_D\) of Definition~\ref{def:rhoD} or with \(U_{\mathrm{ent}}\) of Definition~\ref{def:Uent}, derive the dictionary assumption, and close nothing in Problem~A.
```

- **Hygiene (verified on the CRLF payload bytes):** zero `Status:`, zero `CRITICAL PATH`, zero `PROGRAMME CONDITIONAL`, zero `\label`, zero `\cite`; the only `\ref`s are to `def:rhoD` and `def:Uent`, each defined exactly once (`chapters/ch06-entanglement-equilibrium.tex` L133 / L293, re-verified); pure ASCII; CRLF; no BOM; one scoped status sentence (the closer) closing the block; no fixed critical-problem list; no process language. The closer probe `and close nothing in Problem~A.` goes 20 → 21.
- **Stale passages elsewhere:** none created. The payload refines (does not contradict) item 200's localization (appH L1772, which names the matrix-determined regulated trace as an outside-corpus ingredient); the Missing step (appH L1776+) and input (a) (appH L1374) are untouched.

## Verification scripts

All in `proposals/201-a-rank4-matrix-determined-regulator/`. Symbolic output is a check, not a proof; the reasoning is in "Research and reasoning".

- **`verify201_r1.py`** (+ `verify201_r1_output.txt`): 35 PASS / 0 FAIL / `VERIFY PASS`. Establishes A (oddness, symbolic + 2-D grid), B (Apollonius completion of the square, equal areas, numeric areas at `λ=1.3,1.7,2.5,4.0`), C (spectral symmetry `ν([s,∞))=ν((-∞,-s])` and the closed form `πe^s/(e^s-1)^2` at `s=0.4,0.9,1.6,3.0`), D (`J M_w J = M_{conj(w∘σ)}`, cube `J`-breaking), E (odd `f`: `m_< = -m_>`; even `f`: equal masses; σ-non-invariant measure mutation breaks the antisymmetry), F (`L_P∉L^1` log tail, `L_P^3∈L^1`, flow/resolvent not integrable, half-plane infinite area), G (cube symmetric masses, anti-cube opposite), H (family condition for `e^{is Im q}` and the lifted character, violator `e^{is Re q}` fires, separation `q=1/(r-1)`, mixed kernel non-commuting). **Teeth:** T1 (family violator, deviation 1.50), T2 (measure mutation, antisymmetry broken), T3 (even regulator, zero preference), T4 (anti-cube, sign reversed), T5 (mixed kernel, `||[V,swap]||=0.78`). **Off-default coverage:** all grids/parameters avoid the default (`λ≠2`, `s≠1`, `R≠default`, random seed 201, 6000-point grid).
- **`make201_r1.py`** (+ `splice-r1.txt`, `appH-spliced-r1.tex`): PRE pin fail-closed; kit `selftest` PASS (23 positive controls); 11 content pins each with a removal mutation; closer- and conclusion-presence controls; escape-survival guard + control; negative pins; kit payload guards + `check_payload` (all kit positive controls fire); status-token and label controls; anchor-uniqueness, wrong-anchor (9-occurrence heading), blank-line-join, idempotence controls; insert-only proved by slicing (`POST - payload == PRE` byte-exact).
- **`test_pins_r1.py`** (+ `test_pins_r1_output.txt`): 11 content pins, each count=1, `ALL PINS MATCH`.
- **`cert201_r1.py`** (+ `cert201_r1_output.txt`): out-of-repo compile certificate. `pdflatex;bibtex;pdflatex;pdflatex` rc=[0,0,0,0]; 0 undefined citations/references, 0 multiply-defined; **Overfull \hbox total 0, >2pt 0, max 0.000pt**; **537 pages**; 5 unique probes each count=1; shared closer count=21 (20→21); `git diff --check` rc=0 with the trailing-space control FIRED; scratch removed. `CERT PASS`.
- **`baseline_check_output.txt`:** out-of-repo compile of the un-spliced PRE: 537 pages, 0 overfull >2pt, 0 undefined; delta POST-baseline = 0 pages (the payload was absorbed by reflow).

**Reproduction pack.** From the repository root:
```
python -X utf8 proposals/201-a-rank4-matrix-determined-regulator/test_pins_r1.py      # expect: ALL PINS MATCH
python proposals/201-a-rank4-matrix-determined-regulator/verify201_r1.py               # expect: PASS=35 FAIL=0 / VERIFY PASS
python -X utf8 proposals/201-a-rank4-matrix-determined-regulator/make201_r1.py         # expect: SELFTEST PASS; all CTRL fire; POST sha1 1ef012cd... 1210202 B
python -X utf8 proposals/201-a-rank4-matrix-determined-regulator/cert201_r1.py         # expect: CERT PASS; 537 pages; 0 overfull >2pt; closer 21
```
Invariant outputs: `verify` → `PASS=35 FAIL=0`; `make` → `POST sha1 1ef012cd604c93d2ace131e1ed60128f3cc11e93  1210202 B`, `SELFTEST PASS (23 positive controls fired)`; `cert` → `CERT PASS`, `Output written: 537 pages`, `Overfull hbox: total 0, > 2.0pt 0`, closer probe `21`.

## Decisions Taken

1. **Fork determination: (b)/(c), not (a).** Reason: a matrix-determined involution-breaking trace-class regulator exists (the odd powers `L_P^{2k+1}`), but its regulated trace does not positively select the datum (definitional positivity, family-invariance, symmetric masses, symmetric spectral data). Rejected alternative: forcing fork (a) by calling the odd powers a selection — rejected because the preference they encode is the definition of `h_fl`, not a derivation, and the masses are symmetric. This favours an honest bounded negative over an overclaim.
2. **Report the odd powers prominently as a real finding.** The class of matrix-determined `J`-breaking trace-class multiplication operators is non-empty; this is genuinely new (item 192 excluded only three recorded structures) and is the closest thing to a positive construction. It is reported honestly with the four reasons it does not select, so the gatekeeper can adjudicate. Rejected alternative: burying the odd-powers existence to make the negative cleaner — rejected (rule 6: evidence over elegance).
3. **Park-trigger nuance flagged, not decided.** The literal trigger ("does not exhibit a matrix-determined regulator") is not met (a regulator IS exhibited), but the derivation-grade goal is not met. I recommend the frontier treat the sub-route as exhausted within the recorded corpus and consider parking to `symmetry-class-fullness`, but I do not decide the park (it is a frontier record, never a label change). Rejected alternative: asserting the park trigger fires — rejected (the literal condition is not met; overclaiming).
4. **Phrasing "the multiplicative coordinate"** (not "Möbius") to match item 200 (appH L1771) and keep the payload pure ASCII (the payload guards reject non-ASCII; the manuscript never uses "Möbius"). Routine wording choice.
5. **Payload scope bounded to the recorded corpus.** The conclusion is stated as "does not derive the selection *within the recorded corpus*", not "no matrix-determined regulator exists" — the latter would be an unbounded claim about all possible matrix structures. Rejected alternative: an unbounded non-existence claim — rejected (not supported).

## Milestone assessment

**Routine.** No MILESTONE.md trigger fires:
- **M1** (derives an important remaining step): not fired — input (a), the Missing step and all critical-path targets remain open; the package derives a generation theorem, a classification and a non-selection determination, which are component-level content on the chain-4 head edge, below the milestone bar (consistent with the items 191/194/195/198/199/200 adjudications on this edge).
- **M2** (new no-go ruling out a class of routes the manuscript keeps open): below the bar — the negative is bounded to the recorded corpus and to the multiplication/threshold constructions; it explicitly does not prove that no selecting ingredient exists beyond the corpus, and the fullness edge and other relaxations stay open.
- **M3/M4/M5:** none. **BREAKTHROUGH:** none — the odd-powers existence is a real finding but does not derive a critical-path step or close a missing link. **LABEL-CHANGE-PROPOSED / AUTHOR-DECISION:** none.

## Status-label recommendation

The current critical-path list is re-derived from the problem-ledger appendix (appH L15–20) and Chapter 17 (ch17-agenda L373–452): at the full-GR / matrix-derived scope Chapter 17 requires A, B, C, D1, E, F, G-derived and N. **Problem A: Status OPEN, Priority CRITICAL PATH for the matrix-derived label, Completion PROGRAMME CONDITIONAL — unchanged.** No label is affected by this package; the payload carries zero status tokens and makes no label edit. (No recommendation to change any label.)

## Author decision needed

None. The fork determination, the park-trigger handling and the payload scope are within the researcher's remit (they change no status/priority/completion label, no Chapter 17 scope, no critical-path set, no core assumption). The park routing itself is a frontier record, not an author decision.

## Remaining open step

To close the original target (derive input (a) from the matrix theory), one would still need, within or beyond the recorded corpus:
- a **derivation-grade** selecting ingredient: a regulated trace whose regulator is determined by the matrix theory *and* whose regulated trace positively selects `h_fl` (not merely carries an imported preference). Within the recorded corpus this is blocked by T1/T2 (family-invariance of every multiplication) and T4/T5 (the involution-breaking is imported).
- equivalently, a proof that the stated symmetry class **is** the full symmetry group of the action (the `symmetry-class-fullness` edge), or a genuinely new dynamical/sector ingredient (interacting action, fermions, edge modes) supplied as a derivation rather than a model input.
- the dictionary assumption (`ass:dictionary`) remains an ASSUMPTION; `H_D`/`U_ent` identification remains open; the background-fixed-when-the-flow-shifts-`X_0` reading remains open.

## Special instructions for the gatekeeper

1. **Scope limits — what must NOT be asserted.** The payload asserts only: (i) the family multipliers generate the full multiplication algebra (T1); (ii) family-invariance ⇔ `H`-coupled multiplication kernel, breaking needs a mixed kernel (T2); (iii) the odd powers are trace class and `J`-breaking (T3); (iv) they do not select (T4); (v) the spectral pushforward is `s`-symmetric (T5). It does **not** assert that no matrix-determined regulator exists (the odd powers exist), that no selecting ingredient exists beyond the corpus, that the symmetry class is the full symmetry group, or anything about the interacting action, higher-degree symbols, or the full non-multiplication family. Re-check that no sentence overstates these.
2. **The odd-powers finding is the load-bearing new content.** Please re-derive T3 (trace class of `L_P^{2k+1}`: the `|q|^{-1}` tail of `L_P`, the `|q|^{-3}` tail of the cube, the log singularities at `0`/`-1`) and T4 (the four non-selection reasons, especially the symmetric-mass identity `m_< = -m_>`, which rests on `σ` preserving `d^2q` and `L_P∘σ = -L_P`). The verify script's `E`/`G` blocks and the Apollonius `B`/`C` blocks are the mechanical support; re-run them off-default.
3. **Do not over-read the negative as closing the head edge.** The head edge remains OPEN; the matrix-determined-regulator sub-route is bounded, not closed, and the fullness edge and other relaxations stay open. The park routing is a frontier judgment, not a result of this package.
4. **Re-check the insert-only splice and the anchor.** The two-line anchor is unique at PRE L1776; the heading-only string occurs 9 times. The payload lands at POST L1776–1787, immediately after the item-200 paragraph. Confirm `POST - payload == PRE` byte-exact and that no stale passage is created (item 200's localization at appH L1772 is refined, not contradicted).
5. **Page count (verified, delta 0).** The cert reports 537 pages for the POST; `baseline_check_output.txt` re-measured the un-spliced PRE at 537 pages (0 overfull >2pt), so the payload was absorbed by reflow with **no page added** (PDF bytes 3,864,746 -> 3,871,429). This differs from the item-200 +2 move because the reflow cascades differently on the post-item-200 page structure; both are benign (informational, not a failure).
6. **The KMS obstruction is not relitigated;** no GMA is instantiated; `ass:dictionary` stays assumed; no regulator is imported; the a.e.-class reading of "lifted" is preserved (the payload touches the lifted family only through its recorded character formula).

## Splice plan and pins

| Item | Value |
|---|---|
| PRE `chapters/appH-microscopic-proofs.tex` | sha1 `f6061222735fe7d132a8da515e4924ce91df325f`, 1,205,320 B, 6,115 CRLF |
| SRC `payload_src_r1.tex` (LF, UTF-8, no BOM) | sha1 `181162ae8a5cf4d85c8037aa23f74f6c6bf6412d`, 4,868 B, 11 lines |
| INS (CRLF payload) | sha1 `d956d5925d48bd554bf5d4c867e3b2bdfebd895e`, 4,882 B, CRLF 12 |
| POST | sha1 `1ef012cd604c93d2ace131e1ed60128f3cc11e93`, 1,210,202 B (= PRE + 4,882) |
| Anchor | two-line `\paragraph{Missing step.}` + "An error-controlled identification of the algebraic inclusion generated"; PRE L1776 → POST L1788; payload at POST L1776–1787 |
| Expected page count | 537 (baseline 537 measured by `baseline_check_output.txt`; cert confirms POST = 537, delta 0, 0 overfull >2pt) |
| Closer probe | `and close nothing in Problem~A.` 20 → 21 |

The integrator must re-verify anchors against the current tree (another chain may have moved the anchor) and run `scripts/build_check.py` after integration. No secondary replacement is needed.