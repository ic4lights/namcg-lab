# Proposal 293-fund-selection-input, round 2  [STRUCTURAL - author only]

**Recommendation (one line):** adopt the Weyl-functional-calculus projection P_omega as the definition of the
Presentation-A fluctuation-space projection on nonconstant backgrounds (E1, review-r1 R1 with its hypotheses), with
its supporting appH paragraph (E2) and the consistency edits R1b, R6, R7 and the optional echoes O1, O2; pair it
with dispatch decisions D3/D4 only. It is a definitional choice, not a derivation of any critical-path target.

## Response to review-r1 (finding -> change)

| finding | where | r2 change |
|---|---|---|
| M1 (F4, P3-1, P4-3, P5-2) domain / bounded-region hypotheses | ch06 E1; appH E2 opening, (i), closer | E1 replaced by **R1** (one repair, below); E2 opening replaced by **R2**; (i) gains the bounded-open clause of R2; closer replaced by **R5** (one clarification, below) |
| M2 square-integrability of A | appH E2 (ii), (iii) | **R3** in (ii) ("with square-integrable A and F = dA"); **R4** in (iii) ("Since A - dG is square-integrable and ...") |
| F2 (F = dA) | E2 (ii) | in R3 |
| F3 (Duhamel s collides with item 203's s) | E2 (iii) display | s -> tau (R4); item 203's `(J-M)_s` kept |
| P2-3 (rename n and the two c's) | E2 | n -> m (R2), affine c -> p (R2), amplitude c -> zeta (R4) |
| P4-4, P5-3 (f clashes with F's f(rho); hat -> tilde) | E1, E2 | f -> omega, hat f -> widetilde omega, P_f -> P_omega, D_f -> D_omega throughout; item 205's `\mathcal M_f`, `\mathcal J_f` notation kept (rename guard in the generator) |
| P5-1 ("the cut" undefined in ch06) | E1 | R1 says "the projection that restricts the fluctuations" |
| P5-4 (selection sentence reads as competing cut) | ch06 next sentence | **R1b** (both replacements) |
| P2-4 (why P_omega) | E2 closer | **R5** |
| F1 (appH L2300) | appH | **R6** |
| P2-1 (appH L3620) | appH | **R7** |
| F5 (optional) | E2 (iii) | **included** (end of the R4 sentence) |
| P2-2 / O1 (optional) | appH L3408 | **included** |
| P4-1 / O2 (optional) | appH L8889 | **included** |
| P3-3 (L5656) | - | left to the batched-corrections queue, as the review directs |
| m1 (pack) | verify_293_r2.py | C5 at n = 90 / cut 400 with a convergence check, asserted at 1e-9; C6 witnesses asserted; off-default set; five teeth controls |
| prose: "selection-free cut for H_D" (P2-5, P3-2) | this file | removed; E1 is a fluctuation-space cut, not a slice cut, and supplies no cut for H_D by itself |
| prose: "0.85 factor = honest form of f-dependence" (P2-4) | this file | removed; see Research and reasoning |
| P3-5, P5-6, P5-9, P2-7 | - | not in this package (batched-corrections queue) |
| records P2-6, P2-7, P3-4, P4-5, P5-7, P5-8 | - | acknowledged; P3-4 (no reflection/pairing), P5-5 (no non-affine covariance) and P5-8 (no Weyl map of ch17) are written into "Not established" below |

**Deviations from the review's verbatim snippets (two, both explained):**

1. **R1, grammatical repair.** In R1 as given, the clause after the colon has no subject before the display:
   "for a bounded open region R and a real function omega with ... and {omega > 1/2} = R, \[ P_omega = ... \] on the
   Hilbert--Schmidt fluctuations needs no selected tuple". r2 inserts "the projection" on its own line before `\[`
   (as r1 had). No other byte of R1 changes; the generator rebuilds R1 verbatim (sha1 eae57ea6..., 1139 B LF) and
   asserts that r2's E1 differs from it by exactly this insertion.
2. **R5, disambiguation.** R5 as given names "the spectral projection of the Jordan operator of the Weyl-quantised
   indicator" as a cut without a selected tuple. In E2 the notation kept from item 205 is the Weyl calculus *of the
   Darboux tuple x* (appH L2418: `\mathcal J_f` is the Jordan operator of a symbol f in the calculus of x), and the
   L2529 computation uses that calculus; read with that notation the example would need a tuple and the clause
   would be false. r2 writes "the spectral projection of the Jordan operator of \(\omega\) Weyl-quantised with the
   coordinate matrices", which uses X alone (Weyl quantisation `int omega~(k) e^{ik.X} d^mk/(2pi)^m`, bounded
   for integrable omega~, then its Jordan operator) and is the selection-free member the review intends. It does
   not reproduce 1_R(J) for commuting J (its eigenvalues are (omega(a) + omega(b))/2, not omega((a + b)/2)), so
   the discriminating clause of R5 remains true. Using omega instead of the indicator also avoids the
   non-integrable Fourier transform of an indicator.

## Result / negative result (what is established; no overclaiming)

Established (exact), for coordinate matrices whose every k.X is self-adjoint with k -> e^{ik.X} strongly
continuous (in particular the Hilbert-Schmidt class of item 196 (ii), finite matrices, and the rank-4 point):

1. omega(J) phi = int omega~(k) W_k phi W_k d^mk/(2pi)^m, W_k = e^{ik.X/2}, is a bounded self-adjoint operator on the
   Hilbert-Schmidt fluctuations that commutes with phi -> phi^dagger, built from X alone (no selected tuple, no
   form on the indices); it is covariant under Ad_U and under every real affine map (any invertible M, det M < 0
   included); it equals the joint calculus when the J commute, so P_omega = 1_R(J) there, R = {omega > 1/2} open
   and bounded; every bounded open R arises. Half-spaces, wedges and the single-J half-line cut are not in the
   family.

Established at first order (Euclidean section; Hilbert-Schmidt class of items 196/203; square-integrable A and dG):

2. A change of tuple acts on X's first-order data as A -> A - dG (F = dA unchanged).
3. omega(J^X) - omega(J'_G) = eps D_omega[(J-M)_{theta_0(A-dG)}] + O(eps^2); nonzero for F != 0, which in the
   item-202 class means X is not stationary (off shell). The exact plane-wave support formula holds: the operator
   difference lives on the transition layer of omega thickened by |theta_0 q|/2 per Fourier component.

Counterexample recorded (review-r1): constant F != 0 with affine A (not square-integrable) gives no residual; the
non-removability in 3 is a statement in the square-integrable class only, which r2 now states.

**Not established:** P_omega at first order; the omega-dependence of replica data; the slice, momenta, state or
algebra on nonconstant backgrounds - E1 is a fluctuation-space cut, not a slice cut, and does not by itself supply
a cut for H_D; ch17's Weyl map or any item of the A criterion; covariance under non-affine relabellings (so no
diffeomorphism covariance); any reflection or pairing; the identification of R with a diamond (still
ass:emergent-op); that B's chart-wedge c_A results hold for the def:rhoD algebra built on P_omega; orders beyond the
first; Problem A's Missing step.

## Target and status (problem(s), current problem-ledger appendix status/priority, original target, dependencies)

Unchanged from r1, re-read against the live PREs (verbatim, appH):
- Problem A (L15-20): "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME
  CONDITIONAL." Original target: the Missing step (L2595-2602) and the ch17 A criterion (ass:dictionary derived,
  ch17 L714-716). Neither E1 nor E2 claims progress on either.
- Problem B (L2608-2610) and G (L8855-8858): OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL; untouched.
- Gating (re-derived in r1, unchanged): the def:rhoD algebra on nonconstant backgrounds is upstream of A's Missing
  step (H_D) and of B's c_ent (ch17 L134-138); O1-a bears on B's c_ent and G's alpha_0 / sigma (appH L8908-8915).
- Rule-1 discrepancy (D6): four non-identical statements of A's target - ch17 L387-402 / L714-716; appH L12,
  L15-20, L2595-2602; ch18 L47-48, L66-67; ch06 L145 (review-r1 list; reported, not resolved).

## Source reading (what was read in full vs skimmed; digest status)

- Live PREs re-hashed by raw-byte sha1 before any work: ch06 36b2a4de6f2d7bc564d6a0f235b614c683673906 / 25740;
  appH 475b4842d060c3327152dbbce90be1c8f381b57b / 1648203 (both match the pins; re-asserted by the generator).
- **Read in full this round:** review-r1.md; proposal-r1.md; make_payload_r1.py and its output; both r1 payload
  sources; verify_293.py; ch06 L120-170 (sec:ch6-modular, the Presentation-A clause, def:rhoD); appH L2190-2215
  (item 196 (i)-(ii) opening), L2296-2301 (R6 context), L2346-2379 (item 202, incl. the off-shell statement
  L2377-2378 that supports F5), L2416-2418 (item 205 notation `\mathcal M_f`, `\mathcal J_f`), L2520-2540 (item
  205 (iii) computations incl. L2529 and the closers), L3400-3410 (O1 context), L3614-3623 (R7 context),
  L8880-8895 (O2 context). ch06 grep for `\omega` / `\widetilde` (no clash; ch06 L462 already uses
  `\widetilde f(k)` for a Fourier transform).
- r1's targeted reads stand for the remaining passages (listed in proposal-r1.md). No full scan by me: "digest +
  targeted reads". The gatekeeper's r1 full scan (manifest 30/30) is the gatekeeper's, not mine.

## Core-aspect register delta (aspects examined/changed; file:line; dependents)

r1's register (CA1-CA9) stands, with these deltas:

| id | change in r2 |
|---|---|
| CA1 (ch06 Presentation-A clause, L143-153) | E1 now carries its hypotheses (self-adjoint k.X, strong continuity, HS fluctuations, bounded open R) and names the object "the projection that restricts the fluctuations"; the following selection sentence is marked "different, selection-based" (R1b) |
| CA6 (S_h selection, appH L2210-2344) | L2300's "the cut" now "the Darboux-tuple cut" (R6); classification unchanged (auxiliary device if D3 is approved) |
| CA7 (B Jordan cut, nonconstant clause, appH L3404-3408) | O1 echo: the Weyl calculus needs no further data but does not construct A^J_D |
| CA10 (new) B's region-chart sentence, appH L3618-3620 | R7: "the algebra A^J_D not being constructed away from the constant block" (was "the Jordan cut not being constructed", which E1 makes stale) |
| CA11 (new) G's Presentation-A exit (i), appH L8885-8893 | O2 echo: the projection on nonconstant backgrounds is fixed by the Weyl calculus with a dependence on the cut function |

New flag (mode R content): E1's family contains only bounded regions; any later use of unbounded regions (wedges,
half-spaces, Rindler-type cuts) on nonconstant backgrounds is not covered by P_omega.

