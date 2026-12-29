# Proposal 316-omega-eps-quasi-free-state, round 3

Addresses `review-r2.md` (verdict `ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none |
FLAGS: PRIOR-CLAIM-ERROR, RESEARCHER-DECISION`). Findings B1, B2, M1, m1, m2 are all
dispositioned below. The mathematics is unchanged from round 2, which the gatekeeper
verified as sound under its own independent code; this round is entirely a
cross-referencing and wording repair, plus the evidence for the one decision the review
left to me.

---

## Result

The round-3 payload records the same first-order reduction that round 2 recorded, at a
different insertion point and without the two defects the review blocked on. Three things
are established by execution, not by argument:

1. **Zero collateral (B2, chosen option (b)).** Inserting the round-3 payload before
   line 3089 of `chapters/appH-microscopic-proofs.tex` changes the resolved target of
   **0** of the 601 paragraph references in that file. The same simulation at the round-2
   anchor (line 2932) changes **20 occurrences on 18 lines**. Both numbers come from an
   empirical re-resolution of every reference against the spliced bytes, cross-checked
   against an independently derived analytic rule that agrees on both anchors
   (`ords_316.py`, `ords_316_output.txt`).
2. **The payload carries no ordinal backward reference at all**, so it can be neither a
   casualty of a future insertion nor a cause of one (asserted in `ords_316.py` and in
   the `build_316r3.py` guard `B1-no-ordinal-referent`).
3. **It compiles.** Out-of-repo, on the recomputed POST bytes: `pdflatex; bibtex;
   pdflatex; pdflatex` all `rc=0`; **0** undefined citations, **0** undefined references,
   **0** multiply-defined labels, **0** Overfull `\hbox` at any width (so none above 2pt);
   706 pages; all four PDF text probes found; `git diff --check` clean with the injected
   trailing-space control firing (`cert_316r3.py`, `cert_316r3_output.txt`).

Nothing in Problem A is derived or closed by this. The payload is a first-order
reduction-to-implementability record with an explicit scope denial, and the round-3 text
states that denial once instead of twice.

---

## Target and status

**Problem A: infrared dictionary** (`chapters/appH-microscopic-proofs.tex`, L12
`\section{Problem A: infrared dictionary}`). Verbatim from the live file:

> L16 `Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label.`
> L17–24 `Completion: PROGRAMME CONDITIONAL. The target is the Problem~A item of
> Section~\ref{sec:ch17-done}: Assumption~\ref{ass:dictionary} derived, or the chains of
> the other critical-path problems re-derived without invoking it. Neither is achieved;
> the general matrix-to-modular map, a sub-problem of the second for the chains that use
> the algebra of Definition~\ref{def:rhoD}, remains unproved. A scope-limited
> Presentation-B model may retain Assumption~\ref{ass:dictionary} and claims no derivation
> from the matrix model.`

- **Original target:** `ass:dictionary` derived from the matrix theory, or the other
  critical-path chains re-derived without it.
- **Classification of this package:** **PROGRAMME-CONDITIONAL**, and in fact weaker than
  that label suggests for the target — this package adds no derivation of `ass:dictionary`.
  It records a first-order identity chain in the constant-block / \(b_2=0\) sector and
  denies the continuum limit, \(b_2\neq0\) and higher orders in its own text.
- **Dependencies:** none upstream of this package is newly invoked. The payload's referent
  (item (ii) of the block opening at L2883) is existing integrated text from package 299's
  chain; the payload consumes it, it does not supply it.
- **Status labels:** unchanged. I propose no label change (see the dedicated section).

---

## Source reading

**Digest + targeted reads.** `python scripts/make_digest.py --check` prints
`DIGEST STALE (head changed)`, so the digest was not relied on for anything load-bearing.
Everything below was read from live bytes of `chapters/appH-microscopic-proofs.tex`
(PRE sha256 `95739b4894a77917ce6d6801e3b4afec0a6b314d44a96efc3f9014a81f028ff2`,
1,788,675 B, 10,714 CRLF separators, 296 `\paragraph{` block openings, 12 `\section{`
lines). No file in the manifest was unread; I do not claim a full scan.

Targeted reads that carry the argument:

- L12–L24 — the Problem A status block quoted above.
- L2883–L2931 — the block the payload's referent names, read in full: the heading at
  L2883, items (i) L2888, (ii) L2902, (iii) L2916, and the closing scope paragraph
  L2929–L2930.
- L2902–L2914 — item (ii), read line by line, to confirm it defines the objects the
  payload's opening sentence names: \(O_\epsilon=e^{\epsilon\Xi}\) (L2903), the map
  \((f,g)\mapsto(O_\epsilon f,O_\epsilon g)\) (L2905), \(\alpha_\epsilon\) (L2906), and
  \(C_0\) (L2914).
- L3046–L3088 — the block the round-3 payload will precede, read in full (heading L3046,
  items (i) L3049, (ii) L3061, (iii) L3067, (iv) L3072, (v) L3082, closing scope
  paragraph L3085–L3087).
- L3089 — the anchor line, and L3085–L3091 around it.
- `chapters/ch17-agenda.tex` L66–L117 — the criterion of `sec:ch17-done`, the
  PROGRAMME / scope-limited-model / completed-derivation definitions, and the rule that
  "Closure of a critical-path problem means DERIVED".

No other `chapters/` file is edited or relied on.

---

## Research and reasoning

### B1 — the ordinal referent (blocking)

**Disposition: fixed, but not by the review's literal edit.** The review's corrected
string was `...item~(ii) of the preceding paragraph, with`. That edit is correct *for the
round-2 anchor* and is **wrong at the round-3 anchor**, for a reason that is itself
evidence for the B2 choice:

