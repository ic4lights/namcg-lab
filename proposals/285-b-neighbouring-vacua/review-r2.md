VERDICT: ACCEPT | MILESTONE: none | FLAGS: none | PROGRESS: improving | OPEN: 0/0

## Verdict
All seven corrected snippets from review-r1 are applied word for word. Nothing else in the text changed. M1, M2 and m1–m6 are resolved in context, the derivation I re-checked in r1 is unchanged, and the payload, cert and POST hashes all match.

## Source reading
Digest + targeted reads. This is not a full-scan item: no definition, assumption, scope or status changes, and the next 3(a) scan is still due at ordinal 202.

- **Live pins re-hashed:**
  - HEAD ac7fd36.
  - appH 0c35d10d88c5e190873abade5bc910a733bcd4ea / 1594128.
  - bib 2773ecfe179dcf7de3884ed17a9f6cba53962bec / 45195.
  - `git status` shows no changes under `chapters/` or `bib/`.
- **Read:**
  - review-r1.md (sha1 e849d0a4…, matches the pin);
  - proposal-r2.md;
  - both payload sources;
  - the verify_285.py diff against verify_285_r1.py.
- **Grepped against the live appH:**
  - the paragraph titles at L3777, L3834, L3887 and L4923;
  - the anchor.
- **Unchanged since r1:** the r1 in-context reads of L3777–3976, L4792–4816 and L4900–4928, and the ch06 equations. The digest + targeted-read basis is the same as r1.
- No unreadable files.

## Claim under review
The claim is the r1 package with its tiering corrected:
- Lemma G for Gaussian states;
- linearity: splitting h adds nothing to dS_D;
- the flat half-space Herzog–Nishioka boundary term;
- the bounded B-β statements;
- one new bib entry.

**Target:** δS_D = 0 at fixed volume for allowed tensor-block variations, derived from the microscopic dynamics.

**Problem B, verbatim:** "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. The first-law identity is established, but the stationarity condition for the tensor block is not derived." ch17 agrees.

## Checks performed
1. **Diff r1 → r2 (word diff, plus my own check)**
   - The word diff shows only the snippet changes plus line reflow.
   - My own script (scratchpad `gk285r2.py`) parses the snippet pairs directly from the pinned review-r1.md: 9 arrow pairs, the (e) replacement and the (e) deletion. It applies each with an exactly-once assertion to the whitespace-tokenised r1 text and compares the result with r2: **TOKEN EQUAL**.
   - So (a), (b1), (b2), (c), (d1–d3), (e1), (e2 deletion), (f) and (g) are all present word for word, and nothing else changed.
2. **The (g) pointer**
   - "as a first-law term" occurs in `chapters/*.tex` only at appH L3777, the title "The \(\LUV^2\) defect about nonconstant backgrounds as a first-law term, and three terms that do not balance it …". The pointer resolves uniquely.
   - The other pointers also resolve uniquely:
     - "Adler–Zee split" is the L3887 title;
     - "configuration-dependent area coefficients" is the L3834 title (the L1844 title differs: "symmetries of the rank-4 point");
     - "replica prescriptions against published contact-term treatments" is the L4923 title.
3. **M1 in context**
   - The `H_area` placement now reads "Read by the form of the terms, with \(T^{\xi}\) in the place of \(T^{\mathrm{op}}_{\mu\nu}\) … ; the operators of Equation~\eqref{eq:Smatrix} carry no independent \(\xi\)."
   - The regulator and the region are now tied to "the background metric of this comparison", which is the external flat metric named at the start of the paragraph.
   - No sentence now reads the flat-space result as a statement about G.
4. **M2 in context**
   - The c_T link reads "with the stress of the field equation, that division fixes, by the form of the terms, the area coefficient compared with \(c_T\) in the paragraph on the Adler--Zee split".
   - The ambiguous final sentence is deleted. The link is tiered as an identification by form, consistent with the F/D3 gating.