## Research and reasoning (the derivation or obstruction chain; literature checked vs not verified)

The derivations are those of r1, independently re-derived in review-r1 (Checks performed), with the hypotheses
now explicit:
- **Domain (M1).** For unbounded non-commuting X^mu, self-adjointness of each component does not give self-adjoint
  k.X or strong continuity of k -> e^{ik.X}, which the Bochner integral needs. Both hold when X - x is bounded
  (Kato-Rellich; norm-convergent Dyson series), for finite matrices, and at the rank-4 point; they are untreated in
  the first-order equivariant class (appH L7104-7189). Defining omega(J) through phi -> W_k phi W_k avoids needing
  a common domain for the J_mu. On HS fluctuations phi -> W phi W is unitary, so P_omega is an orthogonal projection.
- **Bounded regions.** omega~ in L^1 gives omega in C_0 (Riemann-Lebesgue), so R = {omega > 1/2} is open and
  bounded; conversely omega = (1/2 + h) psi realises any bounded open R (review-r1).
- **Square-integrability (M2).** The step "(J-M)_g = 0 only if g = 0" uses g in L^2 (plane-wave factor
  cos(z/2) - 1, null zero set for nondegenerate theta_0). With affine A (constant F) both (J-M)_{theta A} and
  [J^X_mu, J^X_nu] = (1/4) ad_C vanish, so the claim needs A - dG in L^2, now stated.
