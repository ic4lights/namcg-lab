# Proposal 245-b-pair-sum-analytic-proof, round 3

Correction round. Verdict addressed: `review-r2.md` - `ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none |
FLAGS: RESEARCHER-DECISION | PROGRESS: improving | OPEN: 0/0`.

## Result

**Round 3 introduces no new mathematics, no new assumption and no new claim.** The round-2 verdict
recorded the mathematics as CONFIRMED SOUND and the reproduction pack as byte-reproducible; this round
closes the five findings M1-M5 and nothing else. Per the dispatch no proof content was attempted and no
scope was expanded.

The **only manuscript change** is M1: a single 22-byte insertion carrying the divergence obstruction's
hypothesis class ("for non-integer \(a\)") into the sentence that states the obstruction. The round-2
block stated the obstruction unqualified, which the binding scope directive requires to travel with it
and which the same paragraph's own endpoint results contradict. The review's corrected snippet is applied
byte-exactly; the optional enrichment sentence is **not** added.

**New payload pins - the integrator must take THESE, not the review-r2 ones:**

| pin | round 2 (VOID per review-r2) | round 3 (LIVE) |
|---|---|---|
| sha1 | `7bdbaa896ed8da2c6e03e6c34233933f7f4c3592` | **`e9c291b83adff55d90a2d7d4ea2b26944117719a`** |
| bytes | 1,688 | **1,710** |
| lines | 24 | **24** (unchanged) |
| CR bytes | 0 | **0** |
| trailing LF | none | **none** |
| payload lines changed | - | **19, 20, 21** (the other 21 are byte-identical) |

The block was **built, not retyped**. `build245_payload_r3.py` assembles it from `proposal-r2.md`
L372-L395 with `review-r2.md` L232-L235 substituted for payload lines 18-21, after asserting that the
review's "currently" block (`review-r2.md` L223-L226) is byte-equal to those round-2 lines. The result is
written to `payload_r3.tex`; `check245_margin_r3.py` then confirms the fenced block inside THIS file is
byte-identical to that file and to an independent reassembly. Nothing in the block was typed by hand.

**Everything else in this round is record hygiene inside the proposal folder:** two statistic corrections
(M2, M3), one provenance-inference correction in this proposal and in `JOURNAL.md` (M4, the
`RESEARCHER-DECISION`), and one script relabel plus truncation audit (M5). None touches the manuscript.

**Problem B remains OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. No status, priority or completion label
changes, and none is proposed.** Spacetime and the metric remain emergent; the payload presupposes no
metric.

**Standing scope caution (unchanged from round 2, carried verbatim in force).** No clause of the Problem B
missing step is discharged by this package - not the entanglement-stationarity condition, not the area
contribution or its relation to the emergent metric, not the specified map \(g^{(0)}\mapsto g\).

Scope statement carrying the F4 conditionality clause (this clause is in the PROPOSAL only, not in the
manuscript): any upgrade this line of work could eventually deliver is a bounded conditional positive
inside the flat-cone scalar monodromy model, CONDITIONAL on the two manuscript records appH L2296 and
L2349-2355 (frontier.yaml `caveat_recorded` on edge `B.nonblock-h2-pair-sum-analytic-proof`, live line 53);
it would NOT discharge any clause of the Problem B missing step, converts nothing on Problem B's status
label, and any DERIVED status for B remains gated by Problem A (author-parked, ch17 L671-676). The apex
resolvent identification stays GATED on item 237 and is not minted (same record, `why_not_the_alternates`
clause (vi), live line 52). Round 3 changes none of this.

## Target and status

- **Problem:** B, replica Ward identity. Ledger section `\section{Problem B: replica Ward identity}`,
  `\label{sec:status-B}` (appH L2199-2200).
- **Edge:** `B.nonblock-h2-pair-sum-analytic-proof`, chain 3, rank 10.
- **Ledger label, quoted live from appH L2202-2205:** "Status: OPEN. Priority: CRITICAL PATH.
  Completion: PROGRAMME CONDITIONAL. The first-law identity is established, but the stationarity
  condition for the tensor block is not derived."
- **ch17 agreement, live L123:** "\emph{CRITICAL PATH; OPEN.} The fixed-algebra first-law identity is
  established, but not the required stationarity."
- **Original target:** an analytic proof of the pair-sum lemma \(S(a,x)=\tfrac12+O(e^{-2x})\) uniformly
  for \(a\in(0,1)\), \(x\to\infty\) (Poisson summation on the lattice of Bessel orders, or an equivalent
  uniform asymptotic), which would upgrade the conditional \(D(x)=n+O(e^{-2x})\) and the \(C_{\rm ray}\)
  convergence to derived status.
- **Missing step (appH L2225-2234):** derive from the microscopic dynamics the entanglement-stationarity
  condition \(\delta S_D=0\) for the allowed fixed-volume variations; establish the area contribution and
  its relation to the *emergent* metric without presupposing that metric or the fluctuation split of
  Chapter 5; and supply a specified map between \(g^{(0)}\) and the emergent metric.
- **Closure criterion (ch17 L134-137):** fixed-volume variations of the tensor (non-conformal) block from
  the microscopic action, a specified map \(g^{(0)}\mapsto g\), and no use of an already-existing metric.
  "A conformal-only derivation is a sub-case and leaves B OPEN."
- **Classification: PROGRAMME CONDITIONAL.** Round 3 is a clerical correction of a bounded conditional
  record. It derives no clause of the missing step and closes nothing.

**Discrepancy carried forward, not silently resolved.** The standing instruction and ch17 L653 name
"Problem D1", while the ledger appendix section is titled "Problem D: local Lorentz" (appH L3614) with its
label at L3618. `review-r2.md` independently confirms this by direct read and classifies it as a
pre-existing naming drift inside the manuscript, not a defect of this package. It is reported to the
author, not touched here.

**Critical-path list re-derived from the live sources this round** (not copied): A, B, C, D(D1), E, F, G,
N are OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL; H, I, J are OPEN / OPTIONAL. This matches the stated
set A, B, C, D1, E, F, G-derived, N.

## Source reading

**digest + targeted reads.** No full scan.

- `python scripts/make_digest.py --check` -> `DIGEST CURRENT`, rc=0. Per the standing memory note this is
  vacuous on this permanently-dirty tree (`chapters/appH-microscopic-proofs.tex`, `reports/graph/frontier.yaml`
  and `reports/ledger.md` are all modified), so I re-pinned live rather than relying on it.
- **Protocol 3(c) does not fire.** Round 3 edits no definition, no assumption, no scope statement and no
  status passage. It inserts one new `\paragraph` before an existing anchor and corrects proposal-record
  prose.
- **`scripts/citecheck.py` is not applicable.** The payload carries zero `\cite`, zero `\ref`, zero
  `\label`, zero `\eqref` (machine-verified by `check245_margin_r3.py` section (B)), and the package
  introduces no BibTeX entry.
- **`scripts/payload_kit.py` was not run.** No splice has been performed and no generator of the kit
  kind exists for this package; the compile certificate is the integrator's F9 obligation.

**Live pins re-verified by direct hash and read this round** (all identical to the values `review-r2.md`
records, so the anchor has not drifted since the review):

| pin | value | status |
|---|---|---|
| `chapters/appH-microscopic-proofs.tex` sha1 | `a88867eebc603ea5aae7cb15f3d041946d1433a6` | matches review-r2 |
| bytes / CRLF pairs / bare LF | 1,389,496 B / 7,137 / 0 | matches review-r2 |
| anchor occurrence count | **1** | matches review-r2 |
| anchor byte offset / line | 369975 / **L2595** | matches review-r2 |

Anchor text, occurring exactly once:
`\paragraph{Which first law is established (conditional; not closure).}`

