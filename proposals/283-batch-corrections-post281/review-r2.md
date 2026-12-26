VERDICT: ACCEPT | MILESTONE: none | FLAGS: none | PROGRESS: improving | OPEN: 0/0

## Verdict
I accept package 283 r2. The three required fixes (C01, H13, H12) now say only what the accepted 282 paragraph and the Gaussian-entropy sentence establish. Every recommended item is in, either verbatim or with a deviation I judge justified (D6, D7, D8, D9). No label word changes. My own POST for all 10 files matches the pins byte for byte, and the compile certificate passes again.

## Source reading
- **Scan:** literal full scan at ordinal 197 (5 passes, `scratch/gk283/scan-attestation-{1..5}-of-5.md`). I read all five attestations in full.
- **Manifest:** I re-hashed all 31 entries of `C:\Users\redgi\Projects\namcg-lab@gpu\scratch\gk283\manifest-sha1.txt` (30 `chapters/*.tex` files plus `bib/namcg.bib`, sha1 and bytes) before and after running the reproduction pack. Both times 31/31 OK, so the scan stands for this ordinal.
- **Working tree:** `chapters/` contains exactly 30 `.tex` files, and the only uncommitted chapters hunk is the 75-line ordinal-196 hunk in appH. Bib is unchanged (`2773ecfe179dcf7de3884ed17a9f6cba53962bec`, 45195 B).
- **Targeted reads of the r1→r2 diff in spliced-r2 context:**
  - appH: definition L2190-2263; H12 site; H08/H09; H19 plus L4860 and L5127; H20-H22; H25 plus ch17 L111-112 and L283-302; H30; H31-H33; H34 plus ch03 L85-95; H35 plus appH L7846, L7861-7866 and the `\section` map (sec:status-F at L7065-8362); H16-H18 against the sibling disclaimers.
  - ch06: L28-56 and L136-152.
  - appG: whole file.
  - ch02: L448-462.
  - ch12: L376-410.
  - ch09: L370-400.
  - ch16: L262-272.

## Claim under review
- **Claim:** 52 corrections and scoping edits in 10 files. No new mathematics.
- **Critical-path problems touched by pointers or body text:**
  - A: "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL." (appH L16-17)
  - B: "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL." (appH L2278-2279)
  - C, D and F (body \ref edits only): heads at appH L5532, L5768 and L7069. Scan pass 3 checked these against ch17 L150, L340 and L414.
- None of these is changed. The ch17 completion criterion (A, B, C, D1, E, F, G-derived, N; H, I and J optional) is unchanged.

## Checks performed
- **Pins:** `items_src_r2.tex` 510620b7…, `make_payload_r2.py` 7d789150… and `post_check_r2.py` ef05b908… all match the proposal.
- **`make_payload_r2.py`:** rc=0. Output is identical, modulo EOL, to the shipped `make_payload_r2.out`: 52 items, all guards CLEAN, 25 CTRL-FIRED lines, 29 ref targets each defined once.
- **`post_check_r2.py`:** 10/10 OK (appH shows 32 hunks), CTRL-FIRED reverse-to-PRE, POST CHECK PASS.
- **`payload_kit.py selftest`:** SELFTEST PASS (23 controls).
- **Independent POST:**
  - I wrote my own parser and splice (scratchpad `C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\gk\indep.py`). It reads the live PREs, converts LF→CRLF, asserts each OLD occurs once in PRE and each NEW once in POST, and asserts no bare LF.
  - All 10 POST sha1/byte values equal the proposal table, and each is byte-identical to its `*-spliced-r2.tex`.
- **r1→r2 item diff:** changed items are exactly H08, H09, H12, H13 and C01. There are 25 new items. The other 22 are byte-identical to r1.
- **Status-vocabulary audit (my own):**
  - For every item, the counts of OPEN, CLOSED, CLOSED CONDITIONALLY, DERIVED, CRITICAL PATH, PROGRAMME CONDITIONAL/-CONDITIONAL, OPTIONAL, Status:, Priority: and Completion: are equal in OLD and NEW.
  - A broader closure-word scan flagged only three items:
    - H20: "establishes" → "resolves numerically", a downgrade.
    - H22: "given the numerically resolved", a downgrade.
    - H30: "retire" → "settle". The strength is the same, it remains scoped "only for this channel component", and "change no status label" is kept.
  - Rule 3 passes.
- **Certificate re-run** (scratch directory outside the repo):
  - pdflatex/bibtex rc=[0,0,0,0]; 0 undefined, 0 multiply defined; Overfull hbox total 0 (max 0.000pt); 647 pages / 4550403 B.
  - Probes: C01 1, H13 1, H12 1, Euclidean-preparation 2. Extra probes: "irreducible regular Weyl representation" 1 and "conjecture of Section" 1.
  - diff-check control FIRED; CERT PASS.
