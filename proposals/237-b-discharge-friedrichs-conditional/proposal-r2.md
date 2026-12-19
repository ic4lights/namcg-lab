# Proposal 237-b-discharge-friedrichs-conditional, round 2

Target edge: `B.nonblock-h2-discharge-friedrichs-conditional` (Problem B, chain-3 head).
Round K = 2. Addresses `review-r1.md` (19,646 B, sha1 `0ec7fdf4fc68740f64dd7333e0f26b5195626104`).

## Round header and review disposition

Gatekeeper verdict (review-r1.md L5):
`VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: none | PROGRESS: first | OPEN: 0/1`.

Findings: **0 blocking / 1 major** (Finding 1, false script attribution) **/ 2 minor**
(Findings 2, 3, payload wording) **/ 1 recommendation** (Finding 4, citation — accepted as
"generic naming", nothing to add). The central discharge is accepted as mathematically sound
and honestly bounded. This round applies all required corrections and prepares the deferred
full payload (the gatekeeper disposition, review-r1.md L62: "the correction should be made
when the full payload is prepared").

r1 artifacts are byte-immutable and untouched: `proposal-r1.md` (28,423 B, sha1
`2edd50892747...`), `review-r1.md` (19,646 B), `verify237_r1.py` (19,051 B, sha1
`889d0f55...`), `verify237_r1_output.txt` (4,055 B, sha1 `dc59cdb8...`). Under the chosen
Finding-1 fix (option (b)) **no new script code is added**, so the r1 pack remains the
verification record; it was re-run this round and is byte-identical (see below).

## Corrections applied

### Finding 1 (major) — false script attribution. OPTION (b), attribution fix (no new code).

The r1 proposal twice attributed to `verify237_r1.py` section D a verification it does not
perform (the \(\sigma=0\) branch-equation escape). Section D carries only D1 (semi-boundedness),
D2a (Hardy ratio), D2b (threshold \(1/4\)), D2c (\(c>1/4\)) — 12 checks, none involving
\(T(i\nu)\), \(\cosh\), or the branch equation. The underlying math is correct and was
verified in item-236's review, but not by this script. Option (b) corrects the attribution;
no new code. (Option (a), adding a section-D check, was rejected: it would add script code
and duplicate item-236's verification.)

**(i) §5 point 1 (proposal-r1.md L173-179).** The sentence

> `\(\sigma=0\) escapes it (\(T(i\nu)=2\cosh(\nu\pi)\ge2\), verified in the script, section D).`

is replaced by the gatekeeper's exact text (review-r1.md L71), math markup adapted to
\(...\):

> `\(\sigma=0\) escapes it: at \(\sigma=0\) the branch function is
> \(T(i\nu)=2\cosh(\nu\pi)\ge 2\) with equality only at \(\nu=0\), so the equation
> \(T(\mu)=2\) has no attractive root — established in item-236's review (review-r1, Checks
> performed), not re-run in this script. This script's section D verifies the related sharp
> Hardy threshold \(1/4\) that underlies the item-235 obstruction.`

**(ii) "Verification scripts" section-D bullet (proposal-r1.md L293-296).** The clause

> `for \(c>1/4\) the form at threshold \(=1/4-c<0\); \(\sigma=0\) escapes the item-235
> obstruction (\(T(i\nu)=2\cosh(\nu\pi)\ge2\)).`

is marked (preferred over dropping it, per the coordinator: smaller diff, preserves what
section D relates to):

> `for \(c>1/4\) the form at threshold \(=1/4-c<0\); \(\sigma=0\) escapes the item-235
> obstruction (item-236; not re-checked here).`

**Untouched (real attribution).** proposal-r1.md L128-129 — "the regular domain is the
unique member with trivial jump matrix, verified in the script, section C" — is left as is:
section C genuinely carries C1a/C4 (the \(J=\mathbb 1 \iff (\tau,\sigma)=(1,0)\) uniqueness).

### Finding 2 (minor) — payload wording (review-r1.md L38).

In the payload fence,

> `The regular domain at the rays is therefore selected by the matrix action itself`

becomes (gatekeeper's first suggested rewording):

> `The regular domain at the rays is therefore selected by the one-loop quadratic form`

This keeps the finite-\(N\) matrix continuum limit clearly out of scope (it is Problem A).

### Finding 3 (minor) — payload scope sentence (review-r1.md L40).

Make the Dirac distinction explicit so the two clauses cannot read as contradictory:

> covered: `and the scalar and Dirac sectors with the recorded gluings`
> → `and the scalar and Dirac sectors' transmission data with the recorded gluings`

> not-treated: `the Dirac half of the locality assumption`
> → `the Dirac half of the locality assumption (the monodromy statement)`

The discharge covers the Dirac sector's transmission data / Friedrichs domain; the Dirac
half of Assumption L (the monodromy \((-1)^{n+1}\) locality statement) is a separate open step.

### Finding 4 (recommendation) — citation. No citation asserted.

Generic naming of the representation theorem is accepted (review-r1.md L42). No `\cite` and
no `bib-insert` is added this round; `cite_keys=set()` in the guard config pins "no
citation". The theorem's exact location remains "not independently verified" (the r1 web
lookup returned no record); nothing is invented. If an explicit citation is later wanted, it
must be confirmed with `citecheck.py` before any `\cite`.

## Full corrected payload (the integrable fence)

The r1 fence with Findings 2-3 applied. Finding 3b spans an r1 line break, so the paragraph
body is joined and re-wrapped (width 80); the wording changes are what Findings 2-3 require,
and LaTeX reflows the line breaks. The inline-math tokens `\(\tau=1\), \(\sigma=0\)` are
space-free and are not split. The scoped closer and minimal structure are kept.

```latex
\paragraph{The Friedrichs extension is forced by the one-loop form (discharge; not closure).}
Keep the setting of the paragraph on the transmission data of the doubling
gluing. The one-loop operator is the Hessian of the quadratic action at the
Gaussian order, which is the doubled-coefficient form; the Hessian is the
operator associated with that closed, semi-bounded form by the representation
theorem for such forms, so it is the Friedrichs extension, not one self-adjoint
extension among many. The form domain, the closure of the smooth sections under
the form norm, forces the field to be continuous across each ray, and the
operator equation then forces the normal derivative to be continuous as well,
since a jump would contribute a surface delta that is not square-integrable. The
regular domain at the rays is therefore selected by the one-loop quadratic form,
and the transmission data are the unique member \(\tau=1\), \(\sigma=0\) of the
uniform family. These statements are for the one-loop Gaussian order, the
recorded doubling structure, the bounded jumping coefficient, and the scalar and
Dirac sectors' transmission data with the recorded gluings. They do not treat
the finite-matrix continuum limit, which is gated on Problem~A, the connection
sector's index-dependent data, per-ray data, the matrix-fibre lift, the Dirac
half of the locality assumption (the monodromy statement), or the
polyhomogeneous expansion, and they do not establish fixed-volume stationarity
of the tensor block. Problem~B remains open and PROGRAMME CONDITIONAL.
```

## Scoped status sentence (for the record)

Verbatim from review-r1.md L77:

> *Within the one-loop/Gaussian scope, the recorded doubling structure and the bounded jumping coefficient, the one-loop operator is the Friedrichs extension of the doubled-coefficient form and the transmission data are the unique (τ,σ)=(1,0), J=identity; the identification remains PROGRAMME-CONDITIONAL on the path-integral premise and the finite-N continuum limit (Problem A), and Problem B remains open and PROGRAMME CONDITIONAL.*

## Full payload certificate

### Canonical bytes

`scratch/payload237_r2_canonical.tex`: **1,579 B**, sha1
`fd5d827fa3f4be46c3e61ae469a3f724f34d24ca`, **7 backslashes**
(\paragraph ×1, \tau ×1, \sigma ×1, plus the four \( \) delimiters), **21 CRLF pairs**,
UTF-8 without BOM, ASCII-only, wrapped closer
(`Problem~B remains open and PROGRAMME CONDITIONAL.\r\n\r\n`). Emitted by
`scratch/build237_payload.py` from the proposal-r1.md fence with Findings 2-3 applied;
fail-closed asserts on byte count, backslash count, closer, CRLF cleanliness, ASCII, inline
balance.

### payload_kit guards (wrapped-closer GuardConfig convention)

`scratch/guard237_r2.py` imports `scripts/payload_kit.py` and calls the guard API directly
on the final bytes (no CLI subcommand; the contiguous docstring form would fail closed, so
actual CRLF bytes are used):

- `GuardConfig(closer=b'Problem~B remains open and PROGRAMME CONDITIONAL.\r\n\r\n',
  closer_token=b'Problem~B remains open', cite_keys=set(),
  token_counts={b'\\tau':1, b'\\sigma':1})`.
- `payload guards: CLEAN`.
- **24 positive controls, all FIRED**: bom, bare-lf, bare-cr, control-byte, double-blank,
  trailing-ws, label:no-such-label-kit, display-balance, inline-balance, brace-balance,
  long-inline, non-ascii, start, closer, closer-count, closure-claim, process-language,
  cite:NoSuchKeyKit1999, new-label, escape-tail (the item-144 corruption), inline-split,
  double-backslash-cmd, orphan-name, token-count:\tau.
- **Backslash-survival guard (item-144):** `escape_survival(r1_fence_src, payload)` returns
  `{}` — the backslash-command multiset is preserved from source to final bytes (Findings 2-3
  change wording, not commands).

### Out-of-repo compile certificate (item-108: hygiene passes != compiles)

`scratch/cert237_r2.py` uses `payload_kit.compile_cert` with a scratch dir **outside the
repository**; the spliced copy is the working-tree appH (pin-verified) with the canonical
payload inserted before the anchor (item-236 payload kept verbatim), compiled with the book
preamble (`pdflatex; bibtex; pdflatex; pdflatex`):

- sequence rc = `[0, 0, 0, 0]`.
- undefined citations: **0**; undefined references: **0**; multiply defined: **0**;
  "There were undefined": 0; bibtex Warning--: 0.
- Overfull \hbox: total **0**, > 2.0pt **0**, max **0.000pt** (right-margin discipline met).
- Output written: 579 pages.
- PDF probes (pdftotext): `forced by the one-loop form` ×1, `selected by the one-loop
  quadratic form` ×1 — the new paragraph and the Finding-2 wording are present in the PDF.
- Throwaway repo (`core.autocrlf=input`): `git diff --check` rc=0, 0 lines; the injected
  trailing-space control fired (rc=2) — the whitespace guard is not vacuous.
- **CERT PASS.** Spliced-copy pin: POST sha1 `87c3c02c7abf7f31ee4487815af11f49de324f1a`,
  1,361,047 B.

`scripts/build_check.py` and `scripts/make_digest.py` were **not** run (exclusive to the
orchestrator); the out-of-repo compile above is this round's certificate.

### PRE / POST splice accounting

| | sha1 | bytes |
|---|---|---|
| PRE (working-tree appH, pin-verified) | `931b39b7b75b04ff230399f8b32086213aaa45b9` | 1,359,468 |
| INS (canonical payload) | `fd5d827fa3f4be46c3e61ae469a3f724f34d24ca` | 1,579 |
| POST (recomputed by slicing) | `87c3c02c7abf7f31ee4487815af11f49de324f1a` | 1,361,047 |

- POST == PRE + payload bytes: **True** (1,359,468 + 1,579 = 1,361,047).
- Independent slice `pre[:i] + payload + pre[i:]` == `splice_before(pre, anchor, payload)`:
  **True**.
- Anchor PRE line **2309** → POST line **2330**; payload occupies POST lines **2309-2329**
  (21 lines).
- Anchor preceded by a CRLF blank line in PRE: **True** (blank-line join per the item-236
  accounting convention).
- **Insert-only**; the item-236 payload (appH L2288-2307) and the anchor are kept verbatim.

### Live anchor re-verification

The anchor `\paragraph{Which first law is established (conditional; not closure).}` occurs
**exactly once** in the live `chapters/appH-microscopic-proofs.tex` (re-hashed this round:
sha1 `931b39b7...`, 1,359,468 B, 6,851 lines; anchor at L2309, post-item-236 numbering).
Tree pins matched before anchoring; no stop-and-report condition arose.

## Explicit statements

- **No citation is asserted.** No `\cite`, no `bib-insert`, no `citecheck` run this round
  (the payload cites nothing and is self-contained; guard `cite_keys=set()`).
- **No status/priority/completion-label change anywhere.** Problem B stays
  `Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL.` verbatim
  (appH L2203-2205). The payload's scoped closer "Problem~B remains open and PROGRAMME
  CONDITIONAL." is unchanged.
- **No closure by scope.** The payload's scope sentence (Findings 2-3 applied) lists the
  finite-matrix continuum limit, connection-sector data, per-ray data, matrix-fibre lift,
  Dirac half of locality, polyhomogeneous expansion, and fixed-volume stationarity as NOT
  treated.

## r1 pack re-run confirmation

`python -I proposals\237-b-discharge-friedrichs-conditional\verify237_r1.py` →
`RESULT: all 45 checks PASS.`, exit 0, output **byte-identical** to the pin (sha1
`dc59cdb8d5cbe9e1bcddeadbecf101b11bbd696e`, 4,055 B). No new script code (Finding 1 option
(b)), so the r1 pack remains the verification record.

## Files in this round

- `proposal-r2.md` (this file); r1 files untouched.
- `JOURNAL.md` — r2 entry appended.
- `scratch/payload237_r2_canonical.tex` — canonical payload (1,579 B).
- `scratch/build237_payload.py`, `scratch/guard237_r2.py`, `scratch/cert237_r2.py`,
  `scratch/emit237_payload.py` — build / guard / compile-cert / fence cross-check helpers.

No files outside the assigned `proposals/` folder and `scratch/` (git-ignored) were changed.