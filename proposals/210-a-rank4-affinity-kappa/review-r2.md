VERDICT: ACCEPT | MILESTONE: none | FLAGS: none | PROGRESS: improving | OPEN: 0/0

## Verdict
I accept the paragraph. All four r1 findings are closed. The payload changes in exactly three lines, each of them correct. Every mechanical check reproduces, and my own POST computation gives the same bytes as the pinned POST.

## Source reading
- **Mode:** digest plus targeted reads. This is not a full scan.
- **Live appH:** I re-hashed it myself rather than rely on DIGEST CURRENT, because the tree is dirty from the uncommitted items 208/209. It is `eefe0b303ac09e34461a56d5809c018222341362`, 1,261,155 B, which equals PRE. The hash was unchanged after all my runs.
- **Re-read live:**
  - appH L15-17, the Problem A ledger label;
  - appH L1335, the text that says constant shifts are "zero directions … not Hilbert–Schmidt";
  - appH L2046-2051, the end of item 209 and the anchor;
  - the line-1712 hit for "is therefore equivalent to".
- **Carried over from r1:** the r1 reads (appH L160-178, L1318-1335, L1818-2062; ch17 L640-690). The anchor region has not changed since then.
- **Scan triggers:** 3(c) is not triggered. The package inserts one conditional paragraph and changes no definition, assumption, scope or status text. Ordinal 134 is not a 3(a) ordinal.
- **Unreadable files:** none.

## Claim under review
- **Claim:** the same as r1. The scalar remainder κ of item 206 is an exact free family of 32 parameters under (A)+(G)+(S). T agrees with T_c modulo constant shifts. Norm continuity gives μ = 0. Compatibility with finite-rank truncation (Tr) gives κ = 0, and within the setting (Tr) is equivalent to κ = 0. Covariance under U_{α,n} gives M = R on the shifts of X_0 and X_1.
- **Target:** the frontier edge `A.map.rank4-affinity-scalar-sector-kappa`, which sits under the Problem A Missing step.
- **Problem A status (appH L15-17, verbatim):** "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL." The package leaves it unchanged.

## r1 findings re-verified
1. **(major) Equivalence sentence — closed.** Payload line 25 now reads: "Under the affinity and gauge-covariance properties and the kinetic action, compatibility with finite-rank truncation is therefore equivalent to \(\kappa=0\)."
   - **⇒ direction:** the preceding sentence derives μ = 0 and M = R, hence κ = 0.
   - **⇐ direction:** κ = 0 gives T = T_c, which is an element of the class (item 206). Line 22 says every class element is compatible.
   - "Therefore" is justified by these two lines. The sentence is my r1 snippet, verbatim.
2. **(minor) Line 13 wording — closed.** It now reads "the first removes \(\mu\), the second the whole shift."
   - The order matches the text: the norm-continuity sentences (L15-16) come before the truncation sentences (L17-24).
   - Both properties hold for class elements. For continuity, ‖R U a U*‖ ≤ |R|·‖a‖_HS. Compatibility is shown at line 22.
3. **(optional) "Modulo constant shifts" — applied and correct.**
   - Modulo constant shifts, L(a)_k ≡ R_k^l U a_l U* for every μ.
   - This map is HS-bounded, and that holds for antiunitary U too, since the HS norm is invariant. So it extends from finite-rank operators to HS fluctuations.
   - The relative clause correctly calls the shifts the non-HS zero directions of L1335.
   - The sentence no longer says that L itself maps HS fluctuations into HS fluctuations. That claim was false for μ ≠ 0, which was the r1 problem.
4. **(note) Naive large-N caution — closed, in the proposal text only.**
   - The phrase "natural compatibility with the finite-N truncations" is gone from Decision 1.
   - The caution now appears in Decision 1, §3b and avenue 2.
   - V8 is an elementary arithmetic illustration of my r1 counterexample, and it is correct:
     - with s_N = λ/N, the fixed-rank term s_N·Tr f → 0 while M_eff = r + λ;
     - with s_N = λ/N², M_eff → r.
   - The payload never made the claim and is unchanged here.

