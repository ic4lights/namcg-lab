VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: M3 | FLAGS: PRIOR-CLAIM-ERROR | PROGRESS: first | OPEN: 0/1

## Verdict
The core mathematics holds. The merged Gaussian conical-contact response contains a normalisation error: the extra term is exactly ∂_ε ln Z_1. The corrected all-B criteria, the negative answer to the shape fork and the variance identity all check out. The payload must still correct the merged error where it is stated (appH L3087), not only reattribute it 700 lines earlier. It also needs three precision fixes.

## Source reading
I worked from the digest plus targeted reads; I did **not** do a full scan.
- **Digest:** `make_digest.py --check` printed DIGEST CURRENT, dirty-chapters: no, compact mode. The appH pin re-hashed live to fc20cb3a…/1,403,744 B, which equals the proposal's PRE.
- **Read in full:**
  - appH L2196–2371: Problem B label, missing step, items 246/247/251, and the anchor.
  - appH L2776–2832: replica insertion identity, flat-cone subtraction at L2823, S at L2826–2828.
  - appH L3076–3100: the Schwinger–Dyson insertion paragraph (the merged class) and the measure-Jacobian paragraph.
  - The appH L3110–3232 cluster, read at sentence level: Jacobi structure at L3117, Rényi/Bisognano–Wichmann at L3153, rotation flow at L3190–3194, scope at L3206.
  - ch17 L650–710.
  - Ledger blocks ## 246, 247 and 251, plus the 243–251 index.
- **Cross-chapter check:** I grepped all of `chapters/` for every dependent string (conical-contact, `G_1BG_1P`, the family, the shape fork, `Y=\lambda`, the hyperplane, non-scalar-ness, Schwinger–Dyson). Every hit is in appH; no other chapter depends on the corrected formula.
- **Unreadable files:** none.
- **Full-scan obligation:** 3(c) is not triggered, because the package changes no definition, assumption, scope statement or status passage. However, an ACCEPT carrying M3 triggers 3(b). A full scan is therefore required before the final ACCEPT. It can be merged with the 3(a) rotation scan due at ordinal 168, following the item-247 precedent.

## Claim under review
**Problem B** (sec:status-B), verbatim from appH L2202–2205: "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. The first-law identity is established, but the stationarity condition for the tensor block is not derived."

**Target** (appH L2225–2234; ch17 L664–665 and L707–710): derive δS_D = 0 on the fixed-volume tensor-block class from the microscopic dynamics, without using ass:dictionary for DERIVED status.

**Claims:**
- **C1:** the merged class A_n = A_1 + (1/n − n)P + εB acts on one fixed fluctuation space. It is therefore not the normalised replica functional it is stated to be (L3077). Its −½Tr(G_1B) term is an artefact.
- **C2:** with n copies of the fluctuation space, S_D = −Tr(G_1P) and ∂_εS_D = Tr(G_1BG_1P).
- **C3:** corrected all-B criteria: P = μA_1², P = μA_1, P = 0.
- **C4:** no nonzero branch-supported P meets these criteria. In the class as written, a branch-supported P exists iff Ran Π_c lies in one eigenspace of A_1.
- **C5/C6:** Var_ρ(H) = ∂_n² ln Tr ρ^n at n = 1, and the conditional non-scalar-ness of H_D^(0).

The package does not claim δS_D = 0.

## Checks performed
**Reproduction pack** (all direct):
- `verify252.py`: exit 0, "checks 202, controls 45, failures 0". Stdout sha1 is 9f797361…, identical to the pack.
- `payload_kit.py selftest`: PASS, 23 controls.
- `gen_payload_252.py`:
  - PRE fc20cb3a…/1,403,744 B.
  - 22 kit CTRL-FIRED lines, plus the backslash-survival and attribution controls.
  - Anchor unique at PRE L2370.
  - INS f6383f67…/5,330 B/71 CRLF.
  - POST 0391f63d…/1,409,074 B = PRE + INS.
  - All three match the pack.
- `cert`, re-run out of repo:
  - rc = [0,0,0,0]; 0 undefined; 0 multiply-defined.
  - Overfull hbox: 0 total, 0 above 2pt.
  - 593 pages; both probes 1/1.
  - Trailing-space control FIRED.
  - CERT PASS.
- Working tree unchanged afterwards.

**Independent re-derivation** (by hand, with a different numerical method in `C:/Users/redgi/AppData/Local/Temp/claude/s/392331639496/scratchpad/gk252.py`, 57 checks, 0 failures):
1. **Merged class.**
   - c_n = −½Tr(G_nB) and ∂_nG_n|₁ = 2G_1PG_1, so ∂_εS_D = c_1 − ∂_nc_n|₁ = Tr(GBGP) − ½Tr(GB). This reproduces L3085.
   - In closed form, S_D(merged) = −Tr(G_1P) + ln Z_1, i.e. **merged = normalised + ln Z_1 exactly**. Verified at M = 3, 6, 9 by continuous-n finite differences.
   - At P = 0 the merged S_D equals ln Z_1. That depends on ε and even on the measure constant (dx → c dx shifts S_D by M ln c), so it cannot be the entropy of a reduced state.
   - L2826 and L2785 define S through ln Z_n − n ln Z_1 on the n-sheeted cover, and L2823 normalises the flat-cone term against n·Tr e^{−sO}|₁. The fixed-space class violates Z_n|_{P=0} = Z_1^n.
   - I therefore uphold a **merged-claim error**, not a legitimate alternative convention. Under any reading in which B and A_1 live on the cover, the −½Tr(G_1B) term is absent.
