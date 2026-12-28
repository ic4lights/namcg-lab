# Proposal 314-a-one-loop-four-point-positivity, round 2

Responds to `review-r1.md` (VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none |
FLAGS: RESEARCHER-DECISION | PROGRESS: first). Findings F1, F2, F3 and snippets R1, R2, R3 are
addressed in order below. No new physics, no new assumption, no status change.

## Result

Round 2 applies the three review snippets to the round-1 payload and re-certifies. Two of the
three are applied with a documented deviation forced by accuracy, not by preference:

- **R1 (F1) — applied, label corrected.** The reviewer's replacement makes the weighted species
  trace explicit, which is the fix F1 asked for. Its label, "a single unit generator
  \(\Sigma_i^{\mu I}\) of the plane of \(\Theta p\) and \(a\)", is not the object that enters
  \(\Gamma^{(4)}\): for one real wave each leg carries \(\delta F_{\mu I}\propto(\Theta p)_\mu a_I\),
  so the leg generator is the **simple bivector** \(B=(\Theta p)\wedge a\), a contraction of up to 24
  coordinate-pair generators, not a fixed pair \((\mu,I)\). The reviewer's *number* is correct
  (\(\sum_iw_i\operatorname{tr}((\Sigma^{ab})^4)=3/2\) for all 45 coordinate pairs, and
  \(\sum_iw_i\operatorname{tr}(B^4)=\tfrac32|\Theta p|^4|a|^4\) for the simple bivector; both
  verified, `check_r1_wording.py` C1, C2). The payload therefore names the generator by its explicit
  contraction \(\Sigma_i^{(p,a)}=\sum_{\mu,I}(\Theta p)_\mu a_I\,\Sigma_i^{\mu I}\) and states the
  trace exactly, with its \(|\Theta p|^4|a|^4\) normalisation, instead of "unit generator … is
  \(3/2\)". A first r2 draft used a bare \(\Sigma_i\); that was rejected because bare
  \(\Sigma_i\) already denotes the species generator array elsewhere in this appendix (appH L7965,
  L9358, quoted below). A guard now forbids it.
- **R2 (F2) — RESEARCHER-DECISION taken: keep the \(\varrho\) clause, tightened.** It cannot be read
  as claiming a new property of \(\varrho\), and it makes no reflection-positivity claim.
- **R3 (F3) — applied** as an explicit apposition naming item 224.

The Tier-3 Hermiticity argument is **not** in the payload; three guards forbid it and every claim
about \(\varrho\) reflection positivity, with positive controls.

The package is a wording revision of an accepted bounded sub-lemma. It derives no new mathematics
and closes nothing.

## Target and status

- Problem: **Problem A** (`sec:status-A`), route (b) sub-problem 2, avenue (1) of item 224.
- Current ledger label, re-read this session at `chapters/appH-microscopic-proofs.tex` L15–17:
  "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME
  CONDITIONAL." Target: the Problem A item of `sec:ch17-done`, i.e.
  Assumption~\ref{ass:dictionary} derived, or the chains of the other critical-path problems
  re-derived without invoking it. Chapter 17 item 1 (`ch17-agenda.tex` L721–723) states the same
  criterion and adds "Renaming the same map does not meet this item."
- Classification: **PROGRAMME-CONDITIONAL**, not DERIVED, not closure. Round 2 changes no label, no
  priority and no completion classification. The 17 Status/Priority/Completion lines of appH are
  asserted byte-identical between PRE and POST by the generator.
- Dependencies: the supplied IKKT content (item 311, pending the author); the two-point formula of
  item 224; item 219's \(\varrho\) passage (appH L3190–3192), which R2 now names.

## Source reading

**Digest + targeted reads.** `python scripts/make_digest.py --check` printed
`DIGEST STALE (head changed)` at the start of this session and again immediately before writing this
proposal, so the digest was not relied on. The anchor-critical file was re-hashed directly instead:
PRE `chapters/appH-microscopic-proofs.tex` = `030cad22f36e441ad83d24351421df3898d5085e`,
1777989 B, matching the round-1 pin, and the anchor occurs exactly once at PRE line 3370.

