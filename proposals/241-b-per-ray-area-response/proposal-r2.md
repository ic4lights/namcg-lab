# Proposal 241-b-per-ray-area-response, round 2

Revision round on the gatekeeper's `review-r1.md` verdict
(*ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: none | PROGRESS:
first | OPEN: 0/1*). `proposal-r1.md`, `payload_241_r1.tex`, `verify241_r1.py`,
`verify241_r1_output.txt` and `review-r1.md` are frozen and were not touched;
`JOURNAL.md` was appended to after a byte-identical backup.

## Result

The two required revisions are applied to the payload and the package is
re-certified. **No mathematics changed.** The r1 derivation, its 12 checks and
11 positive controls are untouched and re-run byte-identically; the r2 payload
differs from the r1 payload by seven documented byte edits: two wording
corrections of a mis-stated criterion (F1), one false precision claim (F2), two
sum-bound clarifications (F3) and two light hedges matching the proposal's own
claim classifications (F6).

The result recorded for the manuscript is unchanged and remains a **bounded
obstruction**: the item-240 certified per-ray root set does not determine the
per-ray heat-trace constant through the Bessel-sum representation on the data
sets checked, the deficit is the missing uniform-cone zero angular channel, and
the missing ingredient is named as the radial (apex) contribution. No area
response is computed, no clause of T1, T2 or T3 is delivered, and Problem B is
not advanced.

## Target and status

**Problem:** B, replica Ward identity (`chapters/appH-microscopic-proofs.tex`,
`\section{Problem B: replica Ward identity}`, label `sec:status-B`).

**Current ledger label (appH L2202-2205, re-read live in r2):**
"Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. The
first-law identity is established, but the stationarity condition for the tensor
block is not derived."

**Original target (appH "Missing step", L2225-2234):** derive from the
microscopic dynamics the entanglement-stationarity condition
\(\delta S_D=0\) for the allowed fixed-volume variations, and establish the area
contribution and its relation to the *emergent* metric without presupposing that
metric or the fluctuation split of Chapter 5.

**Frontier edge:** `B.nonblock-h2-per-ray-area-response` (chain-3 head, rank 10).
Its own honest limit, recorded in `reports/graph/frontier.yaml`: a success
delivers clause T2 on the per-ray class only; it does not deliver the
stationarity T1, does not supply the map T3, and closes nothing in Problem B.

**Dependencies:** the item-240 certified class (C1-C5); for a DERIVED status of
B, Problem A (ch17 gating: a derivation of B invoking `ass:dictionary` is
DERIVED only after Problem A) and the Problem F map.

**Classification: PROGRAMME-CONDITIONAL.** The package is a bounded obstruction
plus a named missing ingredient; it is not a derivation of any clause of the
original target. Labels are frozen; nothing here proposes a label change.

## Source reading

Digest + targeted reads. Read in full this round: `review-r1.md` (all 119 lines,
including the "Corrected snippet" section); `payload_241_r1.tex` (all 17 lines);
`scripts/payload_kit.py` L1-450 (guard regexes, `GuardConfig`, `guards`,
`escape_survival`, `positive_controls`, `check_payload`, `splice_before`,
`splice_report`, `compile_cert`, `selftest`); `chapters/appH-microscopic-proofs.tex`
L2196-2246 (the Problem B ledger label and missing step), L2262-2283 (the
item-235 record, re-read to settle F4), and the live anchor passage;
`namcg-book7.tex` L136-151 (appendix / `\include` / backmatter structure, used
only to interpret the page-count delta); `reports/ledger.md` entries 235-240
(the escape-tail false-positive class and the item-240 certificate precedent).
No file was unreadable. No full scan is claimed; none is required (r2 is
wording-only: no definition, assumption, scope statement or status passage
changes).

## Research and reasoning

### F1 (major, required) - ADOPTED verbatim, bounded to the checked data

The r1 payload used "no channel below \(\mu=1\)" as the criterion separating the
two divergence regimes. The gatekeeper is right that this is contradicted by the
package's own data: the sqrt-divergent sets carry channels below
\(\mu=1\) - \(\mu_{\min}=0.44884\) for the verify C7/C8 set 1 and
\(0.97968,\ 0.99625,\ 0.97656\) for the dichotomy diagnostics' cases 2-4 -
and only \(\mu_{\min}\approx0.17\) plus the \(\sigma=0\) family show the
logarithmic regime. The parenthetical "so that
\(\operatorname{tr}M(0)\neq2\)" was a false equivalence in both directions.

Both sentences are replaced by the review's corrected snippets (review-r1.md
L102 and L111). **Unicode conversion, recorded as required by the dispatch:**
each snippet contains two U+2014 EM DASH characters. The payload must stay
ASCII-only, so each em dash was rendered as the three-byte ASCII TeX em dash
`---`, keeping the single spaces on either side exactly as in the snippet. No
other character was altered: the corrected content is otherwise verbatim, and
`gen241_r2_output.txt` shows the two replacements as single byte-level
operations.

