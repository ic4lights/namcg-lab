VERDICT: ACCEPT | MILESTONE: none | FLAGS: none | PROGRESS: improving | OPEN: 0/0

## Verdict
I accept r2. It applies my r1 snippets (a)-(d) and the F3 notation fix verbatim, plus one source reflow that only changes whitespace. Both major findings (F1, F2) and the minor ones (F3, F4, F5) are closed. The mathematics is the same as r1, and every pack, slicing and certificate check reproduces exactly.

## Source reading
- **Mode:** digest plus targeted reads. This is not a full scan.
- **Digest:** `make_digest.py --check` printed DIGEST CURRENT. On this tree that check proves nothing, because the tree is always dirty, so I re-hashed the pins myself:
  - live appH is b06c801a20df0400a88c6faff418020fa58f65dc, 1,451,393 B, which equals PRE;
  - live bib is 79a2d7dcac7824fde02fadbddb06d0afc9c9e68c, 42,924 B, which equals PRE.
  - Both hashes and `git status` were the same after all my runs. The dirty state is items 252-257, as expected.
- **Read in full for r2:**
  - review-r1.md and proposal-r2.md;
  - `diff payload_src_r1.tex payload_src_r2.tex`;
  - make_payload_r2.py;
  - the guard section of gen_payload_258_r2.py (L60-115);
  - verify_258_r2_E.py;
  - ch06 L124-131 (the `sec:ch6-modular` prescription);
  - the KSG extract L12-18 and L540-550.
- **r1 reading list:** it stands. The tree is unchanged since r1.
- **3(c):** not triggered. I confirm this. With F2 fixed, the paragraph asserts no reading of the ch06 definition. It states only that the J_μ projections are not the X^μ projections named there, and ch06 is untouched.
- **3(a):** not due (ordinal 173; next at 177). **3(b):** not applicable.
- **Unreadable files:** none.

## Claim under review
- **The claim:** unchanged from r1.
  - Exact J/ad superoperator identities.
  - A dictionary-free Jordan cut 1_R(J) at the constant block.
  - 𝒜^J_D carries item 257's ρ_D, giving a conditional L_UV² term of its replica entropy under H_loc and H_Λ.
  - Bounded comparisons with target-space blocks.
  - The ¼ad_C defect for nonconstant Θ.
- **What r2 corrects:**
  - the KSG reading (F1a);
  - the dominance condition on the size of D (F1b);
  - the ch06 relation (F2);
  - the notation (F3);
  - "replica entropy" (F4).
- **Target:** Problem B. Ledger, verbatim: "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. The first-law identity is established, but the stationarity condition for the tensor block is not derived."

## Checks performed
**Diff r1 → r2 (direct).** `diff` shows exactly five hunks: (c), F3, (d), (b), and (a) together with the reflow. Everything else is byte-identical.
- I compared each replacement with the review-r1 snippets, and each is verbatim.
- The reflow in make_payload_r2.py moves only the line breaks at "found⏎on", "where it grows" and "matrix⏎size". It is whitespace-only, so the typeset text is unchanged.

**F1 (a)/(b): closed.**
- KSG L547: the cap is {|m₁⟩⟨m₂| : m₁+m₂ > 2j cos α}.
- On HS, J_z|m₁⟩⟨m₂| = ½(m₁+m₂)|m₁⟩⟨m₂|. So the cap is 1_{(j cos α,∞)}(J_z), a Jordan-type half-line cut, and the text now correctly puts the extensivity in the matrix-basis regulator.
- The L_UV² form is stated to rest on H_Λ, and its persistence under a matrix-algebra regulator is "not shown".
- (b) correctly separates the identification and the s⁻¹ coefficient, which are independent of the size of D, from dominance, which needs Λℓ ≫ 1.

**F2 (c): closed.**
- ch06 L127-129 is "spectral projections of \(\hat X^\mu\) … after the dictionary".
- The new sentence distinguishes the J_μ projections from these and matches part (i). It is consistent with ch06 and redefines nothing.

**F3, F4: closed.** The payload now has `1_D(J_1,J_3,J_4)` and "replica entropy of \(\mathcal A^J_D\)".

**F5: closed (pack).** verify_258_r2_E.py:
- default and `--theta 1.3 --L 151` outputs are byte-identical to the shipped .out files;
- my own settings (θ, L) = (2.3, 201), (0.33, 75) and (0.05, 61) give 0 failures each;
- the maximum fractional shift is 0.494 / 0.494 / 0.300, so non-integer shifts are genuinely tested;
- CTRL1 differences are −0.0401 / 0.0190 / 0.0211, which depend on θ;
- CTRL2 is about 2.006 and fires.

E1f follows algebraically from E1e (Uᵀf(K)U = f(K)). It illustrates the analytic argument, as the proposal says, and is not a replacement for it.

**Reproduction pack (all matched).**
- `make_payload_r2.py`: six edits, each count 1. `payload_src_r2.tex` sha1 is 9099373f…, 9,224 B.
- `gen_payload_258_r2.py`: output byte-identical to gen_output_r2.txt. 37 FIRED (23 kit + 6 BCTRL + 8 XCTRL), 0 DEAD, guards CLEAN, counts 17/11/11/11.
- I checked the STALE regexes myself: each of the six fires once on r1 and zero times on r2. The NEED_R2 and r2need controls fire.
- `check_quoted_258_r2.py`: QUOTE-CHECK ALL OK, CTRL FIRED, CTRL2 FIRED.
- `payload_kit.py selftest`: SELFTEST PASS (23).