- At L3089, "the preceding paragraph" resolves to block 79, opening at L3046
  (`\paragraph{The first-order Gauss law as a change of variable, and the order of the
  third term ...}`). That block does have an item (ii), at L3061, `\emph{The variable.}`
  — but the string `O_\epsilon` occurs **0 times** in L3046–L3088. So the literal B1 fix
  at the round-3 anchor would point the reader at "The variable", an item that does not
  define \(O_\epsilon\), \(\alpha_\epsilon\) or \(C_0\).
- Conversely, the round-2 string "the third preceding paragraph" was wrong even at the
  round-2 anchor: with `\paragraph`-block counting, the first preceding block from L2932
  is L2883, which is the block that does define the objects. `ords_316.py` prints this
  attestation directly for the seven references in L2884–L2934, giving both the
  paragraph-block and the blank-line-block target of each; only the paragraph-block
  reading lands on a block whose item (ii) defines \(O_\epsilon\).

Round 3 therefore removes the ordinal entirely and names the block by topic:

```
Keep the notation of item~(ii) of the paragraph on the slice, the momenta and
the state on the range of \(P_\omega\) at first order, with
```

This resolves to L2883
(`\paragraph{The slice, the momenta and the state on the range of \(P_\omega\) at first
order (derivation within the class; not closure).}`), whose item (ii) at L2902 is the one
that defines \(O_\epsilon\), the map, \(\alpha_\epsilon\) and \(C_0\). Three checks make
the referent safe:

- **Uniqueness.** The phrase `the slice, the momenta and the state on the range of
  \(P_\omega\) at first order` matches exactly **one** `\paragraph` heading in the whole
  file (guard `S6-referent-findable`, and re-checked in POST by `build_316r3.py`). The
  shorter phrase `the slice` matches **7** headings file-wide, which is why uniqueness had
  to be tested rather than assumed; `S6`'s positive control runs the predicate with that
  shorter phrase and must fail, and it does.
- **House style.** `the paragraph on ...` occurs **393 times** in this appendix
  (e.g. L3085 `the paragraph on locality of the coupling on the replica cover`, L2925
  `the paragraph on the Weyl functional calculus`). The referent is the dominant local
  convention, not a new one.
- **No intervening ambiguity.** Between the round-2 anchor and the round-3 anchor,
  `covarianc` occurs nowhere in L2932–L3088, so the payload's later phrase "the
  covariances asserted above" still points back past the insertion point to L2715, L2761,
  L2766, L2909, L2913 (guard `S7`, whose control widens the window to L2600 and reports
  6 mentions, so it fires).

**Guard correction, with a positive control that fires.** The review correctly notes that
`build_316r2.py` *enshrines* the wrong string, both in
`REQUIRE = [..., ('m6-referent', b'item~(ii) of the third preceding paragraph'), ...]`
and in a structural check that splits on `CRLF+CRLF` and asserts on `_paras[-3]` — i.e.
it counts blank-line blocks, the wrong unit, and indexes the wrong one. `build_316r3.py`
does not inherit either. It carries

- a FORBID guard `B1-no-ordinal-referent` = `(?:the|this|that|next|the last|the second|
  the third)\s+preceding\s+paragraph`, which rejects **any** ordinal backward reference in
  the payload, so the review's literal fix would be rejected by this package's own guard;
  and
- two REQUIRE guards pinning the topic referent by its head and tail
  (`B2-referent-head`, `B2-referent-tail`);
- a structural guard `S6-referent-findable` that checks the named heading exists and is
  unique, plus a POST-side re-check in `build_316r3.py` that the block it names opens at
  the same PRE line after splicing.

Every guard has an injected positive control, and all 18 custom controls plus all 8
structural controls fire (`build_316r3_output.txt` lines 4–21 and 27–43). Three controls
died on first run and were fixed rather than deleted, which is the point of having them:
`S5` deleted only one of the two `They do not ...` lines closing L3086–L3087; `S6`
compared a lower-case phrase against a heading opening with a capital `The slice`;
`S8` compared `str` lines against a `bytes` anchor. A guard that cannot fail is not a
guard, and three of these could not.

`PRIOR-CLAIM-ERROR` is flagged against review-r1's own m6 finding. Nothing wrong reached
the manuscript — the round-2 payload was never integrated — so no correction package is
needed and none is proposed.

### B2 — insertion point (blocking, RESEARCHER-DECISION)

**Decision: option (b), re-anchor to L3089.** Recorded in full under *Decisions Taken*.

**Live-byte re-derivation, as the review required.** The review's table is a snapshot and
its referent column is not a usable verification key; I did not copy it into any guard.
`ords_316.py` re-derives the affected set from the current PRE bytes at both anchors.

*Counting convention.* The appendix counts `\paragraph` blocks, **exclusively** (the
containing block is not counted). This is confirmed three ways: the seven references in
L2884–L2934 resolve, under paragraph-block counting, to blocks whose items actually carry
the referenced content; package 299's own `review-r1.md` states the same mapping
("the fourth preceding = 209, the third = 210, the second = 211, the preceding = 212");
and blank-line-block counting lands on prose paragraphs with no items at all.

*Two corrections to the review's table.*

- **Its referent column is off by one block** (it counts inclusively). It records
  L2933 `N=4` targeting L2759; the true PRE target is **L2683**. It records L2993 `N=2`
  targeting L2932; the true target is **L2883**. Its *required-change* column
  (\(N\to N+1\)) is nevertheless correct, because the shift is what matters, not the
  absolute target. The consequence is operational: **the table cannot be used as a
  verification key**, exactly as the review itself instructs.
