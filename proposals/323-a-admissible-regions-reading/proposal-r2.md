# Proposal 323-a-admissible-regions-reading, round 2

Frontier edge: `A.omega-eps-admissible-regions-reading` (chain 4, Problem A; dispatch queue
position `next_3`; state `untried`; `closure_relevance: gate`). Problem A target, unchanged:
`Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME
CONDITIONAL` (appH L16-17; ch17 L388).

Round 2 applies the required revisions of `review-r1.md` (verdict ACCEPT WITH REQUIRED
REVISIONS, FLAGS `RESEARCHER-DECISION`, OPEN 0/1). It is a **NO-MANUSCRIPT-EDIT** package: the
corrections are to this proposal's text and to the package's own verification script. No file
under `chapters/`, `bib/` or the tracked PDF is touched, no anchor is added, no build is run.
The mandated sections follow in order; the round-2 changelog is recorded first because it is
what the gatekeeper reads against `review-r1.md`.

## Round-2 changelog (review-r1 findings F1-F4)

| Finding | Severity | How addressed in round 2 |
|---|---|---|
| **F1** | major | Two over-reaches removed. **(i)** The unsourced general impossibility ("There is no mechanism by which a local identification could 'consume' a region") is deleted and replaced, in §1 and in the Result, by the weaker and sufficient sourced statement: the assumption's *syntax* contains no region variable and no region cut, so "which regions it consumes" has no answer in it (§Research 1, Result ¶3). **(ii)** The location claim ("belongs to the modular data") is deleted; the relocated question is now anchored to the assumption's consumption domain — the slowly varying matrix-valued field class, ch03 L365, with appH L3590 hypothesis (H2) quoted verbatim — and sub-problem 2 is named as the nearest open target the sources name, with the recorded fact that it does not itself mention smoothing (Result ¶5, §Research 4-5). A new claim **C10** carries the (H2) anchor as an established source reading. |
| **F2** | minor | "attributes a region-consumption to `ass:dictionary` that `ass:dictionary` does not have" replaced everywhere by "conditions on a region-consumption that `ass:dictionary` does not state, and flags the condition as not established" (Result ¶5; C7 row). The internal tension with the C7 classification and with D3 is removed. |
| **F3** | minor (tooling) | **Fixed, not caveated** (decision D6). New script `check_dictionary_regions_323r2.py` classifies on the **matched token**, never on a ±50-char context window, and carries a regression control **CTRL-B** that injects a region clause *adjacent* to a cutoff mention and asserts the classifier still catches it. The dead `sharpens` branch is replaced by a **stem report** that names the one `sharp*-containing` occurrence actually present (`sharpens`, ch03 L378). Re-run: exit 0, `REGION-CLAUSE CHECK PASS (r2)`, capture `output_check_323r2.txt`. The round-1 script and capture are retained byte-identical (see D6 for the pins). |
| **F4** | minor | "`ass:dictionary` (89 occurrences)" → "`ass:dictionary` (89 lines containing it; 93 string occurrences, of which 92 are `\ref{ass:dictionary}` and one is the `\label`)". Re-counted by me from live bytes, per file: appH 67/67/63, ch03 5/4/5, ch06 3/3/3, ch07 1/1/1, ch16 6/6/6, ch17 10/10/10, ch18 1/1/1 (string/refs/lines), total 93/92/89. |
| **RESEARCHER-DECISION** | — | Resolved to option **(c), with (a) first** (decision D5): the relocated question is anchored to the slowly varying field class and appH L3590 (H2), *and* the established fact that regions enter through `def:rhoD` / `def:Uent` / the Jordan cut is retained in its sourced form only. |

No finding was declined. One deviation from the gatekeeper's literal snippet is taken and flagged
for re-check (D7): the snippet's opening sentence asserts that a region cut is "not an object of
the class the assumption quantifies over", which is a class-membership claim the sources do not
settle; round 2 narrows it to the syntax statement plus an explicit "not decided by the
assumption" clause.

## Result

The edge asks, per its `requires_symbols`, for "a source statement of which regions
Assumption `ass:dictionary` consumes — whether the identification is stated for sharp regions
only or admits smoothed ones", and for "that reading applied to the sharp-region tension the
integrated text records as conditional (appH L3164)".

**The answer, established by direct reading of the assumption statement and confirmed
mechanically, is: the syntax of `ass:dictionary` contains no region variable and no region cut,
so "which regions it consumes" has no answer in it.** The assumption is a *local*
identification

```latex
[\hat X_\mu,\Phi] \;\longleftrightarrow\; i\Theta_{\mu\nu}D^\nu\Phi
\qquad\text{plus higher-derivative corrections in }\Theta,
```

