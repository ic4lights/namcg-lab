VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: none | PROGRESS: first | OPEN: 0/0

## Verdict
The mathematics holds up: I re-derived and reproduced every central identity and bound, and they also pass at off-default parameters, with a skewed cutoff, and with checks that are shown to fail when a term is dropped. One payload sentence misdescribes what the manuscript records (no window value for `N_k` is recorded), and one phrase is imprecise. Both need small wording fixes before integration.

## Source reading
Digest + targeted reads. This is not a full scan.
- **Why no full scan.** The payload adds one conditional paragraph. It changes no definition, assumption, scope or status passage. The cadence scan is due at ordinal 98, not 96.
- **Digest and pin.** `make_digest.py --check` prints DIGEST CURRENT. Because the tree is dirty, that is weak evidence, so I re-hashed the PRE pin myself: `chapters/appH-microscopic-proofs.tex` sha1 `19931a9aeb672a4609f7ca6bf4b94c75e2d8ed3c`, 1,063,463 B, which matches. HEAD is `cdfaecd`. Items 170 and 171 are in the working tree, uncommitted, as expected.
- **Read in full:**
  - appH L1-40 (Problem A ledger label);
  - appH L140-218: rank-4 stationary point, Weyl pairs, matrix trace and HS identity, `\varepsilon=x_k\partial_k` at L184, local constant-Θ form (`Y_k`, `N_k`, `x^{(2)}`), per-order vanishing (`D_k`);
  - appH L638-966: incompatibility locus, products remainder (`r_kl`, `M`), frozen local model (`Q_*`, `S`), exact coordinate-window values (L747-842), the item-170 paragraph (`B_n`, `\|\cdot\|_A`, `R`, `K_N`, `ε`, chart partials and their commutator forms), the item-171 paragraph (`x=M∘φ`, `σ`, `γ(σ)`, `φ_σ`, first-order attainment, `\mathcal D_n`), and the Missing step;
  - ch17 L375-393 (Problem A);
  - review-171-r2, ranked avenues.
- Unreadable files: none.

## Claim under review
- **The claim.** On the recorded rank-4 `A_{4,12}` background:
  - (i) Exact localization identities `X_kQ(χ)=Q(χx_k+(i/2)D_kχ+B_2(x_k,χ))` and `Y_kQ_*(χ)=Q_*(χx_k+(i/2)Θ_kl(x_*)∂_lχ)`, with explicit `B_2(x_0,·)` and `B_2(x_1,·)`, a half-sum formula, and double-commutator matrix forms.
  - (ii) For `k=2,3` (where `N_k=0`), `Q(χx_k)-Q_*(χx_k)` is a pure change of localizer. Relative to `\|Q_*(χx_k)\|_{HS}` it is of exact first order in σ, so the item-170/171 bounds cannot isolate the recorded components.
  - (iii) The recorded window norms are recovered with one localizer on both sides. This rests on:
    - an exact HS norm identity with the bracket term `X_P`;
    - an exact layer-cake identity at the frame;
    - a two-sided collar bound with explicit `\|W(B_n)\|` terms;
    - uniform relative bounds `C(ε²/ϖ)(1+ε/ϖ)^{2d-2}`, where the constant `C` is not computed.
- **Original target.** The Problem A Missing step: an error-controlled identification with `H_D` or `U_ent` for the general model.
- **Problem A status.** Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL. The ledger (appH L16-17) and ch17 ("OPEN; CRITICAL PATH for the matrix-derived label") agree.

## Checks performed
**Reproduction pack** (outputs written to `scratch/gk172/`):
- `sym172.py`: 14/14 CHECK True, ALL SYMBOLIC CHECKS PASSED, identical to the recorded output.
- `op172.py`: all 2-dof kernel checks ≤2.64e-17; the dropped-`B_2(x_0,·)` control gives 5.55e-03 and fires; ALL OPERATOR CHECKS PASSED.
- `num172.py C`: identical to the recorded output (C1 2.33e-10, C2 3.86e-08, C3 5.13e-07, C4 True, PART C PASSED).
- C5v1, C5v05 and T outputs inspected. The stated constant ranges match the files:
  - `R/ε²` for `a_0` is 0.60-0.71 at ϖ=1 and 1.92-2.79 at ϖ=0.5;
  - for `r_00` it is 7.2-10.0 and 17.8-37.9;
  - T4 limits are 1.7142 against 1.7146 and 1.4252 against 1.4253.

