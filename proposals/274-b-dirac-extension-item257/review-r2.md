VERDICT: ACCEPT | MILESTONE: none | FLAGS: none | PROGRESS: improving | OPEN: 0/0

## Verdict
The r2 package applies all three required snippets from review-r1 (R1+m3, m1, m2) verbatim and changes nothing else. The Donnelly citation and the bib append are gone. C8 is reclassified. The central equations re-derive, and every reproduction-pack invariant matched when I re-ran it.

## Source reading
Digest + targeted reads; this is not a full scan.
- **Live pins, re-hashed this round:**
  - appH: `163a735e3a604543311711d5e061d22176ccdb0b`, 1,538,056 B (matches);
  - bib: `2773ecfe179dcf7de3884ed17a9f6cba53962bec` (matches; untouched).
- The tree is dirty only from accepted integrations 266–273. Both pins are unchanged since r1, so the r1 targeted reads still hold.
- **Full-scan rules:** no 3(a) scan is owed (ordinal 188; next at 192). 3(c) is not triggered: the payload is still one conditional paragraph and changes no definition, assumption, scope or status passage.
- **Read this round:**
  - review-r1.md (sha1 `96b74d13…`), sme-consult-r1.md and proposal-r2.md;
  - `diff payload_src_r1.tex payload_src_r2.tex`;
  - appH-spliced-r2.tex L3816–3856 (the item-273 paragraph, including the n_D>0 qualifier at L3820–3821) and L3857–3970 (the new paragraph in context, up to the anchor).

## Claim under review
- **Claim.** It is unchanged from r1. The item-257 L_UV² result extends to the Dirac sectors under H_loc, H_ext and H_pair (or L_0 at first order under H_J): c_A = N_tot/6 + n_D, which is 2 at (6,2).
- **Supporting results:**
  - exact lemmas C1–C5;
  - the orbifold leading term C8 at n = 1/N for odd N, now stated without a citation as the standard leading term of the parametrix;
  - the bounded domain obstruction C9.
- **Target.** The item-273 qualifier for n_D > 0.
- **Status.** Problem B: `Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL.` This was verified verbatim in r1, and the ledger file is unchanged. Problem B stays OPEN, CRITICAL PATH and PROGRAMME CONDITIONAL.

## Checks performed
**Snippet fidelity.**
- I extracted the 4 fenced latex blocks from review-r1.md independently (1391, 99, 175 and 207 B).
- R1+m3 and m2 each occur exactly once, byte-identical, in payload_src_r2.tex.
- I rebuilt r2 from r1 by applying the snippets myself. The result equals payload_src_r2 up to line breaks. The only layout difference is where the m2 sentence breaks onto new lines, which proposal D7 records; the typeset text is the same.
- The m1 replacement text is present exactly once.
- The diff shows only the three snippet regions (r1 L54, L61 and L75–81).

**Donnelly and bib.**
- `Donnelly` occurs nowhere in the payload. The hits in the spliced appH are the pre-existing `DonnellyWall2016` only.
- The bib is untouched and the generator writes no bib file. The only cite is MazzeoVertman2012 (existing).
- C8 is reclassified in the proposal as "standard parametrix leading term (locality + Gaussian model), lattice-supported; consistency data only".

**Re-derivation by hand:**
- **Gaussian integral.** (1−R)ᵀ(1−R) = (2−2cosθ)·Id = 4sin²(θ/2)·Id, and det(1−R) is the same quantity. So ∫e^{−c|y|²/4s} d²y/(4πs) = (4πs/c)/(4πs) = 1/c = 1/det(1−R). Correct.
- **Vanishing terms.** A linear form ℓ with ℓ∘R = ℓ satisfies (1−Rᵀ)ℓ = 0. For k ≢ 0 mod N, det(1−Rᵀ) = 4sin²(πk/N) ≠ 0, so ℓ = 0. Odd moments of the centred Gaussian vanish by y → −y. So first-order data give no √s correction, and corrections start at relative order s. This also covers the extrinsic curvature of the fixed set, which is a normal-valued form and hence an R-invariant linear form.
- **Note, no action.** The endomorphism has dimension two and enters at order s directly rather than through the parity argument. The conclusion "relative order s" is correct for it either way.
- **Locality sentence.** Gaussian off-diagonal bounds for a Laplace-type operator of bounded geometry, with d(x, gᵏx) bounded below away from the fixed set, localise the trace up to O(s^∞). The sentence is hedged as the standard argument and not carried beyond the leading term. This is the wording I specified at r1, and it follows the SME's recommendation.
- **Odd-N image sums.** My own check, off the default parameters: (1/N)·Σ_{k≥1} (−1)^k·2cos(πk/N)/(4sin²(πk/N)) equals (n²−1)/(12n) at n = 1/N exactly, for N = 3, 5, 7, 9, 11, 15 and 21. The scalar tooth gives (1−n²)/(6n), which is different from the Dirac value, as it should be.

**Scripts** (all re-run and diffed against the shipped outputs):
- `verify_parametrix_r2.py`: P1–P6, T1 and T2 pass, ALL PASS; identical to the shipped output.
  - Its quadrature already uses three off-default (θ, s) points, at 1e-7.
  - My N sweep above extends P6 beyond N = 3.
- `verify_dirac_ext.py`: ALL PASS (30 checks).
- `orbifold_lattice.py`: output identical to the pack, ALL PASS.
- `make_payload_r2.py`: rc = 0, output identical to `make_payload_r2_out.txt`. The regenerated files hash as before:
  - src `c4d1831d…`;
  - INS `a4e0c7a0…`;
  - spliced `9338f06b…`.
