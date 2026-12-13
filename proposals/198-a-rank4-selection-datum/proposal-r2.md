# Proposal 198-a-rank4-selection-datum, round 2

Target edge: `A.map.rank4-stabilizer-symmetry-derivation` (chain-4 HEAD, rank 3 held,
`dispatch_order_post121` first entry in `reports/graph/frontier.yaml` L4637-4638).
Round K = 2. Gatekeeper review-r1: `ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none |
FLAGS: none | PROGRESS: first | OPEN: 0/0`. **Document-only revision round:** the
payload was independently re-derived and accepted **as-is on the r1 pins**; this round
edits no pack file, regenerates nothing, and re-runs no script, the compile certificate
or build_check — integration proceeds on the r1 pins (PRE `364f99cf...`/1,192,538 B;
SRC `529f371f...`/4,987 B; INS `29d091a0...`/5,015 B/CRLF 26; POST `ae99840c...`/
1,197,553 B; anchor two-line unique at PRE L1731). SRC/PRE/POST were re-hashed
read-only this round and all match the recorded pins. This round's reads: review-r1 in
full; the three `edit_*_r1.py` scripts (F-3 row descriptions); the saved
`diag198_r1-output.txt` and `cert198_r1-output.txt` (F-1/F-2 wording checked against
the recorded data). No new mathematics; no new verification.

## Response to review-r1

**F-1 (required) — applied.** Both stability overstatements are replaced with the
review's Corrected-snippet wording, verbatim. Result bullet 5 now reads: "(`e^{is Im q}`:
`1.55e-02`, stable to `~1%` for `n≥40` at `R=3`/`R=4.5` and domain-independent to `~1%`
between them — the `R=6` scan converges more slowly (`~4%` at `n=60`);
`e^{is tanh(Im q)}`: `4.51e-02`)". Section 6 now reads: "at `n≥40` the value agrees
between `R=3` and `R=4.5` to `~1%`; the `R=6` scan converges more slowly
(`-1.489e-02` at `n=60`, `~4%` below the `R=3` value). The discrimination claim rests
on the defect being nonzero (resolution-stable at the `~1%` level), not on its
magnitude." The Section 6 corrected text ends with a restatement of the pre-existing
discrimination sentence (adding the `~1%`-level detail), so the replacement consumes
that sentence instead of duplicating it; the load-bearing property — the defect being
nonzero and resolution-stable — is kept, per the required action. The corrected wording
matches the recorded `diag198_r1-output.txt`, re-checked read-only this round (R=3
n=40..64 spread 0.88%; R=4.5 n=60 `-1.55161e-02`; R=6 n=60 `-1.48870e-02`, ~4% below
the R=3 value). The Section 6 phrase "stable within `1%` for `n≥40`" is left
byte-identical: the review's Corrected snippet does not replace it, the recorded R=3
fine scan (the scan the sentence describes) has a 0.88% spread over n=40..64, and the
review's own scope record states "resolution-stable at the ~1% level for n≥40
(R=3/R=4.5)". "Resolution-stable and nonzero" remains the load-bearing property
throughout. The payload is untouched (it claims only nonzero finite-grid values).

**F-2 (required) — applied.** The page-move sentence is added verbatim to the
Verification scripts section, as a standalone paragraph after the reproduction-pack
list and before the Splice pins subsection. **Carried into the integration record:**
the integrator must record the 533 → 535 benign reflow in the ledger entry (review-r1's
Recommended disposition already directs this; the sentence now also lives in the
proposal).

**F-3 (required) — applied.** Three table rows added for the previously unlisted
scripts: `edit_payload_r1.py` (discrimination-sentence narrowing to the item-195
standard), `edit_verify_r1.py` (B6 redesign: convergence → resolution-stability +
domain-independence), `edit_verify2_r1.py` (B4d vacuous-check fix — the dead `True`
condition replaced by a real tooth, `abs(d_half) > 1e-2`; A4 print fix). The B4d
vacuous-check fix is noted explicitly in its row. All three scripts were re-read
read-only this round; the row descriptions match what each surgery did.

**F-4 (optional) — applied: the causal clause is dropped.** Section 1's realization
sentence now ends "...has `[X_2,X_3]=0` and all brackets other than the recorded ones
zero." Dropping was chosen over restricting the clause to the cubic sector because the
restriction would add a claim about the recorded cubic `k^{(1)}_{23}` formula (appH
L1677) that this round does not re-verify, while the drop removes the imprecision
without adding content. The Section 2 reduction argument — exact from `a_0=a_1=0`
alone, the correct statement the gatekeeper verified — is untouched, and the payload's
own causal statement ("`k^{(2)}` vanishes when `a_0` or `a_1` vanishes") was already
the correct one.

**F-5 (optional) — declined, recorded reason.** `make198_r1.py` is part of the
certified pack as run; editing its docstring now would break the auditable record of
what produced the certified payload while changing no bytes and no behaviour. The
runtime output correctly prints 15 (`test_pins_r1.py`: `ALL PINS MATCH`, 15 pins; the
proposal body and saved outputs record 15), so the docstring's "fourteen content pins"
(L31) is a cosmetic stale comment. Had it been applied it would have been docstring-
only, with no behaviour or output change; it was not applied.

## Change log

Every edit from `proposal-r1.md`, itemized; the body below is `proposal-r1.md` with
exactly these corrections applied and nothing else changed (verified by an involution
check in `assemble_r2.py`: inverting the six replacements reproduces `proposal-r1.md`
byte-exactly):

