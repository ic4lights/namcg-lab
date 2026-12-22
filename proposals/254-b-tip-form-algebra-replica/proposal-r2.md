# Proposal 254-b-tip-form-algebra-replica, round 2

## r1 -> r2 diff summary

| finding | r1 text | r2 change | snippet used |
|---|---|---|---|
| F1 | scope sentence silent on matrix size | "for infinite matrix size with \(K\) Fock states kept" added | S8, deviation D-r2-1 |
| F2 | "Every function Tr f(A(Y)) of the spectrum ..." | restricted to the heat trace; first variation written out and stated finite for finite support | S4 verbatim |
| F3 | "-a(1-a)/2 ..., whose part -\|a\|/2 ..." | "With the sum over l as for the commutative cone ... -\|a\|(1-\|a\|)/2, the summand at a=k/n of the column sum ..." | S6 verbatim |
| F4 | "The cover of Tr rho_D^n ... is w"; "n^2 copies of the normalisation" | w "realises (Tr rho_D^n)^n"; "n^2 copies of the n=1 operator subtracted in that paragraph" | S1 (deviation D-r2-1), S2 verbatim |
| F5 | "The tip of this cover is therefore carried by a displacement" | "The difference A(w)-I(x)A(X), which takes the place of (1/n-n)P~_n in the paragraph on the normalisation and is not supported at the tip, is therefore carried by a displacement" | S3, deviation D-r2-2 |
| F6 | flat "contributes no constant", "The exact difference converges" | both prefixed "within these checks" | S5 verbatim |
| F7 | "beyond first order in the displacement" | "is not produced at first order in the displacement" | S7 verbatim |
| F8 | proposal r1 L311 garbled coefficient | restated cleanly (Section 3 below) and machine-checked (verify254_r2.py Part F); one record sentence added to the payload together with the two-sided coefficient | new sentence, kept minimal |
| GK two-sided finding | not tested in r1 | reproduced with a different method (eigenvector Duhamel trace instead of finite differences), 5 offset pairs; ln K coefficient -(c_s-c_r)^2/4, adjoint block ~0 | verify254_r2.py Part T |

- **Payload:** 6,860 B / 77 CRLF -> 7,701 B / 84 CRLF. POST `ac54feea...` / 1,422,464 B -> `4346586c...` / 1,423,305 B.
- **Unchanged:** anchor (PRE L2519), PRE sha1 `7aaf68cb...`, every decimal quoted (8, all still pinned to the
  unchanged r1 verify output), the tree-level and exact-identity content, labels (only `\ref{ass:EE}`), no `\cite`,
  no `\label`, no bib change, no label change.
- **Not overwritten:** every r1 file (payload_r1_crlf.tex `85cdb1e3...`, appH-spliced-r1.tex `ac54feea...`,
  gen_payload_254.py `27abed2f...`, payload_src_r1.tex `f7023428...`, verify254.py `1fe292af...` and its output
  `e63a21c9...`) is byte-identical to r1.

## Result

Unchanged in substance from r1, with the review's narrowings. For the matrix realisation of a replica of
Tr rho_D^n recorded in the manuscript (the coordinate matrix w of the Renyi-trace paragraph, which realises
(Tr rho_D^n)^n for the scalar, ghost, a^3 and a^4 components of the constant-Theta state, at infinite matrix size
with K Fock states kept):

1. **Exact identification (positive).** A(w) = I_{n^2}(x)A(X) + DA(I_n(x)X)[Delta_n] + 1/2 D^2A[Delta_n,Delta_n],
   Delta_n = (+)_r (X_{1+r/n} - X), strength r/n on sheet r. The equal-offset point gives the n^2 copies of the
   n=1 operator subtracted in the normalisation paragraph. The difference A(w) - I(x)A(X) plays the role of
   (1/n - n) P~_n there; it is not supported at the tip (Delta_r decays only like p^{-1/2}).
2. **Exact tree-level classification (bounded no-go for the item-253 mechanism).** u = 1/2 (N+1)^{-1} X is not a
   tree zero mode (H_S u = -2 theta sqrt(2 theta)|0><1|); among real rotation-covariant displacements of X the only
   zero mode is the dilation; the imaginary ones are gauge.
3. **One-loop heat-trace stationarity of X (exact; narrowed per F2).** The first variation
   -t Tr(e^{-tA(X)} DA(X)[v]) of the heat trace vanishes along every displacement v of finite support.
