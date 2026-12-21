# Proposal 250-f-conformal-continuation-gsign, round 2

Target: Problem F (`sec:status-F`), the sign of the conformally continued
induced gravitational coefficient. Route: scout R10 / field fact N6
(`reports/sme-scout-20261221-1140.md`); item 249 follow-up lead (4); item 249
hypothesis H7.

This round responds to `review-r1.md` (VERDICT: ACCEPT WITH REQUIRED
REVISIONS; MILESTONE none; FLAGS none). It is a **full, self-contained
package**, not a diff. `proposal-r1.md` was not edited. The result is
unchanged in substance; two accuracy errors in the payload are fixed (F2, F1)
and two metadata cleanups applied (F3, F4). Steps 0-1, 2 and 5 were verified
in r1 and are unchanged; they are restated in compressed form with their
check names, while Step 3 (the corrected content) and Step 4 are given in
full.

## Result

The Euclidean-to-Lorentzian sign correspondence for the induced curvature
coefficient is **derived**, not assumed:

1. The manuscript's continuation convention (`app:seeley-dewitt`,
   `S_E=-iS_L` under `t=-i\tau`) applied **term by term** to the quadratic
   density forces `C_R^L = -C_R^E`. The rule is *pinned*, not chosen: applied
   to the microscopic kinetic term `-N(\partial_L\sigma)^2` of `lem:msigma`
   it returns the positive-definite Euclidean term
   `+iN\int(\partial_E\sigma)^2`; the opposite rule `e^{iS_L}=e^{+S_E}`
   returns its negative.
2. With `C_R^E = -\mathcal N_0(\LUV^2-\mu^2)/(192\pi^2)` and the Lorentzian
   matching `eq:W-EH`, this gives
   `1/(16\pi G_{\mathrm{eff}}) = \mathcal N_0(\LUV^2-\mu^2)/(192\pi^2)` and
   `G_{\mathrm{eff}} = 12\pi/(\mathcal N_0(\LUV^2-\mu^2))`, hence
   `\operatorname{sign}G_{\mathrm{eff}} = \operatorname{sign}\mathcal N_0`.
   The declared condition `G_{\mathrm{eff}}>0` (ch17 L235-236; item 249 H7)
   is replaced by a conditional derivation whose only sign input is the sign
   of the weighted sector trace.
3. `Z_{\mathrm{ind}} = -3/(4\pi G_{\mathrm{eff}}v^2)` is
   **signature-independent**, so the conformal-factor (ghost) sign relative to
   `lem:msigma` belongs to the induced term and is not an artefact of the
   rotation.

The package **performs the check the manuscript explicitly requests** at appH
L5292-5293 and answers one of the five items in the missing-data list at appH
L5322-5327 ("and the continuation convention").

**Not** derived: a value of `G_{\mathrm{eff}}`; the weighted sector sum or
`\mathcal N_0`; the finite-counterterm scheme; `ass:emergent-op`;
`ass:dictionary`; the Lorentzian signature; the contour/stability question
behind the scout's five prescriptions. Classification: **PROGRAMME
CONDITIONAL**. No status, priority or completion label is changed. Problems F
and B remain open.

## Revision note (round 2)

| finding | severity | disposition |
|---------|----------|-------------|
| **F2** extra `/v^2` in the displayed identity | minor, REQUIRED | **applied.** Payload L13 now reads `\(\sqrt{-g}\,R_L=6(\partial_L\Omega)^2\)` up to the total derivative `-3\,\Box_L(\Omega^2)`. The `v^2` is supplied once, in the sigma-form at L17, because `(∂Ω)²=(∂σ)²/v²`. |
| **F1** boundary condition hung off the proper-time window | minor, REQUIRED | **applied.** Payload L14-16 now read "dropped under the boundary condition that `\sigma` and its derivatives have compact support in the spacetime integration region"; the `\eqref{eq:s-limits}` is dropped from that clause (decision **D10**). |
| **F3** "labels referenced" list not aligned with the payload | minor, optional | **applied.** The list is now the payload's actual **7** labels; `thm:Geff` (never referenced) and `eq:s-limits` (deleted by F1) are removed. |
| **F4** reproduction pack expected 21 CTRL-FIRED lines | trivial, optional | **applied.** The pack states **22**, re-counted from the current run, not copied. |

F2 was an error in the **payload display only**. The r1 proposal's Steps 1 and
3 were already correct, and `verify_250.py` never encoded it: check `L5`
asserts `-6\Omega\Box_L\Omega = 6(\partial_L\Omega)^2-3\Box_L(\Omega^2)` in
the Omega-form with no `/v^2`, and `c6v2=6/v^2` is introduced only for the
sigma-form. `verify_250.py` is byte-unchanged this round (sha1
`af559421532eae2cf207e3cca8ee7f43817b3000`) and its r2 stdout is byte-identical
to r1's, confirming both that the script was right and that the corrections
are payload-only.

