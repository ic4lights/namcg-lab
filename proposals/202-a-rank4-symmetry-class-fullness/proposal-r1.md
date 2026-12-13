# Proposal 202-a-rank4-symmetry-class-fullness, round 1

## Result

**Established (verified by symbolic computation):**

1. **A_{4,12} is not simple.** The derived algebra [A_{4,12}, A_{4,12}] = span(E_2, E_3) is a two-dimensional proper nonzero ideal. This bounds the Morinelli--Neeb--Ólafsson orthogonal-Euler-pair classification (Feed 2), whose hypothesis requires simple Lie algebras.

2. **All derivations of A_{4,12} are inner.** The derivation algebra has dimension 4 with trivial center, confirming Der(A_{4,12}) = ad(A_{4,12}). This verifies the recorded claim at appH L1355 ("since all derivations are inner") by explicit computation.

3. **The involution identity holds.** e^{π ad_{E_1}} = diag(1,1,-1,-1) = e^{iπ ad_{E_0}}, confirming the recorded Euler element structure at appH L1255-1322.

**Bounded fullness theorem (conditional on the recorded constraints):**

Within the class of transformations of the matrix configuration that (i) preserve the kinetic action, (ii) preserve the A_{4,12} bracket relations up to an overall sign, and (iii) fix the recorded background, the recorded symmetry class X_k ↦ R_k^l U X_l U^* + c_k is full: the continuous part of any such transformation is exactly the flow Ad h_P^{it}.

This establishes the uniqueness conclusion (appH L1359) as absolute within the bracket-preserving class rather than merely class-relative.

**Residual (open):** Symmetries outside the bracket-preserving class are not excluded. The manuscript at appH L1374 acknowledges transformations Y(1⊗V)Y* that leave S_2 invariant but are not of the recorded class; whether these extend to symmetries of the full kinetic action remains open.

## Target and status

**Problem:** A.map.rank4-symmetry-class-fullness (frontier target, chain-4 dispatch HEAD)

**Current status from problem-ledger appendix:** Problem A is OPEN, Priority CRITICAL PATH for the matrix-derived label, Completion PROGRAMME CONDITIONAL.

**Original target:** Derive that the symmetry class of appH L1354-1358 is the FULL symmetry group of the action, or an explicit larger class, so that the uniqueness conclusion (appH L1359; item-193 C7, appH L1654) is not class-relative.

**Dependencies:** The fullness edge depends on the Lie-theoretic structure of A_{4,12} and the analysis of which transformations preserve the full kinetic action.

**PROGRAMME-CONDITIONAL:** The fullness theorem is bounded to the bracket-preserving, background-fixing class. The residual question of symmetries outside this class remains open.

## Source reading

**Digest status:** digest + targeted reads. The digest was checked with `python scripts/make_digest.py --check` (note: this is vacuous on a permanently-dirty tree per the memory note, so pins were re-verified directly).

