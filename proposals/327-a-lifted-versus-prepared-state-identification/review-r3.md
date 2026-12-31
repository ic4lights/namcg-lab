VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: none | PROGRESS: improving | OPEN: 0/0

*(Placement note: the dispatch asked for this line last; the harness machine-readable contract requires it first. It appears exactly once, here.)*

## Verdict

Round 3 closes all seven round-2 findings N1–N7 with correct, independently re-derived mathematics and an honest self-disclosure, but introduces one new scope defect (a 2×2-specific trace identity asserted unqualified as "established", with a corollary hypothesis that is false in n ≥ 3) and three record-accuracy defects in the durable artifacts, so the core is sound and only specified corrections remain.

## Source reading

**Digest + targeted reads.** `python scripts/make_digest.py --check` prints `DIGEST STALE (head changed)` — I reproduce the proposal's own Source-reading claim exactly. `HEAD = 2de51a3` (2026-12-30 08:59), parent `228d735` (2026-12-29 20:09). `git diff --stat HEAD -- chapters/` is **empty**; `git status --porcelain` shows only the six untracked `proposals/327-*` files. No file was unreadable.

I re-hashed every pin from live bytes rather than trusting the digest (per standing memory that `DIGEST CURRENT` is vacuous on this permanently-dirty tree):

| file | sha256 (16) | bytes | vs. pin |
|---|---|---|---|
| `chapters/appH-microscopic-proofs.tex` | `360180a3619eddab` | 1,820,239 | ✓ r2 pin; 10,982 lines |
| `chapters/ch17-agenda.tex` | `d21372c7cf796f05` | 40,850 | ✓ r2 pin |
| `reports/ledger.md` | `3cf686b171a79086` | 1,567,002 | ✓ |
| `proposal-r2.md` | `3c77b022b4319e0f` | 61,111 | ✓ dispatch |
| `review-r2.md` | `086ae9dbeb417390` | 38,010 | ✓ dispatch |
| `verify_327_r2.py` | `872aa54af35848c3` | 20,335 | ✓ dispatch; unchanged |
| `verify_327_r1.py` | `2dcb9748b8f1438c` | 9,909 | ✓ r2 pin |
| `proposal-r3.md` | `0b307730338ce5d8` | 68,697 | LF, no BOM, CR = 0 |
| `verify_327_r3.py` | `c5f9be0778030249` | 33,252 | — |
| `output_verify_327_r3.txt` | `d9dfdefab626715c` | 2,629 | CR = 49 |
| `guard_draft_327_r3.py` | `c52e0b8446c725cf` | 2,625 | — |

**No full scan is claimed.** Protocol 3(a) (literal full scan) remains **UNDISCHARGED** since ordinal 222/gk310; I used the author-directed substitute — targeted full reads of every relied-upon passage plus tree-wide contradiction greps. Protocol 3(c) is **not triggered**: the package ships no manuscript edit, changes no definition, assumption, scope statement or status passage, and the DRAFT contains **0 `\label`, 0 `\cite`, 0 `\ref`, 0 `\eqref`** (verified), so it cannot create a duplicate label even under disposition (a).

Read in full: `proposal-r3.md`, `review-r2.md`, `verify_327_r3.py`, `guard_draft_327_r3.py`, `MILESTONE.md`, `verify_327_r1.py` Part D, `verify_327_r2.py`. Read at relied-upon ranges in `appH`: L10–31, L2560–2604, L2900–2929, L3090–3100, L3550–3660, L3690–3740, L4480–4495, L6840–6850, L7090–7115; `ch17` L714–758; `ledger` L9950–9990; `frontier.yaml` L5920–5940.

One clarification I owe the author on the Source-reading table: commit `2de51a3` did add +145 lines to `appH` (blob `868b910…` → `3b98675…`), but the **working-tree** sha256 `360180a3619eddab` is unchanged because the r2 review already read that content while `chapters/` was dirty. The proposal's wording ("that commit touched appH (+145 lines)" + "✓ matches the r2 review pin") is accurate on both counts and is not a Rule 7 defect; I flag it only so the digest does not read as a contradiction.

## Claim under review

**Target (unchanged).** Problem A, Missing-step **sub-problem 1 (STATE clause)**, `chapters/appH-microscopic-proofs.tex` L3702 `\paragraph{Missing step.}`, sub-problem 1 at L3712–3721: whether the lifted quasi-free state `ω_lift` is *identified* with the state `ω_prep` prepared by the background dynamics — i.e. route (b) toward deriving `ass:dictionary` from the matrix model.

