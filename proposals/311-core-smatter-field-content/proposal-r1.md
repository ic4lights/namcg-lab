FUNDAMENTALITY: S_matter must be specified for H1 to be posed; only the D=10 IKKT content (O2) cancels the one-loop self-energy at the constant block, and the register shows the core already relies on it as "input" | STRUCTURAL - author only

# Proposal 311-core-smatter-field-content, round 1  [STRUCTURAL - author only]

Scoping package. Integration stops for the author. No status, priority or completion label is touched.

## Result / negative result (what is established; no overclaiming)

1. **Register (established, by reading).** The core leaves `S_matter(Psi, X)` in eq:Smatrix unspecified (ch03:155, 182-186). Six integrated passages nonetheless read eq:Smatrix as "bosonic" and supply the IKKT fermions "as an input": appH:6065 (B), 7888 (D), 8035, 8195 and 8219 (E), 9272 and 9367 (F). appH:7935 calls `S_matter` "a symbolic placeholder that has never been specified". ch02:501-505 says the microscopic theory "is bosonic". ch03:195 states that `eta` contracts indices "in the matter term", which is never printed. So the core currently has two readings that cannot both hold ("unspecified" vs "bosonic"). On top of that, the Chapter 17 criterion for D1 ("the field content stated") and for F ("computed from the specified operators") cannot be met while `S_matter` stays unspecified.

2. **Content lemma (established derivation, exact algebra, formal for operators).** Take a background whose commutators are central (the constant block `[Xbar^a, Xbar^b] = i Thetabar^{ab} 1`, transverse coordinates zero). Take content made of a D-component vector (weight 1), ghosts (weight -2) and s spinor components (weight -1/2 each) with the Clifford coupling, in background Feynman gauge, with one regulator common to all species and the modulus of the Pfaffian. The one-loop second variation is then exactly
   `delta^2 Gamma = (1/2) c_0 T_1(A) - (1/2) c_2 T_2(A)`.
   Here `c_0 = D - 2 - s/2` (the count) and `c_2 = sum_i w_i tr(Sigma_i^{12} Sigma_i^{12}) = -2 + s/8` (the index). T_1 and T_2 are species-independent traces. The self-energy of every fluctuation therefore vanishes, planar and nonplanar together, if D = 10 and s = 16, which is the IKKT content. At that content the whole one-loop action changes only at O(A^4), so the one-loop cubic vertex vanishes as well. The converse is checked numerically, not proved: the count-balanced supersymmetric contents D = 3, 4, 6 give a nonzero second variation (probe C5, commuting-matrix stand-in).

3. **Consequence for H1 (conditional).** Assume the O2 content, the constant block, one loop, a common shift `varsigma > 0`, the phase of the Pfaffian dropped, and `C_{mu nu lambda} = 0`. Then the planar term that item 221 shows dominating, and driving the two-point function to a contact term, is cancelled exactly. The resummed one-loop two-point function equals the Gaussian one with `varsigma` in place of `m^2`. Its rotation form on the time-zero fields is nonnegative by item 219. This dissolves the item-221 one-loop obstruction under O2. It says nothing beyond one loop, constructs no interacting state space, and closes nothing.

4. **Negative (established within the stated class).** With non-supersymmetric minimal content (O3), and also with the D = 3, 4, 6 supersymmetric contents, the constant-block self-energy does not cancel inside the class of item 2, because `c_0` and `c_2` cannot both vanish unless D = 10 and s = 16. Fermions coupled in other ways, or bosonic matter, were not tested.

5. **Regulator caveat (probe; not a result).** The odd-N clock-and-shift torus of item 221 cannot carry the cancellation exactly. No finite matrices have central nonzero commutators. Read as Hermitian coordinates, the torus has non-central commutators, is not stationary (eom residual `4 sin^2(pi/N) X_a`), and gives the vector operator negative modes. A feasibility probe shows only a suppressed residual where the operator is positive (see Verification scripts). A regularisation that keeps central commutators and a common window is an open obligation.

## Target and status

- **Problem A** (appH sec:status-A, L16): Status OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL (ledger 221/222).
  - Original target: Missing step appH:3293-3323, route (a) or route (b).
  - H1 sits under route (b), sub-problem 2: the identification of the `K_0` inclusion with the modular Hamiltonian, through the positivity and reconstruction chain of items 216-221.
  - H1 is the top-ranked relaxation in 309 review-r2 (lines 83-89) and ledger 221.
