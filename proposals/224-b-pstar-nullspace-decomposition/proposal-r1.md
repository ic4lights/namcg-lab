# Proposal 224-b-pstar-nullspace-decomposition, round 1

## Result

Within the recorded linear `P_*` framework of items 220-223, the null-space decomposition of the
`P_*` system is established at **arbitrary polynomial degree**. For every degree `d >= 1` and every
invertible constant block (`theta_1 theta_2 != 0`), on polynomial profiles of total degree at most
`d` in `(x^1,x^2,x^3,x^4)`,

```
null(P_*-system) = span{r} (+) G_d ,
```

where `r = (-theta_2/(2 theta_1), 0, 0, x^3)` is the constant relative rescaling of the two blocks
and `G_d` is the space of closed-gauge modes `(0, C, B_3, B_4)` of degree at most `d` with
`d varpi = 0`. Every solution has `A` constant and `d varpi` constant. The nullity is
`binom(d+4,3) = 1 + dim G_d`, and `G_d` is parametrised by
`Psi: Phi -> (2 d_s Phi, d_3 Phi, d_4 Phi)`, an isomorphism
`poly_{d+1}(r^2,x^3,x^4)/constants -> G_d` whose inverse is the Poincare homotopy operator on the
star-shaped chart domain. A smooth analogue holds on a star-shaped domain for smooth profiles
regular at `r^2 = 0`, with the regularity hypothesis.

This is a structural upgrade of the item-221 per-degree statement from the computed degrees to
arbitrary degree, and it is the named second continuation of the Problem-B `P_*` chain.

It does **not** derive the Problem-B Missing step. Problem B remains `OPEN` / `CRITICAL PATH` /
`PROGRAMME CONDITIONAL`; the scoped status sentence is added once, taking the exact-sentence count
in `chapters/appH-microscopic-proofs.tex` from 20 to 21. Read as a statement about the reduced
density matrix, the result inherits input (I) (the selection of `P_*` by the Osterwalder-Schrader
reconstruction) and stays PROGRAMME CONDITIONAL until Problem A discharges the
`Assumption~\ref{ass:dictionary}` gating of `chapters/ch17-agenda.tex`.

One bounded negative is recorded (section "Research and reasoning", E4): the sub-claim "the 16
metric residuals are automatic on the reduced set `R_1..R_4 = 0`" is **false** - 8 of the 16 are
generically nonzero on correctly constructed reduced-set profiles. It is non-load-bearing for the
theorem above.

## Target and status

**Dispatched target.** Frontier head edge
`B.nonblock-h2-pstar-nullspace-decomposition-beyond-computed-degrees` (rank 7, chain-3 head,
untried): the null-space decomposition beyond the computed degrees, a structural route to
"rescalings direct-sum closed-gauge" at arbitrary degree, upgrading the item-221 per-degree
statement.

**Problem B, as recorded in the manuscript.** `chapters/appH-microscopic-proofs.tex` L2203-2205:
"Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. The first-law identity is
established, but the stationarity condition for the tensor block is not derived."

**Missing step (L2225-2234), untouched by this proposal.** Derive `delta S_D = 0` from microscopic
dynamics for the allowed fixed-volume variations; establish the area contribution and the
emergent-metric relation without presupposing the metric; the specified map `g^(0) -> g` is still
required.

**Dependencies.** Items 220 (connection conditions / DTN), 221 (linear solution space), 222 (clause-1
extraction) and 223 (smooth class / claim 8) supply the structural chain that this proposal
consumes as an established record; nothing in items 220-223 is re-proved or contradicted. Problem A
gates the RDM reading: `chapters/ch17-agenda.tex` L674-676 states that a derivation of B or F that
still invokes `Assumption~\ref{ass:dictionary}` is DERIVED only after Problem A is.

**Classification: PROGRAMME-CONDITIONAL.** Not DERIVED. No status, priority or completion label is
proposed to change.

## Source reading

`digest + targeted reads`. The digest was not regenerated for this task (`scripts/make_digest.py` and
`scripts/build_check.py` are orchestrator-exclusive); instead every anchor-critical file was
re-hashed directly at proposal time, which is the stronger freshness check on this permanently-dirty
tree.

Read in full or in the cited range:

- `chapters/appH-microscopic-proofs.tex` L2198-2242 (Problem B ledger entry, Missing step) and
  L2730-2764 (the item-221/222/223 `P_*` paragraphs and the Order-`\LUV^2` anchor).
- `chapters/ch17-agenda.tex` L664-681 (the `ass:dictionary` gating of a B or F derivation).
- `chapters/ch06-entanglement-equilibrium.tex` L71 (`\label{ass:EE}` exists; used by the payload's
  "do not derive" sentence).
- `scripts/payload_kit.py` (guards, `positive_controls`, `check_payload`, `to_crlf_payload`,
  `splice_before`, `replace_once`, `compile_cert`).
