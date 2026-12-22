VERDICT: ACCEPT | MILESTONE: M2 | FLAGS: none | PROGRESS: improving | OPEN: 0/0

## Verdict
All five r1 findings are fixed accurately in the r2 payload, D6 narrows my own F1 snippet correctly, the changes are wording only, and every re-run reproduces the pinned outputs and hashes exactly.

## Source reading
- **Coverage:** digest + targeted reads, plus the 3(b)/3(a) route stated exactly. This is **not a literal full scan**.
  - The certified 4-pass scan of fc20cb3a (`scratch/gk252/scan-attestation-{1..4}-of-4.md`, the CRLF form of HEAD appH) still stands.
  - I re-attested the delta: the live appH sha1 is `4346586cce850c3db2e9ca5bae728066a064f5ce` (= PRE), checked at the start and again after the certificate.
  - `git diff -U0 -- chapters bib` still shows exactly 3 hunks, all in appH: @@2255 (item-252 rewording), @@2372–2602 (items 252–254 paragraphs) and @@3320 (item-252 normalisation sentence). I read all three in full this round. No other chapters or bib file differs from HEAD.
  - This route covers ordinal 170 (a 5th-integrated item) and the M2 milestone digest.
- **Read this round:** `proposal-r2.md`, `review-r1.md`, the pinned B1, B2 and C outputs, `verify255.py` L25–167, and appH L2203–2205.
- **3(c):** not triggered. The payload adds a new paragraph and changes no definition, assumption, scope or status passage.
- **Unreadable files:** none.

## Claim under review
- **Claim:** unchanged from r1. It is the exact-twist first-order response of the cover w under the pull-back rule ww†=Φ(J), plus the Poisson-limit flux identity δA_G(Σ) = −(2/θ₂)·flux and its consequence on the directions covered by the Dirichlet-to-Neumann (DtN) area formula.
- **What r2 changes:**
  - the all-n persistence is now an explicit premise (F1);
  - the entropy statement is restricted to the area-formula domain (F2);
  - there are three minor precision fixes (F3–F5);
  - D6 and D7 narrow the scope further.
- **Target:** the Problem B missing step. Live appH L2203–2205, verbatim: "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. The first-law identity is established, but the stationarity condition for the tensor block is not derived."
- **Critical path:** A, B, C, D1, E, F, G-derived, N, unchanged since r1.

## Checks performed
**Files and hashes**
- All 27 files in the proposal folder match the r2 pins: `payload_src_r2.tex` 889866…, `payload_r2_crlf.tex` 5f8280…, `appH-spliced-r2.tex` 880697…, and the scripts and outputs as listed.
- The r1 files are unchanged.

**Reproduction pack (my runs, outputs in `C:/Users/redgi/AppData/Local/Temp/claude/s/392331639496/scratchpad/gk255r2/`)**
- `payload_kit selftest`: PASS, 23 controls.
- `make_src_r2.py`: 6 edits, 9,189 B, same sha1.
- `gen_payload_255_r2.py`: output byte-identical to `gen_output_r2.txt`. PRE 4346586c…/1,423,305; INS 5f8280b2…/9,292 B/102 CRLF; POST 880697581c5247a78c67c0dae838c3fc061cb2df/1,432,597. All controls fired, including the 15+10 review-wording controls.
- `check_quoted_255_r2.py`: byte-identical, 28 claims and 7 tokens, 4 controls fired, PASS.

**Independent POST** (`post.py`, computed as `pre[:i]+payload+pre[i:]`)
- Anchor count is 1, and the anchor is preceded by a blank line.
- POST is 880697581c5247a78c67c0dae838c3fc061cb2df / 1,432,597 B and byte-equal to `appH-spliced-r2.tex`.
- Payload: ASCII, no BOM, 0 bare LF, 0 bare CR, 102 CRLF. It equals CRLF(src)+CRLF, and the src equals the proposal's latex block.
- It has 0 `\label`, 0 `\cite`, and one ref (`ass:EE`). "PROGRAMME" and "remains open" each occur once: one scoped status sentence.

**Certificate (my run, outside the repo)**
- CERT PASS: rc=[0,0,0,0], 599 pages, 0 undefined, 0 multiply defined.
- Overfull hbox: 0 in total, max 0.000pt.
- Probes: "flux of" 17, "conservation of the symplectic flux" 1. The diff-check control fired. Scratch trees were removed and the repo is untouched.

**Word-level diff r1 → r2**
- Only the F1–F5, D6 and D7 edits appear. There is no new mathematics.

**F1–F5 re-verification**
- **F1 / D6.** In the pull-back of g=1, μ²_{np+r} = p + r/n + 1 + ε shifts on every site, so V does not have finite support and the threshold lemma does not apply. Narrowing to β=0 is therefore correct, and my snippet over-stated this case.
  - With β=0, linearity in g gives response = α·t∂_tH + R_h.
  - t∂_tH has no constant, and on the (0,s), ℓ=0 blocks R_h = O(t^{−a}) for finite-support h, which I verified in r1.
  - "Under that premise" is applied verbatim, so the all-n persistence is now a premise.
