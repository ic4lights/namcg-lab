# Proposal 145-a-rank4-trace-closedness-local-moyal, round 1

## Result

On the noncentral rank-4 stationary point of items 142/143 (`A_{4,12}`, L^2(R^2), chart x, set Omega), this package establishes three things.

1. **Exact matrix trace (positive, derived).** For f in C_c^inf(Omega), Q(f) = W(f o x) is trace class. Its trace and pairing are given by:
   - `Tr Q(f) = (2pi)^-2 int_Omega rho f d^4x`;
   - `Tr Q(f)^dag Q(g) = (2pi)^-2 int rho fbar g`;
   - rho = 1/Pf Theta = ell^-2 r^-2.

   Consequences:
   - Q is a unitary from L^2(Omega, (2pi)^-2 rho) onto the Hilbert-Schmidt operators.
   - The pulled-back Moyal product is exactly strongly closed: int rho f*g = int rho fg.
   - The trace density is the constant-Theta density of `rem:ch3-trace-quadratic` evaluated pointwise at Theta(x). This holds exactly, not just semiclassically.
   - rho is the unique Hamiltonian-invariant density up to a constant.
   - The Lebesgue measure of the one-point coordinates is not a trace density: div V_0 = 2 ell = ell tr ad E_0, because A_{4,12} is not unimodular.
   - Every Weyl pair Q_{alpha,n} has the same trace, the same pairing and the same exact commutator identity [X_k, Q(f)] = i Q(Theta_kl d_l f).
2. **Closedness does not select S or (alpha,n) (bounded negative, explicit witness).** Take A = (eps+2)(d_0^2 - d_1^2), with eps = x.d. Its properties:
   - It is rho-antisymmetric, and c = 2 is the only constant for which (eps+c)(d_0^2 - d_1^2) is.
   - It commutes with every V_k, is real, and kills 1 and the x_k.

   Hence the formal map Q^kappa = Q o exp(kappa ell^2 A) has these properties:
   - It satisfies every matrix-trace condition: unit, coordinates, reality, covariance, trace and HS pairing.
   - Its ordering datum is S^kappa = (1 - 8 kappa) S. At kappa = 1/8 this gives S = 0, the value of symmetrised (PBW/Gutt) ordering.

   The anti-Wick map has the same trace but is not HS-isometric. SME route A1 therefore gives no selection: the quadratic-symbol input of 143 remains the only thing fixing S.
3. **Exact local constant-Theta form with HS error control (positive, a bridge sub-lemma).** At every base point y_* the operators split exactly as X_k = Y_k + N_k:
   - Y_k is a constant nondegenerate Heisenberg pair with [Y_k, Y_l] = i Theta_kl(x_*).
   - N_k is the Weyl quantization of the quadratic part. N_2 = N_3 = 0.

   This places the background exactly in the appH flat-Abelian fluctuating-coordinate class X_k = W(u_k + theta_k(u)) at bivector Theta(x_*), with no order-Theta^3 term. The remainder R_k = [X_k, Q(f)] - i Theta(x_*) Q(d f) obeys sum ||R_k||_HS^2 <= (s/r_*)^2 sum ||Theta(x_*) Q(d f)||_HS^2. The bound is:
   - exact, at all orders in ell, and valid for every Weyl pair;
   - controlled by the (x_2,x_3)-extent s alone;
   - dilation invariant.

   The trace formula also gives an operational meaning to r >> ell: a ball must satisfy both s^2 >> ell r_* and s << r_*.

Nothing here touches K_0, H_D or the commutative condensate form of `ass:dictionary`. Problem A stays OPEN. This is a PROGRAMME-CONDITIONAL sub-lemma plus one bounded negative.

## Target choice

I chose a bundle of (a) and (b), both edges in chain 4: `A.map.rank4-alphan-selection` (SME A1) and `A.map.rank4-commutative-bridge` (SME A2, partial). I did not choose (c), `A.map.rank4-dictionary-free-cut`.

