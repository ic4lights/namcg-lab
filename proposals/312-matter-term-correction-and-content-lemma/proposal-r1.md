# Proposal 312-matter-term-correction-and-content-lemma, round 1 (proposed ordinal 223)

This package carries the two option-independent items that review-r1 of package 311 sends to the normal pipeline
("Recommended disposition", "Corrected snippet"). It does not make the structural O1/O2 choice, which stays with
the author. The wording is O1-compatible throughout ("supplied as an input"), and `S_matter` is not fixed.

## Result

1. **PRIOR-CLAIM-ERROR correction (M3, low severity).**
   - Five appH passages and ch02:502-505 read the matrix action, Equation `eq:Smatrix`, as bosonic. They contradict
     ch03:155, where `S_matter(Psi, X)` is printed but unspecified, and appH:3584/7935 ("not specified",
     "symbolic placeholder").
   - Each "is bosonic" clause becomes "the matter term of ... is not specified".
   - ch02's two sentences claim that the microscopic theory is bosonic and that fermions are "not needed to obtain
     G_mu nu". They are replaced by the sentence from the 311 review. The second claim was a tier error: the B
     paragraphs at appH:6065-6098 show that the fermion content changes c_T and c_A.
   - No implication chain changes, because every affected passage already supplies its fermions as an input.

2. **Content lemma (conditional paragraph under Problem A).** At the constant block with D = 10, with the IKKT
   content supplied as an input, a common shift varsigma > 0 and the modulus of the fermion determinant:
   - the one-loop second variation is exactly `delta^2 Gamma = 1/2 c0 T1 - 2 c2 T2`, with `c0 = D - 2 - s/2` and
     `c2 = (s - 16)/8`;
   - `T2 = -sum ||R^{1/2} ad deltaF R^{1/2}||^2` is definite. So in the stated class, the count-balanced contents
     D = 3, 4, 6 give a nonzero second variation (exact, not numerical);
   - at (10, 16), `Gamma[Xbar + A] - Gamma[Xbar] = O(A^4)` formally. This is IKKT1997 §3.2 applied to a
     fluctuation;
   - the one-loop self-energy of every fluctuation therefore vanishes, the six transverse components included;
   - in particular, the continuum counterpart at the constant block of item 221's dominant planar part is
     cancelled. At fixed varsigma > 0, the resummed one-loop two-point function of two transverse components is
     the m = 0 Gaussian one. Its rotation form is nonnegative by item 219;
   - the finite-N clock-and-shift regularisation does not carry the argument.

   This is a conditional sub-lemma for route (b), sub-problem 2, and nothing is closed. Problem A stays OPEN /
   CRITICAL PATH for the matrix-derived label / PROGRAMME CONDITIONAL.

## Target and status

- **Problem A** (appH:16-17, re-read): "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label.
  Completion: PROGRAMME CONDITIONAL."
  - Original target: the Missing step, appH:3293-3323 (PRE). It asks for route (a), a derivation of
    ass:dictionary, or route (b). Route (b) includes sub-problem 2: an error-controlled identification of the
    `K_0` inclusion with the modular Hamiltonian, for the general non-quadratic matrix model.
  - This package feeds that sub-problem one step: one-loop positivity of the two-point function at the constant
    block. It does so only under supplied content.
- **Touched by the correction only (wording; no label):**
  - B (appH:6065; label line appH:3329 "Status: OPEN. Priority: CRITICAL PATH. Completion: ...");
  - D (appH:7888);
  - E (appH:8035, 8195);
  - F (appH:9367);
  - ch02 (sec:ch2-omits).
- **Chapter 17** (ch17:732-742): D1 "the field content stated", and F "computed from the specified operators".
  These are untouched. Under O1 they remain unmet as far as the matter content goes. This is recorded and not
  changed.
- **Classification:** PROGRAMME-CONDITIONAL (supplied content). Nothing here is DERIVED for the programme.
- **Discrepancies:** none between the ledger and ch17 for A. 311 review F6/F7 corrected the register counts, and
  this package uses the corrected counts.

## Source reading

**Digest + targeted reads. No full scan.** This package changes a scope passage (ch02 statement), so the
gatekeeper's 3(c) full scan applies.

**Read in full:**
- 311: review-r1.md, proposal-r1.md, sme-consult-r1.md, probe_311_content.py/.out, check_torus_eom.py/.out,
  notes.md.
