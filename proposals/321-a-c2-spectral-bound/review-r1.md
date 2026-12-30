VERDICT: REJECT | MILESTONE: none | FLAGS: none | PROGRESS: first | OPEN: 2/6

## Verdict

The derivation layer is **sound and independently verified by me** — E1 proven symbolically for general parameters, and the full chain E1+E2+E3 closed against the item-228 trace form to 3.4e-14 with my own builder — but the package's compact-support construction does not implement the profile it names, so its central negative record A1 is false, N3(compact)/N4 are void, and the pack's positive control for that construction is dead. The SME consultation **strengthens** the package's one verified record (A2) and **closes** the scout's R1 route as a literature import; it does not touch any blocking or major finding, so the verdict is unchanged.

## Source reading

**Digest + targeted reads.** No full scan performed and none claimed. `make_digest.py --check` prints `DIGEST CURRENT`, but per the standing caveat I re-pinned from live bytes: `chapters/appH-microscopic-proofs.tex` sha256 `ca2732c748b4580af5df33ccd8143958d9c2dbd923dd78c1994b98da58f97aa4`, 1,804,399 B, CRLF 10,795, bare LF 0, no BOM — **matches the recorded pin**. `chapters/` clean; dirty state is `reports/` and `proposals/` only. Proposal hash verified: `e2efcd53…26392b`, 31,061 B, ASCII-clean, no BOM. SME consult hash verified: `ccdc19bf6bb2115714abd53ca9f150554dccbe84bb74228330adbdc91e275e58`, 26,728 B.

Read in full: `proposal-r1.md` (553 L); `verify_321.py`, `explore_321.py`, `investigate_321.py`; `sme-consult-r1.md` (345 L); `proposals/318-a-smooth-boundary-cut-growth/r2_limit_318.py` and `review-r2.md`; `MILESTONE.md` L1-80.