Files read IN FULL this round: `CLAUDE.md`; `.claude/agents/researcher.md`;
`proposals/245-b-pair-sum-analytic-proof/review-r2.md` (245 lines); `proposal-r2.md` (631 lines);
`JOURNAL.md` (185 lines); `check245_margin.py`; `explore245_d.py` and `explore245_d_r2_output.txt`;
`explore245_f_output.txt` (121 lines); `proposals/244-b-empty-cell-spectral-input/review-r1.md`
L29-L50 (the item-244 L35 record, read in full to settle M4 myself rather than on the review's word).
Targeted reads: `explore245_f_output.txt` L19-L31 (the S2a/S2b rows behind M2 and M3);
`chapters/appH-microscopic-proofs.tex` (hash and anchor only). No file was unreadable. No full scan was
performed or claimed.

## Research and reasoning

### M1 - the divergence sentence now carries its hypothesis class

**What was wrong.** The round-2 payload said "so the signed two-sided Bessel sum diverges and the
one-sided structure is essential" with no qualification. Unqualified, that is false at the two points the
*same paragraph* proves: at \(a=0\) the reflected orders \(a+2j,\ j\to-\infty\) are the even integers,
\(I_{-2m}=I_{2m}\), and the two-sided sum converges to \(e^{-x}\cosh x=S(0,x)\); at \(a=1\) they are the
odd integers and it converges to \(e^{-x}\sinh x=S(1,x)\). The divergence is strictly a **non-integer
shift** phenomenon, because \(K_\nu\) enters with coefficient \((2/\pi)\sin(\nu\pi)\), which vanishes at
integer \(\nu\) (DLMF 10.27.2, already carried by the package).

**Why it is required rather than recommended.** (i) The binding scope directive names the hypothesis class
explicitly and it must travel with the statement; (ii) `review-r2.md` verified by scanning
`chapters/appH-microscopic-proofs.tex` that this is the first and only manuscript statement of the
obstruction, so no surrounding text supplies the qualifier; (iii) an unqualified divergence claim
contradicts the paragraph's own endpoint results, against the smallest-accurate-record rule.

**What was applied.** Exactly the review's corrected snippet: the 21-character phrase
`for non-integer \(a\)` inserted after "not available: ", with the review's reflow. **The optional
enrichment sentence is NOT added** - `review-r2.md` marked it not required and the minimal insertion is
the smallest accurate record. `check245_margin_r3.py` asserts its absence and carries a positive control
proving that assertion has teeth.

**A record detail the gatekeeper should note, flagged rather than silently corrected.** `review-r2.md`
L238 describes the change as "a single 21-character insertion, `for non-integer \(a\) `". The quoted
string, *including* its separating space, is **22** bytes; the phrase `for non-integer \(a\)` alone is 21.
The measured byte delta of the block is **+22** (1,688 -> 1,710), and the backslash count rises by exactly
2 (the `\(` and `\)` of the insertion), which `build245_payload_r3.py` checks. So the review's count is
the phrase without its separating space. This is a one-character labelling detail in the review, not a
discrepancy in the payload, and it is recorded here so the integrator's byte arithmetic uses 22.

**Hypothesis class, stated exactly (this is the class that must travel with any quotation of the
obstruction).** The obstruction is: the **signed two-sided (bilateral) order-lattice** sum
\(\sum_{j\in\mathbb Z}e^{-x}I_{a+2j}(x)\) diverges for a **non-integer shift** \(a\in(0,1)\), because the
reflection correction \((2/\pi)\sin(\nu\pi)K_\nu(x)\) carries \(K_\nu(x)\sim\tfrac12\Gamma(\nu)(x/2)^{-\nu}\),
which grows with the order at fixed \(x\). It does **NOT** obstruct (a) the one-sided sum
\(\sum_{j\ge0}e^{-x}I_{a+2j}(x)\), whose terms decay super-exponentially once \(2j\gg x\); nor (b) integer
shifts \(a\in\mathbb Z\), where \(\sin(\nu\pi)=0\), the reflection correction vanishes, \(I_{-\nu}=I_\nu\)
and the two-sided sum collapses to the cosh/sinh identities - which is exactly why the endpoints \(a=0,1\)
are exactly evaluable while the two-sided route is unavailable for interior \(a\).

### M2 - the S2a invariant range did not match the recorded output

`proposal-r2.md` stated the S2a absolute-residual range as "8.0e-66..5.2e-63" (table, L479) and
"8.0e-66 to 5.7e-63" (prose, L164-165). Neither endpoint is what the recorded output contains, and the
two statements disagreed with each other.

Re-extracted mechanically from `explore245_f_output.txt` L19-L26 this round (script below):

| quantity | values in the recorded output | correct range |
|---|---|---|
| S2a `resid1` (absolute) | 5.199e-63, 5.679e-63, 8.010e-64, -6.936e-65, -4.154e-66, 4.748e-66, 1.519e-64, 3.039e-63 | **4.154e-66 ... 5.679e-63** |
| S2a `REL1` (relative) | max absolute 5.268e-61 | **<= 5.3e-61** (unchanged, was already correct) |

The figure `8.0e-66` appears nowhere in the output; `8.01e-64` is the \(m=3\) value. Corrected in both
places below to **4.2e-66 ... 5.7e-63** (two significant figures, matching the recorded output's own
precision). The relative bound was already right and is unchanged.

### M3 - the S2b bound quoted one row's maximum, not the overall maximum

`proposal-r2.md` L166-167 stated S2b as "(<= 1.2e-59)". That is the \(a=0.9\) row maximum. Re-extracted
mechanically from `explore245_f_output.txt` L29-L31:

| row | values at m = 1, 2, 3, 7, 50 | row max abs |
|---|---|---|
| a = 0.25 | -2.33e-61, -3.89e-61, 3.89e-61, -3.11e-61, **-2.13e-59** | 2.130e-59 |
| a = 0.5 | 0.0, 0.0, 0.0, 0.0, 0.0 | 0.0 (exact) |
| a = 0.9 | 5.06e-61, 1.01e-60, -1.13e-60, 2.1e-60, -1.22e-59 | 1.220e-59 |

The **overall** maximum absolute value in the recorded block is **2.13e-59** (a = 0.25, m = 50). The
script's own printed invariant "<= 1e-58 absolute at dps=60" holds. Corrected below to state the overall
maximum explicitly, with the per-row maxima given so no figure can again be read as the overall bound
without being one. The \(2.13\times10^{-59}\) value at \(m=50\) is argument-size precision loss in
\(\sin(99.5\pi)\), as `review-r2.md` records.

### M4 - a provenance inference was asserted as fact (RESEARCHER-DECISION, resolved)

**What was wrong.** `JOURNAL.md` L44-46 stated as fact that the item-244 r1 ratios "are" in the
`C(a)/cos(pi a)` convention measured near `x=5`, and that the two packages "AGREE". `proposal-r2.md`
L253 said "So the two packages AGREE once the convention and x are aligned." But `proposal-r2.md`
L254-256 itself said correctly that the record states neither its `x` nor its rounding and that inferring
them would be inventing provenance (CLAUDE rule 7). The proposal contradicted itself and the JOURNAL
overstated.

**Verified independently this round, not taken on the review's word.** I read
`proposals/244-b-empty-cell-spectral-input/review-r1.md` L35 in full. It gives the range `x=3..12` for the
50-digit run at `a=0.25` (the local-rate sentence), and then says "The same run reproduces the
coefficient's a-dependence as not proportional to cos(pi a) (ratios 0.465, 0.371, 0.184, 0.676, 0.505
at a=0.07,0.25,0.4,0.61,0.9)". A coefficient ratio is `x`-dependent, so a single `x` is implied but is
**never named**, and **no convention is named anywhere in that record**. The gatekeeper's reading is
confirmed: the alignment is an inference about an unrecorded provenance, not a recorded fact.