2. **Normalised cover.**
   - W_n = −½ ln det(I + g(n)M_n), with g(1) = 0 and g′(1) = −2. Only the order-g term contributes to ∂_n at n = 1, giving S_D = −Tr(G_1P).
   - Off-default test: a circulant inter-sheet coupling with zero partial trace, weighted (n−1)², and diagonal weights e^{a(n−1)}/n for a ∈ {0, 0.7, −1.3}.
   - The W_n identity holds at integer n = 2, 3, 4, and the Tr M_n continuation matches at n = 2, 3.
   - S_D = −Tr(GP) for every a, and W_n = 0 at P = 0.
   - Hidden premise: the k ≥ 2 terms g^k Tr(M_n^k) must continue regularly to n = 1 (see F4).
3. **Criteria.** The response is the trace pairing of B with X = G_1PG_1. X ∝ I gives P = μA_1²; X ∝ G_1 gives P = μA_1; X = 0 gives P = 0. P ↦ X is bijective, so there are N(N+1)/2 − 1 conditions. Correct.
4. **Branch support.**
   - With Π_cP = 0 and A_1 invertible, μA_1^k is branch-supported only if μ = 0. I checked this with **random non-coordinate projections** at N = 4, 7, 10 and every k.
   - For the class as written: Π_cA(I + λA) = 0 iff Π_c(I + λA) = 0 iff AΠ_c = −λ⁻¹Π_c. This uses symmetry of A and Π_c, and is correct.
   - A degenerate-eigenspace positive control fires.
   - **Counterexample to the Jacobi wording:** with Π_c the projector onto one eigenvector of a Jacobi matrix, a branch-supported family member exists (|Π_cP| ~ 1e−14). The Jacobi negative therefore holds only for supports spanned by **sites** (F2). Site supports are always coupled (checked).
5. **Variance.**
   - ∂_n² ln Tr e^{−nH} = Var_n(H). At n = 1 this is ≥ 0, with equality iff H is constant on supp ρ.
   - Off-default checks at d = 4 and 50 pass.
   - The cone term κ(1/n − n) gives S = Var = 2κ.
   - κ = A_GΛ²/(96π) per scalar component is consistent with L2826–2828 (2κ = A_GΛ²/(48π)).
6. **Other.**
   - Scout reading (iii) checked against ledger ## 247 and appH L2329–2331: the isotropic locus is the coincidence of the ordinary and G-trace conditions and has nothing to do with Y. The proposal's characterisation is correct (it is not in the payload).
   - Labels: `ass:EE` resolves. No new \label or \cite, so citecheck is not applicable.
   - CRLF, ASCII, no process language (kit guards). Exactly one closer.

**Not verified:** whether the true matrix-model cover takes the form 1_n⊗A + g(n)P̃_n with P̃_n independent of ε. This is a modelling premise and is stated as such.

## Findings
- **F1. Severity: major.**
  - **Location:** payload ¶1 sentence "The hyperplane … are statements about the class as written"; merged appH L3087 (and L2254–2272 by inheritance).
  - **Finding:** the error is upheld (M3, PRIOR-CLAIM-ERROR). The package records it only as an attribution ("the class as written"), about 700 lines before the source. That wording implies the class is a valid object computing something else. The merged L3087 text still asserts, without qualification, that "In this class δS_D = 0 is … a linearised block equation together with a contact term at the tip". That reading is the artefact.
  - **Required action:**
    - (a) Add an in-place correction at L3087: a replace_once at a unique anchor, verified with count 1 (snippet below).
    - (b) In the payload, state explicitly that the class as written is not normalised as a replica of Tr ρ_D^n, so its hyperplane, criterion Y and family are not conditions on δS_D (snippet below).
    - (c) Recertify, and recompute POST for both edits.
- **F2. Severity: minor.**
  - **Location:** payload ¶2, "every proper support at the tip is coupled to its complement".
  - **Finding:** this is false for non-coordinate supports; an eigenvector of the Jacobi matrix is an invariant subspace (my counterexample). The payload defines Π_b only as "the orthogonal projection onto the modes at the locus".
  - **Required action:** write "every proper support at the tip spanned by sites of the chain".
- **F3. Severity: minor.**
  - **Location:** payload ¶3, "the same follows from the modular flow being the rotation, which is not trivial on the wedge algebra".
  - **Finding:** this is stated unconditionally. The recorded flow (L3153, L3190–3194) rests on Bisognano–Wichmann for the free-field wedge and on Sewell's hypotheses, which are "not verified here". Its scope (L3206) uses ass:dictionary and ass:lorentzian.
  - **Required action:** "the same follows wherever the modular flow is the rotation, as in the paragraph on the Rényi trace of the constant-\(\Theta\) state under its premises, since the rotation is not trivial on the wedge algebra."