- **F5.** appH L2377-2378: in the class of (ii) of the Darboux-tuple paragraph, at first order on the Euclidean
  section, the only square-integrable solution of the equation of motion is F = 0, and for F != 0 the Gaussian
  integral about X is taken off shell. Including the clause keeps the non-removability statement from being read as
  a statement about stationary backgrounds.
- **The 0.85 factor (r1 prose withdrawn).** Item 205 (iii) (L2529) compares, for one ellipse, the dressed
  Darboux-tuple cut with the spectral projection of the Jordan operator of the indicator in the calculus of x; the
  factor 0.85 is a ratio of delta S_N between those two cuts. It is not a computation of the omega-dependence of
  P_omega and says nothing about it; r1's reading is withdrawn.
- **Why P_omega among selection-free cuts (P2-4).** At least one other selection-free cut exists (the spectral
  projection of the Jordan operator of omega Weyl-quantised with X). P_omega is singled out by reproducing the
  integrated constant-block definition 1_R(J) exactly when the J commute; this is a criterion, not a derivation,
  and remains part of D1.

Literature: unchanged from r1; Anderson (1969) and the scout's arXiv items are background only, not in the payload,
not independently verified by the gatekeeper; nothing in the payload rests on them.

## Claim classification (established / conditional / input / conjecture / unresolved)

- Established identity (exact, under the stated domain hypothesis): all of (i), including bounded-openness and
  realisability of R.
- Established at first order (formal in the sense of items 203/205), in the HS class with square-integrable A, dG:
  (ii); the difference formula and non-removability in (iii); the exact plane-wave support formula.
- Definitional (author decision): E1 (P_omega on nonconstant backgrounds; omega a declared choice).
- Input (unchanged): ass:emergent-op, ass:lorentzian for the diamond identification; the kernel about X and
  differentiable F of items 203-206.
- Conjecture (not in payload): that the L_UV^2 coefficient of the replica entropy of P_omega is omega-independent for
  smooth omega (O1-a).
- Unresolved: P_omega at first order; replica data; slice/momenta/state/algebra; the domain hypothesis in the
  first-order equivariant class; the Missing step.

## Structural impact and compatibility ledger (commitments preserved by derivation / conditionally / at risk; downstream stale passages)

| commitment (current manuscript) | source | status under E1 (r2) | new obligation |
|---|---|---|---|
| Metric emergent; diamonds from the emergent metric | ch06 L90-94, ass:EE | preserved by derivation: P_omega uses X only | none |
| Presentation-A algebra fixed by coordinate matrices alone, without ass:dictionary | ch06 L127-130 | preserved by derivation | none |
| Constant-block definition (ordinal 195) | ch06 L131-142 | preserved by derivation: P_omega = 1_R(J) when J commute, R bounded open | none (the constant-block definition itself is untouched and keeps its own region class) |
| Gauge covariance of the cut (item 196) | appH L2196-2206 | preserved by derivation (Ad_U) | none |
| Lorentzian signature to be derived (Problem E) | ch17 L404-410 | preserved: no form enters; affine covariance incl. boosts and det M < 0 | none |
| Domain of the definition | new in E1 | preserved conditionally: holds in the HS class, for finite matrices, at the rank-4 point | verify self-adjoint k.X and strong continuity in any class where P_omega is used (first-order equivariant class L7104-7189 untreated) |
| Region class | new in E1 | bounded open regions only | any use of unbounded regions on nonconstant backgrounds needs a separate definition |
| Region-diamond identification | ch06 L151-155, appH L3414-3416 | preserved conditionally (ass:emergent-op, ass:lorentzian unchanged) | unchanged |
| ch17 matrix-derived criterion; no closure by scope | ch17 L64-77, L707-735 | preserved: nothing closed, no label touched | none |
| B's c_ent = c_T on the def:rhoD algebra (D3) | ch17 L131-138 | conditionally preserved: on nonconstant backgrounds defined relative to omega | O1-a (omega-independence of the L_UV^2 coefficient) or O1-b (a derived map omega -> F's regulator); a supplied map would be closure by scope |
| Low-energy Lorentzian GR recovery | ch17 L707-735 | not affected (no chain uses the nonconstant cut yet) | none |

