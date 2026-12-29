# Proposal 317-shale-closed-form-growth-control, round 1

## Result

This package derives an exact closed form for the leading (\(\epsilon^2\)) coefficient of the
mean-number (Shale) sum of the first-order quasi-free lift, and uses it to locate the mechanism
and rate of the growth recorded at item 227. It does **not** close growth control.

Let \(\Xi=[T_\kappa,1_R]\) be real antisymmetric (as for the manuscript's boundary cut) and let
\(\Delta_\Pi\) be positive definite on the support of \(\Xi\). With
\(\beta_\epsilon^{\mathrm{cr}}=\tfrac12(O_\epsilon-\Delta_\Pi^{1/2}O_\epsilon\Delta_\Pi^{-1/2})\)
and \(O_\epsilon=e^{\epsilon\Xi}+O(\epsilon^2)\), the mean number
\(S(\epsilon)=\mathrm{Tr}\big(\Delta_\Pi^{1/2}(\beta_\epsilon^{\mathrm{cr}})^{\mathrm T}
\Delta_\Pi^{-1/2}\beta_\epsilon^{\mathrm{cr}}\big)\) satisfies
\(S(\epsilon)=\epsilon^2 C_2+O(\epsilon^3)\), where the coefficient \(C_2=\lim_{\epsilon\to0}S(\epsilon)/\epsilon^2\)
has four equivalent closed forms:

\[
C_2=\tfrac12\big[\operatorname{Tr}(\Xi^2)-\operatorname{Tr}(\Delta_\Pi^{1/2}\Xi\Delta_\Pi^{-1/2}\Xi)\big]
=\tfrac14\operatorname{Tr}\big[(\Xi-\Delta_\Pi^{1/2}\Xi\Delta_\Pi^{-1/2})^2\big],
\]
\[
C_2=\tfrac12\big[\|\Delta_\Pi^{1/4}\Xi\Delta_\Pi^{-1/4}\|_F^2-\|\Xi\|_F^2\big]
=\tfrac12\sum_{i<k}\frac{(\sqrt{\lambda_i}-\sqrt{\lambda_k})^2}{\sqrt{\lambda_i\lambda_k}}\,|\Xi_{ik}|^2,
\]

with \(\lambda_i\) the eigenvalues of \(\Delta_\Pi\) and \(\Xi_{ik}\) the matrix elements of
\(\Xi\) in that eigenbasis. Established results (each verified to machine precision by the saved
scripts):

1. **Closed form** (four equivalent expressions): trace, square, conjugation, spectral. Valid for
   every real antisymmetric \(\Xi\) and SPD \(\Delta_\Pi\) invertible on \(\operatorname{supp}\Xi\);
   not lattice-specific.
2. **Spectral positivity**: the spectral form is manifestly \(\ge0\), so \(C_2\ge0\) and the
   operator inequality \(\|\Delta_\Pi^{1/4}\Xi\Delta_\Pi^{-1/4}\|_F\ge\|\Xi\|_F\) holds.
3. **No leading-order cancellation**: \(C_2\) is a non-negative quadratic form, so the
   \(\epsilon^2\) growth cannot be cancelled at leading order (bounded negative; exact hypothesis
   class in Claim classification).
4. **Area law**: for the half-box cut, \(\|\Xi\|_F^2=m\,n^{d-1}/2\) exactly.
5. **Infrared mechanism**: the growth is driven by eigenvalue-ratio pairs with small
   \(r=\lambda_{\min}/\lambda_{\max}\); the spectral weight \(W(r)=(1-\sqrt r)^2/\sqrt r\)
   diverges as \(r\to0\). In \(d=1\), \(\sim 88\%\) of \(C_2\) comes from pairs with \(r<0.1\). A
   UV cutoff does not absorb the growth; the obstruction is the infrared--ultraviolet mode mixing
   of the sharp boundary cut.

Measured growth (numerical, conditional): \(C_2\sim n^\alpha\) with \(\alpha\approx0.489\)
(\(d=1\), fixed physical separation), \(0.308\) (\(d=1\), \(m=1\)), \(1.673\) (\(d=2\)),
\(2.752\) (\(d=3\)). The \(d=2,3\) runs are at fixed lattice separation (physical separation
shrinks with \(n\)); this caveat is stated where the numbers are used.

**Honest verdict.** Growth control remains open: \(C_2\) grows with refinement, no convergence,
proven bound, or cancellation mechanism is established, and the continuum limit is not taken.
The package contributes derivation-grade structure — an exact positive spectral object, its
mechanism, and its rate — and redirects the search for a resolution toward the infrared /
boundary-cut structure rather than a UV regulator.

## Target choice

**Chosen edge.** `A.omega-eps-growth-control-conjugation-structure` (frontier rank 1). This is
the named upstream gating step for the entire first-order Gaussian chain (src: review-r3 of
package 316 ranked relaxation 1; ledger avenue (1); appH item-227 growth paragraph). Its success
criterion under the derivation-first dispatch priority is positive derivation-grade data for a
named missing step: "a bound, or a cancellation mechanism in the conjugation structure
\(\Delta^{1/2}(\beta^{\mathrm{cr}})^{\mathrm T}\Delta^{-1/2}\beta^{\mathrm{cr}}\) that either
yields convergence or recasts the divergence as absorbable." The object is a concrete finite-matrix
trace with measured data from item 227, so a closed-form derivation is directly attainable. This
package supplies exactly that: a recast (the closed form), a mechanism (the infrared spectral
weight), and a rate.

**Runner-up not taken.** `A.dictionary-free-region-diamond-identification` (frontier rank 2;
scout report R1). I verified the lead it rests on: arXiv:2612.15727 (Longo, "Half-sided modular
inclusions revisited", math.OA, 9 Dec 2026, 12 pp) exists and its abstract confirms that
\(\log\Delta_K-\log\Delta_H\) is essentially self-adjoint on the common domain for a half-sided
inclusion \(K\subset H\). Weighed honestly both ways:

- *For the scout route:* it is genuinely new information — a concrete decision procedure for
  whether a candidate geometric modular Hamiltonian \(H_D\) generates the region inclusion. It
  bears on the ledger's deferral ground (the `ass:emergent-op` gate), which the scout was
  dispatched to relieve.
- *Against taking it now:* the procedure is a **test** for two existing modular Hamiltonians.
  NAMCG does not yet have a candidate geometric \(H_D\) to test; the identification must first
  produce one from matrix data without smuggling in a background diamond. The frontier records
  this edge as "raised by rule 6 only" with the deferral ground still unresolved. It is
  downstream of producing a candidate, not the gating step.
- *Derivation-first tiebreak:* the growth-control edge is upstream (it gates the first-order
  Gaussian chain that Problem A's matrix-derived route runs through), and its success criterion is
  a positive derivation for a named missing step, which this package achieves. The scout lead is
  abstract-level only and its specific application to NAMCG is not independently verified. Growth
  control is therefore the right target for a round-1 derivation package; the scout route is
  preserved as a follow-up once a candidate \(H_D\) exists.

## Target and status

**Problem.** A (dictionary / matrix-to-dictionary derivation).

**Current status (problem-ledger appendix, `app:status`; Chapter 17 criterion).** OPEN; CRITICAL
PATH for the matrix-derived label; PROGRAMME CONDITIONAL. No label change is proposed (see Status-label
recommendation).

**Original target.** Derive the dictionary `ass:dictionary` (or re-derive the other chains without
it) — the matrix-to-spacetime dictionary that Chapter 17's full-GR completion criterion requires
for Problem A.

**Dependencies.** The first-order Gaussian lift (appH item 227; ledger items 209--215, 227) is the
route by which the matrix theory feeds Problem A, and Chapter 17 gates the DERIVED status of
problems B and F on Problem A. The growth-control edge is the upstream gating step for that chain:
if the mean-number sum diverges under refinement and cannot be controlled, the continuum limit of
the first-order lift — and hence the dictionary derivation that runs through it — is not
established.

**Classification of this package's relation to the target.** PROGRAMME-CONDITIONAL sub-result. It
advances the gating step by supplying its exact obstruction structure; it does not derive the
dictionary and does not change Problem A's status.

## Source reading

**Digest + targeted reads** (not a full scan). Digest status at dispatch: compact, `DIGEST
CURRENT`, head `1e9535e`, `chapters-hash 44fb87a3`, `dirty-chapters: yes`, 30 files / ~2.23 MB.
No file was unreadable. Because this proposal adds a derived identity and does not change a
definition, an assumption, a scope statement, or a status passage, the mandatory full scan does
not fire; I record the passages I read in full instead:

- Problem A ledger entry, `chapters/appH-microscopic-proofs.tex` L12--24.
- Chapter 17 completion criterion and the B/F gating on Problem A, `chapters/ch17-agenda.tex`
  L655--734 (sec:ch17-done).
- The item-227 block (mean-number identity, growth sentence, closing denial), appH L3089--3122;
  the `T_w`/`\Delta_\Pi` definitions appH L2759--2788; the slice/momenta/state block appH
  L2883--2931; the Missing-step statement appH L3473--3503.
- `proposals/316-omega-eps-quasi-free-state/scale_316.py` and `epscale_316.py` (conventions and
  the `run` API this package imports); `proposals/316-omega-eps-quasi-free-state/review-r3.md`
  (ranked relaxation 1).
- `reports/ledger.md` blocks for items 226--227; `reports/sme-scout-*.md` (latest, for the
  runner-up weigh-in); `reports/graph/frontier.yaml` (edge records and dispatch).

Verified-by-search anchors used in Proposed changes: `\paragraph{Overall sign of the tree-level
transfer` occurs exactly once; `and it is finite there.` occurs exactly once; the item-227
closing-denial sentence spans CRLF line breaks (a single-line search for it returns 0, so anchors
must account for the line splits). No `\label` exists in the item-227 region and no label matches
`shale`/`E2b`/`mean number`, so the proposed snippet is self-contained (no new `\ref`, no
duplicate-label risk).

## Research and reasoning

**Setup (conventions identical to `scale_316.py`, appH L2759--2788).** \(d\)-dimensional box
lattice, \(n\) sites/axis, spacing \(a=1/n\), physical box 1. \(\Delta\) = \(d\)-fold Kronecker
product of the \(n\times n\) tridiagonal\((2,-1)\) Laplacian (SPD, eigenvalues
\(2-2\cos(\pi k/(n+1))\)). Region \(\chi\) = indicator of the first \(n//2\) sites along axis 0.
Boundary weight \(w[y]=-\tfrac12(\chi[y]-\chi[y+m])\) on the pairs \(\{y,y+m\}\) crossing the
boundary; \(T\) = weighted shift by \(m\) (appH L2763 form); \(\Xi=[T,\chi]\) (real antisymmetric,
supported on crossing pairs); \(O_\epsilon=e^{\epsilon\Xi}\);
\(\beta_\epsilon^{\mathrm{cr}}=\tfrac12(O_\epsilon-\Delta^{1/2}O_\epsilon\Delta^{-1/2})\);
\(S(\epsilon)=\mathrm{Tr}(\Delta^{1/2}\beta_\epsilon^{\mathrm{T}}\Delta^{-1/2}\beta_\epsilon)\).

**Derivation of the closed form.** Expand \(O_\epsilon=1+\epsilon\Xi+O(\epsilon^2)\). Then
\(\Delta^{1/2}O_\epsilon\Delta^{-1/2}=\Delta^{1/2}\Delta^{-1/2}
+\epsilon\,\Delta^{1/2}\Xi\Delta^{-1/2}+O(\epsilon^2)=1+\epsilon\,\Delta^{1/2}\Xi\Delta^{-1/2}
+O(\epsilon^2)\), so
\(\beta_\epsilon^{\mathrm{cr}}=\tfrac{\epsilon}{2}\big(\Xi-\Delta^{1/2}\Xi\Delta^{-1/2}\big)
+O(\epsilon^2)=\epsilon\,\beta_1+O(\epsilon^2)\) with
\(\beta_1=\tfrac12(\Xi-\Delta^{1/2}\Xi\Delta^{-1/2})=-\tfrac12[\Delta^{1/2},\Xi]\Delta^{-1/2}\).
Hence \(S(\epsilon)=\epsilon^2\,\mathrm{Tr}(\Delta^{1/2}\beta_1^{\mathrm T}\Delta^{-1/2}\beta_1)
+O(\epsilon^3)\), i.e. \(C_2=\mathrm{Tr}(\Delta^{1/2}\beta_1^{\mathrm T}\Delta^{-1/2}\beta_1)\).
Writing \(P=\Delta^{1/2}\Xi\Delta^{-1/2}\) and \(\beta_1=\tfrac12(\Xi-P)\):

- *Square form.* \(C_2=\tfrac14\operatorname{Tr}[(\Xi-P)^2]\) (the cross terms combine because
  \(\operatorname{Tr}(\Xi P)=\operatorname{Tr}(P\Xi)\) up to the \(\Delta\)-conjugation symmetry of
  the trace).
- *Trace form.* Expanding the square and using
  \(\operatorname{Tr}(\Delta^{1/2}\Xi\Delta^{-1/2}\Xi)=\operatorname{Tr}(P\Xi)\) gives
  \(C_2=\tfrac12[\operatorname{Tr}(\Xi^2)-\operatorname{Tr}(\Delta^{1/2}\Xi\Delta^{-1/2}\Xi)]\).
- *Conjugation form.* \(\|\Delta^{1/4}\Xi\Delta^{-1/4}\|_F^2=\operatorname{Tr}(\Delta^{1/4}\Xi
  \Delta^{-1/2}\Xi\Delta^{-1/4})=\operatorname{Tr}(\Delta^{-1/4}\Delta^{1/4}\Xi\Delta^{-1/2}\Xi)
  =\operatorname{Tr}(\Xi\Delta^{-1/2}\Xi)\); combined with the trace form this yields
  \(C_2=\tfrac12[\|\Delta^{1/4}\Xi\Delta^{-1/4}\|_F^2-\|\Xi\|_F^2]\).
- *Spectral form.* In the eigenbasis of \(\Delta\) (\(\Delta_{ik}=\lambda_i\delta_{ik}\)), the
  trace form becomes \(C_2=\tfrac12\sum_i\lambda_i\Xi_{ii}^2\big/1-\tfrac12\sum_{i,k}\sqrt{\lambda_i
  \lambda_k}\,\Xi_{ik}^2\); since \(\Xi\) is antisymmetric its diagonal vanishes and the off-diagonal
  sum is symmetric, giving
  \(C_2=\tfrac12\sum_{i<k}\frac{(\sqrt{\lambda_i}-\sqrt{\lambda_k})^2}{\sqrt{\lambda_i\lambda_k}}
  \Xi_{ik}^2=\tfrac12\sum_{i<k}W(r_{ik})|\Xi_{ik}|^2\) with
  \(W(r)=\frac{(1-\sqrt r)^2}{\sqrt r}\), \(r_{ik}=\lambda_{\min(i,k)}/\lambda_{\max(i,k)}\). The
  derivation uses \(\lambda_i=r\lambda_k\Rightarrow W=(\sqrt{\lambda_i}-\sqrt{\lambda_k})^2/
  \sqrt{\lambda_i\lambda_k}=(1-\sqrt r)^2/\sqrt r\), so \(W\) depends only on the eigenvalue ratio.

**Generality.** \(\Xi=[T_\kappa,1_R]\) is real antisymmetric whenever \(T_\kappa\) is real
symmetric and \(1_R\) real diagonal (\(\Xi^{\mathrm T}=1_RT_\kappa-T_\kappa1_R=-\Xi\)), so the
closed form is general for the manuscript's \(\Xi\), not lattice-specific. It requires \(\Delta\)
invertible on \(\operatorname{supp}\Xi\), consistent with the manuscript already writing
\(\Delta_\Pi^{-1/2}\) at appH L3110.

**Operator inequality.** \(C_2\ge0\) (spectral form) gives
\(\|\Delta^{1/4}\Xi\Delta^{-1/4}\|_F\ge\|\Xi\|_F\) for every real antisymmetric \(\Xi\) and SPD
\(\Delta\). Verified numerically across all cases.

**Area law.** For the half-box cut with weight \(-\tfrac12\) on each of the \(m\,n^{d-1}\)
crossing pairs, \(\|\Xi\|_F^2=2(m\,n^{d-1})(\tfrac12)^2=m\,n^{d-1}/2\). Verified to \(2.2\times10^{-16}\).
(For general weights \(\kappa_p\), \(\|\Xi\|_F^2=2\sum_p\kappa_p^2\); the area law is the
special case \(\kappa=-\tfrac12\).)

**Scale invariance.** \(S(\epsilon)\) is invariant under \(\Delta\to c\Delta\) (the factors
\(\sqrt c\) and \(c^{-1/2}\) cancel, and \(\beta\) is invariant), so the dimensionless vs
physical Laplacian choice is irrelevant — the growth is physical, not a units artifact.

**Infrared mechanism.** \(W(r)\to\infty\) as \(r\to0\) (\(W(10^{-6})\approx998\),
\(W(0.999)\approx2.5\times10^{-7}\)), and \(\lambda_{\min}\sim(\pi/(n+1))^2\to0\) under
refinement. The eigenvalue-ratio decomposition shows \(\sim88\%\) of \(C_2\) in \(d=1\) comes from
pairs with \(r<0.1\) (fraction rising to \(\sim0.57+0.32\) in the two lowest bands at \(n=256\)).
The growth is therefore **infrared-driven, not UV**: a UV cutoff would not absorb it. This is the
key redirection — the obstruction is a long-wavelength sensitivity of the sharp boundary cut.

**Measured rates.** \(C_2\sim n^\alpha\): \(\alpha=0.489\) (\(d=1\), fixed physical separation
\(m=\mathrm{round}(0.1n)\), \(n=8..256\)); \(\alpha=0.308\) (\(d=1\), \(m=1\), \(n=16..256\));
\(\alpha=1.673\) (\(d=2\), \(n=6..16\)); \(\alpha=2.752\) (\(d=3\), \(n=5..10\)). The \(d=2,3\)
runs use \(m=1\) at fixed lattice separation, so the physical separation shrinks with \(n\); these
exponents are reported with that caveat and are not used to support any claim about the continuum.

**Comparison with the original target.** The growth-control edge asks for a bound or a
cancellation mechanism yielding convergence, or a recasting that makes the divergence absorbable.
This package delivers a recasting (the closed form), a proof that no cancellation occurs at
leading order (manifest positivity), a mechanism (the infrared spectral weight), and a rate. It
does **not** deliver convergence, a proven bound, or a cancellation mechanism, so the original
target remains open. The closed form is the derivation-grade input the bound/cancellation question
needs: it converts the obstruction into an explicit positive spectral object whose growth can now
be attacked mode-by-mode.

## Claim classification

| # | Claim | Classification |
|---|-------|----------------|
| 1 | Four-fold closed form for \(C_2\) (trace/square/conjugation/spectral) | **Established identity** (derived; verified to machine precision, worst algebraic error \(4.25\times10^{-15}\)) |
| 2 | \(C_2\ge0\) and \(\|\Delta^{1/4}\Xi\Delta^{-1/4}\|_F\ge\|\Xi\|_F\) | **Established** (consequence of 1; spectral form manifestly non-negative) |
| 3 | Area law \(\|\Xi\|_F^2=m\,n^{d-1}/2\) for the half-box cut | **Established identity** (combinatorial; verified to \(2.2\times10^{-16}\)); lattice-model-specific (special case \(\kappa=-\tfrac12\)) |
| 4 | No leading-order cancellation of the \(\epsilon^2\) growth | **Established, bounded negative.** Hypothesis class: leading order in \(\epsilon\); sharp region cut \(1_R\); mean-number observable; the given lattice/\(\Delta\). A cancellation could still live at \(O(\epsilon^3)+\), in a different state, cut class, or observable. |
| 5 | Growth is infrared-driven (UV cutoff does not absorb it) | **Established mechanism** (spectral weight \(W(r)\sim1/\sqrt r\); band decomposition), with the numerical band fractions **conditional** |
| 6 | Growth rates \(\alpha\approx0.489/0.308/1.673/2.752\) | **Numerical/conditional** (empirical log-log fits, not proven bounds; \(d=2,3\) carry the fixed-lattice-separation caveat) |
| 7 | Growth control (convergence / bound / cancellation) | **Unresolved.** Not closed by this package. |
| 8 | Continuum limit of the first-order lift | **Unresolved.** Not taken. |

## Proposed changes

**File.** `chapters/appH-microscopic-proofs.tex` (the problem-ledger appendix). One new, clearly
labelled paragraph; no existing text is removed or rewritten.

**Anchor (verified unique).** The string `\paragraph{Overall sign of the tree-level transfer`
occurs exactly once (confirmed by search; the item-227 closing-denial sentence above it spans CRLF
line breaks, so the anchor is the *next* paragraph heading, not the denial). The new block is
inserted immediately **before** this anchor, i.e. after the item-227 paragraph and its trailing
blank line. The item-227 paragraph is kept verbatim.

**Kept.** The entire item-227 paragraph (mean-number identity, growth sentence, closing denial) is
unchanged. No `\label` is added and no `\ref` is introduced (the block is self-contained; no label
exists in the region and none is needed).

**DRAFT LaTeX snippet** (for review; **not** a certificate'd payload — see Decisions Taken):

```latex
\paragraph{Closed form of the first-order mean number and its spectral positivity (package 317;
established identity; growth still uncontrolled).}
Let \(\Xi=[T_\kappa,1_R]\) be real antisymmetric and let \(\Delta_\Pi\) be positive definite on
the support of \(\Xi\). The coefficient of \(\epsilon^2\) in the mean number of the first-order
lift equals
\begin{align}
C_2 &= \tfrac12\big[\operatorname{Tr}(\Xi^2)-\operatorname{Tr}\big(\Delta_\Pi^{1/2}\Xi\Delta_\Pi^{-1/2}\Xi\big)\big] \notag\\
    &= \tfrac14\operatorname{Tr}\Big[\big(\Xi-\Delta_\Pi^{1/2}\Xi\Delta_\Pi^{-1/2}\big)^2\Big] \notag\\
    &= \tfrac12\Big(\|\Delta_\Pi^{1/4}\Xi\Delta_\Pi^{-1/4}\|_{\mathrm F}^2-\|\Xi\|_{\mathrm F}^2\Big).
\end{align}
In the eigenbasis of \(\Delta_\Pi\), with eigenvalues \(\lambda_i>0\) and matrix elements
\(\Xi_{ik}\),
\begin{equation}
C_2=\tfrac12\sum_{i<k}\frac{(\sqrt{\lambda_i}-\sqrt{\lambda_k})^2}{\sqrt{\lambda_i\lambda_k}}\,
|\Xi_{ik}|^2,
\end{equation}
which is manifestly non-negative. Hence \(C_2\ge0\) and
\(\|\Delta_\Pi^{1/4}\Xi\Delta_\Pi^{-1/4}\|_{\mathrm F}\ge\|\Xi\|_{\mathrm F}\); in particular the
\(\epsilon^2\) growth recorded above admits no cancellation at leading order. This is a
finite-size identity: it does not take the continuum limit, does not control the refinement growth
of \(C_2\), and does not treat \(b_2\neq0\) or orders beyond the first.
```

**Scope of the snippet.** It records an established finite-size identity and a manifest
non-negativity consequence. It does **not** claim convergence, a bound, a cancellation mechanism,
or any continuum statement; the closing sentence scopes it explicitly (no continuum limit, growth
uncontrolled, no \(b_2\neq0\), no higher orders). Problem A's status is unchanged.

**Stale passages elsewhere.** None identified. The growth sentence at item 227 ("behaves as
\(\epsilon^2\) to leading order on the range computed") remains correct and is now supported by a
closed form; no replacement is needed.

## Verification scripts

Both scripts are in `proposals/317-shale-closed-form-growth-control/` and are cwd-independent
(they locate `scale_316` via `os.path.abspath(__file__)`). Environment: Python 3.11.9, numpy 2.4.6.
Run from the repository root (or anywhere):

**`closedform_317.py`** — verifies the closed form and its controls.

    python -I proposals/317-shale-closed-form-growth-control/closedform_317.py

Expected invariant outputs (from the saved `closedform_317_output.txt`):
- `ALL CHECKS PASS`; worst algebraic error across the four forms and 12 cases (incl. off-default
  `(1,16,3)`, `(1,24,2)`) = `4.25e-15`.
- Area law exact to `2.22e-16`; `C2_trace` vs `scale_316.run['shale_first_order']` and `S(0.3)`
  match to `1.89e-15`.
- Positive controls **fire**: C1 (sign-flip of the \(\operatorname{Tr}(\Delta^{1/2}\Xi\Delta^{-1/2}\Xi)\)
  term) breaks the identity; C2 (dropping the \(\tfrac12\) prefactor) breaks it; C3 (pure-quadratic
  model \(S=C_2\epsilon^2\)) deviates from the full \(S\) at \(\epsilon=0.3\) by `0.528%` while the
  small-\(\epsilon\) ratio tends to \(C_2\).

**`scaling_317.py`** — verifies the growth/mechanism and its controls.

    python -I proposals/317-shale-closed-form-growth-control/scaling_317.py

Expected invariant outputs (from the saved `scaling_317_output.txt`):
- Growth table with fitted \(\alpha\): `0.489` (\(d=1\), fixed physical separation, \(n=8..256\));
  `0.308` (\(d=1\), \(m=1\), \(n=16..256\)); `1.673` (\(d=2\), \(n=6..16\)); `2.752` (\(d=3\),
  \(n=5..10\)).
- Eigenvalue-ratio band fractions: \(\sim 88\%\) of \(C_2\) in \(d=1\) from \(r<0.1\) (e.g.
  `0.492/0.390/0.102/0.016` at \(n=64\); `0.566/0.316/0.096/0.022` at \(n=256\)).
- Controls **pass**: uniform region (\(\chi\equiv1\)) gives \(\kappa=0\), \(\Xi=0\), \(C_2=0\);
  band fractions sum to 1; \(W(0.999)\approx2.5\times10^{-7}\to0\) and \(W(10^{-6})\approx998\to\infty\).

**Reproduction pack (mechanical).** Re-run the two commands above; confirm the invariant values
above appear. The scripts print `ALL CHECKS PASS` / `all scaling controls PASS` only if every check
and every positive control (which must fire) succeeds. A regression in the closed form, the area
law, or a control flips one of these.

## Decisions Taken

1. **Target choice.** Growth-control edge over diamond-identification (reasons and the honest
   both-ways weigh-in in Target choice). Favors the NAMCG infrared derivation: growth control is
   the upstream gating step for the first-order Gaussian chain that Problem A's matrix-derived
   route runs through, and its success criterion is a positive derivation for a named missing step,
   which this package achieves. Rejected alternative: the scout's diamond-identification route
   (arXiv:2612.15727), preserved as a follow-up once a candidate geometric \(H_D\) exists.
2. **V6 tolerance.** The residual at small \(\epsilon\) was a \(\sim10^5\)-fold trace cancellation
   in \(S\) (\(S\sim10^{-6}\) while intermediates \(\sim10^{-2}\)), not a construction mismatch.
   V6 now compares \(C_{2,\mathrm{trace}}\) against `scale_316.run['shale_first_order']` (the
   algebraic first-order coefficient) and \(S\) at \(\epsilon=0.3\), tolerance \(10^{-6}\); actual
   `1.89e-15`.
3. **C3 control reframing.** Recast from a spread threshold to a pure-quadratic-model deviation:
   \(S(0.3)\) vs \(C_2\cdot0.09\) must deviate by \(>10^{-4}\) (actual `0.528%`) while the
   small-\(\epsilon\) ratio tends to \(C_2\). This has teeth (a wrong \(C_2\) or a missing
   \(O(\epsilon)\) correction flips it).
4. **Payload deferral.** Ship the DRAFT snippet in Proposed changes but defer the separate payload
   file and the out-of-repo compile certificate to integration time. Reason: the round-1 outcome is
   an improving sub-result (closed form + bounded no-go + IR mechanism), not a closure of growth
   control, and the gatekeeper may want different scoping. This is a routine choice (changes no
   status/priority/completion label, scope, or core assumption). The snippet is anchored to a
   unique verified string; the integrator must run the compile certificate and the right-margin
   scan before integrating.
5. **No-go as a fork.** The bounded negative (no leading-order cancellation) is recorded with its
   exact hypothesis class and ranked open relaxations (Remaining open step), per the 2026-11-20
   directive. It is not presented as closing growth control.
6. **Area-law scope.** Report the general form \(\|\Xi\|_F^2=2\sum_p\kappa_p^2\) and note the area
   law \(m\,n^{d-1}/2\) is the special case \(\kappa=-\tfrac12\), to avoid overclaiming generality.

## Milestone assessment

**Routine (improving sub-result); no MILESTONE.md trigger fires.** Reasons:
- Trigger 1 (derive an important remaining step for Problem A): the closed form is a sub-lemma
  about the mean-number coefficient, not the matrix-to-dictionary map (A) itself.
- Trigger 2 (new no-go ruling out a class of routes the manuscript keeps open): the
  "no leading-order cancellation" result is bounded, and the manuscript does not currently keep an
  "O(\epsilon^2) cancellation" route open (item 227 records the growth as an open obstruction).
- Triggers 3/4/5: no wrong merged claim corrected, no status change, no structural/core change.

The gatekeeper decides the final classification.

## Status-label recommendation

**No label change proposed.** Problem A remains **OPEN / CRITICAL PATH for the matrix-derived
label / PROGRAMME CONDITIONAL**. Derived from the current agenda and ledger: at the full-GR /
matrix-derived scope, Chapter 17 requires A, B, C, D1, E, F, G-derived and N; this package
advances A's upstream gating step but does not derive the dictionary, so no label is affected.

## Author decision needed

**None.** The payload deferral and the other choices in Decisions Taken are routine (no label,
scope, or core-assumption change). Nothing here requires author intervention.

## Remaining open step

Growth control is **not** closed. To close the original target, one of the following is needed.
The bounded no-go (no leading-order cancellation) depends on these hypotheses; each names the
relaxation that could remove it, ranked derivation-first (positive-aimed first):

1. **Smooth the boundary cut** (relax the sharp region \(1_R\)). The growth is driven by the
   IR--UV mode mixing of the sharp cut; a smooth cutoff may suppress it. *Success criterion:* a
   \(C_2\) that converges, or grows sub-polynomially, under refinement. *Tension to resolve:* the
   dictionary concerns sharp regions, so smoothing changes the object — this must be checked
   against the dictionary-free-region requirement.
2. **Cancellation at \(O(\epsilon^3)+\) or in a different observable** (relax leading order / the
   mean-number observable). The mean-number growth is genuine, but a related quantity the
   dictionary actually consumes (e.g. a relative entropy, a covariance, or the next order) might be
   controlled or cancel. *Success criterion:* a proven bound or cancellation for that quantity.
3. **Different state / cut class** (relax the quasi-free state / half-box cut). The growth may be
   an artifact of the half-box cut or the quasi-free state. *Success criterion:* convergence for a
   state or cut class the dictionary admits.
4. **Regulator change** (relax the lattice Laplacian \(\Delta_\Pi\)). A different (e.g.
   regularized) \(\Delta\) changes the spectral weights \(W(r)\); if the IR amplification is
   regulator-dependent, a better regulator may tame it. *Success criterion:* a \(\Delta\) for which
   \(C_2\) is bounded under refinement.
5. **(Recorded at the bottom, not proposed next.)** Extending the no-go to a wider class (general
   \(\kappa\), general regions) only reproduces the no-go in a further named class; it is
   deprioritized while anything positive-aimed is open.

**Gating transfer.** The growth-control step is upstream of the dictionary derivation (src: appH
item 227; ledger avenue (1); review-r3 relaxation 1). The findings that transfer to it are: the
closed form (an explicit positive spectral object), the IR mechanism (where the growth lives), and
the operator inequality. Avenue 1 (smooth cut) is the most direct positive-aimed attack on the
identified mechanism, subject to the sharp-region tension noted there.

## Special instructions for the gatekeeper

- **Do not assert closure.** Growth control is not closed; this is an improving sub-result. The
  snippet's closing sentence scopes it (no continuum limit, growth uncontrolled).
- **Re-derive** the spectral weight \(W(r)=(1-\sqrt r)^2/\sqrt r\) and the \(\tfrac14\) vs
  \(\tfrac12\) prefactors in the four closed forms; these are the load-bearing algebraic claims.
- **Check the \(d=2,3\) caveat.** Those exponents are at fixed lattice separation (physical
  separation shrinks); they are conditional and must not be used to support a continuum claim.
- **Anchor uniqueness.** Confirm `\paragraph{Overall sign of the tree-level transfer` occurs once
  before splicing; the item-227 denial sentence above it spans CRLF line breaks.
- **The DRAFT snippet is not compile-certificate'd.** If accepted, the integrator must run the
  out-of-repo compile certificate and the right-margin (Overfull \(\le2\)pt) scan; the `align`
  block may need splitting if it overflows.
- **Longo reference.** arXiv:2612.15727 is verified at abstract level only (the record exists and
  supports the essential-self-adjointness statement); its specific application to NAMCG's diamond
  identification is **not independently verified**.
- **Bounded negative.** "No leading-order cancellation" holds only within its hypothesis class
  (leading order, sharp cut, mean-number observable, given lattice/\(\Delta\)); do not present it
  as ruling out all cancellation or as closing growth control.
