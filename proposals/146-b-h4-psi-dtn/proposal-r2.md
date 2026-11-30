# Proposal 146-b-h4-psi-dtn, round 2

This round addresses review-r1 (ACCEPT WITH REQUIRED REVISIONS, RESEARCHER-DECISION). The mathematics is unchanged from r1. Only wording follows the findings. Sections not restated here (Source reading, Research and reasoning, Adversary tests, Target choice, Claim classification) stand as in `proposal-r1.md`, with the amendments below.

## Result

The result of r1 is unchanged. Two wording amendments apply.

1. **(h4) obstruction is real within the class.** Lemma 1 holds: slice-fixing equivalence of half-space states is equality of their Dirichlet-to-Neumann data. For the sampled degree-3 directions with delta rho = 0 and nonconstant area density:
   - Psi_+ differs from Psi_- under the joint reflection P (chart and matrix index) and under the chart-only reflection;
   - the odd parts of the coupling are curved, so no local fibre rotation, and hence no slice-fixing transformation, relates the two half-spaces.
2. **Lemma 2 (positive, conditional).** rho_D is now defined with the P of the 144 paragraph.
   - At first order the antisymmetric coupling drops out on the identity-glued cover of the constant background, at every proper time.
   - Only the P-even part of delta G enters, and it equals delta G on Sigma.
   - Hence delta S_D|_{Lambda^2} = (1/48 pi) sum_s w_s tr I_s Lambda_s^2 delta A_G(Sigma) for every rotation-invariant varpi with delta rho = 0 and every sector.
   - The same holds for the chart-only reflection and for the transition matrix.
   - Consequence: c_A - c_T = 4 at n_D = 0 also holds on nonconstant directions.
3. **Gap wording.** A state-side contribution to the gap requires an ingredient outside this class. The list is now non-exhaustive.

## Target and status

Unchanged from r1:
- Problem B is OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL (appH L188-191).
- ch17 L670-676 gating applies: the result is PROGRAMME-CONDITIONAL and gated on A.

## Source reading

Targeted reads only:
- review-r1 in full;
- the live appH re-hashed (sha1 eeb15cd337824e578acd750dab6067632c6d3883, 957084 B, unchanged, so chain 145 has not landed);
- 144 L687 and L694, and 141 L656-658, re-read against Finding 1.

## Response to review-r1

| # | Severity | Finding | Action |
|---|---|---|---|
| 1 | major, RESEARCHER-DECISION | rho_D defined componentwise conflicts with 141/144 (141 radial class has D_plain != 0, D_OS = 0) | **Option (a)** adopted with the review's snippet: rho_D uses "the reflection P of the preceding paragraph". The componentwise reflection is reported as the alternative with the same first-order result (review's replacement sentence). The r1 proposal-level claims that "the plain one" defines rho_D and that 144's "doubled by P" "describes the twisted pairing" for a^mu are **withdrawn**. |
| 2 | major | exhaustive loophole list | Replaced verbatim by the review's non-exhaustive sentence (adds alpha != 1, Moyal corrections, measure of the matrix integral, "for instance"). |
| 3 | minor | "every rotation-invariant varpi" | Now reads "with \(\delta\rho=0\)". The delta rho != 0 extension is not claimed. |
| 4 | minor | "the factor four" | Now reads "the factor given by the dimension of the fibre" (the lattice fibre has two components). |
| 5 | minor | Lemma 1 wording | Now reads "An invertible linear change ... leaves \(Q\) unchanged when the action is composed with it". |
| 6 | minor | 144 clause replacement | Kept unchanged (OLD a7fbb908… / 167 B, NEW ad115f5b… / 214 B). Re-checked under option (a), see below. |

