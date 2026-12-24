VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: PRIOR-CLAIM-ERROR | PROGRESS: flat | OPEN: 0/0

## Verdict
N1 is applied word for word and every mechanical check passes. The ordinal-187 full scan is still valid, because all 31 hashes still match. One finding from the scan touches this payload and needs a fix before integration (N2, minor). The payload says the ξ-term piece comes from "the stress taken from the induced action", but it does not name the stress-sign convention. The normalisation paragraph (appH L4249) records that this sign decides whether the required condition is G_T = G_A or G_T = −G_A. The payload's pairing with the coefficient Δ holds only under one of those two signs. Every other scan finding is either acceptable as it stands or routed.

## Source reading
- **Coverage:** a literal full scan of the manifest at ordinal 187, done in 5 passes. The attestations are `C:\Users\redgi\Projects\namcg-lab@gpu\scratch\gk273\scan-attestation-{1..5}-of-5.md`, checked against `C:\Users\redgi\Projects\namcg-lab@gpu\scratch\gk273\manifest-sha1.txt`.
- **Re-hash now:** all 31 manifest entries (SHA-1 and size) give `OK 31` and `CHANGED 0`. The tree is still the tree that was scanned.
- **Manifest completeness:** the manifest holds 30 `.tex` files, which is every `.tex` file in `chapters/` (there are no subfolders), plus `bib/namcg.bib`.
- **What the passes cover:**
  - appH L1–2220, L2190–4420, L4390–6620 and L6590–8755. These ranges are consecutive and overlap, and they cover all 8,755 lines. Each pass checked its hash before and after reading.
  - Pass 5 covers the 29 non-appH `.tex` files, each read in full.
  - The bib was checked by hash and grep only. It is not a `chapters/**/*.tex` file.
- **My own targeted reads this round:**
  - review-r2, proposal-r3 and payload_src_r3.
  - appH L3663–3766, L4246–4277 and L4380–4441.
  - The L7577 gap sentence and L1335–1340 / L1544.
  - ch06 L228–240 and appB L136–143.
  - Solodukhin v4 §7.1 (saved text `scratch/gk273/solo.txt`, L545–613).
- **Unreadable files:** none.

## Claim under review
- The claim is unchanged from r1/r2:
  - (I1) and (I2) hold exactly and off shell.
  - The induced density takes the c_T/b/V·J form.
  - Δ = n_D − 4.
  - The defect splits into a shared term and a remainder.
  - An entropy term of coefficient Δ cancels the defect iff c_T = 0.
  - The compensator can be rewritten as an entropy term plus a ξ-term.
- **Problem B** (appH L2203–2205): "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. The first-law identity is established, but the stationarity condition for the tensor block is not derived."
- **ch17 L123:** "CRITICAL PATH; OPEN." The two sources agree.
- **Critical-path set:** A, B, C, D1, E, F, G-derived, N.

## Checks performed
**Protocol 5, round 3:**
- **N1 is verbatim.**
  - The OLD text `` `area coefficient \(\Delta\), the gap of the normalisation paragraph,` `` occurs in review-r2.md exactly as I wrote it, and so does the NEW fenced text.
  - `payload_r2_crlf.replace(OLD, NEW) == payload_r3_crlf` gives True. The same check on the LF sources also gives True.
  - So nothing else changed (+6 B).
- **Pinned inputs:**
  - review-r2 `da459051…` / 8,785 B.
  - make_payload_r3 `6c5b2de0…`.
  - payload_src_r2 `dd0cb9a7…`.
- **Generator:** `make_payload_r3.py` returns rc 0. Its output is byte-identical to the saved `make_payload_r3_out.txt`, with 39 `CTRL-FIRED`/`BCTRL-FIRED` lines and `EXPECTED … MATCH`.
- **Kit selftest:** PASS, with 23 controls.
- **POSTs, recomputed independently:**
  - PRE appH `79a3a97e…` / 1,529,941 B. The anchor occurs once and is preceded by a CRLF blank line.
  - INS `d4e532f2cf8b2e4c7b79c34e1be4b84ce286f646` / 8,001 B / 88 CRLF. It has no lone LF or CR, is all ASCII, has no tabs and no trailing spaces, and ends with a blank line.
  - appH POST `b8034580b48f43afe5fdee035b73a266c43ad83a` / 1,537,942 B, equal to `appH-spliced-r3.tex`.
  - bib POST (bib + CRLF + entry) `2773ecfe179dcf7de3884ed17a9f6cba53962bec` / 45,195 B. The key is absent from the PRE bib.
  - All values match the dispatch.