Two deliberate constraints were honoured:

- **"the same on every data set checked" is kept.** It is not strengthened to a
  universality claim (review F7: the universality of \(-(2\pi)^{-1/2}\) beyond
  the three checked sets is untested; the pack's root-scan policy would not
  detect tightened root pairs). A regression guard `universality-claim` now
  fails the payload on `(for|on) every data set` not followed by ` checked`.
- **The criterion is restated as a measured fact, bounded to the three checked
  data sets**, exactly as the review's snippet does: "the three data sets checked
  have \(\operatorname{tr}M(0)\neq2\), smallest root \(\mu_{\min}\ge0.44\), and
  positive-root sum equal to the uniform sum minus its \(\mu=0\) term". Each of
  those three clauses is a measurement the pack already makes (checks C7, C8),
  not a new assumption.

**Edit E1 (payload line 8).** Before:

```
When the root set carries no channel below \(\mu=1\), so that \(\operatorname{tr}M(0)\neq2\) and the zero angular channel of the uniform cone has no per-ray counterpart, the integral diverges, and the coefficient of the divergence is the same on every data set checked while the additive constant is data dependent:
```

After:

```
When the certified roots carry no channel near the bottom of the spectrum standing in for the uniform cone's zero angular channel --- the three data sets checked have \(\operatorname{tr}M(0)\neq2\), smallest root \(\mu_{\min}\ge0.44\), and positive-root sum equal to the uniform sum minus its \(\mu=0\) term --- the integral diverges, and the coefficient of the divergence is the same on every data set checked while the additive constant is data dependent:
```

**Edit E2 (payload line 13).** Before:

```
Where the data do carry a channel below \(\mu=1\), that deficit is cancelled at leading order and a second, data-dependent logarithmic divergence remains, with \(\mathrm dC_{\mathrm{ray}}/\mathrm d\log X\) constant in \(X\), inherited from the displacement of the certified roots from the uniform lattice.
```

After:

```
Where the data do carry a channel close to \(\mu=0\) --- the sub-family checked has \(\mu_{\min}=0.17\) --- that deficit is cancelled at leading order and a second, data-dependent logarithmic divergence remains, with \(\mathrm dC_{\mathrm{ray}}/\mathrm d\log X\) constant in \(X\), inherited from the displacement of the certified roots from the uniform lattice.
```

### F2 (minor, required) - ADOPTED

**Edit E3 (payload line 14).** Before: `each to \(10^{-11}\) or better`
After: `each to \(1.5\times10^{-11}\) or better`

The r1 claim was false at \((n,a)=(3,0.2)\), where the verify C6 difference is
\(1.40\times10^{-11}\). The gatekeeper's bound \(1.5\times10^{-11}\) covers all
five checked pairs.

### F3 (minor, optional) - ADOPTED

The display summed over \(\mu_k>0\) while the uniform sentence in the same
paragraph includes the \(\mu=0\) channel with \(d=1\); applied literally to
uniform data the equation would omit \(I_0\) and not reproduce the plane
identity. The pack's own C5 already includes the zero channel, so adopting the
clarification needs no pack change.

**Edit E4 (payload line 2).** `at a certified root \(\mu_k>0\)` ->
`at a certified root \(\mu_k\ge0\)`.

**Edit E5 (payload line 5).** `\sum_{\mu_k>0}` -> `\sum_{\mu_k\ge0}`.

Immaterial for per-ray data, which carry no zero root; it makes the uniform
reduction follow from the same equation.

### F4 (minor, observation) - RECORDED, no manuscript impact

`proposal-r1.md` cites the limit-point / limit-circle record at "L2274-2278" in
three places (lines 183, 225 and 431 of the frozen file). **The record is at
`chapters/appH-microscopic-proofs.tex` L2267-2273**, re-read live in r2
(excerpt, L2267-2270):

```
\(\tau\neq1\) no integer is a root. Per angular eigenvalue the radial operator
is \(-\partial_r^2-r^{-1}\partial_r+\mu^2r^{-2}\), with indicial exponents \(\pm\mu\);
under \(u=\sqrt r\,R\) it is \(-\partial_r^2+c\,r^{-2}\) with \(c=\mu^2-1/4\), which is
limit point at the apex exactly for \(\mu\ge1\) and limit circle for \(0\le\mu<1\).
```

L2274-2278 is the \(\tau=1,\ \sigma<0\) branch statement (the registered no-go
class), a different record. `proposal-r1.md` is frozen, so the correction is
recorded here and in `JOURNAL.md`; the payload never cited a line number, so
there is no manuscript impact. **The corrected citation is L2267-2273.**

### F5 (minor, observation) - NOT APPLIED (pack frozen)

