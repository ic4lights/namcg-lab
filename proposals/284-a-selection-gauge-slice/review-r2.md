VERDICT: ACCEPT | MILESTONE: none | FLAGS: none | PROGRESS: improving | OPEN: 0/0

## Verdict
All five r1 findings are fixed: r2 contains exactly my five corrected sentences, verbatim, and nothing else in the payload changed. I re-derived the two changed claims, and both are correct. The splice, POST and certificate reproduce byte for byte.

## Source reading
Digest + targeted reads. This is a revision round under protocol 5. Only wording changed: no definition, assumption, scope or status passage is touched, so no full scan was needed. The tree is dirty only because accepted integrations have not yet been committed. I hashed PRE myself from the live file: `chapters/appH-microscopic-proofs.tex` is sha1 a0582cdedd39f6b711b0d49c2ca081174da79a78, 1589278 B, which matches the pin.

I re-read in full:
- appH L1328-1336 (the background gauge term and the ghost operator at L1334);
- appH L2236-2241 (Δ_K and the matrix Laplacian at L2239);
- the whole r2 payload source;
- the r1-to-r2 diffs of the proposal and of the payload source.

No file was unreadable.

## Claim under review
The claim is unchanged from r1. At first order, the Darboux-tuple cut and its region algebras depend on the selection weight h up to a positive factor. The supporting results are:
- the exact relabelling criterion, which holds when the relative symbol is affine symplectic, within the stated class;
- exact invariance under rescaling h;
- the first-order criterion u·Â = 0, which holds for all A only if h' ∝ h, together with an explicit witness;
- agreement of the dressings at leading derivative order;
- the selection is the Faddeev–Popov (FP) background-gauge slice, and gauge-weight independence does not extend to the selection's h.

**Original target.** Problem A, which asks to derive Assumption `ass:dictionary`. Its ledger label, quoted verbatim in r1 and unchanged: "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL."

## Checks performed

**1. Diff of `payload_src_r1.tex` against `payload_src_r2.tex`.**
- Exactly lines 15, 25, 31, 32 and 35 changed.
- Each new line matches my r1 snippet character for character: Y^μ index, εA, Δ_K sign, FP hypothesis, "for general backgrounds".
- No other line changed.
- The changes to the proposal markdown (Result, C6, C7, the claim-classification text) only align its prose with these fixes. None adds a claim.

**2. Re-derivation of the ghost-operator sign.**
- With ad^x_μ f = [x^μ, f] = iθ^{μα}∂_α f, one gets h_{μν} ad_μ ad_ν f = −θ^{μα}h_{μν}θ^{νβ}∂_α∂_β f = −Δ_K f. This matches L2239.
- L1334 gives the ghost operator as +Σ_l w_l[X_l,[X_l,·]], which becomes h ad ad when w is replaced by h.
- So Δ_K is minus the ghost operator, as the r2 text says.

**3. FP sentence.**
- It now carries the standard hypothesis: the quadratic action is invariant under the linearised gauge transformations (QT = 0, the setting of check F).
- It is restricted to gauge-invariant functions.
- This is consistent with L1333, which says gauge directions are zero modes only at stationarity.
- The conclusion (the cut is covariant and depends on h, so the independence does not extend) is unaffected.

