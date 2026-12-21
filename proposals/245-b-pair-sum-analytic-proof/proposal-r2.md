# Proposal 245-b-pair-sum-analytic-proof, round 2

Revision round. Verdict addressed: `review-r1.md` - `ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none |
FLAGS: RESEARCHER-DECISION | PROGRESS: first | OPEN: 1/3`.

## Result

**Round 2 introduces no new physics, no new assumption and no new claim.** It closes findings F1-F8 of
`review-r1.md` (F9 is the integrator's build obligation, no action), resolves the `RESEARCHER-DECISION`
flag by adopting **Option A**, and re-pins every anchor against the live tree.

The proved partial content is **unchanged** from round 1 and is not extended:

- the endpoint identities S(0,x) = 1/2 + (1/2) e^{-2x} and S(1,x) = 1/2 - (1/2) e^{-2x} are exact
  derivations from the Bessel generating function at theta = 0, pi;
- the bilateral-divergence obstruction is rigorous, now with an exactly stated hypothesis class;
- everything interior to a in (0,1) - the rate e^{-2x} and the drift of the coefficient - remains
  **numerically resolved, not proved**.

What round 2 adds is *verification-grade correction*, all of it inside the proposal folder:

1. the reflection formula is now **actually checked** at off-default (nu, x) (round 1 shipped no such
   check anywhere - F1a);
2. the folding identity is recorded as **derived algebraically**, with the matched-truncation numerical
   closure separated from the divergent two-sided sum that round 1 conflated (F1b);
3. the a=1 multiplicity ("each twice") is checked numerically (F3);
4. the round-1 Poisson-type representation is **corrected**: the expression round 1 printed was not an
   identity, and its reported residuals were not quadrature error (F6);
5. the factor-2 question is resolved: it is a header mislabel in `explore245_b.py`, and the two
   packages are consistent once the convention and the evaluation point are aligned, though only two of
   the five item-244 ratios match exactly and the residual offset is recorded as unexplained (F7/F8, D3).

Three discrepancies were found by me and are reported although not requested: (i) the round-1
`explore245_e.py` output file is not byte-reproducible from the shipped script (cosmetic only - every
numerical value is identical); (ii) two mis-citations in the review itself (DLMF 10.27.5 vs 10.27.2;
the `explore245_a.py` L11 pointer); (iii) an arithmetic slip in the review's F3 illustration (the
multiplicity-one a=1 value is 1/4 - e^{-2x}/4, not 1/2 - e^{-2x}/4). Items (i) and (ii) are recorded
under "Research and reasoning", subsection "Self-discovered items"; (iii) where it arises, subsection 1.
A fourth, a ledger/ch17 naming discrepancy ("Problem D" vs "Problem D1"), is flagged under "Target and
status"; it is reported, not resolved.

**Problem B remains OPEN and PROGRAMME CONDITIONAL. No status, priority or completion label changes.**

Scope statement, carrying the F4 conditionality clause (this clause is in the PROPOSAL only, not in the
manuscript): any upgrade this line of work could eventually deliver is a bounded conditional positive
inside the flat-cone scalar monodromy model, CONDITIONAL on the two manuscript records appH L2296 and
L2349-2355 (frontier.yaml `caveat_recorded` on edge `B.nonblock-h2-pair-sum-analytic-proof`, live line
53); it would NOT discharge any clause of the Problem B missing step, converts nothing on Problem B's
status label, and any DERIVED status for B remains gated by Problem A (author-parked, ch17 L671-676).
The apex resolvent identification stays GATED on item 237 and is not minted (same record,
`why_not_the_alternates` clause (vi), live line 52). Round 2 changes none of this: it corrects the
verification pack and the manuscript wording of what is already recorded.

## Target and status

- **Problem:** B, replica Ward identity. Ledger section `\section{Problem B: replica Ward identity}`,
  `\label{sec:status-B}` (appH L2199-2200).
- **Edge:** `B.nonblock-h2-pair-sum-analytic-proof`, chain 3, rank 10 (frontier.yaml L47).
- **Ledger label, quoted live from appH L2202-2205:** "Status: OPEN. Priority: CRITICAL PATH.
  Completion: PROGRAMME CONDITIONAL. The first-law identity is established, but the stationarity
  condition for the tensor block is not derived."
- **ch17 agreement, live L123:** "\emph{CRITICAL PATH; OPEN.} The fixed-algebra first-law identity is
  established, but not the required stationarity."
- **Original target (frontier.yaml L49, quoting review-244-r2 L36):** "an analytic proof of the
  pair-sum lemma S(a,x) = 1/2 + O(e^{-2x}) (Poisson summation on the lattice of Bessel orders, or an
  equivalent uniform asymptotic), which would upgrade the conditional D(x) = n + O(e^{-2x}) and the
  C_ray convergence to derived status."
- **Missing step (appH L2225-2234, read in full):** derive from the microscopic dynamics the
  entanglement-stationarity condition delta S_D = 0 for the allowed fixed-volume variations; establish
  the area contribution and its relation to the *emergent* metric without presupposing that metric or
  the fluctuation split of Chapter 5; and supply a specified map between g^(0) and the emergent metric.
- **Closure criterion (ch17 L134-137):** fixed-volume variations of the tensor (non-conformal) block
  from the microscopic action, a specified map g^(0) -> g, and no use of an already-existing metric.
  "A conformal-only derivation is a sub-case and leaves B OPEN."
- **Classification: PROGRAMME CONDITIONAL.** This package is a verification revision of a bounded
  conditional positive; it derives no clause of the missing step and closes nothing.

**Discrepancy flagged, not silently resolved.** The standing instruction and ch17 L653 name "Problem
D1", while the ledger appendix section is titled "Problem D: local Lorentz" (appH L3614) with its label
at L3618. The two sources also differ in ordering: ch17 L650-669 sequences D1, C, F, N, B, G and
explicitly does NOT sequence A and E (L671-676), whereas the ledger marks A (L16), C (L3382), D
(L3618), E (L4662), F (L4915), G (L6152) and N (L6798) all "CRITICAL PATH", with H (L6363), I
(L6489-6490) and J (L6634) OPTIONAL. I report both readings; neither affects this package, whose target
is B under either reading.

**Critical-path list re-derived from the live sources this round** (not copied): A, B, C, D(D1), E, F,
G, N are OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL; H, I, J are OPEN / OPTIONAL. This matches the
stated set A, B, C, D1, E, F, G-derived, N.

## Source reading