1. **Top matter.** "round 1" → "round 2"; the "No gatekeeper review yet" line replaced
   by the review-r1 verdict line and the document-only / r1-pins statement.
2. **New section "Response to review-r1"** (above): one entry per finding F-1..F-5.
3. **New section "Change log"** (this section, with the assembly-reproducibility note).
4. **Result bullet 5 (F-1a).** The stability/domain clause replaced verbatim with the
   review's corrected wording; the five affected lines are re-flowed into six, all
   other words byte-identical.
5. **Section 6, "Witness resolution behaviour (diagnostic)" (F-1b).** The sentence "at
   `n≥40` the value is domain-independent to `~1%`." and the following discrimination
   sentence are replaced by the review's corrected text verbatim (the corrected text
   restates the discrimination sentence with the `~1%`-level detail, so the replacement
   consumes it rather than duplicating it); the three affected lines are re-flowed into
   five, all other words byte-identical.
6. **Section 1, last sentence (F-4).** The causal clause "which is what makes the
   `(2,3)`-sector reduction below exact" dropped; the realization sentence is kept as a
   factual statement.
7. **Verification scripts table (F-3).** Three rows added after the existing
   `edit_payload2_r1.py`/`edit_pins_r1.py`/`edit_verify3_r1.py` row.
8. **Verification scripts, after the reproduction-pack list (F-2).** The page-move
   sentence added verbatim as a standalone paragraph; noted for the integrator that the
   533 → 535 benign reflow must be recorded in the ledger entry.
9. **F-5 declined** — `make198_r1.py` untouched (reason in the F-5 entry above).
10. **No other change.** Every other claim, number, equation and section is
    byte-identical to `proposal-r1.md`; no pack file was edited or regenerated; the
    pack, the compile certificate and build_check were not re-run (the payload is
    accepted as-is on the r1 pins).

### Assembly reproducibility

- `python -X utf8 proposals/198-a-rank4-selection-datum/assemble_r2.py`
  → prints `SELFTEST PASS` then `R2 OK` with the sha1 and byte count of
  `proposal-r2.md`. The script reads `proposal-r1.md`, applies exactly the six
  replacements above with once-asserts, runs the involution check, and writes only
  `proposal-r2.md`; it touches no pack file and fails loudly on any mismatch.

## Result

The rank-4 kinetic action is **exactly quartic** in the fluctuations, and its
fourth-order term, its fourth-order family-defect formula, and the pointwise
mechanism of the recorded trace cancellation are derived here for the first time:

1. **Exact quartic structure (established).** With
   `K_{μν}=[X_μ,X_ν]=\bar K_{μν}+k^{(1)}_{μν}+k^{(2)}_{μν}` the kinetic action
   `S=-(1/4g^2)Σ w_μw_ν Tr(K_{μν}K^{μν})` is a polynomial of degree four,
   `S=S_0+S_1+S_2+S_3+S_4`, with
   `S_4=-(1/4g^2)Σ w_μw_ν Tr(k^{(2)}_{μν}k^{(2)}_{μν})`. The first variation
   `S_1` vanishes at the stationary point for every fluctuation. A six-point
   `ε`-fit gives the degree-five coefficient `c_5=1.6e-11` against a scale
   `2.0e+02` (machine zero); an injected `ε^5` term recovers `c_5=3.000`, so the
   guard has teeth.

2. **Quartic defect formula (established).** Under the family action
   `k^{(2)}→φ k^{(2)}+Δ` (Δ the commutator defect),
   `S_4[φa]-S_4[a]=-(1/4g^2)Σ w_μw_ν[2Tr(φ k^{(2)}_{μν}Δ_{μν})+Tr(Δ_{μν}Δ_{μν})]`,
   which in the `(2,3)` sector is
   `-(w_2w_3/g^2)[Tr(φ k^{(2)}_{23}Δ)+½Tr(ΔΔ)]`. Direct grid evaluation matches
   the formula to relative `8.0e-15` (`e^{is Im q}` witness) and `1.4e-15` (tanh
   witness); dropping the `½` or the `Tr(ΔΔ)` term is off by `O(1)`.

3. **Trace-cancellation mechanism (established, new mechanism).** The recorded
   cancellation of the `φ`-factors in `Tr((φk)(φc))` is explained pointwise by
   the **swap identity** `q(ζ,η)+q(η,ζ)=-1` together with the family condition
   `φ(q)φ(-1-q)=|φ(q)|²=1`. Verified numerically (max `7.1e-15` over 3000 pairs,
   sympy-exact `0`) and at the trace level (`1.6e-16` against scale `5.7e-01`);
   the non-family multiplier `e^{is Re q}` breaks it (`3.9e-01`).

4. **All-orders invariance of the lifted family (established synthesis).** The
   kinetic term is invariant under every lifted member at every order: order 0
   (constant), order 1 (stationarity), order 2 (recorded `S_2` invariance),
   order 3 (recorded cubic defect vanishes), order 4 (new: quartic defect
   machine-zero, `2e-16`..`7e-17` for six lifted characters), and no higher
   orders (exactly quartic). For lifted `φ` the commutator defect `Δ=0` exactly.