- **It omits two casualties.** At the round-2 anchor there are **20** changed
  occurrences on **18** distinct lines, not 18 on 17. The two omitted are *bare*
  references with no numeral to increment:
  - L2969 `(iv) \emph{The inputs of the preceding paragraphs.}` — an item **title**;
    there is no numeral, so an increment is not even expressible;
  - L2970 `...and the cutoff of item~(ii) of the preceding paragraph is needed;` — this
    would resolve to the payload block, which has no items, so it needs *rephrasing* to
    "the second preceding paragraph", not an increment.

  So option (a) is **18 numeral increments + 1 rephrasing + 1 title whose meaning drifts
  with no available fix = 19 edits to existing correct text**, every one of them inside
  package 299's integrated chain, and one of them not fixable by the review's own rule.

*The collateral is structural, not an artifact of the round-2 anchor.* Changed
occurrences by 0-based block index across the first-order chain:

| block | opens | collateral at an insertion before it |
|---|---|---|
| 72 | L2683 | 4 |
| 73 | L2759 | 17 |
| 74 | L2813 | 24 |
| 75 | L2883 | 23 |
| **76** | **L2932** | **20** (round-2 anchor) |
| 77 | L2989 | 8 |
| 78 | L3046 | 5 |
| **79** | **L3089** | **0** (round-3 anchor) |
| 80 | L3117 | 0 |
| 81 | L3154 | 4 |
| 82 | L3201 | 3 |
| 83 | L3252 | 6 |

Only 133 of 296 block openings in the file are zero-collateral; inside L2600–L3470 the
zero-collateral openings are indices 71 (L2627), **79 (L3089)**, 80 (L3117), 87 (L3405)
and 88 (L3438, `Missing step.`). The nearest one at or after the round-2 anchor is
**79, L3089** — so the re-anchor is not merely *a* zero-collateral position, it is the
*first* one.

*Why L3089 is the right logical position, not just a safe one.* L3085–L3087 is the
closing scope paragraph of block 79 (`These are exact identities in (i), ...`,
`They do not construct \(\omega_\epsilon\) in either variable, ...`,
`They do not treat \(b_2\neq0\), ...`). L3089 is therefore the **end of the entire
first-order chain**, immediately before the appendix turns to tree-level and one-loop
material (`Overall sign of the tree-level transfer of the quartic term ...`). The block
the payload will precede (L3089–L3116) carries no paragraph reference of any kind. Placing
the record after the chain it summarises and before the appendix leaves that chain is the
position the content asks for; the round-2 anchor placed it *inside* the chain, which is
why it collided.

*What the re-anchor costs.* The record moves 157 lines later in the file. It stays inside
Problem A (Problem B opens at L3470; guard `S4-anchor-in-problem-A` checks this and its
control moves the predicate into Problem B, where it fires). It still follows the block
whose item (ii) it names, now by topic rather than by ordinal. It no longer sits
immediately after L2930 — which is the *reason* for the m2 change below, since the
duplicated denial clause is no longer adjacent.

*Option (c′), an unheaded insert, was considered and rejected* — on house pattern, not on
form. `unheaded_316.py` classifies the blank-line-delimited blocks of `appH`:

- file-wide, 930 blocks: 304 open with a block-opening command, 73 are item lines
  `(i) … (vi)`, 15 are closing scope paragraphs, and **538 are free prose**. So an
  unheaded block is a perfectly possible *form* in this appendix, and the rejection cannot
  rest on form.
- inside the first-order chain L2600–L3470, 64 blocks: 19 block-opening commands,
  **35 item lines**, 9 closing scope paragraphs, and **exactly 1 free-prose block**. In
  this region an unheaded block is essentially always an item of the enclosing
  `\paragraph` or one of its scope closers.

An unheaded block inserted after L2930 would therefore be read as either another item of
block 75 or another scope paragraph of it, mis-attributing a new record to an existing
item. And it would not remove the 20 casualties in any case, because those depend on the
*position* of the insertion, not on its heading. Rejected on both counts.

### M1 — the norm gloss (major)

**Disposition: deleted, as required. The optional replacement was not adopted.**

The gloss "the Hilbert--Schmidt norm in the one-particle metric of \(\omega_0\)" is gone.
The phrase `one-particle metric` has **0** occurrences in `chapters/` (re-counted from
live bytes; `one-particle` appears 84 times by my count against the review's 83, a
counting-method difference that does not bear on the point, since the load-bearing count
is the zero for the two-word phrase), so the gloss named a term of art the book does not
use.

`norms_316.py` records what the trace actually is, at the review's own point
(\(d=1, n=24, m=5, \epsilon=0.7\)), reproducing the review's figures point for point:

```
trace D^1/2 b^T D^-1/2 b   = 0.16618332758
||beta||_F^2               = 0.611530809715   ratio 0.2717
||D^1/4 b^T D^-1/4||_F^2   = 0.16618332758   ratio 1.000000
||D^-1/4 b   D^1/4||_F^2   = 0.16618332758   ratio 1.000000
Tr(b^T D^-1/2 b)           = 0.66418812119   ratio 0.250205
```

The two conjugated forms are transposes of one another, so they are the same norm, and
the identity is exact by cyclicity:
\(\mathrm{Tr}(\Delta^{1/2}\beta^{\mathrm T}\Delta^{-1/2}\beta)
=\mathrm{Tr}(\Delta^{-1/2}\beta\Delta^{1/2}\beta^{\mathrm T})
=\lVert\Delta^{-1/4}\beta\Delta^{1/4}\rVert_F^2\).
An off-default point (\(d=2, n=6, m=1, \epsilon=0.25\)) confirms the identity holds
elsewhere while the plain ratio moves (0.4747), so the assertion has teeth outside the
review's single point.

