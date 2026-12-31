# Proposal 341-a-second-order-operator-identity, round 1

## Result

The operator-level second-order identity for the Darboux-class Presentation-A lift is
derived, bounded. Consuming the corpus structural operator identity
`J^X_mu - J'_mu = (J-M)_{sigma^mu}` (appH L2282-2287, read with the replica-data
definition of `(J-M)_f` at L2474-2477) and the integrated 340 second-order symbol
`sigma^mu = y^mu + eps (theta_0 b)^mu + eps^2 h^mu + O(eps^3)`, linearity in the symbol
and `(J-M)_{y^mu} = 0` give the derived operator identity

`J^X_mu - J'_mu = eps (J-M)_{(theta_0 b)^mu} + eps^2 (J-M)_{h^mu} + O(eps^3)`.

In the recomputed degree regime `deg A <= 3, deg G <= 3, deg A + deg G <= 5` (sufficient;
the `eps^2` remainder alone needs only `deg A + deg G <= 5` and `deg G <= 3`, from the
corrected 340 bound `max(deg A + deg G - 2, 2 deg G - 3) <= 3`) both remainders equal the
corpus differential operator `-(1/8) theta_0^{alpha beta} theta_0^{gamma delta}
(partials_alpha partials_gamma f) partials_beta partials_delta` with `f = (theta_0 b)^mu`
and `f = h^mu`. The parity mechanism behind the even-order structure (the n-th Moyal term
of `phi star f` equals `(-1)^n` times the n-th term of `f star phi`, so only even orders
contribute to `(J-M)_f`) is derived and verified symbolically. The regime is verified on
the full 2D grid (all 15 pairs with `deg A <= 3, deg G <= 3, deg A + deg G <= 5`) and on
six 4D profiles; the boundaries are verified by explicit teeth: `(4,1)` the eps part is
not exact (`T_4 = 1/4`), `(3,3)` the eps^2 part is not exact (`T_4 = -9/4`), `(1,4)` the
w-branch attains `deg h = 5` (`T_4 = 3 y_0 / 2 != 0`); a `(3,3)` profile outside the
regime is exact by cancellation (the regime is sufficient, not necessary). At order eps
the identity reproduces the first-order records (L2656-2657, L2666).

No closure: the cut, the momenta, the state and the centre are not extended beyond first
order; no Presentation-A algebra beyond first order in the background gradient is
constructed; Assumption `ass:dictionary` is not derived. Problem A stays OPEN, CRITICAL
PATH for the matrix-derived label, and its completion PROGRAMME CONDITIONAL.

## Target and status

- **Edge** (reports/graph/frontier.yaml): `A.beyond-first-order-algebra-all-orders`,
  chain-4 head (rank_post340 = 1), status attempted-open. Prior attempts on this edge:
  339 (bounded positive, by-slug) and 340 (integrated, ledger ordinal 237). Named next
  step (gatekeeper 340 review-r2, avenue 1, ranked most promising), verbatim: "turn the
  derived symbol into a derived operator identity at second order in eps, e.g. an operator
  conjugation identity of the form J-prime_mu = sigma^mu(J^Y), using the corpus operator
  records at appH L2283-2287 and L2474-2477, and recomputing the degree regime from the
  corrected 340 bound max(deg A + deg G - 2, 2 deg G - 3)."
- **Problem A** (problem-ledger appendix, appH L12-24): "Status: OPEN. Priority: CRITICAL
  PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL."
- **Original target** (Problem A item of Section `sec:ch17-done`; Missing-step paragraph,
  appH L3782-3812): either route (a) a derivation of Assumption `ass:dictionary` from the
  matrix model, or (b) a re-derivation of the critical-path chains without it; for the
  chains using the Presentation-A algebra of Definition `def:rhoD`, route (b) includes two
  sub-problems: constructing that algebra on nonconstant backgrounds "with its slice,
  canonical momenta, state and centre", and an error-controlled identification with the
  modular Hamiltonian or mutual-information functional. L3799-3801: "Neither sub-problem
  is part of the statement of Assumption~\ref{ass:dictionary}, and the two do not meet the
  item by themselves."
