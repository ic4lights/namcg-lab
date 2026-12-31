All checks complete. Here is my review.

VERDICT: ACCEPT | MILESTONE: none | FLAGS: none | PROGRESS: improving | OPEN: 0/0

## Verdict

Round 4 closes all five round-3 findings (N8, N9, N11, N12 required; N10 optional) with the gatekeeper's own snippets S-A–S-D applied verbatim, adds no new result, changes no manuscript byte, and its corrected algebra re-derives independently in my own convention across n = 2–5; nothing blocks disposition (b).

## Source reading

**Digest + targeted reads.** I did not rely on the digest line. Every pin below was re-hashed from live bytes. `git status --porcelain` shows only untracked `proposals/327-*` files; `git diff --stat HEAD -- chapters/ bib/ figs/ code/ scripts/ MILESTONE.md reports/` is **empty**. No file was unreadable.

**No full scan is claimed.** Protocol 3(c) is not triggered: r4 ships no manuscript edit and changes no definition, assumption, scope statement or status passage. I confirmed this independently rather than on the proposal's word — the only fence candidates are the ledger record and the ```latex DRAFT, and the DRAFT is byte-identical to the r3 DRAFT that I already guarded at r3 (see below), with 0 `\label`, 0 `\cite`, 0 `\ref`, 0 `\eqref`.

| file | sha256 (16) | bytes | vs. pin |
|---|---|---|---|
| `C:\Users\redgi\Projects\namcg-lab@gpu\chapters\appH-microscopic-proofs.tex` | `360180a3619eddab` | 1,820,239 | ✓ r2/r3 pin; 10,982 lines (CRLF, so LF- and text-mode numbering agree) |
| `C:\Users\redgi\Projects\namcg-lab@gpu\chapters\ch17-agenda.tex` | `d21372c7cf796f05` | 40,850 | ✓ r2/r3 pin |
| `C:\Users\redgi\Projects\namcg-lab@gpu\reports\ledger.md` | `3cf686b171a79086` | 1,567,002 | ✓ |
| `...\proposal-r4.md` | `4245206817082310` | 64,992 | ✓ dispatch |
| `...\review-r3.md` | `e4a00f7c5f6747b8` | 32,333 | ✓ dispatch |
| `...\proposal-r3.md` | `0b307730338ce5d8` | 68,697 | ✓ dispatch |
| `...\verify_327_r3.py` | `c5f9be0778030249` | 33,252 | ✓ r3-review pin; **kept byte-identical** |
| `...\ledger_record_327_r4.txt` | `34968bf2e9027263` | 5,734 | ✓ r3-review pin |

**One convention note for the digest.** `reports/ledger.md` carries 4 lone CRs and no CRLF, so Python text mode (universal newlines) reports 9,992 lines where a byte/LF split reports 9,988. The proposal's citation of the ordinal line as **ledger L9987** is correct under the LF convention, which is the one that matters; my first pass appeared to contradict it and was my own artifact. `appH` and `ch17` are pure CRLF, so their line numbers are unambiguous.

Read in full: `proposal-r4.md`, `review-r3.md`, `MILESTONE.md`. Read at relied-upon ranges: `appH` L15–17, L2577–2582, L3596–3597, L3657–3659, L3702, L3712–3721, L3735, L9537; `ch17` L718–756; `ledger` L9956, L9962, L9987, L9991.

## Claim under review

**Target (unchanged).** Problem A, route (b), Missing-step **sub-problem 1, STATE clause** — whether the lifted quasi-free state `ω_lift` is identified with the state `ω_prep` prepared by the background dynamics. Anchor `appH` L3702 `\paragraph{Missing step.}` (verified exact), sub-problem 1 at L3712–3721.

**Status, quoted verbatim from live bytes (`appH` L16–17):**
`Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label.`
`Completion: PROGRAMME CONDITIONAL. The target is the Problem~A item`

`ch17` L721–723: `Problem~A: Assumption~\ref{ass:dictionary} is derived, or the chains of the other items are re-derived without invoking it. Renaming the same map does not meet this item.`

Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL.