Why:
- (a) is the SME's top route, and its computation is bounded. Its first step is the trace on Q(C_c^inf(Omega)). That trace is new, derivation-grade data: 142 and 143 both state that they "do not regulate the trace ... or treat the trace", and ch17 Problem A requires a derivation to "specify the Hilbert space, Weyl map, continuum limit, and error at each order".
- (b) consumes exactly the same object. The HS unitarity from (a) is the norm that turns the exact local decomposition into a quantitative error bound. Bundling is justified by this shared derivation, not by proposal count.
- The pathfinder warned that "covariance under U alone may only restate 143". The new data I name are (i) the trace and pairing formula with rho, (ii) the antisymmetric invariant gauge A and S^kappa, and (iii) the HS remainder bound. None of these is in 142/143.
- (c) was ranked first by the pathfinder, but nothing on the page builds a cut. Time-space noncommutativity on E_0, E_1 blocks the BW step beyond Gaussian order (appH 142 scope; GomisMehen2000). adversary-P-1258 F3 also records that the cut is the same object as G.cut-pm and B.relational-wedge. Its plausible outcome is a bounded negative, so (b) ranks above it for positive data. A positive result there also needs the local constant-Theta form delivered here (see Remaining open step).

## Target and status

- Problem A (appH `sec:status-A`, Ledger label, read live): "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL."
- ch17 `sec:ch17-coeff` Problem A: "OPEN; CRITICAL PATH for the matrix-derived label ... A derivation must specify the Hilbert space, Weyl map, continuum limit, and error at each order in Theta."
- Original target / Missing step (appH): "An error-controlled identification of the algebraic inclusion generated by K_0 (or of [X,Phi]) with the modular Hamiltonian H_D of a causal diamond, or with the mutual-information functional U_ent[I(A:B)], that holds for the general (non-quadratic) matrix model before the composite metric is defined."
- Gating relation (ch17, the paragraph after the dependency list): "A derivation of B or F that still invokes Assumption~\ref{ass:dictionary} is DERIVED only after Problem~A is." A is therefore the upstream gate for B and F.
- Discrepancies: none between appH and ch17. One note on the dispatch: the PRE hash eeb15cd3... in the dispatch is the SHA-1 (it matches), not sha256 or git hash-object.
- Classification of this package: PROGRAMME-CONDITIONAL (a sub-lemma in a stated class). It does not reach the target.

## Source reading

Digest + targeted reads. `make_digest.py --check` printed DIGEST CURRENT. That is vacuous on a dirty tree, so I read the working-tree files directly. Read in full:
- appH `sec:status-A`, L13-185: ledger, free/Poisson, general sector, flat Abelian, the 105-108 paragraphs, 142, 143 and the Missing step.
- ch17 Problem A (L375-394) and the gating passage (L660-676).
- ch03 `def:matrix-coords`, `eq:Smatrix`, `def:matrix-coords-ext` (L95-190), `ass:dictionary` / `eq:dictionary` (L330-370) and `rem:ch3-trace-quadratic` (L449-475).
- The SME scout 20261129-2035, adversary-P-20261129-1605 (all of it), adversary-P-20261129-1258 (findings index and chain-2/3 content; it has no chain-4 findings), 143 review-r1 (scope, avenues, A1-A7 answers) and the frontier edges for (a), (b) and (c).

`label_index.py` was run for every label I use: rem:ch3-trace-quadratic, ass:dictionary, def:matrix-coords(-ext), eq:dictionary, eq:Smatrix. All are defined. No unreadable files.

## Research and reasoning

Conventions are those of 142/143:
- y = (zeta, p) with {zeta_i, p_j} = delta_ij;
- W is the standard Weyl quantization;
- x_0 = -ell zeta.p, x_1 = ell(zeta_1 p_2 - zeta_2 p_1), x_2 = -ell zeta_1, x_3 = -ell zeta_2;
- Theta_kl(x) = ell c_kl^m x_m, with the A_{4,12} constants.