I did **not** adopt the review's optional replacement. Two reasons. First, the review
itself does not recommend it, because \(\Delta_\Pi^{\pm1/4}\) is a fractional power the
manuscript does not otherwise use in this chain. Second, and decisively for me: the
identity is a *statement about the formula*, and the payload's job is to record that the
mean number equals that trace and is finite there. Adding a norm identity would add a
claim requiring its own verification for no gain in the record. Deletion is the smallest
accurate text.

**A false docstring in this package's own tooling is corrected.** `scale_316.py` L8–9
asserted `Shale(eps) = Tr( D^{1/2} beta^T D^{-1/2} beta ) = ||beta||^2_HS` — the
provenance of the deleted gloss. That equality is false. The docstring now states the
correct identity and the measured ratio. This is a docstring-only change: no code path,
no printed number and no exit status changes (`scale_316.py` output is byte-identical
before and after, and is reproduced in `repro_316r3_output.txt`).

`verify_316.py` L11/L15 also use the phrase "one-particle metric", but there as a *local
definition* (`g_0(u,v) = u^T G_0 v, G_0 = C_0`) with no equality to a Frobenius norm.
It is not false and its output is part of the reproduction pack; left unchanged.

### m1 — "quadratic in \(\epsilon\)" (minor)

**Disposition: adopted.** The payload now reads `behaves as \(\epsilon^2\) to leading
order on the range computed`.

`epscale_316.py` sources the claim. \(\beta(\epsilon)=\epsilon\beta_1+O(\epsilon^2)\) with
\(\beta_1=-\tfrac12[\Delta^{1/2},\Xi]\Delta^{-1/2}\), so
\(S(\epsilon)=\epsilon^2 S_2+O(\epsilon^3)\) and \(S/\epsilon^2\to S_2\) only as
\(\epsilon\to0\). Measured drift of \(S/\epsilon^2\) over
\(\epsilon\in\{0.05,0.10,0.20,0.30,0.60\}\):

| case | ratios | drift | \(S_2\) (first order) |
|---|---|---|---|
| d=1 n=10 m=1 | 0.21050 0.21041 0.21004 0.20942 0.20612 | 2.12% | 0.210535 |
| d=1 n=16 m=2 | 0.29292 0.29279 0.29228 0.29142 0.28685 | 2.11% | 0.292962 |
| d=1 n=24 m=2 | 0.36531 0.36515 0.36452 0.36346 0.35784 | 2.09% | 0.365360 |
| d=2 n=6 m=1 | 0.89638 0.89597 0.89432 0.89159 0.87696 | 2.21% | 0.896516 |
| d=2 n=8 m=1 | 1.46692 1.46627 1.46364 1.45928 1.43594 | 2.16% | 1.467142 |
| d=3 n=5 m=1 | 3.10226 3.10080 3.09496 3.08525 3.03335 | 2.27% | 3.102747 |

Worst drift 2.27%, matching the review's "~2%". The review's illustrative run
(\(d=1,n=10,m=1\)) reproduces to the recorded precision: this run
0.21050 / 0.21041 / 0.21004 / 0.20942 / 0.20612 against the recorded
0.21050 / 0.21041 / 0.21004 / 0.20942 / 0.20613, maximum deviation \(5.3\times10^{-6}\),
which is a last-digit difference at \(\epsilon=0.60\) (this run 0.2061247). The review's
grid was not stated; I recovered it by inverting the recorded ratios on a 0.005 grid
(0.21041 at \(\epsilon=0.100\), 0.21004 at \(\epsilon=0.200\)). A least-squares fit
\(S=c_2\epsilon^2+c_3\epsilon^3\) on \(\epsilon\in[0.05,0.30]\) gives
\(c_2=0.211150\), \(c_3=-0.005742\) with maximum relative residual \(8.7\times10^{-5}\),
so the deviation from pure quadratic behaviour is the cubic term, as the expansion
predicts.

The payload carries no numeral from this: the only quantitative numerals in the payload
are the three range bounds \(n\le256\), \(n\le12\), \(n\le8\), reproduced by
`verify_316.py` Part 6, and the \(\tfrac12\) in the displayed definition. Rule 7 is
satisfied.

### m2 — duplicated closing clause (minor)

**Disposition: adopted.** The payload's trailing `, and closes nothing in Problem~A.` is
dropped; the closing sentence is now `...does not take the continuum limit of the sum,
and does not treat \(b_2\neq0\) or orders beyond the first.`