**digest + targeted reads.** I did not rely on `scratch/digest.md` for any anchor: every anchor below
was re-pinned by byte hash against the live file this round. Files read IN FULL this round:
`CLAUDE.md`, `.claude/agents/researcher.md`, `proposals/245-b-pair-sum-analytic-proof/review-r1.md`
(182 lines), `proposal-r1.md` (348 lines), `JOURNAL.md` (57 lines), and the five verification scripts
`explore245_a.py`, `_b.py`, `_d.py`, `_e.py` plus their round-1 outputs. Targeted reads: appH
L2199-2206 (Problem B ledger label), L2225-2238 (Missing step), L2585-2600 (insertion site and anchor),
L12-20 / L3378-3386 / L3614-3622 / L4658-4666 / L4911-4919 / L6148-6156 / L6359-6367 / L6485-6493 /
L6630-6638 / L6794-6802 (every ledger label block); ch17 L119-137 (Problem B criterion), L645-678
(critical-path order and gating); `reports/graph/frontier.yaml` L47-56 (the edge record, read in full);
`proposals/244-b-empty-cell-spectral-input/review-r1.md` L25-44 (the cos(pi a) refutation at L35).
No file was unreadable. No full scan was performed or claimed (rule 5 of the dispatch: a targeted
derivation package, no full scan).

**Anchor re-pin (live, this round).** `chapters/appH-microscopic-proofs.tex`: sha1
`a88867eebc603ea5aae7cb15f3d041946d1433a6`, 1,389,496 bytes, 7,137 CRLF terminators, 0 bare LF. The
anchor string `\paragraph{Which first law is established (conditional; not closure).}` occurs
**exactly once**, at byte offset 369975, line 2595. This matches the record in `review-r1.md` L177.

## Research and reasoning

### 1. Endpoint identities (established; unchanged)

The generating function e^{x cos theta} = sum_{n in Z} I_n(x) e^{i n theta} at theta = 0 and theta = pi
gives cosh x = sum_{m in Z} I_{2m}(x) and sinh x = sum_{m in Z} I_{2m+1}(x). At a = 0 the offset lattice
is the even orders with the positive ones doubled, so S(0,x) = e^{-x} cosh x = 1/2 + (1/2) e^{-2x}; at
a = 1 the two progressions {1+2j} and {(2-1)+2j} **coincide**, so each odd order enters twice and
S(1,x) = 2 e^{-x} sum_{m>=0} I_{2m+1}(x) = e^{-x} sinh x = 1/2 - (1/2) e^{-2x}. Both are exact for all
x > 0. Verified at the dps floor in `explore245_e.py` and, for the multiplicity, in
`explore245_f.py` S3.

**F3 correction.** Read with multiplicity ONE the same a=1 lattice gives e^{-x} sum_{m>=0} I_{2m+1}(x)
= (1/2) e^{-x} sinh x = 1/4 - (1/4) e^{-2x}, which is NOT the endpoint value. `explore245_f.py` S3
confirms: S(1,x) - (1/2 - e^{-2x}/2) = -2.3e-61, -1.2e-61, +1.6e-61 at x = 3, 6, 10 (dps=60), while the
multiplicity-one reading differs from S(1,x) by -0.2494, -0.25, -0.25. Note that `review-r1.md` F3
illustrated the multiplicity-one value as "1/2 - e^{-2x}/4"; the correct value is 1/4 - e^{-2x}/4. The
finding's substance - that the round-1 prose was incomplete and contradicted its own display - is
unaffected.

### 2. The folding identity: derived algebraically (F1b)

Define, for a in (0,1), x > 0 and J in N:

    P(J) = sum_{j=0}^{J} e^{-x} I_{a+2j}(x)
    Q(J) = sum_{m=1}^{J} e^{-x} I_{2m-a}(x)
    T(J) = sum_{j=-J}^{J} e^{-x} I_{a+2j}(x)
    K(J) = sum_{m=1}^{J} e^{-x} K_{2m-a}(x)
    S_J  = P(J) + Q(J+1)          (the NAMCG pair-sum truncation)

Step (i). For j = -m < 0 the order is a - 2m = -(2m-a). Since a in (0,1), 2m-a is NOT an integer, so
the reflection formula applies (DLMF **10.27.2**, section 10.27 "Connection Formulas"):

    I_{-nu}(z) = I_nu(z) + (2/pi) sin(nu pi) K_nu(z),     nu not in Z,  |arg z| < pi.

With nu = 2m-a this gives I_{a-2m} = I_{2m-a} + (2/pi) sin((2m-a) pi) K_{2m-a}.

Step (ii). sin((2m-a) pi) = sin(2m pi - a pi) = sin(-a pi) = -sin(a pi), because 2m pi is a full period.
Hence I_{a-2m} = I_{2m-a} - (2/pi) sin(a pi) K_{2m-a}, and summing over m = 1..J:

    T(J) = P(J) + Q(J) - (2/pi) sin(a pi) K(J).            (*)

Step (iii). Since S_J = P(J) + Q(J) + e^{-x} I_{2(J+1)-a}(x), identity (*) gives, for EVERY finite J,

    T(J) + (2/pi) sin(a pi) K(J) - S_J + e^{-x} I_{2(J+1)-a}(x) = 0.    (**)

**(**) is an identity between finite sums. No convergence is involved and nothing is proved about
J -> infinity.** Passing to the limit is a different statement: T(J) and K(J) each diverge for
non-integer a, so the "formal" relation S = T_a + (2/pi) sin(a pi) Ksum is a difference of two divergent
series and is not a proof route. Round 1 conflated the two; the corrected manuscript snippet and this
proposal keep them apart.

Numerical status, all in `explore245_f.py` S2 (dps=60):

- S2a, term-wise reflection at the reflected orders a-2m, m = 1..8: absolute residuals 8.0e-66 to
  5.7e-63, relative residuals <= 5.3e-61. The folded form (using sin((2m-a)pi) = -sin(a pi)) agrees.
- S2b, sign constancy sin((2m-a)pi) + sin(a pi) = 0 at a = 0.25, 0.5, 0.9 and m = 1,2,3,7,50: at the
  dps floor (<= 1.2e-59).
- S2c, MATCHED truncation at J = 2 and J = 4 (both sides cut at the same J, J <= x/2 so no term is
  large): residuals 3.9e-62, -1.2e-62, 2.2e-62. This is the only regime in which the folding identity
  is a genuine numerical check, and it now is one.
- S2d, matched J = 400 (the round-1 setting): |T + corr - S_J| = 6.3622e+1429, but the RELATIVE
  residual is 7.71e-59. The two sides are ~4.13e+1487, so the absolute value is rounding at the
  magnitude of the terms. `explore245_a.py` prints only the absolute value in its "T+corr-S" column;
  that column is cancellation noise and confirms nothing. This is exactly finding F1b.
- S2e, divergence: |T(J)| = 0.464, 0.499, 0.497, 7.28e+9, 1.14e+44, 5.36e+131, 5.11e+345, 7.44e+850 at
  J = 2, 4, 8, 16, 32, 64, 128, 256 (each computed fresh; accumulating from j = -256 loses the growth
  signal once the running sum exceeds the working precision relative to later terms). The individual
  reflected terms e^{-x}|I_{a-2m}| run 0.0031 (m=8) to 7.44e+850 (m=256) at x = 8.

