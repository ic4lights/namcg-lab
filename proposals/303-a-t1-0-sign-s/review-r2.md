VERDICT: ACCEPT | MILESTONE: none | FLAGS: none | PROGRESS: improving | OPEN: 0/0

## Verdict
I accept round 2. It applies the four review-r1 snippets word for word and changes nothing else. The mathematics is the same as the result verified in round 1. Every hash, guard, control and the compile certificate reproduced on my own runs.

## Source reading
- **Mode:** digest plus targeted reads. This is not a full scan, and none is due: ordinal 216 is not a 3(a) ordinal, and the payload is neither structural nor a status passage.
- **Read in full:** proposal-r2.md, review-r1.md, sme-consult-r1.md, make_payload_r2.py, the r1→r2 payload-source diff, ledger lines 9745–9754 (the 302 scoping entry and the author's decision on 302), and ch03 L155–160 (for n1).
- **Tree state:** `chapters/` and `bib/` are clean at HEAD 4b77cca. Live appH re-hashed to `e23308cfbee821b4166329eeada55eaffda6d512` / 1723546, which equals PRE. No file was unreadable.

## Claim under review
- **Claim:** the tree-level, second-order transfer of the plain eq:Smatrix quartic, with its printed coefficient, on constant real non-degenerate Θ̄ with zero transverse background is S_φ = +(8π²g²)⁻¹∫ρK∂f∂f.
  - It is −(8π²g²)⁻¹ times the positive-energy K-cone form under the definition-(A) weight e^{iS} versus e^{iS_L}. So s = −1.
  - The sign is the same for transverse, gauge (background Feynman gauge) and complex-pair fluctuations, and the result is even in η.
- **Target:** T1(0), the sign clause of ass:dictionary on the R1c route.
- **Problem A** (appH, verbatim): "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL." Unchanged.

## Checks performed
1. **Diff of the payload source, r1 against r2.** I ran my own `diff payload_src_appH_r1.tex payload_src_appH_r2.tex`. It shows exactly four changed regions:
   - L2 (m2a);
   - L8 (m2b);
   - L21–22 (m3);
   - L24 (m1 + m3b).

   Each replacement matches the review-r1 snippet character for character. Nothing else changed.
2. **Token counts.**
   - `\bar`: 14 → 16. Snippet m2(b) adds `\(\bar X^\mu\)` and `\(\bar\Theta\)`, which is two tokens. Snippet m2(a) adds none. **My r1 projection of "+1" was wrong, and the researcher's correction is right.**
   - `\sigma` = 6: σ in the Lagrangian, σ=±1, σK'^{00}, σK'^{ij}, σ=+1 and σ=−1.
   - `\varphi` = 12, unchanged.
3. **Generator `make_payload_r2.py`** (sha1 2dbcfbc2…).
   - Its output is byte-identical to `make_payload_r2.out`.
   - Guards and controls confirmed:
     - kit guards CLEAN with 23/23 controls fired;
     - snippet presence (6 new strings present, 4 old strings absent), with its control fired;
     - backslash survival, with `\rho`, `\sigma` and `\bar` controls fired;
     - no-R1c, with its control fired;
     - no-cite-for-sign (`\cite`, 2303.08012, Steinacker, Nishimura), with its control fired;
     - the `\bar` pin: 16 accepted, 15 and 14 both rejected.
   - The escape controls use synthetic corruptions (`\x07`), not literal Python escape bytes. They still show that the multiset check fires.
4. **Kit selftest and verification script.**
   - `payload_kit.py selftest`: SELFTEST PASS.
   - `python -W error::RuntimeWarning verify_303.py`: rc 0. The output is byte-identical to `verify_303.out`: ALL PASS, "RESULT s … = −1", and G5 gives λ·8π²g² = −1.000000000000 for all six Θ̄ classes.
5. **Independent splice** (`C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\gk303r2\splice.py`, using my own CRLF conversion, not the kit).
   - The full anchor occurs exactly once in PRE.
   - INS = `10bd093ad28d044ac41496f704da3ee83a9f1c88` / 4667, byte-equal to the kit payload.
   - POST = `498748e8d8ced87e355912aeb350528aa39abf5d` / 1728213.
   - 1723546 + 4667 = 1728213.
   - INS has no bare LF, no non-ASCII bytes, no BOM and no control characters. The bytes before the anchor are `A.\r\n\r\n`, so the blank-line join is preserved.
6. **Compile certificate** (out of repo).
   - CERT PASS: 686 pages.
   - 0 Overfull boxes above 2pt; 0 undefined or multiply-defined references.
   - Probe count 1; diff-check control FIRED.
   - Scratch trees removed. `chapters/` and the PDF are untouched afterwards.
7. **Re-derivation of the changed claims.**
   - S_φ = c∫ρK∂f∂f with c = (8π²g²)⁻¹. This equals (−c)·(−ρK∂f∂f).
   - The form −ρK∂f∂f is the σ = −1 case, which Cauchy interlacing shows is bounded below in K-adapted frames. So the factor −(8π²g²)⁻¹ in the payload is correct.
   - S_E = −iS_L gives e^{iS_L} = e^{−S_E}, so the attribution in m3b is correct.
   - The Hamiltonian criterion in m3 is the same statement as before with s renamed σ.
8. **Wording.**
   - No process language, no citation, and no R1c wording.
   - No "IKKT / reduced-Yang–Mills" phrase and no "inconsistency" wording. The withdrawn r1 sentence was proposal prose only, at proposal-r1 L68, and never appeared in the payload.
   - No new label; the labels used are unchanged from r1, where they were verified.
   - No BibTeX change, so citecheck does not apply.

## Findings
- **m1 (r1)** — the factor −1 versus −(8π²g²)⁻¹. **Resolved** by the L24 replacement.
- **m2 (r1)** — zero-transverse-background scope, and the "every Hermitian background" overreach. **Resolved** by the L2 and L8 replacements. Read together with L2, the phrase "for all Hermitian X̄^μ" carries the zero-transverse-background condition, which is the reading I intended.
- **m3 (r1)** — the s/σ clash and the S_E attribution. **Resolved** by the L21–22 and L24 replacements.
- **n1 (r1 note)** — the ch03 L158 sentence "The first term is the IKKT / reduced-Yang--Mills kinetic term" is still in the manuscript, outside this payload.
  - The researcher has withdrawn the r1 claim that this sentence carries "no internal inconsistency". That is correct: the tension is real, though latent, because ch03 states no weight.
  - The sentence is queued for a batched correction, which is acceptable.
  - Any future wording must present the orientation statement as a direct computation with no literature attribution (SME Q2).
- **Reviewer correction:** my r1 mechanics note "`\bar` rises by 1" was wrong. The right figure is +2, giving 16. The generator's pin teeth reject 15.
- **RESEARCHER-DECISION A-303-1 resolved as (B).** This is consistent with my r1 framing, where both (A) and (B) were offered as valid. It also matches the author's 302 decision (ledger L9751, L9754): R0 adopted, and R1c kept as a candidate to revisit after T1(0).
  - Under the printed conventions s = −1, so the ledger's conditional "if s correct, one R1c exploratory package" is not triggered.
  - Option (A) is a weight-orientation convention change that would revive R1c, which the author explicitly gated. Sending it to the author rather than drafting it is the conservative and correct routing.
  - Note: the structural pre-approval would also allow a fundamentality dispatch with a full scan. Because (A) touches the author's explicit R1c gating, putting it in the run digest for the author is appropriate. It needs no AUTHOR-DECISION flag on this payload.
- **New findings:** none.

## Scope of what is established
- **DERIVED (exact, within the class):** tree level, second order, constant central Θ̄, zero transverse background, printed coefficient. This covers the HS identity, the K-form transfer with the positive coefficient (8π²g²)⁻¹, the uniform sign across the transverse, gauge (background Feynman gauge) and complex-pair sectors, the interlacing criterion, and evenness in η.
- **Conditional:** s = −1 holds under the pairing of the definition-(A) weight e^{iS} with e^{iS_L}.
- **Literature (SME-verified):** KNT-sign + e^{iS} = −S_std. Two independent direct computations agree on this; no literature statement of it was found, and it is not cited.
- **Open:** Problem A and the sign clause of ass:dictionary. **No label change.**
- **Ranked open avenues** (unchanged):
  1. (H1) orientation alignment (Option A). This is a STRUCTURAL convention change, not a derivation, and is for the author to authorise.
  2. (H8) a derived S_matter kinetic term for (Φ), gated on the A-302-2 text.
  3. (H6) loop-induced terms.
  4. At the bottom: (H4) η, (H5) noncentral or semiclassical leaves, complex pairs, fermion signs.

## Recommended disposition
Integrate as-is (r2 payload).

**Integrator instructions**
1. Run alone. Re-hash `chapters/appH-microscopic-proofs.tex`, which must equal PRE `e23308cfbee821b4166329eeada55eaffda6d512` / 1723546. If it does not, stop and return the item to the orchestrator.
2. Assert that the full anchor `\paragraph{Missing step.}\r\nEither route of the Problem~A item of Section~\ref{sec:ch17-done}:` occurs exactly once (PRE line 3061).
3. Splice the bytes of `proposals/303-a-t1-0-sign-s/payload_appH_r2.crlf.tex` (sha1 `10bd093ad28d044ac41496f704da3ee83a9f1c88`, 4667 B) immediately before the anchor. Replace nothing. Equivalently, byte-copy `appH-microscopic-proofs-spliced-r2.tex`.
4. Verify POST = `498748e8d8ced87e355912aeb350528aa39abf5d` / 1728213, with the payload at lines 3061–3088 and the anchor at line 3089.
5. Run `python scripts/build_check.py`. It must PASS with 0 Overfull boxes above 2pt, and the PDF must be restored. Change no Status, Priority or Completion line. Do not edit ch03 L158.

**Final ledger wording**
"216 (303 T1(0); researcher; r2 ACCEPT): plain eq:Smatrix quartic, printed coefficient, constant Θ̄, zero transverse background: S_φ = +(8π²g²)⁻¹∫ρK∂f∂f for transverse, gauge (bg Feynman) and complex-pair fluctuations; under the definition-(A) weight e^{iS} vs e^{iS_L} the transfer is −(8π²g²)⁻¹ times the K-cone positive-energy form (s = −1); even in η. SME: KNT sign + e^{iS} = −S_std by direct computation (no literature statement); arXiv:2303.08012 abstract-only, not cited. R1c as forwarded fails at tree level under the printed conventions; A-303-1 resolved as (B); orientation alignment (Option A) recommended as an author-authorised STRUCTURAL follow-up, not a derivation, not drafted. n1 (ch03 L158 'IKKT / reduced-Yang--Mills' orientation) queued for batched correction. Rounds 2 (r1 AWRR m1-m3; r2 ACCEPT). INS 10bd093a/4667, POST 498748e8/1728213, CERT PASS 0 Overfull. Problem A OPEN / CRITICAL PATH for the matrix-derived label / PROGRAMME CONDITIONAL; no label change. MILESTONE none."

## Corrected snippet
None required.

Files are in `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\303-a-t1-0-sign-s\`:
- `proposal-r2.md`
- `payload_appH_r2.crlf.tex`
- `appH-microscopic-proofs-spliced-r2.tex`
- `make_payload_r2.py`

My independent splice script is `C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\gk303r2\splice.py`.