**Status (verbatim, `appH` L16–17):** `Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label.` / `Completion: PROGRAMME CONDITIONAL. The target is the Problem~A item of Section~\ref{sec:ch17-done}: Assumption~\ref{ass:dictionary} derived, or the chains of the other critical-path problems re-derived without invoking it. Neither is achieved; …`

**ch17 L721–723 (verbatim):** `Problem~A: Assumption~\ref{ass:dictionary} is derived, or the chains of the other items are re-derived without invoking it. Renaming the same map does not meet this item.`

Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL.

**Claim as revised in r3 (seven corrections).** Round 3 adds **no result**. It corrects the *statement* of a conditional sub-lemma: (1) the density-weight symmetry clause (N1) — a density weighting the one-particle inner product is a symmetric multiplication operator in the graph basis, so the first-order term is the **general** form `W^T C_0 + C_0 W`, not `{W, C_0}`; (2) the N2 gauge-term anchor at L2578; (3) the N3 Reading-B clause replaced by the corpus-induced-density record; (4) the N4 `exi` mis-quote; (5) the N5 re-pins; (6) the N6 control mapping; (7) the N7 D5 wording. Disposition **(b)**: record by slug in `reports/ledger.md`, no manuscript edit, no ordinal consumed.

## Checks performed

**Reproduction pack (run first, as required).**
- `python -I -B verify_327_r3.py` → exit 0, stdout **byte-identical** to `output_verify_327_r3.txt`; `--- summary: 48 checks, 0 failures ---`. Every expected invariant string matched: A1 `360180a3619eddab`, B1, B2, D1 `(W symmetric)`, D4, D7 `1.36e-08 / 1.80e+00`, G1, G2, G6 `7.36e-09 / 5.51e+00` (ratio 7.486e+08, matching the claimed 7.5e8), H1 `[2578]`, H3 `count=11 at line(s) [3735]`.
- `--selftest` → exit 0, **24 FIRED, 0 dead**, `baseline re-run: 48 checks, 0 failures`.
- `python scripts/payload_kit.py selftest` → `SELFTEST PASS (23 positive controls fired; splice/replace/bib invariants hold)`.
- `python -I -B guard_draft_327_r3.py proposal-r3.md` → `fence payload bytes (CRLF) = 1999`, `guards = [] CLEAN`, `closer-token count = 1`, process-language words none, non-ASCII 0, `positive controls injected = 21 ; dead = 0`, `RESULT: PASS`.