**Independent re-derivation** (by hand, plus my own scripts):
- `scratch/gk172/gk_sym.py` uses my own Moyal implementation with a generic `h(y)`:
  - `B_2(x_k,·)` for all k, and `B_3(x_k,·)=0`; a sign-flipped `B_2(x_1)` control fires;
  - the half-sum formula for k=0..3;
  - both double-commutator forms (a control with swapped `X` indices fires), and nesting-order independence;
  - `{x_k,χ∘x}=(D_kχ)∘x` for generic χ;
  - `{a_k,a_l}=Θ_kl(x_*)` and the `Y_kQ_*(χ)` formula at a general base point with `p_*≠0`.
  
  All pass. By hand, `B_2(x_0,x_0)=ℓ²/2=S_00` and `B_2(x_1,x_1)=-ℓ²/2=S_11`, and the commutator forms of item 170 give the coefficients ¼ with the stated signs.
- `gk_norm.py` checks the HS norm identity exactly (Gaussian moments) for a random complex, non-symmetric degree-3 `P` and an off-centre anisotropic Gaussian `h`. The residual is exactly 0. A control with the sign of `X_P` flipped misses by 208 against a scale of 426.
- I also re-derived the divergence identity by hand, using `∫{A,B}C=∫A{B,C}`; it gives `-∫{P_r,P_i}h²`.
- Re-derived by hand:
  - the layer-cake identity (Fubini; μ_s is a probability measure since `F(s)=1`, `F(s')=0`);
  - the u-scaling (`{,}_y=ε{,}_u`, `d⁴y=ε^{-2}d⁴u`, hence `\|W(B_n)\|=(2π)^{-1}ε^{n-1}\|B^1_n\|`);
  - the multinomial factor `1/β!`, which gives the prefactor `ε^{n-1}/(2^{n+1}π)`;
  - the Cauchy-Schwarz collar term `c_P² = G_P(s',t')-G_P(s,t)`;
  - the uniform corollary: norm equivalence on fixed u-sets, `\|∂^α h̃\|≤Cϖ^{1/2-|α|}` because the collar has measure O(ϖ) and `|1+σū_ζ|≥1-σ̄`, then `\|W(B_n)\|≤Cε^nϖ^{1/2-n}G^{1/2}`, `c_P²≤CϖG` and `|X_P|≤CεG`.
- `gk_num.py C` is off-default. It uses a skewed, non-symmetric cutoff `Υ(τ²)` (with Υ(0.5)=0.935) at (σ,ε,ϖ) = (.45,.12,.55), (.2,.07,.35), (.25,.30,.15) where ε&gt;ϖ, and (.05,.5,.9), for chart and frozen localizers and all 6 symbols:
  - C1 ≤ 3.6e-11; layer cake ≤ 2.3e-7; μ mass 1; `X_P` identity ≤ 6e-6; the two-sided bound holds everywhere.
  - Controls: dropping `\|B_{≥1}\|²` fires; replacing `Ḡ` by the sharp `G(W)` fires; a uniform collar measure in place of μ_s fires.
  - Dropping `X_P` does not fire, because `X_P` is tiny for the recorded symbols. The exact control in `gk_norm.py` covers it instead.
- `gk_num.py S` uses the skewed cutoff at σ=.25 and ϖ=.7. `R/ε²` is stable over ε = .08 → .04 → .02 (ratios 0.975-1.002, chart and frozen, 4 symbols). At fixed ε=0.1, letting ϖ → 0 gives `Rϖ/ε²` ≈ 1.4, 2.2, 2.5, which confirms the stated degeneration.
- `gk_k23.py` checks the k=2,3 localizer gap at θ_* = 0, π/2 (where cos θ_*=0) and 1.1, with a non-radial, non-symmetric profile. `ratio/σ` converges to a nonzero limit in all 6 cases.

