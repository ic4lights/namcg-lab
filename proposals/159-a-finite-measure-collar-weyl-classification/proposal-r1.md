# Proposal 159-a-finite-measure-collar-weyl-classification, round 1

## Result

On the recorded rank-4 \(A_{4,12}\) background (appH, "Odd powers of \(r\partial_r\)",
lines 339-359), the chart measure is deformed by \(d\mu_c=e^{c\tau}d\mu_0\), real \(c\).
For this one-parameter chart-family the fibre Weyl alternative is computed exactly:

1. **Unitary transport and rigidity (derived).** \(W_c\psi=e^{c\tau/2}\psi\) is unitary
   \(L^2(\mu_c)\to L^2(\mu_0)\); the family conjugates to
   \((E+\lambda-\tfrac c2)B^n(D-\tfrac c2)^m\). For \(c\ne0\) **no** \(\lambda\) makes the
   original family symmetric (odd \(m\)) or skew (even \(m\)): the recorded symmetric value
   \(\lambda=n+1\) is rigid to \(c=0\). A symmetric replacement exists at every \(c\): the
   shifted member \(\widetilde G_{n,j}=(E+n+1+\tfrac c2)B^n(D+\tfrac c2)^m\), whose defect
   spaces are the unitary images of the recorded ones (\(W_c\widetilde G W_c^{-1}=G_{n,j,n+1}\)).
2. **Threshold line (derived + verified).** The defect equation at \(\mu=\pm i\) has
   \(L^2(\mu_c)\) solutions **exactly at \(\lambda>1+c/2\), for both parities of \(m\)**,
   every \(c\) (\(n\ge1\)); the fibre weight is
   \(w_c=n^{-1}(n/\operatorname{Re}\nu_c)^{p_c/n}\Gamma(p_c/n)\), \(p_c=\lambda-1-c/2\),
   with \(\nu_c=\mu/(4^n(-1)^ns^n(\tfrac c2-i\sigma)^m)\); simple \(\Gamma\)-pole and
   logarithmic divergence at the borderline; \(w=1/\operatorname{Re}\nu_c\) at
   \(\lambda=n+1+c/2\). At \(c=0\) everything reduces to the recorded dichotomy and the
   recorded weight.
3. **Even-\(m\) deformation effect (new phenomenon).** Recorded: \((0,0)\) for even \(m\)
   at every \(\lambda\). Deformed (\(c\ne0\)): defect spaces infinite-dimensional exactly
   at \(\lambda>1+c/2\). The surviving-label sets for \(\mu=\pm i\) remain complementary
   positive-measure sets in \((s,\sigma)\) for every \(c\).