**Confirmed: NO payload, NO splice, NO generator, NO certificate, NO build.** Consistent with what `proposal-r3.md` actually contains — the only fence is the single ```latex DRAFT at L632–668, and the package's own Proposed-changes section selects disposition (b). `git status` corroborates: nothing under `chapters/` or `bib/` is touched.

**Teeth ("do not trust the docstring").** I did not rely on the self-test's own account. I enumerated each check's actually-read config keys via `inspect.getsource` + regex, then injected my own single-point perturbations. My first batch produced 7 false DEAD results because I mutated keys the named check does not read (`C1_comsign`/`p["Xi"]` for G1, `p["C0"]` for G2/G3 — G1/G2/G3 build their own symbols inside `_G(p)`); after correcting the targeting, **every perturbation FIRED**: `G1_target→anti`, `G_wsym→G2`, `G_c0sym→G3`, `G4_sym→G4`, `G_wsym→G4` part-b, `G5_diff→G5`, `G6_anti→G6`, `Wn` symmetric→G6, `hs=1/100`→G6, `G7_diff=0`→G7, plus H1–H6. **0 dead controls.**

I also checked the five teeth the self-test does *not* cover (see N10): B0 (`V:=I`) FIRES, B3 (`δD=δg=0`) FIRES, B4 (`N:=I`) FIRES, D7 (`W:=0`) and D7 (`tol:=1e-30`) FIRE; C4b reads no config key (hardcoded distinct `Cp1`,`Cp2`) and is therefore structurally non-vacuous.

**Pack diff r2 → r3 (AST-based, `lineno`/`end_lineno`).** My first diff was wrong (string segmentation mis-attributed `_D()`'s docstring to `ck_C4b`); redone authoritatively: **all 35 r2 checks are retained, and after blanking docstrings and long string literals every asserted condition is AST-identical** (`r2 checks whose normalized AST differs: []`). 15 new r3-only functions (`_G`, `_tex_files`, `ck_G1`–`ck_G7`, `ck_H1`–`ck_H6`); 0 r2-only functions. Only `ck_D1`, `ck_D2`, `ck_D6` differ textually, and only in docstrings/detail strings — no executable code changed. (`_D()` also gained the N1 note; see O3.)

**Independent re-derivation (mandatory, not satisfied by the pack).** I re-derived, in my own convention:
- The resolvent expansion `P_e = M_e O_e` with `M_e = 1 + εW`, `O_e = e^{εΞ}`, and `P_e^T C_e P_e = O_e^T M_e^T C_e M_e O_e`. First order: `C_p + [C_0,Ξ] + W^T C_0 + C_0 W`. ✓
- The r2 form `{W,C_0}` is the special case `W = W^T`; the deficit is `(W^T - W)C_0`. ✓ (verified symbolically in 2×2 and numerically in 3×3)
- The cancellation `W^T C_0 + C_0 W` is symmetric for **every** `W` — dimension-general. ✓ (verified in 3×3)
- `{W,C_0} - {W,C_0}^T = -{W^T-W, C_0}` — dimension-general. ✓ (verified True in 3×3)
- Eigenbasis structure `{S,C_0}_ij = (λ_i+λ_j)S_ij` for symmetric `C_0`. ✓ (verified True in 3×3)
- 2×2 collapse: for antisymmetric `S = s·J`, `{S,C_0} = +tr(C_0)·S`. (I initially mis-signed this and got a false negative; the re-derivation is `+`, which is what makes the 2×2 trace identity true.)

**N1–N7 re-verified independently (not on trust).** All seven **CLOSED**:
- **N1** — the symmetry clause is present in the §8 sub-lemma, in claim rows 7–8 and new rows 21–23, and in the DRAFT. The general form re-derives with residual exactly 0 in my own 2×2 convention; the dimension-general parts re-verify in 3×3.
- **N2** — L2578 verbatim: `The kernel of the two preceding paragraphs is \(Q_{X,g}\) with \(\mathsf G=\mathsf G_X\) and \(\xi=1\).` L2582 confirmed as the `\mathsf D_x=L\,\Pi` display.
- **N3** — the Reading-B clause is replaced; corpus anchors L3596–3597 (induced density / one-particle space) and L3657–3659 (`\[\operatorname{div}(\theta_0 b)=\tfrac12\,\theta_0 F,\qquad F=dA,\]` + "determined by the background curvature alone") verified verbatim.
- **N4** — `exi` scan: r2 has 14 raw occurrences, line 227 the only standalone; the 13 listed lines `[89,117,391,537,542,672,726,805,823,883,950,1013,1034]` match exactly. In r3 the standalone `exi` occurs only inside quotations (L75, 77, 78, 81, 223×2, 354, 357, 588).
- **N5** — every re-pin re-derived from live bytes: all **11** `(H<n>)` occurrences at **L3735** (length 6,894 chars); anchor L3702 = `\paragraph{Missing step.}`; offset 33; **30** `.tex` files under `chapters/`; `(ST1)-(ST3)` **0** tree-wide; `(S1)`/`(S2)` **13/9**.
- **N6** — control mapping confirmed against `verify_327_r1.py` L187/L194/L200: r1's `D1`/`D1a`/`D1b` (canonical density, Hessian cancellation, symmetric-contraction teeth) are r2/r3's `E1`/`E1a`/`E1b`. `D3`/`D6` are genuinely new teeth for the density model.
- **N7** — D5 re-worded exactly as the r2 review suggested.

**DRAFT.** r2 1,952 chars / 34 lines / 255 whitespace-tokens → r3 1,962 chars / 35 lines / 256 tokens; token diff = exactly **one insert, `['symmetric']`**; 3 lines reflowed; longest line 74; 0 non-ASCII; `\[ \]` 1/1 and `\( \)` 9/9 balanced. No build was run because no candidate bytes exist; the right-margin directive is not engaged (nothing is compiled).

**Rule 7 audit.** Every number and line reference machine-checked against live bytes or a re-run. **No invented number and no invented citation.** Not re-verified this round (verified in r2, unchanged): the 325/326 build baseline `total 1, > 2.0pt 0, max 0.245pt` (ledger L9969/L9980) and the sympy version string. No new or changed BibTeX entry exists in this package, so `citecheck.py` has nothing to run on.

**Corpus coherence greps.** No contradiction with `ch17` L720–752 (the eight-item critical-path set A, B, C, D1, E, F, G-derived, N confirmed), the Problem A ledger entry, `frontier.yaml` L5925 `rank_post336: 2` / L5936 `state: untried` / L5938 `closure_relevance: gate`, or the 323/324 slug precedents at ledger L9952/L9958. Ledger L9987 `Next free ledger ordinal 234; next proposal ID 327.` ✓, and no `## 327` heading exists yet. ✓

