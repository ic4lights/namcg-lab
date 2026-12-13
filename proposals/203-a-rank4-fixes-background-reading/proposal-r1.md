# Proposal 203-a-rank4-fixes-background-reading, round 1

## Result

**Established (exact, insert-only).** The phrase "preserve the action and fix the background" at appH L1354 has a
precise reading under which the whole recorded derivation L1354-1359 is consistent, and that reading is the one
the derivation actually uses:

> (F) a transformation `T(X)_k = R_k^l U X_l U^* + c_k` fixes the background when it maps the background
> configuration to itself **with its constant shifts included**: `R_k^l U X_l U^* + c_k = X_k` for k = 0..3.

Under (F):
1. every step of L1355-1358 is a consequence of (F) (R an automorphism up to sign because `U X_l U^*` is an affine
   combination of the `X_k`; for R = 1, `U X_k U^* = X_k - c_k`, so bracket preservation is `sum_m c_kl^m c_m = 0`,
   giving `c_2 = c_3 = 0` with `c_0, c_1` free; "constant shifts of X_0 and X_1" is literally `U X_{0,1} U^* - X_{0,1}`
   scalar);
2. the R = 1 elements are exactly `(1, lambda U_{alpha,n}, c = ell(-alpha, n, 0, 0))`, |lambda| = 1, a group under
   addition of `(alpha, n)` and `c`, acting on fluctuations by `a_k -> U a_k U^*` (shifts drop out);
3. **the flow is the element `(1, h_P^{it} = (2 pi)^{-2it} U_{2t,0}, c_0 = -2 ell t)`**: its conjugation part shifts
   `X_0` by `+2 ell t` (L1126, L1359), its constant shift cancels it, and it fixes the background exactly. The
   L1359 sentence "shifts X_0 by 2 ell t" describes the conjugation part `Ad h_P^{it}`, which is the part acting on
   fluctuations. There is no inconsistency.

**Bounded negative (exact).** The stricter reading (S) `R_k^l U X_l U^* = X_k` with all `c_k = 0` is *not* the
reading used: for R = 1 it forces U to commute with every `X_k`, hence U is a unimodular constant (the `X_k` act
irreducibly, appH L164); for the time index on `E_2` or `E_3` it leaves no continuous symmetry acting on the
fluctuations, contradicting the recorded classification L1359; for all `w_k` equal it leaves only the `E_1`
rotations. So the apparent tension recorded by items 193/197/202 is a tension only under (S).

**Consequences (exact, for the gated edges).** Under (F) the class is the stabilizer of the background among
transformations of the recorded form; the shifts are not free parameters (`c_k = X_k - R_k^l U X_l U^*`, which must
be scalar), so the class is the set of pairs (R, U) with every `X_k - R_k^l U X_l U^*` scalar; and the
`A_{4,12}`-bracket condition of the item-202 paragraph (appH L1788-1819) is, at the background, a consequence of (F)
and not an extra hypothesis. This **fixes the hypothesis of the affinity-lemma edge**: "T fixes the background"
means `T(X) = X`. It also shows that (F) alone does **not** exclude the multiplicity maps `Y(1 (x) V)Y^*` (every
`X + a -> X + L a` fixes the background in this sense, and those maps preserve `S_2`, L1374): the exclusion at the
selection input rests on the recorded *form*, and the recorded discriminating data are the third-order term
(appH L1669-1699 paragraph: preserved by the lifted family, broken by the recorded non-lifted example).

**Not established.** The affinity lemma (every action-preserving, background-fixing transformation has the recorded
form); fullness of the class; the selection of `j_P`; anything about interacting actions, higher symbols, H_D,
U_ent or the dictionary assumption. Problem A stays OPEN.

## Target and status

- **Edge:** `A.map.rank4-fixes-background-reading` (Problem A, chain 4; frontier.yaml L2152; rank_post126 4, the
  upstream gating edge of the item-202 program, review-202-r2 L108 "upstream and gating").