5. **Minor findings**
   - m1: Bisognano–Wichmann now identifies the modular Hamiltonian with the boost generator "written in canonical form". The state, the algebra and T^can are ξ-independent, and the transverse derivatives integrate to zero.
   - m2: "the term with \(\xi^\nu\)" is used in both places.
   - m3: the constant-coefficient statement now points to the further area term of the Adler–Zee paragraph (live L3964–3967).
   - m4: "general regions in spacetime dimension three and higher".
   - m5: the c / b₂ statements are scoped to the setting and local expansion of the L3777 paragraph.
   - m6:
     - The V3 and V4 docstrings now describe what the script actually does.
     - The V3 assertion is no longer tautological: it takes finite-difference derivatives of ½Tr(h(G0 + s²aaᵀ)).
     - That expression encodes the analytic moment formula, so it is a numerical consistency check, not independent evidence. The proposal says so. Record only.
     - The r1 bytes are kept as verify_285_r1.py (f33fd50d…).
6. **Reproduction pack**
   - `make_payload_r2.py`: rc=0, output identical to make_payload_r2.out after CR normalisation. Snippet-verbatim, backslash-survival and status-vocabulary controls all FIRED; guards CLEAN.
   - `verify_285.py`: `ALL 285 CHECKS PASSED`, identical to verify_285.out. Against verify_285_r1.out, only the V3 line differs.
   - `payload_kit.py selftest`: `SELFTEST PASS (23 positive controls fired …)`.
7. **My own POSTs (computed without the kit)**
   - **appH:**
     - The anchor `\paragraph{Replica insertion identity (conditional; not closure).}` occurs exactly once, at PRE L4814, preceded by `\r\n\r\n`.
     - INS is a02c7a66…/6149 B: 68 CRLF, 0 bare LF, 0 non-ASCII, no BOM. It ends with `\r\n\r\n`, so the blank line before the anchor is kept.
     - POST = PRE[:k] + INS + PRE[k:] = **4229cd7b8fd9b746a8eed2227b22d63335d5c71e / 1600277**, with the anchor at POST L4882. Matches.
   - **bib:**
     - POST = PRE + `\r\n` + CRLF(bib_entry_r1.bib). The INS is b8227adb…/416, from the 404-byte LF source.
     - Result: **9990907df1522911e2f183348a5952bd762ed188 / 45613**. Matches. The spliced files in the folder have the same hashes.
8. **Cert (out of repo, scratchpad `cert285r2`)**
   - rc=[0,0,0,0]; 0 undefined, 0 multiply defined; bibtex 0 warnings.
   - `Overfull hbox: total 0, > 2.0pt 0, max 0.000pt`; 651 pages; all three probes = 1.
   - diff-check control FIRED; scratch trees removed; `CERT PASS`.
9. **Citations:** unchanged from r1. Both entries are VERIFIED by citecheck (r1). The bodies of the papers are not independently verified; support rests on the abstracts, as recorded in r1.
10. **Prose:**
    - No new labels.
    - No process language.
    - One closing sentence: "Problem~B remains open and PROGRAMME CONDITIONAL."
    - No closing status sentence is repeated on consecutive paragraphs: the anchor paragraph at L4814 carries its own heading.

## Findings
None open. M1, M2 and m1–m5 are resolved word for word, and m6 is resolved as a record-only item.

## Scope of what is established
**Exact or established**
- Lemma G, dS_D = ½Tr(h dΓ), for faithful finite-mode Gaussian families, independent of the mean. This is the ledger's fixed-algebra identity made explicit.
- Linearity: a decomposition of h adds nothing to dS_D.
- The flat half-space free-scalar identity H = 2π∫x T^ξ₀₀ + 2πξ∮φ², given the canonical-form statement of Bisognano–Wichmann.

**Conditional, on the defect paragraph's local-expansion hypothesis and setting**
- The first candidate (L3799–3803) is consistent with the Herzog–Nishioka and Arias–Blanco–Casini–Huerta boundary terms.
- Constant isotropic b₂ gives c → c + b₂ (already L3964–3967).
- A b₂ that depends on the value of ω falls in the item-270 class.
- This is not a new no-go.

