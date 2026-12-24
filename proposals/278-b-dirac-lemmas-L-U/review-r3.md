VERDICT: ACCEPT | MILESTONE: none | FLAGS: none | PROGRESS: improving | OPEN: 0/0

## Verdict
The one required revision from review-r2 (Finding 1, P2-3) is applied verbatim and nothing else changed. The closer's "first variation" now has a single referent, item 277's ε-variation dT_n/dε. The reproduction pack, my independent POST and the certificate all match the pins.

## Source reading
- **Method:** I limited this review to the r2→r3 diff, as recommended in review-r2. The literal full scan done at ordinal 192 still applies (attestations `scratch/gk278/scan-attestation-{1..5}-of-5.md`).
- **Re-hash of `scratch/gk278/manifest-sha1.txt`, done now:**
  - All 31 entries are OK on both sha1 and byte count.
  - The manifest set equals the current 30 `chapters/**/*.tex` files plus `bib/namcg.bib`. The only differences in my first comparison were Windows path separators.
  - So the full scan carries over.
- **Pins:**
  - live appH is `c2bc9e9f45bbe4480d0aa74c5e59d8960c5b0ca5`, 1,567,674 B, which equals PRE;
  - bib is `2773ecfe179dcf7de3884ed17a9f6cba53962bec`;
  - review-r2.md is `e1624e87…`, matching the proposal's pin.
- **Read in full:** proposal-r3.md, review-r2.md, the diff between payload_src_r2 and payload_src_r3, and page 330 of the rendered certificate PDF.
- No file was unreadable.

## Claim under review
- **Claim:** unchanged from r2. Lemmas L and U are given with explicit constants C1–C7. From them:
  - (U1) and (U2) hold;
  - R3 holds with remainder O(nκ²A_G)+O(n√s)+O(1)+E_loc;
  - R4 holds with remainder O(s^{-1/2});
  - T_n has no s⁻¹ ln s term.

  (U3) and (DL) are explicitly not claimed.
- **r3 change:** the two source lines L80–81 only.
- **Original target:** Problem B. Ledger label, verbatim (appH L2203–2204): `Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL.` ch17 L123 reads "CRITICAL PATH; OPEN." The two agree, and no label change is proposed.

## Checks performed
- **Snippet applied verbatim (direct).**
  - I extracted the two fences under "## Corrected snippet" in review-r2.md with my own parser.
  - OLD occurs exactly once in payload_src_r2.tex, and `payload_src_r2.replace(OLD, NEW) == payload_src_r3` is **True**, with no modulo.
  - `diff` shows only L80–81.
  - The OLD/NEW sizes are 185/216 B including the trailing LF, i.e. 184/215 B as stated. Delta +31 B.
- **Closer is now unambiguous.**
  - "first variation" occurs once in src3, in the closer (POST L4274).
  - It matches the item-277 paragraph title "…and its first variation" (POST L4063) and NEW2's "…of the first variation".
  - The new sentence names its object (T_n) and its parameter (τ).
  - The mathematics is unchanged and correct. For T_n the τ-remainder is Tr_rel(χW[F(A_τ)−F(A_0)]): one B and one insertion, covered by (U2). Since τ multiplies W, second order in τ is second order in W for T_n. The weights give (A_G/s)·ε² = κ²A_G, and the order-zero terms give O(√s).
- **OLD1/OLD2 in-line spans.**
  - Each occurs exactly once in live PRE.
  - Deltas are +9 and +181 B, identical to r2.
  - NEW1 and NEW2 are byte-equal to the review-r1 F0/F1 fences, as the generator and independent_post_r3 both re-extract.
- **Reproduction pack, re-run:**
  - `make_payload_r3.py`: rc 0. Output is identical to `make_payload_r3_out.txt` after CR normalisation, with 38 CTRL-FIRED lines. It reports `payload guards: CLEAN`, "sketched" exactly once inside NEW2, and `POST recomputed by slicing: OK dc4dce85… 1576724`.
  - `independent_post_r3.py`: `INDEPENDENT POST dc4dce85d140b6cbee2a3178dbc3cf8fd592332a 1576724 == appH-spliced-r3.tex`.
  - `payload_kit.py selftest`: SELFTEST PASS (23 controls).
- **Independent POST (my own script, from live PRE):**
  - I applied OLD1→NEW1 and OLD2→NEW2 taken from the proposal-r3 fences converted to CRLF.
  - Payload = CRLF(src3) + CRLF, which gives `f9ed76d4…`, 8,860 B, byte-equal to payload_r3_crlf.tex.
  - I inserted it before the anchor, which occurs once.
  - Result: POST `dc4dce85d140b6cbee2a3178dbc3cf8fd592332a`, **1,576,724 B**, byte-equal to appH-spliced-r3.tex.
  - Accounting: 1,567,674 + 9 + 181 + 8,860 = 1,576,724. The blank-line join is kept on both sides.
- **Certificate** (out of repo, `…\scratchpad\cert278r3gk2`, kept):
  - rc [0,0,0,0];
  - 0 undefined and 0 multiply defined; 0 bibtex warnings;
  - Overfull hbox: total 0, max 0.000pt;
  - 641 pages;
  - the diff-check control FIRED;
  - the five pack probes each scored 1;
  - my extra absence probe "The first variation at" scored 0. That 0 is the only reason the run printed CERT FAIL. It is a deliberate negative control and the expected result.
