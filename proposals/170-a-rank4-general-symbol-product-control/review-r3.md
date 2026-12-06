VERDICT: ACCEPT | MILESTONE: none | FLAGS: none | PROGRESS: flat | OPEN: 0/0

## Verdict
I accept the proposal. The r3 payload differs from r2 only by the wording fix that review-r2 required, and that fix is correct. All findings from r1 and r2 stay fixed, and every artifact and the compile certificate reproduce byte for byte. PROGRESS is `flat` only because the blocking-plus-major count was already 0. Under the defined metric that count cannot fall further. The last required minor finding is now closed and nothing was reopened.

## Source reading
Digest plus targeted reads; no full scan. A full scan is not due: the next cadence scan is at ordinal 98. The change is one qualifying phrase in a new paragraph. It touches no definition, assumption, scope or status passage.

Digest state: compact, DIGEST CURRENT, `dirty-chapters: no`, HEAD `cdfaecd`.

I re-hashed `chapters/appH-microscopic-proofs.tex` myself:
- sha1 `8aae9bd8a8320d2906c250e60242f121a6db621a`, 1,049,262 B.
- This matches the PRE pin, and the working tree equals HEAD.
- `git status` shows only the untracked proposal folder and a report. Nothing under `chapters/` is modified.

This round I read:
- `review-r2.md` in full, and the journal in `scratch/gk170/JOURNAL.md`;
- the full diff of `proposal-r2.md` against `proposal-r3.md`;
- the full diff of `payload_src_r2.tex` against `payload_src_r3.tex`;
- payload lines 36–46;
- the ledger label at appH L14–18.

The r1 and r2 reading records still apply, since the tree is unchanged. No file was unreadable.

## Claim under review
The claim is unchanged from r1 and r2:
- the all-order HS bound on the truncation remainder for chart products of f, g ∈ C_c^∞(Ω);
- the transcription into the fields D_k, and the Wiener bound;
- the model-window form K_N ε^N ‖Q(g)‖_HS, with ε = ℓr_*/(st) = (4𝒩)^{−1/2};
- the commutator error at third order, with constant 1/4;
- Weyl-pair covariance;
- C8: the commutator symbol is the same for every Weyl pair on the degree-≤2 class.

Target: Problem A, Missing step (appH L844ff), and ch17's "error at each order in Θ".

Ledger, verbatim: "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL."

## Checks performed
**Diff of r2 against r3 (my own `diff`).** Exactly one line differs, payload line 41. The only change is the insertion of `, relative to \(\|Q(g)\|_{\mathrm{HS}}\),` after "the truncation at order \(N\)". That is review-r2's corrected snippet, verbatim.
- r2 source `037edd91…`, 6,703 B. r3 source `4f7d826c…`, 6,744 B.
- The difference is +41 B, which is exactly the hunk.

**Re-derivation of the changed claim.** On a model window, g∘x = Ψ(R(y−y_*)). In rank 4, R = diag(ℓ/s, ℓ/s, r_*/t, r_*/t), so |det R| = ε².
- Then ‖Q(g)‖_HS = (2π)^{−1}‖g∘x‖₂ = (2π)^{−1}ε^{−1}‖Ψ‖₂, which grows like 𝒩^{1/2}.
- The absolute bound is therefore K_N(2π)^{−1}‖Ψ‖₂ ε^{N−1}, which does not fall at all for N = 1.
- The ratio to ‖Q(g)‖_HS is K_N ε^N = K_N(4𝒩)^{−N/2}, and that is what the sentence now states. Correct.

The neighbouring commutator sentence, "at most 2K_3ε³‖Q(g)‖_HS", is a bound proportional to ‖Q(g)‖_HS and makes no decay claim, so it is correct as worded.

**Proposal prose.** Each restatement gives the relative ε^N decay and the absolute ε^{N−1} scaling correctly:
- Result item 3 states both the relative ε^N and the absolute ε^{N−1} scaling, with the correct ‖Q(g)‖_HS = (2π)^{−1}ε^{−1}‖Ψ‖₂.
- The G1 note in Research and reasoning states the same.
- The K4 qualifier reads "relative to ‖Q(g)‖_HS".
- The "Why the finding is correct" paragraph uses |det R| = ε² correctly.

No unqualified restatement of the decay claim remains.

**Earlier findings still fixed.** Lines other than 41 are byte-identical to r2, so the following are carried over unchanged:
- r1 F1: the Fourier convention.
- r1 F2: "fields D_k", at both sites.
- r1 F3: "bound on the error".
- F4: the K_N display, the Schwartz-space remark and the rename to R.
- r2 Finding 1: now applied.

**Math scripts.** They are byte-identical to r1:
- `frame170.py`: `6e27ff95`
- `c8pair170.py`: `35d88504`
- `remainder170.py`: `9bd41523`
- `make170.py`: `0eaaec29`