- **Also affected (content-dependent):** B (appH:6065-6149), C/D slice (appH:7935-7942), D1 (appH:7888-7892; ch17:732-737 "field content stated"), E (appH:8193-8195, premise P2), F (appH:9272-9283, 6104-6110; ch17:740-742), N (G_eff and the two-point function computed in F).
- **Gating relation (re-derived from the current sources).**
  - H1 is gated on `S_matter` by the 309 review.
  - D1 and F are gated on a stated content by ch17:732-742.
  - The C/D slice selection is gated on "an explicit S_matter ... or fermion content" by appH:7942.

## Source reading

- **Digest.** `make_digest.py --check` printed DIGEST CURRENT, but dirty-chapters: yes, and the check is vacuous on this dirty tree. Pins were re-hashed:
  - ch03 `b6998ecd6eb7b822335dc03a2cbe758dcf1c4eeb`/38966
  - appH `99bd293b43734dbf8b7f8dcf63206918473fe5f7`/1764521 (= ledger 222 POST)
  - ch02 `57a64d7e105cf50ea91aa762fb194bd0847c0b22`/23776
- **Read in full:**
  - ch03 L90-418 (def:matrix-coords, eq:Smatrix, matter paragraph, def:matrix-coords-ext, Presentation B, ass:frame-lock, ass:dictionary, rem:ch3-moyal-check) and ch03 L895-935
  - appH L3089-3323 (sign of the quartic transfer, item 218 modular group, item 219 reflection, item 220 rotation positivity, item 221 finite N, Missing step A)
  - appH L6050-6159 (B: normalisation, gauge parameter, fermionic content, fermion gluing, spin/contact, replica prescriptions, (6,2) next order, cone log coefficient, contact terms, content dependence, bundle curvature)
  - appH L7885-7893 (D one loop about commuting matrices)
  - appH L8021-8036 and L8184-8197 (E ledger label, regulated integral, other signatures incl. (iv) and P1/P2)
  - appH L9272-9290 (F supertrace and supertrace at an arbitrary fluctuation)
  - ch17 L705-775 (sec:ch17-done); ch04 L322-345 (ass:lorentzian); ch02 L495-505; ch09 L185-198; ch16 L172-186
  - 309 review-r2 relaxation list; ledger ## 221, ## 222
- **Read at sentence level only** (keyword windows from `register_scan.out`): appH 4721, 6708, 7844, 7883, 7935, 7942, 8219, 9051, 9066, 9077, 9366-9367, 9570.
- **Skimmed:** the remaining 400+ keyword hits (mostly "ghost" in the Ostrogradsky sense, and the Dirac-sector paragraphs of B at L4903-5304 and L6329-6735).
- **No full scan.** That is the gatekeeper's obligation under 3(c).

## Core-aspect register delta

The full register is in `core-register.md` (R1-R15). The aspects examined or changed are:

- **R1/R2** ch03:155, 182-186: `S_matter` unspecified. O2 would specify it.
- **R3** ch03:194-197: undocumented "matter term" contraction. O2 supplies it (`Gamma_I` contracted with `eta_{IJ}`).
- **R4** ch02:501-505: "bosonic at the microscopic level". Stale under every option. Its wording must change under O1 and O2 alike.
- **R5** appH 6065, 7888, 8035, 8195, 8219, 9272, 9367: "eq:Smatrix is bosonic". These conflict with R1. Under O1 reword to "not specified"; under O2 reword to "the matter term of Definition def:matter-content".
- **R6** appH 7935/7942: placeholder. Consistent with O1. Stale under O2, and the C/D slice computation becomes re-derivable.
- **R7** B content (6,2) = IKKT. Under O2, B's (6,2) is the core content and the other contents stay "parameters". The sentence "do not derive the content, the fermion coupling" changes meaning. The content becomes a definition and is still not derived, so no upgrade is allowed.
- **R9** E premise (P2). Emergence-critical. O2 must not include the Majorana reality condition, or E's signature selection becomes circular (see the ledger below).
- **R11** F: no Einstein-Hilbert term at the IKKT content in the Poisson class. This is the main cost of O2.
- **R14** cubic term. The O2 cancellation needs `C_{mu nu lambda} = 0`.

## Research and reasoning