**By form only**
- The placement in `H_area` of eq:HD-boost.
- The modular counterpart of the recorded contact term.
- The division that fixes the area coefficient compared with c_T (F-gated, D3).

Classification: PROGRAMME-CONDITIONAL; nothing is DERIVED. **Problem B remains OPEN** (CRITICAL PATH, PROGRAMME CONDITIONAL). No label change.

**Open relaxations, ranked (unchanged from r1)**
1. Boundary operators of K_ref for the eq:Smatrix fluctuations on the matrix-defined G. The normal-dependent terms ∮t^{nn}φ² from second-derivative improvement terms are the most promising route. It is within the core and not A-gated.
2. Edge and contact boundary terms of the tensor and connection blocks restated on G. F-coupled; feeds c_ent = c_T.
3. Arias–Blanco–Casini–Huerta extrinsic-geometry local terms for curved ball boundaries.
4. Interacting or non-Gaussian and non-pointwise corrections to K_ref.
5. Failure of the local expansion.

## Recommended disposition
Integrate as is, as ordinal 199.

**Integrator instructions**
- **appH** (`chapters/appH-microscopic-proofs.tex`):
  - Before splicing, confirm PRE sha1 0c35d10d88c5e190873abade5bc910a733bcd4ea / 1594128 B.
  - Confirm the anchor `\paragraph{Replica insertion identity (conditional; not closure).}` occurs exactly once (PRE L4814).
  - Insert the bytes of `proposals/285-b-neighbouring-vacua/payload_r2.crlf.tex` (a02c7a664e59e367001388b7587113265c30ce82 / 6149 B) immediately before the anchor: replace(anchor, INS + anchor), count 1.
  - Expect POST 4229cd7b8fd9b746a8eed2227b22d63335d5c71e / 1600277 B, with the anchor at POST L4882. Equivalently, copy the bytes of `appH-microscopic-proofs-spliced-r2.tex` if PRE matches.
  - If PRE has drifted, re-anchor and recompute; do not use the spliced copy.
- **bib** (`bib/namcg.bib`):
  - Before splicing, confirm PRE 2773ecfe179dcf7de3884ed17a9f6cba53962bec / 45195 B.
  - Append `\r\n` plus the CRLF entry (b8227adb89a60b447dbdc0302b671085cb5176be / 416 B).
  - Expect POST 9990907df1522911e2f183348a5952bd762ed188 / 45613 B, equal to `namcg-spliced-r2.bib`.
- **Afterwards:** run `python scripts/build_check.py`, then refresh the digest.

**Ledger wording (ASCII only)**
`## 199 - 285-b-neighbouring-vacua (researcher; r2 ACCEPT)`
`appH, before "Replica insertion identity": paragraph "Boundary terms of the reference modular Hamiltonian and the vacua of neighbouring backgrounds". Gaussian first-order lemma dS_D = 1/2 Tr(h dGamma) (fixed-algebra identity made explicit; mean-independent); a split of h adds nothing, so Herzog-Nishioka / Arias-Blanco-Casini-Huerta boundary terms do not contradict the first candidate of the L^2-defect paragraph under its local-expansion hypothesis; flat half-space free-scalar boundary term 2 pi xi oint phi^2, placed in H_area of eq:HD-boost and linked to the c_T area coefficient by form only (eq:Smatrix operators carry no independent xi; F-gated, D3); isotropic b_2: c -> c + b_2 or item-270 class (no new no-go). Bib: AriasBlancoCasiniHuerta2017. B stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. Next: boundary operators of K_ref for eq:Smatrix fluctuations on G (normal-dependent t^{nn} phi^2).`

## Corrected snippet
None required.

**Files**
- `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\285-b-neighbouring-vacua\proposal-r2.md`
- `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\285-b-neighbouring-vacua\payload_r2.crlf.tex`
- `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\285-b-neighbouring-vacua\appH-microscopic-proofs-spliced-r2.tex`
- `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\285-b-neighbouring-vacua\namcg-spliced-r2.bib`
- `C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\gk285r2.py`
