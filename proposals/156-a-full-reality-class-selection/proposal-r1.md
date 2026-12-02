# Proposal 156-a-full-reality-class-selection, round 1

Edge: `A.map.rank4-full-reality-class-selection`. Question: do NON-positivity selection criteria
(locality in the labels, sigma-regularity, B-flow behaviour) select, or uniformly fail to select, a point of
the FULL reality class R = {W U0 : W unitary, W Wbar = I} for the symmetric odd member S = G_{n,j,n+1}
(n >= 1, m = 2j+1, deficiency (inf,inf)) on the rank-4 A_{4,12} background, density rho = l^-2 r^-2,
core C_c^infty. Both dispatch-listed positive outcomes are obtained in one package: a criterion that cuts R
to a sharply smaller subclass (the phase orbit), and a bounded uniform non-selection below it.

## Result

1. **Structure of R (established derivation).** In the flip basis (K_- identified with K_+ by U0),
   C_-U0 is plain conjugation J of defect data, and W in R iff W J W = J iff W is a symmetric unitary in a
   real basis. Every diagonal (labelwise) unitary lies in R automatically. R is NOT stable under left or
   right multiplication by a generic diagonal phase (verified counterexample teeth); only phases constant on
   the relabelling orbits preserve a given relabelling witness. This corrects, before integration, an
   intermediate claim of my own working notes (phase-saturation of R by arbitrary left multiplication); the
   final package uses only statements that survived the teeth (sections F of `verify_156.py`).
2. **Locality selects the phase orbit exactly (established derivation at the defect-data algebra level).**
   Decomposability over a label = commutation with the diagonal L-infinity algebra of that label; the joint
   commutant of the label algebras (s, y, sigma, sheet index) is the algebra of labelwise multipliers. Since
   every diagonal unitary is reality-compatible, locality in ALL labels cuts R to exactly the phase orbit
   {M_e^{itheta} U0}. One-sided classes strictly contain the orbit: real involutive relabellings are
   automatically in R (real + involutive => W Wbar = W^2 = I), so (i) a reflection of a circle label along
   which the defect measure is constant, (ii) the sheet transposition when two sheets coexist (even n:
   |nu_+| = 4^{-n} sigma^{-m} is s-independent, so the fibre weights 1/|nu_+| match; s^n = 1 makes the K_+
   supports coincide at fixed sigma), (iii) the band involution sigma -> (c^{m+1}+d^{m+1}-sigma^{m+1})^{1/(m+1)}
   of the weight |sigma|^m dsigma, each fail exactly one locality condition and are not phases; the resulting
   one-sided classes are pairwise distinct.
3. **sigma-regularity has no additional bite (established).** Read as smoothness of the sigma-symbol it is
   vacuous on the witnesses (each acts as the identity in sigma: constant, maximally smooth symbol, not a
   phase). Read as decomposability in sigma it coincides with the sigma-part of locality.
4. **B-flow is not an extension selector (uniform domain failure; exact fibre identity).**
   [B,S] = 2 B^{n+1} D^m (nonzero; sympy-verified for n=1..4, j=0..1). For ghat in ker(S*-i), with
   m_alpha = e^{ialpha B} acting as e^{-4i alpha s e^{2t}}, the exact identity
   (S*-i)(m_alpha ghat) = -8 i alpha s qbar e^{2t} m_alpha ghat holds symbolically for all n=1..4, j=0..1,
   where qbar = 4^n (-1)^n s^n (-i sigma)^m e^{2nt}. The right-hand side is not in L^2 at the puncture for any
   alpha != 0 and any n >= 1 (divergent exponent p = (lambda-2) - 2(n+1) = -n-3 < -1, while ghat itself has
   convergent exponent lambda-2 = n-1 > -1); since S_U is an extension, Dom(S_U) is contained in Dom(S*), so
   e^{ialpha B} Dom(S_U) is not contained in Dom(S_U) for EVERY extension U and every alpha != 0, with no
   regularization. B-flow behaviour therefore selects no subclass of ext(S), within or across R.
5. **Bounded uniform non-selection below the orbit.** On the residual phase orbit, sigma-regularity
   constrains at most the smoothness of theta; the tau-fixed class is empty and the phi-fixed class is
   non-singleton (integrated item 154 record); the B-flow does not even preserve the domains. Hence the named
   criteria select NO point of R beyond the phase orbit: the selection data of (2) is the complete answer
   inside this criterion class.