of a matrix commutator with a covariant derivative acting on a slowly varying field
(`eq:dictionary`, ch03 L367-373). As standalone words, *region*, *sharp*, *smooth*, *cut* (in
the region-cut sense), *diamond*, *modular*, *support* and *profile* do not occur in the
assumption. The token-based scan of `check_dictionary_regions_323r2.py` (positive controls
CTRL-A and CTRL-B firing, two negative controls reporting False) returns **0 region-cut hits**;
its single word-boundary hit is `\bcutoff\b`, the **UV cutoff** `\LUV` (ch03 L379), not a region
cut. The stem report names the only `sharp`-containing word present — the **verb** "sharpens" in
the kinetic-sign no-go clause (ch03 L378), which `\bsharp\b` excludes by design — and the only
`cut`-containing word, "cutoff".

**The assumption's only class-restricting hypothesis is a field class, not a region class.** The
assumption asserts the existence of "a slowly varying field `\Phi^I{}_A(x)`" (ch03 L365), and the
manuscript's own usage indexes consumption of the dictionary by exactly that class: hypothesis
(H2) of the Missing-step supply verdicts records "product-level consumption of the dictionary on the slowly varying matrix-valued field class of Equations~\eqref{eq:Smicro} and~\eqref{eq:gauge-eom}" (appH L3590, quoted verbatim). That is the nearest source anchor for
what appH L3164's antecedent ("the dictionary consuming only sharp regions") can mean, and it is
a field-class condition, not a region condition. In the passages read, "slowly varying" carries
no quantitative definition, so no derivation follows from it here; but the assumption level is
**not** silent on admissibility class, and this package does not read it as silent.

**Where the regions do enter** (established, and unchanged from round 1): through the modular
data and the Jordan cut, none of which is `ass:dictionary` —

- the modular Hamiltonian `H_D` of a causal diamond `D` with edge `\mathcal B=\partial D\cap\Sigma`
  and algebra `\mathcal A_D` (Definition `def:rhoD`, ch06 L175-190);
- the mutual-information functional `U_{\mathrm{ent}}(A,B)=-\lambda\,I(A:B)` for two disjoint
  condensed regions `A,B` (Definition `def:Uent`, ch06 L400-409);
