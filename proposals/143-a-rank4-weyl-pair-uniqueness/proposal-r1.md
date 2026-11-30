# Proposal 143-a-rank4-weyl-pair-uniqueness, round 1

## Result

On the exact `A_{4,12}` stationary point of the item-142 paragraph (appH L146-162), the Weyl pairs are classified. A Weyl pair here is a pair of canonical operators with two degrees of freedom in which every `X_k` is the Weyl quantization of a real polynomial of degree at most 2.
- **Not unique.** Besides the metaplectic conjugates of `(zeta,p)` there is an exact family `U_{alpha,n} = e^{i Lambda}`, with `Lambda = alpha ln|zeta| + n vartheta`, `alpha` real and `n` an integer. It gives `q = x + delta`, `delta = l(-alpha, n, 0, 0)`.
- **Exhaustive.** Every Weyl pair is `U_{alpha,n} M (zeta,p) M^{-1} U_{alpha,n}^{-1}` for a metaplectic `M`, with `(alpha, n)` unique.
- **Weyl map fixed through order Theta^2.** The quantization map `Q'` on Omega does not depend on `M`. The family members agree with `Q` exactly on every symbol of degree at most 2 in `(x_0, x_1)`, and they differ from `Q` only at order `l^3`. So the integrated `S` of item 142, and the whole order-Theta^2 part of the leaf star product, are fixed by the matrices once the "quadratic Weyl symbol" criterion is imposed.
- **Not fixed at order Theta^3.** There the maps differ by an explicit two-parameter family of equivalences, `-(l^3/12) Re[(alpha - i n)(d_0 - i d_1)^3]` on cubics. This is the non-covariance of the Weyl map under the background's own `(x_0, x_1)` translations, which `U_{alpha,n}` implements inside the operator algebra.

This answers the clause the integrated 142 text leaves open ("whether the constant-Theta pair ... is unique is not shown"). It is positive selection data on a noncentral background for the chart / Weyl-map residual of 106/107. It does not derive `ass:dictionary` and does not close Problem A.

## Target choice

**The dispatched edge, `A.map.rank4-fluctuation-dictionary-test`, cannot give derivation-grade data beyond A1, so I switched to `A.map.rank4-weyl-pair-uniqueness` (frontier rank 2).**
- The relation `[X_k, Q(f)] = i Q(Theta_kl d_l f)` holds exactly for every `f` and every `r` (A1/A7), because the `x_k` are quadratic. P1/P2 of this package reconfirm the ingredient.
- The "derived connection" for a scalar probe is the flat `d` of the x chart. A connection term appears only for fluctuations `X_k + Q(a_k)`. Those reproduce the 058 flat-class formula `i Theta d Phi + i Theta^{ab} d_a a_k d_b Phi + O(l^3)`, transplanted to the chart. That is a specialisation, not a new derivation.
- The kinetic-term half is answered in advance by the ch03 quadratic-transfer no-go (A3).
- The class is noncentral, not the commutative class of `ass:dictionary` (A2).
- So the edge's plausible outputs are a tautology, a specialisation, or a no-go that is already on record. Under the 2026-11-20 directive it is not the next package.

**Ranking of the other chain-4 candidates (derivation-first):**
1. `rank4-weyl-pair-uniqueness` (chosen).
   - It attacks a named not-shown clause on the page (appH L162).
   - It feeds the ch17 Problem A requirement "specify the Hilbert space, Weyl map ..." (ch17 L389-391) and the A.map residual "semiclassical chart/embedding data selecting a unique B2".
   - Every input is explicit, and both outcomes carry information: uniqueness selects the Weyl map, and a classified non-uniqueness says exactly to which order the matrices select it.
   - The outcome is positive through order Theta^2 and an exact classification at Theta^3.
2. `rank4-dictionary-free-cut`. This is the B-consumed object. Adversary X1 records that the `A_{4,12}` bivector pairs {0,1} with {2,3} and is not of the (12)(34) block form of the 141 radial class, so a cut on this background is not consumed by 141's Lemmas 1-2 without a further bridge. No passage on the page builds it, and it overlaps G.cut-pm. It ranks second.
3. `rank4-matrix-integral-selection`. This is the largest build. The trace is log-divergent and the spectrum continuous (A4), and a negative selection is plausible.
4. `rank4-theta23-invariants`. Its outcome is partly negative by construction (the linear-test value is a gauge). This package shows that the Theta^3 freedom of the Weyl map is a gauge family, which sharpens what an invariant there must be.