- **Re-derivations:**
  - **H35:** N = θg ∈ so(g) and N² = −cI. N has ± paired eigenvalues, so det N = c² > 0. But det N = (Pf θ)² det g < 0 for Lorentzian g. So K ≠ c g⁻¹, which is exactly appH L7846 (D = 4) and the general 2m-leaf statement at L7864. The old citation (L7866, the conjugate-coordinate class) is the one class where proportionality holds, so the correction is right.
  - **H12:** S of a Gaussian state depends only on its covariance, so it is invariant under a mean shift on a fixed region. Under Condition 4 the diamond moves, and the area term enters (appH L4745-4751). The fixed-region/fixed-algebra scoping is therefore exactly what is established.
- **Literature:** none added. citecheck is not needed because bib is unchanged.

## Findings
All earlier findings are re-verified under protocol 5.

- **P5-F1 / P1-F1 (C01): resolved.**
  - The pointer names the object ("a commuting dressing of the \(J_\mu\) and of its joint spectral projections, not of the algebra"), the class (within Hilbert–Schmidt distance of a Darboux tuple), the order (first order) and the input (selection).
  - "Not constructed" is kept.
  - D6 gloss: the appH L2191 definition requires [Y^μ,Y^ν] = iθ₀ constant and nondegenerate, and that the Y^μ generate an irreducible regular representation of the Weyl relations. The researcher's gloss "constant nondegenerate commutators in an irreducible regular Weyl representation" covers both conditions. The P5-F1 gloss dropped the second, so D6 is a justified correction. (It omits "self-adjoint", which is immaterial for a parenthetical gloss.)
- **P4-F1 / P1-F2 (H13): resolved.** It is verbatim P4-F1. The spliced context (appH spliced L8411-8418) reads correctly, with "commuting dressing" and "not of the algebra".
- **P2-F1 (H12): resolved.** It is verbatim P2-F1, and the context sentence was re-read.
- **P2-F2 + P3-F1 (H08, H09): resolved, verbatim.** Both are requirement statements only. "which the displayed microscopic action does not supply" and "Those inputs are not supplied" are kept, and nothing claims a source is available.
- **P2-F3 (H20-H22), P3-F2 (H19), P3-F3 (H24, H25, H28), P3-F4 (H29), P3-F6 (H23, H26, H27), P4-F2 (H35), P4-F3 (H34), P4-F4 (H31-H33), P4-F5 (H30), P1-F4 (H16, H17), P5-F3 (W01), P5-F4 (K01), P5-F5 (T05, rewrapped only) and P5-F6 ch16 L268 part (F03): applied verbatim.**
  - H19: L4860 "Fermion replica gluing" exists, and the forcing statement at L5127 is scoped to the matrix-built replica.
  - H34: `ass:aux-metric` is the flat scaffold (ch03 L87-94).
- **D7 (G03 declines "linearized"): justified.** ch06 Claim 1 (L34-39) states that first-order stationarity in small balls is equivalent to the semiclassical Einstein equation, G_{μν} ∝ ⟨T_{μν}⟩. "First order" there refers to the variation, not to linearizing the field equation. Inserting "linearized" would contradict ch06. The finding's substance, the conformal versus non-conformal scoping with the conjecture pointer to `sec:ch6-role` (L51-53), is adopted.
- **D8 (H25): justified.** `sec:ch17-bearing` (ch17 L111-112) contains the "Scalar exchange in the pure-trace truncation" paragraph and the β formula (L283-302). "The assumptions listed there" still resolves correctly.
- **D9 (H18 prefix): justified.** The bare corrected wording occurs at 17 sibling sites (L1451 … L1786). The prefix only secures uniqueness, and the text change is exactly P1-F5.
- **Deferred list.** It leaves nothing false that this package newly exposes:
  - P3-F5 and P4-F6 are status-closer consolidations and author-routed. H30 leaves the L8359 closer intact.
  - P1-F6 is pre-existing and needs a source.
  - P1-F7 and P3-F7 are duplicates.
  - P1-F3 and P5-F7 (the "Chapter~N" sweep) print correctly today, and that includes W01's retained "Chapter~6".
- **Informational, non-blocking, no action required:**
  - T05 "Under the assumptions above" is slightly diffuse, but it names its two assumptions explicitly.
  - H20 now uses "resolve" three times in two sentences. This is stylistic only.

## Scope of what is established
- **Proved or verified:** the corrections, re-tierings and reference repairs listed above, and no label change.
- **Not DERIVED, and no new PROGRAMME-CONDITIONAL result:** this is a consistency and scoping package.
- **Still OPEN:**
  - A: derivation of the selection S_h and construction of the algebra (momenta, state, centre, gauge invariance) beyond the first-order commuting dressing.
  - B: δS_D along covariance-changing, vacuum-character-preserving families. The H12 guard now points at this precisely.
- C, D, F, G and N are untouched in status.

## Recommended disposition
Integrate as-is.