### 3. The divergence obstruction and its exact hypothesis class

The obstruction is: the **signed two-sided** Bessel series sum_{j in Z} e^{-x} I_{a+2j}(x) with a
**non-integer shift** a in (0,1) diverges, because the reflection correction (2/pi) sin(nu pi) K_nu(x)
carries K_nu(x) ~ (1/2) Gamma(nu) (x/2)^{-nu}, which GROWS like Gamma(nu) for large order at fixed x.
The terms therefore do not tend to zero (S2e above).

What it does **not** obstruct, and what no future quotation of the manuscript sentence may extend it to:

- the **one-sided** sum sum_{j>=0} e^{-x} I_{a+2j}(x), whose orders grow and whose terms decay
  super-exponentially once 2j >> x;
- **integer** shifts a in Z, where sin(nu pi) = 0, the reflection correction vanishes, I_{-nu} = I_nu,
  and the two-sided sum collapses to the published cosh/sinh identities. This is precisely why the
  endpoints a = 0, 1 are exactly evaluable while the two-sided route is unavailable for interior a.

`review-r1.md` L169 asks that this boundary be carried; it is carried here and in the frontier record.
Per the review's own note, adding the boundary clause to the manuscript paragraph "would not be the
smallest accurate record", so it is NOT added there (Decision D2 below).

### 4. The corrected Poisson-type representation (F6)

Round 1's `explore245_d.py` printed the residual of

    A(nu,x) - I_nu(x) - (sin(nu pi)/pi) K_nu(x),   A(nu,x) = (1/pi) Int_0^pi e^{x cos th} cos(nu th) dth,

and reported -9.86e-5, -7.41e-6, -0.103 as though they were quadrature error. They are not: that
expression is NOT an identity. The correct representation is

    I_nu(x) = A(nu,x) - (sin(nu pi)/pi) B(nu,x),    B(nu,x) = Int_0^inf e^{-x cosh t - nu t} dt,

and B is NOT K_nu: K_nu(x) = Int_0^inf e^{-x cosh t} cosh(nu t) dt carries cosh(nu t), not e^{-nu t}.
With B the residual is 0.0 at dps=40 in all three round-1 cases, and the round-1 residuals reproduce
exactly (-9.8591e-5, -7.4106e-6, -0.10335), which confirms the defect was a mis-stated identity rather
than quadrature error.

The t-integral is cut at T with the analytic tail bound

    Int_T^inf e^{-x cosh t - nu t} dt  <=  e^{-x cosh T - nu T} / nu      (nu > 0, cosh increasing),

printed alongside each case (5.3e-439, 6.4e-260, 5.4e-441) and audited by recomputing at 2T
(dB = 0.0 in all three).

Operational note for the reproduction pack: `mp.quad` with an INFINITE endpoint hangs at high dps in
this environment. Two round-2 prototype runs were auto-backgrounded by the harness and had to be
killed; every integral in the pack now uses finite limits plus the tail bound above and completes in
well under a second.

### 5. The factor-2 reconciliation with item-244 (F7/F8), resolved decisively

The round-1 `explore245_b.py` header named SIX columns for the FIVE values printed, including a
spurious "(1/2)(1-2a)cos?" column that is never computed, and labelled the last one `C(a)/cos(pi a)`.
The code computes `C/hcos` with `hcos = cos(pi a)/2`, so the column is
C(a)/((1/2)cos(pi a)) = 2 C(a)/cos(pi a). Fixed in place.

The identification is confirmed independently against the review itself: `review-r1.md` halved that
column at x = 16 and quoted 0.471 / 0.426 / 0.318 / 0.621 / 0.503 at a = 0.1 / 0.25 / 0.4 / 0.6 / 0.9.
My recomputation of C(a,16)/cos(pi a) gives 0.471110 / 0.426087 / 0.318381 / 0.620839 / 0.503185 - an
exact match to the review's three digits. **The factor 2 is a header mislabel, not a physical
discrepancy.**

The item-244 r1 record (`proposals/244-b-empty-cell-spectral-input/review-r1.md` L35) lists ratios
0.465, 0.371, 0.184, 0.676, 0.505 at a = 0.07, 0.25, 0.4, 0.61, 0.9, from a 50-digit run at x = 3..12,
and states neither its convention nor its x. A grid over x in {3, 5, 16} under the C/cos(pi a)
convention gives:

    a       x=3        x=5        x=16       item-244 r1 record
    0.07    0.454116   0.463896   0.479451   0.465
    0.25    0.336732   0.370894   0.426087   0.371
    0.4     0.101693   0.183998   0.318381   0.184
    0.61    0.731474   0.684256   0.606322   0.676
    0.9     0.506899   0.505504   0.503185   0.505

At x = 5 the recorded 0.371 and 0.184 are reproduced EXACTLY (0.370894, 0.183998); 0.465 and 0.505
match to <= 0.3%; 0.676 is 1.2% from the x=5 value 0.684. So the two packages AGREE once the
convention and x are aligned. The residual offset at a = 0.61 is NOT explained - the record states
neither its x nor its rounding - and is recorded as unexplained rather than reverse-engineered, since
inferring them would be inventing provenance. It is not load-bearing.

This STRENGTHENS the F8 wording rather than softening it (Decision D3): the two packages are
consistent, and the refutation of C = (1/2)cos(pi a) stands on its own numerical content under either
convention and any x - C(1/2, 16) = -0.0491 != 0 while cos(pi/2) = 0 (the divisor evaluates to
4.1e-72 at dps=70), so C is not proportional to cos(pi a). This is the numerical content of the
manuscript clause "it is not (1/2)cos(pi a), which vanishes at a=1/2 while the measured coefficient does
not".

The F8 attribution is corrected: the source of the refutation is item-244 **review-r1.md L35**, not
"item-244 r2" as `JOURNAL.md` L37 said (round-1 numbering L27).

### 6. Self-discovered items (reported, not requested)

**(i) The round-1 `explore245_e.py` output file is not reproducible from the shipped script.**
Both output files are 389 bytes but have DIFFERENT sha1 (`92de2d340227ce3abbe4f7a75d2be35bfe5e7ec8`
vs `63acd1e8f7782ac7c2520f6cbcb1b9c8e882b180`). The round-1 file
`explore245_e_endpoint_proof_output.txt` carries the fragment `S0-e^-x cosh x=` on three lines that the
shipped script does not contain, and no header line; the round-2 file `explore245_e_r2_output.txt`
carries the header line `=== endpoint identities (expected error ~1e-40 = dps floor) ===` and no such
fragment. Every numerical value is identical (cosh-sum / sinh-sum errors 1.84e-40, 0.0, 2.94e-39, 0.0,
0.0, 0.0; S0 errors 1.15e-41, -1.15e-41, -2.3e-41; S1 errors -5.74e-42, -5.74e-42, -2.87e-41).
Diagnosis: the round-1 output was written by an earlier version of the print statements and was not
regenerated after a cosmetic edit. This is the same family as finding F1 (pack/script mismatch) and the
review did not flag it. The round-2 file IS byte-reproducible from the shipped script. Round 2 changed
only the L11-17 comment of `explore245_e.py`, so the numerical output is unchanged.