## Adversary tests

- **A1 (bracket is a tautology). Accepted; this is the reason for the switch.** This package does not claim the bracket relation as a test of `eq:dictionary`. It uses only the exact Moyal = Poisson property for quadratic symbols, and only inside the classification (bracket transfer). What can fail here, and does fail at Theta^3, is the uniqueness of the Weyl map.
- **A2 (class collision). Accepted.** The tested class is the noncentral Lie-type `A_{4,12}` background on L^2(R^2), not the commutative condensate of `ass:dictionary`. The payload states that it does not treat "the commutative condensate of Assumption~\ref{ass:dictionary}". Nothing is claimed about the Presentation-B vacuum.
- **A3 (quadratic-transfer no-go). Not engaged.** No kinetic term is generated or compared, and there is no comparator metric.
- **A4 (trace, domain, spectrum).**
  - No trace is used.
  - The function space is stated: smooth functions of compact support in `zeta != 0`, which `U_{alpha,n}` preserves. All identities hold there.
  - The self-adjoint identities `U^{-1} X_0 U = X_0 - l alpha` and `U^{-1} X_1 U = X_1 + l n` are equalities of generators of unitary groups: conjugating dilations by `|zeta|^{i alpha}` gives a phase `e^{-i alpha t}`, and `e^{i n vartheta}` acts on the rotation group in the same way. They therefore hold as self-adjoint operator equalities, not only on a core.
  - The order counting is the formal `l -> eps l` scaling at fixed x. No "slowly varying" statement is made, so the dilation-invariance hazard does not enter.
- **A5 (Phi undefined).** No Phi is used. The object is the quantization map `Q'(f) = W'(f o q)` on functions on Omega.
- **A6 (UV/IR, unitarity). Not engaged.** No loops, no interaction and no S-matrix are used. GomisMehen is not invoked.
- **A7 (regime framing). Agreed.** The classification and the `Q_{alpha,n} = Q` identities hold for all `r`. The only order statement is the formal `l^3` order of `Q_{alpha,n} - Q`.

## Target and status

- **Problem A ledger** (appH L16-20, verbatim): "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL."
- **ch17** L377-394 agrees: "OPEN; CRITICAL PATH for the matrix-derived label". The target there is `eq:dict-again`, with Hilbert space, Weyl map, continuum limit and per-order error. No discrepancy.
- **Gating.** ch17 L673-676: B and F are DERIVED only after A.
- **Missing step** (appH L164-171): the modular / MI identification for the general matrix model. It is untouched.
- **Dependencies:** the item-142 paragraph (background, chart, S), the 106 pullback class (L140) and the 107/108 statements (L142, L144).
- **Classification of this result:** PROGRAMME-CONDITIONAL. It is exact within the stated class, the selection criterion "quadratic Weyl symbols" is an input, and it is not a derivation of the target.

## Source reading

- Digest + targeted reads. `make_digest --check` printed DIGEST CURRENT, but the tree is dirty, so the check is vacuous and I read the working-tree files.
- appH re-hashed live: `3322fef563f10700472eb1b744383a8a743b02b5`, 946,040 B. This equals the pin given and the 142 POST.
- Read in full:
  - appH L13-171 (the whole of `sec:status-A`, including 058, 105-108, 142 and the Missing step);
  - ch03 L95-215 (`def:matrix-coords`, `eq:Smatrix`, `def:matrix-coords-ext`) and L325-620 (`ass:dictionary`, `rem:ch3-moyal-check`, `rem:ch3-trace-quadratic`, start of `rem:ch3-varying-theta`);
  - ch17 L370-396 and L660-682;
  - adversary-P-20261129-1605 (all of it);
  - review-142-r1 (head, Scope, Avenues) and review-142-r3 (all);
  - frontier `A.map` and the chain-4 edges L48-300;
  - the ledger lines on chain 4 and item 142;
  - sme-scout-20261128-1946. It is B-only and has no A route; noted.