The `C9-ctrl` label in `verify241_r1.py` reads "the generic (mu_min>1) data"
while `generic[0]` has \(\mu_{\min}=0.44884<1\). The control's teeth are intact
as a sqrt-versus-log discriminator and it fires. The orchestrator's
recommendation was to leave the pack frozen; `verify241_r1.py` was therefore not
touched (its sha1 is unchanged and its re-run output is byte-identical). The
label's mis-statement is the same one F1 removes from the manuscript text, and
it is recorded here rather than fixed in a frozen artifact. If a future round
opens the pack, the byte-copy-before-edit procedure (item-118 N12) applies.

### F6 (minor, observation) - ADOPTED as a light hedge

The review notes that two declarative sentences state what the claim table
classifies as conditional (#11) and conjecture (#12). Both are hedged, using the
review's own suggested wording.

**Edit E6 (payload line 14).** Before:
`The obstruction belongs to the representation and not to the class.`
After:
`The evidence indicates that the obstruction belongs to the representation rather than to the class.`

**Edit E7 (payload line 15).** Before:
`and they locate the missing ingredient in the radial contribution at the apex of the sub-unit channel, which the trace condition does not capture.`
After:
`and they point to the radial contribution at the apex of the sub-unit channel as the missing ingredient, which the trace condition does not capture.`

**"sub-unit channel" is deliberately kept.** It is *not* the divergence-regime
criterion F1 removes. It names the limit-circle range \(0\le\mu<1\) of the
apical radial operator, a separate fact recorded at appH L2267-2273, and it is
where the missing ingredient is located. Dropping it would have removed
information rather than hedged a claim; the hedge is carried by
"point to ... as the missing ingredient" instead of "locate ... in".

### F7, F8 (minor, observations) - RECORDED, no action

**F7.** The root-scan policy is complete for the three generic sets over the
full integral ranges, so F1-F3 do not affect the pack's numbers; universality of
the coefficient beyond those sets stays untested. The payload's "every data set
checked" phrasing is kept and is now protected by the `universality-claim`
regression guard.

**F8.** "they hold for every \(n\ge1\)" stays a scope statement: the numerical
verification covers \(n=1,2\) (divergence) and \(n=1,2,3\) (uniform reductions),
and the \(n\)-independence rests on the structural mechanism (the zero-channel
deficit and the \(2n\)-versus-\(n\) density match are \(n\)-independent).

### The record correction that follows from F1

`proposal-r1.md`'s own Result section (paragraph 1, "When the root set carries
no channel below `mu = 1` (equivalently `tr M(0) != 2` ...)", and paragraph 3,
"Where the data do carry a sub-unit channel") carries the same mis-statement.
That file is frozen, so the correction lives here: **the criterion is not
\(\mu=1\); the measured separator on the checked data is whether the root set
carries a channel shadowing the uniform zero channel, and the exact threshold is
not established by the checked data.** The payload - the only text that reaches
the manuscript - states the corrected, data-bounded version.

### Literature