**(ii) Two mis-citations in `review-r1.md`.** Neither affects the substance of any finding.
- The review cites "DLMF 10.27.5" for the reflection formula. Re-checked live against
  `dlmf.nist.gov/10.27` on 2026-12-21: section 10.27 is titled "Connection Formulas", the formula
  I_{-nu}(z) = I_nu(z) + (2/pi) sin(nu pi) K_nu(z) is **10.27.2** (A&S 9.6.2), and 10.27.5 is the
  integer-order limit K_n(z) = (-1)^{n-1}/2 (dI_nu/dz|_{nu=n} + dI_nu/dz|_{nu=-n}). Numbering slip.
- Finding F3 says "`explore245_a.py` L11 has the same terseness". `explore245_a.py` L11 is
  `mp.mp.dps = 60`. The terse a=1 comment the finding means is at `explore245_e.py` L11.

### Finding-by-finding closure (F1-F9)

| # | Finding (review-r1) | Action taken in round 2 | Where |
|---|---|---|---|
| F1a | No reflection check exists anywhere in the pack, though the journal claims one | New checks at six off-default (nu,x) including (2.71, 60); relative residuals <= 1.1e-61 at dps=60; DLMF number corrected to 10.27.2 | `explore245_f.py` S1; output L1-12 |
| F1b | "T+corr-S" column compares two divergent series at mismatched J and confirms nothing | Folding identity recorded as DERIVED ALGEBRAICALLY (steps (i)-(iii) above); term-wise, sign-constancy, matched-truncation (J=2,4) and matched-J=400 RELATIVE checks added; divergence exhibited with fresh partial sums | `explore245_f.py` S2a-S2e; ROUND-2 NOTE added to the `explore245_a.py` header L7-16 and above the print site L94-96; output L14-69 |
| F1c | `JOURNAL.md` L17 claims a reflection verification that never ran | Bracketed round-2 correction preserving the original line; records that no round-1 script contains the check and gives the new verification | `JOURNAL.md` L17 (original kept) + L18-27 (correction) |
| F2 | Three numerically-classified facts asserted unconditionally, plus one causal clause the package itself classifies as unproved AND that its own a=0 result contradicts | All three re-anchored to their tier ("the numerics resolve the same rate"; "The leading half agrees with the continuum density ... which the numerics likewise resolve"); the causal clause DROPPED (Option A). The review's contradiction argument is recorded: at a=0 the lattice DOES contain nu=0 yet S(0,x) is purely exponential, so presence of nu=0 does not determine the tail. The integer-lattice tail stays unconditional (it is rigorous). | Corrected snippet; `JOURNAL.md` L57-58 (original kept) + L59-66 (correction); D1 below |
| F3 | "a=1 the odd orders" omits that each odd order enters TWICE | Snippet wording "the odd orders, each twice"; `explore245_e.py` L11 comment expanded; numerical multiplicity check at x=3,6,10 | Corrected snippet; `explore245_e.py` L11-17; `explore245_f.py` S3 |
| F4 | Conditionality on appH L2296 / L2349-2355 and the item-237 gate not carried | ONE clause added to the PROPOSAL scope statement only, quoting the frontier record; NOT added to the manuscript | "Result" section, scope paragraph |
| F5 | Closer duplicates the standing critical-problem list | The snippet's scoped closer names only the stationarity, the area response and the map of the Problem B missing step; no fixed list repeated | Corrected snippet, final sentence |
| F6 | `explore245_d.py` L33-39 prints a false identity | Block corrected in place to the B(nu,x) form with finite limits, an analytic tail bound and a 2T truncation audit; round-1 residuals reproduced exactly, proving the defect was the identity, not the quadrature | `explore245_d.py` L31-58; `explore245_d_r2_output.txt` L15-30 |
| F7 | `explore245_b.py` L52 header mislabels the last column by a factor 2 | Header corrected to `C(a)/((1/2)cos(pi a))`; the spurious sixth column name removed; reconciliation grid added; the round-1 output diff is the header line ONLY | `explore245_b.py` L52-57; `explore245_b_r2_output.txt` L35; `explore245_f.py` S4 |
| F8 | Refutation attributed to "item-244 r2" | Attribution corrected to item-244 review-r1.md L35; wording STRENGTHENED (the packages agree once convention and x are aligned), with the a=0.61 offset recorded as unexplained | `JOURNAL.md` L37-38 (original kept) + L39-48 (correction); `explore245_f.py` S4 |
| F9 | Integrator must run `build_check.py` | No action by me. I performed NO compile: an out-of-repo probe build was denied by the permission system and was not bypassed. A bounded textual margin scan is supplied instead | `check245_margin.py`, `check245_margin_output.txt` |
## Claim classification

