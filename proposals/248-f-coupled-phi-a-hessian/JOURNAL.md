# JOURNAL — item 248, `proposals/248-f-coupled-phi-a-hessian/`

Round 1. Date 2026-12-21. Researcher agent, autonomous mode.

## 1. File pins (sha1 / bytes, taken before any write)

| file | sha1 | bytes | CRLF lines |
|---|---|---|---|
| `chapters/appH-microscopic-proofs.tex` | `0658413f502579940f39d536d4abae9e960cf059` | 1,400,059 | 7,296 |
| `chapters/ch17-agenda.tex` | read via digest + targeted reads (not pinned; no anchor taken from it) | — | — |

`chapters/appH-microscopic-proofs.tex` matched the item-247 POST hash exactly, so no other chain had
integrated into it between item 247 and this task. The working tree is dirty
(`M chapters/appH-microscopic-proofs.tex`, `M reports/graph/frontier.yaml`, `M reports/ledger.md`)
and `make_digest --check` was therefore **not** relied on; every anchor was re-pinned by sha1 in
`make_payload248r1.py` (`PRE_SHA1`, `PRE_LEN`) before use.

Reading was done with `io.open(p, encoding='utf-8', newline='')` throughout, never in universal-newline
mode, so `split('\r\n')` sees real lines.

## 2. Chronology

1. Read `scratch/digest.md` (full mode), the Problem-ledger appendix entries for A, B, C, D, F, N,
   `ch17-agenda.tex` `sec:ch17-order` (L647–676), `reports/ledger.md` blocks ## 243–## 247,
   `proposals/247-b-stationarity-first-number/JOURNAL.md`, `reports/graph/frontier.yaml` (stale —
   item 247 not recorded; treated as a pointer only) and `reports/sme-scout-20261220-2316.md`.
2. Re-derived the gating chain from the current sources: **D → F → N**. Problem N's missing step is
   stated for "the values of \(\alpha\) and \(G_{\mathrm{eff}}\) computed in Problem~F"; F's sector
   sum attributes the \(K\) and \(A_\mu\) sector operators to "the \(G_{\mathrm{int}}\) and potential
   choices of Problem D" (appH L5286–5325). The latest SME scout routes only into Problem B and
   self-declares that it "discharges no clause of Problem B's missing step", so it was not followed.
3. Selected the target from appH L5104–5105: "quadratic mixing of \(A_\mu\) with \(\Phi\) through the
   covariant derivative is not evaluated, and no gauge-fixed coupled Hessian is given."
4. Derived the coupled \(\Phi\)–\(A_\mu\) quadratic Hessian by hand. **Two self-caught algebraic
   errors here** (see §4).
5. Ran the mandated duplication scan (grep over `chapters/`) and **found that the result is already
   integrated** at appH L5327–5361. Re-read appH L5090–5120 and L5327–5366 side by side and confirmed
   an internal inconsistency: the gap sentence at L5103–5105 carries no pointer to the paragraph
   220 lines later that discharges it for the compact \(U(4)\) branch.
6. Re-scoped the package (Decision D1 in `proposal-r1.md`): keep the verification, add the widening
   of the hypothesis class, correct the false sentence. Rejected shipping the derivation as new.
7. Wrote `verify_248.py`. First version never ran (Write-tool JSON parse failure; then a
   `Fraction`/Gaussian-rational type error). Second version had dead positive controls and a
   scalar-multiplication bug; rewritten.
8. Ran the verifier under a 300 s cap. Iterated through eight distinct defects (§4) to
   `checks run: 119   failures: 0   positive controls: 11 / RESULT: ALL PASS`, exit 0.
9. Wrote the two payload sources, the generator, and ran it to `RESULT: ALL PASS` (23 checks, 0
   failures), producing `appH-spliced-r1.tex` and `splice-report-r1.txt`.
10. Ran the out-of-repo compile certificate: `CERT PASS`, rc=[0,0,0,0], 0 undefined references,
    **0 overfull hbox, max 0.000pt**, 589 pages, both probes found, scratch trees removed.
11. Wrote `proposal-r1.md`.

## 3. Decisions taken