5. **Witness discrimination (conditional, finite-grid).** The quartic defect is
   resolution-stable and nonzero for the two recorded non-lifted witnesses
   (`e^{is Im q}`: `1.55e-02`, stable to `~1%` for `n≥40` at `R=3`/`R=4.5` and
   domain-independent to `~1%` between them — the `R=6` scan converges more
   slowly (`~4%` at `n=60`); `e^{is tanh(Im q)}`: `4.51e-02`), so the fourth-order
   term, like the cubic term, is preserved by the lifted family and broken by the
   recorded witnesses. This is a finite-grid computation, not a proof for all
   non-lifted members.

6. **Selection bound / redirect (established corollary, bounded).** Because every
   lifted member is an exact symmetry of the kinetic term at every order, **no
   order of the kinetic term distinguishes one lifted member from another**: the
   kinetic term's invariances select nothing within the lifted family. The stated
   symmetry input (a) is therefore a datum **beyond** the kinetic term's
   invariances, to be sought on the weight-flow or dictionary side.

Nothing here derives the selection of `j_P`; Problem A stays open. The closer is
the house form and disclaims general non-lifted breaking, full symmetry-class
fullness, the fixes-background reading, the regulated trace, the full family,
higher-degree symbols, the `H_D`/`U_ent` identification and the dictionary
assumption.

## Target and status

- **Problem:** A (matrix-to-modular map), ledger section `sec:status-A`,
  `chapters/appH-microscopic-proofs.tex` L12-20.
- **Exact current status (re-read live, L15-17):**
  `Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label.
  Completion: PROGRAMME CONDITIONAL.` The general matrix-to-modular map remains
  unproved.
- **Original target (head edge):** the **selection datum / input (a)** — which
  candidate one-particle space the action symmetry selects. The symmetry-input
  passage is appH L1374: "`j_P` is selected only by requiring a symmetry of the
  action that fixes the background."
- **Inherited narrowing (items 193-197):** the mechanism side is complete — the
  cubic term provably discriminates lifted from non-lifted measurable members in
  the **a.e.-class reading** (appH L1718-1730, item 197; L1727). Hence the datum
  must select **within the lifted family**, the continuous unitary characters of
  `C*`, `{|r|^{iα}e^{in arg r}: α∈R, n∈Z}` (appH L1709-1711), with the recorded
  physical flow the `L_P=2 ln(|1+q|/|q|)` case, `{L_P>0}=K_>` (appH L1695).
- **Dependencies:** the selection step attacks the Missing step's selection
  premise one hop below it (frontier L4638). It is **not** gated upstream by the
  transport/transfer gap (different tensor factor; frontier post-118 record).
- **Classification:** this package is **PROGRAMME-CONDITIONAL**. It advances the
  head edge by a bounded derivation plus a consequential redirect; it closes
  nothing in Problem A and changes no label.

## Source reading

**Digest + targeted reads.** `make_digest.py --check` printed `DIGEST CURRENT`,
but `chapters/appH-microscopic-proofs.tex` is modified in the working tree
(uncommitted integrations of items 193-197 on top of HEAD `1c00ed2`; the author
commits), so per the standing note the `CURRENT` flag is not treated as freshness
evidence. Every load-bearing passage was therefore re-read **directly from
source** this round, and the PRE pin re-verified live:

- `chapters/appH-microscopic-proofs.tex` L1-60 (ledger label, Problem A status),
  L1360-1389 (the symmetry-input passage L1374 and the candidate one-particle
  spaces), L1688-1737 (items 195-197 cubic/quadratic paragraphs, the Missing
  step anchor at L1731-1732).
- PRE pin re-verified live: sha1 `364f99cf8f5fda36f9e137167e745f1ee9efd498`,
  `1,192,538` B, `6,070` CRLF, `0` bare LF, no BOM; two-line anchor unique at
  line 1731, heading-only occurs 9 times.
- `reports/graph/frontier.yaml` L4636-4649 (`post121` record and
  `dispatch_order_post121`).
- No full scan is claimed (the package changes no definition, assumption, scope
  statement or status passage; protocol 3(c) does not fire).

## Research and reasoning

### 1. Exact quartic structure of the kinetic action

The kinetic term (eq. `eq:Smatrix`, `ch03`, `C=0` branch, no matter) is
`S=-(1/4g^2)Σ_{μν}w_μw_ν Tr(K_{μν}K^{μν})` with `K_{μν}=[X_μ,X_ν]`. Expanding
about the background `X_k↦X_k+a_k` gives
`K_{μν}=\bar K_{μν}+k^{(1)}_{μν}+k^{(2)}_{μν}` with
`k^{(1)}_{μν}=[X_μ,a_ν]+[a_μ,X_ν]` and `k^{(2)}_{μν}=[a_μ,a_ν]`. Since `S` is
quadratic in `K`, it is a polynomial of degree four in `a`. Collecting orders:
`S_1` is the first variation (vanishes at the stationary point — appH L150,
L1333, "`the point is stationary`"), `S_2` is the recorded Hessian,
`S_3=-(1/2g^2)Σ w Tr(k^{(1)}k^{(2)})`, and
`S_4=-(1/4g^2)Σ w Tr(k^{(2)}k^{(2)})`. The rank-4 realization (appH L146-156)
has `[X_2,X_3]=0` and all brackets other than the recorded ones zero.

