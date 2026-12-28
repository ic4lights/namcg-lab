# Proposal 316-omega-eps-quasi-free-state, round 1

## Result

Three results, in decreasing strength of evidence.

**(E1) Reduction (established identity, verified to 1e-15).** At the constant
block, one Fourier component, \(b_2=0\), the quasi-free state on
\(\mathcal A^J_R\) whose covariances are those of the vacuum of the first-order
deformed Gaussian operator \(-\partial_2^2+O_\epsilon^{\mathrm T}\Delta_\Pi O_\epsilon\)
is exactly \(\omega_0\circ\alpha_\epsilon\), where \(\alpha_\epsilon\) is the
quasi-free automorphism of item 212(ii) induced by the one-particle real
orthogonal \(\mathcal O_\epsilon=O_\epsilon\oplus O_\epsilon\),
\(O_\epsilon=e^{\epsilon\Xi}\). Explicitly, with
\(C_0=\mathrm{diag}(\Delta_\Pi^{-1/2},\Delta_\Pi^{1/2})\),
\(J_0=\begin{psmallmatrix}0&\Delta_\Pi^{1/2}\\-\Delta_\Pi^{-1/2}&0\end{psmallmatrix}\)
and \(M_\epsilon=O_\epsilon^{\mathrm T}\Delta_\Pi O_\epsilon\),

\[
\mathcal O_\epsilon^{\mathrm T}C_0\,\mathcal O_\epsilon
=\mathrm{diag}\!\left(M_\epsilon^{-1/2},M_\epsilon^{1/2}\right),
\qquad
\mathcal O_\epsilon^{\mathrm T}J_0\,\mathcal O_\epsilon=J_\epsilon .
\]

This is the sentence appH L2766 already asserts about the covariances, now
proved as an identity and matched to the first-order formula of appH L2911
(\(\mathrm dC_\epsilon/\mathrm d\epsilon+[C_0,\Xi]\)). It converts the
missing step "construct \(\omega_\epsilon\)" into the single decidable
question "is \(\alpha_\epsilon\) implementable in the GNS representation of
\(\omega_0\)".

**(E2) The implementability datum (established, verified to 1e-13 relative).**
Relative to the splitting of \(\mathbb K_{\mathbb C}\) by \(J_0\), the creation
block of \(\mathcal O_\epsilon\) is

\[
\beta_\epsilon=\tfrac12\!\left(O_\epsilon-\Delta_\Pi^{1/2}O_\epsilon\Delta_\Pi^{-1/2}\right),
\]

derived by direct computation (no citation), vanishing when \(O_\epsilon=1\) or
when \([O_\epsilon,\Delta_\Pi]=0\), and satisfying the **mean-number identity**

\[
\bigl\langle N\bigr\rangle_{\omega_0\circ\alpha_\epsilon}
=\mathrm{Tr}\!\left(\Delta_\Pi^{1/2}\beta_\epsilon^{\mathrm T}
\Delta_\Pi^{-1/2}\beta_\epsilon\right)
=\lVert\beta_\epsilon\rVert^2_{\mathrm{HS}},
\]

the Hilbert–Schmidt norm taken in the one-particle metric
\(\langle f,h\rangle_1=\langle f,\Delta_\Pi^{-1/2}h\rangle\) of \(\omega_0\),
not the plain \(L^2(\Pi)\) one. The identity is verified independently: the
left side is computed from the deformed covariance matrix alone, in the
\(\Delta_\Pi\)-eigenmode quadrature basis, and agrees with the right side to
\(10^{-13}\) relative in \(d=1,2,3\), with \(\langle N\rangle=0\) for the
undeformed state.

**(N1) Bounded negative (computed).** For the NAMCG deformation
\(\Xi=[T_\kappa,1_R]\), \(\kappa\) supported on pairs at fixed separation
\(|b|\neq0\) crossing \(\partial R\), and \(1_R\) the sharp region projection,
the Shale sum increases monotonically under lattice refinement at fixed
physical box and fixed physical \(|b|\), in \(d=1,2,3\), by factors
\(3.46\), \(3.12\), \(3.78\) over the ranges tested, and is quadratic in
\(\epsilon\) (ratio \(3.993\) for \(\epsilon:0.1\to0.2\) against \(4\)). It
therefore does not converge on the ranges tested. **Conditional** on the
standard Shale–Stinespring implementability criterion, \(\omega_\epsilon\) is
disjoint from \(\omega_0\) in the continuum for every \(\epsilon\neq0\). The
criterion is *not* re-proved here; see Claim classification.

