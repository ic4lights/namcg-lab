# Proposal 224-b-pstar-nullspace-decomposition, round 2

Round-2 revision addressing the stage-1 gatekeeper review `review-r1.md`
(`ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: RESEARCHER-DECISION | PROGRESS: first |
OPEN: 0 blocking / 2 major`).  Findings addressed: **F1** (proposal-internal E4 record), **F2**
(payload nullity attribution), **F3** (cert-comment byte offsets), **Q1** (extrapolation wording).
Adjudications respected: **Q2** (coherence edits (2)/(3) stand exactly as round-1 spliced), **Q3**
(appH L2735 flagged-not-edited), **Q4** (cert-probe exclusion rationales verified; only F3 offsets
refreshed), **Q5** (all round-1 artifacts retained byte-identical).  No round-1 file is overwritten.

## Result

Within the recorded linear `P_*` framework of items 220-223, the null-space decomposition of the
`P_*` system is established at **arbitrary polynomial degree**.  For every degree `d >= 1` and every
invertible constant block (`theta_1 theta_2 != 0`), on polynomial profiles of total degree at most
`d` in `(x^1,x^2,x^3,x^4)`,

```
null(P_*-system) = span{r} (+) G_d ,
```

where `r = (-theta_2/(2 theta_1), 0, 0, x^3)` is the constant relative rescaling of the two blocks
and `G_d` is the space of closed-gauge modes `(0, C, B_3, B_4)` of degree at most `d` with
`d varpi = 0`.  Every solution has `A` constant and `d varpi` constant.  The nullity is
`binom(d+4,3) = 1 + dim G_d`, and `G_d` is parametrised by
`Psi: Phi -> (2 d_s Phi, d_3 Phi, d_4 Phi)`, an isomorphism
`poly_{d+1}(r^2,x^3,x^4)/constants -> G_d` whose inverse is the Poincare homotopy operator on the
star-shaped chart domain.  A smooth analogue holds on a star-shaped domain for smooth profiles
regular at `r^2 = 0`, with the regularity hypothesis.  The extension to all `d >= 1` is a
**degree-uniform structural derivation** (every step an exact identity or a licensed degree-uniform
theorem of the accepted item-221/222/223 record), confirmed per degree at `d = 1..5` (Q1 wording).

This is a structural upgrade of the item-221 per-degree statement from the computed degrees to
arbitrary degree, and it is the named second continuation of the Problem-B `P_*` chain.  The
gatekeeper independently re-derived the forward chain, both converse inclusions, the direct sum, the
`Psi`/Poincare isomorphism, the nullity formula and the `d = 0` necessity in `review-r1.md`
("MATH RE-DERIVATION"); the theorem is therefore established within the recorded framework, not
merely computed.

It does **not** derive the Problem-B Missing step.  Problem B remains `OPEN` / `CRITICAL PATH` /
`PROGRAMME CONDITIONAL`; the scoped status sentence is added once, taking the exact-sentence count
in `chapters/appH-microscopic-proofs.tex` from 20 to 21.  Read as a statement about the reduced
density matrix, the result inherits input (I) (the selection of `P_*` by the Osterwalder-Schrader
reconstruction) and stays PROGRAMME CONDITIONAL until Problem A discharges the
`Assumption~\ref{ass:dictionary}` gating of `chapters/ch17-agenda.tex`.

**Round-2 corrections (this revision).**

- **F2 (payload wording).**  The round-1 payload sentence "At the degrees `d=2,3,4` computed in the
  paragraph on the solution space this reproduces the nullities `20`, `35` and `56` recorded there"
  was falsely attributed: the live solution-space paragraph (appH L2732-2740) records the `d=2,3`
  direct-sum **structure** only - no nullity numbers and no `d=4` (those exist only in
  `reports/ledger.md` ## 221 and `frontier.yaml`, which are process documents, not manuscript
  record).  The corrected payload (variant A, chosen; see "Decisions Taken") states that the
  analysis reproduces the paragraph's direct-sum structure at `d=2,3` and that the nullities
  `binom(d+4,3) = 20, 35, 56` at `d=2,3,4` are **arithmetic consequences of the derived formula**,
  not restated here as new facts.  The token `not restated here as new facts` and its cert probe are
  preserved exactly once.
- **F1 (proposal-internal E4 record).**  The round-1 "bounded negative" on the reduced-set
  metric-automaticity sub-claim was **false as recorded**.  The correct fact is the opposite: within
  the recorded framework class the 16 metric residuals **are** automatic on the reduced set
  `R_1..R_4 = 0`.  This is reconstructed and verified in the new `explore_decomposition_r2.py`
  (resolution option (a)) and corroborated by the gatekeeper's independent probe
  (`scratch/gk224-scan/gk-e4probe-r1.py`, `GK-E4PROBE OK`).  The correction is recorded in this
  proposal **only**; it is **not propagated** to `reports/ledger.md` or `reports/graph/frontier.yaml`
  (the orchestrator writes those later).
- **F3 (cert-comment offsets).**  The "for arbitrary profiles" byte offsets are refreshed to the r2
  POST values (767586 / 767744) in `cert224_r2.py`, with the full shift history recorded.  (The
  first-generation offsets 767499/767657 were cited in `proposal-r1.md` decision 6 and `JOURNAL.md`
  M7 - the comment *about* the cert probe - not literally inside `cert224_r1.py`; the count-2
  justification is unaffected.)
- **Q1 (wording).**  "extrapolated to all `d >= 1`" is replaced by "degree-uniform structural
  derivation" throughout this proposal.  The payload contains no such wording (it says "extends to
  arbitrary degree" / "for every `d >= 1`"), so the payload is unchanged by Q1; only F2 changes it.

## Target and status

**Dispatched target.**  Frontier head edge
`B.nonblock-h2-pstar-nullspace-decomposition-beyond-computed-degrees` (rank 7, chain-3 head,
untried): the null-space decomposition beyond the computed degrees, a structural route to
"rescalings direct-sum closed-gauge" at arbitrary degree, upgrading the item-221 per-degree
statement.

**Problem B, as recorded in the manuscript.**  `chapters/appH-microscopic-proofs.tex` L2203-2205:
"Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. The first-law identity is
established, but the stationarity condition for the tensor block is not derived."

