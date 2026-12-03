# Proposal 159-a-finite-measure-collar-weyl-classification, round 2

Round 2 (revision round) responding to `review-r1.md` (ACCEPT WITH REQUIRED REVISIONS:
Findings 1 BLOCKING, 2 MAJOR-interaction, 3 MINOR, 4 MINOR-recommended, 5 MECHANICAL,
6 INFORMATIONAL). The mathematics of r1 is unchanged except where the review required
scope qualifiers; all payload-dependent pins and the compile certificate are regenerated.

## Result

On the recorded rank-4 \(A_{4,12}\) chart family \(G_{n,j,\lambda}=(E+\lambda)B^nD^m\)
(\(m=2j\)) under the comparison density \(d\mu_c=e^{c\tau}d\mu_0\), the package derives:

1. **Rigidity (m\(\ge\)1, r2-scoped).** Via the unitary \(W_c\psi=e^{c\tau/2}\psi\) and the
   \(\mu_c\)-adjoint anti-involution \(E\mapsto-E-2-c\), \(B\mapsto B\), \(D\mapsto-D-c\):
   for \(c\neq0\) no \(\lambda\) makes the original family symmetric at odd \(m\) or
   skew-symmetric at **even \(m\ge2\)**, and the recorded symmetric value \(\lambda=n+1\)
   is rigid to \(c=0\).
2. **m=0 record (new, closing review Finding 1 by converting it into data).** At \(m=0\)
   the obstructing \(mc\,E\,D^{m-1}\) term is absent, the skew condition reduces to
   \(\lambda-2-c-E=-(E+\lambda-2n)\), so the original family **is** skew-symmetric at the
   unique value \(\lambda=n+1+\tfrac c2\) (never symmetric, any \(c\)), and
   \(\nu_c=\mu/(4^n(-1)^ns^n)\) is purely imaginary (\(\sigma\)- and \(c\)-independent):
   \(\operatorname{Re}\nu_c\equiv0\) forces defect spaces \((0,0)\) for **every**
   \(\lambda\) and \(c\) (the threshold iff survives with both sides false; raw divergence
   of \(\int_0^\infty x^{p-1}dx\) at \(x=0\) for \(p\le0\) and \(x\to\infty\) for \(p>0\)
   checked for \(p\in\{2/5,0,-3/10,17/10\}\)). The shifted member \(\widetilde G_{n,j}\)
   and \(W_c\widetilde G_{n,j}W_c^{-1}=G_{n,j,n+1}\) hold for all \(m\) including \(0\)
   (per the review, these were **not** scoped).
3. **Generic reality (r2 correction, Finding 3).** \(\nu_c\) is **in general** non-real
   for \(c\neq0,\sigma\neq0\), possibly real at finitely many \(\sigma\): exactly
   \(m\cdot\arg(\tfrac c2-\mathrm i\sigma)\in\tfrac\pi2+\pi\mathbb Z\), i.e.
   \(\sigma_k=(c/2)\tan\frac{(2k+1)\pi}{2m}\) over \(k\ge0\) with \(2k+1<m\) — at most
   \(\lfloor m/2\rfloor\) exceptions for \(\sigma>0\) (\(m=1\): none; \(m=2\):
   \(\sigma=c/2\), verified \(\nu_c=0.5\) exactly at \(n{=}1,c{=}1\); \(m=3\):
   \(\sigma=c/(2\sqrt3)\), verified). \(|\nu_c|\) is \(\sigma\)-even and
   \(\operatorname{Re}\nu_c\) \(\sigma\)-odd, so the \(\mu=\pm\mathrm i\) surviving labels
   are complementary **sets of positive measure in \((s,\sigma)\) when \(m\ge1\)**
   (Finding 2 scope); at \(m=0\) both surviving sets are empty, which is why the
   qualifier is needed and why the m=0 clause states \((0,0)\).