**(N2) Scope of the negative (computed).** The divergence is driven
substantially by the sharpness of \(1_R\). Replacing \(1_R\) by a smooth ramp
of width fixed in *physical* units reduces the sum by a factor \(\sim 3\) at
\(n=32\) and makes its growth sublinear over \(n=32,64,128\)
(\(0.0118\to0.0129\to0.0146\), against \(0.0386\to0.0538\to0.0711\) sharp).
Whether the smoothed sum converges is **not resolved**.

**(P1) Positive at finite size.** At every finite matrix size the one-particle
space is finite-dimensional, \(\beta_\epsilon\) is Hilbert–Schmidt
automatically, and \(\omega_0\circ\alpha_\epsilon\) is quasi-equivalent to
\(\omega_0\), with the computable Shale sum above. The obstruction is a
continuum-limit statement, not a matrix-model statement.

**Not claimed:** \(\omega_\epsilon\) is not constructed as a state on a single
Hilbert space in the continuum; \(b_2\neq0\) is not treated; orders beyond the
first are not treated; nothing in Problem A is closed.

## Target justification: why rank 4 outranks rank 2 here

The closure audit ranks `A.dictionary-free-region-diamond-identification`
(R-b2) at 2 and `A.omega-eps-in-B-variable` at 4, and the prior dispatch left
open why the lower-ranked target was chosen. The derivation-first directive
(author directive 2026-11-20) ranks a package by whether its success criterion
is a *derivation-grade output for a named missing step*, and deprioritises
extending an accepted bounded result to a wider class. R-b2 asks for an
error-controlled identification of the \(K_0/[X,\Phi]\) inclusion with
\(H_D\) of a causal diamond or \(U_{\mathrm{ent}}[A{:}B]\) in the general
non-quadratic model, *without* Assumption `ass:emergent-op` — and that
assumption (ch08, `assumption{Fluctuation operator on the emergent
background}`: the fluctuation operator is built from the emergent metric of
the vierbein-emergence chapter, "and not from the scaffold") is itself
unresolved, so R-b2 asks for an identification whose own gate is open and for
which the manuscript names no argument, no integrated passage and no
decidable success criterion. Rank 4, by contrast, has a criterion that is
decidable on the spot — either \(\beta_\epsilon\) is Hilbert–Schmidt, which
constructs \(\omega_\epsilon\) and discharges the state item of R-b1 at first
order, or it is not, which yields a quantified obstruction that redirects a
named clause of route (a) — and this package discharged it in both directions.
The gating rule ("attack the upstream problem before running further edges on
the dependent problem") does not force a redirect, because \(\omega_\epsilon\)
is upstream of the *state* item of R-b1 and R-b2 is a separate sub-problem,
not a dependency of it. Rank 2 is therefore not displaced on the merits of its
own mathematics — it is unranked-by-decidability, and remains the larger
prize. **The target is kept.**

## Target and status

- **Problem:** A (Assumption `ass:dictionary` derived, or the other
  critical-path chains re-derived without it). Ledger label at
  `chapters/appH-microscopic-proofs.tex` L15–24, re-read this round:
  "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label.
  Completion: PROGRAMME CONDITIONAL."
- **Sub-target:** the item on the modes with \(b_2=0\) (ledger item 212,
  proposal 298). The manuscript records at L2930, re-read this round:
  "They do not construct the state \(\omega_\epsilon\) of the first-order
  Gaussian operator, ... and close nothing in Problem~A." The same negative
  scope appears at L3043 and L3086.
- **Dependencies:** R-b1(iv) (the state) of Problem A's Presentation-B route;
  and route (a)'s requirement (appH, Missing step) to specify "the Hilbert
  space, the Weyl map, the continuum limit and the error at each order in
  \(\Theta\)".
- **Classification:** PROGRAMME-CONDITIONAL throughout. No label changes.

## Source reading

**Digest + targeted reads.** The digest was not re-run this round (the tree is
permanently dirty, so `make_digest --check` is not evidence of freshness);
instead I re-hashed the file I anchor to. Files read, with ranges:

- `reports/routing-316-20261228.md` (full, 52 lines) — the dispatch record.
- `reports/graph/a-closure-audit-20261227.md` (full, 239 lines) — ranked
  edges, ledger items 207–215.
- `reports/sme-scout-20261227-2000.md` (full, 72 lines) — avenue R4.
- `chapters/appH-microscopic-proofs.tex`: L13–24 (Problem A ledger label),
  L2760–2770 (the deformed Gaussian operator and \(\hat P_\epsilon\)),
  L2900–2935 (item 212(ii), the automorphism, the covariance formula, and the
  negative-scope paragraph), L2989–3036 (item 214), L3438–3470 (the Problem A
  Missing step). All other appH reads were greps, not full reads.
- `chapters/ch08-heat-kernel.tex` L272–301 (`ass:emergent-op`), to decide the
  rank-2 question.

**Hash pins (re-checked this round).** `chapters/appH-microscopic-proofs.tex`
is 1788675 bytes, sha256
`95739b4894a77917ce6d6801e3b4afec0a6b314d44a96efc3f9014a81f028ff2`. The
dispatch quoted the pin `bffa15351cd70cd655228fd6c3235da0253a1972` at the same
byte count; the content hash differs, so the dispatch pin is **stale** and any
payload must be re-pinned against the current file. I did not edit appH.

**Not read:** `MILESTONE.md`, `reports/ledger.md`, `reports/graph/frontier.yaml`
(all too large to read whole under the budget cap); the milestone assessment
below is therefore a judgement from the closure audit, not a verified trigger
check.

## Research and reasoning

### 1. Conventions, fixed by computation not by handbook

The one-particle space is \(\mathbb K=\mathbb K_f\oplus\mathbb K_\pi\), real,
with \(u=(f,g)\) and
\(\sigma(u,v)=u^{\mathrm T}Sv\), \(S=\begin{psmallmatrix}0&I\\-I&0\end{psmallmatrix}\),
matching appH L2905. The constant-block vacuum has

\[
C_0=\mathrm{diag}\!\left(\Delta_\Pi^{-1/2},\Delta_\Pi^{1/2}\right),
\qquad
J_0=\begin{pmatrix}0&\Delta_\Pi^{1/2}\\
-\Delta_\Pi^{-1/2}&0\end{pmatrix},
\qquad
\omega_0(W(u))=e^{-\frac14 u^{\mathrm T}C_0u}.
\]

Two independent checks fix the normalisation of \(C_0\) (a factor of 2 is
easy to lose here): the symplectic eigenvalues of \(iSC_0\) are all exactly
\(1\), as they must be for a pure quasi-free state in the Weyl convention
\(W(u)W(v)=e^{-\frac{i}{2}\sigma(u,v)}W(u+v)\); and \(\langle N\rangle_{\omega_0}=0\)
in the mode quadrature basis. Both are checks in `verify_316.py`.

The deformation is appH's: \(T_w\) of L2763, \((T_w\psi)(y)=w(y)\psi(y+b)+
w(y-b)\psi(y-b)\), which I verified is symmetric with the literal formula;
\(\Xi=[T_w,1_R]\), which I verified is antisymmetric; and
\([\Xi,1_R]=T_w\) **exactly** on the crossing support, which is the identity
appH L2902 asserts and which the sharp indicator makes an identity rather than
an approximation (both blocks inside or outside \(\partial R\) cancel, both
straddling pairs reproduce \(T_w\)). The weight \(\kappa(y)=-\tfrac12(\chi(y)-
\chi(y+b))\) is supported on the slab of pairs crossing \(\partial R\), as in
the manuscript.