Chain after F2 (same result, now displayed correctly):
`\sqrt{-g}\,R_L = 6(\partial_L\Omega)^2` up to the total derivative; with
`\partial\Omega=\partial\sigma/v` this is `(6/v^2)(\partial_L\sigma)^2`; the
continuation gives `-i\,C_R^L(6/v^2)\int(\partial_E\sigma)^2`, exactly payload
L17, and equating it with `iS_{E,R}=+i\,C_R^E(6/v^2)\int(\partial_E\sigma)^2`
still forces `C_R^L=-C_R^E`. The factor cancels in the ratio, so the
correspondence is normalization-independent.

Mechanical deltas (all re-measured this round): payload source 2728 B sha1
`13b61f4d…` -> 2712 B sha1 `21fd9fa454f5c76a229f249ee7ede7473f5cabd7` (-16 B),
with the r1 bytes preserved as `payload_src_r1_pre_f1f2.tex`; CRLF payload
2777 B sha1 `f9a95de8…` -> 2761 B sha1 `7527059210efb5f5af738a30efd5d090a80dbfd9`
(CRLF=47); spliced file 1403723 B sha1 `0bf49ad7…` -> 1403707 B sha1
`ed05c448cbe81952e2105e6a27f358747f6a4420`; POST accounting `1403707 =
1400946 + 2761`, recomputed by slicing; anchor still PRE line 5329 (POST line
5376, payload at POST lines 5329-5375); certificate re-run, CERT PASS, now
with two probes. `gen_payload_250.py` is **unchanged** - it loads the payload
from file and embeds no payload text, so no generator edit was needed. New
files: `patch_payload_250_r2.py`, `payload_src_r1_pre_f1f2.tex`,
`verify_250_r2_output.txt`, `gen_payload_250_r2_output.txt`,
`cert_250_r2_output.txt`, `proposal-r2.md`. No repository file outside this
folder was written; the PRE pin was re-verified after the certificate run.

## Target and status

Problem **F**, `chapters/appH-microscopic-proofs.tex` L5070-5090,
`\label{sec:status-F}`, "Problem F: coefficients \(A,B,C\)". Recorded status
(appH L5073-5077, quoted verbatim by the reviewer): *"Status: OPEN. Priority:
CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. Reduced-scope result:
treating \(G_{\mathrm{eff}}\) as an input leaves F OPEN and does not satisfy
the matrix-derived criterion."*

Original target: compute `A`, `B`, `C` (the `\LUV^4`, `\LUV^2` and
`v^2\ln\LUV` structures of `eq:Geff-structure`) from the matrix theory, with
the gauge-fixed fluctuation, Goldstone, diffeomorphism-ghost and
local-Lorentz-ghost operators and weights, per-sector proper-time limits,
massive threshold functions, the continuation, the finite-counterterm scheme,
and the weighted `a_1` and curvature-linear `a_2`. Completion criterion
(ch17 L723-725): "Problem~F has A,B,C and the sign/scheme dependence of
`G_eff` computed from the specified operators; `G_eff` is not an input."

Dependencies: `ass:emergent-op` (its discharge is *part of* Problem F, ch08
L313-314); `ass:dictionary` (gates any DERIVED label for B or F until Problem
A is, ch17 L671-676); `ass:lorentzian` (Problem E, open). Critical-path order
(ch17 L650-669): D1 -> C -> F -> N -> B -> G; A and E are not placed in that
order (ch17 L671-676).

Why now: item 249's ranked lead (4) routes "derive the `G_eff` sign and the
continuation at the matching site" to chain 5 (`reports/graph/frontier.yaml`,
`post249_note`); scout R10 is the rank-2 route and N6 records that the sign of
induced `G` is unsettled in the verified literature. This is the upstream
gating clause for any DERIVED label on the sign and, unlike the `A,B,C`
values, does not wait on the sector sum. Classification sought:
**PROGRAMME CONDITIONAL**.

## Source reading

**Digest + targeted reads**; no full scan (the package changes no definition,
assumption, scope statement or status passage, so the CLAUDE.md rule 3
triggers do not apply). Read in full this round: `review-r1.md` (14949 B),
`payload_src_r1.tex`, the Problem F ledger block and sector-sum paragraph
(appH L5286-5330), `ch08-heat-kernel.tex` L70-99 (`eq:s-limits` and its
context), this folder's `JOURNAL.md`. Read in full in r1 and unchanged:
`CLAUDE.md`, `verify_250.py`, `gen_payload_250.py`,
`scratch/state-250-intended-edits.py`, ledger item 249, the frontier chain-5
notes, the scout report, `MILESTONE.md` L6-29. Targeted: ch17 L100-260 and
L640-744; appH L5060-5560; ch08 L150-330; appA L155-178. The reviewer's note
that `make_digest --check` prints `DIGEST CURRENT` while `dirty-chapters: yes`
and its `appH` hash is stale was honoured: **no digest hash was relied on**;
the PRE pin and every anchor were re-tallied against the working tree. No
unreadable file.