4. **Unchanged from r1 (tiers unchanged).** Fibre threshold iff
   \(\operatorname{Re}\nu_c>0\) and \(\lambda>1+c/2\) (all \(m\); vacuous at \(m=0\));
   weight \(w_c=\frac1n(n/\operatorname{Re}\nu_c)^{p_c/n}\Gamma(p_c/n)\),
   \(\Gamma\)-pole at \(\lambda=1+c/2\), value \(1/\operatorname{Re}\nu_c\) at
   \(\lambda=n+1+\tfrac c2\); \(c=0\) reduction to the recorded dichotomy; even-\(m\ge2\)
   deformation effect; half-collar finiteness iff \(c>0\); total measure infinite for
   every \(c\); line independence; the bounded negative "no finite total measure with
   nontrivial defect data within (H1)-(H3)".

All statements are exact identities/integrability checks on the chart comparison family
only. Nothing is closed: they decide no gauge as matrix-derived, leave \(\kappa\) open,
and do not close Problem A.

## Target and status

- Problem: **A** (matrix-derived infrared data / defect-space classification), an `A.map`
  comparison-datum edge — same target as r1.
- Current ledger status (appH Problem A, re-read this round): "Status: OPEN. Priority:
  CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL."
  Unchanged by this package; no label is touched anywhere.
- Original target: unchanged (A is closed only by a matrix-derived derivation).
- Dependencies: none added. This package consumes only the recorded chart, family,
  dichotomy and trace-measure passages.
- Classification of this edge: **PROGRAMME-CONDITIONAL** (chart-level comparison datum,
  never matrix-derived), as in r1.
- Critical-path set re-derived from ch17/ledger: A, B, C, D1, E, F, G-derived, N; this
  package bears on A only, and does not gate or close anything on that list.

## Source reading

digest + targeted reads (no full scan: this package changes no definition, assumption,
scope statement or status passage of the manuscript — it inserts one clearly scoped
comparison-datum paragraph; review-r1 concurred "no SCAN-TRIGGER"). Read in full this
round: `review-r1.md`, `proposal-r1.md`, `pass-repro-r1.md`, `verify_159_r1.py`,
`make_payload_r1.py`, appH L330-359 (record dichotomy, "when \(m\ge1\)" precedent at
L359, m=0 skew-adjointness at L337, L347 even-m \(\lambda=n+1\)), L376-390 (trace
measure, L384 density uniqueness), L440-474 (158 paragraph, anchor region), ch17
Problem A passage (review-r1 verbatim, re-checked). Digest freshness: tree permanently
dirty, `DIGEST CURRENT` is no freshness evidence; I re-hashed live
`chapters/appH-microscopic-proofs.tex` = `825d838a19ac7c6379bf7686568174e2679ea7fc` /
1,010,337 B **before splicing and again after all writes** — unchanged (no drift; anchor
byte 68009 re-verified). No unreadable files.

## Research and reasoning

Review Finding 1 is a genuine scope error and Finding 2 is its same-quantifier
companion; I re-derived both independently rather than importing the gatekeeper's
algebra:

- Skew condition at \(m=0\): \(G^{\dagger_c}=B^n(\lambda-2-c-E)\) (the
  \(({-}1)^m(D{+}c)^m\) factor is 1; the commutator term that blocks solvability at
  \(m\ge1\) is \(mc\,E D^{m-1}\)-type and vanishes), while
  \(G=B^n(E+\lambda-2n)\); skew \(G^{\dagger_c}=-G\) gives \(2\lambda-2-c-2n=0\), a
  **unique solvable** value \(\lambda=n+1+c/2\). Symmetry would force the \(E\)-coefficient
  \(-2=0\): never. Rigidity is therefore an \(m\ge1\) statement, matching the manuscript's
  own "when \(m\ge1\)" precedent (appH L359).
- \(m=0\) fibre: \(\nu_c=\mu/(4^n(-1)^ns^n)\in\mathrm i\mathbb R^\times\) exactly
  (float-real part 0.0 bitwise), hence \(\operatorname{Re}\nu_c\equiv0\) and the
  \(\lambda\)-integral \(\int_0^\infty x^{\lambda-1-c/2-2}(\cdot)dx\) diverges for every
  real exponent (endpoint test above): defect \((0,0)\) for all \(\lambda,c\). The iff
  statement itself remains true (both sides false).