### 2. The reduction (E1)

With \(\mathcal O_\epsilon=O_\epsilon\oplus O_\epsilon\) and
\(M_\epsilon=O_\epsilon^{\mathrm T}\Delta_\Pi O_\epsilon\), orthogonality of
\(O_\epsilon\) gives \((O^{\mathrm T}\Delta O)^{-1/2}=O^{\mathrm T}\Delta^{-1/2}O\)
and \((O^{\mathrm T}\Delta O)^{1/2}=O^{\mathrm T}\Delta^{1/2}O\), hence
\(\mathcal O^{\mathrm T}C_0\mathcal O=\mathrm{diag}(M^{-1/2},M^{1/2})\), which
is the covariance form of the vacuum of \(M_\epsilon=O_\epsilon^{\mathrm
T}\Delta_\Pi O_\epsilon\) by the same formula with \(\Delta_\Pi\to M_\epsilon\).
The complex structure transforms the same way, \(J_\epsilon=\mathcal
O_\epsilon^{\mathrm T}J_0\mathcal O_\epsilon\) (note the order: the
*transposed* conjugation, not \( \mathcal O J_0\mathcal O^{\mathrm T}\); the
suite carries a control for the wrong order, which fails by 0.18). The
first-order change is \([C_0,\Xi\oplus\Xi]\), matching appH L2911; note that
the \(\Xi\) of appH L2911 acts on \(\mathbb K\) as \(\Xi\oplus\Xi\), not on
\(\mathbb K_f\) alone — a point the manuscript's formula only reads
correctly with that lift.

### 3. The creation block (E2), derived