**1. Trace.**
- Pool/Plancherel: W is unitary from L^2(R^4, (2pi)^-2 dy) onto HS(L^2(R^2)).
- The trace formula Tr W(F) = (2pi)^-2 int F holds for Schwartz F. This is rem:ch3-trace-quadratic with |Pf| = 1 for the canonical pair; C6 checks the normalisation independently through Wigner functions.
- x is a diffeomorphism from {zeta != 0} onto Omega (142), with det Dx = -ell^4 |zeta|^2 = -Pf Theta(x) (C4).
- {zeta = 0} is Lebesgue-null. Changing variables gives the trace and pairing formulas, and Q = W o x^* is unitary onto HS.
- For f, g in C_c^inf(Omega), (f o x) #_Moyal (g o x) is Schwartz, so int rho f*g = int (f o x)#(g o x) dy = int fg rho.
- Uniqueness of rho: the V_k = Theta_kl d_l have div_rho = 0 (C7). They span T Omega, since det Theta = Pf^2 > 0. So any smooth mu with int mu {f,g} = 0 for all f, g satisfies V_k(mu/rho) = 0, and mu/rho is constant on the connected set Omega.
- The Lebesgue divergence of V_k is ell(2,0,0,0) = ell tr ad E_k (C7). This is the SME's modular-class remark, checked against the manuscript conventions.
- Weyl pairs: Q_{alpha,n}(f) = U Q(f(.+delta)) U^-1, where delta lies in the (x_0, x_1) directions and rho and Theta depend only on (x_2, x_3) (C8). Hence trace, pairing and HS unitarity are common to all pairs. The commutator identity follows by conjugating with U, because U^-1 X_k U = X_k + const.

**2. Closedness and S.**
- The rho-adjoint of eps is -eps - div_rho(eps) = -eps - 2. Since d_a eps = (eps+1) d_a, the adjoint of (eps+c) d^2 is (-eps - 4 + c) d^2, which is antisymmetric iff c = 2 (C9 solves for c).
- A commutes with the V_k because V_k has (x_0,x_1)-independent coefficients that are homogeneous of degree 1 (C10).
- A(x_k x_l) = 8 S_kl / ell^2, with S = ell^2 diag(1/2, -1/2, 0, 0) recomputed from Moyal (C11).
- For T = exp(kappa ell^2 A), T x_k = x_k, so X_k X_l = Q(x_k x_l + i Theta/2 + S) = Q^kappa(x_k x_l + i Theta/2 + S - kappa ell^2 A(x_k x_l)), and S^kappa = (1 - 8 kappa) S (C11, checked on a kappa grid).
- Formal unitarity T^* T = 1 follows from A^* = -A, coefficientwise in ell (order ell^4 checked numerically in C11). This gives the trace and pairing identities for Q^kappa. Covariance comes from the metaplectic covariance of Q and [A, V_k] = 0.
- Q^kappa is not a Weyl-pair map for kappa != 0, since all Weyl pairs share S (143).
- Anti-Wick: its Weyl symbol is F convolved with pi^-n e^{-|y|^2}. The kernel has unit mass, so the trace is the same. The pairing is multiplied by e^{-|k|^2/2} in Fourier space, so it is not HS-isometric (C12; standard Berezin fact).
- Hypotheses of the negative:
  - (h1) formal series in ell;
  - (h2) differential-operator gauges T = 1 + O(ell^2);
  - (h3) criteria built from Tr and products only: unit, coordinates, reality, covariance, trace, HS pairing.

**3. Local form.**
- x_0 and x_1 are homogeneous quadratic, and x_2 and x_3 are linear (C13). Hence x(y_* + v) = x_* + Dx(y_*) v + x^(2)(v) exactly.
- Dx Pi Dx^T = Theta(x(y)) (C4), so [Y_k, Y_l] = i Theta(x_*).
- In u = x_* + Dx(y_*)(y - y_*), x_k = u_k + theta_k(u), with theta_{0,1} quadratic and theta_{2,3} = 0. The Moyal commutator of X_k with an arbitrary quartic phi(u) equals the appH flat-Abelian formula i Theta_* d phi + i Theta_*(d theta_k)(d phi) exactly (C13).
- Theta is linear in x, independent of v_0 and v_1, and Theta(v)^T Theta(v) = ell^2 (v_2^2 + v_3^2) 1 (C14). Pointwise this gives |Theta(x - x_*) grad f| = ell |dx_23| |grad f| <= (s/r_*) |Theta(x_*) grad f|. The HS identity turns this into the stated bound (C14, numeric with slab bumps; ratio identity over 400 random draws with ell from 1e-3 to 1e2 and s/r_* > 1).
- Ball weight: int over B_s of rho = (pi^2 s^4 / 2) / (ell^2 r_*^2) (1 + O(s/r_*)).

