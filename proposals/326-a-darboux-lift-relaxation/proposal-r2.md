# Proposal 326-a-darboux-lift-relaxation, round 2

Round 2 responds to review-r1 (VERDICT: ACCEPT WITH REQUIRED REVISIONS,
FLAGS: RESEARCHER-DECISION, 0 blocking / 3 major). All three major
findings are addressed: **M1** (payload adjoint display: `V` defined from
the dressed derivative's own coefficients and `div V = 0` recorded —
gatekeeper option (a), corrected-snippet region applied), **M2** (control
B4b rebuilt so it can fail), **M3** (the two selection-based manuscript
records added to the stale-passages note with truth statements and
qualification senses; ch06 L169 flagged for the author and the sibling
chain). All three optional minors are applied: **m2** (Moyal attribution
corrected), **m3** ("alone" tightened), **m4** (well-definedness
qualifier). Minor **m1** is also discharged inside the pack (D1a relabelled;
new projection-case checks D1g/D1h). The mathematical content of round 1 is
unchanged — review-r1 independently re-derived it — and the new checks
(B2b/B2c, D1g/D1h) verify the round-2 corrections without new physics and
without new assumptions. Because the payload bytes changed, the full
certificate chain was re-run: verification 65 checks / 0 failures
(deterministic, re-run byte-identical); generator guards CLEAN, exactly
22 CTRL-FIRED, G1/G2/G3 with controls plus a new G4 pinning the M1
correction snippets; fresh out-of-repo compile certificate CERT PASS with
the margin baseline unchanged (max Overfull 0.245pt, none above 2pt).
Nothing is closed: sub-problem 1 remains open (state not constructed,
orders beyond the first open, class bounded), Problem A remains
`Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label.
Completion: PROGRAMME CONDITIONAL.` (appH L15-17, re-read live), and no
status, priority or completion label is changed or proposed.

## Round 2 changelog (finding -> change)