Problem A stays OPEN; nothing here is a closure, a label change, or a positivity argument (positivity-type
criteria remain excluded by ordinal 80; locality, sigma-regularity and flow covariance are not positivity
conditions).

## Target and status

- Problem: A (matrix-to-modular map). Live verbatim (`chapters/appH-microscopic-proofs.tex` L16-20, re-read
  from working-tree bytes at this session's pin): "Status: OPEN. Priority: CRITICAL PATH for the
  matrix-derived label. Completion: PROGRAMME CONDITIONAL. The general matrix-to-modular map remains
  unproved. A scope-limited Presentation-B model may retain Assumption~\ref{ass:dictionary} and claims no
  derivation from the matrix model."
- Original target of the edge: non-positivity criteria inside the full reality class {W U0 : W Wbar = I}
  (locality, sigma-regularity, B-flow) select, or uniformly exclude, a point of R; the U-blindness lesson of
  155 must be respected (the residual is explicitly the post-composition phase orbit).
- Classification for this dispatch: DERIVED for the edge (selection data: criterion class answered
  completely - orbit cut plus bounded uniform non-selection below it). PROGRAMME CONDITIONAL for Problem A,
  unchanged. No other critical-path problem is affected; Problem B is not released; `ass:dictionary` is
  neither assumed nor mentioned (guard `ban-assumption` in the generator).
- Dependencies respected: the reality-class wording of item 154 (verbatim form `WWbar=\mathrm{id}`; the
  WITHDRAWN forms `W#=CWC` / "theta even in sigma" are not re-imported - guarded); item 153 defect data;
  item 155 U-blindness (the residual orbit is named explicitly); items 152-155 are extended, not contradicted.

## Source reading

digest + targeted reads. The compact digest was NOT relied on for freshness (known vacuous-when-dirty on
this permanently-dirty tree); the live load-bearing file was re-hashed at session start, again at splice, and
again before the certificate: `chapters/appH-microscopic-proofs.tex` sha1 `687abc1b2d2fea7151441f2f98599b46958d4f4c`,
1,002,844 B (post-ordinal-80 tree). Read in full: appH L1-30 (Problem A status block), L318-412 (items
152-155 paragraphs, defect data, chart, reality sentence, Missing-step anchor); `scripts/payload_kit.py` in
full (guard/cert/splice semantics re-confirmed this session, lines 52-200, 278-346);
`proposals/155-a-matrix-side-measure/review-r1.md` and `proposals/154-a-odd-q-extension-selection/review-r4.md`
in full (binding reality-class FRONTIER NOTE, avenue-1 = this edge verbatim); `proposals/147-a-dictionary-semiclassical-hypothesis/review-r1.md`
status passages. No unreadable files. Full-scan protocol 3(c) NOT triggered: the payload is a purely additive
paragraph changing no definition, assumption, scope statement or status passage.

## Research and reasoning

Background, chart, measure, S, U0, defect data and labels are the integrated record (appH L326-409).

**T1 (structure of R; established).** Von Neumann: Dom S_U = {phi + g_+ + U g_+}, U: K_+ -> K_- unitary.
Reality (154, corrected form): U in the class iff C_-U is an antilinear involution of K_+. In the flip basis
U0 = id and C_-U0 = C_-|_{K_+} = J = plain conjugation (the sigma-flip of C: G -> conj(G(-sigma)) is absorbed
by the U0 identification; checked index-wise in section B of the script). Then (C_-U)^2 = I <=> (J W)^2 = I
<=> conj(W) W = I <=> W conj(W) = I <=> W = W^T (W symmetric) with W unitary. Consequences, all teeth-checked:
every diagonal phase M_e^{itheta} is in R for ANY real theta (any parity - consistent with appH L361); the
real 90-degree rotation has W Wbar = W^2 = -I and is NOT in R; a generic unitary fails; W = V V^T
(symmetric-unitary parametrization) is in R. Withdrawn-form check: nothing of the form W# = CWC or a parity
condition on theta is used or implied.

**T2 (locality; established at the defect-data algebra level, conditional only on the record's label set).**
A bounded operator on K_+ = L^2(label space, mu_+) decomposes over a label iff it commutes with every
multiplier of that label's L-infinity algebra (equivalently with one generic diagonal - tested numerically
with the literal label diagonals, not with permutation commutants: permutation commutation WRONGLY rejects
diagonal phases, an error I made and corrected; the correct predicate is recorded in section C). The label
space is the product of (s, y, sigma) with the sheet index; each label algebra is maximal abelian (sigma-finite
measure), so the joint commutant is the algebra of labelwise multipliers. Unitaries in it are M_e^{itheta};
by T1 all are in R; hence Dec_full cap R = orbit, exactly.
Witnesses (one-sided classes): a unitary implemented by pullback of a measure-preserving relabelling rho is
real (matrix entries 0/1) and, for involutive rho, W^2 = I, so W Wbar = I: reality is automatic (no extra
commutation with J needed - this is exactly the mechanism 154's flip-commuting class missed). Measure-preservation
inputs, verified: sheet transposition (even n) preserves mu_+ because the fibre weights are 1/|nu_+| and
|nu_+| = 4^{-n} sigma^{-m} is s-independent, and the K_+ support {nu_+ > 0} at fixed sigma contains both or
neither sheet (s^n = 1 for even n; sheet multiplicities from the record, sympy/numerics section A); the band
involution preserves |sigma|^m dsigma since |dPhi| |Phi|^m = sigma^m d sigma along
Phi(sigma)^{m+1} = c^{m+1} + d^{m+1} - sigma^{m+1}; a circle-label reflection preserves a label-uniform defect
measure. The payload quantifies the y-witness as "a reflection of a circle label on which the defect measure
is constant" (does NOT assert which integrated label that is - avoids an unverifiable specificity).
Pairwise distinctness and orbit-exclusion: each witness fails exactly its own locality condition and is
off-diagonal (numerics: profiles (1,1,0,1)/(0,1,1,1)/(1,1,1,0)/(1,0,1,1) and off-diagonal mass; teeth:
single off-diagonal entry, diagonal-phase pass, permutation-phase confusion cannot recur).

**T3 (sigma-regularity; established).** Two readings; smoothness: the y-reflection has constant sigma-symbol
(the identity action on sigma), so no smoothness test separates it from a phase - empty action. Decomposability:
it IS the sigma-coordinate of T2.

**T4 (B-flow; exact identities + integrability criterion; established derivation on the record's fibre data).**
B = 4 d_u d_v (weight -2 under E, [B,E] = 2B re-verified); S = (epsilon + lambda) B^n D^m with epsilon = E+1
(G^t structure, record): [B,S] = [B,epsilon+lambda] B^n D^m = 2 B^{n+1} D^m (D^m, B^n commute with B; sympy
for n=1..4, j=0..1; RHS nonzero). Fibre: qbar = q0 e^{2nt}, q0 = 4^n(-1)^n s^n(-i sigma)^m; defect vector
ghat = exp((-lambda + i sigma) t - (nu_i/(2n)) e^{-2nt}) with nu_i = i/q0 satisfies (S*-i) ghat = 0 EXACTLY
(q0 nu_i = i; sympy, all n,j) - consistent with 153's corrected defect construction. e^{ialpha B} acts on the
fibre by m_alpha = e^{-4 i alpha s e^{2t}} (Bhat = -4 s e^{2t}); the chain-rule identity
[(S*-i), m_alpha] ghat = m_alpha' qbar ghat = -8 i alpha s e^{2t} qbar m_alpha ghat is exact (sympy for all
tested n,j; alpha = 0 collapses to the kernel identity - control; a perturbed multiplier fails - control).
L^2 test at the puncture (t -> -infinity, x = r ~ e^t): |m_alpha| = 1, so the weighted norm carries
|qbar|^2 ~ e^{4nt}; integrand exponent p = (lambda - 2) - 2(n + 1) = -n - 3 < -1 for all n >= 1, versus the
convergent base exponent lambda - 2 = n - 1 > -1 (ghat in L^2, record); so e^{ialpha B} ghat is not even in
Dom(S*), and Dom S_U <= Dom S* forces e^{ialpha B} Dom(S_U) not contained in Dom(S_U) for every extension U
and every alpha != 0 - uniform in U and alpha, no regularization, no domain-smoothing escape: B-flow is not
an observable of ext(S). This does not depend on positivity.

**T5 (residual orbit; bounded uniform non-selection).** By T2 the full-locality class is the orbit itself, so
the criterion class reduces R to the residual phase ambiguity of 154-155 (the orbit is exactly what 155's
U-blind triple cannot see either). Inside the orbit: sigma-regularity constrains at most the smoothness of
theta; tau-covariance selects nothing (empty, 154); phi-covariance is non-singleton (154); B-flow is undefined
across domains (T4). Hence bounded uniform non-selection below the orbit, with the criterion class named.
No point is distinguished and none is claimed to be.

**Literature.** No literature result is imported; no citation is added (citecheck N/A). The von Neumann
extension correspondence and the MASA/commutant fact are standard textbook content used as definitions and
elementary facts, marked established here by explicit derivation-in-place (commutant computation on the
labelled fibre space), not by citation.

**Falsifiable checks.** If any witness had failed W Wbar = I, or the defect identity failed at some (n,j),
the package would report the failure; all central tests pass (36/36 controls; 140 checks).

## Claim classification

| # | claim | tier |
|---|-------|------|
| 1 | W in R iff symmetric unitary in flip basis; all diagonal phases in R; 90-rotation not | established identity/derivation |
| 2 | Dec over label = commutant of label diagonal algebra; joint commutant = labelwise multipliers | established (standard fact + explicit check) |
| 3 | Dec_full cap R = phase orbit exactly | established derivation (conditional on record label set) |
| 4 | three one-sided witness classes, in R, pairwise distinct, outside orbit; sheet class only for even n | established derivation + numerics |
| 5 | sigma-regularity: empty action (smoothness) / equals sigma-locality (decomposition) | established |
| 6 | [B,S] = 2B^{n+1}D^m nonzero; [B,E] = 2B | established identity (sympy-verified) |
| 7 | (S*-i)ghat = 0 exact; commutator defect identity exact | established identity (sympy-verified n=1..4, j=0..1; general n,j by the same algebra) |
| 8 | e^{ialpha B} ghat not in L^2 for alpha != 0, n >= 1 (p = -n-3) | established computation on record's fibre measure |
| 9 | e^{ialpha B} Dom(S_U) not subset Dom(S_U) for all U, all alpha != 0; B-flow selects nothing | conditional result on 7-8 (exact) |
| 10 | tau-fixed empty, phi-fixed non-singleton | input: integrated 154 record (re-read this session) |
| 11 | no point of R selected beyond the phase orbit by the named criteria | conditional result (T2-T5): bounded uniform non-selection |
| 12 | circle label with constant defect measure exists as claimed for the y-witness | input from record's label structure (payload phrased conditionally on it) |
| 13 | Problem A | OPEN, CRITICAL PATH, PROGRAMME CONDITIONAL - unchanged; nothing here closes it |

## Proposed changes

File `chapters/appH-microscopic-proofs.tex` - ONE purely additive insertion, no existing sentence altered,
moved or deleted; no stale passages created (the paragraph is consistent with L361 reality sentence and
L374 phi sentence by construction, extending the 154 record).

Anchor (verified unique at live byte 60,516, PRE line 401; the bare `\paragraph{Missing step.}` line occurs
9x and is never the anchor): first line `\paragraph{Missing step.}` CRLF, second line begins
`An error-controlled identification`. Boundary kept: item-155 paragraph above and the entire Missing-step
paragraph below are unchanged. Splice immediately before the anchor (same placement convention as items
152-155).

Payload (bytes LF `payload_src_r1.tex` e854c34d1be54e9af3d23a94aaffa551ddd9a2ec / 2,841; CRLF INS
267dfa70aa1e96395d4c866f75b92de2160b7a6b / 2,859):

```latex
\paragraph{Non-positivity criteria on the full reality class: locality cuts it to the phase orbit, and the flow of \(B\) is not an extension selector.}
On this background, with this density and core, write the full reality class of \(\mathrm{ext}(S)\) as \(\mathcal R=\{WU_0: W\ \text{unitary},\ W\bar W=\mathrm{id}\}\), the bar being entrywise conjugation in the flip basis.
Then \(C_-U_0\) is plain conjugation \(J\) of defect data and \(W\in\mathcal R\) iff \(WJW=J\), equivalently \(W\) is a symmetric unitary in a real basis.
Decomposability over a label is commutation with the diagonal algebra of that label, and the joint commutant of the label algebras of \(s\), \(y\), \(\sigma\) and the sheet index is the algebra of labelwise multipliers.
Every diagonal unitary obeys \(W\bar W=\mathrm{id}\), so locality in all labels cuts \(\mathcal R\) to exactly the phase orbit \(\{M_{e^{\mathrm i\theta}}U_0\}\), \(\theta\) real on label space.
Dropping one locality condition strictly enlarges the class: a reflection of a circle label on which the defect measure is constant, a transposition of the two sheets where they coexist for even \(n\) with equal fibre weight \(|\nu_+|^{-1}\), and the band involution \(\sigma\mapsto(c^{m+1}+d^{m+1}-\sigma^{m+1})^{1/(m+1)}\) of the weight \(|\sigma|^m\mathrm d\sigma\) are each real involutive relabellings, hence in \(\mathcal R\), and each fails exactly one locality condition.
The resulting one-sided classes are pairwise distinct, and the sheet class is present only when two sheets coexist.
Read as a smoothness condition on the \(\sigma\)-symbol, \(\sigma\)-regularity does not cut these witnesses, whose symbols are constant and which are not phases.
Read as decomposability in \(\sigma\) it coincides with the \(\sigma\)-locality condition.
For the flow of \(B\) the obstruction is uniform: \([B,S]=2B^{n+1}D^m\neq0\), and for \(\hat g\in\ker(S^*-\mathrm i)\), with \(\bar q=4^n(-1)^ns^n(-\mathrm i\sigma)^me^{2nt}\),
\[
(S^*-\mathrm i)(e^{\mathrm i\alpha B}\hat g)=-8\mathrm i\alpha s\,\bar q\,e^{2t}\,e^{\mathrm i\alpha B}\hat g,
\]
whose right-hand side is not square integrable at the puncture for any \(\alpha\neq0\) and any \(n\ge1\), while \(\hat g\) itself is, so \(e^{\mathrm i\alpha B}\mathrm{Dom}(S_U)\) is not contained in \(\mathrm{Dom}(S_U)\) for every extension \(U\): \(B\)-flow behaviour selects no subclass of \(\mathrm{ext}(S)\), within or across \(\mathcal R\).
The \(\tau\)- and \(\varphi\)-flows do act on \(\mathrm{ext}(S)\), but the \(\tau\)-fixed class is empty and the \(\varphi\)-fixed class non-singleton, and \(\sigma\)-regularity constrains at most the smoothness of \(\theta\), so within these criteria no point of the residual phase orbit is distinguished.
These statements are exact for this background and this density only, and do not close Problem~A.
```

Spliced file: `appH-spliced-r1.tex` 0595bd00a5c5c47a1abe4fd8f8d3a525afab8427 / 1,005,703 B
(= PRE + 2,859, byte-exact identity `post == pre[:60516] + INS + pre[60516:]` asserted by the generator).
Closer token `do not close Problem~A.` 7 -> 8 (delta +1; absolute 8 is the POST count).

Guards beyond the kit standard set (in the generator, each with its own FIRED control):
`ban-hash-form` (re-import of `W\#`), `ban-CWC`, `ban-even-in` ("even in" withdrawn condition), `ban-WWW`,
`ban-status-tokens`, `ban-ref-cite` (any ref/cite), `ban-assumption` (`ass:dictionary`); token pins
{\bar:4, \sigma:11, \alpha:5, \neq:2, \varphi:2, \tau:2, \theta:3, \nu:1, \hat:4}.

## Verification scripts

All in this folder; reproducible commands and expected invariants:

1. `python -I verify_156.py` (b34a2c430789894de6fe40bae4ee4b1b699f6fe9 / 10,792) - expected last lines
   `FIRED = 36 / 36`, `ALL PASS`, rc = 0; saved `verify_156.out` (352ecfd9... / 4,984): 140 `OK`, 36
   `CTRL-FIRED`, 0 `CTRL-DEAD`. Sections: A nu/support/multiplicities (n=1..4, j=0..3, s=+-1); B flip-basis
   structure with 4 teeth (generic unitary, 90-rotation, wrong-bar on phases); C locality = diagonal-algebra
   commutant (diagonal phases pass; witnesses fire non-locality controls; single off-diagonal entry detected;
   labels separate points); D sigma-regularity constant-symbol witness; E sympy: [B,E]=2B, defect kernel exact,
   B-flow defect identity exact (n=1..4, j=0..1), alpha=0 collapse and perturbed-multiplier controls,
   divergence exponent, [B,S] identity + nonzero control; F phase-multiplier commutator identity, locality-
   profile invariance left/right, R-INSTABILITY of generic phases (2 controls that must fire),
   invariant-phase subgroup in R.
2. `python -I make_payload_r1.py` (94c7f26996b7fe3cb86d35ff1d3b44eb3f311816 / 3,806) - expected:
   `ESCAPE-SURVIVAL-OK`, `TOKEN-PINS-OK`, `payload guards: CLEAN`, 23 standard `CTRL-FIRED` (kit
   `check_payload`), `CTRL-CUSTOM = 9 / 9`, 0 DEAD, `PRE-OK ... 687abc1b... 1002844 B`,
   `INS sha1 267dfa70... 2859 B CRLF=17`, `POST sha1 0595bd00... 1005703 B`, anchor line 401 byte 60516,
   `CLOSER-DATA-OK 7 -> 8`, `DONE`. Saved `make_payload_r1.out` (0a03a014... / 897) and full console
   `make_run_r1.stdout` (4295b6f2... / 1,771). Two auditable fixers preserved: `fix_hash_regex_r1.py`
   (788bfde0.../666), `fix_out_write_r1.py` (ee3b057b.../831) - both postdates of heredoc backslash-eating
   and a bytes-mode argument; the live generator bytes above are post-fix.
3. `python -I token_count_r1.py` (0317e296.../885) - expected `maxinline 61`, `ninline 48`
   (paren-pair superset), `closer 1`, inline delimiters 44/44, display 1/1.
4. Certificate (out of repo): `python -I scripts/payload_kit.py cert "C:/Users/redgi/AppData/Local/Temp/cert156" chapters/appH-microscopic-proofs.tex=<abs>/appH-spliced-r1.tex --probe "relabellings" --probe "extension selector"`
   - expected `CERT PASS`, rc=[0,0,0,0], 0 undefined refs/cites/multiply, `Overfull hbox: total 0, > 2.0pt 0,
   max 0.000pt`, 483 pages, probes 1 and 1, git-diff-check control FIRED, scratch removed. Saved
   `cert_r1.out` (431d26f6.../710). Baseline note: item-155's certified spliced tree was 483 pp; this payload
   lands at 483 pp as well (0 Overfull >= 2pt; right-margin clean).

Tool output is a check, not a proof: the derivations are in T1-T5; the scripts test parameter coverage
(n >= 1, m odd via j, s = +-1, counterexample teeth) per the item-117 lesson, and every hygiene guard has a
fired positive control per item-144.

## Decisions Taken

1. **Permutation vs diagonal commutant for locality.** Chose diagonal label multipliers (the actual Dec /
   decomposability definition). Rejected: permutation-matrix commutation (wrongly rejects diagonal phases;
   discovered as a failing check `C-phase-fully-local`).
2. **Phase-saturation of R.** My working-notes claim "criteria invariant under left multiplication by
   phases" was REFUTED by injected numerics (`F-leftT-not-in-R` fires): generic phase multiplication leaves R.
   Chosen replacement: orbit = Dec_full cap R exactly + profile invariance + invariant-phase subgroup teeth;
   rejected: keeping a false group-closure statement.
3. **y-witness specificity.** Stated as "reflection of a circle label on which the defect measure is
   constant" instead of naming a coordinate whose measure-uniformity I have not verified in the record.
   Rejected: asserting uniformity of a specific label without a source line.
4. **sigma-regularity reading.** Both readings reported (smoothness: empty; decomposition: = sigma-locality);
   rejected: choosing one silently.
5. **Probe words** `relabellings` / `extension selector` (zero hits in live appH; single-word immune to
   pdftotext wrapping).
6. **No manuscript labels/refs, no bib changes** (payload has zero cite commands; citecheck N/A).

## Milestone assessment

Routine. No MILESTONE.md trigger: no critical-path problem is closed, no missing link is claimed closed
without new inputs; the package delivers edge-level selection data plus a bounded uniform non-selection.

## Status-label recommendation

Current critical-path set re-derived from the live Chapter 17 criterion / problem-ledger appendix as of this
tree: A, B, C, D1, E, F, G-derived, N (H, I, J optional within scope). Affected labels: NONE. No status,
priority or completion label is changed, and no label change is requested. Problem A remains OPEN /
CRITICAL PATH / PROGRAMME CONDITIONAL.

## Author decision needed

None.

## Remaining open step

To go beyond the phase orbit one needs a criterion that breaks the phase degeneracy without positivity: e.g.
a matrix-side object carrying weight on the phase field theta (155 proved the measure triple itself is
U-blind), a semigroup/dynamical condition on the extensions, or subleading-order data. Also: the locality
theorem is stated for the label set {s, y, sigma, sheet} as recorded; if the microscopic theory refines the
label space, the commutant claim must be recomputed. The residual orbit is exactly {M_e^{itheta}U0} with
154's no-distinguished-point results on tau/phi; Problem A (general matrix-to-modular map) is untouched and
remains the gating target.

## Special instructions for the gatekeeper

- Re-derive T1 (symmetric-unitary equivalence) and T4's defect identity independently; re-run sections A-F of
  `verify_156.py` and `make_payload_r1.py`; re-run the certificate against the CURRENT live tree (abort and
  re-anchor on drift from 687abc1b.../1,002,844).
- Do not read the payload as claiming a distinguished extension, as asserting anything about labels beyond
  "there is a circle label with constant defect measure" for the witness, or as any closure of Problem A.
- The payload must not be quoted with the withdrawn forms; guard `ban-hash-form` etc. only protects the
  payload, not downstream records.
- Heredoc backslash-eating struck twice this session (see fixers): regenerate from the files with `-I`, do
  not retype scripts through shells.
- Scope limit the B-flow result when citing: failure to preserve Dom(S_U) for all U, all alpha != 0, on this
  background/density/core and monomial S = G_{n,j,n+1}; it is a uniform non-selector, not an operator-level
  statement about other backgrounds.

## Residual work

1. Phase-degeneracy breaker: matrix-side object weighting theta, or dynamical/semigroup condition (upstream:
   Problem A's map itself; nothing in 155 supplies it - src: 155 review "Avenues" 2, 5).
2. If the label space is refined by the microscopic theory, recompute the joint commutant (T2 is label-set
   conditional).
3. Extend the B-flow domain-failure test to mixed/lower-order dressings (H1 class of 154) where the defect
   profile changes - the current proof is monomial-specific only in the exponent bookkeeping, the mechanism
   is general.

## For the pathfinder

- This edge is satisfied: selection data delivered (orbit cut) plus bounded uniform non-selection under the
  named criteria; do not queue a repeat edge of the same criterion class (src: this review's Result 1-5;
  154 review-r4 avenue list item (1), 155 review-r1 avenue list item (1), both pointing here).
- Queue next (ranked, derivation-first): (i) phase-degeneracy breaker fed by any new matrix-side structure
  (gates the residual orbit; src: appH 155 paragraph, "U-blind"); (ii) H1 mixed-dressing sector of 154,
  where both the two-signed core form (155 exclusion) and the monomial defect profile used here change
  (positive-aimed: the commutator/defect machinery of T4 is reusable verbatim once qbar changes); (iii)
  finite-measure-distance backgrounds where 153's no-trace fact fails (src: 155 avenue 3).
- Keep the withdrawn forms (`W#=CWC`, "theta even in sigma") out of `frontier.yaml` (binding, 154 r4 note);
  carry the reality class only as `WWbar=I` / symmetric-unitary-in-flip-basis wording.

## Artifact hashes (folder)

```
appH-spliced-r1.tex    0595bd00a5c5c47a1abe4fd8f8d3a525afab8427 1005703
cert_r1.out            431d26f6990392334c00acc4cad2c416f1107be3     710
fix_hash_regex_r1.py   788bfde0fc88876b8391381eae8a7d1d10969a31     666
fix_out_write_r1.py    ee3b057b9f5f83d3543d54f00857bc771f3a4cea     831
make_payload_r1.out    0a03a014644fe845712e241926089ee99b57fd44     897
make_payload_r1.py     94c7f26996b7fe3cb86d35ff1d3b44eb3f311816    3806
make_run_r1.stdout     4295b6f26e9bf6c9b7118f61d966d2f7e10f57f9    1771
payload_src_r1.tex     e854c34d1be54e9af3d23a94aaffa551ddd9a2ec    2841
token_count_r1.py      0317e296ae7c50472cb41152577126714807a7e6     885
verify_156.out         352ecfd9c9d5bfff0721b0b0f9cd47aa940c8b2e    4984
verify_156.py          b34a2c430789894de6fe40bae4ee4b1b699f6fe9   10792
```