### (i) Why H1 is not posed under the current core

H1 asks for "the one-loop contributions of the S_matter fermions". With `S_matter` unspecified, three things are not defined: the fermion species, their coupling to `X`, and their weight. The 309 setting contains only two transverse scalars, with V from the quartic term. A connection and ghost sector without fermions is defined by eq:Smatrix (background gauge), but it is the bosonic content. For that content the count `c_0 = D - 2 != 0` and the planar tadpole does not cancel (probe C3/C5, bosonic rows). So with the current core, H1's fermion half is undefined, and its bosonic half is computable but cannot cancel.

### (ii) Derivation of the content lemma (item 2 above)

- **Operators.** The species operators are `H_i = P^2(X) (x) 1 + Z_i(X)`, with `P^2 = sum_a ad_{X_a}^2` and `Z_i = Sigma_i^{ab} (x) ad[X_a, X_b]`. These are the forms of appH:9278 (Poisson limit) and appH:7888 (operators and finite matrices). Probe C1 checks the vector operator against the brute-force Hessian of the quartic term plus the background gauge term.
- **Second variation.** At a central background `ad[Xbar_a, Xbar_b] = 0`, so `Zbar_i = 0` and `R = (Pbar^2 + varsigma)^{-1}` is common to all species. Then
  `delta^2 [ (1/2) sum_i w_i Tr ln(H_i + varsigma) ]`
  ` = (1/2) sum_i w_i { Tr[R delta^2 H_i] - Tr[R delta H_i R delta H_i] }`.
- **Which terms survive.** `delta H_i = delta P^2 (x) 1 + Sigma_i (x) ad(delta F)` and `delta^2 H_i = delta^2 P^2 (x) 1 + Sigma_i (x) ad(delta^2 F)`. Terms with one `Sigma` carry `tr Sigma_i = 0`. What remains is
  - `(1/2) c_0 T_1`, with `T_1 = Tr[R delta^2 P^2] - Tr[R delta P^2 R delta P^2]`;
  - `-(1/2) sum_i w_i tr(Sigma_i^{ab} Sigma_i^{cd}) Tr[R ad(delta F_ab) R ad(delta F_cd)]`.
  So(D) invariance makes the second term `-(1/2) c_2 T_2`.
- **Group constants.** In the 12-plane, `tr_V(Sigma^{12} Sigma^{12}) = -2` and `tr_spinor = -s/4`. With weights 1 and -1/2 per spinor component this gives `c_2 = -2 + s/8`. The count is `c_0 = D - 2 - s/2`. Both vanish only for D = 10 and s = 16.
- **All orders in the Duhamel expansion at the IKKT content.** The identities for n <= 3 Sigma's (appH:9278, 7888) give `Gamma[Xbar + A] - Gamma[Xbar] = O(A^4)`. This is the argument of appH:7888-7892 with "central" in place of "zero" commutators. It is formal for operators: the constant block is infinite-dimensional, so traces are per unit volume and the regulator is either a common shift or a common window of `P^2`, as in appH:9278.
- **H1 consequence.** The item-221 self-energy is `M_N(p) = (2 g^2 / N^2) (G_N(0) - G_N(p))`. Its continuum analogue (the planar part `G(0)` and the nonplanar part `G(Theta p)`) is one of the terms in `T_1` for u along a transverse direction. Under O2 the full species sum replaces it by zero at the constant block. The resummed two-point function is then the Gaussian one with mass^2 `varsigma`. Item 219's Gaussian reflection positivity (m >= 0) and item 220's Laplace representation make the rotation form on time-zero fields nonnegative at one loop.
- **Literature on IKKT / NC SUSY UV-IR cancellation.** Abstracts were fetched live. Full texts were not read, so every item below is not independently verified beyond its abstract.
  - Matusis-Susskind-Toumbas, arXiv:hep-th/0002075: poles in Theta are absent in supersymmetric theories, and for 16 supercharges the anomalous effects "seem to be absent altogether".
  - Blaschke-Steinacker, arXiv:1109.3097, JHEP 1110:120 (2011): the one-loop IKKT effective action on 4D noncommutative branes is UV finite, and UV/IR mixing is "benign". SUSY breaking through compact extra dimensions can induce a gravitational action.
  - Hanada-Shimada, arXiv:1410.4503 (DOI 10.1016/j.nuclphysb.2015.01.016 as listed on the arXiv page): the commutative limit of 4d N=4 NC SYM is continuous to all orders.
  - Minwalla-Van Raamsdonk-Seiberg, arXiv:hep-th/9912072: UV/IR mixing. The abstract does not mention SUSY.
  - Blaschke-Steinacker-Wohlgenannt, arXiv:1012.4344: heat kernel of the matrix Dirac operator. Abstract only.
  - Steinacker's review arXiv:1003.4134 calls N=4 / D=10 IKKT "(almost) the unique model" without one-loop UV/IR mixing. This was seen only in a search snippet: not independently verified.
  - None of these is in `bib/namcg.bib` except IKKT1997 and the Steinacker entries already there. None is used in the draft manuscript text below.

