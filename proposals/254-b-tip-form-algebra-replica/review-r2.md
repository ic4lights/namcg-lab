VERDICT: ACCEPT | MILESTONE: M2 | FLAGS: none | PROGRESS: improving | OPEN: 0/0

## Verdict
All eight r1 findings are resolved, the two declared deviations from my snippets are more accurate than my wording, the new two-sided-block sentence checks out by hand and in an independent numerical run at off-default values, every reproduction artefact re-runs byte-identically, and the 3(b) obligation is met by the agreed route. So this is a final M2 ACCEPT, no longer PROVISIONAL.

## Source reading
- **Coverage:** certified 4-pass scan of fc20cb3a + delta attestation (3 hunks read in full). This is **not** a literal full scan of the current tree (rule 4).
- **Digest:** `make_digest --check` printed DIGEST CURRENT. Per the memory note this tells us nothing on a dirty tree, so I re-hashed. Live appH sha1 is `7aaf68cbafba727cf8f28688b60cfb18a9e159e7` (1,415,604 B), equal to PRE.
- **The four attestations:** I read `scratch/gk252/scan-attestation-{1,2,3,4}-of-4.md` in full. Together they cover:
  - appH L1–2460, L2421–4920 and L4881–7357, all on sha1 `fc20cb3a…`;
  - the 29 non-appH files, totalling 420,040 B.
- **Delta attestation:**
  - `git diff -U0 -- chapters bib` shows exactly three hunks, all in `chapters/appH-microscopic-proofs.tex`: `@@ -2255 +2255,3`, `@@ -2369,0 +2372,147` and `@@ -3087 +3236`.
  - `git status --untracked-files=all -- chapters bib` shows only appH. bib is clean against HEAD.
  - The 29 other `.tex` files still total 420,040 B, matching the pass-4 manifest. There are 30 `.tex` files in all.
  - `scratch/integrator-backup/252-b-stationarity-derivation/chapters/appH-microscopic-proofs.tex` has sha1 `fc20cb3a9474460171788328fc63ee75102df0d5` and equals `HEAD:` after EOL normalisation. The byte difference is CRLF in the working tree against LF in the index.
  - Because the diff is pure, every line of the current tree outside the three hunks is content the scan certified.
- **The three hunks, read in full and checked against the attestations:**
  - **Hunk 1 (L2255–2257):** the qualifier "as written there and therefore not normalised as a replica of Tr ρ_D^n". This discharges pass 1 finding 1.
  - **Hunk 2 (L2372–2518):** the 252 normalisation paragraph and the 253 displacement paragraph. The clause "the criterion Y=λI and the family P=½A₁(I+λA₁) recorded above … are statements about the class as written" reaches pass 1 finding 2 (L2355–2361).
  - **Hunk 3 (L3236):** the in-place correction. It qualifies the response through its next sentence, which deals with pass 2 finding 1 as the 252 reviews accepted.
  - **Still open, and untouched by 254:** pass 2 finding 2 (L3245 area, "returns the formula of that paragraph") and the routed author items (L1514–1520; L4104/L4193).
  - **Consistency with the 254 payload:**
    - (a) "the paragraph on the normalisation" resolves to the 252 paragraph, which displays (1/n−n)P̃_n and the proviso that the continuation be "regular at n=1 term by term in 1/n−n".
    - (b) "The preceding paragraph assumes a tip carried by a displacement u" matches 253 ("P(X)=DA(X)[u]"), and 253 disclaims identifying the cover's tip.
    - (c) The 252/253 "finite N" scopes and 254's "infinite matrix size" are disjoint, so there is no contradiction and no PRIOR-CLAIM-ERROR.
    - (d) No attestation finding bears on any claim in the payload.
- **Judgement on the route:** sufficient for a final M2 verdict. It follows the ordinal-158 and item-252 precedent. 3(a) is not due, since the next rotation scan is at ordinal 172. 3(c) is not triggered, since no definition, assumption, scope or status passage changes.
- **Also re-read for r2:**
  - appH L2203–2205 (B label);
  - L3301–3327 (Rényi trace: c_r=c+r/n, the column sum, c_A=N_tot/6, "With the sum over ℓ as for the commutative cone");
  - the splice boundary, POST L2519–2606.
- Nothing was unreadable.

## Claim under review
- **Claim:** unchanged from r1, with the review's narrowings, plus one new sentence:
  - the ln K coefficient is −(c_s−c_r)²/4 for every block (r,s) of w, within these checks;
  - so the continued first-order response carries (1/24)(1/n−n) ln K per column;
  - and 1−n∂_n at n=1 assigns (1/12) ln K per component, against the finite 1/6.