- appH 3154-3324: items 219, 220, 221 and the A Missing step.
- appH 6018-6065 context (B Poisson-limit class), 7885-7892 (D one loop), 8035, 8195, 9272-9283 (F species sums
  and operator normalisation), 9355-9367.
- ch02 485-515; ch03 140-200 (eq:Smatrix, matter paragraph, def:matrix-coords-ext); ch17 725-745.

**Other checks:**
- Grep of every "is bosonic", "displayed action", "not needed to obtain" and "bosonic at the" in chapters/*.tex.
- `label_index.py` for eq:Smatrix, app:status, def:matrix-coords-ext, sec:status-D and ass:dictionary. Each is
  defined once, and all are used elsewhere.
- IKKT1997 §3.2: I read eqs. (3.14)-(3.18) and the text of (3.51) myself, in the local text extract the SME made
  (scratchpad `p1/ikkt.txt`).
- arXiv record hep-th/9612115 fetched: Ishibashi, Kawai, Kitazawa, Tsuchiya, "A Large-N Reduced Model as
  Superstring", Nucl. Phys. B498 (1997) 467-491, DOI 10.1016/S0550-3213(97)00290-3.

**PRE pins (re-hashed 2026-12-28):**
- appH `99bd293b43734dbf8b7f8dcf63206918473fe5f7` / 1764521 (= the given pin)
- ch02 `57a64d7e105cf50ea91aa762fb194bd0847c0b22` / 23776
- bib `6a035774a5b604ba35f4a6c2404a026abdbab0d7` / 46513

All three are CRLF in the working tree.

## Research and reasoning

### (i) The "bosonic" passages: what is false and what replaces it

- ch03:155 prints `+S_matter(Psi, X^mu)` in eq:Smatrix, and ch03:182-186 leaves Psi unspecified. So
  "Equation~\eqref{eq:Smatrix} is bosonic" (appH 7888, 8195) and "that equation is bosonic" (8035) are false as
  stated.
- The replacement "the matter term of ... is not specified" is true under the current core and under O1. Under O2
  it would become "the matter term of Definition ...". That rewording belongs to a later package if the author
  chooses O2.
- **6065 and 9367 ("the displayed action is bosonic").**
  - Elsewhere in the manuscript, "the displayed action" mostly means eq:Smicro (Presentation B), which is
    bosonic.
  - But both paragraphs work in the Presentation-A Poisson limit:
    - 6065 adds "the Poisson limit of `Tr Psibar Gamma^mu [X_mu, Psi]`" (the class set at 6018: "Presentation A
      Poisson-limit paragraphs");
    - 9367 supplies the IKKT content to the matrix operators.
  - So the intended referent is eq:Smatrix, and under that reading the clause is false.
  - The replacement names eq:Smatrix explicitly and is true under every reading.
  - **Decision: apply both** (see Decisions Taken).
- **ch02.** "NAMCG ... is bosonic at the microscopic level" contradicts ch03. "[Fermionic matter] is not needed to
  obtain G_mu nu" contradicts appH:6065-6098: there c_T and c_A depend on n_D, and at the (6,2) content the
  Lambda^2 tensor coefficient vanishes. The review's replacement sentence states only what holds: the content is
  unspecified, it is supplied where needed, and it enters the induced coefficients.

### (ii) The content lemma (re-derived independently)

**Setting.** This follows appH:7888 (D one loop) and 9279 (normalisation).
- Species operators: `H_i = (-Box) (x) 1 + Sigma_i^{ab} (x) ad[X_a, X_b]`, summed over ordered pairs.
- Generators: for the vector, minus the vector generator; for the spinor, minus `1/4 [Gamma^a, Gamma^b]`.
- Weights: vector 1, ghost -2, one spinor of s components -1/2.
- Effective action: `Gamma = 1/2 sum_i w_i Tr ln(H_i + varsigma)`.

**Central background.** `ad Fbar = 0`, so every `H_i(0) = Pbar^2 (x) 1` and `R = (Pbar^2 + varsigma)^{-1}` is
common to all species. With `delta` the t-derivative along `Xbar + tA`:

`delta^2 [1/2 Tr ln H_i] = 1/2 ( Tr[R delta^2 H_i] - Tr[R deltaH_i R deltaH_i] )`,

where
- `deltaH_i = deltaP^2 (x) 1 + Sigma_i (x) K_ab`, with `K_ab = ad deltaF_ab`;
- `delta^2 H_i = delta^2 P^2 (x) 1 + Sigma_i (x) ad delta^2 F`.

The terms of this second variation sort as follows:
- **One generator.** These terms carry `tr Sigma_i = 0` and vanish.
- **No generator.** These give `1/2 c0 T1`, with `c0 = sum_i w_i d_i`.
- **Two generators.** These give `-1/2 sum_i w_i tr(Sigma^{ab} Sigma^{cd}) Tr[R K_ab R K_cd]`, summed over all
  ordered a, b, c, d.
  - Rotation invariance gives `sum_i w_i tr(Sigma^{ab} Sigma^{cd}) = c2 (d^ac d^bd - d^ad d^bc)`, with
    `c2 = sum_i w_i tr(Sigma^12 Sigma^12)`.
  - Using `K_ba = -K_ab`, the sum is `2 c2 sum_{a,b} Tr[R K_ab R K_ab] = 4 c2 T2`, with
    `T2 = sum_{a<b} Tr[R K_ab R K_ab]`.
  - Times -1/2 this gives **`-2 c2 T2`**. This is F1: the 311 draft's `-1/2 c2 T2` was too small by a factor of 4.

**Constants.**
- Vector: `(Sigma^12)_{cd} = -(d^1_c d^2_d - d^1_d d^2_c)`, so `tr(Sigma^12 Sigma^12) = -2`.
- Spinor: `Sigma^12 = -1/2 Gamma^1 Gamma^2`, so `(Sigma^12)^2 = -1/4` and the trace over s components is -s/4.
- Hence `c2 = 1·(-2) + (-1/2)(-s/4) = (s - 16)/8`, and `c0 = D - 2 - s/2`. Both vanish if and only if
  (D, s) = (10, 16).

**Definiteness of T2 (the exactness upgrade, F10; re-derived).**
- X and A are Hermitian, so `deltaF_ab` is anti-Hermitian, and so is `K_ab = ad deltaF_ab` on the
  Hilbert-Schmidt space. R is positive.
- Hence `Tr[R K R K] = -||R^{1/2} K R^{1/2}||_HS^2 <= 0`, with equality if and only if K = 0, that is
  `deltaF_ab` central.
- For count-balanced contents (c0 = 0, s = 2(D-2)): D = 3, 4, 6 give `c2 = -7/4, -3/2, -1`, all nonzero. So
  `delta^2 Gamma = -2 c2 T2 != 0` whenever deltaF is not central.
- This proves exactly what was "(numerical)" in 311. It is formal for operators at the constant block (traces per
  unit volume), and exact for finite matrices about commuting backgrounds.
- D = 3 lies outside def:matrix-coords-ext (D >= 4). The paragraph therefore states it "at a background with
  central commutators", which commuting matrices provide.

**O(A^4) at (10, 16).**
- In the Duhamel expansion in `Z_i = Sigma_i (x) ad F` about the common `P^2`, the n-th order term is a species
  constant times a species-independent trace (appH:9281).
- The terms with n = 0, 1, 2, 3 vanish by the species identities (count and up to three generators; appH:7888,
  9281).
- At a central background each `ad F` is O(A), so the terms with n >= 4 are O(A^4).
- This is IKKT1997 §3.2, which I checked myself:
  - eq. (3.14) has the same operators: the bosons, `P^2 + (i/2) F Gamma`, and the ghosts;
  - (3.17) gives vanishing for c-number `f_{mu nu}`;
  - (3.51) states that bosons and fermions "cancel each other to the third order in F".
- The fluctuation statement is a consequence of IKKT, and it is attributed as such (F10). No Sakai citation is
  used.

**H1 consequence (F2, F3 wording).**
- At D = 10, the transverse u and v of items 220/221 have tree operator `Pbar^2` (since `Fbar_{ai} = 0`), which is
  `S_2` with m = 0.
- The one-loop self-energy vanishes at every fixed varsigma > 0. So the resummed two-point function is the m = 0
  Gaussian one, and item 219 (3154-3199, stated for m >= 0; 3188 rotation positivity on R_a data) gives a
  nonnegative rotation form.
- varsigma is a regulator of the one-loop logarithm, not a mass (F2).
- The cancellation is a statement about the formal continuum constant block, not about item 221's clock-and-shift
  regularisation (F3). That regularisation cannot carry it: a commutator of finite matrices is traceless, so it is
  never a nonzero multiple of 1.
- 311's draft added a clause that the Hermitian clock/shift matrices "are not a stationary point of the quartic
  term". This holds for 311's probe embedding (4 sin^2(pi/N) residual). But item 221's regularisation does not
  specify such an embedding, so I dropped the clause rather than assert it for an object the manuscript does not
  define (narrowing; see Decisions).

**F5 cost recorded.** The paragraph says explicitly that the six transverse components get no one-loop mass at the
constant block. This is part of the lemma and does not depend on the option chosen. N0 = 0 (no Lambda^4 or
Lambda^2 term) is already recorded at appH:6065 (n_D = 2, N_s = 6) and 9272-9283, so it is not repeated.

### (iii) Comparison with the original target

The Missing step's sub-problem 2 needs an identification valid "for the general (non-quadratic) matrix model". This
package gives one-loop positivity data at the constant block only, under supplied content and a formal continuum
regularisation. It does not address the interacting measure, higher loops, varsigma -> 0, nonconstant backgrounds or
finite N. A stays open.

## Claim classification

| Claim | Class |
|---|---|
| "Eq:Smatrix is bosonic" (5 appH places) and ch02's "bosonic at the microscopic level ... not needed to obtain G_mu nu" contradict ch03:155 and appH:6065-6098 | established (reading) |
| `delta^2 Gamma = 1/2 c0 T1 - 2 c2 T2` at a central background | established identity: exact for finite matrices, formal for operators |
| `c0 = D - 2 - s/2`, `c2 = (s - 16)/8`; both zero if and only if (10, 16) | established (exact) |
| `T2 = -sum ||R^{1/2} K R^{1/2}||^2`; count-balanced D = 3, 4, 6 give nonzero second variation for non-central deltaF | established (exact; within the class vector + ghosts + one Clifford spinor) |
| `Gamma[Xbar + A] - Gamma[Xbar] = O(A^4)` at (10, 16), constant block | established corollary of IKKT1997 §3.2 plus the species identities; formal for operators |
| IKKT content | input (supplied, not derived; matter term not fixed) |
| One-loop resummed two-point function = m = 0 Gaussian, so the rotation form is nonnegative | conditional (content, one loop, fixed varsigma > 0, Pfaffian modulus, C = 0, constant block) |
| Finite-N regularisation keeping the cancellation, varsigma -> 0, higher loops, interacting measure | unresolved |

## Proposed changes

All edits are produced by `make_payload_r1.py`. Each old string occurs exactly once in PRE, which the kit's
`replace_once` asserts. The lines given are PRE line numbers.

### appH, E1 (line 6065, Problem B, "Fermionic content ..." paragraph, first sentence)
- Before: `The displayed action is bosonic. Add \(n_D\) Dirac fields`
- After: `The matter term of Equation~\eqref{eq:Smatrix} is not specified. Add \(n_D\) Dirac fields`
- The rest of the line is kept.

### appH, E2 (line 7888, Problem D, "\emph{One loop.}")
- Before: `Supply the content of~\cite{IKKT1997}, an input since Equation~\eqref{eq:Smatrix} is bosonic: the ten-component vector`
- After: `Supply the content of~\cite{IKKT1997}, an input since the matter term of Equation~\eqref{eq:Smatrix} is not specified: the ten-component vector`

### appH, E3 (line 8035, Problem E, regulated Lorentzian integral)
- Before: `the fermion content of~\cite{IKKT1997}, an input since that equation is bosonic, with`
- After: `the fermion content of~\cite{IKKT1997}, an input since the matter term of that equation is not specified, with`

### appH, E4 (line 8195, Problem E, (P1)/(P2))
- Before: `and (P2) is supplied content, since Equation~\eqref{eq:Smatrix} is bosonic.`
- After: `and (P2) is supplied content, since the matter term of Equation~\eqref{eq:Smatrix} is not specified.`

### appH, E5 (line 9367, Problem F, product backgrounds)
- Before: `supplied as an input since the displayed action is bosonic: the ten-component vector`
- After: `supplied as an input since the matter term of Equation~\eqref{eq:Smatrix} is not specified: the ten-component vector`

### ch02, E6 (lines 501-505, sec:ch2-omits, first item)

Kept: `  \item A complete development of spinor bundles and the Dirac` and the following items.

Before:
```latex
        operator. NAMCG as formulated in the source notes is bosonic
        at the microscopic level. Fermionic matter can be coupled to
        the emergent vierbein later; it is not needed to obtain
        \(G_{\mu\nu}\).
```
After:
```latex
        operator. The matter term of the matrix action,
        Equation~\eqref{eq:Smatrix}, is not specified in this book;
        computations in Appendix~\ref{app:status} that need fermions
        supply their content as an input, and that content enters the
        induced coefficients computed there.
```

### appH, P1: new paragraph under Problem A

- Placed after item 221's paragraph, which ends `They do not derive Assumption~\ref{ass:dictionary}, and this
  paragraph does not close Problem~A.` (PRE 3291), and the blank line (PRE 3292).
- Inserted immediately before the unique anchor `\paragraph{Missing step.}` CRLF
  `Either route of the Problem~A item of Section~\ref{sec:ch17-done}:` (PRE line 3293, count 1).
- Canonical splice: the payload ends with CRLF CRLF.
- Source: `payload_src_r1.tex`.

```latex
\paragraph{The one-loop self-energy at the constant block with the content of the ten-dimensional matrix model (conditional; not closure).}
Keep the constant block of the preceding paragraphs, read in Definition~\ref{def:matrix-coords-ext} with \(D=10\), the transverse coordinates vanishing in the background, the Euclidean contraction and \(C_{\mu\nu\lambda}=0\).
Supply the content of~\cite{IKKT1997}, an input since the matter term of Equation~\eqref{eq:Smatrix} is not specified, with the operators \(H_i\), the weights \(w_i\) and the effective action \(\Gamma_\varsigma\) of the paragraph on one loop about commuting matrices in Section~\ref{sec:status-D}: background Feynman gauge, one shift \(\varsigma>0\) common to all species, and no phase of the fermion determinant.
At the constant block \([\bar X^a,\bar X^b]\) is a multiple of the identity, so \(\mathrm{ad}[\bar X_a,\bar X_b]=0\), each \(\mathrm{ad}[\hat X_a,\hat X_b]\) is of first order in \(A=\hat X-\bar X\), and \(R=(-\Box_{\bar X}+\varsigma)^{-1}\) is the same for all species.
Let \(\delta\) and \(\delta^2\) be the first and second derivatives along \(\bar X+tA\) at \(t=0\), and \(F_{ab}=[\hat X_a,\hat X_b]\).
Since the generators \(\Sigma_i^{ab}\) are traceless, the terms with one generator drop out, and the second variation is exactly
\[
\delta^2\Gamma_\varsigma=\tfrac12c_0\,T_1(A)-2c_2\,T_2(A),
\]
with the species-independent traces
\[
T_1=\operatorname{Tr}[R\,\delta^2(-\Box)]-\operatorname{Tr}[R\,\delta(-\Box)\,R\,\delta(-\Box)],
\qquad
T_2=\sum_{a<b}\operatorname{Tr}[R\,\mathrm{ad}\,\delta F_{ab}\,R\,\mathrm{ad}\,\delta F_{ab}],
\]
the count \(c_0=\sum_iw_id_i\), with \(d_i\) the number of components of species \(i\), and the index \(c_2=\sum_iw_i\operatorname{tr}(\Sigma_i^{12}\Sigma_i^{12})\), the coefficient of the rotation-invariant form \(\delta^{ac}\delta^{bd}-\delta^{ad}\delta^{bc}\) in \(\sum_iw_i\operatorname{tr}(\Sigma_i^{ab}\Sigma_i^{cd})\).
For a \(D\)-component vector of weight \(1\), the ghosts of weight \(-2\) and one spinor of \(s\) components of weight \(-\tfrac12\) with the Clifford coupling, \(\operatorname{tr}(\Sigma^{12}\Sigma^{12})\) is \(-2\) for the vector and \(-s/4\) for the spinor, so \(c_0=D-2-\tfrac s2\) and \(c_2=(s-16)/8\); both vanish exactly for \(D=10\), \(s=16\), the content above.
Since \(\mathrm{ad}\,\delta F_{ab}\) is anti-Hermitian and \(R\) is positive,
\[
T_2=-\sum_{a<b}\bigl\|R^{1/2}\,\mathrm{ad}\,\delta F_{ab}\,R^{1/2}\bigr\|^2,
\]
which vanishes only if every \(\delta F_{ab}\) is central; for the count-balanced contents \(D=3,4,6\) with \(s=2(D-2)\), where \(c_0=0\) and \(c_2\neq0\), the second variation \(-2c_2T_2\) at a background with central commutators is therefore nonzero whenever \(\delta F\) is not central.
With the content above the species identities with up to three factors give, formally for operators,
\[
\Gamma_\varsigma[\bar X+A]-\Gamma_\varsigma[\bar X]=O(A^4)
\]
at every fixed \(\varsigma>0\), so the one-loop self-energy of every fluctuation about the constant block vanishes, its planar and nonplanar parts together, and so does the one-loop cubic vertex; in particular the six transverse components receive no one-loop mass there.
This is the one-loop cancellation of~\cite[Section~3.2]{IKKT1997} for commutators that are multiples of the identity, to third order in the field strength, applied to a fluctuation \(A\), each commutator then being of first order in \(A\).
For two transverse components \(u\) and \(v\), whose commutator square is the term \(V\) of the paragraph on rotation positivity, the continuum counterpart at the constant block of the planar part that dominates in the clock-and-shift regularisation of the preceding paragraph is therefore cancelled at this content, together with the nonplanar part, and at every fixed \(\varsigma>0\) the resummed one-loop two-point function is the Gaussian one with \(m=0\), whose rotation form on the time-zero fields is nonnegative by the paragraph on the reflection of the Gaussian fluctuation measure.
That regularisation does not carry this argument, since a commutator of finite matrices is traceless and so no finite matrices have nonzero central commutators.
The content is supplied, not derived, and no matter term of Equation~\eqref{eq:Smatrix} is fixed by it.
These statements are for the constant block, one loop, the content and regulator stated and the modulus of the fermion determinant, and the statement on other contents is for the class of a vector, the ghosts and one Clifford-coupled spinor; they do not treat the limit \(\varsigma\to0\), a regularisation at finite \(N\) that keeps the cancellation, higher loops, nonconstant backgrounds, the cubic term, the Lorentzian contraction or the interacting measure, and beyond the Gaussian order the reconstruction remains an input.
They do not derive Assumption~\ref{ass:dictionary}, and this paragraph does not close Problem~A.
```

**Relation to the 311 draft. All corrected snippets are applied:**
- **F1:** `-2c_2`; `c_2=(s-16)/8` with its definition; delta defined.
- **F2:** m = 0, at every fixed varsigma > 0.
- **F3:** "continuum counterpart ... together with the nonplanar part"; "does not carry this argument".
- **F10:** the IKKT §3.2 attribution sentence, verbatim from the review; no Sakai citation.
- **Optional D = 3, 4, 6 exactness:** applied, re-derived in Research (ii), with the definiteness display.
- **F5:** the transverse-mass sentence is added.
- **F4** concerns the O2 definition only and is not applicable here (no definition is drafted).

**Bibliography.** IKKT1997 is already in `bib/namcg.bib` (line 102), with authors Ishibashi, Kawai, Kitazawa,
Tsuchiya; Nucl. Phys. B 498, 467, 1997. No bib edit is needed.
- `citecheck`: `IKKT1997  NO-IDENTIFIER  not independently verified` (the entry has no doi/eprint field).
- Verified by hand against arXiv hep-th/9612115 (journal ref Nucl. Phys. B498 (1997) 467-491; DOI
  10.1016/S0550-3213(97)00290-3). The metadata matches.
- Adding the eprint/doi fields is optional and is not proposed (smallest change).

**Labels.** All `\ref`/`\eqref` targets are defined exactly once: def:matrix-coords-ext, eq:Smatrix, sec:status-D,
ass:dictionary, app:status. No new label.

**Stale passages elsewhere.**
- No other "is bosonic", "bosonic at the" or "not needed to obtain" claim remains in chapters/ (grep).
- The "no matter term" truncations (311 F6) are valid as written and are left unchanged.
- Ledger items 221/222 are unaffected.

## Verification scripts

All are in `proposals/312-matter-term-correction-and-content-lemma/`. Each run was capped at 10 minutes or less.

**`verify_312_lemma.py`, output in `verify_312_lemma.out`:**
- **L1.** From explicit Clifford and vector generators: `c0 = D - 2 - s/2`, `c2 = (s - 16)/8`, and the full
  rotation-invariant tensor identity for all index tuples (dev 0). Contents checked: (4, bosonic), (4, Dirac 4),
  (6, Dirac 8), (6, Weyl 4), (8, Dirac 16), (10, Weyl 16), (10, Dirac 32), (3, Dirac 2).
- **L2.** `delta^2 Gamma = 1/2 c0 T1 - 2 c2 T2` against a 5-point finite-difference second derivative of
  `1/2 sum w ln det(H_i + varsigma)`.
  - Range: 10 cases, N = 3, 4; varsigma = 0.05 to 1.7; distinct seeds.
  - Relative error 1e-11 to 6e-9.
  - At (10, 16), num = 8e-8 / 7e-8 (zero to FD accuracy).
  - Off (10, 16), the second variation is nonzero.
- **Tooth A (old normalisation).** The 311 draft's `-1/2 c2 T2` fails with a relative error of 0.75 (0.49 for
  Dirac 32) wherever c2 != 0.
- **Tooth B (centrality is load-bearing).** At a non-central random Hermitian background, the formula fails by a
  relative difference of 1.55 (D = 4) and 1.00 (10, 16).
- **L3.** `T2 = -sum ||R^{1/2} K R^{1/2}||^2 < 0` in every case, to 1e-9.
- **L4 (sympy).** `c0 = c2 = 0` if and only if (D, s) = (10, 16). For count-balanced D = 3, 4, 6: c0 = 0 and
  c2 = -7/4, -3/2, -1.

**`make_payload_r1.py`, output in `make_payload_r1.out`:**
- PRE pins for the three files;
- E1-E6 via `replace_once`;
- P1 via `splice_before`;
- kit guards with every positive control: 150 `CTRL-FIRED`, none DEAD;
- escape survival for every fragment and the paragraph;
- package guards, each with its own fired control:
  - Status/Priority/Completion lines unchanged (17 in appH);
  - no "is bosonic" in POST of appH and ch02 (PRE had 5 and 1);
  - CRLF only;
  - byte accounting.

**`cert_r1.out`:** the out-of-repo certificate (`payload_kit.py cert`) for both spliced files.

**Reproduction pack** (run from the repository root):
```
python proposals/312-matter-term-correction-and-content-lemma/verify_312_lemma.py
  expected: 53 PASS lines, last line "RESULT: ALL PASS"; L1 lines show c2=(s-16)/8; TOOTH lines PASS
python proposals/312-matter-term-correction-and-content-lemma/make_payload_r1.py
  expected (excerpt):
  PRE   chapters/appH-microscopic-proofs.tex sha1 99bd293b43734dbf8b7f8dcf63206918473fe5f7 1764521 B
  PRE   chapters/ch02-preliminaries.tex sha1 57a64d7e105cf50ea91aa762fb194bd0847c0b22 23776 B
  PRE   bib/namcg.bib sha1 6a035774a5b604ba35f4a6c2404a026abdbab0d7 46513 B
  payload guards: CLEAN   (x7)      CTRL-FIRED x150, no CTRL-DEAD
  E1 ... PRE-line 6065: -57 +89 B ; E2 7888: -118 +143 ; E3 8035: -85 +110 ; E4 8195: -75 +100 ;
  E5 9367: -84 +116 ; E6 ch02 502: -228 +311
  PRE   sha1 b6587d57984e224a7a399fd93d688b26afa38a65  1764660 B   (appH after E1-E5, before splice)
  INS   sha1 3ac0d0c9a520b3fffd4840d21995e6e703ad5b66  4965 B  CRLF=34
  POST  sha1 8869d13d2e836d4040e0dabbedf4f9289af40ea5  1769625 B
  anchor PRE line 3293, POST line 3327 ; payload POST lines 3293-3326
  PRE "is bosonic": appH 5, ch02 1; POST: appH 0, ch02 0
  POST  chapters/ch02-preliminaries.tex sha1 283a0183507a4499e87e50d733e7532ba0c537f6 23859 B
  GENERATOR OK
python scripts/payload_kit.py cert <scratch-outside-repo> \
  chapters/appH-microscopic-proofs.tex=proposals/312-matter-term-correction-and-content-lemma/appH-spliced-r1.tex \
  chapters/ch02-preliminaries.tex=proposals/312-matter-term-correction-and-content-lemma/ch02-spliced-r1.tex \
  --probe "is not specified in this book" --probe "content of the ten-dimensional matrix model"
  expected: rc=[0, 0, 0, 0]; undefined citations 0, undefined references 0, multiply defined 0;
  Overfull hbox: total 0, > 2.0pt 0; 700 pages; both probes 1; git diff --check rc=0; control FIRED; CERT PASS
```

**Byte accounting for appH.** 1764521 + (32 + 25 + 25 + 25 + 32) + 4965 = 1769625. For ch02: 23776 + 83 = 23859.
The bib is unchanged.

## Decisions Taken

1. **Apply the optional 6065/9367 rewording.**
   - Both paragraphs are Presentation-A Poisson-limit computations that supply the matrix-model fermions, so their
     "displayed action" can only consistently mean eq:Smatrix. Under that reading the clause is the same false
     claim as at 7888.
   - The replacement names eq:Smatrix explicitly, so it is true whatever the reader takes as referent and removes
     the ambiguity F7 noted.
   - Rejected: leaving them. That keeps an ambiguous, probably false claim, and the review's "no 'is bosonic' in
     POST" guard would need exemptions.
2. **Drop 311's stationarity clause about the "Hermitian clock-and-shift matrices".** Item 221's regularisation
   defines no Hermitian embedding of the clock and shift matrices as a background. The tracelessness argument alone
   shows the regularisation cannot carry central commutators. This is a narrowing, with no new claim.
3. **Exactness upgrade taken** (re-derived and checked: L3, L4). It replaces a numerical claim by a short exact
   argument. D = 3 is stated "at a background with central commutators", not at the constant block, because
   def:matrix-coords-ext requires D >= 4.
4. **Status sentence.** Following the sibling paragraphs, the paragraph ends "this paragraph does not close
   Problem~A", once.
5. **No bib change.** IKKT1997 is present and its metadata verified. Adding eprint/doi would be cosmetic.
6. **O1 wording only.** "Supply ..., an input since the matter term ... is not specified" and "no matter term ...
   is fixed by it". No O2 definition text. The O1/O2 decision stays with the author (311).

## Milestone assessment

- **M3** (prior-claim error), as identified and classified by 311 review F9: low severity, no dependent chain.
  This package carries its correction.
- The lemma paragraph is a conditional sub-lemma and is **not a breakthrough**. It supplies one-loop,
  constant-block, supplied-content positivity data for route (b), sub-problem 2.

## Status-label recommendation

None. Current critical-path set (ch17 sec:ch17-done and the ledger): A, B, C, D1, E, F, G-derived, N, all OPEN.
No label of A, B, D, E or F changes.

## Author decision needed

None for this package. The O1/O2 matter-content decision from 311 remains pending with the author. This package is
compatible with O1, and under O2 it needs only the clause rewording listed in 311.

## Remaining open step

**For A (route (b), sub-problem 2), still needed:**
- a regularisation at finite N, or a non-formal continuum window, that keeps the cancellation;
- the limit varsigma -> 0 (which does not commute with A -> 0; appH:7892);
- the Pfaffian phase;
- higher loops and the interacting measure;
- nonconstant backgrounds (sub-problem 1);
- the cubic term;
- item 217 input (i) beyond the Gaussian order.

The original A target, route (a) or (b) at appH:3293-3323, is unchanged and OPEN.

**For the matter content:** the author's O1/O2 choice. Under O2, a follow-up rewording package (311 list) and the
F obligations (G_eff from SUSY breaking or extra-dimensional structure; the IR fate of the six transverse scalars,
now explicit in the paragraph).

**Ranked next avenues (derivation-first):**
1. A non-formal continuum window argument at the constant block: trace class per unit volume, with a common
   window.
2. A finite-N regularisation with a common regulator and a controlled non-central error.
3. H2, a finite-N gap equation.

## Special instructions for the gatekeeper

- **Rule 3(c) full scan applies:** the ch02 scope statement and the B/D/E/F passages are touched.
- **Re-derive:**
  - the `-2 c2 T2` factor (ordered-pair sum, `K_ba = -K_ab`);
  - `c2 = (s - 16)/8` from the normalisation at appH:9279;
  - T2 definiteness (anti-Hermitian `ad deltaF`, positive R).
- **Re-run** `verify_312_lemma.py` at off-default values: change seeds, N = 4 or 5, varsigma.
- **Check each E1-E6 sentence for grammar** in its full sentence. At 6065, the sentence before "Add n_D Dirac
  fields" now names eq:Smatrix.
- **Must not be asserted:**
  - that the content is derived, or that S_matter is fixed;
  - that the finite-N regularisation cancels;
  - positivity beyond one loop or for the interacting measure;
  - any Sakai-based uniqueness;
  - any label change.