4. **Heat-trace obstruction (numerical with a continuum explanation).** Within these checks the transported part
   has no area term; the first-order response of a block with offsets (c_r, c_s) grows with ln K, coefficient
   -(c_s - c_r)^2/4 (now checked for two-sided blocks too); the exact response converges. Continued over the
   blocks of w this gives (1/24)(1/n - n) ln K per column, i.e. +ln K/12 per component under (1 - n d_n) at n = 1,
   against the finite 1/6. So item 252's premise (continuation regular term by term in 1/n - n) fails for w, and
   item 253's identities do not give its entropy through its tip.

Problem B remains OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. Nothing is closed.

## Target and status

Unchanged from r1 (re-read this round):
- **Problem B**, appH `sec:status-B`. Ledger label verbatim (appH L2203-2205): "Status: OPEN. Priority: CRITICAL
  PATH. Completion: PROGRAMME CONDITIONAL. The first-law identity is established, but the stationarity condition
  for the tensor block is not derived."
- **Original target** (Missing step, appH L2225-2234; ch17 L664-665, L707-710): derive delta S_D = 0 from the
  microscopic dynamics for the allowed fixed-volume variations, with the area term and its relation to the emergent
  metric, without presupposing that metric or the Chapter 5 split; ass:EE no longer an assumption; non-conformal
  tensor block included; ass:dictionary not invoked.
- ch17 and the ledger agree. Critical-path set at the current scope: A, B, C, D1, E, F, G-derived, N.
- Dependencies: A gates only the DERIVED label; F gates only the area half; the stationarity half is ungated.
- **This package:** PROGRAMME-CONDITIONAL (identification + bounded obstruction).

## Source reading