- **Original target:** the Problem B missing step, δS_D=0 derived from the matrix dynamics for the allowed fixed-volume variations.
- **Ledger label, verbatim** (appH L2203–2205): "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. The first-law identity is established, but the stationarity condition for the tensor block is not derived."
- **Agreement:** ch17 and the ledger agree. The critical-path set is A, B, C, D1, E, F, G-derived and N; H, I and J are optional.

## Checks performed
**Reproduction pack (direct; every output matches):**
- `verify254_r2.py`: 21 PASS, 0 FAIL, 4 controls, rc 0, 233 s. The output is identical to the pinned `verify254_r2_output.txt` apart from the runtime line.
- `verify254.py` (r1 pack): 49 PASS, 0 FAIL, 10 controls, rc 0. Identical to the pinned output apart from the runtime line.
- `make_src_r2.py` + `reflow_src_r2.py`, re-run on copies in my scratchpad: `payload_src_r2.tex` sha1 `a43551d3…`, which reproduces.
- `gen_payload_254_r2.py`: output identical to `gen_output_r2.txt`.
  - Guards CLEAN, all controls fired, including the review-wording guard (14 phrases present, 10 absent).
  - INS `ed874505…` / 7,701 B / 84 CRLF.
  - POST `4346586c…` / 1,423,305 B.
  - Anchor PRE L2519 → POST L2603.
- `check_quoted_254_r2.py`: PASS, 4 controls fired.
- `payload_kit selftest`: PASS (23 controls).
- Certificate (scratch outside the repo):
  - rc [0,0,0,0];
  - 0 undefined references or citations, 0 multiply defined;
  - Overfull total 0 (max 0.000pt);
  - 597 pp; probes 1/1;
  - diff --check rc 0, and its control fired;
  - CERT PASS.

**My own mechanics:**
- POST recomputed with my own splice `pre[:i]+payload+pre[i:]`: `4346586cce850c3db2e9ca5bae728066a064f5ce`, 1,423,305 B. ✓
- Anchor count 1, preceded by a blank line.
- The payload is ASCII, with 0 bare LF and 0 lone CR, and ends with CRLF CRLF, so the blank-line join is preserved.
- 0 `\label`, 0 `\cite`; the only reference is `\ref{ass:EE}`. One status sentence. No process language (grep).
- The markdown block equals `payload_src_r2.tex` except for the trailing blank line, which markdown cannot show. The generator file is canonical.
- The tree and proposal artefacts were unchanged after all the runs.

**Re-derivations by hand (new or changed claims):**
- **F8 / continuation.**
  - Σ_{r,s=0}^{n−1}(s−r)² = n²(n²−1)/6.
  - f(n) = (1/n)·(1/n²)·(−¼)·n²(n²−1)/6 = (1/24)(1/n−n).
  - f(1)=0 and f′(1)=−1/12, so (1−n∂_n)f|₁ = +1/12. ✓
  - Like-for-like comparison: Σ_k −(k/2n)(1−k/n) = (1/12)(1/n−n), and (1−n∂_n) of that gives 1/6. ✓
  - The mod-1 identity (1/n)Σ_{r,s}g(|s−r|) = Σ_k g(k), with g(d)=g(n−d), confirms that per-block constants of −|a|(1−|a|)/2 reproduce the column sum.
- **Two-sided coefficient, independent numerics.** I used my own finite-difference script (`gk_two_r2.py`). This is a different method from the researcher's eigenvector Duhamel trace, and I ran it at values off the pack's defaults: t=3, |ℓ|≤150, K=500/1000/2000.

  | block | slope | prediction |
  |---|---|---|
  | (1.15, 1.95) | −0.1615 | −0.1600 |
  | (1.90, 1.30), negative twist | −0.0896 | −0.0900 |
  | (1.35, 1.35), adjoint | +0.0014, shrinking | 0 |

  The coefficient −(c_s−c_r)²/4 holds for large and negative twists, as the continuation over all n² blocks requires.
