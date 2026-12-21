# Proposal 250-f-conformal-continuation-gsign, round 1

Target: Problem F (`sec:status-F`), the sign of the conformally continued
induced gravitational coefficient. Route: scout R10 / field fact N6
(`reports/sme-scout-20261221-1140.md`); item 249 follow-up lead (4); item 249
hypothesis H7.

## Result

The Euclidean-to-Lorentzian sign correspondence for the induced curvature
coefficient is **derived**, not assumed:

1. The manuscript's own continuation convention (`app:seeley-dewitt`,
   `S_E=-iS_L` under `t=-i\tau`) applied **term by term** to the quadratic
   density forces `C_R^L = -C_R^E`. The rule is *pinned*, not chosen: applied
   to the microscopic kinetic term `-N(\partial_L\sigma)^2` of `lem:msigma`
   it returns the positive-definite Euclidean term
   `+iN\int(\partial_E\sigma)^2`; the opposite rule `e^{iS_L}=e^{+S_E}`
   returns its negative.
2. With the universal `a_1` coefficient
   `C_R^E = -\mathcal N_0(\LUV^2-\mu^2)/(192\pi^2)` and the Lorentzian
   matching `eq:W-EH`, this gives
   `1/(16\pi G_{\mathrm{eff}}) = \mathcal N_0(\LUV^2-\mu^2)/(192\pi^2)` and
   `G_{\mathrm{eff}} = 12\pi/(\mathcal N_0(\LUV^2-\mu^2))`, hence
   `\operatorname{sign}G_{\mathrm{eff}} = \operatorname{sign}\mathcal N_0`.
   The declared condition `G_{\mathrm{eff}}>0` (ch17 L235-236; item 249 H7)
   is replaced by a conditional derivation whose only sign input is the sign
   of the weighted sector trace.
3. `Z_{\mathrm{ind}} = -3/(4\pi G_{\mathrm{eff}}v^2)` is **signature-independent**,
   so the conformal-factor (ghost) sign relative to `lem:msigma` belongs to
   the induced term and is not an artefact of the rotation.