- **F4. Severity: minor.**
  - **Location:** payload ¶1, "exactly, whatever the dependence of \(\tilde P_n\) on \(n\)", and the closing scope sentence.
  - **Finding:** this holds only under the continuation of the replica insertion identity, with Tr((I⊗G_1)P̃_n)^k continued regularly to n = 1 for k ≥ 2. The scope sentence omits that premise.
  - **Required action:** add "the continuation in \(n\) of the paragraph on the replica insertion identity" to the scope list, or write "exactly, under that continuation, whatever…".
- **F5. Severity: minor (bookkeeping, not the manuscript).** Ledger blocks ## 246 and 247 record the criterion, family and shape fork as properties of the response. On acceptance the orchestrator should append an erratum, following the ## 246 erratum precedent.

## Scope of what is established
- **Proved, exact within a stated class:**
  - The merged fixed-space class differs from the n-copy-normalised replica by exactly ln Z_1, so it is mis-normalised.
  - The normalised response is ∂_εS_D = Tr(G_1BG_1P), the first variation of Tr(A⁻¹P). This holds under the replica continuation, with P independent of ε, at Gaussian order, first order in ε and finite N.
  - The corrected all-B criteria.
  - No nonzero branch-supported P meets any all-B criterion in the normalised class.
  - In the class as written, a branch-supported member exists iff Ran Π_c lies in one eigenspace of A_1. This fails for site supports of the Jacobi chains.
  - The variance identity.
- **Conditional:** non-scalar-ness of H_D^(0). It requires a faithful regulated density matrix carrying the flat-cone term, product over sectors, and the premises of the Bisognano–Wichmann flow for the second route. This discharges the item-251 premise only under those conditions.
- **Classification:** PROGRAMME-CONDITIONAL. Problem B remains **OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL**. No label change.
- **Derivation-first classification:** a consequential correction of the target object (M3), plus a conditional upstream sub-lemma that ledger ## 251 lead (1) asked for. It is not a breakthrough.
- **Bounded no-go, exact class:** Gaussian conical contact (H1), fixed-geometry replica with ε-independent P (H2), first order (H3), the all-B quantifier (H4), finite N with A_1 invertible (H5), P supported at the branch locus (H6).
- **Relaxations still open, ranked:**
  1. Drop H4: derive that on-shell fixed-volume deformations satisfy Tr(B G_1PG_1) = 0. In the Poisson limit this is G_A = G_T with m_T = 0. It is the most promising route, and its numerical computation is gated on nothing upstream.
  2. Drop H2: background-dependent tip data (Lewkowycz–Maldacena-type), with δP cancelling. It needs the second field or the edge sector noted at L2882–2896.
  3. Drop H1: non-Gaussian Schwinger–Dyson contact terms at the tip.
  4. Identify the fixed-volume class in fluctuation space. This is a constraint, with no positive yield on its own.
  5. Second order in ε or non-invertible A_1. Low priority (no-go-type).

## Recommended disposition
Revise. Apply F1–F4 and regenerate with the L3087 replace_once added to the generator: canonical kit replace, POST recomputed, new compile certificate. Run the 3(b) full scan in the ACCEPT round, merged with the 3(a) scan due at ordinal 168.

## Corrected snippet
No new physics or assumptions are added.

(F1a) The replace_once target occurs exactly once at appH L3087:

`\(2\operatorname{Tr}(G_1BG_1P)=\operatorname{Tr}(G_1B)\). In this class \(\delta S_D=0\) is a linear condition on the deformation, a linearised block equation together with a contact term at the tip, and not a consequence of any Schwinger--Dyson identity.`

Replace it with:

```latex
\(2\operatorname{Tr}(G_1BG_1P)=\operatorname{Tr}(G_1B)\). This class acts on the fluctuation space of \(n=1\) for every \(n\) and is therefore not normalised as a replica of \(\operatorname{Tr}\rho_D^n\): its term \(-\tfrac12\operatorname{Tr}(G_1B)\) is \(\partial_\varepsilon\ln Z_1\), and with \(n\) copies of the fluctuation space the response is \(\operatorname{Tr}(G_1BG_1P)\) alone, as in the paragraph on the normalisation of the conical-contact class in Section~\ref{sec:status-B}. In either form \(\delta S_D=0\) is a linear condition on the deformation and not a consequence of any Schwinger--Dyson identity.
```

(F1b) In the payload, replace "are statements about the class as written." with:

```latex
are statements about the class as written, which is not normalised as a replica of
\(\operatorname{Tr}\rho_D^n\); they are not conditions on \(\delta S_D\).
```

(F2) Replace "every proper support at the tip is coupled to its" with "every proper support at the tip spanned by sites of the chain is coupled to its".

(F3) and (F4): use the wording given in those findings.
