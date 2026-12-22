VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: M3 | FLAGS: PRIOR-CLAIM-ERROR | PROGRESS: improving | OPEN: 0/0

## Verdict
The round-2 mathematics and mechanics are correct, and r1 findings F1–F4 are resolved. One small required revision remains: L2254 still states the false identity, labelled ∂_εS_D, with no qualifier where it is stated. The only correction is about 100 lines later in E1. That is the same pattern r1 F1 rejected for L3087, so the in-place qualifier below must be added before ACCEPT.

## Source reading
**Coverage: full scan by certified 4-pass coverage, plus targeted reads.**
- Scan attestations: `C:\Users\redgi\Projects\namcg-lab@gpu\scratch\gk252\scan-attestation-{1,2,3,4}-of-4.md`. I read all four in full and treated their findings as inputs.
- All four passes ran on appH sha1 fc20cb3a…:
  - pass 1: L1–2440 (+2460);
  - pass 2: L2421–4920;
  - pass 3: L4881–7357;
  - pass 4: the other 29 files, 420,040 B.
- I checked the manifest myself: 30 files, 1,823,784 B, which equals appH (1,403,744 B) plus 420,040 B. There is no diff in `chapters/` or `bib/`.
- The live appH re-hashes to fc20cb3a… / 1,403,744 B, equal to PRE.

**My own targeted reads:**
- appH L2236–2272 and L2340–2370;
- L3076–3108, the SD paragraph and the measure-Jacobian paragraph;
- L2776–2781, the continuation premise;
- L3111–3117, where λ_m > 0 and the off-diagonal is −λ_mλ_{m+ℓ};
- the paragraph titles at L2818, L3089, L3110 and L3152.

No file was unreadable.

## Claim under review
Problem B (sec:status-B), verbatim: "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. The first-law identity is established, but the stationarity condition for the tensor block is not derived."

**Target:** δS_D = 0 on the fixed-volume tensor-block class, derived from the microscopic dynamics.

**The package claims C1–C7 of r2:**
- the mis-normalisation correction (M3);
- the normalised response Tr(G₁BG₁P);
- the corrected all-B criteria;
- the shape fork, resolved negatively;
- the variance identity, and the conditional non-scalar-ness of H_D^(0).

It does not claim δS_D = 0.

## Checks performed
**Reproduction pack (direct):**
- `verify252.py`: rc 0, "checks 202, controls 45, failures 0"; stdout sha1 9f797361…, identical to the pack.
- `verify252_r2.py`: rc 0, "checks 262, controls 51, failures 0"; stdout sha1 ac42137b…, identical to the pack.
  - The first 255 lines are byte-identical to the r1 output.
  - The T9 eigenvector and site-support lines and the cut-chain and rank-1 controls all fire.
- `payload_kit.py selftest`: PASS, 23 controls.
- `gen_payload_252_r2.py`: rc 0, and its output is byte-identical to `gen_output_r2.txt`.
  - 48 CTRL lines, including backslash survival for E1 and E2 and the F1a/F1b/F2/F3/F4 mutation controls.
  - E1 anchor unique at PRE L2370; E2 old bytes count 1 at L3087.
  - INS bfe536d2… / 5,883 B / 76 CRLF; OLD 255 B; NEW 641 B.
  - POST b8cb58d9… / 1,410,013 B; the two edits commute.

**Independent POST check (my own script):**
- I rebuilt POST as PRE with the INS bytes spliced in before the anchor, followed by a single replace of OLD with NEW. The result equals the pack POST byte for byte.
- Anchor count 1; OLD count 1; NEW absent in PRE. Each edit is therefore counted once.
- Line endings: 0 bare LF and 0 bare CR in POST. INS ends in CRLF, and the blank-line join before the anchor is preserved.
- Content: ASCII only, no `\label`, no `\cite`. The only `\ref`s are two to `ass:EE`, which resolves.

**Certificate (out of repo):**
- rc [0,0,0,0]; 0 undefined citations, 0 undefined references, 0 multiply defined.
- Overfull hbox: 0 total, 0 above 2pt.
- 593 pages; probes 1/1/1/2.
- Trailing-space control fired; CERT PASS.
- Working tree unchanged afterwards.

**Independent re-derivation** (`C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\gk252r2.py`, 0 failures):
- At N = 3, 5, 8, with an off-default n-copy continuation (weights e^{0.7(n−1)}/n):
  - S_D(merged) = S_D(normalised) + ln Z₁, and S_D(normalised) = −Tr(G₁P);
  - ∂_εS_D(merged) = Tr(GBGP) − ½Tr(GB), and ∂_εS_D(normalised) = Tr(GBGP);
  - ∂_ε ln Z₁ = −½Tr(G₁B), which is the E2 clause.
- The criteria:
  - P = μA₁² is annihilated by every traceless B;
  - P = μA₁ is annihilated by every B with Tr(G₁B) = 0;
  - the family ½A₁(I + λA₁) gives Y = λI.