**Decision (D7 below): adopt the review's Option 1**, applied to both this proposal and `JOURNAL.md`, so
the JOURNAL stops asserting what the proposal denies. The wording, essentially the review's own:

> The item-244 r1 record states neither its convention nor its `x`. Its five ratios are consistent, at
> `x=5` in the `C/cos(pi a)` convention, with four values to within 0.24% and two to three digits; the
> `a=0.61` value is unexplained. This is an inference about an unrecorded provenance, not a reconciliation,
> and it is not load-bearing: the refutation of the `cos(pi a)` ansatz is convention-independent, since
> `C(1/2,x)` is bounded away from zero while `cos(pi/2)=0`.

**Why Option 1 and not 2 or 3.** Option 2 (drop the reconciliation, keep only the convention-independent
refutation) is safe but discards a genuine corroboration that costs nothing to keep once correctly
labelled. Option 3 (keep "AGREE", mark it conjectured) reads as settled while the package's own hedge says
it is not, and so reproduces the defect. Option 1 preserves the refutation and refuses to manufacture
provenance, which is what rule 7 forbids.

**The manuscript is untouched by M4.** The payload contains no mention of item 244, no ratio, and no
"reproduces" claim. The load-bearing refutation of the `(1/2)cos(pi a)` ansatz is convention-independent:
`C(1/2,x) != 0` while `cos(pi/2) = 0`. `explore245_f_output.txt` L110-115 carries the grid, and L108-109
already labels the reconciliation as conditional on the record stating neither convention nor `x`.

### M5 - `explore245_d.py` labelled a finite-window integral as infinite

**What was wrong.** `G(x)` is evaluated with `mp.quad` over the finite split `[0, 0.5, x, 2x+12]` while the
printout header read `Int_0^inf`. No tail bound is printed for `G`, unlike for `B`, where the pack prints
one.

**What was done (both halves, since both are cheap).** (i) The header is relabelled with the actual
window: `=== G(x)=Int_0^N e^{-x} I_nu(x) dnu vs 1/2, N=2x+12 (FINITE window; tail audited below) ===`.
(ii) A truncation audit is printed in the same style as the existing `B` audit, measuring `G` over
`[0,N]`, `[0,N+24]` and `[0,N+48]` and reporting the discarded increment against the measured `|G-1/2|`
and against the algebraic scale `(2 pi x)^{-1/2}`.

**Why a numerical audit rather than an analytic tail bound.** This is a clerical round: an analytic tail
bound for `G` would be new proof content, which the dispatch forbids. The numerical audit is the same
method the pack already uses for `B` (`dB = B(2T)-B(T)`), and it answers the reviewer's actual concern -
that the finite window might be *creating* the "no algebraic tail" reading. It does not.

**Measured (dps=40), from `explore245_d_r3_output.txt` L14-L19:**

| x | N=2x+12 | dG[24] | dG[48] | abs(G-1/2) | (2 pi x)^-1/2 | tail/abs(G-1/2) |
|---|---|---|---|---|---|---|
| 3 | 18 | 5.094e-15 | 0.0 | 1.704e-4 | 0.2303 | 2.99e-11 |
| 5 | 22 | 2.004e-15 | 0.0 | 2.475e-6 | 0.1784 | 8.10e-10 |
| 8 | 28 | 6.853e-17 | 4.592e-41 | 4.921e-9 | 0.1410 | 1.39e-8 |
| 12 | 36 | 2.414e-19 | 2.87e-41 | 1.359e-12 | 0.1152 | 1.78e-7 |
| 16 | 44 | 5.322e-22 | 0.0 | 3.966e-16 | 0.09974 | 1.34e-6 |
| 20 | 52 | 9.597e-25 | 0.0 | 1.193e-19 | 0.08921 | 8.04e-6 |

The discarded tail is between 5 and 11 orders of magnitude below the measured `|G-1/2|` at every `x`, and
at `x=20` roughly 23 orders below the algebraic scale. So the "no algebraic tail" reading is not a
truncation artifact. The ratio `tail/|G-1/2|` grows with `x` (2.99e-11 to 8.04e-6) because `|G-1/2|` itself
shrinks faster than the window increment; both are far below working precision, which is the honest
statement of where the audit stops. **This is a numerical audit, not a proof**: no analytic bound on the
`nu > N` tail of `G` is claimed.

**Every round-2 numerical value is preserved byte-identically.** The diff between
`explore245_d_r3_output.txt` (3,318 B, sha1 `b8411f8a4a77d7ca581694072709c591b3d604c2`) and the round-2
output (2,089 B, sha1 `252f64709e9dcc30a67dcec1fcc64becae0b3912`) is exactly one changed header line plus
the inserted 12-line audit block. The round-2 file is kept as evidence, not overwritten.

## Claim classification

Round 3 introduces **no new claim of any kind**. The classification below is carried forward from
round 2, with the two statistic corrections (M2, M3) applied and the M4 inference relabelled.

**Established identity / derivation** (within the stated hypotheses; proved in round 1-2, re-verified by
the pack, unchanged this round):
- Endpoint evaluations `S(0,x)=e^{-x}cosh x=1/2+e^{-2x}/2` and `S(1,x)=e^{-x}sinh x=1/2-e^{-2x}/2`, from
  the Bessel generating function at `theta=0,pi` with `I_{-n}=I_n` and the multiplicities "the positive
  ones doubled" (`a=0`) and "the odd orders, each twice" (`a=1`).
- The reflection formula as **DLMF 10.27.2**, `I_{-nu}(z)=I_nu(z)+(2/pi)sin(nu pi)K_nu(z)`, and the
  corrected representation `I_nu = A-(sin(nu pi)/pi)B`, `B=Int_0^inf e^{-x cosh t - nu t}dt`.
- The folding identity `T(J)+(2/pi)sin(a pi)K(J)-S_J+e^{-x}I_{2(J+1)-a}(x)=0` for **every finite `J`**,
  derived algebraically. No convergence claim, nothing proved about `J -> infinity`.
- The exact identity `sum_{n>=0}e^{-x}I_n(x)=1/2+e^{-x}I_0(x)/2` and the asymptotic
  `e^{-x}I_0(x)~(2 pi x)^{-1/2}`: the integer-order one-sided lattice carries an algebraic tail, the
  continuum density `Int_0^inf e^{-x}I_nu(x)dnu` does not.
- **The bounded obstruction, now with its hypothesis class stated in the manuscript (M1):** the signed
  two-sided (bilateral) order-lattice sum diverges **for non-integer shift `a`**. It does NOT obstruct the
  one-sided sum, and it does NOT obstruct integer shifts.