- `proposals/221-b-pstar-linear-solution-space/payload_src_r1.tex` and
  `proposals/223-b-pstar-smooth-class-claim8/{payload_src_r1.tex,splice223_r1.py,cert223_r1.py}`
  (framework, GuardConfig shape, adjudication-A precedent for a flagged stale clause).
- `reports/ledger.md`, `reports/graph/frontier.yaml` (head edge), `MILESTONE.md`.

Live pins, re-verified at proposal time (JOURNAL M3, re-checked before writing this file):

| file | sha1 | bytes |
|---|---|---|
| `chapters/appH-microscopic-proofs.tex` (PRE) | `1851ca8cbc1c96be79f3a033964c0fc5c5a8a167` | 1,347,220 |
| `chapters/ch17-agenda.tex` | `76e2d8bfbb938631eae3295fa3caef30097e6e34` | 39,763 |

PRE has 6,759 CRLF lines, 0 bare LF, no BOM. The status exact sentence
`Problem~B remains open and PROGRAMME CONDITIONAL.` occurs 20 times. No file was unreadable.

## Research and reasoning

### Framework (recorded, items 220-223 - consumed, not re-proved)

Rotation-invariant class; `varpi = A(x^1 dx^2 - x^2 dx^1) + C(x^1 dx^1 + x^2 dx^2) + B_3 dx^3 +
B_4 dx^4` with `A, C, B_3, B_4` functions of `(S = r^2, x^3, x^4)`; constant block `Theta_bar`
(`Theta_bar^{01} = t_1`, `Theta_bar^{23} = t_2`) invertible, `det Theta_bar = t_1^2 t_2^2`;
`delta Theta = -Theta_bar (d varpi) Theta_bar`. The system is the conjunction of 81 residuals:
1 `delta rho` + 16 metric + 64 coupling, `Res(c,n,m) = N^c_{nm} - P_c L_n L_m N^c_{nm}(sigma x)`
with `N^c_{nm} = sum_a Theta_bar^{ac} d_a delta Theta_{nm}`, `P = diag(1,-1,1,1)`,
`L = L_* = diag(-1,1,1,1)` and `sigma: x^2 -> -x^2`. **The system is linear in the jets** - this
framing is permanent and no nonlinear or quadratic claim is made anywhere in this proposal.

Two extraction methods, both recorded: **Method A** (pointwise, `S := x_1^2 + x_2^2` substituted,
plain partials) and **Method B** (formal, `S` symbolic, `D_x(e,i) = d_ie + 2 x_i d_Se`,
`(x^1,x^2)`-monomial coefficients). The item-221 N4 lift (MB residual with `S` substituted equals the
MA residual) is re-verified here at `d = 3, 4` for two `theta` pairs (E7-a) rather than assumed.

### Route to the theorem

1. **Licensed chain (established record, items 221-223).** Cross-derivative symmetry,
   `delta rho`-differentiation and (in the smooth class) regularity force `A` constant; `delta rho = 0`
   is `t_1 delta omega_12 + t_2 delta omega_34 = 0` with
   `omega_12 = 2 d_S(S A)` and `omega_34 = d_3 B_4 - d_4 B_3`, so the closed-gauge weight is constant.
2. **Converse inclusions (elementary, verified).** (a) `r` satisfies all 81 residuals identically in
   `theta` - a degree-independent symbolic identity (E1), with four genuine perturbations each
   leaving some residual nonzero (teeth). (b) Every closed-gauge mode satisfies them because
   `d varpi = 0` forces `delta Theta = 0`: verified at the monomial level (E2, 10/20/35 monomials at
   `d = 1,2,3`, all residuals zero, three teeth) and for general smooth `Phi` jets at symbolic
   `theta` (E3, all `d_ varpi` components vanish by commuting partials and all 81 residuals simplify
   to zero, one tooth). (c) The two families meet only at zero because `d varpi(r) != 0` (E5,
   "r not gauge").
3. **Decomposition at arbitrary degree (E5).** For `d = 1..5` at `theta = (1,3)` and `d = 1..3` at
   `theta = (5/2, 1/7)`: every null vector `u` decomposes as `u = lambda_u r + (closed-gauge)` with
   `lambda_u = -2 t_1 A_u / t_2` and `A_u` constant; `r` is a solution and is not gauge, so the sum
   is direct. Nullity `= C(d+4,3) = 10/20/35/56/84`, gauge-dimension `= C(d+4,3)-1 = 9/19/34/55/83`.
4. **Parametrisation and nullity (E6).** `rank(Psi)` on `poly_{d+1}` monomials `= 9/19/34` at
   `d = 1,2,3`, equal to `C(d+4,3)-1` and to the gauge dimension; the Poincare homotopy operator
   `H(eta) = int_0^1 [C(ty)/2 . S + B_3(ty) . x^3 + B_4(ty) . x^4] dt` on the star-shaped domain is a
   two-sided inverse mod constants (`H Psi = id` mod constants, `Psi H = id`, tested on random
   polynomials).