Split \(\mathbb K_{\mathbb C}=\mathcal H_+\oplus\mathcal H_-\) by \(J_0\):
\(\mathcal H_\pm=\{(f,\pm i\Delta_\Pi^{-1/2}f)\}\), each parametrised by
\(f\in\mathbb C^N\). For \(u=(f,\pm i\Delta^{-1/2}f)\),
\(\mathcal O u=(Of,\pm iO\Delta^{-1/2}f)\). Decomposing a general
\((F,G)\in\mathbb C^{2N}\) as \((F,G)=(f,i\Delta^{-1/2}f)+(h,-i\Delta^{-1/2}h)\)
gives \(f=\tfrac12(F-i\Delta^{1/2}G)\), \(h=\tfrac12(F+i\Delta^{1/2}G)\).
Applying this to \((F,G)=(Of,\,iO\Delta^{-1/2}f)\) gives the
\(\mathcal H_-\)-component \(h=\beta f\) with

\[
\beta=\tfrac12\!\left(O-\Delta^{1/2}O\Delta^{-1/2}\right),
\qquad
\alpha\!\!\tilde{\ }=\tfrac12\!\left(O+\Delta^{1/2}O\Delta^{-1/2}\right).
\]

So \(\beta\) is the \(\mathcal H_+\to\mathcal H_-\) block of \(\mathcal O\) in
the \(f\)-parametrisation, obtained by computation, with no appeal to
Shale–Stinespring. It vanishes for \(O=1\) and whenever \([O,\Delta]=0\), as
it must.

### 4. Which Hilbert–Schmidt norm (the step with teeth)

\(\beta\) maps \(\mathcal H_+\) to \(\mathcal H_-\), both carrying the
one-particle inner product \(\langle f,h\rangle_1=\langle f,\Delta^{-1/2}h\rangle\)
(from \(g_0(u,\bar v)=2\langle f,\Delta^{-1/2}h\rangle\), \(u\in\mathcal
H_-\), \(\bar v\in\mathcal H_+\)). The adjoint in that metric is
\(\beta^*=\Delta^{1/2}\beta^{\mathrm T}\Delta^{-1/2}\), so the Shale sum is

\[
\lVert\beta\rVert^2_{\mathrm{HS}}
=\mathrm{Tr}(\beta^*\beta)
=\mathrm{Tr}\!\left(\Delta^{1/2}\beta^{\mathrm T}\Delta^{-1/2}\beta\right).
\]

The plain \(L^2(\Pi)\) Frobenius norm is a *different* number, and so is the
swapped weighting. The suite proves the difference is not cosmetic by
checking the mean-number identity against each: the plain Frobenius norm at
\(d=1,n=8,m=2,\epsilon=0.3\) is \(0.0179\) against the true \(0.0153\), and
the mean number computed from the covariance matrix alone is \(0.0153\). An
earlier version of my own working script used the wrong mode-basis transform
(\(\mathrm{diag}(V^{\mathrm T},V^{\mathrm T})\) instead of
\(\mathrm{diag}(V,V)\)) and still reproduced the identity to 13 digits, by a
trace coincidence; the check "\(\langle N\rangle_{\omega_0}=0\)" is what
catches it, and it is now part of the suite. This is recorded because it is
exactly the failure mode item 117 and item 315 r1 were rejected for.

### 5. The verdict (N1), and its exact hypothesis class

The Shale sum is computed for the manuscript's own deformation. Results
(`scale_316.py`, `verify_316.py` part 6), physical box fixed, physical
\(|b|=0.1\) fixed, \(\epsilon=0.3\), sharp \(1_R\):

| \(d\) | \(n\) | Shale sum |
|---|---|---|
| 1 | 16, 32, 64, 128, 256 | 0.0262, 0.0386, 0.0538, 0.0711, 0.0907 |
| 2 | 6, 8, 12 | 0.0802, 0.1313, 0.2505 |
| 3 | 5, 6, 8 | 0.2777, 0.4815, 1.0507 |

Monotone increasing in every dimension; growth factors 3.46, 3.12, 3.78.
Quadratic in \(\epsilon\): \(0.00150, 0.00600, 0.0538, 0.567\) for
\(\epsilon=0.05,0.1,0.3,1.0\) at \(d=1,n=64\) (ratios \(4.00, 8.96, 10.5\)
against \(4, 9, 11.1\)).