**Downstream.** Passages E1 makes stale are fixed in this package: appH L2300 (R6), L3620 (R7), ch06 selection
sentence (R1b). Echoes O1 (L3408) and O2 (L8889) are true without the edits but describe the nonconstant cut
without E1; included. Left for the batch: P3-3 (L5656), P3-5, P5-6, P5-9, P2-7. No \ref breaks; no label added
(the only new \ref, sec:ch6-modular in O1, is verified); no lemma hypothesis changes. Ledger context: ## 195,
## 196-206.

## Proposed changes (exact anchors, fenced latex blocks; what is kept; retirement/redaction list)

All bytes are produced by `make_payload_r2.py` from the hash-pinned r1 sources plus the listed edits; the
generator's reverse-diff check recovers the r1 sources byte for byte. Every OLD below occurs exactly once in the
live PRE (asserted), and every NEW occurs exactly once in POST.

### ch06 - PRE 36b2a4de6f2d7bc564d6a0f235b614c683673906 / 25740 B

**E1 (replace_once).** OLD = `old_ch06_r1.tex` -> CRLF, 137 B, sha1 2f34e8cdd14ca4c220951106e5c57c9fa52f9e86
(ch06 L143-145, preceded by "algebra under the matrix gauge transformations. ", followed by
"Section~\ref{sec:status-A} records, under a selection taken as an"):

```latex
On nonconstant
backgrounds the \(J_\mu\) do not all commute and the algebra is not
constructed; constructing it is part of Problem~A.
```

NEW = `payload_ch06_r2.crlf.tex`, 1176 B CRLF, sha1 e7830b07c316e2111bb367c746a55814ecc1db6d (source
`payload_src_ch06_r2.tex`, sha1 60fa7ca33d455bcd4121ed7694aca80b7c7c54b6, 1154 B LF):

```latex
On nonconstant
backgrounds the \(J_\mu\) do not all commute. For \(m\) coordinate
matrices for which every \(k\cdot\hat X\) is self-adjoint, with
\(e^{\mathrm ik\cdot\hat X}\) strongly continuous in \(k\), the
projection that restricts the fluctuations is defined there by the
Weyl functional calculus of their \(J_\mu\), chosen because it equals
the joint spectral projection when they commute; it uses the
coordinate matrices alone: for a bounded open region
\(R\subset\mathbb R^m\) and a real function \(\omega\) with integrable
Fourier transform \(\widetilde\omega\) and \(\{\omega>\tfrac12\}=R\),
the projection
\[
  P_\omega=1_{(1/2,\infty)}\bigl(\omega(J)\bigr),\qquad
  \omega(J)\phi=\int\frac{\mathrm d^mk}{(2\pi)^m}\,\widetilde\omega(k)\,
  W_k\phi W_k,\quad W_k=e^{\mathrm ik\cdot\hat X/2},
\]
on the Hilbert--Schmidt fluctuations needs no selected tuple and no
form on the indices, and it equals \(1_R(J)\) when the \(J_\mu\)
commute. Its dependence on \(\omega\) is a choice of that projection.
The slice, the momenta and the state on such backgrounds, and with
them the algebra, are not constructed; constructing them is part of
Problem~A.
```

**R1b-1 (replace_once, after E1).** OLD (51 B, sha1 362bfd0238e7162f521e86de3552957dc8a17ee8)
`a\r\nfirst-order construction of a commuting dressing` -> NEW (78 B, sha1
4d4e05659c2a370e75fdfb48a007e7bfbd69bf12) `a different,\r\nselection-based first-order construction of a commuting
dressing`.

**R1b-2 (replace_once).** OLD (46 B, sha1 6b01b550b2f9a2fa7cf1bf46decf6cc142ba1d83)
`Identifying the\r\nregion with the maximal slice` -> NEW (49 B, sha1 379e170ca95daba9c0c4ea19fed3e065855ff35f)
`Identifying these\r\nregions with the maximal slice`.

**POST ch06: ab03e6b0e16d07b88fc5648bd5d64d63ccaa0611 / 26809 B** (= `ch06-entanglement-equilibrium-spliced-r2.tex`;
25740 - 137 + 1176 + 27 + 3).

### appH - PRE 475b4842d060c3327152dbbce90be1c8f381b57b / 1648203 B

Applied in this order: R6, R7, O1, O2 (replace_once on PRE; live line of each OLD asserted), then the E2 splice.

**R6 (L2300).** `is a datum of the cut and of its region algebras` (48 B, sha1 8aa3e39a...) ->
`is a datum of the Darboux-tuple cut and of its region algebras` (62 B, sha1 ae01f327...).