**Numerically resolved, not proved** (the payload's own tiering):
- The interior-`a` rate `e^{-2x}`; the drift of the measured coefficient `(S-1/2)e^{2x}` with `x`; the
  non-representation of that coefficient by `cos(pi a)/2` (the convention-independent part,
  `C(1/2,x) != 0`); the agreement of the leading half with the continuum density; the local rate tending
  to 2. **The M5 truncation audit is in this tier**: it shows the finite window does not create the
  "no algebraic tail" reading, but it is a numerical audit, not an analytic bound.
- **The corrected statistics (M2, M3).** S2a absolute residuals span **4.154e-66 ... 5.679e-63** with
  relative residuals `<= 5.268e-61`. S2b has **overall maximum absolute value 2.13e-59** (`a=0.25`,
  `m=50`), per-row maxima 2.130e-59 / 0.0 / 1.220e-59 at `a=0.25 / 0.5 / 0.9`, and the script's printed
  invariant `<= 1e-58` holds. These are readings of recorded output, not results.

**Conditional.** The paragraph as a whole is conditional in the sense that it supplies no derivation of
anything the Problem B missing step requires. It is a structural description of the pair sum plus a
bounded obstruction, tier-marked as such in its own title and closer.

**Inference, explicitly labelled, non-load-bearing (M4, resolved by D7).** The item-244 r1 ratio
alignment at `x=5` in the `C/cos(pi a)` convention. The record states neither its convention nor its `x`.

**Unresolved / not established.**
- An analytic proof of the pair-sum lemma `S(a,x)=1/2+O(e^{-2x})` uniformly for `a in (0,1)`. **This
  package discharges no clause of it.** The interior-`a` coefficient remains a numerically-resolved input.
- The entanglement-stationarity condition `delta S_D=0` for allowed fixed-volume variations; the area
  contribution and its relation to the emergent metric; the specified map `g^{(0)} -> g`. None is touched.
- An analytic tail bound for `G` (the M5 audit is numerical only).

## Proposed changes

### Change 1 (the ONLY manuscript change) - M1: the divergence sentence carries its hypothesis class

- **File:** `chapters/appH-microscopic-proofs.tex`.
- **Action:** insert the 24-line paragraph below immediately before the anchor, as one block, then one
  blank line, then the anchor. Nothing existing is removed, replaced or rewritten.
- **Anchor**, occurring exactly once, at line **2595**, byte offset **369975** (re-verified live this
  round): `\paragraph{Which first law is established (conditional; not closure).}`
- **PRE pins** (re-verified live this round, identical to `review-r2.md`): sha1
  `a88867eebc603ea5aae7cb15f3d041946d1433a6`, 1,389,496 bytes, 7,137 CRLF pairs, 0 bare LF.
- **Payload pins (ROUND 3 - VOID the round-2 values):** sha1
  **`e9c291b83adff55d90a2d7d4ea2b26944117719a`**, **1,710** bytes, **24** lines, CR count **0**,
  **no trailing LF**, UTF-8 without BOM. Canonical copy: `payload_r3.tex`.
- **What changed versus round 2:** exactly payload lines 19, 20, 21 (the review's 18-21 window), by
  exactly one insertion of `for non-integer \(a\) ` (22 bytes including its separating space) after
  "not available: ", plus the review's reflow. The other 21 lines are byte-identical. Backslashes
  90 -> 92, delta exactly the 2 carried by the insertion.
- **POST pin model.** The stored block carries no terminator, so the integrator must supply the CRLF
  termination explicitly and preserve exactly one blank line between the item-244 payload's last line
  (L2593, through its blank at L2594) and the new `\paragraph`, and exactly one blank line between the
  payload's last line and the anchor.
  Under that join, with the payload converted by `pk.to_crlf_payload` (1,737 bytes: the 1,710 stored
  bytes + 23 for the internal bare LFs becoming CRLF + 2 for line 24's CRLF terminator + 2 for the
  blank line), the arithmetic is: **1,737 bytes inserted**, giving **POST = 1,391,233 bytes** and
  **7,137 + 25 = 7,162 CRLF pairs**, 0 bare LF. Per `review-r2.md` this is a MODEL only: recompute
  POST **independently by slicing the spliced file**, never by trusting the model (`pk.splice_before`
  asserts `len(post) == len(pre) + len(payload)`); the gatekeeper's sliced re-run of the canonical
  splice on the current PRE gives exactly 1,737 bytes inserted and POST sha1
  `160d9fbb9f18f592a39de3f4d9dd7f572bae869e` (review-r3). The canonical `replace(anchor, payload+anchor)`
  join does NOT consume the anchor's preceding blank line - L2594 survives as the join before the
  payload - and the payload's own trailing CRLF CRLF supplies the blank line before the anchor. Verify
  CRLF increases by exactly 25, that the file is still UTF-8 without BOM, and that no line lost its CR.
- **Optional enrichment: NOT added.** `review-r2.md` L240 marks it not required; the minimal insertion is
  the smallest accurate record. `check245_margin_r3.py` asserts its absence and carries a positive control
  proving that assertion has teeth.
- **Margin - MEASURED, not estimated.** Two scripts scan the block against the pack's 65-character
  budget: `check245_margin_r3.py` (inline-math chunk lengths, macro inventory, ref/eqref/label/cite
  absence) and `check245_runs_r3.py` (per-line longest space-free run, round 2 versus round 3).
  Measured results:

  | payload line | round-2 run | round-3 run | text changed? |
  |---|---|---|---|
  | 18 | 21 | 21 | no |
  | 19 | 16 | 16 | **yes** |
  | 20 | 48 | 48 | **yes** |
  | 21 | 10 | 10 | **yes** |
  | 22 | 13 | 13 | no |

  The block maximum space-free run is **59, at line 6, in BOTH blocks** - line 6 is untouched by the
  insertion. **The reflow changed no line's longest space-free run at all**: lines 19-21 measure
  16 / 48 / 10 in the round-2 block and the identical 16 / 48 / 10 in the round-3 block. The
  48-character run on line 20 is the pre-existing unbreakable token
  `\(K_\nu(x)\sim\tfrac12\Gamma(\nu)(x/2)^{-\nu}\),`, present on line 20 of both blocks; the insertion
  did not create it and did not move any text closer to the margin. No line in either block exceeds
  the 65-character budget. The longest inline math chunk is 55 characters, unchanged.

  **Two estimates in the record are corrected by measurement rather than echoed.** `review-r2.md`
  L238 estimated "the new longest space-free run is 16 characters": that figure is exactly the
  line-19 run and is correct as far as it goes, but the block maximum is 59, unchanged. My own
  first round-3 draft hand-computed 39 / 14 / 10 for the changed lines; that was WRONG and is
  replaced above by the measured 16 / 48 / 10. Both corrections are recorded so the gatekeeper is
  not asked to reconcile a discrepancy that does not exist in the payload.

  **F9 - the compile-level 2pt Overfull scan via `python scripts/build_check.py` and
  `python scripts/payload_kit.py cert` on the spliced file - remains the integrator's obligation**
  and was not attempted here (D5). A length scan is not evidence about TeX's actual line-breaking.

The payload block, byte-exact (24 lines, 1,710 bytes, sha1 `e9c291b83adff55d90a2d7d4ea2b26944117719a`,
no CR, no trailing LF):

```latex
\paragraph{Analytic structure of the pair-sum correction (conditional; not closure).}
The pair-sum \(S(a,x)\) is exactly evaluable at the two endpoints of the offset interval. At
\(a=0\) the offset lattice is the even orders with the positive ones doubled, so
\(S(0,x)=\mathrm e^{-x}\cosh x\), and at \(a=1\) the odd orders, each twice, so
\(S(1,x)=\mathrm e^{-x}\sinh x\); the Bessel generating function
\(e^{x\cos\theta}=\sum_{n\in\mathbb{Z}}I_n(x)e^{in\theta}\) at \(\theta=0,\pi\) yields
\begin{equation}
  S(0,x)=\tfrac12+\tfrac12\,\mathrm e^{-2x},
  \qquad
  S(1,x)=\tfrac12-\tfrac12\,\mathrm e^{-2x}.
\end{equation}
For interior \(a\in(0,1)\) the numerics resolve the same rate \(\mathrm e^{-2x}\), but the
measured coefficient \((S-\tfrac12)\mathrm e^{2x}\) drifts with \(x\), and it is not
\(\tfrac12\cos(\pi a)\), which vanishes at \(a=\tfrac12\) while the measured coefficient does
not. The leading half agrees with the continuum density
\(\int_0^\infty \mathrm e^{-x}I_\nu(x)\,d\nu\), which the numerics likewise resolve without an
algebraic tail, whereas the integer-order one-sided lattice does carry one,
\(\mathrm e^{-x}I_0(x)\sim(2\pi x)^{-1/2}\), from the order \(\nu=0\). A two-sided folding
route is not available: for non-integer \(a\) the reflected orders \(a+2j\), \(j\to-\infty\),
bring in \(K_\nu(x)\sim\tfrac12\Gamma(\nu)(x/2)^{-\nu}\), which grows for large order, so the
signed two-sided Bessel sum diverges and the one-sided structure is essential. An analytic proof for
interior \(a\) remains open; this paragraph supplies no clause of the stationarity, the area
response or the map of the Problem~B missing step, and the pair-sum lemma remains a
numerically-resolved input there.
```

**This block replaces nothing.** It is a new insertion before an anchor that already exists. The
round-2 block (sha1 `7bdbaa896ed8da2c6e03e6c34233933f7f4c3592`, 1,688 bytes) is VOID for integration per
`review-r2.md` L208 and is superseded by this one.

### Change 2 - M2: the S2a invariant range (proposal record only)

Two statements in `proposal-r2.md` are corrected. Neither is in the manuscript.

- `proposal-r2.md` L164-165 (prose) reads "absolute residuals 8.0e-66 to 5.7e-63, relative residuals
  <= 5.3e-61". **Corrected to:** "absolute residuals 4.2e-66 to 5.7e-63, relative residuals <= 5.3e-61".
- `proposal-r2.md` L479 (invariants table) reads "term-wise reflection residuals 8.0e-66..5.2e-63
  absolute; REL1 <= 5.3e-61". **Corrected to:** "term-wise reflection residuals 4.2e-66..5.7e-63
  absolute; REL1 <= 5.3e-61".

The lower endpoint `8.0e-66` appears nowhere in `explore245_f_output.txt`; `8.01e-64` is the `m=3` value.
The recorded `resid1` values at `m=1..8` are 5.199e-63, 5.679e-63, 8.010e-64, -6.936e-65, -4.154e-66,
4.748e-66, 1.519e-64, 3.039e-63, so the true range is 4.154e-66 ... 5.679e-63. The relative bound was
already correct (recorded max 5.268e-61) and is unchanged. Round-3 invariants table below carries the
corrected row.

### Change 3 - M3: the S2b bound (proposal record only)

`proposal-r2.md` L166-167 reads "at the dps floor (<= 1.2e-59)". **Corrected to:** "overall maximum
absolute value 2.13e-59 (`a=0.25`, `m=50`); per-row maxima 2.130e-59 / 0.0 / 1.220e-59 at
`a=0.25 / 0.5 / 0.9`; the script's printed invariant `<= 1e-58` at dps=60 holds".

`1.2e-59` is the `a=0.9` row maximum, not the overall maximum, and the `a=0.5` row is exactly 0.0. The
`2.13e-59` value at `m=50` is argument-size precision loss in `sin(99.5 pi)`. Stating both the overall
and the per-row maxima removes any figure that reads as the overall bound without being one.

### Change 4 - M4: the item-244 alignment relabelled as an inference (proposal record + JOURNAL only)

- `proposal-r3.md` (this file, carried forward from `proposal-r2.md` L252-256): the sentence "So the two
  packages AGREE once the convention and x are aligned" is replaced by the Option-1 wording quoted in the
  M4 section above.
- `JOURNAL.md` L44-46: corrected in place inside the existing `[ROUND-2 CORRECTION ...]` block, with the
  original wording preserved and a new `[ROUND-3 CORRECTION, review-r2 finding M4 ...]` bracket added, per
  the round-2 precedent of bracketing rather than deleting. The JOURNAL is a living document; the
  proposal files are auditable records and are not edited in place.

**No manuscript text is affected.** The payload contains no mention of item 244, no ratio, and no
"reproduces" claim.

### Change 5 - M5: `explore245_d.py` relabelled and audited (script only)

`explore245_d.py` edited in place: the `G` header now names the finite window `N=2x+12`, and a 12-line
truncation audit is printed after the `G` block. `G(x, extra=...)` accepts an extra window width. Re-run
under the caps; output recorded byte-fresh as `explore245_d_r3_output.txt`. Every round-2 numerical value
is preserved. The round-2 output file is kept as evidence.

### Files NOT changed

`chapters/`, `bib/`, `reports/`, `MILESTONE.md`, `.claude/`, `scripts/`, `build` files: none. No git write
command was run; no branch operation; no build inside the repository. `review-r1.md`, `review-r2.md`,
`proposal-r1.md`, `proposal-r2.md`, `check245_margin.py`, `check245_margin_output.txt`,
`explore245_d_r2_output.txt`, `explore245_f_output.txt` and `_gk245/` are all untouched (the
gatekeeper's re-runs in `_gk245/` are read-only reference).

**`_r3_part1.md`, `_r3_part2.md`, `_r3_part3.md` are KEPT, not deleted.** They are the assembly SOURCE of
`proposal-r3.md`: `assemble245_r3.py` concatenates them and splices `payload_r3.tex` into the single
at-sign-delimited placeholder token the builder looks for (named in `assemble245_r3.py` as `TOKEN`). Deleting them would make the reproduction pack's `assemble245_r3.py` command
un-runnable, and a reproduction-pack step that cannot be re-run is the defect this package has already
been flagged for twice.

**No sha1 pins are recorded for the part files, deliberately.** `_r3_part3.md` contains this very
paragraph, so any pin written into it is stale the moment it is written - the self-referential-pin
defect. The parts' contract is instead enforced structurally: `assemble245_r3.py` prints each part's
byte count on every run (recorded in `assemble245_r3_output.txt`), asserts the placeholder token occurs
EXACTLY ONCE and alone on its line inside a `latex` fence, and then re-extracts the fence from the
ASSEMBLED file and asserts it is byte-identical to `payload_r3.tex` at the round-3 pin. The parts
therefore cannot drift from the deliverable silently, and the only pin that matters - the payload's -
is pinned in Change 1 and verified by two independent scripts. The parts are assembly scaffolding, not
manuscript text, and carry no claim of their own.

## Verification scripts

All scripts are in `proposals/245-b-pair-sum-analytic-proof/`. Every run below was executed with
`python -I -X utf8` under a hard timeout cap, never backgrounded, never uncapped.

| Script | Status this round | What it checks |
|---|---|---|
| `build245_payload_r3.py` | NEW, run, rc=0, stderr 0 B | Assembles the round-3 payload from `proposal-r2.md` L372-395 with `review-r2.md` L232-235 substituted; verifies the round-2 pin, that the review's before-block is byte-equal to the round-2 lines, that the delta is exactly one insertion, that the optional enrichment is ABSENT, that only lines 19-21 changed, and the backslash-survival delta |
| `payload_r3.tex` | NEW output | The canonical round-3 block, 1,710 B, sha1 `e9c291b83adff55d90a2d7d4ea2b26944117719a`, 24 lines, CR 0, no trailing LF |
| `check245_margin_r3.py` | NEW, run | Byte-exactness of the fenced block in `proposal-r3.md` against `payload_r3.tex` and an independent reassembly; margin scan; **eight positive controls** |
| `check245_runs_r3.py` | NEW, run, rc=0, stderr 0 B | Per-line longest space-free run, round-2 block versus round-3 block; the M1 margin claim made measurable |
| `check245_margin.py` | UNCHANGED, re-run | The round-2 margin scan. Still reproduces `check245_margin_output.txt` byte-identically. **Its pins are VOID for integration** (they pin the round-2 block); it is kept as round-2 evidence, not as the round-3 check |
| `explore245_d.py` | EDITED (M5), re-run rc=0, wall 2 s, stderr 0 B | Continuum density, integer-lattice algebraic tail, corrected Neumann representation, and the NEW truncation audit |
| `explore245_d_r3_output.txt` | NEW output, 3,318 B, sha1 `b8411f8a4a77d7ca581694072709c591b3d604c2` | The M5 record; diff vs round 2 is one header line plus the 12-line audit |
| `explore245_f.py` | UNCHANGED, re-run | The S2 reflection / folding / divergence block; source of the M2 and M3 statistics |
| `explore245_a.py`, `explore245_b.py`, `explore245_e.py` | UNCHANGED since round 2, all re-run rc=0, stderr 0 B | Round-1/2 evidence. Each reproduces the file named in invariant 9 EXACTLY. **Two round-1 output files are SUPERSEDED** and are NOT reproduced by the current scripts - see the note below |
| `extract245_stats_r3.py` | NEW, run, rc=0, stderr 0 B | Re-extracts the M2/M3 statistics by PARSING `explore245_f_output.txt`, so the corrected figures are reproducible without trusting prose |
| `assemble245_r3.py` | NEW, run, rc=0, stderr 0 B | Concatenates `_r3_part1/2/3.md`, splices `payload_r3.tex` at the single placeholder token, re-extracts the fence from the assembled file and asserts the pin; asserts the token occurs exactly once and alone on its line |
| `explore245_c.py` | untouched, NOT in the pack | Superseded round-1 script, already recorded as such in `proposal-r2.md`; its recorded output `explore245_c_output.txt` is EMPTY (0 B). Listed here only so that a 0-byte file in the folder is not mistaken for a failed run |

### Reproduction pack

Run from `proposals/245-b-pair-sum-analytic-proof/`. Each command is capped; none is backgrounded.

```
python -I -X utf8 build245_payload_r3.py > build245_payload_r3_output.txt
python -I -X utf8 check245_margin_r3.py > check245_margin_r3_output.txt
python -I -X utf8 check245_runs_r3.py > check245_runs_r3_output.txt
python -I -X utf8 assemble245_r3.py > assemble245_r3_output.txt
python -I -X utf8 check245_margin.py > check245_margin_rerun.txt
python -I -X utf8 explore245_d.py > explore245_d_r3_rerun.txt
python -I -X utf8 explore245_f.py > explore245_f_rerun.txt
python -I -X utf8 extract245_stats_r3.py > extract245_stats_r3_output.txt
python -I -X utf8 explore245_a.py > explore245_a_rerun.txt
python -I -X utf8 explore245_b.py > explore245_b_rerun.txt
python -I -X utf8 explore245_e.py > explore245_e_rerun.txt
```

**Expected invariant outputs** (the gatekeeper should see exactly these):

1. `build245_payload_r3_output.txt` L2: `bytes = 1688   lines = 24   sha1 = 7bdbaa896ed8da2c6e03e6c34233933f7f4c3592`.
2. Same file L15-16: `bytes = 1710   lines = 24   sha1 = e9c291b83adff55d90a2d7d4ea2b26944117719a` and
   `delta vs round 2 = 22 bytes, line count unchanged`.
3. Same file L24: `occurrences of the enrichment fragment: 0` and L25 `ABSENT, as required.`
4. Same file L28: `payload lines that CHANGED: 19, 20, 21`.
5. Same file L32: `backslashes: round-2 90 -> round-3 92  (delta 2, INSERT carries 2)`.
6. `check245_margin_r3_output.txt`: the fence block sha1 equals `e9c291b83adff55d90a2d7d4ea2b26944117719a`
   and equals `payload_r3.tex`; all eight controls `C1`-`C8` FIRE; margin verdict PASS.
6b. `check245_runs_r3_output.txt`: block maximum run 59 in BOTH blocks (line 6); lines whose run
   changed: NONE; lines whose TEXT changed: [19, 20, 21]; changed-line runs 16 / 48 / 10 with delta +0
   on each; no line over budget in either block; rc=0.
6c. `assemble245_r3_output.txt`: `BYTE-IDENTICAL to payload_r3.tex: True`; payload backslashes 92;
7. `check245_margin.py` re-run diff against `check245_margin_output.txt`: EMPTY (byte-identical), with the
   caveat that the pins it reports are VOID.
8. `explore245_d.py` re-run diff against `explore245_d_r3_output.txt`: EMPTY.
9. Re-run diffs against the NAMED recorded file - each EMPTY:

   | script | recorded file it must reproduce | bytes |
   |---|---|---|
   | `explore245_a.py` | `explore245_a_output.txt` AND `explore245_a_r2_output.txt` (these two are byte-identical to each other) | 6,893 |
   | `explore245_b.py` | `explore245_b_r2_output.txt` ONLY | 2,872 |
   | `explore245_e.py` | `explore245_e_r2_output.txt` ONLY | 389 |
   | `explore245_f.py` | `explore245_f_output.txt` | 8,884 |

   **SUPERSEDED round-1 files - a non-empty diff against these is EXPECTED, not a pack failure.**
   `explore245_b_output.txt` (2,883 B) and `explore245_e_endpoint_proof_output.txt` (389 B) are
   round-1 records. Both scripts were edited during round 2 and neither round-1 file is reproduced
   any more. The `b` edit corrected a mislabelled column header (the old line read
   `(1/2)(1-2a)cos?` and `C(a)/cos(pi a)`; the corrected line reads `C(a)/((1/2)cos(pi a))`, and the
   script carries an in-source comment recording that the old label was wrong by a factor 2). The `e`
   edit added a header line `=== endpoint identities (expected error ~1e-40 = dps floor) ===` and
   dropped a redundant duplicate sub-print; the two files are the same length (389 B) with the same
   numeric content, which is exactly why the difference is easy to miss. Both round-1 files are KEPT
   as evidence and are marked superseded here so that a re-runner who diffs against them does not
   mistake the drift for a broken pack. This was found in round 3 by auditing script/output mtimes
   rather than by a check that had been designed to find it.
10. M2 statistics recomputed from `explore245_f_output.txt` L19-L26: min |resid1| = 4.154e-66,
    max |resid1| = 5.679e-63, max |REL1| = 5.268e-61.
11. M3 statistics recomputed from `explore245_f_output.txt` L29-L31: overall max abs = 2.13e-59
    (`a=0.25`, `m=50`), per-row maxima 2.130e-59 / 0.0 / 1.220e-59.
12. M5 audit (L14-L19 of the r3 output): `dG[24]` = 5.094e-15, 2.004e-15, 6.853e-17, 2.414e-19,
    5.322e-22, 9.597e-25 at x = 3, 5, 8, 12, 16, 20; `tail/|G-1/2|` = 2.99e-11 ... 8.04e-6.
13. `extract245_stats_r3_output.txt`: S2a min |resid1| = 4.154e-66, max |resid1| = 5.679e-63,
    max |REL1| = 5.268e-61; S2b row maxima 2.13e-59 / 0.0 / 1.22e-59, OVERALL max 2.13e-59
    at a=0.25, `<= 1e-58` holds; rc=0.
14. The six pack scripts re-run this round, each `python -I -X utf8` under a hard cap,
    foreground, never backgrounded: **all six rc=0, all six stderr 0 B, all six outputs
    BYTE-IDENTICAL to their recorded files** (table below).

    | script | rc | stderr | wall | new B | recorded B | verdict |
    |---|---|---|---|---|---|---|
    | `explore245_e.py` | 0 | 0 B | 0 s | 389 | 389 | byte-identical to `explore245_e_r2_output.txt` |
    | `explore245_b.py` | 0 | 0 B | 1 s | 2,872 | 2,872 | byte-identical to `explore245_b_r2_output.txt` |
    | `check245_margin.py` | 0 | 0 B | 0 s | 2,137 | 2,137 | byte-identical (pins VOID) |
    | `explore245_a.py` | 0 | 0 B | 23 s | 6,893 | 6,893 | byte-identical to both `a` records |
    | `explore245_d.py` | 0 | 0 B | 2 s | 3,318 | 3,318 | byte-identical to `explore245_d_r3_output.txt` |
    | `explore245_f.py` | 0 | 0 B | 3 s | 8,884 | 8,884 | byte-identical to `explore245_f_output.txt` |

    `check245_margin.py` reproduces its round-2 output byte-identically from the UNCHANGED
    script, which is the point: the pack/script link is intact, and only the PINS it reports
    are VOID for integration. `explore245_d.py` reproduces `explore245_d_r3_output.txt`, not
    the round-2 file, because the script was edited for M5; the round-2 file is kept as
    evidence.

15. Live PRE pins re-verified by direct hash this round: `chapters/appH-microscopic-proofs.tex`
    sha1 `a88867eebc603ea5aae7cb15f3d041946d1433a6`, 1,389,496 B, 7,137 CRLF pairs, 0 bare LF;
    anchor occurs exactly once at byte offset 369975 / line 2595. All five values match
    `review-r2.md`, so the anchor has not drifted since the review.

**Control protocol, and a defect found and fixed in this round's own check script.** The first
draft of `check245_margin_r3.py` had controls C5-C7 *inverted*: each raised on the CORRECT
outcome, so under the protocol "a control fires when its guard catches an injected fault" they
would have reported `DID NOT FIRE` on a healthy block - and, worse, C6 as drafted asserted
`sha1(r3) == OLD_SHA1` inside a helper that was never reachable, i.e. it was dead code posing as
a control. Both defects are fixed by refactoring every assertion in `core_checks` into a named
standalone guard (`guard_bytes`, `guard_identical`, `guard_insertion`, `guard_no_enrichment`,
`guard_backslashes`, `guard_pin`, `guard_source_pin`, `guard_margin`) and having each control
feed that guard a specifically faulty input. The controls now also target ONE guard each instead
of tripping an earlier, unrelated assertion first, so a control firing proves the guard it names
has teeth. C8 was added (one line appended, `guard_identical`). The script exits non-zero unless
the margin verdict is PASS and all eight controls fired, so a vacuous guard fails the run rather
than passing silently. This is the same defect family as the `join-guard-selftest` memory note:
an untested guard is not a guard.

**The backslash-survival guard is self-calibrating.** The first draft of `build245_payload_r3.py` asserted
a hardcoded `nb3 - nb2 == 6`; the actual delta is 2, because the inserted phrase carries exactly one `\`
in `\(` and one in `\)`. The guard now counts the insertion's own backslashes
(`INSERT_BS = INSERT.count(b'\\')`) and asserts against that, so it cannot be satisfied by a wrong
constant. This is the defect class the `payload-escape-eating` memory note warns about; the guard now
fires on it rather than passing vacuously.

## Decisions Taken

**D1-D6 are carried forward from `proposal-r2.md` unchanged** (D1: Option A, continuum-density agreement
recorded as numerical agreement only with no causal clause; D2: no divergence hypothesis-class boundary
clause added to the manuscript - **this is now superseded in part by D8's M1 insertion, see below**; D3:
strengthen rather than soften the F8 wording - **partly superseded by D7**; D4:
`explore245_e_endpoint_proof_output.txt` not edited; D5: no compile attempt; D6: payload inserted as-is
from the review with no paraphrase).

**D7 (NEW, resolves the `RESEARCHER-DECISION` flag from `review-r2.md` M4). Adopt the review's Option 1:
record the item-244 alignment as an explicitly labelled inference, non-load-bearing.** Applied to BOTH
this proposal's carried-forward text AND `JOURNAL.md` L44-46, so the JOURNAL stops asserting what the
proposal denies. The wording is the review's own, quoted in the M4 section above. **Reasons:** (a) the
gatekeeper read `proposals/244-b-empty-cell-spectral-input/review-r1.md` L35 in full and found no
convention and no single `x` named; I re-read it this round and confirm that reading - the `x=3..12` range
belongs to the `a=0.25` rate sentence, and a coefficient ratio is `x`-dependent, so no single `x` is
implied either; (b) `proposal-r2.md` L254-256 already said the record states neither its `x` nor its
rounding and that inferring them would invent provenance, so the "AGREE" sentence contradicted the
package's own hedge; (c) Option 1 preserves the genuine corroboration while refusing to manufacture
provenance, which is what CLAUDE rule 7 forbids; (d) it is non-load-bearing either way, because the
refutation of the `(1/2)cos(pi a)` ansatz is convention-independent (`C(1/2,x) != 0` while
`cos(pi/2)=0`) and the manuscript payload mentions item 244 nowhere. **Alternatives rejected:** Option 2
(drop the reconciliation, keep only the convention-independent refutation) - safe but discards a real
corroboration that costs nothing to keep once labelled; Option 3 (keep "AGREE", mark it conjectured) -
reads as settled while the package's own hedge says it is not, and so reproduces the defect.

**D8 (NEW). Supersede D2's "do not add the hypothesis-class clause to the manuscript" for the one-word
qualifier, on `review-r2.md` M1.** D2 was written against `review-r1.md` L169, which held that adding the
full boundary clause "would not be the smallest accurate record". `review-r2.md` M1 finds something
different: not a boundary clause to be added, but a **hypothesis qualifier that the existing sentence
already implies and that the same paragraph's own endpoint results contradict when read unqualified**. The
review verified by scanning all of `chapters/appH-microscopic-proofs.tex` that this is the first and only
manuscript statement of the obstruction, so no surrounding text supplies the qualifier. The smallest
accurate record is therefore the 22-byte insertion, not the round-2 unqualified sentence and not the
optional enrichment sentence. D2's rejection of the *long* boundary clause stands; D2's rejection of any
qualifier does not. **The exact hypothesis class, which must travel with any quotation of the
obstruction:** the signed two-sided (bilateral) order-lattice sum
`sum_{j in Z} e^{-x} I_{a+2j}(x)` diverges for a non-integer shift `a in (0,1)`, because the reflected
orders bring in `K_nu(x) ~ (1/2) Gamma(nu) (x/2)^{-nu}`, which grows with the order at fixed `x`. It does
NOT obstruct (a) the one-sided sum `sum_{j>=0} e^{-x} I_{a+2j}(x)`, whose terms decay super-exponentially
once `2j >> x`; nor (b) integer shifts, where `sin(nu pi) = 0`, the reflection correction vanishes,
`I_{-nu} = I_nu`, and the two-sided sum collapses to the cosh/sinh identities - which is exactly why the
endpoints `a=0,1` are exactly evaluable while the two-sided route is unavailable for interior `a`.

**D9 (NEW). Correct the review's own byte count rather than echo it.** `review-r2.md` L238 calls the
insertion "21-character"; the quoted string including its separating space is 22 bytes and the measured
byte delta is +22. The phrase alone is 21.
Recorded here so the integrator's POST arithmetic uses 22 for the byte delta and the sliced
recomputation for POST (1,737 bytes inserted; POST = 1,391,233 bytes - Change 1), and so the
gatekeeper is not asked to reconcile a discrepancy that does not exist in the payload.

**D9b (NEW). Replace every estimated margin figure with a measured one.** Two figures in the
record are estimates and both are corrected here by measurement (`check245_runs_r3.py`).
(i) `review-r2.md` L238's "16 characters" is exactly the line-19 run and is correct as far as it
goes, but the block maximum is 59 at line 6 and is unchanged. (ii) My own first round-3 draft
hand-computed 39 / 14 / 10 for the three changed lines; the measured values are **16 / 48 / 10**,
each with delta +0 against the round-2 block, because the reflow did not move any token. The
48-character run is the pre-existing `K_\nu` token on line 20 of both blocks. **Alternative
rejected:** carrying the estimates forward and letting the integrator reconcile them - a margin
claim is exactly the kind of figure that must be reproducible, and an estimate presented as a
measurement is the defect the reproduction pack exists to prevent.

**D10 (NEW). Resolve M5 with a numerical window-refinement audit rather than an analytic tail bound.**
The dispatch forbids new proof content in a clerical round. An analytic bound on the `nu > N` tail of `G`
would be one. The numerical audit is the same method the pack already uses for `B` (`dB = B(2T)-B(T)`) and
answers the reviewer's actual concern - that the finite window might be creating the "no algebraic tail"
reading. It does not: the discarded tail is 5-11 orders below the measured `|G-1/2|` at every `x`. The
audit is tier-marked numerical and claims nothing more. **Alternative rejected:** deriving an analytic
tail bound - out of scope for a correction round, and it would introduce new mathematics into a round
whose entire verdict is that the mathematics is sound.

**D11 (NEW). Write a NEW check script rather than re-pointing `check245_margin.py`.** Re-pointing the
round-2 script at the round-3 block would make `check245_margin_output.txt` non-reproducible from the
shipped script - the pack/script mismatch family already flagged twice in this item's history. The old
script and its output stay live as round-2 evidence with their pins declared VOID; the new
`check245_margin_r3.py` carries the round-3 check and eight positive controls.

## Milestone assessment

**Routine. No `MILESTONE.md` trigger applies.** Round 3 introduces no new derivation, closes no critical
step, derives no clause of the Chapter 17 criterion or of the ledger's missing step, rules out no class
the manuscript currently keeps open, and changes no status, priority or completion label. It is a
clerical correction of a bounded conditional record: one 22-byte hypothesis qualifier, four record
corrections, one script relabel. This agrees with `review-r2.md` L214, which found no trigger fires
against the round-2 package either, and with L24-25's classification of the item as a bounded conditional
record with a sharper scope.

## Status-label recommendation

**None.** The critical-path list re-derived from the live sources this round (Chapter 17 and the
problem-ledger appendix) is A, B, C, D(D1), E, F, G, N - all OPEN / CRITICAL PATH / PROGRAMME
CONDITIONAL - with H, I, J OPEN / OPTIONAL. Round 3 affects no label. Problem B stays
**OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL**. The naming drift "Problem D1" (ch17 L653) versus
"Problem D: local Lorentz" (appH L3614, `sec:status-D`) is pre-existing manuscript drift, reported to the
author, not touched.

## Author decision needed

**None.** The `RESEARCHER-DECISION` flag from `review-r2.md` M4 is resolved by D7 in favour of the
NAMCG infrared derivation: the corroboration is kept, correctly labelled, and the convention-independent
refutation - which is what the manuscript actually carries - is untouched.

## Remaining open step

**Unchanged from round 2, and not advanced by this round.** To close the original target - an analytic
proof of the pair-sum lemma `S(a,x)=1/2+O(e^{-2x})` uniformly for `a in (0,1)` as `x -> infinity` - the
following is still required, in increasing order of difficulty:

1. **Analytic control of the interior-`a` coefficient.** The obstruction is now sharp about where the
   difficulty sits: the endpoint lattices are exactly summable, the continuum density is exactly 1/2 at
   leading order, and the interior case differs from both by `O(e^{-2x})` with a coefficient that is
   neither `1/2` nor `cos(pi a)/2` and that drifts with `x`. Deriving that coefficient - or proving no
   closed form exists - is the direct upstream step.
2. **A convergent two-sided representation.** The divergence is entirely attributable to the
   `(2/pi) sin(nu pi) K_nu` term. A summation method or regularisation under which the `K_nu` part cancels
   or is absorbed would open the folding route this package shows is unavailable naively. Scoped: it must
   not smuggle in a non-emergent bilateral lattice.
3. **The `1/x`-type correction to the local rate**, which converges to 2 from above.
4. **Whether the drift is `x`-dependence or lattice-`a` dependence** - lowest priority, it risks
   reframing rather than deriving.

Even with all four, the Problem B missing step additionally requires the entanglement-stationarity
condition `delta S_D=0` for allowed fixed-volume variations, the area contribution and its relation to the
*emergent* metric without presupposing it, and a specified map `g^{(0)} -> g`. None is touched here. Per
ch17 L671-676 any future DERIVED status for B is additionally gated by Problem A.

## Special instructions for the gatekeeper

**Scope of this round.** Round 3 is clerical. The mathematics was confirmed sound in round 2 and this
round reopens none of it. Do not treat the absence of new derivations as a defect.

**What must NOT be asserted.** (i) That Problem B is closed, advanced or partially discharged - it is not;
no clause of the missing step is derived. (ii) That the divergence obstruction rules out a class the
manuscript keeps open - it does not, and the M1 insertion narrows the statement rather than extending it.
(iii) That the item-244 alignment is a recorded fact - it is a labelled inference (D7). (iv) That the M5
audit is a proof - it is numerical. (v) That the margin scan substitutes for the compile-level 2pt Overfull
scan (F9), which is the integrator's.

**What to re-check.** (1) The M1 insertion is byte-exactly the review's corrected snippet: verify
`payload_r3.tex` lines 18-21 against `review-r2.md` L232-235 and the new sha1/bytes/line-count. (2) That
the optional enrichment is absent (control C4 proves the assertion fires). (3) That only payload lines
19-21 changed. (4) That the backslash delta is 2 and self-calibrating, not a hardcoded constant. (5) The
M2 and M3 statistics against `explore245_f_output.txt` L19-26 and L29-31 - I extracted them mechanically
this round, not by copying the review. (6) That the M4 wording is the review's Option 1 and is applied to
both this proposal and `JOURNAL.md`. (7) The eight positive controls `C1`-`C8` in `check245_margin_r3.py` all fire.
(8) That no file outside the proposal folder was changed. (9) **When re-running the pack, diff against
the file invariant 9 NAMES, not against the nearest same-named file.** Two round-1 records
(`explore245_b_output.txt`, `explore245_e_endpoint_proof_output.txt`) are superseded by round-2
script edits and a non-empty diff against them is expected; the `e` pair is the same length (389 B)
with the same numbers, so the drift is easy to miss. I found this in round 3 by auditing script/output
mtimes, not by a check designed to find it, and it is recorded in the verification section rather
than left for a re-runner to rediscover.

**Two corrections to the review itself, flagged rather than silently absorbed** (neither is a payload
defect): the "21-character" label (D9, measured +22 bytes), and the margin estimate of "16 characters"
for the new longest space-free run (16 is exactly the line-19 run and is correct as far as it goes; the
block maximum is 59 at line 6, unchanged, and the changed lines measure 16 / 48 / 10 with delta +0 on
each - see `check245_runs_r3_output.txt`). Both are recorded so the gatekeeper is not asked to reconcile
a discrepancy that does not exist. **One correction to my own first round-3 draft**, same category: it
hand-computed 39 / 14 / 10 for the changed lines, which was wrong; the measured values are 16 / 48 / 10
and the draft is corrected before submission rather than after review.

**Carried discrepancy, not a proposal defect.** "Problem D1" (ch17 L653) versus "Problem D: local Lorentz"
(appH L3614) is pre-existing manuscript naming drift, independently confirmed by `review-r2.md`. Reported
to the author; not touched.
