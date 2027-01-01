# Proposal 348-a-state-clause-resolvent-convergence, round 2

Round-2 revision of the round-1 package under `review-r1.md`
(sha1 `aabaa29c5bcb0bdf132ce57bb5f32658329101f1`, 16116 B). Review addressed:
`ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: none | PROGRESS: first | OPEN: 0/1`.

Every round-1 artifact is untouched (hashes re-measured this round, §Verification). The round-2
artifacts are new files with `r2` names. The manuscript is unchanged at the POST-347 pin
(`79bc5d0cf2ea6bca1fd31d72d9a06948a73df4f3`, 1866556 B, 11682 CRLF) and the round-2 payload is
**not** present in it (measured: 0 occurrences).

---

## Result

The single MAJOR finding of review-r1 is **corrected**, and the correction is an independently
re-derived degree audit, not a pasted snippet.

1. **Degree audit (duty 1 of the dispatch): the gatekeeper's degrees are CONFIRMED, on a new
   witness and a second `θ₀`, from the recorded definitions and the raw Moyal series.** For a
   quadratic dressing `a^l` (`∂a` linear, `∂∂a` constant, `∂³a = 0`):

   | object | recorded definition | degree in `y` | round-1 payload |
   |---|---|---|---|
   | `z^{lk}=(θ₀∂a^k)^l` | appH L4187 | **1** | (not stated) |
   | sandwich `(θ₀^TFθ₀)^{lk}=z^{lk}−z^{kl}` | appH L4191 | **1** | "linear" — **right** |
   | `[a^l,a^k]_⋆` | Moyal commutator | **2** | "linear" — **wrong** |
   | `c^{lk}=iε(z^{lk}−z^{kl})+ε²[a^l,a^k]_⋆` | appH L4185 | **2** | "degree one" — **wrong** |

   The degree-2 part of `c^{lk}` is **exactly** `ε²i(Da\,θ₀\,Da^{T})^{lk}` (the index identity
   `(Da\,θ₀\,Da^{T})^{lk}=θ₀^{μν}∂_μa^l∂_νa^k`), and it is **nonzero** on the checked family
   (12/16 entries), so `c^{lk}` has degree exactly 2 and no degree-one polynomial can equal it
   (falsification control, pack E3g).

2. **The class boundary is re-derived from first principles**, not assumed: in a commutator the
   even Moyal orders cancel by relabelling (`term_n(g,f)=(−1)^n term_n(f,g)`) and the odd ones
   double, so the closed form `[a^l,a^k]_⋆=iθ₀^{mn}∂_ma^l∂_n a^k` is **exact for quadratic `a`**
   (`n=2` cancels, `n≥3` dies) and **fails at cubic degree** (`n=3` survives). Verified on both
   witnesses (standard `θ₀^{01}=θ₀^{23}=1` and alternative `θ₀^{02}=θ₀^{13}=1`), with controls
   proving the `n=3` term is not an artifact and that an `nmax=2` truncation misses it.

