VERDICT: ACCEPT | MILESTONE: none | FLAGS: none | PROGRESS: improving | OPEN: 0/0

## Verdict
N2 has been applied word for word with nothing else changed. Every mechanical check passes and every independently recomputed hash matches. The ordinal-187 full scan still holds, so the package is ready to integrate. The appH L1544 PRIOR-CLAIM-ERROR (raised in review-r3) is a separate, routed item outside this package. That is why the flags above say "none": no flag attaches to item 273's text.

## Source reading
- **Coverage:** the literal full scan from ordinal 187 carries over. I re-hashed the manifest `C:\Users\redgi\Projects\namcg-lab@gpu\scratch\gk273\manifest-sha1.txt` now. All 31 entries (SHA-1 and size) give **OK 31 / CHANGED 0**.
  - The manifest holds 30 `chapters/*.tex` files, which equals the current `.tex` count, plus `bib/namcg.bib`.
  - The attestations are `C:\Users\redgi\Projects\namcg-lab@gpu\scratch\gk273\scan-attestation-{1..5}-of-5.md`.
- **Targeted reads this round:**
  - proposal-r4.md and review-r3.md, in full.
  - The spliced appH-r4, L3811–3860 (the N2 sentence and its neighbours, up to the anchor).
  - Live appH L4248–4249, the normalisation paragraph containing "assigns to its sources" and the sign of eq:T-def.
  - appH L2203–2205 and ch17 L122–123.
- **Unreadable files:** none.

## Claim under review
- **Claim:** unchanged from r1–r3, with the (b) pairing now tied explicitly to the field-equation stress sign of L4249.
- **Problem B** (appH L2203–2205, verbatim): "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. The first-law identity is established, but the stationarity condition for the tensor block is not derived."
- **ch17 L123:** "CRITICAL PATH; OPEN." The two sources agree.

## Checks performed
**N2 is verbatim (protocol 5):**
- review-r3.md is `0434af0e5a3d38db5f13659da0aa55e63d8ddbdd` / 15,021 B.
- I took OLD and NEW from my own "Corrected snippet" section: OLD is 146 B, NEW is 259 B, and sha1(NEW) is `89b2f9ea…`.
- OLD occurs once in payload_r3_crlf.
- `payload_r3_crlf.replace(OLD_crlf, NEW_crlf) == payload_r4_crlf` gives True (+114 B). The LF check, `src_r3.replace(OLD, NEW) == payload_src_r4` (`1801fb2f…`, 8,025 B), also gives True.
- So nothing else in the payload changed.
- payload_r4_crlf equals CRLF(src_r4) plus a trailing blank CRLF.

**INS:** `0f3872046591f8a26b2dfd49eff6e2938d56ee04` / 8,115 B / 89 CRLF.
- No lone CR or LF, all ASCII, no tabs, no trailing spaces.
- It ends with a blank line.
- The longest source line is 175 characters.

**Generator:** `make_payload_r4.py` returns rc 0.
- Its stdout is byte-identical to the saved `make_payload_r4_out.txt`.
- 39 `CTRL-FIRED` lines.
- It prints `VERBATIM … +113 B` and `EXPECTED … MATCH`.

**Kit selftest:** PASS, with 23 controls.

**POSTs, recomputed independently:**

| File | Pre-state | Result |
|---|---|---|
| appH | PRE `79a3a97e6f377cb7890072627b5efd96d2cb9369` / 1,529,941 B. The anchor occurs once at L3768, preceded by a CRLF blank line. | `pre[:i]+INS+pre[i:]` (equal to `pre.replace(anchor, INS+anchor, 1)`) gives `163a735e3a604543311711d5e061d22176ccdb0b` / 1,538,056 B. This equals `appH-spliced-r4.tex`. The anchor moves to L3857. |
| bib | PRE `f41cd0c0461d0c7574b3d0dd38da216a6cd87629` / 44,866 B. It ends with CRLF and the key is absent. | The entry is `1719093c…` / 327 B. bib + CRLF + entry gives `2773ecfe179dcf7de3884ed17a9f6cba53962bec` / 45,195 B, equal to `namcg-spliced-r4.bib`. |

- Both POSTs have consistent CRLF line endings.

**Certificate** (my own run, outside the repository): CERT PASS.
- rc [0,0,0,0], 629 pages.
- 0 undefined, 0 multiply defined, 0 bibtex warnings.
- Overfull: 0 in total, maximum 0.000pt. The 175-character line reflows cleanly.
- All 6 probes hit. "assigns to its sources" appears 3 times: the two existing sites (appH L4249, ch07 L381) plus the new one.
- The diff-check control fired.

**citecheck:**
- This run gave `NETWORK-ERROR` (DOI ok; arXiv unreachable).
- The entry bytes are identical to r1–r3. I recorded it as `VERIFIED` (doi ok; arxiv ok) in r3.
- The support for the attributed claim was read from the arXiv v4 §7.1 text in r1/r3.

