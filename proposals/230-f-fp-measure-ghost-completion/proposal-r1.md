# Proposal 230-f-fp-measure-ghost-completion, round 1

## Result

**The FP measure/ghost sector is computed and settled within the item-228 H2-relaxed
class, and it carries ZERO \((\partial\sigma)^2\) content.** The full one-loop
\((\partial\sigma)^2\) \(\LUV^2\) content of the gauge-fixed effective action is
therefore exactly the matter-channel value of item-229: **0** in the
Hermitian/compact-\(\mathrm U(n)\) reading, **\(\tfrac12\)** of the slice value in
the complexified reading. The item-229 R5/R6 caveat "settled NEITHER way at the full
level - the measure/ghost sector is now the only possible source of any nonzero
\((\partial\sigma)^2\) content" is now resolved: **the measure/ghost sector is not
that source.**

Five specific things are established (all machine-checked, `verify230_r1.py`,
117 pass / 0 fail / 29 positive controls):

1. **The gauge action is the fundamental (left) one and the pure-trace background is
   not preserved.** From `eq:Phi-transform` (\(\Phi\mapsto\Omega\Phi\Lambda\), ch03
   L279-284) and `eq:Dmu-Phi` (ch03 L214-217), the internal action on \(\Phi\) is by
   LEFT multiplication, so \(\bar\Phi=r\mathbb I\mapsto rU\neq r\mathbb I\). Hence
   \(P(U)=r(U-\mathbb 1)+UP\) and \(\delta P=\mathrm ir\,\alpha+\mathrm i\alpha P\)
   (item-229 R2 recovered, now with the exact nonlinear identity). \(\sigma\) is
   gauge-inert at LINEAR order only (R-k stands); at higher order the Hermitian part
   of \(\delta\Phi\) is \(\mathrm i[\alpha,P]/2\). **Exact gauge invariance of
   \(\sigma\) is NOT claimed** (check A3b records the leakage).

2. **The Faddeev-Popov operator of the manuscript's own gauge condition, away from
   the vacuum, is**
   \[
     \mathcal M[\alpha]\;=\;\mathrm ir\,\alpha+\tfrac{\mathrm i}{2}
       (\alpha P+P^\dagger\alpha)\;=\;\mathrm ir\Bigl(\mathbb 1+\tfrac{\mathcal
       L_P}{r}\Bigr),\qquad \mathcal L_P(X)=\tfrac12(XP+P^\dagger X),
   \]
   derived from the NONLINEAR gauge map by central finite difference, exact to all
   orders in \(P\) (B1a). It is (i) **algebraic / site-local** - a multiplication
   operator, exactly block diagonal by site, invariant under \(10^6\)-magnitude
   perturbations at neighbouring sites (B4a/B4b, C3a/C3b, E3a); (ii) **blind to
   \(A_\mu\)** - the condition \(G=K\) involves only \(\Phi\) (B5a, CTRL-B6b);
   (iii) anti-Hermitian-valued for Hermitian \(\alpha\), the same space as \(G\)
   (B2a). This upgrades item-229 FP5a (background-only \(\mathrm ir\,\mathbb 1\)) to
   the field level; CTRL-B1b fires on the background-only form.

3. **Spectrum, determinant, invertibility.** \(\operatorname{spec}\mathcal M=
   \mathrm i\,[\,r+(h_a+h_b)/2\,]\) with \(h=\operatorname{spec}H\) and eigenvectors
   \(v_av_b^\dagger\) (C1a/C1b); \(\det\mathcal M=\mathrm i^{n^2}
   \prod_{ab}[\,r+(h_a+h_b)/2\,]\) (C2a); \(\ln|\det\mathcal M|=\sum_{ab}\ln|r+
   (h_a+h_b)/2|\) (C2b); invertible iff \(r+(h_a+h_b)/2\neq0\) for all \(a,b\)
   (C5a control fires on a constructed singular \(H\)). At \(P=0\),
   \(|\det\mathcal M|=r^{n^2}\), reproducing FP5b. Leading beyond-vacuum term:
   \(\operatorname{tr}\mathcal L_P=n\,\mathrm{Re}\operatorname{Tr}P\) (C7a).

