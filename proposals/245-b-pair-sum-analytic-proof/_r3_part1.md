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