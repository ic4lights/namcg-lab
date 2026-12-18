# Proposal 229-f-h2-b2-gauge-invariant-completion, round 2

Addresses `review-r1.md` (sha1 `c67cb7890c1d7ec4bf95dbd77cd3a2e298d81488`, 19,595 B;
verdict REJECT | MILESTONE: none | FLAGS: RESEARCHER-DECISION | PROGRESS: first | OPEN: 1/1).
All r1 artifacts are frozen byte-identical (pins in "Verification scripts").
Every positive claim below is PROGRAMME-CONDITIONAL per ch17 L671-676 (verbatim in
"Target and status"): a derivation of F that still invokes `ass:dictionary` is DERIVED
only after Problem A is. Spacetime and the metric stay emergent; no AV-4/given-metric
route is used or proposed.

## Result

Round 2 executes the gatekeeper-recommended RESEARCHER-DECISION option (c): the actual
gauge-fixed computation within the item-228 H2-relaxed class (review-r1 relaxation 1),
followed by the Part-B-scoped record. The computation is completed for the MATTER
channel; the ghost/gauge-condition/measure sector is computed at background level only
and is explicitly recorded as an unresolved input (F2 disposition). All results are
machine-checked (`verify229_r2.py`, n=2,3, `SUMMARY pass=44 fail=0 controls_fired=12`,
exit 0, byte-identical on re-run).

