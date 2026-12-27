# Proposal 293-fund-selection-input, round 1  [STRUCTURAL - author only]

**Recommendation (one line):** adopt option (a') - fix the Presentation-A cut on nonconstant backgrounds by the
Weyl functional calculus of the Jordan operators of the coordinate matrices (no selected tuple, no form), recording
the Darboux-tuple selection as an auxiliary first-order device and its h-dependence as a cut-scheme (f-)dependence;
pair it with option (c) as a dispatch decision only (no manuscript text).

## Result / negative result (what is established; no overclaiming)

1. **The selection input is not needed to define a cut.** For any self-adjoint coordinate matrices X and any tuple
   J of their Jordan operators, the Weyl functional calculus
   `f(J) = (2pi)^-n Int fhat(k) e^{ik.J} d^nk` is well defined with no selected Darboux tuple and no form h on the
   indices. Exact: `e^{ik.J} phi = W_k phi W_k`, `W_k = e^{ik.X/2}` (left and right multiplications by one
   self-adjoint matrix commute and `k.J` is the Jordan operator of `k.X`); f(J) is bounded by
   `(2pi)^-n ||fhat||_1`, self-adjoint, commutes with `phi -> phi^dagger`; it is the joint spectral calculus when the
   J commute, so `P_f = 1_(1/2,inf)(f(J)) = 1_R(J)` for `R = {f > 1/2}` at constant Theta (the integrated
   definition is reproduced exactly); it is covariant under `X -> U X U*` and under every real affine map
   `X -> M X + c` (`f(J^{MX+c}) = (f o a)(J^X)`), Lorentzian boosts included - unlike the S_h selection, which fails
   on the Lorentzian section (appH item 200 (iv)).
2. **The tuple is a gauge/chart choice for X's data.** To first order the symbol of X in the calculus of
   `e^{i eps G} x e^{-i eps G}` is `y + eps theta_0 (A - dG)`: changing the tuple changes X's first-order data by a
   gauge transformation of A, leaving F invariant. So the selection data drop out, at first order, of every datum of
   X that is invariant under `A -> A + d lambda` - in particular out of the commutator data and the field strength
   that a derivation of ass:dictionary would consume. The selection is not auxiliary for the **cut** only.
3. **Where h survives, and why no selection removes it.** At first order every commuting dressing J'_G (any tuple on
   the orbit, whatever selects it) and the selection-free f(J^X) share the leading term `M_{f(x + eps theta_0 A)}`;
   `f(J^X) - f(J'_G) = eps D_f[(J-M)_{theta_0(A - dG)}] + O(eps^2)` and
   `f(J'_h) - f(J'_h') = eps D_f[(J-M)_s] + O(eps^2)`. Since `(J-M)_g` acts on plane waves by `cos(z/2) - 1`, it
   vanishes for square-integrable g only if g = 0; as `A - dG = 0` forces F = 0, **for F != 0 no selection of any
   kind makes a Darboux-tuple cut agree with the selection-free cut operator at the Moyal order.** The h-dependence
   recorded in items 203/205/206 is thus one instance of the non-uniqueness of commuting approximants of the
   non-commuting Jordan tuple (`[J_mu, J_nu] = (1/4) ad_C`), i.e. a cut-scheme dependence, not a missing datum of
   the core.
4. **Edge localisation at operator level.** Exactly, for `g^mu = c^mu e^{iq.y}`, `b = theta_0 q / 2`,
   `D_f[(J-M)_g] phi(y) = e^{iq.y}( I_+(y) phi(y+b) + I_-(y) phi(y-b) - (c.df)(y) phi(y) )`,
   `I_pm(y) = (1/2) Int_0^1 (c.df)(y pm u b) du`: zero wherever `df` vanishes within distance |b|. The first-order
   difference between any two of these cut operators lives on the transition layer of f thickened by
   `|theta_0 q|/2`.

