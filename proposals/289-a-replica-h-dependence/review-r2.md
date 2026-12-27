VERDICT: ACCEPT | MILESTONE: none | FLAGS: none | PROGRESS: improving | OPEN: 0/0

## Verdict
Round 2 applies the one required correction exactly once and makes no other change to the payload. It narrows the proposal prose to the scope I set in round 1. The generator, my own splice and a certificate with probes all reproduce the same bytes. Nothing is left open.

## Source reading
I used the digest plus targeted reads. The tree is dirty only because of accepted integrations that are not yet committed, which is expected. I re-hashed appH directly: PRE is `3552ebc1bc3d6b6e88642783537b4ff11c4de7d0` at 1624534 B, the same as in round 1. I also read:
- ch03 L370-405, `rem:ch3-moyal-check`, in full;
- `review-r1.md`, all of it;
- the r1→r2 diff of the proposal;
- the r1→r2 diff of the payload source;
- the token-guard block of `make_payload_r2.py` (L95-108).

No full scan was needed: the payload changes no definition, assumption, scope or status passage, and ordinal 203 is not a 5th-item checkpoint. There were no unreadable files.

## Claim under review
The claim is unchanged from round 1. It concerns the h-dependence of the replica data of the Darboux-tuple cut, at first order about X, with the Euclidean kernel built from X. It has four parts:
- an exact reduction to the response of a fixed cut to a gauge change (χ = G_h − G_h′);
- tuple identities that hold for any selection: ε𝒥_s for the raw cut and ε(𝒥−𝓜)_s for the dressed cut;
- the undressed cut is a relabelling by 1+εs, with an area dependence under B's hypotheses;
- in the dressed cut, h enters only through ε dF[(𝒥−𝓜)_s].

Problem A, quoted verbatim: "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL." No label change is proposed.

## Checks performed
1. **Payload diff.**
   - `diff payload_src_r1.tex payload_src_r2.tex` shows exactly one changed line (L48), and the change is the review-r1 snippet word for word.
   - The generator asserts that the old and new snippets each occur once in `review-r1.md`, and that the replacement matched exactly once. Its duplicate-occurrence control fires.
   - Prefix and suffix are byte-identical. `eq:dictionary` now occurs 0 times and `rem:ch3-moyal-check` occurs once.
2. **Finding 1 in context.**
   - `\label{rem:ch3-moyal-check}` is defined once, at ch03 L373.
   - The remark displays [f,g]⋆ = iΘ∂f∂g − (i/24)ΘΘΘ∂³f∂³g + O(Θ⁵). The relative size of the first correction is Θ²·(∂²f)(∂²g)/(∂f∂g) ~ Θ²k²/ℓ² when one factor varies on ℓ and the other at wave number k. At k² ~ |θ0|⁻¹ this is |θ0|/ℓ².
   - So the sentence ("the relative order of the first correction to the Moyal commutator of Remark … at the same wave numbers") is supported by the text of the remark. It no longer leans on `eq:dictionary`.
   - The certificate reports 0 undefined references.
3. **The changed guard is still a real check.**
   - The single `\Theta` in r1 was inside the replaced sentence (I counted 1 in r1 and 0 in r2). A check that requires the token to be present would therefore fail for a legitimate reason.
   - The count-equality check (0 == 0) is kept. Adding `\lvert` to the list (it is present and its count matches) adds coverage rather than removing it.
   - The main backslash-survival check and its `\theta`→TAB positive control are unchanged, and the control fires. The guard is legitimate and has not been weakened.
4. **Proposal prose.**
   - Every place that read "h drops out" or "no selection principle needed" now says that only the operator-level entry of h is reduced, to ε dF[(𝒥−𝓜)_s], and that its effect on the data is undecided. That covers finding 2 plus five more places: Result 4, the two B-gating bullets, the H3 remark, the fork-table row, and avenue 1.
   - This matches my round-1 scope. The ledger guidance now points to the review-r1 wording.
5. **Reproduction.**
   - `make_payload_r2.py`: rc 0, and its output is byte-identical to `make_payload_r2.out`.
   - The generator printed `CTRL-FIRED` for backslash survival. It also ran its own `replace(anchor, INS+anchor)` slice check and got the same POST.
   - `payload_kit selftest`: PASS (23 controls).
6. **My own splice.**
   - The anchor `\paragraph{Missing step.}\r\nAn error-controlled identification…` occurs once in the whole file and once inside sec:status-A.
   - INS is `23002ab19ddbfabbe2c51a17880b00fdea20b983` at 7339 B. It is ASCII, has no bare LF, and ends with CRLF CRLF.
   - My POST is `d3ac8458dd9bfa8831491e608778c5d07e89b030` at 1631873 B, which matches the pack. It is also byte-equal to the spliced r2 file.
   - The join is a single blank line after the item-202 closer and before the anchor.