**Missing step (L2225-2234), untouched by this proposal.**  Derive `delta S_D = 0` from microscopic
dynamics for the allowed fixed-volume variations; establish the area contribution and the
emergent-metric relation without presupposing the metric; the specified map `g^(0) -> g` is still
required.

**Dependencies.**  Items 220 (connection conditions / DTN), 221 (linear solution space), 222 (clause-1
extraction) and 223 (smooth class / claim 8) supply the structural chain that this proposal
consumes as an established record; nothing in items 220-223 is re-proved or contradicted.  The
nullity record `20/35/56` at `d=2,3,4` stays a record; the formula `C(d+4,3)` is checked against it
as a consistency target, never restated as a new fact.  Problem A gates the RDM reading:
`chapters/ch17-agenda.tex` L674-676 states that a derivation of B or F that still invokes
`Assumption~\ref{ass:dictionary}` is DERIVED only after Problem A is.

**Classification: PROGRAMME-CONDITIONAL.**  Not DERIVED.  No status, priority or completion label is
proposed to change.

## Source reading

`digest + targeted reads`.  The digest was not regenerated for this task (`scripts/make_digest.py`
and `scripts/build_check.py` are orchestrator-exclusive); instead every anchor-critical file was
re-hashed directly at proposal time, which is the stronger freshness check on this permanently-dirty
tree.  The gatekeeper's stage-1 full scan (`scratch/gk224-scan/stage1.md`, `passA.md`: 29/29
non-appH files read in full, 0 contradictions) and both gatekeeper journals were read in full for
this revision.

Read in full or in the cited range for round 2:

- `review-r1.md` (the stage-1 verdict, findings F1-F4, adjudications Q1-Q5) IN FULL.
- `scratch/gk224-scan/stage1.md` (pins, re-runs, byte probes, hand re-derivations, E4 probe
  analysis, the two drafted F2 variants) and `scratch/gk224-scan/passA.md` IN FULL.
- `scratch/gk224-scan/gk-e4probe-r1.py` and `gk-e4probe-r1-out.txt` (the gatekeeper's independent E4
  probe and its output) IN FULL.
- `proposal-r1.md`, `JOURNAL.md`, `payload_src_r1.tex`, `splice224_r1.py`, `cert224_r1.py`,
  `verify_decomposition.py`, `explore_decomposition.py` IN FULL.
