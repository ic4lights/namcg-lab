I have completed all verification. Writing the review.

VERDICT: ACCEPT | MILESTONE: none | FLAGS: none | PROGRESS: improving | OPEN: 0/0

# Gatekeeper review — proposal 340, round 2
**"The second-order symbol remainder of the Darboux-class lift"**

- Proposal (source of truth): `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\340-a-second-order-symbol-remainder\proposal-r2.md`
- Previous review: `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\340-a-second-order-symbol-remainder\review-r1.md`
- Payload proposed for integration: `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\340-a-second-order-symbol-remainder\payload_src_340_r2.tex`
- Reviewer: independent gatekeeper (read-only; no repository file created, modified, staged or committed)
- Date: 2026-12-31

---

## Verdict

**ACCEPT** — all six round-1 findings are correctly resolved, the four corrections are exactly S-1…S-4 with no undocumented edit, I re-derived every changed claim independently (including the central `h^μ` formula by a route different from both the researcher's and round 1's), the reproduction pack re-runs byte-identical at 96/96, and the out-of-repo compile certificate re-runs line-for-line identical with zero Overfull `\hbox` above 2pt. Integrate as **ordinal 237**.

---

## Source reading

**Digest + targeted reads.** Digest header read live: `head: cd4bc37370ad40b6f212e777e444f1ffcccc9821`, `chapters-hash: b38d3abb1ad05933`, matching the proposal's report. Per the standing note that `--check` is vacuous on a permanently dirty tree, **every anchor and corpus line below was re-read live against current bytes**, not taken from the digest. No unreadable files.

Read in full or in the relevant part, live:

- `chapters/appH-microscopic-proofs.tex`: L1–26 (Problem A ledger label), L2276–2297 (dressing/gauge; the degree-≤2 operator identity at L2283–2287), L2455–2486 (the tuples, the exact identity `[x^μ,G]_⋆ = i(θ_0∂G)^μ` at L2463, `(J−M)_f` exact for degree ≤ 3 at L2474–2477), L2506–2517 (`N_χ`), L2645–2654 (first-order symbol record at L2650), L3557–3572 (the Darboux-class lift paragraph), L3630–3669 (orbit covariance; the `O(ε²)` height at L3645–3646), L3686–3725 (the closer at L3699–3700, the `Missing step.` anchor at L3702, and L3719–3721), L10126–10143 (missing step (i) at L10136–10137).
- `chapters/ch17-agenda.tex` L700–765 (`sec:ch17-done`).
- `proposals/340-.../proposal-r2.md` in full; `review-r1.md` in full; `proposal-r1.md` L770–787 and the cited lines; both payload sources in full; `make_payload_340_r2.py` in full; `verify_340_r2.py` in full; all output captures.
- `proposals/339-.../ledger_record_339.txt` L30–60; `reports/ledger.md` tail; `MILESTONE.md`; `scripts/payload_kit.py` (`to_crlf_payload`, `splice_before`, CLI).

A full scan of every `chapters/**/*.tex` file was **not** performed and is not claimed. Protocol 3(c) is not triggered: round 2 changes no definition, no assumption, no scope statement and no status passage; it changes four sentences inside one paragraph that is not yet integrated.

---

## Claim under review

Round 2 adds no new mathematics. It corrects four statements inside the round-1 payload and two in the documentation, and re-verifies. The package still determines the `O(ε²)` symbol remainder `h` of the Darboux-class Presentation-A lift, closing the term 339 left open (`H_2^full = g∂_s g|_Π − h|_Π`).

**Problem A (the target this touches).** Quoted verbatim from `appH` L16–17, re-read live:

> Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label.
> Completion: PROGRAMME CONDITIONAL.

`Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label.` Sub-target: Problem A route (b) sub-problem 1 (`appH` L3713–3715) and its "orders beyond the first" clause (L10137).

**Critical-path set re-derived from the current manuscript** (`ch17-agenda.tex` L720–752, the eight-item `enumerate`): **A, B, C, D1, E, F, G-derived, N**; H, I, J optional within their stated scopes (L705, L764–765). No discrepancy between the Chapter 17 criterion and the ledger labels for these eight. D2/G-model scope limit recorded at L754–762.