**No other payload change.** `diff payload_src_r1.tex payload_src_r2.tex` shows exactly 11c11, 13c13 and 24a25, identical to `payload_r1_r2.diff`. `build_src_r2.py` reproduces SRC 91bc84ac…, 6,422 B, 30 lines, and its kappa-stripping control fires.

## Checks performed
**Pack hashes.** The seven script hashes in the proposal match on disk. The r1 files are unchanged (verify210_r1 73779004, make210_r1 69d83908).

**verify210_r2.py.** All runs pass with 0 failures:

| Run | Passes |
|---|---|
| default | 153 |
| 120 3 1 (off-default) | 153 |
| 50 3 12345 (off-default) | 153 |
| 17 9 4242 (off-default, N = 9) | 153 |
| 90 2 31 (off-default, N = 2) | 148, as documented |

**Kit and generator.**
- `payload_kit.py selftest`: PASS, 23 controls fired.
- `make210_r2.py`: rc 0, payload guards CLEAN, all 22 kit CTRL-FIRED lines present.
- Generator content: 20 content pins, each present once, including F1-equivalence, F2-mu-only and F3-modulo.
- Generator controls:
  - The stale-wording control fires on the r1 payload (2 hits).
  - The bare-`mu` guard uses a word-boundary regex, and its vacuity assert (one injected bare token must be found) passed silently.
  - The anchor-uniqueness, wrong-anchor, blank-line-join and idempotence controls fire.
  - The insert-only check holds: POST minus payload equals PRE byte for byte.
- `test_pins_r2.py`: ALL PINS VERIFIED.

**Independent POST** (my scratchpad script `post210b.py`):

| Item | Value |
|---|---|
| INS | `02908015915a9b26275f637bd4d61caf17c379a9`, 6,454 B, 31 CRLF, 0 bare LF, ends with a blank CRLF line |
| Anchor | occurs once; preceded by the item-209 closer and CRLF CRLF |
| POST | `b866cbb4acd54416dc0033e81e6f5e2d98f4e978`, 1,267,609 B |
| Closer "and close nothing in Problem~A." | 27 → 28 |
| `appH-spliced-r2.tex` | same hash |

**Hygiene** (my own counts, r1 → r2):
- Escaped `\mu` goes 12 → 13 and `\kappa` 8 → 9, with 0 bare tokens of either. `\alpha` stays at 7 and `\ell` at 1.
- ASCII only, no control bytes.
- Status tokens are all 0: OPEN, CLOSED, DERIVED, PROGRAMME, CRITICAL, Status:, Priority, Completion, breakthrough.
- No `\label`, no `\cite`, and "pure gauge" is absent.
- The only reference is `\ref{def:rhoD}`, so citecheck is not needed.

**cert210_r2.py** (my run):
- CERT PASS. Build sequence pdflatex, bibtex, pdflatex, pdflatex, all rc 0.
- 553 pages. Overfull hbox total 0, max 0.000pt.
- 0 undefined references, 0 undefined citations, 0 multiply defined.
- All 14 probes occur once each. The closer count is 28 in both the PDF and the source.
- All 7 negative probes read 0, including "remove the shift on the full configuration space", and each one's control fired.
- The git diff --check control fired, and the scratch directory was removed.
- The right margin complies. The new inline math is only `\(\mu\)` and `\(\kappa=0\)`.

**Narrowed probe — legitimate.** The live appH contains "is therefore equivalent to" exactly once already, at L1712, in an unrelated sentence about a homomorphism-rigidity equivalence. So a count of 2 in the first attempt was expected. The narrowed probe "truncation is therefore equivalent to" is specific to the new sentence and reads 1. The first attempt failed only on that probe, and the rest of its output is kept on disk.

**No label change. No literature cited.**

## Findings
None.

## Scope of what is established
The setting is item 206's: w not split, C = 0, no matter.