- **Certificate:** my own out-of-repo run gives CERT PASS.
  - rc [0,0,0,0], 629 pages.
  - 0 undefined, 0 multiply defined, 0 bibtex warnings.
  - Overfull: 0 in total, maximum 0.000pt.
  - All 5 probes hit, including "minus the gap of the normalisation" = 1, and the diff-check control fired.
- **citecheck:** `Solodukhin2015contact VERIFIED doi ok; arxiv ok`.
- **Mathematics of N1:** the gap is c_A − c_T = 4 − n_D = −Δ (L4263, L4381). So "Δ, minus the gap" is correct. At n_D = 0, Δ = −4 and the gap is +4, which is 2Λ²/π (L4251).

**Solodukhin support (pass-5 O2), restated from my r1 reading and re-read now:**
- §7.1 defines the "entanglement entropy" by a prescription: compute Z(α) with an unspecified potential, then substitute V = X^(s) at the end. That prescription "completely ignore[s] the singular term … due to the singularity in the Riemann tensor".
- The result (7.12) counts only physical degrees of freedom.
- §7.1 ends: "due to the contact terms one can not in general write entanglement entropy (7.12) in the form (7.14)".
- So the contact term is absent from the entanglement entropy as that paper defines it. The F4 wording "absent from the entanglement entropy as defined there" is supported.

**PRIOR-CLAIM-ERROR (scan pass 1, F4), verified by me:** at appH L1544 the multiplier is printed as g((1+q)u) − g(qu) = u₁²(1+2q₁). Here q and u are complex (L1337: "read as a complex number"), so ((1+q)u)₁ = u₁ + q₁u₁ − q₂u₂. The correct difference is therefore u₁²(1+2q₁) − 2q₂u₁u₂.
- The printed equality is wrong in general.
- The conclusion 𝒴⁻¹ad_{M_g}𝒴 ≠ M_g⊗1 still holds.
- Severity: minor (record-level).
- This is not caused by item 273 and does not block it. It is routed to the author.

## Findings
**N2 (minor, required).**
- **Location:** payload source line 74, Identification: "with the stress taken from the induced action, a term of the form of the ξ-term … with c_TΛ²𝔖/16π² in the place of the stress".
- **Finding** (scan pass 2, F3, which I confirm on the substance):
  - c_TΛ²𝔖/16π² equals 𝔖/(8πG_T), because 1/G_T = c_TΛ²/2π.
  - That is the response of the induced action only under the sign that the field equation of the block assigns to its sources. This is the convention adopted at L4249, under which the requirement is G_T = G_A.
  - Under the sign of eq:T-def, L4249 records the response −G^(1)/(8πG_T) and the requirement G_T = −G_A.
  - The compensator −c_A δA is fixed. If the induced stress enters as +c_T δA, the entropy term that pairs with it has coefficient −(c_A + c_T), not Δ.
  - So "entropy term Δ + ξ-term with the stress taken from the induced action" depends on a convention that the book elsewhere treats as decisive.
  - The payload's scope sentence excludes only "the Lorentzian sign", which is the separate Euclidean–Lorentzian sign of L3679–3680.
- **Reason:** without the convention, a reader can conclude that the book's own induced-action stress structurally supplies term (b). L4249 says that under eq:T-def it has the opposite sign. That would be newly misleading.
- **Required action:** apply the corrected snippet below, verbatim. Then regenerate and re-run the certificate.
- **Expected r4 values** (computed in memory by me):