## Research and reasoning

### Steps 0-1 - conventions and conformal-factor identities (unchanged from r1)

Conventions are internal to the manuscript: signature `(-,+,+,+)`; flat
scaffold `g^{(0)}=\eta` held fixed (`ass:aux-metric`); `g=(1+\sigma/v)^2\eta`
(`eq:repairII-trace`), `\Omega=1+\sigma/v`; `R>0` on spheres (ch17 L231-232);
continuation `S_E=-iS_L` under `t=-i\tau` (appA L162-164), i.e. `S_L=iS_E`,
`e^{iS_L}=e^{-S_E}`, `\mathrm{d}^4x\to-i\,\mathrm{d}^4x_E`,
`\partial_t\to i\,\partial_\tau`.

With `g=\Omega^2\delta`, `R=-6\Delta\Omega/\Omega^3`, so
`\sqrt g\,R=6(\partial\Omega)^2-3\Delta(\Omega^2)`; with
`g_L=\Omega^2\eta_L`, `R_L=-6\Box_L\Omega/\Omega^3` and
`\sqrt{-g_L}=\Omega^4`, so
`\sqrt{-g}\,R_L=6(\partial_L\Omega)^2-3\Box_L(\Omega^2)`
**(F2: no `/v^2` in the Omega-form)**. The `v^2` enters only through
`\partial\Omega=\partial\sigma/v`, i.e.
`6(\partial\Omega)^2=(6/v^2)(\partial\sigma)^2`. The de Sitter case
`\Omega=-1/(Ht)` gives `R_L=+12H^2`, fixing the sign of the convention.
Checks A1, B1-B3, E1-E2, L1-L5; the reviewer's independent finite-difference
Ricci pipeline reproduces all four identities.

### Step 2 - the correspondence rule is pinned (unchanged from r1)

`S_{L,k}=-\mathcal N\int\mathrm{d}^4x_L(\partial_L\sigma)^2` (`lem:msigma`,
`\mathcal N=\operatorname{Tr}\mathbb I`). Under the Step 0 substitutions
`(\partial_L\sigma)^2\to(\partial_E\sigma)^2` and
`\mathrm{d}^4x_L\to-i\,\mathrm{d}^4x_E`, so
`S_{L,k}|_{\mathrm{cont}}=+i\,\mathcal N\int(\partial_E\sigma)^2=i\,S_{E,k}`,
consistent with `S_L=iS_E`; the opposite rule returns the negative of a
positive-definite Euclidean kinetic term. Checks K0, K1, K1b; control K1-ctrl.

### Step 3 - the curvature term forces `C_R^L=-C_R^E` (corrected this round)

Write `S_{L,R}=C_R^L\int\mathrm{d}^4x_L\sqrt{-g}\,R_L`. By Step 1 the density
is `6(\partial_L\Omega)^2-3\Box_L(\Omega^2)`; the second term is a spacetime
total divergence and is dropped under **compact support of `\sigma` and its
derivatives in the spacetime integration region** (hypothesis H9, correctly
re-anchored by F1 - the proper-time window `eq:s-limits` is an `s`-interval
and cannot remove a spacetime divergence). In sigma-form the surviving term is
`C_R^L(6/v^2)\int\mathrm{d}^4x_L(\partial_L\sigma)^2`, and the continuation
gives

```
S_{L,R}|_cont = -i C_R^L (6/v^2) int (d_E sigma)^2,
i S_{E,R}     = +i C_R^E (6/v^2) int (d_E sigma)^2
=>  C_R^L = -C_R^E .
```

Checks K2, K3, K4. Control K2-ctrl: the flipped rule
`S_L|_{\mathrm{cont}}=-iS_E` with the *same* substitution returns
`C_R^L=+C_R^E`, a different answer, so the derivation is not vacuous; K1-ctrl
shows the same flip fails on the microscopic term, which is what makes the
pinning argument work. The `6/v^2` cancels in the ratio, so the correspondence
is normalization-independent; the reviewer's independent symbolic check agrees
and confirms that a measure-only variation does *not* pin the kinetic term.

### Step 4 - the coefficient and the matching

`eq:universal-R` at the common limit pair fixed at appH L5289 gives
`C_R^E=-\sum_s w_s\operatorname{tr}_{V_s}\mathbb I_s(\LUV^2-\mu^2)/(192\pi^2)
=-\mathcal N_0(\LUV^2-\mu^2)/(192\pi^2)`, negative for `\mathcal N_0>0` and
`\mu<\LUV` (`thm:Geff`, `eq:Geff-thm`, thresholds and `a_2` dropped). The
Lorentzian matching `eq:W-EH` *defines* `C_R^L=1/(16\pi G_{\mathrm{eff}})`.
Therefore