- `label_index ass:dictionary` was run. The use sites at appH L19/136/162/171 were read, and L662/L1857 are B/D sites that are not relied on.
- Not a full scan. The package changes no definition, assumption, scope statement or status passage.

## Research and reasoning

**Setting** (from appH L146-162):
- `X_0 = i l (zeta.grad + 1)`, `X_1 = i l (zeta_2 d_1 - zeta_1 d_2)`, `X_2 = -l zeta_1`, `X_3 = -l zeta_2`;
- `x_0 = -l zeta.p`, `x_1 = l (zeta_1 p_2 - zeta_2 p_1)`, `x_2 = -l zeta_1`, `x_3 = -l zeta_2`, with `W(x_k) = X_k` (P2).

**Definition.** A Weyl pair is a canonical pair `(zeta', p')` with two degrees of freedom on L^2(R^2), any multiplicity, such that `X_k = W'(q_k)` (closures) with `q_k` real and of degree at most 2.
- Two degrees of freedom is the number for which the chart is a local diffeomorphism onto the 4-dimensional leaf, as the pullback class requires.

**Step R0 (irreducibility, multiplicity one).**
- An operator commuting with `X_2, X_3` is multiplication by `g(zeta)`, because the `zeta` generate a maximal abelian algebra.
- Commuting with the dilation group (`X_0`) and the rotation group (`X_1`) forces `g` to be homogeneous of degree 0 and rotation invariant, hence constant a.e.
- So `{X_k}` is irreducible. A pair with multiplicity `m > 1` would put `1 (x) B(C^m)` in the commutant, so `m = 1`.
- By Stone-von Neumann, `(zeta', p') = V (zeta, p) V^{-1}` and `W'(h) = V W(h) V^{-1}`. Hence `W(q_k) = V^{-1} X_k V`.

**Step R1 (brackets transfer).**
- Read the `A_{4,12}` relations at group level: `e^{itX_k} X_l e^{-itX_k} =` (finite combination). These are domain-free statements about the integrated unitary representation.
- For quadratic `q`, `e^{itW(q)} W(h) e^{-itW(q)} = W(h o phi_{-t})` exactly.
- Injectivity of `W` on polynomials then gives `{q_k, q_l} = l c_kl^m q_m` exactly, constants included.

**Step R2 (rotation normal form).**
- `e^{2 pi i X_1/l} = 1`, because `L` has integer spectrum.
- Conjugation of `W(lambda)`, `lambda` linear, by this operator gives `W(lambda o phi_{-2pi})`. So the affine flow of `q_1/l` is the identity at `2 pi`.
- The linear part `A_1` is therefore semisimple with spectrum in `iZ`. It generates a compact circle in Sp(4,R), and so it is conjugate into the maximal compact U(2) (standard Lie theory). This gives `q_1/l = s_1 H_1 + s_2 H_2 + (linear) + c`.
- The vanishing of the translation part at `2 pi` puts the linear term in the range of `A_1`, where a translation removes it.
- Spectrum of `W(s_1 H_1 + s_2 H_2 + c)`: `s_1(n_1 + 1/2) + s_2(n_2 + 1/2) + c`. This must equal the two-sided set `Z` with infinite multiplicities.
  - `s_1 = s_2 = 0` would make `X_1` scalar.
  - A zero frequency or equal signs give a semibounded spectrum.
  - So `s_1 = a > 0`, `s_2 = -b < 0`, and `gcd(a, b) = 1`.

**Step R3 (a = b = 1).**
- Set `Zc = q_2 + i q_3`. Then `{q_1, Zc} = -i l Zc` and `{q_0, Zc} = l Zc`, with `{q_0, q_1} = 0`.
- So the quadratic part `Q_0` lies in the centralizer of `aH_1 - bH_2`. Also, `ad q_0` preserves the eigenspace `E_{-i}` of `ad(q_1/l)` and is block-triangular on it in polynomial degree, with diagonal blocks `ad Q_0`.
- If `a != b`, the centralizer is span(`H_1, H_2`) and `ad Q_0` has imaginary spectrum. The real eigenvalue `l` is then impossible.
- Hence `a = b = 1`, and then `c` is an integer.
- P5 checks this for `(a, b)` = (1,2), (2,1), (1,3), (3,2), (2,5) and for the same-sign cases (1,1) and (2,1). The positive control (1,-1) admits a real eigenvalue: the dilation.