- The variance identity holds at d = 4 and d = 30.
- By hand:
  - Π_cP = ½Π_c(I + λA)A, so Π_cP = 0 iff the range of Π_c lies in the (−1/λ)-eigenspace of A₁, using the symmetry of A₁ and Π_c.
  - With λ_m > 0 the path graph is connected, so every proper site support is coupled to its complement.
  - μA₁^k with A₁ invertible is never branch-supported unless μ = 0.
  - κ(1/n − n) contributes 2κ to both the variance and S_D.

**r1 findings, each re-verified:**
- **F1a: resolved.** E2 replaces the artefact sentence in place, and the qualification immediately follows the display.
- **F1b: resolved**, with my snippet used verbatim.
- **F2: resolved.** The text now says "spanned by sites of the chain", and T9 adds the eigenvector counterexample with teeth.
- **F3: resolved**, verbatim.
- **F4: resolved.** One precision note:
  - "Regular at n = 1 term by term in 1/n − n" specifies how the existing continuation premise (L2779–2780) is taken. It is not literally implied by that premise, since a continuation from integer n is not unique term by term.
  - The payload states it explicitly as a proviso, both in the exactness clause and in the scope list, so nothing is hidden.
  - The proposal's description of it as "no new assumption" is slightly generous, but no manuscript change is needed.
- **F5:** still pending. It is orchestrator bookkeeping.

**The two deliberate departures from my snippet:**
- **D5, accepted.** L3087 lies inside sec:status-B (L2199–3536), so `Section~\ref{sec:status-B}` would point to the section the reader is already in. The paragraph-name reference matches the actual title, and "above" is correct because E1 sits at POST L2370 and E2 at L3163.
- **D6, accepted.** It is more accurate than my "In either form": once corrected, the class as written does not compute δS_D, and the named equation Tr(B G₁PG₁) = 0 is checkable against E1.

**Not verified:** the modelling premise that the true matrix cover has the form 𝟙_n⊗A + g(n)P̃_n with P̃_n independent of ε. It is stated as a premise.

## Findings
**Adjudication of the scan findings that bear on item 252:**
- **Pass 1 F1** (L2254–2272, heading L2236): **partly upheld; fix required (minor, required).**
  - L2254 asserts "the response ∂_εS_D = Tr(G₁BG₁P) − ½Tr(G₁B)" and derives Y and the family as conditions for "the response then vanishes".
  - E1's F1b sentence does retract Y and the family by name, but about 100 lines later, and nothing at L2254 points to it. r1 F1 already rejected correction at a distance for L3087, so the same standard applies here.
  - The heading L2236 ("an exact criterion") needs no change. The exact criterion is δS_D = 0 ⇔ δ⟨H_D^(0)⟩ = 0 together with the scalar test (L2237–2252), which remains correct.
- **Pass 1 F2** (L2355–2361): **covered; no manuscript edit.**
  - "the solution set of the all-B criterion" is true of the criterion Y = λI.
  - E1 begins directly after the L2368 closer and names "the criterion Y = λI and the family P = ½A₁(I + λA₁) recorded above". That referent unambiguously reaches L2358–2360.
  - Bookkeeping only: the proposal's stale-passage list should include L2355–2361.
- **Pass 2 F1** (display L3085, clause L3087): **covered by E2; no edit.**
  - E2's sentence follows the hyperplane clause directly, in the same paragraph. It identifies the −½Tr(G₁B) term as ∂_ε ln Z₁ and gives the normalised response.
  - The display is exact for the replica formula applied to the class as defined.
  - Pass 2's own check confirms that consequence (ii) ("loop equations do not imply stationarity") still holds in the normalised class.
- **Pass 2 F2** (L3096–3100): **not required.**
  - "c_n = −½Tr(G_nB) returns the formula of that paragraph" is correct, and that paragraph now carries its own correction.
  - The general statements at L3090–3092 (∂_εS_D = c₁ − ∂_nc_n, and the departure of c_n from nc₁) are correct. In the merged class at P = 0, c_n − nc₁ = (1 − n)c₁, which is exactly the artefact.
  - An optional parenthetical is given in the snippet section.

**Findings for this round:**
- **N1. Severity: minor (required).**
  - **Location:** appH L2253–2255 (POST L2253–2255).
  - **Finding:** the uncorrected identity is labelled ∂_εS_D and given with no qualifier at its first occurrence in the section.
  - **Required action:** a `replace_once` of the unique string `Schwinger--Dyson insertion, pairing the response` + CRLF (count 1 in both PRE and POST) with the snippet below. Then:
    - add it as a third edit in the generator, with a count-1 assertion and a mutation control;
    - recompute POST (+ the delta for the new bytes);
    - re-run the certificate (Overfull 0 above 2pt).
