VERDICT: ACCEPT | MILESTONE: none | FLAGS: none | PROGRESS: improving | OPEN: 0/0

## Verdict
I accept the r3 package. Its only change from r2 is snippet E, applied once (ignoring whitespace) inside a re-wrapped paragraph 4. That closes m4, and every mechanical check reproduces bit for bit.

## Source reading
Digest + targeted reads (revision round, protocol 5).
- No full scan was needed. Rule 3(a) does not apply: ordinal 201 is not a 5th item, since 200 was the last integrated. Rule 3(c) does not apply either: no definition, assumption, scope or status passage of the manuscript changes.
- Live `chapters/appH-microscopic-proofs.tex` re-hashed at 3aa45e0ba8ae645d9308567a0eee02d87d2afe94 / 1607401. This equals the POST of ledger item 200 and the PRE pin.
- Read in full: `proposal-r3.md`; the m4 and snippet E parts of `review-r2.md` (sha1 03a3d6fb…, matches the pin); the r2→r3 diff of the payload source; and the Problem B ledger-label lines (appH L2356–2359).
- Files I could not read: none.

## Claim under review
The claim is a bounded obstruction with a classification sub-lemma, unchanged since r1/r2. Take normal-dependent boundary densities ∮Y(u,m,u,m)dA_G that are pointwise in ω, quadratic in u∧m and covariant under joint O(4). If they keep the constant blocks stationary, they can only shift c→c+κ(ρ)/3. That is the item-270 class, so they do not supply the further first-order contribution the L_UV² defect needs.

Target: Problem B. Current ledger text, verbatim: "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. The first-law identity is established, but the stationarity condition for the tensor block is not derived."

## Checks performed
1. **Diff.**
   - `diff payload_src_r2.tex payload_src_r3.tex` changes lines 68–75 only, all inside paragraph 4.
   - My own whitespace-normalised check: "covariant under the joint rotations," appears once in r2 and zero times in r3. "covariant under the joint transformations of \(\mathrm O(4)\)," appears once in r3. Applying E to r2 equals r3 (True).
   - Block equality across the four `\n\n` blocks: [True, True, True, False], so paragraphs 1–3 are byte-identical.
   - The r3 source is ASCII, has no CR, and its longest line is 138 (the `\paragraph` title, as before). "rotation" no longer appears anywhere in the payload.
2. **m4.** The scope sentence now names `\mathrm O(4)`, the same group as the snippet A hypothesis ("transformations of O(4) that act on the chart and the matrix index together"). It also matches snippet D's det −1 reflection for Pf<0. `\mathrm O(4)` now occurs twice in the payload: the hypothesis and the scope. The SO(4)-only Pf<0 class is now left uncovered, as required, under "regulator data that break the joint covariance" and open avenue 1. m4 is closed.
3. **Mechanics.**
   - `payload_kit.py selftest`: SELFTEST PASS (23 controls).
   - `build_src_r3.py`: rc 0; source sha1 86ec4ea6… / 7676 B; max line length 138.
   - `make_payload_r3.py`: rc 0. Its output is byte-identical to the shipped `make_payload_r3.out` (a8010fb1…). It prints 30 CTRL-FIRED lines, including the new `snippet-E-applied`, `r3-only-E` and `rewrap-paragraph-4-only`.
   - **My own POST.** The anchor `\paragraph{Replica insertion identity (conditional; not closure).}` occurs exactly once, at PRE line 4925, preceded by `\r\n\r\n`.
     - INS = CRLF(src) + `\r\n` = 2b22cab0e041fd989d4f4846bb2bc83e02686ad1 / 7753, equal to the on-disk payload.
     - POST = 8144b31ba4c0dbfc18103e0104f262da6f98c735 / 1615154, equal to the on-disk spliced file.
     - The splice adds no new triple CRLF.
     - Byte count: 1607401 + 7753 = 1615154 (r2 INS 7727 + 26).
   - **Cert.** Run in the scratchpad `gk287r3cert`; it printed CERT PASS.
     - Spliced file hash 8144b31b…; rc [0,0,0,0].
     - 0 undefined and 0 multiply-defined references; 0 bibtex warnings.
     - **Overfull hbox total 0, max 0.000pt.**
     - 655 pages, 4595238 B.
     - Probes 1/4/1; the diff-check control fired.
