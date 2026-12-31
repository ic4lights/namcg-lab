VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: none | PROGRESS: first | OPEN: 0/0

## Verdict

The central derivation is valid and I reproduced every invariant by three independent routes (the pack, my own finite-difference tensor implementation, and hand re-derivation); the scope statements are honest and claim no closure — but five small accuracy corrections in the proposal text (one of them a corpus-absence claim that is imprecise and could propagate into a payload) must be made first.

## Source reading

**Digest + targeted reads.** `scratch/digest.md` reports `DIGEST CURRENT`, `tree-hash 5addd5b94847177f`, `dirty-chapters: no`; `git status --porcelain -- chapters/ bib/ namcg-book7.tex` is empty and `git diff HEAD -- chapters/ch12-hbev.tex` is empty, so HEAD `2de51a3` equals the tree for all manuscript files. Only `reports/` and `proposals/` are dirty. No full scan performed or claimed; protocol 3(c) is not triggered (no definition, assumption, scope or status passage is changed, and there is no payload). No file was unreadable.

Passages read in full (LF line numbers, verified by byte-level line counts: `ch12-hbev.tex` 401 CRLF lines, `appH` 10981, `ch17` 810, `ledger.md` 4 legacy bare CRs so LF numbering used via `split(b'\n')`, `frontier.yaml` LF-only):

- `C:/Users/redgi/Projects/namcg-lab@gpu/chapters/ch12-hbev.tex` — whole file (402 lines): `eq:induced` L76-79, `eq:K` L81-86, `eq:GHY-again` L89-94, L95-99 (timelike boundary/tube), `eq:SHBEV` L112-121, L128-136, `ass:Sent-density`/`eq:Sent-exp` L138-156, L158-162, `eq:BY` L171-179, `ass:bdy-EE`/`eq:bdy-EE` L184-193, tube-radius anchor L195-200, `thm:Leff`/`eq:EFE-Leff`/`eq:Leff` L202-227, proof sketch L229-243, dimensional remark L245-267, "What the theorem does not claim" L268-279, `sec:ch12-working` L328-344 (`eq:fr-with-L` L332-337), Exercises item 4 L364-367.
- `C:/Users/redgi/Projects/namcg-lab@gpu/chapters/appH-microscopic-proofs.tex` — L9975-10114 (Problem G section, ledger label L9987-9991, Status L9998-10003, bounded obstruction L10005-10050, free benchmark L10052-10087, Missing step L10089-10100, relative-entropy paragraph L10102-10107) and L10193-10212 (the `S_ent^{(IR)}` reference at L10201, Problem H boundary at L10203); L8391-8397 (the stale frontier pointer region); L6912, L6940, L7083 (Gauss-law edge sector).
- `C:/Users/redgi/Projects/namcg-lab@gpu/chapters/ch17-agenda.tex` — L480-534 (Problem G paragraph L491-497, G completion levels L499-512) and L700-779 (`sec:ch17-done`, DERIVED definition L710-718, critical-path items L720-752, item 7 L743-746).
- `C:/Users/redgi/Projects/namcg-lab@gpu/chapters/ch16-falsifiers.tex` — L219-236.
- `C:/Users/redgi/Projects/namcg-lab@gpu/reports/ledger.md` — L495-525 (060/061/062; 061 at L505-514, item (iv) named at L507, ranked avenue (2) at L511).
- `C:/Users/redgi/Projects/namcg-lab@gpu/reports/graph/frontier.yaml` — L11246-11272 (`G.dim1` L11252-11266).
- `C:/Users/redgi/Projects/namcg-lab@gpu/MILESTONE.md` — full.