- **N2. Severity: minor (bookkeeping, no text).** Add L2355–2361 to the stale-passage list as "covered by E1". Recording F5 (the ledger erratum to ## 246 and ## 247) remains the orchestrator's job on acceptance.
- **N3. Severity: minor (optional, not required).** Three style points:
  - E1's paragraph-name references to later paragraphs (SD insertion, replica cone coefficient, replica insertion identity, replica built from the matrix algebra, Rényi trace) lack "below". This is the same class as pass 1 F5, and the existing appH convention is mixed.
  - E1's closer repeats the identical closer of L2368 on consecutive paragraphs. That is the existing per-paragraph convention (pass 1 F15).
  - Neither point blocks this item.

## Scope of what is established
**Proved (exact within the stated class):**
- The merged fixed-space class equals the n-copy normalised replica plus ln Z₁, so it is mis-normalised. This is a PRIOR-CLAIM-ERROR, corrected in place at L3087 by E2.
- The normalised response is ∂_εS_D = Tr(G₁BG₁P). This holds under the continuation proviso (regular term by term), with P independent of ε, at Gaussian order, first order in ε and finite N.
- The corrected all-B criteria are μA₁², μA₁ and 0.
- In the normalised class, no nonzero branch-supported P meets any of them.
- In the class as written, a branch-supported family member exists iff the range of Π_c lies in one eigenspace of A₁. It exists for eigenvector supports and fails for site supports of the Jacobi chains.
- The variance identity.

**Conditional:**
- Non-scalar-ness of H_D^(0). It requires a faithful regulated density matrix carrying the flat-cone term and a product over sectors, or else the BW/Sewell premises of the L3152 paragraph.

**Classification:**
- The package is PROGRAMME-CONDITIONAL.
- Problem B remains OPEN, CRITICAL PATH, PROGRAMME CONDITIONAL. No label change.
- This is not a breakthrough.

**Bounded no-go hypotheses:** H1 (Gaussian contact), H2 (fixed geometry, ε-independent P), H3 (first order), H4 (all-B quantifier), H5 (finite N, A₁ invertible) and H6 (branch support).

**Ranked open relaxations** (unchanged from r1):
1. Drop H4: derive Tr(B G₁PG₁) = 0 for on-shell fixed-volume deformations. In the Poisson limit this is G_A = G_T with m_T = 0, and it is ungated.
2. Drop H2: Lewkowycz–Maldacena-type tip data, with δP cancelling via the second field or the edge sector (L2882–2896).
3. Drop H1: non-Gaussian SD contact terms.
4. Identify the fixed-volume class in fluctuation space.
5. Second order in ε, or non-invertible A₁.

## Other scan findings: PRIOR-CLAIM-ERROR candidates for follow-up (not verdicted here)
These are candidates for separate proposals only; I did not review them.
- **Pass 4 F1 (ch07 eq:FP-gauge invariance and residual count; appH L5634–5636 relies on it).** Strongest candidate. Note: standard Fierz–Pauli is invariant under all linearised diffeomorphisms, so the "−½η∂·ξ" form suggests a nonstandard variable, and that should be checked first.
- **Pass 4 F2:** the order bookkeeping in ch07 Lemma `lem:point`, and the u-direction gap.
- **Pass 4 F3:** ch12 Theorem `thm:Leff` is stated unconditionally against its own Remark. This is a tier issue, and the "CLOSED CONDITIONALLY" question is for the author.
- **Pass 4 F5** (ch05 ψ = (v/2)ηh normalisation) and **pass 4 F6** (ch10 spurious v⁻¹).
- **Pass 2 F3:** L2616–2623 generic divergence against the convergent constant-τ case at L2707–2720.
- **Pass 3 F6** (L6529: ratio versus excess) and **pass 3 F9** (L7236 kinetic constant). Both are minor, and their conclusions are unaffected.
- **Pass 1 F10** (S₃ "second-order part"), plus the known product-rule item at L1514, which is already pending with the author.

Citation hygiene (pass 4 F8) is a rule-7 matter, not a PRIOR-CLAIM. The H priority-qualifier mismatch (pass 3 F5) is label text and goes to the author.

## Recommended disposition
Revise once more, adding only N1 as a third `replace_once`. Keep E1 and E2 byte-identical. Ship a regenerated POST with an independent recount and a new certificate. On the revised round the gatekeeper needs to check only N1's bytes, POST and the certificate. The full-scan obligation 3(b)+3(a) is discharged by this cycle's certified 4-pass coverage, provided PRE is unchanged.

## Corrected snippet
No new physics or assumptions are added.

**N1 (required).** Replace the unique line (count 1 in PRE and POST):
```latex
Schwinger--Dyson insertion, pairing the response
```
with:
```latex
Schwinger--Dyson insertion below, as written there and therefore not normalised as a replica
of \(\operatorname{Tr}\rho_D^n\) (see the paragraph on the normalisation of the conical-contact
class below), pairing the response
```
Line endings must be CRLF. Re-run the certificate for the right margin.

**Optional (pass 2 F2, not required).** At L3100, after "returns the formula of that paragraph", add: "for the class as written; with \(n\) copies of the fluctuation space it is \(\operatorname{Tr}(G_1BG_1P)\)".