**Splice** (`gk_splice.py`):
- The single-line anchor has 9 hits; the two-line anchor `\paragraph{Missing step.}` + CRLF + `An error-controlled identification of the algebraic inclusion generated` is unique, at PRE L958.
- `replace(anchor, INS+anchor)` reproduces POST byte for byte (sha1 `7eb56cac…`, 1,071,769 B), and delta = INS = 8,306 B (sha1 `e7ac86a7…`).
- INS is ASCII, has 74 CRLF, no bare LF/CR, no BOM and no control bytes. It has no `\label`, `\ref`, `\cite` or `\eqref`, and no `\kappa` or `\delta`. Delimiters balance (142/142 inline, 11/11 display, braces 0), and the backslash commands are intact.
- The join after the item-171 closer is a single blank line, and the rest of the file is unchanged.
- (Record only: `payload_src_r1.tex` is CRLF, not LF as the proposal says. INS = src + CRLF. This is harmless.)

**Tooling and compile certificate:**
- `payload_kit.py selftest`: SELFTEST PASS (23 controls).
- The certificate re-run in the scratchpad gives CERT PASS: rc [0,0,0,0], 0 undefined references, 0 multiply defined, Overfull hbox total 0 (max 0.000pt), 503 pages, probe 1, `git diff --check` control fired.

**Notation:**
- `\varpi`, `\Upsilon`, `\mathcal W`, `\mathcal G` and `\mu_s` have no prior use in `sec:status-A`; their existing uses are all local to later sections (L1459+, L1711+, L4306+).
- `\varepsilon` is redefined by item 170 (`ℓr_*/(st)`), superseding the local Euler operator at L184; the payload cites item 170's ε.
- σ is item 171's `s/r_*`; the symplectic form σ(a,b) of item 170 is not used here. `u=R(y-y_*)` is redefined explicitly, consistent with item 171.
- `X_P` sits next to the matrices `X_k` (see minor finding 3).

**Status and wording:** One closing sentence ("it closes nothing in Problem~A"), no label change, no process language. The internal cross-references ("preceding paragraph", "the two preceding paragraphs", "the paragraph on exact coordinate-window values") resolve correctly after insertion.

**Literature:** None is cited or added, so citecheck does not apply.

## Findings
1. **Severity: minor (required).**
   - **Location:** payload sentence "The recorded window values integrate the symbols of the unbounded operators \(X_kX_l-Y_kY_l\), \(N_k\) and \(Y_0\)." and the next sentence's "recorded coordinate-window values".
   - **Finding:** No window value for `N_k` (symbol `x^{(2)}_k`) is recorded anywhere in appH. `\|N_0\|_{HS}` appears only inside a bound (L697, L708). The recorded closed forms are for `r_00` and `r_02` (that is, `X_0X_0-Y_0Y_0` and `X_0X_2-Y_0Y_2`), `a_0` (`Y_0`), and the frozen-model defects of the pairs (0,0) (the constant `ℓ²/2`) and (0,2) (the drift).
   - **Reason:** As written, the manuscript would claim recorded values that do not exist. The mathematics (`G_P` defined for every polynomial `P`) is unaffected.
   - **Required action:** Use the corrected wording below.
2. **Severity: minor (required).**
   - **Location:** "...by the first-order attainment there, since the affine factor vanishes only on a line."
   - **Finding:** In ℝ⁴ the factor `ã_k` vanishes on a hyperplane (or, at leading order, nowhere when cos θ_*≠0), not on a line. Item 171's wording was "off a line of \(u_\zeta\)".
   - **Required action:** Replace "only on a line" with "only on a null set".
3. **Severity: minor (optional).**
   - **Location:** `X_P`.
   - **Finding:** The scalar bracket term shares its letter with the matrix coordinates `X_k`, in the same display as `X_kX_l`.
   - **Suggested action:** Rename it, for example to `\Xi_P`. This is not required.
4. **Severity: none (record).** The proposal text describes `payload_src_r1.tex` as LF. It is CRLF. The bytes are consistent; no payload action is needed.

## Scope of what is established
- **Proved (exact identities, valid at every base point):**
  - the localization identities for `X_kQ(χ)` and `Y_kQ_*(χ)`;
  - the `B_2` formulas;
  - the half-sum formula and the double-commutator matrix forms;
  - for `k=2,3`, the localizer-change identity;
  - `W(P)Q(χ)=W(Σ_{n≤d}B_n)`;
  - the HS norm identity with `X_P`.
