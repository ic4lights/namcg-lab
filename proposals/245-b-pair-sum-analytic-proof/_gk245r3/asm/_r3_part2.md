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