# Proposal 196-a-rank4-general-breaking, round K=1

Item 196, continuous run, chain 4. Problem A / `sec:status-A`. Insert-only package.
Branch `local/gpu` (unchanged); no git write commands; nothing outside this folder touched.

---

## Result

**Bounded advance on the edge `A.map.rank4-general-breaking-statement`.** Three results,
one insert-only paragraph:

1. **Theorem 1 (reduction, established).** Under the Möbius transport
   `r = (1+q)/q` (inverse `q = 1/(r-1)`), the rank-4 composition law
   `q_3 = q_1 q_2/(1+q_1+q_2)` becomes the product `r_3 = r_1 r_2`, the family condition
   `φ(q) = conj(φ(-1-q))` becomes `ψ(r) = conj(ψ(1/r))`, and the lifted family becomes the
   continuous characters `ψ(r) = |r|^{is} e^{in arg r}` of `C*`. The transport is a
   diffeomorphism off the null set `{q=0,-1} ∪ {1+q_1+q_2=0}`, so almost-everywhere
   conditions pass in both directions. Consequently the breaking statement ("every non-lifted
   member breaks the cubic term", equivalently "the defect vanishes a.e. only for lifted
   members") is **equivalent** to the measurable rigidity: every measurable
   `ψ: C* → S^1` with `ψ(r_1)ψ(r_2) = ψ(r_1 r_2)` a.e. agrees a.e. with a continuous
   character. Neither side of the equivalence is proven here; the equivalence itself is.

2. **Theorem 2 (continuous rigidity, established derivation — the positive sub-lemma).**
   For a **continuous** unimodular family member satisfying the family condition, the defect
   `D = φ(q_1)φ(q_2) − φ(q_3)` vanishing almost everywhere forces it to vanish everywhere off
   the singular locus (a continuous function vanishing a.e. on an open set vanishes on it);
   the transported `ψ` is then a continuous homomorphism of `C*`, hence a character, and `φ`
   is lifted. Contrapositive: **every continuous non-lifted member breaks the cubic term**
   (the defect functional is not identically zero). This upgrades the two item-195 witnesses
   — which are continuous and non-lifted — from finite-grid examples to members of a general
   theorem, and it proves the continuous sub-case of the edge's target.

3. **Theorem 3 (isolation of the remaining step, established; the rigidity itself unresolved).**
   The general (measurable) case reduces exactly to the **measurable almost-everywhere
   character rigidity on `C*`**. The circle factor would be settled by a Fourier argument
   (the homomorphism equation forces `ψ̂` to be a single delta), but an a.e. equation on
   `C*×C*` does **not** restrict to the circle (codimension 2), and the radial factor reduces
   to the a.e. Cauchy equation on `R`. This a.e. rigidity is not established here, so the
   breaking statement **remains open beyond the continuous case**.

**Not claimed:** the general breaking statement for arbitrary measurable non-lifted members;
the pointwise-a.e. non-vanishing `{D=0}` null for general continuous `φ` (see Claim
classification); the selection of `j_P`; anything in Problem A beyond this mechanism sub-step.

**Disjunct taken: bounded.** The continuous sub-case is derived; the measurable case is
reduced and isolated as open. This is neither a full proof, nor a counterexample, nor a stop.

---

## Target and status

**Edge chosen:** `A.map.rank4-general-breaking-statement` (`reports/graph/frontier.yaml`
L2045-2063). State `untried`, `prior_attempts: []`, rank 4, **first in its band** in
`dispatch_order_post119`.

**Original target (verbatim, frontier `requires_symbols`, L2048):** "the analytic
non-vanishing: a proof that the cocycle defect `D = phi(q_1)phi(q_2) - phi(q_3)` is nonzero
a.e. for EVERY non-lifted measurable unimodular phi (equivalently, that the defect functional
vanishes identically iff the cocycle equation holds - proposal-r2.md L438-441), upgrading the
two item-195 finite-grid witnesses to a theorem; the two witnesses (`e^{is Im q}`,
`e^{is tanh(Im q)}`, appH L1694) are the special cases it must contain."

Minted from review-195-r2 avenue (1), verbatim (`review-r2.md` L43): "the general breaking
statement - defect is not identically 0 for every non-lifted measurable unimodular phi
(upgrades the witnesses to a theorem; immediate missing step on the multiplication-subgroup
candidate set)".

**Parent problem status (problem-ledger appendix, `chapters/appH-microscopic-proofs.tex`
L15-20, label `sec:status-A`):** "Status: OPEN. Priority: CRITICAL PATH for the
matrix-derived label. Completion: PROGRAMME CONDITIONAL. The general matrix-to-modular map
remains unproved." Chapter 17 (`ch17-agenda.tex` L377-392) lists Problem A as OPEN /
CRITICAL PATH for the matrix-derived label; the completion criterion (L696-706) applies the
label "Completed infrared derivation (matrix-derived)" only when all critical-path problems
are DERIVED.

**Classification of this edge:** PROGRAMME-CONDITIONAL (a mechanism sub-step of Problem A).
This package does **not** make it DERIVED: the edge's full target (measurable case) is open;
only its continuous sub-case is derived.

**Dependencies (read in full, unchanged):** appH L1669-1699 (integrated item-195 paragraph —
defect functional with composition law L1689-1692, lifted-family vanishing L1693, the two
witnesses L1694, invariant-subgroup classification L1695); appH L1636-1657 (item-193, lifted
family); appH L1658-1668 (item-194, multiplication-subgroup characterization); appH L1374
(the family and input (a)); ch03 L143 `eq:Smatrix` (the kinetic action).

---

## Source reading

**Digest + targeted reads.** `scratch/digest.md` (head `1c00ed22`, chapters-hash
`2cae7014c0c54353`, `dirty-chapters: yes`, appH 6040 lines unchanged). Read in full: the
Problem A ledger label (appH L12-20); the Plancherel/modular-weight passage (appH
L1136-1145, used in the target-choice justification); the item-193/194/195 paragraphs (appH
L1605-1699); the Missing-step anchor (appH L1701-1708); the Problem A chapter-17 entry
(`ch17-agenda.tex` L377-392, L696-706); the frontier head edge and general-breaking edge
(`reports/graph/frontier.yaml`); `reports/sme-scout-20261211-2002.md` (routes N5, N8, N10 and
the negative-search findings); `reports/ledger.md` items 193/194/195; the item-195 folder
(`proposal-r2.md`, `review-r2.md`, `make195_r2.py`, `cert195_r2.py`, `payload_src_r2.tex`,
`splice-r2.txt`) as the package template. `MILESTONE.md` triggers re-read. No unreadable
files. **No full scan** (no definition/assumption/scope/status passage is changed by this
package; the payload is additive). PRE re-hashed before pinning (see Verification scripts).

---

## Research and reasoning

### Target choice (required justification)

The dispatch names two chain-4 candidates. I choose **`A.map.rank4-general-breaking-statement`**
over the head edge `A.map.rank4-stabilizer-symmetry-derivation`. The weighing, from current
sources (the dispatch's ranking is not treated as authority):

1. **Derivation-first priority (author directive 2026-11-20; CLAUDE.md rule).** The
   general-breaking statement is a *named missing step* whose entire object — defect
   functional, composition law, lifted-family vanishing, the two witnesses, the
   invariant-subgroup classification — is recorded exactly in the manuscript (appH
   L1689-1695). Its outcome is derivation-grade either way: a theorem completes the mechanism
   side of the head programme; a counterexample or an honest isolation redirects it. The
   frontier's own `rank_reason` (L2060) records that rule 2a does **not** fire for this edge:
   it is a positive-aimed analytic theorem, not an extension of an accepted bounded no-go.

2. **The head edge's strongest new route is template-only and obstruction-blocked.** The head
   edge's fresh feed (scout route N5, geometric modular action, Buchholz-Dreyer-Florig-
   Summers line) is a *template*: the scout itself records that GMA "does not derive the datum
   from the matrix integral (NAMCG's specific demand), and it does not reduce to NAMCG's
   rank-4 tensor realization." More decisively, the manuscript records an obstruction to
   importing GMA directly: appH L1141-1142 — "The weight `φ_P` is not a state, since
   `φ_P(1)=∞`. No faithful normal state of the irreducible algebra has `σ^P` as its modular
   group." GMA selects *states* on nets of local algebras; the recorded Plancherel weight is
   not a state and no faithful normal state carries `σ^P`. A GMA-based non-determinability
   result would also repeat item 194's bounded non-derivability shape (deprioritized under
   rule 2a).

3. **Prior-attempt discipline.** The head edge carries three accepted attempts (193 lifting
   theorem, 194 characterization + exact insufficiency, 195 interacting-action mechanism),
   all `PARTIAL ADVANCE - NOT CONSUMED` (frontier head-edge `prior_attempts`; e.g. item 193
   verdict "PARTIAL ADVANCE - NOT CONSUMED ... the edge's own target ... is NOT reached").
   Its routes are spent; the general-breaking edge is `untried` with `prior_attempts: []`.

4. **N10 is a constraint, not a feed.** Scout route N10 (Jha et al., four inequivalent paths
   to thermality) constrains *selection* claims. The general-breaking package makes no
   selection claim, so N10 does not bear on it; the head edge's selection framing does.

5. **Honest-negative admissibility.** The frontier `closable_now` (L2062) and
   `lead_for_researcher` (L2061) state that an honest negative with a stated hypothesis class
   is admissible and closes nothing. The scout's negative search (N8) records no published
   theorem for the a.e. non-vanishing, so the measurable case is genuinely open — which is
   exactly what Theorem 3 isolates rather than papers over.

The head edge remains ranked above (rank 3 vs 4) on the frontier's own ladder; this choice is
about *which open avenue can yield derivation-grade output now*, not a re-ranking. It is
recorded here so the gatekeeper can audit the weighing.

### Derivation

**Setup (recorded, not re-derived).** Rank-4 family `Y(1⊗V)Y*`, multiplicity space
`K = L^2(C, d^2q)`, `q = ζ'/(ζ−ζ')`, unimodular multiplier `φ(q)` with family condition
`φ(q) = conj(φ(−1−q))`; composition `q_3 = q_1 q_2/(1+q_1+q_2)`; defect
`D(q_1,q_2) = φ(q_1)φ(q_2) − φ(q_3)`; defect functional
`S_3[φa] − S_3[a] = −(w_2 w_3/g^2) Tr(φ k_{23}^{(1)} Δ)` (appH L1690).

**Transport (Theorem 1).** Set `r = (1+q)/q = 1 + 1/q`, `q = 1/(r−1)`, `ψ(r) = φ(q(r))`.
Symbolic checks (verify196_r1.py, Part A): `r_3 = r_1 r_2` (A2); `u_3 = u_1 u_2` for
`u = q/(1+q)` (A3); `r(−1−q) = 1/r(q)` (A5, family-condition transport); Möbius
invertibility (A6); Jacobian `dr/dq = −1/q^2 ≠ 0` off `q=0` (A7); singular-locus
correspondence `1+q_1+q_2 = (r_1 r_2 − 1)/[(r_1−1)(r_2−1)]` (A8), so `{1+q_1+q_2=0}` is
exactly `{r_1 r_2 = 1}`. The lifted family `φ(q) = (|1+q|/|q|)^{is} e^{in arg((1+q)/q)}`
equals `|r|^{is} e^{in arg r}` (A4, numeric to 1.4e-15). The composition law is a
commutative semigroup on `C` with zero element `0` and identity at `q=∞` (A1a-d). Since the
transport and its inverse are smooth off the null set, a.e. conditions transport both ways.

**Continuous rigidity (Theorem 2).** Let `U = {(q_1,q_2) : 1+q_1+q_2 ≠ 0} ∩ (C*×C*)`, open
and full measure. `D` is continuous on `U`. If `D = 0` a.e., then `E = {D=0} ∩ U` is closed
in `U` and of full measure in `U`; a closed full-measure subset of an open set equals the set
(closure argument: every ball in `U` meets `E`, and `E` is closed in `U`), so `D = 0` on `U`.
Transported, `ψ(r_1)ψ(r_2) = ψ(r_1 r_2)` for all `(r_1,r_2)` with `r_1 r_2 ≠ 1`; `ψ` is
continuous. The circle restriction `ψ|_{S^1\{1}}` obeys the equation a.e. on `S^1×S^1` (the
excluded set `{z_2 = z̄_1}` is codimension 1, null), so the Fourier lemma (C2) forces
`ψ|_{S^1} = z^n`; the radial factor `f(t) = ψ(e^t)` obeys the equation off the diagonal and
extends to `f(0)=1` with `f(t) → 1` as `t → 0` (C3), giving `f(t) = e^{ist}`; combining,
`ψ(r) = |r|^{is} e^{in arg r}`, hence `φ` is lifted. Contrapositive: continuous non-lifted
`φ` has `{D ≠ 0}` of positive measure, i.e. the defect functional is not identically zero —
the cubic term is broken.

**Witnesses.** `e^{is Im q}` and `e^{is tanh(Im q)}` (`s ≠ 0`) are continuous; their defect
is nonzero on a fraction `> 0.998` of the valid grid (B2/B5), and `s=0` gives the trivial
(lifted) member (B3). Hence they are continuous and non-lifted, so Theorem 2 applies: each
breaks the cubic term. (For these two real-analytic witnesses the stronger `{D=0}` null also
holds by the analyticity argument, but the breaking statement needs only positive measure.)

**Isolation (Theorem 3).** For measurable `ψ`, the a.e. equation on `C*×C*` does not restrict
to `S^1×S^1` (codimension 2), so the circle Fourier lemma is unavailable; the radial factor
reduces to the a.e. Cauchy equation on `R`. This a.e. rigidity is the precise remaining
content. The manuscript already uses the *everywhere* measurable **additive** rigidity at
appH L1695 (measurable solutions of `L(q_1)+L(q_2)=L(q_3)` are `L = c ln(|q|/|1+q|)`); that
is a different statement (everywhere, additive/`R`-valued) and does not cover the a.e.
multiplicative/`S^1`-valued case isolated here.

### Literature checked vs not verified

- **Checked:** scout route N8 (Meyerovitch-Solan 2306.15979) is recorded as "the only
  template; no ready theorem"; the scout negative search records **no** published theorem for
  the a.e. non-vanishing of the defect. I did **not** re-run an exhaustive literature search;
  two targeted web searches on a.e.-Cauchy/a.e.-homomorphism rigidity returned no usable
  record, which is inconclusive rather than confirmatory. The "no published theorem" status is
  therefore the **scout's record, not independently re-verified here** (see Claim
  classification).
