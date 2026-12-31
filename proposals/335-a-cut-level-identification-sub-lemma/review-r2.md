VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: none | PROGRESS: improving | OPEN: 0/0

## Verdict

The revision is complete and correct on every point I raised: all four verbatim corrections are byte-identical to my wording modulo em-dash rendering, all eight findings are closed, the pack is green and non-vacuous, and the spelling-gap headline keeps my framing exactly — but five minor text defects remain, one of which is a sign slip that contradicts the 333 ledger spelling and one of which conflicts with the routing record the package itself cites, so ACCEPT is not yet available.

## Source reading

**Digest + targeted reads.** `python scripts/make_digest.py --check` prints `DIGEST CURRENT`. `chapters/` and `bib/` are clean (`dirty-chapters: no`); the package changes no definition, assumption, scope statement or status passage and ships no manuscript edit, so protocol 3(a)-(d) is not triggered. **I performed no full scan and do not claim one.**

Per the standing note that `--check` is vacuous on this permanently-dirty tree, I re-derived every pin and anchor from live bytes rather than the digest. The `appH` pin re-derived from bytes is `bytes=1820239 sha256_16=360180a3619eddab CRLF=10981 bareLF=0`, matching A1 and the dispatch exactly. No file was unreadable.

Read this pass: `review-r1.md` in full (42,463 B); `proposal-r2.md` in full (1,060 lines); `verify_335_r2.py` in full; `chapters/appH-microscopic-proofs.tex` at L16-17, L2241, L2266, L2278-2280, L2289, L2292, L2295-2296, L2445-2446, L2593, L2902, L2909-2913, L3096, L3577, L3596-3604, L3627-3628, L3633-3634, L3642-3645, L3653-3661, L3681-3684, L3695-3700, L3709-3712, L3719-3721, L3734-3735, L4487-4489, L4964, L5012-5013, L5094, plus a full mechanical sweep of `prepared` over all 30 chapter files; `chapters/ch17-agenda.tex` L686-707, L718-755; `proposals/327-.../proposal-r1.md` L65, L191-197, L203-205, L301; `proposals/327-.../proposal-r4.md` L374-385, L470, L541-577, L897-900; `proposals/333-.../proposal-r2.md` L188-198; `reports/ledger.md` L10409-10473, L10502-10509, L10562-10565, L10581-10593; `reports/graph/frontier.yaml` L18-57; `MILESTONE.md` in full.

**Not independently verified:** the contents of `reports/sme-scout-20261229-1113.md` (existence only), as in r1. No citation check was needed: no BibTeX entry and no external literature is cited, so `scripts/citecheck.py` is not applicable.

**Disclosure.** My own `importlib` load of `verify_335_r2.py` (to compute the B5 residual sign) created `proposals/335-a-cut-level-identification-sub-lemma/__pycache__/verify_335_r2.cpython-311.pyc`. It is git-ignored (`.gitignore:2`) and invisible to `git status`, which is byte-identical to session start. I did not delete it, since my rules forbid writes; it is inert.

## Claim under review

**Claim (C1).** The `Xi` clause of the third 327 hypothesis (shared cut) — that `omega_prep` carries the same cut dressing `Xi` as `omega_lift` — is not derivable from the matrix theory and corpus records at HEAD `cd4bc37`. Primary component: corpus absence. Secondary component, re-ranked in r2: the 327 hypothesis-spelling gap plus the primary absence. Explicitly not a no-go; no class bounds existence. Plus the new record-level forward item C9 (the spelling gap) and the carried branch relation C10.

**Original target.** Avenue 1 of the chain-4 head edge `A.route-b.lifted-versuspared-state-identification` — verbatim at `proposals/333-a-prepared-state-first-order-derivative/proposal-r2.md` L337-340 of the r2 proposal, quoting `333 proposal-r2.md` L305-313: "*Success:* a cut-matching lemma, or a named obstruction to it." The package satisfies the second disjunct.

**Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label.** Quoted verbatim from the problem-ledger appendix at `chapters/appH-microscopic-proofs.tex` L16: "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label." L17: "Completion: PROGRAMME CONDITIONAL." Corroborated by the closers at L3633-3634 and L3699-3700. Unchanged by this package.