- **Probe substitute assessment.**
  - I confirmed that pdftotext interleaves the inline maths on this line ("…reflection the remainder of second order in τ / u →↦ −u. For are therefore / OT(nκt2hAeGd)…").
  - I rendered page 330 (PDF page 344) to an image. The sentence typesets correctly: "For T_n the derivative in τ at τ = 0 and the remainder of second order in τ are therefore O(κ²A_G) + O(√s), the O(1) of the preceding paragraph."
  - "the remainder of second order in τ" is unique to NEW, because the other occurrences say "in W". Together with the absence check it is an **acceptable substitute**.
- **Citations:** none added, and bib unchanged.

## Findings
None.

**Earlier findings re-verified:**
- review-r2 F1 (minor, required): resolved verbatim.
- review-r1 F1–F5: remain resolved, since no other byte of the payload changed.

## Scope of what is established
- **Derived within the PROGRAMME-CONDITIONAL class of item 277** (`ass:dictionary`, `ass:emergent-op`, `ass:lorentzian`), given the inputs ALT, Löwner, the diamagnetic inequality (Friedrichs-AB part) and H_geo:
  - constants C1–C7;
  - Lemma L;
  - (U1) and (U2), uniform in a, τ, s ≤ s₀ and δ/√s;
  - R3 with its explicit remainder;
  - R4 with remainder O(s^{-1/2}), for base-smooth and for doubled data;
  - no s⁻¹ ln s term;
  - (SI);
  - 1/(1−2|a|) does not appear in Lemma U.

  All of this is at first order about the constant block.
- **Not established:** (U3) and the domain lemma (DL). So R4's O(1) for base-smooth data stays at sketch tier.
- Problem B stays OPEN, CRITICAL PATH, PROGRAMME CONDITIONAL. The stationarity step δS_D = 0 is untouched.
- **Avenues, ranked:**
  1. (DL) for the less-singular extension, uniform in τ, with cell-local bounds. It closes all six second-order types.
  2. Finite-amplitude nonconstant backgrounds for the item-273 class.
  3. c_{−1/2} for L = 1 − 2N̂N̂ᵀ.
  4. H_geo for general Σ.
- The review-r2 routed list carries forward unchanged. It is pre-existing and blocks nothing.

## Recommended disposition
Integrate as-is. Instructions for the integrator:

**Scope**
- Single file: `chapters/appH-microscopic-proofs.tex`.
- bib stays unchanged at `2773ecfe179dcf7de3884ed17a9f6cba53962bec`.

**Before editing**
- Confirm PRE is `c2bc9e9f45bbe4480d0aa74c5e59d8960c5b0ca5`, 1,567,674 B.
- If it differs (an intervening integration), stop and re-verify the anchor and spans.

**Edits, as bytes**
1. **OLD1→NEW1.** Take both from the Edit 1 fences of `proposal-r3.md`. They are the review-r1 F0 text, CRLF, with no trailing line break.
   - OLD1 starts `phase; the trace-norm estimates, from finite propagation speed…are only` and ends `sketched here.`
   - NEW1 ends `are` CRLF `given in the next paragraph.`
   - Replace exactly once; delta +9 B.
2. **OLD2→NEW2.** Take both from the Edit 2 fences of `proposal-r3.md`.
   - OLD2 starts `constant proper-time limits; the` and ends `are sketched, not written out.`
   - NEW2 ends `…for data smooth on the base, which is sketched, not written out.`
   - Replace exactly once; delta +181 B.
3. **Payload insertion.** Insert `proposals/278-b-dirac-lemmas-L-U/payload_r3_crlf.tex` (sha1 `f9ed76d47f4403f9271c79b87f9276eba485d9dd`, 8,860 B, 108 CRLF) immediately before the single anchor `\paragraph{The interface-deformed cone operator (model classification; not closure).}`, as `replace(anchor, payload + anchor)` once. This keeps the blank-line join.

**After editing**
- POST must be `dc4dce85d140b6cbee2a3178dbc3cf8fd592332a`, **1,576,724 B**, byte-equal to `appH-spliced-r3.tex`.
- "sketched" must occur exactly once in appH, inside NEW2.
- Then run `python scripts/build_check.py`: 0 undefined or multiply defined, no Overfull hbox above 2pt, diff --check clean.

**Ledger and frontier wording (required)**

> Item 278 (Problem B; sub-lemma of item 277 → item 273, at first order about the constant block): trace-norm estimates written out within the PROGRAMME-CONDITIONAL class (inputs ALT, Löwner, diamagnetic for the Friedrichs-AB part, H_geo; uniform in a, τ, s ≤ s₀, δ/√s). R3 with remainder O(nκ²A_G)+O(n√s)+O(1)+E_loc; R4 remainder O(s^{-1/2}); no s⁻¹ ln s term. The bound of the second-order-in-W remainder of the first variation (U3), which needs the domain lemma (DL), stays sketched, so R4's O(1) for base-smooth data is not established. Problem B: Status OPEN, CRITICAL PATH, PROGRAMME CONDITIONAL (unchanged); stationarity untouched. Next: (DL).

The wording must not assert (U3), (DL), R4's O(1) for base-smooth data, anything about nonconstant backgrounds, or anything about the stationarity step.

## Corrected snippet
None required.

**Files:**
- `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\278-b-dirac-lemmas-L-U\proposal-r3.md`
- `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\278-b-dirac-lemmas-L-U\payload_r3_crlf.tex`
- `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\278-b-dirac-lemmas-L-U\appH-spliced-r3.tex`
- rendered page check: `C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\gk278pg-344.png`
