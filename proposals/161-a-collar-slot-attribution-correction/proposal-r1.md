# Proposal 161-a-collar-slot-attribution-correction, round 1

## Result

The integrated ordinal-84 sentence in `chapters/appH-microscopic-proofs.tex` that attributes
the label shift `-i\sigma\mapsto\tfrac c2-\mathrm i\sigma` to the fibrewise reduction of the
defect equation `G_{n,j,\lambda}^{\dagger_c}\psi=\mu\psi` under `W_c` is replaced by the
correct two-convention attribution, derived from the recorded `mu_c`-adjoint anti-involution
(L485) and the recorded conjugation identity (L482): the honest (`mu_c`-adjoint,
flat-reduced) symbol slot is `-i\sigma\mapsto-\tfrac c2-\mathrm i\sigma` (weighted
`-i\sigma-c`) with tail `\lambda\mapsto\lambda-\tfrac c2`, drift minus slot `\lambda`; the
recorded slot `\tfrac c2-\mathrm i\sigma` keeps the reduced tail, giving drift minus slot
`\lambda-c`, and is the flat-reduced datum at deformation parameter `-c` (equivalently
`\sigma\mapsto-\sigma` up to `(-1)^m`). The displayed pair `(\bar q_c,\nu_c)` (L499-503) is
kept byte-identical and is now correctly introduced as the recorded-convention pair, whose
self-consistency for its own fibre ODE was verified symbolically. The norm clause is made
convention-parameterised (`\nu_c` or `\nu_{\mathrm h}`), and the `p_c=n` weight sentence
gains the even-`m\ge2` sign note (`1/\operatorname{Re}\nu_{\mathrm h}=-1/\operatorname{Re}\nu_c`
at even `m\ge2`, `+` at odd `m`). Every display, the parity clause, the convergence clause,
the dichotomy sentences, the `m=0` clause, the closer "do not close Problem~A", the Problem A
ledger label, and the whole accepted paragraph "Complexified label structure and matrix-side
label actions" (ordinal 85, L542+) are byte-identical in the spliced file. Nothing is closed;
Problem A stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL.

## Target and status

- Problem: Problem A (matrix-to-modular map), `chapters/appH-microscopic-proofs.tex`
  `\section{Problem A: matrix-to-modular map}` (`sec:status-A`), paragraph "Fibre Weyl
  thresholds under exponential deformations of the chart density." (L467).
- Exact current status (quoted verbatim, L16-17, untouched by this package):
  "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label.
  Completion: PROGRAMME CONDITIONAL."
- Original target of Problem A: a derivation of the general matrix-to-modular map; the
  ledger states "The general matrix-to-modular map remains unproved." This package does not
  advance or regress that target: it corrects a materially false operator attribution in
  integrated text (mission M3), a prior-claim error flagged by the item-160 gatekeeper
  (review-r1 finding 2, re-ruled in review-r2; r2 VERDICT ACCEPT with the PRIOR-CLAIM-ERROR
  flag routed to this separate package).
- Classification: DERIVED-text correction (the correcting identities are re-derived here);
  no change to any problem's DERIVED / PROGRAMME-CONDITIONAL standing.
- Dependencies: the recorded conjugation display (L481-484), the `mu_c`-adjoint
  anti-involution (L485-486), the `c=0` transpose convention (L339), and the accepted
  paragraph 85 terminology. All re-read; all consistent with the correction.

## Source reading

digest + targeted reads, with the mandatory full-file read of the changed file:
`chapters/appH-microscopic-proofs.tex` read in full (this chain, earlier session; anchors
re-read at the current bytes this session); `proposals/160-a-rank4-matrix-label-refinement/`
review-r1/r2; `proposals/161-a-collar-slot-attribution-correction/TARGET.md`; the Problem A
ledger label and Problem A section opening; paragraph 85 in full; `MILESTONE.md` trigger
list; `scripts/payload_kit.py` interface. Live base re-hashed this session:
`1e40050ce02b027607a2091635fb554b9b07656c`, 1,020,109 B - matches the dispatch pin.
`scripts/label_index.py` was not needed: the package adds no labels and touches no label
use site (no `\ref`, no `\label` in the payload; kit `new-label` guard active with its
control fired).

