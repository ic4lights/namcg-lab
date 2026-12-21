VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: none | PROGRESS: first | OPEN: 0/0

## Verdict
The core result — that the `S_E=-iS_L` continuation forces `C_R^L=-C_R^E` and hence `sign G_eff = sign N_0`, with `Z_ind` signature-independent — is sound and independently verified, and the scope is honestly bounded (F and B stay OPEN, PROGRAMME CONDITIONAL, no label changed); but the payload carries two accuracy errors (an extra `/v^2` in a displayed identity, and a boundary condition mislocated onto the proper-time window) that must be fixed before integration.

## Source reading
Digest + targeted reads. `make_digest --check` prints `DIGEST CURRENT` but `dirty-chapters: yes`, and the digest's `appH` hash (`1bbf4d5d2530`) is stale against the working tree (`13063fed2770`, re-confirmed this session) — the known vacuous-check artifact. I therefore did not rely on any digest hash: every anchor and the PRE pin were re-tallied directly against the working tree. No full scan was triggered — the package changes no definition, assumption, scope statement or status passage, and my verdict is not a milestone — so per the author directive 2026-10-15 I applied rule 3(d) by reading the affected passages directly. Files read in full this session: `payload_src_r1.tex` (46 lines), the Problem F ledger block and sector-sum paragraph (`appH` L5071–5330). Read in full before compaction: `proposal-r1.md` (470 lines), `MILESTONE.md`, `verify_250.py`, `gen_payload_250.py`, `cert_250_output.txt`, `appH-spliced.tex`. Targeted reads: `ch08-heat-kernel.tex` (eq:universal-R L166–174, thm:Geff/eq:Geff-thm L186–217, eq:W-EH L209–213, eq:Geff-structure L222–228), `ch17-agenda.tex` (L226–259, critical path L650–669, ass:dictionary gate L671–676, completion criterion L723–725), `appH` (W_E^(1) display L5478–5486, replacement paragraph L5497–5511, scaffold L5513–5555), `appA-seeley-dewitt.tex` (continuation). No file was unreadable.

## Claim under review
**Claim (C1–C5).** Under the `S_E=-iS_L`, `t=-iτ` convention of `app:seeley-dewitt`, applied term-by-term to the quadratic density: (C1) the kinetic term of `lem:msigma` pins the correspondence (the opposite rule `e^{iS_L}=e^{+S_E}` returns its negative); (C2) the curvature term then forces `C_R^L=-C_R^E` (normalization-independent — the flip comes from the measure `d⁴x→-i d⁴x_E`, not from any convention for `R`); (C3) with the universal `a_1` piece eq:universal-R, `C_R^E=-N_0(LUV²-μ²)/(192π²)`, and the Lorentzian matching eq:W-EH, `C_R^L=+1/(16πG_eff)`, giving `G_eff=12π/(N_0(LUV²-μ²))` and `sign G_eff = sign N_0`; (C4) `Z_ind=-3/(4πG_eff v²)` (eq:Z-sigma) is the same in both signatures; (C5) bounded scope — this advances exactly one clause of Problem F's missing-step list ("the continuation"), does not compute `N_0`, does not fix the counterterm scheme, does not discharge `ass:emergent-op`, retains `ass:lorentzian`.

This replaces item 249's declared hypothesis H7 (`G_eff>0` as a declaration) with the conditional statement `sign G_eff = sign N_0`. **Status: OPEN. Priority: CRITICAL PATH.** Verbatim from the problem-ledger appendix (`appH` L5073–5077): *"Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. Reduced-scope result: treating \(G_{\mathrm{eff}}\) as an input leaves F OPEN and does not satisfy the matrix-derived criterion."* The original target (ch17 L723–725) is: *"Problem~F has A,B,C and the sign/scheme dependence of \(G_{\mathrm{eff}}\) computed from the specified operators; \(G_{\mathrm{eff}}\) is not an input."*

## Checks performed
**Reproduction pack (re-run, all green).** `verify_250.py`: 32 checks, 32 PASS, 0 FAIL; 9 controls fired, 0 NOT-FIRED; EXIT=0. `gen_payload_250.py`: backslash-survival GUARD CLEAN, payload guards CLEAN, **22** CTRL-FIRED lines, no DEAD control, INS sha1 `f9a95de8…` 2777 B CRLF=47, anchor PRE line 5329 / POST line 5376, PAYLOAD OK, EXIT=0. `payload_kit.py selftest`: green.

