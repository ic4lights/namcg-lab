# Proposal 183-a-rank4-k0-noncentral-theta, round 2

Round-2 revision of `proposal-r1.md` in response to `review-r1.md`
(VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: M3 | FLAGS: PRIOR-CLAIM-ERROR).
Every finding M1, M2/M3, m1, m2, m3, m4 is addressed below. No new mathematics is
originated: M1 is a pure deletion, m1/m3/m4 are the review's optional one-phrase
clarifications, and the M3 factor-i correction is the review's stated smallest
correction (option (ii)). The r1 payload's central mathematics is unchanged and was
not re-derived here; the four s183 scripts are re-run and unchanged (39/11/8/22 PASS).

## Result

The round-2 payload is integration-ready and build-clean. Concretely:

1. **M1 (required).** The offending payload line 3 ("The formula for \(K_0\) in the
   free/Poisson lemma contracts \(\Theta^{-1}\) with two matrices, so the form
   \(\eta\) drops out of it.") is **deleted**. `payload_src_r2.tex` is produced from
   `payload_src_r1.tex` by `edit183_r2.py` with asserted occurrence counts; the deleted
   line was the payload's only occurrence of `\eta` and of "drops out". Two new
   forbidden-claim regression guards, `forbid-eta` and `forbid-drops-out`, each fire on
   an injected positive control, so the deletion cannot silently regress.
2. **m1/m3/m4 (optional minors, folded at no cost).** "the datum \(S\)" is named "the
   ordering datum \(S\)" (two sites); the coefficients of \(H=\mathsf c_kX_k\) are
   introduced as real; "the inverse of this commutator matrix is" is disambiguated to
   "the inverse of the coefficient matrix of this commutator map is".
3. **M2/M3 (author-domain, prepared not merged).** The factor-i normalization of the
   merged \(K_0\) is resolved as review option **(ii)** (keep the L26 display, re-anchor
   the prose so the real charge is read as \(-\mathrm iK_0\)) and is expressed as a
   splice script `m3corr_r2.py` over six unique anchors. It is **not** applied to
   `chapters/` by this agent; it is handed to the integrator/author, who decide whether
   it rides with the main-payload integration. See "Decisions Taken".
4. **Verification.** All PRE pins re-verified at work time; the generator's 23 kit
   controls + 18 forbidden-claim guards (incl. the two new ones) + 31 required tokens
   (12 mutation controls) + 3 r2-fold controls + escape-survival (631 = 631 backslashes)
   + notation-collision and reused-symbol checks all pass with fired controls; the four
   s183 scripts give 39/11/8/22 PASS; `payload_kit selftest` PASSes (23 controls); and
   two out-of-repo compile certificates (main payload; main payload + M3 correction) are
   both CERT PASS with **0 Overfull \hbox above 2pt** and clean `git diff --check`.

Nothing is closed. Problem A stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL.

## Target and status

Problem A (matrix-to-modular map), the ledger section `sec:status-A` of
`chapters/appH-microscopic-proofs.tex`. Current status quoted verbatim from the
problem-ledger appendix, `chapters/appH-microscopic-proofs.tex` L15--20:

> Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion:
> PROGRAMME CONDITIONAL. The general matrix-to-modular map remains unproved. A
> scope-limited Presentation-B model may retain Assumption~\ref{ass:dictionary} and
> claims no derivation from the matrix model.

At the current full-GR / matrix-derived scope the critical-path set is A, B, C, D1, E,
F, G-derived, N (ch17 `sec:ch17-done`); H, I, J may remain open within their stated
scopes. This round is a **revision** of an accepted-with-revisions payload, not a new
derivation: it removes one false payload sentence, folds three optional clarifications,
and prepares (does not apply) the author-domain M3 correction. **DERIVED** content is
unchanged from r1; **PROGRAMME-CONDITIONAL** scope is unchanged. No status, priority or
completion label is touched, and no scope change is proposed.

## Source reading

**digest + targeted reads.** The tree is permanently dirty, so `make_digest --check`
is not treated as evidence of freshness; the sha1 pins below are the evidence. Read in
full this round: `review-r1.md`; `proposal-r1.md`; `payload_src_r1.tex`; `make183.py`
(the pinned r1 generator, used as the template); `JOURNAL.md`; `check_anchors_r2.py`;
the `payload_kit.py` helpers relied on (`read`, `to_crlf_payload`, `guards`,
`check_payload`, `escape_survival`, `replace_once`, `splice_before`, `splice_report`,
`compile_cert`, `selftest`). Targeted re-reads of `chapters/appH-microscopic-proofs.tex`:
L12--21 (ledger label), L22--74 (Free/Poisson lemma and the General-sector paragraph
holding the M3 anchors), L1295--1324 (the item-179 comparison holding the L1307/L1308/
L1310 anchors), and the L1390--1407 Missing-step anchor region. No file was unreadable.
A full scan of every chapter was performed by the gatekeeper in r1 (protocol 3(c)) and
is not repeated here, because r2 changes no definition, assumption, scope statement or
status passage; it deletes one payload sentence, folds three payload phrases, and
prepares a prose correction to merged text.

## Research and reasoning

### M1 -- the deleted sentence (review M1, required)

The review's three independent objections all hold on re-check: (a) "the form \(\eta\)"
has no antecedent -- `\eta` occurred exactly once in `payload_src_r1.tex` (line 3) and
is never introduced; (b) the sentence is inaccurate -- appH L26 contracts
\(\Theta^{-1\mu\nu}\) with \(\hat X_\mu\) and \([\hat X_\nu,H_{\mathrm{quad}}]\), not
"two matrices", and since `\eta` appears nowhere in the printed formula there is nothing
that "drops out"; (c) `\eta` collides with heavy manuscript usage (the review counts 432
appH occurrences and 10 in `sec:status-A` alone). The correction is the review's
prescribed **pure deletion** of line 3; the payload is self-contained without it (line 4
continues "Here \([X_k,X_l]=\mathrm i\hat\Theta_{kl}\)\ldots"). `edit183_r2.py` asserts
the deleted line occurs once, that `\eta` and "drops out" are absent afterwards, and
that the r1 required-token spine survives. This matches the review's "Corrected
snippet" (lines 1--4 after the fix).

### m1 / m3 / m4 -- the folded minors (review m1, m3, m4, optional)

- **m1.** appH gives \(S\) two meanings; the payload disambiguates via "the datum
  \(S\)". Renamed to "the ordering datum \(S\)" at both sites (the "Keep the\ldots"
  list and the order-weight sentence). The string occurs exactly twice; both are
  replaced.