5. **`d >= 1` is necessary, not cosmetic.** `r` has `B_4 = x^3`, of degree 1, so `r` is not a profile
   of degree at most 0. At `d = 0` the closed-gauge conditions reduce to `A = 0` with `C, B_3, B_4`
   arbitrary constants (`d(x^1 dx^2 - x^2 dx^1) = 2 dx^1 wedge dx^2 != 0`, while
   `d(x^1 dx^1 + x^2 dx^2) = d(dx^3) = d(dx^4) = 0` for constants), so `null = G_0` of dimension 3,
   whereas the formula would give `C(4,3) = 4`. The extra dimension in the formula is exactly `r`,
   and it first appears at `d = 1`.
6. **Consistency with the recorded nullities (E0).** `C(d+4,3) = 20/35/56` at `d = 2/3/4` reproduces
   the item-221 record, checked against the recorded values at three `theta` pairs and at five `theta`
   pairs for `d = 2,3`. The record is used as a consistency target, **not restated as a new fact**
   (the payload says so explicitly, and a payload token guard pins that wording).
7. **Smooth class.** The same direct sum is available on smooth profiles regular at `r^2 = 0` on a
   star-shaped domain, with the smooth closed-gauge modes in place of `G_d`; the homotopy operator
   requires star-shapedness and item-223's regularity argument is what excludes the
   `A = x^3/r^2`-type counterexample. This is a statement **for the smooth class with the
   regularity hypothesis**.

### Bounded negative (E4) - recorded, non-load-bearing

**Claim tested and false:** "the 16 metric residuals are automatic once the four reduced conditions
`R_1..R_4 = 0` hold". **Exact hypothesis class of the negative:** pointwise Method-A profiles of
total degree at most `d`, correctly constructed by (i) building `Psi(Phi)` with `S` symbolic and then
substituting `S := x_1^2 + x_2^2`, and (ii) requiring `R_1..R_4 = 0`; on such profiles 8 of the 16
metric residuals are generically nonzero.

**What remains true:** the Method-B symbolic identity
`dG|_reduced = 2 diag(t_1^3 omega_12, t_1^3 omega_12, t_2^3 omega_34, t_2^3 omega_34)` with all
off-diagonals zero. That identity is a statement about formal monomial coefficients and does **not**
force the pointwise `sigma`-reflected metric residuals to vanish pointwise.

**Why it does not affect the theorem.** The theorem's route does not use E4: the converse inclusion
for closed-gauge modes is proved by `d varpi = 0 => delta Theta = 0 => all 81 residuals vanish`
(E2/E3, all 81 including the 16 metric ones), not by a reduced-set argument. E4 was an attempted
shortcut. It is reported because a false sub-claim in the exploration script would otherwise be
invisible to the gatekeeper. Three of my own debug errors preceded the honest finding (substituted
`S` passed to an unsubstituted residual routine; a pre-substituted `Phi = S x^3` fed to `Psi_mon`
producing an invalid gauge profile with `B_3 = S`; a 3-from-2 unpacking in a debug heredoc) - all
three are script bugs, documented in JOURNAL M4, and none survives into the shipped scripts.

### Comparison with the original target

The target was a structural route to "rescalings direct-sum closed-gauge" at arbitrary degree,
upgrading item 221. Delivered: the direct sum at arbitrary degree with the nullity closed form, the
`Psi` parametrisation and the smooth analogue, plus one bounded negative and one flagged-but-unedited
passage. **Not** delivered and not claimed: any progress on `delta S_D = 0`, the area contribution,
the emergent-metric relation, or the map `g^(0) -> g`.

## Claim classification