**Finding 6 consistency.**
- Under option (a) the 144 sentence stays exact. It says the connection-sector reduced density matrix is the integral over the background doubled by P, and that P-invariance fails on these directions, so the 141 radial argument does not give the modular flow. Both statements are untouched.
- The new clause only removes "or its area response". The new paragraph supplies that response for the same P-doubled rho_D.
- The DtN sentence of the payload, "For these directions the integral over the background is therefore not the reduced density matrix of the connection sector", is consistent under (a): D_OS != 0 for the degree-3 directions (dtn_r1 D3).
- The dϖ-linear sentence reports both reflections factually. It does not designate either as the density matrix.

## Proposed changes

File `chapters/appH-microscopic-proofs.tex`, PRE sha1 eeb15cd337824e578acd750dab6067632c6d3883, 957084 B (live re-hash).

**Change 1: insertion.**
- Placement: immediately before the unique line beginning `\paragraph{Nearest published statements and the reduced-action charge mechanism`.
- Payload: `insert-r2.tex`, sha1 3960ca9d95f2eee86f57fa8457101db6a643730f, 7100 B, CRLF, ASCII, one closer.
- Source: `payload_src_r2.tex`, built from r1 source by the six exactly-once replacements in `build_src_r2.py` (Findings 1-5). Read it in full; the changed sentences are:

```latex
An invertible linear change of the fields of a half-space that is the identity on the slice leaves \(Q\) unchanged when the action is composed with it, ...
\emph{First-order area response.} Let \(\rho_D\) be the reduced density matrix of the state prepared by \(H_-\), with the reflection \(P\) of the preceding paragraph: the integral over \(H_-\) glued to its image under \(P\). Then ...
... for every rotation-invariant \(\varpi\) with \(\delta\rho=0\) and every sector ...
The same holds for the reflection of the chart alone, with the components \(a^\mu\) identified across the slice, and for the transition matrix ... (a lattice cover with a two-component fibre confirms the vanishing insertion of an antisymmetric coupling, the factor given by the dimension of the fibre, ...
A contribution to \(c_A-c_T\) from the state therefore requires an ingredient outside this class, for instance a gluing that rotates the fibre, edge data of the gauge sector at \(\Sigma\), an unperturbed operator whose heat kernel is not diagonal in the fibre (nonconstant backgrounds, or \(\alpha\neq1\)), second order in \(\varepsilon\), Moyal corrections or the measure of the matrix integral.
```

**Change 2: 144 clause.** Unchanged from r1.

**Expected POST:** `appH-spliced-r2.tex`, sha1 134a5aaa63af4e843b95a80b8e2de536cc22e866, 964231 B = 957084 + 7100 - 167 + 214.

## Verification scripts

The mathematics scripts are unchanged and were re-run:
- `python proposals/146-b-h4-psi-dtn/dtn_r1.py`: 57 PASS, ALL PASS.
- `python proposals/146-b-h4-psi-dtn/lattice_replica_r1.py`: 108 PASS, ALL PASS.

**Reproduction pack (r2):**

```
python proposals/146-b-h4-psi-dtn/build_src_r2.py
  payload_src_r2.tex 7086 B; make_payload_r2.py written
python proposals/146-b-h4-psi-dtn/make_payload_r2.py      [optional: NEWPRE_SHA1 NEWPRE_BYTES]
  payload guards: CLEAN ; ESC guard: CLEAN ; TAIL guard: CLEAN ; 24 CTRL-FIRED ; 0 DEAD
  PRE   sha1 eeb15cd337824e578acd750dab6067632c6d3883  957084 B
  INS   sha1 3960ca9d95f2eee86f57fa8457101db6a643730f  7100 B
  OLD   sha1 a7fbb908e9a9af9a1a06d41b2453a54fa309e851  167 B ; NEW sha1 ad115f5b068ffc16dca68d01fe86f9ae52bbd925  214 B
  POST  sha1 134a5aaa63af4e843b95a80b8e2de536cc22e866  964231 B (= PRE + INS - OLD + NEW)
  SLICE-CHECK OK   (first splice_report block is the cosmetic post1-vs-itself line; the second block is authoritative)
python scripts/payload_kit.py cert <scratch-outside-repo> chapters/appH-microscopic-proofs.tex=proposals/146-b-h4-psi-dtn/appH-spliced-r2.tex --probe "with the reflection P of the preceding paragraph" --probe "requires an ingredient outside this class" --probe "is treated in the next paragraph"
  rc=[0,0,0,0]; undefined 0; multiply defined 0; Overfull hbox total 0 (max 0.000pt); 471 pages; probes 1/1/1;
  diff --check rc=0, control FIRED; CERT PASS   (cert_r2.out)
```