- **This package's place**: it executes avenue 1 (the operator-level second-order step),
  the first derivation-grade output on route (b) sub-problem 1 beyond 340's symbol datum.
  It is a derived sub-lemma inside an OPEN critical-path problem: PROGRAMME-CONDITIONAL,
  not a closure.
- **Dependencies**: 340's symbol `h` (integrated, ordinal 237; the present package
  re-verifies it by two independent routes); the Jordan-cut structural identity
  (L2282-2292, established there); the replica-data `(J-M)_f` records (L2463,
  L2474-2477, established there); the first-order records (L2650, L2656-2657, L2666).
- **Critical-path set** (ch17-agenda L720-752): A, B, C, D1, E, F, G-derived, N; H, I, J
  optional. Unchanged by this package.

## Source reading

Digest + targeted reads. `scratch/digest.md` (compact digest; `DIGEST CURRENT` at
dispatch; `dirty-chapters: yes`, expected: accepted integrations await the author's
commit). Targeted reads in the working tree: appH L12-24 (Problem A ledger label);
L2223-2297 (Jordan-cut paragraph; structural identity L2282-2292); L2448-2478
(replica-data paragraph; exact identities L2463, `(J-M)_f` definition and closed form
L2474-2477); L2627-2674 (Weyl functional calculus paragraph; first-order symbol L2650,
operator records L2656-2657, difference L2666); L3557-3634 (Darboux-class lift);
L3636-3700 (orbit covariance); L3702-3780 (integrated 340 paragraph); L3782-3812
(Missing step); ch17-agenda L680-768 (critical-path criterion); frontier.yaml (edge
record + chain-4 queue); ledger.md ## 340 record (ranked avenues); proposals/340's
proposal-r2.md and review-r2.md; reports/sme-scout-20261229-1113.md (triage only);
scripts/payload_kit.py. No full scan: this package changes no definition, assumption,
scope statement or status passage (it adds one bounded derivation paragraph), so
protocol 3(c) does not fire.

## Research and reasoning

Conventions as in verify_340_r2.py: 2D model `theta^{01} = +1` (corpus `y^1 <-> y0`,
`y^2 <-> y1`); 4D model `theta^{01} = theta^{23} = +1`; Moyal product
`f star g = sum_n (i/2)^n/n! theta^{a1 b1}...theta^{an bn} (d_a...f)(d_b...g)`, exact for
polynomials; `E = exp_star(i eps G)`; Y-chart symbol `sigma = E^{-1} star X star E`.

1. **Corpus records consumed (established there, not re-derived).** L2282-2287: for the
   symbol `sigma^mu` of `X^mu` in the Weyl calculus of the selected `Y`, the operators
   `J'_mu = sigma^mu(J^Y)` commute; `J^X_mu - J'_mu` annihilates the images of affine
   functions; for `deg sigma <= 2` the difference is `-(1/8) theta_0 theta_0
   (dd sigma) dd` exactly, "while in general this is the first term of its Moyal
   expansion". L2474-2477: `(J-M)_f` is the sum of the even terms of order at least two
   of the Moyal expansion; it vanishes for affine `f`; for `deg f <= 3` it is exactly
   `-(1/8) theta_0^{alpha beta} theta_0^{gamma delta} (partial_alpha partial_gamma f)
   partial_beta partial_delta`. Read together, as the 340 review directs, these give the
   structural operator identity `J^X_mu - J'_mu = (J-M)_{sigma^mu}`. Note the two degree
   hypotheses: L2285 states `deg sigma <= 2` (the conservative Jordan-cut sub-case) and
   L2476 states `deg f <= 3` (the sharper replica-data record); the payload uses the
   sharper record and the two are consistent (the `<= 2` case is a sub-case).