**Scope qualifier that travels with it.** Bounded to the integrated corpus at HEAD `cd4bc37`; the Darboux-lift class; first order in the background gradient; and the `Xi` clause of (H3) only.

## Checks performed

**Files and hashes.** All eight dispatch hashes reproduce: `proposal-r2.md` 66,256 B / `734639666e05ab7e`; `verify_335_r2.py` 42,698 B / `57db4d3fbfde4263`; `output_verify_335_r2.txt` 5,872 B / `9f48a93a60cb87e4`; `output_selftest_335_r2.txt` 8,757 B / `a78e03529bd07985`; and the five r1 files byte-intact at their r1 hashes. `verify_335_r2.py` is LF, pure ASCII, no BOM; both captures CRLF (62, 125); `proposal-r2.md` is LF, pure ASCII, **zero** backslashes and zero non-ASCII bytes — confirming the proposal's ASCII-rendering note (L266-267) and D6.

**Pack re-run (task 8), independently, under hard timeouts, `python -I`.**
- Main: exit 0, `--- verify_335_r2: 61 checks, 0 failures ---`, 61 `[PASS]` lines, 0 FAIL/DEAD, hash `9f48a93a60cb87e4` — **byte-identical** to the capture.
- Selftest: exit 0, `--- selftest summary: 62 perturbations, 62 fired; 0 dead ---` then `--- baseline after selftest: 61 checks, 0 failures ---`, hash `a78e03529bd07985` — **byte-identical**.
- Control arithmetic checked: 31 A-checks (1 + 26 needles + 4) + 8 B-controls (7 checks, B5 twice) + 23 C-checks = 62 controls for 61 checks, as the proposal states.
- r1 pack re-run by me too: main `3b5dbd58dcaefc62`, selftest `90515c5eb1b540c9`, both byte-identical, exit 0.
- `python scripts/payload_kit.py selftest` → `SELFTEST PASS (23 positive controls fired; splice/replace/bib invariants hold)`, exit 0. `payload_kit.py cert` is not applicable: no payload, no splice, no generator, no bib entry (the folder holds exactly the 9 listed files).

**The A31 control fix is genuine (task 8).** `check_A31` (verify_335_r2.py L376-393) now reads `word = "constant block" if corrupt else UNINTEGRATED` with the assertion `ok = (len(hits) == 0)` unconditional on `corrupt`: the corrupt branch changes the **input** (the swept phrase), not the logic. It fires for the right reason because "constant block" genuinely occurs — I counted 142 hits in `appH` and 1 in `ch06-entanglement-equilibrium.tex`, so `hits` is non-empty. I then checked the convention systematically across **all 16 check functions in both packs**: no `ok =` assertion in either `verify_335_r1.py` or `verify_335_r2.py` references `corrupt`. Every corrupt branch (A1 expected-pin, needle substitution, A28 range, A29 word, A30 record list, A31 phrase, B1 transpose, B2 symmetry, B3 symmetry, B4 dropped density, B5 two modes, B6 constant-in-varying-case, B7 general `Xi`) alters an input only. **No corrupt branch was weakened to reach 62.**