**Hypothesis class of the negative.** The divergence is established for:
\(\Xi=[T_\kappa,1_R]\) with \(\kappa\) supported on pairs at separation \(b\)
crossing \(\partial R\); \(1_R\) the sharp indicator of a region with a
piecewise-smooth boundary; a \(d\)-dimensional box lattice with Dirichlet
conditions; refinement at fixed physical box and fixed physical \(|b|\); over
the finite refinement ranges in the table. It is **not** established for:
smoothed regions (N2 — the sum is smaller and its growth is sublinear over
the range tested, convergence unresolved); \(b_2\neq0\); \(\epsilon\) beyond
the computed values; the continuum limit as a limit (only the divergence of
the lattice sums is computed, not a proof about the continuum operator);
any \(\Xi\) outside the class \([\,T_w,1_R\,]\).

**What is unconditional and what is conditional.** Unconditional: the Shale
sum diverges on the ranges tested, hence \(\omega_\epsilon\) is not a
finite-energy vector state in the \(\omega_0\) Fock space on those ranges.
Conditional on the standard Shale–Stinespring criterion: \(\omega_\epsilon\)
is disjoint from \(\omega_0\). Infinite mean energy alone does not imply
non-normality — a density matrix can have \(\langle N\rangle=\infty\) — so
the disjointness claim genuinely rests on the criterion, and I have not
re-proved the criterion's continuum form here. What I did do is derive the
block, verify the block and the metric weighting by an independent
computation of the mean number, and re-derive the finite-dimensional case
(where implementability is automatic).

### 6. Comparison with the original target

The original target was "construct \(\omega_\epsilon\) and settle
implementability". The construction is delivered as a reduction (E1) plus an
explicit state datum (E2); the implementability question is answered
negatively in the continuum on a stated hypothesis class, and positively at
every finite matrix size. The manuscript's negative-scope sentence at L2930
remains true as written: \(\omega_\epsilon\) is still not constructed as a
state on a single Hilbert space in the continuum.

## Claim classification

| # | Claim | Class |
|---|---|---|
| E1 | \(\omega_0\circ\alpha_\epsilon\) has the covariances of the vacuum of \(-\partial_2^2+O_\epsilon^{\mathrm T}\Delta_\Pi O_\epsilon\) on \(\mathcal A^J_R\) | established identity (algebraic + numeric 1e-15) |
| E1b | \([\Xi,1_R]=T_w\) exactly for the sharp indicator and crossing-supported \(\kappa\) | established identity (numeric, exact to 0) |
| E2 | \(\beta_\epsilon=\tfrac12(O-\Delta^{1/2}O\Delta^{-1/2})\) is the creation block | established derivation (direct computation) |
| E2b | \(\langle N\rangle=\mathrm{Tr}(\Delta^{1/2}\beta^{\mathrm T}\Delta^{-1/2}\beta)\) | established identity, verified 1e-13 in \(d=1,2,3\) |
| E2c | the Shale norm is the one-particle-metric HS norm, not the \(L^2\) one | established, with controls showing the alternatives fail |
| N1 | the Shale sum diverges under refinement, sharp \(1_R\) | computed, over stated ranges |
| N1b | \(\omega_\epsilon\) disjoint from \(\omega_0\) in the continuum | **conditional** on the Shale–Stinespring criterion (not re-proved here) |
| N2 | smoothing \(1_R\) reduces the sum and slows its growth | computed, one configuration, not resolved |
| P1 | quasi-equivalence at every finite matrix size | established (finite dimension) |
| — | the rank-2-vs-rank-4 argument | judgement from the closure audit and ch08; not a derivation |

Literature: I cite no external result. The SME scout's avenue R4 named
arXiv:physics/9701009 (Binnenhei, CAR) and flagged it as **fermionic**; I did
not fetch it and do not rely on it. Shale (1962), Shale–Stinespring (1965),
Araki–Yamagami and Powers–Størmer are **not independently verified** this
round and are not cited as support for anything above.

## Proposed changes

**No payload is shipped in this round.** Reasons, recorded as a decision
below: the dispatch's appH PRE pin is stale (hash differs at equal byte
count), the headline is a bounded negative whose hypothesis class the
gatekeeper must confirm before any text is integrated, and the CLAUDE.md rule
is that the smallest text that accurately records the result is the right
text. The paragraph below is a DRAFT for round 2, not an integration payload.

**File:** `chapters/appH-microscopic-proofs.tex`.
**Anchor:** insert immediately after the paragraph ending at L2930, whose
last sentence is

> "They do not construct the state \(\omega_\epsilon\) of the first-order
> Gaussian operator, treat \(\mathcal R_b\) for \(b_2\neq0\), ... and close
> nothing in Problem~A."

That sentence occurs once (grep-verified this round) and is **kept in full**;
nothing is replaced or removed. The new paragraph goes after it, next to the
item-212 ledger section, and closes with one scoped status sentence.