## Research and reasoning

All steps below were re-derived symbolically (sympy) and numerically (mpmath + an
independent cmath midpoint rule) in `verify_161_r1.py`; section codes S1-S8 are cited
inline.

1. Adjoint chain (established). With `D=\partial_\tau`,
   `E=u\partial_u+v\partial_v+\partial_\tau` (L339) and the recorded
   `mu_c`-adjoint anti-involution `E^{\dagger_c}=-E-2-c`, `B^{\dagger_c}=B`,
   `D^{\dagger_c}=-D-c` (L485), the reverse-order product rule gives
   `G^{\dagger_c}=(-D-c)^m B^n (\lambda-2-c-E)`. At `c=0` this reproduces the recorded
   transpose `G^{t}=(-1)^m D^m B^n(\lambda-2-E)` (L339), and the map is an involution
   (S2: `nc_inv(nc_inv(p))=p`, and the closed `c`-adjoint of `G` matches).
   The weighted `L^2(mu_c)` integration-by-parts realisation
   `\langle Df,g\rangle_c=\int f\,\overline{(-Dg-cg)}\,e^{c\tau}` and the `E` analogue
   were checked numerically on four test pairs and four `c` values (S1), with a midpoint
   cross-check of every quadrature.
2. Honest reduction (established). The recorded display `W_c G W_c^{-1}=(E+\lambda-\tfrac
   c2)B^n(D-\tfrac c2)^m` (L482) means `W_c`-conjugation acts as `D\mapsto D-\tfrac c2`,
   `E\mapsto E-\tfrac c2`, `B\mapsto B`. Hence
   `W_c G^{\dagger_c} W_c^{-1}=(-D-\tfrac c2)^m B^n(\lambda-2-\tfrac c2-E)`, which is
   exactly the ordinary (`c=0`) adjoint of the displayed reduced family (S2 UNIT check:
   `lhs = (W_cGW_c^{-1})^{\dagger 0}`, `rhs = W_c G^{\dagger_c} W_c^{-1}`, identical).
   Fibrewise `D\mapsto \mathrm i\sigma`, so the honest symbol slot is `(-\mathrm i\sigma-\tfrac
   c2)^m` and the honest weighted slot `(-\mathrm i\sigma-c)^m`; the honest tail is
   `\beta=\lambda-\tfrac c2-\mathrm i\sigma`.
3. Why the old sentence is false as an attribution (established). The honest slot base
   vanishes at `\sigma=\mathrm i c/2` (root order `m`); the recorded slot base
   `\tfrac c2-\mathrm i\sigma` vanishes at `\sigma=-\mathrm i c/2`. For `m=1`, `c=1`, the
   two bases take different values at every `\sigma` except none in common
   (`-i\sigma-\tfrac12 \ne \tfrac12-\mathrm i\sigma` identically), so `c/2-i\sigma` is not
   the slot of `G^{\dagger_c}` reduced by `W_c` (S3 root/order comparison + direct
   non-equality). What is true: recorded`(\sigma)=`honest`(-c)(\sigma)` exactly, and
   recorded `=(-1)^m` honest`(-\sigma)` (S3), so the recorded shift is "the same datum at
   deformation parameter `-c`", exactly as accepted paragraph 85 (L566-571) already states.
   The old sentence asserted the honest reduction lands on the recorded slot at the same
   `c`: false.
4. Tails (established, S3). Both conventions keep the reduced tail
   `\lambda-\tfrac c2-\mathrm i\sigma` (the integral `q̄(\partial_t+\beta)\psi=\mu\psi`
   is solved for any slot base iff `\beta=\lambda-\tfrac c2-\mathrm i\sigma`); drift minus
   slot is `\lambda` honest, `\lambda-c` recorded. The old norm clause mixed the honest
   tail `\lambda\mapsto\lambda-\tfrac c2` with the recorded slot `\nu_c`: each display was
   fine, the attribution of a single solution pair was the error, fixed in Block B.