- **Established mathematics used, not cited:** measurable-vs-continuous character rigidity on
  the circle via Fourier (C2); continuous homomorphisms `C* → S^1` are `|r|^{is}e^{in arg r}`
  (standard Lie theory, `C* ≅ R × S^1`); the everywhere measurable additive Cauchy rigidity
  (Fréchet/Darboux) already relied on at appH L1695. No new bibliography entries are
  introduced; the payload adds no `\cite`.

### Comparison with the original target

The target asks for the analytic non-vanishing for **every non-lifted measurable unimodular
`φ`**. This package proves it for **every non-lifted continuous `φ`** (Theorem 2) and reduces
the measurable case to a precisely named open rigidity (Theorems 1, 3). The two item-195
witnesses — the special cases the target must contain — are recovered as instances of Theorem
2. The measurable case is **not** proven; the package does not close the edge.

---

## Claim classification

| Claim | Class |
|---|---|
| Transport identities A1-A8 (composition law, `r_3=r_1r_2`, `u_3=u_1u_2`, family transport, invertibility, Jacobian, singular-locus correspondence, lifted q-form = r-form) | **Established** (symbolic/numeric, verify196_r1.py Part A) |
| Theorem 1: breaking statement ⟺ measurable a.e.-character rigidity on `C*` | **Established** (equivalence given the transport; neither side proven) |
| Theorem 2: continuous `φ`, `D=0` a.e. ⟹ `φ` lifted; continuous non-lifted ⟹ defect functional not identically zero | **Established derivation** (density argument + character classification; the positive sub-lemma) |
| Witness corollary: the two item-195 witnesses break the cubic term | **Established** (special case of Theorem 2 + explicit non-liftedness B2/B3) |
| Theorem 3: measurable case reduces to a.e. character rigidity on `C*`; circle Fourier lemma; radial a.e. Cauchy | **Established** (isolation); the a.e. rigidity itself is **unresolved** |
| "No published theorem covers the measurable a.e. rigidity / a.e. non-vanishing of the defect" | **Input** — scout negative-search record (`reports/sme-scout-20261211-2002.md`); **not independently re-verified** (targeted searches inconclusive) |
| Pointwise-a.e. non-vanishing `{D=0}` null for general continuous non-lifted `φ` | **Not claimed** (Theorem 2 gives positive measure, not null; holds for the real-analytic witnesses only) |
| The general breaking statement for arbitrary measurable non-lifted `φ` | **Unresolved** (open; the edge's full target) |
| Selection of `j_P`; symmetry class fullness; background-fixed reading; regulated trace; dictionary assumption | **Out of scope** (unchanged; not addressed) |

---

## Proposed changes

**One file, one insert-only paragraph.** `chapters/appH-microscopic-proofs.tex`, inserted
**before** the unique two-line Missing-step anchor, immediately after the integrated item-195
paragraph (appH L1669-1699) and before `\paragraph{Missing step.}` (appH L1701).

**Anchor (quoted, occurs exactly once; the single-line heading `\paragraph{Missing step.}`
occurs 9 times and is never the anchor):**

```latex
\paragraph{Missing step.}
An error-controlled identification of the algebraic inclusion generated
```

The anchor is preceded by a CRLF blank line (verified). The payload is spliced before it; the
item-195 paragraph and everything above it are kept byte-exact (insert-only, proved by
POST-minus-INS == PRE slicing).

**Payload (LF source `payload_src_r1.tex`; CRLF-normalised INS pinned by sha1):**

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
\psi(\mathsf r)=\lvert\mathsf r\rvert^{\mathrm is}e^{\mathrm in\arg\mathsf r},\qquad \mathrm s\in\mathbb R,\quad \mathrm n\in\mathbb Z,
\]
and the defect vanishing almost everywhere becomes the homomorphism equation \(\psi(\mathsf r_1)\psi(\mathsf r_2)=\psi(\mathsf r_1\mathsf r_2)\) almost everywhere; the statement that every non-lifted member breaks the cubic term is therefore equivalent to the rigidity that every measurable \(\psi\) solving that equation almost everywhere agrees almost everywhere with a continuous character.
For continuous \(\varphi\) the defect is continuous off the singular locus, so its almost-everywhere vanishing forces its vanishing everywhere there; the transported \(\psi\) is then a continuous homomorphism of \(\mathbb C^{*}\), hence a character, and \(\varphi\) is lifted; every continuous non-lifted member therefore breaks the cubic term, a class that contains the two recorded witnesses.
The remaining step is the measurable rigidity: an almost-everywhere homomorphism on \(\mathbb C^{*}\) need not restrict to the unit circle, where a Fourier argument would force a single character, and its radial factor reduces to the almost-everywhere Cauchy equation on \(\mathbb R\); this rigidity is not established, so the breaking statement remains open beyond the continuous case.
These are an exact reduction of the family defect to character rigidity on the multiplicative group, an exact continuous-case rigidity theorem, and exact symbolic and finite-grid verification of the transport and of the witnesses.
They do not derive the selection of \(\mathsf j_{\mathrm P}\), prove the breaking statement for measurable non-lifted members that are not continuous, prove that the stated symmetry class is the full symmetry group of the action, resolve the reading of a background fixed when the flow shifts \(X_0\), treat a regulated trace or symbols of higher degree, identify \(-\mathrm iK_0\) with \(H_D\) or \(\mathrm d\Gamma_{\mathrm F}(k)\) with \(U_{\mathrm{ent}}\), derive the dictionary assumption, and close nothing in Problem~A.
```

**What is kept:** the entire item-195 paragraph (appH L1669-1699) and all text above it are
byte-exact. The Missing-step paragraph and everything below are byte-exact.

**Stale passages elsewhere:** none replaced. The item-195 closer (appH L1699) lists "prove
that every non-lifted family member breaks the cubic term" as not done *by item 195*; that
sentence is a scoped record of item 195 and remains accurate. The new paragraph is additive
and immediately qualifies it (continuous case done, measurable case open); the two paragraphs
read as the normal cumulative ledger. No equation is removed or replaced.

**Hygiene:** zero `Status:` / `CRITICAL PATH` / `PROGRAMME CONDITIONAL` tokens; no new
`\label`; no `\cite`; ASCII; closes with the scoped status sentence and
"and close nothing in Problem~A."; right-margin discipline verified by the out-of-repo
compile certificate (0 Overfull `\hbox` above 2pt).

---

## Verification scripts

All scripts live in this folder and are re-runnable. Expected invariants recorded; tool output
is a check, not a proof.

### `verify196_r1.py` — algebraic/numeric pack (Parts A-D)

Re-run: `python -X utf8 proposals/196-a-rank4-general-breaking/verify196_r1.py`
Expected final line: `ALL CHECKS PASS` (exit 0). Deterministic (fixed seeds).

- **Part A (transport, symbolic):** A1a-d composition-law monoid axioms (commutative, zero
  element `0`, associative, identity at `q=∞`) all residual `0`; A2 `r_3=r_1r_2`, A3
  `u_3=u_1u_2`, A5 family transport, A6 invertibility, A7 Jacobian `-1/q^2`, A8
  singular-locus correspondence all residual `0`; A4 lifted q-form = r-form to `1.4e-15`.
- **Part B (defect):** B1 lifted family `D ~ 0` (`max|D| < 1e-10` for `s∈{0.7,1.3,2.0,0}`,
  `n∈{0,2,5,0}`); B2 both witnesses defect nonzero on fraction `> 0.99` for
  `s∈{0.3,0.7,1.3,2.1}`; B3 `s=0` witness is lifted (`D=0`); B4 control fires.
- **Part C (rigidity ingredients):** C1 singular locus is codimension 2 (null); C2 circle
  Fourier identity holds for the test `ψ` **and** a teeth control shows a two-delta
  non-character violates the homomorphism constraint; C3 radial `e^{ist}` is a character and
  `e^{ist^2}` fails (control); C4 character is a homomorphism (`< 1e-10`).
- **Part D (teeth/controls, each must FIRE):** D1 wrong composition law `q_3=q_1q_2` breaks
  lifted vanishing (nonzero fraction `0.999`, singular locus excluded explicitly, nan-guard
  assertion); D2 non-character unimodular `φ` has nonzero defect; D3 positive control — lifted
  vanishing holds; D4 lifted vanishing over off-default `(s,n)` including negative `s`; D5
  witness defect nonzero over off-default `s∈{0.05,0.1,5,10}`.

Output saved: `verify196_r1_output.txt`.

### `make196_r1.py` — generator with kit guards

Re-run: `python -X utf8 proposals/196-a-rank4-general-breaking/make196_r1.py`.
Expected: `SELFTEST PASS`, all `GUARD`/`CTRL` lines, `POST sha1 3d3f6621... 1187934 B`,
`report -> splice-r1.txt`, `spliced -> appH-spliced-r1.tex`. Guards: kit selftest; PRE pin
(fail-closed); payload-source pin; independent CRLF re-derivation; escape-survival (item 144,
with injected control); 9 content pins each with a mutation control + closer-removal and
continuous-rigidity controls; negative pins (no closure language/label/cite/status); kit
`GuardConfig` + `check_payload` (23 kit positive controls all fired); status-token and label
controls; anchor-uniqueness / wrong-anchor / blank-line-join / idempotence controls;
insert-only POST-minus-payload == PRE slice proof; output content pin. Backslash/CRLF built
from `bytes([92])`/`bytes([13,10])` so no source-level escaping is involved.

### `cert196_r1.py` — out-of-repo compile certificate

Re-run: `python -X utf8 proposals/196-a-rank4-general-breaking/cert196_r1.py`.
Expected final line: `CERT PASS`. Out-of-repo pdflatex/bibtex/pdflatex/pdflatex with
`chapters/appH-microscopic-proofs.tex` replaced by the spliced POST. Result (saved
`cert196_r1_output.txt`): three pdflatex passes rc 0; **0 undefined citations, 0 undefined
references, 0 multiply-defined**; **0 Overfull `\hbox` above 2.0pt (total 0)**; output 531
pages; `git diff --check` clean with the trailing-space control firing; probes
`family defect as character rigidity` (heading, case-safe), `carries the composition law to
the product`, `the lifted family becomes the continuous characters`, `this rigidity is not
established` each count 1, and the shared closer `and close nothing in Problem A.` count 16.

### PRE / INS / POST pin record (re-hashed live before pinning)

HEAD `1c00ed22ad9f5dfe608b1867d6126915e9ae25ef` (re-verified).

| | sha1 | bytes | notes |
|---|---|---|---|
| PRE `chapters/appH-microscopic-proofs.tex` | `9934403e9c7d744b941e291ac07bf7ce81cc4bf1` | 1,184,650 | 6,040 CRLF, 0 bare LF, no BOM |
| SRC `payload_src_r1.tex` (LF source of record) | `a185c6e0a1106393da9ec8ed29dc4229aa3439fd` | 3,265 | 16 lines, CRLF 0 |
| INS (CRLF-normalised payload spliced) | `33b705b2aa780e2356b1476158c55adaf8928702` | 3,284 | CRLF = 17 |
| POST (spliced) | `3d3f6621247d583bb81e3b1db3db4fdabbd281bd` | 1,187,934 | PRE + 3,284 |

Anchor at PRE line 1701, POST line 1718; payload occupies POST lines 1701-1717. Byte delta
POST−PRE = 3,284 = len(INS). Full record: `splice-r1.txt`.

---

## Decisions Taken

1. **Target: general-breaking edge over the head edge.** Reasons and rejected alternatives in
   "Target choice" above. Favouring the NAMCG infrared / full-GR derivation: the
   general-breaking edge is the positive-aimed analytic step whose object is fully recorded,
   and it completes the mechanism side the selecting datum must consume. Rejected: the head
   edge's N5/GMA route (template-only, obstruction-blocked by appH L1141-1142, repeats the
   item-194 bounded shape).

2. **Package scope: bounded advance, not a closure.** The continuous sub-case is derived
   (Theorem 2); the measurable case is reduced and isolated (Theorems 1, 3), not proven. This
   follows the item-195 r1 headline-overreach lesson: no claim beyond what is derived. The
   payload's closer and "They do not" list state the open scope explicitly.

3. **"Breaks the cubic term" read as "defect functional not identically zero"** (positive
   measure), the contrapositive of "D=0 a.e. ⟹ lifted", matching the frontier's own
   parenthetical equivalence ("defect functional vanishes identically iff the cocycle
   equation holds"). The stronger pointwise `{D=0}` null is **not** claimed for general
   continuous `φ` (it holds for the real-analytic witnesses only). This keeps the headline
   exactly at the derived strength.

4. **Heading probe in the certificate made case-safe.** The `\paragraph` heading renders with
   its capitalised initial (no titlesec/small-caps redefinition in the preamble), which
   pdftotext preserves; the probe `family defect as character rigidity` drops the leading
   "The" so the case-sensitive match succeeds. The first certificate run failed only this
   probe (count 0); the corrected run passes. This is a probe-wording fix, not a payload
   change.

5. **Literature status recorded as the scout's, not re-verified.** Two targeted web searches
   on a.e.-Cauchy/a.e.-homomorphism rigidity were inconclusive; the "no published theorem"
   status is attributed to `reports/sme-scout-20261211-2002.md` and flagged in the Claim
   classification rather than asserted as independently verified.

6. **No new bibliography entries; no `\cite` in the payload.** The mathematics uses only
   established results (Fourier rigidity on the circle, continuous characters of `C*`, the
   everywhere measurable additive Cauchy rigidity already at appH L1695); nothing needs a new
   `bib/namcg.bib` record, so no `citecheck`/`append_bib` step is required.

---

## Milestone assessment

**Routine — no milestone trigger fires.** Checked against `MILESTONE.md` L8-22:

- Trigger 1 (derives an important remaining step for a Chapter 17 problem): the package
  derives a **sub-case** (continuous rigidity) of a named missing step, not the remaining step
  itself (the measurable breaking statement stays open). It is derivation-grade but does not
  derive "the important remaining step", so trigger 1 is not met. Recorded honestly, not
  inflated.
- Trigger 2 (new no-go ruling out a class of routes): none — Theorem 3 isolates an open step,
  it does not rule out a route.
- Trigger 3 (a merged/accepted claim is wrong): none found.
- Trigger 4 (status/priority/completion change): none proposed.
- Trigger 5 (structural core change / scope change making a dependency optional): none.

The package is a positive derivation-grade sub-lemma plus an isolation, worth routing onward
(it names the exact remaining analytic content), but it is not a milestone.

---

## Status-label recommendation

**None.** The edge `A.map.rank4-general-breaking-statement` stays `untried`→(after this
package, still open on its measurable target); Problem A stays `OPEN / CRITICAL PATH for the
matrix-derived label / PROGRAMME CONDITIONAL` (appH L16-17). No status, priority or completion
classification is changed or proposed. The critical-path set (A, B, C, D1, E, F, G-derived, N)
is unchanged.

---

## Author decision needed

**None.** No structural core change, no scope change, no label change, no author-only fork is
involved. The routine choices (target, package scope, "breaks" reading, probe wording,
literature attribution) are recorded in "Decisions Taken".

---

## Remaining open step

To close the edge's original target — the analytic non-vanishing of the cocycle defect for
**every non-lifted measurable unimodular `φ`** — the remaining step is exactly the
**measurable almost-everywhere character rigidity on `C*`** isolated by Theorem 3: prove (or
disprove) that every measurable `ψ: C* → S^1` with `ψ(r_1)ψ(r_2) = ψ(r_1 r_2)` almost
everywhere agrees almost everywhere with a continuous character `|r|^{is}e^{in arg r}`. The
obstruction is specific: the a.e. equation on `C*×C*` does not restrict to the circle
(codimension 2), so the Fourier lemma that settles the circle factor in the continuous case is
unavailable, and the radial factor reduces to the a.e. Cauchy equation on `R`. A positive
theorem here (or a counterexample, which would redirect the edge) is the package that would
close it. Until then the breaking statement holds only for the continuous class.

---

## Special instructions for the gatekeeper

1. **Scope limits — do not let the payload be read as closing the edge.** The headline is a
   bounded advance: continuous sub-case derived, measurable case isolated as open. The payload
   says "remains open beyond the continuous case" and "close nothing in Problem~A."; verify
   these survive and that no sentence implies the measurable case is proven.
2. **Re-derive Theorem 2's density step.** The load-bearing step is "continuous `D` vanishing
   a.e. on the open set `U` vanishes on `U`" (closed full-measure subset of an open set equals
   the set). Check the closure argument and that `U` is open and full measure. Then check the
   character classification and the circle/radial combination (C2/C3/C4).
3. **Check the "breaks" reading.** The payload claims "every continuous non-lifted member
   breaks the cubic term", i.e. defect functional not identically zero (positive measure), the
   contrapositive of Theorem 2. Confirm this is not silently strengthened to "D ≠ 0 a.e."
   (`{D=0}` null), which is **not** claimed for general continuous `φ`.
4. **The equivalence in Theorem 1** is between the breaking statement and the measurable
   rigidity; neither side is proven. Confirm the payload does not assert either side as
   proven.
5. **Anchor and insert-only.** The anchor is the two-line form (heading occurs 9 times, never
   the anchor). Verify POST-minus-INS == PRE byte-exact and that the item-195 paragraph is
   untouched.
6. **Literature attribution.** The "no published theorem" status is the scout's record, flagged
   not independently verified. Do not treat it as a verified citation; no `\cite` is added.
7. **Re-run the pack.** `verify196_r1.py` (ALL CHECKS PASS), `make196_r1.py` (POST
   `3d3f6621...`, all controls fire), `cert196_r1.py` (CERT PASS, 0 overfull >2pt, 0 undefined
   refs). The certificate's heading probe is case-safe by design (see Decisions Taken 4).
8. **What must NOT be asserted:** that Problem A or the edge is derived/closed; that the
   measurable case is resolved; that `{D=0}` is null for general continuous `φ`; any selection
   of `j_P`; any status/label change.