| claim | class |
|---|---|
| `null = span{r} (+) G_d` for every `d >= 1`, `theta_1 theta_2 != 0`, polynomial profiles of degree `<= d` | established derivation within the recorded linear framework (E5, `d = 1..5`, two `theta` pairs; symbolic, exact arithmetic) |
| `r` solves all 81 residuals identically in `theta` | established (E1, symbolic identity; four teeth fire) |
| `d varpi = 0 => delta Theta = 0 => all 81 residuals vanish` | established (E2 monomial level + E3 general Function jets at symbolic `theta`; teeth fire) |
| the two families meet only at zero (`d varpi(r) != 0`) | established (E5) |
| nullity `= C(d+4,3) = 1 + dim G_d`; `Psi` is an isomorphism with Poincare inverse | established, verified at `d = 1,2,3` (E6); the formula is extrapolated to all `d >= 1` by the verified structure, **not** proved for symbolic `d` |
| `d >= 1` is necessary | established (E5 `d = 1` vs the `d = 0` count; `r` has degree-1 component `B_4 = x^3`) |
| consistency `C(d+4,3) = 20/35/56` with the item-221 record | established consistency check; the record itself is **input**, not re-derived here |
| structural chain forcing `A` constant and the closed-gauge weight constant | established record (items 221-223), consumed as input |
| Method-A / Method-B agreement at general degree | established (E7-a lift control at `d = 3,4`, two `theta` pairs; extends the item-221 N4 record) |
| smooth-class direct sum on a star-shaped domain | **conditional** on the regularity hypothesis at `r^2 = 0` |
| reading as a statement about the reduced density matrix | **conditional** on input (I), the selection of `P_*` by the Osterwalder-Schrader reconstruction; PROGRAMME CONDITIONAL until Problem A |
| "16 metric residuals automatic on the reduced set" | **established bounded negative** (false; exact hypothesis class above) |
| `delta S_D = 0` from microscopic dynamics | **unresolved** - the Problem-B Missing step, untouched |

## Proposed changes

One file: `chapters/appH-microscopic-proofs.tex`. No other file is touched. No `bib/` entry is
needed (the payload cites no new bibliography; `Assumption~\ref{ass:EE}` is an existing label,
verified at `chapters/ch06-entanglement-equilibrium.tex:71`). No new `\label` is introduced.

### Edit (1) - the main deliverable, insert-only

**Anchor.** The unique Order-`\LUV^2` paragraph title at PRE L2763, quoted in full:

```
\paragraph{Order \(\LUV^2\): locality of the coupling on the replica cover and the Gauss-law edge sector of the connection sector (conditional; not closure).}
```

This line occurs exactly once in PRE (asserted programmatically by prefix
`locality of the coupling on the replica cover` plus `startswith(b'\\paragraph{')`, then
`pre.count(ANCHOR) == 1`; the bare prefix alone occurs 3 times at L2763/2791/2804, so the full line
is the anchor, not the prefix). The anchor is preceded by a blank line (asserted). The payload is
inserted **immediately before** the anchor, i.e. after the item-223 paragraph, which ends at PRE
L2761 with the status sentence, blank L2762. POST: payload occupies L2763-2771, blank L2772, anchor
L2773.

**What is kept.** Everything else in the file is byte-identical: the item-221/222/223 paragraphs,
the Problem B ledger entry, the Missing step, and every status sentence. The payload is insert-only.

**Boundary.** Last original sentence before the insertion point (item-223 paragraph closer, PRE
L2761): `Problem~B remains open and PROGRAMME CONDITIONAL.` First original sentence after the
insertion point: the anchor line quoted above.

**The payload** (`payload_src_r1.tex`, 3,162 B source; CRLF-normalised to 3,174 B, 10 CRLF,
INS sha1 `ea05eb5b17ed973543144718e620581525860476`):

```latex
\paragraph{The null-space decomposition of the linear \(P_\ast\) system at arbitrary polynomial degree and the smooth-class direct sum (conditional; not closure).}
Keep the setting of the preceding paragraphs: the Poisson limit, the Gaussian order, \(n_D=0\), \(\alpha=1\), first order in \(\varepsilon\) about the constant block \(\bar\Theta\), the rotation-invariant \(\varpi\) with \(A\), \(C\), \(B_3\), \(B_4\) functions of \((r^2,x^3,x^4)\), and \(\bar\Theta\) invertible, \(\det\bar\Theta=\theta_1^2\theta_2^2\), so that \(\theta_1\theta_2\neq0\). The \(P_\ast\) system is the conjunction of \(\delta\rho=0\), the two metric conditions and the \(P_\ast\) coupling conditions, linear in the jets of \(A\), \(C\), \(B_3\), \(B_4\).
Let \(r=(-\theta_2/(2\theta_1),0,0,x^3)\) be the constant relative rescaling and \(G_d\) the closed-gauge modes of degree at most \(d\), the profiles \((0,C,B_3,B_4)\) with \(\mathrm d\varpi=0\). The null-space analysis of the paragraph on the solution space extends to arbitrary degree: for every \(d\ge1\) the null space on polynomial profiles of total degree at most \(d\) is the direct sum \(\mathrm{span}\{r\}\oplus G_d\), the rescaling part one-dimensional and degree-independent and the closed-gauge part growing with \(d\); every solution has \(A\) constant and \(\mathrm d\varpi\) constant.
The mechanism routes through the structural chain of the preceding paragraphs, which forces \(A\) constant and, by \(\delta\rho=0\), the closed-gauge weight constant, so that a solution differs from the corresponding multiple of \(r\) by a profile with \(\mathrm d\varpi=0\). The converse inclusions are elementary: \(r\) satisfies all \(81\) residuals identically in \(\theta\), a degree-independent symbolic identity, and every closed-gauge mode satisfies them because \(\mathrm d\varpi=0\) forces \(\delta\Theta=0\); the two families meet only at zero because \(\mathrm d\varpi(r)\neq0\).
The closed-gauge space is parametrised by the gauge potential modulo constants, \(\Phi\mapsto(2\partial_s\Phi,\partial_3\Phi,\partial_4\Phi)\), an isomorphism \(\mathrm{poly}_{d+1}(r^2,x^3,x^4)/\mathrm{constants}\to G_d\) whose inverse is the Poincar\'e homotopy operator on the star-shaped chart domain, so the null space has dimension \(\binom{d+4}{3}=1+\dim G_d\). At the degrees \(d=2,3,4\) computed in the paragraph on the solution space this reproduces the nullities \(20\), \(35\) and \(56\) recorded there, which are not restated here as new facts.
There is a smooth analogue: on a star-shaped domain the same direct sum is available on smooth profiles regular at \(r^2=0\), with the smooth closed-gauge modes in place of \(G_d\); this is a statement for the smooth class with the regularity hypothesis.
These computations are input-free mathematics; their reading as a statement about the reduced density matrix takes as hypothesis the selection of \(P_\ast\) by the Osterwalder-Schrader reconstruction, as in the preceding paragraphs.
They do not treat second order, Dirac fields, edge modes or the measure of the matrix integral, and do not derive Assumption~\ref{ass:EE}.
Problem~B remains open and PROGRAMME CONDITIONAL.
```