- the Jordan cut `1_R(J)` / `P_\omega`, which for commuting `J_\mu` admits **every bounded open
  region** `R` through the choice of `\omega` but only as a *projection* (appH L2640: "every
  bounded open `R` arises so"), and which explicitly "do[es] not … derive the dictionary
  assumption" (appH L2681).

This is a statement about where regions appear. It is **not** a statement that the
sharp-vs-smooth admissibility question is decided by those objects: no source places that
question there.

**Consequence for the sharp-region tension (appH L3164).** That sentence reads: "The sharp-region tension with the dictionary requirement of Problem~A is conditional on the dictionary consuming only sharp regions, which is not established." That sentence **conditions
on a region-consumption that `ass:dictionary` does not state, and flags the condition as not
established.** The sharp-vs-smooth admissibility question is therefore **not an
`ass:dictionary` question**; the nearest open target the sources name is **Missing-step
sub-problem 2** (appH L3570-3574), which itself **does not mention smoothing**, and the
assumption-level hook, if any, is the **slowly varying field class** of appH L3590 (H2). The
smooth profile `\chi_s` of item 229 is therefore *not ruled out* by `ass:dictionary`; whether it
is admissible for whatever object the dictionary is eventually identified with is a separate,
OPEN question.

**Classification of this result.** This is a **scope resolution**, not a derivation of a
critical-path step. It supplies both `requires_symbols` clauses of the edge, but the supply is
negative in direction: the assumption's syntax has no region clause, so the "sharp-only vs
smoothed" dichotomy has no referent at that level. The frontier's predicted fork ("if smoothed
regions are admissible, avenue 1 becomes the sharp attack; if not, the cut-profile clause is
closed off") is therefore **not decided for `ass:dictionary`** — the dichotomy does not apply
there — and is **relocated, not answered**: it remains open at the level of Missing-step
sub-problem 2 and of the slowly varying field class. Nothing is closed; Problem A stays OPEN.

## Target and status

- **Problem:** A (infrared dictionary), chain 4.
- **Current status (re-derived from live bytes this round, not from a remembered list):**
  `Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME
  CONDITIONAL` — appH L16-17 and ch17 L388. The Problem A item of the completion criterion
  (ch17 L721-723) is: "`ass:dictionary` is derived, or the chains of the other items are
  re-derived without invoking it. Renaming the same map does not meet this item." The gating
  sentence ch17 L691-693: "A derivation of B or F that still invokes `ass:dictionary` is DERIVED
  only after Problem A is."
- **Original target of the edge:** supply the admissibility reading that `next_1`, `next_2` and
  `next_4` are otherwise run against blindly, and that `next_4` is blocked on (frontier
  `next_3` note; review-r2 of 318 L122; ledger L9888 avenue (2)).
- **Dependencies:** the edge consumes the Missing-step sub-problem 2 passage (appH
  L3570-3574), the supply-verdicts passage that names the consumption domain (appH L3589-3590,
  added this round under F1) and item 229 (appH L3164). It is a *gate* on the growth-control
  chain (`next_1`/`next_2`), not a derivation.
- **DERIVED or PROGRAMME-CONDITIONAL:** PROGRAMME-CONDITIONAL. This package derives no
  critical-path step; it resolves a misattributed scope question. It does not close Problem A,
  does not derive `ass:dictionary`, and does not change any label.

## Source reading

**Digest + targeted reads. No full scan claimed or performed.** `python scripts/make_digest.py
--check` prints `DIGEST CURRENT`; `dirty-chapters: no`; appH hash `21f9e956…`. Protocol 3(a):
NOT triggered (this is not an integrated item and changes no scope passage), but the literal
full scan remains **UNDISCHARGED** — last literal scan ordinal 222 / gk310, frontier re-pin
`next_full_scan_ordinals_post331: [232]` — with the chunked-scan-agent mechanism an open carried
author question (frontier.yaml L14536). Protocol 3(c): **verified not triggered** — the
"Proposed changes" section below is `None`, and this package changes no definition, assumption,
scope statement or status passage. All files readable; nothing unreadable.

Files read in full or in the cited range, from live bytes (round-2 re-reads marked ⟲):

- `chapters/ch03-matrix-action.tex` L350-440 (⟲ L355-384 re-read: the `ass:dictionary`
  environment L361-380, the slowly varying field hypothesis L365, the constant-`\Theta` Moyal
  check, and the kinetic-sign no-go clause L378 containing "sharpens") — the assumption the edge
  is about.
- `chapters/ch06-entanglement-equilibrium.tex` L150-270 (`def:rhoD`, the diamond modular
  Hamiltonian, L175-190) and L380-460 (`def:Uent`, the entropic potential, L400-409) — where the
  regions actually enter.
- `chapters/appH-microscopic-proofs.tex`: the Problem A ledger label L12-24 (⟲ re-read L10-23);
  the Jordan-cut paragraph L2627-2681 (key line L2640, closer L2681); the item-227 block
  L3089-3122; the item-228 paragraph L3124-3145; the item-229 paragraph L3147-3165 (⟲ re-read
  L3145-3169: sharp-region tension L3164, non-projection clause L3150); the item-231 paragraph
  L3167-3206; the Missing-step paragraph L3557-3587 (⟲ re-read L3555-3590: sub-problem 2 at
  L3570-3574, the (H2) consumption-domain clause at L3590).
- `chapters/ch17-agenda.tex` L655-762 (⟲ re-read L718-752: the completion criterion items) —
  the recommended order, the gating sentence L688-693, and the criterion items L720-752.
- `reports/graph/frontier.yaml`: the `next_3` dispatch entry (L26, L49), the edge definition
  L5613-5635, and the sibling/conflation records. (Round 1; not re-read this round — no claim
  here depends on a re-read of it.)
- `reports/ledger.md` L9874-9892 (item 229, avenue (2) at L9888) and L9933+ (item 231).
- `proposals/323-a-admissible-regions-reading/review-r1.md` in full (⟲, this round), and
  `proposal-r1.md` in full (⟲).
- `proposals/318-a-smooth-boundary-cut-growth/review-r2.md` in full (F8 at L90; the ranked
  relaxation list L120-126, avenue 2 at L122).
- `reports/sme-scout-20261229-1113.md` in full (round 1; its routes R1-R4 serve `next_1`/
  `next_8`/route-(a)/`next_4`, **not** this edge — recorded in §6).

Tree-wide contradiction greps run for `ass:dictionary` (89 lines containing it; 93 string
occurrences, of which 92 are `\ref{ass:dictionary}` and one is the `\label`), `1_R`,
`sharp region`, `smooth(ed) (region|profile|boundary|cut)`, `admissible region`,
`U_{\mathrm{ent}}`, `H_D`, `Jordan cut`, `1_R(J)`. No passage was found that attaches a
region-consumption clause to `ass:dictionary`, and none that excludes smoothed regions from the
modular data.

**Protocol 3(c) flag.** This package does **not** change any definition, assumption, scope
statement or status passage, and proposes no manuscript edit. It therefore does **not** trigger
the 3(c) full scan. Had the resolution required *adding* a scope statement about which regions
`ass:dictionary` consumes, that would be a 3(c) trigger and an M5-envelope / author-gating
question; it does not, and per `review-r1.md` the appH L3164 sentence needs no correction — it is
a hedged conditional whose antecedent is flagged "not established", so `PRIOR-CLAIM-ERROR` is not
raised. This is flagged explicitly rather than shipped silently.

## Research and reasoning

### 1. What `ass:dictionary` is, and what its syntax does and does not contain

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

**The recorded reading, corrected per F1.** A region cut `1_R` or a smooth profile `\chi_s` is not
a variable of the assumption: the assumption's statement contains no region variable, no region
cut and no region quantifier, so "which regions it consumes" has no answer in its syntax. Its
only class-restricting hypothesis is that `\Phi^I{}_A(x)` be **slowly varying** (ch03 L365), and
the manuscript's own usage indexes consumption of the dictionary by that class: hypothesis (H2)
of the Missing-step supply verdicts records "product-level consumption of the dictionary on the slowly varying matrix-valued field class of Equations~\eqref{eq:Smicro} and~\eqref{eq:gauge-eom}" (appH L3590). **Whether a region-restricted configuration, sharp or
smoothed, lies in the slowly varying field class is not decided by the assumption and is not
examined here.**

What round 1 said instead, and why it is withdrawn: "There is no mechanism by which a local
identification could 'consume' a region." That is a general impossibility claim about local
identifications. Nothing in the sources establishes it, and it is not needed. The sources
establish the weaker and sufficient fact — the assumption's syntax contains no region variable —
which the mechanical scan below confirms and which carries the whole resolution.

The mechanical scan (`check_dictionary_regions_323r2.py`) returns 0 region-cut keyword hits
inside the environment under token-based classification; its single reported word-boundary hit is
`cutoff` (the UV cutoff), classified non-region; and its stem report names the two
region-adjacent stems actually present, `sharpens` and `cutoff`.

This is not an absence-of-evidence claim: it is a **positive structural reading** of the
assumption's syntax, and it is scoped to that syntax.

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
F8), and its own text mentions no `smooth*` word at all (checked mechanically this round:
`mentions any 'smooth*' word: False`). **Scope limit, added under F1:** the fact that regions
enter through these three objects does not establish that the sharp-vs-smooth admissibility
question is *decided* by them. Sub-problem 2 asks only for an error-controlled identification
with `H_D` of a causal diamond or with `U_{\mathrm{ent}}[I(A:B)]`, and never mentions smoothing;
no source names a smoothness question at that level. What the sources do name, at the assumption
level, is the field class (§1).

