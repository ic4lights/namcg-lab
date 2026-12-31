All verification complete. Digest is CURRENT, `chapters/` is clean, and this proposal ships no manuscript text. Here is my review.

---

VERDICT: ACCEPT | MILESTONE: none | FLAGS: none | PROGRESS: improving | OPEN: 0/0

## Verdict

All five round-2 corrections (F9–F13) are applied exactly as the review specified, the two documented extra locations are handled consistently, the pack is green and non-vacuous, and my own independent re-derivation confirms the one sign-sensitive correction (F9) is mathematically right — so the round-2 "required revisions" are fully discharged and no new finding arises.

## Source reading

**Digest + targeted reads.** `python scripts/make_digest.py --check` prints `DIGEST CURRENT`; `chapters/` and `bib/` are clean (`git status --porcelain chapters/` empty). The package changes no definition, assumption, scope statement or status passage and ships no manuscript edit, so protocol 3(a)–(d) is not triggered and **no full scan was performed or claimed**. Per the standing note that `--check` is vacuous on this tree, I re-derived every anchor and pin from live bytes rather than the digest. No file was unreadable.

Read this pass: `diff_r2_r3_335.txt` in full; `review-r2.md` in full; `proposal-r3.md` at the seven correction sites (L231, L407-410, L636, L784, L834, L916, L1032) plus the revision note (L3-104) and the scoped-status/classification/emergence passages; `proposal-r2.md` at L125-138 (the L133 context); `verify_335_r3.py` at L45-64 and L558-575; `review-r1.md` L189-198; `chapters/ch03-matrix-action.tex` L911-913; `chapters/appH-microscopic-proofs.tex` L16-17, L2279-2280, L2295-2296, L2446; `reports/ledger.md` L10460-10461; `MILESTONE.md` in full. **Not independently verified:** nothing material; no BibTeX entry or external literature is cited, so `scripts/citecheck.py` is not applicable.

## Claim under review

**Claim.** The cut-level identification sub-lemma package: the `Xi` clause of the 327 shared-cut hypothesis (H3) is not derivable from the matrix theory and corpus records at HEAD `cd4bc37` — a bounded corpus-absence-plus-hypothesis-spelling obstruction (second disjunct of the success criterion), plus record-level forward items C9 (spelling gap) and C10. Round 3 is a wording-only revision of round 2; it adds no new claim.

**Original target.** Avenue 1 of the chain-4 head edge `A.route-b.lifted-versus-prepared-state-identification`: "*Success:* a cut-matching lemma, or a named obstruction to it." The package satisfies the second disjunct.

**Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label.** Verified live at `chapters/appH-microscopic-proofs.tex` L16: "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label." L17: "Completion: PROGRAMME CONDITIONAL." The r3 scoped-status sentence preserves all three labels verbatim (`proposal-r3.md` L428-429, L1072-1073). Unchanged by this package.

## Checks performed

**Diff scope (task 1).** My own `diff proposal-r2.md proposal-r3.md` produces exactly 8 hunks — `2a3,100` (revision note), `133c231`, `309,310c407,410`, `536c636`, `684c784`, `734c834`, `816c916`, `932c1032` — matching the 8 proposal hunks in `diff_r2_r3_335.txt`. Each maps to a documented correction: revision note; F9 at L133 and L816; F12 at L309-310 and L684; F13 at L536; F11 at L734; F10 at L932. The two extra locations (F9's L133, F12's L309-310) are the scope disclosures the revision note declares, and are wording-only. **No undocumented change.** The script diff is exactly two lines (L53, L565), both the F9 sign fix.

**Five corrections spot-checked in `proposal-r3.md` (task 2).**
- **F9** — L231 and L916 both read ``residual `+{W-W',C_0}``` (was negative). Matches the review's exact wording.
- **F10** — L1032 is the review's exact qualified sentence ("D1-D5 (r1) stand, with two supersessions: D2 and D5 hold as stated; D1's ... superseded by F1/F3 ... D4's ... by F2 ..."), with the following D2/D5 elaboration kept verbatim; no contradiction.
- **F11** — L834, C4b class cell now reads "**Established** as an asymmetry (the orbit-invariant half for constant `theta_0`, as C4)", consistent with C4 (L833) "Established for constant `theta_0`".
- **F12** — L784 (items 1-2 gated on author-held route-(a) supply; item 3 requires no such supply, bounded by four defects, ranked most promising within-core relaxation) and the parallel split at L407-410 adapted to local (1)-(3) numbering. Grounded: `review-r1.md` L196 calls the `S_h`-representative clause "Most promising *within-core* item this review surfaces" and lists the four defects (L2279, L2280, L2295-2296, L2446) — all four re-verified live in `appH`.
- **F13** — L636 adds "The single `ch03-matrix-action.tex` occurrence (L912, "prepared here") is prose, not a state record." Anchor re-verified live: `ch03-matrix-action.tex` L912 reads "(This is the algebra of Chapter~10, prepared here.)" — prose.

**F9 verify-script fix (task 3).** `verify_335_r3.py` L53 and L565 both now read `+{W-W',C_0}` / `+{W - W', C_0}`; `diff verify_335_r2.py verify_335_r3.py` shows only these two lines. Hash `903ce5e8f6c2f299` matches the revision note.