**Step R4 (linearity and normal form).**
- For `ad(H_1 - H_2)`, `E_{-i}` is purely linear (P5): quadratics carry eigenvalues 0 and ±2i, and constants carry 0. So `q_2` and `q_3` are linear, with no constant term.
- `{q_2, q_3} = 0` makes their span Lagrangian. A linear symplectic map sends them to `-l zeta_1` and `-l zeta_2`.
- The brackets with `q_2, q_3` force `q_0 = x_0 + F(zeta)` and `q_1 = x_1 + G(zeta)`. `{q_0, q_1} = 0` gives `d G_d = -d_phi F_d` by degree.
- The stabilizer of the functions `zeta_1, zeta_2` in ISp(4) is `p -> p + grad chi`, with `chi` quadratic. It removes `F_1, F_2`, and with them `G_1, G_2`. What is left is `q = x + (F_0, G_0, 0, 0)`, with `F_0` and `G_0` gauge invariant (P4: solution dimension 7, gauge dimension 5, quotient 2).
- `G_0` lies in `l Z` by the spectrum of `X_1`. `F_0` is any real number.

**Step R5 (realisation and exhaustion).**
- `U_{alpha,n} = e^{i Lambda}` gives `U^{-1} X U = W(x + delta)` (P2) for all `alpha, n`, with `F_0 = -l alpha` and `G_0 = l n`.
- The half-integer `n` is excluded by single-valuedness.
- If `q = (x + delta) o T`, then `X_k = V M_T^{-1} U_delta^{-1} X_k U_delta M_T V^{-1}`. By R0, `V = U_delta M_T` up to a phase.

**Step R6 (quantization maps).**
- `Q'(f) = W'(f o q) = U_delta W(f o (x + delta)) U_delta^{-1}`. The metaplectic factor drops out by covariance `M W(h) M^{-1} = W(h o T^{-1})`.
- Exact conjugation formula (P1, generic `Lambda`, symbols up to cubic in p):
  `e^{i Lambda} W(F) e^{-i Lambda} = W([exp((1/24) d^3 Lambda . d_p^3 + ...) F](zeta, p - grad Lambda))`.
  The dots are higher odd orders. The proof uses the Weyl kernel with phase `Lambda(m + d/2) - Lambda(m - d/2)`, whose midpoint expansion is odd in `d`, with `d -> i d_p`.
- Since `x(zeta, p - grad Lambda) = x - delta` (P2), `Q_delta(f) = Q(f)` exactly when `f o x` has degree at most 2 in p, that is, degree at most 2 in `(x_0, x_1)` (P6). The ±δ shifts cancel and the cubic term needs three p-derivatives.
- At fixed x, `d_p x` is `l`-independent while `d^3_zeta Lambda` is of order `l^3`. So `Q_delta = Q o (1 + D)` with `D = O(l^3)`, and the star products agree through order `l^2` on all test functions.
- On cubics, `D` acts as `-(l^3/12) Re[(alpha - i n)(d_0 - i d_1)^3]`, which is a constant (P6, exact). Note that `Lambda = Re[(alpha - i n) log(zeta_1 + i zeta_2)]` is harmonic.

**Literature.** No new citation. The Stone-von Neumann theorem, the metaplectic covariance of the Weyl quantization and the conjugacy of compact subgroups into a maximal compact are standard textbook facts. No external claim is relied on.

## Claim classification