**R7 (L3620).** `the Jordan cut not being constructed away from the constant block` (65 B, sha1 8144b2e9...) ->
`the algebra \(\mathcal A^J_D\) not being constructed away from the constant block` (81 B, sha1 69308be1...).

**O1 (L3408, optional, included).** `and it is not constructed here.` (31 B, sha1 c6f8015d...) ->
`and it is not constructed here; the Weyl functional calculus of Section~\ref{sec:ch6-modular} needs no such data
but does not construct \(\mathcal A^J_D\).` (155 B, one line, sha1 2f4c7c0e...).

**O2 (L8889, optional, included).** OLD (89 B, sha1 a31a890d...):

```latex
on nonconstant backgrounds it is not
constructed, and Section~\ref{sec:status-A} records
```

NEW (226 B CRLF, sha1 cd1520e7...):

```latex
on nonconstant backgrounds it is not
constructed, that section fixes the projection there by the Weyl functional
calculus of the Jordan operators with a dependence on the cut function, and
Section~\ref{sec:status-A} records
```

**E2 (insert before A's Missing step).** Anchor (full form, once; the bare `\paragraph{Missing step.}` is not
unique): `\paragraph{Missing step.}\r\nAn error-controlled identification of the algebraic inclusion generated`,
directly preceded by the item-206 closer "...derive the dictionary assumption, and close nothing in Problem~A." and a
blank line (asserted on the post-R6/R7/O1/O2 bytes). Splice `replace(anchor, INS + anchor, 1)`.
INS = `payload_appH_r2.crlf.tex`, 6715 B, 56 CRLF, sha1 916f03f92d6454348e7e0e88be80d5d14e6db612 (source
`payload_src_appH_r2.tex`, sha1 a58aee95c0505cd947f461733030f2daa94b7586, 6658 B LF). Payload at POST L2595-2650,
anchor at POST L2651.