Not established: anything about the spectral projection P_f at first order; whether replica data of P_f depend on
f (the analogue of 205's computation); the slice, momenta, state or algebra on nonconstant backgrounds; orders
beyond the first; Problem A's Missing step. No negation of the selection is claimed (see option (d)).

## Target and status (problem(s), current problem-ledger appendix status/priority, original target, dependencies)

- **Problem A** (appH L15-20): Status OPEN; Priority CRITICAL PATH for the matrix-derived label; Completion
  PROGRAMME CONDITIONAL. Unchanged by this package.
- **Original target (appH Missing step, L2595-2602):** error-controlled identification of the inclusion generated
  by K_0 (or [X, Phi]) with H_D of a causal diamond or with U_ent[I(A:B)], for the general model, before the
  composite metric. Untouched by this package and by the selection sub-chain (items 196, 198, 200, 202, 203, 205,
  206).
- **ch17 A criterion (ch17 L714-716):** ass:dictionary derived, or the chains of the other items re-derived without
  it. **Discrepancy reported (rule 1):** ch17 states A's target as the dictionary (L387-401: Hilbert space, Weyl map,
  continuum limit, error at each order); appH states A's Missing step as the modular identification with H_D /
  U_ent; the nonconstant-background cut, which the author's D1 decision (ledger ## 281-note) made a named A
  sub-problem, is named in ch06 L143-145 but not in A's ledger entry or Missing step. Not a contradiction; recorded
  for the author.
- **Gating (re-derived live):** ch17 L681-686 - a derivation of B or F invoking ass:dictionary is DERIVED only after
  A; appH L4858-4860 - B's stationarity assembly is localised to A's modular identification and F's map; ch17
  L134-138 (D3) - B's closure needs the area coefficient of the replica entropy of the algebra of def:rhoD. The
  def:rhoD algebra on nonconstant backgrounds is therefore upstream of both A's Missing step (H_D is built from it)
  and B (c_ent).

## Source reading (what was read in full vs skimmed; digest status)

- `python scripts/make_digest.py --check`: DIGEST CURRENT (vacuous on this dirty tree). appH re-hashed by raw-byte
  sha1: 475b4842d060c3327152dbbce90be1c8f381b57b / 1648203 (matches the pin; `git hash-object` differs only by the
  CRLF filter). ch06 pinned fresh: 36b2a4de6f2d7bc564d6a0f235b614c683673906 / 25740.
- **Read in full:** scratch/digest.md (A/B/ch03/ch06/ch17 entries, label index, status lines); appH L1-140 (A ledger
  label, free/Poisson, general sector, flat Abelian class, coboundary, pullback selection); appH L2191-2602 (the
  whole selection sub-chain, items 196/198/200/202/203/205/206, and A's Missing step); appH L2604-2640 (B ledger and
  Missing step); appH L3319-3420 (B Jordan-cut paragraph incl. nonconstant clause); appH L4845-4862 (B gating
  sentence); appH L8872-8905 (Presentation-A replica obstruction echo); ch03 L334-365 (ass:dictionary and its
  context); ch06 L55-218 (ass:EE, diamonds, Presentation-A clause, def:rhoD, eq:HD-boost, replica formula start);
  ch06 L320-360 (def:allowed and its conditions); ch08 L280-295 (ass:emergent-op); ch04 L322-335 (ass:lorentzian);
  ch17 L60-150 (labels, B paragraph), L383-412 (A and E), L640-760 (order of work, finished criterion);
  proposals/292-a-kernel-gauge-about-Yh/review-r1.md L92-170 (Findings, Scope, strategic note, disposition);
  reports/ledger.md ## 280-note .. ## 206 (L9579-9690); reports/sme-scout-20261226-2215.md (all);
  reports/graph/frontier.yaml A edges L1703-1830.
