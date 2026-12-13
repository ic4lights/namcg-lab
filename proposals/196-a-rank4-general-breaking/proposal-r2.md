# Proposal 196-a-rank4-general-breaking, round 2

Item 196, continuous run, chain 4. Problem A / `sec:status-A`. Insert-only package,
revision round addressing `review-r1.md` (sha1 `78d0738b73e7cec9c9f49ac8fb6d731cb4651cb5`,
verdict `ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: none | PROGRESS: first | OPEN: 0/1`).
Branch `local/gpu` (unchanged); no git write commands; nothing outside this folder touched.
All r1 files are kept byte-identical as the audit trail (hashes in Verification scripts);
the retired r1 pins are not reused.

---

## Result

**Revision round: the r1 mathematics is unchanged; two payload sentences and two
ride-along notations are corrected, and the three F-2 documentation items are
recorded with new verification.**

The gatekeeper re-derived all three theorems independently and found the mathematics
sound. Round 2 addresses every finding:

1. **F-1 (major, payload L12) — fixed.** The equivalence sentence is now true: the
   breaking side reads "every member that is **not almost-everywhere lifted** breaks
   the cubic term" (gatekeeper's corrected snippet, applied verbatim). Under the
   manuscript's pointwise reading of "lifted" the r1 sentence was false: the
   gatekeeper's counterexample — `N = {|q+1/2| = 1/2}`, `phi_0 = i` on the upper half
   of `N`, `-i` on the lower half, `1` elsewhere — is measurable, unimodular, satisfies
   the family condition at every point, is not pointwise lifted, yet `D = 0` a.e. The
   counterexample is now encoded as a check tooth (verify196_r2.py Part E, E1-E5, all
   passing / firing), so the a.e.-class reading is backed by a reproducible witness.

2. **F-3 (minor, payload L13) — fixed.** The transported-`psi` clause now states the
   direct consequence accurately (gatekeeper's corrected snippet, applied verbatim):
   `psi` "then obeys the homomorphism equation **off that locus**, and the circle and
   radial factors are **each forced** to be a character, so `phi` is lifted". The
   stronger phrase "is then a continuous homomorphism of `C*`" described the conclusion
   of the circle-Fourier + radial-forcing + combination argument, not a direct
   consequence of `D = 0` off the singular locus.

3. **F-2 (minor, proposal-level) — recorded.** The r2 derivation section below records:
   (a) the family-condition automatic lemma (every measurable a.e. homomorphism on `C*`
   is automatically a family member; the diffeomorphism `f(r,s) = (rs, 1/s)` of
   `C* x C*`, inverse `(u,v) -> (uv, 1/v)`, Jacobian `-1/s`; Fubini gives
   `psi(s)psi(1/s) = 1` a.e.; hence the unrestricted and family-restricted rigidities
   coincide and the isolation is exact); (b) the a.e.-class reading of
   lifted/non-lifted with the F-1 counterexample as the reason the pointwise reading
   fails; (c) the radial forcing argument (same-sign pairs give continuous semigroup
   homomorphisms on each half-line, hence `e^{is+-t}`; cross terms force `s_+ = s_-`;
   `C3` is a sanity check, not the forcing). All three are verified in Parts E and F
   of verify196_r2.py.

4. **R-1 (notation) — taken.** The character's radial exponent is now `alpha`, matching
   the recorded lifted family (appH L1651: `(|1+q|/|q|)^{i alpha} e^{i n arg((1+q)/q)}`);
   the payload transports that family, so it carries its symbol.

5. **R-2 (closer consistency) — taken.** The closer restores "of
   `Definition~\\ref{def:rhoD}`" / "of `Definition~\\ref{def:Uent}`", matching the
   item-193/194/195 closer form (appH L1656, L1667, L1699). Both labels are verified
   present in `chapter_labels()` (defined in ch06 at L133 and L293); the generator pins
   exactly one `\\ref` per definition and the kit label guard checks all 598 chapter
   labels.

6. **R-3 (advisory, proposal-level) — taken.** The target-choice headline is aligned
   with the gatekeeper's adjudication: the head edge's N5 route is **not** "blocked" —
   the literal state-based instantiation is blocked by the recorded obstruction
   (appH L1141-1142: no faithful normal state of the irreducible algebra has `sigma^P`
   as its modular group), the weight-based GMA-type-condition variant is statable on the
   recorded data but unequipped (no published theorem), and its most likely negative
   outcome repeats item 194's bounded non-derivability shape (deprioritized under rule
   2a). The target choice itself (general-breaking over the head edge) is unchanged and
   still stands on derivation-first grounds.

**Not claimed (unchanged from r1):** the general breaking statement for arbitrary
measurable non-lifted members; `{D=0}` null for general continuous `phi` (positive
measure only); the selection of `j_P`; anything in Problem A beyond this mechanism
sub-step. **Disjunct taken: bounded** (r1, unchanged): the continuous sub-case is
derived; the measurable case is reduced and isolated as open.

The page count of the compile certificate moved 531 -> 533; this was investigated to
completeness (bisection table below) and is a benign page-break cascade from the
combined text growth: 0 Overfull hbox, 0 undefined references, all probes present.

---

## Target and status

**Edge:** `A.map.rank4-general-breaking-statement` (`reports/graph/frontier.yaml`
L2045-2063; re-read live this round: `state: untried`, `prior_attempts: []`, `rank: 4`,
ordered first in its band in `dispatch_order_post119`).

**Original target (verbatim, frontier `requires_symbols[0]`, L2048):** "the analytic
non-vanishing: a proof that the cocycle defect `D = phi(q_1)phi(q_2) - phi(q_3)` is
nonzero a.e. for EVERY non-lifted measurable unimodular phi (equivalently, that the
defect functional vanishes identically iff the cocycle equation holds -
proposal-r2.md L438-441), upgrading the two item-195 finite-grid witnesses to a
theorem; the two witnesses (`e^{is Im q}`, `e^{is tanh(Im q)}`, appH L1694) are the
special cases it must contain".