**Digest + targeted reads** (not a full scan). PRE re-verified: live appH sha1
`7aaf68cbafba727cf8f28688b60cfb18a9e159e7`, 1,415,604 B (= the r1 pin; the tree is dirty only by the accepted
252/253 integrations). Re-read in full this round, for the review's wording changes:
- appH L2372-2447 (item-252 normalisation paragraph: confirms the term is "\((\tfrac1n-n)\tilde P_n\) ... the
  contact operator" and the n=1 subtraction, relevant to S2/S3);
- appH L3301-3327 (Renyi trace and w: notation c_r for offsets, the column sum, c_A = N_tot/6, "With the sum over
  \(\ell\) as for the commutative cone", relevant to S6 and the F8 sentence);
- appH L2975 (S = (1 - n d_n)(ln Z_n - n ln Z_1)|_{n=1}, the operator used in the F8 sentence);
- review-r1.md, JOURNAL.md, proposal-r1.md; gatekeeper scripts gk_two.py (method only; not reused).
The r1 reading record (B entry L2196-2520, L2925-2966, L3225-3378, ch03 eq:Smatrix, ch17 L650-712, ch06 ass:EE,
ledger ## 252/## 253) stands. No definition, assumption, scope or status passage is changed (3(c) not triggered).
Nothing unreadable.

## Research and reasoning

Sections 0-2, 2b and 4-5 of proposal-r1 stand, with these corrections to the record:

- **r1 Section 2b / Result 3b (F2).** "every spectral function F = Tr f(A)" is narrowed to the heat trace. At
  infinite matrix size Tr e^{-tA(X)} itself diverges (area), and f'(A)DA[v] need not be trace class for other f
  (e.g. ln det at zero mass). The argument is unchanged for the heat trace: A(Y + alpha) = A(Y),
  A(e^{i beta}Y) = A(Y) and A(UYU^+) is unitarily conjugate to A(Y), so the first-variation density J of
  -t Tr(e^{-tA(X)} DA(X)[v]) (finite for finitely supported v) commutes with every displacement operator, J = lambda I
  by irreducibility, and the rotation phase forces lambda = 0. The gatekeeper's off-default run (K = 1200, four t)
  and r1's C6/C7 are the numerical checks.
- **r1 Result 4 / Section 3 (F3, F7).** The large-t constant of the exact single-twist block is
  -|a|(1-|a|)/2 *with the sum over l as for the commutative cone*; it is the summand -(k/2n)(1 - k/n) of the
  integrated column sum at a = k/n. Its non-analytic part is -|a|/2 (with a sharp l cutoff the constant would be
  -a/2, which is why the convention must be stated). Non-analyticity at a = 0 means the area term is *not produced
  at first order* in the displacement; "beyond first order" (suggesting O(a^2)) was inaccurate.
- **r1 Result 1 (F4, F5).** w realises (Tr rho_D^n)^n, not Tr rho_D^n (the n columns give
  n(ln Z_n - n ln Z_1)). The difference A(w) - I(x)A(X) is not tip-supported; it takes the place of the contact
  operator term (1/n - n) P~_n of item 252, which is branch-supported in that paragraph's discussion. Calling it
  "the tip" invited confusion; the payload no longer does.

### 3 (replaces r1 L309-313). Continuation coefficient, stated cleanly (F8), and the two-sided blocks

**Two-sided block coefficient.** For the block (r,s) of w, with offsets c_r = 1 + r/n and c_s = 1 + s/n, the
first-order (in the change of the block operator) heat-trace response relative to the equal-offset block grows as
-(c_s - c_r)^2/4 ln K. Continuum reason: the right and left offsets enter the block operator through the relative
Aharonov-Bohm potential of flux c_s - c_r (the common part is adjoint and annihilates the identity, A(Y)I = 0),
whose diamagnetic term theta^2 (c_s - c_r)^2 / r^2 gives
-t Int (4 pi theta^2 t)^{-1} theta^2 (c_s-c_r)^2 r^{-2} d^2x = -((c_s-c_r)^2/2) ln(R/r_0), R^2 = 2 theta K, i.e.
-((c_s-c_r)^2/4) ln K.

Reproduced (verify254_r2.py Part T; method: exact first-order Duhamel trace -t Tr(e^{-tK_0}(K - K_0)) with
eigenvectors, not the gatekeeper's finite differences; 2 theta = 1, t = 8, |l| <= 200, K = 500, 1000, 2000):

| offsets (1+c, 1+c') | slope per ln K, last doubling | prediction -(c'-c)^2/4 | exact D at K=500/1000/2000 |
|---|---|---|---|
| (1.25, 1.75) | -0.06348 | -0.06250 | -0.1030 -0.1015 -0.1004 |
| (1.75, 1.25) | -0.06348 (transpose-equal) | -0.06250 | same |
| (1.10, 1.60) | -0.06382 | -0.06250 | -0.0867 -0.0855 -0.0847 |
| (1.60, 1.60) adjoint | 0.00134 (first doubling 0.00188) | 0 | -0.0734 -0.0721 -0.0712 |
| (1.00, 1.50) single twist | -0.06405 | -0.06250 | -0.0757 -0.0747 -0.0740 |

The gatekeeper's (1.25, 1.75) value -0.0635 is reproduced (-0.06348). The slope depends on c_s - c_r only
((1.10,1.60) vs (1.00,1.50): ratio 0.9964). The adjoint block has no ln K, as A(Y)I = 0 requires. Teeth: the
sum-of-squares alternative -(c_r'^2 + c_s'^2)/4 is rejected, and so is an adjoint -c^2/4 per side.

**Continuation (exact, sympy, verify254_r2.py Part F).** Per column (dividing the n^2 blocks' sum by the n
columns of w):

    f(n) = (1/n) Sum_{r,s=0}^{n-1} -((s-r)/n)^2 / 4 = (1/24)(1/n - n),

using Sum_{r,s}(s-r)^2 = 2n S_2 - 2 S_1^2 = n^2(n^2-1)/6. Then f(1) = 0 and
(1 - n d_n) f |_{n=1} = -f'(1) = +1/12. So under the operator S = (1 - n d_n)(ln Z_n - n ln Z_1)|_{n=1} of
appH L2975 the continued first-order response contributes **+ln K/12 per component**, while the integrated column
sum (1/12)(1/n - n) gives the **finite 1/6** (c_A = N_tot/6). Checks: F1-F5; direct finite sums at n = 2..6 (F8);
the single-twist blocks alone give the same +1/12 (F6, the Faulhaber lemma A6 of r1: cross terms r s do not
contribute at O(n-1)), and f_two - f_single is O((n-1)^2) (F7); the 1/n column normalisation does not change the
O(n-1) value since f(1) = 0 (F9). Controls: one-sided single twists give 1/24; a coefficient linear in the twist
cancels by antisymmetry.

Classification: the coefficient -(c_s-c_r)^2/4 is numerical (matrix level, within these checks) with a continuum
derivation; the continuation (1/24)(1/n - n) and +1/12 are exact given that coefficient. The r1 statement "the
continued partial trace has an area term that is not finite as K -> infinity" now rests on all blocks, not only on
the single-twist ones, which is what the continuation over w actually needs (the gatekeeper's point).

**Finite-matrix reading (record only).** At finite matrix size the ln K is cut off; the gap between the
first-order formula and the exact response becomes a finite ~ (ln K_max)/12 per component. This quantifies, and does
not remove, the failure of the regularity premise (review rank 4).

### Fork analysis and ranked open avenues

Hypotheses unchanged from r1 (H1-H7), plus infinite matrix size and the heat-trace-constant level (review "exact
no-go class"). Ranked, derivation-first, adopting the review's ranking:
1. **Relative-twist (bifundamental) response of the actual cover** (ungated; top). Derive delta S_D of w from the
   exact, all-order single- and two-sided block responses under the pull-back transport rule, then evaluate on
   delta rho = 0 directions. Must not expand to first order in Delta (this package shows that fails). Consumes:
   E1, the exact identification of each block as an AB-flux problem with flux c_s - c_r, and the per-block
   regular-branch constant.
2. **Nonconstant Theta** via ww^+ = Phi(J) (drop H1); combines with 1.
3. **Theta adjusting with n** (LM/Dong template); consumes the exact tip-localised tree violation. Medium-low.
4. **Finite matrix size**: quantifies the gap (~ln K/12 per component); does not remove it.
5. **Edge-mode reading of the bifundamental blocks** (scout S5); constraint-type.
6. Record only: non-rotation-covariant displacements, cubic term, dilation boundary terms.

Upstream gating: none for the stationarity half.

## Claim classification

| # | claim | class |
|---|---|---|
| 1 | exact identity for A(w); block structure; n^2 copies at equal offsets; partial-trace formula | established identity |
| 2 | A(w) - I(x)A(X) is not tip-supported (Delta_r ~ p^{-1/2}) | established |
| 3 | tree formulas; u not a zero mode; dilation the only real rotation-covariant zero mode; imaginary = gauge | established derivation (infinite matrix size, YM term) |
| 4 | heat-trace first variation at X vanishes along finitely supported v | established derivation (symmetry + irreducibility), numerically confirmed |
| 5 | transported part: no area term | numerical within these checks + analytic reason; conditional on H3 |
| 6 | block (c_r, c_s) first-order ln K coefficient -(c_s-c_r)^2/4; adjoint block 0 | numerical (matrix level) + continuum derivation |
| 7 | per column (1/24)(1/n-n) ln K; +ln K/12 per component under (1-n d_n) vs finite 1/6 | exact given 6 |
| 8 | exact responses converge in K | numerical within these checks |
| 9 | constant -\|a\|(1-\|a\|)/2 with the commutative-cone l-sum (integrated value), non-analytic at a=0 | integrated (appH L3301-3327) |
| 10 | item-252 regularity premise fails for w; item-253 identities do not give w's entropy | conditional result (H1-H7, infinite matrix size) |
| 11 | area term carried by the twist between sheets, not produced at first order | conditional result / identification |
| 12 | Problem B stationarity | unresolved |

## Proposed changes

**File:** `chapters/appH-microscopic-proofs.tex` only. One insertion, no deletion, no bib change.

**Anchor:** insert immediately before the unique line
`\paragraph{The interface-deformed cone operator (model classification; not closure).}` (PRE L2519), directly after
the item-253 paragraph (PRE L2448-2518). Uniqueness and adjacency are asserted by the generator. All existing text is
kept. Payload occupies POST L2519-2602; the anchor moves to POST L2603.

**Labels:** `\ref{ass:EE}` only (defined ch06; label_index re-run in r1; cert 0 undefined). No `\label`, no `\cite`.
Paragraphs are referred to by name (house style); "the paragraph on the normalisation" is the item-252 paragraph
named in full earlier in the same paragraph.

**Notation check (new in r2).** "offsets \(c_r\) and \(c_s\)" uses the Renyi paragraph's own symbol for the offsets
(\(\mu_{np+r}^2=2\theta(p+c_r)\)), so the coefficient \(-(c_s-c_r)^2/4\) is in that paragraph's notation; for w,
\(c_r=1+r/n\).

**Stale passages:** none (as in r1; the item-253 scope sentence remains true).

Payload (LF source `payload_src_r2.tex`, sha1 `a43551d3d11cac237349bafa5d32d8c67f07425d`, 7,617 B; CRLF payload
`payload_r2_crlf.tex`, sha1 `ed87450577353fb71a2095f1475f620072acddea`, 7,701 B, 84 CRLF). The block below is
byte-equal to `payload_src_r2.tex` (asserted when this file was assembled):

```latex
\paragraph{The cover of \(\operatorname{Tr}\rho_D^n\) of the constant-\(\Theta\) state as a displacement of the background (identification and bounded obstruction; not closure).}
The preceding paragraph assumes a tip carried by a displacement \(u\) of the background. At infinite matrix size the
matrix realisation of a replica of \(\operatorname{Tr}\rho_D^n\) recorded in this appendix is the coordinate matrix
\(w\) of the paragraph on the R\'enyi trace of the constant-\(\Theta\) state, which realises
\((\operatorname{Tr}\rho_D^n)^n\) for the scalar, ghost, \(a^3\) and \(a^4\) components; the coefficient of the
replica built from the matrix algebra is recorded there as not that of \(\operatorname{Tr}\rho_D^n\) of this state.
Write \(X_c\) for the weighted shift with \(X_cX_c^\dagger=2\theta(N+c)\), so that \(X=X_1\) is the configuration at
\(n=1\) and, up to tip data, \(w=\bigoplus_{r=0}^{n-1}X_{1+r/n}\) on \(n\) copies of the Fock space. Since the
operators of the paragraph on the normalisation of the conical-contact class are polynomials of degree two in the
background,
\[
  A(w)=\mathbb I_{n^2}\otimes A(X)+DA(\mathbb I_n\otimes X)[\Delta_n]
  +\tfrac12\,D^2A[\Delta_n,\Delta_n],\qquad
  \Delta_n=\bigoplus_{r=0}^{n-1}\bigl(X_{1+r/n}-X\bigr),
\]
exactly, where \(A(w)\) preserves each block \((r,s)\) of the fluctuation and
\(A(\mathbb I_n\otimes X)=\mathbb I_{n^2}\otimes A(X)\) gives the \(n^2\) copies of the \(n=1\) operator subtracted
in that paragraph. The difference \(A(w)-\mathbb I_{n^2}\otimes A(X)\), which takes the place of
\((\tfrac1n-n)\tilde P_n\) in the paragraph on the normalisation and is not supported at the tip, is therefore
carried by a displacement of the background of the cover itself, of strength \(r/n\) on the sheet \(r\), which is
not small at any integer \(n\ge2\). Its partial trace over the sheets is \(n\sum_rDA(X)[X_{1+r/n}-X]\), of the
transported form sheet by sheet, plus a term quadratic in the displacements that does not depend on \(X\).

\emph{Tree level.} The generator of the offsets, \(u=\partial_cX_c|_{c=1}=\tfrac12(N+1)^{-1}X\), satisfies
\(uX^\dagger=\theta\,\mathbb I\) and \([u,X^\dagger]=\theta\,|0\rangle\langle0|\), a flux at the tip, and
\[
  [X_c,[X_c,X_c^\dagger]]=-2\theta(c-1)\sqrt{2\theta c}\;|0\rangle\langle1| .
\]
The linearised equation of motion of the Yang--Mills term along \(u\) is therefore
\(-2\theta\sqrt{2\theta}\,|0\rangle\langle1|\neq0\): \(u\) is not a zero mode of the tree-level Hessian, its image
is supported at the tip, and \(u\) is in particular not generated by translations, gauge transformations or
rotations, which are zero modes at \(X\). More generally, for a displacement
\(\delta X=\sum_p\epsilon_p|p\rangle\langle p+1|\) that commutes with the rotation up to its charge, write
\(\mu_p^2=2\theta(p+1)\) and \(d_p=2\mu_p\operatorname{Re}\epsilon_p-2\mu_{p-1}\operatorname{Re}\epsilon_{p-1}\)
\((\mu_{-1}=0)\); the linearised equation is
\[
  \sum_{p\ge0}\mu_p\,(d_{p+1}-d_p)\,|p\rangle\langle p+1| .
\]
The real zero modes of this class are thus the multiples of the dilation, which changes \([X,X^\dagger]\) uniformly
and carries no tip, and the imaginary ones are gauge directions. The offsets of \(w\) and the generator of the
replica built from the matrix algebra change \([X,X^\dagger]\) nonuniformly and are not zero modes. A tip carried by
a tree-level zero mode, the mechanism of the preceding paragraph, is therefore not available for any displacement of
this class that carries a tip about \(X\).

\emph{Heat traces.} The heat trace \(\operatorname{Tr}e^{-tA(Y)}\) is unchanged under
\(Y\mapsto Y+\alpha\mathbb I\), \(\alpha\in\mathbb C\), under \(Y\mapsto UYU^\dagger\) with \(U\) unitary and under
\(Y\mapsto e^{\mathrm i\beta}Y\). The displacement operators of the Fock space translate \(X\) and act irreducibly,
and the rotation multiplies \(X\) by a phase, so its first variation
\(-t\operatorname{Tr}\bigl(e^{-tA(X)}DA(X)[v]\bigr)\), which is finite for \(v\) of finite support, vanishes along
every displacement of finite support. For such \(u\) the tip \(DA(X)[u]\) of the preceding paragraph gives
\(\operatorname{Tr}\bigl(e^{-tA(X)}DA(X)[u]\bigr)=0\) for every \(t\). Take \(2\theta=1\) and a block with left
offset \(1\) and right offset \(1+a\), which carries the twist \(a\); its offset displacement is not of finite
support. The first-order response of its heat trace to the part linear in the displacement,
\(-t\operatorname{Tr}\bigl(e^{-tA(X)}DA(X)[X_{1+a}-X]\bigr)\), falls off roughly as \(1/t\) and, for
\(a=\tfrac14,\tfrac12,\tfrac34\), is below \(0.004\) in absolute value at \(t=320\): within these checks the
transported part contributes no constant at proper times large compared with the tip cell. The first-order response
to the whole change of the block operator, the heat-trace counterpart of \(-\operatorname{Tr}(G_1P)\), grows as
\(-\tfrac{a^2}4\ln K\) with the number \(K\) of Fock states kept, the logarithmic divergence at large distance of
the term \(\theta^2a^2/r^2\) of the Poisson limit; at \(t=5\) the slopes are \(-0.0157\) and \(-0.0636\) for
\(a=\tfrac14,\tfrac12\), against \(-0.0156\) and \(-0.0625\). Within these checks the exact difference converges as
\(K\) grows, so the terms of second and higher order in the change of the block operator cancel that growth. With
the sum over \(\ell\) as for the commutative cone its constant is the regular-branch value
\(-\lvert a\rvert(1-\lvert a\rvert)/2\), the summand at \(a=k/n\) of the column sum of the paragraph on the R\'enyi
trace, which is not analytic at \(a=0\), and its second derivative in \(a\) at \(a=0\) grows in magnitude with \(t\)
(\(-0.297\), \(-0.701\), \(-1.292\) at \(t=5,20,80\)). These values were obtained on the chains of the paragraph on
the replica built from the matrix algebra, with \(\lvert\ell\rvert\le200\) and \(K\le1600\).

Every component realised by \(w\) contributes \(\tfrac16\neq0\) to the coefficient \(c_A=N_{\mathrm{tot}}/6\) of the
paragraph on the R\'enyi trace. Within these checks the coefficient of \(\ln K\) is \(-(c_s-c_r)^2/4\) for a block
with offsets \(c_r\) and \(c_s\), so the continued first-order response carries \(\tfrac1{24}(\tfrac1n-n)\ln K\) per
column, to which \(1-n\partial_n\) at \(n=1\) assigns \(\tfrac1{12}\ln K\) per component. The entropy of this cover
is therefore given neither by \(-\operatorname{Tr}(G_1P)\) with \(P\) the transported part of its tip, which carries
no area term, nor by \(-\operatorname{Tr}(G_1P)\) with \(P\) the continued partial trace, whose area term is not
finite as \(K\to\infty\). The condition of the paragraph on the normalisation that the continuation be regular term
by term in \(\tfrac1n-n\) fails for this cover, and the identities of the preceding paragraph do not apply to its
entropy through its tip. The area term is carried by the twist between sheets and is not produced at first order in
the displacement of the background. These statements are for infinite matrix size with \(K\) Fock states kept, the
constant-\(\Theta\) state, the cover \(w\) and the components it realises, the Gaussian order, the Yang--Mills term
for the tree-level statements, rotation-covariant displacements about \(X\), heat traces at proper times large
compared with the tip cell and the continuation used for the commutative cone. They do not treat backgrounds with
nonconstant \(\Theta\), the components \(a^1\pm\mathrm ia^2\), covers in which \(\Theta\) adjusts with \(n\), the
ghost weighting or the fixed-volume class, and they do not derive Assumption~\ref{ass:EE}.
Problem~B remains open and PROGRAMME CONDITIONAL.
```

## Verification scripts

All in `proposals/254-b-tip-form-algebra-replica/`, run from the repository root unless stated.

**New in r2:**
- `verify254_r2.py` (sha1 `ff63e5699999da3851ebaa55d264ad3c29eb6fcd`) -> `verify254_r2_output.txt`
  (sha1 `f650ce184d1c14d724cc386535f7d70556d76f8e`), about 220 s. Part F: continuation (sympy, exact). Part T:
  two-sided blocks.
- `make_src_r2.py` (sha1 `414c7f63...`) and `reflow_src_r2.py` (sha1 `707d1caf...`): build `payload_src_r2.tex`
  from `payload_src_r1.tex` by exactly-once replacements (S1-S8, F8 sentence), then reflow at 116 columns with
  inline math atomic and the closer kept on one line; the reflow asserts whitespace-normalised content equality.
- `gen_payload_254_r2.py` (sha1 `7f861505...`) -> `gen_output_r2.txt`, `payload_r2_crlf.tex`,
  `appH-spliced-r2.tex`. Kit guards plus extra guards with positive controls, including the new review-wording guard
  (14 required S1-S8/F8 phrases present, 10 replaced r1 phrases absent).
- `check_quoted_254_r2.py` (sha1 `bbffe8f7...`) -> `check_quoted_254_r2_output.txt`: (1) the 8 decimals against
  the unchanged r1 output (verify254.py and its output re-pinned by sha1); (2) the 8 exact-coefficient tokens of
  the F8 sentence against PASS lines of verify254_r2_output.txt; (3) POST recomputed independently by slicing from
  the live appH. 4 controls.
- `cert_254_r2_output.txt`: kit compile certificate.

**Reproduction pack:**
```
python proposals/254-b-tip-form-algebra-replica/verify254_r2.py
  -> "SUMMARY: 21 PASS, 0 FAIL, 4 controls fired" / "ALL 254 r2 CHECKS PASSED", rc 0
     F1 got -(n - 1)*(n + 1)/(24*n)  [= (1/24)(1/n - n)];  F2 1/12;  F3 -(n - 1)*(n + 1)/(12*n);  F4 1/6
     F6 f_single=-(n - 1)*(2*n - 1)/(12*n**2), (1-n d_n) = 1/12;  F8 n=2..6 direct sums;  F9 normalisation-free
     T (1.25,1.75) slope -0.06348 vs -0.06250 (ratio 1.0157); (1.10,1.60) -0.06382; (1.00,1.50) -0.06405;
       (1.60,1.60) adjoint 0.00134; transpose-equal; difference-only ratio 0.9964; exact D changes shrink
python proposals/254-b-tip-form-algebra-replica/verify254.py      (unchanged; r1 pack)
  -> "SUMMARY: 49 PASS, 0 FAIL, 10 controls fired"
cd proposals/254-b-tip-form-algebra-replica && python make_src_r2.py ./ && python reflow_src_r2.py && cd ../..
  -> "written 7623" / "maxlen 116 ends LF: True"; payload_src_r2.tex sha1 a43551d3d11cac237349bafa5d32d8c67f07425d
python proposals/254-b-tip-form-algebra-replica/gen_payload_254_r2.py
  -> "payload guards: CLEAN", 22 kit CTRL-FIRED + 12 extra CTRL FIRED (backslash survival x2, label words,
     single PROGRAMME, no-label/cite, display balance (3), inline split, line length (116), scope-forbidden x2,
     review-wording x2)
     "review wording guard: 14 required phrases present (S1-S8, F8), 10 replaced phrases absent"
     PRE   sha1 7aaf68cbafba727cf8f28688b60cfb18a9e159e7  1415604 B
     INS   sha1 ed87450577353fb71a2095f1475f620072acddea  7701 B  CRLF=84
     POST  sha1 4346586cce850c3db2e9ca5bae728066a064f5ce  1423305 B
     anchor PRE line 2519, POST line 2603; payload POST lines 2519-2602
python proposals/254-b-tip-form-algebra-replica/check_quoted_254_r2.py
  -> "(1) decimals checked: 8 bad: []", "(2) exact coefficients checked: 8 bad: []",
     "(3) POST recomputed: sha1 4346586cce850c3db2e9ca5bae728066a064f5ce 1423305 B (= PRE 1415604 + INS 7701)",
     4 CTRL FIRED, "QUOTE CHECK r2 PASS"
python scripts/payload_kit.py selftest  -> "SELFTEST PASS (23 positive controls fired; ...)"
python scripts/payload_kit.py cert <scratch-outside-repo> \
    chapters/appH-microscopic-proofs.tex=proposals/254-b-tip-form-algebra-replica/appH-spliced-r2.tex \
    --probe "as a displacement of the background" --probe "takes the place of"
  -> rc=[0, 0, 0, 0]; undefined citations 0, undefined references 0, multiply defined 0; bibtex Warning 0;
     Overfull hbox total 0, > 2.0pt 0, max 0.000pt; 597 pages; probes 1 / 1; git diff --check rc=0,
     control FIRED; scratch trees removed; CERT PASS
```

**Parameter coverage and teeth (r2 additions).** Offsets cover a one-sided twist, two two-sided twists with
different common parts, the transpose, and an adjoint block; K over a factor 4; t = 8 (off the r1 values
5, 20, 80, 320). Part F checks the identity symbolically and by direct finite sums at n = 2..6. Teeth: one-sided
counting (1/24), linear-in-twist coefficient (cancels), sum-of-squares alternative, adjoint -c^2/4.

## Decisions Taken

- **D-r2-1 (S1, S8 deviation: "infinite matrix size" for "\(N=\infty\)").** In this paragraph N is the number
  operator (\(X_cX_c^\dagger=2\theta(N+c)\), \(u=\tfrac12(N+1)^{-1}X\)), so "\(N=\infty\)" would read as a statement
  about the number operator. "Infinite matrix size" says the same thing as the review intends (items 252/253 are
  "finite \(N\)" statements about matrix size). Rejected: "\(N=\infty\)" verbatim (notation clash); renaming the
  number operator (would touch integrated notation).
- **D-r2-2 (S3 deviation: "\((\tfrac1n-n)\tilde P_n\)" for "the contact term").** The normalisation paragraph
  (appH L2380-2384) displays \(\mathbb I_n\otimes(A_1+\varepsilon B)+(\tfrac1n-n)\tilde P_n\) and calls
  \(\tilde P_n\) "the contact operator"; "the contact term" is used elsewhere in appH for the Susskind-Uglum term
  (L2981), so the explicit symbol avoids a misreading. Otherwise S3 is verbatim.
- **D-r2-3 (S4 kept verbatim).** "The heat trace ... is unchanged under" is formal at infinite matrix size (the
  trace diverges); the precise content, the operator identities A(Y+alpha)=A(Y), A(e^{i beta}Y)=A(Y) and unitary
  conjugacy, is what the argument uses, and the sentence immediately states the finite first variation that is
  used. I judged the verbatim wording accurate enough; flagged for the gatekeeper.
- **D-r2-4 (F8 / two-sided coefficient in the payload).** Added one record sentence, without numbers, because the
  payload's claim "the continued partial trace ... is not finite as \(K\to\infty\)" needs the coefficient for every
  block of w, not only the single-twist ones; the review established that and I reproduced it. Rejected: record
  only (would leave the payload claim resting on an unstated extension); quoting the two-sided slopes (adds
  numbers without adding content).
- **D-r2-5 (verification method).** Two-sided blocks were checked with the exact Duhamel trace using eigenvectors,
  not the gatekeeper's finite differences, so the reproduction is method-independent.
- **D-r2-6 (3(b) full scan).** A researcher-side full scan would not discharge the gatekeeper's 3(b) obligation; I
  leave the discharge route (fresh scan, or certified fc20cb3a scan plus the three-hunk delta attestation) to the
  gatekeeper/orchestrator, as review-r1 describes. This proposal changes no definition, assumption, scope or
  status passage.

## Milestone assessment

**M2 (bounded no-go that redirects the target)**, as assigned by the gatekeeper in review-r1 and as suggested in
r1: within H1-H7, infinite matrix size and the heat-trace-constant level, the route "apply the item-253 identity to
the entropy through the cover's tip" is ruled out for the recorded cover w, and the target is redirected to the
relative-twist (bifundamental) response. Not M1 (no critical-path step derived); not M3 (items 252/253 remain true
as conditional text). The verdict is the gatekeeper's; it is PROVISIONAL until the 3(b) scan is discharged.

## Status-label recommendation

Critical-path set (ch17 L650-712 + appH ledger): A, B, C, D1, E, F, G-derived, N; H, I, J optional.
**Affected labels: none.** Problem B stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. No label change proposed.

## Author decision needed

None.

## Remaining open step

Unchanged: Problem B needs delta S_D = 0 derived from the matrix dynamics for the allowed fixed-volume variations,
including the non-conformal tensor block, with the area term and its relation to the emergent metric, without
ass:dictionary. Next derivation-grade step: avenue 1 (all-order bifundamental block responses of w under the
pull-back transport rule, evaluated on delta rho = 0 directions). Not supplied here: nonconstant Theta,
a^1 +- i a^2, ghost weighting, the fixed-volume class, a replica with Theta adjusting with n, ass:EE.

## Special instructions for the gatekeeper

- **Must not be asserted:** that no cover of Tr rho_D^n can have a transported tip; that w realises Tr rho_D^n
  (it realises (Tr rho_D^n)^n); that the area term arises at O(a^2); any finite-matrix-size claim.
- **Re-check:** the two documented deviations (D-r2-1, D-r2-2) and the kept S4 wording (D-r2-3); the new F8
  sentence: the coefficient \(-(c_s-c_r)^2/4\) in the Renyi paragraph's offset notation, the per-column
  \(\tfrac1{24}(\tfrac1n-n)\ln K\), and the sign/value \(+\tfrac1{12}\ln K\) under \(1-n\partial_n\) (appH L2975
  convention) against the finite \(\tfrac16\).
- **Mechanics:** the payload block above is byte-equal to payload_src_r2.tex; CRLF payload = LF source with
  LF -> CRLF; splice pre[:i]+payload+pre[i:] = appH-spliced-r2.tex.
- **3(b):** owed for the final M2 verdict (review-r1, Source reading).