- `chapters/appH-microscopic-proofs.tex` L2198-2242 (Problem B ledger entry, Missing step) and
  L2730-2764 (the item-221/222/223 `P_*` paragraphs and the Order-`\LUV^2` anchor); the
  solution-space paragraph L2732-2740 was re-read to confirm the F2 attribution (L2734 records "five
  rational pairs ... and `d=2,3`" with the direct-sum structure only).
- `chapters/ch17-agenda.tex` L664-681 (the `ass:dictionary` gating); `ch06` L71 (`ass:EE` label).
- `scripts/payload_kit.py` (guards, `positive_controls`, `check_payload`, `to_crlf_payload`,
  `splice_before`, `replace_once`, `compile_cert`).

Live pins, re-verified at revision time (re-hashed from live files):

| file | sha1 | bytes |
|---|---|---|
| `chapters/appH-microscopic-proofs.tex` (PRE) | `1851ca8cbc1c96be79f3a033964c0fc5c5a8a167` | 1,347,220 |
| `chapters/ch17-agenda.tex` | `76e2d8bfbb938631eae3295fa3caef30097e6e34` | 39,763 |

PRE has 6,759 CRLF lines, 0 bare LF, no BOM.  The status exact sentence
`Problem~B remains open and PROGRAMME CONDITIONAL.` occurs 20 times.  `OLD_A` (149 B) and `OLD_B`
(262 B) each occur exactly once.  No file was unreadable.

## Research and reasoning

### Framework (recorded, items 220-223 - consumed, not re-proved)

Rotation-invariant class; `varpi = A(x^1 dx^2 - x^2 dx^1) + C(x^1 dx^1 + x^2 dx^2) + B_3 dx^3 +
B_4 dx^4` with `A, C, B_3, B_4` functions of `(S = r^2, x^3, x^4)`; constant block `Theta_bar`
(`Theta_bar^{01} = t_1`, `Theta_bar^{23} = t_2`) invertible, `det Theta_bar = t_1^2 t_2^2`;
`delta Theta = -Theta_bar (d varpi) Theta_bar`.  The system is the conjunction of 81 residuals:
1 `delta rho` + 16 metric + 64 coupling, `Res(c,n,m) = N^c_{nm} - P_c L_n L_m N^c_{nm}(sigma x)`
with `N^c_{nm} = sum_a Theta_bar^{ac} d_a delta Theta_{nm}`, `P = diag(1,-1,1,1)`,
`L = L_* = diag(-1,1,1,1)` and `sigma: x^2 -> -x^2`.  **The system is linear in the jets** - this
framing is permanent and no nonlinear or quadratic claim is made anywhere in this proposal.

Two extraction methods, both recorded: **Method A** (pointwise, `S := x_1^2 + x_2^2` substituted,
plain partials) and **Method B** (formal, `S` symbolic, `D_x(e,i) = d_ie + 2 x_i d_Se`,
`(x^1,x^2)`-monomial coefficients).  The item-221 N4 lift (MB residual with `S` substituted equals the
MA residual) is re-verified in `verify_decomposition.py` V7 at `d = 3, 4` for two `theta` pairs
rather than assumed.

### Route to the theorem (established; gatekeeper re-derived)

1. **Licensed chain (established record, items 221-223).**  Cross-derivative symmetry,
   `delta rho`-differentiation and (in the smooth class) regularity force `A` constant; `delta rho = 0`
   is `t_1 delta omega_12 + t_2 delta omega_34 = 0` with `omega_12 = 2 d_S(S A)` and
   `omega_34 = d_3 B_4 - d_4 B_3`, so the closed-gauge weight is constant.
2. **Converse inclusions (elementary, verified).**  (a) `r` satisfies all 81 residuals identically in
   `theta` - a degree-independent symbolic identity (E1/V1), with four genuine perturbations each
   leaving some residual nonzero (teeth).  (b) Every closed-gauge mode satisfies them because
   `d varpi = 0` forces `delta Theta = 0`: verified at the monomial level (E2/V2) and for general
   smooth `Phi` jets at symbolic `theta` (E3/V3, one tooth).  (c) The two families meet only at zero
   because `d varpi(r) != 0` (E5/V4, "r not gauge").
3. **Decomposition at arbitrary degree (E5/V4).**  For `d = 1..5` at `theta = (1,3)` and `d = 1..3`
   at `theta = (5/2, 1/7)`: every null vector `u` decomposes as `u = lambda_u r + (closed-gauge)`
   with `lambda_u = -2 t_1 A_u / t_2` and `A_u` constant; `r` is a solution and is not gauge, so the
   sum is direct.  Nullity `= C(d+4,3) = 10/20/35/56/84`, gauge-dimension `= C(d+4,3)-1`.
4. **Parametrisation and nullity (E6/V5).**  `rank(Psi)` on `poly_{d+1}` monomials `= 9/19/34` at
   `d = 1,2,3`, equal to `C(d+4,3)-1` and to the gauge dimension; the Poincare homotopy operator on
   the star-shaped domain is a two-sided inverse mod constants.
5. **`d >= 1` is necessary, not cosmetic.**  `r` has `B_4 = x^3`, of degree 1, so `r` is not a
   profile of degree at most 0.  At `d = 0` the closed-gauge conditions reduce to `A = 0` with
   `C, B_3, B_4` arbitrary constants, so `null = G_0` of dimension 3, whereas the formula would give
   `C(4,3) = 4`.  The extra dimension is exactly `r`, and it first appears at `d = 1`.
6. **Consistency with the recorded nullities (E0/V6).**  `C(d+4,3) = 20/35/56` at `d = 2/3/4`
   reproduces the item-221 record, checked against the recorded values at three `theta` pairs and at
   five `theta` pairs for `d = 2,3`.  The record is used as a consistency target, **not restated as a
   new fact** (the corrected payload says so explicitly, and a payload token guard pins that wording).
7. **Smooth class.**  The same direct sum is available on smooth profiles regular at `r^2 = 0` on a
   star-shaped domain, with the smooth closed-gauge modes in place of `G_d`; the homotopy operator
   requires star-shapedness and item-223's regularity argument is what excludes the `A = x^3/r^2`-type
   counterexample.  This is a statement **for the smooth class with the regularity hypothesis**.

### Corrected sub-claim (E4, round 2) - the metric residuals ARE automatic on the reduced set

**Round-1 record (FALSE, retracted).**  Round 1 recorded a "bounded negative": "on
correctly-constructed reduced-set profiles the 16 metric residuals are generically NOT all zero
(8 nonzero on random trials)".  That statement is false as recorded.  The round-1 E4 code that
produced the "8 nonzero" artifact was deleted (replaced by a comment block); its cause is not
identifiable, and the comment block was internally inconsistent (it recorded the diagonal `dG`
structure and then asserted that structure does not force the `sigma`-reflected residuals to vanish -
but diagonal entries that are functions of `(s,x3,x4)` ARE `sigma`-invariant, so it does force them).

**Corrected fact (TRUE, verified).**  Within the recorded linear framework class, on every
reduced-set profile (`R_1 = d_3 A = 0`, `R_2 = d_4 A = 0`, `R_3 = 2 d_s B_3 - d_3 C = 0`,
`R_4 = 2 d_s B_4 - d_4 C = 0`, pointwise Method-A with `S` substituted), **all 16 metric residuals
vanish identically**, at symbolic and rational `theta`.  Structural reason: on the reduced set the
four mixed `d varpi` components vanish by the exact chain-rule identities

```
dal[0,2] = x1 R3 + x2 R1,   dal[1,2] = x2 R3 - x1 R1,
dal[0,3] = x1 R4 + x2 R2,   dal[1,3] = x2 R4 - x1 R2,
```

so `d Theta = -Thb (d varpi) Thb` is block diagonal and
`dG = diag(2 t1^3 w12, 2 t1^3 w12, 2 t2^3 w34, 2 t2^3 w34)` with every entry a function of
`(s, x3, x4)` only (`w12 = 2 d_s(s A)`, `w34 = d_3 B_4 - d_4 B_3`), hence invariant under
`sigma (x2 -> -x2)`.  Since `P_i^2 = 1` on the diagonal and the off-diagonals of `dG` vanish, every
metric residual `dG_ij - P_i P_j dG_ij(sigma x)` is zero.

**Evidence.**  The researcher's own corrected reconstruction `explore_decomposition_r2.py`
(`EXPLORE-R2 ALL PASS`): E4r-P1 12/12 random reduced-set trials give all 16 metric residuals zero at
symbolic AND rational `theta` with all four mixed `d varpi` components vanishing; E4r-P2 teeth fire
on non-reduced profiles (`C = x3` gives 4 nonzero, `A = x3 s` gives 4 nonzero); E4r-P3 the four
mixed-`dal` identities hold exactly on 6 generic profiles; E4r-P4 the `dG` diagonal structure with
`sigma`-invariant entries on 4 trials; E4r-P5 the `r`-profile metric residuals are zero.  This is
corroborated by the gatekeeper's independent construction `scratch/gk224-scan/gk-e4probe-r1.py`
(`GK-E4PROBE OK`, same P1-P5 results).

**Classification and load-bearing status.**  This is an **established** sub-claim within the recorded
framework class, and it is a **supporting lemma**, not a negative: it confirms the metric part of the
coupling -> reduced-conditions chain.  It is **non-load-bearing** for the main theorem either way -
the decomposition is verified directly by the full 81-residual per-degree null space (E5/V4) and uses
no reduced-set metric-automaticity.  The correction matters only because a false sub-claim recorded
as "established" would be invisible to the gatekeeper.  **Not propagated** to `reports/ledger.md` or
`reports/graph/frontier.yaml`.

### Comparison with the original target

The target was a structural route to "rescalings direct-sum closed-gauge" at arbitrary degree,
upgrading item 221.  Delivered: the direct sum at arbitrary degree with the nullity closed form, the
`Psi` parametrisation and the smooth analogue, plus one corrected supporting sub-claim and one
flagged-but-unedited passage.  **Not** delivered and not claimed: any progress on `delta S_D = 0`,
the area contribution, the emergent-metric relation, or the map `g^(0) -> g`.

## Claim classification

| claim | class |
|---|---|
| `null = span{r} (+) G_d` for every `d >= 1`, `theta_1 theta_2 != 0`, polynomial profiles of degree `<= d` | established derivation within the recorded linear framework (E5/V4, `d = 1..5`, two `theta` pairs; symbolic, exact arithmetic; gatekeeper re-derived) |
| `r` solves all 81 residuals identically in `theta` | established (E1/V1, symbolic identity; four teeth fire) |
| `d varpi = 0 => delta Theta = 0 => all 81 residuals vanish` | established (E2/V2 monomial level + E3/V3 general Function jets at symbolic `theta`; teeth fire) |
| the two families meet only at zero (`d varpi(r) != 0`) | established (E5/V4) |
| nullity `= C(d+4,3) = 1 + dim G_d`; `Psi` is an isomorphism with Poincare inverse | established, verified at `d = 1,2,3` (E6/V5); the extension to all `d >= 1` is a **degree-uniform structural derivation**, confirmed per degree at `d = 1..5`, **not** a symbolic-`d` proof (Q1) |
| `d >= 1` is necessary | established (E5 `d = 1` vs the `d = 0` count; `r` has degree-1 component `B_4 = x^3`) |
| consistency `C(d+4,3) = 20/35/56` with the item-221 record | established consistency check; the record itself is **input**, not re-derived here |
| structural chain forcing `A` constant and the closed-gauge weight constant | established record (items 221-223), consumed as input |
| Method-A / Method-B agreement at general degree | established (V7-a lift control at `d = 3,4`, two `theta` pairs; extends the item-221 N4 record) |
| smooth-class direct sum on a star-shaped domain | **conditional** on the regularity hypothesis at `r^2 = 0` |
| reading as a statement about the reduced density matrix | **conditional** on input (I), the selection of `P_*` by the Osterwalder-Schrader reconstruction; PROGRAMME CONDITIONAL until Problem A |
| "16 metric residuals automatic on the reduced set `R_1..R_4 = 0`" | **established** (TRUE within the recorded framework class; corrected in round 2 from the false round-1 bounded negative; `explore_decomposition_r2.py` + gatekeeper probe; supporting lemma, non-load-bearing) |
| `delta S_D = 0` from microscopic dynamics | **unresolved** - the Problem-B Missing step, untouched |

## Proposed changes

One file: `chapters/appH-microscopic-proofs.tex`.  No other file is touched.  No `bib/` entry is
needed (the payload cites no new bibliography; `Assumption~\ref{ass:EE}` is an existing label,
verified at `chapters/ch06-entanglement-equilibrium.tex:71`).  No new `\label` is introduced.  This
section is unchanged from round 1 except for the corrected payload sentence in edit (1).

### Edit (1) - the main deliverable, insert-only (payload corrected per F2)

**Anchor.**  The unique Order-`\LUV^2` paragraph title at PRE L2763, quoted in full:

```
\paragraph{Order \(\LUV^2\): locality of the coupling on the replica cover and the Gauss-law edge sector of the connection sector (conditional; not closure).}
```

This line occurs exactly once in PRE (asserted programmatically by prefix
`locality of the coupling on the replica cover` plus `startswith(b'\\paragraph{')`, then
`pre.count(ANCHOR) == 1`; the bare prefix alone occurs 3 times at L2763/2791/2804, so the full line
is the anchor, not the prefix).  The anchor is preceded by a blank line (asserted).  The payload is
inserted **immediately before** the anchor, i.e. after the item-223 paragraph, which ends at PRE
L2761 with the status sentence, blank L2762.  POST: payload occupies L2763-2771, blank L2772, anchor
L2773.

**What is kept.**  Everything else in the file is byte-identical: the item-221/222/223 paragraphs,
the Problem B ledger entry, the Missing step, and every status sentence.  The payload is insert-only.

**Boundary.**  Last original sentence before the insertion point (item-223 paragraph closer, PRE
L2761): `Problem~B remains open and PROGRAMME CONDITIONAL.`  First original sentence after the
insertion point: the anchor line quoted above.

**The payload** (`payload_src_r2.tex`, 3,238 B source; CRLF-normalised to 3,250 B, 10 CRLF,
INS sha1 `7ab755daa4c4423c3a144d6d62144523553f33a7`).  Only line 5's final sentence differs from
round 1 (F2 correction, variant A); lines 1-4 and 6-9 are byte-identical to `payload_src_r1.tex`:

```latex
\paragraph{The null-space decomposition of the linear \(P_\ast\) system at arbitrary polynomial degree and the smooth-class direct sum (conditional; not closure).}
Keep the setting of the preceding paragraphs: the Poisson limit, the Gaussian order, \(n_D=0\), \(\alpha=1\), first order in \(\varepsilon\) about the constant block \(\bar\Theta\), the rotation-invariant \(\varpi\) with \(A\), \(C\), \(B_3\), \(B_4\) functions of \((r^2,x^3,x^4)\), and \(\bar\Theta\) invertible, \(\det\bar\Theta=\theta_1^2\theta_2^2\), so that \(\theta_1\theta_2\neq0\). The \(P_\ast\) system is the conjunction of \(\delta\rho=0\), the two metric conditions and the \(P_\ast\) coupling conditions, linear in the jets of \(A\), \(C\), \(B_3\), \(B_4\).
Let \(r=(-\theta_2/(2\theta_1),0,0,x^3)\) be the constant relative rescaling and \(G_d\) the closed-gauge modes of degree at most \(d\), the profiles \((0,C,B_3,B_4)\) with \(\mathrm d\varpi=0\). The null-space analysis of the paragraph on the solution space extends to arbitrary degree: for every \(d\ge1\) the null space on polynomial profiles of total degree at most \(d\) is the direct sum \(\mathrm{span}\{r\}\oplus G_d\), the rescaling part one-dimensional and degree-independent and the closed-gauge part growing with \(d\); every solution has \(A\) constant and \(\mathrm d\varpi\) constant.
The mechanism routes through the structural chain of the preceding paragraphs, which forces \(A\) constant and, by \(\delta\rho=0\), the closed-gauge weight constant, so that a solution differs from the corresponding multiple of \(r\) by a profile with \(\mathrm d\varpi=0\). The converse inclusions are elementary: \(r\) satisfies all \(81\) residuals identically in \(\theta\), a degree-independent symbolic identity, and every closed-gauge mode satisfies them because \(\mathrm d\varpi=0\) forces \(\delta\Theta=0\); the two families meet only at zero because \(\mathrm d\varpi(r)\neq0\).
The closed-gauge space is parametrised by the gauge potential modulo constants, \(\Phi\mapsto(2\partial_s\Phi,\partial_3\Phi,\partial_4\Phi)\), an isomorphism \(\mathrm{poly}_{d+1}(r^2,x^3,x^4)/\mathrm{constants}\to G_d\) whose inverse is the Poincar\'e homotopy operator on the star-shaped chart domain, so the null space has dimension \(\binom{d+4}{3}=1+\dim G_d\). At the degrees \(d=2,3\) computed in the paragraph on the solution space this reproduces its direct-sum structure, and the nullities \(\binom{d+4}{3}=20\), \(35\) and \(56\) at \(d=2,3,4\) are arithmetic consequences of the formula, not restated here as new facts.
There is a smooth analogue: on a star-shaped domain the same direct sum is available on smooth profiles regular at \(r^2=0\), with the smooth closed-gauge modes in place of \(G_d\); this is a statement for the smooth class with the regularity hypothesis.
These computations are input-free mathematics; their reading as a statement about the reduced density matrix takes as hypothesis the selection of \(P_\ast\) by the Osterwalder-Schrader reconstruction, as in the preceding paragraphs.
They do not treat second order, Dirac fields, edge modes or the measure of the matrix integral, and do not derive Assumption~\ref{ass:EE}.
Problem~B remains open and PROGRAMME CONDITIONAL.
```

The corrected sentence (line 5, final) replaces the round-1 false attribution
"At the degrees `d=2,3,4` computed in the paragraph on the solution space this reproduces the
nullities `20`, `35` and `56` recorded there, which are not restated here as new facts."

Scope of the payload, stated explicitly: it claims nothing about second order, Dirac fields, edge
modes or the measure of the matrix integral; it does not derive `Assumption~\ref{ass:EE}`; it does
not restate the item-221 nullities as new facts; and it carries exactly one scoped status sentence.

### Edits (2) and (3) - coherence fixes (UNCHANGED from round 1, per Q2 ACCEPT)

These are `replace_once` edits with exact bytes and `count == 1` asserts.  They lie **above** the
anchor and are independent of edit (1).  They are byte-identical to round 1 (the gatekeeper accepted
them in Q2; they are not touched in round 2).

**Edit (2), item-222 clause, PRE L2747.**

- OLD (149 B, count 1 in PRE, count 0 in POST):
  `the constant-relative-rescaling and closed-gauge description of the null space remains a statement at the computed degrees of the preceding paragraph`
- NEW (126 B, count 1 in POST):
  `the constant-relative-rescaling and closed-gauge description of the null space is established for every degree \(d\ge1\) below`
- Delta `-23 B`.

**Edit (3), item-223 clause, PRE L2758.**  Replaced over the **whole coordinated tail**.

- OLD (262 B, count 1 in PRE, count 0 in POST):
  `the null-space decomposition of the paragraph on the solution space remains a statement at the computed degrees of polynomial profiles, and the extraction of the preceding paragraph remains scoped to formal profiles, and neither is restated here unconditionally.`
- NEW (257 B, count 1 in POST):
  `the null-space decomposition of the paragraph on the solution space is established for every degree \(d\ge1\) in the paragraph below, while the extraction of the preceding paragraph remains scoped to formal profiles and is not restated here unconditionally.`
- Delta `-5 B`.

### Stale passages elsewhere - flagged, deliberately NOT edited (per Q3 KEEP)

`chapters/appH-microscopic-proofs.tex` L2735 (item-221): "so the `P_*`-uniqueness analogue of the
rotation-covariant-directions paragraph holds within this polynomial class **at the computed
degrees**".  This is a scoped statement of a result that paragraph proved, not a limitation
disclaimer, so it remains **true** after edit (1) and is not materially false.  It is nevertheless now
weaker than what the record supports.  It is flagged here rather than rewritten, following the
minimal-text rule and the gatekeeper's Q3 KEEP adjudication.  Verified: the phrase occurs exactly
once in POST and is untouched by all three edits.

No other passage in `chapters/` matches `computed degrees`, `arbitrary degree` or `remains a
statement` (grep over `chapters/`: L2735, L2747, L2758 only; the gatekeeper's pass-A scan confirmed
no other chapter carries a stale scope clause).

## Verification scripts

All under `proposals/224-b-pstar-nullspace-decomposition/`.  Round-2 scripts are NEW files; every
round-1 artifact is retained byte-identical (Q5 RETAIN).  Run from the repository root.

| script | sha1 | bytes | what it checks |
|---|---|---|---|
| `explore_decomposition.py` (r1, unchanged) | `1c259059ce71ae5db8b5547cff2718e8c5e155fa` | 27,219 | exploration E0-E3, E5-E7 (E4 removed in r1; corrected reconstruction is the r2 script below) |
| `explore_decomposition_r2.py` (NEW) | `0bca9aa6c0af4119cfd09a05e20672c7d5494486` | 11,034 | E4 reconstruction (F1): metric residuals automatic on the reduced set, with teeth |
| `verify_decomposition.py` (r1, unchanged) | `237287029bf86cd00807ed80f4dc04df9a40145f` | 17,357 | numbered checks V1-V7, each with a positive control |
| `splice224_r2.py` (NEW) | `beb72b7691c8ba46328d06a6c782ea41b3bdc882` | 9,950 | payload guards + 27 positive controls + three byte-accounted edits (corrected payload) |
| `cert224_r2.py` (NEW) | `67bd48ac6a96ea857c60e651c8df99ffe10f53f8` | 5,649 | out-of-repo compile certificate (r2 POST pin, refreshed F3 offsets) |

Byte-safe derivation helpers (NEW, retained for audit): `_mk_splice_r2.py`
(`15f11a9368885c73f373519f52ad710f4aa9399e`, 3,150 B) and `_mk_cert_r2.py`
(`f847c82e2c9df2ff8a561a1892ec6f42868ad25f`, 3,037 B) derive the r2 splice/cert from their r1
parents by exact string surgery, preserving the byte-heavy clause literals untouched (verified
byte-identical to r1 after surgery).

Superseded round-1 scripts preserved unmodified for audit (Q5 RETAIN): `splice224_r1.py`
(`4501281fd21bc3b2638682dd3e1bd56367342127`, 9,087 B), `cert224_r1.py`
(`466056a7288fc7506bbe49bd0695a467b267ed17`, 5,257 B), and the first-generation
`splice224_r1_prev.py` (`1e7a5bcd0121e42acb27f4388ee53129e22fcfda`, 8,006 B) and
`cert224_r1_prev.py` (`1ef28fcff2e4705bcf0b1ec5da90786492a54f2f`, 5,028 B).

Captured round-2 outputs: `explore_run_r2.txt` (`4d38c17be5bec02e0b3d2204ee35ac93303c718b`,
3,843 B), `splice_run_r2.txt` (`8aa75c335acded33a38d1c5debac0fa30c1d860d`, 1,535 B),
`cert_run_r2.txt` (`da8718dc79a812fa8c9d3f765afc941355f4dc22`, 2,267 B), and the spliced file
`appH-spliced-r2.tex` (`399491ff1d5146b75bad75c7aef67feabc5fa4d8`, 1,350,442 B).

Status of this round: explore-r2 `EXPLORE-R2 ALL PASS`, verify (r1, re-run) `ALL PASS`, splice-r2
`SPlice224_r2 OK` with 27 controls firing, certificate-r2 `CERT224R2 PASS`.  The r1 explore/verify
scripts are byte-unchanged and were re-confirmed passing on the current tree.

### Reproduction pack (EXACT round-2 counts)

```
python proposals/224-b-pstar-nullspace-decomposition/explore_decomposition_r2.py
python proposals/224-b-pstar-nullspace-decomposition/verify_decomposition.py
python proposals/224-b-pstar-nullspace-decomposition/splice224_r2.py
python proposals/224-b-pstar-nullspace-decomposition/cert224_r2.py C:/Users/redgi/cert224r2
```

Expected invariant outputs:

- **explore-r2** (fast, ~seconds): final line `EXPLORE-R2 ALL PASS`.  Invariants: E4r-P1 all 12
  random reduced-set trials have all 16 metric residuals zero at symbolic AND rational `theta` with
  all four mixed `d varpi` components vanishing; E4r-P2 teeth fire (`C = x3` -> 4 nonzero,
  `A = x3 s` -> 4 nonzero); E4r-P3 all four mixed-`dal` identities exact on 6 generic profiles;
  E4r-P4 `dG` diagonal structure on 4 trials; E4r-P5 `r`-profile 0 nonzero.  (Corroborated by
  `scratch/gk224-scan/gk-e4probe-r1.py` -> `GK-E4PROBE OK`.)
- **verify** (r1, unchanged): final line `ALL PASS`, sections V1-V7.  Invariants: V4 nullity
  `10/20/35/56` at `d=1..4`; V5 `rank = gdim = C(d+4,3)-1 = 9/19/34`; V6 record `20/35/56` with an
  off-by-one control that FAILS; every positive control fires.
- **explore** (r1, unchanged, ~65 s): final line `ALL PASS`.  Nullities `10/20/35/56/84` for
  `d=1..5`, gauge-dims `9/19/34/55/83`, structure/`r in system`/`G_d in system`/`r not gauge` all
  `True` (gatekeeper re-run R3 confirmed identical except timing lines).
- **splice-r2**: `payload guards: CLEAN`; exactly **27** control lines - 23 kit `CTRL-FIRED` plus
  `CTRL-token FIRED` x2 plus `CTRL-overclaim-*-FIRED` x2; `PRE sha1
  1851ca8cbc1c96be79f3a033964c0fc5c5a8a167  1347220 B`; `INS sha1
  7ab755daa4c4423c3a144d6d62144523553f33a7  3250 B  CRLF=10`; `POST sha1
  399491ff1d5146b75bad75c7aef67feabc5fa4d8  1350442 B`; `OLD_A->NEW_A delta -23 B; OLD_B->NEW_B
  delta -5 B`; `anchor PRE line 2763, POST line 2773`; `payload POST lines 2763-2772`;
  `PRE CRLF 6759 bare-LF 0 BOM False`; `POST CRLF 6769 bare-LF 0`; `status exact-sentence count PRE
  20 -> POST 21`; `byte accounting: POST 1350442 = PRE 1347220 + INS 3250 + (-23) + (-5)`; final
  line `SPlice224_r2 OK`.
- **cert-r2**: final line `CERT224R2 PASS`.  Invariants: spliced-file pin
  `399491ff1d5146b75bad75c7aef67feabc5fa4d8` / 1,350,442 B; sequence `pdflatex; bibtex; pdflatex;
  pdflatex` with `rc=[0, 0, 0, 0]`; `undefined citations: 0, undefined references: 0, multiply
  defined: 0`; `bibtex Warning--: 0`; `Overfull hbox: total 0, > 2.0pt 0, max 0.000pt`;
  `Output written: 575 pages, 4097852 bytes`; all 10 NEW probes = 1; every CTRL present-control
  present (3/3); every ABSENT probe absent in both the PDF and the spliced bytes (6/6) with
  injection teeth `True`; `git diff --check rc=0` with the trailing-space control `FIRED` (rc=2);
  `scratch trees removed: True`.

The certificate's scratch build tree is `C:/Users/redgi/cert224r2`, **outside** the repository; the
script removes its build sub-trees and reports `scratch trees removed: True`.  Nothing is built
inside the repository.

Right-margin discipline: the certificate reports `Overfull hbox: total 0` for the whole 575-page
book, so the payload adds no overfull box at all and none can be attributed to it under the 2 pt
threshold (directive 2026-11-26 / item 130).

## Decisions Taken

1. **F2 variant choice: variant A (RESEARCHER-DECISION).**  Chosen over variant B.  Rationale:
   variant A is the most precise because it (i) correctly scopes the solution-space paragraph's
   contribution to the direct-sum **structure** at `d=2,3`, and (ii) explicitly attributes the specific
   nullity numbers to **arithmetic evaluation of the derived formula** ("arithmetic consequences of
   the formula") rather than to the paragraph, removing any residual implication that `20/35/56` were
   recorded in the manuscript.  Variant B ("the nullities 20, 35 and 56 of the formula at d=2,3,4 are
   not restated here as new facts") is also correct but less explicit about the source of the numbers;
   variant A's wording is self-documenting and matches the proposal's own consistency-check framing
   (section "Research and reasoning", item 6: "The record is used as a consistency target, not
   restated as a new fact").  Both variants preserve the token `not restated here as new facts`
   (count 1) and its cert probe; variant A was selected for clarity.  Rejected alternative: variant B
   (terser, correct, but the attribution of the numbers to "the formula" is implicit rather than
   stated).  A further self-drafted option ("consistent with the recorded values") was rejected
   because the manuscript paragraph does not record the values, so "recorded values" would reintroduce
   the F2 false attribution.
2. **F1 resolution: option (a) - reconstruct the E4 probe as a new r2 script (RESEARCHER-DECISION).**
   Chosen over option (b) (drop the artifact, cite only the gatekeeper's probe).  Rationale: option
   (a) produces the researcher's own corrected derivation-grade evidence (`explore_decomposition_r2.py`
   -> `EXPLORE-R2 ALL PASS`) rather than deferring entirely to the gatekeeper's probe, and it converts
   a false negative into a positive supporting lemma (the metric residuals ARE automatic on the
   reduced set), which is derivation-first.  The gatekeeper's independent probe is cited as
   corroboration, not as the sole record.  The corrected bounded statement is written honestly
   (rule 6): the round-1 "bounded negative" is retracted as false; the corrected fact is established
   within the framework class; it is non-load-bearing; and it is **not propagated** to ledger/frontier.
3. **Q1 wording: "degree-uniform structural derivation" adopted.**  Every "extrapolated"-type
   phrasing in this proposal is replaced by "degree-uniform structural derivation, confirmed per
   degree at `d = 1..5`".  The payload contains no such wording (it says "extends to arbitrary
   degree" / "for every `d >= 1`"), so the payload is unchanged by Q1; only F2 changes it.  No
   GuardConfig token or cert probe is affected by Q1 (re-checked: the payload's `for every d>=1`
   claim is untouched).
4. **Q2 respected: coherence edits (2)/(3) stand exactly as round-1 spliced.**  Not touched in
   round 2 (the gatekeeper accepted them; `OLD_A`/`NEW_A`/`OLD_B`/`NEW_B` are byte-identical to r1,
   verified after surgery).
5. **Q3 respected: appH L2735 stays flagged-not-edited.**  The softening suggested in round 1 is NOT
   proposed in round 2.
6. **Q4 respected: cert-probe exclusion rationales unchanged.**  Only the F3 byte offsets are
   refreshed (767586/767744 in the r2 POST); the count-2 justification and the payload-level
   `overclaim-arbitrary-profiles` guard with its firing tooth are unchanged.
7. **Q5 respected: all round-1 artifacts retained byte-identical.**  Verified by re-hash at the end
   of this round (see "Round-1 to round-2 change list" and the final sha1 re-check).
8. **F3 offset provenance recorded precisely.**  The first-generation offsets 767499/767657 were
   cited in `proposal-r1.md` decision 6 and `JOURNAL.md` M7 (the comment *about* the cert probe), not
   literally inside `cert224_r1.py`.  The r2 cert comment now cites the correct r2 offsets
   (767586/767744) with the full shift history (767499/767657 -> 767510/767668 after the r1 in-round
   delta change, +11 B -> 767586/767744 after the r2 payload-wording correction, +76 B = the payload
   delta).
9. **LINEAR framing kept permanently.**  No nonlinear or quadratic claim is made; the system is
   treated as linear in the jets throughout.
10. **`d >= 1` stated as a hypothesis, with necessity demonstrated** (item 5 above) rather than
    suppressed as a technicality.
11. **Byte-safe surgery for the r2 splice/cert.**  `splice224_r2.py` and `cert224_r2.py` are derived
    from their r1 parents by exact string surgery (`_mk_splice_r2.py`, `_mk_cert_r2.py`), preserving
    the byte-heavy `OLD_A`/`NEW_A`/`OLD_B`/`NEW_B`/`ANCHOR`/`STATUS` literals untouched; the surgery
    scripts assert the r1 pin before editing and verify the literals are byte-preserved after.  This
    avoids any re-typing risk in the backslash-heavy clause strings.

## Round-1 to round-2 change list

**Changed (NEW r2 files; nothing overwritten):**

- `payload_src_r2.tex` (`506b42799630ccea37d32616e5f4db4c03947d4a`, 3,238 B): line 5's final sentence
  re-attributed (F2, variant A); +76 B vs `payload_src_r1.tex`; lines 1-4, 6-9 byte-identical.
- `splice224_r2.py` (`beb72b7691c8ba46328d06a6c782ea41b3bdc882`, 9,950 B): derived from r1 by
  surgery; payload/output/tag renames + round-2 docstring + extra exact-count prints.  Edits (2)/(3),
  guards, pins and manual teeth unchanged.
- `appH-spliced-r2.tex` (`399491ff1d5146b75bad75c7aef67feabc5fa4d8`, 1,350,442 B): new POST.
- `explore_decomposition_r2.py` (`0bca9aa6c0af4119cfd09a05e20672c7d5494486`, 11,034 B): NEW E4
  reconstruction (F1).
- `cert224_r2.py` (`67bd48ac6a96ea857c60e651c8df99ffe10f53f8`, 5,649 B): r2 POST pin, tag, refreshed
  F3 NOTE offsets.
- `_mk_splice_r2.py`, `_mk_cert_r2.py`: byte-safe surgery helpers (audit).
- `splice_run_r2.txt`, `explore_run_r2.txt`, `cert_run_r2.txt`: captured r2 outputs.
- `proposal-r2.md` (this file): corrected E4 statement, Q1 wording, F2/F3 records, reproduction pack.
- `JOURNAL.md`: round-2 entries appended incrementally.

**Unchanged (round-1 artifacts retained byte-identical, Q5 RETAIN):** `payload_src_r1.tex`,
`splice224_r1.py`, `splice224_r1_prev.py`, `cert224_r1.py`, `cert224_r1_prev.py`,
`explore_decomposition.py`, `verify_decomposition.py`, `appH-spliced-r1.tex`, `explore_run_r1.txt`,
`verify_run_r1.txt`, `splice_run_r1.txt`, `cert_run_r1.txt`, `proposal-r1.md`, `review-r1.md`.

**Manuscript edits unchanged from r1:** edits (2)/(3) (coherence clauses) and the flagged-not-edited
L2735 are byte-identical to round 1.  Only edit (1)'s payload sentence changed (F2).

## Milestone assessment

**Routine.**  No `MILESTONE.md` trigger applies.  This proposal does not derive the Problem-B Missing
step (`delta S_D = 0` from microscopic dynamics), is not a matrix-theory critical-path step, and
closes no problem.  What it does is complete the named chain-3 continuation as a **structural
upgrade** of an already-recorded per-degree statement, with the record's nullities reproduced as a
consistency check.  Round 2 corrects a false sub-claim record (F1) and a payload attribution (F2);
neither is a breakthrough - the corrected E4 sub-claim is a non-load-bearing supporting lemma, and
the F2 correction is a wording fix.  Under the derivation-first dispatch priority this is a supporting
result for Problem B, not a derivation of it; the gatekeeper should not read the arbitrary-degree
theorem or the corrected sub-claim as moving the Missing step.

## Status-label recommendation

**None.**  Problem B remains `OPEN` / `CRITICAL PATH` / `PROGRAMME CONDITIONAL`, exactly as recorded
at `chapters/appH-microscopic-proofs.tex` L2203-2205.  The payload adds one scoped status sentence
and changes no label, priority or completion classification.

Critical-path list re-derived from the current Chapter 17 criterion and the problem-ledger appendix
for this task: A, B, C, D1, E, F, G-derived and N at the full-GR / matrix-derived scope; H, I and J
optional within their stated scopes (confirmed by the gatekeeper's pass-A re-read of ch17).  This
proposal affects no entry in that list.

## Author decision needed

**None.**  No core assumption, scope statement or label is changed.  The two RESEARCHER-DECISION
items (F2 variant choice, F1 resolution option) are resolved in "Decisions Taken" in favour of the
NAMCG infrared / full-GR derivation and are not deferred to the author.  The one scope choice that
is the gatekeeper's rather than the author's - whether to also soften item-221 L2735 - is recorded
under "Stale passages elsewhere" (Q3 KEEP: not proposed in round 2).

## Remaining open step

To close the original Problem-B target, the following are still required and none is addressed here:

1. Derive `delta S_D = 0` from the microscopic dynamics for the allowed fixed-volume variations.
2. Establish the area contribution and the emergent-metric relation **without presupposing the
   metric**.
3. Supply the specified map `g^(0) -> g`.
4. Discharge the `Assumption~\ref{ass:dictionary}` gating via Problem A: per
   `chapters/ch17-agenda.tex` L674-676, a derivation of B or F that still invokes that assumption is
   DERIVED only after Problem A is.  Until then this package's RDM reading stays PROGRAMME
   CONDITIONAL.

What this package transfers upward: the arbitrary-degree decomposition removes the "computed degrees"
limitation from the `P_*` null-space chain, so any future route that needs the full first-order
solution space at arbitrary degree can use `span{r} (+) G_d` with nullity `C(d+4,3)` instead of
recomputing degree by degree.  It does not touch items 1-4.

## Special instructions for the gatekeeper

**Scope limits - what must not be asserted.**

- Not closure of Problem B, and not progress on `delta S_D = 0`, the area contribution, the
  emergent-metric relation, or the map `g^(0) -> g`.
- Not a claim for arbitrary profiles: the polynomial statement is for profiles of total degree at
  most `d`, `d >= 1`; the smooth statement carries the regularity hypothesis at `r^2 = 0` and the
  star-shapedness hypothesis.
- Not a derivation of the RDM statement independent of input (I); the `Osterwalder-Schrader`
  selection of `P_*` is an input, and the whole reading is PROGRAMME CONDITIONAL until Problem A.
- Not a re-derivation of the item-221 nullities: `20/35/56` is used as a consistency target only, and
  the corrected payload says so explicitly ("arithmetic consequences of the formula, not restated
  here as new facts").
- Not a nonlinear result.  The framing is linear in the jets, permanently.
- The corrected E4 sub-claim ("the 16 metric residuals are automatic on the reduced set") is
  **non-load-bearing** for the theorem and is **not propagated** to ledger/frontier.  Do not read it
  as new physics or as progress on the Missing step.

**What to re-check (round 2).**

1. The F2 corrected payload sentence (line 5): confirm it no longer attributes `20/35/56` or `d=4` to
   the solution-space paragraph, that the token `not restated here as new facts` occurs exactly once,
   and that the corrected wording is honest about the source of the numbers (the derived formula).
2. The F1 corrected E4 record: confirm the retraction of the round-1 bounded negative, the corrected
   true statement, the evidence (`explore_decomposition_r2.py` + the gatekeeper's probe), and that
   the correction is proposal-only (not propagated).
3. The r2 splice pins: INS `7ab755da...`/3,250 B, POST `399491ff...`/1,350,442 B, byte accounting
   `1,347,220 + 3,250 - 23 - 5 = 1,350,442`, status `20 -> 21`, anchor PRE L2763 / POST L2773,
   payload POST lines 2763-2772, CRLF 6,759 -> 6,769, 0 bare LF, no BOM.
4. The r2 certificate: `CERT224R2 PASS`, `rc=[0,0,0,0]`, 0 undefined/multiply-defined refs, 0
   Overfull >2pt, 10/10 NEW probes, 3/3 CTRL, 6/6 ABSENT with teeth, git diff clean.
5. The F3 refreshed offsets (767586/767744) and the shift history in the cert comment.
6. That edits (2)/(3) and L2735 are byte-unchanged from round 1 (Q2/Q3), and that every round-1
   artifact is byte-identical (Q5).
7. The Q1 wording: "degree-uniform structural derivation" replaces "extrapolated" in the proposal;
   the payload is unchanged by Q1.