| finding | change made | where |
|---|---|---|
| **M1** (major, payload text) | Option (a) applied. The formal-adjoint display now carries the definition `V_\beta=\theta_0^{\alpha\beta}\theta_0^{\mu\nu}\partial_\alpha b_\nu` (the C2 coefficient of the dressed derivative, proposal-r1 L268-270) and the payload records `div V = \theta_0^{\mu\nu}\theta_0^{\alpha\beta}\partial_\alpha\partial_\beta b_\nu = 0` by the antisymmetry of `\theta_0` against the Hessian of `b` — the payload's own B2 mechanism, re-derived here (§M1) and verified in-pack as B2b for all four `\mu` with control B2c. G3/S2 caveat "formally and modulo the generators that vanish on the boundary" preserved verbatim (guard YES); closer sentence byte-unchanged; the qualifier "of the dressed commutator" survives (payload L55). Three deviations from the review's snippet, all flagged in Decisions Taken 1-3 and for the gatekeeper: (i) the inline `div V` identity is set as a display (the snippet's wrap would trip the kit's per-line inline-split guard and its inline body would exceed `max_inline`=90 by 5 bytes); (ii) the region-initial word form is r1's certified "onto the **relabelled** cut" (matching corpus appH L3610-3611), not the review snippet's "relabelling" — a transcription drift in the snippet, not adopted; (iii) the display carries a terminal comma and "since ... by the antisymmetry" framing per the snippet. | `payload_src_326_r2.tex` L35-52; verify B2b/B2c; generator G4 S4/S5 |
| **M2** (major, verification script) | B4b rebuilt, not withdrawn. It now asserts the claimed orbit-shift formula `-i eps theta_0^{ab} theta_0^{mu c} (d_a d_c lam) d_b` (i) evaluates to 0 for constant `lam` and (ii) for `lam = y2*y4` (`d_1 d_3 lam = 1`, selected by `theta_0^{23}=th2` at `mu=2`) is a NONZERO operator — `I*eps*th1*th2*Derivative(f, y1)` — and agrees with the shift `D^{G+lam}-D^G` computed directly from the symbol definitions. A structurally wrong formula (wrong contraction, missing `d_b f`, first derivatives of `lam`) fails (ii). The round-1 vacuous version (bare Symbol, expression compared with itself) is gone. The summary is restated honestly: **65 checks** (r1's 59, with B4b rebuilt in place, plus 2 new Part A pins for M3, B2b/B2c, D1g/D1h). | `verify_326_r2.py` B4b; capture line 34 |
| **M3** (major, proposal record) | Both omitted records added to the stale-passages note below with verbatim quotes, an explicit truth statement (they remain true as records of what 325 took as inputs) and the precise qualification sense of relaxation 1 (the five ingredients do not consume the `S_h`-minimiser property; a Darboux tuple is still required; appH L2312-2317 and L2332 record that the resulting cut does depend on `h`). ch06 L169's unqualified "selection-based" characterisation is flagged for the author and for the sibling chain. **No ch06 edit** (deferred to the sibling per review-r2 (325) L133); no payload text change and no manuscript change from this finding. Both records are now pinned verbatim in verify Part A (2 new checks, found 1 each). | §Proposed changes, stale-passages note items 4-5; verify Part A |
| m1 (minor) | D1a label corrected to "rank D = 2 < dim V = 7 (commutant nontrivial)" (in the r1 model `range(D) subset V`, so the projection there is the identity). New D1g/D1h exercise the projection case the dressed centre statement genuinely needs: `H = R^9`, `dim V = 5`, `rank D = 3`, `range(D) not subset V` (residual 3.79); the centre equals `P_V(range D)` exactly (residual 8.08e-16, commutant pairing 1.22e-16), `dim centre = rank D = 3`; both controls fire (field outside the commutant 3.96; momentum outside the centre 1.00). The pack no longer depends on the gatekeeper's scratch script for this case. | verify Part D |
| m2 (minor) | Stale-passages note item 1 corrected: the Moyal refinement is NOT attributed to appH L3621's remainder (that is the Jordan difference `J^X_mu - J'_mu`, appH L3566-3567, even in `theta_0`, order `theta_0^2`, exact formula appH L2285). It refines the warrant of 325 ingredient (v) — the commutator / `ad^X` side — and is consistent with, and a re-derivation of, the corpus record at appH L2516 ("the sum of the odd terms of order at least three of the Moyal expansion of `i ad_chi`"). | §Proposed changes, item 1 |
| m3 (minor) | Payload L2-3: "a function of the first-order profile `b = A - dG` **and the Darboux data, with no selection input**" (replaces "alone"). | payload L2-3 |
| m4 (minor) | Payload L7-8: "The construction is then **well defined at every orbit point of the regime; the resulting cut depends on the representative**." | payload L7-8 |
| (self-caught) | My first r2 draft copied the review snippet's "relabelling" at the region start, drifting from r1's certified "relabelled" and the corpus spelling; caught by the r1-to-r2 payload diff, restored, and the whole chain re-run (this is why the certificate below is the second run; the first-run bytes were never proposed for integration as final). The payload source also gained the trailing-LF convention of r1 (no payload-byte effect; `to_crlf_payload` normalisation is identical). | Decisions Taken 3, 8 |

## Result

The three required corrections are delivered and the full certificate
chain re-run on the changed bytes.

**(M1.)** The payload's displayed formal adjoint is now parseable and its
correction is real: `V` is defined from the dressed derivative's own
coefficients in the display itself, and the payload records that its
divergence vanishes here. I re-derived the correction independently
(§Research and reasoning, M1): from `sigma^mu = y^mu + eps (theta_0
b)^mu`, `D^G_mu = i theta_0^{mu beta} d_beta + i eps V^(mu)_beta d_beta`
with `V^(mu)_beta = theta_0^{alpha beta} theta_0^{mu nu} d_alpha b_nu`,
and `div V^(mu) = theta_0^{mu nu} theta_0^{alpha beta} d_al d_be b_nu = 0`
for all four `mu` by antisymmetry of `theta_0^{alpha beta}` against the
symmetric Hessian — the payload's own B2 mechanism, in agreement with the
gatekeeper's independent check 4. The identity is now pack-verified (B2b:
all four `mu` give 0; control B2c: a generic coefficient matrix does not
vanish, so the vanishing is the Hessian-symmetry mechanism, not a trivial
contraction). The r1 emphasis that "the density weight `w` is
load-bearing (control D2b)" applies to the **generic** variable-coefficient
class D2 verifies; for the dressed derivative the `div V` term itself
vanishes, and the payload now says exactly that. No new physics, no new
assumption: the definition is r1's C2 coefficient and the vanishing is an
immediate consequence of B2.

**(M2.)** Control B4b can now fail. The rebuilt check pins the claimed
shift formula at a concrete non-degenerate orbit shift: zero for constant
`lam`, and `I*eps*th1*th2*Derivative(f(y1,y2,y3,y4), y1)` — nonzero — for
`lam = y2*y4`, where it also agrees with the symbol-definition shift. The
suite summary is 65 checks / 0 failures with every control firing on a
non-vacuous value (full list in §Verification scripts).

**(M3.)** The stale-passages record is complete: five entries, including
ch06 L165-170 and appH L9959-9962 with verbatim quotes, the truth
statement ("remain true as records of what 325 took as inputs") and the
qualification sense (relaxation 1 removes consumption of the
`S_h`-minimiser property, not the requirement of a Darboux tuple; the
resulting cut does depend on `h`, appH L2312-2317 and L2332). ch06 L169
is flagged for the author and the sibling chain; no ch06 edit is made or
requested here.

**(Unchanged round-1 content.)** The selection-free construction (r1
relaxation 1), the derived centre warrant (r1 relaxation 2: hypotheses
verified + CCR re-run; formula not new, warrant new), the Moyal-remainder
sharpening, and all orbit-covariance laws stand as in proposal-r1 and were
independently re-derived by the gatekeeper in review-r1 (checks 1-8); the
r1-to-r2 capture diff touches only the intended lines (2 new Part A pins,
B2b/B2c added, B4b and D1a lines replaced, D1g/D1h added, summary count).
Every round-1 numeric value reproduces exactly (B5 ratio 3.76, B1b min
0.9952, B6 45 crossings / 0.804, C2 4.24e-12, C2b 5.00e-03, C3 7.20e-13,
D1b 5.66e-16, D1c 3.50, D1d 5.55e-16, D1e 6.97e-01, D2c 2.22e-16 /
9.87e-01, D3 ratio 4.04, C4c coefficient expression).

**Not established.** As in round 1: the state prepared by the background
dynamics (ingredient (iv), appH L3598-3604 "not constructed here") is not
constructed; general non-Darboux / square-integrable backgrounds, orders
beyond the first in the background gradient, and the general
matrix-to-modular map (Missing-step sub-problem 2) are untouched. Neither
sub-problem is part of the statement of `ass:dictionary`, and the two do
not meet the item by themselves (appH L3653-3655). Problem A remains
OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. No label change is proposed.
Milestone assessment: none (below).

**Artifacts (round 2).** One LaTeX paragraph payload ("Orbit covariance
and the dressed centre in the Darboux class.", 3,850 B CRLF, 66 CRLF
lines, 65 content lines) with the full certificate chain re-run (hashes
below). Verification suite: 65 checks, 0 failures, deterministic.

### New certificate-chain hashes (PRE / INS / POST)

```
PRE   chapters/appH-microscopic-proofs.tex (live, pin re-verified this round)
      sha1   c676abd35f9cfce817b9fcf0df7046170e57ef8e
      sha256 efdfe5ba1fb98698c65b4996c0653b25c4dec29988c7b48f6d515c203ffa65d4
      1,816,389 B, 10,915 CRLF
INS   payload
      sha1   85b9bdba71efcaece366d3d12decdb8f6e88d0e0
      sha256 ec421240435d588cbef130b3d77daa7683e40fb56e5ad664ffba7bba000ca930
      3,850 B, CRLF=66
POST  appH-spliced-r2.tex  (= PRE + INS exactly, slice-recomputed)
      sha1   7ce9687920da8d9e2a940f83c8ab94507ddb4cf1
      sha256 360180a3619eddab6dee1975050ac4f6e3e40c57618a69b4b1becf6e6ad99d7f
      1,820,239 B; anchor PRE line 3636 -> POST line 3702;
      payload POST lines 3636-3701
```

(r1's INS/POST — `dfc1acdf...` / `b5caaeb9...`, 3,379 B / 1,819,768 B —
are superseded; the r1 certificate certified bytes that M1 changed.)

## Target and status

- **Problem.** Problem A (infrared dictionary), problem-ledger appendix
  entry at appH L12-19, re-read live this round: L16-17 "Status: OPEN.
  Priority: CRITICAL PATH for the matrix-derived label. Completion:
  PROGRAMME CONDITIONAL."
- **Original target.** ch17 `sec:ch17-done` item 1 (L721-723, re-read
  live): "Problem~A: Assumption~\ref{ass:dictionary} is derived, or the
  chains of the other items are re-derived without invoking it. Renaming
  the same map does not meet this item." The label criterion (L713-718,
  re-read live): the label applies "only if all the critical-path problems
  below are DERIVED", DERIVED meaning "no remaining assumed premise in the
  claimed chain".
- **The pursued clause.** Route (b) Missing-step sub-problem 1 (appH
  L3647-3648): "constructing that algebra on nonconstant backgrounds, with
  its slice, canonical momenta, state and centre" — the Presentation-A
  algebra of `def:rhoD`. Frontier pointer: edge
  `A.route-b.constant-block-restriction-lift`, rank 1 (post335 `next_1`),
  state `attempted-partial` (frontier records are pointers, never
  authority). Round 2 changes no target: it corrects the payload record
  and the verification pack for the same two relaxations.
- **Dependencies.** review-r1 (324) L75: sub-problem 1 is "Upstream of
  **both** branches for the general target: without it there is no
  inclusion to identify. Heaviest construction, but the true gating step
  under the derivation-first directive." Standing caveat appH L3653-3655:
  neither sub-problem is part of the statement of `ass:dictionary` and the
  two do not meet the item by themselves. Serial confluence guard: the cut
  half belongs to item 196 / proposal 282 and the sibling edge
  `A.nonconstant-background-joint-J-calculus-centre-gauge-invariance`; not
  re-attempted here, and the optional ch06 edit stays deferred to that
  sibling (review-r2 (325) L133).
- **Critical-path set re-derived from the manuscript** (ch17 L720-752):
  A, B, C, D1, E, F, G-derived, N; Problems H, I, J remain optional within
  their stated scopes (L705). Matches CLAUDE.md rule 1; no discrepancy
  found on this target.
- **Classification: PROGRAMME-CONDITIONAL.** Round 2 is a correction
  round on a bounded positive construction within the 325 class; it
  derives nothing new beyond the corrected adjoint record (an identity
  consequence of B2) and closes nothing.

## Source reading

**Digest + targeted reads. No literal full scan was performed; protocol
3(a) is UNDISCHARGED** (scan-due ordinal 233). I used the author-directed
substitute: targeted full reads of every passage I rely on, plus tree-wide
contradiction greps. I state explicitly that I did not perform a literal
full scan.

Digest state (head read, not regenerated — `make_digest.py` writes): head
`228d735c492e711abe18f56550495ee58976efa3`, tree-hash `af113266f16893e2`,
chapters-hash `2f41bf2c89ad0d31`, `dirty-chapters: yes` (expected per the
author directive; uncommitted accepted integrations). Per memory,
`DIGEST CURRENT` is no evidence of freshness on this tree, so every pin I
relied on was re-hashed live: `chapters/appH-microscopic-proofs.tex`
sha1 `c676abd3...`, sha256 `efdfe5ba...`, 1,816,389 B, 10,915 CRLF (the
generator's PRE pin, re-verified against the live bytes); `ch06`
sha256 `76319b1d...`; `ch17` sha256 `d21372c7...`. Protocol 3(c): not
triggered — the round-2 payload is one additive paragraph (a correction
within a paragraph that is itself not yet integrated); it changes no
definition, assumption, scope statement or status passage.

Read in full this package: `proposal-r1.md` (all 816 lines); `review-r1.md`
(all 302 lines, including Findings, Scope of what is established,
Recommended disposition and Corrected snippet); `scripts/payload_kit.py`
(all 517 lines: guards, positive controls, splice, cert); appH L10-21
(Problem A ledger label), L2303-2338 (the cut-dependence records L2312-2317
and L2332 relied on by M3/m4), L2505-2522 (the `ad_chi` remainder record at
L2516 relied on by m2), L2985-3014 (constant-block Gauss generator, centre
theorem, flux identification with the "formally, modulo the generators with
psi vanishing on dR" caveat at L3003, "carried along, not fixed" at
L3011), L3552-3639 (the whole 325 payload, the costs sentence at
L3621-3623, the not-constructed list, the status closer, the Missing-step
anchor and both routes), L9950-9969 (the second selection-based record,
M3); ch06 L155-179 (the Weyl-functional-calculus contrast at L159 and the
selection-based record at L165-173); ch17 L705-726 (the criterion and the
item-1 target). Tree-wide greps (substitute protocol): `selection-based`
occurs once (ch06 L169); `under a selection taken as` occurs twice (appH
L9959, ch06 L165); `carried along` occurs twice (appH L3011 — the
constant-block automorphism, a different statement — and L3612); the corpus
uses `relabelled` 6 times and `relabelling` 39 times (participle vs noun;
both legitimate, the cut is the "relabelled cut"); the payload probe "Orbit
covariance and the dressed centre" occurs 0 times in `chapters/` (the
payload is not integrated). Unreadable files: none.

## Research and reasoning

### M1 — the corrected adjoint record (option (a))

**The choice.** The dispatch allows two corrections; I take **option (a)**
(define `V` from the dressed derivative's own coefficients and record
`div V = 0`), which the gatekeeper's Corrected snippet implements. Option
(b) (drop the `-i eps div V` term, state the adjoint as `-D^G` at this
order) is a strictly weaker statement: it loses the general
variable-coefficient adjoint that D2 verifies exactly and that the
flux/centre discussion references. Option (a) keeps both the general form
and the dressed specialisation, with the vanishing recorded — more
informative, no new content. Rejected alternative: (b), for that reason.

**The derivation (re-derived here, independently of the gatekeeper's
check 4, in agreement with it).** With the dressed slice coordinates
`sigma^mu = y^mu + eps (theta_0 b)^mu = y^mu + eps theta_0^{mu nu} b_nu`
(corpus 325 setup, appH L3563-3565):

```
D^G_mu f = i theta_0^{alpha beta} (d_alpha sigma^mu)(d_beta f)
         = i theta_0^{mu beta} d_beta f
           + i eps [theta_0^{alpha beta} theta_0^{mu nu} (d_alpha b_nu)] d_beta f
         = i theta_0^{mu beta} d_beta f + i eps V^(mu)_beta d_beta f,
V^(mu)_beta = theta_0^{alpha beta} theta_0^{mu nu} d_alpha b_nu   (mu free).
```

This is exactly r1's C2 decomposition (the pack verifies it numerically,
residual 4.24e-12, with the wrong contraction pinned by C2b). For a
first-order operator `c^beta d_beta` with smooth coefficients, integration
by parts against the flat density produces the density-weighted divergence
term (D2 verifies the identity exactly for generic `V`):

```
div V^(mu) = d_beta V^(mu)_beta
           = theta_0^{mu nu} theta_0^{alpha beta} d_al d_be b_nu = 0
```

for **all four `mu`**: `theta_0^{alpha beta}` is antisymmetric and
`d_al d_be b_nu` is symmetric in `(al, be)`. Contrast `div(theta_0 b) =
(1/2) theta_0 F != 0` (B3) — the vanishing is specific to the dressed
derivative's own coefficient, which is built from a Hessian. The
formal adjoint of the variable-coefficient class is
`-D^G - i eps div V` (D2, density weight load-bearing for generic `V`,
D2b control); for the dressed derivative the second term vanishes, so at
first order the formal adjoint is `-D^G` — which is what the corrected
payload now states, with the vanishing displayed rather than left implicit.

**In-pack verification (new).** B2b: `div V^(mu) = 0` symbolically for
all four `mu` (capture: `['0', '0', '0', '0']`). B2c/CTRL: with a generic
(non-Hessian) coefficient matrix the contraction
`theta_0^{al be} M_{al be}` does not vanish (capture:
`th1*Mg01 - th1*Mg10 + th2*Mg23 - th2*Mg32`), so B2b's vanishing is the
Hessian-symmetry mechanism and not a vacuous contraction identity. The
gatekeeper's independent check 4 (different index convention) agrees.

**Payload text and the three flagged deviations.** The corrected region
(payload L35-52) follows the gatekeeper's snippet word for word except:
(i) the inline identity `\(\operatorname{div}V=\theta_0^{\mu\nu}
\theta_0^{\alpha\beta}\partial_\alpha\partial_\beta b_\nu=0\)` (95-byte
body) is set as a display `\[ ... \]`, because the snippet's two-line
inline wrap would violate the kit's per-line inline-split guard and the
single-line body would violate `long-inline` (max 90); the mathematical
content is identical. (ii) The region starts "onto the **relabelled**
cut", restoring r1's certified word form and the corpus spelling (appH
L3610-3611 "onto the relabelled cut"); the review snippet's
"relabelling" at that position is a transcription drift (r1 L32, which
the snippet replaces, reads "relabelled"), and adopting it would have
changed certified text without cause. (iii) Punctuation adapts to the
display (terminal comma; "since ... by the antisymmetry" framing kept).
Everything the dispatch requires is preserved: the G3/S2 phrase
"formally and modulo the generators that vanish on the boundary" verbatim
(guard YES), the closer sentence byte-unchanged (guard CLEAN, generator
asserts the exact closer), and "of the dressed commutator" present
(payload L55, machine-checked). The new guard G4 pins the two M1 snippets
(definition of `V`; the `div V = 0` identity) verbatim with perturbation
controls, so a later edit cannot silently drop the correction.

**What does NOT change.** The centre derivation (r1 relaxation 2) does not
depend on the adjoint display; review-r1 M1 itself records "the centre
derivation (the headline of relaxation 2) does not depend on it". The
flux sentence keeps the corpus caveat and the "as at the constant block"
comparison. No new physics, no new assumption.

### M2 — the rebuilt control

The round-1 B4b differentiated a bare `Symbol` (identically zero w.r.t.
the coordinates), so the compared expressions were the same object by
construction and the check could never fail. The rebuilt control tests the
**claimed formula** rather than re-deriving it:

- (i) constant `lam`: the formula's second-derivative factor vanishes, so
  the formula evaluates to 0 (capture: `const -> 0`). This part is simple
  by design — it pins that the shift is second order in `lam`, so a
  formula carrying first derivatives of `lam` would fail.
- (ii) `lam = y2*y4`: `d_1 d_3 lam = 1`, and at `mu = 2` the factor
  `theta_0^{2c}` selects `c = 3`, so the formula evaluates to the nonzero
  operator `I*eps*th1*th2*Derivative(f(y1,y2,y3,y4), y1)` (hand-computed
  independently: the single surviving term is `(a,c)=(1,3)`,
  `-i eps T[1,0] T[2,3] d_0 f = -i eps (-th1)(th2) d_0 f`), **and** it
  agrees with `D^{G+lam}_mu - D^G_mu` computed directly from the symbol
  definitions (capture: `agree True`). A structurally wrong formula —
  wrong contraction, missing `d_b f`, symmetrised Hessian slot — fails
  (ii) on either the agreement or the non-vanishing.

The count discipline: B4b is rebuilt **in place** (still one check), so
the r1 overlap contributes 59 checks; the r2 suite adds 2 Part A pins
(M3 records), B2b/B2c (M1 identity + control) and D1g/D1h (m1 projection
case): **65 checks, 0 failures**. The alternative the review allowed
(withdraw B4b and restate 58 effective checks) was not needed because the
rebuild is cheap and keeps the control name the proposal already cites.

### M3 — the two selection-based records

Both passages were read live this round and are now pinned verbatim in the
verify Part A (each found exactly once). The stale-passages note (below)
records them with the truth statement and qualification sense the review
requires; the substance is in §Proposed changes, items 4-5. The key
points, with the corpus records that fix them:

- Both records remain **true as written**: appH L3559 still says the
  selection is "taken as ... inputs" for the 325 construction, and the
  records describe 325, which does take the selection as an input.
- Relaxation 1 qualifies **which property of the selection the
  construction consumes**: well-definedness of the five ingredients uses
  the Darboux / commuting-tuple property ("the one commuting tuple `J^Y`",
  appH L3573-3576), not the `S_h`-minimiser property (gatekeeper m3
  re-check, which passed, item-by-item over appH L3568-3615).
- A Darboux tuple **is still required**, and the resulting cut **does
  depend on `h`**: appH L2312-2317 records that for general `A` the cuts
  of `Y_h` and `Y_{h'}` differ by more than a relabelling unless
  `(P_K-P_{K'})A = 0`, and L2332 records that "`h`, up to a positive
  factor, is a datum of the Darboux-tuple cut and of its region algebras,
  not a choice that leaves them unchanged". So neither record implies the
  construction is selection-independent in its outputs — which is exactly
  what the round-2 payload now says explicitly (m4 qualifier, L7-8).
- ch06 L169's unqualified "selection-based" stands in explicit contrast to
  the Weyl-functional-calculus cut at ch06 L159 ("needs no selected tuple
  and no form on the indices"); that contrast is what relaxation 1 weakens
  (the 326 construction is well defined at any Darboux tuple on the
  orbit). **Flagged for the author and for the sibling chain.** No ch06
  edit is made or requested: the optional ch06 edit is deferred to the
  sibling chain per review-r2 (325) L133.

### m1, m2, m3, m4 — minors

m1: D1a relabelled; D1g/D1h added (projection case `range(D) not subset
V`, `H = R^9`, `dim V = 5`, `rank D = 3`: centre `= P_V(range D)`
exactly, `dim centre = rank D = 3`, controls fire at 3.96 and 1.00). The
construction of the checks follows the standard CCR computation: commutant
fields `K = V cap W^perp` with `W = P_V(range D)`; central momenta
`V cap K^perp = W` (finite dimension, so the closure is trivial); the
controls take a `W` direction as a field (fails to commute with `E(D lam)`,
pairing 3.96) and a `K` direction as a momentum (not orthogonal to the
commutant fields, pairing 1.00). This discharges the pack's only gap
(review-r1 m1) inside the pack. m2: the stale-passages note no longer
attributes the Moyal refinement to appH L3621's remainder — that remainder
is the **Jordan** difference `J^X_mu - J'_mu = -1/8 theta_0^{alpha
beta}theta_0^{gamma delta}(partial_alpha partial_gamma sigma^mu)
partial_beta partial_delta` (appH L3566-3567; exact formula appH L2285),
**even in `theta_0`, of order `theta_0^2`**; the refinement is about the
**commutator** `ad^X` side (325 ingredient (v)'s warrant) and re-derives
the corpus record at appH L2516. The payload's qualifier "of the dressed
commutator" is present and load-bearing (guard-checked presence, L55). m3
and m4: payload wording, quoted in the changelog table and in the payload
block below.

### Comparison with the original target

Unchanged from round 1: within the stated class and at first order, slice
— constructed (325) and orbit-covariant (326); canonical momenta —
constructed (325) with the CCR data verified against the centre theorem's
hypotheses and now the projection case exercised in-pack (D1g); state —
restriction constructed (325), the identification with the dynamically
prepared state still NOT constructed; centre — formula carried along (325),
derived at first order (326) with the flux identification derived modulo
the corpus caveat and the adjoint record now correct for the dressed
derivative. The class remains bounded; the item is not met (appH
L3653-3655); Problem A remains OPEN / PROGRAMME CONDITIONAL.

## Claim classification

| # | claim | classification | r2 status |
|---|---|---|---|
| 1 | the five ingredients' texts are b-parametrised and invoke no selection (E1-E5 audit; gatekeeper item-by-item re-read) | established (corpus-text audit + reading check) | unchanged |
| 2 | orbit shift `b -> b - dlam`; `div(theta_0 dlam) = 0`; `div(theta_0 b) = (1/2) theta_0 F` | established identities (B2/B3 symbolic; B3b pins the factor) | unchanged |
| 3 | slice height shift law `-eps(theta_0 b)_2 + eps(theta_0 dlam)_2 + O(eps^2)` | established-within-class (B5 numerical; O(eps^2) remainder bounded only by the ratio test) | unchanged |
| 4 | IFT correction `= eps th1 d_1 d_2 lam`, O(eps), generically nonzero; full contraction vanishes | established identity (B1a symbolic; gatekeeper check 1) | unchanged |
| 5 | IFT nondegeneracy stays nonzero for eps small | established-within-class (B1b on the test profile; continuity argument) | unchanged |
| 6 | cut symmetric difference inside the pointwise layer `eps||theta_0 dlam(y)||_2` | established (elementary geometry; B6, 300k samples) | unchanged |
| 7 | cut transport formula applies verbatim to `-theta_0 dlam` | established-within-class (corpus formula; D3 numerical) | unchanged |
| 8 | dressed-derivative orbit shift `= -i eps theta_0 theta_0 (dd lam) d`; formula has teeth (zero for constant lam, nonzero and definition-matched for `dd lam != 0`) | established identity (B4 symbolic; **B4b rebuilt, M2**) | strengthened |
| 9 | selection buys canonicity (first-order `Y-X` depends on `A` only through `F`), not constructibility | corpus record (appH L2278, L2266, L2300); "and not constructibility" — established structural reading from items 1-8 | unchanged |
| 10 | lifted one-particle data satisfy the constant-block centre theorem's hypotheses at first order | conditional (closedness via density bounds for smooth b, eps small — needs the bounded-`R` uniformity input, gatekeeper m7; Weyl-isometry transport = corpus record appH L3589-3591; operator structure = C2/C3) | unchanged |
| 11 | centre = momenta in closure of projection of range of dressed gauge derivative onto relabelled cut | conditional, DERIVED-within-class (item 10 + CCR re-run; **D1g/D1h now exercise the projection case in-pack**: centre `= P_V(range D)` exactly, controls fire) | strengthened |
| 12 | formal adjoint `-D^G - i eps (div V) w` for the **generic** variable-coefficient class; density weight load-bearing (D2 symbolic, D2b control, D2c quadrature) | established identity at first order | unchanged |
| 12b | **for the dressed derivative's own `V^(mu)_beta = theta_0^{alpha beta} theta_0^{mu nu} d_alpha b_nu`: `div V^(mu) = 0` for all four `mu`, so the dressed adjoint is `-D^G` at this order; the payload's `-i eps div V` term is the general form with the vanishing recorded** | established identity (B2b symbolic all four mu; control B2c; gatekeeper check 4 independent) | **new (M1)** |
| 13 | boundary term = dressed normal electric flux; identification formal modulo boundary generators | conditional/formal (first-order integration by parts; corpus caveat preserved verbatim, G3/S2) | unchanged |
| 14 | confluence distinction (lifted Gauss-law centre is not the bare connection-sector electric centre) | established (definitional; fence appH L3612-3615 respected) | unchanged |
| 15 | Moyal commutator odd in theta (universal even-order cancellation) | established identity (C4b; gatekeeper check 5) | unchanged |
| 16 | remainder of the **dressed commutator**: no theta^1, no theta^2, first term theta^3 linear in dressing; degree-2 exactness | established (C4a-e, C1 for the tested classes; nonvanishing at theta^3 shown for the rich profile, not claimed for every dressed symbol) | unchanged; attribution corrected per m2 (it refines 325 ingredient (v)'s warrant, re-derives appH L2516; appH L3621's remainder is the Jordan difference, a different object) |
| 17 | payload certificate chain (guards, controls, splice accounting, compile cert) | established (mechanical; reproduction pack below; re-run on the r2 bytes) | re-run |
| 18 | "the tuple may be any Darboux tuple on the gauge orbit" = **well-definedness at every orbit point of the regime, not output-independence (the resulting cut depends on the representative, appH L2312-2317, L2332)** | conditional (items 1-8; the payload now carries the qualifier, m4) | qualified |
| 19 | state prepared by dynamics; general non-Darboux class; higher orders; sub-problem 2 | unresolved (not addressed) | unchanged |
| 20 | the two selection-based records (ch06 L165-170, appH L9959-9962) remain true as records of 325's inputs; relaxation 1 qualifies the consumed property, not the records | established (corpus-text audit; pins in Part A) | **new (M3)** |

## Proposed changes

**Default: the single payload block below, spliced before the Missing-step
paragraph of `chapters/appH-microscopic-proofs.tex`.** No other file
changes; no bib changes (the payload cites nothing external; its only
`\ref` is `ass:dictionary`, which exists — kit label guard CLEAN, cert
undefined-references 0). I make no manuscript edit; the integrator owns
the build. This supersedes the round-1 payload block entirely (the
certificate certifies the r2 bytes; r1's INS/POST are superseded).

### Payload (fenced `latex` block; verbatim source of `payload_src_326_r2.tex`, 3,783 B LF, sha256 `44e54bfd...`)

```latex
\paragraph{Orbit covariance and the dressed centre in the Darboux class.}
The construction above is a function of the first-order profile
\(b=A-\partial G\) and the Darboux data, with no selection input:
none of the five ingredients invokes the selection, and the tuple
may be any Darboux tuple on the gauge orbit of the constant block,
with \(G\) arbitrary rather than the \(S_h\)-minimiser. The
construction is then well defined at every orbit point of the regime;
the resulting cut depends on the representative.
Under the orbit shift \(G\mapsto G+\lambda\) the profile moves by
\(b\mapsto b-\partial\lambda\). The slice moves to the graph of height
\(-\epsilon(\theta_0 b)_2+\epsilon(\theta_0\partial\lambda)_2+O(\epsilon^2)\):
the implicit-function nondegeneracy \(1+\epsilon\,\partial_2(\theta_0 b)_2\)
changes by \(O(\epsilon)\) and stays nonzero for \(\epsilon\) small, so the
slice ingredient applies at every orbit point in the regime. The cut
transport formula applies verbatim to the orbit-shift profile
\(-\theta_0\partial\lambda\), the symmetric difference of the two cuts
lying inside the layer \(\epsilon\lVert\theta_0\partial\lambda\rVert\),
and the Jacobian density of the relabelling at first order is
orbit-invariant, \(\operatorname{div}(\theta_0\partial\lambda)=0\) by
antisymmetry of \(\theta_0\) against the Hessian of \(\lambda\), and
canonical:
\[\operatorname{div}(\theta_0 b)=\tfrac12\,\theta_0 F,\qquad F=dA,\]
so the first-order Jacobian of the relabelling is determined by the
background curvature alone. The selection inputs therefore buy
canonicity --- to first order the selected tuple depends on \(A\) only
through the curvature \(F\) --- and not constructibility.
The structural centre need not be carried along from the constant
block: the one-particle data of the lifted algebra (graph restriction
with the induced density, the symplectic form transported by the Weyl
isometry) satisfy the hypotheses of the constant-block centre theorem
at first order, and the CCR linear algebra re-run on them gives the
centre as the momenta smeared in the closure of the projection of the
range of the dressed gauge derivative
\(\mathrm i\theta_0^{\alpha\beta}\partial_\alpha\sigma^\mu\partial_\beta\)
onto the relabelling cut. The integration by parts of the dressed
derivative against the flat density produces, at first order, the
formal adjoint
\[
  -\mathrm i\,\theta_0^{\alpha\beta}\,\partial_\alpha\sigma^\mu\,
  \partial_\beta-\mathrm i\epsilon\,\operatorname{div}V,
\qquad
  V_\beta=\theta_0^{\alpha\beta}\theta_0^{\mu\nu}\partial_\alpha b_\nu ,
\]
whose second term vanishes here, since
\[
  \operatorname{div}V=\theta_0^{\mu\nu}\theta_0^{\alpha\beta}\,
  \partial_\alpha\partial_\beta b_\nu=0,
\]
by the antisymmetry of \(\theta_0\) against the Hessian of \(b\); the
boundary term is then the dressed normal electric flux, the
identification holding, as at the constant block, formally and modulo
the generators that vanish on the boundary.
This is the Gauss-law centre of the lifted algebra; it is not the
electric centre of the connection sector on the bare noncommuting
matrices. The Moyal remainder of the dressed commutator is dropped at
this order: it has no term of order \(\theta_0^1\) or \(\theta_0^2\),
the cancellation of the second being universal, and its first term,
linear in the dressing, is of order \(\theta_0^3\). These refinements
are at first order in the background gradient for smooth \(b\) in the
Darboux class; they do not construct the state prepared by the
background dynamics, the bare electric centre, general non-Darboux
backgrounds or orders beyond the first, and they do not derive
Assumption~\ref{ass:dictionary} or close anything in Problem~A.
Problem~A remains OPEN;
its completion remains PROGRAMME CONDITIONAL.
```

### Anchor, boundary, and what is kept

- **Anchor (occurs exactly once in PRE, G1-confirmed, re-verified this
  round):** the two lines `\paragraph{Missing step.}` +
  `Either route of the Problem~A item of Section~\ref{sec:ch17-done}:` at
  PRE L3636-3637. The one-line stem occurs 9 times in PRE, so the
  two-line anchor is required; the G1 control proves a stem-only splice
  raises.
- **Position:** the payload is inserted immediately BEFORE the anchor,
  after the 325 paragraph's closer (appH L3633-3634, blank line L3635).
  Payload occupies POST lines 3636-3701 (66 CRLF lines); the anchor moves
  PRE L3636 -> POST L3702.
- **Kept verbatim:** the entire 325 payload (L3557-3635), the entire
  Missing-step paragraph and everything after it, and every other file. No
  existing equation is removed or replaced; guards G3 (S1/S2/S3) and the
  new G4 (S4/S5) enforce verbatim containment of the load-bearing
  snippets, each with a perturbation control that must not be found.
- **Closer:** one scoped status sentence per contiguous block, restating
  the existing status unchanged (same closer text as r1 and 325; the
  generator asserts the exact closer bytes).
- **Boundary sentence quoted for confirmation:** the payload's final
  sentence is `Problem~A remains OPEN;\r\nits completion remains PROGRAMME
  CONDITIONAL.\r\n\r\n` (kit `closer`/`closer-count` guards, both CLEAN
  with controls fired).

### Certificate chain (paste-ready lines from the round-2 captures)

```
PRE   sha1 c676abd35f9cfce817b9fcf0df7046170e57ef8e  1816389 B
      (sha256 efdfe5ba1fb98698c65b4996c0653b25c4dec29988c7b48f6d515c203ffa65d4;
       10,915 CRLF; pin re-verified against the live tree this round)
INS   sha1 85b9bdba71efcaece366d3d12decdb8f6e88d0e0  3850 B  CRLF=66
      (sha256 ec421240435d588cbef130b3d77daa7683e40fb56e5ad664ffba7bba000ca930)
POST  sha1 7ce9687920da8d9e2a940f83c8ab94507ddb4cf1  1820239 B
      (sha256 360180a3619eddab6dee1975050ac4f6e3e40c57618a69b4b1becf6e6ad99d7f)
      = PRE + INS exactly (slice-recomputed); anchor PRE line 3636 -> POST
      line 3702; payload POST lines 3636-3701
payload guards: CLEAN   (22 CTRL-FIRED positive controls, output_payload_r2.txt)
G1 one-line stem occurs 9 times; two-line anchor occurs 1 times
G1/CTRL non-unique anchor splice raised: anchor occurs 9 times (must be exactly once)
G2 escape survival src->payload diff: {}   G2/CTRL CR-eating corruption detected: YES
G3 S1/S2/S3 verbatim: YES; all three perturbation controls: found NO (fired)
G4 S4/S5 verbatim: YES; both perturbation controls: found NO (fired)   [new in r2]
CERT PASS: rc=[0,0,0,0]; undefined citations 0, references 0, multiply defined 0,
      "There were undefined" 0; bibtex Warning-- 0;
      Overfull hbox total 1, >2.0pt 0, max 0.245pt (baseline unchanged;
      the two new displays add no box);
      714 pages, 4,958,277 bytes;
      probe 'Orbit covariance and the dressed centre in the Darboux class': 1;
      git diff --check rc=0, 0 lines; trailing-space control rc=2 FIRED;
      scratch trees removed: True
```

### Stale passages elsewhere (notes only; NO replacement proposed)

1. **appH L3621-3623**: "The costs are the selection inputs, the Moyal
   remainder of second order in derivatives, and the agreement with the
   Weyl functional calculus only to leading order in derivatives." —
   remains true as 325's cost accounting. **Corrected attribution (m2):**
   the "Moyal remainder of second order in derivatives" here is the
   **Jordan** difference `J^X_mu - J'_mu` (appH L3566-3567; exact formula
   appH L2285), which is even in `theta_0` and of order `theta_0^2` — it
   is a different object from the dressed **commutator** remainder. The
   new paragraph's refinement (remainder of the dressed commutator starts
   at `theta_0^3`, universal `theta_0^2` cancellation) refines the warrant
   of 325 ingredient (v) — the commutator / `ad^X` side — and is
   consistent with, and a re-derivation of, the corpus record at appH
   L2516 ("it is the sum of the odd terms of order at least three of the
   Moyal expansion of `i ad_chi`"). It does not correct appH L3621, and
   the payload's qualifier "of the dressed commutator" is load-bearing
   (appH L2285/L3567 would contradict it without the qualifier).
2. **appH L3558-3560**: "with the positive-definite form `h` and its
   selection taken as inputs" — remains true as a statement of what 325
   took as inputs; the new paragraph refines the structural role of the
   selection (canonicity, not constructibility) without falsifying the
   input record. Same treatment.
3. **appH L3612** "and is carried along as at the constant block" —
   remains true as a record of 325's warrant; the new paragraph's "need
   not be carried along" is a modal refinement (a derivation exists that
   makes transport unnecessary), not a correction. Gatekeeper m5 judged
   the two compatible; its Required action (orchestrator/integrator) is
   noted here for the record: the ingredient-(v) warrant upgrade
   (transported -> derived-within-class, conditional, with the class
   limits) should be recorded in `reports/ledger.md` at integration so the
   upgrade is traceable and the 325 classification is not silently
   overwritten. I cannot write the ledger (proposal-only rule).
4. **ch06 L165-170** (added per M3), verbatim: "Section~\ref{sec:status-A}
   records, under a selection taken as an input and for coordinate matrices
   within Hilbert--Schmidt distance of a Darboux tuple (a tuple with
   constant nondegenerate commutators in an irreducible regular Weyl
   representation), a different, selection-based first-order construction
   of a commuting dressing of the \(J_\mu\) and of its joint spectral
   projections, not of the algebra." — **remains true as a record of what
   325 took as inputs** (appH L3559 is unchanged and still says so). The
   precise sense in which relaxation 1 qualifies it: the five ingredients
   do **not consume the `S_h`-minimiser property** — well-definedness uses
   the Darboux / commuting-tuple property (appH L3573-3576, "the one
   commuting tuple `J^Y`") — but **a Darboux tuple is still required**,
   and the resulting cut **does depend on `h`**: appH L2312-2317 records
   that for general `A` the cuts of `Y_h` and `Y_{h'}` differ by more than
   a relabelling unless `(P_K-P_{K'})A = 0`, and L2332 records that "`h`,
   up to a positive factor, is a datum of the Darboux-tuple cut and of its
   region algebras, not a choice that leaves them unchanged". So
   "selection-based" remains a defensible description of the 325 paragraph
   (which does take the selection as an input); what changes is which
   property of the selection the construction consumes, and the new
   paragraph says the construction is well defined at any Darboux tuple on
   the orbit — with the output cut still representative-dependent (the
   r2 payload now states this explicitly, m4). The unqualified
   "selection-based" at ch06 L169 contrasts with the Weyl
   functional-calculus cut at ch06 L159 ("needs no selected tuple and no
   form on the indices"); that contrast is what relaxation 1 weakens.
   **Flagged for the author and for the sibling chain.** No ch06 edit is
   made or requested here: the optional ch06 edit is deferred to the
   sibling chain per review-r2 (325) L133. Pinned in verify Part A
   ("selection-based first-order construction", found 1).
5. **appH L9959-9962** (added per M3), verbatim: "...and
   Section~\ref{sec:status-A} records, under a selection taken as an input
   and for coordinate matrices within Hilbert--Schmidt distance of a
   Darboux tuple, a first-order construction of a commuting dressing of
   the Jordan operators and of its joint projections, not of the algebra)"
   — **remains true as a record of what 325 took as inputs**; same
   qualification sense as item 4 (no consumption of the minimiser
   property; Darboux tuple still required; cut depends on `h`, appH
   L2312-2317, L2332). Pinned in verify Part A ("a first-order
   construction of a commuting dressing of the Jordan", found 1).

No manuscript edit is proposed for any item above; the payload is purely
additive and the notes exist to prevent an unexplained tension between
these records and the new paragraph after integration.

## Verification scripts

All scripts and captures live in `proposals/326-a-darboux-lift-relaxation/`.
Run from the repository root with `python -I -B` (isolated; numpy 2.x and
scipy required — D3 carries the `np.trapezoid`/`np.trapz` fallback).

### 1. Verification suite (65 checks)

```
python -I -B proposals/326-a-darboux-lift-relaxation/verify_326_r2.py
```

Capture: `output_verify_326_r2.txt` (sha256
`c104357ad8903f2620b84b4a777e68c539de4dbd673d2ed400d62110639badb8`,
7,368 B). Script sha256 `9bfbf7ab3ea5871e33484987fdbc494621de75a8e7d26f8d229da86461fc80ac`
(41,083 B). Expected final line: `--- summary: 65 checks, 0 failures ---`
(65 PASS lines, 0 FAIL). Determinism: re-run this round produced a
byte-identical capture. Structure: Part A corpus pins (3 file hashes; 19
verbatim passages including the 2 new M3 pins; two-line anchor once +
9-stem CTRL); Part B orbit-covariance identities (incl. B2b/B2c); Part C
Moyal machinery; Part D centre/adjoint/transport (incl. D1g/D1h); Part E
selection audit (E1-E5).

**Invariant outputs the gatekeeper must see (exact strings from the
capture; r1 values reproduce unchanged):**

```
A/verbatim appH: b'a first-order construction of a commuting dres'  PASS  found 1
A/verbatim ch06: b'selection-based first-order construction'        PASS  found 1
B1a ... PASS  -> eps*th1*Derivative(lam(y1, y2, y3, y4), y1, y2)
B2  ... PASS  -> 0
B2b ... PASS  -> ['0', '0', '0', '0']
B2c/CTRL ... PASS  -> th1*Mg01(y1, y2, y3, y4) - th1*Mg10(y1, y2, y3, y4)
             + th2*Mg23(y1, y2, y3, y4) - th2*Mg32(y1, y2, y3, y4)
B3  ... PASS  -> 0
B3b/CTRL ... PASS  -> -th1*Derivative(A0(...), y2) + th1*Derivative(A1(...), y1)
             - th2*Derivative(A2(...), y4) + th2*Derivative(A3(...), y3)
B4  ... PASS  -> 0
B4b/CTRL ... PASS  const -> 0; dd-lam formula I*eps*th1*th2*Derivative(f(y1, y2,
             y3, y4), y1); agree True
B5 residual ... PASS  max res 0.00e+00 / 0.00e+00
B5 height shift ... PASS  dev 1.53e-05 / 4.07e-06, ratio 3.76
B1b/OPEN ... PASS  min 0.9952
B6 ... PASS  45 crossings of 300000, max d/layer-width 0.804
C1 ... PASS  residual 0
C1b/CTRL ... PASS  residual -3*I*th**3/2
C2 ... PASS  |D_full-(const+corr)| 4.24e-12
C2b/CTRL ... PASS  |corr-wrong| 5.00e-03
C3 ... PASS  |D_full0-D_const| 7.20e-13
C4a ... PASS  th^1 coeff 0
C4b/CTRL ... PASS  th^2 coeff 0
C4c ... PASS  th^3 coeff / epsn I*(0.03125*sin(0.7*x1)*sin(0.5*x2)
             + 0.1295*cos(0.7*x1)*cos(0.5*x2))
C4d ... PASS  residual 0
C4e/CTRL ... PASS  residual 0
D1a ... PASS  rank 2, comp dim 5        (label: commutant nontrivial)
D1b ... PASS  max 5.66e-16
D1c/CTRL ... PASS  max 3.50e+00
D1d ... PASS  max 5.55e-16
D1e/CTRL ... PASS  max 6.97e-01
D1f ... PASS  dim 2
D1g ... PASS  out 3.79e+00, w-res 8.08e-16, commutant pairing 1.22e-16
D1h/CTRL ... PASS  field pairing 3.96e+00, momentum pairing 1.00e+00
D2 ... PASS  -> 0
D2b/CTRL ... PASS  residual I*eps*(Derivative(V1(y1, y2), y1)
             + Derivative(V2(y1, y2), y2))*psi(y1, y2)*w(y1, y2)
D2c ... PASS  |lhs-rhs| 2.22e-16, |lhs| 9.87e-01
D3 ... PASS  dev 4.11e-06 / 1.02e-06, ratio 4.04
E1..E5 ... PASS  found 1  (each)
--- summary: 65 checks, 0 failures ---
```

Count mapping (r1 59 -> r2 65): B4b rebuilt in place (0), D1a relabelled
(0), +2 Part A pins (M3 records), +B2b +B2c (M1 identity and control),
+D1g +D1h (m1 projection case and control). Every control fires with a
non-vacuous value: A/CTRL (9), B2c (nonzero contraction), B3b (nonzero),
B4b (nonzero formula + agreement), B1b (min 0.9952 > 0.9), C1b
(`-3I th^3/2`), C2b (5.00e-03), C4e (0 with teeth: the dressed profile
C4c is nonzero), D1c (3.50), D1e (6.97e-01), D1h (3.96 / 1.00), D2b
(nonzero residual). Parameter-coverage note: as in r1 — numerical laws
checked at two eps values with deviation-ratio tests (B5 3.76, D3 4.04,
both in (2,8)), the layer containment at 300,000 samples with a strict
pointwise bound, symbolic identities exactly; the off-default-value guards
(B1b/D3 monotonicity asserts) fail closed if eps is raised so that
`1 - eps|zeta'| <= 0`.

### 2. Payload generator (guards G1/G2/G3 + new G4 + splice accounting)

```
python -I -B proposals/326-a-darboux-lift-relaxation/make_payload_326_r2.py
```

Script sha256 `fdc3d4dc8c4945de8b12bb295d70221aa74bacfcc63dfdbbacd982fdcd14b5e8`
(8,016 B). Payload source `payload_src_326_r2.tex` sha256
`44e54bfdf1a53fe8bd6d1c36659bfea98cd4f29413aa31cb0c9049282fbe3bd0`
(3,783 B LF; the kit normalises to CRLF: INS 3,850 B, 66 CRLF). Capture:
`output_payload_r2.txt` (sha256
`3da3222d65959cc23d812aad79f2f6bc68107322e76f5c799d24898a10ade4ff`,
2,090 B). The generator pins PRE by sha1 + sha256 + length and fails
closed on mismatch (the pin was re-verified against the live tree this
round); it recomputes POST independently by slicing. Expected lines: the
Certificate chain block above (guards CLEAN; 22 CTRL-FIRED; G1/G2/G3 with
controls; G4 new; PRE/INS/POST hashes; anchor 3636 -> 3702). It writes
`appH-spliced-r2.tex` (POST file, sha256
`360180a3619eddab6dee1975050ac4f6e3e40c57618a69b4b1becf6e6ad99d7f`,
1,820,239 B) and `output_payload_r2.txt`.

### 3. Out-of-repo compile certificate

```
python -I -B scripts/payload_kit.py cert "C:/Users/redgi/AppData/Local/Temp/pk-cert-326r2b" "chapters/appH-microscopic-proofs.tex=proposals/326-a-darboux-lift-relaxation/appH-spliced-r2.tex" --probe "Orbit covariance and the dressed centre in the Darboux class"
```

(The temp directory is outside the repository and is removed by the kit —
`scratch trees removed: True`. Any fresh directory name works.) Capture:
`output_cert_r2.txt` (sha256
`f5543dbc12427db627938018e0cea3e37f5fb5dd7cf3be1bed77103b7bb7e6b2`,
727 B). Expected: the CERT PASS block above. Right-margin scan: Overfull
hbox total 1, above 2pt 0, max 0.245pt — identical to the r1/325
baseline, so the payload's two new displays add no breach (the payload
adds no box above the 2pt threshold; the single baseline box is
pre-existing).

### Reproduction pack (mechanical, for the gatekeeper)

1. `python -I -B proposals/326-a-darboux-lift-relaxation/verify_326_r2.py`
   — expected: 65 PASS lines, 0 FAIL, final line
   `--- summary: 65 checks, 0 failures ---`; the capture is
   byte-identical to `output_verify_326_r2.txt` (sha256 `c104357a...`).
2. `python -I -B proposals/326-a-darboux-lift-relaxation/make_payload_326_r2.py`
   — expected: `payload guards: CLEAN`; exactly 22 `CTRL-FIRED` lines;
   `G2 ... diff: {}` + `G2/CTRL ... YES`; `G1 ... stem occurs 9 times;
   two-line anchor occurs 1 times` + control raised; G3 S1/S2/S3 `YES`
   with all three perturbation controls `NO`; G4 S4/S5 `YES` with both
   perturbation controls `NO`; PRE/INS/POST hashes as in the chain block
   above; if the live appH has moved (another chain integrated), it fails
   closed with a pin mismatch — re-pin before use.
3. `python -I -B scripts/payload_kit.py cert <fresh-dir-outside-repo>
   "chapters/appH-microscopic-proofs.tex=proposals/326-a-darboux-lift-relaxation/appH-spliced-r2.tex"
   --probe "Orbit covariance and the dressed centre in the Darboux class"`
   — expected: `CERT PASS`, rc `[0, 0, 0, 0]`, 0/0/0 undefined/
   multiply-defined, Overfull total 1 / >2pt 0 / max 0.245pt, 714 pages,
   probe 1, `git diff --check rc=0`, trailing-space control FIRED.
4. Hygiene invariants of `payload_src_326_r2.tex`: 3,783 B, LF, no BOM,
   ASCII-only, no trailing whitespace, longest line 78 (unchanged from
   r1), per-line `\(`/`\)` balanced, displays balanced 3/3, 0 `\label`,
   0 `\cite`, one `\ref{ass:dictionary}`.

## Decisions Taken

Round-2 decisions (round-1 Decisions Taken 1-14 remain in force except
where noted):

1. **M1 option (a) over option (b).** The dispatch allows both; (a)
   keeps the general variable-coefficient adjoint (D2's exact identity)
   and records the dressed specialisation, while (b) states only the
   weaker "adjoint is `-D^G` at this order". (a) is strictly more
   informative and is what the gatekeeper's corrected snippet implements.
   Rejected: (b) — a strictly weaker claim with no advantage once (a) is
   verified in-pack (B2b/B2c).
2. **The inline `div V` identity is set as a display, deviating from the
   snippet's wrap.** The snippet's two-line inline `\(...\)` would violate
   the kit's per-line inline-split guard, and a one-line version exceeds
   `max_inline` (95-byte body > 90). The mathematical content is
   identical; the display also renders the identity more prominently.
   Rejected: setting `allow_inline_split=True` — that would weaken a
   guard for the whole payload to accommodate one sentence.
3. **The word form "relabelled" is restored at the region start.** My
   first r2 draft copied the review snippet's "relabelling"; r1's
   certified payload line 32 and the corpus (appH L3610-3611 "onto the
   relabelled cut"; 6 participle vs 39 noun occurrences tree-wide) both
   have "relabelled". The review snippet's form is a transcription drift
   at a position the snippet inherits from r1, not an intended change.
   Caught by the r1-to-r2 payload diff; the full chain was re-run.
   Rejected: adopting the snippet's form — it would change certified text
   against the corpus spelling for no reason.
4. **m3 and m4 applied.** Both are wording tightenings the review
   supplied verbatim; since M1 already forces the certificate chain to
   re-run, the marginal cost is zero. m3 uses the review's suggested
   phrase; m4 adds the sentence "The construction is then well defined at
   every orbit point of the regime; the resulting cut depends on the
   representative." Rejected: deferring them — they would leave a known
   ambiguity (m4) and a loose dependency list (m3) in the integrated text.
5. **New pack checks B2b/B2c and D1g/D1h added (verification
   strengthening, no new mathematics).** B2b/B2c put the M1 identity
   inside the pack instead of relying on the gatekeeper's scratch script;
   D1g/D1h exercise the projection case (range(D) not subset V) that r1's
   D1 does not, discharging review-r1 m1's pack gap in-pack (the
   gatekeeper's independent check 7 verified the same computation). Both
   are finite-dimensional/symbolic checks of standard CCR linear algebra
   with fired controls. Rejected: leaving the pack dependent on
   `scratch/gk326/` scripts that the gatekeeper would have to re-create.
6. **D1a label corrected** to "rank D = 2 < dim V = 7 (commutant
   nontrivial)" per the gatekeeper's m1 recommendation (in the r1 model
   `range(D) subset V`, so the projection there is the identity and the
   closure trivial). Values unchanged (rank 2, comp dim 5).
7. **B4b rebuilt in place rather than withdrawn.** The review allowed
   either; the rebuild keeps the control name the proposal cites and the
   suite count moves honestly to 65 with the additions itemised (2 pins +
   B2b/B2c + D1g/D1h). Rejected: withdrawing to "58 effective checks" —
   unnecessary given the cheap rebuild, and the count mapping would be
   harder to audit.
8. **Payload source trailing-LF normalised** to the r1 convention (no
   payload-byte effect: `to_crlf_payload` output is identical either way;
   only the source-file hash convention changes). Recorded so the
   src-file hash difference vs my first draft is not misread.
9. **M3 handled as proposal-record only.** No ch06 edit (deferred to the
   sibling per review-r2 (325) L133); no payload change required by M3;
   both records pinned in Part A so the integration note can cite the
   pins. The ch06 L169 flag goes to the author and the sibling chain via
   this proposal's stale-passages note (item 4) and the Special
   instructions.
10. **The G4 guard is additive.** The dispatch's expected generator
    output ("exactly 22 CTRL-FIRED", G1/G2/G3 lines) is preserved
    unchanged; G4 adds two snippet pins with two perturbation controls
    for the new M1 text so a later edit cannot silently drop the
    correction. The kit's 22 controls are untouched.

## Milestone assessment

**Milestone: none.** Checked against MILESTONE.md triggers 1-5, with the
round-1 assessment unchanged and no new trigger:

1. No critical-path step is derived. Sub-problem 1's original target is
   still not derived (state identification not constructed; class
   bounded; first order only). Round 2 corrects a payload record and
   rebuilds/extends the verification pack; the only new mathematics is
   the `div V^(mu) = 0` identity, an immediate consequence of the
   payload's own B2 antisymmetry mechanism, already verified by the
   gatekeeper.
2. No new no-go (both relaxations remain positive).
3. No merged or accepted manuscript claim is wrong. The M1 defect was in
   the round-1 **proposal's** payload (not yet integrated; probe count 0
   in `chapters/`), not in merged text; all merged records
   (appH L3011, L3559, L3566-3567, L3612, L3621-3623, L2285, L2290,
   L2516; ch06 L165-170) remain true. No `PRIOR-CLAIM-ERROR`.
4. No status, priority or completion-classification change is proposed.
5. No structural change; no critical-path dependency is made optional;
   spacetime stays emergent throughout.

No `BREAKTHROUGH`: a correction round on a bounded positive derivation
package is not a noteworthy verified advance. No `SME-CONSULT`: no
literature question arises; the payload cites nothing external.

## Status-label recommendation

Critical-path set re-derived from the manuscript on this task: ch17
`sec:ch17-done` L720-752 lists A, B, C, D1, E, F, G-derived, N; Problems
H, I, J remain optional within their stated scopes (L705). This matches
the ledger-label set in CLAUDE.md rule 1. The problem-ledger appendix
entry for Problem A (appH L15-17, re-read live) reads `Status: OPEN.
Priority: CRITICAL PATH for the matrix-derived label. Completion:
PROGRAMME CONDITIONAL.` — unchanged by this package, and the payload
closer restates it unchanged. **Affected labels: none. No label edit is
proposed or made in the payload LaTeX.** No discrepancy between the
agenda and the ledger appendix was found on this target.

## Author decision needed

**None.** The round-2 corrections were routine record-accuracy and
verification-strength choices within my remit (Decisions Taken 1-10).
Informational flag, not a decision request: ch06 L169's unqualified
"selection-based" characterisation is flagged for the author's awareness
and for the sibling chain (M3); no action is requested here and no ch06
edit is proposed — the optional ch06 edit is deferred to the sibling
chain per review-r2 (325) L133. The ledger recording of the
ingredient-(v) warrant upgrade (gatekeeper m5's Required action) is for
the orchestrator/integrator at integration; I cannot write `reports/`.

## Remaining open step

Unchanged from round 1 (the corrections do not touch the open steps):
sub-problem 1's original target is still open. To close it for the stated
programme (then the full Missing-step item needs route (a), or route (b)
plus sub-problem 2, per appH L3653-3655):

1. **The state (named missing sub-step, positive-aimed).** The
   identification of the lifted quasi-free state with the state prepared
   by the background dynamics (appH L3598-3604: "not constructed here"),
   at first order, inside the class. This consumes this package's
   machinery directly: the graph-restriction one-particle space, the
   induced density, the 325 split of the first-order state change into
   "the change of the state at fixed cut and the change of the cut at
   fixed state" (appH L3600-3602). Success criterion: a derivation-grade
   identification or a precise sub-lemma (e.g. first-order covariance
   matching of the prepared state's two-point function on the lifted
   algebra).
2. **Second order in the background gradient / ledger items 213 and
   215.** review-r2 (325) L104 records items 213 (tangency/Hurwitz-
   Trotter) and 215 (third-term order) as "not addressed, so
   `requires_symbols` (2) is met only partially", and L115 ranks carrying
   the Moyal remainder second. This package fixes the exact starting
   point: the dressed-commutator remainder has no `theta_0^1` or
   `theta_0^2` term and begins at `theta_0^3` (C4a-e; attribution per m2:
   the commutator side, not appH L3621's Jordan remainder).
3. **The square-integrable `A` class.** review-r2 (325) L113 (relaxation
   3): replacing "smooth" by the corpus's square-integrable class (appH
   L2266 records minimiser uniqueness there) would align the construction
   with the corpus hypotheses; the derivative clause would then need a
   uniformity statement (gatekeeper m7: the closedness hypothesis also
   needs the bounded-`R` uniformity input, supplied by appH L3014 but not
   restated in the payload). Ranked below 1-2 because it widens the
   hypothesis class rather than deriving a named missing sub-step
   (derivation-first directive, 2026-11-20).
4. **Sub-problem 2 (downstream; gated).** review-r1 (324) L75:
   sub-problem 1 is upstream of both branches of the matrix-to-modular
   identification. Package 324 bounded the constant-block diamond class
   (corpus-scoped bounded negative; no in-class re-attempt — ledger
   operational consequence D4). Its remaining routes (beyond-Gaussian,
   H5 — STRUCTURAL and author-gated, U_ent branch inputs; review-r1 (324)
   L74-79) consume whatever Presentation-A algebra routes 1-3 produce.
   What transfers from this package there: the selection-free
   construction widens the tuples for which the algebra exists without a
   canonicity input; the derived centre gives the Gauss-law centre on
   that algebra (now with the projection case exercised in-pack, D1g);
   the orbit-covariance laws and the canonical density `div(theta_0 b) =
   (1/2) theta_0 F` are the covariance structure any error-controlled
   identification must respect.
5. **Bottom of the record (not proposed while 1-4 are open):** in-class
   re-attempt of the item-217 constant-block diamond class (bounded
   negative, forbidden as a re-attempt); the bare noncommuting electric
   centre without dressing (fenced at appH L3612-3615; owned by the
   sibling edge
   `A.nonconstant-background-joint-J-calculus-centre-gauge-invariance`).

## Special instructions for the gatekeeper

**Scope limits to enforce on every claim.** First order in the background
gradient; smooth `b` in the Darboux class; eps small; Euclidean
signature; the symbolic identities (B1a/B2/B2b/B3/B4/D2/C1/C4) are
dimension-general for the stated block-diagonal `theta_0` structure, the
numerical laws (B5/B6/B1b/D3) are checked on the stated test profiles and
grids, and the finite centre models are D1a-f (7-dimensional, rank-2 `D`,
`range(D) subset V`) and D1g-h (9-dimensional, `dim V = 5`, rank-3 `D`,
`range(D) not subset V`).

**Must NOT be asserted.** (i) That sub-problem 1 or Problem A is closed,
derived or met — the package is PROGRAMME-CONDITIONAL. (ii) That the
centre FORMULA is new — it is the constant-block theorem's formula (appH
L3002) and 325's ingredient (v) (L3607-3610); what is new is the warrant
(hypotheses verified + CCR re-run + first-order adjoint/flux), and the
projection case is now exercised in-pack (D1g) but the formula's
generality remains the corpus theorem's. (iii) That the flux
identification is exact — the corpus caveat "formally, modulo the
generators that vanish on the boundary" is preserved verbatim (G3/S2).
(iv) That the state is constructed. (v) Any label change. (vi) That appH
L3621-3623, L3558-3560, L3612, ch06 L165-170 or appH L9959-9962 are
false — they remain true as records of 325's inputs and warrants; the
payload refines, it does not correct. (vii) That the remainder vanishes
at `theta^3` for every dressed symbol — C4c shows nonvanishing for the
rich profile, C4e vanishing for the undressed linear symbol. (viii) That
the dressed adjoint's `-i eps div V` term is nonzero — B2b: it vanishes
for all four `mu`; the payload states this. (ix) That the review's
corrected-snippet word form "relabelling" was adopted — it was not
(Decisions Taken 3).

**Re-check list (round-2 focus).** (1) The M1 corrected region
(payload L35-52) against the review's Corrected snippet: confirm the
three flagged deviations (display wrap for the inline-split/long-inline
guards; "relabelled" restored from r1/corpus appH L3610-3611; display
punctuation) are the only differences and that no requirement was lost
(S2 verbatim, closer unchanged, "of the dressed commutator" present).
(2) The B4b rebuild: re-derive the hand computation (the single surviving
term `(a,c)=(1,3)` giving `I*eps*th1*th2*d_0 f` at `mu=2`, `lam=y2*y4`)
and confirm the check can fail — e.g. replace the claimed formula by a
wrong contraction and watch (ii) fail. (3) B2b/B2c: confirm `div
V^(mu) = 0` for all four `mu` is the Hessian-symmetry mechanism and that
B2c's generic matrix is not accidentally symmetric. (4) D1g/D1h: confirm
the identification commutant fields `K = V cap W^perp` (computed as
`Qv @ null_space(Qw^T Qv)`) and central momenta `= W = P_V(range D)`, and
that both controls fire on non-vacuous values (3.96, 1.00). (5) The M3
note items 4-5 against ch06 L165-170, appH L9959-9962, L2312-2317 and
L2332 (read live): the truth statements and qualification senses. (6) The
certificate chain: re-run the generator (fails closed on PRE mismatch)
and confirm the new INS/POST hashes; re-run the cert in a fresh temp
directory; note the first certificate run this round certified
superseded bytes (the "relabelling" draft) and was discarded — the
`output_cert_r2.txt` capture is the second, final run. (7) The count
mapping 59 -> 65 (itemised in §Verification scripts). (8) Margin scan:
0 Overfull above 2pt (max 0.245pt, baseline unchanged; the two new
displays add no box). (9) The r1-to-r2 capture diff (only the intended
lines) and the r1-to-r2 payload diff (only the intended hunks).

**Serial confluence.** The sibling edge
`A.nonconstant-background-joint-J-calculus-centre-gauge-invariance`
shares these passages and is SERIAL: the cut half (item 196 / proposal
282) is not touched here, the two edges are not merged, the optional ch06
edit stays deferred to the sibling (review-r2 (325) L133), and the ch06
L169 flag travels with this proposal to the author and the sibling chain.

No files outside the assigned `proposals/326-a-darboux-lift-relaxation/`
folder were changed.