The proposal-specific guard controls are the same five as r1 and all fired:
- ESC count;
- ESC bare;
- ESC cr;
- TAIL line start;
- TAIL fragment.

## Decisions Taken

- **Finding 1 (RESEARCHER-DECISION): option (a).** rho_D is defined with the joint reflection P (chart and matrix index) of the 144 paragraph. The chart-only reflection is reported as the alternative with the same first-order result.
  - Reasons:
    - (a) keeps 141 L656-658 and 144 L687 true;
    - under ass:lorentzian the matrix index continues to the Lorentzian time component, for which the joint reflection is the natural Osterwalder-Schrader reflection;
    - its indefiniteness on F-odd states is the usual Feynman-gauge indefiniteness;
    - Lemma 2's output does not depend on the choice, so the infrared/full-GR route loses nothing.
  - Rejected:
    - (b), componentwise as defining: it would falsify the integrated 141 connection-sector statement and force an M3 correction with no gain;
    - (c), both without designation: it is weaker than (a) and leaves rho_D undefined in the text.
- **Finding 6: keep the clause replacement.** The gatekeeper judges it a scope correction, not M3, and it is consistent under (a).
- **Avenues: adopt the gatekeeper's ranking** (next section). The r1 ranking had the edge sector first; the review places the nonconstant background first because the lattice L1 teeth already show the coupling enters there. That is the more concrete positive-aimed route, so I adopt it.

## Remaining open step and ranked avenues

Closing B still needs fixed-volume stationarity, an area coefficient matching c_T (the gap c_A - c_T = 4 at n_D = 0 remains), and the emergent-metric map without ass:dictionary or ass:emergent-op (gated on A).

Ranked avenues (review-r1, adopted):
1. **Relax (H2): a nonconstant rotation-invariant background, e.g. the 141 radial F.** There the epsilon=0 connection kernel is not fibre-diagonal, so the coupling can enter at first order. This is positive-aimed and concrete; lattice L1 teeth show it is nonzero in principle.
2. **Relax (H8): the edge sector of the symplectic gauge sector, defined relationally at Sigma.** Adversary B3 applies: no abelian Donnelly-Wall value may be imported.
3. **Relax (H1): second order,** where delta K and the DtN difference first enter. Compare with c_T, which is itself a second-order form.
4. **Relax (H7): Dirac fields with spin gluing,** which is a fibre-rotating gluing.
5. **Relax (H9): alpha != 1.** The kernel is not fibre-diagonal on constant Theta-bar, but the gap is alpha-independent in the tested range (L330), so this is low priority.
6. **Moyal order.**

Problem A remains the upstream gate for DERIVED.

## Milestone assessment

Routine.

## Status-label recommendation

Critical path (ch17 L670-676 and the ledger): A, B, C, D1, E, F, G-derived, N. Affected labels: none.

## Author decision needed

None.

## Special instructions for the gatekeeper

1. Confirm the six replacements in `build_src_r2.py` match the review snippets, and that no other byte of the r1 source changed.
2. Must not be asserted:
   - that the componentwise reflection defines rho_D;
   - an exhaustive list of loopholes;
   - a delta rho != 0 extension;
   - closure of anything.
3. Re-hash appH before integration. If chain 145 lands first, run `make_payload_r2.py NEWPRE NEWBYTES`. INS must stay 3960ca9d… / 7100 B, and the OLD clause must still occur exactly once.