- Generic reality: \(\nu_c\in\mathbb R \iff \mu/\!\prod\in\mathbb R \iff
  z^m\in\mathrm i\mathbb R\), \(z=\tfrac c2-\mathrm i\sigma\in\) lower half-plane;
  \(m\arg z\in-\tfrac\pi2-\pi\mathbb Z\) gives the closed form \(\sigma_k\) above, finite
  in number (this is why "finitely many \(\sigma\)" is right at every \(m\), and at
  \(m=0\) there are zero exceptions — the clause needs no m-scope; only the
  positive-measure complementarity does, since it asserts nonempty half-measure sets).
- r2 verify additions (268 checks total = r1's 150 inherited + 24 extended-loop rows +
  12 B3m0 + 76 I3/I3s + I2 + I4 + I5 + H3 + H3b + H4; 21 mutants): `PAIRS0=[(1,0),(2,0),
  (3,0)]` joins the A1/A2sum/B1/B2a/B3/B4 loops (identities hold at \(m=0\));
  **PAIRS0 deliberately does NOT join B2b** (m=0 solves — including m=0 there would
  assert a false rigidity) nor the E1 LC grid (m=0 is LP even for \(c<2n\)); I3 covers
  \(n\in\{1,2\}\times c\in\{-1.5,-0.5,0,0.7,2,3.5\}\times\lambda\in\{1{+}c/2\mp0.4,
  n{+}1\}\times\mu=\pm\mathrm i\) = 72 rows + \(\sigma\)-scan 4; I5 records the iff at
  \(\lambda=n+1\) including the \(c<2n\) teeth. H3 verifies the two exact exceptions
  (\(\nu_c=0.5\); \(1/(4|z|^3)\)) and \(m=1\) never; H3b shows both Re-signs occur for
  every \(m\in\{1..5\}\) (positive-measure content); H4 shows empty m=0 survival.
- verify_159_r2.py is **mechanically built** from the byte-frozen r1 script
  (`build_verify_r2.py`: 26 asserted-unique replacements + 5 residual guards + backslash
  parity guard), so r1's 150 verified checks are inherited byte-for-byte; it also carries
  the review-Finding-4 fixes: docstring `rho_c = l^-2 r^{-2-c}` -> `r^{-2+c}`, header
  \(\nu\) expression `e^{2nt}` dropped, `l2_finite` docstring now states the \(x=e^{-2t}\)
  after-\(W_c\) meaning with \(\lambda\mapsto\lambda-c/2\), \(\nu\mapsto\operatorname{Re}\nu_c\).
- Literature: none used or needed (no citations in the payload; "Weyl" is the object name
  of the already-recorded fibre ODE, per review-r1 Rule-7 audit). No bib entries:
  `citecheck.py` not applicable; no labels/refs added: `label_index.py` not applicable.

Comparison with original target: same as r1 — a comparison-datum classification edge on
A; the m=0 corrections make the paragraph true as written for the full family.

## Claim classification

- Established derivation (hand + symbolic): \(W_c\) unitary equivalence and conjugation;
  \(\mu_c\)-adjoint; rigidity for \(m\ge1\); **m=0 skew value \(\lambda=n+1+c/2\) and
  never-symmetric** (new); shifted member and \(W_c\widetilde G W_c^{-1}=G_{n,j,n+1}\)
  (all \(m\)); \(\nu_c\) formula and exception set \(\sigma_k\) (new closed form);
  \(|\nu_c|\)-even/\(\operatorname{Re}\nu_c\)-odd; weight closed form, \(\Gamma\)-pole,
  \(1/\operatorname{Re}\nu_c\) value; half-collar and total-measure facts.
- Conditional result (on the chart family + exponential \(\tau\)-deformation class):
  threshold iff and its \((s,\sigma)\)-label geometry; **positive-measure complementarity
  for \(m\ge1\)**; m=0 defect \((0,0)\) (numeric-verified convergence law, checked not
  proven as quadrature).
