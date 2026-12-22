VERDICT: ACCEPT | MILESTONE: none | FLAGS: none | PROGRESS: improving | OPEN: 0/0

## Verdict
The r2 payload makes exactly the corrections r1 asked for (F1–F4), word for word, and nothing else. The narrowed selection claim follows from its premises, I re-ran every check and recomputed both POST files myself, and both match. No required revision remains.

## Source reading
This was a digest-plus-targeted-reads review, not a full scan.
- **Tree unchanged since r1.** I re-hashed both files at their PRE values: `chapters/appH-microscopic-proofs.tex` is a373d096cac373a8f8bcaadccb796261187f07da (1,494,580 B) and `bib/namcg.bib` is 4f0008831b07f7c1277f0dd8a5c8a44b17698ada (44,044 B). These hashes are raw sha1sum values, not git blob ids. The tree is dirty only because items 252–262 are accepted and awaiting the author's commit.
- **Re-read for this round:** review-r1.md and proposal-r2.md in full, the payload_src r1→r2 diff, and appH PRE L3378–3392 (the end of item 262 and the anchor).
- **Scan triggers:**
  - 3(a) does not apply: ordinal 178 is not a 5th integrated item.
  - 3(b) does not apply: there is no milestone.
  - 3(c) does not apply: this is a pure insertion that changes no definition, assumption, scope or status passage. The existing single-side definitions at L4235, L4497 and L4547 stay definitional and true.
- No files were unreadable.

## Claim under review
The claim is the r1 first-order transition-matrix lemma, with its imaginary part and the three genuine states, now with a narrowed selection:
- **General case.** Every R-covariant assignment whose first-order data are fixed-weight combinations of the readings, with weights depending on neither c nor D, has the τ_D data (Ω = 0).
- **D-dependent weights.** The same holds only on regions with RD = D, such as balls about p.
- **Consequence.** The single-side data are excluded on balls about p, using item 259's term with its constant proper-time limits.
- **Beyond first order.** τ_D is not shown to be positive; a two-mode transition matrix of this kind is not positive.

Target: Problem B. appH L2202 reads "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL." The missing step is δS_D = 0 for fixed-volume variations, derived from the microscopic dynamics. The ch17 criterion requires that ass:EE no longer be an assumption, that the variations include the non-conformal tensor block, and that the derivation not use ass:dictionary.

## Checks performed
**Diff r1→r2 (direct).**
- `diff payload_src_r1.tex payload_src_r2.tex` shows hunks only at r1 lines 56–59, 61–63 and 68–71.
- The F1+F2 snippet, the RD = D sentence, F3 and F4 each appear verbatim and in the requested positions. "The difference" is moved to its own line, which is harmless reflow.
- `b>0` is a literal `>` in the source, the CRLF payload and review-r1.md. Neither file contains `&gt;`, `&lt;` or `&amp;`.
- `\tfrac12q` replaces `\tfrac12s`, and the generator's ws-withdrawn-r1 control fires on the old form.

**Proposal wording.** Result items 3–4, the claim table and the do-not-assert list all match F1.

**Mathematics re-derived.**
- **The RD = D clause.** The orbit is {(c,D), (Rc,D)}. D-dependent weights coincide at both points, and c-independence holds by hypothesis. From the transport relations F_{r,−}[Rc,RD] = F_{r,+}[c,D], F_τ[Rc,RD] = F_τ[c,D] and F_{r,−} + F_{r,+} = 2F_τ, it follows that Ω[Rc,D] = −Ω[c,D]. Covariance gives Ω[Rc,D] = Ω[c,D], so Ω = 0.
- **Balls about p are R-symmetric.** R maps J₁ to 2p¹ − J₁ and fixes J₃ and J₄, and 1_D depends on (J₁, J₃, J₄).
- **F2.** "Fails for a fixed choice of one half-space" is correct. That assignment would need F_{r,−}[Rc,RD] = F_{r,+}[c,D] to equal F_{r,−}[c,D], which item 259's nonzero odd term contradicts.
- **F4 kernel.** The kernel algebra is unchanged from r1, where I re-derived it: q = a − β²/2d and b = β²/2d > 0.

**Generator.** `gen_payload_263_r2.py` exited with rc=0, and its output is byte-identical to `gen_output_r2.txt`. It reports:
- quote-check 4/4 against review-r1.md, with the QCTRL control fired;
- 6 BCTRL, 23 CTRL and 12 XCTRL controls fired;
- labels, Status, Priority and Completion counts unchanged at 17/11/11/11.

**Kit selftest.** PASS, with 23 controls fired.

**My own POST recomputation** (a separate Python script, not the generator):
- **INS:** 797b958899caf60f7df3cf4b5e3595a1bbd65807, 8,874 B, 95 CRLF, 0 bare LF, ASCII only, no BOM. It equals `payload_r2_crlf.tex`.
- **Anchor:** occurs once, at PRE L3386, preceded by `\r\n\r\n`.
- **appH POST:** f06410d59e7a2ee322bcc07f466f1604a77b7076, 1,503,454 B, equal to `appH-spliced-r2.tex`.
- **bib insert:** 7f62faa3e74343ba4a0eeb8daf5fa2362379b856 (405 B). The key is absent from the live bib.
- **bib POST:** PRE + CRLF + insert = 750790b3ac8285856d8625a875338139dc0f3a64, 44,451 B, equal to `namcg-spliced-r2.bib`.
- The md latex block equals `payload_src_r2.tex`.

