# Proposal 153-a-odd-q-deficiency, round 2

Round-2 revision of the package `NEEDS EVIDENCE`-reviewed at round 1. The central mathematics is unchanged;
this round executes exactly the corrections ordered in `review-r1.md`: the finding-1 fibre-norm sentence is
replaced BY THE GATEKEEPER'S OWN `## Corrected snippet` bytes (proved by a byte-level diff against the review
file itself), the stage-1 verification script is extended to integrate the actual `x^n`-exponent norm with the
`n=2, nu=2, lambda=3` counterexample asserted, and the two minor proposal-text errors (finding 2: 24 not 23
`CTRL-FIRED` lines; finding 3: label pointer `app:status-A` does not exist) are fixed here. No new physics,
no new assumptions, no scope change, no status change.

## Result

Exact operator classification of the odd-dressed family `G_{n,j,lambda} = (epsilon+lambda)(d_0^2-d_1^2)^n (r d_r)^{2j+1}`
(`m = 2j+1`) on the integrated rank-4 `A_{4,12}` background, density `rho = l^{-2} r^{-2}`, core `C_c^infty(Omega)`
(the same background, chart and density as the integrated item-152 paragraph):

- STAGE 0 (unchanged from r1, re-verified by the gatekeeper): formal transpose
  `G^t = (-1)^m D^m B^n (lambda-2-E)`; the skew defect for odd `m` is `2 B^n D^m (E+1-n)`, independent of
  `lambda` and nonzero, so NO odd dressing is `rho`-skew-symmetric for any `lambda`; at `lambda = n+1` the odd
  member is symmetric; even `m` is skew exactly at `lambda = n+1` and never symmetric.
- STAGE 1 (unchanged conclusions; corrected displayed norm formula): deficiency indices `(inf,inf)` for odd `m`
  with `n>=1` and `lambda>1`; `(0,0)` for odd `m` with `lambda<=1` or `n=0`, and for even `m` at every `lambda`.
  The r2 payload states the squared fibre norm correctly for all `n>=1` as
  `int_0^inf x^{lambda-2} e^{-(nu/n) x^n} dx` with closed form `n^{-1} (n/nu)^{(lambda-1)/n} Gamma((lambda-1)/n)`
  (r1 had printed the `n=1`-only integral `e^{-cx}` / `Gamma(lambda-1)(n/nu)^{lambda-1}`; the convergence
  criterion `nu>0, lambda>1`, the endpoint sentence, and the whole deficiency table are UNAFFECTED — the
  gatekeeper re-derived them for general `n>=1` at r1, and r2 re-verifies them numerically for `n>=2` here).
- The `(inf,inf)` extension data at `lambda=n+1` are `L^2`-arbitrary functions `G(y,sigma)` on frequency-space
  fibres (the `t = +/- infinity` ends), oscillatory in `tau`, with no trace at `r=0` (which is `tau=-infinity`
  at infinite measure distance on this background): the extension parameter is additional input, not selection
  data, and no selection at `r=0` arises in this class either.

The r1-to-r2 payload delta is EXACTLY the authorized sentence swap: `diff_payload_r1_r2.py` extracts the OLD
and NEW sentence bytes from `review-r1.md` itself and proves the positional swap
`src2 == src1[:1975] + NEW + src1[1975+245:]` with exactly one changed line and every other byte identical
(OLD 245 B, NEW 266 B, payload source +21 B). Nothing else in the package's claims changes. Problem A remains
`OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL`; nothing is closed; Problem B is not released.

## Target and status

- Problem: **A** (matrix-to-modular map), frontier edge `A.map.rank4-odd-q-deficiency` in `reports/graph/frontier.yaml` (L366-381, per `review-r1.md`).
- Exact current status (verbatim, `chapters/appH-microscopic-proofs.tex` L16, re-read from working-tree bytes
  this round): "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label." and (L17)
  "Completion: PROGRAMME CONDITIONAL. The general matrix-to-modular map remains unproved."
- Original target of Problem A: the general matrix-to-modular map. This package contributes a bounded exact
  computation inside the Problem A ledger section (the odd-dressing dichotomy and its deficiency table); it
  does not claim the general map and closes nothing.
- Dependencies: none retained — the payload derives everything it states from the integrated item-152
  background/data (`ass:dictionary` is NOT assumed; the gauge choice is the item-152 chart, stated in the text).