---

## Checks performed

### Reproduction pack, re-run by me (not taken on report)

| Check | Result |
|---|---|
| `python -I -B verify_340_r2.py` (from the proposal folder) | **96 PASS, 0 FAIL, exit 0**; output **byte-identical** to `output_verify_340_r2.txt` (0 diff lines over 175 lines) |
| First 76 check lines vs `output_verify_340_r1.txt` | **all 76 identical**, in order — the round-1 checks are genuinely unchanged |
| `payload_kit.py selftest` | SELFTEST PASS, 23 positive controls fired |
| `payload_kit.check_payload` on the r2 payload (run in memory, no writes) | guards CLEAN, **22 positive controls FIRED**; `escape_survival` diff `{}` |
| Compile certificate (out-of-repo scratch, re-run by me) | **CERT PASS**, `rc=[0,0,0,0]`, 0 undefined citations/references, 0 multiply-defined, **Overfull hbox total 1, >2.0pt 0, max 0.245pt**, 718 pages / 4983099 B, all three probes = 1, `git diff --check` rc 0 with the trailing-space control FIRED, scratch trees removed. **Line-for-line identical** to `output_cert_340_r2.txt` |
| Right margin | The single 0.245pt box is present in the round-1 certificate too; page count unchanged at 718; PDF +343 B. **No new breach.** Max inline math in the payload is 50 chars (kit limit 90); every long expression is a display |

No DEAD control, no `CERT FAIL`, no hash mismatch.

### Splice, reconstructed independently from live bytes

I did **not** re-run the generator (it writes into the repository). Instead I reconstructed the splice from the live `chapters/appH-microscopic-proofs.tex`:

