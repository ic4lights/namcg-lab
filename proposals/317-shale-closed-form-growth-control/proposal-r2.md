# Proposal 317-shale-closed-form-growth-control, round 2

## Result

Round 2 applies every required revision of `review-r1.md` (F1--F8) and converts the round-1 DRAFT
snippet into a **compile-certified integration payload**. The mathematics is unchanged except in
two *intermediate* chains that the gatekeeper refuted: the conjugation identity (F2) and the
spectral intermediate (F3). Neither refutation changes any **final** formula of the package; both
changed derivations are re-derived here from scratch, exactly (rational arithmetic) and
numerically (200 random trials), and the round-1 chains are refuted by those computations, so the
corrections are real and are recorded.

The package still derives an exact closed form for the leading (\(\epsilon^2\)) coefficient
\(C_2=\lim_{\epsilon\to0}S(\epsilon)/\epsilon^2\) of the mean-number (Shale) sum of the
first-order quasi-free lift, in four equivalent forms, with manifest positivity, an area law for
the half-box cut, an infrared mechanism and measured rates.

**It does not close growth control.** \(C_2\) grows under refinement; no convergence, proven bound,
cancellation mechanism or continuum limit is established. The claim that a UV cutoff would not
absorb the growth is reclassified (F7) from "established" to a **mechanism-supported inference**.

## Round-2 changes (finding -> where addressed)

| Finding | Action taken | Where |
|---|---|---|
| **F1** heading carries workflow metadata | Heading replaced by the gatekeeper's VERBATIM corrected text, extracted programmatically from the fenced block of `review-r1.md`, not retyped. A guard forbids `package`/`proposal`/`review`/`round` and the old heading in the payload; both have firing positive controls. | `Proposed changes`; `gen_317r2_output.txt` (`F1-workflow-metadata`, `F1-old-heading` FIRED) |
| **F2** conjugation chain wrong | Re-derived: with \(M=\Delta_\Pi^{1/4}\Xi\Delta_\Pi^{-1/4}\), \(M^{\mathrm T}=-\Delta_\Pi^{-1/4}\Xi\Delta_\Pi^{1/4}\), so \(\|M\|_F^2=\operatorname{Tr}(MM^{\mathrm T})=-\operatorname{Tr}(\Delta_\Pi^{-1/2}\Xi\Delta_\Pi^{1/2}\Xi)=-\operatorname{Tr}(\Xi P)\) with \(P=\Delta_\Pi^{1/2}\Xi\Delta_\Pi^{-1/2}\). The final formula \(C_2=\tfrac12[\|M\|_F^2-\|\Xi\|_F^2]\) is unchanged. | Research and reasoning; `forms_317r2.py` (exact 3x3 and 2x2 refutations, 200 trials) |
| **F3** spectral intermediate wrong | Re-derived: \(C_2=\tfrac12\sum_{i,k}(\sqrt{\lambda_i/\lambda_k}-1)\Xi_{ik}^2=\tfrac14\sum_{i,k}(\sqrt{\lambda_i/\lambda_k}+\sqrt{\lambda_k/\lambda_i}-2)\Xi_{ik}^2\); the diagonal vanishes identically for antisymmetric \(\Xi\), and the \(i<k\) weight is \(W(r)=(1-\sqrt r)^2/\sqrt r\). The final formula is unchanged. | Research and reasoning; `forms_317r2.py` checks (F3a--F3d) |
| **F4** "\(O_\epsilon=e^{\epsilon\Xi}+O(\epsilon^2)\)" is a category error | Corrected to \(e^{\epsilon\Xi}=1+\epsilon\Xi+O(\epsilon^2)\) everywhere in this record. | Research and reasoning |
| **F5** two-band sum "rises" | Restated: the \(r<0.1\) share is `0.882` at **both** \(n=64\) (`0.492+0.390`) and \(n=256\) (`0.566+0.316`); it does not rise. What changes is the split between the two lowest bands, not the total. | Research and reasoning; `scaling_317_output_r2.txt` |
| **F6** "the \(d=2,3\) runs use \(m=1\)" | Corrected: in \(d=2\), \(m=\mathrm{round}(0.1n)=1\) at \(n=6,8,12\) but \(2\) at \(n=16\), so \(\alpha=1.673\) spans **mixed** separations; \(d=3\) is genuinely all \(m=1\). The inaccurate printed label in `scaling_317.py` is fixed, the pre-fix copy is preserved, and the re-run is shown to change one label line and no number. | Research and reasoning; `scaling_317.py`, `scaling_317_r1_orig.py`, `label_fix_check_317.py` |
| **F7** "a UV cutoff would not absorb the growth" overstated | Reclassified from *established* to **mechanism-supported inference**: the spectral weight \(W(r)\sim r^{-1/2}\) and the band decomposition locate the growth in small eigenvalue ratios, but no bound on a UV-regulated \(C_2\) is proven. The clause is **not** in the payload (a guard forbids `UV`/`ultraviolet` there, with a firing control). | Claim classification 5; `gen_317r2_output.txt` (`F7-no-uv-cutoff-claim` FIRED) |
| **F8** "This package supplies exactly that" | Target-choice wording reworded to the honest verdict: the package supplies derivation-grade **data** for the named missing step (a recast, a mechanism, a rate), not satisfaction of the edge's success criterion. | Target choice |
| optional (a) hypothesis | **Taken**, in the gatekeeper's exact wording: "let \(\Delta_\Pi\) be positive definite, so that \(\Delta_\Pi^{-1/2}\) exists, as in the identity above". Reason in Decisions Taken 2. | payload line 3-4 |
| optional (b) "the mean of the number operator" | **Declined** (vocabulary polish; would add a second positional backward referent). Recorded with the counter-observation in Special instructions. | Decisions Taken 3 |