- **F2.** Applied verbatim. Only the vanishing of δA_G(Σ) is stated as free of δρ=0. The entropy statement is restricted to "the directions to which the area formula applies".
- **F3.** Changed to "=½". This matches my Aronszajn–Krein value (factor 4).
- **F4.** Changed to "for V of finite support".
- **F5 / D7.** The scopes match the pinned outputs:
  - B1: g_B for every r<s block at n=2,3,4, sectors ℓ=0,−1.
  - B2: g_A, g_C and g_D at n=3 only; diagonal blocks with g_B at n=2 (1,1) and n=3 (1,1),(2,2); common shift at n=2,3.
  - C: K-doubling 1500→3000 with g_B; the n=1 block is exact for g_A and numerical for g_B, with |·| ≤ 5.3e-11.
- **"Within the checks above".** This points to the union of checks listed in the numerics paragraph. That is accurate.

**My own check (`shift.py`)**
- The pack's common-shift check at n=3 omits block (0,1). I ran it, along with n=4 blocks (0,1) and (1,3), at M=3e5 and t=1e3/1e4.
- The decade ratios against t^{−|L|} are 1.12, 1.00, 1.20, 1.00, 1.04 and 1.00. All decay, with no constant.
- So "for n=2,3 its responses decay" is true for every r<s block at n=2,3.

## Findings
- **F1–F5 (r1):** resolved, as verified above.
- **R1 (record-only).**
  - *Location:* Entropy, "for the blocks \((0,s)\) with \(\ell=0\)".
  - *Note:* read literally with s=0, this would include the ℓ=0 sector of the n=1 block, which does keep a constant per sector (C1 teeth). The block sum over ℓ vanishes exactly for finite-support g, as the numerics paragraph states.
  - *Why no edit:* context (Threshold, a=s/n>0; "every block with r<s") fixes s≥1. This phrase came from my r1 snippet. No edit is required.
- **R2 (record-only).**
  - The pack's common-shift coverage at n=3 lacked block (0,1). My run above supplies it and agrees with the payload.
  - The closer still repeats on consecutive paragraphs, as with items 252–254 (acknowledged in r1).

## Scope of what is established
Unchanged from review-r1. The r2 wording now matches it.
- **Exact, for every n:**
  - the Laguerre tip responses;
  - (0,s), ℓ=0 = Laguerre(a) − a/2 with density 4λ^a/Γ(1+a), giving O(t^{−a}) for finite-support V;
  - V·1 = 0 on diagonal blocks;
  - dK = K for g = α(x+1);
  - the first-order area density −(2/θ₂)ι\*δω and its flux/Stokes form;
  - the bounded-D boundary term.
- **Numerical, within the checks:** n=2,3,4 for g_B; n=3 for the other profiles; n=2,3 for the common shift; diagonal blocks for g_B.
- **Conditional:**
  - δS_D|_{LUV²} = 0 along g = α(x+1)+β+h, given the transport rule, the explicit all-n premise and the continuation used for the commutative cone;
  - δS_D|_{LUV²} = 0 on zero-flux, rotation-invariant δρ=0 directions, given the DtN area formula.
- **Classification:** PROGRAMME-CONDITIONAL sub-lemma plus a bounded redirect (M2). Within K1–K6, the first-order LUV² whole-plane entropy yields no fixed-volume stationarity condition.
- **Status:** Problem B remains OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. There is no label change and no breakthrough.
- **Open relaxations, as ranked in r1:**
  1. bounded regions (K2);
  2. nonconstant background (K4);
  3. supporting steps: that w_Φ realises Tr ρ_D^n, and an analytic ρ_V = O(λ^{|L|}) for r>0 chains (which would turn the F1 premise into a theorem);
  4. second order;
  5. log and finite terms;
  6. record-only items.

## Recommended disposition
Integrate as-is. Instructions for the integrator:
1. Confirm that the live `C:/Users/redgi/Projects/namcg-lab@gpu/chapters/appH-microscopic-proofs.tex` has sha1 `4346586cce850c3db2e9ca5bae728066a064f5ce` / 1,423,305 B (PRE). If it does not, stop and re-anchor.
2. Insert the bytes of `C:/Users/redgi/Projects/namcg-lab@gpu/proposals/255-b-w-relative-twist-response/payload_r2_crlf.tex` (sha1 `5f8280b28e1b14d3881bf60638f3fa0582e7014b`, 9,292 B, 102 CRLF) immediately before the unique line `\paragraph{The interface-deformed cone operator (model classification; not closure).}` (PRE L2603, count 1), as `post = pre[:i] + payload + pre[i:]`.
3. Check that POST is sha1 `880697581c5247a78c67c0dae838c3fc061cb2df` / 1,432,597 B and byte-equal to `C:/Users/redgi/Projects/namcg-lab@gpu/proposals/255-b-w-relative-twist-response/appH-spliced-r2.tex`. The anchor moves to POST L2705. No other file changes.
4. Run `python scripts/build_check.py`. The expected result is 0 undefined and 0 Overfull above 2pt.

## Corrected snippet
None required.