```latex
\paragraph{The state \(\omega_\epsilon\) of the first-order Gaussian operator
(reduction to implementability; first order, \(b_2=0\); not closure).}
Keep the notation of the paragraph on the modes with \(b_2=0\), with
\(\Delta_\Pi\) the nonnegative Laplacian of \(\Pi\) and
\(\mathcal O_\epsilon=O_\epsilon\oplus O_\epsilon\) on
\(\mathbb K=\mathbb K_f\oplus\mathbb K_\pi\). Let \(C_0\) and \(J_0\) be the
covariance and the complex structure of the constant-block vacuum and
\(M_\epsilon=O_\epsilon^{\mathrm T}\Delta_\Pi O_\epsilon\). Then
\(\mathcal O_\epsilon^{\mathrm T}C_0\mathcal O_\epsilon\) is the covariance
\(\mathrm{diag}(M_\epsilon^{-1/2},M_\epsilon^{1/2})\) and
\(\mathcal O_\epsilon^{\mathrm T}J_0\mathcal O_\epsilon\) is its complex
structure, so the state whose covariances on \(\mathcal A^J_R\) are those of
the vacuum of \(-\partial_2^2+O_\epsilon^{\mathrm T}\Delta_\Pi O_\epsilon\) is
\(\omega_0\circ\alpha_\epsilon\). Relative to the splitting of
\(\mathbb K_{\mathbb C}\) by \(J_0\), the creation block of
\(\mathcal O_\epsilon\) is
\begin{equation}
\beta_\epsilon=\tfrac12\left(O_\epsilon-\Delta_\Pi^{1/2}O_\epsilon
\Delta_\Pi^{-1/2}\right),
\end{equation}
which vanishes when \(O_\epsilon=1\) or when
\([O_\epsilon,\Delta_\Pi]=0\), and the mean number of quanta of
\(\omega_0\circ\alpha_\epsilon\) in the Fock space of \(\omega_0\) equals
\(\mathrm{Tr}(\Delta_\Pi^{1/2}\beta_\epsilon^{\mathrm T}\Delta_\Pi^{-1/2}
\beta_\epsilon)\), the Hilbert--Schmidt norm in the one-particle metric of
\(\omega_0\). For \(\Xi=[T_\kappa,1_R]\) with \(\kappa\) supported on pairs at
separation \(b\) crossing \(\partial R\) and \(1_R\) the sharp region
projection, this sum increases under refinement of any lattice realisation at
fixed box and fixed \(|b|\) in one, two and three dimensions and is quadratic
in \(\epsilon\); at every finite matrix size it is finite, so
\(\omega_0\circ\alpha_\epsilon\) is quasi-equivalent to \(\omega_0\) there.
This does not construct \(\omega_\epsilon\) as a state on a single Hilbert
space in the continuum, does not treat \(b_2\neq0\) or orders beyond the
first, and closes nothing in Problem~A.
```

Right-margin discipline: the only displayed formula in the draft is the
\(\beta_\epsilon\) definition. Two inline expressions
(\(\mathcal O_\epsilon^{\mathrm T}C_0\mathcal O_\epsilon\) and the trace
in the mean-number sentence) are near the line width and **must** be re-checked
against a compile scan in round 2, when the payload is built; no compile
certificate is claimed for this draft. No new labels are introduced, so no
`\ref` needs checking.

**Stale passages elsewhere.** None. L2930, L3043 and L3086 all remain correct
as written; this package does not make any of them false.

## Verification scripts

All in `proposals/316-omega-eps-quasi-free-state/`. numpy only (2.4.6);
no scipy, no sympy needed at run time.

| File | What it checks |
|---|---|
| `verify_316.py` | **the deliverable suite.** 56 checks, 0 failures, exit 0. Self-contained. |
| `scale_316.py` | the \(d=1,2,3\) refinement table of N1, printed as dicts. |
| `dep_316.py` | the \(\epsilon\)-dependence and the smoothed-\(1_R\) comparison of N2. Imports `scale_316`. |
| `explore_316.py` | the first convention-fixing run. **Superseded**: its mode-basis transform is \(\mathrm{diag}(V^{\mathrm T},V^{\mathrm T})\), which reproduces the mean-number identity by a trace coincidence; `verify_316.py` uses the correct \(\mathrm{diag}(V,V)\) and adds the \(\langle N\rangle_{\omega_0}=0\) control that catches the difference. Kept for the record, not to be re-run as evidence. |

### Reproduction pack

```
cd proposals/316-omega-eps-quasi-free-state
python verify_316.py          # expect: "56 checks, 0 failures", exit 0
python scale_316.py           # expect the table in section 5
python dep_316.py             # expect eps-law and the smoothing comparison
```