Two honest corrections to statements in `review-r1.md` itself, found while applying it:

1. The review says the corrected heading is "strictly shorter than the draft". As a **character
   count** that is false: both are 134 characters. Only the heading's **first line** is shorter
   (70 vs 96 characters). I applied the heading verbatim regardless; the claim is recorded here so
   the record does not inherit it.
2. The review's 2x2 illustration says "the proposal's chain gives \(-1\)". I could not reproduce
   that value. For \(D=\mathrm{diag}(1,4)\), \(\Xi=\begin{psmallmatrix}0&1\\-1&0\end{psmallmatrix}\)
   my exact evaluation of the round-1 chain gives \(-3/2\) (and \(-2\) for the plain-square
   reading), against the truth \(C_2=1/4\). The refutation stands; the quoted value does not. I
   report my own computed numbers (`forms_317r2_output.txt`, part B).

## Target choice

**Chosen edge (unchanged).** `A.omega-eps-growth-control-conjugation-structure` (frontier rank 1),
the named upstream gating step for the first-order Gaussian chain (src: review-r3 of package 316
ranked relaxation 1; ledger avenue (1); appH item-227 growth paragraph).

**Reworded per F8.** The edge's success criterion is "a bound, or a cancellation mechanism in the
conjugation structure \(\Delta^{1/2}(\beta^{\mathrm{cr}})^{\mathrm T}\Delta^{-1/2}\beta^{\mathrm{cr}}\)
that either yields convergence or recasts the divergence as absorbable". This package does **not**
establish either. What it supplies is derivation-grade data for that missing step: an exact recast
(four equivalent closed forms), a proof that no cancellation occurs **at leading order** within the
stated hypothesis class, the location of the growth (small eigenvalue ratios, weight
\(W(r)=(1-\sqrt r)^2/\sqrt r\)), and measured rates. The bound/cancellation question can now be
attacked mode-by-mode on an explicit positive spectral object; it is not answered here.

**Runner-up not taken (unchanged).** `A.dictionary-free-region-diamond-identification` (frontier
rank 2). The lead it rests on (arXiv:2612.15727, Longo, "Half-sided modular inclusions revisited")
was verified at abstract level only in round 1 and is **not independently verified** for its
application to NAMCG; it is a test for a candidate geometric \(H_D\) that NAMCG does not yet have,
so it is downstream of producing a candidate, not the gating step.

## Target and status

**Problem.** A (dictionary / matrix-to-dictionary derivation).

**Current status (problem-ledger appendix, `app:status`; Chapter 17 criterion).** OPEN; CRITICAL
PATH for the matrix-derived label; PROGRAMME CONDITIONAL. No label change is proposed.

**Original target.** Derive the dictionary `ass:dictionary` (or re-derive the other chains without
it) — the matrix-to-spacetime dictionary that Chapter 17's full-GR completion criterion requires
for Problem A.

**Dependencies.** The first-order Gaussian lift (appH item 227) is the route by which the matrix
theory feeds Problem A, and Chapter 17 gates the DERIVED status of problems B and F on Problem A.
The growth-control edge is upstream of that chain.

**Classification of this package's relation to the target.** PROGRAMME-CONDITIONAL sub-result. It
supplies the exact obstruction structure of the gating step; it does not derive the dictionary and
does not change Problem A's status.

## Source reading

**Digest + targeted reads** (not a full scan). As in round 1: this proposal adds a derived identity
and corrects two intermediate derivations; it changes no definition, assumption, scope statement or
status passage, so the mandatory full scan does not fire. Passages read in full in round 1 and
re-checked in round 2 where a claim depends on them:

