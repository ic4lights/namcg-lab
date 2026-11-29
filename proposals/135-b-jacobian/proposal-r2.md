# Proposal 135-b-jacobian, round 2

## Result

The mathematics is unchanged from r1. Round 2 addresses review-r1: one major finding, five minor ones, and the
related observation. The result, restated briefly:

1. **Finite N (established).** For the replica functional of the integrated Schwinger-Dyson paragraph,
   `d_eps S_D = c_1 - d_n c_n|_{n=1} = -d_n(c_n - n c_1)|_{n=1}`, with `c_n = d_eps ln Z_n`. This holds however
   `d_eps ln w` is split into an insertion and a Jacobian.
2. **Changes of variables (established).** Every change of variables of the matrix entries, unimodular or not and
   possibly n-dependent, gives `c_n = 0` and `d_eps S_D = 0`. For the dilation, `<I_n> = <d ln j> = M_n` (virial),
   so the insertion cancels the Jacobian exactly.
3. **Converse.** It holds conditionally under a Poincare inequality, for `f_n` in `L^2(w_{n,0} dX)`. It is explicit
   in the integrated Gaussian conical-contact class, where it recovers the 065 formula.
4. **Where `-4 kappa_X` could enter.** At finite N it can enter only through the departure of `c_n` from `n c_1`
   near `n = 1`.
5. **Regulated Poisson limit.**
   - Fibre-antisymmetric factors give a vanishing regulated Jacobian, for operators that are self-adjoint (with the
     domain used on each cover) and real.
   - A scalar Weyl factor is the substitution `Lambda_s^2 -> (1+2 sigma_s) Lambda_s^2` at `LUV^2` order.
   - The integrated gap becomes `(1+2 sigma_v) 2 Lambda_v^2/pi`, which vanishes only at the degenerate point
     `sigma_v = -1/2`.
6. **Class separation.** It follows from the trace argument.

This is a PROGRAMME-CONDITIONAL sub-lemma together with a bounded no-go for the B.jacobian edge inside the two
stated classes. It does not close Problem B.

## Target and status

- **Live label, unchanged from r1.** Problem B (appH `sec:status-B`): "Status: OPEN. Priority: CRITICAL PATH.
  Completion: PROGRAMME CONDITIONAL."
- **Chapter 17.** The `sec:ch17-bearing` B paragraph reads "CRITICAL PATH; OPEN". Criterion item 2 of
  `sec:ch17-done` requires that Assumption ass:EE become a lemma, with fixed-volume tensor-block variations and
  without ass:dictionary.
- **Discrepancies.** None.
- **Original target.** Fixed-volume stationarity of the tensor block from the microscopic action, and a map
  `g^(0) -> g`.
- **Dependencies.** A (ass:dictionary), F (the identification of `G_eff`) and D (a local symmetry carrying the
  coefficient).
- **Classification.** PROGRAMME-CONDITIONAL, not DERIVED.

## Source reading

Digest + targeted reads. This is not a full scan: no definition, assumption, scope statement or status passage is
changed. The S1 edit narrows a factual "not computed" sentence and touches no definition or assumption.

What was re-read this round:
- **Live appH.** sha1 `598ed1dc841023a71826582385e3ce61ac8a5565`, 906,238 B, equal to the r1 PRE. I re-read L514-527
  in full: the 065 header, the L519 sentence, the L521-525 "Two consequences ..." block and the L527 anchor.
- **appH L293.** The wording "(Assumption~\ref{ass:emergent-op})".
- **Label greps.** `ass:emergent-op` is defined once (ch08). `ass:EE` and `eq:Smatrix` are each defined once.
- **Forward-reference convention.** "paragraph below" is used elsewhere in appH, at three sites.
- **Unreadable files.** None.

Read in r1 and not repeated: the B section L156-529, ch17 L100-137 and L690-720, and the 065 reviews.

## Research and reasoning