| Claim | Class |
|---|---|
| `U^{-1} X_k U = W(x_k + delta_k)`; the family is a Weyl pair | established (exact, P2) |
| Irreducibility and multiplicity one | established (argument R0) |
| Exhaustion: every Weyl pair is `U_{alpha,n} M (.) M^{-1} U^{-1}`, `(alpha, n)` unique | established derivation (R1-R5; P4/P5 check the algebra over the full case list) |
| `Q'` independent of `M`; `Q_{alpha,n} = Q` on degree ≤ 2 in `(x_0, x_1)`; difference `O(l^3)` | established (R6; P1, P6, P7 sweep over 225 parameter points) |
| The cubic constants and the compact `D_3` form | established on cubic polynomials (P6) |
| `D_3` for non-polynomial `f` beyond the cubic term | not claimed |
| The "quadratic Weyl symbol" criterion as the selection rule for the Weyl map | input (a choice; not derived from the matrix integral) |
| Relevance to `ass:dictionary` / the commutative class / the Missing step | unresolved; not claimed |

## Proposed changes

**File `chapters/appH-microscopic-proofs.tex`, `sec:status-A`.** A new paragraph goes immediately before `\paragraph{Missing step.}`, which occurs once. The anchor is the bytes `\paragraph{Missing step.}\r\nAn error-controlled identification of the algebraic inclusion generated`. The predecessor, the item-142 paragraph, is checked by the generator.
- Nothing is removed. The 142 clause "whether the constant-Θ pair ... is unique is not shown" is kept, and the new paragraph answers it (Decision D2).
- No `\ref` beyond `ass:dictionary` (defined at ch03:346, verified). No new label and no citation.

Payload: `payload-r1.tex` (CRLF, ASCII, 4,938 B, sha1 `c0ae7523...`), built from `payload_src_r1.tex`:

```latex
\paragraph{Weyl pairs of the rank-\(4\) stationary point.} Call a Weyl pair for the stationary point of the preceding paragraph a pair \((\zeta',p')\) of canonical operators with two degrees of freedom on its Hilbert space, the number for which the chart is a local diffeomorphism onto the four-dimensional leaf, such that each \(X_k\) is the Weyl quantization \(W'(q_k)\) of a real polynomial \(q_k\) of degree at most \(2\) in \((\zeta',p')\). [... full text in payload_src_r1.tex ...] These are exact operator identities on smooth functions of compact support in \(\zeta\neq0\), an exact classification within the stated class of pairs, and exact symbolic computations. They do not treat pairs in which the \(X_k\) have symbols of higher degree, other criteria for selecting the Weyl map, the trace, fluctuations about the background, or the commutative condensate of Assumption~\ref{ass:dictionary}. This paragraph therefore does not derive the dictionary assumption and does not close Problem~A.
```

The authoritative bytes are `payload-r1.tex`. The gatekeeper should review that file in full: it is two paragraphs, 12 CRLF lines and two displays.

Stale passages elsewhere: none. The frontier and ledger records are the orchestrator's.

## Verification scripts

Reproduction pack (run from the repo root):

1. `python proposals/143-a-rank4-weyl-pair-uniqueness/s143_weyl_pairs.py` (sympy, about 2 minutes). Output saved in `s143_weyl_pairs.out`.
   - Expected: `SUMMARY pass=38 fail=0 controls_fired=9`, rc 0.
   - Invariants:
     - P2 `delta = (-l alpha, l n, 0, 0)`;
     - P4 solution dimension 7 and quotient `(F_0, G_0)`;
     - P5: only (1,-1) and the zero-frequency (1,0) admit a real eigenvalue, and the latter is excluded by the spectrum;
     - P6 `D3(x0^3) = -alpha l^3/2`, `D3(x1^3) = -l^3 n/2`, `D3(x0^2 x1) = l^3 n/2`, `D3(x0 x1^2) = alpha l^3/2`;
     - P7: 225 evaluations at `alpha` in {-2.5, -1, 0, 0.7, 3}, `n` in {-2, -1, 0, 1, 3} and `l` in {0.3, 1, 2}, with 0 mismatches.
   - Controls: dropping the cubic term, the wrong shift sign, the wrong delta, a half-integer `n`, the trivial gauge, the (1,-1) dilation, a nonzero cubic difference, the sign of `n` in the compact form, and the numeric value at `alpha = 3`. Each must print FIRED.