| # | decision | reason | rejected alternative |
|---|---|---|---|
| D1 | abandon the original target mid-task; re-scope to a consistency/scope correction | the derivation is integrated text (appH L5327–5361); CLAUDE.md forbids routine restatements and the derivation-first directive deprioritizes sharpening an integrated object | ship the re-derivation anyway |
| D2 | no new `\label`; prose pointer to the paragraph | no `\paragraph` in appH carries a label; adding one introduces a new convention for cosmetic gain | add `\label{par:...}` |
| D3 | `replace_once` + a own `to_crlf_inline` normaliser | `pk.to_crlf_payload` appends a blank line, correct for `splice_before` but wrong for an in-line replacement | use the kit's documented `to_crlf_payload` |
| D4 | EDIT B placed after "Thus the derivative mixing …" | placing it before breaks the inference from the displayed formula | insert immediately after `\]` |
| D5 | submit although no missing step is closed | the headline is a relocation of a critical-path obstruction plus a correction of a materially false sentence | do not submit |
| D6 | recommend the Weyl-rescaling avenue as the next package, do not attempt it here | distinct derivation, distinct inputs, plausible bounded-no-go outcome; would exceed the context/evidence boundary | attempt it inside this package |
| D7 | rank avenue 1 (scaffold → composite metric map) first | it is the only avenue found that is (a) unworked, (b) positive-aimed, (c) the item-247 gatekeeper's named upstream gating step for B | follow the SME scout into Problem B |

## 4. Defects found and fixed

All eight verifier defects were caught by the script's own checks or by tracebacks, never by
assumption. Each is recorded so the gatekeeper can confirm the controls are live.