**Comparison with the original target.** The Missing step needs H_D for the general model. This package supplies two of the items that ch17 asks a derivation to specify, and only on one exact background: the trace (Hilbert-space measure) and an all-order error statement for the commutator. It does not address K_0, the half-sided inclusion, the state, MI or the commutative condensate.

**Literature.**
- Relied on: the Weyl/Moyal trace identity, already in the manuscript (rem:ch3-trace-quadratic); Pool's HS unitarity of the Weyl map (standard, not cited in the payload); Berezin anti-Wick contraction (standard; checked by C12).
- SME leads not relied on: Dito math/9905080 and Connes-Flato-Sternheimer on closed star products. The Gutt map is compared only through its value S = 0 on quadratics, which follows directly from symmetrisation.
- No new citation. Not independently verified: any published closedness classification for non-unimodular g^*.

## Claim classification

| Claim | Class |
|---|---|
| Tr Q(f) = (2pi)^-2 int rho f; HS pairing; Q unitary onto HS; int rho f*g = int rho fg | established derivation (exact, on C_c^inf(Omega)) |
| rho unique Hamiltonian-invariant density up to a constant; Lebesgue not one (div V_0 = 2 ell = ell tr ad E_0) | established |
| All Weyl pairs share trace, pairing and the commutator identity | established |
| A rho-antisymmetric (c = 2 unique), G-invariant, kills 1 and x_k; A(x_k x_l) = 8S/ell^2 | established identity |
| Q^kappa satisfies all listed conditions with S^kappa = (1 - 8kappa) S | established as formal series in ell; whether it is exact as a unitary is unresolved |
| Closedness does not select S or (alpha,n) | bounded negative under (h1)-(h3) |
| Anti-Wick: same trace, not HS-isometric | established (standard) |
| X_k = Y_k + N_k; flat-Abelian form with no Theta^3 term; HS remainder bound <= s/r_* | established derivation (exact, all orders) |
| Ball weight and window s^2 >> ell r_*, s << r_* requiring r_* >> ell | leading order in s/r_* (estimate stated as such) |
| Relevance to ass:dictionary's commutative condensate | unresolved; not claimed |
| exp(kappa ell^2 A) fails to be unitary because its flow reaches r = 0 in finite time (deficiency at the boundary) | conjecture (proposal only, not in payload) |

## Proposed changes

**File:** `chapters/appH-microscopic-proofs.tex`, `sec:status-A`.

**Insertion:** immediately before the Missing step. The anchor occurs exactly once (the generator asserts it):
```
\paragraph{Missing step.}
An error-controlled identification of the algebraic inclusion generated
```
- Predecessor: the 143 block, asserted to be `\paragraph{Weyl pairs of the rank-\(4\) stationary point.}` and its continuation paragraph.
- Join: blank line.
- Nothing is replaced. All existing text, including 142, 143 and the Missing step, stays.
- No stale passages are created. The 142 sentence "semiclassical regime is r >> ell" is refined, not contradicted. The 143 clause "They do not treat ... other criteria for selecting the Weyl map, the trace" stays true as a scope statement of those paragraphs, since the new paragraph treats the trace.

**Payload:** `payload-r1.tex` (CRLF, ASCII, 7104 B), generated from `payload_src_r1.tex`, which was written with the Write tool and edited only with Python byte replacements:

```latex
\paragraph{Matrix trace and closedness on the rank-\(4\) stationary point.} Keep the background, the chart \(x\), the set \(\Omega\) and the Weyl pairs of the paragraphs on the rank-\(4\) stationary point and on its Weyl pairs, and put \(\rho=1/\operatorname{Pf}\Theta=\ell^{-2}r^{-2}\) on \(\Omega\). ...
```