```
1/(16 pi G_eff) = N_0 (LUV^2 - mu^2)/(192 pi^2),
G_eff = 12 pi / (N_0 (LUV^2 - mu^2)),
sign(G_eff) = sign(N_0).
```

Checks S1, S2, S3, S3b, S4a-c, S5a-b, S9; controls S4-ctrl, S5-ctrl.
`\mathcal N_0=32` in the conformal-sector truncation (appH L5493) gives
`G_{\mathrm{eff}}=3\pi/(8\LUV^2)` (S4c) - an *input reading* of a displayed
value, not a computation of the sector sum. The two conventions the
manuscript displays are thereby shown to be the forced pair: the Euclidean
`-\tfrac{1}{16\pi G_{\mathrm{eff}}}\int\sqrt g\,R_E` assumed at appH L5295
and the Lorentzian `eq:W-EH` (S9). Not circular: appA's convention is stated
independently and appH's is flagged as an assumption to be checked. The
reviewer's off-default sign chain over
`(N_0,\mu,\LUV,v)\in\{(32,3,5,2),(-7,4,4,3),(1,1,2,1)\}` confirms
`sign(G_eff)=sign(N_0)` throughout, since `\LUV^2-\mu^2>0` in each case.

### Step 5 - `Z` is signature-independent (unchanged from r1)

`Z=2N+Z_{\mathrm{ind}}` with `Z_{\mathrm{ind}}=-3/(4\pi G_{\mathrm{eff}}v^2)`
(ch17 L233-240, `eq:Z-sigma`). The Lorentzian induced term
`+3(\partial\sigma)^2/(8\pi G_{\mathrm{eff}}v^2)` and the continued
Euclidean density `+\tfrac12 Z_{\mathrm{ind}}(\partial_E\sigma)^2` carry the
*same* `Z_{\mathrm{ind}}`, matching the computed Euclidean coefficient
`-N_0\LUV^2/(32\pi^2v^2)` (appH L5507); checks S6a-c, S7, S8. Consequence:
the negative Euclidean `(\partial\sigma)^2` coefficient that motivates the
conformal-factor problem is the Wick image of a *positive* Lorentzian
Einstein-Hilbert coefficient, so no contour choice flips the sign of the
identified `G_{\mathrm{eff}}`.

### Hypothesis class

H1 `ass:emergent-op` (operator built on `g`, not `g^{(0)}`) - retained,
**not** discharged. H2 `ass:dictionary` via the heat-kernel contingency -
retained; gates any DERIVED label (ch17 L671-676). H3 `eq:repairII-trace`
pure-trace truncation. H4 `ass:aux-metric` (used only to read
`\mathcal N_0=32` off appH L5493). H5 one-loop, truncated, unresummed
expansion; universal `a_1` piece only; thresholds, `a_2`, resummation dropped.
H6 conformal sector at `\bar A_\mu=0`, `\bar\Phi=(v+\sigma)\mathbb I`. H7
*item 249's declared `G_{\mathrm{eff}}>0` - the target of this package,
replaced by the conditional derivation above.* H8 `ass:lorentzian` - the
Lorentzian section and signature `(-,+,+,+)` retained, not derived (Problem E
open). **H9 (re-worded by F1): `\sigma` and its derivatives have compact
support in the spacetime integration region, so the spacetime total divergence
`-3\Box_L(\Omega^2)` integrates to zero.** H10 finite-counterterm scheme with
no additional local curvature counterterm `c_R(\mathcal S)` dominating the
`a_1` piece.

### Relation to scout route R10 (bounded)

R10 asks to adopt one of five published contour/continuation prescriptions at
the matching site. Those are gravity-side and address the conformal-factor
problem as a statement about the Euclidean path-integral measure and stability;
the scout records that they "must be transferred, not quoted" and that N6
leaves the sign of induced `G` unsettled. **This package does not adopt,
verify or need any of them**: at the level of the *local* `a_1` coefficient
the sign is fixed by the manuscript's own continuation convention, and Step 5
shows the identification of `G_{\mathrm{eff}}` is insensitive to the contour.
Whether a deformed contour alters the *measure* interpretation, and whether the
induced coefficient is scaffold-gauge dependent (R8 / Vilkovisky-DeWitt), are
untouched and remain open. The five prescriptions were **not independently
verified** (preprint weight; scout Section 6).

### Comparison with the original target

The original sign clause (ch17 L723-725) requires `G_eff` "computed from the
specified operators" and "not an input". This package supplies the continuation
and the sign rule and reduces the sign question to the sign of `\mathcal N_0`;
it does not supply the operators, the sector sum or the scheme. The target is
advanced by one clause and not met.

## Claim classification