4. **Finiteness scoping (bounded negative, hypotheses stated).** The full trace measure is
   \((2\ell^2)^{-1}du\,dv\,d\tau\,d\varphi\) on \(\mathbb R^3\times S^1\) (recorded, line 383):
   under \(d\mu_c\) the transverse factor is unchanged and \(\mathbb R^2\) has infinite
   measure, so the **total** measure is infinite for every \(c\); only the half-collar
   \(\{\tau<-T\}\) has finite \(\tau\)-measure, iff \(c>0\), while chart distances are
   untouched. The threshold line \(\lambda=1+c/2\) and the finiteness line \(c=0\) are
   independent: finite \(\tau\)-measure coexists with trivial defect spaces, and finiteness
   neither controls nor revives fibre data. Within the hypothesis class "this chart family
   with exponential \(\tau\)-deformations", no finite-measure background with nontrivial
   defect data exists. This closes nothing: the recorded uniqueness ("up to a constant it
   is the only Hamilton-invariant density", line 384) already pins \(c=0\) as the only
   matrix-natural member, so every \(c\ne0\) member is a comparison datum, gained with no
   matrix-side selection information.

## Target and status

- Problem: **A (matrix-to-modular map)**, `chapters/appH-microscopic-proofs.tex`
  `\label{sec:status-A}` line 13. Current ledger label quoted verbatim (lines 16-20):
  "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion:
  PROGRAMME CONDITIONAL. The general matrix-to-modular map remains unproved. A
  scope-limited Presentation-B model may retain Assumption~\ref{ass:dictionary} and
  claims no derivation from the matrix model."
- Edge: `A.map.rank4-finite-measure-distance-backgrounds` (orchestrator dispatch;
  review-158 ranked avenue 2, `proposals/158-.../review-r2.md`: "(2) finite-measure-distance
  backgrounds where boundary/trace data revive").
- Classification of this package: **PROGRAMME-CONDITIONAL** edge contribution - exact
  operator identities and fibre integrability on the recorded chart family under a
  comparison density; no matrix-derived claim, no status implication. Problem A remains
  OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL; nothing here derives the missing
  matrix-to-modular identification.
- Dependencies: recorded background, density \(\rho=\ell^{-2}r^{-2}\), core
  \(C_c^\infty(\Omega)\), family \(G_{n,j,\lambda}\), transpose identity, fibre equation,
  weight \(1/|\nu|\), dichotomy, and trace-measure facts (appH lines 330-390). All read
  in full this round. No dependence on problems B-N.

## Source reading

digest + targeted reads (digest `scratch/digest.md` marked dirty at session start; live
`chapters/appH-microscopic-proofs.tex` re-hashed before use, sha1
`825d838a19ac7c6379bf7686568174e2679ea7fc`, 1,010,337 B - matches the item-158
post-integration pin; no reliance on `make_digest --check`). Read IN FULL: Problem A
section incl. the ledger label (12-21), rank-4 background paragraph (330-338), "Odd
powers of \(r\partial_r\)" (339-359), extension-selection tests (374), "The matrix
measure supplies no selection weight" (376-391), the integrated 157/158 paragraphs and
the anchor neighbourhood (440-474); `proposals/158-.../review-r2.md` in full; targeted
grep of all `chapters/` for conflicting finite-measure or measure-deformation passages
(none; the Chapter 8 replica measure-deformation text at lines 831-859 is a different
object and does not interact). No unreadable files.

## Research and reasoning

**Recorded inputs (established in the record, re-quoted for the gatekeeper).**
\(G_{n,j,\lambda}=(\varepsilon+\lambda)(\partial_0^2-\partial_1^2)^n(r\partial_r)^{2j+1}\),
\(m=2j+1\); \(G^t=(-1)^mD^mB^n(\lambda-2-E)\); \(B=4\partial_u\partial_v\),
\(D=\partial_\tau\), \(E=u\partial_u+v\partial_v+\partial_\tau\), \([B,E]=2B\), \(D\)
central; fibre defect equation \(\bar q(\partial_t+\lambda-i\sigma)\hat\psi=\mu\hat\psi\),
\(\bar q=4^n(-1)^ns^n(-i\sigma)^me^{2nt}\), \(\nu=\mu/(4^n(-1)^ns^n(-i\sigma)^m)\) (both
denominators carry \(s^n\) in the record); squared fibre norm
\(\int_0^\infty x^{\lambda-2}e^{-(\nu/n)x^n}dx\), convergent iff \(\nu>0\) and
\(\lambda>1\), value \(n^{-1}(n/\nu)^{(\lambda-1)/n}\Gamma((\lambda-1)/n)\); deficiency
\((\infty,\infty)\) odd \(m\), \(n\ge1\), \(\lambda>1\); \((0,0)\) odd \(m\)
\(\lambda\le1\) or \(n=0\), and even \(m\) at every \(\lambda\); trace measure
\((2\pi)^{-2}\int\rho f\,d^4x=(2\ell^2)^{-1}\int f\,du\,dv\,d\tau\,d\varphi\); "up to a
constant it is the only Hamilton-invariant density on \(\Omega\)".

**Derivation 1 (transport, conjugation, adjoint).** \(\mathrm{div}_{\mu_c}E=2+c\),
\(\mathrm{div}_{\mu_c}D=c\) give the \(\mu_c\)-adjoint anti-involution
\(E\mapsto-E-2-c\), \(B\mapsto B\), \(D\mapsto-D-c\) (Simpson IBP, verified symbolically,
check G2/G3 with injected control m_G2). \(W_c\) is an isometry since
\(\|W_c\psi\|^2_{\mu_0}=\int|\psi|^2e^{c\tau}d\mu_0=\|\psi\|^2_{\mu_c}\) (G1), and
\(W_cG_{n,j,\lambda}W_c^{-1}=(E+\lambda-\tfrac c2)B^n(D-\tfrac c2)^m\) follows from
\(W_cXW_c^{-1}=X-\tfrac c2[X,\tau]\) per factor (B1/B4).

**Derivation 2 (rigidity; the B2b correction).** Symmetry of the original family at
\(c\ne0\) would require the transpose of the conjugated member to equal it; the transpose
carries \(E+\lambda'+(-2-c)+\ldots\) versus \(E+\lambda-\tfrac c2\), i.e.
\(\lambda-\tfrac c2=\lambda-(2+c)+\lambda-2\ldots\) - the consistency equations have no
solution for \(c\ne0\) (B2b, checked on generators with counterexample teeth m_B*). The
initial hope "symmetric at a shifted \(\lambda\)" is false for the *original* family;
the repaired statement is the *shifted member*
\(\widetilde G=(E+n+1+\tfrac c2)B^n(D+\tfrac c2)^m\): symmetric (odd \(m\)) / skew (even
\(m\)) at every \(c\), and \(W_c\widetilde GW_c^{-1}=G_{n,j,n+1}\) exactly (B3/B4), so
its defect spaces are unitarily the recorded ones. This is why the package yields no new
defect data at fixed \(c\): the whole \(c\ne0\) analysis is conjugation content.

**Derivation 3 (fibres; label shift).** Under \(W_c\) the defect equation becomes the
recorded fibre ODE with \(-i\sigma\mapsto\tfrac c2-i\sigma\) (the \(\tau\)-derivative
label \(D\mapsto D-\tfrac c2\) shifts \(i\sigma\to i\sigma+\tfrac c2\) against the
equation side, giving \(\tfrac c2-i\sigma\) in the denominators; C1 verifies the explicit
solution \(\hat\psi=\exp((-\lambda+\tfrac c2+i\sigma)t-\tfrac{\nu_c}{2n}e^{-2nt})G\))
with \(\nu_c=\mu/(4^n(-1)^ns^n(\tfrac c2-i\sigma)^m)\). For \(c\ne0,\sigma\ne0\),
\(\nu_c\) is non-real (H1, control m_H1); \(|\nu_c|\) is \(\sigma\)-even, \(\operatorname{Re}\nu_c\)
\(\sigma\)-odd and nonzero a.e., \(\nu_c(-\mu)=-\nu_c(\mu)\), so \(\mu\)-flip and
\(\sigma\)-flip each flip \(\operatorname{Re}\nu_c\): complementarity of surviving label
sets is preserved for every \(c\) (E1-sector; the recorded \(s\)-flip is a complementiser
only for odd \(n\), so the checks use the always-valid \(\mu\)- and \(\sigma\)-flips).

**Derivation 4 (norm, weight, threshold).** Via the isometry the squared fibre norm is
the recorded \(x=e^{-2t}\) integral with \(\lambda\mapsto\lambda-\tfrac c2\) and the
exponent controlled by \(\operatorname{Re}\nu_c\) (NOT \(\nu_c\) itself - the damping of
\(e^{-(\nu_c/n)x^n}\) is set by its real part; the closed form uses \(\operatorname{Re}\nu_c>0\),
D1/D2 with positive-real argument, ratio-test control m_D1):
\(\int_0^\infty x^{\lambda-c/2-2}e^{-(\operatorname{Re}\nu_c/n)x^n}dx\) converges iff
\(\operatorname{Re}\nu_c>0\) and \(\lambda>1+c/2\); closed form
\(w_c=n^{-1}(n/\operatorname{Re}\nu_c)^{p_c/n}\Gamma(p_c/n)\), \(p_c=\lambda-1-c/2\);
\(\Gamma\)-pole at \(p_c=0\) with regularised log law
\(n^{-1}(n/\nu)\varepsilon^{-1}\)-type borderline (D3, left-sided limit control);
\(p_c=n\Rightarrow w_c=1/\operatorname{Re}\nu_c\) at \(\lambda=n+1+c/2\). Numerical
convergence test `l2_finite` (log-grid quadrature with both gate checks) reproduces the
threshold in all 12 grid sectors including off-\(c\) values and both parities of \(m\),
with counterexample controls m_E1/m_E1c/m_E2/m_E3.

**Derivation 5 (classification and reduction).** For \(n\ge1\): defect \(L^2(\mu_c)\)
solutions exist exactly at \(\lambda>1+c/2\) (both parities, all \(c\); at \(c=0\),
even \(m\) the real part vanishes identically so no survival - the recorded \((0,0)\)).
At \(\lambda=n+1\): infinite-dimensional iff \(c<2n\). Reduction at \(c=0\): threshold,
weight and dichotomy become the recorded statements (E1/E3 include \(c=0\) rows).

**Derivation 6 (finiteness).** \(\mu_c(\{\tau<-T\})\propto\int_{-\infty}^{-T}e^{c\tau}d\tau\)
is finite iff \(c>0\) (F1 with explicit per-c limits and control m_F1); the transverse
\(\int_{\mathbb R^2}du\,dv=\infty\) factor is untouched, so no \(c\) gives a finite total
measure; the chart metric and its distances are deformation-independent (the deformation
is of the measure only). The line \(\lambda=1+c/2\) is transverse to \(c=0\): independence
is exhibited by explicit points (c>0 with trivial defect spaces at \(\lambda\le1+c/2\)).

**Bounded negative and forked avenues (author directive 2026-11-20).** The obstruction
"total measure infinite" depends on exactly: (H1) this chart (coordinates \((u,v,\tau,\varphi)\),
transverse \(\mathbb R^2\)); (H2) exponential \(\tau\)-only deformations; (H3) the recorded
background. Within (H1)-(H3) the result is complete, not truncated: at every \(c\) the
deficient-space content is unitarily the recorded content, so **no** boundary/trace data
revive here. Avenues explored this package: exponential deformations at all signs of
\(c\), both parities, all \(\lambda\) regimes; the shifted symmetric member (positive
sub-result: threshold law, even-\(m\) effect, \(\Gamma\)-pole borderline). Avenues open
(ranked, derivation-first; each is outside this package's hypotheses and must remain a
comparison datum by the recorded uniqueness, so the derivation-grade targets are the
threshold/trace laws themselves): (a1) transverse confining deformations
\(e^{-\alpha(u^2+v^2)}\) on the same chart - total measure finite for \(\alpha>0\),
threshold line expected to move into the transverse labels; (a2) density powers
\(r^{\gamma}\) reweightings of the recorded \(\rho\) (breaks Hamilton-invariance
immediately, pure comparison); (a3) other recorded backgrounds (even-\(n\) two-sheet)
with exponential collars; (b1) the transferable finding for the gating problem: the
label shift \(-i\sigma\mapsto c/2-i\sigma\) shows the defect threshold depends on the
\(\sigma\)-label through a complex translation - this is an object Problem N
(matrix-side label refinement) could consume; (b2) edge-mode/contact-term completions of
the fibre inner product (not pursued: no recorded object to deform). What is NOT open
within (H1)-(H3): any claim that a finite-measure background here changes the selection
output - the unitary equivalence \(W_c\widetilde GW_c^{-1}=G_{n,j,n+1}\) proves the
deficiency data cannot change.

**Literature.** None introduced; no citation in the payload. Limit-point/limit-circle
terminology is deliberately NOT used as an authority (Reed-Simon attribution stays out of
the manuscript per rule 7 - unverified); the payload states the classification in the
record's own vocabulary (defect spaces / \(L^2(\mu_c)\) solutions / dichotomy), which is
what was derived. "Weyl" appears only in the paragraph title's object ("Fibre Weyl
thresholds") referring to the fibre equation already recorded as the Weyl-type ODE.

**Comparison with original target.** The dispatch target was a "Weyl limit-circle/
limit-point-type classification for the recorded rank-4 background under a deformed chart
density, with exact trace/fibre-map consequences". Delivered: the complete classification
on that family (theorem-level, verified), exact fibre weights, exact trace-measure
scoping (the trace consequence is negative and bounded: no finite total measure exists in
the class, and defect data are \(c\)-independent up to unitary equivalence). Not
delivered (outside hypotheses): finite total measure with revived trace data - recorded
as avenue (a1).

## Claim classification

- Recorded identities, fibre equation, weight, dichotomy, trace-measure facts:
  **established (in record)**, re-read verbatim this round.
- \(W_c\) isometry, conjugation, \(\mu_c\)-adjoint, rigidity (B2b), shifted-member
  equivalence: **established derivation** (symbolic, this package; controls fired).
- Fibre threshold law, weight formula, \(\Gamma\)-pole borderline, even-\(m\) effect,
  complementarity at \(c\ne0\): **conditional result** - derived for this chart family
  and deformation class; convergence statements verified numerically with counterexample
  teeth (numerics are checks, not proofs; the closed form is a standard Euler-integral
  evaluation at positive real argument).
- "no value of \(\lambda\) makes the original family symmetric at \(c\ne0\)":
  **established derivation** on the generator consistency equations.
- Total-measure infinitude for every \(c\); half-collar \(\tau\)-finiteness iff \(c>0\);
  distances untouched: **established derivation + scoping** (F1 + recorded measure).
- \(c\ne0\) as comparison datum, not matrix input: **input/scoping** (mandated by the
  recorded uniqueness of the Hamilton-invariant density).
- Payload assertions: all conditional on the chart family; the closer sentence carries the
  full scoping. **No closure claim anywhere**; Problem A untouched (rule 2).

## Proposed changes

**File:** `chapters/appH-microscopic-proofs.tex` (one insertion; no other file changes;
no bib entries; no new labels; no `\ref`/`\cite`).

**Anchor (verified unique in the live bytes this round):** the two-line sequence
`\paragraph{Missing step.}` CRLF `An error-controlled identification` - byte 68009
(line 467); the bare heading `\paragraph{Missing step.}` occurs 9 times and must never
be used as an anchor. Quoted boundary: the preceding paragraph ends

> and do not close Problem~A.

(line 465, end of the integrated defect-components paragraph), then one blank line
(466), then the anchor (467-468). **Everything kept**: nothing is deleted or reworded;
the payload is inserted between line 466 and the anchor, joining with exactly one blank
line (the splice consumes the anchor's preceding blank line; `splice_before` enforces
this and the generator checks `closer CRLFCRLF ANCHOR` occurs exactly once in POST).

**Stale-passage scan:** `grep -in finite.measure` over all chapters returns only line 330
(recorded "infinite measure distance" at \(r=0\), untouched and consistent: the payload
states chart distances are untouched); `e^{c\tau}` occurs 0 times; the Chapter 8 replica
measure-deformation passages (831-859) concern a different object. No replacements needed.

**Payload (exact bytes = `insert-r1.tex` / `payload_src_r1.tex`):**

```latex
\paragraph{Fibre Weyl thresholds under exponential deformations of the chart density.}
As a comparison datum for the recorded deficiency computation, deform the chart
measure by a positive exponential in \(\tau\),
\[
d\mu_c=e^{c\tau}\,d\mu_0 ,
\]
with real parameter \(c\). The trace measure is a constant multiple of the flat chart
measure and, up to a constant, the only Hamilton-invariant density on \(\Omega\): the
deformation is a chart-level comparison datum, not a matrix trace density candidate,
and the recorded rigidity pins \(c=0\) within the matrix-derived class. The half-collar
\(\{\tau<-T\}\) has finite \(\tau\)-measure if and only if \(c>0\), the transverse
factor is unchanged, and the chart distances are untouched. The map
\(W_c\psi=e^{c\tau/2}\psi\) is unitary from \(L^2(\mu_c)\) onto \(L^2(\mu_0)\), and the
family conjugates as
\[
W_c\,G_{n,j,\lambda}\,W_c^{-1}
=(E+\lambda-\tfrac c2)\,B^{n}\,(D-\tfrac c2)^{m};
\]
the \(\mu_c\)-adjoint anti-involution is \(E^{\dagger_c}=-E-2-c\), \(B^{\dagger_c}=B\),
\(D^{\dagger_c}=-D-c\). Consequently, for \(c\neq0\) no value of \(\lambda\) makes the
original family symmetric for odd \(m\) or skew-symmetric for even \(m\), and the
recorded symmetric value \(\lambda=n+1\) is rigid to \(c=0\). A symmetric replacement
exists at every \(c\): the shifted member
\[
\widetilde G_{n,j}=(E+n+1+\tfrac c2)\,B^{n}\,(D+\tfrac c2)^{m}
\]
is symmetric for odd \(m\), skew-symmetric for even \(m\), and obeys
\(W_c\widetilde G_{n,j}W_c^{-1}=G_{n,j,n+1}\), so its defect spaces are the unitary
images of the recorded ones. Fibrewise, the defect equation
\(G_{n,j,\lambda}^{\dagger_c}\psi=\mu\psi\) with \(\mu=\pm\mathrm i\) reduces under
\(W_c\) to the recorded fibre ODE with the label shift
\(-\mathrm i\sigma\mapsto\tfrac c2-\mathrm i\sigma\):
\[
\bar q_c=4^{n}(-1)^{n}s^{n}\,(\tfrac c2-\mathrm i\sigma)^{m}\,\mathrm e^{2nt},
\qquad
\nu_c=\frac{\mu}{4^{n}(-1)^{n}s^{n}(\tfrac c2-\mathrm i\sigma)^{m}} .
\]
The number \(\nu_c\) is non-real when \(c\neq0\) and \(\sigma\neq0\); its modulus is
invariant under \(\sigma\mapsto-\sigma\) and its real part changes sign, so the
surviving labels for \(\mu=+\mathrm i\) and \(\mu=-\mathrm i\) remain complementary
sets of positive measure in \((s,\sigma)\). By the isometry, the squared fibre norm is
the recorded \(x=\mathrm e^{-2t}\) integral with \(\lambda\mapsto\lambda-\tfrac c2\)
and \(\nu\mapsto\operatorname{Re}\nu_c\),
\[
\int_0^\infty x^{\lambda-c/2-2}\,
e^{-(\operatorname{Re}\nu_c/n)\,x^{n}}\,\mathrm dx ,
\]
which converges if and only if \(\operatorname{Re}\nu_c>0\) and \(\lambda>1+c/2\), with
closed form
\[
w_c=\frac1n\Bigl(\frac{n}{\operatorname{Re}\nu_c}\Bigr)^{p_c/n}
\Gamma\bigl(p_c/n\bigr),
\qquad
p_c=\lambda-1-\tfrac c2 .
\]
The weight has a simple \(\Gamma\)-pole at the borderline \(\lambda=1+c/2\), where the
integral diverges logarithmically, and for \(p_c=n\), i.e. \(\lambda=n+1+c/2\), it
equals \(1/\operatorname{Re}\nu_c\) for every \(c\); at \(c=0\) the threshold and the
weight reduce to the recorded ones. For \(n\ge1\) and \(c\neq0\) the defect equation
has \(L^2(\mu_c)\) solutions exactly at \(\lambda>1+c/2\), for both parities of \(m\),
so at \(\lambda=n+1\) the defect spaces are infinite-dimensional for \(c<2n\) and
trivial for \(c\ge2n\); at \(c=0\) the statement reduces to the recorded dichotomy,
\((\infty,\infty)\) for odd \(m\) when \(\lambda>1\) and \((0,0)\) otherwise. At even
\(m\) the deformation changes that dichotomy: the defect spaces are trivial for every
\(\lambda\) at \(c=0\) and infinite-dimensional exactly at \(\lambda>1+c/2\) for
\(c\neq0\). The line \(\lambda=1+c/2\) and the half-collar finiteness line \(c=0\) are
independent: finite \(\tau\)-measure at \(c>0\) coexists with trivial defect spaces at
\(\lambda\le1+c/2\), and for \(c<0\) the criterion is unchanged in form. These are
exact operator identities and exact fibre integrability checks on this chart family
only, with \(c\neq0\) a comparison datum; they decide no gauge as matrix-derived, they
leave the choice of \(\kappa\) open, and they do not close Problem~A.
```

Closer occurs exactly once (scoped, per contiguous block); no other status/priority/
completion wording; κ-blind; no withdrawn forms (`W#`, `W\#`, `CWC`, "even in sigma",
"even in \sigma", "theta even in sigma" - all scanned at count 0 in every artifact); no
new spacetime input - the deformation is a measure on the recorded chart, the metric is
untouched and stays emergent.

**Integrator pins (re-hash at splice time, abort on drift):** PRE live
`chapters/appH-microscopic-proofs.tex` = `825d838a19ac7c6379bf7686568174e2679ea7fc` /
1,010,337 B; splice `insert-r1.tex` = `d2b954191371fea83779f89c688eaa5b1748353a` /
4,163 B (CRLF=72, bare LF 0) before the unique two-line anchor at byte 68009
(PRE line 467) - never the bare heading (9 occurrences); expected POST =
`pre[:68009]+ins+pre[68009:]` = `e87a4ea2ce6bd9ef73ea8584b54c94afa5001187` / 1,014,500 B
= `appH-spliced-r1.tex` on disk; closer `do not close Problem~A.` 10 -> 11; payload at
POST lines 467-538, anchor POST line 539; then `python scripts/build_check.py`
(expect 485 pages, 0 Overfull >2pt, 0 undefined - the cert below already guarantees the
manuscript-side result) and leave uncommitted.

## Verification scripts

All under `proposals/159-a-finite-measure-collar-weyl-classification/`:

- `verify_159_r1.py` (mathematics; sympy/numpy, 150 checks, 15 injected controls:
  recorded-input reproductions, G/B blocks, rigidity, shifted member, fibre ODE at
  \(c\ne0\) (C1), norm integral + \(\Gamma\)-pole + log law (D), numerical LC/LP grid
  classification with off-default sectors and counterexample teeth (E), finiteness (F),
  adjoint IBP (G), \(\nu_c\) analyticity (H), plus mutants proving each check non-vacuous).
- `verify_159_r1.out` / `rerun_r1.out` (pinned stdout, byte-identical on rerun).
- `make_payload_r1.py` (generator; all guards + pins described below; three-stage
  write-free pin bootstrapping, then writes the three artifacts).
- `patch_pins_r1.py` (documented one-shot filler of the SOURCE pin block - the bash
  heredoc route corrupted backslashes, so the pin table was pasted by a Write-tool
  script; the OUT pins were pasted by a hash-only string replacement; both recorded here).
- `demo_wrongpin_r1.py` (wrong-pre-pin abort: rc=1, `ABORT: wrong-pre-pin`, zero
  artifact writes, folder digest unchanged; plus byte-exact generator idempotence).
- `cert_r1.out` (out-of-repo compile certificate, this researcher's run).

**Reproduction pack** (run from the repo root; expected invariants):

1. `python -I proposals/159-a-finite-measure-collar-weyl-classification/verify_159_r1.py`
   -> `checks passed: 150/150`, `FIRED=15/15`, `VERIFY-159-R1 ALL OK`, rc 0; stdout
   byte-identical to `verify_159_r1.out`.
2. `python -I proposals/159-a-finite-measure-collar-weyl-classification/make_payload_r1.py`
   -> `PRE 825d838a… 1010337 B; ANCHOR unique at byte 68009 (PRE line 467); BARE 9;
   CLOSER 10`; `payload guards: CLEAN`; 24 kit `CTRL-FIRED` lines (bom … token-count:\\mu);
   6 withdrawn + 5 status-word + closer-count + escape-survival own controls
   (`own injected controls FIRED=13/13`); `SRC 560b0f6f… 4090 B LF; inlines 73 max-body
   48 B`; `INS d2b95419… 4163 B CRLF=72 bareLF=0`; `POST e87a4ea2… 1014500 B; closer
   10 -> 11`; `VERIFY-159-R1-PAYLOAD ALL OK`, rc 0.
3. `python -I proposals/159-a-finite-measure-collar-weyl-classification/demo_wrongpin_r1.py`
   -> `DEMO-WRONGPIN-R1 OK`, `DEMO-IDEMPOTENT-R1 OK: … folder digest <D> unchanged`,
   `DEMO-159-R1 ALL OK`, rc 0. The digest digits depend on the folder listing (they
   changed when this proposal document was added), so the invariant is the demo's
   internal equality: the printed digest equals the one computed before the mutated
   run, i.e. the abort and the rerun leave the folder byte-identical; do not pin
   digits. Digest excludes `__pycache__` and the temp mutant.
   `DEMO-159-R1 ALL OK`, rc 0. (Folder digest excludes `__pycache__`.)
4. `python -I scripts/payload_kit.py cert <dir-outside-repo> chapters/appH-microscopic-proofs.tex=proposals/159-a-finite-measure-collar-weyl-classification/appH-spliced-r1.tex`
   -> `rc=[0, 0, 0, 0]`, `undefined citations: 0`, `Overfull hbox: total 0, > 2.0pt 0,
   max 0.000pt`, `Output written: 485 pages, 3527662 bytes`, `CERT PASS`
   (this run's `cert_r1.out`: 485 pages, 3,527,662 B - matches the item-158 baseline).

**Pin table (sha1 / bytes):**

| artifact | sha1 | B |
|---|---|---|
| `payload_src_r1.tex` (LF, ASCII, no BOM) | `560b0f6fb54e9a747261b490699356616ef40ee3` | 4,090 |
| `insert-r1.tex` (CRLF=72, bareLF=0) | `d2b954191371fea83779f89c688eaa5b1748353a` | 4,163 |
| `appH-spliced-r1.tex` | `e87a4ea2ce6bd9ef73ea8584b54c94afa5001187` | 1,014,500 |
| live PRE `chapters/appH-microscopic-proofs.tex` | `825d838a19ac7c6379bf7686568174e2679ea7fc` | 1,010,337 |
| `verify_159_r1.py` | `5cfbe74a5c8940cc740055ecfaf3c35ccae97d04` | 26,211 |
| `verify_159_r1.out` = `rerun_r1.out` | `5d975b4e6f4668f542da64b88e47b8bcd60fb84d` | 59 |
| `make_payload_r1.py` | `f7d8e6ba972ad8da633ad43ac7fb1ca26ade6a58` | 15,161 |
| `demo_wrongpin_r1.py` | `78a6228ca4fda310c6bbb66aa8344634d4a17d84` | 2,915 |
| `patch_pins_r1.py` | `3e68b8b263eb0edfa8ff203b80fc4b6ebc6a8279` | 2,183 |
| `cert_r1.out` | `f3f0ed68cb5bf14d34372529df661d37f6faf388` | 654 |

Payload token counts (kit `(?![A-Za-z])` rule; pinned in the generator): `\mu` 11,
`\tau` 6, `\lambda` 19, `\sigma` 8, `\nu` 8, `\psi` 4, `\Gamma` 2, `\kappa` 1,
`\dagger` 4, `\infty` 3, `\tfrac` 9, `\operatorname` 5, `\widetilde` 2, `\mathrm` 10,
`\pm` 1, `\neq` 6; backslash total 291. Hygiene re-counts: 6 `\[`/6 `\]`; 73 inline
bodies, max 48 B (`-\mathrm i\sigma\mapsto\tfrac c2-\mathrm i\sigma`) <= 53; per-line
`\( \)` balance holds; closer once; withdrawn forms 0.

## Decisions Taken

- **B2 rigidity over "original family symmetric at shifted \(\lambda\)".** The initial
  plan hoped the original family stays symmetric after the density deformation; the
  consistency equations have no solution at \(c\ne0\). Rather than drop symmetry, the
  package keeps the original family's rigidity as a theorem and introduces the shifted
  member - preserving positive derivation content. Rejected: silently redefining the
  family at \(c\ne0\) (would hide the rigidity).
- **\(\rho_c\) formula sidestep.** Earlier notes carried conflicting
  \(\rho_c=\ell^{-2}r^{-2\pm c}\) forms; the payload states the deformation only in chart
  coordinates (\(d\mu_c=e^{c\tau}d\mu_0\)), which is exactly what the computation uses
  and avoids an unsourced formula (rule 7). Rejected: printing either \(r\)-power.
- **Weight \(1/\operatorname{Re}\nu_c\), not \(1/|\nu_c|\).** \(\nu_c\) is complex at
  \(c\ne0\); the Euler-integral convergence and the closed form depend on \(\operatorname{Re}\nu_c>0\)
  (verified with positive-real-argument checks). The earlier draft note \(1/|\nu_c|\) was
  wrong and is not used.
- **Recorded \(s^n\) convention.** The script initially recorded \(\nu\) with \(s^m\);
  the record uses \(s^n\) in both \(\bar q\) and \(\nu\); fixed in `nu_c_of` and the H2
  helper (visible as the E1/E3 sector-search widening: with \(s^n\) the \(s\)-flip is
  irrelevant for even \(n\), so complementarity checks use the always-valid \(\mu\)- and
  \(\sigma\)-flips).
- **τ-measure scoping.** The full collar measure is infinite for every \(c\) (transverse
  \(\mathbb R^2\)); the payload asserts only half-collar \(\tau\)-finiteness and the
  independence headline, never a "finite-measure background" claim. The bounded negative
  with its hypothesis list is recorded in this file, not asserted as closure.
- **Deficiency vocabulary without literature import.** No Reed-Simon/Pimsner-Voiculescu/
  Azumaya/'t Hooft/horizon-AdS2 attributions anywhere in the payload (rule 7); the
  classification is stated in the record's own terms.
- **Mechanical:** pins bootstrapped in three write-free stages via the generator's own
  computed-pin prints (wrong-pin abort demonstrated separately); bash heredocs abandoned
  for backslash-bearing content after the item-144-class corruption observed this session
  (files now written only via the Write tool or backslash-free patches); `rerun_r1.out`
  kept as reproduction evidence; `\neq` (not `\ne`) pinned since the payload spells
  `\neq`; token pins use the kit's `(?![A-Za-z])` counting rule so generator and kit
  agree by construction.

## Milestone assessment

Routine. No milestone trigger: no critical-path step is derived, no missing link closed
without new input - \(c\ne0\) is a comparison datum and the defect data are provably
\(c\)-independent up to unitary equivalence. The package adds an exact classification
edge for Problem A and one new phenomenon (even-\(m\) effect at \(c\ne0\)).

## Status-label recommendation

Current critical-path set re-derived from the ledger (appH Problem A) and Chapter 17:
A, B, C, D1, E, F, G-derived, N at full-GR scope (unchanged from the 158 review cycle;
no discrepancy seen). **All affected labels unchanged:** Problem A remains
`Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion:
PROGRAMME CONDITIONAL.` No label edit is proposed anywhere.

## Author decision needed

None.

## Remaining open step

Closing Problem A still requires the error-controlled matrix-side identification recorded
in the "Missing step." paragraph (the inclusion generated by \(K_0\) / \([\hat X,\Phi]\)
with \(H_D\) or \(U_{\rm ent}\), for the general non-quadratic matrix model). This package
changes no part of that: within its hypotheses (recorded chart family, exponential
\(\tau\)-deformations) the selection output is \(c\)-independent and no finite total
measure exists, so no boundary/trace data revive there. Next derivation-first targets
recorded in the avenue list above: (a1) transverse confining deformations on the same
chart (finite total measure; threshold law expected to move into transverse labels);
(b1) consumption of the \(\sigma\)-translation threshold structure by the Problem N
label-refinement edge (upstream gating per review-158 ranking).

## Special instructions for the gatekeeper

- Scope limits: the payload asserts ONLY what is listed here; \(c\ne0\) is a comparison
  datum; no matrix-derived, selection, gauge or \(\kappa\) claim; nothing about problems
  other than an A edge; the metric is not deformed. Do not read the paragraph title's
  "Weyl" as a literature claim.
- Re-check by re-derivation (highest value): B2b rigidity; \(W_c\widetilde GW_c^{-1}=
  G_{n,j,n+1}\); the label shift sign (\(-i\sigma\mapsto\tfrac c2-i\sigma\)); the
  \(\lambda>1+c/2\) threshold (test both \(c\) signs and an even-\(m\) sector at
  \(\lambda\) just above and below the line); the \(1/\operatorname{Re}\nu_c\) weight at
  \(p_c=n\); complementarity via \(\sigma\)-flip for even \(n\) (where the \(s\)-flip is
  vacuous).
- Benign comment sloppiness in `verify_159_r1.py` (corrected nowhere needed, disclosed):
  the header line ~21 writes \(e^{2nt}\) inside \(\nu\)'s definition (it belongs only to
  \(\bar q\)); the `l2_finite` docstring says "x = e^{-2 tau}" where the correct picture
  is \(x=e^{-2t}\) after \(W_c\) with \(\lambda\mapsto\lambda-c/2\). Both are comments;
  the executed functions match the record (C1 verifies the ODE solution directly; E-checks
  use the gates explicitly).
- Max-inline and byte claims were re-counted post-write (73 bodies, 48 B max, 6/6
  displays, closer 1, withdrawn 0); re-count on the spliced file, not the draft.
- `scripts/__pycache__/*.pyc` may gain a `payload_kit` entry from the spec-import (git-
  ignored; pre-existing mechanism from item 158).
- Must NOT be asserted from this package: closure/advancement of A beyond the edge;
  finiteness of any full measure here; any matrix-naturalness of \(c\ne0\); any
  deficiency-index change of the *symmetric* operator (the shifted member is unitarily
  the recorded one - the even-\(m\) statement concerns the defect equation of the
  *recorded skew* family's formal defect problem at \(c\ne0\), i.e. solvability of
  \(G^{\dagger_c}\psi=\mu\psi\) in \(L^2(\mu_c)\), exactly as phrased in the payload).
- No files outside `proposals/159-a-finite-measure-collar-weyl-classification/` were
  created or modified by this researcher (live tree re-hashed identical after all runs).