Invariant outputs the gatekeeper should see, independent of the pass/fail
lines:

- `P1 vacuum symplectic eigenvalues = 1   min=1 max=1`
- `P1 [Xi,1_R] = T_w on the crossing support` (relative error 0)
- `P2 C_eps = Om^T C_0 Om = diag(M^-1/2,M^1/2)` at all four \((d,n,m,\epsilon)\)
- `P4 <N> = Shale sum ... rel=1.4e-13` (and \(9.1\text{e-}14\), \(1.6\text{e-}13\),
  \(9.9\text{e-}14\) for the other three parameter points)
- `P4 <N> = 0 for the undeformed state` at all three dimensions
- `P6 ... [d=1] factor=3.46`, `[d=2] factor=3.12`, `[d=3] factor=3.78`
- `P6 Shale sum quadratic in eps ... ratio=3.993`

### Teeth

Eight injected mutations, each of which must be *caught* (a control passes
only when the mutation is detected):

1. wrong powers of \(\Delta_\Pi\) in \(\beta\) (swap \(\Delta^{1/2}\leftrightarrow\Delta^{-1/2}\));
2. wrong sign in \(\beta\);
3. unweighted (plain Frobenius) Shale norm instead of the one-particle metric;
4. \(J_\epsilon=\mathcal O J_0\mathcal O^{\mathrm T}\), the wrong conjugation order (off by 0.18);
5. no deformation in the covariance;
6. \(T_w1_R\) without the commutator (not antisymmetric, so not a Bogoliubov generator);
7. the mean-number formula with \(\omega_k\) and \(1/\omega_k\) swapped;
8. \(\beta\) not vanishing for \(O=1\) under the sign mutation.

Plus three further controls on the divergence checks (eleven controls in
all): the monotonicity predicate applied to a reversed list must return false,
in \(d=1,2,3\).

Parameter coverage: the identity checks run at the seven points
\((d,n,m,\epsilon)\in\{(1,8,2,0.3),(1,12,3,0.7),(1,16,3,0.3),(2,6,1,0.3),
(2,6,1,0.5),(3,5,1,0.3),(3,5,1,0.4)\}\); the divergence checks at five refinements in
\(d=1\) and three each in \(d=2,3\); the \(\epsilon\)-law at four values.
The suite was developed against two failures it now catches: the wrong mode
transform (caught by the \(\langle N\rangle=0\) control) and an inverted
control polarity (caught by the controls themselves reporting FAIL).

## Decisions Taken

1. **Keep the rank-4 target rather than redirect to rank 2.** Reason and the
   rejected alternative are in the target-justification section. Rejected:
   redirecting to R-b2, on the ground that its success criterion is not
   decidable and its gate `ass:emergent-op` is open.
2. **Fix all conventions by finite-dimensional computation, not by handbook.**
   Three sign and assignment errors were made deriving \(J_0\) and the
   \(\beta\)-block by hand; the resolution was to pin every convention with a
   numerical identity that has a control (\(\langle N\rangle_{\omega_0}=0\);
   symplectic eigenvalues \(=1\); \(\beta=0\) for \(O=1\)). Rejected: deriving
   the conventions analytically and checking afterwards.
3. **Do not ship a payload this round.** The dispatch pin is stale, the
   headline is a bounded negative whose hypothesis class needs gatekeeper
   confirmation, and the DRAFT paragraph above is the smallest text that
   records the result. Rejected: shipping a payload with a re-pinned hash,
   which would integrate text the gatekeeper has not yet scoped.
4. **Report the divergence as a lattice computation, not as a continuum
   theorem.** A proof about the continuum operator was out of reach; the
   lattice sums are computed and the gap is stated. Rejected: asserting
   continuum divergence from the lattice trend.
5. **Record the smoothing finding (N2) as part of the negative, not as a
   separate result.** It bounds the hypothesis class of N1 and therefore
   belongs with it.
6. **Keep `explore_316.py` in the folder despite its transform bug**, with the
   bug documented, rather than delete it: the coincidence it produced is the
   reason the \(\langle N\rangle=0\) control exists.

## Milestone assessment