- **D-r2-1 ("infinite matrix size").** Correct. N is the number operator in this paragraph (X_cX_c†=2θ(N+c)) and in the Rényi paragraph, so "N=∞" would clash. Accepted.
- **D-r2-2 ("(1/n−n)P̃_n").** Correct. The 252 paragraph displays exactly this term and calls P̃_n "the contact operator", and "contact term" is used elsewhere for the Susskind–Uglum term. Accepted.
- **D-r2-3 (S4 wording).** The heat trace is formally infinite, but the sentence goes straight on to state the finite first variation that the argument uses. This was my own snippet. Accepted.
- **F1–F8, re-verified against the payload:**
  - S8 scope ("infinite matrix size with K Fock states kept"; "and they do not derive Assumption~\ref{ass:EE}") ✓
  - S4 ✓
  - S6 verbatim ✓
  - S1 (with D-r2-1) ✓ and S2 ✓
  - S3 (with D-r2-2) ✓
  - S5: both "within these checks" ✓
  - S7 ✓
  - F8 is stated cleanly in proposal §3 and machine-checked (F1–F9) ✓
- **Not independently verified:** the continuum Aharonov–Bohm Born-series literature. It is not cited and nothing rests on it.

## Findings
- **None blocking, major or required.**
- **Record only (no action required; the accepted text stands as is):**
  - **R1.** "Since the operators of the paragraph on the normalisation … are polynomials of degree two in the background": the degree-≤2 property is established in the preceding (253) paragraph for the same normalised class, not in the 252 paragraph. The statement is true as an attribute of those operators. A future edit could point to "the preceding paragraph". This was not raised in r1 and does not block.
  - **R2.** The title says "cover of Tr ρ_D^n", while the body says correctly that w realises (Tr ρ_D^n)ⁿ, which has the same entropy. This is consistent with 253's usage.
  - **R3.** Consecutive Problem B paragraphs close with the same status sentence. This is house style, a pattern pass 1 finding 15 already noted.

## Scope of what is established
**Proved exactly** (infinite matrix size, constant Θ, w, Gaussian order):
- the identity for A(w) and the partial-trace formula;
- the tree-level classification (Yang–Mills term, rotation-covariant displacements): u is not a zero mode, its image sits at the tip, the dilation is the only real zero mode, and the imaginary directions are gauge;
- one-loop heat-trace stationarity of X along finitely supported displacements;
- the continuation (1/24)(1/n−n) → +1/12, given the per-block coefficient.

**Numerical within these checks, with a continuum derivation:**
- the transported part has no area term;
- the per-block coefficient −(c_s−c_r)²/4, now covering two-sided and negative twists;
- the exact responses converge in K.

**Conditional consequence:** item 252's regularity premise fails for w, and item 253's identities do not give w's entropy through its tip.

**Classification:** an identification plus a bounded no-go. PROGRAMME-CONDITIONAL; nothing DERIVED on the critical path. Problem B remains OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. No label change; not a breakthrough. M2 because the package rules out, within its class, the route ranked first by review-253-r3, and so redirects the target.

**Exact no-go class:** H1–H7 + infinite matrix size + the heat-trace-constant level.

**Ranked open relaxations** (unchanged from r1):
1. The all-order relative-twist (bifundamental) block responses of w under the pull-back transport rule, evaluated on δρ=0 directions. This is ungated and the top avenue. It must not expand to first order in Δ.
2. Nonconstant Θ via ww†=Φ(J).
3. Θ adjusting with n, using the exact tip-localised tree violation.
4. Finite matrix size, which quantifies the ~ln K_max/12 gap rather than removing it.
5. An edge-mode reading of the bifundamental blocks.
6. Record only: non-rotation-covariant displacements, the cubic term, and dilation boundary terms.

## Recommended disposition
Integrate as-is.

**Exact edit for the integrator:**
- **File:** `C:\Users\redgi\Projects\namcg-lab@gpu\chapters\appH-microscopic-proofs.tex`, which must have PRE sha1 `7aaf68cbafba727cf8f28688b60cfb18a9e159e7` / 1,415,604 B.
- **Insert:** the bytes of `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\254-b-tip-form-algebra-replica\payload_r2_crlf.tex` (sha1 `ed87450577353fb71a2095f1475f620072acddea`, 7,701 B, 84 CRLF), placed immediately before the unique line `\paragraph{The interface-deformed cone operator (model classification; not closure).}` (PRE L2519). That is `post = pre[:i] + payload + pre[i:]`, with i the byte offset of the anchor.
- **Expected POST:** sha1 `4346586cce850c3db2e9ca5bae728066a064f5ce`, 1,423,305 B. This is byte-equal to `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\254-b-tip-form-algebra-replica\appH-spliced-r2.tex`. The payload occupies POST L2519–2602 and the anchor moves to L2603.
- **No other file changes:** no bib, no label, no status line.
- **Afterwards:** run `python scripts/build_check.py`. Expect 0 undefined, 0 multiply defined and 0 Overfull above 2pt.

## Corrected snippet
None required.

Gatekeeper r2 check script: `C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\gk254\gk_two_r2.py`