**Incidental near-miss — assessed HONEST and accurate.** I confirmed the researcher's disclosure rather than accepting it. `verify_327_r2.py`'s `ck_D7` writes `O.T * (M * (C0 + s*Cp) * M) * O` — `M` on both sides, no `M^T` (verbatim, r2 L≈365). I injected a **non-symmetric** `W` into `p["W"]` and confirmed r2/r3's `ck_D7` **still passes** (residual 1.99e-08): D7 differentiates the expression it built, so it is self-consistent but verifies a weaker statement than the model claims, and therefore **cannot** expose the symmetry gap. `ck_G6` fixes this by writing `MT` explicitly (7.36e-09 vs 5.51e+00). **No r2 result is affected**: r2's `W = diag(1/3,-1/5)` is symmetric, so `M^T = M`, and all 35 r2 asserted conditions are unchanged. The disclosure is the right behaviour and I found no overstatement or understatement in it.

## Findings

**N1–N7 — all CLOSED** (evidence above). No earlier finding was reopened.

---

**N8 — minor, REQUIRED. The trace identity is 2×2-specific but is asserted unqualified, and its corollary's hypothesis is false in n ≥ 3.**
*Location:* `proposal-r3.md` §1 (G2 bullet, "two exact identities, both asserted as identities"); claim **row 22**, marked **"established"**; and the `ck_G2` docstring in `verify_327_r3.py` ("(ii) `{W,C_0} - {W,C_0}^T = -tr(C_0)(W^T - W)` … so for a covariance `C_0` of nonzero trace the anticommutator is symmetric if and only if `W = W^T`").
*Finding:* `{W,C_0} - {W,C_0}^T = -tr(C_0)(W^T-W)` is true for 2×2 and **false for n ≥ 3**. The dimension-general identity is `{W,C_0} - {W,C_0}^T = -{W^T-W, C_0}`. Separately, the corollary's stated hypothesis "nonzero trace" is **not sufficient** outside 2×2.
*Reason (my own verification, not the pack's):* 3×3 symbolic — trace form → **False**; general form → **True**. 3×3 numeric positive-definite counterexample — `C_0=[[2,.3,.1],[.3,3,.2],[.1,.2,4]]`, `S=[[0,1,0],[-1,0,.5],[0,-.5,0]]` gives `{S,C_0}=[[0,4.95,.35],[-4.95,0,3.4],[-.35,-3.4,0]]` vs `tr(C_0)S=[[0,9,0],[-9,0,4.5],[0,-4.5,0]]`: not proportional. Trace-insufficiency counterexample — `C_0=diag(1,1,-1)` (tr = 1 ≠ 0), `S=E_13-E_31^T ≠ 0` gives `{S,C_0}=0` with `W ≠ W^T`. The correct general hypothesis is **positive-definiteness**, via `{S,C_0}_ij=(λ_i+λ_j)S_ij` with `λ_i+λ_j>0` (verified True in 3×3). Note the internal tell: rows 7, 8 and 21 all carry "established **within the model**"; row 22 dropped that qualifier. Also note that r3 fixed one wrong antisymmetric-part identity (`[C_0, W^T-W]`) and introduced another of the same class.
*Mitigating (why minor, not major):* the load-bearing N1 content — the general form `W^T C_0 + C_0 W`, its symmetry for every `W`, the deficit `(W^T-W)C_0`, and the unaffected cancellation — **is** dimension-general and I verified it in 3×3. The **ledger record text and the DRAFT do not contain the trace identity**. No manuscript text ships. The `ck_G2` *check* is correctly scoped by construction (it builds 2×2 matrices), so the pack's green result is sound.
*Required action:* qualify the identity to the 2×2 model (or replace it with the dimension-general form), drop "nonzero trace" as the hypothesis for the iff in favour of positive-definiteness, and restore "within the model" to row 22. Corrected snippet below (S-A). No new physics or assumptions.

---

**N9 — minor, REQUIRED. The ledger record's `##` heading wraps across two lines, unlike the 323/324 precedent, and the record has no trailing newline.**
*Location:* `proposal-r3.md` L537–616 (the ledger record fence); heading at L538–539.
*Finding:* the heading is split as 74 chars (`## 327-a-lifted-versus-prepared-state-identification - ACCEPTED (corrected`) + 58 chars (`conditional sub-lemma; no manuscript edit; not integrated)`). In Markdown an ATX heading is one line, so the title would truncate at "(corrected" and the remainder would parse as body text. The body is also hard-wrapped (76 lines, min 28 / max 79 / median 75) whereas the 323/324 bodies are single long lines (1,207 / 2,113 / 353 / 960 / 582 chars) — cosmetic only, renders identically.
*Reason:* I measured all **476** existing `##` headings in `reports/ledger.md`: lengths min 9 / max 346 / median 78, and **0 wrapped headings**. The 323/324 precedent headings are single-line (101 and 110 chars). The dispatch asked me to verify the record "follows the 323/324 by-slug heading format": it follows the slug/no-ordinal format but not the single-line format.
*Required action:* join the heading to one line (133 chars, within the existing max of 346) and append with a trailing LF. Snippet S-B. Per the standing ledger-append lesson, assert the block ends with `\n` **before** `cat >>` — the supplied text ends `…Milestone: none.` with **no** trailing newline.

---

**N10 — trivial. Special-instructions item 5 overstates the self-test's teeth coverage.**
*Location:* `proposal-r3.md`, Special instructions item 5.
*Finding:* it names B0, B2, B3, B4, C2, C4b, D3, D6, D7, E1b, G2, G5, G6, G7 as teeth the self-test "fires … or their targets", but the 24 perturbations cover only B2, C2, D3, D6, E1b, G2, G5, G6, G7 — five of the fourteen named teeth (B0, B3, B4, C4b, D7) are not perturbed.
*Reason:* I verified the uncovered five myself (B0 `V:=I`, B3 `δD=δg=0`, B4 `N:=I`, D7 `W:=0` and `tol:=1e-30` all FIRE; C4b is structurally non-vacuous). **0 dead controls**, so the substance is fine; only the prose overstates.
*Required action (optional):* reword item 5 to "the self-test perturbs nine of them; the remaining five were verified by the gatekeeper by injection this round", or add the five perturbations.

---

**N11 — minor, REQUIRED. `ck_D7` in `verify_327_r3.py` carries no symmetry qualifier although its siblings do, and `ck_G6`'s comment mis-attributes the shape to r2.**
*Location:* `verify_327_r3.py`, `ck_D7` docstring (unchanged from r2: "Finite difference of the density split against exact exponentials."); `ck_G6` inline comment ("the **r2 pack's** D7 wrote `M_e` on both sides…").
*Finding:* in r3 the symmetry disclosure was added to `_D()` ("NOTE (r3, N1): the weight here is `W = diag(w1,w2)`, i.e. SYMMETRIC by construction. Part G removes that restriction.") and to D1/D2's detail strings ("(W symmetric)"), but **not** to D7 — the check whose *expression*, not merely whose target, carries the silent assumption. `ck_G6`'s comment describes the correct defect but locates it in "the r2 pack's D7", while byte-identical code lives in r3's own D7.
*Reason:* I confirmed by injection that D7 passes with a non-symmetric `W` (residual 1.99e-08), because both sides of D7's comparison move together. A future reader who perturbs D7's `W` would therefore be misled.
*Required action:* one-clause docstring note on `ck_D7` and a rewording of the `ck_G6` comment to "this pack's D7 (unchanged from r2)". Snippet S-C. No code change is required — D7 is a valid internal-consistency check of the expression it writes.

---

**N12 — minor, REQUIRED. `ck_G7`'s docstring claims a model-level invariance its code does not test.**
*Location:* `verify_327_r3.py`, `ck_G7`.
*Finding:* the docstring says "with `W` SHARED, booking the density on the state side instead of the cut side leaves the matching condition unchanged; it breaks only when the two sides carry different densities." The code computes `(A+T)-(B+T)-(A-B) == 0` with `T = Wn.T*C0 + C0*Wn` and a teeth `T2 = T + d*diag(0,1)`.
*Reason:* I probed G7 with arbitrary, unrelated and zero matrices: clause 1 holds for **any** A, B, T — it is the group law of matrix addition, and no model quantity (`W`, `C_0`, `Ξ`, the lifted/prepared split) enters. The teeth is likewise pure arithmetic (`-d·diag(0,1)`). **This answers the researcher's own Special-instructions item 3 honestly: G7 restates the bookkeeping invariance rather than exhibiting it.** It is not wrong, and it does encode the argument, but it is not a substantive verification, and the substantive support for Reading A remains the corpus argument (L3596–3597, L3657–3659).
*Required action:* either reword the docstring to state what is checked, or drop G7. Snippet S-D. I do **not** require new code; making G7 substantive would be origination.

---

**O1–O3 — observations, no action required.**
- **O1** The near-miss disclosure is honest and I corroborated it independently (above). Nothing in r2 or r3 is affected.
- **O2** The r3 pack's D6 docstring and `_D()` docstring also changed relative to r2 (D6 gained the N3 scope note; `_D` gained the N1 note). The proposal's description ("35 checks reproduced **unchanged** except that D1 and D2 now carry the qualifier") does not mention these. Documentation-only; no r2 check's asserted condition changed (AST-verified). Worth one clause for completeness.
- **O3** No status, priority or completion label is changed, proposed or requested anywhere in r3. The standing caveat at `appH` L3712–3721 ("Neither sub-problem is part of the statement of Assumption~\ref{ass:dictionary}, and the two do not meet the item by themselves") is honoured and restated. Spacetime and the metric remain emergent; nothing in the package makes either fundamental.

## Scope of what is established

**Proved (within the stated 2×2 model, and dimension-general where noted).**
- The first-order density term for a general (non-symmetric) weight is `C_p + [C_0,Ξ] + W^T C_0 + C_0 W`, **not** `{W,C_0}` — DERIVED, dimension-general, re-verified by me in 3×3.
- `W^T C_0 + C_0 W` is symmetric for every `W`; the r2 anticommutator form is off by `(W^T-W)C_0` — DERIVED.
- `{W,C_0} - {W,C_0}^T = -{W^T-W, C_0}` — DERIVED, dimension-general.
- For positive-definite symmetric `C_0`, `{S,C_0}` symmetric with `S = W^T-W` forces `S = 0` — DERIVED (eigenbasis argument, verified in 3×3).
- `{W,C_0} - {W,C_0}^T = -tr(C_0)(W^T-W)` — DERIVED **only in n = 2**; false in n ≥ 3 (N8).

**Conditional / model-scoped.** The whole sub-lemma is a statement about the round-2/3 density model `P_e = M_e O_e` on a 2×2 block, conditional on the corpus-induced-density reading (N3) and on the standing caveat at L3712–3721. It is a **conditional sub-lemma, not a derivation of the Missing step**.

**Open.** Whether `ω_lift` is identified with `ω_prep` — Problem A sub-problem 1, the STATE clause. Round 3 adds no result toward it. **PROGRAMME-CONDITIONAL. Nothing here is DERIVED. Problem A remains OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL.** The corrected symmetry clause sharpens the statement of a conditional sub-lemma; it does not close, narrow or re-scope any critical-path problem.

**DERIVED or PROGRAMME-CONDITIONAL:** **PROGRAMME-CONDITIONAL.** I concur with the proposal's own classification at L162–164.

## No-go content and ranked relaxations

**No-go content: none.** This package contains no no-go, obstruction or negative result; trigger 2 of `MILESTONE.md` is not engaged. Per the 2026-10-15 directive I nonetheless record the relaxations that could still favour the infrared / full-GR derivation, ranked by my judgement of promise for the STATE clause:

1. **Most promising — derive the symmetry clause from the corpus rather than positing it.** The N3 reading is anchored at `appH` L3596–3597 and L3657–3659; a derivation that the induced density on the lifted one-particle space is a *symmetric* multiplication operator in the graph basis would upgrade the sub-lemma from conditional to derived and would be a genuine step on the STATE clause. This is the upstream gating relation for route (b).
2. **Second — extend the 2×2 block result to the actual dimension of the lifted one-particle space.** The corpus does not state that the lifted one-particle space is two-dimensional. A dimension-general statement (the positive-definite route in N8, not the trace route) would remove the scope caveat that currently limits the sub-lemma.
3. **Third — the state-side/cut-side bookkeeping at `appH` L2909–2914** (`dC_ε/dε|_0 + [C_0,Ξ]`). G7 shows the invariance is trivial once a *shared* density is assumed; the open content is whether the density is legitimately shareable between the two sides, which is a property of the lifted state, not of matrix algebra.
4. **Fourth — the gauge-term identification at L2577–2597** (`Q_{X,g}` with `G = G_X`, `ξ = 1`, and `δP = ε[N_χ, D_x] - ε ξ^{-1}[L_s, G_x^*G_x]`). N2 fixed the anchor; the identification itself remains an input to the sub-lemma.

None of these is originated here; they are recorded so the loop can follow them.

## Recommended disposition

**(b) record by slug in `reports/ledger.md` — confirmed as the right call, and nothing in r3 warrants (a) integration.** Reasons (i)–(iv) from the r2 review are unchanged and still hold, and r3 adds no new reason to integrate:
1. Round 3 adds **no result**; it corrects the statement of a conditional sub-lemma. There is no new proposition for a manuscript paragraph to record.
2. The Missing step (sub-problem 1, STATE clause) is **not** derived, so no status, priority or completion classification may move (`CLAUDE.md` rules 2 and 3; no closure by scope).
3. The corrected clause is a scope-limited statement about a 2×2 model block conditional on the corpus-induced-density reading; integrating it would put model-scoped text into the problem-ledger appendix without the derivation that would justify it.
4. Disposition (b) consumes **no ordinal** — ledger L9987 `Next free ledger ordinal 234; next proposal ID 327.` stays free, and no `## 327` heading exists yet.

The record text is otherwise fit to append: pure ASCII ✓, CR-free ✓, no BOM ✓, slug heading with no ordinal ✓, the D8/N5 caveat at index 5004 sits **before** the final `Status:` at index 5547 ✓, and there is no overclaim — every occurrence of "closes", "closure" and "derived" is either negative or a quoted status ✓. The verdict history it records is accurate: r1 `OPEN 0/2` (two majors F1/F2 plus eight minors F3–F10) and r2 `OPEN 0/0` with "both majors and all eight remaining findings" closed — both match `review-r1.md` L159/L162 and `review-r2.md` verbatim.

Apply N8's qualification to the record only if the record repeats the trace identity — **it does not**, so the record text needs only the N9 heading fix.

**Ledger record pins (for the orchestrator to pin before appending).**

| form | bytes | sha256 |
|---|---|---|
| as supplied in the fence (L538–615, **no** trailing LF) | 5,733 | `df235a4c69f67f8d6b466c4c1f73d543e078f207650e70731074c8cca721a0b0` |
| appendable (+1 trailing LF) | 5,734 | `438ae212a655ccfc00faaa07f8327ccf6d37b583949b5336c845e66afb5eb539` |
| **N9 one-line-heading fix, appendable (recommended)** | 5,734 | `34968bf2e9027263123f0d62962a0a18119cce2c354ac63cf9b7b7d964a99ff4` |

All three are pure ASCII, CR-free and BOM-free. Append the third form only after asserting it ends with `\n` (standing ledger-append lesson: the missing trailing LF merged the `## 188` header on 2026-12-10). Assert ASCII/CR-freedom on the **appended block**, never on the whole ledger file (the ledger has carried em-dashes since 10-14 and 4 legacy CRs identical in `HEAD`).

## Milestone assessment

**none** — fresh assessment against all five `MILESTONE.md` triggers:

1. *Derives an important remaining step for a current critical-path problem* — **does not fire.** Round 3 adds no result; it corrects the statement of a conditional sub-lemma. Problem A's Missing step is untouched.
2. *New no-go ruling out a class of routes the manuscript keeps open* — **does not fire.** No no-go content (above).
3. *An already merged or accepted claim is wrong* — **does not fire.** I re-checked every integrated passage this package touches (`appH` L2577–2597, L2909–2914, L3096, L3557, L3596–3604, L3634, L3636, L3657–3659, L3694–3700, L3702–3721, L3735, L4487–4489, L6843–6847, L7093, L7113) and found none contradicted. **No `PRIOR-CLAIM-ERROR`**: N8 is a defect in an *un-integrated proposal*, and the trace identity never reached the manuscript.
4. *Proposes a status, priority or completion-classification change* — **does not fire.** The proposal states explicitly that none is changed, proposed or requested; Problem A stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. No `LABEL-CHANGE-PROPOSED`, no `AUTHOR-DECISION`.
5. *Structural change to the NAMCG core, or a scope change making a critical-path dependency optional* — **does not fire.** Nothing structural; the critical-path set is unchanged.

This round falls squarely in the listed non-milestone category: *"restatements with sharper scope, dimensional or sign corrections to non-load-bearing text, bookkeeping."* Per the 2026-10-14 directive a corrected conditional sub-lemma is not a `BREAKTHROUGH`, and I do not flag one.

**Stop conditions:** none engaged. Not on `main` (branch `local/gpu`); `chapters/` clean vs `HEAD` (the six untracked proposal files are not dirty chapters); build not broken; tools present. `MAX_ROUNDS` = 3 of the default 4, with `PROGRESS: improving`, so no stall and no extension needed.

## Corrected snippet

No new physics and no new assumption is needed for any of S-A through S-D. **S-A introduces no extra assumption**: positive-definiteness of a covariance is already implicit in the word "covariance" and in the proposal's own parenthetical at §1 ("which a positive-definite covariance has"); I only make the route explicit and drop the insufficient "nonzero trace" hypothesis.

**S-A — N8: replace the trace-identity claim with the dimension-general statement.** In `proposal-r3.md` §1 (G2 bullet) and claim row 22, and in the `ck_G2` docstring:

```
The second identity is dimension-specific: in the 2x2 model,
\{W,C_0\}-\{W,C_0\}^T=-\operatorname{tr}(C_0)(W^T-W),
whose dimension-general form is
\{W,C_0\}-\{W,C_0\}^T=-\{W^T-W,\,C_0\}.
For a positive-definite covariance C_0 the eigenbasis identity
\{S,C_0\}_{ij}=(\lambda_i+\lambda_j)S_{ij} with S=W^T-W gives
\{W,C_0\} symmetric if and only if W=W^T, in any dimension;
"nonzero trace" suffices only in the 2x2 case.
Established within the model (G2 teeth; G4).
```

Row 22's classification must carry the same "within the model" qualifier as rows 7, 8 and 21.

**S-B — N9: one-line ledger heading.** Replace ledger record lines 1–2 with the single 133-char line

```
## 327-a-lifted-versus-prepared-state-identification - ACCEPTED (corrected conditional sub-lemma; no manuscript edit; not integrated)
```

and append the block with a trailing LF. Pinned form: 5,734 bytes, sha256 `34968bf2e9027263123f0d62962a0a18119cce2c354ac63cf9b7b7d964a99ff4`.

**S-C — N11: `ck_D7` qualifier and `ck_G6` comment.** Append to the `ck_D7` docstring

```
    NOTE (r3): the expression written here is O^T M C M O with M on both
    sides, which equals the model's O^T M^T C M O only when W = W^T.  It
    is a self-consistency check of the expression it builds, so it cannot
    expose a symmetry gap; ck_G6 does, with M^T explicit.
```

and change `ck_G6`'s comment from "the r2 pack's D7 wrote" to "this pack's D7 (unchanged from r2) wrote".

**S-D — N12: `ck_G7` docstring.** Replace with

```
    N3 bookkeeping invariance, arithmetic form: for any shared density
    term T the residual (A+T)-(B+T)-(A-B) vanishes identically by the
    group law of matrix addition, so the matching condition is invariant
    under booking the density on either side; the teeth shows a
    mismatched density (T2 = T + d*diag(0,1)) leaves residual
    -d*diag(0,1).  No model quantity enters: this check restates the
    argument rather than deriving it, and the substantive support for
    Reading A is the corpus record at appH L3596-3597 and L3657-3659.
```

---

**Summary for the orchestrator.** All seven round-2 findings are closed and independently re-verified; the reproduction pack reproduces byte-identically, the self-test has 0 dead controls under my own injection, and the near-miss disclosure is honest and corroborated. Four minor required corrections remain (N8 scope of the trace identity, N9 ledger heading wrap + trailing LF, N11 D7 qualifier, N12 G7 docstring), one trivial prose overstatement (N10), and no blocking or major finding. Disposition (b) confirmed; no ordinal consumed; no label touched; no milestone; no author decision needed. Round 3 is the natural stopping point for this item.