**Citations.** `citecheck` on `namcg-spliced-r2.bib` returns Mollabashi2021 VERIFIED (doi ok; arxiv ok). In r1 I read the paper's body and confirmed it supports the attributions; the cited passages are unchanged.

**Compile certificate.** I re-ran it out of repo with both spliced files and got CERT PASS:
- rc = [0, 0, 0, 0];
- 0 undefined, 0 multiply defined, 0 bibtex warnings;
- Overfull 0 (max 0.000 pt), 619 pages;
- probe 1;
- diff-check control FIRED.

The live tree was unchanged afterwards. Three source lines are longer than 120 characters (the title, L32 and L65), but they have no typeset effect.

**Hygiene.**
- One scoped status sentence: "Problem~B remains open and PROGRAMME CONDITIONAL." It is the same closing form as item 262's paragraph, following the appH convention that each paragraph closes with one scoped status sentence.
- No `\label`, no `Status:` line, no closure claim, no process language.

**Not independently verified:** the scout leads 2106.03118, 2209.07308 and 2210.09457. None of them is cited.

## Findings
- **F1 (major): resolved.** The weights are now restricted to depend on neither c nor D, and the RD = D sentence is added. Both are verbatim.
- **F2 (minor): resolved.** The text now reads "defined by a rule invariant under R". The domain is (c,D).
- **F3 (minor): resolved.** The constant proper-time limits qualifier is present.
- **F4 (minor): resolved.** The text now reads "not shown … need not be one", with "the kernel of the transition matrix", q renamed, and a literal `b>0`.
- **F5 (record only): unchanged and acceptable.**
- **New findings: none.**

## Scope of what is established
**Established identities:**
- Lemma 1 (finite-dimensional, exact at first order, including the imaginary part).
- The superposition and the mixture carry the mean.
- Two-mode non-positivity, for a toy transition matrix only.

**Derived within the class (PROGRAMME CONDITIONAL):**
- Reality on the Euclidean section.
- The c_even identification in the scalar sectors.
- R as a Weyl-algebra automorphism and a symmetry of the constant-block action, together with the transport relations.
- Ω = 0 for covariant assignments with weights independent of c and D, and for D-dependent weights on regions with RD = D.
- Exclusion of the single-side data on balls about p, given item 259's term with its constant limits.

**Inputs and conditions:**
- Covariance is a condition; it is not derived.
- The connection-sector density-matrix status rests on the L4547 OS input.
- The region and slice readings use ass:emergent-op and ass:lorentzian.

**Status.** Problem B remains OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. There is no label change and no milestone (M1, M2 and M3 do not apply, as in r1), and this is not a breakthrough.

**Open relaxations, ranked as in r1:**
1. Derive covariance or uniqueness of the vacuum assignment from the matrix measure.
2. Transfer the result to radial blocks and the wedge using R_π about Σ (L4499).
3. Identify which covariant state is the ass:EE state at second order.
4. Classify covariant D-dependent rules on regions with RD ≠ D. This is low priority.
5. The Lorentzian past-prepared reading, which is gated on Problem E.

## Recommended disposition
Integrate as-is. Both files are to be modified with byte-exact copies, and the integrator runs alone.

1. **`chapters/appH-microscopic-proofs.tex`**
   - **Check PRE:** sha1 a373d096cac373a8f8bcaadccb796261187f07da, 1,494,580 B. Abort if it differs.
   - **Anchor:** `\paragraph{The interface-deformed cone operator (model classification; not closure).}` must occur exactly once (PRE L3386).
   - **Insertion:** put the exact bytes of `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\263-b-reading-selection\payload_r2_crlf.tex` (sha1 797b958899caf60f7df3cf4b5e3595a1bbd65807, 8,874 B, 95 CRLF) immediately before the anchor, i.e. `replace(anchor, payload + anchor)`. Add nothing and remove nothing.
   - **Expected POST:** sha1 f06410d59e7a2ee322bcc07f466f1604a77b7076, 1,503,454 B. This is byte-identical to `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\263-b-reading-selection\appH-spliced-r2.tex`. The anchor moves to POST L3481, and the payload occupies POST L3386–3480.
2. **`bib/namcg.bib`**
   - **Check PRE:** sha1 4f0008831b07f7c1277f0dd8a5c8a44b17698ada, 44,044 B.
   - **Append:** a CRLF, then the exact bytes of `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\263-b-reading-selection\bib-insert-r1-crlf.bib` (sha1 7f62faa3e74343ba4a0eeb8daf5fa2362379b856, 405 B).
   - **Expected POST:** sha1 750790b3ac8285856d8625a875338139dc0f3a64, 44,451 B. This is byte-identical to `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\263-b-reading-selection\namcg-spliced-r2.bib`.
3. **Build.** Run `python scripts/build_check.py`. Expect 0 undefined references, 0 multiply defined, 0 Overfull boxes above 2 pt, and 619 pages. A diff-check failure on the ledger is the known EOL artifact.
4. **Labels.** Problem B's status, priority and completion labels are not to be changed.

## Corrected snippet
None required.
