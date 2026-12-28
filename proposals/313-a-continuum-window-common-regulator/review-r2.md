VERDICT: ACCEPT | MILESTONE: none | FLAGS: none | PROGRESS: improving | OPEN: 0/0

## Verdict
I accept r2. The four corrected sentences I gave in r1 (fixing F1–F5) were applied exactly. F6 is fixed in the proposal document. Nothing else in the payload changed. Every pin, run and certificate reproduces.

## Source reading
I used the digest plus targeted reads; this is a revision round, not a full scan.
- `make_digest --check` means nothing on this dirty tree, so I checked the working tree directly.
- The PRE pin is still live: `chapters/appH-microscopic-proofs.tex` is `8869d13d2e836d4040e0dabbedf4f9289af40ea5` / 1769625.
- I read `review-r1.md`, `proposal-r2.md`, the r1→r2 payload diff, and the changed payload lines in context (`payload_src_r2.tex` lines 7–12 and 20–30). No file was unreadable.
- **Journal not written.** You asked for `review-journal-r2.md`, but I have no write tool, so I could not create it. Its contents are this review.

## Claim under review
The claim is unchanged from r1. Under one proper-time cut-off t₀ shared by all species, item 223's one-loop cancellation at the constant block becomes non-formal:
- the species identities hold at every proper time t;
- the transverse two-point function is the m = 0 Gaussian, at every t₀ > 0 and ς ≥ 0;
- the regulator falls in item 221's class with a = 1/(4t₀);
- for finite matrices, Pf M[RX] is the complex conjugate of Pf M[X], and deg Im Pf ≥ 10−d.

Target: Problem A, route (b), sub-problem 2. Ledger, verbatim: "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL."

## Checks performed
**Diff from r1 to r2.** `diff payload_src_r1.tex payload_src_r2.tex` shows exactly four changed lines, and each matches one of my r1 corrected sentences byte for byte:
- Line 9 fixes F2 and F3: "\(\mathrm e^{-tH_i}\) is not trace class: … its trace is", the absolute values \(|\theta_1\theta_2|\) in both places, and "with the weights \(w_i\)".
- Line 22 fixes F4: "give formally, since these integrals diverge separately at small \(t\),".
- Line 24 fixes F1: "per unit volume of the symbols, \(w_i\) times".
- Line 34 fixes F5: "the reflection positivity of the two-point function of the transverse components, and not that of the measure".

The proposal's single LaTeX block is identical to `payload_src_r2.tex`.

**F6.** In the Teeth section of `proposal-r2.md`, (6, Weyl s=4) is now stated as c₀ = 2, c₂ = −1.5, not count-balanced, and (4, Dirac) as c₀ = 0, c₂ = −1.5, count-balanced but not c₂-balanced. This is correct.

**Pack re-runs (all by me):**

| Run | Result |
|---|---|
| `payload_kit.py selftest` | SELFTEST PASS, 23 controls |
| `make_payload_r2.py` | GENERATOR OK; the 5 controls guarding the r2 wording fired, including one on the r1 payload; 17 status lines unchanged; INS `573e05aa…`/8364 B/43 CRLF; POST `030cad22…`/1777989; `chapters/` was not modified |
| `verify_313.py` (default) | rc 0, byte-identical to `verify_313_r2.out` |
| `verify_313.py --offdef` | rc 0, byte-identical to `verify_313_offdef_r2.out` |

Both `verify_313` outputs are also byte-identical to the r1 outputs I verified (61 PASS, 14 teeth fired).

**My own splice** (scratchpad script, canonical replace of the anchor by payload+anchor, LF converted to CRLF):
- The anchor occurs exactly once, and item 223's closer is directly adjacent to it.
- INS is `573e05aa630046956672c41dcc2035c78bbb85b3`/8364 B.
- POST is `030cad22f36e441ad83d24351421df3898d5085e`/1777989, byte-identical to `appH-spliced-r2.tex`.
- The inserted text has 0 non-ASCII bytes, 0 lone LF and 0 lone CR, and all 392 of 392 backslashes survive.

