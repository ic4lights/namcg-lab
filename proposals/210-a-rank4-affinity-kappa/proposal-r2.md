# Proposal 210-a-rank4-affinity-kappa, round 2

## Changes from r1

Review-r1 verdict: ACCEPT WITH REQUIRED REVISIONS (OPEN 0/1, no mechanics findings). Every finding is addressed below. The payload has exactly three edits: two sentences reworded and one sentence inserted. `build_src_r2.py` builds r2 from the pinned r1 source and asserts, with a line-level difflib opcode check, that no other byte changes.

| Finding | Severity | Edit | Where |
|---|---|---|---|
| 1: (Tr) is equivalent to κ = 0 inside (A)+(G)+(S), but r1 left this implicit | major, required | Inserted the review's sentence verbatim after "...which is of the recorded form and lies in the class.": "Under the affinity and gauge-covariance properties and the kinetic action, compatibility with finite-rank truncation is therefore equivalent to \(\kappa=0\)." | payload line 25 (new). Proposal: Result 3b, Research §3b ("What (Tr) is"), Decision 1, claim table row 6 |
| 2: line 13 said both properties "remove the shift", but norm continuity removes only μ | minor, required | Line 13 now reads, verbatim from the review's snippet: "Two regularity properties that every element of the class has constrain the shift on the full configuration space: the first removes \(\mu\), the second the whole shift." | payload line 13; proposal Result heading 3 |
| 3: line 11 holds only modulo constant shifts, since μ Tr is not HS-valued and is undefined off trace class | minor, optional, applied | Line 11 now reads, verbatim from the review's snippet: "Modulo constant shifts, which in the paragraph on quadratic fluctuations are zero directions that are not Hilbert--Schmidt, the Hilbert--Schmidt fluctuations carry only this action." I checked this wording and it is correct (see below). | payload line 11; proposal Result 2 |
| 4: proposal text called (Tr) "the natural compatibility with the finite-N truncations", but a naive large-N limit does not give (Tr) | note (proposal only) | Dropped that phrase from Decision 1. Added the caution to Decision 1, to Research §3b and to avenue 2. The caution is checked numerically by the new V8 in `verify210_r2.py`: s_N = λ/N gives μ = 0 but M = R + λ, so (Tr) fails; s_N = o(1/N) gives M = R. The payload is unchanged here, since it never made the claim. | proposal only |

**Check of the Finding 3 wording.** For a finite-rank fluctuation a, L(a)_k = R_k^l U a_l U* + μ_k^l Tr a_l. The second term is a constant shift. So modulo constant shifts the action is a ↦ R U a U* for every μ. This expression extends to Hilbert–Schmidt a, because ‖R U a U*‖_HS ≤ |R|‖a‖_HS. The constant shifts are exactly the zero directions that L1335 records as not Hilbert–Schmidt. So the sentence is true as worded. It no longer claims that L itself acts on HS fluctuations.

**Payload diff r1 → r2** (`diff payload_src_r1.tex payload_src_r2.tex`, saved as `payload_r1_r2.diff`):

```diff
11c11
< The Hilbert--Schmidt fluctuations of the paragraph on quadratic fluctuations carry only this action, since there the constant shifts are zero directions that are not Hilbert--Schmidt.
---
> Modulo constant shifts, which in the paragraph on quadratic fluctuations are zero directions that are not Hilbert--Schmidt, the Hilbert--Schmidt fluctuations carry only this action.
13c13
< Two regularity properties that every element of the class has remove the shift on the full configuration space.
---
> Two regularity properties that every element of the class has constrain the shift on the full configuration space: the first removes \(\mu\), the second the whole shift.
24a25
> Under the affinity and gauge-covariance properties and the kinetic action, compatibility with finite-rank truncation is therefore equivalent to \(\kappa=0\).
```

**Other changes**
- No other payload change: the heading, the anchor, the closer, the scope sentences and the only `\ref` (`def:rhoD`) are all unchanged.
- **Pack.** The r2 pack uses new filenames, and no r1 file was edited (r1 hashes re-checked: verify210_r1 73779004…, make210_r1 69d83908…).
  - `verify210_r2.py` = r1 + V8 (Finding 4).
  - `make210_r2.py` = r1, plus:
    - three new content pins (F1-equivalence, F2-mu-only, F3-modulo);
    - a `\mu` backslash-survival check with a word-boundary bare-token guard and its own positive control;
    - a stale-wording guard whose control fires on the r1 payload (2 hits).
  - `cert210_r2.py` = r1, plus:
    - three new probes;
    - the negative probe "remove the shift on the full configuration space".
  - The first cert attempt used the probe "is therefore equivalent to". It read 2, because the phrase already occurs once elsewhere in appH. I replaced it with the specific probe "truncation is therefore equivalent to", which reads 1. The first attempt's output is kept as `cert210_r2-attempt1-output.txt`. The certified mechanics were otherwise identical: 0 overfull, 0 undefined, closer 28.


## Result

A positive, PROGRAMME-CONDITIONAL sub-lemma on the scalar remainder κ of item 206 (T = T_c + κ). It closes nothing in Problem A.

Setting (item 206, kept exactly): affinity (A), gauge covariance (G) through a unitary or antiunitary U with U D_0 = D_0 (derived from an automorphism by item 208 and from factorized σ_I by item 209), invariance of ΔS (S), w not split, C = 0, no matter. Item 206 gives L(a+c)_k = R_k^l U a_l U* + μ_k^l Tr a_l + M_k^l c_l and κ(Y)_k = μ_k^l Tr a_l + (M−R)_k^l c_l.

