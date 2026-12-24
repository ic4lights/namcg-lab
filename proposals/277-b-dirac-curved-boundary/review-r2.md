VERDICT: ACCEPT | MILESTONE: none | FLAGS: none | PROGRESS: flat | OPEN: 0/0

## Verdict
I accept the package. The two required wording fixes from review-r1 are applied verbatim and are the only changes. The corrected √2 relative bound re-derives exactly, the pack and certificate reproduce byte-for-byte, and the item-273 supply carries "at first order about the constant block" everywhere. PROGRESS is flat only because review-r1 already had 0 blocking or major findings. Both required minor findings are now closed and none was reopened.

## Source reading
Digest + targeted reads; this is not a full scan.
- **Scan triggers.** 3(a) is not owed at ordinal 191. 3(c) does not apply: the payload is one conditional appH paragraph and changes no definition, assumption, scope or status passage, which review-r1 also concluded.
- **Live pins, re-hashed.** appH is `0c4fe5b56f89299d0db2ec70bf1366f1cf1bf086`, 1,558,052 B. bib is `2773ecfe179dcf7de3884ed17a9f6cba53962bec`. Both match.
- **Working tree.** It is dirty only from the accepted, uncommitted integrations, as expected. `chapters/` and `bib/` were unchanged after all my runs.
- **Re-reads.** The PRE hash equals the one in round 1, so the appH and ch17 passages read in review-r1 are byte-identical. Their reading carries over.
- **Read this round:** review-r1.md, proposal-r2.md, f8b_r2.py, the r1→r2 source diff, the generator's write targets, and the anchor context.
- **Unreadable files:** none.

## Claim under review
- **The claims are R1–R4 as in review-r1.** The only change is R2: the general-Σ relative bound is now ‖χWw‖ ≤ √2 κδ/(1−κδ) ‖K_prod w‖ + C‖w‖, with Kato–Rellich for κδ < √2 − 1.
- **Tier wording.** R3 and R4 are described as resting on "only sketched" trace-norm estimates.
- **Original target.** Problem B, Missing step (appH L2225–2234). Ledger, verbatim: `Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL.` ch17: "CRITICAL PATH; OPEN."
- **What this package covers.** Only the item-273 n_D > 0 Dirac premise, at first order about the constant block.

## Checks performed
**Diff (direct).** `diff payload_src_r1.tex payload_src_r2.tex` gives exactly 4 hunks, all inside the review-r1 snippets:
- the √2 clause;
- the `\frac{\sqrt2\,\kappa\delta}{1-\kappa\delta}` display;
- the `\kappa\delta<\sqrt2-1` threshold;
- "are only / sketched here." and "are sketched, not written out."

There is no reflow and no other change. My own extraction of the three `latex` fences from review-r1.md matches:
- the old fence is present in r1 and absent in r2;
- both new fences are present exactly once in r2;
- the inline closer replacement is present once.

`outlined` and "standard ones" are absent. The only remaining `\tfrac12` is the existing −½ in the W formula.

**Bytes.** payload_r2_crlf.tex is 9,622 B:
- 106 CRLF, 0 bare LF, 0 bare CR, ASCII only;
- 3 literal `<` and 0 `&lt;`, `&gt;` or `&amp;`;
- equal to the LF source converted to CRLF plus one trailing CRLF.

**Item-273 qualifier.** The payload reads "For the balls of the paragraph on the Adler--Zee split, at first order about the constant block, this is the value that paragraph takes for n_D>0". The closer scopes the result to "the constant block and first order about it". In the record, proposal-r2 L24–26, L36, L112 (C8), L347 and L405 all carry the qualifier, and L405 gives the required ledger/frontier wording.

**Re-derivation of the changed claim (independent).**
- Diagonalise M = R diag(m₁, m₂) Rᵀ and rotate the tangential gammas. Then Γ(M⊗1) has ΓΓ† = (m₁² + m₂²)·1, so its operator norm is exactly √(m₁² + m₂²) ≤ √2 max|mᵢ| ≤ √2 κδ/(1−κδ).
- The last step uses that x/(1−x) is monotone on [−κδ, κδ] and that κδ/(1+κδ) < κδ/(1−κδ).
- The bound is attained for umbilic 𝔨 as u² → δ.
- The chain then closes through ‖∇w‖ ≤ ‖K_Σw‖ + c_Σ‖w‖ (Lichnerowicz) and ‖K_Σw‖ ≤ ‖K_prod w‖ (the norm identity), with W₀ bounded.
- The threshold is √2x/(1−x) < 1 ⇔ x < √2 − 1. At x = √2 − 1 the value is exactly 1.

**Scripts.**
- **f8b_r2.py:** rc = 0, output byte-identical to f8b_r2_out.txt, ALL PASS. G0–G6 pass, and teeth T1–T3 fired.
- **My off-default check** (numpy, seed 12345, 20,000 non-umbilic draws, κδ ∈ {0.01, 0.2, 0.4142, 0.9, 0.999}):
  - operator norm = √(Σmᵢ²) to 1e-9 on every draw;
  - maximum ratio 1.40204, which is ≤ √2;
  - attainment exactly √2 at κδ = 0.05, 0.3, √2 − 1 − 10⁻⁶ and 0.8.
- **make_payload_r2.py:** rc = 0, output byte-identical, and all three .tex hashes unchanged. It writes only into the proposal folder.
- **`payload_kit.py selftest`:** SELFTEST PASS, 23 controls.

