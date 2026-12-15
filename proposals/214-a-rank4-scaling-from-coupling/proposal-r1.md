# Proposal 214-a-rank4-scaling-from-coupling, round 1

## Result

This package takes review-213 avenue 1: derive the scaling property (S) from coupling-uniformity of the background-field expansion. The outcome is a positive sub-lemma with a precise statement of what uniformity does and does not give.

1. **The expansion form is confirmed** (established). Every one of S_2, S_3 (appH L1673) and S_4 (L1735) carries 1/g_YM^2. The first-order term vanishes at the stationary point (L1733; stationary iff w_0 = w_1, L156/L1332). The constant shifts drop out. Hence S_g[X+g f] - S_g[X] = s_2(f) + g s_3(f) + g^2 s_4(f) with s_n = g^2 S_n independent of g. A dilation delta_lambda at fixed canonical fluctuation (Y-X)/g is the change of coupling g -> lambda g, up to the factor lambda^2. On canonical fluctuations the gauge group acts by f -> VfV* + g^{-1} gamma_V. That action depends on g.

2. **Uniformity in the coupling**, made precise. A family (T_g), g in an open interval I, acts by one map on canonical fluctuations, i.e. T_{g'} = delta_{g'/g} T_g delta_{g/g'}. Assume every member is gauge covariant (one U) and T = T_{g_YM} preserves Delta S. This gives the covariance relation n(VfV* + t gamma_V) = W n(f) W* + t gamma'_W for t in g_YM/I. Item 213 derived that relation from (S)+(G) and then consumed it. From it, with no continuity and with no (S):
   - the translation identity for all real r;
   - Ad-covariance;
   - n(0) = c_*, a constant shift;
   - T = T_c + kappa with T_c in the class and kappa = sigma(Tr a, c) - Rc, where sigma is now **an arbitrary function**.

   The converse also holds.

3. **Consequences** (established, given the hypotheses).
   - (S) holds modulo constant shifts: T delta_t - delta_t T = kappa∘delta_t - t kappa, a multiple of 1.
   - The class-level statements of item 213, and with them every recorded use (item-212 audit), hold with (S) replaced by uniformity.
   - The scaling property **itself** holds iff sigma is positively homogeneous. Equivalently, the transported maps delta_lambda T delta_lambda^{-1} all equal T, so the family also does not depend on the coupling as a family of maps of the configurations. Stated plainly: **(S) is exactly uniformity in the coupling plus coupling-independence of the configuration maps.** Uniformity alone is strictly weaker; the witness is Y_0 -> Y_0 + (Tr a_2)^2.

4. **Teeth.**
   - Covariance at the single coupling g_YM does not suffice. Item 213's T_s = Ad exp(s[Y_2,Y_3]) is covariant at g_YM but belongs to no uniform covariant family, because it is not affine modulo shifts.
   - Item 213's removal of kappa by finite-rank truncation depended on (S). Without (S), truncation gives sigma(x,c) - Rc = lim_j sigma(x+jc, 0). With continuity of sigma(x,·) at 0, this forces kappa = c_*, and c_* = 0 when T(X) = X.
   - A discontinuous arctan shift is truncation-compatible with kappa ≠ 0.

**Classification.** This is a PROGRAMME-CONDITIONAL sub-lemma.
- The input (S) of the 202-213 sub-chain is replaced, for every recorded use, by a strictly weaker input: gauge covariance of a coupling-uniform family on an interval. It is **not** derived from the matrix integral.
- It closes nothing in Problem A. No label changes.

## Target and status

- **Problem A** (appH L12-21, verbatim): "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL. The general matrix-to-modular map remains unproved. A scope-limited Presentation-B model may retain Assumption~\ref{ass:dictionary} and claims no derivation from the matrix model."
- **ch17 completion item:** "Problem~A: Assumption~\ref{ass:dictionary} is derived, or the chains of the other items are re-derived without invoking it." The ch17 order of work places A and E outside the sequence; a B or F chain that still invokes ass:dictionary is DERIVED only after A is. So A gates B and F.
- **Original target:** derive ass:dictionary (ch03 L346-361).
- **Missing step:** appH L2155-2160, an error-controlled identification of the K_0-generated inclusion with H_D, or with U_ent[I(A:B)], for the general matrix model. This package does not touch it.
- **Sub-chain dependency:** items 202-213 consume the symmetry input. Item 213 reduced (A) to (S)+(G)+(K). This package reduces (S)+(G) to uniform covariance, for every recorded use.
- **Classification:** PROGRAMME-CONDITIONAL.
- **Critical-path set** (re-derived from the ch17 criterion and the ledger): A, B, C, D1, E, F, G-derived, N. Only A is touched. No discrepancy between appH and ch17 was found for A.

## Source reading

Digest + targeted reads. DIGEST CURRENT. Dirty chapters: appH only, from items 211-213, uncommitted as expected. Live appH re-hashed at start, after the resume and before writing: d10cee0251cc955ae38193bc305f00ff68dfe036, 1,291,111 B.

Read in full:
- appH L12-21 (A ledger), L140-160 (rank-4 point, stationarity, A_{4,12}), L1318-1340 (S_2, D, stationarity w_0 = w_1), L1669-1676 (S_3), L1731-1740 (S_4, first-order term vanishes), L1840-2160 (items 204-213 and Missing step);
- ch03 eq:Smatrix (L139-156) and ass:dictionary (L346-361);
- the ch17 order-of-work passage and completion items (L640-735 region);
- review-213-r1 (avenues);
- ledger ## 213.

The 206-r2, 210-r2 and 212-r2 reviews were not re-read in full this round. Their content bearing on this package (the uses audit, kappa) is restated in appH items 210-213, which I read in full.

label_index: def:rhoD (ch06 L133) and eq:Smatrix (ch03 L143) are the only refs used. No full scan. This is not a 3(c) package: it is a new conditional paragraph with no definition, assumption, scope or status edit. Integration ordinal 138 triggers the gatekeeper's 3(a) scan, so all src references are given by line.

## Research and reasoning

### 1. Expansion
With Y = X + a and K_{μν} = K̄ + k^(1) + k^(2) (L1733), S = -(1/4g^2) Σ w_μ w_ν Tr(K K) is a degree-4 polynomial in a:
- the linear term is the first variation, which is 0 at the stationary point;
- S_2, S_3 = -(1/2g^2) Σ ww Tr(k1 k2) and S_4 = -(1/4g^2) Σ ww Tr(k2 k2) each carry g^{-2}.

Put a = g f. Then S_n[g f] = g^n S_n[f], so S_g[X+gf] - S_g[X] = Σ_n g^{n-2} s_n(f).

Dilation: S_g[X + λ g f] - S_g[X] = Σ g^{-2}(λg)^n s_n(f) = λ^2 Σ (λg)^{n-2} s_n(f). Gauge: VYV* = X + γ_V + V(Y-X)V*, so f ↦ VfV* + γ_V/g. (V0-V3)

### 2. From the family to T
- **Uniformity:** T_g(X+gf) = X + g τ(f) for one τ. This is equivalent to T_{g'} = δ_{g'/g} T_g δ_{g/g'}.
- **Covariance of T_g:** T_g(VZV*) = W T_g(Z) W*. With T_g = δ_λ T δ_λ^{-1} and λ = g/g_YM, this is equivalent to T(δ_λ^{-1}(V δ_λ(Z) V*)) = δ_λ^{-1}(W δ_λ(T Z) W*).
- Since δ_{1/λ}(V δ_λ(Z) V*) = X + λ^{-1}γ_V + V(Z-X)V*, this is the displayed relation with t = 1/λ = g_YM/g.

### 3. Translation identity without (S)
- Take t, t' ∈ J = g_YM/I and any k. Put h = V*(k - t'γ_V)V, which is a fluctuation because V*γ_V V = -γ_{V*}. Applying the relation at t and at t' and subtracting gives n(k + (t-t')γ_V) = n(k) + (t-t')γ'_W.
- J - J ⊇ (-ε, ε). Iterating m steps of r/m gives the identity for all real r.
- Taking r = t in the relation then gives n(VhV*) = W n(h) W*.
- n(0) = W n(0) W* for all W ∈ U U_0 U* = U_0, since U D_0 = D_0. The finite-rank part commutes with all rank-one phases, so it is 0 (item-206 commutant argument, L1900-1902). So n(0) = c_* is scalar.
- n' = n - c_* has the translation identity, Ad-covariance and n'(0) = 0. These are exactly the ingredients item 213 (appH L2116-2136) uses after its (S)-step: additivity on F_0^4 via the span lemma, real-linearity, commutant, and ρ = Rx.
- (S) entered item 213 at two more points: n(0) = 0, replaced here by c_*; and homogeneity of σ (L2136), dropped here. So n(a+c) = RUaU* + σ(Tr a, c), with σ arbitrary and σ(0,0) = c_*.
- κ is scalar, so T_c preserves ΔS. Item 206 then gives R^T diag(w) R = diag(w) and T_c in the class.

### 4. Converse
δ_λ T δ_λ^{-1}(X+a+c) = X + RUaU* + λσ(x/λ, c/λ). This is again of the form T_c + κ. Gauge covariance of any T_c + κ, with σ arbitrary:
- δ-free covariance: the finite-rank part of VYV* - X has trace Tr a, because Tr γ_V = 0 (span lemma, L2121).
- RUγ_V U* = γ'_W, because RUXU* = X - C with C scalar.
- ΔS depends only on commutators.

So the transported family is uniform and covariant on all of (0, ∞). (V4a, V5)

### 5. (S) versus uniformity
- T δ_t - δ_t T = κ(δ_t ·) - tκ, because T_c is affine and fixes X. This is scalar (V4d).
- (S) holds ⇔ σ(tx, tc) = tσ(x, c) ⇔ δ_λ T δ_λ^{-1} = T for all λ.
- So (S) is uniformity ∧ configuration-frame coupling-independence.

The configuration-frame requirement on its own is vacuous: S_g = g^{-2} S_1, so a symmetry at one coupling is a symmetry at all. Only in conjunction with uniformity does it become (S). This answers the dispatch question directly. Coupling-uniformity, defined as gauge covariance of the transported family, is **not** equivalent to (S): it is strictly weaker (V4 CTRL). The requirement was not defined to be (S); the extra content of (S) sits only in σ, which no recorded use reads.

### 6. Single coupling insufficient
T_s (L2142-2151) is covariant at λ = 1 and preserves ΔS. If it belonged to a family that is covariant on an interval, §3 would make it T_c + κ, hence affine modulo shifts. That contradicts the m_3 certificate (L2147-2151). Numerically, the transported T_s fails covariance at λ ≠ 1 (V6 CTRL). At λ = 1 the tooth correctly does not fire (off-default run `4 99 1.0`).

### 7. Truncation without (S)
- Take a_l = x_l P_{u_1}, where u_1 is the first Gram-Schmidt vector of the basis defining Q_j (appH L2063, item 210). Then Q_j(a+c)Q_j = a + cQ_j, so n = RU(a + cQ_j)U* + σ(x + jc, 0). The strong limit gives Ψ(x,c) := σ(x,c) - Rc = lim_j ψ(x + jc), where ψ = σ(·,0).
- Ψ(x+c, c) = Ψ(x, c) by index shift. Ψ(x, mc) = Ψ(x, c) by passing to a subsequence.
- If σ(x,·) is continuous at 0, then Ψ(x, c) = Ψ(x, c/m) → σ(x, 0) = ψ(x). So ψ(x+c) = ψ(x) for all c, ψ ≡ ψ(0) = c_*, and κ ≡ c_*.
- Arctan example: ψ(y) = arctan(y_2) e_0, and Ψ = (π/2) sgn c_2 when c_2 ≠ 0. General a: Tr(Q_j a Q_j) = Σλ_i‖Q_j v_i‖^2 → Tr a. When c_2 = 0, continuity of arctan gives the limit. So the map is compatible, with κ ≠ 0. (V7)

### Hypotheses of the reduction (fork record)

| Hypothesis | Relaxation | Explored here |
|---|---|---|
| interval of couplings | isolated couplings; a set whose J-J generates R | single coupling shown insufficient (T_s); discrete sets not treated |
| one U for all g | g-dependent U_g | not treated (scope clause) |
| implemented U | automorphisms or σ_I homomorphisms (items 208/209) | not treated |
| C_{μνλ} = 0, no matter | cubic or matter terms change the g-scaling (the C-term has no g^{-2}) | not treated; the background already needs the antisymmetric C to vanish (L156) |
| uniformity itself | derive from the perturbative matrix integral | open, avenue 1 |

### Literature
None cited or needed. The background-field gauge law δa = g^{-1}Dε + i[ε,a] is standard textbook material, and the payload derives it inline from VYV* without citation.

## Claim classification

| Claim | Class |
|---|---|
| expansion S_2 + gS_3 + g^2S_4, dilation = coupling change, g-dependent gauge action | established identity |
| uniform covariant family ⇒ translation identity, Ad-cov, n(0) scalar | established (conditional on hypotheses) |
| T = T_c + κ, σ arbitrary; converse | conditional result (on uniformity, one U, K) |
| (S) modulo constant shifts; recorded uses hold with uniformity in place of (S) | conditional; uses part conditional on the item-212 audit |
| (S) ⇔ σ homogeneous ⇔ constant transported family; uniformity strictly weaker | established (given the reduction) |
| T_s in no uniform covariant family | established (from the reduction and the item-213 certificate) |
| truncation + continuity ⇒ κ = c_*; arctan counterexample | established |
| uniformity in the coupling from the matrix integral | unresolved (input) |

## Proposed changes

**File:** chapters/appH-microscopic-proofs.tex. Insert-only.
- Insertion point: directly before the unique two-line anchor at PRE L2155-2156:
  ```
  \paragraph{Missing step.}
  An error-controlled identification of the algebraic inclusion generated
  ```
- The single-line heading occurs 9 times in PRE and is never used as the anchor. The anchor is preceded by the item-213 paragraph's closer and a blank line.
- All existing text is kept. Nothing is replaced. The payload is spliced CRLF-normalised with one trailing blank CRLF line.
- Closer count "and close nothing in Problem~A." goes from 30 to 31. No `\label`, no `\cite`, no status token. The `\ref`/`\eqref` targets used are def:rhoD (ch06 L133) and eq:Smatrix (ch03 L143).

```latex
\paragraph{Uniformity in the coupling in place of the scaling property at the rank-\(4\) point.}
Keep the background with its signs \(w_k\), not of split signature, the domain \(\mathcal D_0\), the group \(\mathcal U_0\), the configurations \(Y=X+\mathsf a+c\), the difference \(\Delta S\), the terms \(S_2\), \(S_3\) and \(S_4\), the class, and the dilations \(\delta_t\), the map \(\mathsf n\), the elements \(\gamma_V\), the maps \(T_{\mathrm c}\), the shift \(\kappa\), the scaling property, gauge covariance on the configurations and compatibility with finite-rank truncation of the preceding paragraph.
Write \(S_g\) for the kinetic term of Equation~\eqref{eq:Smatrix} with \(g_{\mathrm{YM}}=g>0\), \(C_{\mu\nu\lambda}=0\) and no matter term, and \(\gamma'_W=WXW^*-X\).
The terms \(S_2\), \(S_3\) and \(S_4\) each carry the factor \(g_{\mathrm{YM}}^{-2}\), the first-order term vanishes at the stationary point, and the constant shifts drop out, so with \(s_n=g^2S_n\), which does not depend on \(g\),
\[
S_g[X+g\mathsf f]-S_g[X]=s_2(\mathsf f)+g\,s_3(\mathsf f)+g^2s_4(\mathsf f)
\]
for every fluctuation \(\mathsf f=\mathsf a+c\).
Hence \(S_g[\delta_\lambda(X+g\mathsf f)]-S_g[X]\) is \(\lambda^2\) times the same expression at the coupling \(\lambda g\): at a fixed canonically normalised fluctuation \((Y-X)/g\), the dilation \(\delta_\lambda\) changes the coupling from \(g\) to \(\lambda g\).
On these fluctuations the gauge group acts by \(\mathsf f\mapsto V\mathsf fV^*+g^{-1}\gamma_V\), which depends on the coupling.
Call a family \((T_g)_{g\in I}\) of transformations of the configurations, indexed by an open interval \(I\subset(0,\infty)\) of couplings, uniform in the coupling when all its members act by one map on the canonically normalised fluctuations, that is, when \(T_{g'}=\delta_{g'/g}\circ T_g\circ\delta_{g/g'}\) for all \(g,g'\in I\).
Let every \(T_g\) be gauge covariant on the configurations, with one unitary or antiunitary \(U\) mapping \(\mathcal D_0\) onto itself, and let \(T=T_{g_{\mathrm{YM}}}\), for one \(g_{\mathrm{YM}}\in I\), preserve \(\Delta S\).
Writing the covariance of \(T_g\) for \(T\), with \(t=g_{\mathrm{YM}}/g\) and \(W=UVU^*\),
\[
\mathsf n(V\mathsf fV^*+t\gamma_V)=W\,\mathsf n(\mathsf f)\,W^*+t\gamma'_W\qquad(t\in g_{\mathrm{YM}}/I),
\]
for every \(V\in\mathcal U_0\) and every fluctuation \(\mathsf f\), which is the relation that the preceding paragraph obtains from the scaling property for all \(t>0\).
Comparing two values of \(t\), whose differences fill an interval about \(0\), and iterating gives \(\mathsf n(\mathsf f+r\gamma_V)=\mathsf n(\mathsf f)+r\gamma'_W\) for every real \(r\), and then \(\mathsf n(V\mathsf fV^*)=W\,\mathsf n(\mathsf f)\,W^*\), without any continuity.
So \(\mathsf n(0)\) commutes with every element of \(\mathcal U_0=U\mathcal U_0U^*\), and its finite-rank part vanishes as in the paragraph on affine gauge-covariant transformations: \(\mathsf n(0)=c_*\) is a constant shift.
The argument of the preceding paragraph then applies to \(\mathsf n-c_*\) without change and gives \(T=T_{\mathrm c}+\kappa\) with \(T_{\mathrm c}\) in the class and \(\kappa(Y)=\sigma(\operatorname{Tr}\mathsf a,c)-Rc\), where now \(\sigma\colon\mathbb R^8\to\mathbb R^4\) is any function, with \(\sigma(0,0)=c_*\).
Conversely, for every such \(T\) the maps \(\delta_\lambda\circ T\circ\delta_\lambda^{-1}\), \(\lambda>0\), are of the same form with \(\sigma\) replaced by \((x,c)\mapsto\lambda\sigma(x/\lambda,c/\lambda)\), so by the argument of the converse of the preceding paragraph, which does not use homogeneity, they are gauge covariant, preserve \(\Delta S\) and form a family uniform in the coupling on all of \((0,\infty)\).
Since \(T_{\mathrm c}\) commutes with every \(\delta_t\), the difference \(T\circ\delta_t-\delta_t\circ T\) is the constant shift \(\kappa\circ\delta_t-t\kappa\): the scaling property holds modulo constant shifts, and the statements of the preceding paragraph that concern only the classes of configurations modulo constant shifts, among them the recorded uses of the symmetry class, hold with the scaling property replaced by uniformity in the coupling.
The scaling property itself holds exactly when \(\sigma\) is positively homogeneous of degree one, that is, exactly when every \(\delta_\lambda\circ T\circ\delta_\lambda^{-1}\), \(\lambda>0\), equals \(T\), so that the family does not depend on the coupling as a family of maps of the configurations.
So uniformity in the coupling together with that independence is the scaling property, while uniformity alone is strictly weaker: the map \(Y_0\mapsto Y_0+(\operatorname{Tr}\mathsf a_2)^2\), the other components unchanged, has the properties above on all of \((0,\infty)\) and not the scaling property.
Gauge covariance at the one coupling \(g_{\mathrm{YM}}\) does not suffice: the one-parameter group \(T_s\) of the preceding paragraph is gauge covariant and preserves \(\Delta S\), but for \(s\neq0\) and \(\mathsf m_3(u)\neq0\) it is not affine modulo constant shifts, so it is the member at \(g_{\mathrm{YM}}\) of no family uniform in the coupling whose members are gauge covariant on an open interval.
Compatibility with finite-rank truncation, applied to the fluctuations \(\mathsf a+c\) with \(\mathsf a_l=x_lP_{u_1}\), \(u_1\) the first vector of the basis defining \(Q_j\), gives
\[
\sigma(x,c)-Rc=\lim_{j\to\infty}\sigma(x+jc,0)
\]
for all \((x,c)\); this limit \(\Psi(x,c)\) satisfies \(\Psi(x+c,c)=\Psi(x,c)\) and \(\Psi(x,mc)=\Psi(x,c)\) for every positive integer \(m\).
If \(\sigma(x,\cdot\,)\) is continuous at \(0\) for every \(x\), then \(\Psi(x,c)=\Psi(x,c/m)\to\sigma(x,0)\), so \(\sigma(\cdot\,,0)\) is invariant under every translation of \(\mathbb R^4\) and \(\kappa=c_*\), which vanishes when \(T(X)=X\).
Without that continuity the shift need not vanish: with \(R=1\), \(U=1\) and \(\sigma(x,c)_k=c_k\) for \(k\neq0\) and \(\sigma(x,c)_0=c_0+\theta(x_2,c_2)\), where \(\theta(x_2,0)=\arctan x_2\) and \(\theta(x_2,c_2)=\tfrac\pi2\operatorname{sgn}c_2\) for \(c_2\neq0\), the map \(T=T_{\mathrm c}+\kappa\) is compatible with finite-rank truncation, since \(\operatorname{Tr}(Q_j\mathsf aQ_j)\to\operatorname{Tr}\mathsf a\) for every \(\mathsf a\), and \(\kappa\neq0\).
These are an exact derivation, from gauge covariance of a family uniform in the coupling over an open interval of couplings and from the kinetic action at one coupling, that \(T\) is an element of the class followed by a constant shift that is a function of \((\operatorname{Tr}\mathsf a,c)\), so that the scaling property holds modulo constant shifts, with its converse, an exact statement that the scaling property is uniformity in the coupling together with independence of the coupling of the maps of the configurations, an explicit uniform map without the scaling property, the exclusion of the one-parameter group \(T_s\), the removal of the shift by compatibility with finite-rank truncation and continuity of \(\sigma\) with an explicit discontinuous compatible shift, and exact symbolic and finite-matrix computations.
They do not derive uniformity in the coupling, gauge covariance, compatibility with finite-rank truncation or continuity of \(\sigma\) from the matrix model or its integral, treat families that are gauge covariant only at isolated couplings or with an implementing operator that depends on the coupling, gauge covariance through automorphisms of \(\mathcal U_0\) that are not implemented by a unitary or antiunitary or through homomorphisms of \(\mathcal U_0\) that are not onto, the maps \(\mathcal Y(1\otimes\mathsf V)\mathcal Y^*\) beyond the statements above, the cubic term with \(C_{\mu\nu\lambda}\neq0\), a matter term or an interacting action, prove that the stated symmetry class is the full symmetry group of the action, derive the selection of \(\mathsf j_{\mathrm P}\), identify the generator of the flow with \(H_D\) of Definition~\ref{def:rhoD}, derive the dictionary assumption, and close nothing in Problem~A.
```

**Stale passages elsewhere:** none.
- The item-213 scope sentence (L2153, "They do not derive the scaling property ... from the matrix model") stays true: this package does not derive (S) either.
- Item 213's statement that truncation removes κ is made under (S) and stays correct. This package adds that without (S) truncation needs continuity of σ.

**Symbol reuse (checked):**
- θ, Ψ, c_* and the coupling g are local to this paragraph.
- Item 204's function g is local to that paragraph and is not carried by any "Keep" list.
- The dilation factor is t, matching item 213. The letter s is reserved for item 213's T_s.

## Verification scripts

All scripts are in `proposals/214-a-rank4-scaling-from-coupling/`.

| Script | Checks |
|---|---|
| `verify214_r1.py [N seed lam]` | V0 stationarity of A_{4,12} iff w_0 = w_1 (sympy; CTRL w_0 ≠ w_1); V1 Laurent expansion in g, g^{-1} term zero at stationary X, s_3/s_4 equal to recorded formulas (CTRL generic X: nonzero g^{-1}); V2 dilation = coupling change; V3 g-dependent gauge action (CTRL wrong g); V4 non-homogeneous witnesses ((Tr a_2)^2, arctan): transported family covariant at 4 λ, ΔS, translation identity at 3 r, T δ_t - δ_t T scalar (CTRL (S) fails); V5 transported family has σ_λ = λσ(·/λ); V6 T_s covariant at λ = 1, not at λ ≠ 1 (CTRL); V7 truncation functional equation, arctan example, continuous σ not compatible |
| `make214_r1.py` | kit selftest; PRE pin; anchor uniqueness and position after item 213; SRC/INS/POST pins; independent CRLF; escape and backslash survival (31 commands with controls); 20 content pins; 27 overclaim tokens with control; kit guards; status/item-number/label controls; insert-only slicing; closer 30→31; idempotence |
| `test_pins_r1.py` | PRE/SRC/INS/POST, insert-only, closer count, no status tokens, with mutation controls |
| `cert214_r1.py` | out-of-repo pdflatex/bibtex compile certificate |

**Reproduction pack** (repo root, Python 3):
```
python proposals/214-a-rank4-scaling-from-coupling/verify214_r1.py            -> SUMMARY N=5 seed=214 lam=1.700: PASS, 0 failures (7 CTRL FIRED)
python proposals/214-a-rank4-scaling-from-coupling/verify214_r1.py 3 7 0.45   -> PASS, 0 failures
python proposals/214-a-rank4-scaling-from-coupling/verify214_r1.py 8 4242 3.3 -> PASS, 0 failures
python proposals/214-a-rank4-scaling-from-coupling/verify214_r1.py 4 99 1.0   -> FAIL ['CTRL-V6 lam=1.00'] (expected: T_s IS covariant at lam=1)
python proposals/214-a-rank4-scaling-from-coupling/make214_r1.py      -> rc 0
python proposals/214-a-rank4-scaling-from-coupling/test_pins_r1.py    -> ALL PINS VERIFIED
python proposals/214-a-rank4-scaling-from-coupling/cert214_r1.py      -> CERT214-R1 PASS
```

**Key invariants:**
- V1b: s_3, s_4 match -½ΣwwTr(k1k2) and -¼ΣwwTr(k2k2) to 1e-8 relative.
- V1a: g^{-1} coefficient |·| < 1e-8 at stationary X.
- V4a: covariance defect of the transported family ≈ 1e-15.
- V6 CTRL: defect ≈ 9.3 at λ = 0.5 (default seed).

Outputs saved: `verify214_r1-output.txt`, `verify214_r1-offdefault-output.txt`, `make214_r1-output.txt`, `test_pins_r1-output.txt`, `cert214_r1-output.txt`, `splice-r1.txt`.

**Kit lines:**
- `SELFTEST PASS (23 positive controls fired; splice/replace/bib invariants hold)`; all kit CTRL-FIRED lines are in `make214_r1-output.txt`.
- `PRE   sha1 d10cee0251cc955ae38193bc305f00ff68dfe036  1291111 B`
- `SRC   sha1 07a2eef9b87d68e8a01130a693f7cf0343c1f481  8012 B` (34 LF lines)
- `INS   sha1 8da96401923ef1750812acd65a39df2a5cbb0111  8048 B  CRLF=35`
- `POST  sha1 52826d8ffa56a5dade8c8f61801d69e18078e862  1299159 B`; anchor PRE L2155 → POST L2190; payload POST L2155-2189.
- `CERT`: rc [0,0,0,0], 0 undefined/multiply defined, Overfull total 0 (>2pt: 0), 561 pp, 14 positive probes = 1 each, closer 31 in PDF and source, 9 negative probes = 0 with controls fired, scratch removed.

## Decisions Taken

- **Formalising "coupling-uniformity".** I chose the canonical-frame transport T_{g'} = δ_{g'/g} T_g δ_{g/g'} with covariance of each member.
  - Rejected (a): configuration-frame independence T_g = T. It is vacuous alone, since S_g ∝ S_1.
  - Rejected (b): the conjunction of both. It is literally (S), and the payload says so plainly instead of adopting it.
  - The chosen form is the weakest that still gives every recorded use.
- **Interval rather than all g > 0.** An interval is all the proof needs, and it is the natural perturbative statement near the physical coupling.
- **One U across couplings** is kept as a hypothesis, recorded in scope. Deriving it was not attempted.
- **Truncation.** I recorded that item 213's κ-removal depends on (S), added the continuity replacement, and gave the explicit counterexample. These are not left implicit.

## Milestone assessment

Routine. This is a positive sub-lemma that weakens a sub-chain input. It derives no critical-path step from the matrix theory, and uniformity remains an input.

## Status-label recommendation

None. Problem A stays OPEN / CRITICAL PATH for the matrix-derived label / PROGRAMME CONDITIONAL. No other label is affected.

## Author decision needed

None.

## Remaining open step

Ranked, derivation-first.

1. **Derive uniformity in the coupling from the matrix integral.** Show that symmetries of the perturbative (background-field, gauge-fixed) expansion of the matrix integral in g are realised by a coupling-independent map of canonical fluctuations that intertwines f ↦ VfV* + g^{-1}γ_V at each order. Natural tools are the BRST / Slavnov-Taylor identity order by order in g. This is positive-aimed and would remove the last sub-chain input for every recorded use.
2. Smoothness modulo U_0-orbit conjugations (review-213 avenue 2).
3. Uniformity with non-implemented, σ_I or coupling-dependent U_g covariance.
4. Matter or cubic (C ≠ 0) terms. These break the uniform g^{-2} scaling and are the only ingredients that could read σ.
5. Discrete coupling sets: a group generated by J - J that is dense but not R. This likely needs continuity and would only reproduce the bound, so it goes at the bottom.

None of these touches the Missing step (the K_0 ↔ H_D identification), which stays the gating item for A, and through ch17 for B and F.

## Special instructions for the gatekeeper

- **Must not be asserted:** that (S) is derived; that uniformity is derived from the matrix model; that anything in A closes.
- **Re-derive:**
  - the t = g_YM/g covariance translation (§2);
  - the differences-and-iteration step (§3), which needs J - J ⊇ (-ε, ε);
  - n(0) scalar;
  - the converse with arbitrary σ (Tr γ_V = 0, RUXU* = X - C);
  - the truncation functional equation (Ψ periodic and ray-invariant, continuity ⇒ constant).
- **Check** that item 213's L2136 is the only use of homogeneity in its decomposition, and that its L2139 class-level conclusions hold for arbitrary σ: T(Y + c') - T(Y) is scalar, and T∘T' = T_cT'_c + scalar.
- **Off-default:** `4 99 1.0` is expected to fail exactly the V6 λ = 1 tooth.
- **Full scan:** this is integration ordinal 138, so the 3(a) full scan is due.