### (iii) Signature and emergence (O2 design point)

- A Majorana-Weyl spinor exists only for `t in {1, 5, 9}` (appH:8193). If the core imposed the MW reality condition, it would presuppose E's premise (P2). E's selection `t in {1, 9}` would then follow from a core choice, which is circular and amounts to closure by scope for E.
- The draft below therefore defines the fermion term through the holomorphic bilinear `Psi^T C Gamma_I [X^I, Psi]` on a chiral 16 of the Clifford algebra of `eta_{IJ}`, with no reality condition. The Grassmann integral (Pfaffian) is defined without one. (P2) then stays a separate, imposed E-premise and is not discharged.
- The spinor index belongs to the Clifford algebra of the fixed form that "contracts matrix indices only" (def:matrix-coords-ext). No spin structure on an emergent manifold and no metric is introduced.

## Claim classification

| Claim | Class |
|---|---|
| Register R1-R15 and the "unspecified" vs "bosonic" inconsistency | established (reading) |
| `delta^2 Gamma = (1/2) c_0 T_1 - (1/2) c_2 T_2` at central backgrounds; `c_0 = D - 2 - s/2`, `c_2 = -2 + s/8` | established identity (exact algebra; formal for operators, common regulator) |
| At (D, s) = (10, 16): `Gamma[Xbar + A] - Gamma[Xbar] = O(A^4)` at the constant block | established corollary (same status as appH:7888-7892, formal for operators) |
| H1 one-loop planar obstruction absent under O2; rotation form nonnegative at one loop | conditional (O2 content, one loop, varsigma > 0, Pfaffian modulus, C = 0, constant block) |
| D = 3, 4, 6 contents do not cancel | numerical check (commuting stand-in), not a proof |
| Torus residual suppressed where the operator is positive | feasibility probe, not a result |
| SUSY NC literature | not independently verified (abstracts only) |
| O2 is the content the matrix model "must" have | not claimed. This is an author decision. |

## Structural impact and compatibility ledger

The commitments are taken from the current manuscript.

| Commitment (source) | O1 (leave unspecified) | O2 (D=10 IKKT content, no reality condition) | O3 (non-SUSY minimal fermions) |
|---|---|---|---|
| Metric emergent; `eta_{IJ}` contracts matrix indices only (ch03:210-212; ch03:91-93) | preserved | preserved by definition: the Clifford algebra of the same fixed form, no spin structure on an emergent manifold | preserved |
| ch17 full-GR matrix-derived criterion: D1 "field content stated", F "specified operators" (ch17:732-742) | **at risk**: cannot be met while `S_matter` stays open, so O1 is a deferral | the requirement to state content is met for the matrix sector. D1's derivation itself is untouched. | met for the stated content |
| Low-energy recovery of GR, `G_eff != 0` (ch17 F; ch08 thm:Geff) | unchanged | **at risk**: at this content the Lambda_UV^2 induced Einstein term vanishes in the Poisson class (appH:6104-6110, 9283 (i)). The Newton coefficient must come from mass supertrace / SUSY breaking or fuzzy extra dimensions (appH:6110, 9066, 9077; Steinacker2023). This is a new obligation on F. | an induced term survives (`N_tot != 0`), but H1 is not cancelled |
| ass:lorentzian / Problem E (P2) (appH:8195) | (P2) stays supplied content | conditionally preserved: (P2) stays an imposed premise, because the definition carries no MW reality. **If the author adds MW reality to the core, E's selection becomes circular**, so that variant is excluded. | no MW, so E's (P1)+(P2) route is lost |
| ass:dictionary (ch03:361-380) | unchanged | wording unchanged. New obligation: Presentation B has no fermion sector (eq:Smicro is bosonic), so the dictionary must also carry the fermions to the Poisson-limit Dirac fields used in B (appH:6065). | same obligation |
| def:matrix-coords-ext, D >= 4 (ch03:188-221) | unchanged | O2 fixes D = 10 for the matter term. The six transverse coordinates become mandatory IR fields that must be gapped or decoupled (appH:9066). This is an obligation. | D free |
| Cubic term `C_{mu nu lambda}` (ch03:150-153) | unchanged | the one-loop cancellation holds for C = 0. Supersymmetry with C != 0 is not examined. | n/a |
| B (6,2) results (appH:6065-6149) | stay parameter studies | the (6,2) content becomes the core content. The results stay conditional on replica, state and gluing. No passage may be upgraded. | contents must be recomputed |
| D one loop (appH:7888-7892) | stays "supplied input" | becomes a statement about the core action, still conditional | the commuting-background cancellation is lost |
| Spacetime emergent (hard invariant) | yes | yes | yes |