**Sizes/hashes (all confirmed).** proposal 25,571 B (sha1 `c780126c…`); `verify_250.py` 18,853 B; `payload_src_r1.tex` 2,728 B LF / 2,777 B CRLF (sha1 `f9a95de8…`, CRLF=47); `appH-spliced.tex` sha1 `0bf49ad7…` 1,403,723 B; working-tree `appH` PRE sha1 `13063fed…` 1,400,946 B (re-confirmed). POST accounting `1,403,723 = 1,400,946 + 2,777` ✓. Anchor unique (count=1), PRE line 5329, preceded by a CRLF blank.

**Independent re-derivation (my own code paths, not the researcher's characterization).**
- *Numerical Ricci pipeline* (finite-difference Christoffel → Riemann → Ricci scalar): confirms all four curvature identities — Euclid `R=-6ΔΩ/Ω³` (diff 3.2e-7), Lorentzian de Sitter `Ω=-1/(Ht) → R_L=+12H²` (2.9e-7), unit 2-sphere `R=+2` convention gate (2.0e-4), and `(∂Ω)²=(∂σ)²/v²` (4.1e-7). (My first run had a Christoffel third-index bug of my own; after fixing it, all four matched.)
- *Symbolic continuation*: under `t=-iτ`, the kinetic density continues as `(∂_LΩ)²→(∂_EΩ)²`, `□_L(Ω²)→Δ_E(Ω²)` (the density continues directly, no sign flip); the `C_R^L=-C_R^E` flip is carried by the measure at the action level, normalization-independent. **Counterexample teeth confirmed:** flipping the rule gives `C_R^L=+C_R^E` (a different answer), and a measure-only variation fails to pin the kinetic term.
- *Off-default sign chain*: `(N_0, μ, LUV, v) ∈ {(32,3,5,2), (−7,4,4,3), (1,1,2,1)}` — `sign(G_eff)=sign(N_0)` in all cases (since `δ=LUV²-μ²>0`).
- *`Z_ind` signature-independence*: the Lorentzian `+½Z` and Euclidean `+½Z` conventions with the flipped induced `(∂σ)²` coefficient cancel, both giving `Z_ind=-3/(4πG_eff v²)=-N_0(LUV²-μ²)/(16π²v²)`, matching eq:Z-sigma.

**Repaired-control check (special instruction #4).** `verify_250.py` confirms K2-ctrl is non-vacuous: `K2 solved: C_R^L = [-C_R^E]` PASS, `K2-ctrl solved (flipped rule): C_R^L = [C_R^E]` FIRED (different answer), `K1-ctrl` FIRED, and the forced-pair check `S9` (`C_R^E==-1/(16πG_eff)` per appH L5295 and `C_R^L==+1/(16πG_eff)` per eq:W-EH) PASS. De Sitter invariant `L2a … R == 12*H**2: True`.

**Compile certificate (re-run out-of-repo, scratch `cert250-gk-r1b`).** CERT PASS, rc=[0,0,0,0], 0 undefined references, Overfull total 0 / >2pt 0 / max 0.000pt, 591 pages, probe found, `git diff --check` control FIRED. Right-margin compliance confirmed against the recorded baseline. Matches the researcher's saved `cert_250_output.txt`.

**Label/notation/terminology census.** All 8 payload-referenced labels (`app:seeley-dewitt`, `lem:msigma`×2, `eq:s-limits`, `eq:universal-R`, `eq:W-EH`, `eq:Z-sigma`, `ass:emergent-op`, `ass:lorentzian`) are defined exactly once across `chapters/`; no new `\label`; no process language; a single scoped closer ("Problem~F remains open and PROGRAMME CONDITIONAL."). The payload's `\mathcal N_0` matches the anchor context (appH L5298/L5300/L5315) — no notation drift.

**Status/ledger cross-check.** Problem F status quoted verbatim above; ch17 critical path D1→C→F→N→B→G; ass:dictionary gate L671–676 (a derivation of F invoking ass:dictionary is DERIVED only after Problem A); completion criterion L723–725; ch08 L214–216 (eq:W-EH "supplies no physical value or sign until the sector data, thresholds, counterterms, and continuation are specified") — the payload discharges only the "continuation" clause, consistent with its bounded-scope claim.

**Not verified.** Scout R10's five prescriptions remain "not independently verified" (the proposal itself marks them as bounded leads, not claims). No new or changed BibTeX entry in this package, so `citecheck.py` is not applicable. The digest's stale `appH` hash was not relied upon.

**LUV² vs (LUV²-μ²) reconciliation.** The payload's `(LUV²-μ²)` form matches its anchor (the sector-sum paragraph, appH L5296–5298); the later replacement paragraph (appH L5507–5509) legitimately uses the LUV²-only (A-term/UV-coefficient) form per eq:Geff-structure (`1/G_eff=A·N_0·LUV²+B·v²ln+C·μ²`). Not an inconsistency.

## Findings
- **F1 — minor (wording; REQUIRED correction).** *Location:* payload L14–16 (and proposal Step 3 / hypothesis H9). *Finding:* the total derivative `-3□_L(Ω²)` is said to be "dropped under the boundary condition that σ and its derivatives vanish on the boundary of the proper-time window~\eqref{eq:s-limits}." *Reason:* the proper-time window (eq:s-limits) is an `s`-interval `[LUV^{-2},μ^{-2}]`, not the spacetime region; a spacetime total derivative is removed by a condition on the spacetime boundary (compact support / decay), not on an `s`-interval. The condition is already hypothesis H9; it is mislocated geographically. *Required action:* re-anchor the boundary condition to the spacetime integration region; do not attach it to eq:s-limits.
- **F2 — minor (notation; REQUIRED correction).** *Location:* payload L13. *Finding:* `\(\sqrt{-g}\,R_L=6(\partial_L\Omega)^2/v^2\)` carries an extra `/v^2`. *Reason:* the identity is `\(\sqrt{-g}\,R_L=6(\partial_L\Omega)^2\)` up to `-3□_L(Ω²)` (ch17 L229–230; appH L5501 in σ-form `6(∂σ)²/v²`); since `(∂Ω)²=(∂σ)²/v²`, writing `6(∂_LΩ)²/v²` double-counts the `v²`. The payload's result L17 `-iC_R^L(6/v²)∫(∂_Eσ)²` and the sign rule are correct (the normalization cancels in the continuation ratio), and the proposal's Step 3 reasoning is correct — the error is confined to the displayed identity. *Required action:* delete `/v^2` from L13.
- **F3 — minor (metadata; optional).** *Location:* proposal L283–285. *Finding:* the "labels referenced" list includes `thm:Geff`, but the payload references only the 8 labels above. Harmless (`thm:Geff` exists once; cert shows 0 undefined refs). *Required action:* align the list with the payload's actual references.
- **F4 — trivial (metadata; optional).** *Location:* proposal L338. *Finding:* the reproduction pack expects "21 CTRL-FIRED lines"; the actual run prints 22 (no DEAD). *Required action:* update the expected count or drop the specific number.

No blocking or major findings.

## Scope of what is established
**Proved (established identity/derivation, within stated hypotheses).** Under H1–H6 (field content, weights, thresholds as in the sector-sum paragraph), H8 (`ass:lorentzian` retained), H9 (boundary condition, correctly re-anchored), H10 (counterterm scheme): the `S_E=-iS_L` continuation forces `C_R^L=-C_R^E` (normalization-independent); combined with eq:universal-R and eq:W-EH this gives `G_eff=12π/(N_0(LUV²-μ²))` and `sign(G_eff)=sign(N_0)`; `Z_ind` is signature-independent. This is a **conditional** result, DERIVED-grade only within these hypotheses.

**Not established.** `sign N_0` for the full field content — `N_0` is not computed; the sector sum, weights, operators, thresholds and scheme remain unresolved. The payload honestly does **not** claim `G_eff>0`. Item 249's declared H7 (`G_eff>0`) is replaced by the conditional `sign G_eff = sign N_0` — an improvement in honesty, not a closure.

**DERIVED gate.** ch17 L671–676: a derivation of F that still invokes `ass:dictionary` is DERIVED only after Problem A is discharged. `ass:emergent-op` and `ass:lorentzian` are retained, so no DERIVED label follows.

**Open.** Problem F remains OPEN, Priority CRITICAL PATH, PROGRAMME CONDITIONAL (verbatim status preserved); Problem B remains OPEN. F's missing-step list is advanced by exactly one clause ("the continuation") and not satisfied. No label change is proposed. ch17 L235–236 ("that sign of `G_eff` is a declared condition … not a derived result") is correctly retained: the payload does not derive `G_eff>0`, so that statement is not made stale (a minor wording alignment with the payload's "consequence … not an additional declaration" framing is optional).

**Open avenues, ranked (per the autonomous-mode directive).** (1) Evaluate `N_0` for the full field content from the D1-specified operators — the upstream gating step on critical path D1→C→F; **most promising**, because it converts `sign G_eff = sign N_0` into a definite sign and directly attacks F's missing step "the coefficients A, B, C"; the continuation result here removes one of the five missing-data items (appH L5322–5327) and pins the sign rule, so the remaining work is purely sector data. (2) Discharge `ass:emergent-op` (needed for any DERIVED label of the matrix-derived chain). (3) Fix the scheme dependence `c_R(S)` (the "scheme dependence" clause of the F criterion). (4) Evaluate the curvature-linear `a_2` coefficient and thresholds (the `B·v²ln` and `C·μ²` terms of eq:Geff-structure). (5) Problem A (`ass:dictionary`) for any DERIVED label. Within-core route: avenue (1) is the one a within-core derivation could relax first.

## Recommended disposition
**Revise, then integrate.** Do not integrate the payload verbatim as-is. Apply the two required corrections (F1, F2), regenerate with `gen_payload_250.py`, re-run the reproduction pack and the out-of-repo cert, and only then splice at the unique anchor (PRE line 5329). F3/F4 are proposal-metadata cleanups; they do not block integration.

## Corrected snippet
Two minimal edits to `payload_src_r1.tex` (no new physics; F1's boundary condition is already hypothesis H9, F2 is a standard identity from ch17 L229–230 / appH L5501). Current L12–17:

```
On the
curvature term \(C_R^L\int\mathrm{d}^4x\sqrt{-g}\,R_L\), with
\(\sqrt{-g}\,R_L=6(\partial_L\Omega)^2/v^2\) up to the total derivative
\(-3\,\Box_L(\Omega^2)\), dropped under the boundary condition that
\(\sigma\) and its derivatives vanish on the boundary of the proper-time
window~\eqref{eq:s-limits}, the same rule returns
\(-i\,C_R^L(6/v^2)\int(\partial_E\sigma)^2\) and therefore forces
```

Corrected:

```
On the
curvature term \(C_R^L\int\mathrm{d}^4x\sqrt{-g}\,R_L\), with
\(\sqrt{-g}\,R_L=6(\partial_L\Omega)^2\) up to the total derivative
\(-3\,\Box_L(\Omega^2)\), dropped under the boundary condition that
\(\sigma\) and its derivatives have compact support in the spacetime
integration region, the same rule returns
\(-i\,C_R^L(6/v^2)\int(\partial_E\sigma)^2\) and therefore forces
```

Changes: (i) L13 `6(\partial_L\Omega)^2/v^2` → `6(\partial_L\Omega)^2` (F2); (ii) L15–16 "vanish on the boundary of the proper-time window~\eqref{eq:s-limits}" → "have compact support in the spacetime integration region" (F1). With (i), the continuation gives `-iC_R^L·6∫(∂_EΩ)²=-iC_R^L(6/v²)∫(∂_Eσ)²`, matching L17 exactly. Note: edit (ii) removes the payload's only `\eqref{eq:s-limits}`; this is safe (the label stays defined; the kit checks only for undefined refs). If the researcher prefers to keep the reference, re-anchor it at L21 ("at the common limit pair~\eqref{eq:s-limits} fixed above") rather than at the boundary clause — either is correct; neither adds physics or assumptions.