**Mathematics of N2:**
- The compensator −c_A δA is fixed.
- Under the field-equation sign (L4249: "the sign of the stress that the field equation of the block assigns to its sources"), the induced-action stress gives −c_T δA. So −c_A = Δ − c_T, and the entropy coefficient is Δ.
- Under the sign of eq:T-def, L4249 gives the response −G^(1)/(8πG_T), so the stress enters as +c_T δA. The paired entropy coefficient is then −(c_A + c_T).
- The added clause names exactly the convention under which the payload's pairing holds. The phrase "the normalisation paragraph" points to L4248, which the payload already calls "the normalisation paragraph below".
- The sentence reads correctly in context: "an entropy term of area coefficient Δ, minus the gap …, and, for c_T≠0, with the stress taken from the induced action and with the sign that the field equation of the block assigns to its sources, as in the normalisation paragraph, a term of the form of the ξ-term …".
- It no longer allows the book's induced stress to be read as supplying term (b) under the eq:T-def sign.

**Proposal record:**
- The Result statement of the convention, C12 and §N2 all state the pairing under the field-equation sign, with −(c_A + c_T) under the eq:T-def sign. This is correct.
- "Decisions Taken" reproduces the review-r3 routed list, including the L1544 PRIOR-CLAIM-ERROR marked "not caused by item 273". It is complete.

## Findings
None. N2 is resolved, and no new findings were raised.

## Scope of what is established
- **DERIVED:** (I1) and (I2), exact and off shell, for every closed nondegenerate ω in the Poisson limit.
- **PROGRAMME-CONDITIONAL:**
  - the induced-density form;
  - the uniqueness of c_T within the stated presentation class;
  - Δ = n_D − 4;
  - the defect split;
  - "cancels iff c_T = 0";
  - the (a)+(b) rewriting, with (b) under the field-equation stress sign of L4249.
- For n_D > 0, including (6,2), these results also rest on the Dirac extension of the item-257 bounded-region expansion, which is not derived.
- Neither the entropy term nor the ξ-term is supplied.
- **Problem B remains OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL.** No label change and no milestone.

**Ranked avenues (unchanged):**
1. Dirac extension of item 257.
2. The (6,2) entropy term of coefficient −1 after the Gauss edge.
3. H4: the Iyer–Wald identity of the (I2) density.
4. Replica selection.
5. Orientation-dependent or non-pointwise densities.
6. Lorentzian sign.

**Routed, outside this package:**
- (R-d), (R-e), (R-g), (R-h), (R-i).
- **appH L1544 multiplier, PRIOR-CLAIM-ERROR (minor).** The correct form is `u_1^2(1+2\mathsf q_1)-2\mathsf q_2u_1u_2`. It does not attach to item 273's text and is routed to the author.
- The remaining items of review-r3's routed list.

## Recommended disposition
Integrate as-is. **Integrator instructions** (integration ordinal 187; two files):

1. **`chapters/appH-microscopic-proofs.tex`** (pure insertion):
   - **Check PRE first:** sha1 `79a3a97e6f377cb7890072627b5efd96d2cb9369` / 1,529,941 B.
   - **Anchor:** `\paragraph{The interface-deformed cone operator (model classification; not closure).}`. It must occur exactly once (PRE L3768) and be preceded by `\r\n\r\n`.
   - **Insert:** the bytes of `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\273-b-adler-zee-defect-split\payload_r4_crlf.tex` (sha1 `0f3872046591f8a26b2dfd49eff6e2938d56ee04`, 8,115 B, 89 CRLF), placed immediately before the anchor.
   - **Method:** `post = pre.replace(anchor, payload + anchor, 1)`, in binary mode with no EOL conversion.
   - **Check POST:** sha1 `163a735e3a604543311711d5e061d22176ccdb0b` / 1,538,056 B, byte-equal to `appH-spliced-r4.tex`. The anchor should now be at L3857.
2. **`bib/namcg.bib`** (append):
   - **Check PRE first:** sha1 `f41cd0c0461d0c7574b3d0dd38da216a6cd87629` / 44,866 B. It must end with CRLF and contain no key `Solodukhin2015contact`.
   - **Method:** `post = pre + b"\r\n" + entry`, where `entry` is the bytes of `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\273-b-adler-zee-defect-split\bib_entry_r4_crlf.bib` (sha1 `1719093c21aab81f96f7f5134b1c267a08cb94ed`, 327 B).
   - **Check POST:** sha1 `2773ecfe179dcf7de3884ed17a9f6cba53962bec` / 45,195 B, byte-equal to `namcg-spliced-r4.bib`.
3. **If any PRE hash differs:** stop and return the item. Do not re-anchor by hand.
4. **Afterwards:**
   - run `python scripts/build_check.py` (expect 0 undefined and 0 Overfull above 2pt);
   - refresh the digest;
   - change no status label.

## Corrected snippet
None needed.

Files:
- C:\Users\redgi\Projects\namcg-lab@gpu\proposals\273-b-adler-zee-defect-split\proposal-r4.md
- C:\Users\redgi\Projects\namcg-lab@gpu\proposals\273-b-adler-zee-defect-split\payload_r4_crlf.tex
- C:\Users\redgi\Projects\namcg-lab@gpu\proposals\273-b-adler-zee-defect-split\appH-spliced-r4.tex
- C:\Users\redgi\Projects\namcg-lab@gpu\proposals\273-b-adler-zee-defect-split\bib_entry_r4_crlf.bib
- C:\Users\redgi\Projects\namcg-lab@gpu\proposals\273-b-adler-zee-defect-split\namcg-spliced-r4.bib
- C:\Users\redgi\Projects\namcg-lab@gpu\scratch\gk273\manifest-sha1.txt