The full text is in `payload-r1.tex`; the gatekeeper should review that file byte for byte. It has three parts:
- (i) the trace paragraph with two displays: the trace/pairing formula and A;
- (ii) the paragraph on closedness and S;
- (iii) the local-form paragraph with three displays: the decomposition, R_k and the HS bound. It ends with the scope sentences and the single closer "These two paragraphs therefore do not derive the dictionary assumption and do not close Problem~A."

Labels referenced: `rem:ch3-trace-quadratic` and `ass:dictionary`, both verified to exist. No new labels, no citations, no bib changes.

## Verification scripts

- `s145_trace_bridge.py` covers the mathematics, checks C1-C14:
  - each check prints PASS or FAIL;
  - each check that could be vacuous has a CTRL whose teeth must fire;
  - it exits 0 iff everything passes;
  - output is in `s145_trace_bridge.out`; runtime is about 12 minutes because of the 61^4 numeric grids.
- `mk_payload_145_r1.py` is the generator. On top of the payload_kit guards it adds:
  - status-surface;
  - backslash-token survival, in four parts: (a) a whitelist of control words (positive control \rho -> \ho), (b) doubled backslash (control \\Theta), (c) orphan command names (control \kappa -> kappa), (d) pinned token counts equal to the `grep -o` counts on the source (control: count changes);
  - line-start command-tail (controls: an injected line starting `ho=1`, and `arepsilon` at line start).

  It also pins PRE, asserts the predecessor and join, and recomputes POST by slicing. Output is in `mk_payload_145_r1.out`.
- `cert_145_r1.out` is the out-of-repo compile certificate.
- Edit helpers, kept for audit: `fix_gen.py`, `fix_src.py`, `fix_src2.py`, `fix_s145.py`, `peek_src.py`, `dbg_c13.py`.
  - The first run of s145 failed C13, because it treated x_2, x_3 as quadratic. `dbg_c13.py` isolated this.
  - The script and the payload were corrected: x^(2) is the quadratic part, and theta_2 = theta_3 = 0. A new CTRL in C13 now fires on the wrong form.
  - The C6 teeth were dead in the first run and were replaced by a positive-definite case.

**Reproduction pack** (from the repo root):
```
python proposals/145-a-rank4-trace-closedness-local-moyal/s145_trace_bridge.py
python proposals/145-a-rank4-trace-closedness-local-moyal/mk_payload_145_r1.py
python scripts/payload_kit.py cert <scratch-outside-repo> chapters/appH-microscopic-proofs.tex=proposals/145-a-rank4-trace-closedness-local-moyal/appH-spliced-r1.tex --probe "Local constant" --probe "Matrix trace and closedness"
```

Expected invariants:
- C4: det Dx = -ell^4 (z1^2 + z2^2); Pf Theta = ell^2 (x2^2 + x3^2).
- C5: relative deviation of order 1e-4; the Lebesgue control fires.
- C6: trace sum = 7/6 = 1/(2t) at t = 3/7; integrals of the Moyal terms are [0,0,0].
- C7: divL = [2*ell, 0, 0, 0]; tr ad = [2, 0, 0, 0].
- C9: A^* + A = 2(c-2)(d0^2 - d1^2)h; c = [2].
- C11: S diagonal [ell^2/2, -ell^2/2, 0, 0]; A(xx) diagonal [4, -4, 0, 0]; S^kappa = (1 - 8kappa) S.
- C13: all PASS (after the fix) and the CTRL fires.
- C14: pointwise ratio = |dx_23|/r_*.
- Final line: "ALL CHECKS PASS".

Generator lines (pasted):
```
payload guards: CLEAN
CTRL-FIRED ... (19 kit controls) ; CTRL-FIRED status-surface
CTRL-FIRED backslash-token unknown-word (\rho -> \ho)
CTRL-FIRED backslash-token doubled (\\Theta)
CTRL-FIRED backslash-token orphan (\kappa -> kappa)
token counts: {'rho': 13, 'Theta': 19, 'partial': 8, 'ell': 15, 'zeta': 7, 'Omega': 15, 'kappa': 14, 'varepsilon': 4}
CTRL-FIRED backslash-token survival count
CTRL-FIRED line-start command-tail (ho=1, arepsilon)
PRE   sha1 eeb15cd337824e578acd750dab6067632c6d3883  957084 B
INS   sha1 ff7d898ebe7b0f7ef66f0bf09b6bb270d2aec7fc  7104 B at PRE line 176
POST  sha1 17d9ce91f720cf067d2eda25e5849e508696efba  964188 B
join OK: predecessor = item-143 Weyl-pairs block; successor = Missing step
```
(25 FIRED, 0 DEAD.)