7. **Certificate (mine, with probes).** I ran it in the scratchpad, outside the repository.
   - rc [0,0,0,0]; 0 undefined citations, references or multiply defined labels.
   - Overfull hbox: 0, max 0.000pt; 659 pages.
   - Probe "relative order of the first correction to the Moyal commutator": 1.
   - Probe "Dependence of the replica data of the Darboux-tuple cut": 1.
   - The diff-check control fired: CERT PASS. Scratch trees were removed.
8. **Mathematics.** Nothing outside the one sentence changed, so my round-1 re-derivations of (i)-(iv) still stand. I re-checked the one changed claim in item 2.

## Findings
None.
- Finding 1 is resolved.
- Finding 2 is resolved: the prose is narrowed and the ledger guidance follows review-r1.
- Note 3 (the FFT check only tested resolution, not box size) was acknowledged; it needed no change.

## Scope of what is established
The scope is the same as in review-r1.
- **Exact:**
  - kernel covariance;
  - the joint-transport reduction;
  - the derivation identity;
  - the (𝒥−𝓜) formula for degree ≤ 3.
- **First order, holding for any selection:**
  - raw cut: ε𝒥_s;
  - dressed cut: ε(𝒥−𝓜)_s.
- **Conditional:** the undressed area term depends on h under B's area-term hypotheses plus edge-only dependence (verified example: ∂₁s¹ = −0.01887). The dressed-cut statement takes the kernel about X and the differentiability of F as inputs.
- **What the dressed-cut result does and does not say:** the operator-level entry of h is reduced to a term carrying two more derivatives, of relative order |θ0|/ℓ² (Moyal-order, per rem:ch3-moyal-check). Whether that term changes the data is undecided. This result is PROGRAMME-CONDITIONAL.
- **Open:**
  - the data-level effect of (𝒥−𝓜)_s;
  - the kernel with gauge term about Y_h;
  - a constructed F on nonconstant X;
  - O(ε²);
  - Lorentzian data;
  - the gauge-invariant subalgebra;
  - `ass:emergent-op`;
  - the dictionary.
- **Labels:** Problem A remains OPEN, CRITICAL PATH, PROGRAMME CONDITIONAL. No label change.
- **Most promising avenues, ranked as in review-r1:**
  1. Decide whether dF[(𝒥−𝓜)_s] vanishes or is a boundary term.
  2. Work out the kernel with gauge term about Y_h.
  3. Go to O(ε²).

## Recommended disposition
Integrate as-is, as ordinal 203.

**Integrator instructions:**
- Check that PRE of `chapters/appH-microscopic-proofs.tex` is `3552ebc1bc3d6b6e88642783537b4ff11c4de7d0` at 1624534 B. If another integration has moved it, re-anchor and re-verify.
- The anchor is `\paragraph{Missing step.}\r\nAn error-controlled identification of the algebraic inclusion generated`, inside sec:status-A. It must occur exactly once.
- Do the canonical splice: `replace(anchor, INS + anchor, 1)`, with INS taken byte-for-byte from `payload_r2.crlf.tex` (sha1 `23002ab19ddbfabbe2c51a17880b00fdea20b983`, 7339 B).
- Expected POST: `d3ac8458dd9bfa8831491e608778c5d07e89b030`, 1631873 B, which is identical to `appH-microscopic-proofs-spliced-r2.tex`.
- Then run `python scripts/build_check.py` (no Overfull above 2pt) and refresh the digest.

**Ledger wording (from review-r1):**
"203 | 289-a-replica-h-dependence | appH sec:status-A, new paragraph before Problem A's Missing step: h-dependence of the replica data of the Darboux-tuple cut. Exact reduction to the fixed-cut gauge response (chi = G_h - G_h'); first-order, selection-independent tuple identities (raw eps J_s, dressed eps (J-M)_s, s = theta0 d chi); undressed cut = relabelling by 1+eps s, area term h-dependent under B's area-term hypotheses plus edge-only dependence (example d_1 s^1 = -0.01887); dressed cut: h enters only via eps dF[(J-M)_s], two more derivatives, |theta0|/l^2 at k ~ |theta0|^{-1/2} (relative order of the first Moyal correction, rem:ch3-moyal-check); whether that term changes the data is undecided; B-gating of H1 removed for the dressed cut at leading derivative order and first order; kernel about X and differentiability of F are inputs. PROGRAMME-CONDITIONAL; Problem A remains OPEN; no label change."

Files:
- C:/Users/redgi/Projects/namcg-lab@gpu/proposals/289-a-replica-h-dependence/payload_r2.crlf.tex
- C:/Users/redgi/Projects/namcg-lab@gpu/proposals/289-a-replica-h-dependence/appH-microscopic-proofs-spliced-r2.tex
- C:/Users/redgi/Projects/namcg-lab@gpu/proposals/289-a-replica-h-dependence/make_payload_r2.py

## Corrected snippet
None needed.