- PRE live: `sha1 359c2219411f38a47a99b99af3e929c70187b301`, **1,827,474 B** — matches the pin.
- Two-line anchor count in PRE: **1**, at **PRE line 3702**, preceded by `\r\n\r\n`. The exact stem `\paragraph{Missing step.}` occurs **9** times (the proposal's "one-line stem count 9" is correct for the exact stem; `\paragraph{Missing` alone occurs 10 times because of `Missing step (i) is gated by Problem~A`).
- CRLF-normalised r2 source + one trailing blank line = INS `sha1 d22d1a1bf3b80db0ec99f7a4ba0c97eab34ec951`, **4,643 B**, **CRLF=80** — matches.
- `PRE[:i] + INS + PRE[i:]` = `sha1 cc74e9944073b8fec6b2aa48bd0888b09c5d2a3d`, **1,832,117 B**, **byte-identical to the stored `appH-spliced-340-r2.tex`**; anchor and payload each occur once in POST; POST anchor line 3782.
- **`len(POST) = len(PRE) + len(INS)` exactly**: 1,827,474 + 4,643 = 1,832,117. ✓

### The r1 → r2 delta, proven independently (guard X0)

I applied the generator's own `CORRECTIONS` table to the round-1 bytes myself: each of S-1…S-4 occurs exactly once, and the result is **byte-identical to `payload_src_340_r2.tex`** (4,561 B, `sha1 1ff7d5acd594bdfd1c4cbdc64935b87533aea49f`). Byte accounting matches the `DELTA` line exactly: S-1 +161, S-2 +18, S-3 +56, S-4 +13, from the EOL-normalised r1 base 4,313 B (r1 carries one embedded CR at its two-line closer). A line-level diff of the two payload sources shows **exactly four changed regions and nothing else**. None of the four round-1 error strings occurs in the payload; all six pins (X3, X4, X5 round-1; X7, X8, X9 round-2) are present; the closer occurs exactly once and ends the payload. **The corrections are exactly S-1…S-4 with no undocumented edit.**

The only deviation from my round-1 S-1 snippet is a line break inside the display (the closing `\bigr]\Big|_\Pi ,` split over two source lines); the byte-level delta confirms no math byte was changed by it, and the display compiles clean.

### Independent re-derivation (mandatory; the pack accelerates, never replaces)

**(i) The central formula, by a route different from both the researcher's and round 1's.** I re-derived `σ = E^{-1}⋆X⋆E` analytically from `dU/dε = iG⋆U` and `U^{-1}⋆G⋆U = G`, giving `dσ/dε = −i[G,σ]_⋆ + U^{-1}⋆(θ_0A)⋆U`, and solved order by order:

- `O(ε⁰)`: `σ_0 = y^μ`.
- `O(ε¹)`: `σ_1 = −i[G,y^μ]_⋆ + (θ_0A)^μ`. With `[G,y^μ]_⋆ = −i(θ_0∂G)^μ` (the exact identity at `appH` L2463; higher Moyal terms vanish because `∂²y = 0`), `σ_1 = (θ_0A)^μ − w^μ = (θ_0 b)^μ`, `b = A − ∂G`. ✓ reproduces `appH` L2650.
- `O(ε²)`: `2σ_2 = −i[G,σ_1]_⋆ + i[(θ_0A)^μ,G]_⋆`, and `−i[G,(θ_0A)^μ − w^μ]_⋆ = iθ_0^{μα}[A_α,G]_⋆ − i[w^μ,G]_⋆`, so `σ_2 = iθ_0^{μα}[A_α,G]_⋆ − (i/2)[w^μ,G]_⋆ = h^μ`. ✓ **exactly the payload's formula.**

I also confirmed by hand that the `G²y`-type terms that a naive triple-product expansion produces cancel at first order in `θ_0` (they do, and the ODE route makes the cancellation automatic), so the formula is not an artefact of a truncation choice.

**(ii) An independent code path.** I wrote a separate Moyal/conjugation implementation (auxiliary-variable exponential differential operator, recursive nonzero-`θ` pair generator) and ran it on **four random generic 2D profiles of degree ≤ 4** with independent symbolic coefficients: `σ_1 = (θ_0b)^μ` and `σ_2 = h^μ` both confirmed on all four, zero failures.

**(iii) B1, the corrected 4D Poisson reduction — re-derived.** The Poisson part of `[f,h]_⋆` is `iΣ_{α,β}θ_0^{αβ}(∂_αf)(∂_βh)` over all pairs; evenness in `z^s` gives `∂_sf|_Π = ∂_sh|_Π = 0`, killing `α=s` and `β=s` on `Π`. The bracket `θ_0^{αβ}[(∂_αf)(∂_βh) − (∂_βf)(∂_αh)]` is *symmetric* under `α↔β` (product of two antisymmetric factors) and the diagonal vanishes (`θ_0^{αα}=0`), so the full double sum equals twice the `α<β` sum, i.e. the two forms in the display are equal. **The corrected identity is right.** For `θ_0^{01}=θ_0^{23}=1`, `s=2` it is `i[(∂_0f)(∂_1h) − (∂_1f)(∂_0h)]|_Π`. Test `f=z_0², h=z_0z_1`: true `2iz_0²`, round-1 form `4iz_0²` — the round-1 form is refuted. Counterexample chain re-derived by hand: `f=A_3=z_0z_1`, `h=G=z_0²+z_2²`, reduction `= −2iz_0²`, `h^s = i[A_3,G]_⋆` with Poisson part `i(−2iz_0²) = 2z_0²`, `w^2 = θ_0^{23}∂_3G = 0`, `∂_sg|_Π = 0`, `R=0` (deg A = 2). ✓

**(iv) B2, the corrected degree bound — re-derived.** Every Moyal term of order `n≥1` pairs the `n`-th derivatives of both factors, so its degree is `(deg f − n) + (deg g − n)`. A-part: `≤ degA + degG − 2` (attained at `n=1`). w-part: `deg w ≤ degG − 1`, so `≤ (degG−1−n) + (degG−n) = 2degG − 1 − 2n ≤ 2degG − 3` (attained at `n=1`). Hence `deg h^μ ≤ max(degA + degG − 2, 2degG − 3)`. ✓ Branch comparison: equal at `degA = degG − 1`, w strictly dominates for `degA ≤ degG − 2` — matches the proposal. Both refutations confirmed numerically: **P5** (`degA=2, degG=4`, `deg h = 5 > 4`) and **A constant with `G = y_0³y_1`** (`h^0 = (3/2)y_0^5` exactly, `deg h = 5 > 2`); I also derived `h^0 = (3/2)y_0^5` by hand from the `n=1` term and checked that the `n=3` term vanishes (`θ^{00}=0` forces `∂_1³(y_0³y_1)=0`). I ran **12 further random profiles** (8 in 2D up to degree 5/4, 4 in 4D): **zero violations of the corrected bound**, and the round-1 bound is violated on 4 of them. Both branches of the `max` are attained by the profiles the proposal names (I checked P1, P3, P6, S6b, S6c, S8, S8e for the A-branch and P5, S10b for the w-branch; P2 and P4 sit exactly at `degA = degG − 1`, where the branches coincide).

**(v) M2, the S6b mechanism and the P5 cancellation — re-derived by hand.** S6b: `A_0 = z_0³` has the single nonzero third derivative `∂_0³ = 6`, forcing `b = (1,1,1)` and `∂_1³G = 0`; `A_1 = z_1z_2²` has the single nonzero third derivative `∂_1∂_2² = 2`, forcing the `b`-multiset `{0,3,3}` and `∂_0∂_3²G = ∂_3²(z_3z_2²) = 0`; `A_2, A_3` are quadratic; and `w = (z_0², −2z_0z_1, z_2², −z_2² − 2z_2z_3)` is all quadratic. **All eight `T_3` vanish individually**, so `R = 0` for S6b is individual vanishing, not inter-block cancellation. ✓ I independently computed `R = [0,0,0,0]` for S6b. P5: `w^0 = y_0³ + y_1³`, and `T_3(w^0,G)` has exactly two nonzero pairings — `((0,0,0),(1,1,1))` with weight `+1` giving `6·6y_1 = +36y_1`, and `((1,1,1),(0,0,0))` with weight `−1` giving `−36y_1` — all mixed patterns vanishing because `w^0` has no mixed third derivative. They cancel; `T_3(w^1,G) = 0` as well. **The cancellation is real**, so C5 ("necessary, not sufficient") survives the removal of S6b from that evidence, with P5 (check S11) as the surviving witness. ✓

**(vi) Classical/tail split, re-derived by hand on S6c.** `h^0 = iθ^{01}[z_0³,z_1³]_⋆`; `[z_0³,z_1³]_⋆ = 9iz_0²z_1² − (3i/2)` (the `n=1` term `iθ^{01}(3z_0²)(3z_1²)` plus the `n=3` term `2(i/2)³/3!·36`), so `h^0 = 3/2 − 9z_0²z_1²`, and `h_poisson^0 = −θ^{01}(w·∂)a_1 = −9z_0²z_1²` with `(w·∂) = 3z_1²∂_0`. Hence `R^0 = 3/2`. ✓ Matches the pack.

**(vii) Hand values, all reproduced from my re-run.** S5 (P1): `g∂_sg|_Π = 0`, exact coefficient `y_0`, shift `−h^s|_Π = y_0`, and `H_1 = −y_0 ≠ 0` (the fact M1 turns on). S6c: `R^0 = 3/2`, `h^0 = 3/2 − 9z_0²z_1²`, other components 0. S7n: `h^s|_Π = −2y_0`. S7d: `h^1` difference `0`, `h^0` difference `−6y_0y_1²`. S8c/S8e: `G_1 = z_0z_1`, `h^s|_Π = 2z_0²`, `R = 0`. S8d: 20 terms, matches the hand formula. C1: `−4y_0²`; C2: `−2y_0²`; G1: shift `−1`. S9 on the five pairs: `2iz_0²`, `i`, `2iz_0²`, `2iz_1z_3`, `−2iz_0²+2iz_1²`; S9t refutes the round-1 form on all five (`4iz_0², 2i, 4iz_0², 4iz_1z_3, 4iz_1²`); S9n: `iz_0` vs `0`; S9b: `−2iz_0²` and `i·(−2iz_0²) = 2z_0²`. S10: `deg h = 2,3,4,7,5,4` against bounds `2,3,4,7,5,4`, round-1 bound violated only by P5. S10b: `deg h = 5`, `h^0 = 3y_0^5/2`. S10c: `2,4,4,2,2` against `3,4,4,2,2`. S6bt3: all eight `T_3 = 0`; S6bt3h: `T_3(z_0³,z_1³) = 36`. S11: `R = ['0','0']`. **Every documented invariant value matches.**

### Files, labels, citations, numbers

- **Round-1 preservation: confirmed.** All eight round-1 files hash exactly as recorded in the round-2 inventory (`payload_src_340_r1.tex` `deebb2a0…` 4,314 B; `make_payload_340_r1.py` `964eab60…` 6,790 B; `verify_340_r1.py` `759eecc3…` 27,824 B; `diag_340_r1.py` `1e91b6c2…` 2,203 B; `appH-spliced-340-r1.tex` `c99becce…` 1,831,864 B; `output_payload_340_r1.txt` `d3b552ea…`; `output_verify_340_r1.txt` `2ee202ba…`; `output_cert_340_r1.txt` `eac97680…`). All seven new round-2 files match their recorded hashes and sizes too.
- **Labels.** The payload defines no label and references exactly two, `\ref{def:rhoD}` and `\ref{ass:dictionary}`. I re-counted definitions across `chapters/`: `def:rhoD` 1 (`ch06`), `ass:dictionary` 1 (`ch03`), `sec:ch17-done` 1, `sec:status-A` 1. No duplicate-label risk. The certificate reports 0 undefined references and 0 multiply-defined labels.
- **Corpus consistency.** `appH` L2463 (`[x^μ,G]_⋆ = i(θ_0∂G)^μ`), L2283–2287 (degree-≤2 operator identity), L2474–2477 (`(J−M)_f` exact for degree ≤ 3), L2510–2516 (`N_χ` = "the sum of the odd terms of order at least three … vanishes when s is affine"), L2650 and L3565 (first-order symbol, `b = A − ∂G`), L3568–3571 (slice as the zero set of `σ²`, IFT with `∂σ²/∂y² = 1` at `ε=0`), L3645–3646 (orbit height with an `O(ε²)` remainder) were each read live and match the payload's usage. The conjugation ordering is the one consistent with L2650: control C3 confirms the opposite ordering yields `b = A + ∂G`.
- **Stale-passage check, re-confirmed.** A live scan for `h^\mu`, `Tail(`, `σ^μ=y^μ`, `\exp_\star`, `E^{-1}` and `O(\epsilon^2)` found **no** existing passage stating a second-order symbol remainder, claiming `h = 0`, or claiming evenness forces the second-order slice coefficient to vanish. The `h^\mu` hits in `chapters/` are all metric traces `h^\mu{}_\mu`, unrelated.
- **Citations.** The payload defines no label and adds or changes no BibTeX entry, so `citecheck.py` has nothing new or changed to check; it was not invoked. No literature claim is made. **Nothing in the package rests on an unchecked citation.**
- **Rule 7 (no unsourced numbers).** Every number in the payload is derived and reproduced: `2(z^0)^2`, the two degree branches, the `Tail`/`N_χ` structure. The round-1 regime number `deg A + deg G ≤ 5` is **gone from the payload** (no bare `5` regime remains) and is explicitly marked withdrawn in the proposal.

---

## Findings

### Resolution of the round-1 findings

**B1 (blocking) — RESOLVED.** The display is now the double sum over `α,β ≠ s` together with its antisymmetrised `α<β` form. Re-derived above; the spurious factor `2` and the dropped `−(∂_βf)(∂_αh)` term are both gone; the form is consistent with the `Tail` definition two displays earlier; the trailing "which is not zero in general" and the counterexample `h^s|_Π = 2(z^0)^2` are unaffected and re-verified (S9b). The single deviation from my S-1 snippet (a line break inside the display) changes no math byte.

**B2 (blocking) — RESOLVED.** The bound is now `max(deg A + deg G − 2, 2 deg G − 3)`. Re-derived above from the two degree budgets; both refutations of the round-1 bound are asserted with teeth (S10t on P5, S10b on the constant-`A` profile) and I reproduced both independently, plus 12 random profiles with no violation. Both branches attained.

**M1 (major) — RESOLVED.** "the exact slice is `O(ε³)`" is replaced by "the second-order coefficient of the slice vanishes: `y^s = −ε g|_Π + O(ε³)`". This is exactly what the payload's own displayed slice formula plus `h^s|_Π = 0` and `∂_sg|_Π = 0` give, and nothing more. The generically nonzero first-order term is documented (P1: `H_1 = −y_0 ≠ 0`, confirmed in my re-run).

**M2 (minor) — RESOLVED.** The S6b note in `verify_340_r2.py` (L427–431) and the proposal's mechanism paragraph now state individual vanishing of all eight `T_3`, with S6bt3 as the check and S6bt3h as teeth. I re-derived the mechanism by hand and independently; the P5 cancellation (`±36y_1`) is real and is now the surviving evidence for C5 via S11. The payload never contained the false claim, so no integrated text is affected.

**M3 (minor) — RESOLVED.** The documented capture command redirects and appends nothing. My re-run produces a capture ending with the single script-printed `EXIT 0`, byte-identical to the recorded file.

**M4 (minor) — RESOLVED.** The closer is my S-4 sentence verbatim ("This determination leaves Problem~A OPEN and its completion PROGRAMME CONDITIONAL."), distinct from the preceding paragraph's closer at `appH` L3699–3700 ("Problem~A remains OPEN; its completion remains PROGRAMME CONDITIONAL."), which I re-read live. One scoped status sentence, same two labels.

### New findings

**None blocking. None major. No minor.** Four informational observations, none requiring action and none affecting the verdict:

- **(N1, informational)** `verify_340_r2.py` L426 computes `R4b` (the S6b remainder) but never prints or checks it, while the note at L427 asserts "R = 0 here". The fact is true — I computed it independently — and is covered indirectly by S6bt3 plus the degree bound (every argument has degree ≤ 3, so no `n ≥ 5` term can appear). A one-line `check` would make the note self-supporting. Optional.
- **(N2, informational)** The corrected bound reads `-1` in the fully degenerate case `A` constant and `G` linear (`deg A = 0`, `deg G = 1`), where `h ≡ 0`. No profile in the pack and no use in the payload is affected (the bound is invoked only against the corpus "exact for a symbol of degree at most 3" record, where `deg ≥ 2` throughout). No action.
- **(N3, informational)** The payload's opening sentence lists `E = exp_⋆(iεG)` and `σ^μ = E^{-1}⋆X^μ⋆E` among "the notation of the paragraph on the constant-block restriction lift", but that paragraph (`appH` L3557–3572) defines neither. The formula is correct and is the one consistent with `appH` L2650 (C3). Wording only.
- **(N4, informational)** The parity paragraph states its hypothesis as "for `f,h` even", which is sufficient but stronger than necessary (only `G` and the `θ_0`-partner components `A_α` with `θ_0^{sα} ≠ 0` need be even; `A_s` is irrelevant — S7d). The proposal's own scope bullet records the sharper hypothesis and warns against the looser phrasing. A sufficient condition is an accurate statement, so this is not a defect in the payload.

---

## Scope of what is established

**DERIVED and verified (unchanged from round 1, re-confirmed this round by an independent route).** The second-order symbol remainder `h^μ = iθ_0^{μα}[A_α,G]_⋆ − (i/2)[w^μ,G]_⋆`; its classical/tail split with `R^μ`; the degree criterion for `R^μ` (**necessary, not sufficient** — P5 cancellation and S6b individual vanishing both verified); the exact second-order slice/orbit-covariance coefficient `g∂_s g|_Π − h^s|_Π`, which closes the term 339 recorded as undetermined; the 2D rank-two parity vanishing; the 4D failure of that parity with an explicit classical counterexample. These are **established identities/derivations** within the stated Darboux-class, constant-nondegenerate-`θ_0`, smooth-background regime.

**Established this round (the corrections).** B1's reduction identity and B2's degree bound are **proved**, not merely checked; M1's rewording is a restatement of an already-displayed formula; M4 is wording. C14 and C15 as classified in the proposal are correct.

**Conditional / bounded.** Everything is a statement about the **symbol** of the dressed coordinate matrices at **one order** (`ε²`) of **one ingredient** (the slice/orbit height). The cut, the canonical momenta, the state, the centre, the Presentation-A algebra of `def:rhoD` beyond first order, the Theta error control (object (b)) and `ass:dictionary` are **not** extended. `h = 0` is **false** (C12), including with `R = 0`.

**Open.** Problem A. `Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL.` (verbatim, `appH` L16–17). No label is changed. Route (b) sub-problem 1 remains open and, per `appH` L3719–3721, the sub-problems "do not meet the item by themselves". Missing step (i) remains OPEN and gated by Problem A, and its "nor orders beyond the first" clause at `appH` L10137 remains accurate, because the algebra as a whole is still not constructed beyond first order.

**Withdrawn, honestly.** The round-1 regime number `deg A + deg G ≤ 5` is withdrawn rather than recomputed. That is the correct call: it was derived from the false bound, and the correct regime for the corpus "exact for degree ≤ 3" record is the conjunction `deg A + deg G ≤ 5` **and** `deg G ≤ 3`, which is a new claim about an operator-level step this package does not perform. The surrounding text in "Remaining open step" item 1 remains correct without it: it now states the corrected bound and says the regime must be recomputed when the step is attempted.

**Avenues that could still favour the infrared / full-GR derivation (ranked; scoped observations only, no research originated here).**
1. **Operator-level second order** (the proposal's own item 1, and the most promising): turn the derived symbol into a derived operator identity `J'_μ = σ^μ(J^Y)` using the corpus records at `appH` L2283–2287 and L2474–2477, recomputing the degree regime from `max(deg A + deg G − 2, 2 deg G − 3) ≤ 3`. This is the step that would move the package from a symbol datum toward the Problem A target.
2. **Extend the symbol determination to `O(ε³)` and to the momenta/state ingredients** — the natural next order on the edge `A.beyond-first-order-algebra-all-orders`.
3. **Carry the second-order coefficient into the orbit-covariance/centre chain** rather than the slice alone (the package covers G1/G2 only).
4. **Second-order cut** (avenue 2): the boundary-transport formula at `appH` L3577–3588 is first order and gates the missing-step (i) chain.
5. **Second-order canonical momenta and induced density**, and **second-order gauge covariance of the cut and centre forms** (331/332 are a different order; the 327/333/334/335 line is bounded negatives and should not be re-attacked without new structure).
6. **The Theta error control** (object (b), route (a)) — a distinct object; do not merge it with this line under the conflation guard.

---

## Recommended disposition

**Integrate as ordinal 237**, inserting `payload_src_340_r2.tex` before the unique two-line anchor at `chapters/appH-microscopic-proofs.tex` line 3702 (the `\paragraph{Missing step.}` of the Problem A block), as in round 1. Insertion is preferred over the 339 by-slug record because the determined `O(ε²)` coefficient belongs next to the first-order paragraph that leaves the remainder open, and because the corpus currently records that remainder as undetermined at `appH` L3646 and in 339's ledger record.

`reports/ledger.md` confirms "Next free ledger ordinal 237; next proposal ID 340", so 237 is free.

Integrator notes (mechanical only): the PRE pin `359c2219…` / 1,827,474 B and the anchor are unchanged, so the splice is deterministic; the payload must end with `closer CRLF CRLF` (it does); re-run `make_payload_340_r2.py` and the compile certificate after the edit, and confirm the PRE pin has not moved if another chain integrates `appH` first. **The author merges.**

---

## Corrected snippet

Not applicable — no correction is required. The four corrected passages in `payload_src_340_r2.tex` are the smallest accurate record of the results, they use my round-1 snippets S-1…S-4 (S-1 with one cosmetic line break that changes no math byte; S-4 verbatim), and they need no new physics and no extra assumption.

---

## Milestone decision

**MILESTONE: none.**

- Trigger 1 (derives an important remaining step for a Chapter 17 critical-path problem): **not met.** Round 2 changes no result at all — it corrects four sentences in a payload that was never integrated. The underlying round-1 result is a sub-datum of route (b) sub-problem 1, which the corpus itself says does not meet the Problem A item by themselves (`appH` L3719–3721), and it extends neither the cut, the momenta, the state nor the centre beyond first order.
- Trigger 2 (new no-go ruling out a class of routes the manuscript keeps open): **not met.** `h = 0` being false answers an avenue question from 339; it does not close or rule out any route the manuscript keeps open.
- Trigger 3 (an already merged or accepted claim is wrong): **not met, no `PRIOR-CLAIM-ERROR`.** The two formula errors were in the new, never-integrated 340 payload. 339's accepted `H_2 = g∂_2 g|_Π` is correct and is *completed* by 340, not contradicted.
- Trigger 4 (status/priority/completion change): **not met.** None proposed, none made.
- Trigger 5 (structural change to the core, or a scope change making a critical-path dependency optional): **not met.** No definition, assumption, scope statement or status passage changes.

**FLAGS: none.** No label change (so no `LABEL-CHANGE-PROPOSED`, no `AUTHOR-DECISION`); the insertion-vs-by-slug choice was settled by my round-1 disposition and the researcher followed it, so no `RESEARCHER-DECISION`; no previously accepted claim is shown wrong; not a breakthrough; and no literature or field-context question arose that I could not settle from the repository, so no `SME-CONSULT`.

**PROGRESS: improving.** Round 1 left 6 open findings (2 blocking, 1 major, 3 minor). Round 2 closes all six, introduces no new blocking or major finding, and the core derivation is untouched and re-confirmed by a third independent route. The researcher also closed rather than reopened: the S6b mechanism was corrected in the direction my round-1 review indicated, the hypothesis control that fired on the first round-2 run was fixed by replacing the test data rather than weakening the control, and the regime number was withdrawn rather than patched.

**OPEN: 0/0** (0 unresolved blocking, 0 unresolved total; the four informational observations above require no action).

---

## Compliance confirmations

- **Read-only.** No file in the repository was created, modified, staged or committed by me. `git status --porcelain` at the end of this review is identical to the session start (the same four modified files — `chapters/appH-microscopic-proofs.tex`, `chapters/ch12-hbev.tex`, `reports/graph/frontier.yaml`, `reports/ledger.md` — and the same untracked proposal folders). My verification output was written to a system temp directory outside the repository; the compile certificate ran in an out-of-repo scratch tree that the kit removed.
- **No research originated.** Every computation above re-derives or tests a claim the researcher submitted; the ranked avenues are scope observations.
- **No label change.** No status, priority or completion classification is added, removed or altered; the payload's closer restates the current Problem A labels verbatim.
- **Spacetime remains emergent.** Nothing in the package makes the metric or spacetime fundamental or non-emergent.
- **Rule 6.** §"Scope of what is established" classifies each result as derived / conditional / open / withdrawn. **Rule 7.** every number in the payload is derived and reproduced; the one round-1 number derived from a false bound is withdrawn. **Citations.** no new or changed BibTeX, so `citecheck.py` was not invoked; all corpus line references were read live.
- **Claim-type discipline applied.** The degree criterion is recorded as necessary-not-sufficient, not as an equivalence; the parity conclusion as the vanishing of the second-order coefficient, not as `y^s = O(ε³)`; the 4D result as bounding the *explanation* of the 325 D1 scaling, not its numerics; objects (a) and (b) of the frontier edge kept distinct.

*This `ACCEPT` is a review verdict, not merge approval. Only the author merges.*