The duplicated clause was appH L2930's ending, `...derive the dictionary assumption, and
close nothing in Problem~A.` (read in full above). CLAUDE.md asks for one scoped status
sentence per contiguous block. Note that the re-anchor also *separates* the two sentences
by 159 lines, so the duplication was already resolved by B2(b); dropping the clause is
still right, because the payload's own denial sentence is complete without it and the
clause named a problem the payload's scope sentence already covers by construction.

### m3 — "creation block" (informational)

**Disposition: no change.** The review records 0 prior occurrences in the book but notes
it is standard Bogoliubov vocabulary and the payload defines it by the displayed formula
immediately after. Adding a definition would be a larger text change for no accuracy
gain. Unchanged.

---

## Claim classification

| # | Claim | Class |
|---|---|---|
| 1 | \(\mathcal O_\epsilon^{\mathrm T}C_0\mathcal O_\epsilon=\mathrm{diag}(M_\epsilon^{-1/2},M_\epsilon^{1/2})\), \(M_\epsilon=O_\epsilon^{\mathrm T}\Delta_\Pi O_\epsilon\) | established derivation (round 2; re-verified by `verify_316.py` P2 at four \((d,n,m,\epsilon)\) points, rel. error \(\le2.5\times10^{-14}\)) |
| 2 | Creation block \(\beta_\epsilon^{\mathrm{cr}}=\tfrac12(O_\epsilon-\Delta_\Pi^{1/2}O_\epsilon\Delta_\Pi^{-1/2})\), vanishing for \(O_\epsilon=1\) or \([O_\epsilon,\Delta_\Pi]=0\) | established derivation (`verify_316.py` P3, with two injected controls) |
| 3 | Mean number of \(\omega_0\) in \(\omega_0\circ\alpha_\epsilon\) equals \(\mathrm{Tr}(\Delta_\Pi^{1/2}(\beta^{\mathrm{cr}})^{\mathrm T}\Delta_\Pi^{-1/2}\beta^{\mathrm{cr}})\) at every finite matrix size | established identity, **finite-matrix scope only** (`verify_316.py` P4, rel. \(\le1.3\times10^{-12}\)) |
| 4 | The sum behaves as \(\epsilon^2\) **to leading order** on the range computed | established, with the measured 2.09–2.27% drift of \(S/\epsilon^2\) (`epscale_316.py`) |
| 5 | The sum increases under refinement of the lattice at fixed box, for \(n\le256\) (d=1), \(n\le12\) (d=2), \(n\le8\) (d=3) | **lattice computation**, not a continuum statement (`verify_316.py` P6; growth factors 3.46 / 3.12 / 3.78) |
| 6 | In d=2,3 the refinement keeps the separation at one lattice site, so the physical separation decreases with the box; in d=1 it stays within half a lattice spacing of \(b\) | established, geometric (`scale_316.py` docstring; gatekeeper-verified in r1 M2) |
| 7 | \([\Xi,1_R]=T_w\) on the crossing support | established derivation (`verify_316.py` P1) |
| 8 | Insertion before L3089 changes 0 of 601 paragraph references | established, by empirical re-resolution + an analytic rule that agrees (`ords_316.py`) |
| 9 | The round-3 payload compiles with 0 overfull boxes and 0 undefined references | established, by out-of-repo compile on the recomputed POST bytes (`cert_316r3.py`) |
| 10 | The trace equals \(\lVert\Delta^{-1/4}\beta\Delta^{1/4}\rVert_F^2\) and not \(\lVert\beta\rVert_F^2\) | established identity (cyclicity) + numeric check at two points (`norms_316.py`) |
| 11 | The payload does **not** construct \(\omega_\epsilon\) on a single Hilbert space in the continuum; does **not** take the continuum limit of the sum; does **not** treat \(b_2\neq0\) or orders beyond the first | **explicit scope denial**, stated in the payload text |
| 12 | The round-2 payload was never integrated; no false claim reached the manuscript | established (git history; the round-2 payload exists only under `proposals/`) |

Not claimed anywhere: any derivation of `ass:dictionary`; any continuum limit; any
closure of Problem A.

---

## Proposed changes

### File 1 — `chapters/appH-microscopic-proofs.tex` (the integrator's edit; I do not touch it)

**One insertion, no deletion, no replacement of any existing line.**

**Anchor** — line 3089, quoted in full, verified to occur exactly once in the 1,788,675-byte
PRE file (guard `S1-anchor-unique`; control appends a second copy at EOF and fires):

```latex
\paragraph{Overall sign of the tree-level transfer of the quartic term on a constant background (not closure).}
```

**Boundary.** The insertion goes immediately before that line, i.e. after the blank line
at L3088 and after the closing scope paragraph L3085–L3087 of the preceding block. The
preceding line L3088 is blank (guard `S3-anchor-preceded-by-blank`; control deletes one
CRLF of that blank line and fires). The anchor is a standalone line opening a
`\paragraph` block (guard `S2-anchor-is-a-standalone-block-opening`; control prefixes the
line with `XX ` and fires). Everything from L3089 to the end of the file is kept
byte-identical; everything before L3088 is kept byte-identical.

**Inserted text** (`payload_316r3.tex`, 2300 bytes, 35 CRLF-terminated lines, sha256
`aaf029a56e42d1d9cfe5097fc3ceea985bf3c5cbc01cdcf422893c2ab7384e7d`):

```latex
\paragraph{The first-order lift: covariance identity, creation block and mean
number (reduction to implementability; first order, \(b_2=0\); not closure).}
Keep the notation of item~(ii) of the paragraph on the slice, the momenta and
the state on the range of \(P_\omega\) at first order, with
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
\Delta_\Pi^{-1/2}\beta_\epsilon^{\mathrm{cr}}\right)\), and it is finite there.
For \(\Xi=[T_\kappa,1_R]\) with \(\kappa\) supported on pairs at separation
\(b\) crossing \(\partial R\) and \(1_R\) the sharp region projection, this sum
behaves as \(\epsilon^2\) to leading order on the range computed, and over the
ranges computed (\(n\le256\) in one dimension, \(n\le12\) in two and \(n\le8\) in
three) it increases under refinement of the lattice at fixed box in all three
dimensions; in two and three dimensions the refinement keeps the separation at
one lattice site, so the physical separation decreases with the box, while in
one dimension it stays within half a lattice spacing of \(b\).
This does not construct \(\omega_\epsilon\) as a state on a single Hilbert
space in the continuum, does not take the continuum limit of the sum, and does
not treat \(b_2\neq0\) or orders beyond the first.
```

The payload introduces no `\label`, no `\ref`, no `\eqref` and no citation (all four
counts are 0 in the payload bytes), so no label verification and no `citecheck` run is
required for it.

**Byte accounting.** PRE 1,788,675 B → POST 1,790,975 B, delta **+2300** = exactly
`len(payload)`; CRLF separators 10,714 → 10,749 (+35); `\paragraph{` block openings
296 → 297 (+1). POST sha256
`a9fad86c12d1333284b09478d7d31b7edb715187f4d6d1e1d1da3e378d13b417`. `cert_316r3.py`
recomputes POST by an independent slice, asserts all four accountings, and cross-checks
the sha256 against the value `build_316r3.py` recorded.

**Integrator instruction.** Anchor on the *line text*, not on a line number, and
re-verify `pre.count(anchor) == 1` and the blank line before it against the live tree at
integration time; another chain may have moved L3089. Do **not** copy any line number or
the review's B2 table into the edit.

### Stale passages elsewhere

- **`proposals/316-omega-eps-quasi-free-state/payload_316r2.tex`** — superseded. Kept
  unmodified for the audit trail, as instructed. It must not be spliced.
- **`proposals/316-omega-eps-quasi-free-state/build_316r2.py`** — superseded, and
  actively wrong: its `REQUIRE` entry `('m6-referent', b'item~(ii) of the third preceding
  paragraph')` and its blank-line-block structural check both enshrine the B1 defect.
  Kept unmodified for the audit trail. **It must not be run for integration.**
  `build_316r3.py` replaces it.
- **`review-r2.md` B2 table** — its referent column is off by one block (inclusive
  counting) and it omits the two bare casualties at L2969/L2970. Its *required-change*
  column is correct but moot under option (b). Recorded above; the review file itself is
  not edited.
- **No manuscript passage is stale.** Under option (b) there is no collateral, so there
  is no existing sentence anywhere in `chapters/` that needs a replacement.

---

## Verification scripts

All commands run from the repository root. Every script lives in
`proposals/316-omega-eps-quasi-free-state/`. None writes outside that folder; none uses
`scratch/`; the compile certificate writes only under `%TEMP%` and removes its trees.

### Reproduction pack

```
python -I scripts/payload_kit.py selftest
python -I proposals/316-omega-eps-quasi-free-state/ords_316.py
python -I proposals/316-omega-eps-quasi-free-state/build_316r3.py
python -I proposals/316-omega-eps-quasi-free-state/cert_316r3.py
python -I proposals/316-omega-eps-quasi-free-state/verify_316.py
python -I proposals/316-omega-eps-quasi-free-state/worst_316.py
python -I proposals/316-omega-eps-quasi-free-state/nums_316.py
python -I proposals/316-omega-eps-quasi-free-state/explore_316.py
python -I proposals/316-omega-eps-quasi-free-state/smooth_316.py
python -I proposals/316-omega-eps-quasi-free-state/window_316.py
python -I proposals/316-omega-eps-quasi-free-state/scale_316.py
python -I proposals/316-omega-eps-quasi-free-state/dep_316.py
python -I proposals/316-omega-eps-quasi-free-state/epscale_316.py
python -I proposals/316-omega-eps-quasi-free-state/norms_316.py
python -I proposals/316-omega-eps-quasi-free-state/unheaded_316.py
```

### Expected invariant outputs

| script | invariant that must appear |
|---|---|
| `payload_kit.py selftest` | `SELFTEST PASS (23 positive controls fired; splice/replace/bib invariants hold)` |
| `ords_316.py` | `ordinal references inside the payload: 0  []` ; `r2 anchor L2932: 20 casualties  -> positive control FIRES` ; `r3 anchor L3089: 0 casualties  -> zero-collateral claim HOLDS` ; `analytic and empirical sets identical: True` at both anchors ; `zero-collateral block openings: 133 of 296` ; exit 0 |
| `build_316r3.py` | `custom guards: CLEAN` ; `custom positive controls: 18 fired, 0 dead` ; `guards total: 18 custom + 8 structural, every control firing` ; all 20 kit `CTRL-FIRED` lines ; `POST  sha256 a9fad86c...  1790975 B  delta +2300` ; `paragraph blocks 296 -> 297 (+1)` ; `BUILD OK` |
| `cert_316r3.py` | `build recorded POST a9fad86c... -> MATCH` ; `probes: 4, each present in POST and absent from PRE` ; `sequence: pdflatex; bibtex; pdflatex; pdflatex  rc=[0, 0, 0, 0]` ; `undefined citations: 0, undefined references: 0, multiply defined: 0` ; `Overfull hbox: total 0, > 2.0pt 0` ; `Output written: 706 pages` ; each probe `: 1` ; `control (trailing space injected): git diff --check rc=2 -> FIRED` ; `CERT PASS` |
| `verify_316.py` | `56 checks, 0 failures` ; P6 d=1 `n=16:0.026228 ... n=256:0.09067` ; P6 d=2 `n=6 ... n=12:0.25046` ; P6 d=3 `n=5 ... n=8:1.0507` ; 8 `[control]` lines all PASS |
| `worst_316.py` | `worst  C_0 reduction  rel = 7.433e-14` ; `worst  <N> = Shale    rel = 1.258e-12` |
| `epscale_316.py` | `worst relative drift of S/eps^2 over the window: 2.27%` ; `max deviation 5.32e-06` ; `REPRODUCES review-r2 m1 to the recorded precision` ; `FIT OK` |
| `norms_316.py` | `ratio 0.2717` ; two `ratio 1.000000` ; `REPRODUCES THE REVIEW FIGURES: True` ; `NORMS OK` |
| `unheaded_316.py` | `blocks (blank-line delimited):        930` ; `free prose                 538` ; chain table `item line (i),(ii),...     35` / `block-opening command      19` / `closing scope paragraph    9` / `free prose                 1` ; `UNHEADED OK` |
| `nums_316.py`, `explore_316.py`, `smooth_316.py`, `window_316.py`, `scale_316.py`, `dep_316.py` | exit 0, no change from round 2 |

### Captured output files (re-runnable evidence)

`build_316r3_output.txt`, `cert_316r3_output.txt`, `ords_316_output.txt`,
`repro_316r3_output.txt` (all eight round-2 scripts, each with its exit code),
`epscale_316_output.txt`, `norms_316_output.txt`, `unheaded_316_output.txt`.

### Payload kit lines (pasted from the run)

```
payload guards: CLEAN
CTRL-FIRED bom / bare-lf / bare-cr / control-byte / double-blank / trailing-ws /
label:no-such-label-kit / display-balance / inline-balance / brace-balance /
long-inline / non-ascii / start / closure-claim / process-language / new-label /
escape-tail / double-backslash-cmd / orphan-name / token-count:\beta_\epsilon
PRE   sha1 bffa15351cd70cd655228fd6c3235da0253a1972  1788675 B
INS   sha1 c94e850fe4da440673d13dc63de55d447d2de4c1  2300 B  CRLF=35
POST  sha1 051a4a014906c68038fb26a29fca2fe62cb12bc1  1790975 B
anchor PRE line 3089, POST line 3124
payload POST lines 3089-3123
```

`escape-survival: identical command multiset (src LF vs payload CRLF)` — the LF source
and the CRLF payload carry the same TeX commands, so no backslash was eaten in
translation.

### Notes on the tooling bugs found while writing these guards

Recorded because each one was a guard that could not fail, and the positive controls are
what caught them:

- `ords_316.py` joined the payload with an extra blank line, so the empirical
  re-resolution compared mismatched key sets. Fixed by dropping the trailing empty
  element and asserting `len(post.split(CRLF)) == len(lines) + npl`.
- `build_316r3.py`'s first `S2` compared `p[i:i+11] == b'\paragraph{'` where `i` was
  found by searching for an anchor that itself starts with `\paragraph{` — vacuous.
  Replaced by a standalone-line test.
- `S5`, `S6`, `S8` each failed their own control on first run (see B1 above).

---

## Decisions Taken

### D-1 (RESEARCHER-DECISION, B2): re-anchor to L3089 — option (b)

**Chosen.** Justification against CLAUDE.md, as the review required:

1. *"Prefer adding a clearly labelled conditional paragraph ... over rewriting correct
   text."* Option (a) rewrites 19 lines of existing correct text — 17 of them inside
   package 299's integrated chain — to add one new block. Option (b) adds one block and
   rewrites nothing.
2. *"A change must be the smallest text that accurately records the result."* Under (b)
   the total change to `chapters/` is +2300 bytes in one place. Under (a) it is +2300
   bytes **plus** 19 edited lines. (b) is strictly smaller, and it is the smaller change
   that still records the result accurately.
3. *One of the (a) edits is not expressible.* L2969 is an item **title**,
   `(iv) \emph{The inputs of the preceding paragraphs.}`, with no numeral. Under (a) its
   meaning silently changes from "the paragraphs above item (iv)" to "the paragraphs above
   the payload block", and no increment fixes it. That is not "the smallest text that
   accurately records the result"; it is a silent semantic drift in a title.
4. *The review's own instruction makes (a) unverifiable as shipped.* The integrator "must
   re-derive the affected set from live bytes rather than from this table". A package
   whose payload is 19 further edits derived at integration time cannot be given to the
   gatekeeper as fixed ACCEPT-ed text. Option (b) ships as a single self-contained block.
5. *The re-anchored position is not a compromise.* L3089 is the end of the first-order
   chain and the nearest zero-collateral block opening at or after the round-2 anchor. The
   record lands after the chain it summarises, which is where a summary belongs.

**Rejected: option (a)**, on 1–4 above.

**Rejected: option (c′), an unheaded insert at L2932.** Attested as a possible form
(220 of 930 blank-line blocks in `appH` are unheaded prose) but it does not remove the 20
casualties — those depend on position, not on the heading — and it would read as a
continuation of block 75's item (iii), mis-attributing a new record to an existing item.

**Rejected: inserting mid-block.** It would split an existing `\paragraph` block and
change the block structure of existing text. `ords_316.py` records this explicitly: only
block-opening positions are scanned, because a mid-block insert is not an option.

**Consequence accepted:** the record moves 157 lines later than in round 2. It stays in
Problem A (guard `S4`, Problem B opens at L3470) and still follows the block whose item
(ii) it names, by topic instead of by ordinal.

### D-2: B1 is fixed by removing the ordinal, not by the review's literal edit

The review's corrected string `the preceding paragraph` is correct at the round-2 anchor
and **wrong at the round-3 anchor** (it would resolve to L3061, `\emph{The variable.}`,
in a block containing 0 occurrences of `O_\epsilon`). Since D-1 fixes the anchor, the
referent had to become topic-based regardless. The topic referent is strictly stronger
than the ordinal: it is unique file-wide, it matches the dominant house style (393
occurrences of `the paragraph on`), and it makes the payload immune to any future
insertion. The package's own guard now *rejects* any ordinal backward reference, so this
is enforced, not merely intended.

### D-3: m1 adopted, m2 adopted, m3 unchanged

See the respective sections. m3 needs no change because the term is defined by the
displayed formula that follows it.

### D-4: the M1 optional replacement was not adopted

The gatekeeper verified \(\mathrm{Tr}(\Delta^{1/2}\beta^{\mathrm T}\Delta^{-1/2}\beta)=
\lVert\Delta^{-1/4}\beta\Delta^{1/4}\rVert_F^2\) and offered it as an optional
replacement; it does not recommend it. I decline it. It introduces
\(\Delta_\Pi^{\pm1/4}\), a fractional power the chain does not otherwise use, and it adds
a claim about the *form* of the formula where the payload only needs to state that the
mean number equals the trace and is finite. `norms_316.py` keeps the identity on the
record as verification evidence without putting it in the manuscript.

### D-5: `verify_316.py`'s use of "one-particle metric" left unchanged

It is a local definition (`G_0 = C_0`), not a claim of equality with a Frobenius norm,
and its output is part of the reproduction pack. Only `scale_316.py`'s false equality was
corrected.

---

## Milestone assessment

**Routine.** No `MILESTONE.md` trigger applies. Round 3 changes no mathematical claim
relative to round 2, which the gatekeeper verified as sound; it repairs two
cross-referencing defects, deletes one unsupported gloss and sharpens one wording. No
critical-path problem is advanced toward DERIVED by this package, and none is closed. The
round-2 verdict already recorded `MILESTONE: none`; nothing in this round changes that.

---

## Status-label recommendation

**None.** I re-derived the critical-path set from the live sources: `ch17-agenda.tex`
L114–L115 (`The critical-path problems are those listed in Section~\ref{sec:ch17-done}`)
and the Problem A status block at `appH` L16–L24. Problem A remains

`Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion:
PROGRAMME CONDITIONAL.`

This package supplies no derivation of `ass:dictionary` and no re-derivation of the other
critical-path chains without it, so no label change is warranted, and I make none. No
label edit appears anywhere in the LaTeX I propose.

---

## Author decision needed

**None.** The one decision the review deferred to me (B2) is taken in D-1 with reasons
and rejected alternatives. Nothing here changes the NAMCG core, adds an assumption, or
makes a critical-path dependency optional.

---

## Remaining open step

For **this package's own record**, nothing: the payload is complete, scoped and verified.

For **Problem A's original target**, everything that was open before is still open:

1. **Derive `ass:dictionary` from the matrix theory**, or re-derive the other
   critical-path chains without invoking it. This package does neither.
2. **The continuum limit of the mean-number sum** is not taken, and the payload says so.
   The lattice computations at \(n\le256\) (d=1), \(n\le12\) (d=2), \(n\le8\) (d=3) are
   growth statements at fixed box, not a continuum result.
3. **\(b_2\neq0\)** and **orders beyond the first** are untreated, and the payload says
   so.
4. **\(\omega_\epsilon\) as a state on a single Hilbert space in the continuum** is not
   constructed; the reduction is to implementability at first order only.
5. **The general matrix-to-modular map** — the sub-problem of the second route for the
   chains using the algebra of `def:rhoD` — remains unproved (`appH` L21–L22).

The nearest concrete next step for a follow-up package is (2)–(3): either a statement
about the \(\epsilon\to0\) and \(n\to\infty\) limits of the sum under an explicit
regulator, or the \(b_2\neq0\) sector at first order. Both are upstream of (1).

---

## Special instructions for the gatekeeper

1. **Do not re-litigate the round-2 mathematics.** Your own verdict recorded it as sound
   under independent code. This round changes no equation. The three payload edits are
   the referent (B1/D-2), the deleted gloss (M1), and two wording changes (m1, m2); the
   full diff is `diff -u payload_316r2_src.tex payload_316r3_src.tex`.
2. **The B2 decision is the thing to attack.** D-1 rests on four live-byte facts, all in
   `ords_316_output.txt`: (i) 20 casualties on 18 lines at L2932, (ii) 0 casualties at
   L3089, (iii) the analytic rule agreeing with the empirical resolution at both anchors,
   (iv) L3089 being the nearest zero-collateral block opening at or after L2932. If any of
   these fails to reproduce, D-1 fails with it and option (a) returns to the table — but
   note then that (a) needs 19 edits, not 18, because of L2969/L2970.
3. **Re-check my correction to your B2 table.** I claim the referent column is off by one
   block (inclusive counting) and that two bare casualties are missing. Evidence: the
   attestation block at `ords_316_output.txt` L5–L19, which prints both the
   paragraph-block and blank-line-block target of each of the seven references in
   L2884–L2934; and the casualty listing at L27–L50. If your inclusive reading was
   deliberate, say so — but then your "current referent opens at" column disagrees with
   the reference semantics attested by package 299's `review-r1.md`, and the table should
   be corrected rather than used.
4. **Check that I have not smuggled the round-2 payload in.** `cert_316r3.py` asserts
   `post.count(r2_payload) == 0` and that the M1 gloss and the ordinal referent are
   absent from the payload.
5. **What must not be asserted.** The payload asserts no continuum limit, no \(b_2\neq0\)
   result, no higher order, no construction of \(\omega_\epsilon\) on a single Hilbert
   space, and no closure of Problem A. It asserts growth under refinement *at fixed box
   over the stated ranges*, and it says the d=2,3 refinement decreases the physical
   separation. Any integration that drops those qualifiers overstates the package.
6. **Please re-run the positive controls, not just the guards.** Three controls died on
   first run (`S5`, `S6`, `S8`). A suite whose controls all pass on the first try has not
   been tested. If you find a fourth guard that cannot fail, that is a finding.
7. **Scope limit.** I wrote only inside `proposals/316-omega-eps-quasi-free-state/`.
   `payload_316r2.tex`, `payload_316r2_src.tex`, `build_316r2.py`, `cert_316r2.py`,
   `proposal-r1.md`, `proposal-r2.md`, `review-r1.md`, `review-r2.md` and every round-2
   script are unmodified; the only round-2 file whose *content* changed is
   `scale_316.py`, and only its docstring (no code path, no output).
8. **One number I could not make match exactly.** The review's \(\epsilon=0.60\) entry
   for \(d=1,n=10,m=1\) is 0.20613; this run gives 0.2061247, i.e. 0.20612 at five
   decimals. Maximum deviation \(5.3\times10^{-6}\), the other four entries matching to
   \(<5\times10^{-6}\). I report it rather than absorb it; it does not affect the m1
   wording, which carries no numeral.