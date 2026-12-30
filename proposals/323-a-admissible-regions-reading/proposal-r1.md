# Proposal 323-a-admissible-regions-reading, round 1

Frontier edge: `A.omega-eps-admissible-regions-reading` (chain 4, Problem A; dispatch queue
position `next_3`; state `untried`; `closure_relevance: gate`). Problem A target, unchanged:
`Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME
CONDITIONAL` (appH L16-17; ch17 L388).

## Result

The edge asks, per its `requires_symbols`, for "a source statement of which regions
Assumption `ass:dictionary` consumes — whether the identification is stated for sharp regions
only or admits smoothed ones", and for "that reading applied to the sharp-region tension the
integrated text records as conditional (appH L3164)".

**The answer, established by direct reading of the assumption statement and confirmed
mechanically, is: `ass:dictionary` consumes no spatial regions at all.** It is a *local*
identification

```latex
[\hat X_\mu,\Phi] \;\longleftrightarrow\; i\Theta_{\mu\nu}D^\nu\Phi
\qquad\text{plus higher-derivative corrections in }\Theta,
```

of a matrix commutator with a covariant derivative acting on a slowly varying field
(`eq:dictionary`, ch03 L367-373). As standalone words, *region*, *sharp*, *smooth*, *cut* (in
the region-cut sense), *diamond*, *modular*, *support* and *profile* do not occur in the
assumption. A word-boundary keyword scan (the one in `check_dictionary_regions_323.py`, with a
firing positive control) returns **0 region-cut hits**; the single keyword hit it reports is
`\bcutoff\b`, the **UV cutoff** `\LUV` (ch03 L379), not a region cut. The substring "sharp"
occurs only inside the **verb** "sharpens" (kinetic-sign no-go clause, ch03 L378), which the
pattern `\bsharp\b` correctly excludes, and "cut" occurs only inside "cutoff".

The regions enter the Problem A chains through the **modular data**, not through
`ass:dictionary`:

- the modular Hamiltonian `H_D` of a causal diamond `D` with edge `\mathcal B=\partial D\cap\Sigma`
  and algebra `\mathcal A_D` (Definition `def:rhoD`, ch06 L175-190);
- the mutual-information functional `U_{\mathrm{ent}}(A,B)=-\lambda\,I(A:B)` for two disjoint
  condensed regions `A,B` (Definition `def:Uent`, ch06 L400-409);