```latex
\paragraph{A cut without a selected tuple: the Weyl functional calculus of the Jordan operators (derivation within the class; not closure).}
Keep the notation of the paragraph on the dependence of the replica data of the Darboux-tuple cut on the weights, with \(\mathcal M_f\), \(\mathcal J_f\) and the commuting dressings, on the Euclidean section unless stated.
For coordinate matrices \(X^\mu\), a tuple \(J=(J_{\mu_1},\dots,J_{\mu_m})\) of their Jordan operators on the Hilbert--Schmidt fluctuations such that every \(k\cdot X\), \(k\in\mathbb R^m\), is self-adjoint with \(e^{\mathrm ik\cdot X}\) strongly continuous in \(k\), and a real function \(\omega\) with integrable Fourier transform \(\widetilde\omega\), put
\[
  \omega(J)=\int\frac{\mathrm d^mk}{(2\pi)^m}\,\widetilde\omega(k)\,e^{\mathrm ik\cdot J},\qquad
  P_\omega=1_{(1/2,\infty)}\bigl(\omega(J)\bigr).
\]

(i) \emph{Exact properties.} Left and right multiplication by one self-adjoint matrix commute, and \(k\cdot J\) is the Jordan operator of \(k\cdot X\), so
\[
  e^{\mathrm ik\cdot J}\phi=W_k\,\phi\,W_k,\qquad W_k=e^{\mathrm ik\cdot X/2}.
\]
Hence \(\omega(J)\) is bounded, with norm at most \(\int\lvert\widetilde\omega\rvert\,\mathrm d^mk/(2\pi)^m\), self-adjoint, and it commutes with \(\phi\mapsto\phi^\dagger\).
When the \(J_\mu\) commute it is their joint spectral calculus, and \(P_\omega=1_R(J)\) for \(R=\{\omega>\tfrac12\}\), which is open and bounded since \(\omega\) is continuous and vanishes at infinity; every bounded open \(R\) arises so.
For every unitary \(U\), \(\omega(J^{UXU^*})=\mathrm{Ad}_U\,\omega(J^X)\,\mathrm{Ad}_U^{*}\).
For a real invertible matrix \(M\), a real vector \(p\) and \(a(y)=My+p\), the Jordan tuple of \(MX+p\) is \(MJ+p\), and
\[
  \omega\bigl(J^{MX+p}\bigr)=(\omega\circ a)\bigl(J^X\bigr).
\]
No tuple is selected and no form on the indices enters, so these statements hold on the Lorentzian section as on the Euclidean one.
When the \(J_\mu\) do not commute, \(\omega(J)^2\) differs from \((\omega^2)(J)\) in general and the spectrum of \(\omega(J)\) can leave the range of \(\omega\), so \(P_\omega\) depends on \(\omega\) and not only on \(R\).

(ii) \emph{The data of a tuple.} Let \(X^\mu=x^\mu+\epsilon\,\theta_0^{\mu\alpha}A_\alpha\) with square-integrable \(A\) and \(F=\mathrm dA\), and let \(G\) be self-adjoint with square-integrable \(\partial G\).
To first order the symbol of \(X\) in the Weyl calculus of \(e^{\mathrm i\epsilon G}xe^{-\mathrm i\epsilon G}\) is \(y+\epsilon\,\theta_0(A-\partial G)\).
A change of the tuple on the orbit therefore changes the first-order data of \(X\) in its calculus by the gauge transformation \(A\mapsto A-\partial G\), which leaves \(F\) unchanged; a datum of \(X\) invariant under it does not depend on the tuple at this order.

(iii) \emph{First order.} Write \(J'_G\) for the commuting dressing built from \(e^{\mathrm i\epsilon G}xe^{-\mathrm i\epsilon G}\), so that \(J'_h=J'_{G_h}\), and take the four \(J_\mu\).
To first order
\[
  J^X=\mathcal M_{x+\epsilon\theta_0A}+\epsilon\,(\mathcal J-\mathcal M)_{\theta_0A},\qquad
  J'_G=\mathcal M_{x+\epsilon\theta_0A}+\epsilon\,(\mathcal J-\mathcal M)_{\theta_0\partial G}.
\]
The Weyl calculus of commuting operators is their joint calculus, and its derivative at the tuple \(\mathcal M_x\) along \(V\) is
\[
  D_\omega[V]=\int\frac{\mathrm d^4k}{(2\pi)^4}\,\widetilde\omega(k)\int_0^1e^{\mathrm i\tau k\cdot\mathcal M_x}\,\mathrm ik\cdot V\,e^{\mathrm i(1-\tau)k\cdot\mathcal M_x}\,\mathrm d\tau ,
\]
the multiplication by \(v\cdot\partial\omega\) when \(V=\mathcal M_v\).
Hence
\[
  \omega(J^X)-\omega(J'_G)=\epsilon\,D_\omega\bigl[(\mathcal J-\mathcal M)_{\theta_0(A-\partial G)}\bigr]+O(\epsilon^2),
\]
both being \(\mathcal M_{\omega(x+\epsilon\theta_0A)}\) at leading order in derivatives, and \(\omega(J'_h)-\omega(J'_{h'})=\epsilon\,D_\omega[(\mathcal J-\mathcal M)_s]+O(\epsilon^2)\).
For \(g=e^{\mathrm iq\cdot y}\) the operator \((\mathcal J-\mathcal M)_g\) maps \(e^{\mathrm ik\cdot y}\) to \(\bigl(\cos\frac z2-1\bigr)e^{\mathrm i(k+q)\cdot y}\), with \(z=q_\alpha\theta_0^{\alpha\beta}k_\beta\), so for square-integrable \(g\) it vanishes only if \(g=0\).
Since \(A-\partial G\) is square-integrable and \(A-\partial G=0\) forces \(F=0\), for \(F\neq0\) no tuple of the orbit, whatever selects it, removes \((\mathcal J-\mathcal M)_{\theta_0(A-\partial G)}\); in the class of the paragraph on the Faddeev--Popov structure such \(X\) are not stationary.
For \(g^\mu=\zeta^\mu e^{\mathrm iq\cdot y}\) with constant \(\zeta\), \(b=\tfrac12\theta_0q\) and \(I_\pm(y)=\tfrac12\int_0^1(\zeta\cdot\partial\omega)(y\pm ub)\,\mathrm du\), exactly,
\[
  D_\omega\bigl[(\mathcal J-\mathcal M)_g\bigr]\phi(y)
  =e^{\mathrm iq\cdot y}\bigl(I_+(y)\,\phi(y+b)+I_-(y)\,\phi(y-b)-(\zeta\cdot\partial\omega)(y)\,\phi(y)\bigr).
\]
It vanishes at points whose distance from the support of \(\partial\omega\) exceeds \(\lvert b\rvert\): for \(\omega\) constant off a layer about \(\partial R\), the first-order difference between any two of these cut operators is supported on that layer thickened by \(\tfrac12\lvert\theta_0q\rvert\) for each Fourier component \(q\).

These are exact identities in (i), a first-order identity in (ii), and first-order statements with an exact plane-wave formula in (iii), with finite-matrix, quadrature and grid computations.
The Weyl functional calculus of the Jordan operators defines a cut of the fluctuation space from the coordinate matrices alone on every background where every \(k\cdot X\) is self-adjoint, singled out among cuts without a selected tuple, such as the spectral projection of the Jordan operator of \(\omega\) Weyl-quantised with the coordinate matrices, by reproducing \(1_R(J)\) when the \(J_\mu\) commute, covariant under unitary conjugation and under real affine maps of the coordinate matrices, with no selected tuple and no form, and with a dependence on \(\omega\).
At first order the commuting dressings, whatever selects their tuple, agree with it at leading order in derivatives and differ from it and from each other only through \(D_\omega\) applied to Moyal remainders, which is supported near the layer on which \(\omega\) varies.
They do not treat the projection \(P_\omega\) at first order, decide whether its replica data depend on \(\omega\), construct the slice, the canonical momenta, the state or the algebra on nonconstant backgrounds, treat orders beyond the first, the electric centre or a gauge-invariant subalgebra, identify the regions with diamonds without Assumption~\ref{ass:emergent-op}, derive the dictionary assumption, and close nothing in Problem~A.
```

**POST appH: 915c9a1ba6dd4171393c8b89073193aaff40638f / 1655209 B** (= `appH-microscopic-proofs-spliced-r2.tex`;
1648203 + 14 + 16 + 124 + 137 + 6715).

**Kept:** every paragraph of the selection sub-chain (items 196-206), except the one-phrase R6; the constant-block
clause of ch06. **Retirement/redaction list:** none. E1, R1b, E2, R6 and R7 are one unit (integrate all or none);
O1 and O2 may be detached by the author without making any text false.