**Integrator instructions** (ordinal 197; run alone):
1. **Pre-check.** Before splicing, assert live sha1/bytes equal PRE for each file:

| File | PRE sha1 / bytes | POST sha1 / bytes |
|---|---|---|
| chapters/appH-microscopic-proofs.tex | 3597d10035291fa224c7d302a8c02e3ead17b95a / 1587347 | a0582cdedd39f6b711b0d49c2ca081174da79a78 / 1589278 |
| chapters/ch06-entanglement-equilibrium.tex | 57ec752020f5bde1850c6d49cc81eeec11dd7458 / 25292 | 36b2a4de6f2d7bc564d6a0f235b614c683673906 / 25740 |
| chapters/appG-sector-entropy.tex | 07a9bae1eb30d1f83eb8db3922d1c7d090e55d6c / 3353 | 356470f268a381e42fee14cd20ac8d5b191c4bc8 / 3417 |
| chapters/ch16-falsifiers.tex | b33a575f0930ab471d011042f56c497c670e3d9a / 16834 | 782a93c845993b9be6d64120e2b8e4d86f482dce / 16880 |
| chapters/appE-rar-bridge.tex | ac5f76962a5ae3dd9f2743cc8d0c3afd92f1b8e5 / 14044 | 27fc388e6a124af2c46dcb9dff20585b19e73397 / 14068 |
| chapters/ch05-lorentz-decomposition.tex | eec2510729985aae7fc48614a434c466c6b485a9 / 16243 | fe6b354dd19eb270fe4b9bc2bb35c2b9fed3a9c9 / 16242 |
| chapters/ch01-geometrogenesis.tex | 63b868f62589f9e3aa18c438d51494df3dc0074c / 17296 | cc1093c3ea7ff48ce04c8192648f042d2d759d22 / 17268 |
| chapters/ch09-ultraviolet.tex | 52edd2741aa7deaf610976b215966197660c94c0 / 16556 | 8a7de91b75c789be23fa38c35dbb29185ccf6216 / 16637 |
| chapters/ch02-preliminaries.tex | 955f856bd76c6f7074f9864737bdaf482a02a7e3 / 23722 | 5656eaea0e323dbba378b1122c1d11d0772a66ad / 23781 |
| chapters/ch12-hbev.tex | bcca5fda01b6a0d505aaf92413422e2247b89119 / 16679 | 96572a2dcde0bdb5ffa70509feef5231c0c609b0 / 16688 |

   On any PRE mismatch, abort and return the package.
2. **Splice.** Copy each `proposals/283-batch-corrections-post281/<file>-spliced-r2.tex` byte for byte over `chapters/<file>.tex` (binary copy, with no EOL conversion). Equivalently, re-run `make_payload_r2.py` and copy its outputs.
3. **Post-check.** Assert each live file equals its POST sha1/bytes.
4. **Bib.** Assert `bib/namcg.bib` is unchanged at 2773ecfe179dcf7de3884ed17a9f6cba53962bec / 45195.
5. **Build.** Run `python scripts/build_check.py`. It must pass with no Overfull \hbox above 2pt; the PDF is restored by the script.
6. **Live check.** Run `python proposals/283-batch-corrections-post281/post_check_r2.py --live`.
7. **Digest.** Refresh it with `python scripts/make_digest.py`.

**Ledger wording** (append ASCII-only, CR-free, and make sure the block ends with `\n`):

```
## 197 - 283-batch-corrections-post281 (r2) - integrated
- Gatekeeper ACCEPT r2 after a literal 5-pass full scan at ordinal 197 (scratch/gk283, manifest 31/31 re-hashed).
- 52 corrections in 10 files (appH 35, ch06 2, appG 3, ch16 3, appE 2, ch05 2, ch01 1, ch09 2, ch02 1, ch12 1); bib unchanged.
- Scoping: ch06 and appH pointers to the Darboux-tuple paragraph now name a first-order commuting dressing of the Jordan operators and its joint projections, not the algebra; the G1 guard is restricted to a fixed region and fixed algebra; replica-source requirements stated as requirements only.
- Tier corrections: appG Jacobson step (conformal matter; conjecture otherwise), ch02 delta S_D = 0 as Assumption ass:EE with derivation in Problem B, ch12 "conditional derivation", ch09 IR theory under ass:EFT-a2 and ass:ECG, appH numerically resolved pair sum and fermion monodromy premise.
- Reference/label repairs: ass:aux-metric for g0 = eta, non-proportionality cited to sec:status-F four-coordinate and leaf-dimension statements, hard-coded Chapter/Appendix/Equation refs at the touched sites, process words removed.
- No status, priority or completion label changed. A, B, C, D, E, F, G, N remain as recorded in the problem-ledger appendix.
- Deferred: P3-F5/P4-F6 status-closer consolidation (author), P1-F6 citation, P1-F7/P3-F7 duplicates, Chapter~N sweep, m4 and R7 qualifiers (author).
```

## Corrected snippet
None required.