- `payload_kit.py selftest`: SELFTEST PASS, 23 controls fired.

**Independent POST** (my own one-liner, not the kit):
- The anchor occurs once, at PRE L3857, preceded by `L.\r\n\r\n`.
- pre[:i] + INS + pre[i:] gives INS `a4e0c7a0ab2d8f8afeaed66a7471f1306dedb88f`, 10,945 B. It has 112 CRLF, 0 bare LF and is ASCII only. It ends `…CONDITIONAL.\r\n\r\n`.
- POST is `9338f06baeb6d5819aa03a6d4628c3eaa7c6d6e5`, 1,549,001 B, byte-equal to appH-spliced-r2.tex.

**Out-of-repo certificate** (my run): CERT PASS.
- 0 undefined citations or references; 0 multiply defined;
- Overfull hbox total 0, max 0.000pt; 633 pages;
- each of the 3 probes occurs once; the diff-check control fired.

**Context.**
- The m2 sentence's "preceding paragraph" is the item-273 `\paragraph` unit (L3768–3856), which carries the qualifier at L3820–3821, "which is not derived here". That qualifier stays literally true, and m2 adds no derived H_loc.
- The paragraph has a single closer. There is no process language and no closure claim.

## Findings
**Earlier findings, re-verified:**
- **R1 (major): resolved.** The citation is removed, the bib append is dropped, and the self-contained hedged statement is in place, including the locality sentence and bounded geometry.
- **m1: resolved.** The extension of the jump model is fixed by the condition on the spin of the normal plane.
- **m2: resolved.** It states which item-257 readings supply the item-273 premise, and that P is excluded.
- **m3: resolved.** The text now reads "whose fixed set is ∂D".

**New findings:** none.
- Note (no action): the m1 snippet leaves one long source line (r2 L64). Typesetting is unaffected (0 Overfull boxes).

## Scope of what is established
The scope is unchanged from review-r1, except for C8.
- **Exact:** C1–C5 and C9.
  - C9 excludes only the fixed-domain / MV-Friedrichs route.
- **PROGRAMME-CONDITIONAL:**
  - C6, c_A = N_tot/6 + n_D and c_A(6,2) = 2, under H_loc (including jump-locality), H_ext, H_pair and constant proper-time limits;
  - C7, which also needs H_J with the m1 extension.
- **C8:** the standard leading term of the parametrix, from locality plus the Gaussian model on the normal planes, at n = 1/N for odd N, with bounded geometry and g-invariant data.
  - It is lattice-supported consistency data.
  - It does not reach integer n or even N.
- **Still open:**
  - H_loc and H_ext on nonconstant backgrounds;
  - the frozen model with the jump of P;
  - order-L_UV, logarithmic and finite terms; edge modes; Moyal corrections;
  - matrix-state selection;
  - ass:EE.

Problem B remains OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL, and no label changes.

**Open avenues, ranked** (as at r1):
1. A heat-kernel structure theorem plus a domain-variation first-variation formula for the covariant less-singular edge condition. This relaxes H_ext and H_loc at first order.
2. The first-order trace-free normal-plane shear on the frozen Dirac cone. This tests H_ext.
3. Matrix-state selection of the pairing and the extension. This relaxes H_pair and is gated by Problem A.
4. Continuation from the orbifold n = 1/N to integer n.
5. The frozen model with the jump of P.

## Recommended disposition
Integrate as-is, as ordinal 188. Instructions for the integrator:
- **File:** `chapters/appH-microscopic-proofs.tex` only. `bib/namcg.bib` stays unchanged at `2773ecfe179dcf7de3884ed17a9f6cba53962bec`.
- **PRE:** re-hash before editing. It must be sha1 `163a735e3a604543311711d5e061d22176ccdb0b`, 1,538,056 B. Abort if it differs.
- **Anchor:** `\paragraph{The interface-deformed cone operator (model classification; not closure).}`. It must occur exactly once (PRE line 3857).
- **Method:** insert the bytes of `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\274-b-dirac-extension-item257\payload_r2_crlf.tex` immediately before the anchor, i.e. `pre[:i] + INS + pre[i:]` where i is the anchor's byte offset.
  - INS is sha1 `a4e0c7a0ab2d8f8afeaed66a7471f1306dedb88f`, 10,945 B, CRLF.
  - Equivalently, replace the working-tree file with `appH-spliced-r2.tex` after the PRE check.
- **POST:** must be sha1 `9338f06baeb6d5819aa03a6d4628c3eaa7c6d6e5`, 1,549,001 B, with the anchor at POST line 3969.
- **Afterwards:** run `python scripts/build_check.py`. It must report 0 undefined references and no Overfull \hbox over 2pt.

## Corrected snippet
None required.

Relevant paths:
- C:\Users\redgi\Projects\namcg-lab@gpu\proposals\274-b-dirac-extension-item257\proposal-r2.md
- C:\Users\redgi\Projects\namcg-lab@gpu\proposals\274-b-dirac-extension-item257\payload_r2_crlf.tex
- C:\Users\redgi\Projects\namcg-lab@gpu\proposals\274-b-dirac-extension-item257\appH-spliced-r2.tex
- C:\Users\redgi\Projects\namcg-lab@gpu\chapters\appH-microscopic-proofs.tex
- C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\snipchk.py (my independent snippet and splice check)
