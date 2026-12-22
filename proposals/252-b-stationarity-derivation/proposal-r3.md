# Proposal 252-b-stationarity-derivation, round 3

## Diff summary r2 -> r3

This round is mechanical. **E1 and E2 are byte-identical to r2.** The r3 generator reads the same r2 source files and pins their sha1s:
- E1 INS: bfe536d2… / 5,883 B;
- E2 OLD: 52dc2a19…; E2 NEW: 2eff4456…;
- the post-E1/E2 intermediate equals r2 POST b8cb58d9….

The mathematics is unchanged from r2 and r1.

| Finding (review-r2) | r2 | r3 |
|---|---|---|
| N1 (minor, required) | L2254–2255 labelled the merged-class identity ∂_εS_D = Tr(G₁BG₁P) − ½Tr(G₁B) with no qualifier where it is stated. | New third edit **N1**: a `replace_once` of the unique line `Schwinger--Dyson insertion, pairing the response`+CRLF (count 1 in PRE at L2255 and in the post-E1/E2 file). It is replaced by the gatekeeper's three-line snippet, verbatim and CRLF. No reflow was needed: the cert gives 0 Overfull hbox. |
| N2 (bookkeeping) | L2355–2361 was not listed. | Added to the stale-passage list as "covered by E1". |
| F5 | Acknowledged. | Still acknowledged. The ledger erratum to ## 246/247 is the orchestrator's job on acceptance. |
| Pass-2 F2 (optional) | — | **Not taken** (D10). |
| N3 (optional style) | — | Not taken, as instructed. |
| Generator | `gen_payload_252_r2.py` | New `gen_payload_252_r3.py`. It keeps every r2 guard and control, then adds for N1: the kit guards (CLEAN plus 19 CTRL-FIRED); a count-1 assertion with a mutation control (duplicate and absent); a context pin; backslash survival with control; a qualifier/"below"-direction guard with control; independent 3-offset slicing; and a commutation check over all 6 edit orders. |
| POST | b8cb58d9… / 1,410,013 B | **0dc6d437120c7cfbb92c6105a7d52646d00b4443 / 1,410,190 B**, which is r2 POST + 177 B. |
| Cert | CERT PASS | CERT PASS: rc [0,0,0,0]; 0 undefined; 0 multiply defined; Overfull 0 total, 0 above 2pt; 593 pp. |

No r1 or r2 artifact was overwritten. The new files are:
- `gen_payload_252_r3.py`, `gen_output_r3.txt` and `cert_252_r3_output.txt`;
- `replace_old_n1_r3.tex` and `replace_new_n1_r3.tex`;
- `appH-spliced-r3.tex`.

The sections below are r2 text, except where marked r3: Source reading, the N1 subsection and the stale-passage list under Proposed changes, Verification scripts, D10/D11 and the gatekeeper instructions.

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

## Source reading (r3)

Digest + targeted reads; not a full scan. The cycle's full-scan obligation is discharged by the gatekeeper's certified 4-pass coverage on this PRE (review-r2). That coverage remains valid because PRE is unchanged.
- The live appH was re-hashed this round: sha1 fc20cb3a9474460171788328fc63ee75102df0d5 / 1,403,744 B. This equals the PRE of r1 and r2.
- **Targeted reads this round:**
  - appH L2248–2262, the N1 target. The sentence begins at L2254 "In the Gaussian conical-contact class of the paragraph on the", and the replaced line is L2255.
  - appH L2353–2362, the N2 passage.
  - appH L3094–3100, the pass-2 F2 site.
  - The paragraph titles at L3076 (SD insertion) and in the E1 payload (Normalisation of the conical-contact class).
  - `payload_kit.py` L100–117 and L276–330.
- The r1/r2 source reading is recorded in those rounds. No file was unreadable.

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

**File:** `chapters/appH-microscopic-proofs.tex`. There are three edits: E1 and E2 are as in r2 (byte-identical), plus N1. Apply all three with `gen_payload_252_r3.py`. The fenced blocks below are copies; the files are authoritative. The edits commute (checked in all 6 orders).

Line numbers inside the E1/E2 subsections are the r2 POST numbers. In r3 POST each is +2, because N1 sits above them:
- E1 occupies POST L2372–2447;
- E2 is at POST L3165.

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

### N1 (r3): in-place qualifier at PRE L2255 (kit `replace_once`; review-r2 snippet verbatim)