**My own cert** (out of repo): CERT PASS.
- Exit codes [0,0,0,0]; 0 undefined, 0 multiply defined; 0 Overfull hbox (max 0.000pt); 702 pages.
- All three probes were found once each.
- `git diff --check` is clean, and its control fired.
- Afterwards the repo appH still has the PRE hash.

**Re-derivation of the changed claims:**
- **Per-state value:** dividing \(1/(16\pi^2t^2\theta_1^2\theta_2^2)\) by the density \(1/(4\pi^2|\theta_1\theta_2|)\) gives \(1/(4t^2|\theta_1\theta_2|)\). Correct.
- **Weighted sums:** with the \(w_i\) factor, the species sum is \(\sum w_id_i=c_0=0\) for the 1/t² term and is proportional to \(c_2\) for the J term. The sentence "the integrand of the species sum vanishes identically" now holds exactly as written. The (6,8) log slope of −2|Θp|² is unchanged from r1.
- **"Formally":** this is accurate, because the τ₁ and τ₂ integrals diverge separately as t → 0.
- **The F5 wording:** it narrows the claim and adds nothing new.

## Findings
- **F1 to F5:** resolved verbatim.
- **F6:** resolved in the proposal.
- **F7:** informational, unchanged; it stays with the author's O1/O2 decision.
- **New findings:** none.

## Scope of what is established
The scope is as in r1:
- **Exact:** the per-t identities, the transverse closed forms, the match with item 221's class, and the finite-N Pfaffian conjugation and degree bound.
- **Conditional:** the vanishing of the variations is conditional on the supplied content (D=10, s=16, C=0), the constant block, one loop and the modulus only.
- **Classification:** PROGRAMME-CONDITIONAL. Problem A stays OPEN. No label changes.
- **Open avenues, ranked as in r1:**
  1. the one-loop four-point function under the same cut-off;
  2. a finite-N common regulator;
  3. a covariant phase regularisation;
  4. ς = 0 for the connection and longitudinal components.

## Recommended disposition
Integrate as-is.

**Integrator instructions:**
1. Re-hash `chapters/appH-microscopic-proofs.tex` and require PRE `8869d13d2e836d4040e0dabbedf4f9289af40ea5` / 1769625 B. If it differs, stop and re-anchor through the pipeline.
2. Install `proposals/313-a-continuum-window-common-regulator/appH-spliced-r2.tex` byte-for-byte, either by copying it or by the canonical splice of `payload_src_r2.tex` (LF→CRLF) before the unique anchor `\paragraph{Missing step.}\r\nEither route of the Problem~A item`.
3. Require POST `030cad22f36e441ad83d24351421df3898d5085e` / 1777989 B (INS `573e05aa…`/8364 B, 43 CRLF).
4. Run `python scripts/build_check.py` and require 0 undefined and 0 Overfull >2pt. Then refresh the digest.
5. No other file changes.

**Ledger wording:** "224 (313): Problem A route (b) sub-problem 2, conditional. Under a common proper-time cut-off t₀ the one-loop cancellation of item 223 holds per proper time (weighted species identities at each t), with trace-class Duhamel terms for Schwartz fluctuations. The transverse self-energy is zero for every t₀ > 0 and ς ≥ 0, so the transverse two-point function is the m = 0 Gaussian, non-formally (reflection positivity of the two-point function, not of the measure). The regulator is item 221's (1−e^{−as})/s class with a = 1/(4t₀), and it does not act because no self-energy remains. Finite-N Pfaffian lemma: Pf M[RX] = conj Pf M[X], and deg Im Pf ≥ 10−d. The content is supplied, not derived; one loop, constant block, modulus only. A stays OPEN / CRITICAL PATH for the matrix-derived label / PROGRAMME CONDITIONAL."

## Corrected snippet
None needed.