The package also **performs the check the manuscript explicitly requests** at
appH L5292-5293 ("Assume, as a convention to be checked against the
continuation of Appendix~\ref{app:seeley-dewitt} ...") and answers one of the
five items in the missing-data list at appH L5322-5327 ("and the continuation
convention").

**Not** derived: a value of `G_{\mathrm{eff}}`; the weighted sector sum or
`\mathcal N_0` for the full field content; the finite-counterterm scheme;
`ass:emergent-op`; `ass:dictionary`; the Lorentzian signature; the
contour/stability question behind the scout's five prescriptions.
Classification: **PROGRAMME CONDITIONAL**. No status, priority or completion
label is changed. Problems F and B remain open.

## Target and status

Problem **F**, `chapters/appH-microscopic-proofs.tex` L5070-5090,
`\label{sec:status-F}`, "Problem F: coefficients \(A,B,C\)". Recorded status
(appH L5073-5090): **OPEN**, priority **CRITICAL PATH**, completion
**PROGRAMME CONDITIONAL**, with "treating `G_eff` as an input leaves F OPEN
and does not satisfy the matrix-derived criterion."

Original target: compute `A`, `B`, `C` (the `\LUV^4`, `\LUV^2` and
`v^2\ln\LUV` structures of `eq:Geff-structure`) from the matrix theory, with
the gauge-fixed fluctuation, Goldstone, diffeomorphism-ghost and
local-Lorentz-ghost operators and weights, per-sector proper-time limits,
massive threshold functions, the continuation, the finite-counterterm scheme,
and the weighted `a_1` and curvature-linear `a_2` (appH L5083-5090).
Completion criterion (ch17 L723-725): "Problem F has A,B,C and the
sign/scheme dependence of `G_eff` computed from the specified operators;
`G_eff` is not an input."

Dependencies: `ass:emergent-op` (its discharge is *part of* Problem F, ch08
L313-314); `ass:dictionary` (gates any DERIVED label for B or F until Problem
A is, ch17 L671-676); `ass:lorentzian` (Problem E, open). Critical-path order
(ch17 L650-669): D1 -> C -> F -> N -> B -> G; A and E are not placed in that
order (ch17 L671-676).

Why now (derivation-first): item 249's gatekeeper-ranked lead (4) routes
"derive the `G_eff` sign and the continuation at the matching site" to chain 5
(`reports/graph/frontier.yaml`, `post249_note`); scout R10 is the rank-2 route
and N6 records that the sign of induced `G` is unsettled in the verified
literature. This is the upstream gating clause for any DERIVED label on the
sign and, unlike the `A,B,C` values, does not wait on the sector sum.
Classification sought: **PROGRAMME CONDITIONAL**.

## Source reading

**Digest + targeted reads**; no full scan (the package changes no definition,
assumption, scope statement or status passage, so the CLAUDE.md rule 3
triggers do not apply). Read in full: `CLAUDE.md`, `verify_250.py`,
`scratch/state-250-intended-edits.py`, ledger item 249, the frontier chain-5
notes, the scout report (R10, N-facts, ranking), `MILESTONE.md` L6-29.
Targeted: ch17 L100-260 and L640-744; appH L5060-5560; ch08 L150-330; appA
L155-178; item 249 `proposal-r2.md` L215-330. No anchor was taken from
`scratch/digest.md`; every anchor below was re-counted in the current tree.
No unreadable file.

## Research and reasoning

### Step 0-1 - conventions and conformal-factor identities

All conventions are internal to the manuscript: signature `(-,+,+,+)`; flat
scaffold `g^{(0)}=\eta` held fixed (`ass:aux-metric`); `g=(1+\sigma/v)^2\eta`
(`eq:repairII-trace`), `\Omega=1+\sigma/v`; `R>0` on spheres (ch17
L231-232); continuation `S_E=-iS_L` under `t=-i\tau` (appA L162-164), i.e.
`S_L=iS_E`, `e^{iS_L}=e^{-S_E}`, `\mathrm{d}^4x\to-i\,\mathrm{d}^4x_E`,
`\partial_t\to i\,\partial_\tau`; proper-time window
`s\in[\LUV^{-2},\mu^{-2}]` (`eq:s-limits`).

With `g=\Omega^2\delta`, `R=-6\Delta\Omega/\Omega^3`, so
`\sqrt g\,R=6(\partial\Omega)^2-3\Delta(\Omega^2)`; with
`g_L=\Omega^2\eta_L`, `R_L=-6\Box_L\Omega/\Omega^3` and
`\sqrt{-g_L}=\Omega^4`, so `\sqrt{-g}\,R_L=6(\partial_L\Omega)^2-3\Box_L(\Omega^2)`.
The de Sitter case `\Omega=-1/(Ht)` gives `R_L=+12H^2`, fixing the sign of
the convention. Symbolic checks A1, B1-B3, E1-E2, L1-L5.

### Step 2 - the correspondence rule is pinned by the microscopic term

`S_{L,k}=-\mathcal N\int\mathrm{d}^4x_L(\partial_L\sigma)^2` (`lem:msigma`,
`\mathcal N=\operatorname{Tr}\mathbb I`). Under the Step 0 substitutions
`(\partial_L\sigma)^2\to(\partial_E\sigma)^2` and
`\mathrm{d}^4x_L\to-i\,\mathrm{d}^4x_E`, so
`S_{L,k}|_{\mathrm{cont}}=+i\,\mathcal N\int(\partial_E\sigma)^2=i\,S_{E,k}`
with `S_{E,k}=+\mathcal N\int(\partial_E\sigma)^2`, consistent with
`S_L=iS_E`; the opposite rule returns the negative of a positive-definite
Euclidean kinetic term. Checks K0, K1, K1b; control K1-ctrl.

### Step 3 - the curvature term forces `C_R^L=-C_R^E`

Write `S_{L,R}=C_R^L\int\mathrm{d}^4x_L\sqrt{-g}\,R_L`. Dropping the total
derivative `-3C_R^L\int\Box_L(\Omega^2)` under the boundary condition
`\sigma,\partial\sigma\to0` on the boundary of the proper-time window
(hypothesis H9), Step 1 gives
`S_{L,R}|_{\mathrm{cont}}=-i\,C_R^L(6/v^2)\int(\partial_E\sigma)^2`, while
`iS_{E,R}=+i\,C_R^E(6/v^2)\int(\partial_E\sigma)^2`. Equating:

```
C_R^L = -C_R^E .
```

Checks K2, K3, K4. Control K2-ctrl: the flipped rule
`S_L|_{\mathrm{cont}}=-iS_E` with the *same* substitution returns
`C_R^L=+C_R^E`, a different answer, so the derivation is not vacuous; K1-ctrl
shows the same flip fails on the microscopic term, which is what makes the
pinning argument work.

### Step 4 - the coefficient and the matching

`eq:universal-R` at a common limit pair gives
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
independently and appH's is flagged as an assumption to be checked.

### Step 5 - `Z` is signature-independent

`Z=2N+Z_{\mathrm{ind}}` with `Z_{\mathrm{ind}}=-3/(4\pi G_{\mathrm{eff}}v^2)`
(ch17 L233-240, `eq:Z-sigma`). The Lorentzian induced term
`+3(\partial\sigma)^2/(8\pi G_{\mathrm{eff}}v^2)` and the continued
Euclidean density `+\tfrac12 Z_{\mathrm{ind}}(\partial_E\sigma)^2` carry
the *same* `Z_{\mathrm{ind}}`, matching the computed Euclidean coefficient
`-N_0\LUV^2/(32\pi^2v^2)` (appH L5507); checks S6a-c, S7, S8. Consequence:
the negative Euclidean `(\partial\sigma)^2` coefficient that motivates the
conformal-factor problem is the Wick image of a *positive* Lorentzian
Einstein-Hilbert coefficient, so no contour choice flips the sign of the
identified `G_{\mathrm{eff}}`.

### Hypothesis class

H1 `ass:emergent-op` (operator built on `g`, not `g^{(0)}`) - retained from
item 249, **not** discharged. H2 `ass:dictionary` via the heat-kernel
contingency - retained; gates any DERIVED label (ch17 L671-676). H3
`eq:repairII-trace` pure-trace truncation. H4 `ass:aux-metric` (used only to
read `\mathcal N_0=32` off appH L5493). H5 one-loop, truncated, unresummed
expansion; universal `a_1` piece only; thresholds, `a_2`, resummation
dropped. H6 conformal sector at `\bar A_\mu=0`,
`\bar\Phi=(v+\sigma)\mathbb I`. H7 *item 249's declared `G_{\mathrm{eff}}>0` -
the target of this package, replaced by the conditional derivation above.*
New: H8 `ass:lorentzian` - the Lorentzian section and signature `(-,+,+,+)`
retained, not derived (Problem E open). H9 boundary condition for the total
derivative `-3\Box_L(\Omega^2)`. H10 finite-counterterm scheme with no
additional local curvature counterterm `c_R(\mathcal S)` dominating the `a_1`
piece.

### Relation to scout route R10 (bounded)

R10 asks to adopt one of five published contour/continuation prescriptions at
the matching site. Those are gravity-side and address the conformal-factor
problem as a statement about the Euclidean path-integral measure and
stability; the scout records that they "must be transferred, not quoted" and
that N6 leaves the sign of induced `G` unsettled. **This package does not
adopt, verify or need any of them**: at the level of the *local* `a_1`
coefficient the sign is fixed by the manuscript's own continuation
convention, and Step 5 shows the identification of `G_{\mathrm{eff}}` is
insensitive to the contour. Whether a deformed contour alters the *measure*
interpretation, and whether the induced coefficient is scaffold-gauge
dependent (R8 / Vilkovisky-DeWitt), are untouched and remain open. The five
prescriptions were **not independently verified** (preprint weight; scout
Section 6).

### Comparison with the original target

The original sign clause (ch17 L723-725) requires `G_eff` "computed from the
specified operators" and "not an input". This package supplies the continuation
and the sign rule and reduces the sign question to the sign of `\mathcal N_0`;
it does not supply the operators, the sector sum or the scheme. The target is
advanced by one clause and not met.

## Claim classification

| # | Claim | Class |
|---|-------|-------|
| C1 | Conformal-factor identities in both signatures; `R>0` on spheres; de Sitter `R_L=12H^2` | established (symbolic check + standard differential geometry) |
| C2 | `S_L=iS_E` term by term forces `C_R^L=-C_R^E`; the rule is pinned by `lem:msigma` | established derivation, conditional on H9 |
| C3 | `C_R^E=-\mathcal N_0(\LUV^2-\mu^2)/(192\pi^2)`, `G_{\mathrm{eff}}=12\pi/(\mathcal N_0(\LUV^2-\mu^2))`, `\operatorname{sign}G_{\mathrm{eff}}=\operatorname{sign}\mathcal N_0` | conditional on H1, H3, H5, H6, H8, H10 |
| C4 | `Z_{\mathrm{ind}}` signature-independent; the ghost sign is not a rotation artefact | established derivation, conditional on C2 |
| C5 | `\mathcal N_0=32` in the conformal-sector truncation | displayed input (appH L5493), not computed here |
| C6 | Full weighted sector sum, `ass:emergent-op`, `ass:dictionary`, `ass:lorentzian`, counterterm scheme, contour/stability question | unresolved |

No claim of a computed `G_{\mathrm{eff}}`, of boundedness, of stability, or
of closure of F or B is made.

## Proposed changes

**One file, one insertion. No deletions, no replacements, no label or status
change, no bibliography change.**

File: `chapters/appH-microscopic-proofs.tex`. Anchor (occurs exactly once,
PRE line 5329, preceded by a CRLF blank line):

```
\paragraph{Conditional gauge-fixed Hermitian block in the compact
```

The payload goes immediately **before** that anchor, i.e. after the sentence
"Problems~B, C, D, F and~G remain open." that closes the paragraph "Sector
sum: a bound from the universal \(a_1\) piece." (appH L5288-5327). Everything
from the anchor to the end of the file is kept byte-identical, as is
everything before it. Rationale for this anchor rather than the one after
appH L5511: the payload checks the convention *assumed* at L5292-5295 and
answers the missing-data list at L5322-5327, both in the same paragraph block.

Payload source: `payload_src_r1.tex` (2728 B LF; 2777 B as a CRLF payload,
47 CRLF). Excerpt below (DRAFT, not for integration until this round is accepted):

```latex
% EXCERPT. The full payload text is payload_src_r1.tex (2728 B LF),
% sha1 13b61f4d5ca3de2c9a3c69fa77be3453752dbff6, spliced byte-exactly by gen_payload_250.py; that file is the
% authority, not this excerpt.
\paragraph{Continuation sign rule for the induced curvature coefficient (conditional; not closure).}
The convention assumed above is checked here against the continuation of
Appendix~\ref{app:seeley-dewitt}, which adopts \(S_E=-iS_L\) under
\(t=-i\tau\); hence \(S_L=iS_E\), \(e^{iS_L}=e^{-S_E}\),
\(\mathrm{d}^4x\to-i\,\mathrm{d}^4x_E\) and
\(\partial_t\to i\,\partial_\tau\). [...]
With the universal \(a_1\) piece~\eqref{eq:universal-R} [...],
\(C_R^E=-\mathcal N_0(\LUV^2-\mu^2)/(192\pi^2)\) [...], so the
Euclidean convention assumed above and the Lorentzian
matching~\eqref{eq:W-EH} are the pair \(C_R^L=-C_R^E\) rather than an
independent choice, and
\[
  \frac{1}{16\pi G_{\mathrm{eff}}}=\frac{\mathcal N_0(\LUV^2-\mu^2)}{192\pi^2},
  \qquad
  G_{\mathrm{eff}}=\frac{12\pi}{\mathcal N_0(\LUV^2-\mu^2)} ,
\]
in agreement with the bound above. Hence
\(\operatorname{sign}G_{\mathrm{eff}}=\operatorname{sign}\mathcal N_0\)
[...]. The induced coefficient \(Z_{\mathrm{ind}}=-3/(4\pi G_{\mathrm{eff}}v^2)\)
of~\eqref{eq:Z-sigma} is the same in both signatures, so the conformal-factor
sign relative to Lemma~\ref{lem:msigma} belongs to the induced term and is
not an artefact of the rotation. [...] Problem~F remains open and PROGRAMME CONDITIONAL.
```

Labels referenced (each verified to exist exactly once by
`scripts/label_index.py` and a direct label census): `app:seeley-dewitt`,
`lem:msigma`, `eq:s-limits`, `eq:universal-R`, `thm:Geff`, `eq:W-EH`,
`eq:Z-sigma`, `ass:emergent-op`, `ass:lorentzian`. **No new label is
introduced** (the kit's `new-label` guard stays at its default), so no
duplicate-label risk.

### Stale passages elsewhere - recommended action: none

- ch17 L235-236, "that sign of \(G_{\mathrm{eff}}\) is a declared condition
  (Chapter~8, Problem~F), not a derived result": **kept, still accurate** -
  the derivation is conditional on H1-H6 and H8-H10 and does not compute
  `\mathcal N_0`.
- appH L5315, "Positivity of \(G_{\mathrm{eff}}\) requires \(\mathcal N_0>0\)
  in this convention": **kept** - the new paragraph sharpens it to an equality
  of signs without contradicting it.
- appH L5322-5327, the missing-data list including "the continuation
  convention": **kept** - the list records what the manuscript does not supply
  for the sector-sum computation; the payload supplies the continuation rule
  but not the sector sum, so deleting the item would overstate.
- No ch17 edit is proposed: a cross-reference there would touch a
  status-adjacent passage for no mathematical gain.

## Verification scripts

All in `proposals/250-f-conformal-continuation-gsign/`.

| file | bytes | role |
|------|-------|------|
| `verify_250.py` | 18853 | sympy verification, 32 checks + 9 positive controls |
| `verify_250_output.txt` | 4857 | saved stdout of the green run |
| `patch_verify_250.py` | 6652 | byte-exact patch of the predecessor's file (5 anchored edits, each asserted once) |
| `patch_verify_250_ascii.py` | 1403 | second patch: pure-ASCII file (defect found on the first run) |
| `gen_payload_250.py` | 3243 | pins PRE, loads the payload, kit guards, canonical splice, POST by slicing |
| `payload_src_r1.tex` | 2728 | payload source (LF) |
| `appH-spliced.tex` | 1403723 | spliced file for the out-of-repo compile certificate |

Size-trim helpers `trim_proposal_250{,_b,_c}.py` (anchored, self-guarded)
only compressed this file under the 25 KB cap; no mathematics or payload text
changed.

### Reproduction pack

Run from the repository root.

1. `python -I proposals/250-f-conformal-continuation-gsign/verify_250.py`
   Expected: exit code **0**; last three lines exactly `SUMMARY: 32 checks,
   32 PASS, 0 FAIL`, `CONTROLS: 9 fired, 0 NOT-FIRED`, `ALL CHECKS PASS; ALL
   CONTROLS FIRE`. Invariants that must appear: `K2 solved: C_R^L = [-C_R^E]`;
   `K2-ctrl solved (flipped rule): C_R^L = [C_R^E]`;
   `G_eff = 12*pi/(LUV**2*N0)`; `Z_ind = -LUV**2*N0/(16*pi**2*v**2)`;
   `L2a de Sitter ... R == 12*H**2: True`. Saved stdout:
   `verify_250_output.txt`.
2. `python -I proposals/250-f-conformal-continuation-gsign/gen_payload_250.py`
   Expected: `PRE pinned: sha1 13063fed2770c2fb4d1c0144194d463a05bfb258
   1400946 B`; `GUARD backslash-survival: CLEAN`; `CTRL-backslash-survival
   FIRED`; `payload guards: CLEAN`; 21 `CTRL-FIRED` lines and no `DEAD`;
   `INS sha1 f9a95de88184dd622bcda9b9e1ad6f94f67226fc  2777 B  CRLF=47`;
   `POST sha1 0bf49ad74c527e9a8bd79f1fd5061828cc1721a3  1403723 B`; `anchor
   PRE line 5329, POST line 5376`; `POST recomputed by slicing: 1403723 B =
   1400946 B + 2777 B`; `PAYLOAD OK`.
3. Compile certificate (out-of-repo scratch; the kit asserts the path is
   outside the repository and removes both scratch trees):
   `python scripts/payload_kit.py cert <SCRATCH-OUTSIDE-REPO>
   chapters/appH-microscopic-proofs.tex=proposals/250-f-conformal-continuation-gsign/appH-spliced.tex
   --probe "Continuation sign rule for the induced curvature coefficient"`.
   Expected: undefined references 0, multiply defined 0, Overfull hbox above
   2.0pt = 0, the probe found, `git diff --check` rc=0, its injected control
   FIRED, `CERT OK`. This round's run (`cert_250_output.txt`): 591 pages,
   undefined refs and citations 0, multiply defined 0, Overfull total 0 and
   >2.0pt 0, probe 1, `git diff --check` rc=0 with its control FIRED,
   scratch trees removed, `CERT PASS`, exit 0.

Parameter coverage (verify-pack lesson, item 117): the sign checks run over
the whole stated range, not a positive default only - `\mathcal N_0>0` (S4a)
and `\mathcal N_0<0` (S4b), `\mu` retained via `\LUV^2=\mu^2+\delta`,
`\delta>0` (S3b), and the no-flip rule (S5a) - so a sign error in the
correspondence cannot hide behind a favourable default.

## Decisions Taken

- **D1 - continuation convention.** Used the manuscript's own convention
  (`app:seeley-dewitt`, `S_E=-iS_L`) rather than importing a scout
  prescription. Reason: appA states the convention independently, appH
  L5292-5293 asks for the check against it, and the scout records that the
  five are gravity-side and must be transferred, not quoted. Rejected:
  importing one - an external, unverified input, and it would make the sign
  depend on a choice the manuscript has not made.
- **D2 - insertion point.** Before the anchor at PRE line 5329 (end of the
  "Sector sum: a bound from the universal \(a_1\) piece" paragraph) rather
  than after appH L5511. Rejected alternative: the L5513 anchor, also unique
  and valid, weaker adjacency.
- **D3 - no new equation label.** Minimal text; nothing else cites the
  relation yet; keeps the `new-label` guard at its default.
- **D4 - K2-ctrl repaired, not merely adopted.** The predecessor's flipped
  control varied the *measure* factor (`\mathrm{d}^4x_L\to+i\,
  \mathrm{d}^4x_E`) while keeping the right-hand side `-iS_{E,R}`; the
  measure factor and the `(\partial_L\sigma)^2\to-(\partial_E\sigma)^2`
  cancellation go together, so that variant is algebraically identical to the
  pinned rule. As written it returned `C_R^L=-C_R^E`, the control would not
  have fired and the script would have exited 1. It now flips the *rule*
  (`S_L|_{\mathrm{cont}}=-iS_E`) with the standard substitution and must
  return `C_R^L=+C_R^E`.
- **D5 - S4b sign bug fixed.** `Geff.subs(N0, -N0n)` with `N0n` declared
  negative evaluates to a *positive* `G_{\mathrm{eff}}`, so `is_negative is
  True` could never pass. Corrected to `Geff.subs(N0, N0n)`, as recorded in
  `scratch/state-250-intended-edits.py` addition B.
- **D6 - dropped the old `ctrlS4`.** It tested a cancellation that re-tested
  the value S5 already reproduces and could not distinguish a wrong rule;
  replaced by the genuine no-flip control S5-ctrl.
- **D7 - pure ASCII.** The `L3` check name carried U+03A9 and U+03B7 inside a
  printed string; under `python -I` (which ignores `PYTHONIOENCODING`) the
  first run aborted at line 208 with `UnicodeEncodeError` on a cp1252
  console. Rewritten in ASCII; mathematics unchanged.
- **D8 - classification.** PROGRAMME CONDITIONAL, no label change. A DERIVED
  label for the sign would still invoke `ass:dictionary` and is gated on
  Problem A (ch17 L671-676); `ass:emergent-op` is also undischarged.
- **D9 - no ch17 edit.** See "Stale passages elsewhere".

## Milestone assessment

**Candidate trigger 1** (MILESTONE.md L10-15), in a bounded form: the package
derives - rather than assumes - the continuation-convention clause of
Problem F's missing-step list (appH L5322-5327), a remaining step for a
problem required by the current Chapter 17 criterion. The bound is explicit:
one of the five clauses of F's missing step. The other four (operators and
weights, per-sector limits, thresholds, finite-counterterm scheme), the
`A,B,C` values and `ass:emergent-op` remain open. The gatekeeper decides.

**Trigger 3 does not apply.** No merged or accepted claim is found to be
wrong: the manuscript's two displayed conventions were already mutually
consistent and the derivation confirms them; ch17 L235-236 and appH L5315
remain accurate as written. Triggers 2, 4 and 5 do not apply (no no-go, no
status proposal, no structural change).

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
`\mathcal N_0=\sum_s w_s\operatorname{tr}_{V_s}\mathbb I_s` for the full
field content - gauge-fixed fluctuation, Goldstone, diffeomorphism-ghost and
local-Lorentz-ghost operators and weights, per-sector proper-time limits and
massive threshold functions - and fix the finite-counterterm scheme
`c_R(\mathcal S)`, so that `\operatorname{sign}\mathcal N_0` is computed
rather than read from the conformal-sector truncation. To close Problem F at
all: discharge `ass:emergent-op`, compute `A`, `B`, `C` (`eq:Geff-structure`)
and address the non-local/contour structure Steps 2-5 deliberately exclude.
For a DERIVED label: Problem A (`ass:dictionary`).

## Special instructions for the gatekeeper

1. **Re-derive Step 3 independently.** The load-bearing equation is
   `C_R^L=-C_R^E`. Check the measure factor `\mathrm{d}^4x_L\to-i\,
   \mathrm{d}^4x_E`, the substitution `(\partial_L\sigma)^2\to(\partial_E
   \sigma)^2` and the dropping of `-3\Box_L(\Omega^2)`. A sign slip in any of
   the three flips the conclusion.
2. **Do not assert** that `G_{\mathrm{eff}}` is computed, that Problem F or B
   is closed, that `ass:emergent-op` is discharged, or that the sign is
   unconditional. The payload's own scope sentence is the boundary.
3. **Do not assert** that the scout's five contour prescriptions are
   addressed, refuted or unnecessary. Step 5 only shows the *identification*
   of `G_{\mathrm{eff}}` is contour-insensitive at the local `a_1` level; the
   measure/stability question is untouched.
4. **Re-check the repaired controls** (D4, D5) and the dropped one (D6):
   `verify_250.py` as delivered by the predecessor would have exited 1
   (K2-ctrl would not fire; S4b could not pass). Confirm the repaired K2-ctrl
   is not vacuous by flipping the rule back.
5. **Run the compile certificate** out-of-repo (reproduction pack step 3) and
   confirm zero Overfull `\hbox` above 2pt; the payload obeys the
   right-margin rule (long expressions are displays).
6. **Anchor re-check at integration time.** PRE is pinned to sha1
   `13063fed2770c2fb4d1c0144194d463a05bfb258`, 1400946 B, re-verified
   after the certificate run. `gen_payload_250.py` asserts the pin and
   fails loudly rather than splicing into a changed file.
7. Integrate the payload **without** any change to ch17 L235-236, appH
   L5315 or appH L5322-5327, and without any status, priority or
   completion-label edit.