1. **Reality convention (new, FP1a/b).** The established gauge law (P-i)
   \(A_\mu\to UA_\mu U^\dagger-\mathrm i(\partial_\mu U)U^\dagger\), \(U=e^{i\alpha}\),
   \(\alpha\) Hermitian, has infinitesimal form
   \(\delta A=\partial\alpha+\mathrm i[\alpha,A]\). This preserves Hermitian \(A\)
   (FP1a) and does NOT preserve anti-Hermitian \(A\): for anti-Hermitian \(A\),
   \(\delta A\) is neither Hermitian nor anti-Hermitian — \([\alpha,A_{\rm ah}]\) is
   Hermitian, so \(\mathrm i[\alpha,A_{\rm ah}]\) is anti-Hermitian and the Hermitian
   part of \(\delta A\) is exactly \(\partial\alpha\neq0\) (FP1b). Consistency with the
   manuscript was verified this round: ch03 \(D_\mu\Phi=\partial_\mu\Phi-\mathrm
   iA_\mu\Phi\) (L216) with \(\Phi\mapsto\Omega\Phi\) (the internal sector \(\Lambda=\mathbb 1\) of eq:Phi-transform, this class's gauge symmetry) forces
   \(A\to\Omega A\Omega^\dagger-\mathrm i(\partial\Omega)\Omega^\dagger\)= P-i; no
   discrepancy. For the compact \(\mathrm U(n)\) reading — the manuscript's own
   assumption in its compact-U(4) branch, "Assume \(A_\mu\) is a Hermitian
   \(U(4)\) connection" (appH L4813) — the connection fluctuation \(a\) is therefore
   **Hermitian** (\(n^2\) real per slot), not the general complex \(a=X+\mathrm iY\)
   (\(2n^2\) real) used by item-228/verify229_r1. Both readings are computed; the
   discrepancy is recorded, not silently resolved.

2. **The \(B_2\) vertex couples to the Goldstone block only (new, FP2a-d).** For
   Hermitian \(a\): \(\operatorname{Im}\operatorname{Tr}(aH)=0\), hence
   \(B_2=2\,ds\,\operatorname{Im}\operatorname{Tr}(aP)=2\,ds\,\operatorname{Im}\operatorname{Tr}(aK)\)
   — the cross-derivative vertex couples only to the anti-Hermitian (Goldstone) block
   \(K\) of \(P=H+K\), and vanishes identically on the slice \(K=0\). The coupling is
   genuine, not vacuous (FP2c). This corroborates, at the level of the item-228
   dynamical-\(a\) class, ch05 L255-257 ("The internal connection \(A_\mu\) mixes only
   with the anti-Hermitian part of \(\delta\Phi\)...") and appH L4830-4831 ("Thus the
   derivative mixing is between \(Y\) and \(A_\mu\), not \(H\) and \(A_\mu\).").

3. **Matter-channel gauge-fixed \((d\sigma)^2\) content (new, FP3a-c/FP4a-c).** The
   \(B_2^2\) channel — the only carrier of the new \(\LUV^2(d\sigma)^2\) content in the
   matter sector within the class (proposal-r1 Part B, established; discharges item-228 review-r2 finding 2 within the class) — has endomorphism
   \(-(ds^2/r^2)\operatorname{Tr}(K^\dagger K)\) (K block only) for Hermitian \(a\),
   which vanishes identically on the \(K=0\) slice: **\(\delta W_{\rm gf}=0\), complete
   cancellation**. For the complexified reading the channel is
   \(-(ds^2/r^2)\operatorname{Tr}(P^\dagger P)=-(ds^2/r^2)(\operatorname{Tr}(H^2)+\operatorname{Tr}(K^\dagger K))\)
   (no cross term, FP4c) and the slice keeps only the Hermitian half:
   **\(\delta W_{\rm gf}=\tfrac12\,\delta W_{\rm slice}\)**. Corollary (conditional on
   the recorded endomorphism-linear mechanism input): even off-slice, the Hermitian
   reading gives half the r1 coefficient, since the endomorphism lives on \(n^2=16\)
   (K) components, not \(2n^2=32\).

4. **The r1 survival claim is false in both conventions (F1 confirmed; CTRL-4).**
   \(\delta W_{\rm gf}\in\{0,\ \tfrac12\delta W_{\rm slice}\}\) — never the unchanged
   slice value. Item-228 C-u "resolved NEITHER way" STANDS at the full-FP level: what
   round 2 determines is the matter channel only. The full gauge-fixed determinant's
   \((\partial\sigma)^2\) content remains an unresolved input (F2), exactly as the
   manuscript's own compact-U(4) branch records for the same sectors (appH
   L4839-4843: the \(A_\mu\) and ghost determinants "are therefore not Laplace-type
   heat-kernel sectors; their regulated local contributions are not evaluated here").

5. **F2 disposition (honest replacement for the tautological E5).** At the background
   the ghost operator is \(M_{\rm gh}=\mathrm ir\cdot\mathbb 1\): field- and
   \(ds\)-independent (FP5a), norm-scaling \(\operatorname{Tr}(M_{\rm gh}^\dagger
   M_{\rm gh})=r^2\operatorname{Tr}(\alpha^\dagger\alpha)\), invertible for
   \(r\neq0\), \(\det=r^{n^2}\) up to phase (FP5b), \(\ln r\) derivative-free (FP5c),
   orbit direction \(\delta P=\mathrm ir\alpha\) anti-Hermitian and spanning K (FP5d).
   The full gauge-fixed determinant's \((\partial\sigma)^2\) content is NOT computed
   and NOT claimed anywhere in this proposal.

6. **F3 wording fix (complete).** The orbit tangent
   \(v_g=(P,dP,a)=(\mathrm ir\alpha,\ \mathrm ir\partial\alpha,\ \partial\alpha)\) is
   NOT an off-shell kernel vector of \(S_2\):
   \[
     S_2(v_g)=2\,ds\,r\,\operatorname{Tr}(\alpha\,\partial\alpha)\neq0
   \]
   as a form — reproducing the review-r1 F3 formula and its test value
   \(\tfrac{28}{15}\operatorname{Tr}(\alpha\beta)\) at \(r=7/3\), \(ds=2/5\) via two
   independent machine-checked routes plus numeric evaluation (F3a-i, F3a-ii, F3b).
   The honest E4 content stands as the review states it: trivial stabilizer, nonzero
   orbit direction, gauge-fixed set unspecified. The first r2 draft's \(B_1\) formula
   was wrong; the corrected \(B_1=-\mathrm ir\,\operatorname{Tr}(dP^\dagger a-a^\dagger
   dP)\) (the degree-2 extraction of \(\operatorname{Tr}(W^\dagger W)\); hand-equivalent
   to the r1-A4-verified Frobenius form \(2r[\langle dU,Y\rangle-\langle dW,X\rangle]\))
   is now guarded by CTRL-6.

**No payload this round** (adjudication and reasons in "Decisions Taken", item 3).
No status, priority or completion label is changed anywhere; Problem F remains
OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. Nothing here closes item-228 C-u,
Problem F, Problem D, or any part of the Missing step beyond the slice-gauge-condition,
orbit-count and matter-determinant parts recorded in R8.

## Target and status

- **Problem:** F, problem-ledger appendix. Current status verbatim (appH L4556-4558):
  "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL." plus
  "Reduced-scope result: treating \(G_{\mathrm{eff}}\) as an input leaves F OPEN and
  does not satisfy the matrix-derived criterion." Unchanged by this round.
- **Original target / Missing step verbatim** (appH L4565-4572): "Specify the
  gauge-fixed fluctuation, Goldstone, diffeomorphism-ghost, and local-Lorentz-ghost
  operators and weights; per-sector proper-time limits; massive threshold functions if
  masses are resummed; the continuation; and the finite-counterterm scheme. Then
  evaluate the weighted \(a_1\) and curvature-linear \(a_2\) contributions in that
  scheme. Until this is completed, Problem~F remains open, and the asserted
  \(N_{\mathrm{eff}}=+2\) count does not close it."
- **A-gating verbatim** (ch17 L671-676): "Problems~A and~E are not placed in this
  sequence. Each removes a premise (Assumption~\ref{ass:dictionary} and
  Assumption~\ref{ass:lorentzian}) that several items above use, so either may be
  attacked at any point. A derivation of B or F that still invokes
  Assumption~\ref{ass:dictionary} is DERIVED only after Problem~A is."
- **Dependencies:** the item-228 H2-relaxed class (exact hypothesis class:
  item-228 proposal-r2.md L240-262: dynamical algebraic auxiliary \(a_\mu\),
  pure-trace background \(\bar\Phi=(v+\sigma)I\), \(\bar A=0\), flat scaffold per
  `ass:aux-metric`, quadratic order, one loop, proper-time regulator, recorded
  endomorphism-linear \(\LUV^2\) mechanism taken as given); avenue-1 success criterion
  (item-228 proposal-r2.md L280-283): prove or disprove that \(\delta W\) survives a
  gauge-covariant elimination; the Part-B (proposal-r1) established facts and the
  review-r1 "Scope of what is established" list (cited by label in R8, not re-proved).
- **This round's classification against the avenue-1 criterion:** the matter-channel
  part is DECIDED — survival is DISPROVED in both reality conventions (a bounded
  no-go, rule 6, exact hypothesis class in R8); the full-FP question (including the
  ghost/measure sector the Missing step names) remains OPEN. PROGRAMME-CONDITIONAL
  throughout. No DERIVED claim is made for Problem F.

## Source reading

**Digest + targeted reads.** Digest status: per the standing memory note,
`make_digest --check` is vacuous on this permanently-dirty tree; every manuscript pin
below was re-hashed this round instead. No unreadable files. All r1 artifacts frozen
(verified byte-identical this round; pins table in "Verification scripts").

Read in full or in the quoted ranges this round:

- `review-r1.md` (full, 78 lines) — governing verdict; disposition; corrected snippet;
  relaxation ranking.
- `proposal-r1.md`, `verify229_r1.py` (frozen; setup L60-180, A4 L239-251, numeric
  seeds L188-237) — conventions, \(B_1\) Frobenius form, seeds 229/971.
- item-228 `proposal-r2.md` L240-375 (read in r1; pins unchanged): hypothesis class,
  avenue-1 criterion, payload anchor, C-r/C-s/C-t/C-u labels.
- appH (pin `969868f3808857c3351b1ffa0e6d761311bc0b44`, 1,353,883 B = the r1 PRE pin):
  L4556-4572 (Problem F status + Missing step verbatim); L4590-4637 (H2-fixed
  limitations; "Gauge-group dependence of the scalar block (conditional; not
  closure)": U(4) "defines a different compact-symmetry model", \(16-\dim
  G_{\mathrm{int}}=0\), \(K=0\) slice with field-independent Jacobian at the vacuum,
  "The discrepancy with the \(\mathrm{SO}(3,1)\) assumption is recorded, not
  resolved."); L4805-4876 ("Conditional gauge-fixed Hermitian block in the compact
  \(U(4)\) branch (not closure)": Hermitian-\(A_\mu\) assumption L4813;
  \(\Phi=vI+H+\mathrm iY\); Y–\(A_\mu\) derivative mixing L4830-4831; FP operator
  \(\mathbb I_{16}\) and complex ghost pair weight \(w=-2\) L4834-4838; \(A_\mu\)/ghost
  determinants not evaluated L4839-4843; H-block coefficients); L5075-5104 (verified
  the item-228 payload is NOT integrated: "Problems~B, C, D and~F remain open." at
  L5098 is pre-existing text, also occurring at L5263). L4927-5045 (recorded
  mechanism) read in r1; pin unchanged.
- ch03 (pin `97f4fd9c3ea626606767870ccb8d7a672147d0ac`): L215-216 (eq:Dmu-Phi),
  L276-297 (eq:Phi-transform, eq:split-preview) — convention-consistency check for
  P-i (result: consistent; R1).
