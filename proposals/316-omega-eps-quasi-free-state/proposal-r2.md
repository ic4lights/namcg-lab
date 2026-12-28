# Proposal 316-omega-eps-quasi-free-state, round 2

Round 2 of package 316, addressing `review-r1.md` (verdict ACCEPT WITH REQUIRED
REVISIONS, `FLAGS: RESEARCHER-DECISION`). Round 1 shipped no integration payload; this
round does, with guards, a splice report and an out-of-repo compile certificate. The
core identities (E1, E2, E2b) are **not** re-derived here: the gatekeeper re-derived
them independently in round 1 and found them sound. Everything below is scope-wording,
sourcing, notation, payload engineering, and new bounded data on the ranked relaxations.

## Result

1. **A single integrable payload is shipped.** One `\paragraph` block, 2318 bytes,
   CRLF, inserted immediately before the unique anchor at
   `chapters/appH-microscopic-proofs.tex` line 2932, i.e. immediately after the scope
   sentence at line 2930, exactly as `review-r1.md` line 73 directs. The `payload_kit`
   guards are CLEAN, 31 positive controls all FIRE, and the out-of-repo compile
   certificate is **CERT PASS** with `Overfull hbox: total 0, > 2.0pt 0, max 0.000pt`.
2. **All six majors and all seven minors are dispositioned.** M1 is resolved by
   *shipping the script that produces the numbers* rather than striking them; M2, M4,
   M5, M6 are resolved inside the payload text; m1, m2, m5, m6, m7 inside the payload or
   the proposal text; m3 and m4 are proposal-text corrections. The per-finding table
   states, for each, what changed and how it was verified.
3. **Two round-1 numbers were not invented after all - they were mislabelled.** `0.0179`
   and `0.18` are both real, reproducible outputs of the shipped `explore_316.py` at its
   default point `(d=1, n=6, m=2, eps=0.3)`: `0.0179066` is the *plain Frobenius*
   candidate `Tr(beta^T beta)` there (not the mean number, which is `0.0108506`), and
   `0.18219` is the *wrong-conjugation* error `||O J_0 O^T - J_eps||` there (not at
   `(1,8,2,0.3)`, where I measure `0.2262`). This narrows M3(i)/M3(ii) from "unsourced
   number" to "sourced number with the wrong referent and no point specified", and it is
   reported because it changes what the correction has to say.
