# Proposal 252-b-stationarity-derivation, round 2

## Diff summary r1 -> r2

| Finding | r1 | r2 |
|---|---|---|
| F1a (major) | The merged appH L3087 was left untouched; only an attribution sentence was added about 700 lines earlier. | New edit **E2**: a `replace_once` at the unique L3087 sentence pair (count 1 in PRE, verified). The artefact reading "a linearised block equation together with a contact term at the tip" is removed. In its place the text states the mis-normalisation, the identity −½Tr(G₁B) = ∂_ε ln Z₁ and the normalised response, with a cross-reference to the new paragraph. |
| F1b | "are statements about the class as written." | "... about the class as written, which is not normalised as a replica of Tr ρ_D^n; they are not conditions on δS_D." |
| F2 | "every proper support at the tip is coupled to its complement" | "... spanned by sites of the chain is coupled to its complement". The fork clause now reads "as for these Jacobi matrices and supports spanned by sites". |
| F3 | "the same follows from the modular flow being the rotation, which is not trivial ..." | "the same follows wherever the modular flow is the rotation, as in the paragraph on the Rényi trace of the constant-Θ state under its premises, since the rotation is not trivial ..." |
| F4 | "exactly, whatever the dependence of P̃_n on n" | "exactly, provided the continuation in n of the paragraph on the replica insertion identity is regular at n = 1 term by term in 1/n − n, whatever the dependence ...". The same premise is added to the closing scope list. |
| Precision (own) | "stationarity then holds on none of these deformation classes" | "no nonzero P supported at the branch locus makes the response vanish on any of these deformation classes". Since F1b, the class as written no longer speaks of δS_D, so the sentence names the response instead. P = 0 is excluded explicitly. |
| F5 | n/a | Acknowledged: it is orchestrator ledger bookkeeping (an erratum to ## 246/247 on acceptance). No manuscript text in this package. |
| Verification | verify252.py: 202 checks / 45 controls | Unchanged and re-run (byte-identical output). New `verify252_r2.py` = verify252.py + T9 (the F2 counterexample and site supports): 262 checks / 51 controls / 0 failures. The T1–T8 output prefix is byte-identical. |
| Generator | gen_payload_252.py: one insertion | New `gen_payload_252_r2.py`: insertion (kit `splice_before`) plus correction (kit `replace_once`). It recomputes POST independently by slicing and checks that the two edits commute. It runs kit guards and controls on both edits, plus backslash-survival and F1a/F1b/F2/F3/F4 guards, each with a mutation control. |
| Cert | 0391f63d… / 1,409,074 B | b8cb58d9… / 1,410,013 B. CERT PASS, 0 undefined, 0 Overfull. |

No r1 artifact was overwritten. The mathematics of r1 §(a)–(e) is unchanged. The gatekeeper re-derived it in review-r1 and upheld it.

## Result

Unchanged in substance from r1, with the merged error now corrected where it is stated. This package does not derive δS_D = 0. It establishes four things:

1. **Correction (M3).**
   - The merged Gaussian conical-contact class A_n = A₁ + (1/n − n)P + εB lives on the n = 1 fluctuation space for every n. It is therefore not normalised as a replica of Tr ρ_D^n.
   - Its extra term −½Tr(G₁B) is exactly ∂_ε ln Z₁. In closed form, S_D(merged) = S_D(normalised) + ln Z₁.
   - With n copies of the fluctuation space, S_D = −Tr(G₁P) and ∂_εS_D = Tr(G₁BG₁P). This is exact under the replica continuation, regular term by term in 1/n − n, at fixed P.
   - The correction is now made in place at appH L3087 (E2) as well as in the new paragraph (E1).
2. **Corrected all-B criteria.** For the normalised response:
   - it vanishes for all traceless B iff P = μA₁²;
   - it vanishes for all B with Tr(G₁B) = 0 iff P = μA₁;
   - it vanishes for all B iff P = 0.
3. **Shape fork (bounded negative).**
   - In the normalised class, no nonzero branch-supported P meets any criterion, for any orthogonal Π_b.
   - In the class as written, a branch-supported family member exists iff Ran Π_c lies in one eigenspace of A₁.
   - For the Jacobi chains this fails for every support spanned by sites. It holds for eigenvector supports; that is the F2 counterexample, now tested in T9.
4. **Non-scalar-ness of H_D^(0) (conditional).**
   - Var_ρ(H) = ∂_n² ln Tr ρ^n at n = 1, so H is scalar iff ln Tr ρ^n is affine in n.
   - The flat-cone term gives Var = S = 2κ > 0. This holds for a faithful regulated density matrix carrying it.
   - The rotation-flow route holds only wherever the Bisognano–Wichmann/Sewell premises of the Rényi-trace paragraph hold.

Classification: PROGRAMME-CONDITIONAL. Problem B remains OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL.

## Target and status

The target is as in r1, re-checked against the live source (PRE unchanged).
- **Status:** Problem B (`sec:status-B`, appH L2199–2200) reads verbatim at L2202–2205: "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. The first-law identity is established, but the stationarity condition for the tensor block is not derived."
- **Original target (appH L2225–2234; ch17 L664–665, L707–710):** δS_D = 0 on the fixed-volume tensor-block class, derived from the microscopic dynamics without ass:dictionary.
- **Dependencies:**
  - A, for DERIVED status if ass:dictionary is used (ch17 L671–676).
  - F, for the area-coefficient identification.
  - ass:emergent-op.
- **Critical-path set** (re-derived): A, B, C, D1, E, F, G-derived, N. No discrepancy between ch17 and the ledger.
- **Classification of this package:** PROGRAMME-CONDITIONAL, not DERIVED.

## Source reading

Digest + targeted reads; not a full scan.
- `make_digest.py --check` prints DIGEST CURRENT.
- The live appH was re-hashed: sha1 fc20cb3a9474460171788328fc63ee75102df0d5 / 1,403,744 B. This equals the r1 PRE and the gatekeeper's pin.
- **New targeted reads this round:**
  - appH L2196–2210, to confirm `\label{sec:status-B}` at L2200.
  - The section map: `sec:status-B` runs from L2199 to the Problem C section at L3537, so both L2370 and L3087 lie inside it.
  - appH L3076–3092: the SD paragraph and the E2 target in full.
  - appH L2776–2796: the replica insertion identity, including its continuation premise "analytic continuation in n from integer replica number to a neighborhood of n=1".
  - The paragraph titles at L2776 and L3152, to verify the paragraph names used in the payload.
  - `payload_kit.py` L95–310: guards, controls, `splice_before`, `replace_once`.
- r1 source reading is recorded in proposal-r1.md and was not repeated. No file was unreadable.

## Research and reasoning

### Unchanged from r1

The r1 sections (a)–(e) still stand: the normalisation derivation, the criteria, the shape fork lemma, the variance identity and the fork/relaxation ranking. The gatekeeper re-derived them independently, including the closed form merged = normalised + ln Z₁, circulant off-default sheet structures, random non-coordinate projections and the cone constant κ = A_GΛ²/(96π). They are not restated here; see proposal-r1.md.

### F1: in-place correction at L3087 (E2)

The merged sentence pair at L3087 is the following.

> "... vanishes only on the codimension-one hyperplane \(2\operatorname{Tr}(G_1BG_1P)=\operatorname{Tr}(G_1B)\). In this class \(\delta S_D=0\) is a linear condition on the deformation, a linearised block equation together with a contact term at the tip, and not a consequence of any Schwinger--Dyson identity."

Its second sentence reads the hyperplane as a stationarity condition. That reading is the artefact: the "linearised block equation" part is −½Tr(G₁B) = ∂_ε ln Z₁, which is absent from a normalised replica.

E2 replaces exactly the bytes from `\(2\operatorname{Tr}(G_1BG_1P)=\operatorname{Tr}(G_1B)\).` to `Schwinger--Dyson identity.` These are 255 B, count 1 in PRE. The rest of the paragraph is kept:
- the display ∂_εS_D = Tr(G₁BG₁P) − ½Tr(G₁B), which is exact for the class as defined;
- "which is nonzero ... hyperplane";
- the scope sentence "These statements are for finite N, ...".

Accuracy of each clause of the replacement:
- **"acts on the fluctuation space of n = 1 for every n and is therefore not normalised as a replica of Tr ρ_D^n".** At P = 0 the class gives Z_n = Z₁ instead of Z₁^n (r1 T1/T3; gatekeeper check 1).
- **"its term −½Tr(G₁B) is ∂_ε ln Z₁".** ∂_ε(−½ ln det(A₁ + εB)) = −½Tr(G₁B). Exact.
- **"with n copies of the fluctuation space the response is Tr(G₁BG₁P) alone, as in the paragraph on the normalisation of the conical-contact class above".** This is r1 (a). Its premises (the continuation and P independent of ε) are carried by the cross-referenced paragraph, whose scope sentence now lists the continuation (F4).
- **"In the normalised class δS_D = 0 is the linear condition Tr(B G₁PG₁) = 0 on the deformation and not a consequence of any Schwinger–Dyson identity".** At Gaussian order the SD/insertion identity determines the response formula but not its vanishing. Tr(GBGP) ≠ 0 for generic B whenever P ≠ 0 (the map P ↦ G₁PG₁ is injective; r1 T4).

**Reference choice.** The gatekeeper's snippet cites "Section~\ref{sec:status-B}". The label exists (appH L2200, unique). However, L3087 itself lies inside `sec:status-B` (L2199–L3536), so that reference would point the reader to the section they are already in. I use "the paragraph on the normalisation of the conical-contact class above" instead. This follows the appH convention of naming paragraphs (e.g. "the paragraph on the replica insertion identity"), adds no `\ref`, and is accurate, because E1 is inserted at L2370 < L3087. Decision D5 records this.

**Downstream text.**
- L3100 ("c_n = −½Tr(G_nB) returns the formula of that paragraph") is correct for the class as defined and stays.
- L2254–2272 (item 246: Y, family, fork) is covered by E1's F1b sentence, which declares those statements "not conditions on δS_D".
- No other chapter depends on the corrected formula (gatekeeper cross-chapter grep).

### F1b

This is the gatekeeper wording, used verbatim.

### F2: support type (new check T9)

The r1 sentence claimed that every proper tip support of the Jacobi chain is coupled. That is false for non-coordinate supports.

**Counterexample.** Let v be an eigenvector of A₁, with A₁v = κv, and take Π_c = vvᵀ. Then Π_b A₁ Π_c = 0. Also P = ½A₁(I − A₁/κ) satisfies Π_cP = ½Π_cA₁(I − A₁/κ) = ½κΠ_c(I − A₁/κ) = ½(κΠ_c − Π_cA₁) = 0. So P is branch-supported and nonzero whenever A₁ ≠ κI.

**Site supports.** A Jacobi matrix with nonzero off-diagonals is irreducible: its adjacency graph is a path, hence connected. A proper nonempty site subset S therefore has an edge to its complement, so Π_b A₁ Π_c ≠ 0. Then Ran Π_c cannot be A₁-invariant, so it is not inside an eigenspace, and the lemma gives no member.

**Normalised class.** The negative is support-type independent. For the eigenvector support, Π_c A₁^k = κ^k Π_c ≠ 0 (κ > 0), so μ must be 0.

**T9 tests** (l = 0, 1, 2; M = 10, 30):
- Eigenvectors j ∈ {0, M/2, M − 1} are non-coordinate (10–30 sites) and uncoupled (≤ 1.2e−13). They carry a branch-supported nonzero member (||Π_cP||/||P|| ≤ 8e−16), and the normalised negative still holds.
- Site supports: all 1022 proper site subsets at M = 10, and 200 random ones at M = 30, are coupled, with min residual 0.157–0.213 > 0.
- Controls:
  - a chain with one bond cut has an uncoupled site support, and the guard fires;
  - a random rank-1 non-eigen support fails (residual 0.16–0.33).

The payload now says "spanned by sites of the chain", and in the fork clause "as for these Jacobi matrices and supports spanned by sites". Π_b in the normalised-class sentence stays a general orthogonal projection, because that statement holds for every support (gatekeeper random-projection check; T9).

### F3

This is the gatekeeper wording. It names the paragraph whose premises carry the flow: the Rényi trace of the constant-Θ state, appH L3152, with Bisognano–Wichmann for the free-field wedge and Sewell's hypotheses "not verified here", and ass:dictionary and ass:lorentzian in its scope.

### F4: continuation premise

Write W_n = −½ ln det(I + g(n)M_n), with g(n) = 1/n − n. Its series Σ_k (−1)^{k+1} g^k Tr(M_n^k)/k gives ∂_nW|₁ = −½g′(1)Tr M₁ only if each term g(n)^k Tr(M_n^k), k ≥ 2, continues to a function differentiable at n = 1. Then g^k vanishes to order k ≥ 2 and drops out.

This is exactly the premise "analytic continuation in n ... to a neighborhood of n = 1" of the replica insertion identity (L2779–2780), applied term by term. The payload now states it in the exactness clause ("provided the continuation ... is regular at n = 1 term by term in 1/n − n") and in the scope list. No new assumption is introduced; the existing one is named where it is used.

### F5

This is bookkeeping for the orchestrator: an erratum appended to ledger blocks ## 246 and ## 247 on acceptance, following the ## 246 erratum precedent. It is not part of this package's manuscript text.

### Forked avenues (unchanged ranking from r1 / gatekeeper)

1. **(positive, top)** Drop H4: derive that on-shell fixed-volume deformations satisfy Tr(B G₁PG₁) = 0. In the Poisson limit this is G_A = G_T with m_T = 0. Computing the number is gated on nothing upstream.
2. **(positive)** Drop H2: background-dependent tip data with δP cancelling. This needs the second field or edge sector of appH L2882–2896.
3. **(positive)** Drop H1: non-Gaussian SD contact terms at the tip.
4. **(constraint)** Identify the fixed-volume class in fluctuation space.
5. **(bottom, no-go-type)** Second order in ε or non-invertible A₁. Not proposed next.

## Claim classification

| # | Claim | Class |
|---|---|---|
| C1 | The class as written is mis-normalised; −½Tr(G₁B) = ∂_ε ln Z₁; merged = normalised + ln Z₁. | established (exact) |
| C2 | Normalised response S_D = −Tr(G₁P), ∂_εS_D = Tr(G₁BG₁P). | established under the replica continuation, regular term by term in 1/n − n, with P independent of ε (F4) |
| C3 | All-B criteria μA₁², μA₁, 0; N(N+1)/2 − 1 conditions. | established |
| C4 | Normalised class: no nonzero branch-supported P for any orthogonal Π_b. Class as written: a member exists iff Ran Π_c lies in one eigenspace of A₁. It does not exist for site supports of the Jacobi chains, and it does exist for eigenvector supports. | established (T5, T9) |
| C5 | Variance identity; scalar iff affine; cone term Var = S = 2κ. | established |
| C6 | Non-scalar-ness of H_D^(0). | conditional (faithful regulated density matrix with the cone term; product over sectors; or the BW/Sewell premises of the L3152 paragraph, F3) |
| C7 | In the normalised class δS_D = 0 is Tr(B G₁PG₁) = 0. | established at Gaussian first order under C2's premises |
| C8 | The fixed-volume class in fluctuation space. | unresolved |
| C9 | δS_D = 0 from the matrix dynamics. | unresolved |

## Proposed changes

**File:** `chapters/appH-microscopic-proofs.tex`. There are two edits. Apply both with `gen_payload_252_r2.py`; the fenced blocks below are copies, and the files are authoritative.

### E1: insertion (kit `splice_before`)

- **Anchor:** the unique line at PRE L2370, preceded by a CRLF blank line: `\paragraph{The interface-deformed cone operator (model classification; not closure).}`
- **Placement:** the payload is inserted immediately before the anchor, after the item-247 paragraph that closes "Problem~B remains open and PROGRAMME CONDITIONAL.".
- **Kept:** nothing is deleted. In POST the payload occupies L2370–2445 and the anchor moves to L2446.
- **Authoritative bytes:** `payload_src_r2.tex` (LF, sha1 aaa025cf9cc8b395094ec3c88be7e4d87f532940), which becomes `payload_r2_crlf.tex` (CRLF, sha1 bfe536d2c45b7df3f1730f864162690f22a21664, 5,883 B, 76 CRLF).
- **Labels:** only `ass:EE`, which exists (kit label guard). No new `\label`, no `\cite`.

```latex
\paragraph{Normalisation of the conical-contact class, the branch-supported tip operator and the non-scalar modular Hamiltonian (correction and sub-lemma; not closure).}
In the Gaussian conical-contact class of the paragraph on the Schwinger--Dyson insertion the
operator \(A_n=A_1+(\tfrac1n-n)P\) acts on the fluctuation space of \(n=1\) for every \(n\). At
\(P=0\) the class therefore gives \(\ln Z_n=\ln Z_1\), hence \(\operatorname{Tr}\rho_D^n=Z_1^{1-n}\),
\(S_D=\ln Z_1\) and \(\partial_\varepsilon S_D=-\tfrac12\operatorname{Tr}(G_1B)\), whereas a cover
without branch coupling consists of \(n\) uncoupled copies, with \(\ln Z_n=n\ln Z_1\) and \(S_D=0\)
for every deformation; the flat-cone term of the paragraph on the replica cone coefficient is
normalised in this way, relative to \(n\) times the heat trace at \(n=1\). With this
normalisation the operator of the cover is
\[
  \mathbb I_n\otimes(A_1+\varepsilon B)+\Bigl(\frac1n-n\Bigr)\tilde P_n ,
\]
with \(B\) on every sheet and \(\tilde P_n\) the contact operator. Let \(P\) be the continuation to
\(n=1\) of the partial trace of \(\tilde P_n\) over the sheets. Since \(\tfrac1n-n\) vanishes at
\(n=1\),
\[
  S_D=-\operatorname{Tr}(G_1P),\qquad
  \partial_\varepsilon S_D=\operatorname{Tr}(G_1BG_1P),
\]
exactly, provided the continuation in \(n\) of the paragraph on the replica insertion identity
is regular at \(n=1\) term by term in \(\tfrac1n-n\), whatever the dependence of \(\tilde P_n\)
on \(n\) away from \(n=1\). The term
\(-\tfrac12\operatorname{Tr}(G_1B)=\partial_\varepsilon\ln Z_1\) of the class as written is
cancelled by the normalisation, and the whole response is the first variation of the tip
functional \(\operatorname{Tr}(A^{-1}P)\) at fixed \(P\). The hyperplane
\(2\operatorname{Tr}(G_1BG_1P)=\operatorname{Tr}(G_1B)\) of that paragraph, and the criterion
\(Y=\lambda\,\mathbb I\) and the family \(P=\tfrac12A_1(\mathbb I+\lambda A_1)\) recorded
above, are statements about the class as written, which is not normalised as a replica of
\(\operatorname{Tr}\rho_D^n\); they are not conditions on \(\delta S_D\). In the normalised class
the response vanishes for every traceless symmetric \(B\) if and only if \(P=\mu A_1^2\) for a scalar \(\mu\), again \(N(N+1)/2-1\) conditions; for
every symmetric \(B\) with \(\operatorname{Tr}(G_1B)=0\) if and only if \(P=\mu A_1\); and for
every symmetric \(B\) if and only if \(P=0\). Since \(A_1\) is invertible, no nonzero \(P\)
supported at the branch locus, \(P=\Pi_bP\Pi_b\) with \(\Pi_b\) the orthogonal projection onto
the modes at the locus and \(\Pi_c=\mathbb I-\Pi_b\neq0\), meets any of these conditions.

For the class as written, \(P=\tfrac12A_1(\mathbb I+\lambda A_1)\) satisfies \(\Pi_cP=0\) if and
only if \(\Pi_c(\mathbb I+\lambda A_1)=0\), that is, if and only if the range of \(\Pi_c\) lies in
one eigenspace of \(A_1\), with eigenvalue \(-1/\lambda\). For the Jacobi matrices of the
paragraph on the replica built from the matrix algebra, whose off-diagonal entries
\(-\lambda_m\lambda_{m+\ell}\) are nonzero, every proper support at the tip spanned by sites of the
chain is coupled to its complement. In the normalised reading for every \(A_1\), and in the reading as written whenever
\(A_1\) couples the support at the tip to its complement, as for these Jacobi matrices and supports spanned by
sites, the shape fork recorded above is therefore resolved negatively: no nonzero \(P\) supported at the branch locus makes
the response vanish on any of these deformation classes, and \(\delta S_D=0\) is, in the normalised class, the single linear condition \(\operatorname{Tr}(B\,G_1PG_1)=0\) on the
deformation.

For a faithful density matrix with \(H_D=-\ln\rho_D\),
\[
  \partial_n^2\ln\operatorname{Tr}\rho_D^n\big|_{n=1}
  =\langle H_D^2\rangle-\langle H_D\rangle^2 ,
\]
so \(H_D^{(0)}\) is a multiple of the identity if and only if
\(\ln\operatorname{Tr}(\rho_D^{(0)})^n\) is affine in \(n\); on an infinite-dimensional Hilbert
space a density matrix is never a multiple of the identity. A term \(\kappa_D(\tfrac1n-n)\) in
\(\ln\operatorname{Tr}\rho_D^n\) contributes \(2\kappa_D\) to the variance and \(2\kappa_D\) to
\(S_D\). Hence, if the reduced state of one scalar component in the class of the paragraph on
the R\'enyi trace of the constant-\(\Theta\) state is a faithful density matrix whose
\(\ln\operatorname{Tr}\rho_D^n\) carries the flat-cone term at order \(\LUV^2\), the \(\LUV^2\)
term of the variance of its modular Hamiltonian equals the positive \(\LUV^2\) term of its
entropy, so for large \(\LUV\) that modular Hamiltonian is not a multiple of the identity, and
neither is \(H_D^{(0)}\) of a state that is a product over sectors containing that
component; the same follows wherever the modular flow is the rotation, as in the paragraph on the
R\'enyi trace of the constant-\(\Theta\) state under its premises, since the rotation is not
trivial on the wedge algebra. Under these conditions the premise on non-scalar-ness in the codimension statement
above holds, conditional on Assumption~\ref{ass:EE} as stated there.

These statements are for finite \(N\), the Gaussian conical-contact class with \(P\) independent
of \(\varepsilon\), first order in \(\varepsilon\), the flat matrix measure, the
fixed-geometry replica and the continuation in \(n\) of the paragraph on the replica insertion
identity, and, for the variance, faithful density matrices and the replicas
stated. They do not compute \(P\), do not identify which linear class of deformations of the
fluctuation space is the fixed-volume class, do not derive the condition
\(\operatorname{Tr}(B\,G_1PG_1)=0\) from the matrix dynamics, do not treat ghost-weighted sums
as entropies, and do not derive Assumption~\ref{ass:EE}. Problem~B remains open and PROGRAMME
CONDITIONAL.
```

### E2: in-place correction at PRE L3087 (kit `replace_once`)

- **Target:** inside the paragraph "Schwinger--Dyson insertion, measure Jacobians and null directions of the replica functional (conditional; not closure)", consequence (ii). Line 3087 in PRE; 3163 in POST, after E1 adds 76 lines.
- **Old bytes:** `replace_old_r2.tex`, 255 B, sha1 of the line 52dc2a19…. Count in PRE = 1, asserted by the generator.
- **Kept:**
  - everything before the old text, including the display and "which is nonzero for a generic block deformation \(B\) and vanishes only on the codimension-one hyperplane ";
  - everything after it, starting " These statements are for finite \(N\), ...".
  The generator asserts both joins.

Old (removed):

```latex
\(2\operatorname{Tr}(G_1BG_1P)=\operatorname{Tr}(G_1B)\). In this class \(\delta S_D=0\) is a linear condition on the deformation, a linearised block equation together with a contact term at the tip, and not a consequence of any Schwinger--Dyson identity.
```

New (`replace_new_r2.tex`, 641 B, sha1 of the line 2eff4456…):

```latex
\(2\operatorname{Tr}(G_1BG_1P)=\operatorname{Tr}(G_1B)\). This class acts on the fluctuation space of \(n=1\) for every \(n\) and is therefore not normalised as a replica of \(\operatorname{Tr}\rho_D^n\): its term \(-\tfrac12\operatorname{Tr}(G_1B)\) is \(\partial_\varepsilon\ln Z_1\), and with \(n\) copies of the fluctuation space the response is \(\operatorname{Tr}(G_1BG_1P)\) alone, as in the paragraph on the normalisation of the conical-contact class above. In the normalised class \(\delta S_D=0\) is the linear condition \(\operatorname{Tr}(B\,G_1PG_1)=0\) on the deformation and not a consequence of any Schwinger--Dyson identity.
```

E2 has no `\ref`, no label and no status sentence. The paragraph keeps its own scope sentence, which was not edited.

**Stale passages elsewhere (not edited).**
- L2254–2272 (item 246 criterion/family/fork): qualified by E1's F1b sentence.
- L3100: correct for the class as defined.
- Ledger ## 246/247: F5, orchestrator erratum.

## Verification scripts

All are in `proposals/252-b-stationarity-derivation/`. Run from the repository root.

| file | sha1 | role |
|---|---|---|
| verify252.py (r1, unchanged) | 1ac2450dd15b9c00fddaa5256aa30a60f0463b96 | T1–T8 |
| verify252_output.txt (r1) | 9f7973613a2833e7572c891e7cbf39b1607debc8 | re-run this round: byte-identical |
| verify252_r2.py | 7aad1ed1965dce3deaa2524cc006f115a2c544f1 | T1–T8 + T9 (F2) |
| verify252_r2_output.txt | ac42137b9bec32470bddab5847af9a07ed70f141 | deterministic (seed 252; re-run gives the same sha1) |
| gen_payload_252_r2.py | cecd4eeacad71e90fbab960433db623be4692cee | PRE pin; E1 and E2 kit guards and controls; backslash survival; F1a/F1b/F2/F3/F4 guards with mutation controls; kit splice + replace_once; independent POST; commutation |
| payload_src_r2.tex | aaa025cf9cc8b395094ec3c88be7e4d87f532940 | E1 source (LF) |
| payload_r2_crlf.tex | bfe536d2c45b7df3f1730f864162690f22a21664 | E1 bytes as inserted |
| replace_old_r2.tex / replace_new_r2.tex | c4ec9728… / 277d84d8… (files, LF + newline) | E2 old/new (the line bytes hash to 52dc2a19… / 2eff4456…) |
| appH-spliced-r2.tex | b8cb58d9611f27dad9e7e7f7bd95c41a0bec1fae | POST (1,410,013 B) |
| gen_output_r2.txt, cert_252_r2_output.txt | 25ad2eba…, 88f82989… | logs |

r1 artifacts (gen_payload_252.py, payload_src_r1.tex, payload_r1_crlf.tex, appH-spliced.tex, gen_output.txt, cert_252_output.txt) are kept unchanged and are superseded.

**Reproduction pack**

```
python proposals/252-b-stationarity-derivation/verify252.py
  -> "checks 202, controls 45, failures 0"; exit 0; stdout sha1 9f7973613a2833e7572c891e7cbf39b1607debc8
python proposals/252-b-stationarity-derivation/verify252_r2.py
  -> "checks 262, controls 51, failures 0"; exit 0; stdout sha1 ac42137b9bec32470bddab5847af9a07ed70f141
     first 255 lines byte-identical to verify252_output.txt; T9 block lines:
     "PASS T9 Jacobi l=0 M=10 eigvec 0: ... uncoupled ..." / "... class-as-written member is branch-supported and nonzero ..."
     "PASS T9 Jacobi l=0 M=10: all 1022 site-spanned proper supports coupled, min residual 0.175 > 0"
     "CTRL-FIRED T9 l=*: cut chain ..." (3), "CTRL-FIRED T9 l=*: random rank-1 support ..." (3)
python proposals/252-b-stationarity-derivation/gen_payload_252_r2.py
  -> "PRE   sha1 fc20cb3a9474460171788328fc63ee75102df0d5  1403744 B"
     [E1] "payload guards: CLEAN" + 22 kit CTRL-FIRED (bom ... orphan-name)
     [E2] "payload guards: CLEAN" + 19 kit CTRL-FIRED (no start/closer/closer-count: not a paragraph)
     "CTRL backslash-survival E1 FIRED", "CTRL backslash-survival E2 FIRED"
     "CTRL F1b attribution guard FIRED (3 mutations)", "CTRL F2 site-support guard FIRED",
     "CTRL F3 conditional-flow guard FIRED", "CTRL F4 continuation-premise guard FIRED (2 mutations)"
     "ANCHOR E1 unique at PRE line 2370"; "OLD    E2 unique at PRE line 3087 (count 1)"
     "CTRL F1a artefact-removal guard FIRED"
     "POST independent slice == kit splice/replace (both orders): True"
     "INS   sha1 bfe536d2c45b7df3f1730f864162690f22a21664  5883 B  76 CRLF"
     "OLD   sha1 52dc2a194d54fc888c4cfc7da7fddf506bf6a9f7  255 B"
     "NEW   sha1 2eff445623a43aa0edfd0f11389e2784b0be2db4  641 B  (delta +386 B)"
     "POST  sha1 b8cb58d9611f27dad9e7e7f7bd95c41a0bec1fae  1410013 B  (= PRE + INS + NEW - OLD: True)"
     "POST E1 payload lines 2370-2445, anchor moves to 2446"; "POST E2 corrected line 3163 (PRE line 3087)"
     48 CTRL lines total; "GEN OK"
python scripts/payload_kit.py cert <scratch-outside-repo> chapters/appH-microscopic-proofs.tex=proposals/252-b-stationarity-derivation/appH-spliced-r2.tex \
    --probe "Normalisation of the conical-contact class" --probe "tip functional" \
    --probe "spanned by sites of the" --probe "not normalised as a replica"
  -> rc=[0, 0, 0, 0]; undefined citations 0, undefined references 0, multiply defined 0;
     Overfull hbox: total 0, > 2.0pt 0, max 0.000pt; 593 pages;
     probes 1, 1, 1, 2 (the last = E1 + E2 both present);
     throwaway git diff --check rc=0; trailing-space control FIRED; CERT PASS
```

Independent POST check by hand: 1,403,744 + 5,883 + 641 − 255 = 1,410,013 B. The working tree was unchanged after all runs (git status shows only the pre-existing entries).

Parameter coverage for the new claim (T9):
- three sectors l, two chain lengths and three eigenvectors per chain;
- an exhaustive site-subset sweep at M = 10 and 200 random subsets at M = 30;
- teeth: a cut chain (an uncoupled site support must be detected) and a random non-eigen rank-1 support (it must fail).

## Decisions Taken

- **D1–D4** are as in r1.
- **D5: E2 cross-reference** (gatekeeper snippet: "in Section~\ref{sec:status-B}").
  - Choice: "the paragraph on the normalisation of the conical-contact class above".
  - Reason: `sec:status-B` exists (L2200) but contains L3087 itself, so the reference would be self-referential. Naming the paragraph is the appH convention and points to the exact location. "Above" is correct because L2370 < L3087.
  - Rejected: keeping the section `\ref`, which resolves but is uninformative.
- **D6: E2 last sentence.**
  - Choice: "In the normalised class δS_D = 0 is the linear condition Tr(B G₁PG₁) = 0 ..." instead of the snippet's "In either form δS_D = 0 is a linear condition ...".
  - Reason: after the correction the class as written no longer computes δS_D, so "either form" would re-assert the artefact reading in a weaker form. Naming the equation makes the sentence checkable against E1.
- **D7: fork sentence in E1.**
  - Choice: "no nonzero P supported at the branch locus makes the response vanish" instead of "stationarity then holds on none".
  - Reason: this is consistent with F1b, and P = 0 is excluded explicitly.
- **D8: F4 placement.**
  - Choice: both places the gatekeeper allowed (the exactness clause and the scope list).
  - Reason: the premise is named where it is used, and the scope sentence stays complete.
- **D9: verification files.** verify252.py was not edited (pinned r1 bytes kept). T9 lives in the new file verify252_r2.py.

## Milestone assessment

**M3:** an already-merged claim (appH L3087, and the item-246 criterion/family read as conditions on δS_D) is wrong as a statement about Tr ρ_D^n. The gatekeeper upheld this with FLAGS: PRIOR-CLAIM-ERROR. This round corrects it in place.
- No breakthrough is claimed and no critical-path step is derived.
- Per review-r1, an ACCEPT carrying M3 triggers the 3(b) full scan, which can be merged with the 3(a) scan due at ordinal 168.

## Status-label recommendation

Critical-path set re-derived: A, B, C, D1, E, F, G-derived, N. **No label change.**
- Problem B stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL.
- E1 has one scoped closer. E2 adds no status sentence.

## Author decision needed

None.

## Remaining open step

This is unchanged from r1. The open steps are:
1. Derive that on-shell fixed-volume deformations satisfy Tr(B G₁PG₁) = 0 in the normalised class. In the Poisson limit this is G_A = G_T with m_T = 0.
2. Identify the fixed-volume class in fluctuation space.
3. Compute P, or at least its sheet partial trace.
4. Supply the g^(0) → g map beyond the conformal sector, and discharge ass:emergent-op (F).

DERIVED status also needs A.

## Special instructions for the gatekeeper

1. **E2.** Confirm that the old bytes occur once in the live appH, and that the kept text before and after it is unchanged. Confirm that no surviving sentence of the L3076–3087 paragraph still reads the hyperplane as δS_D = 0.
2. **D5/D6.** If you require the literal `Section~\ref{sec:status-B}` or the "In either form" wording, both are one-phrase swaps in `replace_new_r2.tex`. The label resolves.
3. **T9 / F2.** Re-run with your own eigenvector or Jacobi weights. The claim is now restricted to supports spanned by sites. Π_b in the normalised sentence stays general.
4. **F4.** Check that the premise "regular at n = 1 term by term in 1/n − n" is the term-by-term form of the existing continuation assumption (L2779–2780) and not a new assumption.
5. Do not let the text assert δS_D = 0 derived, P computed, or a fluctuation-space class identified as fixed volume.
6. F5 (ledger erratum to ## 246/247) is for the orchestrator on acceptance.