**Independent algebraic re-derivation (mandatory; my own sympy, n=3, no repo writes).** With the pack's `res = lift - prep - (dCl - dCp)` and `prep` built from `W'`: `res - (+{W-W',C_0})` simplifies to zero and `res - (-{W-W',C_0})` does not. **The residual is `+{W-W',C_0}`**, so the F9 correction is correct and the docstring now matches the code. Entry `[0,1]` = `-C00*P01 + C00*W01 - C01*P00 - C01*P11 + C01*W00 + ...` (positive W, negative W′), structurally as documented. The B4 tooth `-{W,C_0}` is untouched and still correct (r3 L913 retains the negative signs).

**Pack re-run (task 5), `python -I`, independently.**
- Main: exit 0, `--- verify_335_r2: 61 checks, 0 failures ---` (report label still reads `verify_335_r2`, as the revision note documents) — 61 `[PASS]`, 0 FAIL.
- Selftest: exit 0, `--- selftest summary: 62 perturbations, 62 fired; 0 dead ---`, then `--- baseline after selftest: 61 checks, 0 failures ---`. All 62 controls fire (A1-A31, C1-C23, B1-B7 incl. B5-diffW and B5-diffXi).
- `payload_kit.py cert` not applicable: no payload, no splice, no bib entry.

**r2 files byte-intact + captures.** `proposal-r2.md` 66,256 B / `734639666e05ab7e`; `verify_335_r2.py` 42,698 B / `57db4d3fbfde4263` — both match review-r2 and the dispatch. `output_verify_335_r3.txt` and `output_selftest_335_r3.txt` are `cmp`-identical to their r2 captures (the only script change is unprinted docstring text).

**No new mathematics / assumptions / claims / labels (task 4).** Claim table row count 12 = 12 (no row added or removed; C4b's class cell only edited). Status sentence preserves "Status: OPEN. Priority: CRITICAL PATH ... Completion: PROGRAMME CONDITIONAL" verbatim and states "No status, priority or completion label is changed" (L1073). Classification remains "PROGRAMME-CONDITIONAL / diagnostic. Not DERIVED." (L470). Emergence intact: "Spacetime and the metric remain emergent" (L12); no structural change. The five corrections are wording-only and introduce no extra assumption.

**Confinement.** `git status --porcelain` is identical to session start (`frontier.yaml`, `ledger.md` modified; 333/334/335 untracked); no manuscript, payload, build or bib change; no new file from my runs (the folder `__pycache__` holds only the pre-existing `verify_335_r2.cpython-311.pyc`).

## Findings

**none.** All five round-2 findings are closed; no blocking, major or minor finding arises in round 3.

## Scope of what is established

Unchanged from round 2 (this is a wording-only revision):

- **Proved/established (verified live):** the corpus-absence records (`appH` L3602-3604, L3627-3628, L3695-3696); the state/cut split and its algebra (`dC + Xi^T C_0 + C_0 Xi`, collapse residual `(Xi^T+Xi)C_0`, 327 model factor `dC + [C_0,Xi] + {W,C_0}` derived from `P_e = M_e O_e`); the orbit-dependence of the cut and its mechanism/equivariance; the corpus-supplied `S_h` representative as an input gauge carrying four recorded defects; orbit-invariance of the first-order Jacobian density **for constant `theta_0`**; the B5 cancellation residual now correctly spelled `+{W-W',C_0}`.
- **Conditional:** C2/C3 instantiation for the lifted cut (corpus analogy + 327 model, not a corpus-named generator); the cut-side cancellation holds within the 327 model, not as a corpus-grade identity; C7's reduction; C10 carried.
- **Open:** the `Xi` clause of (H3); the density `W` clause gated on the reading question; the named missing step `dC^prep/deps|_0`; construction of `omega_prep`; route (a)'s supplies.

**Classification: PROGRAMME-CONDITIONAL / diagnostic. Not DERIVED.** Nothing is discharged. Problem A remains `Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL.` The package is correctly not a no-go (no class bounds existence).

**Hygiene.** No closure by scope. No status/priority/completion label changed. Spacetime and the metric remain emergent; no structural change; no `REJECT`-on-non-emergence condition. No invented citations or numbers — every line number, count, byte count and hash I checked matches live bytes. Right-margin/Overfull check correctly not applicable (no candidate bytes; no manuscript text shipped).

**Milestone assessment (independent).** No trigger fires. (1) No step derived. (2) Not a no-go. (3) No merged/accepted claim shown wrong — F9 is a sign slip in the package's own documentation, not a merged-paragraph error, and no claim depends on the sign (residual nonzero either way). (4) No label change proposed. (5) No structural/scope change. This is MILESTONE.md L24-25 "dimensional or sign corrections to non-load-bearing text" / "restatements with sharper scope" — explicitly a routine non-milestone.

## Recommended disposition

**Accept; record by slug.** All five corrections are applied exactly, the pack is green and non-vacuous, and the corrections are wording-only with no new physics or assumption. Consistent with rounds 1-2, the disposition is a by-slug ledger record, ordinal-free, with F9-F13 recorded as applied. Do not integrate: the package ships no manuscript text and correctly requests none. No `BREAKTHROUGH` flag (routine wording revision). No author decision needed (no label change).

**PROGRESS note:** round 2 carried 5 minor findings (0 blocking, 0 major); round 3 closes all five and introduces no new finding or error — net reduction, researcher closed earlier findings rather than reopening them, hence `improving`.

## Corrected snippet

Not applicable — the five corrections are already applied verbatim in `proposal-r3.md` and `verify_335_r3.py`; no further text change is needed and no extra assumption is introduced.