3. **The payload is corrected by exactly two asserted replacements** (`make_src_348_r2.py`), the
   corrected paragraph compiles (certificate `CERT PASS`, no Overfull `\hbox` above 2 pt: total 1,
   max 0.245 pt), and every other byte of the round-1 payload is preserved. Those three box numbers
   are the same as the round-1 certificate (`output_cert_348_r1.txt`) and as the certificate of the
   tree state immediately before this package (the 347 r4 certificate, line 6: "Overfull hbox:
   total 1, > 2.0pt 0, max 0.245pt"; path in §P1), so the corrected text adds no margin breach.

4. **No load-bearing conclusion changes** (review-r1 L31, re-verified against the corpus): the
   `c`-term of `P_1` is built from the **sandwich** (appH L4201, and L4207–4209 "a field-strength
   potential built from the same `K`-sandwich"), `σ_{P_1}` is exactly degree one in `y` (a
   *different* object, pack C2a), and the degree-2 part of `c^{lk}` enters `P_2` (appH L4205),
   which is already inside the exact `ε²M_2` term the round-1 reduction delivers. The obstruction
   beyond the class (`P_1` unbounded, operator-norm Neumann unavailable) stands.

5. **Both MINORs are dispositioned**: "grow linearly in `n`" is replaced by "grow with `n`" (the
   measured sequence is neither proportional to `n` nor has constant differences), and the
   divergent-but-nonsingular regime the review left as "no action required" is now **witnessed by
   the pack** (new group F: an exact rational witness and the review's own off-default values).

6. **Adjudication Q1 (duplication guard): ADOPTED**, with one refinement the review did not
   specify — the span length must **vary**, because a fixed-length check misses the historical
   33-byte corruption. Demonstrated firing in the generator output (three positive controls plus a
   no-false-positive negative control).

Nothing is claimed as closed. Problem A stays `OPEN`, `CRITICAL PATH` for the matrix-derived label,
`PROGRAMME CONDITIONAL`; sub-problem 1 stays open; no label, scope or status text is touched.

---

## Target and status

**Problem.** Problem A (infrared dictionary), route (b), sub-problem 1: construction of the
Presentation-A algebra on nonconstant backgrounds with slice, canonical momenta, **state** and
centre. This package addresses the **state** clause only.

**Exact current status** (problem-ledger appendix, `chapters/appH-microscopic-proofs.tex` L15–17,
read this round; §`\label{sec:status-A}`):

> Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label.
> Completion: PROGRAMME CONDITIONAL.

**Original target** (appH L17–20): "the Problem~A item of Section~\ref{sec:ch17-done}:
Assumption~\ref{ass:dictionary} derived, or the chains of the other critical-path problems
re-derived without invoking it. Neither is achieved."

**The named missing step this package consumes.** appH L4277–4278 (347's closer): "the state
clause is the one that remains formal." The 346 state paragraph records the gap at appH
L4166–4168: "no existence, convergence, positivity or self-adjointness is established".

**Dependencies.** Consumes delivered 347 data (slice, momenta, centre) and the 346 recorded
definitions (`P_X`, `c^{lk}`, `z^{lk}`, the sandwich identity, `P_0,P_1,P_2`, the recursion).
Upstream gating is unchanged: the state clause is bounded to the affine dressing subclass, so the
general state clause, sub-problem 1, sub-problem 2, the centre beyond first order and
`ass:dictionary` all remain open.

**Classification.** `DERIVED within the affine dressing subclass` (Euclidean section, exact
Fourier reduction, congruence positivity, recursion-as-Taylor-coefficients, scale-invariant
criterion with witnesses) + `DERIVED structural obstruction beyond it` + `PROGRAMME-CONDITIONAL`
overall. Round-1 evidence class stands (review-r1 Adjudication Q2); neither inflated nor deflated.

---

## Source reading

**digest + targeted reads.** No full scan is claimed (this package changes no definition,
assumption, scope statement or status passage, and is not a milestone). Digest currency was **not**
independently re-checked: `make_digest.py` and `build_check.py` are orchestrator-exclusive and were
not run this round, per dispatch. The working tree is dirty (`chapters/appH-microscopic-proofs.tex`,
`reports/graph/frontier.yaml`, `reports/ledger.md` modified) — the pre-existing POST-347 state; the
live `appH` hash equals the pinned PRE hash, so the dirt is the 347 integration, not this package.

Read **in full** this round: `review-r1.md`; `proposal-r1.md` (the passages the correction touches);
`payload_src_348_r1.tex`; `make_payload_348_r1.py` (anchor definition, guard set);
`verify_348_r1.py` (helpers, groups A/B/C/D, the `e_1` and `S_4` conventions);
`verify_l2_348_r1.py` (via its persisted output); `scripts/payload_kit.py`; `MILESTONE.md` triggers
(via review-r1's independent reading, which I re-checked against the trigger list).

Read **in range**: appH L10–23 (ledger label); L4160–4213 (346 state paragraph: the
non-establishment sentence, `P_Xa_k`, `c^{lk}`, `z^{lk}`, the sandwich identity, `P_1`, `P_2`, the
"field-strength potential built from the same `K`-sandwich" sentence); L4270–4283 (347's closer:
"the state clause is the one that remains formal"); the anchor paragraph at L4366.

Greps run this round over `chapters/` (results recorded in §P3): the patterns `degree one in`,
`degree two in`, `polynomial of degree`, `sandwich`, `c^{lk}` and the sandwich expression
`\theta_0^{T}F\theta_0`. No unreadable files.

---

## Research and reasoning

### (0) Response to review-r1, finding by finding, in order

**[MAJOR, review-r1 L31] Degree misstatement in the beyond-class paragraph.**
*Addressed — corrected, and independently re-derived rather than copied.* The review's finding is
right and my audit (§(1)) reproduces it on a **new** quadratic witness
(`a^l = ½ yᵀC^l y`, symmetric rational `C^l`, generated deterministically) and a **second** `θ₀`,
using exact rational arithmetic and the raw Moyal series (not only the closed form). The corrected
descriptor is now "a polynomial of degree two in `y`" for `c^{lk}`, "linear in `y`" for the
sandwich (unchanged, correct) and "quadratic in `y`" for `[a^l,a^k]_⋆`. The corrected wording
follows the review's snippet (review-r1 L52–63) with **one deliberate addition**, recorded in
§Decisions Taken D1: the explicit `c^{lk}` degree descriptor, which the snippet leaves implicit.
Three ban guards now bar the round-1 misstatements from returning (`ban-deg-one-old`,
`ban-grow-linearly`, `ban-aa-linear`), each with an injected positive control that fires.

**[MINOR, review-r1 L33] "grow linearly in `n`" is approximate.**
*Addressed — wording tightened.* "grow linearly in `n`" → "grow with `n`". I found a **second**,
independent reason the round-1 word was wrong, which the review did not cite: the measured sequence
is not proportional to `n` either. The round-1 pack's own C4a note records
`ratio[5]/ratio[1] = 3.92`, where proportionality would give 5; the sequence
`16.8148, 28.1022, 40.4319, 53.0824, 65.8691` is consistent with an affine-linear growth with a
nonzero offset, and its differences `11.29, 12.33, 12.65, 12.79` are not constant. Neither reading
of "linearly" is exact, so the neutral descriptor is the accurate one. The load-bearing point (the
ratios grow, `P_1` unbounded) is carried by the **exact** symbol statements (C2a, C3b), not by the
finite measurement — the round-1 pack itself labels C4 "WITNESS only: the load-bearing claims are
C1-C3 (exact)".

**[MINOR, review-r1 L35] Coverage gap: the divergent-but-nonsingular regime.**
*Addressed beyond "no action required" — now witnessed by the pack (new group F).* Two witnesses
(§(4)): an exact rational one (`Da=−diag(1,0,0,0)`, `ε=6`: `det=−5≠0`, `Π_X=25`, `1/Π_X=1/25`
finite, `q_n=n+1` so the terms `6ⁿ(n+1)` diverge) and the review's own off-default values
(`t=0.2`, `ε=6.0`: `det=1−(6/5)⁴=−671/625=−1.0736≠0`, `r*=1/t=5.0000<ε=6`, root-test rate
`1.2867>1` divergent, against `0.0643` convergent at `ε=0.3` on the same family). This records
that `det≠0` does **not** imply series convergence, i.e. the sharp root criterion has teeth in the
divergence direction. **No manuscript text changes**: the payload's sharp-criterion sentence is
already general and correct, and adding a witness sentence would exceed the review's required
action (§Decisions Taken D4).

**[Adjudication Q1, review-r1 L67–74] Duplication guard.**
*Adopted, with one refinement* (§(5), §Decisions Taken D2). I agree with all four of the review's
adjudication points, and I re-measured its second one on the round-2 payload: 331 distinct
length-16 substrings occur more than once, forming 465 position pairs, **all non-adjacent** (0
adjacent) — so a general repeated-substring guard would false-positive 465 times on legitimate
prose. The refinement: the guard's span length must **vary** (`ℓ ≥ 8`), because the historical
corruption was a doubling of a 33-byte span whose first 8 bytes are not themselves doubled; the
generator output demonstrates that a fixed-length-8 variant reports `MISSED` on exactly that string
while the length-varying guard catches it at offset 6372, span 33 B.

**[Adjudication Q2, review-r1 L76–79] Derivation-grade input vs scoped deepening.**
*Recorded as adjudicated; no change to the evidence class.* The package is derivation-grade input
advancing a named missing step, not a scoped deepening. No MILESTONE trigger, no `BREAKTHROUGH`
flag. I re-checked the five milestone triggers against `MILESTONE.md` independently and reach the
same "none" (§Milestone assessment). One **precision** change is made in the round-2 claim table
(§Claim classification): the beyond-class row now separates the exact structural content (C1–C3)
from the numerical witness (C4, labelled "WITNESS only" by the round-1 pack itself). That is the
round-1 classification made explicit, not a change of class.

### (1) The degree audit, re-derived independently

**Recorded definitions** (live corpus, appH sha1 `79bc5d0c…`, quoted from the bytes read this
round):

- L4175: `P_Xa_k=\sum_lw_l\bigl([X_l,[X_l,a_k]]-2\,[c^{lk},a_l]\bigr)`
- L4185: `c^{lk}=\mathrm i\epsilon\,(z^{lk}-z^{kl})+\epsilon^2[a^l,a^k]_\star`
- L4187: `z^{lk}=(\theta_0\partial a^k)^l`
- L4189–4193: "the sandwich identity holds exactly", `z^{lk}-z^{kl}=(\theta_0^{T}F\theta_0)^{lk}`
- L4199–4201: `(P_1\phi)_k=\sum_lw_l([y^l,[a^l,\phi_k]]_\star+[a^l,[y^l,\phi_k]]_\star)-2\mathrm i\sum_lw_l[(\theta_0^{T}F\theta_0)^{lk},\phi_l]_\star`
- L4204–4205: `(P_2\phi)_k=\sum_lw_l[a^l,[a^l,\phi_k]]_\star-2\sum_lw_l[[a^l,a^k]_\star,\phi_l]_\star`

**Raw Moyal series.** `f\star g=\sum_n \frac{(i/2)^n}{n!}\theta^{a_1b_1}\cdots\theta^{a_nb_n}(\partial_{a_1}\cdots\partial_{a_n}f)(\partial_{b_1}\cdots\partial_{b_n}g)`.
Relabelling the dummy indices gives `term_n(g,f)=(-1)^n\,term_n(f,g)`, hence in the commutator
`[f,g]_\star=f\star g-g\star f` the **even** orders cancel pairwise and the **odd** orders double.

**Derivation for quadratic `a`.** `∂_μa^l` is linear in `y`, `∂_m∂_n a^l` is constant, `∂³a=0`.

- `z^{lk}=θ₀^{lμ}∂_μa^k` → degree **1**. (Pack E3a.)
- sandwich `=z^{lk}−z^{kl}=θ₀^{lμ}∂_μa^k−θ₀^{kμ}∂_μa^l` → degree **1**; by the recorded identity
  this equals `(θ₀^TFθ₀)^{lk}`, and `F=dA` with `A` quadratic-in-`a` data is constant only inside
  the affine subclass, so outside it the sandwich is a nonconstant linear function. (Pack E3b, E2a.)
- `[a^l,a^k]_⋆`: the `n=1` term is `iθ₀^{mn}∂_ma^l∂_na^k` → degree **2**; the `n=2` term cancels
  (it is symmetric under `(mn)↔(pq)` because `θ₀^{mn}θ₀^{pq}` and `∂∂a` are both symmetric);
  `n≥3` dies (`∂³a=0`). So the closed form is **exact** and of degree **2**. (Pack E1d, E2d, E3c.)
- `c^{lk}=iε(\text{sandwich})+ε²[a^l,a^k]_⋆` → degree **2**, with degree-2 part exactly
  `ε²i\,θ₀^{μν}∂_μa^l∂_νa^k=ε²i(Da\,θ₀\,Da^{T})^{lk}` using `Da^l{}_\mu=∂_\mu a^l` and
  `(Da)^l{}_\mu θ₀^{μν}(Da^T)^{νk}=(Da\,θ₀\,Da^{T})^{lk}`. (Pack E3e, E3f.)

**Why this falsifies rather than merely sharpens round 1.** The degree-2 part is nonzero on the
checked family (12/16 entries differ at two rational points), so `c^{lk}` is not equal to *any*
degree-one polynomial in `y`; the round-1 descriptor is false, not imprecise. Pack control E3g
states exactly this and fires.

**Nonconstancy is retained, not restated.** Pack E3h: `c^{lk}` (`ε=1`) nonconstant on the checked
family, 12/16 entries differ at two rational points; control E3j proves the two-point test is not
vacuous (the affine dressing returns zero difference on all 32 entries).

**Affine control (the inside-class claim, re-checked).** E3i: for affine `a` the sandwich is
constant (degree `-1`, the zero polynomial) and `[a^l,a^k]_⋆` is constant, so `c^{lk}` is constant
and the `c`-term of `P_1` vanishes; E3k records the mechanism, `[constant,g]_⋆=0` (constants are
central in the Moyal algebra, since every derivative of a constant beyond order 0 vanishes).

### (2) The class boundary, re-derived from the raw series

The payload claims the `[a,a]_⋆` identity "extends to quadratic `a`, its `n=2` Moyal term
cancelling by relabelling, and failing at cubic degree, the `n=3` term surviving". Derived above
from `term_n(g,f)=(-1)^n term_n(f,g)`. Verified (pack group E4, both `θ₀` witnesses):

- E4a: the `n=2` commutator term vanishes by relabelling for **cubic** `a`;
- E4b: the `n=3` commutator term is **nonzero** for cubic `a`, so the closed form fails at cubic
  degree;
- E4c (control, fires): the `n=3` term vanishes identically for **quadratic** `a` — it is not an
  artifact of the witness;
- E4d: the raw cubic bracket at `nmax=3` equals the `n=1` term plus the `n=3` term and differs from
  the Poisson form;
- E4e (control, fires): an `nmax=2` truncation of the cubic bracket misses the `n=3` term.

This is the exact sense in which the affine subclass is a boundary and not a technical restriction:
the reduction is exact inside it because the `c`-term dies (constants central) and the `ε²` term
closes; one degree up, a new Moyal order enters the first-order potential.

### (3) MINOR-1: the growth descriptor

Measured on the round-1 witness (pack C4, `output_verify_348_r1.txt`): quadratic-dressing ratios
`16.8148, 28.1022, 40.4319, 53.0824, 65.8691` for `n=1..5`; affine control `2.8254` at every `n`
(max deviation `4.56e-15`, control C4b fires); quadrature converged to `1.51e-15` (C4c).
Differences `11.2874, 12.3297, 12.6505, 12.7867` — not constant. `ratio[5]/ratio[1]=3.92`, where
proportionality would give 5. Conclusion: "linearly" is wrong under either reading; "grow with
`n`" is the accurate descriptor, and the payload's rounded numbers `16.8` and `65.9` trace to this
output (Rule 7). The unboundedness conclusion rests on C2a/C3b (exact), as the review states.

### (4) MINOR-2: the divergent-but-nonsingular regime (new pack group F)

- **F1, exact rational witness.** `Da=−diag(1,0,0,0)`, `w=1`, standard `θ₀`, `k=e_1=(0,1,0,0)`
  (the corpus convention, `verify_348_r1.py` L681). Then `L=1`, `π_1=−2`, `π_2=1`,
  `Π_X(e_1;ε)=(1−ε)²`, `det(1+εDa)=1−ε`. At `ε=6`: `det=−5≠0` (congruence **nonsingular**),
  `Π_X=25`, resolvent `1/Π_X=1/25` **finite**; recursion coefficients `q_n=n+1` (Taylor of
  `1/(1−ε)²`), so the series terms `ε^nq_n` at `ε=6` are `1, 12, 108, 864` — increasing without
  bound. **The series diverges while the resolvent is finite.** Control F1e (fires): at `ε=1` the
  same witness is **singular** (`det=0`, `Π_X=0`), so divergence and singularity are distinct
  failure modes and the witness is not tuned to one.
- **F2, the review's off-default values.** Shift family `Da=tS_4`, `t=0.2`, `ε=6.0`:
  `det(1+εDa)=1−(εt)^4=1−(6/5)^4=−671/625=−1.0736≠0`; sharp radius `r*=1/t=5.0000<ε=6.0`, so the
  series diverges although the congruence is nonsingular; `π_2(ν)=t²=0.04` constant on the sphere;
  root-test rate `ε|q_24|^{1/24}sup=1.2867>1` (max term `4.239e+02`) against `0.0643` (max term
  `2.53e-29`) at `ε=0.3` on the same family — convergent, so the divergence at `ε=6` is not a grid
  artifact. Control F2f (fires): the Neumann-style bound at `ε=6` is `≥1`, so the criterion checker
  is not vacuously `True`.

The review's own number (`det=−1.074`) is reproduced exactly as `−671/625`.

### (5) Adjudication Q1: the duplication guard (adopted, with a refinement)

The review's four points, checked:

- **(a) token-multiset equality against source would not catch the corruption** — agreed, and
  confirmed empirically: the round-1 corruption was source-level, so the round-1 generator's
  escape-survival and token pins passed on the corrupted payload.
- **(b) a general repeated-substring check false-positives** — agreed, re-measured on the round-2
  payload: 331 distinct repeated length-16 substrings / 465 position pairs, **0 adjacent**. (The
  review measured 385 non-adjacent length-16 repeats on the round-1 payload; the difference is
  methodological — distinct substrings vs position pairs vs occurrences — not factual. Both counts
  are reported here so the gatekeeper can compare conventions.)
- **(c) the correct guard is a bounded adjacent check** — adopted.
- **(d) it must ship with an injected positive control** — adopted; three fire, one negative
  control confirms no false positive.

**Refinement (mine, beyond the review's wording).** The span length must **vary**. The historical
corruption doubled a 33-byte span `F = "constant for affine dressing), so"`; its first 8 bytes are
not themselves doubled, so a fixed-`L=8` adjacent check **misses** it. The generator therefore
scans every start index `i` for any `ℓ ∈ [8, 512]` with `ℓ ≤ (n−i)/2` and `p[i:i+ℓ] == p[i+ℓ:i+2ℓ]`,
with a first-byte prefilter. Demonstrated in `output_payload_348_r2.txt`:

| control | result |
|---|---|
| clean round-2 payload | `NONE` (guard passes; fixed-length-8 variant also `NONE`) |
| historical `F+F` corruption | **FIRED** at offset 6372, span 33 B |
| fixed-length-8 variant on the same corruption | **MISSED** — the reason the length varies |
| 33-byte live-payload span doubled at the `operator-norm Neumann` offset | **FIRED** at (6447, 33) |
| 8-byte doubling at offset 200 (`ℓ = lmin` boundary) | **FIRED** at (200, 8) |
| non-adjacent repetition of the payload head | **not flagged** (no false positive) |

The `F` span is pinned to occur **exactly once** in the live payload before the corruption is
built, so the control cannot pass by accident. Implementation note: the first version of the guard
had an off-by-one in the per-start bound (`i+2ℓ` could exceed `n`, raising `IndexError`); fixed to
`ℓ ≤ min(512, (n−i)//2)` and re-run. The guard lives in `make_payload_348_r2.py` (generator level),
not in `scripts/payload_kit.py` — I do not edit `scripts/`; promotion to the kit is recorded as a
recommendation in §Decisions Taken D3.

### (6) Adjudication Q2: evidence class

Recorded as adjudicated. The package is derivation-grade input on a named missing step, bounded to
the affine dressing subclass, with no closure claim. Round-1 evidence-class statement stands.

### (7) What does not change, and why the correction is inert on the conclusions

- The inside-class derivation (exact Fourier reduction, congruence positivity, recursion as exact
  Taylor coefficients, scale-invariant criterion, witnesses W1–W3) is **byte-identical** to round 1
  and re-verified: the round-1 pack re-runs at 77 checks / 0 failures and reproduces its persisted
  record with **0 differing lines in 111** after normalising the elapsed/timestamp fields (the raw
  hashes differ only in those timing lines); the L2 pack re-runs at 17 / 0 with **0 differing lines
  in 33** under the same normalisation. The measured ratios are unchanged
  (`16.8148, 28.1022, 40.4319, 53.0824, 65.8691`; affine `2.8254` at every `n`).
- The beyond-class **obstruction** is unaffected: it is carried by the sandwich (degree 1,
  nonconstant, corpus L4201/L4207–4209) and by `σ_{P_1}` (exactly degree 1, pack C2a/C2b, with the
  affine control C2c firing).
- The degree-2 part of `c^{lk}` is **not lost**: it enters `P_2` (corpus L4205), which is exactly
  the `ε²M_2=(Da\,θ₀)^{T}w\,(Da\,θ₀)` term the round-1 reduction delivers as an exact plane-wave
  action. This routing is corpus-verified (appH L4199–4205), not new mathematics, and it is the
  precise reason a degree-2 `c^{lk}` cannot perturb the degree-2-in-`ε` reduction.
- No status, priority, completion, scope or definition text is touched. The payload's denials and
  its closing status sentence are byte-identical to round 1.

### (8) Comparison with the original target

The original target (derive `ass:dictionary`, or re-derive the other critical-path chains without
it) is **not** advanced to closure by this round. What round 2 delivers is the *accuracy* of the
recorded bounded result: the state clause is derived within the affine dressing subclass, and the
beyond-class boundary is now stated with correct polynomial degrees, a re-derived class boundary,
and a witnessed divergence regime. Sub-problem 1 remains open; the general state clause remains
open; the named relaxation (bounded-geometry hypothesis) remains open.

---

## Claim classification

| claim | class | evidence |
|---|---|---|
| For quadratic `a`: sandwich degree 1, `[a^l,a^k]_⋆=iθ₀^{mn}∂_ma^l∂_na^k` degree 2, `c^{lk}` degree 2 | **established** (exact derivation + exact rational computation) | pack E2a–E2d, E3a–E3f; definitions appH L4185–4193 |
| The degree-2 part of `c^{lk}` is exactly `ε²i(Da\,θ₀\,Da^{T})^{lk}` and is nonzero on the checked family | **established** (exact index identity + rational witness) | pack E3f (12/16 entries) |
| The round-1 descriptors ("degree one" for `c^{lk}`, "linear" for `[a,a]_⋆`) are **false**, not imprecise | **established** (falsification control) | pack E3g |
| In a commutator even Moyal orders cancel and odd ones double; the closed form is exact for quadratic `a` and fails at cubic degree | **established** (derivation from `term_n(g,f)=(−1)^n term_n(f,g)`) | pack E4a–E4e, both `θ₀` witnesses |
| Inside the affine subclass: exact Fourier reduction, congruence positivity `⟺ det≠0`, recursion = exact Taylor coefficients of `1/Π_X`, no smallness of `ε`, zero mode excluded | **established** (unchanged from round 1) | round-1 pack groups A, B (re-run 77/0) |
| Sufficient criterion `εS_1+ε²S_2<λ_min(K_w)`; sharp criterion = nearest root modulus `r*`; sufficient not necessary | **established** (criterion) / **conditional result** (witnesses) | round-1 pack W1–W3; L2 pack |
| `σ_{P_1}` exactly degree one in `y`; composition symbol `σ_{P_1}/L` an unbounded polynomial at fixed `k≠0` | **established** (exact) | round-1 pack C2a, C2b, C3a, C3b (controls C2c, C4b fire) |
| `P_1` unbounded on `L²`; operator-norm Neumann criterion unavailable | **established (structural)** — the symbol statements above are exact; the symbol→operator step is the standard concentration argument, and the round-1 packet ratios are a **numerical witness only** | round-1 pack C1–C3 exact; C4 labelled "WITNESS only" by the pack itself |
| Ratio sequence `16.8148…65.8691`, affine control `2.8254`, differences `11.29…12.79`, `ratio[5]/ratio[1]=3.92` | **machine-verified** (numerical, quadrature converged to `1.51e-15`) | round-1 pack C4a–C4c |
| Divergent-but-nonsingular: `det≠0` does not imply convergence (`ε=6` exact witness; `t=0.2, ε=6` family) | **machine-verified** (exact rational + numerical) | round-2 pack F1a–F1e, F2a–F2f |
| `θ₀` non-degenerate in the Darboux class; `w` positive definite on the Euclidean section; the recorded `P_0,P_1,P_2` actions, recursion and sandwich identity; slice/momenta/centre | **input** (corpus facts, not derived here) | appH L2225, L2340; 346 state paragraph; 347 |
| The state clause beyond the affine subclass; the bounded-geometry relaxation | **unresolved / open** | payload denials; ledger |
| Reduced state / modular Hamiltonian (`def:rhoD`); operator-algebra construction; inclusion; identification; centre beyond first order; dressing; Lorentzian; `ass:dictionary` | **not advanced** (explicit denials in the payload) | payload L112–125 |

No conjecture or mechanism is introduced. No phenomenological input or fit is used. No new
citation is introduced (the payload carries 0 `\cite` commands; the certificate reports 0 undefined
citations).

---

## Proposed changes

### P1 — the only manuscript change: one paragraph in `chapters/appH-microscopic-proofs.tex`

**File.** `chapters/appH-microscopic-proofs.tex` (the problem-ledger appendix; edited only by the
integrator, and only after a gatekeeper `ACCEPT` for exactly this text).

**Anchor** (unchanged from round 1; quoted from the live bytes, confirmed to occur **exactly once**
at offset **587075**, PRE line **4366**):

```latex
\paragraph{Missing step.}
Either route of the Problem~A item of Section~\ref{sec:ch17-done}:
```

The payload splices **before** this anchor, i.e. between the 347 slice-generators paragraph and the
Missing-step paragraph. The single-line form `\paragraph{Missing step.}` occurs 9 times in the file,
so only the two-line anchor is unique; the generator pins the offset and line and carries an
anchor-uniqueness control that fires.

**What is inserted** (the complete round-2 payload, 126 CRLF lines; the changed paragraph is the
one starting "Beyond the affine subclass", quoted in full below so the integrator can diff it):

```latex
Beyond the affine subclass the reduction fails structurally.
For a quadratic dressing the defect
\(c^{lk}=\mathrm i\epsilon\,(z^{lk}-z^{kl})+\epsilon^2[a^l,a^k]_\star\) is
a polynomial of degree two in \(y\), and non-constant on the checked
family: the sandwich \((\theta_0^{T}F\theta_0)^{lk}=z^{lk}-z^{kl}\) is
linear in \(y\) while
\([a^l,a^k]_\star=\mathrm i\theta_0^{mn}\partial_ma^l\partial_na^k\) is
quadratic in \(y\) -- the identity extends to quadratic \(a\), its \(n=2\)
Moyal term cancelling by relabelling, and failing at cubic degree, the
\(n=3\) term surviving -- so the \(c\)-term of \(P_1\), built from the
sandwich, is a genuine potential. On a
quadratic witness its standard symbol
\(\sigma_{P_1}(y,k)=e^{-\mathrm ik\cdot y}P_1e^{\mathrm ik\cdot y}\) is
exactly of degree one in \(y\), and the composition \(P_0^{-1}P_1\) has the
pointwise symbol \(\sigma_{P_1}/L\), because \(1/L\) is \(y\)-independent and
every Moyal correction vanishes: the symbol is an unbounded polynomial
in \(y\) at fixed \(k\ne0\). For a sequence \(\phi_n\) of
Schwartz symbols the ratios \(\|P_1\phi_n\|/\|\phi_n\|\) grow with
\(n\) (measured on the witness: \(16.8\) to \(65.9\) for \(n=1,\dots,5\),
against \(2.83\) constant for affine dressing), so \(P_1\) is unbounded on \(L^2\) and the
operator-norm Neumann criterion is unavailable. The named relaxation is a
bounded-geometry hypothesis, symbols with bounded derivatives in weighted
norms, recorded here and left open.
```

**What is kept.** Everything else in the round-1 payload is byte-identical: the title paragraph,
the exact-reduction paragraph, the congruence-positivity paragraph, the convergence-criterion
paragraph with its three witnesses, and the closing denials-plus-status paragraph. In particular
kept verbatim: `exactly of degree one in \(y\)` for `σ_{P_1}` (correct, a different object), the
two `degree two in \(\epsilon\)` statements of the reduction paragraph (correct: they are about the
`ε`-degree of `Π_X`, and appH L4182 records the same fact), and the closer

> This state-clause paragraph leaves Problem~A OPEN, CRITICAL PATH for the matrix-derived label, and
> its completion PROGRAMME CONDITIONAL.

**The two edits, exactly** (`make_src_348_r2.py`, each applied under an exactly-once assertion):

- **R1 (MAJOR).** Round 1 described the defect `c^{lk}` as a polynomial of degree one in `y`, and
  described both the sandwich and `[a^l,a^k]_⋆` as linear. Round 2: the `c^{lk}` definition is
  written inline, the degree becomes **two**, the sandwich is identified with `z^{lk}-z^{kl}`, the
  second descriptor becomes **quadratic in `y`**, and the potential clause names its source
  (`built from the sandwich`). Delta `+114 B`, `+7` backslashes.
- **R2 (MINOR).** `grow linearly in\n\(n\)` → `grow with\n\(n\)`. Delta `−7 B`, `0` backslashes.

**Hygiene of the payload** (all enforced by the generator with controls that fire): pure ASCII, no
BOM, LF in source / CRLF after normalization, 0 `\label` commands, 0 Status/Priority/Completion
lines, 4 display blocks balanced, every `\ref` defined (`def:rhoD`, `sec:status-A`,
`ass:dictionary`), 0 `\cite` commands, no banned vocabulary, no process language, the closer keeps
`PROGRAMME CONDITIONAL` and `CRITICAL PATH` exactly once each, backslash multiset identical between
source and payload (item-144 escape-eating guard, `escape_survival = {}`).

**Right-margin discipline.** Certificate: Overfull `\hbox` total **1**, above 2 pt **0**, max
**0.245 pt** — the same three numbers as the round-1 certificate (`output_cert_348_r1.txt`) and as
the 347 r4 certificate for the tree state immediately before this package
(`proposals/347-presentation-a-algebra-assembly/output_cert_347_r4.txt`, line 6): the box count is
unchanged at 1, so the corrected text adds no box and no margin breach. 730 pages, `rc=[0,0,0,0]`,
0 undefined citations, 0 undefined references, 0 multiply defined.

**Pins (full 40 hex, re-measured this round).**

| object | sha1 | bytes | lines |
|---|---|---|---|
| PRE `chapters/appH-microscopic-proofs.tex` (live) | `79bc5d0cf2ea6bca1fd31d72d9a06948a73df4f3` | 1866556 | 11682 CRLF |
| SRC `payload_src_348_r2.tex` | `5728ac4485253755284e28af74987b9f5a671ea0` | 7511 | 125 LF, 0 CR |
| INS (CRLF payload) | `ed5aea37547712b8ad78db2fa62fcdd410b69982` | 7638 | 126 CRLF |
| POST (spliced) | `dcab5d3544d8f5c7686ae089a3576b635382bc44` | 1874194 | 11808 CRLF |

Arithmetic: `1866556 + 7638 = 1874194` ✓. Anchor: PRE offset 587075 / line 4366; POST line 4492.
Payload occupies POST lines **4366–4491**. Token counts identical between source and payload
(`\Pi_X` 7, `M_\epsilon` 8, `B_\epsilon` 5, `K_w` 2, `L(k)` 1, `def:rhoD` 1, `ass:dictionary` 1,
`sec:status-A` 1, `\theta_0` 19, `\epsilon` **44** — round 1 had 42, the inline `c^{lk}` definition
adds two — `PROGRAMME CONDITIONAL` 1, `CRITICAL PATH` 1).

### P2 — round-1 proposal passages superseded by this round (recorded, **not** edited)

`proposal-r1.md` is a round-1 artifact and is not overwritten. Three of its passages carry the
round-1 misstatements and are **superseded** by this document:

- **L27–31 (Result bullet).** Round 1: "Beyond the subclass the `c`-term becomes a genuine
  potential (degree-one in `y` for a quadratic dressing), … `‖P_1φ_n‖/‖φ_n‖` grows linearly …".
  **Correction:** the `c`-term of `P_1` becomes a genuine potential built from the **sandwich**,
  which is degree one in `y`; the defect `c^{lk}` itself is a polynomial of degree **two** in `y`;
  the ratios **grow with** `n` (not linearly).
- **L149–159 (Research, "Beyond the subclass (the bound)").** Round 1: "the defect `c^{lk}` is a
  polynomial of degree one in `y`" and "the packet ratios … grow linearly in `n`".
  **Correction:** as above. (Also: this passage uses the word "packet", which the payload's ban
  guards bar from manuscript text on corpus-precedent grounds; the round-2 text says "sequence
  ratios". The proposal-side word is not a manuscript defect, but the round-2 document avoids it.)
- **L256 (claim table).** Round 1: "Beyond class: `c^{lk}` degree-one, symbol degree one,
  composition symbol `σ_{P_1}/L`, `P_1` unbounded on `L²`, packet ratios `16.8→65.9` vs `2.83` |
  **established** (structural) + **machine-verified** (pack C1-C4)".
  **Correction:** the round-2 claim table (§Claim classification) replaces this row with two rows
  separating the exact structural content from the numerical witness, with `c^{lk}` degree **two**.

No round-1 passage in `chapters/` is superseded: the degree descriptors are new in 348 and the
integrated 346 text defines `c^{lk}` without any degree claim (verified, P3).

### P3 — stale passages elsewhere: none (grep evidence)

Greps over `chapters/` this round:

- `degree one in|degree two in|polynomial of degree` — 14 hits, none about `c^{lk}`, the sandwich
  or `[a,a]_⋆`. The only related corpus statement is appH L4182 "`X` is linear in `ε`, `P_X` is a
  polynomial of degree two in `ε`", which is about the `ε`-degree and is **consistent** with the
  payload's two `degree two in \(\epsilon\)` statements.
- `sandwich` — 2 hits, both in the 346 state paragraph (L4189 "the sandwich identity holds
  exactly", L4208 "the same `K`-sandwich"); neither carries a degree claim.
- `c^{lk}` / `\theta_0^{T}F\theta_0` — 9 hits, all within appH L4175–4237; none carries a degree
  claim.

**Conclusion:** no existing manuscript passage contradicts the corrected payload, so no replacement
text is required anywhere else.

---

## Verification scripts

All scripts live in `proposals/348-a-state-clause-resolvent-convergence/` and are re-runnable from
the repository root. Round-1 artifacts are untouched; their hashes are re-measured below.

| file | sha1 | bytes | role |
|---|---|---|---|
| `payload_src_348_r1.tex` | `d8c357db89762bd914bad1627cf89f2ca8dfe608` | 7404 | r1 source (**unchanged**) |
| `appH-spliced-348-r1.tex` | `632aa5075acacb038b68befe5a62d179c8cd2775` | 1874085 | r1 spliced (**unchanged**) |
| `proposal-r1.md` | `e1add151b0d3811946930f705d934c6131b7f2ae` | 48215 | (**unchanged**) |
| `verify_348_r1.py` | `990ed9f93bb2bb02b6462cb3858e2122437ec28a` | 49367 | r1 main pack (**unchanged**) |
| `verify_l2_348_r1.py` | `2889a176c8ee76ba21b372b8b23e9c46d8841763` | 11282 | r1 L2 pack (**unchanged**) |
| `review-r1.md` | `aabaa29c5bcb0bdf132ce57bb5f32658329101f1` | 16116 | controlling review (**unchanged**) |
| `make_src_348_r2.py` | `b6fa63a7add6f3fb66c1660ea0d802a213ec5283` | 8174 | builds the r2 source from r1 by 2 asserted replacements |
| `payload_src_348_r2.tex` | `5728ac4485253755284e28af74987b9f5a671ea0` | 7511 | r2 payload source |
| `make_payload_348_r2.py` | `40ceebc9da47d2f058b5f607071443bf4d79fe38` | 32807 | r2 generator (pins, guards, duplication guard, splice) |
| `appH-spliced-348-r2.tex` | `dcab5d3544d8f5c7686ae089a3576b635382bc44` | 1874194 | spliced file for the certificate |
| `verify_348_r2.py` | `bb67c5b0a06992c3d08256221162899ca440bb54` | 24746 | r2 pack: degree audit, class boundary, divergence regime |
| `output_payload_348_r2.txt` | `6c26a102d4abe1e4729fc8fbce41dc002b56492d` | 9292 | generator record |
| `output_cert_348_r2.txt` | `1a731d4bd90e8460d04d5621df6d4723f540247a` | 790 | certificate record |
| `output_cert_348_r2_run1.txt` | `6fa830f3d9baf6b06c7b5c96039f8e1a2b892082` | 823 | first certificate run, kept: `CERT FAIL` on a **probe typo** only |
| `output_verify_348_r2.txt` | `35f620984bcdae86e12059cdad6e0799793cbde3` | 6746 | r2 pack record (53 / 0) |
| `output_verify_348_r1_rerun.txt` | `bcd5c61f510ffa26bebcd2f6f28412c333cd8fe7` | 7846 | r1 pack re-run (77 / 0) |
| `output_verify_l2_348_r1_rerun.txt` | `2f3d98e06a90c10a10a3e38e2aa72319e3ebcc2c` | 2281 | L2 pack re-run (17 / 0) |

(`__pycache__/` in the folder is a Python bytecode cache from running the scripts, not an artifact;
an attempt to delete it was denied by the permission system, so it is left in place and recorded.)

### Reproduction pack

Run from the repository root `C:\Users\redgi\Projects\namcg-lab@gpu`. Expected invariant outputs
are the `RESULT`/`GENERATE OK`/`CERT PASS` lines and the pins above.

```
# 1. r2 source builder (2 asserted replacements + hygiene + 7 escape-eating controls)
python -I proposals/348-a-state-clause-resolvent-convergence/make_src_348_r2.py
#   expect: "r1 source: sha1 d8c357db89762bd914bad1627cf89f2ca8dfe608  7404 B"
#           "R1 degrees: old occurs 1 time(s)" / "R2 growth: old occurs 1 time(s)"
#           "escape-eating fragments: 7 present exactly once, 7 controls fired"
#           "r2 source: sha1 5728ac4485253755284e28af74987b9f5a671ea0  7511 B  LF 125  CR 0"

# 2. r2 pack: degree audit (E3), class boundary (E4), divergence regime (F1, F2)
python -I proposals/348-a-state-clause-resolvent-convergence/verify_348_r2.py
#   expect: "checks / controls run : 53", "failures : 0", "RESULT : ALL CHECKS AND CONTROLS PASS"
#   invariants: E3b sandwich max degree 1; E3c [a,a]_star max degree 2; E3e c^{lk} max degree 2;
#               E3f degree-2 part == eps^2 i (Da theta_0 Da^T)^{lk}, nonzero;
#               E4b n=3 term NONZERO for cubic a, E4c zero for quadratic a;
#               F1b det = -5 != 0 at eps = 6 with 1/Pi_X = 1/25 finite;
#               F2a det = -671/625 = -1.0736; F2b r* = 5.0000 < 6.0

# 3. round-1 packs, re-run untouched (must reproduce their persisted records)
python -I proposals/348-a-state-clause-resolvent-convergence/verify_348_r1.py
#   expect: 77 checks / 0 failures; quadratic ratios ['16.8148','28.1022','40.4319','53.0824','65.8691'],
#           affine ratios 2.8254 (constant); C4a ratio[5]/ratio[1] = 3.92
python -I proposals/348-a-state-clause-resolvent-convergence/verify_l2_348_r1.py
#   expect: 17 checks / 0 failures, "RESULT : ALL CHECKS AND CONTROLS PASS"

# 4. r2 generator (pins, kit selftest + 23 kit controls, 76 package guards with 76 controls,
#    the adjacent-duplication guard with 3 firing controls + 1 negative control, splice, POST pin)
python -I proposals/348-a-state-clause-resolvent-convergence/make_payload_348_r2.py
#   expect: "SELFTEST PASS (23 positive controls fired; ...)"
#           "src sha1 5728ac4485253755284e28af74987b9f5a671ea0  7511 B  LF 125  CR 0"
#           "PRE sha1 79bc5d0cf2ea6bca1fd31d72d9a06948a73df4f3  1866556 B  11682 CRLF  -- pin OK"
#           "INS sha1 ed5aea37547712b8ad78db2fa62fcdd410b69982  7638 B  CRLF=126"
#           "payload guards: CLEAN" + 23 CTRL-FIRED lines
#           "extra guards: CLEAN" + 76 ECTRL-FIRED lines + "package guards: 76, injected controls fired: 76"
#           "clean payload: adjacent doubled substring >= 8 bytes: NONE"
#           "[CTRL FIRED] adjacent-duplication control: the round-1 33-byte doubling is caught"
#           "fixed-length-8 variant on the same corruption: MISSED"
#           "POST arithmetic: 1866556 + 7638 = 1874194  OK"
#           "POST sha1 dcab5d3544d8f5c7686ae089a3576b635382bc44"
#           "generator controls fired : 108", "generator controls dead : 0", "GENERATE OK"

# 5. out-of-repo compile certificate (scratch dir MUST be outside the repository)
python -I scripts/payload_kit.py cert <scratch-OUTSIDE-repo> \
    chapters/appH-microscopic-proofs.tex=proposals/348-a-state-clause-resolvent-convergence/appH-spliced-348-r2.tex \
    --probe "a polynomial of degree two in" --probe "Neumann criterion" \
    --probe "measured on the witness" --probe "built from the"
#   expect: "dcab5d3544d8f5c7686ae089a3576b635382bc44 chapters/appH-microscopic-proofs.tex (1874194 B)"
#           "sequence: pdflatex; bibtex; pdflatex; pdflatex  rc=[0, 0, 0, 0]"
#           "undefined citations: 0, undefined references: 0, multiply defined: 0"
#           "Overfull hbox: total 1, > 2.0pt 0, max 0.245pt"
#           "Output written: 730 pages"
#           "probe 'Neumann criterion': 1" / "probe 'measured on the witness': 1"
#           "control (trailing space injected): git diff --check rc=2 -> FIRED"
#           "CERT PASS"
#   The scratch dir used: C:/Users/redgi/AppData/Local/Temp/namcg-cert-348r2 (removed by the kit).
#   NOTE on probes: the kit's flattener deletes a hyphen at a line break, so a probe spanning
#   "operator-norm" across the PDF line break returns 0 and makes CERT FAIL for a probe typo, not a
#   manuscript defect. That first run is preserved as output_cert_348_r2_run1.txt.
```

**What was NOT run** (orchestrator-exclusive, per dispatch): `scripts/build_check.py`,
`scripts/make_digest.py`. The r1 incident scripts `edit_src_348_r1.py`, `edit_src2_348_r1.py` and
`repin_348_r1.py` were **not** run. No git write command was run; no branch was created, switched
or deleted. `scripts/label_index.py` and `scripts/citecheck.py` were not needed: the payload
introduces no new label and no new BibTeX entry (0 `\label`, 0 `\cite`).

---

## Decisions Taken

**D1 — the corrected wording deviates from the review's snippet by one added clause, deliberately.**
The review's snippet (review-r1 L52–63) states the sandwich is linear and `[a,a]_⋆` is quadratic,
from which `c^{lk}` being degree 2 is *inferable* but not *stated*. I added the explicit descriptor
"a polynomial of degree two in `y`" for `c^{lk}` itself. Reasons: (i) the review's own verified
values include "`c^{lk}` 2", so the explicit statement is within the adjudicated content; (ii) the
payload now carries a ban guard against the round-1 descriptor, and an explicit corrected degree is
visible while an implicit one can be re-inferred wrongly from "the sandwich is linear"; (iii) the
addition costs 34 bytes and introduces no new object, assumption or claim. Rejected alternative:
adopt the snippet verbatim (smaller diff, but leaves the audited degree implicit and therefore
re-inferable). Everything else follows the snippet, including "built from the sandwich", which I
verified against appH L4201 and L4207–4209 before keeping.

**D2 — the duplication guard is adopted, with a varying span length.** See §(5). The review
specified "a bounded adjacent-duplication check … does any substring of length ≥ L appear
immediately twice"; I implement `ℓ ∈ [8, 512]` varying, because a fixed `L` misses the historical
33-byte corruption (demonstrated: the fixed-length-8 variant reports `MISSED` on it). Rejected
alternatives: (a) no guard (the review says it is not blocking, but the corruption happened once
and cost a round); (b) token-multiset equality against source (provably blind to a source-level
corruption); (c) a general repeated-substring check (465 false positives measured on this payload);
(d) a fixed-length adjacent check (misses the actual historical failure).

**D3 — the guard stays in the generator, not in `scripts/payload_kit.py`.** I may only write inside
`proposals/348-a-state-clause-resolvent-convergence/`; `scripts/` is out of scope for me. Recorded
recommendation for the orchestrator/integrator: promote `adjacent_dup` (with the three controls and
the negative control) into `payload_kit.py` so every future package inherits it. This is a tooling
recommendation, not a manuscript change.

**D4 — MINOR-2 is answered with pack witnesses, not with manuscript text.** The review said "No
action required". I added pack group F because a coverage gap in the divergence direction is cheap
to close and strengthens the record of the sharp criterion; I did **not** add a witness sentence to
the payload, because (i) the payload's sharp-criterion sentence is already general and correct
("the series at `ν` converges below the root modulus, and uniformly when the infimum `r*` of the root
moduli over `|ν|=1` exceeds `|ε|`"), (ii) adding text would enlarge the diff beyond the review's
required action and re-open the margin/guard cycle for no mathematical gain, and (iii) rule 1
prefers the smallest text that accurately records the result. Rejected alternative: extend the
payload with an `ε=6` divergent-but-nonsingular witness sentence (available to a later round if the
gatekeeper or the integrator wants it in the text; the pack data is ready).

**D5 — MINOR-1 is resolved by weakening the descriptor, not by justifying "linearly".** Two
independent measurements show the round-1 word is wrong (non-constant differences `11.29…12.79`;
`ratio[5]/ratio[1]=3.92` against 5 for proportionality). Rejected alternative: keep "linearly" and
add "approximately" — the payload would then carry an approximation where an exact descriptor
("grow with") is available and sufficient for the load-bearing claim.

**D6 — the round-1 claim table is superseded, not edited.** `proposal-r1.md` is a round-1 artifact;
the dispatch forbids overwriting it. The corrections are recorded in §P2 and the round-2 claim table
replaces the defective row. Rejected alternative: patch `proposal-r1.md` in place (destroys the
audited round-1 record the gatekeeper reviews against).

**D7 — no route or scope change.** The dispatch scopes this round to the degree descriptors plus
the two MINORs; I did not restructure the "so `P_1` is unbounded … the Neumann criterion is
unavailable" sentence, even though the inference there is compressed (see §Special instructions,
item 3). Rejected alternative: rewrite the sentence to make the symbol→operator step explicit —
that would exceed the round's scope, would touch text the review judged correct, and would require
a new guard set for no change in the established content.

---

## Milestone assessment

**Routine — no `MILESTONE.md` trigger fires.** I re-checked the five triggers the review used,
against `MILESTONE.md` and the current sources:

1. *Derives a complete or decisive remaining step?* **No.** The state clause is derived only within
   the affine dressing subclass; the general state clause, sub-problem 1, sub-problem 2, the centre
   beyond first order and `ass:dictionary` all remain open, and the payload says so.
2. *A new no-go ruling out a route the manuscript keeps open?* **No.** The beyond-class result is a
   within-class structural boundary, not a ruling out of any open route; the named relaxation
   (bounded-geometry hypothesis) is recorded and left open.
3. *A merged or accepted claim wrong?* **No.** The degree descriptors are new in 348 and were never
   integrated; the round-1 MAJOR is a defect in *this* package's own text, now corrected. The
   integrated 346 text carries no degree claim (grep evidence, §P3).
4. *A status, priority or completion change?* **No.** None proposed, none made.
5. *A structural core change?* **No.** No definition, assumption or scope statement is altered.

No `BREAKTHROUGH` flag: the result is bounded to a subclass (the directive reserves the flag for
decisive advances or label changes). This agrees with review-r1's independent milestone judgment.

---

## Status-label recommendation

**None.** I re-derived the applicable critical-path set from the current sources rather than from
any frontier record: Chapter 17 at the full-GR / matrix-derived scope requires A, B, C, D1, E, F,
G-derived and N; H, I and J remain optional within their stated scopes. This package touches only
Problem A, route (b), sub-problem 1, whose ledger label (appH L16–17) is

> Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL.

and which **stays** exactly so: the payload's closer preserves all three phrases once each
(guard-pinned: `PROGRAMME CONDITIONAL` ×1, `CRITICAL PATH` ×1, 0 Status/Priority/Completion lines
in the payload body), and no sub-problem is claimed closed. No label edit is made in any LaTeX, and
none is recommended. The payload contains no `\label` command, so no label index or duplicate-label
check is affected; the three `\ref`s it uses (`def:rhoD`, `sec:status-A`, `ass:dictionary`) are all
defined in the manuscript and the certificate reports 0 undefined references and 0 multiply defined.

---

## Author decision needed

**None.** Nothing in this round changes a status, priority, completion classification, scope
statement, definition or assumption, and nothing requires an author ruling. The two tooling items
below are recorded for the orchestrator, not escalated:

- promoting the adjacent-duplication guard into `scripts/payload_kit.py` (D3);
- the probe-hyphen behaviour of `payload_kit.py cert` (a probe spanning a hyphenated PDF line break
  returns 0 and fails the certificate; documenting it in the kit's usage string would save a future
  round the same 4-minute re-run). This is a tooling note, not a manuscript issue.

---

## Remaining open step

To close the **original target** (Problem A: `ass:dictionary` derived, or the other critical-path
chains re-derived without it) the following remain open, in the order the sources gate them:

1. **The general state clause** — the resolvent convergence of `Q_X` beyond the affine dressing
   subclass. The named relaxation is a **bounded-geometry hypothesis** (symbols with bounded
   derivatives in weighted norms), recorded in the payload and left open. This is the most direct
   continuation: the obstruction is precisely the degree-1 growth of `σ_{P_1}` outside the class, so
   a bounded-geometry hypothesis is the hypothesis whose relaxation removes the obstruction.
2. **A weaker summability criterion** replacing the operator-norm Neumann series (the failure mode
   is unboundedness of `P_1`, not a sign or positivity obstruction), and **dressings interpolating
   toward affine** where the sandwich stays controlled. These are the review's ranked relaxations
   (2) and (3); I did not develop them.
3. **Sub-problem 1** (construction of the Presentation-A algebra with state and centre) and
   **sub-problem 2** (error-controlled identification): untouched by this package.
4. **The centre beyond first order**, dressing, the Lorentzian section, and `ass:dictionary`
   itself: all explicitly denied in the payload and all open.

What round 2 adds to the record is precision, not closure: the bounded result is now stated with
correct polynomial degrees, a re-derived class boundary, and a witnessed divergence regime.

---

## Special instructions for the gatekeeper

1. **Scope limits — what this round does and does not claim.** The round-2 payload is the round-1
   payload with **exactly two** edits (R1 degrees, R2 growth), both inside one paragraph. Nothing
   else in the package changed. Do not read the corrected paragraph as new mathematics: the
   mathematics it states was in round 1, and the review confirmed the load-bearing content. The
   **new** mathematics in this round is the *audit* (pack group E: the degree audit and the class
   boundary re-derived on a new witness and a second `θ₀`) and the *divergence witnesses* (group F).
2. **What must not be asserted.** No closure of sub-problem 1 or of Problem A; no closure by scope;
   no status/priority/completion change; no non-emergent spacetime; no new citation or number. Every
   measured number in the payload (`16.8`, `65.9`, `2.83`, `0.1236`, `1.89`, `1/0.7`, `(1−ε)²`,
   `q_n=n+1`, `1−ε`) traces to a pack output; the round-2 additions (`−5`, `25`, `1/25`,
   `1, 12, 108, 864`, `−671/625 = −1.0736`, `5.0000`, `1.2867`, `0.0643`, `4.239e+02`,
   `2.53e-29`) trace to `output_verify_348_r2.txt`.
3. **One observation I did NOT act on, flagged for your ruling.** The payload sentence "so `P_1` is
   unbounded on `L^2` and the operator-norm Neumann criterion is unavailable" links a measured ratio
   growth to two conclusions with "so". The rigorous chain is: `σ_{P_1}` is exactly degree one in `y`
   with a nonzero `y`-gradient (C2a, C2b — exact), the composition symbol is `σ_{P_1}/L` (C3a —
   exact, because `1/L` is `y`-independent and every Moyal correction vanishes), hence the
   composition symbol is an unbounded polynomial at fixed `k≠0` (C3b — exact); the *operator*-level
   unboundedness then needs the standard Gaussian-concentration step (a symbol affine in `y`
   quantizes to a symmetrized position term, unbounded when its coefficient is nonzero), which the
   pack does **not** prove symbolically — the round-1 pack labels C4 "WITNESS only: the load-bearing
   claims are C1-C3 (exact)". The review judged this remainder correct, and D7 records why I did not
   restructure it. If you want the inference made explicit in the text, that is a **new** round-3
   edit, not a revision of this one; I would need your finding to justify enlarging the diff.
4. **Re-check these specifically.**
   - The degree audit on a witness of your own choice (the pack uses `a^l = ½ yᵀC^l y` with
     deterministic rational `C^l`, and both `θ₀^{01}=θ₀^{23}=1` and `θ₀^{02}=θ₀^{13}=1`). The
     invariant to reproduce: sandwich degree 1, `[a,a]_⋆` degree 2, `c^{lk}` degree 2 with
     degree-2 part exactly `ε²i(Da\,θ₀\,Da^{T})^{lk}`, nonzero.
   - The class-boundary controls E4c and E4e (they prove the `n=3` term is neither an artifact nor
     missed by truncation) — a vacuous version of either would invalidate §(2).
   - The duplication-guard controls, in particular that the **fixed-length-8 variant MISSES** the
     historical corruption. If that control ever reports "caught", the guard's justification changes
     and the generator asserts on it.
   - The certificate's Overfull scan: total 1, above 2 pt 0, max 0.245 pt — the same three numbers
     as round 1 and as the pre-348 baseline, so the corrected text adds no margin breach.
   - The pins: PRE `79bc5d0c…`/1866556 B/11682 CRLF, SRC `5728ac44…`/7511 B, INS `ed5aea37…`/7638 B,
     POST `dcab5d35…`/1874194 B/11808 CRLF, anchor offset 587075 / PRE line 4366 / POST line 4492,
     payload at POST lines 4366–4491. If any differs, the tree moved and the anchors must be
     re-pinned before integration.
5. **Not independently verified.** The round-1 L2 integrability bound `π²/4` was re-run (17/0) but
   its dominating-function argument was not re-derived from scratch this round (carried over from
   round 1, where the review recorded the same limitation). `build_check.py` and `make_digest.py`
   were not run (orchestrator-exclusive), so the digest's currency is not independently confirmed;
   the live `appH` hash was measured directly and equals the pinned PRE hash, which is the evidence
   that matters for the anchor.