## Verification scripts (paths and what each checked)

- `verify_293_r2.py` -> `verify_293_r2.out` (ALL PASS, about 3.5 min). Two parameter sets: DEFAULT (r1 values) and
  OFF (seed 7177, N = 6, other Gaussian, M = boost(-1.1).[[0.7, 0.2], [0.1, -1.3]], det M = -0.930, other
  translation, theta_0, q, amplitude, f, 16x16 grid). Checks C1-C8 as r1; **C5** at Gauss-Hermite n = 90,
  |k| cut 400, asserted at 1e-9 (5.4e-15 OFF), with **C5r** showing the quadrature change n 90 -> 110 / cut 400 -> 500
  below that tolerance; **C6** asserts norm <= 1, min eigenvalue < -1e-3 (-0.21 / -0.10) and
  ||f(J)^2 - (f^2)(J)|| > 1e-2. Teeth controls, each required to fire and firing in both sets: **T1** C1 without the
  1/2 (7.1 / 8.7); **T5** C5 without the translation (0.42 / 0.83); **T6** C6 witnesses absent for a commuting
  tuple; **T7a** b sign-flipped (rel 0.25 / 0.68); **T7b** layer thickened only by |b|/2 (1.4e-2 / 3.0e-2). The
  numbers are checks, not proofs, and none enters the payload. `verify_293.py` / `.out` are kept unchanged as the
  r1 record.
- `make_payload_r2.py` -> `make_payload_r2.out` (rc 0): hash pins of the r1 sources and both PREs; rebuild of
  review-r1 R1 verbatim and assertion that E1 differs by the one repair; 33 line-scoped appH edits with exact
  counts and a **reverse-diff check** (inverse edits give r1 byte for byte), `diff_r1_r2.txt`; a rename guard
  (no cut-function f, \hat, ds, c^mu, d^nk left; item 205's `\mathcal M_f`, `\mathcal J_f` and item 203's
  `(J-M)_s` kept) with a firing control; kit guards on both payloads (CLEAN, 23 controls FIRED each);
  backslash-survival on both payloads (control FIRED) and on each in-line snippet (control FIRED); in-line label
  guard (control FIRED); token-count guard for 21 tokens (control FIRED); OLD uniqueness, live line numbers,
  ordering and byte accounting for every replacement; canonical splice with independent POST recomputation.
  (A dead token-count control in an intermediate draft was caught by its own assert and repaired before the
  recorded run.)
- `payload_kit.py selftest`: SELFTEST PASS (23 positive controls).
- `cert-r2.log`: out-of-repo compile certificate with both spliced r2 files: rc [0, 0, 0, 0]; 0 undefined
  citations/references, 0 multiply defined; **0 Overfull hbox (max 0.000pt)**; 668 pages; probes "A cut without a
  selected tuple", "selection-based first-order construction", "needs no such data but does not construct",
  "dependence on the cut function" each found once; throwaway `git diff --check` clean with a firing control;
  **CERT PASS**.

## Decisions Taken (routine choices only; core decisions are never taken by you)

- Review snippets applied verbatim except the two documented deviations (R1 subject, R5 disambiguation).
- Optional F5, O1, O2 included: F5 keeps the non-removability from being read as a statement about stationary
  backgrounds (appH L2377-2378 supports it); O1 and O2 are the two remaining passages that describe the status of
  the Presentation-A cut on nonconstant backgrounds, and without them a reader of B's nonconstant clause ("needs
  further data") or of G's exit (i) would not find the definition E1 adds. They are true without the edits, so the
  author may detach them.
- P3-3 (L5656) and the other batch items left to the batched-corrections queue.
- New filenames for every r2 artifact; r1 artifacts untouched.

## Milestone assessment (which MILESTONE.md trigger, especially M5, you believe applies and why)

M5 (structural change requiring the author): E1 changes the definition context of def:rhoD on nonconstant
backgrounds. No M3. Not a completion milestone. Not a breakthrough: a definitional reformulation with exact and
conditional first-order identities.

## Status-label recommendation (expected: none; report only)

None. A, B, G remain OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. The payloads contain no status, priority or
completion word.

## Author decision needed (ALWAYS non-empty for F/N: the structural decision, options, and your reasoned recommendation)

**Options table (r2; overstatements removed)**

