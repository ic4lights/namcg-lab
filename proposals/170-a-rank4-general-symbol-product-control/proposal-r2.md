# Proposal 170-a-rank4-general-symbol-product-control, round 2

## Changes from r1

Review-r1 verdict: ACCEPT WITH REQUIRED REVISIONS. There were three required wording findings and one optional finding. The mathematics is unchanged. The scripts `frame170.py`, `c8pair170.py` and `remainder170.py` are unchanged; their sha1 hashes are re-confirmed below. Only the payload wording changed. The r1 files were not edited. `derive170_r2.py` produces `payload_src_r2.tex` from the hash-pinned `payload_src_r1.tex`, applying nine exactly-once hunks, and `derive170_r2.out` logs the result.

| hunk | finding | r1 text | r2 text |
|---|---|---|---|
| F1 | 1 (required, applied verbatim) | `...the \(L^1\) norm of the Fourier transform of \(h\circ x\),` | `...the \(L^1\) norm of the Fourier transform \(a\mapsto\int h(x(y))\,\mathrm e^{-\mathrm ia\cdot y}\,\mathrm d^4y\) of \(h\circ x\),` |
| F2a | 2 (required, verbatim) | `The derivatives are those of the invariant fields:` | `The derivatives are combinations of the fields \(D_k\):` |
| F2b | 2 (required, verbatim) | `Hilbert--Schmidt norms of invariant-field derivatives alone.` | `Hilbert--Schmidt norms of derivatives along the fields \(D_k\) alone.` |
| F3 | 3 (required, verbatim) | `the error of the truncation at order \(N\) falls as` | `the bound on the error of the truncation at order \(N\) falls as` |
| F4a-c | 4 (optional, applied) | diagonal matrix `T` (three occurrences) | renamed `R`. This removes the clash with `T(v)=y_*+v` in the products-remainder paragraph. `R` does not occur in appH L640-851; the letters `S`, `M`, `L` and `\Lambda` are taken nearby. |
| F4d | 4 (optional, applied) | `where \(K_N\) is the right-hand side of the first bound evaluated on the profiles ..., divided by \((2\pi)^{-1}\|\Psi\|_{L^2}\).` | `where, with the norms of the profiles taken in the Euclidean coordinates of \(\mathbb R^4\),` followed by the display of `K_N`, exactly as in the gatekeeper's form |
| F4e | 4 (optional, applied) | `so the series stops: \(Q(f)Q(g)=` | `so the series stops and, on the Schwartz space, \(Q(f)Q(g)=` |

Not applied from finding 4:
- **Rename the truncation order `N`.** `N` appears in about ten places (`K_N`, `2^{-N}`, `n<N`, `|\beta|=N`, `N`-th power). The clash with `N_k` at L645 is typographic only, because `N_k` always carries an index. Renaming would add churn and risk for no gain in clarity. The optional rename was offered "consistently or not at all", and I chose not to rename.
- **Closer form.** The closer keeps `OPEN, CRITICAL PATH and PROGRAMME CONDITIONAL`, matching integrated precedent at appH L2647, L2676 and L2702 (the gatekeeper marked this non-blocking).

**Equivalence check for F4d.** The first bound, evaluated on the profiles, has right-hand side `2^{-N} sum (1/beta!) ||d^beta Phi||_A ||Q(d^{beta'}Psi)||_HS`. Using `||Q(H)||_HS = (2pi)^{-1} ||H||_{L^2}` and dividing by `(2pi)^{-1}||Psi||_{L^2}` gives exactly the displayed `K_N`. This is the gatekeeper's re-derived form. It also restates the r1 verbal definition, so there is no change in content.

**Regenerated artifacts.**
- INS changed from `3b337a6b`, 6,568 B to `36c444d6`, 6,755 B.
- POST changed from `38a63345`, 1,055,830 B to `a7e7a5a1`, 1,056,017 B.
- PRE is unchanged: `8aae9bd8...`, 1,049,262 B, re-hashed this round.
- CERT PASS, with 0 Overfull boxes.

## Result

This is unchanged from r1 except for wording. The package gives a positive, derivation-grade answer to C10 of item 169: control of products of general smooth symbols with explicit remainder bounds on the rank-4 chart. It also settles C8 positively.