`diff make170_r2.py make170_r3.py` shows only the docstring, the file names, and one extra required token.

**Reproduction pack, re-run.**
- `payload_kit selftest`: SELFTEST PASS (23 controls).
- `derive170_r3.py`: G1 applied once (−64 +105 B); the stale-text control fires; command names r2 ⊆ r3 (40/40); backslashes 488 → 493; output `4f7d826c…`, 6,744 B.
- `make170_r3.py`: all guards CLEAN and every control fires. Escape-survival and required-tokens are CLEAN, each with its control firing.
  - INS `cae9a588…`, 6,796 B, CRLF = 51.
  - POST `352d3688…`, 1,056,058 B.
  - The anchor is at PRE line 844.

**My own splice check** (my r2 script, with r2 replaced by r3 at run time; no new file written):
- The anchor occurs exactly once in PRE.
- `replace(anchor, INS+anchor)` reproduces the shipped POST byte for byte, with delta 6,796 = INS.
- The payload is ASCII and CRLF, with no BOM, no bare LF or CR, and no control bytes.
- All 493 backslashes and all 40 distinct command names survive, and no suspicious escape bytes appear.
- There is no `\label`, `\ref` or `\cite`.
- The proposal's LaTeX block equals the payload minus its trailing blank line.
- The join after "…closes nothing in Problem~A." is correct.

**Compile certificate,** re-run out of repo in the scratchpad tree `cert170r3`:
- rc 0 on all four passes.
- `Overfull hbox: total 0, > 2.0pt 0, max 0.000pt`.
- 497 pages, 3,603,923 B.
- Probes 1/1/1/29.
- The diff-check control fires, the scratch trees were removed, and the result is CERT PASS.
- My captured tail cut off the undefined-count line. CERT PASS requires zero undefined references, and the saved `cert170-r3.out` records "undefined citations: 0, undefined references: 0, multiply defined: 0".

**Status and wording.**
- There is a single scoped closing sentence, "OPEN, CRITICAL PATH and PROGRAMME CONDITIONAL"; the closer guard is CLEAN.
- No status label changes.
- There is no process language.
- The new inline `\(\|Q(g)\|_{\mathrm{HS}}\)` is short and passed the long-inline guard.

**Literature.** No citations were added or changed, so `citecheck` is not applicable.

## Findings
None. Review-r2 Finding 1 is fixed exactly as specified. All r1 findings are still fixed. The remaining non-blocking choices from earlier rounds are acceptable and need no further action:
- the closer omits "for the matrix-derived label";
- the truncation order `N` is not renamed.

## Scope of what is established
**Proved (exact, within the matrix-derived chain, with no new inputs):**
- the all-order HS remainder bound with explicit constants, needing no smallness of ℓ;
- the first-order transcription into the fields D_k, and the Wiener bound;
- the uniform model-window form, in which the bound relative to ‖Q(g)‖_HS falls as ε^N = (4𝒩)^{−N/2} and the absolute bound scales as ε^{N−1};
- the commutator error at third order;
- Weyl-pair covariance;
- C8, resolved positively. This holds exactly, on the degree-≤2 class only.

**Classification:** a DERIVED sub-lemma within a problem that remains PROGRAMME CONDITIONAL.

**Not established:**
- C11, the comparison of chart and frozen products for general symbols;
- C9;
- higher-order D-transcription constants;
- the continuum limit;
- any selection of (α,n), the ordering or κ;
- fluctuations;
- identification with H_D or U_ent.

Problem A remains "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL." This is not a milestone and not a breakthrough. Spacetime remains emergent.

Ranked next avenues, unchanged:
1. C11, via the telescoping identity at appH L662–666.
2. Higher-order D-transcription constants.
3. C9.
4. The continuum limit.
5. Selection of (α,n), the ordering and κ.

## Recommended disposition
Integrate as-is. Splice `payload-r3.bin` (INS `cae9a58830d10d44fef869671d0766023c3f9e3d`, 6,796 B) before the unique anchor at PRE line 844. The expected POST is `352d3688db65e5bd11e5ba45e2de13c94e607286`, 1,056,058 B, provided PRE is still `8aae9bd8…`. The integrator must re-hash PRE first. As stated in r1, the reports-side C8 record should still be updated.

## Corrected snippet
None needed.

Files:
- `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\170-a-rank4-general-symbol-product-control\proposal-r3.md`
- `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\170-a-rank4-general-symbol-product-control\payload-r3.bin`
- `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\170-a-rank4-general-symbol-product-control\appH-spliced-r3.tex`
- `C:\Users\redgi\Projects\namcg-lab@gpu\scratch\gk170\gk_splice_r2.py`: my splice check, re-run for r3 with the file names replaced at run time.

I wrote nothing beyond the generator re-runs, which reproduced the same hashes, and the out-of-repo certificate tree, which the kit removed.