Finite-dimensional check (Part A, `verify198_r1.py`): a 5×5 Hermitian model with
`w=(1,-1,1,1)`, `g^2=1.7` reproduces the recorded `S_2` coefficient to `1.6e-12`,
the `S_3` formula to `1.0e-11`, and the `S_4` formula to `1.1e-11`; a six-point
fit returns `c_5=1.6e-11` (scale `2.0e+02`), and an injected `ε^5` term returns
`c_5=3.000`. Two wrong-formula controls (order-4 with the cubic prefactor; the
erroneous order-3 form) are off by `O(1)`.

### 2. The `(2,3)`-sector reduction

For fluctuations with `a_0=a_1=0`, `k^{(2)}_{μν}` vanishes whenever `a_0` or
`a_1` is present, so the pairs labelled `0,1` drop out of `S_4` and `S_3` alike;
only the `(2,3)` pair survives. With `w_2w_3` and the two ordered pairs `(2,3)`,
`(3,2)` contributing equally (`k_{32}=-k_{23}`), `S_4` reduces to
`-(w_2w_3/2g^2)Tr(k^{(2)}_{23}k^{(2)}_{23})`. This is the same sector in which
the cubic defect (appH L1690) and the witnesses live.

### 3. Swap-identity mechanism of the trace cancellation

The family acts on Hilbert--Schmidt kernels by `φ(q)`-multiplication. In a trace
`Tr((φk)(φc))` the two `φ`-factors carry arguments `q(ζ,η)` and `q(η,ζ)`. The
**swap identity** `q(ζ,η)+q(η,ζ)=-1` (with `q(ζ,η)=η/(ζ-η)`) together with the
family condition `φ(q)=conj(φ(-1-q))` and `|φ|=1` gives
`φ(q)φ(-1-q)=|φ(q)|²=1`, cancelling the `φ`-factors **pointwise** inside the
trace. The cancellation itself is recorded (appH L1680-1683); the swap-identity
mechanism is new. Verified: identity max error `7.1e-15` (3000 pairs) and sympy
exact `0`; trace-level cancellation `1.6e-16`/`1.0e-16`/`4.1e-17` against scale
`5.7e-01` for three lifted/witness multipliers; the non-family `e^{is Re q}`
deviates by `3.9e-01`.

### 4. Quartic defect formula

Under `a↦φa` the second-order kernel maps to `φk^{(2)}+Δ` (`Δ` the commutator
defect of the cubic paragraph). Expanding `S_4[φa]-S_4[a]` and using the
cancellation of the `φ²k k` term gives
`S_4[φa]-S_4[a]=-(1/4g^2)Σ w[2Tr(φ k^{(2)}Δ)+Tr(ΔΔ)]`; in the `(2,3)` sector,
`-(w_2w_3/g^2)[Tr(φ k^{(2)}_{23}Δ)+½Tr(ΔΔ)]`. **The quartic prefactor on
`Tr(k_{23}k_{23})` is `w_2w_3/(2g^2)`, not the cubic's `w_2w_3/g^2`** — the
tooth controls B3b/B3c confirm that mis-stating either the `½` or the `Tr(ΔΔ)`
term is off by `O(1)`. Direct grid evaluation matches the formula to relative
`8.0e-15`/`1.4e-15`.

### 5. All-orders invariance and the selection bound

For a lifted member the cocycle equation holds, so `Δ=0` exactly and both the
cubic (recorded) and quartic (new) defects vanish; six lifted characters give
machine-zero quartic defects (`2.2e-16`..`6.7e-17`), while a non-integer
`n=1/2` member gives `7.8e-01` (the vanishing requires integer `n`). Combined
with the recorded order-0..3 legs and the exactly-quartic structure, the kinetic
term is invariant under every lifted member at every order. Consequently the
kinetic term's symmetry group contains the whole lifted family, so **no order of
the kinetic term can single out one lifted member from another**. This is the
exact selection bound: the stated symmetry input (a) is a datum beyond the
kinetic term's invariances.

### 6. Witness resolution behaviour (diagnostic)

`diag198_r1.py` (output saved to `diag198_r1-output.txt`) records how the defect
converges. Cubic defects converge for both witnesses (`Im q` ~ `-0.440`, tanh ~
`-0.410` at `R=3`). Quartic: the tanh witness converges quickly to `-4.508e-02`
(stable for `n≥32`); the `e^{is Im q}` witness converges **slowly** to ~
`-1.55e-02` (stable within `1%` for `n≥40`; `R=3 n=56: -1.547e-02`, `R=4.5 n=52:
-1.532e-02`, `R=6 n=60: -1.489e-02`). An earlier `n=20` domain scan showed
`R`-dependence that is a **resolution artifact** — coarse cells badly resolve the
oscillatory near-diagonal integrand of `e^{is Im q}`; at `n≥40` the value agrees
between `R=3` and `R=4.5` to `~1%`; the `R=6` scan converges more slowly
(`-1.489e-02` at `n=60`, `~4%` below the `R=3` value). The discrimination claim
rests on the defect being nonzero (resolution-stable at the `~1%` level), not on
its magnitude.

### Comparison with the original target

The original target is to **derive** the selecting datum. This package does not.
It derives the exact order-4 leg of the kinetic action and proves the kinetic
term's invariances cannot select within the lifted family, which **redirects** the
search for the datum to the weight-flow or dictionary side. The redirect is a
bounded consequence of the positive all-orders invariance, not a closure.

## Claim classification