- Classification of the payload content: DERIVED (exact operator identities) on the stated background, density
  and core; Problem A's entry itself remains PROGRAMME CONDITIONAL, unchanged.
- Chapter 17 criterion at the current full-GR / matrix-derived scope requires A, B, C, D1, E, F, G-derived and
  N (`chapters/ch17-agenda.tex`; Problem A entry L378-392, completion criterion L665-710, both read at r1 and
  re-confirmed by the gatekeeper in `review-r1.md`). This package changes no entry on that list.

## Source reading

digest + targeted reads; NOT a full scan (round 2 is a bounded revision; no definition, assumption or scope
statement is touched). Read in full this round: `proposals/153-a-odd-q-deficiency/review-r1.md` (authority);
`payload_src_r1.tex`, `check_153_stage1_deficiency_r1.py`, `make_payload_r1.py` (as bases for the r2 files);
`chapters/appH-microscopic-proofs.tex` L2/L13 (labels `app:status`, `sec:status-A`), L16-17 (Problem A status),
L334-341 (item-152 closer + anchor boundary), the anchor byte string (grep: `An error-controlled identification`
occurs once; `Odd powers of` occurs zero times in the live tree). Grepped this round: `app:status-A` absent
from the tree (finding 3 confirmed); no occurrence of the r1 wrong closed form anywhere in `chapters/` or
`bib/` (no stale passages to fix). Earlier-round reads (r1, confirmed by the gatekeeper's own source-reading
pass): the Problem A entry and anchor region of appH in full, the ch17 passages above, both r1 check scripts,
the r1 payload, `MILESTONE.md`, `frontier.yaml`. No unreadable files. Live `appH` hash re-taken this round:
`4784a654933237b123c49a1b3b25c42e6f875fe2` / 991,682 B = the r1 pin (no tree drift; no re-pinning needed).

## Revisions: review-r1 findings -> closures

1. **Finding 1 (major, payload formula error).** Closed exactly as directed. (a) The sentence is replaced by
   the byte sequence of `review-r1.md` `## Corrected snippet` (line 35 there) — the diff script extracts that
   snippet from the review file itself, so the replacement is against the gatekeeper's own bytes, not a
   transcription; every other payload byte is identical to `payload_src_r1.tex` (proved: positional swap at
   `i0 = 1975`, 22 lines, one changed line). (b) `check_153_stage1_deficiency_r2.py` `tnorm` now integrates the
   ACTUAL `x^n`-exponent integrand `x^{lambda-2} exp(-(nu/n) x^n)` for general `n>=1` (the r1 routine integrated
   the linear-exponent `e^{-cx}` integrand, which is why the r1 pack missed the error). New assertions: numeric
   closed-form identity at `(n,nu,lambda) = (2,1,2), (2,2,3), (3,1/2,5)` to 1e-25; the gatekeeper's
   counterexample asserted three ways (raw quadrature, new closed form, classifier path all = 1/2); the old
   formula evaluated and REJECTED at that point (`FIRED control OLD-FORMULA-REJECTED: ... true norm 0.5, ...
   r1 formula 1.0 (off by 1/2)`); `n>=2` deficiency-table rows through the `x^n` path (`n=2 m=1 lambda=3` and
   `n=3 m=5 lambda=2` give `(inf,inf)`; `n=2 m=1 lambda=1` and `lambda=1/2` give `(0,0)`); divergence witnesses
   for `n>=2` inside the new path (`nu<0`, `lambda=1`, `nu=0` all `DIV`); the `n=1` reduction values from the
   review (`1/3` at `(lambda,c)=(2,3)`; `96` at `lambda=5, nu=1/2`) asserted. Controls with teeth:
   linear-exponent integrand `1.0 != 0.5`; wrong Gamma argument and wrong `(n/nu)`-exponent closed forms both
   rejected; every new control increments `FIRED` (r2 total `FIRED=29`, was 22 at r1).
   Implementation note (teeth fix): the Gamma-argument control was moved from `(n,nu,lambda)=(2,2,3)` to
   `(2,1,4)`, because at `(2,2,3)` the factor `(n/nu)^{(lambda-1)/n}` is `1` and `Gamma(1) = Gamma(2) = 1`, so
   that perturbation is invisible there; at `(2,1,4)` the values separate by `1.57` (`2.8284` vs `1.2533`).