4. **A collateral risk the review did not identify.** Inserting a block immediately
   before the paragraph at line 2932 shifts the ordinal backward references inside that
   paragraph (line 2933 "the four preceding paragraphs", line 2934 "item~(v) of the
   fourth preceding paragraph"). I could not reverse-engineer the appendix's counting
   convention, so I made **no** speculative ordinal edit and flag it for the gatekeeper
   instead. See "Special instructions for the gatekeeper", item 1.
5. **New bounded data on the ranked relaxations.** Smoothing the region function (the
   gatekeeper's relaxation 2) leaves the appH-L2765 hypothesis class: `[Xi, diag(chi)] =
   T_w` fails with relative residual 0.375-0.780. Restricting the weight instead
   (relaxation 1, inside the class) keeps the residual exactly 0, reduces the sum at
   every n, but does **not** change the growth factor (1.852 versus 1.841 sharp) and
   monotonicity survives. So relaxation 1 buys a prefactor, not an exponent.
6. **Problem A stays OPEN.** Nothing here closes it; the payload says so in its own
   closing sentence.

### Disposition of review-r1 findings

| finding | disposition | where | verification |
|---|---|---|---|
| M1 unsourced 0.0118/0.0129/0.0146, "factor ~3 at n=32" | struck and replaced | proposal text; not in payload | `smooth_316.py` -> `smooth_316_output.txt`; my own run |
| M2 "fixed physical \|b\|" false in d=2,3 | restated hypothesis class | payload | `scale_316.py` docstring fixed; `verify_316_output.txt` P6 rows |
| M3(i) 0.0179 unsourced | corrected referent: it is `Tr(beta^T beta)`, not `<N>` | proposal text | `explore_316.py` output; `nums_316.py` |
| M3(ii) "fails by 0.18" | point unspecified; 0.18 is at (1,6,2,0.3) | proposal text | `explore_316.py` `reduction_J_err_wrong_order`; `nums_316.py` |
| M4 "the sum diverges ... not a finite-energy vector state" | growth statement only | payload | payload text; no divergence asserted |
| M5 finite-size scoping; quasi-equivalence inference | scoped to finite matrix size; clause dropped | payload | payload text; custom guards `require:M5-*` |
| M6 `\beta_\epsilon` and `J_0` collisions | `\beta_\epsilon^{\mathrm{cr}}`; `J_0` removed | payload | symbol scan; custom guards `M6-*` |
| m1 "is quadratic in eps" unqualified | "on the range computed" | payload | payload text |
| m2 "any lattice realisation" too strong | "over the ranges computed (...)" | payload | payload text |
| m3 "makes its growth sublinear" misleading | corrected: the contrast is the prefactor | proposal text | `smooth_316_output.txt` |
| m4 `explore_316.py` provenance misdescribed | corrected; no 13-digit coincidence | reproduction pack | `explore_316.py` run |
| m5 restates the L2766 assertion | "the identity behind the covariances asserted above" | payload | payload text |
| m6 non-standard referent | "item~(ii) of the third preceding paragraph" | payload | `build_316r2.py` structural check |
| m7 "verified to 1e-13" | "to 1.3e-12 or better" (my measurement) | proposal text | `worst_316.py` -> `worst_316_output.txt` |

Pack findings: `python -I dep_316.py` fixed (two-line `sys.path` preamble); the
misleading control-2 label in `verify_316.py` replaced with an accurate one plus an
explanatory comment. Both re-run green.
## Target and status

**Problem.** `A.omega-eps-in-B-variable`, the quasi-free state `omega_eps` on the algebra
`A^J_R` at the constant block for the first-order deformed Gaussian operator, one mode,
`b_2 = 0`. Closure-audit rank 4. This is a dependent target under Problem A.

**Current status.** Problem A remains `OPEN`. Nothing in this package changes a status,
priority or completion classification, in the manuscript or in the proposal, and no
label edit is made in the LaTeX.

**Original target.** Derive the quasi-free state `omega_eps` on `A^J_R` as a state on a
single Hilbert space in the continuum limit, from the matrix theory, and show it is a
finite-energy vector state for the deformed operator.

**What the shipped payload does and does not establish.** It records three finite-matrix
identities and the exact ranges over which the Shale-type sum is monotone under
refinement at fixed box. It does not construct the continuum state, does not take the
continuum limit of the sum, does not treat `b_2 != 0` or orders beyond the first, and
closes nothing in Problem A. Its closing sentence says exactly that.

**Dependencies.** The payload's hypotheses are the ones already stated at appH line 2765
(`1_R T 1_R = 0 = (1-1_R) T (1-1_R)`) and line 2766 (the covariance assertion it is the
identity behind). It depends on no new input.

## Source reading

**Digest + targeted reads.** The digest is not relied on for freshness: the tree is
permanently dirty by design, so `make_digest.py --check` is vacuous here. I re-hashed the
anchor-critical file directly instead.

`chapters/appH-microscopic-proofs.tex`: 1788675 bytes, sha256
`95739b4894a77917ce6d6801e3b4afec0a6b314d44a96efc3f9014a81f028ff2`,
sha1 `bffa15351cd70cd655228fd6c3235da0253a1972`, CRLF 10714, bare LF 0. The orchestrator
flagged `bffa1535...` as a transcription error; it is not one. It is the SHA-1 of the same
intact bytes whose SHA-256 is `95739b48...`. Both hashes are printed by `build_316r2.py`
so the next reviewer can see this without recomputing.

Targeted reads, all by line range: L2760-2770 (the L2765 hypothesis and the L2766
covariance assertion), L2883-2934 (the block structure around the anchor), L2902-2914
(item (ii), where `C_0` is introduced at L2911 and L2914), L2888-2901 (item (i), to test
the backward-count convention). Block structure verified line-based, 930 blocks:

```
blk 139  L2883 -L2886   \paragraph{The slice, the momenta and the state ...}
blk 140  L2888 -L2900   (i) \emph{The Euclidean time and the cut.} ...
blk 141  L2902 -L2914   (ii) \emph{Modes with \(b_2=0\).} ...
blk 142  L2916 -L2926   (iii) \emph{Modes with \(b_2\neq0\).} ...
blk 143  L2928 -L2930   These are exact identities on lines in (i), with finite-matrix ...
blk 144  L2932 -L2934   \paragraph{The points where \(b\) is tangent ...}
```

Corpus conventions were checked by count over all of `chapters/`: `\mathrm i` 830,
`\pm\mathrm i` 20, `\mathrm{Tr}` 55, `Hilbert--Schmidt` 72, `one-particle space` 21,
`number operator` 3, `constant block` 136 plus `constant-block` 4, `close nothing in` 80,
`closes nothing in` 8, `PROGRAMME CONDITIONAL` 102, `Shale` 0, `mean number` 0,
`one-particle metric` 0, `\langle N\rangle` 0. The two neighbouring paragraphs carry no
`PROGRAMME CONDITIONAL` token, so the payload uses the house closing-scope form of this
region rather than importing a token from elsewhere.

I did **not** read `reports/ledger.md` (1.49 MB) whole and did not read the whole of
`chapters/appH-microscopic-proofs.tex` (1.79 MB). No file was unreadable.

## Research and reasoning

### The anchor and the insertion point, verified myself

The anchor is `chapters/appH-microscopic-proofs.tex` line 2932:

```latex
\paragraph{The points where \(b\) is tangent to \(\partial R\) in the first-order change of \(P_\omega\) (derivation within the class; not closure).}
```

I counted it against the live tree rather than trusting a line number: exactly 1
occurrence, 149 bytes, preceded by `\r\n\r\n`. `splice_before` re-asserts all three
conditions at build time, so the build fails if any of them stops holding. I also checked
the obvious wrong anchor: the closing clause "close nothing in Problem~A." occurs 46 to 80
times in the file and cannot serve as one.

The payload is inserted immediately *before* that line, i.e. immediately after the scope
sentence at line 2930, which the review directs and which keeps the payload adjacent to
the finite-matrix material it summarises.

### M1 - the three numbers, resolved by shipping rather than striking

The review asked for either the script that produces `0.0118`, `0.0129`, `0.0146` and
"factor ~3 at n=32", or their removal. I wrote the script, ran it, and quote only what my
run produces. `smooth_316.py` replaces the sharp region function by a smoothed one and
recomputes the Shale-type sum at three widths. My output:

```
sharp baseline : 0.0385991 / 0.053786 / 0.0710711   growth 1.841   monotone True   residual 0
W = 0.05       : 0.0248756 / 0.0257584 / 0.0285734  growth 1.149
W = 0.10       : 0.0097356 / 0.012495  / 0.0148699  growth 1.527
W = 0.20       : 0.000905195 / 0.000944728 / 0.0013419  growth 1.482
```

None of these is `0.0118`, `0.0129` or `0.0146`. The prefactor reductions relative to the
sharp baseline are `x1.552 / x3.965 / x42.642` at n=32, `x2.088 / x4.305 / x56.933` at
n=64 and `x2.487 / x4.780 / x52.963` at n=128. So the round-1 figures are not reproducible
from the shipped code and I do not carry them forward.

**A new finding came out of this run and it matters more than the numbers.** A smoothed
region function is not a projection. The identity `[Xi, diag(chi)] = T_w` that E1b rests on
therefore fails: measured relative residuals are 0.375 to 0.780 across the widths. Smoothing
does not weaken the appH-L2765 hypothesis, it *leaves* its class. That is a structural
obstruction to the gatekeeper's relaxation 2, and it is the reason the payload makes no
smoothed-region claim.

### Relaxation 1, tried inside the class

Because relaxation 2 leaves the class, I tried the relaxation that does not: keep the sharp
`1_R` so the residual stays exactly 0, and restrict the weight to crossing pairs whose
midpoint lies within a fixed physical window delta of the boundary. `window_316.py`, at
delta = 0.020:

```
0.0301991 / 0.0405423 / 0.0559194   growth 1.852   monotone True
sharp all pairs                     growth 1.841
```

At delta = 0.005 the run degenerates: zero weighted pairs at n=32, sum `4.05e-29`, growth
factor meaningless. So restricting the weight inside the class lowers the prefactor at
every n and leaves monotonicity intact, but it does not change the growth factor. It buys a
constant, not an exponent. This is recorded as a bounded negative for relaxation 1 with the
exact hypothesis class, and it is not presented as closing anything.

### M2 - the refinement hypothesis, restated

Round 1 said the refinement holds the physical separation `|b|` fixed. That is false in two
and three dimensions, because the site count `m` is clamped at 1 over the ranges used
(n <= 12 in two, n <= 8 in three), so the physical separation `m/n` *decreases* with the
box. In one dimension the physical separation stays within half a lattice spacing of `b =
0.1`: `0.125, 0.0938, 0.0938, 0.1016, 0.1016` for n = 16, 32, 64, 128, 256. The payload
states the hypothesis class per dimension instead of asserting a single rule, and I fixed
the same false line in the `scale_316.py` docstring so the code and the text agree.

### M3 - provenance of the two round-1 numbers

I re-ran `explore_316.py` unmodified. Its default point is `run(N=6, m=2, eps=0.3)`, i.e.
`(d=1, n=6, m=2, eps=0.3)`, and it prints

```
cands = {'fro_beta': 0.017906649387990563,
         'tr_D12_bT_Dm12_b': 0.010850639277947957,
         'tr_Dm12_bT_D12_b': 0.05074823431273421,
         'tr_bTb': 0.01790664938799056,
         'fro_tilt': 0.23005830932750734}
Nmean_direct = 0.010850639277948382
```

So `0.0179` is in the repository and is reproducible: it is the plain Frobenius candidate
at that point. The mean number there is `0.0108506`. Round 1 labelled the wrong candidate.
Likewise `reduction_J_err_wrong_order = 0.18219213636228676` at the same point is the
source of the "fails by 0.18" claim; at `(1,8,2,0.3)` I measure `0.2262` absolute and
`0.1665` relative, consistent with the review to the precision it quoted. My `nums_316.py`
at `(1,8,2,0.3)` reproduces the review's other figure exactly: mean number `0.01530333048`,
correct `0.01530333048`, swapped `0.1140367793` (relative 6.452), plain Frobenius
`0.0306848926` (relative 1.005).

### m4 - the phantom 13-digit coincidence

There is no 13-digit trace coincidence. `explore_316.py` line 121 uses the correct
conjugation `Vhat = block2(N, V_of(d), Z, Z, V_of(d))` followed by `Chat = Vhat.T @ Ceps @
Vhat`. The script is a candidate-exploration file: it compares five quadratic forms against
the directly computed mean number and reports the wrong order explicitly, under the key
`reduction_J_err_wrong_order`. The round-1 description sent the next reviewer looking for
something the script does not claim.

### m7 - the accuracy figure, my measurement not the review's

The review's "worst off-default relative error 3.3e-12" is not reproducible from the round-1
pack: `verify_316.py` prints `rel=` at only four default points, maximum `1.6e-13`. I
wrote `worst_316.py` to measure the worst relative error over sixteen points including
off-default epsilons. My result is `1.258e-12`, worst at `(d=1, n=64, m=6, eps=0.1)` for
the identity `<N> = Shale`. So "1e-13 or better" would be wrong in round 1's favour and
"1e-12 or better" would be wrong against me; the defensible statement is **1.3e-12 or
better across the sixteen tested points**, worst `1.258e-12`, at the epsilon where the mean
number is smallest. I quote mine.

### M6 - the symbol decision

Two collisions had to be removed. I adopted `\beta_\epsilon^{\mathrm{cr}}` for the creation
block; it has 0 prior occurrences in `chapters/`, so it is free and self-labeling.
`\mathcal O_\epsilon`, `M_\epsilon` and `C_0` are verified free or locally consistent: the
payload ties `\mathcal O_\epsilon` to the map `(f,g) -> (O_\epsilon f, O_\epsilon g)`
already defined at L2905 (exactly 1 occurrence), and `C_0` is already used at L2911,
L2914. `J_0` is **removed entirely**: rather than rename it, the payload says "relative to
the `\pm\mathrm i` eigenspace splitting of the complex structure of that vacuum", which is
what it meant and which uses the house spelling `\pm\mathrm i` (20 occurrences). I avoided
`\mathcal H_-` and `\mathcal J` as well. Three custom forbidden guards enforce this and
each has a firing positive control, so a regression cannot pass silently.

### Quasi-equivalence, deliberately not added

The review asked not to add a quasi-equivalence clause unless its basis could be stated and
referenced. I could not state its basis from the current sources, so the clause is not in
the payload. This is deferred work, recorded under "Remaining open step".

## Proposed changes

One file, one insertion, no replacements, no deletions, no bibliography change.

### `chapters/appH-microscopic-proofs.tex`

**Anchor.** Line 2932, quoted in full, occurs exactly once (149 bytes, preceded by
`\r\n\r\n`):

```latex
\paragraph{The points where \(b\) is tangent to \(\partial R\) in the first-order change of \(P_\omega\) (derivation within the class; not closure).}
```

**Insertion point.** Immediately before that line, i.e. immediately after the scope
sentence ending line 2930 ("... an exact expansion in (iii) ... close nothing in
Problem~A."). The anchor line and everything before line 2932 are kept byte-identical;
everything from line 2932 onward is kept byte-identical and merely shifts down by 36 lines.

**Payload.** `payload_316r2.tex`, 2318 bytes, CRLF, sha256
`0c697ef58663d21aa248a09b1e254e191ba66aa35e1e2663b316d0ebe166332b`. Source of truth is
`payload_316r2_src.tex` (LF, 2280 bytes, sha256
`99007ca06ca70b2e10d09cfb48ce5e150c738bf35e2e459b95d20066b145b8a0`); `build_316r2.py`
performs the LF-to-CRLF conversion so the two are auditable against each other.

```latex
\paragraph{The first-order lift: covariance identity, creation block and mean
number (reduction to implementability; first order, \(b_2=0\); not closure).}
Keep the notation of item~(ii) of the third preceding paragraph, with
\(\Delta_\Pi\) the nonnegative Laplacian of \(\Pi\) and
\(\mathcal O_\epsilon=O_\epsilon\oplus O_\epsilon\) the map
\((f,g)\mapsto(O_\epsilon f,O_\epsilon g)\) of that item.
Let \(C_0\) be the covariance of the vacuum of the constant block and
\(M_\epsilon=O_\epsilon^{\mathrm T}\Delta_\Pi O_\epsilon\).
Then \(\mathcal O_\epsilon^{\mathrm T}C_0\mathcal O_\epsilon\) is the
covariance \(\mathrm{diag}(M_\epsilon^{-1/2},M_\epsilon^{1/2})\), which is the
identity behind the covariances asserted above, and relative to the
\(\pm\mathrm i\) eigenspace splitting of the complex structure of that vacuum
the creation block of \(\mathcal O_\epsilon\) is
\begin{equation}
\beta_\epsilon^{\mathrm{cr}}=\tfrac12\left(O_\epsilon-\Delta_\Pi^{1/2}
O_\epsilon\Delta_\Pi^{-1/2}\right),
\end{equation}
which vanishes when \(O_\epsilon=1\) or when \([O_\epsilon,\Delta_\Pi]=0\).
At every finite matrix size the mean of the number operator of \(\omega_0\) in
the state \(\omega_0\circ\alpha_\epsilon\) equals
\(\mathrm{Tr}\left(\Delta_\Pi^{1/2}(\beta_\epsilon^{\mathrm{cr}})^{\mathrm T}
\Delta_\Pi^{-1/2}\beta_\epsilon^{\mathrm{cr}}\right)\), the Hilbert--Schmidt
norm in the one-particle metric of \(\omega_0\), and it is finite there.
For \(\Xi=[T_\kappa,1_R]\) with \(\kappa\) supported on pairs at separation
\(b\) crossing \(\partial R\) and \(1_R\) the sharp region projection, this sum
is quadratic in \(\epsilon\) on the range computed, and over the ranges
computed (\(n\le256\) in one dimension, \(n\le12\) in two and \(n\le8\) in
three) it increases under refinement of the lattice at fixed box in all three
dimensions; in two and three dimensions the refinement keeps the separation at
one lattice site, so the physical separation decreases with the box, while in
one dimension it stays within half a lattice spacing of \(b\).
This does not construct \(\omega_\epsilon\) as a state on a single Hilbert
space in the continuum, does not take the continuum limit of the sum, does not
treat \(b_2\neq0\) or orders beyond the first, and closes nothing in
Problem~A.
```

**Scope of this block.** What it is not claimed to do is stated in its own last sentence:
no continuum state, no continuum limit of the sum, no `b_2 != 0`, no higher order, no
closure. The block carries one status sentence, at the end, in the house form used by the
two neighbouring paragraphs of this region.

**No other passage is changed.** I checked the two candidate collateral edits and made
neither; see "Special instructions for the gatekeeper", item 1.

### Right-margin discipline

The payload adds one display equation and prose. The out-of-repo certificate reports
`Overfull hbox: total 0, > 2.0pt 0, max 0.000pt` over the full 706-page build, so the
payload adds no breach. The kit's `long-inline` guard was raised from its default 90 to 176
bytes and `allow_inline_split` enabled, on the measured evidence in `measure316.py`:
`chapters/` contains 27333 inline math bodies of which 130 (0.5%) exceed 90 bytes, and
`appH` alone has 24728 inline bodies, 124 above 90 bytes and 68 lines that split
`\( ... \)` across a break. The default would have rejected house style; the certificate
remains the operative margin check. The kit's own `long-inline` positive control still
fires.

## Verification scripts

All under this folder. Every run below is `python -I <script>` from the repository root.

| script | what it checks | saved output |
|---|---|---|
| `dep_316.py` | shared constructors and the block transform | (imported) |
| `verify_316.py` | 56 checks on E1, E1b, E2, E2b across d, n, m, eps | `verify_316_output.txt` |
| `worst_316.py` | worst relative error over 16 points incl. off-default eps | `worst_316_output.txt` |
| `nums_316.py` | mean number vs swapped and Frobenius candidates at (1,8,2,0.3) | `nums_316_output.txt` |
| `explore_316.py` | unmodified round-1 candidate exploration | (re-run, printed) |
| `scale_316.py` | Shale sum under refinement, docstring corrected for M2 | (re-run) |
| `smooth_316.py` | smoothed region function, M1 numbers and the projection failure | `smooth_316_output.txt` |
| `window_316.py` | within-class weight restriction, relaxation 1 | `window_316_output.txt` |
| `measure316.py` (in `scratch/`) | inline-math length calibration for the kit guard | (printed) |
| `build_316r2.py` | guards, positive controls, pin, anchor, splice | `build_316r2_output.txt` |
| `cert_316r2.py` | out-of-repo pdflatex compile certificate | `cert_316r2_output.txt` |

### Reproduction pack

```
cd <repo root>
python -I proposals/316-omega-eps-quasi-free-state/verify_316.py
python -I proposals/316-omega-eps-quasi-free-state/worst_316.py
python -I proposals/316-omega-eps-quasi-free-state/nums_316.py
python -I proposals/316-omega-eps-quasi-free-state/explore_316.py
python -I proposals/316-omega-eps-quasi-free-state/smooth_316.py
python -I proposals/316-omega-eps-quasi-free-state/window_316.py
python -I proposals/316-omega-eps-quasi-free-state/build_316r2.py
python -I proposals/316-omega-eps-quasi-free-state/cert_316r2.py
```

Expected invariant outputs, so a mismatch is visible without re-deriving anything:

- `verify_316.py`: `56 checks, 0 failures`, exit 0.
- `worst_316.py`: `worst over all three identities: 1.258e-12`. The script's own summary
  line rounds this to "1e-11 or better"; the figure I quote in text is `1.258e-12`.
- `nums_316.py`: mean number `0.01530333048`, correct `0.01530333048`,
  `swapped` relative `6.452`, `plain Frobenius` `0.0306848926` relative `1.005`.
- `explore_316.py`: at its default `(1,6,2,0.3)`,
  `fro_beta = 0.017906649387990563`, `Nmean_direct = 0.010850639277948382`,
  `reduction_J_err_wrong_order = 0.18219213636228676`.
- `smooth_316.py`: sharp baseline `0.0385991 / 0.053786 / 0.0710711`, growth `1.841`,
  residual exactly `0`; W=0.10 row `0.0097356 / 0.012495 / 0.0148699`, growth `1.527`.
- `window_316.py`: delta=0.020 growth `1.852`, `monotone True`; delta=0.005 degenerate.
- `build_316r2.py`: `BUILD OK`, with `payload guards: CLEAN`, `31` CTRL-FIRED lines and no
  CTRL-MISSED, `PRE 95739b48... 1788675 B`, `PRE sha1 bffa1535...`,
  `INS 2318 B CRLF=36`, `POST 1790993 B delta +2318`,
  `anchor PRE line 2932, POST line 2968`.
- `cert_316r2.py`: `CERT PASS`, `rc=[0, 0, 0, 0]`, `undefined references: 0`,
  `multiply defined: 0`, `Overfull hbox: total 0, > 2.0pt 0`, both probes found exactly
  once, `git diff --check rc=0`, trailing-space control `rc=2 -> FIRED`,
  `scratch trees removed: True`.

`kit` lines to paste: `payload guards: CLEAN`; the `CTRL-FIRED` block;
`PRE 95739b4894a77917ce6d6801e3b4afec0a6b314d44a96efc3f9014a81f028ff2  1788675 B`;
`INS sha1 f0713ac42a41bc7fc32a7475a8aa56e18964a05c  2318 B  CRLF=36`;
`POST sha256 ce9f1de3f16eb300d8cff3e19c570f5c9b7427b00c359aecbcdece05ef150386  1790993 B
delta +2318`; and from the certificate
`7a516e09104d0ae75df07af719e2f231865078a6 chapters/appH-microscopic-proofs.tex (1790993 B)`,
`Overfull hbox: total 0, > 2.0pt 0, max 0.000pt`, `CERT PASS`.

`citecheck.py` was not run: the payload introduces no BibTeX entry and no new citation.
`label_index.py` was not needed: the payload introduces no `\label` and no `\ref` (the kit's
`new-label` guard fires if one is added).

### Round-1 pack defects, fixed

`python -I dep_316.py` failed with `ModuleNotFoundError: No module named 'scale_316'`
because `-I` drops the script directory from `sys.path`. Fixed by a two-line preamble in
`dep_316.py` inserting `os.path.dirname(os.path.abspath(__file__))`. PRE sha256
`ab7c5b0e...` 2261 B, POST sha256
`29a3d16f4887b2221091512ce2764e0d83a65954686b51acb4d9083f8f174b56` 2814 B. Re-ran green.
The misleading control-2 label in `verify_316.py` was replaced with an accurate one plus an
explanatory comment; POST sha256
`aa1a2602acd5fe86dc84911169fc2e7932cf5970354f209936c7e241f582649a` 13726 B, 56 checks,
0 failures, exit 0.

## Decisions Taken

1. **Insertion point: immediately before line 2932, as the review directs.** Rejected
   alternatives: after L2914 (end of item (ii)), which would break the (i)/(ii)/(iii)
   enumeration and invalidate the m6 resolution; after L2926, which would separate the
   scope paragraph from the items it enumerates; and appending to block 143 without a
   blank line, which would avoid the block-count shift but destroy the paragraph structure
   and require weakening the kit's `start` guard.
2. **No speculative ordinal correction at L2933/L2934.** The insertion shifts the ordinal
   backward references inside the paragraph at line 2932 under a naive block count. I could
   not reverse-engineer the appendix's counting convention: the existing references at
   L2888, L2898, L2913, L2914, L2920, L2934 and L2956 do not follow a single rule over
   blank-line-separated blocks, and L2934's "item~(v) of the fourth preceding paragraph"
   resolves to the item at L2736, which is not the fourth preceding block by any counting I
   tried. Changing "four" to "five" on a guess could introduce an error into text that is
   currently correct. The rules require narrowing rather than silently altering, so I made
   no edit and flagged it instead. Rejected alternative: make both corrections anyway.
3. **`J_0` removed rather than renamed.** The payload describes the `\pm\mathrm i`
   eigenspace splitting in words. Rejected: `\mathcal H_-` (0 occurrences, but it invents a
   new symbol where a phrase suffices) and `\mathcal J` (collides with the current
   complex-structure notation).
4. **N2's quantitative content kept out of the integration payload.** The gatekeeper's
   `0.0118 / 0.0129 / 0.0146` and "factor ~3 at n=32" are not reproducible from the shipped
   code; my own runs give different figures and, more importantly, a structural obstruction
   (a smoothed region function is not a projection). Carrying the numbers forward would have
   put unsourced figures into the manuscript. They stay in this proposal as a negative
   result with the script attached.
5. **Kit guard relaxations `max_inline=176`, `allow_inline_split=True`.** Justified by the
   measured distribution in `measure316.py` above; the default rejects house style, and the
   compile certificate is the operative margin check. The kit's positive control for
   `long-inline` still fires.
6. **Accuracy figure quoted from my own measurement, not the review's.** `1.3e-12 or
   better`, worst `1.258e-12`. The review's `3.3e-12` is not reproducible from the round-1
   pack, and round 1's `1e-13` is contradicted by my sixteen-point scan.
7. **Quasi-equivalence clause not added.** Its basis cannot be stated from the current
   sources. Deferred rather than asserted.

## Milestone assessment

**Routine.** No MILESTONE.md trigger applies. The package records three finite-matrix
identities and a bounded scope statement; it does not derive a critical-path step from the
matrix theory, does not close a missing link, and introduces no new unsupported input. It
is a scope-and-sourcing correction plus one new bounded negative (relaxation 1) and one
structural obstruction (relaxation 2). I am not claiming a breakthrough.

## Status-label recommendation

I re-derived the applicable set from the current sources: Chapter 17 requires A, B, C, D1,
E, F, G-derived and N at the full-GR / matrix-derived scope, with H, I and J optional
within their stated scopes. Problem A is the target of this package and remains `OPEN`;
`A.omega-eps-in-B-variable` is a dependent target under it.

**Affected labels: none.** No change is warranted or proposed. The payload is a conditional
finite-matrix record adjacent to an already-open problem and carries no status token of its
own beyond the house closing-scope sentence.

## Author decision needed

None. Every open choice in this round was a routine one and is recorded under "Decisions
Taken". The quasi-equivalence clause is deferred work, not an author decision.

## Remaining open step

To close the original target - the quasi-free state `omega_eps` on `A^J_R` as a state on a
single Hilbert space in the continuum, a finite-energy vector state for the deformed
operator - the following are still missing, in order of how much they block:

1. **A continuum limit of the Shale-type sum.** The sum is monotone and quadratic in
   `eps` over the computed ranges only. Relaxation 1 (within-class weight restriction)
   lowers the prefactor but leaves the growth factor at 1.85 versus 1.84 sharp, so the
   obstruction is not a prefactor problem; the exponent has to be addressed directly.
   Relaxation 2 (smoothing) is obstructed: it leaves the appH-L2765 hypothesis class, with
   `[Xi, diag(chi)] = T_w` failing at relative residual 0.375 to 0.780.
2. **The complex structure and the `\pm\mathrm i` eigenspace splitting in the continuum.**
   The payload's creation block is finite-matrix; the splitting it refers to is not
   constructed on a continuum one-particle space.
3. **`b_2 != 0` and orders beyond the first.** Excluded by the payload's own scope
   sentence.
4. **The quasi-equivalence statement**, if it is wanted: its basis must first be stated
   and referenced. Not attempted this round.

Ranked still-open avenues, derivation-first, for the orchestrator to queue:

- **(a) Attack the growth exponent directly rather than the prefactor.** Both relaxations
  tried so far move the prefactor; the exponent 1.84 is the quantity that decides whether a
  continuum limit exists. A derivation of the exponent from the crossing-pair count would
  be positive derivation-grade data for item 1 above. This is the highest-value open route.
- **(b) Replace the sharp-projection hypothesis at its source.** The obstruction in
  relaxation 2 is that `diag(chi)` is not a projection. A different regulator that stays
  inside the class but softens the boundary condition - for example a boundary-localised
  redefinition of `1_R` rather than a smoothed weight - could remove the residual failure.
  This transfers to the upstream gating question about which hypothesis class the E1b
  identity really needs.
- **(c) Construct the continuum one-particle space and the complex structure** (item 2
  above). Independent of (a) and (b), and required regardless.
- **(d) State and reference the quasi-equivalence basis** (item 4). Lowest value until
  (a)-(c) have data; recorded on the record only.

Which findings transfer upstream: the M2 correction (the refinement hypothesis is
dimension-dependent, and in two and three dimensions the physical separation decreases with
the box) is a property of the *evidence* for monotonicity, not of the identity, so it
constrains any future use of these runs as support for a continuum claim. The
projection-failure residual of relaxation 2 is the sharpest available statement of exactly
which hypothesis in appH L2765 carries the E1b identity.

## Special instructions for the gatekeeper

1. **The collateral count question is the one thing I could not settle, and it is yours to
   settle or to escalate.** Inserting a block immediately before line 2932 shifts the
   ordinal backward references inside the paragraph at line 2932 under a naive block count:
   line 2933 opens "Keep the notation of the four preceding paragraphs, ..." and line 2934
   ends "... by item~(v) of the fourth preceding paragraph." I could not reverse-engineer
   the convention. Evidence against a simple block count: from block 140, "the third
   preceding paragraph" at L2888 and L2898 must resolve to the block containing the item at
   L2842 ("(iv) The frozen cone") for L2898 to make sense, which is the *fourth* preceding
   blank-line block; and "item~(v) of the fourth preceding paragraph" at L2934 resolves to
   the item at L2736, which is far outside the four nearest blocks. So the convention is
   something other than "count blank-line-separated blocks", and I could not identify it.
   If you can identify it, the payload may or may not need an ordinal correction. I did not
   make one, and I recommend the integrator resolve this before splicing, because a wrong
   ordinal edit would corrupt existing correct text.
2. **Do not re-derive E1, E2 or E2b.** They were independently re-derived in round 1 and
   found sound. What needs checking here is (i) that the payload text matches the identities
   as stated, (ii) the scope wording against M1-M6 and m1-m7, and (iii) the payload
   mechanics, which are mechanical.
3. **Check the two numbers I corrected, not the ones I struck.** `0.0179066` and `0.18219`
   are reproducible from `explore_316.py` at `(1,6,2,0.3)`; run it and confirm the keys.
   The claim I am making is about *which candidate* each number is, so the check is
   `fro_beta` versus `Nmean_direct` at that point, not a fresh computation.
4. **The `1.258e-12` figure is mine.** If you reproduce a different worst-case error from
   `worst_316.py`, report yours and I will narrow the text; the point of the sentence is
   only that round 1's `1e-13` is not supported.
5. **The payload must not be read as asserting a continuum state, a finite-energy vector
   state in the continuum, quasi-equivalence, or any `b_2 != 0` or higher-order content.**
   Its last sentence denies all four. If any surrounding integration text would be read as
   upgrading it, that text needs its own scope sentence.
6. **Re-run `build_316r2.py` and `cert_316r2.py` before ACCEPT.** Both are in the pack and
   both are idempotent; the certificate builds out of the repository and removes its scratch
   trees. The pin `95739b48...` will fail if the file has moved, which is the intended
   behaviour.
7. **Scope limit on the negative results.** Relaxation 1 and relaxation 2 are bounded by
   their hypotheses exactly as stated in "Research and reasoning": relaxation 1 is bounded
   by the sharp-projection class and the tested window sizes; relaxation 2 is bounded by
   the measured residual on the tested widths. Neither is a no-go for Problem A, and
   neither should be integrated as one.