- Input/comparison datum: \(c\neq0\) itself (mandated by recorded density uniqueness,
  L384); even-m\(\ge2\) dichotomy flip is a derived consequence, recorded as comparison.
- Conjecture/mechanism: none asserted.
- Unresolved: everything beyond hypotheses (H1)-(H3) (see Remaining open step).

## Proposed changes

File `chapters/appH-microscopic-proofs.tex` (the only manuscript file; integrator owns
the edit). Integration point identical to r1:

- Anchor (verified unique this round): the two-line sequence
  `\paragraph{Missing step.}` newline `An error-controlled identification` at byte 68009
  (PRE line 467). The bare heading `\paragraph{Missing step.}` occurs 9 times and must
  **not** be used as an anchor.
- Insert the single paragraph below immediately **before** the anchor (after the blank
  line ending the 158 defect-components paragraph, whose last sentence "…and do not
  close Problem~A." stays). Everything from `\paragraph{Missing step.}` onward stays
  byte-identical.
- Closer sentence kept verbatim from r1 (last sentence, "…they leave the choice of
  \(\kappa\) open, and they do not close Problem~A."); closer count 10 -> 11.
- No other file changes; no `bib/` entries; no `\ref`/`\label`/`\cite` added; no status,
  priority or completion wording anywhere (guard-enforced).

**Changes in r2** (vs `payload_src_r1.tex`; full diff = 5 regions, 27 changed lines,
everything else byte-identical — `diff --strip-trailing-cr payload_src_r1.tex
payload_src_r2.tex`):

- R1-a (L21): "skew-symmetric for even \(m\)" -> "even \(m\ge2\)".
- R2+R1-b (old L38-41 -> new L38-42): "\(\nu_c\) is non-real when…" -> "in general
  non-real when \(c\neq0\) and \(\sigma\neq0\), possibly real at finitely many
  \(\sigma\)"; "…complementary sets of positive measure in \((s,\sigma)\)" -> "…in
  \((s,\sigma)\) when \(m\ge1\)." (Finding 2).
- R1-c (old L60-61): "for both parities of \(m\)" -> "for both parities of nonzero
  \(m\)" (the \(\lambda=n+1\) / \(c\ge2n\) clause inherits the scope).
- R1-d (old L64 -> L65): "At even \(m\)" -> "At even \(m\ge2\)".
- New sentence (Finding-1 recommended clause, +3 lines): "At \(m=0\) the original family
  is skew-symmetric at \(\lambda=n+1+\tfrac c2\), and \(\operatorname{Re}\nu_c\equiv0\),
  so its defect spaces are \((0,0)\) for every \(\lambda\) and \(c\)."
- NOT changed (review: must not be scoped): L22 rigidity clause (true at \(m=0\): the
  skew value moves off \(n+1\)) and L27-28 shifted-member / \(W_c\widetilde G
  W_c^{-1}=G_{n,j,n+1}\) (hold at \(m=0\)).

Payload (insert verbatim; byte-identical to `payload_src_r2.tex`, LF, 74 lines,
`3e23e6f8e35f5247e55e8eeb1be442afe48efcbd` / 4,361 B):

```latex
\paragraph{Fibre Weyl thresholds under exponential deformations of the chart density.}
As a comparison datum for the recorded deficiency computation, deform the chart
measure by a positive exponential in \(\tau\),
\[
d\mu_c=e^{c\tau}\,d\mu_0 ,
\]
with real parameter \(c\). The trace measure is a constant multiple of the flat chart
measure and, up to a constant, the only Hamilton-invariant density on \(\Omega\): the
deformation is a chart-level comparison datum, not a matrix trace density candidate,
and the recorded rigidity pins \(c=0\) within the matrix-derived class. The half-collar
\(\{\tau<-T\}\) has finite \(\tau\)-measure if and only if \(c>0\), the transverse
factor is unchanged, and the chart distances are untouched. The map
\(W_c\psi=e^{c\tau/2}\psi\) is unitary from \(L^2(\mu_c)\) onto \(L^2(\mu_0)\), and the
family conjugates as
\[
W_c\,G_{n,j,\lambda}\,W_c^{-1}
=(E+\lambda-\tfrac c2)\,B^{n}\,(D-\tfrac c2)^{m};
\]
the \(\mu_c\)-adjoint anti-involution is \(E^{\dagger_c}=-E-2-c\), \(B^{\dagger_c}=B\),
\(D^{\dagger_c}=-D-c\). Consequently, for \(c\neq0\) no value of \(\lambda\) makes the
original family symmetric for odd \(m\) or skew-symmetric for even \(m\ge2\), and the
recorded symmetric value \(\lambda=n+1\) is rigid to \(c=0\). A symmetric replacement
exists at every \(c\): the shifted member
\[
\widetilde G_{n,j}=(E+n+1+\tfrac c2)\,B^{n}\,(D+\tfrac c2)^{m}
\]
is symmetric for odd \(m\), skew-symmetric for even \(m\), and obeys
\(W_c\widetilde G_{n,j}W_c^{-1}=G_{n,j,n+1}\), so its defect spaces are the unitary
images of the recorded ones. Fibrewise, the defect equation
\(G_{n,j,\lambda}^{\dagger_c}\psi=\mu\psi\) with \(\mu=\pm\mathrm i\) reduces under
\(W_c\) to the recorded fibre ODE with the label shift
\(-\mathrm i\sigma\mapsto\tfrac c2-\mathrm i\sigma\):
\[
\bar q_c=4^{n}(-1)^{n}s^{n}\,(\tfrac c2-\mathrm i\sigma)^{m}\,\mathrm e^{2nt},
\qquad
\nu_c=\frac{\mu}{4^{n}(-1)^{n}s^{n}(\tfrac c2-\mathrm i\sigma)^{m}} .
\]
The number \(\nu_c\) is in general non-real when \(c\neq0\) and \(\sigma\neq0\), possibly
real at finitely many \(\sigma\); its modulus is invariant under \(\sigma\mapsto-\sigma\)
and its real part changes sign, so the surviving labels for \(\mu=+\mathrm i\) and
\(\mu=-\mathrm i\) remain complementary sets of positive measure in \((s,\sigma)\) when
\(m\ge1\). By the isometry, the squared fibre norm is
the recorded \(x=\mathrm e^{-2t}\) integral with \(\lambda\mapsto\lambda-\tfrac c2\)
and \(\nu\mapsto\operatorname{Re}\nu_c\),
\[
\int_0^\infty x^{\lambda-c/2-2}\,
e^{-(\operatorname{Re}\nu_c/n)\,x^{n}}\,\mathrm dx ,
\]
which converges if and only if \(\operatorname{Re}\nu_c>0\) and \(\lambda>1+c/2\), with
closed form
\[
w_c=\frac1n\Bigl(\frac{n}{\operatorname{Re}\nu_c}\Bigr)^{p_c/n}
\Gamma\bigl(p_c/n\bigr),
\qquad
p_c=\lambda-1-\tfrac c2 .
\]
The weight has a simple \(\Gamma\)-pole at the borderline \(\lambda=1+c/2\), where the
integral diverges logarithmically, and for \(p_c=n\), i.e. \(\lambda=n+1+c/2\), it
equals \(1/\operatorname{Re}\nu_c\) for every \(c\); at \(c=0\) the threshold and the
weight reduce to the recorded ones. For \(n\ge1\) and \(c\neq0\) the defect equation
has \(L^2(\mu_c)\) solutions exactly at \(\lambda>1+c/2\), for both parities of nonzero
\(m\), so at \(\lambda=n+1\) the defect spaces are infinite-dimensional for \(c<2n\) and
trivial for \(c\ge2n\); at \(c=0\) the statement reduces to the recorded dichotomy,
\((\infty,\infty)\) for odd \(m\) when \(\lambda>1\) and \((0,0)\) otherwise. At even
\(m\ge2\) the deformation changes that dichotomy: the defect spaces are trivial for every
\(\lambda\) at \(c=0\) and infinite-dimensional exactly at \(\lambda>1+c/2\) for
\(c\neq0\). At \(m=0\) the original family is skew-symmetric at \(\lambda=n+1+\tfrac c2\),
and \(\operatorname{Re}\nu_c\equiv0\), so its defect spaces are \((0,0)\) for every
\(\lambda\) and \(c\). The line \(\lambda=1+c/2\) and the half-collar finiteness line
\(c=0\) are independent: finite \(\tau\)-measure at \(c>0\) coexists with trivial defect
spaces at \(\lambda\le1+c/2\), and for \(c<0\) the criterion is unchanged in form. These
are exact operator identities and exact fibre integrability checks on this chart family
only, with \(c\neq0\) a comparison datum; they decide no gauge as matrix-derived, they
leave the choice of \(\kappa\) open, and they do not close Problem~A.
```

Stale passages elsewhere: none. No existing manuscript sentence asserts the r1-uncorrected
claims outside this paragraph; the record's own m=0 statements (L337, L347, L359) remain
correct and are consistent with the new clause (review-r1 M3: no PRIOR-CLAIM-ERROR).

Integrator splice contract (byte arithmetic, all reproduced this round):
PRE `825d838a19ac7c6379bf7686568174e2679ea7fc` / 1,010,337 B (re-hash before splice,
abort on drift); insert `99ea2c6431219a996ab11fe860c8a9a7a6993215` / 4,437 B CRLF
(= LF->CRLF(payload) + blank-line join; CRLF=75, bare LF/CR = 0;
INS_SIZE = SRC_SIZE + 74 lines + 2 = 4361+76); POST = PRE[:68009] + insert + PRE[68009:]
= `aa23b6e2ae7e7cbcd378a8f6d66f2cd9f709e602` / 1,014,774 B; anchor PRE line 467 -> POST
line 542; payload POST lines 467-541; closer 10 -> 11, exactly one CRLF-blank join at
the anchor. r1 pins `560b0f6f…`/4,090, `d2b95419…`/4,163, `e87a4ea2…`/1,014,500 are
SUPERSEDED by these.

## Verification scripts

All under `proposals/159-a-finite-measure-collar-weyl-classification/` (run with
`python -I`; scripts only print — `.out` files are redirect captures):

| artifact | sha1 | B | notes |
|---|---|---|---|
| payload_src_r2.tex | `3e23e6f8e35f5247e55e8eeb1be442afe48efcbd` | 4,361 | LF, ASCII, 74 lines |
| insert-r2.tex | `99ea2c6431219a996ab11fe860c8a9a7a6993215` | 4,437 | CRLF=75, bareLF=0 |
| appH-spliced-r2.tex | `aa23b6e2ae7e7cbcd378a8f6d66f2cd9f709e602` | 1,014,774 | CRLF |
| make_payload_r2.py | `0bcc0de992db4a82d91fe8415d66e57d8567bc95` | 15,805 | generator (3-stage pin bootstrap, all checks before first write) |
| verify_159_r2.py | `742af26850b27851b9acbd3c318e15485ba32a32` | 33,350 | 268 checks + 21 mutants |
| verify_159_r2.out | `ac489aeeaf7c14d70af59809d2a6cfdfc23a2d13` | 59 | 3 CRLF lines |
| build_verify_r2.py | `22561fb02a9002b97f0950d37c567ac6140d094c` | 12,406 | builds r2 verify from frozen r1 |
| fill_pins_r2.py | `dcf136bfd9b39ece24d566ad543b55a6267208f7` | 1,110 | single-occurrence pin fill |
| demo_wrongpin_r2.py | `6d48e9b5b1a51ebfc86fc262d53a5bae624507c8` | 2,544 | zero-write abort demo |
| cert_r2.out | `c0a400ebffc33ed6edcdb065b9a53f8add8d9332` | 654 | CERT PASS certificate record |
| gen_r2_idem.out | `3bb1d6e811b795bd64cef2bc1d08165e10556d7e` | 1,949 | idempotence rerun capture |
| live chapters/appH-microscopic-proofs.tex | `825d838a19ac7c6379bf7686568174e2679ea7fc` | 1,010,337 | PRE, unchanged all round |

Working notes (not pipeline artifacts): `src_r2.txt` (`3e23e6f8…`/4,361, byte-identical
to `payload_src_r2.tex`), `measure_r2.py` (`c2f95f54…`/1,586, right-margin/token
measurer), r1 files all byte-frozen per pass-repro hashes.

Reproduction pack (expected invariant outputs):

1. `python -I make_payload_r2.py` — idempotent, rerun byte-identical. Expected key
   lines: `PRE 825d838a19ac7c6379bf7686568174e2679ea7fc 1010337 B; ANCHOR unique at
   byte 68009 (PRE line 467); BARE 9; CLOSER 10`; `payload guards: CLEAN`; 24 kit
   `CTRL-FIRED …` lines ending `CTRL-FIRED token-count:\mu`; 13 own
   `CTRL-FIRED withdrawn-*`/`status-word:*`/`closer-count`/`escape-survival`;
   `SRC 3e23e6f8… 4361 B LF; inlines 81 max-body 48 B`;
   `INS 99ea2c64… 4437 B CRLF=75 bareLF=0`;
   `POST aa23b6e2… 1014774 B; closer 10 -> 11`; `own injected controls FIRED=13/13`;
   `VERIFY-159-R2-PAYLOAD ALL OK`. Wrong pre-pin aborts `ABORT: wrong-pre-pin` rc=1
   with zero writes (see 4).
2. `python -I verify_159_r2.py` — stdout byte-equal to `verify_159_r2.out`:
   `checks passed: 268/268`, `FIRED=21/21`, `VERIFY-159-R2 ALL OK`, rc 0.
3. `python -I build_verify_r2.py` — `BVR2 OK: 26 replacements, 5 guards, backslashes 1,
   size 33350`; regenerates `verify_159_r2.py` byte-identically (run in a folder copy;
   backslash parity = r1's single `g3_err` line-continuation, nothing added).
4. `python -I demo_wrongpin_r2.py` — six `CHK PASS`, folder digest
   `e4f4bc07a7c36f8583f1f98279931fa0f808132f` unchanged, `DEMO-WRONGPIN-R2 PASS`, rc 0
   (mutant rc 1, `ABORT: wrong-pre-pin`, zero artifact writes, temp deleted).
5. `python -I scripts/payload_kit.py selftest` — `SELFTEST PASS (23 positive controls
   fired; splice/replace/bib invariants hold)`.
6. Fresh certificate (out-of-repo, scratch dir deleted after):
   `python -I scripts/payload_kit.py cert <fresh-temp-dir>
   chapters/appH-microscopic-proofs.tex=proposals/159-a-finite-measure-collar-weyl-classification/appH-spliced-r2.tex`
   -> `CERT PASS`, `rc=[0, 0, 0, 0]`, undefined citations/references 0, multiply
   defined 0, `Overfull hbox: total 0, > 2.0pt 0, max 0.000pt`, `485 pages,
   3527731 bytes`, trailing-space control `FIRED`; captured in `cert_r2.out`
   (`c0a400eb…`/654). Right-margin directive satisfied (0 boxes > 2pt in the full
   build with the payload spliced).

Right-margin / token pins (regenerated, Finding 5): 74 lines, max line 90 B; inline
bodies **81**, max body **48 B** (`-\mathrm i\sigma\mapsto\tfrac c2-\mathrm i\sigma`)
<= 53; per-line `\(`-balance clean; displays **6/6**; backslash total **317**; token
counts (kit rule, token not followed by a letter): `\mu` 11, `\tau` 6, `\lambda` 21,
`\sigma` 9, `\nu` 9, `\psi` 4, `\Gamma` 2, `\kappa` 1, `\dagger` 4, `\infty` 3,
`\tfrac` 10, `\operatorname` 6, `\widetilde` 2, `\mathrm` 10, `\pm` 1, `\neq` 6;
closer exactly 1, final line.

## Decisions Taken

Routine choices (mine, per directive), all derivation-first: (a) kept the reviewer's
"both parities of nonzero \(m\)" phrasing (grammatical, inherits scope to the
\(\lambda=n+1\) clause); (b) placed the m=0 sentence inside the dichotomy paragraph
immediately after the even-\(m\ge2\) flip sentence (the m=0 datum belongs where parity
dichotomies are stated), and worded the positive-measure qualifier as sentence-final
"when \(m\ge1\)" (matches appH L359 precedent; equivalent to "whenever \(m\neq0\)");
(c) did not scope the generic-reality clause to \(m\ge1\) — at \(m=0\) there are zero
real-\(\sigma\) exceptions, "finitely many" holds vacuously; (d) built
verify_159_r2.py mechanically from frozen r1 (auditable inheritance of the 150 checks;
also avoids transport corruption of the rewritten comments); (e) excluded PAIRS0 from
B2b and the E1 LC grid because m=0 legitimately fails both (solvability; LC at
\(c<2n\)) — including it there would assert falsities, so dedicated B3m0/I-blocks state
the true m=0 facts instead; (f) added H4 and the six new mutants so every r2 scope
claim has a positive control (21/21); (g) kept `src_r2.txt`/`measure_r2.py` as working
notes with pinned hashes. Disclosure: one redirect briefly created a scratch capture at
the repo root; it was deleted in-session and final `git status --porcelain` equals the
session-start set (6 entries); no git write command was run; nothing outside the
proposal folder was modified.

## Milestone assessment

Routine revision round. No M-trigger: r1 was assessed `MILESTONE: none` and r2 adds
scope corrections and verification coverage, not a new critical-path step.

## Status-label recommendation

None. Critical-path list re-derived (A, B, C, D1, E, F, G-derived, N); Problem A stays
OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL; this A.map edge stays a
PROGRAMME-CONDITIONAL comparison datum. No label, priority or completion wording is
touched by the payload (guard-enforced) or proposed.

## Author decision needed

None.

## Remaining open step

Unchanged by r2: closing Problem A needs a matrix-derived defect/measurement input, not
this chart comparison datum. Within (H1)-(H3) the bounded negative stands; open avenues
still ranked: (b1) Problem N consumption of the \(\sigma\)-translation structure
(upstream-gating per the review-158 ranking), (a1) transverse confining deformations,
(a3) other backgrounds. New r2-specific open note: the m=0 branch contributes **no
defect data at any \((\lambda,c)\)** — a within-core route needing skew labels at even
\(m\) must work at \(m\ge2, c\neq0\) (where the deformed dichotomy flip is the only new
structure).

## Special instructions for the gatekeeper

- Verify `review-r1.md` Findings 1-5 are each addressed by exactly the 5-region payload
  diff above and by the recorded r2 changes; verify L22/L27-28 remain unscoped (scoping
  them would be a new falsity).
- r1 files must be byte-frozen (pass-repro-r1 final table); r2 replaces only the
  payload-dependent pins in this file.
- Note the payload line numbers shifted (74 vs 71): old L38-41 -> new L38-42; old
  L59-62 -> new L60-63; old L63-66 -> new L64-67 region (use the textual diff, not
  r1 line numbers).
- "possibly real at finitely many \(\sigma\)" needs no m=0 qualifier (zero exceptions at
  \(m=0\), vacuously true); only the positive-measure clause carries "when \(m\ge1\)".
- Re-run the reproduction pack (items 1-5 cheaply; item 6 cert if any byte changes are
  proposed — my cert is current for `aa23b6e2…`). Do not assert closure of anything;
  the payload asserts comparison-datum scope only. The scratch cert dir
  (`gk159c2.kUnEcF`) was auto-removed by the kit; re-run from a fresh temp dir.