2. `python proposals/143-a-rank4-weyl-pair-uniqueness/mk_payload_143_r1.py`. Output in `mk_payload_143_r1.out`.
   - `payload guards: CLEAN`, and 19 kit `CTRL-FIRED` lines plus `CTRL-status-surface FIRED`.
   - `PRE sha1 3322fef563f10700472eb1b744383a8a743b02b5 946040 B`
   - `INS sha1 c0ae75234c6d44f636d5cd4da0cf3c441778c111 4938 B CRLF=12`
   - `POST sha1 351e4ae831bef225235fd358ad04da9fe9557fad 950978 B`
   - `anchor PRE line 164, POST line 176`
   - `join OK: predecessor = item-142 rank-4 stationary point paragraph; successor = Missing step`
3. `python scripts/payload_kit.py cert <scratch-outside-repo> chapters/appH-microscopic-proofs.tex=proposals/143-a-rank4-weyl-pair-uniqueness/appH-spliced-r1.tex --probe "Weyl pairs of the rank" --probe "These exhaust the Weyl pairs" --probe "two-parameter family of equivalences"`. Output in `cert_143_r1.out`.
   - `rc=[0, 0, 0, 0]`
   - 0 undefined or multiply defined
   - `Overfull hbox: total 0, > 2.0pt 0, max 0.000pt`
   - 467 pages
   - each probe found once
   - diff-check control FIRED
   - `CERT PASS`

Script hashes (sha1): `s143_weyl_pairs.py` `6677eb95...`, `mk_payload_143_r1.py` `fd9580fa...`.

## Decisions Taken

- **D1 (target).** I switched from the dispatched fluctuation edge to `A.map.rank4-weyl-pair-uniqueness`, for the reasons in Target choice. Rejected:
  - the fluctuation test (tautological or a specialisation, by A1, A2 and A3);
  - the free cut (no consumer bridge, per X1);
  - the integral selection (large build, negative-leaning).
- **D2 (recording).** Add a paragraph and leave the 142 "not shown" clause in place. The new paragraph answers it explicitly. This is the minimal change and keeps the 142 bytes the integrator certified. The alternative of rewriting the 142 clause was rejected because it re-touches accepted text for no mathematical gain.
- **D3 (class).** I fixed the class to two degrees of freedom and polynomial symbols of degree at most 2. The phrasing "any multiplicity" is absorbed by R0. Three or more degrees of freedom are excluded by the local-diffeomorphism requirement of the pullback class, and the payload says so.

## Milestone assessment

Routine. This is an exact classification sub-lemma that fixes the Weyl map through order Theta^2 on one in-book background, under an input criterion. No critical-path step is derived.

## Status-label recommendation

- Current critical-path set (ch17 + ledger): A, B, C, D1, E, F, G-derived, N.
- Affected label: Problem A, which stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL.
- No change recommended.

## Author decision needed

None.

## Remaining open step

- The Missing step (modular / MI identification for the general matrix model) is untouched.
- On this background the following remain open:
  - a selection rule for the Weyl map beyond the quadratic-symbol criterion, which would fix `(alpha, n)` or show that the order-Theta^3 freedom is physical gauge;
  - the trace and the domains;
  - selection of the background by the matrix integral;
  - the relation to the commutative condensate of `ass:dictionary`.
- Next edges: `rank4-theta23-invariants`, which can now be posed modulo the classified `(alpha, n)` equivalence family, and `rank4-matrix-integral-selection`.

## Special instructions for the gatekeeper

- **Do not let these be asserted:**
  - that the Weyl map is derived from the matrix integral (the criterion is an input);
  - that the result bears on the commutative class of `ass:dictionary`;
  - that order-Theta^3 data are selected.
- **Re-check these:**
  - **R2:** the exclusion of the zero-frequency and same-sign cases by the two-sided spectrum. P5 shows that (1,0) is not excluded by the eigenvalue argument.
  - **R3:** the triangularity argument for `ad q_0` on `E_{-i}`.
  - **R6:** the sign and the 1/24 of the conjugation formula, including at off-default parameters (for example `alpha < 0` and `n = 3`).
- The `D_3` compact form is claimed only on cubic polynomials.