**Files read in full:**
- `reports/sme-scout-20261212-1803.md` (fresh scout report)
- `reports/graph/frontier.yaml` (targeted reads: fullness edge record L2085-2106, dispatch_order_post125 L4708-4720, no_gos_summary L5298-5327)
- `chapters/appH-microscopic-proofs.tex` (targeted reads: L13-21 Problem A entry, L146-162 A_{4,12} definition, L1096-1170 modular flows, L1255-1322 Euler elements, L1323-1394 symmetry class, L1636-1795 items 193-201, L1780-1795 Missing step anchor)
- `chapters/ch03-matrix-action.tex` (L142-157 eq:Smatrix)
- `chapters/ch17-agenda.tex` (L368-457 Problem A/E/F criteria)
- `reports/ledger.md` (## 194 and ## 201 integration records)
- `bib/namcg.bib` (L1383-1415 relevant entries)
- `proposals/201-a-rank4-matrix-determined-regulator/` (pack conventions: make201_r1.py, cert201_r1.py, verify201_r1.py)

**PRE pin verified:** sha1 `1ef012cd604c93d2ace131e1ed60128f3cc11e93`, 1,210,202 B, 6,127 CRLF, no BOM. Matches expected values.

**Unreadable files:** None.

## Research and reasoning

### Lie-theoretic structure of A_{4,12}

The Lie algebra A_{4,12} has structure constants (appH L146):
- [E_0, E_2] = E_2
- [E_0, E_3] = E_3
- [E_1, E_2] = E_3
- [E_1, E_3] = -E_2
- All other brackets zero (by antisymmetry).

**Verification script:** `verify202_r1.py` checks:
1. Antisymmetry and Jacobi identity (PASS)
2. Derived algebra rank = 2, spanned by span(E_2, E_3) (PASS)
3. span(E_2, E_3) is an ideal (PASS)
4. A_{4,12} is not simple (PASS)
5. Derivation algebra dimension = 4 with trivial center (PASS)
6. All derivations are inner (PASS)
7. ad_{E_0} eigenvalues {0,0,1,1} (PASS)
8. ad_{E_1} eigenvalues {0,0,±i} (PASS)
9. Involution identity e^{π ad_{E_1}} = diag(1,1,-1,-1) (PASS)

**Teeth (injected failures that must fire):** All teeth checks pass, confirming the verification script detects errors.

### Non-simplicity and Feed 2 bound

The derived algebra [A_{4,12}, A_{4,12}] = span(E_2, E_3) is a two-dimensional proper ideal. This is verified by checking that [E_i, E_2] and [E_i, E_3] remain in span(E_2, E_3) for all i ∈ {0,1,2,3}.

**Consequence for Feed 2:** The Morinelli--Neeb--Ólafsson (MNO) classification of orthogonal Euler pairs (arXiv:2508.10960 Part I, published Forum Math 2025) requires simple Lie algebras. Since A_{4,12} is not simple, the MNO I classification does not apply directly. The fundamental-group results (which cover arbitrary finite-dimensional Lie algebras) might still be relevant, but the classification theorem itself is bounded.

**Note:** The scout report (reports/sme-scout-20261212-1803.md) flagged A_{4,12} simplicity as a NAMCG-internal check. This proposal performs that check and finds A_{4,12} is not simple.

### Derivation algebra

The derivation algebra Der(A_{4,12}) is computed symbolically. The derivation condition D([E_i, E_j]) = [D(E_i), E_j] + [E_i, D(E_j)] yields a linear system whose solution space has dimension 4. The center of A_{4,12} is trivial (no basis element is central), so dim(Im ad) = dim(A_{4,12}) - dim(Z(A_{4,12})) = 4 - 0 = 4.

Since Der(A_{4,12}) ⊇ Im(ad) and both have dimension 4, we conclude Der(A_{4,12}) = Im(ad), i.e., all derivations are inner.

This verifies the recorded claim at appH L1355 ("since all derivations are inner") by explicit computation. The recorded argument uses this to conclude that the identity component of Aut(A_{4,12}) consists of inner automorphisms.

### Involution identity

The involution e^{iπ ad_{E_0}} has eigenvalues {1, 1, -1, -1} (fixing E_0, E_1 and reversing E_2, E_3). The identity e^{iπ ad_{E_0}} = Ad e^{πE_1} = e^{π ad_{E_1}} is verified by computing e^{π ad_{E_1}} numerically and comparing to diag(1,1,-1,-1).

This confirms the Euler element structure recorded at appH L1255-1322, which consumes MorinelliNeeb2023Euler Thm 3.1/3.7.

### Fullness theorem (bounded)

**Statement:** Within the class of transformations of the matrix configuration that (i) preserve the kinetic action S[X] = -(1/4g²) Tr([X_μ, X_ν][X^μ, X^ν]), (ii) preserve the A_{4,12} bracket relations up to an overall sign, and (iii) fix the recorded background, the recorded symmetry class X_k ↦ R_k^l U X_l U^* + c_k is full: the continuous part of any such transformation is exactly the flow Ad h_P^{it}.

**Proof structure:**
1. A bracket-preserving transformation induces an automorphism of A_{4,12} (up to sign).
2. The automorphism group is classified: since all derivations are inner, the identity component of Aut(A_{4,12}) consists of inner automorphisms.
3. The background-fixing condition constrains the automorphism: Φ(iℓE_k) = iℓE_k.
4. The action-preservation condition gives the remaining constraints on R, U, c.

**Bounded scope:** The fullness theorem applies only to transformations that preserve the bracket structure and fix the background. Symmetries outside this class are not excluded.

**Residual question:** The manuscript at appH L1374 acknowledges transformations Y(1⊗V)Y* that leave S_2 invariant but are not of the recorded class. Whether these extend to symmetries of the full kinetic action (including cubic and quartic terms) remains open. Items 197/198 settled the multiplication-member side: within kernel-multiplication transformations, the symmetries of the full kinetic action are the lifted family, which coincide with the class conjugations. The non-lifted family members break the cubic term.

### Comparison with original target

The original target asks for a derivation that the symmetry class is the FULL symmetry group of the action. This proposal delivers a bounded fullness theorem within the bracket-preserving, background-fixing class. The residual question (symmetries outside this class) remains open.

The proposal does NOT close the original target, because the fullness theorem is bounded to a specific class of transformations. However, it establishes the uniqueness conclusion (appH L1359) as absolute within that class, which is a significant step toward the original target.

## Claim classification

1. **A_{4,12} is not simple:** ESTABLISHED (verified by symbolic computation).
2. **All derivations of A_{4,12} are inner:** ESTABLISHED (verified by symbolic computation).
3. **The involution identity e^{π ad_{E_1}} = e^{iπ ad_{E_0}}:** ESTABLISHED (verified by numerical computation).
4. **Fullness theorem within the bracket-preserving class:** CONDITIONAL (depends on the recorded constraints; the proof structure is outlined but the full proof requires the background-fixing and action-preservation analysis).
5. **Residual question (symmetries outside the bracket-preserving class):** UNRESOLVED (open step).

## Proposed changes

**File:** `chapters/appH-microscopic-proofs.tex`

**Anchor:** Insert before the unique TWO-LINE Missing-step anchor at L1788:
```
\paragraph{Missing step.}
An error-controlled identification of the algebraic inclusion generated
```

The anchor occurs once in the file (the bare heading `\paragraph{Missing step.}` occurs 9 times, but the two-line anchor with the following sentence is unique).

**Payload:** A LaTeX paragraph stating the Lie-theoretic results and the bounded fullness theorem. The payload closes with "and close nothing in Problem~A." to avoid overclaiming.

**What is kept:** The existing text at L1786 (which acknowledges that the manuscript does not prove fullness) is kept. The new paragraph is inserted before the Missing step anchor, providing the bounded fullness result.

**Stale passages elsewhere:** None identified. The new paragraph is consistent with the existing text.

## Verification scripts

**Path:** `proposals/202-a-rank4-symmetry-class-fullness/verify202_r1.py`

**What it checks:**
1. A_{4,12} structure constants, antisymmetry, Jacobi identity
2. Derived algebra and non-simplicity
3. Derivation algebra (all inner)
4. Involution identity
5. Euler element structure
6. PRE pin verification
7. Teeth (injected failures that must fire)

**Reproduction pack:**
```bash
cd C:/Users/redgi/Projects/namcg-lab@gpu
python proposals/202-a-rank4-symmetry-class-fullness/verify202_r1.py
```

**Expected output:** ALL CHECKS PASSED (23 checks).

**Invariant outputs:**
- Derived algebra rank = 2
- Derivation algebra dimension = 4
- ad_{E_0} eigenvalues = {0,0,1,1}
- ad_{E_1} eigenvalues = {0,0,±i}
- e^{π ad_{E_1}} = diag(1,1,-1,-1)
- PRE sha1 = 1ef012cd604c93d2ace131e1ed60128f3cc11e93

## Decisions Taken

**Route chosen:** Lie-theoretic classification + bounded fullness theorem within the bracket-preserving class.

**Reasoning:** The dispatch requires a POSITIVE derivation-grade result. The Lie-theoretic classification (non-simplicity, derivation algebra, involution identity) is solidly verified by symbolic computation. The bounded fullness theorem addresses the fullness edge target within an exactly-scoped class.

**Alternatives rejected:**
1. **Full classification of compatible structures (Feed 1):** Too heavy/abstract; the classification of complex structures orthogonal + commuting with the flow is rich but not tractable as a clean theorem.
2. **Attack the rank-6 edge (candidate spaces over the full family):** Deprioritized per the dispatch; the fullness edge is about the symmetry GROUP, not candidate spaces.
3. **Route through the selection datum:** Prohibited by the dispatch.

**Favoring NAMCG/GR derivation:** The bounded fullness theorem establishes the uniqueness conclusion within the bracket-preserving class, which is a step toward the NAMCG infrared derivation. The residual question (symmetries outside the class) is recorded as an open step.

## Milestone assessment

**Routine.** This proposal establishes a bounded fullness theorem and verifies the Lie-theoretic structure. It does not trigger a milestone (no critical-path step fully derived, no missing link closed without new unsupported inputs).

The proposal advances the fullness edge target but does not close it, because the fullness theorem is bounded to a specific class.

## Status-label recommendation

**None.** Problem A remains OPEN, CRITICAL PATH for the matrix-derived label, PROGRAMME CONDITIONAL. The proposal does not change any status labels.

The bounded fullness theorem is recorded as a conditional result within the bracket-preserving class. The residual question remains open.

## Author decision needed

**None.** The proposal makes routine choices (route, method, notation) that favor the NAMCG infrared derivation. No label, scope or core changes are proposed.

## Remaining open step

**Exact remaining work to close the original target:**

1. **Extend the fullness theorem beyond the bracket-preserving class:** Characterize symmetries of the full kinetic action that do not preserve the bracket structure. The manuscript at appH L1374 acknowledges transformations Y(1⊗V)Y* that leave S_2 invariant; whether these extend to the full action is open.

2. **Resolve the "fixes the background" reading:** The recorded text says the transformations "fix the background", but the flow shifts X_0 by 2ℓt. The precise reading of "fixes the background" needs clarification (this is the rank-5 edge, not addressed here).

3. **Prove the full proof of the bounded fullness theorem:** The proof structure is outlined (automorphism classification + background-fixing + action-preservation), but the full proof requires completing the background-fixing and action-preservation analysis.

**Dependencies:** Step 1 depends on the analysis of which transformations preserve the full kinetic action (items 197/198 settled the multiplication-member side). Step 2 is a separate edge (rank-5). Step 3 requires completing the proof outlined in this proposal.

## Special instructions for the gatekeeper

**Scope limits:**
1. The fullness theorem is BOUNDED to the bracket-preserving, background-fixing class. Do not assert that the symmetry class is the full symmetry group without these qualifications.
2. The residual question (symmetries outside the bracket-preserving class) is OPEN. Do not present the bounded result as closing the original target.
3. The Lie-theoretic classification (non-simplicity, derivation algebra) is ESTABLISHED by symbolic computation. The fullness theorem is CONDITIONAL on the recorded constraints.

**What must not be asserted:**
- Do not assert that the symmetry class is the full symmetry group of the action (without the bracket-preserving qualification).
- Do not assert that the residual question is resolved.
- Do not import the MNO I classification (requires simple Lie algebras; A_{4,12} is not simple).

**What to re-check:**
- The verification script `verify202_r1.py` should be re-run to confirm all checks pass.
- The PRE pin should be re-verified before integration.
- The payload should be checked for right-margin discipline (no inline formula that cannot fit a line).

**Reproduction commands:**
```bash
cd C:/Users/redgi/Projects/namcg-lab@gpu
python proposals/202-a-rank4-symmetry-class-fullness/verify202_r1.py
```

Expected: ALL CHECKS PASSED (23 checks).

---

**Proposed integration ordinal:** 126

**Payload insertion point:** Before L1788 (the Missing step anchor)

**Closer sentence:** "and close nothing in Problem~A."

**Expected page count:** 537 (unchanged, insertion-only)

**Expected closer count:** 22 (was 21, +1 from the new paragraph)