Greps run (fixed-string where escaping matters): `T_{\mathrm{bdy}}^{\mathrm{(IR)}}` → ch12 L220 only; `S_{\mathrm{ent}}^{\mathrm{(IR)}}` → ch12 L218/L273, ch16 L227/L358, ch17 L493/L683, appH L10201 (exactly the proposal's list); `Hamiltonian constraint` → no hits in `chapters/`; `R^{(3)}` → no hits; `R^{(h)}` → ch12 L150 only; `boundary-to-bulk` → appH L10098, appJ L54/L124, ch12 L224/L245/L258, ch18 L24; `Codazzi` → **one hit**, appH L9476 (see Finding M1).

## Claim under review

**Claim.** From `eq:BY` (ch12 L171-179) and the displayed `eq:bdy-EE` (L189-192) one gets C1 `K = -4 pi G tau`; combining with the 3+1 Gauss-Codazzi/Hamiltonian constraint (external GR, calibrated to the corpus `K` convention) gives C2 `Lambda_eff = (1/2)R^(3) - (1/3)K^2 + (1/2)Sigma_ij Sigma^ij + 8 pi G T_nn` with `Sigma` the traceless part of `K^ij`; substituting C1 gives C3; C4 identifies the dim-1 factor `K/6 = -(2 pi/3) G tau`; C5 derives the fixed-volume-element (traceless) reading; R3 is a two-tube counterexample; R4 is dimension bookkeeping. Plus two recorded tensions (R1 assumption wording, R2 sum-vs-difference) and one correction to the external lead (Sigma convention).

**Original target.** Problem G-derived, Missing-step item (iv) (appH L10097-10100): "the mass-dimension-one boundary-to-bulk conversion recorded in the dimensional status remark of Chapter~\ref{ch:hbev}, without which \eqref{eq:Leff} stays schematic." Frontier id `G.dim1` (L11252-11266), `state: untried`, `dispatchable_now: yes`, closure note "alone closes nothing". ch17 item 7 (L743-746). **Status: OPEN. Priority: CRITICAL PATH.** Completion: PROGRAMME CONDITIONAL (appH L9987-9991, quoted verbatim below).

## Checks performed

**Directly verified (re-derived by me, not taken on trust):**

1. **Pack re-run.** `python -I -B verify_329_r1.py` → `BATTERY: 42/42 checks passed, 0 failed.`, `RESULT: ALL CHECKS PASS`, exit 0. `python -I -B verify_329_r1.py --selftest` → `7/7 perturbations fired`, `SELFTEST: ALL PERTURBATIONS FIRED`, exit 0. Also re-run with the pack's exact bare commands (`python verify_329_r1.py`, `--selftest`) — identical. Captured outputs `output_verify_329_r1.txt` and `output_verify_329_r1_selftest.txt` match my re-runs. sympy 1.14.0 as stated. Covers: the script's internal consistency only.

2. **Independent tensor implementation (my own check, adds information the pack does not cover).** The pack's self-test perturbs *expected values*, so it controls the `check` mechanism but not the Christoffel/Ricci/extrinsic-curvature computation. I wrote a separate finite-difference implementation (metric → Christoffel → Ricci → scalar, plus `K_ij = -Gamma^r_{ab} n_r`, `n_r = 1/sqrt(f)`) and evaluated it at five parameter points with non-special angles. It reproduces every invariant: flat `R3=2, K=2, K_ijK^ij=2, R_nn=0, R=0`; de Sitter (Lambda=0.07, r_B=1.7) `R3=0.692051` (analytic `2/r_B^2 = 0.692042`), `K=1.095036` (analytic 1.095035), `R_nn=0.07000=Lambda`, `R=0.28001=4Lambda`; Schwarzschild `R_nn≈0, R≈0`; general SdS (M=0.37, Lambda=0.11, r_B=1.9) `K=0.775357` matching the closed form `(2-3M/r-Lambda r^2)/(r sqrt f)` to 1e-9, `Sigma^2=0.066769` exact; R3 case B (M=5/12, Lambda=-1/4, r_B=1) `K=2, R3=2, K_ijK^ij=1.5, R_nn=-0.24937≈Lambda, R=-0.99940≈4Lambda, Lambda_eff=-0.24999`. Covers: the correctness of the script's geometric machinery and of the C2 identity, both Sigma conventions, and the R3 counterexample.

3. **Hand re-derivation (no code).** The Gauss-Codazzi identity `R^(3) - K^2 + K_ijK^ij = R - 2R_nu n^nu n^nu` on the de Sitter tube, symbolically in `Lambda` and `r_B` (I get `2Lambda` on both sides); the chain `2G_nn = 2R_nn - R` → `R^(3)-K^2+K_ijK^ij = 2Lambda - 16 pi G T_nn` → C2; the traceless split `K_ijK^ij = Sigma^2 + K^2/3` giving `-1/2 + 1/6 = -1/3`; the lead's convention `Sigma_1^2 = K_ijK^ij + K^2` giving the `-K^2` form; the C5 traceless-projection algebra `(1/8piG)Sigma^ij - tilde tau^ij = 0`; the C4 identity; and the R4 dimension counts (`[T_mu nu]=4` in 4D, so `[G T_nn]=2`). Covers: the algebra end to end.

4. **Corpus `K`-convention calibration, both anchors.** `eq:K` (L81-86) has no epsilon factor and no sign flip. Flat anchor L195-196: my closed form gives `K = 2/r_B` exactly at r_B = 1, 3, 7.5. AdS anchor L197 (`K = 3/ell + O(r_B^-2)`): with `Lambda = -3/ell^2`, `M=0`, the correction is exactly `0.5/r_B^2` at r_B = 3, 10, 50 (0.05687, 0.005012, 0.000200). Covers: the sign calibration the proposal relies on, against *both* corpus anchors.

5. **Citation and label verification.** Every LF line number and verbatim quote the proposal cites was checked against the tree (all accurate; see Findings for the one imprecise parenthetical). The `G.dim1` frontier fields, the ledger 061 record and its ranked avenue (2), ch17 item 7, the appH ledger label, Missing-step items (iii)/(iv), the relative-entropy closing sentence, and the appH L10201 `(IR)` reference all verified. The stale frontier pointer is real: appH L8393-8395 is a heat-kernel coefficient table, not Missing-step item (iv).

6. **Repository state.** No payload; `chapters/`, `bib/`, `namcg-book7.tex` untouched; `ass:bdy-EE` wording unedited (`git diff HEAD -- chapters/ch12-hbev.tex` empty). No citations imported, so no `citecheck.py` run is applicable and nothing is "not independently verified" on the citation side.

**Not verified (stated explicitly):** no literature source was consulted for the 3+1 identity — the proposal verifies it computationally instead, which I accept as sufficient because I reproduced it independently; the `T_nn` term of C2 is hand-derived only (the script checks the vacuum case `T=0`); the C5 variational argument (that restricting to traceless variations kills the traceless part of `pi^ij`) is stated in prose and checked only at the trace level, as the proposal says.

## Findings

**Blocking: none. Major: none.**

**M1 — minor (required). Location:** `proposal-r1.md`, "Result" item 2, parenthetical: *"grep: 'Hamiltonian constraint', 'Gauss-Codazzi', 'R^{(3)}' absent from `chapters/`"*.
**Finding.** The three grep *strings* are indeed absent, but the term "Gauss--Codazzi" occurs once in the corpus, at `chapters/appH-microscopic-proofs.tex` L9476, in an unrelated brane linearised-Einstein paragraph that states the analysis "does not impose the Gauss--Codazzi relations". The *relation* is absent; the *name* is not.
**Reason.** A future integrator reading "Gauss-Codazzi absent from chapters/" could write a false statement into a payload.
**Required action.** Reword to: the Hamiltonian-constraint / Gauss--Codazzi *relation* is not in the corpus; the term "Gauss--Codazzi" occurs once (appH L9476) in an unrelated brane paragraph that explicitly does not impose those relations. The substantive claim (C2 is external input) is unaffected.

**M2 — minor (required). Location:** `proposal-r1.md`, "Result", opening sentence: *"Re-derived from the corpus definitions of `chapters/ch12-hbev.tex` only"*.
**Finding.** This contradicts item 2 of the same section, which states C2 is *not* in the corpus and enters as external input.
**Required action.** "Re-derived from the corpus definitions of `chapters/ch12-hbev.tex` together with one external 3+1 GR identity (C2), and verified symbolically by …".

**M3 — minor (required). Location:** `proposal-r1.md`, "Decisions Taken" item 1: *"The traceless-part convention is also the standard one in the Hamiltonian-constraint literature."*
**Finding.** An uncited appeal to the literature. Rule 6/8: no citation is supplied and none was checked.
**Required action.** Either drop the clause (the load-bearing reason — the `-(1/3)K^2` coefficient requires the traceless part — is self-contained and verified) or supply a real reference and run `python scripts/citecheck.py` on it. I do not flag `SME-CONSULT`: my verdict does not depend on this.

**M4 — minor (required). Location:** `proposal-r1.md`, "What this is and is not" and "Claim classification".
**Finding.** (a) The input list names `ass:bdy-EE` but not `eq:EFE-Leff`, although C2 is derived from `eq:EFE-Leff` (thm:Leff's *conditional* bulk field equation). (b) "C3 is a dimensionally complete relation for `Lambda_eff` in boundary data" — `T_nn` is a bulk-matter normal projection, not boundary data. (c) The C4 section says "C1-C3 **supply** such a conversion" while "Comparison with the original target" says "supply a **candidate** dimensionally complete conversion"; the two should agree.
**Required action.** Name `eq:EFE-Leff` among the inputs; qualify "boundary data" (or say "boundary geometric data, the boundary stress trace and the normal-projected bulk stress"); use "candidate" consistently in both places.

**M5 — minor (required). Location:** `proposal-r1.md`, R1, "on four independent grounds".
**Finding.** The four grounds are four *locations* that all name the displayed equation `eq:bdy-EE` (ch12 L198-199, Exercise 4 L364-367, appH item (iii) L10096-10097, proof sketch L234-235). Each is accurate; they are not four logically independent arguments.
**Required action.** "four corpus locations that name the displayed equation".

**I1 — informational.** "verified by the script against four explicit spacetimes" — the four cases are parameter choices of the single Schwarzschild-de Sitter family (verified at symbolic `r_B`). Suggest saying so; the check calibrates the implementation, it does not establish generality beyond that family.

**I2 — informational.** The 7 self-test perturbations compare perturbed *expected values*; they do not control the script's computation. I compensated with the independent finite-difference implementation above, which reproduces every invariant. Worth recording so a future round does not read the self-test as covering the computation.

**I3 — informational (for any round-2 payload).** The R2 comparison is between `eq:Leff`'s RHS, which contains the *densities* `S_ent^(IR)`, `T_bdy^(IR)`, and C3's `tau`, which contains their *variational traces* (`T_bdy^ij`, `(2/sqrt|h|)delta S_ent/delta h_ij`). The sum-vs-difference tension is real at the level of the corpus's own declarations, but C1-C3 do not by themselves determine the reconciliation. Record this so a payload does not overstate the comparison.

**I4 — informational.** The `G.dim1` closure note's pointer "appH L8393-8395" is confirmed stale (that region is a heat-kernel table; item (iv) is at L10097-10100). The proposal correctly defers this to the pathfinder pass; I concur and it is not a status change.

**I5 — informational.** The C2 `T_nn` term is hand-derived; the script verifies only `T=0`. The algebra is trivial and I confirmed it by hand, but the pack should not be read as covering it.

## Scope of what is established

**Proved (established identity / derivation), within stated hypotheses:**
- C1 `K = -4 pi G tau` — established, corpus-internal, from `eq:BY` + the displayed `eq:bdy-EE` with `h^i{}_i = 3`. Verified algebraically and by the pack.
- C2 — established 3+1 GR identity, **external input calibrated to the corpus**, not a corpus derivation. The corpus contains `eq:EFE-Leff` and the intrinsic scalar `R^{(h)}` (ch12 L150) but no Hamiltonian-constraint relation. Calibrated against both corpus `K` anchors (flat L195-196, AdS L197) and verified on four SdS-family cases. **DERIVED only as a conditional GR statement; not derived from the matrix theory.**
- C3, C4 — established algebraic consequences of C1 and C2.
- Sigma-convention correction — established: the `-(1/3)K^2` coefficient requires `Sigma^ij = K^ij - (1/3)K h^ij`; the lead's transcribed `K^ij - K h^ij` yields `-K^2`. Both decompositions verified (C2a/C2b) as restatements of the same constraint. This corrects the external lead, **not** the corpus; no merged claim is wrong.
- R3 — established computation. The two-tube counterexample is confirmed exactly (`K=2`, `R^(3)=2`, `tau=-1/(2piG)` shared; `Sigma^2 = 2/3` vs `1/6`; `Lambda_eff = 0` vs `-1/4`). **Bounded scope:** it rules out any conversion expressing `Lambda_eff` through the trace stress `tau` alone; it does not rule out conversions using `Sigma`, `R^(3)`, `T_nn`. The proposal's refinement is correct: under reading A the distinguishing datum is `Sigma` (tube geometry), not the full `tau^ij`; the full `tau^ij` would enter only under reading B (C5).
- R4 — established; consistent with the corpus dimensional remark (L248-251).
- R2 characterisation — established that `T_bdy^{(IR)}`/`S_ent^{(IR)}` are undefined (grep-confirmed), that `eq:Leff` is declared schematic (L265) and dimensionally incomplete (L252-253), and that the rigorous route C1-C3 is forced by `eq:BY` to the **sum** structure. **Confirmed: this is NOT a PRIOR-CLAIM-ERROR and NOT a confirmable flipped convention.** `eq:Leff` is self-hedged as schematic by the integrated text, so no established claim is false.

**Conditional:**
- C3 as a whole — conditional on (i) `ass:bdy-EE` in its displayed reading A (Missing-step item (iii), open), (ii) the external C2 identity, and (iii) `eq:EFE-Leff` (thm:Leff's conditional bulk field equation).
- C5 — conditional on reading B, which is **not** the corpus's operative reading. Verified at the trace level only.

**Open / not established:**
- Whether C1-C3 are "the" conversion the dimensional remark's normalization requirement and the proof sketch's matching step (L255-261) envision. **My assessment, which the proposal requests:** a dim-1 conversion *of the required type* is supplied — C4's `K/6 = -(2 pi/3) G tau` has dimension 1 and its normalization is fixed by `eq:BY`'s `1/(8 pi G)` normalization and the trace condition (the variational prescription), with `K` itself boundary geometry; and C3 is dimensionally complete (all terms dimension 2, verified). What is **not** established is that this is the conversion that repairs `eq:Leff`: `eq:Leff`'s RHS contains the densities, C3's boundary data are their variational traces plus tube geometry and `T_nn`, and the R2 sum-vs-difference structure is unreconciled. So **Missing-step item (iv) is not discharged.**
- R1 (the `ass:bdy-EE` two-readings tension) — unresolved; wording not edited; surfaced for the author.
- R2 — unresolved; a genuine obstacle to making `eq:Leff` rigorous.

**Programme status.** Problem G-derived remains **OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL** (appH L9987-9991, verbatim: "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. Reduced-scope results: G-model and G-external support at most a scope-limited model; G remains OPEN and neither satisfies the matrix-derived criterion."). **No label change is proposed or made.** ch17 item 7 (L743-746) requires the entropy density and stationarity relation *derived from the matrix theory*; this package computes nothing from the matrix theory, so it cannot meet item 7 (the corpus says so at ch17 L505-507 and ch12 L274-276). Spacetime and the metric remain emergent; nothing in the package makes them fundamental.

**Open avenues arising from this package, ranked (per the 2026-10-15 author directive):**
1. **Resolve R2** — define `T_bdy^(IR)` and `S_ent^(IR)` precisely (densities or variational traces) and determine whether `eq:Leff`'s difference can be reconciled with `eq:BY`'s sum. Most promising: it is the step that would make `eq:Leff` non-schematic, which is what item (iv) actually asks for.
2. **Settle R1 (reading A vs reading B)** — under reading B, C5 gives `Sigma^ij = 8 pi G(tau^ij - (1/3)h^ij tau)`, which would express `Lambda_eff` through the *full* boundary stress and could change the form of the conversion materially. High value, but it touches assumption wording and is core territory (author decision / M5 envelope with full scan).
3. **Derive item (iii)** — the stationarity condition `eq:bdy-EE` itself. This is the upstream gating item for any conversion built on it; until then the conversion is conditional on an undischarged assumption.
4. **Items (i)-(ii) and Problem A** — the matrix-theory entropy density. Note the corpus's own gating statement: appH L10040-10042, "The matrix-derived route through Assumption~\ref{ass:Sent-density} therefore depends on Problem~A". Per the derivation-first directive this is the upstream gating problem for G-derived; further edges on G.dim1 do not substitute for it.
5. **Evaluate C3 on an actual boundary** (ch17 L493-497) once `S_ent`, `T_bdy` and a bulk solution are supplied — downstream of 1-4.
6. **Extend the C2 verification beyond the SdS family** — low priority; C2 is a general identity and the present check calibrates conventions, not generality.

## Recommended disposition

**Revise** (text-only, no manuscript integration). The mathematics is sound and independently verified; the five corrections M1-M5 are wording/accuracy items in the proposal document and none changes a result. No payload should be drafted until they are made, because M1 and M4 are exactly the kind of statement a payload would quote. A round 2 can be a short text fix, and may optionally carry the deferred payload annotating ch12 L245-267 or appH Missing-step item (iv) (L10097-10100) with C3/C4 clearly labelled conditional and PROGRAMME-CONDITIONAL — such a payload would change no definition, assumption, scope statement or status passage, and would need its own verification pack and build check.

The two author-facing items (R1 assumption wording; R2 `eq:Leff` reconciliation) should be carried into the run digest for the author. No `AUTHOR-DECISION` flag is warranted this round: the package takes no action on either, and no status, priority, completion classification or core assumption is proposed for change. If a future package proposes changing `ass:bdy-EE` wording, that is a core/assumption change requiring `AUTHOR-DECISION` with a full scan.

**Milestone:** none. No MILESTONE.md trigger fires — no critical-path step is derived from the matrix theory (trigger 1), the R3 result is a bounded constraint on the *form* of a conversion rather than a no-go ruling out a class of routes the manuscript keeps open (trigger 2), no merged claim is wrong (trigger 3, confirmed for R2), no label change (trigger 4), no structural core change (trigger 5). The package's own "Routine" assessment is correct.

## Corrected snippet

Wording only; no new physics, no new assumptions.

M1 — replace the parenthetical in "Result" item 2:

> This identity is standard 3+1 GR; it is **not** in the corpus: the Hamiltonian-constraint / Gauss--Codazzi **relation** occurs nowhere in `chapters/` (grep: `Hamiltonian constraint` and `R^{(3)}` return no hits; the term "Gauss--Codazzi" occurs once, at appH L9476, in an unrelated brane paragraph that explicitly does not impose those relations). The intrinsic boundary scalar itself does appear in the corpus as \(R^{(h)}\) in `eq:Sent-exp` L150 — the same object as \(R^{(3)}\) — but the constraint relation using it is what is absent, so it enters as an external established input, calibrated against the corpus conventions and verified by the script on four parameter choices of the Schwarzschild--de Sitter family (flat, de Sitter, Schwarzschild, general), at symbolic tube radius.

M2 — replace the "Result" opening clause:

> Re-derived from the corpus definitions of `chapters/ch12-hbev.tex` together with one external 3+1 GR identity (C2), and verified symbolically by `verify_329_r1.py` (42/42 battery checks; 7/7 self-test perturbations fire):

M3 — in "Decisions Taken" item 1, delete *"The traceless-part convention is also the standard one in the Hamiltonian-constraint literature."* (or replace with a real, citechecked reference).

M4 — in "What this is and is not", add `eq:EFE-Leff` to the input list and qualify the data:

> They **assume** the displayed `eq:bdy-EE` (whose derivation is Missing-step item (iii), still open), the bulk field equation `eq:EFE-Leff` of Theorem~\ref{thm:Leff} (itself conditional), and one external 3+1 GR identity (C2); they express \(\Lambda_{\mathrm{eff}}\) in the tube's intrinsic and extrinsic geometry (\(R^{(3)}\), \(\Sigma\)), the boundary stress trace \(\tau\) and the normal-projected bulk stress \(T_{nn}\). … What is established: C3 is a dimensionally complete relation for \(\Lambda_{\mathrm{eff}}\).

and in the C4 section replace "C1-C3 supply such a conversion" with "C1-C3 supply a candidate conversion of that type".

M5 — in R1, replace "on four independent grounds" with "on four corpus grounds that all name the displayed equation".