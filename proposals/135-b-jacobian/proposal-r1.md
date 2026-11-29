# Proposal 135-b-jacobian, round 1

## Result

The frontier edge B.jacobian (top avenue of review 065-r1: "non-unimodular deformations with `j_eps != 1` ... the
direct remaining route to a Jacobian-carried `-4 kappa_X`-type charge") is resolved, inside two stated hypothesis
classes. The result does not close Problem B.

1. **Presentation independence at finite N (established).** For the replica functional of the integrated
   Schwinger-Dyson paragraph (appH L514-525), write `w_{n,eps} = j_eps e^{-S_{E,n,eps}}` and
   `c_n = d_eps ln Z_n = <d_eps ln w_{n,eps}>_n`. Then exactly
   `d_eps S_D = c_1 - d_n c_n |_{n=1}`.
   So `d_eps S_D` depends on the deformation only through the numbers `c_n`. It does not depend on how
   `d_eps ln w` is split into an action insertion `-I_n` and a Jacobian `d_eps ln j`.
2. **Changes of variables are exact null directions, Jacobian included (established).** Suppose for every `n` the
   weight is the pullback of `w_{n,0}` by a diffeomorphism `phi_{n,eps}` of the matrix entries. The map may be
   unimodular or not and may depend on `n`. Then `c_n = 0` and `<I_n>_n = <d_eps ln j_eps>_n`, and
   `d_eps S_D = 0`. Two consequences:
   - The dilation `X -> e^eps X` has a nonzero Jacobian: by the virial identity, `<I_n> = <d ln j> = M_n`, the real
     dimension of the cover's matrix space. The insertion cancels it exactly.
   - So the non-unimodular route that review 065-r1 ranked first produces no contribution to `d_eps S_D`.
3. **Converse.** A centred deformation (`<f_n>_n = 0`) is infinitesimally a change of variables along `grad u`,
   where `Delta u + grad ln w . grad u = f_n`.
   - This holds in general under a Poincare inequality for `w_{n,0} dX` (conditional). It is not established for
     eq:Smatrix itself.
   - In the integrated Gaussian conical-contact class it is explicit (established). Take `A_n C_n + C_n A_n = B`
     and `u = x.C_n x/2`. Then the integrated closed form `Tr(G1 B G1 P) - Tr(G1 B)/2` is recovered from
     `c_n = -Tr(G_n B)/2`.
4. **Consequence for the `-4 kappa_X` question (established, finite-N class).** At finite N, a measure Jacobian can
   contribute to `d_eps S_D` only as part of `c_n`. A field redefinition contributes nothing. A coefficient such as
   `-4 kappa_X` can therefore enter only through the n-dependence of `c_n`, that is, through the state deformation
   or the replica data.
5. **Regulated Poisson limit, fibre-linear measure factors (established given the stated regulator; the gap
   statement is conditional on the integrated normalisation paragraph).**
   - Take an operator `O_s` that is formally self-adjoint and real on `L^2(rho d^4x) (x) R^k`. Its diagonal heat
     kernel is fibre-symmetric. So the regulated Jacobian of any fibre-antisymmetric factor vanishes on every cover
     and at every proper time. This extends 065's null directions (i) from finite N to the regulated Poisson limit
     for these sectors.
   - Take a scalar Weyl factor `sigma_s(rho)`, constant on the background and on the two `delta rho = 0` modes. It
     multiplies the sector's `LUV^2` term in the induced action and its flat-cone term in the entropy by the same
     `1 + 2 sigma_s`. This is equivalent to `Lambda_s^2 -> (1+2 sigma_s) Lambda_s^2`.
   - Hence the integrated `1/G_A - 1/G_T = 2 Lambda_v^2/pi` becomes `(1+2 sigma_v) 2 Lambda_v^2/pi`. It vanishes only
     at `sigma_v = -1/2`, where the connection sector's `LUV^2` contributions to both the induced action and the area
     term vanish.
6. **Class separation (established).** The finite-N statements and the Poisson-limit statements live in different
   classes. The constant rank-4 `Theta-bar` is not a finite-matrix configuration: a commutator of finite matrices is
   traceless, so a central one vanishes. The passage from item 2 to item 5, where a regulated Jacobian of a
   derivative change of variables could fail to cancel (an anomaly), is not made.

Net: the Jacobian mechanism named by the edge is not an independent carrier of `-4 kappa_X` in either class. The
data that could carry it is relocated to the n-dependence of `c_n`, meaning the replica of the matrix algebra itself.
That is now the top-ranked positive avenue below.

## Target and status

- Problem B (appH `sec:status-B`, L156).
  - Ledger label, read live at L158-161: "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL.
    The first-law identity is established, but the stationarity condition for the tensor block is not derived."
  - Missing step, L181-190: "Derive from the microscopic dynamics the entanglement-stationarity condition
    `delta S_D = 0` for the allowed fixed-volume variations, and establish the area contribution and its relation to
    the emergent metric without presupposing that metric or the fluctuation split of Chapter 5 ... relating it to the
    emergent metric still requires a specified map between them."
- Chapter 17.
  - `sec:ch17-bearing`, Problem B paragraph (ch17 L121-137): "CRITICAL PATH; OPEN ... Closure requires fixed-volume
    variations of the tensor (non-conformal) block from the microscopic action, a specified map `g^(0) -> g`, and no
    use of an already-existing metric. A conformal-only derivation is a sub-case and leaves B OPEN."
  - Completion criterion item 2 (`sec:ch17-done`, ch17 L707-709): "Problem B is a lemma: Assumption ass:EE is no
    longer an assumption, fixed-volume variations include the non-conformal tensor block, and the derivation does not
    invoke Assumption ass:dictionary."
- No discrepancy between the ledger label and Chapter 17. Both say OPEN / CRITICAL PATH; the ledger adds the
  PROGRAMME CONDITIONAL completion class.
- Frontier pointers re-derived from live text:
  - The B section spans L156-529, and Problem C starts at L530.
  - The ch17 line numbers in frontier.yaml (L664-665, L707-710) are close to the live values: the B paragraph is at
    L121-137 and criterion item 2 at L707-709.
- Dependencies.
  - Problem A: ass:dictionary. Item 2 of the ch17 criterion forbids invoking it.
  - Problem F: the identification of `G_eff` (ch06/ch08 deferral, appH L203-206).
  - Problem D: a local symmetry that would carry the coefficient (appH L527).
- Where this result sits.
  - The finite-N part (items 1-4, 6) uses only the matrix integral of eq:Smatrix and its replica functional. It does
    not invoke ass:dictionary.
  - The Poisson-limit part (item 5) uses the setting of the integrated replica-cone and normalisation paragraphs.
    That setting includes Assumption ass:emergent-op and the identification of `G` (not the emergent metric).
  - Neither part derives B. Classification: **PROGRAMME-CONDITIONAL** sub-lemma plus a bounded resolution of one
    edge. It is not DERIVED.

## Source reading

Digest + targeted reads. I did not do a full scan, and no definition, assumption, scope statement or status
passage is changed.

Read in full:
- appH L150-531: the whole Problem B section, including L214-253 (insertion identity), L256-286 (replica cone
  coefficient, contact term, cone-carrier), L288-293 (normalisation), L295-300 (gauge), L500-525 (matrix gauge
  realisation, Schwinger-Dyson / measure Jacobian) and L527 (nearest published).
- appH L3102-3114 (F-section cross-references to B).
- ch17 L100-137 and L690-720.
- frontier.yaml: B gap block L370-390 plus its notes.
- reports/ledger.md: entry for 065 (L550-559) and L2440-2470 (the 134 integration and the adversary decision).
- reports/adversary/adversary-P-20261128-1705.md in full.
- reports/sme-scout-20261127-0807.md: the B-relevant lines (route 4 companion 2611.11760, pattern-only).
- proposals/065-b-ward-measure-insertion-sublemma/review-r1.md and review-r2.md: avenue lists.

Read only in part: appH L296-499 was skimmed for context (paragraphs on fermions, logs, edge terms, Moser
variables). None of their content is restated in the payload.

Labels used and verified with `\label` present once: `ass:EE` (ch06 L71), `eq:Smatrix` (ch03 L143) and
`ch:vierbein-emergence` (ch04). The `\LUV` macro is defined at namcg-book7.tex L55.

Prior B routes not repeated:
- 015/017/021/024/026/029/033: cone, normalisation, spin, logs.
- 065: insertion identity, unimodular null directions, Gaussian no-go.

This package answers 065 review-r1 avenue (1) directly.

## Research and reasoning

### R1. The c_n identity (finite N)
Let `Z_n(eps) = int w_{n,eps}`, with `W_n = ln Z_n - n ln Z_1` and `S_D = (1 - n d_n) W_n |_{n=1}`, as in appH L218-226.
- Finite N, smooth weights, polynomially bounded `d_eps ln w`. Differentiating under the integral gives
  `d_eps ln Z_n = <d_eps ln w_{n,eps}>_n =: c_n`.
- Then `d_eps W_n = c_n - n c_1`.
- And `(1 - n d_n)(c_n - n c_1) |_{n=1} = c_1 - c_1 - (d_n c_n - c_1) = c_1 - d_n c_n|_1`.
- With the flat measure, `c_n = -<I_n>_n`, which reproduces the integrated `d_n<I_n>_n|_1 - <I_1>_1`.
- The insertion/Jacobian split of `d_eps ln w` is not invariant. For example, `S -> S + eps q` and
  `j -> e^{-eps q}` give the same `w`. Only `c_n` enters.

### R2. Changes of variables (finite N)
Let `w_{n,eps} = (w_{n,0} o phi_{n,eps}) det D phi_{n,eps}`, with `phi` a diffeomorphism of `R^{M_n}` onto itself.
- Substitution gives `Z_n(eps) = Z_n(0)` for every `n`. Hence `c_n = 0` and `d_eps S_D = 0`.
- Splitting `c_n = -<I_n> + <d ln j> = 0` gives `<I_n> = <d ln j>`. The two terms are individually nonzero for
  non-unimodular `phi`.
- Dilation case: `I = X . grad S` and `d ln j = M_n`. Integration by parts gives `<X . grad S> = M_n` (virial).
- Review 065-r1 ranked the "dilatational measure deformation" first. It therefore produces a nonzero Jacobian that
  the insertion cancels exactly, and no change in `S_D`.
- `n`-dependent maps are allowed, because invariance holds sheet-count by sheet-count.

### R3. Converse
For a flow along `V`, the first variation of the pulled-back weight is `delta ln w = div V + V . grad ln w`. With
`V = grad u`, this is `L u` with `L = Delta + grad ln w . grad`.
- `L` is self-adjoint and non-positive on `L^2(w dX)`, with kernel the constants.
- If `w dX` satisfies a Poincare inequality, `L` has a spectral gap. Then `L u = f` is solvable for every
  `f perp 1` with `f` in `L^2(w)`.
- A sufficient condition: Bakry-Emery strong convexity of `-ln w`, plus Holley-Stroock bounded perturbation. These
  are standard results, cited here as background only and not imported into the payload beyond the hypothesis
  sentence.
- For the commutator-squared potential of eq:Smatrix (flat valleys) I do not establish it. The payload says so.
- Gaussian class, explicit: `-ln w = x.A x/2` and `u = x.C x/2`. Then `L u = Tr C - x.A C x`. Using
  `AC + CA = B`, this is `Tr(GB)/2 - x.B x/2`, so `-x.Bx/2 = -Tr(G_n B)/2 + L u`.
- `c_n = -Tr(G_n B)/2`. With `d_n G_n |_1 = 2 G P G`, the result is `d_eps S_D = Tr(GBGP) - Tr(GB)/2`, which is the
  integrated 065 formula.

### R4. Fibre rotations, regulated
Regulate the measure factor as `w_s Tr(Sigma e^{-s O_s})`.
- If `O` is self-adjoint on `L^2(rho) (x) R^k` with the Euclidean fibre form, then `rho K = K^T rho` blockwise. So
  `K_xx` is symmetric, and `tr(Sigma_x K_xx) = 0` for antisymmetric `Sigma`.
- This holds exactly, at every `s` and on every cover (the cover operator is self-adjoint too).
- Applicability to `O_v`:
  - `D_mu` is anti-self-adjoint on `L^2(rho)` (appH L297).
  - The coupling `2{Theta_{mu nu}, .}` is symmetric. Proof: `{f, .}` is anti-self-adjoint on `L^2(rho)` and
    `Theta_{mu nu}` is antisymmetric, so `(M^dagger)_{nu mu} = M_{nu mu}`.
  - Checked by the R4 reasoning; the numerics use generic self-adjoint operators.
- A non-self-adjoint operator gives nonzero values. This is the positive control.

### R5. Scalar Weyl factor
Per sector, `ln Z_s = (1/2) w_s int_{s_min} ds/s Tr e^{-s O_s}`, and the Jacobian is
`sigma_s w_s Tr e^{-s_min O_s}`.
- With `Tr e^{-sO} = (4 pi s)^{-2} int (a_0 + s a_1 + ...)`:
  - the `LUV^2` coefficient of the first is `(1/2) w_s (4 pi)^{-2} int a_1`;
  - that of the second is `sigma_s w_s (4 pi)^{-2} int a_1`.
  - The total is `(1/2)(1 + 2 sigma_s)` times the first.
- The flat-cone surface term carries the same factor, because the same heat trace enters. This holds on the
  fixed-state cover with `rho` regular, and for `sigma(rho)` evaluated at constant `rho-bar` on the background and on
  the `delta rho = 0` modes.
- So the effect is `Lambda_s^2 -> (1 + 2 sigma_s) Lambda_s^2` in both `c_A` and `c_T`, sector by sector. Using the
  table of appH L276-284 (scalars `N_s/6`, connection `2/3`, ghost `-1/3`) and the connection `c_T` part
  `2/3 - 4 kappa_X`, the gap is `c_A - c_T = 4 kappa_X (1 + 2 sigma_v)`.
- In `1/G = c Lambda^2/(2 pi)` units at `kappa_X = 1`, this is `(1 + 2 sigma_v) 2 Lambda_v^2/pi`, matching appH L291
  at `sigma_v = 0`.

### R6. Bearing of adversary F4
F4 is adversary-derived and not integrated: finite-N Hermitian Lie-type condensates with four coordinates have
bivector rank `<= 2`.
- It bears on B in one way only. Any finite-N realization of the rank-4 constant backgrounds used by every B
  Poisson-limit paragraph must leave the Lie-type class or go to `N = infinity`.
- The payload uses only the weaker standard trace argument (already integrated at appH L144: "in finite dimension
  the trace forces such a scalar to vanish") to separate the classes. F4 itself is not cited.
- The top open avenue below (a noncommutative cone, for example a truncated-oscillator cover) is non-Lie-type, so F4
  does not bound it.

### Literature
- **Verified (bib entries present and previously verified by gatekeepers):** Chen2022 (measure contribution to
  the modular Hamiltonian), DonnellyWall2016, Kabat1995, EynardOrantin2009.
- **Background only, not cited in the payload and not independently verified this pass:** the Poincare-inequality
  facts (Bakry-Emery criterion; Holley-Stroock perturbation lemma).
- **Scout lead 2611.11760 (Renyi QNEC):** pattern-only (metric QFT). Not used.
- No new bib entries.

### Comparison with the original target
B needs fixed-volume stationarity of the tensor block from the microscopic action, together with a map
`g^(0) -> g`. This package establishes neither. It removes one candidate mechanism, in its stated classes, and
pins where any remaining mechanism must sit: the n-dependence of `c_n`.

## Claim classification

| # | Claim | Class |
|---|---|---|
| 1 | `d_eps S_D = c_1 - d_n c_n|_1`, split-independent (finite N) | established identity |
| 2 | change-of-variables families (any Jacobian, n-dependent allowed): `c_n = 0`, `<I_n> = <d ln j>`, `d_eps S_D = 0`; dilation virial `= M_n` | established |
| 3 | converse under a Poincare inequality | conditional (hypothesis not established for eq:Smatrix) |
| 3' | explicit Lyapunov decomposition in the Gaussian conical-contact class; recovers 065 | established |
| 4 | at finite N a `-4 kappa_X` can enter only via the n-dependence of `c_n` | established (corollary of 1-2) |
| 5a | regulated antisymmetric fibre Jacobian `= 0` for formally self-adjoint real operators, every cover, every `s` | established; applicability to `O_v` conditional on the integrated self-adjointness setting |
| 5b | scalar Weyl factor `sigma_s(rho)` is equivalent to `Lambda_s^2 -> (1+2 sigma_s) Lambda_s^2` at `LUV^2` order, fixed-state replica | established given the regulator choice |
| 5c | gap `(1+2 sigma_v) 2 Lambda_v^2/pi`, zero only at `sigma_v = -1/2` | conditional (on the integrated normalisation paragraph's class) |
| 6 | class separation by the trace | established |
| - | an anomaly route (derivative changes of variables at `N = infinity`) could carry a cone-only term | conjecture (open avenue) |
| - | B fixed-volume stationarity; `g^(0) -> g` map | unresolved |

## Proposed changes

**File:** `chapters/appH-microscopic-proofs.tex` (live PRE sha1 `598ed1dc841023a71826582385e3ce61ac8a5565`, 906,238
bytes, CRLF).

**Placement.**
- A new paragraph goes inside the Problem B section, directly after the Schwinger-Dyson / measure-Jacobian paragraph
  (L514-525) that it refines, and before the "Nearest published statements" paragraph.
- Nothing is removed or replaced. All existing text stays.

**Anchor.** The anchor is the line-initial string
`\paragraph{Nearest published statements and the reduced-action charge mechanism`.
- It occurs exactly once in `chapters/` (grep count: 1 in appH, 0 elsewhere) and is preceded by a blank line
  (asserted by the generator).
- It sits at PRE line 527 and POST line 548.

**Splice.** The splice is canonical: `post = pre.replace(anchor, payload + anchor, 1)`.
- The payload ends with exactly one blank line (`\r\n\r\n`), so the blank line before the anchor is preserved, now
  after the payload.
- The blank line at L526 stays between the 065 paragraph and the new paragraph.

**Payload.** `proposals/135-b-jacobian/insert-r1.tex`: 5,436 bytes, sha1 `059103d31a7c32fa88eda355a8a613414c2824b2`,
21 CRLF, ASCII, no bare LF.
- Generated by `make_r1.py` from `payload_src_r1.tex` (LF source, sha1 `b2d8beb8df273d2ce8eaa98fa0a9c7facabd342b`).
- POST: 911,674 bytes, sha1 `ff3c12f3137a981502a1a2132a37c3917be366d0`. The delta is exactly the payload bytes.

```latex
\paragraph{Measure Jacobians in the replica insertion identity: changes of variables, fibre rotations and Weyl factors (conditional; not closure).}
Keep the replica functional and the notation of the paragraph on the Schwinger--Dyson insertion, write \(w_{n,\varepsilon}=j_\varepsilon\,e^{-S_{E,n,\varepsilon}}\) for the integrand on the \(n\)-sheeted cover, and set \(c_n=\partial_\varepsilon\ln Z_n=\langle\partial_\varepsilon\ln w_{n,\varepsilon}\rangle_n\). Differentiating the replica formula gives
\[
  \partial_\varepsilon S_D=c_1-\partial_nc_n\big|_{n=1},
\]
so \(\partial_\varepsilon S_D\) depends on the deformation only through the numbers \(c_n\), whichever part of \(\partial_\varepsilon\ln w_{n,\varepsilon}\) is written as the insertion \(-\mathcal I_n\) and whichever part as \(\partial_\varepsilon\ln j_\varepsilon\).

\emph{Changes of variables at finite \(N\).} If for every \(n\) the weight \(w_{n,\varepsilon}\) is the pullback of \(w_{n,0}\), Jacobian included, by a diffeomorphism \(\varphi_{n,\varepsilon}\) of the matrix entries with \(\varphi_{n,0}=\mathrm{id}\), unimodular or not and possibly depending on \(n\), then \(c_n=0\) and \(\langle\mathcal I_n\rangle_n=\langle\partial_\varepsilon\ln j_\varepsilon\rangle_n\) for every \(n\), and \(\partial_\varepsilon S_D=0\). For the dilation \(X\mapsto e^{\varepsilon}X\) both sides equal the real dimension \(M_n\) of the matrix space of the cover (the virial identity), so a nonzero dilatational Jacobian is cancelled by the insertion. Conversely, a deformation \(f_n=\partial_\varepsilon\ln w_{n,\varepsilon}|_{\varepsilon=0}\) with \(\langle f_n\rangle_n=0\) is infinitesimally a change of variables along \(\nabla u\), where
\[
  \Delta u+\nabla\ln w_{n,0}\cdot\nabla u=f_n ,
\]
whenever \(w_{n,0}\,\mathrm dX\) satisfies a Poincar\'e inequality (for instance if \(-\ln w_{n,0}\) is strongly convex up to a bounded perturbation; this is not established for Equation~\eqref{eq:Smatrix}). In the Gaussian conical-contact class the decomposition is explicit: with \(A_n=A_1+(\tfrac1n-n)P\), \(G_n=A_n^{-1}\) and \(A_nC_n+C_nA_n=B\), the block deformation is \(-\tfrac12x\cdot Bx=-\tfrac12\operatorname{Tr}(G_nB)+f'_n\), where \(f'_n\) is the change-of-variables direction of \(u=\tfrac12x\cdot C_nx\), and \(c_n=-\tfrac12\operatorname{Tr}(G_nB)\) returns the formula of that paragraph. At finite \(N\) a measure Jacobian therefore contributes to \(\partial_\varepsilon S_D\) only through \(c_n\), and a field redefinition contributes nothing; a coefficient such as \(-4\kappa_X\) can enter only through the \(n\)-dependence of \(c_n\), that is through the deformation of the state or of the replica data.

\emph{Fibre-linear measure factors in the Poisson limit.} Keep the fixed-state replica and the proper-time limits of the paragraph on the replica cone coefficient, and change the defining measure of a fluctuation sector \(s\) by a fibre-linear factor whose logarithm, regulated on each cover with the operator and limit of that sector, is \(w_s\operatorname{Tr}(\Sigma\,e^{-s_{\min,s}\mathcal O_s})\). If \(\mathcal O_s\) is formally self-adjoint and real on \(L^2(\rho\,\mathrm d^4x)\otimes\mathbb R^k\) for the fibre form of the Euclidean section, its diagonal heat kernel is symmetric in the fibre; for \(\Sigma\) antisymmetric the regulated Jacobian then vanishes on every cover and at every proper time, which extends the null directions of the Schwinger--Dyson paragraph to these sectors in the regulated Poisson limit. For \(\Sigma=\sigma_s\mathbb I\) with \(\sigma_s\) a function of \(\rho\) alone, constant on the background and on the two modes with \(\delta\rho=0\), the factor multiplies the \(\LUV^2\) term of the sector in the induced action and its flat-cone term in the replica entropy by the same \(1+2\sigma_s\), which is the substitution \(\Lambda_{\mathrm{UV},s}^2\mapsto(1+2\sigma_s)\Lambda_{\mathrm{UV},s}^2\) at this order. With the connection sector at its own limit, the difference of the paragraph on the normalisation becomes
\[
  \frac1{G_A}-\frac1{G_T}=(1+2\sigma_v)\,\frac{2\Lambda_{\mathrm{UV},v}^2}{\pi},
\]
which vanishes only for \(\sigma_v=-\tfrac12\), where the \(\LUV^2\) contribution of the connection sector to the induced action and to the area term both vanish. The finite-\(N\) statements and these are made in different classes: the constant rank-four \(\bar\Theta\) of the Poisson-limit paragraphs is not a configuration of finite matrices, since a commutator of finite matrices is traceless and a central one therefore vanishes, so the passage from the first to the second, in which a regulated Jacobian need not cancel against the insertion, is not made here.

These statements are for finite \(N\) and the replica functional of the paragraph on the Schwinger--Dyson insertion in the first part, and for the Poisson limit, one loop, the \(\LUV^2\) term, the fixed-state replica, the regulator stated and fibre-linear factors in the second. They do not treat regulated Jacobians of changes of variables involving derivatives of the fluctuations, a replica whose matrix space is not the pullback of a fixed one, or the measure of a noncommutative cone; they do not establish fixed-volume stationarity of the tensor block, derive Assumption~\ref{ass:EE}, or identify \(G\) with the emergent metric of Chapter~\ref{ch:vierbein-emergence}. Problem~B remains open and PROGRAMME CONDITIONAL.
```

**Closing sentence.** The paragraph closes with "Problem~B remains open and PROGRAMME CONDITIONAL." This string
already occurs once in appH, with the same spelling as B's label. No other passage becomes stale.
- The 065 paragraph's sentence "it must be retained, and it is not computed anywhere in this book" stays true for
  the cases it lists that this package does not treat: Moyal corrections and the actual measure of a noncommutative
  cover.
- I propose no edit to that sentence, to keep the diff minimal. The new paragraph computes the Jacobian for
  changes of variables and for fibre-linear factors only.

**bib:** no change. bib PRE `144d0d9b36aa1737a0dd84af5510c4c3ce602294` stays.

## Verification scripts

All scripts are in `proposals/135-b-jacobian/`.

| file | sha1 | purpose |
|---|---|---|
| `verify_135.py` | `bf208e5c4693e8bfa4088892c6c56dc86f963bbf` | checks A-F (56 PASS lines) |
| `verify_135.out` | `8e19f6ebb90eee70649e52af1137be5c68d2e44f` | default run |
| `verify_135_offdefault.out` | `acefea0abacf3cd7f61d976f0ba4f71a90875a74` | `gq=0.6 ng=1001 seed=7` |
| `make_r1.py` | `88ed37957f7fb46d5dfcd0162545f0bece86b589` | payload build, hygiene with 9 injected positive controls, ref check with regex self-test, PRE/anchor/POST asserts, splice simulation |
| `payload_src_r1.tex` | `b2d8beb8df273d2ce8eaa98fa0a9c7facabd342b` | LF source |
| `insert-r1.tex` | `059103d31a7c32fa88eda355a8a613414c2824b2` | CRLF payload |
| `cert_scan.py` | `66252ce2208052377971b902be3cf7cc96dfaa30` | build_check-equivalent log scan (overfull regex self-test) |
| `compile_cert_r1.out` | `e536586591ca4c7531c81b95ab5456d15068c59d` | compile certificate |

**Reproduction pack.**
1. `python proposals/135-b-jacobian/verify_135.py` should end with `SUMMARY: ALL PASS`. Invariants:
   - **A:**
     - `dlnZ` is at most 4.4e-16 for the dilation, nonlinear and n-dependent maps.
     - `dS_D` is at most 6e-11 on those families.
     - `<I> = <dlnj>`: 0.746138, 0.736253 and 0.725733 at n = 0.97, 1, 1.03.
     - Virial: `<x.dS> = 2.00000000`.
     - Generic deformation: `dS_D = 0.002401`, identical in action and Jacobian presentations; adding a redefinition
       leaves it unchanged to 1e-6.
     - Teeth: dropping the Jacobian gives `dS_D = -1.075849`; the wrong-sign formula gives -0.012764.
   - **B:** for dim 2, 3, 5, 8, the Lyapunov identity holds to 1e-9. `c`-route = closed form = finite difference:
     2.203210, 0.337417, 0.495568, -0.350992.
   - **C:** centred deformations have flux at infinity of order 1e-15. The uncentred control has flux 0.557.
   - **D:** `tr(BK)` is of order 1e-15 for self-adjoint operators, with a nonzero Weyl trace. Teeth for
     non-self-adjoint operators: 0.149, 2.52 and -0.175.
   - **E:**
     - Gap `= 4 kappa_X (2 sigma_v + 1)`.
     - Off-default values: 4, 12/5 and 8.
     - Unique zero at `sigma_v = -1/2`.
     - Teeth: a one-sided factor gives a different gap.
   - **F:** finite-N commutators are traceless; the su(2)+u(1) bivector has rank {2}.
2. `python proposals/135-b-jacobian/verify_135.py gq=0.6 ng=1001 seed=7`: ALL PASS, with generic `dS_D = -0.013620`.
   This exercises an off-default quartic coupling, grid and random seed.
3. `python proposals/135-b-jacobian/make_r1.py` prints:
   - "hygiene: clean; 9 injected controls all fired"
   - refs `['ass:EE', 'ch:vierbein-emergence', 'eq:Smatrix']` all defined
   - payload 5436 / `059103d3...`, PRE 906238 / `598ed1dc...`, POST 911674 / `ff3c12f3...`
   - anchor line PRE=527, POST=548
4. Compile certificate (`compile_cert_r1.out`):
   - Out-of-repo copy, `make_r1.py <copy>/chapters/appH-microscopic-proofs.tex`, then pdflatex, bibtex, pdflatex,
     pdflatex. All exited with rc=0.
   - Result: 456 pages, 0 undefined, 0 multiply defined, one Overfull box of 1.22pt. This is the baseline box (repo
     log line 3502, shifted +21 to 3523 by the payload). There is no box above 2pt.
   - The "bibtex warnings: 1" count is the `warning$ -- 0` statistics line of the .blg. It is not a warning.
   - The scratch copy is in the session scratchpad (outside the repository).

## Decisions Taken

- **Target: the edge as named, not a nearby calculation.** The edge asks whether a non-flat Jacobian carries
  `-4 kappa_X`. I chose to settle the question in general at finite N (items 1-4), then compute the only two
  Poisson-limit Jacobian classes that can be evaluated with the existing integrated regulator (item 5). I rejected
  attempting a noncommutative-cone replica in this package: it is a new construction, beyond the evidence boundary
  of one package. It is ranked as the next avenue instead.
- **Placement.** The paragraph goes directly after the 065 paragraph it refines, inside B's section, rather than at
  the end of the section. The anchor is the next paragraph header, which is unique.
- **No rewrite of the 065 "not computed anywhere" sentence.** I chose the minimal diff. The new paragraph scopes
  which Jacobians it computes.
- **F4.** I did not cite the adversary F4 rank bound in the payload, because it is not integrated. The class
  separation uses only the trace argument, which is integrated at appH L144.

## Milestone assessment

Routine. This is a consequential sub-lemma and a bounded resolution of the B.jacobian edge. No critical-path step is
derived.

## Status-label recommendation

- Current critical-path set, from ch17 `sec:ch17-done` and the problem-ledger appendix: A, B, C, D1, E, F,
  G-derived, N.
- Affected label: Problem B. It is unchanged: OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL.
- No label change is proposed.

## Author decision needed

None.

## Remaining open step

To close B, three things are still required: fixed-volume stationarity of the tensor block from eq:Smatrix (or
eq:Smicro after A), a specified map `g^(0) -> g`, and no use of ass:dictionary.

For the `-4 kappa_X` sub-question, this package shows it must sit in the n-dependence of `c_n`. Ranked avenues,
derivation-first:

1. **B.ncone-replica (positive-aimed, top).** Build the replica of the matrix algebra itself: a noncommutative cone
   (for example a truncated-oscillator cover with angular range `2 pi n` and symplectic state count `n` times the
   sheet's). On it the cover's matrix space is not the pullback of a fixed one, and the tip is regulated by the
   algebra.
   - Compute its `c_n` and whether the tip supplies a cone-only term. The gap needs a term with conical weight and no
     tensor-mode bulk form, the opposite of `rho^2 X`.
   - This is non-Lie-type, so the adversary F4 rank bound does not apply.
   - It consumes the integrated Poisson-limit operators.
2. **B.jacobian-derivative-anomaly.** At `N = infinity`, compute the regulated Jacobian of changes of variables that
   involve derivatives of the fluctuations, for example the Moser map `A = omega a` with a non-constant `omega`, or
   Seiberg-Witten-type maps.
   - Here the finite-N cancellation of item 2 can fail. This is the only Jacobian route item 4 leaves open.
   - Success criterion: an X-dependent cone term.
3. Large-N factorisation plus the saddle measure (065 avenue 1). This is the loop-equation route to locality.
4. State edge sector: the Donnelly-Wall term leaves `3 kappa_X` (appH L509). Selecting it belongs to the state, and
   partly to Problem D.

Bottom, recorded and not proposed: further fibre-linear Jacobian classes, such as non-self-adjoint regulators or
`sigma` depending on invariants other than `rho`. Their plausible outcome is the same no-go in a wider class.

## Special instructions for the gatekeeper

- **Do not let the text assert any of the following:**
  - that B, or any fixed-volume stationarity of the tensor block, is derived;
  - that the Jacobian route is closed beyond the two stated classes (finite-N changes of variables;
    Poisson-limit fibre-linear factors with the stated regulator);
  - that the Poincare hypothesis holds for eq:Smatrix.
- **Re-check:**
  - the `c_n` identity and its sign against appH L226-236;
  - the Lyapunov trace step `Tr C = Tr(GB)/2`;
  - the `1 + 2 sigma` factor, including the ghost weight sign (the factor multiplies `w_s`, so it holds for any sign
    of `w_s`);
  - that the gap formula reduces to appH L291 at `sigma_v = 0`;
  - that the fibre-symmetry of `K_xx` needs reality as well as self-adjointness. A complex Hermitian kernel would
    give `tr(Sigma K) = 0` only for anti-Hermitian `Sigma` with the real part.
- **Off-default runs:** `verify_135.py gq=... ng=... seed=...`.
- **Anchor/PRE:** re-hash live appH before integration. Another chain may have moved text, though no other chain
  writes B's section.