Downstream stale passages under O2, all to be reworded in a follow-up package after the author's decision:
- ch02:501-505
- appH:6065 "The displayed action is bosonic."
- appH:7888, 8035, 8195 ("(P2) is supplied content, since Equation~\eqref{eq:Smatrix} is bosonic"), 8219, 9272 ("Supply, as an input not contained in the class"), 9367
- appH:7935/7942 "symbolic placeholder that has never been specified"
- appH:9283 "fermions are not part of the class": keep, but it becomes a scope remark

Under O1, the R5 phrases "is bosonic" must become "has an unspecified matter term", and ch02:501-505 must be reworded.

No `\ref` breaks. The new labels `def:matter-content` and `eq:Smatter` are unused (grep: none). The ledger entries affected are 221 (H1 wording) and the B/D/E/F items that cite "input" content. No ledger edit is proposed here.

## Proposed changes

These are drafts, not for integration until the author decides. Bytes are verified against the current tree; the anchors below occur exactly once.

### Option O2, ch03 insertion

Anchor (count 1 in ch03 `b6998ecd`): insert immediately before `\section{Presentation B: the covariant condensate action}`. The preceding text is `  metric of Assumption~\ref{ass:emergent-op}.` followed by `\end{definition}` and a blank line.

```latex
\begin{definition}[Matter term]
  \label{def:matter-content}
  In Definition~\ref{def:matrix-coords-ext} with \(D=10\) and with the
  indices of the quartic term of~\eqref{eq:Smatrix} read as \(I,J\),
  the matter term is
  \begin{equation}
    \label{eq:Smatter}
    S_{\mathrm{matter}}(\Psi,\hat X)
    =-\frac{1}{2g_{\mathrm{YM}}^2}\,
     \mathrm{Tr}\bigl(\Psi^{\mathrm T}\mathcal C\,\Gamma_I
       [\hat X^I,\Psi]\bigr),
  \end{equation}
  where \(\Psi\) has Grassmann-odd matrix entries and one chiral spinor
  index of sixteen components of the Clifford algebra
  \(\{\Gamma^I,\Gamma^J\}=2\eta^{IJ}\), and \(\mathcal C\) is a
  charge-conjugation matrix for which \(\mathcal C\Gamma_I\) is
  symmetric on that chirality. Integrating out \(\Psi\) gives the
  Pfaffian of this bilinear form. With \(C_{\mu\nu\lambda}=0\) the
  action~\eqref{eq:Smatrix} then has the form of the matrix model
  of~\cite{IKKT1997}. No reality condition on \(\Psi\) is part of this
  definition. The spinor index belongs to the Clifford algebra of the
  constant form \(\eta_{IJ}\), which contracts matrix indices only; the
  definition adds no fundamental metric and no spin structure on the
  emergent manifold.
\end{definition}

```

Kept: the ch03:182-186 paragraph (Weyl-map matter for the ch14 sources) and eq:Smatrix as printed. The sign and normalisation of the `Psi` term are conventions (`Psi -> i Psi`); the draft follows the IKKT1997 form.

### Option O1, ch03 sentence

Append to the paragraph that ends `The existence of such a map is enough for now.`:

