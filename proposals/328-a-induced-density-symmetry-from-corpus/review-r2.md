All verification is complete. Every pack command re-run green, every pin matches, every equation re-derived independently (including off-default probes), and the F1–F7 closure status is established at the byte level — with one substantive new discovery: the ledger line-number "corrections" are a universal-newline artifact. Writing the review now.

VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: none | PROGRESS: improving | OPEN: 0/3

## Verdict

Both r1 majors are closed at the byte level (the absence headline and the one-directional reduction are the gatekeeper's own snippets applied verbatim, with genuine new teeth D3b/D6/D7 that I verified off-default), and every central equation re-derives independently — but the ledger-line "corrections" applied under F6 point **+4 lines off** from the LF convention the repository has twice recorded as canonical, two of r2's "self-found drift" bullets are **false against the live ledger bytes**, and the "i.e. … the multiplication operators themselves" equivalence in §4(iii) is false for repeated ρ (including D7's own ρ). Since the disposition is record-by-slug, these must be fixed before the record is written.

## Source reading

**Digest + targeted reads.** No full scan claimed or required: protocol 3(a)–(d) all inapplicable (no manuscript edit, no definition/assumption/scope/status change, not a milestone, not an integration; digest current for the files relied on — the digest's `chapters-hash` and its appH/ch17 file-hashes match my live re-hashes; `git status --porcelain chapters/` empty; HEAD `2de51a3`, branch `local/gpu`). I did not re-run `make_digest.py` (read-only); per standing memory I re-hashed every load-bearing pin from live bytes instead. No file was unreadable.

Read in full or at the relied-upon ranges: `proposal-r2.md` (all 1063 lines); `proposal-r1.md` (Result/headline, §1–§6, claim table, check table, Dependencies, Discrepancies); `review-r1.md` (all 216 lines); `verify_328_r2.py` (all 758 lines); `audit_superset_328_r2.py` (all); `rebuild_check_328_r2.py` (all); `appH` L1–24, L2220–2231, L2644–2653, L2898–2925, L3556–3601, L3650–3671, L3700–3747; `ch17` L680–761; `reports/ledger.md` L9984–10065; `frontier.yaml` L138–146 and L5969–6014; 327 `proposal-r4.md` L367–395 and L548–566; 327 `review-r4.md` L24–28.

## Claim under review

**Claim (r2).** The corpus records no data from which the symmetry clause follows without additionally supplying (L-1) or (L-2) — a corpus-absence claim over HEAD `2de51a3`, explicitly *not* a proof of non-derivability, *not* a refutation, *not* a no-go over any theory class; plus a one-directional (sufficiency-only) reduction to (L-1)+(L-2), a re-derivation of the corpus `div(θ₀b) = ½θ₀F` identity, a reality chain for `½θ₀F` (conditional on Euclidean conventions), and the (D-1)/(D-2) first-order contrast (provenance-conditional on 325).

**Original target.** Problem A, route (b), Missing-step sub-problem 1 (the symmetry clause of the 327 conditional sub-lemma).

`Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label.` `Completion: PROGRAMME CONDITIONAL.` — quoted verbatim from the problem-ledger appendix, `chapters/appH-microscopic-proofs.tex` L16–17 (read this round). The standing caveat at L3719–3721 is honoured: even a sub-problem 1 closure would not close Problem A. Critical-path set re-derived from `ch17` L720–752: **A, B, C, D1, E, F, G-derived, N**; A and E unplaced in the sequence (L688–693); H, I, J optional (L705). No label is changed, proposed or requested anywhere in r2 (L25–26, L862–866, L1062–1064); spacetime and the metric remain emergent (L26, L848–849, L1063–1064).

## Checks performed

**Reproduction pack — all eight commands re-run by me, not taken on report:**

| command | my result | proposal's expected |
|---|---|---|
| `verify_328_r2.py` | exit 0, `--- summary: 40 checks, 0 failures ---`, 40 PASS | matches |
| `verify_328_r2.py --selftest` | 7 FIRED (S1–S7), 0 dead | matches |
| `audit_superset_328_r2.py` | 6 assertions, 0 failures (535 r1 code lines in order within r2's 694; extra set exactly A17 A18 A19 D3b D6 D7; counts 34/40) | matches |
| `audit_superset_328_r2.py --selftest` | 5 FIRED (T1–T5), 0 dead | matches |
| `rebuild_check_328_r2.py` | IDENTICAL, 0 failures; both `34b4a8889917cc92` / 36,706 B | matches |
| `patch_verify_328_r2.py --selftest` | 4 FIRED (C1–C4), 0 dead | matches |
| `patch_verify_328_r2.py` (re-run) | exit 1, "already exists; the builder is one-shot" | matches |
| `verify_328_r1.py` | exit 0, 34 checks, 0 failures | matches |

Captured outputs `output_verify_328_r2.txt` and `output_selftest_328_r2.txt` are **byte-identical** to my fresh re-runs (diff clean). `payload_kit.py selftest`, generator, `cert`, `citecheck.py`, `label_index.py` and the build/right-margin scan are not applicable: no payload, no splice, no generator, no `\cite`, no new label, no candidate bytes (r2 L13–15, L577–585, L1056–1060 — all accurate).

**Pins — all 22 re-hashed from live bytes; every entry matches the r2 pin table**, including `verify_328_r1.py` `d80a93f075270ab5`/26,021 (A17), `verify_328_r2.py` `34b4a8889917cc92`/36,706, `patch_add_pin_328_r1.py` `3724222b3fdcabb4`/1,285 (the F6 addition), appH `360180a3619eddab`/1,820,239, ch17 `d21372c7cf796f05`/40,850, and the ledger `0150eb97dd0fa35f`/1,572,736 B (the hash the frontier's own post337 record pins).

**Independent re-derivations (my own code, via stdin; no files created):**

- **4D symbolic divergence identity, general constant antisymmetric θ₀** (six independent symbolic entries, general `A`, general `G`): `div(θ₀b) − ½θ₀F = 0` exactly. Stronger than the pack's 2D symbolic + 4D point. **Confirmed.**
- **B5 point value**: both sides `−0.718124535261` at `pt = (3/10, −2/10, 5/10, 1/10)` — reproduced; off-default point `(1/3, −1/5, 2/7, 4/9)` both sides `−0.626404555921`, equal. **Confirmed off-default.**
- **Sign convention**: forward `det(I+εDζ)` first-order coefficient `= +½θ₀F`; pullback is its negative. **Confirmed.**
- **D7 exact rationals, by hand then by machine**: `T1` unweighted `0`, weighted `−124`, and `−124 = u^T[T1,diag(ρ)]v` (I computed the commutator contraction by hand: super-diagonal `−102`, sub-diagonal `−22`); `T2 = diag(1/ρ)S` unweighted `−47/2` (hand: `−49/3 − 43/6 = −141/6`), weighted `0` because `diag(ρ)T2 = S`; `M_σ` both `0` with `[M_σ,diag(ρ)] = 0`. Off-default: ρ = (2,5,2,1,7,2) → weighted `−131 = comm` ; distinct ρ = (1,2,3,4,5,6) → weighted `−8 = comm`; `T2` weighted `0` / unweighted `−559/140` and `−11/24`. **Confirmed, generalizes.**
- **Trichotomy off-default** (item-117 rule): n=5/k=2 and n=8/k=4 with different phases (2π/5; π/7, −π/3, π/2) and different ρ amplitudes/imaginary parts — D1 real symmetric, D2 complex symmetric non-real, D3 Hermitian not transpose-symmetric, **D3b symmetric not Hermitian not real**, D6 symmetric non-diagonal (off-diag 1.566e-01 / 9.182e-01) with constant ρ diagonal. The pack's own instance reproduces (off-diag `2.829e-01`, sym resid `5.6e-17`). **D3b and D6 carry the teeth they claim.**
- **C2 teeth**: skew residual `= 2|Im θ₀|` exactly (`2+3i → 6.0` as the proposal states; `1+i → 2.0`; real → 0). **Confirmed.**
- **E1/E2 off-default**: different η, θ = 3/7, B = 11/4, y₁-dependent G: `dw/dε|₀ = 0`, series `= 1 + ε²g²/2`; Jacobian coefficient `= θ·F12 = 69y₁²/20`, at (2,3) `69/5 = 69/5`. **Confirmed.**
- **Corpus counts, independently reproduced**: "basis" across appH **52 lines / 61 substring / 49 word**; in L3556–3700 **0/0/0**; six synonyms **all 0** in the lift region, across appH **32/12/112/425/0/0**; "induced density" at **[3595, 3597, 3664]**; "graph basis" **0** across `chapters/*.tex`. appH and ch17 are pure CRLF with **zero bare CRs**, so the pack's `splitlines()` line numbering is canonical for them.

**Corpus passages — all read and verified**: appH L15–17 (Problem A label, verbatim), L2225 (Darboux tuple, θ₀ constant nondegenerate), L2649–2650 (tuple data, `X^μ = x^μ + εθ₀^{μα}A_α`, `F = dA`, symbol `y + εθ₀(A−∂G)`), L2902/L2905 (Ξ real antisymmetric; σ on Π, `O_ε` real orthogonal — quoted verbatim in r2 §1), L3565 (`b = A − ∂G`), L3569–3570 (slice a graph of first-order height `−ε(θ₀b)₂` — the r2 row-11 sharpening is a corpus fact), L3573–3576 (commuting spectral projections of `J^Y`), L3586 (`R_ε`), L3589–3591 (Weyl isometry transports σ), L3593–3597 ((L-1)-nearest CCR sentence; (D-1) record), L3653–3659 ((D-2) record, `div` identity at L3657, quoted verbatim), L3663–3665 (lifted one-particle data lists the transported σ), L3702–3714 (Missing step, sub-problem 1), L3719–3721 (standing caveat, verbatim), L3735 (corpus-absence-vs-theorem distinction; corpus (H1)–(H4) collision); ch17 L688–693, L705, L720–752; frontier edge L5978–6000 (`named_as` L5980 with the "(H1)" misattribution verbatim; "It is NOT an accepted bounded no-go, no class bounds it" L5991 verbatim; `rank_reason` L5997 "a NAMED hypothesis of the conditional sub-lemma" verbatim; `rank_post337: 1`, `state: untried`, `closure_relevance: gate`), frontier L142 ("next proposal ID 328"); 327 `proposal-r4.md` rows 6 (L374, model), 11 (L379, "unaffected by the symmetry of `W`"), 13 (L381, (H1) = `ω_prep` quasi-freeness, unresolved), 15 (L383, (H3)), 17 (L389-range, `dC^prep` unresolved), 21–22 (general split `W^T C_0 + C_0 W`; `{W,C_0}` only for `W = W^T`). **The F7 narrowing is fully supported.**

**The line-numbering investigation (load-bearing for F8).** `reports/ledger.md` (mtime 10:23:47, before review-r1 at 11:11 and r2 at 11:33; unchanged throughout the cycle) carries **4 bare CR bytes** (offsets 239278, 487516, 684912, 732712 — all before LF line 2523). A `splitlines()`/universal-newline reader therefore reports 10068 lines where LF/`grep -n`/`wc -l`/editor numbering reports 10064, shifting every citation after line 2522 by **+4**. This reproduces review-r1's F6 numbers exactly (ordinal sentence splitlines-L9991 = LF-L9987; (H1) sentence splitlines-L10055 = LF-L10051; N1 splitlines-L10029–10035 = LF-L10025–10031) and r2's bullet-2 claim (splitlines-L10048 = LF-L10044, the Part G sentence). The repository has already fixed the convention twice: 327 `review-r4.md` L26 — "The proposal's citation of the ordinal line as **ledger L9987** is correct under the LF convention, which is the one that matters; my first pass appeared to contradict it and was my own artifact" — and `frontier.yaml` L142 post337_bookkeeping — "Ledger line numbers in this entry are the LF convention (the file carries 4 lone CRs…)" — citing L9987, L9988–10064, L10051–10052, L10055–10061, all LF-based and all correct. **Review-r1's F6 citation "corrections" were themselves this artifact; r1's original citations were correct.** I retract them (see F8).

**Prior findings F1–F7, re-verified against the r2 bytes:**

| finding | status | evidence |
|---|---|---|
| **F1** (major, headline strength/classification) | **CLOSED** | r2 L32–45 = the gatekeeper's absence snippet verbatim (modulo reflow); row 13 (L559) verbatim with class **established attached to the absence statement**; the circular "would require assuming itself" inference deleted as a live claim and explicitly retracted (L477–483, L751–764, L980–985); grep confirms "iff"/"not derivable"/"assuming itself"/"bounded negative" survive only in retraction or must-NOT-assert contexts; exact hypothesis-class paragraph (L98–106) scopes HEAD/class/order/signature; frontier quote L5991 verified verbatim. |
| **F2** (major, (L-1) gloss + unproved iff) | **CLOSED** | r2 L441–457 = the one-directional snippet verbatim; "The converse is **not** claimed" in Result item 1, §4, rows 8/14 and the must-NOT list; the "diagonal … hence symmetric" gloss deleted and retracted (L402–403); **D3b** separates basis-reality from pairing type (verified at three basis sizes and four phase sets); **D6** shows symmetric-not-diagonal with generic ρ and diagonal with constant ρ (S7 gives it teeth, FIRED); rows 8/9/14 one-directional. |
| **F3** (minor, inner-product absence over-stated) | **CLOSED** | row 3 (L549) verbatim with the L2905/Π parenthetical; §1 precision note (L294–313) cites L2905, L3589–3591, L3663–3665 — all three passages read and quoted accurately; the note's logic (symplectic ≠ Hilbert inner product, carries no density, supplies neither (L-1) nor (L-2)) is sound; flagged as an r2 narrowing beyond the review's wording (D8). |
| **F4** (minor, optional, D5 teeth) | **CLOSED (applied)** | D5 relabelled a consistency check (D7 decision); new **D7** exact-rational discriminating instance — all values reproduced by hand and off-default (above); S6 perturbation FIRED. Residual: the "i.e. … multiplication operators themselves" equivalence is imprecise → new finding F9. |
| **F5** (minor, "52 times" counting) | **CLOSED** | "52 **lines**" everywhere; A19 pins all three methods (52/61/49; 0/0/0) — independently reproduced; A18 pins the six synonyms (all 0 in the lift region; 32/12/112/425/0/0 across appH, honestly including the two zeros); row 2 updated; §4 L465–475 updated. |
| **F6** (minor, drifted citations + missing pin row) | **PARTIAL** | Pin row added correctly (`patch_add_pin_328_r1.py`, hash/size verified). The citation "corrections" are **wrong**: they inherit review-r1's +4 splitlines artifact (retracted above) and r2 adds two false "self-found drift" bullets → new finding F8. Bullet 1 (B(5) → six checks; 33 vs 34) is **true and numbering-independent** — verified: r1's table says "B (5)", the r1 pack emits B1, B2, B3, B4, B5a, B5, and 16+5+3+6+3 = 33 ≠ 34. |
| **F7** (minor, gating narrowing) | **CLOSED** | The gatekeeper's sentence appears verbatim at the end of Discrepancy 1 (L199–203); new claim row 20; content verified against 327 rows 6/11/13/15/17/21/22 and the frontier `rank_reason` L5997; advisory bookkeeping only, no status change; the "NOT proposed" list (L961–963) correctly forbids re-minting the edge on gating strength. |

## Findings

**No blocking finding. No major finding.** Three minor findings; F8 and F9 are required, F10 optional.

**F8 — minor (required). The ledger line citations are +4 off the LF convention, and two "self-found drift" bullets are false against the live bytes.**
*Location:* `proposal-r2.md` L21–23 (header), L126–131 (Further drifts bullets 2–3), L175 (Dependencies), L186/L190/L195 (Discrepancy 1), L218–221 (Discrepancy 4), rows 15/19/20 (L561/L565/L566), L1042–1044 (re-check item 7).
*Finding:* Every `reports/ledger.md` citation in r2 uses `splitlines()` numbering, which is **+4** relative to the LF/`grep -n`/editor convention after the ledger's 4 legacy bare CRs. Affected: "L9991" for the ordinal sentence (LF **L9987**); "L9992–10068" for the 327 block (LF **L9988–10064**, heading at L9988); "L10029–10035" for N1 (LF **L10025–10031**); row 19's "L10051–10052" for the uncomputed `dC^prep` (LF **L10047–10048**; LF L10051–10052 is the (H1)/(H2)/(H3) sentence); "L10055" for "(H1) is unproved" (LF **L10051**). Two bullets are false under the canonical convention: (a) "L10048 is a sentence about 327's Part G" — LF L10048 **is** the cited statement ("unchanged: dC^prep/delta eps|_0 is not computed; omega_prep is not constructed"); Part G is LF L10043–10045; (b) "L9988–9991 is the tail of the 326 record" — LF L9988 **is** the 327 heading; the 326 tail is LF L9984–9987. r1's original citations (L9987; L10050–10051; L10025–10031; L9988–10064; L10048) were all **correct**; review-r1's F6 "corrections" were the artifact, and I retract them. The frontier's own post337 record (written before both reviews) uses the LF convention throughout and even cites "ledger L9987" in the same breath as r2's Discrepancy 4.
*Reason:* cosmetic in substance — every cited statement exists and is accurately described, and no equation, classification or disposition is affected — but the disposition records this package **by slug into `reports/ledger.md`**, so the citations would enter the permanent record pointing at the wrong lines, with two bullets asserting falsehoods about live bytes. That is precisely the defect class F6 was raised to fix, and the repo has already documented and retracted this exact artifact once (327 review-r4 L26).
*Required action (smallest correction, no new physics, no new assumption):* restore the LF-convention citations — ordinal sentence **L9987**; 327 block **L9988–10064**; N1 **L10025–10031**; `dC^prep` statement **L10047–10048**; (H1) sentence **L10051** — in the header, Dependencies, Discrepancies 1/4, rows 15/19/20 and re-check item 7; delete or rewrite Further-drifts bullets 2–3 (keep bullet 1, the B(5) correction, which is true); add one sentence recording the cause and the rule: "reports/ledger.md carries 4 legacy bare CRs; `splitlines()`-style readers report line numbers +4 after line 2522; all ledger citations use the LF convention (grep -n / editor numbering), per 327 review-r4 L26 and frontier.yaml L142."

**F9 — minor (required). The "i.e. (within diagonal multipliers) the multiplication operators themselves" equivalence is false for repeated ρ.**
*Location:* `proposal-r2.md` L434–436 (§4(iii)).
*Finding:* "the only operators symmetric for both are those commuting with `diag(ρ)`" is correct (for symmetric `T`, weighted-symmetry means `T diag(ρ) = diag(ρ) T`). The "i.e." clause equates that class with multiplication operators, which fails when ρ has repeated values — including **D7's own** ρ = diag(1,2,1,3,1,2). My probe: the symmetric non-diagonal block operator on the equal-ρ index set {0,2,4} commutes with `diag(ρ7)` (verified: symmetric, non-diagonal, `[Tc, diag(ρ7)] = 0`) and is therefore symmetric for both products. With **distinct** ρ values the equivalence does hold, since `[T,diag(ρ)]_{ij} = T_{ij}(ρ_j − ρ_i)` forces `T_{ij} = 0` off-diagonal.
*Reason:* the same error class as the r1 gloss F2 required deleted (an "i.e." that is not an equivalence); here it is expository and non-load-bearing — the T1/T2 discrimination and the conclusion ("M_ρ is symmetric is a fact about M_ρ being a multiplication operator, not a triviality") stand on their own — hence minor, not major.
*Required action (smallest correction, no new physics):* replace "i.e. (within diagonal multipliers) the multiplication operators themselves" with an accurate characterization, e.g. "(every multiplication operator is in this class; when the values of ρ are distinct these are the only ones, since `[T,diag(ρ)]_{ij} = T_{ij}(ρ_j − ρ_i)`; with repeated values the class also contains symmetric blocks on equal-ρ index sets — D7's own ρ has them)".

**F10 — minor (optional; fold into the F8 pass). Attribution of the quoted phrase "the symmetric induced density of the graph restriction".**
*Location:* `proposal-r2.md` L317–319 (§1, "The sub-lemma's `W` is (D-2)").
*Finding:* the phrase is real but sits in the 327 **sub-lemma statement** (`proposal-r4.md` L556: "a cut-side factor `[C_0,Ξ]+{W,C_0}` … where `W` is the symmetric induced density of the graph restriction"), not in the N1 correction text (ledger L10025–10031; it does not occur in 327 review-r4 either — grep-verified). r2 attributes it to "its N1 correction".
*Reason:* the substantive point (327 calls W the symmetric induced density of the graph restriction while anchoring it at both L3596–3597 and L3657–3659, i.e. 327 also sits on the (D-1)/(D-2) boundary) is fully verified; only the attribution is imprecise.
*Required action (optional):* cite "`proposal-r4.md` L556, sub-lemma statement as corrected by N1" instead of "its N1 correction calls".

## Scope of what is established

**Proved, and re-derived by me independently (off-default where noted):**
- `div(θ₀b) = ½θ₀F`, `F = dA`, from θ₀ constant + antisymmetric, `b = A − ∂G`, `F_{αβ} = ∂_αA_β − ∂_βA_α` — 4D symbolic with **general** antisymmetric θ₀; orbit invariance `div(θ₀∂λ) = 0`; forward/pullback sign convention; the `½` and the G-cancellation both require antisymmetry (B2 teeth), constancy is required separately (S2).
- The trichotomy mechanism, **one direction only**: `W_ij = Σ_p ρ_p e_{pi} e_{pj}` is symmetric by commutativity of pointwise multiplication (D1, D2, D3b; verified at n = 5/6/8, four phase sets); reality of `W` needs real ρ (D2); with a sesquilinear pairing and real ρ, `W` is Hermitian and transpose symmetry fails, and that failure is caused by the **pairing**, not complexness alone (D3 vs D3b); symmetry is not inherited from diagonality (D6, with constant-ρ control); the two real products have different symmetry classes (D7, exact rationals, hand-verified −124 and −47/2, off-default).
- `θ₀` real from `[Y,Y] = iθ₀·1` with `Y` self-adjoint (C1; teeth residual `= 2|Im θ₀|`).
- The corpus-absence facts: no formula for (D-1); "graph basis" 0 across `chapters/`; "basis" 0/0/0 in L3556–3700 (52/61/49 across appH); six synonyms 0 in the region; the symplectic form σ on Π (L2905) is recorded and transports (L3589–3591, L3663–3665) but is not a Hilbert inner product and carries no density; no statement anywhere identifies (D-1) with (D-2); no graph-volume formula in `chapters/` (325's, provenance-conditional).
- The (H1) misattribution flag and the F7 gating narrowing (327 rows 6/11/13/21/22; frontier L5980/L5997).
- The r1→r2 diff claims: every gatekeeper snippet applied verbatim; r1 preserved byte-identical; r2 ⊃ r1 by check name, status and code-line subsequence; captured outputs authentic.

**Conditional (correctly classified, not promoted):**
- Reality of `½θ₀F`: conditional on the Euclidean reality conventions (row 7; the "symbol of a self-adjoint is real" step is not a recorded sentence).
- (D-1) `= 1 + O(ε²)`: **input**, 325 provenance (row 11); the r2 sharpening is accurate — the corpus *does* record the slice as a graph of first-order height `−ε(θ₀b)₂` at L3569–3570, so the O(ε) height is a corpus fact and only the density formula is 325's.
- The (D-1)/(D-2) first-order contrast: conditional on the 325 formula; the package is explicit that it does not prove the two are distinct as operators.
- Row 14 (clause follows from corpus + (L-1) + (L-2)): sufficiency only; the converse is not claimed and could fail.

**Open / not established:**
- (L-1) and (L-2): both **unresolved**; nothing supplies either.
- The clause itself: neither derived nor refuted. The absence claim is not a theorem of non-derivability and rules out no class (frontier L5991: "It is NOT an accepted bounded no-go, no class bounds it").
- `dC^prep/dε|₀`, `ω_prep`, `ω_lift = ω_prep`: unchanged and open (327 row 17; ledger L10047–10048 LF).

**DERIVED or PROGRAMME-CONDITIONAL: PROGRAMME-CONDITIONAL.** I concur with the proposal's classification. Nothing here is DERIVED toward the missing step. Problem A stays `Status: OPEN`, `Priority: CRITICAL PATH for the matrix-derived label`, `Completion: PROGRAMME CONDITIONAL`. Spacetime and the metric remain emergent. The standing caveat (appH L3719–3721) is honoured: even a sub-problem 1 closure would not close Problem A.

**Does this redirect the target?** No further than r1: diagnostic localisation, not derivation. Under the 2026-11-20 derivation-first directive this package carries no derivation-grade data for the missing step; its value is the named (L-1)/(L-2) decomposition, the exposed (D-1)/(D-2) conflation, and the corrected headline strength.

**Relaxations that could still favour the infrared / full-GR derivation, ranked (I score; I do not originate).** I concur with r2's adoption of review-r1's re-ranking:
1. **Derive a formula for (D-1) and/or its relation to (D-2)** — ranked first: the conflation is the load-bearing defect this package exposed; resolving it either supplies the missing data or shows the clause is vacuous-at-order. Positive-aimed. Correctly scoped.
2. **Derive the density factor in the restricted lifted covariance** — the same object from the covariance side; must resolve avenue 1 as a precondition (r2 states this). Correctly scoped.
3. **Construct a real graph basis, or the weaker real structure (antiunitary conjugation), from the commuting spectral data** — supplies (L-2) directly. Corpus support verified this round: appH L2902 (Ξ real antisymmetric), L2905 (O_ε real orthogonal, preserves σ), L3573–3576 (cut, slice coordinate and slice tuple are functions of the one commuting tuple J^Y; spectral projections commute), L3589–3591 (Weyl isometry transports σ), L2921–2922 (P lifts to an isometry of the cover). The real-structure weakening is named in r2's Remaining-open-step section and is a research question, not a gatekeeping one. Positive-aimed.
4. **Record the Darboux-class reality conventions** — promotes row 7 from conditional to established; documentation step, lowest impact, cheap.
The "on the record, NOT proposed" list (widening the absence to other classes without a counter-model; positing a basis and calling it derived; re-minting or re-ranking the edge on "NAMED hypothesis"/"gating" strength) is correctly scoped and correctly deprioritized — and the third item is now *load-bearing* given F7's narrowing.

**Milestone: none.** Fresh independent assessment: trigger 1 does not fire (no step derived; the `div` identity is already in the corpus at L3657); trigger 2 does not fire (the result is explicitly an absence claim, not a no-go over any class; avenues 1–4 are live); trigger 3 does not fire (no merged or accepted claim is wrong — the corpus identity is confirmed, 327's rows are as cited, and the F6 artifact lives in review/proposal records, not merged text; **no `PRIOR-CLAIM-ERROR`**, though I retract review-r1's F6 citation corrections as my own predecessor's artifact); trigger 4 does not fire (no label change proposed or made); trigger 5 does not fire (no structural change; no critical-path dependency made optional; spacetime and the metric emergent). This is the listed non-milestone class: a bounded negative plus a diagnostic localisation, now with corrected wording.

**No `BREAKTHROUGH`. No `LABEL-CHANGE-PROPOSED`. No `AUTHOR-DECISION`** (the frontier-edge correction is advisory bookkeeping within the planner's remit, as review-r1 recorded; r2 correctly does not make it). **No `RESEARCHER-DECISION`** — F8/F9/F10 are corrections with uniquely smallest fixes, not direction choices; the item returns to the researcher via the AWRR verdict. **No `SME-CONSULT`** — the verdict rests entirely on internal corpus mathematics and repository records; nothing turns on a literature or field-context question.

## Recommended disposition

**(b) Record by slug in `reports/ledger.md`, after the F8/F9 corrections are applied (F10 folded into the same pass). No ordinal is consumed; 234 stays free.** I concur with disposition (b), mirroring r1's condition: the F1/F2 corrections are applied, but the F8 ledger-citation corrections are **not** yet correctly applied, and the record is the deliverable — recording it with +4 citations and the two false bullets would put into the permanent ledger the exact defect class F6 targets. The record should also carry, for honesty and to prevent recurrence: (i) the retraction of review-r1's F6 citation corrections as a `splitlines()`/bare-CR artifact, with the LF-convention rule (citing 327 review-r4 L26 and frontier.yaml L142); (ii) the F7 narrowing (post-N1 the symmetry clause is not gating for the sub-lemma's split; the edge's `rank_reason` and `named_as` are wrong on both counts — advisory, for the planner); (iii) the (D-1)/(D-2) distinction as a **lead**, not a result. No part of this package merits a manuscript passage now. If a later round integrates, the full out-of-repo compile certificate is a precondition and the integrator must re-verify every anchor against the **working tree**, not `HEAD`. The formal next integration ordinal (4) is consumed only if an integration actually happens; none does under this disposition.

## Corrected snippet

No new physics and no new assumption is required for any finding below.

**F8 — header (r2 L21–23) and Discrepancy 4 (L218–221), citation restored:**

```
Ledger L9987 independently records "Next free ledger ordinal 234; next
proposal ID 327", so ordinal 234 being free is a corpus fact, not a
request.
...
4. **Stale ledger ordinal line.** `reports/ledger.md` **L9987** records
"Next free ledger ordinal 234; next proposal ID 327", which package 327
consumed by slug; the frontier bookkeeping records "next proposal ID 328"
(`frontier.yaml` L142). Noted, not resolved here; the ledger is not edited
by me. All ledger citations in this package use the LF convention
(`grep -n` / editor numbering): `reports/ledger.md` carries 4 legacy bare
CRs, so `splitlines()`-style readers report line numbers +4 after line
2522 (see 327 `review-r4.md` L26 and `frontier.yaml` L142). Review-r1's
F6 "corrections" to L9991/L10055/L10029-10035 were this artifact and are
retracted; the round-1 citations (L9987; L10050-10051; L10025-10031;
L9988-10064; L10048) were correct.
```

**F8 — Dependencies (L175), row 15 (L561), row 19 (L565), row 20 (L566), Discrepancy 1 (L190/L195), re-check item 7 (L1042–1044), citations restored:** 327 record **L9988–10064**; N1 **L10025–10031**; (H1) sentence **L10051**; uncomputed-`dC^prep` statement **L10047–10048**.

**F8 — "Further drifts" bullets 2–3 (L126–131), replaced:**

```
- r1 claim row 19 cited "ledger L10048" for the uncomputed missing step;
  that citation is CORRECT under the LF convention (L10047-10048: "Open,
  unchanged: dC^prep/delta eps|_0 is not computed"). Review-r1's F6
  "correction" to L10051-10052 was a splitlines() artifact (the ledger
  carries 4 bare CRs) and is retracted; LF L10051-10052 is the
  (H1)/(H2)/(H3) sentence.
- r1 "Dependencies" cited the 327 record as "ledger L9988-10064"; that
  citation is CORRECT (heading at L9988, last line L10064 under the LF
  convention). Review-r1's F6 "correction" to L9992-10068 was the same
  artifact and is retracted.
```

**F9 — §4(iii) (L434–436), equivalence replaced:**

```
So the two real inner products have **different symmetry classes** --
neither contains the other -- and the only operators symmetric for both
are those commuting with `diag(rho)` (every multiplication operator is in
this class; when the values of `rho` are distinct these are the only
ones, since `[T,diag(rho)]_{ij} = T_{ij}(rho_j - rho_i)`; with repeated
values the class also contains symmetric blocks on equal-`rho` index
sets -- D7's own `rho` has them). "M_ρ is symmetric" is therefore a fact
about `M_ρ` being a **multiplication** operator, not a triviality true of
every operator, and not a consequence of the weighting.
```

**F10 — §1 (L317–319), attribution corrected (optional):**

```
and the sub-lemma statement it corrects calls `W` "the symmetric induced
density of the graph restriction" (`proposal-r4.md` L556) while row 10
anchors it at *both* L3596-3597 and L3657-3659.
```