The derivations R1-R6 of r1 stand unchanged. The gatekeeper re-derived them by hand (review-r1, "Classification of
claims"), and r1's section is incorporated by reference. Here I record only the reasoning behind each r2 change.

### Finding 1 (major): stale 065 sentence, and placement
The L519 sentence lists field redefinitions among the cases where "it must be retained, and it is not computed
anywhere in this book". The new paragraph computes exactly that case at finite N: every change of variables cancels.
So the sentence must be narrowed.

**Placement check, which the dispatch asked for.**
- The gatekeeper's suggested wording says "evaluated in the next paragraph".
- In the live text, the TeX paragraph after L519 is the 065 block "Two consequences bound what the loop equations
  can supply ..." (L521-525). That block belongs to the same `\paragraph` unit.
- The new `\paragraph{Measure Jacobians ...}` follows only after L525. So "the next paragraph" would point at the
  wrong paragraph.
- I therefore name the target by title, using the "paragraph on ..." convention the book already uses, plus
  "below". "below" removes any confusion with the 065 header, which also contains "measure Jacobians".

**Scope check.**
- The new paragraph evaluates field redefinitions at finite N only. Derivative redefinitions in the regulated
  Poisson limit are explicitly "not treated" in its closing sentence.
- The edit therefore says "for field redefinitions at finite \(N\)". This is narrower than the suggested wording and
  matches what is actually computed.
- Moyal corrections and the measure of the matrix integral remain "not computed anywhere in this book". That is
  still true: the finite-N part shows that pullback measures contribute nothing, but it does not compute the actual
  measure.

The generator asserts all of the following:
- the old bytes occur once in appH and once in all of `chapters/`;
- the new bytes and the new title are absent from PRE;
- the only `\paragraph{` header between S1 and the S2 anchor is the 065 header itself, so the new paragraph is the
  first `\paragraph` after S1 and "below" is correct;
- in POST, the edited sentence comes before the new title, which comes before the anchor.

### Finding 2
`d_eps S_D = -d_n(c_n - n c_1)|_1`. So a `c_n` that is linear in `n` contributes nothing even though it depends on
`n`. The text now says "the departure of \(c_n\) from \(nc_1\) near \(n=1\)" and displays that identity inline. The
identity is short, as right-margin discipline requires, and the compile shows no new box.

### Finding 3
A symmetric diagonal heat kernel needs a self-adjoint realisation. On a cone that depends on the domain at
`Sigma`, as the gauge paragraph records. The text now reads "If \(\mathcal O_s\), with the domain used on each cover,
is self-adjoint and real on ...".

### Finding 4
The closing disclaimer now reads "identify \(G\) with the emergent metric (Assumption~\ref{ass:emergent-op})". This
is verbatim the tier wording of L293. The reference to `ch:vierbein-emergence` is dropped, so the payload no longer
uses that label.

### Finding 5
- The grammar now reads "contributions ... both vanish".
- The converse now requires `f_n` in `L^2(w_{n,0} dX)`, which the Poincare solvability step needs.

### Related observation (finding 6 text)
The gatekeeper notes that items 1-2 hold for any finite-dimensional cover space, including an n-dependent `M_n`.
The disclaimer "a replica whose matrix space is not the pullback of a fixed one" therefore wrongly suggests a gap.
I removed it. The remaining "the measure of a noncommutative cone" disclaimer stays. This matches the review's
framing of avenue 1: on a noncommutative cone, any content must sit in a `c_n` that does not come from a change of
variables.

### Finding 6: script section E now derives the factor
In r1, section E inserted `(1+2 sigma)` by hand into `c_A` and `c_T`. In r2, section E of `verify_135.py` works as
follows:
1. **Heat trace.** It models a sector heat trace `Tr e^{-sO} = s^{-2}(A0 + s A1 + s^2 A2)`, in units of
   `(4 pi)^{-2}`.
2. **Integration.** It computes
   `ln Z = (1/2) int_{Lambda^-2}^{T} ds/s Tr e^{-sO} + sigma Tr e^{-s O}|_{s=Lambda^-2}` symbolically with
   `sp.integrate`.
3. **Derived factors.** It extracts the `Lambda^2` and `Lambda^4` coefficients and finds the factors `1+2 sigma` and
   `1+4 sigma`. These are independent of `A0`, `A2` and the IR limit `T`.
4. **Table.** It builds each sector's `c_A` and `c_T` by pushing the integrated table weights through the same
   `ln Z` as `s^{-1}`-order pieces of that sector's heat trace: scalars `N_s/6`, connection `2/3` and `2/3 - 4 kappa_X`,
   ghost `-1/3`.
5. **Gap.** It forms the gap from these derived coefficients.

Modelling assumption, stated rather than derived in the script: the flat-cone term is an `s^{-1}`-order piece of the
same heat trace (`Lambda^2` order in 4D). This is the integrated cone-coefficient setting.

Teeth:
- Two built-in mutants of the Jacobian rule, `2 sigma a1` and "no Jacobian", each change the derived gap.
- I also ran the gatekeeper-style mutation in the scratchpad, `jac -> 2 sigma Tr e^{-s_min O}`. It now fails 8
  checks: both derived factors, the gap, two off-default values, the `1/G` gap, the zero location (which moves to
  -1/4) and the connection-area check. In r1 the same kind of mutation failed only E.factor.

Sections A-D and F are byte-identical in output to r1 (diff of non-E lines: empty).

### Literature
No change from r1. No new citations and no bib change.

## Claim classification

The r1 table is unchanged, except for the following:

| # | Claim | Class |
|---|---|---|
| 3 | converse for `f_n` in `L^2(w_{n,0} dX)`, `<f_n> = 0`, under a Poincare inequality | conditional (hypothesis not established for eq:Smatrix) |
| 4 | at finite N, `-4 kappa_X` can enter only through `d_n(c_n - n c_1)|_1` | established (corollary of 1-2) |
| 5a | regulated antisymmetric fibre Jacobian `= 0` for operators that are self-adjoint (with the domain used on each cover) and real | established for such operators; applicability to `O_v` conditional on the integrated domain setting |
| S1 | at finite N the field-redefinition Jacobian is evaluated (it cancels); Moyal corrections and the matrix-integral measure are not computed | established (cross-reference consistency) |

## Proposed changes

**File:** `chapters/appH-microscopic-proofs.tex` (CRLF).
- Live PRE: sha1 `598ed1dc841023a71826582385e3ce61ac8a5565`, 906,238 B.
- Two canonical splices.
- Nothing else in the file and no other file changes. bib is unchanged (`144d0d9b36aa1737a0dd84af5510c4c3ce602294`).

### Splice order (exact)
1. **S1, the edit of the 065 sentence.** `MID = PRE.replace(OLD1, NEW1, 1)`.
2. **S2, the paragraph insert.** `POST = MID.replace(ANCHOR2, PAYLOAD + ANCHOR2, 1)`.

The two splices are disjoint (S1 sits at L519 and ANCHOR2 at L527). The generator asserts that applying S2 first
and then S1 yields the identical POST.

### S1: in-line edit at PRE line 519 (065 paragraph)
- **Old bytes.** 66 B, sha1 `871892b149cd16cef0951fc223987d77c658ffaf`, file `s1-old-r2.txt`. Count: 1 in appH and 1
  in all of `chapters/**/*.tex`.

```
it must be retained, and it is not computed anywhere in this book.
```

- **New bytes.** 262 B, sha1 `16687838324dac1008e94b60912eab2b5174ab84`, file `s1-new-r2.txt`. Single line, ASCII,
  no CR/LF.

```latex
it must be retained; for field redefinitions at finite \(N\) it is evaluated in the paragraph on measure Jacobians in the replica insertion identity below, and for Moyal corrections and the measure of the matrix integral it is not computed anywhere in this book.
```

- **What is kept.** Everything else on L519, including the preceding clause "For the flat Lebesgue matrix measure
  of Equation~\eqref{eq:Smatrix} the Jacobian term vanishes identically; for Moyal corrections, field redefinitions
  and the measure of the matrix integral disclaimed in the preceding paragraph". That clause stays true: these are
  the cases where the Jacobian must be retained.
- **Line count.** S1 changes no line count.

### S2: insert before the "Nearest published statements" paragraph
- **Anchor.** `\paragraph{Nearest published statements and the reduced-action charge mechanism`.
  - Count: 1 in appH and 1 in all of `chapters/`.
  - It is preceded by `\r\n\r\n`, at PRE line 527 and POST line 548.
- **Payload.** `insert-r2.tex`: 5,512 B, sha1 `4f4de4138cef003185789617eaef24e89304588d`, 21 CRLF.
  - No bare LF, ASCII, no BOM.
  - It ends with exactly one blank line.
  - It is generated from `payload_src_r2.tex` (LF, sha1 `e30ce4c35d21b5c2d72e513008109dded6d25949`).
  - `insert-r1.tex` is kept intact (sha1 `059103d31a7c32fa88eda355a8a613414c2824b2`).
- **Placement.** The blank line at L526 stays between the 065 block and the new paragraph.

```latex
\paragraph{Measure Jacobians in the replica insertion identity: changes of variables, fibre rotations and Weyl factors (conditional; not closure).}
Keep the replica functional and the notation of the paragraph on the Schwinger--Dyson insertion, write \(w_{n,\varepsilon}=j_\varepsilon\,e^{-S_{E,n,\varepsilon}}\) for the integrand on the \(n\)-sheeted cover, and set \(c_n=\partial_\varepsilon\ln Z_n=\langle\partial_\varepsilon\ln w_{n,\varepsilon}\rangle_n\). Differentiating the replica formula gives
\[
  \partial_\varepsilon S_D=c_1-\partial_nc_n\big|_{n=1},
\]
so \(\partial_\varepsilon S_D\) depends on the deformation only through the numbers \(c_n\), whichever part of \(\partial_\varepsilon\ln w_{n,\varepsilon}\) is written as the insertion \(-\mathcal I_n\) and whichever part as \(\partial_\varepsilon\ln j_\varepsilon\).

\emph{Changes of variables at finite \(N\).} If for every \(n\) the weight \(w_{n,\varepsilon}\) is the pullback of \(w_{n,0}\), Jacobian included, by a diffeomorphism \(\varphi_{n,\varepsilon}\) of the matrix entries with \(\varphi_{n,0}=\mathrm{id}\), unimodular or not and possibly depending on \(n\), then \(c_n=0\) and \(\langle\mathcal I_n\rangle_n=\langle\partial_\varepsilon\ln j_\varepsilon\rangle_n\) for every \(n\), and \(\partial_\varepsilon S_D=0\). For the dilation \(X\mapsto e^{\varepsilon}X\) both sides equal the real dimension \(M_n\) of the matrix space of the cover (the virial identity), so a nonzero dilatational Jacobian is cancelled by the insertion. Conversely, a deformation \(f_n=\partial_\varepsilon\ln w_{n,\varepsilon}|_{\varepsilon=0}\) in \(L^2(w_{n,0}\,\mathrm dX)\) with \(\langle f_n\rangle_n=0\) is infinitesimally a change of variables along \(\nabla u\), where
\[
  \Delta u+\nabla\ln w_{n,0}\cdot\nabla u=f_n ,
\]
whenever \(w_{n,0}\,\mathrm dX\) satisfies a Poincar\'e inequality (for instance if \(-\ln w_{n,0}\) is strongly convex up to a bounded perturbation; this is not established for Equation~\eqref{eq:Smatrix}). In the Gaussian conical-contact class the decomposition is explicit: with \(A_n=A_1+(\tfrac1n-n)P\), \(G_n=A_n^{-1}\) and \(A_nC_n+C_nA_n=B\), the block deformation is \(-\tfrac12x\cdot Bx=-\tfrac12\operatorname{Tr}(G_nB)+f'_n\), where \(f'_n\) is the change-of-variables direction of \(u=\tfrac12x\cdot C_nx\), and \(c_n=-\tfrac12\operatorname{Tr}(G_nB)\) returns the formula of that paragraph. At finite \(N\) a measure Jacobian therefore contributes to \(\partial_\varepsilon S_D\) only through \(c_n\), and a field redefinition contributes nothing; a coefficient such as \(-4\kappa_X\) can enter only through the departure of \(c_n\) from \(nc_1\) near \(n=1\), since \(\partial_\varepsilon S_D=-\partial_n(c_n-nc_1)|_{n=1}\), that is through the deformation of the state or of the replica data.

\emph{Fibre-linear measure factors in the Poisson limit.} Keep the fixed-state replica and the proper-time limits of the paragraph on the replica cone coefficient, and change the defining measure of a fluctuation sector \(s\) by a fibre-linear factor whose logarithm, regulated on each cover with the operator and limit of that sector, is \(w_s\operatorname{Tr}(\Sigma\,e^{-s_{\min,s}\mathcal O_s})\). If \(\mathcal O_s\), with the domain used on each cover, is self-adjoint and real on \(L^2(\rho\,\mathrm d^4x)\otimes\mathbb R^k\) for the fibre form of the Euclidean section, its diagonal heat kernel is symmetric in the fibre; for \(\Sigma\) antisymmetric the regulated Jacobian then vanishes on every cover and at every proper time, which extends the null directions of the Schwinger--Dyson paragraph to these sectors in the regulated Poisson limit. For \(\Sigma=\sigma_s\mathbb I\) with \(\sigma_s\) a function of \(\rho\) alone, constant on the background and on the two modes with \(\delta\rho=0\), the factor multiplies the \(\LUV^2\) term of the sector in the induced action and its flat-cone term in the replica entropy by the same \(1+2\sigma_s\), which is the substitution \(\Lambda_{\mathrm{UV},s}^2\mapsto(1+2\sigma_s)\Lambda_{\mathrm{UV},s}^2\) at this order. With the connection sector at its own limit, the difference of the paragraph on the normalisation becomes
\[
  \frac1{G_A}-\frac1{G_T}=(1+2\sigma_v)\,\frac{2\Lambda_{\mathrm{UV},v}^2}{\pi},
\]
which vanishes only for \(\sigma_v=-\tfrac12\), where the \(\LUV^2\) contributions of the connection sector to the induced action and to the area term both vanish. The finite-\(N\) statements and these are made in different classes: the constant rank-four \(\bar\Theta\) of the Poisson-limit paragraphs is not a configuration of finite matrices, since a commutator of finite matrices is traceless and a central one therefore vanishes, so the passage from the first to the second, in which a regulated Jacobian need not cancel against the insertion, is not made here.

These statements are for finite \(N\) and the replica functional of the paragraph on the Schwinger--Dyson insertion in the first part, and for the Poisson limit, one loop, the \(\LUV^2\) term, the fixed-state replica, the regulator stated and fibre-linear factors in the second. They do not treat regulated Jacobians of changes of variables involving derivatives of the fluctuations or the measure of a noncommutative cone; they do not establish fixed-volume stationarity of the tensor block, derive Assumption~\ref{ass:EE}, or identify \(G\) with the emergent metric (Assumption~\ref{ass:emergent-op}). Problem~B remains open and PROGRAMME CONDITIONAL.

```

**r1 -> r2 payload diff.** There are exactly six sentence-level replacements, which the generator asserts (each old
string occurs once):

| # | Source | r1 | r2 |
|---|---|---|---|
| 1 | finding 5b | (no hypothesis) | "in \(L^2(w_{n,0}\,\mathrm dX)\)" |
| 2 | finding 2 | "the \(n\)-dependence of \(c_n\)" | "the departure of \(c_n\) from \(nc_1\) near \(n=1\), since ..." |
| 3 | finding 3 | "is formally self-adjoint and real" | ", with the domain used on each cover, is self-adjoint and real" |
| 4 | finding 5a | "contribution ... both vanish" | "contributions ... both vanish" |
| 5 | related observation | "a replica whose matrix space is not the pullback of a fixed one," | removed ("... fluctuations or the measure of a noncommutative cone") |
| 6 | finding 4 | "of Chapter~\ref{ch:vierbein-emergence}" | "(Assumption~\ref{ass:emergent-op})" |

**Pins.**

| object | bytes | sha1 |
|---|---|---|
| PRE (live appH) | 906,238 | `598ed1dc841023a71826582385e3ce61ac8a5565` |
| MID (after S1) | 906,434 | `1ab75d1d9ac570bb3d0362d0e45ec46312007348` |
| POST (after S1 then S2) | 911,946 | `d73c83ee4dda3dbb8fb7cb91eb48cd06ec4502f8` |
| `appH-spliced-135-r2.tex` | 911,946 | `d73c83ee4dda3dbb8fb7cb91eb48cd06ec4502f8` (= POST) |

Byte accounting: 906,238 - 66 + 262 = 906,434, and 906,434 + 5,512 = 911,946. After splicing, the phrase
"not computed anywhere in this book" occurs exactly once (in the edited S1 sentence), and the old S1 bytes occur
zero times.

**Stale passages elsewhere.** "not computed anywhere" occurs only at L519, which is edited. The closer string
"Problem~B remains open and PROGRAMME CONDITIONAL." follows the B-section convention (L359). No other passage is
affected.

## Verification scripts

| file | sha1 | purpose |
|---|---|---|
| `verify_135.py` (r2) | `d62dc88952353ade74b9290135988084e810085d` | A-F, 61 PASS lines. Section E now derives the factor from the proper-time integrals |
| `verify_135_r1_superseded.py` | `bf208e5c4693e8bfa4088892c6c56dc86f963bbf` | byte copy of the r1 script made before editing (= r1 pin) |
| `verify_135_r2.out` | `d73dbea72f2a45c8e257ef3c6af75090637481b2` | default run |
| `verify_135_r2_offdefault.out` | `db8c623fafe85b88342d46f69fa394d2f6dd39a8` | `gq=0.6 ng=1001 seed=7` |
| `verify_135.out`, `verify_135_offdefault.out` | `8e19f6eb...`, `acefea0a...` | r1 outputs of the superseded script (kept) |
| `make_r2.py` | `38aca94dad881c504d15719bd7311df2c266cf3e` | see below |
| `payload_src_r2.tex` | `e30ce4c35d21b5c2d72e513008109dded6d25949` | LF source |
| `insert-r2.tex` | `4f4de4138cef003185789617eaef24e89304588d` | CRLF payload |
| `s1-old-r2.txt` / `s1-new-r2.txt` | `871892b1...` / `16687838...` | S1 bytes |
| `appH-spliced-135-r2.tex` | `d73c83ee4dda3dbb8fb7cb91eb48cd06ec4502f8` | spliced POST |
| `cert-135-r2.txt` | `7290c9c210b4a119b974fa85b26918d4e4fe3d2e` | compile certificate |
| `cert_scan.py` | `66252ce2208052377971b902be3cf7cc96dfaa30` | log scan (unchanged from r1) |

`make_r2.py` does the following:
- builds the payload;
- runs hygiene with 13 payload controls and 3 S1 controls, all injected; these include stale-r1-wording controls
  and a BOM control;
- checks that each ref is defined exactly once;
- asserts the PRE sha1, the counts of both anchors (in appH and in all of `chapters/`), the paragraph structure
  between S1 and S2, that the two splices commute, and the POST accounting;
- writes the spliced file only into this folder or outside the repository.

**Reproduction pack.**
1. `python proposals/135-b-jacobian/verify_135.py` ends `SUMMARY: ALL PASS` with 61 PASS lines. Sections A-D and F
   are unchanged from r1, with the same numbers. New invariants in E:
   - the `Lambda^2` coefficient of `(1/2) int ds/s Tr e^{-sO}` is `A1/2`;
   - the derived factor is `2*sigma + 1`, and at `Lambda^4` it is `4*sigma + 1`;
   - the factor is free of `A0`, `A2` and `T`;
   - at `sigma = 0` the integrated table is reproduced;
   - the derived gap is `4*kappa_X*(2*sigma_v + 1)`, free of `sigma_s`, `sigma_g` and `N_s`;
   - the off-default gaps are 4, 12/5 and 8, and the unique zero is -1/2;
   - teeth: the mutant gaps are `4*kappa_X*(4*sigma_v + 1)` and `4*kappa_X`.
2. `python proposals/135-b-jacobian/verify_135.py gq=0.6 ng=1001 seed=7` gives ALL PASS.
3. Mutation check, gatekeeper style. Copy the script outside the repo and replace
   `jac = sigma * HT.subs(s_, smin) ` with `jac = 2 * sigma * HT.subs(s_, smin) `. The run then shows 8 FAILs in E.
4. `python proposals/135-b-jacobian/make_r2.py [OUT]` prints:
   - `hygiene: clean; 13 payload + 3 S1 injected controls all fired`
   - refs `['ass:EE', 'ass:emergent-op', 'eq:Smatrix'] each defined exactly once`
   - the S1 old/new, payload, PRE, MID and POST sizes and sha1s as in the pin table
   - `S1 line PRE=519; anchor2 line PRE=527 POST=548`
5. Compile certificate (`cert-135-r2.txt`):
   - **Spliced build.** An out-of-repo copy (session scratchpad `b135r2`) with appH replaced by
     `appH-spliced-135-r2.tex` (sha1 `d73c83ee...`). The sequence pdflatex, bibtex, pdflatex, pdflatex ran with
     rc 0/0/0/0.
   - **Spliced result.** 456 pages, 0 undefined, 0 multiply defined and 0 rerun warnings. There is one Overfull
     \hbox of 1.22pt at log line 3523, which is the baseline box at 3502 shifted by the 21 payload lines. There is
     no box above 2pt.
   - **Baseline.** An independent PRE baseline was rebuilt out-of-repo (`b135pre`, live appH, same sequence). It
     gives 454 pages and the same single 1.22pt box at 3502.
   - **PDF text probes** (pdftotext):
     - the new S1 sentence, the new paragraph title and each of the four r2 wordings: count 1 each;
     - the old S1 form "it must be retained, and it is not computed anywhere", "formally self-adjoint and real" and
       "not the pullback of a fixed one": count 0;
     - "not computed anywhere in this book": count 1.

## Decisions Taken

- **S1 wording deviates from the suggested "in the next paragraph".**
  - The reason is factual: the next TeX paragraph after L519 is the 065 "Two consequences" block, not the new
    paragraph.
  - I chose a title reference plus "below", following the "paragraph on ..." convention.
  - I added "at finite \(N\)" so that the sentence does not claim an evaluation of derivative redefinitions in the
    Poisson limit, which the new paragraph disclaims.
  - Rejected: "next paragraph" (inaccurate); "paragraph after next" (fragile against later insertions).
- **The over-cautious disclaimer is removed (related observation of finding 6).** It wrongly implied a gap in items
  1-2. The noncommutative-cone disclaimer is kept.
- **Finding 6.** I took the substantive option: E now derives the factor. I did not merely redescribe it. The script
  was copied first to `verify_135_r1_superseded.py`, and both sha1 values are recorded. The r1 `.out` files are kept;
  the r2 outputs are new files.
- **Splice order.** S1 first, then S2. They commute (asserted). Both orders are pinned through the single POST.

## Milestone assessment

Routine. This is a PROGRAMME-CONDITIONAL sub-lemma plus a bounded no-go for the B.jacobian edge. No critical-path
step is derived.

## Status-label recommendation

- **Critical-path set** (ch17 `sec:ch17-done` and the problem-ledger appendix): A, B, C, D1, E, F, G-derived, N.
- **Problem B.** It stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. No change is proposed.

## Author decision needed

None.

## Remaining open step

This is unchanged from r1. To close B, three things are needed:
- fixed-volume stationarity of the tensor block from eq:Smatrix;
- a map `g^(0) -> g`;
- no use of ass:dictionary.

For `-4 kappa_X`, the content must sit in `d_n(c_n - n c_1)|_1`. Ranked avenues, derivation-first:
1. **B.ncone-replica.** Build the replica of the matrix algebra itself. Items 1-2 still hold there, so any content
   must come from a deformation that is not a change of variables. The success criterion is a cone-only term with
   `c_n` nonlinear in `n`.
2. **B.jacobian-derivative-anomaly.** Regulated Jacobians of derivative changes of variables at `N = infinity`, such
   as Moser or Seiberg-Witten-type maps.
3. **Large-N factorisation plus the saddle measure.**
4. **State selection of the edge sector.** The `3 kappa_X` remainder, partly Problem D.

At the bottom, not proposed: wider fibre-linear classes.

## Special instructions for the gatekeeper

- **Do not let the text assert any of the following:**
  - that B is derived;
  - that the Jacobian route is closed beyond the two classes;
  - that the Poincare hypothesis holds for eq:Smatrix;
  - that derivative field redefinitions are evaluated in the Poisson limit. S1 says "at finite \(N\)".
- **Re-check:**
  - that the S1 forward reference is "below" and that the new paragraph is the first `\paragraph` after L519;
  - that the retained L519 clause listing "field redefinitions" among the cases where the Jacobian "must be
    retained" stays true;
  - the E derivation (`sp.integrate` over `[Lambda^-2, T]`) and the mutation in step 3 of the reproduction pack.
- **Integration.**
  - Re-hash live appH (PRE `598ed1dc...`) before splicing.
  - Apply S1, then S2.
  - Confirm that POST is `d73c83ee4dda3dbb8fb7cb91eb48cd06ec4502f8` (911,946 B), or byte-compare with
    `appH-spliced-135-r2.tex`.