- **m3.** \(\mathsf c_k\) was not introduced by a "let". It is now introduced as real
  coefficients: "and on \(H=\mathsf c_kX_k\) with real coefficients \(\mathsf c_k\) the
  printed order alone gives\ldots". Reality is the consistent reading: the \(X_k\) are
  Hermitian and the framework's \(H\) is symmetric (payload L15), and the test-(d)
  constant \(c\) is already declared real (payload L49); the review itself suggests
  "real coefficients". The insertion is placed so the r1 required token "the printed
  order alone gives \(\tfrac{\mathrm i}{2}H-\ell\mathsf c_0\)\ldots" is preserved
  verbatim (asserted).
- **m4.** "the inverse of this commutator matrix is \(\hat\Theta^{-1}\otimes1\)" had a
  loose referent (the commutator matrix just described is \(\mathrm i\hat\Theta\otimes1\),
  whose matrix inverse is \(-\mathrm i\hat\Theta^{-1}\otimes1\)). Reworded to "the
  inverse of the coefficient matrix of this commutator map is \(\hat\Theta^{-1}\otimes1\)",
  the review's suggested clarification. The transfer display (payload L42--44) is
  untouched.

These are wording-only; no equation, sign or coefficient is altered.

### M2 / M3 -- the factor-i normalization (review M2/M3, author-domain)