- **Proved (at the recorded frame):**
  - the exact layer-cake identity `\|W(Ph)\|²=Ḡ_P`;
  - the two-sided collar bound with explicit `\|W(B_n)\|` terms;
  - the same for the frozen localizer and the model windows.
- **Proved with a non-computed constant:** the uniform relative bound `C(d,Υ,σ̄)(ε²/ϖ)(1+ε/ϖ)^{2d-2}`, plus `|X_P|≤CεḠ` and `Ḡ≤(1+Cϖ)G(s,t)`. Numerically the constants are not small (`R/ε²` ≈ 0.6-2.8 for `a_0` and 7-38 for `r_00`), and the bound degenerates as ϖ → 0 at fixed ε. The payload says the constant is not computed, quotes no numbers, and states the degeneration, so it does not overclaim.
- **Proved (exact first-order obstruction):** the k=2,3 localizer gap is exactly first order in σ for every nonzero profile, relying on item 171's attainment argument.
- **Classification:** a DERIVED bounded sub-lemma inside a PROGRAMME CONDITIONAL problem. Problem A remains "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL."
- **Not established:**
  - window values at base points off the frame;
  - the value of `C`;
  - selection of `(α,n)` or the ordering datum;
  - the continuum limit and fluctuations;
  - the identification with `H_D` or `U_ent`.
- **Label, milestone, emergence:** no label change, no milestone trigger, not a breakthrough. Spacetime stays emergent.
- **Mission relevance:** This closes residual 1 of review-171-r2, ranked first there. It gives operator meaning and explicit cutoff errors to the window norms of the coordinate symbols that the dictionary acts on. That is derivation-grade input to the error-control side of the Missing step and of the ch17 requirement of "error at each order in Θ". It is not the gating identification itself. In my view, further window-norm refinement on this background now has diminishing returns.
- **Suggested next steps, in order:**
  1. The identification side (`H_D`/`U_ent`), or the continuum limit, which is what actually gates Problem A.
  2. C9 and the higher-order D-transcription constants (error at each order in Θ).
  3. Window recovery off the frame, using sheared or chart-covariant windows.
  4. Computing `C` for d ≤ 4.

## Recommended disposition
Revise, then integrate. Apply required findings 1 and 2 to `payload_src_r1.tex`, regenerate INS and POST, and re-run the compile certificate. The anchor and splice mechanics need no change. A re-review can be limited to the changed sentences, the new hashes and the new certificate.

## Corrected snippet
No new physics or assumptions are needed.

Replace
```latex
The recorded window values integrate the symbols of the unbounded operators \(X_kX_l-Y_kY_l\), \(N_k\) and \(Y_0\).
At a fixed collar width, the squared Hilbert--Schmidt norms of these operators localized by \(Q(\chi)\) are thus the profile averages of the recorded coordinate-window values up to
```
with
```latex
The recorded window values integrate the symbols of the unbounded operators \(X_0X_0-Y_0Y_0\), \(X_0X_2-Y_0Y_2\) and \(Y_0\) and of the frozen-model defects of the pairs \((0,0)\) and \((0,2)\); for \(N_k\) and the other pairs the values \(\mathcal G_P\) and \(\mathcal G^*_P\) are defined in the same way but not recorded in closed form.
At a fixed collar width, the squared Hilbert--Schmidt norms of these operators localized by \(Q(\chi)\) are thus the profile averages of the coordinate-window values up to
```
and replace `since the affine factor vanishes only on a line.` with `since the affine factor vanishes only on a null set.`

Files: `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\172-a-rank4-localized-coordinate-symbols\proposal-r1.md`, `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\172-a-rank4-localized-coordinate-symbols\payload_src_r1.tex`, `C:\Users\redgi\Projects\namcg-lab@gpu\chapters\appH-microscopic-proofs.tex`. My checks and journal are in `C:\Users\redgi\Projects\namcg-lab@gpu\scratch\gk172\` (`gk_sym.py`, `gk_norm.py`, `gk_num.py`, `gk_k23.py`, `gk_splice.py`, `cert.out`, `JOURNAL.md`).
