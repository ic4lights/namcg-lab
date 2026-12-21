# Proposal 248-f-coupled-phi-a-hessian, round 1

## Result

**The target I was dispatched on is already integrated text; the package that survives is a
consistency and scope correction on Problem F, backed by an exact verification that widens the
hypothesis class of the integrated identity.**

Three statements, in the order the gatekeeper should read them.

**(R1) The coupled \(\Phi\)–\(A_\mu\) quadratic Hessian is already in the manuscript.** The
target I selected from appH L5104–5105 ("quadratic mixing of \(A_\mu\) with \(\Phi\) through the
covariant derivative is not evaluated, and no gauge-fixed coupled Hessian is given") is discharged
about 220 lines later, in the same Problem F section, by the paragraph
"Conditional gauge-fixed Hermitian block in the compact \(U(4)\) branch" (appH L5327–5361), which
displays

\[
  S_{\Phi,A}^{(2)}
  =\int\mathrm{d}^4x\,\sqrt{-g^{(0)}}\,
   \operatorname{Tr}\!\left[-g^{(0)\mu\nu}\bigl(\partial_\mu H\,\partial_\nu H
   +(\partial_\mu Y-vA_\mu)(\partial_\nu Y-vA_\nu)\bigr)-\lambda v^2H^2\right]
\]

with \(\Phi=v\mathbb I+H+iY\). I re-derived this independently and confirmed it. **It is not new
work and I do not propose it as new work.**

**(R2) The hypothesis class of that identity is wider than the paragraph's scope, and this is
verified exactly, not argued.** `verify_248.py` expands `eq:Smicro` with `eq:V` pointwise in \(x\)
over the exact ring of Gaussian rationals (no floating point) and confirms the completion of the
square for: locked-block size \(n\in\{2,3,4,5\}\) (not only \(4\times4\)); arbitrary Hermitian
\(A_\mu\) (not only a \(U(4)\) connection); arbitrary diagonal symmetric contracted metric
\(\sigma^{\mu\nu}=-g^{(0)\mu\nu}\) with independent signs \(\epsilon_\mu\), so both the Euclidean
and the Lorentzian scaffold; and off-default negative \(v\) and \(\lambda\). The only three inputs
are: \(A_\mu\) Hermitian; `eq:Smicro` displays no \(F_{\mu\nu}F^{\mu\nu}\) term; the contracted
metric symmetric. **None of the three refers to the branch being compact.** Two further exact facts
come out of the same run: the \(H\) block decouples from \((Y,A_\mu)\) *exactly* (the would-be
\(H\)–\(A_\mu\) mixing is \(\sigma^{\mu\nu}\bigl(\mathrm{Tr}[A_\mu\partial_\nu H]-\mathrm{Tr}[\partial_\mu H\,A_\nu]\bigr)\),
antisymmetric in \(\mu\nu\), hence zero); and the first variation of the density vanishes at
\(\Phi=v\mathbb I\), \(A_\mu=0\) for arbitrary first derivatives of the fluctuation (no tadpole),
so the expansion is about a stationary point.

**(R3) The consequence is a relocation of the obstruction, and a correction of a materially false
sentence.** For the \(\mathrm{SO}(3,1)\)-compatible construction the Hessian algebra is *not* the
obstruction — R2 shows the identity goes through verbatim. What the compact branch supplies and the
\(\mathrm{SO}(3,1)\) branch does not is the **flat-direction count**: under boosts the generators are
real symmetric, hence Hermitian, hence they lie in \(H\), while `eq:V` is not boost invariant
(appH L5196–5284, already recorded). The two proposed edits make the Problem F section say this
consistently: EDIT A removes the false gap sentence and points at the paragraph that discharges it;
EDIT B records R2's hypothesis class and the relocation at the point where the identity is displayed.

**Nothing is closed.** Problem F's missing step (appH L5083–5090) is untouched: the gauge-fixed
Goldstone, diffeomorphism-ghost and local-Lorentz-ghost operators and weights, the per-sector
proper-time limits, the thresholds, the continuation and the finite-counterterm scheme are all still
unspecified. Problem D is untouched. No status, priority or completion label is proposed to change.

## Target and status

**Problem F: coefficients \(A,B,C\)** — `chapters/appH-microscopic-proofs.tex`, section
`sec:status-F` (starts L5070).

Ledger label, quoted verbatim (L5073–5077):

> Status: OPEN. Priority: CRITICAL PATH. Completion:
> PROGRAMME CONDITIONAL. Reduced-scope result: treating
> \(G_{\mathrm{eff}}\) as an input leaves F OPEN and does not satisfy
> the matrix-derived criterion.

**Original target** (missing step, L5083–5090, verbatim):

> Specify the gauge-fixed fluctuation, Goldstone, diffeomorphism-ghost,
> and local-Lorentz-ghost operators and weights; per-sector proper-time
> limits; massive threshold functions if masses are resummed; the
> continuation; and the finite-counterterm scheme. Then evaluate the
> weighted \(a_1\) and curvature-linear \(a_2\) contributions in that
> scheme. Until this is completed, Problem~F remains open, and the
> asserted \(N_{\mathrm{eff}}=+2\) count does not close it.

**Classification: PROGRAMME CONDITIONAL**, and this package does not move it.

**Dependencies.** F's sector sum is gated on D: appH L5286–5325 lists what is not supplied and
attributes the \(K\) and \(A_\mu\) sector operators to "the \(G_{\mathrm{int}}\) and potential
choices of Problem D". N is gated on F: Problem N's missing step (L6953 ff.) is stated for "the
values of \(\alpha\) and \(G_{\mathrm{eff}}\) computed in Problem~F". So the live gating chain is
**D → F → N**. Chapter 17's recommended order (`sec:ch17-order`) places D1, then C, F, N, B, G, with
A and E unplaced; a derivation of B or F that still invokes `ass:dictionary` is DERIVED only after
Problem A. F is therefore in the critical-path set and downstream of D.

**Why this package rather than a derivation of F's missing step.** F's missing step is gated on D,
and D's missing step (L3773–3863) is to derive \(\mathrm{SO}(3,1)\) from the matrix algebra or to
state that Presentation A is not ontologically prior, and to derive the locked frame and its
non-degeneracy. That is not reachable by a within-core quadratic computation. Under the
derivation-first dispatch rule I therefore took the smallest rigorous result that (i) is on the
critical path, (ii) is not already integrated, and (iii) relocates a missing ingredient to where it
actually sits. R2/R3 do (iii).

## Source reading

**digest + targeted reads.** `scratch/digest.md` was read in full mode at the start of the task; the
tree is permanently dirty, so per the standing memory note `make_digest --check` is not treated as
evidence of freshness and every anchor was re-pinned by sha1 before use (PRE pin below).

Read in full: the Problem F ledger section (appH L5070–5560, including the "Quadratic Hessian of
the displayed action", "Mass-resummed curvature threshold", "The assumed group
\(G_{\mathrm{int}}\supseteq\mathrm{SO}(3,1)\) and the displayed potential", "Sector sum: a bound from
the universal \(a_1\) piece", "Conditional gauge-fixed Hermitian block in the compact \(U(4)\)
branch", "Finite-cell check of the ultralocal determinants", and "Which metric the scaffold one-loop
action induces" paragraphs); the Problem D missing step (L3773–3863); the Problem C missing step
(L3770–3771); the Problem N section (L6953–7022); `chapters/ch17-agenda.tex` (`sec:ch17-order`,
L647–676); `chapters/ch03` `eq:Smicro`/`eq:Dmu-Phi`/`eq:V`; `reports/sme-scout-20261220-2316.md`;
`reports/ledger.md` blocks ## 243–## 247; `proposals/247-b-stationarity-first-number/JOURNAL.md`;
`reports/graph/frontier.yaml` (stale, item 247 not recorded — pointer only).

**Duplication scan.** Before writing any proposal text I grepped `chapters/` for
`complete the square|Higgs|eaten|auxiliary field|field.strength|F_{\mu\nu}|pure gauge|unitary
gauge` and read every hit. This is what found the duplication at appH L5327–5361 and caused the
target to be re-scoped mid-task. The same scan ruled out as already worked: the boost-invariant /
indefinite-contraction potential (L4130–4260, L4159–4260, L4393–4486); the Fierz–Pauli structure
(L4295, L4366, L4482–4542, L5112, L5575–5600); the ultralocal-determinant finite-cell computation
(L5402–5438); the mass-resummed threshold (L5199–5256); the sector-sum bound (L5286–5325).

No file was unreadable.

## Research and reasoning

### The expansion

Restrict to a square locked \(n\times n\) block, expand `eq:Smicro` with `eq:V` on the flat scaffold
about \(\Phi=v\mathbb I+d\) at \(A_\mu=0\), and split \(d=H+iY\) with \(H,Y\) Hermitian (the
manuscript's \(K=(d-d^\dagger)/2\) is \(K=iY\)). Write \(P_\mu=\partial_\mu H\),
\(Q_\mu=\partial_\mu Y\), \(\sigma^{\mu\nu}:=-g^{(0)\mu\nu}\) symmetric, and scale
\(\Phi_t=v\mathbb I+t\,d\), \(A_{\mu,t}=tA_\mu\), \(\partial\Phi_t=t(P_\mu+iQ_\mu)\).

To second order,
\[
  (D_\mu\Phi)^\dagger(D_\nu\Phi)
  =\partial_\mu d^\dagger\,\partial_\nu d
   +iv\bigl(A_\mu\partial_\nu d-(\partial_\mu d^\dagger)A_\nu\bigr)
   +v^2A_\mu A_\nu .
\]

Contracting with symmetric \(\sigma^{\mu\nu}\):

- \(\sigma^{\mu\nu}\mathrm{Tr}[\partial_\mu d^\dagger\partial_\nu d]
   =\sigma^{\mu\nu}\bigl(\mathrm{Tr}[P_\mu P_\nu]+\mathrm{Tr}[Q_\mu Q_\nu]\bigr)\), because the
  imaginary piece \(i\sigma^{\mu\nu}\bigl(\mathrm{Tr}[P_\mu Q_\nu]-\mathrm{Tr}[Q_\mu P_\nu]\bigr)\)
  is antisymmetric in \(\mu\nu\).
- The mixing term reduces, using \(\partial_\nu d-(\partial_\nu d)^\dagger=2i\,\partial_\nu Y\), to
  \(-2v\,\sigma^{\mu\nu}\mathrm{Tr}[A_\mu Q_\nu]\). **Only \(Y\) mixes with \(A_\mu\); \(H\) does
  not.**
- \(\Phi^\dagger\Phi-v^2\mathbb I=2vH+d^\dagger d\), so \(V^{(2)}=\lambda v^2\mathrm{Tr}H^2\),
  independent of \(Y\) and of \(A_\mu\).

Hence, pointwise,
\[
  c_2=\sigma^{\mu\nu}\mathrm{Tr}[P_\mu P_\nu]
      +\sigma^{\mu\nu}\mathrm{Tr}[W_\mu W_\nu]-\lambda v^2\mathrm{Tr}H^2,
  \qquad W_\mu:=\partial_\mu Y-vA_\mu ,
\]
which for \(\sigma^{\mu\nu}=-g^{(0)\mu\nu}\) is verbatim appH L5343–5346. The completion of the
square is exact: \(\sigma^{\mu\nu}\mathrm{Tr}[W_\mu W_\nu]\) expands to
\(\sigma^{\mu\nu}\bigl(\mathrm{Tr}[Q_\mu Q_\nu]-2v\mathrm{Tr}[A_\mu Q_\nu]+v^2\mathrm{Tr}[A_\mu
A_\nu]\bigr)\) using \(\sigma^{\mu\nu}\mathrm{Tr}[Q_\mu A_\nu]=\sigma^{\mu\nu}\mathrm{Tr}[A_\mu
Q_\nu]\) by relabelling.

### Gauge structure (verified, not assumed)

From \(D_\mu(U\Phi)=U D_\mu\Phi\) with \(U=I+i\theta\), \(\theta\) Hermitian,
\[
  A'_\mu=U A_\mu U^{-1}-i(\partial_\mu U)U^{-1},
  \qquad
  \delta A_\mu=\partial_\mu\theta+i[\theta,A_\mu],\quad \delta\Phi=i\theta\Phi .
\]
At the vacuum \(\delta\Phi=iv\theta\) is anti-Hermitian, so \(\delta H=0\) and \(\delta Y=v\theta\);
\(\delta W_\mu=v\,\partial_\mu\theta-v\,\partial_\mu\theta=0\) at \(A_\mu=0\). The script verifies
the **exact** identity with closed remainder,
\[
  A'_\mu(s)-A_\mu-s\,E_\mu
  =s^2\bigl([\theta,A_\mu]-iG_\mu\bigr)U(s)^{-1}\theta,
  \qquad E_\mu=G_\mu+i[\theta,A_\mu],
\]
for \(U(s)=I+is\theta\), \(\partial U=isG\), at \(s=1,2,3\). The \(s\to0\) content is the linearised
law; the remainder is exact, so no series truncation is hidden. (An earlier draft of the script
extracted the linear coefficient by Lagrange interpolation on \(s=0,1,2\); that is invalid because
\(A'(s)\) is rational in \(s\), not polynomial. It was replaced.)

### What the verification adds beyond the integrated text

| property | integrated paragraph (L5327–5361) | verified here |
|---|---|---|
| locked-block size | \(4\times4\) (U(4)) | \(n=2,3,4,5\) |
| connection | Hermitian \(U(4)\) | any Hermitian \(A_\mu\) |
| scaffold | Euclidean | either signature, independent \(\epsilon_\mu\) |
| \(v,\lambda\) | positive | also negative |
| \(H\)–\(A_\mu\) decoupling | stated | proved exactly |
| no tadpole | not stated | proved exactly |
| gauge law | FP operator \(\mathbb I_{16}\) stated | exact identity with remainder |

### Avenues explored and rejected as already worked (see Source reading)

Ranked, derivation-first, by whether exploring them could yield positive derivation-grade data for a
named missing step of F or D:

1. **The scaffold-to-composite metric map.** appH L5440–5497 computes the scaffold one-loop action
   and records that on the flat scaffold with \(\bar\Phi=(v+\sigma)\mathbb I\) the \(\Lambda_{\mathrm{UV}}^2\)
   term \(\tfrac{\Lambda_{\mathrm{UV}}^2}{32\pi^2}\int\sqrt{g^{(0)}}\,\mathrm{tr}\,E(\sigma)\) with
   \(\mathrm{tr}\,E(\sigma)=16\lambda(v^2+4v\sigma+2\sigma^2)\) "contains no \((\partial\sigma)^2\)",
   and that building the operator on \(g\) instead — *as `ass:emergent-op` assumes* — gives
   \(-\mathcal N_0\Lambda_{\mathrm{UV}}^2(\partial\sigma)^2/(32\pi^2v^2)\), "the induced term of
   `eq:Z-sigma`". **The replacement \(g^{(0)}\mapsto g\) is assumed, not derived.** On the flat
   scaffold \(g=(1+\sigma/v)^2\eta\) by `eq:repairII-trace`, i.e. the two metrics are *conformally*
   related, so a Weyl-transformation computation of the Seeley–DeWitt coefficients is the natural
   next step. I grepped `chapters/` for `Weyl|conformal`: every hit is Weyl *quantization* / Weyl
   pairs in Problem A; I found **no** Weyl-rescaling computation of the heat kernel. This is the
   strongest positive-aimed avenue I found and it is unworked. It is also the item-247 gatekeeper's
   avenue (2), the upstream gating step for Problem B.
2. **The boost-invariant potential.** appH L4130–4260 and L4393–4486 already carry the
   boost-invariant completed action, its quadratic test and the indefinite gauge kinetic terms.
   Expected output of further work is mostly the same bounded no-go in a wider class — recorded at
   the bottom of this list per the 2026-11-20 directive, not proposed.
3. **The Fierz–Pauli / tensor-block structure** (Problem C dependency): already worked at L4295,
   L4366, L4482–4542, L5112, L5575–5600.
4. **Extending the compact-branch no-go to a wider class**: explicitly deprioritized by the
   derivation-first rule. Recorded at the bottom.

Avenue 1 is gated on nothing in this package and can be dispatched independently; it consumes
`eq:repairII-trace` and `ass:emergent-op` as inputs and would either derive the \((\partial\sigma)^2\)
induced term or produce a bounded no-go with a named hypothesis class.

## Claim classification

| # | claim | class |
|---|---|---|
| C1 | The quadratic expansion of `eq:Smicro` with `eq:V` about \(\Phi=v\mathbb I+H+iY\) at \(A_\mu=0\) is \(c_2=\sigma^{\mu\nu}\mathrm{Tr}[PP]+\sigma^{\mu\nu}\mathrm{Tr}[WW]-\lambda v^2\mathrm{Tr}H^2\) with \(W=\partial Y-vA\), pointwise, for the hypothesis class in R2. | **established** (exact rational arithmetic, 6 cases, 11 positive controls) |
| C2 | \(H\) does not mix with \(A_\mu\) at quadratic order; only \(Y\) does. | **established** (antisymmetry argument + C1) |
| C3 | The \(H\) block decouples from \((Y,A_\mu)\) exactly, so the Hessian is block diagonal in \((H,Y,A)\). | **established** (C1 + C2) |
| C4 | \(\Phi=v\mathbb I\), \(A_\mu=0\) is a stationary point: the first variation of the density vanishes for arbitrary first derivatives of the fluctuation. | **established** (c\(_0\)=c\(_1\)=0 exactly, arbitrary \(P,Q\)) |
| C5 | The gauge law \(\delta A_\mu=\partial_\mu\theta+i[\theta,A_\mu]\), \(\delta Y=v\theta\), \(\delta H=0\), and \(W\) invariant at \(A_\mu=0\). | **established** (exact identity with closed remainder at \(s=1,2,3\)) |
| C6 | The identity does not require the branch to be compact, the block to be \(4\times4\), or the scaffold to be Euclidean. | **established** (R2 table; the three inputs are signature- and branch-independent) |
| C7 | The integrated formula at appH L5340–5347 is correct. | **established** (independently re-derived and verified) |
| C8 | appH L5104–5105 ("no gauge-fixed coupled Hessian is given") is materially false about its own section. | **established** (L5327–5361 gives one; both anchors verified unique) |
| C9 | For the \(\mathrm{SO}(3,1)\)-compatible construction the obstruction is the flat-direction count, not the Hessian algebra. | **conditional** — it follows from C1/C6 together with the *already recorded* boost non-invariance of `eq:V` (L5196–5284); it does not derive a boost-invariant potential. |
| C10 | On the flat scaffold \(g^{(0)}\) and \(g\) are conformally related, \(g=(1+\sigma/v)^2\eta\). | **input** — `eq:repairII-trace`, as cited by the manuscript. |
| C11 | A Weyl-rescaling computation would supply the \((\partial\sigma)^2\) induced term without `ass:emergent-op`. | **conjecture / mechanism** — unworked; offered only as the ranked next avenue. |
| C12 | F's missing step is discharged by anything in this package. | **false** — explicitly not claimed. |

No citation is introduced. No number is introduced that does not already appear in the repository.

## Proposed changes

Two in-line corrections to `chapters/appH-microscopic-proofs.tex`. Nothing else is touched. No
label is added, so no `\ref` is added and no duplicate-label risk arises.

### EDIT A — scope the false gap sentence and point at the paragraph that discharges it

File: `chapters/appH-microscopic-proofs.tex`, Problem F section, paragraph "Quadratic Hessian of the
displayed action (conditional; not closure)", line 5103.

Anchor, quoted, occurs exactly once (verified, count = 1), 202 bytes:

```
This is the \(\Phi\)--\(\Phi\) block at fixed \(A_\mu=0\);
quadratic mixing of \(A_\mu\) with \(\Phi\) through the covariant
derivative is not evaluated, and no gauge-fixed coupled Hessian is given.
```

**Kept:** the sentence "This is the \(\Phi\)--\(\Phi\) block at fixed \(A_\mu=0\)." (punctuation
changed from `;` to `.`); every other sentence of the paragraph, including the field equation, the
absence of a \(\psi\)/\(T_{\mu\nu}\) identification, the missing field-strength term, the
Fierz–Pauli remark and the closing "does not close F or D" sentence, is unchanged.

Replacement (305 bytes):

```latex
This is the \(\Phi\)--\(\Phi\) block at fixed \(A_\mu=0\). The
quadratic mixing of \(A_\mu\) with \(\Phi\) through the covariant
derivative is evaluated below, in the paragraph on the compact gauge-fixed
Hermitian block; it is not evaluated here for the
\(\mathrm{SO}(3,1)\)-compatible construction.
```

### EDIT B — record the hypothesis class and the relocation, at the point of the identity

File: `chapters/appH-microscopic-proofs.tex`, paragraph "Conditional gauge-fixed Hermitian block in
the compact \(U(4)\) branch (not closure)", immediately before the sentence beginning "Choose the
linearized unitary gauge".

Anchor, quoted, occurs exactly once (verified, count = 1):

```
Choose the linearized unitary gauge
```

**Kept:** the displayed formula and the sentence "Thus the derivative mixing is between \(Y\) and
\(A_\mu\), not \(H\) and \(A_\mu\)." stay exactly where they are and immediately precede the
insertion; the whole gauge-fixing discussion, the \(\mathbb I_{16}\) Faddeev–Popov operator, the
\(w=-2\) weight and the "not Laplace-type heat-kernel sectors" conclusion are unchanged and stay
after the insertion.

Insertion (784 bytes; a pure insertion, the anchor is preserved):

```latex
The identity is pointwise in \(x\). Its inputs are that \(A_\mu\) is
Hermitian, that Equation~\eqref{eq:Smicro} displays no
\(F_{\mu\nu}F^{\mu\nu}\) term, and that the contracted metric is
symmetric; none of the three refers to the branch being compact, to the
locked block being \(4\times4\), or to the scaffold being Euclidean. The
\(H\) block therefore decouples from \(Y\) and \(A_\mu\) exactly, and the
first variation of the density vanishes at \(\Phi=v\mathbb I\),
\(A_\mu=0\) for arbitrary first derivatives of the fluctuation. What the
compact branch supplies and the \(\mathrm{SO}(3,1)\)-compatible
construction does not is the flat-direction count: under boosts the
generators are Hermitian and lie in \(H\), while Equation~\eqref{eq:V} is
not boost invariant.
```

Both `\eqref` targets, `eq:Smicro` and `eq:V`, were confirmed present in the manuscript's label set
(599 labels collected by `payload_kit.chapter_labels()`).

### Stale passages elsewhere

None. The two edits are local to the Problem F section. No other chapter cites appH L5104–5105.
`reports/graph/frontier.yaml` is stale (item 247 not recorded) and is not edited by this package.

## Verification scripts

All in `proposals/248-f-coupled-phi-a-hessian/`.

### `verify_248.py` — exact expansion and completion of the square

Arithmetic is exact over the Gaussian rationals: every matrix entry is a pair of
`fractions.Fraction`. **There is no floating point in the file.** Coefficients in the scaling
parameter \(t\) are obtained by an exact Vandermonde solve over \(\mathbb Q(i)\), not by
finite differences (the naive inversion \(a_k=\frac1{k!}\sum_j(-1)^{k-j}\binom kj f(j)\) is valid
only for polynomials of degree \(\le k\) and silently added higher coefficients — that bug was found
and fixed during this task, and is recorded in `JOURNAL.md`).

Re-run command (from anywhere; the script takes no arguments):

```
python "C:/Users/redgi/Projects/namcg-lab@gpu/proposals/248-f-coupled-phi-a-hessian/verify_248.py"
```

Expected invariant output — last three lines, and exit status 0:

```
checks run: 119   failures: 0   positive controls: 11
RESULT: ALL PASS
```

Every one of the six cases must print, and must print `OK` for:
`C-1 degree guard` (the density is a polynomial of degree \(\le4\) in \(t\); \(c_5=c_6=c_7=0\)),
`C0 no tadpole`, `C1 exact c2 equals the hand expansion`, `C3 completion of the square holds
exactly`, `C4 A=0 slice`, `C5a`/`C5b` (even part homogeneous of degree 2, odd part of degree 1),
`C5c`/`C5d` (both parts nonzero — the teeth), `C6 exact gauge law with closed remainder`, `C6b`,
`C6c`, `CTRL-C6c`. All eleven `CTRL-*` must print `OK`.

Off-default parameter coverage (the gatekeeper should re-run with these): \(n=2\) and \(n=5\)
(seeds 24806, 24804); negative \(v=-7/3\) and \(\lambda=-5/2\) (seed 24805); Lorentzian
\(\epsilon=(1,-1,-1,-1)\) (seeds 24802, 24804, 24806).

Positive controls, each of which must FIRE (a dead control invalidates the run):

| control | injects | expected |
|---|---|---|
| CTRL-1 | mixing sign \(+2v\) instead of \(-2v\) | detected |
| CTRL-2 | drop the potential term | detected |
| CTRL-3 | \(A^2\) coefficient scaled by \(1/2\) | detected |
| CTRL-4 | completion sign \(W=Q+vA\) | detected |
| CTRL-5 | drop the whole \(A\)-block | detected |
| CTRL-6 | spurious \(H\)–\(A\) mixing term | detected |
| CTRL-7 | spurious extra \(A^2\) term | detected |
| CTRL-8 | \(\mathrm{Tr}[A_\mu,A_\nu]=0\) identically (so a bare \(F_{\mu\nu}\) cannot enter the trace) | holds |
| CTRL-9 | perturb one evaluation point | corrupts \(c_2\) |
| CTRL-10 | Hermiticity guard on a non-Hermitian matrix | fires |
| CTRL-11 | `minv U U = I` exactly | holds |

Recorded output: `verify_248_output.txt` (12,650 bytes, exit 0).

### `make_payload248r1.py` — payload guards, splice, byte accounting

Run from the repository root:

```
python proposals/248-f-coupled-phi-a-hessian/make_payload248r1.py
```

It writes only inside the proposal folder. Expected invariant output — last two lines and exit 0:

```
own+kit checks recorded: 23   failures: 0
RESULT: ALL PASS
```

Pin and splice chain (also in `splice-report-r1.txt` and `make_payload248r1_output.txt`):

```
PRE   chapters/appH-microscopic-proofs.tex  sha1=0658413f502579940f39d536d4abae9e960cf059  bytes=1400059  (7296 CRLF lines)
PAYA  sha1=f9ef877d8a6d2ff780440c0586777a4287b018e3  bytes=305   (replaces 202 bytes at line 5103; delta +103)
PAYB  sha1=7d5095223ce4101733d655ba3c5bd79c851bde4f  bytes=784   (pure insertion; delta +784)
POST  sha1=13063fed2770c2fb4d1c0144194d463a05bfb258  bytes=1400946  (7310 CRLF lines)
```

Byte accounting: \(1400059-202+305+784=1400946\). Both edits were recomputed independently by
slicing (prefix / payload / suffix equality asserted), not by trusting `str.replace`.

Kit guard lines (all `FIRED`, none `DEAD`), printed twice, once per payload:

```
payload guards: CLEAN
CTRL-FIRED bom / bare-lf / bare-cr / control-byte / double-blank / trailing-ws
CTRL-FIRED label:no-such-label-kit / display-balance / inline-balance / brace-balance
CTRL-FIRED long-inline / non-ascii / closer / closer-count
CTRL-FIRED closure-claim / process-language / new-label
CTRL-FIRED escape-tail / inline-split / double-backslash-cmd / orphan-name
```

Guards the kit lacks, added here with their own positive controls (all three FIRE for each payload):

```
CTRL-248A-FIRED G1-backslash-survival      CTRL-248B-FIRED G1-backslash-survival
CTRL-248A-FIRED G2-not-inline-text         CTRL-248B-FIRED G2-not-inline-text
CTRL-248A-FIRED G3-spacing                 CTRL-248B-FIRED G3-spacing
```

G1 compares the backslash-command multiset of the source file with that of the CRLF payload (the
item-144 escape-eating lesson); the injected corruption is `\Phi` → `Phi`. G2 rejects display
delimiters, `\paragraph`, `\label`, `\cite`, `\item` in an in-line payload. G3 rejects double spaces
and space-before-punctuation.

Additional splice guards, all `OK`: EDIT A and EDIT B anchors occur exactly once; the false gap
claim is present in PRE exactly once and absent from POST; the referenced paragraph heading exists
in PRE exactly once; the pointer sentence occurs exactly once in POST; CRLF-only and no-BOM
preserved. Positive controls: a doubled anchor is detected (count 2); a misspelt paragraph
reference is detected (count 0).

### Compile certificate (out-of-repo)

```
python scripts/payload_kit.py cert <scratch-outside-repo> \
    chapters/appH-microscopic-proofs.tex=proposals/248-f-coupled-phi-a-hessian/appH-spliced-r1.tex \
    --probe "compact gauge-fixed" --probe "not boost invariant"
```

```
13063fed2770c2fb4d1c0144194d463a05bfb258 chapters/appH-microscopic-proofs.tex (1400946 B)
sequence: pdflatex; bibtex; pdflatex; pdflatex  rc=[0, 0, 0, 0]
undefined citations: 0, undefined references: 0, multiply defined: 0, "There were undefined": 0
bibtex Warning--: 0
Overfull hbox: total 0, > 2.0pt 0, max 0.000pt
Output written: 589 pages, 4181562 bytes
probe 'compact gauge-fixed': 1
probe 'not boost invariant': 1
throwaway repo (core.autocrlf=input): git diff --check rc=0, 0 lines
control (trailing space injected): git diff --check rc=2 -> FIRED
scratch trees removed: True
CERT PASS
```

**Right-margin discipline:** zero Overfull \hbox in the whole document, maximum width 0.000pt, so
the insertion adds no breach above 2pt. The certificate's own trailing-space control fired, so the
check has teeth.

## Decisions Taken

**D1. The original target was abandoned mid-task and the package re-scoped.** I selected the
coupled \(\Phi\)–\(A_\mu\) Hessian as a missing step from appH L5104–5105, derived it by hand twice,
and only then ran the mandated duplication scan, which found appH L5327–5361 already containing it.
Rejected alternative: ship the derivation anyway as a "re-derivation with a wider hypothesis
class". Rejected because CLAUDE.md forbids routine restatements and the derivation-first directive
deprioritizes sharpening an object the integrated text already carries. Accepted instead: report the
duplication as a defect (C8), ship the *widening* of the hypothesis class (C1/C6) as the new content,
and correct the false sentence.

**D2. No new `\label`.** The natural cross-reference target is a `\paragraph`, and no `\paragraph`
in `appH-microscopic-proofs.tex` carries a label. Adding one would introduce a new convention for a
cosmetic gain. Rejected alternative: add `\label{par:...}`. The pointer is prose ("the paragraph on
the compact gauge-fixed Hermitian block"), matching the manuscript's dominant convention
("the paragraph on explicit Weyl data", "the paragraph on Weyl pairs").

**D3. `replace_once`, not `splice_before`, and a payload normaliser of my own.**
`pk.to_crlf_payload` appends a blank line, which is correct for `splice_before` (it preserves the
blank-line join) but would open a paragraph break in the middle of a paragraph for an in-line
replacement. `make_payload248r1.py` therefore defines `to_crlf_inline` (single trailing CRLF) and
sets `GuardConfig(start=None, closer=<single CRLF>)`. This is a deviation from the kit's documented
usage and is flagged here so the gatekeeper does not read it as an oversight.

**D4. EDIT B is placed after "Thus the derivative mixing is between \(Y\) and \(A_\mu\), not \(H\)
and \(A_\mu\)."** Placing it before that sentence would break the inference from the displayed
formula. Rejected: insertion immediately after `\]`.

**D5. The package is submitted although it closes no missing step.** Under the 2026-11-20 directive
a package whose only output is a bounded no-go is deprioritized, but this package's headline is a
*relocation* of a critical-path obstruction plus a correction of a materially false sentence
(C8), which CLAUDE.md lists as an allowed package type ("corrects a materially false claim",
"resolves a consequential dependency or inconsistency"). Milestone assessment is nonetheless
**routine**.

**D6. Avenue 1 (the Weyl-rescaling computation) is recommended as the next package, not attempted
here.** It is a distinct derivation with its own inputs (`eq:repairII-trace`, `ass:emergent-op`),
its own failure modes, and a plausible bounded-no-go outcome; attempting it inside this package
would have exceeded the context/evidence boundary.

## Milestone assessment

**Routine.** No `MILESTONE.md` trigger applies. No missing step is closed, no status or priority or
completion label changes, no definition or assumption is altered, and no scope statement is widened.
The package corrects one false sentence and records the hypothesis class of an already-integrated
identity.

## Status-label recommendation

**None.** The critical-path list re-derived from `sec:ch17-order` and the problem-ledger appendix is
D1, C, F, N, B, G, with A and E unplaced. Problem F is `Status: OPEN. Priority: CRITICAL PATH.
Completion: PROGRAMME CONDITIONAL.` (appH L5074–5077) and stays so. Problems D, N, C, B, G, A, E are
unaffected. No label change is warranted by this package.

## Author decision needed

**None.** Nothing in this package changes the NAMCG core, makes a critical-path dependency optional,
or touches emergence. Spacetime stays emergent throughout: \(g^{(0)}\) remains the auxiliary scaffold
of `ass:aux-metric` and \(g\) the composite metric.

## Remaining open step

For Problem F's original target, unchanged and untouched by this package: specify the gauge-fixed
fluctuation, Goldstone, diffeomorphism-ghost and local-Lorentz-ghost operators and weights; the
per-sector proper-time limits; massive threshold functions if masses are resummed; the continuation;
and the finite-counterterm scheme; then evaluate the weighted \(a_1\) and curvature-linear \(a_2\)
contributions in that scheme (appH L5083–5090).

Concretely, after this package the named gaps are:

1. The \(\mathrm{SO}(3,1)\)-compatible sector sum. EDIT B relocates the obstruction to the
   flat-direction count; the count itself still requires a boost-invariant potential, and `eq:V` is
   not boost invariant (L5196–5284).
2. The \(K\) and \(A_\mu\) sector operators and \(E_s\), gated on Problem D's \(G_{\mathrm{int}}\)
   and potential choices (L5286–5325).
3. The diffeomorphism and local-Lorentz ghost operators and weights, the per-sector limits, the
   thresholds and the continuation convention (L5286–5325).
4. The \(g^{(0)}\mapsto g\) replacement itself: `ass:emergent-op` is assumed, not derived
   (L5440–5497). This is avenue 1 above and the item-247 gatekeeper's upstream gating step for B.

Problems D and N are unchanged.

## Special instructions for the gatekeeper

**Scope limits — what must not be asserted.**

- Do not let the integrated text be read as claiming that the \(\mathrm{SO}(3,1)\)-compatible
  coupled Hessian is now given. EDIT A says the opposite: "it is not evaluated here for the
  \(\mathrm{SO}(3,1)\)-compatible construction."
- Do not let EDIT B's "none of the three refers to the branch being compact" be read as
  "the compact-branch result applies to the \(\mathrm{SO}(3,1)\) construction". The identity is
  branch-independent; the *flat-direction count* is not, and EDIT B says so in its last sentence.
- Do not let C4 ("no tadpole") be read as a statement about the full nonlinear field equations on a
  curved background with a nonzero gauge field. It is a pointwise statement at \(A_\mu=0\) on the
  flat scaffold with the scaffold held fixed, for arbitrary first derivatives of the fluctuation.
- C9 is conditional. It relies on the already-recorded boost non-invariance of `eq:V`; it derives
  nothing new about potentials.

**What to re-check.**

1. Re-run `verify_248.py` and confirm `checks run: 119   failures: 0   positive controls: 11` and
   `RESULT: ALL PASS`, and that all eleven `CTRL-*` print `OK`. Then re-run it with the off-default
   parameters listed above (they are already in `main()`; if you want different ones, edit `main()`
   and confirm the controls still fire).
2. **Re-derive the mixing term independently.** The load-bearing step is
   \(\partial_\nu d-(\partial_\nu d)^\dagger=2i\,\partial_\nu Y\) together with the antisymmetry of
   \(\sigma^{\mu\nu}\) in \(\mu\nu\). If that step is wrong, C2 and C3 fail and EDIT B's third
   sentence must be withdrawn.
3. Check the sign of the \(A^2\) term. I get \(+v^2A_\mu A_\nu\) from
   \((-ivA_\mu)(-ivA_\nu)\); CTRL-3 and CTRL-7 test this.
4. Check the gauge-law identity \(A'_\mu(s)-A_\mu-sE_\mu=s^2([\theta,A_\mu]-iG_\mu)U(s)^{-1}\theta\)
   by hand at \(s=1\). My first draft used an invalid Lagrange-interpolation extraction of the
   linear coefficient; the replacement is exact, but it is the newest algebra in the package.
5. Re-run `make_payload248r1.py` from the repository root and confirm the PRE pin still matches.
   **The tree is dirty and `chapters/appH-microscopic-proofs.tex` was modified during this task by
   someone else; if the PRE sha1 has moved, the anchors must be re-verified before any integration.**
6. Re-run the compile certificate. The recorded `CERT PASS` has zero overfull boxes; if a later
   integration changes the preamble's `\emergencystretch`, re-check.
7. Confirm that no `\paragraph` label convention is being introduced (D2) and that `eq:Smicro` and
   `eq:V` are the only references in the payloads.

**Known limitations of the verification.** The script checks the *density* pointwise; it does not
integrate over \(x\), does not vary the metric, and does not treat \(g^{(0)}\) as dynamical. It
checks the quadratic truncation only — the degree guard confirms the density is a polynomial of
degree \(\le4\) in \(t\) but says nothing about the convergence or relevance of the higher terms.
It does not verify the heat-kernel coefficients, the sector weights or \(G_{\mathrm{eff}}\).