5. Slot-ODE self-consistency (established, S5). With
   `\bar q=K\cdot(\text{slot base})^m e^{2nt}`, `K=4^n(-1)^n s^n`, the ansatz
   `\psi=e^{-\beta t-(\nu/2n)e^{-2nt}}` solves `q̄(\partial_t+\beta)\psi=\mu\psi` iff
   `\nu=\mu/(K(\text{slot base})^m)`: the honest pair and the recorded pair each solve
   their own fibre ODE (sympy residuals exactly 0), while mixing slot bases or dropping
   the drift leaves a nonzero residual (controls S5 slot-mix, dropped-drift). So the
   recorded displays L499-503 remain a valid recorded-convention pair; only the
   attribution changed.
6. Norm and weight clauses (established, S4/S6/S7/S8). `\nu_h=( -1)^{m+1}\overline{\nu_c}`
   for `\mu` imaginary, so `\operatorname{Re}` ties are `+` at odd `m`, `-` at even `m`,
   `|\nu|` coincides, and at even `m\ge2` the supports `{Re ν_h>0}={Re ν_c<0}` are
   complementary; the honest fibre weight is then minus the displayed recorded weight.
   The integral `\int_0^\infty x^{p-1}e^{-(a/n)x^n}dx=(1/n)(n/a)^{p/n}\Gamma(p/n)` holds
   iff `a>0,p>0` (S6, with divergence witnesses for every dropped hypothesis); at
   `p_c=n` the recorded weight is `1/\operatorname{Re}\nu_c` and the flat-reduced weight
   `1/\operatorname{Re}\nu_h=\pm1/\operatorname{Re}\nu_c` (S7, off-grid counterexample
   `c=0.5,m=2`). The kept clauses L515, L526-533 and the `m=0` clause remain literally
   true of the displayed recorded integral, and the dichotomy supports stay nonempty in
   both conventions (`\lambda=n+1`: infinite iff `c<2n`, boundary `c=2n` trivial by the
   strict inequality; S8).
