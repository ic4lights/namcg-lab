VERDICT: ACCEPT | MILESTONE: none | FLAGS: none | PROGRESS: improving | OPEN: 0/0

## Verdict
R1, R2 and F3 are applied word for word. My own r1→r2 diff shows nothing else in the payload changed. The new rank argument and the oblique-b remark are correct. Every reproduction, generator, splice and cert check matches the pack.

## Source reading
- **Mode:** digest plus targeted reads. This was not a full scan: the last 3(a) scan was at 212, the next is due at 217, and the payload changes no definition, assumption, scope or status.
- **Digest:** `make_digest --check` prints DIGEST CURRENT. On this dirty tree that is not evidence of freshness, so I re-hashed appH myself: 29d16eeef5a06d545306fbe46fc1fc2608a08d5a / 1699077, which matches PRE. Only `chapters/appH-microscopic-proofs.tex` is modified, as expected from integrations 209–212.
- **Read in full:**
  - review-r1;
  - the proposal-r1 → r2 diff;
  - `payload_src_appH_r2.tex`;
  - `verify_299_g.py`;
  - the appH Problem A ledger label (L12–19);
  - the 200 bytes before the anchor (the closer of item 212).
- No files were unreadable.

## Claim under review
**Claim.** The tangency set 𝒯 = {b_J·n = 0} has no effect on the 209 (iv) pairing at relative order |b|², uniformly, provided the f₀ = 0 chord-midpoint lines form a null set (for example, under nondegenerate tangency). The support condition can therefore be dropped. The paragraph also records:
- the size and location of κ's singular set;
- that the 212 cutoff is necessary;
- that 209 (vi)'s H_T reduces to slow variation up to 𝒯;
- conditional, and partly estimated, consequences for the replica data.

**Target.** Problem A, route (b), sub-problem 1, at first order. The ledger label at appH L16–17 reads verbatim: "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL."

## Checks performed
1. **The revisions are verbatim and nothing else changed.**
   - My own `diff` of the r1 and r2 sources gives exactly 3 hunks:
     - R2a and R2b in (ii);
     - R1 in (iii), split over 2 lines;
     - F3 in the quadrature sentence.
   - Each hunk matches the review-r1 snippets character for character.
   - A line-level comparison of the CRLF payloads (r1 vs r2) also gives 3 changed hunks.
   - CRLF(src r2) equals the payload byte for byte.
   - Read in context, the new (ii) and (iii) agree with (i), with the stadium sentence, and with the closer, which still lists points of 𝒯 where the curvature of ∂R along b_J vanishes as untreated.
2. **Rank argument (proposal only), checked by hand.**
   - The chord-midpoint set is {ω(z−b/2) = ½ = ω(z+b/2)}. Its Jacobian rows are ∂ω at the two endpoints, which are proportional to the two endpoint normals.
   - Since b is tangent at 𝒯, n(z+b/2) − n(z−b/2) ≈ S b, where S is the shape operator. This is tangential and nonzero whenever b·S b ≠ 0, so the rank is 2.
   - The set is therefore a codimension-2 manifold near 𝒯. Its projection to the (d−1)-dimensional space of transverse-line parameters has dimension at most d−2, so it is null. Sufficiency holds.
   - Away from 𝒯, for small |b|, positive reach excludes other chords of length |b|.
   - Depth check: the horizontal chord at y = c√(1−b²/4a²) has depth c|b|²/8a² = |b|²/8ρ, with ρ = a²/c. This matches.
3. **Oblique-b remark.** For an ellipse, the midpoints of parallel chords lie on the conjugate diameter, so the Euclidean distance is the normal depth divided by n·p̂. In general, a cubic term in the boundary graph shifts the chord midpoint tangentially by O(|b|²). Either way the distance is O(|b|²), which is all that the payload's "within a distance of order |b|²" asserts. This is correct.
4. **Reproduction pack and teeth.**
   - `verify_299_g.py` output is byte-identical to the shipped `.out` (sha1 46537366…). It ends "SUMMARY: 0 FAIL".
   - All three teeth fire:
     - T1, the tent boundary: depth/|b| = 0.300 = k/2, slope 1, so the O(|b|²) test fails.
     - T2, the wrong coefficient: relative deviation 0.500.
     - T4, the line offset by |b|: 45 of 4001 midpoints cross.
   - The r1 pack files are unchanged: `verify_299.py` a03d01b1, `verify_299.out` 4625f94d, offdef c28a07a0, `make_payload_r1.py` 27e04521. My r1 verification of those tiers therefore stands.
5. **Kit and generator.**
   - `payload_kit selftest`: PASS (23 controls).
   - `make_payload_r2.py`: output identical to the shipped `.out`, with 0 CTRL-DEAD.
   - The regenerated files reproduce the pinned hashes: src 59683599… / 9666, payload df7249cb… / 9723, diff 61d52f83….
6. **Independent splice.**
   - The full anchor `\paragraph{Missing step.}\r\nEither route of the Problem~A item of Section~\ref{sec:ch17-done}:` occurs once; the short form occurs 9 times.
   - INS df7249cba0764af0b05b59c0173dacfa9900cc96 / 9723.
   - POST 2cdae0f3bd229fb73a6650e369f64aed6dbcd0ab / 1708800, equal to the spliced file.
   - Insertion at line 2904, directly after the item-212 closer and its blank line.
   - The payload is ASCII, with no bare LF or CR, and ends in CRLF.