- Problem A ledger entry, `chapters/appH-microscopic-proofs.tex` L12--24.
- Chapter 17 completion criterion and the B/F gating on Problem A, `chapters/ch17-agenda.tex`
  L655--734 (`sec:ch17-done`).
- The item-227 block appH L3089--3122 — re-read in round 2 at L3105--3115 to confirm that the
  identity immediately above the insertion anchor writes \(\Delta_\Pi^{-1/2}\) (L3110--3111) and
  that L3108 uses the phrase "the mean of the number operator".
- `proposals/316-omega-eps-quasi-free-state/{scale_316.py,epscale_316.py,review-r3.md}`;
  `reports/ledger.md` items 226--227; `reports/graph/frontier.yaml`.

**Live-tree pins re-verified this round** (not copied from round 1): `chapters/appH-microscopic-
proofs.tex` sha256 `a9fad86c12d1333284b09478d7d31b7edb715187f4d6d1e1d1da3e378d13b417`, 1,790,975
bytes, 10,749 CRLF, no BOM; the anchor `\paragraph{Overall sign of the tree-level transfer` occurs
**exactly once**, at line 3124, as a standalone line of 111 bytes; the item-227 block occupies
L3089--3122 with a blank line at L3123.

## Research and reasoning

**Setup (conventions identical to `scale_316.py`, appH L2759--2788).** \(d\)-dimensional box
lattice, \(n\) sites/axis, spacing \(a=1/n\), physical box 1. \(\Delta\) = \(d\)-fold Kronecker
product of the \(n\times n\) tridiagonal\((2,-1)\) Laplacian (SPD, eigenvalues
\(2-2\cos(\pi k/(n+1))\)). Region \(\chi\) = indicator of the first \(n//2\) sites along axis 0.
Boundary weight \(w[y]=-\tfrac12(\chi[y]-\chi[y+m])\) on the pairs \(\{y,y+m\}\) crossing the
boundary; \(T\) = weighted shift by \(m\); \(\Xi=[T,\chi]\) (real antisymmetric);
\(O_\epsilon=e^{\epsilon\Xi}\);
\(\beta_\epsilon^{\mathrm{cr}}=\tfrac12(O_\epsilon-\Delta^{1/2}O_\epsilon\Delta^{-1/2})\);
\(S(\epsilon)=\mathrm{Tr}(\Delta^{1/2}\beta_\epsilon^{\mathrm T}\Delta^{-1/2}\beta_\epsilon)\).

**Expansion (F4 corrected).** \(e^{\epsilon\Xi}=1+\epsilon\Xi+O(\epsilon^2)\). Then
\(\Delta^{1/2}O_\epsilon\Delta^{-1/2}=1+\epsilon\,\Delta^{1/2}\Xi\Delta^{-1/2}+O(\epsilon^2)\), so
\(\beta_\epsilon^{\mathrm{cr}}=\tfrac{\epsilon}{2}(\Xi-P)+O(\epsilon^2)=\epsilon\beta_1+O(\epsilon^2)\)
with \(P=\Delta^{1/2}\Xi\Delta^{-1/2}\) and \(\beta_1=\tfrac12(\Xi-P)\). Hence
\(S(\epsilon)=\epsilon^2C_2+O(\epsilon^3)\) with \(C_2=\operatorname{Tr}(\Delta^{1/2}\beta_1^{\mathrm
T}\Delta^{-1/2}\beta_1)\).

- *Square form.* \(C_2=\tfrac14\operatorname{Tr}[(\Xi-P)^2]\).
- *Trace form.* \(C_2=\tfrac12[\operatorname{Tr}(\Xi^2)-\operatorname{Tr}(P\Xi)]\).
- *Conjugation form (F2 corrected).* Put \(M=\Delta_\Pi^{1/4}\Xi\Delta_\Pi^{-1/4}\). Since \(\Xi\)
  is real antisymmetric, \(M^{\mathrm T}=\Delta_\Pi^{-1/4}\Xi^{\mathrm T}\Delta_\Pi^{1/4}
  =-\Delta_\Pi^{-1/4}\Xi\Delta_\Pi^{1/4}\), so
  \[\|M\|_F^2=\operatorname{Tr}(MM^{\mathrm T})=-\operatorname{Tr}\big(\Delta_\Pi^{-1/2}\Xi
  \Delta_\Pi^{1/2}\Xi\big)=-\operatorname{Tr}(\Xi P),\]
  using cyclicity in the last step. Combined with the trace form this gives
  \(C_2=\tfrac12[\|M\|_F^2-\|\Xi\|_F^2]\) — the same final formula as round 1, reached through a
  chain the round-1 text got wrong (it asserted
  \(\|M\|_F^2=+\operatorname{Tr}(\Xi\Delta^{-1/2}\Xi)\), which has the wrong sign and the wrong
  insertion point).
- *Spectral form (F3 corrected).* In the eigenbasis of \(\Delta_\Pi\) (\(\Delta_{ik}=\lambda_i
  \delta_{ik}\)),
  \[C_2=\tfrac12\sum_{i,k}\big(\sqrt{\lambda_i/\lambda_k}-1\big)\Xi_{ik}^2
    =\tfrac14\sum_{i,k}\big(\sqrt{\lambda_i/\lambda_k}+\sqrt{\lambda_k/\lambda_i}-2\big)\Xi_{ik}^2 .\]
  The diagonal terms vanish identically (\(\lambda_i/\lambda_i-1=0\)), and symmetrising over
  \((i,k)\leftrightarrow(k,i)\) gives
  \[C_2=\tfrac12\sum_{i<k}\frac{(\sqrt{\lambda_i}-\sqrt{\lambda_k})^2}{\sqrt{\lambda_i\lambda_k}}
  |\Xi_{ik}|^2=\tfrac12\sum_{i<k}W(r_{ik})|\Xi_{ik}|^2,\quad W(r)=\frac{(1-\sqrt r)^2}{\sqrt r}.\]
  The round-1 intermediate wrote the first expression with a malformed denominator
  (\(\tfrac12\sum_i\lambda_i\Xi_{ii}^2/1-\dots\)); the final formula was and remains correct.

**Verification of the corrected chains.** `forms_317r2.py` checks them in three layers.
(A) Exact rational arithmetic on \(3\times3\), \(D=\mathrm{diag}(1,16,81)\),
\(\Xi=[[0,3,-1],[-3,0,2],[1,-2,0]]\): all four corrected conjugation identities have residual 0;
the trace, square, conjugation, and both corrected spectral intermediates and the \(i<k\) form all
equal \(1085/72\); the diagonal coefficients are \([0,0,0]\); the round-1 chain gives \(-497/36\)
against the truth \(2093/36\), so it is refuted exactly. (B) A \(2\times2\) case where the round-1
chain gives \(-3/2\) and the plain-square reading gives \(-2\) against the truth \(C_2=1/4\): three
of five candidate readings are refuted. (C) 200 random trials, \(N=2..9\): worst residuals
F2 \(1.92\times10^{-15}\), F3a--F3d \(\le1.37\times10^{-13}\), diagonal \(0\); the round-1 chain
fails on 200/200 trials. This script also caught an error in my own first draft of the \(i<k\)
weight (I had written \((\sqrt r-1/\sqrt r)^2\), which is not \(\sqrt r+1/\sqrt r-2\)); the
accepted form \(W(r)=(1-\sqrt r)^2/\sqrt r\) is what the script now checks in two independent
ways (F3c, F3d).

**Generality.** \(\Xi=[T_\kappa,1_R]\) is real antisymmetric whenever \(T_\kappa\) is real
symmetric and \(1_R\) real diagonal, so the closed form is general for the manuscript's \(\Xi\),
not lattice-specific. It requires \(\Delta_\Pi\) positive definite so that \(\Delta_\Pi^{-1/2}\)
exists — the hypothesis now stated in the payload, and the hypothesis the identity at appH
L3110--3111 already uses.

**Operator inequality.** \(C_2\ge0\) gives
\(\|\Delta_\Pi^{1/4}\Xi\Delta_\Pi^{-1/4}\|_F\ge\|\Xi\|_F\) for every real antisymmetric \(\Xi\) and
SPD \(\Delta_\Pi\). Verified numerically across all cases.

**Area law.** For the half-box cut with weight \(-\tfrac12\) on each of the \(m\,n^{d-1}\) crossing
pairs, \(\|\Xi\|_F^2=m\,n^{d-1}/2\) exactly (verified to \(2.22\times10^{-16}\)). For general
weights, \(\|\Xi\|_F^2=2\sum_p\kappa_p^2\); the area law is the case \(\kappa=-\tfrac12\).

**Scale invariance.** \(S(\epsilon)\) is invariant under \(\Delta\to c\Delta\), so the growth is
physical, not a units artifact.

**Infrared mechanism (F5, F7 corrected).** \(W(r)\to\infty\) as \(r\to0\)
(\(W(10^{-6})\approx998\), \(W(0.999)\approx2.5\times10^{-7}\)) and \(\lambda_{\min}\sim(\pi/(n+1))^2\to0\)
under refinement. In \(d=1\) the share of \(C_2\) from pairs with \(r<0.1\) is `0.882` at **both**
\(n=64\) (`0.492+0.390`) and \(n=256\) (`0.566+0.316`): the total does **not** rise with \(n\);
what changes is the split between the two lowest bands (`0.492/0.390` at \(n=64\), `0.566/0.316` at
\(n=256\)). In \(d=2\) (\(n=12\)) and \(d=3\) (\(n=8\)) the \(0.01\le r<0.1\) band carries `0.845`
and `0.906` respectively. The growth is therefore **located** in small eigenvalue ratios. That a UV
cutoff would not absorb it is an **inference** from this spectral localisation, not a proven bound
(F7); no UV-regulated \(C_2\) is computed anywhere in this package.

**Measured rates (F6 corrected).** \(C_2\sim n^\alpha\): \(\alpha=0.489\) (\(d=1\), physical
separation \(m=\mathrm{round}(0.1n)\), \(n=8..256\)); \(\alpha=0.308\) (\(d=1\), \(m=1\),
\(n=16..256\)); \(\alpha=1.673\) (\(d=2\), \(n=6..16\)); \(\alpha=2.752\) (\(d=3\), \(n=5..10\)).
In \(d=3\) the feasible \(n\) keeps \(m=1\) throughout. In \(d=2\), \(m=1\) at \(n=6,8,12\) but
\(m=2\) at \(n=16\), so the \(d=2\) exponent spans **mixed** separations and is the weakest of the
four. All \(d=2,3\) runs are at fixed lattice separation, so the physical separation shrinks with
\(n\); these exponents are reported with that caveat and support no claim about the continuum.

**Comparison with the original target.** The edge asks for a bound or a cancellation mechanism
yielding convergence, or a recasting that makes the divergence absorbable. This package delivers a
recasting, a leading-order no-cancellation result inside a stated hypothesis class, a mechanism and
a rate. It does not deliver convergence, a proven bound, or a cancellation mechanism, so the
original target remains open.

## Claim classification

| # | Claim | Classification |
|---|-------|----------------|
| 1 | Four-fold closed form for \(C_2\) (trace/square/conjugation/spectral) | **Established identity** (derived; worst algebraic error \(4.25\times10^{-15}\) over 12 cases). The conjugation and spectral *derivations* are the round-2 corrected chains, verified exactly and over 200 random trials; the round-1 chains are refuted. |
| 2 | \(C_2\ge0\) and \(\|\Delta_\Pi^{1/4}\Xi\Delta_\Pi^{-1/4}\|_F\ge\|\Xi\|_F\) | **Established** (consequence of 1). |
| 3 | Area law \(\|\Xi\|_F^2=m\,n^{d-1}/2\) for the half-box cut | **Established identity** (combinatorial; \(2.22\times10^{-16}\)); lattice-model-specific (\(\kappa=-\tfrac12\)). |
| 4 | No leading-order cancellation of the \(\epsilon^2\) growth | **Established, bounded negative.** Hypothesis class: leading order in \(\epsilon\); sharp region cut \(1_R\); the mean-number observable; the given lattice/\(\Delta\). Cancellation could still live at \(O(\epsilon^3)+\), in a different state, cut class or observable. |
| 5 | The growth is located in small eigenvalue ratios | **Established mechanism** (spectral weight \(W(r)\sim r^{-1/2}\), band decomposition); the band fractions are **numerical/conditional**. |
| 5b | "A UV cutoff would not absorb the growth" | **Mechanism-supported inference (F7).** Not a proven bound; no UV-regulated \(C_2\) is computed. Excluded from the payload by a guard. |
| 6 | Growth rates \(\alpha\approx0.489/0.308/1.673/2.752\) | **Numerical/conditional** (empirical log-log fits, not proven bounds). \(d=2\) carries the mixed-separation caveat (F6), \(d=2,3\) the fixed-lattice-separation caveat. |
| 7 | Growth control (convergence / bound / cancellation) | **Unresolved.** Not closed by this package. |
| 8 | Continuum limit of the first-order lift | **Unresolved.** Not taken. |

## Proposed changes

**File.** `chapters/appH-microscopic-proofs.tex` (the problem-ledger appendix). One new paragraph;
no existing text is removed or rewritten.

**Anchor (re-verified this round).** `\paragraph{Overall sign of the tree-level transfer` occurs
exactly once, at L3124, preceded by a blank line at L3123 and by the item-227 block at
L3089--3122. The new block is inserted immediately **before** the anchor.

**Kept.** The entire item-227 paragraph is unchanged. No `\label` is added and no `\ref` is
introduced (the block is self-contained; no label exists in the region and none is needed). The one
other occurrence of the string `C_2` in the file (L9399, `C_2[\mathfrak{so}(4,2)]` inside a cited
footnote) is a different object and is untouched.

**Payload.** `proposals/317-shale-closed-form-growth-control/payload_317r2.tex`, sha256
`a64ce9d8bdf7f94d13e49999a451ebe71887977177750b111fc9f2a2d8d575a2`, 1431 bytes, 23 CRLF, UTF-8
without BOM, no bare LF or CR. Content (identical to `payload_317r2_src.tex` with LF):

```latex
\paragraph{Closed form of the first-order mean number and its spectral
positivity (finite-size identity; growth still uncontrolled; not closure).}
Let \(\Xi=[T_\kappa,1_R]\) be real antisymmetric and let \(\Delta_\Pi\) be positive definite,
so that \(\Delta_\Pi^{-1/2}\) exists, as in the identity above. The coefficient
of \(\epsilon^2\) in the mean number of the first-order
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

**Difference from the round-1 DRAFT, exhaustively.** A word-level invariant in `gen_317r2.py`
proves that, after collapsing whitespace, the payload differs from the round-1 DRAFT in exactly two
places: the heading (F1) and the hypothesis clause (optional (a)). Every other word is preserved in
order. The hypothesis tightening forces a rewrap of the two lines it touches (the round-1 line 3
would otherwise have become 137 characters); the rewrapped words
"The coefficient of \(\epsilon^2\) in the mean number of the first-order lift equals" are the
round-1 words verbatim. Line-length report: payload max 125 B, mean 63.0 B; appH median 77 B.

**Scope of the payload.** It records an established finite-size identity and a manifest
non-negativity consequence. It does **not** claim convergence, a bound, a cancellation mechanism, a
UV statement, or any continuum statement; the closing sentence scopes it explicitly. Problem A's
status is unchanged.

**Stale passages elsewhere.** None identified. The item-227 growth sentence ("behaves as
\(\epsilon^2\) to leading order on the range computed", appH L3114) remains correct and is now
supported by a closed form.

## Verification scripts

All in `proposals/317-shale-closed-form-growth-control/`, cwd-independent, Python 3.11.9 / numpy
2.4.6. Run from the repository root.

**Reproduction pack (mechanical; each line is an expected invariant output).**

    python -I proposals/317-shale-closed-form-growth-control/closedform_317.py
    python -I proposals/317-shale-closed-form-growth-control/scaling_317.py
    python -I proposals/317-shale-closed-form-growth-control/forms_317r2.py
    python -I proposals/317-shale-closed-form-growth-control/label_fix_check_317.py
    python -I proposals/317-shale-closed-form-growth-control/gen_317r2.py
    python -I proposals/317-shale-closed-form-growth-control/cert_317r2.py

1. `closedform_317.py` (unchanged since round 1) -> `ALL CHECKS PASS`; worst algebraic-form error
   `4.25e-15`, worst Richardson-limit error `1.26e-07`, worst area-law error `2.22e-16`, worst
   match to `scale_316.run` `1.89e-15`; controls C1, C2 fire and C3 deviates by `0.528%`. Saved
   re-run `closedform_317_output_r2.txt` is **byte-identical** to the round-1 output (2414 B).
2. `scaling_317.py` (F6 label fixed) -> `all scaling controls PASS`; exponents `0.489 / 0.308 /
   1.673 / 2.752`; band fractions `0.492 0.390 0.102 0.016` (n=64) and `0.566 0.316 0.096 0.022`
   (n=256), i.e. `0.882` at both. Saved as `scaling_317_output_r2.txt`.
3. `forms_317r2.py` -> `ALL CHECKS PASS`; exact \(C_2=1085/72\) in all five corrected forms;
   round-1 chain refuted exactly (\(-497/36\) vs \(2093/36\)); 200/200 random-trial failures of the
   round-1 chain; worst residual \(1.37\times10^{-13}\).
4. `label_fix_check_317.py` -> `ALL CHECKS PASS. The F6 label fix changes one printed label line and
   no number.`; the pre-fix copy `scaling_317_r1_orig.py` (sha256
   `b86e651c312e9dc52ca559398b329d9d207bdf43f2526b52b657cf2025149f55`, 6169 B) reproduces
   `scaling_317_output.txt` byte-for-byte; 266 numeric tokens identical in order and value; printed
   sequences \(m=[1,1,1,2]\) (\(d=2\)) and \([1,1,1,1]\) (\(d=3\)); the old-label control fires.
5. `gen_317r2.py` -> `BUILD OK`. `payload a64ce9d8... 1431 B, 23 CRLF`; PRE `a9fad86c... 1790975
   B`; POST `679206c9dc85d4ef31d0068d3dd9545720831b7805226496967c6229b1bbd51c 1792406 B
   CRLF=10772 delta +1431`; 18 custom positive controls fired, 0 dead; 6 structural guards with
   mutated arguments, all controls firing; 23 kit guards, all controls firing; splice identity
   `post == pre.replace(anchor, payload+anchor, 1)` and the slice identity both hold; paragraph
   blocks 297 -> 298; payload heading lands at POST line 3124 and the anchor moves to line 3147.
6. `cert_317r2.py` -> `CERT_RESULT PASS`. Out-of-repo scratch under `%TEMP%`, removed afterwards:
   `rc=[0, 0, 0, 0]` for pdflatex; bibtex; pdflatex; pdflatex; undefined citations 0, undefined
   references 0, multiply defined 0, bibtex `Warning--` 0; **Overfull \hbox total 0, > 2.0pt 0,
   max 0.000pt** (this is the right-margin scan: the payload adds no overfull box); 706 pages; all
   four PDF probes hit once each; throwaway-repo `git diff --check` rc=0 with the trailing-space
   control firing (rc=2). POST recomputed by an independent slice and matched against the sha256
   recorded by the generator.

**Right-margin note.** The compile certificate reports zero overfull boxes of any size, so the
2pt threshold is not approached. Style observation for the gatekeeper, not a change: the payload
uses `\begin{align}`, although no chapter currently uses `align` (the manuscript uses 314
`equation` and 29 `aligned`). Accepted text ships verbatim, and the certificate shows it compiles
without overflow; if the gatekeeper prefers `aligned`, that is a one-block edit requiring a fresh
certificate.

**Diagnostic scripts kept as evidence.** `probe_317r2.py` (a one-page document showing that
pdftotext renders the hypothesis sentence), `certdbg_317r2.py` and its output (the full-book text
around the probe). They exist because the first certificate run missed one probe: the sentence
"exists, as in the identity above" straddles a page break, and pdftotext interleaves the running
head (`322 L. Status of the Open Problems`) between "the" and "identity". The sentence renders
correctly; the probe was replaced by the contiguous fragment `be positive definite,` from the same
sentence, which lies before the break. The replacement is recorded in `cert_317r2.py`.

## Decisions Taken

1. **Optional (a) taken, in the gatekeeper's exact wording.** The round-1 hypothesis "positive
   definite on the support of \(\Xi\)" does not literally justify the \(\Delta_\Pi^{-1/2}\) that
   the display itself writes; the accepted wording names the hypothesis in use and matches what the
   identity at appH L3110--3111 already assumes. Rejected alternative: keeping the round-1 wording
   (would leave a hypothesis/display mismatch inside accepted text) or inventing a third phrasing
   (would deviate from the review's exact wording without cause).
2. **The tightening's rewrap is mine, and it is recorded.** The review's wording spans two lines of
   the draft; inserting it unrewrapped would have produced a 137-character line. I rewrapped the
   two lines it touches and proved by a word-level invariant that no other word moved. This is a
   presentation choice inside the sanctioned edit, not a change to accepted mathematics.
3. **Optional (b) declined.** "The mean number of the first-order lift" is kept. The alternative
   "the mean of the number operator above" is vocabulary polish and would add a second positional
   backward referent to a paragraph inserted between two existing ones. Counter-observation,
   recorded for the gatekeeper: appH L3108 does use "the mean of the number operator", so (b) would
   improve local consistency; it remains a one-phrase change if preferred.
4. **The positional referent "as in the identity above" is kept but flagged.** Its referent is real
   and verified (the mean-number identity at appH L3110--3111, in the item-227 paragraph
   immediately above the insertion point), but "above" is positional, and package 316's B1/B2
   lesson is that positional backward references are fragile under re-integration. I kept the
   gatekeeper's wording because the dispatch specified it verbatim; a topic-based phrasing ("as in
   the mean-number identity above") would be more robust and is a one-phrase change.
5. **Payload shipped this round rather than deferred.** Round 1 deferred the payload and
   certificate to integration time. Round 2 ships both: the gatekeeper's verdict was ACCEPT WITH
   REQUIRED REVISIONS on the mathematics, the anchor and PRE pin are re-verified, and the
   certificate is out-of-repo and reproducible. This is a routine process choice (no label, scope
   or core change).
6. **No-go remains a fork.** The bounded negative is recorded with its hypothesis class and the
   ranked open relaxations, per the 2026-10-15 and 2026-11-20 directives. It is not presented as
   closing growth control, and the F7 UV clause is kept out of the manuscript text entirely.

## Milestone assessment

**Routine.** No MILESTONE.md trigger fires. The round-2 work is a correction round on an accepted
sub-result plus a certificate: the closed form is a sub-lemma about the mean-number coefficient,
not the matrix-to-dictionary map (A); no merged wrong claim is corrected; no status, scope or core
change is proposed. The gatekeeper decides.

## Status-label recommendation

**No label change proposed, and none implied.** Problem A remains **OPEN / CRITICAL PATH for the
matrix-derived label / PROGRAMME CONDITIONAL**. At the current full-GR / matrix-derived scope
Chapter 17 requires A, B, C, D1, E, F, G-derived and N; this package advances A's upstream gating
step without deriving the dictionary, so no label is affected.

## Author decision needed

**None.** Every choice above is routine (route, wording, presentation, process). No structural or
core change is proposed, and nothing here changes a status, priority or completion label.

## Remaining open step

Growth control is **not** closed. To close the original target one of the following is needed,
ranked derivation-first (positive-aimed first), each naming the hypothesis of the bounded no-go
that it relaxes:

1. **Smooth the boundary cut** (relax the sharp region \(1_R\)). The growth is located in the
   IR--UV mode mixing of the sharp cut; a smooth cutoff may suppress it. *Success criterion:* a
   \(C_2\) that converges, or grows sub-polynomially, under refinement. *Tension:* the dictionary
   concerns sharp regions, so this must be checked against the dictionary-free-region requirement.
2. **Cancellation at \(O(\epsilon^3)+\) or in a different observable** (relax leading order / the
   mean-number observable). *Success criterion:* a proven bound or cancellation for a quantity the
   dictionary actually consumes (relative entropy, covariance, next order).
3. **Different state / cut class** (relax the quasi-free state / half-box cut). *Success criterion:*
   convergence for a state or cut class the dictionary admits.
4. **Regulator change** (relax the lattice Laplacian \(\Delta_\Pi\)). *Success criterion:* a
   \(\Delta\) for which \(C_2\) is bounded under refinement. This is also the only avenue that
   would turn the F7 inference into a theorem, in either direction.
5. **(Recorded at the bottom, not proposed next.)** Extending the no-go to a wider class (general
   \(\kappa\), general regions) only reproduces the no-go in a further named class.

**Gating transfer.** The closed form, the spectral localisation and the operator inequality are the
inputs the bound/cancellation question consumes; avenue 1 is the most direct positive-aimed attack
on the identified mechanism, subject to the sharp-region tension noted there.

## Special instructions for the gatekeeper

- **Do not assert closure.** Growth control is open; the payload's closing sentence scopes it.
- **Re-derive the corrected chains.** F2 (\(\|M\|_F^2=-\operatorname{Tr}(\Delta^{-1/2}\Xi\Delta^{1/2}
  \Xi)=-\operatorname{Tr}(\Xi P)\), sign included) and F3 (the two spectral intermediates and the
  vanishing diagonal) are the load-bearing corrections of this round; `forms_317r2.py` is the
  mechanical check, and the exact rational 3x3 case is the cleanest hand verification.
- **The final formulas are unchanged from round 1.** F2 and F3 corrected *derivations*, not results.
  If a re-derivation of the final formulas disagrees with the payload, that is a blocking finding.
- **Two claims in `review-r1.md` do not survive contact with the scripts** and must not be
  transcribed into the record: the "strictly shorter heading" claim (both headings are 134
  characters) and the 2x2 value "\(-1\)" (my exact value is \(-3/2\)). See Round-2 changes.
- **The UV clause is not in the payload** and must not be added by integration. If a UV statement is
  wanted in the manuscript it needs its own proposal and its own computation.
- **Positional referent.** "as in the identity above" refers to appH L3110--3111 as the payload
  stands. If the integrator inserts the block anywhere other than immediately before the verified
  anchor, or if the item-227 paragraph is re-ordered, that referent dangles; re-check it.
- **Anchor and pins.** Before splicing, confirm `\paragraph{Overall sign of the tree-level
  transfer` occurs exactly once and that appH still hashes to `a9fad86c...`. The payload ends
  CRLF CRLF so the blank-line join is preserved; the generator checks the splice identity on bytes.
- **Certificate scope.** The certificate proves compilation, absence of undefined/multiply-defined
  references, zero overfull boxes and PDF rendering of four probes. It does not verify mathematics.
- **Bounded negative.** "No leading-order cancellation" holds only within its hypothesis class; it
  does not rule out all cancellation and does not close growth control.