7. Relation to paragraph 85 (established by inspection): the correction uses 85's
   vocabulary verbatim ("flat-reduced convention reduces the `mu_c`-adjoint ... by `W_c`",
   symbol slot / tail slot / drift minus slot, "the same datum at deformation parameter
   `-c`") so the two adjacent paragraphs are now mutually consistent. L591's
   `\rho=|\tfrac c2-\mathrm i\sigma|` is already convention-qualified ("in the recorded
   convention and with `c\mapsto-c` in the flat-reduced one") and stays.
8. Numerical-analysis finding worth recording (S1): `mpmath.quad` on these complex
   `e^{c\tau}`-weighted integrals returned silently wrong values with only three
   breakpoints at `dps=25` (error `~0.16`, of order the integral itself); dense
   breakpoints at `dps=30` agree with an independent fixed-step midpoint rule to
   `1e-14`. The verify pack ships the dense-break choice and the cross-check.

## Claim classification

- Items 1,2 (adjoint chain, honest reduction, UNIT identity): established identity /
  derivation (re-derived; S1, S2).
- Item 3 (old attribution false; recorded = honest at `-c`): established (S3; counterexample
  inside the checks).
- Item 4,5 (tails, slot-ODE self-consistency): established (S3, S5).
- Item 6 (ties, integral convergence/weight/dichotomy): established conditional identities
  over the stated hypothesis ranges (S4, S6-S8); the dichotomy restatement is a re-check
  of recorded content, not new content.
- The payload text itself: established content, editorially conditional (records the
  correction; keeps every recorded display).
- Item 8: established numerical observation about a tool, not a mathematical claim.
- No literature was imported; no citations added; standard facts (weighted-`L^2` adjoints,
  Gamma integral) were re-derived rather than cited. Nothing in this package is a fit,
  input, or conjecture.

## Proposed changes

File: `chapters/appH-microscopic-proofs.tex` (only file). Three REPLACE splices applied by
`proposals/161-a-collar-slot-attribution-correction/make_payload_r1.py` (byte-exact
unique anchors, order-independent; PRE guard `1e40050ce02b027607a2091635fb554b9b07656c` /
1,020,109 B aborts on any drift). The integrator runs the generator and then
`python scripts/build_check.py`.

Replace 1 (Block A), at L495-498 (pre off 69616, old 226 B, sha `e6ba2621`, count 1).
Old (exact, this is what is removed; the colon is kept into the new text):

    Fibrewise, the defect equation
    \(G_{n,j,\lambda}^{\dagger_c}\psi=\mu\psi\) with \(\mu=\pm\mathrm i\) reduces under
    \(W_c\) to the recorded fibre ODE with the label shift
    \(-\mathrm i\sigma\mapsto\tfrac c2-\mathrm i\sigma\):

Boundary kept: before, "... images of the recorded ones." (L494); after, the display
`\bar q_c=4^{n}(-1)^{n}s^{n}\,(\tfrac c2-\mathrm i\sigma)^{m}\,\mathrm e^{2nt}, \nu_c=...`
(L499-503) byte-identical. New:

```latex
Fibrewise, the defect equation
\(G_{n,j,\lambda}^{\dagger_c}\psi=\mu\psi\) with \(\mu=\pm\mathrm i\) reduces under
\(W_c\) to the recorded fibre ODE, with the defect label entering through two
slots. The flat-reduced convention reduces the \(\mu_c\)-adjoint by \(W_c\):
the reduced adjoint \(W_cG_{n,j,\lambda}^{\dagger_c}W_c^{-1}\) applies
\((-\partial_\tau-\tfrac c2)^m\), \(B^n\), \(\lambda-2-\tfrac c2-E\), so its symbol
slot obeys \(-\mathrm i\sigma\mapsto-\tfrac c2-\mathrm i\sigma\) (weighted
\(-\mathrm i\sigma-c\)) and its tail slot \(\lambda\mapsto\lambda-\tfrac c2\), the two
shifting together with drift minus slot \(\lambda\). The recorded convention
\(-\mathrm i\sigma\mapsto\tfrac c2-\mathrm i\sigma\) keeps the tail of the reduced
equation, so there drift minus slot is \(\lambda-c\); its symbol slot is the
flat-reduced one at deformation parameter \(-c\), equivalently
\(\sigma\mapsto-\sigma\) up to \((-1)^m\). Write \(\nu_{\mathrm h}\) for the value
of \(\nu\) at the flat-reduced slot; the recorded convention carries the pair:
```

Replace 2 (Block B), at L508-510 (pre off 70377, old 171 B, sha `50556f9a`, count 1).
Old (exact):

    By the isometry, the squared fibre norm is
    the recorded \(x=\mathrm e^{-2t}\) integral with \(\lambda\mapsto\lambda-\tfrac c2\)
    and \(\nu\mapsto\operatorname{Re}\nu_c\),

Boundary kept: before, the parity clause ending "... complementary sets of positive
measure in \((s,\sigma)\) when \(m\ge1\)." (L504-507, byte-identical); after, the display
`\int_0^\infty x^{\lambda-c/2-2}e^{-(\operatorname{Re}\nu_c/n)x^n}dx` (L511-514) and the
convergence clause "which converges if and only if \(\operatorname{Re}\nu_c>0\) and
\(\lambda>1+c/2\), with closed form" (L515-516) byte-identical. New:

```latex
By the isometry, the squared fibre norm of a defect
solution is the recorded \(x=\mathrm e^{-2t}\) integral with
\(\lambda\mapsto\lambda-\tfrac c2\) and \(\nu\mapsto\operatorname{Re}\nu\), where
\(\nu\) is \(\nu_c\) or \(\nu_{\mathrm h}\) according to the symbol-slot
convention; the recorded convention gives
```

(The displayed integral literally writes `\operatorname{Re}\nu_c`, so the kept sentence
L515 is read, and remains true, as a statement of the displayed recorded-convention
integral; the flat-reduced variant is covered by the `\nu_{\mathrm h}` clause and the
sign note below.)

Replace 3 (Block C), at L524-525 (pre off 71006, old 101 B, sha `adb05c71`, count 1).
Old (exact):

    and for \(p_c=n\), i.e. \(\lambda=n+1+c/2\), it
    equals \(1/\operatorname{Re}\nu_c\) for every \(c\);

Boundary kept: before, "The weight has a simple \(\Gamma\)-pole at the borderline
\(\lambda=1+c/2\), where the integral diverges logarithmically, " (L523-524); after,
" at \(c=0\) the threshold and the weight reduce to the recorded ones." (L525). New:

```latex
and for \(p_c=n\), i.e. \(\lambda=n+1+c/2\), the displayed weight
equals \(1/\operatorname{Re}\nu_c\) for every \(c\), the flat-reduced weight being
\(1/\operatorname{Re}\nu_{\mathrm h}\), equal to this at odd \(m\) and to its
negative at even \(m\ge2\);
```

Explicitly untouched in the spliced file (verified byte-identical, S9): conjugation
display L481-484; `mu_c`-adjoint display L485-486; rigidity L486-488; `G̃` display
L490-494; the `\nu_c` display L499-503; parity clause L504-507; norm display L511-514;
convergence clause L515-516; `w_c`/`p_c` display L517-522; `\Gamma`-pole clause head
L523; "at \(c=0\) the threshold..." L525; dichotomy L526-533; `m=0` clause L533-534;
lines/collar independence L535-537; closer "... they do not close Problem~A." L540
(closer count 12 unchanged); Problem A ledger label L15-20; and the entire paragraph 85
from its `\paragraph{Complexified label structure and matrix-side label actions.}`
anchor (byte-identical check, S9).

Stale passages elsewhere: searched all of `chapters/` for the old attribution
(`label shift`, `tfrac c2-\mathrm i\sigma`, `c/2-\mathrm i\sigma`): occurrences are
L497-498 (fixed by this package), L500/L502 (the kept displays, correctly introduced by
Block A), L569 (paragraph 85, already states the corrected relation "same datum at
deformation parameter `-c`", untouched), L591 (paragraph 85, explicitly
convention-qualified, untouched). No other restatement exists; no replacement needed
elsewhere.

## Verification scripts

All in `proposals/161-a-collar-slot-attribution-correction/`; run from the repo root with
`python -I`.

- `make_payload_r1.py` (out: `make_payload_r1.out`) - generator/splicer. Loads PRE via
  `pk.read(rel, sha1=, length=)` (aborts on drift), builds the three blocks from
  `payload_src_r1.tex` (LF source, marker-separated), runs `pk.check_payload` +
  `pk.guards` (19 kit controls, all fired), escape-survival guard (`ECTRL-FIRED
  escape-delta-rho`), three mutation controls for the hygiene asserts (`MCTRL` closer /
  old-attribution-restated / status-word), two join controls (`JCTRL` j1 invariant-byte,
  j2 attribution-return), closer-count guard (`KCTRL` 12 unchanged), bare-LF control
  (`ECTRL-FIRED bare-lf`); writes `insert-r1.tex` (CRLF) and `appH-spliced-r1.tex`, then
  re-runs for idempotency.
- `verify_161_r1.py` (out: `verify_161_r1.out`) - maths + text pack S1-S8 per "Research
  and reasoning", S9 byte invariants: PRE/POST sha, 14 kept-probe strings each once,
  displays `q̄_c`/`\nu_c` once, closer count 12, old-attribution count 1->0, three new
  phrases 0->once, status phrase count 3 unchanged, paragraph-85 tail byte-identical,
  outside-region identity `t1==t2` exact. Ten mutation controls, all fired (list below).
- `cert_r1.out` - out-of-repo compile certificate (487 pages).
- `pins161_r1.py` (out: `pins161_r1.out`) - sha1+size of every folder artifact and the
  folder digest (excludes `proposal-r*.md`, its own outputs, and `__pycache__` - a stray
  import cache left in the folder because a delete was declined by the permission system;
  it is not manuscript material and must not be integrated).

Reproduction pack (exact commands -> invariant outputs):

1. `python -I proposals/161-a-collar-slot-attribution-correction/make_payload_r1.py`
   -> `PRE   sha1 1e40050ce02b027607a2091635fb554b9b07656c  1020109 B`;
   `BLOCK A/B/C` lines at pre offsets 69616/70377/71006 (lines 495/508/524), counts 1;
   `INS   net +1133 B  (payload 1653 B sha 2923196f)`;
   `POST  sha1 6165a5eb9061e270c28425339c99031da39d9b51  1021242 B`; `IDEMPOTENT PASS`;
   `GEN PASS (kit controls fired; MCTRL 3, JCTRL 2, ECTRL 1, KCTRL 1, ECTRL-LF 1)`;
   19 `CTRL-FIRED` lines + 3 `MCTRL-FIRED` + 2 `JCTRL-FIRED` + `ECTRL-FIRED
   escape-delta-rho` + `KCTRL-FIRED closer-count (12 unchanged)` + `ECTRL-FIRED bare-lf`.
2. `python -I proposals/161-a-collar-slot-attribution-correction/verify_161_r1.py`
   -> `S1..S9 done: PASS=450 FAIL=0 FIRED=10 DEAD=0`, `VERIFY PASS`, and the ten named
   controls fired: `S1 wrong-c/2-adjoint`, `S2 naive-order`, `S3 flip-slot-drift`,
   `S3 wrong-drift`, `S4 tie-polarity`, `S5 slot-mix`, `S5 dropped-drift`,
   `S6 missing-p-condition`, `S7 even-m-sign`, `S8 dichotomy-boundary`.
   Key invariant values: involution round-trip 0; honest-adjoint vs `c=0`-adjoint-of-shift
   difference 0; recorded-vs-honest slot difference nonzero; `\nu_h=(\pm1)\bar\nu_c` tie
   residuals 0; ODE residuals 0 for matched pairs, nonzero for slot-mix/dropped-drift;
   Gamma integral closed form matches at convergent points, log/power growth at the
   dropped hypotheses; `p_c=n` weight `=1/a`; dichotomy flip at `c=2n` strict.
3. `python -I scripts/payload_kit.py cert "$TEMP/cert161b" chapters/appH-microscopic-proofs.tex=proposals/161-a-collar-slot-attribution-correction/appH-spliced-r1.tex --probe "the two shifting together with drift minus slot" --probe "the recorded convention carries the pair"`
   -> `CERT PASS`: `rc=[0, 0, 0, 0]`, undefined refs/citations 0, multiply defined 0,
   Overfull > 2.0pt: 0 (max 0.000pt), 487 pages, both probes `: 1`, injected
   trailing-space diff control `FIRED`, scratch tree removed. (A fresh scratch dir name
   is needed since the kit deletes it.)
4. `python -I proposals/161-a-collar-slot-attribution-correction/pins161_r1.py`
   -> the pin table and `FOLDER-DIGEST sha1 1cd5ba6d0b9767216000f0580e34bed9489262a2
   over 9 files` (digest deliberately excludes `proposal-r1.md` and the pins outputs so
   it is stable under this file's existence).

Pins (sha1, bytes), as of `pins161_r1.out`:

    f8690cae68211676bf56074187945442b4200b64       2957  TARGET.md
    6165a5eb9061e270c28425339c99031da39d9b51    1021242  appH-spliced-r1.tex
    484460561d2f63b017cb622c8d9ceff9324ba729        767  cert_r1.out
    32c19c994a87918f31d52ccdf799101821e6b172       1676  insert-r1.tex
    fb7375230a7d8ccb3ec1cb302a8202c3bde8a7c3       1386  make_payload_r1.out
    e8760e789a322a15e27408428e460782fb4eaeac       8062  make_payload_r1.py
    2d5208463be880ec13760a8befe027da6e13421b       1650  payload_src_r1.tex
    44464cc67beea017c3355be13ce7fdbc46a05c8b        555  verify_161_r1.out
    77dc0075fa263107cdd8dbbcb62748a509f7bd91      23373  verify_161_r1.py

Right margin: payload passed the kit `long-inline` guard (control fired); the full-book
cert reports 0 Overfull \hbox above 2 pt, so the package adds none.

## Decisions Taken

- Both-conventions framing in Block A (honest attribution first, recorded pair kept and
  labelled), because it is the minimal text that makes the sentence true while keeping
  every display, the dichotomy and convergence clauses, and paragraph 85 byte-identical,
  and because it matches the accepted 85 vocabulary exactly. Rejected: (a) rewriting the
  displays to the honest slot - violates the invariant scope, breaks the kept clauses
  referencing `\operatorname{Re}\nu_c` (L510, L513, L515, L518, L525, L534), and is
  already done conceptually in 85; (b) re-attributing the recorded pair to the symmetric
  shifted member `G̃` - false: `G̃` is symmetric/skew and its defect equation is
  `G̃\psi=\mu\psi`, not an adjoint-slot shift; (c) deleting the sentence - loses the
  self-consistency information for the recorded pair.
- Introduce `\nu_{\mathrm h}` as "the value of `\nu` at the flat-reduced slot" (the 85
  usage) and parameterise the norm clause by it, so the kept display and kept convergence
  sentence remain literally true of the displayed recorded integral; the even-`m` sign is
  recorded exactly where a reader needs it (`p_c=n` weight).
- Wording "keeps the tail of the reduced equation ... drift minus slot is `\lambda-c`"
  chosen so the recorded-convention drift-minus-slot matches accepted 160/85 verbatim in
  substance (`\lambda-c`), and "flat-reduced one at deformation parameter `-c`,
  equivalently `\sigma\mapsto-\sigma` up to `(-1)^m`" matches 85 L568-571.
- Kept the `m=0` clause and dichotomy untouched (verified still true in both conventions);
  no scope or label change.
- `__pycache__` in the folder: left in place (delete declined); excluded from pins and
  flagged as not-for-integration.

## Milestone assessment

Routine: an M3-route prior-claim correction (materially false attribution in integrated
text) with a full verification pack. No milestone trigger fires; no missing step is
closed.

## Status-label recommendation

Derived from the current sources: critical-path set at the full-GR / matrix-derived scope
is A, B, C, D1, E, F, G-derived, N; Problem A remains "Status: OPEN. Priority: CRITICAL
PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL." (quoted verbatim,
unchanged by this package). Proposed label changes: none.

## Author decision needed

None.

## Remaining open step

Problem A's recorded missing step is unchanged: the general matrix-to-modular map remains
unproved. To close the ordinal-84 paragraph's original target one would still need the
matrix-side derivation of the label data this chart-family computation only assumes; this
package only makes the chart-family statement correctly attributed. The paragraph still
closes "they do not close Problem~A." (count guard: 12 closers unchanged).

## Special instructions for the gatekeeper

- Re-derive the central chain independently: `G^{\dagger_c}=(-D-c)^mB^n(\lambda-2-c-E)`
  from the L485 anti-involution (reverse-order product rule), the honest reduced adjoint,
  and the root argument that `c/2-i\sigma` is not the honest slot (vanishing points
  `\mp ic/2` differ). The UNIT identity (honest reduced adjoint = `c=0`-adjoint of the
  displayed shifted family) is the sharpest check; see S2.
- You must NOT assert, and the payload does not assert, that the recorded pair
  `(\bar q_c,\nu_c)` solves the honest reduction at deformation parameter `+c`; it solves
  its own fibre ODE and equals the honest datum at `-c` (equiv. `\sigma\mapsto-\sigma` up
  to `(-1)^m`). Conversely the payload keeps the old phrase "recorded fibre ODE" for the
  ODE form only - the ODE shape is unchanged, only the slot differs.
- Paragraph 85 (L542+) must be byte-identical in any accepted splice (S9 anchor check);
  L591 is already convention-qualified and out of scope.
- Protocol 3(c): this package changes attribution prose only - no definition, assumption,
  scope statement or status passage is touched; the `status-word` guard must fire if a
  status word is injected into any block. Treat the full scan conservatively anyway; the
  live base (re-hashed today) is `1e40050c...` / 1,020,109 B.
- Probes: each probe string occurs exactly once post-splice. Do not use "flat-reduced"
  as a probe (paragraph 85 already uses it). If you re-run the cert, use a fresh scratch
  dir under `%TEMP%` outside the repo.
- Quadrature warning for re-derivation: `mpmath.quad` with sparse breakpoints silently
  corrupted these complex `e^{c\tau}`-weighted integrals (documented in S1); use dense
  breakpoints and an independent midpoint rule as the pack does.
- Integrator: apply only via `make_payload_r1.py` against the live base (PRE guard), then
  `python scripts/build_check.py`. No bib changes, no new labels, no status changes.