```latex
The matter term of~\eqref{eq:Smatrix} is not specified in this book:
neither its field content nor the statistics of \(\Psi\) is fixed, and
computations that need fermions supply their content as an input.
```

### Either option, appH draft paragraph (derivation; Problem A)

Insert before the once-occurring anchor `\paragraph{Missing step.}` + CRLF + `Either route of the Problem~A item`. The wording below is the O1 ("supplied as input") form. Under O2, replace the clause "an input since the matter term of Equation~\eqref{eq:Smatrix} is not specified" with "the matter term of Definition~\ref{def:matter-content}".

```latex
\paragraph{The one-loop self-energy at the constant block with the content of the ten-dimensional matrix model (conditional; not closure).}
Keep the constant block of the preceding paragraphs, read in Definition~\ref{def:matrix-coords-ext} with \(D=10\), the transverse coordinates vanishing in the background, the Euclidean contraction and \(C_{\mu\nu\lambda}=0\).
Supply the content of~\cite{IKKT1997}, an input since the matter term of Equation~\eqref{eq:Smatrix} is not specified, with the operators \(H_i\), the weights \(w_i\) and the effective action \(\Gamma_\varsigma\) of the paragraph on one loop about commuting matrices in Section~\ref{sec:status-D}: background Feynman gauge, one shift \(\varsigma>0\) common to all species, and no phase of the fermion determinant.
At the constant block \([\bar X^a,\bar X^b]\) is a multiple of the identity, so \(\mathrm{ad}[\bar X_a,\bar X_b]=0\), each \(\mathrm{ad}[\hat X_a,\hat X_b]\) is of first order in \(A=\hat X-\bar X\), and \(R=(-\Box_{\bar X}+\varsigma)^{-1}\) is the same for all species.
Since the generators \(\Sigma_i\) are traceless, the second variation is exactly
\[
\delta^2\Gamma_\varsigma=\tfrac12c_0\,T_1(A)-\tfrac12c_2\,T_2(A),
\]
with the species-independent traces \(T_1=\operatorname{Tr}[R\,\delta^2(-\Box)]-\operatorname{Tr}[R\,\delta(-\Box)\,R\,\delta(-\Box)]\) and \(T_2=\sum_{a<b}\operatorname{Tr}[R\,\mathrm{ad}\,\delta F_{ab}\,R\,\mathrm{ad}\,\delta F_{ab}]\), \(F_{ab}=[\hat X_a,\hat X_b]\), the count \(c_0=\sum_iw_id_i\) and the weighted index \(c_2\), the coefficient of the rotation-invariant form in \(\sum_iw_i\operatorname{tr}(\Sigma_i^{ab}\Sigma_i^{cd})\).
For a \(D\)-component vector, the ghosts and \(s\) spinor components of weight \(-\tfrac12\) with the Clifford coupling, \(c_0=D-2-\tfrac s2\) and \(c_2\) is proportional to \(s-16\), so both vanish exactly for \(D=10\), \(s=16\), the content above; for the count-balanced contents \(D=3,4,6\) the second variation about commuting matrices, where the same algebra holds, is nonzero (numerical).
With this content the species identities with up to three factors give, formally for operators,
\[
\Gamma_\varsigma[\bar X+A]-\Gamma_\varsigma[\bar X]=O(A^4)
\]
at every fixed \(\varsigma>0\), so the one-loop self-energy of every fluctuation about the constant block vanishes, its planar and nonplanar parts together, and so does the one-loop cubic vertex.
For two transverse components \(u\) and \(v\), whose commutator square is the term \(V\) of the paragraph on rotation positivity, the planar part that dominates in the clock-and-shift regularisation of the preceding paragraph is therefore cancelled at this content, and the resummed one-loop two-point function is the Gaussian one with \(\varsigma\) in place of \(m^2\), whose rotation form on the time-zero fields is nonnegative by the paragraph on the reflection of the Gaussian fluctuation measure.
That regularisation does not preserve the cancellation: no finite matrices have central nonzero commutators, and the Hermitian clock-and-shift matrices have non-central commutators and are not a stationary point of the quartic term.
These statements are for the constant block, one loop, the content and regulator stated and the modulus of the fermion determinant; they do not treat the limit \(\varsigma\to0\), a regularisation at finite \(N\) that keeps the cancellation, higher loops, nonconstant backgrounds, the cubic term, the Lorentzian contraction or the interacting measure, and beyond the Gaussian order the reconstruction remains an input.
They do not derive Assumption~\ref{ass:dictionary}, and this paragraph does not close Problem~A.
```