**Parent problem status (problem-ledger appendix, `chapters/appH-microscopic-proofs.tex`
L15-20, label `sec:status-A`; read live this round):** "Status: OPEN. Priority:
CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL. The
general matrix-to-modular map remains unproved." Chapter 17 (`ch17-agenda.tex`
L377-392, read live this round): Problem A "OPEN; CRITICAL PATH for the matrix-derived
label"; a derivation must specify the Hilbert space, Weyl map, continuum limit, and
error at each order in `Theta`.

**Classification of this edge:** PROGRAMME-CONDITIONAL (a mechanism sub-step of
Problem A). This package does **not** make it DERIVED: the edge's full target
(measurable case) is open; only its continuous sub-case is derived. PRE is unchanged
(sha1 `9934403e9c7d744b941e291ac07bf7ce81cc4bf1`, 1,184,650 B — re-hashed before
pinning; the ` M` in git status is the pre-existing item-195 integration, already in
PRE).

**Dependencies (re-verified live, unchanged):** appH L1669-1699 (integrated item-195
paragraph — defect functional with composition law L1689-1692, lifted-family vanishing
L1693, the two witnesses L1694, invariant-subgroup classification L1695); appH
L1636-1657 (item-193, lifted family; the `alpha` notation at L1651 is the symbol R-1
adopts); appH L1658-1668 (item-194); appH L1374 (the family and input (a));
appH L1141-1142 (the Plancherel-weight obstruction, used in the R-3 adjudication);
ch03 L143 `eq:Smatrix`.

---

## Source reading

**Digest + targeted reads.** Digest freshness on this permanently-dirty tree is weak;
the live pins below were re-hashed directly. Read in full this round:
`review-r1.md` (the authoritative gatekeeper review, all 140 lines);
`proposal-r1.md` (all 486 lines); `payload_src_r1.tex`; `make196_r1.py`;
`verify196_r1.py` + output; `cert196_r1.py` + output; `splice-r1.txt`; appH L10-24
(Problem A ledger label, live); appH L1640-1719 (item-193 lifted family with the
`alpha` notation at L1651, item-194/195 paragraphs, the two-line Missing-step anchor
L1701-1702, Problem B head); `ch17-agenda.tex` L375-399 (Problem A and E entries,
live); the frontier edge definition (live, L2045-2063); `scripts/payload_kit.py`
guards/escape section (the `ORPHAN_NAMES` lookbehind excludes `\\alpha` preceded by a
backslash — verified safe for the R-1 change; `ESCAPE_TAIL` matches only line-initial
tails — `rhoD` is mid-line, verified safe); ch06 L133/L293 (`def:rhoD`/`def:Uent`
label definitions, via grep). No unreadable files. **No full scan**: protocol 3(c)
does not fire — the payload is insert-only, changes no definition, assumption, scope
statement or status passage, with zero status tokens (verified by the kit guards on
the payload bytes). PRE re-hashed before pinning (Verification scripts).

---

## Research and reasoning

### The r1 -> r2 payload diff (sentence level)

Exactly four of the sixteen payload lines changed (surgery_r2.py per-line record;
every other line byte-identical to r1):

- **L10 (R-1, +2 B).** `\\psi(\\mathsf r)=\\lvert\\mathsf r\\rvert^{\\mathrm is}...\\qquad
  \\mathrm s\\in\\mathbb R` becomes
  `\\psi(\\mathsf r)=\\lvert\\mathsf r\\rvert^{\\mathrm i\\alpha}...\\qquad
  \\alpha\\in\\mathbb R` — the radial exponent `s` becomes `alpha`, the symbol of the
  recorded lifted family (appH L1651).
- **L12 (F-1, +26 B).** "the statement that **every non-lifted member** breaks the
  cubic term" becomes "the statement that **every member that is not
  almost-everywhere lifted** breaks the cubic term". Gatekeeper's corrected snippet,
  verbatim; the a.e.-class reading is explicit in both halves of the equivalence (the
  rigidity half already read "agrees almost everywhere with a continuous character").
- **L13 (F-3, +46 B).** "the transported `\\(\\psi\\)` **is then a continuous
  homomorphism of `\\(\\mathbb C^{*}\\)`, hence a character, and** `\\(\\varphi\\)` is
  lifted" becomes "the transported `\\(\\psi\\)` **then obeys the homomorphism equation
  off that locus, and the circle and radial factors are each forced to be a character,
  so** `\\(\\varphi\\)` is lifted". Gatekeeper's corrected snippet, verbatim.
- **L16 (R-2, +58 B).** The closer restores "of `Definition~\\ref{def:rhoD}`" and "of
  `Definition~\\ref{def:Uent}`" after `H_D` and `U_{\\mathrm{ent}}`.

SRC delta: +132 B (3,265 -> 3,397); INS delta: +132 B (3,284 -> 3,416, CRLF count
unchanged at 17).

### F-1: the a.e.-class reading, and why the pointwise reading fails