**Critical-path set re-derived from `ch17` L720–752**, not taken on trust: the enumerated items are exactly **A, B, C, D1, E, F, G-derived, N** (L721, L724, L728, L732, L738, L740, L743, L747). L746 adds `G-model and G-external do not meet this item`, and L754–756 keeps D2 as a scope-limited Presentation-B model. The proposal's statement of the set is accurate.

**Claim as revised in r4.** No new result. Five record-level corrections: the trace identity is restated in dimension-general form with positive-definiteness as the hypothesis (N8); the ledger heading is joined to one 133-character line with a trailing LF (N9); `ck_D7`'s docstring states its symmetry limit and `ck_G6`'s comment is re-pointed (N11); `ck_G7`'s docstring says what it actually checks (N12); Special-instructions item 5 is re-worded (N10, optional, taken). Disposition **(b)**: record by slug, no manuscript edit, no ordinal consumed.

## Checks performed

**Reproduction pack — I ran all twelve commands myself.** Every one exits 0 and every expected invariant string in the proposal's table matches what I observed, including `PASS A1 | 360180a3619eddab`, `PASS D1 | ... (W symmetric)`, `PASS D7 | |fd-target| = 1.36e-08 ; density-omitted residual = 1.80e+00`, `PASS G1 | ... W^T C_0 + C_0 W (generic W)`, `PASS G6 | 7.36e-09 ; r2-form residual = 5.51e+00`, `PASS H1 | sentence at line [2578]`, `PASS H3 | (H<n>) count=11 at line(s) [3735]`, `PASS E8 | det = 192 = ...`, `PASS E9 | tr(C_0) = 1 != 0 but kernel dim 2`, `PASS E11 | ... 99/20 vs 9`. Self-tests: 24 perturbations / 0 dead, 4 / 0 dead, 12 mutations / 0 dead, 21 controls / 0 dead, 5 controls / 0 dead. `payload_kit.py selftest` → `SELFTEST PASS (23 positive controls fired)`. `splice_r4_placeholders.py` re-run is idempotent and verifies without rewriting.

**Two output identities confirmed by me, not quoted:** live `verify_327_r4.py` stdout is byte-identical to `output_verify_327_r4.txt` **and** to `output_verify_327_r3.txt`; likewise the self-test outputs. That is the expected consequence of no printed detail changing.

**`build_pack_r4.py` — I ran it with before/after hashing** precisely because it writes. `verify_327_r4.py` is `2bf0260bfcd0ea80…` (36,213 B) before and after; `verify_327_r3.py` is unchanged at `c5f9be0778030249…`; the five anchor edits are the header block plus exactly S-A (`ck_G2`), S-C (`ck_D7`), S-C (`ck_G6` comment) and S-D (`ck_G7`). The pack is reproducible from the pinned r3 source.

