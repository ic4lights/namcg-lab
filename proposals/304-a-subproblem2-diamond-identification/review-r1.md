VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: none | PROGRESS: first | OPEN: 0/3

## Verdict
The mathematics holds. Three things must change before integration:
- **M1:** the sentence on the quartic-term symmetry must pair the Euclidean rotation and the η-boost correctly.
- **M2:** the reconstruction of the free field and the time-zero/wedge equality must be named as inputs. The SME read no source text, so no citation is used.
- **M3 (new from the scan):** the diamond no-go must be tied back to the diamond branch of the free/Poisson lemma, which it rules out within this class.

The RESEARCHER-DECISION is resolved below in favour of the input wording, so no flag stays open.

## Source reading
**Full scan, rule 3(a), done by hash carry-forward plus a fresh read of the delta.**

**Manifest.** I re-hashed all 30 current `chapters/**/*.tex` files. All 30 match `scratch/gk304/manifest-sha1.txt` exactly, with no missing or extra files.

**Carry-forward (29 files, not freshly read).** 29 files are byte-identical to `scratch/gk302/manifest-sha1.txt`. The one difference is appH: `e23308cf…`/1723546 there, against `498748e8…`/1728213 now. I am carrying those 29 forward under the established protocol. Their scan is attested in `proposals/302-a-route-a-dictionary-scoping/review-r1.md`, Source reading. That attestation is itself a carry-forward of the fresh read in `scratch/gk298/scan-attestation-1..5-of-5.md`.

**appH delta.** The backup `scratch/integ303-backup/chapters/appH-microscopic-proofs.tex` hashes to `e23308cfbee821b4166329eeada55eaffda6d512`/1723546, the last scanned state. Python difflib on the two line lists gives exactly one opcode: an insertion at current L3060–3087 of +4667 B. That equals 1728213 − 1723546, with no deletions or replacements. The inserted text is item 216 (overall sign of the tree-level transfer of the quartic term), which I read in full. It uses η only through "transverse direction … η_II=+1" and does not label any matrix as timelike. It claims nothing about K_0 or modular flow and does not conflict with the payload.

**Targeted reads this pass:**
- appH: L12–80 (A ledger label, free/Poisson lemma, general sector), L1418–1451 (K_0 at constant Θ, lifting rule), L3086–3117 (end of 216, Missing step), L3855–3862 (Jordan-cut slice), L6140–6176 (Rényi-trace inner rotation and its scope), L6511–6527 (conjugate of the half-space state).
- ch03: L100–108 (def:matrix-coords, μ=0..3), L139–155 (eq:Smatrix), L172–196 (def:matrix-coords-ext, η=diag(−1,1,…,1) for I=0..D−1).
- ch06 L166–175; ch17 L395–410.

The pass-1 inputs were read in full: `review-math-pass-r1.md`, `review-math-r1.md` and `sme-consult-r1.md`. No file was unreadable.

## Claim under review
The claim is unchanged from pass 1. At the constant block, Gaussian order, for one scalar outside the connection sector:
- the Euclidean continuation of the vacuum modular flow of A^J_{R_a} is Ad e^{iβQ_a};
- −iK_0 = Q_a − a²/(2θ_1) for the unique polynomial h = h_2 + 2h_1;
- the flows for half-spaces not adapted to Θ, and for diamonds, are inner for no operator;
- the composite flow is a symmetry of the quartic term.

The target is R-b2 of Problem A's Missing step. Problem A's label, verbatim: "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL." No label change is proposed or warranted.

## Checks performed
- **Pass-1 checks carried forward:**
  - re-derivations: ad translations, BW normalization, Q_0 = N+½, K_0 selection and uniqueness, closed-form inner criterion (defect ∝ sin α);
  - verify_304 default and `--offdef`: 69/69 PASS each;
  - payload_kit selftest; independent splice POST `bc9aeaff…`/1734566; CERT PASS;
  - citecheck on both bib keys.