The review's independent re-derivation (item (g)) is re-checked and stands: at constant
\(\Theta\) the Weyl symbol of the printed \(K_0=\tfrac12\Theta^{-1\mu\nu}
\operatorname{tr}(\hat X_\mu[\hat X_\nu,H_{\mathrm{quad}}])\) is \(\tfrac{\mathrm i}{2}
x^\mu\partial_\mu h = \mathrm i\times(\text{a real symmetric operator})\) for every word
order, so the printed \(K_0\) is \(\mathrm i\) times a real operator and the **real**
boost/diamond charge is \(-\mathrm iK_0\). The merged prose at appH L28--29, L1307 and
L1310 reads the printed \(K_0\)'s symbol/second-quantized form as the real charge, which
is false by a factor \(\mathrm i\). This is a pre-existing merged-text defect (M3 /
PRIOR-CLAIM-ERROR), not a defect of the proposal, and it is the author's to correct.

Two smallest corrections were on the table (review M2/M3):

- **(i)** one token at L26, `\frac12` -> `\frac{1}{2\mathrm i}`, which makes L28--29,
  L1307, L1310 true as written;
- **(ii)** keep L26 and re-anchor the prose so \(-\mathrm iK_0\) is read as the real
  charge.

**Option (ii) is chosen; the reasoning is in "Decisions Taken".** In brief: option (i)
redefines the displayed \(K_0\), which would falsify the payload's normalization
statements and every derived line that carries the printed factor (payload L25, L33--36,
L47, L49--52 and their required tokens), forcing a risky rewrite of verified
critical-path text or a follow-up package that leaves the manuscript inconsistent in the
meantime. Option (ii) leaves the payload -- the critical-path deliverable -- exactly as
the gatekeeper re-derived it, and localises the change to prose.

The correction is implemented as `m3corr_r2.py`, six `payload_kit.replace_once`
operations, each anchor verified unique in the current appH by `check_anchors_r2.py`
(count = 1 for all seven candidate anchors; the L26 display anchor is deliberately **not**
touched). Three are the review's named false claims; three more are a consistency
extension, flagged:

| anchor | line | review-named? | old -> new (essence) |
|---|---|---|---|
| A | L28 | yes | "is taken here to have Weyl symbol equal to\ldots" -> "is taken here, and \(-\mathrm iK_0\) is taken to have Weyl symbol equal to\ldots" |
| H | L1307 | yes | "identification of \(K_0\) \ldots \(2\pi K_0=-\ln\Delta_{\mathcal M}\)" -> "\(-\mathrm iK_0\) \ldots \(2\pi(-\mathrm iK_0)=-\ln\Delta_{\mathcal M}\)" |
| I | L1310 | yes | display "K_0=\mathrm d\Gamma_{\mathrm F}(k)" -> "\(-\mathrm iK_0=\mathrm d\Gamma_{\mathrm F}(k)\)" |
| D | L45 | **no (extension)** | "the Weyl symbol of \(K_0\) equals" -> "of \(-\mathrm iK_0\) equals" |
| E | L67 | **no (extension)** | "the semi-classical symbol of \(K_0\)" -> "of \(-\mathrm iK_0\)" |
| F | L1308 | **no (extension)** | "if \(K_0\) is \(\mathrm d\Gamma_{\mathrm F}\)" -> "if \(-\mathrm iK_0\) is\ldots" |

**Grammatical adjustment at L28 (flagged).** The review's literal option-(ii) replacement
"L28 'is taken here' -> '\(-\mathrm iK_0\) is taken here'" is ungrammatical as it stands,
because the display defines \(K_0\) and the clause "the algebraic operator\ldots is taken
here" would be left with two subjects. The script uses the grammatical adjustment
suggested in the dispatch: "is taken here, and \(-\mathrm iK_0\) is taken to have Weyl
symbol equal to\ldots", which keeps the display as the definition of \(K_0\) and states
that \(-\mathrm iK_0\) is the operator taken to carry the real Weyl symbol.