2. **Finding 2 (minor, 23 vs 24).** Fixed: this round's `make_payload_r2.py` output contains 24 kit
   `CTRL-FIRED` lines (counted by `grep -c`), plus 9 package-specific control lines listed below.
3. **Finding 3 (minor, `app:status-A`).** Fixed: the status pointer in this proposal and in the package record
   is `\label{sec:status-A}` (`appH` L13) / `\label{app:status}` (L2); `app:status-A` is not referenced
   anywhere in this package. (The payload itself carries no `\ref`/`\label`/`\cite`, verified again below.)
4. **Finding 4 (informational).** No action required. Supplementary: the stage-0 script was re-run today; its
   output equals the saved `check_153_stage0_symmetry_r1.out` byte-for-byte after CRLF normalization
   (the re-run redirect was written CRLF; content-equal flag `True`), reproducing
   `FIRED=20 ; ALL STAGE-0 CHECKS PASS`.

## Research and reasoning

**The corrected fibre norm (r2 core).** For `n>=1` the defect solution is
`psi_hat = exp((-lambda + i sigma) t - (nu/2n) e^{-2nt}) G(y,sigma)` with `nu = Re nu` after the odd-`m` reality
lemma (unchanged from r1). The squared fibre norm carries the weight `2 e^{2t} dt`: substituting
`x = e^{-2t}`, `dt = -dx/(2x)`, and `|exp(-(nu/2n) e^{-2nt})|^2 = exp(-(nu/n) x^n)` gives exactly

```
int_0^inf x^{lambda-2} e^{-(nu/n) x^n} dx,        (nu = Re nu, n >= 1)
```

With `u = (nu/n) x^n`: `x^{lambda-2} dx = (1/n) (n/nu)^{(lambda-1)/n} u^{(lambda-1)/n - 1} du`, so the integral
is `n^{-1} (n/nu)^{(lambda-1)/n} Gamma((lambda-1)/n)`, finite iff `lambda - 2 > -1` at `x -> 0` (the exponential
tends to 1 there, so the condition is `lambda > 1`) and `nu > 0` at `x -> infinity` (where `x^n` grows). These
conditions are independent of `n >= 1`, which is why the convergence criterion, the "a fibre dies at ..."
clause, and the deficiency table carry over verbatim — matching the gatekeeper's impact assessment "none".
At `n = 1` the closed form reduces to `Gamma(lambda-1) nu^{1-lambda}`:
the r1 printed expression was right only there; at `n = 2, nu = 2, lambda = 3` the true norm is
`(1/2)(2/2)^1 Gamma(1) = 1/2`, not `Gamma(2)(2/2)^2 = 1` (verified numerically to 1e-25 by three independent
paths in the r2 script). The substitution and closed form were checked numerically (mpmath, 30 dps) at
`(n,nu,lambda) = (2,1,2)` (value `sqrt(pi/2)`-family), `(2,2,3)` (`1/2`), `(3,1/2,5)` and `(2,1,4)`; the
`n = 1` spot values `1/3` and `96` reproduce the review's numbers.