| # | Claim | Class |
|---|-------|-------|
| 1 | Kinetic action exactly quartic; `S_4` formula; `S_1` vanishes at stationary point | established (algebraic derivation; finite-dim fit `c_5≈0` with teeth) |
| 2 | `(2,3)`-sector reduction of `S_4` | established (algebraic, exact for the rank-4 realization) |
| 3 | Swap identity `q(ζ,η)+q(η,ζ)=-1` | established (sympy-exact `0`; numeric `7.1e-15`) |
| 4 | Pointwise trace-cancellation mechanism via swap identity + family condition | established (new mechanism; cancellation itself recorded L1680-1683) |
| 5 | Quartic defect formula (full and `(2,3)` sector) | established (direct == formula rel `~1e-14`; two teeth) |
| 6 | All-orders invariance of the lifted family | established synthesis (orders 0-3 recorded; order 4 + exactly-quartic new; machine-zero defects) |
| 7 | Quartic defect nonzero for the two recorded witnesses | **conditional** (finite-grid; resolution-stable and domain-independent, not a proof for all non-lifted members) |
| 8 | No order of the kinetic term distinguishes lifted members; datum is beyond the kinetic invariances | established (logical corollary of 6), **bounded** to the kinetic term's invariances |
| 9 | Datum "to be sought on the weight-flow or dictionary side" | conjecture/redirect (a proposal for where to look; not derived) |

Established items 1-6, 8 are derivations or exact identities. Item 7 is a
finite-grid computation in the same evidential class as the recorded cubic-term
witnesses (appH L1694). Item 9 is a redirect, explicitly not a derivation.

## Proposed changes

One insert-only paragraph. **Anchor:** the unique two-line Missing-step anchor in
`chapters/appH-microscopic-proofs.tex`, immediately before line 1731. Quoted
boundary (first original sentence of the anchor block, occurs once):

> `\paragraph{Missing step.}`
> `An error-controlled identification of the algebraic inclusion generated`

The single-line heading `\paragraph{Missing step.}` occurs 9 times and is **never**
the anchor; the generator asserts the two-line form is unique and that the heading
count is 9. The paragraph is inserted **before** this anchor, after the item-197
paragraph (appH L1718-1730) and its blank line; no existing sentence is removed or
replaced. The insertion consumes the anchor's preceding blank line and supplies its
own (canonical kit splice; POST = PRE + INS exactly).

The payload (`payload_src_r1.tex`, LF on disk; spliced as CRLF INS):

```latex
\paragraph{The fourth-order term of the kinetic action, the all-orders invariance of the lifted family, and the selection bound within it.}
Keep the background with its signs \(w_k\), the realization on \(\mathcal H=L^2(\mathbb R^2,\mathrm d^2\zeta)\), the unitary \(\mathcal Y\), the multiplicity space \(\mathfrak K=L^2(\mathbb C,\mathrm d^2\mathsf q)\) with \(\mathsf q=\zeta'/(\zeta-\zeta')\), the family \(\mathcal Y(1\otimes\mathsf V)\mathcal Y^*\) with unimodular multiplier \(\varphi(\mathsf q)\) obeying the family condition \(\varphi(\mathsf q)=\overline{\varphi(-1-\mathsf q)}\), the lifted family and the candidate one-particle spaces \(\mathfrak h_{\mathsf L}\) of the preceding paragraphs, the third-order term and the defect functional of the paragraph on the third-order term, and the kinetic term of Equation~\eqref{eq:Smatrix} with \(C_{\mu\nu\lambda}=0\) and no matter term.
Expanding the kinetic term about the background \(X_k\mapsto X_k+\mathsf a_k\), the commutator \(\mathsf K_{\mu\nu}=[X_\mu,X_\nu]\) decomposes exactly as \(\bar{\mathsf K}_{\mu\nu}+\mathsf k_{\mu\nu}^{(1)}+\mathsf k_{\mu\nu}^{(2)}\), so the action is a polynomial of degree four in the fluctuations; its first-order term is the first variation, which vanishes at the stationary point for every fluctuation, and its fourth-order term is
\[
S_4=-\frac{1}{4g_{\mathrm{YM}}^2}\sum_{\mu\nu}w_\mu w_\nu\operatorname{Tr}\bigl(\mathsf k_{\mu\nu}^{(2)}\mathsf k_{\mu\nu}^{(2)}\bigr),\qquad \mathsf k_{\mu\nu}^{(2)}=[\mathsf a_\mu,\mathsf a_\nu],
\]
the second- and third-order terms being the recorded \(S_2\) and \(S_3\).
For fluctuations with \(\mathsf a_0=\mathsf a_1=0\) the pairs involving the labels \(0,1\) drop out of \(S_4\) as well, since \(\mathsf k_{\mu\nu}^{(2)}\) vanishes when \(\mathsf a_0\) or \(\mathsf a_1\) vanishes, and \(S_4\) reduces to
\[
-\frac{w_2w_3}{2g_{\mathrm{YM}}^2}\operatorname{Tr}(\mathsf k_{23}^{(2)}\mathsf k_{23}^{(2)}).
\]
The family condition, with \(\lvert\varphi\rvert=1\), gives the recorded trace cancellation through an exact pointwise mechanism: the two arguments of the multipliers satisfy \(\mathsf q(\zeta,\eta)+\mathsf q(\eta,\zeta)=-1\), so \(\varphi(\mathsf q)\varphi(-1-\mathsf q)=\lvert\varphi(\mathsf q)\rvert^2=1\) cancels them at every point of the trace.
The family action sends \(\mathsf k_{\mu\nu}^{(2)}\) to \(\varphi\mathsf k_{\mu\nu}^{(2)}+\Delta_{\mu\nu}\) with \(\Delta\) the commutator defect above, and the fourth-order defect is therefore
\[
S_4[\varphi\mathsf a]-S_4[\mathsf a]=-\frac{1}{4g_{\mathrm{YM}}^2}\sum_{\mu\nu}w_\mu w_\nu\Bigl[2\operatorname{Tr}\bigl(\varphi\,\mathsf k_{\mu\nu}^{(2)}\,\Delta_{\mu\nu}\bigr)+\operatorname{Tr}\bigl(\Delta_{\mu\nu}\Delta_{\mu\nu}\bigr)\Bigr],
\]
which in the \((2,3)\) sector is
\[
-\frac{w_2w_3}{g_{\mathrm{YM}}^2}\bigl[\operatorname{Tr}(\varphi\,\mathsf k_{23}^{(2)}\,\Delta)+\frac12\operatorname{Tr}(\Delta\Delta)\bigr].
\]
The defect vanishes identically when \(\varphi\) satisfies the cocycle equation, hence for every lifted character, and a finite-grid computation of the defect functional gives nonzero values for the recorded witnesses \(\varphi=e^{\mathrm is\operatorname{Im}\mathsf q}\) and \(\varphi=e^{\mathrm is\tanh(\operatorname{Im}\mathsf q)}\) for explicit Hermitian Hilbert--Schmidt fluctuations in the \((2,3)\) sector, so the fourth-order term, like the cubic term, is preserved by the lifted family and broken by the recorded witnesses.
The kinetic term is therefore invariant under every lifted family member at every order: the first variation vanishes at the stationary point, the recorded quadratic form is invariant under the whole family, the third- and fourth-order defects vanish identically for the lifted family, and the action is exactly quartic with no higher orders.
No order of the kinetic term therefore distinguishes one lifted member from another, the kinetic term's invariances select nothing within the lifted family, and the stated symmetry input is a datum beyond them, to be sought on the weight-flow or dictionary side.
These are an exact fourth-order term of the kinetic action, an exact fourth-order defect formula for the family action on it, an exact pointwise mechanism for the recorded trace cancellation, the exact all-orders invariance of the lifted family, and exact symbolic and finite-grid computations with witnesses.
They do not derive the selection of \(\mathsf j_{\mathrm P}\), prove that every non-lifted family member breaks the fourth-order term, prove that the stated symmetry class is the full symmetry group of the action, resolve the reading of a background fixed when the flow shifts \(X_0\), treat a regulated trace, the full family beyond multiplication subgroups, symbols of higher degree, identify \(-\mathrm iK_0\) or \(\mathrm d\Gamma_{\mathrm F}(k)\) with \(H_D\) of Definition~\ref{def:rhoD} or with \(U_{\mathrm{ent}}\) of Definition~\ref{def:Uent}, derive the dictionary assumption, and close nothing in Problem~A.
```