7. **Cert** (out-of-repo):
   - rc [0,0,0,0];
   - 0 undefined, 0 multiply-defined;
   - Overfull: 0 in total, 0 above 2pt;
   - 682 pp;
   - probe 1;
   - diff-check control FIRED;
   - CERT PASS.

   The working tree is unchanged afterwards.
8. **Tiering and labels.**
   - The closer tiers each part correctly: (i) is exact plus symbolic, (ii) exact, (iii) a uniform expansion plus quadrature, and (iv) an exact operator statement plus conditional consequences, with n = 2, 3, 4 as estimates.
   - The payload contains:
     - 0 `\label`;
     - 1 `\ref` (`ass:emergent-op`, which is valid);
     - 0 `\cite`;
     - no Status, OPEN or CRITICAL text.
   - It ends "close nothing in Problem~A". There is no label change.

## Findings
- **F1 (r1, major): resolved.** (iii) now states the hypothesis the proof actually uses, with nondegenerate tangency as a sufficient condition. That condition is now also justified in the proposal by the rank argument.
- **F2 (r1, minor): resolved.** The singular set is now placed at the chord midpoints, O(|b|²) from the tangency point. Tier G checks this and has working teeth.
- **F3 (r1, optional): applied.**
- **New findings:** none.

## Scope of what is established
**DERIVED within the class** (constant block, one Fourier mode, first order, b_J ≠ 0):
- the midpoint form of κ;
- the transverse-line lemma, 2εG₀ + O(ε³) with no inverse power of f₀;
- the uniform 209 (iv) pairing at O(|b|²) without the support condition, provided the f₀ = 0 chord-midpoint lines are null (sufficient: nondegenerate tangency);
- the stadium counterexample;
- that κ's singular set lies O(|b|²) from 𝒯, and that κ is in L^p for p < 2 but not in L²;
- that no bounded Ξ realises T_κ, so the cutoff is necessary;
- the cutoff-removal bound.

**PROGRAMME-CONDITIONAL:**
- 209 (vi)'s H_T, given slow variation up to 𝒯;
- the window contribution at relative order |b|Λ;
- the entropy tangency contribution at relative order (|b|Λ)², through R alone.

**Estimate:** the n = 2, 3, 4 near-𝒯 growth, under the transfer of the moment to oblique b.

Problem A stays OPEN / CRITICAL PATH for the matrix-derived label / PROGRAMME CONDITIONAL.

**Ranked avenues (unchanged from r1):**
1. Compute the oblique-b moment of K_n in the frozen cone for n = 2, 3, 4.
2. Compute the window kernel in an osculating-paraboloid frozen model.
3. Route target O1-a through ω-independence alone.
4. Treat degenerate tangencies.

## Recommended disposition
Integrate as-is.

**Integrator instructions:**
- **Ordinal:** 213.
- **Pin PRE:** sha1 29d16eeef5a06d545306fbe46fc1fc2608a08d5a / 1699077 B.
- **Splice:** insert `proposals/299-a-tangency-HT/payload_appH_r2.crlf.tex` (df7249cba0764af0b05b59c0173dacfa9900cc96 / 9723 B) immediately before the unique full anchor `\paragraph{Missing step.}\r\nEither route of the Problem~A item of Section~\ref{sec:ch17-done}:`. This is the canonical `splice_before`, after the item-212 closer and its blank line. Remove nothing.
- **Expect POST:** 2cdae0f3bd229fb73a6650e369f64aed6dbcd0ab / 1708800 B, identical to `appH-microscopic-proofs-spliced-r2.tex`.
- **Afterwards:**
  - run `python scripts/build_check.py`, expecting 0 Overfull above 2pt;
  - refresh the digest;
  - do not touch any status label.

**Ledger wording:** "213 (299-a-tangency-HT r2): appH, one conditional paragraph before A's Missing step. Tangency set 𝒯 in the first-order change of P_ω: exact midpoint form of κ; transverse-line lemma 2εG₀ + O(ε³), uniform as f₀ → 0; 209 (iv) pairing O(|b|²) without the support condition, provided the f₀ = 0 chord-midpoint lines are null (sufficient: nondegenerate tangency), with a stadium counterexample; κ singular at the chord midpoints O(|b|²) from 𝒯, κ ∈ L^p for p < 2, κ ∉ L², no bounded Ξ realises T_κ; 209 (vi) H_T reduced to slow variation up to 𝒯; conditional window bound |b|Λ, entropy (|b|Λ)² R-only; n = 2, 3, 4 near-𝒯 growth an estimate under the oblique-moment transfer. Problem A OPEN / CRITICAL PATH for the matrix-derived label / PROGRAMME CONDITIONAL; unchanged."

## Corrected snippet
None needed.

Files:
- C:\Users\redgi\Projects\namcg-lab@gpu\proposals\299-a-tangency-HT\proposal-r2.md
- C:\Users\redgi\Projects\namcg-lab@gpu\proposals\299-a-tangency-HT\payload_appH_r2.crlf.tex
- C:\Users\redgi\Projects\namcg-lab@gpu\proposals\299-a-tangency-HT\appH-microscopic-proofs-spliced-r2.tex
- C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\gk299r2\spl.py