Targeted reads: appH L1-30 (`sec:status-A`), L3140-3171, L3508-3555; ch17 L385-392, L689-695; `reports/ledger.md` (item headers 227-231; item-229 avenue list at L9888); `reports/graph/frontier.yaml` (POST-330 block; new-edge minting record); `reports/sme-scout-20261229-1113.md` (R1 context). Literature: `arxiv.org/abs/2609.10840`, `ar5iv.labs.arxiv.org/html/2609.10840` (my fetch covered characters 0-100,000 of 196,973; the SME's covered the full body). No file was unreadable.

Protocol 3(a) literal full scan remains **UNDISCHARGED** (carried since ordinal 222/gk310, now through 231). This package changes no definition, assumption, scope statement or status passage, so 3(c) is not triggered. The structural issue (a literal ~620k-token scan is not achievable in one review context) stands as an open author question; I note it and do not solve it.

## Claim under review

**Problem A, the infrared dictionary (Assumption `ass:dictionary`).** Status re-derived from live bytes, verbatim:

- `chapters/appH-microscopic-proofs.tex` L16-17: `Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label.` / `Completion: PROGRAMME CONDITIONAL.`
- `chapters/ch17-agenda.tex` L388: `\emph{OPEN; CRITICAL PATH for the matrix-derived label.}`
- Gating relation, ch17 L691-693: `A derivation of B or F that still invokes Assumption~\ref{ass:dictionary} is DERIVED only after Problem~A is.`

*Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL.* — unchanged. The proposal changes no label anywhere (it ships no LaTeX); appH `Status: OPEN` census is 11, as recorded at item 229.

Target edge `A.omega-eps-C2-spectral-bound-or-nonconvergence`: confirmed in `reports/graph/frontier.yaml` as minted at the POST-330 pass from the undischarged **second** `requires_symbols` clause of `A.omega-eps-smooth-boundary-cut` and the success criterion of `A.omega-eps-growth-control-conjugation-structure`. The scout's R1 is the 2609.10840 route; the scout records abstract-level verification only and that "its hypothesis class must be checked" — which is what this package does.

## Checks performed

**Reproduction pack — all three commands re-run from the repository root.**

- `python -I scripts/payload_kit.py selftest` → `SELFTEST PASS (23 positive controls fired; splice/replace/bib invariants hold)`.
- `verify_321.py` → `ALL CHECKS PASS`. E1 worst 6.38e-16 over eight off-default `(n,m,i,k)` including odd `n=17,25`, `m=2,9`, extreme pairs `(1,n-1)`, `(2,39)`, `(4,20)`. E2 worst rel 8.87e-13 over four `(n,m,c)` × four mode pairs. E3 exact at n=16/32/64 and in the continuum. **PC-1, PC-2, PC-3 fire `True`. PC-4 fires at b=0.10 and b=0.20 — but its "compact" arm is void (B1).**
- `explore_321.py`, `investigate_321.py` → every quoted number reproduces exactly (Q2 tanh `7.335448e-05, 1.085905e-04, 1.097486e-04, 1.009657e-04`; Q2 compact `5.130351e-01 … 8.508396e-01`; Q3 `1.024455e-04 / 1.028729e-04 / 1.030974e-04`; Q1 bands and top blocks; smoothness rel diffs `0.314/0.303/0.269`). **One invariant is wrong in the proposal, not the script:** the band-section `C_2=` values are 2× the true `C_2` (M4).
- Off-default coverage run **myself**, not taken from the pack (item-117 lesson).

**Independent re-derivation (my own code, importing nothing from 316/317/318/321).**

*(A) Setup grounded from first principles.* Rebuilt the tridiagonal(2,−1) Laplacian; `v_k(y)=√(2/(n+1))sin(kθ(y+1))`, `θ=π/(n+1)`, is its eigenvector with `λ_k=4sin²(kθ/2)`: `max‖Dv_k−λ_kv_k‖ = 4.47e-15` over `n∈{7,16,17,25,32,64}`, `k∈{1,2,n/2,n−1}`. Grounds E3's lattice sine form.

*(B) E1 proven symbolically.* With `A=θ(y+1)`, `s=mθ`, `u_t=A+s/2`, `p=i−k`, `q=i+k`: sympy gives `simplify(trigsimp(expand_trig(LHS−RHS))) = 0`, `trigsimp(LHS−RHS) = 0`, `expand_trig(simplify(LHS−RHS)) = 0` for **general positive symbols** `i,k,m,y,θ`. The MINUS between the two sine terms is forced; antisymmetry under `i↔k` confirmed by hand. **E1 is an established identity.**

*(C) E2 proven by hand and by an independent builder.* From `T[y,y±m]=w[y]=−½(χ_y−χ_{y±m})`, `Ξ=[T,diag χ]`: `Ξ[y,y+m]=+½g[y]`, `Ξ[y+m,y]=−½g[y]`, `g=(χ_y−χ_{y+m})²`. Numerically: antisymmetry **exactly 0.0**; support offsets **exactly `{±m}`**; `Ξ[y,y+m]−½g ≤ 2.78e-17` at `n=16,17,24,32`. Then `Ξ_ik = ½Σ_y g[y]·Wron_ik(y)`, and substituting E1 with the `y`-independent factors pulled out gives exactly the stated E2. **E2 is an established identity.**

*(D) The full chain closed.* `C_2 = ½Σ_{i<k} W(λ_i/λ_k)|Ξ_ik|²` with `Ξ_ik` from E2 and `W` from E3 — no trace form, no pack — against my independent trace form `½[Tr Ξ² − Tr(Δ^{1/2}ΞΔ^{−1/2}Ξ)]`:

```
n=16 m=3 sharp  rel=3.71e-15      n=25 m=4 tanh   rel=1.94e-14
n=17 m=2 sharp  rel=7.14e-15      n=32 m=6 tanh   rel=2.08e-14
n=24 m=5 tanh   rel=1.21e-15      n=40 m=7 tanh   rel=3.43e-14
```

Ties E1+E2+E3 to the item-228 closed form in one chain at off-default sizes including odd `n`. I also re-derived the closed-form↔spectral equivalence by hand and confirmed it numerically.

*(E) Mechanism N2, independently.* My `G(q)` at `n=128, m=13`: tanh gives `|G| = 1.58, 2.9e-2, 7.5e-1, 2.1e-1, 2.0e-4, 9.8e-5, 4.7e-5, 1.1e-6, 6.1e-6, 4.4e-4` at `q=1,2,3,5,10,20,40,64,100,127`; `W(λ_1/λ_k) = 0.50, 2.25, 4.16, 8.08, 27.4, 55.7, 80.1` at `k=2,4,6,10,30,64,127`. Sharp/compact top blocks are `i=1` with `k=5…30` (large `W`); tanh top blocks are adjacent low modes `(1,2),(1,4),(2,5),(3,6)` (`W≈0.5–4`). **For the sharp and tanh arms the band mechanism is confirmed.**

*(F) Cross-package consistency.* The tanh exponents initially looked inconsistent with the integrated manuscript. They are not: refitting on 318's own `seq7=(16,24,32,48,64,96,128)` reproduces 318 r2's `−0.240, −0.011, +0.134` **exactly**, matching appH L3158's `(−0.24, −0.01, +0.13)`. Full consistency — but the proposal never states this and quotes a different range (M6).

*(G) Literature — verified, now corroborated by the SME's full-body read.* arXiv:2609.10840 = *"Probabilistic representation and limit theorems for particle numbers of quasi-free states"*, F. Coudreuse, S. Rademacher, O. Tse, math-ph (cross-listed math.PR), v1 9 Sep 2026. Def. 2.1: `Ψ_ν=exp(A_ν)Ω`, `A_ν=Σ_p ν_p[a*_(p,+)a*_(p,−) − a_(p,+)a_(p,−)]`. Thm. 2.4, hypothesis `ν∈ℓ²(Λ)`: `ℙ(N_Λ∈E)=ℙ(2G_Λ∈E)`, `G_Λ=Σ_p G_p` independent, `G_p∼Geo(sech²ν_p)`, `ℙ(G_p=k)=sech²(ν_p)tanh^{2k}(ν_p)`; `E[N_Λ]=2μ_Λ`, `μ_Λ=Σ_p sinh²(ν_p)`. Scope **restricted**: Footnote 1's general Bogoliubov form `A_μ=Σ_{σ,η}μ_{σ,η}(a*_σa*_η−a_σa_η)`; Rem. 2.2(ii) "only the modes (p,+) and (p,−) couple". NAMCG's `Ξ=[T,χ]` couples sites `y` and `y±m`. **A2 VERIFIED.** No BibTeX entry exists or changes; `citecheck.py` inapplicable (recorded as such, not as "checked").

**Not independently verified (rule 6).** The SME's two declared gaps: the "standard" attribution for the two-mode Bogoliubov mean-number shape `|β|²=sinh²(r)`, `cosh(2r)=(ω₁²+ω₂²)/(2ω₁ω₂)` (algebra verified numerically, no source fetched); and the real canonical form of antisymmetric matrices (standard linear algebra, no source fetched). Also not fetched: the bodies of as-cited refs [11], [17], [33], [36] and of 1903.00365 / 2312.01736 / 2511.12748 (record-level, used solely to exclude them as companion results). My own ar5iv fetch stopped at character 100,000; the SME's covered the full body for the sections it lists.

## Findings

All r1 findings **stand unchanged**. The SME answers affect **m8 only**, by strengthening it (two added residues) — no finding is withdrawn, downgraded or overturned. B1, B2, M1-M6, m7, m9-m13 are untouched, because they concern the compact-profile construction and its downstream claims, which no literature answer reaches.

### BLOCKING

**B1 — `compact_chi` and `smooth_step_c1_chi` never set χ = 0 to the right of the collar.**
*Location:* `explore_321.py` L66-77 and L79-89.
*Finding:* both do `chi = np.ones(n)`, overwrite only `chi[inside]` for `y0 ≤ y ≤ y1`, and return. There is **no `chi[y > y1] = 0`**. The constructed object is a **pulse `1 → 0 → 1`**, not the compact-support **step `1 → 0`** named in the docstring, in the proposal (L135-142) and in review-r2(318) avenue 1 / ledger L9888 verbatim ("χ exactly 1 away from the boundary and exactly 0 beyond a thin collar").
*Reason (measured):* `compact_chi(n,0.25)[-1] = 1.0` for `n=64,128,256`. The printed `n=64, c=0.25` profile is `1.00`×27, the collar, then `1.00`×23. Consequently `g` contains a block of 9 sites (`y=72…80` at `n=128, m=13`) with `g>0.9` reaching **exactly 1.000** — a full unit jump, because `χ_y≈0` while `χ_{y+13}=1`. The "compact" family's growth is driven by a sharp jump, i.e. by precisely the Fourier-tail effect the proposal declares is **not** the mechanism (L271-273).
*Required action:* add `chi[y > y1] = 0.0` to both builders, re-run all three scripts, re-derive every compact number and claims N3(compact), N4 and the compact rows of the growth table, Q1 and PC-4. I have deliberately **not** computed the corrected profile's `C_2` — that is the researcher's experiment, not a gatekeeper correction.

**B2 — the pack's positive control for the profile is dead.**
*Location:* `explore_321.py` L105-118, check (0).
*Finding:* `out_right = chi[int(np.ceil(y1)):]`, asserted `out_right.min() == 0.0`. That slice has 24 entries of which **exactly 1 is 0** (site `y=y1`, where `S(0)=0`) and **23 are 1**. A control with teeth — `chi[-1] == 0` — **fails**. This is why B1 passed the pack, violating the item-117 requirement that every control genuinely fire; a dead control is blocking.
*Required action:* replace with `assert chi[-1] == 0.0 and chi[int(np.ceil(y1))+1:].max() == 0.0`, keeping the tanh non-compactness control.

### MAJOR

**M1 — A1 (the avenue-1 falsification) is false as stated.** *Location:* proposal L300-312; claim table row A1. The package asserts avenue 1's premise is "**false**" and records it "so that no later package re-walks avenue 1". It never tested the compact-support step profile; it tested a pulse (B1). The premise is therefore **not falsified**, and the record would wrongly close the relaxation the gatekeeper ranked **most promising** for the infrared derivation (318 review-r2 rank 1; ledger L9888). *Action:* withdraw A1, or re-establish it on a corrected construction. Until then avenue 1 is **OPEN**, not dead.

**M2 — N3(compact) and N4 are void.** *Location:* proposal L219-229, L244-245, L268-273; rows N3, N4. Both rest on the B1 profiles; N4 compares a broken C^inf pulse against a broken C^1 pulse (`smooth_step_c1_chi` has the identical bug), so the ~30% difference is real arithmetic but not a smoothness-class statement about the named profiles. *Mitigating check I ran:* the 400-point table is **not** the cause — my independent 20,000-point table gives `max|Δχ| = 1.32e-05`, `C_2` rel diff `3.2e-05…4.0e-05`. Note also the direction: C^inf gives the **larger** `C_2` (0.573 vs 0.419 at n=128), so "raising smoothness" *increased* growth — unmentioned, and needing explanation once the profiles are correct. *Action:* recompute after B1; carry neither forward as it stands.

**M3 — the growth-table fit range is misstated, and one headline exponent is a degenerate-point artifact.** *Location:* proposal L212, L306-307; row N3. L212 says "a log-log fit over n = 32..256"; `explore_321.py` L134 fits over `seq=(16,24,32,48,64,96,128,192,256)`, i.e. **n = 16..256**. On the stated range: sharp `+0.408`, compact `+0.441/+0.266/+0.442`, tanh `+0.147` — not the quoted `+0.445/+0.992/+0.318/+0.495/+0.023`. Separately, compact `c=0.10`'s `+0.992` is driven by the `n=16` point, where `δ_s = 1.6` spans a **single site** (`y=8`), so the profile there is the sharp cut with one half-valued site and `C_2 = 1.7e-2` against a sharp `2.9e-1`; excluding it gives `+0.441`. **The top of the quoted "+0.3 to +1.0" range is an artifact.** *Action:* state the true range or refit on the stated range; drop or justify the `n=16` point for `c=0.10`.

**M4 — every `C_2` in the band-decomposition section is 2× the true value.** *Location:* proposal L250-266; reproduction-pack invariant L408-410. `band_fracs` returns `tot = Σ_{i<k}W|Ξ_ik|²` but `C_2 = ½Σ_{i<k}W|Ξ_ik|²`. Ratio **exactly 2.000000** at two independent settings; the script contradicts itself (Q1 tanh `2.1718e-04` vs Q2 `1.085905e-04`). Corrections: sharp `1.5874→0.7937`, compact `1.1461→0.5731`, tanh `2.17e-4→1.086e-4`; at n=256 sharp `2.03→1.013`, compact `1.38→0.692`, tanh `2.20e-4→1.097e-4`. Band **fractions** (the content of N2) are unaffected. *Action:* halve the quoted values or fix `band_fracs` to return `0.5*tot`; fix the pack invariant.

**M5 — R is classified "established" but half of it is not established.** *Location:* proposal L5-11, L194-204; row R. The exact algebraic rearrangement **is** established and I verified it. The dichotomy "reduces, **exactly**, to whether `G` decays exponentially or polynomially" and "the single analytic property that **decides** convergence" are not: no bound is proven either way, and U is exactly the missing half. Two cautions from my computation: (i) for low-r bands (`i=1`) the amplitude is `sin((k−1)mθ/2)G(k+1) − sin((k+1)mθ/2)G(k−1)`, not `|G|` alone; (ii) the slogan has not been tested against a *correct* smooth compact example (B1 destroyed that test). *Action:* split the row — exact reduction (**established**) + decay-of-`G` criterion (**guiding heuristic, untested; this is U's content**) — and soften L5-11, L194-204.

**M6 — "alpha within +0.1 of zero" is unscoped and contradicts the manuscript on the manuscript's own range.** *Location:* proposal L228-229. Holds on the `n=16..256` fit. On the range the integrated text uses (`n≤128`, 318's `seq7`) the family gives `−0.240, −0.011, +0.134` — only `b=0.1` is within 0.1. appH L3158 scopes correctly ("over \(n\le128\) at \(b=0.1\)"); the proposal drops the scope, and "Stale passages elsewhere: none identified" (L364-365) omits that a reader will see two exponent sets for one family. *Action:* scope to `b=0.1`, state the fit range, record the reconciliation with L3158.

### MINOR

**m7 — "convergent" overstates N1.** Over `n=64..512` at `b=0.1`: `7.335e-5, 1.086e-4, 1.097e-4, 1.010e-4` — non-monotone, ±7% about the continuum `1.03e-4`; over `n=16..256` the scatter is a factor 6.3 (`3.8e-5` to `2.4e-4`), `n=16` the outlier high. Special-instructions (c),(d) hedge correctly; the Result bullet does not. *Correction:* "bounded at ~1e-4 over the computed range and consistent with the continuum value 1.03e-4; the sequence is not monotone".

**m8 — A2' carries an unstated factor and identification. STRENGTHENED by the SME (not overturned).** *Location:* proposal L296-298; row A2'. `W(r)=4sinh²(t/2)` at `r=e^{−2t}`; the paper's mean is `E[N_Λ]=2Σ_p sinh²(ν_p)` (verified by both me and the SME). So `W = 2×` the per-pair mean `= 4×` the per-mode mean under `ν_p ↔ t/2`. The SME confirms my computation and adds two residues I had not listed: (ii) the half-rapidity identification `ν_p ↔ t/2` is **posited, not derived**; (iii) the matrix-element factor `|Ξ_ik|²` multiplying `W` in `C_2` has **no counterpart** in the paper's one-parameter-per-pair structure. The SME's verdict on my Question 3 parenthetical: the phrase "per-mode mean-number weight for a two-mode squeeze of ratio `r`" — which appeared in **my** SME request, not in the proposal — is off by factors 4 per mode / 2 per pair. I correct that on the record here. The SME's finding: A2' is a form match, "a coincidence of conventions", unless NAMCG derives the correspondence. *Action:* keep the mechanism-level classification; state the factor and identification explicitly, or soften to "the same squared-hyperbolic-sine functional form in the log-eigenvalue ratio"; never present `W` as a per-mode mean-number weight without the factor-4 residue.

**m9 — the pack's E2 test bypasses the built matrix.** `xi_numeric` reconstructs `Ξ` from `g` and discards `b["Xi"]`. I verified independently that the reconstruction is faithful (antisymmetry exactly 0, support exactly `{±m}`, `Ξ[y,y+m]=+½g` to 2.8e-17), so the conclusion stands, but the test is weaker than advertised. *Correction:* assert against `b["Xi"]` as well.

**m10 — "C^inf" is up to a 400-point table.** `_BUMP_N=400` trapezoid CDF plus `np.interp` linear interpolation; my 20,000-point reproduction gives `max|Δχ|=1.3e-5`. *Correction:* "C^inf up to a 400-point table, accurate to ~1e-5 in χ".

**m11 — the proposed payload anchor is internally contradictory.** L356-362 calls L3147-3165 "the item-229 smooth-profile paragraph" (correct) but then says "immediately before the Missing step at L3516" (incorrect — L3167-3514 intervene, beginning with the unrelated `\paragraph{Overall sign of the tree-level transfer of the quartic term…}` at L3167). Resolve before drafting; the natural insertion is immediately after L3165.

**m12 — a paraphrase is presented in quotation marks.** L303 quotes review-r2(318) as "keeps the physical-width scaling associated with alpha near 0"; the source reads "keeps the physical-width scaling **the data** associates with **α≈0**" (318 review-r2 L121; ledger L9888). The reading is accurate; use the verbatim wording.

**m13 — separation clamping at b=0.05, small n.** `m_of = max(1, round(bn))` gives `m=1` at `n=16,24` for `b=0.05`, so the first two points of that family are not a fixed-physical-separation family. 318 review-r2 F5 flagged the analogous d=2 case. Worth a scope note.

## SME consultation (round 1)

Consultation discharged: `sme-consult-r1.md`, `SME: CONSULT COMPLETE | QUESTIONS: 3 | VERIFIED: 7 | UNVERIFIED: 2`. The SME read the full ar5iv body (165,489 characters, beyond my 100,000 window), plus arXiv API author queries and the abstract of arXiv:2410.13576; fetch artifacts kept in `scratch/sme321/`. Its answers are evidence I weighed, not a verdict; the decision below is mine.

**Answer 1 — the hypothesis class of arXiv:2609.10840 is NOT basis-invariant. Disposition: A2 resubmitted AS STATED; the weakening is rejected.**

The SME's grounds are stronger than mine and close the concern that prompted the question. Def. 2.1 ties the state to a site-diagonal pairing relative to the bare Fock vacuum `Ω`; Thm. 2.4 and its proof (Sec. 4: site-wise commuting decomposition, `Ψ_ν = ⊗_p exp(ν_p A_loc)Ω_p`, Prop. 4.1 su(1,1) disentanglement, Lemma 4.3 independence) are statements about the **site-number observable** `N_Λ = Σ_p N_p` in that same basis; Rem. 2.2(ii)'s "locally interacting" is a basis-dependent correlation pattern that a non-local canonical transformation destroys. Decisively, the paper's states are squeezed vacua relative to the bare vacuum, whereas `ω_ε` is reference-dressed by `Δ_Π`, and `C_2`'s trace form is invariant under a simultaneous orthogonal change of basis — so the `Δ_Π`-dressing is **covariant data with no counterpart in the paper's class**, and no basis change can produce a match. The block-diagonalization of `Ξ` exists algebraically but is delivered by a dense eigenbasis transformation and changes the observable.

*For round 2:* adopt A2 as stated. **Do not** adopt "does not apply in the given site basis" — it mislocates the obstruction and invites a future package to try another basis. The optional sharpening (the threefold mismatch: state class / observable / hypothesis structure) is **recommended, not required**; I favour it because it is more precise and forecloses that misreading, but the wording is the researcher's. The SME's honest refinement (a fragment of the geometric machinery *is* basis-invariant for the law of `N=dΓ(1)` for vacuum-squeezed states) should be noted as recorded, since `ω_ε` is not vacuum-squeezed and the fragment still does not apply.

**Answer 2 — no CLT or any result covers one-body or general non-site-diagonal Bogoliubov generators. Disposition: R1 closed as a literature import; routed to the frontier record, not to this package.**

Thm. 2.8 is a Lindeberg/Lyapunov CLT over the site-wise geometric variables of Thm. 2.4, with condition `(B_ν)` a pair of bounds on the site-weight function; the independence it consumes is exactly Lemma 4.3's site-wise independence. Footnote 1's general `μ` form is a remark no theorem uses. No companion paper by Coudreuse, Rademacher or Tse covers either class. The SME also supplies a premise-fixing structural note: a genuinely one-body number-preserving generator satisfies `exp(dΓ(θ))Ω = Ω`, so a "CLT for one-body generators" would be vacuous (`N=0` a.s.); `ω_ε` has `C_2 ≠ 0` so it does carry a pairing component relative to its reference, but that component is neither site-diagonal nor undressed.

*For round 2:* no change to this package's claims. **Orchestrator action** (planning record, carries no status label, not a gatekeeper correction — the 318 M7 pattern): record R1 as closed as a literature import, and record the SME's flagged revival route — a **NAMCG-internal derivation of an effective site-paired representation of `ω_ε`'s mean-number data** — as a research question with no source. That is a direction question for pathfinder/frontier, explicitly not for this package.

**Answer 3 — `W(r)=4sinh²(t/2)` is elementary and exact; the paper's factor 2 is conventional spin doubling; `W` is not a published mean-number weight. Disposition: m8 stands, strengthened; A2' keeps its classification.**

The SME independently verified the identity (`W = e^t − 2 + e^{−t} = 2(cosh t − 1) = 4sinh²(t/2)`, numeric spot-checks to 12 digits) and traced the paper's factor 2 structurally rather than as free convention: Lemma 4.2 gives `Ψ_ν = sech(ν)Σ_n tanh^n(ν)|n,n>`, so on the support `n_+ = n_- = n` and `N_p = 2n`, whence `E[N_p] = 2E[G_p] = 2sinh²(ν_p)`. The closest standard form the SME found is `W/4 = (w_i−w_k)²/(4w_iw_k)` with `w=√λ`, the mean-number-created shape of a two-mode Bogoliubov/quench problem — but the SME marks the "standard" attribution **not independently verified**. It also notes the paper's own `ν_p^a = (1/4)ln(|p|²/(|p|²+16πa))` has the same `(1/4)`log-ratio shape but is a **derived** physical quantity, whereas A2's ratio is a regulator-eigenvalue ratio with the identification posited: "suggestive, not probative".

*For round 2:* A2' keeps the "conjecture / mechanism-level corroboration only, not a derivation" classification. m8's correction is mandatory, now with the SME's three explicit residues (factor 2 per pair / 4 per mode; posited half-rapidity identification; the `|Ξ_ik|²` amplitude with no counterpart). The SME's own "not independently verified" items are recorded as such and are **not** a basis for approving anything.

**Net effect:** the consultation raises the quality of the package's two bounded negatives and closes R1, but changes no blocking or major finding. The verdict is unchanged.

## Scope of what is established

**DERIVED (established identities; verified by me independently).**
1. **E1** — lattice Wronskian factorization, proven symbolically for general `i,k,m,y,θ` (sympy residual 0), antisymmetric under `i↔k`.
2. **E2** — `Ξ_ik` factors through the single discrete sine transform `G` of `g=(χ_y−χ_{y+m})²`, sum over `y=0…n−m−1`.
3. **E3** — `W(r)=(1−√r)²/√r = (√λ_i−√λ_k)²/√(λ_iλ_k)`; lattice sine form (grounded by my eigenvector check to 4.5e-15); continuum `(k−i)²/(ki)` exact.
4. The **exact algebraic reduction** of `C_2` to `G`: the E1+E2+E3 chain reproduces the item-228 trace form to ≤3.4e-14 at six off-default `(n,m)` including odd `n`. This is the derivation-grade input U consumes.
5. **A2 (record, verified by me and by the SME at full-body level):** the hypothesis class of arXiv:2609.10840 does not match `ω_ε` — state class, observable and hypothesis structure all differ, and the mismatch is not a basis artifact. Bounded: it rules out *this* literature import, not the subject.

**CONDITIONAL / NUMERICAL (valid arms only).** N1 for the tanh family (bounded ~1e-4 over `n=64..512`, consistent with the continuum `1.03e-4`, non-monotone, no bound); the sharp-family growth `α≈+0.43…+0.49`; the band mechanism **for the sharp vs tanh arms only**; the Richardson transfer of the closed form (sound as a check of the transfer, though run on the B1 profile); the smoothness-class arithmetic (void as a statement).

**VOID.** N3(compact), N4, the compact rows of the growth table, the Q1/Q2 compact numbers, PC-4.

**FALSE.** A1. **Avenue 1 is not closed.**

**NOT ESTABLISHED.** The decay-of-`G` convergence criterion (M5); the spectral-distribution / fitted-exponent link; the rigorous uniform bound **U**; the `K→∞` limit of the continuum value; `b_2≠0`; orders beyond first in ε.

**OPEN, target unchanged.** "A `C_2` that converges, or grows sub-polynomially, under refinement" for the smooth cut — or a derivation that it does not. Problem A is PROGRAMME-CONDITIONAL here and stays OPEN. Spacetime and the metric are untouched; every statement is a lattice-regulator statement.

**Relaxations that could still favour the infrared / full-GR derivation, ranked.** Avenue 1 is **re-opened** by B1/M1, not closed.
1. **Compact-support profile at fixed physical width** — rank 1 and now unblocked; never actually tested. Removes the global-ramp deficit by construction; needs no new closed-form work, since the item-228 form transfers to any real antisymmetric `Ξ=[T,χ]`.
2. **The rigorous bound U on `G`** — the critical-path content; R is the input it consumes. Under the derivation-first dispatch priority this outranks everything else.
3. **Resolve which regions the dictionary consumes** (appH L3516 Missing step) — gating, decisive in one direction.
4. **The observable clause** (relative entropy, covariance, or `U_ent[I(A:B)]`).
5. **Cancellation at O(ε³) or beyond** — the item-228 C3 control's 0.528% deviation is a concrete handle.
6. **A different regulator Δ_Π** — the only route that could turn the spectral observation into a theorem either way; highest cost.
7. **NAMCG-internal effective paired representation of `ω_ε`** — newly flagged by the SME as the only revival route for R1; a research question with no source. Route to frontier/pathfinder, not to this package.
8. **Extending the no-go class** — deprioritized; correctly so.

## Recommended disposition

**Do not integrate. Request evidence and revision.**

**Integration-readiness (re-stated and confirmed).** On the question put to me — (i) integration-ready now as a PROGRAMME-CONDITIONAL sub-result, or (ii) close U first — my answer remains **neither as framed**, and the SME consultation does not change it.

- The derivation layer is verified and genuinely derivation-grade: it is the input U consumes, and under the derivation-first dispatch priority it outranks the bounded negatives.
- But it is bundled with a false negative (M1) and a blocking construction error (B1/B2). CLAUDE.md requires separation when bundling obscures verification, and bundling demonstrably did: the dead control B2 let B1 through, and a false A1 would have closed the rank-1 relaxation for the infrared derivation.
- **Confirmed:** a payload carrying **ONLY** the verified factorization (E1-E3 plus the exact reduction), with R's dichotomy demoted per M5, is acceptable to me as a PROGRAMME-CONDITIONAL sub-result in round 2 — precedent item 229 integrated CONDITIONAL claims with the open step named — provided it is separated from the numerical/record layer and carries **no compact-profile number and no A1**.
- **One adjustment from the consultation:** A2 is now verified *and* strengthened, but it belongs in the ledger/frontier record, not in the manuscript payload, unless the author wants it cited — citing arXiv:2609.10840 would require a new BibTeX entry and a `citecheck.py` run, with `MISMATCH`/`NOT-FOUND` blocking. If a citation is wanted, ship it as its own item, not inside the factorization payload.

## Milestone assessment

Assessed fresh against `MILESTONE.md`, independently of the proposal's own "Routine" note (which I agree with), and re-checked against the SME answers:

1. *Derives an important remaining step* — **no.** U is named and unattempted; the factorization is an input, not the step.
2. *New no-go ruling out a class of routes the manuscript keeps open* — **no.** A2 is a bounded negative against a scout-suggested external route, not a class the manuscript keeps open, and the SME's closing of R1 is a literature verdict rather than a derived no-go; A1, the other negative, is false. Trigger 2 also requires a gatekeeper-**accepted** item, and this is a REJECT.
3. *An already merged or accepted claim is wrong* — **no, checked specifically because trigger 3 stops the loop immediately.** The B1 bug is confined to `proposals/321-a-c2-spectral-bound/explore_321.py`; nothing in `chapters/` depends on it (316/317/318 used their own builders), and the 321 tanh exponents reconcile exactly with the integrated appH L3158 on 318's fit range. No integrated passage is affected, and no SME answer identifies one.
4. *Status/priority/completion change* — **no.** No LaTeX ships; the proposal changes none.
5. *Structural core change or scope change making a critical-path dependency optional* — **no.**

**MILESTONE: none.** No `BREAKTHROUGH`: the factorization is a real but bounded algebraic rearrangement, it derives no critical-path step, and the package's own headline object (the deciding property) is unproved.

## Remaining work (confirmed round-2 order)

Unchanged from my earlier order, with two items inserted from the consultation (steps 4 and 5). Nothing in the consultation reorders U against the fix.

1. **Fix B1, replace the dead control B2, re-run all three scripts.** Add `chi[y > y1] = 0.0` to `compact_chi` and `smooth_step_c1_chi`; replace check (0) with a control that fails on the old code.
2. **Withdraw or re-establish A1; recompute N3(compact) and N4.** Until then avenue 1 is OPEN, not dead. Note the C^inf-vs-C^1 direction (C^inf gave the *larger* `C_2`) and explain it once the profiles are correct.
3. **Apply M3-M6 and the minor corrections** m7-m13, with m8 now carrying the SME's three explicit residues.
4. **Resubmit A2 as stated** (no weakening); optionally sharpen to the threefold mismatch (recommended). Keep A2' at mechanism level with the factor and identification stated, or soften.
5. **Route to the frontier/pathfinder record (orchestrator action, not this package):** R1 closed as a literature import; the NAMCG-internal effective-paired-representation question recorded as a research question with no source.
6. **Attempt U — the critical-path content**, consuming the reduction R. This is the priority under the derivation-first dispatch rule; the numerical claims in steps 1-3 must not ship until they are recomputed.

## Corrected snippet

No manuscript payload exists this round, so there is no LaTeX to correct. The corrections below need no new physics and no new assumptions. **I have not computed the corrected profile's growth — that is the researcher's experiment.**

Code corrections (the smallest that make the claims defensible):

```python
# explore_321.py, compact_chi and smooth_step_c1_chi: add after the `inside` assignment
    chi[y > y1] = 0.0          # the profile must be exactly 0 to the right of the collar

# explore_321.py check (0): replace the dead control
    assert chi[-1] == 0.0 and chi[int(np.ceil(y1)) + 1:].max() == 0.0
```

Wording corrections (no new physics, no extra assumptions):

- L5-11 / L194-204 (M5): "isolates the single analytic property that decides convergence" → "expresses `C_2` exactly through one discrete sine transform `G` of the profile difference; a decay bound on `G` would be sufficient for convergence, and no such bound is proven here".
- Claim table row R (M5): split into "exact reduction through `G` — **established** (E1-E3 + item-228 closed form)" and "decay-of-`G` criterion — **guiding heuristic, untested**; this is the content of the open step U".
- L212 (M3): "a log-log fit over n = 32..256" → "a log-log fit over n = 16..256 (the `seq` of `explore_321.py`)", or refit on the stated range.
- L228-229 (M6): "the analytic `tanh` family has alpha within +0.1 of zero" → "at `b=0.1` the fitted exponent is within 0.1 of zero on both computed ranges (`+0.023` over n=16..256, `-0.011` over n<=128, the latter matching the value recorded in the problem-ledger appendix); at `b=0.05,0.2` the n<=128 values are `-0.24` and `+0.13`".
- L233-236 (m7): "gives a convergent `C_2`" → "gives a `C_2` bounded at ~1e-4 over the computed range and consistent with the continuum value 1.03e-4; the sequence is not monotone".
- L250-266 and L408-410 (M4): halve every `C_2` in the band section, or fix `band_fracs` to return `0.5*tot`.
- L296-298 (m8, per the SME): "matches the paper's mean `2 sum_p sinh^2(nu_p)`" → "has the same squared-hyperbolic-sine form as the paper's mean `E[N]=2 sum_p sinh^2(nu_p)`, with `W = 4 sinh^2(t/2) = 2 x` the per-pair mean `= 4 x` the per-mode mean under `nu_p <-> t/2`; the identification is posited, not derived, and the amplitude factor `|Xi_ik|^2` has no counterpart in the paper's one-parameter-per-pair structure. Mechanism-level corroboration only." Never present `W` as a per-mode mean-number weight without the factor-4 residue.
- L136-142, L268-273 (m10): "C^inf smooth step" → "C^inf up to a 400-point table, accurate to ~1e-5 in χ".
- L303 (m12): use the verbatim source wording "keeps the physical-width scaling the data associates with α≈0".
- L356-362 (m11): replace "immediately before the Missing step at L3516" with "immediately after the item-229 paragraph, which ends at appH L3165 and is followed at L3167 by an unrelated paragraph".
- A1 (L300-312, claim table): **withdraw**, or restate as "untested — the construction shipped in round 1 did not implement the compact-support step profile".

No `SME consultation request` section is carried: all three questions are answered and dispositioned above, and the obligation is discharged.