- **Pass 2: η's timelike index against the Jordan cut (checklist item 4).**
  - ch03 indexes the matrices 0..3 (def:matrix-coords) and 0..D−1 (def:matrix-coords-ext), with η's first entry −1.
  - appH's constant block uses 1..4 labels, and no passage fixes which of X^1..X^4 is timelike. Pass 1's "X¹ timelike (ch03 L178)" overstated this.
  - The payload's Lorentzian sentence is correctly conditional ("Π is spacelike for K exactly when X^1 is the timelike matrix"). Re-checked: K^{22} = θ_1²η_11, so Π = {x²=0} is K-spacelike exactly when η_11 < 0. The Jordan cut's Euclidean time x² is then the K-time, so the two are consistent.
  - M1 survives this, in a form that does not depend on the labelling. A rotation of the pair (1,2) lies in O(η) exactly when η is definite on that pair. A boost of that pair lies in O(η) exactly when X^1 (or X^2) is timelike. The original sentence's "or…, or…, which preserves the form" is right for only one branch in any given labelling, and in the payload's own Lorentzian reading the Euclidean branch is the one that fails.
- **Boost generator re-derived:** B = ((X¹−a)² − (X²)²)/(2θ_1) gives i[B,X¹] = −X², i[B,X²] = −(X¹−a), so Ad e^{isB} is a real boost. Q_a gives the rotation.
- **Passages expecting K_0 to give the diamond modular Hamiltonian in an inner sense (checklist item 5): found (M3).**
  - appH L32–33: "\(-\mathrm iK_0\) is taken to have Weyl symbol equal to the classical boost/diamond Noether charge".
  - L46–56: "…or the diamond conformal Killing charge… Which of these charges… is not derived here… Given these two steps, the map \((\hat X,\Phi)\mapsto H_D\) is a lemma for that massless scalar part… exact at constant \(\Theta\)".
  - L71–77: "…if the semi-classical symbol of \(-\mathrm iK_0\) were shown to recover the geometric boost/diamond vector field… That matching has not been performed, even in the quadratic sector".
  - At constant Θ the payload's divergence argument excludes the diamond branch for Ad(−iK_0): a Hamiltonian field of constant Θ is divergence-free, while the conformal Killing field has div V ≠ 0. These passages are conditional ("taken", "given", "not derived"), so this is stale text, not a prior-claim error.
- **L6175:** "Beyond the Gaussian order the star product enters… Field theories with noncommutativity between time and space… so the Bisognano–Wichmann step is not available there". In the payload's setting time x² is paired with x¹ by Θ^{12}, so this applies. The payload claims no BW step beyond Gaussian order; the closer limits the modular statements to the Gaussian order. There is no contradiction, but the quartic sentence invites over-reading, which is addressed in the M1 snippet.
- **Missing step L3099–3103:** "identification of the algebraic inclusion generated by K_0… with the modular Hamiltonian H_D of a causal diamond". The payload's no-go constrains the diamond branch of this target in the class (constant block, Gaussian, inner). The text does not become false: the Missing step concerns the general non-quadratic model.
- **ch06 L171–173 and ch17 L395–410:** consistent with the payload's closer (ass:emergent-op, ass:lorentzian; "neither step derives Assumption~\ref{ass:dictionary}"). No change needed.
- **Definitions, assumptions, scope, status (checklist item 2):** the payload is one new paragraph with no `\label`. It changes no definition, assumption, scope statement, status passage or label. It closes with "this paragraph does not close Problem~A". Confirmed.
- **Item 216 and the join (checklist item 6):** item 216 is untouched by the splice, and the anchor paragraph is unique at L3089–3090.
- **Lifting reading:** L1436–1445 lifts an operator on 𝓗 to the fluctuations through 𝒴(H⊗1)𝒴* (functions of the derivations). The payload uses the adjoint action instead. The payload says "adjoint action" explicitly, so it is correct as written; see m5.
- **Not verified:**
  - that any source establishes the time-zero/wedge equality: the SME read no text of Araki 1963/1964 or Eckmann–Osterwalder;
  - novelty of the inner criterion: the SME found no source either way.

## Findings
**M1 (major). Quartic-symmetry sentence pairs the branches wrongly.** The Euclidean rotation preserves a form only when that form is definite on (1,2). With η and X^1 timelike, only the boost branch is an η-symmetry. Corrected for labelling independence and for the L6175 caveat:

Replace:
```latex
Beyond the Gaussian order, the conjugation by \(e^{\mathrm i\beta Q_a}\), or by its boost analogue, composed with the inverse rotation, or boost, of the index pair \((1,2)\) of Equation~\eqref{eq:Smatrix}, which preserves the form contracting the indices, and with a translation of \(X^1\) and \(X^2\) by multiples of the identity, fixes the background, so the continued flow is a symmetry of the quartic term to all orders in the fluctuations; for the other half-spaces no such composition fixes the background, because a linear map of the coordinate matrices implemented by a unitary conjugation preserves \(\Theta\).
```
with:
```latex
Beyond the Gaussian order, the conjugation by \(e^{\mathrm i\beta Q_a}\), composed with the inverse rotation of the index pair \((1,2)\) and with a translation of \(X^1\) and \(X^2\) by multiples of the identity, fixes the background and preserves a form contracting the indices that is definite on that pair; with the form \(\eta\) of Equation~\eqref{eq:Smatrix} and \(X^1\) the timelike matrix, its boost analogue above, composed with the inverse boost of that pair, does the same, whereas the rotation of that pair does not preserve \(\eta\).
In either case the composed flow is a symmetry of the quartic term to all orders in the fluctuations; this does not extend the Bisognano--Wichmann step beyond the Gaussian order, where the time of the flow does not commute with \(x^1\), as recorded in the paragraph on the R\'enyi trace of the constant-\(\Theta\) state.
For the other half-spaces no such composition fixes the background, because a linear map of the coordinate matrices implemented by a unitary conjugation preserves \(\Theta\).
```

**M2 (major). The two inputs are not named.** This resolves the RESEARCHER-DECISION. The SME answered 0/2: Araki 1963's abstract does not support the equality, and the 1964 paper and Eckmann–Osterwalder were not read. So state the equality as an input and add no bib entry.

Replace:
```latex
which in the reconstructed free field generate the algebra of a wedge.
```
with:
```latex
which in the free field reconstructed from the Euclidean Gaussian measure, an input as in the paragraph on the conjugate of the half-space state in Section~\ref{sec:status-B}, generate the algebra of a wedge; this equality of the algebra of the time-zero data in \(R_a\) with that of the wedge is also taken here as an input.
```
Replace:
```latex
half-spaces and balls of \(\Pi\), and the free-field theorems cited, and,
```
with:
```latex
half-spaces and balls of \(\Pi\), the reconstruction of the free field and the equality of its time-zero and wedge algebras, taken as inputs, and the free-field theorems cited, and,
```

**M3 (major, new). The diamond no-go is not linked to the free/Poisson lemma.** After integration, appH L32–33, L46–56 and L71–77 would hold out a diamond branch for K_0 that the new paragraph excludes within this class. The fix inside the payload is a direct corollary, with no new physics.

Replace:
```latex
so it is the adjoint action of no operator either.
```
with:
```latex
so it is the adjoint action of no operator either; of the two charges of the free/Poisson lemma, the adjoint action of \(-\mathrm iK_0\) can therefore give, in this class, the wedge charge in the form above and not the diamond conformal Killing charge.
```
The existing text is routed under "Stale-text routing" below.

**m1 (minor, reports and frontier only).** Novelty over L6146: the new content is the Jordan-cut time-zero algebra, the edge shift, the K_0 selection with uniqueness, the half-space criterion, the diamond no-go and the quartic remark. It is not a "first modular identification".

**m2 (minor, evidence only).** The lattice "within 1%" band depends on the mass: at m = 0.5 the ratio is a flat 0.985.

**m3 (minor, optional).** After "with \(\mu=2,3,4\)" insert ", with \(\pi\) the momentum datum of the cut".

**m4 (minor, reports).** "Without ass:dictionary" holds only in the constant-block sense. Do not report this as route-(b) progress beyond the constant block.

**m5 (minor, reports).** The payload's statement concerns the adjoint action of −iK_0. Under the transfer-form lifting rule of L1436–1445, the same H_quad gives a different one-particle operator. Reports must not equate the payload with the comparison 2π(−iK_0) = −ln Δ of the rank-4-point chain.

After the revisions: regenerate the payload, keep the existing PRE `498748e8…`/1728213, re-pin INS and POST, re-run the certificate (0 undefined, Overfull ≤ 2pt) and the backslash-survival guard. The new text uses short inline math only.

## Scope of what is established
**DERIVED, exactly within the class:**
- the ad translations;
- Q_0 = N+½;
- Ad e^{iβQ_a} is the edge rotation, and Ad e^{isB} is the edge boost;
- the K_0 selection h = h_2 + 2h_1, unique among polynomials up to a constant;
- the edge rotation or boost preserves Θ exactly when ν ∝ dx¹;
- non-adapted edge rotations and the diamond flow, with or without its weight, are not derivations, so neither is the adjoint action of any operator;
- invariance of the quartic term under the composite that is compatible with the contracting form.