**Independent POST** (my own slicing):
- The anchor occurs once, preceded by `CONDITIONAL.\r\n\r\n`, at PRE L4063.
- INS is `b6f4ef57502ae95c2f5eda62e949638b3702f94c`, 9,622 B.
- POST is `c2bc9e9f45bbe4480d0aa74c5e59d8960c5b0ca5`, 1,567,674 B. It is byte-equal to appH-spliced-r2.tex, with the anchor at POST L4169 and Δ exactly 9,622 B.

**Certificate** (my run, out of repo): CERT PASS.
- rc = [0,0,0,0]; 0 undefined citations or references; 0 multiply defined; 0 bibtex warnings.
- Overfull hbox: total 0, max 0.000pt; 637 pages.
- All 5 probes hit once. I added a fifth probe, "at first order about the constant block, this is the value".
- git diff --check: rc = 0, and the control FIRED.

**Literature:** none cited, and no bib change.

## Findings
1. **Review-r1 finding 1 (√2 relative bound): resolved.** The snippet is applied verbatim and is backed exactly by G1–G4 and by my re-derivation. The umbilic sharpening stays in the proposal only, as directed.
2. **Review-r1 finding 2 ("outlined" wording): resolved.** The text now reads "only sketched here" and "sketched, not written out".
3. **Review-r1 note 3: resolved in the record.** The pack note now gives 259 for round 1 and 269 for round 2.
4. **Review-r1 note 4: resolved.** The qualifier is kept in the payload and in every mention in the record.
5. **Review-r1 note 5: unchanged and acceptable.** Items 259, 273, 274 and 275 are not edited, and each remains true of its own paragraph.
6. **Severity: note.**
   - *Location:* f8b_r2.py G6.
   - *Finding:* the random-spinor spot check peaks at 0.8948, far below √2, so G6 does not test sharpness.
   - *Reason:* the exact checks G1 and G2 carry that load, and my optimised operator-norm check reaches 1.40204 → √2.
   - *Required action:* none.

## Scope of what is established
Unchanged from review-r1 except for the corrected constant.
- **Exact:**
  - R1 for every smooth closed Σ in a hyperplane at the constant block;
  - the T-parity selection rule.
- **Proved, given standard functional analysis:**
  - the product operator;
  - Kato–Rellich with √2κδ/(1−κδ), for κδ < √2 − 1;
  - the gluing lemma, giving existence, independence of the cut-off and δ, and unit speed;
  - the frozen-domain identification.

  So the C9 obstruction does not arise for curved closed ∂D at the constant block.
- **Derived within the class, with only sketched trace-norm estimates:**
  - R3: T_n = (n²−1)/(6n)·A_G/(4πs) + O(1), with no s^{-1/2} term and no s^{-1} ln s term;
  - R4 for the transition matrix and for L = 1 − 2N̂N̂ᵀ.
- **Effect on item 273.** This supplies the item-273 n_D > 0 Dirac premise for the balls only at first order about the constant block.
- **Classification and status.** PROGRAMME-CONDITIONAL. Problem B stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. No label change, and no milestone.
- **Not established:**
  - nonconstant backgrounds at finite amplitude;
  - second order and s⁰;
  - the Dirac s^{-1/2} kink coefficient;
  - P, or L₀ with a jump;
  - edge modes and Moyal corrections;
  - matrix-state selection;
  - deriving ass:EE.
- **Remaining avenues, ranked:**
  1. Finite-amplitude nonconstant backgrounds for the item-273 class, using R1/R2 plus the item-275 straightening.
  2. The Dirac c_{-1/2} for L = 1 − 2N̂N̂ᵀ, using the product reduction.
  3. Writing out Lemmas L and U in full, which would remove "sketched".
  4. Matrix-state selection, gated by A.
  5. Second order and s⁰.
  6. P, or L₀ with a jump.

## Recommended disposition
Integrate as-is, as ordinal 191.

**Integrator instructions:**
- **File:** `chapters/appH-microscopic-proofs.tex` only. bib is untouched and must remain `2773ecfe179dcf7de3884ed17a9f6cba53962bec`.
- **PRE:** sha1 of the raw bytes `0c4fe5b56f89299d0db2ec70bf1366f1cf1bf086`, 1,558,052 B. Re-hash before splicing and stop if it differs.
- **Anchor:** `\paragraph{The interface-deformed cone operator (model classification; not closure).}`. It must occur exactly once, at PRE L4063, preceded by `CONDITIONAL.\r\n\r\n`.
- **Method:** pure insertion, by canonical splice `post = pre.replace(anchor, INS + anchor, 1)` on bytes. INS is the bytes of `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\277-b-dirac-curved-boundary\payload_r2_crlf.tex`, sha1 `b6f4ef57502ae95c2f5eda62e949638b3702f94c`, 9,622 B, CRLF, ending in a blank line. Nothing is replaced.
- **POST:** sha1 `c2bc9e9f45bbe4480d0aa74c5e59d8960c5b0ca5`, 1,567,674 B. The anchor moves to POST L4169, and the result must be byte-equal to `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\277-b-dirac-curved-boundary\appH-spliced-r2.tex`.
- **Afterwards:** run `python scripts/build_check.py`, then `make_digest.py`.
- **Ledger and frontier lines:** must read "item-273 n_D > 0 Dirac premise supplied at first order about the constant block (balls; transition matrix / L = 1 − 2N̂N̂ᵀ; extension constructed, no H_loc; trace-norm estimates sketched)". They must never say "premise supplied" without that qualifier, and must make no B status change.

## Corrected snippet
None required.