**POST, recomputed by my own slicing script.**
- The anchor `\paragraph{The interface-deformed cone operator (model classification; not closure).}` occurs exactly once, at PRE L2912, after a blank CRLF line. It is preceded by the item-257 paragraph.
- INS = CRLF(src) + CRLF: 246e163bff785f33fe6067e80aa449ccfbce0586, 9,328 B, 103 CRLF.
- appH POST: d7bb58c25fa587bd7c9a46f5735d19cff76e58ee, 1,460,721 B. No lone LF or CR, no BOM, and it is byte-equal to appH-spliced-r2.tex.
- bib POST = PRE + CRLF + entry: 512f1c1d1c5cf7470142920e3db3db9e0f2f9619, 43,314 B, equal to namcg-spliced-r2.bib.
- The bib insert and the spliced bib are byte-identical to r1.

**Citations.** `citecheck` on a scratch copy of the spliced bib: KarczmarekSabellaGarnier2014 VERIFIED (doi ok; arxiv ok). The key occurs once, and it is not in the live bib or chapters yet.

**Certificate** (out of the repo, both spliced files):
- hashes d7bb58c2… (1,460,721 B) and 512f1c1d… (43,314 B);
- rc=[0,0,0,0];
- 0 undefined, 0 multiply defined, bibtex Warning 0;
- Overfull total 0, max 0.000pt;
- 607 pages, probe 2;
- diff-check control FIRED;
- scratch trees removed;
- **CERT PASS**.

**Hygiene.**
- There is one closing status sentence: "Problem~B remains open and PROGRAMME CONDITIONAL."
- No label change, no closure claim, no process language.
- The source is ASCII-only. The longest source line is 142 characters, from r1, and the typeset text has no overfull boxes.

## Findings
none. F1-F5 from r1 are all re-verified as resolved, and the revision introduced no new issue.

## Scope of what is established
This is unchanged from review-r1, with the r2 corrections:
- **Exact:**
  - the J/ad identities;
  - at central C, the commuting J_μ and the Weyl intertwining 1_R(J) ↔ 1_R;
  - the midpoint-kernel lemma and the c = 0 selection;
  - X¹-interval blocks contain no slice field;
  - planar blocks are unitarily equivalent to the Jordan cut;
  - MI monotonicity, with h(0) = 1;
  - the ¼ad_C defect;
  - the KSG cap is a Jordan-type J_z cut.
- **Numerical:** the disc in-in block is extensive.
- **PROGRAMME-CONDITIONAL:**
  - the L_UV² term of 𝒜^J_D's replica entropy, on H_loc and H_Λ, with dominance requiring Λℓ ≫ 1;
  - the diamond reading, on `ass:emergent-op` and `ass:lorentzian`;
  - the coefficient, which is F-gated.
- **Problem B remains OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL.** No label change. Not M1 or M2, and not a breakthrough.
- **Bounded no-go class:** 1_I(X¹) interval blocks; constant block; Gaussian order; product structure.
- **Ranked open relaxations** (as in r1 and adopted in D7):
  1. a regulator supplied by the matrix algebra for the Jordan cut (decisive; KSG shows extensivity is the risk);
  2. the Jordan cut on the rank-4 Weyl pair;
  3. H_loc at the constant block;
  4. gauge invariance and the centre of 𝒜^J_D;
  5. Moyal and interaction corrections;
  6. non-product or coherent-state projections.
- **Separate follow-up:** a Problem G package to narrow appH exit (i) (PRE L6944) at the constant block.

## Recommended disposition
Integrate as-is, using the r2 artifacts only. The r1 hashes (INS 20529a2e…, POST 5e0fa39c…) are superseded.

Integrator instructions:
1. **`chapters/appH-microscopic-proofs.tex`**
   - PRE: sha1 b06c801a20df0400a88c6faff418020fa58f65dc, 1,451,393 B.
   - Payload: `proposals/258-b-relational-wedge/payload_r2_crlf.tex`, sha1 246e163bff785f33fe6067e80aa449ccfbce0586, 9,328 B, 103 CRLF. It ends with CRLF plus a blank CRLF line.
   - Anchor (exactly one occurrence, PRE L2912): `\paragraph{The interface-deformed cone operator (model classification; not closure).}`
   - Splice: `PRE.replace(anchor, payload + anchor, 1)`, inserted immediately before the anchor and directly after the item-257 paragraph.
   - POST: sha1 d7bb58c25fa587bd7c9a46f5735d19cff76e58ee, 1,460,721 B. Equivalently, it is byte-equal to `proposals/258-b-relational-wedge/appH-spliced-r2.tex`. The payload occupies POST L2912-3014 and the anchor moves to POST L3015.
2. **`bib/namcg.bib`**
   - PRE: sha1 79a2d7dcac7824fde02fadbddb06d0afc9c9e68c, 42,924 B.
   - Append CRLF, then `proposals/258-b-relational-wedge/bib-insert-r2-crlf.bib` (sha1 60ecc30853f7f0026807b06093b13915ae5b7e6b, 388 B).
   - POST: sha1 512f1c1d1c5cf7470142920e3db3db9e0f2f9619, 43,314 B, byte-equal to `proposals/258-b-relational-wedge/namcg-spliced-r2.bib`.
3. Abort if either PRE hash differs or the anchor count is not 1. Then run `python scripts/build_check.py`. No status labels are touched.

## Corrected snippet
None needed.