- the Jordan cut `1_R(J)` / `P_\omega`, which for commuting `J_\mu` admits **every bounded open
  region** `R` through the choice of `\omega` but only as a *projection* (appH L2640: "every
  bounded open `R` arises so"), and which explicitly "do[es] not … derive the dictionary
  assumption" (appH L2681).

The identification of the matrix model with `H_D` or `U_{\mathrm{ent}}` is **Missing-step
sub-problem 2** (appH L3570-3574), which is OPEN and "states no exclusion of smoothed regions"
(review-r2 of package 318, F8, L90).

**Consequence for the sharp-region tension (appH L3164).** That sentence reads: "The
sharp-region tension with the dictionary requirement of Problem~A is conditional on the
dictionary consuming only sharp regions, which is not established." It attributes a
region-consumption to `ass:dictionary` that `ass:dictionary` does not have. The
sharp-vs-smooth admissibility question belongs to the **modular data** (`H_D`, `U_{\mathrm{ent}}`),
not to `ass:dictionary`. The smooth profile `\chi_s` of item 229 is therefore *not ruled out* by
`ass:dictionary`; whether it is admissible for the modular data is a separate, OPEN question
(sub-problem 2).

**Classification of this result.** This is a **scope resolution**, not a derivation of a
critical-path step. It supplies both `requires_symbols` clauses of the edge, but the supply is
negative in direction: the dictionary has no region clause, so the "sharp-only vs smoothed"
dichotomy does not apply to `ass:dictionary`. The frontier's predicted fork ("if smoothed
regions are admissible, avenue 1 becomes the sharp attack; if not, the cut-profile clause is
closed off") is therefore **not resolved for `ass:dictionary`** — the question is misframed for
that assumption — and is **redirected to the modular data**, where it remains open. Nothing is
closed; Problem A stays OPEN.

## Target and status

- **Problem:** A (infrared dictionary), chain 4.
- **Current status (re-derived from live bytes, not from a remembered list):**
  `Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME
  CONDITIONAL` — appH L16-17 (ledger label) and ch17 L388. The Problem A item of the completion
  criterion (ch17 L721-723) is: "`ass:dictionary` is derived, or the chains of the other items
  are re-derived without invoking it. Renaming the same map does not meet this item." The gating
  sentence ch17 L691-693: "A derivation of B or F that still invokes `ass:dictionary` is DERIVED
  only after Problem A is."
- **Original target of the edge:** supply the admissibility reading that `next_1`, `next_2` and
  `next_4` are otherwise run against blindly, and that `next_4` is blocked on (frontier
  `next_3` note; review-r2 of 318 L122; ledger L9888 avenue (2)).
- **Dependencies:** the edge consumes the Missing-step sub-problem 2 passage (appH
  L3570-3574) and item 229 (appH L3164). It is a *gate* on the growth-control chain
  (`next_1`/`next_2`), not a derivation.
- **DERIVED or PROGRAMME-CONDITIONAL:** PROGRAMME-CONDITIONAL. This package derives no
  critical-path step; it resolves a misattributed scope question. It does not close Problem A,
  does not derive `ass:dictionary`, and does not change any label.

## Source reading

**Digest + targeted reads.** `scratch/digest.md` is CURRENT (`DIGEST CURRENT`; `dirty-chapters:
no`; appH hash `21f9e956…`). No full scan is claimed and none is performed: the literal
protocol-3(a) full scan is **UNDISCHARGED** (last literal scan ordinal 222 / gk310; the
frontier re-pins it to ordinal 232, `next_full_scan_ordinals_post331: [232]`), and the
chunked-scan-agent decision is an open carried author question. I claim **digest plus targeted
reads only, never a full scan.**

Files read in full or in the cited range, from live bytes:

- `chapters/ch03-matrix-action.tex` L350-440 (the `ass:dictionary` environment L361-380, the
  constant-`\Theta` Moyal check, and the kinetic-sign no-go clause L378) — the assumption the
  edge is about.
- `chapters/ch06-entanglement-equilibrium.tex` L150-270 (`def:rhoD`, the diamond modular
  Hamiltonian, L175-190) and L380-460 (`def:Uent`, the entropic potential, L400-409) — where the
  regions actually enter.
- `chapters/appH-microscopic-proofs.tex`: the Problem A ledger label L12-24; the free/Poisson and
  general-sector paragraphs L26-121; the Jordan-cut paragraph L2627-2681 (key line L2640, closer
  L2681); the item-227 block L3089-3122; the item-228 paragraph L3124-3145; the item-229 paragraph
  L3147-3165 (sharp-region tension L3164, non-projection clause L3150); the item-231 paragraph
  L3167-3206; the Missing-step paragraph L3557-3587 (sub-problem 2 at L3570-3574).
- `chapters/ch17-agenda.tex` L655-762 (the recommended order, the gating sentence L688-693, and
  the completion criterion items L720-752).
- `reports/graph/frontier.yaml`: the `next_3` dispatch entry (L26, L49), the edge definition
  L5613-5635, and the sibling/conflation records.
- `reports/ledger.md` L9874-9892 (item 229, avenue (2) at L9888) and L9933+ (item 231).
- `proposals/318-a-smooth-boundary-cut-growth/review-r2.md` in full (F8 at L90; the ranked
  relaxation list L120-126, avenue 2 at L122).
- `reports/sme-scout-20261229-1113.md` in full (the newest scout; its routes R1-R4 serve
  `next_1`/`next_8`/route-(a)/`next_4`, **not** this edge — recorded below).

Tree-wide contradiction greps run for `ass:dictionary` (89 occurrences), `1_R`, `sharp region`,
`smooth(ed) (region|profile|boundary|cut)`, `admissible region`, `U_{\mathrm{ent}}`, `H_D`,
`Jordan cut`, `1_R(J)`. No passage was found that attaches a region-consumption clause to
`ass:dictionary`, and none that excludes smoothed regions from the modular data.

**Protocol 3(c) flag.** This package does **not** change any definition, assumption, scope
statement or status passage, and proposes no manuscript edit. It therefore does **not** trigger
the 3(c) full scan. Had the resolution required *adding* a scope statement about which regions
`ass:dictionary` consumes, that would be a 3(c) trigger and an M5-envelope / author-gating
question; it does not, because the resolution is that the assumption already carries no such
statement. This is flagged explicitly rather than shipped silently, per the dispatch instruction.

## Research and reasoning

### 1. What `ass:dictionary` is, and why it has no region clause

`ass:dictionary` (ch03 L361-380) asserts the existence of a slowly varying field
`\Phi^I{}_A(x)` such that `[\hat X_\mu,\Phi] \leftrightarrow i\Theta_{\mu\nu}D^\nu\Phi` plus
higher-derivative corrections in `\Theta`, and requires the quadratic commutator term of
`eq:Smatrix` to generate the kinetic term of `eq:Smicro` including its sign. Every constituent is
**local**:

- the left side `[\hat X_\mu,\Phi]` is an algebraic commutator of matrix operators;
- the right side `i\Theta_{\mu\nu}D^\nu\Phi` is a covariant derivative, a local differential
  operator, evaluated pointwise on a slowly varying field;
- the matching condition is about the quadratic term generating a kinetic term, again a local
  statement about the action density.

A region cut `1_R` or `\chi_s` is a *non-local* object: it is a projection (or profile) selecting
a sub-region of the fluctuation space, and it enters through the Jordan cut and the modular data.
There is no mechanism by which a local identification could "consume" a region. The mechanical
scan (`check_dictionary_regions_323.py`) confirms 0 region-cut keyword hits inside the
environment; its single reported hit is `cutoff` (the UV cutoff), classified as non-region, and
the substring "sharp" occurs only in the verb "sharpens", which the `\bsharp\b` pattern
excludes.

This is not an absence-of-evidence claim: it is a **positive structural reading** of the
assumption. The assumption's own syntax contains no region variable to consume.

### 2. Where the regions actually enter

The regions in the Problem A chains enter through three objects, none of which is
`ass:dictionary`:

1. **`H_D` (def:rhoD).** `H_D=-\ln\rho_D` with `\rho_D=\mathrm{Tr}_{\mathcal A_D'}\rho`, for a
   diamond `D` with edge `\mathcal B=\partial D\cap\Sigma`. The working formula
   `eq:HD-boost` integrates over `\Sigma\cap D`. The region `D` is load-bearing here.
2. **`U_{\mathrm{ent}}` (def:Uent).** `U_{\mathrm{ent}}(A,B)=-\lambda I(A:B)` for two disjoint
   condensed regions `A,B`. The regions `A,B` are load-bearing here.
3. **The Jordan cut `1_R(J)` / `P_\omega` (sec:status-B).** `P_\omega=1_{(1/2,\infty)}(\omega(J))`
   equals `1_R(J)` for `R=\{\omega>1/2\}` when the `J_\mu` commute, and "every bounded open `R`
   arises so" (appH L2640). But `P_\omega` is a **projection**, and the paragraph's closer states
   it does not "derive the dictionary assumption" (appH L2681).

The identification of the matrix model with `H_D` or `U_{\mathrm{ent}}` — the object Missing-step
sub-problem 2 asks for — is OPEN. It "states no exclusion of smoothed regions" (review-r2 of 318,
F8). So the region-admissibility question lives here, not in `ass:dictionary`.

### 3. The smooth profile `\chi_s` and the projection question

Item 229 (appH L3147-3165) builds the smooth cut `\chi_s[y]=\tfrac12(1-\tanh((y-n/2)/\delta_s))`
and `\Xi=[T,\chi_s]`. Two facts bear on admissibility:

- `\chi_s` is **not a projection**: `\max|\chi_s^2-\chi_s|=1/4` (appH L3150). The Jordan-cut
  construction, by contrast, produces projections (`P_\omega`, `1_R(J)`).
- The closed form for `C_2` extends verbatim to `\chi_s` because its hypotheses are only real
  antisymmetry of `\Xi` and positive definiteness of `\Delta_\Pi` (item 228/229; review-r2 of
  318, derived item 1).

So `\chi_s` is a legitimate object for the **mean-number observable** `C_2`, but it is a
different kind of object from the projection `1_R(J)` that the Jordan cut / modular data use.
Whether the modular data admit a non-projection profile is **not decided by any source**; it is
part of sub-problem 2, which is open. This package does not decide it.

### 4. Applying the reading to the sharp-region tension (appH L3164)

The tension sentence conditions on "the dictionary consuming only sharp regions". Since
`ass:dictionary` consumes no regions, the conditional premise is not a property of
`ass:dictionary`. Two readings are possible, and the sources do not force either:

- **(R1) Misattribution reading.** The sentence meant to ask whether the *modular data* the
  dictionary is supposed to connect to require sharp regions. Under this reading the tension is
  real but belongs to sub-problem 2, and `\chi_s` is not ruled out by `ass:dictionary`.
- **(R2) Chain-level reading.** "The dictionary requirement of Problem A" is shorthand for the
  requirement that the *dictionary-based chains* (F, G, sub-problem 2) be satisfiable. Under this
  reading the tension is about whether those chains admit smoothed regions, which is again
  sub-problem 2.

Both readings relocate the question to the modular data. Neither makes `ass:dictionary` itself
consume a region. I do **not** claim to know which reading the author intended; I record both and
note that the `ass:dictionary`-level question is answered (no region consumption) under either.

### 5. Comparison with the original target and the frontier fork

The frontier predicted the edge would be "decisive in one direction" for the smooth-profile
admissibility (avenue 1 / `next_2`). This package shows the dichotomy is **not decidable at the
`ass:dictionary` level**, because `ass:dictionary` has no region clause. The decisive question is
transferred to the modular data. Concretely:

- `next_1` (`A.omega-eps-C2-spectral-bound-or-nonconvergence`) and `next_2`
  (`A.omega-eps-compact-support-profile-fixed-width`) bound or construct `C_2` for `\chi_s`. They
  are **not blocked** by an `ass:dictionary` region clause, because there is none. They remain
  blocked, if at all, by the modular-data admissibility question (sub-problem 2) and by the
  growth/mechanism gap (review-r2 of 318 L116), not by `ass:dictionary`.
- `next_4` (`A.omega-eps-dictionary-observable-cancellation`) is blocked on "which observable the
  dictionary consumes". This package does **not** answer the observable clause; it answers only
  the *regions* clause. `next_4` stays blocked on its own missing input.

### 6. Literature (SME scout)

The newest scout `reports/sme-scout-20261229-1113.md` routes R1 to `next_1` (C_2 bound,
arXiv:2609.10840, body not fetched — not independently verified), R2 to `next_8` (four-leg RP),
R3 to route-(a) context (author-held), R4 to implementability (author sign-off). **No scout route
serves this edge** (`next_3`). I therefore import no literature result here; the result is internal
to the manuscript. No BibTeX entry is added or changed, so `citecheck.py` is inapplicable (recorded
as "not applicable", not as "checked").

## Claim classification

| # | Claim | Class |
|---|-------|-------|
| C1 | `ass:dictionary` is the local identification `[\hat X_\mu,\Phi]\leftrightarrow i\Theta_{\mu\nu}D^\nu\Phi` plus higher-derivative corrections, with a kinetic-sign matching clause. | **Established** (direct reading, ch03 L361-380). |
| C2 | `ass:dictionary` contains no region-consumption clause; the word-boundary scan returns 0 region-cut hits, its only reported hit being `cutoff` (UV), with "sharp" occurring only in the verb "sharpens". | **Established** (mechanical scan, `check_dictionary_regions_323.py`, positive control fires). |
| C3 | The regions enter through `H_D` (def:rhoD), `U_{\mathrm{ent}}` (def:Uent) and the Jordan cut `1_R(J)`/`P_\omega`, not through `ass:dictionary`. | **Established** (def:rhoD ch06 L175-190; def:Uent ch06 L400-409; appH L2627-2681). |
| C4 | The Jordan cut admits every bounded open region only as a projection, and does not derive the dictionary assumption. | **Established** (appH L2640, L2681). |
| C5 | `\chi_s` is not a projection (`\max|\chi_s^2-\chi_s|=1/4`) but `C_2` extends to it under real antisymmetry + positive definiteness. | **Established** (appH L3150; item 228/229). |
| C6 | The identification of the matrix model with `H_D`/`U_{\mathrm{ent}}` is sub-problem 2, OPEN, and states no exclusion of smoothed regions. | **Established** (appH L3570-3574; review-r2 of 318 F8). |
| C7 | The sharp-region tension at appH L3164 attributes a region-consumption to `ass:dictionary` that `ass:dictionary` does not have; the sharp-vs-smooth question is redirected to the modular data. | **Conditional / reading** (inference from C1-C6; the two readings R1/R2 in §4 are not forced by the sources). |
| C8 | Whether the modular data admit the smooth (non-projection) profile `\chi_s`. | **Unresolved** (sub-problem 2). |
| C9 | This package closes nothing; Problem A stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. | **Established** (no derivation of a critical-path step; no label change). |

## Proposed changes

**None.** This is a scope-resolution package. It proposes no manuscript edit, adds no label, no
`\ref`, no `\cite`, and changes no definition, assumption, scope statement or status passage. The
reading is recorded here and in the verification script for the gatekeeper and the planner; if the
author or the planner later wants the reading written into the manuscript (e.g. as a clarification
of appH L3164 or of the Missing-step sub-problem 2), that would be a separate scope-statement
package triggering protocol 3(c) and the M5/author gate, and is **not** proposed here.

## Verification scripts

- `proposals/323-a-admissible-regions-reading/check_dictionary_regions_323.py` — mechanical
  region-clause check. Re-run:
  `python -I proposals/323-a-admissible-regions-reading/check_dictionary_regions_323.py`
  Expected invariant output (saved at `output_check_323r1.txt`):
  - `region-cut hits (must be 0): 0`;
  - the single non-region hit classified as `'\\bcutoff\\b': UV cutoff (LUV), not a region cut`;
  - `control fires on injected region clause: True` (the positive control must fire; if it does
    not, the detector is dead and the check is void);
  - `def:rhoD … references a region D / A_D: True`; `def:Uent … references regions A,B / I(A:B): True`;
  - `Missing-step sub-problem 2 … names H_D: True | names U_ent: True | states an exclusion of
    smoothed regions: False (expected False)`;
  - final line `REGION-CLAUSE CHECK PASS`.
  The script exits 0 on PASS and 1 on any failure, including a dead positive control.

**Reproduction pack.** One command, one invariant:
`python -I proposals/323-a-admissible-regions-reading/check_dictionary_regions_323.py` must print
`REGION-CLAUSE CHECK PASS` and `region-cut hits (must be 0): 0`, with the positive control firing.
This is a mechanics/reading check only; the mathematics (C1-C7) is established by the direct reads
cited above, and the script's keyword scan is a corroborating control, not a proof.

## Decisions Taken

- **D1 (target).** Proceed with the dispatched target `A.omega-eps-admissible-regions-reading`
  (`next_3`). Verified against the current sources: the edge is `untried`, `closure_relevance:
  gate`, and its `requires_symbols` are genuinely un-supplied (no source states which regions
  `ass:dictionary` consumes). No better-grounded dispatchable target was found in the current
  sources; the SME scout routes nothing to this edge, and the rank-1/rank-2 edges (`next_1`,
  `next_2`) are growth/control derivations that this reading gates rather than replaces. Favouring
  the infrared derivation: resolving the misattribution prevents `next_1`/`next_2`/`next_4` from
  being run against a non-existent `ass:dictionary` region constraint.
- **D2 (method).** Resolve by **clearly-flagged scope resolution**, not by derivation. A
  derivation-grade answer would require establishing sub-problem 2 (the matrix-to-modular map),
  which is the full Problem A missing step and is out of scope for one package. The dispatch
  instruction permits a scope resolution when the sources do not support a derivation; they do not
  here. Rejected alternative: attempting to derive the modular-data region admissibility, which
  would be an unbounded detour into the open Problem A target.
- **D3 (no manuscript edit).** Propose no text change. The sharp-region tension at appH L3164 is
  correctly stated as conditional and remains conditional; my reading does not make it false, so
  no correction is warranted, and adding a scope statement would trigger 3(c) without being
  required. Rejected alternative: editing appH L3164 to say "the dictionary consumes no regions" —
  this would be a scope-statement change to an assumption-adjacent passage, i.e. 3(c)/M5 territory,
  and the author has not asked for it.
- **D4 (both readings recorded).** Record readings R1 and R2 (§4) rather than choosing one,
  because the sources do not force either and choosing would overstate. This favours honesty over
  a decisive-sounding claim.

## Milestone assessment

**Routine — no MILESTONE.md trigger.** This package derives no critical-path step, establishes no
new no-go that redirects a target beyond its stated scope, finds no prior accepted claim to be
wrong, proposes no status/priority/completion change, and makes no structural or scope change to
the core. It resolves a misattributed scope question. The gatekeeper decides; I assess "none".

## Status-label recommendation

None. The current critical-path list is re-derived from ch17 L720-752 and the problem-ledger
appendix (appH `app:status`): at the full-GR / matrix-derived scope Chapter 17 requires A, B, C,
D1, E, F, G-derived and N; H, I, J remain optional within their stated scopes. Problem A stays
`OPEN / CRITICAL PATH for the matrix-derived label / PROGRAMME CONDITIONAL` (appH L16-17). No
label is affected by this package, and none is proposed. (The D1/G-derived vs D/G naming
discrepancy between CLAUDE.md rule 1 / Chapter 17 and the problem-ledger appendix is a pre-existing
carried author question, untouched here.)

## Author decision needed

**None.** This package resolves a scope question within the NAMCG core, changes no label, and
makes no structural change. The two readings R1/R2 are recorded for the gatekeeper and the planner,
not escalated to the author. (The carried protocol-3(a) full-scan author question and the D1/G-naming
author question are pre-existing and are not re-raised or resolved here.)

## Remaining open step

The edge's `requires_symbols` are supplied (C1-C7), but the **underlying region-admissibility
question is not closed**. To close it, one would need to establish Missing-step sub-problem 2: an
error-controlled identification of the algebraic inclusion generated by `K_0` (or of
`[\hat X,\Phi]`) with `H_D` of a causal diamond or with `U_{\mathrm{ent}}[I(A:B)]`, for the general
(non-quadratic) matrix model before the composite metric is defined (appH L3570-3574), **and** to
decide within that identification whether the modular data admit the smooth non-projection profile
`\chi_s` (C8). That is the full Problem A target and remains OPEN. Until then:

- `next_1`/`next_2` are not blocked by an `ass:dictionary` region clause (there is none), but their
  output's relevance to the dictionary is gated on the modular-data admissibility question;
- `next_4` remains blocked on its own missing input (which *observable* the dictionary consumes),
  which this package does not answer;
- the sharp-region tension at appH L3164 stays conditional, now understood as a modular-data
  question rather than an `ass:dictionary` question.

## Special instructions for the gatekeeper

- **Scope limits.** This package asserts only C1-C7 and classifies C8/C9. It does **not** claim to
  decide whether the modular data admit `\chi_s`, does **not** claim `ass:dictionary` is derived,
  and does **not** claim the edge is "closed" in the sense of resolving the smooth-profile
  admissibility. The discharge is of the `requires_symbols` (the reading is supplied), and it is a
  scope resolution, not a derivation.
- **What must not be asserted.** Do not let the result be read as "smoothed regions are
  admissible" or "sharp regions are required" for `ass:dictionary` — the assumption has no region
  clause, so neither branch applies to it. Do not read C7 as forcing reading R1 or R2; both are
  recorded. Do not treat the mechanical keyword scan as a proof of C1-C6; it is a corroborating
  control with a firing positive control.
- **What to re-check.** (i) Re-read `ass:dictionary` (ch03 L361-380) in full and confirm no region
  variable is consumed; (ii) confirm `def:rhoD`/`def:Uent` are where the regions enter and that
  neither is `ass:dictionary`; (iii) confirm appH L2640/L2681 (Jordan cut is a projection, does not
  derive the dictionary) and appH L3150 (`\chi_s` not a projection); (iv) confirm appH L3570-3574
  (sub-problem 2) states no exclusion of smoothed regions; (v) re-run
  `check_dictionary_regions_323.py` and confirm the positive control fires and the output matches
  `output_check_323r1.txt`; (vi) confirm no manuscript file is touched (`git status` should show
  only this proposal folder and the untracked script/output).
- **Conflation guard.** This edge is **not** `A.dictionary-free-region-diamond-identification`
  (the error-controlled identification with `H_D`/`U_{\mathrm{ent}}` without `ass:emergent-op`),
  **not** `A.omega-eps-dictionary-observable-cancellation` (`next_4`, the observable clause), and
  **not** `A.omega-eps-compact-support-profile-fixed-width` (`next_2`, the derivation this reading
  would gate). The frontier records this on the edge (`conflates_with`, L5630); it is honoured here.
- **Pins.** appH PRE/POST unchanged by this package (no splice). Current appH
  `sha256 21f9e956…` / 1,811,292 B / 10836 CRLF / 0 bare LF; ch03 `53b06783…` / 38,966 B / 934
  CRLF; ch06 `76319b1d…` / 26,809 B / 576 CRLF; ch17 `d21372c7…` / 40,850 B / 810 CRLF. No build
  was run (no manuscript change).