- **Target:** the item-246 sentence that begins at L2254 "In the Gaussian conical-contact class of the paragraph on the" and continues at L2255 with `Schwinger--Dyson insertion, pairing the response`, followed by the response display line at L2256.
- **Old bytes:** `Schwinger--Dyson insertion, pairing the response` + CRLF, 50 B, sha1 294193ba….
  - Source `replace_old_n1_r3.tex` (LF; the generator converts it to CRLF).
  - Count 1 in PRE, and count 1 in the post-E1/E2 file (E1 contains "Schwinger--Dyson insertion the", which does not match). Both counts are asserted, and a mutation control is fired.
  - The generator also pins the context: the preceding line, and the following display line `\(\partial_\varepsilon S_D=\operatorname{Tr}(G_1BG_1P)-\tfrac12\operatorname{Tr}(G_1B)\)`.
- **New bytes:** source `replace_new_n1_r3.tex`; three CRLF lines, 227 B, sha1 e2f782b4…, a change of +177 B and +2 lines. The text is identical to the review-r2 snippet.
- **Placement:** POST L2255–2257.
- **Kept:** every other byte of the L2254–2272 paragraph.
- **Pointers:** both "below" pointers really point downward. The generator asserts that the normalisation paragraph (POST L2372) and the SD paragraph (POST L3154) both follow the N1 line (POST L2255).
- **Hygiene:** no `\ref`, no `\label`, no `\cite`, no status sentence.

```latex
Schwinger--Dyson insertion below, as written there and therefore not normalised as a replica
of \(\operatorname{Tr}\rho_D^n\) (see the paragraph on the normalisation of the conical-contact
class below), pairing the response
```

The resulting sentence reads: "In the Gaussian conical-contact class of the paragraph on the Schwinger--Dyson insertion below, as written there and therefore not normalised as a replica of Tr ρ_D^n (see the paragraph on the normalisation of the conical-contact class below), pairing the response ∂_εS_D = … with a traceless symmetric B gives …".
- The label ∂_εS_D is now qualified where it is first stated, as the response of the class as written.
- The remainder (Y, the family, the fork) is also retracted by name by E1's F1b sentence.

**Stale passages elsewhere (not edited; r3 list).**
- L2254–2272 (the item-246 criterion, family and fork): qualified in place by N1, and also by E1's F1b sentence.
- L2355–2361 (item 247: "the solution set of the all-B criterion"): **covered by E1**. That statement is true of the criterion Y = λI. E1 follows directly after the L2368 closer and names "the criterion Y = λI and the family P = ½A₁(I + λA₁) recorded above".
- L3100 ("c_n = −½Tr(G_nB) returns the formula of that paragraph"): correct for the class as defined. E2 corrects the same paragraph 13 lines above. The optional parenthetical is not taken (D10).
- Ledger ## 246/247: F5, the orchestrator's erratum on acceptance.

## Verification scripts (r3)

All are in `proposals/252-b-stationarity-derivation/`. Run from the repository root.

The r1/r2 entries are unchanged: verify252.py, verify252_r2.py, gen_payload_252_r2.py and their outputs. They are listed in proposal-r2.md with their sha1s and are still valid, since the mathematics did not change.

| file | sha1 | role |
|---|---|---|
| gen_payload_252_r3.py | fbcb37997454d550af3b0758a785105bc8ee6b72 | r2 generator logic (all guards and controls) plus N1 |
| gen_output_r3.txt | 2172468b830f73bf46e862724400f5142f9a1e79 | generator log (70 CTRL lines) |
| replace_old_n1_r3.tex / replace_new_n1_r3.tex | 2e6997d5… / cca2c1ed… (LF files) | N1 old/new; CRLF bytes 294193ba… (50 B) / e2f782b4… (227 B) |
| appH-spliced-r3.tex | 0dc6d437120c7cfbb92c6105a7d52646d00b4443 | POST (1,410,190 B) |
| cert_252_r3_output.txt | e83baeeebfe7b0415dcee885671af8c1334a548a | certificate log |

**Reproduction pack**