2. **Parity mechanism (new; established).** For the n-th Moyal term
   `T_n(f,g) = (1/n!)(i/2)^n theta^{a1 b1}...theta^{an bn} (d^a f)(d^b g)`, swapping each
   pair `(a_k, b_k) -> (b_k, a_k)` gives `T_n(g,f) = (-1)^n T_n(f,g)` (n sign flips from
   `theta^{ba} = -theta^{ab}`; the function product commutes). Hence the n-th term of
   `J_f phi = (1/2)(f star phi + phi star f)` is `((1 + (-1)^n)/2) T_n(f,phi)`: it vanishes
   for odd n and equals `T_n(f,phi)` for even n; with the n = 0 term cancelling against
   `M_f phi = f phi`, `(J-M)_f = sum_{n even >= 2} T_n(f,·)`. `T_2(f,phi)` is the corpus
   closed form with the crossed pairing (each theta pairs one index of f with one of phi;
   the uncrossed contraction `theta^{ab} partial_a partial_b f` vanishes by antisymmetry
   and is NOT the record). For `deg f <= 3`, `T_4` needs `partial^4 f = 0`, so
   `(J-M)_f = T_2` exactly. Verified symbolically (checks A1-A5), including the deg-4
   tooth: for `f = y_0^2 y_1^2 + y_0^4`, `phi = y_0^2 y_1^2`, `(J-M)_f - closed =
   T_4 = 1/4 != 0`.

3. **Second-order symbol (340 input; re-verified by two independent routes).** Direct
   star-series route: `sigma = E^{-1} star X star E` with `E = exp_star(i eps G)` and
   `E^{-1} = exp_star(-i eps G)` truncated at eps^2; `E^{-1} star E = 1 + O(eps^3)` is
   checked (B3). Conjugation-flow route: `F = E^{-1} star (.) star E` satisfies
   `dF/deps = -i[G,F]_star`, `F_0 = id`, `F_n = (-i/n)[G,F_{n-1}]_star`, and
   `sigma = F[x + eps theta_0 A] = F[x] + eps F[theta_0 A]` gives
   `sigma_n = F_n[x^mu] + F_{n-1}[(theta_0 A)^mu]`. Both routes give `sigma_0 = y^mu`,
   `sigma_1 = (theta_0 b)^mu` (via the exact identity `[x^mu,G]_star = i(theta_0 dG)^mu`,
   L2463, checked in B1), `sigma_2 = h^mu = i theta_0^{mu alpha}[A_alpha,G]_star
   - (i/2)[w^mu,G]_star` (B2a/B2b; the two routes agree coefficient by coefficient).
   Ordering tooth (B4): the opposite ordering `E star X star E^{-1}` gives
   `sigma_1 = (theta_0(A + dG))^mu != (theta_0 b)^mu`, contradicting the corpus
   first-order record L2650; the corpus ordering is pinned. A hand-arithmetic caution
   recorded for the gatekeeper: the star commutator doubles the odd Moyal terms
   (`[f,g]_star = 2 sum_{n odd} T_n(f,g)`); two of my hand computations dropped this
   factor and disagreed with the script until the two-route agreement settled it.

4. **Operator-identity assembly (new; established).** `(J-M)_f` is linear in `f` and
   `(J-M)_{y^mu} = 0` (y affine, L2474), so
   `(J-M)_{sigma(eps)} = eps (J-M)_{(theta_0 b)} + eps^2 (J-M)_h + O(eps^3)` (the
   `O(eps^3)` symbol remainder maps to `O(eps^3)` by linearity). With the structural
   identity: `J^X_mu - J'_mu = eps (J-M)_{(theta_0 b)^mu} + eps^2 (J-M)_{h^mu}
   + O(eps^3)` (checks C1, C2). The script verifies the symbol-level chain; the operator
   assembly is the corpus structural identity applied to the verified symbol data.

5. **Regime recomputation (new; established).** The `eps^2` remainder is exact when
   `deg h <= 3`; the corrected 340 bound gives `deg h <= max(deg A + deg G - 2,
   2 deg G - 3) <= 3  <=>  deg A + deg G <= 5 and deg G <= 3`. The eps remainder is exact
   when `deg(theta_0 b) = deg b = max(deg A, deg G - 1) <= 3  <=>  deg A <= 3 and
   deg G <= 4`. The full displayed identity: `deg A <= 3, deg G <= 3, deg A + deg G <= 5`.
   This replaces the withdrawn 340 round-1 number (`deg A + deg G <= 5` alone, withdrawn
   in 340 r2 finding B2) with the conjunction; the boundary case `(4,1)` separates the two
   regimes (eps^2 exact, eps not). Verified on the full 2D grid (all 15 pairs) and six 4D
   pairs (C3, C4), with the degrees of `(theta_0 b)^mu` and `h^mu` printed per profile.