Certificate lines:
```
17d9ce91f720cf067d2eda25e5849e508696efba chapters/appH-microscopic-proofs.tex (964188 B)
sequence: pdflatex; bibtex; pdflatex; pdflatex  rc=[0, 0, 0, 0]
undefined citations: 0, undefined references: 0, multiply defined: 0
Overfull hbox: total 0, > 2.0pt 0, max 0.000pt
probe 'Local constant': 1 ; probe 'Matrix trace and closedness': 1
CERT PASS
```

Right-margin scan: 0 Overfull boxes in the spliced build.

PRE was re-hashed live just before the final generator run. It was still eeb15cd3..., so chain 146 had not integrated. If 146 integrates first, re-run the generator: the anchor sits in sec:status-A, which is disjoint from 146's passages, so only PRE and POST change.

## Adversary tests

- **A1 (tautology of the bracket).** Accepted. The identity [X_k, Q(f)] = iQ(Theta d f) is used only as an input; it is exact and holds for all r. The package does not claim that it "reproduces eq:dictionary". The new content is (i) the trace and HS norm, (ii) the exact decomposition into a constant-Theta pair plus a quadratic fluctuation, and (iii) the quantitative remainder in that norm. The part that can fail is stated: the remainder is not small unless s << r_*, and the window is empty unless r_* >> ell.
- **A2 (commutative versus noncentral class).** Stated in the first lines and in the payload. The class tested is the noncentral A_{4,12} class. It is mapped, exactly and locally, into the constant-Theta flat-Abelian fluctuating class (appH "explicit Weyl data"), not into the literal "commutative coordinates x^mu I plus fluctuations" of ass:dictionary. Nothing is claimed about the Presentation-B vacuum. The payload says "not the commutative condensate of Assumption~\ref{ass:dictionary}".
- **A3 (kinetic no-go).** No kinetic comparator is used. Euclidean label sums appear only in a norm statement, and no eta- or g^(0)-contracted kinetic transfer is made, so the no-go is not engaged.
- **A4 (trace and domain; log-divergent measure).** Addressed directly:
  - The trace is defined on Q(C_c^inf(Omega)), where it is trace class and finite.
  - The log divergence of int rho (at r -> 0 and r -> infinity, plus the (x_0,x_1) volume) affects only symbols that are not compactly supported, such as polynomials and the action density. The payload states that the action trace is not regulated.
  - Inner product on fluctuations: L^2(Omega, rho). Function space: C_c^inf(Omega).
  - "Slowly varying" under dilation invariance: the error ratio s/r_* is invariant under coadjoint dilations, and the many-states condition is s^2 >> ell r_*.
  - The indefinite-Laplacian self-adjointness question (the A4 conjecture) is not touched. The exact unitarity of exp(kappa ell^2 A) is explicitly left open.
- **A5 (which Phi).** Phi = Q(f) is an arbitrary Hilbert-Schmidt operator, since Q is onto HS, which is reading (a). The bound needs f in C_c^inf of a slab. Neither the fluctuation a_mu (b) nor the Presentation-B field (c) is used.
- **A6 (UV/IR mixing, Gomis-Mehen).** The package is tree level: operator identities and a trace, with no loops and no interaction. Neither result is carried. The payload does not treat the Lorentzian contraction or a modular flow.
- **A7 (r >> ell framing).** Corrected. The bracket is exact for all r. The regime r >> ell enters only through the window s^2 >> ell r_* with s << r_*, which is derived from the trace formula.
- **1258 F3 (cut object shared with G.cut-pm and B.relational-wedge).** This applies to option (c), which was not chosen. It is recorded under Remaining open step.
- **1258 F1, F2 and F4-F6.** These concern chain 3 (Problem B) and do not apply.

## Decisions Taken