4. No mathematics changed, so the r1/r2 re-derivations stand. The only change is the scope wording, which I checked against the hypotheses directly.
5. There are no new labels, citations or status vocabulary beyond the single closing "PROGRAMME CONDITIONAL" sentence. The working tree is unchanged by my runs, apart from regenerated proposal-folder artefacts that hash identically.

## Findings
None. m4 is closed. M1 and m1–m3 stayed closed (paragraphs 1–3 are byte-identical to r2).

## Scope of what is established
Unchanged from review-r2, with the scope wording now exact.
- **Established (derivation within the class):**
  - the quadratic Yang–Mills fluctuation density is first-derivative and algebraic in ω;
  - χ-rescaling gives only an isotropic t ∝ G;
  - a change of presentation adds nothing to dS_D;
  - the stabiliser classification {scalar, Ricci, W₊, W₋};
  - the two universal constraint relations.
- **Bounded obstruction**, under its hypotheses: the Poisson limit, the Euclidean section, the Yang–Mills term, first order, the stated balls/two-jets, and densities that are pointwise, quadratic in u∧m and jointly O(4)-covariant. Within that class, f₊ = f₋ = 0, and only the c+κ(ρ)/3 class survives.
- **Not covered:** SO(4)-only densities on Pf<0, and the items listed in the payload.
- **Labels:** PROGRAMME-CONDITIONAL. Problem B stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL.
- **Open avenues, ranked:**
  1. covariance-breaking regulator or cut data, including SO(4)-only (A-gated);
  2. covariance-changing state families (settle the overlap with 271 first);
  3. Gauss-law edge and contact terms (F-coupled);
  4. non-pointwise terms;
  5. ABCH-type extrinsic-curvature terms;
  6. harmonics with l≥4 (lowest priority).

## Recommended disposition
Integrate as-is, as ordinal 201.

**Integrator instructions.**
1. Re-hash live `chapters/appH-microscopic-proofs.tex`. It must equal 3aa45e0ba8ae645d9308567a0eee02d87d2afe94 / 1607401; abort otherwise.
2. Confirm that the anchor `\paragraph{Replica insertion identity (conditional; not closure).}` occurs exactly once (PRE line 4925).
3. Insert `proposals/287-b-kref-normal-boundary/payload_r3.crlf.tex` (2b22cab0e041fd989d4f4846bb2bc83e02686ad1 / 7753) immediately before the anchor, using canonical `replace(anchor, payload+anchor, 1)`. Nothing is deleted.
4. The result must equal 8144b31ba4c0dbfc18103e0104f262da6f98c735 / 1615154: payload at POST lines 4925–5000, anchor at POST line 5001. Keep CRLF and no BOM.
5. Run `python scripts/build_check.py` with the 2pt Overfull threshold, then refresh the digest. Do not commit.

**Ledger wording (item 201).**
"201 - 287-b-kref-normal-boundary (researcher; r3 ACCEPT). Problem B (OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL; unchanged). Rounds 3 (r1 AWRR snippets A-D; r2 AWRR m4 scope 'joint rotations' -> joint O(4), snippet E). MILESTONE none. appH, before 'Replica insertion identity': paragraph 'Normal-dependent boundary densities and the L_UV^2 defect (derivation within the class; bounded obstruction; not closure)'. Pointwise, u^m-quadratic, joint-O(4)-covariant normal-dependent boundary densities that keep the constant blocks stationary reduce to c -> c+kappa(rho)/3 (item-270 class); traceless W_+/W_- parts are excluded at order l^4 (exact rank 12/14 at seven blocks, extended by algebraicity and an O(4) reflection). Does not compute K_ref boundary terms about nonconstant backgrounds, does not supply the cancelling first-order contribution, does not derive ass:EE. Open avenues: covariance-breaking/SO(4)-only data (A-gated), covariance-changing states, Gauss-law edge/contact terms, non-pointwise, ABCH extrinsic. POST 8144b31ba4c0dbfc18103e0104f262da6f98c735/1615154."

## Corrected snippet
None required.

Files:
- C:\Users\redgi\Projects\namcg-lab@gpu\proposals\287-b-kref-normal-boundary\proposal-r3.md
- C:\Users\redgi\Projects\namcg-lab@gpu\proposals\287-b-kref-normal-boundary\payload_r3.crlf.tex
- C:\Users\redgi\Projects\namcg-lab@gpu\proposals\287-b-kref-normal-boundary\appH-microscopic-proofs-spliced-r3.tex
- C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\gk287r3.py