**Scope extension (flagged).** The review names L28, L1307, L1310. The same factor-i
reading also governs L45 ("Which of these charges the Weyl symbol of \(K_0\) equals"),
L67 ("if the semi-classical symbol of \(K_0\) were shown to recover") and L1308 ("if
\(K_0\) is \(\mathrm d\Gamma_{\mathrm F}\) of an operator"), which sit in the same
paragraph/block as the named claims. Re-anchoring only the three named sites would leave
the surrounding text reading \(K_0\) as the real charge and so internally inconsistent;
all six are therefore re-anchored, with D/E/F explicitly flagged as extending beyond the
review's named set. The gatekeeper may strike D/E/F if it judges the extension out of
scope; the three named claims (A/H/I) stand on their own.

No new physics, no new assumption, no label, and no displayed definition is changed by
the correction; the L26 display is asserted present and untouched.

### m2 -- certificate PDF byte variance (review m2, record-only)

Recorded, no action. The r1 certificate PDF was 3,756,362 B against a recorded
3,755,673 B; the review judges this metadata-only (same page count, same overfull
profile). The r2 certificates below report 3,756,316 B (main) and 3,756,511 B
(combined) at 517 pages, 0 overfull boxes; the byte count is not a quality metric and
the right-margin duty is discharged by the 0-boxes->2pt scan.

## Claim classification

- **Established identity/derivation (unchanged from r1, re-verified by the s183 runs):**
  the closed inverse and domain of \(\hat\Theta^{-1}\) at the rank-4 point; well-definedness
  of the six orders; the divergence identity \(\sum_k[X_k,(\hat\Theta^{-1})_{kl}]
  =-2\mathrm i\ell(\hat\Theta^{-1})_{0l}\) from \(\operatorname{tr}\operatorname{ad}E_0=2\);
  the spread formula and pair deviations on class \(\mathcal Q\); the Euler form and
  \(K_0[\ln h_{\mathrm P}]=\mathrm i\); the fluctuation transfer under \(\mathcal Y\) and
  \(K_0=0\) on multiplicity operators; the exact characterisation of test (d); the
  constant-\(\Theta\) statement that the printed \(K_0\) is \(\mathrm i\times\)symmetric.
- **Established (this round, mechanical):** M1 is a deletion of one payload sentence;
  m1/m3/m4 are wording-only; the M3 re-anchors are prose substitutions that leave the L26
  display and every equation intact.
- **Conditional result:** the M3 correction makes the merged prose true **iff** option
  (ii) is the author's chosen resolution; it is prepared, not applied, and is contingent
  on the author's/integrator's go-ahead.
- **Input (unchanged, payload L55):** the order weight \(\mathsf o\), the normalization
  \(-\mathrm iK_0\), the one-particle reading of the trace, the commutator-matrix reading
  of the bivector on fluctuations, the class of \(H_{\mathrm{quad}}\).
- **Unresolved:** \(H_{\mathrm{quad}}\) for this background, selection of \(\mathsf o\) or
  the vacuum, symbols of higher degree in \((x_0,x_1)\), interactions, regulated trace,
  error control; the general matrix-to-modular map.

## Proposed changes

### Change 1 -- the r2 payload insertion (replaces the r1 payload)

File: `chapters/appH-microscopic-proofs.tex`. Anchor (unique two-line form; the
single-line form has 9 hits and must **not** be used), appH L1396:

```latex
\paragraph{Missing step.}
An error-controlled identification of the algebraic inclusion generated
```

The payload `payload-r2.bin` (INS, 9,028 B, CRLF, 57 lines) is inserted **before** this
anchor by `payload_kit.splice_before`, exactly as in r1. The payload body is
`payload_src_r2.tex`; the only differences from `payload_src_r1.tex` are the M1 deletion
and the m1/m3/m4 folds. The closing status sentence is unchanged and scoped:

```latex
They do not identify \(-\mathrm iK_0\) or \(\mathrm d\Gamma_{\mathrm F}(k)\) with
\(H_D\) of Definition~\ref{def:rhoD} or with \(U_{\mathrm{ent}}\) of
Definition~\ref{def:Uent}, do not derive the dictionary assumption, and close nothing
in Problem~A.
```

The r1 payload (`payload-r1.bin`, INS `c4199dca`, POST `03d4123a`) is **superseded**; the
recorded r1 POST `03d4123a` (1,133,820 B) corresponds to the unrevised payload and must
not be integrated. The integrator splices `payload-r2.bin` at the same anchor and re-runs
`python scripts/build_check.py`.

### Change 2 -- the M3 factor-i correction (author-domain; optional, prepared not applied)

File: `chapters/appH-microscopic-proofs.tex`. Six in-line `replace_once` corrections;
each `old` string is asserted to occur exactly once. The L26 display is **kept**.

A (L28, review-named):

```latex
% old
is taken here to have Weyl symbol equal to the classical boost/diamond
% new
is taken here, and \(-\mathrm iK_0\) is taken to have Weyl symbol equal to the classical boost/diamond
```

H (L1307, review-named):

```latex
% old
an identification of \(K_0\) with a modular Hamiltonian in this sector must show that \(2\pi K_0=-\ln\Delta_{\mathcal M}\)
% new
an identification of \(-\mathrm iK_0\) with a modular Hamiltonian in this sector must show that \(2\pi(-\mathrm iK_0)=-\ln\Delta_{\mathcal M}\)
```

I (L1310, review-named):

```latex
% old
K_0=\mathrm d\Gamma_{\mathrm F}(k),\qquad k=-\frac1\ell\bigl(\pm X_0+\gamma_2X_2+\gamma_3X_3\bigr)
% new
-\mathrm iK_0=\mathrm d\Gamma_{\mathrm F}(k),\qquad k=-\frac1\ell\bigl(\pm X_0+\gamma_2X_2+\gamma_3X_3\bigr)
```

D (L45, extension), E (L67, extension), F (L1308, extension) substitute
`\(K_0\)` -> `\(-\mathrm iK_0\)` in the three phrases tabulated above; the exact
`old`/`new` byte strings are in `m3corr_r2.py`.

If the author declines the M3 correction, Change 1 stands alone (it is independent of
Change 2: the M3 anchors sit at L28--L1310, the payload insertion is at L1396, and they
do not overlap). `appH-combined-r2.tex` is provided only to certify that the two changes
coexist build-clean; it is not a separate deliverable.

### Stale passages elsewhere

None. No other manuscript passage asserts anything about \(K_0\), \(\hat\Theta\), the
spread formula or test (d) that the r2 payload contradicts (gatekeeper r1 full scan,
"No payload conflict found anywhere"). No bibliography entry is added or changed, so
`citecheck.py` is not applicable; the two arXiv records the r1 scout mentions
(0812.3761, 1502.06544) remain uncited in the payload.

## Verification scripts

All under `proposals/183-a-rank4-k0-noncentral-theta/`. Reproduction pack (run from the
repo root; expected invariant output in braces):

| command | checks | expected |
|---|---|---|
| `python proposals/183-a-rank4-k0-noncentral-theta/edit183_r2.py` | r1->r2 payload edit, asserted counts | `EDIT183_R2 OK`; dst sha1 `28b82309...`, 8971 B, 57 LF {M1 gone, m1 x2, m3, m4 present} |
| `python proposals/183-a-rank4-k0-noncentral-theta/check_anchors_r2.py` | M3 anchor uniqueness | all seven anchors `count=1` |
| `python proposals/183-a-rank4-k0-noncentral-theta/make183_r2.py` | pins, guards, controls, splice | `MAKE183_R2 DONE`; PRE `d2f8e11c...`; INS `5d5f1294...` 9028 B CRLF=57; POST `4b04526f...` 1133766 B |
| `python proposals/183-a-rank4-k0-noncentral-theta/m3corr_r2.py` | M3 six re-anchors | `M3CORR_R2 DONE`; m3corr `23f28d60...` 1124831 B; combined `38279a92...` 1133859 B |
| `python proposals/183-a-rank4-k0-noncentral-theta/s183_sym.py` | part 1 | `39 PASS, 0 FAIL` |
| `python proposals/183-a-rank4-k0-noncentral-theta/s183_sym2.py` | part 2 | `11 PASS, 0 FAIL` |
| `python proposals/183-a-rank4-k0-noncentral-theta/s183_sym3.py` | part 3 | `8 PASS, 0 FAIL` |
| `python proposals/183-a-rank4-k0-noncentral-theta/s183_num.py` | numeric, off-default l | `22 PASS, 0 FAIL` |
| `python scripts/payload_kit.py selftest` | kit invariants | `SELFTEST PASS (23 ...)` |
| `python scripts/payload_kit.py cert <scratch-outside-repo> chapters/appH-microscopic-proofs.tex=proposals/183-a-rank4-k0-noncentral-theta/appH-spliced-r2.tex --probe "The charge K0 at the operator bivector" --probe "selects no charge of its own"` | main-payload build | `CERT PASS`; 0 undefined, 0 multiply defined, Overfull >2pt 0, both probes 1 |
| same with `=...appH-combined-r2.tex` and an extra `--probe "is taken to have Weyl symbol equal to the classical boost"` | combined build | `CERT PASS`; Overfull >2pt 0; three probes 1 |

Recorded runs this round (logs kept beside the scripts): `make183-r2.out`,
`m3corr-r2.out`, `cert183-r2-main.out`, `cert183-r2-comb.out`. The two compile
certificates used out-of-repo scratch (`/tmp/cert183r2main`, `/tmp/cert183r2comb`),
which `compile_cert` removes; both report 517 pages, `rc=[0,0,0,0]`, 0 undefined
citations/references, 0 multiply defined, Overfull total 0 / >2pt 0 / max 0.000pt,
`git diff --check` rc=0 with the injected trailing-space control firing (rc=2).

### Pin table (re-verified at work time; integrator must re-verify before splicing)

| item | sha1 | bytes |
|---|---|---|
| PRE `chapters/appH-microscopic-proofs.tex` | `d2f8e11c5bde3947db6eb7f5df677ac6d6f67834` | 1,124,738 |
| PRE `bib/namcg.bib` (unchanged, no new entry) | `998b517f4569af2a6923c067ed5ec48f603ab4f3` | 42,597 |
| `payload_src_r1.tex` (r1, untouched) | `7c12e8339004f23ff4a60eb3a3840c2c74fd0449` | 9,024 |
| `make183.py` (r1 generator, untouched, pinned) | `d6c0139f5e95dcdbffda330c6d8bd073a443a22c` | 15,383 |
| `payload-r1.bin` (r1 INS, untouched) | `c4199dca129e6737058ccd95c7a9ed7e8033aae1` | 9,082 |
| `appH-spliced-r1.tex` (r1 POST, untouched, **superseded**) | `03d4123aebc0a2152329edb717fb5492a2e68f2c` | 1,133,820 |
| `payload_src_r2.tex` (r2 source) | `28b82309d59fa4284c1ca76978766f46ee8bc5d4` | 8,971 |
| `payload-r2.bin` (r2 INS) | `5d5f1294004bf5e7ae022c8fcbb2ac4ee81751a3` | 9,028 |
| `appH-spliced-r2.tex` (r2 POST, main payload) | `4b04526fc0c02d794c15d3df78cbd80b656c1dd0` | 1,133,766 |
| `appH-m3corr-r2.tex` (M3 on raw appH) | `23f28d60427089597c5450334db458466e42f9e8` | 1,124,831 |
| `appH-combined-r2.tex` (main payload + M3) | `38279a92bdf076cc44f5c150f7f734c312cd4bf6` | 1,133,859 |

Byte accounting: POST = PRE + INS exactly (1,124,738 + 9,028 = 1,133,766), confirmed by
`splice_report` and by slicing. The M3 correction adds +93 B on either base.

## Decisions Taken

1. **M3 option: (ii), not (i).** Chosen because option (i) (redefining the L26 display to
   \(\tfrac{1}{2\mathrm i}\)) would falsify the payload's normalization statements and
   every derived line carrying the printed factor (payload L25, L33--36, L47, L49--52),
   forcing either a risky rewrite of gatekeeper-verified critical-path text or a
   follow-up package that leaves the manuscript inconsistent meanwhile. Option (ii) leaves
   the payload -- the critical-path deliverable -- byte-faithful to what the gatekeeper
   re-derived, and confines the change to prose. Rejected alternative: option (i), on the
   payload-stability and inconsistency-window grounds above.
2. **M3 bundling: prepared in this package, applied by the integrator/author, not by this
   agent.** The correction is a merged-text (author-domain) fix, so this agent writes only
   the splice script `m3corr_r2.py` and the certification copies; it does not touch
   `chapters/`. Whether the correction rides with the main-payload integration is the
   author's/integrator's call (review: "author decides whether it rides with this
   integration"); Change 1 is independent of Change 2, so deferring the correction does
   not block the payload.
3. **M3 scope: six re-anchors, three flagged as an extension.** A/H/I are the review's
   named false claims; D/E/F (L45, L67, L1308) are re-anchored for internal consistency
   and flagged as extending beyond the review's named set. The gatekeeper may strike
   D/E/F without affecting A/H/I.
4. **L28 grammatical adjustment.** The review's literal "is taken here" -> "\(-\mathrm iK_0\)
   is taken here" is ungrammatical (the display defines \(K_0\)); the script uses
   "is taken here, and \(-\mathrm iK_0\) is taken to have Weyl symbol equal to\ldots".
5. **m1/m3/m4 folded; m2 recorded only.** The three optional minors are wording-only and
   folded at no cost; m2 (PDF byte variance) is metadata-only and recorded, not acted on.
6. **r1 artifacts left byte-untouched.** `make183.py` is hash-pinned and was not edited in
   place; the r2 generator is a new file `make183_r2.py`. Verified: `payload_src_r1.tex`,
   `make183.py`, `payload-r1.bin`, `appH-spliced-r1.tex` all retain their r1 hashes.

## Milestone assessment

**Routine.** This is a revision round of an already-admitted payload; it originates no
new critical-path derivation and closes no missing step. The M3 / PRIOR-CLAIM-ERROR
milestone was triggered by the r1 factor-i finding; r2 *prepares* its smallest correction
(option (ii)) but does not itself trigger a new milestone, and the correction's
integration remains the author's. Problem A's completion classification is unchanged.

## Status-label recommendation

None. Derived from the current problem-ledger appendix and ch17: the critical-path set is
A, B, C, D1, E, F, G-derived, N. Problem A remains **OPEN / CRITICAL PATH for the
matrix-derived label / PROGRAMME CONDITIONAL** (appH L15--20, quoted verbatim above). No
label is changed, proposed, or implied by this round.

## Author decision needed

**Whether the M3 factor-i correction (Change 2) rides with the main-payload integration,
and whether option (ii) is the author's chosen resolution.** This is merged-text
(author-domain) and is the only open author call. It does not block Change 1. If the
author prefers option (i) (one token at L26) instead, the payload's normalization
statements would need a follow-up package, as the review notes; this proposal does not
pursue that route.

## Remaining open step

For Problem A's original target (the general matrix-to-modular map), the named missing
step is unchanged from r1: specify \(H_{\mathrm{quad}}\) for this background (appH
L1315--1317), derive the order weight \(\mathsf o\), derive the two readings (commutator
matrix of the derivations; one-particle trace), extend beyond class \(\mathcal Q\) if the
eventual \(H_{\mathrm{quad}}\) is not quadratic, and supply the regulated trace,
interactions and error control. None of these is advanced by this round.

## Special instructions for the gatekeeper

- **Scope limits.** Change 1 (the r2 payload) is the integration deliverable; Change 2
  (the M3 correction) is prepared and certified but **not** to be integrated without the
  author's go-ahead. Do not assert that the M3 correction has been applied to `chapters/`.
- **What must not be asserted.** Nothing in this package closes Problem A, derives
  \(H_{\mathrm{quad}}\), selects \(\mathsf o\) or the vacuum, or changes any label. The
  payload's own closing sentence ("close nothing in Problem~A") is the scoped status.
- **Re-check.** (1) The M1 deletion: confirm `\eta` and "drops out" are absent from
  `payload_src_r2.tex` and that the two regression guards fire on injection. (2) The M3
  anchors: confirm each `old` string occurs exactly once in the current appH and that the
  L26 display is untouched. (3) The flagged extension D/E/F: judge whether re-anchoring
  L45/L67/L1308 is in scope or should be struck (A/H/I stand alone). (4) The L28
  grammatical adjustment. (5) Re-run the two certificates and the four s183 scripts; the
  PRE pin `d2f8e11c...` must still hold at integration time -- if appH has moved, STOP
  and re-anchor.
- **Byte accounting.** POST = PRE + INS exactly; the recorded r1 POST `03d4123a` is
  superseded by r2 POST `4b04526f...` and must not be spliced.