- **D1.** I bundled (a) with (b) because they share the HS-unitarity derivation. Rejected: (a) alone, whose headline would be a bounded negative, which is a low-value submission under the 2026-11-20 directive; (c), for the reasons in Target choice.
- **D2.** The negative in (a) is stated with its hypotheses (h1)-(h3) and an explicit witness. It is not stated as "no matrix criterion selects S".
- **D3.** Q^kappa is presented only as a formal series. The exact-unitarity question is kept out of the payload's claims and recorded as an open avenue.
- **D4.** The anti-Wick map is mentioned in one clause, because the SME asked for the comparison. I did not treat Steinacker's quasi-coherent map, which needs the displacement Hamiltonian and is out of scope.
- **D5.** I fixed the C13 error, which affected the manuscript wording, before submission. No claim depended on the wrong form, because N_2 = N_3 = 0 only simplifies the decomposition.

## Milestone assessment

Routine. Exact derived data, namely the trace and an error-controlled local constant-Theta form, on one exact noncentral background, plus a bounded negative. No critical-path step is derived.

## Status-label recommendation

Current critical-path set from ch17 / appH: A, B, C, D1, E, F, G-derived, N. Affected label: Problem A, which stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. No change is recommended.

## Author decision needed

None.

## Remaining open step

To close Problem A one still needs the Missing step itself: an error-controlled identification of the K_0 inclusion, or of [X, Phi], with H_D, or with the MI functional, for the general matrix model.

Ranked avenues opened or left by this package, derivation-first:
1. **Exact closedness.**
   - What: decide whether exp(kappa ell^2 A), or any rho-antisymmetric invariant gauge that shifts S, is essentially anti-self-adjoint on L^2(Omega, rho).
   - Why it matters: if every such gauge needs a boundary condition at r = 0, exact (non-formal) HS isometry could select S. That would be positive data for chart selection (appH L140/L162).
   - Status: conjecture, suggested by the incomplete flow toward r = 0.
2. **Local Weyl map from the local pair.**
   - What: use the Y_k pair at each point to define the local Weyl map, compare it with Q on slab-supported f in HS norm (products, not only commutators), and aim for an error-controlled local star product.
   - Why it matters: this is the next part of SME A2 and the input that `A.map.rank4-dictionary-free-cut` needs, since a cut needs a local Moyal algebra.
3. **The "commutative" reading.**
   - What: derive whether the constant-Theta fluctuating class is the "commutative condensate" of ass:dictionary in a limit (Theta(x_*)/s^2 -> 0).
   - Note: this is a manuscript-level question about the assumption's hypothesis class; any change to it would be STRUCTURAL and belongs to the fundamentality agent.
4. **Cut.** A dictionary-free cut on this background, now with an explicit local trace. Merge with G.cut-pm before integration.
5. **Bottom of the list.** Further closedness criteria built only from Tr and products. The structural reason this is unlikely to help: every such functional of the matrices is independent of the map, so only conditions that tie the map to its use can select. The expected outcome is the same negative in a wider class.

Gating: A gates the DERIVED status of B and F (ch17). The trace formula transfers to any B or F computation done on this background.

## Special instructions for the gatekeeper

- Do not let the text assert:
  - that S or (alpha,n) is selected;
  - that ass:dictionary is derived or tested;
  - that the local form reaches the commutative condensate;
  - that Q^kappa is an exact unitary map;
  - anything about K_0, H_D, MI, Lorentzian structure or the action trace.
- Re-check:
  - the adjoint computation (eps^* = -eps - 2; c = 2 unique);
  - the C13 fix (x_2, x_3 are linear; N_2 = N_3 = 0);
  - Theta(v)^T Theta(v) = ell^2 |v_23|^2 1;
  - that the HS bound uses Euclidean label sums only;
  - the ball-weight constant pi^2/2 (4-ball volume) and that it is stated as leading order;
  - "Pfaffian of modulus one" for the canonical pair (Pf = -1 in the ordering (zeta_1, zeta_2, p_1, p_2)).
- Run s145 at off-default values: change ell and the y_* used in C13, and the kappa grid.
- Re-hash appH if chain 146 has integrated.