**Stale passages elsewhere:** none. The paragraph is insert-only; it supersedes no
recorded sentence. The recorded cubic-term paragraph (appH L1690-1699) and the
rigidity paragraphs (L1701-1729) stay unchanged; the new paragraph extends the
order-by-order invariance record to order 4 and synthesises it.

**Right-margin discipline:** the three formulas that exceeded the kit `max_inline`
guard (90 B) are set as displays (the `(2,3)`-sector `S_4` reduction and the
`(2,3)`-sector quartic defect) or split across two short inlines (the commutator
expansion); the longest remaining inline body is 74 B. The out-of-repo compile
certificate reports **0 Overfull `\hbox` above 2 pt (max 0.000 pt)**.

## Verification scripts

All scripts live in `proposals/198-a-rank4-selection-datum/` and are re-runnable.

| Script | What it checks |
|--------|----------------|
| `verify198_r1.py` | Parts A (finite-dim expansion convention), B (kernel-level grid: swap identity, trace cancellation, quartic defect direct-vs-formula with teeth, lifted machine zeros, witness discrimination, resolution/domain stability, cubic order-3 leg), D (spliced-file payload). Output: `verify198_r1-output.txt`. |
| `diag198_r1.py` | Resolution/domain diagnostic for the witness defects. Output: `diag198_r1-output.txt`. |
| `test_pins_r1.py` | The 15 content-pin needle constructions match the payload exactly once each. |
| `make198_r1.py` | Generator: kit selftest, PRE pin, anchor bookkeeping, payload pins, independent CRLF re-derivation, escape-survival + control, 15 content pins + mutation controls, negative pins, kit guards + `check_payload`, status-token/label controls, splice with POST accounting and slice check, output pin. Writes `appH-spliced-r1.tex` and `splice-r1.txt`. |
| `cert198_r1.py` | Out-of-repo pdflatex compile certificate. Output: `cert198_r1-output.txt`. |
| `find_longinline_r1.py` | Confirms no inline math body exceeds 90 B. |
| `edit_payload2_r1.py`, `edit_pins_r1.py`, `edit_verify3_r1.py` | Byte-surgery records of the display/split restructure, pin additions and Part D slice fix. |
| `edit_payload_r1.py` | Discrimination-sentence narrowing to the item-195 standard (the general "discriminates lifted from non-lifted members" reading replaced by "preserved by the lifted family and broken by the recorded witnesses"). |
| `edit_verify_r1.py` | B6 redesign: the failed convergence check replaced by resolution-stability (n=40,48,56) + domain-independence (R=3 vs R=4.5) checks. |
| `edit_verify2_r1.py` | B4d vacuous-check fix — the dead `True` condition replaced by a real tooth, `abs(d_half) > 1e-2` (the non-integer n=1/2 member gives a nonzero defect, contrasting the integer-n machine zeros); A4 print fix (`abs(c5)`). |