| # | Claim | Class | Where |
|---|---|---|---|
| C1 | `S(0,x) = e^{-x}cosh x = 1/2 + (1/2)e^{-2x}` and `S(1,x) = e^{-x}sinh x = 1/2 - (1/2)e^{-2x}` for all `x>0`, `a=0` / `a=1` | **established derivation** | generating function at theta=0,pi; snippet display; `explore245_e.py`, `explore245_f.py` S3 |
| C2 | Reflection formula `I_{-nu}=I_nu+(2/pi)sin(nu pi)K_nu` for non-integer nu | **established** (DLMF 10.27.2) | record re-verified live 2026-12-21; `explore245_f.py` S1, S2a |
| C3 | The folding identity `T(J)+(2/pi)sin(a pi)K(J)-S_J+e^{-x}I_{2(J+1)-a}(x)=0` for every finite J | **established derivation** (algebraic, C1+C2) | steps (i)-(iii) above; matched truncation `explore245_f.py` S2c |
| C4 | The signed two-sided Bessel sum `sum_{j in Z} e^{-x}I_{a+2j}(x)` diverges for non-integer `a` | **established** (term growth via `K_nu ~ (1/2)Gamma(nu)(x/2)^{-nu}`) | `explore245_f.py` S2e; hypothesis class in "Research and reasoning" 3 |
| C5 | The interior rate is `e^{-2x}` and the coefficient drifts with x | **numerical, unresolved analytically** | `explore245_b.py`, `explore245_f.py` S4; snippet says "the numerics resolve the same rate" |
| C6 | `C(a)` is not `(1/2)cos(pi a)`, which vanishes at `a=1/2` while the measured coefficient does not | **numerical** (C(1/2,16) = -0.049 != 0 against cos(pi/2) = 4e-72 at dps=70) | `explore245_f.py` S4 |
| C7 | The continuum density `Int_0^inf e^{-x}I_nu(x)dnu` carries no algebraic tail | **numerical** (G-1/2 -> -1.19e-19 at x=20) | `explore245_d.py` |
| C8 | The integer-order one-sided lattice carries an algebraic tail `e^{-x}I_0(x) ~ (2 pi x)^{-1/2}` | **established asymptotics** (DLMF large-argument); numerically `sqrt(x)(S_int-1/2) -> 0.20` | snippet; `explore245_d.py` |
| C9 | "The leading half agrees with the continuum density ... the numerics likewise resolve without an algebraic tail" | **numerical agreement, no causal claim** | snippet; the causal mechanism is DROPPED (F2 / Option A) |
| C10 | The corrected representation `I_nu = A - (sin(nu pi)/pi)B` with `B=Int_0^inf e^{-x cosh t - nu t}dt` | **established identity** (residual 0.0 at dps=40 in three cases) | `explore245_d.py` L31-58 |
| C11 | The analytic tail bound `Int_T^inf e^{-x cosh t - nu t}dt <= e^{-x cosh T - nu T}/nu` for nu>0 | **established** (cosh increasing on [0,inf)) | `explore245_d.py` |
| C12 | The item-244 and item-245 coefficient ratios AGREE under the `C/cos(pi a)` convention near x=5 | **conditional** on the un-recorded x of the item-244 run; the a=0.61 offset is unexplained | `explore245_f.py` S4; "Research and reasoning" 5 |
| C13 | No clause of the Problem B missing step, the area response, or the g^(0) -> g map is supplied | **established** (this is a scope statement about the package, not a claim about B) | snippet closer; "Result" |

## Proposed changes

One file changes: `chapters/appH-microscopic-proofs.tex`. One paragraph is inserted. No existing
equation, sentence, label or status is removed, replaced or narrowed.

### Change 1 (the only manuscript change): insert the corrected paragraph

**File:** `chapters/appH-microscopic-proofs.tex` (sha1 `a88867eebc603ea5aae7cb15f3d041946d1433a6`,
1,389,496 bytes, 7,137 CRLF, pinned live this round).

**Anchor, quoted exactly and confirmed to occur ONCE** (byte offset 369975, line 2595):

    \paragraph{Which first law is established (conditional; not closure).}

**Insertion rule.** Insert the payload AFTER the blank line 2594 and BEFORE the anchor line 2595, i.e.
between the end of the preceding block and the anchor. The paragraph immediately preceding the insertion
site is the item-244 closer, whose last two lines (appH L2592-2593) read

    Problem~B remains open and
    PROGRAMME CONDITIONAL.

followed by a blank line 2594. Both stay untouched. The anchor paragraph and everything after it stay
untouched. This is a pure insertion: nothing is deleted, nothing is reworded, and the new paragraph does
not claim to replace or supersede the anchor it precedes.

**Byte-exactness.** The payload is copied BYTE-FOR-BYTE from `review-r1.md` lines 143-166 (the content
of the fenced `latex` block whose delimiters are at L142 and L167): **1688 bytes, 24 lines,
sha1 `7bdbaa896ed8da2c6e03e6c34233933f7f4c3592`, no CR (0x0d) byte, does not end with LF.** `review-r1.md`
is LF-only, so the payload must be re-normalized to CRLF on insertion, per the repository convention
(`.tex` files use CRLF); the integrator normalizes EOL. `check245_margin.py` verifies all four
byte facts and the fence delimiters against the review file itself, so the gatekeeper can re-run the
exactness check mechanically rather than eyeballing the paragraph.

**No label check is required:** the payload contains no `\ref`, `\eqref`, `\label` or `\cite`
(`check245_margin.py` section 4, `contains ref/eqref/label/cite: False`). Every macro it uses
(`Gamma, cos, cosh, in, infty, int, mathbb, mathrm, nu, paragraph, pi, qquad, sim, sinh, sum, tfrac,
theta, to`) is covered by the `amsmath, amssymb, mathtools` loaded in `namcg-book7.tex`.