The paragraph uses only verified labels: `def:matrix-coords-ext`, `eq:Smatrix`, `sec:status-D`, `ass:dictionary`, and `IKKT1997` in the bib. Before ACCEPT, the integrator round must produce a payload_kit splice and a compile certificate, including a right-margin check of the two displays. The `T_2` definition is the longest inline formula; split it into a display if build_check flags it.

Retirement and redaction list (follow-up package, after the decision): R4 (ch02:501-505) and the R5 phrases. No passage is deleted in this round.

## Verification scripts

All are in `proposals/311-core-smatter-field-content/`. Each run was capped with `timeout`.

- **`register_scan.py`** produces **`register_scan.out`**: a keyword scan of every `chapters/*.tex` file for the register (473 hit lines). It is mechanical and makes no claim of reading.
- **`probe_311.py`** produces **`probe_311.out`**:
  - C1: vector operator `P^2 + 2 ad F` vs brute-force Hessian of quartic term + background gauge term: 1109.6096 vs 1109.6086, finite-difference error. PASS.
  - C2: SO(10) chiral blocks satisfy the Clifford relation. PASS.
  - C3 (commuting background, N=4, s=0.5): bosonic second variation +10.40, full IKKT content +5.4e-8. This reproduces appH:7892 and is the positive control showing the code detects cancellation.
  - C4 (**feasibility probe, not a result**): fuzzy-torus background.
    - Rows where `H_V + s` has non-positive eigenvalues are not meaningful. That is every s=0.01 row, and s=1 at N <= 5.
    - Meaningful rows (s=1): N=7 gives |full/bos| = 1.8e-2, 1.7e-2, 1.5e-1 for p = (1,0), (1,1), (3,0). N=9 gives 4.4e-3, 3.0e-3, 2.1e-2.
- **`probe_311_content.py`** produces **`probe_311_content.out`**:
  - C5: count-balanced D=3, 4, 6 give a nonzero full second variation. D=10 Weyl-16 gives 3.6e-8.
  - C6 control: D=10 Dirac-32 gives full = -bosonic exactly, as linearity in the content requires.
- **`check_torus_eom.py`** produces **`check_torus_eom.out`**: the torus eom residual is `4 sin^2(pi/N)` relative to `X_a`, and the commutators are non-central (N = 3 ... 15).

Symbolic and numerical output is a check, not a proof. The lemma in item 2 is the algebra in Research (ii).

## Decisions Taken

These are routine only. Probe conventions: Euclidean, vector weight 1/2 on ln det, ghost -1, spinor -1/4 on ln det(M^dag M), common shift. The torus is the Hermitian embedding of the clock and shift matrices of one factor (plus one two-factor N=3 run). u is a symmetrised Weyl element along transverse direction 5. The draft text omits the probe numbers.

## Milestone assessment

- **M5 applies.** This proposes a structural change to the core (a specified matter term, D = 10) and needs an author decision among materially different designs.
- **M2 possibly.** It is a bounded no-go: within the stated class, no content other than (10, 16) cancels the constant-block one-loop self-energy. The manuscript keeps that route open implicitly (B treats other contents as parameters; 309 lists H1 without a content).
- **M3 candidate, low severity, for the gatekeeper to judge.** The integrated phrase "Equation~\eqref{eq:Smatrix} is bosonic" (six places) is not supported by the printed `S_matter(Psi, X)`. No implication chain depends on it, because each such passage supplies the fermions as input anyway.

## Status-label recommendation

None. Problem A stays OPEN / CRITICAL PATH for the matrix-derived label / PROGRAMME CONDITIONAL. O2 would not change any label of B, C, D, E, F or N either.

## Author decision needed

**Decision:** what the core says about `S_matter` in eq:Smatrix.

- **O1. Leave it unspecified.** Make "unspecified" explicit, retire the "bosonic" readings, and record that H1's fermion half is not posed.
  - Cost: H1 stays unposed as a core question, and the ch17 D1/F requirement to state content stays unmet.
  - The appH derivation paragraph can still be integrated with the content "supplied as input", like appH:7888.