### Reproduction pack

Exact re-run commands (from the repository root) and the expected invariant output:

1. `python -X utf8 proposals/198-a-rank4-selection-datum/verify198_r1.py`
   → final line `ALL CHECKS PASS`. Invariants: A3 `S_4` formula `-3.3125081613`
   (diff `1.07e-11`); A4 `c5 = 1.6e-11` (scale `1.95e+02`), injected control
   `c5 = 3.000`; B3a relative diff `8.03e-15`; B4c lifted defects `≤ 2.4e-16`;
   B4d non-integer `n=1/2` defect `7.797e-01`; B6a min `|defect| 1.547e-02`,
   last-two rel `4.67e-03`; B6b min `4.508e-02`, last-two `3.26e-05`; B6c rel
   `9.85e-03`; Part D all `[PASS]`.

2. `python -X utf8 proposals/198-a-rank4-selection-datum/test_pins_r1.py`
   → final line `ALL PINS MATCH` (15 pins).

3. `python -X utf8 proposals/198-a-rank4-selection-datum/make198_r1.py`
   → `SELFTEST PASS (23 positive controls fired...)`; `PRE sha1
   364f99cf8f5fda36f9e137167e745f1ee9efd498 1192538 B`; `PAYLOAD source 4987 B ->
   CRLF INS 5015 B, CRLF=26`; `POST sha1 ae99840c67f39ee2ca5c5077f4b30f727f65bfb0
   1197553 B (PRE + 5015 B)`; all `CTRL` lines fire; writes `appH-spliced-r1.tex`,
   `splice-r1.txt`.

4. `python -X utf8 proposals/198-a-rank4-selection-datum/cert198_r1.py`
   → final line `CERT PASS`. Invariants: `rc=[0,0,0,0]`; undefined citations 0,
   references 0, multiply-defined 0; `Overfull hbox: total 0, > 2.0pt 0, max
   0.000pt`; `Output written: 535 pages`; every probe present (the five unique
   probes at count 1, the shared closer at 18); `git diff --check rc=0`; trailing-
   space control fires; scratch trees removed.

5. `python -X utf8 proposals/198-a-rank4-selection-datum/diag198_r1.py`
   → resolution/domain tables (see `diag198_r1-output.txt`); invariant: quartic
   `tanh` converges to `-4.508e-02`, quartic `Im q` to ~`-1.55e-02` for `n≥40`.

6. `python -X utf8 proposals/198-a-rank4-selection-datum/find_longinline_r1.py`
   → `longest body lengths: [74, 74, 55, ...]` (no body > 90).

Page count moved 533 → 535 versus the item-197 baseline; re-compiled out-of-repo by the gatekeeper (baseline 533, spliced 535), 0 Overfull hbox in both (max 0.000pt), 0 undefined references — a benign reflow cascade of the item-196 531→533 class.

### Splice pins

- **PRE** `chapters/appH-microscopic-proofs.tex`: sha1
  `364f99cf8f5fda36f9e137167e745f1ee9efd498`, `1,192,538` B, `6,070` CRLF, 0 bare
  LF, no BOM (re-verified live).
- **Payload source** (LF, on disk): `payload_src_r1.tex`, sha1
  `529f371f20f06dfadf943168b2a9a680416ff425`, `4,987` B.
- **INS** (CRLF insertion): sha1 `29d091a03fecae1525d0de80e850ee20db268207`,
  `5,015` B, CRLF `26`.
- **POST** (planned, written to `appH-spliced-r1.tex`): sha1
  `ae99840c67f39ee2ca5c5077f4b30f727f65bfb0`, `1,197,553` B = PRE + INS. Anchor
  PRE line 1731 → POST line 1757; payload occupies POST lines 1731-1756.

## Decisions Taken

- **Route (c) with a positive derivation core** (carried from the prior session's
  decision, re-affirmed): derive the exact quartic term, the quartic defect
  formula, the swap-identity trace-cancellation mechanism, the all-orders
  invariance and the witnesses, with the selection insufficiency as a
  theorem-level corollary. Rejected: route (a) (a matrix-determined characterisation
  of `(α_P, n_P)`/`L_P` — no published instrument equips it, frontier L4638);
  route (b) (a conditional derivation with a new NAMCG-internal datum X — would
  introduce an unsupported datum); route N5/GMA (unequipped; most likely negative
  repeats the item-194 bounded shape, deprioritized under rule 2a).
- **Rule-2a weighing.** The package is **not** a no-go extension and **not** a
  statistic sharpening. Its headline is positive derivation (the exact order-4 leg
  of the kinetic action, the defect formula and the swap-identity mechanism — all
  derivation-grade content the manuscript lacks), and the selection bound is a
  bounded corollary that redirects the target (rule 8). It is therefore
  derivation-first compliant.
- **Discrimination sentence narrowed** to the recorded item-195 standard: the
  fourth-order term "is preserved by the lifted family and broken by the recorded
  witnesses" (matching appH L1697), **not** a general claim that every non-lifted
  member breaks it (the closer disclaims that).