| # | Claim | Class |
|---|-------|-------|
| C1 | Conformal-factor identities in both signatures; `R>0` on spheres; de Sitter `R_L=12H^2` | established (symbolic check, reviewer's independent numerical Ricci pipeline, standard differential geometry) |
| C2 | `S_L=iS_E` term by term forces `C_R^L=-C_R^E`; the rule is pinned by `lem:msigma`; normalization-independent | established derivation, conditional on H9 |
| C3 | `C_R^E=-\mathcal N_0(\LUV^2-\mu^2)/(192\pi^2)`, `G_{\mathrm{eff}}=12\pi/(\mathcal N_0(\LUV^2-\mu^2))`, `\operatorname{sign}G_{\mathrm{eff}}=\operatorname{sign}\mathcal N_0` | conditional on H1, H3, H5, H6, H8, H10 |
| C4 | `Z_{\mathrm{ind}}` signature-independent; the ghost sign is not a rotation artefact | established derivation, conditional on C2 |
| C5 | `\mathcal N_0=32` in the conformal-sector truncation | displayed input (appH L5493), not computed here |
| C6 | Full weighted sector sum, `ass:emergent-op`, `ass:dictionary`, `ass:lorentzian`, counterterm scheme, contour/stability question | unresolved |

No claim of a computed `G_{\mathrm{eff}}`, of boundedness, of stability, or of
closure of F or B is made.

## Proposed changes

**One file, one insertion. No deletions, no replacements, no label or status
change, no bibliography change.**

File: `chapters/appH-microscopic-proofs.tex`. Anchor (occurs exactly once,
PRE line 5329, preceded by a CRLF blank line - re-verified this round):

```
\paragraph{Conditional gauge-fixed Hermitian block in the compact
```

The payload goes immediately **before** that anchor, i.e. after the sentence
"Problems~B, C, D, F and~G remain open." that closes the paragraph "Sector
sum: a bound from the universal \(a_1\) piece." (appH L5288-5327). Everything
from the anchor to the end of the file is kept byte-identical, as is everything
before it. Rationale for this anchor rather than the one after appH L5511: the
payload checks the convention *assumed* at L5292-5295 and answers the
missing-data list at L5322-5327, both in the same paragraph block.

Payload source: `payload_src_r1.tex` (**2712 B LF**, sha1
`21fd9fa454f5c76a229f249ee7ede7473f5cabd7`; 2761 B as a CRLF payload, CRLF=47).
The r1 bytes are preserved unchanged in `payload_src_r1_pre_f1f2.tex` (2728 B,
sha1 `13b61f4d5ca3de2c9a3c69fa77be3453752dbff6`). The corrected region is
reproduced in full below (DRAFT, not for integration until this round is
accepted); the unchanged opening and closing sentences are elided and marked.

```latex
% EXCERPT. The full payload text is payload_src_r1.tex (2712 B LF),
% sha1 21fd9fa454f5c76a229f249ee7ede7473f5cabd7, spliced byte-exactly by
% gen_payload_250.py; that file is the authority, not this excerpt.
\paragraph{Continuation sign rule for the induced curvature coefficient (conditional; not closure).}
The convention assumed above is checked here against the continuation of
Appendix~\ref{app:seeley-dewitt}, which adopts \(S_E=-iS_L\) under
\(t=-i\tau\); [...] Applied term by term to the quadratic density the rule is
not free. On the microscopic kinetic term \(-\mathcal N(\partial_L\sigma)^2\)
of Lemma~\ref{lem:msigma} it returns
\(+i\,\mathcal N\int\mathrm{d}^4x_E(\partial_E\sigma)^2\), [...] which pins
the correspondence; the opposite rule \(e^{iS_L}=e^{+S_E}\) would return its
negative. On the
curvature term \(C_R^L\int\mathrm{d}^4x\sqrt{-g}\,R_L\), with
\(\sqrt{-g}\,R_L=6(\partial_L\Omega)^2\) up to the total derivative
\(-3\,\Box_L(\Omega^2)\), dropped under the boundary condition that
\(\sigma\) and its derivatives have compact support in the spacetime
integration region, the same rule returns
\(-i\,C_R^L(6/v^2)\int(\partial_E\sigma)^2\) and therefore forces
\[
  C_R^L=-C_R^E .
\]
With the universal \(a_1\) piece~\eqref{eq:universal-R} at the common
limit pair fixed above, \(C_R^E=-\mathcal N_0(\LUV^2-\mu^2)/(192\pi^2)\)
[...] and
\[
  \frac{1}{16\pi G_{\mathrm{eff}}}=\frac{\mathcal N_0(\LUV^2-\mu^2)}{192\pi^2},
  \qquad
  G_{\mathrm{eff}}=\frac{12\pi}{\mathcal N_0(\LUV^2-\mu^2)} ,
\]
[...] Hence
\(\operatorname{sign}G_{\mathrm{eff}}=\operatorname{sign}\mathcal N_0\)
[...]. The induced coefficient \(Z_{\mathrm{ind}}=-3/(4\pi G_{\mathrm{eff}}v^2)\)
of~\eqref{eq:Z-sigma} is the same in both signatures, so the conformal-factor
sign relative to Lemma~\ref{lem:msigma} belongs to the induced term and is
not an artefact of the rotation. [...] Problem~F remains open and PROGRAMME CONDITIONAL.
```

Labels referenced by the payload (**F3: exactly these 7**, re-censused this
round; each defined exactly once across `chapters/`): `app:seeley-dewitt`,
`lem:msigma` (twice), `eq:universal-R`, `eq:W-EH`, `eq:Z-sigma`,
`ass:emergent-op`, `ass:lorentzian`. Removed from the r1 list: `thm:Geff`
(never referenced by the payload - F3) and `eq:s-limits` (referenced only by
the F1 clause that F1 deletes). **No new label is introduced** (the kit's
`new-label` guard stays at its default and its control fires), so no
duplicate-label risk.

### Stale passages elsewhere - recommended action: none

- ch17 L235-236 ("that sign of \(G_{\mathrm{eff}}\) is a declared condition
  ... not a derived result"): **kept, still accurate** - the derivation is
  conditional and does not compute `\mathcal N_0`.
- appH L5315 ("Positivity of \(G_{\mathrm{eff}}\) requires
  \(\mathcal N_0>0\) in this convention"): **kept** - the new paragraph
  sharpens it to an equality of signs without contradicting it.
- appH L5322-5327 (missing-data list including "the continuation
  convention"): **kept** - the list records what the manuscript does not
  supply for the sector-sum computation; the payload supplies the rule but not
  the sum, so deleting the item would overstate.
- No ch17 edit is proposed: a cross-reference there would touch a
  status-adjacent passage for no mathematical gain.

## Verification scripts

All in `proposals/250-f-conformal-continuation-gsign/`.

| file | bytes | role |
|------|-------|------|
| `verify_250.py` | 18853 | 32 checks + 9 positive controls (unchanged in r2) |
| `verify_250_r2_output.txt` | 4857 | r2 stdout, byte-identical to `verify_250_output.txt` |
| `patch_verify_250.py` / `patch_verify_250_ascii.py` | 6652 / 1403 | r1: anchored patch of the predecessor's file; pure-ASCII repair |
| `patch_payload_250_r2.py` | 4797 | **r2: applies F1+F2, makes the supersession copy** |
| `payload_src_r1.tex` | 2712 | payload source (LF), corrected |
| `payload_src_r1_pre_f1f2.tex` | 2728 | superseded r1 payload bytes, sha1 `13b61f4d…` |
| `gen_payload_250.py` | 3243 | PRE pin, kit guards, canonical splice, POST by slicing (unchanged) |
| `gen_payload_250_r2_output.txt` | 1182 | r2 generator stdout |
| `appH-spliced.tex` | 1403707 | spliced file for the out-of-repo certificate |
| `cert_250_r2_output.txt` | 796 | r2 certificate stdout |
| `trim_proposal_250*.py` | - | r1 size-trim helpers (no mathematics) |

### Reproduction pack

Run from the repository root.

1. `python -I proposals/250-f-conformal-continuation-gsign/verify_250.py`
   Expected: exit **0**; last three lines exactly `SUMMARY: 32 checks, 32
   PASS, 0 FAIL`, `CONTROLS: 9 fired, 0 NOT-FIRED`, `ALL CHECKS PASS; ALL
   CONTROLS FIRE`. Invariants: `K2 solved: C_R^L = [-C_R^E]`; `K2-ctrl solved
   (flipped rule): C_R^L = [C_R^E]`; `G_eff = 12*pi/(LUV**2*N0)`; `Z_ind =
   -LUV**2*N0/(16*pi**2*v**2)`; `L2a de Sitter ... R == 12*H**2: True`. Saved:
   `verify_250_r2_output.txt`.
2. `python -I proposals/250-f-conformal-continuation-gsign/gen_payload_250.py`
   Expected: `PRE pinned: sha1 13063fed2770c2fb4d1c0144194d463a05bfb258
   1400946 B`; `GUARD backslash-survival: CLEAN`; `CTRL-backslash-survival
   FIRED`; `payload guards: CLEAN`; **22** `CTRL-FIRED` lines and no `DEAD`
   (**F4**: r1 stated 21); `INS sha1
   7527059210efb5f5af738a30efd5d090a80dbfd9  2761 B  CRLF=47`; `POST sha1
   ed05c448cbe81952e2105e6a27f358747f6a4420  1403707 B`; `anchor PRE line
   5329, POST line 5376`; `POST recomputed by slicing: 1403707 B = 1400946 B +
   2761 B`; `PAYLOAD OK`. Saved: `gen_payload_250_r2_output.txt`.
3. Compile certificate (out-of-repo scratch; the kit asserts the path is
   outside the repository and removes both scratch trees):
   `python -I scripts/payload_kit.py cert <SCRATCH-OUTSIDE-REPO>
   chapters/appH-microscopic-proofs.tex=proposals/250-f-conformal-continuation-gsign/appH-spliced.tex
   --probe "Continuation sign rule for the induced curvature coefficient"
   --probe "have compact support in the spacetime integration region"`.
   Expected: undefined references 0, multiply defined 0, Overfull hbox above
   2.0pt = 0, both probes found, `git diff --check` rc=0, its injected control
   FIRED, `CERT OK`. This round's run (`cert_250_r2_output.txt`): 591 pages,
   undefined refs and citations 0, multiply defined 0, Overfull total 0 and
   >2.0pt 0 / max 0.000pt, both probes 1, `git diff --check` rc=0 with its
   control FIRED, scratch trees removed, `CERT PASS`, exit 0. The second probe
   is new in r2 and proves the F1 replacement text reaches the PDF.

Parameter coverage (verify-pack lesson, item 117): the sign checks run over
the whole stated range, not a positive default only - `\mathcal N_0>0` (S4a)
and `\mathcal N_0<0` (S4b), `\mu` retained via `\LUV^2=\mu^2+\delta`,
`\delta>0` (S3b), and the no-flip rule (S5a) - so a sign error in the
correspondence cannot hide behind a favourable default. The reviewer's
independent off-default chain over three `(N_0,\mu,\LUV,v)` triples agrees.

## Decisions Taken

- **D1 - continuation convention.** Used the manuscript's own convention
  (`app:seeley-dewitt`, `S_E=-iS_L`) rather than importing a scout
  prescription: appA states it independently, appH L5292-5293 asks for the
  check against it, and the scout records that the five are gravity-side and
  must be transferred, not quoted. Rejected: importing one - an external,
  unverified input that would make the sign depend on a choice the manuscript
  has not made.
- **D2 - insertion point.** Before the anchor at PRE line 5329, adjacent to
  the convention assumption (L5292-5295) and the missing-data list
  (L5322-5327). Rejected: the L5513 anchor, also unique and valid, weaker
  adjacency.
- **D3 - no new equation label.** Minimal text; keeps the `new-label` guard at
  its default.
- **D4 - K2-ctrl repaired.** The predecessor's flipped control varied the
  *measure* factor while keeping the right-hand side `-iS_{E,R}`; the measure
  factor and the `(∂_Lσ)²→-(∂_Eσ)²` cancellation go together, so that variant
  is algebraically identical to the pinned rule. As written it returned
  `C_R^L=-C_R^E`, the control would not have fired and the script would have
  exited 1. It now flips the *rule* and must return `C_R^L=+C_R^E`; the
  reviewer confirmed non-vacuity independently.
- **D5 - S4b sign bug fixed.** `Geff.subs(N0, -N0n)` with `N0n` declared
  negative evaluates to a *positive* `G_{\mathrm{eff}}`, so `is_negative is
  True` could never pass. Corrected to `Geff.subs(N0, N0n)`.
- **D6 - dropped the old `ctrlS4`.** It re-tested a cancellation S5 already
  reproduces and could not distinguish a wrong rule; replaced by the genuine
  no-flip control S5-ctrl.
- **D7 - pure ASCII.** A printed check name carried non-ASCII characters and
  aborted under `python -I` (which ignores `PYTHONIOENCODING`) on a cp1252
  console. Rewritten in ASCII; mathematics unchanged.
- **D8 - classification.** PROGRAMME CONDITIONAL, no label change: a DERIVED
  label would still invoke `ass:dictionary` and is gated on Problem A (ch17
  L671-676); `ass:emergent-op` is also undischarged.
- **D9 - no ch17 edit.** See "Stale passages elsewhere".
- **D10 (new, F1) - drop the `eq:s-limits` reference rather than re-anchor
  it.** The reviewer offered two legal options: delete the `\eqref` from the
  boundary clause, or re-anchor it at the limit-pair sentence. I chose
  deletion. (i) It is the strictly minimal edit and adopts the gatekeeper's
  own verified snippet verbatim, minimising r2 re-verification. (ii)
  Re-anchoring would attach an `s`-interval label (`s_min=\LUV^{-2}`,
  `s_max=\mu^{-2}`, ch08 L83-86) to a `(\LUV,\mu)` pair - a milder instance of
  the same geographic mislocation F1 objects to - and the payload's formula
  already displays `(\LUV^2-\mu^2)` explicitly, so nothing is lost. (iii) The
  label stays defined once in `chapters/`, so no undefined-reference risk
  arises, and the certificate confirms 0 undefined references. Rejected:
  re-anchoring at the limit-pair sentence.
- **D11 (new, size).** r1 was trimmed to the orchestrator's 25 KB cap by
  removing a payload duplicated in full. r2 must additionally carry the
  required revision-note section and be self-contained. I kept the cap as a
  target for the unchanged material and accepted the revision note and the
  re-stated derivation on top of it, rather than dropping the hypothesis
  class, the claim table or the reproduction-pack expected outputs to hit the
  number. Final size is stated in the JOURNAL.

## Milestone assessment

**Candidate trigger 1** (MILESTONE.md L10-15), bounded: the package derives -
rather than assumes - the continuation-convention clause of Problem F's
missing-step list (appH L5322-5327), a remaining step for a problem required
by the current Chapter 17 criterion. The bound is explicit: one of the five
clauses. The other four (operators and weights, per-sector limits, thresholds,
finite-counterterm scheme), the `A,B,C` values and `ass:emergent-op` remain
open. The gatekeeper recorded MILESTONE: none for r1; r2 changes no substance,
so the assessment is unchanged.

**Trigger 3 does not apply.** No merged or accepted claim is wrong: the
manuscript's two displayed conventions were already mutually consistent and the
derivation confirms them; ch17 L235-236 and appH L5315 remain accurate. The
two r1 payload errors were in proposed text that was never integrated, and
both are corrected here. Triggers 2, 4 and 5 do not apply.

## Status-label recommendation

Critical-path set re-derived from ch17 L650-669 and the problem-ledger
appendix: **A, B, C, D1, E, F, G-derived, N** (H, I, J optional within their
stated scopes). No discrepancy found between the Chapter 17 criterion and the
ledger for these entries. **Affected labels: none.** Problem F stays OPEN /
CRITICAL PATH / PROGRAMME CONDITIONAL; Problem B stays OPEN; Problem A stays
as recorded.

## Author decision needed

None.

## Remaining open step

To close the sign clause: evaluate
`\mathcal N_0=\sum_s w_s\operatorname{tr}_{V_s}\mathbb I_s` for the full field
content - gauge-fixed fluctuation, Goldstone, diffeomorphism-ghost and
local-Lorentz-ghost operators and weights, per-sector proper-time limits and
massive threshold functions - and fix the finite-counterterm scheme
`c_R(\mathcal S)`, so that `\operatorname{sign}\mathcal N_0` is computed rather
than read from the conformal-sector truncation. This is the reviewer's ranked
avenue (1) and the upstream gating step on the critical path D1 -> C -> F: with
the continuation result now fixed, the remaining work is purely sector data.
To close Problem F at all: discharge `ass:emergent-op`, compute `A`, `B`, `C`
(`eq:Geff-structure`) and address the non-local/contour structure Steps 2-5
deliberately exclude. For a DERIVED label: Problem A (`ass:dictionary`).

## Special instructions for the gatekeeper

1. **Re-derive Step 3 independently.** The load-bearing equation is
   `C_R^L=-C_R^E`. Check the measure factor `\mathrm{d}^4x_L\to-i\,
   \mathrm{d}^4x_E`, the substitution `(\partial_L\sigma)^2\to(\partial_E
   \sigma)^2` and the dropping of `-3\Box_L(\Omega^2)`. A sign slip in any of
   the three flips the conclusion.
2. **Check the two corrections specifically.** F2: the Omega-form identity
   must carry no `/v^2`, and `6/v^2` must appear exactly once, in the
   sigma-form at L17. F1: the boundary clause must not mention the proper-time
   window and the payload must contain no `eq:s-limits` reference. Both are
   asserted by `patch_payload_250_r2.py` post-conditions and confirmed by the
   certificate's second probe.
3. **Do not assert** that `G_{\mathrm{eff}}` is computed, that Problem F or B
   is closed, that `ass:emergent-op` is discharged, or that the sign is
   unconditional. The payload's scope sentence is the boundary.
4. **Do not assert** that the scout's five contour prescriptions are
   addressed, refuted or unnecessary. Step 5 only shows the *identification*
   of `G_{\mathrm{eff}}` is contour-insensitive at the local `a_1` level.
5. **Re-check the repaired controls** (D4, D5) and the dropped one (D6):
   `verify_250.py` as delivered by the predecessor would have exited 1.
   Confirm K2-ctrl is not vacuous by flipping the rule back.
6. **Supersession audit.** `payload_src_r1_pre_f1f2.tex` must be byte-identical
   to the r1 payload (sha1 `13b61f4d5ca3de2c9a3c69fa77be3453752dbff6`, 2728
   B); `patch_payload_250_r2.py` refuses to run if the target exists, so the
   copy cannot be silently overwritten.
7. **Anchor re-check at integration time.** PRE is pinned to sha1
   `13063fed2770c2fb4d1c0144194d463a05bfb258`, 1400946 B, re-verified after
   this round's certificate run. `gen_payload_250.py` asserts the pin and
   fails loudly rather than splicing into a changed file.
8. Integrate the payload **without** any change to ch17 L235-236, appH L5315
   or appH L5322-5327, and without any status, priority or completion-label
   edit.