The manuscript's established definition of "lifted" is pointwise (item 193, appH
L1651: lifted = the explicit formula family; L1693: the cocycle equation
"characterizes the lifted family"). Under that reading the r1 equivalence was false.
The counterexample (gatekeeper's, now encoded as Part E of verify196_r2.py):

- `N = {|q + 1/2| = 1/2}` — a circle in `C` (null in `C`, symmetric under
  `q -> -1-q`: the point reflection about `-1/2` swaps the two halves of `N`);
- `phi_0 = i` on the upper half of `N` (`Im q > 0`), `-i` on the lower half
  (`Im q < 0`), `1` elsewhere (including `q = 0, -1`, which lie on `N` with `Im q = 0`;
  the convention is immaterial a.e. and keeps the family condition exact there);
- **measurable**: piecewise constant on measurable sets (E1: `|phi_0| = 1` everywhere);
- **family condition at every point** (E2): for `q(theta) in N`, `-1-q(theta) =
  q(theta+pi) in N` and the halves swap, so `conj(phi_0(-1-q)) = phi_0`; at `q = 0, -1`
  both values are `1`. Residual 0 on a 20,001-point `theta` grid;
- **not pointwise lifted** (E3): `phi_0` differs from `1` on `N` (`|phi_0 - 1| =
  sqrt 2` on the upper half); `C \\ N` is open and dense, so a continuous lifted member
  agreeing with `phi_0` off `N` would be identically `1` by continuity — contradicting
  `phi_0 = i` on the upper half of `N`;
- **`D_{phi_0} = 0` a.e.** (E4): off `N`, `phi_0 = 1`, so `D = 1*1 - 1 = 0` for every
  pair whose `q_1, q_2, q_3` all avoid `N` (verified on all 6,191,202 off-`N` grid
  pairs, max `|D| = 0`; every nonzero-`D` pair touches `N` — the lattice contains 12
  exact points of `N`, e.g. `0, -1, -0.5 +- 0.5i, -0.1 +- 0.3i`); the touching set is
  null: the annulus `{||q+1/2| - 1/2| < eps}` has area `2 pi eps -> 0` (symbolic
  limit), Fubini handles the `q_1, q_2` factors and the smoothness of `q_3` off the
  pole the `q_3` factor.

So `phi_0` would be a counterexample to the breaking statement under the pointwise
reading, while satisfying every hypothesis placed on a "non-lifted" member. The
equivalence therefore holds only with "lifted/non-lifted" read modulo null sets — the
r2 L12 correction. (E5 fires: the conjunction of the four verified properties is the
tooth that kills the pointwise reading.) Note the a.e.-class reading is the natural
one for this object: the defect is an a.e.-defined analytic condition (`D = 0` a.e. is
what the defect functional integrates against), and `phi_0` vs `1` differ only on a
null set, hence define the same `L^infty` multiplier.

### F-3: what follows directly, and what is derived

From `D = 0` a.e. and continuity of `D` off the singular locus, the direct consequence
is `D = 0` everywhere off the locus, i.e. (transporting) `psi(r_1)psi(r_2) =
psi(r_1 r_2)` for all `(r_1, r_2)` off the antidiagonal `{r_1 r_2 = 1}` — with `psi`
undefined at `r in {0, 1}`. "A continuous homomorphism of `C*`" (domain `C*`, equation
everywhere) is the **conclusion** of the full argument, not a direct consequence; the
r1 wording ("is then ... hence") claimed the direct consequence. The argument that
delivers it (all steps now recorded and checked):

1. **Circle factor.** `psi|_{S^1 \\ {1}}` obeys the equation a.e. on `S^1 x S^1` (the
   excluded set `{z_2 = zbar_1}` and pairs at `r = 1` are null); the Fourier identity
   (C2, with teeth: a two-delta non-character violates the constraint) forces
   `psi_hat` to be a single delta, so `psi|_{S^1} = z^n` (upgraded by continuity).
2. **Radial factor (F-2(c), the forcing).** With `f(t) = psi(e^t)` on `R \\ {0}`:
   same-sign pairs always have `t_1 + t_2 != 0` (F3: min `|t_1+t_2| = 0.02 > 0` over
   the half-line grids; opposite-sign pairs include the excluded antidiagonal `t_2 =
   -t_1`, min `|t_1+t_2| = 0`), so each half-line restriction is a continuous semigroup
   homomorphism `(0, inf) -> S^1` with **no excluded set**, hence `e^{is+-t}`
   (continuous lift + constant-defect argument). Cross terms force `s_+ = s_-` (F4
   tooth: a piecewise `f` with `s_+ != s_-` violates the equation on > 0.9 of
   opposite-sign samples for four off-default `(s_+, s_-)` pairs; control: `s_+ = s_-`
   gives defect 0 off the antidiagonal). Then `f(t) -> 1` as `t -> 0` and `f(0) := 1`
   extends. **`C3` is a sanity check** (it verifies `e^{ist}` is a character), not the
   forcing argument.
3. **Combination (F5).** For `r` with `|r| != 1`, the pair `(|r|, r/|r|)` avoids the
   antidiagonal (`r_1 r_2 = r != 1`), so `psi(r) = psi(|r|) psi(r/|r|) = |r|^{is}
   e^{in arg r}`; both sides continuous, agreeing on a dense open set, hence on all of
   `C \\ {0,1}`; `phi` is exactly the lifted formula.

The contrapositive is unchanged: continuous non-lifted `phi` has `{D != 0}` of
positive measure — "breaks" in the r1 decision-3 reading (defect functional not
identically zero). For continuous `D` the functional-level, a.e. and pointwise
vanishings coincide, so L13's "breaks" is unambiguous.

### F-2(a): the family-condition automatic lemma (recorded this round)

**Lemma.** Let `psi: C* -> S^1` be measurable with `psi(r_1)psi(r_2) = psi(r_1 r_2)`
for a.e. `(r_1, r_2)`. Then `psi(s)psi(1/s) = 1` for a.e. `s`; equivalently
`psi(s) = conj(psi(1/s))` a.e., i.e. every measurable a.e. homomorphism is
automatically a family member.

**Proof** (the gatekeeper's; standard measure theory, no new physics; verified as
F1a-e and F2 in Part F). Let `E` be the full-measure solution set. The map
`f(r,s) = (rs, 1/s)` is a global diffeomorphism of `C* x C*`: its inverse is
`(u,v) -> (uv, 1/v)` (F1a-d: both compositions are the identity symbolically), and its
Jacobian is `[[s, r], [0, -1/s^2]]` with determinant `-1/s != 0` on `C*` (F1e). Hence
`E ∩ f^{-1}(E)` is full measure; on it `psi(r)psi(s) = psi(rs)` and
`psi(rs)psi(1/s) = psi(r)`, so unimodular cancellation gives `psi(s)psi(1/s) = 1` on
`E ∩ f^{-1}(E)`, and Fubini gives it for a.e. `s`. For unimodular values
`conj(w) = 1/w` (F2), so the lemma is exactly the family condition a.e.

**Consequence for the equivalence.** The reverse direction (B => R) of Theorem 1 needs
every measurable a.e. homomorphism to correspond to a family member; the lemma supplies
this. Moreover the unrestricted rigidity `R` equals the family-condition-restricted
`R_F`, so Theorem 3's isolation names exactly the right statement — the isolation is
exact, not an artifact of the restriction. (For the model case — a character — the
lemma's conclusion was re-checked numerically at three off-default `(alpha, n)`,
max residual 4.5e-15.)

### F-2(b): the a.e.-class reading

Recorded above under F-1: "lifted/non-lifted" in the equivalence is read modulo null
sets; the F-1 counterexample `phi_0` is the reason the pointwise reading fails. The
payload's L12 now carries the a.e. qualifier on the breaking side; the rigidity side
already read "agrees almost everywhere".

### R-3: the head-edge N5 ruling, aligned with the adjudication

The r1 target-choice item 2 said the head edge's strongest new route is "template-only
and obstruction-blocked". The accurate ruling (review-r1.md adjudication, adopted here
for the pathfinder's re-ranking):

- The Buchholz-Dreyer-Florig-Summers geometric-modular-action program (scout N5,
  arXiv math-ph/9805026; scout-verified) is a selection principle for **states** on
  nets of local algebras. NAMCG's recorded modular object `sigma^P` is the modular
  group of the Plancherel **weight**, and appH L1141-1142 records that `phi_P(1) =
  inf` and that no faithful normal state of the irreducible algebra has `sigma^P` as
  its modular group. The **literal state-based instantiation** of GMA is therefore
  blocked by recorded mathematics.
- The scout's sub-lemma as formulated — a **weight-based** GMA-TYPE condition on the
  recorded rank-4 data (the flow `Ad h_P^{it}` as the modular-type object, the symmetry
  class appH L1354-1358 as the candidate group) — is statable on the recorded data:
  the obstruction constrains the phrasing (no states' modular groups), it does not rule
  the route out. The route is **OPEN but unequipped** (no published theorem; a
  researcher-originated formulation).
- Its most likely negative outcome ("prove the condition is not determined by anything
  the matrix theory fixes") repeats item 194's bounded non-derivability shape,
  deprioritized under rule 2a.
- The head edge remains the chain-4 head (rank 3 above rank 4) on the frontier's own
  ladder. The r1 target choice (general-breaking over the head edge) stands on
  derivation-first grounds unchanged: the general-breaking object is fully recorded
  (appH L1689-1695), untried, and derivation-grade either way (theorem or honest
  isolation).

### Page-count investigation (531 -> 533)

The r2 certificate reports 533 pages where r1 reported 531. Since 132 source bytes
(~2 rendered lines) cannot plausibly add two pages by length alone, the change was
bisected by compiling the four single-change variants and combinations out-of-repo
(`bisect_pages_r2.py`, `bisect_pages_r2b.py`):

| payload | SRC bytes | pages | overfull >2pt |
|---|---|---|---|
| r1 (re-verified twice) | 3,265 | 531 | 0 |
| r1 + A (R-1 alpha only) | 3,267 | 531 | 0 |
| r1 + B (F-1 only) | 3,291 | 531 | 0 |
| r1 + C (F-3 only) | 3,311 | 531 | 0 |
| r1 + D (R-2 only) | 3,323 | 531 | 0 |
| r1 + B + C | 3,337 | 531 | 0 |
| r1 + B + C + D (= r2 text, no alpha) | 3,395 | 533 | 0 |
| r2 full (A+B+C+D) | 3,397 | 533 (twice) | 0 |

The jump is a page-break cascade: each single addition (and the two-addition
combination) stays at 531; the full text set (~133 rendered characters, ~2 lines)
crosses the page-shape threshold at the insertion point and the shifted content
adds two pages at the tail. Benign for the build: 0 Overfull hbox (max 0.000pt),
0 undefined references, 0 multiply-defined, all probes present in every variant.
No payload change is warranted; the record is kept so the gatekeeper does not
mistake the page delta for a payload defect.

### Literature checked vs not verified (unchanged from r1)

The "no published theorem" status for the measurable a.e. rigidity remains the scout's
negative-search record (`reports/sme-scout-20261211-2002.md`), **not independently
re-verified** (the r1 targeted searches were inconclusive). The payload makes no
literature claim; no `\\cite` is added; no bibliography entry is introduced. The
gatekeeper's ranked avenue 1 (recast `D` as a measurable cocycle / difference-operator
object and run a Steinhaus/automatic-continuity argument, Meyerovitch-Solan
2306.15979 as the recorded template) is recorded in Remaining open step for the
pathfinder; citing it would require the bib pipeline (citecheck + `append_bib`), which
is not part of this package.

---

## Claim classification

| Claim | Class |
|---|---|
| Transport identities A1-A8 | **Established** (symbolic/numeric, verify196_r2.py Part A; identical values to r1) |
| Theorem 1: breaking statement (a.e.-class "lifted") <=> measurable a.e.-character rigidity on `C*` | **Established** (equivalence; neither side proven) |
| F-1 counterexample `phi_0`: measurable, unimodular, family-condition-satisfying, not pointwise lifted, `D = 0` a.e. | **Established** (verify196_r2.py E1-E5; E5 tooth fires) |
| F-2(a) automatic lemma (`psi(s)psi(1/s) = 1` a.e.; `R = R_F`) | **Established** (F1a-e, F2; standard measure theory; the gatekeeper's proof, re-derived here) |
| F-2(c) radial forcing (half-line semigroups + cross terms force `s_+ = s_-`) | **Established** (F3-F5; `C3` recorded as a sanity check, not the forcing) |
| Theorem 2: continuous `phi`, `D = 0` a.e. => `phi` lifted; continuous non-lifted => defect functional not identically zero | **Established derivation** (the positive sub-lemma; unchanged from r1) |
| Witness corollary: the two item-195 witnesses break the cubic term | **Established** (special case of Theorem 2 + explicit non-liftedness B2/B3) |
| Theorem 3: measurable case reduces to a.e. character rigidity on `C*` | **Established** (isolation); the a.e. rigidity itself is **unresolved** |
| "No published theorem covers the measurable a.e. rigidity" | **Input** — scout negative-search record; **not independently re-verified** |
| Pointwise reading of the breaking statement | **False** (the F-1 counterexample; recorded, not claimed as a result) |
| `{D=0}` null for general continuous non-lifted `phi` | **Not claimed** (positive measure only; holds for the real-analytic witnesses only) |
| The general breaking statement for arbitrary measurable non-lifted `phi` | **Unresolved** (open; the edge's full target) |
| Selection of `j_P`; symmetry class fullness; background-fixed reading; regulated trace; dictionary assumption | **Out of scope** (unchanged) |

---

## Proposed changes

**One file, one insert-only paragraph.** `chapters/appH-microscopic-proofs.tex`,
inserted **before** the unique two-line Missing-step anchor, immediately after the
integrated item-195 paragraph (appH L1669-1699) and before `\\paragraph{Missing step.}`
(appH L1701). The r2 payload **supersedes** the r1 payload; the r1 payload was never
integrated, so no manuscript text is replaced or removed — there is no stale r1 text
in the manuscript.

**Anchor (quoted, occurs exactly once; the single-line heading `\\paragraph{Missing step.}`
occurs 9 times and is never the anchor):**

```latex
\paragraph{Missing step.}
An error-controlled identification of the algebraic inclusion generated
```

The anchor is preceded by a CRLF blank line (verified). The payload is spliced before
it; the item-195 paragraph and everything above it are kept byte-exact (insert-only,
proved by POST-minus-INS == PRE slicing).

**Payload (LF source `payload_src_r2.tex`; CRLF-normalised INS pinned by sha1):**

```latex
\paragraph{The family defect as character rigidity: the reduction and the continuous case.}
Keep the background with its signs \(w_k\), the multiplicity space \(\mathfrak K=L^2(\mathbb C,\mathrm d^2\mathsf q)\) with \(\mathsf q=\zeta'/(\zeta-\zeta')\), the family \(\mathcal Y(1\otimes\mathsf V)\mathcal Y^*\) with unimodular multiplier \(\varphi(\mathsf q)\) obeying the family condition \(\varphi(\mathsf q)=\overline{\varphi(-1-\mathsf q)}\), the composition law \(\mathsf q_3=\mathsf q_1\mathsf q_2/(1+\mathsf q_1+\mathsf q_2)\), and the third-order defect \(\varphi(\mathsf q_1)\varphi(\mathsf q_2)-\varphi(\mathsf q_3)\) of the preceding paragraph.
The transport
\[
\mathsf r=(1+\mathsf q)/\mathsf q,\qquad \mathsf q=1/(\mathsf r-1),
\]
carries the composition law to the product \(\mathsf r_3=\mathsf r_1\mathsf r_2\) and the family condition to \(\psi(\mathsf r)=\overline{\psi(1/\mathsf r)}\) for \(\psi(\mathsf r)=\varphi(1/(\mathsf r-1))\); it is a diffeomorphism off the null set \(\{1+\mathsf q_1+\mathsf q_2=0\}\cup\{\mathsf q=0,-1\}\), so almost-everywhere conditions pass in both directions.
Under it the lifted family becomes the continuous characters of \(\mathbb C^{*}\),
\[
\psi(\mathsf r)=\lvert\mathsf r\rvert^{\mathrm i\alpha}e^{\mathrm in\arg\mathsf r},\qquad \alpha\in\mathbb R,\quad \mathrm n\in\mathbb Z,
\]
and the defect vanishing almost everywhere becomes the homomorphism equation \(\psi(\mathsf r_1)\psi(\mathsf r_2)=\psi(\mathsf r_1\mathsf r_2)\) almost everywhere; the statement that every member that is not almost-everywhere lifted breaks the cubic term is therefore equivalent to the rigidity that every measurable \(\psi\) solving that equation almost everywhere agrees almost everywhere with a continuous character.
For continuous \(\varphi\) the defect is continuous off the singular locus, so its almost-everywhere vanishing forces its vanishing everywhere there; the transported \(\psi\) then obeys the homomorphism equation off that locus, and the circle and radial factors are each forced to be a character, so \(\varphi\) is lifted; every continuous non-lifted member therefore breaks the cubic term, a class that contains the two recorded witnesses.
The remaining step is the measurable rigidity: an almost-everywhere homomorphism on \(\mathbb C^{*}\) need not restrict to the unit circle, where a Fourier argument would force a single character, and its radial factor reduces to the almost-everywhere Cauchy equation on \(\mathbb R\); this rigidity is not established, so the breaking statement remains open beyond the continuous case.
These are an exact reduction of the family defect to character rigidity on the multiplicative group, an exact continuous-case rigidity theorem, and exact symbolic and finite-grid verification of the transport and of the witnesses.
They do not derive the selection of \(\mathsf j_{\mathrm P}\), prove the breaking statement for measurable non-lifted members that are not continuous, prove that the stated symmetry class is the full symmetry group of the action, resolve the reading of a background fixed when the flow shifts \(X_0\), treat a regulated trace or symbols of higher degree, identify \(-\mathrm iK_0\) with \(H_D\) of Definition~\ref{def:rhoD} or \(\mathrm d\Gamma_{\mathrm F}(k)\) with \(U_{\mathrm{ent}}\) of Definition~\ref{def:Uent}, derive the dictionary assumption, and close nothing in Problem~A.
```

**What is kept:** the entire item-195 paragraph (appH L1669-1699) and all text above
it are byte-exact. The Missing-step paragraph and everything below are byte-exact.

**Stale passages elsewhere:** none replaced. The item-195 closer (appH L1699) lists
"prove that every non-lifted family member breaks the cubic term" as not done *by item
195*; that sentence is a scoped record of item 195 and remains accurate. The new
paragraph is additive and immediately qualifies it (continuous case done, measurable
case open); the two paragraphs read as the normal cumulative ledger. No equation is
removed or replaced.

**Hygiene:** zero `Status:` / `CRITICAL PATH` / `PROGRAMME CONDITIONAL` tokens; no new
`\\label`; no `\\cite`; exactly two `\\ref` targets, both pre-existing labels verified
in `chapter_labels()` (`def:rhoD`, `def:Uent`); ASCII; closes with the scoped status
sentence and "and close nothing in Problem~A."; right-margin discipline verified by
the out-of-repo compile certificate (0 Overfull `\\hbox` above 2pt, max 0.000pt).

---

## Verification scripts

All scripts live in this folder and are re-runnable. Expected invariants recorded;
tool output is a check, not a proof. The r1 scripts remain on disk, unmodified, as the
audit trail.

### Reproduction pack (exact commands, expected invariant outputs)

```
python scripts/payload_kit.py selftest
  -> SELFTEST PASS (23 positive controls fired; splice/replace/bib invariants hold)

python -X utf8 proposals/196-a-rank4-general-breaking/verify196_r2.py
  -> final line: ALL CHECKS PASS  (exit 0; deterministic, fixed seeds)
  -> invariants: A2/A5/A6/A8 residuals 0; A4 max 1.4e-15; B1 max < 5e-14;
     B2 nonzero frac > 0.99; E4: 12 lattice points on N, D=0 on all off-N pairs,
     every nonzero-D pair touches N, annulus area 2*pi*eps -> 0;
     F1a-d residuals 0, F1e det = -1/s; F4 nonzero frac > 0.9 for all four
     (s_+, s_-) pairs; F5 deviation 0.
  -> teeth that must FIRE: B4, C2-teeth, D1, D2, D3, E5, F4.

python -X utf8 proposals/196-a-rank4-general-breaking/make196_r2.py
  -> SELFTEST PASS; PRE pin ok; 15 content pins exactly once;
     all CTRL lines fire (kit: 21 CTRL-FIRED; generator: escape-survival,
     closer-presence, continuous-rigidity, F1-ae-class, F3-forced-factors,
     R2-ref-rhoD, R2-ref-Uent, status-token, label, anchor-uniqueness,
     wrong-anchor, blank-line-join, idempotence);
  -> POST   sha1 f9543bad52a0281b7b4b658c01a9ff42af19335d  1188066 B
  -> insert-only: POST minus payload == PRE byte-exact; report -> splice-r2.txt

python -X utf8 proposals/196-a-rank4-general-breaking/cert196_r2.py
  -> final line: CERT PASS
  -> rc [0,0,0,0]; 0 undefined citations; 0 undefined references;
     0 multiply-defined; 0 bibtex warnings; Overfull hbox total 0, >2.0pt 0;
     probes: 'family defect as character rigidity' 1,
     'carries the composition law to the product' 1,
     'the lifted family becomes the continuous characters' 1,
     'breaks the cubic term is therefore equivalent to the rigidity' 1 (F-1),
     'obeys the homomorphism equation off that locus' 1 (F-3),
     'this rigidity is not established' 1,
     'and close nothing in Problem A.' 16; git diff --check clean, control FIRED;
     scratch outside the repo, removed.

python -X utf8 proposals/196-a-rank4-general-breaking/surgery_r2.py
  -> per-line diff: exactly lines 10, 12, 13, 16 changed; all others byte-identical;
     r1 source untouched (sha1 a185c6e0a1106393da9ec8ed29dc4229aa3439fd).

python -X utf8 proposals/196-a-rank4-general-breaking/bisect_pages_r2.py A B
python -X utf8 proposals/196-a-rank4-general-breaking/bisect_pages_r2.py C D
python -X utf8 proposals/196-a-rank4-general-breaking/bisect_pages_r2b.py BCD
python -X utf8 proposals/196-a-rank4-general-breaking/bisect_pages_r2b.py BC
  -> page counts per the bisection table above (all single changes and BC: 531;
     BCD and full r2: 533; 0 overfull in every variant).
```

Stored outputs: `verify196_r2_output.txt`, `cert196_r2_output.txt`, `splice-r2.txt`.

### verify196_r2.py — algebraic/numeric pack (Parts A-F)

Parts A-D reproduce the r1 pack with identical values (the mathematics they check is
unchanged; the internal loop symbol `s` for the radial exponent was renamed `a` to
match the payload's `alpha` notation — no check changed meaning). Round 2 adds:

- **Part E (F-1 counterexample):** E1 unimodularity on `N` (20,001-point `theta`
  grid, including the `Im q = 0` convention); E2 family condition at every point
  (residual 0 on the grid and at `q = 0, -1`); E3a `|phi_0 - 1| = sqrt 2` on the upper
  half of `N`; E3b not pointwise lifted (density + continuity argument); E4 `D = 0`
  a.e. (exact off-`N` algebra on 6,191,202 pairs; all nonzero-`D` pairs touch `N`;
  symbolic annulus area `2 pi eps -> 0`; touching-pair fraction 0.00828); E5 tooth
  fires (the conjunction kills the pointwise reading).
- **Part F (F-2 support):** F1a-d the diffeomorphism `f(r,s) = (rs, 1/s)` with inverse
  `(u,v) -> (uv, 1/v)` (both compositions the identity, residual 0); F1e Jacobian det
  `= -1/s`; F2 the lemma's conclusion on the model case (`psi(s)psi(1/s) = 1` for
  three off-default `(alpha, n)`, max residual 4.5e-15; `conj(w) = 1/w` for unimodular
  `w`); F3 same-sign pairs never hit `t_1+t_2 = 0` (min `|t_1+t_2| = 0.02`),
  opposite-sign pairs include the antidiagonal (min `= 0`); F4 tooth fires (`s_+ != s_-`
  violates on > 0.9 of opposite-sign samples for `(3.3,-2.5), (1,2), (0.7,-0.9),
  (5,-5)`) with the `s_+ = s_-` control at defect 0; F5 the combination
  `psi(r) = psi(|r|)psi(r/|r|)` reproduces the character (deviation 0, four
  off-default `(alpha, n)`).

### make196_r2.py — generator with kit guards

Fifteen content pins (heading, transport, characters, reduction-equivalence, F1-ae-class,
F3-off-locus-equation, F3-forced-factors, R1-alpha-notation, continuous-rigidity,
witness-class, measurable-isolation, open-beyond-continuous, R2-ref-rhoD, R2-ref-Uent,
closer), each with an automatic mutation control, plus six explicit removal controls
(closer, continuous-rigidity, F1-ae-class, F3-forced-factors, R2-ref-rhoD, R2-ref-Uent).
Negative pins include the **retired r1 wordings absent**: "every non-lifted member
breaks" (F-1 old), "is then a continuous homomorphism of" (F-3 old), and the r1 closer
fragment `\\(H_D\\) or ` — all count 0. The two new `\\ref` targets are pinned at
exactly one occurrence each and checked by the kit label guard against all 598 chapter
labels. Retired r1 pins are recorded in the docstring and in `splice-r2.txt` and are
not reused. Backslash/CRLF built from `bytes([92])`/`bytes([13,10])`; the surgery and
bisect scripts use doubled-backslash byte literals (the item-144 lesson: no heredoc,
no single-backslash literals — `\\rvert`, `\\arg`, `\\varphi` would become CR/bell/VT).

### cert196_r2.py — out-of-repo compile certificate

Seven probes (five payload-unique + heading + shared closer), all hyphen-safe; the F-1
and F-3 probes stop before the hyphenated word "almost-everywhere". The R-1 alpha and
R-2 refs are not probed (math-mode extraction unreliable in pdftotext; the labels are
verified by the generator against `chapter_labels()` and the certificate's zero-undefined-references
criterion covers them).

### PRE / INS / POST pin record (r2; re-hashed live before pinning)

| | sha1 | bytes | notes |
|---|---|---|---|
| PRE `chapters/appH-microscopic-proofs.tex` | `9934403e9c7d744b941e291ac07bf7ce81cc4bf1` | 1,184,650 | 6,040 CRLF, 0 bare LF, no BOM; **unchanged from r1** |
| SRC `payload_src_r2.tex` (LF source of record) | `4c8d44a90391dbc5e62d14d824d5104783f97cb2` | 3,397 | 16 lines, 15 LF, CRLF 0 |
| INS (CRLF-normalised payload spliced) | `fb6bb7395424a60b9a04b786ca7759e25fe28d53` | 3,416 | CRLF = 17 |
| POST (spliced) | `f9543bad52a0281b7b4b658c01a9ff42af19335d` | 1,188,066 | PRE + 3,416 |

Anchor at PRE line 1701, POST line 1718; payload occupies POST lines 1701-1717. Byte
delta POST-PRE = 3,416 = len(INS) (17 CRLF conversions: 15 existing LF + 2 new trailing
LF; +2 new LF bytes; r1->r2 delta +132 B). Retired r1 pins (audit trail only, not
reused): SRC `a185c6e0a1106393da9ec8ed29dc4229aa3439fd` 3,265 B; INS
`33b705b2aa780e2356b1476158c55adaf8928702` 3,284 B; POST
`3d3f6621247d583bb81e3b1db3db4fdabbd281bd` 1,187,934 B. Full record: `splice-r2.txt`.

### r1 audit-trail hashes (all r1 files byte-identical after this round)

`payload_src_r1.tex` sha1 `a185c6e0...` 3,265 B; `appH-spliced-r1.tex`
`3d3f6621...` 1,187,934 B; `splice-r1.txt` 1,204 B; `make196_r1.py` 13,161 B;
`cert196_r1.py` 3,150 B; `cert196_r1_output.txt` 1,200 B; `verify196_r1.py` 16,171 B;
`verify196_r1_output.txt` 3,000 B; `proposal-r1.md` 33,131 B; `review-r1.md`
`78d0738b...` 32,919 B.

---

## Decisions Taken

1. **F-1 and F-3 applied verbatim** from the gatekeeper's corrected snippets (no
   compression). Rejected: a compression keeping only one half of the a.e. qualifier —
   the directive requires the a.e.-class reading explicit in **both** halves of the
   equivalence, and the gatekeeper's snippet delivers exactly that with minimal diff.
2. **R-1 taken as the `alpha` swap** (L10 display only), matching the recorded lifted
   family at appH L1651 — the payload transports that family ("Under it the lifted
   family becomes the continuous characters"), so it carries its symbol. Rejected:
   keeping `s` plus an identification note (more text, and the note would still have
   to explain the manuscript's own `s`-at-L1648 / `alpha`-at-L1651 pair, which is the
   manuscript's choice, not this package's to make); rejected: switching `n` as well
   (no conflict exists for `n`).
3. **R-2 taken**: the closer restores both Definition refs, matching the
   item-193/194/195 closer form. Labels verified in `chapter_labels()` before the
   change (a bytes-vs-str membership check initially read them as missing — re-checked
   correctly; both present, defined in ch06 L133/L293). Rejected: leaving the r1 closer
   (inconsistent with the established closer form and ambiguous about which
   definitions are meant).
4. **R-3 taken at proposal level**: the r1 target-choice headline "obstruction-blocked"
   is restated as the gatekeeper's adjudication (literal state instantiation blocked;
   weight-based type-condition variant open but unequipped; bounded-outcome shape
   deprioritized). The target choice itself is unchanged.
5. **F-2 recorded with new verification** (Parts E and F), not just text: the
   counterexample is a check tooth (E5 fires), the automatic lemma and the radial
   forcing are checked (F1-F5). Rejected: recording the lemmas as prose only — the
   item-117 parameter-coverage lesson favours executable teeth.
6. **"Breaks" reading unchanged** from r1 decision 3: "defect functional not
   identically zero" (positive measure), the contrapositive of Theorem 2; the stronger
   `{D=0}` null is not claimed for general continuous `phi`.
7. **The page-count delta (531 -> 533) was investigated, not waved away**: bisected to
   the combined text growth crossing a page-shape threshold; benign (0 overfull, 0
   undefined refs in every variant); recorded in the bisection table; no payload change.
   Rejected: ignoring it (the gatekeeper will see the delta and needs the record).
8. **verify196_r2.py keeps Parts A-D semantically identical to r1** (internal loop
   symbol `s` -> `a` only) so the gatekeeper can diff the mathematical content; the
   r2 additions are isolated in Parts E and F.

---

## Milestone assessment

**Routine — no milestone trigger fires.** Checked against `MILESTONE.md`: r2 is a
precision revision of an unmerged package; it adds no new derivation claim beyond r1
(which the gatekeeper already ruled "MILESTONE: none" in r1), no new no-go, no merged
claim error, no status/priority/completion change, no structural core change. The F-1
counterexample is a verification of a correction to the package's own headline, not a
result about the manuscript's merged claims.

---

## Status-label recommendation

**None.** Problem A stays `OPEN / CRITICAL PATH for the matrix-derived label /
PROGRAMME CONDITIONAL` (appH L16-17, re-read live this round); the edge
`A.map.rank4-general-breaking-statement` stays open on its measurable target
(frontier `state: untried`, re-read live). The critical-path set re-derived from the
live sources this round — Chapter 17 (L375-399: Problems A and E "OPEN; CRITICAL PATH
for the matrix-derived label") and the problem-ledger appendix (Problem A label L15-20;
Problem B label L1713-1716 "Status: OPEN. Priority: CRITICAL PATH.") — is unchanged:
A, B, C, D1, E, F, G-derived, N. No status, priority or completion classification is
changed or proposed; the payload touches none of them (zero status tokens; insertion at
L1701; `Status:` count unchanged).

---

## Author decision needed

**None.** No structural core change, no scope change, no label change, no author-only
fork is involved. The routine choices (F-1/F-3 verbatim application, R-1/R-2 taken,
R-3 alignment, "breaks" reading, page-count handling) are recorded in "Decisions
Taken".

---

## Remaining open step

To close the edge's original target — the analytic non-vanishing of the cocycle defect
for **every non-lifted measurable unimodular `phi`** — the remaining step is exactly
the **measurable almost-everywhere character rigidity on `C*`** isolated by Theorem 3:
prove (or disprove) that every measurable `psi: C* -> S^1` with `psi(r_1)psi(r_2) =
psi(r_1 r_2)` almost everywhere agrees almost everywhere with a continuous character
`|r|^{i alpha}e^{in arg r}`. By the automatic lemma (F-2(a)) this is the same as the
family-restricted rigidity, so the isolation is exact. The obstruction is specific:
the a.e. equation on `C* x C*` does not restrict to the circle (codimension 2), so the
Fourier lemma that settles the circle factor in the continuous case is unavailable, and
the radial factor reduces to the a.e. Cauchy equation on `R`. The most promising attack
(the gatekeeper's ranked avenue 1): recast `D` as a measurable cocycle /
difference-operator object and run a Steinhaus / automatic-continuity argument
(Meyerovitch-Solan 2306.15979 is the recorded template; not in bib — a citecheck +
bib addition would be needed if cited). An SME confirmation of whether a.e.-Cauchy /
a.e.-homomorphism rigidity is classically resolved would bound the expected payoff
before dispatch (the scout's negative search is the current record; not independently
verified). A positive theorem here closes the edge; a counterexample would redirect it
(and would have to respect the a.e.-class reading — the F-1 `phi_0` object shows that
any measurable counterexample to rigidity must not be dismissible as a null-set
modification). Until then the breaking statement holds only for the continuous class.

---

## Special instructions for the gatekeeper

1. **Scope limits — do not let the payload be read as closing the edge.** The headline
   is a bounded advance: continuous sub-case derived, measurable case isolated as open.
   The payload says "remains open beyond the continuous case" and "close nothing in
   Problem~A."; verify these survive and that no sentence implies the measurable case
   is proven.
2. **F-1: the equivalence now carries the a.e.-class reading in both halves.** Check
   L12 against the gatekeeper's corrected snippet (verbatim application). The
   pointwise reading is FALSE (the `phi_0` counterexample, Part E) — do not re-assert
   it. The counterexample's four properties are each checked (E1-E4) and the
   conjunction is the tooth (E5).
3. **F-3: the transported-`psi` clause now states the direct consequence** (off-locus
   equation) **plus the forced factors** (circle and radial each forced). The phrase
   "is then a continuous homomorphism of C*" must not return as a direct consequence;
   it is the conclusion of the Part C/F argument.
4. **F-2 lemmas are recorded and verified**: the automatic lemma (F1a-e, F2)
   and the radial forcing (F3-F5; `C3` is a sanity check, not the forcing).
5. **R-1/R-2**: `alpha` matches appH L1651; the two closer refs are pre-existing
   labels (ch06 L133/L293), pinned at one occurrence each, checked against all 598
   chapter labels by the kit guard.
6. **Re-run the pack** (reproduction pack above): `verify196_r2.py` (ALL CHECKS PASS;
   teeth B4, C2-teeth, D1, D2, D3, E5, F4 fire), `make196_r2.py` (POST
   `f9543bad...`, 1,188,066 B; 15 pins; all controls fire; retired r1 wordings absent),
   `cert196_r2.py` (CERT PASS; 0 overfull >2pt; 0 undefined refs; 7 probes).
7. **Page count 533 vs r1's 531**: benign page-break cascade, bisected and recorded
   (table above); 0 overfull and 0 undefined refs in every variant. Do not treat as a
   payload defect.
8. **The r1 files are byte-identical** (hashes above); the retired r1 pins are not
   reused; PRE is unchanged (nothing integrated yet — the r2 payload supersedes the
   r1 payload, which never entered the manuscript).
9. **What must NOT be asserted:** that Problem A or the edge is derived/closed; that
   the measurable case is resolved; that `{D=0}` is null for general continuous `phi`;
   any selection of `j_P`; any status/label change; that the equivalence holds under
   the pointwise reading of "lifted"; that the N5 head-edge route is "blocked" (it is
   unequipped, not blocked — R-3).