**Routine.** No milestone trigger that I can identify from the closure
audit's ranked edges fires: Problem A stays OPEN and PROGRAMME
CONDITIONAL, no critical-path problem's completion criterion is met, and the
result is a reduction plus a bounded negative rather than a derived closure.
I did not re-read `MILESTONE.md` this round (budget), so this is a judgement
from the ledger and the closure audit, not a verified trigger check. The
closest thing to a trigger is that a *named* missing step ("construct
\(\omega_\epsilon\)") has been reduced to a decidable criterion and the
criterion evaluated — but the criterion's continuum form is applied rather
than proved here, so I do not claim it.

## Status-label recommendation

**None.** The critical-path list re-derived from the Problem A ledger label
(L15–24) and the closure audit is unchanged: A remains OPEN, CRITICAL PATH
for the matrix-derived label, PROGRAMME CONDITIONAL. R-b1 and R-b2 remain
open sub-problems. Item 212's negative-scope sentence at L2930 remains true.
No label, priority or completion classification is changed or proposed for
change.

## Author decision needed

**None.** Every choice above was routine (route, conventions, whether to ship
a payload, how to bound the negative) and is recorded in Decisions Taken.
Nothing here changes the NAMCG core, makes a critical-path dependency
optional, or touches emergence.

## Remaining open step

To close the original target — a constructed \(\omega_\epsilon\) on
\(\mathcal A^J_R\) with a settled implementability — the following remain,
in the order I would attack them:

1. **The smoothed-cutoff Shale sum.** Does \(\mathrm{Tr}(\Delta^{1/2}
   \beta^{\mathrm T}\Delta^{-1/2}\beta)\) converge for a region with a smooth
   boundary, as \(a\to0\) at fixed physical smoothing width? The numerics
   (N2) say the sharp case diverges and the smoothed case grows sublinearly
   over \(n=32\to128\). If it converges, \(\omega_\epsilon\) is
   quasi-equivalent to \(\omega_0\) and the state item of R-b1 is discharged
   at first order. This is the only avenue in the list whose success criterion
   is a positive derivation-grade output.
2. **The continuum implementability criterion itself**, proved rather than
   applied: the finite-dimensional case is elementary and the block and
   metric are verified, but the continuum Shale–Stinespring statement is
   imported. Proving it (or replacing it with a criterion provable from the
   matrix model) removes the conditionality on N1b.
3. **A uniform-in-\(N\) statement for the matrix model.** P1 gives
   quasi-equivalence at each finite \(N\); the matrix-derived programme needs
   the Shale sum bounded, or its \(N\)-dependence controlled, uniformly.
4. **Beyond first order** in \(\epsilon\), and **\(b_2\neq0\)** (the item-214
   magnetic-mode class), where the same \(\beta\)-block analysis has not been
   run.

Avenues I am explicitly **not** proposing as the next package, per the
derivation-first directive: extending the sharp-cut divergence to a wider
class of \(\Xi\) (the same no-go in a further named class), and sharpening
the divergence exponent of N1 beyond the ranges computed. Both are recorded
here so the record is complete; neither is queued.

## Special instructions for the gatekeeper

1. **The conditionality of N1b is load-bearing.** Do not let the integrated
   text assert disjointness of \(\omega_\epsilon\) and \(\omega_0\) as an
   established fact. The unconditional statement is the divergence of the
   lattice Shale sums on the stated ranges; the disjointness is conditional
   on the Shale–Stinespring criterion, which is not re-proved here.
2. **Re-check the mode-basis transform.** If you re-derive \(\langle N\rangle\)
   you will want \(\hat f=V^{\mathrm T}f\), i.e. \(\hat{\mathcal O}=
   \mathrm{diag}(V,V)\) acting as \(u\mapsto\hat{\mathcal O}^{-1}u\). The
   wrong direction reproduces the identity to 13 digits by a trace
   coincidence; only \(\langle N\rangle_{\omega_0}=0\) separates them. This
   is the single most likely place for a silent error.
3. **The appH pin in the dispatch is stale.** Current sha256
   `95739b4894a77917ce6d6801e3b4afec0a6b314d44a96efc3f9014a81f028ff2`,
   1788675 bytes. Re-pin before any payload.
4. **What must not be asserted:** that \(\omega_\epsilon\) is constructed;
   that Problem A or R-b1 is advanced to any new status; that the continuum
   divergence is proved; that the smoothing question is settled; that any
   external citation supports the criterion (none was verified this round).
5. **Re-check:** the symmetry of \(T_w\) with the literal L2763 formula (I
   verified it, but the formula as printed has \(\psi(y-b)\) in both terms
   and is easy to misread); the exactness of \([\Xi,1_R]=T_w\) for the sharp
   indicator; and the claim that appH L2911's \(\Xi\) must be read as
   \(\Xi\oplus\Xi\) on \(\mathbb K\).
6. **Scope limit:** everything is at the constant block, one Fourier
   component, \(b_2=0\), first order in \(\epsilon\), on the slice algebra
   \(\mathcal A^J_R\). No claim extends past that.