| option | what it changes | spacetime emergent? | effect on A | effect on B / G | label change? |
|---|---|---|---|---|---|
| (a') Weyl-calculus projection P_omega (**recommended**) | ch06 E1 + R1b; appH E2, R6, R7 (+ O1, O2) | yes, by derivation (X only, no form; affine/boost covariant) | none on the criterion or the Missing step; supplies a fluctuation-space projection, **not** a slice cut, so not a cut for H_D by itself | c_ent on nonconstant backgrounds relative to omega; obligation O1-a / O1-b | none |
| (a1) electric centre / gauge-invariant subalgebra | would add a centre clause to ch06 | yes | none | per the scout (abstracts only) isolates cut dependence rather than removing it; compatible with (a') later | none |
| (b) S_h selection as part of the definition | ch06 L146-153, appH closers | conditionally: imports a positive-definite form, undefined on the Lorentzian section (item 200 (iv)) | none | B diamonds are Lorentzian: at risk | none, but closure-by-scope risk |
| (c) redirect A's dispatch away from the selection sub-chain | dispatch only | yes | none | none | none |
| (d) negation / redaction | none at derivation grade | - | - | - | none |

**Decisions requested** (each conditional on gatekeeper ACCEPT, with the 3(c) full scan, of exactly this text):

- **D1 (adopt E1).** On nonconstant backgrounds the Presentation-A projection restricting the fluctuations is
  P_omega, under the stated domain hypothesis and for bounded open R, with omega a declared choice. This is a
  *choice*: another selection-free cut exists (the spectral projection of the Jordan operator of omega
  Weyl-quantised with X; L2529 records a constant-block indicator instance), and P_omega is singled out only by
  reproducing 1_R(J) for commuting J. It is a fluctuation-space cut, not a slice cut. Recommended: YES
  (gatekeeper: supported after R1).
- **D2 (adopt E2 with R1b, R6, R7).** Together with D1: integrate all or none. O1 and O2 are included and may be
  detached. Recommended: YES (gatekeeper: supported together with D1).
- **D3 (dispatch only, conditional on D1).** Treat the S_h selection and its weight requirements (appH L2263, L2342)
  as an auxiliary first-order device and retire further A.selection-* refinements from dispatch: (iii) shows no
  selection reproduces omega(J^X) at Moyal order, so they do not feed the E1 cut. The sub-chain text stays,
  correct within its class. Recommended: YES (gatekeeper: supported).
- **D4 (dispatch only; amended order).** A's next packages: (1) P_omega at first order, then O1-a (the L_UV^2
  coefficient of the replica entropy of P_omega and its omega-dependence); (2) the slice, momenta and Gaussian
  state about X on P_omega's range; (3) only then the Missing step proper. Recommended: YES with this order
  (gatekeeper: supported with amendment).
- **D5.** Whether to state the omega-dependence as a scheme dependence of the area coefficient in a later
  ch06/ch17 sentence. Recommended: defer until O1 is decided; any later sentence must respect the one-sided-scheme
  constraint (B's shared single proper-time limit, appH L5298/L5309).
- **D6 (report only).** Four non-identical statements of A's target: ch17 L387-402 / L714-716; appH L12, L15-20,
  L2595-2602; ch18 L47-48, L66-67; ch06 L145. Any reconciliation is author-only; no recommendation.

**Open avenues after D1 (ranked, review-r1 Scope):**
1. **O1-a.** Show the L_UV^2 coefficient of the replica entropy of P_omega is omega-independent for smooth omega -
   the only branch compatible with B's shared single proper-time limit (L5298/L5309), since omega acts on the
   entropy side alone. Caveat: the omega-dependence sits at the Moyal scale, the untreated regime
   Lambda_UV ~ Theta^{-1/2} (L5606, L5629, L5804). Bears on B's c_ent (ch17 L134-138) and G's alpha_0 / sigma
   (L8908-8915).
2. **O1-b.** A *derived* map from omega to the shared induced-side regulator (F's f(rho), chi, kappa; L8302-8309,
   L8481, L8498). A supplied map would be closure by scope; a locally varying coefficient would meet the bounded
   obstruction of L4147-4171 / L3282-3299.
3. The slice, momenta and Gaussian state about X on P_omega's range (upstream step for H_D).
4. Electric-centre or gauge-invariant subalgebra on P_omega (compatible; isolates rather than removes cut
   dependence, per the scout).

## Remaining open step (what the original target still requires, under old or new core)

Under either core: A's Missing step (error-controlled identification of the K_0 inclusion with H_D or U_ent for the
general model) and the ch17 A criterion are untouched. Under the new core additionally: P_omega at first order;
O1-a or O1-b; the slice, momenta, state and algebra on P_omega's range; the domain hypothesis in classes beyond the
HS class; unbounded regions; the region-diamond identification (ass:emergent-op, ass:lorentzian); orders beyond the
first.

## Special instructions for the gatekeeper (3(c) full scan required; what must not be asserted)

- **Rule 3(c) is triggered** (E1 changes the definition context of def:rhoD; R6/R7/O1/O2 touch appH passages):
  the full scan of every current `chapters/**/*.tex` file is mandatory. STRUCTURAL - author only; not covered by
  the 2026-10-14 pre-approval. If the r1 scan manifest still matches 30/30, the review may say so; otherwise rescan.
- Re-hash PREs (ch06 36b2a4de... / 25740; appH 475b4842... / 1648203); re-run `make_payload_r2.py` (byte-identical
  outputs expected), `verify_293_r2.py` (off-default set and teeth included) and the cert.
- Check the two deviations: the R1 subject insertion, and R5's "\(\omega\) Weyl-quantised with the coordinate
  matrices" (does it name a selection-free cut that does not reproduce 1_R(J) for commuting J?).
- Check F5 against appH L2377-2378 (class, first order, Euclidean section).
- Must not be asserted: that E1 supplies a cut for H_D or a slice cut; anything about P_omega at first order or
  about replica data; derivation of the selection or its irrelevance for replica data; non-affine or
  diffeomorphism covariance; any reflection/pairing; progress on the Missing step or the A criterion; that the 0.85
  factor of item 205 measures the omega-dependence of P_omega.