| # | defect | how caught | fix |
|---|---|---|---|
| 1 | `mscale(A, z)` called `gmul` on a `Fraction` | `TypeError: 'Fraction' object is not subscriptable` | `mscale` now dispatches on `isinstance(z, tuple)` |
| 2 | `fq(lam) / 4` divided a Gaussian-rational tuple by an int | `TypeError` | `Fr(lam) / 4` |
| 3 | **`D_mu Phi = partial Phi - A Phi`: the factor `i` was missing** | C0/C1/C3/C4/C5 all FAIL with nonzero residuals | `msub(dPhit, mscale(mmul(At, Phit), IM))` |
| 4 | `mscale(g[mu], IM)` indexed a *row* of a matrix | `TypeError` | `mscale(G[mu], IM)` |
| 5 | **the coefficient extraction used the finite-difference inversion \(a_k=\frac1{k!}\sum_j(-1)^{k-j}\binom kj f(j)\), valid only for degree \(\le k\)**; the density has degree 4 in \(t\), so \(a_1\) silently absorbed \(a_2+a_3+a_4\) | C0 FAIL: \(c_1\ne0\) although the vacuum is manifestly stationary | replaced by an exact Vandermonde solve over \(\mathbb Q(i)\); added a degree guard \(c_5=c_6=c_7=0\) |
| 6 | C6 extracted the linear coefficient of \(A'(s)\) by Lagrange interpolation on \(s=0,1,2\); \(A'(s)\) is *rational* in \(s\), so the interpolation was invalid | re-derivation while writing the exact remainder | replaced by the exact closed identity \(A'(s)-A-sE=s^2([\theta,A]-iG)U(s)^{-1}\theta\), checked at \(s=1,2,3\) |
| 7 | C5 asserted homogeneity of \(c_2\) in \(A\); \(c_2\) is *affine* in \(A\) (the linear piece is the \(Y\)-current coupling, which is exactly the mixing the manuscript records) | C5 FAIL, residual 330 | split into even/odd parts in \(A\) and checked each separately; added C5c/C5d teeth |
| 8 | `gsub`/`allzero` applied to matrices where scalars were meant; `Phi0` undefined; `mtr` on a scalar; anti-Hermiticity tested as \(M^\dagger=-M\) via \(M^\dagger+(-M)=0\) instead of \(M^\dagger+M=0\) | tracebacks and one FAIL | fixed each |

Two further defects were caught **before** any file was written, during the hand derivation:

- the kinetic split was first written as \(\mathrm{Tr}[\partial_\mu K\,\partial_\nu K]\) with a minus
  sign; the correct sign is **plus**, because \(d^\dagger=H-iY\) and
  \(-\mathrm{Tr}[(i\partial Y)(i\partial Y)]=+\mathrm{Tr}[\partial Y\,\partial Y]\). With the wrong
  sign the \((Y,A)\) block does not look like a perfect square.
- the first `verify_248.py` had **dead positive controls**: CTRL-5 built a spurious term from
  \(\mathrm{Tr}[A_\mu,A_\nu]\), which is identically zero, so the control could never fire; CTRL-6 and
  C7 ended in `or True`; C5 computed `gsub(X, X)`. All were replaced. This is the item-117 vacuous-guard
  lesson and it recurred.

Kit-level defects caught by the generator's own assertions:

- `pk.chapter_labels()` returns **bytes**, not strings, so `'eq:Smicro' in labels` was silently
  `False`. Fixed to compare bytes.
- `pk.to_crlf_payload` appends a blank line; used with `replace_once` it would have opened a paragraph
  break mid-paragraph. Fixed by `to_crlf_inline` (Decision D3).
- The first EDIT B anchor (`"Thus the derivative mixing …\r\nand \(A_\mu\).\r\n"`) did not exist:
  the line continues ` Choose the linearized…`. Caught by `pre.count(OLD_B) == 1` failing with
  count = 0, then by `ValueError: subsection not found`. Re-anchored on the unique string
  `"Choose the linearized unitary gauge"`.
- The G1 backslash-survival control was dead: it corrupted `\(`, which the multiset regex
  `\\[A-Za-z]+` does not match. Fixed to corrupt `\Phi`.

## 5. Results on disk

| file | content |
|---|---|
| `verify_248.py` | exact rational verifier, 119 checks, 11 positive controls |
| `verify_248_output.txt` | 12,650 bytes, exit 0, `RESULT: ALL PASS` |
| `payload_a_r1_src.tex` | EDIT A payload source, 299 bytes |
| `payload_b_r1_src.tex` | EDIT B payload source, 771 bytes |
| `make_payload248r1.py` | guards + positive controls + splice + byte accounting |
| `make_payload248r1_output.txt` | 2,935 bytes, exit 0, `RESULT: ALL PASS` |
| `appH-spliced-r1.tex` | POST, sha1 `13063fed2770c2fb4d1c0144194d463a05bfb258`, 1,400,946 bytes |
| `splice-report-r1.txt` | PRE/PAY/PIN/POST hashes, byte accounting, all PASS lines |
| `proposal-r1.md` | the package |

Compile certificate (run out-of-repo, scratch trees removed by the kit):

```
CERT PASS
sequence: pdflatex; bibtex; pdflatex; pdflatex  rc=[0, 0, 0, 0]
undefined citations: 0, undefined references: 0, multiply defined: 0
Overfull hbox: total 0, > 2.0pt 0, max 0.000pt
Output written: 589 pages
probe 'compact gauge-fixed': 1     probe 'not boost invariant': 1
control (trailing space injected): git diff --check rc=2 -> FIRED
```

## 6. Remaining work

1. Gatekeeper review of `proposal-r1.md`.
2. If accepted, the integrator applies EDIT A and EDIT B and re-verifies the anchors against the
   current tree (the tree is dirty and `appH` was modified during this task by another chain).
3. **Ranked open avenues** (derivation-first, per the 2026-11-20 directive):
   - **1. The \(g^{(0)}\mapsto g\) replacement.** appH L5440–5497 assumes `ass:emergent-op`; on the
     flat scaffold \(g=(1+\sigma/v)^2\eta\) by `eq:repairII-trace`, so the two metrics are
     conformally related and a Weyl-rescaling computation of the Seeley–DeWitt coefficients is the
     natural step. A grep for `Weyl|conformal` over `chapters/` found only Weyl *quantization* /
     Weyl pairs (Problem A); **no Weyl-rescaling heat-kernel computation exists in the repository.**
     This is also the item-247 gatekeeper's avenue (2), the upstream gating step for Problem B.
     Positive-aimed: success would derive the \((\partial\sigma)^2\) induced term without the
     assumption.
   - **2. The \(\mathrm{SO}(3,1)\)-compatible flat-direction count.** EDIT B relocates the
     obstruction here; it needs a boost-invariant potential, and `eq:V` is not boost invariant.
   - **3. (bottom of the list, per the directive)** extending the compact-branch no-go to a wider
     class, and the boost-invariant / indefinite-contraction potential beyond appH L4130–4260 and
     L4393–4486 — both already heavily worked; expected output is the same bounded no-go in a wider
     named class.