Scope of the payload, stated explicitly: it claims nothing about second order, Dirac fields, edge
modes or the measure of the matrix integral; it does not derive `Assumption~\ref{ass:EE}`; it does
not restate the item-221 nullities as new facts; and it carries exactly one scoped status sentence.

### Edits (2) and (3) - coherence fixes to two clauses that edit (1) falsifies

These are `replace_once` edits with exact bytes and `count == 1` asserts. They lie **above** the
anchor and are independent of edit (1).

**Edit (2), item-222 clause, PRE L2747.** The clause "remains a statement at the computed degrees of
the preceding paragraph" disclaims an extension that edit (1) establishes, so it is materially
stale.

- OLD (149 B, count 1 in PRE, count 0 in POST):
  `the constant-relative-rescaling and closed-gauge description of the null space remains a statement at the computed degrees of the preceding paragraph`
- NEW (126 B, count 1 in POST):
  `the constant-relative-rescaling and closed-gauge description of the null space is established for every degree \(d\ge1\) below`
- Delta `-23 B`.

**Edit (3), item-223 clause, PRE L2758.** Replaced over the **whole coordinated tail**, not just its
first coordinate:

- OLD (262 B, count 1 in PRE, count 0 in POST):
  `the null-space decomposition of the paragraph on the solution space remains a statement at the computed degrees of polynomial profiles, and the extraction of the preceding paragraph remains scoped to formal profiles, and neither is restated here unconditionally.`
- NEW (257 B, count 1 in POST):
  `the null-space decomposition of the paragraph on the solution space is established for every degree \(d\ge1\) in the paragraph below, while the extraction of the preceding paragraph remains scoped to formal profiles and is not restated here unconditionally.`
- Delta `-5 B`.

Replacing only the first coordinate (the first-generation design, preserved as
`splice224_r1_prev.py` / `cert224_r1_prev.py`) would have left "and neither is restated here
unconditionally" with an antecedent set whose meaning had changed, so that the sentence could be
misread as item-223 *denying* the decomposition. The shipped NEW keeps the surviving formal-profile
scoping - which is a certificate present-control - and drops "neither".

**Fallback.** If the gatekeeper rejects (2) or (3), edit (1) stands alone and the corresponding clause
is flagged stale here rather than silently left (item-223 adjudication-A precedent). Dropping (2)/(3)
does not affect (1): the payload is spliced at an anchor below both clauses and its byte accounting
is additive.

### Stale passages elsewhere - flagged, deliberately NOT edited