6. **Non-exactness outside the regime (new; established; explicit teeth).** 2D,
   `theta^{01} = 1`, `phi = y_0^2 y_1^2`:
   - `(4,1)`: `A = (0, y_0^2 y_1^2)`, `G = y_0`: `(theta_0 b)^0 = y_0^2 y_1^2` (deg 4),
     `h^0 = 2 y_0^2 y_1` (deg 3, eps^2 exact); `jm - closed = T_4 = 1/4 != 0` (C5).
   - `(3,3)`: `A = (0, y_0^3)`, `G = y_1^3`: `h^0 = -9 y_0^2 y_1^2 + 3/2` (deg 4), eps
     part exact; `jm - closed = T_4 = -9/4 != 0` (C6).
   - `(1,4)`: `A = (0, y_0)`, `G = y_0^2 y_1^2`: `h^0 = 2 y_0^3 y_1^2 - 2 y_0^2 y_1 + y_0`
     (deg 5, the w-branch bound `2 deg G - 3 = 5` attained), eps part exact;
     `jm - closed = T_4 = 3 y_0 / 2 != 0` (C7).
   - Sufficiency-not-necessity witness: `(3,3)`, `A = (y_1^3, y_0)`, `G = y_1^3` (outside
     the regime, sum 6 > 5) has `deg h <= 2` by cancellation and the identity is exact
     (C8). The regime is a sufficient condition from the degree bounds, not a sharp one.
   - h-formula teeth (C10): flipping the sign of the w-term or doubling its factor gives a
     different `h`, so the formula's sign and factor are pinned by the conjugation
     computation.

7. **First-order consistency (established).** `jm(theta_0 A) - jm(theta_0 b) =
   jm(theta_0 dG)` (linearity of `(J-M)` in the symbol) reproduces the difference of the
   two first-order records L2656-2657 (`J^X` and `J'_G` share `M_{x+eps theta_0 A}` and
   differ by `eps (J-M)_{theta_0 b}`), and the O(eps) term of the new identity equals that
   first-order difference (D1, D2; 4D symbol record in D3).

8. **Literature.** The latest SME scout (reports/sme-scout-20261229-1113.md) was weighed
   as triage only: none of its routes (C_2 spectral bound via arXiv:2609.10840, four-leg
   reflected form, IKKT constraints, implementability) reaches this corpus-internal
   operator step. The package stays corpus-internal; no new citations are introduced and
   no number appears that is not in the repository or computed by the saved scripts.

## Claim classification

| # | Claim | Class |
|---|-------|-------|
| C1 | Structural operator identity `J^X_mu - J'_mu = (J-M)_{sigma^mu}` (L2282-2287 read with L2474-2477) | established (corpus record, consumed; not re-derived here) |
| C2 | Parity mechanism: `(J-M)_f = sum_{n even >= 2} T_n(f,·)`; `T_2` = corpus closed form (crossed pairing); exact for `deg f <= 3`; `T_4` the next term | established (new derivation; verified A1-A5) |
| C3 | Second-order symbol `sigma^mu = y^mu + eps(theta_0 b)^mu + eps^2 h^mu + O(eps^3)` with `h^mu = i theta_0^{mu alpha}[A_alpha,G]_star - (i/2)[w^mu,G]_star` | established (340 integrated; re-verified by two independent routes, B2a/B2b/B3) |
| C4 | Second-order operator identity `J^X_mu - J'_mu = eps(J-M)_{(theta_0 b)^mu} + eps^2(J-M)_{h^mu} + O(eps^3)` | established (new assembly from C1 + C3 + linearity; symbol-level chain verified C1/C2) |
| C5 | Degree regime: full identity `deg A <= 3, deg G <= 3, deg A+deg G <= 5`; eps^2 alone `deg A+deg G <= 5 and deg G <= 3`; sufficient, not necessary | established (degree-bound derivation; verified C3/C4 grid + C8 witness) |
| C6 | Outside the regime the closed form is not exact in general (`T_4` survives) | established (explicit teeth C5/C6/C7) |
| C7 | O(eps) consistency with the first-order records L2656-2657/L2666 | established (D1-D3) |
| C8 | Exactness on polynomial symbols (every Moyal term finite) | established |
| C9 | Extension of the cut, momenta, state, centre beyond first order; algebra beyond first order; `ass:dictionary` | unresolved (open steps; see Remaining open step) |