**PROGRAMME-CONDITIONAL:**
- that Ad(−iK_0) generates the Euclidean continuation of the modular flow of A^J_{R_a}. This rests on BW, the OS reconstruction (an input) and the time-zero/wedge equality (an input);
- the diamond modular flow (Hislop–Longo);
- ln Δ and H_D are formal.

**Bounded no-go, exact class:** inner flows (adjoint action of a single operator on 𝓗) at the constant aligned block, Moyal product, Gaussian vacuum, flat half-spaces and balls of Π, massless component for the balls. In this class, K_0 cannot give the diamond conformal Killing charge.

**Still OPEN:** R-b2 (non-quadratic model, nonconstant Θ, error control, interacting vacuum, BW beyond the Gaussian order per L6175), and the emergent-region reading. Problem A stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL.

**Relaxations, ranked:**
1. **H3:** reflection positivity of the Gaussian, then the quartic, matrix measure under the inner π-rotation composed with Hermitian conjugation. Its det is +1, so the L6516 obstruction does not apply. This could turn the reconstruction input into a matrix-derived step.
2. **H5:** non-inner generator classes, such as the transfer-form lift or two-sided actions. This is now the only route left to a diamond H_D at the constant block. STRUCTURAL.
3. **H1:** transport to Darboux-tuple backgrounds via Ad_U. Gated on R-b1(iv).
4. **The U_ent route** for time-paired half-spaces, which avoids H_D.
5. **H2:** deformed products. A core change, not proposed.

## Stale-text routing
**Required before 304 integrates:** M3's in-payload clause. With it, the integrated text is self-consistent.

**Required, batched, not blocking 304:** one corrections package covering the following.
- appH L32–33: mark the diamond branch of "is taken to have Weyl symbol equal to the classical boost/diamond Noether charge" as excluded for Ad(−iK_0) at constant Θ, with a pointer to the new paragraph.
- appH L49–56: point "Which of these charges … is not derived here" to the new paragraph for half-spaces at constant Θ, and note that the H_D lemma's diamond antecedent fails in the inner class.
- appH L71–77: "That matching has not been performed, even in the quadratic sector" is now performed for adapted half-spaces at the constant block (Euclidean, Gaussian, with inputs).
- The Missing step L3099–3103 needs no change.
- ch06 L171–173, ch17 L395–410 and appH L6175 need no change.

That package touches a status-adjacent lemma, so it triggers 3(c).

## Recommended disposition
Revise to r2 with the M1, M2 and M3 snippets verbatim; m3 is optional. Regenerate and re-pin, then re-certify. On r2 the review is a targeted re-check, with no new full scan unless the tree changes. Integrate after r2 is accepted, then queue the batched stale-text package.

## Ledger wording after r2
"217 (304 r2): appH, Problem A section, before the Missing step. One conditional paragraph. At the constant block, Gaussian order, for one scalar outside the connection sector:
- the Jordan-cut half-space algebra's modular flow continues to Ad e^{iβQ_a};
- −iK_0 = Q_a − a²/(2θ_1) for the unique polynomial H_quad symbol h_2 + 2h_1;
- the flow is inner only for half-spaces with normal ∝ dx¹;
- the diamond conformal flow is inner for no operator, so K_0 cannot give the diamond charge in this class (bounded no-go);
- the composite is a quartic symmetry with a definite form (rotation) or with η and X^1 timelike (boost).

Inputs: OS reconstruction; time-zero/wedge equality; BW and Hislop–Longo. Not a first modular identification (cf. the Rényi-trace paragraph), not route-(b) closure, no label change. Problem A: OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. Batched follow-up: appH L32–33, L49–56, L71–77 pointers."

## Corrected snippet
These are the M1, M2 and M3 Replace/with blocks above. They add no new physics. The only assumptions they record are the two inputs already present in the manuscript (the L6526 reconstruction) or stated as inputs (the time-zero/wedge equality).

Files:
- C:\Users\redgi\Projects\namcg-lab@gpu\proposals\304-a-subproblem2-diamond-identification\proposal-r1.md
- C:\Users\redgi\Projects\namcg-lab@gpu\proposals\304-a-subproblem2-diamond-identification\payload_src_appH_r1.tex
- C:\Users\redgi\Projects\namcg-lab@gpu\chapters\appH-microscopic-proofs.tex