Established here:
1. **Exact parametrization (what κ can be).** For every class element T_c with U D_0 = D_0 and *all* real 4×4 μ, M, the map T_c + κ_{μ,M} has (A), (G) (same U) and (S). So the (A)+(G)+(S) maps are exactly {T_c + κ_{μ,M}}: κ carries exactly the 32 real entries of μ and M − R, and neither the kinetic action nor U_0-covariance restricts them. (This is the full converse of item 206's single example; it does not re-prove that κ ≠ 0 is realised, it bounds what κ can be.)
2. **Translation quotient (no extra hypothesis).** κ takes values in constant shifts, a symmetry of the kinetic action, and T(Y + c') = T(Y) + Mc'. So T descends to configurations modulo constant shifts and there agrees with T_c: on finite-rank parts it is a ↦ R U a U*, the class action on fluctuations. Modulo constant shifts (which are the "zero directions … not Hilbert–Schmidt" of the quadratic-fluctuation paragraph, appH L1323-1335), the Hilbert–Schmidt fluctuations carry only this action; L itself need not map HS fluctuations to HS fluctuations when μ ≠ 0 (review-r1 Finding 3). Finite-N comparison: the U(N)-commutant on Hermitian N×N matrices is {a ↦ r a + s Tr(a) 1}, so the κ-analogue lives only on the decoupled trace part and vanishes on trace-free configurations.
3. **Regularity constrains κ on the full configuration space: norm continuity removes μ, truncation compatibility the whole shift.**
   - (3a) Continuity of L at 0 from the HS norm (or the operator norm) of finite-rank fluctuations to the operator norm ⇒ μ = 0. The test sequence is Q_j/j: HS norm j^{-1/2}, operator norm 1/j, trace 1, image norm ≥ |μ|. Continuity in the trace norm does *not* suffice (teeth).
   - (3b) **Compatibility with finite-rank truncation**, L(Q_j f Q_j) → L(f) strongly (Q_j ↑ 1 finite-rank projections in D_0), ⇒ μ = 0, M = R, κ = 0, T = T_c in the class. This already holds for one such sequence and for the constant shifts alone. Every class element satisfies it; the item-206 example Y_0 ↦ Y_0 + Tr a_2 fails it (adds j c_2 to Y_0). Hence, within (A)+(G)+(S), (Tr) is **equivalent** to κ = 0 (review-r1 Finding 1): the package re-expresses the remainder as an equivalent regularity input in standard sequential-continuity form; it does not weaken the input.
   - (3c) Without regularity: covariance extended to the background's own unitaries U_{α,n} (Weyl-pair paragraph) ⇒ M = R on the shifts of X_0, X_1. μ and the X_2, X_3 columns of M are left free.

Classification: (1), (2) and the finite-N commutant are established. (3a) to (3c) are conditional derivations under stated regularity or covariance hypotheses that are not derived from the matrix model. None of the hypotheses mentions κ, finite-rank preservation or the scalar sector; each is satisfied by every class element and violated by the recorded κ-example. Within (A)+(G)+(S), (Tr) is equivalent to κ = 0, so (3b) is a reformulation of the remainder as a regularity input, not a weaker input.

## Target and status

- **Problem A** (appH `\section{Problem A: matrix-to-modular map}`, L12). Ledger label, verbatim (appH L15-L20): "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL." This package leaves it unchanged.
- **Chapter 17** (ch17-agenda L646-L681, read this task). The critical-path order is D1, C, F, N, B, G. "Problems~A and~E are not placed in this sequence … either may be attacked at any point. A derivation of B or F that still invokes Assumption~\ref{ass:dictionary} is DERIVED only after Problem~A is." At the full-GR / matrix-derived scope the critical-path set is A, B, C, D1, E, F, G-derived and N (CLAUDE.md rule 1, consistent with ch17). I found no discrepancy between ch17 and the ledger.
- **Original target of this item:** frontier edge `A.map.rank4-affinity-scalar-sector-kappa`. It is named by review-206-r2 avenue 2 ("The scalar sector κ, through a translation quotient or a finite-rank-preservation requirement"), review-208-r1 avenue 2 and review-209-r1 avenue 2 ("the only remainder between the hypotheses and the recorded form"). It is a sub-lemma of the symmetry-class chain (items 202-209) under the Problem A Missing step (appH L2050-2056 at PRE).
- **Dependencies:**
  - item 206 (appH L1880-1928: (A), (G), (S), the form of L, T = T_c + κ);
  - items 208/209 (reduction of covariance through σ to (G));
  - item 202 (L1820-1843: class, T(X) = X, constant shifts drop out);
  - Weyl-pair paragraph (L164-175: U_{α,n}, shifts, D_0);
  - quadratic-fluctuation paragraph (L1323-1335: HS fluctuations, constant shifts not HS).
- **Classification:** DERIVED as sub-lemmas within the stated hypotheses. PROGRAMME-CONDITIONAL for Problem A.

## Source reading

Digest plus targeted reads. This is not a full scan.
- **Round 2.** I read review-r1 in full and re-hashed the live appH: `eefe0b303ac09e34461a56d5809c018222341362`, 1,261,155 B, so PRE is unchanged. The r1 reads still apply, because the anchor region was not changed by any integration since r1 (PRE pin identical).
- `python scripts/make_digest.py --check` printed DIGEST CURRENT with `dirty-chapters: yes` (items 208/209 uncommitted). Every passage relied on was read live, and the PRE pin was re-hashed live: `eefe0b303ac09e34461a56d5809c018222341362`, 1,261,155 B.
- **Read in full:**
  - appH L1-20 (Problem A ledger label);
  - L164-176 (Weyl pairs: U_{α,n}, shifts, irreducibility);
  - L1323-1335 (S_2, HS fluctuations, constant shifts as non-HS zero directions);
  - L1820-2058 (items 202, 204, 206, 208, 209, the Missing step, the head of Problem B);
  - ch03 eq:Smatrix (L139-160);
  - ch17-agenda L640-690.
- **Proposals and records:** proposal-209-r1 (full); review-209-r1 and review-208-r1 open avenues; review-206-r2 κ lines; ledger headers ## 204-## 209 and their κ lines (L5791-5936); frontier edge `A.map.rank4-affinity-scalar-sector-kappa` (pointer only); SME scout 20261213-0239 §2(b), 2(c) (leads only, none used).
- `python scripts/label_index.py def:rhoD`: the label is defined (ch06) and used at appH L1878/1927/1985/2048. It is the only `\ref` in the payload.
- No files were unreadable.
- **3(c) full scan not triggered.** This is a pure insertion of one conditional paragraph. No definition, assumption, scope statement or status passage is edited, and the hypotheses of (3a) to (3c) are stated locally inside the new paragraph as conditional premises. Ordinal 134 is not a 3(a) ordinal.

## Research and reasoning

### 0. Setting and eq:Smatrix

The kinetic term of eq:Smatrix (C = 0, no matter, as in items 204-209) is −(1/4g²)Tr([X^μ,X^ν][X_μ,X_ν]). It depends on the matrices only through commutators, so it is invariant under X_k → X_k + c_k·1; item 202 (appH L1832) records exactly this. I did not use the SME lead for this fact; it is the one-line commutator observation. With C ≠ 0, the cubic term changes by c_λ C Tr([X,X]), and Tr of a commutator of finite-rank fluctuations vanishes. This is not used, since the package keeps C = 0.

### 1. Exact parametrization (converse of item 206)

Let T_c be a class element whose U (unitary or antiunitary) maps D_0 onto itself, so T_c has (A) and (G) (item 206, L1894). Take arbitrary real μ, M and put T = T_c + κ, κ(Y)_k = μ_k^l Tr a_l + (M−R)_k^l c_l.
- **Affine:** κ is real-linear in f = a + c.
- **(G) with the same U:**
  - Tr(V a_l V*) = Tr a_l for V ∈ U_0 (V − 1 has finite rank, so V a V* has finite rank and the trace is unitarily invariant).
  - The conjugation V c V* = c leaves the scalars unchanged.
  - W(s·1)W* = s·1 for real s and any unitary or antiunitary W.
  - So L(VfV*) = W L(f) W*.
- **(S):** each κ(Y)_k is a real multiple of 1, so the commutators of T(Y) equal those of T_c(Y), and ΔS(T(Y)) = ΔS(T_c(Y)) = ΔS(Y).

Together with item 206 (every (A)+(G)+(S) map is T_c + κ_{μ,M}), the set of such maps is exactly {T_c + κ_{μ,M}}. Covariance under any unitary group leaves Tr and scalars invariant, so no U_0-covariance condition can touch μ or M; ΔS cannot either (V1).

### 2. Translation quotient

- T(Y + c') = X + L(a + c + c') = T(Y) + Mc'. So T maps translation classes [Y] = Y + R⁴·1 to classes.
- T(Y) − T_c(Y) = κ(Y) ∈ R⁴·1, so [T(Y)] = [T_c(Y)].
- The finite-rank part of T(Y) is R U a U*, the class's action on fluctuations. Item 202 (L1829) records this as the part of the class that acts on the fluctuations, the shifts dropping out.
- The quadratic-fluctuation paragraph builds the one-particle space from Hermitian HS fluctuations and records that "the constant shifts of the X_k … which are zero directions, are not Hilbert–Schmidt". So κ is invisible on that space (V2).

**Finite N (V7).** On Hermitian N×N matrices, the real representation of U(N) by conjugation is R·1 ⊕ (trace-free part). The complexified trace-free part is the adjoint representation of sl(N,C), which is irreducible, so the trace-free part is absolutely irreducible and its real commutant is R. Since Hom(trivial, adjoint) = 0, the commutant is 2-dimensional, spanned by id and Tr(·)1; the numerical nullspace has dimension 2 for N = 2..7. So at finite N the κ-analogue is s Tr(a)·1. It acts only on the trace (U(1)) part, which drops out of every commutator, and vanishes on trace-free (SU(N)) configurations. In infinite dimension the identity has infinite rank and the decomposition "finite-rank + scalar" splits this single parameter into μ (finite-rank traces feeding the scalar sector) and M − R (the action on the scalar sector). The large-N reading of (3b) below is that these two pieces must recombine continuously.

### 3a. Norm continuity ⇒ μ = 0

- **Basis in D_0.** D_0 is dense in the separable H. Gram–Schmidt on a dense sequence in D_0 gives an orthonormal basis (u_i) with every u_i ∈ D_0, since finite linear combinations stay in D_0. Let Q_j be the projection onto span(u_1..u_j); then Q_j → 1 strongly, and Q_j has finite rank with range in D_0.
- **Test fluctuation.** Take f_j = Q_j/j in label l: ‖f_j‖_HS = j^{−1/2}, ‖f_j‖ = 1/j, Tr f_j = 1.
- **Image.** L(f_j)_k = R_k^l U Q_j U*/j + μ_k^l·1.
- **Lower bound.** For b of finite rank on infinite-dimensional H, ker b ≠ 0 and (b + s)x = sx on ker b, so ‖b + s‖ ≥ |s| (V3, with full-rank teeth). Hence ‖L(f_j)_k‖ ≥ |μ_k^l| while f_j → 0 in both the HS and the operator norm. Continuity at 0 therefore forces μ = 0.
- **Teeth.** |Tr a| ≤ ‖a‖_1, so μ Tr is trace-norm continuous, and trace-norm continuity leaves μ free.

### 3b. Compatibility with finite-rank truncation ⇒ κ = 0

**Hypothesis (Tr).** L(Q_j f Q_j) → L(f) strongly (componentwise, on each vector of H) for every fluctuation f. Q_j f Q_j is a fluctuation: finite rank, Hermitian, range in D_0.

**The class satisfies (Tr).** For f bounded, Q_j f Q_j → f strongly (uniformly bounded products of strongly convergent sequences). L_c(f) = R U f U* (on scalars, U c U* = c, so L_c(c) = Rc), and conjugation by a fixed unitary or antiunitary preserves strong convergence.

**Derivation, using only f = c (constant shifts) and one sequence.** The truncation c Q_j has components c_l Q_j with Tr = j c_l, so

  L(cQ_j)_k = R_k^l c_l U Q_j U* + j μ_k^l c_l·1.

- Apply to a fixed x ≠ 0. The first term is bounded and converges to (Rc)_k x, since U Q_j U* → 1 strongly. The second has norm j|(μc)_k|‖x‖.
- Convergence forces (μc)_k = 0 for all c, so μ = 0.
- Then the limit (Rc)_k x must equal L(c)_k x = (Mc)_k x, so M = R.
- Hence κ ≡ 0 and T = T_c, of the recorded form and in the class.

**The item-206 example fails (Tr).** For Y_0 ↦ Y_0 + Tr a_2 (U = 1, R = M = 1, μ = e_0 e_2^T), the truncations of c_2·1 add j c_2 to Y_0, which diverges (V4: exact lower bound err(j) ≥ j|c_2| − 2‖Rc‖ and slope |c_2|).

**Teeth.** With μ = 0 but M ≠ R, the error converges to ‖((R−M)c)_k x‖ ≠ 0 (V4), so both conclusions are needed and the check discriminates.

**What (Tr) is (revised per review-r1 Findings 1 and 4).**
- Within (A)+(G)+(S), (Tr) ⇔ κ = 0: class elements satisfy (Tr), and (Tr) forces κ = 0. The payload now states this equivalence. So (Tr) does not weaken the remainder; it restates it as a regularity property of standard type, which is the form in which a derivation from a regularized matrix model could supply it.
- As a definition, (Tr) mentions no trace, scalar sector or finite-rank preservation, unlike item 206's characterization (L1924). It is a sequential-continuity (normality-type) condition, meaningful for any real-linear L: T commutes with the approximation of a configuration by its finite-rank truncations.
- It is satisfied by all class elements.
- It ties the finite-rank sector to the scalar sector; finite N has no κ beyond the U(1) trace part.
- **Caution (Finding 4).** (Tr) does not follow from a naive large-N limit of finite-N covariant maps. Maps r·a + s_N Tr(a)·1 with s_N·N → λ give μ = 0 on fixed finite-rank fluctuations but M = R + λ on constant shifts, violating (Tr). (Tr) needs s_N = o(1/N) (V8). The two ingredients of κ are, in operator-algebra terms, the trace (unbounded on finite-rank operators) and a "singular" action on 1 that vanishes on finite rank. Strong continuity excludes both.
- I do not claim (Tr) follows from the matrix model.

### 3c. Covariance under U_{α,n} ⇒ M = R on e_0, e_1

- **The U_{α,n}.** U_{α,n} = e^{i(α ln|ζ| + nθ)} commutes with X_2, X_3 and gives U X_0 U* = X_0 + ℓα and U X_1 U* = X_1 − ℓn (Weyl-pair paragraph L166, U^{-1}X_0U = X_0 − ℓα, U^{-1}X_1U = X_1 + ℓn). It maps D_0 onto itself (L1846). So U(X + a + c)U* = X + UaU* + c + s with s = ℓ(α, −n, 0, 0), a configuration. V6 checks the constant shifts symbolically for the dilation and rotation generators.
- **The covariance step.**
  - T_c(X) = X gives X_k = R_k^l U X_l U* + C_k with real C_k, so U* X_k U = R_k^l X_l + C_k.
  - With W = U V U*, V = U_{α,n}: W X_k W* = U V (R_k^l X_l + C_k) V* U* = R_k^l U(X_l + s_l)U* + C_k = X_k + (Rs)_k (V5, basis bookkeeping, 6 trials incl. non-orthogonal R; teeth: dropping C breaks it).
  - T(X + s) = X + Ms. Covariance at Y = X gives Ms = Rs for s ∈ span(e_0, e_1), using (α,n) = (1,0) and (0,1) and linearity of M.
- **At Y = X + a.** The relation holds identically in μ, since Tr(VaV*) = Tr a, so μ is unconstrained; columns 2, 3 of M do not enter.

### Avenues of the obstruction fork (author directives 2026-10-15/11-20)

Without regularity, κ is a genuine 32-parameter freedom of (A)+(G)+(S); that is the bounded statement. It depends on these hypotheses:
- **(i) the configuration space includes the scalar sector R⁴·1.** Relaxation: the translation quotient, explored in (2). κ is invisible there; positive.
- **(ii) no topology on L.** Relaxations: (3a) norm continuity gives μ = 0; (3b) truncation compatibility gives κ = 0. Both are positive and conditional.
- **(iii) covariance only under U_0.** Relaxation (3c): the U_{α,n} give M = R on e_0, e_1.
- **(iv) only the kinetic action.** With the cubic C-term, the translation shifts change the action only by c·Tr(commutator), which vanishes on fluctuations, so C does not help. Matter: S_matter depends on X through the Weyl map (ch03 L166-169), and whether it is translation-invariant is not decided here. This is open and is recorded at the bottom of the list below.
- **(v) bracket condition.** On X + c, solutions of the A_{4,12} brackets have c_2 = c_3 = 0 (item 202, L1827). Carrying solutions to solutions then forces only (M)_{2,0}, (M)_{2,1}, (M)_{3,0}, (M)_{3,1} = R-entries = 0. This is a weak constraint, not put in the payload.

The ranked list is under "Remaining open step".

### Literature

None was cited or relied on. Every step is an elementary operator identity (trace invariance, finite-rank kernels, strong convergence of projections), standard representation theory (Schur, irreducibility of the adjoint representation of sl(N,C)), or the manuscript's own recorded U_{α,n} identities. The SME §2(b), 2(c) leads (Martindale's centre-valued additive term as an analogue; X → X + c·1 invariance) were read as pointers only and are not used; the invariance was derived directly.

## Claim classification

| # | Claim | Class |
|---|---|---|
| 1 | For every class element T_c with U D_0 = D_0 and all real μ, M, T_c + κ_{μ,M} has (A), (G), (S); with item 206 the (A)+(G)+(S) maps are exactly these | established |
| 2 | T(Y+c') = T(Y) + Mc'; T ≡ T_c modulo constant shifts; finite-rank parts by R U a U* | established |
| 3 | The HS fluctuation space carries only the class action (constant shifts not HS, per L1335) | established (from recorded text) |
| 4 | U(N)-commutant on Herm(N) is {r·id + s Tr(·)1} | established (Schur + absolute irreducibility; numerically N = 2..7) |
| 5 | Norm (HS or operator) continuity of L at 0 ⇒ μ = 0; trace-norm continuity insufficient | conditional result (hypothesis: continuity), derivation exact |
| 6 | Truncation compatibility (one sequence, constant shifts only) ⇒ μ = 0, M = R, κ = 0, T = T_c in the class; with row 7, (Tr) ⇔ κ = 0 within (A)+(G)+(S) | conditional result (hypothesis (Tr), equivalent to κ = 0 in the setting), derivation exact |
| 6a | Naive large-N limit s_N N → λ ≠ 0 of finite-N covariant maps gives μ = 0, M = R + λ, violating (Tr) | established (elementary; V8) |
| 7 | Every class element satisfies (Tr); the item-206 example violates it | established |
| 8 | Covariance under U_{α,n} ⇒ M = R on e_0, e_1; μ and columns 2, 3 free under it | conditional result (hypothesis: extended covariance) |
| 9 | (Tr), continuity, U_{α,n}-covariance from the matrix model; (A); fullness; H_D; Missing step | unresolved |

## Proposed changes

**File:** `chapters/appH-microscopic-proofs.tex`. Insert one paragraph immediately before the unique two-line anchor

```
\paragraph{Missing step.}
An error-controlled identification of the algebraic inclusion generated
```

- The anchor is unique at PRE L2050-2051. The bare heading `\paragraph{Missing step.}` occurs 9 times and is never used as the anchor.
- The preceding bytes are the item-209 closer "...derive the dictionary assumption, and close nothing in Problem~A." followed by CRLF CRLF. The generator asserts this, and asserts that the item-209 sentence "They do not treat coefficients for" lies within the preceding 4000 B.
- Nothing is replaced, and every existing sentence stays. Item 206's sentence "it is of the recorded form exactly when κ = 0 … The shift is not excluded by the three conditions" stays true: the new paragraph adds hypotheses and does not contradict it. Items 208/209's "remove … the constant shift κ" scope clauses remain literally true of those paragraphs.
- No status line or token. The closer has the items 202-209 form "...and close nothing in Problem~A." (count 27 → 28).
- **Labels:** only `\ref{def:rhoD}` (verified). There are no new labels, no `\cite`, and no numbers other than 4×4, 32 = 2·16, j^{−1/2}, 1/j and 1, each derived in the text.
- **Notation:** Q_j and u_i are new and local. j is used as the truncation index because n is taken by U_{α,n}. N×N is used for finite matrices (no clash in Problem A).
- The payload is r1 plus the three review-r1 edits (diff above), and the closer count still goes 27 → 28.
- **Stale passages elsewhere:** none. The ledger/frontier records "κ open" are history. The integrator's ledger entry should record the scope below.

The LaTeX block below is byte-identical to `payload_src_r2.tex` (LF; the integrator splices the CRLF form INS):

```latex
\paragraph{The constant shift \(\kappa\) of the affine gauge-covariant transformations of the rank-\(4\) point.}
Keep the background with its signs \(w_k\), not of split signature, the domain \(\mathcal D_0\), the group \(\mathcal U_0\), the configurations \(Y=X+\mathsf a+c\), the difference \(\Delta S\), the affinity and gauge-covariance properties, the unitary or antiunitary \(U\), the matrices \(R\), \(\mu\) and \(M\), the map \(T_{\mathrm c}\) and the shift \(\kappa\) of the paragraph on affine gauge-covariant transformations, to which the two preceding paragraphs reduce covariance through an automorphism of \(\mathcal U_0\) and through the homomorphisms \(\sigma_{\mathcal I}\) with factorized coefficients.
Conversely, for every element \(T_{\mathrm c}\) of the class whose \(U\) maps \(\mathcal D_0\) onto itself and all real \(4\times4\) matrices \(\mu\) and \(M\), the map \(T=T_{\mathrm c}+\kappa\) with
\[
\kappa(Y)_k=\mu_k{}^l\operatorname{Tr}\mathsf a_l+(M-R)_k{}^lc_l
\]
is affine, has the gauge-covariance property with the same \(U\), since \(\operatorname{Tr}(V\mathsf a_lV^*)=\operatorname{Tr}\mathsf a_l\) and real multiples of the identity commute with every unitary and antiunitary, and preserves \(\Delta S\), which depends on the matrices only through their commutators.
So the transformations with these properties are exactly these maps, the shift carries the \(32\) real entries of \(\mu\) and \(M-R\), and neither the kinetic action nor covariance under \(\mathcal U_0\) restricts them.
Each value of \(\kappa\) is a constant shift, under which the kinetic action is invariant, and \(T(Y+c')=T(Y)+Mc'\) for every constant shift \(c'\).
Hence \(T\) maps classes of configurations modulo constant shifts to classes, and on these classes it agrees with \(T_{\mathrm c}\): it acts on the finite-rank parts by \(\mathsf a_k\mapsto R_k{}^lU\mathsf a_lU^*\), the action of the class on the fluctuations.
Modulo constant shifts, which in the paragraph on quadratic fluctuations are zero directions that are not Hilbert--Schmidt, the Hilbert--Schmidt fluctuations carry only this action.
For Hermitian \(N\times N\) matrices, where the identity has finite rank, the real-linear maps that commute with every conjugation by an element of \(U(N)\) are the maps \(\mathsf a\mapsto r\,\mathsf a+s\operatorname{Tr}(\mathsf a)\,1\), since the complexified trace-free part is the irreducible adjoint representation; there the analogue of \(\kappa\) changes only the trace parts, which drop out of the kinetic term, and it vanishes on trace-free configurations.
Two regularity properties that every element of the class has constrain the shift on the full configuration space: the first removes \(\mu\), the second the whole shift.
Let \(u_1,u_2,\dots\) be an orthonormal basis of \(\mathcal H\) in \(\mathcal D_0\), obtained from a dense sequence in \(\mathcal D_0\) by the Gram--Schmidt process, and \(Q_j\) the projection onto the span of \(u_1,\dots,u_j\), so that \(Q_j\to1\) strongly.
The fluctuation \(Q_j/j\) in the label \(l\) has Hilbert--Schmidt norm \(j^{-1/2}\), operator norm \(1/j\) and trace \(1\), and the \(k\)-th component of its image is \(R_k{}^lUQ_jU^*/j+\mu_k{}^l\), whose operator norm is at least \(\lvert\mu_k{}^l\rvert\), as an operator \(b\) of finite rank has \(b+s=s\) on the kernel of \(b\).
So \(\mu=0\) when \(L\) is continuous at \(0\) from the Hilbert--Schmidt norm, or the operator norm, of the finite-rank fluctuations to the operator norm; continuity in the trace norm does not suffice, since \(\lvert\operatorname{Tr}\mathsf a\rvert\) is at most the trace norm of \(\mathsf a\).
Call \(T\) compatible with finite-rank truncation when \(L(Q_j\mathsf fQ_j)\to L(\mathsf f)\) strongly for every fluctuation \(\mathsf f\).
Every element of the class is compatible, since \(Q_j\mathsf fQ_j\to\mathsf f\) strongly and conjugation by \(U\) preserves strong convergence, and the map \(Y_0\mapsto Y_0+\operatorname{Tr}\mathsf a_2\) of the paragraph on affine gauge-covariant transformations is not, since its truncations of a constant shift \(c_2\) add \(jc_2\) to \(Y_0\).
For the fluctuation with components \(c_lQ_j\),
\[
L(cQ_j)_k=R_k{}^lc_l\,UQ_jU^*+j\,\mu_k{}^lc_l ,
\]
and \(UQ_jU^*\to1\) strongly, so convergence forces \(\mu c=0\), and then the limit \(Rc\) equals \(L(c)=Mc\), for every \(c\).
Hence compatibility with finite-rank truncation, already for one such sequence and for the constant shifts alone, gives \(\mu=0\), \(M=R\), \(\kappa=0\) and \(T=T_{\mathrm c}\), which is of the recorded form and lies in the class.
Under the affinity and gauge-covariance properties and the kinetic action, compatibility with finite-rank truncation is therefore equivalent to \(\kappa=0\).
Without regularity, part of \(M\) follows from covariance under the unitaries \(U_{\alpha,n}\) of the paragraph on Weyl pairs, which map the configurations to themselves, as \(U_{\alpha,n}XU_{\alpha,n}^*=X+s\) with \(s=\ell(\alpha,-n,0,0)\).
If \(T(VYV^*)=W\,T(Y)\,W^*\) with \(W=UVU^*\) also for \(V=U_{\alpha,n}\), then \(U^*X_kU=R_k{}^lX_l+C_k\), which is \(T_{\mathrm c}(X)=X\), gives \(WXW^*=X+Rs\), while \(T(X+s)=X+Ms\).
So \(M=R\) on the shifts of \(X_0\) and \(X_1\), and this relation leaves \(\mu\) and the action on the shifts of \(X_2\) and \(X_3\) free.
These are an exact parametrization of the shifts left by the affinity property, gauge covariance and the kinetic action, an exact statement that \(T\) agrees with \(T_{\mathrm c}\) modulo constant shifts, exact derivations of \(\mu=0\) from norm continuity, of \(\kappa=0\) from compatibility with finite-rank truncation and of \(M=R\) on the shifts of \(X_0\) and \(X_1\) from covariance under the \(U_{\alpha,n}\), and exact symbolic and finite-matrix computations.
They do not derive the continuity, the compatibility with finite-rank truncation or the covariance under the \(U_{\alpha,n}\) from the matrix model, remove the affinity property, treat the coefficients and homomorphisms left open by the two preceding paragraphs, the maps \(\mathcal Y(1\otimes\mathsf V)\mathcal Y^*\) beyond the statements above or an interacting action, prove that the stated symmetry class is the full symmetry group of the action, derive the selection of \(\mathsf j_{\mathrm P}\), identify the generator of the flow with \(H_D\) of Definition~\ref{def:rhoD}, derive the dictionary assumption, and close nothing in Problem~A.
```

## Verification scripts

All scripts are in `proposals/210-a-rank4-affinity-kappa/`; run from the repository root with `python -B`. The r1 files are unchanged on disk (r1 pack kept for audit).

| Script (sha1) | Checks |
|---|---|
| `build_src_r2.py` (2e9d5186…) | Builds `payload_src_r2.tex` from the pinned r1 source (a116a992…) by the three review edits only; difflib opcodes must be exactly replace line 11, replace line 13, insert line 25; `\mu`/`\kappa` backslash counts +1 each, with a control that fires on a stripped `\kappa` |
| `verify210_r2.py` (3c9f0c52…) | V1-V7 as in r1, plus V8 (Finding 4). V8: with s_N = λ/N, the scalar part on a fixed rank-3 fluctuation → 0 (μ = 0), while the effective M on the constant shift equals r + λ, so (Tr) fails (teeth: \|M − r\| > 0.2). With s_N = λ/N², M → r. Count is 153, or 148 at N = 2 |
| `make210_r2.py` (9a2e97fa…) | r1 generator plus three new content pins (20 in all), a `\mu` survival guard (word-boundary bare token, with control) and a stale-r1-wording guard (its control fires on the r1 payload, 2 hits); writes `appH-spliced-r2.tex` and `splice-r2.txt` |
| `test_pins_r2.py` (4d809aee…) | PRE/SRC/INS/POST pins; CRLF-only INS; insert-only by slicing; closer 27 → 28; position after item 209; controls |
| `cert210_r2.py` (8774b611…) | Out-of-repo compile of POST: 553 pp; Overfull > 2pt = 0 (max 0.000pt); undefined = 0; 14 unique probes = 1 (3 new); closer 28; 7 negative probes = 0, each with a control; git diff --check with control; scratch removed |
| `baseline210_r1.py` (unchanged) | PRE compile baseline: 551 pp, 0 overfull, closer 27. PRE is unchanged, so this is reused |

### Reproduction pack (exact commands and expected invariant output)

```
python -B proposals/210-a-rank4-affinity-kappa/build_src_r2.py             -> SRC r2 sha1 91bc84acbe5917b31d8a4253144ca731cfd761cd  6422 B  lines 30
python -B proposals/210-a-rank4-affinity-kappa/verify210_r2.py             -> VERIFY210-R2 PASS 153 PASS, 0 FAIL   (D=60 N=3 seed=210)
python -B proposals/210-a-rank4-affinity-kappa/verify210_r2.py 70 7 11     -> VERIFY210-R2 PASS 153 PASS, 0 FAIL
python -B proposals/210-a-rank4-affinity-kappa/verify210_r2.py 15 2 3      -> VERIFY210-R2 PASS 148 PASS, 0 FAIL
python -B proposals/210-a-rank4-affinity-kappa/verify210_r2.py 200 8 77    -> VERIFY210-R2 PASS 153 PASS, 0 FAIL
python -B proposals/210-a-rank4-affinity-kappa/verify210_r2.py 25 5 99     -> VERIFY210-R2 PASS 153 PASS, 0 FAIL
python -B proposals/210-a-rank4-affinity-kappa/verify210_r2.py 33 6 5      -> VERIFY210-R2 PASS 153 PASS, 0 FAIL
python -B proposals/210-a-rank4-affinity-kappa/verify210_r2.py 40 4 7      -> VERIFY210-R2 PASS 153 PASS, 0 FAIL
python -B proposals/210-a-rank4-affinity-kappa/make210_r2.py               -> exit 0; SELFTEST PASS (23 positive controls fired ...); payload guards: CLEAN; POST b866cbb4...
python -B proposals/210-a-rank4-affinity-kappa/test_pins_r2.py             -> ALL PINS VERIFIED
python -B proposals/210-a-rank4-affinity-kappa/cert210_r2.py               -> CERT210-R2 PASS (553 pages, Overfull total 0, max 0.000pt, 0 undefined, closer 28)
```

Outputs: `build_src_r2-output.txt`, `verify210_r2-output.txt`, `verify210_r2-offdefault-output.txt`, `make210_r2-output.txt`, `test_pins_r2-output.txt`, `cert210_r2-output.txt` (plus `cert210_r2-attempt1-output.txt`, where the over-generic probe read 2 and every other mechanic passed).

**Key invariants:**
- V1-V7 unchanged from r1.
- V8: M_lim = r + λ to 1e-9 for s_N = λ/N; \|M_lim − r\| < 1e-3 for s_N = λ/N².

**Mechanics (pasted):**
- `payload guards: CLEAN`.
- CTRL-FIRED: bom, bare-lf, bare-cr, control-byte, double-blank, trailing-ws, label:no-such-label-kit, display-balance, inline-balance, brace-balance, long-inline, non-ascii, start, closer, closer-count, closure-claim, process-language, new-label, escape-tail, inline-split, double-backslash-cmd, orphan-name.
- Generator CTRLs fired: escape-survival, bare-mu, stale-wording, closer-presence, scope, overclaim, status-token, label, anchor-uniqueness, wrong-anchor, blank-line-join, idempotence.
- PRE `eefe0b303ac09e34461a56d5809c018222341362`, 1,261,155 B. Unchanged, and re-hashed live this round.
- SRC `91bc84acbe5917b31d8a4253144ca731cfd761cd`, 6,422 B (LF, ASCII, 30 lines).
- INS `02908015915a9b26275f637bd4d61caf17c379a9`, 6,454 B, 31 CRLF, trailing blank CRLF.
- POST `b866cbb4acd54416dc0033e81e6f5e2d98f4e978`, 1,267,609 B (= PRE + INS). The anchor moves from PRE L2050 to POST L2081; the payload occupies POST L2050-2080.
- CERT: 553 pages (PRE 551); Overfull hbox total 0, > 2.0pt 0, max 0.000pt; undefined 0; multiply defined 0; git diff --check rc 0, control FIRED; scratch removed.
- Right-margin discipline holds: 0 overfull boxes. The two edited sentences and the new sentence contain only the short inline math `\(\mu\)` and `\(\kappa=0\)`.
- Status-token scan: the kit's closure-claim and extra `CRITICAL PATH|PROGRAMME CONDITIONAL` guards are clean, and `Status:` is absent.

## Decisions Taken

1. **Hypothesis for the removal: compatibility with finite-rank truncation (Tr).**
   - Chosen over a "finite-rank-preservation requirement" stated directly. That requirement (L maps finite-rank to finite-rank and acts on shifts by R) is exactly item 206's characterization of κ = 0 (L1924), so it would exclude κ by definition, which the target forbids.
   - (Tr) is a regularity property of the standard sequential-continuity type. It holds for every class element and fails for the recorded κ-example. It yields both μ = 0 and M = R from one sequence and constant shifts alone.
   - Within (A)+(G)+(S), (Tr) is **equivalent** to κ = 0 (review-r1 Finding 1; the payload now says so). The decision is therefore one of presentation. It replaces "κ = 0" with an equivalent property stated as a continuity condition, the form in which a regularized matrix model could supply it. It is not a weakening of the input.
   - **Finding 4 (adopted).** r1's phrase "the natural compatibility with the finite-N truncations" is dropped. A naive large-N limit of the finite-N covariant maps r·a + s_N Tr(a)·1 does not give (Tr). With s_N·N → λ ≠ 0 it gives μ = 0 but M = R + λ (V8). Any derivation of (Tr) from finite N must control s_N = o(1/N).
2. **Translation quotient included as the hypothesis-free statement.** It answers the "translation quotient" route exactly: κ is pure translation at each configuration, and the class action is what survives on the quotient and on the HS fluctuation space. I do not call κ "pure gauge": translations are a global symmetry of the kinetic term, not elements of U_0. The overclaim guard forbids "is pure gauge".
3. **Norm continuity (3a) recorded separately.** It is weaker than (Tr) and kills only μ, which shows the M − R part needs a topology in which Q_j → 1, i.e. strong rather than norm convergence. Trace-norm teeth are recorded.
4. **U_{α,n} covariance (3c) included.** It is a regularity-free partial result using only the background's own recorded unitaries. It shows which part of κ is already fixed by symmetry, and which part (μ and the X_2, X_3 columns) only regularity can fix.
5. **The bracket-condition constraint (v) is not included in the payload.** It is weak (four entries) and needs a claim about bracket solutions with Tr a ≠ 0 that I did not establish.
6. **Notation.** j for the truncation index (n is taken by U_{α,n}); u_i for the basis; N×N for finite matrices.

## Milestone assessment

Routine. This is a derived removal of the item-206 remainder under a stated regularity hypothesis, plus an exact characterization. It does not derive a critical-path step and does not close a missing link without new inputs: (Tr) is a new, unsupplied-by-the-matrix-model hypothesis. No MILESTONE.md trigger applies.

## Status-label recommendation

The critical-path set, re-derived from ch17 L646-681 and the ledger, is A, B, C, D1, E, F, G-derived, N. Affected labels: none. Problem A stays "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL."

## Author decision needed

None.

## Remaining open step

To close the original Problem A target, the Missing step (appH L2050 PRE) is still needed: an error-controlled identification of the algebraic inclusion generated by K_0 with H_D for the general matrix model. This package touches only the symmetry-class sub-chain (items 202-210).

Within that chain, ranked derivation-first:
0. **Translation quotient as the working configuration space** (review-r1 avenue 1, hypothesis-free). Check whether every downstream consumer of the symmetry class (j_P selection, flow vs H_D, the one-particle space) is insensitive to κ. If so, κ is harmless without needing (Tr). This is positive-aimed and needs no new input.
1. **Affinity (A) from scaling or smoothness.** Every result of items 204-210 depends on it, and κ is now reduced to a regularity input, so (A) is the remaining hypothesis with most leverage. It is positive-aimed. A natural companion is whether (A) and (Tr) together follow from a single continuity/scaling property of T on truncations.
2. **(Tr) or norm continuity from the matrix model.** For example, from a finite-N regularization in which the rank-4 point is the strong limit of finite truncations and T is a limit of U(N)-type symmetries. The finite-N commutant (V7) is the input such a derivation consumes: at finite N the κ-analogue is one parameter s_N on the U(1) part.
   - **Caution (review-r1 Finding 4, V8).** A naive large-N limit is not enough. s_N·N → λ ≠ 0 gives μ = 0 but M = R + λ, so (Tr) fails. Such a derivation must show s_N = o(1/N), for example from a U(1)-decoupling or trace-normalization property of the regularized symmetry.
   - Norm continuity, which gives μ = 0 only, is the more reachable half. It already follows from s_N → 0 at fixed rank.
3. **Non-factorized B_kl for m ≥ 2** (review-209 avenue 3).
4. **One-to-one homomorphisms not of σ_I form; antilinear I** (review-209 avenues 4-5).
5. **Matter-term translation behaviour** (avenue (iv)): whether S_matter breaks X → X + c·1. This would constrain κ only if the matter sector is included in ΔS.
6. **Bottom:** non-affine T without a tying hypothesis (expected to reproduce the item-204 no-go).

**Routing note.** The pre-registered switch in the frontier (`post133_note`) applies only "if this package ends bounded or conditional without a derived removal of kappa under a stated hypothesis". This package gives a derived removal under the stated hypothesis (Tr), so the planner should decide between avenue 1 here and the chain-3 head.

## Special instructions for the gatekeeper

- **Round 2.** Only the three review-r1 edits changed the payload (diff in "Changes from r1"). Re-check the equivalence sentence (Finding 1), the μ-only wording (Finding 2) and the modulo-shifts wording (Finding 3). Run V8 for Finding 4.
- **Ordinal.** This would be integration ordinal 134, which is scan-exempt: there is no definition, assumption, scope statement or status passage edit. All line numbers are PRE lines.
- **Do not assert:**
  - that κ = 0 follows from (A)+(G)+(S); it does not, and (1) proves the opposite;
  - that (Tr), continuity or U_{α,n}-covariance is derived from the matrix model;
  - that κ is a U_0 gauge transformation.
- **Re-derive:**
  - (i) the converse (1), especially covariance for antiunitary U (real scalars commute);
  - (ii) ‖b + s‖ ≥ |s| for finite-rank b on infinite-dimensional H, and that Q_j/j → 0 in both the HS and the operator norm;
  - (iii) the (Tr) argument: divergence of j μc and the limit identification M = R; and that class elements satisfy (Tr) for antiunitary U;
  - (iv) U* X_k U = R_k^l X_l + C_k from T_c(X) = X, and W X W* = X + Rs;
  - (v) the U_{α,n} shift signs against appH L166;
  - (vi) the finite-N commutant (Schur / absolute irreducibility of the adjoint of sl(N,C)).
- **(Tr) framing** (Decision 1, revised). (Tr) is equivalent to κ = 0 within (A)+(G)+(S), and the payload says so. It is not presented as weaker than κ = 0, nor as a consequence of a naive large-N limit.
- **Off-default.** Run off-default values of `verify210_r2.py` beyond the six recorded, for example `120 3 1` or `50 3 12345`.