No new citation is introduced and no BibTeX entry changes, so no `citecheck`
run is required. The scout routes R2 (metric graph) and R3 (zeta-determinant)
remain leads recorded as "not independently verified" in `proposal-r1.md`
(claim #13); r2 adds nothing to them.

## Claim classification

Unchanged from `proposal-r1.md` except as noted. The r1 table is not reproduced
here; the entries affected by r2 are:

| # | Claim (r2 wording) | Class |
|---|-------|-------|
| 8 | \(C_{\mathrm{ray}}(X)=-(2\pi)^{-1/2}\sqrt X+O(1)\) on the three generic certified sets | established (numerical, three data sets); universality beyond them **conjecture** |
| 9 | Logarithmic divergence with data-dependent coefficient where the data carry a channel close to \(\mu=0\) | established (numerical, one sub-family); generality **conjecture** |
| 11 | The obstruction is a representation defect rather than a property of the class | **conditional** (the \(\sigma=0\) continuity argument); the payload now says "the evidence indicates" |
| 12 | The missing ingredient is the apex (radial) contribution in the sub-unit (limit-circle) channel | **conjecture / mechanism**, supported by the limit-circle record at **L2267-2273** (F4-corrected); not derived; the payload now says "they point to ... as the missing ingredient" |
| 14 (new) | The corrected regime criterion is a measured fact on the three checked data sets, not a threshold theorem | established (numerical, the checked sets); the *exact* separator is **unresolved** |

Claims 1-7, 10 and 13 are unchanged. Nothing is upgraded.

## Proposed changes

One insertion, one file. **This replaces the r1 "Proposed changes" block in
full**: the anchor, the splice rule, the new label and the file are identical;
only the payload bytes and the POST prediction change.

**File:** `chapters/appH-microscopic-proofs.tex`
**Payload:** `proposals/241-b-per-ray-area-response/payload_241_r2_canonical.tex`
(3,751 B, sha1 `f931ab126fc05a44e9ec43facdb4ba52d43768be`, 16 CRLF pairs, UTF-8
without BOM, ASCII-only, trailing blank line embedded: final bytes
`...remains open.\r\n\r\n`).

**Generator:** `proposals/241-b-per-ray-area-response/gen241_r2.py`
(11,273 B, sha1 `446a509a33ca81db5e2e8990c343e5b8c5dacee4`) applies the seven
edits E1-E7 to the frozen `payload_241_r1.tex` (sha1
`a93ff9aea7a4571136fa7a010e98f87ac7e6a99f`), asserting for each that the
before-text occurs exactly once and the after-text is absent, and emits the
canonical file deterministically. Net effect \(+246\) B
(\(3{,}505 \to 3{,}751\)). Two consecutive runs give a byte-identical canonical
file (sha1 `f931ab126fc05a44e9ec43facdb4ba52d43768be`) and a byte-identical
saved log (`gen241_r2_output.txt`, 2,614 B, sha1
`9fc6af132d2d321d22e4b8724205d512edf7366b`).

**Anchor** (byte-copied from the live tree, occurs exactly once, count verified
`=1` at byte offset 352,780, appH line 2,475):

```
\paragraph{Which first law is established (conditional; not closure).}
```

The period is **outside** the closing paren: the live bytes are
`(conditional; not closure).}` with `)` before `.`.

**Splice:** pure insertion of the payload immediately before the anchor. The
payload ends `\r\n\r\n`, so the join is `...Problem~B.\r\n\r\n` + payload +
`\paragraph{Which first law...`, giving one blank line on each side. Nothing is
removed or replaced; the item-240 paragraph at L2447-2473 and the "Which first
law" paragraph are both kept verbatim.

**New label:** `eq:per-ray-bessel-sum` - verified absent as both `\label` and
`\ref` in every `chapters/**/*.tex` (re-checked live in r2 by
`payload_kit.chapter_labels()`). One `\eqref` to it, inside the payload.

**POST prediction, recomputed from scratch (the r1 prediction is superseded, not
carried forward):** size `1,376,052 = 1,372,301 + 3,751`; sha1
`817b678badc8904ef0369c732b73d6e44f8590b2`; CRLF `7,033 = 7,017 + 16`.
Computed by `payload_kit.splice_before` and independently by slicing
`pre[:i] + payload + pre[i:]`; the two agree. No repository file was written.

**Payload text** (also on disk at the path above; the seven changed spans are
E1-E7 above and are the only differences from the r1 payload):

```latex
\paragraph{The per-ray heat-trace constant is not the Bessel sum over the certified roots (bounded obstruction; not closure).}
Keep the setting of the paragraphs on the per-ray transmission data and on the equivariance classes of the ray data: the flat cone of angle \(2\pi n\), the scalar field without matrix fibre, the Wronskian-conserving jumps \(\tau_j>0\) and \(\sigma_j\) real at the \(2n\) rays, and the certified roots of \(\operatorname{tr}M(\mu)=2\). Write \(d_k=\dim\ker(M(\mu_k)-\mathbb I)\) at a certified root \(\mu_k\ge0\). The spectral input recorded for the area contribution is the substitution of those roots into the Bessel-sum representation of the constant term of the heat trace on the cone,
\begin{equation}
  C_{\mathrm{ray}}
  =\frac12\int_0^\infty\!\mathrm dx\,\Bigl[\mathrm e^{-x}\sum_{\mu_k\ge0}d_k\,I_{\mu_k}(x)-n\Bigr].
  \label{eq:per-ray-bessel-sum}
\end{equation}
For uniform data this is the representation used above: the root \(\mu=0\) has \(d=1\), because \(M(0)\) is then a non-trivial shear, and each root \(\mu=m/n\neq0\) has \(M=\mathbb I\) and \(d=2\), so the sum is \(\mathrm e^{-x}\bigl[I_0(x)+2\sum_{m\ge1}I_{m/n}(x)\bigr]\). \emph{On generic certified data the substitution does not define a convergent constant term.} When the certified roots carry no channel near the bottom of the spectrum standing in for the uniform cone's zero angular channel --- the three data sets checked have \(\operatorname{tr}M(0)\neq2\), smallest root \(\mu_{\min}\ge0.44\), and positive-root sum equal to the uniform sum minus its \(\mu=0\) term --- the integral diverges, and the coefficient of the divergence is the same on every data set checked while the additive constant is data dependent:
\begin{equation}
  C_{\mathrm{ray}}(X)
  =-\frac{1}{\sqrt{2\pi}}\,\sqrt X+O(1)\qquad\mbox{as }X\to\infty.
\end{equation}
The mechanism is that missing channel. The certified roots carry the asymptotic density of the uniform cone and reproduce all of its non-zero channels, but the uniform cone also carries the channel \(\mu=0\), whose radially traced term \(\mathrm e^{-x}I_0(x)\) behaves as \((2\pi x)^{-1/2}\) and is not integrable at infinity, and it is exactly the deficit. Where the data do carry a channel close to \(\mu=0\) --- the sub-family checked has \(\mu_{\min}=0.17\) --- that deficit is cancelled at leading order and a second, data-dependent logarithmic divergence remains, with \(\mathrm dC_{\mathrm{ray}}/\mathrm d\log X\) constant in \(X\), inherited from the displacement of the certified roots from the uniform lattice.
The evidence indicates that the obstruction belongs to the representation rather than to the class. The same computation reproduces the uniform constants: the plane identity \(\sum_{m\in\mathbb Z}\mathrm e^{-x}I_{|m|}(x)=1\) at \(n=1\), the flat-cone term \(\tfrac1{12}(1/n-n)\) at \(n=1,2,3\), and the twisted constant \(B_2(a)/(2n)-n/12\) at five pairs \((n,a)\), each to \(1.5\times10^{-11}\) or better. On the sub-family \(\sigma=0\), \(\tau=(1\pm d)\), whose roots approach \(\mu=0\) as \(d\to0\), the integral converges and \(C_{\mathrm{ray}}\) vanishes to second order in \(d\).
These statements are for the flat cone model, the scalar transmission data and the representation \eqref{eq:per-ray-bessel-sum}, and they hold for every \(n\ge1\). They identify the certified root set as not determining the heat-trace constant of the per-ray class, and they point to the radial contribution at the apex of the sub-unit channel as the missing ingredient, which the trace condition does not capture. They compute no area response, they supply no clause of the stationarity or of the map, and they add no closure to the missing step of Problem~B, which remains open.
```

**Stale passages elsewhere:** none. As in r1, the passage the payload constrains
(appH L2466-2469, the spectral input recorded for the area contribution) is not
edited; the payload states the bounded result next to it. The optional
one-clause pointer at L2469 remains a separate, smaller edit and is not proposed
here.

**Right-margin scan:** `marginscan241_r2.py` compiles the canonical payload in a
minimal document carrying the manuscript's line-breaking parameters (7in x 10in
geometry, lmodern, microtype, amsmath/amssymb/amsthm/mathtools, setspace 1.12,
`\emergencystretch=2em`), two `pdflatex -interaction=nonstopmode
-halt-on-error` passes. Scratch directory
`C:\Users\redgi\AppData\Local\Temp\margin241r2__7ulgawa\` (left in place for
author cleanup; the r1 directory `margin241r1` also remains). Result:
**0 Overfull \hbox, 0 Underfull \hbox, 0 undefined references**, PDF produced.
Threshold 2 pt: **PASS**.

## Verification scripts

All under `proposals/241-b-per-ray-area-response/`.

| script | what it checks |
|---|---|
| `gen241_r2.py` | applies E1-E7 to the frozen r1 payload with exactly-once assertions; byte invariants (ASCII-only, CRLF-only, no BOM, trailing blank embedded, no double blank, no trailing whitespace); `payload_kit` guards + positive controls under the r2 GuardConfig; four project-specific regression guards with injected mutations; `escape_survival` against the delta predicted by the seven raw-string edits; PRE pin, anchor count/offset/period, splice and independent POST recomputation |
| `marginscan241_r2.py` | minimal-document compile of the canonical payload; Overfull/Underfull \hbox scan at the 2 pt threshold |
| `cert241_r2.py` | out-of-repo compile certificate on the spliced file with ten text probes |
| `fencecheck241_r2.py` | extracts the `latex` fence from `proposal-r2.md` and asserts it is the canonical payload plus its embedded trailing blank line, byte for byte |
| `snippetcheck241_r2.py` | extracts the two corrected snippets and the two "from" texts from `review-r1.md` (L102, L111, L98, L107) and asserts that the ASCII-converted snippets occur verbatim in the canonical payload, that the unconverted U+2014 forms do not, and that both "from" texts are substrings of the frozen r1 payload |
| `verify241_r1.py` (frozen) | the r1 mathematics: 12 checks, 11 injected-error positive controls |

Saved outputs: `gen241_r2_output.txt`, `marginscan241_r2_output.txt`,
`cert241_r2_output.txt`, `cert241_r2_baseline_output.txt`,
`fencecheck241_r2_output.txt`, `snippetcheck241_r2_output.txt`,
`verify241_r1_rerun_r2_output.txt`, `payload_kit_selftest_r2_output.txt`.

### Reproduction pack

Run from `proposals/241-b-per-ray-area-response/`. Every command is
`python -I <script>`; none writes to the repository.

```
python -I gen241_r2.py
```
Expected invariant lines:
`edits: 7 applied, net +246 B, expected 3751 B, got 3751 B`;
`payload guards: CLEAN`; 25 lines of the form `CTRL-FIRED ...` (21 kit controls
plus the four regression guards); `escape_survival` deltas
`\ge (2,5,3)`, `\min (0,2,2)`, `\mu (11,13,2)`, `\times (0,1,1)` equal to the
predicted `{'\min': 2, '\ge': 3, '\mu': 2, '\times': 1}`;
`anchor: count 1, byte offset 352780, appH line 2475, period outside the closing paren: True`;
`POST prediction for integration: sha1 817b678badc8904ef0369c732b73d6e44f8590b2  1376052 B  CRLF=7033`;
`wrote payload_241_r2_canonical.tex  sha1 f931ab126fc05a44e9ec43facdb4ba52d43768be  3751 B  CRLF=16  lines=17`.

```
python -I marginscan241_r2.py
```
Expected: `MARGIN SCAN PASS (no Overfull \hbox above 2.0 pt)`, with
`Overfull \hbox: 0` and `Underfull \hbox: 0`.

```
python -I cert241_r2.py
```
Expected (takes several minutes; three `pdflatex` passes plus `bibtex` over
the whole manuscript, in a scratch directory outside the repository):
`rc=[0, 0, 0, 0]`; `undefined citations: 0, undefined references: 0, multiply
defined: 0`; `Overfull hbox: total 0, > 2.0pt 0, max 0.000pt`; ten probe lines
each `: 1`; `control (trailing space injected): git diff --check rc=2 -> FIRED`;
`CERT PASS`.

```
python -I fencecheck241_r2.py
```
Expected: `FENCE CHECK PASS`, with
`fence + embedded trailing blank line == canonical payload : True`. This is the
fast mechanical check that the text proposed for integration is exactly the
certified payload.

```
python -I snippetcheck241_r2.py
```
Expected: `SNIPPET IDENTITY CHECK PASS`, with both snippets reported as
verbatim-after-conversion and both "from" texts as substrings of the r1 payload.
This is the mechanical form of gatekeeper instruction 1.

```
python -I verify241_r1.py
```
Expected, and the output must be **byte-identical** to the frozen
`verify241_r1_output.txt` (sha1 `d71a177ed1b58f58aea97be72b3ac44d4c9ffd12`):
`12/12 checks passed;  11/11 positive controls fired` and
`ALL CHECKS PASSED / ALL CONTROLS FIRED`. Confirmed in r2: the re-run output
`verify241_r1_rerun_r2_output.txt` has that sha1.

```
python -I ../../scripts/payload_kit.py selftest
```
Expected: `SELFTEST PASS (23 positive controls fired; splice/replace/bib invariants hold)`.

### Certification results (R4-R8)

- **R4 - guards with positive controls.** `payload_kit.check_payload` on the
  canonical payload: guards **CLEAN**; **21/21** kit positive controls FIRED,
  including `escape-tail` (the item-144 corruption class) and `orphan-name` /
  `double-backslash-cmd`. Four project-specific regression guards were added
  through `extra_forbidden`, each with an injected mutation that must fire:
  `F1-mu1-criterion`, `F2-old-precision`, `F3-strict-bound`,
  `universality-claim` - **4/4 FIRED**. Total **25/25**. Backslash survival:
  `escape_survival(r1, r2)` equals the multiset delta predicted by the seven
  raw-string edits exactly (`\ge +3`, `\min +2`, `\mu +2`, `\times +1`), which
  is the check that no generator string ate a backslash. The ledger ## 235
  false-positive class (an ordinary English word at a line start tripping
  `escape-tail`) does not apply: no payload line begins with a fragment of that
  list, and the guard is clean on the unmodified payload.
  `payload_kit.py selftest`: **PASS, 23 controls**.
- **R5 - GuardConfig adapted to this payload.** `start=b'\paragraph{'`;
  `closer=b'they add no closure to the missing step of Problem~B, which remains open.\r\n\r\n'`
  (this payload's distinct closer, not the items 237-240 one);
  `closer_token=b'which remains open.'` (payload count 1);
  `labels = chapter_labels() | {b'eq:per-ray-bessel-sum'}`;
  `allow_new_labels=True`; `cite_keys=None` (no citation); `ascii_only=True`;
  `max_inline=90`; `closure_check=True`; `escape_checks=True`;
  `allow_inline_split=False`.
- **R6 - out-of-repo compile certificate.** `cert241_r2.py`: scratch
  `C:\Users\redgi\AppData\Local\Temp\cert241r2_q956leof` (outside the
  repository, removed afterwards). `pdflatex; bibtex; pdflatex; pdflatex`
  **rc = [0,0,0,0]**; undefined citations **0**; undefined references **0**;
  multiply-defined **0**; bibtex `Warning--` **0**; Overfull \hbox total **0**,
  \(>2.0\) pt **0**, max **0.000 pt**; output **583 pages**. Ten text probes,
  each found exactly once: the new paragraph head; both corrected regime
  sentences ("When the certified roots carry no channel near the bottom of the
  spectrum", "Where the data do carry a channel close to"); their detail clauses
  ("the three data sets checked have", "and positive-root sum equal to the
  uniform sum minus its", "the sub-family checked has"); the corrected F2
  sentence ("each to 1.5"); both F6 hedges; and the unchanged neighbourhood of
  the F3 edit ("On the sub-family"). Throwaway-repo `git diff --check` rc = 0
  with the trailing-space control FIRED. **CERT PASS.**
  **Baseline control:** the same certificate with no replacement gives
  `cert241_r2_baseline_output.txt` - 581 pages, 0 overfull, rc [0,0,0,0]. The
  spliced build therefore adds 2 pages with no new margin breach; the payload
  alone renders to 2 pages in the minimal document, which accounts for the
  delta.
- **R7 - splice accounting.** PRE re-verified live and unchanged:
  `b6bc2d8609eecbc1cd56d53b46c5e6b822e862c8`, 1,372,301 B, 7,017 CRLF pairs.
  Anchor byte-copied from the live file, count 1, offset 352,780, appH line
  2,475, period outside the closing paren. `splice_before` POST independently
  recomputed by slicing: identical. POST prediction **1,376,052 B**, sha1
  `817b678badc8904ef0369c732b73d6e44f8590b2`, CRLF 7,033, payload occupying
  POST lines 2,475-2,490.
- **R8 - record hygiene.** `JOURNAL.md` byte-copied to
  `JOURNAL_241_r1_backup.md` (6,268 B, sha1
  `795fa0c58a69b977982eb8b2191428f8d9469ad1`) and asserted byte-identical
  **before** the append; the append records all r1 pins, the r2 pins, the
  deviation from the dispatch's `scratch/` path, every finding disposition and
  the certification results. `JOURNAL.md` was then appended to twice more, both
  times addenda: one recording two cosmetic fixes to `gen241_r2.py` made after
  the first append (a dead variable, and an unsorted dictionary whose `repr`
  order followed Python's hash randomisation and made the saved generator output
  non-reproducible), and one recording the final artifact pins. The canonical
  payload is unaffected by either fix. `JOURNAL.md`'s final pin is recorded in
  its own last addendum, because pinning it from this file would be circular.

## Decisions Taken

1. **E7 keeps "sub-unit channel".** The review's F6 hedge was adopted with the
   review's own wording ("they point to ... as the missing ingredient"), but the
   phrase "sub-unit channel" was *not* replaced. Reason: it names the limit-circle
   range \(0\le\mu<1\) of the apical radial operator (appH L2267-2273), which is
   a separate verified fact and the actual location of the named missing
   ingredient; it is not the divergence-regime criterion F1 removes. Rejected
   alternative: "the lowest angular channel" (tried first in the generator, then
   reverted) - it would have deleted information and invited the reading that the
   missing ingredient sits only in the channel closest to zero, which the data do
   not show.
2. **F3 adopted in both places rather than by a zero-channel clause.** The
   review offered either writing \(\mu_k\ge0\) or adding a clause about the
   \(d=1\) zero channel. The bound change is two bytes, needs no pack change
   (C5 already includes the zero channel) and makes the uniform reduction follow
   from the displayed equation. Rejected alternative: the extra clause - it would
   lengthen the sentence the margin scan already has to accommodate, for the
   same content.
3. **F5 not applied.** The pack stays frozen per the orchestrator recommendation;
   the label's mis-statement is recorded here and in the JOURNAL. Rejected
   alternative: editing `verify241_r1.py` - it would break the byte-identity of
   the frozen output and force a re-pin of a frozen artifact for a comment.
4. **F6 adopted as a hedge, not a retraction.** Claims #11 and #12 are conditional
   and conjectural in the r1 claim table; the payload now says so. Rejected
   alternative: leaving the declarative wording (the review did not require a
   change) - the hedge costs 34 bytes and removes a reading in which a conditional
   is presented as established.
5. **The em-dash conversion is `---` with the snippet's own spacing**, not a
   restructure. The dispatch allowed either; keeping the snippet's syntax makes
   the "verbatim except for the dash" claim mechanically checkable by the
   gatekeeper.
6. **The r1 Result section's mis-statement is corrected by record, not by
   editing `proposal-r1.md`.** The file is frozen; the correction is stated in
   "The record correction that follows from F1" above.

## Milestone assessment

**Routine.** No `MILESTONE.md` trigger applies. r2 applies two required wording
revisions and adopts or records six optional findings (F3 adopted, F4 recorded,
F5 not applied, F6 hedged, F7 and F8 recorded) to a payload whose mathematics
was already accepted; it derives no new step, closes no dependency, and changes no
status, scope or label. The package remains a bounded obstruction on the
per-ray class with the missing ingredient named.

## Status-label recommendation

Critical-path list re-derived from the current manuscript (appH L2202-2205 for
Problem B; the Chapter 17 criterion and the problem-ledger appendix for the
rest): at the current full-GR / matrix-derived scope, Chapter 17 requires A, B,
C, D1, E, F, G-derived and N. **Affected labels: none.** Problem B stays
OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. No label edit is proposed and
none was made.

## Author decision needed

**None.** Every open question from r1 was resolved within the proposal by the
decisions recorded above. The two items that would need an author decision -
the F5 pack edit (a frozen artifact) and the optional L2469 pointer - are
recorded as not taken, with reasons.

## Remaining open step

Unchanged from `proposal-r1.md`, and unchanged by r2:

To close the original target on the per-ray class, one needs the **radial
(apex) contribution in the limit-circle angular channels** - the self-adjoint
extension of \(-\partial_r^2-r^{-1}\partial_r+\mu^2r^{-2}\) for
\(0\le\mu<1\), which the trace condition \(\operatorname{tr}M(\mu)=2\) does not
select - computed on the per-ray transfer data, and shown to reproduce
\(\tfrac1{12}(1/n-n)\) at uniform data. That is avenue 1 of the review's ranking
and the direct repair. Regularizations and further data sets do not substitute
for it: the r1 `I_0` counterterm attempt was rejected (residual
drift \(\sim10^{-3}\) per 150 in \(X\); it over-corrects the convergent
sub-family).

Still open, ranked derivation-first, exactly as in `proposal-r1.md`:

1. **Apex-channel completion** (positive-aimed; the direct repair). Success
   criterion: a finite \(C_{\mathrm{ray}}\) on generic certified data reproducing
   \(\tfrac1{12}(1/n-n)\) at uniform data.
2. **Gelfand-Yaglom / zeta-determinant route** (lead only, not independently
   verified): the spectral determinant of the per-ray radial operator straight
   from the transfer matrix; the item-240 \(n=2\) closed form makes the first
   non-uniform instance computable.
3. **Metric-graph heat trace** (lead only, not independently verified).
4. Root analysis of \(\operatorname{tr}Q=\pm2\) beyond \(n=2\) (negative-aimed;
   on the record, not proposed while 1-3 are open).
5. Per-ray analogue of the item-235 \(\tau=1\) imaginary-\(\mu\) branch
   (negative-aimed; outside the registered no-go class; unresolved).

Within-core routes could relax the model-class hypotheses (jumping potentials,
matrix fibre, Dirac sector); named, not originated here.

**Not delivered by this package:** any area-response coefficient; clause T1
(stationarity); clause T3 (the map \(g^{(0)}\to g\)); any closure of Problem B.

## Special instructions for the gatekeeper

**Scope limits.** r2 is a revision round. It originates no mathematics. The
only new content is the two corrected regime sentences (the gatekeeper's own),
one precision bound, two sum-bound characters, two hedges, and the records.
Please verify:

1. **E1/E2 are the review's snippets.** Compare `payload_241_r2_canonical.tex`
   lines 8 and 13 against `review-r1.md` L102 and L111 character by character,
   allowing only U+2014 -> `---`. The conversion must be the *only* difference;
   any rewording is a defect. `snippetcheck241_r2.py` does this mechanically and
   is the fast route; the character-by-character read is still worth doing once.
2. **"the same on every data set checked" is present and not strengthened.**
   The `universality-claim` regression guard enforces this mechanically; check
   that it is not vacuous (its injected control fires).
3. **F1 is fully removed, not narrowed.** The payload must contain no criterion
   of the form "channel below \(\mu=1\)". The `F1-mu1-criterion` guard enforces
   it; note that "sub-unit channel" survives **by design** (Decision 1) and is
   not the removed criterion - please confirm you accept that distinction.
4. **The pack is untouched.** `verify241_r1.py` sha1
   `ca7d8ae6cd34f2936b7cade5e8b292163f78d6e0`; its re-run output is
   byte-identical to `verify241_r1_output.txt`. F5 is recorded as not applied.
5. **POST is the r2 number, not the r1 number.** `817b678badc8904ef0369c732b73d6e44f8590b2`,
   1,376,052 B, CRLF 7,033. The r1 prediction `377ed4de...` / 1,375,806 is
   superseded. If appH has moved since this round, recompute rather than reuse.
6. **The JOURNAL backup deviation.** R8 named `scratch/JOURNAL_241_r1_backup.md`;
   CLAUDE.md forbids `scratch/` for this agent, so the backup is inside the
   proposal folder. The bytes are identical to the pre-append `JOURNAL.md`.
7. **What must not be asserted:** that the obstruction is proved for all
   per-ray data; that the coefficient \(-(2\pi)^{-1/2}\) is universal; that the
   apex mechanism is derived; that any clause of T1/T2/T3 is delivered; that
   Problem B is advanced. The payload's final sentence and the scope sentence in
   it carry these limits; check they are intact.
8. **Re-check the F4 correction against the live file** (appH L2267-2273 versus
   L2274-2278) rather than against this proposal's quotation.

No `build_check.py`, no `make_digest.py`, no git write command and no write
outside `proposals/241-b-per-ray-area-response/` (plus two `%TEMP%` scan
directories, reported for author cleanup) were used this round.