- **O2. Fix it to the D = 10 IKKT content** (one chiral 16-component Grassmann spinor, `Psi^T C Gamma_I [X^I, Psi]`, holomorphic bilinear, no Majorana reality condition), with C = 0 for the stated cancellation.
  - Gains: H1 becomes posed and, at one loop on the constant block, resolved positively. The core matches what B, D, E and F already use. D1's "content stated" is met for the matrix sector.
  - Costs:
    - The Poisson-class Lambda_UV^2 Newton term vanishes, so F must obtain `G_eff` from SUSY breaking or extra-dimensional structure (new F obligation).
    - The six transverse coordinates become mandatory IR fields.
    - D is fixed to 10.
    - The dictionary must carry a fermion sector into Presentation B.
  - **O2-MW variant (with Majorana-Weyl reality): excluded.** It would make Problem E's selection of `t in {1, 9}` circular.
- **O3. Non-supersymmetric minimal fermions.** This is consistent with emergence, but within the stated class it cannot cancel the one-loop planar term (`c_0` and `c_2` cannot both vanish). So it does not serve H1, and for H1 it is dominated by O2.
- **O4 (forced by the register, under any option).**
  - (a) Reconcile "unspecified" with "bosonic" (R4/R5).
  - (b) Record that the H1 cancellation requires central commutators plus a common regulator, which the item-221 finite-N torus lacks. A cancellation-preserving regularisation is a new open sub-step whichever content is chosen.

**Recommendation: O2 (no reality condition, C = 0 for the cancellation statement), together with O4.**

- It is the smallest core change that makes H1 well posed and dissolves the item-221 obstruction at one loop.
- It turns six "supplied input" qualifications into a stated core action without upgrading any result.
- It meets the ch17 "field content stated" wording for the matrix sector.
- It keeps spacetime emergent and E's (P2) separate.

The F cost (no Lambda_UV^2 Newton term at the SUSY content) is real, and it is already recorded in appH:6104-6110 and 9283. It moves the `G_eff` question to SUSY breaking, which ch17 F has to face under any content. If the author prefers not to commit the core yet, take O1 + O4 and integrate the appH paragraph in its "input" wording. That records the mathematics without the structural change.

## Remaining open step

- **Under either core:**
  - A cancellation-preserving regularisation of the constant block at finite N, or a continuum window argument made non-formal (trace class per unit volume).
  - The limit `varsigma -> 0`.
  - The Pfaffian phase.
  - Two loops and beyond (one-loop vanishing does not give positivity of the interacting measure).
  - Nonconstant backgrounds (route (b) sub-problem 1).
  - The cubic term.
  - Item 217's input (i) beyond the Gaussian order.
- **Under O2 additionally:**
  - F's `G_eff` from SUSY breaking or extra dimensions.
  - The IR fate of six transverse scalars.
  - The fermion sector of the dictionary.
  - The rewording package for R4/R5/R6.
- **Original A target:** route (a) or (b) of appH:3293-3323. Unchanged and OPEN.

## Special instructions for the gatekeeper

- **Rule 3(c) is triggered.** This package changes a definition (`S_matter` / def:matter-content) and the scope of def:matrix-coords-ext (D = 10 for the matter term). A full scan of every current `chapters/**/*.tex` file is mandatory for your verdict.
- **Re-derive these:**
  - the second-variation decomposition `(1/2) c_0 T_1 - (1/2) c_2 T_2`, including the vanishing of single-`Sigma` terms;
  - `c_2 proportional to s - 16`, with the 12-plane traces -2 (vector) and -s/4 (spinor);
  - the reduction of the O(A^4) statement to appH:7888's species identities at central rather than zero commutators.
- **Re-run, at off-default parameters:** `probe_311.py` and `probe_311_content.py` (for example other s, N, seeds). Treat C4 as a probe only.
- **Must not be asserted:**
  - that O2 derives the content;
  - that H1 positivity holds beyond one loop or for the interacting measure;
  - that the finite-N clock-and-shift regularisation cancels;
  - that any SUSY-literature claim is verified beyond its abstract;
  - that E's signature is discharged;
  - that O2 preserves the Lambda_UV^2 Newton coefficient (it does not, in the recorded class);
  - any status-label change.
- **Check:** the draft definition introduces no reality condition. The MW variant is excluded because of R9 circularity.
- **Integration stops for the author** whatever the verdict. Payload, splice and compile certificate are for a later round, after the author's decision.