## Proposed changes

One file: `chapters/appH-microscopic-proofs.tex`. One insertion; no deletion, no
replacement, no stale passage elsewhere (the 340 scope sentence "The operator identity
`J'_mu = sigma^mu(J^Y)` carries the Moyal remainder `(J-M)_f` ... exact for a symbol of
degree at most 3, and `h^mu` has degree at most `max(...)`" remains true: the new
paragraph realizes it and refines the regime; the Missing-step paragraph remains accurate:
route (b) sub-problem 1 is still not constructed).

**Anchor** (verified unique in PRE, occurrence count 1, at PRE line 3782, preceded by a
CRLF blank line; the stem alone occurs twice, at L3782 and L3843, hence the two-line
anchor):

```
\paragraph{Missing step.}
Either route of the Problem~A item of Section~\ref{sec:ch17-done}:
```

**Insertion**: `payload_src_341_r1.tex` (3,667 B on disk, CRLF; 3,671 B as the kit-normalized
payload, sha1 `d06dd6c9c21f9753c92adc984a8f7c77ec6aed04`) is spliced immediately BEFORE
the anchor, so
the payload occupies POST lines 3782-3842 and the anchor moves to POST line 3843. The
payload ends with the closer sentence + blank line, preserving the blank-line join into
"Missing step.". Full payload source:

```latex
\paragraph{The operator identity of the dressed coordinate at second order (derived; bounded).}
Keep the notation of the paragraph on the second-order symbol remainder of the Darboux-class
lift: \(X^\mu=x^\mu+\epsilon\theta_0^{\mu\alpha}A_\alpha\), the selected tuple
\(Y=e^{\mathrm i\epsilon G}xe^{-\mathrm i\epsilon G}\), \(b=A-\partial G\),
\(w^\mu=(\theta_0\partial G)^\mu\), and the symbol \(\sigma^\mu\) of \(X^\mu\) in the Weyl
calculus of \(Y\), expanded to second order as
\(\sigma^\mu=y^\mu+\epsilon(\theta_0b)^\mu+\epsilon^2h^\mu+O(\epsilon^3)\).
Let \((\mathcal J-\mathcal M)_f\) be the sum of the even terms of order at least two of the
Moyal expansion, as recorded in the paragraph on the replica data, and let
\(J'_\mu=\sigma^\mu(J^Y)\) be the dressed operator of the Jordan-cut paragraph. The
structural operator identity recorded there,
\[
  J^X_\mu-J'_\mu=(\mathcal J-\mathcal M)_{\sigma^\mu},
\]
is exact, and the replica-data record gives the closed form
\[
  (\mathcal J-\mathcal M)_f=
  -\tfrac18\,\theta_0^{\alpha\beta}\theta_0^{\gamma\delta}\,
  (\partial_\alpha\partial_\gamma f)\,\partial_\beta\partial_\delta
\]
exactly for \(f\) of degree at most \(3\); in general the closed form is only the first
term of the full even-order sum, which contains only even orders because the \(n\)-th Moyal
term of \(\phi\star f\) is \((-1)^n\) times the \(n\)-th term of \(f\star\phi\).
By linearity in the symbol and \((\mathcal J-\mathcal M)_{y^\mu}=0\), the second-order
symbol expansion gives the operator identity
\[
  J^X_\mu-J'_\mu
  =\epsilon\,(\mathcal J-\mathcal M)_{(\theta_0b)^\mu}
   +\epsilon^2\,(\mathcal J-\mathcal M)_{h^\mu}+O(\epsilon^3),
\]
and in the degree regime \(\deg A\le3\), \(\deg G\le3\), \(\deg A+\deg G\le5\) both
remainders are the displayed operator with \(f=(\theta_0b)^\mu\) and \(f=h^\mu\):
\[
  J^X_\mu-J'_\mu
  =-\frac{\epsilon}{8}\,\theta_0^{\alpha\beta}\theta_0^{\gamma\delta}\,
   \bigl(\partial_\alpha\partial_\gamma(\theta_0b)^\mu\bigr)\partial_\beta\partial_\delta
   -\frac{\epsilon^2}{8}\,\theta_0^{\alpha\beta}\theta_0^{\gamma\delta}\,
   \bigl(\partial_\alpha\partial_\gamma h^\mu\bigr)\partial_\beta\partial_\delta
  +O(\epsilon^3).
\]
The regime for the \(\epsilon^2\) remainder alone is
\(\max(\deg A+\deg G-2,\ 2\deg G-3)\le3\), that is \(\deg A+\deg G\le5\) and
\(\deg G\le3\); the full displayed identity requires in addition \(\deg A\le3\), from the
degree of \((\theta_0b)^\mu\). The regime is sufficient but not necessary, and outside it
the closed form is not exact in general: the next even term, which pairs the fourth
derivatives of the symbol, is not zero in general. At order \(\epsilon\) the identity
reduces to the first-order difference recorded in the paragraph on the Weyl functional
calculus of the Jordan operators, where \(J^X\) and \(J'_G\) share the term
\(\mathcal M_{x+\epsilon\theta_0A}\) and differ by
\(\epsilon\,(\mathcal J-\mathcal M)_{\theta_0b}\), so the identity is consistent with the
first-order construction.

These are operator identities for the dressed coordinate of the Darboux-class lift, exact
on polynomial symbols, where every Moyal term is finite. The cut, the momenta, the state
and the centre are not extended beyond first order by this computation; the
Presentation-A algebra of Definition~\ref{def:rhoD} is not constructed beyond first order
in the background gradient, Assumption~\ref{ass:dictionary} is not derived, and this step
closes nothing in Problem~A.
This operator determination leaves Problem~A OPEN, CRITICAL PATH for the matrix-derived
label, and its completion PROGRAMME CONDITIONAL.
```