4. **The gauge condition \(K=0\) fixes the gauge COMPLETELY.** On the slice,
   \(K(P(U_\alpha))=\mathcal M[\alpha]+O(\alpha^2)\), which vanishes only at
   \(\alpha=0\) when \(\mathcal M\) is invertible; the slice is a local
   cross-section and there is **no residual \(a\)-gradient freedom** (E1a/E1b/E1c).
   **Hypothesis (1) of the item-229 bounded no-go ("the unfixed \(a\)-gradient orbit
   gauge sector") is DISCHARGED**: the \(a\)-gradient orbit is acted on by the same
   gauge group, is not left unfixed, and contributes nothing to the \((\partial\sigma)^2\)
   content.

5. **Weights and normalisation agree with the manuscript.** The compact-\(\mathrm
   U(n)\) FP ghost system is one complex Grassmann field per generator
   (\(n^2=16\) at \(n=4\)), contributing \(-\operatorname{Tr}\ln\mathcal M\) to
   \(W_E^{(1)}\); in the `eq:ch8-sector-sum` convention \(W_E^{(1)}=\tfrac12\sum_s
   w_s\operatorname{Tr}_{V_s}\ln\mathcal O_s\) (ch08 L34-43) this is \(w=-2\),
   matching appH L4836-4838 verbatim (E2a/E2b). At the vacuum the contribution is
   \(-n^2(\ln r+\mathrm i\pi/2)\), a constant at fixed \(r\): the "field-independent
   Jacobian at the vacuum" of appH L4628-4629, upgraded to all orders in \(P\). With
   the manuscript's normalised condition \(Y/v=0\) (appH L4831) one has
   \(\mathcal M_{\rm mine}=\mathrm iv\,\mathcal M_{\rm appH}\), and
   \(\mathcal M_{\rm mine}/(\mathrm iv)\) at the vacuum is the identity on the Lie
   algebra - exactly the recorded \(\mathbb I_{16}\) (appH L4835-4836, L4891-4893);
   check E5a, with CTRL-E5b firing on the unnormalised operator. The factor
   \(\mathrm iv\) is field-independent (E5c), so it cannot carry any
   \((\partial\sigma)^2\).

**Two further determinations complete the assembly.** The connection sector is
**exactly Gaussian**: \(W_\mu=\partial_\mu\Phi-\mathrm ia_\mu\Phi\) is LINEAR in
\(a_\mu\), so \(\operatorname{Tr}(W^\dagger W)\) is exactly quadratic in \(a\) (D1a;
the degree-4 fit has vanishing \(c_4,c_3\)), its \(a\)-\(a\) block at \(P=0\) is
\(r^2\operatorname{Tr}(a^\dagger a)\) (D2a) and is algebraic in \(r\) with no
derivative of \(a\) and no principal symbol (D3a/D3b) - so the "integrated exactly
(Gaussian, since it is auxiliary)" clause of the item-228 class is exact, not an
approximation. And the field-redefinition measure is empty: \(\Phi=(v+\sigma)\mathbb
I+P\) is a LINEAR change of variables with a constant, full-rank Jacobian
(E4a/E4b).

**Decisive source-reading finding (changes how the result must be read).** appH
L3691-3732 already establishes the STRUCTURAL core of this result, generally: for a
zeroth-order gauge fixing "a zeroth-order fixing yields a ghost operator that is a
field endomorphism rather than a differential operator" (L3696-3700), and "Because
\(M\) is an endomorphism field, the ghost integral is pointwise and exact, with no
momentum integration and no regulator: it contributes the derivative-free local
functional \(\int d^4x\,\ln\det M(\Phi(x))\) ... (entering the effective action with
sign \(-1\)) ... and it contributes no kinetic operator" (L3716-3721); and "in a
zeroth-order gauge the internal, Lorentz, and locked-diagonal Faddeev-Popov
determinants are pointwise factors, so they do not enter the weighted sector sum of
Theorem~\ref{thm:Geff} as kinetic operators" (L3722-3725). **The conclusion "the
internal FP ghost sector contributes no kinetic \((\partial\sigma)^2\) operator" is
therefore ESTABLISHED MANUSCRIPT CONTENT, not new here.** What is new is the
explicit operator, its spectrum/determinant/invertibility and its \(A_\mu\)-blindness
for the compact-\(\mathrm U(4)\) branch's own condition away from the vacuum, the
discharge of hypothesis (1), and the closure of the item-229 R6 gap at the full
level. The payload adjudication below is driven by this finding.

Problem F remains **Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME
CONDITIONAL.** No status, priority or completion-classification change is proposed.
Every positive claim here is PROGRAMME-CONDITIONAL on Problem A (ch17 L671-676: "A
derivation of B or F that still invokes Assumption~\ref{ass:dictionary} is DERIVED
only after Problem~A is.").

## Target and status

**Edge** `F.fp-measure-ghost-completion` (gap F, chain 5, rank 22, chain-5 head;
minted post-229 by the pathfinder per review-r2 successor guidance), avenue R8-1:
complete the FP measure/ghost sector within the item-228 H2-relaxed class.

**Problem F, verbatim from the problem-ledger appendix** (appH
L4555-4559, pin `969868f3808857c3351b1ffa0e6d761311bc0b44` / 1,353,883 B):

> Status: OPEN. Priority: CRITICAL PATH. Completion:
> PROGRAMME CONDITIONAL. Reduced-scope result: treating
> \(G_{\mathrm{eff}}\) as an input leaves F OPEN and does not satisfy
> the matrix-derived criterion.

**Missing step, verbatim** (appH L4565-4572):

> Specify the gauge-fixed fluctuation, Goldstone, diffeomorphism-ghost,
> and local-Lorentz-ghost operators and weights; per-sector proper-time
> limits; massive threshold functions if masses are resummed; the
> continuation; and the finite-counterterm scheme. Then evaluate the
> weighted \(a_1\) and curvature-linear \(a_2\) contributions in that
> scheme. Until this is completed, Problem~F remains open, and the
> asserted \(N_{\mathrm{eff}}=+2\) count does not close it.

**What this package executes of the Missing step:** the internal gauge-fixing
condition and its Faddeev-Popov operator and weight, away from the vacuum, for the
compact-\(\mathrm U(4)\) branch. **What it does not:** the diffeomorphism-ghost and
local-Lorentz-ghost operators and weights (those come from the spacetime/frame
structure and are outside this class; appH L3733-3735 records the diffeomorphism
ghost as "a supplied input of the infrared sector and not a consequence of
\eqref{eq:Smicro}"), the per-sector proper-time limits, the massive threshold
functions, the continuation, or the finite-counterterm scheme.

**Original target of the avenue** (item-228 proposal-r2 L280-283, re-read live):
"prove (or disprove) that `δW = −LUV²(∂σ)²/(π²(v+σ)²)` survives a gauge-covariant
elimination (e.g. a background-covariant effective action, or Faddeev--Popov with
the completely-broken slice made explicit)." Item-229 adjudicated this DISPROVEN
within the matter channel and NEITHER way at the full level. **This package
adjudicates it DISPROVEN at the full level in the Hermitian reading** (and
\(\tfrac12\) in the complexified reading), within the class.

**Dependencies.** Problem F's completion is gated on Problem A (`ass:dictionary`
removal; ch17 L671-676). Nothing here discharges A. The compact-\(\mathrm U(4)\)
branch itself is a separate model: appH L4611-4616 states that \(\mathrm U(4)\) "has
no real \(\mathfrak{so}(3,1)\) subalgebra, so choosing \(G_{\mathrm{int}}=\mathrm
U(4)\) is not compatible with the construction" and "defines a different
compact-symmetry model", and appH L4636 records the discrepancy with the
\(\mathrm{SO}(3,1)\) assumption as "recorded, not resolved".

**Classification: PROGRAMME-CONDITIONAL** (not DERIVED).

## Source reading

**Digest + targeted reads.** `scratch/digest.md` is compact and used for navigation
only; per the standing memory note, `make_digest --check` is vacuous on this
permanently-dirty tree, so every anchor was re-hashed live this round.

Read in full or in the cited ranges this round:

- `chapters/appH-microscopic-proofs.tex` pin
  `969868f3808857c3351b1ffa0e6d761311bc0b44` / 1,353,883 B (matches dispatch):
  L3688-3745 (the pointwise Faddeev-Popov paragraph and its closing scope sentence),
  L4550-4644 (Problem F ledger label, Missing step, quadratic Hessian,
  gauge-group-dependence paragraph), L4800-4879 (compact-\(\mathrm U(4)\) conditional
  Hermitian block and the single-block bookkeeping), L4882-4911 (finite-cell check of
  the ultralocal determinants), L4925-4980 (the recorded mechanism and the
  composite-metric paragraph), L5076-5098 ("What the two preceding results imply for
  Problem~F": the `ass:emergent-op` discharge clause at L5092-5095).
- `chapters/ch03-matrix-action.tex` pin
  `97f4fd9c3ea626606767870ccb8d7a672147d0ac` / 38,011 B: L205-250
  (`eq:Dmu-Phi`, `eq:Smicro`, `eq:V`), L276-290 (`eq:Phi-transform`).
- `chapters/ch05-lorentz-decomposition.tex` pin
  `eec2510729985aae7fc48614a434c466c6b485a9` / 16,243 B: L250-262.
- `chapters/ch08-heat-kernel.tex` pin
  `0bfbb4c6cd8b14865e1a71ff91ec45b8787274cc` / 17,305 B: L20-59
  (`eq:ch8-sector-sum`, the weight convention).
- `chapters/ch17-agenda.tex` pin
  `76e2d8bfbb938631eae3295fa3caef30097e6e34` / 39,763 B: L665-680 (A-gating).
- Item-229 folder: `proposal-r2.md`
  `91db75db1d57a9f693676c9db813e5c3e50feec9` / 45,657 B (L177-441: R0-R8 and the
  claim table), `review-r2.md`
  `e0bbaddceb7c3bc96c1d144a6cbde753ff4387cf` / 34,108 B (L75-85: the adjudication,
  the ranked relaxations and the successor guidance), `review-r1.md`
  `c67cb7890c1d7ec4bf95dbd77cd3a2e298d81488` / 19,595 B.
- Item-228 folder: `proposal-r2.md`
  `0ed33cf8a8dda71809e2183bdfb64f92eb2901f1` / 35,390 B (L228-302: the claim table
  C-p..C-u, the exact hypothesis class, the ranked avenues), L310-343 (NO PAYLOAD
  and the anchor spec); `review-r2.md`
  `082691f577a78dd1eaa580377100451246f12de6` / 20,213 B.
- `reports/graph/frontier.yaml` (pin `e1f57f40b3472c50385f747a13ee082125328913` /
  3,121,527 B): grep `F.fp-measure-ghost-completion` only (lines 5, 10, 19, 46).
- `reports/ledger.md` (pin
  `58c7e1813d45bc20ca6c974e56ec8b9b26d87db0` / 1,116,770 B): the `## 229` block
  header at L7143; tail block not read in full this round.
- `MILESTONE.md`: trigger list L6-25.

Grep evidence used for the payload decision (counts, not reads): `dynamical
auxiliary` occurs **0** times in appH; `Schur complement` occurs **once** (appH
L5468, an unrelated cone-geometry context); `Faddeev` occurs on 10 lines of appH
(L3691, 3696, 3724, 4271, 4295, 4313, 4325, 4835, 4891, 5787 - an earlier draft
omitted L4325); the anchor sentence
`Problems~B, C, D and~F remain open.` occurs on **2** lines (L5098, L5263),
unchanged.

**Not read this round:** the full `chapters/` manifest (no full scan claimed), the
SME scout report (triage only, and no scout route was needed: the computation is
self-contained), `reports/ledger.md` `## 227`/`## 228` blocks, and the item-220..227
folders. No file was unreadable.

## Research and reasoning

### R0. The class, and what is cited rather than re-proved

The exact hypothesis class is the item-228 H2-relaxed class, quoted from
item-228 proposal-r2 L244-252 (pin `0ed33cf8.../35,390 B`):

> The Presentation-B action `eq:Smicro` (ch03 L220-228) with the potential `eq:V`
> (ch03 L240-245), on a **flat scaffold** `g⁽⁰⁾` satisfying `ass:aux-metric`, expanded
> about a smooth pure-trace background `Phibar = (v+σ)I` with `Abar = 0`, to
> **quadratic order in the fluctuations** `(P, a)`, with the internal connection
> `a_μ` **integrated exactly** (Gaussian, since it is auxiliary), at **one loop**,
> with a **proper-time regulator** of the form used at appH L4940-4945, and with the
> **recorded endomorphism-linear `LUV²` coefficient** (appH L4947-4951) taken as the
> heat-kernel mechanism. **The gauge-fixing and ghost completion is NOT performed**;
> the result is stated in the pure-trace gauge slice, where the gauge symmetry is
> completely broken (C-u).

This package performs the clause the class explicitly left unperformed. The final
sentence of the class quotation ("the gauge symmetry is completely broken") is now
*proved* rather than asserted (R4 below); the other clauses are retained unchanged.

**Cited, not re-proved** (labels from the item-228/229 records): the degree-2 Schur
structure \(S_2=r^2\operatorname{Tr}(a^\dagger a)+B_1+B_2+\operatorname{Tr}(dP^\dagger
dP)\) with \(B_1=-\mathrm ir\operatorname{Tr}(dP^\dagger a-a^\dagger dP)\) and
\(B_2=2\,ds\,\operatorname{Im}\operatorname{Tr}(aP)\) (P-a/c/d, R0 of item-229
proposal-r2); P-e (the cross channel is a total derivative with traceless
\(E_{\rm cross}\)); P-f (the symmetric-operator no-\(b^2\) argument); P-i (gauge-law
uniqueness); F-invar (\(F=\operatorname{Tr}(W^\dagger W)\) is exactly gauge-invariant
but the invariance does NOT descend to the degree-2 projected Schur residual - the
refuted r1 mechanism, never revived here); E3; E1/E4; P-l; C-p (the quadratic
\(a\)-mixing block is exactly \(\{B_1,B_2\}\)); C-q (\(B_2\) has zero
\(\bar\Phi\)-vertices; \(B_2^2/\mathcal O_a\) is an endomorphism
\((\partial\sigma)^2\mathfrak a/r^2\)); C-r/C-s/C-t; C-u; and the item-229 matter-
channel determination FP3/FP4 (0 Hermitian, \(\tfrac12\) complexified) and FP5a-d.
None of these is re-derived.

### R0b. Notation map and one corroboration

The item-228 class quotation writes the internal connection as `a_\mu`; the manuscript
writes the same object as `A_\mu` (ch03 L214-217 `D_\mu\Phi=\partial_\mu\Phi-\mathrm iA_\mu\Phi`;
appH L4813, L4826-4831; item-229 proposal-r2 L22 uses `A_\mu`). This package follows the
item-228 spelling `a_\mu` inside the quoted class and uses `A_\mu` when quoting the
manuscript. They denote one object; no new field is introduced.

One manuscript passage corroborates the connection-sector finding of R6 independently of
this package: appH L4839-4843 records that "In the same gauge \(A_\mu\) has only an
algebraic quadratic term: the action supplies no differential operator for it", and that
the \(A_\mu\) and ghost determinants "are therefore not Laplace-type heat-kernel sectors;
their regulated local contributions are not evaluated here". R6 upgrades the first clause
from an assertion to an exact-degree statement (degree-4 fit coefficients
\(c_4=-9.6\times10^{-14}\), \(c_3=-1.2\times10^{-12}\) against tolerances \(10^{-8}\),
\(10^{-6}\); D1a), and R8 supplies the second: the regulated local contributions carry no
\((\partial\sigma)^2\). The appH passage is cited, not re-proved.

### R1. The gauge action is the fundamental one; \(\bar\Phi=r\mathbb I\) is not preserved

ch03 `eq:Phi-transform` (L279-284) is \(\Phi^I{}_A\mapsto\Omega^I{}_J\Phi^J{}_B
\Lambda^B{}_A\): the internal action is by LEFT multiplication. appH L3692-3694
states the same ("an internal transformation \(\Omega(x)\) acts by left
multiplication"). With \(U=e^{\mathrm i\alpha}\), \(\alpha\) Hermitian, and
\(\Phi=(v+\sigma)\mathbb I+P=r\mathbb I+P\):

\[
  U\Phi=rU+UP=r\mathbb I+r(U-\mathbb 1)+UP
  \quad\Longrightarrow\quad
  P(U)=r(U-\mathbb 1)+UP,\qquad
  \delta P=\mathrm ir\,\alpha+\mathrm i\alpha P .
\]

The pure-trace background is therefore NOT preserved (\(r\mathbb I\mapsto rU\));
this is the exact nonlinear identity behind item-229 R2's \(\delta P=\mathrm
ir\alpha\), now recovered together with its \(O(P)\) correction. Checks A2a (finite
difference, \(n=2,3\)), A2a2 (the exact identity to \(10^{-12}\)); CTRL-A2b fires on
the alternative "background preserved, \(\delta P=\mathrm i\alpha P\) only".

The connection law is \(a\mapsto UaU^{-1}-\mathrm i(\partial U)U^{-1}\); at first
order \(\delta a=\partial\alpha+\mathrm i[\alpha,a]\) (A1b, on a lattice so that
\(\partial\alpha\) is an actual finite difference; CTRL-A1b fires on the opposite
commutator sign and on the inhomogeneous term alone). This re-confirms P-i against
ch03 rather than assuming it.

**\(\sigma\)-inertness is a LINEAR-order statement only.** \(\delta\Phi|_{P=0}=\mathrm
ir\alpha\) is anti-Hermitian for Hermitian \(\alpha\), so \(\sigma\) is inert at
linear order (R-k stands; A3a). At higher order the Hermitian part of
\(\mathrm i\alpha\Phi\) is \(\mathrm i[\alpha,\Phi]/2\), degree 1 in \(P\), so
\(\sigma\) is NOT exactly gauge-invariant (A3b, deviation \(O(1)\) at the test
points). No exact-invariance claim is made anywhere in this package.

### R2. The Faddeev-Popov operator away from the vacuum (the computation)

The gauge condition is the manuscript's own: appH L4831 "Choose the linearized
unitary gauge \(Y/v=0\)". In the class notation \(\Phi=v\mathbb I+H+\mathrm iY\)
(appH L4815) gives \(P=H+\mathrm iY\) and \(K=(P-P^\dagger)/2=\mathrm iY\), so
\(K=0\iff Y=0\): the same condition, written for the \(\sigma\)-deformed background
\(r\mathbb I\) instead of \(v\mathbb I\).

Evaluating \(\mathcal M=\delta K/\delta\alpha\) from the nonlinear map
\(P\mapsto P(U_t)\) by a central difference in \(t\) (no linearisation used) gives,
exactly and to all orders in \(P\),

\[
  \boxed{\;\mathcal M[\alpha]=\mathrm ir\,\alpha+\tfrac{\mathrm i}{2}
    (\alpha P+P^\dagger\alpha)=\mathrm ir\Bigl(\mathbb 1+\tfrac{\mathcal L_P}{r}\Bigr),
    \qquad \mathcal L_P(X)=\tfrac12(XP+P^\dagger X).\;}
\]

Derivation (hand, then checked): \(\delta P=\mathrm ir\alpha+\mathrm i\alpha P\),
\((\delta P)^\dagger=-\mathrm ir\alpha-\mathrm i P^\dagger\alpha\), and
\(\delta K=\tfrac12(\delta P-(\delta P)^\dagger)=\mathrm ir\alpha+\tfrac{\mathrm
i}{2}(\alpha P+P^\dagger\alpha)\). Checks: B1a (finite difference vs formula,
\(n=2,3,4\), max deviation \(5.8\times10^{-8}\) at
\(n=4\)); B2a (\(\mathcal M\) anti-Hermitian for
Hermitian \(\alpha\), max \(1.8\times10^{-15}\)); B2b (\(P=0\) limit \(=\mathrm
ir\,\mathbb 1\) on the Lie algebra, FP5a); B3a (the factorisation, tolerance \(10^{-10}\));
CTRL-B1b fires on the background-only form.

Three structural properties, each with a control:

- **Algebraic / site-local.** \(\mathcal M\) is a multiplication operator: on an
  11-site lattice it is exactly block diagonal by site (inter-site elements
  \(0.00\times10^{0}\), E3a), its value at a site is unchanged under a
  \(10^6\)-magnitude perturbation at a neighbouring site (B4b, C3b), and its
  symbol carries no \(p\): \(\mathcal M\) is a multiplication operator by
  construction (C3a pointwise identity, E3a exact block diagonality; no
  momentum-symbol scan is performed - see "Parameter coverage"). CTRL-B4c and
  CTRL-C3c fire on a derivative-bearing gauge condition
  \(G_c=K+\lambda\,\partial P\), whose FP operator
  \(\mathcal M_c[\alpha]=\mathcal M[\alpha]+\lambda\,\partial\mathcal M[\alpha]\) is
  demonstrably non-local (deviation \(3\times10^1\) to \(9\times10^1\)).
- **Blind to \(A_\mu\).** \(G=K\) involves only \(\Phi\) (appH L4831), and the
  formula for \(\mathcal M\) contains no \(a_\mu\) (B5a re-evaluates B1a's call:
  \(a\) never enters the operator's code path, which is the structural fact;
  CTRL-B6b's non-vacuous content is its \(da\neq0\) conjunct), while the \(a\)-orbit direction
  \(\delta a=\partial\alpha+\mathrm i[\alpha,a]\) genuinely carries the derivative
  (B6a). The \(a\)-gradient orbit is therefore removed by the gauge-volume division
  (the ghosts), not by a condition on \(a\).
- **Weight/normalisation consistent with the manuscript** (R5 below).

### R3. Spectrum, determinant, invertibility

For \(P=H\) Hermitian with \(Hv_a=h_av_a\), the matrices \(X=v_av_b^\dagger\) satisfy
\(HX=h_aX\) and \(XH=h_bX\), so \(\mathcal M[X]=\mathrm i[r+(h_a+h_b)/2]X\). Hence

\[
  \operatorname{spec}\mathcal M=\bigl\{\,\mathrm i\,[\,r+(h_a+h_b)/2\,]\ :\
  a,b=1,\dots,n\,\bigr\},\qquad
  \det\mathcal M=\mathrm i^{\,n^2}\!\!\prod_{a,b}\!\bigl[r+(h_a+h_b)/2\bigr],
\]
\[
  \ln|\det\mathcal M|=\sum_{a,b}\ln\bigl|\,r+(h_a+h_b)/2\,\bigr| .
\]

Checks: C1a (spectrum as a multiset, deviation \(0.0\times10^{0}\) at the
9-decimal rounding), C1b (the explicit eigenvector
identity, \(2\times10^{-15}\)), C2a/C2b (determinant and log-determinant),
C5a (a constructed singular \(H\) with \(h_0=-2r\) gives \(\det=0\) - the control
fires), C5b (generic invertibility), C6a (\(P=0\): \(|\det\mathcal M|=r^{n^2}\),
FP5b), C7a (\(\operatorname{tr}\mathcal L_P=n\,\mathrm{Re}\operatorname{Tr}P\)).

**Invertibility criterion:** \(\mathcal M\) is invertible iff \(r+(h_a+h_b)/2\neq0\)
for every pair \(a,b\). This is a genuine, checkable admissibility condition on the
field space, analogous to the one appH L3712-3715 records for the SO(3,1)
antisymmetric gauge ("vanishes whenever \(r_i+r_j=0\)").

**A correction to a hand derivation made during this build, recorded because it is
the kind of error a re-derivation would repeat.** The operator is NOT diagonal in
the elementary basis \(\{E_{kl}\}\) for a non-diagonal \(H\); the covariant statement
is the spectrum above (C1a). An earlier draft of the verification script asserted
diagonality and failed; the failure was real, not numerical. Likewise
\(\operatorname{tr}\mathcal L_P=n\,\mathrm{Re}\operatorname{Tr}P\), not
\(\mathrm{Re}\operatorname{Tr}P\) (C7a); the hand derivation had dropped a sum
index.

### R4. The gauge condition fixes the gauge completely (hypothesis (1) discharged)

On the slice \(K(P)=0\), the gauge-transformed condition is
\(K(P(U_\alpha))=\mathcal M[\alpha]+O(\alpha^2)\). When \(\mathcal M\) is invertible
(this holds on the open set of R3), this vanishes only at \(\alpha=0\): the slice is
a local cross-section and **there is no residual gauge freedom** - in particular no
residual \(a\)-gradient freedom. Checks: E1a (the slice point has \(K=0\)), E1b (the orbit leaves the slice at every tested \(\alpha\neq0\) - three scales at one random \(\alpha\) per \(n\); \(|K|\) up to \(3.5\) - illustrating the local cross-section claim, whose proof is the invertibility of \(\mathcal M\), C10), E1c (the
connection genuinely moves under the orbit, \(|\delta a|\) up to \(8.4\)).

This discharges the first of the two hypotheses the dispatch named as relaxable.
The item-229 R5 scope limit read "The \(a\)-gradient orbit direction
(\(\delta a=\partial\alpha\) at \(a=0\)) is NOT fixed by \(K=0\) alone". The correct
statement, now established, is: \(K=0\) does not *constrain* \(a_\mu\) directly, but
it does *fix the gauge group completely*, and the \(a\)-orbit is divided out by the
ghost determinant. The \(a\)-field keeps all \(4n^2\) components on the slice; the
orbit is removed, not the field.

### R5. Weights, and normalisation consistency with the manuscript

`eq:ch8-sector-sum` (ch08 L34-43) is
\(W_E^{(1)}=\tfrac12\sum_s w_s\operatorname{Tr}_{V_s}\ln\mathcal O_s\) with
\(w_s\) "relative to a real bosonic determinant". A real boson has \(w=1\) giving
\(\tfrac12\operatorname{Tr}\ln\mathcal O\); a real bosonic determinant appears in
\(W_E^{(1)}\) with a \(+\) sign, while the FP ghost integral \(\int
\mathcal Dc\,\mathcal D\bar c\,e^{-\bar c\mathcal M c}=\det\mathcal M\) enters
\(\ln Z\) with a \(+\) sign and hence \(W_E^{(1)}=-\operatorname{Tr}\ln\mathcal M\)
with a \(-\) sign. With the \(\tfrac12\) prefactor that is \(w=-2\) - exactly the
value appH L4836-4838 records for "a complex ghost pair". The compact-\(\mathrm
U(n)\) FP ghost system is one complex Grassmann field per generator
(\(n^2=16\) at \(n=4\), matching appH's \(\mathbb I_{16}\)). Checks E2a/E2b.

appH L4831 fixes the normalised condition \(Y/v=0\); since \(K=\mathrm iY=\mathrm
iv\,(Y/v)\), one has \(\mathcal M_{\rm mine}=\mathrm iv\,\mathcal M_{\rm appH}\), and
\(\mathcal M_{\rm mine}/(\mathrm iv)\) at the vacuum (\(P=0\), \(r=v\)) is the
identity on the Lie algebra - the recorded \(\mathbb I_{16}\) (appH L4835-4836; and
the finite-cell check at appH L4891-4893). Check E5a (\(n=4\), deviation
\(1.0\times10^{-8}\), against tolerance \(10^{-8}\) plus the default relative
tolerance); CTRL-E5b fires on the unnormalised operator. The factor \(\mathrm iv\)
is a field-independent constant, shifting \(\ln|\det\mathcal M|\) by \(n^2\ln v\)
(E5c), so it cannot carry any field-dependent content, in particular no
\((\partial\sigma)^2\). The conclusion is normalisation-independent.

### R6. The connection sector: exactly Gaussian, algebraic block

\(W_\mu=\partial_\mu\Phi-\mathrm ia_\mu\Phi\) is LINEAR in \(a_\mu\) (no higher
powers of \(a\)), so \(\operatorname{Tr}(W^\dagger W)\) is EXACTLY quadratic in
\(a_\mu\) at fixed \(\Phi\): the \(a\)-integral is exactly Gaussian and the Schur
complement is exact, not a truncation artifact. Check D1a (a degree-4 polynomial fit
in a scaling parameter \(\lambda\in[-2,3]\) has
\(c_4=-9.6\times10^{-14}\), \(c_3=-1.2\times10^{-12}\), against tolerances \(10^{-8}\) and
\(10^{-6}\); CTRL-D1b as submitted re-asserts the \(c_4<10^{-8}\) half of
D1a and injects no wrong object, so it adds no teeth beyond D1a - a cubic
vertex WOULD be caught by the fit (injecting a \(\lambda^3\) term moves the
fitted \(c_3\) to \(4.6\times10^{2}\) against the clean-data
\(-5.0\times10^{-13}\); gatekeeper demonstration,
`scratch/gk230/indep_check2.py`)).

At \(P=0\) the \(a\)-\(a\) coefficient is \(r^2\operatorname{Tr}(a^\dagger a)\)
(D2a; for Hermitian \(a\), \(\operatorname{Tr}(a^\dagger a)=\operatorname{Tr}(a^2)\));
CTRL-D2b rejects \(r^2\operatorname{Tr}(a)\operatorname{Tr}(a)\). **Recorded so the
extraction is not misread:** at \(P\neq0\) the \(a^2\) coefficient also collects the
DEGREE-3 vertices \(r\operatorname{Tr}(a^2P)\), \(r\operatorname{Tr}(P^\dagger a^2)\),
\(\operatorname{Tr}(P^\dagger a^2P)\), which the quadratic truncation of the class
drops (D2c: the measured coefficient exceeds \(r^2\operatorname{Tr}(a^2)\) by more
than an order of magnitude at the test point). The block is algebraic in \(r\) with
no derivative of \(a\) (D3a) and no principal symbol - the coefficient is invariant
under plane-wave phase rotation at four phases (D3b, spread \(2.3\times10^{-13}\)).

This strengthens the class clause "integrated exactly (Gaussian, since it is
auxiliary)" from an assertion to a derived property of the displayed action.

### R7. The measure

The change of variables \(\Phi=(v+\sigma)\mathbb I+P\) is LINEAR in
\((\sigma,P)\), so its Jacobian is a constant matrix of full rank \(2n^2\)
(E4a: identical at two widely separated points to \(7\times10^{-10}\); E4b: full
row rank \(2n^2\), surjective). No measure content: the Jacobian is constant, and
the \((\sigma,P)\) parametrisation carries only a field-independent one-dimensional
redundancy (\(\sigma\) vs \(\mathrm{Tr}P\)) that contributes no measure factor.

### R8. The full determinant's \((\partial\sigma)^2\) content: the verdict

Assembling, within the class and on the \(K=0\) slice:

| sector | \((\partial\sigma)^2\) content | status |
|---|---|---|
| matter, \(B_2^2\) endomorphism channel | 0 (Hermitian) / \(\tfrac12\) (complexified) | item-229 FP4, cited |
| matter, \(B_1\) / cross channels | 0 (total derivative, traceless \(E_{\rm cross}\); no \(b^2\)) | P-e/P-f, cited |
| ghost / FP determinant | **0** | this package (R2, R3, R5) |
| connection block determinant | **0** (algebraic, no principal symbol) | this package (R6) |
| field-redefinition measure | **0** (constant Jacobian) | this package (R7) |
| tree level \(n^2(\partial\sigma)^2\) from \(\operatorname{Tr}(W^\dagger W)\) | present, classical | not a one-loop effect |

**The full one-loop \((\partial\sigma)^2\) \(\LUV^2\) content is therefore 0 in the
Hermitian reading and \(\tfrac12\) of the slice value in the complexified
reading** - i.e. the item-229 matter-channel determination IS the full
determination. The avenue-1 success criterion is adjudicated **DISPROVEN at the full
level** in the Hermitian reading.

The ghost/a/measure zeros are established by a mechanism-INDEPENDENT argument: an
operator whose symbol carries no momentum has a log-determinant that is a
derivative-free local functional (appH L3716-3721 says exactly this in general). The
matter-channel zero additionally needs the recorded endomorphism-linear mechanism
only in the sense of converting an endomorphism trace into a coefficient - and since
the carrier endomorphism vanishes identically on the slice, the conversion yields 0
regardless of the mechanism's validity.

**Independent corroboration from the matter side.** appH L5089-5092 records, for the
one-loop \(\Phi\)--\(\Phi\) action on the scaffold, that it "contributes to the
\(\LUV^2\) and \(\ln\LUV\) coefficients \(A\) and \(B\) of `eq:Geff-structure`
only through the curvature of \(g^{(0)}\), not through that of the composite
metric". That is the same verdict as this package's, reached there for the matter
channel by a different route. Cited, not re-proved; it is NOT a proof of the
ghost-sector zero, which R2/R3/R5/R6/R7 supply.

**What is NOT claimed.** (i) Not claimed: that no \((\partial\sigma)^2\) term exists
anywhere. The composite-metric route (ass:emergent-op; appH L4974-4979 gives
\(-\mathcal N_0\LUV^2(\partial\sigma)^2/(32\pi^2v^2)\) from building the operator on
\(g=(1+\sigma/v)^2\eta\)) is OUTSIDE the class (hypotheses H1/H4: operator on the
flat scaffold) and is untouched. (ii) Not claimed: that the Missing step is closed -
the diffeomorphism and local-Lorentz ghost operators, the proper-time limits, the
thresholds, the continuation and the counterterm scheme all remain open. (iii) Not
claimed: any result for the \(\mathrm{SO}(3,1)\)-compatible construction; the
compact-\(\mathrm U(4)\) branch is "a different compact-symmetry model" (appH
L4611-4616) with the discrepancy "recorded, not resolved" (appH L4636). (iv) The
matter/ghost SPLIT is gauge-dependent; only the TOTAL is asserted, and the total is
computed in the one gauge the manuscript itself uses.

### R9. Position on hypothesis (2): the mechanism input

**Carried as a stated input; NOT relaxed.** Reasons: (a) the ghost/a/measure
conclusions are mechanism-independent (R8), so relaxing the mechanism would not
extend them; (b) relaxing it would require re-deriving the \(\LUV^2\) coefficient
from the full heat-kernel expansion, which changes the hypothesis class and is
outside the item-228 class; (c) for the matter channel the carrier endomorphism
vanishes on the slice, so the mechanism's validity does not affect the zero. The
conditionality is therefore inherited only in the trivial sense that the class states
it.

### R10. Ranked open avenues after this package (derivation-first)

1. **Discharging `ass:emergent-op` (the manuscript-named missing step).** This is the
   only avenue whose success criterion is a manuscript-named missing step, and the
   manuscript says so explicitly. appH L5084-5095: the structures Problem F needs
   "need an ingredient that ties derivative indices to tangent indices"; the operator
   `eq:O-eta` on the emergent background "is such an ingredient; it enters as
   Assumption~\ref{ass:emergent-op}, which is assumed, not derived"; and "the missing
   step of Problem~F includes discharging Assumption~\ref{ass:emergent-op}, or
   replacing it by another derived ingredient".

   **Two sub-steps must not be confused.** (a) *Computing the induced coefficient
   conditional on* `ass:emergent-op` is already done in the manuscript: appH
   L4974-4979 gives \(-\mathcal N_0\LUV^2(\partial\sigma)^2/(32\pi^2v^2)\) from
   building the operator on \(g=(1+\sigma/v)^2\eta\) instead of the flat scaffold,
   identifying it with the `eq:Z-sigma` induced term. It is NOT open and must not be
   re-proposed as if it were. (b) *Discharging* `ass:emergent-op` - deriving that the
   operator is built on the emergent metric rather than assuming it - IS open, is the
   manuscript's own named missing step, and is what this avenue targets. It is GATED
   on Problem A for DERIVED status, and appH L5077-5088 records that in that class
   neither the displayed action nor its quantum corrections supply a linearized
   diffeomorphism invariance, an induced Einstein-Hilbert term, or the Fierz-Pauli
   block, so the ingredient cannot be produced inside the present class. Ranked first
   because it is the only avenue with a named positive derivation-grade target; ranked
   with the explicit caveat that its plausible near-term outcome may be another bounded
   no-go inside the class of appH L5077-5088, in which case the hypothesis list of that
   paragraph is what to relax next (a no-go is a fork, not a stop).
2. **Full-level (unprojected) Schur/residual analysis** (item-229 avenue 2).
   Clarifying; would feed avenue 1; not decisive alone. Now partly redundant: the
   measure sector is settled, so the remaining question is only whether the
   projection to degree 2 lost a carrier.
3. **Integration vehicle** - only if avenue 1 or 2 yields a manuscript-anchored
   result. See the payload adjudication: this round ships none.
4. **Recorded at the bottom, not proposed while 1-2 are open** (same no-go in a
   further named class): a genuine kinetic term for \(a\) (changes the class; GATED
   on Problem A); H3 non-pure-trace backgrounds; H4 non-flat scaffold; H5 higher
   loops. AV-4/given-metric: excluded outright by author directive.

**Transfer to the upstream gating problem (A).** No finding here discharges A. What
transfers to any future F derivation that survives the A-gating: the reality
convention (FP1), the Goldstone-only coupling (FP2), the matter-channel determination
(FP3/FP4), and now the explicit FP operator/spectrum/invertibility criterion (R2/R3)
and the completeness of the \(K=0\) gauge fixing (R4) - all part of the gauge-fixed
specification the Missing step names and that any completed F computation must
consume.

## Claim classification

| # | Claim | Class | Where checked |
|---|---|---|---|
| C1 | The internal action on \(\Phi\) is by left multiplication (\(U\Phi\)), so \(\bar\Phi=r\mathbb I\) is not preserved and \(\delta P=\mathrm ir\alpha+\mathrm i\alpha P\) | **established identity** (ch03 `eq:Phi-transform`; appH L3692-3694) | A2a, A2a2; CTRL-A2b fires |
| C2 | \(\delta a=\partial\alpha+\mathrm i[\alpha,a]\) | **established** (cited P-i; re-confirmed against ch03 L212-217) | A1b; CTRL-A1b fires |
| C3 | \(\sigma\) is inert at linear order only; the Hermitian part of \(\mathrm i\alpha\Phi\) is \(\mathrm i[\alpha,\Phi]/2\) | **established** | A3a, A3b |
| C4 | \(K=0\iff Y=0\) is the manuscript's `linearized unitary gauge Y/v=0` applied to \(r\mathbb I\) | **established** (appH L4831; appH L4815) | definitional; E1a |
| C5 | \(\mathcal M[\alpha]=\mathrm ir\alpha+\tfrac{\mathrm i}{2}(\alpha P+P^\dagger\alpha)=\mathrm ir(1+\mathcal L_P/r)\) | **established derivation** (exact, all orders in \(P\)) | B1a; B3a; CTRL-B1b fires |
| C6 | \(\mathcal M\) is anti-Hermitian on Hermitian \(\alpha\); \(P=0\) limit \(\mathrm ir\,\mathbb 1\) | **established** | B2a, B2b |
| C7 | \(\mathcal M\) is algebraic, site-local, and blind to \(A_\mu\) | **established** | B4a/B4b, B5a, C3a/C3b, E3a; CTRL-B4c, CTRL-C3c fire |
| C8 | \(\operatorname{spec}\mathcal M=\{\mathrm i[r+(h_a+h_b)/2]\}\); \(\det\mathcal M=\mathrm i^{n^2}\prod[r+(h_a+h_b)/2]\) | **established derivation** | C1a, C1b, C2a, C2b |
| C9 | \(\mathcal M\) invertible iff \(r+(h_a+h_b)/2\neq0\) for all \(a,b\) | **established** (criterion) | C5a (fires), C5b |
| C10 | \(K=0\) fixes the gauge completely; no residual \(a\)-gradient freedom | **established** (on the invertible open set) | E1a/b/c |
| C11 | ghost weight \(w=-2\) matches appH L4836-4838; \(\mathcal M_{\rm mine}=\mathrm iv\,\mathcal M_{\rm appH}\) reproduces \(\mathbb I_{16}\) | **established**, plus one **convention input**: the real-basis vs complex-linear presentation differs by a field-independent constant | E2a/E2b, E5a; CTRL-E5b fires; E5c |
| C12 | \(\operatorname{Tr}(W^\dagger W)\) is EXACTLY quadratic in \(a_\mu\); the \(a\)-integral is exactly Gaussian; at \(P=0\) the block is \(r^2\operatorname{Tr}(a^\dagger a)\) | **established derivation** (hand: \(W_\mu\) linear in \(a_\mu\)); point-checked at ONE configuration | D1a, D2a; CTRL-D2b fires |
| C13 | at \(P\neq0\) the \(a^2\) coefficient collects degree-3 vertices that the class drops | **established** (hand: degree count; recorded leakage) | D2c |
| C14 | the \(a\)-block has no principal symbol | **established derivation** (hand: no derivative of \(a\) in \(W\)); point-checked at one configuration | D3a, D3b |
| C15 | the field-redefinition Jacobian is constant and full rank; no measure content | **established** | E4a, E4b |
| C16 | **The full one-loop \(\LUV^2(\partial\sigma)^2\) content of the FP/ghost + connection + measure sectors is 0** | **established derivation within the class** | R2, R3, R5, R6, R7 |
| C17 | the TOTAL one-loop \(\LUV^2(\partial\sigma)^2\) content is 0 (Hermitian) / \(\tfrac12\) of the slice value (complexified) | **conditional** (consumes item-229 FP3/FP4 for the matter channel, and the recorded endomorphism-linear \(\LUV^2\) mechanism to convert an endomorphism trace into a coefficient) | R8 |
| C18 | avenue-1 criterion (a nonzero ghost/measure contribution) is DISPROVEN at the full level, Hermitian reading | **established within the class** | R8 |
| C19 | the composite-metric route still supplies the induced \((\partial\sigma)^2\) | **cited** (appH L4966-4980), NOT re-derived, outside the class | - |
| C20 | every result is PROGRAMME-CONDITIONAL (A-gating, `ass:dictionary`; ch17 L671-676) | **status** | - |

Nothing above is a phenomenological input or a fit. No citation is invented; every
manuscript passage cited was located by grep and read in place this round
(R0b, R2, R5, R8, R10 pin the line ranges). No external literature is cited, so no
bibliography entry is needed and `citecheck.py` is not invoked.

## Proposed changes

### NO PAYLOAD ships with this round

**Decision: NO PAYLOAD.** Three independent reasons, any one of which is sufficient:

1. **The structural conclusion is already established manuscript content.** appH
   L3716-3721 already records, in general, that for a zeroth-order gauge fixing the FP
   operator "is an endomorphism field" so "the ghost integral is pointwise and exact,
   with no momentum integration and no regulator ... a derivative-free local functional
   ... and it contributes no kinetic operator"; and L3722-3725 already records that "in
   a zeroth-order gauge the internal, Lorentz, and locked-diagonal Faddeev-Popov
   determinants are pointwise factors, so they do not enter the weighted sector sum of
   Theorem~\ref{thm:Geff} as kinetic operators". appH L4836-4838 and L4839-4843 record
   the same for the compact-\(\mathrm U(4)\) branch specifically: the operator is
   "ultralocal" and the \(A_\mu\) and ghost determinants "are therefore not
   Laplace-type heat-kernel sectors; their regulated local contributions are not
   evaluated here". A payload would restate an established result rather than add a
   minimal new one, which the proposal rules forbid (rule 1: prefer adding a clearly
   labelled paragraph over restating; rule 6: do not strengthen).
2. **The genuinely new explicit operator belongs to a model the manuscript marks as
   incompatible with the construction.** The compact-\(\mathrm U(4)\) branch is
   appH L4611-4616: \(\mathrm U(4)\) "has no ..." embedding and \(G_{\rm int}=\mathrm
   U(4)\) "is not compatible with the construction of ..." the \(\mathrm{SO}(3,1)\)
   scaffold; appH L4636 records the discrepancy with the \(\mathrm{SO}(3,1)\)
   assumption as "recorded, not resolved". Integrating an explicit operator into
   `appH-microscopic-proofs.tex` next to Problem F would place a
   \(\mathrm U(4)\)-specific datum in a section whose own text says the branch is
   incompatible, without the compatibility caveat travelling with it. That is a
   misrepresentation risk the smallest-change rule does not license. Reason (ii) is not a general bar: the manuscript already carries
U(4)-branch conditional content inside the Problem F section with the
compatibility caveat inline (appH L4808-4843) and names the beyond-linearized
ghost/measure contributions as "remain unspecified" (L4632-4635); the decision
here rests on reasons (i) and (iii) and on the avenue-1 criterion being
DISPROVEN, so that no surviving coefficient exists to record.
3. **The matter-channel context is not in the manuscript.** The item-228 H2-relaxed
   class (dynamical algebraic auxiliary connection integrated exactly) has zero
   occurrences in `chapters/` (grep: `dynamical auxiliary` count 0; `Schur complement`
   occurs once, appH L5468, in an unrelated cone-geometry context). A payload asserting
   "the full determinant's \((\partial\sigma)^2\) content equals the matter-channel
   value" would assert an equality between a class-internal quantity and a
   manuscript-visible one; only the left-hand side exists in the manuscript. This is
   the item-228/229 gatekeeper-accepted precedent (class results stay in
   `proposals/`).

**What a future payload would need.** If a later round produces a manuscript-anchored
result - e.g. avenue R10.1 (composite-metric / `ass:emergent-op` induced coefficient)
or a resolution of the \(\mathrm U(4)\)/\(\mathrm{SO}(3,1)\) compatibility question -
the anchor spec below is the one this package would have used, recorded so the work is
not lost:

- File: `chapters/appH-microscopic-proofs.tex`. Anchor (item-228 L335-343 discipline
  and item-229 review-r2 successor guidance): beside the missing-step statement, in the
  paragraph "What the two preceding results imply for Problem~F (conditional; not
  closure)" (appH L5076-5098, Section `sec:status-F`), after the sentence ending
  "...or replacing it by another derived ingredient" (L5092-5095); the pre-existing
  scoped-status anchor `Problems~B, C, D and~F remain open.` (L5098, grep count 2)
  marks the spot. Alternative home with manuscript precedent: the compact-U(4)
  conditional block at L4808-4843, which carries the compatibility caveat inline
  ("This calculation concerns only the separate compact U(4) model described above,
  not the SO(3,1)-compatible construction") and names the beyond-linearized
  ghost/measure contributions as "remain unspecified" (L4632-4635). NOTE: the
  paragraph at L3691-3742 ("Faddeev--Popov determinants of the pointwise gauge
  sectors of the locked block") is in Section `sec:status-D` (Problem D), NOT the
  Problem F ledger section, and its L3725 text is ONE sentence ("...as kinetic
  operators, and, among the symmetries exhibited...") that must not be split; if
  that anchor is ever used, insert only after the paragraph end
  ("...says nothing about Presentation~A. Problem~D remains open.", L3742).
- Payload: one conditional paragraph, \le 25 lines, stating (i) the explicit
  \(\mathcal M\) away from the vacuum and its invertibility criterion, (ii) that
  \(K=0\) fixes the gauge completely (locally, on the invertible set), (iii) the
  extended bounded no-go record - the matter channel 0 Hermitian / 1/2 complexified
  (item-229, with its exact class) AND the settled FP/connection/measure zeros,
  hence the full-level total 0 / 1/2 within the class - NOT a surviving coefficient -
  each with its scope limits and the \(\mathrm U(4)\)-compatibility caveat carried
  inline; add **no** new `\label` or `\cite`; keep PROGRAMME-CONDITIONAL while
  `ass:dictionary` is invoked; closing with one status sentence naming Problem F as
  OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL.
- No status, priority or completion-classification text in the payload.
- Full chain: generator pinning PRE, `payload_kit.py check_payload` with an injected
  positive control, `splice_before`/`replace_once` with POST recomputed by slicing, and
  `python scripts/payload_kit.py cert <scratch-outside-repo> <repo-path>=<spliced-file>`
  with the `CERT` line pasted into the reproduction pack.

## Verification scripts

### Files

| path | sha1 | bytes |
|---|---|---|
| `proposals/230-f-fp-measure-ghost-completion/verify230_r1.py` | `695b95b428de20e3d1ecce4314b284ad11efe6b4` | 33,139 |
| `proposals/230-f-fp-measure-ghost-completion/verify230_r1_output.txt` | `177bdf13890405640dc0cde2b4c2cf088ad35628` | 11,167 |
| `proposals/230-f-fp-measure-ghost-completion/JOURNAL.md` | `d6db46368b4ebf5cd5e9f7e5a99581c8967afb3f` | 16,973 |

### Reproduction pack

Re-run command (from the proposal folder):

```
python -I verify230_r1.py
```

Expected invariant output - the last line, byte-identical:

```
SUMMARY pass=117 fail=0 ctrl=29
```

and process exit code `0`. `verify230_r1_output.txt` is the byte-identical saved stdout
of that run; re-running and diffing against it must produce no difference.

Controls: 29 positive controls fired (all `CTRL-*` lines in the output report
`FIRED`). Each control injects a specific wrong object and asserts the corresponding
real check FAILS, with two exceptions recorded below (CTRL-D1b and CTRL-B6b
re-assert true facts and inject no wrong object; their descriptions are
corrected here rather than left as stated). The ones with teeth that a re-derivation should re-test:

- `CTRL-A1a` - `numpy.exp` on a matrix is ELEMENTWISE, not the matrix exponential. This
  bug was real and load-bearing in an earlier draft of the script: every
  \(U=\exp(\mathrm i t\alpha)\) was wrong and the finite-difference deviations scaled as
  \(1/t\) (\(4.6\times10^{7}\) at \(t=10^{-7}\)). The script uses `scipy.linalg.expm`.
  A re-run that silently switched back to `numpy.exp` fails here.
- `CTRL-A2b` - the alternative "background preserved, \(\delta P=\mathrm i\alpha P\)
  only" gauge law.
- `CTRL-B1b` - the background-only FP operator \(\mathrm ir\alpha\) (drops the
  \(O(P)\) term); fails B1a at \(P\neq0\).
- `CTRL-B4c`, `CTRL-C3c` - a derivative-bearing gauge condition
  \(G_c=K+\lambda\,\partial P\): its FP operator is demonstrably non-local
  (non-local part \(3.3\times10^{1}\) to \(9.4\times10^{1}\) over \(n=2,3,4\)). This is the
control that makes
  the "algebraic / no principal symbol" claims non-vacuous.
- `CTRL-B6b` - as submitted: re-asserts B1a's identity and \(da\neq0\) (B6a's
  orbit direction); the described \(a\to a+10^{3}a\) replacement does not exist
  in the code (`M_of` takes no \(a\) argument). The \(A_\mu\)-blindness claim
  rests on the \(a\)-free formula, on \(G=K\) involving only \(\Phi\) (appH
  L4831), and on B6a/E1c showing the \(a\)-orbit carries the derivative and is
  divided out by the ghosts.
- `CTRL-C5a` - a constructed Hermitian \(H=\mathrm{diag}(-2r,0,\dots,0)\), for which the
  pair \((a,b)=(0,1)\) gives \(r+(h_a+h_b)/2=0\): \(|\det\mathcal M|=0.0\times10^{0}\), so
  the invertibility criterion has teeth in both directions.
- `CTRL-D2b` - the wrong \(a\)-\(a\) coefficient \(r^2\operatorname{Tr}(a)
  \operatorname{Tr}(a)\).
- `CTRL-E5b` - the unnormalised FP operator (fails to reproduce \(\mathbb I_{16}\)).

Four further controls are present and fire: `CTRL-A1b` (the opposite commutator sign,
and the inhomogeneous term \(\partial\alpha\) alone, both fail A1b, at \(n=2,3\));
`CTRL-B2c` (the wrong object \(\mathrm ir\,\mathbb 1_n\) fails B2b at \(n=2,3,4\));
`CTRL-D1b` (as submitted: re-asserts the \(c_4<10^{-8}\) half of D1a and
injects no wrong object; a cubic \(a\)-vertex WOULD be caught by the
degree-4 fit, demonstrated in the gatekeeper scratch
`scratch/gk230/indep_check2.py`);
`CTRL-E3c` (changing a SITE value does move the block, so E3a's exact block
diagonality is not a vacuous zero matrix, at \(n=2,3\)). Count reconciliation: the
output contains 29 `PASS CTRL-` lines over 28 unique labels, because `CTRL-A1a` runs
twice inside the group-A \(n\in\{2,3\}\) sweep (there is no separate conventions
re-check section); both runs fire.

Parameter coverage, stated exactly. (An earlier draft of this section overstated it;
the correction is recorded here and in `JOURNAL.md`.)

- Matrix sizes: \(n\in\{2,3\}\) in groups A, C and E; \(n\in\{2,3,4\}\) in group B;
  \(n=4\) in E5, the \(\mathbb I_{16}\) normalisation check. **No \(n=5\) and no \(n=16\)
  run exists.**
- **Group D runs at ONE fixed configuration** (\(n=3\), \(r=2.6\), \(\partial\sigma=0.9\),
  \(P\) a complex Gaussian matrix). The exact-Gaussianity and no-principal-symbol claims
  are therefore point-checked, not swept. This is a real coverage limit: those claims
  rest on the hand derivation of R6 and on the degree argument, with D1a/D3b as point
  checks. A gatekeeper who wants them swept should re-run group D over \(n\in\{2,3,4\}\)
  and several \((r,\partial\sigma)\); the script is structured for that (single `n`, `r`,
  `ds` assignment at the head of `group_D`).
- Lattice: one configuration, \(N=11\) sites (script line 224), used in B4 and C3; the
  assembled-lattice block-diagonality check E3a runs separately at \(n=2,3\).
- Random data: complex Gaussian matrices from `np.random.default_rng(2301216)`, scale
  3.0 (`herm`, `complex_mat`); E4 uses an independent `default_rng(7)` with two widely
  separated parameter vectors (one scaled by 7.0) to test Jacobian constancy. **No
  rational arithmetic is used**, so an exact-cancellation bug would not be caught here.
- Locality: the neighbour perturbation is \(10^{6}\) times a unit gradient (script lines
  239 and 360). The "momentum" test is plane-wave PHASE independence at four phases
  \((0,\,0.7,\,3.0,\,17.0)\) (D3b), **not** a momentum-symbol scan.
- **No proper-time regulator integration is performed anywhere in the script.** The
  \(\LUV\)-dependence, the threshold windows and the continuation are outside the class
  and outside this package (see "Coverage limits" below).

Spectrum comparison uses `np.lexsort` on \((\mathrm{Re},\mathrm{Im})\) of a 9-decimal
rounding, so it is a multiset comparison robust to degenerate eigenvalues, not an
ordering comparison. Determinant comparisons use `np.log(np.abs(.))` to avoid the
sign/branch problem.

### Real bugs, hand-derivation errors and vacuous checks found by this script

Recorded because they are the failures a re-derivation is most likely to repeat:

1. `numpy.exp` elementwise (above).
2. `dalpha*Ue` was a Hadamard product, not `dalpha @ Ue` - B6a deviated by 16.7
   regardless of the perturbation size \(\epsilon\). Fixed to `1j*eps*(dalpha @ Ue)`.
3. **Hand-derivation error:** "M is diagonal in the \(\{E_{kl}\}\) basis" is FALSE for
   non-diagonal \(H\). The covariant statement is C8. C1 was rewritten as an
   eigenvalue-multiset check plus an explicit eigenvector-residual check.
4. **Hand-derivation error:** \(\operatorname{tr}\mathcal L_P=n\,\mathrm{Re}\operatorname{
   Tr}P\), not \(\mathrm{Re}\operatorname{Tr}P\) - a dropped sum index (C7a).
5. A vacuous self-referential check (`dU_exact = 1j*alpha*U` then asserting equality
   with itself) was removed; the vacuous-placeholder class (`ok(..., True, ...)`,
   `if False else`, a `jac()` returning `eye(4)`, a gradient scale multiplied by
   `0.0`) was swept and every instance replaced with a real test.

### Coverage limits (stated, not hidden)

The script checks algebra, spectra, locality, degree and normalisation. It does NOT
check: the proper-time regulator limits, the \(\LUV\)-dependence, the continuation to
Lorentzian signature, the counterterm scheme, or any comparison with \(A,B,C\) of
`eq:Geff-structure`. Those are outside the class and outside this package.

Three further limits are recorded in "Parameter coverage" above and repeated here so
they cannot be missed: **group D is a single configuration**; **no rational
arithmetic** is used; **no momentum-symbol scan** is performed (only plane-wave phase
independence). None of the three weakens C5-C10 (which are swept over \(n\) and over
lattice sites), but all three bear on C12-C14, which is why C12-C14 are labelled
"established derivation" with a stated point-check basis rather than "established" in
the swept sense.

## Decisions Taken

1. **Gauge condition: use the manuscript's own \(K=(P-P^\dagger)/2=0\), not a
   covariant-derivative condition.** Reason: appH L4831 fixes "the linearized unitary
   gauge \(Y/v=0\)", and \(K=0\iff Y=0\) is that condition written for \(r\mathbb I\);
   it is the only choice that keeps the package inside the stated class and makes the
   result a statement about the manuscript's computation rather than about a preferred
   gauge. Rejected alternative: \(G_c=K+\lambda\,\partial P\) (a derivative-bearing
   condition), which would make the FP operator a differential operator and change the
   conclusion; it is retained only as the positive control `CTRL-B4c`/`CTRL-C3c`.
2. **Reality convention: carry BOTH readings.** Reason: FP1 records the
   Hermitian-\(A_\mu\) assumption at appH L4813 as manuscript-consistent, and item-229
   showed the r1 survival claim fails in both conventions; the dispatch required both
   readings where the result is convention-sensitive. Outcome: the ghost/measure
   zero is convention-INsensitive (it holds for Hermitian \(\alpha\) and for the
   complexified reading alike, because the mechanism is "no momentum in the symbol");
   only the total's matter channel is convention-sensitive (0 vs \(\tfrac12\)), and
   that sensitivity is inherited from item-229, not created here. Rejected alternative:
   picking one convention - it would hide the inherited sensitivity.
3. **Hypothesis (2) (the recorded endomorphism-linear \(\LUV^2\) mechanism): carried as
   a stated input, not relaxed.** Reason in R9: the ghost/a/measure conclusions are
   mechanism-independent, the matter-channel carrier vanishes on the slice, and
   relaxing it would change the class. Rejected alternative: re-deriving the
   coefficient from the full heat-kernel expansion - out of class, and it would not
   extend any conclusion here.
4. **Hypothesis (1) (the unfixed \(a\)-gradient orbit): discharged, not assumed away.**
   Reason in R4: \(K=0\) fixes the gauge group completely on the invertible set. The
   item-229 R5 scope limit is thereby narrowed, and the narrowing is recorded rather
   than silently dropped. Rejected alternative: leaving the scope limit as-is - it
   would understate what is now proved.
5. **Payload: NO PAYLOAD.** Reasons in "Proposed changes". Rejected alternatives:
   (a) a payload recording only the explicit \(\mathcal M\) and spectrum - rejected
   because reasons 1 and 2 apply to it independently of the assembly verdict;
   (b) a payload in `chapters/ch08-heat-kernel.tex` near `eq:ch8-sector-sum` -
   rejected because the sector sum there is a general theorem statement and a
   \(\mathrm U(4)\)-branch datum does not belong in it.
6. **Notation: keep the item-228 `a_\mu` spelling inside the quoted class, use
   `A_\mu` for manuscript quotes, and record the map (R0b).** Reason: the dispatch and
   item-228 use `a_\mu`; the manuscript and item-229 use `A_\mu`; silently switching
   would make the class quotation unquotable. Rejected alternative: renaming - it
   would break the byte-identical quotation of the class.
7. **Corrections to line citations made during this round** (L4973-4977 -> L4974-4979;
   L4965-4979 -> L4966-4980; L4891-4892/-4894 -> L4891-4893), each re-grepped against
   the live tree. Recorded here because the tree is permanently dirty and
   `make_digest --check` is vacuous on it, so every citation was re-pinned this round.

## Milestone assessment

**Routine. No `MILESTONE.md` trigger fires.**

- **Trigger 1 (a critical-path step derived from the matrix theory).** Not fired. The
  structural conclusion (zeroth-order gauge fixings give pointwise FP determinants with
  no kinetic operator) is already manuscript content at appH L3716-3725 and L4836-4843;
  this package supplies an explicit operator and a full-sector assembly inside a class
  that is not in the manuscript, and Problem F is not closed. A derived critical-path
  step would have to produce a manuscript-anchored value for a named missing step;
  nothing here does.
- **Trigger 2 (a merged no-go redirecting a target).** Not fired. The ghost sector was
  never a manuscript-kept route: appH L3722-3725 already excluded the internal and
  Lorentz FP determinants from the weighted sector sum. This package confirms the
  exclusion at the explicit-operator level rather than overturning it.
- **Triggers 3, 4, 5.** Not fired: no definition, assumption, scope statement or status
  passage changes; no full-scan obligation beyond the targeted reads recorded in
  "Source reading"; no closure claim.

The one thing a reader could mistake for a trigger: the avenue-1 criterion is
DISPROVEN (C18). That is a negative result inside a non-manuscript class about a route
the manuscript had already closed on structural grounds. It redirects nothing that the
integrated text currently relies on.

## Status-label recommendation

**None.** No status, priority or completion-classification label changes are proposed,
and no label text is edited.

Re-derived current critical-path set at the stated full-GR / matrix-derived scope, from
`chapters/ch17-agenda.tex` (L665-680) and the problem-ledger appendix
(`chapters/appH-microscopic-proofs.tex`, label `app:status`): **A, B, C, D1, E, F,
G-derived, N** required; **H, I, J** optional within their stated scopes. This matches
the set recorded in `CLAUDE.md` rule 1 and in the frontier record for chain 5.

Affected labels: none. Problem F remains **OPEN / CRITICAL PATH / PROGRAMME
CONDITIONAL**, quoted verbatim from the ledger where cited. The package narrows one
item-229 *scope limit* (R4) and adjudicates one *avenue criterion* (R8, DISPROVEN);
neither is a status label, and neither closes Problem F.

## Author decision needed

**None.** No `RESEARCHER-DECISION` or `AUTHOR-DECISION` flag is raised. The two
relaxable hypotheses named in the dispatch were resolved inside the round (Decisions
Taken 3 and 4), both in the direction that keeps the class unchanged and keeps every
positive claim PROGRAMME-CONDITIONAL. No structural change to the NAMCG core is
proposed, sketched or implied: no new definition, no new assumption, no scope
statement, and no non-emergent-spacetime route. The composite-metric route named as
R10.1 uses `ass:emergent-op` and the composite metric
\(g=(1+\sigma/v)^2\eta\), i.e. the emergent metric; the AV-4 / given-metric route is
excluded outright and is not proposed.

## Remaining open step

To close the original target of Problem F (the coefficients \(A,B,C\) of
`eq:Geff-structure` derived from `eq:Smicro`), the following remain, in order:

1. **The diffeomorphism and local-Lorentz ghost sectors.** appH L3733-3735 records the
   diffeomorphism ghost as "a supplied input of the infrared sector and not a
   consequence of Equation~\eqref{eq:Smicro}". This package computes only the internal
   compact-group FP sector. Nothing here touches the Lorentz or diffeomorphism ghosts.
2. **Discharging `ass:emergent-op` (R10.1 sub-step (b)).** The manuscript names this
   as part of Problem F's missing step: appH L5092-5095, "the missing step of
   Problem~F includes discharging Assumption~\ref{ass:emergent-op}, or replacing it by
   another derived ingredient"; and L5084-5088 identifies the needed ingredient as one
   "that ties derivative indices to tangent indices", entering as `ass:emergent-op`,
   "which is assumed, not derived". Sub-step (a) - the conditional coefficient
   \(-\mathcal N_0\LUV^2(\partial\sigma)^2/(32\pi^2v^2)\) from building the operator
   on \(g=(1+\sigma/v)^2\eta\), appH L4974-4979 - is ALREADY in the manuscript and is
   NOT open; it must not be re-proposed as a derivation. Discharging the assumption is
   GATED on Problem A for DERIVED status, and appH L5077-5088 records that the present
   class cannot supply it.
3. **The proper-time limits, the threshold windows, the continuation to Lorentzian
   signature and the counterterm scheme** - all recorded as unfixed in the
   Alternate-scope passage at appH L5787 and outside this class.
4. **The \(\mathrm U(4)\) / \(\mathrm{SO}(3,1)\) compatibility question** (appH
   L4611-4616, L4636). Until it is resolved, every explicit result of this package is
   a statement about a branch the manuscript marks as not compatible with the
   construction, and cannot be integrated as a Presentation-B datum.
5. **The A-gating** (`ass:dictionary`, ch17 L671-676). Every positive claim here is
   PROGRAMME-CONDITIONAL on it.

What this package did remove from that list: the internal FP sector is now explicit
(operator, spectrum, determinant, invertibility criterion), the gauge fixing is proved
complete, the connection sector is proved exactly Gaussian, the field-redefinition
measure is proved constant, and the avenue-1 hope that the ghost sector would supply
the missing \((\partial\sigma)^2\) is disproved at the full level inside the class.

## Special instructions for the gatekeeper

**Scope limits. Do not accept any of the following as asserted beyond what is proved:**

1. **The class is not the manuscript's.** Every result is inside the item-228
   H2-relaxed class quoted verbatim in R0, which is NOT in `chapters/` (grep: `dynamical
   auxiliary` count 0). Do not read C16/C17/C18 as statements about the Presentation-B
   computation of `eq:Smicro` as integrated.
2. **The compact-\(\mathrm U(4)\) branch is marked incompatible.** appH L4611-4616 and
   L4636. C5-C16 are statements about that branch. Do not let them migrate into a
   Presentation-B / \(\mathrm{SO}(3,1)\) claim.
3. **C17 is conditional, twice over.** It consumes item-229 FP3/FP4 for the matter
   channel AND the recorded endomorphism-linear \(\LUV^2\) mechanism. The split
   "matter channel / ghost sector" is GAUGE-DEPENDENT; only the TOTAL is asserted. If
   a re-derivation re-splits the total differently, the total must still agree.
4. **The mechanism-independence claim (R8) is about the ghost/a/measure zeros only.**
   It does NOT make the matter channel mechanism-independent, and it does NOT relax
   hypothesis (2).
5. **No closure.** Problem F stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. No
   status, priority or completion-classification text may be added, removed or changed
   by an integrator acting on this package.
6. **PROGRAMME-CONDITIONAL on every positive claim** (A-gating, `ass:dictionary`;
   ch17 L671-676).

**What must be re-checked, in priority order:**

- **C5/C8 (the operator and its spectrum).** This is the load-bearing new derivation.
  Re-derive \(\mathcal M=\mathrm ir\alpha+\tfrac{\mathrm i}{2}(\alpha P+P^\dagger\alpha)\)
  by hand from \(\delta P=\mathrm ir\alpha+\mathrm i\alpha P\) and
  \(K=(P-P^\dagger)/2\), then re-derive \(\operatorname{spec}\mathcal M=\mathrm
  i[r+(h_a+h_b)/2]\) from \(HX=h_aX\), \(XH=h_bX\). The script's C1a/C1b are the
  mechanical checks; the hand derivation is the proof.
- **The \(1/t\) finite-difference trap.** Verify the script uses `scipy.linalg.expm`,
  not `numpy.exp` (CTRL-A1a). This bug produced a passing-looking earlier draft.
- **C11 (the normalisation).** The claim is only that \(\mathcal M_{\rm mine}=\mathrm
  iv\,\mathcal M_{\rm appH}\) reproduces the recorded \(\mathbb I_{16}\) at the vacuum,
  and that any further real-basis/complex-linear constant is FIELD-INDEPENDENT (hence
  cannot carry \((\partial\sigma)^2\)). Check that no field-dependent factor is hidden
  in that step. E5c pins the field-independent shift to \(n^2\ln v\).
- **C13 (the degree-3 leakage).** Confirm it is recorded as a limitation and that no
  claim depends on the \(P\neq0\) form of the \(a^2\) coefficient.
- **C10 (gauge completeness).** The statement is local and requires invertibility of
  \(\mathcal M\); it is NOT a global statement about the gauge orbit, and singular
  configurations (\(r+(h_a+h_b)/2=0\)) are excluded. Check the proposal does not overstate
  it.
- **The citation line numbers.** The tree is permanently dirty and `make_digest --check`
  is vacuous on it. Every appH/ch03/ch05/ch08 line range cited above was re-grepped and
  read in place this round; re-verify against the live bytes at review time, and flag
  drift rather than silently accepting it.
- **The NO PAYLOAD decision.** Check reasons 1-3 independently. Reason 1 is the
  strongest and is checkable by reading appH L3716-3725 and L4836-4843 verbatim.

**One discrepancy to flag, not resolve.** The item-228 class quotation and item-229 use
different spellings for the internal connection (`a_\mu` vs `A_\mu`) for the same
object. R0b records the map. If the integrator ever carries a class result into the
manuscript, the manuscript spelling `A_\mu` must win; that is an integration
convention, not a mathematics question, and it does not affect any claim here.