**Needles recounted independently (my own script, not the pack's).** All 26 corpus needles A2-A27 and all 23 record needles C1-C23 recount to their expected values against live bytes with collapsed-whitespace search: **0 mismatches**. Specifically confirmed C16 `lifted cut algebra` = 4 in 327 r4, C17 = 7 in 327 r1, **C18 = 0 and C19 = 0** for `representative`, C7 = 2, C8 = 2.

**A28 verified (task 3).** `appH` L3540-3740: `\Xi` 0, `O_\epsilon` 0, `alpha_\epsilon` 0. Slice range L2895-2935: 13 / 9 / 3. Whole-file `\Xi` count 119, so the range choice is what carries the absence, exactly as F1 requires.

**F5 sweep recounted myself (task 7).** 19 occurrences over 30 files: 18 in `appH` + 1 in `ch03-matrix-action.tex`. The 16 `appH` lines carrying it are L3603, L3627, L3695, L4488, L4964, L5012, L5094, L6800, L6802, L6831(x2), L6843, L6847, L7094, L7100, L7118, L7143(x2) — the proposal's enumeration is complete and accurate. L6853 and L7113 carry **no** occurrence (closers, confirmed). The single `ch03` hit is L912.

**Independent algebraic re-derivation (mandatory; my own scripts outside the repo, `python -I`, hard timeouts).** 15 checks, 0 failures after I corrected three ill-posed tests of my own (see Findings, note on my own errors):
- **G1a/G1b** general split, n=4, **no symmetry imposed**: `eps^1` coefficient of `O^T C O` is `dC + Xi^T C_0 + C_0 Xi` (matches B7); `eps^2` is `Xi^T dC + dC Xi + Xi^T C_0 Xi`.
- **G2a/G2b**: the antisymmetric collapse residual is exactly `(Xi^T + Xi) C_0` as an identity for general `Xi`, `C_0` — confirming B7's collapse claim and my T1/T2.
- **G3a**: `eps`-coefficient of `P_e^T C_e P_e` with `P_e = M_e O_e`, `M_e = I + eps W`, `O_e = I + eps Xi` is `dC + [C_0,Xi] + {W,C_0}` — **matches my T8 and B4**, confirming the 327 row-7 / DRAFT-L555 factor by derivation rather than assumption.
- **G3b/G3c** (value-add): the first-order factor is **order-independent** — `O_e M_e` gives the same `dC + [C_0,Xi] + {W,C_0}` — and only the second-order coefficient distinguishes the two orderings. This is a fact about the model worth recording: the `P_e = M_e O_e` spelling is not load-bearing at first order.
- **G4a**: dropping the density factor leaves residual exactly `-{W,C_0}`, and entry `[0,1]` is `-C00*W01/2 - C00*W10/2 - C01*W00/2 - C01*W11/2 - ...`, term for term the string the proposal quotes at L813.
- **G5a-G5d**: the B5 teeth. Differing `Xi'` residual is exactly `[C_0, Xi - Xi']` and nonzero, as documented. **Differing-`W` residual is `+{W - W', C_0}`, not the `-{W - W', C_0}` the docstring and proposal state** — see F9.
- **G6a**: B1's corrupt residual is exactly `2*Xi*C_0`, confirming my T3.
- **G7a-c**: numeric confirmation at n=4 against a genuine `scipy.linalg.expm` — central difference matches `dC + [C_0,Xi]` to <1e-6; `expm(eps Xi)` orthogonal to <1e-12; truncated vs genuine exponential agree to <1e-6 at `eps=1e-3` (re-confirms 334 F4 on independent input).
- **G12/G13 (teeth requirement)**: B2's corrupt tooth is `6*S00*x0 + 4*S01*x1 + 2*S11*x0 + 2*S12 + 2*S22*x3 + 4*S23*x2`, **term for term my r1 T12**, and is a nonzero polynomial in 10 independent symbols. The teeth remain generic symbolic non-vanishing expressions, not special-point values, as T13/T14 established.

**Anchors verified live.** Every anchor below read verbatim at the cited file and LF line: `appH` L16-17 (status labels), L2241 (`theta_0` fixed), L2266, L2278, L2279, L2280, L2289, L2292, L2295-2296, L2445, L2446, L2593, L2902, L2909-2913 (L2913 **does** carry `1_R(J)` — F6 restoration confirmed), L3096, L3577, L3596-3597, L3598-3600, L3600-3602, L3602-3604, L3627-3628, L3633-3634, L3642-3643, L3644-3645, L3653-3655 (Hessian half only), L3657, L3659-3661, L3681-3684, L3695-3696, L3699-3700, L3709-3712, L3719-3721, L3734-3735, L4487-4489, L4964, L5012-5013, L5094. `ch17` L688-693, L705 (H/I/J optional), and the enumerate L720-752 containing exactly 8 items at L721 (A), L724 (B), L728 (C), L732 (D1), L738 (E), L740 (F), L743 (G-derived), L747 (N). 327 `proposal-r1.md` L65, L191-197 (routes (i)-(iv)), L203-204, L301; 327 `proposal-r4.md` L374-376, L378-379, L381, L383, L385, L470, L541, L547, L549-553, L555, L573-576, L897-900. 333 `proposal-r2.md` L188-189, L192-198. `ledger.md` L10416, L10419, L10433, L10441-10445, L10455-10465, L10472-10473, L10502, L10506, L10509, L10562-10565, L10590-10593. `frontier.yaml` L24-27, L29, L31, L48, L50, L52-57. `MILESTONE.md` L10-25.

**Diff scope (task 1).** r1 532 lines → r2 1,060 lines (+528). I diffed every changed r1 line (353) against the findings. Each maps to F1-F8, disposition items 1-4, the branch clarification, or the revision-note/pack-documentation growth. Growth accounting: revision note L29-178 (protocol-required, per finding); new Section 7 L689-722 (disposition item 4); Section 4 expanded 26→88 lines (F2); Section 2 expanded 30→53 (F1); Section 3 +9 (F5/F6); claim table 9→11 rows (C4b per F8, C5b per F2, C9 per item 4, C10 per the clarification); verification-scripts section 64→125 lines (the 47 new pins); Decisions +18 (D6-D14). **No new mathematics and no new assumption**: B4 derives an object already recorded at 327 row 7 and verified at my T8; B5 applies B4's factor with teeth; B6 is the product-rule expansion of the corpus's own `div(theta_0 partial lambda)`; B7 is my own T1/T2. I found no silent change elsewhere.

## Findings

**F9 — Severity: minor. Location:** `verify_335_r2.py` L564-565 (B5 docstring); `proposal-r2.md` L816.
**Finding.** The B5 differing-density tooth is documented as residual `-{W-W',C_0}`; the code computes `+{W-W',C_0}`.
**Reason.** The pack defines `res = sp.expand(lift - prep) - (dCl - dCp)` (L589). With `prep` built from `W'`, `lift - prep = {W,C_0} - {W',C_0}`, so `res = {W - W', C_0}`. I verified symbolically with the pack's own helpers: entry `[0,1]` is `C00*W01/2 + C00*W10/2 - C00*Wp01/2 - C00*Wp10/2 + ...`, and `res - {W-W',C_0}` is zero while `res + {W-W',C_0}` is not. The `Xi'` tooth is correctly documented (`[C_0, Xi-Xi']`, verified). The B4 tooth `-{W,C_0}` is also correct (verified), so this looks like a carry-over from B4. The 333 ledger record already spells it positively — `ledger.md` L10464-10465: "differing densities leave the residual {W1-W2, C0}, generically nonzero" — so r2's text contradicts the record it builds on. No claim depends on the sign; the residual is nonzero either way and the control fires.
**Required action.** Change `-{W-W',C_0}` to `+{W-W',C_0}` in the B5 docstring and at proposal L816 (or define the residual as `prep - lift`). No new physics.

**F10 — Severity: minor. Location:** `proposal-r2.md` L932-933.
**Finding.** "**D1-D5 (r1) stand unchanged**" is inaccurate: F2 supersedes D4 and F1/F3 supersede D1.
**Reason.** r1's D4 (L449-452) states the orbit-representative freedom "requires only a gauge-fixing assumption, not a proof of impossibility". F2's corrected position is stronger: the component needs **no new assumption**, because the corpus supplies the gauge as an input (r2 L655-656). r1's D1 (L431-439) presents "the structural analysis (C2, C7) as the positive content distinguishing it from a bare corpus-absence restatement"; F1 re-classifies C2 as conditional and F3 removes C7's newness. Since the disposition is a by-slug ledger record, a stale D4 could propagate into the record text.
**Required action.** Qualify the sentence: D2 and D5 hold as stated; D1's "positive content (C2, C7)" and D4's "requires only a gauge-fixing assumption" are superseded by F1/F3 and F2 respectively.

**F11 — Severity: minor. Location:** `proposal-r2.md` L734 (claim row C4b).
**Finding.** C4b is labelled "**Established**" for the orbit-invariant half without the constant-`theta_0` qualifier that F4 required for C4.
**Reason.** C4b cites `appH` L3653-3655 for `W`'s orbit-invariance. That record holds for constant `theta_0` (F4; `appH` L2241). Row C4 immediately above carries the qualifier ("Established for constant `theta_0`") and the prose at L269-271 and L618-621 states it, so the substance is on the record — but the new row added in r2 does not, which is the same class of imprecision F4 addressed.
**Required action.** Add "(for constant `theta_0`, as C4)" to C4b's class cell.

**F12 — Severity: minor. Location:** `proposal-r2.md` L684-687, and L309-310.
**Finding.** "None of items 1-3 is dispatchable within-core at the present HEAD" conflicts with the review the package cites two sentences later.
**Reason.** `review-r1.md` ranks the `S_h`-representative clause second among relaxations and calls it "the most promising *within-core* item this review surfaces". Item 3 of r2's Section 6 **is** that clause, and unlike items 1-2 it does not require the author-held route-(a) supply. The blanket statement, read plainly, says no within-core package could attack it.
**Required action.** Split the sentence: items 1-2 are gated on author-held supply; item 3 requires no such supply but is bounded by the four recorded defects (`appH` L2279, L2280, L2295-2296, L2446) and was ranked by the review as the most promising within-core relaxation.

**F13 — Severity: minor. Location:** `proposal-r2.md` L532-538.
**Finding.** The scoped-sweep enumeration lists the 16 `appH` records but not the single `ch03-matrix-action.tex` occurrence, although the per-file counts are given.
**Reason.** My recount finds the `ch03` hit at L912: "(This is the algebra of Chapter~10, prepared here.)" — prose, plainly not a prepared-state construction. The substantive claim "no occurrence is a Darboux-lift prepared-state construction" is therefore unaffected and true; only the enumeration is incomplete, which is the defect F5 was about.
**Required action.** Add a clause identifying the `ch03` hit as prose.

**Note on my own errors, recorded for the audit trail.** Three of my first-pass checks failed and all three were my premises, not the pack: I omitted the `Xi^T C_0 Xi` term at `eps^2` in G1b; I assumed the `M_e O_e` vs `O_e M_e` ordering would change the first-order factor (it does not — G3b/G3c); and I mis-differentiated `x_0^3` with respect to `x_1` when hand-checking B6, which made me briefly doubt the quoted polynomial. After correction all pass, and my closed form `-tx01*(2*x0*x1 + x2) - tx02*(x1 + 2*x2*x3) - tx03*x2**2` matches B6's output exactly. **No finding rests on my initial errors.**

**No blocking findings. No major findings.** The pack is green and non-vacuous, every anchor is verbatim, the algebra is independently confirmed on more general input, and hygiene is clean.

## Scope of what is established

**Proved / established (verified live by me this pass):**
- The corpus-absence records: `appH` L3602-3604, L3627-3628, L3695-3696 (A2, A3 count=2). The corpus does not construct the prepared state in the Darboux-lift class, scoped to the integrated corpus at HEAD `cd4bc37`.
- The state/cut split `appH` L2909-2913 and its algebra: general form `dC + Xi^T C_0 + C_0 Xi` (G1a), collapse to `dC + [C_0,Xi]` with residual exactly `(Xi^T+Xi)C_0` (G2a/G2b), `expm(eps Xi)` orthogonality and truncation harmlessness (G7), and the full 327 model factor `dC + [C_0,Xi] + {W,C_0}` **derived** from `P_e = M_e O_e` (G3a) — confirming 327 row 7 and DRAFT L555 independently.
- The orbit-dependence of the cut (`appH` L3642-3643), its mechanism (L2289) and its equivariance (L2292).
- That the corpus supplies an `S_h` selection fixing a canonical first-order-unique orbit representative **as an input gauge** (L2266, L2278, L2445), carrying all four recorded defects (L2279, L2280, L2295-2296, L2446) and buying "canonicity ... and not constructibility" (L3659-3661). This closes F2: r1's "a gauge-fixing the corpus does not supply" was wrong and is retracted.
- Orbit-invariance of the first-order Jacobian density **for constant `theta_0`** (L3653-3655, L2241), with B6 verifying both halves of the divergence.
- The ceiling `appH` L3719-3721; the Problem A labels L16-17; the ch17 critical-path set (8 items, L720-752) and H/I/J optionality (L705).
- The spelling-gap measurement: "lifted cut algebra" 7 and 4 times in the two 327 records, "representative" **0** times in both, and 0 times across `chapters/**/*.tex`.

**Conditional:**
- C2/C3's instantiation for the **lifted** cut: the algebra is established, but the identification rests on the corpus analogy at L3600-3602 and on the 327 model `P_e = M_e O_e` (rows 6-7), not on a corpus-named generator. `Xi` occurs 0 times in `appH` L3540-3740.
- The cut-side cancellation: holds **within the 327 model**, not as a corpus-grade identity.
- C7's reduction: 327's framing, carried; the delta is the structural reason plus the representative clause.
- C10: carried from 331/333; no new mathematics.

**Open:** the `Xi` clause of (H3); the density `W` clause, gated on the reading question; the named missing step `dC^prep/deps|_0` (327 row 17); the construction of `omega_prep`; route (a)'s five supplies.

**Classification: PROGRAMME-CONDITIONAL / diagnostic. Not DERIVED.** Nothing is discharged. **Problem A remains `Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL.`** The package is correctly not a no-go: no class bounds existence (stated at L186, L220-221, L660-661, L730, L943, L1022). It correctly refuses to claim discharge of the density clause (L350-352, L1019-1020).

**Hygiene.** No closure by scope. No status, priority or completion label added, removed or changed; the scoped status sentence (L312-317) preserves all three verbatim. Spacetime and the metric remain emergent (L18-19); no structural change; no `REJECT`-on-non-emergence condition. No invented citations or numbers — every line number, row number, count, byte count and hash I checked matches live bytes. Right-margin/Overfull checks correctly not applicable (no candidate bytes). **Confinement verified:** `git status --porcelain` at session start and end is identical; the `appH` pin is unchanged; no manuscript, payload, splice, bib or build change.

**Relaxations that could still favour the derivation, ranked** (named from the records; I originate none):
1. **The reading question (S)** — under (S), `W = 0` and the density clause is vacuous at first order (`ledger.md` L10460-10461), reducing (H3) to the `Xi` clause alone. Highest impact. Gated: within-core/STRUCTURAL with undischarge protocol-3(a) scan debt (`frontier.yaml` L26); not a queue entry.
2. **The `S_h`-representative clause** — now Section 6 item 3 of this package and the review's most promising *within-core* item. It would convert the secondary obstruction into a definite hypothesis or remove it. Bounded by the four recorded defects. See F12 on its dispatchability.
3. **A corpus or derived statement of the restricted lifted covariance *with* the density factor**, replacing `P_e = M_e O_e` (327 r4 L898-900). Would take C2/C3 from model-conditional to corpus-grade and directly answers F1.
4. **A construction of `omega_prep` on the lifted cut algebra**, or a proof the background dynamics prepares such a state — the true primary gate (327 r1 L193-194, "the direct, upstream-gating route"). Gated on route (a), author-held, not dispatchable within-core (`frontier.yaml` L50).
5. **Avenue 3, dictionary-free response identity** — positive-aimed at the named missing step; fallback is an obstruction; upstream-gated on route (a).
6. **Route (b) of the Missing step** — re-deriving the chains of the other critical-path problems without `ass:dictionary` (`appH` L3709-3712). The broadest relaxation: it bypasses the sub-problem-1 STATE clause rather than attacking it.

## Recommended disposition

**Revise the five minor items, then record by slug.** Do not integrate: the package ships no manuscript text and correctly requests none (L745-759), and its content is a bounded obstruction. Consistent with 327-334, the disposition is a by-slug ledger record, ordinal-free, with corrections F9-F13 applied in the record text. All five are wording-only; **none needs new physics or a new assumption**.

**Milestone assessment (task 10), independently judged against `MILESTONE.md`.** No trigger fires. (1) No step is derived. (2) Not a no-go: no class bounds existence. (3) **No merged or accepted claim is shown wrong** — and this is the item the r2 headline had to be framed correctly to avoid. It is: the package states the spelling gap is "an **incompleteness in the hypothesis spelling**, **not** a prior-claim error" (L199-200), grounds it in row 15's "**input** (hypothesis)" and row 13's "**unresolved**" classifications (verified at 327 r4 L383, L381), in the DRAFT's own disclaimer (L574-576, verified verbatim), and in the DRAFT's non-integration (A31: 0 occurrences across `chapters/`; `ledger.md` L10416/L10506/L10593 record 327 as by-slug ACCEPTED). Trigger 3 requires an error in a merged paragraph, a sign/factor error or a false implication; none arises, so **no `PRIOR-CLAIM-ERROR` flag and no M3 trigger**. I checked both directions for drift: the package does not overclaim into an error, and does not underclaim into burying the item — it headlines it in the Result, Section 7 and claim C9, as disposition item 4 required. (4) No label change proposed. (5) No structural or scope change. This is MILESTONE.md L24-25 "restatements with sharper scope" plus record-level observations.

**Routing recommendation for the orchestrator** (I route on the records and originate no mathematics):
- **Avenue 3 still fails to qualify.** Nothing in r2 changes the three records that decided it: 333's and 334's rankings place it third because the corpus records every available identity as invoking `ass:dictionary`, so an obstruction restatement is the likely headline (deprioritized under the 2026-11-20 derivation-first directive); its target is the same named missing step `dC^prep/deps|_0` that 333 bounded as not computable, hence upstream-gated on the same author-held route-(a) supply; and `frontier.yaml` L31 records this edge as `attempted-open` with "ATTEMPTED THREE TIMES". Keep it at its existing rank with its fallback caveat.
- **Yes, park the chain-4 head edge and dispatch the G-derived Missing-step item (iii) stationarity edge `eq:bdy-EE`.** `frontier.yaml` L25 (`gate_2_problem_G_item_iii`) states item (iii) "ranks **ABOVE** every further item-(iv) edge"; L24 (`gate_1_problem_A`) records A as upstream of the DERIVED status of F, B and G but not itself dispatchable within-core (L50, `not_dispatchable_post334`). With avenue 1 now bounded and discharged on its second disjunct, avenue 2 discharged (L28, L52-57), avenue 3 likely-obstructing and gated, and avenue 4 skipped per the directive, item (iii) remains the dispatchable positive-aimed work on the chain-4 queue.
- **The `S_h`-representative clause now sits as Section 6 item 3 / "Remaining open step" item 3 of this package**, explicitly bounded by the four recorded defects and deferred to the review's routing. It remains the most promising within-core item I surfaced. See F12: the package's blanket "none of items 1-3 is dispatchable within-core" understates it relative to the review it cites, and that understatement should be corrected before it reaches the ledger record.
- **Do not re-dispatch avenues 1 or 2** on this edge.
- **The reading question (S)** remains the highest-value relaxation but is not a queue entry (`frontier.yaml` L26); it is an author-held STRUCTURAL decision with undischarge scan debt.

## Corrected snippet

No manuscript text is proposed, so there is no LaTeX to correct and no `chapters/` or `bib/` change. The five corrections are wording-only, need **no new physics and no new assumption**, and no extra assumption is introduced anywhere:

- **F9.** `proposal-r2.md` L816: replace `(residual `-{W-W',C_0}`, nonzero)` with `(residual `+{W-W',C_0}`, nonzero)`; likewise `verify_335_r2.py` L565.
- **F10.** `proposal-r2.md` L932: replace `**D1-D5 (r1) stand unchanged.**` with `**D1-D5 (r1) stand, with two supersessions:** D2 and D5 hold as stated; D1's "positive content (C2, C7)" is superseded by F1/F3 (C2 is conditional, C7 is not new data) and D4's "requires only a gauge-fixing assumption" by F2 (the corpus supplies the gauge as an input, so component 2 needs no new assumption).`
- **F11.** `proposal-r2.md` L734, C4b class cell: `**Established** as an asymmetry` → `**Established** as an asymmetry (the orbit-invariant half for constant `theta_0`, as C4)`.
- **F12.** `proposal-r2.md` L684: replace `None of items 1-3 is dispatchable within-core at the present HEAD;` with `Items 1-2 are gated on the author-held route-(a) supply and are not dispatchable within-core; item 3 requires no such supply but is bounded by the four recorded defects and was ranked by the review as the most promising within-core relaxation;`
- **F13.** `proposal-r2.md` L538, after `and L5094, an **input**.`, add `The single `ch03-matrix-action.tex` occurrence (L912, "prepared here") is prose, not a state record.`