1. **All-order HS remainder bound (DERIVED).** Take `f, g` in `C_c^infty(Omega)`. For every `N >= 1`:

       || Q(f)Q(g) - sum_{n<N} Q(B_n(f,g)) ||_HS <= 2^-N sum_{|beta|=N} (1/beta!) ||d^beta f||_A ||Q(d^{beta'} g)||_HS

   The same holds with the factors exchanged. Here `||h||_A = (2pi)^-4 ||a -> int h(x(y)) e^{-i a.y} d^4y||_{L^1}`. This norm bounds `sup|h|` and the operator norm of `Q(h)`. The constants are explicit at every order. No smallness of `ell` is assumed.
2. **Transcription into the fields `D_k` (DERIVED, exact).**
   - `d_{p_j} = -D_{j+1}/ell`.
   - `d_{zeta_i}` is an explicit rational combination of the `D_k`.
   - Operator forms: `Q(d_p h) = (i/ell)[X_{j+1}, Q(h)]` and `Q(d_zeta h) = i[p_j, Q(h)]`.
   - A Wiener bound by HS norms of `D_k`-derivatives holds.
3. **Model windows (DERIVED).** The bound becomes `K_N eps^N ||Q(g)||_HS`, with `eps = ell r_*/(s t) = (4 N_win)^{-1/2}` and `K_N` displayed in the payload. It is uniform in the window centre. The *bound* falls as the `N`-th power of the inverse square root of the number of states in the window.
4. **Commutator (DERIVED).** The order-`Theta^2` term cancels for every pair of smooth symbols, and the error is at most `(1/4) sum_{|beta|=3}...`, which is `<= 2 K_3 eps^3 ||Q(g)||_HS`.
5. **Weyl pairs and C8 (DERIVED).** The bounds carry over to every Weyl pair through translated symbols. On the degree-`<=2` class, every Weyl pair gives the same commutator symbol `{f,g}+C_3`. The pair ambiguity recorded at appH L172-174 sits entirely in a symmetric shift of order `ell^3` and degree `<= 1`.

**Not established:**
- C11 (chart-vs-frozen comparison for general symbols);
- C9;
- higher-order D-transcription constants;
- the continuum limit;
- any `(alpha,n)`, ordering or `kappa` selection;
- fluctuations;
- identification with `H_D` or `U_ent`.

Problem A stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL.

## Target and status

This is unchanged from r1 and re-confirmed this round.
- **Ledger.** The problem-ledger appendix, appH L16-17, reads verbatim: "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL." ch17 L378 reads "OPEN; CRITICAL PATH for the matrix-derived label". There is no discrepancy.
- **Original target.** The Missing step of appH L844-851 (an error-controlled identification of the algebraic inclusion generated by `K_0`, or of `[X,Phi]`, with `H_D` or `U_ent`), together with the requirement of ch17 L390-392: "Hilbert space, Weyl map, continuum limit, and error at each order in Theta".
- **Sub-target.** C10 of item 169, with C8 bundled.
- **Dependencies.** appH L156-162 (chart, `Q`), L164-174 (Weyl pairs), L176-182 (HS identity), L210-218 (`D_k`, per-order vanishing) and L644-670 (model window).
- **Classification.** A DERIVED sub-lemma within a PROGRAMME CONDITIONAL problem.

## Source reading

**Digest + targeted reads.** I re-hashed `chapters/appH-microscopic-proofs.tex` this round: sha1 `8aae9bd8a8320d2906c250e60242f121a6db621a`, 1,049,262 B, equal to the r1 and review-r1 pin. Because the tree is unchanged, the r1 reading record still applies (appH L10-30, L140-330, L644-851; ch17 L370-395; item 169 r3; scout 20261205-1701).

This round I also read:
- `review-r1.md` in full;
- appH L640-851, scanned for the letters `T`, `S`, `M`, `L`, `R` and `\Lambda`, to choose a non-clashing name for the diagonal matrix;
- appH occurrences of "Schwartz" (L150, L162, L214), to confirm the Schwartz-space wording matches the domain statements already integrated.

No file was unreadable. The package changes no definition, assumption, scope or status passage, so no full scan is required.

## Research and reasoning

The mathematics is unchanged from proposal-r1, sections 1-7. The gatekeeper re-derived it independently: the phase, the Taylor remainder, the multinomial bound, Young and Plancherel, the Wiener constant `1/(2 lam mu)`, the commutator constant `1/4`, the model-window scaling and C8. The gatekeeper also checked a genuine 2-dof case with worst ratio 0.1135. The r1 derivation in full is in `proposal-r1.md`, sections 2-6. The points relevant to the r2 wording changes are these.

- **F1 convention.** Every constant in the payload uses `Hhat(a) = int H(y) e^{-i a.y} d^4y` with inverse `(2pi)^-4 int Hhat e^{i a.y} da`:
  - `||H||_A := (2pi)^-4 ||Hhat||_1 >= sup|H|`, by the inverse transform;
  - `||W(H)||_op <= ||H||_A`, since `W(H) = (2pi)^-4 int Hhat(a) e^{i a.Y} da` with unitary `e^{i a.Y}`;
  - Plancherel `||Hhat||_2 = (2pi)^2 ||H||_2`;
  - the Wiener constant `(2pi)^-4 (pi/(lam mu)) (2pi)^3 = 1/(2 lam mu)`.

  The payload now states this transform explicitly.
- **F2 terminology.** The `D_k = Theta_kl d_l` are the Hamiltonian fields of the coordinate functions `x_k` (appH L214). They are neither left- nor right-invariant fields of the group. The payload now names them only as "the fields `D_k`", the term appH L214 already uses ("The fields `D_k` are complete ...").
- **F3 logical scope.** The displayed inequality is an upper bound, and the true error may decay faster (for example when the order-`N` term vanishes). The sentence now speaks of the bound.
- **F4e domain.** For degree-`<=2` symbols the pullbacks `f o x` are polynomials of degree `<= 4` in `y`. Their Weyl quantizations preserve the Schwartz space, and the Moyal series terminates. The identities therefore hold as operator identities on the Schwartz space, the same domain used at appH L150, L162 and L214.

### Literature

None is imported, and no citation enters the payload. As in r1, the SME scout leads (Beltita-Beltita arXiv:1203.0974; Hormander DOI 10.1002/cpa.3160320304; arXiv:2508.19968) were not used and are **not independently verified**.

## Claim classification

This is unchanged from r1, table K1-K9. K1-K8 are established derivations and identities, numerically checked with teeth. K9 (C11, C9, higher-order D-transcription constants, the continuum limit, selection, identification) is unresolved and not claimed. K4 is worded as an upper-bound statement (F3).

## Proposed changes

**File: `chapters/appH-microscopic-proofs.tex`.** Insert one new paragraph in `sec:status-A`, immediately **before** the two-line anchor

    \paragraph{Missing step.}
    An error-controlled identification of the algebraic inclusion generated

The anchor occurs exactly once, at PRE line 844. The paragraph goes directly after the item-168 paragraph ending "...without any selection of the ordering family, and it closes nothing in Problem~A." Nothing is replaced or removed. The paragraph adds no `\label`, `\ref` or `\cite`, and its last sentence is the single scoped status sentence. The block below is byte-identical, after LF normalisation, to `payload_src_r2.tex`. The spliced payload `payload-r2.bin` is this block in CRLF plus one trailing blank line.

```latex
\paragraph{Remainder bounds for products of general symbols on the rank-\(4\) chart.}
Keep the background, the chart \(x\), the pair \((\zeta,p)\), the set \(\Omega\), the Hilbert--Schmidt identity of the paragraph on the matrix trace and the fields \(D_k=\Theta_{kl}\partial_l\) of the paragraph on per-order vanishing, write \(y=(\zeta,p)\), and for symbols \(f,g\) on \(\Omega\) let \(B_n(f,g)\) be the order-\(n\) term of the Moyal series of the pair, applied to \(f\circ x\) and \(g\circ x\) and pushed forward by \(x\).
Thus \(B_0(f,g)=fg\), \(B_1(f,g)=\tfrac{\mathrm i}{2}\{f,g\}\) with the bracket of \(\Theta\), and \(B_n(g,f)=(-1)^nB_n(f,g)\) for every \(n\).
Let \(\partial_{\zeta_j}\) and \(\partial_{p_j}\) also denote the pushforwards to \(\Omega\) of the chart partials, put \(\partial^\beta=\partial_\zeta^{\beta_\zeta}\partial_p^{\beta_p}\) and \(\partial^{\beta'}=\partial_\zeta^{\beta_p}\partial_p^{\beta_\zeta}\) for a multi-index \(\beta=(\beta_\zeta,\beta_p)\), and let \(\|h\|_A\) be \((2\pi)^{-4}\) times the \(L^1\) norm of the Fourier transform \(a\mapsto\int h(x(y))\,\mathrm e^{-\mathrm ia\cdot y}\,\mathrm d^4y\) of \(h\circ x\), which bounds \(\sup|h|\) and the operator norm of \(Q(h)\).
In Fourier variables the product of the pair is a twisted convolution with the phase \(\exp(-\tfrac{\mathrm i}{2}\sigma(a,b))\) of modulus one, where \(\sigma(a,b)=a_\zeta\cdot b_p-a_p\cdot b_\zeta\), and the order-\(n\) term is the order-\(n\) Taylor term of that phase.
Since \(|\mathrm e^{\mathrm i\varphi}-\sum_{n<N}(\mathrm i\varphi)^n/n!|\le|\varphi|^N/N!\) for real \(\varphi\) and \(|\sigma(a,b)|\) is at most the sum of the products of the moduli of conjugate components, Young's inequality and the Hilbert--Schmidt identity give, for \(f,g\) smooth with compact support in \(\Omega\) and every \(N\ge1\),
\[
\Bigl\|Q(f)Q(g)-\sum_{n<N}Q\bigl(B_n(f,g)\bigr)\Bigr\|_{\mathrm{HS}}
\le\frac{1}{2^N}\sum_{|\beta|=N}\frac{1}{\beta!}\,\|\partial^\beta f\|_A\,\bigl\|Q(\partial^{\beta'}g)\bigr\|_{\mathrm{HS}},
\]
and the same with the two factors exchanged on the right.
The constants are explicit at every order, no smallness of \(\ell\) is assumed, and nothing depends on the base point.
The derivatives are combinations of the fields \(D_k\): \(\partial_{p_j}=-D_{j+1}/\ell\) exactly, and with \(w=(x_0,x_1)\),
\[
c=x_0(x_2^2-x_3^2)+2x_1x_2x_3,\qquad c'=2x_0x_2x_3-x_1(x_2^2-x_3^2),
\]
\[
\partial_{\zeta_1}=-\frac{x_2D_0+x_3D_1}{r^2}+\frac{c\,D_2+c'\,D_3}{r^4},\qquad
\partial_{\zeta_2}=-\frac{x_3D_0-x_2D_1}{r^2}+\frac{c'\,D_2-c\,D_3}{r^4},
\]
so the coefficients of \((D_0,D_1)\) have norm \(1/r\) and those of \((D_2,D_3)\) norm \(|w|/r^2\).
Equivalently, \(Q(\partial_{p_j}h)=(\mathrm i/\ell)[X_{j+1},Q(h)]\) and \(Q(\partial_{\zeta_j}h)=\mathrm i[p_j,Q(h)]\), with \(p_j\) the function of the matrices given on \(\zeta\neq0\) in the paragraph on the rank-\(4\) stationary point.
With \(\Delta_\zeta=\partial_{\zeta_1}^2+\partial_{\zeta_2}^2\) and \(\Delta_p=(D_2^2+D_3^2)/\ell^2\), the Cauchy--Schwarz inequality in Fourier variables gives, for all \(\lambda,\mu>0\),
\[
\|h\|_A\le\frac{1}{2\lambda\mu}\,\bigl\|Q\bigl((1-\lambda^2\Delta_\zeta)(1-\mu^2\Delta_p)h\bigr)\bigr\|_{\mathrm{HS}},
\]
so the bound is a statement about Hilbert--Schmidt norms of derivatives along the fields \(D_k\) alone.
It takes a uniform form on windows of the shape of the model window of the paragraph on the products remainder, centred at any base point.
For a base point \(y_*\) with \(|\zeta_*|=r_*/\ell\), widths \(0<s<r_*\) and \(t>0\), and profiles \(\Phi,\Psi\) smooth with support in the product of two closed unit disks, put \(R=\operatorname{diag}(\ell/s,\ell/s,r_*/t,r_*/t)\) and
\[
f\circ x=\Phi\bigl(R(y-y_*)\bigr),\qquad g\circ x=\Psi\bigl(R(y-y_*)\bigr).
\]
Then \(f,g\) are smooth with compact support in \(\Omega\), and
\[
\Bigl\|Q(f)Q(g)-\sum_{n<N}Q\bigl(B_n(f,g)\bigr)\Bigr\|_{\mathrm{HS}}\le K_N\,\varepsilon^N\,\|Q(g)\|_{\mathrm{HS}},\qquad \varepsilon=\frac{\ell r_*}{st},
\]
where, with the norms of the profiles taken in the Euclidean coordinates of \(\mathbb R^4\),
\[
K_N=\frac{1}{2^N}\sum_{|\beta|=N}\frac{1}{\beta!}\,\frac{\|\partial^\beta\Phi\|_A\,\|\partial^{\beta'}\Psi\|_{L^2}}{\|\Psi\|_{L^2}}.
\]
The constant \(K_N\) depends on the profiles and on \(N\) only, so the estimate is uniform over all base points of \(\Omega\), and \(\varepsilon=(4\mathcal N)^{-1/2}\), with \(\mathcal N=s^2t^2/(4\ell^2r_*^2)\) the trace weight of the model window: the bound on the error of the truncation at order \(N\) falls as the \(N\)-th power of the inverse square root of the number of states in the window.
Because \(B_0\) and \(B_2\) are symmetric and \(|\sin u-u|\le|u|^3/6\), the commutator obeys
\[
\bigl\|[Q(f),Q(g)]-\mathrm iQ(\{f,g\})\bigr\|_{\mathrm{HS}}\le\frac14\sum_{|\beta|=3}\frac{1}{\beta!}\,\|\partial^\beta f\|_A\,\bigl\|Q(\partial^{\beta'}g)\bigr\|_{\mathrm{HS}},
\]
which is at most \(2K_3\varepsilon^3\|Q(g)\|_{\mathrm{HS}}\) on the model windows: the order-\(\Theta^2\) correction cancels in the commutator of any two smooth symbols, extending the per-order vanishing for the coordinate symbols to an explicit third-order error for general pairs.
For a Weyl pair, \(Q_{\alpha,n}(h)=U_{\alpha,n}Q(h(\cdot+\delta))U_{\alpha,n}^{-1}\) gives the same bounds for \(Q_{\alpha,n}\) and its own order-\(n\) terms, with \(f\) and \(g\) replaced by their translates on the right.
For polynomial symbols of degree at most \(2\) the pullbacks have degree at most \(4\), so the series stops and, on the Schwartz space, \(Q(f)Q(g)=Q(\sum_{n\le4}B_n(f,g))\) and \([Q(f),Q(g)]=\mathrm iQ(\{f,g\}+C_3)\) with \(C_3=-2\mathrm iB_3\), which is nonzero for some quadratic pairs, for example \(C_3(x_0^2,x_0x_2)=\tfrac32\ell^3x_2\).
Here \(\{f,g\}+C_3\) has degree at most \(2\) in \((x_0,x_1)\), so by the paragraph on Weyl pairs every Weyl pair gives the same commutator symbol, while the symmetric part of the product symbol shifts by terms of order \(\ell^3\) and degree at most \(1\), for example by \(\tfrac12\alpha\ell^3\) for the pair \((x_0,x_0^2)\), as the cubic formula there requires.
These are exact operator inequalities for smooth symbols of compact support in \(\Omega\), exact frame identities and exact symbolic computations; they control the products of the pair itself, not the frozen products of the preceding paragraphs, whose comparison with the chart products for general symbols is not treated, they do not select the Weyl pair or the ordering datum, supply a continuum limit, treat fluctuations or identify the algebraically generated set with \(H_D\) or \(U_{\mathrm{ent}}\), and Problem~A remains OPEN, CRITICAL PATH and PROGRAMME CONDITIONAL.
```

**Stale passages elsewhere.** None are edited. The appH L218 closer stays correct as a statement about its own paragraph. The reports-side C8 record should change from "open" to "resolved positively (commutator symbol pair-invariant; ambiguity symmetric, order ell^3, degree <= 1)". The orchestrator owns that record.

## Verification scripts

All scripts are in `proposals/170-a-rank4-general-symbol-product-control/` and are run from the repo root under the cap.

| script (sha1) | command | expected invariant |
|---|---|---|
| `frame170.py` (`6e27ff95`, unchanged) | `python scripts/run_capped.py --timeout 300 -- python -I proposals/170-a-rank4-general-symbol-product-control/frame170.py` | `FRAME170 PASS=15 FAIL=0 TEETH_FIRED=3` |
| `c8pair170.py` (`35d88504`, unchanged) | same form | `C8PAIR170 PASS=5 FAIL=0 TEETH_FIRED=2`; `Delta(x0, x0**2) = alpha*ell**3/2`; 96 C5 pairs |
| `remainder170.py` (`9bd41523`, unchanged) | same form, `--timeout 600` | `REM170 PASS=39 FAIL=0 TEETH_FIRED=2`; worst ratio 0.3975; slopes 0.999/1.994/2.998; Wiener 0.7280 |
| `derive170_r2.py` (`92599a3a`) | `python scripts/run_capped.py --timeout 300 -- python -I proposals/170-a-rank4-general-symbol-product-control/derive170_r2.py` | 9 lines `HUNK ... applied once`; `CTRL-FIRED stale-text detector`; `command names r1 subset of r2: OK (38 r1, 40 r2)`; `payload_src_r2.tex sha1 037edd911c7d555888da51309f449040c24daabf 6703 B` |
| `make170_r2.py` (`8fd62829`) | `python scripts/run_capped.py --timeout 300 -- python -I proposals/170-a-rank4-general-symbol-product-control/make170_r2.py` | the kit lines below |
| cert | `python scripts/run_capped.py --timeout 600 -- python scripts/payload_kit.py cert <scratch-outside-repo> chapters/appH-microscopic-proofs.tex=proposals/170-a-rank4-general-symbol-product-control/appH-spliced-r2.tex --probe "Remainder bounds for products of general symbols" --probe "number of states in the window" --probe "derivatives along the fields"` | `CERT PASS` |

`make170_r2.py` is a copy of `make170.py` (r1, `0eaaec29`, left untouched). It changes the r1 to r2 file names and adds five required tokens: `\mapsto`, `\int`, `\Psi`, `Schwartz space` and `fields \(D_k\)`. `diff make170.py make170_r2.py` shows only those lines.

Artifact hashes:
- `payload_src_r2.tex`: `037edd911c7d555888da51309f449040c24daabf`, 6,703 B;
- `payload-r2.bin`: `36c444d63fecae5360d188daf2860cb8d6e6b135`;
- `appH-spliced-r2.tex`: `a7e7a5a1ee3777358086a5b4c982d2628f504f04`.

Saved outputs: `derive170_r2.out`, `make170_r2.out`, `cert170-r2.out`. The r1 outputs are kept.

Kit lines (from `make170_r2.out` and `cert170-r2.out`):

    payload guards: CLEAN
    CTRL-FIRED x 23 kit controls (bom, bare-lf, bare-cr, control-byte, double-blank, trailing-ws, label, display-balance,
      inline-balance, brace-balance, long-inline, non-ascii, start, closer, closer-count, closure-claim, process-language,
      cite, new-label, escape-tail, inline-split, double-backslash-cmd, orphan-name); CTRL-DEAD: none
    escape-survival: CLEAN / CTRL-FIRED escape-survival (\varepsilon -> \x0barepsilon control)
    required-tokens: CLEAN / CTRL-FIRED required-tokens ; CTRL-FIRED no-ref guard   (26 CTRL-FIRED lines total)
    PRE   sha1 8aae9bd8a8320d2906c250e60242f121a6db621a  1049262 B
    INS   sha1 36c444d63fecae5360d188daf2860cb8d6e6b135  6755 B  CRLF=51
    POST  sha1 a7e7a5a1ee3777358086a5b4c982d2628f504f04  1056017 B
    anchor PRE line 844, POST line 895 ; payload POST lines 844-894 ; POST recomputed by slicing: OK
    CERT: pdflatex; bibtex; pdflatex; pdflatex rc=[0,0,0,0]; undefined citations 0, undefined references 0,
      multiply defined 0; Overfull hbox: total 0, > 2.0pt 0, max 0.000pt; 497 pages, 3603716 bytes;
      probes 1/1/1; git diff --check rc=0 (control FIRED); scratch trees removed; CERT PASS

Byte accounting: POST - PRE = 1,056,017 - 1,049,262 = 6,755 = INS. `payload_src_r2.tex` has 6,703 B and 50 LF lines. The CRLF conversion adds 50 B, and the trailing blank CRLF adds 2 B, giving 6,755 B.

**Right-margin scan.** 0 Overfull boxes in the whole spliced build. The new inline Fourier-transform formula, F1, passed the kit's long-inline guard. The `K_N` formula is a display.

## Decisions Taken

- **D1-D5** are unchanged from r1: the Fourier/twisted-convolution route, C8 bundled, a payload shipped, D-transcription beyond first order deferred, and bounds stated for every Weyl pair without selecting one.
- **D6 (optional finding 4).**
  - Applied: the `K_N` display, the Schwartz-space remark, and the rename of the diagonal matrix `T` to `R`. All three are short, add clarity and cost nothing in margin; the cert confirms 0 Overfull boxes.
  - Rejected: renaming the truncation order `N` (churn across about ten sites; `N_k` always carries an index) and changing the closer (it matches integrated precedent).
- **D7 (how the r2 text was derived).** It was generated mechanically by exactly-once hunks from the hash-pinned r1 source, rather than hand-edited. This keeps the r1 to r2 diff auditable and protects backslashes; the r1 command names are a subset of the r2 command names.

## Milestone assessment

Routine, with a substantive sub-lemma, as in r1. No MILESTONE trigger applies.

## Status-label recommendation

The critical path at the full-GR / matrix-derived scope, per ch17 and the problem-ledger appendix, is A, B, C, D1, E, F, G-derived and N. **No label changes.** Problem A stays OPEN / CRITICAL PATH for the matrix-derived label / PROGRAMME CONDITIONAL.

## Author decision needed

None.

## Remaining open step

This is unchanged from r1:
1. C11: HS control of the chart-vs-frozen gap for general symbols, via the telescoping identity of appH L662-666 together with this lemma. The flat-chart Moyal product there acts on Schwartz functions, so the lemma's hypotheses apply directly.
2. Explicit higher-order D-transcription constants on coordinate windows.
3. C9.
4. The continuum limit.
5. The `(alpha,n)` / ordering / `kappa` selection.
6. The error-controlled identification with `H_D` or `U_ent` for the general non-quadratic matrix model.

## Special instructions for the gatekeeper

- **Verify the hunk list.** Run `derive170_r2.py`, then `diff` the LF-normalised `payload_src_r1.tex` against `payload_src_r2.tex`. Exactly the nine hunks above should appear.
- **Confirm the required replacements.** Findings 1-3 are applied verbatim from the review-r1 "Corrected snippet".
- **Check the `K_N` display.** It should equal review-r1's re-derived form. Its norms are the `||.||_A` of F1 and `L^2`, both in the Euclidean coordinates of `R^4`.
- **Check the rename.** `R` should be the only symbol renamed, and it should not clash with appH L640-851. `\mathbb R^4` is a distinct glyph.
- **Unchanged items.** The math scripts are hash-identical to r1, so a re-run is optional. The PRE pin is unchanged.
- **Must not be asserted** (as in r1): any closure; identification with `H_D` or `U_ent`; any selection; control of frozen products; higher-order D-transcription constants.