```
python proposals/252-b-stationarity-derivation/gen_payload_252_r3.py
  -> "PRE   sha1 fc20cb3a9474460171788328fc63ee75102df0d5  1403744 B"
     r2 block unchanged: [E1] CLEAN + 22 kit CTRL-FIRED, [E2] CLEAN + 19 kit CTRL-FIRED,
     backslash E1/E2, F1b (3), F2, F3, F4 (2), F1a controls FIRED;
     "POST  sha1 b8cb58d9611f27dad9e7e7f7bd95c41a0bec1fae  1410013 B  (= PRE + INS + NEW - OLD: True)"
     "E1/E2 byte-identical to r2 (INS, OLD, NEW and r2 POST sha1 pinned): True"
     [N1] "payload guards: CLEAN" + 19 kit CTRL-FIRED
     "CTRL N1 count-1 guard FIRED (duplicate and absent mutations)"
     "OLD    N1 unique at PRE line 2255 (count 1 in PRE, 1 in post-E1/E2)"
     "CTRL backslash-survival N1 FIRED (\rho -> CR+ho corruption detected)"
     "CTRL N1 qualifier guard FIRED; "below" targets at POST lines 2372 (normalisation) and 3154 (SD) after N1 line 2255"
     "POST independent 3-offset slice == kit edits in all 6 orders: True"
     "NEW1  sha1 e2f782b422e0c5038768d4f4a9bfef508e421e44  227 B  3 CRLF  (delta +177 B, +2 lines)"
     "POST3 sha1 0dc6d437120c7cfbb92c6105a7d52646d00b4443  1410190 B  (= PRE + INS + NEW - OLD + NEW1 - OLD1: True)"
     "POST3 N1 lines 2255-2257; E1 payload lines 2372-2447; E2 corrected line 3165"
     70 CTRL lines; "GEN OK"; stdout == gen_output_r3.txt
python scripts/payload_kit.py cert <scratch-outside-repo> chapters/appH-microscopic-proofs.tex=proposals/252-b-stationarity-derivation/appH-spliced-r3.tex \
    --probe "Normalisation of the conical-contact class" --probe "tip functional" --probe "spanned by sites of the" \
    --probe "not normalised as a replica" --probe "insertion below, as written there"
  -> rc=[0, 0, 0, 0]; undefined citations 0, undefined references 0, multiply defined 0; bibtex Warning-- 0;
     Overfull hbox: total 0, > 2.0pt 0, max 0.000pt; 593 pages;
     probes 1, 1, 1, 3, 1   ('not normalised as a replica' = N1 + E1 + E2);
     throwaway git diff --check rc=0; trailing-space control FIRED; CERT PASS
```

**Independent POST check.**
- A separate plain-Python run, with no kit, applies `r2 POST.replace(OLD1, NEW1)`; OLD1 has count 1 in r2 POST.
- The result equals `appH-spliced-r3.tex`: sha1 0dc6d437…, 1,410,190 B.
- Byte accounting: 1,410,190 = 1,410,013 + 227 − 50 = 1,403,744 + 5,883 + 641 − 255 + 227 − 50.

`git status` was unchanged after all runs. It shows only the pre-existing entries plus this folder.

## Decisions Taken

- **D1–D9** are as in r2 (recorded in proposal-r2.md).
- **D10: pass-2 F2 parenthetical at L3100.** Not taken.
  - Reasons:
    1. That line is inside the same `\paragraph` (L3076) as E2. E2 already states the mis-normalisation and the normalised response 13 lines above it.
    2. The sentence's claim "c_n = −½Tr(G_nB) returns the formula of that paragraph" is correct for the class as defined (review-r2 adjudication).
    3. The appended "it is Tr(G₁BG₁P)" would give "it" two candidate referents (c_n and the response formula) on an already long line. The change would therefore not strictly improve accuracy, and it would cost bytes.
  - Rejected: inserting it verbatim.
- **D11: N1 wording.** The gatekeeper snippet is used verbatim. The cert shows 0 Overfull, so no reflow was needed. The generator checked that both "below" pointers point downward.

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

## Special instructions for the gatekeeper (r3)

1. **Scope of this round.** Only N1's bytes, POST and the certificate need checking. E1 and E2 are pinned byte-identical to r2 inside the generator: INS, OLD, NEW and the r2 POST sha1.
2. **N1.** Confirm:
   - count 1 of `Schwinger--Dyson insertion, pairing the response`+CRLF in the live appH, which must still equal PRE fc20cb3a…;
   - that the three new lines equal your snippet;
   - that both "below" referents follow POST L2255.
3. **D10.** If you want the L3100 parenthetical after all, it is a separate one-line `replace_once`. I judge it not accuracy-improving.
4. Do not let the text assert δS_D = 0 derived, P computed, or a fluctuation-space class identified as fixed volume.
5. F5 (ledger erratum to ## 246/247) is for the orchestrator on acceptance.