- **Skimmed (navigation only; nothing asserted from them):** reviews of 282-291 (only via the ledger blocks and the
  frontier's quotations of their Scope sections, not opened); other frontier entries; ledger entries before ## 280.
- **Not done:** a full scan of chapters/**/*.tex. Source reading is "digest + targeted reads". Rule 3(c) applies to
  this package; the full scan is the gatekeeper's.

## Core-aspect register delta (aspects examined/changed; file:line; dependents)

| id | core aspect | file:line | states | used by | breaks without / with change | emergence class |
|---|---|---|---|---|---|---|
| CA1 | Presentation-A clause before def:rhoD | ch06 L125-155 | A_D at Gaussian order about the constant block via 1_R of the slice J; nonconstant: "not constructed; part of Problem A"; Darboux dressing "under a selection taken as an input" | def:rhoD, ass:EE (S_D), B criterion (ch17 L134-138), appH L3319-3420, L8886-8893 | **changed by E1**: nonconstant-background cut fixed by the Weyl calculus; constant-block clause untouched | emergence-preserving (uses X only) |
| CA2 | def:rhoD | ch06 L156-169 | rho_D = Tr over the commutant; H_D, S_D | A Missing step (H_D), B, ass:EE | unchanged; its algebra gains a defined cut on nonconstant backgrounds | emergence-preserving |
| CA3 | ass:EE | ch06 L70-82 | delta S_D = 0 for diamonds of the emergent metric | B, Thm mT | unchanged | emergence-critical (diamonds from emergent g) |
| CA4 | def:allowed | ch06 L338-351 | allowed variations incl. Condition 4 | B | unchanged | emergence-preserving |
| CA5 | ass:dictionary | ch03 L345-357 | [X, Phi] <-> i Theta D Phi + corrections | ch08 onward, ch17 A | unchanged; first-order tuple choice is a gauge transformation for its data (result 2) | emergence-critical bridge |
| CA6 | Darboux-tuple selection S_h and its weight requirements | appH L2210-2264 (input stated L2263), L2303-2344 (L2342) | selection of Y by minimising S_h with positive-definite h; h = delta given criteria (inputs) | items 198-206 | **reclassified (not edited)**: auxiliary first-order device; no longer the gate of the cut if E1 is approved | candidate-for-redaction: NO (correct within class); becomes off-path |
| CA7 | B Jordan cut, nonconstant clause | appH L3404-3408 | joint calculus needs further data | B | stays true (joint calculus does need data; the Weyl calculus is a different calculus) | emergence-preserving |
| CA8 | ass:emergent-op, ass:lorentzian | ch08 L288, ch04 L328 | operator on emergent g; Lorentzian vacuum | region-diamond identification (ch06 L153-155) | unchanged; still needed | emergence-critical (assumptions to be derived) |
| CA9 | ch17 A paragraph / criterion / order | ch17 L387-401, L714-716, L681-686 | dictionary target; A upstream of B, F | all | unchanged | - |

Flags (mode R content): CA6 is load-bearing for no OPEN target's stated Missing step; CA1's "constructing it is
part of Problem A" is undocumented in A's ledger entry (see discrepancy above); no mutual inconsistency found among
CA1-CA9 in the passages read.

## Research and reasoning (the derivation or obstruction chain; literature checked vs not verified)

**Diagnosis.** The four-sided bound (202 measure, 203 replica reduction, 205 nonzero remainder, 206 kernel gauge
term) all concern one object: the difference between two commuting dressings,
`J'_h - J'_h' = eps (J-M)_s` (item 203 (ii)). I asked what that difference is a difference *of*. Both dressings
approximate the same non-commuting tuple J^X; `J^X - J'_G = eps (J-M)_{theta_0(A - dG)}` (from item 203 (ii) with
`J^X = J_{x + eps theta_0 A}`). The selection chooses which gradient part dG of A is kept in the commuting
approximant. Because `[J^X_mu, J^X_nu] = (1/4) ad_C` (appH L3330) is nonzero when F != 0, commuting approximants are
non-unique at the order of that commutator; any selection principle picks one, none is canonical, and
`(J-M)_g = 0` iff g = 0 (plane-wave factor `cos(z/2) - 1`, z = q theta_0 k) shows that none coincides with J^X at
the Moyal order. This is why every within-core attempt to *derive* h returned "input": the core supplies X, and X
supplies a non-commuting tuple, not a commuting one.

**Core-level resolution.** Stop requiring a commuting tuple. The Weyl functional calculus of a self-adjoint tuple
(R. F. V. Anderson, "The Weyl functional calculus", J. Funct. Anal. 4 (1969) 240-267,
doi:10.1016/0022-1236(69)90013-5 - Crossref record fetched and matched; used only as background, not cited in the
payload, whose definition is self-contained) gives a bounded self-adjoint "region operator" f(J) from X alone. Its
spectral projection P_f at 1/2 is a projection, so the one-particle cut and Fock factorisation of ch06/appH apply
unchanged. The price is f: a choice of cut. This is exactly the scheme dependence the SME scout found in the
fuzzy-sphere literature (R1: arXiv:1310.8345, 1611.06336, abstracts verified by the scout, not by me - **not
independently verified here**), and it is the honest form of item 205's "depends on how the cut is regularised"
(0.85 factor between two cut rules).

**Derivations (all in the payload):** (i) exact; (ii) one line: `U* X U = x + eps theta_0 A - i eps [G, x]`,
`[x^mu, G] = i (theta_0 dG)^mu` (item 203 (ii)); (iii) Duhamel's formula for the Weyl calculus at the commuting
tuple M_x, the first-order forms of J^X and J'_G (item 203 (ii), valid "whatever selects them"), linearity of D_f;
the plane-wave formula follows from `e^{iq.y} * psi = e^{iq.y} psi(y + theta_0 q/2)` (item 198) and
`Int fhat(k) (ik.c) e^{ik.(y + u b)} d^nk/(2pi)^n = (c.df)(y + u b)`.

**Option (a1) - electric centre / gauge-invariant subalgebra.** It does not address the obstruction: the cut is
already gauge-covariant (item 196; result (i)); the h-ambiguity comes from non-commutation of J^X, which a centre
does not cure. Literature (scout R2: Frenkel-Hartnoll arXiv:2111.05967, Radicevic arXiv:1404.1391, abstracts
verified by the scout only; CHR/Donnelly-Freidel not verified) indicates the centre isolates cut-dependence as a
Shannon term rather than removing it; scout R4 (arXiv:2602.02683, not verified) warns a singlet-only algebra may lack
the area term. Remains a research avenue (R2 of review-292), compatible with (a') (a centre can be added on P_f's
algebra later); not a core change I can recommend now.

**Literature not checked:** Lin's theorem / almost-commuting approximation literature; Jefferies' monograph on
noncommuting functional calculi. Not needed for any payload claim.

## Claim classification (established / conditional / input / conjecture / unresolved)

- Established identity: (i) all statements (finite-matrix checks C1-C6); `(J-M)_g = 0` iff g = 0 for
  square-integrable g (C8 numeric illustration; proof by plane-wave factor); D_f plane-wave formula and its support
  (C7a/C7b).
- Established at first order (formal in the same sense as items 203/205): (ii); the differences in (iii).
- Definitional (author decision): E1 - the cut on nonconstant backgrounds is P_f; the choice of f is a declared
  scheme.
- Input (unchanged elsewhere): ass:emergent-op, ass:lorentzian for the diamond identification; kernel about X and
  differentiable F in items 203-206.
- Conjecture (not in payload): that the f-dependence of replica data is confined to sub-leading (non-L_UV^2) terms
  for smooth f; that its L_UV^2 coefficient is f-independent.
- Unresolved: P_f at first order; replica data of P_f; slice/momenta/state/algebra on nonconstant backgrounds;
  the Missing step.

## Structural impact and compatibility ledger (commitments preserved by derivation / conditionally / at risk; downstream stale passages)

| commitment (from the current manuscript) | source | status under E1 | new obligation |
|---|---|---|---|
| Metric emergent; diamonds from the emergent metric, not g^(0) | ch06 L90-94, ass:EE L71-81 | **preserved by derivation**: P_f uses only X; no metric, no form | none |
| Presentation-A algebra fixed by coordinate matrices alone, before the entropy, without ass:dictionary | ch06 L127-130 | **preserved by derivation** (definition uses X alone; dictionary not used) | none |
| Constant-block definition (package 281, ordinal 195) | ch06 L131-142 | **preserved by derivation**: P_f = 1_R(J) exactly when J commute | none |
| Gauge covariance of the cut (item 196) | appH L2196-2206 | **preserved by derivation** (Ad_U covariance) | none |
| Lorentzian signature to be derived (Problem E); no Euclidean imports | ch17 L404-410, ass:lorentzian | **improved**: no Euclidean form h enters; affine covariance includes boosts; S_h fails on the Lorentzian section (item 200 (iv)) | none new |
| Region-diamond identification via ass:emergent-op, slice via ass:lorentzian | ch06 L151-155, appH L3414-3416 | **preserved conditionally** (unchanged assumptions) | unchanged |
| ch17 matrix-derived criterion; no closure by scope | ch17 L64-77, L707-735 | **preserved**: no problem closed, no label changed | none |
| B's c_ent = c_T (D3) on the def:rhoD algebra | ch17 L131-138 | **conditionally preserved**: on nonconstant backgrounds c_ent is now defined relative to f | O1: show the L_UV^2 coefficient of the replica entropy of P_f is f-independent, or carry f as a scheme into c_ent = c_T alongside F's scheme |
| Low-energy Lorentzian GR recovery (ch17/ch18) | ch17 L707-735 | not affected (no chain uses the nonconstant cut yet) | none |

No emergence commitment is dropped. **Downstream:** stale passages - none become false. ch06 L146-153 (the
Darboux pointer) stays true ("under a selection taken as an input", for that construction). appH L3404-3408 stays
true (the *joint* calculus needs further data). appH L8886-8893 stays true ("on nonconstant backgrounds it [the
algebra] is not constructed"); optional later echo: mention P_f. appH sub-chain closers (L2263, L2342, ...) stay true
(inputs of that construction). No \ref breaks; no label added; no lemma hypothesis changes. Ledger entries affected
(context only): ## 195 (D1 sub-problems), ## 196-206. Frontier: A.nonconstant-background-joint-J-calculus-centre-
gauge-invariance (cut half: definitional answer), A.selection-* edges (off-path if (c) is approved).

## Proposed changes (exact anchors, fenced latex blocks; what is kept; retirement/redaction list)

**E1 - ch06 (definition context of def:rhoD), replace_once.** PRE ch06 `36b2a4de6f2d7bc564d6a0f235b614c683673906`
/ 25740 B. OLD (once, ch06 L143-145, preceded by "algebra under the matrix gauge transformations. " and followed by
"Section~\ref{sec:status-A} records, under a selection taken as an"):

```latex
On nonconstant
backgrounds the \(J_\mu\) do not all commute and the algebra is not
constructed; constructing it is part of Problem~A.
```

NEW:

```latex
On nonconstant
backgrounds the \(J_\mu\) do not all commute. There the cut is fixed by
the Weyl functional calculus of \(n\) of them, which uses the coordinate
matrices alone: for an open region \(R\subset\mathbb R^n\) and a real
function \(f\) with integrable Fourier transform \(\hat f\) and
\(\{f>\tfrac12\}=R\), the projection
\[
  P_f=1_{(1/2,\infty)}\bigl(f(J)\bigr),\qquad
  f(J)=\int\frac{\mathrm d^nk}{(2\pi)^n}\,\hat f(k)\,e^{\mathrm ik\cdot J},
\]
needs no selected tuple and no form on the indices, and it equals
\(1_R(J)\) when the \(J_\mu\) commute. Its dependence on \(f\) is a choice
of cut. The slice, the momenta and the state on such backgrounds, and
with them the algebra, are not constructed; constructing them is part of
Problem~A.
```

OLD 137 B -> NEW 769 B (CRLF), delta +632. POST ch06 `62f38d7684fe0f4807d0befc45f75cb0e9cabc9b` / 26372 B
(= `ch06-entanglement-equilibrium-spliced-r1.tex`). Payload file `payload_ch06_r1.crlf.tex`
sha1 0655667ffba808f0b5430fb480c83a8b43177f0f.

**E2 - appH sec:status-A, insert before A's Missing step.** PRE appH `475b4842d060c3327152dbbce90be1c8f381b57b`
/ 1648203 B. Anchor (full form, once; the bare `\paragraph{Missing step.}` is not unique):
`\paragraph{Missing step.}\r\nAn error-controlled identification of the algebraic inclusion generated`, directly
preceded by the item-206 closer "...the electric centre or a gauge-invariant subalgebra, derive the dictionary
assumption, and close nothing in Problem~A." and a blank line. Splice `replace(anchor, INS + anchor, 1)`.
INS = `payload_appH_r1.crlf.tex`, sha1 c335c8a395750c3bfc1ace78a9028c55f72f8110, 5758 B, 56 CRLF. POST appH
`8a775ab3d7d3263d5df9de40f57c575bdea08f55` / 1653961 B (= `appH-microscopic-proofs-spliced-r1.tex`; payload at
POST L2595-2650, anchor at POST L2651). Source (LF) `payload_src_appH_r1.tex`:

```latex
\paragraph{A cut without a selected tuple: the Weyl functional calculus of the Jordan operators (derivation within the class; not closure).}
Keep the notation of the paragraph on the dependence of the replica data of the Darboux-tuple cut on the weights, with \(\mathcal M_f\), \(\mathcal J_f\) and the commuting dressings, on the Euclidean section unless stated.
For self-adjoint coordinate matrices \(X^\mu\), a tuple \(J=(J_{\mu_1},\dots,J_{\mu_n})\) of their Jordan operators and a real function \(f\) with integrable Fourier transform \(\hat f\), put
\[
  f(J)=\int\frac{\mathrm d^nk}{(2\pi)^n}\,\hat f(k)\,e^{\mathrm ik\cdot J},\qquad
  P_f=1_{(1/2,\infty)}\bigl(f(J)\bigr).
\]

(i) \emph{Exact properties.} Left and right multiplication by one self-adjoint matrix commute, and \(k\cdot J\) is the Jordan operator of \(k\cdot X\), so
\[
  e^{\mathrm ik\cdot J}\phi=W_k\,\phi\,W_k,\qquad W_k=e^{\mathrm ik\cdot X/2}.
\]
Hence \(f(J)\) is bounded, with norm at most \(\int\lvert\hat f\rvert\,\mathrm d^nk/(2\pi)^n\), self-adjoint, and it commutes with \(\phi\mapsto\phi^\dagger\).
When the \(J_\mu\) commute it is their joint spectral calculus, and \(P_f=1_R(J)\) for \(R=\{f>\tfrac12\}\).
For every unitary \(U\), \(f(J^{UXU^*})=\mathrm{Ad}_U\,f(J^X)\,\mathrm{Ad}_U^{*}\).
For a real invertible matrix \(M\), a real vector \(c\) and \(a(y)=My+c\), the Jordan tuple of \(MX+c\) is \(MJ+c\), and
\[
  f\bigl(J^{MX+c}\bigr)=(f\circ a)\bigl(J^X\bigr).
\]
No tuple is selected and no form on the indices enters, so these statements hold on the Lorentzian section as on the Euclidean one.
When the \(J_\mu\) do not commute, \(f(J)^2\) differs from \((f^2)(J)\) in general and the spectrum of \(f(J)\) can leave the range of \(f\), so \(P_f\) depends on \(f\) and not only on \(R\).

(ii) \emph{The data of a tuple.} Let \(X^\mu=x^\mu+\epsilon\,\theta_0^{\mu\alpha}A_\alpha\) and let \(G\) be self-adjoint with square-integrable \(\partial G\).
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
  D_f[V]=\int\frac{\mathrm d^4k}{(2\pi)^4}\,\hat f(k)\int_0^1e^{\mathrm isk\cdot\mathcal M_x}\,\mathrm ik\cdot V\,e^{\mathrm i(1-s)k\cdot\mathcal M_x}\,\mathrm ds ,
\]
the multiplication by \(v\cdot\partial f\) when \(V=\mathcal M_v\).
Hence
\[
  f(J^X)-f(J'_G)=\epsilon\,D_f\bigl[(\mathcal J-\mathcal M)_{\theta_0(A-\partial G)}\bigr]+O(\epsilon^2),
\]
both being \(\mathcal M_{f(x+\epsilon\theta_0A)}\) at leading order in derivatives, and \(f(J'_h)-f(J'_{h'})=\epsilon\,D_f[(\mathcal J-\mathcal M)_s]+O(\epsilon^2)\).
For \(g=e^{\mathrm iq\cdot y}\) the operator \((\mathcal J-\mathcal M)_g\) maps \(e^{\mathrm ik\cdot y}\) to \(\bigl(\cos\frac z2-1\bigr)e^{\mathrm i(k+q)\cdot y}\), with \(z=q_\alpha\theta_0^{\alpha\beta}k_\beta\), so for square-integrable \(g\) it vanishes only if \(g=0\).
Since \(A-\partial G=0\) forces \(F=0\), for \(F\neq0\) no tuple of the orbit, whatever selects it, removes \((\mathcal J-\mathcal M)_{\theta_0(A-\partial G)}\).
For \(g^\mu=c^\mu e^{\mathrm iq\cdot y}\) with constant \(c\), \(b=\tfrac12\theta_0q\) and \(I_\pm(y)=\tfrac12\int_0^1(c\cdot\partial f)(y\pm ub)\,\mathrm du\), exactly,
\[
  D_f\bigl[(\mathcal J-\mathcal M)_g\bigr]\phi(y)
  =e^{\mathrm iq\cdot y}\bigl(I_+(y)\,\phi(y+b)+I_-(y)\,\phi(y-b)-(c\cdot\partial f)(y)\,\phi(y)\bigr).
\]
It vanishes at points whose distance from the support of \(\partial f\) exceeds \(\lvert b\rvert\): for \(f\) constant off a layer about \(\partial R\), the first-order difference between any two of these cut operators is supported on that layer thickened by \(\tfrac12\lvert\theta_0q\rvert\) for each Fourier component \(q\).

These are exact identities in (i), a first-order identity in (ii), and first-order statements with an exact plane-wave formula in (iii), with finite-matrix, quadrature and grid computations.
The Weyl functional calculus of the Jordan operators defines a cut of the fluctuation space from the coordinate matrices alone on every background, covariant under unitary conjugation and under real affine maps of the coordinate matrices, with no selected tuple and no form, and with a dependence on \(f\).
At first order the commuting dressings, whatever selects their tuple, agree with it at leading order in derivatives and differ from it and from each other only through \(D_f\) applied to Moyal remainders, which is supported near the layer on which \(f\) varies.
They do not treat the projection \(P_f\) at first order, decide whether its replica data depend on \(f\), construct the slice, the canonical momenta, the state or the algebra on nonconstant backgrounds, treat orders beyond the first, the electric centre or a gauge-invariant subalgebra, identify the regions with diamonds without Assumption~\ref{ass:emergent-op}, derive the dictionary assumption, and close nothing in Problem~A.
```

**Kept:** every paragraph of the selection sub-chain (items 196-206) verbatim - they are correct within their
classes. **Retirement/redaction list:** none. E1 and E2 are independent byte-wise (different files) but E2 is the
mathematical support of E1: integrate both or neither.

## Verification scripts (paths and what each checked)

- `proposals/293-fund-selection-input/verify_293.py` -> `verify_293.out` (ALL PASS, ~1 min): C1 `e^{ik.J} = L_W R_W`
  for non-commuting 5x5 tuples (7e-15); C2 Weyl = joint calculus for commuting tuples (2e-15); C3 Ad_U covariance
  (3e-15); C4 self-adjointness and dagger-commutation; C5 affine covariance with a 1+1 boost, by two independent
  Gaussian quadratures (3e-15); C6 norm bound, non-multiplicativity (||f(J)^2 - (f^2)(J)|| = 0.54) and spectrum
  leaving the range of f (min eigenvalue -0.21 for f > 0); C7a Duhamel derivative (Van Loan exact Frechet
  derivative) vs the closed plane-wave formula on a 14x14 grid, interior rows (rel 2e-15); C7b support: zero off the
  |b|-thickened transition layer of a smooth step; C8 plane-wave factor nonzero for generic k. These are checks,
  not proofs; the numbers in this list are not in the payload.
- `make_payload_r1.py` -> `make_payload_r1.out`: PRE pins for ch06 and appH, OLD uniqueness and context, anchor
  uniqueness and adjacency to the item-206 closer, kit guards (all CLEAN) with every positive control FIRED,
  backslash-survival and token-count guards with positive controls, canonical splice and replace_once byte
  accounting, spliced copies and CRLF payloads.
- `cert-r1.log`: out-of-repo compile certificate (`payload_kit.py cert`) with both spliced files: pdflatex/bibtex
  rc all 0, 0 undefined citations/references, 0 multiply defined, 0 Overfull hbox (max 0.000pt), 666 pages, both
  probes found once, throwaway `git diff --check` clean with a firing control. **CERT PASS.**

## Decisions Taken (routine choices only; core decisions are never taken by you)

- Threshold 1/2 and the condition `{f > 1/2} = R` chosen so that P_f reproduces the integrated constant-block cut
  exactly; any fixed threshold in (0,1) would do; the author may prefer another normalisation.
- `n` denotes the number of Jordan operators in the tuple (ch06 and appH); it is local and defined at first use,
  though `n` is also the replica index elsewhere in ch06/appH. A gatekeeper preferring another letter may rename.
- Anderson 1969 not cited in the payload (definition self-contained; avoids a bib change under the flag).
- No echo edits at appH L8886-8893 or L3404-3408 (they remain true); left for a later batch if wanted.

## Milestone assessment (which MILESTONE.md trigger, especially M5, you believe applies and why)

M5 (structural/core change requiring the author) applies: E1 changes the definition context of def:rhoD on
nonconstant backgrounds. No M3 (no prior claim found false). Not a completion milestone.

## Status-label recommendation (expected: none; report only)

None. Problem A stays OPEN / CRITICAL PATH for the matrix-derived label / PROGRAMME CONDITIONAL; B and F unchanged.
The payload contains no status, priority or completion word.

## Author decision needed (ALWAYS non-empty for F/N: the structural decision, options, and your reasoned recommendation)

**Options table**

| option | what it changes (exact passage) | spacetime emergent? | effect on A criterion (ch17 L714) | effect on B | effect on F | label change? |
|---|---|---|---|---|---|---|
| (a') Weyl-calculus cut, no selection (**recommended**) | ch06 L143-145 (E1) + appH paragraph before L2595 (E2) | yes, by derivation; removes the Euclidean form h from the cut; Lorentzian-covariant | none (dictionary untouched); supplies a selection-free cut for H_D in the Missing step | c_ent on nonconstant backgrounds defined relative to f, not h; new obligation O1 (f-independence of the L_UV^2 coefficient, or scheme carried into c_ent = c_T); A-gating unchanged | none directly; F's scheme must be matched with f in D3 | none |
| (a1) electric-centre / gauge-invariant subalgebra | would add a centre clause to ch06 L140-142 | yes | none | might isolate h as a Shannon term, not remove it (scout R2, abstracts only) | none | none |
| (b) declare S_h selection part of the definition (h as scheme of the area coefficient) | ch06 L146-153 and appH L2263/L2342 closers would become definitional | conditionally: imports a positive-definite (Euclidean) form; **undefined on the Lorentzian section** (item 200 (iv)) | none | c_ent h-dependent at relabelling order for the undressed cut (item 203 (iii)); B diamonds are Lorentzian (ass:EE) - **at risk** | as (a') | none, but closure-by-scope risk if the Euclidean-only cut is used for Lorentzian diamonds |
| (c) redirect A's critical path away from the selection sub-chain | agenda/dispatch only (no text needed); a text version would touch appH A Missing step L2595-2602 | yes | none | none | none | none (an agenda sentence would be author-only scope text) |
| (d) negation / redaction | none available at derivation grade | - | - | - | - | none |

On (d): the core does not forbid selections (S_h is one covariant section of the orbit); it fails to single one out.
Result 3 is the sharpest honest negative: for F != 0 no selection of any kind makes a commuting dressing equal to the
selection-free cut operator at the Moyal order. That is a statement about commuting approximants, not a no-go for
deriving h; no redaction is warranted because items 196-206 are correct within their classes.

**Decisions requested (each conditional on gatekeeper ACCEPT, with the 3(c) full scan, of exactly this text):**

- **D1.** Approve E1: on nonconstant backgrounds the Presentation-A cut is P_f (Weyl calculus of the Jordan
  operators), with f a declared choice of cut. (Recommended: YES.)
- **D2.** Approve E2 (the supporting appH paragraph). Must accompany D1. (Recommended: YES.)
- **D3.** Reclassify the S_h selection and its weight requirements (appH L2263, L2342) as an auxiliary first-order
  device, off A's critical path; no text change, dispatch only. Consequently retire further A.selection-* edges
  (theta_0-uniformity, h-prop-w constancy, regularised Gamma_1, O(eps^3)) from dispatch. (Recommended: YES.)
- **D4 (option (c), dispatch only).** Redirect A's next researcher packages to (1) the replica data of P_f and their
  f-dependence at order L_UV^2 (obligation O1; the analogue of 205 for f instead of h), then (2) the Missing step
  proper (Weyl-symbol identification of -iK_0 and the half-sided inclusion, appH L22-58). (Recommended: YES.)
- **D5.** Whether to state the f-dependence as a scheme dependence of the area coefficient in a later ch06/ch17
  sentence (the 291 cut-scheme reading) once O1 is decided. (Recommended: defer until O1.)
- **D6 (report only).** The ch17/appH discrepancy on what A's target is (dictionary vs modular identification vs the
  D1 sub-problems): whether A's ledger entry should name the nonconstant-background cut as a sub-problem.
  (No recommendation; any change there touches a status passage and is author-only.)

## Remaining open step (what the original target still requires, under old or new core)

Under either core: the Missing step (error-controlled identification of the K_0 inclusion with H_D or U_ent for
the general model) is untouched. Under the new core additionally: (O1) the f-dependence of the replica data of
P_f, at least of the L_UV^2 coefficient; the slice, momenta and Gaussian state about X on nonconstant backgrounds
and the algebra they generate on P_f; the identification of regions with diamonds (ass:emergent-op,
ass:lorentzian); P_f beyond first order and on the Lorentzian section's state.

## Special instructions for the gatekeeper (3(c) full scan required; what must not be asserted)

- **Rule 3(c) is triggered** (E1 changes the definition context of def:rhoD): a literal full scan of every current
  `chapters/**/*.tex` file is mandatory before the verdict. Package is STRUCTURAL - author only; not covered by the
  2026-10-14 pre-approval.
- Re-hash PREs: appH 475b4842d060c3327152dbbce90be1c8f381b57b / 1648203; ch06
  36b2a4de6f2d7bc564d6a0f235b614c683673906 / 25740. Re-run `make_payload_r1.py`, `verify_293.py` and the cert.
- Re-derive: `e^{ik.J} phi = W phi W`; affine covariance; the first-order symbol `y + eps theta_0 (A - dG)` and its
  sign; Duhamel at M_x; the plane-wave formula for D_f (sign of b from `e^{ia.y} * f = e^{ia.y} f(y + theta_0 a/2)`,
  item 198); `(J-M)_g` factor `cos(z/2) - 1` and its zero set.
- Test the scope: the payload must not be read as (1) deriving the selection or showing it irrelevant for replica
  data, (2) constructing the algebra on nonconstant backgrounds, (3) any statement about P_f (rather than f(J)) at
  first order, (4) an edge-locality statement for replica data (the support statement is for the operator
  difference only), (5) progress on the Missing step. Check that E1 does not contradict ch06 L146-153, appH
  L3404-3408, L8886-8893 or the sub-chain closers.
- Check emergence: no metric, no form and no Euclidean restriction enters the definition (the appH paragraph's
  "on the Euclidean section unless stated" applies to (ii)-(iii) only, which inherit item 203's setting).