- ch05 (pin `eec2510729985aae7fc48614a434c466c6b485a9`): L252-260 (the
  anti-Hermitian-part mixing sentence, verbatim above).
- ch17 (pin `76e2d8bfbb938631eae3295fa3caef30097e6e34`): L666-679 (A-gating verbatim).
- Grep sweeps: no "Schur complement"/"dynamical auxiliary" item-228 content in appH
  (confirms item-228 unmerged); no manuscript text asserting \(\delta W\) survival
  (the r1 payload was never integrated).

Not read this round (cited from r1 records only, pins unchanged): item-228
`review-r2.md` findings beyond finding 2 (the Part-B discharge target); r1's
Section E5 output (superseded by FP5 in r2).

## Research and reasoning

### R0. Class, conventions, and the degree-2 identity (cited, not re-proved)

Within the item-228 class: \(\Phi=(v+\sigma)I+P\), \(\bar\Phi=(v+\sigma)I\),
\(r=v+\sigma\), \(A_\mu=a_\mu\) (\(\bar A=0\)), one Lorentz slot with
\(ds_\mu=\partial_\mu\sigma\) (one slot's component written \(ds\)), and
\(W_\mu=D_\mu\Phi=ds\,I+dP-\mathrm ir\,a-\mathrm ia\,P\). The degree-2 part of
\(\operatorname{Tr}(W^\dagger W)\) in \((P,dP,a)\) is the r1 A0-A4 verified identity
(cited):
\[
  S_2=r^2\operatorname{Tr}(a^\dagger a)+B_1+B_2+\operatorname{Tr}(dP^\dagger dP),
  \qquad
  B_1=-\mathrm ir\,\operatorname{Tr}(dP^\dagger a-a^\dagger dP),
  \qquad
  B_2=2\,ds\,\operatorname{Im}\operatorname{Tr}(aP).
\]
Equivalence of \(B_1\) with the r1-A4 Frobenius closed form
\(2r[\langle dU,Y\rangle-\langle dW,X\rangle]\) under \(a=X+\mathrm iY\),
\(P=U+iW\) (all-real components, \(\langle A,B\rangle=\sum A_{ij}B_{ij}\)):
\(\operatorname{Tr}(A^\dagger B)=\langle A,B\rangle\) with the symmetry of the
pairing makes the \(\langle dU,X\rangle\)-, \(\langle dW,Y\rangle\)-type terms cancel
and leaves \(-\mathrm ir\cdot 2\mathrm i[\langle dU,Y\rangle-\langle dW,X\rangle]
=2r[\langle dU,Y\rangle-\langle dW,X\rangle]\) (hand algebra; the machine check of
F3a-ii validates the \(-\mathrm ir\operatorname{Tr}(\cdot)\) form against the
convention-free route (i) below).

### R1. Reality convention (FP1a/b; established)

From \(A\to UAU^\dagger-\mathrm i(\partial U)U^\dagger\) with \(U=1+\mathrm i\alpha\):
\(\delta A=\partial\alpha+\mathrm i[\alpha,A]\). Reality table for
\(\alpha,\ dal\) Hermitian:

- \(\alpha,A\) Hermitian: \([\alpha,A]^\dagger=-[\alpha,A]\), so \([\alpha,A]\) is anti-Hermitian and
  \(\mathrm i[\alpha,A]\) is Hermitian; \(\delta A\) Hermitian (FP1a).
- \(\alpha\) Hermitian, \(A\) anti-Hermitian: \([\alpha,A]^\dagger=[\alpha,A]\) is
  Hermitian, so \(\mathrm i[\alpha,A]\) is anti-Hermitian; the Hermitian part of
  \(\delta A\) is exactly \(\partial\alpha\neq0\), so \(\delta A\) is neither (FP1b):
  the anti-Hermitian reality is NOT gauge-stable.

Manuscript consistency (checked this round): ch03 \(D_\mu\Phi=\partial_\mu\Phi-\mathrm
iA_\mu\Phi\) with \(\Phi\mapsto\Omega\Phi\) (the internal sector \(\Lambda=\mathbb 1\), this class's gauge symmetry) requires
\(A\to\Omega A\Omega^\dagger-\mathrm i(\partial\Omega)\Omega^\dagger\) (substitute and
solve; the sign was re-derived from scratch this round after an initial mis-derivation
— the law is P-i as established, no discrepancy). The compact-U(4) branch assumes
Hermitian \(A_\mu\) (appH L4813), consistent with FP1's stable reality. Discrepancy
recorded: item-228/verify229_r1 computed with general complex \(a=X+\mathrm iY\)
(\(2n^2\) real) — the complexified reading; both readings are computed in r2 and the
results are reported for each.

### R2. Fluctuation split, orbit, and \(\sigma\)-inertness (established)

\(P=H+K\), \(H=(P+P^\dagger)/2\) Hermitian, \(K=(P-P^\dagger)/2\) anti-Hermitian
(ch05 L256 context; appH L4577-4582, L4815 with \(\Phi=vI+H+\mathrm iY\), \(K=\mathrm
iY\)); \(\operatorname{Tr}(P^\dagger P)=\operatorname{Tr}(H^2)+\operatorname{Tr}(K^\dagger
K)\), no cross term (FP4c, machine). Orbit of the background under
\(\Phi\mapsto e^{i\alpha}\Phi\): \(\delta P=\mathrm ir\alpha\) (anti-Hermitian: spans
the whole K block for \(\mathrm U(n)\), FP5d; \(16\) of \(32\) real \(\phi\)
components at \(n=4\), matching review-r1 F1's count and appH L4624-4627
(the number of anti-Hermitian directions not tangent to the orbit is
\(16-\dim G_{\mathrm{int}}\); "for \(\mathrm{U}(4)\) this is zero"); \(\delta a=\partial\alpha\) (Hermitian). At linear order the orbit is
purely anti-Hermitian, so the real trace direction \(\sigma\) is gauge-inert and the
slice \(K=0\) (appH L4628: "the linearized gauge condition \(K=0\) has a
field-independent Jacobian at the vacuum") preserves \(\sigma\) as a physical
fluctuation (R-k). The nonlinear orbit curve \(rU_t\) mixes at higher degree
(review-r1 F3 note; not re-derived here — R-i).

### R3. The \(B_2\) coupling (FP2a-d; established)

For Hermitian \(a,H\): \(\operatorname{Tr}(aH)\) is real
(\((\operatorname{Tr}(aH))^\ast=\operatorname{Tr}(Ha)=\operatorname{Tr}(aH)\)), so
\(\operatorname{Im}\operatorname{Tr}(aH)=0\) (FP2a). For Hermitian \(a\), K\):
\(\operatorname{Tr}(aK)\) is purely imaginary
(\((\operatorname{Tr}(aK))^\ast=\operatorname{Tr}(Ka)=-\operatorname{Tr}(aK)\)), so
\(\operatorname{Im}\operatorname{Tr}(aP)=\operatorname{Im}\operatorname{Tr}(aK)\)
(FP2b), nonzero as a form (FP2c), and \(B_2=2ds\operatorname{Im}\operatorname{Tr}(aK)\)
vanishes identically on \(K=0\) (FP2d). This is the dynamical-\(a\) class version of
the manuscript's own Y–\(A_\mu\) mixing statement (appH L4830-4831) and ch05 L256.

### R4. The \(B_2^2\) channel (FP3a-c; established within the class)

Isolate the source sector \(S_a=r^2\operatorname{Tr}(a^\dagger a)+\operatorname{Tr}(S a)\)
with \(S=-2\mathrm i\,ds\,K\), which is Hermitian (FP3a) and therefore pairs with
Hermitian \(a\). Minimiser \(a_\ast=\mathrm i\,ds\,K/r^2\); completing the square
(machine-checked, FP3b):
\[
  \text{residual}=-\frac{ds^2}{r^2}\operatorname{Tr}(K^\dagger K)
  \qquad\text{(K block only).}
\]
Hand check: \(r^2\operatorname{fsq}(a_\ast)=(ds^2/r^2)\operatorname{fsq}(K)\),
\(\operatorname{Tr}(Sa_\ast)=+2(ds^2/r^2)\operatorname{Tr}(K^2)
=-2(ds^2/r^2)\operatorname{fsq}(K)\) using
\(\operatorname{Tr}(K^2)=-\operatorname{fsq}(K)\) for anti-Hermitian K; sum
\(=-(ds^2/r^2)\operatorname{fsq}(K)\). For the complexified reading (item-228 C-r
channel), the source is \(J_2=\mathrm i\,ds\,P^\dagger\) and the residual is
\(-(ds^2/r^2)\operatorname{Tr}(P^\dagger P)\) over the full \(2n^2\) components
(FP3c).

### R5. Gauge-fixed content and the \(\delta W\) verdict (FP4a-c; established within
the class, conditional on the mechanism input)

On the slice \(K=0\): Hermitian reading — the channel residual is identically zero,
so the matter sector carries NO \((d\sigma)^2\) endomorphism from \(B_2\):
\(\delta W_{\rm gf}=0\) (complete cancellation; FP4a). Complexified reading — the
slice keeps \(-(ds^2/r^2)\operatorname{Tr}(H^2)\), exactly half of the full
\(-(ds^2/r^2)\operatorname{Tr}(P^\dagger P)\) (FP4b, with the no-cross split FP4c):
\(\delta W_{\rm gf}=\tfrac12\delta W_{\rm slice}\). The transfer from the endomorphism
trace to the coefficient of \((d\sigma)^2\) uses the recorded endomorphism-linear
\(\LUV^2\) mechanism (class input, appH L4927-4979), hence the conditionality. Trace
counts: complexified off-slice \(\operatorname{tr}\delta E=-(ds^2/r^2)\cdot 2n^2\)
(\(-32ds^2/r^2\) at \(n=4\): the r1 value); Hermitian off-slice
\(-\cdot n^2=-16ds^2/r^2\) (half, even before gauge fixing); on-slice: \(0\)
(Hermitian), \(-16ds^2/r^2\) (complexified). Therefore:
\(\delta W_{\rm gf}\in\{0,\ \tfrac12\delta W_{\rm slice}\}\) — the r1 sentence "Hence
\(\delta W\) survives the gauge-covariant elimination unchanged" is FALSE in both
conventions (CTRL-4 detects the survival claim as false). Item-228 C-u STANDS at the
full-FP level because the measure/ghost sector (R6) is unresolved.

**Scope limit of "complete cancellation" (do not over-read):** \(\delta W_{\rm gf}=0\)
is claimed only for (i) the matter channel, (ii) the \(B_2^2\) endomorphism — the only
carrier within the class per Part B (P-e/P-f cited: cross channel is a total
derivative with traceless \(E_{\rm cross}\); no \(b^2\) term), (iii) on the \(K=0\)
slice, (iv) within the item-228 class, (v) under the recorded mechanism input. The
\(a\)-gradient orbit direction (\(\delta a=\partial\alpha\) at \(a=0\)) is NOT fixed by
\(K=0\) alone; that sector belongs to the unresolved FP measure treatment.

### R6. Ghost/measure sector: honest background-level content (FP5a-d) and the F2
disposition

At the background (\(P=0,a=0\)) the gauge condition \(K=0\) varies as
\(\delta K=\mathrm ir\alpha\), so \(M_{\rm gh}=\mathrm ir\cdot\mathbb 1\):
field- and \(ds\)-independent (FP5a); norm-scaling by \(r\), invertible for
\(r\neq0\), \(\det M_{\rm gh}=r^{n^2}\) up to phase (FP5b); \(\partial_\sigma\ln
r=1/r\) carries no \(ds\) (FP5c). This replaces the tautological r1 E5 check
(`not orbit_Phi.has(ds)`) with content that has teeth. NOT claimed: the full
gauge-fixed determinant's \((\partial\sigma)^2\) content — the gauge condition away
from the vacuum, the Jacobian, ghost couplings to \(\sigma\) and to the fluctuations,
the weights (appH L4836-4838 records the complex ghost pair weight \(w=-2\) and the
ultralocality), and the \(a\)-gradient gauge orbit are all outside the computed
sector, exactly as appH L4839-4843 records for the compact-U(4) branch. Survival of a
nonzero term in the FULL gauge-fixed effective action therefore cannot be concluded
in either direction from round 2 (F1/F2 discipline).

### R7. F3: the orbit tangent is not an off-shell kernel vector (established)

Route (i), convention-free: scale the fluctuations by \(t\):
\(W(tv_g)=ds\,I+\mathrm tir\,\partial\alpha-\mathrm ir\,\partial\alpha-\mathrm
i(t\partial\alpha)(\mathrm tir\alpha)=ds\,I+rt^2\,\partial\alpha\,\alpha\) — the
linear terms cancel exactly on the orbit tangent — so \(S_2(v_g)=[t^2]\operatorname{Tr}
(W^\dagger W)=ds\,r\operatorname{Tr}(\partial\alpha\,\alpha+(\partial\alpha\,\alpha)^\dagger)
=2\,ds\,r\operatorname{Tr}(\alpha\,\partial\alpha)\) (F3a-i, machine).

Route (ii), decomposed form (R0): on \(v_g\),
\(r^2\operatorname{Tr}(a^\dagger a)=r^2\operatorname{fsq}(\partial\alpha)\),
\(B_1(v_g)=-\mathrm ir\operatorname{Tr}(-2\mathrm ir\,\partial\alpha^2)=-2r^2\operatorname{Tr}(\partial\alpha^2)\),
\(\operatorname{Tr}(dP^\dagger dP)=r^2\operatorname{fsq}(\partial\alpha)\): the
\(r^2\) pieces cancel pairwise, leaving only
\(B_2(v_g)=2ds\operatorname{Im}\operatorname{Tr}(\partial\alpha\cdot\mathrm ir\alpha)=2\,ds\,r\operatorname{Tr}(\alpha\,\partial\alpha)\)
(F3a-ii, machine).

Both routes equal the review-r1 F3 formula. Numeric spot-check at the review test
point (\(v=2,\sigma=1/3\Rightarrow r=7/3\); \(ds=2/5\); \(\alpha=\mathrm{diag}(1,\dots,n)\);
\(\partial\alpha=I\)): \(S_2(v_g)=(28/15)\operatorname{Tr}(\alpha)=28/5\) (\(n=2\)),
\(56/5\) (\(n=3\)), both nonzero (F3b, machine). CTRL-6 fires on the wrong \(B_1\)
form \(-\mathrm ir\operatorname{Tr}(dP^\dagger a+dPa)\) (the first-draft bug: it
misses the \(-2r^2\) cancellation and leaves spurious \(r^2\operatorname{fsq}(\partial\alpha)\)
terms). Conclusion (review-r1 F3 wording fix): "no zero modes" is misleading; the
orbit tangent is not an off-shell kernel vector of the projected degree-2 form; the
honest E4 content is trivial stabilizer + nonzero orbit direction + gauge-fixed set
unspecified; orbit flatness of the full action involves the nonlinear orbit curve and
degree-1 terms (R-i, not re-derived).

### R8. Established fragments recorded (cited by label, NOT re-proved) and the
redirected target

Per review-r1 disposition ("The established fragments above ... should be recorded in
the resubmission so genuine within-class progress survives"):

| Label | Content | Source |
|---|---|---|
| P-a, P-c, P-d | \(S_2\) Schur structure; residual = const \(-\operatorname{Tr}(J^\dagger J)/r^2\); three extractions agree | proposal-r1; review-r1 L42 |
| P-e | cross channel = total derivative; \(E_{\rm cross}\) traceless | review-r1 L43 |
| P-f | symmetric-operator argument: no \(b^2\) term (structural/toy tier); Part B discharges item-228 review-r2 finding 2 within the class | review-r1 L44 |
| P-i | gauge law uniqueness (closes item-228 review-r2 finding 1); re-verified against ch03 this round (R1) | review-r1 L45; ch03 L216, L280-283 |
| F-invar | \(F=\operatorname{Tr}(W^\dagger W)\) is exactly gauge-invariant (the parent form); this invariance does NOT descend to the degree-2 projected Schur residual (the refuted r1 mechanism; CTRL-4) | review-r1 L45 (established fragment), L33 (non-descent); verify229_r2 CTRL-4 |
| E3 | \(B_2\) gauge-variant under the U(1) shift | review-r1 L45 |
| E1/E4 | stabilizer trivial, orbit direction nonzero (wording fixed per F3, R7) | review-r1 L45, L37 |
| P-l | \(\sigma=0\), \(N_0=32\) arithmetic | review-r1 L45 |
| C-r | item-228 channel result, complexified reading (now refined: K-block/Hermitian split, FP3-FP4) | item-228 proposal-r2 |
| C-u | "resolved NEITHER way" — STANDS at full-FP level; matter channel now determined (R5), measure sector open (R6) | item-228 proposal-r2; review-r1 L49 |

All of the above remain PROGRAMME-CONDITIONAL (ch17 A-gating) and do not touch
Problem F's status.

**No-go record with hypothesis class (rule 6) and ranked open avenues.** The bounded
no-go: "the matter-channel \((\partial\sigma)^2\) \(\LUV^2\) endomorphism does not
survive the \(K=0\) gauge slice unchanged — it is \(0\) (Hermitian/compact-\(\mathrm
U(n)\) reading) or \(\tfrac12\) (complexified reading)" holds exactly within: the
item-228 H2-relaxed class; the \(K=0\) slice gauge; quadratic order; one loop; the
recorded endomorphism-linear mechanism input; the matter sector only. It does NOT
extend to: the full FP determinant (measure/ghost sector unresolved), gauges beyond
the slice, the \(a\)-gradient orbit, nonlinear (degree-\(\geq1\)) orbit effects, or
the \(\mathrm{SO}(3,1)\)-compatible construction (appH L4611-4616: \(\mathrm U(4)\) is
"a different compact-symmetry model"; L4636: discrepancy "recorded, not resolved").

Avenues that could still favour the infrared / full-GR derivation, ranked
derivation-first (author directive 2026-11-20):

1. **Complete the FP measure/ghost sector within the class** — gauge-fix the
   \(a\)-gradient orbit, compute the gauge-condition Jacobian beyond the vacuum, the
   ghost couplings to \(\sigma\) and the fluctuations, the weights (\(w=-2\) complex
   ghost pair, appH L4836-4838), and the full determinant's \((\partial\sigma)^2\)
   content. This is the only avenue that can yield positive derivation-grade data for
   the named Missing step ("gauge-fixed fluctuation, Goldstone, ... ghost, and ...
   weights" — round 2 has executed the slice-gauge-condition, orbit-count and
   matter-determinant parts). Top rank.
2. **Full-level (unprojected) Schur/residual analysis** (review-r1 relaxation 2):
   what exact gauge invariance of the parent form gives for the \(\sigma\)-dependent
   part. Clarifying; would feed avenue 1 but is not decisive alone.
3. **Integration vehicle**: when avenue 1 completes, ship ONE minimal conditional
   ledger paragraph carrying the class definition + reality convention + K-coupling +
   matter channel + measure sector + status (see "Proposed changes").
4. (Recorded at bottom, per directive — same no-go in a further class, not proposed
   while 1-2 are open): genuine kinetic term for \(a\) (review relaxation 3, changes
   the hypothesis class); H3 non-pure-trace backgrounds (relaxation 4); H4/H5
   (relaxation 5). AV-4/given-metric: excluded outright by author directive.

**Transfer to the upstream gating problem:** Problem F's completion is gated on
Problem A (`ass:dictionary` removal; ch17 L671-676). No round-2 finding discharges
A. What transfers to a future F derivation that survives the A-gating: the reality
convention (R1), the Goldstone-only coupling (R3), and the matter-channel
determination (R5) are part of the gauge-fixed specification the Missing step names
and any completed F computation must consume.

## Claim classification

| # | Claim | Class |
|---|---|---|
| R-a | \(\delta A=\partial\alpha+\mathrm i[\alpha,A]\) preserves Hermitian A; anti-Hermitian A mapped out (Hermitian part \(=\partial\alpha\)); P-i consistent with ch03 conventions | established (machine FP1a/b, n=2,3 + hand algebra) |
| R-b | For compact \(\mathrm U(n)\), \(a\) Hermitian; complexified reading recorded as the item-228/r1 convention; discrepancy recorded | established (convention analysis) + input (manuscript Hermitian-\(A_\mu\) assumption, appH L4813) |
| R-c | \(B_2\) couples to K only; vanishes on \(K=0\); non-vacuous; corroborates ch05 L256 / appH L4830-4831 | established (FP2a-d) |
| R-d | Hermitian reading: gauge-fixed matter-channel \((d\sigma)^2\) content \(=0\) on the slice ("complete cancellation") | established within class (FP3a/b, FP4a); conditional on: class hypotheses, slice as gauge choice, matter channel only, mechanism input |
| R-e | Complexified reading: \(\delta W_{\rm gf}=\tfrac12\delta W_{\rm slice}\); off-slice Hermitian reading already \(\tfrac12\) of r1 | established within class (FP3c, FP4b/c); same conditionality (mechanism input for the coefficient transfer) |
| R-f | r1 survival claim false in both conventions | established (CTRL-4 + R-d/R-e) |
| R-g | Full FP determinant's \((\partial\sigma)^2\) content; gauge-fixed measure/ghost sector | UNRESOLVED (background-level content established: FP5a-d) |
| R-h | \(S_2(v_g)=2\,ds\,r\operatorname{Tr}(\alpha\partial\alpha)\neq0\); matches review-r1 F3 formula and test point | established (F3a-i/ii, F3b; two routes + numeric) |
| R-i | Orbit flatness of the full nonlinear action (degree-1 terms) | unresolved (review-r1 F3 note; not re-derived) |
| R-j | The \(\mathrm U(n)\) \(K=0\) slice as the physical gauge for the \(\mathrm{SO}(3,1)\)-compatible construction | input/conditional (appH L4611-4616, L4636: different compact-symmetry model; discrepancy recorded, not resolved) |
| R-k | \(\sigma\) gauge-inert at linear order; \(K=0\) slice preserves \(\sigma\) | established (orbit purely anti-Hermitian; hand algebra + FP5d) |
| R-l | Established fragments table (P-/E-/C- labels) | established within class (cited from r1/review-r1/item-228 records; not re-proved) |

All claims PROGRAMME-CONDITIONAL per ch17 L671-676.

## Proposed changes

**NO PAYLOAD this round. No manuscript edits proposed.** Reasons:

1. The item-228 H2-relaxed class — the hypothesis class of every r2 result — is NOT
   in the manuscript (verified by grep this round: no "Schur complement"/"dynamical
   auxiliary" content in appH; the item-228 payload was never integrated; the anchor
   sentence "Problems~B, C, D and~F remain open." at appH L5098/L5263 is pre-existing
   text). A paragraph recording "matter-channel gauge-fixed content \(=0/\tfrac12\)
   within this class" would float without an in-manuscript class definition;
   integrating the class definition together with the results exceeds the smallest
   text that accurately records the result and mixes two items' content in one round.
2. The result is partial by construction: matter channel determined; FP measure/ghost
   sector unresolved (R6). There is no positive derivation-grade completion to
   integrate, and a fragment now would risk being read as partial-closure pressure
   while the Missing step remains fully open.
3. The review-r1 disposition is satisfied at the proposal level: the established
   fragments are recorded here (R8 table), survival is recorded as OPEN at the
   full-FP level, item-228's record stands as written (disposition item 11), and the
   r1 payload was never integrated, so no manuscript text is stale (grep-verified).
4. The coherent future vehicle is recorded: when avenue R8-1 completes, ship ONE
   minimal conditional paragraph (class definition + reality convention + K-coupling +
   matter channel + measure sector + scoped status sentence, no new \label/\cite,
   PROGRAMME-CONDITIONAL kept) through the full generator/cert chain. No DRAFT snippet
   is provided this round: an anchored fragment would be splicable without its class
   context, which reason 1 excludes.

Stale passages elsewhere: none (verified — no manuscript text asserts \(\delta W\)
survival; the false sentences lived only in the un-integrated r1 payload and in
proposal-r1.md, both frozen/corrected here). Right-margin discipline: vacuous this
round (no manuscript text added; no Overfull \hbox scan required).

## Verification scripts

Folder: `proposals/229-f-h2-b2-gauge-invariant-completion/` (all paths below are
inside it). Environment: Python 3.11, sympy 1.14.0, Windows 11; run with `-I`.

- **`verify229_r2.py`** — sha1 `d3a716879304625d4754af691eb97c48908ab8c1`, 22,949 B.
  Symbolic n=2,3 with real-coordinate builders (herm/antiherm/general, coordinates
  returned for substitution); sections FP1 (reality convention), FP2 (K-only coupling),
  FP3 (channel endomorphisms), FP4 (slice content), FP5 (background ghost operator,
  honest E5), F3 (orbit tangent, two routes + numeric), NUM1-3 (numeric coverage),
  CTRL-1..6 (positive controls, each fires at both n).
- **`verify229_r2_output.txt`** — sha1 `6c7db53cd9953200fe9a4be4f1aec06a0e594f68`,
  6,287 B. `SUMMARY  pass=44  fail=0  controls_fired=12`; exit 0; byte-identical on
  re-run (`cmp` verified).

**Reproduction pack.**

```
cd <repo>/proposals/229-f-h2-b2-gauge-invariant-completion
python -I verify229_r2.py > out.txt 2>&1 ; echo EXIT=$?
```

Expected invariant outputs (gatekeeper checks mechanically, then re-derives):
- `EXIT=0`; last lines `SUMMARY  pass=44  fail=0  controls_fired=12`.
- F3b lines: n=2 contains `= 28/5 != 0`, n=3 contains `= 56/5 != 0`
  (the review-r1 F3 test point: \(2\cdot\tfrac25\cdot\tfrac73\cdot\tfrac{n(n+1)}2\)).
- 12 `CTRL-FIRED` lines (CTRL-1..6 at n=2 and n=3); zero `FAIL`/`CTRL-FAILED`.
- NUM1-3 at both n: seed-229 regime (\(v=3/2,\sigma=-1/5,ds=2/3\)), review point
  (\(v=2,\sigma=1/3,ds=2/5\)), seed-971 regime (\(v=2/5<1,\sigma=-3/10,ds=-1/2<0\),
  \(r=1/10\) small positive) — both r1 numeric regimes retained plus the review point.
- Re-run determinism: `sha1sum out.txt` = `6c7db53cd9953200fe9a4be4f1aec06a0e594f68`.
- Frozen r1 scripts (unchanged, re-runnable): `python -I verify229_r1.py` reproduces
  `verify229_r1_output.txt` sha1 `607f9bbe348f84bb5efa9d654d0597214f802d82` (3,374 B),
  which contains the r1 A1c/A1d brute-force numeric checks at seeds 229/971.

Parameter coverage: the FP/F3 identities are symbolic in \(v,\sigma,ds\) and the
matrix coordinates (all parameter values); NUM1-3 guard the builders/substitutions at
the three off-default points. \(r=v+\sigma<0\) or \(r=0\) is outside all checks (FP5b
invertibility caveat: \(r\neq0\); the mechanism itself is evaluated near the vacuum).
Controls have teeth: CTRL-1 wrong reality; CTRL-2 wrong block (H); CTRL-3 H-instead-of-K
channel; CTRL-4 survival claim detected false; CTRL-5 K-only \(\neq\) full trace;
CTRL-6 wrong \(B_1\) formula (the first-draft bug).

**Frozen r1 artifact pins (re-verified byte-identical this round):**

| File | sha1 | Bytes |
|---|---|---|
| review-r1.md | `c67cb7890c1d7ec4bf95dbd77cd3a2e298d81488` | 19,595 |
| proposal-r1.md | `1f6c892b19ad9d1303b2b4246e5159fe737f8eb6` | 42,566 |
| verify229_r1.py | `d25d1a2ab659009e3dbec75568cb74647dde836c` | 21,908 |
| verify229_r1_output.txt | `607f9bbe348f84bb5efa9d654d0597214f802d82` | 3,374 |
| gen_payload_229_r1.py | `cd6b1479196b96f30d542cf8149a58b6dc3a84d5` | 2,924 |
| gen_payload_229_r1_output.txt | `37aa384446707af4493579168791b82bed6915b9` | 1,158 |
| payload_src_r1.tex | `910377cb91529b8c2da7cd8a64302cdcfab5cd30` | 2,487 |
| appH-spliced.tex | `5024cff6f3cc94f6e48c5bf1a9044c271da71e06` | 1,356,375 |
| cert229_r1_output.txt | `6c1c9288e0e252f0b034b113b75fced44e81915b` | 707 |
| JOURNAL.md r1 head (first 14,444 B) | `5a22a227986f299ad69ed5d6d721ef057691ee28` | (head) |

Manuscript pins re-verified this round: appH `969868f3808857c3351b1ffa0e6d761311bc0b44`
(1,353,883 B, = r1 PRE pin); ch17 `76e2d8bfbb938631eae3295fa3caef30097e6e34`;
ch05 `eec2510729985aae7fc48614a434c466c6b485a9`; ch03
`97f4fd9c3ea626606767870ccb8d7a672147d0ac`. JOURNAL.md (append-only) after the
r2 milestone entries: sha1 `8d2ffc948069cd484aa8d73fa0f443292fa49f57`, 23,930 B
(a final pins line is appended after this file is written).

## Decisions Taken

1. **RESEARCHER-DECISION (review-r1) resolved to option (c):** perform the actual
   gauge-fixed computation (relaxation 1) first, then record the outcome at
   Part-B scope. Reason: derivation-first dispatch priority (author directive
   2026-11-20) — the gating question for this critical-path edge is the
   gauge-covariant completion, and only (b)/(c) can move it; a Part-B-only package
   leaves the headline open (review-r1 L65). Rejected: (a) alone (headline stays
   open); (b) without the record (the disposition requires the established fragments
   recorded in the resubmission).
2. **Report both reality readings, Hermitian (manuscript-consistent) first.** Reason:
   FP1 forces Hermitian \(a\) for compact \(\mathrm U(n)\) and appH L4813 assumes
   Hermitian \(A_\mu\), but item-228/verify229_r1 computed with complexified \(a\);
   reporting only one reading would silently change the hypothesis class or break
   comparability with the C-r/C-u record. Rejected: single-reading reports.
3. **NO PAYLOAD this round** (full reasons in "Proposed changes"). Rejected
   alternatives: (\(\alpha\)) integrate the corrected r1 payload (four review
   replacements) plus r2 sentences — rejected because the class definition is absent
   from the manuscript and the combined payload (class + Part A/B + r2 + measure
   caveats) exceeds minimal text and risks context-boundary loss; (\(\beta\)) a
   minimal paragraph on the reality convention/K-coupling alone — rejected because
   the K-coupling fact already exists in the manuscript for the H2-fixed block
   (appH L4830-4831) and FP1 supports the existing Hermitian-\(A_\mu\) assumption
   (L4813): no independent manuscript claim is added; (\(\gamma\)) record nothing —
   rejected per disposition L63 (the record lives in this proposal).
4. **The F3 intermediate-expression discrepancy is RESOLVED; nothing is flagged.**
   The first r2 draft used \(B_1=-\mathrm ir\operatorname{Tr}(dP^\dagger a+dPa)\)
   (wrong structure) and an \(S_2(v_g)\) closed form missing the \(r\) factor in the
   \(B_2\) term; both were researcher errors caught by the script's own mismatch
   before this final version. The corrected \(B_1=-\mathrm ir\operatorname{Tr}(dP^\dagger
   a-a^\dagger dP)\) is the degree-2 extraction of \(\operatorname{Tr}(W^\dagger W)\),
   hand-equivalent to the r1-A4-verified Frobenius form (R0), and both F3 routes now
   reproduce the review formula exactly (\(2\,ds\,r\operatorname{Tr}(\alpha\partial\alpha)\);
   \(28/15\) at the review point). CTRL-6 guards regression. There is no residual
   discrepancy between my computation and the review's.
5. **Scope of the "complete cancellation" claim is stated at every occurrence**
   (Result item 4, R5 scope limit, gatekeeper instructions): matter channel, \(B_2^2\)
   endomorphism only, \(K=0\) slice, within class, mechanism input; the \(a\)-gradient
   orbit and the measure sector are NOT covered.
6. **Verification design:** symbolic n=2 AND n=3 (n=3 catches builder/index bugs n=2
   can hide — an earlier coordinate-mismatch no-op was caught exactly this way);
   numeric coverage at three off-default points including both r1 regimes;
   `tv` declared real (Poly requires conjugate collapse); entry-wise matrix equality
   (the `Matrix == 0` scalar-comparison pitfall fixed in FP1b).
7. **LINEAR framing kept permanent;** no item-220/224/225/226/227 re-quotes; no
   input (I) claims.

## Milestone assessment

No MILESTONE.md trigger fires; assessment: **routine** in the milestone sense, but the
package is consequential. Review-r1 adjudicated trigger 1 NOT fired under the
pre-stated criterion ("If avenue 1 proves survival in a gauge-covariant treatment,
that package is the breakthrough candidate" — review-r1 L67): round 2 does not prove
survival; it disproves survival at the matter-channel level in both reality
conventions and isolates the remaining obstruction to the FP measure/ghost sector.
That is a genuine bounded no-go redirecting the target (rule 8 progress) and a partial
execution of the Missing step (slice gauge condition, orbit count, matter determinant
specified; ghost/weights/limits/continuation/counterterm scheme still open). It is
not a breakthrough and not a derivation-grade completion of any named missing step.
No label change proposed; ordinal 150 remains NOT consumed (consistent with
review-r1 disposition).

## Status-label recommendation

Critical-path list re-derived from the current sources: ch17 full-GR/matrix-derived
scope requires A, B, C, D1, E, F, G-derived, N (CLAUDE.md rule 1); Problem F's ledger
entry re-read verbatim this round (appH L4556-4558): OPEN / CRITICAL PATH /
PROGRAMME CONDITIONAL. **Affected labels: NONE.** Problem F stays OPEN / CRITICAL
PATH / PROGRAMME CONDITIONAL; no other problem's status, priority or completion
classification is touched or warranted. This is consistent with review-r1's
milestone adjudication ("No LABEL-CHANGE-PROPOSED ... none warranted").

## Author decision needed

**None.** The review-r1 RESEARCHER-DECISION is resolved in Decisions Taken item 1
(within researcher scope: it changes no status, priority, completion label, Chapter 17
scope, critical-path set, core assumption or merged text — review-r1 L65 says so
explicitly). The no-payload adjudication is within the dispatch ("or record NO PAYLOAD
with reasons"). No structural/core change is proposed; no option making a
critical-path dependency optional is touched; emergence is untouched.

## Remaining open step

To settle avenue 1 at the FULL level (the original target), exactly what remains:

1. **FP measure/ghost sector within the class** (top-ranked avenue R8-1): gauge-fix
   the \(a\)-gradient orbit (\(\delta a=\partial\alpha\) is not fixed by \(K=0\));
   gauge-condition Jacobian beyond the vacuum; ghost couplings to \(\sigma\) and the
   fluctuations; weights (complex ghost pair \(w=-2\), ultralocality — appH
   L4834-4838); the full determinant's \((\partial\sigma)^2\) content. Until this is
   done, survival/non-survival of a nonzero \(\LUV^2(d\sigma)^2\) term in the
   gauge-fixed effective action is OPEN in both readings (the matter channel alone
   cannot conclude it).
2. **Gauge-choice scope:** whether the compact-\(\mathrm U(n)\) \(K=0\) slice is the
   physically relevant gauge for the \(\mathrm{SO}(3,1)\)-compatible construction —
   appH L4611-4616/L4636 record the incompatibility ("recorded, not resolved");
   resolving it requires the internal-gauge-group identification question, outside
   this package.
3. **Nonlinear orbit flatness** (R-i): degree-1 terms on the orbit curve \(rU_t\) —
   needed only if a slice-level result is ever promoted to a full-action claim.
4. **Integration vehicle** (R8-3): the single coherent ledger paragraph when (1)
   completes, through the full generator/cert chain.

Not needed: no status/label work; no manuscript text this round; no new citations
(rule 7: none used — every quoted manuscript passage is pinned above).

## Special instructions for the gatekeeper

- **Scope limits — what must NOT be asserted from this package:** survival of
  \(\delta W\) (disproved at matter-channel level; do not revive the r1 mechanism);
  any full-FP cancellation or survival claim (measure sector unresolved, R6);
  closure of item-228 C-u at the full level (it STANDS); closure of F or D; any
  manuscript-integrable statement about a class that is not in the manuscript;
  "no zero modes" wording (corrected per F3/R7); any claim about
  \(r=v+\sigma\le0\).
- **Re-derive (do not trust the script alone):** FP1 reality algebra (commutator
  reality table; the ch03 consistency check \(D=\partial-\mathrm iA\),
  \(\Phi\mapsto U\Phi\) \(\Rightarrow\) \(A'=UAU^\dagger-\mathrm i(\partial U)U^\dagger\)
  — I mis-derived a sign once this round before verifying P-i; if you find a
  discrepancy, it is in R1, and note the FP1 conclusions are unchanged under an
  overall flip of the \(\partial\alpha\) term only if P-i's status itself is not
  disturbed — re-check against item-228's finding-1 closure); FP3 completing the
  square (\(S=-2\mathrm i\,ds\,K\), \(a_\ast=\mathrm i\,ds\,K/r^2\), residual
  \(-(ds^2/r^2)\operatorname{Tr}(K^\dagger K)\)); F3 route (i) (linear terms cancel on
  the tangent; \([t^2]\) coefficient) and route (ii) (\(B_1(v_g)=-2r^2\operatorname{Tr}(\partial\alpha^2)\)
  cancels the two \(r^2\) pieces); the \(28/15\) test-point value.
- **Reproduction pack:** commands and expected invariant outputs above; controls
  CTRL-1..6 must fire at both n; NUM1-3 must pass at both n.
- **Parameter coverage:** off-default points include \(ds<0\), \(v<1\), \(\sigma<0\),
  \(r=1/10\) (small positive). If you test \(r\) near 0 or negative, the FP3/FP4
  identities still hold symbolically (polynomial in \(1/r^2\)) but FP5b's invertibility
  caveat applies and the mechanism input itself assumes the vacuum neighbourhood.
- **The first-draft errors** (wrong \(B_1\) formula; `Matrix == 0` comparison; missing
  `real=True` on `tv`) were caught by the script's own checks before the final
  version; CTRL-6 now guards the \(B_1\) formula. The frozen r1 artifacts are
  byte-identical (pins table); JOURNAL.md is append-only with the r1 head frozen.
- **What I could NOT verify:** nothing in the literature is load-bearing here (all
  findings are self-contained computations; consistent with review-r1's "No
  SME-CONSULT"). The equivalence of the two \(B_1\) forms is hand algebra (R0) —
  machine-checked only at \(v_g\) (F3a-ii), not as a general identity; the general
  identity is the r1-A4 verified content (cited).
- If you accept the no-payload adjudication, the integrator action is: none for this
  round (the record lives in this proposal + verify pack); queue avenue R8-1 as the
  next package if the dispatch order allows.