**Splice accounting** (POST recomputed independently by slicing; `len(POST) =
len(PRE) + len(INS)` exactly):

```
PRE   sha1 cc74e9944073b8fec6b2aa48bd0888b09c5d2a3d  1832117 B
INS   sha1 d06dd6c9c21f9753c92adc984a8f7c77ec6aed04  3671 B  CRLF=61
POST  sha1 acc516e794a51139d61d240848982612eb60e75d  1835788 B
anchor PRE line 3782, POST line 3843
payload POST lines 3782-3842
```

Labels: `\ref{def:rhoD}` and `\ref{ass:dictionary}` verified against the chapter label
set (both used by the integrated 340 paragraph). No new labels, no `\cite`, no bib change.
The closer is distinct from the two preceding closers (orbit covariance: "Problem~A
remains OPEN; its completion remains PROGRAMME CONDITIONAL."; 340: "This determination
leaves Problem~A OPEN and its completion PROGRAMME CONDITIONAL.") per the M4 rendered-twin
convention: it adds the CRITICAL PATH label and restructures the sentence.

## Verification scripts

All under `proposals/341-a-second-order-operator-identity/`. Reproduction pack (run from
the repository root; allow 600 s for the sympy run):

1. `python -I proposals/341-a-second-order-operator-identity/verify_341_r1.py`
   - Expected invariant output: final line `ALL CHECKS PASSED (383)` with exit 0 (the
     first run before the C6 tooth fix had 381 pass + 2 fail, both from a tooth placed in
     the wrong h-component; the fixed run passes all 383).
   - Key invariant values to spot-check: A5b `T_4 = 1/4`; C5c `jm-closed = 1/4`; C6c
     `jm-closed = -9/4`; C7c `jm-closed = 3*y0/2`; C8 witness `deg h <= 2` and exact;
     B2a/B2b two-route agreement on all representative profiles; C3 grid degrees `<= 3`
     for all 15 pairs; C4 4D profiles exact.
   - Saved: `output_verify_341_r1.txt`.
2. `python -I proposals/341-a-second-order-operator-identity/make_payload_341_r1.py`
   - Expected: `SELFTEST PASS (23 positive controls fired; ...)`; `PRE sha1
     cc74e9944073b8fec6b2aa48bd0888b09c5d2a3d  1832117 B  -- pin OK`; `escape-survival:
     OK`; `payload guards: CLEAN`; 22 `CTRL-* FIRED` lines (all positive controls);
     `POST sha1 acc516e794a51139d61d240848982612eb60e75d  1835788 B`; `GENERATE OK`.
   - Saved: `output_payload_341_r1.txt`. Writes `appH-spliced-341-r1.tex` for the cert.
3. Compile certificate (scratch outside the repository):
   `python -I scripts/payload_kit.py cert C:/Users/redgi/AppData/Local/Temp/namcg-cert-341-r1 chapters/appH-microscopic-proofs.tex=proposals/341-a-second-order-operator-identity/appH-spliced-341-r1.tex --probe "operator identity of the dressed coordinate at second order" --probe "This operator determination leaves Problem"`
   - Expected: `CERT PASS`; sequence rc=[0,0,0,0]; undefined citations 0, undefined
     references 0, multiply defined 0; `Overfull hbox: total 1, > 2.0pt 0, max 0.245pt`
     (no box above the 2pt fail threshold; the single 0.245pt box is below threshold and
     pre-existing); both probes found (count 1 each); throwaway-repo `git diff --check`
     rc=0 with the injected trailing-space control FIRED.
   - Saved: `output_cert_341_r1.txt`.

Kit paste lines (from the saved outputs): `payload guards: CLEAN`; `CTRL-FIRED` x22
(bom, bare-lf, bare-cr, control-byte, double-blank, trailing-ws, label:no-such-label-kit,
display-balance, inline-balance, brace-balance, long-inline, non-ascii, start, closer,
closer-count, closure-claim, process-language, new-label, escape-tail, inline-split,
double-backslash-cmd, orphan-name); PRE/INS/POST lines above; `CERT PASS`.

The right-margin discipline: the payload's longest inline math body is 70 bytes (< 90);
the certificate reports no Overfull hbox above 2pt.

## Decisions Taken

- **D1 (route).** Execute avenue 1 of the 340 review (operator-level second order), the
  ranked most-promising positive-aimed route on the chain-4 head edge. Rejected
  alternatives: avenue 2 (O(eps^3) symbol + momenta/state) and avenues 4/5 (second-order
  cut; momenta/state/centre) are downstream of this step or independent; avenue 3
  (orbit-covariance/centre chain) does not advance the operator identity. The structural
  identity is consumed as a corpus record rather than re-deriving the Weyl-map
  intertwiner from the matrix model: that intertwiner is established in the Jordan-cut
  paragraph (L2282-2292) and re-deriving it here would duplicate an established record
  without moving the missing step.
- **D2 (regime statement).** State the full-identity regime as the conjunction
  `deg A <= 3, deg G <= 3, deg A + deg G <= 5` and the eps^2-alone regime separately as
  `deg A + deg G <= 5 and deg G <= 3`, replacing the withdrawn 340 r1 number. Rejected
  alternative: quoting only the bound `max(deg A + deg G - 2, 2 deg G - 3) <= 3` without
  expanding it - the conjunction is what the boundary teeth (C5/C6/C7) actually test.
- **D3 (sufficiency).** Include "sufficient but not necessary" with the C8 witness, so
  the manuscript does not imply the regime is sharp. Rejected alternative: silent
  presentation of the regime as exact - contradicted by the witness.
- **D4 (closer distinctness).** The closer adds the CRITICAL PATH label and restructures
  the sentence, per the M4 rendered-twin convention against the two preceding closers.
- **D5 (conventions).** 2D `theta^{01} = 1` and 4D `theta^{01} = theta^{23} = 1` models,
  corpus `y^1 <-> y0`, `y^2 <-> y1`, following verify_340_r2.py, so the gatekeeper can
  cross-check against the 340 pack.
- **D6 (tooth fix).** The first verification run failed C6b/C6c because the (3,3) tooth
  profile `A6 = (y_0^3, 0)` placed the commutator in `h^1`, leaving `h^0 = 0`; fixed to
  `A6 = (0, y_0^3)`, which the two-route agreement (`h_formula == sigma_direct`, both
  giving `h^0 = -9 y_0^2 y_1^2 + 3/2`) confirms. The saved output is from the fixed run.
  This was a test-profile placement bug, not a mathematics error; the h-formula itself was
  confirmed correct by the two-route agreement on the C7 profile as well.
- **D7 (no new citations).** The SME scout offers no route to this corpus-internal step;
  the package introduces no bibliography entries.
- **D8 (anchor).** Two-line anchor (stem + first body line) because the stem
  `\paragraph{Missing step.}` occurs twice (L3782, L3843); the two-line anchor is unique
  (count 1) and preceded by a CRLF blank line, matching the 340 splice style.

## Milestone assessment

Routine. No MILESTONE.md trigger fires: trigger 1 requires deriving an important remaining
step of a Chapter 17 problem - this package derives a bounded sub-lemma (the
operator-level dressed coordinate at second order plus the recomputed regime), while the
remaining steps of route (b) sub-problem 1 (second-order slice, momenta, state, centre;
the identification sub-problem) and route (a) stay open; trigger 2 (no-go) does not apply;
trigger 3 (merged claim wrong) does not apply - the 340 bound was already corrected in
340 r2 and integrated, and this package consumes it; triggers 4/5 (status or core change)
do not apply. The gatekeeper may weigh the operator-level assembly above 340 (which was
symbol-level); I do not inflate it to a milestone claim.

## Status-label recommendation

None. Problem A remains OPEN, CRITICAL PATH for the matrix-derived label, and its
completion PROGRAMME CONDITIONAL (appH L12-24). The critical-path set (A, B, C, D1, E, F,
G-derived, N per ch17-agenda L720-752) is unchanged. No label, priority or completion
classification is proposed.

## Author decision needed

None.

## Remaining open step

To close route (b) sub-problem 1 of the Missing-step item (constructing the
Presentation-A algebra on nonconstant backgrounds "with its slice, canonical momenta,
state and centre"), after this package supplies the operator-level dressed coordinate at
second order:

1. **Second-order cut** (340 avenue 4): the relabelling of the region by `sigma^{-1}` at
   second order and the cut `1_{sigma^{-1}(R)}(J^Y)`, consuming the operator identity
   derived here.
2. **Second-order momenta, state and centre**, and gauge covariance (340 avenue 5).
3. **O(eps^3) symbol** and the momentum/state data (340 avenue 2).
4. **The identification sub-problem** (error-controlled identification with `H_D` or
   `U_ent`), or route (a) (derivation of `ass:dictionary` from the matrix model).

This package closes none of these; it is the input that steps 1 and 2 consume.

## Special instructions for the gatekeeper

- **Scope limits.** The structural identity `J^X - J' = (J-M)_sigma` is consumed as a
  corpus record (L2282-2287 read with L2474-2477), not re-derived. Check that the
  consumption is faithful: in particular that "in general this is the first term of its
  Moyal expansion" (L2287) together with the even-order definition (L2474) licenses the
  equality, and that the degree hypotheses `deg <= 2` (L2285) vs `deg <= 3` (L2476) are
  handled by using the sharper record (the `<= 2` case is a sub-case, not a conflict).
- **What the script verifies.** The symbol-level chain only: the sigma coefficients (two
  routes), the parity/even-order structure, the regime grid, the teeth, and the
  first-order consistency. The operator assembly is linearity over the verified symbol
  data; the script does not re-derive the Weyl-map intertwiner. Do not read it as
  establishing the operator dictionary anew.
- **Regime is sufficient, not necessary** (witness C8). Do not let the integrated text
  imply sharpness.
- **Crossed pairing.** `T_2` and the closed form use the crossed pairing (each theta
  pairs one index of f with one of phi); the uncrossed contraction vanishes by
  antisymmetry and is not the record. Check A3 pins this against the series definition.
- **Re-run commands and invariants** are in the Verification scripts section; the sympy
  run takes a few minutes (allow 600 s). Teeth values: 1/4 (A5, C5), -9/4 (C6), 3*y0/2
  (C7).
- **PRE pin.** The generator pins appH by sha1 `cc74e9944073b8fec6b2aa48bd0888b09c5d2a3d`
  (1,832,117 B); if another chain integrates before this one, the pin fails loudly and the
  anchor must be re-verified against the new tree.
- **What must not be asserted:** closure of Problem A; extension of the cut, momenta,
  state or centre beyond first order; construction of the Presentation-A algebra beyond
  first order; derivation of `ass:dictionary`; necessity or sharpness of the degree
  regime; any status or label change.
- **First-run disclosure:** the initial verification run had two FAILs (C6b/C6c) from the
  tooth-placement bug of D6; the fix was validated by the two-route agreement before the
  rerun. The saved `output_verify_341_r1.txt` is from the fixed run.