Read in full this session: `review-r1.md`; `payload_src_r1.tex`; `make_payload_r1.py`;
`payload_src_r2.tex`; `verify_314.py`; `check_r1_wording.py`; `cert_r1.out`; `notes.md`;
appH L11–22 (Problem A ledger label), L3185–3199 (item 219's \(\varrho\) passage), L3293–3372
(items 223, 224 and the `Missing step.` anchor), L7965 and L9358 (the bare-\(\Sigma_i\) sites),
L10561 (the pre-existing wrapped "preceding paragraph, on the" site); `ch17-agenda.tex` L717–726;
`namcg-book7.tex` include list; `scripts/payload_kit.py` probe-flattening code.

Not re-read: `proposal-r1.md` beyond the passages grep-matched for the \(3/2\) claim; the reviews of
packages 312 and 313; `reports/ledger.md` beyond the item-224 entry.

## Research and reasoning

### F1 / R1 — is the wording about the weighted species trace now accurate?

The round-1 sentence read "the weighted trace of the fourth power of the unit generator of the plane
of \(\Theta p\) and \(a\) is \(\tfrac32\)". F1 is right that this invites reading \(3/2\) as the
weighted trace of the full four-generator product. The reviewer's replacement writes the trace out,
which removes the ambiguity.

Two things had to be checked before it could be applied verbatim.

**(i) Which generator enters.** The payload defines
\(\mathcal F_i=\sum_{\mu,I}\Sigma_i^{\mu I}\,\mathrm{ad}\,\delta F_{\mu I}\) (payload line 9) and
states that for \(u_I=\alpha_Ie_p\) the coefficient of \(\delta F_{\mu I}\) is
\(-(\Theta p)_\mu\alpha_I\) (line 11). For the real wave \(u_I=a_I\cos(p\cdot x+\varphi)\) the leg
field strength is therefore proportional to \((\Theta p)_\mu a_I\), so the generator carried by a leg
is the contraction
\(\Sigma_i^{(p,a)}=\sum_{\mu,I}(\Theta p)_\mu a_I\,\Sigma_i^{\mu I}\),
a **simple** bivector: \(\Theta p\) has support in the first four coordinate blocks and \(a\) in the
last six, so the two vectors are orthogonal and the bivector is a single plane. It is not a fixed
coordinate pair \((\mu,I)\) unless \(\Theta p\) and \(a\) each have one nonzero component. The
reviewer's phrase "a single unit generator \(\Sigma_i^{\mu I}\) of the plane of \(\Theta p\) and
\(a\)" therefore mislabels the object, even though its number is right.

**(ii) Why the number is nevertheless \(3/2\), and with what normalisation.** `check_r1_wording.py`
verifies, in the IKKT \((10,16)\) content with weights \(1\) and \(-\tfrac12\):

- C1: \(\sum_iw_i\operatorname{tr}((\Sigma^{ab})^4)=3/2\) for all 45 coordinate pairs
  (max dev \(0.00\)e+00) — the reviewer's formula, true as stated.
- C1b: the split is \(2.000000\) from the vector and \(-0.500000\) from the spinor.
- C3: for a simple bivector, rank 2, \(B^2=-|w|^2|a|^2P_{\text{plane}}\) in the vector
  representation and \(-\tfrac14|w|^2|a|^2\mathbf 1\) in the chiral-16 spinor representation
  (20 trials).
- C2: \(\sum_iw_i\operatorname{tr}(B_i^4)=(3/2)|\Theta p|^4|a|^4\) for the simple bivector
  (max dev \(1.82\)e-12) — the exact form used in the payload.
- C4: four legs sharing one generator give
  \((\prod_jc_j)(3/2)|\Theta p|^4|a|^4\) (max dev \(1.71\)e-13) — the factorisation the sentence
  needs, since \(\Gamma^{(4)}\) contains a product of four legs' generators.
- C5: the leg-coefficient product of a real wave is \(1/16>0\), independent of phase and of the signs
  of the components of \(a\) (max dev \(1.49\)e-17).
- C6 (control): a non-simple bivector \(e_0\wedge e_4+e_1\wedge e_6\) has weighted trace \(0\), not
  \(3/2\), so simplicity is essential and the check has teeth.

So the round-1 sentence was not false — \(3/2\) holds both for a coordinate-pair generator and for
the simple bivector — but its label was wrong and its normalisation was hidden. The applied text
names the generator and gives the exact value.

**(iii) The sign of the four legs.** The payload says "all legs are \(\pm p\)". With
\(p_1+\dots+p_4=0\) and each \(p_j=\pm p\), the number of \(-p\) legs is even, so the product of the
four leg signs is \(+1\) and \(\operatorname{tr}\bigl((s_1B)(s_2B)(s_3B)(s_4B)\bigr)
=\operatorname{tr}(B^4)\). The clause "up to sign and coefficient" is accurate and harmless: the
fourth power is sign-blind and the coefficient product is \(1/16>0\) (C5).

**(iv) The bare-\(\Sigma_i\) rejection.** The first r2 draft named the generator by the bare symbol
\(\Sigma_i\). That symbol is already used in this appendix for the species generator array:

- appH L7965: "The species identities of the paragraph on the supertrace,
  \(\sum_iw_id_i=0\) and \(\sum_iw_i\operatorname{tr}(\Sigma_i\cdots\Sigma_i)=0\) with up to three
  factors, concern constant matrices …"
- appH L9358: "Because \(\Sigma_i\) acts on the species index only, the term of any Duhamel
  expansion of \(\sum_iw_i\operatorname{Tr}[\chi\,\Phi(H\dots]\) …"

Both were located by search and read in context. Elsewhere the manuscript always writes
\(\Sigma_i^{ab}\) with an explicit pair (appH L3298, L3308, L3354, L7965, L9356, L9513). Introducing
a bare \(\Sigma_i\) for a contracted plane generator would give an existing symbol a second referent
in the same appendix. The payload now writes the contraction out, and the guard `no-bare-sigma-i`
(regex `\Sigma_i(?!\^)`) forbids any bare occurrence; a positive control injects
"Because \(\Sigma_i\) acts on the species index" and the guard fires.

**(v) Grammar.** The reviewer's replacement fits the sentence as a coordinate clause joined by "and";
no grammatical repair was needed for R1, R2 or R3. The only repairs were the label (iv) and the
normalisation.

**Deviation summary for R1** (all accuracy, no content change): explicit contraction
\(\Sigma_i^{(p,a)}\) instead of a fixed pair \(\Sigma_i^{\mu I}\); exact value
\(\tfrac32|\Theta p|^4|a|^4\) instead of "unit … \(=3/2\)"; "carried by all four legs up to sign and
coefficient" instead of "the same for all four legs"; the reviewer's closing clause "so each ordered
trace is a positive multiple of \(\int\sin^4(p\cdot\Theta k/2)\)" kept verbatim, as is "\(2\) from
the vector less half of \(1\) from the spinor".

New symbol: \(\Sigma_i^{(p,a)}\), defined by an explicit formula in the same sentence, using only
symbols already in the paragraph (\(\Sigma_i^{\mu I}\) at line 9, \(\Theta p\) at line 11, \(a_I\) in
the same sentence). It is not used elsewhere and introduces no label. Longest inline math body in the
new text is 65 B; the payload maximum is 72 B (the pre-existing \(\mathcal F_i\) definition), under
the kit's `max_inline` of 90 B, so no guard threshold was loosened.

### F2 / R2 — decision

**Decision: keep the \(\varrho\) clause, tightened.** Reasons, in order of weight:

1. The clause is the package's only record that the one-loop quartic term shares the
   \(\varrho\)-non-invariance already recorded for \(V\). Avenue (5) of the review's ranked list and
   the \(\varrho\)-RP question consume that datum; dropping it would leave the symmetry sentence with
   only the \(R_\pi\) invariance and the reversal, which is weaker than what is computed.
2. The cost of keeping it is one clause, and the tightening removes the only overclaim risk the
   reviewer identified.
3. The reviewer's own recommendation is to keep it.

Tightening: the bare "as it carries \(V\)" is replaced by the manuscript's own paragraph naming
("the paragraph on a reflection of the Gaussian fluctuation measure", the phrasing used at appH
L3359), which points the reader at item 219's passage at appH L3190–3192, and the sentence closes
with "which records the same non-invariance for the one-loop term and not a new property of
\(\varrho\)". It is therefore impossible to read the clause as announcing a new \(\varrho\) property.

No sentence says \(\varrho\) reflection positivity fails. Three package guards forbid
`reflection positive`, `Hermitian`/`sesquilinear` and `fails`, each with a positive control that
fires; the payload contains none of these strings.

The reviewer's second F2 bullet (the order-counting sentence: \(V\) is itself a tree term and the
tree part at \(g^4\) is not computed) requested no change. The sentence already says that at order
\(g_{\mathrm{YM}}^2\) the four-point level "is decided by the tree terms, not by \(\Gamma^{(4)}\)",
and the following sentence says the \(g^4\) rotation form "is not computed here". Left as is; the
requirement strings `decided by the tree terms` and `not computed here` are guard-pinned.

### F3 / R3 — applied

The reviewer's snippet replaced "of the preceding paragraph" with "of the paragraph on the one-loop
self-energy with a common proper-time cut-off". I applied the same clarification as a non-restrictive
apposition that keeps the original phrase: "the two-point formula of the preceding paragraph, on the
one-loop self-energy with a common proper-time cut-off". Reasons: it is a smaller diff; the dispatch
asked that "'the preceding paragraph' name item 224 explicitly rather than relying on adjacency",
which an apposition does while preserving the (correct) adjacency cue; and the comma marks the
apposition as non-restrictive, which matters because appH contains 461 occurrences of "the preceding
paragraph" and several are restrictive.

The named paragraph is item 224, "The one-loop self-energy at the constant block with a common
proper-time cut-off (conditional; not closure.)" at appH L3327, which does contain the two-point
formula (L3350–3354). Item 223 (L3293) is the paragraph with the content. The generator asserts that
the named title occurs in the paragraph the insertion follows, so the clarification cannot silently
point at the wrong paragraph.

One incidental finding: a rendered-text probe "the preceding paragraph, on the" matched **twice** in
the compiled PDF. A whitespace-tolerant source scan located the second site at appH L10561
("…of the preceding\nparagraph, on the continuation and common limits stated…"), a pre-existing
sentence whose line break hid it from a literal scan. The probe was therefore replaced by a
hyphen-free, source-unique one.

### Compile and right margin

The round-1 overfull (19.2pt on the \(\Gamma^{(4)}\) display) was fixed in round 1 by moving the
`\qquad \mathcal F_i` definition into text; round 2 does not touch that display. Both round-2
compiles report **Overfull hbox: total 0, > 2.0pt 0, max 0.000pt**.

A first certificate run returned `CERT FAIL` with a clean compile
(\(rc=[0,0,0,0]\), 0 undefined, 0 overfull, 704 pages, `git diff --check` rc=0 with the trailing-space
control firing) solely because the probe
`on the one-loop self-energy with a common proper-time cut-off` matched 0 times. Cause, read out of
`scripts/payload_kit.py`: probes are flattened by
`re.sub(r'\s+', ' ', re.sub(r'-\s*\n\s*', '', txt))`, so a hyphenated compound broken at a line end
(`proper-\ntime`) is de-hyphenated to `propertime` and a probe containing that hyphen cannot match.
The probe string was fragile, not the text. Both replacement probes are hyphen-free and
source-unique; the final run reports 8/8 probes at count 1 and `CERT PASS`.

## Claim classification

| # | Statement | Class |
|---|---|---|
| 1 | \(\sum_iw_i\operatorname{tr}((\Sigma^{ab})^4)=3/2\) for all 45 coordinate pairs, IKKT \((10,16)\) content | established (numeric identity, C1, exact to 0.00e+00) |
| 2 | \(B=(\Theta p)\wedge a\) is simple because \(\Theta p\) and \(a\) lie in orthogonal coordinate blocks | established (structural; C3 rank 2) |
| 3 | \(\sum_iw_i\operatorname{tr}\bigl((\Sigma_i^{(p,a)})^4\bigr)=\tfrac32|\Theta p|^4|a|^4\) | established (C2, max dev 1.82e-12) |
| 4 | All four legs carry the same plane generator up to sign and coefficient; the sign product is \(+1\) | established (momentum constraint forces an even number of \(-p\) legs; C4, C5) |
| 5 | The leg-coefficient product of a real wave is \(1/16>0\) | established (C5, max dev 1.49e-17) |
| 6 | The weighted 1–3-generator traces vanish; \(\delta(-\Box)=0\) for transverse \(A\) | established (round 1, `gens.py`; unchanged in round 2) |
| 7 | Match to IKKT1997 (3.51) in the commuting limit | established (round 1, `gens.py`, ratio 1.000000) |
| 8 | \(\Gamma^{(4)}<0\) on real linearly polarised single waves | established on that class (round 1, exact) |
| 9 | \(\Gamma^{(4)}\) finite and negative at \(\varsigma=0\) on computed families | numerical, on computed families only |
| 10 | \(R_\pi\) invariance; \(\varrho\) acts as \(\theta_1\) reversal | established (round 1) |
| 11 | \(\Gamma^{(4)}\) is not \(\varrho\)-invariant | numerical witness (momenta in both planes, stable under refinement) |
| 12 | Item 219 already records the \(\varrho\) non-invariance of \(V\) | established (appH L3190–3192, read this session) |
| 13 | Order counting: \(F^4\) enters four-point positivity only at relative \(g^4\) | conditional on the covariance normalisation stated in the payload |
| 14 | The rotation form at \(g^4\); \(\varrho\)-RP | unresolved — not computed, not claimed |
| 15 | The IKKT content (311 O1/O2) | input, pending the author |
| 16 | The reviewer's claim that \(3/2\) is "not a weighted trace of the full four-generator product" | established, and consistent with C4 |

Nothing in this round is a conjecture, and nothing is presented as closing a step.

## Proposed changes

One file: `chapters/appH-microscopic-proofs.tex`. One insertion. The round-1 payload was **never
integrated**, so this round's payload replaces it in full; the three sentences that differ from
round 1 are quoted below and the complete insertion text is `payload_src_r2.tex`
(sha1 `c6f8891b1c11d31175c8665c0f6744ab8b7b47f1`, 6381 B, LF source).

**Anchor** (occurs exactly once, PRE line 3370):

```latex
\paragraph{Missing step.}
Either route of the Problem~A item of Section~\ref{sec:ch17-done}:
```

**Boundary.** Insert immediately before that anchor. The paragraph the insertion joins is item 224,
whose last sentence is kept unchanged and immediately precedes the anchor:

```latex
They do not derive Assumption~\ref{ass:dictionary}, and this paragraph does not close Problem~A.
```

The payload ends with its own scoped closer sentence, worded identically to item 224's, so the result
carries one closer per paragraph. The guard `single-closer` enforces exactly one within the payload
(the control `CTRL-FIRED single-closer` doubles the payload and the guard fires).

**Changed sentence 1 (R3), payload line 24.** Round 1 ended
"…and the same expressions reproduce the two-point formula of the preceding paragraph)." Round 2:

```latex
The two constant \(\chi\) give the planar part, with Moyal phases only, and for generic momenta the other fourteen give nonplanar parts damped by \(\mathrm e^{-|b_\chi|^2/16t}\) (exact; checked against a direct evaluation of the momentum integral, and the same expressions reproduce the two-point formula of the preceding paragraph, on the one-loop self-energy with a common proper-time cut-off).
```

Everything before "and the same expressions" is kept byte-identical to round 1.

**Changed sentence 2 (R1), payload line 26.** Round 1 read "…and the weighted trace of the fourth
power of the unit generator of the plane of \(\Theta p\) and \(a\) is \(\tfrac32\), \(2\) from the
vector less half of \(1\) from the spinor, the four leg coefficients having a positive product."
Round 2:

```latex
For a real transverse wave \(u_I=a_I\cos(p\cdot x+\varphi)\) with \(a\in\mathbb R^6\) all legs are \(\pm p\), the Moyal phases vanish since \(p\cdot\Theta p=0\), each trace is \(16\) times the integral of \(\sin^4(p\cdot\Theta k/2)\) against a positive Gaussian weight, and, writing \(\Sigma_i^{(p,a)}=\sum_{\mu,I}(\Theta p)_\mu a_I\,\Sigma_i^{\mu I}\) for the generator of that plane, carried by all four legs up to sign and coefficient, the weighted species trace \(\sum_iw_i\operatorname{tr}((\Sigma_i^{(p,a)})^4)\) of its fourth power is \(\tfrac32\,|\Theta p|^4|a|^4\), \(2\) from the vector less half of \(1\) from the spinor, and the four leg coefficients have a positive product, so each ordered trace is a positive multiple of \(\int\sin^4(p\cdot\Theta k/2)\).
```

The opening clause through "against a positive Gaussian weight" is kept byte-identical to round 1.

**Changed sentence 3 (R2), payload line 29.** Round 1 read "…while \(\varrho\) carries it, as it
carries \(V\), to the same functional with \(\theta_1\) reversed; \(\Gamma^{(4)}\) is not invariant
under \(\varrho\) (numerical witness with momenta in both planes, stable under refinement)." Round 2:

```latex
The rotation by \(\pi\) about the edge preserves \(\Theta\) and leaves \(\Gamma^{(4)}\) invariant, while \(\varrho\) carries it, as the paragraph on a reflection of the Gaussian fluctuation measure carries \(V\), to the same functional with \(\theta_1\) reversed; \(\Gamma^{(4)}\) is not invariant under \(\varrho\) either (numerical witness with momenta in both planes, stable under refinement), which records the same non-invariance for the one-loop term and not a new property of \(\varrho\).
```

**All other payload lines are byte-identical to round 1**, including the \(\Gamma^{(4)}\) display,
the kernel display, the \(b_\chi,\psi_\chi,\Phi\) display, the scope sentences and the closer. The
generator enforces this by provenance: `payload_src_r2.tex` must equal `payload_src_r1.tex` with
exactly the three recorded old-to-new replacements applied, each old text occurring exactly once, and
it asserts this before doing anything else (controls `provenance-drift` and `provenance-noop` fire).

**Stale passages elsewhere.** None. The insertion adds no equation, no label and no citation beyond
the round-1 set (`\ref{ass:dictionary}`, `\cite[Equation~(3.51)]{IKKT1997}`), both resolved against
the current label index and `bib/namcg.bib` (sha1 `6a035774a5b604ba35f4a6c2404a026abdbab0d7`,
46513 B, unchanged).

**No status line is touched.** The generator compares all lines matching
`(?m)^.*(?:Status:|Priority:|Completion:).*$` between PRE and POST and asserts equality (17 lines).

## Verification scripts

All paths are relative to the repository root; all live in
`proposals/314-a-one-loop-four-point-positivity/`.

| Script | sha1 | B | What it checks |
|---|---|---|---|
| `check_r1_wording.py` | `ff59a1d1241ff662e13418c705a415e778b3b771` | 6108 | The R1 mathematics: C1, C1b, C2, C3, C4, C5 and the C6 control |
| `verify_314.py` | `9b5360d3d090b6594541d48d201a853c3f4bffb0` | 8085 | The round-1 derivation checks (reduction, kernel, Duhamel, negativity) |
| `make_payload_r2.py` | `d22b1b5091b6e72a1e62c6534f91f42a1225bee6` | 11522 | PRE pin, provenance, kit guards, package guards, splice, pins |

### Reproduction pack

Run from the repository root. Each command's expected invariant output is given.

**1. The R1 mathematics** — `python proposals/314-a-one-loop-four-point-positivity/check_r1_wording.py`
(exit 0). Expected, byte-for-byte against `check_r1_wording.out`
(sha1 `ccaf31c6c3fe12935eefbdcc84ffe5fabf387382`):

```
PASS C1 sum_i w_i tr((Sigma^{ab})^4) = 3/2 for all 45 coordinate pairs | max dev 0.00e+00 over 45 pairs
PASS C1b split: vector 2, spinor -1/2 | vector 2.000000, spinor -0.500000
PASS C3 B simple: rank 2, B^2 = -|w|^2|a|^2 P_plane, spinor square -1/4 |w|^2|a|^2 1 (20 trials)
PASS C2 sum_i w_i tr(B_i^4) = (3/2)|Theta p|^4|a|^4 for simple B (20 trials) | max dev 1.82e-12
PASS C5 leg-coefficient product of a real wave = 1/16 > 0 (20 trials, any phase, any sign of a) | max dev 1.49e-17
PASS C4 four legs sharing one generator: weighted trace = (prod c_j)(3/2)|Theta p|^4|a|^4 (20 trials) | max dev 1.71e-13
PASS C6 control: non-simple bivector (e0^e4 + e1^e6) has weighted trace 0, not 3/2: simplicity is essential | simple pieces 1.500000 1.500000, non-simple sum 0.000000
ALL PASS
```

The invariant the payload sentence rests on is C2's coefficient \(3/2\) and C5's \(1/16>0\). C6 is the
counterexample tooth: without simplicity the weighted trace is \(0\).

**2. The round-1 derivation checks** — `python proposals/314-a-one-loop-four-point-positivity/verify_314.py`
and the same with `--offdef`. Both exit 0 and print `ALL PASS`. Expected outputs are byte-identical
to the round-1 pins: `verify_314_r2.out` sha1 `acc39fc0f1c628dd4f83674a8838ce899a5d4dc9` and
`verify_314_r2_offdef.out` sha1 `ba9558201f8c46ee8971fd7db830ec199afccf37`, 1758 B each, matching
`verify_314.out` / `verify_314_offdef.out`. Round 2 changes no mathematics, so the outputs must be
byte-identical to round 1; any difference means the payload edit leaked into a check.

**3. The generator and the pins** — `python proposals/314-a-one-loop-four-point-positivity/make_payload_r2.py`.
Expected (see `make_payload_r2.out`, 40 `CTRL-FIRED` lines, no warnings):

```
provenance: payload_src_r2 = payload_src_r1 + ['R3', 'R1', 'R2'] (5881 B -> 6381 B)
PRE   chapters/appH-microscopic-proofs.tex sha1 030cad22f36e441ad83d24351421df3898d5085e  1777989 B
bib   sha1 6a035774a5b604ba35f4a6c2404a026abdbab0d7 46513 B (unchanged; IKKT1997 present)
anchor: count 1, PRE line 3370, preceded by item-224 paragraph (PRE line 3327)
payload guards: CLEAN
escape survival: OK (173 backslash commands)
GUARD status=True crlf=True noeps=True nolabel=True closer=True scope=True accounting=True slice=True
status lines unchanged: 17
refs resolved: ['ass:dictionary']
cites: ['IKKT1997']
INS   sha1 157d4e31253cdeab7c862a548082cd76df10181c 6417 B CRLF=35
POST  chapters/appH-microscopic-proofs.tex sha1 de01b9aa30a04c9910d97ea5278af3b7749d3a50 1784406 B
GENERATOR OK
```

The package guards, each with a positive control that must fire: `status-line`, `bare-lf`,
`epsilon-notation`, `new-label`, `single-closer`, `scope-rotation`, `scope-measure`, `scope-postype`,
`scope-closure`, `no-hermiticity-argument`, `no-reflection-positivity-claim`, `no-fails-claim`,
`no-bare-sigma-i`, `require-count`, `absent-wording`, `provenance-drift`, `provenance-noop`. The kit
adds its own guards with 23 injected controls (`CTRL-FIRED bom` … `CTRL-FIRED orphan-name`).

`REQUIRE` (each must occur exactly once): `not computed here`; `decided by the tree terms`;
`(numerical, values on these families only)`; `Hence \(\Gamma^{(4)}<0\) on every such wave`;
`the weighted species trace \(\sum_iw_i\operatorname{tr}((\Sigma_i^{(p,a)})^4)\)`;
`carried by all four legs up to sign and coefficient`;
`on the one-loop self-energy with a common proper-time cut-off`; `not a new property of`.

`ABSENT` (must not occur): `the weighted trace of the fourth power`; `as it carries \(V\),`;
`the two-point formula of the preceding paragraph).` followed by CRLF;
`the unit generator \(\Sigma_i\) of the plane`; `\operatorname{tr}(\Sigma_i\Sigma_i\Sigma_i\Sigma_i)`.
The last two pin the superseded r2a wording out of the payload.

**4. The out-of-repo compile certificate** —

```
python scripts/payload_kit.py cert <scratch-outside-repo> chapters/appH-microscopic-proofs.tex=proposals/314-a-one-loop-four-point-positivity/appH-spliced-r2.tex --probe "The one-loop quartic term of the transverse fluctuations at the constant block" --probe "the planar part, with Moyal phases only" --probe "needs no regulator" --probe "this is not computed here" --probe "decided by the tree terms" --probe "the generator of that plane, carried by all four legs" --probe "point formula of the preceding paragraph, on the" --probe "not a new property of"
```

Expected (`cert_r2.out`): the spliced file hash `de01b9aa30a04c9910d97ea5278af3b7749d3a50`
(1784406 B); `rc=[0, 0, 0, 0]`; 0 undefined citations, 0 undefined references, 0 multiply defined,
0 bibtex warnings; **`Overfull hbox: total 0, > 2.0pt 0, max 0.000pt`**; 704 pages; all eight probes
at count 1; `git diff --check` rc=0 with the trailing-space control firing; scratch trees removed;
`CERT PASS`.

**Pins.** PRE `030cad22f36e441ad83d24351421df3898d5085e` / 1777989 B.
INS `157d4e31253cdeab7c862a548082cd76df10181c` / 6417 B / CRLF=35.
POST `de01b9aa30a04c9910d97ea5278af3b7749d3a50` / 1784406 B.
Anchor PRE line 3370 → POST line 3405; the payload occupies POST lines 3370–3404.
The spliced file is `proposals/314-a-one-loop-four-point-positivity/appH-spliced-r2.tex`.

**Superseded round-2a variant, kept for audit** (never to be integrated): `payload_src_r2a.tex`
sha1 `da1916efa9e0e1befdb450020576d32b8eea94c7`, 6308 B, and its certificate `cert_r2a.out`
(`CERT PASS`, 8/8 probes once, 0 overfull). It carries the bare-\(\Sigma_i\) wording rejected in
(iv). `cert_r2_probe1.out` records the intermediate run with the fragile hyphen probe.

## Decisions Taken

1. **R2 (RESEARCHER-DECISION): keep the \(\varrho\) clause, tightened.** Reason and rejected
   alternative in "F2 / R2" above. Rejected: dropping the clause as redundant — it would discard the
   only record that the one-loop term shares item 219's \(\varrho\) non-invariance, which avenue (5)
   consumes, for no saving. Rejected: keeping the clause as in round 1 — the bare "as it carries
   \(V\)" does not point the reader at item 219 and leaves the clause readable as a new claim.
2. **R1 label: reject the reviewer's \(\Sigma_i^{\mu I}\) identification and the bare
   \(\Sigma_i\) alike; write the contraction.** Reasons in "F1 / R1" (i) and (iv). Rejected: applying
   the snippet verbatim — it would put a false identification of the generator into integrated text.
   Rejected: the bare-\(\Sigma_i\) shorthand — it collides with appH L7965 and L9358. Rejected:
   leaving round 1 unchanged — F1 stands.
3. **R1 normalisation: state \(\tfrac32|\Theta p|^4|a|^4\), not "unit … \(=3/2\)".** The unnormalised
   value is what C2 verifies and what the four-leg product actually produces; "unit" hides a scaling
   the sentence does not perform. Rejected: the reviewer's normalised form, which would require
   dividing by \(|\Theta p|^4|a|^4\) without saying so.
4. **R3: apposition rather than the reviewer's replacement phrase.** Reason in "F3 / R3". Rejected:
   the reviewer's exact wording — it deletes the (correct) adjacency cue for a larger diff, and the
   dispatch asked that the existing phrase name item 224 explicitly.
5. **New symbol \(\Sigma_i^{(p,a)}\).** Chosen over \(B_i\) because it keeps the manuscript's
   \(\Sigma_i^{\,\cdot}\) convention and its superscript slot carries the plane label. It is defined
   by formula in the sentence that uses it and appears nowhere else.
6. **Certificate probes must be hyphen-free.** Established from `payload_kit.py`'s flattening regex.
   All eight final probes are hyphen-free and source-unique.

No `RESEARCHER-DECISION` finding is left open. No question is deferred to the author.

## Milestone assessment

**Routine — no `MILESTONE.md` trigger.** Round 2 applies three wording fixes to a bounded sub-lemma
that the round-1 review already classified as "not a critical-path step and carries no milestone".
No critical-path step is derived, no missing link is closed, and no new assumption is introduced. The
review's own disposition ("Integrate after revision") is unchanged.

## Status-label recommendation

Critical-path list re-derived this session from `ch17-agenda.tex` L716–726 and the Problem A ledger
label at appH L15–17: at the current full-GR / matrix-derived scope Chapter 17 requires A, B, C, D1,
E, F, G-derived and N.

**Affected labels: none.** Problem A stays `OPEN` / `CRITICAL PATH` for the matrix-derived label /
`PROGRAMME CONDITIONAL`. Round 2 derives nothing beyond round 1 and changes no status text; the
generator asserts the 17 Status/Priority/Completion lines are byte-identical between PRE and POST.

## Author decision needed

**None.** The one `RESEARCHER-DECISION` (F2) is resolved above. The content input (package 311,
O1/O2) remains pending the author, but that is a pre-existing dependency of round 1, not a new
question raised by this round.

## Remaining open step

Unchanged from round 1, and not advanced by this round. To move the target at all, the programme
needs one of the review's ranked avenues, in its order:

1. the tree-level four-leg reflected form at order \(g^2\) on the strict time-zero class (\(V\) plus
   connection exchange) — the first order that decides interacting four-point positivity;
2. the four-linear form of \(\Gamma^{(4)}\) with two legs reflected by \(R_\pi\) at order \(g^4\),
   using the per-\(q\) Widder criterion of item 220 in the two-particle channel — the kernel is now
   ready and is the object this payload supplies;
3. the connection-fluctuation quartic term (\(\delta(-\Box)\neq0\));
4. a finite-\(N\) common regulator (avenue 2 of item 224);
5. the density step for the \(\varrho\) Hermiticity argument (a further no-go only).

Closing Problem A itself still requires either Assumption~\ref{ass:dictionary} derived or the chains
of the other critical-path problems re-derived without invoking it. Neither is close.

What round 2 transfers downstream: avenue 2 now has an accurate, certified statement of the species
trace and of the leg-coefficient sign, which is exactly the input its four-linear computation
consumes.

## Special instructions for the gatekeeper

1. **Scope limit.** This is a wording revision. Do not read it as deriving anything new, and do not
   treat the round-1 mathematics as re-established here: `verify_314.py` reproduces the round-1
   outputs byte-identically, which shows the payload edit did not perturb them, not that they are
   newly verified.
2. **The one thing to re-derive independently** is the R1 label question: whether the generator
   carried by a leg of \(\Gamma^{(4)}\) for a real transverse wave is the simple bivector
   \((\Theta p)\wedge a\) rather than a fixed coordinate pair \(\Sigma^{\mu I}\). The payload's
   deviation from the review snippet rests entirely on that, plus the two bare-\(\Sigma_i\) sites at
   appH L7965 and L9358, which should be read in context.
3. **Check C6 is a real control.** It asserts that a non-simple bivector has weighted trace \(0\),
   not \(3/2\). If it passes trivially the simplicity claim is untested.
4. **Do not accept** any sentence in the payload that asserts \(\varrho\) reflection positivity fails,
   that the measure is reflection positive, that the rotation form is nonnegative, or that Problem A
   is closed. Guards forbid all four; verify the controls fire.
5. **The Tier-3 Hermiticity argument must stay out.** Grep the payload for `Hermitian`,
   `sesquilinear` and `reflection positive`; all must be absent.
6. **Probe fragility.** Any rendered-text probe containing a hyphenated compound can fail on
   de-hyphenation even when the compile is clean. If a probe returns 0 while `rc=[0,0,0,0]` and
   0 overfull, suspect the probe before the text.
7. **Re-pin before integrating.** The PRE pin `030cad22…`/1777989 B was current at submission. If
   another chain has integrated appH since, the pin will differ and the payload must be re-spliced;
   do not splice onto a different PRE.
8. **Superseded files.** `payload_src_r2a.tex` and `cert_r2a.out` are audit records of a rejected
   wording. They must not be integrated. The file to splice is `appH-spliced-r2.tex` at POST
   `de01b9aa…`/1784406 B, built from `payload_src_r2.tex` at
   `c6f8891b…`/6381 B.