| Item | SHA-1 | Size |
|---|---|---|
| INS | `0f3872046591f8a26b2dfd49eff6e2938d56ee04` | 8,115 B, 89 CRLF |
| appH POST | `163a735e3a604543311711d5e061d22176ccdb0b` | 1,538,056 B |
| bib POST | `2773ecfe…` | unchanged |

  The longest source line is 175 characters, which the certificate must confirm reflows cleanly.

**Adjudication of the other scan findings that touch this payload (none required):**
- **Pass-2 F2: the uniqueness sentence against L4404/L4438. Acceptable.**
  - The sentence is scoped to "a presentation by R_G, |V|², divergences and multiples of V·J".
  - The r-shifts of L4400 use S² and q², and the r = −1 of L4438 uses ∇ϑ. Both are outside that class.
  - The payload's own sentence "Other presentations move parts of Δ between the charge on Σ and the remainder, as recorded in the paragraphs on the order Λ² and on Moser variables" states that this is not a selection.
  - L4404's "selected only by the match" stays true: choosing the presentation class is itself a choice and is not fixed by the density.
- **Pass-2 F4: the Δ symbol clashes with the Laplace–Beltrami Δ of L3724–3749. Acceptable.**
  - The payload defines Δ at its first use ("Write c_T = c_A + Δ"), and inside the payload Δ is only ever a constant.
  - The payload uses Box_G, never Δ, for the Laplacian.
  - The appendix already overloads Δ (Δ_L, Δ_M, Δ_n, Laplace–Beltrami).
  - Routed as an optional notation harmonisation (R-g).
- **Pass-4 F4: "4 − n_D … the gap of the normalisation paragraph" against L7577's "gap 4κ_X". Acceptable.**
  - The payload follows existing usage. L4380's heading names "the gap of the normalisation paragraph", and its body (L4381) gives c_A − c_T = 4 − n_D, citing "the paragraphs on the normalisation and on fermionic content".
  - The payload also cites "the paragraph on the order Λ²", which carries 4 − n_D.
  - The payload states Δ = −4κ_X − n_D explicitly, so L7577's 4κ_X (the ρ²X part) is recoverable from it.
  - The inconsistent naming between L4380 and L7577 predates this payload and is routed (R-h).
- **Pass-2/3 F1: Moser L4436 "numerical" and L4404 "selected only by the match". Routed, not bundled.**
  - L4436's "(numerical, not proved)" applies to the ϑ-relation, which stays numerical. The X-relation there is stated as a consequence "on those jets" and is not called unproved.
  - The payload states that the relation was "recorded numerically in the paragraph on Moser variables below", so the forward link already exists.
  - Nothing becomes false or misleading.
  - Bundling would turn a pure insertion into an edit of merged text, and that edit would need its own proposal text and review. Routed as (R-d).
- **Pass-5 F1: ch06 L232–235 and appB L139–141 forward promise. Not caused by this payload.**
  - c_A ≠ c_T was already recorded at L4251 and L4381 before item 273, and both passages already say the identification is "not justified" and only "a name".
  - The payload adds no new mismatch. Routed (R-i).
- **Pass-5 O2: Solodukhin. Supported** (see Checks).

## Scope of what is established
This is unchanged from r1/r2:
- **DERIVED:** (I1) and (I2), exact, for every closed nondegenerate ω, in the Poisson limit.
- **PROGRAMME-CONDITIONAL:** the density form, the uniqueness of c_T within the class, Δ = n_D − 4, the split, "cancels iff c_T = 0", and the (a)+(b) rewriting. For the (b) pairing, this is now explicitly under the field-equation stress sign.
  - For n_D > 0, including (6,2), these also rest on the Dirac extension of the item-257 expansion, which is not derived.
- **Not supplied:** neither the entropy term nor the ξ-term.
- **Problem B remains OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL.** No label change. Milestone: none.

**Ranked avenues (unchanged):**
1. Dirac extension of the item-257 bounded-region expansion.
2. The (6,2) entropy term of coefficient −1 after the Gauss edge.
3. H4: the Iyer–Wald identity of the (I2) density.
4. Replica selection.
5. Orientation-dependent or non-pointwise densities.
6. Lorentzian sign.