- **B6 redesigned** from a convergence check (which failed for the slowly-
  converging `Im q` witness) to resolution-stability (`n=40,48,56`) plus domain
  independence (`R=3` vs `R=4.5`), after `diag198_r1.py` showed the `n=20`
  `R`-dependence was a resolution artifact.
- **Display/split restructure** of the three over-length inline formulas to satisfy
  the kit `max_inline` guard and the right-margin discipline; the expansion is
  split into two short inlines, the two sector formulas become displays.
- **Part D slice fix:** the payload slice now runs from the heading to the first
  closer **at or after** the heading (the house closer occurs 17× in the chapter),
  not to the first closer in the file.

## Milestone assessment

**None / routine.** No `MILESTONE.md` trigger fires. This is a bounded advance on
the chain-4 head edge in the same class as items 193-197 (item 197 recorded
`MILESTONE: none`): it derives the exact order-4 leg and redirects the selection
datum, but it closes nothing in Problem A, changes no label, and the head edge
remains open with a more precisely located live remainder. It is not a
critical-path step derived from the matrix theory in the sense of a milestone
trigger; the gatekeeper decides.

## Status-label recommendation

**None.** The current critical-path list is re-derived from the ledger label
(appH L15-17: Problem A `OPEN` / `CRITICAL PATH for the matrix-derived label` /
`PROGRAMME CONDITIONAL`) and `dispatch_order_post121`. No status, priority or
completion classification is changed by this package; Problem A stays open and the
head edge stays open with a redirected live remainder. No label edit is made in
the LaTeX.

## Author decision needed

**None.** No structural change to the NAMCG core is proposed; the package works
within the recorded rank-4 framework. Spacetime remains emergent throughout (the
analysis is on the matrix fluctuations and the multiplicity-space family; no
fundamental metric is introduced).

## Remaining open step

The original target — deriving the selection of `j_P` (input (a), appH L1374) —
remains open. What is still needed:

1. A **selection mechanism beyond the kinetic term's invariances**. This package
   proves the kinetic term's invariances select nothing within the lifted family,
   so the datum must come from elsewhere. The two recorded redirect directions are
   the **weight-flow side** (the flow `L_P=2 ln(|1+q|/|q|)`, `{L_P>0}=K_>`, appH
   L1695, L1363-1372) and the **dictionary side** (`ass:dictionary`, the
   matrix-to-modular dictionary). A positive package would derive a matrix-side
   quantity that breaks the `α`/`n` degeneracy of the lifted family.
2. The **a.e.-class caveat carries**: all "lifted" statements are in the
   almost-everywhere reading; the pointwise reading is false (item-196 review-r1).
3. The Missing step itself (appH L1731-1738) is untouched: the
   error-controlled identification of the algebraic inclusion generated by `K_0`
   with `H_D` or `U_ent` for the general matrix model.

Ranked open avenues (derivation-first, per the 2026-11-20 directive):
- **(i)** weight-flow-side selection: a matrix-determined functional of the flow
  that is stationary precisely on the selected `h_L` — positive-aimed, could yield
  derivation-grade data for the named missing step.
- **(ii)** dictionary-side selection: a consequence of `ass:dictionary` that
  breaks the lifted-family degeneracy — positive-aimed but gated on the dictionary.
- **(iii)** (recorded at the bottom, not proposed while (i)/(ii) are open)
  extending the quartic breaking statement beyond multiplication subgroups to the
  full family — its only plausible outcome is a further bounded no-go in a wider
  class (rule 2a deprioritised; frontier ranks it 6).

## Special instructions for the gatekeeper

- **Scope limits.** Do **not** read this package as deriving the selection of
  `j_P` or as closing anything in Problem A. The selection bound is bounded to the
  **kinetic term's invariances**; it does not say no mechanism can select.
- **The a.e.-class reading is load-bearing.** Every "lifted" statement is in the
  almost-everywhere reading; the pointwise reading is false (item-196 review-r1
  F-1). Re-check that no payload sentence implies pointwise liftedness.
- **Witness discrimination is finite-grid.** Item 7 is a grid computation in the
  same class as the recorded cubic witnesses (appH L1694). Re-check that the
  nonzero quartic defect for the `Im q` witness is resolution-stable (the `n≥40`
  values, domain-independence) and not a coarse-grid artifact; the `n=20`
  `R`-dependence is a known artifact.
- **Re-derive the quartic defect formula**, especially the `(2,3)`-sector
  prefactor `w_2w_3/(2g^2)` on `Tr(k_{23}k_{23})` (not the cubic's `w_2w_3/g^2`)
  and the `½` on `Tr(ΔΔ)`; the teeth B3b/B3c should be re-run off-default.
- **Re-verify the splice pins** against the live tree: PRE sha1
  `364f99cf...`, `1,192,538` B; the two-line anchor unique at line 1731; INS sha1
  `29d091a0...`, `5,015` B; POST sha1 `ae99840c...`, `1,197,553` B. The generator
  is fail-closed on the PRE pin.
- **Re-run the compile certificate** out-of-repo; it must report 0 Overfull
  `\hbox` > 2 pt and all probes present.
- **Must not be asserted:** that every non-lifted member breaks the quartic term;
  that the stated symmetry class is the full symmetry group; that the datum is
  derived; that the weight-flow/dictionary redirect is a derivation.