- **Problem A (appH L15-20, verified live):** Status OPEN. Priority CRITICAL PATH for the matrix-derived label.
  Completion PROGRAMME CONDITIONAL. ch17 L671-676 (A not placed in the sequence; removes
  Assumption `ass:dictionary`), L703-706 (item: `ass:dictionary` derived, or chains re-derived without it).
  No discrepancy between appH and ch17 found for A.
- **Original target of the edge (frontier closable_now):** "state and justify what 'fixes the background' must mean
  for the recorded selecting flow given the recorded X_0 shift, with its src; an honest negative ... admissible".
- **Original target of Problem A:** derivation of the matrix-to-modular map (`ass:dictionary`). This package is three
  hops below it (Missing step appH L1844-1851 POST / L1820-1827 PRE -> selection input (a) L1374 -> symmetry class
  L1354 -> its reading).
- **Dependencies:** appH L146-168 (realization, `U_{alpha,n}`, irreducibility), L1097-1128 (`h_P`, flow, X_0 shift),
  L1323-1376 (S_2, the class L1354-1359, input (a) L1374), L1637-1666 (items 193/197: lifted family, "compensating
  shifts" sentence L1665), L1669-1699 (cubic term), L1788-1819 (item 202: open affinity step).
- **Classification of this package:** DERIVED (exact) for the reading and its consequences; PROGRAMME-CONDITIONAL /
  OPEN for everything Problem A needs beyond it. Closes nothing.

## Source reading

Digest + targeted reads (not a full scan). `scratch/digest.md` reports `dirty-chapters: yes` from accepted,
build-verified integrations awaiting the author's commit; I therefore read the working-tree files directly, after
verifying the dispatch PRE pin (appH sha1 6a4d48aff7348091e7a65ffe78fa9bcea3193837, 1,212,364 B, verified with
`sha1sum` and again by the generator). Read in full: appH L15-20, L146-168, L1097-1128, L1323-1376, L1637-1666,
L1669-1699 (headings and conclusions via grep), L1786-1827; ch03 L139-157 (`eq:Smatrix`); ch17 L671-676, L703-706;
frontier entries for the three named edges (extracted by script, the 2 MB file was not read whole);
proposals/202 review-r2 L100-112; proposals/193 review-r1 L66-70; ledger `## 202` header (L5625) located.
Labels used and verified: `def:rhoD` (ch06 L133), `eq:Smatrix` (ch03 L143; read, not referenced in the payload).
No file unreadable. The payload amends no existing sentence; no definition, assumption, scope or status passage is
touched, so 3(c) is not triggered.

## Research and reasoning

**Setting (recorded, appH L146-150, L164-166, L1108-1124).** On `H = L^2(R^2, d^2 zeta)`,
`X_0 = i ell (zeta.grad + 1)`, `X_1 = i ell (zeta_2 d_1 - zeta_1 d_2)`, `X_2 = -ell zeta_1`, `X_3 = -ell zeta_2`;
`U_{alpha,n}` = multiplication by `exp(i(alpha ln|zeta| + n theta))`, with the printed relations
`U^{-1} X_0 U = X_0 - ell alpha`, `U^{-1} X_1 U = X_1 + ell n`; `h_P = C^{-2} = |zeta|^2/(4 pi^2)`, so
`h_P^{it} = (2 pi)^{-2it} U_{2t,0}` and `Ad h_P^{it}(X_0) = X_0 + 2 ell t`.

**Step 1 (multiplication conjugation, exact).** For U = multiplication by `e^{i Lambda}`,
`U X_0 U^* = X_0 + ell (zeta.grad Lambda)`, `U X_1 U^* = X_1 + ell (zeta_2 d_1 - zeta_1 d_2) Lambda`,
`U X_{2,3} U^* = X_{2,3}` (verify A1). With `zeta.grad = r d_r` and `zeta_2 d_1 - zeta_1 d_2 = -d_theta`:
`U_{alpha,n} X_0 U_{alpha,n}^* = X_0 + ell alpha`, `U_{alpha,n} X_1 U_{alpha,n}^* = X_1 - ell n` (A2-A5, consistent
with the printed inverse form).

**Step 2 (which reading L1355-1358 uses).** Let T = (R, U, c). Under (F), `U X_l U^* = (R^{-1})_l^k (X_k - c_k)`:
(i) brackets: `U [X_k, X_l] U^* = +-[U X_k U^*, U X_l U^*]` (sign - for antiunitary, G1) and the right side, by (F),
is a bracket of affine combinations of the `X_k`; since scalars drop out of commutators, R preserves the structure
constants up to sign - this is L1355. (ii) For R = 1 and U unitary, `U [X_k,X_l] U^* = [X_k - c_k, X_l - c_l] =
[X_k, X_l] = i ell c_kl^m X_m`, while also `U (i ell c_kl^m X_m) U^* = i ell c_kl^m (X_m - c_m)`; hence
`sum_m c_kl^m c_m = 0`. For `A_{4,12}` (`[E_0,E_2]=E_2`, `[E_0,E_3]=E_3`, `[E_1,E_2]=E_3`, `[E_1,E_3]=-E_2`) this is
exactly `c_2 = c_3 = 0`, `c_0, c_1` free (D1; tooth: abelian constants leave all four free) - this is L1356, and its
stated reason ("X_2, X_3 span the derived algebra ... constant shifts leave commutators unchanged") is this
computation. (iii) Then `U X_{2,3} U^* = X_{2,3}`, so U is multiplication by `e^{i Lambda}`; (F) requires
`U X_{0,1} U^* - X_{0,1} = -c_{0,1}` scalar, i.e. `r d_r Lambda = alpha`, `d_theta Lambda = n` constant, so
`Lambda = alpha ln r + n theta + const`, `n` integer for single-valuedness - this is L1357 ("constant shifts of X_0
and X_1 force this function ..."). Hence each of L1355-1357 uses (F); none is valid under (S) as written, because
under (S) the shifts `c_0, c_1` would have to vanish and L1357 would give only alpha = n = 0.

**Step 3 (R = 1 elements and the flow, exact).** By Steps 1-2 the R = 1 elements are
`T_{alpha,n} = (1, lambda U_{alpha,n}, ell(-alpha, n, 0, 0))` (B1; parameter sweep B4: alpha in {-5,-1.5,0,0.25,3},
ell in {0.3,1,2.7}, n in -4..4, two off-axis points; teeth: c = 0, flipped `c_0`, flipped `c_1` all fail). They
compose additively (E1). The flow is `alpha = 2t, n = 0`: `(1, h_P^{it}, c_0 = -2 ell t)` (A7, B2), and B3 shows the
c = 0 version leaves exactly the residual `2 ell t` on `X_0` and nothing else - the recorded shift.

**Step 4 (action on fluctuations, exact).** For any affine T, `T(X + a) - T(X) = R U a U^*` (F1); the kinetic
action of `eq:Smatrix` with `C = 0` and no matter is a function of commutators, so scalar shifts leave it unchanged,
and `S_2` at `T(X)` of `U a U^*` equals `S_2` at X of a (F2: 36 random finite-matrix cases, three weight patterns
incl. all-equal; tooth: non-scalar shifts break it). Under (F), `T(X) = X`, so the induced map on fluctuations about
the fixed background is well defined and preserves `S_2`; that is the sense of "act on the fluctuations by
`a_k -> R_k^l U a_l U^*`" at L1354.

**Step 5 (strict reading S, exact bounded negative).** Under (S) with R = 1, `U X_k U^* = X_k` for all k, so U
commutes with an irreducible set (appH L164), U = lambda (also C1). In the identity component, L1355 forces R =
`Ad(0,a)` with b = 0; for the time index on `E_2`/`E_3`, a = +-1, so the identity component is R = 1 and (S) leaves
no continuous symmetry; for all `w_k` equal, `R = Ad(0, e^{i phi})` is implemented by `e^{phi E_1}` with c = 0 (H1),
and `e^{-phi E_1} U` commutes with all `X_k`, so these rotations are the only ones. Thus (S) contradicts L1359.

**Step 6 (consequences for the gated edges, exact).** (a) Under (F) the class is the stabilizer of the configuration
X among transformations of the recorded form; c is determined by (R, U) via `c_k = X_k - R_k^l U X_l U^*`, which must
be scalar; equivalently the class is {(R, U): `X_k - R_k^l U X_l U^*` scalar for all k}. (b) For any T with
`T(X) = X`, the image satisfies the `A_{4,12}` relations because it *is* X; so the item-202 hypothesis "preserve the
bracket relations up to an overall sign" is, at the background, implied by (F). The affinity-lemma edge's
`missing_inputs` entry ("a precise hypothesis for 'fix the background'") is therefore supplied: **T fixes the
background iff `T(X) = X` exactly.** (c) Under that hypothesis, every `X + a -> X + L a` with L real-linear on the
Hermitian HS fluctuations fixes the background; L1374 records that the maps `Y(1 (x) V)Y^*` preserve `S_2`. So
neither (F) nor `S_2` invariance excludes them; the exclusion in input (a) is by the recorded form, and the recorded
data that discriminate among multiplier maps are the third-order term (L1669-1699: lifted family preserves it, the
recorded non-lifted example breaks it). This locates the missing ingredient of the affinity lemma: invariance of the
**full** kinetic action beyond second order (cubic and quartic terms), not the background condition.

**Hypotheses the (S)-obstruction depends on, and relaxations (fork, directive 2026-10-15).**
1. *c = 0 (no compensating shift).* Relaxed: (F) - removes the obstruction entirely (Steps 2-3). Explored, positive.
2. *Exact fixing rather than fixing up to gauge.* Relaxation "T(X) = V X V^* for some unitary V": then `V^* T` is in
   the (F) class, so the induced fluctuation maps about X are the same up to the gauge conjugation; it adds nothing
   for the selection. Explored by this two-line argument; not put in the payload (no new content).
3. *The recorded affine form.* Not relaxed here: that is the affinity lemma (separate edge, now with a precise
   hypothesis). Open, ranked (1) below.
4. *Quadratic order.* Step 6(c) shows the background condition is not what discriminates; the higher-order action is.
   The recorded cubic and quartic paragraphs (L1669-1760) already supply the data; consuming them in the affinity
   lemma is the open avenue.
5. *Time index on E_2/E_3 vs all w_k equal.* Both covered (H1, Step 5).

**Literature.** None cited and none relied on. The mechanism "a conjugation that shifts a coordinate, compensated by
a constant translation" is the familiar noncommutative-gauge-theory pattern in which translations act as inner
(gauge) transformations on a noncommutative background; I did not fetch or verify a specific source for it and it
appears nowhere in the payload (not independently verified; not used). The SME scout 20261212-1803 records no feed for
this edge; the ANS/MNO/Koot feeds were not consumed. arXiv:2502.01581v1 is not cited.

**Comparison with the original target.** The edge asked for a precise, consistent reading with its src. Delivered:
(F), derived to be the reading L1355-1357 use, consistent with L1359/L1126 (the flow element fixes the background
exactly), with (S) shown inconsistent with L1359. The edge's target is met at derivation grade *as a reading
resolution*; it closes nothing in Problem A and does not prove the affinity lemma or fullness.

## Claim classification

| # | Claim | Class |
|---|---|---|
| C1 | `U_{alpha,n} X_0 U^* = X_0 + ell alpha`, `U_{alpha,n} X_1 U^* = X_1 - ell n`, X_2, X_3 fixed; `h_P^{it} = (2pi)^{-2it} U_{2t,0}` | established (re-derivation of recorded L166, L1124) |
| C2 | Reading (F): `R_k^l U X_l U^* + c_k = X_k`; L1355-1357 each use (F) | established derivation (of what the recorded text uses) |
| C3 | R = 1 elements are `(1, lambda U_{alpha,n}, ell(-alpha,n,0,0))`, additive group law, fluctuation action `a -> U a U^*` | established |
| C4 | Flow = `(1, h_P^{it}, c_0 = -2 ell t)`, fixes the background exactly; the L1359 shift is the conjugation part | established |
| C5 | Strict reading (S) with c = 0 leaves no continuous symmetry for the time index on E_2/E_3 (only E_1 rotations if all w equal), contradicting L1359 | established bounded negative (hypothesis: the recorded affine form, c = 0) |
| C6 | Under (F) the class = stabilizer of X in the recorded form; c determined by (R,U); bracket condition (read at the background) implied | established |
| C7 | (F) alone and S_2 invariance do not exclude `Y(1 (x) V)Y^*`; the recorded discriminating data are the cubic term | established (consequence of C6 + recorded L1374, L1669-1699) |
| C8 | The affinity lemma (every T with S∘T = S, T(X) = X has the recorded form) | unresolved (open edge) |
| C9 | Fullness; selection of `j_P`; dictionary assumption | unresolved |
| C10 | "translations act as gauge transformations on NC backgrounds" analogy | conjecture/context, not used, not cited |

## Proposed changes

**File:** `chapters/appH-microscopic-proofs.tex`. **Insert-only** (+24 CRLF lines, 4,757 B); no existing sentence is
amended. In particular L1354, L1359, L1126, L1374 and L1665 are untouched; the new paragraph *reads* them.
**Placement:** immediately after the item-202 paragraph ("Lie-theoretic structure of $\mathcal A_{4,12}$ and
bracket-preserving fullness"), whose last line is `and close nothing in Problem~A.` (PRE L1818), followed by the
blank line, and immediately before the unique two-line anchor (PRE L1820-1821, occurs once; the bare heading occurs
9 times and is not used):

```
\paragraph{Missing step.}
An error-controlled identification of the algebraic inclusion generated
```

"The preceding paragraph" in the payload therefore refers to the item-202 paragraph (its open step and its bracket
condition). Labels referenced: `def:rhoD` (ch06 L133, verified). No new label, no cite, no bib entry.
Stale passages elsewhere (grep `reading of a background fixed|fix(es)? the background`, 18 hits): the sentences at
L1656 (item 193, "address the reading"), L1665 and L1667 (the candidate one-particle-space paragraph, "not resolved here"), L1699 (cubic-term
paragraph closer) and L1816 (item-202 closer) say that *their* packages do not resolve the reading; each is scoped to its own package and stays
true, so no replacement is proposed (an amendment would trigger 3(c) for no accuracy gain). L1607 ("not of the
symmetry class that fixes the background") and L1630 ("the symmetry that fixes the background", i.e. the flow) are
*confirmed* by (F): the flow is a background-fixing element, and the multiplicity maps are excluded by the form.

```latex
\paragraph{The background fixed by the symmetry class of the rank-\(4\) point.}
Keep the background with its signs \(w_k\), the realization on \(\mathcal H=L^2(\mathbb R^2,\mathrm d^2\zeta)\), the unitaries \(U_{\alpha,n}\), the density \(h_{\mathrm P}\), the flow \(\operatorname{Ad}h_{\mathrm P}^{\mathrm it}\), the form \(S_2\), the unitary \(\mathcal Y\) and the symmetry class \(X_k\mapsto R_k{}^lUX_lU^*+c_k\) of the paragraph on quadratic fluctuations of the rank-\(4\) point.
A transformation of this form fixes the background when it maps the configuration \(X_k\) to itself, its constant shifts included:
\[
R_k{}^l\,UX_lU^*+c_k=X_k\qquad(k=0,\dots,3).
\]
This is the reading that the classification of that paragraph uses.
There \(UX_lU^*\) is an affine combination of the \(X_k\), which makes \(R\) an automorphism of \(\mathcal A_{4,12}\) up to sign; for \(R\) the identity, \(UX_kU^*=X_k-c_k\), so the brackets require \(\sum_mc_{kl}{}^mc_m=0\), which gives \(c_2=c_3=0\) and leaves \(c_0\) and \(c_1\) free; and \(U\) is required to shift \(X_0\) and \(X_1\) by constants.
Since \(U_{\alpha,n}X_0U_{\alpha,n}^{-1}=X_0+\ell\alpha\) and \(U_{\alpha,n}X_1U_{\alpha,n}^{-1}=X_1-\ell n\), the elements with \(R\) the identity are, up to a unimodular constant in \(U\), the transformations with \(U=U_{\alpha,n}\) and \((c_0,c_1,c_2,c_3)=\ell(-\alpha,n,0,0)\).
They compose by adding \((\alpha,n)\) and the shifts, and they act on the fluctuations by \(\mathsf a_k\mapsto U\mathsf a_kU^*\), the shifts dropping out.
The flow is the element with \(U=h_{\mathrm P}^{\mathrm it}=(2\pi)^{-2\mathrm it}U_{2t,0}\) and \(c_0=-2\ell t\): its conjugation shifts \(X_0\) by \(2\ell t\), its constant shift cancels that, and it fixes the background exactly.
The shift of \(X_0\) by \(2\ell t\) recorded for the flow is therefore that of its conjugation part, which is the part that acts on the fluctuations, and it is consistent with the flow belonging to the class.
The kinetic action depends on the matrices only through their commutators, so the constant shifts leave it unchanged, and \(S_2\) is invariant under \(\mathsf a_k\mapsto U\mathsf a_kU^*\).
Under the stricter reading \(R_k{}^lUX_lU^*=X_k\), with all \(c_k=0\), an element with \(R\) the identity has \(U\) commuting with every \(X_k\), so \(U\) is a unimodular constant, since the \(X_k\) act irreducibly.
For the time index on \(E_2\) or \(E_3\) that reading leaves no continuous symmetry acting on the fluctuations, contrary to the classification recorded there; when all \(w_k\) are equal it leaves only the rotations generated by \(E_1\).
Under the reading above, the class is the stabilizer of the background among the transformations of the recorded form.
The shifts are fixed by \((R,U)\) through \(c_k=X_k-R_k{}^lUX_lU^*\), so the class is the set of pairs \((R,U)\) for which every \(X_k-R_k{}^lUX_lU^*\) is a multiple of the identity.
For a transformation that fixes the background, the \(\mathcal A_{4,12}\) bracket relations of the image hold because the image is the background, so the bracket condition of the preceding paragraph, read at the background, is then a consequence rather than an additional hypothesis.
This fixes the hypothesis of the open step recorded there: a transformation \(T\) of the configurations fixes the background when \(T(X)=X\).
In this sense the background is fixed by every map \(X+\mathsf a\mapsto X+L\mathsf a\) with \(L\) real-linear on the Hermitian Hilbert--Schmidt fluctuations, including the maps \(\mathcal Y(1\otimes\mathsf V)\mathcal Y^*\) of the paragraph on quadratic fluctuations, which also leave \(S_2\) invariant.
What excludes those maps from the class is its form, and the recorded data that distinguish among them come from the third-order term of the kinetic action, which the paragraph on that term records as preserved by the lifted family and broken by the recorded non-lifted example.
These are an exact identification of the reading used by the recorded classification, an exact description of its elements with the label matrix the identity, and exact symbolic and finite-matrix computations.
They do not prove that every transformation that preserves the action and fixes the background is of the recorded form, prove that the stated symmetry class is the full symmetry group of the action, derive the selection of \(\mathsf j_{\mathrm P}\) or elevate the symmetry input to a derivation from the matrix integral, treat the maps \(\mathcal Y(1\otimes\mathsf V)\mathcal Y^*\) beyond the statement above, an interacting action or symbols of higher degree, identify the generator of the flow with \(H_D\) of Definition~\ref{def:rhoD}, derive the dictionary assumption, and close nothing in Problem~A.
```

## Verification scripts

All in `proposals/203-a-rank4-fixes-background-reading/`; outputs saved as `*-output.txt`.

- `verify203_r1.py` - the mathematics (sympy + numpy): A1-A7 conjugation identities and `h_P^{it}`; B1-B4 reading (F),
  flow element, strict-reading residual, parameter sweep; C1-C2 the PDE for Lambda under (S) and (F); D1 the
  bracket constraint on c; E1 group law; F1-F2 fluctuation action and S_2 covariance (36 random finite-matrix cases,
  weights (-1,1,1,1), (1,1,-1,1), (1,1,1,1)); G1 antiunitary bracket sign; H1 E_1 rotation element. Seven teeth
  re-run the same checks on wrong data (sign-flipped shift, c = 0, flipped c_1, abelian structure constants,
  non-scalar shifts, wrong bracket sign, wrong flow shift) and must FIRE.
- `make203_r1.py` - generator: kit selftest, PRE pin, source/INS pins, independent CRLF re-derivation,
  escape-survival guard + control, 14 content pins with mutation controls, overclaim and status-token guards with
  injected controls, kit guards + all kit positive controls, label control, anchor-uniqueness / wrong-anchor /
  blank-line-join / idempotence controls, canonical splice, insert-only slice check, writes `appH-spliced-r1.tex`
  and `splice-r1.txt`.
- `test_pins_r1.py` - independent re-check of PRE / SRC / INS / POST pins, BOM/EOL, insert-only, with controls.
- `cert203_r1.py` - out-of-repo compile certificate (pdflatex, bibtex, pdflatex x2) of the spliced appH; probes,
  negative probes with control, closer count, pages, overfull boxes; removes its scratch (asserted).

**Reproduction pack** (run from the repository root; each under 30 s):

```
python scripts/run_capped.py --timeout 300 -- python proposals/203-a-rank4-fixes-background-reading/verify203_r1.py
  expect: 19 OK lines, 7 'TOOTH ... FIRED', 'FAILURES: 0 []', 'VERIFY203-R1 PASS'
  key invariants: A2 shift +ell*alpha; A3 shift -ell*n; A6 flow +2*ell*t; B2 c_0 = -2*ell*t fixes X; B3 residual
  2*ell*t on X_0 only; D1 solution {c2: 0, c3: 0}
python scripts/run_capped.py --timeout 300 -- python proposals/203-a-rank4-fixes-background-reading/make203_r1.py
  expect: SELFTEST PASS (23 positive controls fired ...); 'payload guards: CLEAN'; 22 'CTRL-FIRED'; generator CTRLs
python scripts/run_capped.py --timeout 120 -- python proposals/203-a-rank4-fixes-background-reading/test_pins_r1.py
  expect: 'ALL PINS VERIFIED'
python scripts/run_capped.py --timeout 590 -- python proposals/203-a-rank4-fixes-background-reading/cert203_r1.py
  expect: rc=[0, 0, 0, 0]; 'Overfull hbox: total 0, > 2.0pt 0'; 'Output written: 539 pages'; every probe 1
  (the 'is of the recorded form' probe is 2: one pre-existing in the item-202 paragraph); closer 23 (22 before);
  negative probes 0 with control fired; 'scratch removed: True'; 'CERT203-R1 PASS'
```

Pins (`splice-r1.txt`):

```
PRE   sha1 6a4d48aff7348091e7a65ffe78fa9bcea3193837  1212364 B
SRC   sha1 0268f02ab185f93b5e1a972e87429de7352b429f  4732 B (LF)
INS   sha1 6d65302b2ca53ee866dbba6b225212d20e14c00c  4757 B  CRLF=24
POST  sha1 9b962108ac1027ace2d2bc14ba1c155c1658782b  1217121 B  (PRE + 4757)
anchor PRE line 1820, POST line 1844; payload POST lines 1820-1843
CERT  539 pages (baseline 539), Overfull > 2pt: 0, undefined refs/cites: 0, closer count 22 -> 23
```

## Decisions Taken

- **Reading adopted: (F), exact stabilizer with compensating shifts.** Reason: it is the reading L1355-1357 use
  (Step 2), it makes L1359 and L1126 consistent (Step 3), and it is the one that keeps the flow, and hence the
  selection input (a), non-vacuous, which favours the infrared / matrix-derived route. Rejected: (S) (c = 0), shown
  to contradict L1359 (Step 5); "fixed up to gauge" (adds nothing, Step 6 fork item 2); amending L1354 or L1359 to
  spell the reading out in place (would trigger 3(c), and the insert-only paragraph records the same content).
- **Insert-only, no amendment.** The prior closers that say the reading is not resolved are scoped to their own
  packages and stay true; left untouched.
- **Y-maps sentence kept, bounded.** One sentence states the direct consequence of (F) for `Y(1 (x) V)Y^*`
  (background fixing does not exclude them; the form does; the recorded cubic data discriminate). It claims nothing
  new about those maps and the closer says they are not treated beyond that statement. Rejected: omitting it, which
  would leave the affinity-lemma package without the information that the background condition is not the
  discriminating ingredient.
- **No literature imported.** The NC-gauge "translation = inner automorphism" analogy is mentioned only here,
  uncited and unused.

## Milestone assessment

Routine. A reading-resolution sub-result three hops below the Problem A Missing step; no critical-path step derived,
no input removed.

## Status-label recommendation

Critical-path set re-derived from ch17 (A, B, C, D1, E, F, G-derived, N, as recorded) and appH: unchanged. Problem A
stays OPEN / CRITICAL PATH for the matrix-derived label / PROGRAMME CONDITIONAL. No label change recommended.

## Author decision needed

None.

## Remaining open step

To close the original target of Problem A, everything in the Missing step (appH POST L1844-1851) remains. On the
chain-4 sub-program the remaining steps, ranked derivation-first:

1. **Affinity lemma with the hypothesis now fixed** (`A.map.rank4-affinity-lemma`): every transformation T of the
   configurations with `S∘T = S` (full kinetic action, C = 0, no matter) and `T(X) = X` is of the recorded form.
   Positive-aimed; by Step 6(c) the ingredient must be invariance of the cubic/quartic terms, so the natural route
   is: (i) linearize T at X to get a real-linear L on HS fluctuations preserving S_2, S_3, S_4 (L1669-1760 record
   these terms and the lifted family's all-orders invariance); (ii) show cubic/quartic invariance forces L to respect
   the commutator structure of fluctuations, hence (Jordan/Kadison-type) `L = Ad U` or its antiunitary analogue
   composed with a label matrix; (iii) the item-202 facts (Der = ad, Aut^0 inner) then fix R. Combined with this
   package it would yield the bounded fullness statement (review-202-r2 L109).
2. **The Y(1 (x) V)Y^* residual at L1374** (`A.map.rank4-candidate-family-full-characterization`): under (F) the
   question is purely whether full-action invariance excludes non-lifted members; the rigidity paragraphs
   L1701-1730 already treat the multiplication subgroups. Positive-aimed; transfers directly into avenue 1.
3. **Fullness beyond the recorded form** (`A.map.rank4-symmetry-class-fullness`): gated on 1.
4. Bottom of the record (no positive output expected): re-examining (S) or gauge-relaxed readings; Step 5 and fork
   item 2 already bound them.

## Special instructions for the gatekeeper

- Re-derive Step 2 against L1355-1357 sentence by sentence: the claim is about which reading the *recorded* text
  uses; check that each of the three steps fails under (S) as written.
- Check signs: `U_{alpha,n} X_0 U^* = X_0 + ell alpha` vs the printed `U^{-1} X_0 U = X_0 - ell alpha` (L166), and
  `c_0 = -2 ell t` for the flow (A5, A6, B2, B3).
- Run off-default values: e.g. edit B4's sweep lists, or `F2` seeds/N; the teeth must keep firing.
- Must not be asserted: that the affinity lemma, fullness, the selection of `j_P` or the dictionary assumption follow;
  that `Y(1 (x) V)Y^*` maps break the full action; that the reading closes anything in Problem A.
- Scope flag: **insert-only**; no `ass:*`, scope statement, status passage or existing sentence is amended, so 3(c)
  is not triggered by this package.