### 3. The smooth profile `\chi_s` and the projection question

Item 229 (appH L3147-3165) builds the smooth cut
`\chi_s[y]=\tfrac12(1-\tanh((y-n/2)/\delta_s))` and `\Xi=[T,\chi_s]`. Two facts bear on
admissibility:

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
`ass:dictionary`'s syntax contains no region variable, the conditional premise is not a property
stated by `ass:dictionary`. Three phrasings of what the antecedent could mean are available; the
sources force none of them, and this package does not choose among them:

- **(R1) Modular-data reading (round 1's, demoted).** The sentence asked whether the *modular
  data* the dictionary is supposed to connect to require sharp regions. Retained as a *possible*
  intent only: **no source states this location**, and round 1's presentation of it as where the
  question "belongs" is withdrawn under F1. Under R1 the tension is real but is not an
  `ass:dictionary` question, and `\chi_s` is not ruled out by `ass:dictionary`.
- **(R2) Chain-level reading.** "The dictionary requirement of Problem A" is shorthand for the
  requirement that the *dictionary-based chains* (F, G, sub-problem 2) be satisfiable. Under R2
  the tension is about whether those chains admit smoothed regions, which is again sub-problem 2.
- **(R3) Field-class reading (added under F1; the only source-anchored one).** The antecedent is
  about the *class on which the dictionary is consumed*, which the assumption indexes by the
  slowly varying matrix-valued field class rather than by regions (ch03 L365; appH L3590, (H2)).
  Under R3 the tension is a question about a field class, and neither "sharp regions only" nor
  "smoothed regions admitted" is a statement the assumption makes.

Under all three, `ass:dictionary` itself states no region consumption. I do **not** claim to know
which reading the author intended; R1 and R2 are unevidenced as to intent and are recorded as
such, R3 is recorded because the manuscript's own usage supports it.

### 5. Comparison with the original target and the frontier fork

The frontier predicted the edge would be "decisive in one direction" for the smooth-profile
admissibility (avenue 1 / `next_2`). This package shows the dichotomy is **not decidable at the
`ass:dictionary` level**, because the assumption's syntax has no region clause. The decisive
question is relocated to the level of Missing-step sub-problem 2 and of the slowly varying field
class. Concretely, and with the F1 caveat attached:

- `next_1` (`A.omega-eps-C2-spectral-bound-or-nonconvergence`) and `next_2`
  (`A.omega-eps-compact-support-profile-fixed-width`) bound or construct `C_2` for `\chi_s`. They
  are **not blocked** by an `ass:dictionary` region clause, because the assumption's syntax
  contains none. **Caveat (F1):** this does not clear the assumption level entirely. Whether a
  region-restricted configuration — sharp or smoothed — lies in the slowly varying field class on
  which the dictionary is consumed (appH L3590, (H2)) is not decided by the assumption, and this
  package does not decide it. Beyond that, `next_1`/`next_2` remain blocked, if at all, by the
  modular-data / sub-problem-2 identification and by the growth/mechanism gap (review-r2 of 318
  L116).
- `next_4` (`A.omega-eps-dictionary-observable-cancellation`) is blocked on "which observable the
  dictionary consumes". This package does **not** answer the observable clause; it answers only
  the *regions* clause, and only at the level of the assumption's syntax. `next_4` stays blocked
  on its own missing input.

**Upstream gating.** Per CLAUDE.md's derivation-first priority and appH L3566-3574, Missing-step
sub-problem 2 (the matrix-to-modular map) gates the *relevance* of avenue 1 and of the observable
clause. It is the upstream item, and this package explicitly does not touch it.

### 6. Literature (SME scout)

The newest scout `reports/sme-scout-20261229-1113.md` routes R1 to `next_1` (C_2 bound,
arXiv:2609.10840, body not fetched — not independently verified), R2 to `next_8` (four-leg RP),
R3 to route-(a) context (author-held), R4 to implementability (author sign-off). **No scout route
serves this edge** (`next_3`). I therefore import no literature result here; the result is
internal to the manuscript. No BibTeX entry is added or changed, so `citecheck.py` is
inapplicable (recorded as "not applicable", not as "checked"). The single arXiv identifier named
above is explicitly unused and its body was not fetched.

## Claim classification

| # | Claim | Class |
|---|-------|-------|
| C1 | `ass:dictionary` is the local identification `[\hat X_\mu,\Phi]\leftrightarrow i\Theta_{\mu\nu}D^\nu\Phi` plus higher-derivative corrections, with a kinetic-sign matching clause. | **Established** (direct reading, ch03 L361-380; re-read this round). |
| C2 | The *syntax* of `ass:dictionary` contains no region variable and no region cut: the token-based scan returns 0 region-cut hits, its only reported word-boundary hit being `cutoff` (UV), and the stem report naming only `sharpens` and `cutoff`. | **Established** (mechanical scan, `check_dictionary_regions_323r2.py`; CTRL-A and CTRL-B fire, two negative controls report False). Round 2: classification is on the matched token, not a context window (F3a), and the stem report replaces the dead `sharpens` branch (F3b). |
| C3 | The regions enter through `H_D` (def:rhoD), `U_{\mathrm{ent}}` (def:Uent) and the Jordan cut `1_R(J)`/`P_\omega`, not through `ass:dictionary`. | **Established** (def:rhoD ch06 L175-190; def:Uent ch06 L400-409; appH L2627-2681). **Round-2 scope limit:** this is a claim about where regions appear, not about which object decides admissibility. |
| C4 | The Jordan cut admits every bounded open region only as a projection, and does not derive the dictionary assumption. | **Established** (appH L2640, L2681). |
| C5 | `\chi_s` is not a projection (`\max|\chi_s^2-\chi_s|=1/4`) but `C_2` extends to it under real antisymmetry + positive definiteness. | **Established** (appH L3150; item 228/229). |
| C6 | The identification of the matrix model with `H_D`/`U_{\mathrm{ent}}` is sub-problem 2, OPEN, and states no exclusion of smoothed regions; its text mentions no `smooth*` word. | **Established** (appH L3570-3574; review-r2 of 318 F8; mechanical check this round). |
| C7 | The sharp-region tension at appH L3164 **conditions on a region-consumption that `ass:dictionary` does not state, and flags the condition as not established**; the sharp-vs-smooth question is therefore not an `ass:dictionary` question, the nearest open target the sources name is sub-problem 2 (which does not mention smoothing), and the assumption-level hook, if any, is the slowly varying field class of appH L3590 (H2). | **Conditional / reading** (inference from C1-C6 and C10; the three readings R1/R2/R3 in §4 are not forced by the sources, and only R3 has a source anchor). Round 2: F2 wording applied, F1 location claim removed. |
| C8 | Whether the modular data — or whatever object the dictionary is eventually identified with — admit the smooth (non-projection) profile `\chi_s`. | **Unresolved** (sub-problem 2; no source names it). |
| C9 | This package closes nothing; Problem A stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. | **Established** (no derivation of a critical-path step; no label change). |
| C10 | The assumption's only class-restricting hypothesis is that `\Phi^I{}_A(x)` be slowly varying (ch03 L365), and the manuscript indexes consumption of the dictionary by that class: appH L3590 (H2) records "product-level consumption of the dictionary on the slowly varying matrix-valued field class of Equations~\eqref{eq:Smicro} and~\eqref{eq:gauge-eom}". | **Established as a source reading** (verbatim anchor, re-read and machine-checked this round: `slowly varying field` present inside the environment; (H2) fragment present verbatim in appH). **Not** a claim that "slowly varying" is quantitatively defined anywhere — in the passages read it is not, so no derivation follows from it. |

## Proposed changes

**None.** This is a scope-resolution package. It proposes no manuscript edit, adds no label, no
`\ref`, no `\cite`, and changes no definition, assumption, scope statement or status passage. The
corrected reading is recorded here and in the verification script for the gatekeeper and the
planner; if the author or the planner later wants the reading written into the manuscript (e.g.
as a clarification of appH L3164 or of the Missing-step sub-problem 2), that would be a separate
scope-statement package triggering protocol 3(c) and the M5/author gate, and is **not** proposed
here. `review-r1.md` confirms the appH L3164 sentence needs no correction.

## Verification scripts

Round-2 script (new file; the round-1 script is retained unmodified):

- `proposals/323-a-admissible-regions-reading/check_dictionary_regions_323r2.py` —
  `sha256 911ee3540a29672383422a415067d36b44d88dc044527c57d9523006116db22d`, 13,491 B, LF,
  no BOM. Re-run:
  `python -I -B proposals/323-a-admissible-regions-reading/check_dictionary_regions_323r2.py`
  Expected invariant output (capture saved at `output_check_323r2.txt`,
  `sha256 4d3e28f054a6aa7fc7a88570d4b99d50201a31c0b7d52ccd7d154730bd8fc222`, 2,766 B):
  - `region-cut hits (must be 0): 0`;
  - the single non-region word-boundary hit: `'\\bcutoff\\b' token 'cutoff': UV cutoff of the
    derivative expansion (LUV), not a region cut`;
  - stem block naming `'sharpens'` (at 813) and `'cutoff'` (at 1795) — the F3(b) fix, so the
    one `sharp`-containing word is reported instead of silently dropped;
  - `CTRL-A … fires = True` (4 hits, tokens `['1_R','cut','region','sharp']`) and
    `CTRL-B (clause ADJACENT to a cutoff mention; F3(a) regression) … fires = True` (2 hits,
    tokens `['regions','sharp']`) — **CTRL-B is the teeth for F3(a)**: round 1 returned
    `region_cut_hits: 0` on exactly this input;
  - `def:rhoD … references a region D / A_D: True` with its negative control `False`;
    `def:Uent … references regions A,B / I(A:B): True` with its negative control `False`;
  - `Missing-step sub-problem 2 … names H_D: True | names U_ent: True`,
    `states an exclusion of smoothed regions: False`, `mentions any 'smooth*' word: False`;
  - `ch03: 'slowly varying field' inside ass:dictionary: True`;
    `appH: (H2) consumption-domain clause present verbatim: True`;
  - final line `REGION-CLAUSE CHECK PASS (r2)`, exit 0, empty stderr.
  The script exits 1 on any failure, including a dead positive control or a dead negative
  control.

Round-1 artifacts, retained byte-identical for audit (see D6):

- `check_dictionary_regions_323.py` — `sha256
  0890c8506e13b7a983dd3d7e8a3409faf8772b1531eee7884a9903e8b578d1a4`, 6,928 B, LF, no BOM.
  Known defects (review-r1 F3): context-window classification (latent false PASS) and a dead
  `sharpens` branch. **Do not rely on it.**
- `output_check_323r1.txt` — `sha256
  1e8c4c27eb77f9dd0259fe9b2e48a0d70d864233d8df847f5594339eb038bc3c`, 1,109 B.

**Reproduction pack.** One command, one invariant:

```
python -I -B proposals/323-a-admissible-regions-reading/check_dictionary_regions_323r2.py
```

must print `REGION-CLAUSE CHECK PASS (r2)` and `region-cut hits (must be 0): 0`, with CTRL-A and
CTRL-B both `fires = True` and both negative controls `False`. This is a mechanics/reading check
only; the mathematics and the readings (C1-C7, C10) are established by the direct reads cited
above, and the script's scan is a corroborating control, not a proof.

## Decisions Taken

- **D1 (target).** Proceed with the dispatched target `A.omega-eps-admissible-regions-reading`
  (`next_3`), unchanged from round 1. Verified against the current sources: the edge is `untried`,
  `closure_relevance: gate`, and its `requires_symbols` were genuinely un-supplied. Favouring the
  infrared derivation: resolving the misattribution prevents `next_1`/`next_2`/`next_4` from
  being run against a non-existent `ass:dictionary` region constraint.
- **D2 (method).** Resolve by **clearly-flagged scope resolution**, not by derivation. A
  derivation-grade answer would require establishing sub-problem 2 (the matrix-to-modular map),
  which is the full Problem A missing step and is out of scope for one package. Rejected
  alternative: attempting to derive the region admissibility, an unbounded detour into the open
  Problem A target. Unchanged in round 2; F1 does not require new mathematics.
- **D3 (no manuscript edit).** Propose no text change, unchanged in round 2 and now confirmed by
  the gatekeeper: appH L3164 is correctly stated as conditional and remains conditional; my
  reading does not make it false, so no correction is warranted, and `PRIOR-CLAIM-ERROR` is not
  raised. Adding a scope statement about `ass:dictionary` to the manuscript would be a 3(c)/M5 /
  author-gated package and is not proposed. Rejected alternative: editing appH L3164 to say "the
  dictionary consumes no regions".
- **D4 (readings recorded, none chosen).** Record readings R1, R2 and R3 (§4) rather than
  choosing one, because the sources force none. Round 2 adds R3 and demotes R1's location clause
  to "possible intent, not sourced". This favours honesty over a decisive-sounding claim.
- **D5 (RESEARCHER-DECISION — resolved: option (c), with (a) first).** The corrected reading
  anchors the relocated question to the assumption's **consumption domain** — the slowly varying
  matrix-valued field class, ch03 L365, with appH L3590 hypothesis (H2) quoted verbatim — *and*
  retains the round-1 statement of where regions enter (`def:rhoD`, `def:Uent`, the Jordan cut)
  in its sourced form only, with the explicit scope limit that this is a claim about where regions
  appear, not about which object decides admissibility. Sub-problem 2 is named as the nearest
  open target the sources name, with the recorded fact that it does not mention smoothing.
  *Reason.* (a) is the only option with a source anchor for what appH L3164's antecedent can
  mean, so it must come first; but option (a) alone would discard C3, which the gatekeeper
  independently re-derived and verified, and C3 is what makes the resolution operationally useful
  to `next_1`/`next_2`/`next_4`. Option (c) keeps both and loses nothing, provided (b) is stated
  only as far as it is sourced. *Rejected:* **(b) alone** — it is the unsourced location claim F1
  flags, and the proposal's own C8 concedes no source decides it; **(a) alone** — it would drop
  an established, independently verified fact and weaken the package's usefulness at the chain
  level. The choice favours the infrared derivation because it keeps the chain-level routing
  information while removing the clearance-of-the-assumption-level implication.
- **D6 (F3 — resolved: fix the script, do not merely caveat).** New file
  `check_dictionary_regions_323r2.py`; classification is on the matched token with fail-closed
  default (any token not positively identified as non-region counts as a region hit), the dead
  `sharpens` branch is replaced by a stem report, and two positive controls now run through the
  full detect-*and*-classify pipeline, CTRL-B being the exact input on which round 1 returned a
  false PASS. *Reason.* A caveat leaves a latent false PASS in a file future packages may run;
  the fix costs one file and adds regression teeth, which is strictly stronger. *Supersession
  discipline:* the round-1 script and capture are **pinned in `review-r1.md`**, so their bytes are
  left untouched and the fix ships as a new file rather than an in-place edit; both old and new
  hashes are recorded above. *Rejected:* leaving the script with a caveat only.
  *Honest note:* the first draft of my negative control for `def:Uent` renamed only one of the
  pattern's four alternatives and therefore still fired; it was caught by running the script, and
  the committed version renames every alternative generically. The round-1 script is unaffected by
  this.
- **D7 (deviation from the gatekeeper's literal snippet — narrowed for sourcing).** The corrected
  snippet opens with "A region cut `1_R` or `\chi_s` is not an object of the class the assumption
  quantifies over." That is a class-membership claim. The sources do not settle it: in the
  passages read, "slowly varying" carries no quantitative definition (the gatekeeper records the
  same), so membership of a region-restricted configuration in that class is undetermined. Round 2
  therefore states the sourced part — the assumption's syntax contains no region variable, no
  region cut and no region quantifier — and then states explicitly that whether a
  region-restricted configuration, sharp or smoothed, lies in the slowly varying field class is
  not decided by the assumption and is not examined here. This is a narrowing, not a strengthening,
  and it keeps the resolution from asserting the very kind of unsourced scope claim F1 removes.
  Flagged for the gatekeeper to check.

## Milestone assessment

**Routine — no MILESTONE.md trigger.** This package derives no critical-path step, establishes no
new no-go that redirects a target beyond its stated scope, finds no prior accepted claim to be
wrong (appH L3164 is a hedged conditional; `PRIOR-CLAIM-ERROR` is not raised), proposes no
status/priority/completion change, and makes no structural or scope change to the core. Round 2
changes no classification of any existing claim from what round 1 established; it removes two
over-reaches, adds one established source-reading claim (C10), and fixes the package's own
tooling. The gatekeeper decides; I assess "none".

## Status-label recommendation

None. The current critical-path list is re-derived from ch17 L720-752 (read this round) and the
problem-ledger appendix (appH `app:status`): at the full-GR / matrix-derived scope Chapter 17
requires A, B, C, D1, E, F, G-derived and N; H, I, J remain optional within their stated scopes.
Problem A stays `Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion:
PROGRAMME CONDITIONAL` (appH L16-17). No label is affected by this package, and none is proposed.
(The D1/G-derived vs D/G naming discrepancy between CLAUDE.md rule 1 / Chapter 17 and the
problem-ledger appendix is a pre-existing carried author question, untouched here.)

## Author decision needed

**None.** This package resolves a scope question within the NAMCG core, changes no label, and
makes no structural change. The three readings R1/R2/R3 are recorded for the gatekeeper and the
planner, not escalated to the author. The RESEARCHER-DECISION of round 1 is resolved here (D5) and
is not escalated. The carried protocol-3(a) full-scan author question and the D1/G-naming author
question are pre-existing and are not re-raised or resolved here.

## Remaining open step

The edge's `requires_symbols` are supplied (C1-C7, C10), but the **underlying
region-admissibility question is not closed**. To close it, one would need to establish Missing-step
sub-problem 2: an error-controlled identification of the algebraic inclusion generated by `K_0`
(or of `[\hat X,\Phi]`) with `H_D` of a causal diamond or with `U_{\mathrm{ent}}[I(A:B)]`, for the
general (non-quadratic) matrix model before the composite metric is defined (appH
L3570-3574), **and** to decide within that identification whether the modular data admit the
smooth non-projection profile `\chi_s` (C8). That is the full Problem A target and remains OPEN.
Until then:

- `next_1`/`next_2` are not blocked by an `ass:dictionary` region clause (the assumption's syntax
  contains none), but this does not clear the assumption level: whether a region-restricted
  configuration, sharp or smoothed, lies in the slowly varying field class on which the
  dictionary is consumed (appH L3590, (H2)) is not decided here, and the relevance of their output
  is gated on the modular-data / sub-problem-2 identification;
- `next_4` remains blocked on its own missing input (which *observable* the dictionary consumes),
  which this package does not answer;
- the sharp-region tension at appH L3164 stays conditional, now recorded as a question that is
  not an `ass:dictionary` question, whose nearest named open target is sub-problem 2 and whose
  assumption-level hook, if any, is the slowly varying field class;
- the smooth-profile admissibility itself (C8) is untouched and open.

## Special instructions for the gatekeeper

- **Scope limits.** This package asserts only C1-C7, C9 and C10 and classifies C8. It does
  **not** claim to decide whether the modular data admit `\chi_s`, does **not** claim
  `ass:dictionary` is derived, and does **not** claim the edge is "closed" in the sense of
  resolving the smooth-profile admissibility. The discharge is of the `requires_symbols` (the
  reading is supplied), and it is a scope resolution, not a derivation.
- **What must not be asserted.** Do not let the result be read as "smoothed regions are
  admissible" or "sharp regions are required" for `ass:dictionary` — the assumption's syntax has
  no region clause, so neither branch applies to it. Do not read the withdrawal of the
  "no mechanism" sentence as a claim that local identifications *can* consume regions; round 2
  asserts neither direction. Do not read C3 as locating the admissibility question in the modular
  data (that is the F1 removal). Do not read C7 as forcing R1, R2 or R3. Do not read C10 as
  supplying a quantitative definition of "slowly varying" — none is recorded in the passages
  read. Do not treat the mechanical scan as a proof of C1-C6; it is a corroborating control with
  firing positive controls and negative controls that report False.
- **What to re-check.** (i) Re-read `ass:dictionary` (ch03 L361-380) in full and confirm no
  region variable is consumed, and that L365 is the only class-restricting hypothesis;
  (ii) confirm the appH L3590 (H2) fragment is present verbatim and that it is the manuscript's
  own usage, not an interpretation; (iii) confirm the Missing-step sub-problem 2 text (appH
  L3566-3576) mentions no `smooth*` word and states no exclusion; (iv) confirm `def:rhoD` /
  `def:Uent` are where the regions enter and that neither is `ass:dictionary`; (v) confirm appH
  L2640/L2681 and appH L3150; (vi) **check D7** — whether narrowing the snippet's first sentence
  to the syntax statement is acceptable, or whether the gatekeeper prefers the literal snippet
  (in which case the class-membership claim would need a source); (vii) re-run
  `check_dictionary_regions_323r2.py` and confirm the output matches `output_check_323r2.txt`,
  that CTRL-B fires (it is the F3(a) regression control), and that the round-1 script and capture
  are byte-unchanged at the hashes recorded above; (viii) confirm no manuscript file is touched
  (`git status` should show only this proposal folder's new files and the pre-existing
  `reports/ledger.md` modification).
- **Conflation guard.** This edge is **not** `A.dictionary-free-region-diamond-identification`
  (the error-controlled identification with `H_D`/`U_{\mathrm{ent}}` without `ass:emergent-op`),
  **not** `A.omega-eps-dictionary-observable-cancellation` (`next_4`, the observable clause), and
  **not** `A.omega-eps-compact-support-profile-fixed-width` (`next_2`, the derivation this reading
  would gate). The frontier records this on the edge (`conflates_with`, L5630); it is honoured
  here.
- **Pins.** appH PRE/POST unchanged by this package (no splice). Current appH
  `sha256 21f9e956…` / 1,811,292 B / 10,836 CRLF / 0 bare LF; ch03 `53b06783…` / 38,966 B / 934
  CRLF; ch06 `76319b1d…` / 26,809 B / 576 CRLF; ch17 `d21372c7…` / 40,850 B / 810 CRLF. No build
  was run (no manuscript change, no margin risk). This proposal file itself cannot contain its
  own hash; it is reported to the orchestrator in the round-2 return message.