**Right margin.** The longest inline math chunk is 55 characters and the longest space-free run 59,
against a conservative budget of 65 characters. The budget is derived in the script header from the live
preamble: `namcg-book7.tex` L3-11 gives `paperwidth=7in, inner=0.9in, outer=0.45in, bindingoffset=0.0in`,
so `\textwidth` = 7 - 0.9 - 0.45 = 5.65in = 406.8pt at 11pt/lmodern; the payload carries one `equation`
environment with `\qquad` between its two branches and no other display. `check245_margin.py` returns
PASS on length alone. **This is a textual scan, not a compile.** No Overfull \hbox scan was run and none may be claimed:
an out-of-repo probe build was DENIED by the permission system and was not bypassed. The compile-level
2pt scan (`python scripts/build_check.py`) is the integrator's F9 obligation.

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
route is not available: the reflected orders \(a+2j\), \(j\to-\infty\), bring in
\(K_\nu(x)\sim\tfrac12\Gamma(\nu)(x/2)^{-\nu}\), which grows for large order, so the signed
two-sided Bessel sum diverges and the one-sided structure is essential. An analytic proof for
interior \(a\) remains open; this paragraph supplies no clause of the stationarity, the area
response or the map of the Problem~B missing step, and the pair-sum lemma remains a
numerically-resolved input there.
```


### Stale passages elsewhere, and what they now say

| Location | Round-1 text | Round-2 status |
|---|---|---|
| `JOURNAL.md` L17 | "Reflection I_{-nu}=I_nu+(2/pi) sin(nu pi) K_nu verified exact (residual 0.0)." | FALSE AS WRITTEN. Kept verbatim for audit; a bracketed ROUND-2 CORRECTION block (L18-27) records that no round-1 script contains any reflection check, that the review's "explore245_a.py L11" pointer is itself a mis-citation, that the DLMF number is 10.27.2 not 10.27.5, and where the check now lives. |
| `JOURNAL.md` L37-38 | "Reproduces item-244 r2 refutation." | Wrong source. Kept; bracketed correction (L39-48) attributes it to item-244 `review-r1.md` L35 and resolves the factor 2. |
| `JOURNAL.md` L57-58 | "The offset lattice a>0 lacks nu=0, so it matches the continuum to exponentially small error. This is the structural mechanism..." | Not established. Kept; bracketed correction (L59-66) records that the causality is a mechanism conjecture and is the clause the corrected snippet drops. |
| `explore245_b.py` L52-57 | header named six columns for five values, mislabelled the last by 2 | Corrected in place. Round-2 output differs from round 1 at the header line ONLY. |
| `explore245_d.py` L31-58 | printed `A - I_nu - (sin(nu pi)/pi)K_nu` residuals as quadrature error | Corrected in place to the `B` form with tail bound and 2T audit; the round-1 residuals are still printed, labelled "NOT an identity". |
| `explore245_e.py` L11-17 | terse a=1 comment | Expanded with the multiplicity statement and the multiplicity-one value. |
| `explore245_a.py` L7-16, L94-96 | "T+corr-S" column presented without caveat | Caveat added at the header and at the print site; the column is still printed, now explicitly labelled cancellation noise. |
| `explore245_e_endpoint_proof_output.txt` | not reproducible from the shipped script | NOT edited (it is round-1 evidence). Superseded by `explore245_e_r2_output.txt`, which IS reproducible. Reported under self-discovered items. |
| `proposal-r1.md` L120 | "`C(a)/cos(pi a)` is non-constant (0.94->1.01)" - quotes the MISLABELLED column (F7) | Superseded, not edited. The corrected quote is: the column is `C(a)/((1/2)cos(pi a))`, non-constant 0.942->1.006 across a=0.1..0.9 at x=16, i.e. `C(a)/cos(pi a)` is non-constant 0.471->0.503. Both readings give a non-constant ratio; only the factor 2 changes. Source: `explore245_f_output.txt` L86-96. |
| `proposal-r1.md` L121 | "This independently reproduces the item-244 **r2** refutation." (F8) | Superseded, not edited. Corrected: the source is item-244 `review-r1.md` L35, and `review-r2.md` contains no such refutation (its L28 Observation says only that C(a) "is smooth at moderate x and can pass near zero for some a" and closes "No required action"). See D3 for the wording deviation. |
| `proposal-r1.md` L242 | script table lists "reflection exact" for `explore245_a.py`, which contains no reflection check (F1a) | Superseded, not edited. The corrected table is in this file under "Verification scripts"; the reflection check lives in `explore245_f.py` S1. |
| `proposal-r1.md` L244 | script table lists "representation check" for `explore245_d.py` without noting the identity was false (F6) | Superseded, not edited. Corrected row above. |
| `proposal-r1.md` L255-257 | reproduction pack states "reflection residual `0.0`" for `explore245_a.py` (F1a, blocking) | Superseded, not edited. The corrected reproduction pack is in this file; the invariant is now RELATIVE residual <= 1e-60 at dps=60 at six off-default (nu,x), because the ABSOLUTE residual scales with the term magnitude. |
| `proposal-r1.md` L341 | gatekeeper instruction to re-check the refutation "against the item-244 r2 record" (F8) | Superseded, not edited. Corrected instruction is item 4 of "Special instructions for the gatekeeper" below. |
| `proposal-r1.md`, `review-r1.md` | - | NOT edited in place. `proposal-r2.md` is a new file. |

**What is NOT changed, deliberately.** The manuscript paragraph does not gain the divergence
hypothesis-class boundary clause: `review-r1.md` L169 records that adding it "is not required, and
adding it would not be the smallest accurate record". The clause is carried in the proposal (section 3
above) and in the frontier record. The paragraph also does not repeat any fixed critical-problem list
(F5), and it does not mention Problem A, the apex resolvent or item 237 (those belong in the frontier
record, not in this paragraph).

## Verification scripts

All under `proposals/245-b-pair-sum-analytic-proof/`. Every run below was executed with a hard 300 s
Bash timeout, `python -I -X utf8`, in the foreground, and completed in well under a second each. No run
was backgrounded. Two round-2 PROTOTYPE runs were auto-backgrounded by the harness (mpmath infinite-endpoint
`mp.quad` hang) and were killed with `taskkill`; they produced no output and are not part of the pack.

| Script | New / edited / re-run | What it checks | Output file |
|---|---|---|---|
| `explore245_f.py` | **NEW** (round 2) | S1 reflection at six off-default (nu,x); S2a term-wise reflection m=1..8; S2b sign constancy; S2c matched truncation J=2,4; S2d matched J=400 RELATIVE; S2e divergence, fresh partial sums; S3 a=1 multiplicity; S4 factor-2 table + item-244 reconciliation grid | `explore245_f_output.txt` (120 lines) |
| `check245_margin.py` | **NEW** (round 2) | byte-exactness of the payload vs review-r1 L143-166; inline-math chunk lengths; space-free runs; macro coverage; absence of ref/eqref/label/cite | `check245_margin_output.txt` |
| `explore245_d.py` | **EDITED** in place (39 -> 58 lines) | G(x) continuum density; integer-lattice algebraic tail; CORRECTED representation residual + tail bound + 2T audit + round-1 form labelled "NOT an identity" | `explore245_d_r2_output.txt` |
| `explore245_b.py` | **EDITED** in place | rate -> 2; coefficient C(a); corrected column header | `explore245_b_r2_output.txt` |
| `explore245_e.py` | **EDITED** in place (comment only, L11-17) | endpoint identities; a=1 multiplicity | `explore245_e_r2_output.txt` |
| `explore245_a.py` | **EDITED** in place (comments only, L7-16, L94) | endpoints; folding; bilateral divergence | `explore245_a_r2_output.txt` |
| `explore245_c.py` | untouched | superseded round-1 script, NOT in the reproduction pack | `explore245_c_output.txt` (empty) |
| `JOURNAL.md` | **EDITED** (57 -> 85 lines) | audit trail; three bracketed ROUND-2 CORRECTION blocks | - |

Script diffs of the round-2 outputs against the round-1 outputs: `explore245_a` **byte-identical**
(6893 B both, sha1 equal - the round-2 edits to that file are comment-only); `explore245_b` differs at
the header line ONLY; `explore245_d` differs only in the representation block (the G(x) and
integer-lattice blocks are byte-identical); `explore245_e` differs from the round-1 file as recorded
under self-discovered items (i) - the round-2 edit is comment-only, and the difference is a stale
round-1 output, not a change in this round's run.

**Fresh full re-run, 2026-12-21, after the proposal was written.** All six scripts were re-executed
foreground under a 600 s cap with `python -I -X utf8` and every one exited 0 with empty stderr. Each
output was `diff`ed against its recorded file and ALL SIX ARE BYTE-IDENTICAL: `explore245_f` (8884 B),
`check245_margin` (2137 B), `explore245_d` (2089 B), `explore245_b` (2872 B), `explore245_e` (389 B),
`explore245_a` (6893 B). The temporary `_rerun_*` files were deleted afterwards; the recorded outputs
above are the pack.

### Reproduction pack

Run from `C:/Users/redgi/Projects/namcg-lab@gpu/proposals/245-b-pair-sum-analytic-proof`. Every command
is foreground with a 300 s cap. Expected invariant outputs are the ones the gatekeeper must see; any
deviation means the pack does not reproduce.

    python -I -X utf8 explore245_f.py > _rerun_f.txt
    python -I -X utf8 check245_margin.py > _rerun_margin.txt
    python -I -X utf8 explore245_d.py > _rerun_d.txt
    python -I -X utf8 explore245_b.py > _rerun_b.txt
    python -I -X utf8 explore245_e.py > _rerun_e.txt
    python -I -X utf8 explore245_a.py > _rerun_a.txt
    diff _rerun_a.txt explore245_a_r2_output.txt     # must be EMPTY (byte-identical)
    diff _rerun_e.txt explore245_e_r2_output.txt     # must be EMPTY
    diff _rerun_b.txt explore245_b_r2_output.txt     # must be EMPTY

Invariants, all confirmed on the recorded outputs:

| Source | Invariant the gatekeeper should check |
|---|---|
| `explore245_f_output.txt` L7-12 | RELATIVE reflection residuals <= 1e-60 at dps=60 at all six (nu,x); the absolute residual at x=60 is -5.147e-37 against `|I_nu| = 5.54135e+24`, i.e. it scales with the term |
| L19-26 | term-wise reflection residuals 8.0e-66..5.2e-63 absolute; REL1 <= 5.3e-61 |
| L29-31 | `sin((2m-a)pi)+sin(a pi)` at the dps floor for a=0.25, 0.5, 0.9, m=1,2,3,7,50 |
| L35-40 | matched truncation J=2 and J=4: resid1 = 3.889e-62 both; resid2 = -1.215e-62 and +2.226e-62 |
| L44-45 | matched J=400: `|T+corr-S_J| = 6.3622e+1429` against `|T| = 4.127792433e+1487`, RELATIVE 7.7065e-59 <= 1e-55 |
| L52-65 | divergence: `|T(J)|` = 0.464, 0.499, 0.497, 7.28e+9, 1.14e+44, 5.36e+131, 5.11e+345, 7.44e+850 at J=2,4,8,16,32,64,128,256 |
| L74-79 | S(1,x) minus `1/2-e^{-2x}/2` = -2.334e-61, -1.167e-61, +1.556e-61 at x=3,6,10; the multiplicity-one reading differs by -0.2494, -0.25, -0.25 |
| L86-96 | the two conventions differ by exactly 2 at every a; at a=0.5, `cos(pi a)` = 4.081838735e-72 while `C(a)` = -0.04912254621 != 0 |
| L111-115 | item-244 reconciliation: at x=5 the `C/cos(pi a)` column gives 0.370894 and 0.183998 against the record's 0.371 and 0.184 |
| `check245_margin_output.txt` L4 | payload 1688 bytes, 24 lines, sha1 `7bdbaa896ed8da2c6e03e6c34233933f7f4c3592`, no CR, no trailing LF; fence at L142/L167 |
| same, L31 / L34 | longest inline math chunk 55; longest space-free run 59 (budget 65); `contains ref/eqref/label/cite: False` |
| `explore245_d_r2_output.txt` L15-30 | `A-(sin(pi nu)/pi)B-I_nu = 0.0` in all three cases; the round-1 form reproduces -9.8591e-5, -7.4106e-6, -0.10335; `dB = 0.0` in all three |
| same, L4-12 | `G-1/2` = -1.1932e-19 at x=20 (no algebraic tail); `sqrt(x)(S_int-1/2)` -> 0.20075 at x=20 (algebraic tail present) |

## Decisions Taken

**D1 (resolves the `RESEARCHER-DECISION` flag). Adopt Option A: record the continuum-density agreement
as numerical agreement only, with no causal clause.** The snippet keeps "The leading half agrees with
the continuum density `Int_0^inf e^{-x}I_nu(x)dnu`, which the numerics likewise resolve without an
algebraic tail, whereas the integer-order one-sided lattice does carry one, `e^{-x}I_0(x) ~ (2 pi x)^{-1/2}`,
from the order `nu=0`." It does NOT claim that the absence of the `nu=0` order CAUSES the absence of an
algebraic tail for `a>0`. Reasons: (a) nothing in the pack derives that implication - `explore245_d.py`
measures two facts at different lattices and a causal link between them would be a new mechanism claim,
which a revision round may not introduce. The review goes further and shows the clause is not merely
unproved but CONTRADICTED by the package's own a=0 result: at `a=0` the lattice DOES contain the
`nu=0` order, yet `S(0,x)=1/2+e^{-2x}/2` is purely exponential, so the presence of `nu=0` does not
determine whether an algebraic tail appears; (b) the frontier record's own `lead_for_researcher` entry says
the leading correction coefficient "can pass near zero for some a, and falls below the numerical
precision floor at large x, so the O(e^{-2x}) is a numerically-resolved order at the tested offset and
NOT a proved uniform bound", which is incompatible with a mechanism assertion; (c) Option A keeps the
sentence inside what the numbers show. **Alternatives rejected:** Option B (record the mechanism as a
labelled conjecture) was rejected because the paragraph is already 24 lines and a conjecture label would
invite the reader to treat the mechanism as load-bearing when nothing consumes it; Option C (drop the
continuum-density sentence entirely) was rejected because it would discard the only comparison that
localises where the interior obstruction sits, and the review's corrected snippet retains it. The
round-1 causal wording is preserved in `JOURNAL.md` L57-58 with a bracketed correction, not deleted.

**D2. Do not add the divergence hypothesis-class boundary clause to the manuscript.** `review-r1.md` L169
states that adding it "is not required, and adding it would not be the smallest accurate record". The
exact hypothesis class (two-sided order lattice, non-integer shift; does not obstruct the one-sided sum
or integer shifts) is carried in this proposal (section 3) and must be carried into any future
quotation. **Alternative rejected:** appending the clause to the manuscript paragraph - it would
double the paragraph's length to guard against a misquotation that has not occurred, contrary to the
smallest-accurate-record rule.

**D3. Strengthen, not soften, the F8 wording.** The round-1 journal line read "Reproduces item-244 r2
refutation". The corrected text records that the source is item-244 `review-r1.md` L35 AND that the two
packages AGREE once the convention (`C/cos(pi a)`, not `C/((1/2)cos(pi a))`) and the evaluation point
(x ~ 5) are aligned. **Deviation from the review's prescribed wording, flagged for the gatekeeper.** `review-r1.md` F8
required softening "reproduces" to "reproduces the conclusion; the ratios differ from r1's at moderate
x, consistent with the `1/x` drift measured here". I did NOT adopt that wording, because the S4 grid
shows the difference is explained by the EVALUATION POINT, not by an unexplained drift: `review-r1.md`
F7 compared the halved values at x=16 (0.471 / 0.426 / 0.318 / 0.621 / 0.503) against the item-244 r1
record (0.465 / 0.371 / 0.184 / 0.676 / 0.505) and found them differing at a=0.25 and a=0.4, but at
x=5 the `C/cos(pi a)` column gives 0.370894 and 0.183998, matching the record's 0.371 and 0.184
EXACTLY. The honest record is therefore "the two packages are consistent once the convention and the
evaluation point are aligned; the record states neither, so this is a consistency check, not a
provenance reconstruction". **The gatekeeper may prefer the review's weaker wording**; the load-bearing
conclusion - `C` is not proportional to `cos(pi a)`, since `C(1/2,16)=-0.049 != 0` against
`cos(pi/2)=4e-72` - is unaffected either way, and the attribution correction (r1, not r2) is adopted
without deviation.

**Alternatives rejected:** recording a flat "discrepancy unresolved" - the S4 grid
reproduces 0.371 and 0.184 exactly at x=5, so an unresolved record would be false; and reverse-engineering
the item-244 run's x and rounding to fit 0.676 - that would invent provenance. The residual offset at
a=0.61 is recorded as unexplained and not load-bearing, and only two of the five recorded ratios match
exactly, which is itself a reason not to over-read the alignment.

**D4. `explore245_e_endpoint_proof_output.txt` is NOT edited.** It is round-1 evidence. Superseding it
with a new file (`explore245_e_r2_output.txt`) and reporting the non-reproducibility preserves the audit
trail, in the same spirit as the journal corrections (originals kept, corrections bracketed).

**D5. No compile attempt.** The out-of-repo probe build was denied by the permission system; I did not
bypass it and did not build inside the repository. The margin claim is restricted to the textual scan
and says so.

**D6. The payload is inserted as-is from the review, with no paraphrase.** Every wording difference
would have to be re-reviewed; the review text is authoritative. The only transformation is EOL
normalization to CRLF at integration.

## Milestone assessment

**Routine.** No `MILESTONE.md` trigger applies. Round 2 introduces no new derivation, closes no critical
step, and converts nothing on any status label. The proved content (endpoint identities C1, folding
identity C3, divergence obstruction C4) is unchanged from round 1; what changed is the verification pack
and the accuracy of what the pack claims. Problem B remains OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL
and the interior analytic proof remains an open step.

## Status-label recommendation

**None.** The critical-path list re-derived from the live problem-ledger appendix and ch17 this round is
A (appH L16), B (L2203), C (L3382), D/D1 (L3618), E (L4662), F (L4915), G (L6152), N (L6798), all
OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL, with H (L6363), I (L6489-6490), J (L6634) OPEN / OPTIONAL.
That matches the stated set A, B, C, D1, E, F, G-derived, N. No label in this package is affected and no
label is edited. The naming discrepancy (ledger "Problem D" vs ch17 "Problem D1") is flagged under
"Target and status" for the author; resolving it is a scope matter, not a status matter.

## Author decision needed

**None.** The `RESEARCHER-DECISION` flag is resolved by D1 above; the D-name discrepancy is a
flagged observation, not a decision blocking integration.

## Remaining open step

To close the ORIGINAL target (an analytic proof of the pair-sum lemma `S(a,x) = 1/2 + O(e^{-2x})` for
interior `a in (0,1)`), the missing step is an analytic derivation of the interior rate and coefficient.
The one-sided Abel-Plana route recorded in `JOURNAL.md` "Outcome" (apply Abel-Plana to each
spacing-2 progression separately; boundary algebraic cancellation is expected; bounding the imaginary
integral is the open analytic step) is the ranked positive route and is DEFERRED to a future package by
the round-2 dispatch. Everything this package does is verification and wording of what is already
recorded.

Independently of that, the Problem B missing step itself (appH L2225-2234) stays open and is NOT closable
by any edge on this frontier: this paragraph supplies no clause of the stationarity of the
domain-functional variation, no clause of the map from the seed data to the emergent metric, and
evaluates no area response.

## Special instructions for the gatekeeper

1. **Scope limit.** This is a REVISION package. It originates no new mathematics. Do not read the
   folding-identity derivation (section 2) as new content: it is the round-1 identity recorded correctly
   this time. Do not read the S2 checks as a proof of the interior lemma; they are consistency checks on
   an algebraic identity between finite sums.
2. **What must not be asserted.** Not that the interior rate is proved. Not that the pair-sum lemma is
   proved. Not that any clause of the Problem B missing step, the area response or the g^(0) -> g map is
   supplied. Not that the margin scan is a compile. Not that the item-244 reconciliation explains the
   a=0.61 offset.
3. **Re-derive the byte-exactness check mechanically.** Run `check245_margin.py` and confirm
   1688 bytes / 24 lines / sha1 `7bdbaa896ed8da2c6e03e6c34233933f7f4c3592` against
   `review-r1.md` L143-166. Then confirm that the payload block in THIS file is the same bytes. If you
   want the check independently, splice the payload into a copy of appH outside the repository and diff.
4. **Re-derive the two load-bearing numbers.** (a) C4: `K_nu(x) ~ (1/2)Gamma(nu)(x/2)^{-nu}` grows with
   nu at fixed x, so the reflected terms do not tend to zero - S2e shows `|T(J)|` reaching 7.44e+850.
   (b) C6: `C(1/2, 16) = -0.04912254621 != 0` against `cos(pi/2) = 4.08e-72`, so `C` is not
   proportional to `cos(pi a)`. Both are the numerical content of the snippet.
5. **Re-check the hypothesis class.** The divergence sentence must not be read as obstructing the
   one-sided sum or integer shifts. If the integrated text ever quotes it, the boundary in section 3 must
   travel with it (D2).
6. **Anchor drift.** appH is currently dirty in the working tree. Re-pin the sha1 and the anchor count
   immediately before integration; if the anchor is no longer unique, stop and re-anchor rather than
   guessing.
7. **F9 remains the integrator's.** No compile was run. The 2pt Overfull \hbox scan is outstanding and
   must not be reported as satisfied by the textual scan. Carrying the review's own splice accounting
   (`review-r1.md` L95): the payload must END CRLF for the canonical `replace(anchor, payload+anchor)`
   to add exactly the payload bytes; the blank-line join at appH L2594 must be pinned and POST
   recomputed independently by slicing, not assumed. The payload as it stands in `review-r1.md` L143-166
   has NO trailing LF, so the integrator must supply the CRLF terminator explicitly.
9. **Wording deviation to weigh.** D3 records a deviation from the review's prescribed F8 softening,
   with the reason and the alternative the gatekeeper may prefer instead. Weigh it explicitly; do not
   assume it was unnoticed.
8. **Not independently verified.** The DLMF record was re-verified live on 2026-12-21 (section 10.27
   "Connection Formulas", 10.27.2 the reflection formula, 10.27.5 the integer-order K_n limit). The
   item-244 `review-r1.md` L35 ratios were read from the repository, not from the underlying paper.