**Unchanged from r1 (re-derived by the gatekeeper at round 1; scripts byte-retained and re-passing):** chart
transposes and defect polynomials (stage 0); fibre bridge and adjoint; defect ODE and `nu` reality by parity;
the complementary positive-measure surviving sets for `mu = +/- i` (witness rows `s*sigma > 0` / `< 0`);
`sigma = 0` fibre null for `m>=1`; `n = 0` constant drift never `L^2`; even-`m` modulus-one mechanism giving
`(0,0)` at every `lambda` (reproducing item-152); the `(inf,inf)` fibre-data characterization and the no-trace
statement (`r=0` is `tau=-infinity` at infinite measure distance on this background — background-specific,
per the review's caveat 3, and not extended beyond it).

**Literature.** None used or cited: the payload carries no `\cite` (verified by the kit cite guards and a
byte grep), the mathematics is self-contained classical operator theory on an explicit background, and
`review-r1.md` required no external input. No references are proposed for `bib/namcg.bib`.

**Comparison with the original target.** Problem A's original target (general matrix-to-modular map) remains
untouched and OPEN; the package remains a bounded exact computation inside its ledger section, exactly as
reviewed at r1 ("they do not close Problem~A." is the payload closer, unchanged).

## Claim classification

- Transpose formula, defect polynomials, fibre bridge, adjoint identity, defect ODE solution, `nu` parity
  lemma: **established identities** (sympy-verified; gatekeeper re-derived at r1).
- Deficiency table incl. the `n>=2` rows: **derivation, conditional on the stated background, density and
  core** (convergence criterion re-tested numerically for `n>=2` this round).
- Corrected fibre-norm integral and `Gamma` closed form: **established identity** (substitution computed by
  hand above; numerically verified at four parameter points plus the `n=1` reductions).
- `L^2`-fibre character of the extension data; no unitary gauge from odd dressings; no trace at `r=0`:
  **derived on this class/background only** (extension parameters: additional input, NOT selection data;
  no-trace does not extend to finite-distance backgrounds).
- "No selection at `r=0` arises in this class either": **conditional** on the monomial-dressing class on this
  background (review-scope wording preserved).
- Problem A status: **unchanged OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL** (input from the ledger).

## Proposed changes

Single file: `chapters/appH-microscopic-proofs.tex`.

Passage anchor: the payload paragraph is inserted immediately BEFORE the unique anchor

```
\paragraph{Missing step.}
An error-controlled identification
```

(verified unique this round: `An error-controlled identification` occurs once; PRE line 339; the preceding
text is the integrated item-152 paragraph ending "...they do not close Problem~A." at PRE line 337, kept
verbatim; boundary blank line PRE 338 kept). Nothing is kept-by-replacement — no existing sentence is
modified or removed; the insertion adds one `\paragraph{}` block between the item-152 paragraph and the
"Missing step." paragraph (POST lines 339-360, anchor moves to POST line 361).

Payload = `proposals/153-a-odd-q-deficiency/payload_src_r2.tex`
(sha1 `4f3de999816d716b823f86320dcfb8558dbd5436`, 3,746 B, LF; canonical CRLF integration payload
`insert-r2.tex`, sha1 `2c574fac08bc4495135082a44b239a3d0c7472a3`, 3,768 B, 22 CRLF). The ONLY difference from
the r1 payload is the finding-1 sentence, now reading (exactly the review's corrected snippet):

"With \(x=\mathrm e^{-2t}\) the squared fibre norm becomes \(\int_0^\infty x^{\lambda-2}e^{-(\nu/n)\,x^n}\,\mathrm dx\), which converges if and only if \(\nu>0\) and \(\lambda>1\), with closed form \(n^{-1}(n/\nu)^{(\lambda-1)/n}\,\Gamma\!\bigl((\lambda-1)/n\bigr)\):"

followed verbatim by "a fibre dies at \(t\to-\infty\) when \(\nu\le0\) ... and no condition arises at
\(\tau=-\infty\)". Payload source (the exact text to insert, byte-identical to `payload_src_r2.tex`):

```latex
\paragraph{Odd powers of \(r\partial_r\).} Keep the same background, the chart \(x\), the set \(\Omega\), the density \(\rho=\ell^{-2}r^{-2}\) and the core \(C_c^\infty(\Omega)\), and extend the family by \(G_{n,j,\lambda}=(\varepsilon+\lambda)(\partial_0^2-\partial_1^2)^n(r\partial_r)^{2j+1}\), where \(m=2j+1\) and \(n,j\ge0\). In the chart, with \(B=4\partial_u\partial_v\), \(D=\partial_\tau\) and \(E=u\partial_u+v\partial_v+\partial_\tau\), the formal transpose with respect to the constant measure \(\rho\,\mathrm d^4x\) is \(G_{n,j,\lambda}^{t}=(-1)^mD^mB^n(\lambda-2-E)\), and on the core
\[
G_{n,j,\lambda}^{t}+G_{n,j,\lambda}=
\begin{cases}
2\,(\lambda-n-1)\,B^nD^m, & m\ \text{even},\\
2\,B^nD^m\bigl(E+1-n\bigr), & m\ \text{odd},
\end{cases}
\]
while for odd \(m\) one also has \(G_{n,j,\lambda}^{t}-G_{n,j,\lambda}=2\,(n+1-\lambda)B^nD^m\). For even \(m\) the first row again forces \(\lambda=n+1\) for skew-symmetry. For odd \(m\) the skew defect is independent of \(\lambda\) and nonzero: no odd dressing is \(\rho\)-skew-symmetric for any \(\lambda\), and at \(\lambda=n+1\) the dressing is symmetric. Fibrewise, in the variables \(t=\tfrac12\ln|\xi\eta|\), \(y=\tfrac12\ln|\xi/\eta|\) and \(s=\operatorname{sgn}(\xi\eta)\) again, the defect equation \(G_{n,j,\lambda}^*\psi=\mu\psi\) with \(\mu=\pm\mathrm i\) reads
\[
\bar q\,\bigl(\partial_t+\lambda-\mathrm i\sigma\bigr)\widehat\psi=\mu\,\widehat\psi,
\qquad
\bar q=4^n(-1)^n s^n(-\mathrm i\sigma)^m\mathrm e^{2nt}.
\]
For \(n\ge1\) its distributional solutions are the functions
\[
\widehat\psi=\exp\Bigl((-\lambda+\mathrm i\sigma)t-\tfrac{\nu}{2n}\,\mathrm e^{-2nt}\Bigr)G(y,\sigma),
\qquad
\nu=\frac{\mu}{4^n(-1)^n s^n(-\mathrm i\sigma)^m},
\]
with arbitrary \(G\); the number \(\nu\) is real for odd \(m\) and purely imaginary for even \(m\). The fibre \(\sigma=0\) forces \(\widehat\psi=0\) when \(m\ge1\), and the case \(n=0\) has a constant drift whose solutions never lie in \(L^2(\mathbb R)\). With \(x=\mathrm e^{-2t}\) the squared fibre norm becomes \(\int_0^\infty x^{\lambda-2}e^{-(\nu/n)\,x^n}\,\mathrm dx\), which converges if and only if \(\nu>0\) and \(\lambda>1\), with closed form \(n^{-1}(n/\nu)^{(\lambda-1)/n}\,\Gamma\!\bigl((\lambda-1)/n\bigr)\): a fibre dies at \(t\to-\infty\) when \(\nu\le0\) and at \(t\to+\infty\) when \(\lambda\le1\), and no condition arises at \(\tau=-\infty\). Since \(\nu\) changes sign with \(\mu\), the fibres surviving for \(\mu=+\mathrm i\) and \(\mu=-\mathrm i\) are complementary sets of positive measure in \((s,\sigma)\), and \(G(y,\sigma)\) is arbitrary square-integrable data. The deficiency indices of \(G_{n,j,\lambda}\) are therefore \((\infty,\infty)\) for odd \(m\) when \(n\ge1\) and \(\lambda>1\), and \((0,0)\) for odd \(m\) when \(\lambda\le1\) or \(n=0\), and for even \(m\) at every \(\lambda\): at \(\lambda=n+1\) the even family is essentially skew-adjoint as before, while the odd member \(G_{n,j,n+1}\) with \(n\ge1\) is a densely defined symmetric operator of deficiency \((\infty,\infty)\), whose self-adjoint extensions form a von Neumann unitary family. The modulus-one mechanism thus provably fails for odd dressings and a boundary-type parameter space genuinely appears, but it consists of \(L^2\)-data on the fibres \((s,\sigma,y)\), oscillatory in \(\tau\) and carrying no trace at \(r=0\): the extension parameter is additional input rather than selection data, no selection at \(r=0\) arises in this class either, and the odd dressing generates no unitary gauge at all. These are exact operator identities and exact symbolic checks on this background and this density only; they decide no gauge as matrix-derived, they leave the choice of \(\kappa\) open, and they do not close Problem~A.
```

Stale passages elsewhere: NONE. Greps this round: `Odd powers of` absent from the live tree (r1 was never
integrated); the r1 wrong closed form `n/\nu)^{\lambda-1}` occurs nowhere in `chapters/` or `bib/`. No other
file changes. No new `\label`, `\ref`, `\cite`, `\eqref` in the payload (kit `label:`/`cite:`/`new-label`
controls fired; byte grep clean). No bib entries are proposed. Stale-artifact note: the r1 spliced file
`appH-spliced-r1.tex` is superseded by `appH-spliced-r2.tex` for any future integration.

Byte accounting (from `make_payload_r2.out`, live re-hash this round):

```
PRE   sha1 4784a654933237b123c49a1b3b25c42e6f875fe2  991682 B   (live appH, no drift)
INS   sha1 2c574fac08bc4495135082a44b239a3d0c7472a3  3768 B  CRLF=22
POST  sha1 37d26e1cc9ed9d98843416183675c86d4b362874  995450 B   (= PRE + INS, asserted)
anchor PRE line 339, POST line 361 ; payload POST lines 339-360
```

Deviation, disclosed: the dispatch expected "INS = src + 22 + 2 as r1"; the measured naive-LF-to-CRLF delta is
+0 (canonical `to_crlf_payload` = 3,768 = 3,746 + 22), because the source already ends with the blank line the
join needs; the r1 numbers show the same identity (INS 3,747 = src 3,725 + 22 per the review), so r1 behaved
identically and no bytes were added to force a different total. The load-bearing invariant is POST = PRE + INS,
which holds exactly.

Right-margin compliance: longest `\( ... \)` inline body in the payload is 86 B (< 90 guard); the spliced
certificate shows 0 Overfull hbox above 2 pt (max 0.000 pt).

## Verification scripts

All in `proposals/153-a-odd-q-deficiency/`; outputs saved alongside. r2 package (run from the repo root):

| script | sha1 | output | sha1(out) | result |
|---|---|---|---|---|
| `check_153_stage1_deficiency_r2.py` | `a5a3367621c158e3aec204a8ca11326b6704aa8d` | `check_153_stage1_deficiency_r2.out` | `2b3980d1f2f4504ba643b813053649ffc7fd2f79` | `FIRED=29 ; ALL STAGE-1 CHECKS PASS`, EXIT 0 |
| `diff_payload_r1_r2.py` | `36980a2bdad587c1ca35417ed595d4fd9f90eddb` | `diff_payload_r1_r2.out` | `9114e428d5dddd9012e5c1d35e315cb8ef5ec824` | 13 PASS, `FIRED=2 ; ALL DIFF CHECKS PASS`, EXIT 0 |
| `make_payload_r2.py` | `b2b4d80e5cd605e1996b93ff0ec23c10aeae3796` | `make_payload_r2.out` | `c068fe180282b806cdaa91c73879c62c4eb5a024` | guards CLEAN, 24 kit `CTRL-FIRED` + 9 package controls (33 total), EXIT 0 |
| `cert_r2.out` (kit `cert` on `appH-spliced-r2.tex`) | — | `cert_r2.out` | `89a12cfe646f9d8316c440bd2eea65a212e9055a` | `CERT PASS`, rc=[0,0,0,0], 0 undefined, 0 multiply-defined, 0 Overfull >=2pt (max 0.000pt), 481 pages |
| `selftest_r2.out` (`payload_kit.py selftest`) | — | `selftest_r2.out` | `e7e96e3f14189d0110b4a79f7d1b717de309d0c3` | `SELFTEST PASS (23 positive controls fired...)`, EXIT 0 |

Artifacts: `payload_src_r2.tex` `4f3de999816d716b823f86320dcfb8558dbd5436` / 3,746 B; `insert-r2.tex`
`2c574fac08bc4495135082a44b239a3d0c7472a3` / 3,768 B; `appH-spliced-r2.tex`
`37d26e1cc9ed9d98843416183675c86d4b362874` / 995,450 B.

Controls inventory (every control has an injected positive control that must fire, per the standing rule):
kit `check_payload` fires 24 controls (bom, bare-lf, bare-cr, control-byte, double-blank, trailing-ws, label,
display-balance, inline-balance, brace-balance, long-inline, non-ascii, start, closer, closer-count,
closure-claim, process-language, cite, new-label, escape-tail, inline-split, double-backslash-cmd, orphan-name,
token-count). Package-specific (9, all fired in `make_payload_r2.out`): escape-survival `nu` mangling;
escape-survival of the NEW command `Gamma` mangling (covers the added `\Gamma`; the raw-count pass adds
`\bigl` x3, `\bigr` x3 and the non-letter command `\!` x1 — the kit letter-regex cannot see `\!`, so counts are
compared src-vs-payload for all four byte tokens and each is drop-one-tested); closer-guard reword control
(closer sentence reworded -> rejected) and closer-deletion control; join control (payload without `CRLFCRLF`
rejected by `splice_before`). The r2 diff proof carries its own 2 fired controls (reword of `boundary-type`;
extra reword outside the authorized sentence). The stage-1 r2 script reports `FIRED=29` (r1's 22 + 7 new:
OLD-FORMULA-REJECTED at `(2,2,3)`, linear-exponent integrand rejection, wrong Gamma argument, wrong `(n/nu)`
exponent, and the three `n=2` divergence witnesses `nu<0` / `lambda=1` / `nu=0`).

Retained r1 files (superseded, NOT overwritten — byte-pinned for auditability):
`check_153_stage0_symmetry_r1.py` (+ `.out`, pinned `766c72fc0d33b41b03189989c126634e7c03a13c`; re-run today,
content-identical, `FIRED=20`), `check_153_stage1_deficiency_r1.py` (+ `.out`) — superseded by the r2 version
for any `n>=2` fibre-norm claim (its `tnorm` integrates the `n=1` linear-exponent integrand),
`make_payload_r1.py`, `payload_src_r1.tex` (`3d0f304c248831a2b90e82f0513f50b27e81e22a` / 3,725 B, re-pinned by
the diff script), `insert-r1.tex`, `appH-spliced-r1.tex` (superseded by the r2 spliced file), `proposal-r1.md`.

Reproduction pack (exact commands from the repo root, expected invariants):

```
python -I proposals/153-a-odd-q-deficiency/check_153_stage1_deficiency_r2.py
  -> last lines: "FIRED control n=1: even-m c=0 ... item-152 mechanism reproduced inside this machinery"
                 "FIRED=29 ; ALL STAGE-1 CHECKS PASS"
  -> must contain: "OLD-FORMULA-REJECTED: n=2 nu=2 lam=3 true norm 0.5, new closed form 0.5, r1 formula 1.0"
                   "FIRED control n=2: nu=0 (no damping, modulus-one analogue) diverges ..."
python -I proposals/153-a-odd-q-deficiency/diff_payload_r1_r2.py
  -> "PASS positional swap ... i0=1975" ; "FIRED=2 ; ALL DIFF CHECKS PASS" ; exit code 0
python -I proposals/153-a-odd-q-deficiency/make_payload_r2.py
  -> "payload guards: CLEAN" ; 33 lines matching CTRL-FIRED (24 from the kit)
  -> "POST  sha1 37d26e1cc9ed9d98843416183675c86d4b362874  995450 B"  (= PRE + INS)
python -I scripts/payload_kit.py cert <SCRATCH-OUTSIDE-REPO> chapters/appH-microscopic-proofs.tex=proposals/153-a-odd-q-deficiency/appH-spliced-r2.tex
  -> "CERT PASS" ; "rc=[0, 0, 0, 0]" ; "undefined ...: 0, ... multiply defined: 0" ;
     "Overfull hbox: total 0, > 2.0pt 0, max 0.000pt" ; "Output written: 481 pages"
python -I scripts/payload_kit.py selftest
  -> "SELFTEST PASS (23 positive controls fired; splice/replace/bib invariants hold)"
```

Compile certificate this round (`cert_r2.out`): 481 pages — equal to the r1 spliced certificate; the r1
unspliced control was 479, so the +2-page flow is payload flow, consistent with the gatekeeper's r1 finding;
0 Overfull hbox above 2 pt (max 0.000 pt); 0 undefined references/citations; 0 multiply-defined; git
`diff --check` clean with its injection control fired.

## Decisions Taken

1. New r2 filenames; r1 files retained untouched (byte-pinned supersession). Rejected: editing r1 files in
   place — destroys the gatekeeper-pinned round-1 artifacts.
2. Gamma-argument perturbation control moved to `(n,nu,lambda) = (2,1,4)` because it is provably toothless at
   `(2,2,3)` (`(n/nu)^{(lambda-1)/n} = 1` and `Gamma(1) = Gamma(2) = 1`). Rejected: dropping the control.
3. Kept the r1 convention (source ends with one blank line; canonical payload = naive conversion + 22 B);
   the measured +0 deviation from the dispatch's "+2" expectation is reported honestly and the POST = PRE + INS
   invariant carries the proof. Rejected: adding bytes to the payload to force a different total — it would
   break the byte-identity of every other byte with the review-authorized r1 bytes.
4. The r2 stage-1 script extends the r1 file verbatim in sections A-C (gatekeeper-verified) and changes only
   the header, the `tnorm` integrand (+ `nn` parameter, threaded through `defect_scan`), the table rows, and
   section D controls — minimizing the re-verification surface for round 3.
5. Authorized sentence bytes are extracted from `review-r1.md` at runtime (marker-parsed, quote-delimited,
   asserted) instead of being retyped, so the swap proof is against the gatekeeper's own text and immune to
   transcription/transport errors. Rejected: hardcoding the snippet (circular + mangling risk).
6. Token-count pins (`\kappa` 1, `\mu` 7, `\nu` 8, `\lambda` 27, `\sigma` 9) and all closer/start/inline guard
   settings kept identical to r1: they pass unchanged on the r2 payload, which independently confirms the swap
   introduces no new Greek token bytes.

## Milestone assessment

Routine. No milestone trigger fires: no critical-path problem is closed or re-labeled, no missing step of the
Chapter 17 criterion is completed; this is the evidence-completion round for an already-reviewed package
(gatekeeper r1: "milestone triggers not met"). Candidate status only if the gatekeeper ACCEPTs the corrected
payload in round 3 — even then only as integration of a bounded exact computation, not a milestone.

## Status-label recommendation

None. Derived from the current sources: the Chapter 17 full-GR criterion covers A, B, C, D1, E, F, G-derived,
N; the problem-ledger appendix marks A `Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label.
Completion: PROGRAMME CONDITIONAL` (appH L16-17, re-read this round), and the r1 review confirms B remains
 unreleased pending its own edge. All affected labels are unchanged by this package; this proposal edits no
status, priority or completion label, and proposes no label edit.

## Author decision needed

None. (No scope change, no core change, no label change; spacetime stays emergent throughout — the package is
an operator computation on the already-integrated chart.)

## Remaining open step

For this package to be integrated, per `review-r1.md` "Awaiting before any ACCEPT": (a) the protocol 3(a)
full scan (29 files + the appH remainder in full — a gatekeeper obligation this bounded revision does not and
cannot discharge; the r1 keyword sweep stands but is not a scan), and (b) an ACCEPT on the r2 bytes
(corrected payload, regenerated scripts, pins above, certificate). For Problem A itself: its original target
(the general matrix-to-modular map) remains unproved and OPEN; within this edge the named next step is
whether any von Neumann extension of the symmetric odd member `G_{n,j,n+1}` (`lambda = n+1`, `n>=1`,
deficiency `(inf,inf)`) is selected or excluded by matrix-model structure — the review-152-r1 avenue-2
blind-proof criterion is the natural test (review's ranked avenue 1) — and the no-trace conclusion must not be
read beyond infinite-distance backgrounds (review caveat 3).

## Special instructions for the gatekeeper

- This is a bounded revision: verify (i) the payload text is your `## Corrected snippet` byte-for-byte and
  nothing else changed (`diff_payload_r1_r2.py` extracts the snippet from `review-r1.md` itself — re-run it,
  or re-extract independently), (ii) the three r2 scripts and the certificate reproduce from the reproduction
  pack, (iii) findings 2/3 closures (24 kit `CTRL-FIRED` lines; label pointers `sec:status-A` / `app:status`
  only), (iv) the r2 math additions (x^n integrand, `n=2` counterexample 1/2 vs old 1, `n>=2` table rows,
  `n=2` divergence witnesses) re-derived by you — the r1-verified mathematics (transposes, defects, ODE, table,
  extension-data characterization) is byte-unchanged and was re-derived by you at r1.
- Full scan remains outstanding by design (dispatch item: the r1 verdict names it the missing step; nothing in
  this round changes a definition, assumption, scope statement or status passage, so protocol 3(c) is not
  triggered by the payload; 3(a) is yours to complete at ACCEPT).
- Must NOT be asserted on this package: closure of Problem A or any critical-path item; release of Problem B;
  that the `(inf,inf)` extension parameters are selection data; that the no-trace conclusion extends to
  finite-distance backgrounds; that `ass:dictionary` is assumed; any gauge selected as matrix-derived. The
  payload's tier language ("exact operator identities ... on this background and this density only; ... they
  do not close Problem~A.") is unchanged from r1.
- Page-flow note: certificate 481 pages equals the r1 spliced certificate; the 479-page figure is the
  unspliced control (r1). Report both; do not read 481 as drift.
- EOL subtlety on the stage-0 re-run: today's redirect file is CRLF; content is byte-identical to the saved
  LF `check_153_stage0_symmetry_r1.out` after CRLF normalization (raw hashes differ for that reason only).
- No files outside `proposals/153-a-odd-q-deficiency/` were created or modified by this round; no git write
  commands were run; the live tree's appH hash is the r1 pin, unmodified.