**4. Remaining r1 findings.**
- Finding 3 (free index): fixed by Y_{h'}^μ − Y_h^μ.
- Finding 4: the witness is now stated for εA with ε small, matching the preceding sentence.
- Finding 5: "for general backgrounds" is consistent with the (2,3)-transverse case, where u·Â = 0.

**5. Mechanics.**
- `make_payload_r2.py` re-run: rc 0, output identical to the pack's `make_payload_r2.out` after EOL normalisation.
  - "snippets verbatim 5/5; lines changed [15, 25, 31, 32, 35]".
  - Snippet-verbatim control FIRED.
  - All kit guards CLEAN with controls FIRED; the backslash-survival and label-vocabulary guards are CLEAN with controls FIRED.
- `payload_kit.py selftest`: SELFTEST PASS, 23 controls.
- My own splice from the live PRE:
  - INS is 7213543ac26522dafa8dc77b7d537b1d9803c14f / 4850 B. It is ASCII, has no BOM, 37 CRLF, and no lone CR or LF.
  - INS equals the CRLF source plus one trailing blank line, giving the same +38 B as in r1.
  - The anchor occurs exactly once and is preceded by `…close nothing in Problem~A.\r\n\r\n`.
  - **POST is 0c35d10d88c5e190873abade5bc910a733bcd4ea / 1594128 B, matching the pack.** The `appH-microscopic-proofs-spliced-r2.tex` file in the proposal folder is byte-identical to my POST.
- Certificate re-run out of repo:
  - rc [0,0,0,0]; 0 undefined, 0 multiply defined;
  - Overfull hbox total 0, >2pt 0, max 0.000pt;
  - 649 pages, probe 1;
  - diff-check control FIRED; CERT PASS.
- `verify_284-r2.out` is byte-identical to `verify_284.out`. The script is unchanged and the mathematics were verified in r1.
- My commands wrote only into the proposal folder and my scratchpad. `git status` is unchanged.

**6. Literature.** No citations were added.

## Findings
None. All r1 findings are resolved:
- Finding 1 (major) is fixed.
- Findings 2-5 (minor) are fixed.

## Scope of what is established
The scope is as in review-r1, with the FP statement now correctly conditional on its standard hypothesis.

**Exact:**
- invariance under rescaling h;
- the relabelling criterion within the stated symbol class.

**First order (Euclidean, positive h, Hilbert–Schmidt class):**
- h is a datum of the cut for general backgrounds;
- the explicit witness;
- the dressings agree at leading derivative order.

**FP:** the selection is the background-gauge slice. Gauge-weight independence, under its hypothesis, does not reach the selection's h. Whether that hypothesis holds at X with nonconstant C is not claimed.

**Classification:** PROGRAMME-CONDITIONAL; Problem A remains OPEN; no label change.

**Open avenues, ranked (unchanged):**
1. (H3) A weight-free selection from the action's own quadratic operator, or a within-core principle that fixes h.
2. (H1) Equivalence at the level of entropies or replica traces for the Gaussian state about X. This is gated on B.
3. (H2) Smooth cut functions g(J').
4. (H6) A Lorentzian critical-point selection, gated on E.

(H4), higher orders, comes last.

## Recommended disposition
Integrate as-is, as ordinal 198.

**Integrator instructions:**
1. Re-hash the live `chapters/appH-microscopic-proofs.tex` and require sha1 a0582cdedd39f6b711b0d49c2ca081174da79a78 / 1589278 B. If it differs, abort and re-anchor.
2. Splice `proposals/284-a-selection-gauge-slice/payload_r2.crlf.tex` (sha1 7213543ac26522dafa8dc77b7d537b1d9803c14f, 4850 B) canonically: replace(anchor, payload + anchor), once.
   - Anchor: `\paragraph{Missing step.}\r\nAn error-controlled identification of the algebraic inclusion generated`, which occurs exactly once.
3. Require POST sha1 0c35d10d88c5e190873abade5bc910a733bcd4ea / 1594128 B. Equivalently, copy the bytes of `appH-microscopic-proofs-spliced-r2.tex` after confirming that hash.
4. Run `python scripts/build_check.py` and require Overfull >2pt = 0.
5. Refresh the digest. Leave status labels untouched.

**Ledger wording:**
"198 | 284-a-selection-gauge-slice r2 | ACCEPT | appH sec:status-A, new paragraph before Problem A's Missing step: dependence of the Darboux-tuple cut on the selection weights. Exact scale invariance; exact relabelling criterion (affine symplectic relative symbol, stated class); first order: cuts of Y_h, Y_h' relabelling-equivalent only if u.A^=0, for all A only if h' ~ h, explicit witness (eps A); dressings agree at leading derivative order; selection = FP background-gauge slice (Delta_K = minus ghost operator), weight independence (under gauge-invariant quadratic action) does not extend to the selection's h; entropies/replica traces not decided. PROGRAMME-CONDITIONAL; Problem A remains OPEN; no label change."

## Corrected snippet
None needed.

Relevant files:
- C:\Users\redgi\Projects\namcg-lab@gpu\proposals\284-a-selection-gauge-slice\proposal-r2.md
- C:\Users\redgi\Projects\namcg-lab@gpu\proposals\284-a-selection-gauge-slice\payload_r2.crlf.tex
- C:\Users\redgi\Projects\namcg-lab@gpu\proposals\284-a-selection-gauge-slice\appH-microscopic-proofs-spliced-r2.tex
- C:\Users\redgi\Projects\namcg-lab@gpu\chapters\appH-microscopic-proofs.tex