- **Established:**
  - the exact 32-parameter family κ_{μ,M} under (A)+(G)+(S);
  - T(Y + c′) = T(Y) + Mc′, and T agrees with T_c modulo constant shifts; modulo shifts, the HS fluctuations carry only a ↦ R U a U*;
  - the finite-N commutant {r·a + s·Tr(a)·1}.
- **Conditional (DERIVED as sub-lemmas under the stated hypotheses):**
  - HS or operator-norm continuity gives μ = 0;
  - (Tr) gives κ = 0, and (Tr) is equivalent to κ = 0 within the setting. It restates the remaining input as a standard regularity property; it does not weaken it;
  - U_{α,n} covariance gives M = R on the shifts of X_0 and X_1.
- **For Problem A:** PROGRAMME-CONDITIONAL.
- **Still open:**
  - (Tr), norm continuity and U_{α,n} covariance from the matrix model;
  - μ and the X_2, X_3 columns of M without regularity;
  - (A), fullness, j_P, H_D, `ass:dictionary`, and the Missing step.
- Problem A remains OPEN / CRITICAL PATH. This is not a breakthrough.

## Open avenues (ranked)
1. **Translation quotient as the working configuration space.** It needs no hypothesis. Check whether j_P selection, the flow-vs-H_D identification and the one-particle space are all insensitive to κ. If they are, κ is harmless without (Tr).
2. **Affinity (A) from scaling or smoothness.** Every result in items 204-210 depends on it. A single continuity or scaling property of T on truncations might give both (A) and (Tr).
3. **(Tr) or norm continuity from a finite-N regularization.** Such a derivation must show s_N = o(1/N) (Finding 4, V8). Getting μ = 0 needs only s_N → 0 at fixed rank, so it is the more reachable half.
4. **Review-209 avenues:** non-factorized B_kl for m ≥ 2, homomorphisms not of σ_I form, and antilinear I.
5. **Further background symmetries for the X_2, X_3 columns of M.** No covariance condition can fix μ, because the trace is invariant.
6. **Translation behaviour of the matter term.**

## Recommended disposition
Integrate as-is at ordinal 134. Insert the payload immediately before the unique two-line anchor `\paragraph{Missing step.}` / `An error-controlled identification of the algebraic inclusion generated` (PRE L2050-2051).

| Pin | Value |
|---|---|
| PRE | `eefe0b303ac09e34461a56d5809c018222341362` (1,261,155 B) |
| SRC | `91bc84acbe5917b31d8a4253144ca731cfd761cd` (6,422 B) |
| INS | `02908015915a9b26275f637bd4d61caf17c379a9` (6,454 B, 31 CRLF, trailing blank line) |
| POST | `b866cbb4acd54416dc0033e81e6f5e2d98f4e978` (1,267,609 B) |
| Closer count | 27 → 28 |

The integrator must re-hash PRE before splicing, then run `python scripts/build_check.py`. The ledger entry should record the scope above, including the (Tr) ⇔ κ = 0 equivalence and the s_N = o(1/N) caution.

Files:
- `C:/Users/redgi/Projects/namcg-lab@gpu/proposals/210-a-rank4-affinity-kappa/proposal-r2.md`
- `C:/Users/redgi/Projects/namcg-lab@gpu/proposals/210-a-rank4-affinity-kappa/payload_src_r2.tex`
- `C:/Users/redgi/Projects/namcg-lab@gpu/proposals/210-a-rank4-affinity-kappa/appH-spliced-r2.tex`
- My checks:
  - `C:/Users/redgi/AppData/Local/Temp/claude/s/770595257545/scratchpad/post210b.py`
  - `C:/Users/redgi/AppData/Local/Temp/claude/s/770595257545/scratchpad/bare210r2.py`
  - `C:/Users/redgi/AppData/Local/Temp/claude/s/770595257545/scratchpad/cert210r2.txt`

## Corrected snippet
None needed.

END OF REVIEW 210-r2