**Routed list (pre-existing scan findings; no action here):**
- **(R-d)** Optional back-pointer at Moser L4436 / L4404.
- **(R-e)** L4400 "vanishes on every such mode": pointwise wording.
- **(R-g)** Δ notation harmonisation near L3715–3766.
- **(R-h)** "Gap of the normalisation paragraph" names 4 − n_D at L4380/4381 and 4κ_X at L7577.
- **(R-i)** ch06 L232–235 and appB L139–141 forward promise to match to G_eff: point to sec:status-B.
- **appH L1544 multiplier** (PRIOR-CLAIM-ERROR, minor): correct to `u_1^2(1+2\mathsf q_1)-2\mathsf q_2u_1u_2`.
- **appH L1514–1519** Sym^n defect, correct only at n = 2. Carried; recorded as MAJOR; AUTHOR-DECISION.
- **appH L893:** the Problem A closer drops "for the matrix-derived label".
- **appH L1710/L1726:** upright n.
- **appH L1716:** the crosswise "identify" disclaimer.
- **Hard-coded chapter numbers:**
  - appH L2196–2197, L5030, L5045, L5181, L7775, L8094.
  - ch17 (pass-5 F4 list), ch06 L234, appA.
- **appH per-ray status hygiene:**
  - L3975–3977 and L4127–4150 have no scoped status sentence.
  - L4005 says "add no closure" without a status line.
  - L4021, L4033 and L4058 say "which remains open" without PROGRAMME CONDITIONAL.
  - Phrasing varies between "stays open" and "remains open".
- **appH L6315/L6328:** stale "preceding paragraph" pointers; four blank lines at L6311–6314.
- **R7, carried (author only):** the G label wording (ch17 L475 vs appH L7770/L7781) and the H qualifier (ch17 L521 vs appH L7981).
- **ch08 L219–232, ch17 L403, ch16 L310:** a content-independent A cannot represent the Λ² coefficient.
- **ch02 L500–504:** the "bosonic" scope note against the appH Dirac analysis.
- **gk267 F4–F6, still present:**
  - ch06 L106 R/3 should be R/6.
  - "Exact only for free fields" at ch06 L149, ch06 L169–170, appB L147 and ch02 L443.
  - appG L5–6 and L46–48: "equilibrium condition".
- **Carried C1–C14** at the lines in pass 5 (d).

## Recommended disposition
Revise in r4 with N2 only, applied verbatim from the snippet below. Then:
1. Regenerate the payload.
2. Assert INS `0f387204…` / 8,115 B and appH POST `163a735e…` / 1,538,056 B; the bib is unchanged.
3. Re-run the certificate.

The ordinal-187 full scan carries over to r4 if the 31 manifest hashes are unchanged, because N2 only adds words that cite L4249. There are no integrator instructions, because the verdict is not ACCEPT.

## Corrected snippet
No new physics; the added clause names the convention already adopted at L4249. Replace
`and, for \(c_T\neq0\), with the stress taken from the induced action, a term of the form of the \(\xi\)-term of Equation~\eqref{eq:first-law} with`
with
```latex
and, for \(c_T\neq0\), with the stress taken from the induced action and with the sign that the field equation of the block
assigns to its sources, as in the normalisation paragraph, a term of the form of the \(\xi\)-term of Equation~\eqref{eq:first-law} with
```

Files:
- C:\Users\redgi\Projects\namcg-lab@gpu\proposals\273-b-adler-zee-defect-split\proposal-r3.md
- C:\Users\redgi\Projects\namcg-lab@gpu\proposals\273-b-adler-zee-defect-split\payload_src_r3.tex
- C:\Users\redgi\Projects\namcg-lab@gpu\scratch\gk273\manifest-sha1.txt
- C:\Users\redgi\Projects\namcg-lab@gpu\scratch\gk273\scan-attestation-1-of-5.md through scan-attestation-5-of-5.md
- C:\Users\redgi\Projects\namcg-lab@gpu\chapters\appH-microscopic-proofs.tex (L4249, L3679–3680, L4380–4404, L4436, L7577, L1544)