**My own AST diff, independent implementation** (not the researcher's `verify_327_r4_astdiff.py`, whose controls I also ran): with every docstring blanked and positions zeroed, the normalized AST dumps of `verify_327_r3.py` and `verify_327_r4.py` are **IDENTICAL**; `ast.Assert`+`ast.Compare` node counts are equal at 73/73; no function added or removed; exactly four functions differ textually — `ck_D7`, `ck_G2`, `ck_G6`, `ck_G7` — and every differing line is inside a docstring or an inline comment. **N11 and N12 are therefore documentation-only, as claimed.**

**Independent re-derivation (mandatory; the pack does not substitute).** I wrote my own sympy script (`C:\Users\redgi\AppData\Local\Temp\gk327\gk_n8b.py`, outside the repo) in my own convention: **45 checks, 0 failures**. It goes *wider* than the pack, which stops at n = 3:

- `{W,C_0} - {W,C_0}^T = -{W^T-W, C_0}` holds for generic symbolic `W` and symmetric `C_0` at **n = 2, 3, 4, 5**.
- The trace form holds at n = 2 and **fails at n = 3, 4, 5**. The 2×2 collapse is `{S,C_0} = +tr(C_0) S` — sign **plus** — and the flipped sign fails.
- Eigenbasis identity `{S,C_0}_ij = (λ_i+λ_j)S_ij`; and the determinant of `S ↦ {S,C_0}` on the antisymmetric subspace is `∏_{i<j}(λ_i+λ_j)`, verified symbolically at **n = 2, 3, 4, 5**. This confirms claim row 24 and the `det = 192 = (3+1)(3+5)(1+5)` figure.
- Positive-definite route with a *properly* orthogonal diagonaliser (my first attempt used a non-orthogonal `U` and failed; corrected): charpoly `(λ−1)(λ−3)(λ−5)`, roots exactly `[1,3,5]`, Sylvester minors all positive, `{S,C_0} = 0` has the **unique** solution `S = 0`, and the eigenbasis identity holds through a real orthogonal diagonaliser.
- "Nonzero trace" insufficiency: `C_0 = diag(1,1,−1)` has `tr = 1 ≠ 0`, `S = E_13 − E_31 ≠ 0` gives `{S,C_0} = 0`, and `det` evaluated at that spectrum is `0`. In n = 2 the trace hypothesis does suffice (only solution `S = 0`).
- **The load-bearing split, re-derived from the truncated exponential** `exp(εΞ) = I + εΞ + ε²Ξ²/2 + O(ε³)` rather than from a series call, for n = 2, 3, 4 with a generic **non-symmetric** `W`: `d/dε|₀[P^T C P] = C_p + [C_0,Ξ] + W^T C_0 + C_0 W`, with value `C_0` at `ε = 0`; the symmetric specialisation reduces to `{W,C_0}`; the deficit is `(W^T−W)C_0`; `W^T C_0 + C_0 W` is symmetric for **every** `W`; and `W = 0` recovers `C_p + [C_0,Ξ]`.
- The exact-rational counterexample reproduces: `{S,C_0}_{(1,2)} = 99/20` against `tr(C_0) S_{(1,2)} = 9`, with `C_0` confirmed positive definite by Sylvester.

**N8 as applied — my own scan, different method from the researcher's guard.** I segmented `proposal-r4.md` into 147 non-blank blocks and flagged every block mentioning a trace form or "nonzero trace": 19 blocks. Every one is scope-marked, is a *negative* statement about the record, or is a quoted tool-output string. **No unqualified trace claim survives.** All five locations D3 names are corrected: r3 L49 → r4 L30; r3 L269 → r4 L233–235 and the S-A passage at L261–271; r3 L476 (row 8) → r4 L376; r3 L490 (row 22) → r4 L390, which now carries **"established within the model"** as rows 7, 8 and 21 do; r3 L708 (Part G table row) → r4 L610, where the identity was removed from the summary row rather than qualified.

**N9 as applied — verified byte by byte.** The record on disk equals the fence in `proposal-r4.md` exactly (5,734 B, `34968bf2e9027263…`); one `## ` line of **133** characters; trailing LF with no blank tail; pure ASCII; 0 CR; no BOM; no ordinal; the D8 caveat at offset 5004 sits before the final `Status:` at 5521; 0 occurrences of `trace`, `tr(C`, `nonzero`. The r3 heading really was split **74 + 58** characters, exactly as N9 described. The **body is byte-identical to the r3 body** (5,600 B each after normalising the trailing LF). The N9 justification checks out against live bytes: `reports/ledger.md` has **476** `##` headings, min 9 / **max 346** / median 78, and the 323/324 precedents are single-line at 101 and 110 characters.

**N10 as applied — I checked the claim rather than accepting it.** The 24 `FIRED` lines cover exactly `B2, C2, D3, D6, E1b, G2, G5, G6, G7` of the fourteen named teeth; `B0, B3, B4, C4b, D7` are indeed not perturbed. Item 5's re-worded statement is accurate.

**DRAFT.** Byte-identical to the r3 DRAFT (1,962 B, 35 lines, 0 label/cite/ref/eqref), and it carries the N1 symmetry clause ("`W` is the **symmetric** induced density"), the `(H1)--(H3)` conditioning, and the closing "does not close sub-problem~1 or anything in Problem~A. Problem~A remains OPEN; its completion remains PROGRAMME CONDITIONAL." `guard_draft_327_r3.py` on `proposal-r4.md` reproduces the r3 numbers exactly (`fence payload bytes (CRLF) = 1999`, `guards = [] CLEAN`, closer-token 1, 21 controls / 0 dead).

**N1–N7 re-verified, none reopened.** N1: symmetry clause present in rows 7, 8, 21, 22 and the DRAFT. N2: `appH` L2578 verbatim `The kernel of the two preceding paragraphs is \(Q_{X,g}\) with \(\mathsf G=\mathsf G_X\) and \(\xi=1\).`, and L2582 is the `\mathsf D_x=L\,\Pi` display. N3: L3596–3597 (induced density / one-particle space) and L3657–3659 (`\[\operatorname{div}(\theta_0 b)=\tfrac12\,\theta_0 F,\qquad F=dA,\]` … "determined by the background curvature alone") verbatim. N4: the single standalone `exi` in r4 is at L496, inside the record's own quotation of the fix. N5: `(H<n>)` = 11 occurrences, all at L3735; offset 33; 30 `.tex` files under `chapters/`; `(ST1)-(ST3)` = 0; `(S1)`/`(S2)` = 13/9 — all re-derived by me, not read off the pack. N6: mapping statement intact. N7: recorded in the record body, which is byte-identical.

**No `PRIOR-CLAIM-ERROR` — checked independently.** Tree-wide over `chapters/**/*.tex`: `tr(C_0)`, `tr(C0)`, `\operatorname{tr}(C`, `W^T-W`, `W^{T}-W` all **0 occurrences**. The single "nonzero trace" in the manuscript is `appH` L9537, about a **graviton polarisation** in the level-one amplitude sector ("one further polarisation with nonzero trace"), unrelated to any anticommutator hypothesis. The trace identity never reached the manuscript, so trigger 3 does not fire and the proposal's "no stale passage elsewhere" holds.

**Corpus coherence.** `ledger` L9987 (LF convention) reads `Next free ledger ordinal 234; next proposal ID 327.` ✓; **0** `## 327` headings and 0 occurrences of the slug ✓, so ordinal 234 stays free. The record's verdict history matches `review-r1.md` L3 (`OPEN: 0/2`, `RESEARCHER-DECISION`, `first`) and `review-r2.md` L3 (`OPEN: 0/0`, `none`, `improving`) ✓. The standing caveat at `appH` L3719–3721 is honoured verbatim: *"Neither sub-problem is part of the statement of Assumption~\ref{ass:dictionary}, and the two do not meet the item by themselves"* — so even a sub-problem 1 closure would not close Problem A, and r4 does not claim otherwise.

**Right-margin discipline: not engaged.** No candidate bytes exist; nothing was compiled; `chapters/` is untouched. `citecheck.py` and `label_index.py` have nothing to run on.

## Findings

**N8, N9, N10, N11, N12 — all CLOSED.** N1–N7 — all **remain CLOSED**; no earlier finding was reopened. No blocking and no major finding.

---

**O-r4-1 — minor, OPTIONAL (not a required revision; does not gate acceptance).** *Location:* `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\327-a-lifted-versus-prepared-state-identification\ledger_record_327_r4.txt`, offset 338, and the identical fence at `proposal-r4.md` L450. *Finding:* the record opens its narrative with `Rounds 3.` and then describes r1, r2 and r3 only. It contains 0 occurrences of `r4`, `round 4`, `N8`, `N9`, `N11`, `N12`. The 323 precedent at `reports/ledger.md` L9956 uses `Rounds 2.` for a package that ran two rounds, so the house convention ties the count to the rounds narrated. Appended after an r4 acceptance, the durable ledger will describe a four-round package as three rounds. *Reason:* this is a completeness gap, not a false claim — every assertion the record makes remains true, and the direction is understatement rather than overclaiming, so it does not violate the "smallest accurate record" rule in the direction that matters. It is also the reason the body was legitimately left byte-identical: none of N8–N12 touches any claim in the record. *Required action:* **none.** Recorded so the orchestrator and author can see the trade-off before appending. If they want the count to follow the 323 convention, the minimal edit is `Rounds 3.` → `Rounds 4.` plus one sentence noting that r4 applied the four record-only corrections and the optional N10 with no new result; that changes the pinned bytes (5,734 B and sha `34968bf2…` both move) and requires re-running `extract_record_327_r4.py` and its 12 mutations. I do not think that round is worth it, and I am not requiring it.

**O-r4-2 — trivial, no action.** *Location:* `proposal-r4.md` claim row 24 (L392). *Finding:* "injective whenever no two eigenvalues sum to zero" is sharp only under the `i ≠ j` reading; read with `i = j` allowed it would wrongly exclude a singular `C_0` with a zero eigenvalue. §1 (L254–256) states the sharp form correctly — "the iff holds whenever `λ_i + λ_j ≠ 0` for all `i ≠ j`" — and in the model `C_0` is a covariance, where positive-definiteness makes the ambiguity unreachable. *Required action:* none.

**O-r4-3 — trivial, no action.** *Location:* `proposal-r4.md` decision D3 (L781–791). *Finding:* D3 describes the extra edits as "the *same* substitution" in three further locations, but for the Part G summary row r4 removed the identity outright (r4 L610) instead of qualifying it. The outcome is strictly better for a summary table and leaves no unqualified claim, so this is only a small inaccuracy in D3's self-description. *Required action:* none.

**O-r4-4 — observation, corroborated.** D4 (leaving `ck_G2`'s printed detail string as `-tr(C_0)(W^T-W)` with the scope in the docstring above it) is a defensible, fully disclosed choice: the check constructs 2×2 matrices, so the printed string is true in context, and I confirmed the `SCOPE (r4, N8)` block now sits directly above it. I raised the optional suffix at r3 and do not require it now.

## Scope of what is established

**Proved, dimension-general (pure matrix algebra, re-derived by me at n = 2–5, not model-conditional):**
- `{W,C_0} - {W,C_0}^T = -{W^T-W, C_0}` for every `n`.
- `{W,C_0} - {W,C_0}^T = -tr(C_0)(W^T-W)` holds **only** in n = 2 and is false for n ≥ 3; the 2×2 collapse carries the **plus** sign.
- For symmetric `C_0`, `S ↦ {S,C_0}` is diagonal on the antisymmetric subspace with entries `λ_i+λ_j` and determinant `∏_{i<j}(λ_i+λ_j)`; injective whenever no two eigenvalues with `i ≠ j` sum to zero, and positive-definiteness is sufficient.
- "Nonzero trace" is **not** sufficient once n ≥ 3 (explicit counterexample); it is sufficient and necessary in n = 2.

**Proved within the 2×2 density model `P_e = M_e O_e`, conditional on the corpus-induced-density reading:** the first-order split `C_p + [C_0,Ξ] + W^T C_0 + C_0 W` for a weight not assumed symmetric; its symmetry for every `W`; the deficit `(W^T−W)C_0` against the r2 anticommutator form; and the `W = 0` recovery of the corpus split.

**Not established, and not claimed:** `dC^prep/dε|_0`; `ω_prep`; `ω_lift = ω_prep`; the shareability of the density between the two sides (G7 restates the group law of matrix addition, it does not derive the invariance — now stated plainly in the docstring).

**DERIVED or PROGRAMME-CONDITIONAL: PROGRAMME-CONDITIONAL.** I concur with the proposal's own classification. Round 4 derives nothing toward the target; it narrows the statement of a conditional sub-lemma and corrects the documentation of its verification pack. Sub-problem 1's STATE clause stays **OPEN**; Problem A stays `OPEN` / `CRITICAL PATH for the matrix-derived label` / `PROGRAMME CONDITIONAL`. **Even a sub-problem 1 closure would not close Problem A** — the standing caveat at `appH` L3719–3721 says so explicitly, and r4 honours it.

**Ranked avenues carried forward** (the loop follows these; I score them, I do not originate them):
1. **Most promising — derive the symmetry clause from the corpus** rather than positing it (`appH` L3596–3597, L3657–3659). A derivation that the induced density on the lifted one-particle space is a *symmetric* multiplication operator in the graph basis would move the sub-lemma from conditional to derived. This is the upstream gating relation for route (b) and the only avenue whose success criterion is derivation-grade data for the named missing step.
2. **The dimension of the lifted one-particle space.** N8 discharges the *algebraic* half of this avenue — I have now confirmed independently that the corrected symmetry statement needs only positive-definiteness and holds in any dimension — so what remains is the corpus question of the model's dimension, which is not derivation-grade. It ranks below avenue 1.
3. **The state-side/cut-side bookkeeping at `appH` L2909–2914.** The open content is whether the density is legitimately shareable between the two sides, a property of the lifted state, not of matrix algebra.
4. **The gauge-term identification at `appH` L2577–2597.** N2 fixed the anchor; the identification itself remains an input.

## Recommended disposition

**(b) record by slug in `reports/ledger.md` — confirmed. Nothing in r4 moves it to (a) integration.** I confirm the four grounds independently rather than accepting them: (i) r4 adds no result, only scope corrections to a conditional sub-lemma; (ii) the Missing step is not derived, so no status, priority or completion classification may move (CLAUDE.md rules 2 and 3); (iii) the corrected clause is a scope-limited statement about a 2×2 model block conditional on the corpus-induced-density reading, and integrating it would put model-scoped text into the problem-ledger appendix without the derivation that would justify it; (iv) disposition (b) consumes no ordinal — `ledger` L9987 keeps 234 free and no `## 327` heading exists.

**The record text is fit to append** subject to the orchestrator's standing assertions: confirm the block ends with `\n` before `cat >>`, and assert ASCII/CR-freedom on the **appended block** only (the ledger carries 4 legacy CRs and em-dashes). Pinned form: 5,734 bytes, sha256 `34968bf2e9027263123f0d62962a0a18119cce2c354ac63cf9b7b7d964a99ff4`. O-r4-1 is optional and does not gate the append.

**Milestone: none.** Fresh assessment against all five `MILESTONE.md` triggers: (1) no remaining step derived; (2) no no-go; (3) no merged or accepted claim wrong — I verified tree-wide that the trace identity never reached the manuscript; (4) no status, priority or completion change proposed; (5) no structural change and no critical-path dependency made optional — spacetime and the metric remain emergent. This is the listed non-milestone class: *"restatements with sharper scope, dimensional or sign corrections to non-load-bearing text, bookkeeping."* Per the 2026-10-14 directive a corrected conditional sub-lemma is not a `BREAKTHROUGH`, and none is flagged.

**Stop conditions.** This round returns `ACCEPT`, so the loop ends here for this item. Not on `main` (`local/gpu`); `chapters/` clean; nothing compiled, so no build state to break; tools present. `MAX_ROUNDS` is not engaged.

## Corrected snippet

No new physics and no new assumption is required anywhere in this round; S-A introduces no extra assumption, because positive-definiteness of a covariance is already implicit in the word "covariance" and in r3's own parenthetical.

**Optional, for O-r4-1 only** (no new physics, no new assumption; apply only if the orchestrator wants the record to follow the 323 round-count convention, and re-pin afterwards):

```
Rounds 4. r1
```

replacing `Rounds 3. r1` at record offset 338, and inserting one sentence before the `Forward-looking caveat recorded (D8):` paragraph:

```
r4 applied the four record-only corrections N8 (the trace identity is
2x2-only; the dimension-general form is -{W^T-W, C_0}, and the sharp
hypothesis is positive-definiteness), N9 (one-line heading, trailing
LF), N11 (ck_D7 symmetry note, ck_G6 comment re-pointed) and N12
(ck_G7 docstring restated), and took the optional N10 re-word; no new
result, no new research, executable code AST-identical to r3.
```

**Round 3 is now the terminal round for this item.** The package is complete: every finding across four rounds is closed, the mathematics re-derives independently, and the one object that would actually advance Problem A — `dC^prep/dε|_0`, equivalently the construction of `ω_prep` on a nonconstant background in the Darboux-lift class — remains uncomputed. The next cycle should start a new item on avenue 1 above, not extend this one.