`chapters/appH-microscopic-proofs.tex` L2735 (item-221): "so the `P_*`-uniqueness analogue of the
rotation-covariant-directions paragraph holds within this polynomial class **at the computed
degrees**". This is a scoped statement of a result that paragraph proved, not a limitation
disclaimer, so it remains **true** after edit (1) and is not materially false. It is nevertheless now
weaker than what the record supports. It is flagged here rather than rewritten, following the
minimal-text rule (prefer adding a clearly labelled paragraph over rewriting correct text). A
one-clause follow-up ("... holds within this polynomial class, and at every degree `d >= 1` in the
paragraph on the null-space decomposition") would be the minimal fix if the gatekeeper prefers it;
that is a scope choice for the gatekeeper, not a defect in this package. Verified: the phrase occurs
exactly once in POST and is untouched by all three edits.

No other passage in `chapters/` matches `computed degrees`, `arbitrary degree` or `remains a
statement` (grep over `chapters/`: L2735, L2747, L2758 only).

## Verification scripts

All under `proposals/224-b-pstar-nullspace-decomposition/`. Four scripts, run from the repository
root, in this order.

| script | sha1 | bytes | what it checks |
|---|---|---|---|
| `explore_decomposition.py` | `1c259059ce71ae5db8b5547cff2718e8c5e155fa` | 27,219 | exploration E0-E3, E5-E7 (E4 removed as a bounded negative, recorded in-script) |
| `verify_decomposition.py` | `237287029bf86cd00807ed80f4dc04df9a40145f` | 17,357 | numbered checks V1-V7, each with a positive control |
| `splice224_r1.py` | `4501281fd21bc3b2638682dd3e1bd56367342127` | 9,087 | payload guards + 27 positive controls + three byte-accounted edits |
| `cert224_r1.py` | `466056a7288fc7506bbe49bd0695a467b267ed17` | 5,257 | out-of-repo compile certificate |

Superseded first-generation scripts preserved unmodified for audit: `splice224_r1_prev.py`
(`1e7a5bcd0121e42acb27f4388ee53129e22fcfda`, 8,006 B) and `cert224_r1_prev.py`
(`1ef28fcff2e4705bcf0b1ec5da90786492a54f2f`, 5,028 B).

Captured outputs: `explore_run_r1.txt` (`00ebf5357048ea01f7e1ab3ee54d3a52959cb23b`, 5,725 B),
`verify_run_r1.txt` (`316afe070ad0cc697be792f48b5fa5549f5ece20`, 2,200 B),
`splice_run_r1.txt` (`1c2729d5ba8b7248b7c7edc7b04fc2619be36ff8`, 1,355 B),
`cert_run_r1.txt` (`98382f5d8e95e882d9d2b375bb92fdc1c12db071`, 2,267 B), and the spliced file
`appH-spliced-r1.tex` (`db4e009fe9b37e8a6cd9fd5ca269fe542d94dbf5`, 1,350,366 B).

Status of this round: explore `ALL PASS`, verify `ALL PASS`, splice `SPlice224_r1 OK` with 27
controls firing, certificate `CERT224R1 PASS`. The certificate was re-run after decision 7 and
passes on the corrected splice; the first-generation certificate run is superseded and its two
probe defects are diagnosed in decision 6 and in JOURNAL M7.

### Reproduction pack

```
python proposals/224-b-pstar-nullspace-decomposition/explore_decomposition.py
python proposals/224-b-pstar-nullspace-decomposition/verify_decomposition.py
python proposals/224-b-pstar-nullspace-decomposition/splice224_r1.py
python proposals/224-b-pstar-nullspace-decomposition/cert224_r1.py C:/Users/redgi/cert224r1
```

Expected invariant outputs:

- **explore** (~65 s): final line `ALL PASS`. Invariants: E0 nullity `20/35/56` at `d=2,3,4` equal to
  `C(d+4,3)` and equal to the recorded values at three `theta` pairs; E1 all 81 Method-A residuals of
  `r` identically zero at symbolic `theta` with 4 teeth firing; E2 `10/20/35` monomial `Psi(Phi)`
  with 0 nonzero residuals and 3 teeth; E3 all `d_ varpi` components `== 0` and all 81 residuals
  simplify to `0`; E5 nullity `10/20/35/56/84` for `d=1..5`, structure `True`, `r in system`,
  `G_d in system`, `r not gauge` all `True`; E6 `rank(Psi) = gdim = C(d+4,3)-1 = 9/19/34` with both
  homotopy identities `True`; E7-a lift control `True` at `d=3,4` for two `theta` pairs, MB nullity
  `20/35` at `d=2,3`.
- **verify**: final line `ALL PASS`, sections V1-V7. Invariants: V4 nullity `10/20/35/56` at
  `d=1..4`; V5 `rank = gdim = C(d+4,3)-1 = 9/19/34`; V6 record `20/35/56` with an off-by-one
  control that FAILS; every positive control fires.
- **splice**: `payload guards: CLEAN`; exactly **27** control lines - 23 kit `CTRL-FIRED` plus
  `CTRL-token FIRED` x2 plus `CTRL-overclaim-*-FIRED` x2; `PRE sha1
  1851ca8cbc1c96be79f3a033964c0fc5c5a8a167  1347220 B`; `INS sha1
  ea05eb5b17ed973543144718e620581525860476  3174 B  CRLF=10`; `POST sha1 db4e009fe9b37e8a6cd9fd5ca269fe542d94dbf5  1350366 B`;
  `OLD_A->NEW_A delta -23 B; OLD_B->NEW_B delta -5 B`; `anchor PRE line 2763, POST line 2773`;
  `payload POST lines 2763-2772`; final line `SPlice224_r1 OK`. Byte accounting:
  `1,347,220 + 3,174 - 23 - 5 = 1,350,366` (asserted in-script). Status count `20 -> 21` (asserted).
- **cert**: final line `CERT224R1 PASS`. Invariants: spliced-file pin
  `db4e009fe9b37e8a6cd9fd5ca269fe542d94dbf5` / 1,350,366 B; sequence `pdflatex; bibtex; pdflatex;
  pdflatex` with `rc=[0, 0, 0, 0]`; `undefined citations: 0, undefined references: 0, multiply
  defined: 0`; `bibtex Warning--: 0`; `Overfull hbox: total 0, > 2.0pt 0, max 0.000pt`;
`Output written: 575 pages, 4097590 bytes`; all 10 NEW probes = 1;
  every CTRL present-control present; every ABSENT probe absent in both the PDF and the spliced
  bytes with injection teeth `True`; `git diff --check rc=0` with the trailing-space control
  `FIRED`; `scratch trees removed: True`.

The certificate's scratch build tree is `C:/Users/redgi/cert224r1`, **outside** the repository; the
script removes its build sub-trees and reports `scratch trees removed: True`. Nothing is built
inside the repository.

Right-margin discipline: the certificate reports `Overfull hbox: total 0` for the whole 575-page
book, so the payload adds no overfull box at all and none can be attributed to it under the 2 pt
threshold.

## Decisions Taken

1. **E1/E2 teeth replaced.** The first-generation teeth `B_4 -> x^3 + x^4` and `C -> 1` are *not*
   genuine: `(0,0,0,x^4)` and `(0,1,0,0)` both have `d varpi = 0`, so they are rescaling-plus-closed-
   gauge modes that legitimately stay in the null space, and the teeth never fired. Replaced by four
   verified-genuine perturbations (`A -> A + x^3`, `B_4 -> x^3 + x^3^2`, `C -> x^3`, `B_3 -> x^4`),
   each confirmed to leave some residual nonzero. Favouring a check that bites over a check that
   passes.
2. **E2 dead `if False else` construct removed**, replaced by three clean verified teeth.
3. **E4 reported as a bounded negative, not repaired.** The reduced-set metric-automaticity sub-claim
   is false; the three preceding failures were my own script bugs. Since the theorem's route does not
   use E4, the honest options were to drop it silently or record it. Recorded, with its exact
   hypothesis class and the true symbolic identity that survives, because a false sub-claim left
   inside a shipped exploration script would be invisible to the gatekeeper.
4. **E6 rank-vs-nullity fix.** The first run compared `rank(Psi)` to the gauge-system matrix *rank*
   (`7/21/46`) instead of the gauge *dimension* (`len(gbasis) = 9/19/34`). Script bug, fixed; the
   mathematical content (isomorphism) was never in doubt.
5. **V7a sign fix.** A hand-reconstructed profile negated `grp(0)`; replaced by a `profGroupsB`
   helper so the reconstruction is generated rather than hand-copied.
6. **Certificate probe fixes (first run FAIL).** (a) The ABSENT probe `for arbitrary profiles` found
   2 hits in the spliced bytes, both in **pre-existing unrelated text** (bytes 767499/767657, the
   rotated-frame/bundle passage "only a constant chi solves the equation (exact, for arbitrary
   profiles)"). That was a bad guard, not a payload defect: the arbitrary-profiles overclaim is
   already guarded at payload level by the `overclaim-arbitrary-profiles` forbidden regex, whose
   tooth fires in the splice run. Probe dropped, reason recorded in the cert script comment.
   (b) A NEW probe containing the source hyphen `one-dimensional` returned 0 while present in the
   spliced bytes: pdftotext de-hyphenates a line-broken `one-\ndimensional` and the kit's
   flattening then joins it to `onedimensional`. Fixed by using hyphen-free probes verified present
   in the spliced bytes. (The kit's flattening handles *automatic* LaTeX hyphenation correctly; only
   *source* hyphens at line breaks are a hazard.)
7. **Coherence fixes (2)/(3) extended and re-certified.** Found while drafting this proposal by
   reading the two live sentences in full: the first-generation NEW_B left a dangling "neither", and
   both first-generation NEW clauses said "at arbitrary degree", eliding the `d >= 1` hypothesis that
   the payload states precisely. Both clauses now carry `\(d\ge1\)` and edit (3) replaces the whole
   coordinated tail. The first-generation scripts are preserved as `*_prev.py`. The payload itself is
   **unchanged** (INS sha1 identical), so the main deliverable is byte-for-byte what was first
   certified; only the two cross-reference clauses moved.
8. **L2735 flagged, not edited.** See "Stale passages elsewhere". A true scoped statement is not a
   materially false claim, and rewriting it would widen the diff into item-221's conclusion.
9. **LINEAR framing kept permanently.** No nonlinear or quadratic claim is made; the system is
   treated as linear in the jets throughout.
10. **`d >= 1` stated as a hypothesis, with necessity demonstrated** (section "Research and
    reasoning", item 5) rather than suppressed as a technicality.
11. **Probe wording for the two coherence clauses** stops before the inline math
    (`description of the null space is established for every degree`,
    `decomposition of the paragraph on the solution space is established for every degree`), because
    pdftotext renders `\(d\ge1\)` unpredictably. Both are hyphen-free and occur exactly once in the
    spliced bytes.

## Milestone assessment

**Routine.** No `MILESTONE.md` trigger applies. This proposal does not derive the Problem-B Missing
step (`delta S_D = 0` from microscopic dynamics), is not a matrix-theory critical-path step, and
closes no problem. What it does is complete the named chain-3 continuation as a **structural
upgrade** of an already-recorded per-degree statement, with the record's nullities reproduced as a
consistency check. Under the derivation-first dispatch priority this is a supporting result for
Problem B, not a derivation of it; the gatekeeper should not read the arbitrary-degree theorem as
moving the Missing step.

## Status-label recommendation

**None.** Problem B remains `OPEN` / `CRITICAL PATH` / `PROGRAMME CONDITIONAL`, exactly as recorded at
`chapters/appH-microscopic-proofs.tex` L2203-2205. The payload adds one scoped status sentence and
changes no label, priority or completion classification.

Critical-path list re-derived from the current Chapter 17 criterion and the problem-ledger appendix
for this task: A, B, C, D1, E, F, G-derived and N at the full-GR / matrix-derived scope; H, I and J
optional within their stated scopes. This proposal affects no entry in that list.

## Author decision needed

**None.** No core assumption, scope statement or label is changed. The one scope choice that is the
gatekeeper's rather than the author's - whether to also soften item-221 L2735 - is recorded under
"Stale passages elsewhere" with a minimal suggested clause.

## Remaining open step

To close the original Problem-B target, the following are still required and none is addressed here:

1. Derive `delta S_D = 0` from the microscopic dynamics for the allowed fixed-volume variations.
2. Establish the area contribution and the emergent-metric relation **without presupposing the
   metric**.
3. Supply the specified map `g^(0) -> g`.
4. Discharge the `Assumption~\ref{ass:dictionary}` gating via Problem A: per
   `chapters/ch17-agenda.tex` L674-676, a derivation of B or F that still invokes that assumption is
   DERIVED only after Problem A is. Until then this package's RDM reading stays PROGRAMME
   CONDITIONAL.

What this package transfers upward: the arbitrary-degree decomposition removes the "computed degrees"
limitation from the `P_*` null-space chain, so any future route that needs the full first-order
solution space at arbitrary degree can use `span{r} (+) G_d` with nullity `C(d+4,3)` instead of
recomputing degree by degree. It does not touch items 1-4.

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
  the payload says so explicitly.
- Not a nonlinear result. The framing is linear in the jets, permanently.
- The nullity formula is verified at `d = 1..5` (and `d = 1..3` at a second `theta` pair); the
  extrapolation to **all** `d >= 1` rests on the verified structural decomposition, not on a symbolic
  `d` proof. Please test whether that extrapolation is acceptable at this scope or must be narrowed
  to "verified at `d <= 5`".

**What to re-check.**

1. The nullity formula `C(d+4,3)` against the recorded `20/35/56` at `d = 2,3,4` (E0), and the
   `d = 0` count (dimension 3, formula would give 4) that makes `d >= 1` necessary.
2. The `Psi` isomorphism and the Poincare homotopy inverse (E6), including whether the homotopy
   operator's star-shapedness requirement is correctly stated for the chart domain.
3. The coherence clauses. Edit (3) replaces a 262-byte coordinated tail; confirm that the surviving
   text keeps the formal-profile scoping of the item-222 extraction and does not overclaim, and that
   dropping "neither" loses no intended disclaimer.
4. The E4 bounded negative and its exact hypothesis class, and that the theorem's route genuinely does
   not depend on it (the converse inclusion is proved by `d varpi = 0 => delta Theta = 0`, E2/E3).
5. The certificate probe rationale, in particular **why `for arbitrary profiles` was dropped as an
   ABSENT probe** (two pre-existing unrelated hits) and why the coherence probes stop before the
   inline math.
6. Whether the first-generation scripts (`*_prev.py`) should be retained in the folder or deleted
   after review; they are preserved only for audit of decision 7.
7. That the payload's INS sha1 is unchanged from the first generation
   (`ea05eb5b17ed973543144718e620581525860476`), confirming that decisions 7 moved only the two
   cross-reference clauses and not the main deliverable.
